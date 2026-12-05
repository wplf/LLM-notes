# NVIDIA 开发者技术博客 · 2015

> 来源：developer.nvidia.com/blog。本文件 147 篇，按发布日期排列。
>
> 每篇一条：日期、原文标题（链接）、一句中文摘要。摘要依据官方摘要和开头段落，不是全文精读或翻译；数字和结论以原文为准。
>
> 返回 [总览](index.md)

## 这一年的主线

- **深度学习登场**：cuDNN、DIGITS（多 GPU 训练的图形界面）、Caffe 等框架的 GPU 加速教程出现，入门系列《Deep Learning in a Nutshell》（11 月起）开始连载。
- **CUDA 7 / 7.5**：C++11 支持、FP16、指令级性能分析；OpenACC 工具包（7 月）继续服务 HPC 用户。
- **Jetson TX1**（11 月）把深度学习推理带到嵌入式设备。
- “Share Your Science”视频栏目（11 月起）开始成批介绍 GPU 加速的科研项目。

## 1 月（1 篇）

- **01-22** [GPU Pro Tip: CUDA 7 Streams Simplify Concurrency](https://developer.nvidia.com/blog/gpu-pro-tip-cuda-7-streams-simplify-concurrency/) — GPU 小技巧：CUDA 7 的每线程默认流简化并发。

## 2 月（1 篇）

- **02-11** [GPU Pro Tip: Fast Dynamic Indexing of Private Arrays in CUDA](https://developer.nvidia.com/blog/fast-dynamic-indexing-private-arrays-cuda/) — GPU 小技巧：CUDA 中私有小数组的快速动态索引。

## 3 月（3 篇）

- **03-17** [GPU Pro Tip: Fast Histograms Using Shared Atomics on Maxwell](https://developer.nvidia.com/blog/gpu-pro-tip-fast-histograms-using-shared-atomics-maxwell/) — GPU 小技巧：在 Maxwell 上用共享内存原子操作快速计算直方图。
- **03-18** [The Power of C++11 in CUDA 7](https://developer.nvidia.com/blog/power-cpp11-cuda-7/) — CUDA 7 发布：设备代码支持 C++11。
- **03-26** [C++11 in CUDA: Variadic Templates](https://developer.nvidia.com/blog/cplusplus-11-in-cuda-variadic-templates/) — CUDA 中的 C++11：可变参数模板。

## 4 月（1 篇）

- **04-13** [Get Ready for the Low-Power Image Recognition Challenge with Jetson TK1](https://developer.nvidia.com/blog/low-power-image-recognition-challenge-jets/) — 用 Jetson TK1 备战低功耗图像识别挑战赛。

## 5 月（4 篇）

- **05-05** [GPU Pro Tip: Track MPI Calls In The NVIDIA Visual Profiler](https://developer.nvidia.com/blog/gpu-pro-tip-track-mpi-calls-nvidia-visual-profiler/) — GPU 小技巧：在 Visual Profiler 中跟踪 MPI 调用。
- **05-12** [Deep Learning for Image Understanding in Planetary Science](https://developer.nvidia.com/blog/deep-learning-image-understanding-planetary-science/) — 深度学习在行星科学图像理解中的应用。
- **05-20** [Accelerate .NET Applications with Alea GPU](https://developer.nvidia.com/blog/accelerate-net-applications-alea-gpu/) — 用 Alea GPU 加速 .NET 应用。
- **05-27** [Introduction to Neural Machine Translation with GPUs (part 1)](https://developer.nvidia.com/blog/introduction-neural-machine-translation-with-gpus/) — 神经机器翻译入门（一）：Kyunghyun Cho 讲统计机器翻译与神经方法。

## 6 月（6 篇）

- **06-02** [GPU-Accelerated R in the Cloud with Teraproc Cluster-as-a-Service](https://developer.nvidia.com/blog/gpu-accelerated-r-cloud-teraproc-cluster-service/) — 用 Teraproc 集群即服务在云端运行 GPU 加速的 R。
- **06-09** [Graph Coloring: More Parallelism for Incomplete-LU Factorization](https://developer.nvidia.com/blog/graph-coloring-more-parallelism-for-incomplete-lu-factorization/) — 图着色：为不完全 LU 分解挖掘更多并行性。
- **06-10** [GPU Pro Tip: Lerp Faster in C++](https://developer.nvidia.com/blog/lerp-faster-cuda/) — GPU 小技巧：用 C++ 更快地做线性插值（lerp）。
- **06-14** [Introduction to Neural Machine Translation with GPUs (Part 2)](https://developer.nvidia.com/blog/introduction-neural-machine-translation-gpus-part-2/) — 神经机器翻译入门（二）：编码器-解码器与 RNN。
- **06-23** [MapD: Massive Throughput Database Queries with LLVM on GPUs](https://developer.nvidia.com/blog/mapd-massive-throughput-database-queries-llvm-gpus/) — MapD：用 LLVM 在 GPU 上实现高吞吐数据库查询。
- **06-29** [GPU Pro Tip: Fast Great-Circle Distance Calculation in CUDA C++](https://developer.nvidia.com/blog/fast-great-circle-distance-calculation-cuda-c/) — GPU 小技巧：用 sinpi()/cospi() 快速计算大圆距离。

## 7 月（14 篇）

- **07-07** [Easy Multi-GPU Deep Learning with DIGITS 2](https://developer.nvidia.com/blog/easy-multi-gpu-deep-learning-digits-2/) — DIGITS 2：交互式深度学习工具支持多 GPU 训练。
- **07-08** [New Features in CUDA 7.5](https://developer.nvidia.com/blog/new-features-cuda-7-5/) — CUDA 7.5 新特性：FP16 存储、cuSPARSE GEMVI、指令级性能分析。
- **07-13** [Getting Started with OpenACC](https://developer.nvidia.com/blog/getting-started-openacc/) — OpenACC 入门四步法，配合新发布的 OpenACC Toolkit。
- **07-13** [Introducing the NVIDIA OpenACC Toolkit](https://developer.nvidia.com/blog/introducing-nvidia-openacc-toolkit/) — 发布 NVIDIA OpenACC Toolkit，为科研人员提供免费编译器与工具。
- **07-15** [Teaching a Computer to ‘See’ Galaxies in Hubble Pics](https://developer.nvidia.com/blog/teaching-a-computer-to-see-galaxies-in-hubble-pics/) — 英国团队用无监督学习识别并标注哈勃图像中的星系。
- **07-17** [GPUs Dominate ISC’15 Student Cluster Contest](https://developer.nvidia.com/blog/gpus-dominate-isc15-student-cluster-contest/) — ISC'15 学生集群竞赛：清华等用 Tesla K80 夺冠。
- **07-20** [GPU-Accelerated Cosmological Analysis on the Titan Supercomputer](https://developer.nvidia.com/blog/gpu-accelerated-cosmological-analysis-titan-supercomputer/) — 在 Titan 超算上用 GPU 加速宇宙学分析。
- **07-22** [Using GPUs to Accelerate Epidemic Forecasting](https://developer.nvidia.com/blog/gpus-accelerate-epidemic-forecasting/) — 兰卡斯特大学用 GPU 加速传染病预测。
- **07-23** [Future of Data Science Looks Spectacular](https://developer.nvidia.com/blog/future-of-data-science-looks-spectacular/) — 澳大利亚 Data Arena 用 Quadro 做沉浸式 3D 数据可视化。
- **07-23** [Real-Time Epidemic Forecasting is Now a Reality](https://developer.nvidia.com/blog/real-time-epidemic-forecasting-is-now-a-reality/) — 用 GPU 实现实时传染病预测。
- **07-26** [Introduction to Neural Machine Translation with GPUs (part 3)](https://developer.nvidia.com/blog/introduction-neural-machine-translation-gpus-part-3/) — 神经机器翻译入门（三）：注意力机制。
- **07-30** [Leveraging OpenACC to Compute High-Accuracy Molecular Energies](https://developer.nvidia.com/blog/leveraging-openacc-compute-high-accuracy-molecular-energies/) — 用 OpenACC 计算高精度分子能量（奥胡斯大学访谈）。
- **07-31** [Augmented Reality Sandbox](https://developer.nvidia.com/blog/augmented-reality-sandbox/) — 增强现实沙盘：GeForce 实时投影地形与水流。
- **07-31** [Smart Mirror Monitors Your Face for Telltale Signs of Disease](https://developer.nvidia.com/blog/smart-mirror-monitors-your-face-for-telltale-signs-of-disease/) — Wize Mirror：用 GPU 和多种传感器从面部评估健康状况。

## 8 月（19 篇）

- **08-03** [.NET Cloud Computing with Alea GPU](https://developer.nvidia.com/blog/net-cloud-computing-with-alea-gpu/) — 用 Alea GPU 在 Azure 云上做 .NET GPU 计算。
- **08-06** [Real-Time Pedestrian Detection using Cascades of Deep Neural Networks](https://developer.nvidia.com/blog/real-time-pedestrian-detection-using-cascades-of-deep-neural-networks/) — Google：级联深度神经网络实现实时行人检测。
- **08-06** [Voting and Shuffling to Optimize Atomic Operations](https://developer.nvidia.com/blog/voting-and-shuffling-optimize-atomic-operations/) — 用 warp 投票与 shuffle 优化原子操作（粒子模拟实例）。
- **08-10** [Labellio: Scalable Cloud Architecture for Efficient Multi-GPU Deep Learning](https://developer.nvidia.com/blog/labellio-scalable-cloud-architecture-efficient-multi-gpu-deep-learning/) — Labellio：多 GPU 深度学习的云端架构。
- **08-10** [Using Machine Learning for Green Screen Matting](https://developer.nvidia.com/blog/using-machine-learning-for-green-screen-matting/) — 丹麦初创公司用机器学习做绿幕抠像。
- **08-11** [Deep Speech by Baidu Now Recognizes Mandarin](https://developer.nvidia.com/blog/deep-speech-by-baidu-now-recognizes-mandarin/) — 百度 Deep Speech 识别普通话，准确率 94%。
- **08-11** [HP Sprout 3D System Now Supercharged](https://developer.nvidia.com/blog/hp-sprout-3d-system-now-supercharged/) — HP Sprout 用 GPU 加速 3D 扫描与打印。
- **08-12** [Mark Cuban and Dick Parsons Invest in Computer Vision Startup](https://developer.nvidia.com/blog/mark-cuban-and-dick-parsons-invest-in-computer-vision-startup/) — 无人机视觉初创 Percepto 获投资，搭载 Tegra K1。
- **08-13** [NVIDIA and IBM Cloud Support ImageNet Large Scale Visual Recognition Challenge](https://developer.nvidia.com/blog/nvidia-ibm-cloud-support-imagenet-large-scale-visual-recognition-challenge/) — NVIDIA 与 IBM 云支持 ImageNet 挑战赛。
- **08-17** [High-Performance MATLAB with GPU Acceleration](https://developer.nvidia.com/blog/high-performance-matlab-gpu-acceleration/) — 提升 GPU 加速 MATLAB 代码性能的技巧。
- **08-19** [Deep Visualization with the Caffe Framework](https://developer.nvidia.com/blog/deep-visualization-with-the-caffe-framework/) — 怀俄明大学用 Caffe 做深度网络可视化。
- **08-19** [Harnessing the Caffe Framework for Deep Visualization](https://developer.nvidia.com/blog/harnessing-caffe-framework-deep-visualization/) — 用 Caffe 框架做深度可视化（同主题报道）。
- **08-20** [NVIDIA Is Unlocking the Potential of Deep Learning](https://developer.nvidia.com/blog/big-names-heavily-investing-in-deep-learning/) — 各行业用 GPU 深度学习从大数据中提取洞察。
- **08-20** [Deep Learning Experts Named to MIT’s ‘Innovators Under 35’ List](https://developer.nvidia.com/blog/deep-learning-experts-named-to-mits-innovators-under-35-list/) — 两位用 GPU 驱动 AI 的研究者入选 MIT“35 岁以下创新者”。
- **08-25** [ATCOM: Real-Time Enhancement of Long-Range Imagery](https://developer.nvidia.com/blog/atcom-real-time-enhancement-long-range-imagery/) — ATCOM：实时增强远距离成像画质。
- **08-25** [Intelligent Monitoring System to Detect Asphalt Cracks](https://developer.nvidia.com/blog/intelligent-monitoring-system-to-detect-asphalt-cracks/) — 波兰团队用 CUDA 训练沥青路面裂缝检测算法。
- **08-27** [Coffee Crop Recognition Using Deep Learning](https://developer.nvidia.com/blog/coffee-crop-recognition-using-deep-learning/) — 巴西团队用 Caffe 从遥感图像识别咖啡作物。
- **08-30** [Algorithm Turns Any Picture Into the Work of a Famous Artist](https://developer.nvidia.com/blog/algorithm-turns-any-picture-into-the-work-of-a-famous-artist/) — 用 CNN 把照片转换成名画风格（神经风格迁移）。
- **08-31** [Researchers Use GPUs to Detect Earthquake Hazards Coming Our Way](https://developer.nvidia.com/blog/researchers-use-gpus-to-detect-earthquake-hazards-coming-our-way/) — 南加州地震中心用 GPU 模拟地震波传播。

## 9 月（26 篇）

- **09-01** [2016 Global Impact Award Nominations Now Open](https://developer.nvidia.com/blog/2016-global-impact-award-nominations-now-open/) — 2016 全球影响力奖开放提名，奖金 15 万美元。
- **09-01** [Fortune: “NVIDIA must be stoked: This startup is taking graphics chips corporate”](https://developer.nvidia.com/blog/fortune-nvidia-must-be-stoked-this-startup-is-taking-graphics-chips-corporate/) — 财富杂志报道 GPU 数据库初创 MapD。
- **09-01** [Mocha.jl: Deep Learning for Julia](https://developer.nvidia.com/blog/mocha-jl-deep-learning-julia/) — Mocha.jl：Julia 语言的深度学习框架。
- **09-02** [GPUs and Deep Learning Help Brewers Improve Their Suds](https://developer.nvidia.com/blog/how-gpus-and-deep-learning-help-brewers-improve-their-suds/) — 初创公司用云端 GPU 深度学习帮酿酒商做质检。
- **09-04** [Developer Voices](https://developer.nvidia.com/blog/weekly-social-roundup/) — 开发者社交媒体动态精选。
- **09-08** [CUDA 7.5: Pinpoint Performance Problems with Instruction-Level Profiling](https://developer.nvidia.com/blog/cuda-7-5-pinpoint-performance-problems-instruction-level-profiling/) — CUDA 7.5：用指令级分析精确定位性能问题。
- **09-09** [Real-Time Multiple Moving Objects Tracking for Video Surveillance](https://developer.nvidia.com/blog/real-time-multiple-moving-objects-tracking-for-video-surveillance/) — 用 GPU 多线程实时跟踪视频中的多个运动目标。
- **09-13** [GPUs Accelerating Higher Energy Exploration at CERN](https://developer.nvidia.com/blog/gpus-accelerating-higher-energy-exploration-at-cern/) — CERN 用 GPU 加速 LHC 升级后的高能物理研究。
- **09-13** [Increasing the Luminosity of Beam Dynamics with GPUs](https://developer.nvidia.com/blog/increasing-luminosity-beam-dynamics-gpus/) — 用 GPU 模拟 LHC 束流动力学以提高亮度。
- **09-15** [Using GPUs to Predict National Weather Forecasts](https://developer.nvidia.com/blog/using-gpus-to-predict-national-weather-forecasts/) — 瑞士气象局用 GPU 提高天气预报精度。
- **09-16** [Combine OpenACC and Unified Memory for Productivity and Performance](https://developer.nvidia.com/blog/combine-openacc-unified-memory-productivity-performance/) — OpenACC 与统一内存结合，兼顾生产力与性能。
- **09-16** [New App Automatically Classifies Your Instagram Photos](https://developer.nvidia.com/blog/new-app-automatically-classifies-your-instagram-photos/) — Pictograph 用深度学习自动分类 Instagram 照片。
- **09-17** [Trained Robot Autonomously Spray Paints Bicycle Frames](https://developer.nvidia.com/blog/trained-robot-autonomously-spray-paints-bicycle-frames/) — 台湾科技大学训练机器人自动喷涂自行车车架。
- **09-18** [Font Identification From Real-World Images](https://developer.nvidia.com/blog/font-identification-from-real-world-images/) — DeepFont：从真实图像中识别字体。
- **09-19** [Predicting the Future of Fashion with Neural Networks](https://developer.nvidia.com/blog/predicting-the-future-of-fashion-with-neural-networks/) — Stitch Fix 用神经网络预测时尚趋势。
- **09-21** [NASA Using Deep Belief Networks for Image Classification](https://developer.nvidia.com/blog/nasa-using-deep-belief-networks-for-image-classification/) — NASA 用深度信念网络分类卫星图像。
- **09-21** [Simple, Portable Parallel C++ with Hemi 2 and CUDA 7.5](https://developer.nvidia.com/blog/simple-portable-parallel-c-hemi-2/) — Hemi 2 与 CUDA 7.5：简单可移植的并行 C++。
- **09-22** [Speeding up Seismic Processing and Interpretation with GPUs](https://developer.nvidia.com/blog/speeding-up-seismic-processing-and-interpretation-with-gpus/) — 用 GPU 加速地震数据处理与解释（油气勘探）。
- **09-23** [Silicon Valley Meetup: Baidu Researchers to talk on ‘What’s New in Deep Learning’](https://developer.nvidia.com/blog/silicon-valley-meetup-baidu-researchers-to-talk-on-whats-new-in-deep-learning/) — 硅谷聚会：百度研究员讲深度学习新进展。
- **09-24** [PhotoMath App Uses a Tesla GPU to Solve Math Problems](https://developer.nvidia.com/blog/photomath-app-uses-a-tesla-gpu-to-solve-math-problems/) — PhotoMath 用 Tesla GPU 拍照解数学题。
- **09-25** [Artificial Intelligence Can Beat Humans at 31 Atari Games](https://developer.nvidia.com/blog/artificial-intelligence-can-beat-humans-at-31-atari-games/) — DeepMind 强化学习在 31 款 Atari 游戏中超过人类。
- **09-26** [Caffe on Spark for Deep Learning from Yahoo](https://developer.nvidia.com/blog/caffe-on-spark-for-deep-learning-from-yahoo/) — 雅虎在 Hadoop 集群加入 GPU 节点，推出 CaffeOnSpark。
- **09-27** [University of Wyoming, NVIDIA Join to Create Faster Supercomputers](https://developer.nvidia.com/blog/university-of-wyoming-nvidia-join-to-create-faster-supercomputers/) — 怀俄明大学与 NVIDIA 合作打造更快的超算。
- **09-28** [Interview with the Founder of Advanced Image Recognition Startup, Clarifai](https://developer.nvidia.com/blog/interview-with-the-founder-of-advanced-image-recognition-startup-clarifai/) — 访谈 Clarifai 创始人 Matthew Zeiler。
- **09-29** [Customize CUDA Fortran Profiling with NVTX](https://developer.nvidia.com/blog/customize-cuda-fortran-profiling-nvtx/) — 用 NVTX 自定义 CUDA Fortran 性能分析时间线。
- **09-29** [NVIDIA GPUs to Accelerate Microsoft Azure Cloud](https://developer.nvidia.com/blog/nvidia-gpus-to-accelerate-microsoft-azure-cloud/) — Tesla GPU 将加速微软 Azure 云。

## 10 月（28 篇）

- **10-01** [More Science, Less Programming with FREE OpenACC Online Course](https://developer.nvidia.com/blog/more-science-less-programming-with-free-openacc-online-course/) — 免费 OpenACC 在线课程开课。
- **10-02** [A Car That Can Anticipate Your Next Driving Maneuver](https://developer.nvidia.com/blog/a-car-that-can-anticipate-your-next-driving-maneuver/) — Brain4Cars：用 LSTM 预测驾驶员的下一个动作。
- **10-02** [Robots Learning New Tasks from YouTube Videos](https://developer.nvidia.com/blog/nvidia-powered-robot-can-learn-new-tasks-by-observing/) — 马里兰大学机器人看 YouTube 视频学调酒。
- **10-03** [Changing the Delivery of Health Care with GPUs](https://developer.nvidia.com/blog/changing-the-delivery-of-health-care-with-gpus/) — AlemHealth 用 GPU 设备连接全球放射科专家远程诊断。
- **10-05** [Submissions Open for the Early Stage Challenge at 2016 GPU Technology Conference](https://developer.nvidia.com/blog/submissions-open-for-the-early-stage-challenge-at-2016-gpu-technology-conference/) — GTC 2016 早期初创挑战赛开放报名，奖金 10 万美元。
- **10-06** [Open, Reproducible Computational Chemistry with Python and CUDA](https://developer.nvidia.com/blog/open-reproducible-computational-chemistry-python-cuda/) — 用 Python 与 CUDA 做开放、可复现的计算化学。
- **10-06** [Visual Smoke Detection Using Low-Cost Surveillance Cameras](https://developer.nvidia.com/blog/vision-smoke-detection-using-low-cost-surveillance-cameras/) — 韩国蔚山大学用低成本监控摄像头视觉检测烟雾。
- **10-08** [MIT Course Enables Students to Build Robotic Racecars from Jetson TK1 Kits](https://developer.nvidia.com/blog/mit-course-enables-students-to-build-robotic-racecars-from-jetson-tk1-kits/) — MIT 课程：学生用 Jetson TK1 制作自动驾驶赛车。
- **10-12** [Accelerating Materials Discovery with CUDA](https://developer.nvidia.com/blog/accelerating-materials-discovery-cuda/) — 伯克利用 CUDA 加速材料发现。
- **10-13** [CUDA Accelerates Computational Discovery of New Nanoporous Materials](https://developer.nvidia.com/blog/cuda-accelerates-computational-discovery-of-new-nanoporous-materials/) — CUDA 加速计算发现新型纳米多孔材料。
- **10-14** [5 Startups Betting Their Future on Deep Learning](https://developer.nvidia.com/blog/5-deep-learning-startups-betting-on-the-future-with-gpu-computing/) — 五家押注深度学习的初创公司。
- **10-15** [8i Raises $13.5M To Chase The Human Side Of Virtual Reality](https://developer.nvidia.com/blog/8i-raises-13-5m-to-chase-the-human-side-of-virtual-reality/) — 8i 融资 1350 万美元，用 GPU 生成真人 VR 视频。
- **10-16** [Developer Voices](https://developer.nvidia.com/blog/weekly-social-roundup-2/) — 开发者社交媒体动态精选。
- **10-19** [Army Unveils World’s 19th Most Powerful Supercomputer](https://developer.nvidia.com/blog/army-unveils-worlds-19th-most-powerful-supercomputer/) — 美国陆军推出 Excalibur 超算。
- **10-19** [Cutting Edge Parallel Algorithms Research with CUDA](https://developer.nvidia.com/blog/cutting-edge-parallel-algorithms-research-cuda/) — 加州大学戴维斯分校的 CUDA 并行算法研究获 Euro-Par 优秀论文。
- **10-19** [Yelp is Using GPUs to Classify Business Photos](https://developer.nvidia.com/blog/yelp-is-using-gpus-to-classify-business-photos/) — Yelp 用 GPU 对商家照片分类。
- **10-20** [How GPU Computing Is Changing the Shape of Architecture](https://developer.nvidia.com/blog/how-gpu-computing-is-changing-the-shape-of-architecture/) — GPU 计算如何改变建筑设计。
- **10-20** [Real-time Facial Expression Transfer](https://developer.nvidia.com/blog/real-time-facial-expression-transfer/) — 基于 GPU 的实时面部表情迁移（Face2Face）。
- **10-21** [Big Data is Saving this Little Bird](https://developer.nvidia.com/blog/big-data-is-saving-this-little-bird/) — 用大数据和深度学习保护濒危海鸟。
- **10-22** [GPUs are the Unlikely Secret Making Cars Much Smarter](https://developer.nvidia.com/blog/gpus-are-the-unlikely-secret-making-cars-much-smarter/) — NVIDIA 汽车业务负责人谈 GPU 如何让汽车更智能。
- **10-26** [Deep Learning for Computer Vision with MATLAB and cuDNN](https://developer.nvidia.com/blog/deep-learning-for-computer-vision-with-matlab-and-cudnn/) — 用 MATLAB 与 cuDNN 做计算机视觉深度学习。
- **10-26** [What a Deep Neural Network Thinks About Your Selfie](https://developer.nvidia.com/blog/what-a-deep-neural-network-thinks-about-your-selfie/) — Karpathy 用 Tesla K40 训练 CNN 评判自拍好坏。
- **10-27** [CUDA Helps See People Through Walls](https://developer.nvidia.com/blog/cuda-helping-to-recognize-people-through-walls/) — MIT 用 Wi-Fi 信号和 CUDA 透墙识别人体轮廓。
- **10-28** [Inside the Programming Evolution of GPU Computing](https://developer.nvidia.com/blog/inside-the-programming-evolution-of-gpu-computing/) — Ian Buck 访谈：GPU 通用计算的编程演进史。
- **10-28** [San Diego Supercomputer Center Celebrates 30 Years Supporting the Long Tail of Science](https://developer.nvidia.com/blog/san-diego-supercomputer-center-celebrates-30-years-supporting-the-long-tail-of-science/) — 圣地亚哥超算中心成立 30 周年。
- **10-29** [Performance Portability from GPUs to CPUs with OpenACC](https://developer.nvidia.com/blog/performance-portability-gpus-cpus-openacc/) — OpenACC 实现从 GPU 到多核 CPU 的性能可移植。
- **10-29** [Performance Portability for GPUs and CPUs with OpenACC](https://developer.nvidia.com/blog/pgi-15-10-delivers-performance-portability-from-gpus-to-cpus-for-openacc/) — PGI 新编译器让 OpenACC 代码同时运行在 CPU 与 GPU 上。
- **10-30** [GPU-based 3D Painting Simulation](https://developer.nvidia.com/blog/gpu-based-3d-painting-simulation/) — Wetbrush：基于 GPU 的实时 3D 油画笔刷仿真。

## 11 月（23 篇）

- **11-03** [Deep Learning in a Nutshell: Core Concepts](https://developer.nvidia.com/blog/deep-learning-nutshell-core-concepts/) — 深度学习概览（一）：核心概念。
- **11-03** [Autonomous Robots to Deliver Your Shopping in 2016](https://developer.nvidia.com/blog/self-driving-delivery-robots-coming-in-2016/) — Skype 联合创始人推出基于 GPU 的送货机器人。
- **11-04** [Researchers Using GPUs to Monitor Underage Drinking on Instagram](https://developer.nvidia.com/blog/researchers-are-using-gpus-to-monitor-underage-drinking-on-instagram/) — 研究者用 Instagram 图文分析青少年饮酒行为。
- **11-05** [DJI Launches GPU-based High Performance Embedded Computer for Drones](https://developer.nvidia.com/blog/dji-launches-gpu-based-high-performance-embedded-computer-for-drones-2/) — 大疆发布搭载 Tegra K1 的无人机嵌入式计算机 Manifold。
- **11-06** [GPUs Help Researchers Solve Mystery of Gas Giant Formation](https://developer.nvidia.com/blog/gpus-help-researchers-solve-mystery-of-gas-giant-formation/) — 用 Tesla GPU 集群揭示气态巨行星的形成机制。
- **11-10** [Accelerating Hyperscale Data Center Applications with NVIDIA M40 and M4 GPUs](https://developer.nvidia.com/blog/accelerating-hyperscale-datacenter-applications-tesla-gpus/) — 面向超大规模数据中心的 Tesla M40 与 M4 GPU。
- **11-10** [Accelerating Hyperscale Data Center Applications with Tesla GPUs](https://developer.nvidia.com/blog/new-nvidia-tesla-gpus-for-deep-learning-and-high-performance-computing/) — 发布 Tesla M40/M4 及软件，加速互联网公司的机器学习负载。
- **11-10** [NVIDIA to Benefit from Shift to GPU-powered Deep Learning](https://developer.nvidia.com/blog/nvidia-to-benefit-from-shift-to-gpu-powered-deep-learning/) — Wired：Google 开源 TensorFlow，NVIDIA 受益于 GPU 深度学习浪潮。
- **11-11** [Inference: The Next Step in GPU-Accelerated Deep Learning](https://developer.nvidia.com/blog/inference-next-step-gpu-accelerated-deep-learning/) — 推理：GPU 加速深度学习的下一步（GPU 推理性能分析）。
- **11-11** [NVIDIA Jetson TX1 Supercomputer-on-Module Drives Next Wave of Autonomous Machines](https://developer.nvidia.com/blog/nvidia-jetson-tx1-supercomputer-on-module-drives-next-wave-of-autonomous-machines/) — Jetson TX1 模块发布，驱动下一代自主机器。
- **11-11** [Pinterest Sharpens its Visual-Search Skills](https://developer.nvidia.com/blog/pinterest-sharpens-its-visual-search-skills/) — Pinterest 推出视觉搜索功能。
- **11-12** [NVIDIA at SC15 to Describe Path Forward for Accelerated Computing](https://developer.nvidia.com/blog/nvidia-at-sc15/) — NVIDIA 在 SC15 阐述加速计算的发展路线。
- **11-15** [How GPUs Are Helping Disrupt the Virus Life Cycle](https://developer.nvidia.com/blog/how-gpus-are-helping-disrupt-the-virus-life-cycle/) — 伊利诺伊大学用 GPU 模拟病毒生命周期。
- **11-16** [More Than 100 Accelerated Systems Now on TOP500 List](https://developer.nvidia.com/blog/more-than-100-accelerated-systems-now-on-top500-list/) — TOP500 中加速系统首次超过 100 台。
- **11-17** [Share Your Science: Quantum Transport Simulations on Hybrid Supercomputers](https://developer.nvidia.com/blog/share-your-science-quantum-transport-simulations-on-hybrid-supercomputers/) — 科研分享：ETH 在混合超算上做量子输运模拟。
- **11-18** [GPU-Accelerated VASP Poised to Improve Solar, Chip Design, Electric Cars](https://developer.nvidia.com/blog/gpu-accelerated-vasp-poised-to-improve-solar-chip-design-electric-cars/) — GPU 加速的 VASP 提速 2.5–4 倍，助力材料研究。
- **11-18** [Share Your Science: Scalable Molecular Dynamics](https://developer.nvidia.com/blog/share-your-science-scalable-molecular-dynamics/) — 科研分享：用 Titan 与 Blue Waters 做可扩展分子动力学（NAMD）。
- **11-19** [Share Your Science: The Making of a GPU-Accelerated Weather Forecasting System](https://developer.nvidia.com/blog/share-your-science-the-making-of-a-gpu-accelerated-weather-forecasting-system/) — 科研分享：瑞士国家超算中心打造 GPU 天气预报系统。
- **11-19** [Share Your Science: Transforming Drug Design with Molecular Dynamics](https://developer.nvidia.com/blog/transforming-drug-design-with-molecular-dynamics/) — 科研分享：AMBER 用分子动力学改变药物设计。
- **11-20** [Share Your Science: Magnetic Nanotechnology in Biomedicine](https://developer.nvidia.com/blog/share-your-science-magnetic-nanotechnology-in-biomedicine/) — 科研分享：磁性纳米技术在生物医学中的应用。
- **11-21** [Share Your Science: Scaling Deep Learning with GPUs](https://developer.nvidia.com/blog/share-your-science-scaling-deep-learning-with-gpus/) — 科研分享：百度 Bryan Catanzaro 谈用 GPU 扩展深度学习。
- **11-24** [Share Your Science: Scientists and Researchers in Their Own Words](https://developer.nvidia.com/blog/share-your-science-scientists-and-researchers-in-their-own-words/) — 科研分享合集：科学家谈加速计算如何推动研究。
- **11-30** [University of Toronto’s GPU-Accelerated Cancer Research Wins NVIDIA Foundation Award](https://developer.nvidia.com/blog/university-of-torontos-gpu-accelerated-cancer-research-wins-nvidia-foundation-award/) — 多伦多大学 GPU 癌症研究获 NVIDIA 基金会奖。

## 12 月（21 篇）

- **12-01** [Share Your Science: Predicting Earthquakes with Supercomputers](https://developer.nvidia.com/blog/share-your-science-predicting-earthquakes-with-supercomputers/) — 科研分享：用 Titan 超算预测地震。
- **12-01** [Using CUDA and Machine Learning to Detect Colon Cancer](https://developer.nvidia.com/blog/using-cuda-and-machine-learning-to-detect-colon-cancer/) — 用 CUDA 与机器学习分割结肠腺体以检测癌症。
- **12-02** [Researchers Using Tesla GPUs to Reduce Aircraft Noise](https://developer.nvidia.com/blog/researchers-using-tesla-gpus-to-reduce-aircraft-noise/) — 帝国理工用 Titan 研究降低飞机噪音。
- **12-03** [Deterring Ants with GPUs and Deep Learning](https://developer.nvidia.com/blog/deterring-ants-with-gpus-and-deep-learning/) — NVIDIA 工程师用 Jetson TK1 和深度学习做“驱蚁器”。
- **12-04** [Share Your Science: Detecting Tumor Cells in Blood Samples](https://developer.nvidia.com/blog/share-your-science-detecting-tumor-cells-in-blood-samples/) — 科研分享：ETH 用 GPU 在血样中追踪肿瘤细胞。
- **12-07** [360-degree 8-player ‘Super Mario Bros’](https://developer.nvidia.com/blog/360-degree-8-player-super-mario-bros/) — ETH 与迪士尼把超级马里奥改成 360 度 8 人游戏。
- **12-08** [Modeling Fruit Fly Brains to Better Understand Alzheimer’s](https://developer.nvidia.com/blog/modeling-fruit-fly-brains-to-better-understand-alzheimers/) — GPU 模拟果蝇大脑以研究阿尔茨海默病。
- **12-09** [How Will Machine Learning Change ECommerce?](https://developer.nvidia.com/blog/how-will-machine-learning-change-ecommerce/) — Sentient 用机器学习打造电商 AI 导购。
- **12-10** [How GPUs are Revolutionizing Machine Learning](https://developer.nvidia.com/blog/how-gpus-are-revolutionizing-machine-learning/) — Facebook 采用 Tesla 平台构建下一代机器学习系统。
- **12-11** [Developer Voices](https://developer.nvidia.com/blog/weekly-social-roundup-3/) — 开发者社交媒体动态精选。
- **12-13** [Optimizing Warehouse Operations with Machine Learning on GPUs](https://developer.nvidia.com/blog/optimizing-warehouse-operations-machine-learning-gpus/) — 用 GPU 机器学习优化仓库拣货路线。
- **12-14** [Using Machine Learning to Optimize Warehouse Operations](https://developer.nvidia.com/blog/using-machine-learning-to-optimize-warehouse-operations/) — Zalando 用 GPU 深度学习优化仓库运营。
- **12-15** [GPUs Help Microsoft Build Record-Breaking Image Recognition System](https://developer.nvidia.com/blog/gpus-help-microsoft-build-record-breaking-image-recognition-system/) — 微软借助 GPU 在 ImageNet 上创纪录（ResNet）。
- **12-16** [Deep Learning in a Nutshell: History and Training](https://developer.nvidia.com/blog/deep-learning-nutshell-history-training/) — 深度学习概览（二）：历史与训练方法。
- **12-16** [NVIDIA Backs Data Science Bowl to Fight Heart Disease](https://developer.nvidia.com/blog/nvidia-backs-data-science-bowl-to-fight-heart-disease/) — NVIDIA 支持数据科学碗大赛，攻关心脏病诊断。
- **12-21** [Exploring Explosive Star Scenarios with 3D Simulations](https://developer.nvidia.com/blog/exploring-explosive-star-scenarios-with-3d-simulations/) — 石溪大学用 Titan 做 Ia 型超新星 3D 模拟。
- **12-21** [VR SLI: Accelerating OpenGL Virtual Reality with Multi-GPU Rendering](https://developer.nvidia.com/blog/vr-sli-accelerating-opengl-virtual-reality-multi-gpu-rendering/) — VR SLI：多 GPU 渲染加速 OpenGL 虚拟现实。
- **12-23** [DataScience Raises $22M To Predict Customer Value, Reduce Traffic Deaths And More](https://developer.nvidia.com/blog/datascience-raises-22m-to-predict-customer-value-reduce-traffic-deaths-and-more/) — DataScience 公司融资 2200 万美元，用云端 GPU 做预测分析。
- **12-25** [GPU-Trained System Understands Movies](https://developer.nvidia.com/blog/gpu-trained-system-understands-movies/) — MovieQA：理解电影的问答数据集。
- **12-27** [Developer Voices](https://developer.nvidia.com/blog/weekly-social-roundup-4/) — 开发者社交媒体动态精选。
- **12-29** [Deadline Approaching for February 2016 GPU EuroHack](https://developer.nvidia.com/blog/deadline-approaching-for-february-2016-gpu-eurohack/) — 2016 年 2 月 EuroHack GPU 黑客松报名截止临近。
