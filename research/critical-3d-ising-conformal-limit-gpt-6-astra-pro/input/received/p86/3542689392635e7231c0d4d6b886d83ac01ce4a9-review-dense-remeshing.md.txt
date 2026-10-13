# Independent review: dense microscopic remeshing

日期：2026-10-09，Ising 3.3.10 第三批。
Reviewer: /root/reflection_stress.
Reviewed manuscript: [dense-remeshing.md](dense-remeshing.md).

**结论：通过。** 完整读取主稿后，独立重建实际 RN 方向、条件独立与有限能量曲率、相对熵位移计数、块内零电荷的 \(H^{-1}\) 收益、共同 Hermite Hilbert 范数及 sharpness。未发现要求修改的数学缺口。批准的是主稿明确限定的实际 endpoint 耦合与实际凸耦合路径；未批准原稿也没有声称的中间态 Gaussian domination、宏观共形输运或全临界场存在性。

本次没有重复有限枚举。以下检查对一般有限 plaquette 集合和一般有限 block collection 作解析证明；root 正在另写的 finite check 只负责几何 witness，不承担无限体积结论。唯一继承的临界无限体积估计 DR11/DR12 已由本 reviewer 在第二批完整独审，见 [review-series-decoration.md](review-series-decoration.md)，包括任意有限 signed source、非零总电荷 passage 和无限 Dirichlet 变分量词。

## 1. 置换方向、真实 Gibbs 路径和条件外态

主稿约定
\[
(T_\Pi\sigma)_x=\sigma_{\Pi^{-1}x}.
\]
因此对固定 exterior，推前条件密度在新配置 \(\eta\) 上是原密度在 \(T_\Pi^{-1}\eta\) 上的值。旧项
\(\beta A_k\sigma_{p_k}\) 变成
\(\beta A_k\eta_{p_{k+1}}\)，故
\[
D_z=\beta\sum_kA_k(\sigma_{p_{k+1}}-\sigma_{p_k})
\]
的正负方向正确。plaquette 内四条边在四周期下保持为同一集合，所以没有内部边余项。

每个外邻点原来只邻接一个 core 点。直接检查：相邻 core 点在二分格的不同奇偶类，不能有共同最近邻；对角 core 点的两个共同最近邻恰为另外两个 core 点。因此 exterior 正好有 16 个不同点。其范围沿坐标 \(1,2\) 在 \([-1,2]\)，沿坐标 \(3\) 在 \([-1,1]\)；不同 \(4\mathbb Z^3\) anchors 的这些二十点集合互不相交。尤其没有原始 core–core 跨块边，也没有置换后的跨块 core–core 边。

在 \(\nu_s\) 中，旧边权为原权乘 \(1-s\)，新边权为原权乘 \(s\)，共同边保持原权。两端图都由置换得到且每点 degree 为六，所以每点总 incident coupling 恰为 \(6\beta\)。这不需要 exterior 边界场相同，且中间 exterior marginal 可以改变。

给定 union of cores 外的全部自旋，Hamiltonian 分解成各 core 的四自旋 Hamiltonian 与纯 exterior 项。因此 **实际 \(\nu_s\)** 下各 core 条件独立，非形式插入 measure 下的独立。每个 core 的内部总权 \(4\beta\)，外部总权 \(16\beta\)，故 \(|H_{s,\mathrm{core}}|\le20\beta\)。单 core 的全部 16 个条件原子均不小于 \(e^{-40\beta}/16\)，正是 DR7 所需常数。

对任意固定 Gibbs state，有限集 DLR 已给
\(\mathbb E_\mu e^{D_N}=1\) 和精确 RN。对指定 free state，固定有限置换保持充分大外盒，其推前 free law 的热力学极限也被正确识别。这里不要求先取 mesh 极限，也未扣除发散无限 Hamiltonian。

## 2. DR6 的曲率下界没有漏掉条件均值

如果概率 measure \(\rho\) 在四自旋集合上满足
\(\rho\ge\alpha\,\rho_{\rm unif}\)，则
\[
\begin{aligned}
\operatorname{Var}_{\rho}(d\cdot\sigma)
&=\inf_t\mathbb E_\rho(d\cdot\sigma-t)^2\\
&\ge\alpha\inf_t\mathbb E_{\rm unif}(d\cdot\sigma-t)^2
=\alpha\sum_kd_k^2.
\end{aligned}
\]
这证明 DR7，并说明其正确性不依赖实际 core 条件均值为零。实际随机 exterior 下的非零条件均值没有被漏掉。

DR2 在 core 上的系数为
\[
d_k=\beta(A_{k-1}-A_k).
\]
当 \(A=(4,0,0,0)\) 时，
\[
d=\beta(-4,4,0,0),\qquad \sum_kd_k^2=32\beta^2.
\]
由于上述 16 个 exterior 点不同，主稿指定的 shell pattern 确实可同时实现。每个 site 的单点条件两种概率都不小于
\[
p_\beta=(1+e^{12\beta})^{-1}.
\]
任意部分条件下的单点概率同样具有该下界，由全条件概率取条件期望即可；顺次暴露 16 个点得到 pattern 概率至少 \(p_\beta^{16}\)。这一步不需要 exterior 自旋独立，也不要求不同 plaquette 的 witness events 独立。

给定 union exterior 后，\(D_z\) 是各独立 core 的函数，于是
\[
\operatorname{Var}_{\nu_s}D_N
\ge\sum_z
\mathbb E_{\nu_s}\operatorname{Var}_{\nu_s}
(D_z\mid\mathrm{exterior})
\ge32\beta^2e^{-40\beta}p_\beta^{16}N .
\]
方向与常数都与 DR5–DR6 一致，对所有有限 \(N\)、所有 \(s\in[0,1]\) 统一。

## 3. KL、affinity 和两端位移数

从实际 exponential family 直接计算
\[
D_{\rm KL}(\nu_s\Vert\nu_t)
=\psi(t)-\psi(s)-(t-s)\psi'(s),
\]
所以 \(\psi''\ge\gamma_\beta N\) 给 \(\gamma_\beta N(s-t)^2/2\)。affinity 的 log 是中点 convexity deficit，故上界指数为
\(-\gamma_\beta N(s-t)^2/8\)。进一步
\(\int\min(dP,dQ)\le\int\sqrt{dP\,dQ}\)，与主稿的 TV convention 给 DR9。没有把 KL 下界错误地代入单向 Pinsker。

以 \(p_0\) 的四个 exterior 点为例，置换后相对新 core 点 \(p_1\) 的位移为
\[
2e_1,\quad e_1+e_2,\quad e_1+e_3,\quad e_1-e_3
\]
（其中 \(e_3\) 的两个符号可互换，不影响计数）。其他三个 core 点每个也恰有一个轴向距离二及三个 face diagonals。故总计 \(4+12\)，旧配对则全为 16 条最近邻。逆 cycle 每个顶点同样给 \(1+3\)。translation/cubic symmetry 因而准确给
\[
d_\beta=16\beta G(e_1)-4\beta G(2e_1)-12\beta G(e_1+e_2).
\]
正反 KL 相等使用的是这个逆 cycle 计数及原态对称性；并非一般 RN tilt 都有 symmetric KL。不同 plaquette 无需独立，期望线性已经给 \(N d_\beta\)。DR8 与 \(|D_N|\le32\beta N\) 分别给下、上界。

## 4. 块内零电荷和全部 \(M,a\) 次幂

在原态下，field composition 重标指标给精确系数
\[
\Phi_a(f)\circ T_\Pi-\Phi_a(f)
=b_a\sum_x\sigma_x[f(a\Pi x)-f(ax)].
\]
所以 DR15 的 \(j_x\) 方向正确。每个 block 是一个内部置换，故每块各自 \(\sum_Bj=0\)，远强于只知道整源总和为零。

对任意 finitely supported test \(h\)，逐块减掉 \(h_B\) 后，
\[
\begin{aligned}
|\langle j,h\rangle|
&\le\sum_B\|j\|_{\ell^2(B)}
                \|h-h_B\|_{\ell^2(B)}\\
&\le C
\left[\sum_B(\operatorname{side}B)^2\|j\|_{\ell^2(B)}^2\right]^{1/2}
\left[\sum_B\sum_{e\subset B}|\nabla_eh|^2\right]^{1/2}.
\end{aligned}
\]
互不相交的 cubes 使最后的内部 edge sum 不超过全局一次无向边 Dirichlet form。因此 DR12 直接给 DR13，不需 periodicizing 不规则 block 集合，也没有把内部 Poincaré 的平均变为边界条件。

几何位移至多 \(\sqrt3 M\)，而 \(aM\le1\) 保证物理线段上的 Schwartz weight 可用统一常数比较。于是
\[
|j_x|\le CaM q_8(f)(1+|ax|)^{-8},\qquad
\|j\|_2^2\le C M^2a^{-1}q_8(f)^2.
\]
再乘 DR13 的 \(M^2\)，能量为 \(O(M^4a^{-1})\)，标准 sub-Gaussian \(L^p\) 界恰为
\[
C_p|b_a|M^2a^{-1/2}q_8(f).
\]
没有少一个或多一个 \(M\)；常数与有限 block 集合的总个数、位置无关。DR11 只在原临界 free state 使用，未移用到 \(\nu_s\)。

无限 locally finite block collection 的备注也可由完整 block 截断实现：每个截断仍逐块零电荷，系数尾的 \(\ell^2\) 和 energy bound 趋零；固定 \(a\) 下的绝对 Schwartz 求和使其极限与实际 field difference 一致。

## 5. Hermite、strong \(\mathcal S'\) 及增长块边界

令 \(g=x^\alpha\partial_j e_\nu\)，\(|\alpha|\le8\)。三维 \(H^2\to L^\infty\) 控制所需至多两个额外导数。Leibniz 展开后总 creation/annihilation 阶数至多 \(8+1+2=11\)，故
\[
q_8(e_\nu)\le C(1+|\nu|)^{11/2}.
\]
每层 \(|\nu|=n\) 的维数为 \(O((1+n)^2)\)，因此带 \((1+|\nu|)^{-16}\) 的平方和按
\((1+n)^{-16+11+2}=(1+n)^{-3}\) 收敛。DR16 的 Hermite 指数完全足够。

该负 Hilbert 范数的有界元确实在 strong \(\mathcal S'\) 中连续嵌入：对任意 Schwartz bounded set，正 Hermite 范数在该集合上一致有界，配对 Cauchy–Schwarz 给其 strong-dual seminorm 的连续控制。这不是只给逐测试函数收敛。差场的二阶 Hilbert 范数期望有限也保证它几乎处处属于此固定 Hilbert 空间。

代入 \(b_a=c a^{3-\Delta}\) 后，消失条件准确为
\[
M_a^2a^{5/2-\Delta}\to0,
\quad\text{等价于}\quad
aM_a=o(a^{\Delta/2-1/4}).
\]
当 \(\Delta>1/2\)，该物理直径仍须趋零。\(M\asymp a^{-1}\) 时上界变成 \(a^{1/2-\Delta}\)，不再给消失。global translation 的无限 orbit 不能放入统一有限 cubes，故不能套用这项额外 mesh gain。主稿准确保留这两个边界。

## 6. 实际 L² sharpness 与结论范围

对于 DR17 的 anchors，所有 core 物理位置位于 \([0,1]^3\)。选一个固定 compactly supported smooth \(f\)，在其邻域等于第一坐标，则
\[
(j_{p_0},j_{p_1},j_{p_2},j_{p_3})=(a,0,-a,0).
\]
条件于所有 core exteriors，再用原态下同一四自旋 domination，每个 core 的 source conditional variance 至少 \(2e^{-40\beta_c}a^2\)。条件独立与 total variance 给 DR19。\(N_a\asymp a^{-3}\) 因而产生 \(c b_a^2a^{-1}\)，与 DR14 的二阶上界匹配。

这是真实临界 Ising、指定 fixed test 和指定 coupling 的 sharpness；不是对所有测试函数都作非零下界，也不是对全部 coupling 的最优输运声称。自旋翻转对称性给差场均值为零，但即使只取 total variance，下界方向仍然正确。

批准的最终范围：

- 微观完整记录沿真实非负耦合路径具有统一 extensive information curvature；
- 明确密集 endpoint remeshing 在原态耦合下对 smooth spin fields 有 sharp \(O(|b_a|a^{-1/2})\) 误差；
- 不要求先存在临界场，也不以全配置 TV 接近作为 field comparison 前提；
- moment transfer 仍需已有原场矩界，macroscopic remeshing、intermediate-state uniformity、stress/Ward 和 SCT 仍未闭合。

**最终意见：核心证明可采用，无需正确性修订；有限 checks 只需按作者既定范围补齐即可。**
