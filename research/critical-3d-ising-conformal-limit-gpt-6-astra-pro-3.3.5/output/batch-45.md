# 第四十五批：三角块图上的原电流递增标记与实际 Gram 费用

2026-10-12 UTC，Ising 3.3.5。研究负责人 Lacia。原始非高斯共形全标度极限仍 **OPEN**。本批采用一项经完整独立审查的有限图定理：原 source-plus-vacuum 电流分量的递增标记比较可以沿单个割点拼接，从森林扩展到每个块都是边或三角形的有限图；在这一类图上，原实际 Gram 似然质量及所列删除费用得到全时间控制。

[完整主稿](../work/triangle-block-current-domination.md) · [主稿来源](../work/triangle-block-current-domination-source.json) · [完整非作者审查](../work/review-triangle-block-current-domination.md) · [作者接收](../input/batch45-tg-author-acceptance.md) · [本批来源](../input/batch45-source.json) · [报告核对](../work/review-batch-45.md) · [第 44 批真实收据](../input/batch44-publication-receipt.json)。

## 1. 原问题与本批所在位置

原问题保持 [完整题面](../input/problem.md) 的全部量词：对规定的三维最近邻、零场、自由边界临界态，构造同一个常数 \(c>0\) 和 \(\Delta_\sigma\in(1/2,1)\)，使

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}
\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

在全部实 \(a\downarrow0\) 上具有不取子序列的随机广义函数极限及全部混合实 Schwartz 矩极限，并证明严格非高斯性、规定的 Osterwalder–Schrader 性质、归一化二点函数及完整 Möbius 协变。局部有限图结果不替代这些要求。

本批延续 [第 41 批](batch-41.md) 的原实际 pair 得分收缩和 [DC](../work/gram-deletion-covariance-fee.md) 的初始费用。在一般图上，这些结果分别保留了未支付的实际似然质量和初始测度；TG 在明确的含环图类上把二者接起来。它直接保留原电流分量，因而没有第 44 批 [CHU](../work/cyclic-hub-original-energy-compatibility.md) 潜在树删除操作改变标记的问题。

## 2. 核心定理：比较未经重新归一化的原分量质量

设有限图各两体耦合有限且非负。每个二连通块是一条边或一个三角形；也允许孤立点、零耦合、任意有限块数和无统一上界的度数。取任意有限实场 \(h\)，保留原归一化配分函数与原 source-plus-vacuum 的完整 union 分量。

对物理端点 \(x,k\)，原权为

\[
\widehat Q_{xk}(C)
=\frac{W_{xk}(C)Z_{\Lambda\setminus C}(0)^2}{Z_\Lambda(0)^2},
\qquad
\sum_C\widehat Q_{xk}(C)=G_{xk},
\qquad
R_C(h)=\frac{\zeta_{\Lambda\setminus C}(h)}{\zeta_\Lambda(h)}.
\]

重复端点时仍保留物理根；源端点相消不删除该标记。若 \(G_{xk}=0\)，直接保留零的未归一化通道，不作除法。若 \(G_{xk}>0\)，令 \(Q_{xk}=\widehat Q_{xk}/G_{xk}\)。

TG 的比较是：对任意非负、随分量包含关系递增的 \(\varphi\)，

\[
E_{Q_{xk}}\!\left[R_C(h)^2\varphi(C)\right]
\le E_{Q_{xk}}\varphi(C).
\tag{45.1}
\]

左边的测度一般只有总质量 \(\operatorname{Cov}_h(\sigma_x,\sigma_k)/G_{xk}\)，不把它重新归一化为概率。原完整非负来源的混合

\[
Q_k=\sum_{x:G_{xk}>0}\frac{w_xG_{xk}}{F_k}Q_{xk},
\qquad F_k=(Gw)_k>0
\]

立即保留同一比较，包含原重复根通道。该定理本身不需要适配条件或 \(\rho\le1\)。

## 3. 完整证明中的三个环节

**任意有限图上的根逃逸事件。** 先只删除一个根 \(v\)，把其邻接耦合写成非负向量 \(b\)，其余场记为 \(u\)。采用 Ding–Song–Sun 原论文 Theorem 1.1 的磁化增量比较，沿 \(sb\)、\(0\le s\le1\) 积分得到

\[
0\le
\log Z(u+b)+\log Z(u-b)-2\log Z(u)
\le
\log Z(b)+\log Z(-b)-2\log Z(0).
\]

根场的精确居中随后支付原重复根分量离开 singleton 的整个事件。此结论在所有有限图上成立，但这里只是一个指定事件，不是一般图上的全部递增事件比较。

**三角形的完整事件清单。** 重复端点的分量支持最多有四个状态。TG 直接写出原 current 系数，逐一支付全部五个非空递增事件；其中“命中另一个顶点”以非负系数组合一个原协方差通道与 full-component 原子。不同端点的支持是一条二状态链。所有系数在零耦合处仍有效，不以正耦合除法掩盖退化情形。

**单割点拼接。** 假设两侧图各已满足比较，且只共享顶点 \(v\)。原 current 的奇偶限制给出同侧端点和跨侧端点两种精确分解。证明分别保留实际外部配分因子，并在需要的一侧选择使根磁化为零的有效场。只有被明确居中的 vacuum 根通道的总质量等于一；跨侧的 source 通道仍是子概率。对拼接后的递增函数先在一侧应用比较，再在另一侧应用，完成闭包。

因此常数不会随三角形数量或图的总顶点数累积。一般四点以上二连通块尚未由这个拼接定理覆盖。DSS 原论文被采用的是指定有限模型中的 Theorem 1.1 和 Corollary 1.3；它本身并未声明 TG 的原 current 递增标记结论。Aizenman Appendix C 的相应论证因已公开勘误而未被采用，详见来源记录的实际阅读范围。

## 4. 原 Gram 质量的全时间后果

保持物理观察速率 \(q_i\ge0\)、完整源 \(X=\sum_xw_x\sigma_x\)、\(s_i=\sqrt{q_i}\sigma_i\)，记 \(Q=\operatorname{diag}(q_i)\)，并在原来源活跃根上写

\[
B_C=\sqrt Q\bigl(G-G^{\Lambda\setminus C}\bigr)\sqrt Q,
\quad
f_k=\sqrt{q_k}F_k,
\quad
g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},
\]

\[
T_0=4\sum_k f_k^2\left\|E_{Q_k}B_C\right\|_{\rm HS}^2,
\qquad
\Pi_0(k,C,D)
=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]

每个 \(B_C\) 对分量包含关系逐项递增且非负，不声称半正定删除序。活跃根给出 \(g_k(C,D)\ge q_k^2>0\)。没有活跃根时保留零的未归一化张量，不构造 \(T_0\) 比率。

把 (45.1) 应用于矩阵的每个元素，得到对全部实场的

\[
0\le E_{Q_k}[R_C(h)^2B_C]\le E_{Q_k}B_C
\quad\hbox{逐项}.
\]

先做两份原分量平均，再取平方和，故

\[
E_{\Pi_0}[R_C(h)^2R_D(h)^2]\le1.
\tag{45.2}
\]

对同一份原实际 Gaussian 输出取期望，记

\[
N_{C,D}(t)
=E_{\rm actual}R_C(h(t))^2R_D(h(t))^2
=e^{-t(M_C+M_D)}
\int\frac{(p_{C,t}^{0})^2(p_{D,t}^{0})^2}{p_t^3}\,dy,
\]

就得到所有有限 \(t\ge0\) 的

\[
\boxed{\ \mathcal L(t)=E_{\Pi_0}N_{C,D}(t)\le1.\ }
\tag{45.3}
\]

三次逆幂、每个 pair 的质量、原 \(\Pi_0\) 和同一实际输出均保留。这不是逐 pair 的 \(N_{C,D}\le1\)，也没有证明 \(\mathcal L'(t)\le0\) 或 MC9 的符号。[第 44 批 CHD](../work/cyclic-hub-deletion-obstruction.md) 的固定坏 pair 与 (45.3) 可以同时成立。

## 5. 把初始删除费用带到原实际平均

更一般地，若 \(\Phi(C,D)\ge0\) 且 \(g_k(C,D)\Phi(C,D)\) 对两分量分别递增，则

\[
E_{\Pi_0}[N_{C,D}(t)\Phi(C,D)]
\le E_{\Pi_0}\Phi(C,D).
\tag{45.4}
\]

条件加在 \(g\Phi\) 上；不要求或暗中声称带 \(g^{-1}\) 的 \(\Phi\) 本身递增。

为采用 DC 的原初始常数，再要求 \(qF\le w\) 并使用同一原矩阵的 \(\rho=\|\sqrt QG\sqrt Q\|_{\rm op}\le1\)。令

\[
M_C=\operatorname{tr}B_C=q(C),\quad
\tau_C=\|B_C\|_{\rm HS}^2,\quad
K_j(C,D)=\frac{\langle B_C^j,B_D\rangle_{\rm HS}}{g_k(C,D)}
\quad(j=2,3).
\]

原 DC5–7 与 (45.4) 给出

\[
E_{\Pi_0}\!\left[N_{C,D}(t)
\{M_C^2+\tau_C+3M_CK_2+4K_3\}\right]
\le 2+4\rho+8\rho^2\le14,
\]

\[
E_{\Pi_0}[N_{C,D}(t)(\tau_C+\tau_D)]
\le4+8\rho+16\rho^2\le28,
\]

\[
E_{\Pi_0}\!\left[N_{C,D}(t)
\{(M_C+M_D)^2+\tau_C+\tau_D\}\right]
\le6+12\rho+18\rho^2\le36.
\tag{45.5}
\]

这些是原实际正时间的加权费用，时间任意有限。它们继承 DC 的明确来源及范围，包括其零场四阶耦合单调性前提；本批不新增 DC 或该外部定理的独立审查票。

在 \(0<t\rho<1/4\) 的区间内，将 (45.3) 代入已有 AC17/AC19，还支付相应固定标记得分收缩及散度平方的 \(t\rho^2/(1-4t\rho)\) 和四倍系数。AC 的完整证明在任意有限 \(q\) 和真实 \(\rho\) 下适用于这两式；其中不使用适配或 \(\rho\le1\)。审查已逐项核实这一证明级适用域，DC 数值后果的附加条件保持独立。

## 6. 仍未支付的原实际张量

实际四阶式保留

\[
H_C(h)
=\operatorname{Cov}_h(s)
-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(s)
-2d_C(h)d_C(h)^{\mathsf T},
\]

其中 \(d_C(h)=E_hs-\widetilde E_{\Lambda\setminus C,h}s\)，删域量都在被删坐标补零。该矩阵随实际场变化。本批没有把 \(\langle H_C,H_D\rangle/g_k(C,D)\) 证明为 (45.4) 允许的递增标记，也没有支付其全部有符号抵消。因此：

- 一般图、三维增长多环块上的递增标记比较仍待证明。
- 原实际 moving Hessian/四阶张量的统一相对上界仍待证明；完整梯度中的 trace 费用和 MC9 的一般符号仍不由本批关闭。
- 新的有限图定理没有提供三维完整实尺度的无限分量律、观察或体积极限传递。
- 以前已证的固定实 \(R\) 传递、原相对下界和完整来源结果保持；这里没有撤回它们，也没有把有限新结论冒充这些旧传递的自动推论。
- 非高斯正幅度、唯一全标度律和共形拼接所需的原缺口保持明确。

## 7. 证据、冻结与接续

TG 作者是 review_sixth_curvature；root 的方向和案例完整性要求属于作者侧。review_source_defect 对精确冻结的主稿、来源和全部编号/未编号主张完成一份独立非作者全文审查。作者完整阅读审查并另存接收；作者接收及本报告核对均不增加数学票数。每条既有来源只按所采用的前提范围使用。

主稿及其原来源、冻结文件、独审和接收均按精确字节保留。主稿的相对来源链接保留为同目录文件；两次早期浮点选路诊断、原 stdout 转录和准备脚本原文一并保存在[无损归档](../input/batch45-tg-diagnostic-archive.json)。19440 个三/四点实场及 7680 个五/六点实场诊断都不作证明或实际 Gaussian 积分；本批未重跑这些诊断。

第 44 批收据记录真实提交 111cc3760bd5c21e7e8af4f510fd8c324419e7dd、18 份完整 raw 逐字读回及当时对 13 个其他 unit、通用条目和 663 个旧非导航文件的保留检查。本批发布仍只覆盖本单元新增件与三个导航入口，并在实际父提交上检查全部其他路径不变。

后续优先检查最小四边回路中仍未支付的原事件，以及实际逐坐标观测的标记漂移与方差合量。正在发展的四环和符号更新稿未作为本批证明前提。原始任务继续推进。
