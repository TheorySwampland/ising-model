# 三维临界 Ising 共形极限

研究对象是 [ENTRY](ENTRY.md) 和 [固定题面](input/problem.md) 指定的完整联合命题。**命题仍未证明，也未被严格否定；研究目标保持不变。**

2026-10-12 第二批给出原态磁实验的微观分隔网恢复定理、实际边界响应的限制、原轴向曲率预算，以及完整球面源的 current 响应。完整推导、继承范围和未解前提见 [当前状态](output/status.md)。

* [分隔网的信息](work/separator-information.md)：占源盒体积比例趋零的观测网，可恢复 \(T_N^2=o(\chi_N)\) 范围内的全部磁实验；同一个原态非线性条件均值也足够。没有推出光滑连续场的 Markov 性。
* [实际边界响应](work/boundary-response.md)：保留物理外部的指数响应，排除平均条件均值替代 plus 上界的捷径，并给出正分配与大缓冲区的准确代价。
* [轴向曲率预算](work/axial-response.md)：从原二点函数得到精确可望远镜求和的曲率预算和无指数前提的限制，仍未证明幅度所需的可和误差。
* [完整球面响应](work/spherical-response.md)：根 current 的源点数给出全阶 Ward 余项；普适正包络趋零会强迫 Gaussian，而非支付相互作用场的带符号抵消。
* [空间形变代价](work/spatial-tilt.md)：原临界态上的远处大量弱键形变，可以使整个自旋律渐近分离而保持完整场的弱度量和固定矩。空间远离是必要范围，不能据此移除源区域内的形变。

首批的原模型下界和判据继续保留：

* [原态分块下界](work/current-route.md)：精确证书 \(\delta\ge 2(1-B)^3/(9A^2)\)，以及无条件的 \(\delta_NW_N^2/V_N\to\infty\)；这仍不保证 \(\liminf\delta_N>0\)。
* [边界与尺度记录](work/boundary-record.md)：若原 wired-boundary 比率有界，则在明确的正密度尺度族上有非高斯 tangent，不预设临界指数。
* [二点归一化](work/scaling-route.md)：两个 Gaussian 方差比值决定完整归一化协方差；原轴向二点函数的可和曲率缺陷足以给出固定纯幂幅度。两个判据的实际前提仍未证明。
* [奇偶聚类](work/conformal-route.md)：有限图 current 不等式给出偶、奇观测不同的衰减速率；极限速率以 Riesz 协方差为前提。
* [球面 Ward 判据](work/spherical-ward.md)：保留原格点源的 \(S^3\) 紧化和一致截断误差，将缺失的共形对称写成可数个光滑源响应的消失条件。
* [磁形变代价](work/magnetic-route.md)：精确量化临界二次倾斜的原律重叠，并证明有限秩形变的 Gaussian/渐近奇异阈值。倾斜律的非高斯性没有被移用于原律。

本单元以探索和完整推导为主，没有新增独立复核流程；“已证明”指正文给出的论证范围，不代表形式化认证。其它研究单元只读。
