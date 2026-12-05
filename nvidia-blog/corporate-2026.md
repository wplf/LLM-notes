# NVIDIA 官方博客 · 2026

> 来源：blogs.nvidia.com。本文件 347 篇，按发布日期排列。
>
> 每篇一条：日期、原文标题（链接）、一句中文摘要。摘要依据官方摘要和开头段落，不是全文精读或翻译；数字和结论以原文为准。
>
> 返回 [总览](index.md)

## 这一年的主线

- **Vera Rubin 年**：CES 发布 Rubin 平台，下半年陆续在 CoreWeave、Google Cloud、AWS 等全面上市；Vera CPU、Groq 3 LPX、Spectrum-6、BlueField-4；MLPerf 首测即领先。
- **agent 成为最高频的词**：OpenShell / NemoClaw 安全运行时、Agent Toolkit、Nemotron 3 / 3.5 开放模型、开放安全 AI 联盟（7 月）、Model Risk Bench。
- **产业与资本叙事**：“AI 是五层蛋糕”（达沃斯和 3 月长文）、以每 token 成本衡量 AI 工厂、AI 工厂算力成为可投资资产（与黑石、贝莱德等，8 月）、宣布收购 Hugging Face（9 月）、与 Thinking Machines Lab 的吉瓦级合作。
- **PC 与生态**：RTX Spark（10 月）把 Windows PC 变成本地 agent 平台；CUDA 二十周年（11 月）；GTC 扩展到台北、柏林、华盛顿等多地。

## 1 月（32 篇）

- **01-01** [GeForce NOW Rings In 2026 With 14 New Games in January](https://blogs.nvidia.com/blog/geforce-now-thursday-january-2026/) — GeForce NOW 2026 年 1 月新增 14 款游戏。
- **01-05** [NVIDIA Rubin Platform, Open Models, Autonomous Driving: NVIDIA Presents Blueprint for the Future at CES](https://blogs.nvidia.com/blog/2026-ces-special-presentation/) — CES 2026：黄仁勋发布 Rubin 平台、开放模型和自动驾驶（Alpamayo）。
- **01-05** [NVIDIA BlueField-Powered Cybersecurity and Acceleration Arrive on NVIDIA Enterprise AI Factory Validated Design](https://blogs.nvidia.com/blog/bluefield-cybersecurity-acceleration-enterprise-ai-factory-validated-design/) — Armis、Check Point、Palo Alto 等基于 BlueField 的安全方案进入企业 AI 工厂验证设计。
- **01-05** [NVIDIA DGX Spark and DGX Station Power the Latest Open-Source and Frontier Models From the Desktop](https://blogs.nvidia.com/blog/dgx-spark-and-station-open-source-frontier-models/) — DGX Spark 和 DGX Station 在桌面运行最新开源和前沿模型。
- **01-05** [NVIDIA DGX SuperPOD Sets the Stage for Rubin-Based Systems](https://blogs.nvidia.com/blog/dgx-superpod-rubin/) — DGX SuperPOD 为基于 Rubin 的系统铺路。
- **01-05** [NVIDIA DRIVE AV Software Debuts in All-New Mercedes-Benz CLA](https://blogs.nvidia.com/blog/drive-av-software-mercedes-benz-cla/) — DRIVE AV 软件随全新奔驰 CLA 首发，今年在美国推出增强 L2 辅助驾驶。
- **01-05** [NVIDIA Expands Global Hyperion Ecosystem to Accelerate the Road to Full Autonomy](https://blogs.nvidia.com/blog/global-drive-hyperion-ecosystem-full-autonomy/) — NVIDIA 扩大全球 Hyperion（L4 级 Robotaxi 平台）生态。
- **01-05** [NVIDIA Unveils New Open Models, Data and Tools to Advance AI Across Every Industry](https://blogs.nvidia.com/blog/open-models-data-tools-accelerate-ai/) — NVIDIA 发布新的开放模型、数据和工具，覆盖各行业。
- **01-06** [NVIDIA DLSS 4.5, Path Tracing and G-SYNC Pulsar Supercharge Gameplay With Enhanced Performance and Visuals](https://blogs.nvidia.com/blog/dlss-path-tracing-g-sync-pulsar-ces-2026/) — DLSS 4.5：升级超分辨率、6 倍动态多帧生成；路径追踪和 G-SYNC Pulsar。
- **01-06** [NVIDIA Brings GeForce RTX Gaming to More Devices With New GeForce NOW Apps for Linux PC and Amazon Fire TV](https://blogs.nvidia.com/blog/geforce-now-ces-2026/) — GeForce NOW 推出 Linux 和 Amazon Fire TV 原生应用。
- **01-06** [NVIDIA RTX Accelerates 4K AI Video Generation on PC With LTX-2 and ComfyUI Upgrades](https://blogs.nvidia.com/blog/rtx-ai-garage-ces-2026-open-models-video-generation/) — RTX 借 LTX-2 和 ComfyUI 升级在 PC 上加速 4K AI 视频生成。
- **01-07** [From Warehouse to Wallet: New State of AI in Retail and CPG Survey Uncovers How AI Is Rewiring Supply Chains and Customer Experiences](https://blogs.nvidia.com/blog/ai-in-retail-cpg-survey-2026/) — 第三份零售与消费品 AI 现状调查：九成零售商将增加 AI 预算。
- **01-07** [Steel, Sensors and Silicon: How Caterpillar Is Bringing Edge AI to the Jobsite](https://blogs.nvidia.com/blog/caterpillar-ces-2026/) — CES：卡特彼勒把 Jetson Thor 和语音模型等 NVIDIA 技术带到工地。
- **01-08** [AI Copilot Keeps Berkeley’s X-Ray Particle Accelerator on Track](https://blogs.nvidia.com/blog/ai-copilot-berkeley-x-ray-particle-accelerator/) — AI 助手帮助伯克利实验室的 X 射线粒子加速器稳定运行。
- **01-08** [More Ways to Play, More Games to Love — GeForce NOW Wraps CES With Linux Support, Fire TV App, Flight Stick Controls](https://blogs.nvidia.com/blog/geforce-now-thursday-ces-2026-recap/) — GeForce NOW CES 回顾：Linux、Fire TV、飞行摇杆支持。
- **01-08** [Japan Science and Technology Agency Develops NVIDIA-Powered Moonshot Robot for Elderly Care](https://blogs.nvidia.com/blog/japan-science-technology-agency-develops-moonshot-robot/) — 日本科学技术振兴机构用 Isaac Sim 开发养老护理“登月”人形机器人。
- **01-09** [NVIDIA Unveils Multi-Agent Intelligent Warehouse and Catalog Enrichment AI Blueprints to Power the Retail Pipeline](https://blogs.nvidia.com/blog/multi-agent-intelligent-warehouse-and-catalog-enrichment-blueprints/) — NVIDIA 发布多 agent 智能仓库和商品目录增强 AI 蓝图。
- **01-12** [AI’s Next Revolution: Multiply Labs Is Scaling Robotics-Driven Cell Therapy Biomanufacturing Labs](https://blogs.nvidia.com/blog/multiply-labs-isaac-omniverse/) — Multiply Labs 用机器人扩展细胞疗法生物制造。
- **01-13** [CEOs of NVIDIA and Lilly Share ‘Blueprint for What Is Possible’ in AI and Drug Discovery](https://blogs.nvidia.com/blog/jpmorgan-healthcare-nvidia-lilly/) — 摩根大通医疗大会：黄仁勋与礼来 CEO 对谈 AI 与药物发现。
- **01-15** [Survive the Quarantine Zone and More With Devolver Digital Games on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-quarantine-zone/) — Devolver Digital 游戏登陆 GeForce NOW。
- **01-21** [‘Largest Infrastructure Buildout in Human History’: Jensen Huang on AI’s ‘Five-Layer Cake’ at Davos](https://blogs.nvidia.com/blog/davos-wef-blackrock-ceo-larry-fink-jensen-huang/) — 达沃斯：黄仁勋称 AI 是“五层蛋糕”，带来“人类史上最大的基础设施建设”。
- **01-21** [NVIDIA Named Best Place to Work in Tech and AI by Glassdoor](https://blogs.nvidia.com/blog/nvidia-life-glassdoor-2026/) — NVIDIA 获 Glassdoor 科技与 AI 领域最佳雇主。
- **01-22** [From Pilot to Profit: Survey Reveals the Financial Services Industry Is Doubling Down on AI Investment and Open Source](https://blogs.nvidia.com/blog/ai-in-financial-services-survey-2026/) — 金融服务 AI 调查：几乎所有机构将增加或维持 AI 预算，转向开源模型和 AI agent。
- **01-22** [NVIDIA DRIVE AV Raises the Bar for Vehicle Safety as Mercedes-Benz CLA Earns Top Euro NCAP Award](https://blogs.nvidia.com/blog/drive-av-mercedes-benz-cla-euro-ncap-safety-award/) — 搭载 DRIVE AV 的奔驰 CLA 获 Euro NCAP 2025 年度最佳表现奖。
- **01-22** [Flight Controls Are Cleared for Takeoff on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-flight-controls/) — GeForce NOW 支持飞行摇杆。
- **01-22** [How to Get Started With Visual Generative AI on NVIDIA RTX PCs](https://blogs.nvidia.com/blog/rtx-ai-garage-comfyui-tutorial/) — 如何在 RTX PC 上用 ComfyUI 和 LTX-2 入门视觉生成式 AI。
- **01-26** [NVIDIA Launches Earth-2 Family of Open Models — the World’s First Fully Open, Accelerated Set of Models and Tools for AI Weather](https://blogs.nvidia.com/blog/nvidia-earth-2-open-models/) — Earth-2 开放模型家族发布：首个完全开放、加速的 AI 天气模型和工具集。
- **01-27** [Defining Her Own Path: Asma Farjallah’s Pursuit of Excellence in AI](https://blogs.nvidia.com/blog/nvidia-life-asma-farjallah/) — 员工故事：AI 开发者技术工程师 Asma Farjallah。
- **01-28** [Accelerating Science: A Blueprint for a Renewed National Quantum Initiative](https://blogs.nvidia.com/blog/national-quantum-initiative/) — NVIDIA 对更新美国国家量子计划的政策建议。
- **01-29** [GeForce NOW Brings GeForce RTX Gaming to Linux PCs](https://blogs.nvidia.com/blog/geforce-now-thursday-linux/) — GeForce NOW Linux 版测试上线。
- **01-29** [Mercedes-Benz Unveils New S-Class Built on NVIDIA DRIVE AV, Which Enables an L4-Ready Architecture](https://blogs.nvidia.com/blog/mercedes-benz-l4-s-class-drive-av-platform/) — 奔驰新 S 级基于 DRIVE AV，具备 L4 就绪架构，将通过 Uber 等提供自动驾驶出行。
- **01-29** [Into the Omniverse: Physical AI Open Models and Frameworks Advance Robots and Autonomous Systems](https://blogs.nvidia.com/blog/physical-ai-open-models-robot-autonomous-systems-omniverse/) — Into the Omniverse：物理 AI 开放模型和框架推进机器人与自主系统。

## 2 月（17 篇）

- **02-03** [Everything Will Be Represented in a Virtual Twin, NVIDIA CEO Jensen Huang Says at 3DEXPERIENCE World](https://blogs.nvidia.com/blog/huang-3dexperience-2026/) — 3DEXPERIENCE World：黄仁勋称“一切都将以虚拟孪生呈现”，与达索系统合作。
- **02-04** [Nemotron Labs: How AI Agents Are Turning Documents Into Real-Time Business Intelligence](https://blogs.nvidia.com/blog/ai-agents-intelligent-document-processing/) — Nemotron Labs：AI agent 如何把文档变成实时商业情报。
- **02-05** [GeForce NOW Celebrates Six Years of Streaming With 24 Games in February](https://blogs.nvidia.com/blog/geforce-now-thursday-feb-2026-games-list/) — GeForce NOW 六周年，2 月新增 24 款游戏。
- **02-12** [Code, Compute and Connection: Inside the Inaugural NVIDIA AI Day São Paulo](https://blogs.nvidia.com/blog/ai-day-sao-paulo/) — 首届圣保罗 NVIDIA AI Day。
- **02-12** [NVIDIA DGX Spark Powers Big Projects in Higher Education](https://blogs.nvidia.com/blog/dgx-spark-higher-education/) — DGX Spark 在高校的应用：从校园实验室到南极。
- **02-12** [GeForce NOW Turns Screens Into a Gaming Machine](https://blogs.nvidia.com/blog/geforce-now-thursday-amazon-fire-tv-app/) — GeForce NOW 推出 Amazon Fire TV 应用。
- **02-12** [Leading Inference Providers Achieve Lowest Token Cost With Open Source Models on NVIDIA Blackwell](https://blogs.nvidia.com/blog/inference-open-source-models-blackwell-reduce-cost-per-token/) — Baseten、DeepInfra、Fireworks、Together AI 用 Blackwell 和开源模型把 token 成本降低最多 10 倍。
- **02-16** [New SemiAnalysis InferenceX Data Shows NVIDIA Blackwell Ultra Delivers up to 50x Better Performance and 35x Lower Costs for Agentic AI](https://blogs.nvidia.com/blog/data-blackwell-ultra-performance-lower-cost-agentic-ai/) — SemiAnalysis InferenceX 数据：Blackwell Ultra 的 agentic AI 性能最高提升 50 倍、成本降低 35 倍。
- **02-18** [India Fuels Its AI Mission With NVIDIA](https://blogs.nvidia.com/blog/india-ai-mission-infrastructure-models/) — 印度借 NVIDIA 推进国家 AI 使命：基础设施和前沿模型。
- **02-18** [India’s Global Systems Integrators Build Next Wave of Enterprise Agents With NVIDIA AI, Transforming Back Office and Customer Support](https://blogs.nvidia.com/blog/india-enterprise-ai-agents/) — 印度系统集成商用 Nemotron 构建企业 agent，改造后台和客服。
- **02-18** [NVIDIA and Global Industrial Software Leaders Partner With India’s Largest Manufacturers to Drive AI Boom](https://blogs.nvidia.com/blog/india-global-industrial-software-leaders-manufacturers-ai/) — Cadence、西门子、新思科技与印度最大制造商合作建设 AI 工厂。
- **02-19** [Survey Reveals AI Advances in Telecom: Networks and Automation in Driver’s Seat as Return on Investment Climbs](https://blogs.nvidia.com/blog/ai-in-telco-survey-2026/) — 第四份电信 AI 调查：网络和自动化成重点，投资回报上升。
- **02-19** [All About the Games: Play Over 4,500 Titles With GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-battlefield-season-2/) — GeForce NOW 游戏库超过 4,500 款。
- **02-23** [NVIDIA Brings AI-Powered Cybersecurity to World’s Critical Infrastructure](https://blogs.nvidia.com/blog/ai-cybersecurity-operational-technology-industrial-control-systems/) — Akamai、Forescout、Palo Alto 等用 NVIDIA AI 保护关键基础设施。
- **02-24** [From Radiology to Drug Discovery, Survey Reveals AI Is Delivering Clear Return on Investment in Healthcare](https://blogs.nvidia.com/blog/ai-in-healthcare-survey-2026/) — 第二份医疗与生命科学 AI 调查：AI 带来明确回报。
- **02-26** [The Nightmare Returns in the Cloud: GeForce NOW Unleashes Capcom’s ‘Resident Evil Requiem’](https://blogs.nvidia.com/blog/geforce-now-thursday-resident-evil-requiem/) — 《生化危机：安魂曲》登陆 GeForce NOW。
- **02-26** [Now Live: The World’s Most Powerful AI Factory for Pharmaceutical Discovery and Development](https://blogs.nvidia.com/blog/lilly-ai-factory-live/) — 礼来的制药业最强 AI 工厂上线。

## 3 月（29 篇）

- **03-01** [NVIDIA Advances Autonomous Networks With Agentic AI Blueprints and Telco Reasoning Models](https://blogs.nvidia.com/blog/nvidia-agentic-ai-blueprints-telco-reasoning-models/) — NVIDIA 用 agentic AI 蓝图和开源电信推理模型推进自治网络。
- **03-01** [NVIDIA and Partners Show That Software-Defined AI-RAN Is the Next Wireless Generation](https://blogs.nvidia.com/blog/software-defined-ai-ran/) — 实地试验和新基准表明，软件定义 AI-RAN 是下一代无线技术。
- **03-05** [March Into the Cloud With 15 New Games Coming to GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-march-2026-games-list/) — GeForce NOW 3 月新增 15 款游戏。
- **03-09** [ABB Robotics Taps NVIDIA Omniverse to Deliver Industrial‑Grade Physical AI at Scale](https://blogs.nvidia.com/blog/abb-robotics-omniverse/) — ABB 机器人与 NVIDIA 合作，用 Omniverse 规模化提供工业级物理 AI。
- **03-09** [How AI Is Driving Revenue, Cutting Costs and Boosting Productivity for Every Industry in 2026](https://blogs.nvidia.com/blog/state-of-ai-report-2026/) — 2026 年“AI 现状”系列报告：AI 如何为各行业增收、降本、提效。
- **03-10** [AI Is a 5-Layer Cake](https://blogs.nvidia.com/blog/ai-5-layer-cake/) — 黄仁勋撰文：AI 是“五层蛋糕”——能源、芯片、基础设施、模型、应用。
- **03-10** [NVIDIA Virtualizes Game Development With RTX PRO Server](https://blogs.nvidia.com/blog/gdc-2026-virtual-game-development/) — GDC 2026：用 RTX PRO 服务器虚拟化游戏开发。
- **03-10** [As Open Models Spark AI Boom, NVIDIA Jetson Brings It to Life at the Edge](https://blogs.nvidia.com/blog/jetson-generative-ai-edge-oss/) — 开源模型掀起 AI 热潮，Jetson 把它带到边缘。
- **03-10** [NVIDIA and Thinking Machines Lab Announce Long-Term Gigawatt-Scale Strategic Partnership](https://blogs.nvidia.com/blog/nvidia-thinking-machines-lab/) — NVIDIA 与 Thinking Machines Lab 达成长期吉瓦级战略合作。
- **03-10** [NVIDIA and ComfyUI Streamline Local AI Video Generation for Game Developers and Creators at GDC](https://blogs.nvidia.com/blog/rtx-ai-garage-flux-ltx-video-comfyui-gdc/) — GDC：NVIDIA 与 ComfyUI 简化本地 AI 视频生成。
- **03-11** [New NVIDIA Nemotron 3 Super Delivers 5x Higher Throughput for Agentic AI](https://blogs.nvidia.com/blog/nemotron-3-super-agentic-ai/) — Nemotron 3 Super：1,200 亿参数开放混合 MoE 模型，agentic AI 吞吐提升 5 倍。
- **03-12** [GeForce NOW Raises the Game at the Game Developers Conference](https://blogs.nvidia.com/blog/geforce-now-thursday-gdc-2026/) — GDC 上的 GeForce NOW 更新。
- **03-12** [Into the Omniverse: How Industrial AI and Digital Twins Accelerate Design, Engineering and Manufacturing Across Industries](https://blogs.nvidia.com/blog/industrial-ai-digital-twins-omniverse/) — Into the Omniverse：工业 AI 和数字孪生加速设计、工程和制造（达索合作）。
- **03-16** [NVIDIA DSX Air Boosts Time to Token With Accelerated Simulation for AI Factories](https://blogs.nvidia.com/blog/dsx-air-simulation-ai-factories/) — DSX Air：在仿真中搭建 AI 工厂，部署时间从数月缩到数天。
- **03-16** [Roche Scales NVIDIA AI Factories Globally to Accelerate Drug Discovery, Diagnostic Solutions and Manufacturing Breakthroughs](https://blogs.nvidia.com/blog/roche-ai-factories-omniverse/) — 罗氏在全球部署 3,500 多块 Blackwell GPU，加速药物发现、诊断和制造。
- **03-17** [More Than Meets the Eye: NVIDIA RTX-Accelerated Computers Now Connect Directly to Apple Vision Pro](https://blogs.nvidia.com/blog/nvidia-cloudxr-apple-vision-pro/) — CloudXR 6.0 原生集成 visionOS，RTX 电脑可直连 Apple Vision Pro。
- **03-17** [GTC Spotlights NVIDIA RTX PCs and DGX Sparks Running Latest Open Models and AI Agents Locally](https://blogs.nvidia.com/blog/rtx-ai-garage-gtc-2026-nemoclaw/) — GTC 2026：RTX PC 和 DGX Spark 本地运行 Nemotron 3 和 OpenClaw 等 AI agent。
- **03-17** [Snap Decisions: How Open Libraries for Accelerated Data Processing Boost A/B Testing for Snapchat](https://blogs.nvidia.com/blog/snap-accelerated-data-processing/) — Snap 用 cuDF 加速 Google Cloud 上的 Spark，提升 A/B 测试效率。
- **03-17** [NVIDIA, Telecom Leaders Build AI Grids to Optimize Inference on Distributed Networks](https://blogs.nvidia.com/blog/telecom-ai-grids-inference/) — NVIDIA 与电信领军企业建设 AI 网格，在分布式网络上优化推理。
- **03-18** [From Simulation to Production: How to Build Robots With AI](https://blogs.nvidia.com/blog/build-robots-with-ai/) — 从仿真到量产：如何用 AI 构建机器人。
- **03-19** [Smooth Moves: 90 Frames-Per-Second Virtual Reality Arrives on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-virtual-reality-update/) — GeForce NOW 在 VR 设备上支持 90 FPS。
- **03-20** [NVIDIA GTC 2026: Live Updates on What’s Next in AI](https://blogs.nvidia.com/blog/gtc-2026-news/) — GTC 2026 实时更新（Vera Rubin、Groq 3 LPX、OpenShell 等）。
- **03-23** [How Autonomous AI Agents Become Secure by Design With NVIDIA OpenShell](https://blogs.nvidia.com/blog/secure-autonomous-ai-agents-openshell/) — OpenShell 如何让自主 AI agent 从设计上就安全。
- **03-24** [Advancing Open Source AI, NVIDIA Donates Dynamic Resource Allocation Driver for GPUs to Kubernetes Community](https://blogs.nvidia.com/blog/nvidia-at-kubecon-2026/) — KubeCon 欧洲：NVIDIA 向 Kubernetes 社区捐赠 GPU 动态资源分配（DRA）驱动。
- **03-25** [The Future of AI Is Open and Proprietary](https://blogs.nvidia.com/blog/ai-future-open-and-proprietary/) — Mistral、Perplexity、Cursor 等公司 CEO 认为 AI 的未来是开放与专有并存。
- **03-25** [Blowing Off Steam: How Power-Flexible AI Factories Can Stabilize the Global Energy Grid](https://blogs.nvidia.com/blog/power-flexible-ai-factories-energy-grid/) — Emerald AI 展示“功率灵活”的 AI 工厂可调节用电，稳定电网。
- **03-26** [Game On: Five New Titles Now Streaming on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-screamer/) — GeForce NOW 新增 5 款游戏。
- **03-26** [Into the Omniverse: NVIDIA GTC Showcases Virtual Worlds Powering the Physical AI Era](https://blogs.nvidia.com/blog/gtc-2026-virtual-worlds-physical-ai/) — Into the Omniverse：GTC 2026 展示驱动物理 AI 时代的虚拟世界。
- **03-31** [Efficiency at Scale: NVIDIA, Energy Leaders Accelerating Power‑Flexible AI Factories to Fortify the Grid](https://blogs.nvidia.com/blog/energy-efficiency-ai-factories-grid/) — CERAWeek：NVIDIA 与能源企业推进功率灵活的 AI 工厂。

## 4 月（20 篇）

- **04-02** [Press Start on April: GeForce NOW Brings 10 Games to the Cloud](https://blogs.nvidia.com/blog/geforce-now-thursday-april-2026-games-list/) — GeForce NOW 4 月新增 10 款游戏，含《PRAGMATA》。
- **04-02** [From RTX to Spark: NVIDIA Accelerates Gemma 4 for Local Agentic AI](https://blogs.nvidia.com/blog/rtx-ai-garage-open-models-google-gemma-4/) — NVIDIA 在 RTX PC、DGX Spark 和边缘设备上加速 Gemma 4。
- **04-08** [Thomas Chen Helps NVIDIA Systems Launch Without a Hitch](https://blogs.nvidia.com/blog/nvidia-life-thomas-chen/) — 员工故事：Thomas Chen 确保系统顺利上市。
- **04-09** [Strength and Destiny Collide: ‘Samson: A Tyndalston Story’ Arrives in the Cloud](https://blogs.nvidia.com/blog/geforce-now-thursday-samson-a-tyndalston-story/) — 《Samson: A Tyndalston Story》登陆 GeForce NOW。
- **04-10** [National Robotics Week — Latest Physical AI Research, Breakthroughs and Resources](https://blogs.nvidia.com/blog/national-robotics-week-2026/) — 2026 美国国家机器人周：NVIDIA 物理 AI 研究与资源。
- **04-15** [Rethinking AI TCO: Why Cost per Token Is the Only Metric That Matters](https://blogs.nvidia.com/blog/lowest-token-cost-ai-factories/) — 重新思考 AI 总拥有成本：每 token 成本是唯一重要的指标。
- **04-15** [New Adobe Premiere Color Grading Mode Accelerated on NVIDIA GPUs](https://blogs.nvidia.com/blog/rtx-ai-garage-nab-adobe-premiere-color-mode/) — Adobe Premiere 新调色模式获 NVIDIA GPU 加速。
- **04-16** [No Need for Space Gear — Capcom’s ‘PRAGMATA’ Joins GeForce NOW on Launch Day](https://blogs.nvidia.com/blog/geforce-now-thursday-pragmata/) — 卡普空《PRAGMATA》首发登陆 GeForce NOW。
- **04-16** [NVIDIA Honors Partners of the Year Leading AI Innovation Across Europe, Middle East and Africa](https://blogs.nvidia.com/blog/nvidia-partner-network-awards-emea-2026/) — NVIDIA 表彰欧洲、中东、非洲年度合作伙伴。
- **04-20** [Autonomous AI at Scale: Adobe Agents Unlock Breakthrough Creative Intelligence With NVIDIA and WPP](https://blogs.nvidia.com/blog/adobe-ai-agents-nvidia-wpp/) — Adobe 的创意 AI agent 借 OpenShell 运行时保护，与 NVIDIA 和 WPP 规模化生成品牌内容。
- **04-20** [NVIDIA and Partners Showcase the Future of AI-Driven Manufacturing at Hannover Messe 2026](https://blogs.nvidia.com/blog/ai-manufacturing-hannover-messe/) — 汉诺威工业展 2026：AI 驱动的制造。
- **04-22** [From Rainforests to Recycling Plants: 5 Ways NVIDIA AI Is Protecting the Planet](https://blogs.nvidia.com/blog/earth-day-2026-ai-accelerated-computing/) — 地球日：NVIDIA AI 保护地球的五种方式。
- **04-22** [NVIDIA and Google Cloud Collaborate to Advance Agentic and Physical AI](https://blogs.nvidia.com/blog/google-cloud-agentic-physical-ai-factories/) — NVIDIA 与 Google Cloud 合作：基于 Vera Rubin 的 A5X 实例最多可扩展到近 100 万块 Rubin GPU。
- **04-23** [Making Sense of the Early Universe](https://blogs.nvidia.com/blog/ai-gpu-early-universe-astronomy/) — AI 和 GPU 帮助天文学家理解早期宇宙。
- **04-23** [Tag, You’re It: GeForce NOW Levels Up Game Discovery With Xbox Game Pass and Ubisoft+ Labels](https://blogs.nvidia.com/blog/geforce-now-thursday-in-app-labels/) — GeForce NOW 新增 Game Pass 和 Ubisoft+ 标签。
- **04-23** [OpenAI’s New GPT-5.5 Powers Codex on NVIDIA Infrastructure — and NVIDIA Is Already Putting It to Work](https://blogs.nvidia.com/blog/openai-codex-gpt-5-5-ai-agents/) — OpenAI 的 GPT-5.5 在 NVIDIA 基础设施上驱动 Codex，1 万多名 NVIDIA 员工提前使用。
- **04-28** [Into the Omniverse: Manufacturing’s Simulation-First Era Has Arrived](https://blogs.nvidia.com/blog/manufacturing-simulation-first/) — Into the Omniverse：制造业进入“仿真优先”时代。
- **04-28** [NVIDIA Launches Nemotron 3 Nano Omni Model, Unifying Vision, Audio and Language for up to 9x More Efficient AI Agents](https://blogs.nvidia.com/blog/nemotron-3-nano-omni-multimodal-ai-agents/) — Nemotron 3 Nano Omni：统一视觉、音频和语言的开放模型，AI agent 效率最高提升 9 倍。
- **04-30** [It’s Gonna Be May: 16 Games Hit the Cloud This Month, With More NVIDIA GeForce RTX 5080 Power](https://blogs.nvidia.com/blog/geforce-now-thursday-may-2026-games-list/) — GeForce NOW 5 月新增 16 款游戏，RTX 5080 覆盖几乎全部游戏库。
- **04-30** [Nemotron Labs: What OpenClaw Agents Mean for Every Organization](https://blogs.nvidia.com/blog/what-openclaw-agents-mean-for-every-organization/) — Nemotron Labs：OpenClaw 和 NemoClaw 如何帮企业安全部署长时运行的自主 agent。

## 5 月（18 篇）

- **05-05** [NVIDIA and ServiceNow Partner on New Autonomous AI Agents for Enterprises](https://blogs.nvidia.com/blog/servicenow-autonomous-ai-agents-enterprises/) — ServiceNow Knowledge 2026：双方合作推出受治理的企业自主 AI agent。
- **05-06** [NVIDIA Spectrum-X — the Open, AI-Native Ethernet Fabric — Sets the Standard for Gigascale AI, Now With MRC](https://blogs.nvidia.com/blog/spectrum-x-ethernet-mrc/) — Spectrum-X 以太网新增 MRC（多路径可靠连接）传输协议，面向千兆级 AI。
- **05-07** [Powering the Next American Century: US Energy Secretary Chris Wright and NVIDIA’s Ian Buck on the Genesis Mission](https://blogs.nvidia.com/blog/energy-secretary-chris-wright-ian-buck/) — 美国能源部长与 NVIDIA 的 Ian Buck 谈“创世纪计划”和 AI 能源。
- **05-07** [Linked and Loaded: Gaijin Single Sign-On Now Available on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-gaijin-sso/) — GeForce NOW 支持 Gaijin 单点登录。
- **05-10** [‘Your Career Starts at the Beginning of the AI Revolution,’ NVIDIA CEO Tells Graduates](https://blogs.nvidia.com/blog/nvidia-ceo-carnegie-mellon-commencement-address/) — 黄仁勋在卡内基梅隆大学毕业典礼致辞：你们的职业生涯始于 AI 革命的开端。
- **05-12** [NVIDIA and SAP Bring Trust to Specialized Agents](https://blogs.nvidia.com/blog/sap-specialized-agents/) — SAP Sapphire：NVIDIA 与 SAP 为专门 agent 带来可信度。
- **05-13** [NVIDIA, Ineffable Intelligence Team Up to Build the Future of Reinforcement Learning Infrastructure](https://blogs.nvidia.com/blog/ineffable-intelligence-reinforcement-learning-infrastructure/) — NVIDIA 与 Ineffable Intelligence 合作构建强化学习基础设施。
- **05-13** [Hermes Unlocks Self-Improving AI Agents, Powered by NVIDIA RTX PCs and DGX Spark](https://blogs.nvidia.com/blog/rtx-ai-garage-hermes-agent-dgx-spark/) — Hermes 自我进化 AI agent 在 RTX PC 和 DGX Spark 上运行。
- **05-14** [Sea You in the Cloud: ‘Subnautica 2’ Early Access Dives Onto GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-subnautica-2/) — 《深海迷航 2》抢先体验登陆 GeForce NOW。
- **05-18** [NVIDIA CEO Jensen Huang at Dell Technologies World: ‘Demand Is Going Parabolic, Utterly Parabolic’](https://blogs.nvidia.com/blog/dell-technologies-agent-enterprise-ai/) — 戴尔科技世界：黄仁勋称“需求呈抛物线式增长”。
- **05-19** [NVIDIA and Google Cloud Empower the Next Wave of AI Builders](https://blogs.nvidia.com/blog/google-cloud-developer-community-ai-builders/) — NVIDIA 与 Google Cloud 联合开发者社区超过 10 万人。
- **05-21** [License to Stream: ‘007 First Light’ Coming to GeForce NOW With an Ultimate Bundle](https://blogs.nvidia.com/blog/geforce-now-thursday-007-first-light-ultimate-bundle/) — 《007：First Light》将登陆 GeForce NOW，买一年 Ultimate 送游戏。
- **05-21** [NVIDIA GTC Taipei at COMPUTEX: Live Updates on What’s Next in AI](https://blogs.nvidia.com/blog/nvidia-gtc-taipei-computex-2026-news/) — GTC 台北（COMPUTEX 2026）实时更新。
- **05-26** [NVIDIA Vera CPU Is ‘Packing a Heavy-Hitting Punch’ Against Competition](https://blogs.nvidia.com/blog/vera-cpu-phoronix/) — Phoronix 基准：Vera CPU 在 agentic AI 负载上性能和内存表现领先。
- **05-27** [AI Factories: The New Infrastructure of Intelligence](https://blogs.nvidia.com/blog/ai-factories-the-new-infrastructure-of-intelligence/) — AI 工厂是“token 工厂”：把电力实时转化为智能的新基础设施。
- **05-28** [The Name’s Gaming … Cloud Gaming: ‘007 First Light’ Launches on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-007-first-light-launch/) — 《007：First Light》登陆 GeForce NOW。
- **05-28** [NVIDIA Research Advances Robotics From Simulation to the Real World](https://blogs.nvidia.com/blog/icra-research-robotics-simulation-to-real-world/) — ICRA：八篇 NVIDIA 研究论文推进机器人从仿真走向现实。
- **05-28** [Sidney Knowles Puts AI to Work Inside NVIDIA](https://blogs.nvidia.com/blog/nvidia-life-sidney-knowles/) — 员工故事：机器学习工程师 Sidney Knowles 把 AI 用于 NVIDIA 内部。

## 6 月（48 篇）

- **06-01** [NVIDIA AI Cloud Ecosystem Expands Worldwide to Meet Global AI Compute Demand](https://blogs.nvidia.com/blog/ai-cloud-ecosystem/) — NVIDIA AI 云生态在全球扩展，满足 AI 算力需求。
- **06-01** [How Cosmos 3 Helps Physical AI Think Before It Acts](https://blogs.nvidia.com/blog/cosmos-3-physical-ai-open-world-foundation-model/) — Cosmos 3：开放世界基础模型，融合视觉推理、多模态生成和动作预测，让物理 AI“先想后做”。
- **06-01** [NVIDIA Factory Operations Blueprint Gives Factories a New AI Brain](https://blogs.nvidia.com/blog/factory-operations-fox-blueprint-ai-brain/) — FOX 工厂运营蓝图：构建自主工厂管理 agent。
- **06-01** [NVIDIA Levels Up Local AI Agents Across RTX PCs and DGX Spark](https://blogs.nvidia.com/blog/rtx-ai-garage-computex-spark-local-agents/) — GTC 台北：OpenShell 把安全 agent 带到 Windows，推理性能翻倍。
- **06-01** [Taiwan’s Industry Titans Turbocharge World’s AI Infrastructure Buildout With NVIDIA](https://blogs.nvidia.com/blog/taiwan-ecosystem-ai-infrastructure/) — 台湾半导体和电子制造巨头用 NVIDIA AI 加速全球 AI 基础设施建设。
- **06-02** [Why Financial Institutions Are Converging on Transaction Foundation Models to Build Their Own Intelligence](https://blogs.nvidia.com/blog/financial-institutions-transaction-foundation-models/) — 为什么金融机构纷纷构建自己的交易基础模型。
- **06-02** [Industrial Software Leaders Build Secure, Autonomous AI Engineers With NVIDIA NemoClaw](https://blogs.nvidia.com/blog/industrial-software-leaders-secure-autonomous-ai-engineers-nemoclaw/) — 工业软件厂商用 NemoClaw 构建安全的自主 AI 工程师，把数周仿真工作压缩到几小时。
- **06-02** [NVIDIA Jetson Brings Agentic AI to the Physical World](https://blogs.nvidia.com/blog/jetson-agentic-ai-physical-world/) — JetPack 7.2 和 NemoClaw 支持让 Jetson 具备运行 agent 的能力。
- **06-02** [NVIDIA Partners With Microsoft on Unified Stack for Agentic AI Deployment, From Windows Devices to Cloud to Local](https://blogs.nvidia.com/blog/microsoft-build-windows-local-cloud-devices/) — Microsoft Build：NVIDIA 与微软打造从 Windows 设备到云的统一 agentic AI 部署栈。
- **06-03** [NVIDIA Enables the Next Era Of Physical AI Research With Agent Skills For Autonomous Vehicles, Robotics And Vision AI](https://blogs.nvidia.com/blog/cvpr-physical-ai-research-agent-skills/) — CVPR：基于 Cosmos 3 的物理 AI agent 技能，加速自动驾驶、机器人和视觉 AI 研究。
- **06-03** [NVIDIA Research Unlocks Advanced Grasping, Smarter Autonomous Driving and Agent Training at Scale](https://blogs.nvidia.com/blog/cvpr-research-grasping-driving-agent-training/) — NVIDIA 研究在抓取、自动驾驶和大规模 agent 训练上取得突破。
- **06-04** [Forecast: Fun Ahead — 18 Games Join in June to Stream on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-june-2026-games-list/) — GeForce NOW 6 月新增 18 款游戏。
- **06-05** [Seoul Purpose: How NVIDIA and South Korea Are Building the Future of AI](https://blogs.nvidia.com/blog/korea-ecosystem-2026/) — NVIDIA 与韩国共建 AI 未来：主权 AI 基础设施和机器人。
- **06-07** [NVIDIA, KRAFTON, NC and Reigning ‘League of Legends’ Champions T1 Celebrate RTX Spark at Korea’s PC Bangs](https://blogs.nvidia.com/blog/krafton-nc-t1-korea-gaming-pc-bang-rtx-spark/) — 黄仁勋在韩国网吧推广 RTX Spark，与 KRAFTON、NC 和 T1 战队同台。
- **06-07** [NVIDIA and Doosan Group Collaborate to Advance Physical AI and AI Factory Infrastructure](https://blogs.nvidia.com/blog/nvidia-and-doosan-group-physical-ai/) — NVIDIA 与斗山集团合作推进物理 AI 和 AI 工厂基础设施。
- **06-08** [NVIDIA and LG Group Build an AI Factory to Advance Physical AI, Mobility and AI Infrastructure](https://blogs.nvidia.com/blog/nvidia-and-lg-group-ai-factory/) — NVIDIA 与 LG 集团共建 AI 工厂，服务机器人、自动驾驶和数据中心技术。
- **06-08** [How the UK Is Turning Sovereign AI Ambition Into Action With NVIDIA Technologies](https://blogs.nvidia.com/blog/uk-sovereign-ai-advancements/) — 英国把主权 AI 雄心落到实处的一年。
- **06-09** [NVIDIA Confidential Computing to Help Expand Apple’s Private Cloud Compute](https://blogs.nvidia.com/blog/nvidia-confidential-computing-apple-private-cloud-compute/) — WWDC：NVIDIA 机密计算 GPU 将支持苹果 Private Cloud Compute 的服务端推理。
- **06-10** [For Robotaxis, Safety Must Be Built In, Not Bolted On](https://blogs.nvidia.com/blog/halos-os-robotaxi-safety/) — Robotaxi 的安全必须内建：Halos OS 提供安全认证的平台软件和 AI 护栏。
- **06-10** [NVIDIA Accelerates Google DeepMind’s DiffusionGemma for Local AI](https://blogs.nvidia.com/blog/rtx-ai-garage-local-gemma-diffusion/) — NVIDIA 加速 Google DeepMind 的 DiffusionGemma（并行生成文本的扩散模型）本地运行。
- **06-11** [Save Big and Play Bigger: GeForce NOW Summer Sale Brings Major Membership Savings](https://blogs.nvidia.com/blog/geforce-now-thursday-summer-sale-2026/) — GeForce NOW 夏季促销。
- **06-12** [NVIDIA Blackwell Leads on First Agentic AI Infrastructure Benchmark](https://blogs.nvidia.com/blog/nvidia-blackwell-agentperf-artificial-analysis/) — Artificial Analysis 首个 agentic AI 基础设施基准 AgentPerf：Blackwell 领先。
- **06-16** [Fastest, Largest, Strongest: NVIDIA Blackwell Sweeps MLPerf Training 6.0](https://blogs.nvidia.com/blog/blackwell-mlperf-training-6-0/) — MLPerf Training 6.0：Blackwell 包揽全部项目。
- **06-16** [Coherent Breaks Ground on Expanded Texas Facility, Scaling AI’s Optical Backbone](https://blogs.nvidia.com/blog/coherent-texas-ai-optical/) — Coherent 扩建德州工厂，量产 AI 光互连器件。
- **06-16** [HPE AI Factory With NVIDIA Expands for the Era of Agents](https://blogs.nvidia.com/blog/hpe-ai-factory-agentic-enterprise/) — HPE AI 工厂扩展：加入 Vera CPU 和 NVIDIA Agent Toolkit。
- **06-16** [Hands Free, AIs Forward: NVIDIA XR AI Brings Agents to AR Glasses](https://blogs.nvidia.com/blog/nvidia-xr-ai/) — NVIDIA XR AI 公测：为 AR 眼镜构建多模态 AI agent 的框架。
- **06-18** [How FERC’s Large-Load Interconnection Actions Help Address Grid Stress, Improve Affordability](https://blogs.nvidia.com/blog/ferc-large-load-interconnection/) — 美国联邦能源监管委员会的大负荷并网新规如何缓解电网压力。
- **06-18** [France Advances Europe’s AI Future With NVIDIA Technologies](https://blogs.nvidia.com/blog/france-advances-europes-ai-future/) — 法国借 NVIDIA 技术推进欧洲 AI：新 AI 工厂、国家算力和开放前沿模型。
- **06-18** [Sync and Stream: GeForce NOW Connects to Members’ Game Libraries Across Devices](https://blogs.nvidia.com/blog/geforce-now-thursday-game-stores/) — GeForce NOW 跨设备连接各大游戏商店库。
- **06-18** [At Cannes Lions, NVIDIA Partners Reshape Advertising and Marketing With AI](https://blogs.nvidia.com/blog/nvidia-ai-marketing-advertising-cannes-lions/) — 戛纳狮子节：NVIDIA 合作伙伴用 AI 重塑广告营销。
- **06-22** [From Materials Simulation to Experimental Astronomy, New NVIDIA AI Software Unlocks Scientific Discoveries](https://blogs.nvidia.com/blog/ai-for-science-software-cuda/) — 新的 NVIDIA AI for Science 软件：从材料模拟到实验天文学。
- **06-22** [Eco Wave Power Turns Waves Into Watts With NVIDIA AI Infrastructure and Digital Twins](https://blogs.nvidia.com/blog/eco-wave-power-ai-digital-twins/) — Eco Wave Power 用 NVIDIA AI 和数字孪生开发波浪发电。
- **06-22** [At ISC, JUPITER Shows What Exascale Science Looks Like](https://blogs.nvidia.com/blog/jupiter-exascale-supercomputing-science/) — ISC：欧洲首台百亿亿次超算 JUPITER 的科学成果（脑图谱、气候建模等）。
- **06-22** [Hotter Than a Hot Tub: The 45°C Breakthrough to Cool AI’s Biggest Machines](https://blogs.nvidia.com/blog/liquid-cooling-ai-factories/) — 45°C 温水液冷：NVIDIA 最新 AI 服务器可用比热水浴缸还热的冷却液。
- **06-22** [NAIRR Science Program Reshapes Scientific Research, Powered by NVIDIA AI Infrastructure](https://blogs.nvidia.com/blog/nairr-scientific-research-ai-infrastructure/) — 美国 NAIRR 试点计划借 NVIDIA 基础设施推动科研。
- **06-22** [NVIDIA Vera CPU Opens the Way for Agentic Scientific AI at Los Alamos National Laboratory](https://blogs.nvidia.com/blog/nvidia-vera-cpu-los-alamos-national-laboratory/) — 洛斯阿拉莫斯实验室的 Mission、Vision、Veritas 超算采用 Vera CPU，推进科学 AI agent。
- **06-23** [How Businesses Are Building Specialized AI They Can Trust](https://blogs.nvidia.com/blog/nvidia-agent-toolkit-open-models-tools-skills-secure-runtime-ai-agents/) — NVIDIA Agent Toolkit：模型、工具、技能和安全运行时，帮企业构建可信的专门 AI。
- **06-23** [NVIDIA Brings Trusted, 24/7 AI Agents to Telecom Operations](https://blogs.nvidia.com/blog/telecom-ai-agents-dtw-ignite-2026/) — DTW Ignite 2026：NVIDIA 为电信运营带来可信的 24/7 AI agent。
- **06-23** [NVIDIA Powers Over 400 of the World’s 500 Fastest Supercomputers](https://blogs.nvidia.com/blog/top500-green500-supercomputers-isc-2026/) — TOP500：NVIDIA 技术驱动全球前 500 超算中的 400 多台（81%）。
- **06-24** [NVIDIA and AWS Collaborate to Bring AI to Production at Scale](https://blogs.nvidia.com/blog/nvidia-aws-ai-production-scale/) — NVIDIA 与 AWS 合作把 AI 规模化投入生产（OpenSearch、EC2）。
- **06-25** [The Ultimate Summer Sale Pairing: Steam Sale Meets GeForce NOW Discounts](https://blogs.nvidia.com/blog/geforce-now-thursday-steam-summer-sale-2026/) — Steam 夏促与 GeForce NOW 折扣。
- **06-29** [Claude Meets Blackwell Ultra: Anthropic’s Models Now Run on NVIDIA GB300 in Azure](https://blogs.nvidia.com/blog/anthropic-nvidia-gb300-blackwell-ultra-microsoft-azure/) — Anthropic 的 Claude 模型在 Azure 上运行于 GB300 Blackwell Ultra，在 Microsoft Foundry 中全面可用。
- **06-29** [Firefly Aerospace Operates NVIDIA Jetson in Lunar Orbit for the First Time](https://blogs.nvidia.com/blog/firefly-aerospace-nvidia-jetson-lunar-orbit/) — Firefly Aerospace 首次在月球轨道上运行 Jetson（Ocula 月面成像服务）。
- **06-29** [Open Models, Closed Environments: Palantir Brings Secure AI to US Agencies With NVIDIA Nemotron](https://blogs.nvidia.com/blog/palantir-secure-ai-us-agencies-nemotron-open-models/) — Palantir 用 Nemotron 开放模型为美国政府机构提供封闭环境中的安全 AI。
- **06-30** [NVIDIA BioNeMo Agent Toolkit Brings Accelerated AI to Life Sciences Researchers in Claude Science](https://blogs.nvidia.com/blog/claude-science-bionemo-agent-toolkit/) — BioNeMo Agent Toolkit 接入 Anthropic 的 Claude Science，为生命科学研究者提供加速 AI。
- **06-30** [How NVIDIA’s Inference Software Stack Powers the Lowest Token Cost](https://blogs.nvidia.com/blog/inference-software-lowest-token-cost/) — NVIDIA 推理软件栈如何实现最低 token 成本（Baseten、Cognition、Cursor 等案例）。
- **06-30** [How Jaiveer Singh Is Helping Robots — and Developers — Move Faster](https://blogs.nvidia.com/blog/nvidia-life-jaiveer-singh/) — 员工故事：Jaiveer Singh 帮机器人和开发者跑得更快。
- **06-30** [Into the Omniverse: Three Workflows for Improving Vision AI Agent Accuracy With Synthetic Data and Fine-Tuning](https://blogs.nvidia.com/blog/vision-ai-agent-skills-omniverse-metropolis/) — Into the Omniverse：用合成数据和微调提升视觉 AI agent 精度的三种工作流。

## 7 月（28 篇）

- **07-02** [Joyride Through July With 12 Games Coming to GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-july-2026-games-list/) — GeForce NOW 7 月新增 12 款游戏。
- **07-02** [NVIDIA Unlocks AI Compute at Scale, Inviting Partners to Power the AI Infrastructure Buildout](https://blogs.nvidia.com/blog/nvidia-unlocks-ai-compute-at-scale-capital-partners-to-power-ai-infrastructure-buildout/) — NVIDIA 与 AI 云合作部署大规模多租户 AI 工厂，邀请资本伙伴参与基础设施建设。
- **07-06** [How Nations Are Deploying AI for Strategic Priorities](https://blogs.nvidia.com/blog/nations-deploy-ai-strategic-priorities/) — 各国如何围绕战略重点部署 AI。
- **07-06** [How Open Models Are Driving AI Research](https://blogs.nvidia.com/blog/open-models-icml-2026/) — ICML：Nemotron、Cosmos、BioNeMo 等开放模型推动 AI 研究。
- **07-07** [NVIDIA and Hugging Face Bring New Models and Frameworks to LeRobot for the Open Robotics Community](https://blogs.nvidia.com/blog/hugging-face-lerobot-models-frameworks-open-robotics/) — NVIDIA 与 Hugging Face 为 LeRobot 带来 GR00T 1.7、Isaac Teleop 等。
- **07-07** [AI Innovators Adopt NVIDIA Vera — Why Max Single-Threaded CPU at Scale Matters](https://blogs.nvidia.com/blog/nvidia-vera-max-single-threaded-cpu-at-scale/) — 为什么 agent 时代需要大规模的极致单线程 CPU：AI 创新者采用 Vera。
- **07-08** [NVIDIA Nemotron Achieves Benchmark-Leading Performance With LangChain Deep Agents Harness](https://blogs.nvidia.com/blog/nemotron-langchain-agents-open-stack/) — Nemotron 3 Ultra 在 LangChain Deep Agents 框架中性能领先，成本低于顶级闭源模型。
- **07-09** [GeForce NOW Turns Up the Heat With New GeForce RTX 5080-Powered Toronto Server](https://blogs.nvidia.com/blog/geforce-now-thursday-toronto-expansion/) — GeForce NOW 新增多伦多 RTX 5080 服务器。
- **07-14** [Nemotron Labs: How Open Models Give Enterprises and Nations AI They Can Trust, Control and Customize](https://blogs.nvidia.com/blog/nemotron-open-models-ai-trust-control-customize/) — Nemotron Labs：开放模型如何让企业和国家拥有可信、可控、可定制的 AI。
- **07-14** [Why Performance per Watt Is the Ultimate Metric for AI Infrastructure Efficiency](https://blogs.nvidia.com/blog/performance-per-watt-ai-infrastructure-efficiency/) — 为什么每瓦性能是 AI 基础设施效率的终极指标。
- **07-15** [NVIDIA and Japan Bring Full-Stack AI and Robotics to Every Industry](https://blogs.nvidia.com/blog/japan-ecosystem-2026/) — NVIDIA 与日本把全栈 AI 和机器人带到各行业。
- **07-15** [NVIDIA Introduces New Jetson Thor Computers to Advance Mainstream Robotics and Edge AI](https://blogs.nvidia.com/blog/jetson-thor-robotics-edge-ai-agent/) — 新 Jetson Thor T3000 和 T2000 模块，推动主流机器人和边缘 AI。
- **07-16** [Sharpen the Sword, Skip the Downloads — ‘Onimusha: Way of the Sword’ Is Coming to GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-onimusha-coming/) — GeForce NOW 在印度正式上线，《鬼武者：剑之道》即将登陆。
- **07-17** [NVIDIA Vera Rubin Maximizes Intelligence per Dollar for Post-Training Workloads — a Key Metric for Agentic AI](https://blogs.nvidia.com/blog/nvidia-vera-rubin-post-training-intelligence-per-dollar/) — Vera Rubin 在后训练负载上实现最高的“每美元智能”。
- **07-20** [Bristol Myers Squibb Building Life Science Industry’s Most Advanced AI Factory on NVIDIA Vera Rubin](https://blogs.nvidia.com/blog/bristol-myers-squibb-building-life-science-industrys-most-advanced-ai-factory-on-nvidia-vera-rubin/) — 百时美施贵宝基于 Vera Rubin 建设生命科学业最先进的 AI 工厂。
- **07-20** [At SIGGRAPH, NVIDIA Advances Graphics and Simulation With Agentic and Physical AI](https://blogs.nvidia.com/blog/siggraph-news-2026/) — SIGGRAPH 2026：agentic 和物理 AI 推进图形与仿真。
- **07-21** [Built for Vera Rubin, NVIDIA Spectrum-6 Arrives in Gigascale AI Factories](https://blogs.nvidia.com/blog/nvidia-spectrum-six-arrives-in-gigascale-ai-factories/) — 为 Vera Rubin 打造的 Spectrum-6 以太网进入千兆级 AI 工厂，连接数十万 GPU。
- **07-21** [NVIDIA Vera Rubin Driving Performance Per Watt, Lowest Token Cost for Partners Worldwide](https://blogs.nvidia.com/blog/vera-rubin/) — Vera Rubin 在全球量产爬坡，300 家伙伴支持，CoreWeave、Google Cloud、微软等部署。
- **07-21** [Built in Fort Worth: Wistron Opens Advanced Manufacturing Plant to Produce NVIDIA AI Systems](https://blogs.nvidia.com/blog/wistron-manufacturing-texas/) — 纬创在德州沃斯堡开设工厂生产 NVIDIA AI 系统。
- **07-22** [NVIDIA Open Sources First GPU-Accelerated Medical Physics Simulation Framework](https://blogs.nvidia.com/blog/medical-physics-simulation-open-source/) — NVIDIA 开源首个 GPU 加速医学物理仿真框架。
- **07-23** [GeForce NOW Sets Sail With ‘Path of Exile: Curse of the Allflame’ Joining the Cloud](https://blogs.nvidia.com/blog/geforce-now-thursday-path-of-exile-allflame/) — 《流放之路》新内容等登陆 GeForce NOW。
- **07-23** [NVIDIA AI Supercomputer Comes Online at Naval Postgraduate School](https://blogs.nvidia.com/blog/naval-postgraduate-school-dgx-ai-supercomputer/) — 黄仁勋出席海军研究生院 AI 超算启用仪式。
- **07-24** [At AI Summit, South Korea Outlines Its AI Future With NVIDIA and Partners](https://blogs.nvidia.com/blog/ai-summit-korea-partners-and-nvidia/) — 旧金山 AI 峰会：韩国总统与韩国企业阐述与 NVIDIA 共建的 AI 未来。
- **07-27** [Industry Leaders Unite in Open Secure AI Alliance for AI Safety and Security](https://blogs.nvidia.com/blog/open-secure-ai-alliance/) — NVIDIA 与创始成员成立开放安全 AI 联盟，共建并共享 AI 安全工具。
- **07-27** [NVIDIA Harnesses Vera CPU to Speed Up Design of Next-Generation CPUs and GPUs](https://blogs.nvidia.com/blog/vera-cpu-eda/) — NVIDIA 用 Vera CPU 加速下一代 CPU 和 GPU 的芯片设计。
- **07-28** [Powerful Compute So Compact, It’s Clutch — Build AI Anywhere With NVIDIA Jetson](https://blogs.nvidia.com/blog/build-ai-with-nvidia-jetson/) — Jetson：随处构建 AI 的紧凑算力。
- **07-30** [2,000 Interns, One Mission: Shape the Future of AI at NVIDIA](https://blogs.nvidia.com/blog/2026-interns/) — 2,000 名实习生加入 NVIDIA。
- **07-30** [Best in Class: Stream PC Games and Study on the Same Laptop With GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-back-to-school-2026/) — 返校季：在学习用笔记本上用 GeForce NOW 玩 PC 游戏。

## 8 月（24 篇）

- **08-04** [As AI Increases Demands on Memory, Storage Steps Up](https://blogs.nvidia.com/blog/ai-storage-fms/) — FMS：AI 对内存需求剧增，存储如何跟上（GPU 直接访问存储）。
- **08-04** [NVIDIA Alpamayo 2 Super, the Frontier Open Model for Robotaxis and Autonomous Vehicles, Now Available for Commercial Use](https://blogs.nvidia.com/blog/alpamayo-2-super-open-model-now-available/) — Alpamayo 2 Super 开放商用：面向 Robotaxi 和自动驾驶的前沿开放模型，决策可检查。
- **08-04** [NVIDIA Joins NSF State and Regional AI Hubs Program to Expand AI Research and Education Across the US](https://blogs.nvidia.com/blog/nsf-state-regional-ai-hub-program/) — NVIDIA 参与美国国家科学基金会州和区域 AI 基础设施中心计划。
- **08-04** [AI Leaders Propose SAFE Guidelines for Cybersecurity Transparency](https://blogs.nvidia.com/blog/open-secure-ai-alliance-contributions/) — 开放安全 AI 联盟（120 多家成员）提出网络安全透明度 SAFE 指南。
- **08-05** [NVIDIA and Partners Build in America, for America](https://blogs.nvidia.com/blog/nvidia-and-partners-build-in-america-for-america/) — NVIDIA 与伙伴投资美国制造、供应链、电网和技术工人。
- **08-06** [GeForce NOW Shakes Up August With 26 New Games](https://blogs.nvidia.com/blog/geforce-now-thursday-august-2026-games-list/) — GeForce NOW 8 月新增 26 款游戏。
- **08-06** [Into the Omniverse: How Open World Models Push the Frontier of Physical AI](https://blogs.nvidia.com/blog/open-world-models-physical-ai/) — Into the Omniverse：开放世界模型如何推进物理 AI 前沿。
- **08-08** [Firebird Launches CIS Region’s Largest AI Factory in Armenia](https://blogs.nvidia.com/blog/firebird-ai-factory-armenia-blackwell-rubin-dsx/) — Firebird 在亚美尼亚启动独联体地区最大的 AI 工厂。
- **08-11** [Why Scaling AI Compute Performance Requires a New Power Architecture](https://blogs.nvidia.com/blog/800-vdc-power-architecture-ai-factory/) — 为什么扩展 AI 算力需要新的 800 VDC 供电架构。
- **08-11** [NVIDIA and Local AI Community Fuel Open Source Models and Intelligent Agents](https://blogs.nvidia.com/blog/local-ai-open-source-models-agents-nemotron/) — NVIDIA 与本地 AI 社区推进开源模型和智能 agent。
- **08-11** [NVIDIA Nemotron 3.5 Lightning and NeMo Switchyard Deliver Faster, Smarter, More Efficient Agentic AI](https://blogs.nvidia.com/blog/nemotron-lightning-switchyard-rtx-dgx/) — Nemotron 3.5 Lightning 和 NeMo Switchyard：更快、更高效的 agentic AI。
- **08-12** [NVIDIA AI Factory Compute Is Becoming an Investable Asset Class](https://blogs.nvidia.com/blog/nvidia-ai-factory-compute/) — NVIDIA 与 Apollo、贝莱德、黑石、博枫、高盛、KKR 合作，让 AI 工厂算力成为可投资资产类别。
- **08-12** [NVIDIA CEO Tops Glassdoor’s 2026 List of Best CEOs](https://blogs.nvidia.com/blog/nvidia-life-glassdoor-best-ceo-2026/) — 黄仁勋位居 Glassdoor 2026 最佳 CEO 榜首。
- **08-13** [Class Is in Session: GeForce NOW Levels Up Linux, Chromebooks and More](https://blogs.nvidia.com/blog/geforce-now-thursday-linux-native-app/) — GeForce NOW 改进 Linux 和 Chromebook 体验。
- **08-14** [Universitas Gadjah Mada, Indosat and NVIDIA Open Indonesia’s First University AI Center to Develop Local AI Talent](https://blogs.nvidia.com/blog/ugm-indosat-nvidia-ai-technology-center/) — 加查马达大学、Indosat 与 NVIDIA 开设印尼首个大学 AI 中心。
- **08-17** [Securing the Infrastructure of Intelligence](https://blogs.nvidia.com/blog/securing-the-infrastructure-of-intelligence/) — 保障智能基础设施：土地、电力和厂房是 AI 工厂的下一个关键资源。
- **08-20** [Bring the Fire: Play Games on GeForce NOW With New Firefox Browser Support](https://blogs.nvidia.com/blog/geforce-now-thursday-firefox/) — GeForce NOW 支持 Firefox 浏览器。
- **08-24** [How XPUs Meet a World-Class AI Factory](https://blogs.nvidia.com/blog/nvlink-fusion-xpu-ai-factory/) — 定制芯片（XPU）如何通过 NVLink Fusion 融入一流 AI 工厂。
- **08-24** [With Groq 3 LPX in Full Production, NVIDIA Extends Vera Rubin Inference for Agents](https://blogs.nvidia.com/blog/vera-rubin-lpx-spectrum-x-nvlink-fusion/) — Groq 3 LPX 全面量产，NVIDIA 为 agent 扩展 Vera Rubin 推理能力。
- **08-24** [Up to 30x More Work Per Watt: NVIDIA Vera Rubin NVL72 Sets a New Efficiency Standard for AI Agents](https://blogs.nvidia.com/blog/vera-rubin-nvl72-efficiency-ai-agents/) — SemiAnalysis AgentX 数据：Vera Rubin NVL72 在 agentic 编程负载上每瓦工作量最高提升 30 倍。
- **08-25** [Leading Publishers Bring Blockbuster PC Games and Technology to NVIDIA RTX Spark](https://blogs.nvidia.com/blog/gamescom-rtx-spark-pc-games-technology/) — Gamescom：大型发行商把 PC 大作和技术带到 RTX Spark。
- **08-26** [NVIDIA NVLink Fusion Expands With NVHBM Custom High-Bandwidth Memory](https://blogs.nvidia.com/blog/nvlink-fusion-nvhbm-custom-high-bandwidth-memory/) — NVLink Fusion 扩展到 NVHBM 定制高带宽内存，亚马逊 Annapurna Labs 首个合作。
- **08-27** [GeForce NOW Gives Gamers More Ways to Play at Gamescom 2026](https://blogs.nvidia.com/blog/geforce-now-thursday-gamescom-2026/) — Gamescom：GeForce NOW 推出 DLSS 4.5 控制选项、扩展设备支持。
- **08-27** [Delivering Vera: NVIDIA’s First CPU Built for Agents Is Shipping Now](https://blogs.nvidia.com/blog/vera-cpu-delivery/) — 首款为 agent 打造的 NVIDIA CPU Vera 开始发货。

## 9 月（30 篇）

- **09-01** [NVIDIA and CrowdStrike Strengthen Agentic Cybersecurity Frontier](https://blogs.nvidia.com/blog/nvidia-crowdstrike-fal-con-2026/) — CrowdStrike 基于 Nemotron 推出 agentic 网络安全系统 SafeMind。
- **09-03** [‘NBA 2K27’ With NVIDIA DLSS 5 Leads 28 New Games Coming to GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-september-2026-games-list/) — 支持 DLSS 5 的《NBA 2K27》领衔，GeForce NOW 9 月新增 28 款游戏。
- **09-03** [Sparks Fly: NVIDIA Accelerates Local AI at IFA 2026](https://blogs.nvidia.com/blog/local-ai-ifa-next-gen-agents-nv-pair-rtx-spark/) — IFA 2026：NVIDIA 加速本地 AI，让 agent 更易配置（NV PAIR、RTX Spark）。
- **09-03** [NVIDIA to Acquire Hugging Face](https://blogs.nvidia.com/blog/nvidia-to-acquire-hugging-face/) — NVIDIA 宣布收购 Hugging Face，将扩展其平台和基础设施。
- **09-09** [NVIDIA Brings Real-Time AI to Broadcast, Sports and Global Streaming at IBC](https://blogs.nvidia.com/blog/ibc-news-2026/) — IBC：NVIDIA AI for Media 大幅扩展，为广播、体育和流媒体带来实时 AI。
- **09-10** [d-Matrix Adopts NVIDIA NVLink Fusion for Rack-Scale XPU Deployment](https://blogs.nvidia.com/blog/d-matrix-nvlink-fusion/) — 推理芯片公司 d-Matrix 采用 NVLink Fusion 做机架级 XPU 部署。
- **09-10** [Boots on the Ground: ‘WARDOGS’ Goes All Out on GeForce NOW at Early-Access Launch](https://blogs.nvidia.com/blog/geforce-now-thursday-wardogs/) — 《WARDOGS》抢先体验首发登陆 GeForce NOW。
- **09-10** [Physical AI Takes the Wheel: How the World’s Robotaxi Leaders Are Building With NVIDIA Technologies](https://blogs.nvidia.com/blog/robotaxi-leaders-full-stack-open-platform/) — 全球 Robotaxi 领军企业如何用 NVIDIA 全栈开放平台构建自动驾驶。
- **09-10** [Skild AI Taps NVIDIA Physical AI to Teach Robots New Tasks From a Single Video](https://blogs.nvidia.com/blog/skild-ai-s1-physical-ai/) — Skild AI 的 S1 机器人基础模型借 NVIDIA 物理 AI 从单个视频学会新任务。
- **09-14** [Perplexity Portable Computer Is Now Available on Windows, Powered by NVIDIA RTX](https://blogs.nvidia.com/blog/local-ai-perplexity-windows-pcs/) — Perplexity Portable Computer 登陆 Windows，借 RTX 本地运行 agent 工作流。
- **09-15** [AI Infra Summit: NVIDIA Vera Rubin and DSX Platform Advancements Showcase Energy Efficiencies of Optimizing Tokens Per Watt for AI Factories](https://blogs.nvidia.com/blog/ai-infra-summit-vera-rubin-dsx-energy-efficiencies-tokens-per-watt-ai-factories/) — AI 基础设施峰会：Vera Rubin 和 DSX 平台优化每瓦 token。
- **09-15** [Heart of the Matter: How a Major Children’s Hospital Uses Open Source NVIDIA AI for Cardiac Care](https://blogs.nvidia.com/blog/childrens-hospital-open-source-ai-cardiac-care/) — 费城儿童医院用开源 NVIDIA AI 几秒内建模儿童心脏。
- **09-15** [From Megawatts to Tokens: How NVIDIA Maximizes AI Factory Production](https://blogs.nvidia.com/blog/from-megawatts-to-tokens-how-nvidia-maximizes-ai-factory-production/) — 从兆瓦到 token：NVIDIA 如何最大化 AI 工厂产出（电网高峰时的功率调度）。
- **09-15** [‘Now We Can Know Everything and Do Anything,’ Jensen Huang Says at Dreamforce](https://blogs.nvidia.com/blog/jensen-huang-dreamforce/) — Dreamforce：Salesforce 与 NVIDIA 发布基于 Nemotron 后训练的 CRM 推理模型 Koa。
- **09-16** [Emerald AI, Google and NVIDIA Launch Alliance to Advance Flexible AI Data Centers](https://blogs.nvidia.com/blog/ai-energy-management-alliance/) — Emerald AI、谷歌和 NVIDIA 成立 AI 能源管理联盟，推进灵活的 AI 数据中心。
- **09-16** [University of Manchester Uses NVIDIA Earth-2 to Forecast Air Pollution Across the UK](https://blogs.nvidia.com/blog/uk-air-pollution-research-earth-2/) — 曼彻斯特大学用 Earth-2 生成模型预测英国空气污染。
- **09-16** [NVIDIA Vera Rubin NVL72 Delivers Leading Performance in MLPerf Inference v6.1 Debut](https://blogs.nvidia.com/blog/vera-rubin-nvl72-mlperf-inference/) — MLPerf Inference v6.1：Vera Rubin NVL72 首次预览提交，吞吐比上一代最高提升 3.7 倍。
- **09-17** [Cute Critters Come to the Cloud: ‘Aniimo’ Launches on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-aniimo/) — 《Aniimo》首发登陆 GeForce NOW。
- **09-21** [AI Security Is an Engineering Problem — How to Solve It at Every Layer of the Agent Stack](https://blogs.nvidia.com/blog/ai-security-agent-stack/) — AI 安全是工程问题：在 agent 技术栈的每一层解决（开放研究、控制和持续测试）。
- **09-21** [5 Companies Using NVIDIA AI for Clean Energy](https://blogs.nvidia.com/blog/clean-energy-nvidia-ai/) — 五家用 NVIDIA AI 推进清洁能源的公司：核聚变、电池再利用等。
- **09-21** [NVIDIA Launches DSX Ready to Qualify Power and Cooling Products for AI Factories](https://blogs.nvidia.com/blog/dsx-ready-ai-factories-power-cooling/) — DSX Ready 认证计划：为 AI 工厂认证合格的供电和冷却产品。
- **09-21** [From Enablement to Execution, Egypt’s AI Ecosystem Reaches Production Scale](https://blogs.nvidia.com/blog/egypt-africa-ai-ecosystem/) — 埃及 AI 生态进入生产规模，南非、摩洛哥、尼日利亚的 AI 工厂陆续上线。
- **09-21** [Why Deploying Physical AI at Scale Demands Safety at Every Layer](https://blogs.nvidia.com/blog/physical-ai-halos-safety/) — 为什么大规模部署物理 AI 需要每一层都安全（Halos）。
- **09-22** [NVIDIA Isaac ROS 5.0 Advances Agentic, Open Source Robotics Development](https://blogs.nvidia.com/blog/isaac-ros-5-0-agentic-open-source-robotics/) — Isaac ROS 5.0：为 ROS 生态带来 AI agent 能力。
- **09-23** [At AI Day Singapore, NVIDIA and Partners Showcase AI Advancements Across Southeast Asia](https://blogs.nvidia.com/blog/ai-day-singapore/) — 新加坡 AI Day：NVIDIA 与伙伴展示东南亚 AI 进展。
- **09-23** [Sakeena Fiza Helps NVIDIA Hardware Succeed at Scale](https://blogs.nvidia.com/blog/nvidia-life-sakeena-fiza/) — 员工故事：验证工程师 Sakeena Fiza。
- **09-24** [Contain the Chaos: ‘CONTROL Resonant’ Launches on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-control-resonant/) — 《CONTROL Resonant》登陆 GeForce NOW，GeForce NOW 登陆 Googlebook。
- **09-24** [How Open Science Can Help Researchers Prepare for the Next Pandemic](https://blogs.nvidia.com/blog/open-protein-dataset/) — NVIDIA 与 Google DeepMind、EMBL 等合作开放蛋白质数据，为下一次大流行做准备。
- **09-30** [NVIDIA Opens Applications for 2027–2028 Graduate Fellowships With Awards Up to $60,000](https://blogs.nvidia.com/blog/applications-open-graduate-fellowship-awards-2026/) — 第 26 届 NVIDIA 研究生奖学金（2027–2028）开放申请。
- **09-30** [From Training to Production, NVIDIA and CoreWeave Close the Loop on Agentic AI](https://blogs.nvidia.com/blog/coreweave-agentic-ai-vera-rubin/) — CoreWeave 上的 Vera Rubin NVL72 和 Vera CPU 为 Cognition 等加速 agentic AI。

## 10 月（46 篇）

- **10-01** [Fall Into 25 New Games on GeForce NOW This October](https://blogs.nvidia.com/blog/geforce-now-thursday-october-2026-games-list/) — GeForce NOW 10 月新增 25 款游戏，含《巫师 3》重制版。
- **10-01** [How NVIDIA GPUs Help Accelerate OpenAI’s GPT-6 Astra Ultrafast](https://blogs.nvidia.com/blog/gpus-openai-gpt-6-astra-ultrafast/) — NVIDIA Blackwell 如何加速 OpenAI 的 GPT-6 Astra Ultrafast。
- **10-01** [Productive, Durable, Fungible: How NVIDIA AI Factories Maximize Return on Investment](https://blogs.nvidia.com/blog/productive-durable-fungible-ai-factories/) — 高产、耐用、可通用：NVIDIA AI 工厂如何最大化投资回报。
- **10-02** [NVIDIA DGX Spark 64GB Gives Developers More Ways to Build and Scale Local AI](https://blogs.nvidia.com/blog/local-ai-dgx-spark-64gb-sync/) — DGX Spark 64GB 版：在设备端运行本地 AI agent，可组成集群。
- **10-05** [From Scan to Treatment Plan, AI Helps Close Breast Cancer’s Deadliest Gaps](https://blogs.nvidia.com/blog/ai-breast-cancer-startups/) — 初创公司把 AI 用于乳腺癌诊疗的各个环节。
- **10-06** [Why Telecom Operators Are Building Their AI Strategy on Open Models](https://blogs.nvidia.com/blog/telecom-operators-open-models/) — 为什么电信运营商把 AI 战略建立在开放模型上。
- **10-07** [NVIDIA, Microsoft Kick Off a New Beginning for Windows PCs With RTX Spark and AI Agents](https://blogs.nvidia.com/blog/local-ai-rtx-spark-microsoft-windows-event/) — NVIDIA 与微软发布 RTX Spark 和 AI agent，开启 Windows PC 新篇章；DGX Station for Windows 带来 GB300。
- **10-08** [Rally Up: ‘Gears of War: E-Day’ Launches on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-gears-of-war-e-day/) — 《战争机器：E-Day》登陆 GeForce NOW。
- **10-12** [OCP Global Summit: Amid Ecosystem Adoption, NVIDIA Opens Vera Rubin Architecture to Help Scale AI Factories Worldwide](https://blogs.nvidia.com/blog/ocp-global-summit-vera-rubin-scale-ai-factories/) — OCP 全球峰会：NVIDIA 开放 Vera Rubin 架构，思科、谷歌、Meta、微软等采用。
- **10-13** [NVIDIA Announces New Investments in France’s Startups](https://blogs.nvidia.com/blog/france-ecosystem-agentic-computing/) — NVIDIA 宣布对法国初创公司的新投资。
- **10-13** [All Systems Go: Global PC App Ecosystem Ready for NVIDIA RTX Spark](https://blogs.nvidia.com/blog/local-ai-rtx-spark-laptops-software-updates/) — 全球 PC 应用生态为 RTX Spark 做好准备（Nemotron 3.5 Bolt、NVIDIA PAIR 等）。
- **10-14** [European Cities Deploy NVIDIA-Powered AI Agents to Run Smarter Urban Operations](https://blogs.nvidia.com/blog/european-cities-agents-urban-operations/) — 欧洲城市部署 NVIDIA 驱动的 AI agent 管理城市运营。
- **10-14** [NVIDIA Announces New Investments in the UK Startup Ecosystem](https://blogs.nvidia.com/blog/uk-ecosystem-deployment/) — NVIDIA 宣布对英国初创生态的新投资。
- **10-15** [NVIDIA Expands Advanced Technology Access for Europe’s Scientific Community Through Open Learning Resources, Collaborations and Compute](https://blogs.nvidia.com/blog/ec-scientific-computing-pledge/) — NVIDIA 参与欧盟委员会“科学 AI 赋能计划”，为欧洲科研界提供学习资源和算力。
- **10-15** [Dial Up the Cloud: NVIDIA DLSS 4.5 Controls Arrive on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-enshrouded-update/) — GeForce NOW 推出 DLSS 4.5 控制选项。
- **10-15** [Be There for the Beginning: Celebrate the Launch of NVIDIA RTX Spark](https://blogs.nvidia.com/blog/local-ai-rtx-spark-launch-event-invite/) — RTX Spark 全球发布庆祝活动。
- **10-15** [Open From Data Center to Desktop: NVIDIA Expands Nemotron Family With Highest Efficiency Super VL and Bolt Models](https://blogs.nvidia.com/blog/nemotron-3-5-super-vl/) — Nemotron 3.5 Super VL（1,200 亿参数开放视觉语言模型）和 Bolt 模型发布。
- **10-15** [The Nordics and NVIDIA Show What’s Possible When a Region Commits to Advanced Computing](https://blogs.nvidia.com/blog/nordics-technology-ecosystem/) — 北欧国家与 NVIDIA：主权基础设施、自动驾驶卡车、量子-GPU 超算。
- **10-17** [RTX Spark Ignites Global Celebration as New Windows PCs Arrive](https://blogs.nvidia.com/blog/local-ai-rtx-spark-windows-laptops-celebration/) — RTX Spark Windows PC 上市，全球零售发布活动。
- **10-19** [Germany Wants to Lead the World in Industrial AI: How NVIDIA Will Help](https://blogs.nvidia.com/blog/germany-wants-to-lead-the-world-in-industrial-ai-how-nvidia-will-help/) — 德国总理默茨与黄仁勋：德国要引领工业 AI，NVIDIA 如何助力。
- **10-19** [NVIDIA Advances Agentic Security for Media, From European Public Service Broadcasting to Global Content Production](https://blogs.nvidia.com/blog/media-agentic-security-european-public-service-broadcasting-global-content-production/) — NVIDIA 与欧洲广播联盟扩展主权标准，推进媒体行业的 agentic 安全。
- **10-20** [European Leaders Turn to NVIDIA Vera CPUs to Build Local Infrastructure](https://blogs.nvidia.com/blog/european-leaders-vera-cpu-infrastructure/) — 欧洲云服务商和服务器厂商用 Vera CPU 建设本地基础设施。
- **10-20** [Spain-Based Startups Advance Regional Innovation With Barcelona Supercomputing Center](https://blogs.nvidia.com/blog/spain-startups-barcelona-supercomputing-center/) — 西班牙初创公司借巴塞罗那超算中心 AI 工厂加速计划推进创新。
- **10-21** [NVIDIA Cloud Partners Scale Across Europe — Sovereign, Open and Built for Safe AI Agents](https://blogs.nvidia.com/blog/cloud-partners-europe-sovereign-safety-open-agents/) — NVIDIA 云合作伙伴在欧洲、北欧、非洲和中亚扩展，建设基于 DSX 和 Vera Rubin 的主权 AI 云。
- **10-21** [NVIDIA Confidential Computing Expands, Enabling Frontier Model Builders to Securely Scale Across Global Infrastructure](https://blogs.nvidia.com/blog/confidential-computing-model-builders-infrastructure/) — NVIDIA 机密计算扩展：新的机密裸金属服务，保护前沿模型开发者的模型和数据。
- **10-21** [NVIDIA cuDSS Now Generally Available to Accelerate Engineering and Scientific Simulations](https://blogs.nvidia.com/blog/cudss-generally-available-engineering-scientific-simulation/) — cuDSS 正式发布，加速工程和科学仿真。
- **10-21** [NVIDIA Agent Toolkit Expands, Grounding Enterprise Agents in Company Data](https://blogs.nvidia.com/blog/enterprise-platforms-agent-toolkit/) — NVIDIA Agent Toolkit 扩展，让企业 agent 基于公司数据工作。
- **10-21** [Europe’s Industrial Leaders Reinvent Engineering and Manufacturing With NVIDIA](https://blogs.nvidia.com/blog/europe-industrial-leaders-engineering-manufacturing/) — 欧洲工业领军企业借 NVIDIA 重塑工程和制造。
- **10-21** [Google Cloud and NVIDIA Announce General Availability of NVIDIA Vera Rubin Infrastructure](https://blogs.nvidia.com/blog/google-cloud-vera-rubin-infrastructure/) — Google Cloud 的 Vera Rubin A5X 实例全面上市。
- **10-21** [GTC Berlin 2026: Live Updates From NVIDIA CEO Jensen Huang’s Keynote](https://blogs.nvidia.com/blog/gtc-berlin-2026-keynote/) — GTC 柏林 2026：黄仁勋主题演讲实时更新。
- **10-21** [Bringing the Spark to Europe: Local Intelligence Powers Next Wave of Agents](https://blogs.nvidia.com/blog/local-ai-gtc-rtx-dgx-spark-station-sync/) — GTC 柏林：RTX Spark、DGX Spark 和 DGX Station 上的本地安全 agent。
- **10-21** [NVIDIA Open Models Advance Europe’s Sovereign Intelligence Across Industries](https://blogs.nvidia.com/blog/open-models-europe-industry/) — NVIDIA 新开放模型家族（视觉语言、检索、表格、生物、机器人、量子）推进欧洲主权智能。
- **10-22** [NVIDIA Cosmos Opens New Tools to Train, Evaluate and Deploy World Models](https://blogs.nvidia.com/blog/cosmos-open-train-evaluate-deploy-world-models/) — Cosmos 新增训练、评估和部署世界模型的工具。
- **10-22** [How Companies Are Using NVIDIA DSX to Break the Power Bottleneck](https://blogs.nvidia.com/blog/dsx-power/) — 企业如何用 DSX 平台突破电力瓶颈。
- **10-22** [Pioneers Across Europe Deploy NVIDIA Earth-2 Open Models to Power Real-World Weather and Climate Prediction](https://blogs.nvidia.com/blog/europe-earth-2-open-models-weather-climate-prediction/) — 欧洲机构部署 Earth-2 开放模型做天气和气候预测。
- **10-22** [Leading European Financial Services Organizations Embrace Open Models to Build Proprietary Intelligence](https://blogs.nvidia.com/blog/european-financial-services-organizations-open-models-proprietary-intelligence/) — 欧洲金融机构用开放模型构建自有智能（交易基础模型、主权云）。
- **10-22** [NVIDIA Open Models Power a New Wave of European Public Sector Projects](https://blogs.nvidia.com/blog/european-public-sector-open-models/) — 开放模型推动欧洲公共部门新项目，敏感数据留在本地。
- **10-22** [NVIDIA Transforms European Retail, From Digital Discovery to Physical Operations](https://blogs.nvidia.com/blog/european-retail-open-models-robotics/) — NVIDIA 用开放模型和物理智能改造欧洲零售。
- **10-22** [Cloud Deployment Incoming: ‘Call of Duty: Modern Warfare 4’ Arrives on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-call-of-duty-modern-warfare-4/) — 《使命召唤：现代战争 4》登陆 GeForce NOW。
- **10-22** [NVIDIA Unveils Minerva to Bring End-to-End Observability for AI Factories](https://blogs.nvidia.com/blog/minerva-platform-infrastructure/) — NVIDIA Minerva：AI 工厂的端到端可观测性 AIOps 平台。
- **10-23** [Kazakhstan Expands Compute for Its AI Future](https://blogs.nvidia.com/blog/kazakhstan-ai-compute-ecosystem/) — 哈萨克斯坦计划部署 Vera Rubin 基础设施，扩大 AI 算力。
- **10-27** [How AI Is Changing the Pace of Discovery for Millions Living With Dementia](https://blogs.nvidia.com/blog/open-source-ai-tools-cbrain-dementia/) — 神经退行性疾病 AI 研究联盟借 NVIDIA 开源工具加快痴呆症研究。
- **10-28** [Thin, Light and Built for Everything: NVIDIA RTX Spark Windows Laptops Gain New Models, Agent Tools and Games](https://blogs.nvidia.com/blog/local-ai-rtx-spark-laptops-updates-models-agents-games/) — RTX Spark 轻薄笔记本新增模型、agent 工具和游戏。
- **10-29** [Building Trusted AI Infrastructure for Safe and Secure AI](https://blogs.nvidia.com/blog/eclypsium-trusted-safe-secure-ai-infrastructure/) — NVIDIA 与 Eclypsium 合作构建可信安全的 AI 基础设施。
- **10-29** [Slice Into GFN Thursday: ‘Phantom Blade Zero’ Launches on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-phantom-blade-zero/) — 《影之刃零》首发登陆 GeForce NOW。
- **10-30** [Things That Go Beep in the Night: Agentic AI Joins the Search for Extraterrestrial Signals](https://blogs.nvidia.com/blog/ai-joins-the-search-for-extraterrestrial-signals/) — 艾伦望远镜阵列集成 Holoscan，用 agentic AI 搜寻地外信号。

## 11 月（34 篇）

- **11-03** [AI Is Changing How Semiconductor Fabs Work — and Engineers Are Moving Faster Because of It](https://blogs.nvidia.com/blog/ai-semiconductor-fabs/) — AI 如何改变晶圆厂：加速仿真、学习型物理模型和 AI agent。
- **11-03** [Cities Worldwide Build and Scale AI Services With NVIDIA Physical and Agentic AI](https://blogs.nvidia.com/blog/cities-physical-agentic-ai-applications/) — 全球城市用 NVIDIA 物理和 agentic AI 构建公共服务。
- **11-05** [‘Hogwarts Legacy’ Gets a Magical NVIDIA DLSS 5 Upgrade on GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-hogwarts-legacy-dlss-5/) — 《霍格沃茨之遗》在 GeForce NOW 上获 DLSS 5 升级。
- **11-05** [More Performance From Every Byte: How Full-Stack Codesign Solves AI’s Memory Challenge](https://blogs.nvidia.com/blog/memory-full-stack-codesign/) — 全栈协同设计如何从每个字节中榨取更多性能，解决 AI 的内存难题。
- **11-05** [The Wizard of Open Weights: Chris Alexiuk Makes AI Easy With Open Models](https://blogs.nvidia.com/blog/nvidia-life-chris-alexiuk/) — 员工故事：“开放权重巫师”Chris Alexiuk。
- **11-05** [Vera Delivers the Best of Both Worlds: Highest Throughput and Fastest Agents](https://blogs.nvidia.com/blog/vera-cpu-highest-throughput-fastest-agents/) — Vera 兼顾最高吞吐和最快 agent 执行。
- **11-06** [How NVIDIA Open Source Tools Are Helping Researchers Build Next-Generation 6G Networks](https://blogs.nvidia.com/blog/telco-open-source-tools-research-6g-networks/) — NVIDIA 开源 5G/6G 工具下载超过百万次，助力下一代网络研究。
- **11-09** [Korea Advances Physical AI Across Industries With NVIDIA](https://blogs.nvidia.com/blog/korea-physical-ai-ecosystem/) — 韩国借 NVIDIA 在各行业推进物理 AI。
- **11-09** [Korea’s AI Ecosystem Advances and Secures Agentic AI With NVIDIA](https://blogs.nvidia.com/blog/korea-secure-agentic-ai/) — 现代汽车集团等探索用 NemoClaw 和 OpenShell 构建安全企业 agent。
- **11-09** [From Chips to Skills, NVIDIA and Korea Expand Sovereign AI Collaboration](https://blogs.nvidia.com/blog/korea-sovereign-ai-collaboration/) — NVIDIA 与韩国科学技术信息通信部扩大主权 AI 合作。
- **11-09** [NVIDIA Announces New Planned Investments in Korean Startups at the MSIT-NVIDIA AI Startup Partnership Forum](https://blogs.nvidia.com/blog/korean-startup-investments-msit/) — NVIDIA 宣布对韩国初创公司的新投资计划。
- **11-09** [NVIDIA Dynamo Recipes Bring Korea’s Leading Open Models to Production](https://blogs.nvidia.com/blog/nvidia-dynamo-korea-open-models/) — NVIDIA 发布韩国主流开放模型的 Dynamo 部署配方。
- **11-09** [Practice Makes Precise: At CoRL, NVIDIA and Partners Reveal How Robots Rehearse Delicate Work in Simulation](https://blogs.nvidia.com/blog/robotics-simulation-advancements-corl/) — CoRL：NVIDIA 发布 GR00T 2、Isaac Lab 3.0 和新的开放基准。
- **11-10** [NVIDIA Expands Open Source Commitment With OpenShell Contribution and New AI Infrastructure](https://blogs.nvidia.com/blog/open-source-openshell-infrastructure/) — KubeCon：NVIDIA 贡献 OpenShell，扩大开源承诺。
- **11-11** [AI Helps Recyclers Turn Mixed Waste Into Reusable Material](https://blogs.nvidia.com/blog/ai-recycling-startups/) — AI 帮回收企业把混合垃圾变成可再利用材料。
- **11-12** [A New Dawn in the Cloud: ‘Warhammer 40,000: Dawn of War IV’ Is Coming to GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-warhammer-dawn-of-war-iv-coming/) — 《战锤 40K：战争黎明 IV》即将登陆 GeForce NOW。
- **11-13** [AI Is Helping Care Teams Get Patients the Right Care, Sooner](https://blogs.nvidia.com/blog/how-ai-is-helping-care-teams/) — AI 帮助医疗团队更早为患者提供正确的治疗。
- **11-16** [CUDA at 20: How the Platform Transformed Scientific Computing](https://blogs.nvidia.com/blog/20-years-cuda/) — CUDA 二十年：这个平台如何把 GPU 变成现代科学的引擎，助力诺奖级研究。
- **11-16** [AI Day Seoul Brings Together Korea’s Industry Leaders, Startups and Developer Communities](https://blogs.nvidia.com/blog/ai-day-seoul-wrapup/) — 首尔 AI Day 回顾：2,000 多人参加。
- **11-16** [How the World’s Most Advanced AI Infrastructure Supply Chain Invents the Future](https://blogs.nvidia.com/blog/ai-infrastructure-supply-chain/) — NVIDIA 运营负责人谈全球最先进的 AI 基础设施供应链。
- **11-16** [NVIDIA CUDA-X Libraries Give Agents the Tools to Accelerate Scientific Discovery](https://blogs.nvidia.com/blog/cuda-x-libraries-agents-accelerate-scientific-discovery/) — CUDA-X 新库（cuPhoton、cuPotential、cuSpa 等）为 agent 加速科学发现提供工具。
- **11-16** [NVIDIA DGX Spark Developer Kit Turns a Desk Into a Supercomputing Lab](https://blogs.nvidia.com/blog/dgx-spark-hpc-developer-kit-sc26/) — SC26：DGX Spark 开发套件，四台互联系统把桌面变成超算实验室。
- **11-16** [Lambda Boosts AI Factory Resiliency and Efficiency With NVIDIA Photonics](https://blogs.nvidia.com/blog/lambda-photonics/) — Lambda 用 NVIDIA 共封装光学交换机提升 AI 工厂韧性和效率。
- **11-16** [NVIDIA Sweeps MLPerf Training and Endpoints as Vera Rubin Debuts With Leading Performance](https://blogs.nvidia.com/blog/mlperf-training-endpoints-vera-rubin/) — MLPerf Training 和 Endpoints：Vera Rubin 首次参测即领先，NVIDIA 包揽。
- **11-16** [NVIDIA Announces Rubin HPC — A New GPU to Accelerate Agents for Science, Engineering and Analytics](https://blogs.nvidia.com/blog/rubin-hpc/) — NVIDIA 发布 Rubin HPC：面向科学、工程和分析 agent 的新 GPU，CUDA 核心数创纪录。
- **11-16** [NVIDIA Expands Slurm to Bring Quantum Computing Into Supercomputing](https://blogs.nvidia.com/blog/slurm-quantum-computing-supercomputing/) — NVIDIA 扩展 Slurm，把量子计算接入超算。
- **11-17** [Ian Buck Kicks Off NVIDIA’s Week at SC26 as Science Enters the Age of Agents](https://blogs.nvidia.com/blog/ian-buck-sc26/) — SC26：Ian Buck 称科学进入 agent 时代。
- **11-18** [NVIDIA Earns 15 HPCwire Readers’ and Editors’ Choice Awards at SC26](https://blogs.nvidia.com/blog/nvidia-earns-15-hpcwire-readers-and-editors-choice-awards-at-sc26/) — NVIDIA 在 SC26 获 15 项 HPCwire 读者和编辑选择奖。
- **11-18** [NVIDIA RTX Spark Compact Desktops Out Now](https://blogs.nvidia.com/blog/rtx-spark-desktop-local-ai-available-now/) — RTX Spark 紧凑型台式机上市（华硕、戴尔、微星等）。
- **11-19** [Into the Omniverse: How Developers Turn Ideas Into Simulations With Frontier AI Agents](https://blogs.nvidia.com/blog/developers-simulation-frontier-ai-agents/) — Into the Omniverse：开发者如何用前沿 AI agent 把想法变成仿真应用。
- **11-19** [Season’s Streamings and Savings: Black Friday Deals Come to GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-black-friday-2026/) — GeForce NOW 黑五优惠。
- **11-19** [NVIDIA and Microsoft Expand Accelerated Computing From Azure to Windows PCs](https://blogs.nvidia.com/blog/microsoft-ignite-accelerated-computing-azure-windows-pcs/) — Microsoft Ignite：NVIDIA 与微软把加速计算从 Azure 扩展到 Windows PC。
- **11-23** [Merry Making: Play, Build and Create With NVIDIA Technologies This Holiday Season](https://blogs.nvidia.com/blog/nvidia-technologies-holidays-2026/) — 节日季：用 NVIDIA 平台玩游戏、创作和做机器人。
- **11-26** [Come for the Games, Stay for the Community With GeForce NOW](https://blogs.nvidia.com/blog/geforce-now-thursday-community-war-thunder-reward/) — GeForce NOW 社区与《战争雷霆》奖励。

## 12 月（21 篇）

- **12-01** [America’s Industrial Expansion Accelerates With NVIDIA and Partners, Supporting Chip Production, Jobs and Local Suppliers](https://blogs.nvidia.com/blog/america-industrial-expansion-chip-production-jobs-local-suppliers/) — NVIDIA 与伙伴在美国扩大制造产能，带动芯片生产、就业和本地供应商。
- **12-01** [From Factory Floors to Farm Fields, Robots Take On the Heavy Lifting With NVIDIA Technologies](https://blogs.nvidia.com/blog/america-safer-robots-grow-build-produce/) — 从工厂到农田，机器人借 NVIDIA 技术承担繁重工作。
- **12-01** [NVIDIA and AWS Bring Vera Rubin to General Availability on Amazon EC2, Advancing Agentic and Physical AI](https://blogs.nvidia.com/blog/aws-vera-rubin-general-availability-amazon-ec2-agentic-physical-ai/) — AWS 上基于 Vera Rubin 的 EC2 P7 UltraServer 全面上市。
- **12-01** [NVIDIA Expands Its Genesis Mission Work With New Fusion Technology to Advance Discovery of New Energy Sources](https://blogs.nvidia.com/blog/genesis-mission-fusion-research/) — NVIDIA 扩展创世纪计划工作：新的聚变技术库 cuPlasma 等。
- **12-01** [NVIDIA GeoNeMo Helps Developers Build Agents to Speed Geospatial Intelligence from Earth to Orbit](https://blogs.nvidia.com/blog/geonemo-open-toolkit/) — GeoNeMo 开放工具包：构建可在卫星上运行的地理空间 agent。
- **12-01** [NVIDIA’s Justin Boitano: Building the Technology Foundation for Safe, Secure Agents](https://blogs.nvidia.com/blog/gtc-washington-dc-justin-boitano-agents-security/) — GTC 华盛顿：NVIDIA 的 Justin Boitano 谈安全可信 agent 的技术基础。
- **12-01** [NVIDIA’s Kari Briski: Open Models Are Driving a ‘Fundamental Shift in Developing and Building Software’](https://blogs.nvidia.com/blog/gtc-washington-dc-kari-briski-open-models/) — GTC 华盛顿：Kari Briski 称开放模型正带来软件开发的“根本性转变”。
- **12-01** [Patients Move Closer to Better Treatments as NVIDIA and Healthcare Leaders Speed Research](https://blogs.nvidia.com/blog/healthcare-leaders-patients-better-treatments-speed-research/) — NVIDIA 与医疗领军企业加快研究：实验 agent、医疗机器人等。
- **12-01** [NVIDIA’s Ian Buck: America’s SI Infrastructure Is Being Built at Home, and Headed to Orbit](https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/) — GTC 华盛顿：Ian Buck 称 NVIDIA 明年将把 Vera Rubin 超算送入轨道。
- **12-01** [NVIDIA Local AI Systems Give America Private, Secure Access to Open Source Models, Agents and Operating Systems Running on Device](https://blogs.nvidia.com/blog/local-ai-openshell-rtx-spark-gtc-dc/) — GTC 华盛顿：OpenShell 支持 Perplexity，新的端侧 agent 开放模型。
- **12-01** [NVIDIA Announces Model Risk Bench to Help Identify and Mitigate Safety Risks](https://blogs.nvidia.com/blog/open-model-risk-management-framework/) — NVIDIA 发布 Model Risk Bench，帮助识别和缓解模型安全风险。
- **12-01** [NVIDIA Strengthens US Quantum Leadership With Groq 3 LPX Breakthrough in Quantum Error Correction](https://blogs.nvidia.com/blog/us-quantum-groq-3-lpx-error-correction/) — Groq 3 LPX 在量子纠错解码上取得突破，更快更准，有望减少所需物理比特。
- **12-01** [NVIDIA Advances Wireless Networks as Platforms for Physical AI](https://blogs.nvidia.com/blog/wireless-networks-physical-ai/) — Aerial Sense 开源组合：把无线网络变成物理 AI 的平台（无线感知）。
- **12-02** ['What Matters Is Doing It': US Department of Energy’s Darío Gil and NVIDIA’s Ian Buck on Genesis Mission’s First Year](https://blogs.nvidia.com/blog/doe-genesis-mission-gtc-dc-26/) — 美国能源部的 Darío Gil 与 Ian Buck 回顾创世纪计划第一年。
- **12-02** [NVIDIA’s Rev Lebaredian: America’s Factory Comeback Pairs Humans With Machines](https://blogs.nvidia.com/blog/gtc-washington-dc-rev-lebaredian/) — GTC 华盛顿：Rev Lebaredian 谈美国制造业回归与人机协作。
- **12-02** [Jensen Huang Joins Agent Safety Panel at GTC Washington, D.C.](https://blogs.nvidia.com/blog/jensen-huang-agent-safety-panel-gtc-dc/) — GTC 华盛顿：黄仁勋参加 agent 安全座谈，称安全与能力并非取舍。
- **12-03** [Every Watt Counts: NVIDIA Advances Energy Efficiency and Reduces Emissions Intensity](https://blogs.nvidia.com/blog/energy-efficiency-reduce-emissions-intensity/) — NVIDIA 提前达成两项科学减排目标（原定 FY2030）。
- **12-03** [Light Switch to Dimmer: NVIDIA’s Vladimir Troy and Warren Barkley on Data Centers That Work With the Grid](https://blogs.nvidia.com/blog/grid-data-centers/) — 从“开关”到“调光器”：NVIDIA 谈与电网协同的数据中心。
- **12-03** [NVIDIA’s Rory Kelleher: In Healthcare, AI Agents Head to the Bedside and the Bench](https://blogs.nvidia.com/blog/gtc-washington-dc-2026-rory-kelleher-healthcare/) — GTC 华盛顿：Rory Kelleher 谈医疗 AI agent 走向病床和实验台。
- **12-03** [NVIDIA’s Sam Stanwyck: Super Intelligence, Simulation and Error-Correction Breakthroughs Accelerate the Quantum Timeline](https://blogs.nvidia.com/blog/gtc-washington-dc-2026-sam-stanwyck-quantum/) — GTC 华盛顿：Sam Stanwyck 谈超级智能、仿真和纠错突破加速量子时间表。
- **12-03** [NVIDIA’s Gilad Shainer: The Network Connects Racks of Servers Into ‘One Computer’](https://blogs.nvidia.com/blog/gtc-washington-dc-gilad-shainer/) — GTC 华盛顿：Gilad Shainer 谈网络如何把整机架服务器连成“一台计算机”。
