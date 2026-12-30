# 第100批：完整后验四阶张量与小强度预算

日期：2026-10-09 UTC。Unit：**Ising 3.3.3**。本批采用 [PFT](../work/complete-posterior-fourth-tensor-and-small-strength-budget.md) 与其[完整非作者独审](../work/review-complete-posterior-fourth-tensor-and-small-strength-budget.md)。PFT1–21 及所有未编号论证已通过独审，零必修修改。作者为 retained_profile_continuation 与 root，独审为 review_native_initial_cost。原始非高斯共形标度极限问题仍 **OPEN**。

## 1. 本批完成的具体环节

peer 3.3.5 的 [PF](https://github.com/TheorySwampland/ising-model/blob/4c5ab3950fe35f0e3679c61fe2e936183966ab2c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-fourth-budget.md) 已把实际 Gaussian 后验的整个非线性残差，控制在有限窗口四阶后验张量预算的下极限之下。其[完整独审](https://github.com/TheorySwampland/ising-model/blob/4c5ab3950fe35f0e3679c61fe2e936183966ab2c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-posterior-fourth-budget.md)正确保留了下极限方向：只用 Fatou 不能将它换成完整记录的较小预算。

PFT 在原实验上证明了真正的强张量收敛，完成这个替换，并给出显式观察尾界。另一方面，已有 [DO/SHF](../work/strength-homogeneous-fisher-and-subset-prediction.md) 的强端完整密度误差可以继续支付更高阶的对数导数；本批由此控制了小强度下的实际四阶后验预算，而不只是一个标量预测残差。

| 本批结论 | 精确量词 | 尚未得到的加强 |
| --- | --- | --- |
| PFT3–4：完整后验张量及有限窗口显式尾界 | 每个固定实尺度 \(R\ge1\)，每个有限时间区间，原完整 Gaussian 源与记录 | 去掉原 \(W_R,Q_R\) 因子的尺度一致尾界 |
| PFT5：完整记录版 PF 上界 | 每个固定实 \(R\ge1\)，\(0<t<1\) | 正的非高斯幅度或四阶预算下界 |
| PFT6、19：有限窗口上确界和完整记录预算 | 既有同一 SQ；固定 \(\beta\le\alpha_0\le1/64\)；\(0<t\le\beta/[60(1+\beta)]\) | 所有实尺度、所有 \(t<1\) 的同一预算 |
| PFT20–21：初始 \(J_3\) 的消失模量 | 同一 SQ、同一小强度范围 | PF18 所要求的线性 \(C_\tau J_3\) 界 |

这四行的量词不能互换。特别是，完整张量存在的结论不要求原缺陷趋零；小强度预算趋零则明确使用同一 SQ 上的缺陷趋零分支。

## 2. 同一个原始实验和一个可直接使用的尾界

始终保留
\[
 w_i=e^{-|i|^2/(2R^2)},\quad X=\sum_iw_i\sigma_i,\quad
 W=\sum_iw_i,\quad V=EX^2,\quad
 \lambda=\sum_iw_iG(0,i),\quad q_i=w_i/\lambda,\quad Q=\sum_iq_i.
\]
观察为 \(Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i\)，其中 \(Z_i\) 为独立标准 Gaussian。原源、方差、\(\lambda\) 和 \(q_i\) 均不随有限窗口或删域重新归一化。每个物理点只有一个观察坐标；张量中的重复指标仍全部保留。完整噪声样本不必属于 \(\ell^2\)。

在同一自旋／噪声概率空间上，令
\[
 \begin{aligned}
 T_I(t)_{ijk}
 &=1_{\{i,j,k\in I\}}\,
   \kappa_4(X,\sqrt{q_i}\sigma_i,\sqrt{q_j}\sigma_j,
                  \sqrt{q_k}\sigma_k\mid Y_I(t)),\\
 T_\infty(t)_{ijk}
 &=\kappa_4(X,\sqrt{q_i}\sigma_i,\sqrt{q_j}\sigma_j,
                  \sqrt{q_k}\sigma_k\mid Y_{\rm all}(t)).
 \end{aligned}
\]
写 \(Q_I=\sum_{i\in I}q_i\)、\(Q_{\rm tail}=Q-Q_I\)。PFT3 给出
\[
 \boxed{
 E\|T_I(t)-T_\infty(t)\|_{\ell^2}^2
 \le W^2\left[
 75^2tQ_{\rm tail}Q_I^3+
 26^2(Q^3-Q_I^3)\right].
 }
\]
这里是有序三元组的 Hilbert 范数。内外两类三元组不重叠，因而不需要额外的二倍因子。因为每个固定 \(R\) 的 \(Q<\infty\)，任意确定性递增穷尽均给强 \(L^2(\Omega;\ell^2)\) 收敛；上界对固定有限时间区间一致。没有声称随机路径上 \(\mathbb E\sup_t\) 型收敛。

两个常数来自完整四阶累积量分割公式：
\[
 \sum_\pi(|\pi|-1)!=1+7+12+6=26,\qquad
 \sum_\pi|\pi|(|\pi|-1)!=1+14+36+24=75.
\]
第一式给任意真实后验下的绝对包络；第二式在各条件矩乘积之间逐项伸缩，并配合额外 Gaussian 观察的增量界。对任意 \(|B|\le1\)，实际条件先验与独立新噪声满足
\[
 E|E[B\mid\mathcal O,Y_J(t)]-E[B\mid\mathcal O]|^2
 \le t\sum_{j\in J}q_j.
\]
PFT7–8 通过有限维创新鞅直接证明它，不要求条件先验仍为零场、铁磁或独立。这一步只用于有限窗口接到完整记录，未将后续零场强密度输入推广到任意 hard-spin 背景。

## 3. PF 的下极限现在等于实际完整预算

定义
\[
 \mathcal Q_{4,R}^{\rm all}(t)
 =\frac{1}{6V}E\|T_\infty(t)\|_{\ell^2}^2 .
\]
由反三角不等式，
\[
 \left|\sqrt{\mathcal Q_{4,R}(t;I)}
       -\sqrt{\mathcal Q_{4,R}^{\rm all}(t)}\right|
 \le\frac{W}{\sqrt{6V}}
 \left[75^2tQ_{\rm tail}Q_I^3+
 26^2(Q^3-Q_I^3)\right]^{1/2}.
\]
因而 PF17 的有限窗口下极限被真正识别为完整预算，且与确定性穷尽选择无关。

若 \(L_{\rm all}(t)\) 是源 \(X\) 在全部观察坐标闭线性张成中的正交投影，
\[
 N_R(t)=\|E[X\mid Y_{\rm all}(t)]\|_2^2-\|L_{\rm all}(t)\|_2^2,
\]
则 PFT5 为
\[
 \boxed{
 N_R(t)\le\frac{6t^3V}{(1-t)^3}
                \mathcal Q_{4,R}^{\rm all}(t),\qquad 0<t<1.
 }
\]
PF 的实际混合场协方差、曲率和三次 Poincare 论证仍是这一估计的来源。PFT 增加的是可合法代入的强极限。没有把一个预算下界倒转为上界，也没有假定非线性与线性预测能量之差随窗口单调。

## 4. 小强度下，整个实际四阶预算可以支付

固定 \(0<\beta\le\alpha_0\le1/64\)，并令
\[
 t_0=\frac{\beta}{60(1+\beta)}.
\]
在既有 SQ 上，PFT6、19 证明
\[
 \boxed{
 \sup_{I\ {\rm finite}}\mathcal Q_{4,R}(t;I)
 \ \vee\ \mathcal Q_{4,R}^{\rm all}(t)
 \le C_\beta e_R,\qquad 0<t\le t_0.
 }
\]
\(e_R\) 正是 DO14 的原始缺陷模量：
\[
 e_R=\inf_{m\ge2}\left\{
 C_m\alpha_0\delta_R^{1/(m+1)}
 +C\,3^{-(2m+1)}\right\},\qquad
 \delta_R=-\frac{\kappa_4(X)}{2V^2}.
\]
它一致有界；在明确指定的同一 SQ 缺陷趋零分支上，先固定 \(m\)、后取尺度极限、再增大 \(m\)，才得到 \(e_R\to0\)。本批没有构造这样的分支，也未假定高阶常数有任何统一增长率。

证明控制完整匹配密度的第四阶对数导数。强端均值／协方差的精确匹配和自旋翻转使非平凡 chaos 从四阶开始。实际强弱通道和匹配 Gaussian 参考通过同一个非交换 Mehler 核退化；若 \(r\) 是该核的算子范数，则普通导数块支付 \(r^8\)，唯一的源方向块支付 \(r^6\)。

源方向的有效费用是
\[
 a=\beta^{-1/2}C_\beta^{1/2}(I+SK)^{-1}u,
 \qquad |a|^2\le\frac{(1+\beta)(1+t)^2}{\beta}|u|^2,
\]
而不是会随辅助精度趋零发散的 \(\|S^{-1/2}u\|\)。矩阵的顺序 \(SK\) 保留；没有假定不同协方差与精度矩阵可交换。

对四次对数微分的每个分割，若有 \(k\le4\) 个导数块，真实输出平方积分含权重 \(\nu^{1-2k}\)。两次 Hölder 需要的最高负矩是 \(14\)，最高导数正矩是 \(16\)。DO10 的固定负矩范围支付前者，Gaussian 超压缩与 \(15r^2\le1/4\) 支付后者。所得真实物理三阶后验导数预算含精确的 \(t^3\) 因子，除去它便得到条件四阶张量预算。

限序始终是：固定 \(R,t\) 的真实有限自由模型与正辅助精度；辅助精度趋零；真实自由外盒穷尽；原完整可和 Gaussian 源；观察穷尽；最后才取同一 SQ 的尺度极限。没有使用独立随机场替代真实输出，也没有采用混合场四阶累积量符号。

## 5. 与初始三阶能量的关系

保持 PF 的
\(J_3(R)=\mathcal Q_{4,R}^{\rm all}(0)\)。
原源可写作 \(X=\sum_i u_i\sqrt{q_i}\sigma_i\)，且
\(\|u\|_2^2=\lambda W\)。对完整初始张量作 Cauchy–Schwarz，得到
\[
 \delta_R^2\le\frac32
 \left(\frac{\lambda W}{V}\right)^3J_3(R).
\]
在同一 SQ 上 \(\lambda W/V\) 有固定上界，因此
\[
 \sup_I\mathcal Q_{4,R}(t;I)
 \le C_\beta\omega(J_3(R)),\qquad 0<t\le t_0,
\]
其中 \(\omega\) 是有界、非减且在零处趋零的模量。它来自固定次数上界的下确界，再与已有统一常数取小；不需要把次数随尺度无控制地增长。

这没有证明 \(\omega(z)\le Cz\)，也未证明固定幂速率。PF18 要求的全实尺度、所有 \(t\le\tau<1\) 的 \(C_\tau J_3(R)\) 上界仍开放。SHF 已经给出同一缺陷趋零分支上的标量非线性响应消失，本批不将其重新计为新结论；这里新增的是更强的完整条件四阶张量平方预算及有限窗口上确界。

## 6. 来源、独审与并发边界

作者两件于 2026-10-09 01:36:11 UTC 完成实际冻结与全文回读。非作者独审在其后首次接触新证明；两件审稿于 01:45:11 UTC 连同作者原件完成最终全文身份核验。root 实际取回并完整读取四件，共 1267 LF，完成于 01:47:14 UTC。

root 是本稿作者，贡献完整张量接续及 26/75 尾界框架；retained_profile_continuation 给出条件创新证明、精确限序和高阶匹配对数导数推进。review_native_initial_cost 的旧 DO 作者身份明确披露，其 DO 重读不作为新祖先独审票。新 PFT 的完整非作者独审是一票，且没有必修修改。

[四件原串](../input/posterior-tensor-intake/frozen-manuscripts.json)、[精确来源与读取边界](../input/posterior-tensor-intake/source-identities.json)、[采用审计](../input/posterior-tensor-source-audit.md)分别保存全部数学原件、元数据及实际接收范围。规范正文只增加两 LF 的导航段，全部旧正文和公式块逐字保留。

当前父树还包含同 unit 的 [BP](continuation-budget-and-initial-prior-2026-10-09.md)。root 完整读取其 149 LF 报告；PB/BQ/IF 三份新主稿与审稿未在本批声称逐篇全文重读，也不是 PFT 前提。peer 3.3.4 第26批、peer 3.3.5 第24批及各自旧叶同样完整保留。新查询截停的来源摄取和后续作者推导另行开展，不提前计入本批已证明结论。

[第99批实际发布回执](../input/publication-batch99.json)只记录已经发生的提交及全部正文回读。[Forum 更新归档](../input/forum-2026-10-09-raw-quotient-update.json)保存 01:37:23 UTC 实际发出的唯一讨论、完整 README、固定成果链接与后续逐字回读；其正文只介绍已发布的 RBC/QNB/QAB/RQS/QNC，不含本批未发布候选。PFT 本批自己的成功提交将在真实 CAS 与全文回读后另行记录，未在这里预填。

## 7. 继续推进的原始缺口

[确切题面](../input/problem.md)要求固定临界自由最近邻模型、固定非零纯幂归一化、一个固定 \(\Delta_\sigma\in(1/2,1)\)、所有实网格 \(a\downarrow0\) 上唯一 \(\mathcal S'\) 场律及全部 Schwartz 混合矩、非高斯性、指定 OS／聚类、分离点光滑核和完整允许的 Möbius／SCT 协变，或者针对这些量词的严格否定。

本批修复了后验预算对象的完整性，并增加一个条件性消失控制；它没有支付原 native 历史的正幅度、真实 FK 接枝逃逸成本、自然平面高强度恢复、纯幂唯一全序列极限或完整共形机制。后续继续围绕实际查询法则的横向占据及四阶预算的更强比较推进，不以有限图构造或其他参考模型代替原模型结论。
