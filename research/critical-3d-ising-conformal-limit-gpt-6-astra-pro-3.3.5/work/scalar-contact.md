# 二点核对标量碰撞质量的控制

日期：2026-10-07。以下为固定零场铁磁 Ising 场的条件极限定理及完整推导，不预设 CFT、应力张量或 OPE。场的存在和纯幂二点核仍是原题待证输入。

**第五批接续。** 本稿的原条件定理和证明保持不变。[power-tightness.md](power-tightness.md) 另证明：固定幂全族紧性本身即供给完整二点 Riesz 上界，因此以下全阶密度、无额外标量对角质量与局部 \(L^p\) 结论可以在该较弱前提下得到，无须先识别精确 Riesz 等式。新稿还给有限 mesh 的同步碰撞预算 \(C_{R,n}(a+\epsilon)^{3-\alpha}\)；不是把本稿先取极限的预算擅自换成任意同时极限。二点局部 Lipschitz 性的额外依据另见 [two-point-upgrade.md](two-point-upgrade.md)，没有相应的全阶光滑结论。

## 1. 结论及边界

设原题的场沿一个指定索引范围于 \(\mathcal S'\) 依分布收敛，且其二点**分布核**为

\[
C(x,y)=|x-y|^{-\alpha},\qquad 0<\alpha<3.
\tag{1.1}
\]

题面对应 \(\alpha=2\Delta_\sigma\in(1,2)\)。由 [矩桥接复核](review-neighbor-moment.md)，全部 Schwartz 混合矩及完整 Schwinger 分布沿同一范围收敛。

本稿证明每个偶数阶核都有非负局部可积函数代表，并满足几乎处处的 Gaussian 配对上界

\[
0\le S_{2n}(x_1,\ldots,x_{2n})
\le W_{2n}(x_1,\ldots,x_{2n})
:=\sum_{\pi}\prod_{\{i,j\}\in\pi}|x_i-x_j|^{-\alpha}.
\tag{1.2}
\]

特别地：所有有限阶标量核没有支撑在任意碰撞对角集上的额外测度质量；在每个紧集上属于 \(L^p\)，其中 \(1\le p<3/\alpha\)；离开所有对角集后局部本质有界。这里仍然**没有证明连续性、可微性或原题的离对角光滑性**。

这些是标量 \(S_n\) 的结论。它们不排除混合应力插入的 Ward delta 接触，也不定义点态复合算符 \(\Phi(x)^2\)。

## 2. 有限 Ising 图上的 Gaussian 上界

先在任意有限零场铁磁图证明。记

\[
w(\mathbf n)=\prod_e\frac{K_e^{n_e}}{n_e!},\qquad
Z_A=\sum_{\partial\mathbf n=A}w(\mathbf n),
\qquad\langle\sigma_A\rangle=Z_A/Z_\varnothing.
\]

所需 switching 形式为：对不同顶点 \(u,v\) 及任意偶数集合 \(A\)，

\[
Z_{A\triangle\{u,v\}}Z_{\{u,v\}}
=\sum_{\substack{\partial\mathbf n_1=A\\
                   \partial\mathbf n_2=\varnothing}}
w(\mathbf n_1)w(\mathbf n_2)
\mathbf1\{u\leftrightarrow v\text{ in }\mathbf n_1+\mathbf n_2\}.
\tag{2.1}
\]

这正是 Aizenman–Duminil-Copin, arXiv:1912.07973v4, Lemma 3.3, Eq. (3.6) 取二点源后的形式；该有限图恒等式没有四维限制。

一个直接组合证明是固定总流 \(\mathbf n\)，把每条边的 \(n_e\) 个有区别的拷贝染成两色。每一种染色携带共同权重 \(\prod_e K_e^{n_e}/n_e!\)；合法染色的数量重现分裂权重中的二项式系数。若总流中 \(u,v\) 连通，沿一条固定路径交换颜色是切换两色在 \(u,v\) 的源奇偶性的双射；不连通时不能切换，而右侧的指示函数为零。对总流求和即得 (2.1)。

取互异外点 \(x_1,\ldots,x_{2n}\)，\(A=\{x_1,\ldots,x_{2n}\}\)。在每个 \(\partial\mathbf n_1=A\) 的图分量中，源的个数为偶数，故含 \(x_1\) 的分量必含至少一个其余 \(x_j\)。因此

\[
1\le\sum_{j=2}^{2n}\mathbf1\{x_1\leftrightarrow x_j\},
\]

结合 (2.1) 并除以 \(Z_\varnothing^2\)，得到

\[
\langle\sigma_{x_1}\cdots\sigma_{x_{2n}}\rangle
\le\sum_{j=2}^{2n}G(x_1,x_j)
\Big\langle\prod_{i\notin\{1,j\}}\sigma_{x_i}\Big\rangle.
\tag{2.2}
\]

归纳即给

\[
0\le\langle\sigma_{x_1}\cdots\sigma_{x_{2n}}\rangle
\le\sum_\pi\prod_{\{i,j\}\in\pi}G(x_i,x_j). \tag{2.3}
\]

**重复外点不能丢掉。** 先按 \(\sigma_x^2=1\) 把每个重复位置配去偶数份，剩下互异奇重数的位置。对此较小集合用 (2.3)，再把每个删去的相同位置对补回 Gaussian 配对，因 \(G(x,x)=1\)，这些项原样包含在原标签集合的 Wick 和中。其余项非负，所以 (2.3) 对全部带重复标签的元组成立；全部标签成偶数时，用补回配对中的一个值为一的项即可。

固定有限标签先取自由体积极限，(2.3) 留在原模型。此证明只用了一个有源流与一个无源流的精确切换；没有假定电流簇独立交会或用 bubble 发散倒推非高斯性。

## 3. 不等式如何传到完整分布核

写格点核为正的原子测度

\[
S_{2n,a}=s_a^{2n}\sum_{x_1,\ldots,x_{2n}}
\mathbb E\prod_i\sigma_{x_i}\,
\delta_{(ax_1,\ldots,ax_{2n})}.
\]

令 \(W_{2n,a}\) 为二点原子测度的配对张量和。每个配对中，各二点因子作用在互不重复的**变量标签**上；即使取值在几何上重合，这仍然是张量积，不是同一变量上的奇异分布乘积。有限格点 (2.3) 给测度次序

\[
0\le S_{2n,a}\le W_{2n,a}. \tag{3.1}
\]

共同预极限半范数与 Hermite 张量展开给 \(S_{2n,a}\to S_{2n}\) 于完整 Schwartz 测试函数上，详见 [review-neighbor-moment.md](review-neighbor-moment.md) §4。相同论证，或正测度在每个紧集上的一致质量界与张量积的局部弱收敛，给

\[
W_{2n,a}\longrightarrow W_{2n}
\]

作为分布收敛。两种说明都不要求预极限二点函数逐点收敛。

对于任意非负 \(F\in C_c^\infty(\mathbb R^{6n})\)，对 (3.1) 取极限，得到

\[
0\le S_{2n}(F)\le\int F(X)W_{2n}(X)\,dX. \tag{3.2}
\]

正分布是 Radon 测度。(1.1) 的 \(\alpha<3\) 使每个二点因子局部可积；配对变量互不重复，故整个 \(W_{2n}\) 局部可积。测度支配 (3.2) 与 Radon–Nikodym 定理给出 (1.2)。这同时排除了在任意 Lebesgue 零集上的隐藏正或有符号标量接触测度：\(S_{2n}\) 已整体绝对连续。

奇数阶由零场对称性为零。对 \(1\le p<3/\alpha\)，每个配对因子的 \(p\) 次幂仍局部可积，有限和的 \(p\) 次幂受各项之和控制，故 \(S_{2n}\in L^p_{\rm loc}\)。没有从 \(L^p\) 推出点态光滑性。

## 4. 一个明确的碰撞预算

设所有 \(2n\) 个点位于三维球 \(B_R\)，并令

\[
D_\varepsilon=\{X:\min_{i<j}|x_i-x_j|\le\varepsilon\},
\quad 0<\varepsilon\le\min(1,R).
\]

记 \(V_R=|B_R|\)，

\[
J_R=\sup_{x\in B_R}\int_{B_R}|x-y|^{-\alpha}\,dy
\le\frac{4\pi(2R)^{3-\alpha}}{3-\alpha},
\qquad I_R:=\int_{B_R^2}|x-y|^{-\alpha}\,dx\,dy\le V_RJ_R.
\]

在任意固定 Wick 配对中，若碰撞的标签 \(i,j\) 本身配成一对，其积分至多

\[
V_R\frac{4\pi\varepsilon^{3-\alpha}}{3-\alpha}
I_R^{n-1}. \tag{4.1}
\]

若 \(i,j\) 各自配给不同标签，先积分它们的两个伙伴，再积分 \(|x_i-x_j|\le\varepsilon\)，上界为

\[
V_R\frac{4\pi}{3}\varepsilon^3J_R^2I_R^{n-2}. \tag{4.2}
\]

对有限个配对及碰撞标签取并集界，得到

\[
\boxed{\quad
\int_{B_R^{2n}\cap D_\varepsilon}S_{2n}(X)\,dX
\le C_{n,R,\alpha}\varepsilon^{3-\alpha}.
\quad} \tag{4.3}
\]

也有适用于格点核的顺序量词版本：选非负光滑 cutoff，等于一于所讨论紧集的 \(\varepsilon\) 碰撞区，支撑在稍大紧集的 \(2\varepsilon\) 碰撞区。由 (3.1) 及固定 cutoff 下的 Wick 收敛，

\[
\limsup_{a\downarrow0}
S_{2n,a}(B_R^{2n}\cap D_\varepsilon)
\le C'_{n,R,\alpha}\varepsilon^{3-\alpha}. \tag{4.4}
\]

先取 \(a\to0\)，再令 \(\varepsilon\to0\)。这不是对任意选定 \(\varepsilon(a)\) 的额外微观速率声明；尽管可由单调性得到某些对角序列控制，本稿不擅自交换两个带速率的估计。

## 5. 四点符号与应力证书的正探针

有限模型的四点恒等式（上述论文 Eq. (3.11)）给 \(U_{4,a}\le0\)。完整核极限保留这一分布符号。由第 3 节的绝对连续性，\(U_4=S_4-W_4\) 具有非正的局部可积函数代表。

设实测试函数 \(f_1,\ldots,f_4\) 有非负 Schwartz 包络 \(g_i\ge|f_i|\)。先在格点逐项求和，再取矩极限，得

\[
|U_4(f_1,f_2,f_3,f_4)|
\le -U_4(g_1,g_2,g_3,g_4). \tag{5.1}
\]

尤其若 \(g\ge|f|\)，则

\[
|\kappa_4(\Phi(f))|\le-\kappa_4(\Phi(g)). \tag{5.2}
\]

所以此前实极化构造的任意非零第四累积量，可进一步变成一个**非负 Schwartz 测试函数上的严格负第四累积量**。若原见证紧支撑，可选紧支撑的非负光滑包络。

对 [两方向证书](lattice-os-certificate.md) 还能避免极化损失。设四个正半空间 bump 为非负 \(f_1,f_2,f_3,f_4\)，令

\[
P=s^{2\Delta}[\Phi(f_1)\Phi(f_2)-\Phi(f_3)\Phi(f_4)],
\quad h=f_1+f_2+f_3+f_4,
\quad g=h+\theta h.
\]

其反射连通组合 \(K_4(P)\) 有四个系数为 \(\pm s^{4\Delta}\) 的项。每一项的绝对值都由 \(-U_4(g,g,g,g)\) 的非负多线性展开中的相应项覆盖；四项对应不同的有标签选择，因此总和也被覆盖。于是

\[
\boxed{\quad
0<K_4(P)\le s^{4\Delta}\big[-\kappa_4(\Phi(g))\big].
\quad} \tag{5.3}
\]

这将有符号、反射的非高斯证书直接接到通常的正磁化探针。构造的 \(g\) 跨越两侧半空间；没有要求非高斯见证仍只在正半空间。

式 (5.1)–(5.3) 实际只需要场 law／矩极限及铁磁四点符号，并不需要 (1.1) 的 Riesz 核或点态四点函数。它们也没有提供尚缺的 (N)、(F) 或非零 \(K_4(P)\)。

## 6. 来源审计

- Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，Lemma 3.3、Eqs. (3.6)、(3.11)：只用维数无关的有限随机流恒等式。第 2 节另给所用 Gaussian 上界的直接推导。
- 本稿**不使用**该文 §6.3 印刷 Eq. (6.44) 中高阶余项的具体写法。其与原作者后来重述的 Gaussian 余项需区别，见 [Lee–Yang 证书](lee-yang-certificate.md) 的来源说明；简单 Wick 上界不受此问题影响。
- 纯幂二点核只是显式条件。严格的三维二点指数存在、全标度 law 唯一性、非高斯性和全部 Möbius 协变尚未由这些支配界证明。
