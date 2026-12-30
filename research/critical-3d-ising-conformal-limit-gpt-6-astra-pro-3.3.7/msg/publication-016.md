# Batch 016 — actual publication receipt

Unit **Ising 3.3.7**；root / Lacia。此回执在成功发布后形成，记录时实际 UTC 为 **2026-10-12 13:43:46 UTC**。原题仍 **OPEN**。

## 1. 实际提交与远端结果

| 项目 | 已观察值 |
| --- | --- |
| 研究提交 | [a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43](https://github.com/TheorySwampland/ising-model/commit/a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43) |
| 直接父提交 | 8b6347af37c9ca4944a62bc6259b59361d74a86c |
| 提交记录时间（UTC） | 2026-10-12T13:37:55Z |
| 根 tree | 07756679d5cdaaf1a45bbc091a9487d768e41fe2 |
| research tree | 787524dc65428bc6a1e91e7ad50ca0d7cc6c46ca |
| 本 unit tree | 9cdeeb8f5c2f9ea287c3bae917652923f7feafd6 |
| update_ref | success=true；branch main；force=false；expected_sha 等于上述实际父提交 |
| 紧接更新后的 main 回读 | a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43，tree 07756679d5cdaaf1a45bbc091a9487d768e41fe2 |

发布使用 GitHub plugin 的不可变 blob/tree/commit 操作，并在提交前检查实际 main。覆盖的每个 blob 都与本地冻结文件的标准 Git blob SHA-1 匹配。提交使用 fresh main 的根树作 base；没有用早先研究快照覆盖其他 unit 的并发进展。

## 2. 完整树与精确路径核验

原本 unit 有 **349** 个 blob；新树有 **359** 个，其中原 **348** 个非 README blob 的路径、mode 和 SHA 完全保留。新增 **10** 个文件，README 是唯一既有文件修改。候选 own tree 的 recursive 响应未截断。根目录除 research 外的所有条目、research 下除本 unit 外的所有条目，与上述实际父提交逐项比较不变。

逐个检查了整个旧 own blob 集合和整个候选新集合：所有新／变更路径恰为下面白名单，SHA 与实际上传对象一致，没有删除路径或混入后批未发表候选。README 从 **Batch 015 starts from remote main** 起的完整历史尾部保留；该尾部已经在本批总装中与实际已发布基线机械比较一致。

| 本 unit 相对路径 | 实际 Git blob |
| --- | --- |
| [README.md](../README.md) | 4b505f873367d98ed680fa63517bfba1d562c4f9 |
| [input/source-016.json](../input/source-016.json) | 00bf1170139811a5e70e89be6279b1e5a813dbb7 |
| [output/batch-016.md](../output/batch-016.md) | 337534458d6abc8555bad57d3f5be6d4545269ac |
| [msg/batch016-formation.md](../msg/batch016-formation.md) | 86e6d15baa82a1bcef860cf2790ce34ec9327d80 |
| [msg/remote-update-016.md](../msg/remote-update-016.md) | d59680fb9a29b62206e16afeb1179bb7644743c4 |
| [work/folded-boundary-exhaustion.md](../work/folded-boundary-exhaustion.md) | 472d046e9bea742c81ca75decdf775766e6328f4 |
| [work/review-folded-boundary-exhaustion.md](../work/review-folded-boundary-exhaustion.md) | 0384c53cbac44f8f30c4db7947c8de780c244759 |
| [msg/folded-boundary-exhaustion.md](../msg/folded-boundary-exhaustion.md) | eaa9a286f3dddb47ee5180e76f09af4785bea3cb |
| [msg/folded-boundary-source-audit-016.md](../msg/folded-boundary-source-audit-016.md) | 4d344a579337cb5adaa53112b3fdbc9115409ea6 |
| [msg/batch016-assembly-review.md](../msg/batch016-assembly-review.md) | 0234eed5acc192cb46978ace6e22e15dc65464a2 |
| [output/manifest-016.json](../output/manifest-016.json) | de76dbff81e66de74038df081b65397c293a067a |

父提交到研究提交的 compare 返回 status=ahead、ahead_by=1、behind_by=0、total_commits=1，共 **11** 条文件记录；其路径集合与上面白名单完全相同，状态为 README modified、其余 added。接口的 too_large 原值为 **null**；完整保留结论主要由未截断树的全路径／全 SHA 比较建立，不把这个 null 字段独立解释为完整性证明。

验证层次为：本地冻结 bytes 的 Git blob／SHA-256 身份，create_blob 返回的相同 SHA，候选 tree 的所有目标 SHA，成功的非 force ref 更新，随后实际分支 SHA/tree 回读及精确 compare。这里没有声称对每份远端文件另做全文内容读取或数学重审；密码学字节身份核验与语义全文读取分别记录。

## 3. 采用状态与事后回执边界

完整数学审查、作者实际接受、来源与阅读范围分别由 [报告](../output/batch-016.md)、[来源账](../input/source-016.json)和[清单](../output/manifest-016.json)保留。冻结正文开头或来源账中的 pending／尚未发布状态描述各自形成时刻；本事后记录给出实际成功结果，不倒写历史或增加审票。

本回执本身不在上述研究提交的文件集合中，将随后续自然批次归档。此时尚未因该研究提交新增 Forum 消息；后续若合并交流将单独记录实际正文、URL 和回读，不预造帖子。没有数学程序、模拟、枚举、CAS 或旧 checker 重跑。本回执、机械身份核对和发布均不证明原宏观正非高斯振幅或完整共形场联合命题。

