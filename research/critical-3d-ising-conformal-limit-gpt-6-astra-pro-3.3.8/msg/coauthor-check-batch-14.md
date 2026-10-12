# 第十四批作者、完整非作者复核与接受核对

Unit：**Ising 3.3.8**。Root / Lacia。2026-10-12 UTC。

本批四份数学主体各有一份实际落盘、绑定最终正文的完整非作者审查。它们是团队内部的独立数学复核，不是外部同行认证或形式证明器认证。采用范围始终包括每份正文明确保留的祖先、模型、源类与量词；完整原题仍 **OPEN，未证明，也未严格否定**。

## 1. 形成、复核和接收各自的身份

| 主稿 | 形成责任 | 完整非作者复核 | 实际接受 |
| --- | --- | --- | --- |
| NI：真实信息响应 | audit_scale 独立形成；root 分配方向并负责最终整合，没有提供 cumulant、KL、posterior 或 derivative 证明 | audit_base | 原作者冻结正文后会话连续中断，没有已保存的审后作者回执。root 完整读正文与最终审票，以负责人身份接收；不是冒署原作者回执 |
| SR：能量平方响应 | audit_base 独立形成，包括作者已形成的临界平方预算；root 要求其把该推论及来源范围写全 | root | audit_base 全文读最终票并接受，见 spectral-attempt |
| GR：可数温度链 | audit_geometry 为主形成者；root 在收到 geometry 候选之前独立重得同一质量颜色／Doob 机制，属于共同形成者 | audit_base；原指定 audit_scale 的未落盘最终票不计通过 | audit_geometry 全文读最终票后接受；root 以共同形成者身份读票接受 |
| OE：热窗口与观察尺度 | root | audit_geometry | root 全文读最终票后以作者身份接受 |

root 的 GR 共同形成不产生非作者票。audit_base 是 HC13 作者，但本次 GR 新推导形成前没有参与；其 GR 审票仅独立检查新可数链证明及准确组合，不给自己 HC 祖先加票。NI 的 JI12、SP 及其上游采用也不重新累计祖先独立票。

报告范围复核另由 audit_geometry 完成。该代理同时是 GR 作者和 OE 审查者，报告复核仅核对摘要、前件、来源与角色，不增加 NI、SR、GR、OE 中任何一份主证明的票数。

## 2. 最终主体与审票绑定

| 主稿 | UTF-8 bytes / LF | 最终 SHA256 |
| --- | ---: | --- |
| [NI](../work/information-response-batch-14.md) | 39,008 / 981 | `1e3bc655c785cf8dce80cbfa59a1766107e28afd77699c08e61441f1a22b1d72` |
| [SR](../work/spectral-response-batch-14.md) | 29,815 / 794 | `8340e57cc6974816b80c019f1321c4cd0b0d92a4efc10bdbbfb38b63bbc0895c` |
| [GR](../work/geometry-response-batch-14.md) | 21,584 / 510 | `309b9d12b94f3a43785f61eecb7f737cbee3370fd71d2bb564e8bfa817ad5473` |
| [OE](../work/thermal-observation-escape-batch-14.md) | 11,501 / 285 | `53088f52b7d9667cf009f7a585adce7671c12e5f33df143e47948b4b6c16be43` |

| 完整审票 | UTF-8 bytes / LF | SHA256 |
| --- | ---: | --- |
| [NI review](review-information-response-batch-14.md) | 19,777 / 381 | `892a17a09c98f463cbfd4f9d721a3444d02683de2e7d077452262a78fc32abf8` |
| [SR review](review-spectral-response-batch-14.md) | 10,309 / 81 | `4909301c2c03ca335e7d7fea65969be391d701ecf4ee30cf84495cd5d81c8944` |
| [GR review](review-geometry-response-batch-14.md) | 20,653 / 286 | `3e6b0400108a2128f608051f969e2c158a00b4790267719e0760cbc77528a3e1` |
| [OE review](review-thermal-observation-escape-batch-14.md) | 13,383 / 195 | `eb07a0d44161be34338591541ba044382d6f68c007f03f9de21594a7eb1b320f` |

四项结论均为 **PASS at stated scope**。正文头部或形成记录中保留的 pending，是作者当时冻结的历史状态；最终状态由匹配 hash 的完整审票及上述明确角色的接收更新。没有为了改变状态而改动已受审的数学主体。

## 3. 指定修订、冻结历史和失败记录

### NI

NI 最终主体冻结后没有修改。audit_base 独立全文重算 NI1–NI66，包括两向 KL 的全局尾部、固定任意正噪声、可能奇异的未加噪协方差、绝对四阶缺陷、真实 posterior 分母及协方差变化保留的物理导数；未提出主体修订。

原作者的 [information-attempt](information-attempt-batch-14.md) 最终保存版本为 13,948 bytes / 93 LF，SHA256 `d344e5313675f1c0f07c0c12193b95ed13b6de9bc1fbf5223db52d82022344a1`。其正文通读及冻结真实保留，之后没有已保存的原作者审后接收。负责人接收见 [root-attempt](root-attempt-batch-14.md) 第 6 节，不把断流后的未保存动作补记为已发生。

NI 作者和审查者都完整读了 SP 当前主稿与指定 review。指定 review 绑定旧 v2 blob `31115b646c277af373b0a21b8661fbba18bab369`；audit_base 获取该旧 blob 返回 404，因此本批不声称独立完成 current／旧 v2 字节差认证。NI 采用当前 SP21 实际构造及其明示祖先，不以未重开的祖先全文冒充新认证。

### SR

SR 初次完整审查对象为 24,856 bytes / 681 LF，SHA256 `885b67835bcc14ba8b6302330daa204d20790f01cd3967a59a5b89c708ad0b14`。audit_base 已自行形成 logarithmic square budget；root 要求将 SR18a–SR18c、同温有限响应范围及正权分部积分写全，未形成或代写这些证明。作者完成后，root 再次全文读取最终 794 LF 并发出绑定最终 `8340e57c…` 的非作者 PASS。

作者随后实际全文读票并接受；[spectral-attempt](spectral-attempt-batch-14.md) 保存完整历史，11,482 bytes / 110 LF，SHA256 `f839e7a970128cc5436fccaa675e77f394c3f93ce1a0ad51d18517f0cf2af605`。

SR22–SR35 的局部能量捕获窗口与形成后读取的 plain-3 crossover-energy-response (17)–(21) 重叠。这部分保留独立推导身份及本 unit 的组合用途，不声称相对最新 main 独有；更强并发分支不回填到冻结稿。SR1–SR19 的无分支完整 susceptibility 平方预算与该明示正振幅窗口分别判断。

### GR

GR 首冻主体为 21,303 bytes / 505 LF，SHA256 `278558440310ce6ca5e382df0bca8561b3a48f2d2864d80f412927ae668e48ee`。原指定审查者 audit_scale 在会话中断前提出零质量措辞与充分大实 N 的范围澄清；作者修改为 21,567 bytes / 510 LF，SHA256 `699a151b61ca8bc703a72779bc08236f12a1d5a47430eb8d04af7b398d936d9a`。完整旧 hash、指定行修订与原始状态在 [geometry-attempt](geometry-attempt-batch-14.md) 保存，未把首冻内容重写成最终稿。

由于 audit_scale 连续断流且最终 GR 审票没有落盘，root 重新指定未参与 GR 形成的 audit_base 从最终全文独立审查。后者提出 GR27 的不同实源需在入口明确 `|w_x|<=r_x`；作者仅前置已有支配条件，形成最终 `309b9d12…`，并将 attempt 中条件漂移的外和明确为 `R_C>0`。audit_base 再次全文读最终主体与同步记录，最终 PASS 无遗留修改请求。

audit_geometry 随后全文读最终审票并接受，最终 geometry-attempt 为 16,680 bytes / 193 LF，SHA256 `cc092eacc7b633c76248fd6a7e326173231c05334c9fc9400458aaa28234944c`。root 在完整读中间稿后核对实际单行差异及邻近段落，再全文读最终审票，以共同形成者身份接受。只有 base 一张实际完成的最终非作者票；未保存的 scale 票不计通过。

### OE

OE 主体一次冻结，完整非作者审查后无需修改。root 实际全文读 OE review 的 195 LF 并以作者身份接受。定量窗口保留严格次临界 `h>0`、全部充分大实 N 和增长 `R>=1` 的一致常数、固定非零 Fourier 参数、负 Hermite 空间与强分布嵌入，以及固定 beta 与三角路径不交换的范围。该定理没有扩大为所有热窗口或所有规范下的排除结论。

## 4. 总报告范围及证据层级

[batch-14 报告](../output/batch-14.md) 最终范围稿为 27,750 bytes / 383 LF，SHA256 `0bea287d84f4c6c9a29061914385387901fbeb6728bf0327a46a53f28a4cf28d`。报告审查所发现的修改均属于使摘要与原正文一致：高阶最大差矩趋零与原观测最大矩有界的区别；signed `ell^2` 能量和采用中心化 `L^2` 延拓；可数温度集合、端点与充分大 N；OE 严格次临界定义；其他 unit 条件回归、single-current 有限簇及并发归属的范围。它们没有产生第五份数学主体。

[报告范围票](review-batch-14-report.md) 已实际落盘：22,451 bytes / 150 LF，SHA256 `eaa8e1957df13832a9dcd398b65f8122e50d4493d89e6b0c66a0d9593b4475f3`。root 单独全文读完并在 root-attempt 第 11 节接受，最终报告没有剩余修改请求。票本身保留其实际所读的旧 root-attempt 身份，不预先认证随后生成的本文件、来源账本或发布动作。各最终文件身份由[来源账本](../input/batch-14-source-ledger.json)保存。初始快照、两次后置快照、完整或部分阅读、未成功读取对象、祖先继承与未保存审票分别记录，不能用来源数量代替任何数学缺口。

没有新数学程序、旧 checker 重跑、模拟、枚举或形式证明器验证。Python 只计算静态文本身份、链接与发布清单，不能作为上述解析证明的数学认证。所有变更局限本 unit；实际提交与不可变回读在发布后单独记录。
