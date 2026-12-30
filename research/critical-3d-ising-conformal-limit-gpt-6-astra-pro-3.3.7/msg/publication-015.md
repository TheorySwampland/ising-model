# Batch 015 — actual publication receipt

Unit **Ising 3.3.7**；root / Lacia。此回执在成功发布后形成，记录时实际 UTC 为 **2026-10-12 13:43:46 UTC**。原题仍 **OPEN**。

## 1. 实际提交与远端结果

| 项目 | 已观察值 |
| --- | --- |
| 研究提交 | [9921f2377e06a65dd0df670765f5842311d1b6fe](https://github.com/TheorySwampland/ising-model/commit/9921f2377e06a65dd0df670765f5842311d1b6fe) |
| 直接父提交 | 33001d7c06465afb1673ad18b630f437c10499d0 |
| 提交记录时间（UTC） | 2026-10-12T13:07:51Z |
| 根 tree | 19b2d6f09f366f1174237061f8ee2c7c2c431b28 |
| research tree | 43721b73047fd19355d948b9e4fce11b792f1c92 |
| 本 unit tree | 95bac73bb20382a4ea7a5c1f29b7312cd32780ad |
| update_ref | success=true；branch main；force=false；expected_sha 等于上述实际父提交 |
| 紧接更新后的 main 回读 | 9921f2377e06a65dd0df670765f5842311d1b6fe，tree 19b2d6f09f366f1174237061f8ee2c7c2c431b28 |

发布使用 GitHub plugin 的不可变 blob/tree/commit 操作，并在提交前检查实际 main。覆盖的每个 blob 都与本地冻结文件的标准 Git blob SHA-1 匹配。提交使用 fresh main 的根树作 base；没有用早先研究快照覆盖其他 unit 的并发进展。

## 2. 完整树与精确路径核验

原本 unit 有 **332** 个 blob；新树有 **349** 个，其中原 **331** 个非 README blob 的路径、mode 和 SHA 完全保留。新增 **17** 个文件，README 是唯一既有文件修改。候选 own tree 的 recursive 响应未截断。根目录除 research 外的所有条目、research 下除本 unit 外的所有条目，与上述实际父提交逐项比较不变。

逐个检查了整个旧 own blob 集合和整个候选新集合：所有新／变更路径恰为下面白名单，SHA 与实际上传对象一致，没有删除路径或混入后批未发表候选。README 从 **Batch 014 starts from remote main** 起的完整历史尾部保留；该尾部已经在本批总装中与实际已发布基线机械比较一致。

| 本 unit 相对路径 | 实际 Git blob |
| --- | --- |
| [README.md](../README.md) | 05a143c913a7aa2081337067776cf41fd5d1cbe6 |
| [input/remote-main-audit-015.md](../input/remote-main-audit-015.md) | f811051fcd5a9df0f17889594e9344d4e8eed55a |
| [input/source-015.json](../input/source-015.json) | b7536e6b82df3ee758bcb1a1a50101a3e37793a3 |
| [output/batch-015.md](../output/batch-015.md) | c3e01a763b67c9070787a2d37e0e9d98b28a4837 |
| [msg/batch015-formation.md](../msg/batch015-formation.md) | e3b9f7219acea0632998fae03f1a302a974e917e |
| [work/plane-response-order.md](../work/plane-response-order.md) | 33db0e6c1e14daf113b321f090b9346ea5a8e2f7 |
| [work/review-plane-response-order.md](../work/review-plane-response-order.md) | 878d1fb59c77f640ae368c9c10f789132399f788 |
| [msg/plane-response-order.md](../msg/plane-response-order.md) | 741731836d26a34c9fc0ae3957d593748da60ffa |
| [work/disagreement-reveal.md](../work/disagreement-reveal.md) | 01372e4e49b8c54ce205ad510bd96064ff9000af |
| [work/review-disagreement-reveal.md](../work/review-disagreement-reveal.md) | cb4e8b159e50b5617a32bd08d2d6658f85dc27d0 |
| [msg/disagreement-reveal.md](../msg/disagreement-reveal.md) | 628b14d515586035e38a30a6fb41d25c2abe00b5 |
| [work/local-plane-response.md](../work/local-plane-response.md) | 12a4cd3bc347641522f3063609d87b4e2466a55e |
| [work/review-local-plane-response.md](../work/review-local-plane-response.md) | 1057e67b786280089a6afaefed021330789a6c05 |
| [msg/local-plane-response.md](../msg/local-plane-response.md) | 5f35ada41ce6123c7d41a5b128d505afa85abc3f |
| [work/surface-resolvent-window.md](../work/surface-resolvent-window.md) | 234cbc45f0e755bf0035b304e54778849f8b6a5d |
| [work/review-surface-resolvent-window.md](../work/review-surface-resolvent-window.md) | 387d0c8747267f1c7d5a42f5e347e1f4a76c250c |
| [msg/surface-resolvent-window.md](../msg/surface-resolvent-window.md) | f45fc8ab8595441565d9e1497d74833178be7ea5 |
| [output/manifest-015.json](../output/manifest-015.json) | 3982b9ef4fc97754742038ccb0635604fb548fa6 |

父提交到研究提交的 compare 返回 status=ahead、ahead_by=1、behind_by=0、total_commits=1，共 **18** 条文件记录；其路径集合与上面白名单完全相同，状态为 README modified、其余 added。接口的 too_large 原值为 **null**；完整保留结论主要由未截断树的全路径／全 SHA 比较建立，不把这个 null 字段独立解释为完整性证明。

验证层次为：本地冻结 bytes 的 Git blob／SHA-256 身份，create_blob 返回的相同 SHA，候选 tree 的所有目标 SHA，成功的非 force ref 更新，随后实际分支 SHA/tree 回读及精确 compare。这里没有声称对每份远端文件另做全文内容读取或数学重审；密码学字节身份核验与语义全文读取分别记录。

## 3. 采用状态与事后回执边界

完整数学审查、作者实际接受、来源与阅读范围分别由 [报告](../output/batch-015.md)、[来源账](../input/source-015.json)和[清单](../output/manifest-015.json)保留。冻结正文开头或来源账中的 pending／尚未发布状态描述各自形成时刻；本事后记录给出实际成功结果，不倒写历史或增加审票。

本回执本身不在上述研究提交的文件集合中，将随后续自然批次归档。此时尚未因该研究提交新增 Forum 消息；后续若合并交流将单独记录实际正文、URL 和回读，不预造帖子。没有数学程序、模拟、枚举、CAS 或旧 checker 重跑。本回执、机械身份核对和发布均不证明原宏观正非高斯振幅或完整共形场联合命题。

