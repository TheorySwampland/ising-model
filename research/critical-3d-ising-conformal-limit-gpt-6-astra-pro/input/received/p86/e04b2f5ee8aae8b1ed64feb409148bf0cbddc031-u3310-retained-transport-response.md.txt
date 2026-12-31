# 原保留态上的真实循环输运、标量接触量与分离剪切响应

日期：2026-10-09 UTC。Ising 3.3.10，第六批。作者：/root/retained_transport。
研究基线：[b30254c](https://github.com/TheorySwampland/ising-model/commit/b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9)。
状态：RT1–RT32 已由不同作者 /root/spectral_boundary [独立复核通过](review-retained-transport-response.md)，含 RT12、RT15 的 rough odd-mask 来源澄清；无未修数学问题。RW30 的统一非零应力幅度及消失仍未证明。

本稿继续 [retained-ward-response.md](retained-ward-response.md) 的准确原保留态问题。新增的实际估计有三部分：

1. 条件均值标量与两倍原奇子格标量之间的误差，具有全固定 Lp 上界和严格的体积阶 L² 下界；下界由原有限能量和真实保留作用量中的条件独立块给出。
2. 原临界态中，任一实际非对角剪切与外部标量源被一个坐标面严格分离时，raw 剪切加权的条件均值相位可换成线性奇子格相位，误差为 O(|b_a|a^{-2})，整个目标指数窗口内消失。标量 Ward 外腿的线性化对重叠源也成立，不需 M。
3. 构造只置换原奇自旋的真实步长二循环，使用准确的二十个偶中心 log cosh 作用量差给出 RN 得分。其第一源输运和全部高阶特征碰撞均已支付。它与原两色循环产生同一宏观标量输运响应。

一个明确的两缺陷配置还表明：直接对条件均值 Ψ 使用奇循环的逐循环 O(|b|a) 保守源变化是错误的。这里没有把条件均值的连续链式法则当作二值自旋换元。新得分与同一个实际应力的非零幅度匹配继续开放。

## 1. 原态、标量与一个准确的星形电荷

沿用 μ=μ^f_{β_c}、β=β_c、偶子格 E、奇子格 O、ν=μ|_O 和 Π=E_μ[·|O]。令
\[
H_x=\sum_{y\sim x}\sigma_y,\qquad m_x=\tanh(\beta H_x),\qquad x\in E.
\]
原场及第五批的条件均值为
\[
\Phi_a(f)=b_a\sum_x\sigma_xf(ax),\qquad
\Psi_a(f)=b_a\sum_{x\in O}\sigma_xf(ax)+b_a\sum_{x\in E}m_xf(ax).
\]
现在引入实际线性奇子格场
\[
\Xi_a(f)=2b_a\sum_{x\in O}\sigma_xf(ax),\qquad
r_x=m_x-\frac{H_x}{6}\quad(x\in E).
\tag{RT1}
\]
因子二仅补偿奇子格的密度，不是待匹配的应力幅度，也不是新选择的临界归一化。

记 L=6I-N 为原 NN Laplacian。若 g 只支撑于有限个偶点，g_E 表示它在整个格点上以零延拓，则
\[
j_g=\frac16 Lg_E,\qquad
\sum_xj_g(x)=0,\qquad
\sum_{x\in E}g_xr_x=\Pi(\sigma\cdot j_g).
\tag{RT2}
\]
偶点之间没有 NN 边，因此
\[
\mathfrak E(j_g)=\frac1{36}\langle g_E,Lg_E\rangle
=\frac16\sum_{x\in E}g_x^2.
\]
对 Π 使用条件 Jensen，再使用已审的原态 signed-source Gaussian domination，得到
\[
\boxed{\quad
E_\nu\exp\!\left(t\sum_{x\in E}g_xr_x\right)
\le\exp\!\left(\frac{t^2}{12\beta}\sum_{x\in E}g_x^2\right),
\qquad t\in\mathbb R .
\quad}
\tag{RT3}
\]
所以，对全部固定 1≤p<∞，
\[
\left\|\sum_{x\in E}g_xr_x\right\|_p\le C_{p,\beta}\|g\|_{\ell^2(E)}.
\tag{RT4}
\]
任意 ℓ² 系数由有限截断在 Lp 中延拓；未宣称其逐配置绝对收敛。

RT2–RT4 是既有 DLR 和 [series-decoration.md](series-decoration.md) SD4–SD10 的直接推论，本稿不把经典 Gaussian domination 或单中心 tanh 条件律作为新发现。此处仅需零总电荷的版本；无需重新做非零总电荷的补偿极限。

还可准确分离已经消去的 Bernoulli 噪声。令 \(\bar v=\mu(1-m_0^2)\)，则
\[
\sigma\cdot j_g=r(g)+\sum_{x\in E}g_x(\sigma_x-m_x).
\]
后一项给定 O 后中心化且各项条件独立，故
\[
\operatorname{Var}_\mu(\sigma\cdot j_g)
=\operatorname{Var}_\nu r(g)+\bar v\|g\|_2^2.
\tag{RT5}
\]
这是实际条件正交分解，不能把两个加项宣布为独立随机场。

## 2. 实际接触量的统一 L² 下界

下界只用原有限能量和准确保留作用量，因而在每个有限 β>0 的原 Gibbs 态中都适用；上界 RT3 在当前任务中只调用已经核查的临界自由态版本。写
\[
p_\beta=(1+e^{12\beta})^{-1},\qquad
t_\beta=\tanh(2\beta),\qquad
\gamma_\beta=\frac{\tanh(4\beta)-2\tanh(2\beta)}8
=-\frac{t_\beta^3}{4(1+t_\beta^2)}\ne0.
\tag{RT6}
\]
每个原自旋给定其余全部自旋后，两种符号的条件概率至少 pβ。再条件平均得到：给定其余奇自旋时，任一奇自旋的两种符号也至少 pβ。因此三个奇自旋的任一配置，给定其余奇自旋，条件概率至少 pβ³。

把偶中心分成 108 个模 6Z³ 的偶宇称 cosets。固定其中一个 coset C，以及有限 g 的中心集合 S=C∩supp(g)。在每个 x∈S 仅保留三个待更新奇变量
\[
B_x=\{x+e_1,x+e_2,x+e_3\},
\]
并给定 O 上其余全部奇自旋。

两个不同 B_x 的点距严格大于二。原保留条件作用量是有限差分意义下的
\(\sum_{z\in E}\log[2\cosh(\beta H_z)]\)；每个六邻居星至多接触一个 B_x。所以这些三点块在该准确条件律下独立。同时，每一个 r_y 至多依赖一个待更新块，故
\[
r(g)=F_{\rm out}+\sum_{x\in S}F_x(\sigma|_{B_x})
\tag{RT7}
\]
是条件独立变量之和；F_x 的系数仍可依赖全部已给定的外部记录。

只有中心 x 的邻居星能同时包含 B_x 的全部三个点。确切几何证明是：e_1 与 e_2 的共同偶邻点为 0、e_1+e_2，而后者不邻接 e_3。故 F_x 的三次 Walsh 系数只能来自 g_xr_x。令
\[
A_x=\sigma_{x-e_1}+\sigma_{x-e_2}+\sigma_{x-e_3}.
\]
该系数准确为 \(g_x c_\beta(A_x)\)，其中
\[
c_\beta(A)=\frac18\{
\tanh[\beta(A+3)]-3\tanh[\beta(A+1)]
+3\tanh[\beta(A-1)]-\tanh[\beta(A-3)]\}.
\tag{RT8}
\]
线性部分 -H_x/6 没有三次系数。特别地 \(c_\beta(1)=c_\beta(-1)=\gamma_\beta\)。

对三点上的任意函数 F，若其八个条件配置权均至少 pβ³，则
\[
\operatorname{Var}(F\mid{\rm out})
\ge p_\beta^3\min_c\sum_{s\in\{\pm1\}^3}(F(s)-c)^2
\ge8p_\beta^3\,|\widehat F(\{1,2,3\})|^2.
\tag{RT9}
\]
第一步允许 weighted mean 与 uniform mean 不同；第二步只是八点 Walsh 正交恒等式。事件 A_x=1 至少包含一个给定三符号模式，概率至少 pβ³。对 RT7 使用条件方差分解、RT8–RT9，再对给定记录取期望，得到
\[
\operatorname{Var}_\nu r(g)\ge
8p_\beta^6\gamma_\beta^2\sum_{x\in C}g_x^2.
\]
此式对每个 108 coset 分别成立；把这些不等式相加并除以 108，证明
\[
\boxed{\quad
\kappa_\beta\|g\|_2^2
\le\operatorname{Var}_\nu r(g)
\le\frac1{6\beta}\|g\|_2^2,\qquad
\kappa_\beta=\frac{8p_\beta^6\gamma_\beta^2}{108}>0 .
\quad}
\tag{RT10}
\]
有限 g 延拓至 ℓ² 后下界仍成立。复系数按实、虚部分分别应用。

下界是真实原态中所有 signed 系数的协方差下界，不是单点方差非零，也没有条件独立替换整个保留态。结合 RT5 还得到
\[
\bar v+\kappa_\beta
\le\frac{\operatorname{Var}_\mu(\sigma\cdot j_g)}{\|g\|_2^2}
\le\frac1{6\beta}\quad(g\ne0).
\tag{RT11}
\]
这没有证明 r 的指数聚类、临界自旋的质量隙、应力谱隙或目标场非 Gaussian。RT10 的含义是：当前被消去的特定局部标量有严格非零的体积阶协方差预算。

## 3. 条件均值与线性奇场的全固定 Lp 距离和 sharpness

对实 Schwartz f，RT1 精确给
\[
\Psi_a(f)-\Xi_a(f)
=b_a r(f|_E)+
b_a\sum_{y\in O}\sigma_y
\left[\frac16\sum_{x\sim y}f(ax)-f(ay)\right].
\tag{RT12}
\]
中括号是一个 uniformly Schwartz 的 O(a²) source，因为六邻居平均的一阶 Taylor 项准确抵消。乘上奇子格 indicator 后的整格 source 并不光滑；这里采用的 SD11–SD12 明确允许任意 rough source envelope。该 indicator 不增加 ℓ¹、ℓ² envelope，SD6 取 ε=a 仍给幅度 A 的源能量 O(A²a^{-5})，所以原 signed-source bound 支付第二项全部固定 Lp 范数为 O(|b_a|a^{-1/2})；RT4 支付第一项为 O(|b_a|a^{-3/2})。因此
\[
\boxed{\quad
\|\Psi_a(f)-\Xi_a(f)\|_p+
\|\Phi_a(f)-\Xi_a(f)\|_p
\le C_{p,f}|b_a|a^{-3/2}.
\quad}
\tag{RT13}
\]
第二个差使用同一个 j_g 代替其条件投影即可；也可以直接对其星形零电荷加同一 O(a²) source 估计。两项没有用原场目标矩条件 M。

若 f 非零，奇偶 Riemann 和给
\(a^3\sum_{x\in E}f(ax)^2\to\frac12\int f^2>0\)。
RT10 和 RT12 的 reverse triangle inequality 给，对充分小 a，
\[
\boxed{\quad
c_{\beta,f}|b_a|a^{-3/2}
\le\|\Psi_a(f)-\Xi_a(f)\|_2
\le C_{\beta,f}|b_a|a^{-3/2}.
\quad}
\tag{RT14}
\]
这是真实误差阶的下界；没有证明该误差的 CLT 或标量极限。目标 \(b_a=c a^{3-\Delta}\)、\(1/2<\Delta<1\) 使这个差仍然趋零。

固定 M 矩前提若成立，则 Ξ 继承相同阶的统一 Schwartz moments，原场、条件均值与 Ξ 的所有固定混合矩之差均趋零。这是误差传递；RT13 不证明 M 本身。

### 3.1 对重叠源，标量 Ward 外腿已能完全线性化

原态源界还给
\[
\|\Xi_a(g)\|_2\le C_g|b_a|a^{-5/2}
\tag{RT15}
\]
对 uniformly Schwartz g 成立；这里同样只用 2·1_O·g 的 rough envelope，不把奇子格 mask 当作光滑函数。对任意实 Schwartz f,g 以及任意 O-measurable \(|H_a|\le1\)，由 RT13、\(|e^{iu}-e^{iv}|\le|u-v|\) 和 Cauchy–Schwarz 得
\[
\boxed{\quad
\left|\nu\!\left[H_a\{\Psi_a(g)e^{i\Psi_a(f)}
-\Xi_a(g)e^{i\Xi_a(f)}\}\right]\right|
\le C_{f,g}\left(|b_a|a^{-3/2}+b_a^2a^{-4}\right).
\quad}
\tag{RT16}
\]
第一项只用 Ψ(g)-Ξ(g) 的 L¹；第二项用 Ξ(g) 的 L² 和相位差的 L²。没有独立性假设、分离支持或 tilted-law 估计。目标纯幂分别为 \(a^{3/2-\Delta}\) 和 \(a^{2-2\Delta}\)，均消失。

该结论只替换 scalar Ward 外腿；不能把 raw tensor 当作 RT16 中有界的 H_a。

## 4. 真正分离的 raw 剪切加权相位替换

取一个固定坐标 l，实紧支撑光滑的非对角剪切 profiles \(k_{ij}\)（i<j），并定义
\[
S_a=\sum_{x,i<j}k_{ij}\!\left(a(x+(e_i+e_j)/2)\right)
Q^0_{ij}\!\left(x+(e_i+e_j)/2\right),\qquad
\widehat S_a=\Pi S_a.
\tag{RT17}
\]
若从完整对称收缩取来这些系数，其 off-diagonal 因子二已吸收进 k。这里只含已审的同一实际非对角 Q^0，不加入对角差的未经证明 OS 推广。

设存在固定 c∈R、d>0，使所有 stress profiles 支撑于 \(\{z_l<c-d\}\)，全部标量 probes 支撑于 \(\{z_l>c+d\}\)。本节 probes 取 \(C_c^\infty\)，或具有相同严格半空间支持的 Schwartz 函数；任意 Schwartz 函数通常不满足这一支持要求。选整数格点反射面 \(x_l=n_a\)，其中 \(|an_a-c|\le a\)。小网格下，stress 的全部端点与 Ψ 中额外一个 NN collar 都仍在各自开半空间。

第三批的两个剪切法向和第五批 [shear-transverse-response.md](shear-transverse-response.md) ST8、ST45 的第三法向，共同给同一实际非对角 family 的
\[
\|\theta_l S_a\|_{\rm OS}\le C_k a^{-1/2}.
\tag{RT18}
\]
平面位置的 O(a) 取整只产生一个具有共同紧支撑和有界导数的 smooth profile family，已包含在这些预算的范围内。有限多个 off-diagonal components 用同一 OS Hilbert 空间的 triangle inequality，未把不同 OS 形式相乘。

若 \(|H_a|\le1\) 且 H_a 仅依赖该正半空间内的奇自旋，则
\[
\begin{aligned}
&\nu[\widehat S_aH_a(e^{i\Psi_a(f)}-e^{i\Xi_a(f)})]\\
&\qquad=\mu[S_aH_a(e^{i\Psi_a(f)}-e^{i\Xi_a(f)})].
\end{aligned}
\]
右侧是真正的 OS cross pairing。OS Cauchy–Schwarz、普通范数对 OS 范数的上界，以及 RT13 给
\[
\boxed{\quad
\left|\nu[\widehat S_aH_a(e^{i\Psi_a(f)}-e^{i\Xi_a(f)})]\right|
\le C_{k,f}|b_a|a^{-2}.
\quad}
\tag{RT19}
\]
具体地，外态的 OS 范数不超过其普通 L² 范数，后者不超过
\(\|\Psi_a(f)-\Xi_a(f)\|_2\)；与 RT18 相乘正是 RT19。
不需要给 \(\widehat S_a\) 本身建立 OS contraction，也未假定 ν 作为新连续场已满足 OS 公理。所用 RP 一直是原 μ。

对目标纯幂，RT19 为 \(O(a^{1-\Delta})\to0\)，不需 M。有限联合特征源由固定实线性组合得到。对全部固定 polynomial products，M 给外态相应 L² 差后得到同样误差；这里只在需要时使用该矩前提。

有两条不能省略的范围界限：

* 若用 ordinary raw norm \(\|\widehat S_a\|_2=O(a^{-3/2})\) 直接乘 RT13，只得到 O(|b|a^{-3})，并不趋零。RT14 的严格差阶也没有把这一粗乘积变成实际相关的下界。
* RW30 中一般 \(e(v_h)\) 同时含对角差和多个分量，且源可重叠。RT19 只支付上述真实可分离的 off-diagonal 部分，不能据此宣布完整 RW30 的相位已经线性化。

## 5. 只移动原奇自旋的实际循环

固定 i≠j。对每个 x∈O 取步长二 square
\[
p_0=x,\quad p_1=x+2e_i,\quad
p_2=x+2e_i+2e_j,\quad p_3=x+2e_j.
\]
令 P_x 把原 \(\omega_{p_k}\) 移到 \(p_{k+1}\)，其余奇自旋不动。该循环完全在同一个 \(O\cap(r+2\mathbb Z^3)\) coset 上；把全部 x∈O 相加覆盖四个奇 cosets。

设 \(\mathcal E_x=\bigcup_{k=0}^3\{z:z\sim p_k\}\)。四个边中点各被两个 core sites 共享，所以 \(|\mathcal E_x|=24-4=20\)。在原保留态中准确定义
\[
\begin{aligned}
\Delta_x^\pm(\omega)
&=\sum_{z\in\mathcal E_x}
\log\frac{2\cosh[\beta H_z(P_x^{\mp1}\omega)]}
          {2\cosh[\beta H_z(\omega)]},\\
\rho_x^\pm(\omega)&=\exp(\Delta_x^\pm(\omega)).
\end{aligned}
\tag{RT20}
\]
这是原 ν 在有限奇自旋置换下的完整密度比，而非 action difference 的 Taylor 主项。它依赖 53 个奇自旋，且 \(|\Delta_x^\pm|\le48\beta\)：每个受移动奇变量至多改变六个 H，每次改变量至多二，log cosh 的导数绝对值至多 β。

有限正条件律直接给，对任意可积 F，
\[
\nu[\rho_x^\pm F]=\nu[F(P_x^{\pm1}\omega)],\qquad
\nu[(\rho_x^+-\rho_x^-)F]
=\nu[F(P_x\omega)-F(P_x^{-1}\omega)].
\tag{RT21}
\]
在无限体积只需给定有限奇 core 外部的原条件律；没有无限 partition function、错误的保留场 RP 或任何混合符号新 Gibbs 律。

令
\[
h_x=h(a(x+e_i+e_j)),\qquad
\mathcal A_a^O(h)=\frac1{8a^2}\sum_{x\in O}h_x(\rho_x^+-\rho_x^-).
\tag{RT22}
\]
这是两个实际循环 pushforward 得分的有符号差。对一般 h，此式没有被称作正率 Markov 生成元或有限体积保测流。

定义步长二的边流
\[
J_i^O(u)=h_u-h_{u-2e_j},\qquad
J_j^O(u)=-h_u+h_{u-2e_i},
\]
其步长二散度准确为零。令 \(A_h^O\) 的 u,u+2e_l 元素为 \(J_l^O(u)\)，反向取负，其余为零，并写
\[
M_a^O=\frac{A_h^O}{8a^2}.
\tag{RT23}
\]
直接合并包含 u 的四个 squares 给
\[
\frac1{8a^2}\sum_{x\in O}h_x
[\Xi_a(f)(P_x\omega)-\Xi_a(f)(P_x^{-1}\omega)]
=\Xi_a(M_a^Of_a).
\tag{RT24}
\]
矩阵行和为零且反对称。中心采样的普通 Taylor 公式给 uniformly Schwartz extension
\[
g_a^O=M_a^Of_a=v_h\cdot\nabla f+O_{\mathcal S}(a^2),\qquad
v_h=(\partial_jh)e_i-(\partial_i h)e_j.
\tag{RT25}
\]
分母 \(8a^2=2(2a)^2\) 是必要的。这里矩阵作用在已线性的 f 样本上，而非在奇自旋上假设连续导数。

## 6. 已支付该真实奇循环的全部特征源碰撞

每个 P_x 保持四个奇 core 自旋总和。故
\[
d_x^\pm=\Xi_a(f)(P_x^{\pm1}\omega)-\Xi_a(f)(\omega)
=2b_a\sum_{k=0}^3\omega_{p_k}
[f(ap_{k\pm1})-f(ap_k)],
\qquad |d_x^\pm|\le C_f|b_a|a.
\tag{RT26}
\]
用 \(|e^{it}-1-it|\le t^2/2\) 于 RT21，外相位模长为一，然后使用 RT24。O(a^{-3}) 个 active squares 及 prefactor a^{-2} 给
\[
\boxed{\quad
\nu[\mathcal A_a^O(h)e^{i\Xi_a(f)}]
=i\nu[\Xi_a(g_a^O)e^{i\Xi_a(f)}]
+O_{h,f}(b_a^2a^{-3}).
\quad}
\tag{RT27}
\]
用原 SD12 支付 RT25 的 a² 差，得到
\[
\nu[\mathcal A_a^O(h)e^{i\Xi_a(f)}]
=i\nu[\Xi_a(v_h\cdot\nabla f)e^{i\Xi_a(f)}]
+O_{h,f}(b_a^2a^{-3}+|b_a|a^{-1/2}).
\tag{RT28}
\]
这是原 ν 的实际输运估计，不需 M，允许任意重叠 Schwartz probes。不能把任意奇记录 H_a 加到 RT27–RT28 而不计算其循环有限差分。

在 M 下，同一有限乘积展开给全部固定 n 的 ordinary polynomial 版本
\[
\nu[\mathcal A_a^O(h)\prod_r\Xi_a(f_r)]
=\sum_r\nu[\Xi_a(v_h\cdot\nabla f_r)\prod_{s\ne r}\Xi_a(f_s)]
+O_{\mathbf f,h,n,M}(a^2+b_a^2a^{-3}).
\tag{RT29}
\]
不需要 Gaussian 正规序来得到这个真实线性奇场的直接换元公式；若与 RW29 的原场 hierarchy 连接，原先的 deterministic contractions 仍按该文保留。

结合 RW25–RW26 的已付 scalar comparison、RT16 和 RT28，保持原来的 \(q=\bar q_a(f,f)\)，得到
\[
\begin{aligned}
&e^{q/2}\mu[\mathcal A_a(h)e^{i\Phi_a(f)}]
-\nu[\mathcal A_a^O(h)e^{i\Xi_a(f)}]\\
&\quad=O_{h,f}\!\left(
\gamma_a+|b_a|a^{-3/2}+b_a^2a^{-4}
+|b_a|a^{-1/2}+b_a^2a^{-3}\right),
\end{aligned}
\tag{RT30}
\]
其中 \(\gamma_a=b_a^2a^{-3}+|b_a|^3a^{-9/2}+b_a^4a^{-11/2}\) 正是 RW25 的原误差。各项在原题整个 pure-power 窗口内消失。

因此原两色循环和只移动实际奇记录的步长二循环，已经在规定标量尺度的完整特征响应上产生相同输运。此等价没有把 \(\mathcal A_a^O\) 的 log cosh 密度比替换成 \(-Z\widehat T_a^0(e)\)；那是仍待估计的 stress matching。

## 7. 两缺陷严格排除条件均值的逐循环保守捷径

取 i=1,j=2、x=(1,0,0)，在全正奇记录中只把 x 与 x-2e_1 置负。令 P_x 把 core 负自旋从 x 移到 x+2e_1。取 f 在全部受影响中心与 core 上等于一。奇线性总和准确守恒，故 \(\Xi_a(f)(P_x\omega)=\Xi_a(f)(\omega)\)。

移动前，两负自旋共用一个偶中心：十个单负邻居星的 H 为四，一个双负邻居星的 H 为二。移动后两个负自旋距离四，没有共用偶邻点：十二个星的 H 为四。其余星不变。因此
\[
\boxed{\quad
\Psi_a(f)(P_x\omega)-\Psi_a(f)(\omega)
=b_a\,d_\beta,\qquad
d_\beta=2\tanh(4\beta)-\tanh(2\beta)-\tanh(6\beta)
=\frac{4t_\beta^3(1-t_\beta^2)}
{(1+t_\beta^2)(1+3t_\beta^2)}>0 .
\quad}
\tag{RT31}
\]
公式只要求涉及的 53 个奇自旋满足给定模式；原有限能量使该事件概率至少 pβ^53。在一个固定 smooth plateau 附近放置该循环，对充分小 a 因而有
\[
\|\Psi_a(f)(P_x\omega)-\Psi_a(f)(\omega)\|_2
\ge |b_a|d_\beta p_\beta^{53/2}.
\tag{RT32}
\]
所以不能给原 Ψ 的每个奇循环源变化套用 RT26 的 O(|b|a)；它在平坦 source 上已经有 O(|b|) 真正变化。若直接按该错误路径展开，普通三角预算的二阶碰撞是 \(b_a^2a^{-5}=a^{1-2\Delta}\)，在目标窗口不能消失。RT31–RT32 没有把局部缺陷当作整个宏观有符号 Ward 响应的反例。

这里与第四批 N12–N19 的障碍不同：那些检验原两色循环的统一外壳幅度和纯空间散度。本节检验的是在准确 retained law 上，非线性条件均值是否能被真正奇循环逐次当作守恒标量。先经过 RT13、RT16 的实际标量估计才得到 RT27，而不是通过删除这个非零局部项。

## 8. 剩余目标、依赖与核验记录

当前已经可以在全部 overlapping characteristic scalar legs 上使用线性原奇场，并有准确真实得分 \(\mathcal A_a^O\) 承担其输运。分离非对角 stress 插入的相位也可由 RT19 线性化。尚未关闭的部分是：

* 同一个有限非零 Z_T 对全部源满足 RW30；尤其 \(\mathcal A_a^O\) 的原 log cosh RN 响应与同一个 \(\widehat T_a^0\) 的 matching。
* 重叠源以及未获同样真实 OS 预算的对角 tensor 分量中的 raw stress 相位替换。
* 原 trace/Weyl、canonical contacts、SCT connecting region、目标纯幂 M、全实网格非零非 Gaussian 场及完整 Möbius 协变。

本稿没有提出新的逐外壳统一 Z 删除。RT10 的接触下界也不能决定应力幅度。

实际读取：
- root AGENTS.md、完整 owned ENTRY.md、input/problem.md、input/README.md；未读 AGENTS2。
- 完整 [retained-ward-response.md](retained-ward-response.md) 与 [独审](review-retained-ward-response.md)；采用 RW1–RW5、RW23–RW26。
- 完整 [nonlinear-loop-contact.md](nonlinear-loop-contact.md)；只作已排除路线的范围比较，没有把其 N witness 重跑。
- [series-decoration.md](series-decoration.md) §2 的完整 signed-source 推导；采用 SD4–SD12。该源的 FILS/临界态来源链已经有 [独审](review-series-decoration.md)，本次没有声称重新阅读全部外部论文。
- [loop-action-response.md](loop-action-response.md) L15–L21a，和 [tensor-conditional-response.md](tensor-conditional-response.md) TC1–TC7，用于同一 tensor、实际位置与 matrix normalization。
- [shear-transverse-response.md](shear-transverse-response.md) ST42–ST45 的证明和输出范围；RT18 采用其已审 ST8 及原第三批两个剪切法向，未独立重做整套第五批 spectral bootstrap。
- [virial-transfer.md](virial-transfer.md) §§1–3 与 [bubble-from-spin-normalization.md](bubble-from-spin-normalization.md) §§1–3，核查 star-sector overlap。前者的 spin-even polar 向量分类和 bubble 结论并非当前 spin-odd scalar r 的下界定理；RT6 的同一 elementary tanh 系数保留该先前代数来源。没有作穷尽整个仓库的优先权声明。
- 在本批固定 ref b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9 完整读取 peer unit 3.3.5 的 work/cubic-variance-cancellation.md（blob 261f1dcec6eb14f25b8306609990bd82698aecc1）与 work/posterior-fourth-budget.md（blob 04bbe331f2c69f5800ebf0832f70e7a6af47d298）。前者的非负第四 cumulant cubic 预算与后者的 Gaussian-record curvature/未闭合 posterior budget 不控制当前 signed raw retained stress；二者均未作为 RT1–RT32 的数学前提。

新增 [retained_transport_response.py](../check/retained_transport_response.py) 与 [精确输出](../check/retained_transport_response.json) 只核验此次新风险：真实步长二 core 的二十个满度偶星/五十三个奇 halo；β=log 2 下四种外壳、各十六个 core 状态的准确 retained RN 方向和 1564 项源恒等式；195 项步长二矩阵归一化及真实 a² 误差；三次 Walsh 系数、块隔离几何和两缺陷 flat witness。全部以有理数计算，含 18 个非零有向得分和 20 个非零 flat mean changes，未让关键项在测试中退化为零。

只执行了一次新有限检查，未做临界采样、参数拟合、原场尺度数值外推或旧 checker 重跑。不同作者已在 [独审](review-retained-transport-response.md) 中按证明重建 RT10 的所有系数/体积一致性、RT19 的原 OS 量词、RT20 的 RN 方向及 RT25 的 8a² 因子；其独审没有重跑此有限检查，也没有以有限枚举代替临界估计。

