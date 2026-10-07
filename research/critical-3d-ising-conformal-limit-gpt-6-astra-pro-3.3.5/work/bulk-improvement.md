# 有限程自旋对的紫外障碍与局部改进

状态：2026-10-07，第二研究批次。本文把 [ward-bridge.md](ward-bridge.md) 的最近邻键结论扩展到有限程自旋对，并证明常值源区域内的涨落不能由局部散度改进消除。所有定理都在原来的最近邻 Ising Gibbs 态中成立；增加的是可观测量的范围，不是 Hamiltonian 的范围。本文没有证明或否定题面要求的自旋共形极限。

## 1. 有限程自旋对

固定整数 \(R\ge1\)，记

\[
B_R=\{z\in\mathbb Z^3:|z|_1\le R\},\qquad
N_R=|B_R|-1,\qquad
q_R=1+2|B_R|N_R.
\]

设实系数 \(c_{xy}=c_{yx}\) 只在有限多对无序、互异格点上非零，且

\[
0<|x-y|_1\le R,\qquad |c_{xy}|\le C,
\qquad 0<C<\infty.
\]

定义

\[
S=\sum_{\{x,y\}}c_{xy}\sigma_x\sigma_y,
\qquad W=\sum_{\{x,y\}}c_{xy}^2.
\tag{1.1}
\]

**约定。** 同一个无序自旋对的所有贡献必须先相加，再计算 \(W\)。把一个望远镜抵消的局部差分写成许多带符号项，不能把抵消前的平方和当成 (1.1) 的 \(W\)。

设底层 Gibbs 态是三维最近邻 Ising 态、\(0\le\beta<\infty\)、零场。记

\[
\kappa_\beta=e^{-24\beta},\qquad
M_R=C(1+2N_R).
\]

### 命题 1.1：统一条件特征函数界

有

\[
\operatorname{Var}(S)\ge\frac{\kappa_\beta}{q_R}W,
\tag{1.2}
\]

且对 \(|t|\le\pi/(2M_R)\)，

\[
\boxed{
|\mathbb E e^{itS}|
\le\exp\left[-\frac{2\kappa_\beta t^2}{\pi^2q_R}W\right].}
\tag{1.3}
\]

常数不追求最优。对 \(R=1\)，[ward-bridge.md](ward-bridge.md) 的双子格方差常数更好。

**证明：选取独立双点区块。** 在所有非零自旋对上建立有限冲突图：两对冲突，当且仅当某一端点之间的格点距离不超过 \(R\)。固定一对有两个端点，每个端点距离 \(R\) 内有至多 \(|B_R|\) 个可能端点；每个这样的端点属于至多 \(N_R\) 个范围 \(R\) 内的自旋对。因此冲突图可用至多 \(q_R\) 色贪心着色。选一个颜色类 \(I\)，使

\[
\sum_{e\in I}c_e^2\ge W/q_R.
\tag{1.4}
\]

不同 \(e\in I\) 的两个端点区块互不相交，且任意跨区块距离都大于 \(R\ge1\)。给定所有这些区块以外的自旋后，原最近邻 Gibbs 条件分布在区块之间独立；范围 \(R\) 的可观测量 \(S\) 也没有跨区块项。所以

\[
S=P_0+\sum_{e=\{x,y\}\in I}
P_e(\sigma_x,\sigma_y),
\quad
P_e(s,t)=c_e st+\alpha_e s+\gamma_e t,
\tag{1.5}
\]

其中 \(P_0\)、\(\alpha_e\)、\(\gamma_e\) 依赖已条件化的外部自旋，且

\[
|\alpha_e|,|\gamma_e|\le N_RC,
\qquad |P_e|\le M_R.
\tag{1.6}
\]

**证明：区块中的不可消除二次项。** 任意双点区块涉及至多 12 条原 Hamiltonian 最近邻键，因此给定外部后的四态条件密度相对于均匀四态概率均不小于 \(e^{-24\beta}=\kappa_\beta\)。对任意四态函数 \(P\)，

\[
\operatorname{Var}(P\mid\mathrm{out})
=\inf_m\mathbb E[(P-m)^2\mid\mathrm{out}]
\ge\kappa_\beta\inf_m\mathbb E_{\rm unif}(P-m)^2.
\]

均匀四态下 \(s,t,st\) 正交且方差为 1，因而

\[
\operatorname{Var}(P_e\mid\mathrm{out})
\ge\kappa_\beta(c_e^2+\alpha_e^2+\gamma_e^2)
\ge\kappa_\beta c_e^2.
\tag{1.7}
\]

给定外部后的区块独立性和全方差公式立即给出 (1.2)。

**证明：不由方差偷换紧性。** 令 \(P_e'\) 是同一条件分布的独立副本。若 \(|t|\le\pi/(2M_R)\)，则 \(|t(P_e-P_e')|\le\pi\)，并有

\[
\begin{aligned}
\left|\mathbb E(e^{itP_e}\mid\mathrm{out})\right|^2
&=\mathbb E[\cos(t(P_e-P_e'))\mid\mathrm{out}]\\
&\le1-\frac{2t^2}{\pi^2}
\mathbb E[(P_e-P_e')^2\mid\mathrm{out}]\\
&=1-\frac{4t^2}{\pi^2}\operatorname{Var}(P_e\mid\mathrm{out})\\
&\le\exp\left[-\frac{4\kappa_\beta t^2}{\pi^2}c_e^2\right].
\end{aligned}
\tag{1.8}
\]

把平方根在独立区块间相乘，应用 (1.4)，再平均外部自旋即可得到 (1.3)。所有界对外部配置一致，故适用于自由边界无限体积 Gibbs 态。\(\square\)

### 推论 1.2：有限程剪切探针也有原始概率障碍

若 \(R,C\) 固定，而一列系数的 \(W_a\to\infty\)，则对任意确定性 \(d_a\)，\(S_a-d_a\) 都没有紧的标量子列。证明与 [ward-bridge.md](ward-bridge.md) 相同：小而非零的 \(t\) 上特征函数模趋零，不能成为零点连续且取值 1 的概率特征函数。

此结论包括位移 \(e_i\pm e_j\) 的自旋对，因而包括 [anisotropic-response.md](anisotropic-response.md) 中的剪切探针

\[
Q_{ij}(x)=\tfrac14
(\sigma_{x+e_i}-\sigma_{x-e_i})
(\sigma_{x+e_j}-\sigma_{x-e_j}).
\]

在有非零常值内部区域的测试源下，收集同一自旋对后有 \(\asymp a^{-3}\) 个非零且幅度为常数量级的系数。最近邻对角应力与这种有限程剪切应力，因此受到同类紫外障碍。这里没有使用任何连续旋转或应力尺度维数的已知结论。

## 2. 常值源内部的局部改进

只说改进不能改变总体方差不够，因为不同随机项可能相关并抵消。本节使用一个更直接的条件化论证：选出的内部区块根本不被改进涉及。

### 命题 2.1：外部可观测量不能消除内部双点噪声

设 \(S_a\) 满足命题 1.1 的统一 \(R,C\) 条件。设 \(U_0\) 是有非空内部的固定物理有界区域，且存在至少 \(c_1a^{-3}\) 对完全位于 \(a^{-1}U_0\) 内的自旋对，其系数满足 \(|c_e^a|\ge c_0>0\)。令 \(Y_a\) 是任意只依赖 \(a^{-1}U_0\) 以外自旋的实可观测量；不要求 \(Y_a\) 的幅度或方差有界。则 \(S_a+Y_a-d_a\) 对任意确定性 \(d_a\) 均没有紧子列。

**证明。** 只对上述内部自旋对着色，选出的无冲突类具有平方和至少 \(c_0^2c_1a^{-3}/q_R\)。条件化这些区块以外的全部自旋。此时 \(Y_a-d_a\) 是确定的相位；\(S_a\) 在内部区块中仍有 (1.5)–(1.7) 的系数和范围控制。因此 (1.8) 给出

\[
|\mathbb E e^{it(S_a+Y_a-d_a)}|
\le\exp\left[-\frac{2\kappa_\beta c_0^2c_1}{\pi^2q_R}
t^2a^{-3}\right]
\tag{2.1}
\]

对同一个固定小 \(t\) 区间成立。特征函数零点连续性排除紧子列。\(\square\)

注意 \(Y_a\) 可以与 \(S_a\) 高度相关；证明没有假设二者独立，也没有用方差相加。

### 命题 2.2：固定物理局部性的散度改进不能修复原始应力概率紧性

设紧支光滑对称张量源 \(h_{ij}\) 在某个开区域 \(U\) 内等于一个非零常数张量。令 \(U_0\Subset U\)，且原始应力涂抹 \(S_a(h)\) 在 \(U_0\) 内满足命题 2.1 的非零有限程自旋对条件。

定义中心格点差分

\[
(D_iL)(x)=\tfrac12[L(x+e_i)-L(x-e_i)].
\]

设 \(L_a(x)\) 是任意以 \(x\) 为中心、格点半径至多 \(\ell_a\) 的局部可观测量，并满足

\[
a\ell_a\longrightarrow0.
\tag{2.2}
\]

可以有任意依赖 \(a\) 的系数或非线性自旋依赖。考虑改进涂抹

\[
J_a(h)=\lambda_a\sum_{x,i,j}h_{ij}(ax)
\left(D_iD_j-\delta_{ij}\sum_kD_k^2\right)L_a(x),
\tag{2.3}
\]

其中 \(\lambda_a\in\mathbb R\) 任意。则 \(S_a(h)+J_a(h)-d_a\) 没有紧子列。

**证明。** 紧支源的精确求和分部给出

\[
J_a(h)=\lambda_a\sum_x L_a(x)
\left[
\sum_{i,j}D_iD_jH_{ij}(x)
-\sum_kD_k^2\operatorname{tr}H(x)
\right],\quad H_{ij}(x)=h_{ij}(ax).
\tag{2.4}
\]

由于 \(h\) 在 \(U\) 内恒定，方括号在距离 \(U^c\) 大于两个格距的所有中心处精确为零。又因 \(\operatorname{dist}(U_0,U^c)>0\) 和 (2.2)，当 \(a\) 足够小时，任何非零方括号所在中心的 \(L_a\) 支撑均不能触及 \(a^{-1}U_0\)。因此 \(J_a(h)\) 只依赖其外部自旋，可作为命题 2.1 的 \(Y_a\)。\(\square\)

同一个论证适用于有限个局部散度项、有限阶差分项和任意确定性中心化。若用带 \(a^{-1}\) 的物理差分，只会改变 \(\lambda_a\) 或各项系数，不改变其在常值源内部的精确消失。

自由边界有限盒必须包含源、差分模板以及所有相关局部支撑；否则 (2.4) 有边界项。本文在无限格点上使用紧支源，或先取足够大的有限盒，因而没有丢弃物理边界项。

## 3. 方法含义与限制

这个结论说明，若将原始固定程应力涂抹作为附加的实随机分布，单靠通常的局部导数改进和真空中心化不能使它紧。原因是非零常值度量源区域内仍保留 \(a^{-3}\) 个可独立条件化的双点涨落。改进系数变大也无助于这一点，因为在这些区块上改进根本没有随机依赖。

不在定理范围内的操作包括：

- 从逐尺度/粗粒化的可观测量重新定义应力；
- 物理范围不趋零的非局部投影；
- 改变常值源内部的非导数混合，尤其改变收集后的非零自旋对系数；
- 只构造经接触反项处理的 Schwinger 插入和源响应，而不要求原始应力的联合概率极限。

后一种操作正是 [ward-bridge.md](ward-bridge.md) 与 [auxiliary-response.md](auxiliary-response.md) 保留的研究方向。当前结果不禁止连续理论的守恒应力，也不提供迹改进的不存在证明。它禁止的是一个具体而过强的概率紧性要求。

## 4. 归属与核验

独立区块、有限能量比较及特征函数衰减的方法，与只读单元 `../../critical-3d-ising-conformal-limit/work/local-vector-contact.md` 的一般平移轨道论证一致。本文的增量是把任意有限程自旋对系数整理成明确的冲突图与双点条件界，以及据此证明常值源内部对任意系数局部散度改进的稳定障碍。最近邻更强的两次子格条件方差界见 [ward-bridge.md](ward-bridge.md)。不把共享方法重新声称为首次发现。

有限核对脚本为 [`../check/bulk_improvement.py`](../check/bulk_improvement.py)，记录为同目录 `bulk_improvement.json`。它在八点最近邻链的全部配置上核验范围 2 的自旋对在外部条件化后的区块分解和方差下界；另在周期格上核验二阶改进的求和分部符号，以及常值区域内部与改进的精确支撑分离。核验不涉及临界点或连续外推。
