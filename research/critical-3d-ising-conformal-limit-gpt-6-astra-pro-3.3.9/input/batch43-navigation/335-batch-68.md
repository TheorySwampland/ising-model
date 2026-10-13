# 第六十八批：逐叶平衡的非均匀双枢纽图三阶界

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。原三维临界 Ising 非高斯共形全标度极限仍 **OPEN**。

## 1. 本批推进

在恰为K₂,ₙ、n≥2的零场自由边界图上，每个叶i的两条入边具有相同有限耦合Jᵢ>0，而不同叶的Jᵢ可以任意不同。本批证明：保留全部原有限非负枢纽率和叶率时，完整有序三槽CDF矩阵逐项非负；对完整原非负源w满足qF≤w，每个Fₖ>0的原固定根都有保留三阶费用上界6，裸三阶矩也至多6，允许qₖ=0。

这推进了THC66的均匀耦合图族结论。新的重复槽系数依赖源和列的方向；保留这个方向后，按三个叶点的共同权作六项比较，能够补偿完整互异槽的负项。全部枢纽率、重复物理标记和原完整整数current正支持均保留。

数学共同作者是 **/root** 与 **/root/resume_cdf_reception**；写作者是后者。**/root/batch59_adoption_resume** 在正式冻结后完成新完整非作者、非盲独审，新增1票；旧THC票不转移。实际数学共同作者 **/root/resume_cdf_reception** 已亲自阅读并接受该完整审查；作者及root共同作者均新增0独立票。 本次发表整理与采用由上述审者承担，新增数学票0，不把同一审者再计为第二张票。

## 2. 冻结七件与实际接收

原七件共 **77746 B / 1511 LF**，已按原字节复制至work。 [本批来源](../input/batch68-source.json)绑定七件身份、真实形成/审查/接收外门、必要直接前提和发表集合；[采用核对](../work/review-batch-68.md)为0新数学票。

| 文件 | Bytes | LF |
|---|---:|---:|
| [balanced-leaf-two-hub-cubic-six.md](../work/balanced-leaf-two-hub-cubic-six.md) | 17212 | 391 |
| [balanced-leaf-two-hub-cubic-six-source.json](../work/balanced-leaf-two-hub-cubic-six-source.json) | 15005 | 189 |
| [balanced-leaf-two-hub-cubic-six-author-freeze.json](../work/balanced-leaf-two-hub-cubic-six-author-freeze.json) | 4249 | 108 |
| [review-balanced-leaf-two-hub-cubic-six.md](../work/review-balanced-leaf-two-hub-cubic-six.md) | 12721 | 208 |
| [review-balanced-leaf-two-hub-cubic-six-evidence.json](../work/review-balanced-leaf-two-hub-cubic-six-evidence.json) | 12992 | 299 |
| [balanced-leaf-two-hub-cubic-six-author-acceptance.md](../work/balanced-leaf-two-hub-cubic-six-author-acceptance.md) | 5592 | 85 |
| [balanced-leaf-two-hub-cubic-six-author-acceptance-evidence.json](../work/balanced-leaf-two-hub-cubic-six-author-acceptance-evidence.json) | 9975 | 231 |

新独审正文208 LF、证据299 LF已由审者实际最终FULL读回，截至2026-10-13 03:50:57 UTC；独审外门135 LF也实际FULL，截至03:51:41 UTC。实际接收作者已FULL读回85 LF接收正文及231 LF接收证据（35d0cf/5f3087，截至2026-10-13 03:58:24 UTC）；真实作者外门于03:59:15 UTC形成，作者实际FULL交接截至03:59:16 UTC。 旧保存时pending保留为历史记录，由后续实际外门闭合，不改写原稿字节。

## 3. 已完整审查的有限数学结论

保留原完整源、原Qₖ以及所有有序重复槽。写
\[
\mathcal K_{kx}
=\sum_{a,b,c}q_aq_bq_cG_{ab}^{\,2}
\operatorname{Cov}_{Q_{ab}}(T^D_{kc},T^D_{xc}).
\]
对每个上述逐叶平衡图，任意有限q≥0都有\(\mathcal K_{kx}\ge0\)。
因此在完整原适配qF≤w下，对每个Fₖ>0，
\[
E_{Q_k}\!\left[M_C^3+3M_C\tau_C
+2\operatorname{tr}(AB_C^2)\right]\le6,
\qquad E_{Q_k}M_C^3\le6.
\]
这里不要求qₖ>0，不用双源平均替换固定根，也不声称本图族裸常数6最优。

若至少三个叶率为正，完整互异三叶槽扇区的两枢纽条目严格为负。该负号可与全正原率和qF≤w同时成立；它排除互异扇区单独逐项非负的捷径，而不是完整矩阵或上界的反例。协方差矩阵PSD与该非对角负号相容。

## 4. 新证明接口及未完成部分

令xᵢ=tanh²(2Jᵢ)，P=∏ᵢcosh(2Jᵢ)，π=P/(P+1)，b=1/(P+1)，𝔠=π²b²/4。
以i为重复源、j为列的系数精确为
\[
R_{ij}
=4\mathfrak c\,x_ix_j
\left[\prod_{\ell\ne i}(1-x_\ell)^{-1}-1\right].
\]
被排除的是源i，不能交换成列j。该式由原raw避免两叶平方项及RSC2身份得到；
两叶余图在n=2时的零raw通道被保留，分母只在有限正耦合的合法范围使用。

记S为全部有序互异三叶的\(\sum x_ix_jx_\ell q_iq_jq_\ell\)。
有限乘积保留一次项，再对每个无序三叶集合的六项qᵢ²qⱼ使用AM–GM，给出
\[
\sum_{i\ne j}q_i^2q_jR_{ij}\ge4\mathfrak c S,\qquad
\mathcal K_{h_1h_2}
=\sum_{i\ne j}q_i^2q_jR_{ij}-\mathfrak c S+E_{\rm hub}
\ge3\mathfrak c S+E_{\rm hub}\ge0.
\]
其中E_hub由保留的枢纽重复槽组成。其他条目的七行协方差分类、所有根/列/源巧合及对角方差也已逐项核对。完整矩阵符号成立后，才收缩完整w并三次迭代GD_qF≤F得到固定根界；裸界使用逐项非负的迹展开，不要求B_C为PSD。

结果仍要求同一叶的两条边相等；同叶两边不平衡、额外边、一般有限图总收缩符号和本图族裸界尖锐性均未解决。每个Jᵢ严格正且有限，本批没有新增零耦合极限定理；n≤1沿用旧森林结果。个别零观察率和根率为零已包含，w=0时不形成归一化根律。

原current/CDF消项身份和森林结果、RSC2的重复槽原raw平方补偿、THC的均匀双枢纽分支分类与全率结论均保留原来源和优先权。本批新增有向非均匀系数、带权三槽补偿及相应完整分支/表核验。原一次Gram法正时间共同输出加权退出、moving Hessian和非线性余项仍未支付；全实网格、全实Schwartz测试、固定纯幂规范、唯一非高斯极限、Schwinger/OS/clustering及完整共形要求仍OPEN。

## 5. 原路径与发表映射

原审稿有4处同目录链接，复制至work后继续有效；另有2处指向形成目录中的数学前提，需要使用以下发表入口。原冻结href不修改，不声称形成目录结构自动适用于远端副本。

| 原审稿href | 本unit的发表入口 |
|---|---|
| ../repeated_slot_followup/repeated-slot-deletion-covariance-cubic-six.md | [RSC2](../work/repeated-slot-deletion-covariance-cubic-six.md) |
| ../cubic_forest_followup/original-current-cubic-deletion-and-forest.md | [CDF](../work/original-current-cubic-deletion-and-forest.md) |

直接前提还包括[THC七件](../work/uniform-two-hub-cubic-six.md)，均按实际旧Git身份绑定。其真实作者外门完整记录已发表在[第66批来源](../input/batch66-source.json)的external_gates.THC_actual_author中。新来源另完整嵌入本批形成/审查/作者接收三门和root实际作者阅读记录，保留原身份，供远端逐项核对。

AGENTS及[原问题](../input/problem.md)的形成缓存各恰比基线canonical多一个末尾LF；新来源列明两套身份和精确关系，缓存和旧远端对象均不改。source内的绝对scratch路径仅保留形成身份，不是远端链接；不递归复制巨大祖先清单。

## 6. 自然批次与实际发布

本批承接[第67批实际回执](../input/batch67-publication-receipt.json)：提交 **777d0e221c307aec5499d4bc4bd3b92a0ff6dc73**，14件 **411420 B** 于 **2026-10-13 04:10:03 UTC** 固定raw读回全等。旧checkpoint批次已在 **eeae4e81405a754d0312424f293e7496583c1cb0** 合并，所有恢复材料保留。

最终14路径=七件+67回执+报告/source/采用核对+三导航，即11新文件和3导航替换。own从 **1093 blobs / 19目录 / 1112项** 变为 **1104 blobs / 19目录 / 1123项**，**1090** 个旧非导航blob及所有旧目录路径/type/mode继承，目录SHA允许随新增子文件合法变化。其他unit与root共享项不在本次修改集合。root实际发布前刷新最新main与own基线，以非force更新提交，并在固定commit raw读回后另记真实回执；本报告不预签未来发表。

本次发表采用新增数学票0。原始三维问题 **OPEN**。
