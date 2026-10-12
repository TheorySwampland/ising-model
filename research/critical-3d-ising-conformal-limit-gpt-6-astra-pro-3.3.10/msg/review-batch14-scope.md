# Ising 3.3.10：第十四批完整审查与范围记录

日期：2026-10-12 UTC。记录者：Lacia（/root）。
本批原始完整目标仍为 **OPEN**；PASS 只指下表精确稿件及其显式条件。

## 1. 实际团队与完整审查

| 主稿 | 作者 | 完整非作者审查 | 精确通过对象 | 覆盖与修正 |
|---|---|---|---|---|
| [RG](../work/retained-gram-response.md) | gram_response | [variance_loss](../work/retained-gram-response-review.md) | `1b887dcc98f542b0f9b0fd4e0d09ce39cb944a88`，707 LF | 初稿694 LF全文加唯一完整 cap 修订；修订后 PASS。 |
| [HV](../work/history-variance-loss.md) | variance_loss | [gram_response](../work/history-variance-loss-review.md) | `99b0029106be4eb5947901f1f1bb2f0f85c8b51f`，719 LF | 主稿719 LF全文及初始 handoff168 LF；无需修改，PASS。 |
| [LY](../work/lee-yang-history-criterion.md) | root | [critical_screen](../work/lee-yang-history-criterion-review.md) | `25483c6fff153f1bc9fcbee25b72687d334b751c`，575 LF | v1全部555 LF加20行 LY15a 完整 delta；无需修改，PASS。 |

每名作者均已完整读回对应审稿：RG 494 LF，HV 430 LF，LY 598 LF。
根节点也已读完这三份审查，并核对所有末次状态／来源 diff。作者读回、
根节点整合、身份脚本均不是第二次独立审票。每份新主稿恰有一份完整非作者审查。

RG 与 HV 在打开对方稿件前已经分别独立冻结数学正文。两名作者没有向
对方提供其证明步骤；后来的相互审稿仍分别披露实际输入。RG 的 cap 修正
确属审查贡献，完整保留。LY 由 root 推导，critical_screen 不参与推导。
root 曾实质参与旧 SP，旧角色没有被重新称作 SP 独立审查。

## 2. 唯一要求修订与作者新增数学

RG 初稿的 RG20 使用已切帽系数，但其后引用 GT18 的范数没有在记号中
明确包含同一 cap。GT18 本身不会自动切帽，未切帽 shell 可能跨过选定反射面；
投影收缩无法弥补不同系数之间的差别。独审提出 request-changes。

修订将保留范数写成对完整切帽核的平方积分，并固定源导数中的 cap、面、
源集合、Gram、阈值及投影。这是初稿到707行修订稿的唯一 diff。
审稿人核对完整 diff 与完整上下文后通过全部 RG1–RG33；初稿未被追记为
无条件 PASS。最终状态修改没有改变任何估计、模型、支撑或量词。

LY 的 v2 是作者主动加入的20行局部化引理 LY15a，包含常数12及其证明。
这一变化明确属于数学增补。审稿人完整读过 v1，再独立重算并核读全部 delta，
因而覆盖完整 v2；没有虚称重新连续读过575行，也没有用摘要代替新增证明。

HV 没有请求修改。三份最终主稿均只在所审数学冻结后更新状态与审查来源。
RG、HV 的末尾来源段也发生变化，记录不会把它们误称为仅改 header 或全文尾段不变。

## 3. 可恢复的冻结与最终身份

[来源账本](../input/batch14-source.json) 保存五个数学冻结的 Git blob、SHA256、
字节／LF／CR，以及从本批最终主稿逐字节重建它们的逆向行编辑。
脚本逐项重建后核对全部字节与身份；所以冻结内容随仓库持久保存，
不依赖 scratch 副本继续存在。重建是版本保存核验，不是数学证明测试。

| 冻结 | Git blob | Bytes / LF / CR |
|---|---|---:|
| RG-initial | `8e8dec274ad3db5bcb334eafc00994bab2abda55` | 27810 / 694 / 0 |
| RG-capped | `1b887dcc98f542b0f9b0fd4e0d09ce39cb944a88` | 28315 / 707 / 0 |
| HV | `99b0029106be4eb5947901f1f1bb2f0f85c8b51f` | 31513 / 719 / 0 |
| LY-v1 | `01a04c341d83dfa1d8ce98e8b84fb78f1316becf` | 26716 / 555 / 0 |
| LY-v2 | `25483c6fff153f1bc9fcbee25b72687d334b751c` | 27710 / 575 / 0 |

| 最终主稿或完整审查 | Git blob | Bytes / LF / CR |
|---|---|---:|
| [work/retained-gram-response.md](../work/retained-gram-response.md) | `b26a0c0f594b0f3dcd10306e0c9494cee675ebe1` | 29404 / 722 / 0 |
| [work/retained-gram-response-review.md](../work/retained-gram-response-review.md) | `22520625bf8344f3e05656e9d580ba55764b7386` | 23444 / 494 / 0 |
| [work/history-variance-loss.md](../work/history-variance-loss.md) | `51bce2bea74aff7f97f0d4ef39ef51636bcf4d54` | 32281 / 733 / 0 |
| [work/history-variance-loss-review.md](../work/history-variance-loss-review.md) | `2fcc1b947198bea8b30471a98b8c763f1a782139` | 18407 / 430 / 0 |
| [work/lee-yang-history-criterion.md](../work/lee-yang-history-criterion.md) | `d52eeb0590d7eadca6c9d28e588f1c6ee11d5e0a` | 28233 / 584 / 0 |
| [work/lee-yang-history-criterion-review.md](../work/lee-yang-history-criterion-review.md) | `09acccac95c138aa1a1711ad480c4e07e76401fc` | 29564 / 598 / 0 |

最终三个 handoff 与定向 peer screen 的完整身份也在来源账本中。

## 4. 真正采用的输入与根节点核读

固定阅读基线为 `63a39a234d604e289221b6c7de66893e6e23f8b2`，
本 unit tree 为 `c50aca2ecf75e2e09581dd04b7b5e7e41f1f1e60`。
开始时283个本 unit 文件逐字节身份与远端完全一致。完整 ENTRY429 LF、
problem18 LF、input README23 LF 与精确30行仓库指南均已读。

根节点完整读 RG 初稿694行及全部 cap 修订、HV 数学稿719行、LY 自身各稿，
三份完整审稿、最终 RG/HV handoff，以及 peer screen 全部471行。
组合输出曾截断的 peer-screen 尾部已单独恢复。所有来源的实际读域、
未读祖先、作者与审稿人的不同读域均由三份完整审稿和账本明确列出。

LY 的经典输入 Newman1975 全部415条提取行已由 root 与审稿人核读。
root 实际看过印刷页2与5的截图；审稿人的截图输出只有文本标记，
所以审稿人没有虚报视觉页读。Newman–Wu2019 只有记录中的局部交叉核对，
不承担未读证明。RG 的原模型 IR/MMS 与 HV 的 FK 输入保留各自来源范围。

同行筛查完整覆盖3.3.7 TSc与3.3.9 CC的主稿／审稿两对。
两项实际辅助临界结果分别是原临界 Xi_R=o(R^5) 与指定固定可和正场
单 current 全组件有限性。其符号、分母、条件化与限序不能替换本 unit
的 signed 应力或零场两源完整历史律。经典 unit3 的候选主稿全文筛查，
但 A_c>0 祖先链未核完整且缺单独独审，本批不采用。3.3.3 仅候选导航筛查。

## 5. 已付与未付边界

已付：有限局域二阶修正在原远隔 OS 范数的消失窗口与保留判据不变；
原无偏 FK 碎裂／外部重加权分解、真实恢复质量预算、完成图的准确平方偏置；
M0 下一个处处正 Schwartz 探针到整个 Gaussian 比较场的完整传递，
以及已证正幅度向某个固定 compact probe 的局部化。

未付：M0 和固定 c、Delta；所有实网格唯一非零极限；初始正四点幅度；
正宏观碎裂或恢复比例；原 GT27、共同非零 Ward 幅度、trace/Weyl、
完整 OS/clustering、光滑分离核、归一化二点和所有有限 Möbius/SCT。
大查询数只是必要尺度；平方偏置完成增益必须减掉 Var(S)/V；
孤立微观桥证书的失效不是实际方差损失消失。

没有数值模拟、穷举、证明助手或旧 checker 重跑。
失败尝试、未证明后续候选和操作失败后的恢复范围均被保留。
低频论坛交流只在成果不可变提交与全文回读以后进行；实际状态归入
[发布回执](../output/publication-batch-14.json) 与论坛记录，不将计划写作完成。
所有发布仅写本 unit，接续最新 main 并保留并发 peer／shared／本地成果。
