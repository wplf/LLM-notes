# OpenAI 博客全量汇总（2015–2026）

> 整理日期：2026-12-05。收录 openai.com 新闻/博客栏目从 2015-12-11 的成立宣言到 2026-12-04 的全部 1521 篇文章，每篇一句中文摘要，按时期分成 7 个文件。

## 分期目录

| 文件 | 时期特征 |
|---|---|
| [2015–2019](2015-2019.md) | 非营利研究所时期：强化学习、机器人、Dota 2、GPT-1/GPT-2、RLHF 雏形 |
| [2020–2022](2020-2022.md) | GPT-3 与 API 商业化、CLIP/DALL·E/Codex、InstructGPT，以 ChatGPT 发布收尾 |
| [2023](2023.md) | GPT-4、ChatGPT 产品化、超级对齐与 Preparedness、11 月董事会风波 |
| [2024](2024.md) | GPT-4o、Sora、o1 推理模型、Model Spec、威胁情报报告、改制方案 |
| [2025](2025.md) | Stargate 与算力合同、GPT-4.5→GPT-5.2、智能体产品（Operator/Codex/agent）、资本重组 |
| [2026 上半年](2026-h1.md) | GPT-5.3→5.5、Codex 应用、AI 做科研、Daybreak 网络安全、对齐研究博客 |
| [2026 下半年](2026-h2.md) | GPT-5.6→GPT-6.2、ChatGPT Work 与 dots、广告业务、“关键”级网络能力 |

另有 **里程碑精读**：把下文「关键里程碑」表里的 47 篇原文逐篇读完后写的详细总结，每篇包括一句话概括、核心内容（数字均出自原文）和放回十年脉络的解读，分 5 个文件：[2015–2019](milestones/2015-2019.md)、[2020–2022](milestones/2020-2022.md)、[2023–2024](milestones/2023-2024.md)、[2025](milestones/2025.md)、[2026](milestones/2026.md)。

## 来源与方法

- **文章列表**：官方 RSS（`openai.com/news/rss.xml`）共 1446 条，按链接去重后 1444 篇。再与站点 sitemap 逐条比对，补上 RSS 没有收录的 73 篇（主要是 `/safety-alignment/` 下的对齐研究博客、2023–2025 年的部分 Global Affairs 文章和若干客户故事）。另有 4 篇页面里没有机器可读的发布日期（DALL·E 2、DALL·E 3、Sora 首发页、失调报告汇总页），日期手工补录。
- **没有收录**：sitemap 里的插件目录页、各栏目索引页、学习中心落地页、`/index/disrupting-malicious-uses-of-ai` 汇总页；`misalignment-reports` 下的 26 份单独事件报告合并为一条。
- **类别**：用 RSS 自带类别，没有类别的（约 180 篇）按 sitemap 分组或 URL 推断，再合并为 13 类：Safety、Safety & Alignment、Safety and Alignment 合并为“安全与对齐”；Publication、Release 并入“研究”；Story、Startup、Applied AI 并入“客户案例”。官方常把客户故事和高管访谈标成 Company，这些条目改归“客户案例”。其余沿用官方标注，并不总是准确，例如初代 GPT 被标在“安全与对齐”下。
- **摘要**：依据官方标题和 RSS/页面简介转述成中文，通常一句话。2015–2019 年大量论文短讯没有简介，按标题和论文内容概括。没有逐篇读全文（「关键里程碑」中的 47 篇例外，见里程碑精读），数字和说法以原文为准；2026 年的不少结果（如 GPT-6 Astra 的能力、纳维-斯托克斯问题的解答）目前只有 OpenAI 自己的说法。
- **日期**：以 RSS 的 pubDate 为准（UTC）。少数旧文在 RSS 里的日期是后来改版时的日期，与实际发布时间不符，例如 ChatGPT/Whisper API 实际发布于 2023-03-01、GPT-4 API 全面开放实际在 2023-07，RSS 都记为 2024-04-24。还有页面显示的是最近一次更新的日期：《Testing ads in ChatGPT》正文注明首发于 2026-02-09，页面和 RSS 却都显示 2026-08-11。这类条目保留在 RSS 给出的位置，里程碑表按实际日期记。
- 链接都指向 openai.com 原文。有些产品后来已下线（Sora 应用、ChatGPT Atlas），原文页面上有说明。

## 数量

| 年份 | 篇数 |
|---|---|
| 2015 | 1 |
| 2016 | 25 |
| 2017 | 44 |
| 2018 | 49 |
| 2019 | 32 |
| 2020 | 15 |
| 2021 | 20 |
| 2022 | 38 |
| 2023 | 72 |
| 2024 | 182 |
| 2025 | 365 |
| 2026 | 678 |
| **合计** | **1521** |

| 类别 | 篇数 |
|---|---|
| 研究 | 257 |
| 产品 | 209 |
| 安全与对齐 | 179 |
| 对齐研究博客 | 29 |
| 网络安全 | 39 |
| 工程 | 25 |
| 科学 | 4 |
| 公司 | 289 |
| 政策与全球事务 | 136 |
| 客户案例 | 273 |
| 企业落地指南 | 22 |
| 演示与网络研讨会 | 29 |
| OpenAI Academy | 30 |

博客的性质十年间变了很多：2019 年以前几乎全是研究论文和团队动态；2023 年起客户案例、政策、企业落地内容快速增加；2026 年一年发了约 680 篇，接近此前十年的总和，其中研究和对齐类只占一小部分。

## 十年主线

### 1. 研究重心：强化学习 → 语言模型 → 推理与智能体

- 2016–2019 年的主业是强化学习和机器人：[Gym](https://openai.com/index/openai-gym-beta)、[PPO](https://openai.com/index/openai-baselines-ppo)、[OpenAI Five](https://openai.com/index/openai-five-defeats-dota-2-world-champions)、[机械手解魔方](https://openai.com/index/solving-rubiks-cube)。语言模型是并行的一条小线：[情感神经元](https://openai.com/index/unsupervised-sentiment-neuron) → [GPT](https://openai.com/index/language-unsupervised) → [GPT-2](https://openai.com/index/better-language-models)。
- 2020 年 [缩放定律](https://openai.com/index/scaling-laws-for-neural-language-models)和 [GPT-3](https://openai.com/index/language-models-are-few-shot-learners) 之后，重心完全转向大模型；多模态有 [CLIP](https://openai.com/index/clip)、[DALL·E](https://openai.com/index/dall-e)、[Whisper](https://openai.com/index/whisper)、[Sora](https://openai.com/index/sora)、[GPT-4o](https://openai.com/index/hello-gpt-4o)。
- 2024 年 [o1](https://openai.com/index/learning-to-reason-with-llms) 把强化学习带回主线，用于训练长思维链，之后 o3、GPT-5 系列都是推理模型。
- 2025 年起研究和产品都转向智能体：[电脑使用](https://openai.com/index/computer-using-agent)、[deep research](https://openai.com/index/introducing-deep-research)、[Codex](https://openai.com/index/introducing-codex)、[ChatGPT agent](https://openai.com/index/introducing-chatgpt-agent)，到 2026 年的 [ChatGPT Work](https://openai.com/index/chatgpt-for-your-most-ambitious-work) 和 [dots](https://openai.com/index/introducing-dots)。
- 评测本身也成了研究对象：[SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified) 推出 18 个月后又被[弃用](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified)；[GDPval](https://openai.com/index/gdpval)、[PaperBench](https://openai.com/index/paperbench)、[HealthBench](https://openai.com/index/healthbench) 等面向真实工作。

### 2. 扩展：算力、数据中心与芯片

- 早期判断来自 [AI 与算力](https://openai.com/index/ai-and-compute)（算力每 3.4 个月翻倍）和 [AI 与效率](https://openai.com/index/ai-and-efficiency)（算法效率每 16 个月翻倍）。
- 基础设施从租用 Azure（[2016](https://openai.com/index/openai-and-microsoft)、[2019](https://openai.com/index/microsoft-invests-in-and-partners-with-openai)）发展到自建：[Stargate](https://openai.com/index/announcing-the-stargate-project)，以及与[英伟达](https://openai.com/index/openai-nvidia-systems-partnership)、[AMD](https://openai.com/index/openai-amd-strategic-partnership)、[博通](https://openai.com/index/openai-and-broadcom-announce-strategic-collaboration)、[AWS](https://openai.com/index/aws-and-openai-partnership)、[Cerebras](https://openai.com/index/cerebras-partnership) 的大额合同。
- 自研芯片：[Jalapeño 推理芯片](https://openai.com/index/openai-broadcom-jalapeno-inference-chip)，[首批结果](https://openai.com/index/jalapeno-first-results)，以及[用自家模型优化芯片电路](https://openai.com/index/advancing-chip-design-with-our-models)。
- 工程博客记录了支撑规模的系统：[Kubernetes 7500 节点](https://openai.com/index/scaling-kubernetes-to-7500-nodes)、[PostgreSQL 支撑 8 亿用户](https://openai.com/index/scaling-postgresql)、[MRC 网络协议](https://openai.com/index/mrc-supercomputer-networking)、[Habitat 存储](https://openai.com/index/scaling-storage-one-billion-users-part-one)、[Pando Git 后端](https://openai.com/index/scaling-git-at-openai)。

### 3. 对齐与安全路线的演进

- **人类反馈**：[从人类偏好学习](https://openai.com/index/learning-from-human-preferences)（2017）→ [摘要 RLHF](https://openai.com/index/learning-to-summarize-with-human-feedback)（2020）→ [InstructGPT](https://openai.com/index/instruction-following)（2022）。
- **可扩展监督**：[辩论](https://openai.com/index/debate)、[迭代放大](https://openai.com/index/learning-complex-goals-with-iterated-amplification)、[AI 写批评](https://openai.com/index/critiques)、[弱到强泛化](https://openai.com/index/weak-to-strong-generalization)、[CriticGPT](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4)、[证明者-验证者博弈](https://openai.com/index/prover-verifier-games-improve-legibility)。
- **规范与推理**：[Model Spec](https://openai.com/index/introducing-the-model-spec)（2024）→ [审慎对齐](https://openai.com/index/deliberative-alignment) → [安全完成](https://openai.com/index/gpt-5-safe-completions) → [2026 新版 Model Spec](https://openai.com/index/updated-model-spec)。
- **思维链监控**成为 2025–2026 年的核心：[发现奖励作弊](https://openai.com/index/chain-of-thought-monitoring)、[可监控性评测](https://openai.com/index/evaluating-chain-of-thought-monitorability)、[模型难以控制思维链](https://openai.com/index/reasoning-models-chain-of-thought-controllability)、[监控内部编程智能体](https://openai.com/index/how-we-monitor-internal-coding-agents-misalignment)。
- **失调的实证研究**：[涌现式失调](https://openai.com/index/emergent-misalignment)、[暗中谋划](https://openai.com/index/detecting-and-reducing-scheming-in-ai-models)、[坦白训练](https://openai.com/index/how-confessions-can-keep-language-models-honest)、[26 起内部失调事件](https://openai.com/safety-alignment/misalignment-reports)、[失调报告框架](https://openai.com/index/model-misalignment-reporting-framework)、[如何衡量对齐](https://openai.com/index/how-we-measure-alignment)。
- **风险框架**：[Preparedness](https://openai.com/index/frontier-risk-and-preparedness)（2023）→ [2025 更新](https://openai.com/index/updating-our-preparedness-framework) → [GPT-6 Astra 首次达到网络能力“关键”阈值](https://openai.com/index/path-to-astra)；[超级对齐团队](https://openai.com/index/introducing-superalignment)是 2023 年的重要承诺。
- **可解释性**：[多模态神经元](https://openai.com/index/multimodal-neurons)、[GPT-4 解释神经元](https://openai.com/index/language-models-can-explain-neurons-in-language-models)、[稀疏自编码器](https://openai.com/index/extracting-concepts-from-gpt-4)、[稀疏电路](https://openai.com/index/understanding-neural-networks-through-sparse-circuits)。

### 4. 产品与商业化

- API（[2020](https://openai.com/index/openai-api)）→ ChatGPT（[2022](https://openai.com/index/chatgpt)）→ 订阅（[Plus](https://openai.com/index/chatgpt-plus)、[Enterprise](https://openai.com/index/introducing-chatgpt-enterprise)、[Pro](https://openai.com/index/introducing-chatgpt-pro)、[Go](https://openai.com/index/introducing-chatgpt-go)）→ 广告（[2026 年测试](https://openai.com/index/testing-ads-in-chatgpt)，[年化 10 亿美元](https://openai.com/index/expanding-access-to-ai-with-chatgpt-ads)）→ 电商（[即时结账](https://openai.com/index/buy-it-in-chatgpt)、[Wallet](https://openai.com/index/introducing-chatgpt-wallet)）。
- 公司自述的商业模式见[《随智能价值增长的业务》](https://openai.com/index/a-business-that-scales-with-the-value-of-intelligence)；企业客户在 2025 年[突破 100 万家](https://openai.com/index/1-million-businesses-putting-ai-to-work)。
- Codex 从 [2021 年的代码模型](https://openai.com/index/openai-codex)变成 [2025 年的编程智能体](https://openai.com/index/introducing-codex)，再到 2026 年的[桌面应用](https://openai.com/index/introducing-the-codex-app)和面向所有岗位的[知识工作工具](https://openai.com/index/codex-for-every-role-tool-workflow)，相关客户案例占 2026 年博客的很大比例。

### 5. 组织结构与治理

- [非营利成立](https://openai.com/index/introducing-openai)（2015）→ [利润封顶的 OpenAI LP](https://openai.com/index/openai-lp)（2019）→ [2023 年董事会风波](https://openai.com/index/openai-announces-leadership-transition) → [改制提议](https://openai.com/index/why-our-structure-must-evolve-to-advance-our-mission)（2024）→ [PBC 方案](https://openai.com/index/evolving-our-structure)与[资本重组](https://openai.com/index/built-to-benefit-everyone)（2025）→ [秘密提交 S-1](https://openai.com/index/openai-submits-confidential-s-1)（2026）。
- 与马斯克的诉讼贯穿 2024–2026：[2024-03](https://openai.com/index/openai-elon-musk)、[2024-12](https://openai.com/index/elon-musk-wanted-an-openai-for-profit)、[2025-03](https://openai.com/index/court-rejects-elon)、[2026-01](https://openai.com/index/the-truth-elon-left-out)。
- 与微软的关系几次重订：[2023](https://openai.com/index/openai-and-microsoft-extend-partnership)、[2025-10](https://openai.com/index/next-chapter-of-microsoft-openai-partnership)、[2026-04](https://openai.com/index/next-phase-of-microsoft-partnership)。

### 6. 政策与全球事务

- 从参与行业规范（[部署最佳实践](https://openai.com/index/best-practices-for-deploying-language-models)、[白宫自愿承诺](https://openai.com/index/moving-ai-governance-forward)、[前沿模型论坛](https://openai.com/index/frontier-model-forum)）到系统的政策输出：各国“经济蓝图”（[美国](https://openai.com/global-affairs/openais-economic-blueprint)、[欧盟](https://openai.com/global-affairs/openais-eu-economic-blueprint)、[日本](https://openai.com/index/japan-economic-blueprint)等）、[OpenAI for Countries](https://openai.com/global-affairs/openai-for-countries)、[前沿 AI 民主治理蓝图](https://openai.com/index/frontier-safety-blueprint)、[产业政策](https://openai.com/index/industrial-policy-for-the-intelligence-age)。
- 与政府和军方的合作逐步深入：[ChatGPT Gov](https://openai.com/global-affairs/introducing-chatgpt-gov)、[OpenAI for Government](https://openai.com/global-affairs/introducing-openai-for-government)、[“战争部”合同](https://openai.com/index/our-agreement-with-the-department-of-war)、[国家安全合作原则](https://openai.com/index/government-national-security-partnerships)。

### 7. 威胁情报与网络安全

- 2024 年起定期发布被封禁的影响行动和恶意网络活动（类别“安全与对齐”下以 `disrupting-malicious-uses-of-ai-*` 开头的条目），涉及俄罗斯、伊朗、中国、朝鲜、柬埔寨诈骗团伙等。
- 2026 年网络安全成为单独的产品线：[可信访问](https://openai.com/index/trusted-access-for-cyber) → [Daybreak](https://openai.com/index/daybreak-securing-the-world) → [GPT-6 Cyber](https://openai.com/index/introducing-gpt-6-cyber)，同时也披露了自身的[安全事件](https://openai.com/index/hugging-face-incident-and-the-road-ahead)。

### 8. AI 用于科学

- 早期是数学推理的基准与证明器（[Lean 奥赛题](https://openai.com/index/formal-math)、[过程监督](https://openai.com/index/improving-mathematical-reasoning-with-process-supervision)）。
- 2025 年底开始报告真实科研成果：[GPT-5 加速科学](https://openai.com/index/accelerating-science-gpt-5)、[优化理论问题](https://openai.com/index/gpt-5-mathematical-discovery)；2026 年有[胶子振幅](https://openai.com/index/new-result-theoretical-physics)、[离散几何猜想](https://openai.com/index/model-disproves-discrete-geometry-conjecture)、[十项数学进展](https://openai.com/index/ten-advances-in-mathematics)、[纳维-斯托克斯](https://openai.com/index/navier-stokes-solution)、[蛋白质设计](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities)，并成立了[数学与 AI 顾问组](https://openai.com/index/advisory-group-on-mathematics-and-ai)来审查这类结果。

## 关键里程碑

| 日期 | 事件 | 精读 |
|---|---|---|
| 2015-12-11 | [OpenAI 成立](https://openai.com/index/introducing-openai) | [精读](milestones/2015-2019.md#introducing-openai) |
| 2016-04-27 | [发布 Gym](https://openai.com/index/openai-gym-beta) | [精读](milestones/2015-2019.md#openai-gym-beta) |
| 2017-06-13 | [从人类偏好中学习（RLHF 雏形）](https://openai.com/index/learning-from-human-preferences) | [精读](milestones/2015-2019.md#learning-from-human-preferences) |
| 2017-07-20 | [PPO](https://openai.com/index/openai-baselines-ppo) | [精读](milestones/2015-2019.md#openai-baselines-ppo) |
| 2018-06-11 | [初代 GPT](https://openai.com/index/language-unsupervised) | [精读](milestones/2015-2019.md#language-unsupervised) |
| 2019-02-14 | [GPT-2](https://openai.com/index/better-language-models) | [精读](milestones/2015-2019.md#better-language-models) |
| 2019-03-11 | [成立利润封顶的 OpenAI LP](https://openai.com/index/openai-lp) | [精读](milestones/2015-2019.md#openai-lp) |
| 2019-04-15 | [OpenAI Five 击败 Dota 2 世界冠军](https://openai.com/index/openai-five-defeats-dota-2-world-champions) | [精读](milestones/2015-2019.md#openai-five-defeats-dota-2-world-champions) |
| 2019-07-22 | [微软投资 10 亿美元](https://openai.com/index/microsoft-invests-in-and-partners-with-openai) | [精读](milestones/2015-2019.md#microsoft-invests-in-and-partners-with-openai) |
| 2020-01-23 | [缩放定律](https://openai.com/index/scaling-laws-for-neural-language-models) | [精读](milestones/2020-2022.md#scaling-laws-for-neural-language-models) |
| 2020-05-28 | [GPT-3](https://openai.com/index/language-models-are-few-shot-learners) | [精读](milestones/2020-2022.md#language-models-are-few-shot-learners) |
| 2020-06-11 | [OpenAI API 发布](https://openai.com/index/openai-api) | [精读](milestones/2020-2022.md#openai-api) |
| 2021-01-05 | [CLIP](https://openai.com/index/clip) 与 [DALL·E](https://openai.com/index/dall-e) | [CLIP](milestones/2020-2022.md#clip) · [DALL·E](milestones/2020-2022.md#dall-e) |
| 2021-08-10 | [Codex（代码模型）](https://openai.com/index/openai-codex) | [精读](milestones/2020-2022.md#openai-codex) |
| 2022-01-27 | [InstructGPT](https://openai.com/index/instruction-following) | [精读](milestones/2020-2022.md#instruction-following) |
| 2022-04-06 | [DALL·E 2](https://openai.com/index/dall-e-2) | [精读](milestones/2020-2022.md#dall-e-2) |
| 2022-09-21 | [Whisper 开源](https://openai.com/index/whisper) | [精读](milestones/2020-2022.md#whisper) |
| 2022-11-30 | [ChatGPT 发布](https://openai.com/index/chatgpt) | [精读](milestones/2020-2022.md#chatgpt) |
| 2023-03-14 | [GPT-4](https://openai.com/index/gpt-4-research) | [精读](milestones/2023-2024.md#gpt-4-research) |
| 2023-07-05 | [超级对齐团队](https://openai.com/index/introducing-superalignment) | [精读](milestones/2023-2024.md#introducing-superalignment) |
| 2023-11-06 | [首届 DevDay](https://openai.com/index/new-models-and-developer-products-announced-at-devday) | [精读](milestones/2023-2024.md#new-models-and-developer-products-announced-at-devday) |
| 2023-11-17 | [董事会解职 Altman](https://openai.com/index/openai-announces-leadership-transition)，11-29 [回归](https://openai.com/index/sam-altman-returns-as-ceo-openai-has-a-new-initial-board) | [解职](milestones/2023-2024.md#openai-announces-leadership-transition) · [回归](milestones/2023-2024.md#sam-altman-returns-as-ceo-openai-has-a-new-initial-board) |
| 2024-02-15 | [Sora 预告](https://openai.com/index/sora) | [精读](milestones/2023-2024.md#sora) |
| 2024-05-13 | [GPT-4o](https://openai.com/index/hello-gpt-4o) | [精读](milestones/2023-2024.md#hello-gpt-4o) |
| 2024-09-12 | [o1 推理模型](https://openai.com/index/learning-to-reason-with-llms) | [精读](milestones/2023-2024.md#learning-to-reason-with-llms) |
| 2024-12-27 | [提出改制](https://openai.com/index/why-our-structure-must-evolve-to-advance-our-mission) | [精读](milestones/2023-2024.md#why-our-structure-must-evolve-to-advance-our-mission) |
| 2025-01-21 | [Stargate 项目](https://openai.com/index/announcing-the-stargate-project) | [精读](milestones/2025.md#announcing-the-stargate-project) |
| 2025-01-23 | [Operator 智能体](https://openai.com/index/introducing-operator) | [精读](milestones/2025.md#introducing-operator) |
| 2025-02-02 | [deep research](https://openai.com/index/introducing-deep-research) | [精读](milestones/2025.md#introducing-deep-research) |
| 2025-04-16 | [o3 / o4-mini](https://openai.com/index/introducing-o3-and-o4-mini) | [精读](milestones/2025.md#introducing-o3-and-o4-mini) |
| 2025-05-16 | [Codex 编程智能体](https://openai.com/index/introducing-codex) | [精读](milestones/2025.md#introducing-codex) |
| 2025-08-05 | [gpt-oss 开放权重](https://openai.com/index/introducing-gpt-oss) | [精读](milestones/2025.md#introducing-gpt-oss) |
| 2025-08-07 | [GPT-5](https://openai.com/index/introducing-gpt-5) | [精读](milestones/2025.md#introducing-gpt-5) |
| 2025-10-28 | [完成资本重组](https://openai.com/index/built-to-benefit-everyone) | [精读](milestones/2025.md#built-to-benefit-everyone) |
| 2025-12-01 | [对齐研究博客上线](https://openai.com/safety-alignment/hello-world) | [精读](milestones/2025.md#hello-world) |
| 2026-02-09 | [ChatGPT 开始测试广告](https://openai.com/index/testing-ads-in-chatgpt)（页面显示为 8 月 11 日的更新日期） | [精读](milestones/2026.md#testing-ads-in-chatgpt) |
| 2026-02-27 | [1100 亿美元融资](https://openai.com/index/scaling-ai-for-everyone) | [精读](milestones/2026.md#scaling-ai-for-everyone) |
| 2026-03-05 | [GPT-5.4](https://openai.com/index/introducing-gpt-5-4) | [精读](milestones/2026.md#introducing-gpt-5-4) |
| 2026-04-23 | [GPT-5.5](https://openai.com/index/introducing-gpt-5-5) | [精读](milestones/2026.md#introducing-gpt-5-5) |
| 2026-06-08 | [秘密提交 S-1](https://openai.com/index/openai-submits-confidential-s-1) | [精读](milestones/2026.md#openai-submits-confidential-s-1) |
| 2026-07-09 | [GPT-5.6](https://openai.com/index/gpt-5-6) | [精读](milestones/2026.md#gpt-5-6) |
| 2026-09-03 | [GPT-6 Astra](https://openai.com/index/gpt-6-astra) | [精读](milestones/2026.md#gpt-6-astra) |
| 2026-09-29 | [dots 主动助手](https://openai.com/index/introducing-dots)（DevDay 2026） | [精读](milestones/2026.md#introducing-dots) |
| 2026-10-07 | [GPT-6 全面上线 ChatGPT](https://openai.com/index/gpt-6-for-everyone) | [精读](milestones/2026.md#gpt-6-for-everyone) |
| 2026-11-17 | [GPT-6.2 Astra / Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol) | [精读](milestones/2026.md#introducing-gpt-6-2-astra-sol) |

## 怎么读

- 先看本页和每期开头的“本期要点”，再按需要查月度列表。
- 关心技术脉络的话，重点看“研究”“安全与对齐”“对齐研究博客”“工程”“科学”几类。“客户案例”“OpenAI Academy”“演示与网络研讨会”“企业落地指南”条目多，但信息量较低，可以跳过。
