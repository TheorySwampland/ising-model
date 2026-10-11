# TR 作者交接与来源范围

Unit：**Ising 3.3.9**。批次：13。作者：**trace_response**。日期：2026-10-11 UTC。

## 1. 当前结论和冻结对象

新主稿 [work/trace-response.md](../work/trace-response.md) 完成 TR1–TR28。提交指定非作者完整审查之前的作者冻结身份为：

| 对象 | 字节 / LF | SHA256 | Git blob |
|---|---:|---|---|
| work/trace-response.md | 28,209 / 338 | 9ff475dd7bdea43256fe5c2fad0f094500e2dd2081c60f96e8cc14d2443dfeac | 798b6a751a79155e844fafc9ec6486e88da465c8 |

**最强新结果**：在题目指定的原无限临界自由态中，对每个实 Schwartz 探针、所有实数 N≥1，原磁化与实际 period-seven trace 的线性保留自旋场之间，有完整 subGaussian 误差：

\[
 \log E_{\mu_c}\exp\left[t\left\{\sum_x f(x/N)\sigma_x-
             7\sum_{s\in S}f(s/N)\sigma_s\right\}\right]
 \le C\mathfrak q(f)^2N^3t^2/2.
\]

因而固定纯幂场差在每个固定 Lᵖ 中为 O(a^(3/2−Δ))，并在此前固定的负阶 Hermite Hilbert 范数及 S′ 中趋零。这里 coarse observable 是固定线性观测 7τ_s，作用半径为零；不再需要把 PD 的非线性 Ψ 的作用半径随 a 增大。严格比例 seven 来自原周期密度，不是拟合的幅度。

实际线性 trace 源继承原磁场的 Lee–Yang 性质，其方差与原方差之比趋一；规范第四亏损、固定复场生成函数和固定阶磁响应之间的误差为 O_f(χ_ceil(N)^−1/2)。另有在共同原方差分母下、全实 t 的真实有限探针压力比较 O_f(t²χ^−1/2)，容许 T_N⁴=o(χ_ceil(N)) 的消失误差窗口。

**没有取得正四阶幅度。** 线性 trace 的归约使这个缺口可以直接在实际保留自旋上研究。原題的固定指数及常数、全网格极限、全部混合矩、非高斯实 Schwartz 见证、完整 OS/聚类、分离点光滑性、二点规范与 Möbius 条件仍 OPEN。

## 2. 必须保留的模型边界

- 目标是原 μ_c 的实际边缘 ν=μ_c|S；不把自由截断有效势的 Gibbs 律当作同一个 trace。
- TR11 的源必须是固定实 Schwartz f 的缓变取样；一般化允许固定实周期 mask，其常数依赖固定周期。没有对改变周期单胞或任意非周期删点集合的统一估计。
- TR11、TR25 和 S′ 传递允许全部实有号 Schwartz 探针；Lee–Yang、原方差比较和 GHS 压力一节另要求固定非零非负 Schwartz f。题面的非高斯见证并未被缩为非负探针。
- 线性化证明使用原无限、齐次、零场临界自由态。不能把它扩张为任意缺边有限自由图上的统一 Gaussian domination；主稿两处明确保留这个限制。
- 所有完整源尾先在固定 N 下去掉；全部 N 是实数，全部 a↓0 是实网格，不挑整数尺度子列。
- TR21 的两侧都采用原 V_N 作分母；TR22 与 TR23 则明确各自方差规范。两个规范没有混用。
- 与 root 的均匀非零背景磁压分支分开：本稿 TR21 是实际固定空间探针的两条倾斜，证明从零场耦合误差及真实 GHS 曲率出发，没有把 FSS 原 proof 套在任意不均匀背景场上。

## 3. 关键证明检查点

### 3.1 原 Gaussian domination 与零模

采用 FSS Theorem 2.1 的指数形式：log E exp σ(Σ∂ᵢhᵢ)≤(2β)^−1Σ||hᵢ||²。原模型每条无向最近邻边计一次，所以 J=β_c。有限 tori 上的 divergence 总和严格为零。

主稿先补足临界状态识别：继承已核实的 m_c^+=0；plus/minus 的单调耦合在每点的期望差为零，所以两配置逐点几乎处处相同，临界 Gibbs 态唯一。有限 tori 的每个局部子极限满足原 DLR；唯一性使整族 tori 收敛到题目指定自由态。对固定有限 h，先去 torus 体积，再通过截断 h 而非截断 divergence，去 ℓ¹ 源尾。

因此没有把一个含未知零模的 Fourier inverse 直接放进估计，也没有将周期 r·f_N 误当作恰有零总和；其非零总和在下述 product-rule remainder 中单独支付。高阶矩和复生成函数依赖原指数定理，不由二点方差界臆推。

### 3.2 周期原函数与原尺度

r(x)=x₁+2x₂+3x₃ mod 7。作者独立使用一方向原函数

a(0,…,6)=(3,−3,−2,−1,0,1,2)，max|a|=3。

逐个残基、包括 6→0，满足 a(r+1)−a(r)=1−7·1_{r=0}。对 h_N=a(r)f(x/N)，精确有

(1−7·1_S)f_N=∂₁h_N−a(r+1)∂₁f_N。

第一项由 FSS 付 O(Σ f_N²)=O(N³) 参数；第二项有 pointwise 包络 C q(f)N^−1(1+|x|/N)^−6。用原 χ_n≤Cn² 的盒源方差 O(R⁵) 和 dyadic L² 三角预算，得到其非负绝对值源方差 O(q(f)²N³)。signed-source MGF 先由零場 GKS 展开比较到绝对值源，再沿真实正源用 GHS。最后以最优 Hölder 合成两个可能相关的误差。

root 稍后独立给出更锐的三方向单胞关系：对 r=7·1_S−1，−Δr=7r，取 u=r/7 后 cell 平均 Σ(∂ᵢ*u)²=6/7。本稿不使用这项后到信息，也不因此增加一次独立数学确认；保留一方向原函数以保持证明短而可独立检查。root 的常数优化用于另一均匀背景分支。

### 3.3 实际线性 Lee–Yang 与四阶量

A_N=7Σ_S f_Nτ_s 的真实 ν-MGF 等于原 Ising 模型仅在 S 上加正源的 MGF。有限图上把零系数加 ε>0，再以 Hurwitz 去 ε；固定源自由体积极限和 ℓ¹ 源尾都局部一致。bounded-source 的原 canonical product 因而直接可用，完全不需要有效势的每个多体单项式系数非负，也没有对 Ψ 宣称 Lee–Yang。

η_N²=C q(f)²N³/V_N。原 MGF 误差给 |sqrt(V_N^S/V_N)−1|≤η_N。各自方差规范的两个变量 X,Z 满足 diff 的 subGaussian 参数≤4η_N²，而二者各自参数为一。四次方分解再配 Cauchy–Schwarz 和六阶 subGaussian 矩界，明确支付第四亏损差 O(η_N)。

TR23 用共同配置上的指数插值：插值本身的参数≤1，因此误差为 2η_N|z|exp[(Re z)²]。复域导数经 Cauchy 支付；真实 log-response 的分母在实轴≥1。Rouché 只在有实际非零边界 modulus 的 contour 上使用，不虚构 first-zero simplicity 或 uniform contour margin。

### 3.4 全实 t 压力比较

作者给出一般 elementary lemma：若 p'',q''∈[0,B²]，且变量差的 subGaussian 参数为 e²，则 |p(t)−q(t)|≤(Be+e²/2)t²。Hölder 给 p((1+δ)t)/(1+δ) 的上界项；恒等式 s p'(s)−p(s)=∫₀ˢ u p''(u)du 给其 δ 导数≤B²t²/2；取 δ=e/B，再互换二律。主稿明确负 s 的积分方向，零参数由连续性处理。

共同原分母时 B=max(1,r_N)、e=η_N，得到 η_N+3η_N²/2；各自方差规范时 B=1、e=2η_N，得到 2η_N+2η_N²。没有微分一个已排序的压力不等式来断言响应排序。

### 3.5 全 Schwartz 与 S′

TR25 是原固定 c、Δ 的直接乘法，不假设候选方差已经有界。PD 已审的 q(h_k)≤Cλ_k⁵ 与 −8 Hermite 范数恰给可和权 λ_k^−6，因此 E||差||²≤C a^(3−2Δ)。固定高 p 的误差把一方已有的全部混合矩极限传给另一方；证明明确保留“一方已有高阶矩界”的条件。

TR27 的 g₀−A 是 E(M−A|S)，所以 conditional Jensen 原样保留 subGaussian 参数。合成 PD 的权迁移预算后，Ψ_∞−7τ 的缓变和仍只剩 O(N³) 参数。这里是集体源结果，不是单点 Ψ=7τ 的断言，也没有把固定有限 R 的局域化误差误报为消失。

## 4. 实际读取的本 unit 依赖

以下身份都由原始 UTF-8 字节计算；这类静态身份检查不是数学程序或独立数学审票。

| 依赖 | 完整身份 | 本批实际读取和用途 |
|---|---|---|
| work/periodic-decimation.md | 37,028 B / 579 LF；SHA256 d317b1509eb0e8b57498b79b140aef7bcfddc2be94e4eb3d71fa707f227d3ccd；blob 3bf5b071186c27b871150722e05f392ff5f60def | 全文 LF 1–579，分三段完整读；采用实际 trace、闭星、PD38–PD39 源尾、PD44 Hermite 及 PD29/PD37 的条件观测身份。原 PD 指定审查也全文读。 |
| msg/review-periodic-decimation.md | 21,606 B / 236 LF；SHA256 2a492db32cc04135a4111028f8ee3c0a7e8cd4f55389fe1040f7139fab927a07；blob 7e48e3ce36195f3f486e6e26202086496adcc2eb | 完整 LF 1–236。其 PASS 按原范围继承，不把本作者读审票算作重做全部祖先。 |
| work/multi-port-budget.md | 33,114 B / 513 LF；SHA256 a1e51ad40c4f5eb395ae550f9336ddf2685a62d9194877bca6431d6835461779；blob c61f2228aa7f1c81ebc3e0d18a8ad682bc50abd7 | LF 1–85 实际读，其中主用 MP1 的 source/χ 合同；还见其 FSS 原引用和严格 β 的身份说明。没有重读整份 513 LF，没有重跑 Watson。 |
| work/magnetic-window.md | 21,184 B / 404 LF；SHA256 d12469fbcacb2ee06791d25ab853e24eee982b415fa15d949b07e6a2ff45d9f2；blob e5f3a966d5af1991c197106e07fd68a62fdf6951 | 完整 LF 255–304，即 §5 前段 MW24–MW27 及 full-Schwartz/real-N 证明。采用原方差、固定比例 χ、衰减源尾；不采用该稿未读取其他磁压命题。 |
| work/real-response.md | 18,411 B / 362 LF；SHA256 a253a6fcedd029ec83259942d397feaa53fd5584b2ce21432f3b19465586b0b8；blob 11da5317724ca6acf22f66e39651bbfabae14733 | LF 220–246，实际完整 RR19 和 ADCS 来源段。仅继承 m_c^+=0，无定量 boundary amplitude。 |
| work/magnetic-scale-10.md | 24,059 B / 384 LF；SHA256 da9b0fb8d5d3b24b631ff8999ac02b56c591203ebde1bf9f92a325c2a9cc4445；blob 6ea0035516a3711a4d1861556b1c0709b2a3ad57 | LF 51–96，MS10.6–MS10.11 及 MS10.8 的完整 bounded-source/finite-volume/ℓ¹/Hadamard 范围证明。采用 product 合同，不采用其余磁半径结果。 |
| work/odd-source-gas.md | 26,256 B / 423 LF；SHA256 b4680bf505bc9ae80ec99d987a7d5ee3cf3e45a079e72a6d074fcdead97564b5；blob 49e08922eb59f3782205d2d406f34d19ac55e7ec | LF 125–211：OSG10 的 multivariate LY 应用、OSG11–OSG16，及 OSG17 定义起始。只采用 OSG13 bounded-source product 和其明确经典来源范围；实际 spatial Poisson 定理未在本稿作新前提。 |
| msg/infrared-source-reconstruction.md | 10,156 B / 206 LF；SHA256 e9f4b0cb0af2ae5f489d5f1ab383aef46960e107ee4f9c1b3d872fb217a2ccad；blob 74be3e4f0ebe1d3653678ce21c3c92c391a4ee83 | 完整 LF 1–206，探索性读。最初考虑非零频率 spectral aliasing；最终 periodic primitive 证明没有调用其 Fourier sliding 命题，故不把这份文稿的新读当作额外关键依赖。 |

另外实际读过 work/magnetic-scale.md 的 LF 1–90，寻找 critical continuity 的旧定位；其强 susceptibility exponent、regular-scale 命题不是本稿的采用输入。input/source-index.json LF 145–175 只作 ADCS / GHS / Lee–Yang 旧 locator，未把来源索引摘要当新定理。若 source index 登记这些探索性读取，应保持“定位或未采用”的边界。

完整读取当前临时指南 /workspace/scratch/4c66b6323be0/batch-13-remote-AGENTS.md；本 unit ENTRY.md 67 LF、input/problem.md 18 LF、input/README.md 23 LF 均全文读。没有打开 AGENTS2；旧文件保持不改。本稿不采用任何新 peer 数学内容。

## 5. Primary 实际读取和失败记录

FSS 原件：J. Fröhlich, B. Simon and T. Spencer, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*, CMP 50 (1976), 79–95，DOI 10.1007/BF01608557。

- URL：https://math.caltech.edu/SimonPapers/65.pdf 。本批 web 打开成功，ref turn325view0。
- 主用读取：printed pp.81–84，网页提取 LF 87–241；包括模型约定、Thm 2.1–2.3、Lemma 2.4、Thm 2.1 的完整 transfer/Schatten-Hölder proof、Cor 2.5 与全部 proof。视觉页也包含 p.84 底端 Thm2.6 的陈述；其 p.85 proof 没有读取或采用。
- 实际视觉核查：缓存 /workspace/scratch/4c66b6323be0/multi-port-fss76-page-03.png 至 page-06.png 四页，printed 81、82、83、84。它们先前已生成，本批新做的是实际看页和公式核查，没有把旧渲染称为新运行数学证明。
- 实际本地 PDF 缓存 /workspace/scratch/4c66b6323be0/multi-port-fss76.pdf：1,404,869 B，SHA256 108b70f69d707c77c46bb4d4870c9df43be635394d3013be043f8f1a566178e1。此为实际检查所用缓存身份；没有另称已比对当次网页下载字节与整个缓存文件逐字相等。
- 采用 Thm 2.1 的真实指数估计；Cor 2.5 仅用来核零模处理思路，没有作为另一未付 ergodicity 前提。未新读第 3 节 phase transition proof、Watson integral 证明/程序、全篇其他段或其 Hölder 祖先文献。
- 阅读 PDF skill 的完整说明后，按 read-only 模式使用已有 PDF 和真实页图；没有生成 PDF 成果，故未触发 authoring marker。

ADCS 尝试：先打开 https://arxiv.org/html/1311.1937v3 ，再打开 https://arxiv.org/pdf/1311.1937v3 ，均返回 DisabledError（web refs turn328view0、turn329view0）。这两次不记为原文阅读。原 critical continuity 仍仅按已审 RR19 继承；没有因 URL 失败扩张或缩减其已知正确模型范围，也没有反复重试。

## 6. 失败方向、修订与后续审查

初始考虑以 Fourier 非零频率界支付周期抽样误差。这个方向本身可行的可能性未被否定，但会引入谱密度、零频原子与整函数高矩的额外账本。实际发现 bounded periodic primitive 后，采用原指数 Gaussian domination，可直接避免只控制二阶矩的缺口。既有 Fourier source reconstruction 的新读保留为探索记录。

GKS leg comparison 只给固定常数双侧方差，不能供给 exact retained amplitude，更不能推出正四阶幅度。它保留下来作为 independent susceptibility 接口 TR13–TR14；精确 smooth-source amplitude 由 TR11 支付。

作者自查发现并修正了两处 LaTeX spacing backslash 转录，以及误写的旧 product 编号 OSG19→OSG13；没有改变数学命题、常数或采用范围。一个用来修转录的临时正则过宽，随即在同一次作者自查中恢复所有正确的 qquad；最终逐条输出核对 spacing 命令，文件无额外控制字符。此为排版/元数据修正，不记作数学反例、独立复核或数学程序。

指定非作者审查建议重点核 TR5→TR6 的原自由态识别、TR8 的 product-rule 符号与尾项、TR18 两次 variance normalization、TR20 的全实轴 Hölder 曲率常数、TR23 的实部平方指数、以及 TR26 的 Hermite 指数和 mixed-moment 条件。主稿与本交接完全交由 root 后续指定；作者不自行给独立 PASS，不自行提交。

数学程序运行次数：**0**。没有新模拟、枚举、Watson 执行、有限图搜索、Lean 或随机电流程序。所有数学为解析推导；执行过的 uv run Python 仅用于新文稿保存、文本修复和字节/hash/控制字符元数据。
