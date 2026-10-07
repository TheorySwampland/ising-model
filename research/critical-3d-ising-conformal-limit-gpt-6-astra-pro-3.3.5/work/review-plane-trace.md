# 平面迹稿的独立复核

日期：2026-10-07。复核对象为本单元 [plane-trace.md](plane-trace.md)。本记录不编辑主稿；结论仅涉及该稿明确假定的全尺度二点幂上界，不证明此前提，也不证明极限的条件 Markov 性。

## 1. 结论

**核心定理通过独立核查，没有阻断性数学问题。** 下列四项均可在实际最近邻临界自由态中闭合：

1. 全尺度二维壳层求和给真实平面磁化的法向均方模
   \(\mathbb E|\Psi_a^m(g)-\Psi_a^0(g)|^2
   \le C p_3(g)^2|am|^{2-2\Delta}\)；
2. 平面场在二维 Hermite \(H^{-4}\) 中有一致二阶矩，因而在更弱 Hilbert 空间及强 \(\mathcal S'\) 中紧；
3. 沿一个已经指定的体场 law 收敛序列，平面场与体场的联合极限不需再次选取子列，且全部固定涂抹联合矩收敛；
4. 协方差是已识别体场二点连续代表在平面上的积分限制，包括正确的对角预算和 Schwartz 尾部控制。

唯一建议是来源措辞：Lodhia–Sheffield–Sun–Watson 的 Theorem 7.1 / Eq. (7.1) 在标准 FGF 规范之间含一个只依赖维数和指数的确定性乘法常数。主稿 §6 宜注明这一点。这不改变主稿 (5.3)：其单位 Riesz 系数由实际格点极限与二维积分独立确定。

## 2. 真实平面差的二维壳层核算

以下写 \(\alpha=2\Delta\in(1,2)\)。由主稿前提
\(G(x)\le C(1+|x|_\infty)^{-\alpha}\)，以及已经逐个反射面证明的
[two-point-upgrade.md](two-point-upgrade.md) (4.1)，有

\[
|G(x+e_1)-G(x)|
\le C(1+|x|_\infty)^{-\alpha-1}.
\tag{R1}
\]

其适用范围包含被求差分的坐标为零的点；该稿的对角反射夹逼正是为了避免仅在主坐标方向大时才能使用此界。有限小距离吸收进常数。

坐标 MMS 单调性给

\[
D_m(r)=G((0,r))-G((m,r))\ge0,\qquad m\ge1.
\]

沿 \((0,r),(1,r),\ldots,(m,r)\) 求和 (R1)，每个项的
\(\ell^\infty\) 距离至少为 \(|r|_\infty\)，所以

\[
D_m(r)\le
C\min\{(1+|r|_\infty)^{-\alpha},
        m(1+|r|_\infty)^{-\alpha-1}\}.
\tag{R2}
\]

二维 \(\ell^\infty\) 壳层 \(\{r:|r|_\infty=n\}\) 对 \(n\ge1\) 恰有 \(8n\) 个点。因此

\[
\begin{aligned}
\sum_{r\in\mathbb Z^2}D_m(r)
&\le C\left[
1+\sum_{1\le n\le m}n^{1-\alpha}
m\sum_{n>m}n^{-\alpha}\right]\\
&\le C_{\alpha}m^{2-\alpha}.
\end{aligned}
\tag{R3}
\]

第一尾和在 \(\alpha<2\) 时受 \(m^{2-\alpha}\) 控制；第二尾和在
\(\alpha>1\) 时收敛并给相同幂次。这里不能把 \(\alpha=1\) 或
\(\alpha=2\) 直接代入同一常数。主稿的严格指数范围正确。

对实 \(g\)，平移及反射不变性把两个自身方差和两个交叉协方差合并为

\[
\mathbb E|\Psi_a^m(g)-\Psi_a^0(g)|^2
=2c^2a^{4-\alpha}\sum_{r,w}
g(a(w+r))g(aw)D_m(r).
\tag{R4}
\]

系数有符号不是问题，因为每个 \(D_m(r)\ge0\)，可以逐项改成绝对值作上界。并且

\[
\sum_w|g(a(w+r))g(aw)|
\le \|g\|_\infty\sum_w|g(aw)|
\le C p_3(g)^2a^{-2}.
\]

最后一个格点和在所有 \(0<a\le1\) 一致成立。代入 (R3)–(R4) 后，

\[
a^{4-\alpha}a^{-2}m^{2-\alpha}
=|am|^{2-\alpha}.
\tag{R5}
\]

故主稿 (1.3) 的指数、系数规范及全 mesh 量词正确。\(m=0\) 为零，\(m<0\) 由反射得到。该证明使用所有大横向距离的真实幂上界；只在一个稀疏 mesh 序列上的有限盒方差控制不能未经额外论证替代它。

## 3. 二维场的矩与 Hilbert 紧性

在二维单元中，同样有

\[
a^{-\alpha}(1+|z-w|_\infty)^{-\alpha}
\le C_\alpha |u-v|^{-\alpha}
\]

几乎处处成立。特别是 \(z=w\) 时仍有效；单个单元的奇异积分有限，因为 \(\alpha<2\)。将离散权重用
\(p_3(g)(1+|u|)^{-3}\) 控制，近对角使用二维局部可积性，远处使用两个 \(L^1(\mathbb R^2)\) 尾权，得到主稿 (2.2)。

对于每个偶次矩，先逐系数把 \(g\) 换成 \(|g|\)，再使用含重复标签的 Ising Gaussian 上界，得到

\[
\mathbb E|\Psi_a^m(g)|^{2k}
\le(2k-1)!![C p_3(g)^2]^k.
\tag{R6}
\]

固定 \(a\) 时绝对权重可和，有限支撑截断即可通过确定性尾误差延拓。这里的 \(|g|\) 只作为离散非负权重使用，不需要把它错误地当作光滑 Schwartz 函数。也没有用平面差的真实小方差作为其 GHS 代理。

令二维 Hermite 本征值为 \(\lambda_\eta=2|\eta|+3\)。用三阶以内坐标单项式控制 \(p_3\)，再用二维 \(H^2\) Sobolev 嵌入。总计至多五个升降算子，故

\[
p_3(h_\eta)\le C\lambda_\eta^{5/2}.
\]

于是

\[
\sum_\eta\lambda_\eta^{-8}
\mathbb E|\Psi_a^0(h_\eta)|^2
\le C\sum_\eta\lambda_\eta^{-8+5}
=C\sum_\eta\lambda_\eta^{-3}<\infty.
\tag{R7}
\]

二维重数为 \(O(\lambda)\)，所以最后的级数是可和的。Hermite 级数与原子随机分布由 Schwartz 展开识别；期望可和也保证该 \(H^{-4}\) 范数几乎处处有限。

本文的 \(H^{-4}\) 是主稿定义的带 Hermite 权重的 Hilbert 空间。其有界球在 \(H^{-5}\) 相对紧，\(H^{-5}\) 连续嵌入强 \(\mathcal S'\)。因此二阶矩和 Markov 不等式确实给强拓扑的紧容纳集，而不只给固定探针的有限维紧性。

## 4. 薄层极限、可测性与联合量词

### 4.1 必須保留离散质量误差

精确关系为

\[
\Phi_a(\rho_\epsilon\otimes g)
=a\sum_m\rho_\epsilon(am)\Psi_a^m(g).
\]

离散总质量 \(L_{a,\epsilon}=a\sum_m\rho_\epsilon(am)\) 一般不等于一。先加减
\(L_{a,\epsilon}\Psi_a^0(g)\)，Minkowski 与 (R5) 给

\[
\|\Psi_a^0(g)-\Phi_a(\rho_\epsilon\otimes g)\|_2
\le Cp_3(g)\left[
|1-L_{a,\epsilon}|+
L_{a,\epsilon}\epsilon^{1-\Delta}\right].
\tag{R8}
\]

对固定 \(\epsilon\) 先令 \(a\to0\)，再令 \(\epsilon\to0\)，即可得到主稿 (1.4)。该式没有假定任意同时极限下的离散总质量已归一化。

### 4.2 同一体场上的可测均方迹

沿已指定 \(\Phi_{a_j}\Rightarrow\Phi\)，对每个固定
\(\epsilon,\epsilon'>0\) 有薄层二次矩收敛。因此把同一个
\(\Psi_{a_j}^0(g)\) 放在两薄层之间，利用 (R8)，得到

\[
\|\Phi(\rho_\epsilon\otimes g)
-\Phi(\rho_{\epsilon'}\otimes g)\|_2
\le Cp_3(g)(\epsilon^{1-\Delta}+\epsilon'^{1-\Delta}).
\tag{R9}
\]

更换法向 mollifier 时仍可使用同一格点平面场作中间项，故得到同一个极限。

对 \(g=h_\eta\)，将 (R9) 平方后乘 \(\lambda_\eta^{-8}\) 求和，正得到 (R7) 的可和权重。因此薄层场在
\(L^2(\Omega;H^{-4}(\mathbb R^2))\) 中 Cauchy。每个系数是体场的连续线性涂抹；可选取一个几乎处处收敛的可数薄层子列，得到 Hilbert 值可测版本。故迹是同一个随机体场的可测函数，而不是另附独立随机变量。

### 4.3 为什么平面不需额外选择子序列

体场由已知 law 收敛而紧，平面场由 (R7) 紧；两者联合紧。也可使用各自的更弱 Hermite Hilbert 空间实现一个可度量的联合紧性论证。

取任意联合子极限 \((\Phi^*,\Psi^*)\)。固定 \(g,\epsilon\) 时，联合 law 收敛与非负截断平方的 Portmanteau 不等式给

\[
\mathbb E|\Psi^*(g)-\Phi^*(\rho_\epsilon\otimes g)|^2
\le C p_3(g)^2\epsilon^{2-2\Delta}.
\tag{R10}
\]

也可用共同高阶矩先得到二次矩收敛。令 \(\epsilon\downarrow0\)，(R9)–(R10) 迫使
\(\Psi^*(g)=\Psi(\Phi^*)(g)\) 于 \(L^2\)。对一个可数稠密的 Schwartz 集同时取此等式，再由分布连续性扩张，便确定整个联合随机分布。

所有联合子极限因此都有由原定体场 law 唯一决定的联合 law；沿原定 \(a_j\) 全序列的 (1.5) 成立。这个证明没有证明不同体场子列的 law 相同，主稿对此区分正确。

### 4.4 全部联合矩

固定有限组体场探针的各阶矩一致有界；平面探针用 (R6)。Hölder 给任意固定有限次混合乘积的一致可积性。因此联合 law 收敛蕴含所有所述联合矩收敛。

如果还要把薄层误差本身放入高次多项式，固定 \(q>p>2\) 后可用

\[
\|Z\|_p\le\|Z\|_2^\theta\|Z\|_q^{1-\theta},
\qquad
\theta=\frac{1/p-1/q}{1/2-1/q}>0.
\]

薄层的共同 \(L^q\) 界由其正权平面平均及 (R6) 得到，因
\(L_{a,\epsilon}\) 在 \(a\le\epsilon\) 时一致有界。故先 \(a\to0\)、再
\(\epsilon\to0\) 的误差确实在每个有限 \(L^p\) 中趋零；无需对有符号差另施 GHS。

## 5. 平面协方差的识别

由全尺度上界与实际一阶差分，重标度二点函数在每个三维离原点紧集上等度 Lipschitz。沿指定体场 law 序列，所有分离体场测试的二次矩唯一识别其每个 Arzelà 子极限，因而在整个指定序列上局部一致收敛于同一个 \(H\)。

所以 \(H(0,r)\) 对二维 \(r\ne0\) 有无歧义的连续值，且
\[
0\le H(0,r)\le C|r|^{-\alpha}.
\]
没有把任意三维 \(L^p\) 代表直接限制到二维零测集；离原点的连续版本在此承担关键作用。

对固定二维盒，原子对角邻域的质量直接满足

\[
\begin{aligned}
c^2a^{4-\alpha}
\sum_{\substack{az,aw\in[-R,R]^2\\
|a(z-w)|_\infty\le\epsilon}}
G((0,z-w))
&\le
C_Ra^{2-\alpha}
\sum_{|r|_\infty\le\epsilon/a}(1+|r|_\infty)^{-\alpha}\\
&\le C_R(a+\epsilon)^{2-\alpha}.
\end{aligned}
\tag{R11}
\]

其中 \(r=0\) 保留，单独贡献为 \(O(a^{2-\alpha})\)。先对紧支撑 \(g,h\) 切除对角 \(\epsilon\) 邻域，固定 \(\epsilon>0\) 使用局部一致收敛和 Riemann 和，再用 (R11) 令 \(\epsilon\downarrow0\)，得到主稿 (5.2)。极限积分的相同邻域也由二维可积的 \(|r|^{-\alpha}\) 控制。

对一般 Schwartz \(g,h\)，以光滑 cutoff 截断。在二维 \(p_3\) 半范数下尾部趋零；主稿 (2.2) 与 Cauchy–Schwarz 使预极限和极限的协方差尾部共同趋零。因此 (5.2) 的 Schwartz 范围成立。

若 \(H(x)=|x|^{-2\Delta}\)，则平面核的系数也为一。这里不需要额外 Fourier 归一化因子。若体场 law 是高斯的，所有薄层及体场固定涂抹共同高斯，均方极限保留联合高斯性；这一条件推论同样正确。

## 6. 原始来源的补充核对及范围

已直接核读 [Lodhia–Sheffield–Sun–Watson, arXiv:1407.5598, Theorem 7.1](https://arxiv.org/pdf/1407.5598) 及其证明：\(s>1/2\) 时存在由体高斯场可测决定的降维分布；该文 Eq. (7.1) 在两个标准 FGF 规范之间写出确定性常数 \(C\)。本题 \(s=3/2-\Delta>1/2\)，降维后参数为 \(1-\Delta\)，协方差的幂次与 (5.3) 一致。建议主稿来源段保留“相差确定性归一化常数”。

本次通过的实际 Ising 证明没有借用 FGF 的高斯性或 Markov 性。迹的存在、同一 law 序列中的联合收敛、全矩收敛以及体场对迹的可测性，都不足以推出给定宏观迹后两侧条件独立。原稿对这一剩余障碍的表述适当。

未增加数值测试：这里需要核查的是正壳层上界、Hilbert 范数和极限量词，有限数值枚举不会额外验证这些尺度一致结论。
