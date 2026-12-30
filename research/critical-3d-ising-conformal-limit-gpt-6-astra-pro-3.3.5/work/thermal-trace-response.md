# 实际红外尺度的迹响应与各向异性变形

日期：2026-10-07，第八批。状态：root 完整推导，两条研究分支独立复核通过，书面记录见 [review-thermal-trace-response.md](review-thermal-trace-response.md)。模型始终为题面的零场、最近邻、单位耦合三维临界自由态 \(\mu_c\)。

本稿采用并重建 -2 unit 已提交的有符号键差方差界与加权能量指数矩方法；后者的纯估计部分可以取实际红外端点 \(p=1\)，无需其 Gaussian 分支或较强幂律前提。所得具体加强是：在 \(N^{-2}\) 的局部耦合尺度，任意固定方向剖面的实际 Gibbs 变形，与只保留其标量迹的变形，在完整微观自旋空间中以 \(O(N^{-1/2})\) 的全变差误差相同。另给全部固定阶响应的同阶预算。

这不是应力张量的 \(N^0\) 源估计，也没有证明较大各向异性耦合、固定幂极限或非高斯性。

## 1. 定义与结论

坐标记为 \(e_0,e_1,e_2\)，
\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
m_\beta=\mathbb E_{\mu_c}B_i(x),
\qquad d_{ij}(x)=B_i(x)-B_j(x).
\tag{T1}
\]
临界态的平移及立方对称保证 \(m_\beta\) 与 \(i,x\) 无关。

给定实 Schwartz 方向剖面 \(\mathbf g=(g_0,g_1,g_2)\)，设
\[
Q_{N,x}=x/N+[0,1/N)^3,\qquad
b_{N,i}(x)=N^3\int_{Q_{N,x}}g_i(y)\,dy,
\tag{T2}
\]
\[
Z_N(\mathbf g)=N^{-2}
\sum_{x,i}b_{N,i}(x)[B_i(x)-m_\beta].
\tag{T3}
\]
\(N\ge1\) 可以取任意实数；本稿不只研究整数格距。每个固定 \(N\) 的系数绝对可和，因此 (T3) 在全部自旋配置上一致收敛。

令
\[
\bar g=(g_0+g_1+g_2)/3,\qquad
\bar{\mathbf g}=(\bar g,\bar g,\bar g),\qquad
Y_N=Z_N(\mathbf g)-Z_N(\bar{\mathbf g}).
\tag{T4}
\]
原模型的两项实际输入为
\[
G(x)\le C_{\rm IR}(1+|x|)^{-1},
\tag{IR}
\]
和
\[
\operatorname{Var}_{\mu_c}
\left(\sum_x h_xd_{ij}(x)\right)
\le C_{\rm an}\sum_xh_x^2
\tag{AV}
\]
对全部有限实系数 \(h\) 成立。(AV) 的有限切片—直线证明在来源说明和本批 [融合响应复核](fusion-response.md) 保留；它是完整无限临界态的普通协方差定理，不能被改写成额外时间反射中的相同矩阵次序。

**定理。** 对每个固定 \(\mathbf g\)，存在 \(\eta>0\)、\(C<\infty\)，使
\[
\sup_{N\ge1}\mathbb E_{\mu_c}
\exp\{\eta(|Z_N(\mathbf g)|
+|Z_N(\bar{\mathbf g})|+|Y_N|)\}<\infty,
\tag{T5}
\]
\[
\mathbb E Y_N^2
\le C N^{-1}
\sum_{i=0}^2\|g_i-\bar g\|_{L^2(\mathbb R^3)}^2.
\tag{T6}
\]
特别地不需要比 (IR) 更强的二点上界。

对充分小固定实 \(\lambda\)，以自由外盒穷竭定义真实非齐次耦合状态
\[
K^{\mathbf g}_{N,\lambda;\{x,x+e_i\}}
=\beta_c+\lambda N^{-2}b_{N,i}(x).
\tag{T7}
\]
这些耦合在充分大 \(N\) 时均为非负，且状态恰为
\[
d\mu^{\mathbf g}_{N,\lambda}
=\frac{e^{\lambda Z_N(\mathbf g)}}
{\mathbb E_{\mu_c}e^{\lambda Z_N(\mathbf g)}}\,d\mu_c.
\tag{T8}
\]
对 \(\bar{\mathbf g}\) 同样定义。则
\[
\boxed{
\|\mu^{\mathbf g}_{N,\lambda}
-\mu^{\bar{\mathbf g}}_{N,\lambda}\|_{\rm TV}
\le C_{\mathbf g,\lambda}N^{-1/2}.
}
\tag{T9}
\]
全变差采用密度差 \(L^1/2\) 的约定，比较对象是整个
\(\{-1,1\}^{\mathbb Z^3}\) 上的概率 law。

若 \(\sum_i g_i=0\)，则 \(\bar{\mathbf g}=0\)，于是
\[
\boxed{
\|\mu^{\mathbf g}_{N,\lambda}-\mu_c\|_{\rm TV}
\le C_{\mathbf g,\lambda}N^{-1/2}.
}
\tag{T10}
\]
一般迹剖面的变形不被宣称趋于原临界态；(T9) 比较的是两个实际变形。

常数可在具有共同 Schwartz 包络、共同 \(L^2\) 上界和同一充分小参数区间的剖面类上统一。没有证明任意大小固定 \(\lambda\) 或随 \(N\) 增长的参数范围。

## 2. 有限矩阵指数矩：实际端点没有发散

先处理非负系数 \(b_{N,e}\)，满足对某 \(m>3\)
\[
0\le b_{N,\{x,x+e_i\}}
\le B\rho_N(x),\qquad
\rho_N(x)=(1+|x|/N)^{-m}.
\tag{T11}
\]
取有限边 cutoff 及有限自由外图。令 \(\Gamma\) 为其自旋协方差矩阵，限制到 cutoff 端点。定义有限实对称矩阵
\[
J_{uv}=\frac{b_{N,\{u,v\}}}{2N^2},\quad
d_u=\sum_vJ_{uv},\quad D=\operatorname{diag}(d_u),
\quad T=\Gamma^{1/2}J\Gamma^{1/2},\quad
S=\Gamma^{1/2}D\Gamma^{1/2}.
\tag{T12}
\]
不存在对无限临界卷积算子擅自开平方的问题。因为
\(2|ab|\le a^2+b^2\)，
\[
-D\preceq J\preceq D,\qquad -S\preceq T\preceq S,
\qquad d_u\le CBN^{-2}\rho_N(u).
\tag{T13}
\]

自由图相关逐项不超过完整临界 \(G\)。对 \(0<\alpha<3\)，壳求和及把 \(|u-v|>N\) 部分直接界为 \(N^{-\alpha}\) 给
\[
\sup_u\sum_v(1+|u-v|)^{-\alpha}\rho_N(v)
\le C_mN^{3-\alpha},\qquad
\sum_u\rho_N(u)\le C_mN^3.
\tag{T14}
\]
加权 Schur 使用权 \(\sqrt{d_u}\)，忽略 \(d_u=0\) 的零行，得到
\[
\|T\|_{\rm op}\le\|S\|_{\rm op}
=\|D^{1/2}\Gamma D^{1/2}\|_{\rm op}
\le\sup_u\sum_vG(u-v)d_v\le C_mB.
\tag{T15}
\]
另外，
\[
\|S\|_{\rm HS}^2
=\sum_{u,v}d_ud_v\Gamma_{uv}^2
\le C_m B^2N^{-4}\,N^3N
\le C_mB^2.
\tag{T16}
\]
\(-S\preceq T\preceq S\) 意味 \(T=S^{1/2}KS^{1/2}\)，其中 \(K\) 是 \(S\) 支撑上的自伴收缩。Schatten Hölder 因而给
\[
\|T\|_{\rm HS}\le
\|S^{1/2}\|_4^2=\|S\|_{\rm HS}.
\tag{T17}
\]
(T15) 使用 (T14) 的 \(\alpha=1\)，(T16) 使用 \(\alpha=2\)。两者均严格小于三。原 peer 的加权证明写在 \(1<p<3/2\) 的整体问题中，但这一有限矩阵步骤只需 \(0<p<3/2\)，实际 \(p=1\) 端点没有对数发散。

令 \(Q=\sigma^{\mathsf T}J\sigma\)。由于 \(J\) 的条目非负，普通标记 Ising Wick 上界（允许标记重复）可以逐项比较 \(Q^k\) 与协方差为 \(\Gamma\) 的 Gaussian 二次型的原始矩。对 \(t\ge0\) 且 \(2t\|T\|_{\rm op}<1\)，
\[
\mathbb E e^{t(Q-\mathbb EQ)}
\le e^{-t\operatorname{Tr}T}
\det(I-2tT)^{-1/2}
\le
\exp\left[
\frac{t^2\|T\|_{\rm HS}^2}
{1-2t\|T\|_{\rm op}}
\right].
\tag{T18}
\]
Gaussian 二次型在该范围绝对指数可积，有限 Ising 变量有界，所以逐项求和合法。\(\mathbb EQ=\operatorname{Tr}T\) 使线性项准确消去。最后一步由对数行列式级数及
\(|\operatorname{Tr}T^k|\le\|T\|_{\rm op}^{k-2}\|T\|_{\rm HS}^2\)
得到，未要求 \(J,T\) 正半定。

负参数通过实际弱化处理。记
\[
\psi(t)=\log\mathbb E
e^{-t(Q-\mathbb EQ)}.
\]
沿 \(K_e(t)=K_e-tb_{N,e}/N^2\) 的铁磁区间，Lebowitz 和 GKS 给
\[
\psi''(t)=\operatorname{Var}_{K(t)}Q
\le2\operatorname{Tr}(\Gamma_tJ\Gamma_tJ)
\le2\|T\|_{\rm HS}^2.
\tag{T19}
\]
这里后一项比较使用矩阵条目非负及 \(\Gamma_t\le\Gamma\)，不是把相关矩阵的逐项序当成 Loewner 序。
\(\psi(0)=\psi'(0)=0\)，故
\(\psi(t)\le t^2\|T\|_{\rm HS}^2\)。
每个固定 \(t\) 在充分大 \(N\) 都处于铁磁区间；有界 \(N\) 区间内的指数矩可由绝对可和系数直接补入常数。

任意实系数先分为正、负部分，再用 Hölder。这样获得原始中心化能量变量的共同双侧指数邻域。该步骤不把有符号 \(J\) 直接放进原始 Wick 比较。

先固定 \(N\) 与边 cutoff，令自由外盒增大；有限自旋矩及其正确中心化收敛。再去掉边 cutoff。每个固定 \(N\) 的总系数绝对可和使变量及指数在配置上一致收敛，(T15)—(T19) 的上界同时独立于两个 cutoff。于是
\[
\sup_N\mathbb E e^{\eta|Z_N(b)|}<\infty
\tag{T20}
\]
对 (T11) 支配的有符号包络成立。若 \(N\) 连续变化，以上有限 \(N\) 补常数在每个有界区间上仍统一，因为总系数绝对值为 \(O(BN)\)。

多个剖面再用 Hölder；\(|Y_N|\le|Z_N(\mathbf g)|+|Z_N(\bar{\mathbf g})|\)。这证明 (T5)。

## 3. 无迹方向的真实平方误差

令 \(\tilde g_i=g_i-\bar g\)，相应 cell 系数为 \(\tilde b_i\)。每个 anchor 都有
\(\sum_i\tilde b_i(x)=0\)。因此
\[
Y_N=N^{-2}\sum_x
[\tilde b_1(x)d_{10}(x)+\tilde b_2(x)d_{20}(x)].
\tag{T21}
\]
先对有限 cutoff 使用 (AV) 及
\(\operatorname{Var}(U+V)\le2\operatorname{Var}U+2\operatorname{Var}V\)，得到
\[
\mathbb E Y_N^2
\le2C_{\rm an}N^{-4}
\sum_x[\tilde b_1(x)^2+\tilde b_2(x)^2].
\tag{T22}
\]
平方系数尾部收敛，使该式传到无限和。逐 cell Jensen 给
\[
\sum_x\tilde b_i(x)^2
\le N^3\|\tilde g_i\|_2^2,
\tag{T23}
\]
从而得到 (T6)。

这里只用了普通方差界。没有把额外反射形式中的 signed covariance 重新做一次未经证明的切片。

## 4. 自由穷竭与真正的全变差比较

固定 \(N\)，耦合差满足
\(\sum_e|\lambda b_{N,e}/N^2|<\infty\)。
在有限自由外盒中，相对于基准临界盒 law 的密度是有限相互作用的指数除以其配分因子。完整相互作用由绝对可和性在配置上一致逼近；先取固定有限相互作用再作外盒极限，最后去掉相互作用 cutoff。这给 (T8)，并证明相应自由穷竭确实存在。没有先假定一个新的齐次近临界态或新的幂律。

记 \(X_N=Z_N(\bar{\mathbf g})\)，于是 \(Z_N(\mathbf g)=X_N+Y_N\)。对小固定实 \(\lambda\)，
\[
|e^{\lambda(X_N+Y_N)}-e^{\lambda X_N}|
\le|\lambda|\,|Y_N|\,
e^{|\lambda|(|X_N|+|Y_N|)}.
\tag{T24}
\]
(T5)、Cauchy—Schwarz 和 (T6) 给
\[
\mathbb E|e^{\lambda(X_N+Y_N)}
-e^{\lambda X_N}|
\le C_{\mathbf g,\lambda}N^{-1/2}.
\tag{T25}
\]
两个能量都以原临界态中心化，因此两个实配分因子均由 Jensen 下界为一。对任意正 \(p,q\)，
\[
\frac12\mathbb E
\left|\frac p{\mathbb Ep}-\frac q{\mathbb Eq}\right|
\le\frac{\mathbb E|p-q|}{\mathbb Ep}.
\tag{T26}
\]
取 \(p=e^{\lambda(X_N+Y_N)}\)、\(q=e^{\lambda X_N}\) 即得 (T9)；零迹情形给 (T10)。

更一般，任意两组具有相同点态标量迹的方向剖面，也满足同一个 \(O(N^{-1/2})\) 全变差比较，允许两者的共同迹非零。证明直接用它们的差作为 \(Y_N\)。

## 5. 全部固定阶响应与宏观矩

设 \(O_N\) 是任意微观可测可观测量，满足
\[
\sup_N\|O_N\|_{L^4(\mu_c)}\le M<\infty.
\tag{T27}
\]
由 Hölder 的指数 \((2,4,4)\)，(T24) 的带 \(O_N\) 版本满足
\[
\mathbb E\bigl[|O_N|\,|p-q|\bigr]
\le|\lambda|\|Y_N\|_2\|O_N\|_4
\left(\mathbb E
e^{4|\lambda|(|X_N|+|Y_N|)}\right)^{1/4}.
\tag{T28}
\]
规范化因子的差由 (T25) 控制。故在再缩小的固定参数邻域中，
\[
\left|
\mathbb E_{\mu^{\mathbf g}_{N,\lambda}}O_N
-\mathbb E_{\mu^{\bar{\mathbf g}}_{N,\lambda}}O_N
\right|
\le C_{\mathbf g,\lambda}M N^{-1/2}.
\tag{T29}
\]

统一指数矩还给一个与 \(N\) 无关的复圆盘 \(|z|\le r\)，使
\[
\left|\mathbb E e^{zZ_N(\mathbf g)}-1\right|
\le |z|\,\mathbb E[|Z_N(\mathbf g)|e^{r|Z_N(\mathbf g)|}]
\le1/2,
\tag{T30}
\]
对迹剖面亦然。这里选择 \(r>0\) 以后再取 \(N\)，所以两个规范化响应
\[
F_{N,O}^{\mathbf g}(z)
=
\frac{\mathbb E[O_Ne^{zZ_N(\mathbf g)}]}
{\mathbb E e^{zZ_N(\mathbf g)}}
\tag{T31}
\]
都在共同圆盘内全纯。复参数只是响应的解析延拓；没有把复杂耦合称为概率 Gibbs law。分子全纯由 (T27) 与指数矩的严格裕量支配。

复数版 (T24)、(T28) 和两个复配分函数的绝对值下界 \(1/2\) 给共同圆盘上的
\[
\sup_{|z|\le r}
|F_{N,O}^{\mathbf g}(z)-F_{N,O}^{\bar{\mathbf g}}(z)|
\le C_{\mathbf g}M N^{-1/2}.
\tag{T32}
\]
在稍大指数邻域内先定好此闭圆盘，再用 Cauchy，得到每个 \(k\ge1\)
\[
\boxed{
\left|
\partial_z^kF_{N,O}^{\mathbf g}(0)
-\partial_z^kF_{N,O}^{\bar{\mathbf g}}(0)
\right|
\le C_{\mathbf g}M\,k!r^{-k}N^{-1/2}.
}
\tag{T33}
\]
这些导数等于普通有限阶混合 cumulant
\(\kappa_{\mu_c}(O_N,Z_N,\ldots,Z_N)\)；这个等式只需相应有限矩和带能量指数的可积性，不要求 \(O_N\) 自身的矩生成函数在实邻域存在。

对于 \(\|O_N\|_\infty\le1\)，(T29)—(T33) 对任意微观事件成立。对于实际块方差规范的有限 Schwartz 场多项式，既有全矩界给 (T27)。对一个已经存在的固定幂 law 子列，其固定场多项式同样由已审的全矩桥满足 (T27)。因此此处确实控制这些宏观矩及其全部固定阶热响应；它不构造所需 law 极限。

若源用光滑 bond-midpoint 取值而不用 cell 系数，和共同 anchor 取值的差为 \(N^{-1}\) 乘另一个统一衰减包络；cell 平均与同一 anchor 取值也有这个误差。因此 midpoint 与 cell 版本之差同样满足该包络。第 2 节应用到该差除以 \(N^{-1}\) 给其规范能量 \(L^2=O(N^{-1})\)。它小于 (T6) 的 \(O(N^{-1/2})\) 主误差；同一指数矩与密度比较因而保留 (T9)、(T29)、(T33)。必须保留这一余项，不能在不同 midpoint 处假装点态迹仍严格相消。

## 6. 来源、失败范围与原题接口

固定来源快照 f245ef496b4de1c8fba44871c6b1f1f2afa9163c：

1. -2 unit 的 [anisotropic-bond-variance.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance.md)，blob d7020bc36ae9b33cae84aad01cbba7a2eeb441eb。本稿采用 (AV)，保留其矩阵切片、直线求和归属。root 完整读回主稿，另一分支完整独立复核。
2. 其 [anisotropic-bond-variance-review.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance-review.md)，blob 8782208fe50f9f60d02f9bfbe838ef4f179f5e86。它是来源的伴随审查，不替代本批重建。
3. -2 unit 的 [native-energy-independence.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/native-energy-independence.md)，blob 530bc66a90153e7e40cdc0d022284f44e5160ab1，Weighted energy exponential moment 及精确 summable-interaction density。这里明确复用有限矩阵方法并在实际 \(p=1\) 重算；没有采用该文 Gaussian 分支的能量独立性或其未在本批重建的 native-stability 长链。
4. Aizenman—Duminil-Copin，[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，§5.1 MMS、Theorem 5.6 的 \(d>2,\beta\le\beta_c\) 范围。只采用三维可用的红外和普通 Wick/Lebowitz 输入，不使用四维 triviality，也不使用已排除的字面 actual-spectator 上界。

失败与限制：

- 仅凭 (AV) 的小方差不能传指数密度；第 2 节的统一指数邻域不可省略。
- 有符号二次型不能直接按非负系数逐项作 Gaussian 原始矩比较。必须先分正、负部分，负侧使用实际弱化，再用 Hölder。
- \(N^{-2}\) 是本稿真实可证明的耦合窗口。没有把它扩大到 \(N^{-3/2}\)，也未宣称任意固定宏观各向异性。
- (T9) 只说明这个窗口内方向差只贡献消失误差。共同的标量迹变形可能有非平凡极限，不能由 (AV) 把它去掉。
- 应力源在原 N/F 证书中的系数尺度及混合响应不同；本稿不提供其 \(O(1)\) 反射范数或正响应比值，也不消去局部应力 Ward 的接触项。

可接续方向是：保留该准确热尺度作为一个已控制区间，研究更大的各向异性窗口和额外反射中的谱质量，或用新的单偶对融合估计识别第一个没有随 \(N\) 消失的各向异性插入。
