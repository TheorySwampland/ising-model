# 双电流交叉路线：精确非高斯判据、条件二阶矩估计与比较缺口

2026-10-07。状态：精确恒等式、两个条件概率命题及一个有限图比较反例已逐步推导；未证明固定 Z³ 最近邻临界 Ising 的宏观非高斯下界。独立检索只使用原论文。其他 unit 的记录仅作平等、只读的线索。

## 1. 本轮得到什么

**第五批接续。** [single-current-occupancy.md](single-current-occupancy.md) 已在真实单 current 中证明删域命中下界及物理删边响应下界，并给由完整真实源簇删域得到的交叉证书。它另以树枝排除一般图的单簇／增强簇统一占据比较。这里的真实宏观概率和 H 仍未证明；新的可攻目标是同一有限外盒取样下的宏观平均删域作用，不是把增强概率比较倒置。

这条路线直接研究四点连通函数，不先构造应力张量。

1. 四个非负宏观测试函数的混合四阶累积量，精确等于两个 smeared 二点函数之积乘一个**真实双电流交叉概率的加权平均**。因此所需下界可以在测试函数层提出，无须预先假设点态标度收敛。
2. 若额外有全尺度两侧二点幂律 G(x)≈|x|⁻²Δ，且 1/2<Δ<3/4，则现成的 one-visit 恒等式和 two-visit 上界，确实给出两个“有源电流加无源电流”簇的宏观交叉概率常数下界。但该事件比四点累积量的真实事件大，比较方向不能反用。
3. 若另能给出**单个有源电流簇在中央区的占据一阶矩下界**，同一个二阶矩估计就会真正产生宏观非高斯下界。第 7 节把这个尚未证明的输入写成独立于四点累积量的具体命题。
4. 新近原论文已证明三维最近邻临界 bubble 发散；它不是四点非高斯性的反向判据。它与紧性结合产生的实际指数障碍 Δ≤3/4，另见 [exponent-obstruction.md](exponent-obstruction.md)。

在已核验的 2025 年版本 [P] 引言脚注 4 中，三维最近邻 Ising 的 non-triviality 仍被明确列为未解。不能把 d<4 的路径维数启发式、可调 φ⁴ 模型的构造或 numerical bootstrap 当作本题定理。

## 2. 有限图定义与 switching 的精确含义

先在有限图 Λ=(V,E)、零场、非负边耦合 K_e 下工作。每条无向边只计一次。对 n∈N₀^E，定义

\[
w(n)=\prod_{e\in E}\frac{K_e^{n_e}}{n_e!},\qquad
\partial n=\{x:\sum_{e\ni x}n_e\text{ 为奇数}\},
\]

\[
Z_A=\sum_{\partial n=A}w(n),\qquad
\mathbb P^A(n)=Z_A^{-1}w(n)1_{\{\partial n=A\}}.
\tag{1}
\]

P^{A,B} 表示两个独立电流，C_n(x) 为支持 {e:n_e>0} 中 x 的连通簇。不同点之间 G_{xy}=〈σ_xσ_y〉=Z_{xy}/Z_∅>0；若图不连通，只在这些分母为正时使用比值公式。

对不同 a,b,c,d，写

\[
U_4(a,b,c,d)=\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle
-G_{ab}G_{cd}-G_{ac}G_{bd}-G_{ad}G_{bc}.
\tag{2}
\]

switching lemma 的四点结论为

\[
\boxed{
-U_4(a,b,c,d)=2G_{ab}G_{cd}\,
q_{ab\mid cd},\quad
q_{ab\mid cd}:=\mathbb P^{ab,cd}
 [a\leftrightarrow c\text{ in }n_1+n_2].}
\tag{3}
\]

来源：[P] Proposition 4.8 / (4.17)，以及 [ADC] 的同一 switching 表示。特别有 U₄≤0，但单凭严格有限图 U₄<0 不会给出标度极限中的严格负量。

本稿始终区分三类对象：

- **真实事件**：两个电流 n₁∼P^{ab}、n₂∼P^{cd} 的总支持中 a↔c。这是 (3) 的事件。
- **单簇相交**：C_{n₁}(a)∩C_{n₂}(c)≠∅。它蕴含真实事件，可用于下界；反向一般不成立，因为总支持还可以交替经过其他簇。
- **增强簇相交**：再独立加入 n₃,n₄∼P^∅，考察 C_{n₁+n₃}(a)∩C_{n₂+n₄}(c)≠∅。文献提供的比较为

\[
\boxed{q_{ab\mid cd}\leq
q^{\rm aug}_{ab\mid cd}:=
\mathbb P^{ab,cd,\emptyset,\emptyset}
[C_{n_1+n_3}(a)\cap C_{n_2+n_4}(c)\neq\varnothing].}
\tag{4}
\]

式 (4) 是 [P] (4.18) / [ADC] Corollary A.2 的结论；并非在同一配置下显然的事件包含。该概率比较的方向尤其不能倒置。

### 2.1 无限体积的安全顺序

所有恒等式先用于包含固定有限测试支撑的自由盒，再让盒趋于 Z³。对每个固定四元组，(3) 右侧的概率可定义为有限盒概率的极限，因为它等于左侧相关函数比值，且分母极限为正。本稿不把一般弱收敛直接当成无限范围连通事件概率的连续性。

无限体积 current 表示另有 [ADCS] 的专门构造，并在 [P] 第 4 节使用。下面的有限支撑求和和条件估计也可全在有限盒证明，再按“先固定宏观尺度 R、后让外盒趋于无穷”的顺序取极限，因而不需要额外声称某个连接路径的长度已被一致控制。

## 3. 直接适配题面的加权概率判据

固定非零 f_i∈C_c^∞(R³)、f_i≥0（i=1,2,3,4），支撑两两分离。令

\[
s_a=c a^{3-\Delta},\qquad
C_{ij,a}=s_a^2\sum_{x,y}f_i(ax)f_j(ay)G(x-y),
\tag{5}
\]

\[
K_a=s_a^4\sum_{x_1,x_2,x_3,x_4}
 \prod_{i=1}^4f_i(ax_i)\,U_4(x_1,x_2,x_3,x_4).
\tag{6}
\]

定义源对概率分布

\[
\pi_{ij,a}(x,y)=
\frac{f_i(ax)f_j(ay)G(x-y)}
{\sum_{u,v}f_i(au)f_j(av)G(u-v)}.
\tag{7}
\]

在 π₁₂,a⊗π₃₄,a 下取源点，并求真实双电流交叉概率的平均，记作

\[
\overline q_a=\sum_{x_1,x_2,x_3,x_4}
 \pi_{12,a}(x_1,x_2)\pi_{34,a}(x_3,x_4)
 q_{x_1x_2\mid x_3x_4}.
\tag{8}
\]

将 (3) 逐项代入即得无误差公式

\[
\boxed{-K_a=2C_{12,a}C_{34,a}\overline q_a.}
\tag{9}
\]

**条件非高斯判据。** 若在待研究的标度族或子序列中

\[
C_{12,a}\longrightarrow c_{12}>0,\quad
C_{34,a}\longrightarrow c_{34}>0,\quad
\liminf_{a\downarrow0}\overline q_a>0,
\tag{10}
\]

且所涉及的二阶、四阶 smeared moments 收敛，则极限有非零四阶累积量。

实际还能直接产生一个**非负测试函数**的见证。取 f=f₁+f₂+f₃+f₄。零场 Lebowitz 符号对所有四个格点标签成立；重复标签可用 σ_x²=1 单独核验。因此展开 κ₄(Φ_a(f)) 的每一项都非正，其中恰含四种 f_i 各一次的 24 项都是 K_a。于是

\[
-\kappa_4(\Phi_a(f))\geq24(-K_a)
=48C_{12,a}C_{34,a}\overline q_a.
\tag{11}
\]

若 (10) 成立并可传递该 f 的四阶矩，则极限 Φ(f) 不是 Gaussian。这里不需要把某个 signed 分布核重新极化成见证。

式 (10) 中真正未知的是宏观平均交叉概率下界。称 (9) 为精确判据，不等于已证明它的第三个输入；本节的益处是把所需事件和源点取样测度固定下来，避免额外要求每个四元组都满足一致点态下界。

## 4. 已有严格下界为何不足

### 4.1 部分源单调性给出的 star 下界

设 C=C_{n₁+n₂}(a)，这里 (n₁,n₂)∼P^{ab,∅}。[ADC] Lemma A.1 的删簇恒等式给出

\[
1-q_{ab\mid cd}
=\mathbb E^{ab,\emptyset}\!\left[
 1_{\{c,d\notin C\}}\frac{G^{\Lambda\setminus C}_{cd}}{G^\Lambda_{cd}}
\right].
\tag{12}
\]

由 Griffiths 单调性，删点后的二点函数不增，故

\[
q_{ab\mid cd}\geq
\mathbb P^{ab,\emptyset}[C\cap\{c,d\}\neq\varnothing]
\geq\frac{G_{ac}G_{cb}}{G_{ab}}.
\tag{13}
\]

最后一步用 [ADC] (A.10) 的 exact one-visit 公式。因此

\[
-U_4(a,b,c,d)\geq2G_{ac}G_{bc}G_{cd}.
\tag{14}
\]

任意重标记都成立，即可让四个点中的任一个作为 star 中心。这与只读 unit 3.3.4 的 `even-fusion.md` 所记录下界一致；此处已回到原始 Lemma A.1 / (A.10) 独立核对，而非借其地位作依据。

若四点所有距离均为 R 量级，并假设 G≈R⁻²Δ，则 (14) 的量级为 R⁻⁶Δ，而 Wick 部分为 R⁻⁴Δ。相对下界仅为 R⁻²Δ→0。对四个固定宏观测试函数求和后，同样只留下趋零的 R⁻²Δ 下界。因此有限尺度严格负四点函数不自动升级成宏观非高斯性。

### 4.2 奇偶分解与有限能量

对两个独立 current，条件于它们的逐边奇偶支撑 η₁、η₂ 后，各边 multiplicity 独立。若某条边至少一份 current 为奇数，该边必在总支持中；若两份都为偶数，

\[
\mathbb P[n_{1,e}=n_{2,e}=0\mid\eta_1,\eta_2]
=\cosh(K_e)^{-2}.
\tag{15}
\]

所以可以精确耦合为

\[
\operatorname{supp}(n_1+n_2)
=\eta_1\cup\eta_2\cup\omega,
\quad
\omega\sim\bigotimes_e\operatorname{Bernoulli}(\tanh^2K_e),
\tag{16}
\]

其中 ω 与奇偶支撑独立。对任意连接两源簇的确定路径 γ，因而有 q≥∏_{e∈γ}tanh²K_e。

这是真下界，但对于固定有限耦合、长为 cR 的指定路径，所得证书按 R 指数衰减。它不能给 (10) 的常数下界。若希望求和大量路径，必须处理它们的重叠及 source-conditioned 权重，不能直接用路径条数乘单路径概率。

同样，删除其他边得到的薄图下界或最近邻 microscopic pair 的严格 Wick 缺口，只保证该微观配置的严格性，未控制宏观四盒的交叉概率。3.3.4 的只读近对和矩形例子说明这一风险，本稿不移用其未独立复核的后续推论。

## 5. 可以真正证明的增强簇二阶矩估计

这一节是条件命题；假设比题面目前已得到的东西强，不能用 variance-normalized 子序列场替代。下文也给出从原题所需的全族 smeared 二点数据到该假设的具体桥梁，避免把它误认成独立已知的格点幂律。

### 5.1 精确访问公式

记

\[
A_{ab}(u)=\mathbb P^{ab,\emptyset}[u\in C_{n_1+n_3}(a)].
\]

由 switching，[ADC] Proposition A.3 / (A.10)–(A.11) 给出

\[
A_{ab}(u)=\frac{G_{au}G_{ub}}{G_{ab}},
\tag{17}
\]

\[
\begin{aligned}
A_{ab}(u,v)&:=\mathbb P^{ab,\emptyset}[u,v\in C_{n_1+n_3}(a)]\\
&\leq\frac{G_{au}G_{uv}G_{vb}+G_{av}G_{vu}G_{ub}}{G_{ab}}.
\end{aligned}
\tag{18}
\]

这两个命题在任意有限零场铁磁图成立，不含 d=4 前提。它们对二维/三维的适用性与 [ADC] 主定理仅在四维成立的范围要分开。

### 5.2 明确的幂律和几何假设

假定某一平移不变临界无限体积态满足

\[
c_0(1+|x|_\infty)^{-2\Delta}
\leq G(x)\leq C_0(1+|x|_\infty)^{-2\Delta}
\quad\text{对所有 }x\in\mathbb Z^3,
\tag{PL}
\]

其中 1/2<Δ≤3/4。固定互异的宏观点 z₁,…,z₄；格点 a_R,b_R,c_R,d_R 与 Rz_i 的距离有界。再选一个固定正体积小立方体 D，其闭包与四个 z_i 距离均为正，令 D_R=RD∩Z³。常数可依赖这些固定几何数据、c₀、C₀、Δ，但不依赖 R。

**(PL) 是全尺度两侧上、下界。** 本轮指数障碍仅从全族紧性推出一个点态上界。若再有原题所需的非零远隔二点极限，则可以补出下界，完整论证如下。

**MMS 转移引理。** 在固定最近邻临界态下，设第 3 节同一固定 c、Δ 的全族紧性成立，且有固定非零 f,g∈C_c^∞、f,g≥0，满足 dist∞(supp f,supp g)≥3 及

\[
\liminf_{a\downarrow0}\mathbb E[\Phi_a(f)\Phi_a(g)]>0.
\tag{PL-a}
\]

则 (PL) 成立。上界已在 [exponent-obstruction.md](exponent-obstruction.md) 证明。对下界，给定 |x|∞=R，取 a=1/R。只要 f(u/R)g(v/R)>0，就有 |u−v|∞≥3R；MMS2 给 G(u−v)≤G(x)。因此

\[
\begin{aligned}
\mathbb E[\Phi_{1/R}(f)\Phi_{1/R}(g)]
&\leq c^2R^{2\Delta-6}G(x)
 \Big(\sum_u f(u/R)\Big)\Big(\sum_v g(v/R)\Big)\\
&\leq C_{f,g,c}R^{2\Delta}G(x).
\end{aligned}
\tag{PL-b}
\]

由 (PL-a)，得到 G(x)≥c′R⁻²Δ。有限个小距离用 G(x)>0 调整常数，得 (PL)。∎

原题若已完成全族二阶矩收敛且远隔 S₂(x,y)=|x−y|⁻²Δ，则任意这样的正 f,g 都满足 (PL-a)，故以上引理适用。该论证不声称目前已建立这些极限，也不把一个任意稀疏子序列的下界插值成全尺度下界。其价值是：在未来完成标量二点部分后，本节 (PL) 不必再作为新的点态猜测。

对每个固定 R，可先把所有源点和 D_R 放入足够大的自由盒。有限盒二点函数趋于无限体积 G；涉及下界的格点对在固定 R 时只有有限个，故可使它们同时至少为 G 的一半。上界则直接用铁磁单调性。下面因此可在有限盒中以统一常数证明，再取外盒极限。

### 5.3 一阶矩与二阶矩

在 P^{ab,cd,∅,∅} 下定义交集体积

\[
I_R=\sum_{u\in D_R}
1_{\{u\in C_{n_1+n_3}(a)\}}
1_{\{u\in C_{n_2+n_4}(c)\}}.
\tag{19}
\]

两个簇独立，且 D_R 中的点到每个源点均距 R 量级。(17) 和 (PL) 给出

\[
c_1R^{-2\Delta}\leq A_{ab}(u),A_{cd}(u)
\leq C_1R^{-2\Delta}.
\tag{20}
\]

因为 |D_R|≈R³，

\[
\boxed{\mathbb E I_R\asymp R^{3-4\Delta}.}
\tag{21}
\]

对 u,v∈D_R，(18) 给出

\[
A_{ab}(u,v)\leq C_2 R^{-2\Delta}G(u-v),
\quad
A_{cd}(u,v)\leq C_2 R^{-2\Delta}G(u-v).
\tag{22}
\]

因此，包括 u=v 的对角项在内，

\[
\begin{aligned}
\mathbb E I_R^2
&=\sum_{u,v\in D_R}A_{ab}(u,v)A_{cd}(u,v)\\
&\leq C_3R^{-4\Delta}\sum_{u,v\in D_R}G(u-v)^2\\
&\leq C_4R^{3-4\Delta}B_{C_5R},
\end{aligned}
\tag{23}
\]

其中 B_L=Σ_{|x|∞≤L}G(x)²。

由 Cauchy–Schwarz / Paley–Zygmund，

\[
\mathbb P[I_R>0]\geq
\frac{(\mathbb E I_R)^2}{\mathbb E I_R^2}
\geq c_2\frac{R^{3-4\Delta}}{B_{C_5R}}.
\tag{24}
\]

若 1/2<Δ<3/4，(PL) 的上界给 B_{C₅R}≤C R^{3−4Δ}，故

\[
\boxed{\mathbb P[I_R>0]\geq c_3>0.}
\tag{25}
\]

精确地说，对每个 R，(25) 在所有充分大的外盒上以同一个 c₃ 成立；因此对外盒概率的 liminf 也成立。这里不先宣称增强簇无限连通事件的概率已由弱收敛自动识别。

在 Δ=3/4 端点，同一论证仅给 c/log(2+R)，没有得到正的统一下界。此处端点损失不是漏计对角项：它来自二阶矩中的全尺度 bubble。

### 5.4 这个正结果的精确局限

(25) 是增强簇事件的真条件下界，但 (4) 的方向是 q_true≤q_aug。由 q_aug≥c 推不出 q_true≥c′。文献在四维以增强簇交集及其重复访问控制来证明真实四点函数的**上界**，不提供本题所需的反向下界。

启发式“bubble 发散，所以路径必以非消失概率相交”遗漏了两个独立问题：访问量的一阶矩必须有可控的条件二阶矩；即使对某个增强表示做到了，仍须返回 (3) 的真实事件。

## 6. 反向常数比较的精确长桥反例

取一棵树，包含两条叶边 a-b、c-d，并以 m 条耦合均为 K>0 的边组成的路径连接 a 与 c。所有其余边仅为上述两条叶边。叶边耦合可取任意正值。

树上每个 current 的逐边奇偶性由其源集合唯一决定。在桥上，P^{ab}、P^{cd}、P^∅ 的 current 全都为偶数，且各桥边 multiplicity 独立。单个 even-Poisson current 的零概率为 sech K，故两份之和的支持开率为

\[
q=1-\operatorname{sech}^2K=\tanh^2K\in(0,1).
\tag{26}
\]

真实事件恰好要求 m 条桥边在 n₁+n₂ 中全部开，因而

\[
q^{\rm true}_m=q^m.
\tag{27}
\]

在增强事件中，左簇使用 (n₁,n₃)，右簇使用 (n₂,n₄)，它们独立。令 L、R′ 为左右两端连续开边的截断几何长度。相交当且仅当 L+R′≥m。于是

\[
\begin{aligned}
q^{\rm aug}_m
&=\sum_{\ell=0}^{m-1}(1-q)q^\ell q^{m-\ell}+q^m\\
&=q^m[1+m(1-q)].
\end{aligned}
\tag{28}
\]

故

\[
\frac{q^{\rm aug}_m}{q^{\rm true}_m}=1+m(1-q)\longrightarrow\infty.
\tag{29}
\]

不存在适用于所有有限铁磁图、固定 K 的图无关常数 C，使 q_aug≤Cq_true。此反例连有界度树已经足够；它也可作为 Z³ 的薄最近邻子图嵌入。

**反例的边界。** 固定 q 时，两种概率都趋于零。因此它只否定统一乘法常数比较，未否定所有非线性比较（例如某个 q_true≥F(q_aug)>0），更未否定完整 Z³ 临界几何所特有的逆向估计。本轮检索没有得到可用于固定三维最近邻模型、足以从 (25) 返回真实概率的这种估计；仍可将其作为后续探索方向。

复核记录：`ward_bridge` 代理在未依赖本稿成文的情况下独立重算了 even-Poisson、截断几何求和及 m=1 的 2q−q² 检查，结论一致。该反例不需要数值实验。

## 7. 从真正单簇占据下界到非高斯性的条件命题

下面指出一个比“直接假设四点非高斯”更几何化、可继续攻克的输入。仍在第 5 节的 (PL) 与四盒几何下，定义

\[
h_{ab}(u)=\mathbb P^{ab}[u\in C_{n_1}(a)],\qquad
h_{cd}(u)=\mathbb P^{cd}[u\in C_{n_2}(c)],
\tag{30}
\]

\[
J_R=\sum_{u\in D_R}
 1_{\{u\in C_{n_1}(a)\}}1_{\{u\in C_{n_2}(c)\}}.
\tag{31}
\]

**待证输入 H。** 在充分大的外盒中（先固定 R），有与 R 无关的 c_H>0，使

\[
\boxed{\mathbb E J_R=
\sum_{u\in D_R}h_{ab}(u)h_{cd}(u)
\geq c_H R^{3-4\Delta}.}
\tag{H}
\]

一个更强但容易表述的充分条件，是在中央区同时有

\[
h_{ab}(u)\geq\kappa\frac{G_{au}G_{ub}}{G_{ab}},\qquad
h_{cd}(u)\geq\kappa\frac{G_{cu}G_{ud}}{G_{cd}},
\tag{32}
\]

其中 κ>0 对尺度一致。本稿没有证明 (H) 或 (32)。加入无源电流的自然耦合只给 h_{ab}(u)≤A_{ab}(u)，方向相反。

**条件定理。** 若 1/2<Δ<3/4，且 (PL)、(H) 成立，则真实交叉概率有统一正下界。

证明：在同一个四电流空间耦合 J_R 与 I_R，逐配置有 0≤J_R≤I_R。于是 (23) 给

\[
\mathbb E J_R^2\leq\mathbb E I_R^2
\leq C R^{6-8\Delta}.
\tag{33}
\]

(H) 和 Cauchy–Schwarz 给 P(J_R>0)≥c_H²/C。而 J_R>0 意味着 n₁ 的源簇与 n₂ 的源簇实际相交，必使 a↔c 于 n₁+n₂。因此

\[
\boxed{q_{ab\mid cd}\geq\mathbb P[J_R>0]\geq c_H^2/C>0.}
\tag{34}
\]

外盒极限不改变这个统一下界。若源点在四个固定宏观小盒内的几何常数一致，(34) 可带入第 3 节的加权判据。∎

该命题说明准确的投入方向：控制**不额外加无源 current**的 source cluster 如何填充宏观中央区，而不是继续积累增强簇的上界或一阶 bubble 信息。

(H) 是充分条件，并非非高斯性的必要条件，也未被本稿证明符合真实单簇的占据维数。若单 current 簇明显稀于增强簇，强行要求其具有 (21) 的同阶一阶矩可能投入错误。那时应寻找同时贴合单簇一阶、二阶访问的估计，而不是把本节的充分条件当作已经得到证据支持的几何猜想。

独立复核记录：ward_bridge 另行逐式核对了 §5 的源端幂次、包含 u=v 的二阶矩、有限外盒顺序、端点 log 损失，以及本节 J≤I、J>0 蕴含真实事件的方向；也复核了 MMS 转移引理 (PL-b)。数学结论一致，已按其建议明确 (25) 的外盒 liminf 含义。

若改用确定选择的奇边 backbone，其两条骨架相交也足以触发真实事件。但 [P] Definition 4.5、(4.15) 的删边分解与 Proposition 4.6 / (4.16) 目前提供的是链式访问上界。路径走过后留下的域会改变后续关联，不能把随机游走 Green 函数的乘积公式当成 backbone 访问概率的下界。必须另证明相应占据量不因路径删除而过小。

## 8. bubble 发散为什么不能单独反推非高斯

### 8.1 已有定理的方向

[P] Appendix C 的 Theorem C.2 假设 Griffiths–Simon 单点分布、平移不变且反射正的铁磁相互作用、适当有限的 fractional correlation length，以及临界 B(β_c)<∞，证明相应重整化四点耦合 g_σ(β)→0。它不是“B=∞ 则 g 保持正”的等价定理。

[DCP] Theorem 1.8 已经证明最近邻 d=3、4 的临界 B=∞。与此同时，[ADC] 在 d=4 证明自然临界 Ising 标度极限 Gaussian。两篇已核验原论文直接给出：在最近邻 Ising 家族中，**临界 bubble 发散与 Gaussian 标度极限可以共存**。这否定了不带维数/额外结构的简单反向命题；它没有决定 d=3 的答案。

### 8.2 同为三维的抽象 Gaussian 相容例

对任意 Δ∈(1/2,3/4]，取中心 Gaussian 广义随机场，协方差

\[
C_\Delta(x-y)=|x-y|^{-2\Delta}.
\tag{35}
\]

以下直接计算说明：二点幂律、平面反射正性、常用铁磁矩不等式的极限形式与 IR bubble 发散，这几项本身不排除 Gaussian。

1. **正定与随机分布存在。** 对 0<Δ<3/2，Riesz 核 Fourier 变换为正常数乘 |k|^{2Δ−3}。它在 Schwartz 空间给出连续正协方差，故可用 Fourier Gaussian 噪声构造中心 tempered Gaussian 场。
2. **平面反射正性。** 令 γ=(3−2Δ)/2∈[3/4,1)。对 s>0，直接代换 t=su 给出

\[
s^{-\gamma}=
\frac{\sin(\pi\gamma)}{\pi}
\int_0^\infty\frac{t^{-\gamma}}{s+t}\,dt.
\tag{36}
\]

因此 Fourier 协方差是非负权的 massive free covariances (|k|²+t)⁻¹ 的叠加。每一质量对半空间反射的二点形式非负，积分后仍非负；Gaussian Wick 构造把它提升到多项式的反射正性。所有陈述都在适当测试函数积分下理解。
3. **GHS/Lebowitz 无严格缺口。** 对非负测试函数，核为正，Gaussian Wick 展开满足相应 GKS 正号。四阶连通函数恒为零，故 Lebowitz 恰取等号；用非负外场倾斜 Gaussian 分布后，三阶连通函数仍为零，GHS 也容许此情形。
4. **IR bubble 发散。** 加上 |x|≥1 的下截断以避开 UV 问题，

\[
\int_{1\leq|x|\leq R} C_\Delta(x)^2\,dx
=4\pi\int_1^R r^{2-4\Delta}\,dr
=\begin{cases}
\dfrac{4\pi}{3-4\Delta}(R^{3-4\Delta}-1),&\Delta<3/4,\\
4\pi\log R,&\Delta=3/4.
\end{cases}
\tag{37}
\]

这些例子也有由 Riesz 二点核及 Wick 乘积给出的分离点共形协变；其所有高于二阶的连通函数均为零。这里并未声称它们是固定最近邻 Ising 的标度极限；它们只显示上述抽象输入不够。要排除它们，必须真正使用固定短程格点模型的额外结构，例如第 7 节的占据下界，或前几批建立的有限反射范数 stress/Ward 条件。

另一个不可混淆的严格现象是 [P] Theorem 1.9 / Corollary 1.11：在 1≤d≤3、J_{xy}=C₀|x−y|₁^{-3d/2} 的长程模型上，任何临界标度子序列极限均为 Gaussian。这类 J 在 d=3 是 |x−y|^{-9/2}，不是本题最近邻耦合。本文没有从该结果额外推断其精确 Riesz 振幅、所有尺度的唯一极限或 bubble 发散速率。

同文较一般的 Theorem 7.1 仍要求 (7.1) 的逐点双侧长程尾 J₀x≈|x|^{-d-d/2}。不能只因 NN3 的某候选指数等于 Δ=3/4，就套用该定理把端点宣判为 Gaussian。

### 8.3 两个常见无效替换

若 I 为交集大小，恒有

\[
\mathbb P[I>0]=\frac{\mathbb EI}{\mathbb E[I\mid I>0]}.
\tag{38}
\]

只知道 EI 增长，没有分母上界，不能反推正概率。即使借 (23) 修复了这个问题，也仍需检查究竟是哪一种 current 事件。

此外，四点比值的严格范围 1/3≤S₄/Wick₄≤1 允许端点 1；[RSDZ] 使用 bootstrap 数据提取的远离 1 的数值结果不能替代固定格点模型的 uniform ε 下界。GHS 的非正号同样允许趋于零。

## 9. 最新来源的适用表与失败记录

| 原始来源 | 此稿已核验且可用的结论 | 不能移用的部分 |
|---|---|---|
| [DCP], arXiv:2404.05700v2 (2025-01-10) | 最近邻 d=3 临界 B=∞；Remark 1.9 的 B_{16R}²≥c log R；MMS；Theorem 1.3 的二点下界 | η≤1/2 的 Theorem 1.5 以 η 存在为前提；不是三维四点非高斯下界 |
| [ADC], arXiv:1912.07973v4 (2021-06-17) | Appendix A 的删簇恒等式、部分源单调性、exact one-visit / two-visit 上界，有限图适用 | 主 Gaussian 标度定理在 d=4，不能移到 d=3；不能逆转增强事件比较 |
| [P], arXiv:2309.05797v2 (2025-04-30) | 第 4 节精确 current 结构；Appendix C 的 finite bubble 充分条件；清楚列出 d=3 NN open | effective dimension 条件、长程幂尾假设不是 NN3；finite bubble 定理没有反向结论 |
| [AIII], arXiv:2509.02850v3 (2025-09-18) | 已核验第 1–4 节的模型与 current 结构、作者说明的 frustration/反射扩展范围 | 引言对 d<4 的概述不能当作固定 NN3 非高斯定理；第 3 节已陈列定理是 sharp phase transition 等性质 |
| [RSDZ], arXiv:1612.02436v4 (2017-08-10) | 明确区分 bootstrap 提取的四点比值和 Lebowitz/Aizenman 严格范围 | 数值比值不提供本题概率下界 |

本轮检索曾进一步查找“η<1/2、bubble 发散、三维非平凡性”的已证明反向定理，未找到假设覆盖固定 NN3、足以填补 (H) 或 (10) 的结果。这个检索结论不构成不存在此类方法的定理。

重要排版审计：root 发现 [ADC] 某高阶 Gaussian 差界的 raw S_{2n−4} 版本对重复标签不成立。本轮在 [P] Proposition 4.7 及 Aizenman 2022 原作者综述 (7.1) 中读到的对应余项是 **Wick_{2n−4}[S₂]**。本稿只使用明确核验的四点恒等式和访问公式，没有使用有疑点的 raw 高阶余项。

只读对照记录：读取 unit 3.3.4 在 ref `2e03ca7e7f7ab749a17666d82161699d30f65c93` 的 README 与 `work/even-fusion.md`，将其相关下界返回 [ADC] 原文独立检查；未把 variance-normalized 子序列场、law→moments 或其他未在本稿复核的结果当作 (PL) 的证明。未修改其他 unit。

## 10. 可接续的下一批任务

- **优先实际估计**：在完整 Z³ 最近邻临界几何中研究 (H)，或在四盒加权平均层证明足以从 q_aug 返回 q_true 的非线性比较。应先检查删簇/删路径引入的关联损失，不能用一般 FKG 假设代替 current 的部分单调性。
- **分开两项未证输入**：全族固定幂标量二点极限与单簇占据/无源增强比较是两个缺口。前者一旦成立，§5.2 的 MMS 转移引理会严格给出 (PL)；后者仍须单独证明，不能由二点极限自动推出。
- **端点专门处理**：Δ=3/4 时，(24) 的 log 损失需要新的输入；低于端点的二阶矩结论不能连续地读成端点常数下界。
- **保留 stress/Ward 路线**：本路线的未知量是真实 source-cluster 几何；前几批条件证书的未知量是混合反射 Gram 连续性、有限范数及非零 Ward 配对。两条路线的假设不同，适合独立推进和交叉验证。

## 11. 一手来源与版本

**[DCP]** Hugo Duminil-Copin, Romain Panis, *New lower bounds for the (near) critical Ising and φ⁴ models’ two-point functions*. [版本页](https://arxiv.org/abs/2404.05700v2)，[完整 HTML v2](https://arxiv.org/html/2404.05700v2)，[PDF v2](https://arxiv.org/pdf/2404.05700v2)。v2 为 2025-01-10。已读 Theorems 1.2、1.3、1.5、1.8，Remark 1.9 及相应证明；本稿核心使用 Theorem 1.8。HTML 的 Remark 定量式为 (1.42)，PDF v2 对应式为 (1.41)，故正文以定理名定位。

**[ADC]** Michael Aizenman, Hugo Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and φ⁴₄ models*. [arXiv v4](https://arxiv.org/abs/1912.07973v4)，[PDF](https://arxiv.org/pdf/1912.07973)，[Annals 正式页面](https://annals.math.princeton.edu/2021/194-1/p03)。Annals of Mathematics 194 (2021), 163–235。逐式读取 Appendix A，尤其 (A.1)、(A.4)、(A.10)、(A.11)。

**[P]** Romain Panis, *Triviality of the scaling limits of critical Ising and φ⁴ models with effective dimension at least four*. [arXiv v2](https://arxiv.org/abs/2309.05797v2)，[HTML v2](https://arxiv.org/html/2309.05797v2)。v2 2025-04-30。已核验引言脚注 4、A1–A5、Theorem 1.9 / Corollary 1.11、第 4 节、Appendix C；没有把长程条件改写为最近邻条件。

**[ADCS]** Michael Aizenman, Hugo Duminil-Copin, Vladas Sidoravicius, *Random currents and continuity of Ising model’s spontaneous magnetization*, Communications in Mathematical Physics 334 (2015), 719–742。[正式 DOI 页面](https://doi.org/10.1007/s00220-014-2093-y)。本稿只用其无限体积 current 构造在 [P] 中的明确引述作背景，核心证明采用有限盒顺序，不依赖未逐条重证的无限事件连续性。

**[AIII]** Michael Aizenman, *Geometric analysis of Ising models, part III*. [arXiv v3](https://arxiv.org/abs/2509.02850v3)，[HTML v3](https://arxiv.org/html/2509.02850v3)。v3 2025-09-18。核验范围见第 9 节；不以引言概述填补一个没有写出的三维格点定理。

**[A22]** Michael Aizenman, *A geometric perspective on the scaling limits of critical Ising and φ⁴_d models*. [arXiv v3](https://arxiv.org/abs/2112.04248v3)，[PDF](https://arxiv.org/pdf/2112.04248)。v3 2022-10-03。核验 Proposition 7.2 / (7.1) 的 Wick 余项、交集计数的条件期望比值；该综述不是本稿关于固定 NN3 的新定理来源。

**[RSDZ]** Slava Rychkov, David Simmons-Duffin, Bernardo Zan, *Non-gaussianity of the critical 3d Ising model*. [arXiv v4](https://arxiv.org/abs/1612.02436v4)，[HTML v4](https://arxiv.org/html/1612.02436v4)，[SciPost 正式 DOI](https://doi.org/10.21468/SciPostPhys.2.1.001)。v4 2017-08-10；SciPost Physics 2, 001 (2017)。本文的非高斯数值来自 bootstrap；严格区间仍含 Gaussian 端点。
