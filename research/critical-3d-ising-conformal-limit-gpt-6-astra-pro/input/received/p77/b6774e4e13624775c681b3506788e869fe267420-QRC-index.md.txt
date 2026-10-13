# QRC：原查询恢复与已支付终端清除

**Ising 3.3.3 · 2026-10-12 UTC · 原始问题 OPEN。**

完整原实验的查询恢复差保留符号；其负部和终端清除损失由原四阶缺损支付。恢复差正部给原根响应及实际高斯观察能量的下界，宏观正下界仍未证明。初始终端分量最大值证书的消失没有被误用为完整响应上界。

先读[研究报告](../../output/continuation-original-query-restoration-and-paid-terminal-clearing-2026-10-12.md)，再读[完整主文](qrc-author/query-restoration-variance-and-paid-terminal-clearing.md)、[完整独审](qrc-review/complete-independent-review.md)、[实际作者接受](qrc-author-acceptance/author-response.md)和[root接收](qrc-root-reception/root-reception.md)。

## 完整冻结对象及角色

| 原包 | 文件数（含原freeze） | 原直接绑定数 | 实际角色 |
| --- | ---: | ---: | --- |
| [qrc-review-preparation](qrc-review-preparation/preparation-freeze.json) | 8 | 21 | 纯旧合同准备；候选接触之前冻结，0票 |
| [qrc-author](qrc-author/qrc-freeze.json) | 18 | 32 | QRC原主文、形成、直接来源与作者自检 |
| [qrc-review](qrc-review/review-freeze.json) | 10 | 53 | 完整非作者独审，一张整篇PASS票 |
| [qrc-author-acceptance](qrc-author-acceptance/author-acceptance-freeze.json) | 7 | 10 | 原作者实际完整接收；未改候选，0新增票 |
| [qrc-root-reception](qrc-root-reception/root-reception-freeze.json) | 8 | 11 | root实际接收、直接字节核验；0新增票 |
| [peer331-f5-fqe-source](peer331-f5-fqe-source/intake-freeze.json) | 64 | 73 | F5/FQE原文、配对审稿、实际接受及精确链接映射 |
| [peer331-f5-fqe-root](peer331-f5-fqe-root/root-reception-freeze.json) | 6 | 6 | root对F5/FQE的实际来源接收与范围 |
| [peer338-qf45-root](peer338-qf45-root/root-source-freeze.json) | 7 | 6 | QF45真空标签/新FK来源的明确条件核范围 |
| [peer336-wd-root](peer336-wd-root/root-source-freeze.json) | 8 | 7 | WD原池弱剂量正文、整审和实际作者接受 |

九包共有136个原 resident 文件、219项原直接绑定；另有26条包外直接对象路径，共162条原对象路径。全部六项字节身份和原 resident 文件集合比较为0差异。相同身份的重复对象与重复审稿不增加角色或票数。F5/FQE、QF45、WD均按原来源范围接收，各unit地位平等。

## 原字节保全及大对象

原freeze、绝对绑定路径、正文和原形成记录均不改写。173个物理叶保存这些对象；其中两个较大原对象以有序UTF-8原字节片段加索引保存。每片仅在完整UTF-8字符边界分开；按顺序无分隔拼接后与原对象逐字节相等。被分片对象的原逻辑目标路径明确不声称存在。完整映射自身也用同样方式保存，不能将片段当作改写后的证明或新阅读。

- [completion-input.json 的原字节重建索引](exact-utf8-fragments/ce7cb640530b0cba9c740fcfc0c65e10c21d1810/index.json)：806,320 B；原SHA256 `e8dc17cb46da9f7fd1321e0c7243e1d86b88502a60aaec52e8183a9dd4ec92ca`。
- [p70-formation.md 的原字节重建索引](exact-utf8-fragments/10ddf15e5e1c0a00fcbf6cc79c223f5735f2ea4f/index.json)：3,086,688 B；原SHA256 `668a4900f5465094f0ea7cffabff79b8065d3d4a69c2daa920ec875d801fe63b`。
- [完整219项绑定映射的重建索引](exact-utf8-fragments/bdecb533e98f0583ba49108bdf3a4c944e96e800/index.json)：524,311 B；SHA256 `c143e91782568f918ff5d8ea5b80eb101d5209ff49c7c6c9e82fa7158e7e51e5`。

[映射附着声明](publication-metadata/publication-map-attachment.json)列明完整映射本身及三个物理叶；[原包规格](publication-metadata/original-packet-specification.json)限定解析的原字段，保留大小写不同的原身份表示。[源到发布清单](root/source-manifest.json)列出最终叶及三处精确可逆导航插入。收到的所有程序均为惰性文本，没有执行、导入、source或改用；仅执行root自行编写并完整阅读的有限元数据和文本装配程序。

## 发布边界

只修改本unit既有目录。发布前重新核对最新main、本unit的GEO回执后树及其他十三个unit；旧后台是否完全停止仍UNKNOWN。开场观察保留当时尚未完成审稿的历史状态；其后已经完成的独审、作者接受和root接收各有自己的实际冻结记录，未追写早期记录。

[上一GEO回执的实际观察](root/previous-geo-receipt-publication-observation.json)保留前批完整结束证据。本批远端提交、全叶完整UTF-8读回与其他树保持情况只由随后实际生成的 `root/publication-receipt.json` 记载；当前准备不预填成功。原纯幂、唯一全实网格场律及非高斯共形联合目标仍OPEN。
