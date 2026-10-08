# 独立复核：实际环流应力的 Gaussian 接触桥接

日期：2026-10-09。审查者：/root/reflection_stress。
对象：[gaussian-loop-bridge.md](gaussian-loop-bridge.md)，完整 G1–G30 与来源/有限检查范围。
状态：**通过，未发现需要修订的数学内容。** 本记录为解析独审，没有重跑作者已经通过的有限枚举。

## 1. 审查范围及依赖

审查重新推导了准确联合表示、实际 plaquette 矩阵的方向和归一化、G9 的统一 Schwartz 因子、Gaussian 去卷积、全部固定阶 cumulant 恒等式、势响应的两次条件化顺序以及真实 RN 源变化预算。只采用已经独审过的本 unit signed-source Gaussian domination、连续 Schwartz 矩半范数前提 M，以及第三批实际环流 L15–L19 的配置恒等式；此次读回了这些具体公式。

另外从 GitHub 按固定 commit 3a3508a4335e81173eb42b3517cce6b2e4fddad2 读取并完整核对了三份 peer 原稿：

- 3.3.5 auxiliary-field.md，blob e6262a97d57b0160c67e64d2c2db599939728941：有限平方完成、无限自由态构造、不同点条件法则、指数逆核、源和矩转移限制。
- 3.3.5 auxiliary-response.md，blob 89f12c38bd58745a15acf5c9fa99c966620d86cc：固定 φ 的物理响应、Gaussian 条件二次式及 Hessian 接触；也读了非紧性与辅助参数限制，但这些不被当作当前新估计的前提。
- 3.3.5 auxiliary-ward.md，blob 5c8a4255d7e5fb152973034cb8aaacf39489742a：线性场变换的 Ward 分解、潜势项和格点链式法则障碍、条件性的连续结论。

这些来源提供精确表示和有限恒等式，未提供本稿尚缺的宏观应力估计。其角色与作者的归属说明一致。

## 2. 实际方向与二阶源消去

令 N 为 NN 邻接矩阵，M=A_h/(2a²)，B=λI+βN。直接重建 L15 给 A_h 的向前矩阵元 J_i(x)、J_j(x)，反向取负；其行和是准确的离散 div J，故为零。由 L16，

\[
\frac1{2a^2}\sum_ph_pD_p
=\frac{\beta}{4a^2}\sigma^{\mathsf T}[N,A_h]\sigma.
\]

因此 H=[M,B]=−β[N,A_h]/(2a²) 与 G7 的负号准确一致，
S=σᵀHσ/2=T^0(e^a)。H 对称，λ 项消失，且其对角矩阵元为 2β 倍 M 的行和，所以没有遗漏自旋平方常数。G7 保留真实分量位置以及对称非对角的双计数。

将整个 stencil 作用在连续测试函数上，A_h f 中每条边均可借行和零写成“J 乘 f 的一阶差”；J 及其每个固定导数均为 O(a)。故 M 在需要的一阶较高 Schwartz 半范数到目标半范数之间一致有界。实际居中位置令两个方向的奇误差相消，给 G11 的 v_h·∇f+O_S(a²)，符号为 v_h=(∂_jh)e_i−(∂_ih)e_j。

更关键的是无需用 G11 的近似便有

\[
[M,B_a]=\beta a^2[M,\Delta_a].
\]

C_a 的 Neumann 展开在每个 Schwartz 半范数上收敛一致：n 次平移的权重损失至多是 n 的固定多项式，而 (6β/λ)^n 几何可和。Δ_a 从较高有限半范数到较低半范数一致连续。因此

\[
HCf_a=a^2(g_a)_a
\]

确实具有所有固定 Schwartz 半范数统一的 g_a。此结论没有对随机 spin 或 φ 做 Taylor 展开。H 的有限作用范围还保证 HCf 支撑在 h 的固定物理 collar；再施 C 会失去紧支撑但保留统一 Schwartz 性。

任意统一 Schwartz sampled source 的 lattice H^{-1} energy 是 O(a^{-5})。对 G14 的源多出的 a² 平方后，energy 为 O(a^{-1})。full signed-source Gaussian domination 因此给 ||X||_p≤C_p|b_a|a^{-1/2}；另一项由 CHCf 的 a² 和两条 sampled ℓ² 范数得到 b_a²a^{-1}。作者的 Poisson alias 说明足够：非零 alias 在整个 Brillouin cube 都远离原点，Schwartz 衰减压倒共同 a^{-3} 因子，三维 |k|^{-2} 可积。

在 M 下，对 a-dependent g_a 使用的确是连续 Schwartz 半范数界，故进一步得到 O(a²)。仅对逐个固定函数有界的弱版本不够；作者采用的是已经明确列出的较强 M，没有遗漏这一量词。

## 3. 去卷积和 connected 插入

对任何固定 spin law，写 ψ=σ+η，η 独立 Gaussian(0,C)。展开 Q 的三部分后，条件 Wick 公式准确为

\[
E_\eta[Qe^{t\psi}\mid\sigma]
=e^{t\sigma+tCt/2}
\left(S+\sigma^{\mathsf T}HCt+\tfrac12t^{\mathsf T}CHCt\right).
\]

这重建 G15，并固定 G16 中 iX 与负的半个二腿 contact。取虚 source 后外部指数模为一，因此 G17 只需 G14，无需 M。exp(q/2) 是精确 Gaussian 去卷积因子；虽 q→0，删除它仍会乘上未知大小的 raw stress expectation，作者正确保留。

G18 的 finite normal product 正好消去不连到 stress 的纯外腿 Gaussian contractions。逐个求导后，一腿各出现一次，两腿的 1/2 被两个排列消掉，得到 G19；没有漏掉重复/重叠 Schwartz 测试的 collision。

为了独立核对 G20，令 Z(t)=E exp(Σt_rΦ_r)，先对含 uQ 的对数 generating function 在 u=0 求导。去掉共同 Gaussian factor 后该导数是

\[
\frac{E[Se^{\sum t\Phi}]}{Z(t)}
+\sum_rt_r\frac{E[X_re^{\sum t\Phi}]}{Z(t)}
+\frac12\sum_{r,s}t_rt_s\,b_a^2 f_r^{\mathsf T}CHCf_s.
\]

对不同 formal labels t_1,…,t_n 求导，第一项给 physical stress cumulant；第二项给恰好 Σ_rκ(X_r,Φ_{s≠r})；最后确定性 quadratic 项只在 n=2 留下。因而作者的 G20 对任意固定阶与重叠探针成立。这里的 formal labels 可以对应相同测试函数，不要求空间不相交。

由 ||Φ||_p≤C_p|b_a|a^{-5/2} 与 ||X||_p≤C_p|b_a|a^{-1/2}，有限 cumulant partition 每项给

\[
C_n|b_a|^n a^{2-5n/2}.
\]

对 b_a=c a^{3−Δ}，n=2 为 a^{3−2Δ}，n=4 为 a^{4−4Δ}；确定性两腿项为 a^{5−2Δ}，更小。这两个结论在题面 Δ∈(1/2,1) 内无条件趋零。更高偶数阶不被此一般界自动关闭。全局 spin flip 使奇数外腿的响应为零。

n=2 的三变量混合矩确与 connected 版本相同，因为 S/Q 均中心化且所有单 spin 场均值为零；n=4 则需保留 connected 约定。作者没有把内部 Gaussian pair q_{rs} 乘未知低阶 raw response 的项静默丢掉。

## 4. 完整势响应与 RN 余项

这里必须按作者采用的次序条件化。G3 首先允许在 φ-measurable 可积 observable 中把 tanh φ_x 替换成 σ_x；(Mφ)_x e^{tψ} 符合条件。它没有给随机变量或给定 σ 的等式。替换后再用 φ=Bψ 并按 σ 积分：

\[
E_\eta[\sigma^{\mathsf T}MB\psi\,e^{t\psi}\mid\sigma]
=e^{t\sigma+tCt/2}
\left(\sigma^{\mathsf T}MB\sigma+\sigma^{\mathsf T}Mt\right).
\]

M skew 与 B symmetric 给 σᵀMBσ=σᵀ[M,B]σ/2=S；BC=I 给线性接触恰为 M。因此 G25、G26 均正确，没有 Gaussian Hessian 项。该条件替换对无限体积也合法：C 的指数核使 ψ-source 成为可测且可积的 φ-observable，虚 source 为有界指数，real generating source 在固定 a 也有所需 Gaussian exponential moments。

另独立核对 auxiliary Ward score 的符号：

\[
(CMB)^{\mathsf T}=-BMC=-M+HC,\qquad
CHC=CM-MC.
\]

这与 Q−V 的源响应及 G15 的接触抵消一致。

真实 permutation 的正向 source 增量是

\[
\delta_p^+=b_a\sum_{k=0}^3\sigma_{p_k}
\{f(ap_{k+1})-f(ap_k)\},
\]

负向将 k+1 换成 k−1。两者之差除以 2a² 并乘 h 求和，准确为 Φ(Mf)，所以 G28 的正 i 号正确。各增量有确定界 C|b_a|a；两次 exponential Taylor 二阶余项为 Cb_a²a²。活跃 plaquette 数 O(a^{-3})，再乘 raw a^{-2}，得到 G28/G29 的 Cb_a²a^{-3}。源特征指数模为一，故这一预算不需要 M。它也不需要把 M 近似换成 continuum v·∇。

正常积 polynomial 版本使用固定阶乘积展开，至少两次有限-cycle 增量才进入余项，未变的场乘积仍需 M。这与作者的有条件陈述一致。G29 保留了与 G17 相同的 deterministic deconvolution 因子，没有错误地将辅助势与原 RN remainder 作随机变量识别。

## 5. 结论强度、检查和冻结状态

主稿建立了一个具体的原模型响应比较，而非应力存在或 Ward 消失定理。G30 的 common finite Z_T 仍是待确定量；高斯表示没有证明它非零、与源及外态无关，也没有使 V 小。由离散应变到连续应变的 O(√a) 仍乘实际外部 L² 范数；需要 M 的地方没有被无 M 的 characteristic 结论覆盖。

λ 的常数只对 (6β,∞) 内紧区间一致；没有隐含 λ→6β 或随 a 增长的结论。有限自由态与 fixed-mesh Schwartz 和的 passage 在指数核及有限矩下合法，没有交换临界/体积/格距极限。

已读作者 check/gaussian_loop_bridge.json 的结果和校准说明。其 rational spin mixture 与 rational covariance 检查的是任意 spin law 的 Gaussian contraction algebra，不被用作 HS conditional spin law 的证据。原模型 G3 依赖解析平方完成和指定自由极限；本独审已核对。没有新增有限枚举，也没有用离散有限检查替代 G9 的源预算或任何未知临界结论。

完整 G1–G30 的上述范围通过。本记录不修改作者主稿。

