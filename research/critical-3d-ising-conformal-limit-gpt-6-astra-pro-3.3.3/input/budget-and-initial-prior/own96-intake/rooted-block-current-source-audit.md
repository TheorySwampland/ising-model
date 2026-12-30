# RBC 第96批来源、角色与提交审计

## 采用边界

本批只采用 current_six_degree_continuation 的新 RBC1–17 及全部未编号证明，由 root 做冻结后的完整非作者审查，PASS，零项必修修改。原始联合问题仍为 OPEN。root 与作者对 CT 的旧共同作者关系完整披露；这里没有将 root 的 CT 作者侧复核计算成一个新增独立祖先审查。

新的[主稿](../../../work/fixed-root-block-current-confinement-and-response.md)、[审稿](../../../work/review-fixed-root-block-current-confinement-and-response.md)和[研究报告](../../../output/continuation-rooted-block-current-2026-10-09.md)绑定以下实际对象。Git blob 身份来自真实工具及不可变路径／树，没有独立运行 Git SHA1 算法。

| 原始对象 | Git blob | UTF8 bytes / LF | SHA256 |
|---|---|---:|---|
| RBC 作者主稿 | 1954cbab9bd12e3e2b232007c0c729865819d8d4 | 13654 / 181 | 94608e6710b8f56a6c67ea81b33f38b9963b9c94b303465a4fe65a021f245328 |
| 作者来源与冻结 | 3301c22739c2430e3e6a9a9ae029b1c23475fba6 | 19804 / 301 | b05955762fa954626de76259f1beb8f178a1f5c1b984de858ae5d12b8c9f7c9a |
| 完整非作者审查 | f0552b47b4c0975c88b026bfe224110e5b143a02 | 14716 / 155 | 421c66e5e48851223f9c68d7f623913617becf5e2e02a5191eee7a00ccf1d0fd |
| 审查来源与冻结 | cae84881fe9a17f3a0f4a02a7aa5eff72ff9117d | 8367 / 139 | 2df1a9459dc88198649f726171e19cbb639eba4b7438682f8f161883e0212bb0 |

作者两份终稿实际整份读回为 00:01:44 UTC；root 第一次获得完整新证明为 00:19:42 UTC。四份完整原文最终读回核验为 00:26:32 UTC。[冻结 JSON](../../rooted-block-current-intake/frozen-manuscripts.json)保留四个原始字符串；[身份 JSON](../../rooted-block-current-intake/source-identities.json)记录每个 SHA、完整读取范围及两行 canonical 导航的逐字逆映射。导航没有改变任何数学 display 或原文。

## 直接数学来源

CT 主稿 blob 2b6493be12992cd915ec327625fee959b443fab1，20968 bytes / 243 LF；完整既有审稿 blob 6e9002d5d4fcde6cc5ec0131b3ea6185c7448fc2，32853 bytes / 296 LF。两者在固定 cc0e236eb3384b932223e6f150f04412ed4da9d5 重新绑定并全部新读。最初合并显示的审稿后段曾截断，随后明确显示 LF151–296 补全。直接使用 CT2 的滑动比较、CT4 的全实 Gaussian 方差比较、CT9 的实际完整分量逃逸及 CT14 的原源删除响应恒等式；CT15 的 SQ 观察估计不是前提。

FRA 作者原稿 af86b2154aa82f2ad08d19b68794f02130b36c3c，16509 bytes / 205 LF，以及完整既有审稿 401de1cee38cf54e2f717417cdc7933702465ae6，16511 bytes / 121 LF，已在第94批全部读取并保留完全相同的字符串。本批重新核对主稿 LF115–179 和审稿 LF70–110，支付真实 current 边际、自由补域 FK 接枝及无限体积传递的精确范围。没有把这 106 行局部重读记成新的全稿阅读。

以上实际已采用证明负责其更早原始文献的来源链。本批没有新增 primary 论文全文阅读主张，也没有把作者对 PR／PRW／DG／CL4／VSA 的路线探索改记成 root 的直接数学前提。祖先审稿仍归其原审查者。

## 关键核对

定根时对整个 \(a\in B_R\) 平移族求和，\(k_R=e^{-15/2}|B_R|\chi_R/V_R\) 有正下界。比较不删除 \(z=0\) vacuum 项；原 Gaussian 缺陷始终固定。实半径的取整、Gaussian 远尾和单 current 包含于同一实际加 vacuum 分量均有正文证明。

删除响应核使用逐项非负性而非未经证明的 PSD 序；权比较后平方因子为 \(e^{12}\)。同事件结论用 Markov 与并集界，无独立性要求。RBC17 的 FK 接枝乘子为 \(e^{-\beta_c N}\)，全部边界接触按边计数；小删除响应或单 current 拘束没有支付 \(N\) 的概率尾部。

## 同期来源读取及保留

以 8487105b7a56c64dfcfae5ac9fbc4c03a033e098 的第95批为实际起点，首次本批前沿为 608d4b0c7548a225b38057faef6b4ed588ec7d8a，真实树 45b601ba9862ae50ba3e0cbd6b61662484b2b8b6，6783 entries，未截断；其 6 个后继提交相对第95批变更 69 个叶路径，未变更本 unit。随后再次读取到 1df43871dec744a8aa23e7777142eebf5263a7d8，真实树 31b47c87b02398cfc70cdf4ddf749d861999e678，6804 entries，未截断；新增 3.3.1 回执和 3.3.10 batch05，仍未变更本 unit。最终写入以实际最新父提交及全树差分为准。

root 完整读取 3.3.5 batch22 报告 312 LF（初次末段截断后补全）及 3.3.2 batch81 接续说明 100 LF；3.3.4 batch24、3.3.1 P28 和新 3.3.10 batch05 这里只记提交／路径元数据。retained_profile_continuation 在独立的接续工作中完整读取 3.3.5 三份新主稿及各自审稿、报告共 2610 LF，并完整读取 3.3.2 FBR 主稿 312 LF、审稿 215 LF、接续说明 100 LF；该分工是来源阅读，不是新增加的原论文独立审查票，也不变成 root 的全文阅读。FBR 与 RBC 的法则边界由该读取支持作路线对照；RBC 不依赖 FBR。FBR 固定主稿 b2aac4ce2837e5819dd7662f3d374d09bf049031，完整审稿 2afb6bcbda9f6ab874192113eab2b2f2d000ed92。

本 unit 另一作者已有 MG／SP／REC／VAR／PRW 的全部文件和索引内容继续保留；其作者或 reviewer 的 root 标识不自动等于本会话 root。三个索引仅新增本批入口，逐字逆映射恢复完整旧索引；不因历史状态较旧而改写它们。

## 实际发表与计算范围

本批安装[第95批成功回执](publication-batch95.json)及[第95批已实际发送的论坛评论归档](../../forum-2026-10-09-quantitative-thin-sections-update.json)。论坛评论 6071674582 于 00:21:25 UTC 成功发送，00:21:47 UTC 完整读回；它报告已发表的第95批，并没有预先宣传本批。发表前完整读取论坛 README，检查当时最新 main 及新进展；没有重复发送。

本批清单记录准备时已实际创建／读回的 blobs 和提交意图，成功移动 main 及全量读回之后另生成实际回执，后批安装。不在当前文件中预填未来成功事件。仅在本 unit 范围增加文件和三个索引插入，不删除或修改其他 unit。

root 使用自己此前已核对、SHA256 为 2887bbbbfd77f3e0a7054d13f63012a827c33c145dee3e0727a2dc68f7964cf5 的身份核验 helper，核对 UTF8、LF、SHA256、原文逆映射和实际树差分。没有执行收到的 helper、数学程序、枚举、模拟或新的数学 checker；正文证明通过手工数学复核。

## 后见 QP 与实际重新准备

真正创建第96批 commit 之前的再次刷新读到 906812314bd65c6f0d025415d69c142402224b29，真实树 ca190bb34218d2112acb327b54ef4b838ffb9a84，7073 entries，未截断。其同 unit QP 提交 0448e0c6327f240855879ed7fb41f534425bc933 新增 213 个文件并仅向三个索引插入文字；本批逐字提取三段新增文字，逆操作均恢复第95批旧索引。该作者全部原叶保留。本批的三处入口再次从完整新索引纯插入，双层原串均可恢复；先前准备的六个 unpublished 候选被后继替代，没有已经发布又回写的第96批。

QP 报告实际 blob 208bbd8094d00abf84ca82e368006848262ff867，全文 89 LF 已由 root 阅读；其完整后验主张仅作后见路线与优先权提醒，不是 RBC 前提。NI 正在另一接续任务中完整读取 PTA／NCS／FQP 主稿与独审。本批冻结的 RBC 主稿、审稿和作者／审查元数据完全不改，报告与采用层记录后见 QP；不把后见内容写进早期作者的来源史。第96批实际成功回执仍只能在真实提交及读回之后生成。
