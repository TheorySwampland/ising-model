# 分离耦合源响应与辅助接触衰减的独立复核

日期：2026-10-07。审阅对象：`separated-source-response.md`。复核者：本 unit 的 `anisotropic_response` 子任务。独立核验实际局部耦合倾斜、条件 Gaussian 收缩、trace 指标、体积一致的分离核界及固定物理间隙下的格距结论。

## 1. 结论与修订建议

原稿的有限源物理响应恒等式和分离接触界成立。复核过程中提出以下明确化和加强，已全文核对作者最终稿确认全部采纳：

- 求导时保持观测量固定；若使用中心化 packet，应写成基准态中心化 $P^0=P-\mathbb E_0P$，而不是随源参数重新中心化。
- trace 的体积因子可从 $|V_h||V_k|$ 加强为 $n=\min(|V_h|,|V_k|)$。因而可用
  $$
  \epsilon=L_hL_k n\left(R_D+\frac12R_D^2\right).
  \tag{S1}
  $$
- 分离辅助二阶项本身还有每个固定 $p\ge1$ 的 $L^p$ 界，不限于其条件物理平均：
  $$
  \|Q_{hk}\|_p
  \le L_hL_k n\left(U_{2p}^2R_D+\frac12R_D^2\right),
  \quad
  U_r=1+[b(1-q)]^{-1/2}\|Z\|_r,
  \quad Z\sim N(0,1).
  \tag{S2}
  $$

以下给出完整的独立核算。固定模型的应力反射范数、非零融合配对及标量全极限仍未由这些恒等式或误差界证明。

## 2. 实际局部倾斜及中心化

固定格距后，有限支持源

$$
S_h=\sum_e h_e\sigma_{e_-}\sigma_{e_+},\qquad
S_k=\sum_e k_e\sigma_{e_-}\sigma_{e_+}
$$

均为有界自旋函数。因此

$$
Z(t,u)=\mathbb E_0e^{tS_h+uS_k}
$$

在实参数附近可任意次微分，且 $Z(0,0)=1$。这里仅改变有限个 dimensionless 最近邻耦合，不对无限体积的总自由能求导。固定源在所有足够大的 free box 中使用同一有限自旋函数；其指数权重和各阶导数由同一个有限常数控制，故对局部观测量而言，倾斜的 free-box 极限正好等于基准 free state 的上述相对倾斜。

对固定的、可积的自旋函数 $F$，其与源的乘积均可积，于是

$$
\left.\partial_t\langle F\rangle_{t,0}\right|_0
=\operatorname{Cov}_0(F,S_h),
\qquad
\left.\partial_t\partial_u\log Z(t,u)\right|_0
=\operatorname{Cov}_0(S_h,S_k).
\tag{S3}
$$

若 $k=\theta h$ 且源的全部端点位于严格正半或其反射中，则 $S_k=\theta S_h$，由此得到格点证书中的反射范数及混合配对。中心化应固定为

$$
P^0=P-\mathbb E_0P,
$$

并在求导时把 $\mathbb E_0P$ 当作一个固定数。于是

$$
\left.\partial_u\langle P^0\rangle_{0,u}\right|_0
=\operatorname{Cov}_0(P,S_k)=B(S_h,P).
\tag{S4}
$$

若改为 $P^{t,u}=P-\langle P\rangle_{t,u}$，则 $\langle P^{t,u}\rangle_{t,u}\equiv0$，其全导数恒为零。这不是目标混合响应；它额外求导了观测量。源本身可以由固定物理测试 profile 和格距决定，但求导时不能再依赖正在测量的随机自旋配置或随倾斜改变的期望值。

仿射路径的 $S_{hk}=0$ 仅针对这里实际选择的两个线性耦合方向。它不表示临界曲面校准、一般非线性格点度量参数化或其热方向修正具有零 Hessian。

## 3. 有限与无限体积中的条件恒等式

在基准参数处取

$$
B=bI+\beta_c A,\qquad C=B^{-1},\qquad b>6\beta_c,
\qquad \psi=C\phi=\sigma+\eta,
$$

其中 $\eta$ 独立于 $\sigma$，为协方差 $C$ 的中心 Gaussian 场。对无限格点，这里的 $\psi$ 可由既有精确联合构造定义；每个有限集合上的 Gaussian 向量具有有限的所有矩。$H_h,H_k$ 的非零行列只在有限的端点集内，所以本稿所有二次型及 trace 只是有限个矩阵元素的收缩。没有调用无限 determinant 或无限维 Lebesgue 密度。

对有限源作辅助参数变化时，固定 $b$ 仍在参数零点的足够小邻域保持 $B+tH_h+uH_k>0$；这一邻域可以依赖固定格距的源幅度。下面需要的只是零点处恒等式，不要求关于所有格距统一的参数邻域。

展开一阶辅助量：

$$
Q_h
=S_h+\sigma^TH_h\eta
+\frac12\left(\eta^TH_h\eta-\operatorname{tr}(CH_h)\right).
\tag{S5}
$$

Gaussian 奇次矩为零，故线性项和中心化二次项条件正交。其与 $k$ 方向的条件协方差分别是

$$
\sigma^TH_hCH_k\sigma,
\qquad \frac12\operatorname{tr}(CH_hCH_k).
$$

因此

$$
\mathbb E(Q_h\mid\sigma)=S_h,
\qquad
\operatorname{Cov}(Q_h,Q_k\mid\sigma)=V_{hk}.
\tag{S6}
$$

$H_hCH_k$ 不必为对称矩阵，但它的实标量二次型与转置 $H_kCH_h$ 相同。由此

$$
Q_{hk}
=-\psi^TH_hCH_k\psi
+\frac12\operatorname{tr}(CH_hCH_k).
\tag{S7}
$$

条件取期望，$\psi=\sigma+\eta$ 的额外收缩贡献一个完整的 trace，故

$$
\mathbb E(Q_{hk}\mid\sigma)
=-\sigma^TH_hCH_k\sigma
-\frac12\operatorname{tr}(CH_hCH_k)
=-V_{hk}.
\tag{S8}
$$

这里 trace 的符号和系数不能只从一阶量猜测；$-1+1/2=-1/2$ 正好给出物理二阶抵消。有限体积中，(S7) 是保持 $\phi$ 固定时对一阶量的参数导数。在无限体积中，本文使用其有限收缩定义及 (S8) 的联合 Gaussian 证明，再与实际局部自旋倾斜对接，无需形式化地对无限作用量求导。

总协方差公式立即给出

$$
\operatorname{Cov}_{\rm aux}(Q_h,Q_k)
=\operatorname{Cov}_{\rm spin}(S_h,S_k)+\mathbb EV_{hk},
$$

$$
\operatorname{Cov}_{\rm aux}(Q_h,Q_k)+\mathbb EQ_{hk}
=\operatorname{Cov}_{\rm spin}(S_h,S_k).
\tag{S9}
$$

### 条件期望的 tower 核验

令 $\overline F=\mathbb E(F\mid\phi)$。由于 $Q_h$、$Q_{hk}$ 均为 $\phi$ 的可测函数，两次条件取期望的正确顺序为

$$
\mathbb E(\overline FQ_h)
=\mathbb E(FQ_h)
=\mathbb E\big[F\mathbb E(Q_h\mid\sigma)\big]
=\mathbb E(FS_h).
\tag{S10}
$$

减去均值乘积后得到作者的一阶响应等式。同理，

$$
\operatorname{Cov}_{\rm aux}(\overline F,Q_{hk})
=-\operatorname{Cov}_{\rm spin}(F,V_{hk}).
\tag{S11}
$$

这不是把 $\mathbb E(F\mid\phi)$ 随意替换成 $F$；中间等号依赖插入本身为 $\phi$ 可测。对固定源，$Q$ 的条件绝对矩在所有自旋配置上一致有界，所以 $F\in L^1$ 已足以保证上述乘积可积。对于实际有限 pair packet 则更直接，因为固定格距的 $F$ 本身有界。

例如 $F=\sigma_x^2$ 时，$\overline F=1$，不能使用 $\tanh^2\phi_x$。给定实际 packet 后应先按真实自旋代数约化，再作条件映射；这样 (S10)–(S11) 才对重复点也正确。

## 4. 分离逆核界及加强的 trace 估计

令 $q=6\beta_c/b<1$，端点集的格点距离为 $D\ge1$。在有限 free 图和无限 $\mathbb Z^3$ 上，Neumann 展开给

$$
C=\frac1b\sum_{m\ge0}\left(-\frac{\beta_c}{b}A\right)^m.
$$

长度小于 $D$ 的最近邻路径不可能连接两个端点集；每个起点的长度 $m$ 路径总数至多为 $6^m$。因此逐行求绝对值并求和得

$$
\sup_{x\in V_h}\sum_{y\in V_k}|C_{xy}|
\le R_D:=\frac{q^D}{b(1-q)}.
\tag{S12}
$$

交换两个集合也成立，且每个跨集合的单个元素同样至多为 $R_D$。于是

$$
\sum_{x\in V_h,y\in V_k}|C_{xy}|
\le nR_D,\qquad n=\min(|V_h|,|V_k|).
\tag{S13}
$$

源矩阵的最大绝对行和分别为 $L_h,L_k$。因为它们对称，最大绝对列和也分别至多为同样的数。$|(H_h\sigma)_x|\le L_h$ 与 $|(H_k\sigma)_y|\le L_k$，故

$$
|\sigma^TH_hCH_k\sigma|\le L_hL_k nR_D.
\tag{S14}
$$

trace 的正确指标为

$$
T=\sum_{u\in V_k,\,v,w\in V_h,\,z\in V_k}
C_{uv}(H_h)_{vw}C_{wz}(H_k)_{zu}.
\tag{S15}
$$

两个 $C$ 元素确实都跨过端点集间的距离 $D$。先只把第一个 $|C_{uv}|$ 控制为 $R_D$，随后保留第二个核求行尾和：

$$
\begin{aligned}
|T|
&\le R_D\sum_{w\in V_h,z\in V_k}|C_{wz}|
\left(\sum_{v\in V_h}|(H_h)_{vw}|\right)
\left(\sum_{u\in V_k}|(H_k)_{zu}|\right)\\
&\le L_hL_k R_D\sum_{w\in V_h,z\in V_k}|C_{wz}|\\
&\le L_hL_k nR_D^2.
\end{aligned}
\tag{S16}
$$

这比把两个 $C$ 都先取点态上界再分别数全部边项的乘积体积界更强。由 (S14)–(S16) 得到 (S1)，且对每个自旋配置一致成立。

所以 (S9) 中的协方差差额和 $|\mathbb EQ_{hk}|$ 均至多为 $\epsilon$。从 (S11) 又得

$$
|\operatorname{Cov}_{\rm aux}(\overline F,Q_{hk})|
\le2\mathbb E|F|\,\epsilon.
\tag{S17}
$$

该结论控制的是归一化物理响应的误差，而不是把临界自旋协方差自身控制成指数衰减。

## 5. $Q_{hk}$ 本身的 $L^p$ 加强

因为 $C_{xx}\le[b(1-q)]^{-1}$，$\psi_x=\sigma_x+\eta_x$ 给出对每个固定 $r\ge1$ 的体积一致界

$$
\sup_x\|\psi_x\|_r
\le1+[b(1-q)]^{-1/2}\|Z\|_r=U_r.
$$

从 Minkowski 得

$$
\|(H_h\psi)_x\|_{2p}\le L_hU_{2p},\qquad
\|(H_k\psi)_y\|_{2p}\le L_kU_{2p}.
$$

对 (S7) 中的双和使用 Hölder 和 Minkowski，无需假设两个源附近的 Gaussian 或自旋独立：

$$
\begin{aligned}
\|\psi^TH_hCH_k\psi\|_p
&\le\sum_{x\in V_h,y\in V_k}|C_{xy}|
\|(H_h\psi)_x(H_k\psi)_y\|_p\\
&\le L_hL_k U_{2p}^2 nR_D.
\end{aligned}
$$

加上确定性的 $T/2$，正好得到 (S2)。$U_{2p}$ 的平方来自两个场因子；trace 项的系数仍为 $1/2$。该估计只要求固定 $p\ge1$，不要求关于 $p\to\infty$ 一致，也不主张 Gaussian 插入存在配置上的确定性上界。

## 6. 固定物理间隙下的格距结论

对两个紧物理源取严格正的分离间隙。若 profile 间隙为 $\delta_0$，可选择任意固定 $0<\delta<\delta_0$，在计入有限长度边端点后，对充分小的 $a$ 有 $D_a\ge\delta/a$。等价地也可保留 $D_a\ge\delta_0/a-O(1)$，其差只改变常数。

在 $|V_h|+|V_k|=O(a^{-3})$ 且 $L_h,L_k$ 至多按 $a^{-1}$ 的固定幂增长时，(S1) 与 (S2) 都被有限幂因子乘以

$$
q^{\delta/a}
=\exp\!\left[-\frac{\delta|\log q|}{a}\right]
$$

所控制。因此 $\epsilon$ 及每个固定 $p\ge1$ 的 $\|Q_{hk}\|_p$ 都是 $O(a^N)$，对每个固定 $N>0$ 成立。固定 $b>6\beta_c$ 至关重要；本证明没有让辅助参数随格距靠近正定性边界。

对固定 Schwartz 测试函数，格点绝对 Riemann 和满足 $a^3\sum_x|f(ax)|\le C_f$。原题的幂归一化因此给出确定性界

$$
|\Phi_a(f)|\le C_f a^{-\Delta}.
$$

固定个数的这类 smears 的乘积，以及在基准态作固定中心化后的表达式，至多有固定幂增长。故 (S17) 对这些实际物理观测量仍是任意次幂可忽略的误差。这不需要先证明临界标量矩的一致有界性。

上述结论只针对源之间保持正物理间隙的情况。它没有处理重叠源，也没有否定先前三点链中非零辅助二阶接触的精确反例。

## 7. 对反射证书的正确用途与限制

当 $k=\theta h$，物理量 $\operatorname{Cov}_{\rm spin}(S_h,S_k)$ 由真实正半自旋函数的反射正性给出非负范数。辅助表达式只是通过 (S9) 与它精确对应，再由分离界控制其中的接触差额。

虽然 $H_h$ 有限支持，$\psi=C\phi$ 仍具有逆核尾部，所以 $Q_h$ 作为 $\phi$ 的函数通常越过反射平面。不能直接把它称为正半可测量并套用原始格点 OS 不等式。$Q_{hk}$ 的分离 $L^p$ 小性也不会使一阶 $Q_h$ 自动获得正半支持。

指数局部的 $C$ 是人为引入的严格正定 Gaussian 逆核。它不等于临界自旋两点函数；本复核的全部界都不提供 $\operatorname{Cov}(S_h,S_k)$ 的所需极限上界，更不提供 packet 对应力源的非零 $s^3$ 响应。应力混合、Ward 规范和原题全极限仍是另外的实质任务。

## 核验状态

已于 2026-10-07 全文复读作者最终加强稿。局部倾斜及基准 $P^0$ 中心化、式 (6)–(10) 的非对易 Gaussian 收缩与条件 tower、式 (14)–(15) 的较小支撑体积、式 (18) 的物理协方差误差和式 (19) 的 $U_{2p}^2$ 及 $1/2$ 系数均与上述独立推导完全一致。无限体积中只需要有限收缩及已有联合构造，固定物理间隙下的超代数结论正确。

**本稿范围内复核通过，没有尚待修正的问题；复核到此冻结。** 无需为这些一般恒等式增加与既有精确 Wick 脚本同构的镜像测试。该结论不涉及尚未证明的实际反射范数上界或非零局部响应。
