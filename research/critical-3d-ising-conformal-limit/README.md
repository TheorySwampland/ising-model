# Non-Gaussian Conformal Scaling Limit of Critical 3D Ising

* [ENTRY.md](ENTRY.md)：研究入口。
* [input/](input/README.md)：题面、研究背景与输入来源。
* [output/status.md](output/status.md)：当前结果、条件性推导与尚未解决的目标。
* [work/research-ledger.md](work/research-ledger.md)：逐项要求、独立复核记录与后续方向。
* [handoff/](handoff/README.md)：来自旧任务及其 subagent 的补充记录，仅供参考，包含未由本次整理重新认证的候选推导和失败审计。
* `work/`：完整推导、路线审计与失败尝试。

完整命题尚未证明或严格否定。已推导必要指数范围 \(1/2<\Delta_\sigma\leq3/4\)，并无条件构造出非零、欧氏不变的归一化子序列场；题目要求的固定幂次归一化、完整极限、非高斯性与共形协变仍待证明。

最新的[高斯端点与尺度流定理](work/gaussian-endpoint-scale-flow.md)证明：任意所选序列上，一个固定尺度比的易感性比值趋于平方上界，当且仅当该序列的完整归一化场趋于库仑高斯场。排除白噪声与库仑两个端点，等价于最终一致的双边严格倍增界，并足以使所有切线场欧氏不变；每个最小紧致尺度不变族也无条件由欧氏不变的场分布组成。这些结论仍不保证尺度流收敛或纯幂次振幅。

在二次增长分支的特定选择序列上，[库仑场的热稳定性与删域转移](work/coulomb-thermal-constraint.md)给出扩大的局部稳定窗口、与自旋场独立的能量极限，以及按方差损失偏置的随机流分支删除后仍保持的条件高斯极限。另一方面，[给定 FK 几何的白噪声定理](work/fk-conditional-white-noise.md)从白噪声协方差假设直接推出条件高斯极限，并将已有边界准则推广至有界 Lipschitz 观测。两条路线分别仍缺少宏观删除响应下界与到达边界的簇平方质量上界。

新的[Kelvin 分布二分](work/kelvin-law-dichotomy.md)要求完整场分布具有精确尺度协变：原分布与反演分布若不相同，就互相奇异，且某个固定含噪环域观测在 \(n\) 个二进尺度上的相对熵至少为 \(c\sqrt n-C\)。因此，对每个固定测试函数证明 \(o(\sqrt n)\) 熵上界即可得到 Möbius 协变；现有自动上界仍为 \(O(n)\)。

新的[欧氏不变切线定理](work/euclidean-tangent-field.md)按 \(\rho=\limsup_N\log\chi_N/\log N\) 分成两种情形：若 \(\rho<2\)，选择协方差尾部沿径向一维可积的切线，再应用高阶旋转递推；若 \(\rho=2\)，选择得到精确的库仑协方差，反射正性的零向量与 Ising 四点不等式进一步迫使该切线为高斯自由场。两种情形都给出无接触项、全部混合 Schwartz 矩收敛、任意仿射平面反射正性和矩聚类。该二分尚未确定实际模型属于哪一支。

[任意子序列协方差定理](work/arbitrary-tangent-covariance.md)证明了所有易感性或固定正测试函数方差归一化极限的两点各向同性和矩聚类。[格点高阶收敛定理](work/lattice-higher-point-convergence.md)进一步证明：沿任一场收敛子序列，每阶归一化格点相关函数在分离配置的紧集上一致收敛。极限函数由[有限镜面解析性](work/higher-point-analyticity.md)及其[定量版本](work/quantitative-higher-analyticity.md)控制，复解析邻域半径至少为最小点间距的固定倍数，无需先假定高阶旋转对称。[选定尺度的构造](work/radial-tangent-field.md)还保证一个没有协方差接触项的非零子序列场。以上结论均不确定极限唯一性。

[易感性增长改进](work/susceptibility-growth-refinement.md)给出无条件的 \(\chi_N/N^{4/3}\to\infty\) 及 \(b_a=o(a^{13/6})\)，新的[环域改进](work/annular-growth-refinement.md)还给出一致的 \(|x|_\infty^2G(x)\to\infty\)。[正质量谱表示](work/radial-mass-representation.md)刻画每个两点极限的非接触部分。[接触项判据](work/contact-white-noise-criterion.md)证明：排除所有接触项、排除归一化高斯白噪声子序列，以及最终一致的严格易感性倍增，三者等价；这些等价条件本身尚未证明。一个[固定高斯格点比较场](work/lattice-mixture-plateau.md)满足已列明的协方差约束，包括原始反射下界，却仍有白噪声子序列，说明还需额外的 Ising 信息。

[随机流 Hölder 比较](work/current-holder-transfer.md)已在有界热尺度内转移假设的高斯场极限及其全部矩。在明确的两点幂次上界下，[能量独立性](work/energy-independence.md)还证明该高斯自旋场与每个共同子序列中的归一化方向键能量场独立。[奇偶比较](work/parity-holder-transfer.md)通过积分掉电流大小加强了比较，但进一步的熵成本审计仍使指定 Hölder 证书在现有方差消失尺度上退化为平凡界；连通事件本身的似然控制仍然缺失。所需加权热响应不等式已有[独立随机流修复证明](work/current-hessian-bound.md)，不依赖仍待确认的更强累积量单调性。

在候选两点幂律假设下，[原始 IIC 端数二分](work/iic-end-dichotomy.md)把相邻根避让概率的正性等价为共同根并集具有唯一的两端无限分支，但尚未确定三维属于哪一端数情形。新的[质量传输恒等式](work/iic-mass-transport.md)给出两端情形的桥边块结构与加权交集矩，并把近临界易感率导数写成带标记桥边密度；从局部 IIC 收敛传递该密度仍缺少远处重连控制。删域响应、边界回归、归一化漂移与 Ward 消去的具体剩余估计及历史审计，见[当前结果](output/status.md)与[研究记录](work/research-ledger.md)。

新增的[创新白噪声定理](work/innovation-white-noise.md)无条件识别单点 DLR 残差的极限，并证明其与任一归一化自旋极限独立。[有限域转移](work/white-tangent-domain-transfer.md)则表明，假设的白噪声自旋子序列在自由边界立方体内仍保持白噪声；它不排除接触项。[多项式镜面约束](work/polynomial-mirror-compatibility.md)给出单个场与多项式观测之间的共同解析域，以及条件性的缩小点对镜面差估计。另有[精确的停止探索似然](work/current-exploration-likelihood.md)、[IIC 桥边运动结论](work/iic-bridge-growth.md)和[条件性磁场质量界](work/magnetic-mass-bound.md)，分别推进连通事件比较、两端结构和磁场相关长度路线；这些结果仍未解决完整极限、非高斯性或高阶共形协变。

两项进一步推进已有完整复核：[一般图访问恒等式](work/current-visitation-identity.md)将树上的条件质量界推广到任意有限铁磁图，并提高连通事件概率的下界；[全多项式谱锥](work/polynomial-round-cone.md)证明整个坐标时间 OS 空间满足完整的正能量圆锥条件。前者尚缺条件指数矩控制，后者本身不蕴含完整旋转或共形协变。

在无协方差接触项且全局满足 \(C(x)\le A|x|^{-p}\)、\(1<p<2\) 的条件下，[点插入定理](work/point-operator-rotation.md)构造有界的热半群夹心点插入和有序多点函数的共同复解析域。[高阶旋转递推](work/higher-rotation-bootstrap.md)用低阶反射相关函数控制两端点簇，将结论推广到全部矩及场分布的旋转不变性，并得到任意仿射平面的反射正性。因此，完整非零纯幂次场极限一旦存在，其欧氏不变性便自动成立。后续的径向一维可积尾部推广与库仑高斯分支给出了上面的无条件切线定理；一般 \(O(|x|^{-1})\) 尾部仍不足以保证有界点插入，特殊共形协变仍未证明。

完整的非零纯幂次协方差收敛本身还足以使整个格点场族在每个固定阶数上的旋转 Ward 缺陷趋于零：紧性保证每个子序列均可提取一个欧氏不变的场极限。这包括[角向响应分解](work/rotation-response-route.md)中剩余的四阶带符号随机流消去，无需先证明场极限唯一；它不保证连通概率具有正的极限。

同一协方差假设还使[投影旋转 Ward 范数](work/projected-ward-score.md#rotational-corollary-under-covariance-convergence)在固定正噪声与固定有限测试函数族下趋于零，特殊共形的对应范数仍未控制。两个具体反例分别排除了[仅凭矩与角向界进行递推](work/rotation-propagation-obstruction.md)以及[把逐点 Wick 界直接加强为反射二次型界](work/point-operator-rotation.md#infrared-extension-limitation)的捷径；它们均不是原研究命题的反例。

另有三项经过复核的路线细化：[随机流访问与重启审计](work/current-occupation-restart.md)给出无源分支的一、二阶矩界，并证明测试函数支撑内的访问控制不足以估计整个正势能；[FK 边界预测准则](work/fk-boundary-prediction.md)将缺少的上界写成到达边界的簇所携带的平方质量；[共形切面缺陷](work/conformal-cut-defect.md)在现有解析域内部给出不能化为实欧氏四点配置的精确交比障碍。它们分别保留随机流消去、簇的质量与半径关系、以及特殊共形解析估计的缺口。
