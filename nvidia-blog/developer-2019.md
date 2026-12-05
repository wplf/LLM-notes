# NVIDIA 开发者技术博客 · 2019

> 来源：developer.nvidia.com/blog。本文件 388 篇，按发布日期排列。
>
> 每篇一条：日期、原文标题（链接）、一句中文摘要。摘要依据官方摘要和开头段落，不是全文精读或翻译；数字和结论以原文为准。
>
> 返回 [总览](index.md)

## 这一年的主线

- **光线追踪生态**：《Ray Tracing Gems》连载、VKRay、Nsight Aftermath、路径追踪版《雷神之锤 II》；DLSS 和 Turing 着色特性。
- **对话式 AI**：BERT 训练/推理纪录、TensorRT 6 把 BERT-Large 推理压到 10 ms 以内；9 月发布语音识别模型和工具包（12 月起以 NeMo 之名出现）、10 月发布 Riva（当时叫 Jarvis）。
- **CUDA-X**：CUDA-X AI（3 月）与 CUDA-X HPC（6 月）把加速库打包成品牌；Magnum IO（11 月）面向存储和网络 IO。
- **行业平台**：Clara 医疗影像与联邦学习、DRIVE 开发者计划重组、Aerial 5G（10 月）、Jetson Xavier NX（11 月）；MLPerf 首次出现在博客（7 月，v0.6）。

## 1 月（23 篇）

- **01-08** [Transforming Paintings and Photos Into Animations With AI](https://developer.nvidia.com/blog/transforming-paintings-and-photos-into-animations-with-ai/) — 华盛顿大学与 Facebook 用深度学习把绘画和照片中的人物变成动画。
- **01-10** [New GPU-accelerated Weather Forecasting System Dramatically Improves Accuracy](https://developer.nvidia.com/blog/new-gpu-accelerated-weather-forecasting-system-dramatically-improves-accuracy/) — IBM 旗下 The Weather Company 发布 GPU 加速的全球天气预报系统。
- **01-11** [NVIDIA Opens Robotics Research Lab in Seattle](https://developer.nvidia.com/blog/nvidia-opens-robotics-research-lab-in-seattle/) — NVIDIA 在西雅图开设机器人研究实验室，由 Dieter Fox 领导。
- **01-14** [AI Generates Images of a Finished Meal Using Only a Written Recipe](https://developer.nvidia.com/blog/ai-generates-images-of-a-finished-meal-using-only-a-written-recipe/) — AI 根据文字菜谱生成成品菜肴图片。
- **01-16** [AI Helps Map the World’s Informal Settlements](https://developer.nvidia.com/blog/ai-helps-map-the-worlds-informal-settlements/) — 用 AI 绘制全球非正规居住区地图。
- **01-16** [Google Cloud Makes NVIDIA GPUs Available for First Time in Brazil, India, Tokyo and Singapore](https://developer.nvidia.com/blog/nvidia-t4-gpus-on-google-cloud-platform/) — Google Cloud 在巴西、印度、东京、新加坡首次提供 NVIDIA GPU，T4 公测。
- **01-18** [AI Helps Detect Irregular Heartbeats](https://developer.nvidia.com/blog/ai-helps-detect-irregular-heartbeats/) — 用 AI 检测心律不齐。
- **01-18** [Developer News Weekly Top 5 Video: Episode 1](https://developer.nvidia.com/blog/nvidia-developers-weekly-top-5-episode-1/) — 开发者新闻每周五大视频第 1 期。
- **01-22** [Setting Up GPU Telemetry with NVIDIA Data Center GPU Manager](https://developer.nvidia.com/blog/gpu-telemetry-nvidia-dcgm/) — 用 DCGM 搭建 GPU 遥测监控。
- **01-23** [France To Install a New GPU-Accelerated Supercomputer](https://developer.nvidia.com/blog/france-to-receive-a-new-gpu-accelerated-supercomputer/) — 法国 IDRIS 将安装 GPU 超算。
- **01-23** [Using Tensor Cores for Mixed-Precision Scientific Computing](https://developer.nvidia.com/blog/tensor-cores-mixed-precision-scientific-computing/) — 用 Tensor Core 做混合精度科学计算（迭代精化求解线性方程）。
- **01-23** [TITAN RTX Slashes Time for Detecting Osteoporosis](https://developer.nvidia.com/blog/titan-rtx-slashes-time-for-detecting-osteoporosis/) — 升级到 TITAN RTX 大幅缩短骨质疏松检测时间。
- **01-24** [NIH Develops an AI to Help With Cervical Cancer Screening](https://developer.nvidia.com/blog/nih-develops-ai-that-can-help-with-cervical-cancer-screening/) — NIH 开发辅助宫颈癌筛查的 AI。
- **01-24** [What’s New for AI Containers on NVIDIA GPU Cloud](https://developer.nvidia.com/blog/whats-new-for-ai-containers-on-nvidia-gpu-cloud/) — NGC 上 AI 容器的新内容。
- **01-25** [Developer News Weekly Top 5 Video: 1/21](https://developer.nvidia.com/blog/developer-news-weekly-top-5-video-episode-2/) — 开发者新闻每周五大视频（1 月 21 日）。
- **01-28** [Amazon Expands NVIDIA GPU-backed EKS Availability](https://developer.nvidia.com/blog/amazon-expands-nvidia-gpu-backed-eks-availability/) — 亚马逊扩大 EKS 上 GPU 实例的可用区域。
- **01-28** [Fast AI Data Preprocessing with NVIDIA DALI](https://developer.nvidia.com/blog/fast-ai-data-preprocessing-with-nvidia-dali/) — 用 DALI 加速 AI 数据预处理（后有更新版）。
- **01-30** [GTC 2019 Silicon Valley Preview: AI In Telecoms](https://developer.nvidia.com/blog/gtc-2019-silicon-valley-preview-ai-in-telecoms/) — GTC 2019 预告：电信中的 AI。
- **01-30** [GTC 2019 Silicon Valley Preview: Media and Entertainment](https://developer.nvidia.com/blog/gtc-2019-silicon-valley-preview-media-and-entertainment/) — GTC 2019 预告：媒体与娱乐。
- **01-30** [Oak Ridge National Laboratory Installs Two NVIDIA DGX-2 Systems](https://developer.nvidia.com/blog/oak-ridge-national-laboratory-installs-two-nvidia-dgx-2-supercomputers/) — 橡树岭国家实验室安装两台 DGX-2。
- **01-30** [Video Series: Mixed-Precision Training Techniques Using Tensor Cores for Deep Learning](https://developer.nvidia.com/blog/video-mixed-precision-techniques-tensor-cores-deep-learning/) — 视频系列：用 Tensor Core 进行混合精度训练的技巧。
- **01-31** [NVIDIA GPUs Help Developers’ Score $1 Million Prize For Improving Zillow’s Zestimate](https://developer.nvidia.com/blog/nvidia-gpus-help-developers-score-1-million-prize-for-improving-zillows-zestimate/) — 借助 NVIDIA GPU 的团队赢得 Zillow 房价预测 100 万美元大奖。
- **01-31** [AI Researchers Pave the Way For Translating Brain Waves Into Speech](https://developer.nvidia.com/blog/translating-brain-waves-into-speech/) — 哥伦比亚大学用深度学习把脑电波转换成语音。

## 2 月（43 篇）

- **02-01** [New App Uses AI to Enable Users to Explore Sneakers In AR](https://developer.nvidia.com/blog/new-app-uses-ai-to-enable-users-to-explore-sneakers-in-ar/) — 白俄罗斯初创 Wannaby 推出 AR 试鞋 App。
- **02-01** [The Top 5 AI Stories of the Week: 1/28](https://developer.nvidia.com/blog/the-top-5-ai-stories-of-the-week-1-28/) — 每周五大 AI 开发者新闻（1 月 28 日）。
- **02-04** [Massively Scale Your Deep Learning Training with NCCL 2.4](https://developer.nvidia.com/blog/massively-scale-deep-learning-training-nccl-2-4/) — NCCL 2.4：用树形算法把训练扩展到数万块 GPU。
- **02-04** [NVIDIA Announces Nsight Aftermath](https://developer.nvidia.com/blog/nvidia-announces-nsight-aftermath/) — 发布 Nsight Aftermath：GPU 崩溃后的诊断工具。
- **02-04** [NVIDIA Announces Nsight Graphics 2019.1](https://developer.nvidia.com/blog/nvidia-announces-nsight-graphics-2019-1/) — Nsight Graphics 2019.1 发布。
- **02-05** [ORNL Researchers Use AI to Map Arctic Vegetation](https://developer.nvidia.com/blog/ornl-researchers-use-ai-to-map-arctic-vegetation/) — 橡树岭国家实验室用 AI 绘制北极植被图。
- **02-06** [The Authoritative Book on Real-Time Ray Tracing Has Arrived](https://developer.nvidia.com/blog/the-authoritative-book-on-real-time-ray-tracing-has-arrived/) — 《Ray Tracing Gems》实时光追权威书籍发布。
- **02-06** [Using Nsight Compute or Nvprof to Show Mixed Precision Use in Deep Learning Models](https://developer.nvidia.com/blog/using-nsight-compute-nvprof-mixed-precision-deep-learning-models/) — 用 Nsight Compute 或 nvprof 检查模型是否真的用上了混合精度。
- **02-07** [OVH Becomes First Cloud Provider In Europe to be Validated for NGC](https://developer.nvidia.com/blog/ovh-becomes-first-cloud-provider-in-europe-to-be-validated-for-ngc/) — 法国 OVH 成为欧洲首家通过 NGC 验证的云服务商。
- **02-07** [University of Antwerp & Imec Install a New NVIDIA DGX-2 Supercomputer](https://developer.nvidia.com/blog/university-of-antwerp-imec-install-a-new-nvidia-dgx-2-supercomputer/) — 安特卫普大学与 Imec 安装 DGX-2。
- **02-08** [Download the Second Installment in 2019’s Defining Book on Ray Tracing for Free](https://developer.nvidia.com/blog/download-the-second-installment-in-2019s-defining-book-on-ray-tracing-for-free/) — 《Ray Tracing Gems》第二部分免费下载。
- **02-08** [MIT Builds Robot That Relies on AI to Play Jenga](https://developer.nvidia.com/blog/mit-builds-robot-that-relies-on-ai-to-play-jenga/) — MIT 打造用 AI 玩叠叠乐的机器人。
- **02-08** [The Top 5 AI Stories of the Week: 2/4](https://developer.nvidia.com/blog/the-top-5-ai-stories-of-the-week-2-4/) — 每周五大 AI 开发者新闻（2 月 4 日）。
- **02-11** [3rd Installment of “Ray Tracing Gems Now Available For Free](https://developer.nvidia.com/blog/3rd-installment-of-ray-tracing-gems-now-available-for-free/) — 《Ray Tracing Gems》第三部分免费下载。
- **02-11** [Fabula AI Develops A New Algorithm to Stop Fake News](https://developer.nvidia.com/blog/fabula-ai-develops-a-new-algorithm-to-stop-fake-news/) — 伦敦初创 Fabula AI 用图深度学习识别假新闻传播模式。
- **02-11** [NVIDIA announces Nsight Systems 2019.1](https://developer.nvidia.com/blog/nvidia-announces-nsight-systems-2019-1/) — Nsight Systems 2019.1 发布。
- **02-12** [AI Finds Smoking Affects the Biological Clock](https://developer.nvidia.com/blog/ai-finds-smoking-affects-the-biological-clock/) — AI 发现吸烟会加速生物钟老化。
- **02-12** [AI Study Predicts Alzheimer’s Six Years Before Diagnosis](https://developer.nvidia.com/blog/ai-study-predicts-alzheimers-six-years-before-diagnosis/) — 研究用深度学习分析 PET 脑影像，提前 6 年预测阿尔茨海默病。
- **02-13** [An Introduction to the NVIDIA Optical Flow SDK](https://developer.nvidia.com/blog/an-introduction-to-the-nvidia-optical-flow-sdk/) — Optical Flow SDK 入门：利用 Turing 硬件计算图像间光流。
- **02-13** [Top 5 Reasons to Attend GTC](https://developer.nvidia.com/blog/top-5-reasons-to-attend-gtc/) — 参加 GTC 的五大理由。
- **02-13** [Turing H.264 Video Encoding Speed and Quality](https://developer.nvidia.com/blog/turing-h264-video-encoding-speed-and-quality/) — Turing 的 H.264 硬件编码速度与画质评测。
- **02-14** [Top 5 Healthcare and Medical Research GTC Sessions](https://developer.nvidia.com/blog/top-5-healthcare-medical-research-gtc-sessions/) — GTC 2019 医疗与医学研究五大推荐会议。
- **02-15** [Fourth Installment of “Ray Tracing Gems Now Available For Free](https://developer.nvidia.com/blog/fourth-installment-of-ray-tracing-gems-now-available-for-free/) — 《Ray Tracing Gems》第四部分免费下载。
- **02-15** [Top 5 AI Stories of the Week](https://developer.nvidia.com/blog/top-5-ai-stories-of-the-week/) — 每周五大 AI 开发者新闻。
- **02-15** [Top 5 Deep Learning & Research Sessions at GTC 2019](https://developer.nvidia.com/blog/top-5-deep-learning-research-sessions-at-gtc-2019/) — GTC 2019 深度学习与研究五大推荐会议。
- **02-15** [Top 5 Public Sector Sessions at GTC 2019](https://developer.nvidia.com/blog/top-5-public-sector-sessions-at-gtc-2019/) — GTC 2019 公共部门五大推荐会议。
- **02-15** [Unleash the Power of Turing with NVIDIA Driver 418](https://developer.nvidia.com/blog/unleash-the-power-of-turing-with-nvidia-driver-418/) — 418 版驱动解锁 Turing 新功能，SDK 通过驱动暴露硬件能力。
- **02-19** [Denoising and Filtering: Part V of Ray Tracing Gems](https://developer.nvidia.com/blog/denoising-and-filtering-part-v-of-ray-tracing-gems/) — 《Ray Tracing Gems》第五部分：降噪与滤波。
- **02-19** [NVIDIA Jetson AGX Xavier Powers Lockheed Martin and Drone Racing League AI Challenge](https://developer.nvidia.com/blog/nvidia-jetson-agx-xavier-powers-ai-challenge/) — 洛克希德·马丁与无人机竞速联盟举办 200 万美元自主无人机竞赛，采用 Jetson AGX Xavier。
- **02-20** [5 Cool Automotive Sessions at GTC 2019](https://developer.nvidia.com/blog/top-5-automotive-sessions-at-gtc-2019/) — GTC 2019 五个汽车领域推荐会议。
- **02-21** [GTC 2019 Silicon Valley Preview: CUDA Talks and Sessions](https://developer.nvidia.com/blog/gtc-2019-silicon-valley-preview-cuda/) — GTC 2019 预告：CUDA 演讲与会议。
- **02-21** [New PGI Release Supports V100 Tensor Cores, Full C++ 17 Language, OpenACC printf()](https://developer.nvidia.com/blog/new-pgi-release-supports-v100-tensor-cores-full-c-17-language-openacc-printf/) — 新版 PGI 支持 V100 Tensor Core、完整 C++17 和 OpenACC printf()。
- **02-21** [Optimizing End-to-End Memory Networks Using SigOpt and GPUs](https://developer.nvidia.com/blog/optimizing-end-to-end-memory-networks-using-sigopt-gpus/) — 用 SigOpt 和 GPU 优化端到端记忆网络的超参数。
- **02-22** [AI Algorithm for Autonomous Machines Can Predict Human Movement](https://developer.nvidia.com/blog/ai-algorithm-for-autonomous-machines-can-predict-human-movement/) — 预测人体运动的 AI 算法，用于自主机器的视觉系统。
- **02-22** [AI Helps Save Bees](https://developer.nvidia.com/blog/ai-helps-save-bees/) — 用 AI 监测蜂箱中的寄生螨，帮助拯救蜜蜂。
- **02-22** [Hybrid Approaches and Systems: Part VI of Ray Tracing Gems](https://developer.nvidia.com/blog/hybrid-approaches-and-systems-part-vi-of-ray-tracing-gems/) — 《Ray Tracing Gems》第六部分：混合方法与系统。
- **02-22** [Top 5 AI Stories of the Week: 2/18](https://developer.nvidia.com/blog/top-5-ai-stories-of-the-week-2-18/) — 每周五大 AI 开发者新闻（2 月 18 日）。
- **02-22** [Top 5 Higher Education Sessions at GTC 2019](https://developer.nvidia.com/blog/top-5-higher-education-sessions-at-gtc-2019/) — GTC 2019 高等教育五大推荐会议。
- **02-22** [Using AI To Stop Child Trafficking](https://developer.nvidia.com/blog/using-ai-to-stop-child-trafficking/) — 用 AI 打击儿童拐卖。
- **02-25** [cuDNN 7.5 Now Available](https://developer.nvidia.com/blog/cudnn-7-5-now-available/) — cuDNN 7.5 发布。
- **02-25** [Global Illumination: Part VII of Ray Tracing Gems](https://developer.nvidia.com/blog/global-illumination-part-vii-of-ray-tracing-gems/) — 《Ray Tracing Gems》第七部分（最终篇）：全局光照。
- **02-25** [Make Sense of the Universe with Rapids.ai](https://developer.nvidia.com/blog/make-sense-universe-rapids-ai/) — 用 RAPIDS 加速天文源分类。
- **02-27** [CUDA 10.1 Now Available](https://developer.nvidia.com/blog/cuda-10-1-now-available/) — CUDA 10.1 发布：新的轻量 GEMM 库 cuBLASLt 等。

## 3 月（57 篇）

- **03-01** [Making GPU I/O Scream on Platforms of Today and Tomorrow](https://developer.nvidia.com/blog/making-gpu-i-o-scream-on-platforms-of-today-and-tomorrow/) — GTC 将展示 GPU 直连存储（GPUDirect Storage）概念验证，让 GPU I/O 跑满带宽。
- **03-01** [Top 5 AI Stories of the Week: 3/1](https://developer.nvidia.com/blog/top-5-ai-stories-of-the-week-3-1/) — 每周五大 AI 开发者新闻（3 月 1 日）：预测地震、解读鼠类叫声等。
- **03-06** [GPU-Based Design to Achieve 100µs Scheduling for 5G NR](https://developer.nvidia.com/blog/gpu-based-100-%c2%b5s-schedulingr-5g-nr/) — 基于 GPU 的 5G NR 调度器设计，实现 100 微秒级调度。
- **03-06** [Nsight Visual Studio Edition 2019.1 Released](https://developer.nvidia.com/blog/nsight-visual-studio-edition-2019-1-released/) — Nsight Visual Studio Edition 2019.1 发布。
- **03-06** [NVIDIA Nsight Compute 2019.1 is now available](https://developer.nvidia.com/blog/nvidia-nsight-compute-2019-1-is-now-available/) — Nsight Compute 2019.1 发布。
- **03-08** [DXR Training: A Conversation with Chris Wyman, Principal Research Scientist at NVIDIA](https://developer.nvidia.com/blog/dxr-training-a-conversation-with-chris-wyman-principal-research-scientist-at-nvidia/) — DXR 培训预告：访谈 NVIDIA 首席研究科学家 Chris Wyman。
- **03-08** [GTC 2019 Silicon Valley Preview: CUDA Training and Posters](https://developer.nvidia.com/blog/gtc-2019-silicon-valley-preview-cuda-training-and-posters/) — GTC 2019 预告：CUDA 培训与海报。
- **03-08** [Production Deep Learning Inference with TensorRT Inference Server](https://developer.nvidia.com/blog/production-deep-learning-inference-with-tensorrt-inference-server/) — 用 TensorRT 推理服务器做生产级深度学习推理（视频）。
- **03-08** [Three Things You Need to Know About Nsight Systems](https://developer.nvidia.com/blog/three-things-you-need-to-know-about-nsight-systems/) — Nsight Systems 你需要知道的三件事（视频）。
- **03-08** [Top 5 Deep Learning Sessions at GTC](https://developer.nvidia.com/blog/top-5-deep-learning-sessions-at-gtc/) — GTC 五大深度学习推荐会议。
- **03-11** [NVIDIA Clara Platform: Augmenting Radiology with AI](https://developer.nvidia.com/blog/nvidia-clara-platform-augmenting-radiology-with-ai/) — Clara 平台用 AI 增强放射科工作（视频）。
- **03-11** [NVIDIA to Acquire Mellanox](https://developer.nvidia.com/blog/nvidia-to-acquire-mellanox/) — NVIDIA 宣布收购 Mellanox。
- **03-11** [ZeroLight Improves Automotive Product Visualisation Quality and Performance with VRS](https://developer.nvidia.com/blog/zerolight-improves-automotive-product-visualisation-quality-and-performance-with-vrs/) — ZeroLight 用可变速率着色提升汽车可视化的画质与性能。
- **03-12** [DXR Training: A Conversation with Adam Marrs, Sr. Graphics Engineer at NVIDIA](https://developer.nvidia.com/blog/dxr-training-a-conversation-with-adam-marrs-senior-graphics-engineer-at-nvidia/) — DXR 培训预告：访谈高级图形工程师 Adam Marrs。
- **03-12** [Integrating Ray Tracing Into an Existing Engine: Three Things You Need to Know](https://developer.nvidia.com/blog/integrating-ray-tracing-into-an-existing-engine-three-things-you-need-to-know/) — 把光线追踪集成到现有引擎：你需要知道的三件事（视频）。
- **03-13** [AI Robotics System Can Recognize Objects from Touch](https://developer.nvidia.com/blog/ai-robotics-system-can-recognize-objects-from-touch/) — 伯克利让机器人通过触觉识别物体。
- **03-13** [Mesh Shading: Three Things You Need to Know](https://developer.nvidia.com/blog/mesh-shading-three-things-you-need-to-know/) — 网格着色：你需要知道的三件事（视频）。
- **03-13** [Speeding Up Semantic Segmentation Using MATLAB Container from NVIDIA NGC](https://developer.nvidia.com/blog/speeding-up-semantic-segmentation-matlab-nvidia-ngc/) — 用 NGC 上的 MATLAB 容器加速语义分割训练。
- **03-14** [GIPHY Releases an Open Source AI Celebrity Detector](https://developer.nvidia.com/blog/giphy-releases-an-open-source-ai-celebrity-detector/) — GIPHY 开源 AI 名人识别器。
- **03-14** [New AI Courses in Data Science, IVA, and Robotics at GTC 2019](https://developer.nvidia.com/blog/new-ai-courses-in-data-science-iva-and-robotics-at-gtc-2019/) — GTC 2019 上 DLI 推出数据科学、智能视频分析和机器人新课程。
- **03-14** [Nsight Graphics: The Three Things you Need to Know](https://developer.nvidia.com/blog/nsight-graphics-the-three-things-you-need-to-know/) — Nsight Graphics：你需要知道的三件事（视频）。
- **03-15** [GTC 2019: Named a Top Conference for Women in AI](https://developer.nvidia.com/blog/gtc-2019-named-a-top-conference-for-women-in-ai/) — GTC 2019 入选女性 AI 从业者推荐会议。
- **03-15** [Top 5 AI Stories of the Week: 3/15](https://developer.nvidia.com/blog/top-5-ai-stories-of-the-week-3-15/) — 每周五大 AI 开发者新闻（3 月 15 日）。
- **03-16** [DLSS: Three Things you Need to Know](https://developer.nvidia.com/blog/dlss-three-things-you-need-to-know/) — DLSS：你需要知道的三件事（视频）。
- **03-18** [Use Automatic Mixed Precision on Tensor Cores in Frameworks Today](https://developer.nvidia.com/blog/automatic-mixed-precision-the-turbo-charging-feature-for-faster-ai/) — TensorFlow、PyTorch、MXNet 原生支持自动混合精度（AMP），一行代码用上 Tensor Core。
- **03-18** [DXR Spotlight contest](https://developer.nvidia.com/blog/dxr-spotlight-contest/) — DXR Spotlight 竞赛：用虚幻 4.22 制作光追技术演示。
- **03-18** [GPU Inference Momentum Continues to Build](https://developer.nvidia.com/blog/gpu-inference-momentum-continues-to-build/) — GPU 推理势头持续：越来越多企业在 GPU 上部署 AI 推理。
- **03-18** [Jetson Nano Brings AI Computing to Everyone](https://developer.nvidia.com/blog/jetson-nano-ai-computing/) — Jetson Nano 发布：99 美元的 AI 计算机，让所有人都能做 AI。
- **03-18** [Join the GeForce NOW Cloud Gaming Open Platform](https://developer.nvidia.com/blog/join-the-geforce-now-cloud-gaming-open-platform/) — GeForce NOW 云游戏开放平台邀请合作伙伴。
- **03-18** [Microsoft Advancing AI-Powered Cloud Speech Using GPU Inference](https://developer.nvidia.com/blog/microsoft-advancing-ai-powered-cloud-speech-using-gpu-inference/) — 微软用 GPU 推理实现实时云端语音推荐。
- **03-18** [NVIDIA Accelerates Real Time Speech to Text Transcription 3500x with Kaldi](https://developer.nvidia.com/blog/nvidia-accelerates-speech-text-transcription-3500x-kaldi/) — NVIDIA 让 Kaldi 语音转写在 GPU 上提速 3500 倍。
- **03-18** [NVIDIA Announces CUDA-X AI SDK](https://developer.nvidia.com/blog/nvidia-announces-cuda-x-ai-sdk/) — GTC 发布 CUDA-X AI：NVIDIA GPU 加速库合集。
- **03-18** [﻿NVIDIA Announces Jetson Nano: NVIDIA CUDA-X AI Computer That Runs All AI Models](https://developer.nvidia.com/blog/nvidia-announces-jetson-nano/) — Jetson Nano 发布公告：能运行所有 AI 模型的 CUDA-X AI 计算机。
- **03-18** [Automatic Mixed Precision for NVIDIA Tensor Core Architecture in TensorFlow](https://developer.nvidia.com/blog/nvidia-automatic-mixed-precision-tensorflow/) — TensorFlow 中的自动混合精度详解。
- **03-18** [NVIDIA Clara Train Annotation Will be integrated into MITK](https://developer.nvidia.com/blog/nvidia-clara-train-annotation-will-be-integrated-into-mitk/) — Clara Train 标注功能将集成到开源医学影像工具 MITK。
- **03-18** [NVIDIA Makes BERT Fly](https://developer.nvidia.com/blog/nvidia-makes-bert-fly/) — NVIDIA 的 BERT 训练脚本在 GitHub 和 NGC 发布。
- **03-18** [Using the RAPIDS VM Image for Google Cloud Platform](https://developer.nvidia.com/blog/rapids-vm-image-google-cloud-platform/) — 在 Google Cloud 上使用 RAPIDS 虚拟机镜像。
- **03-18** [Speed Up New models with TensorRT Updates](https://developer.nvidia.com/blog/speed-up-new-models-with-tensorrt-updates/) — TensorRT 5.1 发布：新增 20 多个算子，加速新模型。
- **03-18** [Three Things You Need to Know About Ray Tracing in Vulkan](https://developer.nvidia.com/blog/three-things-you-need-to-know-about-ray-tracing-in-vulkan/) — Vulkan 光线追踪：你需要知道的三件事（视频）。
- **03-18** [Pruning Models with NVIDIA Transfer Learning Toolkit](https://developer.nvidia.com/blog/transfer-learning-toolkit-pruning-intelligent-video-analytics/) — 用迁移学习工具包对模型剪枝，在不掉精度下提速。
- **03-19** [Introducing the Redesigned DRIVE Developer Program](https://developer.nvidia.com/blog/introducing-the-redesigned-drive-developer-program/) — 重新设计的 DRIVE 开发者计划上线。
- **03-19** [NVIDIA WaveWorks 2.0 Debuts in Grapeshot Games’ ATLAS](https://developer.nvidia.com/blog/nvidia-waveworks-2-0-debuts-in-grapeshot-games-atlas/) — WaveWorks 2.0 海洋模拟在 Grapeshot 的《ATLAS》中亮相。
- **03-19** [Ray Tracing From the 1980’s to Today An Interview with Morgan McGuire, NVIDIA](https://developer.nvidia.com/blog/ray-tracing-from-the-1980s-to-today-an-interview-with-morgan-mcguire-nvidia/) — 访谈 Morgan McGuire：从 1980 年代到今天的光线追踪历史。
- **03-19** [Ray Tracing Integration in Substance](https://developer.nvidia.com/blog/ray-tracing-integration-in-substance/) — Substance 团队谈光线追踪集成。
- **03-19** [Three Things You Need to Know About WaveWorks 2.0](https://developer.nvidia.com/blog/three-things-you-need-to-know-about-wave-works-2-0/) — WaveWorks 2.0：你需要知道的三件事（视频）。
- **03-20** [A Conversation with Epic: Ray tracing in Unreal Engine 4.22 and beyond](https://developer.nvidia.com/blog/a-conversation-with-epic-ray-tracing-in-unreal-engine-4-22-and-beyond/) — 与 Epic 对话：虚幻 4.22 及以后的光线追踪。
- **03-20** [Ignacio Llamas Interview: Unearthing Ray Tracing](https://developer.nvidia.com/blog/ignacio-llamas-interview-unearthing-ray-tracing/) — 访谈 Ignacio Llamas：实时光线追踪如何问世。
- **03-20** [NVIDIA Announces Nsight Graphics 2019.2](https://developer.nvidia.com/blog/nvidia-announces-nsight-graphics-2019-2/) — Nsight Graphics 2019.2 发布，大幅增强 DXR 调试能力。
- **03-20** [RTX Backstage: 10 Questions for Nixxes About the Awesome PC Tech in Shadow of the Tomb Raider](https://developer.nvidia.com/blog/rtx-backstage-10-questions-for-nixxes-about-the-awesome-pc-tech-in-shadow-of-the-tomb-raider/) — 《古墓丽影：暗影》PC 版技术访谈（Nixxes 十问）。
- **03-20** [Tips and Tricks: Ray Tracing Best Practices](https://developer.nvidia.com/blog/rtx-best-practices/) — 光线追踪最佳实践：加速结构、着色器、内存管理等建议。
- **03-20** [Interview with the Team Behind Metro Exodus](https://developer.nvidia.com/blog/the-team-behind-metro-exodus/) — 《地铁：离去》开发团队 4A 访谈。
- **03-20** [What’s New in NVIDIA VKRay](https://developer.nvidia.com/blog/whats-new-in-nvidia-vkray/) — VKRay 新功能：三个 Vulkan 光追扩展。
- **03-21** [Postmates Presents New NVIDIA Jetson AGX Xavier Equipped Delivery Robot at GTC](https://developer.nvidia.com/blog/postmates-unveils-new-nvidia-jetson-agx-xavier-equipped-delivery-robot/) — Postmates 在 GTC 展示基于 Jetson AGX Xavier 的配送机器人。
- **03-22** [VRWorks Audio Dials up the Immersion with RTX Acceleration](https://developer.nvidia.com/blog/vrworks-audio-dials-up-the-immersion-with-rtx-acceleration/) — VRWorks Audio 2.0 借助 RTX 加速，提供更真实的物理声学。
- **03-26** [AI Helps NBA Players Dance on the Jumbotron](https://developer.nvidia.com/blog/ai-helps-nba-players-dance-on-the-jumbotron/) — 达拉斯小牛队用深度学习让球迷在大屏上“跳舞”。
- **03-27** [AWS Optimizes TensorFlow on NVIDIA Tensor Core GPUs](https://developer.nvidia.com/blog/aws-optimizes-tensorflow-on-nvidia-tensor-core-gpus/) — AWS 发布为 Tensor Core 优化的 TensorFlow 深度学习 AMI。
- **03-28** [Google’s Tossingbot Can Toss Over 500 Objects Per Hour Into Target Locations](https://developer.nvidia.com/blog/googles-tossingbot-can-toss-over-500-objects-per-hour-into-target-locations/) — Google 等开发 TossingBot，每小时能把 500 多件物品扔到目标位置。

## 4 月（39 篇）

- **04-01** [Introduction to Ray Tracing in Unreal Engine 4.22](https://developer.nvidia.com/blog/introduction-ray-tracing-unreal-engine-422/) — 虚幻引擎 4.22 光线追踪入门。
- **04-02** [Real-Time Ray Tracing Has Come to Unreal Engine with the Release of UE4.22](https://developer.nvidia.com/blog/real-time-ray-tracing-has-come-to-unreal-engine-with-the-release-of-ue4-22/) — 虚幻引擎 4.22 正式发布，实时光追进入抢先体验。
- **04-02** [Tensor Core Programming Using CUDA Fortran](https://developer.nvidia.com/blog/tensor-core-programming-using-cuda-fortran/) — 用 CUDA Fortran 编程 Tensor Core。
- **04-04** [Fujitsu Breaks ImageNet Record with V100 Tensor Core GPUs](https://developer.nvidia.com/blog/fujitsu-breaks-imagenet-record-with-v100-tensor-core-gpus/) — 富士通用 V100 在 74.7 秒内完成 ResNet-50 训练，刷新纪录。
- **04-05** [Top 5 AI Stories of the Week: 4/1](https://developer.nvidia.com/blog/top-5-ai-stories-of-the-week-4-1/) — 每周五大 AI 新闻（4 月 1 日）。
- **04-08** [DGX-2 Server Virtualization Leverages NVSwitch for Faster GPU Enabled Virtual Machines](https://developer.nvidia.com/blog/dgx2-server-virtualization-nvswitch-faster-gpu-virtual-machines/) — DGX-2 服务器虚拟化：借助 NVSwitch 让 GPU 虚拟机更快。
- **04-08** [Solving AI Challenges by Playing StarCraft](https://developer.nvidia.com/blog/using-ai-to-solve-collaborative-challenges-by-playing-starcraft/) — 通过《星际争霸》研究 AI 挑战。
- **04-09** [All of NVIDIA’s GDC 19 Slides in One Place](https://developer.nvidia.com/blog/all-of-nvidias-gdc-19-slides-in-one-place/) — NVIDIA 在 GDC 2019 的全部演讲幻灯片汇总。
- **04-09** [NVIDIA TITAN RTX Helps Artist Generate Original Paintings](https://developer.nvidia.com/blog/nvidia-titan-rtx-helps-artist-generate-original-paintings/) — 艺术家用 TITAN RTX 训练 AI 生成原创画作。
- **04-09** [NVIDIA Webinars: Hello AI World and Learn with JetBot](https://developer.nvidia.com/blog/nvidia-webinars-hello-ai-world-and-learn-with-jetbot/) — 网络研讨会：Hello AI World 与 JetBot。
- **04-11** [AI Helps Classify Lung Cancer at the Pathologist Level](https://developer.nvidia.com/blog/ai-helps-classify-lung-cancer-at-the-pathologist-level/) — 达特茅斯用 AI 对肺癌病理分型，达到病理学家水平。
- **04-11** [Gridspace Presents an AI-Based Call Center Agent](https://developer.nvidia.com/blog/gridspace-presents-an-ai-based-call-center-agent/) — Gridspace 展示端到端深度学习呼叫中心坐席。
- **04-12** [Inception Spotlight: Startup Uses AI to Identify Products in Videos](https://developer.nvidia.com/blog/inception-spotlight-startup-uses-ai-to-identify-products-in-videos/) — Inception 聚焦：初创 TheTake 用 AI 识别视频中的商品。
- **04-12** [Speedgate: World’s First Sport Generated by AI](https://developer.nvidia.com/blog/speedgate-worlds-first-sport-generated-by-ai/) — AKQA 用 AI 发明了一项新运动 Speedgate。
- **04-16** [Machine Learning Acceleration in Vulkan with Cooperative Matrices](https://developer.nvidia.com/blog/machine-learning-acceleration-vulkan-cooperative-matrices/) — Vulkan 中用协作矩阵（cooperative matrix）加速机器学习。
- **04-16** [NVIDIA’s Top 5 AI Stories of the Week: 4/8](https://developer.nvidia.com/blog/nvidias-top-5-ai-stories-of-the-week-4-8/) — 每周五大 AI 新闻（4 月 8 日）。
- **04-17** [Georgia Tech, UC Davis, Texas A&M Join NVAIL Program with Focus on Graph Analytics](https://developer.nvidia.com/blog/graph-technology-leaders-combine-forces-to-advance-graph-analytics/) — 佐治亚理工、UC Davis、德州农工加入 NVAIL，聚焦图分析。
- **04-17** [Using VRworks in the Cloud with Pixvana SPIN Studio](https://developer.nvidia.com/blog/using-vrworks-cloud-pixvana-spin-studio/) — Pixvana 云端 VR 流程集成 VRWorks 360 Video SDK。
- **04-18** [Laying the Foundation for Better Object Manipulation in Robotics](https://developer.nvidia.com/blog/laying-the-foundation-for-better-object-manipulation-in-robotics/) — MIT 让机器人更好地揉捏塑形材料。
- **04-18** [NVIDIA Isaac SDK Now Available for Download to Kickstart Robotics Development](https://developer.nvidia.com/blog/nvidia-isaac-sdk-download/) — Isaac SDK 开放下载，加速机器人开发。
- **04-18** [Real-Time Ray Tracing’s Rapid Evolution](https://developer.nvidia.com/blog/real-time-ray-tracings-rapid-evolution/) — 实时光线追踪的快速演进：从《Reflections》星战演示说起。
- **04-19** [AI Accelerates Efforts To Develop Clean Fusion Energy](https://developer.nvidia.com/blog/ai-accelerates-efforts-to-develop-clean-fusion-energy/) — 哈佛、普林斯顿等用 AI 预测核聚变装置中的等离子体破裂。
- **04-19** [AI Helps Predict the Structure of Any Protein](https://developer.nvidia.com/blog/ai-helps-predict-the-structure-of-any-protein/) — 哈佛研究者用深度学习预测蛋白质结构。
- **04-19** [NVIDIA’s Top 5 AI Stories of the Week: 4/15](https://developer.nvidia.com/blog/nvidias-top-5-ai-stories-of-the-week-4-15/) — 每周五大 AI 新闻（4 月 15 日）。
- **04-23** [Capturing Deep Learning Data for Neural Network Training](https://developer.nvidia.com/blog/capturing-deep-learning-data-for-neural-network-training/) — 如何为神经网络训练采集图形数据（摘录 Anjul Patney 文章）。
- **04-23** [NVIDIA announces Nsight Systems 2019.3](https://developer.nvidia.com/blog/nvidia-announces-nsight-systems-2019-3/) — Nsight Systems 2019.3 发布：支持 SQLite 导出、Vulkan GPU 跟踪等。
- **04-23** [NVIDIA Nsight Systems Adds Vulkan Support](https://developer.nvidia.com/blog/nvidia-nsight-systems-adds-vulkan-support/) — Nsight Systems 新增 Vulkan 支持。
- **04-24** [AI Model Can Recommend the Optimal Workout](https://developer.nvidia.com/blog/ai-model-can-recommend-the-optimal-workout/) — UCSD 用 AI 推荐最佳锻炼方案。
- **04-24** [Create, Manage, and Deploy AI-Enhanced Clinical Workflows with Clara Deploy SDK](https://developer.nvidia.com/blog/clara-deploy-sdk/) — Clara Deploy SDK：创建、管理和部署 AI 增强的临床工作流。
- **04-24** [Clemson University to Install An NVIDIA DGX-2](https://developer.nvidia.com/blog/clemson-university-to-install-a-new-nvidia-dgx-2-ai-system/) — 克莱姆森大学将安装 DGX-2。
- **04-25** [AI Research Could Help Improve Alexa’s Speech Recognition Model by 15%](https://developer.nvidia.com/blog/ai-research-could-help-improve-alexas-speech-recognition-model-by-15/) — 约翰霍普金斯与亚马逊的研究可使 Alexa 语音识别模型提升 15%。
- **04-25** [Integrating Dynamic Diffuse Global Illumination (DDGI)](https://developer.nvidia.com/blog/an-engineers-guide-to-integrating-ddgi/) — 集成动态漫反射全局光照（DDGI），解决漏光问题。
- **04-26** [AI Can Interpret and Translate American Sign Language Sentences](https://developer.nvidia.com/blog/ai-can-interpret-and-translate-american-sign-language-sentences/) — 密歇根州立大学用深度学习翻译美国手语句子。
- **04-26** [Fast AI Assisted Annotation and Transfer Learning Powered by the Clara Train SDK](https://developer.nvidia.com/blog/annotation-transfer-learning-clara-train/) — Clara Train SDK 实现快速 AI 辅助标注与迁移学习。
- **04-26** [NVIDIA’s Top 5 AI Stories of the Week: 4/22](https://developer.nvidia.com/blog/nvidias-top-5-ai-stories-of-the-week-4-22/) — 每周五大 AI 新闻（4 月 22 日）。
- **04-26** [OpenAI Releases MuseNet: AI Algorithm Automatically Generates Music](https://developer.nvidia.com/blog/openai-releases-musenet-ai-algorithm-that-can-generate-music/) — OpenAI 发布 MuseNet，自动生成多种风格的音乐。
- **04-29** [Pro Tip: Improved GLSL Syntax for Vulkan DescriptorSet Indexing](https://developer.nvidia.com/blog/improved-glsl-syntax-vulkans-descriptorset-indexing/) — Pro Tip：Vulkan 描述符集索引的改进 GLSL 语法。
- **04-29** [NVIDIA T4 GPUs Now Available on Google Cloud](https://developer.nvidia.com/blog/nvidia-t4-gpus-now-available-on-google-cloud/) — T4 GPU 在 Google Cloud 正式上线。
- **04-29** [Run RAPIDS on Google Colab — For Free](https://developer.nvidia.com/blog/run-rapids-on-google-colab/) — 在 Google Colab 上免费运行 RAPIDS（Colab 升级到 T4）。

## 5 月（37 篇）

- **05-01** [AI Helps Generate Speech From Brain Recordings](https://developer.nvidia.com/blog/ai-helps-generate-speech-from-brain-recordings/) — UCSF 用 AI 从脑部记录生成语音。
- **05-03** [PGI Community Edition 19.4 Now Available](https://developer.nvidia.com/blog/pgi-community-edition-19-4-now-available/) — PGI 社区版 19.4 发布：Tensor Core、C++17、OpenACC 2.6 等。
- **05-06** [Using HashiCorp Nomad to Schedule GPU Workloads](https://developer.nvidia.com/blog/hashicorp-nomad-gpu-scheduling/) — 用 HashiCorp Nomad 调度 GPU 工作负载。
- **05-07** [NVAIL Partners present AI Research at ICLR](https://developer.nvidia.com/blog/nvail-partners-present-ai-research-at-iclr/) — NVAIL 合作伙伴在 ICLR 展示 AI 研究。
- **05-09** [Customizing Nsight Graphics for Vulkan Applications](https://developer.nvidia.com/blog/customizing-nsight-graphics-for-vulkan-applications/) — 为 Vulkan 应用定制 Nsight Graphics。
- **05-09** [GPU Support for AI Workloads in Red Hat OpenShift 4](https://developer.nvidia.com/blog/gpu-support-ai-workloads-openshift4/) — Red Hat OpenShift 4 支持 GPU AI 工作负载。
- **05-09** [Similarity in graphs: Jaccard versus the Overlap Coefficient](https://developer.nvidia.com/blog/similarity-in-graphs-jaccard-versus-the-overlap-coefficient/) — 图相似度：Jaccard 系数与重叠系数对比（cuGraph 系列）。
- **05-09** [TITAN RTX EDU Discount Now Available](https://developer.nvidia.com/blog/titan-rtx-edu-discount-now-available/) — TITAN RTX 面向高校师生 8 折优惠。
- **05-10** [Pearl Raises $11 Million to Develop an AI-Based Dental Analysis Technology](https://developer.nvidia.com/blog/pearl-raises-11-million-to-develop-an-ai-based-dental-analysis-technology/) — 牙科 AI 初创 Pearl 融资 1100 万美元。
- **05-10** [Zillow Launches AI-Powered App That Can Create a 3D Home Tour](https://developer.nvidia.com/blog/zillow-launches-ai-powered-app-that-can-create-a-3d-home-tour/) — Zillow 推出用 AI 生成 3D 看房的 App。
- **05-13** [Job Statistics with NVIDIA Data Center GPU Manager and SLURM](https://developer.nvidia.com/blog/job-statistics-nvidia-data-center-gpu-manager-slurm/) — 结合 DCGM 与 SLURM 统计作业的 GPU 使用情况。
- **05-13** [NVIDIA DGX-2 Helps Accelerates Key Algorithm for Hedge Funds by 6,000x](https://developer.nvidia.com/blog/nvidia-accelerates-key-algorithm-for-hedge-funds-by-6000x/) — DGX-2 把对冲基金回测关键算法加速 6000 倍。
- **05-14** [Global Illumination in Metro Exodus: An Artist’s Point of View](https://developer.nvidia.com/blog/global-illumination-in-metro-exodus/) — 从美术视角看《地铁：离去》中的光追全局光照。
- **05-15** [DRIVE Labs: Helping Cameras See Clearly with AI](https://developer.nvidia.com/blog/drive-labs-helping-cameras-see-clearly-with-ai/) — DRIVE Labs：ClearSightNet 判断摄像头是否被遮挡或看不清。
- **05-16** [High School Student Uses AI to Detect Gravitational Waves](https://developer.nvidia.com/blog/high-school-student-uses-ai-to-detect-gravitational-waves/) — 高中生用 Blue Waters 超算和 AI 探测引力波。
- **05-16** [Working With Ray Traced Water Caustics in DXR](https://developer.nvidia.com/blog/working-with-ray-traced-water-caustics-in-dxr/) — 在 DXR 中实现光追水面焦散。
- **05-17** [Experimental AI Powered Hearing Aid Automatically Amplifies Who You Want to Hear](https://developer.nvidia.com/blog/experimental-ai-powered-hearing-aid-automatically-amplifies-who-you-want-to-hear/) — 哥伦比亚大学的实验性 AI 助听器能自动放大你想听的人的声音。
- **05-17** [Microsoft Announces New Breakthroughs in AI Speech Tasks](https://developer.nvidia.com/blog/microsoft-announces-new-breakthroughs-in-ai-speech-tasks/) — 微软在对话 AI 任务上取得新突破（MT-DNN）。
- **05-20** [NVIDIA Unveils New Reinforcement Learning Research at ICRA 2019](https://developer.nvidia.com/blog/nvidia-research-at-icra-2019/) — NVIDIA 西雅图机器人实验室在 ICRA 2019 发布强化学习研究。
- **05-21** [Understanding the Need for Adaptive Temporal Antialiasing (ATAA)](https://developer.nvidia.com/blog/understanding-the-need-for-adaptive-temporal-antialiasing/) — 为什么需要自适应时间抗锯齿（ATAA）。
- **05-21** [Upgrade to the newest versions of NVIDIA CUDA-X libraries](https://developer.nvidia.com/blog/upgrade-to-the-newest-versions-of-nvidia-cuda-x-ai-libraries/) — CUDA-X 库新版一览：cuDNN、CUDA、TensorRT、DALI、Nsight Compute。
- **05-22** [Microsoft Leverages the Power of NVIDIA GPUs to Enhance Speech Recognition Algorithms](https://developer.nvidia.com/blog/microsoft-enhances-sra-tts-algorithms/) — 微软用 GPU 增强语音合成与识别算法。
- **05-22** [NVAIL Partners Present Robotics Research at ICRA 2019](https://developer.nvidia.com/blog/nvail-partners-present-robotics-research-at-icra-2019/) — NVAIL 合作伙伴在 ICRA 2019 展示机器人研究。
- **05-28** [From Rasterization to Full Real-Time Path Tracing: The Evolution of Graphical Rendering Techniques](https://developer.nvidia.com/blog/from-rasterization-to-full-real-time-path-tracing/) — 从光栅化到实时路径追踪：游戏渲染技术的演进。
- **05-28** [GauGAN Debuts at the Ars Electronica Center in Europe](https://developer.nvidia.com/blog/gaugan-debuts-at-the-ars-electronica-center-in-europe/) — GauGAN 在奥地利电子艺术中心展出。
- **05-28** [NVIDIA Announces Nsight Graphics 2019.3](https://developer.nvidia.com/blog/nvidia-announces-nsight-graphics-2019-3/) — Nsight Graphics 2019.3 发布，GPU Trace 新增分析模式。
- **05-28** [Video Series: Path Tracing for Quake II in Two Months](https://developer.nvidia.com/blog/path-tracing-quake-ii/) — 视频系列：两个月做出路径追踪版《雷神之锤 II》。
- **05-28** [Point Cloud Processing with NVIDIA DriveWorks SDK](https://developer.nvidia.com/blog/point-cloud-processing-nvidia-driveworks-sdk/) — 用 DriveWorks SDK 处理点云。
- **05-28** [Using PhysX for Vehicle Simulations in Games](https://developer.nvidia.com/blog/using-physx-for-vehicle-simulations-in-games/) — PhysX 4.1 用于车辆仿真，并用于自动驾驶训练。
- **05-28** [Easy VRS Integration with Eye Tracking](https://developer.nvidia.com/blog/vrs-wrapper/) — 结合眼动追踪轻松集成 VRS（注视点渲染）。
- **05-29** [Google’s AI Can Fill In the Missing Frames in a Video Sequence](https://developer.nvidia.com/blog/googles-ai-can-fill-in-the-missing-frames-in-a-video-sequence/) — Google 的 3D 卷积网络仅凭首尾帧补全视频中间帧。
- **05-29** [Inception Spotlight: DeepZen Uses AI to Generate Speech for Audiobooks](https://developer.nvidia.com/blog/inception-spotlight-deepzen-uses-ai-to-generate-speech-for-audiobooks/) — Inception 聚焦：DeepZen 用 AI 为有声书生成语音。
- **05-29** [RAPIDS: The Rise of Notebooks Extended](https://developer.nvidia.com/blog/rapids-the-rise-of-notebooks-extended/) — RAPIDS 文档更新与 Notebooks 扩展。
- **05-30** [AI Helps Generate Interactive Demo of Salvador Dali](https://developer.nvidia.com/blog/ai-helps-generate-interactive-demo-of-salvador-dali/) — 达利博物馆用 AI 生成可与观众互动的“达利”。
- **05-30** [AI Detects a New Class of Mutations Surrounding Autism](https://developer.nvidia.com/blog/detecting-a-new-class-of-mutations-behind-autism-with-ai/) — 普林斯顿团队用深度学习发现与自闭症相关的新一类突变。
- **05-31** [Amazon Improves Speech Emotion Detection with Adversarial Training Using NVIDIA GPUs](https://developer.nvidia.com/blog/amazon-improves-speech-emotion-detection-with-adversarial-training-on-nvidia-gpus/) — 亚马逊 Alexa 团队用对抗训练改进语音情绪识别。
- **05-31** [DRIVE Software 9.0 Now Available for Download](https://developer.nvidia.com/blog/drive-software-9-0-now-available-for-download/) — DRIVE Software 9.0 开放下载。

## 6 月（38 篇）

- **06-03** [RTX Global Illumination Part I](https://developer.nvidia.com/blog/rtx-global-illumination-part-i/) — RTX 全局光照（RTX GI）第一部分。
- **06-04** [Developer Spotlight: Enabling the SKA Radio Telescope to Explore the Universe](https://developer.nvidia.com/blog/developer-spotlight-enabling-the-ska-radio-telescope-to-explore-the-universe/) — 开发者聚焦：GPU 助力平方公里阵列射电望远镜（SKA）。
- **06-04** [NVIDIA and Red Hat: Simplifying NVIDIA GPU Driver Deployment on Red Hat Enterprise Linux](https://developer.nvidia.com/blog/nvidia-and-red-hat-simplifying-nvidia-gpu-driver-deployment-on-red-hat-enterprise-linux/) — NVIDIA 与红帽简化 RHEL 上的 GPU 驱动部署。
- **06-04** [Volkswagen Accelerates Aerodynamics Concept Design with NVIDIA V100 GPUs on AWS](https://developer.nvidia.com/blog/volkswagen-accelerates-aerodynamics-concept-design-with-nvidia-v100-gpus-on-aws/) — 大众在 AWS 上用 V100 加速空气动力学概念设计。
- **06-04** [What is Limiting Your Rendering Performance? Using ‘Nsight Graphics: GPU Trace’ and the Peak-Performance-Percentage Method](https://developer.nvidia.com/blog/what-is-limiting-your-rendering-performance/) — 用 Nsight Graphics GPU Trace 和峰值性能百分比方法找出渲染瓶颈。
- **06-06** [DRIVE Labs: Tracking Objects With Surround Camera Vision](https://developer.nvidia.com/blog/drive-labs-tracking-objects-with-surround-camera-vision/) — DRIVE Labs：用环视摄像头追踪物体。
- **06-06** [Tips and Tricks: Vulkan Dos and Don’ts](https://developer.nvidia.com/blog/vulkan-dos-donts/) — Vulkan 开发的该做与不该做（2025 年更新）。
- **06-10** [Tips for Optimizing GPU Performance Using Tensor Cores](https://developer.nvidia.com/blog/optimizing-gpu-performance-tensor-cores/) — 用 Tensor Core 优化 GPU 性能的技巧（维度对齐等）。
- **06-10** [PyTorch Releases PyTorch Hub, Includes NVIDIA Tacotron2 and WaveGlow Models](https://developer.nvidia.com/blog/pytorch-releases-pytorch-hub/) — PyTorch Hub 发布，收录 NVIDIA 的 Tacotron2 和 WaveGlow。
- **06-10** [Real Time Path-Tracing and Denoising in Quake II RTX](https://developer.nvidia.com/blog/real-time-path-tracing-and-denoising-in-quake-ii-rtx/) — 《雷神之锤 II RTX》中的实时路径追踪与降噪（源自 Q2VKPT 项目）。
- **06-11** [GPUDirect RDMA on NVIDIA Jetson AGX Xavier](https://developer.nvidia.com/blog/gpudirect-rdma-nvidia-jetson-agx-xavier/) — 在 Jetson AGX Xavier 上使用 GPUDirect RDMA。
- **06-11** [NVIDIA Research at CVPR 2019](https://developer.nvidia.com/blog/nvidia-research-at-cvpr-2019/) — NVIDIA 研究团队在 CVPR 2019 的 20 篇论文。
- **06-12** [Catching up with Unreal Engine about the Unreal E3 Awards 2019](https://developer.nvidia.com/blog/catching-up-with-unreal-engine-about-the-unreal-e3-awards-2019/) — 虚幻引擎 E3 2019 大奖访谈。
- **06-13** [NVIDIA VULKAN Top 3: JUNE 2019](https://developer.nvidia.com/blog/nvidia-vulkan-top-3-june-2019/) — Vulkan 月度三大新闻（2019 年 6 月）。
- **06-14** [Zero to Data Science: Making Data Science Teams Productive with Kubernetes and RAPIDS](https://developer.nvidia.com/blog/making-data-science-teams-productive-kubernetes-rapids/) — 用 Kubernetes 和 RAPIDS 提升数据科学团队效率。
- **06-17** [Automating Downloads with NGC Container Replicator, Ready-to-Run on Singularity](https://developer.nvidia.com/blog/automating-downloads-ngc-container-replicator/) — 用 NGC 容器复制器自动下载容器，可直接在 Singularity 上运行。
- **06-17** [NVIDIA DGX SuperPOD Delivers World Record Supercomputing to Any Enterprise](https://developer.nvidia.com/blog/dgx-superpod-world-record-supercomputing-enterprise/) — DGX SuperPOD 发布：让企业也能拥有创纪录的超算。
- **06-17** [NVIDIA Announces CUDA-X HPC](https://developer.nvidia.com/blog/nvidia-announces-cuda-x-hpc/) — NVIDIA 发布 CUDA-X HPC。
- **06-17** [NVIDIA open sources parsers and plugins in TensorRT](https://developer.nvidia.com/blog/nvidia-open-sources-parsers-and-plugins-in-tensorrt/) — NVIDIA 开源 TensorRT 的解析器和插件。
- **06-17** [NVIDIA Research Released at CVPR Helps Developers Create Better Visual Datasets](https://developer.nvidia.com/blog/nvidia-research-released-at-cvpr-helps-developers-create-better-visual-datasets/) — NVIDIA 研究团队在 CVPR 发布 STEAL，自动修正训练数据中的物体边界标注。
- **06-17** [NVIDIA Researchers Present Pixel Adaptive Convolutional Neural Networks at CVPR 2019](https://developer.nvidia.com/blog/nvidia-researchers-present-pixel-adaptive-convolutional-neural-networks-at-cvpr-2019/) — NVIDIA 与麻省大学提出像素自适应卷积网络。
- **06-17** [Ray Tracing in 4A’s Metro Exodus and Remedy’s Control](https://developer.nvidia.com/blog/ray-tracing-in-4as-metro-exodus-and-remedys-control/) — GDC 2019 分享：《地铁：离去》和《控制》中的光线追踪。
- **06-18** [Combating Adversarial Attacks with a Barrage of Random Transforms (BaRT)](https://developer.nvidia.com/blog/combating-adversarial-attacks-barrage-random-transforms/) — 用一连串随机图像变换（BaRT）抵御对抗攻击。
- **06-18** [Pix2PixHD Is Now Available as Open Source on NGC](https://developer.nvidia.com/blog/pix2pixhd-is-now-available-as-open-source-on-ngc/) — pix2pixHD 高分辨率图像合成代码在 NGC 开源。
- **06-19** [Creating an Object Detection Pipeline for GPUs](https://developer.nvidia.com/blog/object-detection-pipeline-gpus/) — 为 GPU 构建端到端目标检测流水线（retinanet-examples）。
- **06-19** [Using Mesh Shading to Optimize Your Rasterization Pipeline](https://developer.nvidia.com/blog/using-mesh-shading-to-optimize-your-rasterization-pipeline/) — GDC 2019 分享：用网格着色优化光栅化管线。
- **06-20** [Object Detection and Lane Segmentation Using Multiple Accelerators with DRIVE AGX](https://developer.nvidia.com/blog/drive-agx-accelerators-object-detection/) — 在 DRIVE AGX 上用 GPU 和 DLA 等多个加速器同时运行目标检测与车道分割。
- **06-20** [NVIDIA NVAIL Partners Present their Research at CVPR 2019](https://developer.nvidia.com/blog/nvidia-nvail-partners-present-their-research-at-cvpr-2019/) — NVAIL 合作伙伴在 CVPR 2019 展示研究。
- **06-21** [The Peak-Performance-Percentage Analysis Method for Optimizing Any GPU Workload](https://developer.nvidia.com/blog/the-peak-performance-analysis-method-for-optimizing-any-gpu-workload/) — 峰值性能百分比分析法：优化任意 GPU 负载的系统方法。
- **06-24** [Generating Character Animations from Speech with AI](https://developer.nvidia.com/blog/generating-character-animations-from-speech-with-ai/) — 马普智能系统所从语音生成角色身体动画。
- **06-26** [AI Model Can Generate Images from Natural Language Descriptions](https://developer.nvidia.com/blog/ai-model-can-generate-images-from-natural-language-descriptions/) — IBM 与弗吉尼亚大学的模型根据自然语言描述逐步生成图像。
- **06-26** [Annotate, Build, and Adapt Models for Medical Imaging with the Clara Train SDK](https://developer.nvidia.com/blog/annotate-adapt-model-medical-imaging-clara-train-sdk/) — 用 Clara Train SDK 为医学影像标注、构建和适配模型。
- **06-26** [Bias Variance Decompositions using XGBoost](https://developer.nvidia.com/blog/bias-variance-decompositions-using-xgboost/) — 用 XGBoost 演示偏差-方差分解。
- **06-26** [NVIDIA Clara Train SDK Now Available](https://developer.nvidia.com/blog/nvidia-clara-train-sdk-now-available/) — Clara Train SDK 正式发布。
- **06-26** [Object Detection on GPUs in 10 Minutes](https://developer.nvidia.com/blog/object-detection-gpus-10-minutes/) — 10 分钟在 GPU 上跑通目标检测。
- **06-26** [Optimizing XGBoost and Random Forest Machine Learning Approaches on NVIDIA GPUs](https://developer.nvidia.com/blog/optimizing-xgboost-and-random-forest-machine-learning-approaches-on-nvidia-gpus/) — 在 GPU 上优化 XGBoost 与随机森林（XGBoost GPU 算法作者讲解）。
- **06-28** [New GAN Can Lipread and Synthesize Speech](https://developer.nvidia.com/blog/new-gan-can-lipread-and-synthesize-speech/) — 三星与帝国理工的 GAN 通过读唇合成语音。
- **06-30** [First Deep Learning-Based 3D Simulation of the Universe](https://developer.nvidia.com/blog/researchers-develop-the-first-deep-learning-based-3d-simulation-of-the-universe/) — 研究者首次用深度学习做宇宙 3D 模拟，速度远超传统方法。

## 7 月（26 篇）

- **07-01** [Top 5 AI Speech Applications Using NVIDIA’s GPUs for Inference](https://developer.nvidia.com/blog/top-5-ai-speech-applications-using-nvidias-gpus-for-inference/) — 用 NVIDIA GPU 做推理的五大 AI 语音应用。
- **07-02** [Case Study: ResNet50 with DALI](https://developer.nvidia.com/blog/case-study-resnet50-dali/) — 案例：用 DALI 解决 ResNet-50 训练中的 CPU 数据预处理瓶颈。
- **07-02** [Clara Genomics Analysis SDK goes open source](https://developer.nvidia.com/blog/clara-genomics-analysis-sdk-goes-open-source/) — Clara Genomics Analysis SDK 开源，用于生物序列分析。
- **07-08** [Build, Manage, and Deploy AI-enhanced Clinical Workflows with Clara Deploy SDK](https://developer.nvidia.com/blog/build-manage-and-deploy-ai-enhanced-clinical-workflows-with-clara-deploy-sdk/) — Clara Deploy SDK：构建、管理和部署 AI 增强的临床工作流。
- **07-09** [Get Started with AI on the NVIDIA Jetson Nano DLI Course](https://developer.nvidia.com/blog/get-started-with-ai-on-the-nvidia-jetson-nano-dli-course/) — DLI 课程：用 Jetson Nano 入门 AI。
- **07-10** [NVIDIA Boosts AI Performance in MLPerf v0.6](https://developer.nvidia.com/blog/nvidia-boosts-ai-performance-mlperf-0-6/) — NVIDIA 在 MLPerf v0.6 训练基准中提升成绩。
- **07-12** [AI Helps Pathologists Detect Prostate Cancer](https://developer.nvidia.com/blog/ai-helps-pathologists-detect-prostate-cancer/) — 研究团队用 AI 帮病理医生检测前列腺癌。
- **07-16** [Introduction to GPU Accelerated Python for Financial Services](https://developer.nvidia.com/blog/introduction-to-gpu-accelerated-python-for-financial-services/) — 金融服务中的 GPU 加速 Python 入门。
- **07-16** [NVIDIA Leading the Ray Tracing Discussion at SIGGRAPH 2019](https://developer.nvidia.com/blog/nvidia-leading-the-ray-tracing-discussion-at-siggraph-2019/) — NVIDIA 在 SIGGRAPH 2019 主导光追话题：实时路径追踪、DDGI 等。
- **07-16** [TensorFlow Performance Logging Plugin nvtx-plugins-tf Goes Public](https://developer.nvidia.com/blog/tensorflow-performance-logging-plugin-nvtx-plugins-tf-public/) — TensorFlow 性能记录插件 nvtx-plugins-tf 公开发布。
- **07-17** [AI Solves the Rubik’s Cube in a Fraction of a Second](https://developer.nvidia.com/blog/ai-solves-the-rubiks-cube-in-a-fraction-of-a-second/) — UC Irvine 的 DeepCubeA 在一秒内解开魔方。
- **07-17** [ArchiGAN: a Generative Stack for Apartment Building Design](https://developer.nvidia.com/blog/archigan-generative-stack-apartment-building-design/) — ArchiGAN：用生成模型辅助公寓楼设计。
- **07-17** [NVIDIA Sharing New Details about Mesh Shading at SIGGRAPH 2019](https://developer.nvidia.com/blog/siggraph-2019-mesh-shading-talk/) — SIGGRAPH 2019 分享网格着色新细节。
- **07-18** [NVIDIA Offers SIGGRAPH 2019 Attendees a Closer Look at MDL](https://developer.nvidia.com/blog/siggraph-2019-look-at-mdl/) — SIGGRAPH 2019 讲解材质定义语言 MDL。
- **07-19** [NVIDIA Kicks Off SIGGRAPH with Talk Series on Deep Learning](https://developer.nvidia.com/blog/siggraph-2019-deep-learning-talk/) — SIGGRAPH 2019 期间 NVIDIA 深度学习系列演讲。
- **07-24** [Accelerating Space Exploration with AI at FDL](https://developer.nvidia.com/blog/accelerating-space-exploration-with-ai-at-fdl/) — FDL 前沿开发实验室用 AI 加速太空探索研究。
- **07-24** [DRIVE Labs: Eliminating Collisions with Safety Force Field](https://developer.nvidia.com/blog/drive-labs-eliminating-collisions-with-safety-force-field/) — DRIVE Labs：安全力场（SFF）避免碰撞。
- **07-24** [New AI-based Approach Helps Identify At-Risk Patients from a Single X-Ray](https://developer.nvidia.com/blog/new-ai-based-approach-helps-identify-at-risk-patients-from-a-single-x-ray/) — 新的 AI 方法从单张胸片识别高风险患者。
- **07-24** [NVIDIA FFmpeg Transcoding Guide](https://developer.nvidia.com/blog/nvidia-ffmpeg-transcoding-guide/) — NVIDIA FFmpeg 硬件转码指南。
- **07-25** [New Open Source GPU-Accelerated Atari Emulator for Reinforcement Learning Now Available](https://developer.nvidia.com/blog/new-open-source-gpu-accelerated-atari-emulator-for-reinforcement-learning-now-available/) — NVIDIA 开源 GPU 加速的 Atari 模拟器 CuLE，用于强化学习。
- **07-29** [Developer Spotlight: Opening a New Era of Drug Discovery with Amber](https://developer.nvidia.com/blog/developer-spotlight-opening-a-new-era-of-drug-discovery-with-amber/) — 开发者聚焦：Amber 分子模拟套件开启药物发现新时代。
- **07-29** [Australia’s Newest and Fastest Supercomputer to be Powered by NVIDIA V100 GPUs](https://developer.nvidia.com/blog/fujitsu-to-install-australias-newest-and-fastest-supercomputer-powered-by-nvidia-v100-gpus/) — 富士通将为澳大利亚建造搭载 V100 的最快超算。
- **07-29** [NVIDIA Announces Nsight Graphics 2019.4](https://developer.nvidia.com/blog/nvidia-announces-nsight-graphics-2019-4/) — Nsight Graphics 2019.4 发布，支持分析 OpenGL 应用。
- **07-29** [OptiX 7 Delivers New Levels of Flexibility to Application Developers](https://developer.nvidia.com/blog/optix-7-delivers-new-levels-of-flexibility-to-application-developers/) — OptiX 7 发布：更底层、更灵活的 API。
- **07-30** [Build and Deploy Powerful Robots with the New Isaac SDK Version 2019.2](https://developer.nvidia.com/blog/build-and-deploy-powerful-robots-with-isaac-sdk-2019-2/) — Isaac SDK 2019.2 发布。
- **07-30** [GauGAN Wins Major Awards at SIGGRAPH 2019’s Real Time Live Competition](https://developer.nvidia.com/blog/gaugan-wins-major-awards-at-siggraph-2019s-real-time-live-competition/) — GauGAN 在 SIGGRAPH 2019 实时演示环节获两项大奖。

## 8 月（21 篇）

- **08-01** [Oregon State University Installs Six NVIDIA DGX-2 Systems](https://developer.nvidia.com/blog/oregon-state-university-installs-six-nvidia-dgx-2-systems/) — 俄勒冈州立大学购入六台 DGX-2。
- **08-06** [GPUDirect Storage: A Direct Path Between Storage and GPU Memory](https://developer.nvidia.com/blog/gpudirect-storage/) — GPUDirect Storage：在存储与 GPU 显存之间建立直通路径，绕过 CPU 内存。
- **08-06** [Inception Spotlight: AI App Can Create A Cartoon Emoji of Yourself](https://developer.nvidia.com/blog/inception-spotlight-ai-app-chudo-can-create-a-cartoon-emoji-of-yourself/) — Inception 聚焦：Chudo 用 AI 把用户变成卡通表情。
- **08-07** [DRIVE Labs: Classifying Traffic Signs and Traffic Lights with SignNet and LightNet DNNs](https://developer.nvidia.com/blog/drive-labs-signnet-and-lighnet-dnns/) — DRIVE Labs：SignNet 和 LightNet 识别交通标志与信号灯。
- **08-12** [New NVIDIA Path Tracing Breakthrough Interactively Renders 7,000 Dynamic Lights](https://developer.nvidia.com/blog/turning-up-the-lights-interactive-path-tracing-scenes-from-a-short-film/) — NVIDIA 路径追踪突破：交互式渲染含 7000 个动态光源的场景（ReSTIR）。
- **08-13** [Real-Time Natural Language Understanding with BERT Using TensorRT](https://developer.nvidia.com/blog/nlu-with-tensorrt-bert/) — 用 TensorRT 实现 BERT 实时自然语言理解。
- **08-13** [NVIDIA Slashes BERT Training and Inference Times](https://developer.nvidia.com/blog/nvidia-slashes-bert-training-and-inference-times/) — NVIDIA 大幅缩短 BERT 训练和推理时间。
- **08-13** [NVIDIA Clocks World’s Fastest BERT Training Time and Largest Transformer Based Model, Paving Path For Advanced Conversational AI](https://developer.nvidia.com/blog/training-bert-with-gpus/) — DGX SuperPOD 47 分钟训完 BERT-Large，并训练 83 亿参数的 GPT-2 8B（Megatron）。
- **08-14** [NVIDIA announces Nsight Systems 2019.4](https://developer.nvidia.com/blog/nvidia-announces-nsight-systems-2019-4/) — Nsight Systems 2019.4 发布。
- **08-15** [Scale AI Training Using Uber’s Horovod Framework in New DLI Course](https://developer.nvidia.com/blog/scale-ai-training-ubers-horovod-framework/) — DLI 新课程：用 Horovod 扩展深度学习训练。
- **08-16** [Accelerate Genome Assembly and Analysis with Clara Genomics SDK 0.2](https://developer.nvidia.com/blog/accelerate-genome-assembly-and-analysis-with-clara-genomics-sdk-0-2/) — Clara Genomics SDK 0.2 加速长读长基因组组装与分析。
- **08-16** [CUDA 10.1 Update 2 Now Available](https://developer.nvidia.com/blog/cuda-10-1-update-2-now-available/) — CUDA 10.1 Update 2 发布。
- **08-20** [CUDA Pro Tip: The Fast Way to Query Device Properties](https://developer.nvidia.com/blog/cuda-pro-tip-the-fast-way-to-query-device-properties/) — CUDA Pro Tip：快速查询设备属性的方法（用 cudaDeviceGetAttribute，2025 年更新）。
- **08-21** [New DLI Course Will Show You How to Build Containerized HPC Applications Using HPCCM](https://developer.nvidia.com/blog/new-dli-course-will-show-you-how-to-build-containerized-hpc-applications-using-hpccm/) — DLI 新课程：用 HPCCM 构建容器化 HPC 应用。
- **08-21** [NVIDIA and NIH Researchers Develop an AI Tool with Clara Train SDK to Better Detect Prostate Cancer](https://developer.nvidia.com/blog/nvidia-and-nih-researchers-developed-an-ai-tool-with-clara-train-sdk-to-better-detect-prostate-cancer/) — NVIDIA 与 NIH 用 Clara Train 开发更好检测前列腺癌的工具。
- **08-22** [Building an Autonomous Vehicle Camera Pipeline with NVIDIA DriveWorks SDK](https://developer.nvidia.com/blog/building-an-autonomous-vehicle-camera-pipeline-with-nvidia-driveworks-sdk/) — 用 DriveWorks SDK 构建自动驾驶摄像头处理流水线。
- **08-22** [Deep Learning Helps UCLA Scientists Identify Cancer Cells in the Blood Instantaneously](https://developer.nvidia.com/blog/deep-learning-helps-ucla-scientists-identify-cancer-cells-in-the-blood-instantaneously/) — UCLA 用 GPU 深度学习设备即时识别血液中的癌细胞。
- **08-23** [Researchers at VideoGorillas Use AI to Remaster Archived Content to 4K Resolution and Above](https://developer.nvidia.com/blog/researchers-at-videogorillas-use-ai-to-remaster-archived-content-to-4k-resolution-and-above/) — VideoGorillas 用 AI 把存档影视内容修复到 4K 及以上。
- **08-23** [This Jetson-based Robodog Will Always Listen to Its Owner](https://developer.nvidia.com/blog/this-jetson-based-robodog-will-always-listen-to-its-owner/) — 佛罗里达大西洋大学基于 Jetson 的机器狗会听主人指令。
- **08-28** [IBM Donates a $12 Million GPU-Accelerated Supercomputer, powered by NVIDIA V100 GPUs, to MIT](https://developer.nvidia.com/blog/ibm-donates-a-12-million-gpu-accelerated-supercomputer-powered-by-nvidia-v100-gpus-to-mit/) — IBM 向 MIT 捐赠价值 1200 万美元的 V100 超算。
- **08-29** [Google Develops ASR System To Help People with Speech Impairments](https://developer.nvidia.com/blog/google-develops-asr-system-to-help-people-with-speech-impairments/) — Google 为言语障碍者开发语音识别系统。

## 9 月（25 篇）

- **09-04** [Get Improved Real-Time Ray Tracing Results with Unreal Engine 4.23, Available Now](https://developer.nvidia.com/blog/get-improved-real-time-ray-tracing-results-with-unreal-engine-4-23-available-now/) — 虚幻引擎 4.23 发布，光追效果进一步提升。
- **09-05** [Allen Institute for AI Announces BERT-Breakthrough: Passing a 12th-Grade Science Exam](https://developer.nvidia.com/blog/allen-institute-for-ai-announces-bert-breakthrough-passing-12th-grade-science-exam/) — 艾伦 AI 研究所的 Aristo 借助 BERT 通过 12 年级科学考试。
- **09-05** [Getting Started with CUDA Graphs](https://developer.nvidia.com/blog/cuda-graphs/) — CUDA Graphs 入门：把一系列内核打包成图，减少启动开销。
- **09-05** [From AI Research to Clinical Evaluation: NVIDIA Clara for Clinical Deployment at The Ohio State University](https://developer.nvidia.com/blog/from-ai-research-to-clinical-evaluation-nvidia-clara-for-clinical-deployment-at-the-ohio-state-university/) — 俄亥俄州立大学用 Clara 把 AI 从研究推进到临床评估。
- **09-05** [Ray Tracing Tips: Optimizing the Performance of Path Roughness and Clearcoat BDRF in UE4](https://developer.nvidia.com/blog/ray-tracing-tips-optimizing-the-performance-of-path-roughness-and-clearcoat-bdrf-in-ue4/) — UE4 光追技巧：优化路径粗糙度与清漆 BRDF 的性能。
- **09-06** [AAA Ray Tracing as a Solo Artist](https://developer.nvidia.com/blog/aaa-ray-tracing-as-a-solo-artist/) — 独立艺术家一个月独自完成 DXR 演示《Attack From Outer Space》。
- **09-06** [To Help With Animal Conservation Efforts, AI Can Now Help Identify Chimpanzees](https://developer.nvidia.com/blog/to-help-with-animal-conservation-efforts-ai-can-now-help-identify-chimpanzees/) — 牛津大学用深度学习识别黑猩猩个体，助力动物保护。
- **09-09** [Developer Spotlight: Visualizing High-Resolution Atomic Structures to Simulate Molecular Dynamics](https://developer.nvidia.com/blog/developer-spotlight-visualizing-high-resolution-atomic-structures-to-simulate-molecular-dynamics/) — 开发者聚焦：可视化高分辨率原子结构以模拟分子动力学。
- **09-10** [Generate Natural Sounding Speech from Text in Real-Time](https://developer.nvidia.com/blog/generate-natural-sounding-speech-from-text-in-real-time/) — 实时从文本生成自然语音（Tacotron2 + WaveGlow）。
- **09-11** [NVDLA Deep Learning Inference Compiler is Now Open Source](https://developer.nvidia.com/blog/nvdla/) — NVDLA 深度学习推理编译器开源。
- **09-12** [Conquering Noisy Images in Ray Tracing with Next Event Estimation](https://developer.nvidia.com/blog/conquering-noisy-images-in-ray-tracing-with-next-event-estimation/) — 用下一事件估计（NEE）解决光追图像噪声。
- **09-13** [Researchers Develop an AI System that Can Help Locate Missing Vehicles](https://developer.nvidia.com/blog/researchers-developed-an-ai-system-that-can-help-locate-missing-vehicles/) — 研究者开发车辆图像搜索引擎，帮助寻找失踪车辆。
- **09-14** [Neural Modules for Fast Development of Speech and Language Models](https://developer.nvidia.com/blog/neural-modules-for-speech-language-models/) — Neural Modules（NeMo）：快速开发语音和语言模型的工具包。
- **09-14** [NVIDIA Releases New ASR Model and Speech Toolkit at Interspeech 2019](https://developer.nvidia.com/blog/new-asr-model-speech-toolkit-interspeech2019/) — NVIDIA 在 Interspeech 2019 发布新的语音识别模型 QuartzNet 和 NeMo 工具包。
- **09-16** [Geometry Reinvented with Mesh Shading](https://developer.nvidia.com/blog/geometry-reinvented-with-mesh-shading/) — SIGGRAPH 2019：用 DX12 网格着色重塑几何处理。
- **09-16** [NVIDIA announces Nsight Systems 2019.5](https://developer.nvidia.com/blog/nvidia-announces-nsight-systems-2019-5/) — Nsight Systems 2019.5 发布。
- **09-16** [NVIDIA Announces TensorRT 6; Breaks 10 millisecond barrier for BERT-Large](https://developer.nvidia.com/blog/tensorrt6-breaks-bert-record/) — TensorRT 6 发布：BERT-Large 推理首次低于 10 毫秒。
- **09-16** [Using Nsight Compute to Inspect your Kernels](https://developer.nvidia.com/blog/using-nsight-compute-to-inspect-your-kernels/) — 用 Nsight Compute 检查内核（从 NVVP 迁移到 Nsight 系列第三篇）。
- **09-18** [New Video: Top 5 AI Developer Stories of the Month](https://developer.nvidia.com/blog/new-video-top-5-ai-developer-stories-of-the-month/) — 每月五大 AI 开发者新闻视频（含 TensorRT 6）。
- **09-23** [For the First Time, AI Probes Dark Matter in the Universe](https://developer.nvidia.com/blog/for-the-first-time-ai-probes-dark-matter-in-the-universe/) — 苏黎世联邦理工首次用 AI 估计宇宙中的暗物质参数。
- **09-25** [DRIVE Labs: Visual Feature Tracking for Autonomous Vehicles](https://developer.nvidia.com/blog/drive-labs-visual-feature-tracking-for-autonomous-vehicles/) — DRIVE Labs：自动驾驶中的视觉特征跟踪。
- **09-25** [Inception Spotlight: AI Startup Neurala Sees 7X Speedup with NGC](https://developer.nvidia.com/blog/inception-spotlight-ai-startup-neurala-sees-7x-speedup-with-ngc/) — Inception 聚焦：Neurala 借助 NGC 提速 7 倍。
- **09-26** [MIT Lincoln Laboratory Supercomputing Center Installs World’s Fastest Supercomputer at a University, powered by NVIDIA V100 GPUs](https://developer.nvidia.com/blog/mit-lincoln-laboratory-supercomputing-center-tx-gaia/) — MIT 林肯实验室安装 V100 超算，成为全球最快的大学超算。
- **09-27** [Interns Top Competition with Jetson Nano at Booz Allen Summer Games Challenge](https://developer.nvidia.com/blog/interns-top-competition-with-jetson-nano-at-booz-allen-summer-games-challenge/) — 博思艾伦实习生用 Jetson Nano 赢得边缘计算竞赛。
- **09-30** [Rapid Prototyping on NVIDIA Jetson Platforms with MATLAB](https://developer.nvidia.com/blog/rapid-prototyping-on-nvidia-jetson-platforms-with-matlab/) — 用 MATLAB 在 Jetson 平台上快速原型开发。

## 10 月（31 篇）

- **10-01** [AI to Improve Structure Modeling for Protein Interactions](https://developer.nvidia.com/blog/ai-to-improve-structure-modeling-for-protein-interactions/) — 普渡大学用深度学习改进蛋白质相互作用结构建模。
- **10-01** [Inception Spotlight: New Skydio 2 Drone Powered by NVIDIA Jetson](https://developer.nvidia.com/blog/skydio-2-jetson-tx2-drone/) — Inception 聚焦：Skydio 2 无人机搭载 Jetson。
- **10-01** [TensorFlow 2.0 with Tighter TensorRT Integration Now Available](https://developer.nvidia.com/blog/tensorflow-2-0-with-tighter-tensorrt-integration-now-available/) — TensorFlow 2.0 发布，与 TensorRT 集成更紧密。
- **10-03** [Accelerating Innovation in Multi-Messenger Astrophysics with GPU-Accelerated Computing](https://developer.nvidia.com/blog/accelerating-innovation-in-multi-messenger-astrophysics-with-gpu-accelerated-computing/) — 《自然综述·物理》论文：用 GPU 与 AI 推动多信使天体物理学。
- **10-03** [How DRIVE AGX, CUDA and TensorRT Achieve Fast, Accurate Autonomous Vehicle Perception](https://developer.nvidia.com/blog/how-drive-agx-cuda-and-tensorrt-achieve-fast-accurate-autonomous-vehicle-perception/) — DRIVE AGX 如何用 CUDA 和 TensorRT 实现快速准确的感知。
- **10-04** [Cutting-Edge Startups Gather in Washington for GTC DC](https://developer.nvidia.com/blog/cutting-edge-startups-gather-in-washington-for-gtc-dc/) — Inception 初创公司齐聚 GTC DC。
- **10-04** [Latest Updates to NVIDIA CUDA-X Libraries](https://developer.nvidia.com/blog/latest-updates-to-nvidia-cuda-x-libraries/) — CUDA-X 库与 NGC 最新更新。
- **10-08** [Top 5 AI Developer Stories of the Week](https://developer.nvidia.com/blog/october-top-5-video/) — 每周五大 AI 开发者新闻（MIT 超算、Jetson 等）。
- **10-13** [NVIDIA and King’s College London Debut First Privacy-Preserving Federated Learning System for Medical Imaging](https://developer.nvidia.com/blog/first-privacy-preserving-federated-learning-system/) — NVIDIA 与伦敦国王学院推出首个保护隐私的医学影像联邦学习系统。
- **10-14** [Massively Parallel Path Space Filtering in Game Development](https://developer.nvidia.com/blog/massively-parallel-path-space-filtering-in-game-development/) — 游戏开发中的大规模并行路径空间滤波。
- **10-14** [OptiX: A New Look for GPU Ray Tracing in Film and Design](https://developer.nvidia.com/blog/optix-a-new-look-for-gpu-ray-tracing-in-film-and-design/) — OptiX：电影与设计中 GPU 光追的新面貌（Steven Parker 演讲）。
- **10-15** [GPU-Accelerated Spark XGBoost – A Major Milestone on the Road to Large-Scale AI](https://developer.nvidia.com/blog/gpu-accelerated-spark-xgboost/) — GPU 加速的 Spark XGBoost：迈向大规模 AI 的里程碑。
- **10-15** [Tips and Tricks: Getting the Best Ray Tracing Performance Out of Unreal Engine 4.23](https://developer.nvidia.com/blog/ray-tracing-in-ue4-23/) — 虚幻 4.23 光追性能优化技巧。
- **10-16** [Automatic Defect Inspection Using the NVIDIA End-to-End Deep Learning Platform](https://developer.nvidia.com/blog/automatic-defect-inspection-using-the-nvidia-end-to-end-deep-learning-platform/) — 用 NVIDIA 端到端深度学习平台做自动缺陷检测。
- **10-16** [NVIDIA at TensorFlow World 2019](https://developer.nvidia.com/blog/nvidia-at-tensorflow-world-2019/) — NVIDIA 在 TensorFlow World 2019。
- **10-16** [Inception Spotlight: Subtle Medical’s AI-based Medical Imaging Software Receives FDA Clearance](https://developer.nvidia.com/blog/subtle-medical-ai-based-medical-imaging/) — Inception 聚焦：Subtle Medical 的 AI 医学影像软件获 FDA 批准。
- **10-17** [GPU-Accelerated Speech to Text with Kaldi: A Tutorial on Getting Started](https://developer.nvidia.com/blog/gpu-accelerated-speech-to-text-with-kaldi-a-tutorial-on-getting-started/) — 用 Kaldi 做 GPU 加速语音转文字的入门教程。
- **10-17** [New MIT Video Recognition Model Dramatically Improves Latency on Edge Devices](https://developer.nvidia.com/blog/new-mit-video-recognition-model-dramatically-improves-latency-on-edge-devices/) — MIT 新的视频识别模型（TSM）大幅降低边缘设备延迟。
- **10-18** [Automatic Mixed Precision Now Natively Available in MXNet](https://developer.nvidia.com/blog/automatic-mixed-precision-now-natively-available-in-mxnet/) — MXNet 原生支持自动混合精度。
- **10-21** [Announcing NVIDIA Riva, Combining Speech, Vision and Other Sensors into One AI SDK](https://developer.nvidia.com/blog/announcing-nvidia-riva/) — 发布融合语音、视觉等传感器的多模态对话 AI SDK（当时名为 Jarvis，后更名 Riva）。
- **10-21** [NVIDIA Announces Aerial, a Software-defined Stack for Telco Systems](https://developer.nvidia.com/blog/cubb-software-defined-stack-for-telco/) — 发布 Aerial：面向电信的软件定义 5G 栈（cuVNF、cuBB）。
- **10-21** [NVIDIA GPU Operator: Simplifying GPU Management in Kubernetes](https://developer.nvidia.com/blog/nvidia-gpu-operator-simplifying-gpu-management-in-kubernetes/) — GPU Operator：简化 Kubernetes 中的 GPU 管理。
- **10-22** [Quadro Driver Release 440 Now Available](https://developer.nvidia.com/blog/quadro-driver-release-440-now-available/) — Quadro 440 版驱动发布。
- **10-27** [Automatic Mixed Precision Helps NVIDIA GauGan Researchers Dramatically Speed Up their DL Training](https://developer.nvidia.com/blog/automatic-mixed-precision-gaugan/) — 自动混合精度帮 GauGAN 研究者大幅加速训练。
- **10-28** [DXR tier 1.1, Mesh Shading and Sampler Feedback Now Available in Windows 10 Insider Preview Builds](https://developer.nvidia.com/blog/dxr-tier-1-1/) — Windows 10 预览版提供 DXR 1.1、网格着色和采样器反馈。
- **10-29** [Inception, NVIDIA’s Startup Incubator, At TensorFlow World 2019](https://developer.nvidia.com/blog/inception-nvidias-startup-incubator-at-tensorflow-world-2019/) — Inception 初创公司亮相 TensorFlow World 2019。
- **10-30** [AI System Used at Gymnastics World Championships Helps Judges with Scoring](https://developer.nvidia.com/blog/ai-system-used-at-gymnastics-world-championships-helps-judges-with-scoring/) — 富士通的 AI 系统在体操世锦赛上辅助裁判评分。
- **10-31** [How Alden Filion Developed an Award-Winning Ray Traced Game Demo All on His Own](https://developer.nvidia.com/blog/diode-alden-filion-ray-traced-game/) — 独立开发者 Alden Filion 独自完成获奖光追游戏演示《Diode》。
- **10-31** [NVIDIA Research at ICCV: Meta-Sim: Learning to Generate Synthetic Datasets](https://developer.nvidia.com/blog/nvidia-at-iccv-meta-sim-learning-to-generate-synthetic-datasets/) — ICCV 论文 Meta-Sim：学习生成合成数据集。
- **10-31** [SIGGRAPH 2019 Highlight: Finding a Practical Hybrid Anti-Aliasing Algorithm](https://developer.nvidia.com/blog/siggraph-2019-highlight-finding-a-practical-hybrid-anti-aliasing-algorithm/) — SIGGRAPH 2019：实用的混合抗锯齿算法。
- **10-31** [The Louvre Museum Unveils the Mona Lisa in VR](https://developer.nvidia.com/blog/the-louvre-museum-unveils-the-mona-lisa-in-vr/) — 卢浮宫推出《蒙娜丽莎》VR 体验。

## 11 月（31 篇）

- **11-01** [grCUDA: A Polyglot Language Binding for CUDA in GraalVM](https://developer.nvidia.com/blog/grcuda-a-polyglot-language-binding-for-cuda-in-graalvm/) — grCUDA：GraalVM 中的多语言 CUDA 绑定。
- **11-01** [New GPU Optimized Models and Notebooks Available from TensorFlow Hub, Google AI Hub, Google Colab](https://developer.nvidia.com/blog/new-gpu-optimized-models-and-notebooks-available-from-tensorflow-hub-google-ai-hub-google-colab/) — TensorFlow Hub、Google AI Hub 和 Colab 新增 GPU 优化模型与 Notebook。
- **11-01** [NVIDIA Research at ICCV: Generating New City Road Layouts with AI](https://developer.nvidia.com/blog/nvidia-research-at-iccv-neural-turtle-graphics-modeling-city-road-layouts/) — ICCV 论文：用 Neural Turtle Graphics 生成城市道路布局。
- **11-04** [Improving the Image Quality of Ray Tracing with 240Hz Displays](https://developer.nvidia.com/blog/improving-the-image-quality-of-ray-tracing-with-240hz-displays/) — 在 240Hz 显示器上提升光追画质的实践。
- **11-05** [NVIDIA BioBERT for Domain Specific NLP in Biomedical and Clinical Applications](https://developer.nvidia.com/blog/biobert-optimized/) — GTC DC 发布优化版 BioBERT，用于生物医学与临床 NLP。
- **11-05** [Virtual Character Animation System Uses AI to Generate More Human-Like Movements](https://developer.nvidia.com/blog/virtual-character-animation-system-uses-ai-to-generate-more-human-like-movements/) — 用深度学习让虚拟角色的动作更像人。
- **11-06** [Int4 Precision for AI Inference](https://developer.nvidia.com/blog/int4-for-ai-inference/) — INT4 精度推理：比 INT8 再快 59%。
- **11-06** [Introducing Jetson Xavier NX, the World’s Smallest AI Supercomputer](https://developer.nvidia.com/blog/jetson-xavier-nx-the-worlds-smallest-ai-supercomputer/) — Jetson Xavier NX 发布：世界最小的 AI 超算模组。
- **11-06** [Announcing the Jetson Xavier NX, World’s Smallest AI Supercomputer for Embedded Systems](https://developer.nvidia.com/blog/jetson-xavier-nx/) — Jetson Xavier NX 发布公告。
- **11-06** [NVIDIA Wins MLPerf Inference Benchmarks](https://developer.nvidia.com/blog/mlperf-v05-ai-inference/) — NVIDIA 赢得首轮 MLPerf 推理基准。
- **11-06** [MLPerf Inference: NVIDIA Innovations Bring Leading Performance](https://developer.nvidia.com/blog/nvidia-mlperf-v05-ai-inference/) — MLPerf 推理：TensorRT 6 新特性与开源插件带来领先性能。
- **11-08** [For the First Time, AI Helps Recreate Hidden Picasso Painting](https://developer.nvidia.com/blog/for-the-first-time-ai-helps-recreate-hidden-picasso-painting/) — 伦敦大学学院用深度学习重现被覆盖的毕加索画作。
- **11-12** [NVIDIA DeepStream SDK for IoT and Real-Time Streaming Analytics Debuts on Microsoft Azure Marketplace](https://developer.nvidia.com/blog/deepstream-sdk-debuts-on-microsoft-azure-marketplace/) — DeepStream SDK 上架 Azure Marketplace，用于 IoT 实时流分析。
- **11-12** [Eni Deploys ECHELON, an Advanced Dynamic Reservoir Simulator, Powered by NVIDIA GPUs](https://developer.nvidia.com/blog/eni-deploys-echelon-an-advanced-dynamic-reservoir-simulator-powered-by-nvidia-gpus/) — 埃尼部署 GPU 油藏模拟器 ECHELON。
- **11-13** [NVIDIA Makes 3D Deep Learning Research Easy with Kaolin PyTorch Library](https://developer.nvidia.com/blog/kaolin-library-research-3d/) — NVIDIA 发布 Kaolin PyTorch 库，简化 3D 深度学习研究。
- **11-13** [PGI Community Edition 19.10 Now Available](https://developer.nvidia.com/blog/pgi-community-edition-19-10-now-available/) — PGI 社区版 19.10 发布。
- **11-13** [Trained on NVIDIA GPUs, Facebook Unveils an AI Fashion Assistant](https://developer.nvidia.com/blog/trained-on-nvidia-gpus-facebook-unveils-an-ai-fashion-assistant/) — Facebook 用 GAN 打造 AI 时尚助手 Fashion++。
- **11-15** [Dyndrite Unveils First GPU-Accelerated Geometry Kernel to tackle Data Explosion in Additive Manufacturing](https://developer.nvidia.com/blog/dyndrite-unveils-first-gpu-accelerated-geometry-kernel-to-tackle-data-explosion-in-additive-manufacturing/) — Dyndrite 发布首个 GPU 加速的几何内核，应对增材制造的数据爆炸。
- **11-19** [Scalable GPU-Accelerated Supercomputer in the Microsoft Azure Cloud](https://developer.nvidia.com/blog/azure-cloud-gpu-supercomputer/) — SC19：Azure 云上的可扩展 GPU 超算实例（NDv2）。
- **11-19** [Building HPC Containers Demystified](https://developer.nvidia.com/blog/building-hpc-containers-demystified/) — HPC Container Maker 新功能：构建 HPC 容器不再神秘。
- **11-19** [NVIDIA and Tech Leaders Team to Build GPU-Accelerated Arm Servers](https://developer.nvidia.com/blog/cuda-on-arm/) — NVIDIA 发布 GPU 加速 Arm 服务器参考设计。
- **11-19** [NVIDIA Launches Magnum IO Software Suite](https://developer.nvidia.com/blog/magnum-io-software-suite/) — NVIDIA 发布 Magnum IO 软件套件，加速数据传输。
- **11-19** [NVIDIA announces Nsight Systems 2019.6 and Nsight Graphics 2019.6](https://developer.nvidia.com/blog/nvidia-announces-nsight-2019-6/) — Nsight Systems 2019.6 与 Nsight Graphics 2019.6 发布。
- **11-19** [NVIDIA announces Nsight Systems 2019.6](https://developer.nvidia.com/blog/nvidia-announces-nsight-systems-2019-6/) — Nsight Systems 2019.6 发布，扩展 Windows 图形跟踪。
- **11-20** [How to Get Started with OptiX 7](https://developer.nvidia.com/blog/how-to-get-started-with-optix-7/) — OptiX 7 入门指南。
- **11-25** [143 New Ancient Carvings Discovered with the Help of AI](https://developer.nvidia.com/blog/143-new-ancient-carvings-discovered-with-the-help-of-ai/) — 山形大学借助 AI 在纳斯卡新发现 143 幅地画。
- **11-25** [Behind the scenes of Opus Visual’s LP Trailer: How a Small Team Delivered Life-like Visuals With Ray Tracing](https://developer.nvidia.com/blog/opus-visual-ray-tracing/) — Opus Visual 小团队用光追制作逼真宣传片的幕后。
- **11-26** [NVIDIA Variable Rate Shading Demonstrated in Autodesk VRED](https://developer.nvidia.com/blog/nvidia-variable-rate-shading-demonstrated-in-autodesk-vred/) — Autodesk VRED 中演示 NVIDIA 可变速率着色。
- **11-26** [NYU: Using Neural Networks to Improve Radiologist’ Performance in Breast Cancer Screening](https://developer.nvidia.com/blog/nyu-using-neural-networks-to-improve-radiologist-performance-in-breast-cancer-screening/) — 纽约大学：神经网络提升放射科医生的乳腺癌筛查表现。
- **11-27** [Autonomous Vehicle Radar Perception in 360 Degrees](https://developer.nvidia.com/blog/autonomous-vehicle-radar-perception-in-360-degrees/) — 自动驾驶 360 度雷达感知。
- **11-27** [Multi-GPU Workflows for Training AI Models in Academic Research](https://developer.nvidia.com/blog/multi-gpu-academic-research/) — NVAIL 学术合作伙伴的多 GPU 训练研究。

## 12 月（17 篇）

- **12-01** [Federated Learning powered by NVIDIA Clara](https://developer.nvidia.com/blog/federated-learning-clara/) — 基于 Clara 的联邦学习。
- **12-01** [NVIDIA Clara and XNAT Join Forces to Easily Deliver AI-in-a-Box to Hospitals on NVIDIA Edge Computing Platform](https://developer.nvidia.com/blog/nvidia-clara-and-xnat-join-forces-to-bring-ai-in-a-box-to-hospitals/) — Clara 与 XNAT 集成，把“AI 一体机”交付给医院。
- **12-01** [From Federated Learning to Embedded AI: NVIDIA Clara Brings AI to the Edge for Developers](https://developer.nvidia.com/blog/nvidia-clara-brings-ai-to-the-edge-for-developers/) — RSNA 2019：Clara 从联邦学习到嵌入式 AI，把医疗 AI 推向边缘。
- **12-03** [NVIDIA’s GauGAN Wins a 2019 Popular Science “Best of What’s New Award”](https://developer.nvidia.com/blog/nvidias-gaugan-wins-a-2019-popular-science-best-of-whats-new-award/) — GauGAN 获《大众科学》2019 年度最佳新事物奖。
- **12-03** [Sharing Physically Based Materials between Renderers with MDL](https://developer.nvidia.com/blog/sharing-physically-based-materials-between-renderers-with-mdl/) — 用 MDL 在不同渲染器间共享基于物理的材质。
- **12-04** [Behind the scenes of Kingsoft Seasun’s JX3 Online](https://developer.nvidia.com/blog/behind-the-scenes-of-kingsoft-seasuns-jx3-online/) — 金山西山居《剑网 3》技术幕后（GTC China）。
- **12-04** [NVIDIA Research at NeurIPS 2019](https://developer.nvidia.com/blog/nvidia-research-at-neurips-2019/) — NVIDIA 研究团队在 NeurIPS 2019 的论文。
- **12-05** [Accelerate OpenCV: Optical Flow Algorithms with NVIDIA Turing GPUs](https://developer.nvidia.com/blog/opencv-optical-flow-algorithms-with-nvidia-turing-gpus/) — 用 Turing 光流硬件加速 OpenCV 光流算法。
- **12-05** [Pretraining BERT with Layer-wise Adaptive Learning Rates](https://developer.nvidia.com/blog/pretraining-bert-with-layer-wise-adaptive-learning-rates/) — 用逐层自适应学习率（LAMB）预训练 BERT，支持超大批量。
- **12-10** [Behind the scenes of Tencent’s SYNCED: OFF-PLANET](https://developer.nvidia.com/blog/behind-the-scenes-of-tencents-synced-off-planet/) — 腾讯 NExT Studios《SYNCED: Off-Planet》技术幕后。
- **12-10** [Develop Smaller Speech Recognition Models with the NVIDIA NeMo Framework](https://developer.nvidia.com/blog/develop-smaller-speech-recognition-models-with-nvidias-nemo-framework/) — 用 NeMo 开发更小的语音识别模型（QuartzNet）。
- **12-16** [VPF: Hardware-Accelerated Video Processing Framework in Python](https://developer.nvidia.com/blog/vpf-hardware-accelerated-video-processing-framework-in-python/) — VPF：Python 中的硬件加速视频处理框架。
- **12-17** [Accelerating Wide & Deep Recommender Inference on GPUs](https://developer.nvidia.com/blog/accelerating-wide-deep-recommender-inference-on-gpus/) — 在 GPU 上加速 Wide & Deep 推荐模型推理。
- **12-17** [How to Build Domain Specific Automatic Speech Recognition Models on GPUs](https://developer.nvidia.com/blog/how-to-build-domain-specific-automatic-speech-recognition-models-on-gpus/) — 如何在 GPU 上构建领域专用语音识别模型。
- **12-18** [How to Run NGC Deep Learning Containers with Singularity](https://developer.nvidia.com/blog/how-to-run-ngc-deep-learning-containers-with-singularity/) — 用 Singularity 运行 NGC 深度学习容器。
- **12-18** [Nsight Aftermath SDK 2019.1 Launching Today](https://developer.nvidia.com/blog/nsight-aftermath-sdk-2019-1-launching-today/) — Nsight Aftermath SDK 2019.1 作为独立产品发布。
- **12-19** [Developers Show Off Amazing Real-Time Ray-Traced Projects in New DXR Spotlight Contest](https://developer.nvidia.com/blog/new-dxr-spotlight-contest-ray-tracing/) — 新一轮 DXR Spotlight 竞赛获奖作品展示。
