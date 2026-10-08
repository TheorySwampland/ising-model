# SP 接续批：稀疏揭示与森林广源的精确材料

Unit **Ising 3.3.3**。本包保存三个已完成审查的不同范围结果、原冻结来源、后冻结归属补记，以及新远端前沿的只读接入。原[完整联合题面](../problem.md)仍开放；本批研究报告见[SP 报告](../../output/continuation-sparse-observation-2026-10-08.md)，当前采用范围见[来源审计](../sparse-observation-source-audit.md)。

## 已采用的三个结果

| 结果 | 原串正文与完整审稿 | 准确范围 |
| --- | --- | --- |
| T3 | [正文](../../work/third-order-sparse-revelation-budget.md)、[完整非作者审稿](../../work/review-third-order-sparse-revelation-budget.md) | 原两副本法则、非负源、固定 incident-coupling bound、算子归一化；真实独立稀疏硬揭示的二阶和三阶系数均按 A 控制，常数不含窗口大小。 |
| FSR | [正文](../../work/forest-edge-source-sparse-revelation.md)、[完整非作者审稿](../../work/review-forest-edge-source-sparse-revelation.md) | 有限自由森林、同一条边两端点源；全部观测强度 t∈[0,1] 的 t²A/8 上界。此源的 δ≥1/2。 |
| FD | [正文](../../work/forest-even-variance-defect.md)、[完整非作者审稿](../../work/review-forest-even-variance-defect.md) | 任意有限自由森林和任意非零非负源；完整偶 allocation 方差不超过 2(√δ−δ)，包括 δ→0 的广源序列。 |

三个主稿与三个审稿的 canonical 副本均逐字等于各自冻结原文。原文中的待审语句是其冻结时的历史状态；当前采用由本页、审计和本批清单另行记录，未回写历史原文。

## 冻结包导航

| 包 | 入口 | 包含 freeze 的文件数 |
| --- | --- | ---: |
| T3 作者 | [freeze](t3/author/freeze.json) | 14 |
| T3 完整根审 | [freeze](t3/review/freeze.json) | 4 |
| T3 对新 CH 前沿的后冻结归属 | [补记](t3/postfreeze-ch/postfreeze-connected-hierarchy-attribution.md) | 6 |
| FSR 作者 | [freeze](fsr/author/freeze.json) | 17 |
| FSR 完整非作者审稿 | [freeze](fsr/review/freeze.json) | 6 |
| FSR 作者的旧树源全文接入 | [归属说明](fsr/postfreeze-author-tree-intake/intake-and-fsr-attribution.md) | 8 |
| FSR reviewer 的后冻结归属 | [补记](fsr/postfreeze-review-attribution/attribution-adoption.md) | 5 |
| ER 探索稿 | [正文](er/author/coordinate-erasure-comparison.md) | 17 |
| ER 对旧 EG/LG 的后冻结归属 | [补记](er/postfreeze-attribution/attribution-to-prior-channel-mechanisms.md) | 7 |
| FD 作者 | [freeze](fd/author/forest-even-variance-defect.freeze.json) | 9 |
| FD 完整根审 | [freeze](fd/review/freeze.json) | 4 |
| peer332 第77批 | [完整接入](peer332-batch77-intake/read-only-intake.md) | 11 |
| peer338/339 第03批的四件选择源 | [完整接入](peer338339-batch03-intake/read-only-intake.md) | 9 |
| 并发本 unit 第92批 | [完整接入](concurrent-plane-families-intake/read-only-intake.md) | 16 |

ER 包是保留来源与研究边界的探索档案，未单独作为新增、已独审的 channel-comparison 定理采用。EG/LG 的条件二元回归、Gaussian 指数方差界与逐坐标比较机制，WA 的二元输出代数及物理源预算、TP 的有限能量 Gram 方法、peer336 T3–T15 的完整树路径表示，均保持旧归属。新发表的 CH 已有直接 Gaussian/BSC 三阶公式；T3 的新增范围是实际硬揭示的分母和三点 Gram 逆预算。

## 执行与发布证据

三份新主稿共三次完整非作者审查，reviewer 为 root（T3、FD）及 new_unit_intake（FSR）。来源接入、作者侧材料准备和复制不增加审查票。本批没有运行数学程序、参数扫描或 checker replay。旧 peer 来源中记载的作者程序执行不是本批执行。

[VAR 实际发布回执](variance-publication-receipt.json)保存已完成的 dd0c272a 提交及65件不可变全文回读。[并发第92批导航差异](own92-navigation-diff.json)保存相对已发布 VAR 导航的纯插入核对；[原始来源状态补记](primary-source-status-note.md)只记外部论文的明确版本与选读范围，不复制论文正文。

原包中的 source 路径和相对链接保留其原始仓库语境；相邻 scope ledger 给出原 path/ref/blob。整件复制不等于整件语义阅读。后续 SP 发布必须重新核对 main 和完整树，保留所有原文件与并发成果，以非强制 expected_sha 更新，并在真实操作完成后记录全文回读。
