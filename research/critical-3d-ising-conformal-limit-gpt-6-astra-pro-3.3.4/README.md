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

精确检查位于 [check/](check/)。实际块方差归一化已得到非零子序列随机分布；每个极限均混合，Schwinger 分布满足聚类，其两点函数离对角局部 Lipschitz，并有精确的固定比例尺度轨道。固定有限组正测试函数的跨块 Wick 分母在同一组实际临界尺度上有正下界；真实反射半空间的偶投影已有二次上界。

仍缺的是在同一组实际尺度和固定几何中取得 Wick 阈值以下的严格偶响应收益，或其他宏观四点下界机制，以及全场唯一性、固定纯幂幅度、完整旋转与共形性。反射 Gram 比较的方向、可能接触项和慢变化幅度分别保存在证明与失败记录中，未被省略。其他 unit 只读，所有进展与原题各项量词的关系逐项保存在状态文档。
