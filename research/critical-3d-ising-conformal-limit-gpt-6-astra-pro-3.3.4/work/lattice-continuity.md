# 原始格点高点核在退化投影处的一致 Hölder 控制

日期：2026-10-07，第七批。对象始终为原题指定的三维最近邻、零场、临界自由态。本文不假定纯幂归一化、规律唯一性、非高斯性或连续旋转。

**独立复核状态：通过。** [独立审稿](review-lattice-continuity.md) 完整重建有限网格谱估计、强 cut 几何、舍入路径及极限量词；建议将一个不必要的较强方差输入换成 GKS 对角下界，修订后已读回。本文先给实际有限网格估计，再说明它怎样与已核准的场紧性及旋转结果组合。

## 1. 结果与同期开源证据的关系

令
\[
a=L^{-1},\qquad b_L=L^3/\Gamma_L,\qquad
u_{n,L}(aZ)=b_L^n\left\langle\prod_{j=1}^n\sigma_{z_j}\right\rangle,
\quad
\Gamma_L^2=\operatorname{Var}\sum_{x\in Q_L}\sigma_x.
\tag{L1}
\]
对有标签构型用最大坐标范数；令
\[
\rho(X,Y)=\min\{1,\min_{i<j}|x_i-x_j|_\infty,
                           \min_{i<j}|y_i-y_j|_\infty\}.
\]
以下的格点构型均无真正碰撞，因而 \(\rho>0\)。

**定理 1（有限网格估计）。** 对每个固定偶数 \(n\ge2\)，存在只依赖 \(n\) 与已证明协方差界的常数 \(C_n\)，使所有 \(L\ge1\) 及所有 \(X,Y\in(a\mathbb Z^3)^n\cap\operatorname{Conf}_n\) 满足
\[
\boxed{
|u_{n,L}(X)-u_{n,L}(Y)|
\le C_n\rho^{-3n/2}
\left(\frac{|X-Y|_\infty+a}{\rho}\right)^{\alpha_n},
\qquad \alpha_n=\frac{2}{3n+4}.
}
\tag{L2}
\]
这里允许所有坐标投影重合，不要求原生 cut 在该点满秩。奇数阶严格为零。二点已有更强 Lipschitz 估计；(L2) 的意义在于给高点一个统一、可追踪碰撞代价的基础模量。指数不是最优性的声明。

由此得到三个接口。

1. 格点多线性插值在每个 \(K\Subset\operatorname{Conf}_n\) 上一致有界且一致 Hölder。沿任意已选实际场规律序列 \(\Psi_{L_j}\Rightarrow P\)，原始点核在同一序列上局部一致趋于 \(s_{n,P}\)，不另抽点核子列。
2. 任意 \(P_j,P\in\mathcal K\) 若 \(P_j\Rightarrow P\)，则 \(s_{n,P_j}\to s_{n,P}\) 于 \(C^0_{\mathrm{loc}}(\operatorname{Conf}_n)\)。这里使用本类共同矩界。
3. 组合上一批已核准的所有 \(P\in\mathcal K\) 连续旋转不变性，得到原始格点分离点核的**全序列、对旋转一致**渐近旋转对称；准确公式见第 7 节。

新的同期来源是 unit 3.3.5 的
[normal-extension.md，固定 f245ef4](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/normal-extension.md)
（blob `aee8f559ef8ac6035dba2533b98d0060f4aaa6a8`）及其
[独立复核](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-normal-extension.md)。其 §9 先固定一个退化构型，用原严格 cut 走到一般构型；在已证明完整连续性后，先取网格极限，再让位移趋零，获得同序列点值收敛。

本文复用并重构其整数 cut 路径接口。新增部分是：只选具有统一下界的强 cut、对任意邻近两个实际格点构型用同一条路径、定量避开所有小投影间距，并优化两段代价。因而 (L2) 在有限网格上直接成立，点核紧性不再以前置的高点解析性为条件。这是接续与加强，不把同期的点值接口重新算作独立首创。

## 2. 两个已确立的有限格点输入

### 2.1 对归一化协方差的统一粗界

[two-point-kernel.md](two-point-kernel.md) 的 MMS 平均、\(\Gamma_L^2\asymp L^3\chi_L\) 与实际 sliding-scale 估计给
\[
K_L(az):=b_L^2G(z)
\le C\begin{cases}
|az|_\infty^{-3},&0<|az|_\infty\le1,\\
|az|_\infty^{-1},&|az|_\infty\ge1.
\end{cases}
\tag{L3}
\]
对于 MMS 平均中尚未覆盖的固定有限个非零 \(z\)，用 \(G(z)\le1\) 和 GKS 的对角下界 \(\Gamma_L^2\ge L^3\)，得到 \(b_L^2\le L^3\le C L^3/|z|_\infty^3\)，放大固定常数即可。有限个小 \(L\) 同样被覆盖。因此 (L3) 可用于全部 \(L\)，不是仅在已经取极限的核上成立；这一步不需要更强的临界 \(\Gamma_L^2\gtrsim L^4\) 下界。

特别地，对 \(0<d\le1\)，所有距离至少为 \(d\) 的点对都有 \(K_L\le Cd^{-3}\)，不需对最大距离另加常数。实际普通 Wick 支配于是给
\[
|u_{n,L}(X)|\le C_n d^{-3n/2}
\quad(\min_{i<j}|x_i-x_j|_\infty\ge d).
\tag{L4}
\]
只使用普通 Wick 支配；已撤回的 ADC actual-spectator 缺陷上界不在本稿依赖中。

### 2.2 严格 cut 的一阶差分代价

令九个原生法向为
\[
\mathcal V=\{e_1,e_2,e_3,e_i+e_j,e_i-e_j:i<j\}.
\]
若 \(B\) 是非空真标签子集，且
\[
\min_{j\in B}v\cdot x_j-\max_{i\notin B}v\cdot x_i\ge\gamma>0,
\]
写 \(q=q_{v,B}=(\mathbf1_{j\in B}v)_j\)。若构型的所有点距至少 \(\rho\)、\(0<\gamma\le c\rho\le1\)，且 \(a\le c'\gamma\)，则
\[
\boxed{
|u_{n,L}(X+aq)-u_{n,L}(X)|
\le C_n a\gamma^{-p_n},\qquad p_n=1+3n/2.
}
\tag{L5}
\]
将 \(\gamma\) 减小一个固定因子允许这里的常数固定；以后只使用这种保守下界。

为明确算子和点态范围，重构如下。对坐标或对角穿点反射，在对称有限自由域给定镜面自旋后，两侧独立且互为镜像；偶矩体积单调极限给原临界自由态的全柱函数 RP。在正反射商上，整体平移一个 \(v\) 给自伴收缩 \(T_v\)：反射 Cauchy–Schwarz 反复加倍证明收缩，并使零范数向量仍为零。对角法向 \(|v|^2=2\)，穿点平面满足
\[
\theta_1(z+v)=\theta_0z;
\]
用该平面再次 RP 得 \((F,T_vF)_\theta\ge0\)。坐标情形使用合法中键面或两次穿点平移；使用坐标穿点平移本身的正性可由中键 RP 直接得到。故所需 \(0\le T_v\le1\) 有实际有限格点依据，未假定对角中键 RP。

以分隔层为原点，把低组反射成正半侧柱函数 \(F\)，高组内移 \(m\) 个 \(v\) 成为 \(H\)，其中 \(am\ge c_v\gamma\)，并保留整数余层。每个自旋插入含一个 \(b_L\)，于是精确相关为 \((F,T_v^mH)_\theta\)。令 \(k=\lfloor m/4\rfloor\)；当 \(a\le c'\gamma\) 时 \(k\ge1\)，且 \(ak\ge c''\gamma\)。正谱给
\[
\|T_v^{m-2k}(1-T_v)\|\le C/m.
\]
而 \(\|T_v^kF\|_\theta^2\)、\(\|T_v^kH\|_\theta^2\) 都是归一化真实偶点相关。同侧标签距至少 \(\rho\)，反射的异侧标签距至少 \(c\gamma\)。对角层号差除以 \(|v|_1=|v|^2=2\) 也给这个最大坐标距离下界。若两组分别有 \(r,n-r\) 个标签，(L3) 与 Wick 给两范数乘积至多 \(C_n\gamma^{-3n/2}\)。乘 \(C/m\le Ca/\gamma\) 即得 (L5)。

同理，全部阶数的原生纯差分满足
\[
|a^{-m}\Delta_{aq}^{m}u_{n,L}(X)|
\le C_n\gamma^{-3n/2}(C_n m/\gamma)^m.
\tag{L6}
\]
本文的网格连续性只用 \(m=1\)。负一步用另一个端点的正差分，前提是路径仍保有相同正 gap。总平移的差分严格为零。

## 3. 强 cut 可以同时打开所有小坐标投影

固定一个实际构型 \(X\)，所有点距至少 \(\rho\le1\)。设
\[
N=3\binom n2,\qquad M_* =9(n-1),\qquad
\gamma_* =\rho/[4(n-1)].
\tag{L7}
\]
对每个原生法向，按标签投影排序，只保留相邻不同投影之间 gap 至少 \(\gamma_*\) 的 suffix cut。记所得向量为 \(q_1,\ldots,q_M\)，其中 \(M\le M_*\)。这些都是在 \(X\) 具有统一物理 gap 的实际 cut。

考虑任一很小的坐标投影差
\[
|x_j^{(i)}-x_k^{(i)}|<\rho/4.
\tag{L8}
\]
因两点最大坐标距离至少 \(\rho\)，存在 \(r\ne i\) 使 \(|x_j^{(r)}-x_k^{(r)}|\ge\rho\)。法向 \(v=e_i+e_r\) 是原生法向，其两点投影差至少 \(3\rho/4\)。其间至多有 \(n-1\) 个相邻投影 gap；至少一个大于等于 \(3\rho/[4(n-1)]\)，因而是已保留的强 cut，并把标签 \(j,k\) 分到两组。

所以相对坐标速度泛函
\[
\ell_{ijk}(q)=q_j^{(i)}-q_k^{(i)}
\]
在强 cut 向量中至少取一次 \(\pm1\)。把 (L8) 的所有条件视为系数 \(c=(c_1,\ldots,c_M)\) 上至多 \(N\) 个非零整数线性式，可以选
\[
c_l\in\{0,1,\ldots,N\},\qquad
w=\sum_{l=1}^Mc_lq_l,
\tag{L9}
\]
使它们全部非零。一个有限的构造是按变量顺序赋值：只在某个线性式的最后一个非零系数到来时禁止其令该式为零的值；每步最多禁止 \(N\) 个值，而有 \(N+1\) 个候选。最后所有线性式非零。由整数性，\(|\ell_{ijk}(w)|\ge1\)，且 \(\|w\|_\infty\le MN\le M_*N\)。

没有要求这些 cut 张成全部 \(3n\) 维空间。矩形的秩十一缺陷与 (L9) 完全相容。

### 3.1 选一个定量避开抵消的位移长度

令 \(0<\varepsilon\le c_n\rho\)，其中 \(c_n\) 固定得足够小。对所有非零相对速度，考察
\[
d_{ijk}(t)=x_j^{(i)}-x_k^{(i)}+t\ell_{ijk}(w),
\qquad t\in[\varepsilon,2\varepsilon].
\]
取 \(b_n=1/[4(N+1)]\)。每个坏条件 \(|d_{ijk}(t)|<b_n\varepsilon\) 的区间长度至多 \(2b_n\varepsilon\)，因为非零斜率为非零整数。对 \(N+1\) 个候选
\[
t_k=\varepsilon\left(1+\frac{k}{N+1}\right),\qquad k=0,\ldots,N,
\tag{L10}
\]
一个坏区间最多排除一个候选，全部至多 \(N\) 个条件不能排除全部。因此有一个 \(t\) 使所有非零速度的最终坐标投影差至少 \(b_n\varepsilon\)。

若某个速度为零，(L8) 与 (L9) 表明其原投影差至少 \(\rho/4\)，最终仍然如此。因 \(\varepsilon\le c_n\rho\)，最终构型 \(X+tw\) 的**全部**坐标投影 gap 都至少 \(b_n\varepsilon\)。

这一步处理的不只是恰好相等的投影：一个初始非零小差可能在位移中抵消；有限候选长度明确避开了该问题。

## 4. 两个邻近网格构型使用同一逃离路径

令 \(X,Y\) 都有最小点距至少 \(\rho\)，并写 \(\delta=|X-Y|_\infty\)。暂要求
\[
a+\delta\le c_n'\varepsilon,\qquad
0<\varepsilon\le c_n\rho.
\tag{L11}
\]
在 \(X\) 选第 3 节的强 cut、系数与长度 \(t\)。将连续位移逐段替换为真实格点步数
\[
m_l=\lfloor tc_l/a\rfloor,
\quad X'=X+a\sum_lm_lq_l,
\quad Y'=Y+a\sum_lm_lq_l.
\tag{L12}
\]
每个系数非负，且所有路径长度之和为 \(O_n(\varepsilon)\)。端点舍入误差至多 \(Ma\)。取 (L11) 中常数足够小，得到：

* 两条有限段路径中的每个中间格点都与起点相距 \(O_n(\varepsilon)\)，所有原强 cut 的 gap 保持至少 \(\gamma_*/2\)，所有点距至少 \(\rho/2\)。另一条从 \(Y\) 开始的路径也如此，因为它与第一条逐步只差原来的 \(Y-X\)。
* \(X'\) 的每个坐标投影 gap 至少 \(b_n\varepsilon/2\)。\(Y'\) 与它处于同一坐标 chamber，二者 gap 至少 \(b_n\varepsilon/4\)，且 \(X'-Y'=X-Y\)。

第一点只用固定有限集合中线性 gap 对位置的 Lipschitz 变化量及 \(\varepsilon\ll_n\rho\)。第二点把 (L10) 的 gap 减去至多 \(2Ma\) 舍入量和至多 \(2\delta\) 相对投影变化量。

沿强 cut 用 (L5) 逐步求和，给
\[
|u(X)-u(X')|+|u(Y)-u(Y')|
\le C_n\rho^{-p_n}(\varepsilon+a).
\tag{L13}
\]
此处常数利用原先强 gap \(\asymp_n\rho\)，不使用最终较小的 \(\varepsilon\)-gap。

### 4.1 一般坐标 chamber 内的整数路径

对某个坐标的严格标签次序 \(\pi(1),\ldots,\pi(n)\)，其 \(n-1\) 个 suffix 位移和总平移是整数基。单标签的一次坐标邻步，是两个相邻 suffix 步之差，或总平移与首个 suffix 之差。每次至多两步。

逐个改变标签坐标，将 \(X'\) 走到 \(Y'\)。中间每个坐标离两个端点的对应区间至多一个网格步；由 \(\delta+a\ll_n\varepsilon\)，每个中间构型仍在同一 chamber，全部相关 cut 的 gap 至少 \(c_n\varepsilon\)。总步数至多 \(C_n\delta/a\)。用 (L5) 与总平移零差分，得
\[
|u(X')-u(Y')|\le C_n\delta\varepsilon^{-p_n}.
\tag{L14}
\]
没有用实数线性基替代整数格点基，也没有跳过两个 suffix 步之间的中间构型。

合并得到有限网格的两尺度估计
\[
\boxed{
|u(X)-u(Y)|\le
C_n\big[\rho^{-p_n}(\varepsilon+a)
              +\delta\varepsilon^{-p_n}\big].
}
\tag{L15}
\]

## 5. 优化与插值

设 \(h=(\delta+a)/\rho\)。若 \(h\) 小于一个只依赖 \(n\) 的固定阈值，取
\[
\varepsilon=\kappa_n\rho h^{1/(p_n+1)}
\tag{L16}
\]
并先把 \(\kappa_n>0\) 固定得足够小。再固定足够小的 \(h\) 阈值，即可同时满足 (L11)：\((a+\delta)/\varepsilon=\kappa_n^{-1}h^{p_n/(p_n+1)}\) 趋零，而 \(\varepsilon/\rho\le\kappa_n\)。

在 (L15) 中，第一项与第三项的阶恰相同，因为
\[
1-\frac{p_n}{p_n+1}=\frac1{p_n+1}.
\]
舍入项 \(a\rho^{-p_n}\) 更小。结果为
\[
C_n\rho^{-(p_n-1)}h^{1/(p_n+1)},
\]
即 (L2)。若 \(h\) 不小，则两端的 (L4) 直接给同一不等式，放大固定常数即可。特别地，\(a\) 尚不足以实现谱内移的情形被这一平凡分支覆盖，没有在 \(\gamma/a\) 很小时使用 (L5)。

在固定离碰撞紧集的稍大邻域内，对 \(u_{n,L}\) 作普通网格多线性插值。网格点距离至少 \(a\) 时，(L2) 给真正的 \(C|X-Y|^{\alpha_n}\) 界。一个网格单元内的邻点差至多 \(Ca^{\alpha_n}\)，故插值梯度至多 \(Ca^{\alpha_n-1}\)。对于距离小于 \(a\) 的两个点，其间只穿过固定维数所限的有限个单元；因此
\[
Ca^{\alpha_n-1}|X-Y|\le C|X-Y|^{\alpha_n}.
\]
距离更大时以邻近顶点与 (L2) 控制。小网格时所有用到的单元仍在稍大的离碰撞邻域中。于是插值有共同 Hölder 常数。

### 5.1 更一般的粗奇异指数

若在另一个已验证规范中，有实际有限网格二点上界 \(K_a(x,y)\le C d^{-\nu}\) 对所有点距至少 \(0<d\le1\) 成立，且仍有同样的 Wick/RP 输入，则完全相同的证明给
\[
p=1+\nu n/2,\qquad
\alpha=\frac1{2+\nu n/2},\qquad
|u_{n,a}(X)-u_{n,a}(Y)|
\le C_n\rho^{-\nu n/2}
\left(\frac{|X-Y|+a}{\rho}\right)^\alpha.
\tag{L17}
\]
这项是明确的条件推广。不能把任意稀疏固定幂 law 序列的逐个环带常数自动改成统一幂上界。实际 \(\Gamma\) 规范所用 \(\nu=3\) 已由 (L3) 验证。

## 6. 同一个规律序列的点值、以及候选规律之间的连续性

已证明的全矩桥和正 Schwinger 测度构造给，沿 \(\Psi_{L_j}\Rightarrow P\)，
\[
a_j^{3n}\sum_Zu_{n,L_j}(a_jZ)F(a_jZ)\longrightarrow S_{n,P}(F)
\quad(F\in C_c^\infty(\operatorname{Conf}_n)).
\tag{L18}
\]
第 5 节的插值族在每个紧集上相对紧于一致拓扑。任何局部一致子极限的积分，由插值与网格值相差 \(O(a^{\alpha_n})\) 及通常 Riemann 和，精确等于 (L18)。因而所有子极限代表同一个分布。两个连续代表若分布相等，就处处相等。

所以
\[
\boxed{
\sup_{a_jZ\in K}|u_{n,L_j}(a_jZ)-s_{n,P}(a_jZ)|\longrightarrow0
\quad(K\Subset\operatorname{Conf}_n).
}
\tag{L19}
\]
这在不知道高点解析性的情况下已经确定唯一连续代表；当然它与上一批已构造的实解析代表相同。原始 Schwinger 分布可能保留的配对接触不影响这个离碰撞识别。

极限核继承 (L2) 的连续模量。若 \(P_j\Rightarrow P\) 都属于 \(\mathcal K\)，共同全矩界使 \(S_{n,P_j}\to S_{n,P}\) 于分布。再用共同 Hölder 紧性与代表唯一性，得到 \(C^0_{\rm loc}\) 连续性。这里不需要为每个 \(P_j\) 挑选与其有关的网格误差速率。

一个有限测度接口也随之成立：若各标签的有限有符号格点测度 \(\nu_{i,L}\) 具有共同紧支撑、共同总变差界、弱收敛到 \(\nu_i\)，并且所有不同标签支撑之间保持固定正距离，则
\[
\int u_{n,L}\,d\!\bigotimes_i\nu_{i,L}
\longrightarrow\int s_{n,P}\,d\!\bigotimes_i\nu_i
\tag{L20}
\]
沿同一规律序列成立。证明是 (L19) 的一致误差加有限张量乘积测度的弱收敛。可用于预先分离的点探针或曲面求积。它不是全场锐平面限制存在性的证明：同一平面上的二阶或更高自碰撞矩不满足这里的分离支撑条件。

## 7. 原始点核的全序列旋转接口

本节额外使用已独立核准的 [rotation-audit.md](rotation-audit.md)：每个 \(P\in\mathcal K\) 连续旋转不变。令 \([\cdot]_a\) 是任一确定的逐点最近网格舍入，误差至多 \(Ca\)，对有标签构型逐点作用。

对每个 \(K\Subset\operatorname{Conf}_n\)，有
\[
\boxed{
\sup_{X\in K\cap(a\mathbb Z^3)^n}\sup_{R\in SO(3)}
|u_{n,L}([RX]_a)-u_{n,L}(X)|\longrightarrow0
\quad(L\to\infty).
}
\tag{L21}
\]
充分小网格下舍入不创造碰撞，且所有旋转后的构型及其舍入落在一个共同离碰撞紧集。

若结论失败，选 \(L_j,X_j,R_j\) 使偏差有固定正下界。由实际场紧性、\(K\) 与旋转群紧性，取子列使 \(\Psi_{L_j}\Rightarrow P\)、\(X_j\to X\)、\(R_j\to R\)。用 (L19) 在原构型和共同旋转紧集上分别识别点值，极限差为
\[
s_{n,P}(RX)-s_{n,P}(X)=0,
\]
矛盾。这不要求不同场子列的核相同；每个子列自身的旋转不变性已经足够。

同样可对固定紧集中的连续平移、或整个有界刚体运动族表述，格点舍入成本由 (L2) 控制。这里没有给 (L21) 关于 \(L\) 的收敛速率；(L2) 控制的是同一网格中位置扰动，不能替代不同网格间规律收敛的速率。

## 8. 尚未跨过的微观融合边界

对四点，(L2) 中 \(\alpha_4=1/8\)，碰撞代价为
\[
C\rho^{-6}\big((\delta+a)/\rho\big)^{1/8}.
\]
若一个偶自旋对的内部距离 \(\rho\) 与 \(a\) 同阶，这个界没有小量。它不能证明近邻复合场的有限反射范数、保留有符号角向响应，或给 OPE/Ward 系数。即使 \(\rho\gg a\)，完整核本身的尺度因子仍可能很大；任何归一化融合结论都须另核其幅度与算符混合。

也没有从点值收敛推出全部高阶混合格点差商收敛：除以 \(a^m\) 会放大未控制的误差。局部一致收敛、同网格 Hölder 模量、固定分离点实解析性是三个不同的已证接口。

原题仍缺严格非高斯四点幅度、固定纯幂归一化的非零全序列极限、精确二点规范及特殊共形协变。本文把一个此前需绕经连续核的格点接口定量化，未改动这些原始量词。

## 9. 来源与核验记录

* 本单元 [two-point-kernel.md](two-point-kernel.md)、[tangent-constraint.md](tangent-constraint.md)：实际 \(\Gamma\) 粗协方差界、原生反射及正谱。
* 本单元 [contact-removal.md](contact-removal.md)、[gaussian-detection-repair.md](gaussian-detection-repair.md)：普通 Wick 的独立有限证明；撤回上界的范围。
* unit 3.3.5，固定 `f245ef496b4de1c8fba44871c6b1f1f2afa9163c` 的上述主稿与复核：完整柱函数 cut 差分、一般 chamber 整数基、退化点到一般点的原始网格路径及同序列点值接口。读取这些证明后形成第 3—5 节的统一有限网格改进。
* 本单元 [moment-transfer.md](moment-transfer.md)、[schwinger-measure.md](schwinger-measure.md)：同规律序列的完整混合矩和分布识别。
* 本单元 [rotation-audit.md](rotation-audit.md)：只在第 7 节采用其连续旋转结论；第 1—6 节不依赖它。

一般构型的强 cut 几何、有限网格谱估计及优化由正文承担。已运行 [lattice_continuity.py](../check/lattice_continuity.py)，[精确结果](../check/lattice_continuity.json) 覆盖 99 个有理构型，包括秩十一矩形、秩亏正方形、立方体全部 70 个四点子集、六点共面与八点构型，以及真正非零的微小投影差。核对强 cut、有限整数系数、避抵消长度、共同舍入路径和 suffix 整数恒等式。检查不计算 Ising 相关，不取代所有构型证明或临界估计。独立审稿另行记录。
