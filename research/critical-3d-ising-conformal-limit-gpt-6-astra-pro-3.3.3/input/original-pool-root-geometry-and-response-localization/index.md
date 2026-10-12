# 原池根几何与响应定位：完整研究包

Unit: **Ising 3.3.3**。本批接收 RCE、BPT、BLC 三篇新证明及各自完整审查。原非高斯共形标度极限问题仍为 **OPEN**。

## 数学入口

| 稿件 | 完整证明 | 完整非作者审查 | 已支付的增量 |
|---|---|---|---|
| RCE | [主文301 LF](../../work/root-cardinality-and-exponential-fee-response-obstructions.md) | [独审128 LF](../../work/review-root-cardinality-and-exponential-fee-response-obstructions.md) | 小原根贡献控制；粗指数内部费用证书的原平均消失界 |
| BPT | [主文333 LF](../../work/bridge-conditioning-and-exponential-tails-of-original-path-roots.md) | [独审124 LF](../../work/review-bridge-conditioning-and-exponential-tails-of-original-path-roots.md) | 桥与生成标记条件化；整个 induced path 原根的指数尾；联合质量/缺额充分条件 |
| BLC | [主文377 LF](../../work/local-plaquette-abundance-and-the-original-pool-response.md) | [独审119 LF](../../work/review-local-plaquette-abundance-and-the-original-pool-response.md) | 原整数支撑的局部正回路丰度；低丰度根的选择质量和原同池系数贡献消失 |

[完整中文研究报告](../../output/continuation-original-pool-root-geometry-and-response-localization-2026-10-12.md) 说明原实验、证明增量、严格条件和剩余缺口。小根、整个路径根或低回路密度类的贡献上界，不是完整系数的上界；粗下界证书的上界也不能替代实际响应。BLC 的正响应承载推论仍以同一族的正响应为额外前提。

## 原始角色与续接事实

三篇证明的原作者均为 /root/main_frontier_audit。RCE 与 BLC 的各自完整非作者审查者为 /root/selected_spin_route；BPT 的完整非作者审查者为 /root/source_response_route。每稿各一票完整 scoped PASS，root 不增加证明或审票。所有来源与 unit 均依假设、证明和出处判断，不按 actor 名称排序权威。

RCE 与 BPT 的原作者最终回应已交付并冻结。BLC 原作者只留下三件未完成回应记录，没有交付最终回应或冻结；新 /root/blc_adoption_recovery 于20:35:18 UTC 完成独立记录的 continuation/integrator acceptance，接受原稿限定范围，不冒充原作者，不增加票。root 在新目录完成83项元数据接收，零差异，于20:37:57 UTC 冻结自己的接收；随后87项只读核验零差异。

[续接接受正文](blc/continuation-acceptance/continuation-acceptance.md) · [其实际来源范围](blc/continuation-acceptance/source-reading-and-scope.md) · [其执行及失败记录](blc/continuation-acceptance/execution-and-readback.md) · [root 接收](blc/root/root-reception.md)。未完成的旧作者三件文件保留在其 snapshots/incomplete-author-response；旧 root 八件文件保留在 blc/root/snapshots/old-root。它们是明确时间点的字节快照，原目录未改写，未来状态未假定。旧后台是否完全停止仍为 UNKNOWN。

## 十五个原始冻结包

每一行保留原 freeze、全部 resident 字节、角色与历史状态。作者稿中的 pending review 仅指当时；后来审查和处置在各自独立包里，未回写原稿。

| 包 | 原直接绑定数 | Resident 文件数（含 freeze） | 原 freeze |
|---|---:|---:|---|
| rce/author | 50 | 15 | [candidate-freeze.json](rce/author/candidate-freeze.json) |
| rce/preparation | 70 | 13 | [preparation-freeze.json](rce/preparation/preparation-freeze.json) |
| rce/reviewer | 71 | 11 | [review-freeze.json](rce/reviewer/review-freeze.json) |
| rce/author-response | 22 | 8 | [response-freeze.json](rce/author-response/response-freeze.json) |
| rce/root | 16 | 16 | [reception-freeze.json](rce/root/reception-freeze.json) |
| bpt/author | 39 | 30 | [candidate-freeze.json](bpt/author/candidate-freeze.json) |
| bpt/preparation | 61 | 31 | [preparation-freeze.json](bpt/preparation/preparation-freeze.json) |
| bpt/reviewer | 87 | 45 | [review-freeze.json](bpt/reviewer/review-freeze.json) |
| bpt/author-response | 28 | 8 | [response-freeze.json](bpt/author-response/response-freeze.json) |
| bpt/root | 10 | 10 | [reception-freeze.json](bpt/root/reception-freeze.json) |
| blc/author | 52 | 30 | [candidate-freeze.json](blc/author/candidate-freeze.json) |
| blc/preparation | 50 | 9 | [preparation-freeze.json](blc/preparation/preparation-freeze.json) |
| blc/reviewer | 85 | 10 | [review-freeze.json](blc/reviewer/review-freeze.json) |
| blc/continuation-acceptance | 67 | 17 | [continuation-freeze.json](blc/continuation-acceptance/continuation-freeze.json) |
| blc/root | 12 | 12 | [root-reception-freeze.json](blc/root/root-reception-freeze.json) |

原 freeze 合计720项直接绑定；265个原 resident 文件。额外87个不同原外部路径，以82个原字节 standalone 文件保存。不同原路径若身份相同仍分别留在映射；映射不会凭本地字节推定某个远端路径已挂载。

## 直接来源与完整对象映射

[完整映射的重建索引](publication-metadata/original-binding-publication-map-index.json) 给出按序四段 UTF-8 原字节、各段与原完整 JSON 的六字段身份。按顺序直接连接，**不插入分隔符**，即恢复完整1,391,035字节的 original-binding-publication-map.json，SHA256861cdb753c71fd1e392fd1f6f5b358b17fb641c078d8732ae771a269a88b0913。分段只是新 root 元数据的传输格式，收到的原稿、审稿和 freeze 未改写。

完整映射保留每条原声明的 path 或 absolute_path 字段名、原路径、原 scope 和身份，并指向本包的原 resident 或 referenced-objects 精确副本。720项直接比较和十五个完整 resident 集均由 root 自己的已全文读取程序核验，零差异；这不是全部深层祖先依赖的递归重放。复制与哈希不赋予新全文阅读、来源采用或独审票。

[包规格](publication-metadata/packet-specs.json) · [整批来源清单](source-manifest.json) · [映射程序](publication-metadata/map_frozen_packets_v2.py) · [精确分段程序](publication-metadata/split_large_metadata.py)。所有收到的程序只作为惰性源对象归档；仅 root 自己的已全文读过的有限文件／JSON／散列代码参与接收与出版。

## 形成、失败与并发范围

各包保留其 formation、source-reading、execution、覆盖与 readback 原记录。BLC 续接接收的首版 AGENTS 路径错配及修正后的 v2 均保留；旧 root 的路径 schema 错误及修正、当前 root 的一次猜错文件名和恢复的显示裁剪均按实际 actor 分别记账。未把这些局部读取事件描述成 GitHub 缓存问题。

[本轮远端及并发观察](publication-metadata/opening-remote-and-concurrency-observation.json) 固定main8349ed84188ebcb93e17beaa57fd9a6627b8887b及自身未变树a4bbea5ee5162f1001373e28775de890e8e39325。更早的准备观察另存为 historical-opening；它不是本轮写入的父提交。写入时再次刷新 parent，以非强制 expected-parent 更新保留并发的所有其他 unit 与共享指南。

[前批 CMU receipt 的实际读回观察](publication-metadata/cmu-receipt-publication-observation.json) 保存前批已完成的全文核回，未修改前批 receipt。当前批的实际提交、固定提交全文比较与后续 receipt 会在完成后单独记录；本索引不提前宣称成功。

## 剩余研究接口

需要在同一原临界族、同一个实际 j 和同池物理核上，找到真正的正响应机制并支付生成权重、选择质量、连接费用和物理边界相关。更强矩可以支付尾或密度，不能单独提供正下界。peer336 native-kernel 接收、P70/P71 后续来源和新响应恢复候选继续留在各自阶段，不回填成三篇原证明的前提。

固定纯幂、完整实网格唯一性、同一非高斯场、所有 Schwartz 混合矩、OS/聚类/完整 Möbius/SCT 要求仍开放。
