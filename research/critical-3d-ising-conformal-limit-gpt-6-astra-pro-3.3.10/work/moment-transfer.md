# 从一个非负测试的二阶界传递全部 Schwartz 矩

日期：2026-10-09。状态：下述传递定理已证，适用于题面原临界自由态；没有证明其唯一待输入的二阶界。全程可限制在任意给定网格集合，特别是任意子列，不要求先有场极限、纯幂归一化或新的临界衰减估计。

## 1. 定理与可直接采用的常数

令 $\mu_c=\mu_{\beta_c}^{\mathrm f}$ 为题面指定的零场、最近邻铁磁 Ising 临界自由态。它具有格点平移不变性和自旋反演对称性。取任意 $\mathcal A\subset(0,1]$，对每个 $a\in\mathcal A$ 取任意有限实数 $b_a$，定义

$$
\Psi_a(f)=b_a\sum_{x\in\mathbb Z^3}\sigma_x f(ax).
\tag{M1}
$$

设仅有一个固定 $f_0\in\mathcal S(\mathbb R^3)$ 满足

$$
f_0\ge0,\qquad f_0\ge1\text{ on }[-2,2]^3,
\qquad
M:=\sup_{a\in\mathcal A}\mathbb E_c[\Psi_a(f_0)^2]<\infty.
\tag{M2}
$$

对实或复 Schwartz 函数，记

$$
\mathcal W(f)=\sum_{z\in\mathbb Z^3}
\sup_{y\in z+[0,1)^3}|f(y)|<\infty.
\tag{M3}
$$

则对每个 $n\ge1$，在同一个网格集合上有

$$
\boxed{
\sup_{a\in\mathcal A}\mathbb E_c|\Psi_a(f)|^{2n}
\le(2n-1)!!\,M^n\mathcal W(f)^{2n}.}
\tag{M4}
$$

更一般，对任意固定复 Schwartz $f_1,\ldots,f_{2n}$，

$$
\boxed{
\sup_{a\in\mathcal A}
\left|\mathbb E_c\prod_{r=1}^{2n}\Psi_a(f_r)\right|
\le(2n-1)!!\,M^n\prod_{r=1}^{2n}\mathcal W(f_r).}
\tag{M5}
$$

奇数个线性场的混合矩由自旋反演精确为零。任意固定场多项式所需的绝对矩也由 (M4) 与 Hölder 统一控制。测试支集可以任意重叠；共轭测试同样允许。

对任意 $N>3$，$\mathcal W(f)\le C_N\sup_y(1+|y|)^N|f(y)|$，因此这还是由一个明确连续 Schwartz 半范数控制的估计；对具有共同该半范数界的测试族可统一使用。$\mathcal A$ 可以是全部充分小网格，也可以只是一列任意 $a_k\downarrow0$。本定理不把子列上的输入外推到其他网格。

## 2. 精确格点平移覆盖宏观盒

令 $Q_z=z+[0,1)^3$，逐坐标取整数

$$
m_{a,z}=\lfloor z/a\rfloor\in\mathbb Z^3.
$$

因为 $a\le1$，若 $ax\in Q_z$，则

$$
ax-a m_{a,z}\in[0,1+a)^3\subset[-2,2]^3.
\tag{M6}
$$

所以 $f_0(ax-a m_{a,z})\ge1$。关键是 $m_{a,z}$ 是整数：格点平移不变性直接保证

$$
\left\|b_a\sum_x\sigma_x f_0(ax-a m_{a,z})\right\|_2
=\|\Psi_a(f_0)\|_2\le\sqrt M.
\tag{M7}
$$

这里没有假定对任意连续平移后的测试已有一致界，也没有用非格点平移逼近。

令 $c_z(f)=\sup_{Q_z}|f|$，并记一个盒内的部分和

$$
Y_{a,z}(f)=b_a\sum_{ax\in Q_z}\sigma_x f(ax).
$$

铁磁零场二点函数 $G(x-y)\ge0$。即使 $f$ 是复值，展开 $\mathbb E|Y_{a,z}|^2$ 后逐项取绝对值仍给

$$
\begin{aligned}
\|Y_{a,z}(f)\|_2^2
&\le |b_a|^2c_z(f)^2\sum_{ax,ay\in Q_z}G(x-y)\\
&\le c_z(f)^2\left\|b_a\sum_x\sigma_x f_0(ax-a m_{a,z})\right\|_2^2
\le M c_z(f)^2.
\end{aligned}
\tag{M8}
$$

因此 Minkowski 不等式和 $\sum_zc_z(f)<\infty$ 给

$$
\|\Psi_a(f)\|_2\le\sqrt M\,\mathcal W(f).
\tag{M9}
$$

注意这里用的是协方差正性与 $L^2$ 三角不等式；没有错误地断言 $|\sum\sigma_xf_x|\le\sum\sigma_x|f_x|$。

这个证明实际适用于任意具有有限 $\mathcal W(f)$ 的逐点函数。因此辅助权重 $|f|$ 完全可用，尽管 $|f|$ 在零点处未必光滑，未必本身属于 Schwartz 类。原题的测试类没有因此被改写。

## 3. 任意有限图上的高阶配对上界：自足证明

本节给出所需经典 Ising 配对不等式的短 random-current 证明，确保不从四维 triviality 结论借入三维命题。[S1] 也明确记录了该上界。

在任意有限图、有限铁磁耦合 $K_e\ge0$、零外场下，令整数电流 $n=(n_e)_{e\in E}$ 的权重和源集合为

$$
w(n)=\prod_e\frac{K_e^{n_e}}{n_e!},\qquad
\partial n=\{x:\sum_{e\ni x}n_e\text{ 为奇数}\},\qquad
Z_A=\sum_{\partial n=A}w(n).
$$

逐边展开指数再求和每个自旋，得到

$$
\left\langle\prod_{r=1}^{m}\sigma_{x_r}\right\rangle
=Z_A/Z_\varnothing,
\tag{M10}
$$

其中 $A$ 是标签列表 $(x_1,\ldots,x_m)$ 中出现奇数次的顶点集合。于是每个偶自旋积的期望非负，重复位置自动包含在内。

先取不同顶点 $u,v$。固定联合多重图 $N=n_1+n_2$，把每条边的 $N_e$ 个副本加标签。将它们染成两色而得到 $n_1,n_2$；相同 $N$ 下的每种染色权重都是 $w(N)$，染色数中的二项式系数恰好恢复 $w(n_1)w(n_2)$。当 $u,v$ 在联合图中连通时，选一条只依赖 $N$ 的确定路径，并逐边选一个固定标签副本，交换这些副本的颜色。该操作保持 $N$，是一个对合，且把两色的源集合分别同时异或 $\{u,v\}$。因此

$$
\begin{aligned}
&\sum_{\partial n_1=A,\ \partial n_2=\varnothing}
w(n_1)w(n_2)\mathbf1_{\{u\leftrightarrow v\text{ in }n_1+n_2\}}\\
&\qquad=Z_{A\triangle\{u,v\}}Z_{\{u,v\}}.
\end{aligned}
\tag{M11}
$$

右侧不再需要连通指示函数，因为源集合恰为 $\{u,v\}$ 的第二色电流必将 $u,v$ 连通：每个连通分量所含奇度顶点数为偶数。这个论证是实际使用的 switching 恒等式的完整有限组合证明。

现在设 $m=2n$。若 $x_1=x_j$ 对某个 $j>1$，则下式右侧该项因 $G(x_1,x_j)=1$ 且 $\sigma_{x_1}^2=1$ 已等于左侧，其他项非负。否则 $x_1$ 是源集合 $A$ 的一个顶点。在任何联合电流 $(A,\varnothing)$ 中，其分量至少还含一个 $A$ 中的顶点，因而

$$
1\le\sum_{j=2}^{2n}
\mathbf1_{\{x_1\leftrightarrow x_j\text{ in }n_1+n_2\}}.
$$

使用 (M11) 并除以 $Z_\varnothing^2$，得到递归

$$
\left\langle\prod_{r=1}^{2n}\sigma_{x_r}\right\rangle
\le\sum_{j=2}^{2n}G(x_1,x_j)
\left\langle\prod_{r\ne1,j}\sigma_{x_r}\right\rangle.
\tag{M12}
$$

即使其他标签重复，该证明也不变：源集合只记录奇偶性，删去两个标签正好异或相应两个不同顶点。归纳即得

$$
0\le\left\langle\prod_{r=1}^{2n}\sigma_{x_r}\right\rangle
\le\sum_{\pi\in\mathfrak P_{2n}}
\prod_{\{i,j\}\in\pi}G(x_i,x_j),
\tag{M13}
$$

其中 $\mathfrak P_{2n}$ 为 $2n$ 个标签的全部配对，个数是 $(2n-1)!!$。证明适用于任意图维数、任意非负耦合，并允许全部重合位置。先固定有限标签再取自由外盒极限，将 (M13) 传到本题的无限临界自由态，不需要交换网格极限。

## 4. 高阶、符号和无限求和

先截断到有限格点集合，并写 $Z=\Psi_a(f)$。将 $Z^n\overline Z^{\,n}$ 展开，利用 (M13) 左端的非负性逐项取绝对值，得到

$$
\mathbb E|Z|^{2n}
\le\mathbb E\left(b_a\sum_x\sigma_x|f(ax)|\right)^{2n}.
\tag{M14}
$$

对右侧使用 (M13)。每个配对中的各对指标可独立求和，所以

$$
\mathbb E|\Psi_a(f)|^{2n}
\le(2n-1)!!
\left[\mathbb E\left(b_a\sum_x\sigma_x|f(ax)|\right)^2\right]^n.
\tag{M15}
$$

这是复值函数也保持同一个 $(2n-1)!!$ 常数的原因，不需要额外的实虚部分割损失。代入 (M9) 对 $|f|$ 的版本即得 (M4)。对不同 $f_r$，逐项绝对值与配对给交叉项 $\mathbb E[\Psi_a(|f_i|)\Psi_a(|f_j|)]$，再用 Cauchy–Schwarz 和 (M9) 得 (M5)。

无限求和没有隐藏的极限问题。对每个固定 $a$，每个宏观单位盒中至多有 $(1+a^{-1})^3$ 个格点，故

$$
\sum_x|f(ax)|\le(1+a^{-1})^3\mathcal W(f)<\infty.
$$

因此自旋和在全部配置上一致绝对收敛；有限截断收敛可在每个固定 $a$ 的所有固定矩中使用支配收敛。各次展开也由 $|b_a|^{2n}(\sum_x|f(ax)|)^{2n}<\infty$ 控制。先完成这个固定 $a$ 的操作，再取 $\sup_{a\in\mathcal A}$。无需假设这些逐配置上界在 $a\downarrow0$ 时本身有界。

作为同一估计的直接推论，对实 $f$ 与任意实 $t$，奇矩为零和 (M4) 给

$$
\mathbb E_c e^{t\Psi_a(f)}
\le\exp\!\left(\frac{t^2M\mathcal W(f)^2}{2}\right).
\tag{M16}
$$

这是矩/指数矩上界，不是 Gaussian law 的结论，更没有证明一阶或二阶矩在网格趋零时收敛。

## 5. 对本批接口的改进与范围

### 任意非负非零测试的精确推广

中心、平台高度和宏观尺度不必预先固定。若 $f_0\in\mathcal S$ 非负且不恒为零，连续性给出固定 $z_0\in\mathbb R^3$、$r>0$、$\kappa>0$，使

$$
f_0\ge\kappa\quad\text{on }z_0+[-2r,2r]^3.
\tag{M17}
$$

特别地，任意非负非零 $C_c^\infty$ 测试均满足此条件。保留原来的每一个网格值和 $b_a$，只在 $a\le r$ 的渐近区间改用宏观盒 $Q_z^{(r)}=rz+[0,r)^3$，并取

$$
m_{a,z}=\left\lfloor\frac{rz-z_0}{a}\right\rfloor.
$$

若 $ax\in Q_z^{(r)}$，便有 $ax-a m_{a,z}\in z_0+[0,r+a)^3\subset z_0+[-2r,2r]^3$。因此完全相同的格点平移覆盖证明给

$$
\boxed{
\mathbb E_c|\Psi_a(f)|^{2n}
\le(2n-1)!!\left(\frac M{\kappa^2}\right)^n
\mathcal W_r(f)^{2n},\qquad
\mathcal W_r(f)=\sum_z\sup_{Q_z^{(r)}}|f|,
\quad a\in\mathcal A,\ a\le r.}
\tag{M18}
$$

混合矩版本将 $\mathcal W_r(f)^{2n}$ 替为 $\prod_j\mathcal W_r(f_j)$。$M$ 仍是原测试 $f_0$ 在原网格集合上的二阶上界，没有改变归一化，也没有将 $a$ 重标为 $a/r$。对任意 $a_k\downarrow0$，条件 $a_k\le r$ 只去掉有限个初始项；对全网格陈述，则取相同网格集合中的充分小部分。这不对未被该 bump 采样的较大网格作额外结论。

### 对星形插入的接口

本定理允许把星形混合插入定理中“全部固定自旋矩一致有界”的独立输入，替换为 (M2) 的**单个非负测试的二阶界**。原始有限性条件也自动给出 $|b_a|\le C\sqrt M\,a^{3/2}$：只保留 (M2) 中 $[-2,2]^3$ 内的对角项，便有 $M\ge c|b_a|^2a^{-3}$。所以高阶接触预算中 $|b_a|\le1$ 在足够小网格上自动满足。

该结论可与另稿从 (M2) 和实际红外界推出的 bubble 预算结合；这里没有重新证明或预先采用那条新估计。对于纯幂 $b_a=c_\Phi a^{3-\Delta_\sigma}$，传递本身不使用 $\Delta_\sigma$ 的范围；其范围只在后续接触或 bubble 衰减中使用。任意子列版本保留原子列，不产生全网格唯一性或非零性。

没有新增枚举检验：关键内容是有限图路径重染证明、精确整数平移覆盖和固定网格的绝对收敛。三份先前主稿没有被本分支修改。

## 来源

[S1] M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and φ4 models*, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4)。本次独立打开 unversioned PDF，封面版本为 v4，2021-06-17；读取 Eq. (1.7) 的 Wick 配对定义及 §6.3 Eq. (6.44) 的配对上界。本文只采用其基本 Ising 不等式的来源定位，并在第 3 节自行证明所需的任意有限图版本；不使用该文的四维 triviality、改进树图界或任何四维衰减结论。
