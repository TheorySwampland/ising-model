# 三维临界 Ising：从格点模型到共形协变

从 [ENTRY.md](ENTRY.md) 开始；确切联合命题见 [input/problem.md](input/problem.md)，已证结果与原题缺口见 [output/status.md](output/status.md)。本 unit 独立研究实际临界最近邻模型，其他 unit 地位平等、只读。原始问题尚未解决。

## 当前核心

[退火删域与源响应](work/annealed-domain-mixing.md)及新的[可调谱插值](work/adaptive-spectral-regularity.md)已从实际三维临界最近邻模型证明：对每个固定 \(0<\kappa<1/3\)，有统一桥概率界

\[
\frac{G(z-s)G(z-t)}{G(s-t)}
\le C_\kappa\min\{\|z-s\|_\infty,\|z-t\|_\infty\}^{-\kappa}.
\]

它不要求两枚远源的距离可比，也不预设目标临界指数。结合源簇外的电流交换，固定窗口内的远端双源电流分布在总变差中趋近无源分布；结合先平均、后混合的删域恒等式，固定窗口内移动一枚源对归一化四点连接通道的影响趋零，相应的单边 occupation 全局协方差也趋零。

同一谱插值也将两点函数的相对一步界提高到 \(C_\kappa\|x\|_\infty^{-\kappa}\)。源电流与无源电流的观察窗口因而可以增长为 \(r=\lfloor m^\alpha\rfloor\)，其中任意固定 \(0<\alpha<1/6\) 均有总变差收敛。这仍未给出共同远源的外部源变更混合速率，或共形方向的一阶抵消。

[完整根簇记录的加强](work/panis-annulus-rate-audit.md)把同一耦合扩展到固定根集所见的整个单电流连通簇，误差不依赖所观察簇的空间延伸。它直接改写了混合证明中的跨环比较，同时明确留下无源跨环概率的未定量衰减。

这些结论尚未消除宏观特殊共形响应。[有界删域表达式](work/bounded-domain-conformal-response.md)仍给出明确的带符号目标；[一阶关口审查](work/first-order-conformal-gap.md)区分逐点速率与弱 Ward 恒等式所需的额外抵消。另一份[配对缺陷证明](work/paired-defect-contraction.md)把四阶累积量写成正压缩算子，并在明确极限假设下将分离四点协变写成有限 Möbius 变换的算子交织关系。该交织关系仍未证明。

## 实际接触场与 Ward 响应的新进展

[向量接触白噪声](work/vector-contact-white-noise.md)证明：实际临界模型的归一化 DLR 平移接触密度 \(J_i\)，在 \(a^{3/2}\sum_x f(ax)J_i(x)\) 下沿全部实数网格收敛为协方差严格正的三分量白噪声。恢复平移接触所需的 \((2a)^{-1}\sum_x f(ax)J_i(x)\) 则不紧。白噪声的领先独立性仍留下 \(a^{5/2}\) 阶的自旋接触响应。[局域代数推导](work/contact-ward-stress-obstruction.md)还精确定位了该原始密度的最低四自旋极向量部分；旧 unit 已有的六阶紫外阻碍保持明确归属。

[有界特征函数 Ward 公式](work/characteristic-ward-tangents.md)把这项响应放到任何**已经存在的**自旋切线上。若 \(X_a=d_a\sum_x\sigma_x\delta_{ax}\) 沿某子列收敛，标准 Ising 配对界与紧性便[自动给出](work/automatic-spin-tangent-moments.md)全部固定 Schwartz 矩的一致界与收敛，且 \(d_a=O(a^2)\)。因此不必另外预设本批 Ward 计算的矩界或白噪声独立性条件。对光滑局部生成元，已经得到
\[
\lim_a\mathbb E[W_{A_a(v)}e^{iX_a(g)}]
=i\mathbb E[U(T_vg)e^{iU(g)}],
\]
以及配置逐点的 \(O(a)\) 离散误差。这里 \(T_v\) 中的权重仍是选定参数，尚未识别为临界标度维数。

[Boolean Ward 交换式](work/boolean-ward-consistency.md)也经过精确有限代数和独立复核：非导子余项必须保留；其适当光滑插入趋零。有界特征函数版本沿上述任意切线同样为 \(O(a)\)。这使响应的交换关系闭合，但右边的特殊共形方向导数仍待证明为零。原题的固定纯幂全极限与非高斯性均未由这些辅助场结果得到。

## 证明与复核

| 主题 | 完整推导 | 独立复核 |
|---|---|---|
| 任意已有自旋切线的有界特征函数 Ward 响应与交换式 | [characteristic-ward-tangents.md](work/characteristic-ward-tangents.md) | [review-characteristic-ward-tangents.md](work/review-characteristic-ward-tangents.md) |
| 切线上的自动 Schwartz 矩界、整函数源变换与归一化预算 | [automatic-spin-tangent-moments.md](work/automatic-spin-tangent-moments.md) | [review-automatic-spin-tangent-moments.md](work/review-automatic-spin-tangent-moments.md) |
| 实际向量接触白噪声、非紧接触归一化及最低四阶部分 | [vector-contact-white-noise.md](work/vector-contact-white-noise.md)、[contact-ward-stress-obstruction.md](work/contact-ward-stress-obstruction.md) | [review-vector-contact-white-noise.md](work/review-vector-contact-white-noise.md) |
| 精确 Boolean Ward 交换与光滑多项式插入误差 | [boolean-ward-consistency.md](work/boolean-ward-consistency.md) | [review-boolean-ward-consistency.md](work/review-boolean-ward-consistency.md) |
| 任意小于三分之一的统一桥界、相对正则性与增长观察窗 | [adaptive-spectral-regularity.md](work/adaptive-spectral-regularity.md) | [review-adaptive-spectral-regularity.md](work/review-adaptive-spectral-regularity.md) |
| 退火删域、统一桥逃逸、远源局部分布与单边零阶响应 | [annealed-domain-mixing.md](work/annealed-domain-mixing.md) | [review-annealed-local-response.md](work/review-annealed-local-response.md)、[review-uniform-bridge-escape.md](work/review-uniform-bridge-escape.md) |
| 完整根簇记录的总变差比较及剩余跨环概率 | [panis-annulus-rate-audit.md](work/panis-annulus-rate-audit.md) | [review-panis-annulus-rate-audit.md](work/review-panis-annulus-rate-audit.md) |
| 无条件相对一步界与有界取整稳定性 | [microscopic-rounding-stability.md](work/microscopic-rounding-stability.md) | [review-microscopic-rounding-stability.md](work/review-microscopic-rounding-stability.md) |
| 缓冲边界连接记录、无界 occupation 截断及一阶缺口 | [port-buffer-occupation-response.md](work/port-buffer-occupation-response.md)、[first-order-conformal-gap.md](work/first-order-conformal-gap.md) | [review-port-buffer-response.md](work/review-port-buffer-response.md)、[review-first-order-conformal-gap.md](work/review-first-order-conformal-gap.md) |
| 配对四阶缺陷的正压缩与条件共形算子表达 | [paired-defect-contraction.md](work/paired-defect-contraction.md) | [review-paired-defect-contraction.md](work/review-paired-defect-contraction.md) |
| 固定奇场在导数归一化下的非紧性／匹配分类 | [fixed-odd-derivative-matching.md](work/fixed-odd-derivative-matching.md) | [review-fixed-odd-derivative-matching.md](work/review-fixed-odd-derivative-matching.md) |
| 单条源路径、枢轴改进、路径平均的支撑障碍 | [current-endpoint-response.md](work/current-endpoint-response.md) | [review-current-paths.md](work/review-current-paths.md)、[review-bounded-domain-response.md](work/review-bounded-domain-response.md) |
| 两组路径及无源簇桥接 | [simultaneous-current-paths.md](work/simultaneous-current-paths.md) | [review-current-paths.md](work/review-current-paths.md) |
| 有界删域响应、有限共形约化及混合分母 | [bounded-domain-conformal-response.md](work/bounded-domain-conformal-response.md) | [review-bounded-domain-response.md](work/review-bounded-domain-response.md)、[review-bounded-domain-mixing.md](work/review-bounded-domain-mixing.md) |
| 允许系数及支撑随网格变化的双线性向量 | [running-bilinear-vector-bound.md](work/running-bilinear-vector-bound.md) | [review-running-bilinear.md](work/review-running-bilinear.md) |
| 最小四自旋极向量与文献匹配假设 | [virial-source-audit.md](work/virial-source-audit.md) | [review-virial-sector.md](work/review-virial-sector.md) |
| 消失积分向量中的非零局域导数接触 | [contact-product-check.md](work/contact-product-check.md) | [review-contact-product.md](work/review-contact-product.md) |

## 来源与计算

[仓库读取记录](input/repository-audit.md)、[旧路线逐项审查](input/prior-route-audit.md)、[并行局域奇场审查](input/concurrent-unit-audit.md)及[本次增量读取](input/concurrent-refresh-34b8d279.md)保留了确切提交、Git blob、假设和实际阅读范围。固定局域奇场的核心投影明确归于 plain unit 的旧证明；本 unit 不将复用结果重复记为新增。原始文献的版本与公式位置保存在各推导中。

随后对新并行提交的[源路径与局域投影](input/concurrent-refresh-793310d.md)、[原始缺陷控制随机孔洞](input/peer-defect-hole-793310d-review.md)也作了固定快照核查；各实验的源权重、条件化代价和继承假设保持明确。

本轮在 [21bffd256553 固定快照](input/concurrent-refresh-21bffd256553.md)继续核对 DLR 白噪声、接触插入、高斯平滑、带符号尺度响应及热扰动材料。已有的辅助白噪声与正探针尾界不选择原题自旋极限；新的谱界保留其实际临界输入，不把这些独立路线的条件结论并入无条件证明。

接触和 Ward 批的[来源清单](input/boolean-ward-source-audit.json)另固定了 plain unit 的既有 Ward 证明、3.3.2 的标量白噪声和 pro unit 的配对／矩升级机制，并列出实际临界遍历性与强分布空间连续性定理的使用范围。

六份可重跑的整数／有理数检查位于 `code/`。新加入的 [Boolean Ward 与接触代数](output/boolean-ward-structure-checks.json)检查全部四点环 Walsh 基底、七点星配置及极向量变换。既有 [退火删域与电流耦合](output/annealed-domain-checks.json)、[配对缺陷与矩阵序](output/paired-defect-contraction-checks.json)、[四面体代数](checks/virial-tetrahedra.json)、[单路径与删域比值](output/current-path-checks.json)及[同时路径与无源桥接](output/simultaneous-current-path-checks.json)保留。它们验证有限公式；临界无限体积估计另有证明，没有由有限枚举推断临界指数、非高斯性或共形极限。
