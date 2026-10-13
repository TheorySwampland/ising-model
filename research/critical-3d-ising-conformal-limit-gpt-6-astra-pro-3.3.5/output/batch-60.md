# 第六十批：原共同输出的停止似然预算与删除分数能量

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。本批接收 **SLP** 的七件已冻结成果。原“三维临界 Ising 模型的非高斯共形全标度极限”仍为 **OPEN**。

## 1. 本批推进及原问题的位置

在原初始 Gram law 上先抽组件对、使用同一完整实际观察路径，建立严格方向的似然鞅、停止预算和删除分数的精确能量恒等式。

对 J=∫(||d_C||²+||d_D||²)、σ_b=inf{J≥b}，证明 E_actual[K(t∧σ_b)|k,C,D]≤exp(3b)。原 PT 联合矩支付 trace^(1/3) 与 sqrt(mass) 的明确随机预算，所有非负参数、半径及严格端点均按正文。

创新 Brownian 与 raw noise 区分；有限 qΣ 只验证有限模型鞅合法性；没有给 source-free 独立观察块增加谱帽。停止依赖组件对，未把停止输出写成 p_σ 的 Lebesgue 密度或共同输出处的组件均值平方。

SLP15–18 保留补集协方差的非负耗散，并给每个固定有限模型 E||d_C(t)||²=tτ_C+o_C(t)、EJ(t)=t²(τ_C+τ_D)/2+o(t²)。这些余项尚不具有模型类上的一致性。

确定时间的原似然加权退出项 E[K(t)1_{σ_b≤t}]、moving H 的带符号 Gram 因子、统一正时间删除 HS 能量及原三维全题仍 OPEN。单独退出概率、初始矩或停止值不能代替它们。

旧 checkpoint batch55–64 已在 `eeae4e81405a754d0312424f293e7496583c1cb0` 合并。本自然第60批使用新路径，承接 [前批实际提交回执](../input/batch59-publication-receipt.json)，不覆盖恢复的历史批次。原题的唯一全实网格分布极限、全部 Schwartz 联合矩、非高斯、OS/RP/clustering、分离点光滑性和含特殊共形变换的完整协变要求均保留；已证明的有限接口不被当作原完整命题。

## 2. 实际接收、来源和审查归属

七件正文/来源/作者冻结/独审/独审证据/作者接收/接收证据精确复制到本 unit 的 work；共 **239785 B / 3405 LF**。完整身份与后续接受关系见 [本批来源](../input/batch60-source.json)，最终发布核对另记于 [采用核对](../work/review-batch-60.md)。

| 文件 | Bytes | LF |
|---|---:|---:|
| [original-gram-stopped-likelihood-budget.md](../work/original-gram-stopped-likelihood-budget.md) | 19706 | 439 |
| [original-gram-stopped-likelihood-budget-source.json](../work/original-gram-stopped-likelihood-budget-source.json) | 56931 | 782 |
| [original-gram-stopped-likelihood-budget-author-freeze.json](../work/original-gram-stopped-likelihood-budget-author-freeze.json) | 11221 | 163 |
| [review-original-gram-stopped-likelihood-budget.md](../work/review-original-gram-stopped-likelihood-budget.md) | 20649 | 435 |
| [review-original-gram-stopped-likelihood-budget-evidence.json](../work/review-original-gram-stopped-likelihood-budget-evidence.json) | 70048 | 914 |
| [original-gram-stopped-likelihood-budget-author-acceptance.md](../work/original-gram-stopped-likelihood-budget-author-acceptance.md) | 7626 | 81 |
| [original-gram-stopped-likelihood-budget-author-acceptance-evidence.json](../work/original-gram-stopped-likelihood-budget-author-acceptance-evidence.json) | 53604 | 591 |


原 SLP 完整非作者数学独审为 **/root/advance_current_occupation 的1票**，数学与来源必修均0。root 是已经披露的共同作者，本次实际作者接收及新接收准备、报告和发布采用均新增0张独立数学票；不转移前驱审票。原 source/freeze 的 pending 留作形成时历史记录，五件旧输入没有回写。

旧独审 evidence 曾将其自身最终读回留给外部交接，本次没有该旧交接，因而不冒记旧代理后续操作。新准备者确实全文接收五件；root 依其既有主稿阅读，当前又全文读完独审正文、接受正文及新接受 evidence，并对大旧 evidence 只核必要资格、决定、范围、来源与保护字段。本次另立的实际最终门重核 105 保护路径与 484 个原来源节点，全部一致。具体各人的 FULL/部分语义读取边界按各自真实记录。

## 3. 接受的有限数学结论

模型仍是有限 free 零场 pair 铁磁 Ising，有限耦合 \(J\ge0\)，完整非负 source \(w\)，原有限 rates \(q\ge0\)，\(F=Gw\) 和 \(qF\le w\)。所有 ordered 及物理重合指标、完整 source-plus-vacuum 整数 current 和正偶占据均保留。
原 \(Q_k\) 与原初始 Gram law \(\Pi_0(k,C,D)=4f_k^2Q_k(C)Q_k(D)g_k(C,D)/T_0\) 没有替换。没有活跃根时不构造零分母比值；\(q_k=0,F_k>0\) 仍保留原裸 \(Q_k\)。没有 source 的独立观察块从比值和 score 中严格抵消，观察实验仍使用完整原集合，没有添加这些块上的谱帽。

组件对先按原 \(\Pi_0\) 抽取，独立于原自旋和原 raw Brownian。两组件使用同一实际路径 \(O_t=ts+B_t^{\rm raw}\)。有限 Bayes 路径公式使 \(W=O-\int m(O)\) 成为扩观察滤过中的创新 Brownian；deleted/original likelihood 的方向为 \(e^{tM_C/2}R_C=p^0_{C,t}/p_t\)。raw noise 不是创新，组件对在 \(\Pi_0\) 下也没有被假定独立。

令 \(K=R_C^2R_D^2\)，\(J(t)=\int_0^t(\|d_C\|^2+\|d_D\|^2)du\)，对有限非负初始预算 \(b\) 取 \(\sigma_b=\inf\{J\ge b\}\)、\(\theta=t\wedge\sigma_b\)。共同创新给精确交叉项 \(4d_C\cdot d_D\)，而不只是两个单组件漂移的和。有限模型条件 Novikov 和有界停止证明
\[
 E_{\rm actual}[K(\theta)\mid k,C,D]\le e^{3b},\qquad
 \mathcal S_b(t)\le E_{\Pi_0}e^{3b}.
\]
\(b=0\) 时停在 0，实际统计量恰为 1；空命中集的停时为无穷。\(q_\Sigma\) 只证明每个有限模型的鞅合法性，不是一个统一预算费。常数预算的随机指数步骤属于标准推论；新的有限应用是原初始 Gram 联合 PT 费用支付随机预算。

记 \(\eta_*=(\pi^4/12)^{1/3}\)，\(a_r(\eta)=3\eta^3/(4r^4)\)，\(B_r(\eta)=1+2\sec^4r\,a_r/(1-a_r)\)。每个分量分别满足 \(\eta\ge0\)、\(0<r<\pi/2\)、\(a_r(\eta)<1\)。纯 trace 预算
\[
 b=b_0+(\eta\tau_C^{1/3}+\zeta\tau_D^{1/3})/3
\]
给 \(\mathcal S_b\le25e^{3b_0}B_r(\eta)B_s(\zeta)\)，其中 \(b_0\ge0\)、\(0\le\eta,\zeta<\eta_*\)。混合预算
\[
 b=b_0+u_C\sqrt{M_C}+u_D\sqrt{M_D}+v_C\tau_C^{1/3}+v_D\tau_D^{1/3}
\]
给
\[
 \mathcal S_b\le10e^{3b_0}\sec^2(3\sqrt2u_C)\sec^2(3\sqrt2u_D)
 \sqrt{B_r(6v_C)B_s(6v_D)}.
\]
这里四个非负下界全部必要：\(0\le u_C,u_D<\pi/(6\sqrt2)\)、\(0\le v_C,v_D<\eta_*/6\)，且分别 \(a_r(6v_C)<1\)、\(a_s(6v_D)<1\)。这些是在原联合 Gram 矩上得到的费用，没有组件独立性或线性质量/trace 指数结论，也不声称常数或端点最优。

最后，\(d_C\) 在实际创新下满足
\[
 dd_C=B_{C,h}\,dW-\mathsf C_Cd_C\,dt,
\]
并保留精确能量及非负耗散：
\[
 E\|d_C(t)\|^2+2E\int_0^t d_C^T\mathsf C_Cd_C\,du
 =E\int_0^t\|B_{C,h}\|_{\rm HS}^2du.
\]
只需补集协方差 \(\mathsf C_C\) 半正定，不需删除差 \(B_C\) 半正定。在固定有限模型下连续有界性给 \(E\|d_C(t)\|^2=t\tau_C+o_C(t)\)，以及 \(E[J(t)\mid C,D]=t^2(\tau_C+\tau_D)/2+o_{C,D}(t^2)\)。不能据此将余项升级为模型类上的统一估计。

## 4. 本次保留为 OPEN 的边界

停止是组件对相关的。不能把 \(p_{\sigma_b}\) 叫作停止输出的 Lebesgue 密度，也不能把 \(\mathcal S_b\) 写成某一个共同输出处的组件均值平方。原确定时间仍是
\[
 \mathcal L(t)=E_{\Pi_0,\rm actual}K(t),\qquad
 p_tR_C^2R_D^2=e^{-t(M_C+M_D)}(p^0_{C,t})^2(p^0_{D,t})^2/p_t^3.
\]
SLP 只得到
\[
 \mathcal L(t)\le\mathcal S_b(t)+E_{\Pi_0,\rm actual}[K(t)1_{\{\sigma_b\le t\}}].
\]
最后的原似然加权退出项没有支付；初始预算尾或单独退出概率都不足以消掉它。原 moving \(H_C,H_D\) 的带符号 Gram 因子 \(\langle H_C,H_D\rangle/g_k(C,D)\) 即使停止也仍未支付。统一正时间删除 HS 能量、统一 Taylor 余项、MC9 的一般质量–curl 符号、AC23 的相对 residual 支付，以及无限体积和完整观察 passage 都保持其原缺口。
RP/MC 的 law、比值和生成元，AC 的 quotient 方法、MCC 的创新路径以及 PT25/PT27 的初始费用仍属原优先权。SLP 不改变原题要求：同一个未知 \(\Delta_\sigma\in(1/2,1)\) 和固定归一化，所有正实数网格 \(a\downarrow0\) 的唯一分布极限、所有实 Schwartz 联合矩、非高斯、OS/RP/clustering、分离点光滑性和完整 Möbius（含特殊共形）协变。原完整命题未解决。



## 5. 自然批次与实际发布约束

本批基线是第59批实际提交 `3084716fb33b12731e1c2afeab6193a457f04e19`，own树 `939522d419a2e225ab339fef4d01dd65dfdc7fbf`。前批回执记录 14 个文件、481520 B 在该固定提交下全部 raw 相等。

七件数学包、前批回执、报告/来源/采用核对和三导航共 **14变更=11新文件+3导航替换**；own 从 1005 blobs/19目录/1024 项变为 1016 blobs/19目录/1035 项，1002 个旧非导航 blob 按原 mode/type/SHA 继承。其他13个 unit 以及根与共享文件均保护。执行更新前重新读取最新 main，仅在本 unit 起始树仍等于基线时，以最新父提交作预期值进行非 force 更新；实际提交和固定 raw 成功只在发生后写入单独回执。

确定时间的原似然加权退出项 E[K(t)1_{σ_b≤t}]、moving H 的带符号 Gram 因子、统一正时间删除 HS 能量及原三维全题仍 OPEN。单独退出概率、初始矩或停止值不能代替它们。
