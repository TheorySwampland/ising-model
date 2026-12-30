# 单点谱预算与平衡双点预算：已发表结果的适用范围

状态：只读来源与使用卡；不是新定理，不是新的独立审稿。整理者 /root，unit 仍为 Ising 3.3.3。原始三维临界非 Gaussian 共形极限目标保持 OPEN。

## 实际来源与读取

固定在实际 commit 2bd8edb45124c287da6ad606b556fe479f3a0698 返回的实际 tree c1a4a37880cc7f8cd989fd4b74cc8e231b65d5a3，11476 entries，truncated=false。以下六件是 3.3.5 的既有主稿和完整审稿；各 unit 不设优先级，使用范围由假设、证明和真实来源决定。

1. [single-observation-spectral-budget.md](https://github.com/TheorySwampland/ising-model/blob/2bd8edb45124c287da6ad606b556fe479f3a0698/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-observation-spectral-budget.md)：14335 B / 197 LF，blob 64db419d6a53b14454d1c6a2347e0e5f8c21e4f6，SHA256 4b5f8ad9a24f70a47e7863adefd884053bbdeaf1e77c266ae5c256034bc56e2d。
2. [review-single-observation-spectral-budget.md](https://github.com/TheorySwampland/ising-model/blob/2bd8edb45124c287da6ad606b556fe479f3a0698/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-single-observation-spectral-budget.md)：19142 B / 193 LF，blob 7a1010b6e58f84d3945a6c734847afe0357072fe，SHA256 138c712aa2174176763efe5b0ad35f4b4c4599f35acf092489aba5b3c844c2d1。
3. [single-observation-endpoint-corollaries.md](https://github.com/TheorySwampland/ising-model/blob/2bd8edb45124c287da6ad606b556fe479f3a0698/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-observation-endpoint-corollaries.md)：4902 B / 83 LF，blob c70097eced30d1602107e7ff90aeafe650d4453d，SHA256 5424e80d8f3b35acad05247304bd2ba21af691b7c470bbb84084f3f92465b5f5。
4. [review-single-observation-endpoint-corollaries.md](https://github.com/TheorySwampland/ising-model/blob/2bd8edb45124c287da6ad606b556fe479f3a0698/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-single-observation-endpoint-corollaries.md)：7617 B / 78 LF，blob 2da0bbdcc88be35b5b054a4401b6df5f14afa258，SHA256 f2c70abccc408b155a0b1c76baac98552ec96b35376a31840f842db79c225403。
5. [equal-pair-variance-payment.md](https://github.com/TheorySwampland/ising-model/blob/2bd8edb45124c287da6ad606b556fe479f3a0698/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/equal-pair-variance-payment.md)：17182 B / 281 LF，blob 837ba1e2e6c23d1136bec81ee4c7814d22f1f6f0，SHA256 06a90682aafb95db4a3fbd7c1f448e8d3acfc353d5e5a750468f94e9a80fcd66。
6. [review-equal-pair-variance-payment.md](https://github.com/TheorySwampland/ising-model/blob/2bd8edb45124c287da6ad606b556fe479f3a0698/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-equal-pair-variance-payment.md)：21339 B / 180 LF，blob baba09b118261da445b6f686e1738c4ff99ae49b，SHA256 91d1cc1518f75e6ae0920da938b2498807045fc991658f723f2562552f83201e。

根实际完整阅读六件共 1012 LF，于 2026-10-09 08:47:31 UTC 完成；双点审稿先前被截断的元数据表在第二次实际显示中补读。前三组完整审稿的已有 PASS、零必修属于其原审稿者。本卡不追加祖先审稿票，也不继承其作者元数据、外部论文或更早祖先的完整阅读。

## 单点：实际期望的正谱表示已经可用

在原自旋翻转对称分布、有界奇可观测量 X、F=E(X sigma_i)>0、整个观察集仅 I={i} 的设定，后验条件均值恰为 F tanh(h)，四阶混合累积量是 F 倍的单自旋四阶累积量。令 u=tq，q 保持源稿的原权，实际观测场 h 的密度含 e^{-u/2} cosh(h)，不能按没有该因子的中心 Gaussian 法则平均。源稿给出的归一化平方预算为
\[
 f(u)=\int_{\mathbb R}e^{-u(1+\xi^2)/2}\,\nu(d\xi),\qquad
 \nu(d\xi)=
 \frac{(1+\xi^2)((\xi^2-3)^2+16)}
 {160\cosh(\pi\xi/2)}\,d\xi .
\]
这里 nu 是概率测度。完整主稿给了 Fourier 轮廓与递推证明，完整审稿逐项核对；因而有限 u 的完全单调性、f(0)=1、f'(0)=-8 以及
\[
 e^{-8u}\le f(u)\le e^{-u/2}
\]
均是可以复用的旧结果。

源稿也已解释为什么不能用一个逐点齐次生成元不等式替代实际平均。在四阶累积量为零的某个实场，平方预算的生成元仍严格为正；该点位于实际密度的支撑中。这排除所试逐点闭合形式，不排除已证的期望预算，也不否定其他多点方法。

## 零强度端点：所有导数存在，不等于可用 Taylor 级数控制正时间

端点主稿及其完整审稿从同一正谱测度证明：谱率 r=(1+xi^2)/2 的所有幂矩有限，但 E_nu exp(sr) 对任意 s>0 均发散。因此 f 在零点的形式 Taylor 级数半径为零。每个固定阶数的带符号余项控制仍然成立；固定阶数余项与全阶收敛是不同的断言。仅计算越来越多的初始导数，不能以该 Taylor 级数取得固定正 u 的一致预算。

同一已发表结果给出固定单点参数下
\[
 f(u)\sim \frac{5\sqrt{2\pi}}{32}\,u^{-1/2}e^{-u/2}
 \quad (u\to\infty).
\]
这没有给出随 R 变化的多点联合极限，也没有把固定 q 的强度渐近改写为原临界模型的尺度一致控制。

## 平衡双点：完整有序张量可以由条件方差支付

平衡双点主稿首先处理 X=sigma_1+sigma_2、两点相关 theta in (0,1)、相同观测强度的实际两自旋模型。它保留完整有序三指标平方和，混合指标项的重数是 3；逐点预算由初始值乘两处后验自旋方差的平均支付。再用真实观测的条件方差塔性质，将期望支付给单自旋 MMSE
\[
 b(u)=e^{-u/2}E[\operatorname{sech}(\sqrt u\,Z)]
 \le e^{-u/2}.
\]
没有把两个相互作用的自旋替换为两个独立公平自旋。

源稿还给出隐藏任意其余自旋时的精确双观测转移：整个观察集恰为 {a,b}，自旋翻转对称、F_a=F_b=F>0、q_a=q_b=r，并保留完整 V。此时
\[
 E[X\mid \sigma_a,\sigma_b]
 =\frac{F}{1+\theta}(\sigma_a+\sigma_b)
\]
可把同一平方张量预算转回原可观测量，得到 Q_4/J_3<=b(tr)。原偶 Gaussian 源的相反格点在源稿明确使用的空间对称性下满足平衡条件；限制“整个观察集恰为该双点”仍不可删除。

双点稿最后核对了未经改造的二维 Fourier/L1 路线：沿一方向 pin 住一个自旋后，另一个自旋的相关平方项仍可非零，原 heat integrand 不可积。它只阻断所试原始 L1 方法；不是“所有正谱表示不可能”的结论。

## 对本 unit 下一步的实际意义

单点和精确平衡双点现在是有完整既有证明的实际期望范例，适合核查常数、观测密度、混合指标和初始成本。它们没有支付如下原问题缺口：

- 随临界尺度增长的整个观察窗口上的平方响应；
- 在其他已观察自旋形成的随机背景中，套用未经重新证明的“单点公式”；
- 从有限初始导数或一条逐点生成元不等式取得所有有限强度的窗口预算；
- 原始源权下的正 Binder 幅度、固定纯幂归一化、唯一全尺度极限或特殊共形协变。

这不是又一套新接口。本卡只保留已可引用的公式与其实际观察集、源权和限序，避免重复证明和越域使用。
