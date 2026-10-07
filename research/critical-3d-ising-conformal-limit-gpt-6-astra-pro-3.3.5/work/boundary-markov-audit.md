# 边界 Markov 性的继承审计：DLR、可见 trace 与隐藏条件信息

日期：2026-10-07。研究批次：06。作者：本 unit 的独立 literature route。

**结论范围。** 在 $1/2<\Delta<1$ 内，具有协方差 $|x-y|^{-2\Delta}$ 的三维高斯场不满足平面 trace 的条件独立性；它也不满足下文所采用的广义高斯场 germ-Markov 定义。但是，最近邻 Ising 的有限盒 DLR 分解，连同 bulk/trace 的联合 law 收敛、全部固定测试矩收敛、正关联及条件均值单调性，尚不能把任何一种连续 Markov 性自动传给极限。

本稿给出两个完整的闭性反例，并把缺口化为一个固定宏观 cylinder 的 $L^2$ 逼近条件。第一个反例来自固定正耦合的有限铁磁 Ising 单元，包含精确有理数计算；第二个反例保留目标形式的 Riesz 边界协方差。它们均不是固定临界最近邻 $\mathbb Z^3$ 的反例，不能据此断言目标模型的继承条件失败。

与本批主稿的分工：[plane-trace.md](plane-trace.md) 建立实际格点 trace 的条件估计；[boundary-prediction.md](boundary-prediction.md) 把有限盒 DLR 误差与严格 Gaussian Schur 残差接成定量非高斯证书。本稿审计条件信息在极限中的闭性。本文的反例、cylinder 判据与 RKHS 计算均可独立使用。

## 1. 三种边界信息与一个精确有限盒恒等式

### 1.1 最近邻有限盒给出的确切内容

取关于 $\theta(x_0,x')=(-x_0,x')$ 对称的有限自由边界盒 $\Lambda$。记

\[
 \Gamma=\Lambda\cap\{x_0=0\},\qquad
 \Lambda_\pm=\Lambda\cap\{\pm x_0>0\}.
\]

固定平面自旋 $\sigma_\Gamma$ 后，最近邻 Hamiltonian 分成左右两个部分，没有跨越 $\Gamma$ 的剩余边。因此

\[
 \sigma_{\Lambda_+}\ \perp\ \sigma_{\Lambda_-}
 \ \big|\ \sigma_\Gamma.
 \tag{1.1}
\]

若 $X_+$ 是只依赖正半盒的实随机变量，$X_-=X_+\circ\theta$，则反射固定每一个 $\Gamma$ 上的构型，从而

\[
 M_\Lambda
 =\mathbb E_\Lambda[X_+\mid\sigma_\Gamma]
 =\mathbb E_\Lambda[X_-\mid\sigma_\Gamma],
 \qquad
 \mathbb E_\Lambda[X_+X_-]
 =\mathbb E_\Lambda[M_\Lambda^2].
 \tag{1.2}
\]

对本题使用的零场磁化 smear，三个随机变量都中心化。(1.2) 不需要假设条件均值线性。

这里先使用有限盒恒等式。固定 mesh 的无限体积过程应先取足够大的外盒，并核对所使用的 bulk/trace 混合矩；随后才取 mesh 极限。不能因为有限盒成立，就在没有证明的情况下把无限半空间的全部条件信息直接替换成连续平面 trace。下文闭性命题适用于任何已经验证联合 law/矩极限的有限盒对角序列，也适用于另行证明了 (1.2) 的无限体积表述。

### 1.2 需要区分的对象

| 对象 | 记号与含义 | 本次审计 |
|---|---|---|
| 微观边界 | $\mathcal B_a^{\rm mic}=\sigma(\sigma_x:x\in\Gamma_a)$ | 有限盒 DLR 条件化的对象。 |
| 宏观 trace | $\mathcal B=\sigma(\Psi(g):g\in C_c^\infty(\mathbb R^2))$ | 由极限平面随机分布产生。联合 trace law 收敛描述固定连续 probes。 |
| 边界 germ | $\bigcap_{\varepsilon>0}\sigma(\Phi(f):\operatorname{supp}f\subset\{|x_0|<\varepsilon\})$，完成化需固定约定 | 包含任意薄邻域中的极限信息；不能未经证明与 $\mathcal B$ 等同。 |

在预极限，完整的原子 trace 往往可以重构全部边界自旋。这并不表示条件化映射关于所采用的弱收敛或分布拓扑连续。第 2 节的反例在预极限甚至保留完整的、可逐点读取的三分量边界原子场。

## 2. 主反例：固定耦合 $K_{2,3}$ 铁磁单元

### 2.1 单元及精确 DLR

设左右自旋为 $L,R\in\{-1,1\}$，边界自旋为 $B_1,B_2,B_3$。六条边分别连接 $L$ 与每一个 $B_j$、$R$ 与每一个 $B_j$，全部耦合取同一固定 $K>0$。权重为

\[
 \mathbb P_K(L,R,B)
 =Z_K^{-1}\exp\{K(L+R)S\},
 \qquad S=B_1+B_2+B_3.
 \tag{2.1}
\]

给定整个 $B$ 后，$L,R$ 独立，且

\[
 m(B):=\mathbb E[L\mid B]
       =\mathbb E[R\mid B]
       =\tanh(KS).
 \tag{2.2}
\]

边界边缘权重正比于 $\cosh^2(KS)$，八个边界构型均有严格正概率。全图最大度为 $3$，耦合不随单元个数改变。

这是零场铁磁 Ising 权重，具有正关联。一个不依赖特殊单元公式的验证是：从全负态开始作单点 heat-bath 更新，将更新写成 $2\mathbf1\{U>1-p_i(\sigma)\}-1$，其中 $U$ 是新加入的独立均匀变量、$p_i$ 随邻居自旋增加；于是全更新映射坐标递增。正关联在加入独立随机数及递增映射下保持，有限链的平稳极限即 (2.1)。此外，$m$ 对每个边界自旋单调增加，改变单个 $B_j$ 的影响至多 $2\tanh K$。交换 $L,R$ 是反射对称，(1.2) 及相应的反射正性也精确成立。

### 2.2 非线性边界统计量

记 $P=B_1B_2B_3$。在八个构型上都有

\[
 m(B)=aS+bP,\qquad
 a=\frac{\tanh(3K)+\tanh K}{4},\qquad
 b=\frac{\tanh(3K)-3\tanh K}{4}.
 \tag{2.3}
\]

对于 $K>0$，$b<0$，因而 $m$ 不是 $B_1,B_2,B_3$ 的线性组合。其非线性并未违反单调性。

由置换与全局翻转对称性，定义

\[
 r=\mathbb E[B_1B_2],\qquad
 c=\mathbb E[LB_1]=\mathbb E[mB_1],\qquad
 v=\mathbb E[LR]=\mathbb E[m^2].
 \tag{2.4}
\]

边界协方差矩阵为

\[
 M=(1-r)I_3+r\,\mathbf1\mathbf1^{\mathsf T}.
\]

其正定性来自边界分布的全支撑。又有 $r\ge0$、$r<1$，

\[
 \mathbb E[PB_j]=r,\qquad
 \operatorname{Proj}_{\operatorname{span}(B_1,B_2,B_3)}P
   =\frac{r}{1+2r}S.
\]

故条件均值中正交于所有线性边界变量的部分为

\[
 H=m-\frac{c}{1+2r}S
   =b\left(P-\frac{r}{1+2r}S\right),
\]

其方差严格为正：

\[
 \begin{aligned}
 \kappa:=\mathbb E[H^2]
 &=v-\frac{3c^2}{1+2r}\\
 &=b^2\left(1-\frac{3r^2}{1+2r}\right)
 =b^2\frac{(1-r)(1+3r)}{1+2r}>0.
 \end{aligned}
 \tag{2.5}
\]

这里的 $\kappa$ 恰是具有同一协方差矩阵的联合高斯向量在给定三个高斯边界变量后，左右变量的 Schur 条件协方差。

### 2.3 完整有理数实例

取 $K=\log2$，则

\[
 \tanh K=\frac35,\qquad
 \tanh3K=\frac{63}{65},\qquad
 a=\frac{51}{130},\qquad b=-\frac{27}{130}.
\]

两个 $|S|=3$ 的构型各赋未归一化权重 $169$，六个 $|S|=1$ 的构型各赋权重 $16$，总权重 $434$。直接求和得

\[
 r=\frac{153}{217},\qquad
 c=\frac{867}{1085},\qquad
 v=\frac{4401}{5425}.
 \tag{2.6}
\]

因此

\[
 \frac{3c^2}{1+2r}=\frac{2255067}{2837275},
 \qquad
 \boxed{\kappa=\frac{46656}{2837275}>0.}
 \tag{2.7}
\]

独立数值核验采用精确 Fraction 枚举全部 $2^5=32$ 个构型，权重写成
$\prod_{j=1}^3(1+\frac35 LB_j)(1+\frac35 RB_j)$，避开浮点双曲函数。其总高温权重为 $27776/625$；(2.3)、(2.6)、(2.7) 以及 (2.5) 的两种表达全部逐构型或有理数核对一致。此有限验证不作为目标模型证据，只检验反例的代数。

可重复脚本 [boundary_markov.py](../check/boundary_markov.py) 进一步直接枚举原始 Boltzmann 权重 $(\exp K)^{(L+R)S}$，取 $\exp K=1,3/2,2,3$。逐项检查条件因子化、八个条件均值、边界协方差矩阵及其精确逆、两侧混合协方差、DLR 平方恒等式和隐藏方差等于 Schur 残差。运行 `uv run boundary_markov.py` 的 [精确结果](../check/boundary_markov.json) 全部通过；三个正耦合残差分别为 $27000000/5340429913$、$46656/2837275$、$442368/46630675$，零耦合基准为零。在 $K=\log2$ 时，原始 Boltzmann 配分函数为 $5425/32$。

### 2.4 平面原子场与全部联合矩的高斯极限

在单位面积二维环面 $\mathbb T^2$ 取 $q\times q$ 均匀网格，记 $N=q^2$，网格点为 $z_i$。在每个点放一个独立的 (2.1) 单元，定义

\[
 \begin{aligned}
 X_q&=N^{-1/2}\sum_{i=1}^N L_i\delta_{z_i},&
 Y_q&=N^{-1/2}\sum_{i=1}^N R_i\delta_{z_i},\\
 B_{q,j}&=N^{-1/2}\sum_{i=1}^N B_{ij}\delta_{z_i},
 &&j=1,2,3.
 \end{aligned}
 \tag{2.8}
\]

保留三个颜色的边界场，因而没有在预极限人为删掉任何边界自旋：已知原子位置与权重时，$(B_{q,1},B_{q,2},B_{q,3})$ 完全确定 $\{B_{ij}\}$。对整个左右随机场都有

\[
 X_q\ \perp\ Y_q\ \big|\ (B_{q,1},B_{q,2},B_{q,3}).
 \tag{2.9}
\]

对任意有限组固定光滑 probes，(2.8) 是独立、有界、中心化微单元的加权和。二阶矩通过网格 Riemann 和收敛；任意 $k\ge3$ 的联合 cumulant 是 $O(N^{1-k/2})$。因此联合极限是五分量高斯白噪声，协方差为单元协方差矩阵乘以 $\int_{\mathbb T^2}fg$。有界单元给出固定 probes 的统一指数矩界，因而全部固定混合矩也收敛；这不只是二阶或有限维特征函数的结论。

边界及左右场的 law 本身也在一个固定的强分布 Hilbert 拓扑收敛。对任意 $s>1$，选 $1<s_0<s$。每个分量的 Fourier 系数二阶矩至多一个共同常数，所以

\[
 \sup_q\mathbb E\|B_{q,j}\|_{H^{-s_0}(\mathbb T^2)}^2
 \le C\sum_{k\in\mathbb Z^2}(1+|k|^2)^{-s_0}<\infty,
 \tag{2.10}
\]

左右分量同理。利用 $H^{-s_0}\hookrightarrow H^{-s}$ 的紧嵌入得到五分量紧性；固定 probes 的极限唯一，识别出上述联合高斯 law。

### 2.5 极限不再有条件独立性

记高斯极限为 $(X,Y,B_1,B_2,B_3)$。高斯回归给出

\[
 \mathbb E[X(f)\mid B]
 =\mathbb E[Y(f)\mid B]
 =\frac{c}{1+2r}\sum_{j=1}^3B_j(f),
\]

且

\[
 \boxed{
 \operatorname{Cov}(X(f),Y(g)\mid B)
 =\kappa\int_{\mathbb T^2}fg.}
 \tag{2.11}
\]

取 $f=g\ne0$ 即严格为正。(2.9) 因而没有传到极限，尽管完整边界原子场收敛、所有固定测试混合矩收敛、极限联合高斯、预极限正关联且条件均值单调。

丢失的信息可以明确展示。定义

\[
 H_q(f)=N^{-1/2}\sum_i f(z_i)
 b\left(P_i-\frac{r}{1+2r}S_i\right).
\]

每个 $H_q$ 都是完整边界场的可测函数。把它也加入联合 CLT 后，极限 $H$ 是方差核 $\kappa\int fg$ 的高斯白噪声，且与可见高斯边界场 $B$ 独立。预极限左右变量共同依赖这个边界非线性统计量；它在极限中成为额外的独立条件信息。

本例中的条件均值仍满足每个单元的统一有界影响。缺失的是相对于宏观边界分布拓扑的统一控制。**本例不是固定 $\mathbb Z^3$ 的最近邻临界系统**：图是独立的有界度微单元，左右变量与边界只有一个图边的距离，没有正的宏观法向间隔，边界极限为白噪声。其用途是反驳仅用 DLR、正关联、单调性和矩收敛的形式继承论证。

## 3. Riesz 边界极限也不能单独修复闭性

第 2 节保留了固定耦合铁磁结构，但其边界极限是白噪声。为分清这点与 trace 协方差的作用，附录 A 给出一个简短的联合高斯反例：边界 law 强收敛到目标形式的 Riesz 场，固定 probes 的全部混合矩收敛，预极限仍有精确条件独立性；一个消失的原子系数却能在条件化时保留非零共同信息。该附例没有最近邻 Ising 的几何结构，只用于说明正确的 Riesz trace 本身仍不足。

## 4. 可接续的充分条件：固定宏观 cylinder 逼近

### 4.1 抽象设置

考虑一列反射对称的有限模型或另行验证了相同恒等式的模型，记

\[
 M_a=\mathbb E[X_a\mid\mathcal B_a^{\rm mic}]
     =\mathbb E[Y_a\mid\mathcal B_a^{\rm mic}],
 \qquad
 \mathbb E[M_a^2]=\mathbb E[X_aY_a].
 \tag{4.1}
\]

设 $\Psi_a(g)$ 对 $\mathcal B_a^{\rm mic}$ 可测。假设所有固定有限组 $(X_a,Y_a,\Psi_a(g_1),\ldots)$ 的 law 与混合矩收敛到中心联合高斯 $(X,Y,\Psi(g_1),\ldots)$，并保留 $X,Y$ 交换且 $\Psi$ 固定的反射对称。

设 $\mathcal B=\sigma(\Psi(g))$，$m=\mathbb E[X\mid\mathcal B]=\mathbb E[Y\mid\mathcal B]$。高斯条件期望属于 trace 的第一 chaos 闭包。

真正足够的额外输入是：

\[
 \boxed{\ 
 \lim_{j\to\infty}\limsup_{a\downarrow0}
 \left\|M_a-
 P_j\bigl(\Psi_a(g_{j,1}),\ldots,\Psi_a(g_{j,n_j})\bigr)
 \right\|_2=0.\ }
 \tag{CA}
\]

这里每个 $P_j$ 是固定实多项式，$n_j<\infty$，所有 probes、系数与次数均不随 $a$ 改变。使用固定有界连续 cylinders 和相应的一致可积性也足够；多项式版本可直接使用已有的全矩极限。

### 4.2 充分性证明

记 $P_{j,a}=P_j(\Psi_a)$，$P_j^\infty=P_j(\Psi)$。由全矩收敛及 (CA)，$P_j^\infty$ 在 $L^2$ 中 Cauchy，设其极限为 $M^\infty$，后者对 $\mathcal B$ 可测。

对任何固定多项式 cylinder $Q$，

\[
 \mathbb E[M_aQ(\Psi_a)]
 =\mathbb E[X_aQ(\Psi_a)].
\]

以 $P_{j,a}$ 逼近 $M_a$，先取 $a\downarrow0$，再取 $j\to\infty$，得到

\[
 \mathbb E[M^\infty Q(\Psi)]=\mathbb E[XQ(\Psi)].
\]

高斯 trace 的多项式 cylinders 在 $L^2(\mathcal B)$ 中稠密，所以 $M^\infty=m$。同一个逼近还给出范数收敛

\[
 \lim_a\mathbb E[M_a^2]=\mathbb E[m^2].
\]

结合 (4.1) 与二阶矩收敛，

\[
 \mathbb E[XY]=\mathbb E[m^2],
 \qquad
 \operatorname{Cov}(X,Y\mid\mathcal B)=0.
 \tag{4.2}
\]

如果对正半空间所有有限组 smear 建立这种逼近，极化便给出相应的两侧高斯条件独立性。为排除一个候选 Gaussian Riesz 极限，找一对有严格正 Schur 残差的镜像 probes 并对这一个 $M_a$ 建立 (CA) 已足够。

### 4.3 更直接的缺陷恒等式

对任意一个固定多项式 cylinder $P$，由 (4.1) 直接计算

\[
 \begin{aligned}
 \lim_{a\downarrow0}\mathbb E|M_a-P(\Psi_a)|^2
 &=\mathbb E[XY]-2\mathbb E[XP(\Psi)]
     +\mathbb E[P(\Psi)^2]\\
 &=\underbrace{\mathbb E[XY]-\mathbb E[m^2]}_{\delta}
     +\mathbb E|m-P(\Psi)|^2.
 \end{aligned}
 \tag{4.3}
\]

因此，只要这个联合极限存在，就有 $\delta\ge0$，且

\[
 \inf_{\text{固定多项式 cylinders }P}
 \lim_a\mathbb E|M_a-P(\Psi_a)|^2=\delta.
 \tag{4.4}
\]

(4.4) 使用高斯多项式稠密性；事实上 $m$ 可由固定线性 cylinders 逼近。它使缺口成为一个数值明确的条件均值范数缺陷。第 2 节中 $X_a=X_q(f)$ 时，$\delta=\kappa\|f\|_2^2$；每一个固定宏观 cylinder 都至少留下这部分误差。

### 4.4 为什么仅限制为“有限个 smear 的 sigma 代数”还不够

对于有限个离散自旋，一个实线性组合若采用适当无理数系数，可以在无限精度下编码全部构型。因此

\[
 \mathbb E[M_a\mid \sigma(\Psi_a(g_1),\ldots,\Psi_a(g_k))]
\]

并不天然等于一种粗粒化后的条件均值；即使 $k=1$，也可能没有删掉微观信息。有限个固定光滑测试在各个有限网格上也不能仅凭其光滑性就排除这种编码。

(CA) 控制的是固定连续或固定多项式函数的 $L^2$ 逼近，禁止 mesh 依赖的解码器、系数、次数及越来越精细的可测判别。此量词不可省略。

### 4.5 对固定临界最近邻模型还缺什么

正关联可以控制符号与部分协方差；边界单调性控制改变边界后的均值方向；trace 的 $L^2$ 估计控制固定线性边界 probes。三者均未直接给出 (CA)。

可能有效的补充必须是定量的，例如对与边界保持正宏观距离的 bulk smear，证明其条件均值被固定宏观边界 cylinders 统一逼近，或给出同等作用的条件分布拓扑收敛。第 2 节不排除几何上的正距离与临界长程约束最终帮助证明这种估计；本轮没有为固定 $\mathbb Z^3$ 得到该估计。

外盒次序也必须写入最终命题：固定一组 probes、固定 mesh 后先处理自由外盒极限，或构造已验证所有相关混合矩的有限盒对角序列；(CA) 必须对同一序列的精确 $M_a$ 成立。不能把只针对一个固定外盒的近似误差拿来控制随 mesh 变化的半空间条件均值。

### 4.6 排除 Gaussian 时不必证明全部误差消失

(CA) 是一个干净的 Markov 继承条件，但可能比非高斯目标所需更强。对固定的单位 Riesz 二点核及第 5.1 节的镜像体场 probes，设其严格 Gaussian Schur 缺陷为 $\mathfrak d>0$。只要在实际模型上找到一个固定多项式 cylinder $P$，使

\[
 \limsup_{a\downarrow0}\lim_{N\to\infty}
 \mathbb E|M_{a,N}-P(\Psi_{a,N})|^2<\mathfrak d,
 \tag{BP}
\]

即已排除该候选极限为 Gaussian。(4.3) 在 Gaussian 情形强制每个固定 $P$ 的极限误差至少为 $\mathfrak d$。

[boundary-prediction.md](boundary-prediction.md), §§2–5 对这个较弱证书给出实际有限盒顺序：先把误差平方精确写成有限组 Schwinger 矩，再取外盒极限，不需要先证明无限半空间条件均值的 law 收敛。该稿还指出，相同二点核下任何线性边界预测器都不能越过 $\mathfrak d$；可能改善误差的第一个奇非线性是三次项，相关收益涉及真正的混合四阶连通量与六阶范数。**这些实际高阶收益及 (BP) 上界均尚未证明。**

## 5. 连续 Gaussian Markov 性确实能排除 $\Delta>1/2$

### 5.1 平面 trace 的严格 Schur 残差

设三维高斯协方差为

\[
 C(t,x')=(t^2+|x'|^2)^{-\Delta},\qquad
 \nu=1-\Delta\in(0,1/2).
\]

对平行平面的两个坐标作 Fourier 变换，采用 $\widehat f(p)=\int e^{-ip\cdot x'}f(x')\,dx'$。对 $p=|p|>0$，

\[
 \begin{aligned}
 F_p(0)&=
 2^{2\nu}\pi\frac{\Gamma(\nu)}{\Gamma(\Delta)}p^{-2\nu},\\
 F_p(t)&=F_p(0)\,r_\nu(p|t|),\\
 r_\nu(z)&=\frac{2^{1-\nu}}{\Gamma(\nu)}z^\nu K_\nu(z).
 \end{aligned}
 \tag{5.1}
\]

由协方差的 Laplace 表示可直接得到 (5.1)。又有归一化的严格非退化概率测度

\[
 r_\nu(z)=\int_1^\infty e^{-zq}\,\mu_\nu(dq),\qquad
 \mu_\nu(dq)=
 \frac{2\sqrt\pi}{\Gamma(\nu)\Gamma(1/2-\nu)}
 (q^2-1)^{-\nu-1/2}\,dq.
 \tag{5.2}
\]

在 $t,s>0$ 时，对整个 Gaussian plane trace 条件化之后，两侧模态的条件协方差是

\[
 \begin{aligned}
 S_p(t,s)
 &=F_p(t+s)-\frac{F_p(t)F_p(s)}{F_p(0)}\\
 &=F_p(0)\,
 \operatorname{Cov}_{\mu_\nu}
 \bigl(e^{-ptq},e^{-psq}\bigr)>0.
 \end{aligned}
 \tag{5.3}
\]

严格性来自两个函数严格同向单调及 $\mu_\nu$ 非退化。取法向上非负、非零、支撑离开平面的光滑测试，并配以非零切向测试，积分后仍得到严格正残差。实际 trace 的构造见 [plane-trace.md](plane-trace.md)；(5.3) 对 bulk probes 的完整积分与严格常数见 [boundary-prediction.md](boundary-prediction.md), §4。

在 $\Delta=1/2$ 时，$\nu=1/2$、$r_\nu(z)=e^{-z}$，残差为零。因此 (CA) 加上本模型适用的联合 trace Gaussian 极限，将与 $1/2<\Delta<1$ 的 Riesz 形式矛盾。这里未使用连续应力张量、OPE 或径向 Hilbert 重建。

### 5.2 不依赖 sharp trace 的 germ-Markov 障碍

Kallianpur–Mandrekar 1974 使用广义高斯场的 Hilbert 子空间，定义闭集边界的空间为其所有开邻域所产生空间的交，再要求相关投影交换以及交空间等于边界 germ 空间。其 **Lemma 4，印刷页 149–150** 给出必要条件：

> 若广义高斯场相对于所有开集有该 Markov 性，则其 RKHS 中具有不相交分布支撑的两个元素正交。

这是原文独立的必要方向，不需要偷用主 Theorem 1 的 dual-process 假设。原文与准确版本见第 6 节。

对本题 Gaussian Riesz 核，三维 Fourier 谱为

\[
 \widehat C(k)=c_\Delta|k|^{2\Delta-3},\qquad
 c_\Delta=
 2^{3-2\Delta}\pi^{3/2}
 \frac{\Gamma(3/2-\Delta)}{\Gamma(\Delta)}>0.
\]

令 $\gamma=3/2-\Delta\in(1/2,1)$。其 RKHS 包含 $C_c^\infty(\mathbb R^3)$，且内积为

\[
 \mathcal E(h_1,h_2)=
 \frac{1}{c_\Delta(2\pi)^3}
 \int |k|^{2\gamma}
 \overline{\widehat h_1(k)}\,\widehat h_2(k)\,dk.
 \tag{5.4}
\]

以下非局部性可直接证明，无需引用未经核验的谱分类。定义

\[
 d_\gamma=\int_{\mathbb R^3}
       \frac{1-\cos z_1}{|z|^{3+2\gamma}}\,dz\in(0,\infty).
\]

近零由 $1-\cos z_1=O(|z|^2)$、无穷远由有界性确保可积。旋转与尺度变换给出相应积分为 $d_\gamma|k|^{2\gamma}$。Parseval 因而将 (5.4) 写成

\[
 \mathcal E(h_1,h_2)=\frac{1}{2c_\Delta d_\gamma}
 \iint\frac{(h_1(x)-h_1(y))(h_2(x)-h_2(y))}
 {|x-y|^{3+2\gamma}}\,dx\,dy.
 \tag{5.5}
\]

若 $h_1,h_2$ 是非零、非负、支撑不相交的光滑紧支撑函数，则

\[
 \mathcal E(h_1,h_2)=
 -\frac{1}{c_\Delta d_\gamma}
 \iint\frac{h_1(x)h_2(y)}{|x-y|^{3+2\gamma}}\,dx\,dy<0.
 \tag{5.6}
\]

这违反上述必要局部性。因此同一个 Gaussian Riesz 场也不具有该 germ-Markov 性。$\Delta=1/2$ 对应 $\gamma=1$，普通 Dirichlet 内积是局部的，(5.5) 的非整数阶论证不适用于这个端点。

这给出另一条有条件的排除法：若能从真实格点模型证明这里定义的连续 germ-Markov 性，同样可以排除 $\Delta>1/2$。它没有证明 germ sigma 代数等于 sharp trace，也没有补上任何 DLR 到连续极限的闭性。

## 6. 已核验一手来源与不可挪用的假设

### 6.1 Kallianpur–Mandrekar：Markov 必要局部性

G. Kallianpur、V. Mandrekar，*The Markov property for generalized gaussian random fields*，Annales de l'Institut Fourier **24**(2) (1974)，143–167，DOI 10.5802/aif.509。

- [官方原文 PDF](https://aif.centre-mersenne.org/item/10.5802/aif.509.pdf)
- [Numdam 官方元数据](https://www.numdam.org/articles/10.5802/aif.509/)

已核验：印刷页 145–146 的边界邻域交与 Markov 定义 (2.2)–(2.3)，页 149–150 的 Lemma 4 及其证明；同时核查主 Theorem 1 及 dual-process 的额外条件。本文只使用 Lemma 4 的必要局部性，不把其充分方向或整套等价定理无条件套到 Ising 标度极限。

### 6.2 Barbie–Gupta：保持 CI 需要更强收敛

Martin Barbie、Abhishek Gupta，arXiv **1402.6364v1**，2014-02-25；arXiv 摘要页标题为 *The Topology of Information on the Space of Probability Measures over Product of Polish Spaces*。正文 HTML 与期刊标题使用 *… over Polish Spaces*。期刊为 Journal of Mathematical Economics **52** (2014)，98–111，DOI 10.1016/j.jmateco.2014.04.003。

- [作者 arXiv v1 正文](https://arxiv.org/html/1402.6364v1)
- [arXiv 元数据及版本记录](https://arxiv.org/abs/1402.6364)

已核验：§3 的弱收敛下条件独立性失效例；Theorem 4.5 对一致边缘测度的条件乘积映射给出连续性，其中一个二元 law 使用 information topology，而非只用弱拓扑。该结果说明需要控制条件通道，并未证明任何 Ising 边界通道满足这个更强条件。本文 (CA) 是独立证明的 $L^2$ 充分条件，不声称它自动来自或等同于该文的完整 topology。

先前 [arXiv:1307.3989v3](https://arxiv.org/abs/1307.3989) 已于 2014-02-22 撤回，作者说明应使用扩充后的新稿取得正确证明；本文不使用撤回版本。

### 6.3 Aru–Powell：GFF 表征中的 scaling 与 harmonic extension 已是输入

Juhan Aru、Ellen Powell，*A characterisation of the continuum Gaussian free field in arbitrary dimensions*，Journal de l'École polytechnique — Mathématiques **9** (2022)，1101–1120，DOI 10.5802/jep.201；正式版本于 2022-06-30 发布。

- [官方原文 PDF](https://jep.centre-mersenne.org/item/10.5802/jep.201.pdf)
- [官方文章页](https://jep.centre-mersenne.org/articles/10.5802/jep.201/)

已核验印刷页 1103 的 Definition 2、Theorem 3 及页 1104 的条件讨论。Definition 2 把域内场写为独立的缩放副本加一个几乎处处 Laplace 调和的随机函数；其缩放关系

\[
 (h^{a+rB},f((\cdot-a)/r))=r^{1+d/2}(h^B,f)
\]

已采用经典 $\Delta=(d-2)/2$。Theorem 3 另有有限四矩与零边界方差条件。因此不能将该表征缩写成“任意 lattice DLR 加 Gaussian limit 自动逼出经典指数”。本文未把 Laplace 调和延拓作为 Ising 的已知性质。

### 6.4 Rozanov：本轮只核到元数据，未作定理输入

Yu. A. Rozanov，*Markov random fields and stochastic partial differential equations*，Math. USSR-Sb. **32**(4) (1977)，515–534，DOI 10.1070/SM1977v032n04ABEH002404；以及后续 *On the paper “Markov random fields and stochastic partial differential equations”*，Math. USSR-Sb. **35**(1) (1979)，157–164，DOI 10.1070/SM1979v035n01ABEH001458。

- [1977 官方元数据](https://www.mathnet.ru/php/archive.phtml?jrnid=sm&option_lang=eng&paperid=2931&wshow=paper)
- [后续论文官方元数据](https://www.mathnet.ru/eng/sm2588)

原文全文入口未成功读取，所以本稿不使用通常被概括为“逆谱为多项式当且仅当 Markov”的说法。第 5.2 节以已读取的必要局部性加独立 Fourier 计算代替该未经完整假设核验的捷径。

## 7. 失败记录与后续可检验目标

| 尝试 | 本轮结果 | 能保留的内容 |
|---|---|---|
| 把有限盒 DLR 直接传到连续 trace | 不成立为一般闭性推理；§2、§3 给明确反例 | 保留精确有限盒条件均值范数恒等式 (1.2)。 |
| 用全矩 Gaussian 收敛补 CI | 不足；反例中所有固定联合矩均高斯收敛 | 固定 cylinders 的混合内积可传，为 (4.3) 提供输入。 |
| 用 FKG、单调性、每个局部自旋的有界影响补 CI | 这些定性或局部条件不足；$K_{2,3}$ 反例全部满足 | 需要宏观几何及条件均值的统一逼近估计。 |
| 只保留有限个实值线性 smears 的 sigma 代数 | 可能仍精确编码所有离散自旋 | 必须固定连续/多项式 decoder 并控制 $L^2$ 误差。 |
| 直接引用 GFF domain-Markov 表征 | 已核版本额外输入经典 scaling、调和延拓等 | 可借鉴其证明组织，不能用它证明这些输入。 |
| Gaussian Riesz 是否真的违反连续 Markov | 已独立肯定：trace Schur 严格正；germ 版本 RKHS 非局部 | 一旦实际模型建立相应继承条件，就给出非高斯排除证书。 |

**下一项具体估计**是对离平面正宏观距离的实际磁化 smear，证明较弱的 (BP) 上界；若能建立 (CA) 或直接令 (4.4) 左侧为零，则更强地完成相应的 Markov 继承。量词应同时控制本模型所需的 mesh/外盒次序。可优先寻求相对于真实边界响应的近似、稳定性或噪声敏感性估计，不能仅把 $M_a$ 替换成线性回归。

本轮没有证明该估计，没有证明真实最近邻临界 Ising 的连续 Markov 性，也没有证明原题所需的非高斯共形全极限。保留下来的正结果是明确的高斯条件排除法、完整的继承失败机制，以及一个可独立检查且直接对应 Schur 残差的缺口恒等式。

## 附录 A. 一个保留 Riesz trace 的高斯闭性反例

这个补充反例把边界极限改成与本题相同类型的协方差。取二维中心高斯随机分布 $B$，满足

\[
 \mathbb E[B(f)B(g)]
 =\iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy,
 \qquad \frac12<\Delta<1.
\]

另取独立标准高斯变量 $Z,U,V$，令 $\varepsilon_n\downarrow0$，

\[
 B_n=B+\varepsilon_n Z\delta_0,\qquad
 X_n=Z+U,\qquad Y_n=Z+V.
 \tag{A.1}
\]

对 $s>1$，$\delta_0\in H^{-s}_{\rm loc}(\mathbb R^2)$。Riesz 场属于 $H^{-s}_{\rm loc}$（事实上 $s>\Delta$ 即可），故 $B_n\to B$ 在每个局部 $H^{-s}$ 半范数下强均方收敛。所有固定 probes 连同 $X_n,Y_n$ 始终联合高斯，协方差和全部混合矩收敛。

然而，$B_n$ 精确记录了 $Z$。取 $\rho\ge0$、$\rho(0)>0$ 的光滑紧支撑函数，$\rho_r(x)=r^{-2}\rho(x/r)$。尺度变换给出

\[
 \mathbb E|r^2B(\rho_r)|^2=C_\rho r^{4-2\Delta}.
\]

沿 $r=2^{-k}$，由可和的 Chebyshev 界，

\[
 A(B_n):=\lim_{k\to\infty}
   \frac{2^{-2k}B_n(\rho_{2^{-k}})}{\rho(0)}
 =\varepsilon_n Z
 \quad\text{几乎处处}.
 \tag{A.2}
\]

于是 $Z=A(B_n)/\varepsilon_n$ 可由 $B_n$ 读取，给定 $B_n$ 后 $X_n,Y_n$ 独立。极限中 $B$ 与 $(Z,U,V)$ 独立，却有

\[
 \operatorname{Cov}(X,Y\mid B)=1.
 \tag{A.3}
\]

对于任何有限组非负边界 probes，加上 $X_n,Y_n$，所有协方差条目非负。这一高斯族也具有正关联；可由高斯插值中协方差等于非负协方差系数乘以两单调函数偏导的积分得到。条件均值 $A(B_n)/\varepsilon_n$ 对分布的正锥顺序也是单调的，因为 (A.2) 是非负 probes 的极限。但其放大率是 $\varepsilon_n^{-1}$，没有统一的宏观连续性。

此例还说明，“在 law 极限中看不见的微小边界扰动”与“条件化时可以忽略的边界信息”是不同要求。它没有来自最近邻有限范围 Hamiltonian 的解释，不能替代本模型分析；它只排除由正确的 Riesz trace law 本身推出 CI 闭性的推理。
