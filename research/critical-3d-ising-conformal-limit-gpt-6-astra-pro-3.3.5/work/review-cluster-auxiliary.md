# 聚类转移与方差规范辅助场的独立复核

日期：2026-10-07。复核者：本单元 Ward 路线。复核对象为
[cluster-transfer.md](cluster-transfer.md) 与
[variance-auxiliary.md](variance-auxiliary.md)。
先独立重推主要不等式，再按当前稿逐项检查。

**结论：两稿在其明示输入和量词范围内通过。** 没有发现需要阻断使用的符号、常数幂次、极限交换或存在性问题。下面保留可接续的核算，而不是仅作“读过且同意”的记录。此结论不等于已经证明原题的纯幂极限、旋转、非 Gaussian 性或完整共形性。

## 1. 聚类稿的有限正关联估计

令
\[
A=\operatorname{Cov}(u,v),\quad
B=\operatorname{Cov}(u,G),\quad
C=\operatorname{Cov}(F,v),\quad
D=\operatorname{Cov}(F,G).
\]
翻转界 \(|F(\sigma^{x,+})-F(\sigma^{x,-})|\le2l_x\) 使
\(u\pm F\) 单调，其中 \(u=\sum_xl_x\sigma_x\)；\(v\pm G\) 同理。

FKG 分别给
\[
A+B+C+D\ge0,\qquad A-B-C+D\ge0,
\]
\[
A-B+C-D\ge0,\qquad A+B-C-D\ge0.
\]
前两式相加得到 \(D\ge-A\)，后两式相加得到 \(D\le A\)。因此原稿 (2.1) 的
\[
|\operatorname{Cov}(F,G)|
\le\sum_{x,y}l_xm_y\operatorname{Cov}(\sigma_x,\sigma_y)
\tag{R1}
\]
**常数就是一**，没有漏掉因自旋翻转幅度二产生的系数。

对 \(F=\mathcal F(X(f_1),\ldots,X(f_p))\)，一个自旋翻转同时改变多个场坐标；逐坐标 Lipschitz 的望远镜分解给
\[
|\Delta_xF|\le2s_a\sum_iL_i|f_i(ax)|.
\]
因此 (2.2) 也正确。右侧必须使用非负绝对系数包络；不能利用 signed \(E_g\) 源自身的抵消，擅自把 (R1) 的右侧缩小。

### 正关联输入本身

原稿第 7 节的 heat-bath 证明闭合：

- 正关联向量与独立均匀随机变量的联合向量仍正关联，可由条件协方差分解和单变量 Chebyshev 不等式证明。
- \(p_i(\sigma)\) 对其他自旋单调，所以
  \(\sigma_i'=1_{\{U\ge1-p_i(\sigma)\}}-1_{\{U<1-p_i(\sigma)\}}\)
  与保留的其他坐标构成单调映射。
- 有限耦合使完整 sweep 的任意配置间转移概率严格为正；目标 Gibbs 分布在每次 heat-bath 下不变，故从确定性初态收敛到目标分布。
- 正关联对这个有限状态弱极限及随后固定 cylinder 的自由体积极限封闭。

这里没有对任意随机边界条件套用零场 GKS。固定 \(a\) 的无限 Schwartz 和通过绝对可和系数的确定性截断误差处理，也没有遗漏边界项。

## 2. 从二点衰减到有界柱函数

复核的极限顺序是：
\[
\text{固定测试及固定 }t
\quad\longrightarrow\quad a\to0
\quad\longrightarrow\quad |t|\to\infty.
\]
左侧是有界连续有限维函数的协方差，故 law 收敛足够；右侧用已核定的二阶矩转移。不存在把有限格距聚类的 \(|t|\to\infty\) 与标度极限交换的问题。

对 Riesz 核，写
\[
C(h,\tau_tk)=\int b(z)|z-t|^{-\alpha}\,dz,\qquad
b\ge0,\quad b\in\mathcal S.
\]
当 \(|z|\le|t|/2\)，积分不超过
\(2^\alpha|t|^{-\alpha}\|b\|_1\)。
在补集且 \(|z-t|\le1\) 时，快速衰减的 \(b\) 与
\(\int_{|w|\le1}|w|^{-\alpha}dw<\infty\) 控制近奇点部分；
在补集且 \(|z-t|>1\) 时，用 Schwartz 尾即可。因此原稿 (3.2)
\[
C(h,\tau_tk)\le C(1+|t|)^{-\alpha},\qquad 0<\alpha<3,
\tag{R2}
\]
在全部空间方向成立。

有界 Borel 柱函数的推广也正确：在固定有限维边缘测度中取 \(L^2\) 的有界 Lipschitz 逼近。平移不变性使被平移一侧的边缘测度保持相同，因此逼近误差对 \(t\) 一致。这一步若只用 \(p_N(\tau_tg)\) 会引入虚假的增长；原稿没有这样做。

## 3. 无界多项式的截断与对数损失

设 \(P,Q\) 的次数是 \(p,q\ge1\)。取光滑 cutoff，等于一于
\([-K,K]^m\)，等于零于 \([-2K,2K]^m\) 外，导数为 \(O(K^{-1})\)。
则
\[
\|\partial_iP_K\|_\infty\le C K^{p-1},
\]
因为导数打在多项式上产生 \(K^{p-1}\)，打在 cutoff 上产生
\(K^pK^{-1}\)。因此两个固定非负测试包络的系数积恰为
\(K^{p+q-2}\)。

各固定场坐标的亚 Gaussian 尾与有限次并集界给
\[
\|P-P_K\|_2+\|Q-Q_K\|_2\le C e^{-cK^2}.
\tag{R3}
\]
多项式幂可以吸收到稍小的指数中。截断函数绝对值不超过相应多项式绝对值的常数倍，所以其 \(L^2\) 范数对 \(K\) 一致；Cauchy–Schwarz 控制协方差截断误差时没有再产生正幂 \(K\)。

结合 (R2)，得到
\[
|\operatorname{Cov}(P,\tau_tQ)|
\le CK^{p+q-2}(1+|t|)^{-\alpha}+Ce^{-cK^2}.
\]
取 \(K^2=A\log(2+|t|)\)，使 \(cA>\alpha\)，便得到原稿的
\[
(1+|t|)^{-\alpha}
[\log(2+|t|)]^{(p+q-2)/2}
\tag{R4}
\]
速率。常数多项式的协方差单独为零。若只有二点衰减而没有速率，则先固定 \(K\)、取 \(|t|\to\infty\)，再取 \(K\to\infty\)；这个双极限顺序也完整。

## 4. 完整 Schwartz 张量聚类

这里确实需要额外核查，不能由“纯张量稠密”一句话略过。

由已提供的完整 \(S_{2r}\in\mathcal S'(\mathbb R^{6r})\)，对于
\(F_N\to F\) 于 \(\mathcal S(\mathbb R^{3r})\)，有限张量随机多项式满足
\[
\mathbb E|P_{F_N}-P_{F_M}|^2
=S_{2r}(\overline{F_N-F_M}\otimes(F_N-F_M))\to0.
\tag{R5}
\]
故 \(P_F\) 的 \(L^2\) 定义存在。另一方面，每个样本的
\(\Phi^{\otimes r}\) 是 tempered distribution，因此相同 Schwartz 逼近逐样本收敛；取 \(L^2\) 收敛子序列可识别两个定义几乎处处一致。也由此得到可测性。

平移保持场分布，所以在 \(L^2(\operatorname{Law}\Phi)\) 上是等距算子：
\[
\|\tau_tQ_G-\tau_tQ_{G_N}\|_2
=\|Q_G-Q_{G_N}\|_2.
\tag{R6}
\]
用 (R6) 在所有 \(t\) 上统一移除有限张量逼近，便得到原稿 (5.2) 对任意
\(F\in\mathcal S(\mathbb R^{3r})\)、\(G\in\mathcal S(\mathbb R^{3s})\)
成立。它不使用点态四点函数、离对角光滑性或任何应力插入。

**量词结论。** 原稿证明的是每个已有铁磁标量场极限，在二点型衰减时的完整 Schwinger 聚类；它没有构造该极限，也没有证明未知极限已经有 Riesz 二点型。

## 5. 方差规范与实际临界下界

块方差是同一自由临界态的真实量：
\[
\Gamma_L^2=\sum_z|Q_L\cap(Q_L-z)|G(z).
\]
对 \(|z|_\infty\le L/2\)，重叠数至少为 \(cL^3\)。在三维，
\[
\#\{z:|z|_\infty=r\}=(2r+1)^3-(2r-1)^3=24r^2+2.
\]
因此 \(G(z)\ge c|z|_\infty^{-2}\) 的确推出
\[
\Gamma_L^2\ge cL^3\sum_{r\le L/2}1\ge c'L^4.
\tag{R7}
\]
有限个小 \(L\) 由调整常数处理；没有从点态下界擅自推出精确临界幂。

### 原始来源的直接核对

本次直接打开并核对 H. Duminil-Copin、R. Panis，
*New lower bounds for the (near) critical Ising and \(\varphi^4\) models’ two-point functions*，
[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，版本日期 2025-01-10。

核对点如下：

- §1 的 (1.1)、(1.3) 使用最近邻自由有限体积测度及其无限体积极限；
- (1.5) 后明确用 \(\ell^\infty\) 范数；
- (1.7) 明确陈述临界下界 \(c|x|^{-(d-1)}\)，并归于 Simon–Lieb 方法。

本次没有把该论文的三维新指数界、预期数值或其他模型结论代入原稿。使用 (R7) 只需其明示的经典下界。

## 6. 辅助分解和逐测试误差

由精确增广
\(\phi=B\sigma+\zeta\)、\(\operatorname{Cov}\zeta=B\)、\(\zeta\perp\sigma\)，
以及
\[
Bf_L=mf_L+\beta_c(\delta_Lf)_L,
\]
得到
\[
Y_L(f)-\Psi_L(f)
=\frac{\beta_c}{m}\Psi_L(\delta_Lf)
+\frac1{m\Gamma_L}\sum_x\zeta_xf(x/L).
\tag{R8}
\]
符号、因子 \(\beta_c/m\) 与 Gaussian 协方差都正确；这里是 \(B\)，不是 \(B^{-1}\)。

二阶差分积分余项及单位立方体包络给
\[
p(\delta_Lf)\le CL^{-2}q_{4,2}(f).
\]
故漂移项在每个固定 \(L^p\) 中为 \(O(L^{-2})\)。

由于 \(\|B\|\le m\)，Gaussian 项的**方差**不超过
\(CL^3/\Gamma_L^2\)，其 \(L^p\) 范数则是
\(O(L^{3/2}/\Gamma_L)\)。代入 (R7)，两项总 \(L^p\) 误差为
\(O(L^{-1/2})\)。原稿没有混淆方差与标准差。

这里的两项独立且均值为零，所以二阶矩实际上可以相加；原稿允许使用不等式吸收常数也完全足够。临界下界的作用是使 Gaussian 增广误差消失。单为取得 \(Y_L\) 的一致矩界，较弱的
\(\Gamma_L^2\ge L^3\) 已经足够，这一点已与平移稿的实际应用对齐。

## 7. Hilbert 误差的逐项求和

使用原稿指定的
\[
H=-\Delta+|u|^2+1,\quad
\lambda_\nu=2|\nu|+4,\quad
\|F\|_{-6}^2=\sum_\nu\lambda_\nu^{-12}|F(h_\nu)|^2.
\]
三维 Sobolev 点值界施于 \(u^\alpha\partial^\gamma h_\nu\)，最多需要
\(4+2+2=8\) 次乘法或导数；Hermite 升降各产生 \(O(\sqrt{\lambda_\nu})\)，故
\[
q_{4,2}(h_\nu)\le C\lambda_\nu^4.
\]
统一采样则给
\[
L^{-3}\sum_xh_\nu(x/L)^2
\le C\|h_\nu\|_{H^2}^2
\le C\lambda_\nu^2.
\]

所以漂移方差和 Gaussian 方差分别受
\[
CL^{-4}\lambda_\nu^8,\qquad
C\frac{L^3}{\Gamma_L^2}\lambda_\nu^2
\]
控制。与 \(\lambda_\nu^{-12}\) 相乘后，要核对的级数是
\[
\sum_\nu\lambda_\nu^{-4}<\infty,\qquad
\sum_\nu\lambda_\nu^{-10}<\infty.
\tag{R9}
\]
三维壳简并度为 \(O(|\nu|^2)\)，两式均成立。Tonelli 因而给
\[
\mathbb E\|Y_L-\Psi_L\|_{-6}^2
\le C\left(L^{-4}+\frac{L^3}{\Gamma_L^2}\right)
\le C'L^{-1}.
\tag{R10}
\]
原稿用较慢的 \(\sum\lambda^{-4}\) 统一表述求和是正确的，没有遗漏维数简并度。

\(\Psi_L\) 的 \(H^{-5}\) 二阶矩界与 \(H^{-5}\hookrightarrow H^{-6}\) 的紧嵌入提供实际紧性；(R10) 在同一耦合上使 \(Y_L\) 与其有相同子极限。\(H^{-6}\hookrightarrow\mathcal S'\) 对强分布拓扑连续。非零性可以用一个固定非负 \(f\ge1\) 于单位块的探针检查：GKS 给
\(\mathbb E\Psi_L(f)^2\ge1\)，共同高矩保证沿子序列传递二阶矩；因此极限不能是零随机分布。这里未以发散方差替代紧性或非零性论证。

## 8. 一般 mesh 和最终量词

令 \(L=\lfloor1/a\rfloor\)，规范仍为 \(\Gamma_L\)。精确地，
\[
\widetilde\Psi_a(f)=\Psi_L(f(aL\cdot)),\qquad
\widetilde Y_a(f)=Y_L(f(aL\cdot)).
\]
因为 \(aL\to1\)，固定测试函数的这个小尺度变化由共同半范数控制；不需要任何未知的
\(\Gamma_{\lfloor tL\rfloor}/\Gamma_L\) 渐近。

直接用 mesh \(a\) 的差分和采样也得到
\[
\mathbb E\|\widetilde Y_a-\widetilde\Psi_a\|_{-6}^2
\le C\left(a^4+\frac{a^{-3}}{\Gamma_{\lfloor1/a\rfloor}^2}\right)
\le C'a.
\tag{R11}
\]
因此一般 mesh 没有遗漏。固定 Schwartz 矩的误差也在相同索引范围传递。

最终存在性声明止于：真实方差规范场族紧、其子极限非零、辅助场与自旋场共享这些子极限及固定 Schwartz 矩。仍未识别方差规范为题面的固定纯幂；没有全序列唯一性或自动连续尺度协变性。聚类结论则另须极限二点衰减。两稿都保留了这些边界。

