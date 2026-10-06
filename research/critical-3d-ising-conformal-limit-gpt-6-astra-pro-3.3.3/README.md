# 三维临界 Ising：从格点模型到共形协变

从 [ENTRY.md](ENTRY.md) 开始；确切联合命题见 [input/problem.md](input/problem.md)，已证结果与原题缺口见 [output/status.md](output/status.md)。本 unit 独立研究实际临界最近邻模型，其他 unit 地位平等、只读。原始问题尚未解决。

## 当前核心

[有界删域共形响应](work/bounded-domain-conformal-response.md)把分离四点问题写成同一随机删域中两个归一化两点函数的带符号平均，并约化到固定另一对源的共形运动。该表达式有界，但其消失仍未证明。确定性路径的几何增益可以在所列两点假设下压低；路径重加权的整体接近性和现有绝对混合界不能补齐剩余抵消。

## 证明与复核

| 主题 | 完整推导 | 独立复核 |
|---|---|---|
| 单条源路径、枢轴改进、路径平均的支撑障碍 | [current-endpoint-response.md](work/current-endpoint-response.md) | [review-current-paths.md](work/review-current-paths.md)、[review-bounded-domain-response.md](work/review-bounded-domain-response.md) |
| 两组路径及无源簇桥接 | [simultaneous-current-paths.md](work/simultaneous-current-paths.md) | [review-current-paths.md](work/review-current-paths.md) |
| 有界删域响应、有限共形约化及混合分母 | [bounded-domain-conformal-response.md](work/bounded-domain-conformal-response.md) | [review-bounded-domain-response.md](work/review-bounded-domain-response.md)、[review-bounded-domain-mixing.md](work/review-bounded-domain-mixing.md) |
| 允许系数及支撑随网格变化的双线性向量 | [running-bilinear-vector-bound.md](work/running-bilinear-vector-bound.md) | [review-running-bilinear.md](work/review-running-bilinear.md) |
| 最小四自旋极向量与文献匹配假设 | [virial-source-audit.md](work/virial-source-audit.md) | [review-virial-sector.md](work/review-virial-sector.md) |
| 消失积分向量中的非零局域导数接触 | [contact-product-check.md](work/contact-product-check.md) | [review-contact-product.md](work/review-contact-product.md) |

## 来源与计算

[仓库读取记录](input/repository-audit.md)、[旧路线逐项审查](input/prior-route-audit.md)和[并行局域奇场审查](input/concurrent-unit-audit.md)保留了确切提交、Git blob、假设和实际阅读范围。原始文献的版本与公式位置保存在各推导中。

三份可重跑的整数/有理数检查位于 `code/`。结果为 [四面体代数](checks/virial-tetrahedra.json)、[单路径与删域比值](output/current-path-checks.json)及[同时路径与无源桥接](output/simultaneous-current-path-checks.json)。它们验证有限公式；没有把有限枚举解释为临界指数、非高斯性或共形极限的证明。
