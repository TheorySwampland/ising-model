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

精确检查位于 [check/](check/)。现已用实际块方差得到非零子序列随机分布；该归一化尚未识别为题面的固定纯幂，子序列唯一性也未证明。宏观非高斯性仍需要固定几何上的四点亏损。其他 unit 只读，所有进展与原题各项量词的关系逐项保存在状态文档。
