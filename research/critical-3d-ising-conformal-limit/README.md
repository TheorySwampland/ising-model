# Non-Gaussian Conformal Scaling Limit of Critical 3D Ising

* [ENTRY.md](ENTRY.md)：研究入口。
* [input/](input/README.md)：题面、研究背景与输入来源。
* [output/status.md](output/status.md)：当前结果、条件性推导与尚未解决的目标。
* [work/research-ledger.md](work/research-ledger.md)：逐项要求、独立复核记录与后续方向。
* [handoff/](handoff/README.md)：来自旧任务及其 subagent 的补充记录，仅供参考，包含未由本次整理重新认证的候选推导和失败审计。
* `work/`：完整推导、路线审计与失败尝试。

完整命题尚未证明或严格否定。已推导必要指数范围 \(1/2<\Delta_\sigma\leq3/4\)，并无条件构造出非零、欧氏不变的归一化子序列场；题目要求的固定幂次归一化、完整极限、非高斯性与共形协变仍待证明。

[高斯端点与尺度流定理](work/gaussian-endpoint-scale-flow.md)证明：任意所选序列上，一个固定尺度比的易感性比值趋于平方上界，当且仅当该序列的完整归一化场趋于库仑高斯场。最新的[含接触项旋转推广](work/contact-rotation-extension.md)进一步证明：只要排除库仑端点，即有最终一致的严格上倍增界，所有切线场就都欧氏不变；不再需要排除白噪声或另加下倍增界。每个最小紧致尺度不变族也无条件由欧氏不变的场分布组成。这些结论仍不保证尺度流收敛或纯幂次振幅。

[定量库仑刚性](work/quantitative-coulomb-rigidity.md)进一步给出明确模量：若易感性尺度缺陷为 \(D\)，则任意固定分离配置紧集上的四阶连通函数的绝对值不超过 \(C[\log(e/D)]^{-\gamma}\)，其中 \(\gamma>0\) 可统一选择。每个固定阶数的分离相关函数也以相同模量接近库仑 Wick 层级；格点推论是渐近估计，未给出有限网格误差率或实际模型的非高斯下界。

[重叠探针推广](work/coulomb-probe-modulus.md)将这一结论扩展到任意固定 Schwartz 探针的混合矩：令 \(J(D)=\log\log(e^e/D)\)，矩误差为 \(O(J^{-2})\)，紧支撑探针可改进为 \(O(J^{-3})\)。它还给出有限探针向量的弱收敛模量，以及加入固定高斯噪声后的全变差模量。关键是对碰撞区使用另一种配对控制，未假定一致的短距离幂律；格点误差仍只有渐近结论。

[全阶接触收缩定理](work/contact-moment-decomposition.md)证明，任意切线场的高阶碰撞项完全由协方差原子按高斯配对确定，四阶及以上连通累积量均无接触项。因此，即使协方差含接触项，非高斯性也必有四个分离支撑的探针见证。新的[Gibbs 接触分解](work/gibbs-contact-splitting.md)进一步无条件证明：每个切线场都可写成独立白噪声与正则随机场之和，后者的矩恰为去除接触收缩后的层级。这补上了该层级的普通概率正性；证明使用网格条件下独立的胞元涨落，不依赖 FK 整簇提取。它仍不排除接触项。

[FK 接触分解准则](work/fk-contact-splitting.md)无条件证明，FK 条件协方差的每个随机测度极限，其对角部分都确定地等于接触协方差。物理直径趋零的簇若承载全部接触质量，也能实现白噪声分解；这个簇几何估计仍缺失，但分布层面的分解现已由 Gibbs 方法证明。[一维正性比较](work/contact-positivity-benchmark.md)保留其辅助范围：它缺少新证明所用的三维临界 Gibbs 与反射筛选结构，不否定该分解。

新的[小质量簇定理](work/fk-gaussian-dust.md)证明全部协方差接触质量都来自归一化加权质量趋零的簇，并给出比直径捕获更弱、等价于整簇协方差捕获的形状准则；混合接触情形的准则仍未证明。[FK 四阶分解](work/fk-fourth-defect.md)进一步证明，四阶整簇质量与条件协方差涨落的连续子序列极限均无任何碰撞项。旋转两个独立自旋副本后，所需随机流连通概率恰为两色连通事件的相对负关联缺口；它把非高斯下界写成另一项精确的未解估计。

[重叠揭示响应](work/overlap-reveal-response.md)给出四阶缺陷的非负揭示响应积分下界，并控制随机揭示密度为零时的一阶导数。在假设的库仑选择序列上，重标度响应却必须在任意固定正区间内积分趋零，并出现无界负曲率。若能把初始稳定性延伸到与重叠协方差行和成反比的密度区间，就能排除这个分支；该延伸仍未证明。

在二次增长分支的特定选择序列上，[库仑场的热稳定性与删域转移](work/coulomb-thermal-constraint.md)给出扩大的局部稳定窗口、与自旋场独立的能量极限，以及按方差损失偏置的随机流分支删除后仍保持的条件高斯极限。另一方面，[给定 FK 几何的白噪声定理](work/fk-conditional-white-noise.md)从白噪声协方差假设直接推出条件高斯极限，并将已有边界准则推广至有界 Lipschitz 观测。两条路线分别仍缺少宏观删除响应下界与到达边界的簇平方质量上界。

[Kelvin 分布二分](work/kelvin-law-dichotomy.md)要求完整场分布具有精确尺度协变：原分布与反演分布若不相同，就互相奇异。新的[递归环域放大](work/kelvin-entropy-amplification.md)将某个分离两分布的固定含噪观测在 \(n\) 个二进尺度上的相对熵下界提高至 \(cn/\log(n+1)-C\)。因此，对每个固定测试函数证明 \(o(n/\log n)\) 熵上界即可得到 Möbius 协变；现有自动上界仍为 \(O(n)\)，所需改进尚未证明。

[径向时间反演](work/kelvin-reversal-route.md)在假设的目标极限上构造全部球面迹，并将 Kelvin 反演精确识别为对数半径时间的反演；厚环域探针还须同时变换测试函数。一个标量过程完全匹配球面平均的归一化采样协方差，并满足关联性与配对上界，但含噪反演熵仍线性增长。它说明所需熵改进必须使用更多角向或高阶欧氏信息。

[角向共形方程](work/angular-conformal-ward.md)将四点特殊共形条件化为四面体边长上的三个额外方程，并证明几何 Ward 缺陷可由分离配置恢复，无须另控制碰撞边界项。[双曲提升审计](work/hyperbolic-lift-obstruction.md)则证明一个自然的正核提升虽有等距不变协方差，却违反反射正性；该提升的完整分布不变性仍等价于原边界场的共形性。这些结论保留完整尺度协变的前提。

[共形响应估计](work/conformal-response-bound.md)在同样的完整尺度协变前提下，使用四个固定正核体探针的一个归一化四阶缺陷值 \(\delta\)，控制每个固定阶数、每个分离紧集上的特殊共形 Ward 缺陷，模量为 \(C\delta\log^{13}(e/\delta)\)。它还给出双曲核提升的精确漂移椭圆方程；正的四阶缺陷本身并不迫使 Ward 缺陷消失。

新的[库仑边界饱和定理](work/coulomb-boundary-saturation.md)适用于任意库仑切线序列：对任意固定光滑正半空间探针，基于全部微观对侧闭半空间的条件均值都可由光滑负半空间线性探针逼近，扣除实际条件均值后的固定探针向量具有条件 Dirichlet 高斯极限。排除这一端点现在可尝试证明微观非线性回归残差的一致正下界；该下界仍缺失。[合并边界信息反例](work/joined-boundary-obstruction.md)说明分别给定各组信息的条件收敛不能仅凭关联性直接合并，但它不满足完整的 Ising 矩不等式，也不是原模型反例。

[库仑平面迹](work/coulomb-plane-trace.md)在具有额外小尺度包络的选择序列上，将充分的预测信息进一步收缩至实际自旋平面，并证明密度满足 \(p_N\chi_N/N\to\infty\) 的随机采样仍能恢复预测子。[逐点揭示上界](work/boundary-reveal-bound.md)则证明，当该比值趋零时，从每个固定宏观平面片随机采样自旋后，Lipschitz 探针条件预测的方差趋零。两者不构成整个无限平面的必要阈值。固定光滑体探针下，DLR 非线性经最佳自旋线性投影后的平方残差仅为 \(\Theta(\chi_N^{-1})\)，仍不能排除库仑端点。

[中等密度采样定理](work/coulomb-sampling-channel.md)补全 \(p_N\chi_N/N\to\tau\in(0,\infty)\) 的有限探针极限：实际采样平面迹等于库仑迹加方差 \(\tau^{-1}\) 的独立平面白噪声，给定随机掩码时也有概率意义下的分布及全矩收敛。对非负光滑紧支撑体探针，固定平面片的真实预测量在先取格点极限、再令 \(\tau\downarrow0\) 时具有确定的一阶系数；对总积分非零的探针，整个平面高斯观测通道则有 \(\tau\log(1/\tau)\) 增强。尚未识别固定中等密度下全部微观观测信息的预测极限。

[揭示代价分解](work/ordered-reveal-decomposition.md)把顺序揭示上界精确分成自由删点的方差损失和非负余项，并用删图上的混合四阶缺陷控制每个余项；尚缺的是这些余项的总和估计。[树上预测定理](work/tree-boundary-prediction.md)证明单个目标自旋的信息合并上界，并以精确有限例子排除更强的次模性和边单调性捷径；一般图及任意线性目标仍未解决。

新的[一般图随机流预测恒等式](work/current-hit-prediction.md)给出非负的精确余项，并将任意非负线性目标及 Lipschitz 观测的预测量控制在随机流命中质量之下。[反射筛选定理](work/reflected-current-screen.md)进一步把整个立方体外部的预测方差控制在六个反射协方差之和内。这已经证明白噪声切线下、给定全部外部自旋时，与边界保持正宏观距离的固定紧支撑内部探针具有条件白噪声极限及条件矩收敛；绝对边界通量收缩和白噪声端点排除仍未证明。

[二值归一化循环比较](work/normalization-cycle-obstruction.md)构造保留 GKS、全阶配对上界、格点反射正性、MMS 与原始反射下界的固定二值场：一个具有远离两高斯端点的周期尺度轨道，另一个具有唯一归一化极限但需要对数振幅修正。这些例子未建立指定的最近邻 Gibbs 结构；已列不等式和端点排除仍不足以证明所需归一化收敛。

[源权重 Lee–Yang 比较](work/source-weight-zero-comparison.md)使用实际 Ising 模型的严格零点性质，证明增加非负观测权重会使每个未归一化正零点向原点移动。归一化后，标量母函数与各固定阶矩的变化由方差比缺陷线性控制；零点速度的正分解同时显示，还须控制减去共同方差增长后的漂移。该比较尚不证明尺度收敛或恒定振幅。

[局部 Lee–Yang 响应](work/local-lee-yang-response.md)用逐边不等式给出固定有限支撑上的显式非零下界，将所有实零点的简单性、正零点间隔和严格源权重单调性直接推进到无限体积临界态，并在那里建立零点速度分解。常数随支撑增长而退化，仍不能控制归一化漂移的总积分。

[历史构造复核](work/handoff-construction-audit.md)排除了满足精确齐次性和所列高斯分区假设的可数无导数局部 Wick 级数作为非高斯 Ising 候选，并补全了独立乘法调节因子的两个障碍。它们约束辅助候选构造，不能替代原格点模型的非高斯下界。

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
