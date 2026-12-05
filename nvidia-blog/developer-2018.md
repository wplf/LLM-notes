# NVIDIA 开发者技术博客 · 2018

> 来源：developer.nvidia.com/blog。本文件 346 篇，按发布日期排列。
>
> 每篇一条：日期、原文标题（链接）、一句中文摘要。摘要依据官方摘要和开头段落，不是全文精读或翻译；数字和结论以原文为准。
>
> 返回 [总览](index.md)

## 这一年的主线

- **Turing 与实时光线追踪**：3 月介绍 RTX 和 DirectX 光线追踪（DXR），9 月 Turing 架构深入解析，DLSS 首次出现，Nsight Graphics 几乎每月一个版本。
- **AI 软件平台化**：TensorRT 4/5、TensorRT 推理服务器（今 Triton）、DALI、Apex 混合精度、Kubernetes on GPU、NGC 容器。
- **新平台**：Isaac 机器人平台（6 月）、Clara 医疗平台（9 月）、RAPIDS 数据科学（10 月）、Jetson Xavier、DRIVE 开发者工具。
- 12 月 BERT 训练提速，NLP 时代的序幕。

## 1 月（12 篇）

- **01-03** [Calibrating Stitched Videos with VRWorks 360 Video SDK](https://developer.nvidia.com/blog/calibrating-videos-vrworks-360-video/) — （旧文说明）VRWorks 360 Video SDK 已停止支持；原文讲拼接视频的标定。
- **01-03** [Nsight Visual Studio Edition 5.5 Introduces Graphics Pixel History, Next-Gen CUDA GPU+CPU debugging, Next-Gen CUDA Profiling, and now supports Volta GPUs, Win10 RS3, and CUDA 9.1](https://developer.nvidia.com/blog/nsight-visual-studio-edition-5-5-introduces-graphics-pixel-history-next-gen-cuda-gpucpu-debugging-next-gen-cuda-profiling-and-now-supports-volta-gpus-win10-rs3-and-cuda-9-1/) — Nsight Visual Studio Edition 5.5 发布：像素历史、新一代 CUDA 调试与分析、支持 Volta。
- **01-08** [Calibrating Stitched Videos with NVIDIA VRWorks 360 Video SDK](https://developer.nvidia.com/blog/calibrating-stitched-videos-with-nvidia-vrworks-360-video-sdk/) — 用 VRWorks 360 Video SDK 标定多相机拼接的 360 度视频。
- **01-10** [Protect Your Trademark with Artificial Intelligence](https://developer.nvidia.com/blog/protect-your-trademark-with-artificial-intelligence/) — TrademarkVision 用深度学习做商标图像反向检索。
- **01-11** [NVIDIA Driver Symbol Server Now Available](https://developer.nvidia.com/blog/nvidia-driver-symbol-server-now-available/) — NVIDIA 开放驱动符号服务器，方便调试应用崩溃。
- **01-15** [AI Algorithm Can Read Your Mind](https://developer.nvidia.com/blog/ai-algorithm-can-read-your-mind/) — 京都大学等用深度学习从脑活动重建所见图像。
- **01-15** [Using CUDA Warp-Level Primitives](https://developer.nvidia.com/blog/using-cuda-warp-level-primitives/) — CUDA warp 级原语（shuffle、vote 等 \*_sync 版本）的用法与 Volta 独立线程调度下的注意点。
- **01-16** [Supercomputer Helps Provide Insight Into Mysterious Black Hole Relativistic Jets](https://developer.nvidia.com/blog/supercomputer-provides-insight-into-mysterious-black-hole-relativistic-jets/) — 阿姆斯特丹大学等用 Blue Waters 超算模拟黑洞相对论喷流。
- **01-22** [NVIDIA Looking For World’s Best AI Startup](https://developer.nvidia.com/blog/nvidia-looking-for-worlds-best-ai-startup/) — GTC 2018 Inception 初创大赛征集参赛者。
- **01-24** [Oil Giant Launches Supercomputer to Analyze Subsoil Data](https://developer.nvidia.com/blog/oil-giant-launches-supercomputer-to-analyze-subsoil-data/) — 意大利能源巨头埃尼部署 18.6 PFLOPS GPU 超算分析地下数据。
- **01-25** [Detecting Gravitational Waves in Real-Time with Deep Learning](https://developer.nvidia.com/blog/detecting-gravitational-waves-in-real-time-with-deep-learning/) — NCSA 用深度学习实时探测引力波信号。
- **01-26** [Autonomous Robot Helps Keep Construction Projects on Track](https://developer.nvidia.com/blog/autonomous-robot-helps-keep-construction-projects-on-track/) — 初创公司 Doxel 用自主机器人扫描工地，追踪施工进度。

## 2 月（7 篇）

- **02-08** [Apple Watch Detects Signs of Diabetes](https://developer.nvidia.com/blog/apple-watch-detects-signs-of-diabetes/) — Cardiogram 与 UCSF 用 Apple Watch 心率数据检测糖尿病迹象。
- **02-16** [White Paper: NVIDIA DGX-1 with Tesla V100](https://developer.nvidia.com/blog/white-paper-nvidia-dgx-1-with-tesla-v100/) — 白皮书：DGX-1（V100 版）的硬件与软件技术详解。
- **02-17** [Webinar: GPU-Accelerated Analysis of DNA Sequencing Data](https://developer.nvidia.com/blog/webinar-gpu-accelerated-analysis-of-dna-sequencing-data/) — 网络研讨会：GPU 加速 DNA 测序数据分析。
- **02-20** [Solving SpaceNet Road Detection Challenge With Deep Learning](https://developer.nvidia.com/blog/solving-spacenet-road-detection-challenge-deep-learning/) — 用深度学习解决 SpaceNet 卫星图道路提取挑战。
- **02-20** [Using Deep Learning to Help Solve the SpaceNet Road Detection Challenge](https://developer.nvidia.com/blog/using-deep-learning-to-help-solve-the-spacenet-road-detection-challenge/) — 同上文的另一版本：SpaceNet 道路检测。
- **02-21** [AI Predicts Future Lane Changes of Other Drivers](https://developer.nvidia.com/blog/ai-predicts-future-lane-changes-of-other-drivers/) — 密歇根大学（丰田资助）用深度学习预测其他车辆变道。
- **02-23** [Interpreting Privacy Policies with Artificial Intelligence](https://developer.nvidia.com/blog/interpreting-privacy-policies-with-artificial-intelligence/) — EPFL 等推出 Polisis，用 AI 解读网站隐私政策。

## 3 月（31 篇）

- **03-01** [NVIDIA’s 2017 Open-Source Deep Learning Frameworks Contributions](https://developer.nvidia.com/blog/nvidias-2017-open-source-deep-learning-frameworks-contributions/) — NVIDIA 2017 年对开源深度学习框架的贡献盘点。
- **03-02** [AI Identifies Legal Risks in NDAs](https://developer.nvidia.com/blog/ai-identifies-legal-risks-in-ndas/) — LawGeex 研究：AI 审查保密协议的准确率超过律师。
- **03-06** [On Demand Webinar: Deep Learning Demystified](https://developer.nvidia.com/blog/on-demand-webinar-deep-learning-demystified/) — 点播网络研讨会：深度学习入门讲解。
- **03-07** [Swinburne Launches New GPU-Accelerated Supercomputer](https://developer.nvidia.com/blog/swinburne-launches-new-gpu-accelerated-supercomputer/) — 斯威本科技大学正式启用新 GPU 超算。
- **03-09** [NVIDIA JetPack 3.2 Production Release Now Available](https://developer.nvidia.com/blog/nvidia-jetpack-3-2-production-release-now-available/) — JetPack 3.2 生产版发布（L4T R28.2），支持 TX2/TX2i/TX1。
- **03-13** [Say Cheese! Make Your Day “Flamin’ Hot” By Turning Your Photos into Cheetos With Artificial Intelligence](https://developer.nvidia.com/blog/say-cheese-make-your-day-flamin-hot-by-turning-your-photos-into-cheetos-with-artificial-intelligence/) — 奇多推出 AI 应用，把照片变成“奇多风格”。
- **03-14** [AI Achieves Better Results In Finding Moon Craters Than Humans](https://developer.nvidia.com/blog/ai-achieves-better-results-in-finding-moon-craters-than-humans/) — 研究者用深度学习在月球图像中找陨石坑，效果优于人工。
- **03-14** [Startup Builds AI System To Transcribe Meetings](https://developer.nvidia.com/blog/startup-builds-ai-system-to-transcribe-meetings/) — 初创公司 Voicea 融资 2000 万美元，用 GPU 深度学习转写会议。
- **03-16** [AI Improves the Frequency and Quality of Mobile App Notifications](https://developer.nvidia.com/blog/ai-improves-the-frequency-and-quality-of-mobile-app-notifications/) — 台湾 Leopard Mobile 用深度学习推荐系统改善手机 App 推送的频率与质量。
- **03-19** [AI Ups Accuracy of Brain Cancer Prognosis](https://developer.nvidia.com/blog/ai-ups-accuracy-of-brain-cancer-prognosis/) — 西北大学与埃默里大学用深度学习结合基因组数据提升脑癌预后预测精度。
- **03-19** [Call for Papers: Real-Time Ray Tracing](https://developer.nvidia.com/blog/call-for-papers-real-time-ray-tracing/) — 实时光线追踪专题征稿（Ray Tracing Gems 一书）。
- **03-19** [Introduction to NVIDIA RTX and DirectX Ray Tracing](https://developer.nvidia.com/blog/introduction-nvidia-rtx-directx-ray-tracing/) — NVIDIA RTX 与 DirectX Raytracing（DXR）入门：加速结构、光线生成着色器等基本概念。
- **03-19** [NVIDIA Highlights Unity Tutorial](https://developer.nvidia.com/blog/nvidia-highlights-unity-tutorial/) — NVIDIA Highlights 的 Unity 接入教程：按游戏事件自动录制精彩片段。
- **03-19** [NVIDIA Introduces Nsight Graphics 1.0](https://developer.nvidia.com/blog/nvidia-introduces-nsight-graphics-1-0/) — Nsight Graphics 1.0 发布，面向图形开发者的调试与分析工具。
- **03-20** [AI Helps Researchers Unlock Mysteries of Vatican Archives](https://developer.nvidia.com/blog/ai-helps-researchers-unlock-mysteries-of-vatican-archives/) — 意大利 Codice Ratio 项目用 AI 转录梵蒂冈档案中的中世纪手稿。
- **03-20** [AI Helps Seismologists Identify Earthquakes](https://developer.nvidia.com/blog/ai-helps-seismologists-identify-earthquakes/) — MIT 与哈佛用深度学习帮地震学家从噪声中识别小地震。
- **03-21** [AI Assists Doctors in Analyzing Heart Scans](https://developer.nvidia.com/blog/ai-assists-doctors-in-analyzing-heart-scans/) — UCSF 用深度学习对超声心动图切面自动分类。
- **03-21** [Implementing NVIDIA Highlights Plugin for Unreal Engine 4](https://developer.nvidia.com/blog/implementing-nvidia-highlights-plugin-unreal-engine-4/) — 在虚幻引擎 4 中实现 NVIDIA Highlights 插件。
- **03-21** [Storage Performance Basics for Deep Learning](https://developer.nvidia.com/blog/storage-performance-basics-for-deep-learning/) — 深度学习存储性能基础：如何判断训练是否受 I/O 限制及测试方法。
- **03-22** [AI Can Now Create Websites From Drawings](https://developer.nvidia.com/blog/ai-can-now-create-websites-from-drawings/) — 新模型可把手绘线框图直接转换为可运行的 HTML 网页。
- **03-26** [Microsoft Uses AI for Chinese to English Translation](https://developer.nvidia.com/blog/microsoft-uses-ai-for-chinese-to-english-translation/) — 微软中译英新闻翻译系统首次达到人类译者水平。
- **03-27** [AI Displays Your Mood In Emojis](https://developer.nvidia.com/blog/ai-displays-your-mood-in-emojis/) — GTC 演示：AI 识别面部表情并用表情符号显示情绪。
- **03-27** [Announcing Major Updates to DesignWorks and VRWorks Developer Tools](https://developer.nvidia.com/blog/announcing-major-updates-to-designworks-and-vrworks-developer-tools/) — GTC 2018 发布 DesignWorks 与 VRWorks 开发工具重大更新。
- **03-27** [NVIDIA Announces New Software and Updates to CUDA, Deep Learning SDK and More](https://developer.nvidia.com/blog/nvidia-announces-new-software-and-updates-to-cuda-deep-learning-sdk-and-more/) — GTC 2018 软件更新汇总：CUDA、深度学习 SDK、TensorRT 4 等。
- **03-27** [NVSwitch: Leveraging NVLink to Maximum Effect](https://developer.nvidia.com/blog/nvswitch-leveraging-nvlink-to-maximum-effect/) — NVSwitch 详解：用 NVLink 交换芯片让 16 块 GPU 全互联（DGX-2）。
- **03-27** [Teaching Cameras to Read Body Language with AI](https://developer.nvidia.com/blog/teaching-cameras-to-read-body-language-with-ai/) — GTC 演示：用 AI 让摄像头读懂人体姿态和肢体语言。
- **03-27** [TensorRT Integration Speeds Up TensorFlow Inference](https://developer.nvidia.com/blog/tensorrt-integration-speeds-tensorflow-inference/) — TensorFlow 集成 TensorRT（TF-TRT），在框架内直接加速推理。
- **03-28** [Accelerating Medical Imaging with Deep Learning](https://developer.nvidia.com/blog/accelerating-medical-imaging-with-deep-learning/) — GTC 上初创公司演示便携式 AI 超声设备。
- **03-28** [Adobe Uses AI To Auto Remove Background in Photos](https://developer.nvidia.com/blog/adobe-uses-ai-to-auto-remove-background-in-photos/) — Adobe 与 NVIDIA 演示用 AI 自动抠图去除照片背景。
- **03-29** [Startup Uses AI to Generate Sports Highlights](https://developer.nvidia.com/blog/startup-uses-ai-to-generate-sports-highlights/) — 初创公司 REELY 在 GTC 演示 AI 自动生成体育集锦。
- **03-30** [AI Ups the Resolution of Images](https://developer.nvidia.com/blog/ai-ups-the-resolution-of-images/) — 初创公司 Entropix 用深度学习重建视频和图像，提升分辨率。

## 4 月（37 篇）

- **04-02** [AI Helps Farmers Predict Crop Production](https://developer.nvidia.com/blog/ai-helps-farmers-predict-crop-production/) — 初创公司 EOS 用卫星图像与深度学习预测农作物产量。
- **04-02** [AI Reinvents the Filmmaking Process](https://developer.nvidia.com/blog/ai-reinvents-the-filmmaking-process/) — 深度学习初创公司自动生成影视数字特效，重塑制片流程。
- **04-02** [NVIDIA OptiX Ray Tracing Powered by RTX](https://developer.nvidia.com/blog/nvidia-optix-ray-tracing-powered-rtx/) — OptiX 基于 RTX 的光线追踪：光追与光栅化的对比及 OptiX 的作用。
- **04-03** [AI Detects Seizures with Superb Accuracy](https://developer.nvidia.com/blog/ai-detects-seizures-with-superb-accuracy/) — UBC 与微软用深度学习自动检测癫痫发作。
- **04-03** [NIH Uses AI to Detect Multiple Sclerosis with Human Level Accuracy](https://developer.nvidia.com/blog/nih-uses-ai-to-detect-multiple-sclerosis-with-human-level-accuracy/) — NIH 与约翰霍普金斯用深度学习从 MRI 检测多发性硬化，达到人类水平。
- **04-04** [Boston University Researchers Use AI to Detect Kidney Disease](https://developer.nvidia.com/blog/boston-university-researchers-use-ai-to-detect-kidney-disease/) — 波士顿大学用深度学习从肾活检图像评估肾病，优于病理学家。
- **04-04** [Startup Uses AI to Identify Crop Diseases With Superb Accuracy](https://developer.nvidia.com/blog/startup-uses-ai-to-identify-crop-diseases-with-superb-accuracy/) — 以色列初创 Saillog 用手机 App 识别数百种农作物病害。
- **04-05** [Researchers Develop AI System for License Plate Recognition](https://developer.nvidia.com/blog/researchers-develop-ai-system-for-license-plate-recognition/) — 巴西研究者用深度学习实时识别车牌。
- **04-06** [Drink up! Beer Tasting Robot Uses AI to Assess Quality](https://developer.nvidia.com/blog/drink-up-beer-tasting-robot-uses-ai-to-assess-quality/) — 澳大利亚研究者做出用 AI 评估啤酒品质的品酒机器人。
- **04-09** [AI Helps Farmers Distinguish Crop Data in Real-Time](https://developer.nvidia.com/blog/ai-helps-farmers-distinguish-crop-data-in-real-time/) — NCSA 用深度学习实时区分农田作物数据。
- **04-09** [DRIVE PX Application Development Using Nsight Eclipse Edition](https://developer.nvidia.com/blog/drivepx-application-development-using-nsight-eclipse-edition/) — 用 Nsight Eclipse Edition 开发 DRIVE PX 自动驾驶应用。
- **04-09** [MIT Researchers Use AI to Capture Silent Speech](https://developer.nvidia.com/blog/mit-researchers-use-ai-to-capture-silent-speech/) — MIT 的 AlterEgo 头戴设备用 AI 捕捉“无声说话”时的神经肌肉信号。
- **04-10** [Researchers Use AI to Map How the Immune System Fights Cancer](https://developer.nvidia.com/blog/researchers-use-ai-to-map-how-immune-system-fights-cancer/) — 多所大学用 AI 分析病理切片，绘制免疫细胞对抗肿瘤的图谱。
- **04-11** [NVIDIA at ICLR 2018](https://developer.nvidia.com/blog/nvidia-at-iclr-2018/) — NVIDIA 在 ICLR 2018 的活动与论文。
- **04-12** [Researchers Train AI to Think Like a Dog](https://developer.nvidia.com/blog/researchers-train-ai-to-think-like-a-dog/) — 华盛顿大学用狗的视角数据训练 AI，模仿狗的行为。
- **04-12** [Using AI to Encrypt Messages in Plain Sight](https://developer.nvidia.com/blog/using-ai-to-encrypt-messages-in-plain-sight/) — 哥伦比亚大学用深度学习把信息隐藏在普通文字的字形中（FontCode）。
- **04-13** [AI Transforms Smartphones Into Laboratory-grade Devices](https://developer.nvidia.com/blog/ai-transforms-smartphones-into-laboratory-grade-devices/) — UCLA 用深度学习把手机显微图像提升到实验室设备水准。
- **04-16** [Using AI to Monitor Horse Safety](https://developer.nvidia.com/blog/using-ai-to-monitor-horse-safety/) — 初创公司 Magic AI 用深度学习监控马厩中马的安全。
- **04-17** [AI Helps Physicians Deliver Precise Radiotherapy Faster Than Real Time](https://developer.nvidia.com/blog/ai-helps-physicians-deliver-precise-radiotherapy-faster-than-real-time/) — 用 GPU 深度学习快速生成放疗剂量计划，速度快于实时。
- **04-17** [Google Develops an AR Microscope To Detect Cancer in Real-Time](https://developer.nvidia.com/blog/google-develops-an-ar-microscope-to-detect-cancer-in-real-time/) — Google 开发增强现实显微镜，实时检测癌细胞。
- **04-18** [New AI Approach Automatically Creates Maps from Satellite Images](https://developer.nvidia.com/blog/new-ai-approach-automatically-creates-maps-from-satellite-images/) — 用深度学习从卫星图自动生成道路地图。
- **04-20** [AI System Understands Music Like Humans Do](https://developer.nvidia.com/blog/ai-system-understands-music-like-humans-do/) — MIT 与斯坦福的深度学习模型像人脑一样处理声音和音乐。
- **04-20** [Fujitsu Upgrades Japan’s AI Research Supercomputer to 54 Petaflops](https://developer.nvidia.com/blog/fujitsu-upgrades-japans-ai-research-supercomputer-to-handle-54-petaflops/) — 富士通把日本理研的 RAIDEN 深度学习超算升级到 54 PFLOPS。
- **04-21** [OpenSeq2Seq: New Toolkit for Distributed and Mixed-Precision Training of Sequence-to-Sequence Models](https://developer.nvidia.com/blog/openseq2seq-new-toolkit-for-distributed-and-mixed-precision-training-of-sequence-to-sequence-models/) — NVIDIA 开源 OpenSeq2Seq：基于 TensorFlow 的分布式、混合精度 seq2seq 训练工具包。
- **04-22** [New AI Imaging Technique Reconstructs Photos with Realistic Results](https://developer.nvidia.com/blog/new-ai-imaging-technique-reconstructs-photos-with-realistic-results/) — NVIDIA 研究团队用部分卷积（partial convolution）做图像修复，效果逼真。
- **04-23** [AI Helps Discover Hit Songs for Record Labels](https://developer.nvidia.com/blog/ai-helps-discover-hit-songs-for-record-labels/) — AI 系统分析歌曲特征，帮唱片公司发现热门歌曲。
- **04-23** [Nv-Wavenet: Better Speech Synthesis Using GPU-Enabled WaveNet Inference](https://developer.nvidia.com/blog/nv-wavenet-gpu-speech-synthesis/) — nv-wavenet：用 GPU 加速 WaveNet 推理，实现更好的语音合成。
- **04-24** [AI Classifies Galaxies using Hubble Space Telescope Images](https://developer.nvidia.com/blog/ai-classifies-galaxies-using-hubble-space-telescope-images/) — 国际团队用深度学习对哈勃图像中的星系分类。
- **04-25** [Belgium Supercomputer Installed to Further AI Research](https://developer.nvidia.com/blog/belgium-supercomputer-installed-to-further-ai-research/) — 比利时鲁汶大学安装 GPU 超算支持 AI 研究。
- **04-25** [Identifying and Tracking Individual Coconut Crabs with AI](https://developer.nvidia.com/blog/identifying-and-tracking-individual-coconut-crabs-with-ai/) — 用 AI 识别并追踪单只椰子蟹，统计种群数量。
- **04-25** [NVIDIA SMP Assist API for VR Programming](https://developer.nvidia.com/blog/nvidia-smp-assist-api-vr-programming/) — SMP Assist API：用驱动扩展简化 VR 多投影渲染集成。
- **04-25** [VRWorks 2.6 Graphics SDK Release](https://developer.nvidia.com/blog/vrworks-2-6-graphics-sdk-release/) — VRWorks Graphics SDK 2.6 发布。
- **04-26** [How AI is Helping Consumer Brands Detect and Eliminate Counterfeit Products](https://developer.nvidia.com/blog/how-ai-is-helping-consumer-brands-detect-and-eliminate-counterfeit-products/) — 初创公司 DataWeave 用 AI 帮品牌发现和清除电商假货。
- **04-26** [Nsight Graphics 1.1 Now Available](https://developer.nvidia.com/blog/nsight-graphics-1-1-now-available/) — Nsight Graphics 1.1 发布。
- **04-27** [Microsoft Researchers Use Dialogue to Generate Images](https://developer.nvidia.com/blog/microsoft-researchers-use-dialogue-to-generate-images/) — 微软与蒙特利尔大学的模型根据对话逐步生成图像。
- **04-27** [Startup Launches AI System to Detect Brain Abnormalities](https://developer.nvidia.com/blog/startup-launches-ai-system-to-detect-brain-abnormalities/) — Qure.ai 发布检测头部 CT 脑部异常的深度学习系统。
- **04-30** [GPU-Accelerated Supercomputers Aid Researchers Working to Stop the Dengue Virus](https://developer.nvidia.com/blog/gpu-accelerated-supercomputers-aid-researchers-working-to-stop-the-dengue-virus/) — 科罗拉多州立大学用 GPU 超算研究阻断登革热病毒。

## 5 月（34 篇）

- **05-01** [AI Helps Programmers Write Code More Efficiently](https://developer.nvidia.com/blog/ai-helps-programmers-write-code-more-efficiently/) — 莱斯大学在 ICLR 展示 Bayou：根据少量提示自动补全代码。
- **05-02** [NVVL Accelerates Machine Learning on Video Datasets](https://developer.nvidia.com/blog/accelerate-machine-learning-nvvl/) — NVVL：用 GPU 硬件解码加速视频数据集的训练数据加载。
- **05-02** [AI Assists Doctors Monitor ICU Patients](https://developer.nvidia.com/blog/ai-helps-doctors-monitor-icu-patients/) — 佛罗里达大学用深度学习分析 ICU 病人的动作与表情。
- **05-03** [Teenager Develops AI Visual Search App That Recognizes 17,000 Objects](https://developer.nvidia.com/blog/teenager-develops-ai-visual-search-app-that-recognizes-17000-objects/) — 西雅图高中生发布能识别 1.7 万种物体的视觉搜索 App。
- **05-04** [Predicting Drug Interactions With the Help of AI](https://developer.nvidia.com/blog/ai-helps-predict-drug-interactions/) — KAIST 用深度学习预测药物相互作用。
- **05-07** [PLASTER: Bringing Deep Learning Inferencing to Millions of Servers](https://developer.nvidia.com/blog/plaster-bringing-deep-learning-inferencing-to-millions-of-servers/) — PLASTER 框架：衡量深度学习推理的七个维度（可编程性、延迟、精度、规模、吞吐、能效、学习速率）。
- **05-07** [Volta Tensor Core GPU Achieves New AI Performance Milestones](https://developer.nvidia.com/blog/tensor-core-ai-performance-milestones/) — Volta Tensor Core 刷新多项 AI 训练与推理性能纪录（如 ResNet-50 训练）。
- **05-08** [AI Improves MRI Analysis Process](https://developer.nvidia.com/blog/ai-improves-mri-analysis-process/) — IBM 用深度学习做 MRI 图像配准。
- **05-09** [AI Helps Verify ID Documents](https://developer.nvidia.com/blog/ai-helps-verify-id-documents/) — 密歇根大学用深度学习实时比对证件照与本人。
- **05-09** [Building Video Game Levels with the Help of AI](https://developer.nvidia.com/blog/ai-helps-video-game-developers-create-new-levels/) — 用 AI 辅助生成游戏关卡，降低内容制作成本。
- **05-10** [AI Helps Visualize Human Cells Like We’ve Never Seen Them Before](https://developer.nvidia.com/blog/ai-helps-visualize-human-cells-like-weve-never-seen-them-before/) — 艾伦研究所用 AI 从普通显微图像预测细胞内部结构的荧光标记。
- **05-10** [Improving Cancer Treatment with GPU-Accelerated Supercomputers](https://developer.nvidia.com/blog/improving-cancer-treatment-with-gpu-accelerated-supercomputers/) — MD 安德森癌症中心用 GPU 超算与深度学习改进癌症治疗。
- **05-14** [AI Robot Learns How to Help People Get Dressed](https://developer.nvidia.com/blog/ai-robot-learns-how-to-help-people-get-dressed/) — 佐治亚理工训练机器人帮人穿衣。
- **05-15** [NVIDIA Researchers to Present Groundbreaking AI Projects at CVPR 2018](https://developer.nvidia.com/blog/nvidia-researchers-to-present-groundbreaking-ai-projects-at-cvpr-2018/) — NVIDIA 研究团队在 CVPR 2018 的 19 篇论文预告。
- **05-16** [AI and Drones Help Farmers Detect Crop Needs](https://developer.nvidia.com/blog/ai-and-drones-help-farmers-detect-crop-needs/) — 南澳大学用无人机和深度学习检测作物需求。
- **05-16** [Startup Launches AI App That Helps Fix Bad Photos](https://developer.nvidia.com/blog/startup-launches-ai-app-that-helps-fix-bad-photos/) — 初创公司 Relonch 推出 AI 修复烂照片的 App。
- **05-17** [Making Containers Easier with HPC Container Maker](https://developer.nvidia.com/blog/making-containers-easier-with-hpc-container-maker/) — HPC Container Maker：用 Python 配方生成 Docker/Singularity 容器构建文件。
- **05-17** [Startup Develops an AI-based System to Treat Neurological Disorders](https://developer.nvidia.com/blog/startup-develops-an-ai-based-system-to-treat-neurological-disorders/) — 以色列初创 BrainQ 用 AI 帮中风和脊髓损伤患者康复。
- **05-18** [Improving Biomolecular Design with GPU-Accelerated Supercomputers](https://developer.nvidia.com/blog/improving-biomolecular-design-with-gpu-accelerated-supercomputers/) — UCSD 化学家借助 GPU 超算首次设计出二维蛋白质晶体。
- **05-20** [New AI Technique Helps Robots Work Alongside Humans](https://developer.nvidia.com/blog/new-ai-technique-helps-robots-work-alongside-humans/) — NVIDIA 研究团队让机器人通过观看人类演示学会执行任务。
- **05-21** [AI Helps Doctors Detect MS In the Spinal Cord](https://developer.nvidia.com/blog/ai-helps-doctors-detect-ms-in-the-spinal-cord/) — 多家医学机构开发全自动深度学习方法检测脊髓多发性硬化。
- **05-21** [CUDA 9.2 Now Available](https://developer.nvidia.com/blog/cuda-9-2-now-available/) — CUDA 9.2 发布：库更新、新的自定义线性代数加速库、更低的启动延迟。
- **05-22** [AI Can Play It By Ear](https://developer.nvidia.com/blog/ai-can-play-it-by-ear/) — Facebook 的模型能听音乐后用不同乐器风格“扒谱”重演。
- **05-23** [AI Can Now Reconstruct Blurry Images](https://developer.nvidia.com/blog/ai-can-now-reconstruct-blurry-images/) — 劳伦斯利弗莫尔国家实验室用深度学习重建模糊图像。
- **05-25** [AI Helps Map Every Building in the U.S.](https://developer.nvidia.com/blog/ai-helps-map-every-building-in-the-u-s/) — 橡树岭国家实验室用深度学习从卫星图绘制美国每一栋建筑。
- **05-25** [Google Researchers Use AI to Bring Still Photos to Life](https://developer.nvidia.com/blog/google-researchers-use-ai-to-bring-still-photos-to-life/) — Google 用深度学习从静态照片生成短视频。
- **05-25** [GPU-accelerated Supercomputer Helps Automatically Detect Skin Cancer](https://developer.nvidia.com/blog/gpu-accelerated-supercomputer-helps-automatically-detect-skin-cancer/) — 昆士兰大学用 GPU 超算与深度学习自动检测皮肤癌。
- **05-29** [HGX-2 Fuses HPC and AI Computing Architectures](https://developer.nvidia.com/blog/hgx-2-fuses-ai-computing/) — HGX-2 平台：16 块 V100 加 NVSwitch，融合 HPC 与 AI 计算。
- **05-30** [AI System Automatically Examines Abdominal Ultrasounds](https://developer.nvidia.com/blog/ai-system-automatically-examines-abdominal-ultrasounds/) — 用 AI 自动分析腹部超声图像。
- **05-30** [Nsight Systems Exposes New GPU Optimization Opportunities](https://developer.nvidia.com/blog/nsight-systems-exposes-gpu-optimization/) — Nsight Systems 介绍：系统级时间线分析，发现 CPU-GPU 协作中的优化机会。
- **05-31** [A Trio of New Nsight Tools That Empower Developers to Fully Optimize their CPU and GPU Performance](https://developer.nvidia.com/blog/a-trio-of-new-nsight-tools-that-empowers-developers-to-fully-optimize-their-cpu-and-gpu-performance/) — 三款 Nsight 工具同日发布：全新的 Nsight Systems、Nsight Visual Studio Edition 和 Nsight Graphics 更新。
- **05-31** [Converting CT Scans into 2D MRIs with AI](https://developer.nvidia.com/blog/converting-ct-scans-into-2d-mris-with-ai/) — 用 AI 把 CT 扫描转换为 MRI 风格图像。
- **05-31** [Evaluating the Performance of OpenACC in GCC](https://developer.nvidia.com/blog/evaluating-the-performance-of-openacc-in-gcc/) — GCC 中 OpenACC 实现的历史、可用性与性能评估。
- **05-31** [New Physics Research Aims to Answer the Mysteries of the Universe](https://developer.nvidia.com/blog/new-physics-research-aims-to-answer-the-mysteries-of-the-universe/) — 物理学家用 Titan 超算研究宇宙基本问题（格点 QCD）。

## 6 月（36 篇）

- **06-01** [Breakthrough AI Technique Could Revolutionize the Animation Industry](https://developer.nvidia.com/blog/breakthrough-ai-technique-could-revolutionize-the-animation-industry/) — 深度学习系统可把一个人的完整 3D 头部姿态和表情迁移到另一人视频上（Deep Video Portraits）。
- **06-01** [Enabling GPUs in the Container Runtime Ecosystem](https://developer.nvidia.com/blog/gpu-containers-runtime/) — 让 GPU 支持各类容器运行时：NVIDIA Container Runtime 与 libnvidia-container 的设计。
- **06-03** [NVIDIA Announces Availability of New Isaac Platform to Power Next-Gen Autonomous Machines](https://developer.nvidia.com/blog/nvidia-announces-availability-of-new-isaac-platform-to-power-next-gen-autonomous-machines/) — Computex 2018：Isaac 机器人平台发布（Jetson Xavier、Isaac SDK、Isaac Sim）。
- **06-04** [NVIDIA Collaborates with Taiwan Government to Supercharge AI Efforts](https://developer.nvidia.com/blog/nvidia-collaborates-with-taiwan-government-to-supercharge-ai-efforts/) — NVIDIA 与台湾科技部合作推动 AI 发展。
- **06-05** [Cheeky AI Chatbot Wants to be your BFF](https://developer.nvidia.com/blog/cheeky-ai-chatbot-wants-to-be-your-bff/) — Hugging Face 推出以“数字朋友”为定位的聊天机器人 App。
- **06-06** [AI Transforms Recorded Soccer Games Into 3D Holograms](https://developer.nvidia.com/blog/ai-transforms-recorded-soccer-games-into-3d-holograms/) — 用 AI 把足球比赛录像转成可在桌面上观看的 3D 全息影像。
- **06-07** [Accelerating Large-Scale Object Detection with TensorRT](https://developer.nvidia.com/blog/large-scale-object-detection-tensorrt/) — 用 TensorRT 加速大规模行人检测。
- **06-07** [New Method Helps VR Users Walk in Small Physical Spaces](https://developer.nvidia.com/blog/new-method-helps-vr-users-walk-in-small-physical-spaces/) — NVIDIA、Adobe 与石溪大学利用眨眼和扫视时的视觉盲区重定向行走，让 VR 用户在小空间里走大场景。
- **06-07** [TensorRT Radically Improves Real-Time Object Detection by 6x](https://developer.nvidia.com/blog/tensorrt-radically-improves-real-time-object-detection-by-6x/) — SK Telecom 用 TensorRT 把实时目标检测提速 6 倍。
- **06-07** [University of Sydney Unveils a New GPU-accelerated Supercomputer to Fuel AI Research](https://developer.nvidia.com/blog/university-of-sydney-unveils-a-new-gpu-accelerated-supercomputer-to-fuel-ai-research/) — 悉尼大学启用 GPU 超算 Artemis 3。
- **06-08** [NVIDIA Volta GPUs Power the World’s Fastest Supercomputer](https://developer.nvidia.com/blog/nvidia-volta-gpus-power-the-worlds-fastest-supercomputer/) — 橡树岭国家实验室的 Summit 成为全球最快超算，搭载 Volta GPU。
- **06-08** [Summit GPU Supercomputer Enables Smarter Science](https://developer.nvidia.com/blog/summit-gpu-supercomputer-enables-smarter-science/) — Summit 超算让 AI 与模拟结合，加速开放科学研究。
- **06-12** [AI Automatically Detects Lung Abnormalities](https://developer.nvidia.com/blog/ai-automatically-detects-lung-abnormalities/) — NIH 用深度学习自动检测肺部异常。
- **06-12** [AI Helps Accelerate the Drug Development Process](https://developer.nvidia.com/blog/ai-helps-further-the-drug-development-process/) — UC Irvine 用深度学习加速药物研发。
- **06-12** [Language Learning App Uses AI to Adapt Its Teaching methods](https://developer.nvidia.com/blog/language-learning-app-uses-ai-to-adapt-its-teaching-methods/) — 英国 Memrise 用 AI 根据用户水平调整语言教学。
- **06-18** [Transforming Standard Video Into Slow Motion with AI](https://developer.nvidia.com/blog/transforming-standard-video-into-slow-motion-with-ai/) — NVIDIA 研究团队用深度学习把普通视频转成高质量慢动作（Super SloMo）。
- **06-19** [Accelerate Video Analytics Development with DeepStream 2.0](https://developer.nvidia.com/blog/accelerate-video-analytics-deepstream-2/) — DeepStream 2.0：加速智慧城市视频分析应用开发。
- **06-19** [Announcing NVIDIA DALI and NVIDIA nvJPEG](https://developer.nvidia.com/blog/announcing-nvidia-dali-and-nvidia-nvjpeg/) — CVPR 发布 DALI（GPU 数据加载与增强库）和 nvJPEG（GPU JPEG 解码）。
- **06-19** [Download DeepStream SDK 2.0 Today to Develop Scalable Video Analytics Applications](https://developer.nvidia.com/blog/download-deepstream-sdk-2-0-today-to-develop-scalable-video-analytics-applications/) — DeepStream SDK 2.0 for Tesla 正式开放下载。
- **06-19** [Generating and Editing High-Resolution Synthetic Images with GANs](https://developer.nvidia.com/blog/generating-and-editing-high-resolution-synthetic-images-with-gans/) — NVIDIA 的 pix2pixHD：用 GAN 生成和编辑高分辨率合成图像。
- **06-19** [Improving Landmark Localization with a New Deep Learning Architecture](https://developer.nvidia.com/blog/improving-landmark-localization-with-a-new-deep-learning-architecture/) — NVIDIA 与学界合作的新架构提升人脸等关键点定位精度。
- **06-19** [Introducing Apex: PyTorch Extension with Tools to Realize the Power of Tensor Cores](https://developer.nvidia.com/blog/introducing-apex-pytorch-extension-with-tools-to-realize-the-power-of-tensor-cores/) — 发布 Apex：PyTorch 扩展，简化混合精度与 Tensor Core 训练。
- **06-19** [Kubernetes on NVIDIA GPUs Release Candidate Now Available](https://developer.nvidia.com/blog/kubernetes-on-nvidia-gpus-release-candidate-now-available/) — Kubernetes on NVIDIA GPUs 候选版发布。
- **06-19** [NVIDIA Releases TensorRT 4](https://developer.nvidia.com/blog/nvidia-releases-tensorrt-4/) — TensorRT 4 发布：支持神经机器翻译、推荐、语音等应用，新增 ONNX 解析器。
- **06-19** [NVIDIA SPLATNet Research Paper Wins a Major CVPR 2018 Award](https://developer.nvidia.com/blog/nvidia-splatnet-research-paper-wins-a-major-cvpr-2018-award/) — NVIDIA 的 SPLATNet 点云处理论文获 CVPR 2018 荣誉提名奖。
- **06-19** [TensorRT 4 Accelerates Neural Machine Translation, Recommenders, and Speech](https://developer.nvidia.com/blog/tensorrt-4-accelerates-translation-speech-recommender/) — TensorRT 4 详解：加速神经机器翻译、推荐系统和语音应用。
- **06-20** [NVIDIA Wins Major Competitions and Awards at CVPR 2018](https://developer.nvidia.com/blog/nvidia-wins-major-competitions-and-awards-at-cvpr-2018/) — NVIDIA 研究团队在 CVPR 2018 赢得多项竞赛和奖项。
- **06-20** [Coffee Break Series: Ray Tracing in Games with NVIDIA RTX](https://developer.nvidia.com/blog/ray-tracing-games-nvidia-rtx/) — RTX 视频系列开篇：游戏中的光线追踪。
- **06-21** [Spotscale Uses AI to Create 3D Building Models](https://developer.nvidia.com/blog/spotscale-uses-ai-to-create-3d-building-models/) — 瑞典初创 Spotscale 用机器学习把航拍图转成 3D 建筑模型。
- **06-21** [Startup Uses NVIDIA GPUs to Analyze Sports Broadcasts in Real Time](https://developer.nvidia.com/blog/startup-uses-nvidia-gpus-to-analyze-sports-data-in-real-time/) — 加拿大初创 Sportlogiq 用 GPU 实时分析体育直播数据。
- **06-22** [RTX Coffee Break: Introduction to Real-Time Ray Tracing (5:41 minutes)](https://developer.nvidia.com/blog/rtx-coffee-break-introduction-to-real-time-ray-tracing/) — RTX 系列视频：实时光线追踪入门（5 分钟）。
- **06-25** [AI Learns to Play Dota 2 with Human Precision](https://developer.nvidia.com/blog/ai-learns-to-play-dota-2-with-human-precision/) — OpenAI Five 用五个神经网络在 Dota 2 中与人类玩家对战。
- **06-25** [RTX Coffee Break: Ray Tracing and Denoising (9:52 minutes)](https://developer.nvidia.com/blog/rtx-coffee-break-ray-tracing-and-denoising/) — RTX 系列视频：光线追踪与降噪（10 分钟）。
- **06-27** [AI Can Smell Illnesses in Human Breath](https://developer.nvidia.com/blog/ai-can-smell-illnesses-in-human-breath/) — 英国研究者用 AI 分析呼出气体诊断疾病。
- **06-27** [AI Helps Transform Audio Into Music Playing Avatars](https://developer.nvidia.com/blog/ai-helps-transform-audio-into-music-playing-avatars/) — Facebook 等用深度学习从音频生成弹奏乐器的虚拟人动作。
- **06-27** [Maximizing NVIDIA DGX with Kubernetes](https://developer.nvidia.com/blog/maximizing-nvidia-dgx-kubernetes/) — 用 Kubernetes 在 DGX 集群上调度 NGC 容器。

## 7 月（28 篇）

- **07-02** [AI Assesses Infrastructure Quality in Africa](https://developer.nvidia.com/blog/ai-assesses-infrastructure-quality-in-africa/) — 用卫星图与 AI 评估非洲基础设施质量。
- **07-02** [AI Helps Monitor Cancer Treatment](https://developer.nvidia.com/blog/ai-helps-monitor-cancer-treatment/) — 用 AI 测量肿瘤对治疗的反应。
- **07-03** [AI Can Render 3D Hair in Real Time](https://developer.nvidia.com/blog/ai-can-render-hair-in-3d-in-real-time/) — 南加大、Pinscreen 与微软用深度学习实时渲染 3D 头发。
- **07-09** [AI Can Now Fix Your Grainy Photos by Only Looking at Grainy Photos](https://developer.nvidia.com/blog/ai-can-now-fix-your-grainy-photos-by-only-looking-at-grainy-photos/) — NVIDIA 等提出 Noise2Noise：只用噪声图片训练就能学会去噪。
- **07-10** [EPFL Plans to Install a GPU-Accelerated Supercomputer for Brain Research](https://developer.nvidia.com/blog/epfl-plans-to-install-a-gpu-accelerated-supercomputer-for-brain-research/) — 瑞士 EPFL 蓝脑计划将部署 GPU 超算。
- **07-10** [RTX Coffee Break: Ray Traced Light Area Shadows and Denoising (7:12 minutes)](https://developer.nvidia.com/blog/rtx-coffee-break-ray-traced-light-area-shadows-and-denoising-712-minutes/) — RTX 系列视频：光追面光源阴影与降噪（7 分钟）。
- **07-11** [Accelerating Autonomous Vehicle Safety](https://developer.nvidia.com/blog/accelerating-autonomous-vehicle-safety/) — 计算机视觉在自动驾驶安全中的作用与挑战。
- **07-12** [AI Tourist Finds Its Way Around New York City with the Help of Another AI Algorithm](https://developer.nvidia.com/blog/ai-tourist-finds-its-way-around-new-york-city-with-the-help-of-another-ai-algorithm/) — Facebook 的“AI 游客”在另一个 AI 的语言指引下在纽约街头找路。
- **07-12** [Teaching a Self-Driving Car to Follow a Lane in Under 20 Minutes](https://developer.nvidia.com/blog/teaching-a-self-driving-car-to-follow-a-lane-in-under-20-minutes/) — 英国初创 Wayve 用强化学习让汽车在 20 分钟内学会车道保持。
- **07-13** [AI Helps Automate the Drug Discovery Process](https://developer.nvidia.com/blog/ai-helps-automate-the-drug-discovery-process/) — Google 与学界用深度学习自动化药物发现流程。
- **07-13** [RTX Coffee Break: Ray Traced Ambient Occlusion (4:17 minutes)](https://developer.nvidia.com/blog/rtx-coffee-break-ray-traced-ambient-occlusion-417-minutes/) — RTX 系列视频：光追环境光遮蔽，对比屏幕空间 AO（4 分钟）。
- **07-16** [AI Helps Detect Prostate Cancer](https://developer.nvidia.com/blog/ai-helps-detect-prostate-cancer/) — 用 AI 检测前列腺癌。
- **07-16** [AI Helps Unlock the Mysteries of the Brain](https://developer.nvidia.com/blog/ai-helps-unlock-the-mysteries-of-the-brain/) — Google 等用 AI 从大脑电镜图像中重建神经元连接。
- **07-16** [Using OpenACC to Port Solar Storm Modeling Code to GPUs](https://developer.nvidia.com/blog/solar-storm-modeling-gpu-openacc/) — 用 OpenACC 把太阳风暴模拟代码移植到 GPU。
- **07-17** [RTX Coffee Break: Ray Traced Reflections and Denoising (9:52 minutes)](https://developer.nvidia.com/blog/rtx-coffee-break-ray-traced-reflections-and-denoising-952-minutes/) — RTX 系列视频：光追反射与降噪（10 分钟）。
- **07-17** [Startup Uses AI to Develop AR system that Understands Human Movement](https://developer.nvidia.com/blog/startup-uses-ai-to-develop-ar-system-that-understands-human-movement/) — 初创公司 Octi 融资 750 万美元，打造理解人体动作的 AR 系统。
- **07-18** [Neural Machine Translation Inference with TensorRT 4](https://developer.nvidia.com/blog/neural-machine-translation-inference-tensorrt-4/) — 用 TensorRT 4 做神经机器翻译推理的实现细节。
- **07-18** [Neural Machine Translation Now Available with TensorRT](https://developer.nvidia.com/blog/neural-machine-translation-now-available-with-tensorrt/) — TensorRT 4 支持加速神经机器翻译应用。
- **07-19** [This AI App Can Help You Improve Your Jump Shot](https://developer.nvidia.com/blog/this-ai-app-can-help-you-improve-your-jump-shot/) — HomeCourt App 用 AI 分析篮球投篮动作。
- **07-20** [Speeding Up Deep Learning Training with NVIDIA V100 Tensor Core GPUs in the AWS Cloud](https://developer.nvidia.com/blog/speeding-up-deep-learning-training-with-nvidia-v100-tensor-core-gpus-in-the-aws-cloud/) — 在 AWS 上用 V100 Tensor Core GPU 加速深度学习训练。
- **07-20** [Using AI To Detect Damage In Nuclear Reactors](https://developer.nvidia.com/blog/using-ai-to-detect-damage-in-nuclear-reactors/) — 用 AI 检测核反应堆材料中的辐射损伤。
- **07-21** [RTX Coffee Break: Reference In-Engine Path Tracer (6:22 minutes)](https://developer.nvidia.com/blog/rtx-coffee-break-reference-in-engine-path-tracer-622-minutes/) — RTX 系列视频：在引擎中实现参考路径追踪器（6 分钟）。
- **07-23** [Startup BabbleLabs Uses AI to Enhance Speech](https://developer.nvidia.com/blog/startup-babblelabs-uses-ai-to-enhance-speech/) — 初创公司 BabbleLabs 用 AI 增强语音质量。
- **07-24** [20th Century Fox Uses AI to Predict Who Will Watch a Movie From Its Trailer](https://developer.nvidia.com/blog/20th-century-fox-uses-ai-to-predict-who-will-watch-a-movie-from-its-trailer/) — 20 世纪福克斯用 AI 从预告片预测观众群体。
- **07-25** [AI Helps Predict Soybean Production in Argentina and Brazil](https://developer.nvidia.com/blog/ai-helps-predict-soybean-production-in-argentina-and-brazil/) — 斯坦福用深度学习预测阿根廷和巴西的大豆产量。
- **07-30** [AI Helps Improve the Dexterity of Robots](https://developer.nvidia.com/blog/ai-helps-improve-the-dexterity-of-robots/) — OpenAI 训练机械手 Dactyl 灵巧地转动方块。
- **07-30** [Cross-Process Synchronization Improves VR Performance](https://developer.nvidia.com/blog/cross-process-synchronization-improves-vr-performance/) — VR 渲染管线中的跨进程同步，用于提升性能。
- **07-31** [AI Sonnet-Writing Poet Resembles Shakespeare](https://developer.nvidia.com/blog/ai-sonnet-writing-poet-resembles-shakespeare/) — IBM 等训练模型写出接近莎士比亚风格的十四行诗。

## 8 月（30 篇）

- **08-02** [AI Tackles Offensive Language on Social Media](https://developer.nvidia.com/blog/ai-tackles-offensive-language-on-social-media/) — IBM 用 AI 处理社交媒体上的冒犯性语言。
- **08-03** [Video Tutorial: Accelerating Inference Performance of Recommendation Systems with TensorRT](https://developer.nvidia.com/blog/video-tutorial-accelerating-inference-performance-of-recommendation-systems-with-tensorrt/) — 视频教程：用 TensorRT 加速推荐系统推理。
- **08-03** [Virtual AI Challenge Aims to Help Prosthetic Patients](https://developer.nvidia.com/blog/virtual-ai-challenge-aims-to-help-prosthetic-patients/) — 斯坦福发起众包竞赛，用 AI 解决假肢患者的生物力学问题。
- **08-06** [From Munch to Hunch: AI Classifies Your Waste at Lunch](https://developer.nvidia.com/blog/from-munch-to-hunch-ai-classifies-your-waste-at-lunch/) — 实习生项目：用 AI 识别午餐垃圾，帮人分类堆肥与回收。
- **08-06** [NVIDIA Tesla P4 GPUs Available Now on the Google Cloud Platform](https://developer.nvidia.com/blog/nvidia-tesla-p4-gpus-available-now-on-the-google-cloud-platform/) — Tesla P4 GPU 在 Google Cloud 上线。
- **08-07** [AI Helps Robots Navigate in Hazardous Indoor Spaces](https://developer.nvidia.com/blog/ai-helps-robots-navigate-in-hazardous-indoor-spaces/) — 实习生项目：让机器人在危险室内环境中自主导航。
- **08-08** [Hello World! Robot Responds to Human Gestures](https://developer.nvidia.com/blog/hello-world-robot-responds-to-human-gestures/) — 实习生项目：能响应人类手势的机器人。
- **08-08** [Royal Caribbean Uses AI to Create Custom Music Videos](https://developer.nvidia.com/blog/royal-caribbean-uses-ai-to-create-custom-music-videos/) — 皇家加勒比邮轮用 AI 把照片生成定制音乐视频。
- **08-09** [AI Model Could Predict Which Bills Get Passed](https://developer.nvidia.com/blog/ai-model-could-predict-which-bills-get-passed/) — 用 AI 模型预测州议会法案能否通过。
- **08-10** [AI Can Help Anyone Become a Beatbox Champion](https://developer.nvidia.com/blog/ai-can-help-anyone-become-a-beatbox-champion/) — 日本 AI 初创公司帮音乐人生成节拍（Beatbox）。
- **08-10** [DX12 Ray Tracing Tutorials](https://developer.nvidia.com/blog/dx12-raytracing-tutorials/) — DX12 光线追踪系列教程。
- **08-10** [Fast.AI Breaks ImageNet Record with NVIDIA V100 Tensor Core GPUs](https://developer.nvidia.com/blog/fast-ai-breaks-imagenet-record-with-nvidia-v100-tensor-core-gpus/) — fast.ai 用 V100 在 18 分钟内把 ImageNet 训练到 93% 精度。
- **08-13** [Coffee Break: Ray Plus Raster Era Begins](https://developer.nvidia.com/blog/coffee-break-ray-plus-raster-era-begins/) — 视频：光线追踪与光栅化结合的时代开始。
- **08-13** [NVIDIA Announces Nsight Graphics 2018.4](https://developer.nvidia.com/blog/nvidia-announces-nsight-graphics-2018-4/) — Nsight Graphics 2018.4 发布，首次公开 GPU Trace。
- **08-13** [NVIDIA Turing Optimized Developer SDKs](https://developer.nvidia.com/blog/nvidia-turing-optimized-sdks/) — Turing 架构配套的开发者 SDK 一览（RTX、DLSS、网格着色等）。
- **08-13** [Video Tutorial: Flex for Unity Plugin](https://developer.nvidia.com/blog/video-tutorial-flex-unity-plugin/) — 视频教程：FleX 粒子模拟的 Unity 插件。
- **08-15** [Docker Compatibility with Singularity for HPC](https://developer.nvidia.com/blog/docker-compatibility-singularity-hpc/) — Singularity 对 Docker 容器的兼容，便于在 HPC 集群上运行容器。
- **08-17** [New AI Style Transfer Algorithm Allows Users to Create Millions of Artistic Combinations](https://developer.nvidia.com/blog/new-ai-style-transfer-algorithm-allows-users-to-create-millions-of-artistic-combinations/) — 新风格迁移算法可组合出数百万种艺术风格。
- **08-20** [Pinterest Uses AI to Enhance its Recommendations System](https://developer.nvidia.com/blog/pinterest-uses-ai-to-enhance-its-recommendations-system/) — Pinterest 与斯坦福发布 PinSage 图卷积推荐系统。
- **08-20** [Tensor Ops Made Easier in cuDNN](https://developer.nvidia.com/blog/tensor-ops-made-easier-in-cudnn/) — cuDNN 简化 Tensor Core 运算的调用条件。
- **08-20** [Video Tutorial: Introduction to Recurrent Neural Networks in TensorRT](https://developer.nvidia.com/blog/video-tutorial-introduction-to-recurrent-neural-networks-in-tensorrt/) — 视频教程：TensorRT 中的循环神经网络。
- **08-21** [DeepSig: Deep Learning for Wireless Communications](https://developer.nvidia.com/blog/deepsig-deep-learning-wireless-communications/) — DeepSig：用深度学习设计无线通信系统。
- **08-21** [NVSwitch Accelerates NVIDIA DGX-2](https://developer.nvidia.com/blog/nvswitch-accelerates-nvidia-dgx2/) — NVSwitch 如何让 DGX-2 成为“世界最大的 GPU”：16 块 GPU 共享统一内存空间。
- **08-22** [This AI Can Automatically Remove the Background from a Photo](https://developer.nvidia.com/blog/this-ai-can-automatically-remove-the-background-from-a-photo/) — MIT、ETH 与 Adobe 用 AI 自动抠除照片背景。
- **08-23** [AI Enables Markerless Animal Tracking](https://developer.nvidia.com/blog/ai-enables-markerless-animal-tracking/) — 哈佛等开发 DeepLabCut，无需标记点即可追踪动物姿态。
- **08-24** [AI Can Transform Anyone Into a Professional Dancer](https://developer.nvidia.com/blog/ai-can-transform-anyone-into-a-professional-dancer/) — 伯克利的“舞蹈风格迁移”：让普通人在视频中跳出专业舞者的动作。
- **08-28** [Mixed-Precision ResNet-50 Using Tensor Cores with TensorFlow](https://developer.nvidia.com/blog/mixed-precision-resnet-50-tensor-cores/) — 在 TensorFlow 中用 Tensor Core 做 ResNet-50 混合精度训练。
- **08-29** [Using GANs to Improve Chair Design](https://developer.nvidia.com/blog/using-gans-to-improve-chair-design/) — 两位设计师用 GAN 生成新的椅子设计。
- **08-30** [AI Can Help Doctors Diagnose Lung Cancer](https://developer.nvidia.com/blog/ai-can-help-doctors-diagnose-lung-cancer/) — ContextVision 等开发的深度学习框架辅助诊断肺癌。
- **08-31** [Startup GOAT uses AI to Verify Shoe Authenticity](https://developer.nvidia.com/blog/startup-goat-uses-ai-to-verify-shoe-authenticity/) — 初创公司 GOAT 用 AI 鉴定球鞋真伪。

## 9 月（35 篇）

- **09-05** [Accelerating Recommendation System Inference Performance with TensorRT](https://developer.nvidia.com/blog/accelerating-recommendation-system-inference-performance-with-tensorrt/) — 用 TensorRT 加速推荐系统推理。
- **09-05** [This Drone Uses AI to Automatically Create the Perfect Cinematic Shots](https://developer.nvidia.com/blog/this-drone-uses-ai-to-automatically-create-the-perfect-cinematic-shots/) — AI 无人机自动拍出电影感运镜画面。
- **09-09** [AI Can Convert Black and White Clips into Color](https://developer.nvidia.com/blog/ai-can-convert-black-and-white-clips-into-color/) — 用 AI 给黑白视频自动上色。
- **09-09** [NVIDIA Researchers to Present Groundbreaking AI Projects at ECCV 2018](https://developer.nvidia.com/blog/nvidia-researchers-to-present-groundbreaking-ai-projects-at-eccv-2018/) — NVIDIA 研究团队在 ECCV 2018 的 17 篇论文预告。
- **09-10** [AI Helps Protect Endangered Elephants](https://developer.nvidia.com/blog/ai-helps-protect-endangered-elephants/) — 用 AI 识别声音和图像，保护非洲濒危大象免遭盗猎。
- **09-10** [AI Spots Mysterious Signals Coming from Deep in Space](https://developer.nvidia.com/blog/ai-spots-mysterious-signals-coming-from-deep-in-space/) — 伯克利 SETI 用 AI 在深空数据中发现新的快速射电暴信号。
- **09-10** [Video: Introduction to Recurrent Neural Networks in TensorRT](https://developer.nvidia.com/blog/video-introduction-to-recurrent-neural-networks-in-tensorrt/) — 视频：TensorRT 中的循环神经网络入门。
- **09-11** [Estimating 6D Pose from Regular 2D Images with AI](https://developer.nvidia.com/blog/estimating-6d-pose-from-regular-2d-images-with-ai/) — NVIDIA 与学界的深度学习系统从普通 2D 图像估计物体 6D 位姿（DOPE）。
- **09-12** [Announcing the NVIDIA Clara Platform: Bringing AI to the Next Generation of Medical Instruments](https://developer.nvidia.com/blog/announcing-the-nvidia-clara-platform-bringing-ai-to-the-next-generation-of-medical-instruments/) — GTC Japan 发布 Clara 平台，把 AI 带入新一代医疗设备。
- **09-12** [Fujifilm Becomes First Company in Japan to Adopt the NVIDIA DGX-2 Supercomputer](https://developer.nvidia.com/blog/fujifilm-becomes-first-company-in-japan-to-adopt-the-nvidia-dgx-2-supercomputer/) — 富士胶片成为日本首家采用 DGX-2 的企业。
- **09-12** [Major Companies in Japan Select Jetson AGX Xavier](https://developer.nvidia.com/blog/major-companies-select-jetson-agx-xavier/) — 发那科、小松等日本大公司选用 Jetson AGX Xavier。
- **09-12** [NVIDIA DGX-2 AI Supercomputer and New Tesla T4 Set Image Recognition Records for Training and Inference](https://developer.nvidia.com/blog/nvidia-dgx-2-server-and-new-tesla-t4-set-image-recognition-records-for-training-and-inference/) — DGX-2 与新发布的 Tesla T4 刷新图像识别训练和推理纪录。
- **09-12** [NVIDIA Jetson AGX Xavier Developer Kit Now Available](https://developer.nvidia.com/blog/nvidia-jetson-agx_xavier-developer-kit-now-available/) — Jetson AGX Xavier 开发套件上市，AGX 自主机器平台家族发布。
- **09-12** [NVIDIA Triton Inference Server Boosts Deep Learning Inference](https://developer.nvidia.com/blog/nvidia-serves-deep-learning-inference/) — 推理服务器（当时名为 TensorRT Inference Server，后更名 Triton）介绍：在数据中心部署多框架模型。
- **09-12** [Yamaha Motor Selects NVIDIA Jetson AGX Xavier](https://developer.nvidia.com/blog/yamaha-motor-selects-nvidia-jetson-agx-xavier/) — 雅马哈发动机选用 Jetson AGX Xavier 开发农业、物流等自主机器。
- **09-14** [NVIDIA TensorRT Inference Server and Kubeflow Make Deploying Data Center Inference Simple](https://developer.nvidia.com/blog/nvidia-tensorrt-inference-server-and-kubeflow-make-deploying-data-center-inference-simple/) — TensorRT 推理服务器结合 Kubeflow，简化数据中心推理部署。
- **09-14** [NVIDIA Turing Architecture In-Depth](https://developer.nvidia.com/blog/nvidia-turing-architecture-in-depth/) — Turing 架构深度解析：RT Core、Tensor Core、新着色技术。
- **09-16** [AI Can Generate Synthetic MRIs to Advance Medical Research](https://developer.nvidia.com/blog/ai-can-generate-synthetic-mris-to-advance-medical-research/) — NVIDIA 等用 GAN 生成合成 MRI 图像，扩充医学研究数据。
- **09-17** [Insect-Inspired Drone Uses AI to Fly Through Narrow Gaps](https://developer.nvidia.com/blog/insect-inspired-drone-uses-ai-to-fly-through-narrow-gaps/) — 受昆虫启发的无人机用 AI 穿越狭窄缝隙。
- **09-17** [Introduction to Turing Mesh Shaders](https://developer.nvidia.com/blog/introduction-turing-mesh-shaders/) — Turing 网格着色器（Mesh Shader）入门：新的可编程几何管线。
- **09-18** [AI Helps Doctors Diagnose Lung Cancer with 97 Percent Accuracy](https://developer.nvidia.com/blog/ai-helps-doctors-diagnose-lung-cancer-with-97-percent-accuracy/) — 用深度学习诊断肺癌，准确率 97%。
- **09-19** [DLSS: What Does It Mean for Game Developers?](https://developer.nvidia.com/blog/dlss-what-does-it-mean-for-game-developers/) — DLSS 对游戏开发者意味着什么：用 AI 超采样换取性能。
- **09-19** [MIT Develops AI That Handles Speech and Object Recognition All at Once](https://developer.nvidia.com/blog/mit-develops-ai-that-handles-speech-and-object-recognition-all-at-once/) — MIT 的模型能同时处理语音描述与图像中的物体识别。
- **09-19** [NVIDIA Announces Nsight Graphics 2018.5](https://developer.nvidia.com/blog/nvidia-announces-nsight-graphics-2018-5/) — Nsight Graphics 2018.5 发布，支持 Turing GPU。
- **09-19** [Video Series: Shiny Pixels and Beyond: Real-Time Ray Tracing at SEED](https://developer.nvidia.com/blog/video-series-shiny-pixels-and-beyond-real-time-raytracing-at-seed/) — 视频系列：EA SEED 团队分享实时光线追踪实践。
- **09-20** [NVIDIA Turing SDKs Now Available](https://developer.nvidia.com/blog/nvidia-turing-sdks-now-available/) — Turing 配套 SDK 正式开放下载。
- **09-20** [TensorRT 5 RC Now Available](https://developer.nvidia.com/blog/tensorrt-5-rc-now-available/) — TensorRT 5 候选版发布：支持 Turing 与 INT8 等新特性。
- **09-20** [This AI Drone Can Be Controlled by Your Eyes](https://developer.nvidia.com/blog/this-ai-drone-can-be-controlled-by-your-eyes/) — 用眼动控制的 AI 无人机。
- **09-24** [Turing Multi-View Rendering in VRWorks](https://developer.nvidia.com/blog/turing-multi-view-rendering-vrworks/) — VRWorks 中的 Turing 多视图渲染。
- **09-24** [Turing Variable Rate Shading in VRWorks](https://developer.nvidia.com/blog/turing-variable-rate-shading-vrworks/) — VRWorks 中的 Turing 可变速率着色（VRS）。
- **09-25** [AI App Enhances the Songwriting Process](https://developer.nvidia.com/blog/ai-app-enhances-the-songwriting-process/) — AI App 辅助作曲，像采样一样生成音乐素材。
- **09-25** [NVIDIA TensorRT Inference Server Available Now](https://developer.nvidia.com/blog/tensorrt-inference-server-available-now/) — TensorRT 推理服务器正式版在 NGC 上开放下载。
- **09-26** [Scaling Deep Learning Training with NCCL](https://developer.nvidia.com/blog/scaling-deep-learning-training-nccl/) — 用 NCCL 扩展深度学习训练：多 GPU、多节点集合通信。
- **09-27** [AI Can Predict the Future Location of Vehicles](https://developer.nvidia.com/blog/ai-can-predict-the-future-location-of-vehicles/) — 本田与密歇根大学等用深度学习预测周围车辆的未来位置。
- **09-27** [Singapore Based Research Institution Uses AI to Improve the Air Cargo Process](https://developer.nvidia.com/blog/singapore-based-research-institution-uses-ai-to-improve-the-air-cargo-process/) — 新加坡研究机构用 AI 优化航空货运装载规划。

## 10 月（40 篇）

- **10-01** [New OpenACC Online Course Will Help You Quickly Accelerate Your Code on GPUs](https://developer.nvidia.com/blog/new-openacc-online-course-will-help-you-quickly-accelerate-your-code-on-gpus/) — 新的 OpenACC 在线课程，帮助快速把代码迁移到 GPU。
- **10-01** [Porsches, Storm Troopers, and Ray Tracing: How NVIDIA and Epic are Redefining Graphics](https://developer.nvidia.com/blog/nvidia-epic-games-and-real-time-ray-tracing/) — NVIDIA 与 Epic 在 2018 年的光线追踪演示回顾（保时捷、风暴兵）。
- **10-02** [AI Helps Detect Atrial Fibrillation Recurrence with High Accuracy](https://developer.nvidia.com/blog/ai-helps-detect-atrial-fibrillation-recurrence-with-high-accuracy/) — 用 AI 高精度预测房颤复发。
- **10-02** [PyTorch 1.0 Accelerated On NVIDIA GPUs](https://developer.nvidia.com/blog/pytorch-1-0-accelerated-on-nvidia-gpus/) — PyTorch 1.0 预览版发布，在 NVIDIA GPU 上加速。
- **10-02** [Video Series: Real-Time Ray Tracing for Interactive Global Illumination Workflows in Frostbite](https://developer.nvidia.com/blog/video-real-time-ray-tracing-workflows-frostbite/) — 视频系列：EA 寒霜引擎中的实时光追全局光照工作流。
- **10-03** [GPU-Accelerated Cluster Helps Researchers Simulate the Spin of a Golf Ball](https://developer.nvidia.com/blog/gpu-accelerated-cluster-helps-researchers-simulate-the-spin-of-a-golf-ball/) — 用 GPU 集群模拟高尔夫球的旋转与空气动力学。
- **10-03** [Fast and Fun: My First Real-Time Ray Tracing Demo](https://developer.nvidia.com/blog/my-first-ray-tracing-demo/) — 一位资深图形程序员的第一个实时光追演示：快而有趣。
- **10-03** [Nature: Supercharge your Research with a GPU](https://developer.nvidia.com/blog/nature-supercharge-your-research-with-a-gpu/) — 《自然》专题：用 GPU 加速科研。
- **10-03** [Stanford Researchers Develop AI that Can Help Diagnose Alzheimer’s Disease](https://developer.nvidia.com/blog/stanford-researchers-develop-ai-that-can-help-diagnose-alzheimers-disease/) — 斯坦福开发用 AI 辅助诊断阿尔茨海默病。
- **10-05** [Windows 10 October 2018 Update: Available Now – Includes DirectX Raytracing](https://developer.nvidia.com/blog/windows-10-october-2018-update-available-now-includes-directx-raytracing/) — Windows 10 十月更新正式包含 DirectX Raytracing。
- **10-08** [AI and the Summit GPU-Accelerated Supercomputer Helps Identify Extreme Weather Patterns](https://developer.nvidia.com/blog/using-ai-and-gpu-accelerated-supercomputers-to-identify-extreme-weather-patterns/) — 用 Summit 超算和 AI 识别极端天气模式（获戈登·贝尔奖的气候分析）。
- **10-08** [Using MATLAB and TensorRT on NVIDIA GPUs](https://developer.nvidia.com/blog/using-matlab-and-tensorrt-on-nvidia-gpus/) — 在 NVIDIA GPU 上结合 MATLAB 与 TensorRT 部署深度学习算法。
- **10-09** [Mixed Precision Training for NLP and Speech Recognition with OpenSeq2Seq](https://developer.nvidia.com/blog/mixed-precision-nlp-speech-openseq2seq/) — 用 OpenSeq2Seq 对 NLP 和语音识别做混合精度训练。
- **10-10** [Kings College London and NVIDIA Bring AI to Radiology](https://developer.nvidia.com/blog/kings-college-london-and-nvidia-bring-ai-to-radiology/) — 伦敦国王学院成为欧洲首个采用 DGX-2 的临床合作伙伴，把 AI 引入放射科。
- **10-10** [Oxford Nanopore Selects NVIDIA AGX for Personal DNA/RNA Sequencer](https://developer.nvidia.com/blog/oxford-nanopore-selects-nvidia-agx-for-personal-dna-rna-sequencer/) — Oxford Nanopore 选用 AGX 打造掌上 DNA/RNA 测序仪 MinIT。
- **10-10** [Volvo Cars Selects NVIDIA DRIVE AGX Xavier for Production Cars](https://developer.nvidia.com/blog/volvo-cars-selects-nvidia-drive-agx-xavier-for-production-cars/) — 沃尔沃宣布量产车采用 DRIVE AGX Xavier。
- **10-10** [Introduction to Real-Time Ray Tracing with Vulkan](https://developer.nvidia.com/blog/vulkan-raytracing/) — 用 Vulkan 实现实时光线追踪入门（VK_NV_ray_tracing）。
- **10-11** [This Reinforcement Learning Algorithm Can Capture Motion and Recreate It](https://developer.nvidia.com/blog/this-ai-algorithm-can-capture-motion-and-recreate-it/) — 伯克利用强化学习从视频中捕捉动作并让虚拟角色复现。
- **10-11** [University of Reims Champagne-Ardenne Gets a New GPU-Accelerated Supercomputer](https://developer.nvidia.com/blog/university-of-reims-champagne-ardenne-gets-a-new-gpu-accelerated-supercomputer/) — 法国兰斯大学启用 GPU 超算。
- **10-11** [Visualizing Star Polymers in Record Time](https://developer.nvidia.com/blog/visualizing-star-polymers-in-record-time/) — 用 GPU 可视化星形聚合物模拟，速度创纪录。
- **10-15** [RAPIDS Accelerates Data Science End-to-End](https://developer.nvidia.com/blog/gpu-accelerated-analytics-rapids/) — RAPIDS 发布：用 GPU 端到端加速数据科学（cuDF、cuML）。
- **10-16** [VRWorks 360 Video SDK 2.0 Adds Features, Turing Support](https://developer.nvidia.com/blog/vrworks-360-video-sdk-2-0-adds-features-turing-support/) — VRWorks 360 Video SDK 2.0 新增功能并支持 Turing。
- **10-17** [AI-Powered Piano Allows Anyone to Compose Music by Pressing a Few Buttons](https://developer.nvidia.com/blog/ai-powered-piano-allows-anyone-to-compose-music-by-pressing-a-few-buttons/) — AI 钢琴：按几个键就能作曲，像“输入法联想”一样。
- **10-17** [RAPIDS Accelerates Data Science End-to-End](https://developer.nvidia.com/blog/rapids-accelerates-data-science-end-to-end/) — 同上文的重复发布：GTC Europe 发布 RAPIDS 开源数据科学库套件。
- **10-18** [AI Helps Preserve the Endangered Seneca Language](https://developer.nvidia.com/blog/ai-helps-preserve-the-endangered-seneca-language/) — 用 AI 保护濒危的塞内卡语。
- **10-18** [University of Michigan to Install a New GPU-Accelerated Cluster](https://developer.nvidia.com/blog/university-of-michigan-to-install-a-new-gpu-accelerated-cluster/) — 密歇根大学将安装 GPU 集群。
- **10-22** [Painting a Clearer Picture of the Heart with GPU-accelerated Computing](https://developer.nvidia.com/blog/painting-a-clearer-picture-of-the-heart-with-gpu-accelerated-computing/) — 用 GPU 计算更清晰地成像心脏冠状动脉。
- **10-23** [NVIDIA and Red Hat Announce Support for RHEL on DGX-1 Servers](https://developer.nvidia.com/blog/nvidia-and-red-hat-announce-support-for-rhel-on-dgx-1-servers/) — NVIDIA 与红帽宣布 DGX-1 支持 RHEL。
- **10-23** [Video Series: Practical Real-Time Ray Tracing With RTX](https://developer.nvidia.com/blog/practical-real-time-ray-tracing-rtx/) — 视频系列：用 RTX 实现实用的实时光线追踪。
- **10-25** [AI Composer Creates New Rock Music](https://developer.nvidia.com/blog/ai-composer-creates-new-rock-music/) — AI 作曲公司 Aiva 发布新的摇滚乐作品。
- **10-25** [Airbnb Turns to Deep Learning to Supercharge Their Search Rankings](https://developer.nvidia.com/blog/airbnb-turns-to-deep-learning-to-supercharge-their-search-rankings/) — Airbnb 用深度学习提升搜索排序效果。
- **10-25** [Turing Texture Space Shading](https://developer.nvidia.com/blog/texture-space-shading/) — Turing 纹理空间着色（TSS）技术介绍。
- **10-29** [Effectively Integrating RTX Ray Tracing into a Real-Time Rendering Engine](https://developer.nvidia.com/blog/effectively-integrating-rtx-ray-tracing-real-time-rendering-engine/) — 如何把 RTX 光线追踪有效集成到实时渲染引擎。
- **10-29** [Reinforcement Learning Algorithm Helps Train Thousands of Robots Simultaneously](https://developer.nvidia.com/blog/nvidia-researchers-develop-reinforcement-learning-algorithm-to-train-thousands-of-robots-simultaneously/) — 强化学习算法同时训练数千个机器人。
- **10-30** [Deep Learning for Classifying Hotel Aesthetics Photos](https://developer.nvidia.com/blog/deep-learning-hotel-aesthetics-photos/) — 用深度学习对酒店照片的美观度分类。
- **10-30** [NVIDIA Announces Nsight Graphics 2018.6](https://developer.nvidia.com/blog/nvidia-announces-nsight-graphics-2018-6/) — Nsight Graphics 2018.6 发布，完善 Linux 支持。
- **10-30** [Structured Domain Randomization Makes Deep Learning More Accessible](https://developer.nvidia.com/blog/structured-domain-randomization-makes-deep-learning-more-accessible/) — 结构化域随机化：用合成数据训练检测模型，降低标注成本。
- **10-31** [Lawrence Livermore Unveils Sierra, World’s Third Fastest Supercomputer](https://developer.nvidia.com/blog/lawrence-livermore-unveils-sierra-worlds-third-fastest-supercomputer/) — 劳伦斯利弗莫尔国家实验室的 Sierra 超算成为全球第三。
- **10-31** [NVIDIA Announces Nsight Systems 2018.3!](https://developer.nvidia.com/blog/nvidia-announces-nsight-systems-2018-3/) — Nsight Systems 2018.3 发布，支持 Windows 分析。
- **10-31** [Real-Time Noise Suppression Using Deep Learning](https://developer.nvidia.com/blog/nvidia-real-time-noise-suppression-deep-learning/) — 用深度学习实时抑制通话噪声。

## 11 月（35 篇）

- **11-01** [AI System Trained to Recognize New Galaxies](https://developer.nvidia.com/blog/ai-system-trained-to-recognize-galaxies/) — 西澳大学训练 AI 识别新星系。
- **11-01** [Ohio Supercomputer Center Installs Pitzer, a New GPU-Accelerated Cluster](https://developer.nvidia.com/blog/ohio-supercomputer-center-installs-pitzer-a-new-gpu-accelerated-cluster/) — 俄亥俄超算中心安装 GPU 集群 Pitzer。
- **11-02** [NVIDIA Founder and CEO Jensen Huang to Speak at Supercomputing 2018](https://developer.nvidia.com/blog/nvidia-founder-and-ceo-jensen-huang-to-speak-at-supercomputing-2018/) — 黄仁勋将在 SC18 发表演讲。
- **11-05** [Accelerated Ray Tracing in One Weekend in CUDA](https://developer.nvidia.com/blog/accelerated-ray-tracing-cuda/) — 用 CUDA 加速《一周末学会光线追踪》的实现。
- **11-06** [Generating New Insights about Opioids with the Summit Supercomputer](https://developer.nvidia.com/blog/generating-new-insights-about-opioids-with-the-summit-supercomputer/) — 用 Summit 超算研究阿片类药物成瘾的遗传因素。
- **11-07** [CUDA on Turing Opens New GPU Compute Possibilities](https://developer.nvidia.com/blog/cuda-turing-new-gpu-compute-possibilities/) — Turing 上 CUDA 的新可能：独立整数单元、Tensor Core INT 运算等。
- **11-08** [AI Research Detects Glaucoma with 94 Percent Accuracy](https://developer.nvidia.com/blog/ai-research-detects-glaucoma-with-94-percent-accuracy/) — 用 AI 检测青光眼，准确率 94%。
- **11-08** [How to Speed Up Deep Learning Inference Using TensorRT](https://developer.nvidia.com/blog/speed-up-inference-tensorrt/) — TensorRT 入门：如何用它加速深度学习推理。
- **11-08** [TensorRT 5 GA Now Available](https://developer.nvidia.com/blog/tensorrt-5-ga-now-available/) — TensorRT 5 正式版发布。
- **11-09** [AI Identifies Changes In Microcirculation that Could Help Detect Sepsis](https://developer.nvidia.com/blog/ai-identifies-changes-in-microcirculation-that-could-help-detect-sepsis/) — 用 AI 识别微循环变化，帮助早期发现脓毒症。
- **11-09** [Imaging the Earth’s Interior with the Summit Supercomputer](https://developer.nvidia.com/blog/imaging-the-earths-interior-with-the-summit-supercomputer/) — 普林斯顿用 Summit 超算做地球内部成像。
- **11-09** [NVIDIA To Host AI Tech Summit at NeurIPS](https://developer.nvidia.com/blog/nvidia-to-host-ai-tech-summit-at-neurips/) — NVIDIA 将在 NeurIPS 举办 AI 技术峰会。
- **11-12** [Gordon Bell Finalist Displays Earthquake Simulator at SC 18](https://developer.nvidia.com/blog/gordon-bell-finalist-displays-earthquake-simulator-at-sc-18/) — 戈登·贝尔奖入围项目在 SC18 展示地震模拟器。
- **11-12** [NVIDIA AI Inference Performance Milestones: Delivering Leading Throughput, Latency and Efficiency](https://developer.nvidia.com/blog/nvidia-ai-inference-performance-milestones-delivering-leading-throughput-latency-and-efficiency/) — NVIDIA AI 推理性能里程碑：吞吐、延迟和能效领先。
- **11-12** [NVIDIA DGX-2 Accelerates Weather Forecasting](https://developer.nvidia.com/blog/nvidia-dgx-2-accelerates-weather-forecasting/) — DGX-2 加速天气预报。
- **11-13** [Accelerating Intelligent Video Analytics with Transfer Learning Toolkit](https://developer.nvidia.com/blog/accelerating-video-analytics-tlt/) — 迁移学习工具包（TLT）：用预训练模型加速智能视频分析开发。
- **11-13** [Using Calibration to Translate Video Data to the Real World](https://developer.nvidia.com/blog/calibration-translate-video-data/) — DeepStream 3.0 用相机标定把视频像素坐标映射到真实世界。
- **11-13** [Breaking the Boundaries of Intelligent Video Analytics with DeepStream SDK 3.0](https://developer.nvidia.com/blog/intelligent-video-analytics-deepstream-sdk-3-0/) — DeepStream SDK 3.0 打破智能视频分析的边界。
- **11-13** [Multi-Camera Large-Scale Intelligent Video Analytics with DeepStream SDK](https://developer.nvidia.com/blog/multi-camera-large-scale-iva-deepstream-sdk/) — 用 DeepStream 做大规模多摄像头智能视频分析。
- **11-13** [New NVIDIA DeepStream SDK 3.0 Removes Boundaries of Video Analytics](https://developer.nvidia.com/blog/new-nvidia-deepstream-sdk-3-0-removes-boundaries-of-video-analytics/) — DeepStream SDK 3.0 for Tesla 发布。
- **11-13** [SONY Breaks ResNet-50 Training Record with NVIDIA V100 Tensor Core GPUs](https://developer.nvidia.com/blog/sony-breaks-resnet-50-training-record-with-nvidia-v100-tensor-core-gpus/) — 索尼用 V100 在 224 秒内完成 ImageNet/ResNet-50 训练，刷新纪录。
- **11-14** [Startup Uses AI to Design an Ultimate Aerodynamic Bike](https://developer.nvidia.com/blog/startup-uses-ai-to-design-an-ultimate-aerodynamic-bike/) — 瑞士初创 Neural Concept 用 AI 设计空气动力学自行车。
- **11-19** [GPU-Accelerated Supercomputer Assists Firefighters in California](https://developer.nvidia.com/blog/gpu-accelerated-supercomputer-assist-firefighters-in-california/) — GPU 超算帮助加州消防员预测山火蔓延。
- **11-19** [Parallel Shader Compilation for Ray Tracing Pipeline States](https://developer.nvidia.com/blog/parallel-shader-compilation-ray-tracing-pipeline-states/) — 光追管线状态对象的并行着色器编译。
- **11-20** [NVIDIA Announces More NGC-Ready Systems](https://developer.nvidia.com/blog/nvidia-announces-availability-of-ngc-ready-systems/) — 更多 NGC-Ready 认证系统发布。
- **11-20** [NVIDIA TensorRT Inference Server Now Open Source](https://developer.nvidia.com/blog/nvidia-tensorrt-inference-server-now-open-source/) — TensorRT 推理服务器开源。
- **11-21** [Register Today for Jetson Developer Meetup at NVIDIA Headquarters](https://developer.nvidia.com/blog/register-today-for-jetson-developer-meetup-at-nvidia-headquarters/) — NVIDIA 总部 Jetson 开发者见面会开放报名。
- **11-26** [NVIDIA Announces the Transfer Learning Toolkit and AI Assisted Annotation SDK for Medical Imaging](https://developer.nvidia.com/blog/nvidia-announces-the-transfer-learning-toolkit-and-ai-assisted-annotation-sdk-for-medical-imaging/) — 医疗影像迁移学习工具包与 AI 辅助标注 SDK 发布。
- **11-26** [NVIDIA Clara SDK Now Available](https://developer.nvidia.com/blog/nvidia-clara-sdk-now-available/) — Clara SDK 开放下载。
- **11-26** [PGI Community Edition 18.10 Now Available](https://developer.nvidia.com/blog/pgi-community-edition-18-10-now-available/) — PGI 社区版 18.10 发布。
- **11-27** [Automatically Segmenting Brain Tumors with AI](https://developer.nvidia.com/blog/automatically-segmenting-brain-tumors-with-ai/) — 用 AI 自动分割脑肿瘤。
- **11-27** [AWS Announces New GPU-Accelerated EC2 Instances and Networking Enhancements](https://developer.nvidia.com/blog/aws-announces-new-gpu-accelerated-ec2-instances-and-networking-enhancements/) — AWS re:Invent 发布新的 GPU 实例和网络增强。
- **11-27** [NVIDIA AI Software Now Available on AWS Marketplace](https://developer.nvidia.com/blog/nvidia-ai-software-now-available-on-aws-marketplace/) — NVIDIA AI 软件上架 AWS Marketplace。
- **11-28** [Deep Learning Helps Doctors Classify Breast Cancer Tumors](https://developer.nvidia.com/blog/deep-learning-helps-doctors-classify-breast-cancer-tumors/) — 深度学习帮医生对乳腺癌肿瘤分类。
- **11-29** [NVIDIA Opening Core AI and ML Research Lab in Santa Clara](https://developer.nvidia.com/blog/nvidia-opening-core-ai-ml-research-lab-in-santa-clara/) — NVIDIA 在圣克拉拉开设核心 AI 与机器学习研究实验室。

## 12 月（21 篇）

- **12-03** [NVIDIA Apex: Tools for Easy Mixed-Precision Training in PyTorch](https://developer.nvidia.com/blog/apex-pytorch-easy-mixed-precision-training/) — Apex 详解：在 PyTorch 中轻松实现混合精度训练（amp）。
- **12-03** [New Optimizations To Accelerate Deep Learning Training on NVIDIA GPUs](https://developer.nvidia.com/blog/new-optimizations-accelerate-deep-learning-training-gpu/) — NVIDIA 对 TensorFlow、PyTorch、MXNet 的新一轮训练性能优化。
- **12-03** [NVIDIA Invents AI Interactive Graphics](https://developer.nvidia.com/blog/nvidia-invents-ai-interactive-graphics/) — NVIDIA 发明 AI 交互式图形：用 AI 生成城市虚拟场景。
- **12-03** [NVIDIA Research Puts Smart Picking Within Grasp](https://developer.nvidia.com/blog/nvidia-research-puts-smart-picking-within-grasp/) — NVIDIA 研究团队让机器人在杂乱环境中更聪明地抓取。
- **12-03** [NVIDIA Reveals the TITAN of Turing: TITAN RTX](https://developer.nvidia.com/blog/nvidia-reveals-the-titan-of-turing-titan-rtx/) — NeurIPS 发布 TITAN RTX。
- **12-04** [NVIDIA Showcases Software and Hardware at NeurIPS Expo](https://developer.nvidia.com/blog/nvidia-showcases-software-and-hardware-at-neurips-expo/) — NVIDIA 在 NeurIPS 展会展示的软硬件。
- **12-05** [Turing Optimized SDKs for Creators and Deep Learning](https://developer.nvidia.com/blog/turing-optimized-sdks-for-creators-deep-learning-and-hpc/) — 面向创作者和深度学习的 Turing 优化 SDK。
- **12-06** [AI Helps Create Rock Song Honoring Queen](https://developer.nvidia.com/blog/ai-helps-create-rock-song-honoring-queen/) — 用 AI 创作致敬皇后乐队的摇滚歌曲。
- **12-06** [AI Startup Aims To Redefine How People Interact with Technology](https://developer.nvidia.com/blog/ai-startup-aims-to-redefine-how-people-interact-with-technology/) — 德加初创 TwentyBN 用视觉 AI 重新定义人机交互。
- **12-12** [AI Helps Detect Disaster Damage From Satellite Imagery](https://developer.nvidia.com/blog/ai-helps-detect-disaster-damage-from-satellite-imagery/) — 用 AI 从卫星图像评估灾害损毁。
- **12-12** [Jetson AGX Xavier Module Now Available – A Major Leap Forward for Autonomous Machines](https://developer.nvidia.com/blog/jetson-agx-xavier-module-now-available/) — Jetson AGX Xavier 生产模组全球上市。
- **12-12** [NVIDIA Achieves 4X Speedup on BERT Neural Network](https://developer.nvidia.com/blog/nvidia-achieves-4x-speedup-on-bert-neural-network/) — NVIDIA 让 BERT 推理和训练加速 4 倍。
- **12-12** [NVIDIA Captures Top Spots on World’s First Industry-Wide AI Benchmark](https://developer.nvidia.com/blog/nvidia-captures-top-spots-on-mlperf/) — 首届 MLPerf 基准结果公布，NVIDIA 拿下多项第一。
- **12-12** [NVIDIA Jetson AGX Xavier Delivers 32 TeraOps for New Era of AI in Robotics](https://developer.nvidia.com/blog/nvidia-jetson-agx-xavier-32-teraops-ai-robotics/) — Jetson AGX Xavier 以 32 TOPS 算力开启机器人 AI 新时代。
- **12-13** [CatBoost Enables Fast Gradient Boosting on Decision Trees Using GPUs](https://developer.nvidia.com/blog/catboost-fast-gradient-boosting-decision-trees/) — CatBoost 用 GPU 加速梯度提升决策树。
- **12-13** [NVIDIA Announces Nsight Graphics 2018.7](https://developer.nvidia.com/blog/nvidia-announces-nsight-graphics-2018-7/) — Nsight Graphics 2018.7 发布，增强光追调试支持。
- **12-13** [Accelerating KubeFlow Pipeline with NVIDIA RAPIDS and GPUs on Kubernetes](https://developer.nvidia.com/blog/nvidia-rapids-accelerates-kubeflow-pipeline-with-gpus-on-kubernetes/) — 在 Kubernetes 上用 RAPIDS 和 GPU 加速 Kubeflow 流水线。
- **12-14** [Kubernetes For AI Hyperparameter Search Experiments](https://developer.nvidia.com/blog/kubernetes-ai-hyperparameter-search-experiments/) — 用 Kubernetes 运行 AI 超参搜索实验。
- **12-18** [The Top 5 AI Stories of 2018](https://developer.nvidia.com/blog/the-top-5-ai-stories-of-2018/) — 2018 年五大 AI 开发者新闻回顾。
- **12-18** [Using Turing Mesh Shaders: NVIDIA Asteroids Demo](https://developer.nvidia.com/blog/using-turing-mesh-shaders-nvidia-asteroids-demo/) — NVIDIA Asteroids 演示：展示 Turing 网格着色器如何处理海量几何。
- **12-20** [PhysX SDK 4.0 Available Now](https://developer.nvidia.com/blog/announcing-physx-sdk-4-0-an-open-source-physics-engine/) — PhysX SDK 4.0 发布：工业级仿真质量，并改为开源。
