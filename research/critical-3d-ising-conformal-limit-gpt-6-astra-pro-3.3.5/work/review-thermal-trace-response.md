# 迹响应的独立复核

日期：2026-10-07，第八批。复核对象：
[thermal-trace-response.md](thermal-trace-response.md) 的 (T1)–(T33) 及 midpoint、同迹剖面说明。

**结论：通过。** 已独立重建实际 \(p=1\) 的统一双侧指数矩、准确自由穷竭 Gibbs 密度、无迹方向的 \(N^{-1/2}\) 误差、任意同迹剖面的全微观全变差比较，以及同一复圆盘中的全部固定阶响应。结论只用真实临界红外界、已有任意有符号 source 的各向异性方差定理和普通标记 Wick/Lebowitz 输入。没有引入 Gaussian 分支或 \(p>1\) 的额外幂律。

这次复核没有编辑主稿，也没有使用数值实验代替以下解析步骤。

## 1. 来源范围

固定提交为
[f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c)。

完整读取了 -2 unit 的
[anisotropic-bond-variance.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance.md)
及其
[独立审查](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance-review.md)。
任意 profile 的矩阵切片、体对角线可和界和普通方差结论已在
[fusion-response.md](fusion-response.md) §1.1 另行独立重建。

另直接读取
[native-energy-independence.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/native-energy-independence.md)
的完整 Weighted energy exponential moment 一节及 Thermal deformation without a Gaussian premise 一节，blob
\(530bc66a90153e7e40cdc0d022284f44e5160ab1\)。
本次采用的是有限矩阵、弱化和可和相互作用识别的方法；其 Gaussian 独立性结论不是输入。

实际红外界的三维临界范围另核对
[Aizenman–Duminil-Copin, v4, §5.1 和 Theorem 5.6](https://arxiv.org/html/1912.07973v4)。

## 2. 实际红外端点的矩阵估计

令 \(Q=\sigma^{\mathsf T}J\sigma\)，其中非负边 profile 对应

\[
J_{uv}=\frac{b_{\{u,v\}}}{2N^2}.
\]

因每条无向边在二次型中出现两次，确有

\[
Q=N^{-2}\sum_e b_e B_e.
\]

这里没有遗漏因子二。有限矩阵

\[
T=\Gamma^{1/2}J\Gamma^{1/2},
\qquad
S=\Gamma^{1/2}D\Gamma^{1/2},
\quad
D_{uu}=\sum_vJ_{uv}
\]

满足 \(-S\preceq T\preceq S\)。其来源是每条边上的
\(2|a b|\le a^2+b^2\)，不要求 \(J\) 正半定。

包络 \(b_e\le B(1+|x|/N)^{-m}\)、\(m>3\) 和最近邻锚点偏移给
\(d_u\le CBN^{-2}\rho_N(u)\)。壳求和使用

\[
\sup_u\sum_v(1+|u-v|)^{-\alpha}\rho_N(v)
\le C_mN^{3-\alpha}
\]

对每个 \(0<\alpha<3\) 成立。具体地，半径 \(N\) 以内直接以
\(\rho_N\le1\) 求壳；以外以 \(N^{-\alpha}\sum_v\rho_N(v)\)
控制。没有以无限体积的不可和核直接作无权 Schur 估计。

主稿算子范数使用 \(\alpha=1\)，Hilbert–Schmidt 范数使用
\(\alpha=2\)。因此

\[
\|T\|_{\rm op}\le CB,\qquad
\|T\|_{\rm HS}^2
\le CB^2N^{-4}N^3N
\le CB^2.
\]

两个卷积指数都严格小于三；\(p=1\) 不是任何一个积分的对数端点。

\(-S\preceq T\preceq S\) 还保证 \(T\) 在 \(S\) 的零空间上消失，并在其支撑上写成
\(T=S^{1/2}KS^{1/2}\)、\(\|K\|\le1\)。
Schatten Hölder 给
\(\|T\|_{\rm HS}\le\|S^{1/2}\|_4^2=\|S\|_{\rm HS}\)。
这一步有效，也没有将矩阵逐项序误认作 Loewner 序。

## 3. 正参数与负参数使用不同的合法输入

当 \(J\) 条目非负时，\(Q^k\) 的标记自旋单项式系数均非负。普通 Wick 上界可以逐项比较原始矩，重复标记也可保留。对于

\[
0\le2t\|T\|_{\rm op}<1,
\]

Gaussian 二次型绝对指数可积，因此逐项求和得到

\[
\mathbb E e^{t(Q-\mathbb E Q)}
\le
e^{-t\operatorname{Tr}T}
\det(I-2tT)^{-1/2}.
\]

确有 \(\mathbb E Q=\operatorname{Tr}T\)，线性迹项准确抵消。即使 \(T\) 含负特征值，以上行列式和级数仍然合法。余项系数满足

\[
\frac{2^{k-1}}k\le2^{k-2}\qquad(k\ge2),
\]

故主稿的

\[
\log\mathbb E e^{t(Q-\mathbb E Q)}
\le
\frac{t^2\|T\|_{\rm HS}^2}
{1-2t\|T\|_{\rm op}}
\]

常数正确。

对负参数，主稿没有把有符号二次型直接送进这一原始矩比较。沿真实铁磁弱化，

\[
K_e(t)=K_e-tb_e/N^2,
\]

有

\[
\frac{d^2}{dt^2}
\log\mathbb E e^{-t(Q-\mathbb E Q)}
=
\operatorname{Var}_{K(t)}Q
\le 2\operatorname{Tr}(\Gamma_tJ\Gamma_tJ).
\]

Lebowitz 的两个交叉配对产生右侧因子二。由于这里 \(J\) 和全部相关条目都非负，GKS 的逐项比较
\(\Gamma_t\le\Gamma\) 足以得到原临界右侧上界。没有使用未证明的相关矩阵 Loewner 单调性。

该对数矩生成函数在零处的函数值及一阶导数均为零，因此两次积分给
\(t^2\|T\|_{\rm HS}^2\) 上界。任意固定有界参数区间在充分大 \(N\) 时都保持耦合非负。剩余有界 \(N\) 区间由
\(\sum_eN^{-2}|b_e|\le CBN\)
直接控制；这也覆盖主稿允许的非整数 \(N\ge1\)。

正负 profile 分拆和 Hölder 从而给出共同双侧指数邻域。多个 profile 及 \(Y_N\) 的联合绝对指数矩，由再次缩小邻域得到。此处小方差本身并未被当作指数可积性。

## 4. 两个极限与正确中心化

先固定 \(N\) 和有限边 cutoff，再取外自由图极限。有限相关、有限原始矩和其原有限态中心化一同收敛。该顺序把主稿中的中心化确实传到原临界态，而非误保留另一个有限盒的均值。

随后利用固定 \(N\) 的绝对可和 profile 去掉边 cutoff。自旋有界使能量和及指数在整个配置空间上一致收敛。有限矩阵上界对两个 cutoff 都统一，因此限制不丢失。

这里不需要对无限临界相关卷积算子开平方。所有行列式和矩阵谱计算都发生在有限矩阵中。

## 5. 无迹平方误差

设 \(\tilde g_i=g_i-\bar g\)。共同 cell 平均保留

\[
\sum_i\tilde b_i(x)=0
\]

于每一个锚点，而不仅在积分后为零。因此

\[
Y_N=N^{-2}\sum_x
\big[\tilde b_1(x)d_{10}(x)+\tilde b_2(x)d_{20}(x)\big].
\]

普通各向异性方差定理、方差次可加和 cell Jensen 分别给

\[
\mathbb E Y_N^2
\le2C_{\rm an}N^{-4}
\sum_x[\tilde b_1(x)^2+\tilde b_2(x)^2],
\]

\[
\sum_x\tilde b_i(x)^2\le N^3\|\tilde g_i\|_2^2.
\]

故 \(\|Y_N\|_2=O(N^{-1/2})\) 的幂及常数依赖正确。有限 cutoff 的去除由 \(\ell^2\) 尾部和原方差界保证，所得 \(L^2\) 极限又与绝对可和的配置级定义一致。

## 6. 实际自由穷竭与全微观全变差

在每个固定 \(N\)，相互作用变化

\[
V(\sigma)=\lambda N^{-2}\sum_e b_eB_e(\sigma)
\]

在所有配置上一致收敛。对任意固定柱函数，先用有限相互作用 \(V_M\) 逼近 \(V\)，误差对 enclosing free box 一致；参考临界自由态的局部极限给
\(\mu_c(O e^{V_M})/\mu_c(e^{V_M})\)，再令 \(M\to\infty\)。
由固定 \(N\) 的一致收敛和正分母，得到唯一的柱函数极限，因而确立相应非齐次自由穷竭存在。

原临界中心化只改变 \(V\) 一个确定性常数，在归一化密度中准确抵消。故

\[
d\mu^\mathbf g_{N,\lambda}
=
\frac{e^{\lambda Z_N(\mathbf g)}}
{\mathbb E_{\mu_c}e^{\lambda Z_N(\mathbf g)}}\,d\mu_c
\]

是实际完整微观自旋 law 的识别，具有具体模型含义。

令 \(X=Z_N(\bar{\mathbf g})\)、\(Y=Y_N\)。
指数的基本差分界、\(\|Y\|_2=O(N^{-1/2})\) 和统一指数矩给

\[
\mathbb E|e^{\lambda(X+Y)}-e^{\lambda X}|
\le C_{\lambda,\mathbf g}N^{-1/2}.
\]

两个实配分因子因为原临界中心化而由 Jensen 下界为一。对任意正 \(p,q\)，

\[
\frac12\mathbb E
\left|\frac p{\mathbb E p}-\frac q{\mathbb E q}\right|
\le\frac{\mathbb E|p-q|}{\mathbb E p}
\]

可通过先固定分母 \(\mathbb E p\)、再处理分母差直接验证。因而全变差的 \(1/2\) 约定与主稿速率正确。

此论证也适用于任意两组同迹 profile，直接以它们的差作为 \(Y\)。共同迹可非零；没有把一般迹变形识别为原临界态，也没有在已经变形的背景态上重新假定原临界方差界。

## 7. 全部固定阶响应

对于 \(\sup_N\|O_N\|_4\le M\)，Hölder 指数 \((2,4,4)\) 给

\[
\mathbb E\big[|Y|\,|O_N|e^{r(|X|+|Y|)}\big]
\le
\|Y\|_2\,\|O_N\|_4
\big(\mathbb E e^{4r(|X|+|Y|)}\big)^{1/4}.
\]

选择有严格指数可积裕量的 \(r\) 后，右侧为 \(CMN^{-1/2}\)。规范化分母差项还需
\(\mathbb E[|O_N|e^{r|X|}]\le CM\)，同一指数裕量由 Hölder 给出。因此主稿的带 observable 误差成立。

统一指数矩使 \(\mathbb E[|Z|e^{r|Z|}]\) 在一个先选定的更小邻域有统一上界。再缩小 \(r\)，可以对全部 \(N\) 保证

\[
|\mathbb E e^{zZ}-1|\le1/2
\qquad(|z|\le r).
\]

从而两个分母在共同复圆盘内无零。分子全纯由 \(L^4\) 与严格指数裕量保证；无需给 \(O_N\) 假定实矩生成函数。复数指数差分仍满足同样的绝对值上界，归一化之后得到整张闭圆盘上的 \(CMN^{-1/2}\) 误差。

Cauchy 于是给每个固定阶

\[
|\partial_z^kF_N^\mathbf g(0)
-\partial_z^kF_N^{\bar{\mathbf g}}(0)|
\le CM\,k!r^{-k}N^{-1/2}.
\]

导数作为 \(\kappa(O_N,Z,\ldots,Z)\) 的识别，可以直接对归一化级数做有限阶求导；不需要先构造双变量的 \(O_N\) 矩生成函数。复参数仅用于解析响应，没有概率耦合之称。

## 8. Midpoint 与边界

光滑 midpoint profile 与共同锚点采样的差是 \(N^{-1}\) 乘统一衰减包络；cell 平均与锚点采样也有同样的 \(N^{-1}\) 误差。因此任一版本与保留严格点态迹抵消的 cell 版本之间，能量差的 \(L^2\) 为 \(O(N^{-1})\)，并有适当缩放后的共同指数邻域。

这比无迹部分的 \(O(N^{-1/2})\) 小。上述密度、带 observable 及复圆盘论证均可再次应用，所以主稿关于 midpoint 的结论成立。必须保留这个余项；不同方向 midpoint 上的函数值本来不满足逐锚点迹和为零。

最终适用边界与主稿一致：

- \(N^{-2}\) 耦合尺度及足够小固定有符号参数；
- 有共同衰减包络的固定 profile 或文中明确的一致 profile 类；
- 原模型的全微观 law 或满足统一 \(L^4\) 的 observable；
- 真实自由穷竭，而非先验指定的近临界连续场；
- 没有 Gaussian 前提、非高斯正幅度、应力 \(O(1)\) 反射范数或更大 \(N^{-3/2}\) 窗口的结论。

这些范围均已保留，独立复核通过。

