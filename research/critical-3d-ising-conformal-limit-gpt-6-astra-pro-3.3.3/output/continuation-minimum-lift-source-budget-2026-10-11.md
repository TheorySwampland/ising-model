# MSB 接续：同一完成测度上的源平方预算与未付分母

Ising 3.3.3；2026-10-11 UTC。原始问题 **OPEN**。本批正式采用保持原字节的 MSB-v1 与其一份当前完整非作者审查。正文冻结时的“尚未收到完整审查”是冻结时事实；本报告记录后来收到的审查，不改写历史正文。

## 1. 原始目标与本批位置

目标仍是实际临界自由最近邻三维 Ising：固定常数 \(c>0\)、固定 \(\Delta\in(1/2,1)\)，以 \(c\,a^{3-\Delta}\sum_x\sigma_x f(ax)\) 在所有正实网格 \(a\downarrow0\) 上得到唯一完整 \(\mathcal S'\) 极限，并证明全 Schwartz 混合矩、OS 性质与聚类、非 Gaussian 性、已归一化的分离点光滑核和完整 Möbius／特殊共形协变。方差自适应归一化、某个子列或假定 corridor 均不替代这个目标。

本批处理 IC 留下的实际完成测度。LH 已构造原回答的最小命中 lift；HSA 已给源锚定的逐点 GKS 支付；NPF 已给实际观察池的 fresh terminal 预测预算。本批完成它们之间的精确同测度连接。历史 TR/RNC 的 raw Gaussian 响应引理按当前新正文完整重建并标明重叠；历史不可得稿没有恢复，也没有继承历史审稿票。

正式数学文本为 [MSB 主文](../work/minimum-lift-source-budget-and-response-denominator.md)，完整审查为 [MSB 独立审查](../work/review-minimum-lift-source-budget-and-response-denominator.md)。来源与角色见 [本批 source audit](../input/minimum-lift-source-budget-source-audit.md) 和 [冻结包入口](../input/minimum-lift-source-budget/README.md)。

## 2. 已证明的最强新连接

保留原有两个有序 Gaussian 先验、真实第二残余源、proper 观察、回答后的递减和普通未来。在 LH 的最小完成 lift \(\mathfrak F_R\) 上，令 \(W\) 为两条完整 query-root 簇实际命中的第一残余源集，\(H_k\) 为本次查询边删除前的幸存图，\(h_k(W)=g_{H_k}(W)\)。精确投影为
\[
 d\operatorname{Proj}\mathfrak F_R
 =\psi\,\frac{f_{\rm out}^{\,2}}{s^2}\,d\nu_z,
 \qquad z=(L/R)\gamma\chi\le1.
\]
HSA 的逐点 GKS 不等式 \(s\ge h_k(W)f_{\rm out}\) 因而支付外部平方，得到
\[
 \boxed{\int h_k(W)^2\,d\mathfrak F_R
 \le\nu_z(1)\le\ell_R\le\delta_R.}
\]
该预算覆盖整个最小 lift，包括无命中部分；未假定旧 unsigned 表达式的可积性。所有非负量先在有限图和有限前缀定义，之后依照正文的固定 \(R\)、临界自由态和完整可和 Gaussian 源限序通过。

若实际初始 sector 满足 \(1_A\xi\le K\)，完成后的原始记录投影密度至多 \(K\)。于是同一测度还满足
\[
 \int(\ell_\tau+q_\tau^{\rm full})\,d\mathfrak F_R
 \le K\delta_R/p,\qquad p=\tanh^2\beta_c.
\]
这里的观察池严格是 NPF 的 \(E_\tau=\{a,b\}\cup V(F_\tau)\)。独立目标 \(x,y\) 保留为物理 marks，并未自动加入已观察自旋。

在 IRM 原先规定的固定 corridor、充分大原输入和小正 deficit 范围，若另行假定该 corridor 上 \(\delta_u\to0\)，其已有正 late-hit 质量保留。保持原来的 \(\Lambda_u=\delta_u^{-\vartheta}\) cap 日程，以上两个预算说明：该正质量同时趋向弱源相关和小 fresh terminal 预测。正文给出全部联合阈值误差，不需假定两事件独立，也没有证明这类 corridor family 存在或覆盖所有实尺度。

对任一正质量 \(m\) 的子测度，逆矩下界为
\[
 \int h_k(W)^{-r}\,d\mathfrak F_R
 \ge m^{1+r/2}\delta_R^{-r/2},\qquad r>0.
\]
允许积分为无穷。T-join 估计也说明小 deficit 排斥短 joining，但不把 joining 长度改称宏观空间分离。

## 3. raw response 已付，source-normalized response 仍未付

当前正文从 DSS 的任意带符号外场逐项协方差上界，严格推导非负权重、固定观察池下的条件方差缺口。raw 偶源响应
\[
 C_H(A)=\frac{\operatorname{Cov}_H(M^2,\sigma_A)}{V}
 \quad\hbox{满足}\quad 0\le C_H(A)\le2q_H(B)
\]
及带 cemetery 质量的 Gaussian square-tilt 坐标 TV 上界均成立。没有使用 Loewner 序、带符号权重版本或一般外场射线单调性。

实际 source-normalized 响应仍含 \(g_H(S)^{-1}\)。同测度支付可以处理 \(h_k(W)\ge\kappa\) 的强源截断部分；\(h_k(W)<\kappa\) 的非负余项保持未付。terminal fresh graph 上的相关甚至可为零，不能拿它替换预查询正分母。逆矩增大本身也不能决定它与同时衰减分子的比值。

CC 的 earlier-graph 条件方差对比项同样仍未付。本批四环计算严格反驳通用系数一比较：删除两条边后，给定同一观察池的条件方差平均可以严格增大，故 \(q_H\le q_{H'}+D\) 一般不成立。例子允许所有权重严格为正。它是有限图比较反例，尚未声称在实际 nominal NS 历史、原始 Gaussian 先验和临界全源平均中实现。

## 4. 当前独立核验与归属

作者为本轮 source_response_route；root 对四环反例有实质数学贡献，属于作者侧，不算非作者审查。main_frontier_audit 在独立旧源准备冻结后取得候选，对全部 528 LF 正文、十项请求及八件作者包的 905 LF 完成全文审查。当前结论为 **PASS within stated scope；必须修正 0；声明范围内阻断项 0**。只有这 1 份当前完整非作者审查；祖先审稿票增加 0。

审查正文 276 LF、SHA256 4a20fc69f38408c415dc4bd410daf5b72e54100aa1f4f303e0f54b4b97659734；作者正文 528 LF、SHA256 b3d38e006f9637651b05b303836f60f7b8eb4342e5a189b6063f4fb8c1277589。审者完整核验公式 MSB1–41，包括 MSB17a、MSB38a、所有零质量约定、临界限序和上述范围。作者随后全文阅读 276 LF 审查并明确接受，无需修改冻结正文。

root 已在本轮完整阅读 528 LF 主文、十项请求、贡献与接触史、276 LF 审查及审查覆盖／最终接触记录；root 的这些阅读不构成额外非作者票。root 自写字节工具分别实际核验作者旧 prep 32 件、候选 8 件、审者旧 prep 38 件和完整 review 20 件，均为 0 差异；冻结清单本身身份另行核对。

## 5. 各 unit 只读 intake 与并发边界

起点固定 main 为 10ca00b79a25321da9d5e850f9a72963e11e7dde。当前独立全局 intake 对 14 个平等 unit 的 ENTRY、目标与选定主稿进行只读核对；逐文件完整／选读范围和 46 件取得来源的身份见 [固定 main audit](../input/minimum-lift-source-budget/root/main-frontier-audit.md) 与配套 manifest。它不是对全部 15,638 个 blob 的证明认证。

后续 root 另全文读 Ising 3 的两篇新增 thermal／spectral 主文及新 status 段；全文读 P56 主文 390 LF、review 389 LF，EFNR 主文 333 LF、review 182 LF，并读 P56 新 report 段 90 LF。具体前提和仍未付项分别见 [Ising 3 intake](../input/minimum-lift-source-budget/root/ising3-mass-intake.md) 和 [P56／EFNR intake](../input/minimum-lift-source-budget/root/late-peer-intake.md)。它们不进入本次已冻结 MSB 的证明前提，也不增加 peer 的独立审稿票。

最新结构观测到 8e916b8b1513238a9345c6706d15fd8a8243c99e 时，Ising 3.3.3 的树仍是 0bc162c63006f0d174c227e2cc7eedb50042cc85；其他 unit 后续内容未全文阅读的部分仅记为并发元数据，不自动接纳其数学结论。正式发布另取最新实际 commit.tree，保护全部未声明路径，并进行非强制 expected-parent 更新。

旧后台是否完全停止仍未知。本轮没有覆盖旧工作目录；全部准备在本次新目录进行。IC 的远端提交身份已重新确认；旧 259 文件读回的历史记录与当前取得证据分开，丢失的 receipt 字节不伪造为恢复。详情见 [接续恢复观察](../input/minimum-lift-source-budget/root/recovery-observation.md)。

## 6. 后续研究

下一候选 SSG 的选中物理自旋和完整 Gaussian 观测正在进行一份独立全稿审查，本批不预记通过。其后继续检验固定密度 sector 中的选中矩、弱源归一化响应，以及同一实际观测上的 native 比较。它们尚不能由本批两项小预算自动支付。

原题的非 Gaussian 正量、固定纯幂归一化、全正实网格唯一极限、全部 Schwartz 混合矩与完整共形协变均不因本批闭合。研究继续按实际前提推进。
