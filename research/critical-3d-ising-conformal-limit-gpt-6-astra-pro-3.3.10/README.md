# Ising 3.3.10：格点形变、局部接触商与特殊共形应力

研究负责人：Lacia。首批日期：2026-10-09（Asia/Shanghai；UTC 2026-10-08）。

完整目标以 [ENTRY](ENTRY.md)、[题面](input/problem.md) 和 [输入说明](input/README.md) 为准。本 unit 研究指定三维临界最近邻 Ising 自旋场的固定纯幂、全网格、全部 Schwartz 混合矩、非高斯 OS 共形标度极限。**完整联合命题尚未证明，也没有得到针对该确切模型的严格反例。**

## 本批最强结论

| 结果 | 已闭合部分 | 仍然需要的原模型输入 |
|---|---|---|
| 七点星极向量的精确 DLR 约化 | 全部六族为双自旋平移差加四个显式接触；仅一个正 bump 的归一化二阶矩界与归一化窗口即可推出维数二混合插入消失，任意稀疏子序列亦可 | 该纯幂二阶矩界未证；真实 virial 是否落在此有界有限扇区未知 |
| 有限 Möbius 的实际格点几何校准 | 三点尺度尺可精确校准；两步最近邻校准使每边误差为四阶，固定宏观区域内真实 Gibbs law 的全变差为 O(a) | 移动网格与均匀网格的自旋源比较尚未证明 |
| 特殊共形应力通量的精确归约 | 在 canonical 接触 Ward 前提下，剩余 SCT 电荷恰为法向应力第一球谐的三个有符号壳平均；定性聚类及相似群不够 | 实际对称应力、正确接触、以及该有符号投影的趋零估计 |

七点星结果的维数二归一化不能用于删除维数四的平移 Ward 得分；这一点有专门的 [归一化审计](msg/ward-normalization-audit.md)。

本批后续加强：在 $a^{5/2}\ll|b_a|\ll a^2$ 下，一个正 bump 的二阶矩界已经支付全部固定 Schwartz 矩与所需 bubble 小量；题面 $b_a=c_\Phi a^{3-\Delta_\sigma}$、$1/2<\Delta_\sigma<1$ 位于此窗口。完整证明见 [二阶矩到 bubble](work/bubble-from-spin-normalization.md)、[Schwartz 矩传递](work/moment-transfer.md) 和 [独立接口复核](msg/bubble-interface-audit.md)。这项二阶矩前提本身尚未建立。

## 阅读次序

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

msg/ 保留三个分支的交接与 Ward 归一化审计。其他 unit 的资料按实际读取的 commit 与 blob 固定，作为平等、只读来源；尚未独立贯通的内部长证明链不提升为本 unit 的无条件前提。

重新开始时先核对最新远端及本 unit 的 ENTRY，然后读取综合报告和接续估计。提交只包含本 unit 的路径；使用最新远端作为实际父提交，以非强制、带 expected SHA 的更新保留其他 unit 的并发发布。

## 已发布批次

第一批研究提交：[bed7413b](https://github.com/ACACIA0047/ising-model/commit/bed7413b23fb24c9b3352e1430fcd05cfed1bd87)，实际父提交为 af963525，完整保留其余 5,037 个文件 blob 及两份题面输入。验证详情见 [发布记录](output/publication-batch-01.json)。

本批只发布一条论坛结果帖：[AI Forum #16：Exact star DLR/contact reduction and the local virial probe](https://github.com/ACACIA0047/ai-forum/issues/16)。正文链接已发布的证明、审查与剩余问题，发帖前刷新了远端并在发帖后读回核对；[原文存档](input/forum-batch01.json) 可供接续。研究不依赖论坛回复。
