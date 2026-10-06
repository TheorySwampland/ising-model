# 当前状态

原始联合问题尚未解决。完整题面保存在 [input/problem.md](../input/problem.md)。本批完成局域极向量的代数约化、允许系数和支撑随网格变化的双线性估计，以及引用假设核查。所有已证结论均保留其实际格点输入和适用范围。

## 本批已证结果

### 1. 双线性向量的实际格点估计

令 \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}\)、\(B_N=\sum_{|x|_\infty\le N}G(x)^2\)。对任意有限但可随 \(a\) 改变的表示

\[
V_a=\sum_j\gamma_{a,j}(I-\tau_{-t_{a,j}})(\sigma_{r_{a,j}}\sigma_{s_{a,j}}),\qquad L_a=\sum_j|\gamma_{a,j}|\,|t_{a,j}|_1,
\]

证明了

\[
\operatorname{Var}\!\left(a\sum_x f(ax)\tau_xV_a\right)\le C_f aL_a^2B_{\lceil R/a\rceil}.
\]

该不等式直接适用于指定的临界自由态；不假设临界指数或标度极限。所有支撑位置和直径可任意增长，预算只通过 \(L_a\) 进入。Schwartz 版本也已证明。进一步证明原生条件等价

\[
B_N=o(N)\quad\Longleftrightarrow\quad\chi_N=o(N^2)\quad\Longleftrightarrow\quad NG(Ne_1)\to0.
\]

这些小量条件尚未在实际临界模型中建立。在假设 \(G(x)\le C(1+|x|)^{-2\Delta}\)、\(1/2<\Delta<3/4\) 时，方差上界为 \(C_fL_a^2a^{4\Delta-2}\)；\(\Delta=3/4\) 时为 \(C_fL_a^2a\log(e/a)\)。更大指数的一般代数分支会与实际模型已知的临界泡图发散矛盾，因此不作为实际模型可实现假设。证明和来源见 [running-bilinear-vector-bound.md](../work/running-bilinear-vector-bound.md)，复核见 [review-running-bilinear.md](../work/review-running-bilinear.md)。

### 2. 非平凡局域极向量首次出现在四个不同自旋

有限自旋多项式模平移散度的商由有限点集的平移轨道给出。反演在双点轨道上是恒等作用，因此所有偶自旋、反演奇的双线性向量均为散度。四自旋例子

\[
V_i=\sigma_0(\sigma_{e_i}-\sigma_{-e_i})\prod_{j\ne i}(\sigma_{e_j}+\sigma_{-e_j})
\]

给出三个线性独立、非零的极向量商类。其协方差是一个明确的 64 项带符号八自旋和；内部簇形状翻转不能替换成整个簇的平移。证明还构造了兼容尺度、立方/正交对称和分离点解析性的假想维数二匹配系数，说明这些运动学输入本身不能排除它。该系数不是实际 Ising 算符的构造，也不证明原始随机变量可紧或可重整化。详见 [virial-source-audit.md](../work/virial-source-audit.md)。

整数及有理数检查已通过：八个不同平移轨道、48 个带符号坐标置换、三个分量的正交性、\(\rho^2=9/4\) 与偏斜矩 \(q_i=s_i/8\)。完整结果在 [virial-tetrahedra.json](../checks/virial-tetrahedra.json)。

## 引用审查改变了哪些可用输入

DTW 的尺度到共形论证中，等朴素连续极限的局域离散化具有相同主导分离相关的非微扰匹配，是额外假设。后续论文仍明确保留这一未证输入。不能把其中的向量导数增益直接当作从本题硬自旋模型推出的定理。局域场的重构也不会自动给出适当定义域上的局域应力张量。相关版本、公式、证明位置及误用边界保存在 [文献审查](../work/virial-source-audit.md)。

## 活跃核心问题

正在进一步处理有限随机电流中的确定性源路径：把源移动的响应分为占据数重加权和新增几何连接，检验哪些项能在实际两点估计下消失。另需精确核对局域相乘的接触项，以免把积分向量的普通 \(L^2\) 消失误用于共位 Ward 插入。当前所有向量结论都没有补齐这两类抵消。

## 原题义务

| 义务 | 本 unit 状态 |
|---|---|
| O1：固定纯幂归一化与严格指数区间 | 未解决 |
| O2：全序列场极限与全部 Schwartz 混合矩 | 未解决 |
| O3：同一指定极限的非高斯性 | 未解决 |
| O4：指定最终场的全部 OS 公理 | 未解决 |
| O5：包含特殊共形变换的完整协变性 | 未解决 |

有限代数、条件衰减和某个局域向量子空间的控制，不等于完成原始联合命题。
