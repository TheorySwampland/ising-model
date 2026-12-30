# Actual plaquette shear: signed variance and a two-direction Dirichlet bound

日期：2026-10-08。Unit Ising 3.3.10，第三批。对象始终是原题指定的三维零场、最近邻临界 Ising 无限体积自由态 \(\mu_c\)。以下没有改变任何耦合，也没有引入辅助自旋。

**状态：独立复核通过。** [root 基础与全范围审查](review-shear-source-foundation.md) 核对实际来源、普通方差及外态范围；[exchange_stress 谱/alias 独审](review-shear-spectral-estimate.md) 独立重建 §§4–6。本稿证明一个真实 \(T_{2g}\) 型 plaquette observable 的任意有符号源方差界，并在两个指定法向上将反射范数提高为二维 Dirichlet 代价。所得固定物理体源平方范数上界为 \(O(a^{-1})\)，仍不能构造维数三的应力或关闭 SCT Ward 估计。

## 1. 真实候选、结论和来源范围

坐标用 \(1,2,3\)。令
\[
 Q(x)=\sigma_x\sigma_{x+e_1+e_2}
      -\sigma_{x+e_1}\sigma_{x+e_2},\qquad
 Q(h)=\sum_xh_xQ(x).
 \tag{S1}
\]
两条对角线只是原模型的自旋 observables，不是新相互作用。\(Q\) 全局自旋翻转偶，\(|Q|\le2\)。以 plaquette 中心 \(x+(e_1+e_2)/2\) 为锚点，它在坐标 \(1,2\) 的中面反射下为奇，在坐标交换 \(1\leftrightarrow2\) 下为偶，在坐标 \(3\) 反射下为偶。因此 \(\mathbb E Q=0\)。

所有 profiles 首先有限支撑，可以任意变号或为复数。记
\[
 D_{12}(h)=\sum_x\bigl(
 |h_{x+e_1}-h_x|^2+|h_{x+e_2}-h_x|^2\bigr).
 \tag{S2}
\]
本稿的两个实际结论是：
\[
 \boxed{\mathbb E|Q(h)|^2\le C_V\|h\|_2^2.}
 \tag{S3}
\]
普通协方差的标量 Fourier 乘子 \(F\) 满足 \(0\le F\le C_V\)。存在有界可测非负函数 \(\kappa(k_3)\)，使
\[
 \boxed{
 |F(k)-\kappa(k_3)|
 \le C_D\{(1-\cos k_1)+(1-\cos k_2)\}
 \quad\hbox{a.e. }k.}
 \tag{S4}
\]
等价地，令 \(K\) 为仅在第三坐标卷积、在前两个坐标为恒等的普通有界算子，其乘子是 \(\kappa(k_3)\)，则
\[
 \boxed{
 |\mathbb E[\overline{Q(h)}Q(g)]-\langle h,Kg\rangle|
 \le C D_{12}(h)^{1/2}D_{12}(g)^{1/2}.}
 \tag{S5}
\]
这里没有声称 \(\kappa\) 是常数。若 \(\theta\) 是法向 \(e_1\) 或 \(e_2\) 的原生反射，且 \(Q(h)\) 的所有自旋端点严格在正半空间，则
\[
 \boxed{
 0\le\|Q(h)\|_\theta^2\le C D_{12}(h).}
 \tag{S6}
\]
对该 OS 空间中每一个外态 \(P\)，包括极限完成中的向量，
\[
 |(Q(h),P)_\theta|
 \le C^{1/2}D_{12}(h)^{1/2}\|P\|_\theta .
 \tag{S7}
\]
因此没有把 vacuum-to-state 估计替代为不受证明支持的混合插入。相反，(S6) 是实际 source 的范数界，(S7) 保留任意外态的实际范数。

**方法与固定来源。** 两次普通协方差切片的方法来自 -2 unit 的完整证明
[anisotropic-bond-variance.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance.md)，固定 commit \(f245ef496b4de1c8fba44871c6b1f1f2afa9163c\)，blob \(d7020bc36ae9b33cae84aad01cbba7a2eeb441eb\)。本稿重做实际剪切的反射、最邻近滞后、矩阵量词及第二切片；没有直接套用方向最近邻键的结论。

正转移尾矩、Poisson 分解及双 alias 的方法采用 3.3.5
[symmetric-contact.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/symmetric-contact.md)
§§3–6，固定 commit \(dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef\)，blob \(a9b34f065952dd8a0e3788cee346935586a7cc1f\)。相关标量引理在 §4 重证。新候选中轴向奇性与对角偶性的正负号，恰与该稿 \(E_g\) 极化所用符号相反；而本稿只得到二维余项，不能借用该稿最后依赖其他 \(E_g\) 极化的第三轴补全。

仅使用以下实际格点输入：

1. 坐标 site/bond 平面和交换两坐标的对角 site 平面的完整反射正性；
2. 每个这样的整数法向 \(v\) 有表示平移 \(v\) 的正自伴收缩 \(0\le T_v\le I\)，并与同一 OS 空间中的切向酉平移交换；
3. 临界二点红外界及 Lebowitz 不等式
\[
 G(z)\le C(1+|z|)^{-1},\qquad
 0\le\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)
 \le G(a-c)G(b-d)+G(a-d)G(b-c).
 \tag{S8}
\]
输入 1–2 的实际自由态构造见该 unit 的 normal-regularity / normal-extension，以及本 unit [reflection-stress-gap.md](reflection-stress-gap.md) 的坐标有限 strip 到自由态构造。输入 3 的临界适用范围在 3.3.5 fusion-response §1.3 已核对；原始红外/MMS 路径为 [Aizenman–Duminil-Copin v4, Proposition 5.1 与 Theorem 5.6](https://arxiv.org/html/1912.07973v4)。本稿只用上界，不使用任何假定指数、CFT matching 或 unitarity bound。

本批直接读回固定 dcf15c5 的 [normal-extension §2](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/normal-extension.md)，blob \(19ab874c32fdaf2f3d44f39c42838538a217b219\)：对角 \(v\) 平移使层号 \(v\cdot x\) 增加二，正性来自另一个整数 site 平面 \(v\cdot x=1\)，无需不存在的对角中键反射。收缩由普通 \(L^2\) 界与 OS Cauchy–Schwarz 反复加倍得到，作用于完整柱函数商，故本稿的 plaquette 种子与全部切向酉平移都在其适用范围内。

本批另直接读回该原始文献的 (5.4)、(5.24)：后者明确含 \(d>2,\beta\le\beta_c,L\ge\ell\ge1\)。取 \(\ell=1\) 得 \(\chi_R\le CR^2\)，前者对 \(R=\lfloor |y|_\infty/3\rfloor\) 给 \(|\Lambda_R|G(y)\le\chi_R\)，即 (S8) 的三维 \(1/|y|\) 上界。没有因论文标题讨论四维而误用其四维主定理。

## 2. 宽一 plaquette 的矩阵负性，包括滞后一

先取法向 \(e_1\)，把 \(x=(n,z)\)，其中 \(z\in\mathbb Z^2\)。反射
\[
 r_c(x_1,x_2,x_3)=(c-x_1,x_2,x_3),\qquad c\in\mathbb Z,
\]
在 anchors 上精确作用为
\[
 r_c Q(n,z)=-Q(c-n-1,z).
 \tag{S9}
\]
当 \(c\) 偶时是 site 平面，当 \(c\) 奇时是 bond 平面；均为原模型 RP。

任取有限切向集合 \(A\subset\mathbb Z^2\)，令
\[
 X_n=(Q(n,z))_{z\in A},\qquad C_n=\mathbb E[X_0X_n^{\mathsf T}].
 \tag{S10}
\]
以 \(c=1\) 反射两个因子，得到 \(C_{-n}=C_n\)；平移不变性又给 \(C_{-n}=C_n^{\mathsf T}\)。所以每个 \(C_n\) 是实对称矩阵。

对每个 \(n\ge1\)，取 \(c=n+1\)。它把整组 \(X_n\) 变成 \(-X_0\)。\(X_n\) 的所有自旋端点的第一坐标在 \(\{n,n+1\}\)，位于平面 \((n+1)/2\) 的闭正半侧。因此对每一个实系数向量 \(a\)，完整 RP 给
\[
 -a^{\mathsf T}C_na
 =\mathbb E[(r_{n+1}(a^{\mathsf T}X_n))(a^{\mathsf T}X_n)]
 \ge0,\qquad n\ge1 .
 \tag{S11}
\]
这是真正的整个切向矩阵序，而非某个固定 profile 的符号。

**滞后一没有漏掉接触。** \(n=1\) 时平面是 \(x_1=1\)，一半 plaquette 自旋在该 site 平面上。闭半空间 site RP 仍成立：在有限对称自由域中条件于平面自旋，两严格半侧独立而互为反射；对允许包含平面自旋的 \(F\)，条件期望恰给 \(|\mathbb E(F\mid\text{plane})|^2\ge0\)。再按自由域穷竭传到指定自由态。这里不要求端点严格离平面，也不假定无限平面条件分解。

记 \(A_n=-C_n\succeq0\)。对 \(L^{-1/2}\sum_{j=1}^LX_j\) 使用普通协方差正性：
\[
 C_0-2\sum_{n=1}^{L-1}(1-n/L)A_n\succeq0.
\]
先保留任意有限部分和，再令 \(L\to\infty\)，得到
\[
 \sum_{n\ge1}A_n\preceq\tfrac12C_0 .
 \tag{S12}
\]
有限矩阵的迹控制说明尾和在矩阵范数中绝对收敛。其连续 Fourier 密度
\[
 \mathcal C(t)=C_0-2\sum_{n\ge1}A_n\cos nt
\]
由普通 Toeplitz 正性非负，且
\[
 0\preceq\mathcal C(t)\preceq2C_0.
 \tag{S13}
\]
矩阵 Parseval 因此给
\[
 \operatorname{Var}\sum_n h_n^{\mathsf T}X_n
 \le2\sum_n h_n^{\mathsf T}C_0h_n .
 \tag{S14}
\]
各层 \(h_n\) 可以不同；共同有限集合 \(A\) 取所有切向投影的并集并补零即可。没有维数因子。

## 3. 第二次普通切片与真实线核

(S14) 直接给
\[
 \mathbb E|Q(h)|^2
 \le2\sum_{a\in\mathbb Z}
 \mathbb E\left|Q(h\,\mathbf1_{\{x_1=a\}})\right|^2.
 \tag{S15}
\]
法向 \(e_2\) 的反射公式与 (S9) 完全相同；把 (S14) 用于每个有限 profile \(h\,\mathbf1_{\{x_1=a\}}\)，得到
\[
 \mathbb E|Q(h)|^2
 \le4\sum_{a,b\in\mathbb Z}
 \mathbb E\left|
   \sum_{x_1=a,x_2=b}h_xQ(x)
 \right|^2.
 \tag{S16}
\]
第二次应用是在同一普通协方差中，对任意有限系数数组成立。没有插入第一方向的额外反射，也没有相乘两个 OS 形式。

沿每条剩余 \(e_3\) 线，展开四个二自旋协方差并用 (S8)，可得
\[
 |\mathbb E[Q(0)Q(ne_3)]|
 \le C(1+|n|)^{-2}.
 \tag{S17}
\]
短距离的重叠端点由 \(|Q|\le2\) 吸收。故
\[
 M_{\rm line}:=\sum_{n\in\mathbb Z}
 |\mathbb E[Q(0)Q(ne_3)]|<\infty.
\]
一维 Schur 界与 (S16) 证明 (S3)，可取 \(C_V=4M_{\rm line}\)。复数源拆成实虚部后常数不变。平移不变性给普通有界协方差乘子 \(0\le F(k)\le C_V\)。自协方差在每个坐标反射下均偶，所以 \(F\) 在每个频率中为偶。

截至这里没有构造零频值。此结论本身对法向任意合法反射给 \(\|Q(h)\|_\theta^2\le C_V\|h\|_2^2\)，但还没有 Dirichlet 收益。

## 4. 正负 Hausdorff 尾与统一的单轴比较

以下短引理处理 §5 所需的全部端点问题。

设偶实函数 \(f\in L^\infty(\mathbb T)\)，\(|f|\le M\)，且 Fourier 系数对 \(n\ge N\) 满足
\[
 c_n=\epsilon\int_{[0,1]}\lambda^{n-N}\,d\sigma(\lambda),
 \quad\epsilon\in\{+1,-1\},\quad
 \sigma\ge0,\quad\sigma([0,1])\le M .
 \tag{S18}
\]
写 \(s=1-\cos t\)。则有统一常数 \(\gamma=C_NM\)，使
\[
 \epsilon\,[f(s')-f(s)]\le\gamma(s'-s)
 \quad(0<s\le s'\le2).
 \tag{S19}
\]
而在 \(s\ge\delta>0\)，\(|\partial_sf|\le C_{N,\delta}M\)；\(f\) 有连续延至 \(s=0\) 的代表。

证明只需 \(\epsilon=+1\)，负号作用于 \(-f\)。在 \(\lambda\ge1/2\) 上设 \(d\nu=\lambda^{-N}d\sigma\)，并从 \(f(t)\,dt/(2\pi)\) 中减去正 Poisson 混合 \(\int\Pi_\lambda\,d\nu\)。剩余 Fourier 尾按 \(M2^{-(n-N)}\) 衰减，低阶有限项也受控，所以余项 \(R\) 满足
\[
 \|R\|_\infty+\|\partial_sR\|_\infty\le C_NM.
\]
这里 \(\cos nt=T_n(1-s)\) 和 \(\|T_n'\|_\infty\le n^2\) 足够。原密度与 \(R\) 都绝对连续；正 Poisson 混合若在 \(\lambda=1\) 有质量会产生无法消去的原子，故 \(\nu\{1\}=0\)。于是
\[
 f(s)=R(s)+
 \int_{[1/2,1)}
 \frac{1-\lambda^2}{(1-\lambda)^2+2\lambda s}\,d\nu .
 \tag{S20}
\]
积分项随 \(s\) 递减，给 (S19)。离零导数统一有界；\(s\downarrow0\) 时积分项单调且由 \(f-R\) 的有界性控制，因此有有限极限。这也说明 \(\lambda=0\) 被保留在光滑余项中，而非除以零。

**实际尾矩的量词。** 本稿对法向 \(e_1,e_2\) 采用 \(\epsilon=-1\)，对 \(v=e_1-e_2\) 采用 \(\epsilon=+1\)。取坐标尾长 \(N=5\)、对角尾长 \(N=4\)，无须追求最短尾长：

- 法向 \(e_1\) 的 site 反射 \(x_1\mapsto-x_1\) 将 \(Q(2e_1)\) 变为 \(-Q(-3e_1)\)，所以种子 \(\xi=[Q(2e_1)]\) 给
  \(-C_Q(ne_1+z)=(\xi,T_1^{\,n-5}U_z\xi)_\theta\)，\(n\ge5\)。此方向可统一取 \(N=5\)，法向 \(e_2\) 同样。
- 对角 site 反射 \(x_1\leftrightarrow x_2\) 将 \(Q(2v)\) 变为 \(Q(-2v)\)，所以
  \(C_Q(nv+z)=(\xi_v,T_v^{\,n-4}U_z\xi_v)_\theta\)，\(n\ge4\)，其中 \(z\) 属于切向格 \( \mathbb Z(e_1+e_2)+\mathbb Ze_3\)。

故以下常数只依赖固定 \(N=4,5\)。每个种子有严格半空间支撑。切向平移与该单一 \(T_v\) 交换，联合谱是正有限测度；其切向边缘等于有界 Fourier 系数 \(\epsilon c_N(p_\perp)\,dp_\perp\)，故可分解成几乎处处切向纤维的正 \(\sigma_{p_\perp}\)，质量统一不超过 \(M\)。所有整数尾矩可选共同满测度集。这里没有评估一个尚未定义的零纤维。

坐标 plaquette 的 site 反射含有额外的 anchor shift，正是坐标尾长与对角尾长不同的原因。

## 5. 二维连续代表、双 alias 与余项

先固定几乎处处一个 \(k_3=\eta\)。对 \(F(k_1,k_2,\eta)\)，两个坐标的负尾 (S19) 给
\[
 F(s_1',s_2)-F(s_1,s_2)\ge-\gamma(s_1'-s_1)
 \quad(s_1'\ge s_1),
 \tag{S21}
\]
以及第二坐标的同类式。相应离零偏导数统一有界。因而在 \(0<s_1,s_2<2\) 有唯一的局部 Lipschitz 联合代表。函数
\[
 G(s_1,s_2;\eta)=F(s_1,s_2;\eta)+\gamma(s_1+s_2)
\]
逐坐标单调不减。其有界性给原点及零坐标面的规范极限；离零坐标的统一 Lipschitz 界和单调夹逼给闭正方形上的联合连续性。这一论证逐个好 \(\eta\) 进行，常数统一于 \(\eta\)，不需要第三轴连续性。定义
\[
 \kappa(\eta)=F(0,0,\eta),\qquad0\le\kappa(\eta)\le C_V .
 \tag{S22}
\]
内部规范代表在固定点的值可由原 \(L^\infty\) 函数在有理半径小矩形上的平均取极限得到，故其对 \(\eta\) 可测。再取共同的有理 \(\varepsilon\downarrow0\) 极限，说明 \(\kappa\) 可测。

再限制 anchors 到指标二子格
\[
 \Lambda=\mathbb Z v+\mathbb Z w+\mathbb Z e_3,
 \qquad v=e_1-e_2,\quad w=e_1+e_2.
\]
限制后的普通协方差密度 \(H(\theta,\phi,\eta)\) 非负且有界。
对 \(\theta\) 的偶性准确来自交换坐标 \(1,2\) 的原生反射：它保持 \(Q\)、把 \(v\) 变成 \(-v\) 并保持 \(w,e_3\)，因此 \(H(-\theta,\phi,\eta)=H(\theta,\phi,\eta)\)。等价地 \(F(k_1,k_2,\eta)=F(k_2,k_1,\eta)\)；仅有各坐标偶性本身还不足以代替这个交换对称。对角正尾和 (S19) 给
\[
 H(\theta,\phi,\eta)-H(0,\phi,\eta)
 \le C(1-\cos\theta)
 \tag{S23}
\]
在几乎处处切向频率、所有 \(\theta\) 的规范连续代表上成立。精确 alias 为
\[
 H(\theta,\phi,\eta)=\tfrac12\left[
 F\!\left(\tfrac{\phi+\theta}{2},\tfrac{\phi-\theta}{2},\eta\right)
 +F\!\left(\tfrac{\phi+\theta}{2}+\pi,\tfrac{\phi-\theta}{2}+\pi,\eta\right)
 \right].
 \tag{S24}
\]
每个原格频率的两个逆像相差 \((\pi,\pi,0)\)，所以 \(1/2\) 和高 alias 均不可省略。式子可直接逐个比较 \(\Lambda\) 上的 Fourier 系数。

Fubini 给一个共同满测度的 \(\eta\) 集合。对每个这样的 \(\eta\)，(S24) 右端在 \((\theta,\phi)\) 联合连续；先在几乎处处 \(\phi\) 由连续 \(\theta\) 代表认同，再取好 \(\phi\to0\)，可合法在 (S23) 令 \(\phi=0\)。没有为原始坏纤维任意指定谱测度。

取 \(\theta=2t\)，\(0\le t\le\pi/2\)。坐标偶性使
\[
 H(2t,0,\eta)=\tfrac12[
 F(t,t,\eta)+F(\pi-t,\pi-t,\eta)] .
\]
高 alias 坐标的 \(s=1+\cos t\ge1\)，故 (S19) 附带的高端导数界给
\[
 |F(\pi-t,\pi-t,\eta)-F(\pi,\pi,\eta)|
 \le C(1-\cos t).
 \tag{S25}
\]
与 (S23) 结合，得到
\[
 F(t,t,\eta)-F(0,0,\eta)\le C(1-\cos t).
 \tag{S26}
\]
而 (S21) 给相反方向的下界 \(-2\gamma(1-\cos t)\)。

对任意 \(k_1,k_2\)，取 \(t=\max(|k_1|,|k_2|)\)。在 \([0,\pi/2]\) 中用 \(G\) 的逐坐标单调性，把一般点夹在 \((0,0)\) 与 \((t,t)\) 之间，得到
\[
 |F(k_1,k_2,\eta)-\kappa(\eta)|
 \le C\{(1-\cos k_1)+(1-\cos k_2)\}.
\]
若 \(t>\pi/2\)，右侧至少一个因子不小于一，有界性直接完成估计。这证明 (S4)。Parseval 和带权 Cauchy–Schwarz 给 (S5)；\(D_{12}\) 的乘子为右侧括号的两倍。

## 6. 真正的混合反射界、外态和体积预算

反射 \(x_1\mapsto c-x_1\) 在 profiles 上定义实系数酉变换
\[
 (R_\theta h)(n,z)=-h(c-n-1,z)
\]
，使 \(\theta\overline{Q(h)}=\overline{Q(R_\theta h)}\)，并保持 \(D_{12}\)。若 source 自旋端点严格在正半侧，则原 anchors 和反射 anchors 的第一坐标不相交。算子 \(K\) 不改变第一、第二坐标，故
\[
 \langle R_\theta h,Kh\rangle=0.
 \tag{S27}
\]
原模型完整 RP 与 (S5) 因而给 (S6)。法向 \(e_2\) 同理；位移或 bond 反射只改变整数 anchor shift，不改变支撑不交。再由同一实际 OS Hilbert 空间的 Cauchy–Schwarz 得到 (S7)。

这保留所有外态：若普通混合期望的两侧被这样的一个平面分开，可反射低侧的整个 source，把它精确写成 (S7)。外侧可以是任意自旋乘积、有限线性组合或有范数极限的态。其归一化、碰撞和支持大小都留在 \(\|P\|_\theta\)，没有无条件把它换成一。未归一化有限自旋乘积的普通绝对值不超过一，故它的 OS 范数至多一；乘以场归一化和求和后，必须保留相应真实范数。

若 \(h_R(x)=f(x/R)\)，\(f\) 固定光滑紧支撑，支撑与所选反射平面的距离为 \(cR\)，则
\[
 \|h_R\|_2^2=O(R^3),\qquad
 D_{12}(h_R)=O(R).
 \tag{S28}
\]
因此：

- 单独 (S3) 给 raw 体源反射平方范数 \(O(R^3)\)；
- 新 (S6) 给同一实际体源平方范数 \(O(R)\)，任意外态的混合上界 \(O(R^{1/2})\|P\|_\theta\)；
- 若源系数另含归一化 \(z_a\)、\(R=a^{-1}\)，平方范数是 \(O(z_a^2a^{-1})\)，不是自动 \(O(1)\)。

可取 \(z_a=a^{1/2}\) 获得有界的 source 范数，但未证明它有非零极限或符合应力 Ward 系数。固定微观支持时 \(D_{12}(h)=O(1)\)；把这种微观界重复 \(O(R^3)\) 次而忽略系数梯度不会给 (S28)。增长粗粒化的收益来自完整 signed source estimate。

对法向 \(e_3\)，\(K\) 的非局部第三轴核不因反射间隙消失；故本稿没有证明该方向的 (S6)。更没有把不同法向的两个 RP 形式相乘。交换坐标可得到 \(Q_{13}\)、\(Q_{23}\) 的相应两个法向结果，但不能据此把一个指定 \(Q_{12}\) 的第三方向缺口取消。

## 7. 与第二批、应力及未闭合目标的区别

第二批的 slab 半导数界控制一般 bounded reflection-odd insertion，但其系数依赖整 slab 的 \(\|F\|_\infty\)，不能为稠密 signed source 自动给有效预算。本稿利用一个明确 bilinear 的两次普通矩阵切片，先获得任意 profile 的体积均匀常数；再利用同一 scalar source 的坐标奇尾、对角偶尾与两个 alias，得到指定法向上的真正 source Dirichlet bound。这不是把半导数恒等式换一个名字。

**本批实际形变候选接口。** 已直接核对另一分支 [loop-action-response.md](loop-action-response.md) 的 (L17)、(L22)。它由真实 plaquette 正反 log-RN 切向量产生的非对角候选，在同一真实中心有
\[
Q^0_{kl}\!\left(x+\frac{e_k+e_l}{2}\right)
=\frac{\beta}{2}
[\sigma_{x+e_k}\sigma_{x+e_l}
-\sigma_x\sigma_{x+e_k+e_l}]
=-\frac{\beta}{2}Q_{kl}(x).
\]
这是逐配置的同一量，不含 matching 假设。因此本稿 signed variance 与法向 \(e_k,e_l\) 的 OS 平方范数常数乘 \(\beta_c^2/4\) 后可用于该实际非对角候选。完整对称张量收缩把 \(k<l\) 分量计两次，其系数须先纳入 profile。本接口不涵盖该稿的对角分量，也不扩大指定分量的第三法向；该稿精确应变恒等式 (L19) 的独审不由这个局部系数核对替代。

没有采用以下捷径：

1. Gaussian domination 的线性自旋 mgf 不自动给 signed quadratic composite 的 Wick 或 Hanson–Wright 界；本稿的二自旋上界只在线核中逐项使用。
2. \(Q=\sigma D_1D_2\sigma-(D_1\sigma)(D_2\sigma)\) 是代数恒等式，但不使两导数穿过乘法算符或外态；它未用于 (S3)–(S7)。
3. 两个坐标奇性不表示在同一个 normal OS 空间中存在两个可交换 bounded primitives。本稿的联合谱每次只含一个正转移与它自己的切向平移。
4. 普通协方差 counterterm \(\kappa(k_3)\) 不是已识别的局部 stress contact，也不假定减去它后的 covariance 正性。(S6) 在 contact support 准确消失后才使用实际 RP。
5. \(Q\) 具有剪切对称性，不等于已匹配到唯一应力。它仍可能混合其他同表示场或 descendants；本稿无 Ward 正幅度、SCT flux 极限或 \(R^0\) raw 体源界。

剩余可定位的新估计是：控制 \(\kappa(k_3)-\kappa(0)\) 的第三方向余项，或在真实 stress 组合中再获得足以把 \(O(R)\) 降至有限尺度的 signed cancellation，同时给非零混合响应。后一目标需要新的实际模型输入，不能由本稿上界推出。

## 8. 有限核验和独立复核入口

[check/shear_spectral_estimate.py](../check/shear_spectral_estimate.py) 与
[精确输出](../check/shear_spectral_estimate.json) 核查两个最容易误用的局部环节：

- 在四个 plaquette 自旋的全部 16 个配置上，核对两个坐标反射字符 \(-1,-1\) 及交换坐标字符 \(+1\)；
- 在真实 \(3\times2\times2\) 自由最近邻 Ising 盒的全部 \(2^{12}\) 个配置上，对 \(q=e^{2\beta}=2,3,5\) 逐个精确枚举，验证跨 \(x_1=1\) site 平面的滞后一、包含两个独立切向位置的完整 \(2\times2\) covariance 矩阵非正。共享平面自旋没有删掉；均值、整数分子、配分函数及有理特征值均保留。

运行命令为 \( \texttt{uv run --no-project python check/shear\_spectral\_estimate.py}\)，全部通过。该有限核验只检验指定的反射字符和最邻近矩阵符号；无限体积的 (S3)–(S7) 由上述分析证明，绝不由有限温度点的枚举外推。

独审应优先检查：(S11) 的闭半空间接触；(S14) 允许各层 profiles 不同；坐标 \(N=5\) 的 anchor shift；负尾下 (S19) 的方向；固定好 \(\eta\) 后的二维联合连续代表；(S24) 的两个 alias；以及 (S27) 只对前两个法向消去第三轴卷积。任何一步失效都应局部降级结论，保留已经独立成立的前层估计。
