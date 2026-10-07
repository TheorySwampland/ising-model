# 固定幂紧性等价条件与同步碰撞预算的独立复核

日期：2026-10-07。复核对象为 [power-tightness.md](power-tightness.md) 当前完整稿，并核查其对 [矩桥接](review-neighbor-moment.md)、[标量接触控制](scalar-contact.md) 和 [聚类](cluster-transfer.md) 的调用。

**结论：核心数学命题通过独立复核。** 在固定最近邻临界自由态及 \(0<\alpha=2\Delta<3\) 下，一个规定的正探针紧性、块方差上界、全尺度格点二点幂上界、强 \(\mathcal S'\) 场紧性确实等价。二点上界提供任意 law 子极限的 Riesz 支配，不需要精确 Riesz 等式，并给出真正的有限格距同步碰撞速率。它也足以触发完整标量聚类。

作者已采纳两处记号澄清，并已实际重新对照：主稿 (3.2) 在公式内显式保留固定 \(B_R^{2n}\)；主稿 (3.3) 明确沿用聚类稿的 \(\tau_tk(v)=k(v-t)\) 并修正积分中的符号。这些不影响核心结论。

## 1. 四个紧性条件的量词

设
\[
\Phi_a(f)=c\,a^{3-\alpha/2}\sum_x\sigma_xf(ax),\qquad c>0,
\]
其中同一 \(c,\alpha\) 用于所有 \(a\)，\(G(x)=\mathbb E\sigma_0\sigma_x\) 属于同一个无限自由态。

正探针 \(f_0\ge0\)、\(f_0\ge1\) 于单位盒的紧性，结合
\[
\mathbb E\Phi_a(f_0)^4
\le3\big(\mathbb E\Phi_a(f_0)^2\big)^2
\]
确实给统一方差界：若方差趋于无穷，Paley–Zygmund 给至少 \(1/12\) 的概率落在相应发散方差尺度之外，与紧性矛盾。

在 \(a=1/R\) 下，
\[
\mathbb E\Phi_{1/R}(f_0)^2
\ge c^2R^{\alpha-6}\Gamma_R^2,
\]
所以一个正探针就足以得到所有整数尺度的
\[
\Gamma_R^2\le C R^{6-\alpha}.
\tag{R1}
\]
这里并没有对一般有符号探针使用错误的方差判据。

平移不变性给
\[
\Gamma_R^2
=\sum_{u\in\Lambda_{2R}}
\left[\prod_{i=1}^3(2R+1-|u_i|)\right]G(u).
\]
对 \(u\in\Lambda_R\)，每个因子至少为 \(R+1\)，故
\[
\chi_R\le(R+1)^{-3}\Gamma_R^2\le C R^{3-\alpha}.
\tag{R2}
\]
MMS 盒内比较对每个 \(|x|_\infty=r\) 给
\[
G(u)\ge G(x)
\quad\text{当 }|u|_\infty\le\lfloor r/3\rfloor,
\]
于是
\[
G(x)\le C(1+|x|_\infty)^{-\alpha}.
\tag{R3}
\]

反向求和也正确：重叠计数系数至多 \(|\Lambda_R|\)，且 \(\alpha<3\) 使
\[
\chi_{2R}\le C R^{3-\alpha},
\]
故 (R3) 推出 (R1)。强随机分布紧性推出正探针紧性则直接来自连续求值。

**全尺度前提不可丢失。** 任意稀疏 \(a_j\) 上的正探针紧性并不允许在每个整数 \(R\) 处取 \(a=1/R\)。本稿的全尺度等价没有自动覆盖这种情形。反过来，在全尺度上界已经建立后，任一选出的 law 子序列当然继承同一上界。

远离零的格距区间不会产生新的紧性缺口。若 \(a\in[\varepsilon,1]\)，Schwartz 采样的确定性界给
\[
|\Phi_a(f)|\le C_\varepsilon p_4(f).
\]
结合下一节的 Hermite 计算，这整个区间的样本都落在一个固定 \(H^{-5}\) 有界集内，并有共同的 \(H^{-6}\) 紧包。因此“小格距紧”与主稿的 \(0<a\le1\) 写法相容。

## 2. 单元估计包括同一格点

对
\[
Q_{a,x}=a(x+[0,1)^3),\qquad
u\in Q_{a,x},\ v\in Q_{a,y},
\]
有
\[
|u-v|_2
\le a\sqrt3\,|x-y|_\infty+2\sqrt3a
\le C a(1+|x-y|_\infty).
\]
取负 \(\alpha\) 次幂时方向为
\[
a^{-\alpha}(1+|x-y|_\infty)^{-\alpha}
\le C^\alpha|u-v|_2^{-\alpha}.
\tag{R4}
\]
主稿的方向正确。若 \(x=y\)，仍有 \(|u-v|_2\le\sqrt3a\)，所以同一不等式几乎处处继续成立；不能因为格点自相关为 \(1\) 就将这组单元丢掉。

当 \(a\le1\) 时，\(|u-ax|\le\sqrt3\)，从而
\[
|f(ax)|\le C p_4(f)(1+|u|)^{-4}.
\]
把每对格点质量分摊到对应两个单元，再用 (R4)，得到
\[
\mathbb E\Phi_a(f)^2
\le C p_4(f)^2
\iint (1+|u|)^{-4}(1+|v|)^{-4}|u-v|^{-\alpha}\,du\,dv.
\tag{R5}
\]

这个积分确实有限。对 \(|u-v|\ge1\)，Riesz 因子至多 \(1\)，两个尾权分别可积。对 \(|u-v|<1\)，可先用 \((1+|v|)^{-4}\le1\)，积分有限的局部奇性，再积分 \(u\) 的可积尾权。这里同时用了 \(\alpha<3\) 和尾权指数 \(4>3\)。

因此主稿得到的
\[
\sup_{0<a\le1}\mathbb E\Phi_a(f)^2\le C p_4(f)^2
\tag{R6}
\]
是对全部 mesh 的真实共同界，而非逐个测试函数各有一个未控制的常数。

## 3. \(H^{-5}\) 二阶矩到强 \(\mathcal S'\) 紧性

### 3.1 Hermite 次数与可求和指数

设
\[
H=-\Delta+|u|^2+1,\qquad
Hh_\nu=\lambda_\nu h_\nu,\qquad
\lambda_\nu=2|\nu|+4.
\]
三维 Sobolev 嵌入 \(H^2(\mathbb R^3)\subset L^\infty\) 给
\[
\|u^\beta h_\nu\|_\infty
\le C\sum_{|\gamma|\le2}
\|\partial^\gamma(u^\beta h_\nu)\|_2.
\]
控制 \(p_4\) 只需 \(|\beta|\le4\)。将微分和坐标乘法都写为升降算子，最多有六个一阶因子，每个贡献至多 \(C\lambda_\nu^{1/2}\)。有限偏移不改变其统一幂次，因此
\[
p_4(h_\nu)\le C\lambda_\nu^3.
\tag{R7}
\]
这一步不需要更精细的 Hermite 点态渐近。

由 (R6)，
\[
\sup_a\mathbb E|\Phi_a(h_\nu)|^2\le C\lambda_\nu^6.
\]
按主稿规定的范数
\[
\|T\|_{-s}^2
=\sum_\nu\lambda_\nu^{-2s}|T(h_\nu)|^2,
\]
取 \(s=5\) 得
\[
\sup_a\mathbb E\|\Phi_a\|_{-5}^2
\le C\sum_\nu\lambda_\nu^{-4}<\infty.
\tag{R8}
\]
三维多重指标 \(|\nu|=m\) 的数目为 \(O((m+1)^2)\)，所以该级数收敛。没有把 \(s\) 与 \(2s\) 的范数约定混用。

### 3.2 是实际采样场的 Hilbert 控制

非负级数的期望有限使每个固定 \(a\) 的 Hermite 系数几乎处处属于 \(H^{-5}\)。这个系数定义的随机分布和原来的自旋采样场在可数 Hermite 基上相同；Hermite 展开于 Schwartz 拓扑收敛，而原采样场对每个样本是连续 tempered 分布，因此两者在全部 Schwartz 测试上相同。

不需要选择一个对所有不可数 mesh 同时有效的满概率事件；紧性是各个实际场 law 的共同估计。

嵌入 \(H^{-5}\to H^{-6}\) 的奇异值是 \(\lambda_\nu^{-1}\to0\)，每个本征值重数有限，故该嵌入紧。由 (R8)，对任意 \(M>0\)，
\[
\sup_a\mathbb P\{\|\Phi_a\|_{-5}>M\}\le C/M^2.
\]
\(H^{-5}\) 的半径 \(M\) 球在 \(H^{-6}\) 的闭包紧；其像在强 \(\mathcal S'\) 中也紧，因为
\[
\sup_{f\in B}|T(f)|
\le\|T\|_{-6}\sup_{f\in B}\|f\|_{6}
\]
对每个 Schwartz 有界集 \(B\) 成立。于是得到共同的强 \(\mathcal S'\) 紧容纳集，而不仅是有限维紧性。

更具体地，可先把这些 law 视为可分 Hilbert 空间 \(H^{-6}\) 上的紧概率族，再经连续嵌入取场子极限；无需依赖不明确的非度量空间 Prokhorov 引用。

## 4. Riesz 支配和真正的有限 mesh 碰撞速率

### 4.1 没有精确 Riesz 等式也能排除标量对角质量

对固定非负 \(F\in C_c^\infty(\mathbb R^6)\)，令
\[
F_a(u,v)=F(ax,ay)
\quad\text{于 }Q_{a,x}\times Q_{a,y}.
\]
二点原子核及 (R4) 给
\[
0\le S_{2,a}(F)
\le C\iint F_a(u,v)|u-v|^{-\alpha}\,du\,dv.
\tag{R9}
\]

\(F_a\to F\) 一致，支撑留在共同紧集。局部 Riesz 可积性使右侧收敛。沿任何实际 law 子序列，已核查的自动矩桥接给 \(S_{2,a}(F)\to S_2(F)\)，故
\[
0\le S_2(du,dv)\le C|u-v|^{-\alpha}\,du\,dv.
\tag{R10}
\]
由此得到的密度并没有被识别为精确 Riesz 核；非零性也未由这个上界证明。

格点同点项的局部质量为
\[
c^2a^{6-\alpha}\sum_{ax\text{ 在固定紧集内}}1
=O(a^{3-\alpha}),
\]
与 (R10) 的无对角接触结论一致。

### 4.2 同步碰撞窗的 \(O(a)\) 扩张

若格点锚点满足 \(|ax-ay|\le\varepsilon\)，则相应单元中的每对点满足
\[
|u-v|\le\varepsilon+2\sqrt3a.
\]
同时 \(ax,ay\in B_R\) 使 \(u,v\in B_{R+\sqrt3a}\)。对被选中的单元使用 (R4)，积分相对坐标的局部奇性，得到
\[
S_{2,a}\big(B_R^2\cap\{|u-v|\le\varepsilon\}\big)
\le C_R(a+\varepsilon)^{3-\alpha},
\qquad0<a,\varepsilon\le1.
\tag{R11}
\]
这里左侧的 \(u,v\) 是原子测度的物理锚点坐标；右侧的积分点只是证明中的单元变量。

因此可直接取任意 \(\varepsilon=\varepsilon(a)\to0\)，并保留这个实际速率。这比仅从弱收敛得到的“先固定 \(\varepsilon\)，再取 \(\limsup_a\)”更强，原因是现在有统一的全尺度格点上界，而非交换极限顺序。

### 4.3 全阶 Wick 因子与碰撞标签

每个有限 Ising 标签元组（含重复点）都满足 Gaussian 配对上界。每个配对因子使用两个独立变量标签，所以可以在其对应的两个格点单元上分别用 (R4)。因此对子极限有
\[
0\le S_{2n}(X)
\le C^n\sum_\pi\prod_{\{i,j\}\in\pi}|x_i-x_j|^{-\alpha}
\]
的几乎处处密度支配。

对固定 \(B_R^{2n}\)，若某个格点标签对碰撞，其单元变量仍以 \(\varepsilon+2\sqrt3a\) 为碰撞半径。若该标签对本身属于 Wick 配对，积分给半径的 \(3-\alpha\) 次幂；若它们分别属于两个不同配对，先积各自的伙伴，再积碰撞对，得到半径的三次幂。因为 \(a,\varepsilon\le1\)，后一项可被前一量级乘统一常数控制。有限配对数和有限碰撞标签数只改变常数。

故主稿的完整有限 mesh 结论是
\[
S_{2n,a}\!\left(
B_R^{2n}\cap
\left\{\min_{i<j}|x_i-x_j|\le\varepsilon\right\}\right)
\le C_{R,n}(a+\varepsilon)^{3-\alpha}.
\tag{R12}
\]
固定 \(B_R^{2n}\) 不可省去，否则无限空间的总矩测度质量通常不是有限的。

每个配对因子的 \(p\) 次幂在 \(p\alpha<3\) 时局部可积，所以同一推导给 \(S_{2n}\in L^p_{\mathrm{loc}}\)、\(1\le p<3/\alpha\)。该支配论证本身不提供高阶离对角连续性。

## 5. 聚类确实只需要二点衰减上界

### 5.1 连续平移与统一截断误差

此处不必假设完整 Euclidean 不变性。对固定平移 \(t\)，选择整数 \(n_a\) 使 \(a n_a\to t\)。格点场在 \(a n_a\) 平移下精确同律，且 (R6) 给
\[
\|\Phi_a(\tau_t f-\tau_{a n_a}f)\|_2
\le C p_4(\tau_t f-\tau_{a n_a}f)\longrightarrow0.
\]
因此任一实际 law 子极限都继承连续平移不变性。这一步只对固定 \(t\) 先取标度极限，不交换临界聚类与标度极限。

极限中的平移作用由此是 \(L^2\) 等距作用。多项式截断以及完整张量逼近的误差在之后的 \(|t|\to\infty\) 极限中才能保持一致；若直接使用平移后增大的 Schwartz 半范数，会丢失这一点。

### 5.2 四个 FKG 协方差只使用非负包络

对有限自旋函数 \(F,G\)，令
\[
u=\sum_xl_x\sigma_x,\qquad v=\sum_xm_x\sigma_x
\]
控制其单自旋翻转差。\(u\pm F,v\pm G\) 单调增加，FKG 对四个符号组合给正协方差。同号两式相加给
\[
\operatorname{Cov}(F,G)\ge-\operatorname{Cov}(u,v),
\]
异号两式相加给反向上界。因此
\[
|\operatorname{Cov}(F,G)|\le\operatorname{Cov}(u,v).
\tag{R13}
\]
这里始终使用绝对系数与非负包络，没有声称任何有符号应力通道得到一个保留方向消去的上界。

传到场极限后，给有界 Lipschitz 柱函数的协方差界
\[
|\operatorname{Cov}(F,G\circ\tau_t)|
\le C_\Phi(h,\tau_tk).
\]
采用聚类稿的 \(\tau_tk(v)=k(v-t)\) 约定，由 (R10)，
\[
0\le C_\Phi(h,\tau_tk)
\le C\iint h(u)k(v-t)|u-v|^{-\alpha}\,du\,dv.
\tag{R14}
\]

右侧是一个 Schwartz 卷积与 Riesz 核的卷积。把 Schwartz 变量的积分分成 \(|z|\le|t|/2\) 和其补集：前一部分由 \(C|t|^{-\alpha}\) 控制；补集在奇点附近使用 \(\alpha<3\) 与 Schwartz 快速衰减，在远离奇点处使用可积尾界。因此
\[
C_\Phi(h,\tau_tk)\le C_{h,k}(1+|t|)^{-\alpha}.
\tag{R15}
\]

只有上界 (R10) 被使用，精确 Riesz 等式没有出现在这个证明中。

### 5.3 多项式与完整测试函数

对于次数 \(p,q\ge1\) 的固定多项式柱函数，在幅度 \(K\) 处截断，其 Lipschitz 常数分别为 \(O(K^{p-1})\)、\(O(K^{q-1})\)。自动亚高斯尾与平移不变性给一致 \(L^2\) 截断误差 \(Ce^{-cK^2}\)。由 (R15) 和 Cauchy–Schwarz，
\[
|\operatorname{Cov}(P,Q\circ\tau_t)|
\le C K^{p+q-2}(1+|t|)^{-\alpha}+Ce^{-cK^2}.
\]
选择 \(K=A\sqrt{\log(2+|t|)}\)，其中 \(A\) 足够大，得到主稿的
\[
|\operatorname{Cov}(P,Q\circ\tau_t)|
\le C_{P,Q}(1+|t|)^{-\alpha}
[\log(2+|t|)]^{(p+q-2)/2}.
\tag{R16}
\]
对数幂来自两个截断 Lipschitz 常数，没有漏掉次数；常数多项式单独给零协方差。

对完整 Schwartz 张量 \(F\)，以有限 Hermite 张量和 \(F_N\to F\) 逼近。完整 \(S_{2r}\) 的连续性给相应随机多项式的 \(L^2\) 逼近。平移一侧的误差由极限平移等距性保持不变，于是先用有限和的聚类、再去掉逼近，即得完整 Schwartz 聚类。这个步骤给定性极限，不额外声称一般完整张量拥有同一个有限柱函数定量常数。

## 6. 条件的范围与最新二点接口

1. 所有传递都以真实固定幂全族上界或其等价紧性为前提；没有证明该前提在任意 \(\Delta>1/2\) 上实际成立。
2. 三维临界 bubble 发散与 (R3) 的结合确实只排除 \(\alpha>3/2\)；端点仍允许对数发散。这里不另假设点态指数存在。
3. 标准红外上界覆盖 \(\alpha=1\)、\(\Delta=1/2\)，所以给边界规范下的实际强紧性；不保证非零极限，也不满足原题的严格开区间。
4. 精确离对角 Riesz 二点形式若后来成立，由 (R10) 的绝对连续性即可将其识别为完整二点分布。没有剩余对角测度可以补入。
5. 本轮另有 [two-point-upgrade.md](two-point-upgrade.md)：将实际 MMS 几何和反射差分接到 (R3)，进一步得到二点离对角局部 Lipschitz 性与局部一致点态收敛。那项增量来自额外使用二点差分结构；本稿的 Riesz–Wick 支配本身不提供任何 \(S_n\)、\(n\ge3\) 的光滑性。

复核已完成并与修订后的主稿对照，可一同冻结。来源范围和其他 unit 的既有归属保持作者原稿说明；不新增数值拟合或重复枚举。
