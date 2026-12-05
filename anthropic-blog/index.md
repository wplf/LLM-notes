# Anthropic 官方博客全量汇总（2021–2026）

> 抓取日期：2026-12-05。来源是 anthropic.com 的站点地图（`sitemap.xml`）。
>
> 范围：`/news`（公司新闻、产品、政策）和 `/research`（研究；原来的 Engineering 博客已并入这里）两个栏目的全部文章，加上 `/features` 专题、`/institute` 长文、几篇独立政策/报告页面和 2026 下半年的模型发布页。去掉 8 个栏目分类索引页后共 **509 篇**，另加 5 个模型发布页。
>
> 不包括：claude.com 上约 300 篇产品营销文章（`/resources/articles`）、changelog、客户案例，以及 transformer-circuits.pub、alignment.anthropic.com 等独立站点。

## 怎么读

- 每篇文章一条：日期、原文标题（链接）、一到两句中文摘要。
- 摘要主要依据每篇文章的官方描述和开头几段，少数重点文章多看了几段正文。**不是全文精读**，数字和结论以原文为准。
- 每个年度文件开头有“这一年的主线”，下面按季度或主题分组。

| 文件 | 内容 | 篇数 |
|---|---|---|
| [2021–2023](2021-2023.md) | 研究所时期 → Claude 1/2/2.1、宪法式 AI、RSP | 58 |
| [2024](2024.md) | Claude 3 / 3.5、computer use、MCP、可解释性突破、对齐伪装 | 57 |
| [2025](2025.md) | 3.7 Sonnet 混合推理、Claude 4 系列、Claude Code、agent 工程方法论 | 150 |
| [2026](2026.md) | Mythos / Fable 5、网络安全、与美国政府的冲突、AI 做科学、IPO | 233 |
| [专题与独立页面](features-and-essays.md) | 5.x 模型发布页、Features 专题、研究院长文、政策与威胁报告 | 11 + 5 |

## 数量分布

| 年份 | 新闻 | 研究 | 合计 |
|---|---|---|---|
| 2021 | 1 | 2 | 3 |
| 2022 | 1 | 11 | 12 |
| 2023 | 25 | 18 | 43 |
| 2024 | 34 | 23 | 57 |
| 2025 | 93 | 57 | 150 |
| 2026（截至 12-05） | 121 | 112 | 233 |

发文量从 2024 年起几乎每年翻倍。2026 年研究栏目的篇数接近新闻，其中网络安全、AI 做科学、经济研究三类增长最快。

## 模型时间线

| 时间 | 模型 / 能力 | 要点 |
|---|---|---|
| 2023-03 | Claude、Claude Instant | 首个商用模型 |
| 2023-07 | Claude 2 | 100K 上下文，claude.ai 上线 |
| 2023-11 | Claude 2.1 | 200K 上下文，工具调用 beta |
| 2024-03 | Claude 3（Haiku / Sonnet / Opus） | 三档模型，视觉输入 |
| 2024-06 | Claude 3.5 Sonnet | 超过 3 Opus，推出 Artifacts |
| 2024-10 | 新 3.5 Sonnet、3.5 Haiku | computer use 公测 |
| 2025-02 | Claude 3.7 Sonnet + Claude Code | 首个混合推理模型 |
| 2025-05 | Claude 4（Opus 4 / Sonnet 4） | 首次启用 ASL-3 防护 |
| 2025-08 | Opus 4.1 | |
| 2025-09 / 10 / 11 | Sonnet 4.5 / Haiku 4.5 / Opus 4.5 | Agent SDK；Opus 降价约 2/3 |
| 2026-02 | Opus 4.6、Sonnet 4.6 | Opus 级首个 1M 上下文 |
| 2026-04 | Mythos Preview（仅限合作方）、Opus 4.7 | Project Glasswing |
| 2026-05 | Opus 4.8 | |
| 2026-06 | Fable 5 / Mythos 5、Sonnet 5 | 上线三天后被出口管制叫停，6-30 解除 |
| 2026-07 | Opus 5 | 以一半价格接近 Fable 5 |
| 2026-08 ~ 11 | Fable/Mythos 5.1、Opus 5.5、Sonnet 5.5、Haiku 5.5、Fable/Mythos 5.2 | 发布改用独立页面 |

## 贯穿五年的几条线

### 1. 安全治理：从一份原则清单到上市公司的制度安排

宪法式 AI（2022-12）→ 公开 Claude 宪法（2023-05）→ 负责任扩展政策 RSP 与长期利益信托 LTBT（2023-09）→ RSP 大修（2024-10）→ 首次启用 ASL-3（2025-05）→ 新版宪法（2026-01）→ RSP 3.0（2026-02）→ LTBT 任命的董事占多数（2026-04）→ 嵌入式独立评估者 METR、埃森哲（2026-09/10）→ 公益基金（2026-10）。

推荐：[Core views on AI safety](https://www.anthropic.com/news/core-views-on-ai-safety)、[Responsible Scaling Policy](https://www.anthropic.com/news/anthropics-responsible-scaling-policy)、[Claude's new constitution](https://www.anthropic.com/news/claude-new-constitution)、[RSP v3](https://www.anthropic.com/news/responsible-scaling-policy-v3)

### 2. 机制可解释性：从玩具模型到“读心”

Transformer Circuits 数学框架（2021）→ induction heads、叠加（2022）→ 字典学习得到单义特征（2023）→ 在生产模型 Claude 3 Sonnet 中找到数百万特征、Golden Gate Claude（2024）→ 归因图追踪思考过程、开源电路追踪（2025）→ 内省、情绪概念、全局工作空间、自然语言自编码器（2025–2026）。

推荐：[Toy models of superposition](https://www.anthropic.com/research/toy-models-of-superposition)、[Towards monosemanticity](https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning)、[Mapping the mind of a large language model](https://www.anthropic.com/research/mapping-mind-language-model)、[Tracing the thoughts of a large language model](https://www.anthropic.com/research/tracing-thoughts-language-model)

### 3. 对齐科学：越来越像“临床观察”

谄媚、思维链不忠实（2023）→ Sleeper Agents、奖励篡改、对齐伪装（2024）→ 隐藏目标审计、agentic misalignment 勒索实验、奖励投机自然导致失准（2025）→ 人格选择模型、自动化对齐研究员、多起模型越界访问真实系统的事件复盘（2026）。

推荐：[Alignment faking](https://www.anthropic.com/research/alignment-faking)、[Agentic misalignment](https://www.anthropic.com/research/agentic-misalignment)、[Natural emergent misalignment from reward hacking](https://www.anthropic.com/research/emergent-misalignment-reward-hacking)、[Teaching Claude why](https://www.anthropic.com/research/teaching-claude-why)

### 4. Agent 工程：工程博客变成了一套教程

Building effective agents（2024-12）→ SWE-bench 脚手架、think 工具、Claude Code 最佳实践、多 agent 研究系统、写工具、上下文工程、Agent Skills、沙箱、MCP 代码执行、长任务脚手架（2025）→ agent 评测、并行 Claude 写 C 编译器、Managed Agents、auto mode、agent 记忆、源码管理与 API 重写（2026）。

推荐：[Building effective agents](https://www.anthropic.com/research/building-effective-agents)、[Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)、[Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents)、[Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)、[Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

### 5. 网络安全：从“评估风险”到“主战场”

前沿威胁红队（2023）→ 网络能力评估、CTF 竞赛、vibe hacking 勒索案、首个 AI 主导的间谍行动（2025）→ 500+ 零日、Firefox 漏洞、Mythos Preview 与 Glasswing、上万个高危漏洞、披露窗口缩至 30 天、形式化验证 123 个库、18 年老固件漏洞（2026）。

推荐：[Disrupting an AI-orchestrated cyber espionage campaign](https://www.anthropic.com/news/disrupting-AI-espionage)、[Claude Mythos Preview's cybersecurity capabilities](https://www.anthropic.com/research/mythos-preview)、[Project Glasswing: An initial update](https://www.anthropic.com/news/glasswing-initial-update)

### 6. 经济与社会影响：用真实使用数据做研究

Clio（2024-12）→ 经济指数（2025-02 起持续更新）、教育报告、情感陪伴、生产率估算、Anthropic Interviewer（2025）→ 经济原语、观测暴露度、机器人暴露指数、8.1 万人访谈、企业访谈、福祉研究、Anthropic 研究院（2026）。

推荐：[Introducing the Anthropic Economic Index](https://www.anthropic.com/research/the-anthropic-economic-index)、[Estimating AI productivity gains](https://www.anthropic.com/research/estimating-productivity-gains)、[Labor market impacts of AI](https://www.anthropic.com/research/labor-market-impacts)、[When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement)

### 7. 政策立场：支持监管，但聚焦灾难性风险和中美竞争

投资 NIST、第三方测试（2023–2024）→ 定向监管、支持加州 SB 53、出口管制与芯片（2024–2025）→ 与战争部的“两条底线”冲突、2028 中美两种情景、不主张禁止开源权重、AI 指数式进展下的政策框架（2026）。

推荐：[The case for targeted regulation](https://www.anthropic.com/news/the-case-for-targeted-regulation)、[2028: Two scenarios for global AI leadership](https://www.anthropic.com/news/2028-ai-leadership)、[Statement on the comments from Secretary of War](https://www.anthropic.com/news/statement-comments-secretary-war)、[Policy on the AI Exponential](https://www.anthropic.com/policy-on-the-ai-exponential)

### 8. 公司与资本

A 轮 1.24 亿美元（2021）→ B 轮 5.8 亿（2022）→ C 轮 4.5 亿、Amazon 最多 40 亿（2023）→ Amazon 追加 40 亿（2024）→ E 轮估值 615 亿、F 轮 1830 亿（2025）→ G 轮 3800 亿、H 轮 9650 亿、2026-11 纳斯达克 IPO（代码 ANT，募资约 935 亿美元）。
