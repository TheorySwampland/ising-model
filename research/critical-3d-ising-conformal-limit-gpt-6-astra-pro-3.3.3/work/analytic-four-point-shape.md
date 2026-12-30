# 实际四点比值的解析极限接口

日期：2026-10-07。单元：Ising 3.3.3。读取基线为远端 main `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`。本稿接续本单元 [output/status.md](../output/status.md) 的 (SV6)–(SV8)、(WG1)–(WG4)，把已有四点/Wick 比值的弱星接口接到其他 unit 已证明的实际场紧性、分离点核收敛和连续欧氏不变性。原始[完整题面](../input/problem.md)仍未解决。

**本稿的新接口。** 沿任意实格距序列，先提取同一实际块方差规范场的 law 子序列。若该场极限不是白噪声，则原有四点/Wick 比值沿这个已经选定的子序列在全部离对角紧集上一致收敛到该场的解析、欧氏不变四点比值。已有临界共同正则尺度提供实际、无界、满足这个条件的尺度集合。任意尺度序列中尚未排除白噪声极限；在这一退化情形，场的四点核与 Wick 分母同时消失，现有证明只保留有界比值的弱星接口。

这里导入的场构造、反射正谱、全部离对角解析性和连续旋转证明明确归属于来源 unit；本稿不把它们重新登记为独立新定理。新增部分是归一化适配、同子序列比值识别、非白噪声紧子类上的统一分母、全尺度带 Wick 权的旋转缺陷，以及与已有有符号 Ward 接口的准确拼接。

## 1. 固定来源与核查范围

以下文件均在上述同一 main 提交读取；链接固定该提交。各 unit 地位平等，采用依据是所列证明与前提。本稿未修改任何 peer 文件。

| 编号 | 来源文件 | 本稿使用的准确内容 |
| --- | --- | --- |
| P1 | [3.3.4 / variance-field.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/variance-field.md) | 实际块方差规范场在负阶 Hermite Hilbert 空间中的紧性、每个极限非零、全部 Schwartz 混合矩、任意实格距的同极限适配。 |
| P2 | [3.3.4 / two-point-kernel.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/two-point-kernel.md) | §§1–3 的实际归一化二点环带界、同一场子列的局部一致点核收敛、正协方差测度；§5 的纯接触协方差恰为单位 Gaussian 白噪声。 |
| P3 | [3.3.4 / tangent-constraint.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/tangent-constraint.md) | Theorem 4.1：每个实际 tangent 的正则二点核或恒零，或在全部非零位移严格为正。Theorem 5.1 的全尺度白噪声排除条件仍未证明。 |
| P4 | [3.3.4 / rotation-audit.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md) | 完整 (A3)–(A54) 重构：原生多项式 RP、坐标谱锥、全部分离点解析、接触正规序、点链的自伴插入与双指数谱尾、角频消失，得到每个实际 tangent 的连续欧氏不变性。 |
| P5 | [3.3.5 / normal-extension.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/normal-extension.md) | (E3)–(E49)：只依赖已有实际 law 子列的归一化二点环带界及全矩，得到全部离对角实解析，并以真实格点 cut 路径得到原点核沿同一子列的局部一致收敛。原文以固定幂规范陈述；本稿 §3 逐项说明实际使用的估计也适用于 P1 的规范。 |
| P6 | [3.3.4 / contact-removal.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/contact-removal.md)、[gaussian-detection-repair.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md) | 高阶奇异矩只有 Gaussian 配对接触；第四 connected 分布全局绝对连续。修复后的正源 Lee–Yang 与正包络证明给第四缺陷为零 iff Gaussian。未采用已经撤回的 literal ADC (6.44) actual-spectator 全阶上界。 |
| P7 | [3.3.4 / block-correlation.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/block-correlation.md) | Lemma 1 与 Theorem 2：ADC 的实际临界正则半径给共同尺度上的二点下包络，以及任意预先固定有限正探针族的正跨块协方差。 |

决定性 blob：P2 `6664464961c1a768dc82634ccb0080502720060a`；P3 `1359c2662cac5de59baebdfe54ef4d00d3df2375`；P4 `34e0a5971969d937d6b81ad37b149f3a8637893c`；P5 `aee8f559ef8ac6035dba2533b98d0060f4aaa6a8`；P6 的 Lee–Yang 修复 `c8033128742b87b2667aa6690c7bfe916492bdbe`；P7 `a59906e3f56502663c2157c22400f0e842b567c3`。

P4 的主证明来源是 plain unit（Ising 3.3.1）在 `3697dfc93bba9aa679522cf7c0ab0f71cb6f657c` 的 `axial-cone-tangent-rotation.md`、`spectral-cutoff-rotation.md`、`logarithmic-chain-insertions.md`。此次逐项核查的是新的 axial 证明链，不追认被其绕开的历史 round-cone 链。另一研究分支直接审读了 plain 三稿；本分支全文重构 P4。两侧 Cauchy 分支、反射轨道标签、对角层步长、真实点链端点与链保持正距离、对小插入间隔一致的双指数尾、仅两个中央插入的角增长是重点核查项。

P5 的全文核查保留了四点矩形的 cut 秩仅为 11 的事实。其解析传播使用固定宽度 Hilbert 值条带和与导数阶无关的三圆指数；点核收敛另用保持原有严格 cut 的真实格点路径。这些额外步骤有效时，旧秩亏损不再阻止固定离对角点核收敛。

原始外部量词另核对 [ADC v4, Theorem 5.6、Definition 5.11 / Theorem 5.12](https://arxiv.org/html/1912.07973v4)：滑动红外界和临界正则尺度允许最近邻、维数大于二及临界自由极限。三维 [Duminil-Copin–Panis v2, Theorem 1.5](https://arxiv.org/html/2404.05700v2) 的指数界明确以指数存在为前提；本稿没有把它改写为一个无条件的精确幂律。

## 2. 任意实格距及准确点规范

始终固定题面的临界最近邻、零场、自由态，记

\[
G(z)=\langle\sigma_0\sigma_z\rangle,
\qquad Q_L=\{0,\ldots,L-1\}^3,
\qquad \Gamma_L^2=\sum_{x,y\in Q_L}G(x-y).
\tag{AS1}
\]

对任意实格距 \(0<a<1\)，令

\[
L(a)=\lfloor a^{-1}\rfloor,
\qquad b_a=\frac{a^{-3}}{\Gamma_{L(a)}},
\qquad
\Psi_a(f)=\frac1{\Gamma_{L(a)}}\sum_z\sigma_zf(az).
\tag{AS2}
\]

这是 P1 的实际方差规范，未指定临界指数。它与原题固定幂场的关系是准确的确定性倍数

\[
\Phi_a(f)=\bigl[c\,a^{3-\Delta}\Gamma_{L(a)}\bigr]\Psi_a(f).
\tag{AS3}
\]

方括号的有限严格正极限仍待证明；本稿不以调整它的方式宣称原题归一化已经确定。

对有标签点组 \(Z=(z_1,\ldots,z_n)\) 定义

\[
s_{n,a}(aZ)=b_a^n\Big\langle\prod_{i=1}^n\sigma_{z_i}\Big\rangle,
\qquad k_a(az)=b_a^2G(z).
\tag{AS4}
\]

于是完整矩核准确为

\[
\mathbb E\prod_{i=1}^n\Psi_a(f_i)
=a^{3n}\sum_Zs_{n,a}(aZ)\prod_i f_i(az_i).
\tag{AS5}
\]

在 \(\mathcal O=\operatorname{Conf}_4(\mathbb R^3)\) 上写

\[
W_a(X)=k_a(x_1-x_2)k_a(x_3-x_4)
+k_a(x_1-x_3)k_a(x_2-x_4)
+k_a(x_1-x_4)k_a(x_2-x_3),
\tag{AS6}
\]

此式先定义于格点四元组。原有比值正是

\[
\theta_a(X)=\frac{s_{4,a}(X)}{W_a(X)}
=\frac{\langle\sigma_{z_1}\sigma_{z_2}\sigma_{z_3}\sigma_{z_4}\rangle}
{G_{12}G_{34}+G_{13}G_{24}+G_{14}G_{23}}.
\tag{AS7}
\]

有限路径的铁磁下界给每个固定不同源对 \(G_{ij}>0\)，故分母正。三个 GKS 下界和 Lebowitz 上界给

\[
\frac13\le\theta_a\le1.
\tag{AS8}
\]

归一化 \(b_a\) 在 (AS7) 中完全抵消。本文改变的是该比值的极限识别工具，未改变本单元既有 observable。

以每个胞元左下格点角作常数延拓，记 \(\bar s_{n,a},\bar W_a,\bar\theta_a\)。重复源胞元仍沿用 (WG1) 的约定 \(\bar\theta_a=1\)。对任意 \(K\Subset\mathcal O\)，充分小 \(a\) 时相应格点角及所需有限邻步均无重复，故 \(\bar s_{4,a}=\bar\theta_a\bar W_a\) 在 \(K\) 上准确成立。

## 3. 归一化适配不增加纯幂前提

P1 给 \(\{\Psi_a\}_{a\downarrow0}\) 的实际强 \(\mathcal S'\) 紧性，更具体地在其负阶 Hermite Hilbert 空间中紧，并给共同 Schwartz 矩界。对任意指定 \(a_j\downarrow0\)，可抽取

\[
\Psi_{a_j}\Rightarrow P,
\tag{AS9}
\]

其全部 Schwartz 混合矩在同一子序列收敛。以下凡写 (AS9)，即把该 law 子序列固定；随后不为不同几何、不同矩阶或不同测试各自重新抽取子列。

所需的完整紧支撑核 passage 也能从这些实际输入直接核查。偶阶格点核是正测度；对支撑在固定乘积紧集中的测试 \(F\)，取一个非负光滑 \(h\)，在该紧集的全部单点投影上至少为一，则

\[
|S_{n,a}(F)|\le\|F\|_\infty\,\mathbb E\Psi_a(h)^n.
\]

右侧沿全部尺度一致有界。有限个乘积测试的和在同一紧集上的连续函数中一致稠密；配合固定光滑 cutoff，混合矩收敛遂识别任意紧支撑光滑 \(F\) 的核极限。这个共同总质量界还控制随后离散分部求和中的移动测试误差。奇阶恒零。因此没有把只知单个测试的 law 收敛直接当作未证的高维点核收敛。

实格距的处理是准确恒等式

\[
\Psi_a(f)=\Psi_{L(a)}^{\rm integer}(f_{aL(a)}),
\qquad f_s(x)=f(sx),\qquad aL(a)\longrightarrow1.
\tag{AS10}
\]

P1 的共同 Hilbert 二阶界控制这个移动测试在整个随机分布空间中的误差；全部混合矩的 passage 同样保留。因此可能的极限类就是 P1–P3 的实际类 \(\mathcal K\)，与整数逆格距得到的类相同。

P2 在每个固定二点环带给全部整数尺度的一致界。由

\[
k_a(az)
=(aL)^{-6}\frac{L^6}{\Gamma_L^2}G(z),
\qquad \frac zL=\frac{az}{aL},\qquad L=L(a),
\tag{AS11}
\]

立即得到对所有充分小实格距的

\[
\sup_{\rho\le|az|_\infty\le M}b_a^2G(z)
\le B_{\rho,M}<\infty,
\qquad 0<\rho<M<\infty.
\tag{AS12}
\]

这是 P5 的 (E3) 唯一需要的归一化输入。下面明确核对它足以代替原稿中的固定 \(c a^{-\Delta}\)。

对 P5 的一个原生严格 cut，法向 \(v\in\{e_i,e_i\pm e_j\}\)，令 \(q_{v,B}\) 沿 \(v\) 平移高侧标签组 \(B\)。实际反射商上的 \(0\le T_v\le I\) 不依赖点规范。把低侧反射成 \(F_a\)，高侧内移成 \(G_a\)，每个点自旋均乘本稿的 \(b_a\)，就有

\[
s_{n,a}(aZ)=(F_a,T_v^{\ell}G_a)_\theta.
\tag{AS13}
\]

在固定离对角小邻域 \(U\) 中，严格投影间隙和组内点距有共同正下界，且 \(a\ell\) 有共同正下界。取整数 \(j=\lfloor\ell/4\rfloor\)，正谱给

\[
\left|a^{-m}\Delta_{a q_{v,B}}^m s_{n,a}(aZ)\right|
\le\left(\frac{2m}{ea\ell}\right)^m
\|T_v^jF_a\|_\theta\|T_v^jG_a\|_\theta.
\tag{AS14}
\]

每个反射范数是不同点的偶矩。Wick 配对中每个因子准确为 \(b_a^2G(z-z')\)，其物理距离位于依 \(U\) 的固定环带；(AS12) 直接控制它。点规范没有留下额外网格幂。因此，对固定 \(n,U\)，

\[
\left|a^{-m}\Delta_{a q_{v,B}}^m s_{n,a}(aZ)\right|
\le C_U A_U^m m!,\qquad m\ge1,
\tag{AS15}
\]

与 \(a,m\) 无关的常数正是 P5 (E16) 的形式。所有测试函数的完整核收敛由 (AS5)、(AS9) 的全矩和共同核半范数保证。

此后 P5 的证明不再使用规范的幂律形式。为明确其导入范围，保留如下五项必需步骤：

1. 真实有限差分分部求和，把 (AS15) 传为严格 cut 方向的分布导数阶乘界；总平移方向导数为零。
2. 无坐标投影重合的区域中，嵌套 suffix cut 与总平移构成标签空间的基；随阶数改变的紧支撑 cutoff 给联合 Fourier 阶乘界。
3. 任意投影退化构型的原严格 cut 张成空间中，总能选择一个方向打破全部投影相等。证明只用有限真超平面不能覆盖该空间，未宣称原空间本来满秩。
4. 共同宽度的 Hilbert 值全纯条带和固定有限次三圆传播，把邻近一般构型的联合解析性传回退化构型。三圆指数在选择导数阶前固定，故解析半径仍正。
5. 原格点点值在一般区域先由整数 cut 路径等度控制；退化点沿原严格 cut 作实际 \(O(\epsilon/a)\) 步移动，累计误差为 \(C\epsilon+O(a)\)。先取已选 law 子列的格距极限，再令 \(\epsilon\downarrow0\)，得到全部离对角紧集上的点值一致收敛。

所以导入 P5 后得到以下适配结论：沿任意已经固定的 (AS9)，每个 \(S_{n,P}\) 在 \(\operatorname{Conf}_n\) 上有唯一解析密度 \(s_{n,P}\)，且

\[
\sup_{X\in K}|\bar s_{n,a_j}(X)-s_{n,P}(X)|\longrightarrow0,
\qquad K\Subset\operatorname{Conf}_n(\mathbb R^3).
\tag{AS16}
\]

胞元常数延拓的版本由格点点值结论及极限密度在稍大紧集上的一致连续性立即得到。此处没有主张原格点所有混合高阶差商逐点收敛；P5 并未提供那项额外结论，本稿也不使用它。

由 P2–P3，同一 \(P\) 的协方差为

\[
\mu_P=c_P\delta_0+k_P(x)\,dx,
\qquad c_P\ge0,
\qquad k_P\in L^1_{\rm loc},
\tag{AS17}
\]

且恰有二择一：\(k_P\equiv0\)，此时 \(P=W\) 是单位 Gaussian 白噪声；或者 \(k_P(x)>0\) 对所有 \(x\ne0\) 成立。\(s_{2,P}(x,y)=k_P(x-y)\) 指的是分离点密度；未删除 (AS17) 中可能的二点接触。

P4 给同一实际 \(P\) 的连续欧氏不变性。矩分布的欧氏不变性与分离密度的连续性使 \(s_{n,P}\) 在每个分离构型上均欧氏不变。这个步骤无需把固定幂全极限加入 (AS9)。

## 4. 非白噪声极限中的同子列解析比值

**定理 4.1。** 设 (AS9) 已经沿指定实格距子序列成立，并且 \(P\ne W\)。令

\[
W_P(X)=k_P(x_1-x_2)k_P(x_3-x_4)
+k_P(x_1-x_3)k_P(x_2-x_4)
+k_P(x_1-x_4)k_P(x_2-x_3),
\qquad
\theta_P(X)=\frac{s_{4,P}(X)}{W_P(X)}.
\tag{AS18}
\]

则 \(W_P(X)>0\) 在整个 \(\mathcal O\) 成立，并有

\[
\boxed{\quad
\bar\theta_{a_j}\longrightarrow\theta_P
\quad\text{于 }C^0_{\rm loc}(\mathcal O)
\text{ 的一致范数意义。}\quad}
\tag{AS19}
\]

这里左侧是胞元常数函数，故准确含义是每个紧集上的上确界差趋零，并不声称预极限函数连续。极限满足

\[
\theta_P\in C^\omega(\mathcal O),
\qquad \frac13\le\theta_P\le1,
\qquad
\theta_P(Rx_1+t,\ldots,Rx_4+t)=\theta_P(X)
\tag{AS20}
\]

对全部 \(R\in O(3)\)、\(t\in\mathbb R^3\) 成立；全部点标签置换亦保持它。若原先沿此序列已有 (WG2) 的弱星极限 \(\Theta\)，则 \(\Theta=\theta_P\) 几乎处处。没有额外点态子列。

**证明。** P3 的二择一及 \(P\ne W\) 给所有六个二点因子严格正。对固定 \(K\Subset\mathcal O\)，连续性使

\[
d_{P,K}:=\min_{X\in K}W_P(X)>0.
\tag{AS21}
\]

(AS16) 的二点、四点版本给 \(\bar W_{a_j}\to W_P\)、\(\bar s_{4,a_j}\to s_{4,P}\)，均在稍大的分离紧集上一致。因此充分大 \(j\) 有 \(\bar W_{a_j}\ge d_{P,K}/2\)。由 \(0\le s_{4,P}\le W_P\)，例如可取

\[
\sup_K|\bar\theta_{a_j}-\theta_P|
\le\frac{2}{d_{P,K}}
\left(\sup_K|\bar s_{4,a_j}-s_{4,P}|
+\sup_K|\bar W_{a_j}-W_P|\right)\longrightarrow0.
\tag{AS22}
\]

解析分母在实域无零点，所以解析商局部存在；(AS8) 传递界。P4 的欧氏不变性和矩的置换对称给 (AS20)。一致收敛与弱星极限的唯一配对识别给最后一项。∎

非白噪声在这里仅指正则二点核非零，仍包括大量 Gaussian 场。它没有被替换成“非 Gaussian”。

**第四缺陷的准确识别。** P6 给第四 connected 分布没有额外对角质量，因此其非负密度为

\[
q_{4,P}(X)=W_P(X)-s_{4,P}(X)
=W_P(X)[1-\theta_P(X)]
\quad (X\in\mathcal O).
\tag{AS23}
\]

结合修复后的 Lee–Yang 判据，

\[
P\text{ Gaussian}
\quad\Longleftrightarrow\quad
\theta_P\equiv1
\qquad(P\ne W).
\tag{AS24}
\]

这一等价不要求 \(c_P=0\)：Gaussian 配对接触在四阶 connected 分布中已经抵消。若 \(P\) 非 Gaussian，则 \(1-\theta_P\) 是非负且非恒零的解析函数；其严格正集在连通的 \(\mathcal O\) 中稠密。故任意四个预先固定的非零非负体场光滑探针都能检测负四阶累积量。它不保证每个指定对称点构型上的严格性，也未证明实际出现任何 \(\theta_P<1\)。

商收敛 (AS19) 本身只在离对角使用点核，不需要 P6；P6 只用于 (AS24) 和完整随机场非 Gaussian 性的双向识别。

## 5. 非白噪声紧子类与实际共同尺度

固定非零非负 \(f,g\in C_c^\infty(\mathbb R^3)\)，其支撑有正距离。定义

\[
r_a=\mathbb E[\Psi_a(f)\Psi_a(g)],
\qquad
r(P)=\mathbb E_P[X(f)X(g)],
\qquad
\mathcal K_\epsilon=\{P\in\mathcal K:r(P)\ge\epsilon\},\quad\epsilon>0.
\tag{AS25}
\]

共同高矩界使 \(r\) 在实际紧极限类 \(\mathcal K\) 上连续；不交支撑给 \(r(W)=0\)，而 P3 的正核给 \(r(P)>0\) 对全部 \(P\ne W\)。所以 \(\mathcal K_\epsilon\) 是不含白噪声的紧集，允许为空。

为避免假设一个尚未证明的“law 自动给所有点值连续”原则，先记录本稿实际需要的连续性。若 \(P_m\to P\) 于 \(\mathcal K\)，则

\[
s_{n,P_m}\longrightarrow s_{n,P}
\quad\text{局部一致于 }\operatorname{Conf}_n.
\tag{AS26}
\]

证明可用实际尺度的对角选择：每个 \(P_m\) 都由一条真实网格子列获得。利用 (AS16)，从这条子列中选择一个足够小的 \(a_m\)，使其 law 距离 \(P_m\) 小于 \(1/m\)，并使指定的前 \(m\) 个紧集和前 \(m\) 阶核与 \(s_{n,P_m}\) 的一致误差小于 \(1/m\)。law 距离可在 P1 的可分 Hilbert 空间上取弱收敛度量。由 \(P_m\to P\)，该真实 \(\Psi_{a_m}\) 的 law 趋于 \(P\)；再用 (AS16) 唯一识别同一子列点核，三角不等式给 (AS26)。这个论证只使用已有实际点核收敛，不需要预极限高阶混合差商收敛。

故对每个 \(K\Subset\mathcal O\)，只要 \(\mathcal K_\epsilon\ne\varnothing\)，

\[
\boxed{\quad
d_{K,\epsilon}:=
\min_{P\in\mathcal K_\epsilon}\min_{X\in K}W_P(X)>0.
\quad}
\tag{AS27}
\]

这里联合连续性由 (AS26) 的局部一致连续性和每个核的空间连续性得到。实际尺度上，在集合 \(\{a:r_a\ge\epsilon\}\) 中所有充分小的格距也满足 \(\inf_K\bar W_a\ge d_{K,\epsilon}/2\)：否则抽取相应场 law 极限，矩收敛使它落在 \(\mathcal K_\epsilon\)，而 (AS16) 反驳分母下界失败。相同反证使 \(\bar\theta_a\) 在这类实际尺度上局部一致预紧，极限全部是 (AS18) 的解析欧氏比值。

不能把 (AS27) 的 \(\mathcal K_\epsilon\) 换成整个 \(\mathcal K\setminus\{W\}\) 而仍宣称统一正下界；后一个集合可能向 \(W\) 逼近。

**实际非空尺度。** P7 用真正临界模型的正则半径 \(R\) 证明

\[
G(z)\ge a_*\frac{\chi_R}{R^3}
\qquad (|z|_1\le R),
\tag{AS28}
\]

其中有共同 \(a_*>0\) 及无界的 dyadic 正则半径集合。先固定 \(f,g\) 的非零紧支撑正核心，取一个固定 dyadic \(K_0\) 大于它们支撑并的 \(\ell^1\) 直径。对 \(L=R/K_0\)，P7 Theorem 2 给

\[
\mathbb E[\Psi_{1/L}(f)\Psi_{1/L}(g)]
\ge b_{f,g}>0,
\tag{AS29}
\]

所有这些共同正则尺度使用同一 \(b_{f,g}\)。因此这组真实、无界的格距满足 §5 的非白噪声筛选；其每条尺度序列都有局部一致解析比值子列，且与同一个实际随机场相容。

点分母也可在有限几何范围直接看到：(AS28) 与 \(\Gamma_L^2\le L^3\chi_R\) 给

\[
\frac{L^6}{\Gamma_L^2}G(z)\ge a_*K_0^{-3}
\qquad (|z|_1\le K_0L).
\tag{AS30}
\]

这表明本稿的非白噪声条件在已知实际尺度集合上确有输入。它没有证明任意预先指定的稀疏尺度序列都能与该集合相交，也没有把正二点分母转换成严格四点缺陷。

## 6. 任意尺度序列的共同极限与退化边界

即使没有 §4 的非白噪声前提，对任意 \(a_j\downarrow0\)，仍能在同一子序列上同时取得

\[
\Psi_{a_j}\Rightarrow P\in\mathcal K,
\qquad
\bar\theta_{a_j}\overset{*}{\rightharpoonup}\Theta
\quad\text{于 }L^\infty(\mathcal O),
\qquad\frac13\le\Theta\le1.
\tag{AS31}
\]

先用实际场紧性，再用可分 \(L^1(\mathcal O)\) 上的弱星子列即可；若 (WG2) 的 \(\Theta\) 已经固定，则只从那条序列提取场子列，\(\Theta\) 保持原值。所有矩、分离点核和共同测试仍沿最后这一条子列。

由 (AS16) 和 \(\bar s_{4,a}=\bar\theta_a\bar W_a\)，对每个紧支撑测试 \(F\) 有

\[
\int F s_{4,P}
=\lim_j\int F\bar\theta_{a_j}\bar W_{a_j}
=\int F\Theta W_P.
\]

因此所有尺度都保留准确的加权识别

\[
\boxed{\qquad s_{4,P}=\Theta W_P
\quad\text{几乎处处于 }\mathcal O.\qquad}
\tag{AS32}
\]

当 \(P\ne W\) 时它与定理 4.1 一致。当 \(P=W\) 时，\(k_P\equiv0\)，从而 \(W_P=s_{4,P}=0\) 于分离构型；(AS32) 成为 \(0=0\)。不能除以这个极限分母。\(\bar\theta_{a_j}\) 的实际弱星值可能记录一个在块方差单位中消失的相对四点量，现有论证不能据此认定它解析、连续旋转不变、等于一或代表非 Gaussian 场。

这是一项已证工具的适用边界，未构造题面实际模型的坏 \(\Theta\) 反例，也未证明白噪声 tangent 实际存在。

### 6.1 全尺度带 Wick 权的旋转缺陷

P4 与 (AS16) 还有一项不要求排除白噪声的后果。对每个固定 \(n\) 和 \(K\Subset\operatorname{Conf}_n\)，

\[
\sup_{R\in O(3)}\sup_{X\in K}
|\bar s_{n,a}(RX)-\bar s_{n,a}(X)|\longrightarrow0
\qquad(a\downarrow0).
\tag{AS33}
\]

若不成立，选择失败的 \(a_j\)、\(R_j\)、\(X_j\)，再抽取实际场 law 极限。旋转轨道 \(O(3)K\) 是离对角紧集；(AS16) 在这个统一紧集上收敛到同一个欧氏不变密度，直接矛盾。无需先假设 \(R_j\) 或 \(X_j\) 收敛，也未对胞元边界作连续性假设。二点版本及乘积给 \(\bar W_a\) 的同样结论。

利用准确代数式

\[
\bar W_a(X)[\bar\theta_a(RX)-\bar\theta_a(X)]
=[\bar W_a(X)-\bar W_a(RX)]\bar\theta_a(RX)
+\bar s_{4,a}(RX)-\bar s_{4,a}(X),
\]

以及 \(|\bar\theta_a|\le1\)，得到

\[
\boxed{\quad
\sup_{R\in O(3)}\sup_{X\in K}
\bar W_a(X)|\bar\theta_a(RX)-\bar\theta_a(X)|
\longrightarrow0.
\quad}
\tag{AS34}
\]

这是全尺度、原生格点比值的确定加权结论。在 §5 的非白噪声尺度上可由统一分母删去 \(\bar W_a\)；对全部尺度删去它仍需要额外输入。(AS34) 没有给速率，也没有将有限旋转缺陷擅自微分。

## 7. 既有有符号 Ward 接口的加强

本单元 (SV7) 的未除格距中央响应和 (WG3) 的重编号恒等式保持原定义：

\[
C^\theta_{i\mu,a}=aD_{i\mu,a}\theta_a,
\qquad
\mathscr W_a(F,v)
=a^{11}\sum_XF(X)\sum_{i,\mu}v_\mu(x_i)C^\theta_{i\mu,a}(X)
=-a^{12}\sum_X\theta_a(X)
\sum_i\operatorname{div}_{i,a}(Fv(x_i)).
\tag{AS35}
\]

此处 \(F\in C_c^\infty(\mathcal O)\)，\(v\) 为光滑向量场；离散散度按原来的中央差分。紧支撑与离对角缓冲保证格点重编号无边界或重复源问题。

沿定理 4.1 的同一非白噪声子列，(AS19) 和光滑测试的胞元采样误差给

\[
\boxed{\quad
\lim_j\mathscr W_{a_j}(F,v)
=\int_{\mathcal O}F(X)
\sum_i v(x_i)\cdot\nabla_i\theta_P(X)\,dX.
\quad}
\tag{AS36}
\]

相比 (WG4)，右侧现在是与同一个实际随机场对应的经典解析函数。证明仍通过分部求和，未使用 \(D_{i\mu,a}\theta_a\) 的逐点收敛、逐点一致界或 \(o(a)\) 响应。

对欧氏 Killing 向量场 \(v(x)=t+Ax\)、\(A^T=-A\)，(AS20) 可在极限中直接微分，所以 (AS36) 为零。一般单点方向导数无需为零。对特殊共形向量场

\[
v_b(x)=2(b\cdot x)x-|x|^2b,
\]

仍需证明真正的解析恒等式

\[
\mathcal A_{b,P}(X):=
\sum_i v_b(x_i)\cdot\nabla_i\theta_P(X)=0.
\tag{AS37}
\]

连续欧氏不变性和实解析性没有证明 (AS37)。即使某条路线另行证明它，原题还需要同一场的正确固定纯幂规范、唯一全极限、精确 Riesz 二点函数、非 Gaussian 幅度以及全部阶和全部 admissible 有限 Möbius 变换的要求。\(\theta_P\equiv1\) 与许多未必共形的 Gaussian 协方差相容，故单独关闭四点标量接口也不足以关闭完整题面。

## 8. 当前结论与审查点

本稿把旧弱星接口分成有明确模型含义的两种情况：非白噪声的实际 tangent 给同子列、局部一致、解析欧氏四点比值；白噪声 tangent 上只保留 (AS31)–(AS32) 的共同加权识别。后者仍是全尺度结论中不可删除的边界。

最直接可用的无条件子序列来自 (AS29) 的实际共同正则尺度。最直接的全尺度加强是 (AS34) 的 Wick 加权旋转缺陷。它们均未产生 \(\theta_P<1\)，也未得到 (AS37) 的特殊共形抵消。

根任务复核宜逐项检查：实格距点规范中的 \(a^{-3}\)；(AS14)–(AS15) 只用实际归一化二点环带界；固定 law 子列后 (AS16) 没有再次提取；白噪声二择一没有误写为 Gaussian 二择一；(AS26) 的实际尺度对角选择；(AS27) 只在闭的 \(\mathcal K_\epsilon\) 上取正最小值；(AS34) 保留 Wick 权；(AS36) 通过求和分部而非差分点态收敛识别。本文是书面解析证明与已固定来源的接口整合，没有用有限数值实验替代无穷尺度论证。
