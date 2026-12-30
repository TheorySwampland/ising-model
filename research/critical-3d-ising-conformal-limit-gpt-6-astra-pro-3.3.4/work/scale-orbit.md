# 实际块方差规范的尺度轨道

> 第六批接续（2026-10-07）：[rotation-audit.md](rotation-audit.md) 已核准每个实际方差规范极限的连续欧氏不变性和分离点实解析性。本稿带基点尺度 cocycle、接触变换、唯一性与纯幂幅度的区别仍原样保留；连续旋转本身没有将该尺度轨道变为单一固定点。

**第五批接续，2026-10-07。** [tangent-constraint.md](tangent-constraint.md) §5 把全部无接触、无白噪声极限、全尺度分离块正相关和统一严格倍尺度增长证明为等价条件，尚未证明这些条件。§6 在明确的全协方差唯一性前提下，经正核与 Duminil-Copin–Panis 指数定理，把条件范围进一步收紧为 \(h\in[9/4,5/2]\)、\(\Delta\in[1/2,3/4]\)。以下单个协方差不动点的不同量词和慢变化幅度障碍继续保留；见 [独立复核](review-tangent-constraint.md)。

日期：2026-10-07。状态：已完成解析证明与 [独立复核](review-scale-orbit.md)。本文接续 [variance-field.md](variance-field.md) 和 [当前状态](../output/status.md)，只在本单元写新记录，不修改其他 unit。

**主要结论。** 已构造的场紧性可提升为一个精确的尺度轨道定理。若 `Ψ_{L_j}` 有一个场分布极限 `P`，则所有固定 `t>0` 的实际规范比值 `Γ_{floor(tL_j)}/Γ_{L_j}` 已由同一个 `P` 确定，并局部一致收敛；无需再为各个比例抽子序列。所有场极限组成紧集，其上有连续的归一化伸缩群作用，规范比值满足带基点的乘法 cocycle。只有在另有协方差唯一性或相应不变性时，才得到齐次协方差与一个固定指数；即便全序列正规变化成立，纯幂的有限正幅度仍是额外条件。

同仓库 3.3.2 的 [fourth-moment-variance-reconstruction.md §6](https://github.com/TheorySwampland/ising-model/blob/9a6f54e80dde7256554c160575daefc5797b2065/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-moment-variance-reconstruction.md) 已说明平滑参考规范下“全规范场收敛推出正规变化、但不推出幅度收敛”的条件机制。该文已完整只读，blob 为 `f3d4960550d39e14c59c6864d57cd9a33fd62dad`；这里不主张该区别的新颖性，也不把其未证收敛假设当成输入。本记录独立处理实际尖箱规范、整个极限集合及其连续尺度作用。

## 1. 设定与三个精确格点估计

先在固定的平移不变零均值自旋态中工作，假设 `G(x,y)=G(y−x)≥0`。维数暂记 `d`；场紧性及高矩输入用于题面的 `d=3` 铁磁自由态。所有尺度在**同一无限态**中计算。

\[
 Q_L=\{0,\ldots,L-1\}^d,\quad
 S_L=\sum_{x\in Q_L}\sigma_x,\quad
 \Gamma_L=\|S_L\|_2,\quad
 \Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_xf(x/L).
\]

记 `χ_L=Σ_{|z|∞≤L}G(z)`。平移不变性给精确重叠公式

\[
 \Gamma_L^2=\sum_{z\in\mathbb Z^d}G(z)
                   \prod_{i=1}^d(L-|z_i|)_+.
 \tag{1.1}
\]

### 1.1 重叠与平铺

若整数 `N≥M≥1`，逐项有

\[
 (N-a)_+\ge\frac NM(M-a)_+\quad(a\ge0),
\]

因而

\[
 \frac{\Gamma_N}{\Gamma_M}\ge(N/M)^{d/2}.
 \tag{1.2}
\]

另一方面，整数倍平铺和 `L²` 三角不等式给

\[
 \Gamma_{mM}\le m^d\Gamma_M,
 \qquad
 \Gamma_N\le\lceil N/M\rceil^d\Gamma_M.
 \tag{1.3}
\]

第二式先用箱包含与 `G≥0`，再用第一式。这里没有推出任意两个箱平均方差的全序单调性。

### 1.2 每个端点的相关质量

由 (1.1)，

\[
 \Gamma_{2N}^2\ge N^d\chi_N,
 \qquad
 \Gamma_{2N}^2\le4^d\Gamma_N^2.
\]

因此

\[
 4^{-d}N^d\chi_N\le\Gamma_N^2\le N^d\chi_N.
 \tag{1.4}
\]

并且，对任意 `x∈Q_N`，

\[
 h_N(x):=\sum_{y\in Q_N}G(y-x)
 \le\chi_N\le4^d\Gamma_N^2/N^d.
 \tag{1.5}
\]

这是 [contact-normalization.md](contact-normalization.md) 中端点质量估计的同一无指数机制；本处重新给出推导以保留常数。

### 1.3 薄壳与舍入误差

对 `N≥M`，从 `Q_N²` 中删去 `Q_M²`，得到

\[
 \begin{aligned}
 0\le\Gamma_N^2-\Gamma_M^2
 &\le2\,|Q_N\setminus Q_M|\max_{x\in Q_N}h_N(x)\\
 &\le2\,4^d\left[1-(M/N)^d\right]\Gamma_N^2.
 \end{aligned}
 \tag{1.6}
\]

特别地，`N/M→1` 蕴涵 `Γ_N/Γ_M→1`，且此结论一致于大起点。固定 `0<a<b<∞`，由 (1.2)–(1.3) 控制比例，再用 (1.6)，有

\[
 \left|\frac{\Gamma_{\lfloor tL\rfloor}}{\Gamma_L}
       -\frac{\Gamma_{\lfloor sL\rfloor}}{\Gamma_L}\right|
 \le C_{a,b}\bigl(|t-s|+L^{-1}\bigr),
 \quad s,t\in[a,b],
 \tag{1.7}
\]

只需 `L` 足够大使下标均正。证明中先对规范比值的平方使用 (1.6)，再除以在 `[a,b]` 上有正下界的两个比值之和。(1.7) 给渐近局部 Lipschitz 性，远强于只能在有理比例上逐项抽取的有界性。

## 2. 尖箱评价可以由场极限恢复

写 `q_t=1_{[0,t)^d}`。它不是 Schwartz 测试函数；此处不能把场分布收敛直接用于 `q_t`。

### 2.1 边界近似引理

固定 `0<a<b<∞`。对每个 `t∈[a,b]`，取平滑近似 `q_{t,ε}∈C_c^∞`，满足 `0≤q_{t,ε}≤1`，且只在距尖箱边界至多 `ε` 的区域内与 `q_t` 不同。可取非负紧支撑 mollifier 的卷积，且所有支持包含于一个固定有界箱。

有常数 `C_{a,b}`，对 `0<ε<ε₀` 和充分大的整数 `L`，

\[
 \mathbb E\left|
  \Gamma_L^{-1}\sum_x\sigma_x
        [q_t(x/L)-q_{t,\varepsilon}(x/L)]
 \right|^2
 \le C_{a,b}(\varepsilon+L^{-1}).
 \tag{2.1}
\]

**证明。** 差的系数绝对值至多一，非零格点集合 `A` 满足
`|A|≤C_b(εL^d+L^{d−1})`。将它包含于某个平移的 `Q_N`，其中 `N≤C_bL`。正协方差、(1.5) 以及 (1.3) 给

\[
 \Gamma_L^{-2}\operatorname{Var}\Big(\sum_{x\in A}\sigma_x\Big)
 \le\frac{|A|\,4^d\Gamma_N^2}{N^d\Gamma_L^2}
 \le C_b|A|/L^d.
\]

对有符号差系数先取绝对值即可。∎

### 2.2 每个子序列极限的规范箱变量

设 `Ψ_{L_j}⇒X`，其律记为 `P`，采用 [variance-field.md](variance-field.md) 的 `H^{-6}` 场分布收敛。全部平滑混合矩沿同一子序列收敛。(2.1) 先对两个平滑近似取差、再令 `j→∞`，说明 `X(q_{t,ε})` 在 `ε↓0` 时是 `L²(P)` Cauchy 族。定义

\[
 X(q_t):=L^2(P)\!\!\lim_{\varepsilon\downarrow0}X(q_{t,\varepsilon}).
 \tag{2.2}
\]

同一估计说明它与所选平滑近似无关。这是由该极限律的协方差控制得到的典型箱评价，不是声称任意 tempered distribution 都能作用于指标函数。

平滑近似的二阶矩收敛与 (2.1) 给

\[
 \frac{\Gamma_{\lceil tL_j\rceil}^2}{\Gamma_{L_j}^2}
 =\mathbb E\left|\Gamma_{L_j}^{-1}
                   \sum_x\sigma_x q_t(x/L_j)\right|^2
 \longrightarrow\mathbb E_PX(q_t)^2.
 \tag{2.3}
\]

这里 `ceil(tL)` 而非 `floor(tL)` 来自半开箱的准确格点计数。两下标之差至多一，(1.6) 消除该舍入差。定义

\[
 r_P(t):=\bigl(\mathbb E_PX(q_t)^2\bigr)^{1/2}>0.
 \tag{2.4}
\]

正下界由 (1.2)–(1.3) 的固定比例比较传递而来，并且 `r_P(1)=1`。因此

\[
 \boxed{\quad
 \frac{\Gamma_{\lfloor tL_j\rfloor}}{\Gamma_{L_j}}
 \longrightarrow r_P(t)
 \quad\text{局部一致于 }t\in(0,\infty).
 \quad}
 \tag{2.5}
\]

局部一致性由逐点收敛和共同的 (1.7) 得到：在紧比例区间先取一个有限细网格，再控制网格间差。`r_P` 局部 Lipschitz。**这一步没有第二次抽取比例子序列。**

## 3. 极限集合上的连续伸缩作用

令 `E=H^{-6}`，使用原稿明确的谐振子 Hilbert 标度。设 `K` 为所有 `L→∞` 的场律极限，即

\[
 K=\bigcap_{N\ge1}\overline{\{\operatorname{Law}(\Psi_L):L\ge N\}}
 \subset\mathcal P(E).
\]

原稿的统一紧性说明 `K` 非空紧。这里概率律空间采用弱收敛拓扑；`E` 是可分 Hilbert 空间。

### 3.1 未归一化的伸缩

对 `t>0` 定义

\[
 (D_tu)(f)=u(f(\cdot/t)).
 \tag{3.1}
\]

则 `D_sD_t=D_{st}`。这些映射在 `E` 上有界，并在紧比例区间具有共同算子范数界。一个直接验证如下：展开 `H^6(f(·/t))` 只出现总阶至多十二的 `x^α∂^βf`；升降算子作用于 Hermite 展开，给
`||x^α∂^βf||₂≤C||H^6f||₂`。伸缩的坐标、导数和 Jacobian 因子在紧比例区间有界，故 `||H^6(f(·/t))||₂≤C||H^6f||₂`。对偶即得所需界。有限 Hermite 展开在 `E` 稠密，其伸缩连续，再由共同算子界得到 `(t,u)↦D_tu` 的联合连续性。

### 3.2 精确的多尺度极限

令 `N= floor(tL)`。原格点上有恒等式

\[
 \Psi_N=\frac{\Gamma_L}{\Gamma_N}D_{N/L}\Psi_L.
 \tag{3.2}
\]

因此，若 `Ψ_{L_j}⇒X` 且其律为 `P`，对每个固定有限比例族 `t₁,…,t_m>0`，

\[
 \boxed{
  (\Psi_{\lfloor t_iL_j\rfloor})_{i=1}^m
  \ \Rightarrow\
  \bigl(r_P(t_i)^{-1}D_{t_i}X\bigr)_{i=1}^m.
 }
 \tag{3.3}
\]

所有尺度共享同一个随机场 `X`，不是独立复制。不同尺度和不同实 Schwartz 测试的任意固定混合矩也沿同一子序列收敛：有限比例族的规范比值离零且有界，而经伸缩的测试函数仍是固定 Schwartz 函数；其高矩由共同指数矩估计控制。比例舍入导致的变动测试函数可先用 Schwartz 连续性与相同高矩界去掉。

定义

\[
 R_tP=\operatorname{Law}\bigl(r_P(t)^{-1}D_tX\bigr).
 \tag{3.4}
\]

由 (3.3)，`R_tP∈K`。

### 3.3 Cocycle 与群律

箱变量的 `L²` 近似与伸缩相容：`(D_tX)(q_s)=X(q_{st})`。于是

\[
 \boxed{
 r_P(st)=r_P(t)\,r_{R_tP}(s),\qquad
 R_s(R_tP)=R_{st}P.
 }
 \tag{3.5}
\]

特别地 `R_1P=P`、`R_{1/t}` 是 `R_t` 的逆。等式 (3.5) 一般**不能**去掉基点变化而写成 `r_P(st)=r_P(s)r_P(t)`。

这些作用连续。具体地，若 `P_n→P` 于 `K`，所有固定平滑评价的矩由继承的共同高矩界收敛；(2.1) 对所有 `P_n` 共同成立，所以先固定平滑近似、再去掉边界，得到 `r_{P_n}(t)→r_P(t)`。共同的局部 Lipschitz 性给 `(P,t)↦r_P(t)` 连续。结合 `D_t` 的联合连续性，得到 `(P,t)↦R_tP` 连续。

**轨道定理。** `K` 是携带连续正数伸缩群作用 `R_t` 的非空紧空间；`r_P(t)` 是其连续正乘法 cocycle。每一条轨道都是原格点场在同一基准子序列上的全部固定比例尺度极限。

紧空间上的群作用不必有不动点。第 6 节给实际平移不变 Gaussian 格点场的周期轨道例子；该例不声称是 Ising 模型。

## 4. 实际临界输入及其量词

本节使用一个已直接核对的一级来源：Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，§5，Theorem 5.6 和 Corollary 5.8。前者适用于 `d>2` 的最近邻铁磁模型和 `β≤β_c`，给滑动尺度红外界；后者在临界相关长度无穷时给二点下界。本文只使用这些辅助结果，不使用其四维 Gaussian 主定理。在题面 `d=3, β=β_c, J=1`，常数吸收固定 `β_c` 后，所需输入为

\[
 \frac{\chi_N}{\chi_M}\le C(N/M)^2\quad(N\ge M\ge1),
 \qquad cL\le\chi_L\le CL^2.
 \tag{4.1}
\]

第二式的下界可直接将 Corollary 5.8 的 `G(x)≥c|x|_∞^{-2}` 对壳层求和；上界由 Theorem 5.6 取小尺度一得到。结合完全初等的 (1.4)，

\[
 cL^4\le\Gamma_L^2\le CL^5,
 \qquad
 \frac{\Gamma_N}{\Gamma_M}\le C(N/M)^{5/2}.
 \tag{4.2}
\]

因此每个轨道规范都满足

\[
 t^{3/2}\le r_P(t)\le Ct^{5/2},\qquad t\ge1,
 \tag{4.3}
\]

其中上界常数与 `P,t` 无关。一般的平铺还给整数 `m` 上的 `r_P(m)≤m³`。

不能从绝对下界 `Γ_L≥cL²` 推出每个极限轨道的相对下界 `r_P(t)≥ct²`。分子和分母的绝对界方向不同；分母可能携带随基准尺度变化的更大幅度。第 7.3 节给保留全部显示标量增长界的明确障碍。

## 5. 何时才会出现固定指数

### 5.1 单个不动点与协方差齐次性

若 `P∈K` 对所有 `t>0` 满足 `R_tP=P`，(3.5) 才变为连续乘法方程。因此存在实数 `h`，使

\[
 r_P(t)=t^h,\qquad D_tX\stackrel{\rm law}=t^hX.
 \tag{5.1}
\]

证明是令 `a(v)=log r_P(e^v)`，得到连续加法函数 `a(v+w)=a(v)+a(w)`，故 `a(v)=hv`。在实际模型中 (4.3) 只给这个**单个不动点**的 `3/2≤h≤5/2`。

即便只知道 `R_tP` 与 `P` 的协方差相同，箱方差也相同，所以同样推出乘法性及

\[
 C_P(f(\cdot/t),g(\cdot/t))=t^{2h}C_P(f,g).
 \tag{5.2}
\]

这时没有推出整场律伸缩不变。若另有分离点协方差核 `K_P(x−y)`，(5.2) 的含义为 `K_P(tx)=t^{2h−6}K_P(x)`，即形式维数 `Δ=3−h`。平移和立方对称不足以将一个齐次核识别成径向的 `|x|^{-2Δ}`；平滑性和旋转不变性也不由 (5.2) 自动产生。

### 5.2 全体协方差极限唯一的条件定理

**定理。** 若 `K` 中所有律具有同一个 Schwartz 协方差形式，则存在一个固定 `h`，满足

\[
 \frac{\Gamma_{\lfloor tL\rfloor}}{\Gamma_L}\longrightarrow t^h
 \quad\text{对全部 }t>0\text{，局部一致},
 \tag{5.3}
\]

并且该唯一协方差满足 (5.2)。在题面模型中

\[
 2\le h\le5/2,\qquad 1/2\le\Delta:=3-h\le1.
 \tag{5.4}
\]

**证明。** 协方差唯一性和尖箱延拓使 `r_P(t)` 与 `P` 无关，记为 `r(t)`。由于 `R_tP∈K`，cocycle 成为 `r(st)=r(s)r(t)`，故 `r(t)=t^h`。任一尺度序列均可抽取场极限，(2.5) 总给同一个比值极限；这就证明全序列 (5.3)。

为证明比单个不动点更强的下端点，假设 `h<2`。取整数 `b≥2` 和 `ε>0` 使 `h+ε<2`，则对所有充分大整数 `L`，(5.3) 给 `Γ_{bL}/Γ_L≤b^{h+ε}`。从一个固定大 `L₀` 迭代，得到 `Γ_{b^nL₀}≤Γ_{L₀}b^{n(h+ε)}`，与 (4.2) 的绝对下界矛盾。`h>5/2` 时同理用反向比例下界和绝对上界矛盾。∎

全场律极限唯一当然蕴涵本定理假设，并额外给 (5.1) 的全场伸缩律；本定理本身不要求更高矩极限唯一。

### 5.3 正规变化不是固定纯幂

定义 `ℓ(L)=Γ_L/L^h`。式 (5.3) 等价于

\[
 \frac{\ell(\lfloor tL\rfloor)}{\ell(L)}\longrightarrow1
 \quad(t>0).
 \tag{5.5}
\]

这是慢变化条件，没有断言 `ℓ(L)` 本身收敛。题面要求固定常数与纯幂规范；即便取 `Δ=3−h`，仍须有

\[
 \ell(L)\longrightarrow\gamma\in(0,\infty)
 \tag{5.6}
\]

才能把 `cL^{-h}Σσ_xf(x/L)=cℓ(L)Ψ_L(f)` 接到一个固定非零场。这里只得到闭区间 (5.4)，没有排除题面不允许的两个端点。

## 6. 一个真实 Gaussian 格点场的周期尺度轨道

本节构造概率模型而不只列一个任意标量函数。**模型范围：** 它是平移不变的 centered Gaussian 格点场，具有逐点非负协方差、Gaussian 高矩和与 (4.1) 同型的尺度界；它不是最近邻 Ising Gibbs 态，不提供其随机流结构或原生反射正性。它只反驳从这些较弱紧性、矩及二点增长输入直接推出尺度唯一性的推论。

取 `1<p<2`、`0<ε<1` 和稍后选定的小 `ω>0`，定义

\[
 G_\omega(x)=c_\omega\int_0^1
 s^{p-1}\,[1+\varepsilon\cos(\omega\log s)]
 e^{-s^2|x|^2}\,ds,\qquad x\in\mathbb Z^3,
 \tag{6.1}
\]

其中 `c_ω>0` 使 `G_ω(0)=1`。Gaussian 核 `e^{-s²|x−y|²}` 的 Fourier 变换非负，故正权混合仍是正定核，确定一个真实平移不变 centered Gaussian 场。权重严格正，所以 `G_ω≥0`。Gaussian 尾界与可和的格点尾概率给样本至多多项式增长几乎处处，因而相同采样和定义随机 tempered distribution。

与上下两个常数权混合比较，得到

\[
 c(1+|x|)^{-p}\le G_\omega(x)\le C(1+|x|)^{-p}.
 \tag{6.2}
\]

所以 `χ_L≍L^{3−p}`、`Γ_L²≍L^{6−p}`，并对所有 `N≥M` 有 `χ_N/χ_M≤C(N/M)^{3−p}≤C(N/M)²`。它满足本文使用的粗临界绝对上下界和滑动尺度上界。

令

\[
 A_0=\int_0^\infty v^{p-1}e^{-v^2}dv>0,
 \qquad
 A_\omega=\int_0^\infty v^{p-1+i\omega}e^{-v^2}dv.
\]

改变变量 `v=s|x|`，得到当 `r=|x|→∞` 时

\[
 G_\omega(x)=c_\omega r^{-p}
 \left[A_0+\varepsilon\operatorname{Re}
          (A_\omega e^{-i\omega\log r})+o(1)\right].
 \tag{6.3}
\]

被省略的尾积分从 `r` 到无穷，受指数衰减控制。定义

\[
 I_0=\int_{Q\times Q}|u-v|^{-p}\,du\,dv,\quad Q=[0,1]^3,
 \qquad
 I_\omega=\int_{Q\times Q}|u-v|^{-p-i\omega}\,du\,dv,
\]

以及正周期函数

\[
 B(\phi)=c_\omega\left[
 A_0I_0+\varepsilon\operatorname{Re}
        (A_\omega I_\omega e^{-i\phi})\right].
 \tag{6.4}
\]

`A_ωI_ω→A₀I₀>0` 随 `ω→0` 成立，因此可选一个足够小的正 `ω` 使其非零。由原混合权重的正下界，`B(φ)` 一致为正；它不是常数。

Riemann 求和给

\[
 \frac{\Gamma_L^2}{L^{6-p}}
   =B(\omega\log L)+o(1).
 \tag{6.5}
\]

为核对奇异对角并未被漏掉，距离至多 `δL` 的点对在左侧至多贡献
`Cδ^{3−p}+CL^{p−3}`，由 (6.2) 逐壳层求和得到；先固定 `δ` 做离对角 Riemann 求和，再令 `δ↓0`。`p<3` 正是这里所需的可积性。

每个相位都可由整数尺度实现，例如取 `L_j=floor exp((φ+2πj)/ω)`。若 `ωlog L_j mod2π→φ`，令 `h=3−p/2`，则

\[
 r_\phi(t)=t^h\sqrt{\frac{B(\phi+\omega\log t)}{B(\phi)}}.
 \tag{6.6}
\]

Gaussian 场的规范协方差沿该相位收敛到

\[
 C_\phi(f,g)=\frac{c_\omega}{B(\phi)}
 \int f(u)g(v)|u-v|^{-p}
 \left[A_0+\varepsilon\operatorname{Re}
  \bigl(A_\omega e^{-i\phi}|u-v|^{-i\omega}\bigr)\right]du\,dv.
 \tag{6.7}
\]

对 Schwartz 测试先做紧支撑截断、再用共同协方差半范数去尾，(6.2) 控制同一离对角求和。Gaussian 有限维律及所有矩由协方差确定；原有 Hilbert 紧性证明只需 (R1) 型协方差界和 Gaussian 高矩，故这里也得到真实场分布子序列极限。

不同相位给不同规范协方差：若两核相同，其常数径向项先要求两个 `B` 相同，随后非零的振荡项要求相位相同模 `2π`。因此这里有一个非平凡圆周轨道

\[
 R_tP_\phi=P_{\phi+\omega\log t}.
\]

`t₀=exp(2π/ω)` 给离散尺度不变性和 `r_φ(t₀)=t₀^h`，但一般 `t` 不固定相位。紧性、每个固定相位子序列上的全部矩收敛，乃至显示的临界二点包络，均未将这个轨道压缩为一个不动点。

## 7. 幅度和单个 tangent 指数的独立障碍

### 7.1 标量的慢变化幅度

最简洁的例子是

\[
 F(L)=L^h\exp\{\varepsilon\sin(\log\log(eL))\}.
 \tag{7.1}
\]

对每个固定 `t>0`，`F(tL)/F(L)→t^h`，而 `F(L)/L^h` 不收敛。取 `2<h<5/2` 和足够小的 `ε`，其所有大尺度粗绝对界和局部对数导数界都与本文已用界相容。此处 `F` 只是标量示例，不声称每个这样的函数都可作为 Ising 块方差。

### 7.2 全规范场唯一仍可有不收敛幅度：Gaussian 实现

为排除“场律唯一会自动消除 (7.1)”的推论，在 (6.1) 中换成正权

\[
 a(s)=1+\varepsilon\sin\bigl(\log\log(e/s)\bigr),
 \qquad
 G_{\rm slow}(x)=c\int_0^1s^{p-1}a(s)e^{-s^2|x|^2}ds.
 \tag{7.2}
\]

它仍是真实非负正定 Gaussian 协方差，并满足 (6.2) 及同样的尺度界。令
`a_L=1+ε sin(log log(eL))`。对每个固定 `v>0`，
`a(v/L)/a(1/L)→1`；上下界 `1±ε` 给统一可积支配。改变变量后得

\[
 G_{\rm slow}(x)\sim cA_0|x|^{-p}a(1/|x|),
 \qquad
 \Gamma_L^2\sim cA_0I_0L^{6-p}a_L.
 \tag{7.3}
\]

同一 Riemann 求和与对角控制给全序列规范协方差

\[
 C(f,g)=I_0^{-1}\int f(u)g(v)|u-v|^{-p}\,du\,dv.
 \tag{7.4}
\]

因此实际方差规范的 Gaussian 场及全部矩**全序列收敛**，极限齐次，规范比值正规变化；但 `Γ_L/L^{3−p/2}` 有不收敛的正有界幅度。任何不同幂使该固定探针方差趋零或无界；取同一个幂又保留 (7.3) 的振荡，固定常数不能消除它。

模型范围仍是 Gaussian 格点场，不是题面 Ising 态。该例给出了一个严格的概率论障碍：完整方差规范场唯一性本身不包含纯幂幅度收敛。

### 7.3 全局绝对下界不约束每个局部尺度指数

下面是标量界的反例，专门核对 §5.1 与 §5.2 不同的量词。令 `s=log L≥1`，取互不相交的区间

\[
 I_j=[j^4,j^4+j],\qquad j\ge2,
 \qquad A(s)=\operatorname{Leb}\bigl([1,s]\cap\cup_{j\ge2}I_j\bigr),
\]

并定义

\[
 F(e^s)=\exp\{\tfrac94s-\tfrac34A(s)\}.
 \tag{7.5}
\]

`A(s)=O(s^{1/2})`，故所有充分大 `L` 有 `L²≤F(L)≤L^{5/2}`。其对数斜率几乎处处在 `3/2` 和 `9/4` 之间，所以对任意 `R≥L`，

\[
 (R/L)^{3/2}\le F(R)/F(L)\le(R/L)^{9/4}.
 \tag{7.6}
\]

这保留了 (1.2)、整数平铺上界、近尺度连续性及 (4.2) 的全部显示标量范围。选 `log L_j=j⁴+j/2`，并舍入 `L_j` 为邻近整数。对每个固定 `t>0`，两个对数位置最终都在 `I_j` 内，所以

\[
 F(\lfloor tL_j\rfloor)/F(L_j)\longrightarrow t^{3/2}.
\]

因此，全局 `L²` 下界与一个局部纯幂轨道的 `h=3/2` 相容。这不是构造了相应的 Ising 或 Gaussian 场；它严格说明只用所列规范标量界，不能把每个 tangent 的指数下界升级成二。

## 8. 已得到与仍缺少的临界输入

无额外临界假设的增量是：薄壳控制使尖箱规范可由场极限恢复；一个场子序列自动决定全部固定比例规范与耦合场极限；极限集合带有准确连续尺度作用和乘法 cocycle。

ADC 的已核对辅助定理将这个作用的规范增长限制到 (4.3)，并在**全协方差唯一性成立后**把固定指数限制到闭区间 (5.4)。它们没有证明规范 cocycle 与基点无关。

原题仍需新的输入来证明协方差或全场唯一性、严格端点排除、慢变化幅度收敛、宏观非零四点缺陷，以及完整旋转和 Möbius 协变。第 6–7 节的反例均明确保留其模型范围，没有被用来否定指定三维临界 Ising 命题。

本记录没有新增数值实验。所有尺度作用、舍入处理、方差延拓与反例均由显示的代数、正协方差和可积性推导。
