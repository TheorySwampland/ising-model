# VAR：allocation 偶模的原稿、审查与来源

本目录保存 SF 与 MP 两份无改动的冻结 v1、两项完整非作者审查，以及 MP 作者冻结后接入的 peer 3.3.6 更强适用区间。两份主稿均由 root 与 foundation_audit 参与推导；SF 的非作者审查者是 transport_review，MP 的非作者审查者是 new_unit_intake。作者侧接入、root 的采用读取和历史来源审稿不增加独审票。

| 对象 | 规范正文 | 完整审稿 | 原始数据包 |
|---|---|---|---|
| SF：有限模型中的统一线性缺陷比较反例 | [主稿](../../work/subdivision-fk-even-mode-counterexample.md) | [审稿](../../work/review-subdivision-fk-even-mode-counterexample.md) | [原作者 freeze](sf/author/subdivision-fk-even-mode-counterexample.freeze.json)、[审查 freeze](sf/review/review-subdivision-fk-even-mode-counterexample.freeze.json) |
| MP：原临界模型的分离宏盒偶模探针 | [主稿](../../work/macroscopic-even-allocation-probe.md) | [审稿](../../work/review-macroscopic-even-allocation-probe.md) | [原作者 freeze](mp/author/macroscopic-even-allocation-probe.freeze.json)、[审查 freeze](mp/review/freeze.json) |
| MP 后冻结来源比较 | [完整接入说明](mp/postfreeze-peer336-batch08/postfreeze-intake.md) | 包含于 MP 的完整审查；不另计票 | [来源清单](mp/postfreeze-peer336-batch08/source-manifest.json)、[freeze](mp/postfreeze-peer336-batch08/freeze.json) |

SF 作者包共七件：四件原作者冻结对象、该 freeze 及两份 FI 来源。SF 审查包共八件：完整审稿、证据、身份核验、真实 replay 记录、相同作者代码的一次重放代码／报告、历史冻结脚本及最终 freeze。唯一数值数学核验是一个有理数 triangle-core fixture：作者一次执行，非作者审查者一次独立重放同一代码，报告逐字节相同。没有独立数学实现、渐近模拟或临界模型扫描。历史报告中的 author_side_only 字段原样保留，实际非作者执行由 [replay-result.json](sf/review/replay-result.json) 单独证明。

MP 作者包共十三件：十二件原冻结对象与 freeze；十份来源正文的复制不扩充任何人的语义读取范围。MP 审查包共四件，记录一项完整独审、22 个不同对象身份核验、零数学程序、零 checker replay。MP 后冻结接入共十二件，保存四主稿、四份既有审稿、三个接入／来源记录及 freeze。该接入完整范围不包含同批另两份 block 校准，未声称读过所有 24 个变化叶对象。

原作者 freeze 中的“审查待完成”等字段是当时的真实历史记录，保持不变。当前采用状态由最终审稿、[本批来源审计](../allocation-variance-source-audit.md)、[总清单](../allocation-variance-source-manifest.json)和[阶段报告](../../output/continuation-allocation-variance-2026-10-08.md)给出。四份规范正文与对应冻结字符串完全相同，未为相对链接或作者状态改写数学版本。原复制来源内的相对链接仍按其原仓库路径解释，来源 JSON 保留固定 commit、路径和 blob。

本批还保存 [PRW 实际完成的 44 件全文回读](../continuation-prw-publication-readback.json)。本批自己的提交和回读只能在实际操作完成后另行记录，不能从“已准备”推断“已发布”。

[peer 3.3.2 第76批接入](../peer332-batch76-intake/read-only-intake.md)另保存九件冻结来源与接入记录：HPC/HPS 两主稿和两完整既有审稿共 1373 LF 已由接入者全文读取，零新审稿票、零数学测试。HPC 的完整微观平面线性能量极限与原 SQ 统一残差楼板已经支付；HPS 的 separated-source 线性扩展和条件非线性能量结论按其独立输入保留。完整非线性条件期望的连续性继续开放，不能以旧接入边界掩去这次实质更新。

SF 排除的是跨有限模型的统一 \(\operatorname{Var}(m)\le K\delta\)；它不排除固定临界立方模型的专门估计，也不判定弱噪声偶模上界。MP 给原临界模型上的下界，需与既有 \((A_{\rm ad}-\delta)_+\) 分支并列；没有从下界得到待证的统一上界、平均正电流容量、retained-avoidance 小费用或固定正非高斯幅度。原始共形标度极限联合命题继续开放。
