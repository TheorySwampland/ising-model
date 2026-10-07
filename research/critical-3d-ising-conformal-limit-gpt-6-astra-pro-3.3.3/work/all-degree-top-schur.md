# 全次数最高层 Schur 下界：保留实际条件块权重

日期：2026-10-07 UTC。Ising 3.3.3。[完整非作者独审](review-all-degree-top-schur.md)已通过DS1–DS15，无数学或来源必修项。本文是已有TC随机条件块证明的全次数推广及常数改进；原TC机制与三次结论归属原作者。

结论是实际有界度、有限耦合 pair-Ising 模型的一个有限图工具：次数 d 的全部最高层系数，在允许全部低次数项相消后，仍有指数于 d 的统一普通 L² 下界。常数独立于图、观测点数、观测位置、外部 pin 符号和 d。它没有给出目标的高次数响应系数预算，因此不是 raw-degree Jackson 尾，也不是 CP17 或完整边界充分性证明。

## 1. 实际模型、目标不等式与已有来源

令 H=(V,E) 为有限简单图，最大度不超过 D，0≤J_e≤J_*<∞，原外场为零。可预先固定 V 中任意集合 P0 的任意自旋符号，再在其余顶点取条件 Gibbs law μ。原有限图的所有这种 pin 事件都有正概率。没有 pin 时也包括在内。以下 B⊂V\P0 是任意确定有限观测集；μ_B 一般不是 pair-Ising law，不要求它有稀疏条件依赖图。

固定整数 1≤d≤|B|。对任意实系数 b_S 与任意次数不超过 d−1 的原始自旋多项式 L，定义

\[
F(\sigma)=L(\sigma_B)+\sum_{\substack{S\subset B\\|S|=d}}b_S\sigma_S,
\qquad \sigma_S=\prod_{i\in S}\sigma_i.
\tag{DS1}
\]

取任意 0<θ<1，并记

\[
c=c(D,J_*,\theta)
=\theta(1-\theta)^D e^{-2DJ_*}\in(0,1).
\tag{DS2}
\]

本稿证明

\[
\boxed{\quad
E_\mu F^2\ge c^d\sum_{|S|=d}b_S^2 .
\quad}
\tag{DS3}
\]

所有低次数系数均任意，不需要符号、均值、大小或条件数控制。d 与 |B| 可以任意；同一个 c 对它们一致。若 d>|B|，右侧为空和，结论按平凡不等式理解。

唯一采用的机制来源是完整读回的原冻结稿：

- audit-mixing/sparse-cubic-probe/top-degree-coercivity.md，14,703 bytes / 371 lines，SHA256 946460d967d38fef26a5f2d2a1cb8bf0a7c2caf9bc9761a77ec48b1109dddf8e。
- 采用并重建 TC5–TC10：原图中随机保留小连通块，给定全部外部后独立；块内按 raw degree 正交分层；最高总次数张量层杀掉全部低项。
- TC 的原三次下界为 θ³(1−θ)^(3D)e^(-18DJ*)。本文不把旧式称为错误。改进是在条件 Gram 比较中一直保留每个真正 occupied block 的大小，再在指定 S 的隔离事件上逐项平均；不提前替换成每块大小至多 d 的最坏常数。
- 本稿没有新增网络检索依赖，不使用 generic Dobrushin Jackson 定理、未知高阶 cumulant 界或热浴保持 raw degree 的错误步骤。

## 2. 每一个条件块的准确密度与最高层 Gram

固定 I⊂B，其原图诱导连通分量为 C1,…,Cm，且每个大小至多 d。给定所有 I 外未 pin 的自旋（原 P0 的 pins 也保持给定），各 Cj 的条件 law 相互独立。对一个分量 C，其条件 Hamiltonian 包括内部边和连接外部已给定自旋的边。绝对值至多 |C|DJ_*，故相对 C 上均匀自旋 law u_C 的密度逐外部配置满足

\[
\frac{d\mu_C^{\rm out}}{du_C}\ge\gamma_C,
\qquad \gamma_C=e^{-2DJ_*|C|}.
\tag{DS4}
\]

混合符号外部 pins 不改变这个绝对能量界。原模型无额外外场；若另有每点绝对外场至多 h_* 的模型，同一证明可把 DJ_* 替换成 DJ_*+h_*，但原临界应用不需要该扩展。

在块 C 的实际条件 L² 空间，令 V_{C,r} 为所有 raw Walsh 单项式次数至多 r 的线性空间，令

\[
W_{C,0}=V_{C,0},\qquad
W_{C,r}=V_{C,r}\ominus V_{C,r-1}\quad(1\le r\le |C|).
\]

对 |A|=r，记 q_{C,A} 为 σ_A 在 W_{C,r} 上的正交投影。有限能量给所有原子正概率，故这些空间维数与均匀 law 下相同。距离到全部低次项的变分定义与 DS4 给

\[
\begin{aligned}
\left\|\sum_{|A|=r}t_Aq_{C,A}\right\|_{\mu_C^{\rm out}}^2
&=\inf_{\ell\in V_{C,r-1}}
  \left\|\sum_{|A|=r}t_A\sigma_A+\ell\right\|_{\mu_C^{\rm out}}^2\\
&\ge\gamma_C\inf_{\ell\in V_{C,r-1}}
  \left\|\sum_{|A|=r}t_A\sigma_A+\ell\right\|_{u_C}^2\\
&=\gamma_C\sum_{|A|=r}t_A^2 .
\end{aligned}
\tag{DS5}
\]

所以块最高层 quotient Gram ≥γ_C I。r=0 的常数因子具有范数一；它不付 γ_C。这一事实对总块权重的改进很关键。

## 3. 条件张量投影：先保留每个 allocation 的权重

对每个 allocation r=(r1,…,rm)，其中 0≤rj≤|Cj|、Σrj=d，取相互正交的张量空间

\[
W_{\boldsymbol r}=\bigotimes_{j=1}^mW_{C_j,r_j}.
\tag{DS6}
\]

不同 allocation 在至少一个块中有不同正交层，故整个张量空间正交。

给定外部后，DS1 的任一低次数项，以及任一最高次数单项式中含 I 外顶点的项，在 I 内总次数均小于 d，因此在全部 DS6 上投影为零。最高次数项 S⊂I 的块次数 s_j=|S∩Cj| 总和恰为 d；它只可能投到 r=s。确实，若某块要求 rj>sj，该块投影为零；若所有 rj≤sj 且总和相同，则逐块相等。原系数 b_S 不变，且不依赖外部给定的自旋值。

在固定 allocation 上，投影后最高层 Gram 是 occupied blocks 的 quotient Gram 张量积。由 DS5，其下界为

\[
\gamma(\boldsymbol r)I,\qquad
\gamma(\boldsymbol r)=\prod_{j:r_j>0}\gamma_{C_j}
=\exp\!\left[-2DJ_*\sum_{j:r_j>0}|C_j|\right].
\tag{DS7}
\]

对不同 allocation 求正交平方和，并用投影不能增加范数，逐外部配置得到准确的带权下界

\[
E_\mu[F^2\mid\sigma_{V\setminus(I\cup P_0)}]
\ge
\sum_{\substack{S\subset I\\|S|=d}}
 b_S^2\exp\!\left[-2DJ_*
       \sum_{C_j:C_j\cap S\ne\varnothing}|C_j|\right].
\tag{DS8}
\]

右端对每个 S 的权重取其真正碰到的块之总大小；没有把它提前压成 e^(-2D J* d²)。不同 S 可能拥有相同 allocation，但 DS5 的矩阵下界对该 allocation 的完整系数向量同时成立，故 DS8 没有逐单项式忽略交叉项。

## 4. 指定最高单项式的隔离事件与逐项平均

在 B 上独立 θ-Bernoulli 选点，记辅助集合 A。它独立于所有自旋及原观测实验。令 I 是 A 中全部大小至多 d 的诱导连通分量之并；删除更大分量。这样每次 I 都满足 §2 的条件。

对每个固定 |S|=d，定义

\[
E_S=\{S\subset A,\quad A\cap(N_B(S)\setminus S)=\varnothing\},
\tag{DS9}
\]

其中 N_B(S) 是原有限图中 S 的 B 内邻居。原图中的隐藏顶点本来就不在 A，不需另付选择概率。事件 E_S 上，每个碰到 S 的选中连通分量都完全包含于 S；因此它的大小≤d，被 I 保留，并且

\[
S\subset I,\qquad
\bigcup_{C_j:C_j\cap S\ne\varnothing}C_j=S,\qquad
\sum_{C_j:C_j\cap S\ne\varnothing}|C_j|=d.
\tag{DS10}
\]

无论 S 自身连通、分成多个块还是完全分离，等式都成立。E_S 的概率为

\[
P_A(E_S)
=\theta^d(1-\theta)^{|N_B(S)\setminus S|}
\ge\theta^d(1-\theta)^{Dd}.
\tag{DS11}
\]

先把 DS8 对实际 spin 外部 law 积分，再对 A 平均。左端始终为同一个 EμF²。右端是有限非负和，可逐 S 只保留 E_S；其条件权重由 DS10 精确为 e^(-2DJ*d)。故

\[
E_\mu F^2
\ge\sum_{|S|=d}b_S^2\,e^{-2DJ_*d}
                   \theta^d(1-\theta)^{Dd}
=c^d\sum_{|S|=d}b_S^2.
\tag{DS12}
\]

这完成 DS3。各 E_S 彼此可以高度依赖；证明只逐项取期望，不要求这些事件同时发生或相互独立。

## 5. 所有低次数项的完整 Schur 补与目标响应

令 L_B 是全部 |A|<d 的不同 raw 单项式（包含常数），T_B 是全部 |S|=d 的单项式。写它们在实际 μ_B 中的 Gram 为

\[
\mathsf G=
\begin{pmatrix}G_{<d}&K\\K^{\mathsf T}&H_d\end{pmatrix}.
\]

完整支持保证 G_<d 正定。对所有低次数系数作精确平方完成，DS3 等价于

\[
\boxed{\quad
\mathsf S_d=H_d-K^{\mathsf T}G_{<d}^{-1}K
\succeq c^d I .
\quad}
\tag{DS13}
\]

因而这是全部低次数空间的 quotient 下界，不只是相对于逐项去均值或某个选定子空间的下界。不要求 G_<d^-1 本身有一致算子范数。

若 X 是任意同一普通 L² 空间中的目标，Π_<d 为完整低次数投影，令

\[
r_S=E_\mu[(X-\Pi_{<d}X)\sigma_S].
\]

完整 degree≤d 与 degree≤d−1 投影能量的差恰为 rᵀ S_d^-1 r，所以

\[
0\le \|\Pi_{\le d}X\|_2^2-\|\Pi_{<d}X\|_2^2
\le c^{-d}\sum_{|S|=d}|r_S|^2.
\tag{DS14}
\]

目标不必为正线性源；但这仅是有限维线性代数结果。对正 spin-linear X，DSS 的单点影响预算并没有自动给右端所有 d 的可和衰减；最优低次残差也未必继续单调。因此 DS14 不证明统一次数尾。

## 6. 原临界模型、pins、边际化与极限

取 D=6、J_*=βc、θ=1/2。所有有限自由子图及其任意外部 pins 均可使用

\[
c=2^{-7}e^{-12\beta_c},\qquad
\mathsf S_d\succeq 2^{-7d}e^{-12\beta_c d}I.
\tag{DS15}
\]

对 d=3，这是 2^-21 e^-36βc，严格改善 TC4 所选择的较粗 2^-21 e^-108βc；原结论及其已发表使用不受影响。

对 d=1，DS13 是包含常数后的 spin covariance 下界 Covμ(σ_B)≥cI。它与原最近邻零場的已证二分图有限能量下界 ηI、η=(1/2)sech²(6βc) 相容且更弱，因为 sech²x≥e^-2x 给 η≥(1/2)e^-12βc≥c。没有通过本稿提高已有最优线性常数，也没有宣称整个跨次数 raw Gram 一致强制正定。

对固定有限 B、固定 d、固定有限原 pinnings，自由箱穷尽时全部有限自旋矩及相应正概率 pin 条件矩收敛。DS3 的常数不依赖箱，逐固定系数传递。极限有限 B 的条件 law 仍有完整支持，故其完整低次投影及 DS13–14 合法；不必交换无限个 optimizer 或假定系数矩预算。也可直接在满足同一有界耦合 DLR 的 Gibbs 态中，对有限随机 I 条件化而重跑证明。

若观测 B 本身随机、独立于 spins，允许全部系数由完整几何 mask 决定，先固定该 mask 使用 DS3，再平均。CR 的 retained mask 是这种可用范围。辅助 A 始终另行独立。不能将依赖正在预测的 spin 值的任意系数误称为固定次数多项式系数。

每个实际尺度的 observed set 有限时，可先取外盒极限，再取实尺度极限。d 以后可以变化，因为常数始终是明确 c^d；但若 d→∞，应用必须真的承担这个代价。无限系数族或无限 observed set 的进一步闭包需要各自 L² 收敛条件，本文未无条件交换它们。

## 7. 本工具对于次数尾的准确限度

本稿给了全次数最高层的实际 Schur 可逆性与指数预算，且消除了原小块法中不必要的 d² 常数损失。它没有把这种每层下界升级成热浴 Dirichlet 形式对整个 raw-degree number form 的支配，也没有估计正目标在每一层的 r 向量。

尤其，固定 d 的 degree-d gain 上界、或某个高层压缩 Dirichlet 算子的谱隙，不足以给完整优化的高次数尾。仍需实际响应的可和阶数预算，或一个处理所有低次交叉项的 Jackson 型不等式。当前 CP17、原 spin 非 Gaussian 正幅度、固定幂全网格 law 与特殊共形目标均没有由 DS3–15 闭合。

自审已逐项核对 DS8 的 allocation 交叉项、DS10 的 occupied-block 总大小、所有外部 pins、d=1 和 d=3 常数以及有限边际的全部低次 Schur 补。无数学 executable 被用作证明；另一个 small-matrix 校准脚本属于仍未完成的 Jackson 探查，不是本文来源或验证前提。


## 采用记录

冻结作者稿11,405字节／219行，SHA256 f5398c45eea1f6d8f7669d1740f8c6f1a83ca3ab24c0bfa31d1f484ef87d4b0e，Git blob 7401b9a60b0c5752251e0273a97fe477082bd493。root完整读取作者稿、123行非作者审稿，独立重算条件allocation、指定S的总块大小、任意pins及完整低次Schur补，并直接重读已采用TC的核心证明。非作者另给dual-block Bessel证明，得到相同常数。

采用仅替换首段状态并增加本段；DS1–DS15的数学、系数、源范围和极限顺序均未改动。已有[TC](top-degree-coercivity.md)与[其完整审查](review-top-degree-coercivity.md)保持原版本。相关[来源与次数尾缺口](../input/all-degree-schur-source-audit.md)及[精确manifest](../input/all-degree-schur-source-manifest.json)一同归档。
