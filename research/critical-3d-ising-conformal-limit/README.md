# Non-Gaussian Conformal Scaling Limit of Critical 3D Ising

* [ENTRY.md](ENTRY.md)：研究入口。
* [input/](input/README.md)：题面、研究背景与输入来源。
* [output/status.md](output/status.md)：当前结果、条件性推导与尚未解决的目标。
* [work/research-ledger.md](work/research-ledger.md)：逐项要求、独立复核记录与后续方向。
* `work/`：完整推导、路线审计与失败尝试。

完整命题尚未证明或严格否定。已推导必要指数范围 \(1/2<\Delta_\sigma\leq3/4\)，并无条件构造出非零的归一化子序列场；题目要求的固定幂次归一化、完整极限、非高斯性与共形协变仍待证明。

[任意子序列协方差定理](work/arbitrary-tangent-covariance.md)证明了所有易感性或固定正测试函数方差归一化极限的两点各向同性和矩聚类。[格点高阶收敛定理](work/lattice-higher-point-convergence.md)进一步证明：沿任一场收敛子序列，每阶归一化格点相关函数在分离配置的紧集上一致收敛。极限函数由[有限镜面解析性](work/higher-point-analyticity.md)及其[定量版本](work/quantitative-higher-analyticity.md)控制，复解析邻域半径至少为最小点间距的固定倍数，无需先假定高阶旋转对称。[选定尺度的构造](work/radial-tangent-field.md)还保证一个没有协方差接触项的非零子序列场。以上结论均不确定极限唯一性。

[易感性增长改进](work/susceptibility-growth-refinement.md)给出无条件的 \(\chi_N/N^{4/3}\to\infty\) 及 \(b_a=o(a^{13/6})\)，新的[环域改进](work/annular-growth-refinement.md)还给出一致的 \(|x|_\infty^2G(x)\to\infty\)。[正质量谱表示](work/radial-mass-representation.md)刻画每个两点极限的非接触部分。[接触项判据](work/contact-white-noise-criterion.md)证明：排除所有接触项、排除归一化高斯白噪声子序列，以及最终一致的严格易感性倍增，三者等价；这些等价条件本身尚未证明。一个[固定高斯格点比较场](work/lattice-mixture-plateau.md)满足已列明的协方差约束，包括原始反射下界，却仍有白噪声子序列，说明还需额外的 Ising 信息。

[随机流 Hölder 比较](work/current-holder-transfer.md)已在有界热尺度内转移假设的高斯场极限及其全部矩。在明确的两点幂次上界下，[能量独立性](work/energy-independence.md)还证明该高斯自旋场与每个共同子序列中的归一化方向键能量场独立。[奇偶比较](work/parity-holder-transfer.md)通过积分掉电流大小加强了比较，但进一步的熵成本审计仍使指定 Hölder 证书在现有方差消失尺度上退化为平凡界；连通事件本身的似然控制仍然缺失。所需加权热响应不等式已有[独立随机流修复证明](work/current-hessian-bound.md)，不依赖仍待确认的更强累积量单调性。

在候选两点幂律假设下，[原始 IIC 端数二分](work/iic-end-dichotomy.md)把相邻根避让概率的正性等价为共同根并集具有唯一的两端无限分支，但尚未确定三维属于哪一端数情形。新的[质量传输恒等式](work/iic-mass-transport.md)给出两端情形的桥边块结构与加权交集矩，并把近临界易感率导数写成带标记桥边密度；从局部 IIC 收敛传递该密度仍缺少远处重连控制。删域响应、边界回归、归一化漂移与 Ward 消去的具体剩余估计及历史审计，见[当前结果](output/status.md)与[研究记录](work/research-ledger.md)。

新增的[创新白噪声定理](work/innovation-white-noise.md)无条件识别单点 DLR 残差的极限，并证明其与任一归一化自旋极限独立。[有限域转移](work/white-tangent-domain-transfer.md)则表明，假设的白噪声自旋子序列在自由边界立方体内仍保持白噪声；它不排除接触项。[多项式镜面约束](work/polynomial-mirror-compatibility.md)给出单个场与多项式观测之间的共同解析域，以及条件性的缩小点对镜面差估计。另有[精确的停止探索似然](work/current-exploration-likelihood.md)、[IIC 桥边运动结论](work/iic-bridge-growth.md)和[条件性磁场质量界](work/magnetic-mass-bound.md)，分别推进连通事件比较、两端结构和磁场相关长度路线；这些结果仍未解决完整极限、非高斯性或高阶共形协变。

两项进一步推进已有完整复核：[一般图访问恒等式](work/current-visitation-identity.md)将树上的条件质量界推广到任意有限铁磁图，并提高连通事件概率的下界；[全多项式谱锥](work/polynomial-round-cone.md)证明整个坐标时间 OS 空间满足完整的正能量圆锥条件。前者尚缺条件指数矩控制，后者本身不蕴含完整旋转或共形协变。

在无协方差接触项且全局满足 \(C(x)\le A|x|^{-p}\)、\(1<p<2\) 的条件下，[点插入定理](work/point-operator-rotation.md)构造有界的热半群夹心点插入和有序多点函数的共同复解析域。新的[高阶旋转递推](work/higher-rotation-bootstrap.md)用低阶反射相关函数控制两端点簇，将结论推广到全部矩及场分布的旋转不变性，并得到任意仿射平面的反射正性。因此，完整非零纯幂次场极限一旦存在，其欧氏不变性便自动成立。已构造子序列的远距离 \(O(|x|^{-1})\) 上界尚不足以应用此定理，特殊共形协变仍未证明。

完整的非零纯幂次协方差收敛本身还足以使整个格点场族在每个固定阶数上的旋转 Ward 缺陷趋于零：紧性保证每个子序列均可提取一个欧氏不变的场极限。这包括[角向响应分解](work/rotation-response-route.md)中剩余的四阶带符号随机流消去，无需先证明场极限唯一；它不保证连通概率具有正的极限。

同一协方差假设还使[投影旋转 Ward 范数](work/projected-ward-score.md#rotational-corollary-under-covariance-convergence)在固定正噪声与固定有限测试函数族下趋于零，特殊共形的对应范数仍未控制。两个具体反例分别排除了[仅凭矩与角向界进行递推](work/rotation-propagation-obstruction.md)以及[把逐点 Wick 界直接加强为反射二次型界](work/point-operator-rotation.md#infrared-extension-limitation)的捷径；它们均不是原研究命题的反例。
