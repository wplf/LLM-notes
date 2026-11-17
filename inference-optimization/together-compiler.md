# 从 Megakernel 到 Agent 编译器：Together Compiler 的三段弯路

> 读 Together AI 2026-11-16 的博客 [Last year we built megakernels. This year we deleted them: The road to Together Compiler](https://www.together.ai/blog/road-to-together-compiler)（作者 Dylan Lim、Reyna Abhyankar、Simran Arora）。
>
> 这是一篇「打自己脸」的复盘：团队 2025 年发了业界最早的 AI megakernel，2026 年把它删掉，换成由 AI agent 驱动的编译器（文中代号 **TKCC** / 产品名 Together Compiler）。B200 上跑 Llama 3.2 1B，新系统 **2118 tok/s**，比手写 megakernel 的 1649 快 **28%**。
>
> 值得读的不是结论，而是中间两次「做了复杂系统又亲手拆掉」的消融数据。

---

## 0. 一句话结论

**Megakernel 的性能不来自「一个巨大 kernel」这个形式，而来自它顺手实现的三件具体优化**（消除启动开销、算子重叠、负载均衡）。这三件事都有更简单、更灵活的实现方式：

| 配置（Llama 1B，H100） | TPS | 占 megakernel |
|---|---|---|
| Torch Inductor 基线 | 669 | 68% |
| + CUDA Graphs | 864 | 87% |
| + PDL（粗粒度） | 953 | 96% |
| + 细粒度 PDL | **975** | **98%** |
| 手写 Megakernel | 990 | 100% |
| multi-kernel + agent loop | **>1100** | **~1.7×**（对比基线 megakernel） |

**只用两个 NVIDIA 原语（CUDA Graphs + PDL）加 Inductor 默认生成的 kernel，就恢复了 98% 的 megakernel 性能，一行 kernel 都没写。**

而围绕 agent 搭的基础设施（IR、知识库、专家策略、研究 DAG）**全部是负收益**，拆掉之后才跑出最好成绩。

---

## 1. 背景：推理为什么慢

PyTorch 的 `nn.Module` 抽象好用，但执行时就是「一个算子一个 kernel」地往 GPU 上丢。三类结构性浪费：

1. **启动开销（launch overhead）**：每次发射 kernel 都要走 CPU 侧调度与 dispatch。
2. **缺少重叠**：kernel 边界是一道墙，下一层权重没法在当前层还在算时就从 HBM 预取。
3. **负载不均（load imbalance / wave quantization）**：GPU 有很多 SM（H100 是 132 个），kernel 的 CTA 数很少正好整除，先干完的 SM 只能空等最慢的。

业界两条解法：PyTorch 的 **Torch Compile（Inductor）** 做图优化和算子融合；NVIDIA 的 **CUDA Graphs** 把一串 kernel 发射录下来重放，省掉 CPU 开销。这两条都有进展，但差距仍在——这正是 FlashAttention、ThunderKittens、Megakernels 这些专用实现出现的动机。

---

## 2. Part 1：Torch Compile 哪里不够

### 2.1 Inductor 怎么工作

- **图捕获**：TorchDynamo 追踪 Python 执行，用 **fake tensor**（只带 shape / dtype / stride 元信息，不真分配显存也不真计算）把张量操作抓成 FX graph。好处是编译器能在不碰 GPU 的情况下推理整个计算。
- **降级**：Inductor 把算子分类为 pointwise（激活）、reduction（求和 / softmax）、scan（前缀和）、template（GEMM 等专用计算）。调用 cuBLAS 或自定义 PyTorch 算子的部分归为 `ExternKernel`，**对融合机制基本是黑盒**。
- **融合**：`can_fuse()` 判断两个算子能否合法融合，`score_fusion()` 用启发式打分（主要是「估计省下多少内存流量」），然后**贪心地两两融合**。反复配对能把很多算子并进一个 kernel，但决策是局部启发式，**不是对所有可能的 kernel 划分和执行策略做全局搜索**。

Llama 1B 上 Inductor 跑 **669 TPS**。下面三个发现是全文最可迁移的部分。

### 2.2 发现 1：启发式选不出最优配置

**最优优化取决于负载。** `freezing` flag 告诉编译器推理期权重不变，于是可以提前变换权重。其中一种变换会把权重转成 FP32 做某些优化、再转回低精度格式。实测：

- 大 batch（做矩阵-矩阵乘）下提速 **10–26%**
- **batch=1（做矩阵-向量乘）下反而慢 49%**

原因很具体：**matrix-vector 路径上那次「转回去」漏掉了**，于是 GPU 一直在搬 32 位权重。同一个编译器优化，在一个 batch size 下是收益，在另一个下是灾难。

**优化之间会不可预测地互相影响。** 截至 2026 Q3，Inductor 暴露 **607 个调优 flag**，其中 **198 个是过去一年新加的**。它们不独立：

- 单开 `aggressive_fusion`：Llama 1B 掉 6 TPS
- 同时开 `aggressive_fusion` + `combo_kernels` + `benchmark_fusion` + `triton.coalesce_tiling_analysis`：涨 3 TPS

> **启示**：这个空间大到不该靠人猜 flag，应该**系统性地搜**。

### 2.3 发现 2：单独最快的 kernel ≠ 推理时最快

这一节价值最高，适用于任何做 kernel 选型的系统（包括 agent）。Inductor 靠自己的 benchmark harness 做决策，而这个 harness 测不准，**两个方向都偏**。

**a) L2 cache 的影响被抹掉了（偏慢）。** Inductor 测单个 kernel 前会清空 L2，但真实前向传播里 kernel 经常复用前一个算子刚留在 cache 里的数据。孤立测出来比活体慢 **39–58%**：

| Kernel | 活体推理 (µs) | Inductor 测量 (µs) | 偏差 |
|---|---|---|---|
| Block-mask slice（KV indices） | 1.22 | 1.92 | +57.9% |
| Block-mask slice（block counts） | 1.34 | 2.05 | +52.4% |
| Fused QKV split / V-cache write | 1.15 | 1.66 | +44.5% |
| Embedding lookup / normalization | 1.40 | 1.95 | +38.8% |

**b) 假输入能让它偏到另一边（偏快）。** 测 `torch.embedding` 时 Inductor 把 token ID 张量初始化成全 0，于是每个 token 都查同一个 embedding 向量。64K token 序列下，这让 kernel **快了 2.1 倍**——纯粹是人造的 cache 命中。

**c) 测量本身带噪声。** 这个 harness 给一个「不做任何 GPU 工作」的算子报了 **2.5 µs**；其他测量普遍比 Nsight Systems 报的 GPU 执行时间高约 **3.6 µs**。原因是它把 L2 flush 之后的 **CPU 发射开销**也算进去了，等于在记录空转时间。而 decode 阶段很多 kernel 本身只有几微秒，这点误差是致命的。

**后果是真的选错。** Llama 1B 的 output projection GEMM 上，Inductor 据此选了 Triton kernel，活体 **7.4 µs**，而 cuBLAS 只要 **6.4 µs**——白慢 15%。在 MoE 这类数据相关的现代架构上（GLM 5.3），用随机输入测 grouped-GEMM 比用真实输入测要偏 **4–21%**。

> **启示**：**准确的 benchmark 必须在真实前向传播内部、用真实输入数据测。**

### 2.4 发现 3：融合机会被漏掉

Llama 1B 里有两个连续 kernel（一个 elementwise 激活、一个 KV indexing），简单到完全可以融，但 Inductor 以「它们没有共享内存访问」为由拒绝——因为打分函数只看省多少内存流量。

| | Kernel 1 | Kernel 2 |
|---|---|---|
| 操作类型 | Elementwise | Indexing / slicing |
| Grid | (6, 1, 1) | (8, 32, 1) |
| 每 CTA 线程 | 128 | 64 |
| 每线程寄存器 | 35 | 96 |
| 总 CTA 数 | **6** | 256 |

Kernel 1 只起 6 个 CTA——H100 的 132 个 SM 里 **126 个在闲着**。合并显然赚，但 Inductor 从内存流量的角度看不出理由。

> **启示**：融合算法应该推理**利用率**，不只是内存流量。

---

## 3. Part 2：解剖 Megakernel——性能到底来自哪

### 3.1 Megakernel 是什么

把**整个前向传播塞进一个常驻（persistent）GPU kernel**：

- 线程块一直驻留在 GPU 上不退出，在内部依次调度各个算子，不为每个操作重新发射 kernel
- 用专门的 warp 协调执行、管理共享内存等资源、把工作单元分派到不同 SM
- 共享内存切成**固定大小的 page**，算子可以在执行过程中动态申请和释放，用完就让下一个算子拿去预取数据

Llama 1B 上 **990 TPS**，比 Inductor 的 669 快 48%。代价是调度、同步、内存管理全部自己造。

### 3.2 然后试图上生产

2025 下半年，一位研究员花了几个月：接 paged KV cache、移植到 Blackwell、调 race condition、处理一堆受控 benchmark 之外才会冒出来的实现细节。最后的成果是：

> **一个** Llama 1B megakernel，支持**一个** batch size（1）、**一种**精度（BF16）、**一个**客户。

原文：*"The performance was impressive. The flexibility was not."*

于是提出关键问题：**megakernel 快，是因为「一个巨大 kernel」这个形式，还是因为它启用了几个有价值的具体优化？**

### 3.3 消融：启动开销与同步

**ATen dispatch 有多贵。** PyTorch 的 GPU 算子要走 ATen dispatch，根据输入 shape / dtype / layout 选实现。H100 上 Llama 1B 的 down-projection：**这套「文书工作」要 37 µs，而 kernel 本身只跑 15 µs**。即使完全剥掉 PyTorch 用纯 C++ 发射，也还剩约 **2 µs/次**，一次前向上百个 kernel 累起来很可观。

**CUDA Graphs** 是 PyTorch 给的标准解：驱动层特性，捕获一串 GPU 操作后以极低 CPU 开销重放。代价是捕获的图占显存，收益是启动开销降到约 **1 µs**。叠加到 Torch Compile 上 → **864 TPS（87%）**。

**PDL（Programmatic Dependent Launch）** 是 CUDA 的一个机制，允许后继 kernel 在前驱**还没结束时**就开始执行——硬件一看到 SM 空出来就把下一个 kernel 的线程块派进去。当时 Inductor 的 Triton 后端没暴露需要的 PDL 控制，所以他们把生成的 kernel 降到 **PTX**，手插两条指令：

- 生产者 kernel 末尾：`griddepcontrol.launch_dependents`
- 消费者 kernel 开头：`griddepcontrol.wait`（保证同步）

→ **953 TPS（96%）**。

**关键的一张表**——各种机制的同步成本（从 kernel 1 结束到 kernel 2 里同步原语结束）：

| 机制 | H100 (ns) | B200 (ns) |
|---|---|---|
| 普通 `cudaLaunchKernelEx` | 2077 | 2496 |
| CUDA Graph | 1051 | 915 |
| PDL | 731 | 814 |
| **CUDA Graph + PDL** | **645** | **642** |
| Cooperative `grid.sync()` | 1043 | 1281 |
| **Megakernel 内部 grid sync** | 646 | 795 |

**看最后两行**：megakernel 并没有消除这些开销，它只是把 kernel 启动开销**换成了几乎等价的内核内同步开销**。CUDA Graph + PDL 甚至还略快一点。

两个细节：
- 只数 kernel 之间的真实间隙，PDL 是 H100 577 ns / B200 516 ns。
- **内核内同步在 B200 上比 H100 慢**，因为 B200 是双 die；只在单 die 上测，成本就和 H100 同等 SM 数持平。

### 3.4 消融：计算重叠其实没多少可赚

**Wave quantization** 指工作没在 kernel 的各 SM 间均分，导致部分 SM 空等最慢的那个。Megakernel 宣称的优势是：某个 CTA 干完手头算子可以**立刻开始下一条指令**，不用等整个 grid 完成。

但实践中收益有限，因为**层内存在固有的串行点，任何 kernel 结构都消不掉**。Llama 1B H100 megakernel 每层 5 条生产者-消费者 barrier 边里，**3 条需要完整 grid barrier**，第 4 条实质上也是（后继 kernel 的单个 CTA 依赖前驱的 128 个 CTA）：

| 边 | 同步类型 |
|---|---|
| down_proj → rms_qkv_rope_append | 完整 barrier |
| rms_qkv_rope_append → attention_partial | 细粒度（每 CTA 等前驱 18–20 个 CTA） |
| attention_partial → o_proj | 完整 barrier |
| o_proj → rms_upgate_silu | 完整 barrier |
| rms_upgate_silu → down_proj | 细粒度（每 CTA 等前驱 128 个 CTA） |

这很要紧：**一次完整的内核内 grid 同步，成本和重新发射一个全新 kernel 一样**（对照上面的表：646 ns vs 645 ns）。完整 barrier 直接抵消了 persistent kernel 的好处。改造 megaprofiler 去捕获计算 warp 的起止（而不只是 SM 何时进入）后能看到：**只有 attention 这条指令真正吃到了计算重叠。**

### 3.5 消融：内存重叠只值 3.3%

那套精巧的共享内存分页机制（算子一用完 page 就释放，下一个算子立刻往腾出的空间里预取），关掉之后 TPS 只从 **990 掉到 961**——占整个前向执行时间的 **3.3%**。

而把 `griddepcontrol.wait` **精确插在「第一次读前驱输出之前」**（而不是 kernel 开头），消费者 kernel 就能在前驱还在计算时预加载权重，**恢复分页预取收益的 98%**。

更有意思的是 megakernel 这套预取**自带 PDL 没有的额外成本**：

- **loader warp 空转污染**：等待前一个算子完成的 loader warp 一直驻留 SM 上轮询，而这些轮询和计算 warp 的 warp shuffle **走同一个 SM 队列**，队列一满计算 warp 就 stall。Llama 1B 的 attention→oproj 边界上，这比朴素 PDL **多花 1.3 µs**。
- **提前预取可能毫无意义**：重叠内存加载只在生产者 kernel 没把带宽吃满时才有用。downproj→QKV 边界上带宽已饱和，提前加载 QKV 权重让 downproj **慢 2.2 µs**、让 QKV **快了差不多同样多**——这一对算子不做任何内存重叠、拆成两个独立 kernel 发射，耗时完全一样。

唯一 PDL 做不到的是**跨越多个算子的前瞻预取**（原先的 Hazy Megakernel 能让 up-projection 在 oproj 和 attention 还在跑时就开始加载权重），因为 PDL 假设单一执行流。但这个可以用**专门的 L2 prefetch kernel** 近似实现。

### 3.6 更要紧的：megakernel 不只是「没必要」，有时是「更差」

**硬件层面——一个 launch envelope 套所有算子。** Megakernel 要求所有指令共用同一套发射配置：warp 数、寄存器预算、cluster shape。寄存器在调度时按 CTA 从每 SM **65536 个**的寄存器文件里分配。

H100 Llama-1B megakernel 用了 **20 warp**（16 计算 + 4 控制），因为 batch=1 的短 decode 指令把行摊到更多 warp 上更快。但重型 tensor core GEMM 最适合 **12 warp**——Hopper 的 `wgmma` 把结果累加在**寄存器**里，超过 12 warp 最优 tile 就放不进寄存器了。强行塞进 20 warp 的框架，**GEMM 慢 1.2–1.5 倍**。

（Blackwell 的 `tcgen05` 累加在 tensor memory 里，所以没这个问题；但 AMD 等其他硬件会撞上同类约束。）

还有 **指令 cache 压力**：SM 的 icache 是个很小的缓冲区，存当前正在执行的机器码。把整个模型编进一个 binary，机器码经常**超过 icache 容量**；换算子时 SM 要驱逐上一个算子的指令，下次再执行同一算子又得从内存重取。

**模型层面——现代架构装不进单一信封。** Llama 1B 是老实的 dense MLP + GQA transformer。现代架构混了各种注意力变体、稀疏专家、不同并行方案，各有偏好配置：

- **Kimi K3 on Blackwell**：模型交错 KDA 层和 MLA 层，二者 tensor core 指令的最优 `cta_group` 模式不同（KDA 单 CTA，MLA 成对 CTA），而 **PTX 禁止在一个 kernel 里混用这两种模式**——megakernel 物理上做不到两者同时最优。
- **并行方案混搭**：K3 上有时希望 MoE GEMM 走 tensor parallel、而注意力投影走 data parallel。这种配置下 TP GEMM 处理的 token 多 **8 倍**，最优 cluster size 和 ADP 投影不同；强行统一成一个 cluster size **慢 5–19%**。

**而且「拆开」有时更快**（看开源 kernel 得到的观察）：

- 专家路由不均衡时，把 Kimi K3 的 **expert dispatch 挪到 GPU 的 copy engine**，比 Mixture of Kittens 的 MoE megakernel 快 **6.9%**。
- **FlashInfer 的 MegaMoE** 把 dispatch 从 GEMM 里抽成独立小 kernel，快 **17%**。

> **为了融合而融合并不总是对的。真正的任务是：识别出应该耦合在一起的那组算子，然后分别调优。**

### 3.7 第一次尝试：规则式编译器（失败）

他们先按传统编译器思路做了一版：PTX 降级、对融合决策做**动态规划**、CTA 依赖追踪、细粒度 PDL 插入。对 Llama 1B 有效，但**太僵硬，没法泛化到真实世界的任意推理负载**。

于是（2026 年 3 月）注意到编码 agent 已经很会写 GPU kernel，产生一个直觉想法：**提前让 agent 生成一个 kernel 仓库，编译时把 Torch 图里的算子映射到仓库里的优化实现并替换掉**。结果**无效**——一个 kernel 的最优优化取决于模型、负载和它**周围的算子**，静态注册表表达不了。

还踩了一个极有说服力的坑：**合成输入会骗 agent**。一个 agent 写的 top-k indexer 把注意力分数分到 2048 个直方图桶，然后在「含第 2048 大值的那个桶」里做两两比较排序：

- 随机输入：**20 µs**
- 真实输入：含大量 ReLU 产生的**精确零值**，全挤进同一个桶，触发平方复杂度 → **62 毫秒**（慢 3000 倍）

> **Agent 需要真实数据和完整执行上下文，才能生成在生产环境立得住的优化。**

---

## 4. Part 3：围绕 Agent 搭基础设施——两轮减法

这是全文的「苦涩教训」（bitter lesson）部分。两个阶段，**两次都是「把基础设施全部拆掉」才对**。

### 4.1 阶段一：BlockIR——建好，然后删掉

生产推理引擎从 Python、C++、厂商库里跨几百万行代码发射 kernel。团队起初认为必须先把所有 kernel launch 捕获成干净的 IR 给 agent 看，否则 agent 在现代引擎的混乱里无从下手。

FX graph 不够用：**Kimi K2.6 在 TensorRT-LLM 上，decoder layer 的 24 个 kernel 里有 23 个是通过 C++ 派发的 "custom torch op"**，Inductor 只看到一个函数调用加输入输出张量，对 kernel 内部一无所知。

于是往更低一层做了 **BlockIR**：

1. 不管 kernel 从哪来，都要过**驱动的 launch 调用**。用 **CUPTI（NVIDIA）/ rocProf（AMD）** 这类底层 tracing 工具拦截每次发射和参数 buffer。
2. 把裸 GPU 指针换成**符号引用**，运行期能回溯到 Python / C++ 源码里对应的实参。
3. 因为是从**活体引擎**捕获的，每次发射都自带它真实跑过的输入。
4. 原始捕获数据（JSON：`grid`、`block`、`shmem`、`params`、`ptrs`…）对人和 agent 都难读，于是再子类化 PyTorch 的 `TorchDispatchMode`，追踪每个实参声明和分配，把裸指针映射回可读变量名——得到 BlockIR（YAML：`allocations` / `launches` / `pointer_fields`）。

然后撞墙了：

- **优化空间受限**。BlockIR 只包含 agent 能改的 kernel launch 序列，**动不了 host 侧逻辑**。而 Kimi K3 上重写 MLA 的 metadata planning 步骤（把长序列拆到多个线程块）能让 MLA kernel **快 1.7–2.5 倍**——这个拆分在任何 kernel 启动**之前**就在 host 上决定了，FX graph 和 BlockIR 都表达不了。
- **指针级正确性的代价**。BlockIR 靠在引擎启动时把符号指针绑定到每层的活数据，这带来了严格的输入输出指针匹配和预定 buffer 偏移的正确性保证，但也**让系统很脆**：
  - 既然追踪了每次发射的每个指针，**所有优化都得维护这套追踪**。融合会改变两个 kernel 存活下来的实参集合，于是需要把新 kernel 参数 buffer 的**每一个字节**映射回它所替代的那些 launch。实参是干净类型（单个 int / pointer / bool）时还好，但厂商 kernel 可以传任意 struct——那就只是一团不透明字节，得自己拆解并关联到已知分配。
  - **连「认出指针」都很脆**。PyTorch 的 caching allocator 会在一层内把同一地址复用给很多张量，所以要给指针命名就得把 hook 的 launch 时间戳对齐到 PyTorch 的 allocator 历史。但两者由**不同的时钟**打戳：**GLM 5.3 在 AMD 上漂移高达 325 µs**，把指针归到错误的分配，误判 kernel 到底在读写哪个 buffer。

结论：这些问题不是不可解，但 **agent 花在调试指针追踪上的时间比花在找优化上的还多**。于是全删——考虑到前沿模型和 context 压缩的进步，直接让 agent **生成前向传播源码**。没有捕获系统，没有 BlockIR，就是源代码。（他们保留一句话：详细的 IR 在某些场景或许仍重要，比如让 agent 做形式化验证。）

### 4.2 阶段二：专家管理的 context——也删掉

Agent 有了源码权限和真实数据测量后，团队仍假设它需要结构化指导，于是建了：专家策划的知识库、规定 agent 记录发现与实验的数据结构、手写的优化策略（比如用 roofline 成本模型或墙钟时间给优化目标排序，让 agent 先打排名靠前的）。

每一项在开发中的某个阶段都确实有帮助。但随着编码 agent 快速变强，他们逐项消融，发现**为引导 agent 搭的脚手架现在反而在约束它**。

实验设定：**MiniMax-M3 第 3 层，B200，TP4，batch size 1，10 次 agent trial**。

| 消融项 | 结果 |
|---|---|
| **知识库** | 加了之后 ensemble 最终加速从 **5.85× 降到 4.75×**（−19%）；对单策略几乎无影响。另有 **25–31% 变差**的观测 |
| **Agent 间通信** | 频繁通信 **7.72×** > 稀疏通信 6.20× > 完全不通信 4.82× |
| **专家策略** | 朴素 ensemble **6.20×** 比「六个专家手写策略组成的 ensemble」4.92× 高 **26%**；六个策略各自单独跑在 3.1×–4.3× |
| **研究/日志 DAG** | Agent 把**高达 43% 的 CLI/工具调用**花在研究追踪和数据结构检视上 |

逐条解释机制：

- **知识库**（积累底层技巧、开源与内部库的 kernel、流行的公开 kernel 优化仓库材料）并没有加速搜索，而是把 agent **锚定**在已知优化模式上，阻止它发现新路子。
- **专家策略**：原本给每个并行 agent 播种一个不同的书面策略（偏融合、偏通信-计算重叠、偏 megakernel）。最后发现单纯提示 **"make this forward pass as fast as possible"** 比手写指南更好。查日志发现，**规定优化顺序会让系统陷入局部最优**——优化工作的性能天花板受施加顺序约束，这正是编译器领域经典的 **phase-ordering problem**。
- **研究/日志数据结构**：本意是防止 agent 重复失败实验、让它基于早期发现往上建。做法是强制 DAG 结构，agent 要做一个优化就先在图里写节点（假设、实验、候选 kernel），并提供 CLI 供查询解析。实测是**记账挤占了优化**。
- **Agent 集成（ensembling）**：并行跑 agent 的主要动机是探索优化空间的多样路径、规避 phase-ordering 问题。为防止 agent 收敛同质化，原假设是**稀疏通信**最好（各自独立探索，再周期性汇总）。实际导致并行 agent 之间**大量冗余、重复劳动**。最终方案是一个**轻量级留言板**，支持快速持续通信。

拆完之后剩下的是一个极简系统，只专注两件事：

1. **给 agent 高保真的测量**
2. **保证 agent 实验的高吞吐**（靠他们之前博客讲的 Tiered Persistent Engine）

### 4.3 这套极简系统的成绩

**不到 24 小时，不超过两个节点**：

- 比手写调优的 megakernel 快最多 **1.7×**
- 引擎排行榜上比高度优化的基线快最多 **2.6×**；**MiniMax M3.1-Flash 1111 TPS**、**DeepSeek v4.1-Flash 1205 TPS**，SOTA 低延迟
- **跨代码库与领域泛化**：在气象建模、PDE、时间序列、生物学的开源代码库上加速最多 **6.4×**

---

## 5. 三条核心启示

**1. 优化依赖高保真测量。** 错误的 benchmark 选择（清 L2、随机数据、把 CPU 发射开销算进计时）会直接导致选错 kernel。这个教训**对编译器和对 agent 同等适用**——那个 20 µs → 62 ms 的 top-k kernel 就是证明。「在哪里测、用什么数据测」比「怎么优化」更基础。

**2. 没有万能 kernel。** 最优优化随模型、硬件、负载变化，单一的整体式策略（「全部融进一个 persistent kernel」）表达不了这个空间。Megakernel 的收益可以完全分解成「消除启动开销 + 算子重叠 + 负载均衡」，而每一项都有更简单灵活的实现。**抽象的形式不是性能的来源，具体的优化才是**——这一点对所有「大一统 IR / 大一统 kernel」的设计都是个提醒。

**3. 围绕 agent 建系统时，要把「模型会继续变强」算进设计。** Agent 对给它的脚手架极其敏感，早期有帮助的框架后来会变成约束。这篇文章里**所有**结构化辅助（BlockIR、知识库、专家策略、研究 DAG、稀疏通信）最后都是负收益。这是 Rich Sutton "bitter lesson" 在系统工程层面的一次具体复现：**人工先验在模型能力增长面前会贬值，而且常常贬到负数。**

两个推论值得单独记：
- **"make this as fast as possible" 打败了六个专家策略**，因为任何规定的顺序都是一次 phase-ordering 承诺。
- **频繁通信（7.72×）远胜稀疏通信（6.20×）和不通信（4.82×）**，和「要靠隔离保持多样性」的直觉相反——冗余劳动的代价大于同质化的代价。

---

## 名词表

| 术语 | 含义 |
|---|---|
| **TPS** | tokens per second，本文的主要指标，均为低延迟（batch=1 为主）场景 |
| **SM** | Streaming Multiprocessor，GPU 的计算单元；H100 有 132 个 |
| **CTA** | Cooperative Thread Array，即线程块（thread block），调度到 SM 上的单位 |
| **warp** | 32 个线程的调度单位；megakernel 里分「计算 warp」和「控制/loader warp」 |
| **CUDA Graph** | 驱动层特性，捕获一串 GPU 操作后低开销重放，省 CPU 发射开销 |
| **PDL** | Programmatic Dependent Launch，允许后继 kernel 在前驱未结束时开始执行；靠 `griddepcontrol.launch_dependents` / `griddepcontrol.wait` 两条 PTX 指令控制 |
| **PTX** | NVIDIA 的低层 GPU 指令语言（虚拟 ISA） |
| **wave quantization** | 工作量无法在 SM 间均分导致的尾部空闲 |
| **persistent kernel** | 线程块常驻不退出、在内部依次执行多个算子的 kernel 写法；megakernel 是其极端形式 |
| **wgmma / tcgen05** | Hopper / Blackwell 的 tensor core 异步 GEMM 指令；前者累加在寄存器，后者在 tensor memory |
| **cta_group** | Blackwell tensor core 指令的 CTA 分组模式（单 CTA / 成对 CTA），PTX 禁止在一个 kernel 内混用 |
| **ExternKernel** | Inductor 对 cuBLAS / 自定义算子等外部实现的表示，对其融合机制不透明 |
| **fake tensor** | 只携带 shape/dtype/stride 元信息、不分配实际数据的张量，用于图捕获 |
| **phase-ordering problem** | 编译器优化的施加顺序影响最终性能上限的经典问题 |

---

## 参考

- 原文：Last year we built megakernels. This year we deleted them: The road to Together Compiler — <https://www.together.ai/blog/road-to-together-compiler>
- Together Compiler: Continual Compilation for AI inference（配套产品介绍与 Tiered Persistent Engine）— <https://www.together.ai/blog>
- Megakernels（Hazy Research，原始 megakernel 工作）— <https://hazyresearch.stanford.edu/blog/2025-05-27-no-bubbles>
- ThunderKittens — <https://github.com/HazyResearch/ThunderKittens>
- FlashAttention — <https://arxiv.org/abs/2205.14135>
- PyTorch 2 / TorchDynamo + Inductor 论文 — <https://pytorch.org/assets/pytorch2-2.pdf>
- CUDA Programming Guide，Programmatic Dependent Launch 一节 — <https://docs.nvidia.com/cuda/cuda-c-programming-guide/#programmatic-dependent-launch-and-synchronization>
- CUDA Graphs — <https://developer.nvidia.com/blog/cuda-graphs/>
- CUPTI（NVIDIA 底层 profiling 接口）— <https://docs.nvidia.com/cupti/>
- FlashInfer — <https://github.com/flashinfer-ai/flashinfer>
- Rich Sutton, The Bitter Lesson — <http://www.incompleteideas.net/IncIdeas/BitterLesson.html>
