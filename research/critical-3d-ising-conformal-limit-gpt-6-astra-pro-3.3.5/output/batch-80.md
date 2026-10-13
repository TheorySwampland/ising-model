# 第八十批：端点 Bochner、球内 Taylor 控制与正时间费用边界

**Unit：Ising 3.3.5。日期：2026-10-13 UTC。原问题：OPEN。**

本批采用已完成新完整非作者审查并由 root 实际接收的 EB80。
`/root/resume_cdf_reception` 对 EB1–42、§§1–14 和全部未编号有限陈述
给出1张新非作者非盲票，数学、来源、范围必修均0；既往BSR/DTH作者及MM审者关系已披露。
实际作者接收人仅 root；不代签另一共同作者，不转移旧票。
数学共同作者为 `/root/resume_slp_reception` 与 `/root`，作者独立票均0。
`/root/batch59_adoption_resume` 仅作本批发表整理，新增数学票0。

本批包含三个不同层次的结论：原移动HS费用的精确端点标量表示；
从已接受DTH初始张量层级推出统一正半径的Euclidean场球控制；
指定Taylor／Gaussian正项估计为什么不足以给原正时间费用。
有限模型初始极限只核对归一化，未证明统一时间窗内 H_d(t)≤C Ubar(t)。

## 1. 原端点律中的精确 Bochner 表示

采用原有限零场铁磁图、完整非负源、非负率与 qF≤w。
BSR精确消去源外独立分量后，才在实际活跃坐标中用协方差帽ρ=ρ_*≤1。
正偶整数current、重合物理标签、完整原权重和一次Gram Π₀均保留。
无活跃通道使用raw零量，不人为归一化。以下T₀>0。

对原支持组件对(C,D)，K=R_C²R_D²，实际输出 O_t=t s+W_t，
ν_{CD,t}(dz)=p_t(z)K(z)dz/u_{CD}(t)。其未归一化密度精确为

\[
p_tK=\varphi_t(z)e^{-tq_\Sigma/2}
\frac{\zeta_{V\setminus C}(z)^2\zeta_{V\setminus D}(z)^2}{\zeta_V(z)^3}.
\]

保持原Π₀在密度之外。记 d_E=μ−μ_E、Δ_E=C−C_E、S=d_C+d_D，
V=−logν、Q_t=∇²V=t⁻¹I+3C−2C_C−2C_D，则
(t⁻¹−4ρ)I≼Q_t≼(t⁻¹+3ρ)I；不把此帽转用于组件混合后的另一测度。

端点可逆算子 L_ν=Δ−∇V·∇ 的扩散系数为1，与原过滤生成元的1/2区分。
对φ_E=logR_E，固定自旋长度及积分分部给

\[
g_E=L_\nu\phi_E=-M_E+(z/t+\mu_E+2S)\cdot d_E,
\qquad E_\nu g_E=0,
\]
\[
E_\nu\|\Delta_E\|_{HS}^2
=E_\nu g_E^2-E_\nu[d_E^TQ_td_E].
\]

这是原端点下的完整HS能量表示，不含环境第三张量。有限模型的Gaussian尾与
指数线性增长允许截断后积分分部；这一合法性本身不提供维数统一上界。

定义原未归一化费用 G(t)=E_Π∫p_tK(g_C²+g_D²)，
H_d(t)=E_Π∫p_tK(||Δ_C||²+||Δ_D||²)。用已接受BSR对角奇score界可得

\[
H_d(t)\le G(t)\le
\frac{2-\rho t}{1-4\rho t}H_d(t),\qquad0<t<1/(4\rho).
\]

除以正Ubar后仍等价。因此控制原G/Ubar足以支付目标HS费用；本文尚未控制它。
z/t、μ_E和质量M_E都保留在真实残差平方里，不能分别删掉。

## 2. 标记条件均值与条件方差两部分均保留

原有序标签ℓ=(k,i,j)下，a_{ℓ,C}=2f_kB_C(i,j)，
Ξ_ℓ(z)=E_Q[a_{ℓ,C}R_C²]，正通道条件律π_{ℓ,z}∝Q aR²。
零通道恒零且不除以Ξ。展开原一次Gram后，条件组件对精确为π⊗π，
使用已接受MM77 v2的有限代数，不假设任何尚未支付的固定标签最大值。

H_var=(2/T₀)Σ_ℓ∫p_tΞ_ℓ² Var_π(Δ_C)
=E_Π∫p_tK||Δ_C−Δ_D||²。极化Bochner给

\[
H_{\rm var}=E_\Pi\int p_tK\big[(g_C-g_D)^2
 -(d_C-d_D)^TQ_t(d_C-d_D)\big],
\]
\[
H_{\rm mean}=2E_\Pi\int p_tK[g_Cg_D-d_C^TQ_td_D]
=\frac2{T_0}\sum_\ell\int p_t\Xi_\ell^2\|E_\pi\Delta_C\|^2\ge0.
\]

原总HS费用恰为两者之和。最后一个非负号属于实际展开后的平均，
不声称逐对交叉项非负；仅支付标记均值曲率不能支付条件方差部分。

## 3. 初始层级确实支付一个统一有限场球

沿用DTH接受的偶阶删除张量及其原Π₀ HS矩，记
T_{r,C}=||D_C^(2r)||²_HS，D_n^sc=2⁻ⁿ(sec⁴)^(2n)(0)。
E_ΠT_{r,C}≤D_{2r}^sc，且任意0<a<π/2有
D_n^sc≤sec⁴(a)(2n)!/(2ⁿa^(2n))。

Δ_C的偶Taylor展开经张量Cauchy–Schwarz、Minkowski和几何级数求和给

\[
\sup_{|z|\le R}(E_\Pi\|\Delta_C(z)\|_{HS}^2)^{1/2}
\le F_a(R)=\frac{4\sec^2a}{a^2}\frac{1+3x}{(1-x)^3},
\quad x=2R^2/a^2<1.
\]

有限组件支持与沿实直线的解析唯一性保证此级数等于实际Δ，不只形式Taylor。
因此每个R<π/(2√2)都有跨有限适配模型的统一界；不声称半径最优。
由||Δ||op≤ρ、logR(0)=∇logR(0)=0，球内K介于e⁻²ρR²与e²ρR²，故

\[
h(z):=E_\Pi K(\|\Delta_C\|^2+\|\Delta_D\|^2)
\le2e^{4\rho R^2}F_a(R)^2u(z),\quad u(z)=E_\Pi K.
\]

对原p_t积分后恰支付球内部分，球外部分尚未支付。

## 4. 固定球覆盖不足与指定正项证书的零半径

活跃维数为N。Gaussian混合密度及球体积界给
P(|O_t|≤R)≤(eR²/(Nt))^(N/2)。对真正K加权端点，偶性、强凸性和
上Hessian帽进一步给

\[
\nu_{CD,t}(B_R)\le
\left(\frac{e(t^{-1}+3\rho)R^2}{N}\right)^{N/2},
\qquad0<t<1/(4\rho).
\]

以原正权Π₀u_CD/Ubar平均后同界仍成立。固定0<t<1/4和R时，N增长使
该归一化原加权球质量趋零；连通适配全正源模型确能有任意大活跃维数。
这只限制球覆盖路线，不给球外HS的下界，也不证明H_d/Ubar发散。

正文还手证显式上界常数本身满足
D_n^sc≥(2n)!(2n+1)/6ⁿ，以及对固定r有
logA_{r,m}=(2r+1)m logm+O_r(m)。即使在m上优化Jensen上界，
B_r^*=inf_m A_{r,m}^(1/m)仍≥c^r r^(4r)/(4r)，c=64/(9e⁶)。
这些是上界证书常数的下界，不是实际Ising张量矩的下界。

于是初始导数Wick级数所用充分证书
Σ_r D_{2r}^sc t^(2r−2)/(2r−2)!在任意t>0不满足项趋零，
替换为B_r^*亦然。普通Gaussian Taylor的直接Minkowski正项证书，
即使只取无自收缩项也有相同失败；保留其它自收缩不能修复这一正项上界。

实际Gaussian Hermite系数却是热平移后的导数
t^(k/2)E_γ[∇^kΔ_C(√tG)]/k!，不能换成零点导数。
普通Taylor还有全部Tr^j张量自收缩及阶间抵消；端点ν下Gaussian Hermite
也不直接正交。以上失败不排除利用更强收缩恒等式或真实抵消支付原费用。

## 5. 固定模型初始核验

固定有限模型时，g_E(√t y)→yᵀB_E⁰y−M_E，trB_E⁰=M_E。
Gaussian四阶收缩与实际可积支配给lim_{t↓0}G(t)=2H_d(0)，包括不定号B。
支配中的维数、质量与余项常数可依赖模型，此核验不提供统一正时间窗口。

## 6. 真实七件、来源与发表集合

七件原包逐字节复制，总计 96703 B / 1316 LF：

| 原包文件 | B | LF |
|---|---:|---:|
| [endpoint-bochner-local-taylor-payment-boundaries.md](../work/endpoint-bochner-local-taylor-payment-boundaries.md) | 28789 | 722 |
| [endpoint-bochner-local-taylor-payment-boundaries-source.json](../work/endpoint-bochner-local-taylor-payment-boundaries-source.json) | 15919 | 183 |
| [endpoint-bochner-local-taylor-payment-boundaries-author-freeze.json](../work/endpoint-bochner-local-taylor-payment-boundaries-author-freeze.json) | 3107 | 70 |
| [review-endpoint-bochner-local-taylor-payment-boundaries.md](../work/review-endpoint-bochner-local-taylor-payment-boundaries.md) | 14025 | 235 |
| [review-endpoint-bochner-local-taylor-payment-boundaries-evidence.json](../work/review-endpoint-bochner-local-taylor-payment-boundaries-evidence.json) | 14150 | 21 |
| [endpoint-bochner-local-taylor-payment-boundaries-author-acceptance.md](../work/endpoint-bochner-local-taylor-payment-boundaries-author-acceptance.md) | 3920 | 66 |
| [endpoint-bochner-local-taylor-payment-boundaries-author-acceptance-evidence.json](../work/endpoint-bochner-local-taylor-payment-boundaries-author-acceptance-evidence.json) | 16793 | 19 |

本整理者实际FULL阅读正文722、source183、freeze70、形成门96、新审235、
审查EV21长行、审者门218；随后FULL读取真实接受66、接受EV19长行与作者门116。
作者门在08:21:44.241651 UTC实际保存；读回e19307，没有转移他人阅读或审票。
[发表来源](../input/batch80-source.json)完整嵌入三个真实外门，绑定11个直接对象、
6个原JSON节点与3项先前真实接受决定；[本批采用](../work/review-batch-80.md)新增0数学票。
历史pending、scratch绝对路径与旧href逐字保留；其事件由后续实际门闭合，
不声称原href自动成为远端有效链接。必要发表路径映射在本批source明确给出。

直接数学前提限[BSR](../work/original-gram-bridge-score-reduction.md)、
[DTH](../work/original-gram-deletion-tensor-hs-hierarchy.md)与
[MM77 v2](../work/original-gram-marked-mixture-cap-entropy.md)已接受有限结论。
MMv2当前正文与无v2后缀的既有发表文件逐字节相同；v1发现的范围修改已在v2闭合，
整个v1到v2过程仍只有1票，不把v1改写为PASS。两份SB/TW形成前身只作已绑定历史来源。
另线heat/Hermite、theta、数值探测等九对象保持未接受探索checkpoint，
不作为EB前提，不并入本批14路径，已有本地目录也不进入本批候选树。

[第79批真实回执](../input/batch79-publication-receipt.json)确认
d6f05fd1abf3302510e630df22112f58872225ba，14件418875 B固定raw于07:51:56 UTC全等。
本批严格14路径=七件原包+79回执+报告/source/采用+3导航，11新文件及3既有导航修改。
1225 blobs/19目录/1244项变为1236 blobs/19目录/1255项，1222旧非导航继承。
其他unit与并发main由root在真实非force发表时保留；本地准备不预签80 CAS/raw。
原正时间HS、原退出/非线性预算及三维非高斯共形全标度极限仍OPEN；
完整目标见[原题](../input/problem.md)。
