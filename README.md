# LLM-notes
For recording useful knowledge about LLMs and computers.

## Index

### 硬件 / Hardware
- [芯片间互联技术概览](chip-interconnect/chip-interconnect-overview.md) — 3D 堆叠、2.5D/Chiplet、铜 SerDes、无线耦合、晶圆级集成与光互连的优缺点对比
- [Hot Chips 2026 报告汇总](hot-chips-2026/hot-chips-2026-summary.md) — 48 个报告（26 正会 + 1 keynote + 10 tutorial + 11 poster）的中文摘要，按 session 整理，含贯穿全会的主线归纳
- EE273 数字系统工程（Stanford 课程笔记）
    - [课程总览与讲次目录](ee273-digital-systems-engineering/index.md) — Dally 2001 年冬季学期 16 讲讲义的中文笔记：导线、噪声、信号传输、时序与同步、电源分配
    - [第 1 讲 数字系统工程导论](ee273-digital-systems-engineering/lec01-introduction.md)
    - [第 2 讲 导线](ee273-digital-systems-engineering/lec02-wires.md)
    - [第 3 讲 导线（续）：多点总线、平衡线与测量](ee273-digital-systems-engineering/lec03-wires-concluded.md)
    - [第 4 讲 数字系统中的噪声](ee273-digital-systems-engineering/lec04-noise.md)
    - [第 5 讲 回流串扰、码间干扰与噪声管理](ee273-digital-systems-engineering/lec05-return-crosstalk-isi-noise-budget.md)
    - [第 6 讲 信号传输入门](ee273-digital-systems-engineering/lec06-signaling-intro.md)
    - [第 7 讲 信号传输（二）](ee273-digital-systems-engineering/lec07-signaling-part-two.md)
    - [第 8 讲 高级信号传输](ee273-digital-systems-engineering/lec08-advanced-signaling.md)
    - [第 9 讲 时序基础](ee273-digital-systems-engineering/lec09-timing.md)
    - [第 10 讲 闭环时序](ee273-digital-systems-engineering/lec10-closed-loop-timing.md)
    - [第 11 讲 时钟分配](ee273-digital-systems-engineering/lec11-clock-distribution.md)
    - [第 12 讲 同步](ee273-digital-systems-engineering/lec12-synchronization.md)
    - [第 13 讲 同步器设计](ee273-digital-systems-engineering/lec13-synchronizer-design.md)
    - [第 14 讲 片外电源分配](ee273-digital-systems-engineering/lec14-off-chip-power.md)
    - [第 15 讲 片上电源分配](ee273-digital-systems-engineering/lec15-on-chip-power.md)
    - [第 16 讲 总结与课程项目讲评](ee273-digital-systems-engineering/lec16-wrap-up.md)
- ECEN 720 高速链路电路与系统（Texas A&M 课程笔记）
    - [课程总览与讲次目录](ecen720-high-speed-links/index.md) — Palermo 2025 年春季学期 16 讲讲义的中文笔记：信道、调制、均衡、收发电路、时钟、Chiplet 互联与光收发器
    - [第 1 讲 课程介绍](ecen720-high-speed-links/lec01-introduction.md)
    - [第 2 讲 信道元件、导线与传输线](ecen720-high-speed-links/lec02-channels.md)
    - [第 3 讲 时域反射与 S 参数信道模型](ecen720-high-speed-links/lec03-tdr-sparameters.md)
    - [第 4 讲 信道脉冲模型与调制方式](ecen720-high-speed-links/lec04-pulse-model-modulation.md)
    - [第 5 讲 端接、发送驱动器与复用器电路](ecen720-high-speed-links/lec05-termination-tx-driver.md)
    - [第 6 讲 接收电路](ecen720-high-speed-links/lec06-rx-circuits.md)
    - [第 7 讲 均衡概述与发送端 FIR 均衡](ecen720-high-speed-links/lec07-equalization-tx-fir.md)
    - [第 8 讲 接收端 FIR、CTLE、DFE 与自适应均衡](ecen720-high-speed-links/lec08-rx-equalization.md)
    - [第 9 讲 噪声源](ecen720-high-speed-links/lec09-noise-sources.md)
    - [第 10 讲 抖动](ecen720-high-speed-links/lec10-jitter.md)
    - [第 11 讲 时钟架构与 PLL](ecen720-high-speed-links/lec11-clocking-plls.md)
    - [第 12 讲 时钟数据恢复（CDR）](ecen720-high-speed-links/lec12-cdrs.md)
    - [第 13 讲 前向时钟去偏斜电路](ecen720-high-speed-links/lec13-forwarded-clock-deskew.md)
    - [第 14 讲 时钟分配技术](ecen720-high-speed-links/lec14-clock-distribution.md)
    - [第 15 讲 裸片间（Die-to-Die）收发器](ecen720-high-speed-links/lec15-die-to-die.md)
    - [第 16 讲 光收发器](ecen720-high-speed-links/lec16-optical-transceivers.md)
- ECEN 689 光互连电路与系统（Texas A&M 课程笔记）
    - [课程总览与讲次目录](ecen689-optical-interconnects/index.md) — Palermo 2022 年春季学期 14 讲讲义的中文笔记：光纤信道、光电探测器、接收机分析、TIA/LA、VCSEL/MZM/EAM/环形调制器发送机、激光源
    - [第 1 讲 课程介绍](ecen689-optical-interconnects/lec01-introduction.md)
    - [第 2 讲 光信道](ecen689-optical-interconnects/lec02-optical-channels.md)
    - [第 3 讲 光电探测器](ecen689-optical-interconnects/lec03-photodetectors.md)
    - [第 4 讲 光接收机分析](ecen689-optical-interconnects/lec04-rx-analysis.md)
    - [第 5 讲 跨阻放大器（TIA）](ecen689-optical-interconnects/lec05-tias.md)
    - [第 6 讲 限幅放大器（LA）](ecen689-optical-interconnects/lec06-limiting-amplifiers.md)
    - [第 7 讲 光发送机分析](ecen689-optical-interconnects/lec07-tx-analysis.md)
    - [第 8 讲 VCSEL 发送机](ecen689-optical-interconnects/lec08-vcsel-tx.md)
    - [第 9 讲 马赫-曾德尔调制器（MZM）发送机](ecen689-optical-interconnects/lec09-mzm-tx.md)
    - [第 10 讲 电吸收调制器（EAM）发送机](ecen689-optical-interconnects/lec10-eam-tx.md)
    - [第 11 讲 环形谐振调制器（RRM）发送机](ecen689-optical-interconnects/lec11-rrm-tx.md)
    - [第 12 讲 激光源](ecen689-optical-interconnects/lec12-laser-sources.md)
    - [第 13 讲 基于监测的微波光子自动调谐系统](ecen689-optical-interconnects/lec13-microwave-photonics.md)
    - [第 14 讲 带线性化的模拟 MZM 驱动器](ecen689-optical-interconnects/lec14-linear-mzm-driver.md)
- MIT 6.776 高速通信电路（MIT OCW 课程笔记）
    - [课程总览与讲次目录](mit6776-high-speed-communication-circuits/index.md) — Lee 与 Perrott 2005 年春季学期 21 讲讲义的中文笔记：收发机架构、S 参数与 Smith 圆图、宽带/窄带放大器、噪声与 LNA、VCO 与相位噪声、混频器、功放、小数分频频率合成器
    - [第 1 讲 通信系统概览](mit6776-high-speed-communication-circuits/lec01-communication-systems.md)
    - [第 2 讲 收发机架构](mit6776-high-speed-communication-circuits/lec02-transceiver-architectures.md)
    - [第 3 讲 波导与传输线](mit6776-high-speed-communication-circuits/lec03-transmission-lines.md)
    - [第 4 讲 S 参数与阻抗变换器](mit6776-high-speed-communication-circuits/lec04-sparameters-impedance-transformers.md)
    - [第 5 讲 广义反射系数与 Smith 圆图](mit6776-high-speed-communication-circuits/lec05-smith-chart.md)
    - [第 6 讲 MOS 管、无源器件与宽带放大器的增益带宽问题](mit6776-high-speed-communication-circuits/lec06-mos-passives-gbw.md)
    - [第 7 讲 高频宽带放大器](mit6776-high-speed-communication-circuits/lec07-broadband-amplifiers.md)
    - [第 8 讲 宽带放大器（续）](mit6776-high-speed-communication-circuits/lec08-broadband-amplifiers-cont.md)
    - [第 9 讲 宽带放大器的增强技术与窄带放大器](mit6776-high-speed-communication-circuits/lec09-enhancement-narrowband.md)
    - [第 10 讲 放大器中的噪声建模](mit6776-high-speed-communication-circuits/lec10-noise-modeling.md)
    - [第 11 讲 噪声系数与放大器非线性的影响](mit6776-high-speed-communication-circuits/lec11-noise-figure-nonlinearity.md)
    - [第 12 讲 低噪声放大器（LNA）](mit6776-high-speed-communication-circuits/lec12-lna.md)
    - [第 13 讲 LNA 设计实例与新技术](mit6776-high-speed-communication-circuits/lec13-lna-examples.md)
    - [第 14 讲 压控振荡器（VCO）](mit6776-high-speed-communication-circuits/lec14-vco.md)
    - [第 15 讲 VCO 实例与混频器](mit6776-high-speed-communication-circuits/lec15-vco-examples-mixers.md)
    - [第 16 讲 混频器（续）](mit6776-high-speed-communication-circuits/lec16-mixers.md)
    - [第 17 讲 VCO 中的噪声](mit6776-high-speed-communication-circuits/lec17-vco-noise.md)
    - [第 18 讲 功率放大器基础（ABC's of Power Amplifiers）](mit6776-high-speed-communication-circuits/lec18-power-amplifiers.md)
    - [第 21 讲 锁相环与整数分频频率合成器概览](mit6776-high-speed-communication-circuits/lec21-pll-integer-n.md)
    - [第 22 讲 整数与小数分频频率合成器的噪声](mit6776-high-speed-communication-circuits/lec22-synthesizer-noise.md)
    - [第 23 讲 小数分频频率合成器的设计与带宽扩展](mit6776-high-speed-communication-circuits/lec23-fractional-n-design.md)

### 操作系统 / Operating System
- [Linux 内核的构成（入门版）](linux-kernel/linux-kernel-architecture.md) — 用户态与内核态、系统调用、五大子系统（调度/内存/VFS/网络/驱动）、宏内核与模块、源码目录与学习路线
- MIT 6.S081 操作系统工程（MIT 课程笔记）
    - [学习 TODO（2021 秋）](mit6s081-operating-system-engineering/TODO.md) — 25 讲与 10 个 xv6 实验的学习清单，附讲义、视频与预习阅读链接
- Linux 内核整体设计与子系统详解
    - [总览：整体设计思想与系列目录](linux-kernel/index.md) — 分层结构、宏内核与模块、ops 表 + container_of、机制与策略分离、执行上下文、各子系统如何协作
    - [第 1 篇 启动与初始化](linux-kernel/01-boot-and-init.md)
    - [第 2 篇 系统调用与内核入口](linux-kernel/02-syscall-and-entry.md)
    - [第 3 篇 进程管理与调度](linux-kernel/03-process-and-scheduling.md)
    - [第 4 篇 内存管理](linux-kernel/04-memory-management.md)
    - [第 5 篇 中断、延迟工作与时间](linux-kernel/05-interrupts-and-time.md)
    - [第 6 篇 并发与同步](linux-kernel/06-synchronization.md)
    - [第 7 篇 VFS 与文件系统](linux-kernel/07-vfs-and-filesystems.md)
    - [第 8 篇 块设备层与 I/O](linux-kernel/08-block-layer-and-io.md)
    - [第 9 篇 网络协议栈](linux-kernel/09-networking-stack.md)
    - [第 10 篇 设备驱动模型](linux-kernel/10-device-driver-model.md)
    - [第 11 篇 进程间通信与信号](linux-kernel/11-ipc-and-signals.md)
    - [第 12 篇 安全、命名空间与 cgroup](linux-kernel/12-security-and-containers.md)
    - [第 13 篇 观测与调试](linux-kernel/13-tracing-and-debugging.md)

### 金融 / Finance
- [量化交易核心概念入门教程](quant-trading/quant-trading-basics.md) — 量化流程、数据偏差、Alpha/Beta、因子与 IC、常见策略、回测陷阱、绩效指标、组合风控与执行，附双均线示例代码
- [沪深 300 指数观察与双均线回测](quant-trading/hs300-ma-guide.md) — Python 入门示例，获取指数日线、生成信号并与买入持有基准比较
- [NVDA 简单买卖规则研究](quant-trading/nvda-strategy-research.md) — 2024 年以来的规则迭代与代码，含历史跑赢候选、参数敏感性及失败记录
- 《打开量化投资的黑箱》读书笔记
    - [《打开量化投资的黑箱》导读](inside-the-black-box/index.md) — Rishi Narang 著（第 2 版），全书框架与章节目录
    - [第 1 章 关注量化交易的原因](inside-the-black-box/ch01-why-quant-matters.md)
    - [第 2 章 量化交易简介](inside-the-black-box/ch02-intro-to-quant-trading.md)
    - [第 3 章 阿尔法模型：宽客如何盈利](inside-the-black-box/ch03-alpha-models.md)
    - [第 4 章 风险模型](inside-the-black-box/ch04-risk-models.md)
    - [第 5 章 交易成本模型](inside-the-black-box/ch05-transaction-cost-models.md)
    - [第 6 章 投资组合构建模型](inside-the-black-box/ch06-portfolio-construction.md)
    - [第 7 章 执行模型](inside-the-black-box/ch07-execution.md)
    - [第 8 章 数据](inside-the-black-box/ch08-data.md)
    - [第 9 章 研究](inside-the-black-box/ch09-research.md)
    - [第 10 章 量化策略的风险内生性](inside-the-black-box/ch10-inherent-risks.md)
    - [第 11 章 对量化交易的批评](inside-the-black-box/ch11-criticisms.md)
    - [第 12 章 评估宽客和量化交易策略](inside-the-black-box/ch12-evaluating-quants.md)
    - [第 13 章 高速及高频交易概要](inside-the-black-box/ch13-intro-to-hft.md)
    - [第 14 章 高速交易](inside-the-black-box/ch14-high-speed-trading.md)
    - [第 15 章 高频交易](inside-the-black-box/ch15-high-frequency-trading.md)
    - [第 16 章 关于高频交易的争论](inside-the-black-box/ch16-hft-controversy.md)
    - [第 17 章 量化交易的展望](inside-the-black-box/ch17-future.md)

### 分布式训练 / Distributed Training
- [分层分片数据并行（HSDP）的设计原理](hsdp/hsdp-design-principles.md) — 相对 FSDP2 省掉哪些拷贝、三级 ZeRO 分片、两段梯度归约、对称内存通信、梯度直写，以及显存统计、空分组脏数据、FP64 热路径等坑
- [NCCL 与 RDMA 学习记录](nccl/nccl-rdma-notes.md) — 基于 NCCL v2.32.6 源码的问答：NCCL 能力与 API、RDMA/Verbs/Fabric 概念、GDR / GDRCopy / GDAKI / Data Direct 的关系与性能对比、跨节点与节点内的实际通信路径

### 推理优化 / Inference Optimization
- [从 Megakernel 到 Agent 编译器：Together Compiler 的三段弯路](inference-optimization/together-compiler.md) — Torch Inductor 的启发式与 benchmark 失真、megakernel 收益拆解（CUDA Graphs + PDL 恢复 98%）、persistent kernel 的硬件僵化，以及 BlockIR 与专家脚手架被消融掉的全过程

### AI 公司动态 / AI Labs
- Anthropic 官方博客汇总（2021–2026）
    - [总览：范围、模型时间线与八条主线](anthropic-blog/index.md) — anthropic.com 新闻与研究栏目全部 509 篇文章的中文摘要索引，含模型时间线、安全治理/可解释性/对齐/agent 工程/网络安全/经济研究/政策/资本八条主线与推荐阅读
    - [2021–2023：从安全研究所到 Claude 2.1](anthropic-blog/2021-2023.md)
    - [2024：Claude 3 家族、可解释性突破与 Agent 起步](anthropic-blog/2024.md)
    - [2025：推理模型、Claude Code 与 Agent 时代](anthropic-blog/2025.md)
    - [2026：从编码 Agent 到科学发现与社会冲击](anthropic-blog/2026.md)
    - [专题与独立页面](anthropic-blog/features-and-essays.md)
- OpenAI 官方博客汇总（2015–2026）
    - [总览：来源方法、十年八条主线与里程碑](openai-blog/index.md) — openai.com 新闻/博客栏目全部 1521 篇文章的中文摘要索引，含研究重心、算力与芯片、对齐路线、产品商业化、组织治理、政策、网络安全、AI 做科研八条主线和 45 个里程碑
    - [2015–2019：非营利研究所、强化学习与 GPT-2](openai-blog/2015-2019.md)
    - [2020–2022：GPT-3、API 与 ChatGPT 发布](openai-blog/2020-2022.md)
    - [2023：GPT-4、超级对齐与董事会风波](openai-blog/2023.md)
    - [2024：GPT-4o、Sora 与 o1 推理模型](openai-blog/2024.md)
    - [2025：Stargate、智能体元年与 GPT-5](openai-blog/2025.md)
    - [2026 上半年：GPT-5.5、Codex 与 AI 做科研](openai-blog/2026-h1.md)
    - [2026 下半年：GPT-6、ChatGPT Work 与网络安全](openai-blog/2026-h2.md)
- OpenAI 里程碑精读（47 篇原文逐篇总结）
    - [2015–2019：成立、Gym、RLHF 雏形、PPO、GPT-1/2、利润封顶、Dota、微软投资](openai-blog/milestones/2015-2019.md) — 通读原文后的详细总结：一句话概括、核心内容（数字出自原文）与放回十年脉络的解读
    - [2020–2022：缩放定律、GPT-3、API、CLIP/DALL·E、Codex、InstructGPT、Whisper、ChatGPT](openai-blog/milestones/2020-2022.md)
    - [2023–2024：GPT-4、超级对齐、DevDay、董事会风波、Sora、GPT-4o、o1、改制提案](openai-blog/milestones/2023-2024.md)
    - [2025：Stargate、Operator、deep research、o3、Codex 智能体、gpt-oss、GPT-5、资本重组](openai-blog/milestones/2025.md)
    - [2026：广告、1100 亿融资、GPT-5.4→6.2、S-1、dots、网络能力达“关键”级](openai-blog/milestones/2026.md)
