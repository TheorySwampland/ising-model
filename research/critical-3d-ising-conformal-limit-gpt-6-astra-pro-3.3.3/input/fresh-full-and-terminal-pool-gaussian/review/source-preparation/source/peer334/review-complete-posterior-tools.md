# 完整后验能量比较与 Gaussian likelihood 矩界的独立审查

2026-10-08 UTC，Ising 3.3.4，第十三批。审查者：posterior13；未参与被审查 EG、GLM 的撰写，也未参与 EG10a 的改进。全部远端来源固定于提交 [3e02da8521761cc4eb9cde1e75f6026c16565fb2](https://github.com/TheorySwampland/ising-model/commit/3e02da8521761cc4eb9cde1e75f6026c16565fb2)，tree 为 45fb2888826361d9261de65d627c3f58cff23fbf。其他 unit 只读。

**结论：EG1—EG16 与 GLM1—GLM12 在原稿声明的范围内通过本次独立解析审查，没有发现必须修正的数学错误。** 有限定理的证明与所用参数逐步重建；自由外盒、可和磁源、完整可数观测和尺度极限的顺序另行核对。空间推论保持原 SQ 序列及原来已经归档的上游输入；本稿没有再次证明全部原始文献或原 susceptibility／Hardy 证明。

上批只完成陈述筛查，本稿是新的完整证明审核。另行探索的加强精度与 OU 高次数尾论证见 [新尾稿](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-complete-posterior-tail.md)，不把该新结果倒记为 EG／GLM 原有内容。

## RPT1. 精确对象、真实读取范围和旧版本绑定

四份正式稿均通过 GitHub plugin 以固定提交读取，完整正文全部读完，逐项比对树中的字节数与 Git blob。发表稿的身份如下。

| 固定路径（3.3.3/work/） | 字节 / LF | Git blob | 本次读取 |
|---|---:|---|---|
| [complete-posterior-energy-comparison.md](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/complete-posterior-energy-comparison.md) | 21303 / 321 | 473ae7988c6debac984b1eced2f4721bf2a90513 | 全文，EG1—EG16 全部重新推导 |
| [gaussian-likelihood-moment-budget.md](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-likelihood-moment-budget.md) | 14786 / 248 | 711bf6e6c0d8a34be51cda78d0d000bd2599c0d1 | 全文，GLM1—GLM12 全部重新推导 |
| [review-complete-posterior-energy-comparison.md](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-complete-posterior-energy-comparison.md) | 18680 / 129 | 5bf56a798746171adac1d3b9ded7f132b20a055a | 全文；判定与参与边界均检查 |
| [review-gaussian-likelihood-moment-budget.md](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-gaussian-likelihood-moment-budget.md) | 21300 / 220 | 43c1e50f5f9a9dd188de31b77cf57a83a9f91812 | 全文；包含其非参与的 EG10a 重建 |

两份 review 绑定的是发表前的冻结对象，不直接等同于表中的发表字节。为核清这一点，本次取得 [冻结档案](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/gaussian-channel/frozen-manuscripts.json)，139764 字节，blob de66e6fc1681ceccf3e77f856c603a28c0b87078。仅提取 EG v3、EG review、GLM author、GLM review 四个对应对象，重新计算各自 bytes、LF、SHA256、Git blob，并应用档案明列的发表变换，逐字重建了现在四个发表文件。EG 及两篇 review 只添加导航说明；GLM 只替换开头的审查状态句；数学正文相同。没有把档案中其余版本和协调审查冒认为本次全文阅读。

空间和主文献读取边界：

| 输入 | 本次实际读取 | 采用范围 |
|---|---|---|
| [SQ](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md)，blob 77a199ed444beac95363118679e9e1748b455c94 | 全文 245 LF | 重新核对 SQ5—SQ14 的同一 quasirecord 序列；后续 current 接触论证读过但不是 EG／GLM 的前提，未另作完整原文献审计 |
| [SB](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-scale-binder-cubic.md)，blob b8d267416c47a9aa9f248b79839e96772333d1fd | 第 1—155 行 | §§1—2 完整，重新核对 SB1—SB12；另读到 SB14 及其后开头，不采用未重审的后续完整三次证明 |
| [GHSC](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-heat-scale-bridge.md)，blob e6ef035f99f0058436c54cf3563d6a8c9a8a991e | 第 1—115 行 | §§1—2 完整，Gaussian Fourier 正性、卷积最大值和原磁源方差校准 |
| [3.3.2 AL](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/all-scale-linear-observation.md)，blob 102fe470303792220415117903743aed5a73e852 | 第 1—190 行 | 重新核对 AL1—AL5 中从已有无限态 susceptibility 增长到 plane norm 的推论；没有重新审计上游 susceptibility 原证明 |
| [Ding—Song—Sun，arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) | 直接打开 finite setup、Theorem 1.1／(1.3)、Corollary 1.3／(1.4) 与 (3.1)—(3.2) | 核对任意实外场、signed pins 的确切适用条件，并重建 single-pin 与 derivative 后果；不是全篇 induction proof 的新审核 |

所有 repository 来源都以固定树校验。DSS 使用原论文，不使用曾撤回的替代证明。FKG／GKS、Gaussian 条件期望与基本半群事实均只在下文明确写出的范围使用。各文件实际来源与完整 SHA256 另保存在本批来源记录中。

## RPT2. 有限 EG 定理的原先验和二值输入

有限先验是零场、有限耦合的 pair-ferromagnetic Ising。目标
\[
X=\sum_x a_x\sigma_x,\quad a_x\ge0,\qquad
V=EX^2,\quad F_i=EX\sigma_i,\quad G_{ij}=E\sigma_i\sigma_j.
\]
erasure 是与自旋独立的全部 flags 和被揭示自旋；Gaussian 是全部逐点坐标
\[
Y_i=\sqrt{s_i}\sigma_i+Z_i,\qquad
s_i=\pi_i/(1-\pi_i),\quad 0\le\pi_i\le1/2.
\]
两者使用同一个原先验；Gaussian 匹配精度不能换成 \(\pi_i\)。所比较的是完整条件期望的平方范数 \(P_E,P_G\)，不限制预测器复杂度。

在 i 未被直接 pin 的任意外场／其他 signed-pin 背景下，令
\[
m=E_\nu\sigma_i,\quad v=1-m^2,\quad
a=\frac{\operatorname{Cov}_\nu(X,\sigma_i)}v.
\]
原 DSS 定理取仅 i 上 \(+\infty\) 的扰动，其他扰动为零；i 的原背景有限，其他已经无限的背景不违反其 \(\min(|g_j|,h_j)<\infty\) 条件。二值回归证明 a 等于两个 pin 下目标条件均值的 half-jump。于是
\[
0\le a\le F_i,\qquad
\operatorname{Cov}_\nu(X,\sigma_i)\le F_i(1-m^2).
\tag{RPT1}
\]
不能仅从未归一化的 covariance bound 除以可能很小的 v 来取得这一结论。i 自身的目标项 jump 为一；其他已 pin 的目标项 jump 为零，均与原 \(G_{ii}=1\) 相容。

给定不含 i 的共同背景，新增单点 channel 的目标能量增量等于 \(a^2\) 乘自旋本身的增量。erasure 因而恰为 \(\pi a^2v\)。Gaussian 二值滤波有
\[
dm_t=(1-m_t^2)dW_t,\qquad
M(s,m):=E(m_s-m)^2=\int_0^sE(1-m_t^2)^2dt.
\]
Bayes 式 \(m_t=\tanh(\operatorname{atanh}(m)+Y_t)\) 及 innovation 的二次变差 t 给出该 SDE；全部系数有界，端点 \(m=\pm1\) 直接为零。

原稿两个方向均可重建：
\[
\pi v-M(s,m)\le\frac{\pi v m^2}{1+sv}\le\pi m^2,
\tag{RPT2}
\]
来自标量最佳线性 trial \(M\ge sv^2/(1+sv)\)；另一方面
\[
M'(s)\le v-M(s),\quad
M(s,m)\le v(1-e^{-s})\le sv,
\]
故 \(a^2(M-\pi v)\le F_i^2\pi s\)。原较粗 EG7 的常数 10 也正确：二值 generator 对 \((1-z^2)^2\) 的绝对值至多 4，二重积分成本 \(2s^2\)，配 \(s\le2\pi\) 给出 10。最终较强结论无需继续支付它。

## RPT3. Hybrid telescope、完整能量与算子常数

其余每个位置只保留一种 channel。Gaussian likelihood 贡献
\[
\exp\{\sqrt{s_j}Y_j\sigma_j-s_j\sigma_j^2/2\},
\]
第二项恒定；因此 posterior 仍是原耦合、任意逐点实外场和已揭示的 signed pins。absence flags 不携带自旋信息。不存在两个 channel 同时加入的重复计数，也没有对 Gaussian 记录作线性压缩后继续使用局部外场结论。

顺次揭示其他位置、用原 \(G_{ij}\) 控制每一步 normalized jump，martingale 方差分解给
\[
E|E[\sigma_i\mid O]|^2
\le\sum_{j\ {\rm erasure}}\pi_jG_{ij}^2
 +\sum_{j\ {\rm Gaussian}}s_jG_{ij}^2
\le2\beta_i,\quad
\beta_i=\sum_{j\ne i}\pi_jG_{ij}^2.
\tag{RPT3}
\]
这里背景必须排除 i，本稿确认原文做到了。相邻 hybrid 实验的共同背景具有相同分布；先点态使用 \(a^2\le F_i^2\)，再平均，无需 a 与 m 独立。求和得到
\[
-\sum_i\pi_i s_iF_i^2
\le P_E-P_G
\le2\sum_i\pi_iF_i^2\beta_i.
\tag{RPT4}
\]
EG10a 的改进归于原 review 的建议；本审查者没有参与该建议，可独立审核这个步骤。

由 \((X,\sigma_I)\) 的协方差块有 \(FF^T\preceq VG_I\)。同乘 \(\sqrt\Pi\) 后，左侧 rank-one 的算子范数正是 \(S_F=\sum_i\pi_iF_i^2\)，于是
\[
S_F\le\|\sqrt\Pi G_I\sqrt\Pi\|V=\kappa_\pi V.
\tag{RPT5}
\]
取 trace 会损失观察维度，原稿正确使用了算子范数。两种原始记录包含相同的确定系数线性 trial，其 covariance 为 \(G+\Pi^{-1}-I\)，从而共同线性能量
\[
q=F^T(G+\Pi^{-1}-I)^{-1}F
\ge S_F/(1+\kappa_\pi).
\]
\(q\le P_E,P_G\)，给出 EG11a 的相对误差。\(S_F=0\) 时顺次 channel budget 证明两能量都为零，不取 \(0/0\)。这个 q 不等同于每个 realized erasure mask 上分别优化后再平均的完整线性最优值；该更大线性类仍包含 q。

输出曲率公式也成立：
\[
-I\preceq\nabla^2\log p(y)
\preceq-(1-\kappa_s)I,\qquad
\kappa_s=\|\sqrt S G\sqrt S\|.
\]
证明是 covariance 矩阵半正定、FKG 非负 entries、DSS entrywise envelope 后对 signed vector 取绝对值。它不声称条件 covariance 在 Loewner 意义被 G 支配。

## RPT4. GLM 的两次 Poincaré 与参数范围

以下 \(\kappa=\kappa_s\) 是 Gaussian precision covariance 的范数，不是上一节的 \(\kappa_\pi\)。定义
\[
\ell(y)=E\exp\{\langle\sqrt S\,y,\sigma\rangle-\tfrac12\operatorname{Tr}S\},
\quad f=\log\ell,\quad
A=\sqrt S G\sqrt S,\quad T=\|A\|_{\mathrm{HS}}^2.
\]
\(E_\gamma\ell=1\)，且零场使 f 偶。直接微分及同一 entrywise 论证给
\[
B(y)=\nabla^2f(y),\qquad
0\preceq B(y)\preceq\kappa I,\qquad
\|B(y)\|_{\mathrm{HS}}^2\le T.
\tag{RPT6}
\]
T 包含 onsite terms。有限维时 f 至多线性增长，所有实指数的矩本来就存在；统一定量估计另需如下范围。

对 \(t<1/\kappa\) 取 \(d\gamma_t\propto e^{tf}d\gamma\)，其 potential Hessian 至少
\[
c_tI,\qquad c_t=1-\kappa\max(t,0).
\]
原稿的 Langevin 半群证明具有正确的 factor 2：梯度衰减 \(e^{-c_tu}\)，对不变方差积分后常数为 \(1/c_t\)。本应用 Hessian 有界，强凸性给不变二阶矩，Lipschitz 函数的收敛与平滑截断没有维度常数。

由于 \(\partial_if\) 在偶测度下均值为零，先对每个导数应用 Poincaré，再对 f 应用，得到
\[
E_{\gamma_t}|\nabla f|^2\le T/c_t,\qquad
0\le\phi''(t)=\operatorname{Var}_{\gamma_t}f\le T/c_t^2,
\quad \phi(t)=\log E_\gamma e^{tf}.
\tag{RPT7}
\]
零场偶性在第一步实质地消去了平均梯度平方。带任意固定非零场的先验不能未经修改复用此 T-only 界。

以 \(\phi(0)=\phi(1)=0\) 进行有向 Taylor 积分，得到
\[
J(\kappa)=\int_0^1\frac{1-u}{(1-\kappa u)^2}\,du
=\frac{-\log(1-\kappa)-\kappa}{\kappa^2},\quad J(0)=1/2,
\]
\[
E_\gamma\ell^{-r}
\le\exp\{T[rJ(\kappa)+r^2/2]\},\qquad r\ge0,
\tag{RPT8}
\]
\[
E_\gamma\ell^q
\le\exp\!\left\{\frac{Tq(q-1)}{2(1-q\kappa)^2}\right\},
\qquad q\ge1,\quad q\kappa<1.
\tag{RPT9}
\]
负区间的 \(c_t=1\)，所以负矩没有 \(r\kappa<1\) 限制。正矩的条件只限定这个统一界，不意味着有限维更高矩不存在。\(0\le q\le1\) 的界为一。两种 entropy 是 \(-\phi'(0)\) 与 \(\phi'(1)\)；积分核分别为 \(1-u\)、u，给出的方向及常数正确。

若 \(\kappa=0\)，由 \(A_{ii}=s_i\) 每个精度都为零，所有式子具有稿中声明的连续值。有限 GLM 的 \(\kappa_s<1\) 也使 \(s_i<1\)，因此涉及 EG 时的 \(\pi_i\le1/2\) 自动成立；单独的空间 EG 推论则在其有界强度／大尺度尾上核验这一条件。

## RPT5. 原 SQ 空间预算和维数依赖

Gaussian 权重 \(w_i=e^{-|i|^2/(2R^2)}\)，\(W=\sum_iw_i\)，
\(\lambda=\sum_iw_iG(0,i)\)。正谱测度和 periodized Gaussian Fourier 非负性证明 \(G*w\) 正定，所以
\[
F_i\le F_0=\lambda,\qquad
\|\sqrt S G\sqrt S\|\le\alpha,\quad s_i=\alpha w_i/\lambda.
\tag{RPT10}
\]
下界 \(F_i\ge w_i\lambda\) 来自 G 偶性后的 cosh 恒等式；\(V\asymp W\lambda\) 随后成立。这里不使用连续 Riesz 核，也不使用临界指数。

SQ 所用上游输入是已发表的实际 logarithmic bubble lower bound 与 MMS。对 \((r+1)^{3/2}q(r)\) 必须同时保留 bounded 和 unbounded 两种情况；原稿确实都保留，并由同一 \(n_j\) 取 \(R_j=\lfloor n_j/16\rfloor\)。在这个序列，
\[
W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2,\quad
G(i,j)\le C(\lambda/W)k_R(i,j),
\]
\[
k_R(i,j)=\max\{1,[R/(1+|i-j|_\infty)]^{3/2}\}.
\tag{RPT11}
\]
这不是所有尺度上的 envelope，也没有与另一种 susceptibility record 序列取交。

对任意中心，\(\mu_i=w_i/W\) 满足
\(\mu(B_\infty(z,u))\le C(u/R)^3\)，\(u\ge1\)。平方 kernel 在尺度 u 的三维 shell 上恰到临界 \(u^{-3}\)，每个 dyadic shell 花费常数，故保留 logarithm：
\[
\sup_i\sum_j w_jG_{ij}^2
\le C\lambda^2(1+\log R)/W.
\tag{RPT12}
\]
近点包括对角项，远于 R 的 kernel 为一；估计对 Gaussian tail 中的中心也统一。三维 infrared bound 独立给另一上界 \(CR\)。因此
\[
T\le C\alpha^2L_R,\qquad
\sup_i\sum_j\pi_jG_{ij}^2
\le C\alpha\min\{R/\lambda,\lambda L_R/W\}
\le C\alpha\sqrt{L_R}/R,
\tag{RPT13}
\]
其中 \(L_R=1+\log R\)。第二式包含 \(\pi_iG_{ii}^2=\pi_i\)，同时控制 \(\pi_*\) 和 off-diagonal \(\beta_2\)。结合 EG 得
\[
|P_E-P_G|\le C\alpha^2V\sqrt{L_R}/R.
\tag{RPT14}
\]
有限 channel 及 likelihood 定理无空间维数限制；上述 powers、row sums 和 SQ 选择则明确是三维原模型的输入。

对 compact plane，二维 infrared square shell 给 \(\log R\)，mask norm 由实际无限态 plane covariance 定义。AL 的 translation／Cauchy 正重叠窗口论证确实导出 \(\chi_{\lfloor R\rfloor}\le C_\rho R\lambda_R\)。在其既有全尺度 \(\chi_R/R^{4/3}\to\infty\) 输入下，\(\lambda_R/\log R\to\infty\)。本审查只重新核对这个推论和其所用无限态 susceptibility 身份，未再次证明其上游增长定理。

## RPT6. 外盒、磁源、完整可数记录和强度日程

EG 的界先作用于固定有限 source／observation。自由外盒中有限 spin marginals 收敛；finite energy 保证所需非空自旋 atom 的极限概率为正。erasure 能量是有限比值和。Gaussian 能量
\[
P_{G,H}=\int n_H(y)^2/p_H(y)\,dy
\]
满足 \(n_H^2/p_H\le\|X\|_\infty^2p_H\)，而 \(p_H\) 被同一有限 translated Gaussian family 的和支配。这里可直接用 dominated convergence，不需要优化器系数收敛。

固定宽度去掉正可和 source cutoff 时，系数 \(\ell^1\) 尾给确定的一致误差；条件期望是 \(L^2\) contraction。最后观察窗递增，两个原实验分别由同一独立 mask family／noise family 耦合，条件期望的 \(L^2\) martingale 收敛给完整能量。固定 Gaussian 宽度的 \(\sum_i\pi_i<\infty\) 使 realized erasure mask 几乎处处有限。Gaussian noise 本身不要求属于 \(\ell^2\)。

GLM 在同样固定窗口的自由外盒极限中，likelihood 是有限 mixture，均一 \(\kappa,T\) 由有限自由 covariance 的 entrywise envelope 继承，矩界由 Fatou 传递。之后在指定无限态、可数 product-noise law 下，有限窗 likelihood 构成 mean-one 非负 martingale。共同 \(\bar\kappa<1\) 允许选 \(1<q<1/\bar\kappa\)，正矩使其 UI，极限仍有均值一。负矩再证明极限严格正；故与完整 product-noise law 双向绝对连续。entropy 的全窗极限可由稍大的允许正矩和任意固定负矩控制 UI。没有对未定义的无限 random-field Gibbs posterior 直接套有限 DSS。

只有完成这些固定宽度的步骤后，才取 R 及强度日程。对于 \(\alpha_R=b/\sqrt{L_R}\)，\(\alpha_R^2L_R=O(1)\) 给每个固定正／负矩统一预算；正矩 q 所需起始尺度可以依赖 q。相同日程下
\[
\frac{|P_E-P_G|}{\alpha_R^3V}=O_b(L_R/R)\to0.
\]
更一般的足够条件是 \(\alpha_R^2L_R=O(1)\) 与
\(\alpha_R R/\sqrt{L_R}\to\infty\)。若这些上界不消失，不能反推实际能量差不消失。

## RPT7. 完整线性残余及审查边界

在 complete Gaussian 记录中，令 \(v=\sqrt S F\)，\(b=(I+A)^{-1}v\)。原 covariance block 给 \(v\in\ell^2\)，\(I+A\) bounded 且至少为 I，因此 b 存在，\(b\cdot Y\) 是完整线性最优预测的 \(L^2\) 极限。记 \(n(y)=E[X L_\sigma(y)]\)，则精确正交性给
\[
P_G-q_{\rm lin}
=E_p|E[X\mid Y]-b\cdot Y|^2
=\int\frac{|n(y)-\ell(y)b\cdot y|^2}{\ell(y)}\,d\gamma(y).
\tag{RPT15}
\]
原可和 source 有 \(|n|\le\|X\|_\infty\ell\)，完整 likelihood 的正性使此式明确。原 GLM 提供分母的负矩，原 EG 提供 complete-energy 转移；两篇原稿自身没有估计 numerator 的无界 Hermite 尾。不能用其 strong log-concavity、固定次数结果或 output entropy 单独替换这个尾问题。

**本次通过的对象范围**是同一实际先验上的完整预测能量比较和 likelihood 矩预算。它们没有构造两个 posterior 随机变量的趋近耦合，没有证明所有统计决策等价、full posterior law、正 Binder 振幅、固定纯幂全序列场极限或 special conformal covariance。新尾研究与低次四点预算的接合必须另列新命题、另做独立复核。

本稿无数值校准前提，未修改任何被审查稿、既有 own-unit 文件或其他 unit。没有发现必须通知作者修正的错误；较有价值的新利用是带源残余在加强 Gaussian 精度下的定量 OU 尾预算，已分出新稿，避免审核与新证明混记。
