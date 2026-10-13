# 第六十六批：均匀双枢纽图的完整三阶保留费用与负扇区补偿

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。原三维临界 Ising 非高斯共形全标度极限仍 **OPEN**。

## 1. 本批推进

在零场、自由边界、所有边具有相同有限耦合J>0的K₂,ₙ（n≥2）上，保留全部枢纽和叶点的原非负观察率，证明完整有序三槽CDF矩阵逐项非负；对完整原源qF≤w，每个Fₖ>0固定根的保留三阶费用至多6，因而裸三阶矩也至多6，允许qₖ=0。

这个结果把已证明的固定根三阶上界推进到含回路的均匀双枢纽图族，同时允许所有枢纽和叶点的原观察率。证明支付了完整有序三槽的总收缩：它保留了互异三叶槽的真实负项，再用重复槽的原 raw 平方费用补偿。这里没有把互异扇区假定为逐项非负，也没有删除枢纽观察率。

本批数学作者是 **/root/resume_cdf_reception**。**/root/batch59_adoption_resume** 在冻结后进行了完整非作者、非盲数学独审，实际新增1票；真实作者已阅读并接收该审查。root 的方向与作者侧核对为0票。本次发布整理与采用核对仍由上述审者承担，**不增加第二张数学票**；其其他稿件作者身份已经在原审查中披露，旧CDF/RSC2票不转移。

## 2. 冻结七件与实际接收

七件 **83092 B / 1642 LF** 原字节复制至work。形成时的pending保留为历史记录，由后续真实独审、作者接收和外门闭合。[本批来源](../input/batch66-source.json)绑定七件身份、必要直接前提、三次真实外门和发布路径；[采用核对](../work/review-batch-66.md)为0新数学票。

| 文件 | Bytes | LF |
|---|---:|---:|
| [uniform-two-hub-cubic-six.md](../work/uniform-two-hub-cubic-six.md) | 19030 | 446 |
| [uniform-two-hub-cubic-six-source.json](../work/uniform-two-hub-cubic-six-source.json) | 19308 | 212 |
| [uniform-two-hub-cubic-six-author-freeze.json](../work/uniform-two-hub-cubic-six-author-freeze.json) | 4553 | 110 |
| [review-uniform-two-hub-cubic-six.md](../work/review-uniform-two-hub-cubic-six.md) | 12923 | 241 |
| [review-uniform-two-hub-cubic-six-evidence.json](../work/review-uniform-two-hub-cubic-six-evidence.json) | 10002 | 283 |
| [uniform-two-hub-cubic-six-author-acceptance.md](../work/uniform-two-hub-cubic-six-author-acceptance.md) | 5972 | 93 |
| [uniform-two-hub-cubic-six-author-acceptance-evidence.json](../work/uniform-two-hub-cubic-six-author-acceptance-evidence.json) | 11304 | 257 |

审者最终全文读回审稿241 LF与审证283 LF，随后全文读取外门135 LF，截至2026-10-13 03:17:54 UTC实际交接。作者实际全文读取该审查后，保存并全文读回接收正文93 LF与证据257 LF；作者外门于2026-10-13 03:24:51.057851 UTC形成。本批来源嵌入这些实际外门的完整JSON，同时保留原文件身份；root不是该作者接收的代签者。

## 3. 接受的有限数学结论

在零场、自由边界、所有边有相同有限耦合 \(J>0\) 的 \(K_{2,n}\)、\(n\ge2\)
上，枢纽与叶点的全部原有限非负观察率均保留。完整有序三槽 CDF 矩阵
\(\mathcal K\) 逐项非负。对任意完整原非负源 \(w\) 满足 \(qF\le w\)，
每个 \(F_k>0\) 的原根都有
\[
E_{Q_k}\bigl[M_C^3+3M_C\tau_C+2\operatorname{tr}(AB_C^2)\bigr]\le6.
\]
因此裸三阶矩也至多 6。此处不声称本图族裸常数 6 的最优性。

同时，至少三个叶率为正时，完整互异槽扇区的两枢纽条目为
\(-N S_{\rm dist}<0\)。该严格负号可与全正原率及原适配并存；它排除的是
该扇区单独逐项非负的证明捷径。完整重复槽的精确补偿覆盖它，故它不是
完整 \(\mathcal K\) 或常数 6 的反例，也不否定该扇区作为矩阵的 PSD。

采用的原 current 消项身份、森林界和 RSC2 重复槽平方补偿保留各自旧优先权。
本批新增的是均匀双枢纽图的原分支律、完整协方差分类、精确补偿比及全率结论。

## 4. 数学作用和边界

原完整整数current的单枢纽分支律给出所有删除协方差类型。共同列的保留指标只计一次，不能当作两个独立保留事件。七行分类中，唯一负标量类型是两枢纽根配三个不同叶槽；枢纽自身作为观测槽没有被删去。

避开两个叶点的原raw权恰是余图K₂,ₙ₋₂的原source/vacuum对。采用RSC2的精确平方补偿后，正重复槽系数R与负互异槽大小N满足R/N=4∑ⱼ₌₁ⁿ⁻¹z²ʲ。六项AM–GM及每个有序二叶单项出现n−2次给出全率补偿；重复槽(i,i,j)的系数是一，不能多乘三。最后才使用完整原源和qF≤w，把完整矩阵的逐项非负转成每个Fₖ>0固定根的保留费用界。

结论限于上述均匀双枢纽图族；非均匀耦合、一般有限图完整总收缩、本图族裸常数6的最优性、原Pi₀正时间退出和moving Hessian费用、原三维全题仍OPEN。J=0及至多一个叶点的退化图沿用既有森林结果，不代入正参数比值。

至少三个叶率为正时，完整互异扇区两枢纽条目严格为负；这个事实与完整矩阵非负及常数6相容。它不证明该扇区作为矩阵不是PSD，也不否定原三维目标。原current身份、CDF森林结果与RSC2平方补偿保留各自来源和优先权；本批新增的是这个图族的完整分支分类、精确补偿比与全率聚合。

原问题的全实网格、全实Schwartz测试、固定纯幂规范、唯一非高斯极限、Schwinger/OS/clustering及完整共形协变要求均保留。原一次Gram法的正时间共同输出退出费、moving Hessian和非线性余项仍未支付。

## 5. 形成路径与发布入口

七件原稿中的同目录Markdown链接继续指向七件中的实际文件。形成source内的绝对scratch路径保留原身份，不充当远端链接；新来源给出全部直接前提的发布映射。数学前提的主要入口是已发表的[CDF](../work/original-current-cubic-deletion-and-forest.md)和[RSC2](../work/repeated-slot-deletion-covariance-cubic-six.md)，各自七件均按原Git身份绑定。CDF/RSC2旧作者外门的实际状态已经在原source中注明，本批不递归复制其祖先清单。

本批形成、审查和作者接收三份外门完整嵌入本批来源的external_gates对象，原文件身份与原节点均保留，远端读者可以逐项核对本批七件。AGENTS和[原问题](../input/problem.md)的形成缓存各比既有canonical对象恰多一个末尾LF；新来源明确列出两种身份与字节关系，原缓存和远端旧对象都不修改。原问题的完整目标不变。

## 6. 自然批次与发布约束

本批承接[第65批实际回执](../input/batch65-publication-receipt.json)：提交 **dc98dd436d79db4250335295e63a08022b8cdce5**，14件 **420461 B** 于 **2026-10-13 03:39:22 UTC** 固定raw读回全等。旧checkpoint批次已在 **eeae4e81405a754d0312424f293e7496583c1cb0** 合并，本批保留全部历史恢复材料。

最终14路径=七件+65回执+报告/source/采用核对+三导航，即11新文件和3导航替换。own从 **1071 blobs / 19目录 / 1090项** 变为 **1082 blobs / 19目录 / 1101项**；**1068** 个旧非导航blob及所有原目录路径/type/mode保持，目录SHA可随新增子文件合法变化。其他unit与根共享项全部继承。实际发布由root另行刷新最新main和own起始树，以非force更新提交，并在固定commit实际raw读回后记录回执。本报告不预称未来提交成功。

本批采用核对仅确认既有有限结论、真实来源与发布范围，新增数学票0。原始三维问题 **OPEN**。
