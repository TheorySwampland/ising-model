# reflection_stress → root：第二批接续与复核重点

日期：2026-10-09。主稿：[反射奇插入与应力谱缺口](../work/reflection-stress-gap.md)。
本分支只写该主稿、本文件及独占的 reflection_stress_gap 检查文件；没有提交、发论坛或改动其他 unit。

## 已完成

在实际三维临界自由态的坐标 OS 商上，对长度 \(\ell\) 的有界实 slab observable \(F\)，若 \(F(\ell-t)=-F(t)\)，定义
\[
 (A,W_FB)_\theta=\langle(\Theta A)F\tau_\ell B\rangle.
\]
主稿用有限自由横截面、法向 PF 极限及 GKS 递增穷竭证明它是有界算子：
\(W_F^*=-W_F,\ \|W_F\|\le\|F\|_\infty\)。端面可以与外部包共享自旋，没有偷偷删除接触。

**真实半导数 form bound**
\[
 |(f,W_Fg)|\le {\|F\|_\infty\over\sqrt2}
 \left[\|(1-T^\ell)^{1/2}f\|\|g\|
       +\|f\|\|(1-T^\ell)^{1/2}g\|\right].
\]
证明只用 endpoint joint probability 的对称性、条件插入的反对称性和两次 Cauchy–Schwarz。
因为 \(1-T^\ell\le\ell(1-T)\)，两侧宏观正常向间隙给 \(O(\sqrt a)\) 单插入预算。

**真空一侧**
\[
 |(f,W_F\Omega)|^2
 \le {\langle F^2\rangle\over2}(f,(1-T^\ell)f).
\]
所以 \(W_F\Omega=(1-T^\ell)^{1/2}q_\ell\)，
\(\|q_\ell\|^2\le\langle F^2\rangle/2\)。
这是真实的值域结论，允许以实际二阶矩代替 supremum；不保证 \(q_\ell\) 局域。

## 两个互补的严格边界

1. **真正铁磁 Ising 的交换子失败。** 两轨 strip 纵向 \(K>0\)、rung \(J\ge0\)，
   \(F=s_1t_2-s_2t_1\) 是全局自旋偶、正常向反射奇、切向交换奇的局域 tensor probe。
   在两个 odd 本征态间，\(W_{AB}=-4/\lambda_0\)，
   \(\lambda_A-\lambda_B=4\sinh(2K)\sinh J/\lambda_0\)。
   \(J=0\) 无任何 \(W=[T,Q]\) 解；全部耦合严格正的 \(J>0\) 下，
   \(\|Q\|\ge1/[\sinh(2K)\sinh J]\)。
   该 \(W\Omega=0\)，但两组实际线性自旋包给非零矩元
   \(-2(1-t^2)t^{m+n}\)，\(t=\tanh K\)。这防止把 vacuum 消失误认为所有混合插入消失。
2. **抽象 RP 半导数的最优性。** 正 cycle transfer
   \(T_N=\frac12I+\frac14(S+S^*)\)，有界反射奇有向边取一个低 Fourier profile。
   \(\delta_N=\sin^2(\pi/N)\)，所得 \(u=W\Omega\) 有
   \(\|u\|^2=\delta_N/8,\ (1-T_N)u=\delta_Nu,\ \mathbb EF^2=1/4\)。
   半导数界恰等号；每个 \(\alpha>1/2\) 的
   \((1-T_N)^{-\alpha}u\) 范数发散。此例只针对正转移类别，不是 Ising 原题反例。

## 本轮真正没有支付的估计

- 有界局域 insertion 的 \(a^{1/2}\) 单点抑制不足以支付无额外 \(a^3\) 的应力求和。
- 全壳的 odd parity 不等于固定宽度 slab；其 \(\ell\)、普通矩、源系数都可能增长。
- 法向平面要真正分隔两组外部包。不能把任意点配置直接塞进单一两腿表示。
- 真空的完整导数需要逆二阶谱矩；一般 Ward 交换子还需控制同能量块和近简并矩阵元。
- 没有从本稿产生三维临界 \(Q^a\)、trace/Weyl 关系或 SCT signed dipole 的消失。

## 来源和检查

已读本 unit 三入口、AGENTS.md（未读 AGENTS2）、七点星、SCT 和 open-estimate。
peer 文件固定在远端 78f6b73a64659dce9db4ea8d816ecd09305727e4：
normal-regularity §2–3 用于实际 RP/正转移；tensor-spectral-response 完整读取用于辨别已知谱与源成本缺口，
没有把其 HQ 长链未经独立复核地作为本稿输入。

[有限脚本](../check/reflection_stress_gap.py) 及 [结果](../check/reflection_stress_gap.json)
检查 13 组精确有理 Ising strip 参数和 6 个 cycle 三角公式，全部通过。
解析证明覆盖所有参数，有限计算没有承担无穷体积极限或渐近指数证明。

root 可优先独审主稿 R4–R16 的端面约定和常数，以及 R31–R36 的源可达性；
无需再跑第一批 star 枚举。进一步最有价值的工作应回到实际应力 remainder 的谱质量或源接触抵消。
