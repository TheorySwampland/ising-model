# 第六十一批：双 current 的三阶删除恒等式、双源平均与森林常数6

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。本批接收 **CDF** 的七件已冻结成果。原“三维临界 Ising 模型的非高斯共形全标度极限”仍为 **OPEN**。

## 1. 本批推进及原问题的位置

在原完整 source-plus-vacuum 整数 current 上证明重复槽六阶消去及互不相交组件的重新选根，得到删除协方差的三阶余量恒等式。

一般有限图的余量矩阵是协方差核之和，因而半正定；这支付原双源平均下保留非负费用的三阶上界6。森林中额外逐项非负，把同一保留费用上界6推广到每个原固定根；旧 WPT 全正路径族给裸三阶常数6的尖锐下界。

B_C 是删除差，未假设其半正定；协方差余量矩阵的半正定性不等于逐项非负。所有有序与物理重合槽、q_k=0但F_k>0的根、raw 零渠道与完整 w/q 均保留。

旧 DE/OC3 的含 M³+3Mτ+6J 恒等式、常数10以及旧 NW 双源法则均保留优先权；新结果支付更强的保留费用6，但分清一般图平均与森林固定根两个范围，不扩成 Kac 阶乘或线性质量指数矩。

一般图固定根的余量总和符号、裸三阶常数6和更弱费用条件仍 OPEN。K₂,₃ 只给负的单项协方差，没有构造总余量或裸三阶反例。原 Pi0 一次 Gram、实际 p⁻³、moving H 和原三维全题仍未支付。

旧 checkpoint batch55–64 已在 `eeae4e81405a754d0312424f293e7496583c1cb0` 合并。本自然第61批使用新路径，承接 [前批实际提交回执](../input/batch60-publication-receipt.json)，不覆盖恢复的历史批次。原题的唯一全实网格分布极限、全部 Schwartz 联合矩、非高斯、OS/RP/clustering、分离点光滑性和含特殊共形变换的完整协变要求均保留；已证明的有限接口不被当作原完整命题。

## 2. 实际接收、来源和审查归属

七件正文/来源/作者冻结/独审/独审证据/作者接收/接收证据精确复制到本 unit 的 work；共 **233141 B / 5141 LF**。完整身份与后续接受关系见 [本批来源](../input/batch61-source.json)，最终发布核对另记于 [采用核对](../work/review-batch-61.md)。

| 文件 | Bytes | LF |
|---|---:|---:|
| [original-current-cubic-deletion-and-forest.md](../work/original-current-cubic-deletion-and-forest.md) | 38793 | 934 |
| [original-current-cubic-deletion-and-forest-source.json](../work/original-current-cubic-deletion-and-forest-source.json) | 51538 | 1324 |
| [original-current-cubic-deletion-and-forest-author-freeze.json](../work/original-current-cubic-deletion-and-forest-author-freeze.json) | 10405 | 243 |
| [review-original-current-cubic-deletion-and-forest.md](../work/review-original-current-cubic-deletion-and-forest.md) | 21061 | 392 |
| [review-original-current-cubic-deletion-and-forest-evidence.json](../work/review-original-current-cubic-deletion-and-forest-evidence.json) | 69475 | 1640 |
| [original-current-cubic-deletion-and-forest-author-acceptance.md](../work/original-current-cubic-deletion-and-forest-author-acceptance.md) | 5125 | 59 |
| [original-current-cubic-deletion-and-forest-author-acceptance-evidence.json](../work/original-current-cubic-deletion-and-forest-author-acceptance-evidence.json) | 36744 | 549 |


原 CDF 完整非作者数学独审为 **/root/advance_matrix_marks 的1票**，数学与来源必修均0。root 是已经披露的共同作者，本次实际作者接收及新接收准备、报告和发布采用均新增0张独立数学票；不转移前驱审票。原 source/freeze 的 pending 留作形成时历史记录，五件旧输入没有回写。

旧独审 evidence 曾将其自身最终读回留给外部交接，本次没有该旧交接，因而不冒记旧代理后续操作。新准备者确实全文接收五件；root 依其既有主稿阅读，当前又全文读完独审正文、接受正文及新接受 evidence，并对大旧 evidence 只核必要资格、决定、范围、来源与保护字段。本次另立的实际最终门重核 60 保护路径与 35 个原来源节点，全部一致。具体各人的 FULL/部分语义读取边界按各自真实记录。

## 3. 接受的有限数学结论

一般有限零场自由边界铁磁 pair 图上，CF5/CF18 给同两条原 current 的
不交组件改根协方差缺陷；CF19–CF21 给协方差矩阵 K 的 PSD 与
R=6H−4K。原完整非负源、原 qF≤w 下，CF6 的概率结论是
原双源平均 law barQ_X 的 E[M³+3Mτ+2J]≤6。
它不推出 K 逐项非负或 (Kw)_k≥0，也不把 R 当作 PSD 后删去费用。

在“正耦合图是森林”的附加假设下，CF7/CF32 对每个 F_k>0 的
原固定根 law Q_k 给 E[M³+3Mτ+2J]≤6H_{3,k}/F_k≤6，允许 q_k=0。
精确整数计数积分包含正偶流、重复标记与完整枝条；没有改变原源或图。
森林裸三阶最优统一常数恰为 6：新上界与 Ising 3.3.9 已有 WPT
固定路径族下界及其真实三次幂一致可积性相结合。
此 sharpness 不转给不同根权的 barQ_X。

K₂,₃ 的全正源、原 qF=w 例子只有一个带严格正原率权的协方差项为负。
它没有证明总和 S_k 为负，也没有反驳一般图固定根裸三阶界 6。
一般图固定根的强费用、较弱费用及裸三阶界 6 仍是 OPEN。

## 4. 原任务与已有工作的边界

DE5 的较早混合源保留三阶恒等式、DE7/DE19 的常数 10、NW2 的
原双源组件 law，以及 RP/HM/DC/OC3 的身份与证明优先权均保留。
WPT 的路径下界、完整审查和真实作者接收仍归 Ising 3.3.9。
接收核查不宣称新全文重审这些祖先证明或穷尽文献新颖性。

即使 qF=w，Pi_0=(4V_X/T_0) barQ_X(k,C) Q_k(D) g_k(C,D)
仍保留第二个原组件、完整 Gram 权和准确归一化。
CDF 不支付原共同实际输出的 p_C²p_D²/p³、逆 Gram、移动 Hessian/score，
不提供原正时间相对四阶预算；原三维临界非高斯共形全标度极限仍 OPEN。
有限森林上界也不能把三维立方晶格替换为森林。



## 5. 自然批次与实际发布约束

本批基线是第60批实际提交 `86277f968950ff11e9c176f0c527d8361fb562a9`，own树 `a8194c6c188f96953a4477eeef19f3f01871ab3d`。前批回执记录 14 个文件、525494 B 在该固定提交下全部 raw 相等。

七件数学包、前批回执、报告/来源/采用核对和三导航共 **14变更=11新文件+3导航替换**；own 从 1016 blobs/19目录/1035 项变为 1027 blobs/19目录/1046 项，1013 个旧非导航 blob 按原 mode/type/SHA 继承。其他13个 unit 以及根与共享文件均保护。执行更新前重新读取最新 main，仅在本 unit 起始树仍等于基线时，以最新父提交作预期值进行非 force 更新；实际提交和固定 raw 成功只在发生后写入单独回执。

一般图固定根的余量总和符号、裸三阶常数6和更弱费用条件仍 OPEN。K₂,₃ 只给负的单项协方差，没有构造总余量或裸三阶反例。原 Pi0 一次 Gram、实际 p⁻³、moving H 和原三维全题仍未支付。
