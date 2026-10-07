# 固定 Ising 的精确辅助场表示

## 0. 作用与状态

本记录给出有限图上的精确 Gaussian 恒等式、继承指定自由边界 Gibbs 态的无限体积构造，以及磁化场的定量转移定理。技巧是标准的 Gaussian 平方完成／Hubbard–Stratonovich 增广；这里重新证明具体固定模型需要的边界、局部性和尺度量词，不声称技巧本身具有首创性。

**已证范围。** 对固定三维最近邻 Ising，存在连续变量 \(\phi\)，其可微积分分部恒等式合法，且适当归一化的 \(\phi\) 磁化场与 \(\sigma\) 磁化场在 \(\Delta<3/2\) 时相差一个趋零的随机温和分布。原题要求的 \(\Delta\in(1/2,1)\) 完全包含于该范围。

**未证范围。** 该构造本身不给出临界指数、极限存在或唯一性、非高斯、旋转恢复、共形 Ward 余项估计。连续辅助作用量也不能不经证明就替换为标准 \(\phi^4_3\)。

## 1. 有限图的精确表示

令 \(\Lambda\subset\mathbb Z^3\) 是有限自由边界图；只保留两端均在 \(\Lambda\) 内的最近邻边。记
\[
Z_\Lambda(\beta)
=\sum_{\sigma\in\{-1,1\}^{\Lambda}}
 \exp\!\left(\beta\sum_{\{x,y\}\subset\Lambda,\ x\sim y}
                   \sigma_x\sigma_y\right),
\qquad \beta\ge0.
\]
令 \(A_\Lambda\) 为无向邻接矩阵，每条边给两个非零矩阵元。固定一个辅助参数
\[
b>6\beta,\qquad
B_\Lambda=bI+\beta A_\Lambda,\qquad
C_\Lambda=B_\Lambda^{-1},\qquad m=b+6\beta .
\tag{1.1}
\]
下文不取 \(b\to\infty\)，也不把 \(b\) 当作需要调节到临界面的物理参数。

### 命题 1：正性与密度

\(B_\Lambda\) 严格正定，且
\[
(b-6\beta)I\le B_\Lambda\le mI.
\tag{1.2}
\]
若先按该有限图 Ising 测度取 \(\sigma\)，再独立取
\(\zeta\sim N(0,B_\Lambda)\)，定义
\[
\phi=B_\Lambda\sigma+\zeta,
\tag{1.3}
\]
则 \(\phi\) 的密度为
\[
p_\Lambda(\phi)
=\widetilde Z_\Lambda^{-1}
\exp\!\left[-\frac12\phi^TC_\Lambda\phi
                +\sum_{x\in\Lambda}\log(2\cosh\phi_x)\right],
\tag{1.4}
\]
其中
\[
\widetilde Z_\Lambda
=(2\pi)^{|\Lambda|/2}\det(B_\Lambda)^{1/2}
 e^{b|\Lambda|/2} Z_\Lambda(\beta).
\tag{1.5}
\]
给定 \(\phi\)，不同点的 \(\sigma_x\) 条件独立，且
\[
\mathbb P(\sigma_x=s\mid\phi)
=\frac{e^{s\phi_x}}{2\cosh\phi_x},
\qquad
\mathbb E(\sigma_x\mid\phi)=\tanh\phi_x .
\tag{1.6}
\]

**证明。** 每个顶点的度数至多为 \(6\)，所以
\(\|A_\Lambda\|_{\ell^2\to\ell^2}\le6\)，得到 (1.2)。展开联合密度的指数：
\[
-\frac12(\phi-B_\Lambda\sigma)^T
 C_\Lambda(\phi-B_\Lambda\sigma)
 +\beta\sum_{\{x,y\}}\sigma_x\sigma_y
=-\frac12\phi^TC_\Lambda\phi+\phi^T\sigma-\frac b2|\Lambda|.
\tag{1.7}
\]
这里用了
\(\frac12\sigma^TB_\Lambda\sigma
=\frac b2|\Lambda|+\beta\sum_{\{x,y\}}\sigma_x\sigma_y\)。
对 \(\sigma\) 求和得到 (1.4)–(1.5)，固定 \(\phi\) 后的因子分解给出 (1.6)。\(\square\)

因此此处保留的是**原来的自旋边缘分布**，不是预期处于相同普适类的另一个模型。

## 2. 逆核的指数局部性

### 命题 2：体积一致的核界

记
\[
q=\frac{6\beta}{b}<1 .
\]
在有限自由图、有限平移不变周期图以及 \(\mathbb Z^3\) 上，逆核均有 Neumann 展开
\[
C=\frac1b\sum_{n=0}^\infty
       \left(-\frac{\beta}{b}A\right)^n.
\tag{2.1}
\]
对图距离 \(\operatorname{dist}(x,y)\)，有
\[
|C_{xy}|
\le\frac{q^{\operatorname{dist}(x,y)}}{b(1-q)},
\qquad
\sum_{\operatorname{dist}(x,y)\ge R}|C_{xy}|
\le \frac{q^R}{b(1-q)}.
\tag{2.2}
\]
特别是
\[
\sup_x\sum_y|C_{xy}|
\le\frac1{b-6\beta}.
\tag{2.3}
\]

**证明。** \((A^n)_{xy}\) 计数长度 \(n\) 的最近邻路径；若距离大于 \(n\)，该矩阵元为零，每行路径总数至多 \(6^n\)。对绝对值几何级数求和即得结论。\(\square\)

这说明作用量的二次核具有体积一致的指数尾，但并非严格最近邻。对本题的物理嵌入 \(x\mapsto ax\)，其尾部长度为 \(O(a)\)。这项核界本身并不控制临界复合场的短距奇异性。

## 3. 指定自由边界态的无限体积构造

现在固定 \(\beta=\beta_c\)，并取题面已经指定的无限体积自旋态
\(\mu^f_{\beta_c}\)。独立构造平移不变 Gaussian 场 \(\zeta\)，协方差为
\[
\mathbb E\zeta_x\zeta_y
=B_{xy}=b\delta_{xy}+\beta_c A_{xy}.
\tag{3.1}
\]
该 Gaussian 场不仅因正性而存在，而且有显式局部构造。对顶点和无向最近邻边分别取相互独立的标准正态 \(g_x,g_e\)，令
\[
\zeta_x
=\sqrt{b-6\beta_c}\,g_x
 +\sqrt{\beta_c}\sum_{e\ni x}g_e.
\tag{3.2}
\]
定义
\[
\phi_x=b\sigma_x+\beta_c\sum_{y\sim x}\sigma_y+\zeta_x.
\tag{3.3}
\]
自旋边缘依定义仍为 \(\mu^f_{\beta_c}\)。这一步不需要证明某个形式无限乘积密度存在，也不需要为非局部作用量另外选择 Gibbs 态。

### 命题 3：有限体积一致性与条件法则

对每个有限坐标集合，有限自由边界联合表示 (1.3) 的分布沿题面自由边界盒极限收敛到 (3.3)。对任意有限个**不同**点 \(x_1,\ldots,x_k\)，无限体积仍有
\[
\mathbb E\!\left[\prod_{j=1}^k\sigma_{x_j}
                     \,\middle|\,\phi\right]
=\prod_{j=1}^k\tanh\phi_{x_j}.
\tag{3.4}
\]

**证明。** 固定坐标及其一层邻域在大盒内部后，\(B_\Lambda\sigma\) 的相关坐标只取决于该固定有限集合的自旋。自旋有限维分布依给定 Gibbs 态定义收敛；Gaussian 有限维协方差已经等于无限体积的对应子矩阵。于是联合分布收敛。

有限体积中，将 (1.6) 与任意有界连续 \(\phi\)-柱函数相乘取期望，然后过极限。再用有界函数逼近和单调类论证将柱函数扩展为整个 \(\phi\) 所生成的 \(\sigma\)-代数，得到 (3.4)。\(\square\)

**接触点提醒。** (3.4) 只对不同点按该形式成立。重复点须先用 \(\sigma_x^2=1\) 约化，不能将它替换为 \(\tanh^2\phi_x\)。例如
\[
\operatorname{Var}(\sigma_x\mid\phi)=\operatorname{sech}^2\phi_x
\]
正是不能抹去的局部条件涨落。

### 统一矩与温和性

由于 \(|(B\sigma)_x|\le m\)、\(\mathbb E\zeta_x^2=b\)，对每个有限 \(p\ge1\)，
\[
\sup_{\Lambda,x}\|\phi_x\|_{L^p}
\le m+\sqrt b\,\|N(0,1)\|_{L^p}.
\tag{3.5}
\]
无限体积也满足同一界。Gaussian 尾概率与 Borel–Cantelli 给出 \(\zeta_x\) 几乎必然至多多项式增长，因此下文 Schwartz 涂抹定义温和分布。亦可直接由 (3.5) 证明每个 Schwartz 加权求和在任意有限 \(L^p\) 中绝对收敛。

## 4. 无无限乘积歧义的积分分部

有限图密度的作用量为
\[
S_\Lambda(\phi)
=\frac12\phi^TC_\Lambda\phi-\sum_x\log(2\cosh\phi_x),
\qquad
\partial_{\phi_x}S_\Lambda=(C_\Lambda\phi)_x-\tanh\phi_x .
\tag{4.1}
\]
它光滑且具有足够的 Gaussian 尾，故对光滑、导数至多多项式增长的 \(F\)，
\[
\mathbb E\,\partial_{\phi_x}F
=\mathbb E\!\left[F\big((C_\Lambda\phi)_x-\tanh\phi_x\big)\right].
\tag{4.2}
\]

无限体积同样可以得到精确式，而且无需对“无限作用量”求导。

### 命题 4：无限体积柱函数恒等式

令 \(C=B^{-1}\) 为 (2.1) 的无限格点卷积核。对光滑柱函数 \(F\)，若 \(F\) 与其一阶导数至多多项式增长，则
\[
\boxed{\quad
\mathbb E\,\partial_{\phi_x}F
=\mathbb E\!\left[F\big((C\phi)_x-\tanh\phi_x\big)\right].
\quad}
\tag{4.3}
\]

**证明。** 由 (2.3)、(3.5)，\((C\phi)_x\) 与 \((C\zeta)_x\) 的求和在每个有限 \(L^p\) 中收敛。绝对可和卷积的结合律给出
\[
C\phi=\sigma+C\zeta .
\tag{4.4}
\]
Gaussian 积分分部与 \(CB=I\) 给出
\[
\begin{aligned}
\mathbb E[(C\zeta)_xF]
&=\sum_z C_{xz}\mathbb E[\zeta_zF]\\
&=\sum_{z,w}C_{xz}B_{zw}\mathbb E[\partial_{\phi_w}F]
 =\mathbb E[\partial_{\phi_x}F].
\end{aligned}
\tag{4.5}
\]
这里 \(w\) 只遍历 \(F\) 的有限支持，其他换序由核的绝对可和性和矩界保证。再由 (3.4) 的单点版本，
\(\mathbb E[\sigma_xF]=\mathbb E[\tanh\phi_xF]\)，代入 (4.4) 即得 (4.3)。\(\square\)

因此连续辅助变量上确实存在合法微分工具。该式的右端尚未被证明是某个已重整化局域应力的散度。后者仍是研究任务；源变化、Gaussian 条件平均与二阶响应另见 [辅助场响应](auxiliary-response.md)。

## 5. 磁化涂抹的精确差式

令 \(c>0\)、\(\Delta\in\mathbb R\)。对 \(f\in\mathcal S(\mathbb R^3)\)，定义
\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_x\sigma_xf(ax),
\qquad
Y_a(f)=\frac c m\,a^{3-\Delta}\sum_x\phi_xf(ax).
\tag{5.1}
\]
记不含 \(a^{-2}\) 的最近邻差分
\[
\Delta_{\rm lat}f(ax)
=\sum_{i=1}^3
 \big[f(a(x+e_i))+f(a(x-e_i))-2f(ax)\big].
\tag{5.2}
\]
把 \(B\) 从自旋移到测试函数上，得到
\[
Y_a(f)-\Phi_a(f)=D_a(f)+N_a(f),
\tag{5.3}
\]
其中
\[
D_a(f)=\frac{c\beta_c}{m}a^{3-\Delta}
             \sum_x\sigma_x\Delta_{\rm lat}f(ax),
\qquad
N_a(f)=\frac c m a^{3-\Delta}\sum_x\zeta_xf(ax).
\tag{5.4}
\]
该式是精确恒等式；没有把自旋场当作光滑函数。Taylor 展开只作用于已给定的 Schwartz 测试函数。

### 命题 5：所有有限 \(L^p\) 的差界

对每个固定 \(f\)、有限 \(p\ge1\) 和 \(0<a\le1\)，
\[
\|Y_a(f)-\Phi_a(f)\|_{L^p}
\le C_f a^{2-\Delta}
  +C_{p,f}a^{3/2-\Delta}.
\tag{5.5}
\]
因此 \(\Delta<3/2\) 时，差在每个固定测试函数上趋零于全部有限 \(L^p\)。

**证明。** Taylor 积分余项、\(|\sigma_x|\le1\) 以及 Schwartz 衰减给出
\[
|D_a(f)|\le C a^{2-\Delta}q_{4,2}(f),
\quad
q_{4,2}(f)=\max_{|\alpha|\le2}
             \sup_u(1+|u|)^4|\partial^\alpha f(u)|.
\tag{5.6}
\]
这里用了
\(a^3\sum_x(1+|ax|)^{-4}\le C\)。

\(N_a(f)\) 是中心 Gaussian，且由 \(B\le mI\)，
\[
\begin{aligned}
\operatorname{Var}N_a(f)
&=\frac{c^2}{m^2}a^{6-2\Delta}
        \sum_{x,y}f(ax)B_{xy}f(ay)\\
&\le\frac{c^2}{m}a^{6-2\Delta}\sum_xf(ax)^2
\le C_fa^{3-2\Delta}.
\end{aligned}
\tag{5.7}
\]
Gaussian 的 \(L^p\) 范数为标准差乘以仅依赖 \(p\) 的常数，故 (5.5) 成立。\(\square\)

在一般 \(d\) 维相同论证给出 \(a^{2-\Delta}\) 和
\(a^{d/2-\Delta}\) 两项；当前三维足够范围为
\(\Delta<\min(2,3/2)=3/2\)。

## 6. 随机温和分布的差也趋零

只验证单个测试函数不足以自动替代原题的分布收敛。这里可以给出一个固定 Hilbert 空间中的统一界。

取三维实 Hermite 正交基 \(h_n\)，\(n\in\mathbb N^3\)，满足
\[
\mathcal Hh_n=\lambda_nh_n,\qquad
\mathcal H=-\partial^2+|x|^2+1,\qquad
\lambda_n=2|n|+4 .
\]
定义负阶 Hermite 范数
\[
\|F\|_{-6}^2
=\sum_{n\in\mathbb N^3}\lambda_n^{-12}|F(h_n)|^2 .
\tag{6.1}
\]
相应 Hilbert 空间连续嵌入 \(\mathcal S'(\mathbb R^3)\)。

### 命题 6：分布差的 \(L^2\) 界

存在与 \(a\) 无关的常数，使
\[
\mathbb E\|Y_a-\Phi_a\|_{-6}^2
\le C\big(a^{4-2\Delta}+a^{3-2\Delta}\big).
\tag{6.2}
\]
特别地，\(\Delta<3/2\) 时
\[
Y_a-\Phi_a\longrightarrow0
\quad\text{于 }L^2(\mathcal H_{-6})\text{，从而于概率中的 }\mathcal S'.
\tag{6.3}
\]

**证明。** 三维单位立方体上的 \(H^2\) 点值 Sobolev 界，缩放到边长 \(a\) 并对互不重叠的小立方体求和，给出
\[
a^3\sum_x|f(ax)|^2
\le C\sum_{|\alpha|\le2}a^{2|\alpha|}
                         \|\partial^\alpha f\|_2^2
\le C\|f\|_{H^2}^2 .
\tag{6.4}
\]
Hermite 基的一阶升降关系表明
\[
\|h_n\|_{H^2}^2\le C\lambda_n^2,
\qquad q_{4,2}(h_n)\le C\lambda_n^4 .
\tag{6.5}
\]
第二个界可直接由 Sobolev 点值界施于
\(x^\alpha\partial^\gamma h_n\) 得到：所需乘法和导数的总次数至多 \(4+2+2=8\)，每次升降带来至多 \(C\sqrt{\lambda_n}\)。

把 (5.6)、(5.7)、(6.4)、(6.5) 代入 (6.1)，分别得到
\[
\|D_a\|_{-6}^2
\le C a^{4-2\Delta}\sum_n\lambda_n^{-4},
\qquad
\mathbb E\|N_a\|_{-6}^2
\le C a^{3-2\Delta}\sum_n\lambda_n^{-10}.
\tag{6.6}
\]
固定 \(|n|=N\) 的三维多重指标个数为 \(O((N+1)^2)\)，故两个级数均收敛。最后用
\(\|D_a+N_a\|^2\le2\|D_a\|^2+2\|N_a\|^2\) 完成证明。\(\square\)

**全分布收敛转移。** 若其中一方已有 \(\mathcal S'\) 值极限 \(X\)，则其特征泛函在零点连续。由 (5.5)，对每个实 Schwartz 函数有
\[
|\mathbb E e^{iY_a(f)}-\mathbb E e^{i\Phi_a(f)}|
\le\mathbb E|Y_a(f)-\Phi_a(f)|\longrightarrow0.
\]
因此另一方的特征泛函收敛到同一个连续泛函。应用 Biermé–Durieu–Wang 的 \(\mathcal S'\) Lévy 连续性定理 [arXiv:1706.09326v1, Theorem 2.3 与 Corollary 2.4](https://arxiv.org/pdf/1706.09326v1)，沿任意 \(a_n\downarrow0\) 得到 \(\mathcal S'\) 强拓扑下的依分布收敛，等价于其弱拓扑下的依分布收敛。这证明 \(\Phi_a\) 与 \(Y_a\) 中任一方的全族极限存在，当且仅当另一方存在；若存在，极限分布相同。相同结论适用于任意候选子序列。此论证明确了分布空间拓扑，不借用未注明条件的非度量空间 Slutsky 表述；它不制造子序列一致性，只精确转移它。

## 7. 矩、边界和几何的转移限制

### 7.1 矩转移需要相应矩的一致有界

固定 \(f_1,\ldots,f_n\)。若 \(\Phi_a(f_i)\) 的足够高阶绝对矩一致有界，则由 (5.5)、Minkowski、乘积的望远镜展开和 Hölder，
\[
\mathbb E\prod_{i=1}^nY_a(f_i)
 -\mathbb E\prod_{i=1}^n\Phi_a(f_i)\longrightarrow0.
\tag{7.1}
\]
同样从 \(Y_a\) 的矩界反向成立。原题要求的全部有限矩收敛包含所需的偶数阶一致矩界，因此原题的全部涂抹矩收敛可双向转移。

不能只从 \(Y_a-\Phi_a\to0\) 于每个有限 \(L^p\)，在两场自身高阶矩可能发散时，未经 Hölder 条件直接宣称所有乘积矩等价。

### 7.2 自由边界安全版本

有限自由盒上 \(B_\Lambda\) 的行和在边界不等于 \(m\)。因此 (5.3) 不可不加说明地直接搬到所有有限盒测试函数上。若 \(f\) 的采样支持及其一层邻域都位于盒内，则 (5.3) 与相同估计成立；否则缺失邻边给出显式边界项。

对一般 Schwartz \(f\)，最安全的全空间论证是先按 §3 构造指定的无限体积态，再用 §5–6。若必须在有限盒计算，则先固定 \(a\) 并让盒增大，或单独估计缺失邻边项；本记录没有交换未经控制的临界、盒大小与格距极限。

### 7.3 等价性保持什么

由于两个全极限分布相同，任何一方一旦被证明满足原题的 Gaussian／非-Gaussian 分类和涂抹 Schwinger 性质，另一方继承相同结论。但当前表示不单独保证点值离对角光滑性、完整 OS 结构、张量复合场的局域极限或 Möbius Ward 恒等式。这些需要在证明极限后核验，而不是从辅助变量光滑密度直接推出。

### 7.4 连续换元仍然留下实质估计

辅助作用量含全部 \(-\log(2\cosh\phi)\) 非多项式相互作用与逆核 \(C\)。指数局部性给出一个适合截断与误差估计的起点，但不能由三维 \(\phi^4\) 理论的裸维数计数，未经证明断言它只有一个混合系数。格点有限差分仍不满足普通链式法则，其 Ward 破缺项是否在正确重整化后消失，正是后续必须证明的内容。

尤其对最近邻 \(x\sim y\)，独立 Gaussian 部分已经给出
\[
\mathbb E(\phi_x-\phi_y)^2
=\mathbb E\big((B\sigma)_x-(B\sigma)_y\big)^2
  +2(b-\beta_c)
\ge2(b-\beta_c)>0 .
\tag{7.2}
\]
该下界不随物理格距 \(a\) 消失。因此 §5 合法使用的是**测试函数**的 Taylor 余项；不能据此声称微观辅助场本身在相邻顶点间光滑，也不能对 \(\tanh\phi\) 的格点差分忽略所有链式法则余项。
