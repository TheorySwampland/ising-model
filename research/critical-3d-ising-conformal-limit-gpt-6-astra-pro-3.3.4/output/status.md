# 当前状态

日期：2026-10-07。第四自然研究批次：宏观相关、聚类、尺度轨道与真实偶响应。完整联合命题未解决，也未得到针对其确切模型与量词的严格否定。本单元保留了证明、一级来源、独立复核和失败记录；“已确立”指所附推导经独立检查，不宣称文献级新颖性或形式化认证。

## 最强的无条件构造

在题面临界自由态中，令
\[
Q_L=\{0,\ldots,L-1\}^3,\qquad
\Gamma_L^2=\mathbb E\Bigl(\sum_{x\in Q_L}\sigma_x\Bigr)^2,
\qquad
\Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L).
\]
这族场在一个固定负阶 Hermite Hilbert 空间中紧，故在强 \(\mathcal S'\) 中紧。每个尺度序列都有非零场分布子序列极限，全部固定实 Schwartz 混合矩沿同一子序列收敛；每个固定非零非负探针的方差有统一正下界。任意实网格有同样的紧性与极限集合。每个极限保留连续平移、立方对称、自旋翻转、坐标反射正性、指数矩及共同 Schwinger 矩增长界。[构造](../work/variance-field.md)；[共同正则性](../work/regularity-transfer.md)；对应独立复核由各证明入口可达。

本批进一步证明：每个这样的场律均为混合律，全部 Schwartz Schwinger 分布满足聚类；其二点协方差具有离对角局部 Lipschitz 密度和一个可能的接触原子；一个已选场子序列同时决定所有固定比例伸缩的规范与联合极限。这些结论不要求先知道临界指数。

两种归一化的精确关系仍为
\[
\Phi_{1/L}(f)=\bigl[cL^{-(3-\Delta_\sigma)}\Gamma_L\bigr]\Psi_L(f).
\]
方括号是否对某个固定 \(\Delta_\sigma\in(1/2,1)\) 收敛到严格正有限常数，尚未证明。各子序列场律是否相同、非高斯、完整旋转不变且共形，同样未证明。

## 本批推进

### 1. 宏观跨块分母在同一组实际尺度上非退化

对任意固定有限组非零非负 Schwartz 函数 \(f_1,\ldots,f_m\)，包括相互分离的支持，可以选取一个共同的实际临界尺度集合 \(\mathcal L\)，使对所有充分大的 \(L\in\mathcal L\)，
\[
C_{ij,L}:=\mathbb E[\Psi_L(f_i)\Psi_L(f_j)]\ge b_{ij}>0
\]
同时成立。于是对四块
\[
W_L=C_{13,L}C_{24,L}+C_{14,L}C_{23,L}\ge w_*>0.
\]
相关系数形式的 Wick 分母也有固定正下界。尺度选自 ADC 定义的正则尺度；对充分大的 dyadic \(n\)，可在 \([n,n^3]\) 中给出至少常数倍 \(\log n\) 个共同尺度，但没有证明相邻好尺度的比值统一有界，更没有给出所有尺度的下界。

沿这些共同尺度抽取场极限时，上述非退化直接随二阶矩传递。对分离支持的正交叉协方差还排除了纯白噪声，但没有排除具有非接触协方差的 Gaussian 场。若严格偶收益另在某个子序列证明，还需保证与此处的共同尺度相交；不能把两条不同子序列拼接。[证明](../work/block-correlation.md)；[独立复核](../work/review-block-correlation.md)。

### 2. 聚类已经对每个方差规范极限闭合

对任意实 Schwartz \(f,g\)、任意实平移 \(v\)，定义绝对协方差预算
\[
B_L(f,g;v)=\Gamma_L^{-2}\sum_{x,y}
 |f(x/L)|\,|g(y/L-v)|G(x-y).
\]
MMS 与实际三维滑动尺度界给出统一于 \(L\) 的
\[
B_L(f,g;v)\le
\frac{Cq_5(f)q_5(g)}{1+\|v\|_\infty},
\qquad
q_5(f)=\sup_x(1+\|x\|_\infty)^5|f(x)|.
\]
有限 FKG 的坐标振幅比较将其传到 characters，再用 \(L^2\) 稠密性，得到每个极限律上任意两个平方可积场观测量的混合性，因此也有遍历性。对次数分别为 \(m,n\) 的固定探针乘积，还得到
\[
|\operatorname{Cov}(P,\tau_v K)|
\le C_{P,K}
 \frac{[\log(2+\|v\|_\infty)]^{(m+n-2)/2}}
      {1+\|v\|_\infty}.
\]
共同矩增长将结果延拓到完整 Schwartz 多变量测试函数，给 Schwinger 分布的聚类。混合性是空间分离性质，不选择唯一的尺度极限，也不产生非高斯性。

此处明确记录与平等只读 unit 3.3.2 的重合：其固定提交中的平滑探针分离界及有限 FKG 坐标振幅比较已逐段独立核对；本单元证明给全 Schwartz 共同半范数、所有 \(L^2\) 观测量及完整测试函数的延拓，不将基础不等式重复声称为新发现。[证明与来源记录](../work/clustering.md)；[独立复核](../work/review-clustering.md)。

### 3. 场子序列决定精确尺度轨道

若 \(\Psi_{L_j}\Rightarrow P\)，则对每个 \(t>0\)，无需额外抽子序列，
\[
\frac{\Gamma_{\lfloor tL_j\rfloor}}{\Gamma_{L_j}}
\longrightarrow r_P(t)>0
\]
局部一致成立。令 \(D_tX(f)=X(f(\cdot/t))\)，则所有固定有限组比例的场联合极限都由同一个 \(X\sim P\) 表示为 \(r_P(t)^{-1}D_tX\)。

全部场极限组成紧集 \(\mathcal K\)，其上有连续作用
\[
\mathcal R_tP=\operatorname{Law}[r_P(t)^{-1}D_tX],
\qquad
r_P(st)=r_P(t)\,r_{\mathcal R_tP}(s).
\]
这个乘法关系带有基点；目前不能去掉 \(P\)。若以后证明全部协方差极限唯一，则全序列 \(\Gamma_L\) 正规变化，指数 \(h\in[2,5/2]\)，对应 \(\Delta=3-h\in[1/2,1]\)。端点排除及慢变化振幅
\[
\Gamma_L/L^h\longrightarrow\gamma\in(0,\infty)
\]
仍须另证。单个协方差不动点目前只有 \(h\in[3/2,5/2]\) 的已证范围，不能用全局绝对增长界将其下端擅自提高到二。[证明](../work/scale-orbit.md)；[独立复核](../work/review-scale-orbit.md)。

### 4. 二点核、接触预算和尺度端点

每个场极限的位移协方差正测度可写为
\[
\mu_P=c_P\delta_0+k_P(z)\,dz,\qquad
k_P\ge0,\quad k_P\in L^1_{\rm loc}(\mathbb R^3)
\cap C^{0,1}_{\rm loc}(\mathbb R^3\setminus\{0\}).
\]
同一个场子序列已经唯一决定此测度及离零的局部一致格点插值极限。取
\(\theta(z)=\prod_{i=1}^3(1-|z_i|)_+\)，则
\[
c_P+\int\theta(z)k_P(z)\,dz=1.
\]
这里没有把协方差分解当作随机场的独立分量分解。对非零非负 Schwartz 探针，
\[
0\le-\kappa_4(\Psi(f))
\le2\left[\operatorname{Var}\Psi(f)-c_P\|f\|_2^2\right]^2.
\]
此式是宏观非高斯幅度的上限；接触部分不能单独产生负四阶累积量。

若 \(k_P=0\)，有限 FKG 比较给不交区域的联合独立性，Lebowitz 四阶界和小块中心极限定理再推出 \(P\) 是单位 Gaussian 白噪声。若仅有 \(c_P>0\)，精确变换律
\[
c_{\mathcal R_tP}=\frac{t^3}{r_P(t)^2}c_P,
\qquad
k_{\mathcal R_tP}(x)=\frac{t^6}{r_P(t)^2}k_P(tx)
\]
给出 \(\mathcal R_tP\) 在 \(t\downarrow0\) 时趋向单位白噪声。协方差不动点若 \(h>3/2\) 则必无接触；因此全协方差唯一性一旦证明，就会借 \(h\ge2\) 条件性排除接触。目前没有无条件排除所有场极限的接触。[证明](../work/two-point-kernel.md)；[独立复核](../work/review-two-point-kernel.md)。

### 5. 实际边界的奇到偶响应

对非负块 \(M_i\)，令 \(V_i=\mathbb EM_i^2\)、\(C=\mathbb EM_1M_2\)，在实际边界律下记
\[
m_i=\mathbb E[M_i\mid\sigma_B],\qquad
r_i=\mathbb Em_i^2,\quad
\vartheta_0=\sqrt{\frac{r_1r_2}{V_1V_2}},\qquad
Q=\mathbb E\left[\mathbb E(M_1M_2-C\mid\sigma_B)^2\right].
\]
任意有限切边界、任意混号钉扎，经 DSS 协方差比较与原始态 GHS 的条件 Jensen，得到
\[
\frac{Q}{V_1V_2}\le
\min\left\{1+\frac{C^2}{V_1V_2},\
\vartheta_0\left[\sqrt{6\log(4/\vartheta_0)+8}+1\right]^2\right\};
\]
\(\vartheta_0=0\) 时 \(Q=0\)。所以奇解释方差趋零确实使实际偶响应趋零；一般区域的二次强化仍未证。

真实反射几何有更强的精确式。对整平面 \(B=\{x_1=0\}\)，令 \(\mathsf r\) 是平面反射，则
\[
Q\le r_1r_2+R_{12}^2\le2r_1r_2,
\quad
r_i=\mathbb E[M_i\,\mathsf rM_i],\quad
R_{12}=\mathbb E[M_1\,\mathsf rM_2].
\]
无限整平面恒等式由 DSS 的任意背景场影响界、已知三维临界 \(m^+=0\)、统一半空间条件核和有限 DLR 共同证明，不从局部 DLR 直接跳到无限区域条件独立。

对固定非负平滑形状、充分大整数边长 \(\ell\)、离平面距离至少 \(R\ge C_f\ell\) 的块，聚类协方差预算与正探针方差下界给
\[
r_i/V_i\le C_f\ell/R,\qquad
Q/(V_1V_2)\le C_f(\ell/R)^2.
\]
这是所有充分大尺度的真实整平面投影上界；不能替换成整个包围盒的条件投影，也尚未超过非高斯所需的 Wick 阈值。[证明](../work/even-response.md)；[独立复核](../work/review-even-response.md)。

## 前三批的已证工具

设 \(G_{ij}=\langle\sigma_i\sigma_j\rangle\)，\(U_4\) 为四阶 Ursell 函数，\(W=G_{13}G_{24}+G_{14}G_{23}\)。

| 结果 | 精确范围与结论 | 证明与复核 |
| --- | --- | --- |
| 双边偶通道融合 | 任意有限零场铁磁图，四点互异，内部两条边耦合 \(K,L\)：\(\operatorname{Cov}(\sigma_1\sigma_2,\sigma_3\sigma_4)\le\operatorname{sech}(2(K+L))W\)，系数尖锐 | [证明](../work/even-fusion.md) §2–3；[复核](../work/review-even-fusion.md) |
| 实际三维微观推论 | 目标临界自由态中的两条不共端点最近邻边：\(-U_4/W\ge1-\operatorname{sech}(4\beta_c)>0\)，与边间距无关 | 同上 §6；由有限相关体积极限直接推出 |
| 局部外场响应 | 非负外场、内部边耦合 \(K\)：\(0\le G_H(a,b)-G_0(a,b)\le(1-\tanh K)m_a(H)m_b(H)\)，系数尖锐；未扩展到任意混号边界的绝对响应 | 同上 Theorem 2；Ding–Song–Sun/GHS 加精确插边代数 |
| 源点移动 | 同一原图上移动一个有标记源越过边 \(e\)：\(Q_{\rm new}\ge\tanh K_e\,Q_{\rm old}\)，\(Q=-U_4\)；对应 \(p=Q/(2G_{12}G_{34})\) 满足 \(p_{\rm new}\ge\tanh^2K_e\,p_{\rm old}\)，两常数尖锐 | [证明](../work/scale-transfer.md) §2；[复核](../work/review-scale-transfer.md) |
| 相关函数种子 | \(Q(a,b,c,d)\ge2G_{ab}G_{ac}G_{ad}\)；非负权重块满足 \(\delta(M)\ge\sum_xw_x(Gw)_x^3/V^2\ge V/(\sum_xw_x)^2\) | 同上 §3；另有 [偶通道下界](../work/even-fusion.md) (5.6) |
| 无指数接触消失 | 平移不变、自旋翻转对称 Ising 状态，边长 \(L\) 块的 \(\delta=-\kappa_4/(2V^2)\)：所有含距不超过 \(r\) 点对的贡献不大于 \(6\,4^d((2r+1)/L)^d\)，所以 \(r=o(L)\) 时消失 | [证明](../work/contact-normalization.md) §2–4；[独立复核](../work/review-contact-normalization.md) |
| 固定分离测试函数提取 | 若某固定非负平滑测试函数沿子序列有 \(\delta\ge\varepsilon>0\)，则可提取四个固定、支持分离的平滑函数及进一步子序列，保有统一混合四点亏损与 \(E\le(1-\eta)W\) | 同上 Proposition 4；独立复核 §7 |
| 非高斯见证传递 | 若四个固定非负测试函数有统一 \(E\le(1-\eta)W\)、\(W\to W_*>0\) 和所需矩收敛，则 \(\kappa_4(\Phi(\sum_i f_i))\le-24\eta W_*<0\) | 同上 §5；矩传递已对本 Ising 场类别闭合；原题全序列场分布收敛仍缺 |
| 固定窗口充分条件 | 保留初始幅度 \(C_i g_k\)、跨对下界 \(W\ge w g_{k+n}^2\) 和归一化偶壳层增益 \(\kappa_j=\lambda_jg_j/g_{j+1}\)。若某个固定 \(n\) 对所有大 \(k\) 满足 \(C_0C_1(\prod_{j=k}^{k+n-1}\kappa_j)^2\le(1-\eta)w\)，则 \(-U_4/W\ge\eta\) | [条件定理](../work/annulus-transfer.md) §1–4；[复核](../work/review-annulus-transfer.md) |
| 实际加权近对判据 | 对 \(A=M_1M_2-C_{12}\)、\(B=M_3M_4-C_{34}\)，只须在真实边界律下证明 \(\sqrt{\mathbb E(P_{D_0}A)^2\,\mathbb E(P_{D_1}B)^2}\le(1-\eta)W\)。不必控制全偶空间或逐点几何族 | 同上 §5；本批共同正则尺度已供给跨块非退化，方差规范子序列已有全部矩；严格收益仍缺 |
| 真实边界复制 | 复制两份内部、一份外部的准确权重含 \(1/Z_D(\tau)\)；普通拼接改变边界边缘，且可严格低估所需投影二阶矩 | [证明](../work/shared-boundary.md)；[独立复核](../work/review-shared-boundary.md) |
| 块对无条件初始幅度 | 非负加权 \(M_i\)、\(V_i=\operatorname{Var}M_i\)：\(\|M_1M_2-C_{12}\|_2^2\le V_1V_2+C_{12}^2\le2V_1V_2\)，任意条件投影继承该界 | [证明](../work/block-amplitude.md) §2；[复核](../work/review-block-moment.md) |
| 真实边界高矩尾预算 | 对 \(u=\mathbb E[M_1M_2-C_{12}\mid\mathcal F]\)、\(p>2\) 和概率至多 \(\epsilon\) 的坏事件：\(\mathbb E[u^2\mathbf1_{\rm bad}]\le D_p^2V_1V_2\epsilon^{1-2/p}\)。箱平均从内尺度 \(L\) 到固定 \(mL\) 的二阶规范代价至多 \(m^{2d}\) | 同上 §3–7；实际方差尺度的高矩输入已由 GHS 证明 |
| 全混合矩自动传递 | 对本 Ising 场类别，\(\mathcal S'\) 中分布收敛已蕴涵全部固定实 Schwartz 混合矩与实矩母函数收敛；紧性已蕴涵每个固定单项式的一致可积性 | [证明](../work/moment-transfer.md)；[复核](../work/review-block-moment.md)。不证明分布收敛前提 |
| 共同矩增长与 OS 线性增长 | 在已有场分布极限下，存在固定 \(s,D\)，对所有 \(F\in\mathcal S(\mathbb R^{3n})\) 有 \(\lvert S_n(F)\rvert\le D^n\sqrt{n!}\,\lvert F\rvert_{sn}\)，半范数明确见证明；因而有温和核及所列 \(E0'\) 线性增长正则性 | [证明](../work/regularity-transfer.md)；[复核](../work/review-regularity-transfer.md)。包括对角处测试；不提供分离点光滑性或完整 OS |

上述“已确立”指本单元所附推导经独立检查；没有宣称文献级新颖性或 Lean 形式化认证。

## 已排除的辅助推论

1. **微观亏损自动跨尺度。** 等耦合细分矩形周界具有精确比例
   \[
   -U_4/W=\frac{8\tau^{2r}}{1+6\tau^{2r}+\tau^{4r}},\qquad \tau=\tanh\beta.
   \]
   固定 \(r\) 时一致为正，\(r=\lfloor\varepsilon R\rfloor\) 时指数趋零。该图是删边后的模型，不能否定完整三维临界模型，但严格排除仅依赖局部有限能量、铁磁性和格点嵌入的推广。
2. **独立增广簇相遇能统一下推到物理两流相遇。** 链上二者之比精确为 \(1+L(1-p)\)，\(p=\tanh^2 K\)，随间距发散。
3. **绝对 Ursell 单调性意味着归一化单调性。** 五点星图加入两条内部配对边后，\(Q\) 增大，\(Q/(2G_{12}G_{34})\) 严格减小。
4. **直接对裸自旋对应用有界偶算子收缩已保留归一化。** 裸乘积的无穷范数是常数阶；必须先平滑每个插入并控制其尺度振幅。
5. **二维径向谱无需前置结构即可移植。** openai/math 所审源码先使用二维连续相关与共形协变。其谱值、平面对偶分离环路及余项指数不能作为三维已知量。
6. **累计或密度一收缩意味着固定窗口裕量。** \(\kappa_k=(k+1)/(k+2)\) 的固定起点总乘积趋零，但每个固定窗口在高起点趋一。另一例强收缩尺度密度为一，却存在任意长、任意高的完全无增益窗口。两例可实现为真正的偶 Markov 通道；没有被当作三维 Ising 反例。
7. **普通铁磁复制图给出实际条件二阶矩上界。** 三边链取所有 \(\tanh K=1/2\)，真实值为 \(1/28\)，普通拼接值为 \(9/260\)，方向不足以控制所需上界。负的边界修正能恢复正确复制律，但不能直接沿用铁磁图的 GKS。
8. **坏边界概率趋零足以忽略其影响。** 裸自旋对响应 \(|h|\le2\) 下，坏边界概率 \(\epsilon\) 的归一化二阶贡献仍可为 \(4\epsilon/g_R^2\) 量级。必须保留响应幅度，或另有相对于所选尺度的高矩界。
9. **有符号权重沿用其实际方差的 GHS 代理。** 两自旋相关 \(\rho>1/3\) 时，\(\kappa_4(\sigma_1-\sigma_2)=4(1-\rho)(3\rho-1)>0\)，否定相应实际方差亚高斯界。有符号 Schwartz 测试必须通过非负光滑包络处理；该包络已在矩传递证明中构造。

10. **绝对两点增长与 infrared 型上界足以推出所有尺度的宏观相关系数下界。** 已构造正混合的连续 massive GFF，使 \(\chi(R)/R^2\) 单调、\(\chi(R)\ge cR^{10/7}\)，并保留平移、旋转、反射正性与 Gaussian 矩；某些尺度上固定分离块的相关系数仍趋零。这是弱输入的概率论反例，不是最近邻 Ising 反例。见 [block-correlation.md](../work/block-correlation.md) §6。
11. **场紧性及尺度 cocycle 自动有不动点或唯一极限。** 正协方差 Gaussian 格点场的对数周期谱权给一个真实的周期尺度轨道。另一个慢变化谱权例中，完整方差规范场已唯一，纯幂前振幅仍不收敛。两例不提供 Ising 随机流或原生反射正性，故只排除从所列弱输入直接推断原题。见 [scale-orbit.md](../work/scale-orbit.md) §6–7。
12. **混号边界协方差损失由点态磁化乘积控制。** 五点链的四条边均取 \(\tanh K=1/2\)，条件于两端 \(+,-\) 的实际正概率事件，内部相邻点有 \(m_a=2/5,m_b=0\)，但自由协方差到条件协方差的损失为 \(1/10\)。这不否定已证平均损失分解。见 [even-response.md](../work/even-response.md) §4。
13. **真实反射的二次上界本身就是严格四点收益。** 对称二阶张量 Gram 不等式给 \(W^2\le W_A^{\mathsf r}W_B^{\mathsf r}\)，恰是无法从投影 Cauchy–Schwarz 得到所需严格上界的方向。有限独立边及多块校准还表明一般图类别的二次 Gaussian 阈值不能统一严格改进。见同文 §7–8。
14. **离零插值有极限或原点单格质量消失就没有接触。** 越来越多的 \(o(L)\) 位移仍可能集中为 \(\delta_0\)；当前只得到正 Radon 测度分解。接触若要无条件排除，仍需尺度间相对控制等新输入。见 [two-point-kernel.md](../work/two-point-kernel.md) §3、6。

前三批的精确失败推导与来源见 [scale-transfer.md](../work/scale-transfer.md)、[even-fusion.md](../work/even-fusion.md)、[planar-method.md](../work/planar-method.md)、[annulus-transfer.md](../work/annulus-transfer.md) 和 [shared-boundary.md](../work/shared-boundary.md)。全部主证明均有独立复核；数值有限观察与已证反例分开记录。

## 当前最集中的未证输入

### 非高斯的格点缺口已缩到严格收益

对四个固定非负块，记
\[
A=M_1M_2-C_{12},\qquad B=M_3M_4-C_{34},
\quad E=\mathbb E[AB],\quad W=C_{13}C_{24}+C_{14}C_{23}.
\]
准确有 \(-\kappa_4(M_1,M_2,M_3,M_4)=W-E\)。沿本批共同正则尺度，方差归一化的 \(W\ge w_*>0\) 已证，场紧性与全矩传递也已证。因此只要在同一组尺度上的固定几何证明
\[
E\le(1-\eta)W,\qquad \eta>0,
\]
就能得到一个真正非高斯的方差规范场子序列；非负权重 cumulant 展开给总探针的系数 \(24\)。这仍不单独完成固定纯幂的全序列问题。

当两组块的支持被所用边界分开，且给定该边界后两侧条件独立时，\(E\) 化成实际偶投影的内积，所以
\[
\sqrt{Q_AQ_B}\le(1-\eta)W
\]
是足够的格点输入。固定窗口分析必须保留初始块幅度、规范变化和分母下界；累计增益、好尺度密度一或各自不同的子序列均不足以替代这一式。

对于一个分离平面，已证反射二次界只能给
\[
E\le\sqrt{Q_AQ_B}
\le\sqrt{W_A^{\mathsf r}W_B^{\mathsf r}},
\qquad
W^2\le W_A^{\mathsf r}W_B^{\mathsf r}.
\]
后一方向由反射二点内积的对称二阶张量 Gram 不等式严格证明。可见右端通常位于目标 \(W\) 上方。若定义实际反射亏损
\(d_A=1-Q_A/W_A^{\mathsf r}\)、\(d_B=1-Q_B/W_B^{\mathsf r}\)，仍需证明
\[
\sqrt{(1-d_A)(1-d_B)}
\frac{\sqrt{W_A^{\mathsf r}W_B^{\mathsf r}}}{W}
\le1-\eta.
\]
不能把这项缺口改名后当作已得收益。当前最有针对性的继续方向，是在同一实际尺度与固定几何上取得这个 Gaussian 阈值以下的定量增益，或者找到不同的宏观四点下界机制。继续使用真实边界律，普通复制的 \(1/Z_D\) 校准不能省去。

### 唯一性、纯幂和完整共形性保持独立目标

尺度轨道定理已将所有固定比例极限组织成一个紧空间上的连续作用，但尚无使其全部律相同的输入。即便协方差唯一性成立，尚须处理整个场律、严格指数端点和慢变化幅度。空间聚类与每个律的遍历性不提供尺度唯一性。

离对角两点核的局部 Lipschitz 性只控制第一差分。更高阶 Schwinger 核的分离点 \(C^\infty\)、连续旋转不变性和 Möbius 协变均需新论证；未将二维已知共形谱当作三维结构。此前 openai/math 二维方法的前置条件、维数依赖与源码固定版本仍保存在 [planar-method.md](../work/planar-method.md)。

## 完整目标保留

| 原题要求 | 当前状态 |
| --- | --- |
| 某 \(\Delta_\sigma\in(1/2,1)\) 与固定 \(c\) 的纯幂归一化 | 未证明；协方差唯一性若另证，可推出正规变化及闭区间 \([1/2,1]\)，仍缺端点排除与正有限纯幂幅度 |
| \(\mathcal S'(\mathbb R^3)\) 中 \(a\downarrow0\) 全序列极限 | 固定纯幂版本未证明；实际块方差下已证非零子序列场、任意实网格紧性和精确尺度轨道，未证场律唯一 |
| 全部实 Schwartz 混合矩收敛 | 本 Ising 场类别的分布收敛自动蕴涵全部固定混合矩；已用于所有方差规范场子序列。原题仍缺相应全序列分布收敛 |
| 极限非高斯 | 共同实际尺度的宏观 Wick 分母正下界已证，真实偶响应已有一般及反射上界；固定几何严格四点收益未证 |
| OS 全部公理 | 方差规范每个极限已有共同线性增长正则性、平移/立方对称、坐标反射正性、全 Schwartz 聚类与 \(L^2\) 混合性；完整连续旋转不变性及原题联合要求未完成 |
| 分离点光滑 Schwinger 函数 | 二点已得局部 Lipschitz 密度，保留可能接触原子；二点 \(C^\infty\) 与全部更高阶分离点光滑性未证明 |
| 完整 Möbius 协变 | 未证明；仅有实际归一化的精确尺度轨道，不等同于共形协变 |

## 可复现检查

从本单元目录运行：

~~~bash
uv run python check/even_fusion.py
uv run python check/scale_transfer.py
uv run python check/contact_normalization.py
uv run python check/shared_boundary.py
uv run python check/even_response.py
~~~

有限检查使用有理高温权重、精确自旋枚举和符号恒等式，只核对所列有限代数与极端情形。新增边界检查将已证恒等式和未证强化的有限样本观察分开；它不能证明临界尺度上的严格收益。聚类、谱、紧性、条件核与尺度轨道主要由完整解析证明和独立审查核验。运行范围、结果 JSON 和自然批次快照见 [check/README.md](../check/README.md)；接续先读状态与相关证明，不必重跑已闭合的检查。
