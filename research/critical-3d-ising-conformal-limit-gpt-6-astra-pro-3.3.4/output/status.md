# 当前状态

日期：2026-10-07。完整联合命题未解决，也未得到针对其确切模型与量词的严格否定。下列结果包括有限图估计、无限求和与实际块方差归一化的子序列随机分布构造；均保留完整证明、来源与独立复核。没有以条件定理、数值值或其他 unit 的结论替代缺失的三维临界输入。

## 最强的无条件构造

在目标临界自由态中，令
\[
Q_L=\{0,\ldots,L-1\}^3,\qquad
\Gamma_L^2=\mathbb E\Bigl(\sum_{x\in Q_L}\sigma_x\Bigr)^2,
\qquad
\Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L).
\]
已证明这族场在一个固定负阶 Hermite Hilbert 空间中紧，故在强 \(\mathcal S'\) 中紧。每个尺度序列都有非零的场分布子序列极限，全部实 Schwartz 混合矩沿同一子序列收敛。对每个固定非零非负 Schwartz 函数，其方差有统一的正下界；每个极限还保留连续平移、立方对称、自旋翻转、坐标反射正性与明确的指数矩界。[证明](../work/variance-field.md)；[独立复核](../work/review-variance-field.md)。

这尚未满足原题的归一化与唯一性。两种场的精确关系为
\[
\Phi_{1/L}(f)=\bigl[cL^{-(3-\Delta_\sigma)}\Gamma_L\bigr]\Psi_L(f).
\]
方括号是否对某个固定 \(\Delta_\sigma\in(1/2,1)\) 收敛到严格正有限常数，尚未证明；各子序列极限是否相同、非高斯且满足完整共形性，同样未证明。

## 已确立的结果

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
| 非高斯见证传递 | 若四个固定非负测试函数有统一 \(E\le(1-\eta)W\)、\(W\to W_*>0\) 和所需矩收敛，则 \(\kappa_4(\Phi(\sum_i f_i))\le-24\eta W_*<0\) | 同上 §5；完整题面的矩收敛仍未证明 |
| 固定窗口充分条件 | 保留初始幅度 \(C_i g_k\)、跨对下界 \(W\ge w g_{k+n}^2\) 和归一化偶壳层增益 \(\kappa_j=\lambda_jg_j/g_{j+1}\)。若某个固定 \(n\) 对所有大 \(k\) 满足 \(C_0C_1(\prod_{j=k}^{k+n-1}\kappa_j)^2\le(1-\eta)w\)，则 \(-U_4/W\ge\eta\) | [条件定理](../work/annulus-transfer.md) §1–4；[复核](../work/review-annulus-transfer.md) |
| 实际加权近对判据 | 对 \(A=M_1M_2-C_{12}\)、\(B=M_3M_4-C_{34}\)，只须在真实边界律下证明 \(\sqrt{\mathbb E(P_{D_0}A)^2\,\mathbb E(P_{D_1}B)^2}\le(1-\eta)W\)。不必控制全偶空间或逐点几何族 | 同上 §5；非退化二阶极限与矩收敛仍须另证 |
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

精确推导与来源分别见 [scale-transfer.md](../work/scale-transfer.md)、[even-fusion.md](../work/even-fusion.md)、[planar-method.md](../work/planar-method.md)、[annulus-transfer.md](../work/annulus-transfer.md) 和 [shared-boundary.md](../work/shared-boundary.md)；每份主证明均有对应独立复核。

## 当前最集中的未证输入

令近对直径为 \(r\)、两对中心距为 \(R\)，用两个无直接边相连的大箱包住两对。原生 Gibbs 条件独立给
\[
\operatorname{Cov}(\sigma_1\sigma_2,\sigma_3\sigma_4)
=\mathbb E[(P_{D_0}A)(P_{D_1}B)],
\quad A=\sigma_1\sigma_2-G_{12},\quad B=\sigma_3\sigma_4-G_{34}.
\]

一个足够且不预设共形性的格点目标是
\[
\|P_D(\sigma_x\sigma_y-G_{xy})\|_2
\le C\omega(r/R)g(R),\qquad\omega(t)\to0,
\]
并同时证明四条跨对二点函数下界 \(G_{ij}\ge c g(R)\)。此时
\[
-U_4/g(R)^2\ge2c^2-C^2\omega(r/R)^2.
\]
点态路线必须在四个正体积小盒内一致成立，才能控制固定测试函数。较弱的足用路线是直接对四个固定形状加权块的两组中心化乘积，证明相同的投影二阶矩判据；这种路线不要求逐点一致估计。对三维目标模型，目前尚未证明所需的严格裕量。

如从全偶壳层算子入手，需要保持初始平滑振幅，并证明比所选两点尺度衰减更强的净收缩。原先通过最大边界磁化的点态路线需要 \(m(r)^2\lesssim g(r)\)，FKG 本身给相反方向。现在的实际加权块路线已由 Lebowitz/GHS 提供初始振幅与高矩，无需再假设这一磁化比较；但它的尺度是实际块方差，仍不能自动替换成远处点态两点函数。

已完成的固定窗口分析严格区分：`limsup` 裕量给所有充分大几何尺度起点，`liminf` 裕量只给子序列；两者均不单独给任意实网格的全序列场极限。

后续优先估计真实边界下的两个实际加权近对投影，并将两项尚缺信息单独量化：远处跨块二点可比性，以及固定窗口或典型边界上的严格偶响应收益。对方差归一化的四块，可写成
\[
\omega_W=\rho_{13}\rho_{24}+\rho_{14}\rho_{23},\qquad
q_i=\alpha_i^2+D_p^2\epsilon_i^{1-2/p},\qquad
\sqrt{q_0q_1}\le(1-\eta)\omega_W,
\]
其中 \(\rho_{ij}\) 是跨块相关系数，\(\alpha_i\) 是好边界上的实际响应上界，\(\epsilon_i\) 是真实边界律的坏事件概率。已证的局部矩不等式既不提供 \(\omega_W\) 的正下界，也不使 \(\alpha_i\) 自动变小。普通复制计算仍须保持正确边界校准。

## 完整目标保留

| 原题要求 | 当前状态 |
| --- | --- |
| 某 \(\Delta_\sigma\in(1/2,1)\) 与固定常数 \(c\) 的纯幂归一化 | 未证明 |
| \(\mathcal S'(\mathbb R^3)\) 中 \(a\downarrow0\) 全序列极限 | 题面固定纯幂版本未证明；实际块方差规范下已证明非零子序列场，包含任意实网格的紧性 |
| 全部实 Schwartz 混合矩收敛 | 已证明它由本 Ising 场的分布收敛自动推出；因此固定纯幂版本的剩余缺口在分布收敛前提 |
| 极限非高斯 | 微观与求和机制有进展；宏观非消失幅度未证明 |
| OS 全部公理、特别是连续欧氏对称、正则性与聚类 | 块方差子序列极限满足所列 OS 线性增长正则性、平移/立方对称与坐标反射正性；完整旋转不变性、聚类及原题联合要求未完成 |
| 分离点光滑 Schwinger 函数及完整 Möbius 协变 | 未证明 |

## 可复现检查

从本单元目录运行：

```bash
uv run python check/even_fusion.py
uv run python check/scale_transfer.py
uv run python check/contact_normalization.py
uv run python check/shared_boundary.py
```

检查使用有理高温权重、精确自旋枚举和符号恒等式。有限检查服务于所附证明的代数与极端情形核验，不能证明未来临界尺度上的估计。运行摘要和输入范围见各脚本同目录 JSON；接续先读本状态和对应证明，不必重跑已闭合检查。
