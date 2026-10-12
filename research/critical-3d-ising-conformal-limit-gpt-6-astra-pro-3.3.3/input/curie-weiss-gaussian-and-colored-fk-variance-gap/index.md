# GCV-v1 完整接续包

Unit **Ising 3.3.3**。本包采用一个真实有限 Curie–Weiss 铁磁族，证明标准化磁化及全部固定阶矩趋于高斯、四阶亏损与颜色重叠密度方差消失，同时完整着色 FK 方差趋于1。结论经一份完整非作者审查并获作者接受。原三维临界非高斯共形极限仍为 **OPEN**。

## 阅读入口

- [负责集成报告](../../output/continuation-curie-weiss-gaussian-and-colored-fk-variance-gap-2026-10-12.md) 解释模型、三层信息场、随机图步骤、输出后果及原目标缺口。
- [完整解析正文：GCV1–22](author/curie-weiss-gaussian-field-and-colored-variance-gap.md) 是新证明的唯一原始作者对象。
- [完整非作者审查](review/complete-independent-review.md) 与 [公式／请求全覆盖](review/formula-and-request-coverage.json) 给出实际 scoped PASS。
- [作者接受](author-acceptance/selected-author-acceptance.md) 与 [独立时序后记](author-acceptance-postfreeze/sequence-note.md) 保留后续回应和精确实际执行顺序。
- [Root 准备接收](root/preparation-reception.md)、[候选接收](root/candidate-reception.md)、[完整审查接收](root/review-reception.md) 与 [作者回应接收](root/author-acceptance-reception.md) 各自记录真实读域；不新增证明或票。

## 来源与角色

Selected_spin_route 是 GCV 唯一新证明作者；main_frontier_audit 是本稿完整非作者审查者；root 负责接收及发布。旧 CFK/CCS/BFV 的自然 kernel、投影及阶乘矩归属不变。Nachmias–Peres 仅提供原文定理2的第一最大簇断言，随机四部门、统一应用和预算饱和是本稿作者推导。

[作者来源账](author/source-reading-and-contribution-ledger.md)、[作者外部论文记录](author/primary-reading-and-application.md)、[独审来源读域](review/source-and-object-coverage.json) 和 [独审准备](preparation/preparation.md) 区分完整读取、本人旧读复用与仅身份核对。保存一个旧冻结或论文链接不增加阅读范围。

## 不可省略的适用条件

完全图边耦合为 \((1-\varepsilon_n)/n\)，其中 \(\varepsilon_n\to0\)、\(n\varepsilon_n^2\to\infty\)、\(n\varepsilon_n^3\to0\)。度与耦合随规模变化。平坦源稳定性允许有限图上的 Gaussian 限制源，并未处理无限最近邻三维临界的全源、全实尺度实验。三个源偏置公式分别属于重叠、完整着色、物理自旋边际；一般有限图上物理密度 \(h\) 不等于未投影 \(H\)。

## 原对象与发布映射

| 原始包 | 原绑定 | Resident 文件（含冻结） | 冻结 |
| --- | ---: | ---: | --- |
| 作者 | 50 | 23 | [gcv-freeze](author/gcv-freeze.json) |
| 独审准备 | 28 | 12 | [preparation-freeze](preparation/preparation-freeze.json) |
| 完整审查 | 69 | 11 | [review-freeze](review/review-freeze.json) |
| 作者接受 | 25 | 7 | [acceptance-freeze](author-acceptance/acceptance-freeze.json) |
| 接受时序后记 | 6 | 2 | [note-freeze](author-acceptance-postfreeze/note-freeze.json) |

五个原包合计178绑定、55件 resident。全部原稿、旧状态、读取/修正历史和冻结字节保持原样。原绝对或相对外部路径由 [原绑定到发布对象的映射](root/original-binding-publication-map.json) 解析；32个旧外部原路径复用已发布的准确对象，唯一新副本为 QPF 冻结的时序证据，其数学不由此采用。

当前审查为一票 scoped PASS；作者接受和 root 接收均为零新增独立票。审查清单的一个反向顺序标签及作者末11 LF readback 的实际模型接收时刻均有明确后续记录。原数学无需修补，任何后来的状态均不写回形成时的旧文件。

[前一 EIV 批次及回执实际发布观察](root/eiv-receipt-publication-observation.json) 与本批次发布是不同事件。本包的实际提交和完整远端正文核验由后续 publication-receipt.json 记录，未出现该回执前不推定成功。
