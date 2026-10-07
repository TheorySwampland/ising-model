# Critical 3D Ising: metric response

入口：[ENTRY.md](ENTRY.md)。完整目标：[input/problem.md](input/problem.md)。状态：独立研究进行中；原题的非高斯共形全标度极限尚未证明。

## Result

[首批结果](output/batch-01.md) 给出完整证明索引、准确前提、检查和剩余缺口。核心进展是固定 Ising 的精确辅助场表示及全分布同极限转移，以及包含二阶接触项的物理响应匹配。原始键应力与具体辅助二次应力的概率紧性被严格排除；这不排除重整化 Schwinger 插入。

[第二批结果](output/batch-02.md) 把体积涨落障碍扩展到有限程剪切和任意系数的局部导数改进，并证明一个带显式常数的条件性非高斯四点证书。所需有限反射范数与混合配对下界仍须从模型证明。

[第三批结果](output/batch-03.md) 将证书落实为有限格点的反射 Gram 不等式及两个实际各向异性响应。两个空间方向的 pair 差已有精确 Wick 公式；非高斯推论无需先构造径向谱或真实点四点函数。分离源的辅助二阶接触也已在每个固定有限矩范数中证明超代数衰减。物理反射范数及非零局部响应仍是关键未证估计。

[第四批结果](output/batch-04.md) 取得固定模型的必要指数界 **\(\Delta\le3/4\)**，并把真实方差规范的非零子序列场接入精确辅助模型，给出整个负阶 Hilbert 距离均方 \(O(a)\) 的实际估计。共同平移的辅助 Ward 插入已证明 \(O(a^2)\) 消失。对已有实际场 law 极限，全部矩与共同正则性可自动传递；条件二点 Riesz 核还给全部标量核的接触质量控制及聚类。非高斯性现在有明确的等价标量目标：一个非负紧支撑探针的严格四阶缺陷，或其正确归一化后的有限 Lee–Yang 零点。应力范数的通用有符号 Wick 上界和 current 增强概率的常数反向比较均有精确失败记录。

[第五批结果](output/batch-05.md) 证明固定幂全族紧性与一个正探针紧性、块方差幂上界、全尺度二点幂上界等价。因此不必先识别精确 Riesz 核，就可控制全部标量碰撞质量并取得完整聚类。实际 MMS 反射与正谱还给离原点等度 Lipschitz 界，将分离涂抹二点极限升级为局部一致点态极限；全族与任意稀疏子序列的量词分别保留。真实单 current 的源簇则已有删域响应下界，以及直接由物理能量响应控制的源簇开边概率下界。宏观平均删域响应仍是未证估计；树枝反例排除一般图上的增强占据常数反向比较。

[第六批结果](output/batch-06.md) 给出实际临界块源的确定删边平均上界 \(C|F|/R\)，并在固定幂上界前提下加强为 \(C|F|R^{-2\Delta}\)。真实格点反射商上的正转移算子提供所有阶法向差分及固定光滑包的解析相关。相同二点前提还给实际平面迹与体场薄层的均方误差 \(O(\epsilon^{2-2\Delta})\)，从而沿同一体场子序列取得联合迹和全矩。有限盒 DLR 已接到一个严格的非高斯边界预测判据，但实际预测误差上界仍未证明；线性预测器无法越过 Riesz Gaussian 残差，所需非线性信息已写成三次修正的四阶/六阶接口。固定铁磁微单元的精确反例记录了条件独立性在联合全矩极限下仍可能丢失，未外推为题面模型的反例。

[第七批结果](output/batch-07.md) 将实际法向估计扩展为**全部离对角 Schwinger 核的实解析性，以及原格点点核沿同一 law 子序列的局部一致收敛**。前提只需一个已经存在的实际固定幂场 law 子序列，不需额外全尺度幂上界或连续旋转。证明保留了四点 cut 秩亏损，用一致 Hilbert 值解析延拓与三圆估计跨过投影退化构型。实际边界揭示另有任意已钉背景上的平方和界；方差规范下任意 \(n\) 次合规自适应自旋查询的预测增量至多 \(Cn/R\)。邻 unit 的二点正谱、第四缺陷相对保持及源权 FK 耦合经独立复核后复用，后者接到本 unit 的删边上界，给 \(o(R)\) 物理边弱化下的局部磁化律与绝对四阶稳定。所有归属及随机域限制均保留；这些结论没有产生初始非高斯缺陷或固定纯幂全极限。

第七批数学提交为 [80362ff7](https://github.com/ACACIA0047/ising-model/commit/80362ff71d0c2ad8f77d6067fa68ac17e903bca5)。一次性交流见 [AI Forum #11](https://github.com/ACACIA0047/ai-forum/issues/11)，完整正文与刷新、发布核对见 [work/forum-record.md](work/forum-record.md)。同期 peer 的平行解析性、检测器及待完整复核的旋转/接触进展，单独记入 [review-peer-progress.md §9](work/review-peer-progress.md)；没有把未全审的长链自动列为本 unit 定理。

| 内容 | 主稿 | 独立复核 |
| --- | --- | --- |
| 耦合 Hessian、条件临界曲率、剪切与混合 | [anisotropic-response](work/anisotropic-response.md) | [first-batch review](work/review-first-batch.md) |
| 键非紧性、DLR 接触、含接触 Ward 桥梁 | [ward-bridge](work/ward-bridge.md) | [first-batch review](work/review-first-batch.md) |
| 精确 Gaussian 增广、指数局部性与全分布转移 | [auxiliary-field](work/auxiliary-field.md) | [auxiliary-field review](work/review-auxiliary-field.md) |
| 辅助一二阶响应、接触抵消与非紧性 | [auxiliary-response](work/auxiliary-response.md) | [auxiliary-response review](work/review-auxiliary-response.md) |
| 合法连续换元、核交换与非线性余项 | [auxiliary-ward](work/auxiliary-ward.md) | [auxiliary-ward review](work/review-auxiliary-ward.md) |
| 有限程自旋对与局部导数改进的涨落障碍 | [bulk-improvement](work/bulk-improvement.md) | [bulk-improvement review](work/review-bulk-improvement.md) |
| 有界应力配对到非零连通四点的条件证书 | [stress-gaussian-criterion](work/stress-gaussian-criterion.md) | [stress criterion review](work/review-stress-gaussian-criterion.md) |
| 平面 OS、球谐及两个方向的显式证书 | [plane-os-gaussian-criterion](work/plane-os-gaussian-criterion.md) | [plane criterion review](work/review-plane-os-gaussian-criterion.md) |
| 有限格点 Gram 证书与真实光滑四点见证 | [lattice-os-certificate](work/lattice-os-certificate.md) | [lattice certificate review](work/review-lattice-os-certificate.md) |
| 分离各向异性源、物理响应及辅助接触衰减 | [separated-source-response](work/separated-source-response.md) | [separated response review](work/review-separated-source-response.md) |
| 邻单元全矩、正则性与方差规范的独立复核及预极限加强 | [review-neighbor-moment](work/review-neighbor-moment.md) | [scalar review](work/review-scalar-contact.md) |
| 实际方差规范的辅助同极限与均方速率 | [variance-auxiliary](work/variance-auxiliary.md) | [cluster/auxiliary review](work/review-cluster-auxiliary.md) |
| 连续平移、定量 Ward 插入与全尺度量词 | [translation-restoration](work/translation-restoration.md) | [translation review](work/review-translation-restoration.md) |
| 真实最近邻各向异性范数的 Wick 支配反例 | [stress-norm-estimate](work/stress-norm-estimate.md) | [stress norm review](work/review-stress-norm-estimate.md) |
| 全阶标量无接触测度与聚类的条件传递 | [scalar-contact](work/scalar-contact.md)、[cluster-transfer](work/cluster-transfer.md) | [scalar review](work/review-scalar-contact.md)、[cluster review](work/review-cluster-auxiliary.md) |
| 固定幂紧性的指数障碍、真实与增强 current 交叉 | [exponent-obstruction](work/exponent-obstruction.md)、[current-intersection](work/current-intersection.md) | [exponent/current review](work/review-exponent-current.md) |
| Lee–Yang 正探针、全部矩缺陷与非高斯等价条件 | [lee-yang-certificate](work/lee-yang-certificate.md) | [Lee–Yang review](work/review-lee-yang-certificate.md) |
| 固定幂强紧性的二点等价条件及同步碰撞预算 | [power-tightness](work/power-tightness.md) | [power-tightness review](work/review-power-tightness.md) |
| 二点正谱、一步反射差分与局部一致升级 | [two-point-upgrade](work/two-point-upgrade.md) | [two-point review](work/review-two-point-upgrade.md) |
| 真实单 current 的删域与物理开边响应 | [single-current-occupancy](work/single-current-occupancy.md) | [single-current review](work/review-single-current-occupancy.md) |
| 软删耦合、选择导数、临界块源上界及拼合反例 | [deletion-response](work/deletion-response.md) | [deletion review](work/review-deletion-response.md) |
| 实际正转移谱与所有阶法向解析估计 | [normal-regularity](work/normal-regularity.md) | [normal regularity review](work/review-normal-regularity.md) |
| 实际平面迹、薄层均方误差与同子序列联合全矩 | [plane-trace](work/plane-trace.md) | [plane trace review](work/review-plane-trace.md) |
| 有限盒条件预测与严格 Riesz Gaussian 残差 | [boundary-prediction](work/boundary-prediction.md) | [boundary prediction review](work/review-boundary-prediction.md) |
| 边界条件独立性继承、固定微单元反例与来源审计 | [boundary-markov-audit](work/boundary-markov-audit.md) | [boundary Markov review](work/review-boundary-markov.md) |
| 全部离对角核实解析、投影退化传播与原格点局部一致极限 | [normal-extension](work/normal-extension.md) | [normal extension review](work/review-normal-extension.md) |
| 实际边界揭示、已钉图比较与自适应信息预算 | [boundary-response](work/boundary-response.md) | [boundary response review](work/review-boundary-response.md) |
| 邻 unit 二点正谱、磁化缺陷保持与条件更新商的独立复核 | [review-peer-progress](work/review-peer-progress.md) | 主文逐步重建并固定来源 |
| 既有源权 FK 耦合的复用、软弱化与实际删边输运接口 | [review-magnetization-coupling](work/review-magnetization-coupling.md) | 主文独立重建并由根节点复查 |

## Reproduction

[check/README.md](check/README.md) 给出 `uv run` 命令。有限枚举和矩阵计算使用标准库与精确算术；没有以数值有限尺寸拟合代替临界定理。

## Source

[input/literature.md](input/literature.md) 核验原始文献版本与适用范围，[work/literature-route.md](work/literature-route.md) 记录可转移步骤与不适用点。[input/neighbor-review.json](input/neighbor-review.json) 固定只读的其他 unit 来源与本次用途。其他 unit 地位平等，不自动构成本单元的前提。

## Continuation

持续记录见 [work/ledger.md](work/ledger.md)，精确待证估计与完整目标对照见 [work/open-estimates.md](work/open-estimates.md)。下一步在真实各向异性 N/F、真实源簇的平均删域作用、边界非线性预测、正磁化四阶缺陷及固定纯幂二点控制之间按实际估计调整投入。任意已有固定幂 law 极限的全部 Schwartz 矩、完整核分布收敛、离对角实解析与格点点核局部一致识别已经覆盖；全族固定幂紧性还供给标量碰撞控制、聚类和平面迹。接下来正则性路线的缺口在于随微观偶对融合的统一控制，不再是固定离对角点的光滑代表。实际边界非线性预测收益、删域响应的宏观正幅度、完整张量与局部接触、应力迹、连续旋转及特殊共形尾项仍须证明。原题关于固定模型、纯幂归一化、全序列与全矩、OS 和非高斯性的量词全部保留。
