# 非负磁化探针的 Lee–Yang 证书、全矩误差与非高斯性的等价判据

日期：2026-10-07。模型始终为题面的零场、最近邻、三维临界自由态；本稿的有限图引理适用于任意零场两体铁磁 Ising 图。

**结果定位。** 对任何已经存在的实际 Ising 场依分布极限，非高斯性等价于某个固定非负、光滑、紧支撑探针具有严格负的四阶累积量。这不是一般随机场的事实，而来自 Lee–Yang 类在本极限中的闭性。还可把同一条件写成正确归一化后的磁场生成函数有不逃向无穷的零点。

这给 [反射证书](lattice-os-certificate.md) 和 [真实 current 判据](current-intersection.md) 一个共同的标量输出，并提供所有高阶矩偏离 Wick 的定量上界。本稿没有证明原临界模型中这个输出有统一正下界，也没有证明题面的纯幂场极限存在。

## 1. 正探针的 Lee–Yang 性质如何通过真正的场极限

设

\[
X_a(f)=s_a\sum_{x\in\mathbb Z^3}\sigma_x f(ax),\qquad s_a\ge0,
\tag{1.1}
\]

沿指定索引范围在 \(\mathcal S'\) 依分布收敛到 \(\Phi\)。该范围可以是原题的全 mesh，也可以是已经选定的子序列；下文始终沿同一范围取极限。块方差归一化的非零子序列也适用。

任意非负规范 \(s_a\) 的全 mesh 版本也可使用后文的共同半范数：取固定 \(g_0\in C_c^\infty\)、\(g_0\ge0\)、\(g_0(0)>0\)。正探针紧性与四阶界使 \(V_{a,g_0}\) 在所有充分小的 a 上一致有界，而 GKS 与 \(G(0)=1\) 给 \(s_a^2g_0(0)^2\le V_{a,g_0}\)。于是 \(s_a\) 本身在这个共同小 mesh 范围有界。对于任意固定 f，远离零的剩余 mesh 区间再由 Schwartz 采样的确定性界控制，便得到供 Banach–Steinhaus 使用的逐点一致 \(L^2\) 有界性。完整细节见本稿的独立复核记录。

固定实 \(f\ge0\)、\(f\in\mathcal S\)，记

\[
M_{a,f}(z)=\mathbb E e^{zX_a(f)},\qquad
V_{a,f}=\mathbb EX_a(f)^2.
\]

由 [矩桥接的独立复核](review-neighbor-moment.md)，正探针紧性、Lebowitz 四阶界与 Paley–Zygmund 给 \(\sup_aV_{a,f}<\infty\)，且 GHS 给

\[
|M_{a,f}(z)|\le\mathbb E e^{(\operatorname{Re}z)X_a(f)}
\le\exp\!\left(\frac{V_{a,f}}2(\operatorname{Re}z)^2\right).
\tag{1.2}
\]

每个固定 \(a\) 的 Schwartz 采样系数绝对可和，故 \(X_a(f)\) 是有界随机变量，\(M_{a,f}\) 为整函数。

在有限铁磁图上，多变量 Lee–Yang 定理对非负权重的射线断言：\(M_{a,f}\) 的零点只能位于虚轴。这里使用的是 C. M. Newman (1975), Theorem 1 的精确版本，允许不同的非负权重，也允许部分权重为零。先对固定有限支撑观测量取自由体积极限，再以确定性的系数 \(\ell^1\) 尾去掉支撑截断。这两步均在复平面的紧集上给生成函数的一致收敛；Hurwitz 定理在左右开半平面分别保持无零点性质。归一化值 \(M_{a,f}(0)=1\) 排除了恒零极限。

现在取场标度极限。式 (1.2) 给局部一致的解析界；对每个固定复数 \(z\)，\(e^{zX_a(f)}\) 的绝对值由更高指数矩一致可积控制，所以依分布收敛给

\[
M_{a,f}(z)\longrightarrow M_f(z):=\mathbb E e^{z\Phi(f)}.
\]

解析紧性与唯一性将此提升为复紧集上的一致收敛。因此 \(M_f\) 是偶整函数，只有纯虚零点，并满足 Gaussian 阶增长界 (1.2) 的极限形式。各阶导数也一致收敛；这与实际场的全矩传递相符。

此处仅使用 \(f\ge0\) 的 Lee–Yang 性质。有符号探针的生成函数虽同样整，但没有把它擅自归入同一零点类。

## 2. 因子分解、四阶缺陷与零点

Newman (1975), Proposition 2 给出这一类偶生成函数的规范分解：

\[
\boxed{\quad
M_f(z)=e^{\gamma_f z^2}\prod_j\left(1+\frac{z^2}{\rho_{j,f}^2}\right),
\quad \gamma_f\ge0,
\quad 0<\rho_{1,f}\le\rho_{2,f}\le\cdots,
\quad \sum_j\rho_{j,f}^{-2}<\infty.
\quad}
\tag{2.1}
\]

零点按重数记录为 \(\pm i\rho_{j,f}\)；乘积允许为空、有限或无限。非负的 Gaussian 因子参数十分关键，不能用带任意符号的形式 Hadamard 分解替代它。

为简化记号，本节省略 \(f\)。令

\[
V=\mathbb E\Phi(f)^2,\qquad
D=-\kappa_4(\Phi(f))=3V^2-\mathbb E\Phi(f)^4.
\]

在零点以内展开 \(\log M\)，由局部一致可和性逐项求导，得到

\[
V=2\gamma+2\sum_j\rho_j^{-2},\qquad
\boxed{D=12\sum_j\rho_j^{-4}\ge0},
\tag{2.2}
\]

以及对 \(m\ge2\)，

\[
\kappa_{2m}=(-1)^{m-1}\frac{(2m)!}{m}
\sum_j\rho_j^{-2m}.
\tag{2.3}
\]

故 \(D=0\) 当且仅当乘积为空，当且仅当 \(\Phi(f)\) 是中心 Gaussian（包括零变量）。这是 Newman Theorem 3 在本模型极限中的具体应用。

若 \(D>0\)，最近零点存在，且有两个方向的可用界：

\[
\boxed{\quad
\left(\frac{12}{D}\right)^{1/4}
\le\rho_1\le\sqrt{\frac{6V}{D}}.
\quad}
\tag{2.4}
\]

左侧来自 \(\sum_j\rho_j^{-4}\ge\rho_1^{-4}\)。右侧来自
\(\sum_j\rho_j^{-4}\le\rho_1^{-2}\sum_j\rho_j^{-2}\le\rho_1^{-2}V/2\)。这些方向不能颠倒。若 \(V>0\)，写无量纲缺陷 \(g=D/V^2\) 及单位方差变量的最近零点 \(\widehat\rho_1=\sqrt V\rho_1\)，则

\[
(12/g)^{1/4}\le\widehat\rho_1\le(6/g)^{1/2}.
\tag{2.5}
\]

## 3. 对所有偶数矩的显式误差界

以下系数论证是本稿为后续使用重新推导的定量版本，不从一般函数大小推断 Taylor 系数大小。

令 \(q_j=\rho_j^{-2}\)，并以 \(\preceq\) 表示实幂级数逐系数不等式。对 \(q\ge0\)，直接比较 \(w^k\) 系数得到

\[
0\preceq e^{qw}-(1+qw)
\preceq\frac{q^2w^2}{2}e^{qw}.
\tag{3.1}
\]

因为 \(1/k!\le 1/[2(k-2)!]\) 对所有 \(k\ge2\) 成立。有限乘积以逐因子望远镜展开；所有剩余系数非负，并且 \(1+q_jw\preceq e^{q_jw}\)。因此

\[
0\preceq
e^{(\gamma+\sum_jq_j)w}-e^{\gamma w}\prod_j(1+q_jw)
\preceq
\frac{w^2}{2}\left(\sum_jq_j^2\right)
e^{(\gamma+\sum_jq_j)w}.
\]

先做有限乘积，再由 \(\sum q_j<\infty\) 的局部一致收敛取极限，可得

\[
\boxed{\quad
0\preceq e^{Vw/2}-M(\sqrt w)
\preceq\frac{D}{24}w^2e^{Vw/2}.
\quad}
\tag{3.2}
\]

这里 \(M(\sqrt w)\) 指偶整函数的 \(w\) 幂级数，没有选取平方根支路的操作。

取 \(w^n\) 系数，\(n\ge2\)，得到

\[
\boxed{\quad
0\le(2n-1)!!V^n-\mathbb E\Phi(f)^{2n}
\le\binom{2n}{4}(2n-5)!!\,V^{n-2}D.
\quad}
\tag{3.3}
\]

约定 \((-1)!!=1\)。当 \(n=2\)，右端就是精确四阶缺陷 \(D\)。例如六阶缺陷至多 \(15VD\)，八阶缺陷至多 \(210V^2D\)。该界的剩余因子是 Gaussian 矩，不是原模型的 \((2n-4)\) 阶矩。

系数缺陷非负还给出复平面上的整体误差：

\[
\boxed{\quad
|M(z)-e^{Vz^2/2}|
\le\frac D{24}|z|^4e^{V|z|^2/2}.
\quad}
\tag{3.4}
\]

另由 \(u-u^2/2\le\log(1+u)\le u\)、\(u\ge0\)，直接得到实射线上的

\[
\frac{Vt^2}{2}-\frac{Dt^4}{24}
\le\log M(t)\le\frac{Vt^2}{2},\qquad t\in\mathbb R.
\tag{3.5}
\]

这两类界用途不同：(3.3) 是逐系数的矩误差，(3.5) 是实变量的对数生成函数夹逼。

## 4. 从一个正探针到完整随机场

### 4.1 有符号多点缺陷可以由正探针控制

有限 Ising 图有逐标签 Gaussian 支配

\[
0\le S_{2n}(x_1,\ldots,x_{2n})\le W_{2n}(x_1,\ldots,x_{2n}),
\tag{4.1}
\]

其中 \(W\) 是同二点函数的 Wick 配对和。[scalar-contact.md](scalar-contact.md) 第 2 节以 switching 给出包括重复标签的证明。这里需要的是该节的有限标签结论，不需要连续 Riesz 二点核或离对角正则性。

给定实 \(f_1,\ldots,f_{2n}\in\mathcal S\)，选固定 \(g\in\mathcal S\)、\(g\ge\max_j|f_j|\)、\(g\ge0\)。将 (4.1) 乘采样系数并对绝对值取包络，随后用全矩传递，可得

\[
\begin{aligned}
&|W_{2n}(f_1,\ldots,f_{2n})-S_{2n}(f_1,\ldots,f_{2n})|\\
&\qquad\le W_{2n}(g,\ldots,g)-S_{2n}(g,\ldots,g)\\
&\qquad\le\binom{2n}{4}(2n-5)!!\,V_g^{n-2}D_g.
\end{aligned}
\tag{4.2}
\]

因此一个共同正包络的四阶缺陷同时控制任意给定有限阶的有符号混合 Wick 缺陷。它没有声称每个有符号二次源的反射范数由其自身 Wick 形式上界控制；[stress-norm-estimate.md](stress-norm-estimate.md) 已说明后一个推断失败。

### 4.2 实际 Ising 极限的 Gaussian 等价条件

下列三个条件等价：

1. \(\Phi\) 是中心 Gaussian 广义随机场。
2. 每个非负 \(g\in C_c^\infty(\mathbb R^3)\) 都有 \(D_g=0\)。
3. 四阶累积量作为 \(\mathcal S'(\mathbb R^{12})\) 的分布恒等于零。

证明中，1 推出 2、3 直接成立；3 推出 2 也直接成立。对 2 推出 1，先取任意有限组实紧支撑光滑函数；它们有同样紧支撑、非负光滑的共同包络 \(g\)。由 (4.2)，这些变量的所有偶数混合矩等于其 Gaussian Wick 值，所有奇数矩因零场自旋翻转而为零。第 1 节及共同亚 Gaussian 包络保证其有限维生成函数为整函数，故矩唯一确定联合分布。

再以光滑 cutoff 逼近任意 Schwartz 测试函数。共同 \(L^2\) 半范数保证对应随机变量均方收敛，协方差连续；Gaussian 有限维分布的这一极限仍为 Gaussian。因而得到完整 \(\mathcal S'\) 随机场结论。

等价地，

\[
\boxed{\quad
\Phi\text{ 非 Gaussian}
\quad\Longleftrightarrow\quad
\exists\,g\in C_c^\infty,\ g\ge0:
\ -\kappa_4(\Phi(g))>0.
\quad}
\tag{4.3}
\]

非高斯的普通分布完全可能有零四阶累积量；所以不能删掉“实际 Ising 极限”这一假设。(4.3) 的必要方向依赖上述 Lee–Yang 结构，充分方向不需要它。

## 5. 预极限零点可以作为同一个证书

固定上述正探针 \(g\)，沿已有场依分布极限的索引范围，全部矩收敛给

\[
V_{a,g}\to V_g,\qquad D_{a,g}\to D_g.
\tag{5.1}
\]

令 \(\rho_{1,a}(g)\) 为 \(M_{a,g}\) 最近虚零点的正高度；无零点时约定为 \(\infty\)。由 (2.2)、(2.4)，有

\[
\sup_{a\text{ 足够小}}\rho_{1,a}(g)\le R<\infty
\quad\Longrightarrow\quad D_g\ge\frac{12}{R^4}>0.
\tag{5.2}
\]

反过来，若 \(D_g>0\)，则 \(V_{a,g}\) 一致有界且 \(D_{a,g}\) 最终有正下界，故

\[
\rho_{1,a}(g)\le\sqrt{6V_{a,g}/D_{a,g}}
\]

最终一致有界。因此对已有实际场极限，固定正紧支撑探针的非 Gaussian 证书与该探针最近零点最终有界等价。只要沿同一收敛范围的一个子序列有统一有限零点上界，也足以使共同的 \(D_g\) 严格为正。

零点的归一化必须保留。这里的 h 明确指原始生成函数 \(\mathbb E\exp(h\sum_x g(ax)\sigma_x)\) 指数中的无量纲参数；若采用把磁场乘以 β 后放入 Gibbs 指数的另一约定，应先吸收该 β。场规范为 (1.1) 时，两生成函数的变量关系为

\[
h=s_a z.
\tag{5.3}
\]

所以所需的是原始磁场零点为 \(O(s_a)\)，不是仅仅存在接近零的未归一化零点。原题取 \(s_a=c a^{3-\Delta}\)；块方差路线取 \(s_L=\Gamma_L^{-1}\)。固定格距的非零正磁化变量有界、非 Gaussian，确实具有 \(D_{a,g}>0\)，但这不给 (5.2)：所有归一化零点仍可能在标度极限中逃向无穷。

## 6. 与现有两条证书的接合

### 6.1 真实 current 交叉概率

[current-intersection.md](current-intersection.md) 使用四个非负远隔探针 \(f_i\)，写真实两源 current 的平均连接概率 \(\overline q_a\)，有精确式

\[
-U_{4,a}(f_1,f_2,f_3,f_4)
=2C_{12,a}C_{34,a}\,\overline q_a.
\]

取 \(g=f_1+f_2+f_3+f_4\)，\(-U_4\) 的非负性和 24 个不同标签排列给

\[
D_{a,g}\ge48C_{12,a}C_{34,a}\,\overline q_a.
\tag{6.1}
\]

两个二点极限为正且 \(\liminf\overline q_a>0\)，便得到 (4.3)。如果只得到添加独立无源 current 后的增强簇交叉下界，比较方向不足以替代这里的真实概率。

### 6.2 反射范数与各向异性混合响应

对于前批的固定光滑两方向包 \(P\)，若真实正半空间候选满足同一包的 N、F 并使其反射四阶收缩 \(K_4(P)>0\)，[scalar-contact.md](scalar-contact.md) 第 5 节显式构造正紧支撑 \(g\) 并给

\[
0<K_4(P)\le s^{4\Delta}D_g.
\tag{6.2}
\]

故 N/F 仍是一条有效的构造路径。Lee–Yang 等价没有使 N 或 F 自动成立，也没有规定只有应力路线才可能给 (4.3)。它把不同路径的实际输出统一成可比较的正数 \(D_g\)。

## 7. 一个必须保留的高阶公式审计

Aizenman–Duminil-Copin, arXiv:1912.07973v4，显示式 (6.44) 的右侧写有原模型的剩余 \((2n-4)\) 点函数。对允许重复的格点标签，不能照该显示式字面使用。把十个标签全部放在同一个零场 Ising 自旋上，便有

\[
W_{10}-S_{10}=9!!-1=944,
\]

而该右侧按字面计算为

\[
\frac32\binom{10}{4}\,S_6\,(-U_4)
=\frac32\cdot210\cdot1\cdot2=630.
\tag{7.1}
\]

这是一项精确的公式适用性核查，不涉及数值拟合，也不据此质疑该文的四维平凡性定理。M. Aizenman, arXiv:2112.04248v3, Proposition 7.2 的显示式 (7.1) 使用 **Gaussian/Wick 剩余因子**，没有这一重复点问题；同一综述后面的显示式 (7.6) 又出现原矩写法，本稿也不使用它。

本稿的 (3.3) 则直接来自 Newman 因子分解和完整逐系数证明，所有标签同点亦适用；没有把错误的原矩因子代回其右侧。可复现实例见 [lee_yang.py](../check/lee_yang.py) 与 [结果](../check/lee_yang.json)。

## 8. 来源、归属与剩余工作

- C. M. Newman, *Inequalities for Ising Models and Field Theories which Obey the Lee-Yang Theorem*, Commun. Math. Phys. **41**, 1–9 (1975)。已读取[原论文 PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf)：Theorem 1 为非负射线 Lee–Yang；Proposition 2 为规范乘积；Theorems 3、5、7 分别涉及累积量、矩与最近零点；Theorem 10 涉及场极限。这里的 Gaussian 判据是经典结构在实际模型接口中的重推，不主张为新定理。
- M. Aizenman, *A geometric perspective on the scaling limits of critical Ising and \(\varphi^4_d\) models*, [arXiv:2112.04248v3](https://arxiv.org/html/2112.04248v3)，直接核对 Proposition 7.2、显示式 (7.1) 的 Gaussian 因子及显示式 (7.6) 的区别。
- M. Aizenman, H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4\) models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，直接核对显示式 (6.44)，并以上述零场单自旋算例记录使用边界。
- 场紧性到全矩、共同正则性、真实块方差紧性的来源归属及本单元独立复核见 [review-neighbor-moment.md](review-neighbor-moment.md)。本稿使用这些已核接口，而非另外假设所有高阶矩可传递。

所有外部来源访问日期：2026-10-07。本稿新增的实际研究接口是明确的系数缺陷常数、从有符号多点量到正紧支撑证书的接合，以及与正确磁场归一化的零点条件互译。**仍缺固定三维临界模型的 \(D_{a,g}\) 统一正下界或等价的零点上界**。一般 Lee–Yang 定理只给零点位置在虚轴，不给标度零点高度；它不能独自完成非 Gaussian 部分。
