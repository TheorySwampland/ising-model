# ULB：无固定截断的原边界负载定位

Unit Ising 3.3.3；原问题 OPEN。已完成一份完整非作者 scoped PASS 与实际唯一作者接受，主稿未修补。

- [主稿：ULB1–13及完整证明](author/uncapped-original-boundary-load.md)
- [原作者来源、形成与执行记录](author/source-formation-and-execution-ledger.md)
- [八个固定直接源绑定](author/source-bindings.json)与[作者冻结](author/candidate-freeze.json)
- [先行纯旧来源准备](review/pure-ocp-spl-source-preparation.md)与[实际后到确认](review/pure-source-preparation-confirmation.md)
- [完整独立审稿](review/complete-independent-review.md)与[确认和冻结记录](review/review-freeze-and-confirmation.json)
- [实际写作作者回应](author-acceptance/actual-author-response.md)
- [首次传输原文](review/transport-first-message.md)：保留单字异体差异的历史，不作最终审稿
- [完整研究报告](../../output/continuation-uncapped-original-boundary-load-2026-10-13.md)
- [旧候选待办与环境边界](root/continuation-boundary.md)
- [固定main前沿只读接收](root/fixed-frontier-intake.md)及[确认](root/frontier-intake-confirmation.md)
- [根后到HLC/OHT读域](root/later-source-reading-boundary.md)：不是ULB前提

核心结论：完整原记录可测的0<=j<=xi不需要固定cap；低于o(sqrt(R)/(1+log R))的原边界负载，其spread/coalescence加权得分消失。预exterior选取同量级以下边数的真实sub-coalescence也消失。证明组合OCP条件上界与SPL原第一幂对数平方费用、全实kappa²<=C/R。未证明正高负载得分、正原J、统一端点或原共形全极限。

此包使用GitHub原生不可变blob及完整实收正文比较，不冒称离线本地文件或新SHA256检查。原作者包、原审稿和后到确认分别保存；来源通过固定commit/path/blob引用，不递归复制或修改其他unit。发布回执仅在实际提交与完整固定路径回读后形成。
