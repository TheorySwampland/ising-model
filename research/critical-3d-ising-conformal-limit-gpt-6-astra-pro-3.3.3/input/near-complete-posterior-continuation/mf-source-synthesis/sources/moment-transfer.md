# 铁磁场的分布收敛与全矩传递

日期：2026-10-07。状态：从标准 Ising 不等式推出的条件定理；完整证明如下，不主张文献新颖性。本文不证明三维临界场的紧性、分布收敛、纯幂规范或二点渐近。

**主要结论。** 对题面这种由零场铁磁自由态构造的自旋场，一旦在 \(\mathcal S'\) 中的全序列分布收敛已经成立，所有固定实 Schwartz 测试函数的混合矩自动收敛。若仅知这族场紧，则所有固定 Schwartz 测试族的有限次单项式已经一致可积。

关键是：非负探针的紧性，由 Lebowitz 四阶界和 Paley--Zygmund 自动转成其二阶矩一致有界；GHS 再提供所有高矩控制。有符号测试使用一个**非负光滑 Schwartz 上包络**，不能直接把其实际方差当作亚高斯方差代理。

## 1. 有限图的非负场射线

先取有限图、有限铁磁二体耦合 \(K_{xy}\ge0\)、零外场及自由自旋。其 Gibbs 权重为
\[
 \mu_0(\sigma)=Z_0^{-1}\exp\!\left(\sum_{xy}K_{xy}\sigma_x\sigma_y\right).
\]
此态具有全局 spin-flip 对称性。令
\[
 M=\sum_xw_x\sigma_x,\qquad w_x\ge0,\qquad
 V=\mathbb E_0M^2=\operatorname{Var}_0M.
\]

**引理 1（精确方差代理的亚高斯界）。** 对任意实数 \(t\)，
\[
 \boxed{\mathbb E_0e^{tM}\le e^{t^2V/2}.} \tag{1.1}
\]

**证明。** 令 \(F(t)=\log\mathbb E_0e^{tM}\)。对于 \(t\ge0\)，倾斜态的外场为 \(h_x=tw_x\ge0\)。任意有限图、非均匀非负外场的 GHS 形式见 [S0, Theorem 3.6]，它给
\[
 F'''(t)
 =\sum_{x,y,z}w_xw_yw_z\,
 \kappa_{3,h}(\sigma_x,\sigma_y,\sigma_z)\le0.
\]
因此 \(F''(t)\le F''(0)=V\)。由 \(F(0)=F'(0)=0\)，
\[
 F(t)=\int_0^t(t-s)F''(s)\,ds\le\tfrac12t^2V.
\]
负 \(t\) 的情形由 \(M\) 的对称分布得到。重复指标在 GHS 中允许；权重为零也不影响结论。\(\square\)

同一二阶导数界还可直接由 Ding--Song--Sun 的协方差比较核对：
\[
 F''(t)=\sum_{x,y}w_xw_y\operatorname{Cov}_{tw}(\sigma_x,\sigma_y)
 \le\sum_{x,y}w_xw_yG_{xy}=V.
\]
因为权重乘积非负，逐项比较合法。该来源的 Corollary 1.3 给出协方差比较，Remark 1.4 明确指出非负场射线上由 GHS 得到的单调性。[S1]

## 2. 有符号系数必须使用绝对包络

取任意实系数 \(v_x\)，记
\[
 X=\sum_xv_x\sigma_x,\qquad Y=\sum_x|v_x|\sigma_x,
 \qquad V_{|v|}=\mathbb EY^2.
\]
GKS 第一不等式给所有自旋单项式的期望非负。对每个整数 \(m\ge0\)，展开并逐项比较得
\[
 \mathbb EX^{2m}
 =\sum_{x_1,\ldots,x_{2m}}\prod_jv_{x_j}\,
 \mathbb E\prod_j\sigma_{x_j}
 \le\mathbb EY^{2m}. \tag{2.1}
\]
两者奇数阶矩为零。有限图上指数级数绝对收敛，因此
\[
 \boxed{\mathbb Ee^{tX}
 \le\mathbb Ee^{|t|Y}
 \le e^{t^2V_{|v|}/2},\qquad t\in\mathbb R.} \tag{2.2}
\]

如果另有非负系数 \(u_x\ge|v_x|\)，则由 \(G_{xy}\ge0\)，
\[
 V_{|v|}\le V_u:=\sum_{x,y}u_xu_yG_{xy},
\]
所以 (2.2) 中也可使用 \(V_u\)。这一步只要求一个方差可控的非负包络。

**不能用 \(\operatorname{Var}X\) 任意替换 \(V_{|v|}\)。** 两个自旋间的相关为 \(\rho\in(0,1)\) 时，令 \(X=\sigma_1-\sigma_2\)。直接计算
\[
 \mathbb EX^2=2(1-\rho),\quad
 \mathbb EX^4=8(1-\rho),\quad
 \kappa_4(X)=4(1-\rho)(3\rho-1).
\]
当 \(\rho>1/3\) 时，第四累积量为正，与 \(\mathbb Ee^{tX}\le\exp(t^2\operatorname{Var}X/2)\) 在零点的四阶展开矛盾。例如 \(\rho=1/2\) 给 \(\operatorname{Var}X=1\)、\(\mathbb EX^4=4\)。这里是实际有限铁磁二自旋模型，故系数符号条件不能省略。

## 3. 尾界、高矩与正探针四阶界

若 \(X\) 满足 (2.2) 且使用的代理为 \(V_*>0\)，Chernoff 给
\[
 \mathbb P(|X|\ge s)\le2e^{-s^2/(2V_*)},\qquad s\ge0.
\]
对任意实数 \(p>0\) 积分可得
\[
 \boxed{
 \mathbb E|X|^p
 \le2(2V_*)^{p/2}\Gamma(1+p/2),
 \qquad
 \|X\|_p\le C_p\sqrt{V_*},
 } \tag{3.1}
\]
其中
\[
 C_p=\bigl[2^{1+p/2}\Gamma(1+p/2)\bigr]^{1/p}.
\]
推导为 \(\mathbb E|X|^p=p\int_0^\infty s^{p-1}\mathbb P(|X|>s)\,ds\)。若 \(V_*=0\)，则 \(X=0\) 几乎处处，结论按零值理解。

此处没有从指数函数大小逐系数推出高阶矩大小；一般函数不等式不允许这种操作。式 (2.1) 的系数比较另由 GKS 逐项证明，而 (3.1) 是尾积分。

对于非负权重的 \(M\)，另有更强的四阶专用界
\[
 \boxed{\mathbb EM^4\le3V^2.} \tag{3.2}
\]
证明是将点态 Lebowitz 不等式
\[
 \mathbb E\sigma_{x_1}\sigma_{x_2}\sigma_{x_3}\sigma_{x_4}
 \le G_{12}G_{34}+G_{13}G_{24}+G_{14}G_{23}
\]
乘以 \(\prod_iw_{x_i}\ge0\) 后求和。三个配对各给 \(V^2\)。重复位置同样允许；不需要连续极限或非碰撞条件。[S2]

## 4. 无限体积与无限和

### 4.1 自由体积极限

对固定有限支撑系数，\(\mu_\Lambda^{\mathrm f}\) 的自由体积极限保留所有上述不等式：指数、任意固定矩及二点函数都是有界 cylinder observable。spin-flip 对称性和 GKS 第一不等式也保留。

这里不需要在无限体积直接对外场配分函数求导。先在有限图完成 GHS 推导，再对固定有限支撑观测量取自由体积极限即可。

### 4.2 绝对可和系数

若 \(v\in\ell^1(\mathbb Z^d)\)，则
\[
 X=\sum_xv_x\sigma_x
\]
在每个自旋配置上绝对收敛，并且有限支撑截断满足确定性上界
\[
 \sup_\sigma|X-X_F|\le\sum_{x\notin F}|v_x|\longrightarrow0.
\]
因此对固定这组系数，任意矩和任意实指数矩都可用有界收敛传递。\(Y=\sum|v_x|\sigma_x\) 同样成立，其方差为绝对收敛的二重和。于是 (1.1)、(2.2)、(3.1)、(3.2) 都延拓到相应的无限和。

若先在有限体积中使用截断和 \(\sum_{x\in\Lambda}v_x\sigma_x\)，可先固定观测量支撑，再取体积极限，最后去掉支撑截断。上面的确定性尾界独立于体积，使这两个极限在固定系数时相容。此处的常数可以随网格尺度变化，不能据此宣称标度极限下的统一矩控制。

### 4.3 更一般的 \(L^2\) 定义

若没有绝对可和性，但存在非负序列 \(u_x\ge|v_x|\) 满足
\[
 V_u=\sum_{x,y}u_xu_yG_{xy}<\infty, \tag{4.1}
\]
仍可将 \(X\) 定义为有限和的 \(L^2\) 极限。因为 \(G\ge0\)，有限集外的非负二重和趋零，并且
\[
 \mathbb E\left|\sum_{x\in F'}v_x\sigma_x-\sum_{x\in F}v_x\sigma_x\right|^2
 \le\sum_{x,y\notin F}u_xu_yG_{xy}\to0
\]
，其中 \(F\subset F'\)。同理非负包络和在 \(L^2\) 中存在。有限截断的指数矩都被 \(e^{t^2V_u/2}\) 控制；从 \(L^2\) 收敛提取几乎处处收敛子序列，用 Fatou 得到极限的同一指数矩界。再在 \(2t\) 处使用界，可知这些指数变量一致可积，故指数矩本身也收敛。高矩传递同理由 (3.1) 完成。

单独一个有符号二次型有限，不等于存在 (4.1) 的绝对包络；这里不省略后者。

### 4.4 题面的 Schwartz 和

对任意固定 \(a>0\)、有限实规范系数 \(s_a\ge0\)，定义
\[
 \Phi_a(f)=s_a\sum_{x\in\mathbb Z^d}\sigma_x f(ax),\qquad f\in\mathcal S(\mathbb R^d).
 \tag{4.2}
\]
Schwartz 衰减给 \(\sum_x|f(ax)|<\infty\)，所以 (4.2) 对每个配置绝对收敛。取任意整数 \(N>d\)，
\[
 |\Phi_a(f)|\le s_a\left[\sum_x(1+|ax|)^{-N}\right]
 \sup_y(1+|y|)^N|f(y)|.
\]
因此每个固定 \(a\) 已定义一个随机 tempered distribution，且全部固定阶矩有限。题面的 \(s_a=c a^{3-\Delta_\sigma}\) 是其中一个选择；这里没有证明存在适当的 \(\Delta_\sigma,c\)，也没有证明上式常数在 \(a\downarrow0\) 时有界。

## 5. 光滑非负 Schwartz 包络的存在

**引理 2。** 对任意有限族实函数 \(f_1,\ldots,f_m\in\mathcal S(\mathbb R^d)\)，存在 \(g\in\mathcal S\)、\(g\ge0\)，满足
\[
 g(x)\ge\sum_{i=1}^m|f_i(x)|\quad\text{对所有 }x. \tag{5.1}
\]

**证明。** 取 \(\chi\in C_c^\infty\)、\(\chi\ge0\)，使 \(\chi\ge1\) 于 \([-1/2,1/2]^d\)，且支撑于 \([-1,1]^d\)。对 \(z\in\mathbb Z^d\) 定义
\[
 c_z=\sup_{y\in z+[-1/2,1/2]^d}\sum_i|f_i(y)|,
 \qquad
 g(x)=\sum_{z\in\mathbb Z^d}c_z\chi(x-z).
\]
该和局部有限；每个点属于某个中心单位立方体，因此对应项已经控制 \(\sum_i|f_i(x)|\)。系数 \(c_z\) 比任意 \((1+|z|)^{-N}\) 衰减更快；每阶导数仅有有界个平移 bump 重叠，故 \(\partial^\alpha g\) 也以任意幂衰减。于是 \(g\in\mathcal S\)。\(\square\)

不能直接把 \(\sum_i|f_i|\) 当作光滑测试函数；绝对值在零点可能不光滑。也不能任取一个固定高斯函数作为所有 Schwartz 函数的上包络。上述构造同时解决光滑性与尾部衰减。

## 6. 显式二阶包络条件下的矩桥接

先陈述一个在尚未获得场紧性时也可直接使用的版本。设对固定测试族有 (5.1) 的包络，且
\[
 \sup_{a\in I}\mathbb E\Phi_a(g)^2\le K<\infty. \tag{6.1}
\]
这里 \(I\) 可以是所有充分小的网格尺度，或选定的子序列；所有结论保持同一索引范围。

记 \(X_{a,i}=\Phi_a(f_i)\)。对任意 \(t=(t_1,\ldots,t_m)\in\mathbb R^m\)，系数的绝对值满足
\[
 \left|\sum_i t_i f_i\right|
 \le\|t\|_\infty\sum_i|f_i|
 \le\|t\|_\infty g.
\]
由第 2 节的比较，
\[
 \boxed{
 \mathbb E\exp\!\left(\sum_i t_iX_{a,i}\right)
 \le\exp\!\left(\tfrac12K\|t\|_\infty^2\right),
 \qquad a\in I.
 } \tag{6.2}
\]
故每个坐标的任意绝对矩均一致有界。

若 \(\alpha=(\alpha_1,\ldots,\alpha_m)\in\mathbb N_0^m\)，总次数 \(q=\sum_i\alpha_i\ge1\)，则 Hölder 给
\[
 \mathbb E\left|\prod_iX_{a,i}^{\alpha_i}\right|^2
 \le\prod_{i:\alpha_i>0}
 \left(\mathbb E|X_{a,i}|^{2q}\right)^{\alpha_i/q}.
 \tag{6.3}
\]
右侧一致有界，所以这些单项式一致可积。

若再有有限维向量的弱收敛 \((X_{a,1},\ldots,X_{a,m})\Rightarrow(X_1,\ldots,X_m)\)，则
\[
 \mathbb E\prod_iX_{a,i}^{\alpha_i}
 \longrightarrow\mathbb E\prod_iX_i^{\alpha_i}, \tag{6.4}
\]
且极限矩有限。可将连续多项式先截断为有界连续函数，利用弱收敛，再由 (6.3) 控制截断误差；极限的相应高矩界由 Portmanteau 获得。

同理，(6.2) 在 \(2t\) 处给指数随机变量的一致 \(L^2\) 界，因此所有有限维实矩母函数也逐点收敛，并在极限保留 (6.2)。没有额外假设四阶一致可积。

## 7. 紧性自动提供非负包络的二阶界

**引理 3（非负探针的紧性强迫方差有界）。** 对任意一族非负权重零场铁磁自旋和 \(M_\iota\)，若它们的实值分布紧，则
\[
 \sup_\iota\mathbb EM_\iota^2<\infty. \tag{7.1}
\]
该断言适用于已经按第 4 节定义的无限 Schwartz 和。

**证明。** 写 \(V_\iota=\mathbb EM_\iota^2\)。当 \(V_\iota>0\) 时，对非负随机变量 \(M_\iota^2\) 使用 Paley--Zygmund，再用 (3.2)，得
\[
 \boxed{
 \mathbb P\left(|M_\iota|\ge\sqrt{V_\iota/2}\right)
 \ge\frac{(V_\iota/2)^2}{\mathbb EM_\iota^4}
 \ge\frac1{12}.
 } \tag{7.2}
\]
由紧性，存在 \(R<\infty\)，使所有索引的 \(\mathbb P(|M_\iota|>R)<1/12\)。若 \(V_\iota>2R^2\)，(7.2) 与此矛盾。因此 \(V_\iota\le2R^2\)。零方差情形直接成立。\(\square\)

对于 \(a\downarrow0\) 的收敛族，只需要最终紧性；证明给所有充分小 \(a\) 的同一界，而不必控制远离零的网格。

重要的是使用**非负**探针。一个单独的有符号探针紧，不足以推出其方差有界。例如令两自旋的相关为 \(\rho_n=1-n^{-2}\)，取
\[
 X_n=n^2(\sigma_1-\sigma_2).
\]
则 \(\mathbb P(X_n\ne0)=1/(2n^2)\to0\)，所以 \(X_n\to0\) 依概率，但 \(\mathbb EX_n^2=2n^2\to\infty\)。其非负包络 \(n^2(\sigma_1+\sigma_2)\) 不紧。场在 \(\mathcal S'\) 中的紧性会同时控制所有非负包络探针，因而排除了这个漏洞。

## 8. 主定理：场分布收敛自动提升为全混合矩收敛

考虑由固定零场铁磁自由态及实非负规范系数构造的 (4.2)，或任何逐项具有相同 GKS、GHS 和 Lebowitz 结构的此类场族。

**定理 4。**

1. 若 \(\{\Phi_a\}\) 在 \(\mathcal S'\) 中的分布族紧，则对每个固定实 Schwartz 测试族及每个有限次数单项式，\(\prod_i\Phi_a(f_i)^{\alpha_i}\) 一致可积。
2. 若 \(\Phi_a\Rightarrow\Phi\) 在 \(a\downarrow0\) 时于 \(\mathcal S'\) 全序列成立，则对所有 \(m\ge1\)、所有实 Schwartz 函数 \(f_1,\ldots,f_m\) 及所有非负整数次数 \(\alpha_i\)，
\[
 \boxed{
 \mathbb E\prod_i\Phi_a(f_i)^{\alpha_i}
 \longrightarrow
 \mathbb E\prod_i\Phi(f_i)^{\alpha_i},\qquad
 \mathbb E\left|\prod_i\Phi(f_i)^{\alpha_i}\right|<\infty.
 }
 \tag{8.1}
\]
混合矩本身可正可负。全部有限维实矩母函数也收敛。

**证明。** 对给定测试族取引理 2 的非负 Schwartz 包络 \(g\)。评价 \(T\mapsto T(g)\) 是 \(\mathcal S'\) 上的连续映射，因此场紧性给 \(\Phi_a(g)\) 的实值紧性。引理 3 自动给 (6.1)，第 6 节遂给全部固定测试族单项式的一致可积性。

若场分布收敛，则评价映射还给固定测试族的有限维联合弱收敛。其最终紧性提供上述包络界，(6.4) 给全部混合矩收敛。因为每个有限测试族分别作同一构造，得到题面要求的所有量词，而无需声称一个对全部 Schwartz 函数共同有效的数值常数。\(\square\)

证明实际只需要每个非负 Schwartz 探针的紧性，以及所讨论测试族的有限维联合弱收敛。没有用该条件反向证明 \(\mathcal S'\) 紧性，也没有使用无限维空间中未说明的紧性准则。

**子序列版本。** 若场分布只沿 \(a_n\downarrow0\) 收敛，所有混合矩也只沿同一子序列自动收敛。此定理不能把子序列极限升级为唯一的全序列极限。

## 9. 对非高斯见证和原题的影响

在本 Ising 场族中，若题面所需的全序列分布极限已经另证，就不必再单独假设四阶一致可积或逐一假设混合四阶矩收敛；定理 4 自动提供这些结论，且提供所有阶。

例如对某个固定实 Schwartz 函数 \(f\)，若沿任意趋零子序列已经证明
\[
 \delta_a(f)=\frac{-\kappa_4(\Phi_a(f))}
 {2\operatorname{Var}(\Phi_a(f))^2}\ge\eta>0,
\]
而全序列场分布极限已存在且 \(\operatorname{Var}(\Phi(f))=v>0\)，则自动矩收敛给
\[
 -\kappa_4(\Phi(f))\ge2\eta v^2>0.
\]
这就证明该固定探针的极限非高斯。正方差仍然重要；所有变量整体趋零时，正的归一化缺陷可以与零场极限共存。

因此，原题中“所有 Schwartz 混合矩收敛”的单独要求，在这一具体铁磁场类别内是**给定场分布收敛后的逻辑推论**。这减少的是需要独立验证的桥接条件，并未证明以下尚缺输入：

- 合适的纯幂 \(c a^{3-\Delta_\sigma}\) 及 \(\Delta_\sigma\in(1/2,1)\) 的存在。
- 在该规范下的场紧性、全序列分布极限与唯一性。
- 极限的非退化二点规范及宏观四点缺陷。
- 非碰撞点的平滑 Schwinger 函数、完整 OS 条件和 Möbius 共形协变。

紧性推出的是每个固定探针的二阶界。它不是此前已经证明了临界两点幂律，也不是由单个方差估计自动得到了 \(\mathcal S'\) 紧性。

## 来源与独立性

- **[S0]** F. Camia, C. Garban, C. M. Newman, *Planar Ising magnetization field I. Uniqueness of the critical scaling limit*, arXiv:1205.6610v5，Theorem 3.6：<https://arxiv.org/html/1205.6610v5>。2026-10-07 直接核对其任意有限图、非均匀非负场的 GHS 表述。这个输入没有二维限制；该文的二维指数、二点渐近及标度极限定理均未用于本文。
- **[S1]** J. Ding, J. Song, R. Sun, *A New Correlation Inequality for Ising Models with External Fields*, arXiv:2107.09243v3，Corollary 1.3、式 (1.4) 与 Remark 1.4：<https://arxiv.org/html/2107.09243v3>。2026-10-07 核对原文。本文只使用其场协方差比较及非负射线上的 GHS 单调性。
- **GHS 原始出处。** R. B. Griffiths, C. A. Hurst, S. Sherman, *Concavity of magnetization of an Ising ferromagnet in a positive external field*, J. Math. Phys. **11**, 790--795 (1970)，DOI <https://doi.org/10.1063/1.1665211>。书目信息由 [S1] 的 [GHS70] 核对；本次直接核对的可访问数学表述为 [S1]。
- **[S2]** M. Aizenman, H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models*, arXiv:1912.07973v4，§3 的有限随机流表达及式 (3.11)：<https://arxiv.org/html/1912.07973v4>。其四点 Ursell 非正性即给所用 Lebowitz 符号；没有使用该文的四维标度定理。
- 当前单元的 [contact-normalization.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/contact-normalization.md) 已采用同一 GKS/Lebowitz 约定。本文对矩传递所需的求和、尾积分、包络构造及紧性步骤均给出完整推导。

本批的关键强化——以非负探针的紧性经 Paley--Zygmund 强迫二阶有界——由 even-fusion 与 scale-transfer 分支独立核查后纳入。本文没有新增数值模拟或把有限检查作为通用证明。
