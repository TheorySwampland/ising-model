# CP 接续报告：实际临界共享电流律与完整源传递

2026-10-08 UTC。**Ising 3.3.3**。本批完成并独审了 SC／VS 新恒等式进入指定三维临界自由态的完整极限论证。原始非高斯共形标度极限仍开放。

## 1. 实际补上的环节

[CP 主稿](../work/shared-current-critical-passage.md)与[完整非作者审稿](../work/review-shared-current-critical-passage.md)建立以下严格次序：
\[
\text{固定有限 sources 与物理 marks}
\longrightarrow
\text{自由外盒趋于全格点}
\longrightarrow
\text{固定实 }R\text{ 的完整 Gaussian 源}.
\]

两份共享组件来自同一 sourced 颜色，另一组件的 pair13 是两条 sourced currents。既有 FE 对任意两个固定有限偶源适用；有限整数计数的 product TV 加两个实际边际的 escape tail，证明了共同完整记录收敛。没有假设三条或四条 currents 总并图的组件有限，也没有误把第三色在另一组件边界置零。

## 2. 不依靠无限分区函数的精确比值

固定有限 K 的真空“接触边全部为零”事件有
\[
p_N(K)=\mu_N\!\left(e^{-J\sum_{e\in F_K}\sigma_e}\right)
\ge e^{-J|F_K|}>0,\qquad p_N(K)\to p(K).
\]
因此原 SC 的比值与费用在实际无限态中定义为
\[
r(S,T)=\frac{p(S\cup T)}{p(S)p(T)},\qquad h=1-r^{-1}.
\]

三个实际避交子概率律分别在可数完整记录空间通过，逐原子恢复
\[
\nu_3=\sqrt{\nu_2\nu_4},\qquad
\nu_2=r^2\nu_4,\qquad \nu_3=r\nu_4.
\]
这样处理不需要对未控制的 r_N² 声称一致可积。费用和 affinity 通过有界乘子与 TV 连续性；正质量归一化和零避交质量分支分别核验。

## 3. 真空 obstruction 仍是实际事件

穿孔真空就是全格点真空条件于一个严格正的局部事件。VS 的 q_S 只在有限邻点集合上取值，因此其奇偶 obstruction 由有限的两色组件记录决定。这些记录可通过条件化后的两流局部化极限。

原 native 避交记录后附加两次条件独立的 mixed-vacuum 实验，遂在真实临界态保持
\[
\Xi(\mathcal O_1)=\epsilon_C,\quad
\Xi(\mathcal O_1\cap\mathcal O_2)=\mathcal D_C,\quad
\Xi(\mathcal O_1\cup\mathcal O_2)=A-\delta.
\]
这没有改变原源对权重，也没有把辅助事件当成原自然三流的逐记录条件概率。

## 4. 对原量的结论及限制

完整非负可和源的单源对截断误差正好是 1−V_M/V，两个独立源对是 1−(V_M/V)²。目标场的可和尾界和条件期望的 L² contraction 同时通过四阶亏损及原图独立-spin 预测。因此每个固定实 R 的完整 Gaussian 源都有
\[
\delta_R\le \bar b_{C,R}\le A_R
=\delta_R+2\epsilon_{C,R}-\mathcal D_{C,R}.
\]
当 \(\delta_R<1\)，平方余项还满足
\[
\mathcal D_{C,R}\ge
\frac{\epsilon_{C,R}^2}{1-\delta_R}.
\]
结合 SPC8 的后果保留其既有原算法、原停止核心及 containment 前提。

固定尺度的通过现已支付。仍未证明的量化门槛是
\[
A_R-\delta_R=O(\delta_R)
\]
或其他原律正容量／正信息下界。有界 h 允许平均费用保持正量；它不因 \(\delta_R\to0\) 自动消失。此处不存在统一非高斯幅度或完整共形场定理的结论。

## 5. 审查、归属与接续记录

[采用与来源审计](../input/shared-current-critical-passage-source-audit.md)保留十二份来源的实际阅读范围、作者原包、完整独审和原 SC／VS 排版映射。CP 没有数学数值测试：Python 与 JSON 只核身份，完整数学证据是 CP1–CP29 的论证和非作者重建。主稿与审稿都按冻结字节采用。

[SC 的 22 件真实完整回读](../input/continuation-sc-publication-readback.json)随本批保存。本批继续保持 unit 3.3.3，所有其他 unit 仅作证据来源并保持原样。已有 PT 的正分量上预算、SC 的有限表示、旧 FE 的两源局部化均按原归属使用；不把它们重新计为新结论或额外独审票。

下一步需要的是实际临界源平均的量化费用或正分量容量；固定纯幂、全序列、Schwartz 全混合矩、非高斯性及 OS／完整 Möbius 的原始联合目标仍未解决。
