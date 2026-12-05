# NVIDIA 官方博客与开发者技术博客汇总（2011–2026）

> 抓取日期：2026-12-05。来源是两个站点的站点地图，以及每篇文章页面上的标题、发布时间和官方摘要。
>
> - **开发者技术博客**（developer.nvidia.com/blog）：全部 **4,922 篇**，从 2011-06 到 2026-12-04。
> - **官方博客**（blogs.nvidia.com）：站点地图列出 2,347 篇，其中 16 个条目已失效（重定向到术语表、图片、标签或分类页，或返回 403），实收 **2,331 篇**。站点地图基本只保留 2021 年 8 月以后的文章；更早的只有 62 篇，大多是长期保留的科普。
>
> 合计 **7,253 篇**。不包括：新闻稿站 nvidianews.nvidia.com、research.nvidia.com 的论文页、产品文档和论坛。

## 怎么读

- 每篇一条：日期、原文标题（链接）、一句中文摘要。每个年度文件开头有“这一年的主线”，下面按月分组。
- 摘要依据每篇的官方摘要和标题，**不是全文精读或翻译**，数字和结论以原文为准。
- 两个博客分工不同：开发者博客是技术教程、SDK 发布和性能文章；官方博客面向大众，是发布会、合作、客户案例和每周栏目（GFN Thursday 云游戏、In the NVIDIA Studio 创作者、AI Podcast、AI Decoded / RTX AI Garage、Nemotron Labs、Into the Omniverse、NVIDIA Life 员工故事）。
- NVIDIA 会把旧文章的标题改成产品现名，见下面的“产品改名对照”。
- 开发者博客有约 17 组同一篇文章以两个 URL 发布（集中在 2017 年下半年），摘要里标为“重复发布”。

## 文件

### 开发者技术博客（developer.nvidia.com/blog）

| 文件 | 内容 | 篇数 |
|---|---|---|
| [2011–2014](developer-2011-2014.md) | CUDA 教程、统一内存、cuDNN 诞生 | 105 |
| [2015](developer-2015.md) | 深度学习登场、CUDA 7、Jetson TX1 | 147 |
| [2016](developer-2016.md) | Pascal、CUDA 8、GIE 改名 TensorRT | 230 |
| [2017](developer-2017.md) | Volta 与 Tensor Core、DGX-1、Metropolis | 231 |
| [2018](developer-2018.md) | Turing 与 RTX 光追、推理服务器、RAPIDS、Clara、Isaac | 346 |
| [2019](developer-2019.md) | 光追生态、BERT 与对话式 AI、CUDA-X | 388 |
| [2020](developer-2020.md) | Ampere / A100、Merlin、Omniverse 抢先体验、DOCA | 526 |
| [2021](developer-2021.md) | 发文最多的一年：RAPIDS、Omniverse、Morpheus、cuQuantum | 654 |
| [2022](developer-2022.md) | Hopper、Grace、开源 GPU 内核模块、语音 AI | 418 |
| [2023](developer-2023.md) | 生成式 AI：NeMo、TensorRT-LLM、AI 红队 | 374 |
| [2024](developer-2024.md) | NIM、RAG 与 agent、Blackwell | 532 |
| [2025](developer-2025.md) | 推理模型、Dynamo、物理 AI、CUDA Tile | 547 |
| [2026](developer-2026.md) | agent、Vera Rubin、AI 工厂运维、CUDA Rust | 424 |

### 官方博客（blogs.nvidia.com）

| 文件 | 内容 | 篇数 |
|---|---|---|
| [2012–2020](corporate-2012-2020.md) | 站点地图仅存的科普和少数事件文章 | 62 |
| [2021](corporate-2021.md) | 8 月起：Omniverse 与元宇宙、GTC 秋季 | 191 |
| [2022](corporate-2022.md) | Hopper、DRIVE Orin 车型潮、RTX 40 | 438 |
| [2023](corporate-2023.md) | ChatGPT 之后：DGX Cloud、GH200、OpenUSD 联盟 | 422 |
| [2024](corporate-2024.md) | Blackwell 与 NIM、主权 AI、收购 Run:ai | 466 |
| [2025](corporate-2025.md) | agentic AI、AI 工厂、与 OpenAI 的 10 吉瓦合作 | 405 |
| [2026](corporate-2026.md) | Vera Rubin、agent、RTX Spark、收购 Hugging Face | 347 |

## 数量分布

| 年份 | 开发者博客 | 官方博客 | 合计 |
|---|---|---|---|
| 2011 | 2 | 0 | 2 |
| 2012 | 20 | 1 | 21 |
| 2013 | 31 | 1 | 32 |
| 2014 | 52 | 1 | 53 |
| 2015 | 147 | 1 | 148 |
| 2016 | 230 | 5 | 235 |
| 2017 | 231 | 1 | 232 |
| 2018 | 346 | 9 | 355 |
| 2019 | 388 | 26 | 414 |
| 2020 | 526 | 17 | 543 |
| 2021 | 654 | 191 | 845 |
| 2022 | 418 | 438 | 856 |
| 2023 | 374 | 422 | 796 |
| 2024 | 532 | 466 | 998 |
| 2025 | 547 | 405 | 952 |
| 2026（截至 12-05） | 424 | 347 | 771 |
| 合计 | 4,922 | 2,331 | 7,253 |

开发者博客在 2021 年达到高峰（654 篇），2022–2023 回落，2024 年起回升。它自带的分类标签也显示了重心转移：2011–2017 年以“仿真/建模/设计”和“计算机视觉”为主；2023–2026 年“Agentic AI / Generative AI”标签出现在 47% 的文章上，“数据中心/云”占 30%。官方博客 2020 年及以前的数字不代表真实发文量（见文件说明）。

## 架构与平台时间线（开发者博客里的标志性文章）

| 时间 | 架构 / 平台 | 博客里的标志性文章 |
|---|---|---|
| 2013-11 | CUDA 6 统一内存 | [Unified Memory in CUDA 6](https://developer.nvidia.com/blog/unified-memory-in-cuda-6/) |
| 2014-03 | NVLink、Pascal 路线图首次公布 | [NVLink, Pascal and Stacked Memory](https://developer.nvidia.com/blog/nvlink-pascal-stacked-memory-feeding-appetite-big-data/) |
| 2014-09 | cuDNN | [Accelerate Machine Learning with the cuDNN Deep Neural Network Library](https://developer.nvidia.com/blog/accelerate-machine-learning-cudnn-deep-neural-network-library/) |
| 2016-04 | Pascal（P100、NVLink、HBM2） | [Inside Pascal](https://developer.nvidia.com/blog/inside-pascal/) |
| 2017-05 | Volta、Tensor Core、CUDA 9 | [CUDA 9 Features Revealed](https://developer.nvidia.com/blog/cuda-9-features-revealed/) |
| 2018-03 / 09 | RTX 实时光追、Turing | [Introduction to NVIDIA RTX and DirectX Ray Tracing](https://developer.nvidia.com/blog/introduction-nvidia-rtx-directx-ray-tracing/)、[NVIDIA Turing Architecture In-Depth](https://developer.nvidia.com/blog/nvidia-turing-architecture-in-depth/) |
| 2020-05 | Ampere（A100、TF32、MIG） | [NVIDIA Ampere Architecture In-Depth](https://developer.nvidia.com/blog/nvidia-ampere-architecture-in-depth/) |
| 2022-03 | Hopper（H100、Transformer Engine、FP8） | [NVIDIA Hopper Architecture In-Depth](https://developer.nvidia.com/blog/nvidia-hopper-architecture-in-depth/) |
| 2022-11 | Grace Hopper 超级芯片 | [NVIDIA Grace Hopper Superchip Architecture In-Depth](https://developer.nvidia.com/blog/nvidia-grace-hopper-superchip-architecture-in-depth/) |
| 2024-03 | Blackwell（GB200 NVL72） | [NVIDIA GB200 NVL72 Delivers Trillion-Parameter LLM Training and Real-Time Inference](https://developer.nvidia.com/blog/nvidia-gb200-nvl72-delivers-trillion-parameter-llm-training-and-real-time-inference/) |
| 2025-08 | Blackwell Ultra（GB300） | [Inside NVIDIA Blackwell Ultra](https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/) |
| 2026-01 / 07 | Vera Rubin 平台、Rubin GPU | [Inside the NVIDIA Vera Rubin Platform](https://developer.nvidia.com/blog/inside-the-nvidia-rubin-platform-six-new-chips-one-ai-supercomputer/)、[Inside NVIDIA Rubin GPU Architecture](https://developer.nvidia.com/blog/inside-nvidia-rubin-gpu-architecture-powering-the-era-of-agentic-ai/) |

## 产品改名对照

NVIDIA 会把旧文章的标题改成产品的现名，所以早年文章的标题里常出现当时还不存在的名字（例如 2018 年的推理服务器文章现在标题写 Triton，2019 年发布的 Jarvis 写成 Riva，2020 年的 SimNet 文章写成 PhysicsNeMo）。本汇总保留网站上的现标题，摘要里必要时注明原名。

| 现名 | 曾用名 | 改名时间（约） |
|---|---|---|
| TensorRT | GPU Inference Engine（GIE） | 2016 |
| Triton Inference Server（现称 Dynamo-Triton） | TensorRT Inference Server | 2020-03 |
| Riva | Jarvis | 2021 |
| TAO Toolkit | Transfer Learning Toolkit（TLT） | 2021 |
| PhysicsNeMo | SimNet → Modulus | 2021 / 2025 |
| CUDA-Q | QODA → CUDA Quantum | 2023 / 2024 |
| Cosmos Nemotron | VILA | 2025-01 |
| Jetson Platform Services | Metropolis Microservices for Jetson | 2024 |
| NVIDIA AI for Media（Maxine 并入其中） | Maxine | 2024 年后 |
| CUDA-X（数据科学库） | RAPIDS 品牌 | 2026-08 |

## 贯穿十五年的几条线（开发者博客）

### 1. CUDA 编程模型：从 C 扩展到 Python、Tile 和 Rust

统一内存（2013）→ C++11、协作组、CUDA Graphs（2015–2019）→ CUDA Python、Numba、nvmath-python（2021–2024）→ CUDA 13 与 CUDA Tile（2025-12，官方称 CUDA 诞生以来最大的更新）→ cuTile 扩展到 C++、Julia，CUDA Rust（2026）。

推荐：[Unified Memory in CUDA 6](https://developer.nvidia.com/blog/unified-memory-in-cuda-6/)、[An Even Easier Introduction to CUDA](https://developer.nvidia.com/blog/even-easier-introduction-cuda/)、[Focus on Your Algorithm—NVIDIA CUDA Tile Handles the Hardware](https://developer.nvidia.com/blog/focus-on-your-algorithm-nvidia-cuda-tile-handles-the-hardware/)、[Introducing CUDA Rust](https://developer.nvidia.com/blog/introducing-cuda-rust-two-tracks-for-writing-gpu-kernels/)

### 2. 推理软件栈：从一个优化器到“AI 工厂操作系统”

GIE / TensorRT（2016）→ TensorRT 推理服务器（今 Triton，2018）→ TensorRT-LLM（2023）→ NIM 推理微服务（2024）→ Dynamo 分布式推理（2025）→ Dynamo 1.0、DSX 平台（2026）。低精度格式一路从 INT8、FP16 走到 FP8、NVFP4。

推荐：[Production Deep Learning with NVIDIA GPU Inference Engine](https://developer.nvidia.com/blog/production-deep-learning-nvidia-gpu-inference-engine/)、[Mastering LLM Techniques: Inference Optimization](https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/)、[NVIDIA NIM Offers Optimized Inference Microservices](https://developer.nvidia.com/blog/nvidia-nim-offers-optimized-inference-microservices-for-deploying-ai-models-at-scale/)、[NVIDIA Dynamo](https://developer.nvidia.com/blog/introducing-nvidia-dynamo-a-low-latency-distributed-inference-framework-for-scaling-reasoning-ai-models/)、[Introducing NVFP4](https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/)

### 3. 数据科学：RAPIDS 的八年

RAPIDS 发布（2018-10）→ Dask、Spark 3.0 加速（2020–2021）→ cuDF 零代码加速 pandas（2024-03）→ Polars GPU 引擎、cuML 零代码加速 scikit-learn（2024–2025）→ 品牌并入 CUDA-X（2026-08）。

推荐：[RAPIDS Accelerates Data Science End-to-End](https://developer.nvidia.com/blog/gpu-accelerated-analytics-rapids/)、[NVIDIA cuDF Accelerates pandas Nearly 150x with Zero Code Changes](https://developer.nvidia.com/blog/rapids-cudf-accelerates-pandas-nearly-150x-with-zero-code-changes/)、[NVIDIA cuML Brings Zero Code Change Acceleration to scikit-learn](https://developer.nvidia.com/blog/nvidia-cuml-brings-zero-code-change-acceleration-to-scikit-learn/)

### 4. 图形：从实时光追到神经渲染

RTX 与 DXR（2018）→ DLSS 2.0（2020）→ 路径追踪进入《Minecraft》《雷神之锤 II》等游戏 → RTX 50 系列神经渲染与 DLSS 4（2025）→ DLSS 4.5、DLSS 5 的 3D 引导神经渲染（2026）。

推荐：[Introduction to NVIDIA RTX and DirectX Ray Tracing](https://developer.nvidia.com/blog/introduction-nvidia-rtx-directx-ray-tracing/)、[DLSS 2.0: A Big Leap in AI Rendering](https://developer.nvidia.com/blog/dlss-2-0-ai-rendering/)、[NVIDIA RTX Neural Rendering Introduces Next Era of AI-Powered Graphics Innovation](https://developer.nvidia.com/blog/nvidia-rtx-neural-rendering-introduces-next-era-of-ai-powered-graphics-innovation/)

### 5. 仿真、数字孪生与物理 AI

Isaac 机器人平台（2018）→ Omniverse 抢先体验（2020）→ OpenUSD 与合成数据（2023）→ Isaac Lab、Project GR00T（2024）→ Cosmos 世界模型、GR00T N1、Newton 物理引擎、Jetson Thor（2025）→ 世界-动作模型、Halos 机器人功能安全、用 agent 搭仿真（2026）。

推荐：[NVIDIA Omniverse Available for Early Access Customers](https://developer.nvidia.com/blog/nvidia-omniverse-available-for-early-access-customers/)、[Advancing Physical AI with NVIDIA Cosmos](https://developer.nvidia.com/blog/advancing-physical-ai-with-nvidia-cosmos-world-foundation-model-platform/)、[Isaac GR00T N1](https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/)、[Announcing Newton](https://developer.nvidia.com/blog/announcing-newton-an-open-source-physics-engine-for-robotics-simulation/)

### 6. 大模型与 agent

Megatron（2020）→ 万亿参数训练（2021）→ NeMo、Guardrails、TensorRT-LLM、LLM agent 入门（2023）→ NIM、RAG、Nemotron（2024）→ 推理模型、NeMo Agent Toolkit、数据飞轮（2025）→ Nemotron 3 / 3.5、agent 技能、OpenShell / NemoClaw 等 agent 运行时与安全（2026）。

推荐：[State-of-the-Art Language Modeling Using Megatron on the NVIDIA A100 GPU](https://developer.nvidia.com/blog/language-modeling-using-megatron-a100-gpu/)、[Introduction to LLM Agents](https://developer.nvidia.com/blog/introduction-to-llm-agents/)、[Run Autonomous, Self-Evolving Agents More Safely with NVIDIA OpenShell](https://developer.nvidia.com/blog/run-autonomous-self-evolving-agents-more-safely-with-nvidia-openshell/)

### 7. AI 安全：红队视角

NVIDIA AI 红队（2023）从 Jupyter 环境、提示注入写起，2025–2026 年转向 agent：agentic 开发工具被反向利用、代码执行风险、AGENTS.md 间接注入、agent 沙箱。

推荐：[Securing LLM Systems Against Prompt Injection](https://developer.nvidia.com/blog/securing-llm-systems-against-prompt-injection/)、[From Assistant to Adversary: Exploiting Agentic AI Developer Tools](https://developer.nvidia.com/blog/from-assistant-to-adversary-exploiting-agentic-ai-developer-tools/)

### 8. 数据中心：从 DGX-1 到 AI 工厂

DGX-1（2017）→ Magnum IO、BlueField DPU 与 DOCA（2019–2020）→ Grace、Spectrum-X（2022–2023）→ 800 VDC 供电、共封装光学、NVLink Fusion（2025）→ Vera Rubin、DSX 平台、按每瓦 token 计的能效（2026）。

推荐：[NVIDIA DGX-1: The Fastest Deep Learning System](https://developer.nvidia.com/blog/dgx-1-fastest-deep-learning-system/)、[Programming the Entire Data Center Infrastructure with the NVIDIA DOCA SDK](https://developer.nvidia.com/blog/programming-the-entire-data-center-infrastructure-with-the-nvidia-doca-sdk/)、[NVIDIA 800 VDC Architecture](https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/)

### 9. 行业平台

医疗（Clara 2018 → MONAI 2020 → BioNeMo 2023）、电信（Aerial 2019 → AI-RAN、6G 数字孪生）、量子（cuQuantum 2021 → CUDA-Q → Ising 量子校准与纠错模型 2026）、气候（Earth-2 2024 起，FourCastNet 3 于 2025）、自动驾驶（DRIVE → Alpamayo 推理模型 2026）。

推荐：[Announcing the NVIDIA Clara Platform](https://developer.nvidia.com/blog/announcing-the-nvidia-clara-platform-bringing-ai-to-the-next-generation-of-medical-instruments/)、[NVIDIA Announces Aerial](https://developer.nvidia.com/blog/cubb-software-defined-stack-for-telco/)、[Introducing NVIDIA CUDA-Q](https://developer.nvidia.com/blog/introducing-cuda-quantum-the-platform-for-hybrid-quantum-classical-computing/)、[NVIDIA Ising](https://developer.nvidia.com/blog/nvidia-ising-introduces-ai-powered-workflows-to-build-fault-tolerant-quantum-systems/)、[Building Autonomous Vehicles That Reason with NVIDIA Alpamayo](https://developer.nvidia.com/blog/building-autonomous-vehicles-that-reason-with-nvidia-alpamayo/)

## 官方博客：几条线

### 1. 发布会节奏

官方博客的骨架是一年四次的大型发布：CES（1 月）、GTC（3 月；2022 年及以前还有秋季 GTC）、COMPUTEX（5–6 月）、SIGGRAPH（7–8 月），2025 年起又有 GTC 巴黎、华盛顿、台北、柏林等地区场。每次都有一篇主题演讲回顾，加上十几篇当天的配套发布。

推荐：[Keynote Wrap-Up: Turning Data Centers into ‘AI Factories’（2022）](https://blogs.nvidia.com/blog/ai-factories-hopper-h100-nvidia-ceo-jensen-huang/)、[GTC Keynote Wrap-Up: NVIDIA to Bring AI to Every Industry（2023）](https://blogs.nvidia.com/blog/gtc-keynote-spring-2023/)、[GTC Wrap-Up: ‘We Created a Processor for the Generative AI Era’（2024）](https://blogs.nvidia.com/blog/2024-gtc-keynote/)、[GTC 2025 – Announcements and Live Updates](https://blogs.nvidia.com/blog/nvidia-keynote-at-gtc-2025-ai-news-live-updates/)、[NVIDIA Rubin Platform, Open Models, Autonomous Driving（CES 2026）](https://blogs.nvidia.com/blog/2026-ces-special-presentation/)

### 2. 叙事：从“AI 工厂”到“五层蛋糕”

2022 年主题演讲提出把数据中心变成“AI 工厂” → 2025 年“AI 工厂”成为高频词，配套 Mission Control、Omniverse AI 工厂蓝图、800 VDC 供电 → 2026 年用“每 token 成本”“每瓦性能”衡量 AI 工厂，黄仁勋把 AI 概括为能源、芯片、基础设施、模型、应用的“五层蛋糕”，AI 工厂算力被包装成可投资的资产类别。

推荐：[AI Factories Are Redefining Data Centers（2025）](https://blogs.nvidia.com/blog/ai-factory/)、[Rethinking AI TCO: Why Cost per Token Is the Only Metric That Matters（2026）](https://blogs.nvidia.com/blog/lowest-token-cost-ai-factories/)、[AI Is a 5-Layer Cake（2026）](https://blogs.nvidia.com/blog/ai-5-layer-cake/)、[NVIDIA AI Factory Compute Is Becoming an Investable Asset Class（2026）](https://blogs.nvidia.com/blog/nvidia-ai-factory-compute/)

### 3. 主权 AI 与政策

“每个国家都需要 AI”（2024-02 世界政府峰会）→ 日本、印度、印尼、丹麦、东南亚（2024）→ 英国、法国、德国、意大利、韩国 26 万块 GPU（2025）→ 欧洲多国的 AI 云和开放模型（2026）。政策上，2025 年先后批评“AI 扩散规则”、宣布在美国本土制造 AI 超算、声明芯片里不会有后门或断路开关；2025–2026 年参与美国能源部“创世纪计划”。

推荐：[NVIDIA CEO: Every Country Needs AI](https://blogs.nvidia.com/blog/world-governments-summit/)、[NVIDIA Statement on the Biden Administration’s Misguided 'AI Diffusion' Rule](https://blogs.nvidia.com/blog/ai-policy/)、[No Backdoors. No Kill Switches. No Spyware.](https://blogs.nvidia.com/blog/no-backdoors-no-kill-switches-no-spyware/)、[Korea Joins AI Industrial Revolution](https://blogs.nvidia.com/blog/korea-ai-apec-ceo-summit/)

### 4. 并购与大合作

Mellanox 收购完成（2020-04）→ 宣布收购 Arm（2020-09，交易于 2022 年初终止）→ 收购 Run:ai（2024-04，2026 年开源）→ 与 OpenAI 至少 10 吉瓦的部署（2025-09）→ 微软、NVIDIA、Anthropic 三方合作（2025-11）→ 收购 Slurm 开发商 SchedMD（2025-12）→ 宣布收购 Hugging Face（2026-09）。

推荐：[Letter From Jensen: Building the New NVIDIA Together](https://blogs.nvidia.com/blog/building-the-new-nvidia-together/)、[NVIDIA, OpenAI Announce 'the Biggest AI Infrastructure Deployment in History'](https://blogs.nvidia.com/blog/openai-nvidia/)、[Microsoft, NVIDIA and Anthropic Announce Strategic Partnerships](https://blogs.nvidia.com/blog/microsoft-nvidia-anthropic-announce-partnership/)、[NVIDIA to Acquire Hugging Face](https://blogs.nvidia.com/blog/nvidia-to-acquire-hugging-face/)

### 5. 科普栏目

“What Is …”系列是官方博客里存活最久的内容，适合入门：从 CUDA、深度学习到 Transformer、扩展定律和 token。

推荐：[What Is a Transformer Model?](https://blogs.nvidia.com/blog/what-is-a-transformer-model/)、[How Scaling Laws Drive Smarter, More Powerful AI](https://blogs.nvidia.com/blog/ai-scaling-laws/)、[What Are AI Tokens?](https://blogs.nvidia.com/blog/ai-tokens-explained/)、[CUDA at 20](https://blogs.nvidia.com/blog/20-years-cuda/)

## 局限

- 摘要只依据官方摘要和标题，没有逐篇读全文；少数官方摘要只是营销语，对应的摘要也就比较空。
- 官方博客 2021 年 8 月以前的文章大多不在站点地图中，这部分不完整；开发者博客没有这个问题。
- 标题是网站当前的标题，早年文章的产品名可能已被改成现名。
- 2026 年数据截至抓取日（开发者博客最后一篇 12-04，官方博客最后一篇 12-03）。
