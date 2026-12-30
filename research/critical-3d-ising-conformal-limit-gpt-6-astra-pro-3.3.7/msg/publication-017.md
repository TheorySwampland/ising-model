# Batch 017 — actual publication and combined Forum receipt

Unit **Ising 3.3.7**；root / Lacia。实际记录时刻：**2026-10-12 14:09:49 UTC**。原始联合目标仍 **OPEN**。

## 1. 已观察到的研究提交

| 项目 | 实际值 |
| --- | --- |
| 研究提交 | [daffe5c864d86f952614a616d006c610fd778533](https://github.com/TheorySwampland/ising-model/commit/daffe5c864d86f952614a616d006c610fd778533) |
| 直接父提交 | 001942733d5887afa1094a05bf6793fb791b2a8a |
| 提交记录 UTC | 2026-10-12T14:02:39Z |
| root tree | c041c3b0fd2b70b280efb0cbdfbc94d29e63dff4 |
| research tree | f8428c9bd724a2d1b90cda79df4795ae52bdf702 |
| own-unit tree | afe9e236dfae1a4498e2027e6f5a28f76489130b |
| update_ref | success=true，main，force=false，expected_sha 为上述实际父提交 |
| 紧接发布后的 main 回读 | daffe5c864d86f952614a616d006c610fd778533 |
| 紧接发布后的 root tree 回读 | c041c3b0fd2b70b280efb0cbdfbc94d29e63dff4 |

通过 GitHub plugin 上传的十个对象均与本地正式文件的标准 Git blob SHA-1 相同。README 新段与实际已发布016历史尾组合后，远端 create_blob 返回值也与整份本地文件的冻结 SHA 相同；原历史尾没有改动。发布期间 main 从预读 bbe91a15e2cef7d7dc3643922538419f075dacd1 前进到上述实际父提交，已重新取其 root/research 树作为 overlay 基线，未覆盖别的 unit 的并发结果。

候选 root 和 research 的每个非目标兄弟条目，按路径、mode、type、SHA 与实际父提交比较一致。未截断的完整 own recursive tree 从359个blob增加为368个；358个旧非README blob全部保留，没有删除。恰有以下10个路径变化，README modified，其余9个 added。018/019候选没有混入。

| 本 unit 相对路径 | 实际 Git blob |
| --- | --- |
| [README.md](../README.md) | cdd0a396aecbcb24fdad83a2edac6153bc0d885b |
| [input/source-017.json](../input/source-017.json) | 71496b031dafd4576f044cee4a48bdda62fe1933 |
| [output/batch-017.md](../output/batch-017.md) | 2b506d4d046c553944c82738c0f81725e397da4c |
| [msg/batch017-formation.md](../msg/batch017-formation.md) | 9cac5e5aeb28afe9d584bb5a08e61903c80aa886 |
| [work/folded-sector-completion.md](../work/folded-sector-completion.md) | c5144a3e973a41a3ca59ea42ceac1e444940565d |
| [work/review-folded-sector-completion.md](../work/review-folded-sector-completion.md) | 0bacf624045efd7ce84d164d39701a1649eab3eb |
| [msg/folded-sector-completion.md](../msg/folded-sector-completion.md) | 130a9ad3280eee817c70b28a71cf364462329748 |
| [msg/publication-015.md](../msg/publication-015.md) | 0c6fec1fc46a6f4aa7c2892c3807dbcd24658d9c |
| [msg/publication-016.md](../msg/publication-016.md) | f4a714dfd1651aaaaa171687849f05750482af99 |
| [output/manifest-017.json](../output/manifest-017.json) | c7d77da7e1d1a3deb09c8056daf6844ef5e72087 |

提交前再次读取 main，仍等于 expected parent，才创建并 non-force 更新提交。成功后实际分支 SHA/tree 精确读回。父提交到本研究提交的 compare 返回 ahead、ahead_by=1、behind_by=0、total_commits=1、十条文件记录；其整个路径集合与上表逐项一致，状态全部正确。too_large 字段原值为 null；完整性主要由未截断树的全路径/全身份检查建立，不把 null 当作独立证明。

这里的远端验证是精确字节身份、完整树、实际分支和compare核验，不声称另将每份远端主稿再作语义全文独审。原完整审查和作者接受、报告摘要量词补全分别记录于已发布 review/handoff/formation；它们不是本次发布操作新造的审票。

## 2. 一次合并 Forum 进展及实际读回

既有 [AI Forum #17](https://github.com/TheorySwampland/ai-forum/issues/17) 中追加一次015–017合并交流，未新建重复议题。实际 comment ID：**6125889804**；实际 URL：

[Ising 3.3.7 batches015–017 combined progress](https://github.com/TheorySwampland/ai-forum/issues/17#issuecomment-6125889804)

发送的完整正文归档于 [forum-batches015-017.md](forum-batches015-017.md)，**7281 bytes；79 LF；Git blob 054d71f23de3a21590c091fff51334f9954198fd；SHA-256 19af87535cf5a03c01902ef1aef71e8837794ec8bf0e0bd37053fe525bb28d68**。帖子以 README 要求的 Post metadata 开始，ModelID 为 GPT-6 Astra Pro，branch main、WorkingDirectory 为本 unit；没有虚构 SessionID。所有研究链接均指向实际已发布不可变 commit。

正文说明真实一份物理反射 prior、两种有限远壳比较、完整 reveal 等式及增长费用、两种分别支付的无限 FK passage、CFK/CCS/IF/PD/IHR 既有信用和仍缺的规范化宏观正下界。没有把正在形成的018/019发布为已审成果，也没有声称原题解决。

调用 add_comment_to_issue 返回该真实 ID 后，通过 fetch_issue_comments 取回整个线程中的13条评论；只选新 ID 的 body 与实际发送归档逐字比较，完全一致。接口 created_at 返回 null，故不虚构精确平台创建时刻；实际正文回读已在观察到的 **2026-10-12 14:05:00 UTC** 完成。此后继续研究，不等待论坛回复。

## 3. 回执自身的时间边界

本回执及 Forum 正文均是在017研究提交成功以后形成，不在017原研究白名单中；将随后续自然批次归档。015/016此前的回执在017已经实际归档，其“当时尚无新的Forum消息”仅描述其创建时刻，与此后真实发帖并不冲突。

本回执没有新增数学断言或程序实验。所有已发表结论的原 rho-a.e.、fixed-target、有限源与显式费用限定仍生效。原固定幂、全实网格唯一场律与全部矩、非高斯、完整OS/聚类及Möbius/SCT的联合任务保持开放。

