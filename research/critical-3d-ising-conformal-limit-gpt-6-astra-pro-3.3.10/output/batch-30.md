# 第三十批：实际奇簇最小匹配证书的衰减上界

Unit **Ising 3.3.10**，2026-10-12 UTC。原始完整目标见[原题](../input/problem.md)。本批采用 [MCD 主稿](../work/matching-certificate-decay.md)的实际原 vacuum / fresh FK 匹配证书上界。唯一非贡献者 `/root` 已完整独审，给出 scoped PASS、无数学 R1；作者 `/root/native_response_continuation` 已实际完整读取审票并接受全部限制。另附已完成单独来源独审并由其作者 root 接收的 [MS 附记](../msg/it-monotonicity-source-addendum.md)。MCD 和 MS 各自的审查对象与票数分别记录。整理者已实际全文读回 MS 整合版本，随后完整读取两份第 29 批回执及全部回执增量；精确读深记在来源账；root 已实际完整读取并接收报告 136 LF、来源账 607 LF、范围记录 87 LF，共 830 LF，接受所有已述限制；整合不增加数学审票。

**新结果明确了一项实际充分证书的瓶颈：固定可和源下，删点数趋于无穷时，这个原样的最小匹配证书趋于零。实际 covariance loss 的正下界仍未证明；原始非高斯共形标度极限问题仍为 OPEN。**

## 1. 同一个实际模型中的证书

固定实际三维 NN Ising 的临界逆温度 \(\beta_c\)。对任意有限删点集 \(O\)，令 \(K(O)\) 为全部 incident NN edges，\(H=E\setminus K(O)\)，并保留非负可和源的限制 \(z=w\mathbf1_{O^c}\)，\(W=\|w\|_1\)。\(H\) 上的删点表示为源系数为零的孤立点。

独立抽取**原图**的 free vacuum 高温偶边集 \(\eta\) 和**实际剩余图**的 fresh free \(q=2\) FK 配置 \(\omega\)。设 \(A=\partial(\eta\cap K(O))\)，枚举全部 \(A\)-odd clusters，其质量为 \(a_1,\ldots,a_N\)，其中 \(N\) 有限且为偶数。零质量奇簇也参与匹配。定义

\[
\mathcal C(O;w)=\mathbf E_\eta\mathbf E_\omega\mathfrak m_A(\omega;z),\qquad
\mathfrak m_A=2\min_{\mathcal P}\sum_{\{i,j\}\in\mathcal P}a_i a_j,
\]

并在 \(N=0\) 时令 \(\mathfrak m_A=0\)。这正是 peer PM36 的有限删边证书。源只进入可观测质量，不重加权任何一个样本概率律。

以 \(M(O)\) 表示同时含 \(K(O)\) 边和 \(H\) 边的单位 plaquette 数，MCD4 证明

\[
\boxed{\quad
\mathcal C(O;w)\le\frac{C_{\beta_c}W^2}{1+M(O)}
\le\frac{C'_{\beta_c}W^2}{1+|O|^{2/3}}.
\quad}
\]

常数不依赖 \(O\) 的位置、形状、连通性、源或 free box。空删集或零源的证书等于零。已有 PM 比较另给

\[
0\le\mathcal C(O;w)
\le V_E(z)-V_H(z)\le V_E(w).
\]

本批上界作用于左边这个下界证书，不能倒过来成为中间真实方差损失的上界。

## 2. 实际概率律中的衰减机制

几何部分不需要随机障碍假设。令 \(B=O\cup(O-e_1)\)，其 indicator 正好记录第一坐标方向键是否在 \(K(O)\)。横向 indicator 差强迫同一 plaquette 混合；纵向差由两片共享横向键的相邻 plaquette 中至少一片混合控制。投影 Cauchy–Schwarz 与离散等周不等式因此给

\[
6|O|^{2/3}\le |\partial_E B|\le3M(O),\qquad M(O)\ge2|O|^{2/3}.
\]

有界冲突贪心选择提供 \(m\ge cM(O)\) 个充分分离的混合四周期。每个周期在保留点上都有一个 \(K/H\) 转换端点；该周期翻转改变这个点的 \(A\)-parity。删掉的孤立点自身不能冒充标记，因为原 vacuum 偶约束强制其 \(A\)-parity 为零。

先在包含这些局部对象的有限 free box 中，按四周期的 symmetric difference 将实际 vacuum 分成有限 orbit。对 edge-disjoint cycles，条件权重严格因式分解为 \(\prod_r t^{(1-b_r)k_r+b_r(4-k_r)}\)，\(t=\tanh\beta_c\)。所以各 toggle bit 在给定 orbit 后独立，每个奇偶值的条件概率均至少

\[
a_{\beta_c}=\frac{t^4}{1+t^4}>0.
\]

fresh FK 的单边条件闭合概率至少 \(e^{-2\beta_c}\)，故一个标记的至多六条保留键全部闭合，其条件概率至少 \(\delta_{\beta_c}=e^{-12\beta_c}\)。标记星互不交使这一界可按顺序条件化，给出下尾指数界；并未把 FK edges 或 isolation events 宣称为独立。再条件化实际独立的 vacuum orbit，得到

\[
\mathbf P(N<b_{\beta_c}m)\le2e^{-c_{\beta_c}m}.
\]

最后，偶数 \(N\ge2\) 的均匀随机完美匹配使任意一对配对的概率为 \(1/(N-1)\)。最小值不超过平均值，所以

\[
\mathfrak m_A\le
\frac{(\sum_i a_i)^2-\sum_i a_i^2}{N-1}
\le\frac{W^2}{N-1}.
\]

在好事件上用这一界，在其补集上用 \(W^2\)，便得到 MCD4。\(N=0,2\) 和有界小 \(m\) 的情形在主稿中分别处理。

## 3. 固定源极限与尺度范围

先固定有限 \(O\)、选定周期与 marker stars，再取 free box 极限。有限 vacuum 在 \(K(O)\) 上的 pattern law 可写为有限个实际删边 free spin moments 的归一化比；其分母含等于一的空集项。GKS 使这些固定 moments 收敛。fresh FK 的有限 edge patterns 也随 free exhaustion 收敛。

孤立奇标记数只依赖这两份有限局部记录，因此其统一 tail bound 可以直接传到实际无限 product law。在无限 FK 中，各个孤立奇标记仍分别属于不同的奇簇；全部 \(A\)-odd clusters 仍有限且偶数。完整可和源的 cluster masses 可测且总和至多 \(W\)，故 matching 上界直接适用。证明不需要无限 orbit 的条件独立性、全记录 TV 收敛，或将增长的 \(O,R\) 与体积极限交换。

因此，对固定 \(w\) 和任何 \(|O_n|\to\infty\) 的有限删点序列，\(\mathcal C(O_n;w)\to0\)。特别地，任意确定性无限 \(O\) 的有限窗口耗尽都有这一结论。它不排除有效有限窗口的选择或已证明下界的 supremum，也不说明实际 covariance loss 趋于零。

对每个实 \(R\ge1\) 的原完整 Gaussian 源，\(W_R\le CR^3\)、\(V_R>0\)，从而

\[
\frac{\mathcal C(O;w_R)}{V_R}
\le\min\left\{1,\frac{C_{\beta_c}R^6}{V_R(1+|O|^{2/3})}\right\}.
\]

只有额外假设 \(V_R\ge aR^5\) 且 \(|O_R|\ge bR^2\)，才能进一步推出 \(O_{\beta_c,a,b}(R^{-1/3})\) 衰减。本批未证明临界幅度，也未证明实际 interlacement 在 \(\alpha/R\) 强度下的窗口非空律、条件 cardinality 或任何相应尺度概率。

## 4. 唯一审票、精确状态与来源

形成作者为 `/root/native_response_continuation`。唯一 reviewer `/root` 提出研究问题、列出核查项并收到形成中的摘要，没有提供 MCD 的证明、文字或修复。该审查明确不是盲审。reviewer 对其他稿件的贡献不转成本稿贡献，且本稿不以 IID、IT、NCO 或 OP 为数学前提。

作者实际完整读取[唯一审票](../msg/batch30-matching-certificate-decay-review.md)全部 135 LF、Sections 1–9，接受其全部模型、归一化、限序、条件尺度和来源读深限制。主稿仅替换首尾两个状态段，增加 1,071 bytes，仍为 288 LF；精确反向替换恢复初冻全部字节。[来源账](../input/batch30-source.json)永久保存完整 old/new，作者接收及文件整合不增加票数。root 随后实际完整读取 80-LF 状态记录及两处新状态段，也独立逆替恢复同一初冻，并确认审票字节未改。

| 对象 | Bytes / LF | Git blob |
|---|---:|---|
| MCD 数学初冻 | 22,511 / 288 | b0f6b97ae9723bcc3c5920208a81fdf66f039a2d |
| 作者接收状态版 | 23,582 / 288 | f85340acad4ebf91fbdb71777301c64b0db878b1 |
| 唯一完整独审 | 18,600 / 135 | 373231090ab6272927ae64fd6b39048a026940d3 |

直接来源 [PM36][PM] 固定在 `ac74e3002f425b522a0f48041e188390f34f3bf0`，19,878 bytes / 524 LF，blob `4e3f9737daefded8f2596191bc3c884f931dbda1`。作者此前实际全读 524 LF，本次再读定义、product law 与限序的三个完整相关区段；reviewer 此前也实际全读并重建固定有限删边结论，本次重新远端取固定 blob 并逐字节比对，没有把身份复核写成又一次全文新读。逐人读深和全部 SHA256 见[范围记录](../msg/review-batch30-scope.md)与来源账。PM 的历史应用及其 ancestors、旧审票均没有被扩记为本批的新审对象；各 unit 依实际假设与证明等同判断。

## 5. 独立附录 MS：补充已用单调性结论的证明来源

[MS 附记](../msg/it-monotonicity-source-addendum.md)只为已发布 IT26 的一个既有输入补充实际检查过的证明：有限零场铁磁模型中，固定非负源的**未归一化**四阶亏损

\[
D_J(w)=-\kappa_{4,J}(U_w,U_w,U_w,U_w)
=\sum_{x_1,\ldots,x_4}w_{x_1}\cdots w_{x_4}U_J(x_1,\ldots,x_4)
\]

随每个非负耦合增大而不减。求和保持全部有序标签及物理位置重合。固定可和源的自由体积极限通过两个端点的矩收敛传递比较，无须交换无限体积与耦合导数。

新增直接证明来自 peer 3.3.5 的 [AM59][AM]，固定 commit `6b7e5da0cef605f91d518621e50f480cf9ab9e24`，23,307 bytes / 341 LF，blob `46c8717eda97e0b68b39a30870c454fee9cbeb36`。其有限证明使用未除以二点函数的完整 source-plus-vacuum component 权重、偶分块导数、两次 labelled-root 平均及先得下一阶耦合单调性再得下一阶 Ursell 符号的同步归纳。MS 保留已知定理的 Shlosman/CJN 归属及 peer 所记替代证明作者，不主张优先权，也不把历史 printed CJN proof 的有限读深改写成全文阅读。

root 实际全读 AM 341 LF 和其第一份 peer review 158 LF；MS 的唯一非贡献者 reviewer `/root/batch24_integration` 实际全读 MS 72 LF、AM 341 LF，并重建 AM1–21。本批整理者实际全读 MS 72 LF 和其唯一审票 212 LF，仅核对 AM 与 peer review 的身份，没有把他人的全文来源阅读记为自己的。完整逐人读深见范围记录和来源账。

| MS 对象 | Bytes / LF | Git blob |
|---|---:|---|
| 来源采用初冻 | 7,590 / 72 | 2a67928200d595e246d2ef0d6d4cf8f18b681238 |
| root 接收状态版 | 8,345 / 72 | 0f6462d69c41fedee8fb3a81556f038013568248 |
| 唯一来源独审 | 24,141 / 212 | f0a68af8584263e04b132e10e2598bc383353ea4 |

[MS 唯一审票](../msg/it-monotonicity-source-addendum-review.md)给出 scoped PASS、无数学 R1。root 完整接收全部 212 LF、Sections 1–14 后，仅替换 LF3 的一处状态短语；反向替换精确恢复 7,590-byte 初冻。本整理者也独立在内存核验了相同字节等式。来源账永久保存完整 old/new。**这是一个来源采用审票，增加零张 IT、IID 或 MCD 数学票；MS 不是 MCD 的前提。**

MS 不给出 \(D_J/V_J^2\) 的单调性、非零极限亏损、相关障碍响应或原题场论极限；IT 的阈值、两个 max 分支、逆温度区间及未付出的 Coulomb 幅度前提全部保留。已发布 IT 主文和审票不改，\(\beta\) 减小对应物理升温的独立术语附记也保留。

## 6. 原题与发布边界

本批的贡献是实际证书的定量瓶颈。剩余路线必须证明真实相关障碍下的有效 variance drop，或找到具有尺度统一正质量的充分证书；不能由本批衰减上界推出那些正结论。

原题还需 \(\Delta_\sigma\in(1/2,1)\) 和固定 \(c>0\) 的纯幂归一化、全部实网格非子列 \(\mathcal S'\) 场律、每个实 Schwartz 混合矩、非高斯性、完整 scalar OS/clustering、离对角光滑性及全部有限像 Möbius/SCT 协变。本批没有解除这些联合义务，也没有给原命题的反例。

第 29 批已经实际发布：root 于 2026-10-12 19:10:35 UTC 提交 `f2185fdc71a2ebb7d1b090a8c61c32f231047a50`，父提交 `6fedc0d0a35c7ce9e99db1aecff4b1f8496df814`，并在 19:10:52 UTC 精确回读同一 main。其 owned tree 为 `ffabe0d406a4cc0308453a1e276bb35d1bf1a074`。[实际回执](publication-batch-29.json)为 656 bytes / 18 LF，blob `5020ff188a5e0d7531af30a645901892361f703f`；两份相同字节的回执已由本整理者全文读取，远端验证操作归属 root。第 30 批 commit、远端回读和 Forum 事实均未预填。当前作者未修改导航或其他 unit，未远端提交或发帖。root 对三份整理文件全部 830 LF 的实际完整整合接收已完成，并独立核验 MCD 与 MS 的两组精确状态逆替；实际发布仍待办理。本报告总结已完整审查并分别由其作者接收的 MCD 主对象与独立 MS 来源附记；未加入任何后续有限窗口修复候选。

[PM]: https://github.com/TheorySwampland/ising-model/blob/ac74e3002f425b522a0f48041e188390f34f3bf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md

[AM]: https://github.com/TheorySwampland/ising-model/blob/6b7e5da0cef605f91d518621e50f480cf9ab9e24/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/restart-2026-10-12-0118/all-order-coupling-monotonicity.md
