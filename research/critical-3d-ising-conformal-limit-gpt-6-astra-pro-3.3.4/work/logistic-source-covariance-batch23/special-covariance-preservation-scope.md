# Aligned logistic stage 1：保存与筛查范围补记

作者：audit_response。日期：2026-10-08 UTC。仅保存 scratch 探索，归下一自然研究批次；不修改已经冻结的 batch21／batch22、其他 unit 或本目录既有 stage1 稿、代码与结果。本补记不是非作者审查。

## 1. 已保存结论与真实未决量词

固定 peer snapshot 为 3a3508a4335e81173eb42b3517cce6b2e4fddad2。LD 主稿及其完整独审的 exact bytes、blob、SHA-256 和实际阅读范围，已保存在本目录 LD.md、LD-review.md、metadata.json 与 special-covariance-stage1.md；本补记不扩大此前登记的祖先阅读。

沿用实际原 allocation 法则及原非负 source，aligned 统计满足
\[
 E(dT)=\sqrt A,\qquad v=ET^2\le1.
\]
peer 已付的 normalized logistic channel
\(P(Y=y\mid q)=[1+y\tanh(\theta T)]/2\)
在 \(\theta=1/3\) 有
\[
 b\ge\frac29\sqrt A,\qquad
 \operatorname{Cov}(f,g\mid Y=y)=b^2-\delta
\]
且两种输出 y 都成立。一般要证明的特殊 source covariance 非正仍未解决；其他 posterior 的 generic FKG 失败不能代替这个 source-specific 判断。

stage1 已解析得到以下有限或固定 source 子类和条件：

1. 对全部 \(\theta\ge0\)，原 FKG tail 的非负性给 \(0\le b_\theta\le\theta\sqrt A\)，并有
   \[
   b_\theta^2\le\theta^2
   \min\{A,\ v[\delta+\operatorname{Var}(m)]\}.
   \]
2. \(\operatorname{Var}(m)\le8\delta\) 足以支付 \(\theta=1/3\) 的符号；更精确条件是 \(v[\delta+\operatorname{Var}(m)]\le9\delta\)。这未证明对原临界 macroscopic Gaussian source 一致成立。
3. 使用不超过两个 q 坐标的非负线性统计，在任意 logistic strength 下具有精确 subconvex one-coordinate expansion，因此 \(b_\theta^2\le\delta\)。source 本身可以跨很多点，不要求观测坐标独立。
4. 对真实独立 connected components B，令 \(p_B=C_B/C\)、\(\tau_B=\sum_{i\in I\cap B}u_i^2\)，原 source moments 给
   \[
   \delta=\sum_Bp_B^2\delta_B,\qquad
   A\le\sum_Bp_B^2\tau_B\delta_B.
   \]
   因而每个 source-bearing component 的 \(\tau_B\le9\) 时，指定的 \(\theta=1/3\) covariance 非正。减小 \(\theta\) 的一般修正保留 \(\tau_*=\max_B\tau_B\) 成本，没有得到 dimension-free 改进。
5. 每个 source-bearing component 中仅有一个非零 source 点时，原完整 allocation 的 m 恒等于一；于是任意 bounded odd response 也有 \(b^2\le\delta\)。

凡是上述条件支付了 \(\theta=1/3\) 的符号，结合 peer 下界便有 \(\delta\ge4A/81\)。这是带明确子类／条件的原 A 支付，不是已证明的实际临界统一振幅。component trace 子类本身还已有更直接的 \(\delta\ge A/\tau_*\)，不能将 logistic 改写声称为更强数值估计。

## 2. 程序执行记录：未找到候选不等于执行失败

既有 finite_gate_screen_v1.py 和其原 JSON 记录的是该冻结代码的唯一作者执行：通过，没有此前执行版本或失败调用。此次保存读回没有再次运行该数学程序。所谓“失败”仅指限定筛查没有找到正 covariance 候选，不是程序失败，也不是一般 covariance 定理。

程序从真正 finite pair-Ising 原 spin 权
\(\prod_e(1+t_e\sigma_i\sigma_j)\)
精确归一，全部使用 Fraction。它只计算原 C、第四矩、相关矩阵和 necessary gate \(A>9\delta\)；没有计算 logistic transcendental expectation b，也没有声称数值正／负 posterior covariance 的直接枚举。

保留的执行计数为：

| 记录 | 数量 |
|---|---:|
| finite graph fixtures | 17 |
| source choices | 70 |
| nonempty observation sets | 4,890 |
| original spin atoms（按 graph 合计） | 1,232 |
| necessary gate passes | 0 |
| logistic expectations evaluated | 0 |
| 作者数学程序执行 | 1 次，通过 |
| 本次保存时重跑 | 0 次 |

脚本 hash 嵌在 result JSON 中；其原字节与 stage1-identities.json 全部匹配。每个 source 的最佳测试子集及有理比值均保存，最高 \(A/\delta=1024000/857071\)。四独立 dimers 的 \(C=32/3,\delta=3/16,A/\delta=16/15\) 作为实际原模型校准保留。

## 3. 必须补清的筛查范围：所有设计已在解析子类内

本次完整读回脚本后，应明确指出：这些 fixtures 的每个 connected component 最多只有六个顶点。十五个 path6／cycle6／star6／complete6／K3,3 graphs 的 connected components 为六点；四 dimers 各为两点；AR graph 为三点路径加一个独立点。

operator 条件的对角项给 \(u_i^2\le1\)。因此这些设计无论选择哪个 observation subset，均有
\[
 \tau_B\le |I\cap B|\le6<9
\]
（本次用的 conservative uniform strengths 也满足这一点）。由上面的解析 component bound 已知
\[
 A\le6\delta.
\]
**所以全部 4,890 designs 事先就不可能越过 gate \(A>9\delta\)。它们没有触及一般 aligned logistic 问题的未付区域。**

这些 exact 数值可保留作 normalization 和 finite-source algebra 校准，但“零 gate-pass”不是对未付大 connected observation region 的额外证据，也不能支持一般 sign conjecture。这一限制在保存时单独显式登记，避免下一轮重复同一类必败候选筛查。

这里有两个不同阈值：两个坐标的 subconvex Fourier reduction 支付所有 \(\theta\)；在指定 \(\theta=1/3\) 和 operator 条件下，component trace 方法已额外支付到 \(\tau_B\le9\)。三坐标的 cubic Fourier 项出现，只说明前一种表示开始失效，并不意味着三个坐标已进入指定 channel 的未解区域。

真正可能反驳指定符号的设计至少须有一个 source-bearing component 满足 \(\tau_B>9\)，从而在其中观察至少十个坐标；还必须通过更严格的实际 gate \(A>9\delta\)，随后在原法则下直接判断 b。前两项只是必要条件，不能推出 covariance 正。本文没有执行这类新增筛查。

## 4. 保留的失败路线与下一步边界

纯 Cauchy 支付留下 \(\operatorname{Var}(m)\)；SF 等 unrestricted finite-model 结果不能给这一项一个普遍 \(8\delta\) 上界，也不能据其反例自动判断 aligned T。component trace 支付留下 \(\tau_*\)，原 operator norm 条件不控制这个 trace 随 connected region 增长。两个坐标的 subconvex mixture 也未扩张成一般高维表示。

因此目前没有得到一般 aligned logistic covariance 的实际 finite-Ising 反例，也没有得到无 trace 成本的普遍非正证明。完整 q-only nonlinear recovery 的其他反例不能替代此处特定 aligned weak observation 的检验。

本保存阶段没有新数学执行，也没有修改旧结果以冒充新版本复跑。保存核验只读取原 JSON、校对 hash、核计数与 source-specific 最大值；不计为新的数学 checker 或独立审查。最终 package identities 绑定本补记、原 stage1 稿、原代码、原结果、原 source 副本及既有身份记录。原题的实际临界统一正幅度、固定纯幂／全实 mesh 唯一非高斯场与完整 Möbius 协变仍未由本探索解决。
