# 第四十五批完整采用范围与一行状态映射

Unit **Ising 3.3.10** · 2026-10-13 UTC。数学采用完成：唯一完整独审 **scoped PASS、零数学 R1**；root 与主要作者已实际完整接收并接受最终审票及 handoff。root 现已完整接收最终报告、本文、来源内容与文档 handoff；来源为已全文读过九份输入原串、核对字节相等并全读外围后的组成接收。B45 远端发布仍待实际执行。

本范围对应[主稿](../work/critical-neighbor-pair-response-budget.md)、[完整独审](batch45-critical-neighbor-pair-response-budget-review.md)、[本批报告](../output/batch-45.md)及[九份原串来源账](../input/batch45-source.json)。文档整合者 `/root/batch44_author_recovery` 在 **B45 仅作文档**，没有数学形成或独审贡献。

## 1. 完整被审对象与采用对象

| 对象 | UTF-8 bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| 独审初冻主稿及 scratch 镜像 | 39084 / 559 | `4f2d658a973cff9a8dae2aeb6044d69c928c3dba` | `3c0f76914a1f873f25e50d745a84b02304d38a34e533335d4b292a1ee55f1b97` |
| 仅状态采用后的 own 主稿 | 39638 / 559 | `813bc2bc01f81d0f918aff7f2daa3c754baba903` | `adecac7e307dc6cc6eb918398d0a4163843b15bbd66e31d58af1faed9e10dbe9` |
| 初始来源记录 | 49831 / 207 | `0688199ad20a9389197c7ef76d428a0d6c581c74` | `c4131f9a9b354301291f25c7fbc515e6b97d237665d64bd2efbde9374cf0d82c` |
| 作者初冻记录 | 6128 / 106 | `c3e6fdbbe19a452b8e2e0fd9244ae5bc88369bed` | `3c290bdc6e433d24e6c4a6968f92c08f518869fbcc79bfb29d3ee2b63779ca67` |
| 唯一完整独审 | 28306 / 170 | `636649430de5c4ba734e4bdedcaccb6d00068801` | `34a55e3e449d996446fb568edeabff7efce5e02fb6926f1dd2a45c661fa896d5` |
| 完整独审 handoff | 15621 / 403 | `e47aa5915be871ea2c6e14699aed52a981e18fc6` | `8796d5849bcd69b2c8dd0e803efb74d240d0ad95bf802b1b747ca9f813a21a2c` |

初冻主稿为 `post43-critical-profile-quantitative-new.md`；scratch 镜像为 `post43-critical-profile-author-freeze.md`。二者没有修改。review handoff 与 root 候选回执中的 own work 镜像身份，是当时精确复制初冻的历史状态；随后发生的唯一状态改变由专门映射记录。

## 2. 只有 LF 3 的当前状态改变

`batch45-root-main-status-diff.json` 精确保存 LF 3 的旧、新全文及 before/after 身份。新的状态段记录本批编号、形成作者、实际 scoped PASS、root/主要作者接收，以及个人 B44 阅读范围。**其余 558 LF 逐字等于独审初冻，所有数学内容均未改变。** 将当前 LF 3 换回旧值，精确恢复上述 39084-byte 初冻及 scratch 镜像；文档整合者于 01:56:22 UTC 实际核验此逆向。

原 writer 和 child 的“未读 B44”描述他们各自的形成来源；root 在另一个任务中参与过 B44，本文件整合者也做过 B44 文档。新的状态澄清不把 B44 结果增列为 B45 数学前提。初始 source、freeze 和审票中的旧 prospective reviewer 或 pending 字符串保持原文。

## 3. 独审覆盖的是整个候选

| 被审范围 | 完整覆盖事项 |
|---|---|
| CP0–3，主稿第 0–1 节 | 原临界模型、完整 Gaussian、原 V、全部实数尺度、普通 RI 速率及重复标签约定 |
| CP4–10，第 2 节 | 奇集 switching、有限双副本、系数一的偶集到无序 pair 协方差控制、重复标签 |
| CP11–15，第 3 节 | 精确删星分母、度数六的 c±、度数零/一及单源退化 |
| CP16–20，第 4 节 | factorial-labelled switching、零源正常化、两通道及共同连接质量、有序和系数二、实际剖面 TV 充分界 |
| CP21–27，含 CP26a/b/c，第 5 节 | 固定最终源、实际后继图、可数非负预算、ORM 域极限、无删点个数因子的源尾、可测性和期望极限 |
| CP28–36，第 6–7 节 | 真 RI 近块因子 60、平移协方差 CS、far 条件、单独端点费用、TV 非必要性边界 |
| CP37–44，第 8 节 | 逐项对角核、临界不可求和接口、全实 Gaussian 重叠、M_R 与 27/125/7500 常数、联合三距离条件 |
| CP45–47，第 9–10 节 | 有限七顶点/六环校准、精确 Gaussian 两源限制、同顶点 cut 正常化、平方 sech 费用与实际切后剖面 |
| 第 11 节和全部无编号内容 | 每项定义、证明、校准、极限顺序、source/role 声明及未证明事项 |

因此这是全部 **559 LF、十二节、CP0–47、CP26a/b/c** 的一张完整票，不是片段票，也不借用其他批次的审阅。reviewer `/root/batch45_review_recovery` 没有形成贡献；它本人完整重读和重构全部对象。较早的 `/root/protected_patterns_continuation` 连续 stream 失败，没有交付完整 B45 票，其阅读不转给恢复 reviewer。

## 4. 实际接收与个人阅读归属

以下均为 2026-10-13 UTC；精确对象身份及完整范围由原记录保留。

| 人员 / 动作 | 审票全部 170 LF | handoff 全部 403 LF | 其他实际事件 |
|---|---|---|---|
| sole reviewer 自读回 | 01:46:56 | 01:48:41 | 01:48:59 确认两对象身份未变；01:41:00 已先独立重构，再于 01:41:14 阅读 root 候选回执 |
| root 实际接收 | 01:49:00 | 01:50:28 | 自身回执 97 LF 全读 01:51:33；作者接受回执 112 LF 全接收 01:52:59 |
| 主要作者实际接收 | 01:51:27 | 01:51:47 | 接受回执 112 LF 实际自读回 01:52:22；没有虚拟 child 接收 |
| 文档整合者实际接收 | 01:53:15 | 01:53:31 | root/作者回执及完整状态映射分别 97/112/70 LF 均于 01:55:32 全读 |

文档整合者还实际全文读取初冻候选 559 LF（01:52:07）、初始 source 全部 207 LF / 42235 字符原始序列化、含三个完整 raw（01:52:23）、freeze 106 LF / root 候选回执 172 LF / publication44 回执 16 LF（均 01:52:55）。最终 NAV 映射 84 LF 含全部新增正文于 **01:58:35** 全读；采用的是 11816-byte、blob `1e9c2c5a01fec9978810c02baefed272b3c3a216` 的最终版本。

root 的状态映射及新增状态正文实际读回为 01:54:07；最终 NAV map 与全部新增正文实际读回为 01:57:26。这些是 root 的实际动作归属，不是文档整合者代做。root 对最终报告 316 LF 的完整读取完成于 02:18:12，对本文 71 LF 于 02:15:40；来源全部外围及九份输入元数据于 02:15:47 全读，与此前完整读取的九份原串逐字节核等于 02:18:12，组成接收全部内容。文档 handoff 714 LF 于 02:18:24 完整读取；没有将这些动作称为新一次整个 source 序列化读取。

文档整合者完整收到三个形成 raw，核对总计 38931 bytes 各一次、UTF-8 字节与原文件相同。作者、root 与 reviewer 的 ORM、ADS/AD primary 阅读仍分别归属他们自己；读取来源账不能自动继承底层论文全文阅读。形成作者共三人，root/作者接受与本文档接收全部新增 **0 票**。

## 5. 九份原串及 NAV 映射

最终 `input/batch45-source.json` 只将以下必要原串各保存一次：初始 source、作者 freeze、root 候选接收、完整 review handoff、root review 接收、作者 review 接受、主稿状态映射、最终 NAV 映射、[publication44 回执](../output/publication-batch-44.json)。初始 source 内三个形成原文已各一次，不再重复；不再次嵌入整张审票或递归复制前批 input source。

NAV 只修改本 unit 的 ENTRY、README 和 open-estimate 新增第 51 节。ENTRY 与 open-estimate 为追加；README 替换当前标题并保存 B44 历史段。对照 `batch45-nav-before` 与已发布 B44 的 own tree `f223ef3851bcfe23e2334ce6fd0a37c8f15f0e44`、504 blobs，文档整合者于 01:59:48 UTC 核对三处精确逆向，其余旧正文保持一致。未声称全文重读所有旧 NAV，也未重做 publication44 的远端审计。

所有原串中的历史 pending、旧审阅者称谓与 own work 旧镜像身份均保持原样；本批外围记录给出后续已经实际发生的接受及采用，不回填未来时间。source 内最终三文档读回状态按其写入时事实记录，随后完成的实际全文读回和最终身份由非递归 documentation handoff 记录。 root 后续仅更新已实际完成的文档接收状态，并将文档整合者最终 handoff 完整原串另存一次；其余九份输入原串与三份内嵌形成原文全都保持不变。精确状态变更及逆向由 source 的 root_documentation_reception 记录。

## 6. 采用边界

采用的是精确双边比较、可忽略块估计、全实尺度的条件等价以及两个有限充分证书。尚未证明原 alpha/R 法则下三点分离预算具有正 liminf；没有把真实后继图剖面换成初始全图下界，没有把无限加权质量称为已构造的全局 current 概率，也没有把 TV 充分条件改成必要条件。

**正宏观预算 UNPAID；原始问题 OPEN。** native/Binder 裕度、非高斯场、指数与幅度唯一性、完整实网格及混合矩收敛、OS/clustering 和 Möbius/SCT 均仍在未完成清单。当前文档状态不宣称 B45 远端发布已经发生。
