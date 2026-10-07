# 第四批：实际宏观估计、指数障碍与非高斯标量目标

日期：2026-10-07。研究目标始终是 [完整题面](../input/problem.md) 的固定最近邻临界三维 Ising 非高斯共形全标度极限。**原题尚未证明。** 本批完成了实际方差规范的辅助同极限估计、共同平移 Ward 插入的定量消失、固定幂紧性的必要指数界，并将非高斯目标接到一个正磁化探针。下面逐项区分实际格点结论、条件传递与仍未取得的严格下界。

## 1. 固定模型的必要指数范围缩到 \((1/2,3/4]\)

对题面固定 \(c>0\)、\(\Delta\in(1/2,1)\)，甚至不需要整个场族已紧：只要一个固定 \(f\in C_c^\infty\)、\(f\ge0\)、\(f\ge1\) 于单位盒的

\[
\Phi_a(f)=ca^{3-\Delta}\sum_x\sigma_xf(ax)
\]

在全部小 mesh 上紧，就必有

\[
\boxed{\Delta\le3/4.}
\]

证明链的每一步都已展开：正权 Lebowitz 与 Paley–Zygmund 先给方差有界；块重叠计数给 \(\chi_R\le CR^{3-2\Delta}\)；MMS 把平均上界变为 \(G(x)\le C(1+|x|)^{-2\Delta}\)。若 \(\Delta>3/4\)，dyadic 壳层中的 \(G^2\) 可求和，与 Duminil-Copin–Panis Theorem 1.8 的三维临界 bubble 发散矛盾。

该外部定理的自由体积模型与本题一致，且不预设点态指数 \(\eta\) 已存在。本推论没有把依概率紧性当成矩收敛，也没有预设纯幂二点渐近。端点 \(3/4\) 尚不能排除；任意稀疏子序列不覆盖这一全尺度必要条件。

证明：[exponent-obstruction.md](../work/exponent-obstruction.md)。复核：[review-exponent-current.md](../work/review-exponent-current.md)。原始来源：[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)。

## 2. 真实方差规范的非零场已接入辅助模型

3.3.4 单元的三份新稿在固定快照 `9a6f54e80dde7256554c160575daefc5797b2065` 上只读核查。其已证明的结果归属该单元：实际 Ising 场 law 收敛自动给全部 Schwartz 混合矩；共同增长正则性控制完整 Schwinger 测试函数；真实块方差规范给非零子序列场。

本单元逐步重推这些接口，补出共同的**预极限**半范数和完整核收敛，随后给出新的实际辅助误差估计。令

\[
Q_L=\{0,\ldots,L-1\}^3,
\quad\Gamma_L^2=\operatorname{Var}\left(\sum_{Q_L}\sigma_x\right),
\]

\[
\Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L),
\qquad Y_L(f)=(m\Gamma_L)^{-1}\sum_x\phi_x f(x/L),
\]

其中精确增广 \(\phi=B\sigma+\zeta\)、\(B=bI+\beta_cA\)、\(m=b+6\beta_c\)、\(\zeta\) 独立且协方差为 \(B\)。

临界 Simon 下界 \(G(x)\ge c(1+|x|)^{-2}\) 使 \(\Gamma_L^2\ge cL^4\)。有限卷积的测试差分给 \(O(L^{-2})\)，独立 Gaussian 噪声给方差 \(O(L^3/\Gamma_L^2)\)。在固定的负阶 Hermite 空间中，

\[
\boxed{
\mathbb E\|Y_L-\Psi_L\|_{-6}^2
\le C\left(L^{-4}+L^3/\Gamma_L^2\right)
\le CL^{-1}.}
\]

一般实 mesh 取 \(L=\lfloor1/a\rfloor\)，同一均方距离为 \(O(a)\)。因此它们共享实际非零子序列极限；固定 Schwartz 的全部矩也同时转移。没有将未知的 \(\Gamma_L\) 预先写成一个固定纯幂。

证明与归属：[review-neighbor-moment.md](../work/review-neighbor-moment.md)、[variance-auxiliary.md](../work/variance-auxiliary.md)。独立复核：[review-cluster-auxiliary.md](../work/review-cluster-auxiliary.md)。

## 3. 共同平移 Ward 插入已真正得到速率

对任意具有一致宏观涂抹矩和共同格点平移的场族，中央差分
\(D_a=(\tau_a-\tau_{-a})/(2a)\)
满足

\[
\left|\sum_r\mathbb E\bigl[X_a(f_1)\cdots X_a(D_af_r)\cdots X_a(f_n)\bigr]\right|
\le C_{n,f}a^2.
\]

证明是精确离散乘积公式与共同测试半范数；没有对微观辅助场作光滑展开。将差分通过有限支撑斜对称换元移回辅助变量，得到完整 cutoff Ward 量的同一插入界。

特别是第 2 节实际方差规范的 \(Y_L\) 已有一致全部矩，所以这个应用无需未知指数或假定 CFT。一阶、二阶和所有奇阶分别精确为零，第一项可能出现于四阶。一个平滑平稳两谐波场给实测试首项 \(a^2/2\)，说明一般 \(O(a^2)\) 不能提高为 \(o(a^2)\)。高阶斜对称 stencil 则可按需要做到任意预定 \(O(a^{2K})\)。

这些是完整宏观插入的估计，不是原始 Ward 随机变量的概率紧性或 \(L^p\) 消失。cutoff 产生的耦合项保留。固定纯幂**全序列**极限会自动继承膨胀协变性；任意子序列只给尺度轨道。正质量 Gaussian 的对数周期例子记录了后一缺口。

证明：[translation-restoration.md](../work/translation-restoration.md)。独立复核：[review-translation-restoration.md](../work/review-translation-restoration.md)。

## 4. 应力 N 的推进结果是严格的方法障碍

对固定物理间隙、\(O(a^{-3})\) 个最近邻键和 \(O(1)\) 系数的真实各向异性候选，现有逐键 Lebowitz 和三维红外界只给

\[
m_a^2=\operatorname{Cov}(\theta A_a,A_a)=O(a^{-4}).
\]

本轮没有取得所需一致反射范数 N。获得的是一个此前可能误用的上界已经失败的完整证明：

- 在 \(3\times2\times2\) 最近邻自由盒，正半层源 \(A=ab+cd-ac-bd=(a-d)(b-c)\) 是真实两个方向的无迹键组合。对每个 \(\beta>0\)，\(m_A^2/N_W(A)\ge\cosh^{12}\beta>1\)。
- 在无限 \(2\times2\) 截面条带，对每个固定 \(\beta>0\)，同一源的真实反射范数/Wick 比值至少为 \(c_\beta\cosh^{4n}\beta\)，随分离距离 \(n\) 发散。因此连只依赖 \(\beta\) 的有限乘法常数也不能对这一模型类所有距离成立。

条带证明完整保留 Perron 真空权重；发散的是比值，实际相关本身仍衰减。反例没有完整三维体积增长，不能据此否定原 \(\mathbb Z^3\) 临界 N。它们使今后的应力研究必须保留有符号四点信息或新的扇区谱估计，不能从逐点 \(U_4\le0\) 删去二次源的连通收缩。

证明：[stress-norm-estimate.md](../work/stress-norm-estimate.md)。两路独立复核：[review-stress-norm-estimate.md](../work/review-stress-norm-estimate.md)。

## 5. 条件标量接触与聚类已闭合到完整测试函数

给定实际场 law 极限，且其完整二点分布为 \(|x-y|^{-\alpha}\)、\(0<\alpha<3\)，有限 Ising 的完整标签 Gaussian 上界传到

\[
0\le S_{2n}(X)\le\sum_{\pi}\prod_{\{i,j\}\in\pi}|x_i-x_j|^{-\alpha}
\quad\text{几乎处处}.
\]

所有偶数 Schwinger 核因此有密度、没有额外标量对角接触测度，并属于 \(L^p_{\mathrm{loc}}\)、\(1\le p<3/\alpha\)。固定紧集的碰撞区质量至多 \(C\varepsilon^{3-\alpha}\)。预极限先取固定 \(\varepsilon\) 的 limsup，再令 \(\varepsilon\to0\)；没有由弱收敛伪造同步速率。

另一条直接的 association 证明将二点衰减传到宏观柱函数的协方差。次数 \(p,q\ge1\) 的多项式经亚 Gaussian 尾截断，得到

\[
|\operatorname{Cov}(P,Q\circ\tau_t)|
\le C(1+|t|)^{-\alpha}
[\log(2+|t|)]^{(p+q-2)/2}.
\]

完整 Schwartz 张量用 \(L^2\) 多项式逼近和酉平移传递聚类。密度上界不等于离对角光滑；这些标量接触结果也不删除应力 Ward 恒等式中的接触项。

证明：[scalar-contact.md](../work/scalar-contact.md)、[cluster-transfer.md](../work/cluster-transfer.md)。复核：[review-scalar-contact.md](../work/review-scalar-contact.md)、[review-cluster-auxiliary.md](../work/review-cluster-auxiliary.md)。

## 6. current 路线保留了真实概率的准确缺口

对四个正宏观探针，已固定真实 source-pair 取样测度，并得到精确式

\[
-K_a=2C_{12,a}C_{34,a}\overline q_a.
\]

两侧二点幂律和 \(\Delta<3/4\) 使增强簇的中央交集满足

\[
EI_R\asymp R^{3-4\Delta},\qquad
EI_R^2\le CR^{3-4\Delta}B_{CR},
\]

从而增强交叉概率有常数下界。然而文献比较是 \(q_{\rm true}\le q_{\rm aug}\)。长桥树的精确式
\(q_{\rm true}=q^m\)、\(q_{\rm aug}=q^m[1+m(1-q)]\)
进一步排除了图无关的反向乘法常数。

真正能够填缺口的是未增强的 source cluster 占据估计 H，或其他直接给真实 \(\overline q_a\) 下界的机制。H 已表成明确充分条件，未声称为实际几何或必要条件。全族紧性加一对非零远隔二点协方差，则会通过 MMS 给两侧幂律，不必另外预设点态指数存在。

证明：[current-intersection.md](../work/current-intersection.md)。独立复核：[review-exponent-current.md](../work/review-exponent-current.md)。

## 7. 非高斯性等价于一个正探针的四阶缺陷

对任何已存在的实际 Ising 场 law 极限，Lee–Yang 类闭性和 Newman 规范乘积给

\[
\boxed{\Phi\text{ 非 Gaussian}
\iff\exists g\in C_c^\infty,\ g\ge0:
D_g:=-\kappa_4(\Phi(g))>0.}
\]

这是经典 Lee–Yang 结构在本模型接口中的重推，不是对任意随机场的断言。对该正探针，写 \(V=E\Phi(g)^2\)、\(D=D_g\)，本批直接给出逐系数界

\[
0\le(2n-1)!!V^n-E\Phi(g)^{2n}
\le\binom{2n}{4}(2n-5)!!V^{n-2}D,
\]

以及最近虚零点高度的两侧界

\[
(12/D)^{1/4}\le\rho_1\le\sqrt{6V/D}.
\]

预极限归一化零点若有固定上界 \(R\)，则 \(D_g\ge12/R^4\)。原始非均匀磁场的指数参数必须满足 \(h=s_a z\)，其中 \(s_a=ca^{3-\Delta}\)；仅有未归一化零点接近零不足。

真实 current 判据给正探针 \(g=\sum_i f_i\) 的下界 \(D_g\ge48c_{12}c_{34}\liminf\overline q_a\)。前批 N/F 证书也经反射包络直接给某个正紧支撑 \(g\) 的 \(D_g>0\)。两条路线有了同一个清楚的输出，但该输出在固定三维临界模型中尚未取得。

证明：[lee-yang-certificate.md](../work/lee-yang-certificate.md)。独立复核：[review-lee-yang-certificate.md](../work/review-lee-yang-certificate.md)。原始来源：[Newman 1975](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf)。

## 8. 核验、失败记录和后续工作

本批新增三个精确检查，全部通过：4096 配置的 Eg 盒及有理转移向量；\(K=1,\ldots,10\) 高阶 stencil 与实测试首项；四个正探针有限铁磁模型的偶数矩缺陷，最高十二阶。复现命令和 JSON 见 [check/README.md](../check/README.md)。无限体积和条件极限结论由完整证明支持，有限计算只核符号、常数和反例。

来源审计还发现，若将一个显示的高阶误差公式的剩余因子按 raw Ising 矩读取，十个同点自旋给 \(944>630\)，不能使用。安全版本是 Gaussian/Wick 剩余因子，本批所用单探针界另有完整因子分解证明。未据此对来源论文的四维主定理作额外判断。

下一批已明确的优先项是：固定幂二点上界与紧性的充分方向、涂抹到点态的二点升级、未增强 current 的实际占据机制，以及同一应力候选的 N/F。已关闭的共同平移残差不再重复投入。原题仍缺固定幂非零全极限、唯一性、实际非高斯下界、连续旋转、高阶离对角光滑和含完整局部应力的特殊共形控制。
