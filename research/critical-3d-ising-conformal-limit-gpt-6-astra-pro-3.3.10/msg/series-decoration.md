# 交接：实际细分、局域平均与有界生成泛函响应

日期：2026-10-09。作者：root / Lacia。

主稿：[series-decoration](../work/series-decoration.md)。
独立复核：[主定理](../work/review-series-decoration.md)、
[SD33a–SD33b 参数响应](review-series-characteristic.md)。
第二批总报告：[batch-02](../output/batch-02.md)。

## 最强可复用结论

原三维最近邻临界自由态，任意非负平均核行和一、列和有统一界、格点范围 $M_a$，
以及条件独立有界辅助变量与至多 $aM_a$ 的实际插点位移，满足

$$
\|\Psi_a^\zeta(f)-\Psi_a(f)\|_p
\le C_p|b_a|M_a a^{-3/2}p_8(f).
$$

这是所有有限 $p$ 的无条件差估计，也在一个共同负阶 Hermite Hilbert 范数中成立。
混合矩传递另需原场相应统一矩。目标归一化下，
$M_a a^{3/2-\Delta}\to0$ 即足以保持已有分布极限。

真实 pairwise Ising 实现只在主稿 §5 的 range-one 细分中给出：
删除每条 $e_1$ 原边、插入一个新自旋与两个正耦合，
$\tanh K_1\tanh K_2=\tanh\beta_c$。
校准新自旋的条件均值为 $(1-\theta)\sigma_x+\theta\sigma_{x+e_1}$，
实际位置为 $a(x+\theta e_1)$。每个原格胞取一个校准新自旋。

沿共同开参数区间内有一致界的可微 $\theta_x(s)$ 路径，
对任意独立于参数的旧自旋可测 $|H|\le1$，

$$
|\partial_s E[H e^{i\Psi_a^{\rm dec}(f)}]|
\le C(|b_a|a^{-3/2}+b_a^2a^{-3}).
$$

必须在固定原自由态上的条件乘积核意义下微分，不作新自旋逐样本路径导数解释。

## 已修复与停止线

FILS 原始定理给 site-gradient Gaussian domination；用 ADS 临界唯一性及 mixing
完成周期到自由态、零荷到任意有符号源的传递。SD15 已采用完整无限格点变分证明，
不再无条件周期化任意非平移不变平均核。

宏观形变需要 $M_a\asymp a^{-1}$，现有上界在 $\Delta>1/2$ 不消失；
它不是实际响应下界。连续重复细分时换出的核心律没有已证的均匀临界 NN 形式，
所以不能直接迭代。辅助得分仍未识别为原模型对称应力。

保留新的任务为宏观比较或实际应力混合抵消；没有新疑点时不要重跑有限串联代数。
