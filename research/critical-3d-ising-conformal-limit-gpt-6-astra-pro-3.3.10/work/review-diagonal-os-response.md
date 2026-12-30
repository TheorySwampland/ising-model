# 非作者独审：实际 diagonal traceless 接触矩阵与完整坐标 OS 接口

日期：2026-10-09 UTC。Ising 3.3.10，第七批。审阅者：/root/retained_transport，非作者 /root/spectral_boundary。研究基线 `c7096116896b587e2d19d4882a231cc704618627`。

**结论：批准 [diagonal-os-response.md](diagonal-os-response.md) 全稿 DO1–DO28。无本次发现而尚未修正的数学问题。** 审查对象的正文为 316 行、22692 字节，Git blob `858e365036ca4ff358dac261e7580555babf75e8`（作者更新批准状态会改变 blob，不改变本次审查的公式内容）。

批准实际临界原态、实际距离二中心自旋对的全矩阵 ordinary 接触余项、任意不同复源的双 Dirichlet 界、严格支撑下全部原生坐标 site/bond 及所列原生对角 site 面的 Eg OS 上界、完整 pointwise-traceless Q⁰ 的任一坐标 OS 上界，以及 DO26 的有间隙保留相位替换。DO27–28 的逆三次矩与两个 little-o 推论也成立。没有批准 scalar trace、一般法向、raw O(1)、非零 Ward matching 或原题完整共形极限。

## 1. 全文读取、来源与独立核验范围

本次完整读 DO 主稿；完整重读本 unit [diagonal-shear-variance.md](diagonal-shear-variance.md) D1–D12 及其 [非作者独审](review-diagonal-shear-variance.md)，blob 分别为 `251805bf719fb5d9de50b1a25a3329df548dafd7`、`89b3c9d45e2462666e45810527a94d16bce9aaaa`。独立重算其原生对角反射几何，确认 DO15 所用负尾确从 lag 1 开始。

经 GitHub plugin 在固定 commit `c7096116896b587e2d19d4882a231cc704618627` 亲自重取并完整读取平等 peer 3.3.5 的两份原文，返回 SHA 与 DO 来源表逐项相符：

| 原文 | 固定 Git blob | 本次采用范围 |
|---|---|---|
| [symmetric-contact.md](https://github.com/TheorySwampland/ising-model/blob/c7096116896b587e2d19d4882a231cc704618627/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/symmetric-contact.md) | `a9b34f065952dd8a0e3788cee346935586a7cc1f` | 全文 SC1–SC39 及失败记录已读；独立核验 SC9–SC35 的矩阵方法，SC39 的 contact-to-OS 逻辑；不将其不同 NN observable 或 SC36 下界直接移用于距离二自旋对 |
| [review-symmetric-contact.md](https://github.com/TheorySwampland/ising-model/blob/c7096116896b587e2d19d4882a231cc704618627/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-symmetric-contact.md) | `72b6acb8e66ba64ea7a8df18c43340e5f2a8f777` | 全文已读；核对谱种子、两个端点、规范零面、高 alias 与矩阵 frame 等审查点。其批准标签不代替本次 DO 重建 |

另读回本 unit [shear-contact-spectrum.md](shear-contact-spectrum.md) C4–C12 的真实正尾和零纤维/Poisson 差商；[shear-spectral-boundary.md](shear-spectral-boundary.md) SB19–SB20 的全 off-diagonal 接口。SB1–SB26 已由本人上一批全文独审，本批不重复无新风险的 Hardy 证明。也重读自身 RT12–RT19 的原律 Lp 相位桥及正侧记录范围。没有采用 peer 的后续 fusion、点核或 raw O(1) 结论。

本次采用解析复核，不重跑旧 checker；主要风险在矩阵量词、边界代表与支撑几何，有限枚举不能验证这些内容。

## 2. 对象、普通乘子与两种真实反射字符

本对象为 R_i(x)=σ_(x−e_i)σ_(x+e_i)，而 peer 的 K_i 是中心平均 NN 键，两者不同。三条距离二中心对的期望由 cubic symmetry 相等，所以 PR 精确中心化。旧 D2 的任意 signed 源方差对两个独立差分极化合并，确实给二维 E=Ran P 上的有界 ordinary covariance 算子。平移不变性使其 Fourier 表示为 0≼F≼MP、F=PFP，首先只有 a.e. 意义。

对整数 signed permutation，unordered endpoints x±e_i 变成 ρx±e_(π(i))；方向负号只交换一对端点，不产生 anchor shift。因此坐标反射保持全部分量，对角交换 i,j 则使 R_i−R_j 变号。坐标分别偶性与 ordinary covariance 的转置关系使 F 实对称；坐标置换使其共轭协变。DO7–8 的对象与字符均准确。

对于原生对角法向 v=e_i−e_j、切向 w=e_i+e_j 的指标二 anchor 子格，在同一 coset r+Λ 中，normal layer n 的中心投影是 v·r+2n。中面 v·x=v·r+n 把该层反射到 layer 0，并给 observable 负号。最小端点投影为 v·r+2n−1。n=1 时等于中面，合法的**闭半空间 site RP**仍可使用：有限反射不变域内条件于平面自旋，两边是独立的镜像，给完整 RP；继而取原自由态极限。所有 NN 边的投影步长至多一，没有绕过平面的跨侧 NN 边。

因此全部有限切向 covariance 矩阵 C_n≼0 对每个 n≥1 成立，继而有 bounded tangential Fourier multiplier c_n≤0。DO15 的第一 lag 不是从 peer 的 n≥2 范围擅自扩大，而由本对象旧 D4 的实际几何单独支付。coset 不需要在原自旋 endpoint 层上闭合，只需反射正确交换各对并保持 anchor coset。

## 3. 正坐标尾矩与有界光滑余项

固定坐标 OS 空间后，T_i 为真实正自伴收缩，切向 U_z 为与它交换的酉群。由 site/bond RP 得 T_i≥0 的必要条件真实具备；不能仅由坐标偶性或一列非负 Fourier coefficients 代替。三个法向空间在证明中没有被混乘。

种子 ξ_α=[\mathcal R_α(2e_i)] 的端点严格正。其反射中心为 −2e_i，T_i^(n−4) 后第二中心为 (n−2)e_i+z，所以 covariance lag 恰为 ne_i+z。这独立核对了 DO9 的 n≥4，不是 n≥2。矩阵联合谱的切向 marginal 由 c_4 唯一确定且有 bounded density；这允许关于 Lebesgue 切向变量 disintegrate。所有整数 n 取共同好集合，交叉分量用 trace domination 与极化处理，给 DO10。

高谱部分乘 λ^(−4) 的质量至多 16M。其 Poisson 混合产生所有高阶 Fourier coefficients，低于 λ=1/2 的 coefficients 按几何级数衰减，剩下只有有限个低阶项。使用 cos(nt)=T_n(1−s)、||T_n′||∞≤n² 可对几何尾逐项求 s 导数，得 ||A_p||+||A_p′||≤CM，常数独立于好 p。

若 λ=1 有正矩阵原子，它会在频率零点贡献 Dirac 质量；原 bounded density、光滑余项和 λ<1 的正 Poisson 混合都绝对连续，所以该原子必须为零。λ=0 保留在低谱余项，未被除以 λ。DO11 因而是正确的矩阵测度分解。

正 Poisson 积分随 s Loewner 递减。余项的统一导数界给 DO12 的**单边**上控制；不需要也没有错误声明 F 本身单调。远离 s=0 的 kernel 导数统一有界，给独立于所有其余频率的 C_δ。正积分在 s↓0 时单调上升，原连续代表仍有 ||F||≤M，而余项有界，故极限有限。这是实际 Hausdorff 尾矩提供的强于逐系数符号的结构。

## 4. 规范零面与正矩阵缺陷

三个坐标的好纤维导数界分别给内部矩形上的 L∞ 弱偏导数，所以 F 有唯一局部 Lipschitz 联合代表。可等价地先卷积再取具有共同 Lipschitz 常数的一致极限，避免将任意原始坏纤维当作已有代表。

G=F−γΣs_iP 在每个坐标 Loewner 不增。边界值由所需零坐标同时取 ε↓0 的 cofinal 单调上确界决定；有界二次型通过极化确定矩阵。原点处 G(ε,ε,ε)≼G(s)≼G(0)，两端差的 trace→0，因其为正矩阵便有算子范数→0。部分零面先移动非零坐标，使用与小坐标无关的 C_δ，再在零坐标上夹逼。s_i=2 的边界直接由远离零的导数界支付。

这给整个 torus 的连续代表，而非仅沿一条轴的极限。原 a.e. 对称性于是逐点延续。F(0) 与所有分量置换交换且 F=PFP，所以在二维 E 上为 κ_R I_E。正文明确使用

\[
\mathcal D=\kappa_RP-F+\gamma\sum_i s_iP=G(0)-G(s)\succeq0.
\]

它没有错误地要求 F−κ_RP 或其负号具有正性。这一修正缺陷的矩阵正性是后面 frame 论证不可缺少的输入。

## 5. 两个 alias、高频二次代价与完整二维矩阵

对固定好切向纤维，DO15 的负尾从 n=1 开始。H≥0 的 Fejér 平均在零处非负；先固定有限部分和、再送 Fejér 长度到无穷，给 Σ_(n≥1)(−c_n)≤c_0/2。于是尾绝对可和，且 H(θ)−H(0)=2Σ_(n≥1)(−c_n)(1−cos nθ)≥0。没有遗漏短 lag。

指标二 restriction 的 inverse frequency map 有且仅有两个像，相差 π(e_i+e_j)。逐 Fourier coefficient 或 dual quotient 的平均给 DO17 的 **1/2 与两项同时存在**。此式右边已连续，故先与好纤维的 θ 连续代表匹配，再延续到全部切向值；至此才允许 φ=0。

取 θ=2t、φ=0 时，两项分别是 f_ij(t,t,η)、f_ij(π−t,π−t,η)。后者两个 s 坐标从 2 改为 2−(1−cos t)，在 0≤t≤π/2 始终≥1，故真正的 s 导数界给 O(1−cos t)，且统一于任意第三频率 η。普通角度 O(t) 界不足；正文使用的是正确的二次代价。负尾给低 alias 的下界，DO12 给其上界，证明 DO18。

G 的单调性将正方形 s_i=s_j=max(s_i,s_j) 的控制夹逼至任意矩形，得到 DO19。max(s_i,s_j)>1 时全局有界性已足够；第三轴函数 \mathcal D(k_ℓe_ℓ) 被保留，未直接丢弃。

沿第三轴时另外两个极化 a_(iℓ)、a_(jℓ) 的各自控制都包含该轴。独立计算

\[
a_{i\ell}a_{i\ell}^{\mathsf T}+a_{j\ell}a_{j\ell}^{\mathsf T}-P
=\frac13(e_i+e_j-2e_\ell)(e_i+e_j-2e_\ell)^{\mathsf T}\succeq0.
\]

因为 \mathcal D≽0，两投影二次型之和控制其 trace，再控制范数。轴函数因此为 O(s_ℓ)。回代 DO19 后，所有差分极化受 CΣs_i 控制；再用同一 frame 得 DO21 的整个二维 Loewner 上界。该证明确实允许任意变动 polarization，并保留第三频率，不只是一个固定应力分量。

DO14 与 DO21 给 ||F−κ_RP||≤CΣs_i。Parseval 后对**不同**复源 h,g 使用带权 Cauchy–Schwarz，而 D 的乘子为 2Σs_i，因此 DO4 的完整 ordinary cross-form 成立。这里只吸收绝对常数，没有把二次型界直接当作未证明的双形式。

## 6. 距离二对特有的二次 chaos 下界

DO22 需要新证明，不能复用 peer 的 NN 线性邻居和。对任意有限 X=Σ_(x,i)h_i(x)R_i(x)，将端点同色的有限自旋集合全部保留，条件于其余原自旋。该待更新集合内部没有 NN 边，所以条件独立；每个 ξ_u=σ_u−m_u 中心化，v_u≥v_*=sech²(6β_c)。

同色距离二对中的二次项恰为 h_i(x)ξ_(x−e_i)ξ_(x+e_i)。不同 unordered pairs 的乘积项相互正交，包括共享一个端点的情形，因为另一个未共享端点只出现一次且均值为零。它们也与常数和线性项正交。每个 unordered pair 的 midpoint 与 axis 唯一，所以最高二次项没有来自不同 (x,i) 的系数抵消。另一端点颜色的全部对已固定。

因此 Var X≥v_*²Σ_(本颜色对)|h_i(x)|²。交换颜色给另一个下界；二者相加再除二，严格得到

\[
\operatorname{Var}X\ge\tfrac12\operatorname{sech}^4(6\beta_c)
\sum_{x,i}|h_i(x)|^2.
\]

没有把两次条件方差误认成可直接相加的独立部分，**1/2 正是这一步所需**。复源采用 Hermitian 条件方差同样有效。条件化只涉及有限待更新自旋，不需无限子格乘积律的形式操作。

X=R(Ph) 后得到 F≽(v_*²/2)P 的 ordinary a.e. 下界；再使用已构造的连续代表取原点极限，给 κ_R≥v_*²/2。此正数只属于普通接触项；在严格分离 OS pairing 中它恰被消去，不能变成正连续应力或非零 Z_T 的证据。

## 7. 实际反射 cross-form、完整 traceless Q⁰ 与 DO26

原生反射将 profile 变为真实空间反射加分量置换。P 与置换交换；该整数 signed permutation 保持 NN Dirichlet 和，故 D(Ph^θ)=D(Ph)。完整端点严格正侧使相关 anchor 严格正，其反射 anchor 严格负，ordinary 接触内积准确为零。DO4 对 h^θ,h 给上界，原 μ 的 RP 给全 OS form 非负，证明 DO5。没有对接触减后的 covariance 添加正性。

对真实 Q⁰ 的顶点 diagonal 系数 Q⁰_ii=β_c(1−R_i)/2，逐点 ΣE_ii=0 将常数准确消去，给 DO23 的 −β_c/2 收缩。与 SB20 的实际 plaquette-center off-diagonal bounds 合并时，只在**同一个坐标 OS Hilbert 空间**中用有限分量 triangle/Cauchy–Schwarz。完整对称收缩的 off-diagonal 因子二、各分量真实 anchor 和完整端点检查均保持，得到 DO24。顶点 trace 仅积分为零不够；scalar trace 没有包含在此结论中。

固定 smooth profile 的单位差分为 O(a)，平方和 O(a²a^(−3))=O(a^(−1))。所以 raw OS 范数是 O(a^(−1/2))，平方 O(a^(−1))，不提升为 O(1)。一般外态依然支付其真实 OS 范数，如 DO25。

DO26 将 RT19 的 off-diagonal 限制合法扩到全部 pointwise-traceless Q⁰。stress 与 scalar probes 必须以同一固定坐标面隔开、留固定正物理间隙；所有实际端点、plaquette collar 及 Ψ 的一层 NN collar 在足够小 a 时仍分处两侧。H_a 只能依赖正侧奇自旋且 |H_a|≤1。

首先普通条件期望把 ν[ΠS·A] 准确写成 μ[S·A]，其中 A=H_a(e^(iΨ)−e^(iΞ)) 为奇可测正侧外态。这**不是 Π 的 OS contraction**。在原 μ 中对反射的 stress 与 A 用 OS Cauchy–Schwarz：DO24 给 O(a^(−1/2))，而 ||A||_θ≤||A||_(L²(μ))≤||Ψ−Ξ||_2≤C|b_a|a^(−3/2)，由普通 Cauchy–Schwarz及 RT13。乘积为 O(|b_a|a^(−2))，目标指数使其趋零，无 M。

任意 Schwartz 函数通常没有该严格半空间支持；一般 SCT shell 也不与所有 probes 由一张坐标面分离。主稿保留这些限制，没有将 DO26 外推到重叠源或另一侧依赖的 H。

## 8. 规范轴谱的逆三次矩与 little-o 范围

连续 F 使所有轴向 Fourier coefficients 连续依赖切向变量。沿好切向点趋零，DO10 的有界正矩阵测度有弱子极限；n≥4 已给所有非负整数 Hausdorff moments，紧区间多项式稠密性使极限唯一。得到的是 canonical tail measure σ_(i,0)，不是未证明存在的 sharp plane-wave OS 向量，也不是任意原始零纤维赋值。

在高谱 λ≥1/2 上，Poisson 的差商由直接相减给

\[
\frac{P_\lambda(0)-P_\lambda(s)}s
=\frac{2\lambda(1+\lambda)}{(1-\lambda)[(1-\lambda)^2+2\lambda s]}.
\]

它为非负并随 s↓0 增加。DO3 的轴向二次动量 modulus 与余项有界导数给其 trace 积分的一致界；单调收敛得逆三次矩。高谱上的 λ^(−4) 与 2λ(1+λ) 均有正的上下常数，所以与 DO27 所列 ∫(1−λ)^(−3)tr_Eσ 有限完全相容。此处是由更强的 ordinary quadratic modulus 推出，不重新引入上批已排除的“全 profile OS 必须先有 inverse-third”判断。

有限逆三次矩在端点小区间的积分趋零，因而 mass([1−ε,1])≤ε³∫_[1−ε,1](1−λ)^(−3)d trσ=o(ε³)。对于 coefficients，把 n³λ^(n−4) 写为 n³λ^(n−4)(1−λ)³ 乘逆三次权；前因子对充分大 n 一致有界，且对每个 λ<1 趋零。支配收敛给 o(n^(−3))；远离 λ=1 的部分指数衰减。矩阵正性使 trace 控制 operator norm，证明 DO28。

这不推出任何固定额外幂 ε^(3+η)、四次质量、六次联合低能质量或 raw O(1)。DO27–28 只涉及本 Eg 对象每个坐标的规范零切向轴谱，未强行移到 off-diagonal 未知 ordinary 轴 modulus。

## 9. 最终审查处置

本稿将一个此前只具 ordinary variance 的真实 diagonal sector，推进为完整矩阵 ordinary 二次接触余项与其真实 OS 接口。与已审 SB20 合并后，完整 pointwise-traceless Q⁰ 的 coordinate OS profile 缺口确实关闭；DO26 的有间隙 retained phase 结论也随之关闭。来源方法已归属 peer，新的对象特异几何与正接触下界由当前主稿单独支付。

无需数学修订。作者可更新主稿及 msg 的批准状态并链接本独审。本文未修改旧稿、来源 unit、导航或任何并发文件，未提交或发布论坛消息。
