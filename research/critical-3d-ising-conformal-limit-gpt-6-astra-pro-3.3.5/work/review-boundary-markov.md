# 独立复核：边界 Markov 继承审计

日期：2026-10-07。复核者：本 unit 的 ward bridge 路线。

对象：[boundary-markov-audit.md](boundary-markov-audit.md)。本次先读取单元几何与变量定义，独立推导一般耦合下的单元协方差和 Schur 缺陷，再对照作者稿、原始 Boltzmann 枚举及完整三色场极限。另核查固定 cylinder 逼近的量词、Riesz 原子附例及 germ-Markov 必要局部性的原始来源。没有编辑作者稿。

**结论：本次复核范围内全部通过，无须修正。** 反例确实排除一种一般的条件独立性闭性推理；它没有排除固定临界最近邻三维模型中所需的边界预测估计。固定模型、宏观法向距离、有限外盒以及固定 decoder 的限制均已准确写入作者稿。

## 1. 一般耦合下的独立闭式核算

设单元权重为

\[
\exp\{K(L+R)(B_1+B_2+B_3)\},\qquad t=\tanh K\in[0,1).
\]

记 \(S=B_1+B_2+B_3\)、\(P=B_1B_2B_3\)。直接对 \(L,R\) 求和，边界构型的权重为 \(4\cosh^2(KS)\)。令

\[
A_1=\cosh^2K=\frac1{1-t^2},\qquad
A_3=\cosh^2(3K)=\frac{(1+3t^2)^2}{(1-t^2)^3},
\]

\[
D=A_3+3A_1=\frac{4(1+3t^4)}{(1-t^2)^3}.
\tag{R1}
\]

完整的 32 构型配分函数为 \(8D\)。八个边界构型中，两个 \(|S|=3\) 构型和六个 \(|S|=1\) 构型分别用 \(A_3,A_1\) 加权即可计算任何边界矩。

条件均值由四种 \(S\) 的值直接确定：

\[
m(B)=aS+bP,
\qquad
a=\frac{t(1+t^2)}{1+3t^2},\quad
b=-\frac{2t^3}{1+3t^2}.
\tag{R2}
\]

对固定 \(i\ne j\)，独立求和得到

\[
\boxed{\begin{aligned}
r&=\mathbb E[B_iB_j]
 =\frac{A_3-A_1}{D}
 =\frac{2t^2(1+t^2)}{1+3t^4},\\
c&=\mathbb E[LB_i]
 =\frac{\sinh(3K)\cosh(3K)+\sinh K\cosh K}{D}
 =\frac{t(1+t^2)^2}{1+3t^4},\\
v&=\mathbb E[LR]=\mathbb E[m^2]
 =\frac{\sinh^2(3K)+3\sinh^2K}{D}
 =\frac{t^2(3+t^4)}{1+3t^4}.
\end{aligned}}
\tag{R3}
\]

这里 \(v=\mathbb E[m^2]\) 使用了给定全部 \(B\) 后左右的精确条件独立性，没有使用高斯假设。

边界协方差是

\[
M=(1-r)I_3+r\mathbf1\mathbf1^{\mathsf T}.
\]

其特征值为 \(1-r,1-r,1+2r\)，均严格正。左右对边界的混合协方差都是 \(c\mathbf1\)，所以与单元具有相同协方差的高斯向量，其左右条件协方差为

\[
\kappa=v-c^2\mathbf1^{\mathsf T}M^{-1}\mathbf1
=v-\frac{3c^2}{1+2r}.
\tag{R4}
\]

由 (R3) 化简可得一个不依赖作者稿表达式的正闭式：

\[
\boxed{\quad
\kappa=
\frac{4t^6(1-t^2)^2}
{(1+3t^4)(1+4t^2+7t^4)}>0
\quad(0<t<1).
\quad}
\tag{R5}
\]

例如，通分 (R4) 后的关键分子是

\[
(3+t^4)(1+4t^2+7t^4)-3(1+t^2)^4
=4t^4(1-t^2)^2.
\]

另一方面，\(\mathbb E[PB_j]=r\)、\(\mathbb E[S^2]=3(1+2r)\)，故

\[
\mathbb E\left(P-\frac{r}{1+2r}S\right)^2
=\frac{(1-r)(1+3r)}{1+2r}.
\]

结合 (R2)，正好恢复作者稿的

\[
\kappa=b^2\frac{(1-r)(1+3r)}{1+2r}.
\tag{R6}
\]

两条计算路线一致。严格性仅在 \(K>0\) 使用；\(K=0\) 给 \(b=\kappa=0\)，也与独立单元相符。

## 2. \(K=\log2\) 的全部精确常数

此时 \(t=3/5\)、\(\tanh3K=63/65\)，故

\[
a=\frac{51}{130},\qquad b=-\frac{27}{130}.
\]

边界未归一化的相对权重是 \(|S|=3\) 时的 \(169\)，以及 \(|S|=1\) 时的 \(16\)，总相对权重为 \(2\cdot169+6\cdot16=434\)。由 (R1)，原始 Boltzmann 配分函数为

\[
Z=\frac{5425}{32}.
\]

它与作者稿高温权重约定的配分函数并不冲突：每条边提取一个 \(\cosh K\) 后，

\[
\frac{Z}{\cosh^6K}=\frac{27776}{625}.
\tag{R7}
\]

协方差与回归常数为

\[
r=\frac{153}{217},\qquad
c=\frac{867}{1085},\qquad
v=\frac{4401}{5425},
\]

\[
\frac{3c^2}{1+2r}=\frac{2255067}{2837275},\qquad
\boxed{\kappa=\frac{46656}{2837275}}.
\tag{R8}
\]

这些数值全部通过了独立闭式与原始 32 构型枚举的比较。作者的 [boundary_markov.py](../check/boundary_markov.py) 使用有理数 \(q=e^K\) 和权重 \(q^{\sum_e\sigma_i\sigma_j}\)，并直接反演 \(3\times3\) 边界协方差矩阵。本次以 `runpy.run_path` 加载其 `check_cell`，独立计算 (R3)、(R5) 并比较四个参数；没有依赖作者的对称性反演公式来读取 Schur 补。

| \(e^K\) | 构型数 | 独立闭式与枚举共同给出的 \(\kappa\) |
|---|---:|---|
| \(1\) | 32 | \(0\) |
| \(3/2\) | 32 | \(27000000/5340429913\) |
| \(2\) | 32 | \(46656/2837275\) |
| \(3\) | 32 | \(442368/46630675\) |

一般闭式随后已由作者加入其检查器，与原始枚举继续互相校验。本次没有新增重复的枚举脚本；已有 [boundary_markov.json](../check/boundary_markov.json) 保存精确检查报告。

## 3. 完整三色边界场的联合 CLT

### 3.1 固定测试联合矩

对单位面积环面上的 \(N=q^2\) 个独立单元，设单元向量为

\[
Z_i=(L_i,R_i,B_{i1},B_{i2},B_{i3}).
\]

它中心化且有界。任何有限组固定光滑测试所产生的线性组合，都形如

\[
N^{-1/2}\sum_i u_i\cdot Z_i,
\qquad \sup_i|u_i|<\infty.
\]

独立性给出阶数 \(k\) 的联合 cumulant 上界 \(O(N^{1-k/2})\)；\(k=2\) 时的矩阵 Riemann 和收敛，\(k\ge3\) 时趋零。由有界中心变量的指数矩界，固定测试还具有统一指数可积性。因此，五分量的固定测试 law 与所有混合矩确实共同收敛到协方差矩阵乘以 \(\int fg\) 的高斯白噪声。这里没有从二阶矩收敛直接跳到全矩结论。

### 3.2 分布值 law 的紧性

对每个分量、每个 Fourier 模式，中心化及单元独立性使其二阶矩等于一个统一有界常数。因而对 \(s>1\)，选 \(1<s_0<s\)，有

\[
\sup_q\mathbb E\|X_q\|_{H^{-s_0}}^2<\infty,
\]

另四个分量相同。紧嵌入 \(H^{-s_0}(\mathbb T^2)\hookrightarrow H^{-s}(\mathbb T^2)\) 给乘积空间紧性；光滑测试是 law 的分离族，固定测试极限唯一，故整个五分量 law 收敛。作者稿的 Hilbert 指数方向正确。

预极限保留三个颜色是关键：对每个固定网格，已知的不同原子位置与各颜色权重能恢复全部 \(B_{ij}\)。因此作者没有先通过删除颜色或只保留单个平均量来制造条件信息损失。

### 3.3 条件化的是整个极限边界场

令

\[
\widetilde X(f)=X(f)-\frac{c}{1+2r}\sum_{j=1}^3B_j(f),
\quad
\widetilde Y(g)=Y(g)-\frac{c}{1+2r}\sum_{j=1}^3B_j(g).
\]

直接算得，对所有颜色及全部光滑测试，\(\widetilde X,\widetilde Y\) 都与 \(B\) 正交。联合 Gaussian 性使两残差组成的高斯族与**整个**边界 sigma 代数独立，而不只是与三个指定 probes 独立。因此

\[
\operatorname{Cov}(X(f),Y(g)\mid B)
=\operatorname{Cov}(\widetilde X(f),\widetilde Y(g))
=\kappa\int fg.
\tag{R9}
\]

取 \(f=g\ne0\) 即严格正。给定所有极限三色边界信息后仍然存在 Schur 缺陷，论证没有遗漏额外可见边界模态。

作者定义的非线性边界变量 \(H_q\) 也可纳入同一个有界单元 CLT。其极限满足

\[
\operatorname{Cov}(H(f),B_j(g))=0,\qquad
\operatorname{Cov}(H(f),H(g))=\kappa\int fg.
\]

所以 \(H\) 是与可见 \(B\) 独立的额外高斯信息；每个 \(H_q\) 对完整微观边界可测与这个极限独立性并不矛盾。这正是本例所定位的条件化不连续。

## 4. 固定 cylinder 判据与缺陷恒等式

作者稿 (CA) 中先固定 \(j\) 再令 mesh 趋零的顺序足够，并且不可改为任意 mesh 依赖 decoder。令

\[
e_j=\limsup_a\|M_a-P_j(\Psi_a)\|_2\longrightarrow0.
\]

固定多项式的全矩收敛给

\[
\|P_j(\Psi)-P_k(\Psi)\|_2\le e_j+e_k.
\]

故 \(P_j(\Psi)\) 有对极限边界可测的 \(L^2\) 极限。再对任何固定多项式 \(Q\)，利用

\[
\mathbb E[M_aQ(\Psi_a)]=\mathbb E[X_aQ(\Psi_a)],
\]

以及固定 \(Q\) 的统一二阶矩，先取 mesh 极限，再令 \(j\to\infty\)，识别该极限为 \(m=\mathbb E[X\mid\Psi]\)。Gaussian cylinder 多项式的稠密性使识别完整，而非只在有限线性张成中成立。\(\|M_a\|_2\) 的极限同样由上述逼近与固定多项式范数收敛得到。

假设预极限已验证 \(\mathbb E M_a^2=\mathbb E X_aY_a\)，则对每个固定 cylinder 都有

\[
\lim_a\|M_a-P(\Psi_a)\|_2^2
=\underbrace{\mathbb E[XY]-\mathbb E[m^2]}_{\delta}
 +\|m-P(\Psi)\|_2^2.
\tag{R10}
\]

因此 \(\delta\ge0\)，而固定 polynomial cylinders 的误差下确界正是 \(\delta\)。这核实作者稿 (4.3)–(4.4) 的全部量词。对镜像 probes，Gaussian 条件协方差是确定数，故 (CA) 确实使它为零。

对真实无限自由态，作者没有直接假定无限半空间的全部条件期望继承有限盒恒等式；其实际接口引用 [boundary-prediction.md](boundary-prediction.md) 中先把误差写成有限组 Schwinger 矩、再固定 mesh 取外盒极限的办法。这个限定消除了潜在的尾信息交换问题。

## 5. 连续 Gaussian 比较与 Riesz 附例

### 5.1 trace Schur 正性

作者稿的 \(\nu=1-\Delta\in(0,1/2)\) 及概率谱

\[
\mu_\nu(dq)=
\frac{2\sqrt\pi}{\Gamma(\nu)\Gamma(1/2-\nu)}
(q^2-1)^{-\nu-1/2}\,dq,\qquad q>1,
\]

具有单位总质量；在 \(q=1\) 与无穷远均可积，且非退化。故两个正法向距离下的指数函数严格同向单调，得到严格正协方差。给法向非负、非零且与平面有正距离的光滑包积分，再乘以非零切向测试的 \(|\widehat g|^2\)，严格性保持。端点 \(\Delta=1/2\) 的单一指数谱需要分开，作者稿确已分开。

### 5.2 germ-Markov 必要方向的原文

本次另亲读 Kallianpur–Mandrekar 的 [官方 PDF](https://aif.centre-mersenne.org/item/10.5802/aif.509.pdf)：印刷页 145–146 的闭集邻域交与 Markov 定义 (2.2)–(2.3)，以及印刷页 149–150 的 Lemma 4 和证明。该引理确实是“对所有开集的该 Markov 性推出 RKHS 中不相交分布支撑的正交性”的必要方向；它出现在第 3 节 dual process 定义之前，不需补用主定理的 dual-process 假设。

对 \(\gamma=3/2-\Delta\in(1/2,1)\)，作者稿的 RKHS Fourier 权重 \(|k|^{2\gamma}/c_\Delta\) 正确。\(C_c^\infty\) 函数在该权重下范数有限，属于相应谱定义的 RKHS。Parseval 将差分双积分转为 \(2d_\gamma|k|^{2\gamma}\)，因此 (5.5) 的系数 \(1/(2c_\Delta d_\gamma)\) 正确。对于非负且支撑不交的两个非零函数，交叉积分恰给 (5.6) 的严格负数，违反上述必要局部性。

本次来源核查只把这个已读必要方向作为审查输入；没有引用未读的逆谱完整分类，也没有将 sharp trace 与边界 germ 等同。

### 5.3 Riesz 原子附例

二维 Riesz 场的局部谱正则性允许 \(s>\Delta\)，而原子 \(\delta_0\in H^{-s}_{\rm loc}\) 要求 \(s>1\)。作者选择后者，故

\[
B_n=B+\varepsilon_nZ\delta_0\longrightarrow B
\]

在每个所述局部 Hilbert 半范数下强均方收敛正确。

对 \(\rho_r=r^{-2}\rho(\cdot/r)\)，缩放确实给

\[
\mathbb E|r^2B(\rho_r)|^2=C_\rho r^{4-2\Delta}.
\]

二进尺度的 Chebyshev 概率可和，因此原子提取极限几乎处处恢复 \(\varepsilon_nZ\)。固定 \(n\) 时，给定 \(B_n\) 就知道 \(Z\)，且独立的 \(U,V\) 不受条件化影响，所以预极限条件独立；极限 \(B\) 与 \(Z\) 独立，留下条件协方差 \(1\)。所有固定 probes 始终 Gaussian，故 law 与全矩收敛也成立。正确 Riesz trace 的 law 本身不能修复这个闭性问题。

## 6. 范围审查与冻结结论

作者稿没有把任何一般图反例说成实际临界模型的反例：

- \(K_{2,3}\) 阵列是固定耦合、独立且有界度的微单元，不是固定 \(\mathbb Z^3\) 最近邻图；左右变量距边界一个图边，未保留正的宏观法向间隔，边界极限为白噪声。
- 保留 Riesz trace 的原子附例没有相应最近邻 Ising Hamiltonian 的来源，只排除依据 trace law 的一般闭性推理。
- 正关联、条件均值单调与单个微观自旋的统一有界影响均不足以提供宏观边界 cylinder 的一致 \(L^2\) 逼近。作者没有由此断言正宏观距离的真实三维模型同样失败。
- 实际模型的 (CA)，以及较弱的、误差严格小于 Gaussian Schur 缺陷的 (BP)，仍是待证估计。所有非高斯排除结论保留这个前提。

本次独立复核确认：有限图反例、全部三色场的分布值与全矩极限、严格 Schur 缺陷、固定 cylinder 判据、原子信息损失附例，以及已引用的 germ-Markov 必要方向均无发现的数学缺口。可与作者稿及其精确检查一并冻结。
