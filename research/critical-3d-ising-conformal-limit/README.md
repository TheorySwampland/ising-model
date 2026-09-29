# Non-Gaussian Conformal Scaling Limit of Critical 3D Ising

* [ENTRY.md](ENTRY.md)：研究入口。
* [input/](input/README.md)：题面、研究背景与输入来源。
* [output/status.md](output/status.md)：当前结果、条件性推导与尚未解决的目标。
* [work/research-ledger.md](work/research-ledger.md)：逐项要求、独立复核记录与后续方向。
* `work/`：完整推导、路线审计与失败尝试。

完整命题尚未证明或严格否定。已推导必要指数范围 \(1/2<\Delta_\sigma\leq3/4\)，并无条件构造出非零的归一化子序列场；题目要求的固定幂次归一化、完整极限、非高斯性与共形协变仍待证明。

[任意子序列协方差定理](work/arbitrary-tangent-covariance.md)证明了所有易感性或固定正测试函数方差归一化极限的两点各向同性和矩聚类。[高阶解析性定理](work/higher-point-analyticity.md)进一步将有限组格点镜面的反射正性与已有平移不变性和矩界结合，证明所有这些场的每阶相关函数在互不重合的点上实解析，无需先假定高阶旋转对称。[选定尺度的构造](work/radial-tangent-field.md)还保证一个没有协方差接触项的非零子序列场。以上结论均不确定极限唯一性。

[易感性增长改进](work/susceptibility-growth-refinement.md)给出无条件的 \(\chi_N/N^{4/3}\to\infty\) 及 \(b_a=o(a^{13/6})\)。[正质量谱表示](work/radial-mass-representation.md)刻画每个两点极限的非接触部分，并给出渐近常数为一的易感性尺度比较。[接触项判据](work/contact-white-noise-criterion.md)证明：排除所有接触项、排除归一化高斯白噪声子序列，以及最终一致的严格易感性倍增，三者等价；这些等价条件本身尚未证明。

[随机流 Hölder 比较](work/current-holder-transfer.md)已在有界热尺度内转移假设的高斯场极限及其全部矩。在明确的两点幂次上界下，[能量独立性](work/energy-independence.md)还证明该高斯自旋场与每个共同子序列中的归一化方向键能量场独立。[热倾斜成本审计](work/current-tilt-budget.md)则说明，同一事件与源质量信息上的优化 Hölder 比较及其有限复合，在现有方差消失尺度上退化为平凡界；这不是一般比较方法不可能性的结论。所需加权热响应不等式已有[独立随机流修复证明](work/current-hessian-bound.md)，不依赖仍待确认的更强累积量单调性。

在候选两点幂律假设下，[原始 IIC 端数二分](work/iic-end-dichotomy.md)把相邻根避让概率的正性等价为共同根并集具有唯一的两端无限分支，但尚未确定三维属于哪一端数情形。[联合占据反模型](work/joint-occupation-countermodel.md)表明，已有联合质量比较即使加上连通性和单端性也不够；该反模型不满足随机流的完整结构。删域响应、边界回归、归一化漂移与 Ward 消去的具体剩余估计及历史审计，见[当前结果](output/status.md)与[研究记录](work/research-ledger.md)。
