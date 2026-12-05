# NVIDIA 开发者技术博客 · 2016

> 来源：developer.nvidia.com/blog。本文件 230 篇，按发布日期排列。
>
> 每篇一条：日期、原文标题（链接）、一句中文摘要。摘要依据官方摘要和开头段落，不是全文精读或翻译；数字和结论以原文为准。
>
> 返回 [总览](index.md)

## 这一年的主线

- **Pascal 与 CUDA 8**：4 月深入介绍 Pascal 架构（P100、NVLink、HBM2、统一内存页迁移），CUDA 8 带来混合精度编程；NCCL 多 GPU 集合通信首次亮相。
- **深度学习软件栈成形**：DIGITS、cuDNN 5；6 月发布 GPU 推理引擎 GIE，9 月起以 TensorRT 之名随 JetPack 2.3 出现。
- **VR 与强化学习**：VR 渲染开始出现；OpenAI Gym 等强化学习内容第一次登上博客。
- “Share Your Science”科研视频全年 38 篇，题材从天文、医学到气候。

## 1 月（21 篇）

- **01-04** [Diagnosing Cancer with Deep Learning and GPUs](https://developer.nvidia.com/blog/diagnosing-cancer-with-deep-learning-and-gpus/) — 香港中文大学用 GPU 深度学习做癌症图像分析。
- **01-05** [GPU-Accelerated Docker Containers](https://developer.nvidia.com/blog/gpu-accelerated-docker-containers/) — GPU 加速的 Docker 容器（nvidia-docker）。
- **01-06** [Developing New Materials with GPU-Accelerated Supercomputers](https://developer.nvidia.com/blog/developing-new-materials-gpu-accelerated-supercomputers/) — 密歇根大学用 GPU 超算开发新材料（HOOMD-blue）。
- **01-06** [Webinar: Machine Learning and Computer Vision are Redefining Visual Search](https://developer.nvidia.com/blog/upcoming-webinar-machine-learning-and-computer-vision-are-redefining-visual-search/) — 网络研讨会：机器学习与计算机视觉重塑视觉搜索。
- **01-07** [Developing New Materials with GPU-Accelerated Supercomputers](https://developer.nvidia.com/blog/developing-new-materials-with-gpu-accelerated-supercomputers/) — 密歇根大学用 GPU 超算开发新材料（同主题重发）。
- **01-08** [Predicting Photos’ Memorability at “Near-Human” Levels with Deep Learning](https://developer.nvidia.com/blog/predicting-photos-memorability-at-near-human-levels-with-deep-learning/) — MIT 用 GPU 算法以接近人类的水平预测照片的“可记忆度”。
- **01-11** [Identifying Endangered Whales with Deep Neural Networks](https://developer.nvidia.com/blog/identifying-endangered-whales-with-deep-neural-networks/) — 用深度神经网络识别濒危露脊鲸个体。
- **01-12** [New GPU Computing Model for Artificial Intelligence](https://developer.nvidia.com/blog/new-gpu-computing-model-for-artificial-intelligence/) — 黄仁勋在 NYU“AI 的未来”研讨会上谈 AI 的新计算模型。
- **01-13** [Pedestrian-Following Service Robots Made Possible with CUDA Acceleration](https://developer.nvidia.com/blog/pedestrian-following-service-robots-made-possible-with-cuda-acceleration/) — 首尔大学用 CUDA 加速实现跟随行人的服务机器人（智能购物车）。
- **01-14** [Can Machine Learning Help Write a Hit Musical?](https://developer.nvidia.com/blog/can-machine-learning-help-write-a-hit-musical/) — 伦敦音乐剧《Beyond the Fence》尝试用机器学习辅助创作。
- **01-15** [Developer Voices](https://developer.nvidia.com/blog/weekly-social-roundup-5/) — 开发者社交媒体动态精选。
- **01-18** [Share Your Science: Accelerating Cognitive Workloads with Machine Learning](https://developer.nvidia.com/blog/share-your-science-accelerating-cognitive-workloads-with-machine-learning/) — 科研分享：IBM Watson 研究中心用机器学习加速认知计算负载。
- **01-19** [Deep Learning Helps Robot Learn to Walk the Way Humans Do](https://developer.nvidia.com/blog/humanoid-robot-learns-to-walk-like-a-human/) — 伯克利用深度学习让机器人像人一样学走路。
- **01-20** [Share Your Science: Simulating Reionization of the Universe – Witnessing Our Own Cosmic Dawn](https://developer.nvidia.com/blog/share-your-science-simulating-reionization-of-the-universe-witnessing-our-own-cosmic-dawn/) — 科研分享：用 Titan 超算模拟宇宙再电离（宇宙黎明）。
- **01-21** [Alibaba’s AliCloud Partners with NVIDIA for Artificial Intelligence](https://developer.nvidia.com/blog/alicloud-signs-strategic-partnership-with-nvidia-to-expand-hpc-and-deep-learning-markets/) — 阿里云与 NVIDIA 合作推出首个 GPU 加速的 HPC 云服务。
- **01-21** [EGL Eye: OpenGL Visualization without an X Server](https://developer.nvidia.com/blog/egl-eye-opengl-visualization-without-x-server/) — EGL Eye：不依赖 X Server 的 OpenGL 离屏可视化。
- **01-22** [Developer Voices](https://developer.nvidia.com/blog/weekly-social-roundup-6/) — 开发者社交媒体动态精选。
- **01-26** [Saving Endangered Birds with Deep Learning and GPUs](https://developer.nvidia.com/blog/saving-endangered-birds-with-deep-learning-and-gpus/) — 用深度学习分析鸟鸣录音以保护濒危鸟类。
- **01-28** [Google AI Algorithm Masters Ancient Game of Go](https://developer.nvidia.com/blog/google-ai-algorithm-masters-ancient-game-of-go/) — Google AlphaGo 首次击败人类职业围棋棋手。
- **01-29** [GPU-Accelerated Supercomputer Targets Tumors](https://developer.nvidia.com/blog/gpu-accelerated-supercomputer-targets-tumors/) — 德国 HZDR 用 Titan 超算模拟激光粒子加速治疗肿瘤。
- **01-30** [Using GPUs to Accelerate Digital Rock Physics](https://developer.nvidia.com/blog/using-gpus-accelerate-digital-rock-physics/) — 弗吉尼亚理工用 Titan 加速数字岩石物理模拟。

## 2 月（15 篇）

- **02-01** [Share Your Science: Accelerating Digital Rock Physics with GPUs](https://developer.nvidia.com/blog/accelerating-digital-rock-physics-with-gpus/) — 科研分享：用 GPU 加速数字岩石物理（同主题视频）。
- **02-02** [NVIDIA GPUs Power First Self-Driving Shuttle](https://developer.nvidia.com/blog/nvidia-gpus-power-first-self-driving-shuttle/) — WEpod：首辆获颁牌照、无方向盘的 GPU 自动驾驶接驳车。
- **02-03** [Detecting Objects from Space with Artificial Intelligence](https://developer.nvidia.com/blog/detecting-objects-from-space-with-artificial-intelligence/) — DigitalGlobe 用 AI 从卫星图像中检测目标。
- **02-05** [Developer Voices](https://developer.nvidia.com/blog/weekly-social-roundup-7/) — 开发者社交媒体动态精选。
- **02-08** [Your Brain’s Capacity is 10 Times Greater Than Earlier Expected](https://developer.nvidia.com/blog/your-brains-capacity-is-10-times-greater-than-earlier-expected/) — Salk 研究所用 GPU 重建突触 3D 结构，发现大脑容量是原估计的 10 倍。
- **02-09** [Share Your Science: Unraveling Membrane Proteins with GPUs](https://developer.nvidia.com/blog/share-your-science-unraveling-membrane-proteins-with-gpus/) — 科研分享：用 GPU 加速的 GROMACS 模拟膜蛋白动力学。
- **02-11** [Autonomous Search-and-Rescue Drones Outperform Humans at Navigating Forest Trails](https://developer.nvidia.com/blog/autonomous-search-and-rescue-drones-outperform-humans-at-navigating-forest-trails/) — 深度学习训练的无人机在林间小道导航胜过人类，用于搜救。
- **02-12** [Share Your Science: Accelerating Microsoft Cortana and Skype Translator](https://developer.nvidia.com/blog/accelerating-microsoft-cortana-and-skype-translator/) — 科研分享：微软 CNTK 加速 Cortana 与 Skype 翻译。
- **02-21** [Autonomous Robot Will Iron Your Clothes](https://developer.nvidia.com/blog/autonomous-robot-will-iron-your-clothes/) — 哥伦比亚大学研发能检测褶皱并自动熨衣服的机器人。
- **02-22** [NVIDIA Deep Learning SDK Now Available](https://developer.nvidia.com/blog/nvidia-deep-learning-sdk-now-available/) — NVIDIA 深度学习 SDK 发布，为 Caffe、TensorFlow 等框架提供 GPU 加速。
- **02-23** [AI Legend Gill Pratt of Toyota to Keynote at GPU Technology Conference](https://developer.nvidia.com/blog/ai-legend-gill-pratt-of-toyota-to-keynote-at-gpu-technology-conference/) — 丰田研究院 CEO Gill Pratt 将在 GTC 作主题演讲。
- **02-23** [High-Performance Geometric Multi-Grid with GPU Acceleration](https://developer.nvidia.com/blog/high-performance-geometric-multi-grid-gpu-acceleration/) — 用 GPU 加速高性能几何多重网格（HPGMG）求解器。
- **02-24** [Share Your Science: Accelerating Oil Discovery with GPUs](https://developer.nvidia.com/blog/share-your-science-accelerating-oil-discovery-with-gpus/) — 科研分享：雪佛龙用 GPU 做地震成像加速油气勘探。
- **02-28** [Enter the Emerging Companies Summit VR Showcase at the GPU Technology Conference](https://developer.nvidia.com/blog/enter-the-emerging-companies-summit-vr-showcase-at-the-gpu-technology-conference/) — GTC 新兴公司峰会 VR 展示征集作品。
- **02-29** [GPUs Help Measure Rising Sea Levels in Real-Time](https://developer.nvidia.com/blog/gpus-help-measure-rising-sea-levels-in-real-time/) — 用 GPU 实时测量海平面上升。

## 3 月（18 篇）

- **03-02** [Mysterious Radio Burst Pinpointed to Distant Galaxy](https://developer.nvidia.com/blog/mysterious-radio-burst-pinpointed-to-distant-galaxy/) — 天文学家首次定位快速射电暴的宿主星系。
- **03-03** [Facebook Donating 200 GPUs to European Researchers](https://developer.nvidia.com/blog/facebook-donating-200-gpus-to-european-researchers/) — Facebook 向欧洲研究机构捐赠 200 块 GPU。
- **03-04** [Share Your Science: Accelerating Graph Analytics with GPUs](https://developer.nvidia.com/blog/share-your-science-accelerating-graph-analytics-with-gpus/) — 科研分享：Blazegraph 用 Tesla GPU 加速图查询分析。
- **03-07** [Deep Learning in a Nutshell: Sequence Learning](https://developer.nvidia.com/blog/deep-learning-nutshell-sequence-learning/) — 深度学习概览（三）：序列学习（RNN、LSTM）。
- **03-07** [Deep Learning to Help Preserve Privacy from Wearable Cameras](https://developer.nvidia.com/blog/deep-learning-to-help-preserve-privacy-from-wearable-cameras/) — 用深度学习保护可穿戴摄像头场景下的隐私。
- **03-08** [Simulating Real-World Floods on GPUs](https://developer.nvidia.com/blog/simulating-real-world-floods-on-gpus/) — 维也纳工大在 GPU 上模拟真实洪水。
- **03-09** [IBM Watson CTO to Keynote at GPU Technology Conference](https://developer.nvidia.com/blog/ibm-watson-cto-to-keynote-at-gpu-technology-conference/) — IBM Watson CTO 将在 GTC 作主题演讲。
- **03-10** [Share Your Science: Mapping the Earth’s Interior with GPUs](https://developer.nvidia.com/blog/share-your-science-mapping-the-earths-interior-with-gpus/) — 科研分享：普林斯顿用 Titan 做地球内部成像。
- **03-11** [AmpMe Connects Your Phone with Others to Make One Sound System](https://developer.nvidia.com/blog/ampme-connects-your-phone-with-others-to-make-one-sound-system/) — AmpMe 用机器学习把多部手机同步成一个音响系统。
- **03-15** [GPUs and DSLs for Life Insurance Modeling](https://developer.nvidia.com/blog/gpus-dsls-life-insurance-modeling/) — 用 GPU 与领域专用语言做寿险精算建模（Solvency II）。
- **03-15** [Monash University Upgrades MASSIVE GPU-Accelerated Supercomputer](https://developer.nvidia.com/blog/monash-university-upgrades-massive-gpu-accelerated-supercomputer/) — 莫纳什大学升级 GPU 超算 MASSIVE 以加速生物医学研究。
- **03-17** [Spotting Keywords in Audio and Video Files](https://developer.nvidia.com/blog/spotting-keywords-in-audio-and-video-files/) — 在音视频文件中识别关键词（呼叫中心语音检索）。
- **03-18** [Share Your Science: Next-Generation Computational Fluid Dynamics Technology](https://developer.nvidia.com/blog/share-your-science-next-generation-computational-fluid-dynamics-technology/) — 科研分享：帝国理工用 GPU 加速下一代 CFD（PyFR）。
- **03-21** [What to Do with All That Bandwidth? GPUs for Graph and Predictive Analytics](https://developer.nvidia.com/blog/gpus-graph-predictive-analytics/) — 用 GPU 做图分析与预测分析（精准医疗）。
- **03-22** [NVIDIA CEO Shares Current State of Artificial Intelligence](https://developer.nvidia.com/blog/nvidia-ceo-shares-current-state-of-artificial-intelligence/) — 黄仁勋接受《财富》采访谈 AI 现状。
- **03-23** [12 Startups Vying for $100,000 at GPU Technology Conference](https://developer.nvidia.com/blog/12-startups-vying-for-100000-at-gpu-technology-conference/) — 12 家初创公司角逐 GTC 10 万美元奖金。
- **03-28** [6 Can’t Miss Experiences at the GPU Technology Conference](https://developer.nvidia.com/blog/6-cant-miss-experiences-at-the-gpu-technology-conference/) — GTC 不容错过的 6 项体验。
- **03-30** [Share Your Science: Understanding Agricultural Genomics with GPUs](https://developer.nvidia.com/blog/share-your-science-understanding-agricultural-genomics-with-gpus/) — 科研分享：用 GPU 理解农业作物基因组。

## 4 月（29 篇）

- **04-05** [Artificial Intelligence Helps the Blind ‘See’ Facebook](https://developer.nvidia.com/blog/artificial-intelligence-helps-the-blind-see-facebook/) — Facebook 用物体识别为视障用户自动生成图片描述。
- **04-05** [CUDA 8 Features Revealed](https://developer.nvidia.com/blog/cuda-8-features-revealed/) — CUDA 8 特性揭晓：Pascal 支持、统一内存增强、nvGRAPH、混合精度。
- **04-05** [Inside Pascal: NVIDIA’s Newest Computing Platform](https://developer.nvidia.com/blog/inside-pascal/) — Pascal 架构解析：Tesla P100、NVLink、HBM2、页迁移引擎。
- **04-05** [Share Your Science: Artificial Intelligent Robot for Children](https://developer.nvidia.com/blog/share-your-science-artificial-intelligent-robot-for-children/) — 科研分享：元趣科技用 Tesla GPU 训练儿童教育机器人。
- **04-05** [Share Your Science: Pushing the Limits of Computational Photography](https://developer.nvidia.com/blog/share-your-science-pushing-the-limits-of-computational-photography/) — 科研分享：摄影师用云端 GPU 拼接巨幅 HDR 全景。
- **04-05** [Share Your Science: Using Virtual Reality to Optimize User Experience](https://developer.nvidia.com/blog/share-your-science-using-virtual-reality-to-optimize-user-experience/) — 科研分享：EASE VR 用 GPU 和实时分析优化 VR 用户体验。
- **04-06** [NVIDIA Announcements at the 2016 GPU Technology Conference](https://developer.nvidia.com/blog/nvidia-announcements-at-2016-gpu-technology-conference/) — GTC 2016 主题演讲发布汇总（P100、DGX-1 等）。
- **04-06** [Optimizing Recurrent Neural Networks in cuDNN 5](https://developer.nvidia.com/blog/optimizing-recurrent-neural-networks-cudnn-5/) — cuDNN 5 中的 RNN 优化（LSTM/GRU 加速）。
- **04-06** [Share Your Science: GPU-Accelerated 3D Oil Painting Simulation](https://developer.nvidia.com/blog/share-your-science-gpu-accelerated-3d-oil-painting-simulation/) — 科研分享：Adobe 用 GPU 做实时 3D 油画模拟。
- **04-06** [Share Your Science: Real-Time Facial Reenactment of YouTube Videos](https://developer.nvidia.com/blog/share-your-science-real-time-facial-reenactment-of-youtube-videos/) — 科研分享：斯坦福实时重演 YouTube 视频中的人脸表情。
- **04-06** [Share Your Science: The Future of Facial Recognition for Video Surveillance](https://developer.nvidia.com/blog/share-your-science-the-future-of-facial-recognition-for-video-surveillance/) — 科研分享：Herta Security 谈视频监控人脸识别的未来。
- **04-07** [Baidu Collaborates with Peel for Voice-Controlled Smart Home Products](https://developer.nvidia.com/blog/baidu-collaborates-with-peel-for-voice-controlled-smart-home-products/) — Peel 智能家居采用百度 Deep Speech 语音技术。
- **04-07** [Fast Multi-GPU collectives with NCCL](https://developer.nvidia.com/blog/fast-multi-gpu-collectives-nccl/) — NCCL：高性能多 GPU 集合通信库发布。
- **04-07** [Share Your Science: Robots Thinking More Like Humans with Deep Reinforcement Learning](https://developer.nvidia.com/blog/robots-thinking-more-like-humans-with-deep-reinforcement-learning/) — 科研分享：Pieter Abbeel 用深度强化学习让机器人像人一样思考。
- **04-08** [Automatic Colorization of Grayscale Images](https://developer.nvidia.com/blog/automatic-image-colorization-of-grayscale-images/) — 芝加哥丰田技术研究所用深度学习自动为黑白照片上色。
- **04-11** [Share Your Science: Orthopedic Virtual Reality Surgical Simulation Platform](https://developer.nvidia.com/blog/share-your-science-orthopedic-virtual-reality-surgical-simulation-platform/) — 科研分享：OSSO VR 打造骨科手术 VR 训练平台。
- **04-12** [First Emotionally Intelligent Speaker Trained on GPUs](https://developer.nvidia.com/blog/first-emotionally-intelligent-speaker-trained-on-gpus/) — 港科大用 GPU 训练能感知情绪的音箱 MoodBox。
- **04-14** [Detecting and Labeling Diseases in Chest X-Rays with Deep Learning](https://developer.nvidia.com/blog/detecting-and-labeling-diseases-in-chest-x-rays-with-deep-learning/) — NIH 用深度学习自动标注胸片中的疾病。
- **04-15** [Share Your Science: Leveraging Deep Learning for Personalized Drug Treatment Recommendations](https://developer.nvidia.com/blog/share-your-science-leveraging-deep-learning-for-personalized-drug-treatment-recommendations/) — 科研分享：洛杉矶儿童医院用深度学习推荐个性化用药。
- **04-18** [Virtual 3D Teleportation in Real Time with NVIDIA GPUs](https://developer.nvidia.com/blog/virtual-3d-teleportation-in-real-time-with-nvidia-gpus/) — 微软 Holoportation：用 GPU 实现实时 3D 远程“传送”。
- **04-19** [Share Your Science: Creating Volumetric Video of Real People in Virtual Reality](https://developer.nvidia.com/blog/share-your-science-creating-volumetric-video-of-real-people-in-virtual-reality/) — 科研分享：8i 为 VR 生成真人体积视频。
- **04-21** [AI-Powered Robotic Cameraman Tracks Moving Objects](https://developer.nvidia.com/blog/ai-powered-robotic-cameraman-tracks-moving-objects/) — Raven：自动跟踪目标的 AI 摄像机云台。
- **04-22** [Developer Voices](https://developer.nvidia.com/blog/weekly-social-roundup-8/) — 开发者社交媒体动态精选。
- **04-25** [Assessing Traumatic Brain Injuries with Deep Learning](https://developer.nvidia.com/blog/assessing-traumatic-brain-injuries-with-deep-learning/) — Neural Analytics 用深度学习评估脑震荡。
- **04-26** [Algorithm Achieves Better Accuracy Than Humans at Reading Lips](https://developer.nvidia.com/blog/algorithm-achieves-better-accuracy-than-humans-at-reading-lips/) — 东英吉利大学的唇读算法准确率超过人类。
- **04-27** [OpenAI Creates a Gym to Train Your AI](https://developer.nvidia.com/blog/openai-creates-a-gym-to-train-your-ai/) — OpenAI 发布强化学习工具包 Gym。
- **04-27** [Share Your Science: Finding Interesting Statistics from Massive Datasets](https://developer.nvidia.com/blog/share-your-science-finding-interesting-statistics-from-massive-datasets/) — 科研分享：佐治亚理工用 GPU 计算大规模图的介数中心性。
- **04-27** [Train Your Reinforcement Learning Agents at the OpenAI Gym](https://developer.nvidia.com/blog/train-reinforcement-learning-agents-openai-gym/) — 用 OpenAI Gym 训练强化学习智能体。
- **04-29** [Creating Realistic Materials for the Hyundai Genesis](https://developer.nvidia.com/blog/creating-realistic-materials-for-the-hyundai-genesis/) — 现代汽车用 GPU 设计软件为 Genesis 创建逼真虚拟材质。

## 5 月（18 篇）

- **05-02** [GPU-Accelerated Model Reveals Details of Nuclear Fission](https://developer.nvidia.com/blog/gpu-accelerated-model-details-nuclear-fission/) — GPU 加速模型揭示核裂变细节。
- **05-03** [AI-Powered Flying Camera to Replace Your Selfie Stick](https://developer.nvidia.com/blog/ai-powered-flying-camera-to-replace-your-selfie-stick/) — 零零科技发布 AI 跟拍飞行相机 Hover Camera。
- **05-05** [Accelerate Recommender Systems with GPUs](https://developer.nvidia.com/blog/accelerate-recommender-systems-with-gpus/) — IBM 用 GPU 加速推荐系统（矩阵分解）。
- **05-06** [Developer Voices](https://developer.nvidia.com/blog/weekly-social-roundup-from-twitter/) — 开发者社交媒体动态精选。
- **05-09** [Share Your Science: Visualizing Protein Structures with High Performance Computing](https://developer.nvidia.com/blog/share-your-science-visualizing-protein-structures-with-high-performance-computing/) — 科研分享：莫纳什大学用 HPC 可视化蛋白质结构。
- **05-10** [Scientists Gather at University of Delaware for OpenACC Hackathon](https://developer.nvidia.com/blog/scientists-gather-at-university-of-delaware-for-openacc-hackathon/) — 特拉华大学举办 OpenACC 黑客松。
- **05-11** [Amazon Releases Open-Source Deep Learning Software](https://developer.nvidia.com/blog/amazon-releases-open-source-deep-learning-software/) — Amazon 开源深度学习软件 DSSTNE。
- **05-12** [Fast Spectral Graph Partitioning on GPUs](https://developer.nvidia.com/blog/fast-spectral-graph-partitioning-gpus/) — 在 GPU 上快速进行谱图划分。
- **05-13** [Share Your Science: Training a Machine to Answer Questions About Images](https://developer.nvidia.com/blog/share-your-science-training-a-machine-to-answer-questions-about-images/) — 科研分享：弗吉尼亚理工用深度学习做视觉问答（VQA）。
- **05-16** [New App Automatically Identifies Your Best Photos](https://developer.nvidia.com/blog/new-app-automatically-identifies-your-best-photos/) — EyeEm 应用 The Roll 自动挑出你的最佳照片。
- **05-17** [New Service Uses Artificial Intelligence to Keep Your Kids Safe Online](https://developer.nvidia.com/blog/new-service-uses-artificial-intelligence-to-keep-your-kids-safe-online/) — Bark 用 AI 监控儿童网络安全。
- **05-18** [Adobe Adds ‘Shazam for Fonts’ Tool to Photoshop](https://developer.nvidia.com/blog/adobe-adds-shazam-for-fonts-tool-to-photoshop/) — Photoshop 加入以图识字体的“字体版 Shazam”。
- **05-19** [Cleaning Up Radioactive Waste from World War II With Supercomputing](https://developer.nvidia.com/blog/cleaning-up-radioactive-waste-from-world-war-ii-with-supercomputing/) — 用超算辅助清理二战遗留的汉福德核废料。
- **05-20** [Share Your Science: Visualizing 200M Cybersecurity Alerts Daily with GPUs](https://developer.nvidia.com/blog/share-your-science-visualizing-200m-cybersecurity-alerts-daily-with-gpus/) — 科研分享：埃森哲实验室用 GPU 每天可视化 2 亿条网络安全告警。
- **05-25** [“Fitbit for Cows” Uses Deep Learning to Provide Insights for Dairy Farmers](https://developer.nvidia.com/blog/fitbit-for-cows-uses-deep-learning-to-provide-insights-for-dairy-farmers/) — “奶牛版 Fitbit”用深度学习帮助奶农。
- **05-26** [Open-Access Visual Search Tool for Satellite Imagery](https://developer.nvidia.com/blog/open-access-visual-search-tool-for-satellite-imagery/) — CMU 推出开放的卫星图像视觉搜索工具 Terrapattern。
- **05-27** [Share Your Science: High Performance Computing for Network Intelligence](https://developer.nvidia.com/blog/share-your-science-high-performance-computing-for-network-intelligence/) — 科研分享：思科用 GPU 与深度学习做网络智能。
- **05-30** [Easily Build Your First Movie Recommender System](https://developer.nvidia.com/blog/easily-build-your-first-movie-recommender-system/) — 轻松搭建第一个电影推荐系统（Siraj Raval 教程）。

## 6 月（22 篇）

- **06-01** [Deep Learning Helps Transfer Famous Artistic Styles to Videos](https://developer.nvidia.com/blog/deep-learning-helps-transfer-famous-artistic-styles-to-videos/) — 深度学习把名画风格迁移到视频上。
- **06-01** [Reshaping the Light on Extreme Diameter Telescopes with GPUs](https://developer.nvidia.com/blog/reshaping-the-light-on-extreme-diameter-telescopes-with-gpus/) — 用 GPU 做超大型望远镜的自适应光学校正。
- **06-02** [Smart Home Hub Brings Artificial Intelligence Into Your Home](https://developer.nvidia.com/blog/smart-home-hub-brings-artificial-intelligence-into-your-home/) — AI 智能家居中枢可识别家庭成员。
- **06-03** [Share Your Science: Simulating Smoke Propagation in Real-Time with OpenACC](https://developer.nvidia.com/blog/simulating-smoke-propagation-in-real-time-with-openacc/) — 科研分享：于利希研究中心用 OpenACC 实时模拟烟雾扩散。
- **06-03** [Stanford’s Social Robot ‘Jackrabbot’ Seeks to Understand Pedestrian Behavior](https://developer.nvidia.com/blog/stanfords-social-robot-jackrabbot-seeks-to-understand-pedestrian-behavior/) — 斯坦福社交机器人 Jackrabbot 学习行人行为。
- **06-07** [Analyzing Scientific Data from Mars with Deep Learning](https://developer.nvidia.com/blog/analyzing-scientific-data-from-mars-with-deep-learning/) — 用深度学习分析火星科学数据。
- **06-09** [Artificial Intelligence System Comprehends Text Like Humans Do](https://developer.nvidia.com/blog/artificial-intelligence-system-comprehends-text-like-humans-do/) — Maluuba 的阅读理解系统接近人类水平。
- **06-10** [Share Your Science: Machine Learning Helps Fortune 500 Companies Hunt Cyber Attacks and Outages](https://developer.nvidia.com/blog/share-your-science-machine-learning-helps-fortune-500-companies-hunt-cyber-attacks-and-outages/) — 科研分享：Graphistry 用 GPU 和机器学习帮大企业排查网络攻击。
- **06-15** [Artificial Intelligence Helping to Ensure Humanity’s Future Food Supply](https://developer.nvidia.com/blog/artificial-intelligence-helping-to-ensure-humanitys-future-food-supply/) — 用 AI 保障人类未来的粮食供应。
- **06-16** [New App Uses Deep Learning to Suggest Emojis](https://developer.nvidia.com/blog/new-app-uses-deep-learning-to-suggest-emojis/) — Dango 用神经网络推荐表情符号。
- **06-17** [Autonomous Robot Starts Work as Office Manager](https://developer.nvidia.com/blog/autonomous-robot-starts-work-as-office-manager/) — 自主机器人 Betty 在英国担任办公室管理员。
- **06-19** [Production Deep Learning with NVIDIA GPU Inference Engine](https://developer.nvidia.com/blog/production-deep-learning-nvidia-gpu-inference-engine/) — GPU 推理引擎 GIE（后更名 TensorRT）用于生产部署。
- **06-20** [NVIDIA Announces New Deep Learning Software for Developers](https://developer.nvidia.com/blog/nvidia-announces-new-deep-learning-software-for-developers/) — ISC/ICML 2016 前发布三款深度学习软件。
- **06-22** [Uncovering Treatments for Addiction and Depression with GPU-Accelerated Supercomputing](https://developer.nvidia.com/blog/uncovering-treatments-for-addiction-and-depression-with-gpu-accelerated-supercomputing/) — 康奈尔用 Titan 研究成瘾与抑郁的治疗靶点。
- **06-23** [Deep Learning System Improves Breast Cancer Detection](https://developer.nvidia.com/blog/deep-learning-system-improves-breast-cancer-detection/) — 哈佛与 BIDMC 用深度学习提高乳腺癌病理检测准确率。
- **06-24** [Artificial Intelligence System Predicts Human Interactions](https://developer.nvidia.com/blog/artificial-intelligence-system-predicts-human-interactions/) — MIT CSAIL 系统通过观看视频预测人类互动。
- **06-27** [MIT Researchers Created Eye-Tracking Solution For Your Smartphone](https://developer.nvidia.com/blog/mit-researchers-created-eye-tracking-solution-for-your-smartphone/) — MIT 用深度学习实现手机端眼动追踪。
- **06-27** [NVIDIA Docker: GPU Server Application Deployment Made Easy](https://developer.nvidia.com/blog/nvidia-docker-gpu-server-application-deployment-made-easy/) — NVIDIA Docker：简化 GPU 服务器应用部署。
- **06-28** [Ford Using Deep Learning for Lane Detection](https://developer.nvidia.com/blog/ford-research-using-deep-learning-for-lane-detection/) — 福特用深度学习做亚厘米级车道检测。
- **06-29** [Saving Earth’s Coral Reefs with Deep Learning](https://developer.nvidia.com/blog/saving-earths-coral-reefs-with-deep-learning/) — 用深度学习监测珊瑚礁健康。
- **06-30** [Facebook and CUDA Accelerate Deep Learning Research](https://developer.nvidia.com/blog/facebook-and-cuda-accelerate-deep-learning-experimentation/) — Facebook 开源基于 CUDA 的深度学习研究工具（Torchnet）。
- **06-30** [Pinterest Introduces the Future of Visual Search](https://developer.nvidia.com/blog/pinterest-introduces-the-future-of-visual-search/) — Pinterest 推出拍照找同款的视觉搜索。

## 7 月（17 篇）

- **07-05** [New Deep Learning Method Enhances Your Selfies](https://developer.nvidia.com/blog/new-deep-learning-method-enhances-your-selfies/) — Adobe 与港中文用深度学习自动抠图美化自拍。
- **07-06** [Meet Laconia: Michigan State’s New Supercomputer](https://developer.nvidia.com/blog/meet-laconia-michigan-states-new-supercomputer/) — 密歇根州立大学发布新超算 Laconia。
- **07-06** [Teaching an AI to Detect Key Actors in Multi-person Videos](https://developer.nvidia.com/blog/teaching-an-ai-to-detect-key-actors-in-multi-person-videos/) — Google 与斯坦福教模型识别多人视频中的关键人物。
- **07-07** [Applications Open: Compute the Cure Research Grant](https://developer.nvidia.com/blog/applications-open-compute-the-cure-research-grant/) — NVIDIA 基金会 Compute the Cure 癌症研究资助开放申请。
- **07-11** [DIY Cat Stopper Sprinkler System](https://developer.nvidia.com/blog/diy-cat-stopper-sprinkler-system/) — NVIDIA 工程师做的智能洒水器驱赶邻居的猫。
- **07-11** [GPU-Accelerated Black Hole Simulations](https://developer.nvidia.com/blog/gpu-accelerated-black-hole-simulations/) — 用 GPU 加速黑洞并合模拟（LIGO 引力波）。
- **07-13** [Using Sketches to Search for Products Online](https://developer.nvidia.com/blog/using-sketches-to-search-for-products-online/) — 伦敦玛丽女王大学：用草图搜索商品。
- **07-14** [Meet the New Tesla-Accelerated Supercomputer at Michigan State University](https://developer.nvidia.com/blog/meet-the-new-tesla-accelerated-supercomputer-at-michigan-state-university/) — 密歇根州立大学 200 块 K80 加速的 Laconia 超算。
- **07-18** [Share Your Science: Microsoft Developing Applications for the Visually Impaired](https://developer.nvidia.com/blog/share-your-science-microsoft-developing-applications-for-the-visually-impaired/) — 科研分享：微软为视障人士开发深度学习应用。
- **07-19** [GPU-Accelerated PC Solves Complex Problems Hundreds of Times Faster Than Massive CPU-only Supercomputers](https://developer.nvidia.com/blog/gpu-accelerated-pc-solves-complex-problems-tens-of-times-faster-than-massive-cpu-only-supercomputers/) — 莫斯科大学用 GPU 台式机解题速度超 CPU 超算数百倍。
- **07-21** [World’s Fastest Commercial Drone Powered by Jetson TX1](https://developer.nvidia.com/blog/teenager-uses-jetson-tx1-to-create-worlds-fastest-commercial-drone/) — Teal：搭载 Jetson TX1、号称最快的商用无人机。
- **07-22** [Creating Virtual Reality Experiences for the NFL with GPUs](https://developer.nvidia.com/blog/creating-virtual-reality-experiences-for-the-nfl-with-gpus/) — 坦帕湾海盗队用 GPU 打造 NFL 球场 VR 体验。
- **07-26** [Assisting Farmers with Artificial Intelligence](https://developer.nvidia.com/blog/assisting-farmers-with-artificial-intelligence/) — 用 AI 帮助农民应对气候变化。
- **07-27** [Artificial Intelligence System Predicts How You Will Look With Different Hair Styles](https://developer.nvidia.com/blog/artificial-intelligence-system-predicts-how-you-will-look-with-different-hair-styles/) — AI 预测你换发型后的样子。
- **07-28** [World’s First Real-Time 3D Oil Painting Simulator](https://developer.nvidia.com/blog/worlds-first-real-time-3d-oil-painting-simulator/) — 首个实时 3D 油画模拟器。
- **07-29** [Reading Between The Threads: Shader Intrinsics](https://developer.nvidia.com/blog/reading-between-the-threads-shader-intrinsics/) — 着色器内建函数：在 shader 中使用 warp 级 shuffle 与投票。
- **07-29** [The Technology Behind the Viral Prisma Photo App](https://developer.nvidia.com/blog/the-technology-behind-the-viral-prisma-photo-app/) — 爆红应用 Prisma 背后的风格迁移技术。

## 8 月（21 篇）

- **08-02** [Build an AI Cat Chaser with Jetson TX1 and Caffe](https://developer.nvidia.com/blog/ai-cat-chaser-jetson-tx1-caffe/) — 用 Jetson TX1 和 Caffe 制作 AI 驱猫器。
- **08-02** [Video Technology Helps Pokémon Interact with Real World](https://developer.nvidia.com/blog/video-technology-helps-pokemon-interact-with-real-world/) — 视频技术让宝可梦与真实世界互动。
- **08-03** [Share Your Science: Exploring the Wonders of the World in Virtual Reality](https://developer.nvidia.com/blog/share-your-science-exploring-the-wonders-of-the-world-in-virtual-reality/) — 科研分享：realities.io 用摄影测量做 VR 实景。
- **08-04** [Baidu Launches Augmented Reality Platform for Smartphones](https://developer.nvidia.com/blog/baidu-launches-augmented-reality-platform-for-smartphones/) — 百度发布手机 AR 平台 DuSee。
- **08-05** [Tracking the Endangered African Grevy’s Zebra with Deep Learning](https://developer.nvidia.com/blog/tracking-the-endangered-african-grevy-zebra-with-deep-learning/) — 用深度学习追踪濒危细纹斑马。
- **08-08** [NVIDIA Data Center GPU Manager Simplifies Cluster Administration](https://developer.nvidia.com/blog/nvidia-data-center-gpu-manager-cluster-administration/) — 数据中心 GPU 管理器 DCGM 简化集群管理。
- **08-11** [Deep Learning for Object Detection with DIGITS](https://developer.nvidia.com/blog/deep-learning-object-detection-digits/) — DIGITS 4 发布，新增目标检测工作流。
- **08-11** [DetectNet: Deep Neural Network for Object Detection in DIGITS](https://developer.nvidia.com/blog/detectnet-deep-neural-network-object-detection-digits/) — DetectNet：DIGITS 中的目标检测网络详解。
- **08-11** [Facial Recognition Software Helping Caterpillar Identify Sleepy Operators](https://developer.nvidia.com/blog/facial-recognition-software-helping-caterpillar-identify-sleepy-operators/) — 卡特彼勒用人脸识别发现疲劳驾驶的矿车司机。
- **08-12** [Advanced Real-Time Visualization for Robotic Heart Surgery](https://developer.nvidia.com/blog/advanced-real-time-visualization-for-robotic-heart-surgery/) — 哈佛用 GPU 为机器人心脏手术做实时体渲染。
- **08-15** [Artificial Intelligence Chatbot Remembers Anything For You](https://developer.nvidia.com/blog/artificial-intelligence-chatbot-remembers-anything-for-you/) — 聊天机器人 Wonder 帮你记住任何事。
- **08-16** [GPU-Accelerated Robot Wins Amazon Warehouse Challenge](https://developer.nvidia.com/blog/gpu-accelerated-robot-wins-amazon-warehouse-challenge/) — GPU 加速的机器人赢得亚马逊仓储拣货挑战赛。
- **08-17** [End-to-End Deep Learning for Self-Driving Cars](https://developer.nvidia.com/blog/deep-learning-self-driving-cars/) — 端到端自动驾驶：用 CNN 从摄像头像素直接输出方向盘指令（PilotNet）。
- **08-18** [Deep Learning and Satellite Data Helping Map Poverty](https://developer.nvidia.com/blog/deep-learning-and-satellite-data-helping-map-poverty/) — 斯坦福用卫星数据和深度学习绘制贫困地图。
- **08-19** [Share Your Science: Using Deep Learning to Automatically Detect Geophysical Features](https://developer.nvidia.com/blog/share-your-science-using-deep-learning-to-automatically-detect-geophysical-features/) — 科研分享：MIT 与壳牌用深度学习自动检测地球物理特征。
- **08-23** [Mobile App Helps Find Furniture You See in the Real World](https://developer.nvidia.com/blog/mobile-app-helps-find-furniture-you-see-in-the-real-world/) — 拍照识别家具并找到购买渠道的应用。
- **08-24** [GPU Technology Conference 2017: Call for Submissions Now Open](https://developer.nvidia.com/blog/gpu-technology-conference-2017-call-for-submissions-now-open/) — GTC 2017 征稿开始。
- **08-25** [GPUs Help Cut Siri’s Error Rate by Half](https://developer.nvidia.com/blog/gpus-help-cut-siris-error-rate-by-half/) — 苹果用 GPU 深度学习让 Siri 错误率减半。
- **08-26** [Deep Learning to Unlock Mysteries of Parkinson’s Disease](https://developer.nvidia.com/blog/deep-learning-to-unlock-mysteries-of-parkinsons-disease/) — 澳大利亚国立大学用深度学习研究帕金森病。
- **08-30** [High School Student Using Artificial Intelligence to Fight Breast Cancer](https://developer.nvidia.com/blog/high-school-student-using-artificial-intelligence-to-fight-breast-cancer/) — 高中生用 AI 检测乳腺癌的课堂项目。
- **08-31** [Exploring the SpaceNet Dataset Using DIGITS](https://developer.nvidia.com/blog/exploring-spacenet-dataset-using-digits/) — 用 DIGITS 探索 SpaceNet 卫星图像数据集。

## 9 月（26 篇）

- **09-01** [Share Your Science: Analyzing Human Brain Connectivity with GPUs](https://developer.nvidia.com/blog/share-your-science-analyzing-human-brain-connectivity-with-gpus/) — 科研分享：牛津用 GPU 加速人脑连接组分析。
- **09-02** [GPUs Help Find a Massive New Reef Hiding Behind Great Barrier Reef](https://developer.nvidia.com/blog/gpus-help-find-a-massive-new-reef-hiding-behind-great-barrier-reef/) — 澳大利亚科学家借助 GPU 在大堡礁后发现大型新礁体。
- **09-06** [Artificial Intelligence Helps Grade Exams 90% Faster](https://developer.nvidia.com/blog/artificial-intelligence-helps-grade-exams-90-faster/) — 伯克利助教开发的 AI 让阅卷快 90%（Gradescope）。
- **09-07** [Share Your Science: Improving the Geolocation Accuracy of Aerial and Orbital Imagery with GPUs](https://developer.nvidia.com/blog/share-your-science-improving-the-geolocation-accuracy-of-aerial-and-orbital-imagery-with-gpus/) — 科研分享：橡树岭用 GPU 提高航空/卫星图像的地理定位精度。
- **09-08** [Deep Learning May Soon Assist Pro Football Coaches](https://developer.nvidia.com/blog/deep-learning-may-soon-assist-pro-football-coaches/) — 俄勒冈州立大学训练神经网络理解橄榄球战术。
- **09-08** [Deep Learning in a Nutshell: Reinforcement Learning](https://developer.nvidia.com/blog/deep-learning-nutshell-reinforcement-learning/) — 深度学习概览（四）：强化学习。
- **09-12** [JetPack 2.3 with TensorRT Doubles Jetson TX1 Deep Learning Inference](https://developer.nvidia.com/blog/jetpack-doubles-jetson-tx1-deep-learning-inference/) — JetPack 2.3 引入 TensorRT，Jetson TX1 推理性能翻倍。
- **09-12** [Latest NVIDIA JetPack Developer Tools Will Double Your Deep Learning Performance](https://developer.nvidia.com/blog/latest-nvidia-jetson-developer-tools-will-double-your-deep-learning-performance/) — 新版 JetPack 开发工具让深度学习推理性能翻倍。
- **09-12** [New Pascal GPUs Accelerate Inference in the Data Center](https://developer.nvidia.com/blog/new-pascal-gpus-accelerate-inference-in-the-data-center/) — Pascal 新 GPU（P4/P40）加速数据中心推理。
- **09-13** [New Update to the NVIDIA Deep Learning SDK Now Help Accelerate Inference](https://developer.nvidia.com/blog/new-updates-to-the-nvidia-deep-learning-sdk-now-helps-accelerate-inference/) — 深度学习 SDK 更新：GIE 正式更名为 TensorRT。
- **09-13** [NVIDIA Helping Developers Get Started with Deep Learning](https://developer.nvidia.com/blog/nvidia-helping-developers-get-started-with-deep-learning/) — NVIDIA 帮助开发者入门深度学习（DLI 培训等）。
- **09-13** [Using Virtual Reality at the IBM Watson Image Recognition Hackathon](https://developer.nvidia.com/blog/using-virtual-reality-at-the-ibm-watson-image-recognition-hackathon/) — IBM Watson 图像识别黑客松中的 VR 应用。
- **09-14** [Rover Trained on GPUs Wins $750k at NASA’s Autonomous Robotics Challenge](https://developer.nvidia.com/blog/rover-trained-on-gpus-wins-750k-at-nasas-autonomous-robotics-challenge/) — GPU 训练的漫游车赢得 NASA 自主机器人挑战赛 75 万美元。
- **09-15** [Artificial Intelligence Software Easily Generates Digital Art](https://developer.nvidia.com/blog/artificial-intelligence-software-easily-generates-digital-art/) — Adobe 与伯克利用 GAN 根据涂鸦生成数字艺术（iGAN）。
- **09-15** [Microsoft’s Voice Recognition Technology Almost as Accurate as Humans](https://developer.nvidia.com/blog/microsofts-voice-recognition-technology-almost-as-accurate-as-humans/) — 微软语音识别借助 Tesla M40 接近人类准确率。
- **09-16** [Find Furniture You Love with Houzz’s New Visual Recognition Tool](https://developer.nvidia.com/blog/find-furniture-you-love-with-houzzs-new-visual-recognition-tool/) — Houzz 推出视觉识别工具帮助找家具。
- **09-20** [Etsy Buys Artificial Intelligence Startup to Enhance Search Capabilities](https://developer.nvidia.com/blog/etsy-buys-artificial-intelligence-startup-to-enhance-search-capabilities/) — Etsy 收购 GPU 搜索初创公司 Blackbird。
- **09-21** [Rapid Registration of Aerial and Orbital Imagery](https://developer.nvidia.com/blog/rapid-registraion-aerial-orbital-imagery/) — 快速配准航拍与卫星图像（橡树岭）。
- **09-21** [Share Your Science: Accelerating Aircraft Design on the Cloud](https://developer.nvidia.com/blog/share-your-science-accelerating-aircraft-design-on-the-cloud/) — 科研分享：Elixir Aircraft 在云端加速飞机设计。
- **09-22** [Machine Learning is Helping Change the Solar Industry](https://developer.nvidia.com/blog/machine-learning-is-helping-change-the-solar-industry/) — PowerScout 用机器学习预测哪些家庭会买太阳能板。
- **09-26** [The Intersection of Large-Scale Graph Analytics and Deep Learning](https://developer.nvidia.com/blog/intersection-large-scale-graph-analytics-deep-learning/) — 大规模图分析与深度学习的结合。
- **09-26** [NVIDIA GameWorks Wins Grand Prize at CEDEC AWARDS 2016](https://developer.nvidia.com/blog/nvidia-gameworks-wins-grand-prize-at-cedec-awards-2016/) — NVIDIA GameWorks 获 CEDEC AWARDS 2016 大奖。
- **09-27** [Google Open-Sources Image Captioning Intelligence](https://developer.nvidia.com/blog/google-open-sources-image-captioning-intelligence/) — Google 开源图像描述生成模型。
- **09-28** [Zebra Medical Vision Wins NVIDIA’s “Inception Champion” Award](https://developer.nvidia.com/blog/zebra-medical-vision-wins-nvidias-inception-champion-award/) — Zebra Medical Vision 获 NVIDIA“Inception 冠军”奖。
- **09-29** [Share Your Science: Calculating High-Accuracy Molecular Energies With GPUs](https://developer.nvidia.com/blog/share-your-science-calculating-high-accuracy-molecular-energies-with-gpus/) — 科研分享：用 OpenACC 和 GPU 计算高精度分子能量。
- **09-30** [Deep Learning Helps iHeartRadio Personalize Music Recommendations](https://developer.nvidia.com/blog/deep-learning-helps-iheartradio-personalize-music-recommendations/) — iHeartRadio 用深度学习个性化音乐推荐。

## 10 月（17 篇）

- **10-03** [Logitech’s New Webcam Includes Dynamic Background Removal Feature](https://developer.nvidia.com/blog/logitechs-new-webcam-includes-dynamic-background-removal-feature/) — 罗技新摄像头支持动态背景去除。
- **10-04** [Lose It!’s New Food Recognition App Counts Calories](https://developer.nvidia.com/blog/lose-its-new-food-recognition-app-counts-calories/) — Lose It! 拍照识别食物计算卡路里。
- **10-06** [Imperial College Leveraging Deep Learning in Cybathlon’s Brain-Computer Interface Race](https://developer.nvidia.com/blog/imperial-college-leveraging-deep-learning-in-cybathlons-brain-computer-interface-race/) — 帝国理工在 Cybathlon 脑机接口比赛中使用深度学习。
- **10-07** [Tackling Ebola With GPUs](https://developer.nvidia.com/blog/researchers-are-tackling-ebola-with-gpus/) — 用 Blue Waters 超算研究埃博拉病毒。
- **10-11** [NVIDIA Jetson Takes to the Course and Classroom](https://developer.nvidia.com/blog/nvidia-jetson-takes-to-the-course-and-classroom/) — Jetson 赞助 F1/10 自动驾驶赛车比赛与课堂教学。
- **10-12** [Meet the GPU-Accelerated Latte-Making Robot](https://developer.nvidia.com/blog/meet-the-gpu-accelerated-latte-making-robot/) — 康奈尔机器人学习做拿铁咖啡。
- **10-13** [KLM Royal Dutch Airlines Using AI to Boost Customer Service](https://developer.nvidia.com/blog/klm-royal-dutch-airlines-using-ai-to-boost-customer-service/) — 荷航用 AI 提升社交媒体客服效率。
- **10-17** [Deep Learning and ROS Collide to Bring New Levels of Autonomy to Robots](https://developer.nvidia.com/blog/deep-learning-and-ros-collide-to-bring-new-levels-of-autonomy-to-robots/) — ROSCon：深度学习与 ROS 结合提升机器人自主性。
- **10-18** [Autonomous Drone Hunts Down Rogue Drones From the Sky](https://developer.nvidia.com/blog/autonomous-drone-hunts-down-rogue-drones-from-the-sky/) — Jetson 驱动的无人机用网捕获非法无人机。
- **10-19** [Mixed-Precision Programming with CUDA 8](https://developer.nvidia.com/blog/mixed-precision-programming-cuda-8/) — CUDA 8 混合精度编程：FP16 与 INT8 点积指令。
- **10-19** [Share Your Science: GPUs Help Provide Insight on the Secrets of Solar Wind](https://developer.nvidia.com/blog/share-your-science-gpus-help-provide-insight-on-the-secrets-of-solar-wind/) — 科研分享：伯克利用 GPU 研究太阳风。
- **10-20** [Texas A&M Launches New GPU-Accelerated Supercomputer](https://developer.nvidia.com/blog/texas-am-launches-new-gpu-accelerated-supercomputer/) — 德州农工大学上线新 GPU 超算。
- **10-21** [Facial Recognition as a Service for Businesses](https://developer.nvidia.com/blog/facial-recognition-as-a-service-for-businesses/) — 俄罗斯 NTechLab 推出企业人脸识别服务 FindFace.Pro。
- **10-26** [Analyzing Video Content to Display Related Advertisements](https://developer.nvidia.com/blog/analyzing-video-content-to-display-related-advertisements/) — 台湾初创 Viscovery 分析视频内容投放相关广告。
- **10-27** [AI-Powered ‘Nightmare Machine’ Generates Horrifying Images](https://developer.nvidia.com/blog/ai-powered-nightmare-machine-generates-horrifying-images/) — MIT“噩梦机器”生成恐怖图像。
- **10-28** [Automated Analysis of Disaster Damage](https://developer.nvidia.com/blog/automated-analysis-of-disaster-damage/) — 普渡大学用深度学习快速评估灾害损毁。
- **10-31** [AI-Powered Crib Cam Monitors Your Baby](https://developer.nvidia.com/blog/ai-powered-crib-cam-monitors-your-baby/) — BabbyCam：AI 婴儿监视器。

## 11 月（15 篇）

- **11-02** [Supercomputer Helps Understand How Jupiter Evolved](https://developer.nvidia.com/blog/supercomputer-helps-understand-how-jupiter-evolved/) — 苏黎世用超算模拟木星演化。
- **11-03** [Deep Learning in Aerial Systems Using Jetson](https://developer.nvidia.com/blog/deep-learning-in-aerial-systems-jetson/) — 在无人机系统上用 Jetson 部署深度学习。
- **11-03** [Virtual Agent Understands Your Social Cues](https://developer.nvidia.com/blog/virtual-agent-understands-your-social-cues/) — CMU 社交感知虚拟助手 S.A.R.A.。
- **11-04** [AI Camera Might One Day Detect Lies Better Than a Polygraph](https://developer.nvidia.com/blog/ai-camera-might-one-day-detect-lies-better-than-a-polygraph/) — 俄罗斯 Fraudoscope 用摄像头算法测谎。
- **11-04** [Restb.ai Offers Custom Computer Vision as a Service](https://developer.nvidia.com/blog/restb-ai-offers-custom-computer-vision-as-a-service/) — Restb.ai 提供定制计算机视觉服务。
- **11-07** [New Compiler Features in CUDA 8](https://developer.nvidia.com/blog/new-compiler-features-cuda-8/) — CUDA 8 编译器新特性：编译加速、扩展 lambda 等。
- **11-10** [A Startup is Automating Home Insurance Quotes With AI](https://developer.nvidia.com/blog/a-startup-is-automating-home-insurance-quotes-with-ai/) — Cape Analytics 用 AI 自动化房屋保险报价。
- **11-10** [Image Segmentation Using DIGITS 5](https://developer.nvidia.com/blog/image-segmentation-using-digits-5/) — DIGITS 5 发布：支持图像分割。
- **11-11** [Citi Ventures Invests in Real-Time Fraud Prevention Startup](https://developer.nvidia.com/blog/citi-ventures-invests-in-real-time-fraud-prevention-startup/) — 花旗投资实时反欺诈初创 Feedzai。
- **11-18** [Lip Reading AI More Accurate Than Humans](https://developer.nvidia.com/blog/lip-reading-ai-more-accurate-than-humans/) — DeepMind 与牛津的唇读 AI 超过专业人员。
- **11-21** [Winning Team Sets Record at SC16 Student Cluster Competition](https://developer.nvidia.com/blog/winning-team-sets-record-at-sc16-student-cluster-competition/) — 中国科大用 16 块 GPU 在 SC16 学生集群竞赛创纪录夺冠。
- **11-22** [Developing an Autonomous Bot is a Walk in the Park](https://developer.nvidia.com/blog/developing-an-autonomous-bot-is-a-walk-in-the-park/) — 日本筑波机器人自主行走挑战赛。
- **11-28** [Turn Your Selfie Into Realistic VR Avatar](https://developer.nvidia.com/blog/turn-your-selfie-into-realistic-vr-avatar/) — ObEN 用 AI 从自拍生成逼真 VR 头像。
- **11-29** [Share Your Science: Understanding Cancer Biology with GPUs](https://developer.nvidia.com/blog/share-your-science-understanding-cancer-biology-with-gpus/) — 科研分享：TGen 用 GPU 研究癌症生物学。
- **11-30** [Artificial Intelligence Generates Christmas Song From Holiday Image](https://developer.nvidia.com/blog/artificial-intelligence-generates-christmas-song-from-holiday-image/) — 多伦多大学 AI 根据图片创作并演唱圣诞歌。

## 12 月（11 篇）

- **12-01** [Disney AI System Associates Images with Sounds](https://developer.nvidia.com/blog/disneys-ai-system-associates-images-with-sounds/) — 迪士尼研究院 AI 为视频自动配音效。
- **12-05** [Shopping for Clothes is Easier with New AI-Powered Mobile App](https://developer.nvidia.com/blog/shopping-for-clothes-is-easier-with-new-ai-powered-mobile-app/) — GoFindAI：拍照找同款服装。
- **12-06** [Deep Learning Helps Yelp Identify Cover Photos](https://developer.nvidia.com/blog/deep-learning-helps-yelp-identify-cover-photos/) — Yelp 用深度学习挑选商家封面照片。
- **12-07** [Real-Time Image Moderation API](https://developer.nvidia.com/blog/real-time-image-moderation-api/) — Sightengine 实时图像审核 API。
- **12-08** [Reinventing the Hearing Aid with Deep Learning](https://developer.nvidia.com/blog/reinventing-the-hearing-aid-with-deep-learning/) — 俄亥俄州立大学用深度学习从噪声中分离语音，改进助听器。
- **12-12** [Predicting Your Brain Age From MRI Scans](https://developer.nvidia.com/blog/predicting-your-brain-age-from-mri-scans/) — 伦敦国王学院用深度学习从 MRI 预测“脑龄”。
- **12-13** [Share Your Science: The Impact of Deep Learning on Radiology](https://developer.nvidia.com/blog/share-your-science-the-impact-of-deep-learning-on-radiology/) — 科研分享：NIH 谈深度学习对放射学的影响。
- **12-14** [Beyond GPU Memory Limits with Unified Memory on Pascal](https://developer.nvidia.com/blog/beyond-gpu-memory-limits-unified-memory-pascal/) — Pascal 统一内存突破 GPU 显存容量限制（按需页迁移）。
- **12-14** [Machine Composes Harmony That Sounds Like Bach](https://developer.nvidia.com/blog/machine-composes-harmony-that-sounds-like-bach/) — 索尼 AI 生成巴赫风格的和声。
- **12-19** [Deep Learning Helps Stitch Fix Dress Customers](https://developer.nvidia.com/blog/deep-learning-helps-stitch-fix-dress-customers/) — Stitch Fix 用深度学习为客户搭配服装。
- **12-21** [Share Your Science: Predicting Healthcare Outcomes with Artificial Intelligence](https://developer.nvidia.com/blog/share-your-science-predicting-healthcare-outcomes-with-artificial-intelligence/) — 科研分享：西奈山医院用 AI 预测医疗结局。
