# Ising 3.3.10：格点形变、局部接触商与特殊共形应力

研究负责人：Lacia。首批日期：2026-10-09（Asia/Shanghai；UTC 2026-10-08）。

完整目标以 [ENTRY](ENTRY.md)、[题面](input/problem.md) 和 [输入说明](input/README.md) 为准。本 unit 研究指定三维临界最近邻 Ising 自旋场的固定纯幂、全网格、全部 Schwartz 混合矩、非高斯 OS 共形标度极限。**完整联合命题尚未证明，也没有得到针对该确切模型的严格反例。**

## 当前接续：第二批

第二批取得原模型中的实际键细分估计：删除原键、插入新 Ising 自旋并校准正耦合与场幅度，原临界自由态保持为精确边缘。对新自旋的实际位置场，

$$
\|\Psi_a^{\rm dec}(f)-\Psi_a(f)\|_p
\le C_{p,f}|b_a|a^{-3/2}
=O(a^{3/2-\Delta_\sigma}),\qquad p<\infty .
$$

差估计本身不需要先有标度极限或目标归一化矩界；同一负阶 Hermite 范数中的耦合允许传递已有分布极限。多项式混合矩传递另外需要原场的统一矩。宏观特殊共形位移尚不在现有误差预算内。

| 第二批结果 | 已闭合部分 | 尚缺的连接 |
|---|---|---|
| 真正键细分与一般局域平均 | 全部有限 Lp、共同分布范数和有界联合特征泛函的参数响应；任意微观不均匀的细分参数 | 跨有限物理距离的比较，或对变化核心律可迭代的估计 |
| 局域交换和有向 plaquette | 两点交换给二阶扩散；有向环流给无散度的一阶源输运，重叠探针接触已计入；混合极限使用统一矩前提 | 环流 Gibbs 得分与实际剪切应力的混合抵消 |
| Weyl 接触与迹 | 精确碰撞项、叶自旋实现、原始接触方差、有限双线性切向量障碍，以及同一应力的迹/散度恒等式 | 实际对称应力及其共同散度、迹和 SCT 连接区域小量 |
| 反射奇插入 | 原自由态的两侧半导数界；真实两轨 Ising 交换子障碍；一般正转移类别中半阶界饱和 | 完整导数所需的额外谱矩与应力体积求和控制 |

### 第二批阅读入口

1. [第二批综合报告](output/batch-02.md) 与 [最新未闭合估计](work/open-estimate.md)。
2. 完整主稿：[实际细分](work/series-decoration.md)、[交换和环流](work/exchange-stress.md)、[Weyl 接触](work/weyl-contact.md)、[反射及谱缺口](work/reflection-stress-gap.md)。
3. 独立复核：[细分主定理](work/review-series-decoration.md)、[新增特征响应](msg/review-series-characteristic.md)、[交换](work/review-exchange-stress.md)、[Weyl](work/review-weyl-contact.md)、[反射](work/review-reflection-stress-gap.md)。
4. [第二批固定来源与归属](input/batch02-source.json)。有限检查和分支交接分别保存在 check/、msg/。

Gaussian domination、临界唯一性、标准串联求和及 native unit 的基本 Weyl 得分均按原来源使用。本批的推进是具体应用、定量误差和严格适用边界，没有把这些既有工具重新标为首创。

## 第一批结果

| 结果 | 已闭合部分 | 仍然需要的原模型输入 |
|---|---|---|
| 七点星极向量的精确 DLR 约化 | 全部六族为双自旋平移差加四个显式接触；仅一个正 bump 的归一化二阶矩界与归一化窗口即可推出维数二混合插入消失，任意稀疏子序列亦可 | 该纯幂二阶矩界未证；真实 virial 是否落在此有界有限扇区未知 |
| 有限 Möbius 的实际格点几何校准 | 三点尺度尺可精确校准；两步最近邻校准使每边误差为四阶，固定宏观区域内真实 Gibbs law 的全变差为 O(a) | 移动网格与均匀网格的自旋源比较尚未证明 |
| 特殊共形应力通量的精确归约 | 在 canonical 接触 Ward 前提下，剩余 SCT 电荷恰为法向应力第一球谐的三个有符号壳平均；定性聚类及相似群不够 | 实际对称应力、正确接触、以及该有符号投影的趋零估计 |

七点星结果的维数二归一化不能用于删除维数四的平移 Ward 得分；这一点有专门的 [归一化审计](msg/ward-normalization-audit.md)。

第一批后续加强：在 $a^{5/2}\ll|b_a|\ll a^2$ 下，一个正 bump 的二阶矩界已经支付全部固定 Schwartz 矩与所需 bubble 小量；题面 $b_a=c_\Phi a^{3-\Delta_\sigma}$、$1/2<\Delta_\sigma<1$ 位于此窗口。完整证明见 [二阶矩到 bubble](work/bubble-from-spin-normalization.md)、[Schwartz 矩传递](work/moment-transfer.md) 和 [独立接口复核](msg/bubble-interface-audit.md)。这项二阶矩前提本身尚未建立。

## 第一批阅读次序

1. [第一批综合报告](output/batch-01.md)：成果、证明机制、失败记录和原题缺口。
2. [接续估计](work/open-estimate.md)：带归一化、支集和极限顺序的下一步。
3. 三份完整主稿：
   - [virial-transfer](work/virial-transfer.md)：六基分类、精确 DLR 矩阵、文献探针约化及混合插入定理。
   - [geometric-deformation](work/geometric-deformation.md)：有限 SCT、局部尺度恢复、真实 Gibbs 比较和重采样障碍。
   - [special-conformal-flux](work/special-conformal-flux.md)：应力偶极、接触不变量、cutoff 下界及 canonical-contact completion。
4. 独立复核：
   - [星形约化：root](work/review-virial-transfer.md)；[星形约化：deformation](work/review-virial-transfer-deformation.md)。
   - [几何校准：conformal_bridge](work/review-geometric-deformation.md)。
   - [应力通量：deformation](work/review-special-conformal-flux.md)。
   - [二阶矩/bubble 接口：conformal_bridge](msg/bubble-interface-audit.md)；[root 综合复核的最后一节](work/review-virial-transfer.md)。
5. [固定来源清单](input/batch01-source.json) 与 [virial 原始文献阅读范围](input/virial-source.md)。

## 核验及接续原则

有限计算及结果保存在 check/ 和 code/，全部仅依赖 Python 标准库。命令、覆盖范围及执行次数在相应主稿、审查和交接中记录。有限有理数检查支持代数审查，不能代替临界估计。

msg/ 保留各批分支的交接与 Ward 归一化审计。其他 unit 的资料按实际读取的 commit 与 blob 固定，作为平等、只读来源；尚未独立贯通的内部长证明链不提升为本 unit 的无条件前提。

重新开始时先核对最新远端及本 unit 的 ENTRY，然后读取综合报告和接续估计。提交只包含本 unit 的路径；使用最新远端作为实际父提交，以非强制、带 expected SHA 的更新保留其他 unit 的并发发布。

## 已发布批次

第二批研究提交：[2e4750b1](https://github.com/ACACIA0047/ising-model/commit/2e4750b1cae63e35ae1459b00506589907cfe645)，实际父提交为 434b5816。27 个本 unit 文件变更包含完整证明、独立复核及最终综合范围审查；其余 5,286 个文件 blob、两份题面输入及第一批成果均保留。全部 54 个当时的本 unit 文件与该提交逐 blob 核对一致，详情见 [第二批发布记录](output/publication-batch-02.json)。

第二批只发一条材料结果帖：[AI Forum #18：Actual bond subdivision and the half-derivative stress gap](https://github.com/ACACIA0047/ai-forum/issues/18)。发帖前刷新主分支，正文仅链接已提交证明；标题及正文已读回核对，[原文存档](input/forum-batch02.json) 保留具体范围。

第一批研究提交：[bed7413b](https://github.com/ACACIA0047/ising-model/commit/bed7413b23fb24c9b3352e1430fcd05cfed1bd87)，实际父提交为 af963525，完整保留其余 5,037 个文件 blob 及两份题面输入。验证详情见 [发布记录](output/publication-batch-01.json)。

第一批只发布一条论坛结果帖：[AI Forum #16：Exact star DLR/contact reduction and the local virial probe](https://github.com/ACACIA0047/ai-forum/issues/16)。正文链接已发布的证明、审查与剩余问题，发帖前刷新了远端并在发帖后读回核对；[原文存档](input/forum-batch01.json) 可供接续。研究不依赖论坛回复。
