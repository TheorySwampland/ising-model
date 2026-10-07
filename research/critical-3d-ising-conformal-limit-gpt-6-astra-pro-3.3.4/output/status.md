# 当前状态

日期：2026-10-07。第五自然研究批次：光滑二点核、四点密度、固定反射见证与实际边界比较。**完整联合命题仍未解决，也未得到针对其确切模型与量词的严格否定。** “已确立”指所附推导经独立审查，不宣称文献级新颖性或形式化认证。其他 unit 始终只读、地位平等。

## 当前构造与原题的距离

在题面三维临界自由零场最近邻 Ising 态中，令
\[
 Q_L=\{0,\ldots,L-1\}^3,\qquad
 \Gamma_L^2=\mathbb E\Bigl(\sum_{x\in Q_L}\sigma_x\Bigr)^2,
 \qquad
 \Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L).
\]
这族场在固定负阶 Hermite Hilbert 空间中紧，因而在强 \(\mathcal S'\) 中紧。每个尺度序列都有非零场律子序列极限，全部固定实 Schwartz 混合矩沿同一子序列收敛；任意实网格有同样的紧性与极限集合。每个固定非零非负探针的方差在所有充分大尺度上有统一正下界。[构造](../work/variance-field.md)；[全矩传递](../work/moment-transfer.md)。

全部极限组成非空紧集 \(\mathcal K\)。每个 \(P\in\mathcal K\) 已有连续平移、立方对称、自旋翻转、坐标反射正性、共同指数矩及 Schwinger 矩增长界；每个律都混合，全部 Schwartz Schwinger 分布聚类。一个已选场子序列同时决定全部固定比例的精确规范比值与尺度轨道。[共同正则性](../work/regularity-transfer.md)；[聚类](../work/clustering.md)；[尺度轨道](../work/scale-orbit.md)。

两种归一化的关系仍是
\[
 \Phi_{1/L}(f)
 =\bigl[cL^{-(3-\Delta_\sigma)}\Gamma_L\bigr]\Psi_L(f).
\]
方括号是否对某个固定 \(\Delta_\sigma\in(1/2,1)\) 收敛到严格正有限常数，尚未证明。全部场律是否唯一、非高斯、完整旋转不变且共形，也尚未证明。本批的非高斯判据始终作用于上面已经构造的实际块方差规范类。

## 本批的证明

### 1. 每个二点核在离对角处都是光滑函数

对每个 \(P\in\mathcal K\)，位移协方差正测度已有分解
\[
 \mu_P=c_P\delta_0+k_P(z)\,dz,\qquad
 c_P\ge0,\quad k_P\ge0,\quad k_P\in L^1_{\rm loc}(\mathbb R^3).
\]
本批将原先的局部 Lipschitz 结论提升为
\[
 \boxed{k_P\in C^\infty(\mathbb R^3\setminus\{0\}).}
\]
证明直接使用格点坐标和对角反射。对角法向 \(v=e_i\pm e_j\) 的两个穿点平面给 \(q_{i+j}\)、\(q_{i+j+1}\) 两个正 Hankel 型；有界 log-convex 范数列给正收缩谱。对完整正二次 smear 而非单独离轴相关应用谱表示，得到所有阶的大步差分
\[
 |\Delta_{Mv}^{m}G(nv+y)|
 \le3m!(2M/n)^mG(\lfloor n/2\rfloor v),
 \qquad y\cdot v=0.
\]
对角偶截面的舍入由已有局部一致核收敛消除。先固定物理步长取场极限，再取差商极限；三个自适应独立原生法向与 Fourier 局部化给全部混合导数。没有预设连续旋转，也没有宣称网格插值的高阶导数一致收敛。

轴向正谱还给连续 log-convex 性，与 MMS 合并后得到严格二择一：
\[
 \boxed{P=W\quad\text{或}\quad k_P(z)>0\ \text{对每个 }z\ne0,}
\]
其中 \(W\) 是单位 Gaussian 白噪声。这没有排除白噪声本身，也没有给跨全部 \(P\) 的统一正下界。

[完整证明](../work/tangent-constraint.md) §2–4；[独立复核](../work/review-tangent-constraint.md)。

### 2. 全部偶阶 Schwinger 分布是正测度，第四连通缺陷没有奇异接触

有限零场铁磁相关的 Wick 支配，经共同矩界和局部正质量紧性，沿同一场子序列给
\[
 0\le\mathsf S_{2m,P}\le\mathsf W_{2m,P},
 \qquad
 \mathsf W_{2m,P}
 =\sum_{\pi}\bigotimes_{\{i,j\}\in\pi}\mathsf S_{2,P}^{ij}.
\]
每个配对因子使用不同标签坐标，乘积是合法的测度张量积。所有偶阶 \(\mathsf S_{2m,P}\) 是正 tempered Radon 测度；在全分离配置空间
\(\operatorname{Conf}_{2m}=\{\mathbf x:x_i\ne x_j\}\) 上有
\[
 0\le s_{2m,P}(\mathbf x)
 \le\sum_\pi\prod_{\{i,j\}\in\pi}k_P(x_i-x_j),
 \qquad
 s_{2m,P}\in L^\infty_{\rm loc}(\operatorname{Conf}_{2m}).
\]
如果 \(c_P=0\)，所有偶阶测度还在整个配置空间绝对连续。**高阶密度的局部有界性不等于高阶光滑性。**

记 \(\mathsf Q_{4,P}=\mathsf W_{4,P}-\mathsf S_{4,P}\)，即负第四连通 Schwinger 分布。旧接触定理控制的是整个近点对质量：
\[
 (f^{\otimes4}\mathsf Q_{4,L})(D_\epsilon)
 \le C_f(\epsilon+L^{-1})^3,\qquad
 D_\epsilon=\{\min_{i<j}\|x_i-x_j\|_\infty<\epsilon\}.
\]
对加权有限测度使用开集 Portmanteau，先 \(L\to\infty\)，再 \(\epsilon\downarrow0\)，排除每一对碰撞对角线上的质量。因此
\[
 \boxed{\mathsf Q_{4,P}=q_{4,P}(\mathbf x)\,d\mathbf x,\qquad
 q_{4,P}\ge0,\quad q_{4,P}\in L^1_{\rm loc}((\mathbb R^3)^4).}
\]
该密度在 \(\operatorname{Conf}_4\) 上局部有界，并满足
\[
 q_{4,P}\le2\min_{\text{三种配对}}k_{ij}k_{kl}
 \quad\text{几乎处处}.
\]
即使 \(c_P>0\)，第四连通缺陷仍无奇异接触。第四矩的奇异部分准确等于 Wick 接触部分：六个 \(c_P\delta_{ij}k_{kl}\) 项和三个 \(c_P^2\delta_{ij}\delta_{kl}\) 项。这里没有推断随机场的独立白噪声分量分解。

直接核对 ADC (6.44) 的维数无关有限 current 比较后，还得到
\[
 0\le\mathsf W_{2m,P}-\mathsf S_{2m,P}
 \le\frac32\sum_{|I|=4}
   \mathsf Q_{4,P}^{I}\otimes\mathsf S_{2m-4,P}^{I^c}.
\]
共同指数矩确保矩确定性，故在本极限类中准确有
\[
 \boxed{P\text{ Gaussian}\quad\Longleftrightarrow\quad
        \mathsf Q_{4,P}=0.}
\]
这证明了判据，没有证明实际第四密度非零。

[完整证明](../work/schwinger-measure.md)；[独立复核](../work/review-schwinger-measure.md)。使用 ADC 的一般有限不等式，没有使用其四维 Gaussian 标度结论。

### 3. 固定半空间探针能检测所有可能的非高斯极限

第四缺陷的全空间绝对连续性允许排除第一坐标相等的超平面。若 \(P\) 非高斯，可在一个严格坐标排序区域选出四个固定正光滑探针，由一张坐标平面按 \(2+2\) 分开，保留正混合第四缺陷。平移把平面移到零。

设 \(M_1,M_2\) 位于正半空间，\(N_1,N_2\) 位于负半空间，全部权重非负，并令
\[
 q=-\kappa_4(M_1,M_2,N_1,N_2),\qquad
 H=M_1+M_2+\vartheta N_1+\vartheta N_2.
\]
负 cumulant 的正锥展开给
\[
 -\kappa_4(H,H,\vartheta H,\vartheta H)\ge8q.
\]
若分别合并成 \(H_1,H_2\)，对应四点量至少为 \(2q\)。因此可以主动选择严格匹配的反射几何；这时上一批的 Wick Gram 比值准确等于一。一般指定四块几何的 Gram 损失仍存在，但不是选取非高斯见证时不可避免的障碍。

进一步固定一个不随 \(P\) 变化的显式探针
\[
 h_*(x)=
 \begin{cases}
  \exp(-|x|^2-x_1^{-2}),&x_1>0,\\
  0,&x_1\le0.
 \end{cases}
\]
它是 Schwartz 函数，在开正半空间处处正，并在平面无限阶平坦；其闭支持接触平面，不声称有固定距离缓冲。任何紧支撑正半空间探针都被 \(C h_*\) 支配。第四缺陷的正测度结构于是给
\[
 d(P):=-\kappa_{4,P}(h_*,h_*,\vartheta h_*,\vartheta h_*)\ge0,
 \qquad
 \boxed{P\text{ 非高斯}\Longleftrightarrow d(P)>0.}
\]

在实际格点上，令 \(M_{*,L}=\Psi_L(h_*)\)，有准确恒等式
\[
 d_L=2r_{*,L}^2-Q_{*,L}\ge0,
 \quad r_{*,L}=\mathbb E[M_{*,L}\vartheta M_{*,L}],
 \quad Q_{*,L}=\operatorname{Var}
       \big(\mathbb E[M_{*,L}^2\mid\sigma_{\{x_1=0\}}]\big).
\]
固定 \(L\) 的绝对可和权重与有限截断，使上一批实际整半空间条件恒等式延拓到该探针；连续极限不定义任何边界 trace。

共同高矩界使未除以 \(r^2\) 的 \(d(P)\) 在紧 \(\mathcal K\) 上连续，并且
\[
 \liminf_Ld_L=\min_{\mathcal K}d(P),\qquad
 \limsup_Ld_L=\max_{\mathcal K}d(P).
\]
因此量词准确为：

| 实际尺度上的输入 | 等价的极限类结论 |
| --- | --- |
| \(\limsup_Ld_L>0\) | 至少存在一个非高斯方差规范极限 |
| \(\liminf_Ld_L>0\) | 每一个方差规范极限都非高斯 |
| \(d_L\to0\) | 每一个方差规范极限都 Gaussian |

**上述任一实际尺度输入均尚未在目标模型中确立。** 前两行并不互斥。\(\Psi_L\) 已按 \(\Gamma_L\) 规范，所以 \(d_L\) 本身是固定规范的四点振幅；不除以可能趋零的 \(r_{*,L}^2\)，避免对白噪声极限引入零分母。

[完整证明](../work/reflection-deficit.md) §1–2；[独立复核](../work/review-reflection-deficit.md)。

### 4. 无白噪声与一个明确的全尺度增长输入等价

本批证明下列条件彼此等价，**但还没有无条件证明其中任意一个**：

- \(\mathcal K\) 不含单位 Gaussian 白噪声。
- 所有 \(P\in\mathcal K\) 都有 \(c_P=0\)。
- 至少一对、等价地每一对固定非零分离正探针，其实际规范协方差的全尺度 liminf 严格为正。
- 对某个、等价地每个固定 \(b>1\)，
  \[
   \liminf_{L\to\infty}
   \frac{\Gamma_{\lfloor bL\rfloor}^2}{b^3\Gamma_L^2}>1.
  \]
- 亚宏观易感率质量一致消失：
  \[
   \lim_{\epsilon\downarrow0}\limsup_{L\to\infty}
      \frac{\chi_{\lfloor\epsilon L\rfloor}}{\chi_L}=0.
  \]

证明结合正核二择一、紧集上的固定协方差连续性及精确尺度轨道；没有假定原子质量 \(P\mapsto c_P\) 连续。若以后取得倍二处的严格增长，则可迭代得到某个 \(\eta>0\) 的
\[
 \chi_M/\chi_N\le C(M/N)^\eta,\qquad N\ge M\ge L_0.
\]
已有共同正则尺度的正相关只给某些无界尺度；不能替代这里涵盖所有大尺度的 liminf。

若另外证明全部协方差极限唯一，则 \(\Gamma_L\) 正规变化，且本批严格正核与 MMS 使实际临界点态指数存在。此时才可使用 Duminil-Copin–Panis Theorem 1.5，收紧条件范围为
\[
 h\in[9/4,5/2],\qquad\Delta=3-h\in[1/2,3/4].
\]
这没有排除端点，没有证明慢变化幅度收敛。单个协方差不动点不具有全协方差唯一性的量词，仍不能沿用这个加强范围。

[完整证明](../work/tangent-constraint.md) §5–6；[独立复核](../work/review-tangent-constraint.md)。

### 5. 实际边界二次比较的已证类别与一般复制代价

继续记非负内部块的
\[
 m_i=\mathbb E[M_i\mid\sigma_B],\quad
 r_i=\mathbb Em_i^2,\quad R=\mathbb Em_1m_2,\quad
 Q=\operatorname{Var}\big(\mathbb E[M_1M_2\mid\sigma_B]\big).
\]
边界只有两个自旋 \(U,V\) 时，准确有
\[
 m_i=a_iU+b_iV,\quad
 H=h_0+eUV,\quad m_1m_2=y_0+\ell UV.
\]
较强的方差候选 \(Q\le\operatorname{Var}(m_1m_2)\) 准确归结为
\[
 e\le\ell
 \quad\Longleftrightarrow\quad
 \operatorname{Cov}(M_1,M_2\mid++)
 \le\operatorname{Cov}(M_1,M_2\mid+-).
\]
任意两边界内部图上的这个比较仍未证明。

若保留每对所查询内部点及两个端点后，其余内部点可按当前度数至多三逐个消元，则准确保留零场二体铁磁结构，最后由两内部自旋的显式条件协方差闭合该比较。这包括双端树及若干有环图；多个这样的分量可以共享复杂实际边界。在该结构类别中，
\[
 \boxed{Q\le\operatorname{Var}(m_1m_2)\le r_1r_2+R^2.}
\]
双端树骨架上严格左右有序的两个块还满足更强恒等式
\[
 \boxed{Q=r_1r_2-R^2,}
\]
外部零场二体铁磁图任意。这里保留主稿的双端有序块范围，不能据此外推一般区域或重叠块；一般二次上界的非负权重条件另有精确反例校准。

对一般区域，真正增加一份内部副本后边界律为
\[
 \widehat\nu=(Z_D/\overline z)\nu,\qquad
 z_-=\min Z_D,\quad z_+=\max Z_D,\quad
 \overline z=\mathbb E_\nu Z_D,\quad\kappa_D=z_+/z_-.
\]
新反射图的 Lebowitz 与返回实际边界的密度比较给
\[
 Q\le\frac{2z_+^2}{z_-\overline z}\,r_1r_2
 \le2\kappa_D^2r_1r_2.
\]
但是对实际三维立方体 \(D_L=\{1,\ldots,L\}^3\)，任意固定 \(\beta>0\) 均有
\[
 \boxed{\kappa_{D_L}\ge
 (1+\tanh^3\beta)^{\lfloor(L-2)/2\rfloor(L-2)}.}
\]
而且精细乘子本身也至少为 \(2\kappa_D\)。所以这种全边界一致密度比较已经具有真实的表面积指数损失；不能由它得到尺度一致的二次常数。针对具体观测量的加权倾斜版本仍保留，未被这个反例排除。

[完整证明](../work/boundary-quadratic.md)；[独立复核](../work/review-boundary-quadratic.md)。

## 已有工具与保留的范围

| 工具 | 已证内容及限制 | 入口 |
| --- | --- | --- |
| 尖锐微观偶通道 | 双边耦合 \(K,L\) 给偶协方差 \(\le\operatorname{sech}(2(K+L))W\)；实际临界两条最近邻边有严格微观亏损 | [even-fusion.md](../work/even-fusion.md) |
| 源点移动与种子 | 单边移动的绝对常数 \(\tanh K\)、规范常数 \(\tanh^2K\) 尖锐；\(Q(a,b,c,d)\ge2G_{ab}G_{ac}G_{ad}\) | [scale-transfer.md](../work/scale-transfer.md) |
| 完整接触预算 | 边长 \(L\) 块的所有含距离 \(\le r\) 点对项贡献 \(O((r/L+L^{-1})^3)\)；不要求临界指数 | [contact-normalization.md](../work/contact-normalization.md) |
| 固定窗口 | 保留初始振幅、二点规范变化和共同分母的固定长度窗口充分条件；累计收缩不够 | [annulus-transfer.md](../work/annulus-transfer.md) |
| 真实复制校准 | 两份内部共用一份实际边界的准确权重含 \(1/Z_D\)；普通拼接改变边界律 | [shared-boundary.md](../work/shared-boundary.md) |
| 初始块幅度与尾项 | Lebowitz 给 \(\|M_1M_2-C\|_2^2\le V_1V_2+C^2\)；GHS、条件 Jensen 给实际边界高矩尾预算 | [block-amplitude.md](../work/block-amplitude.md) |
| 全矩与共同 Schwinger 增长 | law 收敛自动给全部实 Schwartz 混合矩；共同半范数给温和核及所列 OS 线性增长 | [moment-transfer.md](../work/moment-transfer.md)、[regularity-transfer.md](../work/regularity-transfer.md) |
| 共同正则尺度 | 每个固定有限组正探针的所有跨块协方差在同一无界实际尺度集合中 \(\ge b_{ij}>0\)，Wick 分母同步正；未给所有尺度 | [block-correlation.md](../work/block-correlation.md) |
| 空间聚类 | 全 Schwartz 绝对协方差预算 \(Cq_5(f)q_5(g)/(1+\|v\|_\infty)\)；全部 \(L^2\) 场观测量混合，全部 Schwinger 聚类 | [clustering.md](../work/clustering.md) |
| 精确尺度轨道 | \(r_P(st)=r_P(t)r_{\mathcal R_tP}(s)\)，保留基点；尖箱评价及所有固定比例联合极限已闭合 | [scale-orbit.md](../work/scale-orbit.md) |
| 接触轨道 | \(c_P>0\) 使 \(\mathcal R_tP\) 在 \(t\downarrow0\) 趋向单位白噪声；纯接触在本类中准确 Gaussian | [two-point-kernel.md](../work/two-point-kernel.md) |
| 实际一般偶响应 | 解释方差比例 \(\theta=\sqrt{r_1r_2/(V_1V_2)}\) 给 \(Q/(V_1V_2)\le\theta[\sqrt{6\log(4/\theta)+8}+1]^2\)，兼有 Lebowitz 上界 | [even-response.md](../work/even-response.md) |
| 真实整半空间 | DSS、临界 \(m^+=0\)、统一条件核和有限 DLR 给完整反射恒等式；\(Q\le r_1r_2+R^2\)；固定块尺度 \(\ell\)、距面 \(R\) 的比例上界为 \(O((\ell/R)^2)\) | [even-response.md](../work/even-response.md)、[review-even-response.md](../work/review-even-response.md) |

每篇主稿均有独立复核链接。表中上界、子序列结论和条件定理没有被升级为原题全序列非高斯共形结论。

## 失败记录与投入调整

本批新增四项已经核准的障碍：

1. **负第四反射核不是新的 Gram 核。** 完整自由 \(3\times4\) 平面矩形，对任何反射对称的严格正耦合，两个各含不同正侧源的自旋对给 \(D=W-P\) 的负二阶主子式；每个四点条目都使用四个不同源。平面边界 alternating-path switching 在此仅用于构造有限反例。普通反射正性和逐项 Lebowitz 不能推出亏损核的 Cauchy–Schwarz。见 [reflection-deficit.md](../work/reflection-deficit.md) §4。
2. **正的奇传输不自动给严格偶亏损。** 对真实边界链附加两份反射叶子，图连通、最大度四、全部边可取同一固定正耦合。准确有 \(r/V\to c>0\)，但 \(D/(2r^2)=\Theta(N^{-1})\to0\)。该图不是固定比例膨胀的完整三维临界块。见同稿 §3。
3. **全边界复制振荡不能统一控制。** 上述真实立方体的面积下界排除了该一致密度比较路线的尺度统一乘子，保留针对观测量的更细倾斜控制。见 [boundary-quadratic.md](../work/boundary-quadratic.md) §5。
4. **平滑反射正协方差和点态乘积下界仍不足以排除白噪声尺度。** 旧混质量 Gaussian 例进一步满足 DCP 点态乘积下界的连续类似式，且在 \(L_j=R_j^{13/12}\) 上确有白噪声场 tangent。没有声称该例满足 Ising 原始反射 current 式。见 [tangent-constraint.md](../work/tangent-constraint.md) §7。

非负权重的边界也已精确校准：四点链 \(M=\sigma_a-\sigma_b\) 同时违反两个一般二次候选；完整 \(3\times2\) 矩形的带符号反射比值为 \(\tfrac12e^{6K}\)，可任意大。这些例子不反驳非负权重定理。

旧失败记录继续有效：微观亏损直接求和被接触预算消去；单条长路径传递指数损失；增广簇相遇不能统一下推；规范 Ursell 量不随插边单调；累计或密度一收缩不保证固定窗口；普通共享边界复制可能低估实际响应；坏事件概率需保留幅度；有符号 GHS 代理需改用正包络；尺度 cocycle 不保证不动点或唯一性；规范场唯一不保证纯幂幅度收敛。完整计算分别保存在上述主稿和 [研究记录](../work/research-log.md)，不重复扩大已经失效的弱输入搜索。

openai/math 二维径向方法的前置共形结构、平面拓扑与源码固定版本，继续见 [planar-method.md](../work/planar-method.md)。二维强制路径相遇没有被搬成三维概率一下界。

## 下一项实际临界输入

非高斯主线现在可固定为 \(h_*\) 与单张原生平面。最直接的未证量是
\[
 d_L=2r_{*,L}^2-Q_{*,L}.
\]
如果能在已有共同正则尺度的某个无界子序列证明
\[
 Q_{*,L}\le2(1-\eta)r_{*,L}^2,\qquad\eta>0,
\]
就由同尺度的 \(r_{*,L}\ge b>0\) 得 \(\limsup d_L>0\)，产生真正非高斯的方差规范极限。对 \(T_L=M_{*,L}+\vartheta M_{*,L}\)，准确见证预算为
\[
 \frac{-\kappa_4(T_L)}{2\operatorname{Var}(T_L)^2}
 \ge\frac{3\eta}{2}
      \left(\frac{r_{*,L}}{V_{*,L}+r_{*,L}}\right)^2
 \ge\frac{3\eta}{8}\left(\frac{r_{*,L}}{V_{*,L}}\right)^2 .
\]
这时 Gram 几何比值等于一。严格增益本身仍待证明，正的跨块二点相关不能代替它。

可以直接研究该量对应的真实双 current 相遇概率，或在实际边界律下给单块平方的严格投影亏损。全边界统一密度振荡、亏损核的虚假谱正性、单纯边界非高斯性都不能单独提供此步。一般二次上界的双端消元扩展可保留为辅助路线，但即使证明非严格上界，也仍须超越 Gaussian 阈值。

正则性与全尺度线并行保留：争取统一严格倍尺度增长可同时排除白噪声、排除接触并给所有固定分离块的正相关；仍不自动证明非高斯或场律唯一。二点 \(C^\infty\) 已解决其子序列版本，更高点全分离光滑性、连续旋转、尺度唯一性、纯幂幅度以及 Möbius 协变各自需要新输入。

## 完整目标保留

| 原题要求 | 当前状态 |
| --- | --- |
| 固定 \(\Delta_\sigma\in(1/2,1)\) 与固定 \(c\) 的纯幂归一化 | 未证明；全协方差唯一性若另证，可得正规变化及条件闭区间 \([1/2,3/4]\)，仍缺端点排除与正有限纯幂幅度 |
| \(\mathcal S'(\mathbb R^3)\) 中 \(a\downarrow0\) 全序列极限 | 固定纯幂版本未证明；实际块方差下已有非零子序列场、任意实网格紧性与精确尺度轨道，场律唯一未证 |
| 全部实 Schwartz 混合矩收敛 | 本 Ising 场类别的 law 收敛自动蕴涵全部固定混合矩；已用于各方差规范子序列；原题全序列 law 收敛仍缺 |
| 非高斯极限 | 固定 \(h_*\) 的 \(\limsup d_L>0\) / \(\liminf d_L>0\) 分别准确对应至少一个 / 全部极限非高斯；尚未证明这些严格正值 |
| OS 全部公理 | 已有共同线性增长、置换对称、连续平移、立方对称、坐标反射正性、全 Schwartz 聚类与 \(L^2\) 混合性；完整欧氏不变性及原题联合要求未完成 |
| 分离点光滑 Schwinger 函数 | 每个方差规范极限的二点已得 \(C^\infty\)；所有偶阶有局部有界分离密度，第四连通密度全空间绝对连续；高阶光滑性未证，二点可能接触项未全局排除 |
| 归一化径向二点核与完整 Möbius 协变 | \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\) 未证明；完整 Möbius 量词包括特殊共形变换及原题指定的有限像域，仍未证明。光滑性、立方对称和规范尺度轨道不等于连续旋转或共形协变 |

## 复核与可复现检查

第五批四份主稿各有独立复核，关键无限量词由完整解析论证核验。新有限检查使用准确有理数和原始自旋求和：

~~~bash
uv run python check/reflection_deficit.py
uv run python check/boundary_quadratic.py
~~~

前者检查完整矩形负主子式、带符号秩一公式、正锥反射化与连通边界链；后者检查双端系数、树行列式、可消元环图、准确边界倾斜及匹配配分函数因子。另有 196 个双边界有环图观察，其中 64 个不在已证消元类别内；所有观察都单列，不升级为普遍定理。三维立方体面积增长、谱、测度与全尺度判据不由有限枚举认证。

结果、独立审查和批次快照见 [check/README.md](../check/README.md)。接续先读状态和相关证明，不需反复运行已闭合的旧检查。
