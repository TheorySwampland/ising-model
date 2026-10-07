# 平面条件预测与高斯残差的独立复核

日期：2026-10-07。对象为本单元 [boundary-prediction.md](boundary-prediction.md)，包含新增 §5.1–5.2 的线性障碍与三次修正。本文不修改主稿。

## 1. 核查结论

**核心公式、严格符号和有限体积极限顺序全部通过。** 已独立核算：

- Gamma / Bessel / Stieltjes 三种表达中的全部 \(2,\pi,\Gamma\) 因子；
- 正谱密度的概率归一化、非退化性及完整平面条件协方差的严格正性；
- Gaussian 平面闭线性空间投影的定义域与紧支撑平面测试的逼近；
- 先固定 mesh、再令自由外盒趋于无限、最后沿指定场 law 序列取极限的顺序；
- 非 Gaussian 情形下只能使用线性投影的范围，以及三次修正的四阶与六阶矩系数。

主稿没有证明实际 (BP)、(BA) 或 (BC)。这些仍是须从固定最近邻临界模型估计的输入；严格高斯残差本身不产生实际模型的预测误差上界。

来源段有一项措辞建议：Lodhia–Sheffield–Sun–Watson §5 末段陈述正整数 \(s\) 时的更强边界 germ 可测性，宜写成“该文在正整数 \(s\) 时进一步得到”，避免把文中的充分条件表述成已证的全范围充要条件。本题分数区间的平面残差已由主稿直接证明，不依赖这种反推。

## 2. 有限盒条件期望：没有提前取无限边界

令 \(\mathcal B_N\) 包含有限对称自由盒平面 \(x_1=0\) 的全部自旋。固定这些自旋后，最近邻 Gibbs 指数分成正半边、负半边和一个已固定的平面项。正负两侧因此条件独立。反射逐点固定该平面，并交换两份相同形状的宏观包，故

\[
\mathbb E[X^+_{a,N}\mid\mathcal B_N]
=\mathbb E[X^-_{a,N}\mid\mathcal B_N]
=M_{a,N}.
\]

对任意真实 \(\mathcal B_N\)-可测平方可积 \(P_{a,N}\)，条件期望的 tower 性质给

\[
\begin{aligned}
\mathbb E[X^+_{a,N}X^-_{a,N}]&=\mathbb EM_{a,N}^2,\\
\mathbb E[X^+_{a,N}P_{a,N}]&=\mathbb E[M_{a,N}P_{a,N}].
\end{aligned}
\]

于是主稿 (2.4) 是精确的平方展开，没有遗漏常数项或要求 \(P\) 预先中心化。

必须区分两种极限对象。固定 \(a\) 后，测试支撑中的格点有限。对充分大 \(N\)，(2.4) 左侧是同一个有限自旋多项式在自由盒态中的期望，故它有实际自由态极限 \(\mathcal E_a(P)\)。因此右侧数值
\(\mathbb E|M_{a,N}-P_{a,N}|^2\) 的极限也存在。这个论证没有声称 \(M_{a,N}\) 本身收敛到某个无限半空间条件均值。

沿已指定的体场 law 子序列，平面迹的联合 law 和全部矩收敛已由
[review-plane-trace.md](review-plane-trace.md) 独立通过。因此
\(\mathcal E_a(P)\to\mathcal E_\Phi(P)\)。其中测试函数、次数和系数都必须在
\(a,N\) 极限前固定。允许不同目标误差选择不同 \(P\)，不允许同一次 mesh 极限中不断更换 \(P\)。

这证明了主稿 (BP) 中的
\(\limsup_j\lim_{N\to\infty}\) 顺序。没有用无限体积 DLR 的尾事件或条件独立性稳定性替代这一步。

## 3. Fourier 常数的独立推导

记

\[
\nu=1-\Delta\in(0,1/2),\qquad
s=3/2-\Delta=\nu+1/2\in(1/2,1).
\]

使用主稿的非酉 Fourier 规范
\(\widehat h(p)=\int e^{-ip\cdot z}h(z)\,dz\)。

### 3.1 Gamma 积分和 \(F_p(0)\)

由

\[
(t^2+|z|^2)^{-\Delta}
=\frac1{\Gamma(\Delta)}
\int_0^\infty u^{\Delta-1}e^{-ut^2-u|z|^2}\,du
\]

以及二维 Gaussian 变换

\[
\int_{\mathbb R^2}e^{-ip\cdot z-u|z|^2}\,dz
=\frac\pi u e^{-|p|^2/(4u)},
\]

得到主稿 (3.2)。在 \(p=|p|>0\)、\(t=0\) 时令
\(v=p^2/(4u)\)，则

\[
\int_0^\infty u^{\Delta-2}e^{-p^2/(4u)}\,du
=2^{2\nu}p^{-2\nu}\Gamma(\nu).
\]

因此

\[
F_p(0)=
\frac{2^{2\nu}\pi\Gamma(\nu)}{\Gamma(\Delta)}p^{-2\nu}.
\tag{R1}
\]

原核在横向无穷远不绝对可积，故这里应如主稿所述先按温和分布解释。对 \(p\) 留在远离零的紧集时，积分表达是普通平滑函数；整个谱密度在 \(p=0\) 附近仍局部可积，不另出现零频 delta 项。

当 \(t>0\)，标准 Gamma 积分的变量交换给

\[
\int_0^\infty u^{-\nu-1}
e^{-ut^2-p^2/(4u)}\,du
=2(2t/p)^\nu K_\nu(pt).
\]

除以 (R1)，正得

\[
\frac{F_p(t)}{F_p(0)}
=\frac{2^{1-\nu}}{\Gamma(\nu)}
(pt)^\nu K_\nu(pt).
\tag{R2}
\]

### 3.2 Stieltjes 表达与 Jacobian

三维单位 Riesz 核的 Fourier 密度为

\[
A_\Delta(q^2+p^2)^{-s},\qquad
A_\Delta=\frac{2^{2s}\pi^{3/2}\Gamma(s)}{\Gamma(\Delta)}.
\tag{R3}
\]

对 \(0<s<1\)，将 Stieltjes 积分代入，并对法向频率作带
\((2\pi)^{-1}\) 的逆 Fourier 变换。每个 resolvent 给

\[
\frac1{q^2+p^2+\lambda}
\longmapsto
\frac{e^{-\sqrt{p^2+\lambda}|t|}}{2\sqrt{p^2+\lambda}}.
\]

再令 \(E=\sqrt{p^2+\lambda}\)，有 \(d\lambda=2E\,dE\)，恰好消掉分母 \(2E\)。因此

\[
F_p(t)=A_\Delta\frac{\sin\pi s}{\pi}
\int_p^\infty(E^2-p^2)^{-s}e^{-E|t|}\,dE.
\tag{R4}
\]

主稿 (3.4) 没有缺少因子 \(2\) 或 \(\pi\)。

### 3.3 概率质量与两个常数体系的一致性

设 \(Q=E/p\)。在 \(t=0\) 时令 \(y=Q^{-2}\)，得到

\[
\int_1^\infty(Q^2-1)^{-\nu-1/2}\,dQ
=\frac12\int_0^1y^{\nu-1}(1-y)^{-\nu-1/2}\,dy
=\frac{\Gamma(\nu)\Gamma(1/2-\nu)}{2\sqrt\pi}.
\tag{R5}
\]

故主稿 (3.5) 的密度

\[
\frac{2\sqrt\pi}{\Gamma(\nu)\Gamma(1/2-\nu)}
(Q^2-1)^{-\nu-1/2}\mathbf1_{\{Q>1\}}
\]

确实是概率密度。在 \(Q=1\) 处可积依赖 \(s<1\)，在无穷远可积依赖
\(2s>1\)；两个条件正是 \(0<\nu<1/2\)。

还可以从 (R4) 除以 (R1) 直接得到密度前因子

\[
\frac{2\Gamma(\nu+1/2)\cos(\pi\nu)}
{\sqrt\pi\,\Gamma(\nu)}.
\]

Gamma 反射公式
\(\Gamma(\nu+1/2)\Gamma(1/2-\nu)=\pi/\cos(\pi\nu)\)
将其变成 (R5) 的倒数。这项独立核算验证了主稿 Gamma、Bessel 和正谱三路归一完全一致。

## 4. 完整平面 Gaussian 投影与严格残差

### 4.1 正谱为何给严格而非弱不等式

对每个 \(p,t,u>0\)，主稿残差为

\[
R_p(t,u)=F_p(0)
\operatorname{Cov}(e^{-ptQ},e^{-puQ}).
\]

\(Q\) 的密度在 \((1,\infty)\) 处处为正，两函数均严格递减，故对两个独立副本
\(Q,Q'\)，

\[
\mathbb E[
(e^{-ptQ}-e^{-ptQ'})
(e^{-puQ}-e^{-puQ'})]>0.
\]

该期望等于协方差的两倍。没有使用正关联但未核查严格性的跳步，也不需要 \(Q\) 的普通矩有限，因为指数函数有界。

对主稿非负 \(r\)，令
\(B_p(Q)=\int r(t)e^{-ptQ}\,dt\)。支撑离零使它对每个 \(p>0\) 严格递减。
\(\operatorname{Var}(B_p(Q))>0\)。另外 \(g\ge0\)、\(g\ne0\) 使
\(\widehat g(0)=\int g>0\)，所以其 Fourier 变换甚至在零附近某个 punctured 邻域上不为零。因此主稿 (4.2) 的 \(\mathfrak d\) 严格正。

其积分有限：\(0\le B_p\le\int r\)，
\(F_p(0)\asymp p^{-2\nu}\)，二维近零积分只要求 \(\nu<1\)，本稿范围更强；远处由 \(\widehat g\) 的 Schwartz 衰减控制。

在端点 \(\Delta=1/2\)，(R2) 给 \(r_{1/2}(z)=e^{-z}\)，相当于谱集中在一个点，残差归零。主稿没有把开区间中的概率密度直接代入这个退化端点。

### 4.2 闭包投影不是未经定义的 Fourier 测试

平面 Gaussian 线性空间的协方差范数为

\[
\|h\|_\partial^2
=(2\pi)^{-2}\int_{\mathbb R^2}
|\widehat h(p)|^2 F_p(0)\,dp.
\]

记 \(a_p=\int r(t)F_p(t)\,dt\)。候选投影的 Fourier 系数为

\[
\widehat h_*(p)=\widehat g(p)\frac{a_p}{F_p(0)}.
\]

由于 \(0\le a_p/F_p(0)\le\int r\)，有
\(\|h_*\|_\partial<\infty\)。它与每个紧支撑光滑平面测试 \(h\) 的内积正等于
\(\mathbb E[X^+\Psi(h)]\)。于是相应闭包变量就是正交投影。

逼近步骤可以明确完成：先在远离 \(p=0\) 和无穷的频率环带内光滑截断
\(\widehat h_*\)，其逆变换为 Schwartz 函数；再以物理空间光滑 cutoff 截断，Schwartz 收敛保持加权 Fourier 范数收敛。这样得到真正
\(C_c^\infty(\mathbb R^2)\) 测试的序列。无需把可能有分数低频行为的 \(h_*\) 假定为 Schwartz。

对 Gaussian 联合场，投影残差与所有平面线性变量正交，因联合 Gaussian 性而与完整平面 \(\sigma\)-代数独立。因此该投影才等于
\(\mathbb E[X^+\mid\mathcal B]\)，反射后 \(X^-\) 的投影相同。两残差的协方差就是主稿 (4.2)，并是给定平面后的确定性条件协方差。

## 5. 预测阈值及新增三次修正

### 5.1 Gaussian 情形的完整平方

对任何固定平面多项式 \(P\)，Gaussian 条件期望给
\(\mathbb E[X^+P]=\mathbb E[L_\partial P]\)，于是

\[
\mathcal E_\Phi(P)
=\mathfrak d+\mathbb E|P-L_\partial|^2.
\tag{R6}
\]

第 4.2 节的紧支撑测试逼近说明，在固定有限线性平面测试中取下确界即为
\(\mathfrak d\)。不要求该下确界由某个单一紧支撑测试取得。非线性 Gaussian chaos 不会降低这个值。

结合第 2 节的真实矩极限，(BP) 的严格小于 \(\mathfrak d\) 与 (R6) 矛盾，故条件证书正确。这里 (BP) 是实际模型的未证上界；(R6) 是比较 Gaussian 场的已证下界，两者不能互相替代。

### 5.2 非 Gaussian 情形仍有线性障碍

任意同 Riesz 二点核的实际极限，其平面线性空间和与 \(X^+\) 的混合内积都由同一个二点核确定。故线性投影 \(L_{\rm lin}\) 的范数及
\(\mathbb E[X^+X^-]\) 不变，仍有

\[
\mathcal E_\Phi(\ell)
=\mathfrak d+\|\ell-L_{\rm lin}\|_2^2
\]

对每个线性 \(\ell\) 成立。这里并不把 \(L_{\rm lin}\) 当作完整条件期望；主稿新增说明正确。

自旋翻转使 \(X^+\) 及所有平面线性变量共同取负。多项式奇偶分解于是给

\[
\mathcal E_\Phi(P)
=\mathcal E_\Phi(P_{\rm odd})+\mathbb E P_{\rm even}^2.
\]

偶次部分不可能改善预测值，因此第一项可能有用的有限非线性修正为奇三次。

### 5.3 \(b,v\) 的完整系数检查

写 \(A=X^+-\ell\)、\(Y=\Psi(h)\)、\(V=\mathbb EY^2\)。
\(A,Y\) 都中心化，所以

\[
\begin{aligned}
b&=\mathbb E[A(Y^3-3VY)]\\
&=\mathbb E[AY^3]-3\mathbb E[AY]\mathbb E[Y^2]\\
&=\kappa_4(A,Y,Y,Y).
\end{aligned}
\tag{R7}
\]

这个等式不要求 \(A\perp Y\)，也不把真正混合四阶矩替换为 Wick 矩。并且

\[
v=\mathbb E(Y^3-3VY)^2
=\mathbb EY^6-6V\mathbb EY^4+9V^3.
\tag{R8}
\]

将 \(P=\ell+uQ\)、\(Q=Y^3-3VY\) 代入精确表达，给

\[
\mathcal E_\Phi(\ell+uQ)
=\mathfrak d+\delta_\ell^2-2ub+u^2v.
\tag{R9}
\]

若 \(v>0\)，最小值在 \(u=b/v\) 处为
\(\mathfrak d+\delta_\ell^2-b^2/v\)；
故 (BC) 确实充分。若 \(v=0\)，\(Q=0\) 于 \(L^2\)，由 Cauchy–Schwarz 得
\(b=0\)，不存在除零操作。

在 Gaussian 情形，
\(\mathbb EY^6=15V^3\)、\(\mathbb EY^4=3V^2\)，因此
\(v=(15-18+9)V^3=6V^3\) 且 \(b=0\)，与主稿一致。

\(V,b,v,u\) 是指定极限中的固定实数，可以用于存在性的固定多项式证书；不能在同一个 mesh 极限中把它们换成任意未经控制的自适应估计量。

**范围。** (BC) 中的 \(b\ne0\) 本身已经是一个混合四阶非 Gaussian 见证；(BC) 的额外内容是把这个见证和线性逼近误差比较，使一个具体有限预测器越过 \(\mathfrak d\)。本稿尚未从实际模型得到 \(b\) 的非零或下界，因此三次公式不能记为已完成的非高斯证明。

## 6. 文献核查与未使用的继承假设

直接核读 [Lodhia–Sheffield–Sun–Watson, arXiv:1407.5598](https://arxiv.org/pdf/1407.5598) §5 末段与 Theorem 7.1：完整外部条件的分数调和分解、正整数 \(s\) 时的边界邻域 \(\sigma\)-代数可测性，以及平面限制是不同陈述。上文概率谱与本题规范下的严格残差已独立推导，不靠概括性的“分数场不局部”断言。

也直接核读 [Aru–Powell, Definition 2、Theorem 3](https://jep.centre-mersenne.org/item/10.5802/jep.201.pdf)：其域 Markov 条件明确含 Laplace 调和扩张、指定缩放复制以及独立分解；刻画还列出矩和零边界条件。固定最近邻 Ising 的有限图 DLR 不自动提供这些连续假设。主稿对此文的范围说明准确。

本记录不依赖另稿微单元反例的正确性来证明 (R6)–(R9)；有限盒代数、实际联合矩传递和显式 Gaussian 计算已足够。对实际条件均值的宏观非线性可预测性仍无估计，也未声称宏观正间隔本身足以抹去微观边界信息。

所有核心等式已闭合复核；没有添加仅复现 Bessel 数值或有限平方恒等式的镜像测试。
