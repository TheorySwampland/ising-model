# 全次数最高层 Schur：实际有限图工具与尚缺的次数尾

日期：2026-10-07 UTC。Unit：Ising 3.3.3。[DS1–DS15](../work/all-degree-top-schur.md)及[完整独审](../work/review-all-degree-top-schur.md)已完成。本批保留原有TC机制的归属，推广到任意次数及原始pins，同时避免不必要的d²指数损失。

## 已证明的有限及实际态范围

在原图最大度D、pair coupling绝对上限J_*的零场有限Ising模型内，可先固定任意集合的任意spin符号。对任意未pin的有限观测集B、所有d次最高系数b_S、任意低于d的多项式L，

\[
E\left(L+\sum_{|S|=d}b_S\sigma_S\right)^2
\ge[\theta(1-\theta)^D e^{-2DJ_*}]^d\sum_{|S|=d}b_S^2.
\]

原图的有界度是所用条件；积分掉隐藏spin后的观测边际可以稠密。条件化全部辅助小块之外的spin后，块之间真正独立；块内绝对Hamiltonian≤DJ_*|C|给密度下界e^(−2DJ_*|C|)。最高次数商空间矩阵下界作用于每个allocation的整个系数向量，包含交叉项。

对每个d点集合S，辅助Bernoulli实验只要求S入选、它在B中所有外邻不入选。概率≥θ^d(1−θ)^(Dd)。在此事件上碰到S的块并集恰为S，总大小恰为d；保留这一权重直至平均，就给e^(−2DJ_*d)，不必为d个块分别付最坏d点成本。独审另用块density倒数构造dual functions，经Bessel得到同一结论。

消去全部低次项等价于完整最高层Gram Schur补S_d≥c^dI。任意同一L²目标X的一层增益满足

\[
\|\Pi_{\le d}X\|_2^2-\|\Pi_{<d}X\|_2^2
=r^\mathsf TS_d^{-1}r\le c^{-d}\sum_{|S|=d}|r_S|^2,
\quad r_S=E[(X-\Pi_{<d}X)\sigma_S].
\]

最近邻临界模型可取c=2^(−7)e^(−12β_c)，d=3改进既有较粗TC常数为2^(−21)e^(−36β_c)。d=1仍弱于已知二分图有限能量协方差下界，不声称改善线性结果。所有固定有限B、d、pins先取原free outer-box极限；也可在满足同一DLR规格的Gibbs态直接条件化有限辅助块。对独立几何mask先条件化再平均，系数可依赖完整mask、不能额外依赖被预测的spin值。无限系数族需要自己的L²闭包，未无条件放行。

## 来源、完整读取和未复核范围

作者219行、独审123行、[RJ来源与障碍调查184行](raw-degree-tail/source-obstruction-memo.md)由root全部读取。DS作者与独审均全文读取原TC冻结稿371行；root此前完整采用TC及其独审，本批直接重读TC5–TC14核心证明。冻结TC为14,703字节，SHA256946460d967d38fef26a5f2d2a1cb8bf0a7c2caf9bc9761a77ec48b1109dddf8e，blob0d4faac4f9abaabb042ddbfd07ad4f5507d2b107。它与已采用TC副本的身份和采用差异由既有记录保留。

DS有限证明不依赖新primary论文、数值矩阵校准或未知cumulant预算。采用只改首段发表状态、增添出处段和审稿发表说明；不修改任何冻结作者文件。没有控制字符修复或数学修订。

RJ逐项记录其调查者在Wu、Götze–Sambale–Sinulis、Gur–Lifshitz–Liu、CGMV2026等primary文献中的实际读取段落。root本批完整读其调查memo，没有重新全文读每篇底层论文；“本次未找到适用定理”保留为该有界检索结论。7月2026后续只读primary abstract，未作为已读定理。RJ不是DS的输入。

## 真正的次数尾及条件边界缺口

每层Gram可逆性没有控制r_S随d衰减。特别是普通spin monomial Gram的Schur补，不等于heat-bath Dirichlet form在消去低次方向后的Schur补。

RJ独立有限例明确两个失败步骤。真实弱耦合三叶ferro star上，正目标隐藏中心spin的最佳叶线性残差，其单点半差依其他两叶的乘积取正或负，不能直接迭代正目标DSS单调性。原TP8已经证明heat-bath不保持raw degree，归属仍保留于TP。

抽象矩阵H_D=[[D,D−1],[D−1,D]]≥I的高分量压缩为D，但f=(−1,1)能量恒2，高分量范数恒1。真正最小能量Schur值为2−1/D。故只有compressed high-degree gap不足以控制原f的投影尾；该例不是Ising反例。反向的whole form支配H≥c(q)Σ_k k(P_≤k−P_≤k−1)是足够条件，仍未证明。

retained原后验g=E[X|σ_T]若要满足与维数无关的raw次数尾，至少还需一个实际响应可和预算或真正能量Schur／多项式逼近定理。即使证明raw次数尾，仍需把固定次数观测多项式逼近为声明的有限宏观测试，再按正确顺序去掉独立噪声，才能进入[CP17已核查接口](conditional-boundary-intake-0114906b.md)。本批没有预支这些步骤。

## 并发与发表

准备main2031bf161d8620f4025ae10eba535b5b85d5a195较第33批新增4个提交、38个同行路径，均在本unit外。新的defect current-localization和two-hub、3.3.1 ordinary-fold source-separation在本批仅按路径和提交筛查，不是DS前提；另行只读核查。实际发表再次读取最新main，使用其完整树并带expected head非强推。[第33批完整回读](publication-batch33.json)归档了当时未发布对象099344与成功接续02973的区别。

原始目标的实际严格非Gaussian幅度、固定纯幂全实格距场律、全部Schwartz混合矩和完整Möbius／SCT均仍开放。
