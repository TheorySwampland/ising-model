# 第四批整合范围最终独审

日期：2026-10-09。审查者：/root/reflection_stress。未修改报告、作者正文或共享索引，未重跑任何有限检查。

审查完整读取 [batch-04.md](../output/batch-04.md)、新张量主稿 [tensor-conditional-response.md](../work/tensor-conditional-response.md)、发布前版本 [gaussian-loop-bridge.md](../work/gaussian-loop-bridge.md)，并核对本批五份独审记录。谱与 Gaussian 独审分别由 root 和本审查者完成；本轮只做整合范围读回，没有重复旧批主稿验证。

**最终独审闭合，通过。** 没有发现报告把未证明的宏观应力、非零幅度、原题矩前提或完整共形极限当作已有定理。下述四项范围文字补充均已由 root 实施并完成读回；新增 open-estimate §10 的接口也已核对。

## 1. 无 M 与有 M 的边界

- B4.4 是同一个实际 Q⁰ 的条件创新在固定重叠场乘积下的响应，使用原场 M。B4.5 允许任意随 a 变化、模长至多一的 O-record 乘子和特征相位，无 M；没有扩成任意未控制的多项式外态。
- B4.6 是普通 signed variance，对固定局域源的常数可依赖其完整支持和安全 lag。spin-odd 跨团配对只给一条 G 腿，剩余一维核产生 log R；报告没有冒用偶双线性源的可和平方核。
- B4.8 的 polynomial 响应保留 M；其 characteristic 版本没有。真实 pair 路径的线性响应留下 Cov(M_a,F_a)，没有被条件创新小量一并删除。
- B4.9–B4.11 的 nonlinear 结论使用准确保持原 O 边缘的多自旋反项。报告明确区分该作用与会改变 O 边缘的完整 pair 路径，未向改变的测度迁移原态 RP/IR 估计。四维标量扇区及二阶 s²|b_a|a^{-5/2} 项保留，收缩参数窗口的指数正确。
- 非线性环流的高阶碰撞 polynomial 版保留 M，characteristic 版无 M。两项仍需估计的轨道主项未被宣布为零。
- B4.19 与 B4.21 的 characteristic 转换无 M，并保留 exp(q_a/2)。B4.20 的二、四外腿是 connected 插入；任意固定阶使用 M，ordinary products 则使用准确 Gaussian normal product。报告没有将小 q_a 乘未知 raw stress response 后删除。
- 普通条件投影的 L² contraction 与 O(√a) strain estimate 本身无 M；乘任意外部变量仍有其真实范数代价。报告没有称它们为新 OS norm 估计。

## 2. 同一个 Q⁰、NN metric 与三类实际操作

张量主稿 TC2–TC4 与报告 B4.2–B4.3 完全一致：轴向距离二 pair 放在顶点，面对角 pair 放在真实半格中心，非对角完整收缩计两次。每个 pair 的两端同属一个 checkerboard 子格，且是不同顶点；给定 O 后替换 even spin 为 m 才合法。它不是无条件因子化。

原 NN metric 源则每条边连接一奇一偶，用真实边中点的 q_i 采样；B4.8 不能代替 Q⁰ 的同色双创新估计。报告明确说本批另证后一对象，并列出双 Bernoulli collision 和真实采样位置差的预算。这保留了实际 observable 的身份。

条件作用 B4.9 增添多自旋反项，原 pair 路径改变 retained law，辅助 Gaussian 表示保留原 spin marginal；三个操作的概率法则没有混淆。代数 H=[M,B] 所给的 range-two signed tangent 也没有被报告自动解释为所有 absent edges 上的两侧正耦合路径。

## 3. TC26 的系数与统一幅度符号

令 e=e(v_h)。精确式 N=A+T(e^a) 给

\[
[N-(1-Z)T(e)]-[A+Z\widehat T(e)]
=[T(e^a)-T(e)]+Z[T(e)-\widehat T(e)].
\]

因此 TC26 的连续应变差系数准确为 **1**。它与轨道稿使用离散应变时出现的 1−Z 不矛盾；比较对象不同。

报告 B4.12 使用 A+ZT(e^a)，B4.24 使用 A+Z\widehat T(e^a)。这两者的差只有 Z[T(e^a)−\widehat T(e^a)]，故其 O(ε_a) 描述正确。若转到 TC25 的连续 retained tensor，另有已经支付的 O(√a)，不能继续只写 O(ε_a)。

统一幅度对应 N−(1−Z_T)T，与 Gaussian 侧 V−(1−Z_T)Q 的符号一致。报告要求同一有限、非零 Z_T 对 h、外腿数和全部测试统一；没有把微观 shellwise 校准失败当作宏观不存在结论。

## 4. 谱条件与两个有限障碍

B4.22–B4.23 是同一实际规范尾谱的必要充分条件；其条件在原临界态是否成立仍未证明。规范 p=0 谱来自共同好纤维和 Hausdorff 矩唯一性，不是任意选取的 measure-zero fiber 或 sharp plane-wave 向量。

即使轴向四次质量兑现，已有横向误差只给 ε⁴+ε|p|²。二维积分是 ε⁶+ε⁵。报告明确称 O(ε⁵) 为上界，没有据此推断实际 OS norm 发散；全部正间隙 smooth body sources 的 O(1) 平方范数相应需要六次联合质量。局部 score 保留反射字符，并显示安全尾起点的 λ^(N′−4) 因子；增长半径只在 o(R) 的窗口作结论。空间转移谱与动态热浴谱未混同。

tube 的正 covariance 只排除从局部几何推出 exact finite contact 的普遍推理。报告保留它不是原无限三维临界模型，以及不否定该模型 κ 或共形性的限制。

轨道双 shell 障碍针对逐微观外壳用一个 Z 消去一阶源；三缺陷障碍针对固定有限支持的空间原像。报告正确保留宏观 signed cancellation、增长支持和 Gibbs contact 的可能性。固定半径的 L² 下界随 R 快速衰减，没有被解释成固定宏观外态下界。

## 5. 对报告的范围文字建议

向 root 发出三项明确范围补充及一项参数常数说明：

1. B4.6 点明使用的正交坐标法向 e_i,e_j 或正交对角法向 e_i−e_j,e_i+e_j；避免把双普通切片推广为任意两种反射。
2. B4.15–B4.16 明示原像为平移协变局部函数。独审保留此假设，尤其把某一 r_x 的有限缺陷值转回 r_0 的一致 L² 下界时必须保持该条件。
3. §3 第一次定义 q_i 时写明固定光滑紧支，与原 NN metric 定理的实际源范围一致。
4. B4.11 的常数在预先固定的有界 s 区间一致；报告所用的收缩 s_a 窗口属于此范围。

这四项现均已准确写入报告并读回通过，是整合后定理量词的明示，不改变任何已独审通过的数学公式或证明。报告仍完整保留目标场矩前提、非高斯、全实网格唯一性、迹/Weyl、SCT 连接与应力非零归一化等未闭合任务。

## 6. 对应独审记录

本次完整读回/核对的记录为：

- [review-metric-field-response.md](../work/review-metric-field-response.md)：原 NN innovation、固定-record nonlinear action 与标量窗口。
- [review-tensor-conditional-response.md](../work/review-tensor-conditional-response.md)：TC1–TC27、完整支持/安全 lag、双创新、真实张量系数和 TC26。
- [review-nonlinear-loop-contact.md](../work/review-nonlinear-loop-contact.md)：全部轨道和有限障碍，含后增的无 M N11a。
- [review-gaussian-loop-bridge.md](../work/review-gaussian-loop-bridge.md)：G1–G30，本审查者先前已完成独立推导，本轮读回最后版本。
- [review-shear-contact-spectrum.md](../work/review-shear-contact-spectrum.md)：C1–C26，含反射字符与低块必要性的最终修订。

## 7. 新 open-estimate §10 的最终接口读回

按 root 追加的范围任务，完整读回 [open-estimate.md](../work/open-estimate.md) 的新 §10，仅核对接口，没有重审旧证明。

- (10.1)–(10.4) 明确同一个 Q⁰、真实条件张量和 polynomial/characteristic 的 M 区别；连续应变差的系数为一，O(√a) 未遗漏。
- (10.5) 是尚未证明的统一幅度义务，Z_T 对全部 h、源数与测试统一；没有把预测张量定义本身称为应力构造。
- (10.6) 准确保留条件特征乘积，而非仅保留条件均值相位。固定 a 的 Schwartz 采样是绝对可和，故此无限乘积合法；也未把无权重的相位近似误差直接乘未知大小的 raw tensor。
- (10.7) 的轨道条件投影与棋盘条件投影使用不同下标，未混同；Gaussian 接口 (10.8)–(10.9) 保留去卷积和正确的无 M 范围。连续/离散应变转换的既有误差仍由前段控制。
- (10.10)–(10.12) 保持同一实际空间谱、条件性及 ε⁵ 仅为上界的含义；动态热浴谱未被代入。退出线保留全部原题义务。

新增接口通过。本记录最终冻结，没有新增研究、修改其他文件或提交。

