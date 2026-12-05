# NVIDIA 开发者技术博客 · 2011–2014

> 来源：developer.nvidia.com/blog。本文件 105 篇，按发布日期排列。
>
> 每篇一条：日期、原文标题（链接）、一句中文摘要。摘要依据官方摘要和开头段落，不是全文精读或翻译；数字和结论以原文为准。
>
> 返回 [总览](index.md)

## 这几年的主线

- **以 CUDA 编程教程为主**：CUDA C/C++ 与 Fortran 入门、CUDA Pro Tip 小技巧、合并访存、共享内存、流与并发等性能优化，读者主要是 HPC 程序员。
- **降低 GPU 编程门槛**：2013-11 CUDA 6 推出统一内存；同时介绍 OpenACC 指令、Numba（Python）、Thrust 等更高层的编程方式，以及 Kepler 的动态并行。
- **2014 年的新方向**：Maxwell 架构；Jetson TK1 把 CUDA 带进嵌入式；3 月首次公布 NVLink 与 Pascal；9 月发布 cuDNN，“深度学习”第一次出现在标题里。
- “CUDA Spotlight”栏目介绍用 GPU 做科研的用户。

## 2011 年 6 月（2 篇）

- **06-07** [Everything You Ever Wanted to Know About Floating Point but Were Afraid to Ask](https://developer.nvidia.com/blog/everything-you-ever-wanted-know-about-floating-point-were-afraid-ask/) — 浮点数入门：IEEE 754 表示、舍入误差、结合律失效，以及 GPU 与 CPU 结果为何不同。
- **06-22** [Accelerated Solution of Sparse Linear Systems](https://developer.nvidia.com/blog/accelerated-solution-sparse-linear-systems/) — 白皮书：用 cuSPARSE 与 cuBLAS 加速不完全 LU / Cholesky 预条件的迭代法，约 2 倍提速。

## 2012 年 3 月（3 篇）

- **03-12** [OpenACC: Directives for GPUs](https://developer.nvidia.com/blog/openacc-directives-gpus/) — OpenACC 介绍：用编译器指令把现有 C/Fortran 代码移植到 GPU，降低 CUDA 门槛。
- **03-19** [An OpenACC Example (Part 1)](https://developer.nvidia.com/blog/openacc-example-part-1/) — OpenACC 示例（上）：给 Jacobi 迭代加几行指令即可在 GPU 上运行。
- **03-25** [An OpenACC Example (Part 2)](https://developer.nvidia.com/blog/openacc-example-part-2/) — OpenACC 示例（下）：优化数据移动，让 Jacobi 示例获得更高加速比。

## 2012 年 6 月（2 篇）

- **06-06** [Expressive Algorithmic Programming with Thrust](https://developer.nvidia.com/blog/expressive-algorithmic-programming-thrust/) — Thrust 并行算法库：类 STL 的高层接口，兼顾生产力与跨后端的性能可移植性。
- **06-11** [CUDA 101: Get Ahead of the CUDA Curve with Practice!](https://developer.nvidia.com/blog/cuda-101-get-ahead-cuda-curve-practice/) — 学 CUDA 的建议：通过练习、开源项目和课程积累并行编程经验。

## 2012 年 7 月（2 篇）

- **07-02** [Six Ways to SAXPY](https://developer.nvidia.com/blog/six-ways-saxpy/) — 六种方式实现 SAXPY：CUDA C、Thrust、cuBLAS、OpenACC、CUDA Fortran、Python 对比。
- **07-10** [Assess, Parallelize, Optimize, Deploy](https://developer.nvidia.com/blog/assess-parallelize-optimize-deploy/) — APOD 方法论：评估、并行化、优化、部署，循序渐进加速已有应用。

## 2012 年 10 月（2 篇）

- **10-29** [An Easy Introduction to CUDA Fortran](https://developer.nvidia.com/blog/easy-introduction-cuda-fortran/) — CUDA Fortran 入门（系列 1）：用 SAXPY 介绍 Fortran 的 CUDA 接口。
- **10-31** [An Easy Introduction to CUDA C and C++](https://developer.nvidia.com/blog/easy-introduction-cuda-c-and-c/) — CUDA C/C++ 入门（系列 1）：用 SAXPY 介绍 host/device、kernel 启动等基本概念。

## 2012 年 11 月（7 篇）

- **11-05** [How to Implement Performance Metrics in CUDA Fortran](https://developer.nvidia.com/blog/how-implement-performance-metrics-cuda-fortran/) — CUDA Fortran 性能度量：用事件计时、计算有效带宽与吞吐。
- **11-07** [How to Implement Performance Metrics in CUDA C/C++](https://developer.nvidia.com/blog/how-implement-performance-metrics-cuda-cc/) — CUDA C/C++ 性能度量：用 CUDA 事件计时，计算有效带宽与计算吞吐。
- **11-12** [Thinking Parallel, Part I: Collision Detection on the GPU](https://developer.nvidia.com/blog/thinking-parallel-part-i-collision-detection-gpu/) — 并行思维（一）：GPU 上的碰撞检测，比较 sort-and-sweep 与 BVH 两种宽相位算法。
- **11-15** [How to Query Device Properties and Handle Errors in CUDA Fortran](https://developer.nvidia.com/blog/how-query-device-properties-and-handle-errors-cuda-fortran/) — CUDA Fortran：查询设备属性与错误处理。
- **11-21** [How to Query Device Properties and Handle Errors in CUDA C/C++](https://developer.nvidia.com/blog/how-query-device-properties-and-handle-errors-cuda-cc/) — CUDA C/C++：查询设备属性、计算能力与错误处理。
- **11-26** [Thinking Parallel, Part II: Tree Traversal on the GPU](https://developer.nvidia.com/blog/thinking-parallel-part-ii-tree-traversal-gpu/) — 并行思维（二）：GPU 上的树遍历，通过降低分支发散来提升性能。
- **11-29** [How to Optimize Data Transfers in CUDA Fortran](https://developer.nvidia.com/blog/how-optimize-data-transfers-cuda-fortran/) — CUDA Fortran：优化主机与设备间的数据传输（锁页内存、批量传输）。

## 2012 年 12 月（4 篇）

- **12-04** [How to Optimize Data Transfers in CUDA C/C++](https://developer.nvidia.com/blog/how-optimize-data-transfers-cuda-cc/) — CUDA C/C++：优化主机与设备间的数据传输，锁页内存与合并小传输。
- **12-11** [How to Overlap Data Transfers in CUDA Fortran](https://developer.nvidia.com/blog/how-overlap-data-transfers-cuda-fortran/) — CUDA Fortran：用流和异步拷贝让数据传输与计算重叠。
- **12-13** [How to Overlap Data Transfers in CUDA C/C++](https://developer.nvidia.com/blog/how-overlap-data-transfers-cuda-cc/) — CUDA C/C++：用 CUDA 流让数据传输与 kernel 计算重叠。
- **12-19** [Thinking Parallel, Part III: Tree Construction on the GPU](https://developer.nvidia.com/blog/thinking-parallel-part-iii-tree-construction-gpu/) — 并行思维（三）：在 GPU 上并行构建 BVH 树（基于 Morton 码的 LBVH）。

## 2013 年 1 月（5 篇）

- **01-03** [How to Access Global Memory Efficiently in CUDA Fortran Kernels](https://developer.nvidia.com/blog/how-access-global-memory-efficiently-cuda-fortran-kernels/) — CUDA Fortran：高效访问全局内存，合并访问、对齐与步长的影响。
- **01-07** [How to Access Global Memory Efficiently in CUDA C/C++ Kernels](https://developer.nvidia.com/blog/how-access-global-memory-efficiently-cuda-c-kernels/) — CUDA C/C++：高效访问全局内存，访存合并与步长影响。
- **01-10** [CUDA Pro Tip: Flush Denormals with Confidence](https://developer.nvidia.com/blog/cuda-pro-tip-flush-denormals-confidence/) — CUDA 小技巧：放心地把非规格化浮点数冲刷为零（FTZ）以提升性能。
- **01-15** [Using Shared Memory in CUDA Fortran](https://developer.nvidia.com/blog/using-shared-memory-cuda-fortran/) — CUDA Fortran：使用共享内存，静态/动态分配与同步。
- **01-28** [Using Shared Memory in CUDA C/C++](https://developer.nvidia.com/blog/using-shared-memory-cuda-cc/) — CUDA C/C++：使用共享内存，静态/动态分配、bank 冲突与 __syncthreads。

## 2013 年 2 月（3 篇）

- **02-07** [An Efficient Matrix Transpose in CUDA Fortran](https://developer.nvidia.com/blog/efficient-matrix-transpose-cuda-fortran/) — CUDA Fortran：用共享内存实现高效矩阵转置。
- **02-18** [An Efficient Matrix Transpose in CUDA C/C++](https://developer.nvidia.com/blog/efficient-matrix-transpose-cuda-cc/) — CUDA C/C++：用共享内存分块实现高效矩阵转置，带宽提升约一个数量级。
- **02-26** [Finite Difference Methods in CUDA Fortran, Part 1](https://developer.nvidia.com/blog/finite-difference-methods-cuda-fortran-part-1/) — CUDA Fortran 有限差分（上）：3D 有限差分中 x 方向导数的实现。

## 2013 年 3 月（3 篇）

- **03-04** [Finite Difference Methods in CUDA C/C++, Part 1](https://developer.nvidia.com/blog/finite-difference-methods-cuda-cc-part-1/) — CUDA C/C++ 有限差分（上）：3D 有限差分 x 方向导数的共享内存实现。
- **03-13** [An Introduction to CUDA-Aware MPI](https://developer.nvidia.com/blog/introduction-cuda-aware-mpi/) — CUDA-aware MPI 入门：MPI 直接收发 GPU 缓冲区，配合 GPUDirect 减少拷贝。
- **03-27** [Benchmarking CUDA-Aware MPI](https://developer.nvidia.com/blog/benchmarking-cuda-aware-mpi/) — CUDA-aware MPI 基准测试：用微基准和 Jacobi 求解器展示性能收益。

## 2013 年 4 月（3 篇）

- **04-01** [Finite Difference Methods in CUDA Fortran, Part 2](https://developer.nvidia.com/blog/finite-difference-methods-cuda-fortran-part-2/) — CUDA Fortran 有限差分（下）：y、z 方向导数与非合并访问的处理。
- **04-08** [Finite Difference Methods in CUDA C++, Part 2](https://developer.nvidia.com/blog/finite-difference-methods-cuda-c-part-2/) — CUDA C++ 有限差分（下）：y、z 方向导数与访存模式优化。
- **04-22** [CUDA Pro Tip: Write Flexible Kernels with Grid-Stride Loops](https://developer.nvidia.com/blog/cuda-pro-tip-write-flexible-kernels-grid-stride-loops/) — CUDA 小技巧：用 grid-stride 循环写出适配任意规模的灵活 kernel。

## 2013 年 5 月（1 篇）

- **05-28** [CUDA Pro Tip: Clean Up After Yourself to Ensure Correct Profiling](https://developer.nvidia.com/blog/pro-tip-clean-up-after-yourself-ensure-correct-profiling/) — CUDA 小技巧：程序结束前正确清理（cudaDeviceReset）以保证分析数据完整。

## 2013 年 6 月（3 篇）

- **06-05** [CUDA Pro Tip: Understand Fat Binaries and JIT Caching](https://developer.nvidia.com/blog/cuda-pro-tip-understand-fat-binaries-jit-caching/) — CUDA 小技巧：理解 fat binary、PTX 与 JIT 编译缓存。
- **06-20** [CUDA Spotlight: GPU-Accelerated Guidance and Control for Robotic Systems](https://developer.nvidia.com/blog/cuda-spotlight-gpu-accelerated-guidance-and-control-robotic-systems/) — CUDA 聚焦：德州农工大学用 GPU 加速机器人与无人系统的制导控制。
- **06-24** [CUDA Pro Tip: View Assembly Code Correlation in Nsight Visual Studio Edition](https://developer.nvidia.com/blog/cuda-pro-tip-view-assembly-code-correlation-nsight-visual-studio-edition/) — CUDA 小技巧：在 Nsight VS 中查看源码与 SASS 汇编的对应关系。

## 2013 年 7 月（3 篇）

- **07-07** [CUDA Spotlight: GPU-Accelerated Earthquake Simulations](https://developer.nvidia.com/blog/cuda-spotlight-gpu-accelerated-earthquake-simulations/) — CUDA 聚焦：圣地亚哥超算中心用 GPU 做地震模拟。
- **07-15** [Prototyping Algorithms and Testing CUDA Kernels in MATLAB](https://developer.nvidia.com/blog/prototyping-algorithms-and-testing-cuda-kernels-matlab/) — MathWorks 客座文：在 MATLAB 中原型化算法并测试 CUDA kernel。
- **07-22** [CUDA Spotlight: GPU-Accelerated High Energy Physics](https://developer.nvidia.com/blog/cuda-spotlight-gpu-accelerated-high-energy-physics/) — CUDA 聚焦：普林斯顿用 GPU 加速高能物理研究。

## 2013 年 8 月（2 篇）

- **08-15** [CUDA Spotlight: GPU-Accelerated Shape Sensing](https://developer.nvidia.com/blog/cuda-spotlight-gpu-accelerated-shape-sensing/) — CUDA 聚焦：Luna 公司用 GPU 加速光纤形状传感。
- **08-29** [CUDA Spotlight: GPU-Accelerated FDTD Simulations for Applications in Photonics](https://developer.nvidia.com/blog/cuda-spotlight-gpu-accelerated-fdtd-simulations-applications-photonics/) — CUDA 聚焦：用 GPU 加速光子学 FDTD 仿真（光互连设计）。

## 2013 年 9 月（3 篇）

- **09-03** [CUDA Pro Tip: Generate Custom Application Profile Timelines with NVTX](https://developer.nvidia.com/blog/cuda-pro-tip-generate-custom-application-profile-timelines-nvtx/) — CUDA 小技巧：用 NVTX 在分析器时间线上标注自定义区间。
- **09-11** [CUDA Spotlight: GPU-Accelerated Neuroscience](https://developer.nvidia.com/blog/cuda-spotlight-gpu-accelerated-neuroscience/) — CUDA 聚焦：UCSF 用 GPU 加速神经科学研究与认知训练游戏。
- **09-19** [Numba: High-Performance Python with CUDA Acceleration](https://developer.nvidia.com/blog/numba-python-cuda-acceleration/) — Numba：用 Python 编写并 JIT 编译 CUDA kernel。

## 2013 年 10 月（2 篇）

- **10-08** [CUDA Spotlight: GPU-Accelerated Genomics](https://developer.nvidia.com/blog/cuda-spotlight-gpu-accelerated-genomics/) — CUDA 聚焦：柏林自由大学用 GPU 加速基因组算法。
- **10-18** [CUDA Spotlight: CUDA-Accelerated Adventures](https://developer.nvidia.com/blog/cuda-spotlight-cuda-accelerated-adventures/) — CUDA 聚焦：Favreau 兄弟把 CUDA 用于光线追踪等个人项目。

## 2013 年 11 月（2 篇）

- **11-13** [CUDA Spotlight: GPU-Accelerated Cancer Detection](https://developer.nvidia.com/blog/cuda-spotlight-gpu-accelerated-cancer-detection/) — CUDA 聚焦：Hologic 用 GPU 加速乳腺癌影像检测。
- **11-18** [Unified Memory in CUDA 6](https://developer.nvidia.com/blog/unified-memory-in-cuda-6/) — CUDA 6 统一内存：CPU 与 GPU 共享单一指针，简化数据管理。

## 2013 年 12 月（1 篇）

- **12-12** [CUDA Spotlight: GPU-Accelerated Cosmology](https://developer.nvidia.com/blog/cuda-spotlight-gpu-accelerated-cosmology/) — CUDA 聚焦：斯坦福 KIPAC 用 GPU 加速宇宙学计算。

## 2014 年 1 月（2 篇）

- **01-01** [Peer-to-Peer Multi-GPU Transpose in CUDA Fortran (Book Excerpt)](https://developer.nvidia.com/blog/peer-to-peer-multi-gpu-transpose-cuda-fortran/) — 书摘：CUDA Fortran 中用点对点访问实现多 GPU 矩阵转置。
- **01-27** [CUDA Pro Tip: Control GPU Visibility with CUDA\_VISIBLE\_DEVICES](https://developer.nvidia.com/blog/cuda-pro-tip-control-gpu-visibility-cuda_visible_devices/) — CUDA 小技巧：用 CUDA_VISIBLE_DEVICES 控制可见 GPU。

## 2014 年 2 月（4 篇）

- **02-03** [CUDA Pro Tip: Do The Kepler Shuffle](https://developer.nvidia.com/blog/cuda-pro-tip-kepler-shuffle/) — CUDA 小技巧：Kepler 的 shuffle 指令在 warp 内交换数据，替代共享内存。
- **02-13** [Faster Parallel Reductions on Kepler](https://developer.nvidia.com/blog/faster-parallel-reductions-kepler/) — Kepler 上更快的并行归约：结合 shuffle 与原子操作。
- **02-21** [5 Things You Should Know About the New Maxwell GPU Architecture](https://developer.nvidia.com/blog/5-things-you-should-know-about-new-maxwell-gpu-architecture/) — 第一代 Maxwell 架构的五个要点：SM 重组、共享内存、能效。
- **02-26** [7 Powerful New Features in OpenACC 2.0](https://developer.nvidia.com/blog/7-powerful-new-features-openacc-2-0/) — OpenACC 2.0 七大新特性：例程、非结构化数据区、原子操作等。

## 2014 年 3 月（3 篇）

- **03-05** [CUDA Pro Tip: How to Call Batched cuBLAS routines from CUDA Fortran](https://developer.nvidia.com/blog/cuda-pro-tip-how-call-batched-cublas-routines-cuda-fortran/) — CUDA 小技巧：从 CUDA Fortran 调用批量 cuBLAS 处理大量小矩阵。
- **03-19** [CUDA Pro Tip: Increase Application Performance with NVIDIA GPU Boost](https://developer.nvidia.com/blog/cuda-pro-tip-increase-application-performance-nvidia-gpu-boost/) — CUDA 小技巧：利用 GPU Boost 动态提高频率获得额外性能。
- **03-25** [NVLink, Pascal and Stacked Memory: Feeding the Appetite for Big Data](https://developer.nvidia.com/blog/nvlink-pascal-stacked-memory-feeding-appetite-big-data/) — NVLink、Pascal 与堆叠显存：应对大数据的带宽需求（路线图介绍）。

## 2014 年 4 月（3 篇）

- **04-03** [Jetson TK1: Mobile Embedded Supercomputer Takes CUDA Everywhere](https://developer.nvidia.com/blog/jetson-tk1-mobile-embedded-supercomputer-cuda-everywhere/) — Jetson TK1：带 CUDA 的移动嵌入式“超级计算机”。
- **04-22** [Separate Compilation and Linking of CUDA C++ Device Code](https://developer.nvidia.com/blog/separate-compilation-linking-cuda-device-code/) — CUDA C++ 设备代码的分离编译与链接。
- **04-29** [CUDA Pro Tip: Fast and Robust Computation of Givens Rotations](https://developer.nvidia.com/blog/cuda-pro-tip-fast-robust-computation-givens-rotations/) — CUDA 小技巧：快速且数值稳健地计算 Givens 旋转。

## 2014 年 5 月（4 篇）

- **05-06** [CUDA Pro Tip: Improve NVIDIA Visual Profiler Loading of Large Profiles](https://developer.nvidia.com/blog/cuda-pro-tip-improve-nvvp-loading-large-profiles/) — CUDA 小技巧：改善 Visual Profiler 加载大型分析文件（工具已弃用）。
- **05-06** [Adaptive Parallel Computation with CUDA Dynamic Parallelism](https://developer.nvidia.com/blog/introduction-cuda-dynamic-parallelism/) — CUDA 动态并行：kernel 内部启动 kernel，以 Mandelbrot 自适应细分为例。
- **05-20** [CUDA Dynamic Parallelism API and Principles](https://developer.nvidia.com/blog/cuda-dynamic-parallelism-api-principles/) — CUDA 动态并行 API 与原理：同步、内存一致性与限制。
- **05-27** [NVIDIA Nsight Eclipse Edition for Jetson TK1](https://developer.nvidia.com/blog/nvidia-nsight-eclipse-edition-for-jetson-tk1/) — Nsight Eclipse 版在 Jetson TK1 上的远程开发与调试。

## 2014 年 6 月（5 篇）

- **06-03** [Accelerating a C++ CFD Code with OpenACC](https://developer.nvidia.com/blog/accelerating-cfd-code-openacc/) — 用 OpenACC 加速 C++ 计算流体力学代码。
- **06-04** [CUDA Pro Tip: Minimize the Tail Effect](https://developer.nvidia.com/blog/cuda-pro-tip-minimize-the-tail-effect/) — CUDA 小技巧：减少“尾效应”，提高实际占用率。
- **06-05** [Drop-in Acceleration of GNU Octave](https://developer.nvidia.com/blog/drop-in-acceleration-gnu-octave/) — GNU Octave 的即插即用加速：用 NVBLAS 拦截 BLAS 调用。
- **06-19** [CUDA Pro Tip: Profiling MPI Applications](https://developer.nvidia.com/blog/cuda-pro-tip-profiling-mpi-applications/) — CUDA 小技巧：分析 MPI 应用时按 rank 区分性能数据。
- **06-25** [Low-Power Sensing and Autonomy With NVIDIA Jetson TK1](https://developer.nvidia.com/blog/low-power-sensing-autonomy-nvidia-jetson-tk1/) — Jetson TK1 上的低功耗感知与自主系统。

## 2014 年 7 月（4 篇）

- **07-17** [CUDA Pro Tip: Occupancy API Simplifies Launch Configuration](https://developer.nvidia.com/blog/cuda-pro-tip-occupancy-api-simplifies-launch-configuration/) — CUDA 小技巧：占用率 API 简化 kernel 启动配置。
- **07-23** [Accelerating Graph Betweenness Centrality with CUDA](https://developer.nvidia.com/blog/accelerating-graph-betweenness-centrality-cuda/) — 用 CUDA 加速图的介数中心性计算。
- **07-24** [CUDA Spotlight: Women and CUDA](https://developer.nvidia.com/blog/cuda-spotlight-women-cuda/) — CUDA 聚焦：上线“Women and CUDA”网站。
- **07-29** [Calling CUDA-accelerated Libraries from MATLAB: A Computer Vision Example](https://developer.nvidia.com/blog/calling-cuda-accelerated-libraries-matlab-computer-vision-example/) — 从 MATLAB 调用 CUDA 加速库：计算机视觉示例。

## 2014 年 8 月（7 篇）

- **08-04** [Accelerate R Applications with CUDA](https://developer.nvidia.com/blog/accelerate-r-applications-cuda/) — 用 CUDA 加速 R 语言应用。
- **08-07** [CUDA Pro Tip: Optimize for Pointer Aliasing](https://developer.nvidia.com/blog/cuda-pro-tip-optimize-pointer-aliasing/) — CUDA 小技巧：用 __restrict__ 处理指针别名以获得更好优化。
- **08-13** [Unified Memory: Now for CUDA Fortran Programmers](https://developer.nvidia.com/blog/unified-memory-cuda-fortran-programmers/) — 统一内存现已支持 CUDA Fortran。
- **08-20** [10 Ways CUDA 6.5 Improves Performance and Productivity](https://developer.nvidia.com/blog/10-ways-cuda-6-5-improves-performance-productivity/) — CUDA 6.5 的十项性能与生产力改进。
- **08-21** [CUDA Spotlight: Michela Taufer on GPU-Accelerated Scientific Computing](https://developer.nvidia.com/blog/cuda-spotlight-michela-taufer-gpu-accelerated-scientific-computing/) — CUDA 聚焦：特拉华大学 Michela Taufer 的 GPU 科学计算。
- **08-25** [Remote Application Development using NVIDIA Nsight Eclipse Edition](https://developer.nvidia.com/blog/remote-application-development-nvidia-nsight-eclipse-edition/) — 用 Nsight Eclipse 版进行远程应用开发。
- **08-28** [CUDACasts Episode 20: Getting started with Jetson TK1 and OpenCV](https://developer.nvidia.com/blog/cudacasts-episode-20-getting-started-jetson-tk1-opencv/) — CUDACasts 第 20 集：Jetson TK1 与 OpenCV 入门。

## 2014 年 9 月（6 篇）

- **09-02** [3 Versatile OpenACC Interoperability Techniques](https://developer.nvidia.com/blog/3-versatile-openacc-interoperability-techniques/) — OpenACC 与 CUDA 库、CUDA 代码互操作的三种技巧。
- **09-04** [CUDA Pro Tip: Always Set the Current Device to Avoid Multithreading Bugs](https://developer.nvidia.com/blog/cuda-pro-tip-always-set-current-device-avoid-multithreading-bugs/) — CUDA 小技巧：多线程程序中总是显式设置当前设备以避免 bug。
- **09-07** [Accelerate Machine Learning with the cuDNN Deep Neural Network Library](https://developer.nvidia.com/blog/accelerate-machine-learning-cudnn-deep-neural-network-library/) — cuDNN 深度神经网络库发布：加速深度学习训练与推理的基础原语。
- **09-17** [CUDA Spotlight: Dr. Cris Cecka on GPU-Accelerated Computational Mathematics](https://developer.nvidia.com/blog/cuda-spotlight-dr-cris-cecka-on-gpu-accelerated-computational-mathematics/) — CUDA 聚焦：哈佛 IACS 的 Cris Cecka 与 GPU 计算数学。
- **09-18** [Maxwell: The Most Advanced CUDA GPU Ever Made](https://developer.nvidia.com/blog/maxwell-most-advanced-cuda-gpu-ever-made/) — 第二代 Maxwell（GM204）：迄今最先进的 CUDA GPU。
- **09-24** [CUDA Pro Tip: Use cuFFT Callbacks for Custom Data Processing](https://developer.nvidia.com/blog/cuda-pro-tip-use-cufft-callbacks-custom-data-processing/) — CUDA 小技巧：用 cuFFT 回调在 FFT 前后做自定义数据处理。

## 2014 年 10 月（6 篇）

- **10-01** [CUDA Pro Tip: Optimized Filtering with Warp-Aggregated Atomics](https://developer.nvidia.com/blog/cuda-pro-tip-optimized-filtering-warp-aggregated-atomics/) — CUDA 小技巧：用 warp 聚合原子操作优化过滤（流压缩）。
- **10-07** [Benchmarking GPUDirect RDMA on Modern Server Platforms](https://developer.nvidia.com/blog/benchmarking-gpudirect-rdma-on-modern-server-platforms/) — 在现代服务器平台上测试 GPUDirect RDMA 性能。
- **10-08** [The Next Wave of Enterprise Performance with Java, POWER Systems, and NVIDIA GPUs](https://developer.nvidia.com/blog/next-wave-enterprise-performance-java-power-systems-nvidia-gpus/) — Java、IBM POWER 系统与 NVIDIA GPU 带来的企业级性能。
- **10-13** [CUDACasts Episode 21: Porting a simple OpenCV sample to the Jetson TK1 GPU](https://developer.nvidia.com/blog/cudacasts-episode-21-porting-simple-opencv-sample-jetson-tk1-gpu/) — CUDACasts 第 21 集：把 OpenCV 示例移植到 Jetson TK1 GPU。
- **10-15** [Deep Learning for Computer Vision with Caffe and cuDNN](https://developer.nvidia.com/blog/deep-learning-computer-vision-caffe-cudnn/) — 用 Caffe 与 cuDNN 做计算机视觉深度学习的入门指南。
- **10-23** [Optimizing the High Performance Conjugate Gradient Benchmark on GPUs](https://developer.nvidia.com/blog/optimizing-high-performance-conjugate-gradient-benchmark-gpus/) — 在 GPU 上优化 HPCG 高性能共轭梯度基准。

## 2014 年 11 月（5 篇）

- **11-11** [12 Things You Should Know about the Tesla Accelerated Computing Platform](https://developer.nvidia.com/blog/12-things-tesla-accelerated-computing-platform/) — 关于 Tesla 加速计算平台的 12 件事。
- **11-13** [Embedded Machine Learning with the cuDNN Deep Neural Network Library and Jetson TK1](https://developer.nvidia.com/blog/embedded-machine-learning-cudnn-deep-neural-network-library-jetson-tk1/) — 在 Jetson TK1 上用 cuDNN 做嵌入式机器学习。
- **11-14** [How NVLink Will Enable Faster, Easier Multi-GPU Computing](https://developer.nvidia.com/blog/how-nvlink-will-enable-faster-easier-multi-gpu-computing/) — NVLink 如何让多 GPU 计算更快更简单。
- **11-17** [Increase Performance with GPU Boost and K80 Autoboost](https://developer.nvidia.com/blog/increase-performance-gpu-boost-k80-autoboost/) — 用 GPU Boost 与 K80 Autoboost 提升性能。
- **11-18** [Interactive Supercomputing with In-Situ Visualization on Tesla GPUs](https://developer.nvidia.com/blog/interactive-supercomputing-in-situ-visualization-tesla-gpus/) — 在 Tesla GPU 上做原位可视化的交互式超级计算。

## 2014 年 12 月（3 篇）

- **12-01** [Porting GPU-Accelerated Applications to POWER8 Systems](https://developer.nvidia.com/blog/porting-gpu-accelerated-applications-power8-systems/) — 把 GPU 加速应用移植到 IBM POWER8 系统。
- **12-08** [ArrayFire: A Portable Open-Source Accelerated Computing Library](https://developer.nvidia.com/blog/arrayfire-portable-open-source-accelerated-computing-library/) — ArrayFire：可移植的开源加速计算库。
- **12-16** [How We Achieved Record Finance Benchmark Performance on Tesla K80](https://developer.nvidia.com/blog/how-we-achieved-record-finance-benchmark-performance-tesla-k80/) — Tesla K80 如何创下 STAC-A2 金融风险基准纪录。
