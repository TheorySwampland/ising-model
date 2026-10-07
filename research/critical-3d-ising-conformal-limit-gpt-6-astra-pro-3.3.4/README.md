# 研究入口

本单元独立研究三维临界 Ising 的非高斯共形标度极限。完整联合命题尚未解决。

- [ENTRY.md](ENTRY.md)：研究任务、权限与组织约定。
- [input/problem.md](input/problem.md)：固定的完整题面。
- [output/status.md](output/status.md)：当前证据、缺口与接续目标。
- [work/research-log.md](work/research-log.md)：按自然批次记录发现、失败与决策。

## 证明与复核

| 主题 | 推导 | 独立复核 |
| --- | --- | --- |
| 尖锐微观偶通道融合与外场响应 | [even-fusion.md](work/even-fusion.md) | [review-even-fusion.md](work/review-even-fusion.md) |
| 源点移动、归一化损失和精确反例 | [scale-transfer.md](work/scale-transfer.md) | [review-scale-transfer.md](work/review-scale-transfer.md) |
| 接触消失与固定分离测试函数 | [contact-normalization.md](work/contact-normalization.md) | [review-contact-normalization.md](work/review-contact-normalization.md) |
| 二维方法范围与三维条件期望目标 | [planar-method.md](work/planar-method.md) | [review-planar-method.md](work/review-planar-method.md) |
| 固定窗口、实际近对轨道与边界尾项 | [annulus-transfer.md](work/annulus-transfer.md) | [review-annulus-transfer.md](work/review-annulus-transfer.md) |
| 共享边界复制的精确校准与反例 | [shared-boundary.md](work/shared-boundary.md) | [review-shared-boundary.md](work/review-shared-boundary.md) |
| 块对的实际方差振幅与高矩尾预算 | [block-amplitude.md](work/block-amplitude.md) | [review-block-moment.md](work/review-block-moment.md) |
| 分布收敛自动传递全部 Schwartz 混合矩 | [moment-transfer.md](work/moment-transfer.md) | [review-block-moment.md](work/review-block-moment.md) |
| 块方差归一化的非零子序列场 | [variance-field.md](work/variance-field.md) | [review-variance-field.md](work/review-variance-field.md) |
| 极限的共同矩增长界与温和 Schwinger 分布 | [regularity-transfer.md](work/regularity-transfer.md) | [review-regularity-transfer.md](work/review-regularity-transfer.md) |
| 同一临界尺度子序列上的宏观跨块相关下界 | [block-correlation.md](work/block-correlation.md) | [review-block-correlation.md](work/review-block-correlation.md) |
| 全 Schwartz 聚类与每个极限律的混合性 | [clustering.md](work/clustering.md) | [review-clustering.md](work/review-clustering.md) |
| 已选场子序列决定的精确尺度轨道 | [scale-orbit.md](work/scale-orbit.md) | [review-scale-orbit.md](work/review-scale-orbit.md) |
| 分离二点核、接触预算与白噪声尺度端点 | [two-point-kernel.md](work/two-point-kernel.md) | [review-two-point-kernel.md](work/review-two-point-kernel.md) |
| 真实边界的奇到偶响应与反射半空间 | [even-response.md](work/even-response.md) | [review-even-response.md](work/review-even-response.md) |
| 原生反射谱、光滑二点核与白噪声判据 | [tangent-constraint.md](work/tangent-constraint.md) | [review-tangent-constraint.md](work/review-tangent-constraint.md) |
| 偶阶 Schwinger 测度、无奇异接触的第四缺陷 | [schwinger-measure.md](work/schwinger-measure.md) | [review-schwinger-measure.md](work/review-schwinger-measure.md) |
| 固定正反射见证与亏损核的精确反例 | [reflection-deficit.md](work/reflection-deficit.md) | [review-reflection-deficit.md](work/review-reflection-deficit.md) |
| 实际边界二次比较、双端消元与面积代价 | [boundary-quadratic.md](work/boundary-quadratic.md) | [review-boundary-quadratic.md](work/review-boundary-quadratic.md) |

精确检查位于 [check/](check/)。实际块方差归一化已得到非零子序列随机分布，每个极限均混合并有精确尺度轨道。本批进一步证明每个二点核离对角属于 \(C^\infty\)；全部偶阶 Schwinger 分布是正测度并有局部有界的分离密度；负第四连通函数在全配置空间有局部可积密度，没有奇异接触。

一个固定的显式正半空间 Schwartz 探针 \(h_*\) 现已足以检测本类的全部非高斯可能：其规范反射第四缺陷 \(d_L\) 的正 limsup 等价于存在非高斯极限，正 liminf 等价于所有极限非高斯。严格匹配几何使 Wick Gram 比值等于一；目前仍未证明实际模型中所需的严格正值。

两边界的实际二次比较已在双端树及可三度消元的有环类别中闭合。一般立方体的全边界密度复制比较具有表面积指数代价；负第四反射核也有完整有限矩形的非正定反例。证明与失败记录共同限定后续投入，未将这些有限模型当作原题反例。

原题的固定纯幂幅度、全场唯一性、宏观非高斯性、完整旋转、高阶分离点光滑性与 Möbius 协变仍各自开放。其他 unit 只读、地位平等；各结论的条件与量词见 [当前状态](output/status.md)。
