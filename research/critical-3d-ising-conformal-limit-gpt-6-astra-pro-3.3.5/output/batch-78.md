# 第七十八批：原 Gram 删除张量的全阶 HS 初始费用

**Unit：Ising 3.3.5。日期：2026-10-13 UTC。原问题：OPEN。**

本批采用完整新非作者审查并经 root 实际作者接收的 DTH78。
已接受的 PG/PT 全阶删除符号和源网络估计，给出所有初始偶阶删除张量的
Hilbert–Schmidt 矩及两侧分离参数的伸展指数矩。原共享观察下的移动 HS
生成元也得到精确展开；一个非负修正抵消指定的环境三阶张量配对。
初始费用与初始斜率均已量化，统一正时间 HS 控制仍然开放。

## 1. 实际审查、接收与七件原稿

数学共同作者为 `/root` 与 `/root/resume_cdf_reception`，均0独立票。
`/root/batch59_adoption_resume` 未参与 DTH 形成，完成全部 DH1–28 及未编号
有限声明的新非作者、非盲审查，数学、来源、范围必修均0，计1张新完整票。
其既往 BSR76 审者、SLP 等发表整理者及 CEA/CKG/PVU/PLC 作者关系已经披露。
root 实际全文阅读后接受，不代签 CDF 的另一份接收。发表采用新增数学票0，
旧票转移0；本采用整理者与原审者相同也不会因此再增加一票。

七件 **85847 B / 1790 LF** 已按原字节复制：

| 文件 | B | LF |
|---|---:|---:|
| [original-gram-deletion-tensor-hs-hierarchy.md](../work/original-gram-deletion-tensor-hs-hierarchy.md) | 16939 | 463 |
| [original-gram-deletion-tensor-hs-hierarchy-source.json](../work/original-gram-deletion-tensor-hs-hierarchy-source.json) | 17844 | 236 |
| [original-gram-deletion-tensor-hs-hierarchy-author-freeze.json](../work/original-gram-deletion-tensor-hs-hierarchy-author-freeze.json) | 4317 | 124 |
| [review-original-gram-deletion-tensor-hs-hierarchy.md](../work/review-original-gram-deletion-tensor-hs-hierarchy.md) | 15218 | 193 |
| [review-original-gram-deletion-tensor-hs-hierarchy-evidence.json](../work/review-original-gram-deletion-tensor-hs-hierarchy-evidence.json) | 9392 | 235 |
| [original-gram-deletion-tensor-hs-hierarchy-author-acceptance.md](../work/original-gram-deletion-tensor-hs-hierarchy-author-acceptance.md) | 3641 | 68 |
| [original-gram-deletion-tensor-hs-hierarchy-author-acceptance-evidence.json](../work/original-gram-deletion-tensor-hs-hierarchy-author-acceptance-evidence.json) | 18496 | 471 |

实际 root 作者门在06:45:31.778387 UTC保存后全文读回，记录新接收的完整1票。
本次整理者实际FULL接收正文68及作者门159为 `64befa`，接受EV471为 `52bf7d`。
原冻结正文中的 draft-time pending 仍是当时记录，由后来真实形成、审查和接收
事件闭合，不重写旧稿，也不把行政解析冒认为实际阅读全文。

## 2. 全阶初始张量矩与原 Gram 权

范围为原有限零场 free 铁磁图、完整非负源、有限非负率及原适配 qF≤w。
保留整数 source-plus-vacuum current、正偶计数、物理重复根、原一次 Gram
权Π₀及完整原输出。源外正耦合分量的独立因子严格消去后，才使用相关帽ρ_*≤1。
无活跃坐标时原量为0，不人为除以T₀构造归一化记录。

令 D_C^(2r)=(-1)^(r−1)(κ_full,2r−κ_deleted,2r)，T_r(C)=||D_C^(2r)||²_HS。
原初始标记阵 c[a]_{kij}=2f_k E_Qk[B_C(i,j)a_C] 保持同根 Gram 配对。
对 r,m≥1，记 D_n^sc=2^(-n)(-1)^n(sech⁴)^(2n)(0)，则

\[
\frac{\|c[T_r^m]\|_{HS}}{\|P\|_{HS}}\le A_{r,m}
=\frac{2^{1-m}D_{2rm}^{\rm sc}(2r-1)!((2r)!)^{m-1}(m-1)!}{(2rm-1)!}.
\]

设A_{r,0}=1。原一次Gram律给 E_Π[T_r(C)^m T_s(D)^ℓ]≤A_{r,m}A_{s,ℓ}。
证明保留 L 上两个有序 Leibniz 因子与 H 上两个无序导数块的计数差异，
并用带标签块的可恢复性避免重复计数。物理坐标重合不等于导数标签合并。
r=1 恰好恢复旧 PT 纯τ层级；PG 的全阶符号和网络估计作为明确旧前提采用。

令 k_r=2r+1，0<a<π/2，B_r(a)=(2r)!(4r)^(4r)/(2^(2r+1)a^(4r))，
K(a)=2sec⁴(a)，x=eαB_r(a)^(1/k_r)<1。
两次 Hölder 分别作用于非负标记测度及 HS 索引和，随后给出
||c[exp(αT_r^(1/k_r))]||/||P||≤1+K(a)x/(1−x)。
两侧可各选自己的阶数、半径和非负参数，通过同一原 Gram 范数配对获得联合
伸展指数矩；不假设 Gram 加权后的组件独立，零参数对应精确因子1。
这些都是零场初始费用，不是移动张量的正时间估计。

## 3. 原移动 HS 生成元、修正与未付项

沿原共享输出 O_t=t s+B_t^raw，令Δ_C=C−C_C，J_C=||Δ_C||²_HS，
Ξ_C=∇Δ_C，d_C=μ−μ_C，S=d_C+d_D，K=R_C²R_D²。
原漂移 V=LK/K=−m+3Y−2|d_C−d_D|² 和 ∇logK=−2S 保持不变。
非交换迹恒等式〈Δ,C²−C_C²〉=tr[(C+C_C)Δ²]≥0无需Δ半正定。

加入 E_C=d_CᵀC_Cd_C≥0 后，精确生成元抵消指定的混合第三张量 HS 配对。
两侧剩余的方向三阶项有6√2ρ_*^(3/2)Y^(3/2)上界；指定两项矩阵/score
项有8ρ_*²Y上界。这不支付另外的导数传输项或正||Ξ_C||²生产。
BSR对角式仅给 t<1/(4ρ_*) 时

\[
\mathcal H_d(t)\le E_{\Pi_0}E[K_t\!\sum_{E=C,D}(J_E+E_E)]
\le\left(1+\frac{\rho_*t}{1-4\rho_*t}\right)\mathcal H_d(t).
\]

初始时 d=Ξ=0，故 H_d'(0)≤0；旧 PT 47/28费用给
0≤−H_d'(0)≤150+4ρ_*H_d(0)≤262。新四阶删除张量层级给
(d/dt)|₀ E_ΠE[K_t(||Ξ_C||²+||Ξ_D||²)]≤8032。
相对费用 H_d/Ubar 的初始导数仍含未定号的原Π质量/τ协方差。
初始负斜率、全阶初始矩及每个有限模型的连续性并不给统一正时间窗口。

## 4. 来源、映射和读取边界

[本批来源](../input/batch78-source.json)绑定七件、三个真实外门的必要原字段、
17直接对象与7原始JSON节点，并提供发表路径映射。原 scratch 绝对地址和
历史状态逐字保留；这些旧地址不自动成为发表目录中的可用链接。
[PG](../work/original-gram-all-component-moments.md)、[PT](../work/original-gram-mass-trace-moments.md)、
[RP](../work/root-pair-posterior-budget.md)、[DC](../work/gram-deletion-covariance-fee.md)、
[SLP](../work/original-gram-stopped-likelihood-budget.md)、[AC](../work/actual-pair-score-contraction-v2.md)
与[BSR](../work/original-gram-bridge-score-reduction.md)保持已接受的精确有限前提。
本批不声称重新审完所有祖先或独立建立外部高阶CJN定理；旧票和旧优先权不转移。
RP/DC及AGENTS/problem的本地来源缓存比不可变发表版本恰多一个末尾LF，
source同时记录实际两侧身份；没有修改缓存或规范发表版本。

## 5. 精确发布范围和真实前批回执

[第77批真实回执](../input/batch77-publication-receipt.json)确认提交
777802f97a72db4797167be3f21207cf48d0ee3b，14件439893 B在07:16:39 UTC固定raw全等。
本批严格14路径=7件原包+前批回执+report/source/[零票采用](../work/review-batch-78.md)+3导航；
11新文件，仅ENTRY.md、README.md、input/README.md三个既有文件修改。
1203 blobs/19目录/1222项变为1214 blobs/19目录/1233项，1200旧非导航继承。
其他unit、共享根项和并发main更新由root在实际非force提交时核对保留；
这里不预签第78批CAS或固定commit raw成功。采用新增数学票0。

原平均正时间 HS 与高阶生产控制、未衰减恢复和非线性预算、无限组件与完整
观察的极限，以及原三维非高斯共形全标度极限仍OPEN；完整题面见[problem](../input/problem.md)。
