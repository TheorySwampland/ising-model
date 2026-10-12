# BFV-v1：边界分量与原 colored-FK 方差

Unit **Ising 3.3.3**。原题 **OPEN**。本索引给出原冻结候选、完整独审、作者接受和实际发布接收的精确入口；形成时状态保留，不反向修改历史字节。

| 对象 | 内容与身份 |
| --- | --- |
| [作者主稿](author/boundary-fragments-and-the-original-colored-fk-variance-budget.md) | selected 独立新proof作者；343 LF，24编号式及全部证明；SHA256 `e394f66cf222b9e40353c3b31c33a00aa93919d8fd3831e4824eec23407e25c6`。 |
| [作者freeze](author/bfv-freeze.json) | 46绑定/47文件；SHA256 `3eefcfb2f639cd24a95e95e844b513cd96c31a25eca2934c5f9d57a00935bc16`。 |
| [候选前准备](preparation/preparation-freeze.json) | source_response 实际旧源准备43绑定/44文件；SHA256 `92de136e671a29e5743fe40f97e2475af3221829448010e65878e1a06fa5c29f`。 |
| [完整独审](review/complete-independent-review.md) | source_response 的唯一 BFV 完整非作者票；163 LF，PASS within stated scope，0必改/阻塞/未解/修补；SHA256 `c999ab3d4fec2e9673fbb8771e6c2d3a90bcc12f348696ba5fa2dff751244988`。 |
| [完整覆盖](review/formula-and-request-coverage.json) | 24式、23连续正文组、10组请求；不是部分审稿。 |
| [审查freeze](review/review-freeze.json) | 194绑定/128 resident；SHA256 `9adba01d39697c21c5a9aab1c3b15d7c4c5af6970e5ec7dab5ae37ba3d51a995`。 |
| [作者接受](author-acceptance/selected-author-acceptance.md) | 实际全文接收后接受，0新增票、0修补；12 LF。 |
| [接受freeze](author-acceptance/acceptance-freeze.json) | 25绑定/9 resident；SHA256 `fb9e7ed902f3cecdeb3701df2ce40eae1b9a9bb7b353c846e8b69c40e3b8c8d9`。 |
| [Root完整接收](root/review-reception.md) / [作者接受接收](root/author-acceptance-reception.md) | 接收和来源核验各按明示实际范围，root不增加BFV proof或review票。 |
| [Root freeze](root/reception-freeze.json) | 20绑定/21文件；SHA256 `d2b2378d4ffcc0a53d6a1e44e34c168ea7ccc005cf7eed9127d821c6511be08c`。 |
| [原绑定映射](root/original-binding-publication-map.json) | 原308绑定，241本批引用/67未变已发布引用；旧绝对路径manifest保留原字节。 |
| [准备执行](root/publication-preparation-execution.md) / [并发观察](root/publication-preparation-observation.json) | 当前实际读域、失败恢复、元数据行为与最新树观察；无数学程序、无收到helper执行。 |
| [先前BCR发布回执观察](root/preceding-bcr-receipt-publication-observation.json) | 已实际核回的BCR143文件和其回执提交619784de，作为本批之前的真实记录。 |
| [本批映射清单](source-manifest.json) | 精确发布路径、原字节身份与可逆导航追加；发布后结果另记。 |

本批证明 \(E_P\kappa=\operatorname{Var}_{\mathcal B_G}\rho\)，在同一真实 \(Z=jW_E/\lambda\) 下支付边界对角项，给出根响应上界及固定正质量/正响应前提下的必要方差下限。未证明正响应、未选择方差正下限/塌缩、完整池或最优预测上界、固定纯幂唯一非高斯共形极限。完整条件、限序、来源与非结论见[接续报告](../../output/continuation-boundary-fragments-and-original-colored-variance-2026-10-12.md)。

原目录中的 helper 只是其来源和执行历史的惰性证据，不应被当成数学验证。收到的绝对路径指向原会话workspace；按明确原绑定映射定位本仓库精确对象，不重写freeze。EIV freeze的唯一外部副本只证明接受时序，未递归采用其候选。各unit地位平等，13个peer unit及共享路径均只读。
