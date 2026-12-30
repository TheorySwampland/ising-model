# 铁磁矩桥接的独立复核与本单元接口

日期：2026-10-07。其他 unit 只读、地位平等。核查快照为 `9a6f54e80dde7256554c160575daefc5797b2065`；本稿不修改来源，也不将其结论直接充作前提。

## 1. 来源及核查结论

核读 3.3.4 单元下列完整证明：

| 文件 | Git blob | 本次核查范围 |
| --- | --- | --- |
| `work/moment-transfer.md` | `309bc0398f2808c51fc6410d8c9216f7043d40e9` | 非负射线 GHS、绝对系数比较、Schwartz 包络、Paley–Zygmund、全矩传递 |
| `work/regularity-transfer.md` | `7beaaf6e9ac3fa9777b893c37784d6a35a5e178a` | 闭图连续性、定量包络、全阶共同半范数、Hermite 完整测试函数界 |
| `work/variance-field.md` | `1c7ccfc72cf2aad1a5794d9a099f65a0ec49e15c` | 块方差规范、真实 Hilbert 紧性、非零性、一般 mesh 比较及有限对称性 |

仓库路径前缀为 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/`。可在 [固定快照的矩桥接](https://github.com/TheorySwampland/ising-model/blob/9a6f54e80dde7256554c160575daefc5797b2065/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/moment-transfer.md) 及相邻文件查看来源。

**结论：上述范围通过独立核查。** 特别是，对原题这类零场铁磁场，已有 `S′` 依分布收敛确实自动给全部固定 Schwartz 混合矩收敛。这是来源单元已完成的桥接，不记作本单元的新发现。下面重新给出本单元后续实际需要的推导，并将共同半范数加强到预极限。

## 2. 非负探针为何足够

写原模型的场为

\[
X_a(f)=s_a\sum_x\sigma_x f(ax),\qquad s_a\ge0.
\]

在有限铁磁图、零场及非负权重 \(w\) 下，\(M=\sum w_x\sigma_x\) 满足

\[
\mathbb Ee^{tM}\le e^{t^2\mathbb EM^2/2},\qquad
\mathbb EM^4\le3(\mathbb EM^2)^2. \tag{2.1}
\]

第一式可由 GHS 完整推导：\(F(t)=\log\mathbb Ee^{tM}\)，\(t\ge0\) 时外场为 \(tw\ge0\)，故 \(F'''(t)\le0\)，进而 \(F''(t)\le F''(0)\)。积分两次并用零场对称性处理负 \(t\)。第二式是点态 Lebowitz 不等式乘非负权重后求和。GHS 的任意有限图、非均匀非负场版本已直接核对 Camia–Garban–Newman, arXiv:1205.6610v5, Theorem 3.6；Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3 和 Remark 1.4 提供另一核对。这里没有使用两篇文章的维数特定标度定理。

有限支撑观测量先取自由体积极限。固定 \(a\) 时 Schwartz 采样系数绝对可和，其截断误差被系数的 \(\ell^1\) 尾确定性控制，因此 (2.1) 延拓到无限和；没有在无限体积对形式配分函数求导。

若 \(V=\mathbb EM^2>0\)，Paley–Zygmund 给

\[
\mathbb P(|M|\ge\sqrt{V/2})\ge\frac1{12}. \tag{2.2}
\]

所以一族这样的非负权重探针若紧，方差就一致有界。这一结论不能用于任意有符号探针：两个高度相关自旋之差可由稀少事件承载发散方差。

对任意有限实 Schwartz 族 \(f_1,\ldots,f_m\)，取固定非负 bump \(\chi\)，在每个单位立方体上以 \(\sup\sum_i|f_i|\) 为系数叠加平移的 \(\chi\)，得到

\[
g\in\mathcal S,\qquad g\ge\sum_i|f_i|. \tag{2.3}
\]

和局部有限，系数快速衰减，所以所有导数也快速衰减。不能直接把非光滑的绝对值当作 Schwartz 函数。

GKS 第一不等式使每个自旋单项式期望非负。对偶次幂逐项比较，再求指数级数，得

\[
\mathbb E\exp\Big(\sum_i t_iX_a(f_i)\Big)
\le\exp\Big(\frac12\|t\|_\infty^2\mathbb EX_a(g)^2\Big). \tag{2.4}
\]

这里的逐系数比较针对自旋展开，由 GKS 保证；没有从两个一般指数函数的大小反推 Taylor 系数大小。

场紧性使 \(X_a(g)\) 紧，(2.2) 提供 (2.4) 的一致代理。Chernoff 和尾积分给全部固定阶绝对矩界，Hölder 给任意有限次混合单项式的一致可积性。场依分布收敛提供有限维联合依分布收敛，故全部混合矩沿同一索引范围收敛。全序列只推出全序列；子序列只推出同一子序列。

## 3. 预极限的共同半范数

本节补足本单元在移动测试函数、Ward 余项和完整 Schwinger 测试函数中所需的统一性。取一个紧的场族；或者取一个依分布收敛的序列。原题的全 mesh 纯幂族也适用：每个固定探针在足够小 mesh 上有界，远离零的 mesh 区间则由 \(s_a=c a^{3-\Delta}\) 与 Schwartz 采样的确定性界控制。

所有场首先定义在同一个固定自旋概率空间上。每个

\[
T_a:\mathcal S_\mathbb R\longrightarrow L^2(\mu_{\beta_c}^{\mathrm f}),
\qquad T_af=X_a(f)
\]

是连续线性映射。第 2 节给每个 \(f\) 的 \(\sup_a\|T_af\|_2<\infty\)。Schwartz 空间是 Fréchet、因而 barrelled，Banach–Steinhaus 给共同的整数 \(N,k\) 与常数 \(C\)：

\[
\sup_a\|X_a(f)\|_2\le Cq_{N,k}(f),\quad
q_{N,k}(f)=\max_{|\alpha|\le k}\sup_x(1+|x|)^N|\partial^\alpha f(x)|.
\tag{3.1}
\]

也可直接用 Baire：闭集 \(\{f:\sup_a\|T_af\|_2\le j\}\) 覆盖 \(\mathcal S\)，其中一个有内点；差集给零点邻域，再用齐次性得到 (3.1)。这个版本也适用于各 \(a\) 使用不同概率空间的连续半范数 \(\|X_a(f)\|_2\)。

对单个 \(f\) 使用第 2 节的单位立方体包络 \(g_f\)。所有导数作用在固定 bump 上，且每点只有固定个数的重叠项，所以

\[
q_{N,k}(g_f)\le C_{N,k,\chi}p_N(f),\qquad
p_N(f)=\sup_x(1+|x|)^N|f(x)|. \tag{3.2}
\]

代入 (2.4)，得到对所有 \(a,f,t\) 共同有效的

\[
\boxed{\quad
\mathbb Ee^{tX_a(f)}\le e^{A^2t^2p_N(f)^2/2},\qquad
\sup_a\|X_a(f)\|_p\le C_pA p_N(f).
\quad} \tag{3.3}
\]

因此 \(f_a\to f\) 于 Schwartz 空间时，\(X_a(f_a)-X_a(f)\to0\) 于每个固定 \(L^p\)；若 \(p_N(f_a-f)=O(a^r)\)，该差为 \(O(a^r)\)。这是真正支持移动探针代入的界，而不是把逐点矩收敛当作一致收敛。

取 Hölder 并积分亚高斯尾，还得到

\[
\sup_a\mathbb E\left|\prod_{j=1}^nX_a(f_j)\right|
\le B^n\sqrt{n!}\prod_jp_N(f_j),\qquad n\ge1. \tag{3.4}
\]

例如可用 \(\Gamma(1+n/2)\le\sqrt{n!}\) 和 \(B=2\sqrt2 A\)。所有阶共用 \(N,A\)。已有极限保留这些界。

## 4. 完整测试函数与来源的 Hilbert 计算

式 (3.4) 先控制纯张量。用三维实 Hermite 基 \(h_\nu\)、\(\lambda_\nu=2|\nu|+4\)，升降公式给某个固定 \(r\) 的 \(p_N(h_\nu)\le C\lambda_\nu^r\)。任意固定 \(n\) 的 \(F\in\mathcal S(\mathbb R^{3n})\) 有 Schwartz 收敛的 Hermite 张量级数；取 \(q>r+3/2\)，Cauchy–Schwarz 用

\[
\sum_\nu\lambda_\nu^{-2(q-r)}<\infty
\]

使作用级数一致绝对收敛。因此固定探针的混合矩收敛提升为

\[
S_{n,a}\longrightarrow S_n\quad\text{于 }\mathcal S'(\mathbb R^{3n})
\text{ 的分布意义}. \tag{4.1}
\]

此处没有宣称范数收敛。来源 `regularity-transfer.md` 还完整跟踪 \(n\) 的依赖：\(\prod_{j=1}^nH_j^q\) 的总导数阶、乘法次数至多 \(2qn\)，再加固定线性于 \(n\) 的可积尾权，可取固定 \(s,D\) 得

\[
|S_n(F)|\le D^n\sqrt{n!}\,|F|_{sn}.
\]

该核算已重新逐项检查；它是一个明确的 OS 增长正则性界，不等于全部 OS 公理或离对角光滑性。

来源 `variance-field.md` 的独立构造也通过：以真实块方差 \(\Gamma_L\) 归一化时，\(\|\Psi_L(f)\|_2\le\sum_z\sup_{z+[0,1]^3}|f|\)；三维 Hermite 上界为 \(C\lambda^3\)，故 \(H^{-5}\) 二阶矩一致有界，并在 \(H^{-6}\) 紧。\(H^{-5}\) 到 \(H^{-6}\) 的紧嵌入、其到强 \(\mathcal S'\) 的连续嵌入、正探针的非零极限及一般 mesh 的均方比较均成立。这个构造使用的规范 \(\Gamma_L^{-1}\) 尚未识别为题面的固定纯幂，也未证明子序列唯一性。

## 5. 对本单元已有稿件的修订方式

此前稿件将“全 Schwartz 矩收敛”列为连续接口的显式输入，数学命题并没有因此出错；现在对**实际铁磁场依分布极限**，这项输入可以由第 2 节自动供给。第三批非高斯证书若接到这样的场极限，不再另要求四阶一致可积性。

同理，辅助场与自旋场的差若在固定测试的每个 \(L^p\) 中趋零，(3.3) 自动提供旧版 [auxiliary-field.md](auxiliary-field.md) 与 [auxiliary-ward.md](auxiliary-ward.md) 所需的一致矩包络。这不证明正确纯幂规范下的紧性，也不提供应力的 (N)、(F)。

来源归属及边界保留：块方差紧性、从场 law 到矩、极限共同正则性已有 3.3.4 完整证明；本稿的作用是独立核查、补足本单元实际使用的预极限统一性，并将其接入后续 [平移恢复](translation-restoration.md)、[标量接触控制](scalar-contact.md) 与 [聚类传递](cluster-transfer.md)。
