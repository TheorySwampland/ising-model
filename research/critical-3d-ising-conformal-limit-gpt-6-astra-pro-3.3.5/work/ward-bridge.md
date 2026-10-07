# 格点应力、Ward 余项与接触重整化

状态：2026-10-07 的独立研究批次；本文没有证明题面中的三维临界标度极限。第 2、3、4 节给出有限格点上的严格恒等式或障碍，第 5 节给出条件桥梁，未证估计逐项列明。本文先独立推导，再与其他 unit 的只读记录比较；归属核对见末节。

## 1. 目标与约定

底层概率始终是题面指定的最近邻、零场、单位耦合、自由边界无限体积极限的三维临界 Ising 态。以下有限能量论证实际上适用于任意有限 \(\beta\) 的最近邻 Gibbs 态。记

\[
b_{xy}=\sigma_x\sigma_y,\qquad
h_x=\beta\sum_{y\sim x}\sigma_y,\qquad
m_x=\tanh h_x,\quad q_x=1-m_x^2.
\]

有一致下界 \(q_x\ge v_\beta:=\operatorname{sech}^2(6\beta)>0\)。局部应力的候选标度维数为 3，因此固定程、固定幅度的格点可观测量 \(Q_{ij}(x)\) 所对应的应力涂抹为

\[
T_a(k)=\sum_{x\in\mathbb Z^3}k_{ij}(ax)Q_{ij}(x).
\]

这不是已经构造的随机分布。事实上，第 2 节说明对最近邻键线性组合，把它要求成具有正概率联合分布的紧族会失败。研究中较弱而合适的首要对象是：在指定接触重整化方案下，\(T\) 对自旋 Schwinger 函数的插入，以及随后多次源变分。

## 2. 最近邻键的严格紫外障碍

### 命题 2.1：任意键线性和的方差下界

令 \(c_e\in\mathbb R\) 有有限支撑，

\[
S=\sum_{e=\{x,y\}}c_e b_e,\qquad W=\sum_e c_e^2.
\]

则在上述 Gibbs 态中

\[
\boxed{\operatorname{Var}(S)\ge v_\beta^2W
=\operatorname{sech}^4(6\beta)\sum_e c_e^2.}
\tag{2.1}
\]

**证明。** 把格点分成偶子格 \(E\) 与奇子格 \(O\)。给定全部奇自旋后，偶自旋条件独立。写

\[
H_x=\sum_{y\sim x}c_{xy}\sigma_y\quad(x\in E),\qquad
S=\sum_{x\in E}\sigma_xH_x.
\]

于是

\[
\operatorname{Var}(S)\ge
\mathbb E\operatorname{Var}(S\mid\sigma_O)
\ge v_\beta\sum_{x\in E}\mathbb E H_x^2.
\]

再给定全部偶自旋，奇自旋也条件独立；因此

\[
\mathbb E(H_x^2\mid\sigma_E)
\ge\operatorname{Var}(H_x\mid\sigma_E)
\ge v_\beta\sum_{y\sim x}c_{xy}^2.
\]

每条无向边被恰好计数一次，结论成立。无限体积中的两次条件独立可直接由 DLR 条件分布取得，或者先在偶边长周期格/有限箱证明再取 Gibbs 极限。任意确定性中心化不改变结论。\(\square\)

仅仅方差发散不推出不紧。下面补足这一点。

### 命题 2.2：一致有界系数下的特征函数障碍

再设 \(|c_e|\le C\)，其中 \(0<C<\infty\)，记 \(B=6C\)。对

\[
0<|t|\le \frac{\pi}{2B},\qquad
\alpha=\frac{2v_\beta t^2}{\pi^2},
\]

有

\[
\boxed{
\left|\mathbb E e^{itS}\right|
\le \exp\left\{-\frac{v_\beta}{27B^2}
\left(1-e^{-\alpha B^2}\right)W\right\}.}
\tag{2.2}
\]

**证明。** 给定奇子格，单个偶自旋的条件特征函数满足

\[
\left|\mathbb E(e^{itH_x\sigma_x}\mid\sigma_O)\right|^2
=1-q_x\sin^2(tH_x).
\]

用 \(|H_x|\le B\)、\(\sin^2u\ge4u^2/\pi^2\)（\(|u|\le\pi/2\)）可得

\[
|\mathbb E e^{itS}|
\le\mathbb E\exp\left(-\alpha\sum_{x\in E}H_x^2\right).
\tag{2.3}
\]

按 \(x\bmod3\) 把偶格点分成至多 27 类。同类不同中心的最近邻集合互不相交。记 \(w_x=\sum_{y\sim x}c_{xy}^2\)，选一类 \(I\)，使 \(\sum_{x\in I}w_x\ge W/27\)。给定偶子格后，\((H_x)_{x\in I}\) 相互独立，而且

\[
\mathbb E(H_x^2\mid\sigma_E)\ge v_\beta w_x.
\]

在 \(0\le u\le B^2\) 上，凸函数的弦界给出

\[
e^{-\alpha u}\le1-\frac{1-e^{-\alpha B^2}}{B^2}u.
\]

故 (2.3) 不大于

\[
\mathbb E\prod_{x\in I}
\left[1-\frac{1-e^{-\alpha B^2}}{B^2}v_\beta w_x\right]
\le\exp\left[-\frac{1-e^{-\alpha B^2}}{B^2}
v_\beta\frac W{27}\right].\quad\square
\]

**推论 2.3。** 设 \(S_a\) 的系数满足同一个上界 \(C\)，而 \(W_a\to\infty\)。则对任意确定性实数 \(d_a\)，\(S_a-d_a\) 在 \(\mathbb R\) 上均不紧。

**证明。** 若紧，则存在弱收敛子列。其极限特征函数在零点连续且取值 1；但 (2.2) 迫使其在某个零点邻域内所有非零点均为 0，矛盾。中心化只改变特征函数相位。\(\square\)

因此，对固定的非零光滑紧支撑对角张量涂抹，若其最近邻键系数在 \(a\to0\) 时保持有限非零应力归一化，则 \(W_a\asymp a^{-3}\)。原始键应力不仅二阶矩发散，而且不可能收敛为实随机分布。这个结论允许键系数有正负号，故也覆盖对角无迹的 \(E_g\) 通道。

更一般地，系数为 \(a^{3-\Delta}f(ax)\) 的固定键场在 \(3/2<\Delta\le3\) 时满足 \(W_a\asymp a^{3-2\Delta}\to\infty\)，也有同样障碍。该观察没有使用任何未证明的临界指数。

### 2.4 接触重整化不能与随机中心化混同

确定性地减去 \(\mathbb E T_a\)，或者给 log partition function 加上局部真空反项，不能改变原始随机变量的方差。源泛函的二阶导数却可以减去发散的局部接触分布；这改变的是重整化响应泛函，不是构造同一原始应力随机变量的概率极限。

一个独立的简单例子也说明逻辑区别：给任意候选应力插入添加独立中心噪声 \(N_a(f)=\sum_x f(ax)\eta_x\)，其中 \(\eta_x\) 是独立标准 Gaussian。其离对角二点函数及与自旋的单次混合插入全为零，而 \(\operatorname{Var}N_a(f)\asymp a^{-3}\)。离对角 Ward 恒等式完全看不到这个噪声。上面的命题表明，在最近邻键中并不需要额外添加噪声就已经有严格的同类障碍。

**限制。** 本节不排除依赖 \(a\) 的非局部/逐尺度投影构造，也不排除只作为 Schwinger 插入存在的应力，更没有否定题面所需的自旋随机分布。只有从 \(\operatorname{Var}Q\ge\operatorname{Var}S\) 出发，也不能把 \(S\) 的不紧性转移到一个不同的辅助变量 \(Q\)；这需要额外的条件反集中论证。

## 3. 精确局部平移得分，以及真正的散度余项

### 命题 3.1：二值变量的精确分部积分

对任意柱函数 \(F\)，定义

\[
D_xF=\frac{F(\sigma_x=1)-F(\sigma_x=-1)}2.
\]

则

\[
\langle(\sigma_x-m_x)F\rangle
=\langle q_xD_xF\rangle.
\tag{3.1}
\]

这是把 \(F=A_xF+\sigma_xD_xF\) 代入条件期望所得的恒等式。特别地，若 \(V_x\) 不依赖 \(\sigma_x\)，则

\[
\left\langle\frac{\sigma_x-m_x}{q_x}V_xF\right\rangle
=\langle V_xD_xF\rangle.
\tag{3.2}
\]

令

\[
P_j(x)=\frac{\sigma_x-m_x}{q_x}
\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2,
\qquad
\mathcal P_a(\xi)=a^{-1}\sum_{x,j}\xi_j(ax)P_j(x).
\tag{3.3}
\]

对互异格点 \(x_1,\dots,x_n\)，写
\(S_n^a(ax_1,\dots,ax_n)=c^na^{-n\Delta}\langle\prod_r\sigma_{x_r}\rangle\)。则有真正可核查的局部平移接触恒等式

\[
\boxed{
\left\langle\mathcal P_a(\xi)
\prod_r(ca^{-\Delta}\sigma_{x_r})\right\rangle
=\sum_{r,j}\xi_j(ax_r)
\partial_{j,a,x_r}^{\rm sym}S_n^a.}
\tag{3.4}
\]

右侧差分只作用于第 \(r\) 个坐标。为使差分可能造成的坐标碰撞也有定义，\(S_n^a\) 按上面的自旋乘积公式定义在全部格点 tuple 上，重复自旋用 \(\sigma_x^2=1\) 约化；(3.4) 只要求未差分的原始 tuple 互异。若应力插入点避开所有自旋点，左侧局部得分的相关函数严格为零。因 \(q_x\) 被精确除去，不需要把 \(q_x\) 近似成常数，也不需要未证的梯度乘积因子化。

对具有两两不交支撑的自旋涂抹 \(F_a=\prod_r\Phi_a(f_r)\)，同样由离散求和分部可把右侧写成

\[
-\sum_r\left\langle
\Phi_a\!\left(\sum_j\partial_{j,a}^{\rm sym}(\xi_jf_r)\right)
\prod_{s\ne r}\Phi_a(f_s)\right\rangle.
\tag{3.5}
\]

对于相交涂抹支撑，\(D_x\) 不是通常微分导子：乘积会出现同一格点多个自旋的高阶接触项。不能不经处理地使用连续链式法则。只研究自旋点互异的配置空间时，可用支撑分割处理 (3.4)–(3.5)。

### 命题 3.2：这个得分不是精确局部应力散度

若 \(\beta>0\)，则不存在有限程、平移协变的局部可观测量 \(Q_{ij}(x)\)，使得逐配置恒有

\[
P_j(x)=\sum_i\bigl[Q_{ij}(x)-Q_{ij}(x-e_i)\bigr].
\tag{3.6}
\]

**证明。** 取充分大偶边长周期格；任意右侧全格求和都为零。考察 \(\sum_xP_1(x)\) 的 Walsh 展开中四自旋集合

\[
M=\{0,e_1,e_2,e_3\}
\]

的系数。用

\[
\frac{\sigma_x-m_x}{q_x}
=\sigma_x\cosh^2h_x-\sinh h_x\cosh h_x
\]

展开。第二项只含某个中心的邻居，因而其所有自旋属于同一奇偶子格，不可能产生 \(M\)。第一项的中心必须属于 \(M\)，且与其他三个点相邻；唯一可能中心是 0。

记 \(u=\tanh(2\beta)\)、\(c_2=\cosh(2\beta)\)。在

\[
\cosh(2h_0)=c_2^6
\sum_{A\subset\{\pm e_1,\pm e_2,\pm e_3\},\ |A|\text{ even}}
u^{|A|}\prod_{z\in A}\sigma_z
\]

中，正向 \(\sigma_{e_1}\) 取 \(A=\{e_2,e_3\}\)，负向 \(\sigma_{-e_1}\) 取 \(A=\{-e_1,e_1,e_2,e_3\}\)。得到系数

\[
\frac14c_2^6(u^2-u^4)
=\boxed{\frac14\cosh^2(2\beta)\sinh^2(2\beta)}>0.
\tag{3.7}
\]

故全格求和不是零多项式，与 (3.6) 矛盾。\(\square\)

这不是共形破缺的证明。它只表明把 spin-flip 分部积分称为“已得到守恒应力”在格点上不成立。关键的新工作必须是临界重整化以后剩余项在适当插入范数中的消失。

### 3.3 可计算的余项定义

为固定连续应力的符号，选任何显式局部候选 \(Q_{ij}^a\)，定义

\[
r_j^a(x)=P_j(x)+\sum_i
\bigl[Q_{ij}^a(x)-Q_{ij}^a(x-e_i)\bigr],
\qquad
\mathcal R_a(\xi)=a^{-1}\sum_{x,j}\xi_j(ax)r_j^a(x).
\tag{3.8}
\]

则 (3.4) 精确变成

\[
\sum_{r,j}\xi_j(ax_r)\partial^{\rm sym}_{j,a,x_r}S_n^a
=\left\langle T_a(\nabla_a^+\xi)
\prod_r(ca^{-\Delta}\sigma_{x_r})\right\rangle
+\left\langle\mathcal R_a(\xi)
\prod_r(ca^{-\Delta}\sigma_{x_r})\right\rangle.
\tag{3.9}
\]

这里 \(Q^a\)、混合系数、任何接触反项都须事先明确；不能把 \(r^a\) 抽象定义成“已知会趋零的部分”。若 \(Q^a\) 取固定有限 Walsh 基，则其对精确散度的商是有限维可计算的：同一平移轨道中的单项式差可沿格点路径望远镜求和成散度；各轨道系数和是剩下的障碍。(3.7) 是一个非零障碍的显式证据。

粗糙的维数计数也定位难度：若某个余项的单次混合插入在宏观分离位置仅有 \(O(a^{\Delta_r})\)，则 \(a^{-1}\sum_x\) 带来 \(a^{-4}\)，需要 \(\Delta_r>4\) 才能直接得到幂次衰减。真正证明可以利用抵消、混合投影与接触减法，故这个简单条件只是充分条件；不能无条件套用共形谱来验证它。

### 3.4 局部格点置换并没有提供无余项的微分对称性

对有限格点置换 \(U\) 和 Ising 指数权重 \(A(\sigma)=\beta\sum_e b_e\)，换元严格给出

\[
\langle F(U\sigma)e^{A(U\sigma)-A(\sigma)}\rangle=\langle F\rangle.
\tag{3.10}
\]

整体格点平移使指数差为零。局部近似坐标形变一般重接图的边；固定格距下置换群是离散的，不能直接对一个光滑参数求导。把 (3.10) 线性化必须控制重接指数的二阶余项及其与 \(F(U\sigma)-F(\sigma)\) 的乘积。引入插值耦合可得到精确响应公式，但插值不是已有的坐标对称性。这条路线仍须提供与 (3.8) 同类的可量化残差。

## 4. 指标响应的完备性与二阶接触

### 4.1 常数各向异性只给出三个通道

三维对称二阶张量在立方群下分解为

\[
\operatorname{Sym}^2(\mathbb R^3)=A_{1g}\oplus E_g\oplus T_{2g},
\qquad \dim=1+2+3.
\tag{4.1}
\]

三个轴向最近邻耦合 \((K_1,K_2,K_3)\) 的切空间只有迹 \(A_{1g}\) 和对角无迹 \(E_g\)。秩一张量 \(e_i\otimes e_i\) 不张成非对角部分。若耦合只通过轴向边长及局部体积感受指标，其在平坦指标处对常数 \(h_{ij}\)、\(i\ne j\) 的一阶响应为零。不能在尚未证明连续旋转对称性时，用旋转把 \(E_g\) 的结果自动搬到 \(T_{2g}\)。两块的重整化常数在立方对称性下可独立。

一个显式 \(T_{2g}\) 探针是对角键之差，例如

\[
D_{ij}(x)=\frac14\sigma_x\bigl(
\sigma_{x+e_i+e_j}+\sigma_{x-e_i-e_j}
-\sigma_{x+e_i-e_j}-\sigma_{x-e_i+e_j}\bigr),\quad i\ne j.
\tag{4.2}
\]

它在反射第 \(i\) 或第 \(j\) 坐标时变号，坐标置换按非对角对称张量变换。可以在固定最近邻底层态中插入这个可观测量，或者把它作为零耦合对角边的源导数。若要求该额外耦合族对正负源都保持铁磁性，则零基线上的非零导数不可能；有限体积响应本身不要求扰动后的耦合仍为铁磁。这个探针仅补全表示，尚未证明与同一个连续应力的匹配。

### 命题 4.2：一阶响应不决定二阶响应

设有限体积

\[
A(t,s,\sigma)=\sum_eK_e(t,s)b_e,\qquad W(t,s)=\log\sum_\sigma e^{A(t,s,\sigma)}.
\]

写 \(A_t=\partial_tA|_0\) 等，则

\[
W_t=\langle A_t\rangle,\qquad
\boxed{W_{ts}=\langle A_tA_s\rangle_c+\langle A_{ts}\rangle.}
\tag{4.3}
\]

若插入 \(F(t,s)\)，则

\[
\begin{aligned}
\partial_t\langle F\rangle
&=\langle F_t\rangle+\langle F A_t\rangle_c,\\
\partial_{ts}\langle F\rangle
&=\langle F_{ts}\rangle
+\langle F_tA_s\rangle_c+\langle F_sA_t\rangle_c\\
&\quad+\langle F A_t A_s\rangle_c+\langle F A_{ts}\rangle_c.
\end{aligned}
\tag{4.4}
\]

这里三变量下标 \(c\) 是三阶联合累积量。所有公式由有限和求导直接得到。

两族耦合

\[
K_e(t,s)=K_e^0+t u_e+s v_e,
\qquad
\widetilde K_e(t,s)=K_e(t,s)+tsw_e
\]

具有完全相同的一阶应力候选，却有二阶响应差

\[
\widetilde W_{ts}-W_{ts}=\sum_e w_e\langle b_e\rangle.
\tag{4.5}
\]

对局部空间指标 \(g(x)\)，这样的 Hessian 是支持于两个指标插入点重合处的 seagull 项。依赖指标导数的局部补全还会产生 \(\partial\delta\)、\(\partial^2\delta\) 等接触。常数各向异性无法探测例如 \(\int(\partial g)^2\) 的二阶变分；在常数指标上它甚至所有相关检验都消失。

### 4.3 重整化需要同时记录的对象

给 \(W\) 加局部反项 \(C_a[g]\) 会分别改变一阶和二阶指标导数。必须记录完整的 \(K[g]\)、\(C_a[g]\)、自旋源的指标依赖与算符混合，而不只记录一个键场 \(T_{ij}^a\)。尤其要区分：

- 迹通道中的恒等算符与热算符混合；沿常数各向异性方向的“临界切向”只在临界面的存在和相应可微性已得到证明时有含义。
- \(E_g\) 与 \(T_{2g}\) 的独立归一化；二阶各向异性可以落入 \(A_{1g}\)，因此一阶迹抵消不会自动消除二阶热扰动。
- \((\partial_i\partial_j-\delta_{ij}\partial^2)L\) 型改进，以及曲率耦合 \(\int\sqrt g\,R L\) 所带来的多次指标接触。
- \(T\) 与自旋插入点重合时的半局部接触；它们受自旋源变换及场归一化约束，不能由离对角 \(TT\) 振幅决定。

这些是由有限响应代数或张量表示直接导出的需求，不是已经建立的三维重整化定理。背景指标变分和短程分布延拓的区分可与 Osborn–Petkou 第 6 节核对；该文的共形前提不能倒用于本题。[S1]

## 5. 从明确的格点估计到连续 Ward 的条件桥梁

本节刻意不把连续应力、连续旋转、共形谱或全概率标度极限作为已经可用的事实。它说明需要证明什么，以及一旦证明后哪一步不再有逻辑缺口。

### 5.1 平移 Ward 的充分估计

固定一列 \(a\downarrow0\) 及显式候选 \(Q^a\)。在自旋点互异的配置空间上，以下是可用的局部输入。

1. 自旋 \(n\) 点分布 \(S_n^a\) 收敛到 \(S_n\)，并有足以处理紧支撑测试函数离散差分和 Riemann 求和的局部一致分布界。这里不先要求 \(S_n\) 共形，甚至在此步不必先要求点态光滑。
2. 明确给出支持在 \(x=x_r\) 附近的局部反项，使单次应力插入收敛为有限阶分布 \(G_{ij;n}(x;\mathbf x)\)。只需混合插入收敛；不要求 \(T_a\) 在正概率意义下紧。
3. 对 (3.8) 中显式的 \(r_j^a\)，在同一个接触方案中证明，对每个紧支撑配置测试 \(\psi\)，

\[
|\langle\mathcal R_{a;n}^{\rm ren},\psi\rangle|
\le C_{n,K}\,\varepsilon_a\,\|\psi\|_{C^m},
\qquad\varepsilon_a\longrightarrow0.
\tag{5.1}
\]

第三项必须包括应力点接近某个自旋点的区域；只在离对角紧集上趋零只能给出离插入点守恒，不能校准平移电荷。反项若在 (3.9) 中转移了接触，应把同一项在等式另一侧同步记录。

在这些输入下，由 (3.9) 的分布极限直接得到

\[
\boxed{
\partial_iG_{ij;n}(x;\mathbf x)
=-\sum_{r=1}^n\delta(x-x_r)\partial_{x_r,j}S_n(\mathbf x).}
\tag{5.2}
\]

证明只是离散求和分部与分布导数的连续性。关键未证内容是 (5.1) 和第 2 项的局部扩张控制，不是极限换元形式本身。

应力符号由 (5.2) 固定。若最初用 \(A_g\) 的正 Boltzmann 指数导数定义指标响应，则还须按所选 \(g\) 与 \(g^{-1}\)  convention 校准负号与因子 2；不能在两个约定之间默换。

### 5.2 迹与改进是额外输入

守恒并不推出迹零。若连续层面得到

\[
T^i{}_i=\partial_iV_i
\]

且进一步证明 \(V_i=\partial_iL+J_i\)、\(\partial_iJ_i=0\)，则

\[
\widetilde T_{ij}=T_{ij}
+\frac1{d-1}(\partial_i\partial_j-\delta_{ij}\partial^2)L
\tag{5.3}
\]

仍守恒，而且离对角无迹。在 \(d=3\) 的尺度协变理论里，相应 \(L\) 的维数应为 1；这个算符是否存在、混合是否可控，都是要证明的内容。

需要的最终迹接触归一化是

\[
\boxed{
\delta_{ij}G_{ij;n}(x;\mathbf x)
=-\Delta_\sigma\sum_r\delta(x-x_r)S_n(\mathbf x).}
\tag{5.4}
\]

“离对角无迹”没有确定右侧系数，也没有排除 \(\partial\delta\) 型混合；只有全局尺度关系也没有给出空间依赖 Weyl 接触。必须给出局部迹残差估计，或者给出完整的 virial/improvement 与源接触分类，再证明它导出 (5.4)。不能用依赖共形代数的自旋/维数幺正界来证明此处的无 virial 结论。

连续 RG 的向量算符判据以及数值研究是有用的研究线索，[S2]、[S3]；它们不替代这里固定格点模型的应力构造、非零匹配系数与局部估计。尤其 [S3] 的式 (2.2) 明示了格点探针与最低向量算符重叠不为零的假定，其维数下界来自 Monte Carlo，而不是本题所需的完整严格证明。

### 命题 5.3：含接触的局部 Ward 与尾界推出所有全局共形生成元

设 \(S_n\) 在互异点配置空间上光滑，\(G_{ij;n}\) 对称并满足 (5.2)、(5.4)。另设对每个固定互异自旋点组，

\[
R\int_{R<|x|<2R}|G_{ij;n}(x;\mathbf x)|\,d^3x
\longrightarrow0.
\tag{5.5}
\]

则对任意共形 Killing 向量场 \(\xi\)（平移、旋转、膨胀和特殊共形；次数至多 2），

\[
\boxed{\sum_r\left[\xi(x_r)\cdot\partial_{x_r}
+\Delta_\sigma\omega(x_r)\right]S_n=0,
\qquad \omega=\frac13\partial\cdot\xi.}
\tag{5.6}
\]

**证明。** 取 \(\chi_R=1\) 于半径 \(R\) 球，支持在半径 \(2R\) 球，把 \(\chi_R\xi\) 代入 (5.2)。应力对称性使 \(G_{ij}\partial_i\xi_j=\omega G_{ii}\)，再用 (5.4)。边界误差是

\[
\int (\partial_i\chi_R)\xi_jG_{ij;n}.
\]

因特殊共形 \(|\xi|=O(R^2)\)、\(|\nabla\chi_R|=O(R^{-1})\)，该误差由 (5.5) 控制。\(\square\)

例如统一点态界 \(|G_{ij;n}(x;\mathbf x)|\le C|x|^{-4-\epsilon}\) 足够。只有定性的聚类并不保证 (5.5)。这里没有使用共形应力二点函数的 \(|x|^{-6}\) 尾部来证明共形，避免循环。

### 5.4 有限点域与反演

把 (5.6) 沿不经过极点的流积分，得到相应有限变换的标量协变式。还必须覆盖题面允许的反演以及全部有限点域，而不只证明普通 \(\mathbb R^3\) 上处处定义的相似变换。

这一全局步骤可显式完成。记 \(I(x)=x/|x|^2\)、单位向量 \(e\) 上的平移 \(\tau_e\)、关于法向 \(e\) 的反射 \(R_e x=x-2(e\cdot x)e\)，以及

\[
K_b(x)=\frac{x-b|x|^2}{1-2b\cdot x+|b|^2|x|^2}.
\]

直接计算给出

\[
\boxed{I=R_e\circ\tau_e\circ K_e\circ\tau_e.}
\tag{5.7}
\]

给定有限个非零 \(x_r\)，选 \(e\) 不平行于任何 \(x_r\)。则 \(K_{te}(x_r+e)\)、\(0\le t\le1\)，不会遇到极点：极点条件强迫 \(x_r\) 与 \(e\) 平行。连续旋转由 (5.6) 得到，一次格点反射的极限对称性与连续旋转共同给出 \(R_e\)。于是 (5.7) 证明对任意允许的非零输入点组的反演协变。

一般非仿射 Möbius 变换可写成先移去唯一有限极点、再反演、再相似变换；题面规定所有像点有限正好排除输入点位于该极点。故此步骤覆盖题面要求的全部有限点域。共形因子按链式法则相乘，得到准确的 \(\prod_r\Omega_g(x_r)^{-\Delta_\sigma}\)。

### 5.5 尚未关闭的估计

| 问题 | 最小可检验输入 | 本文状态 |
|---|---|---|
| 完整张量 | 明确 \(A_{1g},E_g,T_{2g}\) 源、混合系数与空间指标补全 | 表示障碍与探针已给出；匹配未证 |
| 局部应力 | 混合插入的有限阶分布界、局部反项与共同方案 | 未证；原始键概率紧性已被排除 |
| 平移 Ward | 显式 (3.8) 余项的含接触估计 (5.1) | 精确恒等式与有限格点非零余项已证明；临界衰减未证 |
| 旋转 | 同一归一化下的对称应力，或等价的反对称余项控制 | 未证 |
| Weyl/迹 | 局部迹残差、热方向控制、改进与源接触，得到 (5.4) | 未证 |
| 特殊共形 | 尾界 (5.5) | 充分估计与全局推导已给出；格点证明未证 |
| 题面完整概率结论 | 自旋全序列紧性与唯一性、全部矩、OS、光滑性、指数区间、非高斯性 | 未由应力路线解决 |

特别地，应力 Ward 不会自动给出 \(\Delta_\sigma>1/2\)，也不会自动给出非零连通四点函数。即使本节所有应力估计都补齐，标度极限的存在、唯一性和非高斯证书仍须独立完成。

## 6. 来源核对与后续复核

以下原始来源于 2026-10-07 核对；本文有限格点命题不依赖这些文献中的未证明输入。

- **[S1]** H. Osborn and A. C. Petkou, *Implications of Conformal Invariance in Field Theories for General Dimensions*, Ann. Phys. 231 (1994), 311–362, [arXiv:hep-th/9307010](https://arxiv.org/abs/hep-th/9307010), 尤其 §6、(6.1)–(6.6)、(6.38)。该节从已假定的背景泛函及其 diffeomorphism/Weyl 性质导出 Ward，并处理接触分布与方案系数；不构造临界 Ising 的连续极限。
- **[S2]** B. Delamotte, M. Tissier, N. Wschebor, *Scale invariance implies conformal invariance for the three-dimensional Ising model*, Phys. Rev. E 93 (2016), 012144, [arXiv:1501.01776](https://arxiv.org/abs/1501.01776), §§III–IV。向量本征扰动判据在连续 RG 固定点框架中提出。这里不把其标题等同于题面全部严格结论。
- **[S3]** S. Meneses, J. Penedones, S. Rychkov, J. M. Viana Parente Lopes, P. Yvernay, *A structural test for the conformal invariance of the critical 3d Ising model*, [arXiv:1802.02319v5](https://arxiv.org/abs/1802.02319v5), §§1–2；版本 v5（2021-01-16）的 (1.5) 修正早期向量候选的全导数识别，(1.6) 是数值结论，(2.2) 讨论算符展开和非零重叠。只采用其中明确说明的方法限制。
- **[S4]** L. Del Debbio, A. Patella, A. Rago, *Space-time symmetries and the Yang-Mills gradient flow*, JHEP 11 (2013), 212, [arXiv:1306.1173](https://arxiv.org/abs/1306.1173), §6、(6.9)–(6.16)。该文清楚分开离接触有限性、分布极限、重整化混合和局部 Ward 接触；正流时间探针避免其设置下的接触困难。此模型不同，不能直接把杨–Mills 估计移植到 Ising。

**同等研究单元的只读核对。** 完成上述独立推导后，核对了 `../../critical-3d-ising-conformal-limit/work/lattice-ward-route.md`、`local-vector-contact.md`、`projected-ward-score.md`。前一篇的 (12) 已给出同一个经条件方差校准的局部得分：取其对角项为零、邻居权重为中心差分，就得到本文 (3.3)。因此本文的 DLR score 不是一个新的构造。该文亦用六自旋唯一中心系数证明原始得分的紫外范数障碍。`local-vector-contact.md` 已给出平移轨道系数与精确散度的代数判据，以及独立区块特征函数不紧性方法。本文 (3.7) 是对既有得分的一个较短四自旋轨道核验；(2.1)–(2.2) 则是任意最近邻键系数的双子格定量专化。本文不把这些共同方法重复声称为首次发现。

**有限核对。** [`../check/ward_bridge.py`](../check/ward_bridge.py) 只使用标准库和有理数；从仓库根以 `uv run research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/check/ward_bridge.py` 运行。结果保存在同目录 `ward_bridge.json`。取非临界测试值 \(\beta=\tfrac12\log2\)，完整七自旋 Walsh 枚举给出 (3.7) 的局部系数与平移轨道系数均为 \(225/1024\)。八点自由立方体上同时精确核对 (3.1)、(3.2) 与 (2.1)；另以三个有理点核对 (5.7)。这些是有限代数核验，不是临界极限估计。
