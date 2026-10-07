# 从铁磁场的分布极限到统一 Schwinger 正则性

> 第六批接续（2026-10-07）：本稿的共同矩增长和 tempered Schwinger 构造，结合 [clustering.md](clustering.md) 与经独立重构的 [rotation-audit.md](rotation-audit.md)，现在为每个实际方差规范子序列场提供题面所列 scalar OS 结构以及全部分离点实解析性。完整固定纯幂全序列场、非高斯性及特殊共形协变仍未构造；本文原有仅立方对称的范围说明是当批历史状态。

**第五批接续，2026-10-07。** 对指定三维临界模型的实际方差规范极限，[schwinger-measure.md](schwinger-measure.md) 现将偶阶 Schwinger 分布识别为正测度，给出局部有界分离密度及全空间无奇异接触的第四连通密度；[tangent-constraint.md](tangent-constraint.md) 给二点离零 \(C^\infty\)。这些较专门的结论均已独立复核，不改变下文一般条件正则性定理的范围，也没有证明高阶全分离光滑性。

日期：2026-10-07。状态：条件定理及完整桥接证明；不主张文献新颖性。本文只收束 [moment-transfer.md](moment-transfer.md) 的正则性后果，不证明题面所需的纯幂规范、全序列场极限、非高斯性或共形性。

**结论。** 对该文覆盖的零场铁磁自旋场，假设已经有一个在实 \(\mathcal S'(\mathbb R^d)\) 中的分布极限 \(\Phi\)。则存在一个整数 \(M\ge0\) 和常数 \(A,B<\infty\)，对全部实 Schwartz 函数及全部阶数共同有效，使
\[
 p_M(f):=\sup_{x\in\mathbb R^d}(1+|x|)^M|f(x)|,
 \qquad
 \mathbb E e^{t\Phi(f)}\le
       \exp\!\left(\frac{A^2t^2p_M(f)^2}{2}\right),
 \tag{0.1}
\]
\[
 \mathbb E\left|\prod_{j=1}^n\Phi(f_j)\right|
 \le B^n\sqrt{n!}\prod_{j=1}^n p_M(f_j),
 \qquad n\ge1. \tag{0.2}
\]
因此所有 Schwinger 多线性型共同连续并定义 tempered 分布。还可将 (0.2) 转换成任意完整 \(n\)-变量测试函数的估计
\[
 |S_n(F)|\le D^n\sqrt{n!}\,|F|_{sn}^{(dn)},
 \qquad F\in\mathcal S(\mathbb R^{dn}), \tag{0.3}
\]
其中 \(s\in\mathbb N,D<\infty\) 与 \(n\) 无关，完整半范数在第 6 节定义。这包含通常 OS linear-growth 条件的正则性部分；它不包含其余几何、反射或聚类假设。

关键补充是**一个对所有测试函数共同有效的半范数**。只知道每个固定 \(f\) 有限二阶矩，不能略去下述闭图与包络论证。

## 1. 假设及已经可用的矩传递

设 \(\Phi_a\) 是 [moment-transfer.md](moment-transfer.md) 中由零场铁磁自由态、非负实规范系数构造的自旋场，且沿一个给定索引范围
\[
 \Phi_a\Rightarrow\Phi\quad\text{于实 }\mathcal S'(\mathbb R^d).
 \tag{1.1}
\]
索引范围可以是全序列，也可以是一个收敛子序列；本文保持这一量词范围。

该文定理 4 已证明：所有固定实 Schwartz 测试族的混合矩随 (1.1) 收敛，而且所有实有限维矩母函数收敛。特别地，
\[
 \mathbb E\Phi(f)=0,\qquad
 \mathbb E\Phi(f)^2<\infty\quad(f\in\mathcal S_\mathbb R).
 \tag{1.2}
\]
若 \(g\in\mathcal S_\mathbb R\)、\(g\ge|f|\)，有限格点的 GKS 比较和 GHS 界给
\[
 \mathbb E e^{t\Phi_a(f)}
 \le\exp\!\left(\tfrac12t^2\mathbb E\Phi_a(g)^2\right).
\]
取矩与矩母函数极限，得到
\[
 \boxed{\quad
 \mathbb E e^{t\Phi(f)}
 \le\exp\!\left(\tfrac12t^2\operatorname{Var}\Phi(g)\right),
 \quad t\in\mathbb R,\quad g\ge|f|.
 \quad} \tag{1.3}
\]
用非负截断的 Portmanteau 不等式及二阶矩收敛也足以得到同一上界。第 4 节以前，(1.3) 的方差仍可能依赖整个函数 \(g\)，还没有统一半范数控制。

有限图、固定有限支撑先取自由体积极限、固定网格再去掉 Schwartz 和的支撑截断，这些步骤已经在该文第 4 节证明。本文不在无限体积对未定义的配分函数求导。[S1, S2]

## 2. 闭图定理给出共同的二阶半范数

可直接取规范概率空间
\[
 (\Omega,\mathbb P)=(\mathcal S'_\mathbb R,\operatorname{Law}(\Phi)),
 \qquad \Phi(f)(\omega)=\omega(f).
\]
每个样本 \(\omega\) 是同一个连续线性泛函。定义
\[
 T:\mathcal S_\mathbb R(\mathbb R^d)\longrightarrow L^2(\Omega,\mathbb P;\mathbb R),
 \qquad Tf=[\omega\mapsto\omega(f)].
\]
由 (1.2)，\(T\) 在整个 Schwartz 空间上有定义；其线性来自样本线性。

**引理 1。** \(T\) 连续，因而存在整数 \(N,k\ge0\) 及有限常数 \(C\)，使
\[
 \|\Phi(f)\|_2\le C q_{N,k}(f),\qquad
 q_{N,k}(f):=\max_{|\alpha|\le k}
       \sup_x(1+|x|)^N|\partial^\alpha f(x)|.
 \tag{2.1}
\]

**证明。** 假设 \(f_j\to f\) 于 \(\mathcal S\)，且 \(Tf_j\to Y\) 于 \(L^2\)。从后者抽取一个几乎处处收敛的子序列。另一方面，对于每个样本 \(\omega\in\mathcal S'\)，样本连续性已经给
\[
 \omega(f_j)\longrightarrow\omega(f).
\]
故 \(Y=Tf\) 几乎处处。\(T\) 的图顺序闭，而 \(\mathcal S\times L^2\) 是可度量空间，故图闭。Schwartz 空间是 Fréchet 空间，\(L^2\) 是 Banach 空间，闭图定理给出连续性。[F1, Theorem 1.8]

最后，\(q_{N,k}\) 组成 Schwartz 拓扑的一个递增、可数基本半范数族。连续性在零点给某个 \(q_{N,k}\)-小球被映入 \(L^2\) 单位球；由线性缩放得到 (2.1)。\(\square\)

这个证明没有假设一个对样本统一的随机分布阶数，也没有从逐个测试函数的可积性直接跳到连续性。所用的闭图论证正是连接这两个结论的步骤。

## 3. 光滑上包络的定量半范数界

固定一次 \(\chi\in C_c^\infty(\mathbb R^d)\)，满足 \(\chi\ge0\)、在 \([-1/2,1/2]^d\) 上 \(\chi\ge1\)，并且支撑于 \([-1,1]^d\)。对实 \(f\in\mathcal S\)，令
\[
 c_z(f)=\sup_{y\in z+[-1/2,1/2]^d}|f(y)|,
 \qquad
 g_f(x)=\sum_{z\in\mathbb Z^d}c_z(f)\chi(x-z).
 \tag{3.1}
\]
这是 [moment-transfer.md](moment-transfer.md) 第 5 节的单函数包络。系数 \(c_z(f)\) 任意幂快速衰减，和局部有限，故 \(g_f\in\mathcal S\)、\(g_f\ge|f|\)。

**引理 2。** 对每个固定 \(N,k\)，存在与 \(f\) 无关的 \(C_{N,k,d,\chi}\)，使
\[
 \boxed{q_{N,k}(g_f)\le C_{N,k,d,\chi}\,p_N(f).} \tag{3.2}
\]

**证明。** 每个 \(x\) 最多有 \(3^d\) 个平移 bump 相交。若对应的 \(z\) 有贡献且 \(y\in z+[-1/2,1/2]^d\)，则
\[
 |x-y|\le\tfrac32\sqrt d,\qquad
 1+|x|\le\left(1+\tfrac32\sqrt d\right)(1+|y|).
\]
因此
\[
 (1+|x|)^N c_z(f)
 \le\left(1+\tfrac32\sqrt d\right)^N p_N(f).
\]
所有导数只作用在固定的 \(\chi\) 上，所以 (3.2) 可取
\[
 C_{N,k,d,\chi}
 =3^d\left(1+\tfrac32\sqrt d\right)^N
    \max_{|\alpha|\le k}\|\partial^\alpha\chi\|_\infty.
\]
包络构造虽不线性，但本证明只要求它存在并满足该界。\(\square\)

这里没有对 \(|f|\) 求导，也没有用一个预先固定的高斯函数覆盖所有 Schwartz 尾部。

## 4. 对全部实测试函数统一的亚高斯控制

将 (2.1)、(3.2) 代入 (1.3)。取 \(M=N\)，并把固定常数合并为 \(A\)，得
\[
 \operatorname{Var}\Phi(g_f)
 \le C^2q_{N,k}(g_f)^2\le A^2p_M(f)^2.
\]
于是 (0.1) 对全部实 \(f,t\) 同时成立。常数 \(A,M\) 可以依赖该极限场的分布，但不依赖测试函数、\(t\) 或矩阶数。

具体而言，对于 \(p>0\)，Chernoff 与尾积分给
\[
 \mathbb P(|\Phi(f)|\ge u)
 \le2\exp\!\left(-\frac{u^2}{2A^2p_M(f)^2}\right),
 \tag{4.1}
\]
\[
 \mathbb E|\Phi(f)|^p
 \le2^{1+p/2}\Gamma(1+p/2)A^p p_M(f)^p.
 \tag{4.2}
\]
零代理时 \(\Phi(f)=0\) 几乎处处。对有符号 \(f\)，这里控制指数矩的是非负包络方差及其统一上界；[moment-transfer.md](moment-transfer.md) 的两自旋反例说明不能任意用 \(\operatorname{Var}\Phi(f)\) 替代这一代理。

## 5. 全部阶数的连续多线性型及 tempered 核

定义
\[
 S_n(f_1,\ldots,f_n)=\mathbb E\prod_{j=1}^n\Phi(f_j),
 \qquad S_0=1.
\]
对 \(n\ge1\)，Hölder 与 (4.2) 给
\[
 \mathbb E\left|\prod_{j=1}^n\Phi(f_j)\right|
 \le\prod_{j=1}^n\|\Phi(f_j)\|_n
 \le2^{1+n/2}\Gamma(1+n/2)A^n\prod_jp_M(f_j).
 \tag{5.1}
\]
所需 Gamma 界有一个直接积分证明：
\[
 \Gamma(1+n/2)
 =\int_0^\infty(t^ne^{-t})^{1/2}(e^{-t})^{1/2}\,dt
 \le\sqrt{\Gamma(n+1)\Gamma(1)}=\sqrt{n!}.
\]
又因 \(2^{1+n/2}\le(2\sqrt2)^n\)，(0.2) 成立，可取 \(B=2\sqrt2 A\)。这由尾积分得到，没有从矩母函数大小逐系数比较。

估计 (0.2) 对每个 \(n\) 给出联合连续的实 \(n\)-线性型，且所有阶使用同一个 \(p_M\)。复化仍然连续；将每个复输入分成实、虚部，至多增加 \(2^n\) 的常数因子。

Schwartz 核定理及核空间的张量积同构
\[
 \mathcal S(\mathbb R^d)^{\widehat\otimes_\pi n}
 \simeq\mathcal S(\mathbb R^{dn})
\]
遂给唯一的
\[
 S_n\in\mathcal S'(\mathbb R^{dn}),\qquad
 S_n(f_1\otimes\cdots\otimes f_n)
 =\mathbb E\prod_j\Phi(f_j). \tag{5.2}
\]
这里是分布核，不预设点态相关函数。标准 tempered 核定理可见 [F2, Theorem 1]；下一节还用 Hermite 展开直接给出这些核的完整测试函数界。

交换随机变量乘积中的因子给分布的置换对称性；spin-flip 对称性给奇数阶核为零。这两项不使用空间旋转或共形变换。

## 6. 完整测试函数的线性阶半范数与 OS 增长

为避免把只对纯张量的界直接等同于 OS 增长条件，下面证明所需转换，并保留所有 \(n\)-依赖。

对 \(X=(x_1,\ldots,x_n)\in\mathbb R^{dn}\)，定义
\[
 \langle X\rangle=(1+|X|^2)^{1/2},\qquad
 |F|_p^{(dn)}
 =\max_{|\gamma|\le p}\sup_{X\in\mathbb R^{dn}}
       \langle X\rangle^p|\partial^\gamma F(X)|.
 \tag{6.1}
\]
这里 \(|\gamma|\) 是全部 \(dn\) 个坐标上的总导数阶，\(p\) 为非负整数。

### 6.1 Hermite 张量的固定 Hilbert 范数

在 \(\mathbb R^d\) 上令
\[
 H=1+|x|^2-\Delta,\qquad
 Hh_\nu=\lambda_\nu h_\nu,
 \quad \lambda_\nu=2|\nu|+d+1,\quad \nu\in\mathbb N_0^d,
\]
其中 \(h_\nu\) 是实标准正交 Hermite 基。对于固定的 \(M\)，存在固定 \(r,C_H\)，使
\[
 p_M(h_\nu)\le C_H\lambda_\nu^r. \tag{6.2}
\]
一个直接验证是：取整数 \(J\ge M/2\)，以 \((1+|x|^2)^J\) 覆盖权重，使用固定整数 \(b>d/2\) 的 Sobolev 上确界估计，再用 Hermite 的升降算子公式。所需各项都是 \(x^\alpha\partial^\beta h_\nu\)，其中 \(|\alpha|\le2J\)、\(|\beta|\le b\)，其 \(L^2\) 范数至多为固定常数乘 \(\lambda_\nu^{(|\alpha|+|\beta|)/2}\)。可取任意整数 \(r\ge J+b/2\)。同样的基本计算在 [variance-field.md](variance-field.md) 第 2 节具体写出了 \(d=3\) 的版本。

取固定整数 \(q>r+d/2\)，则
\[
 R_q:=\sum_{\nu\in\mathbb N_0^d}\lambda_\nu^{-2(q-r)}<\infty,
\]
因为 \(|\nu|=k\) 的指标数为 \(\binom{k+d-1}{d-1}\)。对
\[
 F=\sum_{\nu_1,\ldots,\nu_n}
     c_{\nu_1,\ldots,\nu_n}\,
     h_{\nu_1}\otimes\cdots\otimes h_{\nu_n},
\]
用 (0.2)、(6.2)、Cauchy--Schwarz 和 Parseval，得到
\[
 \begin{aligned}
 |S_n(F)|
 &\le (BC_H)^n\sqrt{n!}
       \sum_{\nu_1,\ldots,\nu_n}|c_{\nu_1,\ldots,\nu_n}|
       \prod_{j=1}^n\lambda_{\nu_j}^{r}\\
 &\le (BC_H\sqrt{R_q})^n\sqrt{n!}
       \left\|\prod_{j=1}^n H_j^q F\right\|_{L^2(\mathbb R^{dn})}.
 \end{aligned} \tag{6.3}
\]
Hermite 展开在 Schwartz 拓扑中收敛：反复对系数使用 \(H\) 给任意阶快速衰减，而升降公式给每个 Schwartz 半范数中的基函数多项式上界。因此可先对有限和证明 (6.3)，再传到任意 \(F\)。右侧的 Cauchy--Schwarz 估计同时证明该级数绝对收敛。实 Hermite 输入使用的是 (0.2) 的原常数；任意复 \(F\) 也由其系数绝对值满足 (6.3)。

### 6.2 到通常 Schwartz 半范数的转换

固定 \(q,d\) 后，\(H^q\) 可写成有限和
\[
 H^q=\sum_{|\alpha|+|\beta|\le2q}
       a_{\alpha\beta}x^\alpha\partial^\beta,
 \qquad K_q:=\sum_{\alpha,\beta}|a_{\alpha\beta}|<\infty.
\]
\(\prod_jH_j^q\) 的系数绝对值总和至多 \(K_q^n\)，多项式次数和总导数阶各至多 \(2qn\)。取一个固定整数 \(\ell>d/2\)，并令
\[
 s=2q+\ell.
\]
于是由 (6.1)，逐点有
\[
 \left|\prod_jH_j^qF(X)\right|
 \le K_q^n|F|_{sn}^{(dn)}\langle X\rangle^{-\ell n}.
\]
而
\[
 \langle X\rangle^{-2\ell n}
 =(1+\textstyle\sum_j|x_j|^2)^{-\ell n}
 \le\prod_{j=1}^n(1+|x_j|^2)^{-\ell}.
\]
令 \(J_\ell=\int_{\mathbb R^d}(1+|x|^2)^{-\ell}\,dx<\infty\)，得到
\[
 \left\|\prod_jH_j^qF\right\|_2
 \le(K_q\sqrt{J_\ell})^n|F|_{sn}^{(dn)}. \tag{6.4}
\]
结合 (6.3) 即为 (0.3)，其中
\[
 D=BC_H\sqrt{R_q}\,K_q\sqrt{J_\ell}.
\]
所有参数先在单个 \(d\)-维测试空间上选定，随后对全部 \(n\) 使用同一组参数。

**与 OS 记号的对应。** 例如 [O1, §2.5, (21), (23)] 将 linear-growth 条件写成
\[
 |S_n(F)|\le C_1(n!)^{C_2}|F|_{sn},
 \tag{6.5}
\]
其中 \(s,C_1,C_2\) 固定，测试函数属于在碰撞集上连同全部导数消失的 Schwartz 子空间；该文 Remark 2.17 明确将它对应到 OS 1975 的 \(E0'\)。本文的 (0.3) 对全部 \(\mathcal S(\mathbb R^{dn})\) 成立，包括碰撞处的测试，因此限制到该子空间后满足同一正则性要求。若 (6.5) 的约定不显式允许 \(D^n\)，用
\[
 D^n\le e^D n!
\]
即可取 \(C_1=e^D\)、\(C_2=3/2\)。这是对所展示定义的直接验证，不依赖 [O1] 的二维 VOA 构造或其共形性结果。

本文没有将不同文献里也被称为 regularity 的 Laplace-transform 条件与 (6.5) 混同。即使 (6.5) 已满足，引用完整重建定理时仍需逐项核对其其余假设。

## 7. 生成泛函的解析版本

若希望以生成泛函表达正则性，复化 \(\Phi\) 并定义
\[
 Z(h)=\mathbb E e^{i\Phi(h)},\qquad h=u+iv\in\mathcal S_\mathbb C.
\]
由 (0.1)，该期望绝对存在，且
\[
 |Z(u+iv)|\le\mathbb E e^{-\Phi(v)}
 \le\exp\!\left(\tfrac12A^2p_M(v)^2\right). \tag{7.1}
\]
复化后的 (0.2) 给
\[
 Z(h)=\sum_{n=0}^\infty\frac{i^n}{n!}S_n(h^{\otimes n}),
 \tag{7.2}
\]
且这个连续齐次多项式级数在每个 \(p_M\)-有界集合上一致绝对收敛：其各项被固定常数乘
\((2Bp_M(h))^n/\sqrt{n!}\) 控制，级数的比值趋零。级数等于期望可由
\(\mathbb E e^{|\Phi(u)|+|\Phi(v)|}<\infty\) 的支配收敛证明；这个可积性来自 (0.1) 在正、负实参数处的界及 Cauchy--Schwarz。

因此生成泛函在每个有限维复切片上 entire，并具有共同 Schwartz 半范数控制的一致解析展开和二次指数增长。这是可直接核对的生成泛函正则性表述。这里的 Gaussian-order 指增长等级；(0.1)、(0.2) 并未要求高阶连通相关为零。

## 8. 显式预极限控制与原题中剩余的输入

[variance-field.md](variance-field.md) 中的块方差规范场已经有一个更具体的统一预极限半范数
\[
 p(f)=\sum_{z\in\mathbb Z^3}\sup_{x\in z+[0,1]^3}|f(x)|,
 \qquad
 \mathbb E e^{t\Psi_L(f)}\le e^{t^2p(f)^2/2}.
\]
该文还给 \(p(f)\le C\sup_x(1+|x|^2)^2|f(x)|\)。对其每个场极限，可从这个直接界开始使用第 5--7 节，无需先通过闭图寻找未知常数。闭图路线的用途是：即使只假定所讨论的铁磁场已经在 \(\mathcal S'\) 中收敛，仍能得到共同正则性控制。

本文所完成的部分可准确区分为：

| 正则性或结构表述 | 本文得到的结论 |
| --- | --- |
| 每个 \(S_n\) 是 tempered 分布，作用于全部 Schwartz 测试函数 | 成立，(5.2)；包括对角处的测试 |
| 全阶共同半范数和 Gaussian-order 混合矩增长 | 成立，(0.1)、(0.2) |
| 固定线性阶 \(sn\) 的完整测试函数增长界 | 成立，(0.3)，因而满足 (6.5) 展示的 OS linear-growth 正则性 |
| 生成泛函的共同半范数解析展开及二次指数增长 | 成立，(7.1)、(7.2) |
| Schwinger 分布的置换对称性、奇数阶为零 | 成立，分别来自乘积交换性和 spin-flip |
| 全 Euclidean 不变性、完整反射正性、聚类、重建的全部条件 | 本文不证明；块方差场已单独传递的有限几何性质见该文第 4 节 |
| 非碰撞点的平滑函数代表、规范二点幂律、共形协变、非高斯性 | 本文不证明 |

因此，在题面的规范下**如果**全序列 \(\mathcal S'\) 分布极限已经另证，所有 Schwartz 混合矩收敛以及本文具体给出的 Schwinger 正则性随之成立。若只存在子序列极限，则每个这样的极限分别满足上述结论，常数可依赖极限；这不建立极限唯一性或所需的固定纯幂规范。

## 来源与核查范围

- **[S1]** F. Camia, C. Garban, C. M. Newman, *Planar Ising magnetization field I. Uniqueness of the critical scaling limit*, arXiv:1205.6610v5，Theorem 3.6 的有限图 GHS 表述：<https://arxiv.org/html/1205.6610v5>。
- **[S2]** J. Ding, J. Song, R. Sun, *A New Correlation Inequality for Ising Models with External Fields*, arXiv:2107.09243v3，Corollary 1.3、Remark 1.4：<https://arxiv.org/html/2107.09243v3>。实际使用的格点、极限、符号与包络步骤已完整证明于 [moment-transfer.md](moment-transfer.md)。
- **[F1]** Dietmar Vogt, *Lectures on Fréchet spaces*, Sommersemester 2000，Theorem 1.8：<https://www2.math.uni-wuppertal.de/~vogt/vorlesungen/fs.pdf>。2026-10-07 直接核对其 Fréchet 空间之间的闭图定理及证明。
- **[F2]** Richard Melrose, *18.155 Lecture 5, 19 September 2013*, Theorem 1：<https://math.mit.edu/~rbm/18-155-F13/Lecture5v2.pdf>。2026-10-07 直接核对其 tempered Schwartz kernel theorem 表述；本文第 6 节另给 Hermite 张量界与完整测试函数的具体转换。
- **[O1]** Maria Stella Adamo, Yuto Moriwaki, Yoh Tanimoto, *Osterwalder-Schrader axioms for unitary full vertex operator algebras*, arXiv:2407.18222v2，§2.5 的式 (21)、(23) 和 Remark 2.17：<https://arxiv.org/html/2407.18222v2>。2026-10-07 直接核对的是正则性定义、半范数及不同 OS 标记的对应；该文二维模型的定理没有作为三维输入。
- **OS 原始书目。** K. Osterwalder, R. Schrader, *Axioms for Euclidean Green's functions II*, Commun. Math. Phys. **42**, 281--305 (1975)，<https://doi.org/10.1007/BF01608978>。本次直接可访问的原文页面仅核对书目及摘要；(6.5) 的可访问精确定义采用 [O1]，不声称直接读到了原始 PDF 的全部内容。

核心推导均在本文展示，不新增数值测试，也不将抽象正则性界解释为缺失的三维临界融合估计。
