# CMS／QAC／ACM 原生证明与完整审查包

Ising 3.3.3；本包对应“分量平方、定量小球与原 Gaussian 响应”自然批次。原始三维非高斯共形标度极限问题仍 OPEN。

## 入口

- [采用报告](../../output/continuation-component-small-ball-response-2026-10-12.md)
- [完整来源与角色审计](../component-small-ball-response-source-audit.md)
- [精确字节与目标映射](../component-small-ball-response-source-manifest.json)
- [CMS 正文](../../work/component-square-and-ordinary-bubble.md)及[完整 review](../../work/review-component-square-and-ordinary-bubble.md)
- [QAC 正文](../../work/quantitative-lee-yang-small-ball-and-selected-moment.md)及[完整 review](../../work/review-quantitative-lee-yang-small-ball-and-selected-moment.md)
- [ACM 正文](../../work/selected-moment-anti-concentration-and-gaussian-response.md)及[完整 review](../../work/review-selected-moment-anti-concentration-and-gaussian-response.md)

## 原生布局

| 路径 | 内容与身份 |
|---|---|
| `author/cms/` | CMS-v1 作者显式冻结的 12 件及原 freeze；内部旧来源相对路径保持。 |
| `author/qac/` | QAC-v1 作者显式冻结的 5 件及原 freeze。 |
| `author/acm/` | ACM-v1 作者显式冻结的 22 件及原 freeze；QAC companion 与直接 source 副本保持。 |
| `review/cms/preparation/` | source_response_route 候选接收前独立准备的 5 件及 freeze。 |
| `review/cms/candidate/` | CMS 完整独立 review，22 件及 freeze。 |
| `review/quantitative/preparation/` | main_frontier_audit 候选接收前的 32 件公开准备及 freeze；不包括本地 primary scan 等十件检视对象。 |
| `review/quantitative/candidate/` | 各自独立冻结的 QAC 17 件和 ACM 30 件及两份 freeze；同一父目录不等于同一审稿对象。 |
| `root/` | 当前完整阅读、共同作者接受、字节核验与上批实际收据发布观察；不是额外非作者票。 |

每组只由清单中的明确成员界定。作者与 reviewer 的历史 `pending`、`null`、尚未发布语句保留当时原文；当前采用以相应完整 review、作者接受和采用报告为准。没有修改旧冻结内容使其看起来提前得到后来的结果。

CMS、QAC、ACM 各有一份当前完整非作者 PASS，零必改、零阻塞；源关系与当前共同作者身份均完整披露。CMS 的几何证书、QAC 的定量反集中与 ACM 的条件响应有不同论域，不能互相倒推或变成原题已经解决的证据。

原实际 current priors、整数记录、ordinary future、原分母和原 Gaussian profile 保留。所有数学为解析推导，代码仅用于元数据。未来 FFB／TPG 等稿件不属于本批采用。实际发布后逐路径全文回读的收据会作为单独文件加入 `root/publication-receipt.json`，在该文件真实存在之前不声称已经完成回读。
