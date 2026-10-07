# Critical 3D Ising: metric response

入口：[ENTRY.md](ENTRY.md)。完整目标：[input/problem.md](input/problem.md)。状态：独立研究进行中；原题的非高斯共形全标度极限尚未证明。

## Result

[首批结果](output/batch-01.md) 给出完整证明索引、准确前提、检查和剩余缺口。核心进展是固定 Ising 的精确辅助场表示及全分布同极限转移，以及包含二阶接触项的物理响应匹配。原始键应力与具体辅助二次应力的概率紧性被严格排除；这不排除重整化 Schwinger 插入。

[第二批结果](output/batch-02.md) 把体积涨落障碍扩展到有限程剪切和任意系数的局部导数改进，并证明一个带显式常数的条件性非高斯四点证书。所需有限反射范数与混合配对下界仍须从模型证明。

| 内容 | 主稿 | 独立复核 |
| --- | --- | --- |
| 耦合 Hessian、条件临界曲率、剪切与混合 | [anisotropic-response](work/anisotropic-response.md) | [first-batch review](work/review-first-batch.md) |
| 键非紧性、DLR 接触、含接触 Ward 桥梁 | [ward-bridge](work/ward-bridge.md) | [first-batch review](work/review-first-batch.md) |
| 精确 Gaussian 增广、指数局部性与全分布转移 | [auxiliary-field](work/auxiliary-field.md) | [auxiliary-field review](work/review-auxiliary-field.md) |
| 辅助一二阶响应、接触抵消与非紧性 | [auxiliary-response](work/auxiliary-response.md) | [auxiliary-response review](work/review-auxiliary-response.md) |
| 合法连续换元、核交换与非线性余项 | [auxiliary-ward](work/auxiliary-ward.md) | [auxiliary-ward review](work/review-auxiliary-ward.md) |
| 有限程自旋对与局部导数改进的涨落障碍 | [bulk-improvement](work/bulk-improvement.md) | [bulk-improvement review](work/review-bulk-improvement.md) |
| 有界应力配对到非零连通四点的条件证书 | [stress-gaussian-criterion](work/stress-gaussian-criterion.md) | [stress criterion review](work/review-stress-gaussian-criterion.md) |

## Reproduction

[check/README.md](check/README.md) 给出 `uv run` 命令。有限枚举和矩阵计算使用标准库与精确算术；没有以数值有限尺寸拟合代替临界定理。

## Source

[input/literature.md](input/literature.md) 核验原始文献版本与适用范围，[work/literature-route.md](work/literature-route.md) 记录可转移步骤与不适用点。[input/neighbor-review.json](input/neighbor-review.json) 固定只读的其他 unit 来源与本次用途。其他 unit 地位平等，不自动构成本单元的前提。

## Continuation

持续记录见 [work/ledger.md](work/ledger.md)。下一步应对完整张量探针证明统一的含接触 Ward 余项界，并分别处理局部迹、改进和特殊共形的无穷远误差；辅助表示本身不使这些余项趋零。原题关于指数区间、固定幂归一化、全序列与全矩、OS 和非高斯性的量词全部保留。
