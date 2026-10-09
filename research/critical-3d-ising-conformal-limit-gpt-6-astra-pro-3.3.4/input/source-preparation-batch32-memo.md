# B32 RM v2、PN 与 GHS 来源整合准备

本备忘录由 `/root/audit_response` 完成，只记录冻结文件、来源结构、版本链和原 actor 的实际阅读范围。
这不是 RM 或 PN 的新数学独审，也不是 GHS 的新定理；不修改任何原件或仓库文件。
本次没有取得新的远端 main。三个 ref 都是各来源账自己的历史固定快照，不能据此标为 B32 当前 main。
root 将在 B31 研究与回执发布后另取 B32 baseline；该未来绑定不包含在本准备件中。

## 1. 对象、计数及账本结构

整合对象为五份原 ledger：

| 原 ledger | 原 source 数 | 完整元数据阅读 LF | 原角色 |
| --- | ---: | ---: | --- |
| RM adopted author v2 | 19 | 338 | audit_scale 作者 |
| RM final reviewer | 19 | 407 | audit_native 完整非作者独审 |
| PN author | 7 | 309 | audit_response 作者 |
| PN reviewer | 7 | 247 | audit_scale 完整非作者独审 |
| GHS existing-scope | 9 个 repository/scratch source，另 2 个 primary record | 306 | audit_response 来源/范围作者；root 提议方向 |

五账共 **1607 LF**。repository/scratch source 共 **61 occurrences、34 个不同 Git blob、34 个实际本地别名路径**。
另有 **2 个外部 primary record**；若把它们与上述原 source arrays 一起计数，则是 **63 occurrences**，而不是 63 个独立论文或定理。
34 个 source blob 中，29 个有原账明示的远端 binding；5 个只保留当时的 scratch/内部身份，不补造新 ref。
9 个 source occurrences 原本没有远端 binding：RM 两账各 4 条，加 GHS 的 PN 作者原件 1 条。
19 件本批冻结原件合 **248139 B**：RM v1 三件、v2 四件、final review 三件，PN 六件，GHS 三件。
这 19 件包含 main、ledger、revision/freeze 文件；它们不是 19 个不同数学来源。

整合 JSON 的 `original_ledgers_reconstructible` 保留每份原账全部非 source-array 字段、原顶层键顺序，以及每个数组的 occurrence-id 顺序。
`source_occurrences[].original_record` 与 `external_primary_occurrences[].original_record` 原样保留相应原记录。
重构时按 `original_top_level_key_order` 取 header 字段；遇 `source_array_sequences` 指明的数组，按其顺序取 occurrence 的 `original_record` 即可。
五份重构对象均与各自原 JSON 的完整解析结构严格相等，数组顺序、字段、字符串、角色、null 和历史状态均保持。
这里保证的是原解析结构及原记录逐字字符串不变；原 JSON 文件的空白排版则由保留原件及其 hash 绑定，不谎称重新序列化能恢复原字节排版。
`source_groups_by_blob` 只作去重索引，不用某一个 actor 的 reading 覆盖另一个 actor。
所有原 source 别名均逐 bytes/LF/CR/Git blob/SHA256 核对；同时递归检查了冻结链中带完整身份的文件、缓存与 primary 工件。
196 次带位置的身份核对覆盖 61 个不同本地工件；这是包括重复声明和辅助工件的元数据核对次数，不是 196 个新来源或数学检查。

## 2. 三个原 pin，仅核其各自完整 cached tree

| 原 ref | 完整 tree | blob leaves | binding occurrences | 不同 `(ref,path,blob)` |
| --- | --- | ---: | ---: | ---: |
| `1339be86bcfcfd7ab66ad27e6317414d9e514379` | `3d57c5cce70ae0e0de7e7df6e103ce5e9017a7d1` | 8053 | 30 | 15 |
| `70993c428be48e80e86199aefd18637b9533bfe5` | `99753b7bdd9122a03fb3e18b40163f42057fff52` | 8259 | 5 | 5 |
| `ba1c53d9704e67f4f9272c247a1f2a8043d8cfeb` | `ceee82f0c31376ce7dd6070805c32bac15b72b73` | 8297 | 22 | 14 |

三树都明确 `truncated=false`。所用缓存分别为 `batch29-prerevision-intake.json`、`batch30-prereport-intake.json`、`positive-pin-interface-latest-readonly.json`。
共 **57 个原 binding occurrences、34 个不同 `(ref,path,blob)`** 全部按 tree 中真实 path 的 blob 和 size 匹配。
34 个不同 binding 与 34 个不同 source blob 数量恰好相等，但不是同一个统计量：前者含 PN 五条原件在两个固定 ref 的重复绑定，后者还含五个未绑定的内部原件。
RM 只保持原 1339 pin；PN author 对五个早先来源同时保留 70993 与 ba1c，later-pin 两件仅 ba1c；PN reviewer 与 GHS 保持自己的 ba1c 绑定。
缓存文件名中的更早 ref（例如 F 的 `peer-late/78f6...` 目录）不是本轮偷偷新增的 ref；核对的是各原 ledger 明示的绑定。
原冻结账中的日期、commit 时间和阅读历史全部保留，不由当前 hash 检查改写。

## 3. RM 最小版本链与完整独审地位

完整保存 v1 main/source/freeze、v2 main/source/revisions/freeze、final review main/source/freeze 共十件。
v1 主稿 blob 为 `9471ad12131040bf2f08ed54b0639c8ec5518545`，v2 为 `89f3f5a7e52809f8ed07bd6a8340d55311bc8469`。
完整读取原 revisions 的 67 LF，并重新独立做字节比较：offset 3773 处，唯一 46 B 旧句替换成 70 B 新句，总增 24 B。
旧句是 “Several pieces at the same root may be merged.”；新句要求同根各 piece **must first be merged into one** `H_z`。
正向替换等于 v2，反向替换等于 v1，两个字符串各只出现一次，其他字节相同。
两版作者 ledger 的 19 条 sources 全等；顶层差异仅 `schema`、`candidate` 与新增 `version_note`，其余字段全等。
这项核对不自行审判 RM 数学；采用地位来自 native 已冻结的完整 v2 PASS。
RM final reviewer 主稿 blob 为 `c4249337130f06c4711dd4b61549de57d73efe8a`，ledger 为 `bcbe8570e47992a0eda2068a7a9d4566902193e8`。
其 freeze 为 2778 B / 53 LF，blob `75fbff318de7d230d66f7a530e65975d2f36a823`。
原作者 v1 “review required”、v2 “final binding pending”等历史字段未被最终 PASS 覆写；最终状态由独立 review 链并列说明。
native 对 RB/BT/RA/N/PV 的既有作者角色仍保留；这次完整 RM 独审不变成那些上游稿的新独审。
RM 的 HG-review 只按原账 LF180–265 的实际审段；CP 保留“comparison, not a new RM history/reference premise”；旧审稿的 identity-only 记录不升格为完整阅读。
B30 late-frontier memo 仅为报告/备忘录层的前沿比较，不因 RM 引用而新增 UG/DG 底稿、review 或原报告全文读域。

## 4. PN 作者账、完整 scale 独审及后到 GHS 的隔离

PN 六件完整保留，主稿 blob `f55948285b9d7fb6a81a44286c1e596763a02534`，完整独审 blob `f6e1686ed9db3052461ff580ce701d6c7fbf0d9f`。
PN 作者 ledger 仍保留冻结时 “independent review pending”；后续 scale PASS 通过其独立三件挂接，而非回写作者原件。
我是 PN 作者，本次整合与作者上下文不能再算 PN 独审；scale 的完整非作者 PASS 也不被移给我或 root。
F 的直接采用限原账注明 F2/F4/F15–16/F21–22：marked law、单 current augmentation、局部整数流构造及固定可和源极限；读完整 F 不意味着把全部 colored-law 非渗流祖先另作 PN 前提。
PI 与 later-pin 是来源/用途 checkpoint，不是独立证明票；later-pin 对未删图 pin 法则与删图 DRC/HSA occupation 的区分仍保持。
B107 对作者是已完整读过的报告级导航，对 PN reviewer 是 identity-only；此不对称没有被去重抹去。
PN reviewer 的 GHS/EH14 未新读边界照原账保留。后来 GHS 清理不倒写其阅读史，也不修改 PN19 的条件期望内正部边界。

## 5. GHS 已有范围与外部 primary 独立记账

GHS 三件的正文 blob 为 `c5006e1a6b8233ba3c421ae549727f2d6ee1cea0`；这是已有结果的范围与归属清理，不是新 theorem 或独审。
root 提议检查 GHS 方向，audit_response 执行来源核查与推论记账；两者贡献准确保留。
EH14、BA、MT、ST、NCS 的既有正场 GHS/source-star 范围按各记录保留；其中 ST 已有更强 source-star 结论，不能重包装为新发现。
GHS 的 repository 原 fresh reading 是 602 LF 的明确选段/全文混合；PI 为保留的 119 LF，PN 为自己 235 LF 作者上下文。
这些历史范围没有在本次 metadata 合并中再计一次数学阅读或移给其他 actor。

两项外部 primary 各自保留 URL、web ref、实际读取/页码/视觉范围：

1. Lebowitz 1974《GHS and other inequalities》：原读取为全 202 行提取文本、6 页；实际视觉核查 printed87–91（PDF1–5），printed92 references 仅 OCR。原 web screenshot 的 placeholder 失败不计视觉阅读。
   精确保留的 institutional PDF 位于 `/workspace/scratch/e8e2ee1b0925/fusion14-lebowitz1974.pdf`，545349 B，blob `71843beba8ed45474f6dd0e95bd4e986db7acb78`；五张本地 PNG 也逐身份核对。
   这是既有 PDF 文件的精确身份加原当时 fresh web text 读取，不声称当时或现在重新下载网站 binary 并做 byte comparison。
2. CGNv5：原实际读取限 Theorem3.6、Corollary3.7 与邻近 Proposition3.5 proof 的 retrieved lines613–657。其他展示文本是导航，不是完整论文阅读；`full_paper_byte_hash=null` 照原样保留。
   仅用于 finite graph / nonuniform nonnegative field 与 prescribed-plus-spin 的范围佐证，不采用二维临界标度结果。

`positive-pin-ghs-primary-reading.json` 的原工具记录身份也核准；它是辅助 evidence，不另增一个 external theorem/source count。
外部 PDF/图片的 LF、CR 是二进制字节统计，不是语义文本行数。它们无 GitHub canonical path，也没有伪造 repo pin。
本次没有重新浏览网页、阅读 primary 文本或看图；这里只保存 audit_response 原来真实读过的界限，不转移给 root。
GHS 去掉特定非负源条件均值外的正部，不等于把正部移进条件期望；它不支付原题所需的宏观定量均值。

## 6. 本次实际操作与完成边界

本次完整阅读五账共 1607 LF、六个 freeze 共 294 LF，以及 RM revision67 LF。
RM v1 ledger 另作完整解析结构比较，不额外声称新完整 prose 阅读；三份完整 tree 只是结构核验，不是其中全部叶文件全文审读。
本次未新读 RM 主稿或数学 review 正文；PN/GHS 保持既有作者上下文，均不能增加独审票。
所有 source 原记录、headers、roles、pending 历史、actual-reading 与外部 primary 字段已可逆保留，六条冻结链的原声明身份均匹配。
主整合脚本 `prepare_batch32_source_preparation_response.py` 是元数据/身份脚本，只运行一次并成功；不执行数学模型、枚举、模拟、旧 checker 或数值程序。
准备阶段有一次只读错误：误猜 RM ledger 文件名为 `...-v2-sources.json`，FileNotFoundError 发生在任何写入前；随后改用真实 `...-sources-v2.json`。
另一次合并展示触及输出截断，随后将 RM reviewer 全 407 LF 分成 LF1–220 与221–407 完整补读；没有把截断段算作全文已读。
最终补充的读回、parsed reconstruction、身份与版本链检查仍全部是元数据操作，数学程序计数为 **0**。
未修改任何冻稿、旧 prepared/source 文件或 repo；没有新网络请求，没有提前宣布 B32 当前远端或正式发布。
原问题仍开放；此准备件仅让随后 B32 canonical source index 能准确接入两个既有完整独审及一份已有范围清理。
