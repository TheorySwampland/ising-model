# 从二点衰减到完整标量聚类

日期：2026-10-07。以下结论适用于指定零场铁磁 Ising 场的任一已有 `S′` 依分布极限。证明以有限图正关联和光滑包络为起点，不假设共形性、不使用应力 Ward 恒等式。

## 1. 条件及结论

**第五批接续。** [power-tightness.md](power-tightness.md) 已证明固定幂全族紧性供给任何 law 子极限的二点衰减上界，从而满足本稿的条件 (1.1)。在这个全尺度前提下，完整聚类无需等待精确 Riesz 等式；若仅有方差规范的非零子序列场，或仅有任意稀疏尺度局部控制，则未由该论证证明 (1.1)。本稿以下条件传递证明保留原貌。

设 \(\Phi_a\Rightarrow\Phi\) 沿一个固定索引范围成立。全部 Schwartz 混合矩、一致可积性及共同半范数由 [review-neighbor-moment.md](review-neighbor-moment.md) 提供。连续平移不变性由精确格点平移及移动探针界传递，见 [translation-restoration.md](translation-restoration.md)；此步对子序列极限也成立。

只要极限二点型满足

\[
C(h,\tau_tk):=\mathbb E\Phi(h)\Phi(\tau_tk)\longrightarrow0
\quad(|t|\to\infty) \tag{1.1}
\]

对所有非负 \(h,k\in\mathcal S\) 成立，就有全部 Schwartz 多项式的聚类。这里 \((\tau_tk)(x)=k(x-t)\)。特别地，题面的 Riesz 二点核

\[
C(x,y)=|x-y|^{-\alpha},\qquad 0<\alpha<3,
\tag{1.2}
\]

满足 (1.1)，并给有界 Lipschitz 柱函数的定量协方差衰减。因而一旦原模型的场极限与规范二点核已经证明，原题的**聚类部分不再需要一项独立的高阶临界估计**。

本稿不证明 (1.1) 或 (1.2) 已对未知极限成立，也不从有限格距临界态的聚类直接交换标度与无穷远极限。

## 2. 有限自旋上的有符号 Lipschitz 协方差界

记 \(\mu\) 为任意有限图的铁磁 Ising 测度。它具有正关联：对坐标单调增加的实函数 \(F,G\)，\(\operatorname{Cov}_\mu(F,G)\ge0\)。该性质通常称 FKG 正关联；第 7 节给本稿足够的直接证明。

设实函数 \(F,G\) 在翻转第 \(x\) 个自旋时的变化分别不超过 \(2l_x,2m_x\)，其中 \(l_x,m_x\ge0\)。令

\[
u=\sum_xl_x\sigma_x,\qquad v=\sum_xm_x\sigma_x.
\]

四个函数 \(u+F,u-F,v+G,v-G\) 都单调增加。于是

\[
\operatorname{Cov}(u\pm F,v\pm G)\ge0
\]

对四种符号均成立。将同号两式相加、异号两式相加，分别得到下界和上界：

\[
\boxed{\quad
|\operatorname{Cov}(F,G)|
\le\operatorname{Cov}(u,v)
=\sum_{x,y}l_xm_y\operatorname{Cov}(\sigma_x,\sigma_y).
\quad} \tag{2.1}
\]

不需要 \(F,G\) 自身单调，也不需要它们的支撑不交。在零场，右侧就是 \(\sum l_xm_yG(x,y)\)。它始终保留绝对系数包络，不能将有符号应力二次型代入作为一个更小的方差代理。

对于

\[
F=\mathcal F(\Phi_a(f_1),\ldots,\Phi_a(f_p)),
\quad
G=\mathcal G(\Phi_a(g_1),\ldots,\Phi_a(g_q)),
\]

其中 \(\mathcal F,\mathcal G\) 是实有界、逐坐标全局 Lipschitz 函数，常数分别为 \(L_i,M_j\)，可取

\[
l_x=s_a\sum_iL_i|f_i(ax)|,
\qquad m_y=s_a\sum_jM_j|g_j(ay)|. \tag{2.2}
\]

若 \(h,k\in\mathcal S\) 非负且
\(h\ge\sum_iL_i|f_i|\)、\(k\ge\sum_jM_j|g_j|\)，由 \(G(x,y)\ge0\) 得

\[
|\operatorname{Cov}(F,G)|\le\mathbb E\Phi_a(h)\Phi_a(k).
\tag{2.3}
\]

有限支撑先取自由体积极限。固定 \(a\) 的绝对可和系数截断有确定性 \(\ell^1\) 误差，故 (2.3) 延拓到任意固定 Schwartz 族。此证明没有对带任意边界的条件协方差误用零场不等式。

## 3. 传递到极限与 Riesz 速率

对于固定 \(t\)，场依分布收敛使 (2.3) 左侧的有界连续柱函数协方差收敛；自动二阶矩收敛处理右侧。因此

\[
\boxed{\quad
\left|\operatorname{Cov}\left(
\mathcal F(\Phi(f_1),\ldots),
\mathcal G(\Phi(\tau_tg_1),\ldots)\right)\right|
\le C(h,\tau_tk).
\quad} \tag{3.1}
\]

在 (1.2) 下，\(C(h,\tau_tk)\) 是 Riesz 核与一个非负 Schwartz 卷积的卷积，故

\[
C(h,\tau_tk)\le C_{h,k,\alpha}(1+|t|)^{-\alpha}.
\tag{3.2}
\]

可直接核算：令该 Schwartz 卷积为 \(b(z)\)，将积分分为 \(|z|\le|t|/2\) 和其补集。第一部分的 Riesz 因子至多 \(2^\alpha|t|^{-\alpha}\)；补集在 \(|z-t|\le1\) 处用 \(\alpha<3\) 的局部可积性与 \(b\) 的快速衰减，在 \(|z-t|>1\) 处用 Riesz 因子至多一和 Schwartz 尾。取尾幂大于 \(3+\alpha\) 即得 (3.2)。对有界 \(t\) 的常数由同一局部可积性控制。

(3.1) 因而证明有界 Lipschitz 柱函数的混合协方差趋零。给定任意两个有界 Borel 柱函数，可在各自有限维边缘分布的 \(L^2\) 中用有界 Lipschitz 函数逼近；有限维 Borel 概率是 Radon 测度，先截到紧集再作连续／Lipschitz 逼近即可。平移不变性使被平移一侧的逼近误差与 \(t\) 无关，Cauchy–Schwarz 去掉逼近后，得到所有有界柱函数的聚类。

这里没有声称对任意随 \(t\) 变化的事件或边界条件有统一空间混合常数。

## 4. 多项式及一个可选的定量界

取实多项式 \(P\) 和 \(Q\)，次数分别为 \(p,q\ge1\)，作用于两个固定有限 Schwartz 测试族。将它们在评价向量的 \(\ell^\infty\) 球半径 \(K\) 内保留，以光滑 cutoff 在半径 \(2K\) 外截为零，得到 \(P_K,Q_K\)。当 \(K\ge1\) 时，各坐标 Lipschitz 常数分别至多

\[
C_PK^{p-1},\qquad C_QK^{q-1}.
\]

共同亚高斯尾给

\[
\|P-P_K\|_2+\|Q-Q_K\|_2\le C e^{-cK^2}. \tag{4.1}
\]

多项式尾中的有限次幂可吸收到稍小的 Gaussian 指数中。平移后评价向量的边缘分布不变，故 (4.1) 对平移参数一致；不能用一个随平移增长的 Schwartz 半范数代替这一步。

用 (3.1) 控制截断协方差，再用 Cauchy–Schwarz 控制截断误差，在 Riesz 情形得到

\[
|\operatorname{Cov}(P,\tau_tQ)|
\le C K^{p+q-2}(1+|t|)^{-\alpha}+Ce^{-cK^2}.
\tag{4.2}
\]

选择 \(K\) 为适当常数倍的 \(\sqrt{\log(2+|t|)}\)，得到

\[
|\operatorname{Cov}(P,\tau_tQ)|
\le C'(1+|t|)^{-\alpha}
[\log(2+|t|)]^{(p+q-2)/2}. \tag{4.3}
\]

常数允许依赖固定测试函数与多项式；一个多项式为常数时协方差为零。这个对数损失只是截断方法的代价，没有主张最优的高阶聚类速率。

不需定量速率时，先固定 \(K\)，用 (1.1) 令 \(|t|\to\infty\)，再令 \(K\to\infty\)，即可在更一般的二点衰减条件下得到聚类。

## 5. 完整 Schwinger 测试函数

以上首先证明纯张量的陈述：

\[
S_{r+s}(f_1,\ldots,f_r,\tau_tg_1,\ldots,\tau_tg_s)
\longrightarrow S_r(f_1,\ldots,f_r)S_s(g_1,\ldots,g_s).
\tag{5.1}
\]

还须检查任意 \(F\in\mathcal S(\mathbb R^{3r})\)、\(G\in\mathcal S(\mathbb R^{3s})\)，不能仅把纯张量结论重新命名为完整公理。

由随机样本 \(\Phi\in\mathcal S'\)，其有限张量幂可作用于 \(F\)。也可先把 \(F\) 在 Schwartz 拓扑中用有限 Hermite 张量和 \(F_N\) 逼近，定义

\[
P_F=\lim_{N\to\infty}\langle\Phi^{\otimes r},F_N\rangle
\quad\text{于 }L^2.
\]

极限存在，因为 \(S_{2r}\) 在完整 Schwartz 测试函数上连续：

\[
\mathbb E|P_{F_N}-P_{F_M}|^2
=S_{2r}((F_N-F_M)\otimes(F_N-F_M))\longrightarrow0
\]

对实函数成立，复函数在第一因子取共轭即可。逐样本的分布连续性使该 \(L^2\) 定义与张量分布作用一致。\(Q_G\) 同理。

场平移在 \(L^2\) 上保持范数，所以

\[
\|\tau_tQ_G-\tau_tQ_{G_N}\|_2
=\|Q_G-Q_{G_N}\|_2.
\]

用这一与 \(t\) 无关的误差控制，先在有限张量和上使用 (5.1)，再令 \(N\to\infty\)，得到

\[
\boxed{\quad
S_{r+s}(F\otimes\tau_t^{\otimes s}G)
\longrightarrow S_r(F)S_s(G),\qquad |t|\to\infty.
\quad} \tag{5.2}
\]

这覆盖通常标量 Schwinger 聚类的完整 Schwartz 测试函数形式。没有声称相应点态光滑函数已经存在。

## 6. 原题中的位置

原题若已有固定纯幂的全 `S′` law 极限及规范 Riesz 二点核，则如下环节现在均有独立桥接：所有 Schwartz 混合矩、明确的全阶正则性界、连续平移、立方群对称性、坐标平面的反射正性，以及本稿的全部 Schwinger 聚类。

完整 Euclidean 旋转恢复、离对角光滑性、非高斯性、重整化应力的局部响应与全 Möbius 协变仍需证明。仅有二点旋转对称性，不足以将它们自动补齐。

## 7. 正关联的直接有限图证明

为使 (2.1) 的输入可检查，下面不依赖未读取的 FKG 原始全文给出一个足够的证明。有限铁磁 Ising 图中，给定其余自旋时，

\[
\mathbb P(\sigma_i=1\mid\sigma_{j\ne i})
=\frac{1+\tanh(h_i+\sum_jK_{ij}\sigma_j)}2
\]

逐坐标单调增加。设当前自旋向量正关联，且取独立均匀 \(U\in[0,1]\)。联合向量仍正关联：对两个增加函数先对 \(U\) 条件期望，协方差分解的一项由单变量 Chebyshev 不等式非负，另一项由原向量的正关联非负。

用规则 \(\sigma_i'=1\) 当且仅当 \(U\ge1-p_i(\sigma)\)，其余坐标不变。这是原自旋和 \(U\) 的单调映射，所以一次 heat-bath 更新保持正关联。初始全负确定性配置正关联，依次更新各顶点的每个有限时刻也正关联。

有限耦合保证条件概率严格位于零与一之间；一个完整 sweep 能以正概率到达任意配置，故有限状态链不可约、非周期。每次 heat-bath 更新保持目标 Gibbs 分布，因而 sweep 链收敛到它。有限集合上的期望连续，所以目标 Gibbs 分布正关联。零场自由体积极限再保留固定 cylinder 的这一性质。

历史来源为 C. M. Fortuin, P. W. Kasteleyn, J. Ginibre, *Correlation inequalities on some partially ordered sets*, CMP **22**, 89–103 (1971), [DOI](https://doi.org/10.1007/BF01651330)。本轮出版方页面核对了书目与正关联应用范围，PDF 入口跳转到页面；本稿实际使用的是上述完整有限图推导。式 (2.1) 的四个单调函数组合也已逐项展示。
