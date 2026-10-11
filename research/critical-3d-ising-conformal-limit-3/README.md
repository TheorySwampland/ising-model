# 三维临界 Ising 共形极限

研究对象是 [ENTRY](ENTRY.md) 和 [固定题面](input/problem.md) 指定的完整联合命题。**命题仍未证明，也未被严格否定；研究目标保持不变。**

2026-10-12 首批得到原模型四阶亏损的增强下界，并给出归一化、边界响应和球面共形响应的具体判据。完整推导、继承范围和未解前提见 [当前状态](output/status.md)。

* [原态分块下界](work/current-route.md)：精确证书 \(\delta\ge 2(1-B)^3/(9A^2)\)，以及无条件的 \(\delta_NW_N^2/V_N\to\infty\)；这仍不保证 \(\liminf\delta_N>0\)。
* [边界与尺度记录](work/boundary-record.md)：若原 wired-boundary 比率有界，则在明确的正密度尺度族上有非高斯 tangent，不预设临界指数。
* [二点归一化](work/scaling-route.md)：两个 Gaussian 方差比值决定完整归一化协方差；原轴向二点函数的可和曲率缺陷足以给出固定纯幂幅度。两个判据的实际前提仍未证明。
* [奇偶聚类](work/conformal-route.md)：有限图 current 不等式给出偶、奇观测不同的衰减速率；极限速率以 Riesz 协方差为前提。
* [球面 Ward 判据](work/spherical-ward.md)：保留原格点源的 \(S^3\) 紧化和一致截断误差，将缺失的共形对称写成可数个光滑源响应的消失条件。
* [磁形变代价](work/magnetic-route.md)：精确量化临界二次倾斜的原律重叠，并证明有限秩形变的 Gaussian/渐近奇异阈值。倾斜律的非高斯性没有被移用于原律。

本批以探索和完整推导为主，没有新增独立复核流程；“已证明”指正文给出的论证范围，不代表形式化认证。其它研究单元只读。
