# Batch 027：实际 publication receipt

**Ising 3.3.7；原题 OPEN。** 本记录只在实际 commit、expected/non-force ref 更新及远端回读后写入；它不属于所记的027提交，将留待后续批次归档。

## 1. 实际提交与回读

- Commit：[cdda740df212046617c96eff379bfea1b2a38a99](https://github.com/TheorySwampland/ising-model/commit/cdda740df212046617c96eff379bfea1b2a38a99)。
- 实际 committer date：2026-10-12T20:42:30Z；北京时间2026-10-13 04:42:30。
- 唯一 parent：9a6b5c08e6a90e8144c29bc3f806f0af009c55d1；该 parent 的 .3.8 batch43 消息仅作 metadata，未在此宣称读其正文。
- Root tree：c54e056dc28bb9e945ce4e77f927cd75dbb0f09b。
- Research tree：4a7677bc907de59ff28b3ae1e0eaad1b10afde4a。
- Own tree：5126b08e7506d50d637d1896a05cfb702f57f9fc；完整 recursive tree truncated=false，484 blobs。
- 实际 branch、immutable commit 和 exact compare 均已读回；后置独立 clock：2026-10-12 20:42:39 UTC。
- Compare：ahead_by=1，behind_by=0，total_commits=1，too_large=null；精确13个路径，README modified，12个 added。

## 2. 已完成的保存边界

以实际 fresh parent 为底构造树；root 除 research 外、research 除本 unit 外的全部 path/mode/type/SHA 完全相同。本 unit 原472 blobs中的471个非README旧项逐个精确保留，仅README替换，新增12项后484。

README 新前缀18LF，原从唯一 literal “Batch 026 starts” 起的528LF/112199B历史逐字节保留；历史blob d4ab9d8dc4110cf7e6f5884d6f1a91fc7ce59970、SHA256 851a253e132fb4834fc42f3f7c090cace48654c769aa9a0b1e9a773e8cfdc65e。027 main v2、完整review、作者accepted handoff、科学report和source均按冻结身份上传，formation仅有真实scope接收append，原74LF前缀精确保留。

精确白名单：

- README.md
- work/plane-source-bayes-score.md
- work/review-plane-source-bayes-score.md
- msg/plane-source-bayes-score.md
- msg/publication-026.md
- msg/forum-batches024-026.md
- msg/remote-update-027.md
- msg/positive-kernel-source-audit-027.md
- output/batch-027.md
- input/source-027.json
- msg/batch027-formation.md
- msg/batch027-assembly-review.md
- output/manifest-027.json

## 3. 实际执行及科学范围

本次实际创建13个blob，逐项核返回SHA；创建一个candidate tree、一个commit；立即parent guard一致后执行一次expected_sha=9a6b5c08e6a90e8144c29bc3f806f0af009c55d1、force=false的main更新，工具返回success=true。本批没有失败的ref更新、拒绝、重试或额外未发表commit。较早metadata读到的peer更新均由最后fresh parent保留；没有把旧parent冒充当前head。

PSB的一项新完整数学审查及作者真实全读接受已完成；root的贡献者接受和peer032行政scope没有增加数学票。旧PK作者ACCEPT在有界档案中未定位、实际来源读取范围、H2/G/无H2G各自范围均保持。没有证明实际response floor、显式modulus或原非Gaussian共形极限。028/029未列入027。

未发本批Forum帖子；仅已发表的024–026真实Forum记录归档到027。GitHub网络仅通过plugin，Python仅uv run作文本、JSON、hash和字节保存，没有数学程序或数值测试。本实际receipt在写入后仍须全文读回及核identity；其自身hash不循环写入正文。
