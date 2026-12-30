# 反射奇插入：可证的半导数与不可省略的应力谱缺口

日期：2026-10-09，Ising 3.3.10 第二批，reflection_stress 分支。

**结论范围。** 本稿在题面指定的三维临界自由 Ising 态中，证明一个适用于任意有界局域反射奇 slab 插入的外腿半导数型上界。该界同时允许两侧一般自旋多项式状态；真空一侧另有以实际二阶矩支付的精确界。它不假定场的标度极限、算符匹配、连续旋转或 CFT 幺正界。

反射奇性并不保证插入为转移算子的交换子。一个真正的两轨最近邻铁磁 Ising strip 已给出简并扇区的严格障碍；加入严格正的横耦合后，任何交换子原函数的范数仍随简并劈裂的倒数发散。该插入的真空向量恰为零，一般自旋混合矩却非零。另一个正转移、反射正的有限 Markov 族精确饱和半导数界，排除仅凭这些抽象输入再增加导数阶数。

这些结果关闭一项常见捷径，给出一项真实格点估计；它们没有构造题面所需应力，也没有证明特殊共形投影消失。这里的反例均非三维临界 Ising 完整命题的反例。

## 1. 本次针对的接口

[七点星主稿](virial-transfer.md) 的消去依赖明确的平移导数和条件接触分解。不能把一般的反射奇局域可观测量也自动当作导数。应力 Ward 要求对全部外部自旋插入成立，故只分析真空到一个态的矩元通常不够。

本稿区分三项不同陈述：

1. 正转移为真实的位移差分提供谱因子 \(1-T\)。
2. 反射奇局域插入为外部矩元提供两个半导数的和。
3. 应力导数的交换子表示需要能量差，而非两条外腿能量的平方根之和。

第一项已在 peer 3.3.5 的法向正则性证明中建立。本稿直接证明第二项，严格检验第二项能否代替第三项。

## 2. 真实格点 Hilbert 空间与 slab 插入

选一个坐标为法向，记为 \(x_0\)，其余两坐标为切向。令
\[
 \theta(x_0,x_\perp)=(-x_0,x_\perp),\qquad
 (A,B)_\theta=\langle(\Theta A)B\rangle,\qquad
 \Theta A=\overline{A\circ\theta}.
 \tag{R1}
\]
正半空间柱函数的零范数商完备化记为 \(\mathcal H\)。最近邻铁磁的位点面 RP 与中键面 RP 给出实际正收缩
\[
       T[A]=[\tau_{e_0}A],\qquad 0\le T\le I.
 \tag{R2}
\]
这里 \(\Omega=[1]\)，\(T\Omega=\Omega\)。定义不需要谱隙。peer 法向正则性 §2 的完整证明已核读；下面还用有限 strip 重新提供本稿所需正性和极限过程。

固定整数 \(\ell\ge1\)。令实柱函数 \(F\) 的法向支撑在
\(0\le x_0\le\ell\)，切向支撑有限，并满足关于 slab 中面的反射奇性
\[
 F\circ\vartheta_\ell=-F,\qquad
 \vartheta_\ell(x_0,x_\perp)=(\ell-x_0,x_\perp),\qquad
 M=\|F\|_\infty<\infty.
 \tag{R3}
\]
允许 \(F\) 使用两个端面上的自旋，不删除接触。其插入算子按真实三组相关定义：
\[
 ([A],W_F[B])_\theta
 =\left\langle(\Theta A)\,F\,\tau_{\ell e_0}B\right\rangle.
 \tag{R4}
\]
右侧的外部自旋均在 slab 左侧或右侧；任意更远的间隙由 \(T\) 的幂加入。

### 有限横截面的转移实现

先取有限自由切向截面 \(\Lambda_\perp\)，法向为整条整数线。一层配置记为 \(s\)。设 \(H_\perp(s)\) 是该截面的切向 Boltzmann 指数，则未归一化转移矩阵为
\[
 \mathsf T(s,t)=
 \exp\!\left[
 \tfrac12H_\perp(s)+\beta\sum_{z\in\Lambda_\perp}s_zt_z+
 \tfrac12H_\perp(t)\right].
 \tag{R5}
\]
它是正对角矩阵夹着单自旋矩阵
\(\bigl(\begin{smallmatrix}e^\beta&e^{-\beta}\\e^{-\beta}&e^\beta\end{smallmatrix}\bigr)\)
的张量积。对 \(\beta>0\)，因此 \(\mathsf T>0\) 作为自伴矩阵；每个矩阵元也严格正。除以 Perron 本征值，仍记为 \(T\)，则 \(0<T\le I\)，其单位 Perron 向量 \(\psi\) 各项严格正。

无穷长 strip 的层过程具有平稳可逆概率
\[
 \pi_s=\psi_s^2,\qquad
 P(s,t)=T(s,t)\psi_t/\psi_s.
 \tag{R6}
\]
这是直接的有限矩阵构造。正半空间柱函数 \(A\) 的状态可写成
\(f_s=\psi_s\,\mathbb E(A\mid s_0=s)\)，并且
\(\|f\|^2=\langle(\Theta A)A\rangle\)。一般多层自旋包已被包含。

在长度 \(\ell\) 的平稳路径上，令
\[
 p_\ell(s,t)=\psi_s(T^\ell)(s,t)\psi_t,\qquad
 v(s,t)=\mathbb E(F\mid s_0=s,s_\ell=t).
 \tag{R7}
\]
路径反转和 (R3) 给 \(v(t,s)=-v(s,t)\)，且 \(|v|\le M\)。
插入的矩阵恰为
\[
       W_F(s,t)=(T^\ell)(s,t)v(s,t).
 \tag{R8}
\]
于是 \(W_F^*=-W_F\)，并由
\(|W_F(s,t)|\le M(T^\ell)(s,t)\) 和 \(\|T^\ell\|\le1\) 得
\(\|W_F\|\le M\)。此处的转移因子不可从局域插入中漏掉。

### 返回题面的自由无限态

上述 strip 态是先在固定有限横截面取法向自由体积极限。随后增加自由横截面，任意固定有限自旋单项式的期望趋于三维自由无限态：有限自由体积的 GKS 单调性把这两步极限写成对同一组有限盒的上确界。任意柱函数再用有限 Walsh 展开处理。这里不以有磁场或指定相位的 strip 代替题面状态。

本稿每项不等式的常数只用 \(M,\ell\) 和右侧的实际有限相关，故均可在这个次序下传递。特别是 \(\|W_F\|\le M\) 使 (R4) 保持 OS 零空间，并延拓成 \(\mathcal H\) 上的有界算子。无需假定无限平面的条件独立性或先行构造无限状态空间的 Markov 核。

## 3. 外腿半导数定理

写 \(D_\ell=I-T^\ell\)、\(D=I-T\)。

### 定理 R-A：一般两侧状态

对题面实际临界自由态中的任意 \(f,g\in\mathcal H\)，
\[
 \boxed{
 |(f,W_Fg)|
 \le {M\over\sqrt2}\left[
  \|D_\ell^{1/2}f\|\,\|g\|
  +\|f\|\,\|D_\ell^{1/2}g\|\right].
 }
 \tag{R9}
\]
因 \(D_\ell=D(1+T+\cdots+T^{\ell-1})\le\ell D\)，也有
\[
 |(f,W_Fg)|
 \le M\sqrt{\ell/2}\left[
  \|D^{1/2}f\|\,\|g\|
  +\|f\|\,\|D^{1/2}g\|\right].
 \tag{R10}
\]
这不是 \([T,Q]\) 表示，也不是某一条外腿的完整导数。

**证明。** 在有限截面中写 \(h_s=f_s/\psi_s\)、
\(k_s=g_s/\psi_s\)。由 \(p_\ell\) 对称、\(v\) 反对称，
\[
 (f,W_Fg)=\tfrac12\sum_{s,t}p_\ell(s,t)v(s,t)
       [\overline h_s k_t-\overline h_t k_s].
 \tag{R11}
\]
使用恒等式
\[
 \overline h_s k_t-\overline h_t k_s
 =(\overline h_s-\overline h_t)k_t
   +\overline h_t(k_t-k_s).
 \tag{R12}
\]
两次 Cauchy–Schwarz 分别给 (R9)，因为
\[
 \tfrac12\sum p_\ell|h_s-h_t|^2=(f,D_\ell f),
 \quad
 \sum p_\ell|h_t|^2=\|f\|^2,
 \tag{R13}
\]
而 \(k\) 同理。常数来自 \(\tfrac12\sqrt2\)。先按 §2 的有限相关极限传递，再由稠密性延拓。证毕。

这个证明显示：反射奇性产生的是两个端面的差。在拆开一般两个外部波函数时，它同时作用在两条外腿上。不能把乘法算子穿过 \(T\)，只保留一个形式上的外部能量差。

### 定理 R-B：真空一侧的实际二阶矩预算

令 \(u_F=W_F\Omega\)。则
\[
 \boxed{
 |(f,u_F)|^2
 \le{\langle F^2\rangle\over2}\,(f,D_\ell f).
 }
 \tag{R14}
\]
等价地，存在 \(q_\ell\in\mathcal H\) 满足
\[
 u_F=D_\ell^{1/2}q_\ell,\qquad
 \|q_\ell\|^2\le\tfrac12\langle F^2\rangle.
 \tag{R15}
\]
因此也有 \(u_F=D^{1/2}q\)，
\(\|q\|^2\le\ell\langle F^2\rangle/2\)。

**证明。** 在 (R11) 令 \(k=1\)：
\[
 (f,u_F)=\tfrac12\sum p_\ell v(\overline h_s-\overline h_t).
 \tag{R16}
\]
条件 Jensen 给 \(\sum p_\ell v^2\le\langle F^2\rangle\)。
于是 (R13) 和 Cauchy–Schwarz 给 (R14)。这把
\(D_\ell^{1/2}f\mapsto(f,u_F)\) 定义成其值域上的有界线性泛函。
连续延拓及 Riesz 定理给 (R15)。不是仅在闭包中的形式分解。证毕。

R-B 可对增长切向支持的有界 \(F\) 使用，常数是其实际二阶矩；
但若 \(\ell\)、普通矩或源系数随尺度增长，必须显式保留这些增长。
这里的 \(q_\ell\) 是 OS 向量，不保证有局域自旋实现。

### 真实间隙产生的衰减

令
\[
 c_m=\sup_{0\le\lambda\le1}\sqrt{1-\lambda}\,\lambda^m,
 \quad c_0=1,\quad
 c_m={ (2m)^m\over(2m+1)^{m+1/2}}
 \le(2em)^{-1/2}\quad(m\ge1).
 \tag{R17}
\]
于是任意整数 \(m,n\ge0\) 满足
\[
 |(T^mf,W_FT^ng)|
 \le M\sqrt{\ell/2}\,(c_m+c_n)\|f\|\|g\|.
 \tag{R18}
\]
可先把一部分间隙放入两侧状态：对 \(0\le r\le m\)、\(0\le s\le n\)，
将右侧换成
\[
 M\sqrt{\ell/2}\,(c_{m-r}+c_{n-s})
       \|T^rf\|\,\|T^sg\|.
 \tag{R19}
\]
这可与实际反射包范数界结合。它不要求插入本身已被识别为应力。

真空二点有更明确符号。两个同方向插入相隔 \(n\) 个空层时，
\[
 \langle F\,\tau_{(\ell+n)e_0}F\rangle
 =(\Omega,W_FT^nW_F\Omega)
 =-(u_F,T^nu_F)\le0,
 \tag{R20}
\]
并由 (R15) 得其绝对值至多
\[
 {\ell\langle F^2\rangle\over2}
       \sup_{0\le\lambda\le1}(1-\lambda)\lambda^n.
 \tag{R21}
\]
该真空符号不约束一般带外部自旋的矩元符号。

## 4. 半导数阶数在一般正转移类别中已经最优

下面只检验抽象正转移与反射奇条件，不宣称该 Markov 链是三维临界 Ising。

在 \(N\)-cycle 上，\(N\ge5\)，取
\[
 T_N=\tfrac12I+\tfrac14(S+S^*),\qquad
 \psi_s=N^{-1/2},\qquad
 \delta_N=\sin^2(\pi/N).
 \tag{R22}
\]
它是平稳可逆的懒惰随机游走，谱为
\(\cos^2(\pi k/N)\in[0,1]\)。
相应平稳路径 measure 对位点反射 RP（条件于中央状态），对中键反射 RP（正矩阵 \(T_N\)）；因此它确实属于所检验的正转移类别。

令长度一的反射奇边可观测量为
\[
 v(s,s+1)=\cos\!\left[{2\pi\over N}(s+\tfrac12)\right],\quad
 v(s+1,s)=-v(s,s+1),\quad v(s,s)=0.
 \tag{R23}
\]
其绝对值至多一。写 \(W(s,t)=T_N(s,t)v(s,t)\)，则直接计算
\[
 u_s=(W\psi)_s
 =-{\sin(\pi/N)\over2\sqrt N}\sin(2\pi s/N),
 \qquad (I-T_N)u=\delta_Nu,
 \tag{R24}
\]
\[
 \|u\|^2={\delta_N\over8},\qquad
 \mathbb E v^2={1\over4},\qquad
 \|(I-T_N)^{-1/2}u\|^2={1\over8}
                 ={\mathbb Ev^2\over2}.
 \tag{R25}
\]
故 R-B 的常数被精确饱和。任意 \(\alpha>1/2\) 都有
\[
 \|(I-T_N)^{-\alpha}u\|
 ={1\over\sqrt8}\delta_N^{1/2-\alpha}\longrightarrow\infty.
 \tag{R26}
\]
有界反射奇插入、固定 slab 宽度、正转移和有界二阶矩，不能独自给出一致的更高阶 primitive。

如只需要一般两态的半导数饱和，可以改取恒定有向边
\(v(s,s+1)=1\)。此时
\(W=(S-S^*)/4\) 在低 Fourier 简并块上大小为
\(\sqrt{\delta_N(1-\delta_N)}\)，而 \(W\Omega=0\)。
该版本也说明真空向量不检测全部反射奇插入。

## 5. 真正铁磁 Ising 的交换子障碍

考虑最近邻 Ising 模型在两轨 strip
\(\mathbb Z\times\{1,2\}\)，纵向耦合 \(K>0\)、横向 rung 耦合 \(J\ge0\)。
这不是原题三维模型；它用于检验“铁磁 RP 与局域反射奇性即可产生有界交换子”这一通用推断。

一层 \(s=(s_1,s_2)\) 的转移矩阵为
\[
 \mathsf T(s,t)=
 \exp[K(s_1t_1+s_2t_2)+\tfrac J2(s_1s_2+t_1t_2)].
 \tag{R27}
\]
R5 的论证给其严格正定，且每项严格正。记 Perron 值为 \(\lambda_0\)，
归一化 \(T=\mathsf T/\lambda_0\)。

取真实局域自旋可观测量
\[
 F(s,t)=s_1t_2-s_2t_1,\qquad |F|\le2.
 \tag{R28}
\]
它对全局自旋翻转为偶，对法向路径反转为奇，对交换两轨也为奇；
这是 off-diagonal tensor 型的反射性质。对角自旋对只是可观测量，
模型中没有加入对角相互作用。
令 \(M_i\) 为乘以 \(s_i\) 的对角矩阵，则实际插入矩阵
\[
       W=M_1TM_2-M_2TM_1.
 \tag{R29}
\]
虽然 \(M_1M_2=M_2M_1\)，它们与 \(T\) 不交换。

### 简并块与近简并的精确公式

在两维自旋奇扇区中取正交单位向量
\[
 g_A={|++\rangle-|--\rangle\over\sqrt2},\qquad
 g_B={|+-\rangle-|-+\rangle\over\sqrt2}.
 \tag{R30}
\]
它们是 \(T\) 的本征态，且
\[
 \lambda_A={2e^J\sinh(2K)\over\lambda_0},\qquad
 \lambda_B={2e^{-J}\sinh(2K)\over\lambda_0},
 \tag{R31}
\]
\[
   (g_A,Wg_B)=-{4\over\lambda_0},\qquad
   (g_B,Wg_A)={4\over\lambda_0}.
 \tag{R32}
\]
例如 \(++\) 到 \(+-\) 的 transfer 权重为一，而 \(F=-2\)；
四个交叉项相加即得 R32。它不包含小横耦合因子。

**在 \(J=0\)**，\(\lambda_A=\lambda_B\)，R32 非零。
若 \(W=[T,Q]\)，则其在同一本征空间内的矩元必须为零。
因此这里不存在任何矩阵 \(Q\)，不只是不存在局域或一致有界的 \(Q\)。

**在 \(J>0\)**，所有物理耦合严格正，任何解必满足
\[
 (g_A,Qg_B)
 ={(g_A,Wg_B)\over\lambda_A-\lambda_B}
 =-{1\over\sinh(2K)\sinh J},
 \tag{R33}
\]
从而
\[
 \boxed{\quad\|Q\|\ge{1\over\sinh(2K)\sinh J}
                    \longrightarrow\infty\quad(J\downarrow0).\quad}
 \tag{R34}
\]
这提供了缺失一致性的显式代价。用 \(H=-\log T\) 代替 \(T\)，
相同简并障碍仍在，近简并能量差的大小恰为 \(2J\)。

### 真空向量为零，但自旋混合矩非零

在自旋偶扇区
\[
 e_A=(|++\rangle+|--\rangle)/\sqrt2,\qquad
 e_B=(|+-\rangle+|-+\rangle)/\sqrt2
\]
上，直接有 \(We_A=We_B=0\)。Perron 真空属于该扇区，故
\[
                     W\Omega=0.
 \tag{R35}
\]
普通分离的 \(F\)-\(F\) 二点甚至恒为零，仍不能删除一般矩元。

在 \(J=0\) 设 \(t=\tanh K\)。此时真空四个配置分量皆为 \(1/2\)，
\[
 (M_1+M_2)\Omega=\sqrt2\,g_A,\qquad
 (M_1-M_2)\Omega=\sqrt2\,g_B,
\]
\[
 \boxed{
 ((M_1+M_2)\Omega,T^mWT^n(M_1-M_2)\Omega)
       =-2(1-t^2)t^{m+n}\ne0.
 }
 \tag{R36}
\]
这是两组实际线性自旋源夹着真实局域 \(F\) 的相关，不是任意不可达 Hilbert 态。
因此 vacuum-to-state 结论不能替代 Ward 所要求的一般混合插入结论。

两轨例并不排除三维临界模型中特殊的应力 Ward 构造。
它排除的是只从反射奇性、铁磁正性、有限支持以及乘法交换性推出该构造。

## 6. 若要完整导数，必须额外证明什么

### 真空向量的最弱谱条件

令 \(\mu_u\) 是 \(u\) 对 \(T\) 的谱测度。存在有界范数的向量
\(q\) 使 \(u=(I-T)q\)，当且仅当
\[
 \mu_u(\{1\})=0,\qquad
 \int_{[0,1)}{d\mu_u(\lambda)\over(1-\lambda)^2}<\infty.
 \tag{R37}
\]
等价的 form 判据是
\[
 |(f,u)|\le C\|(I-T)f\|\quad\hbox{对全部 }f.
 \tag{R38}
\]
证明由谱定理，或在 \(\operatorname{Ran}(I-T)\) 上应用 Riesz 定理。
R14 只提供平方根对应的逆一阶谱矩。R25–R26 表明缺少的逆二阶矩不能由其自动产生。
即使 R37 成立，也未给出 \(q\) 的局域自旋实现或源系数预算。

### 一般交换子的有限维判据

设 \(T=\sum_\lambda\lambda P_\lambda\)，\(W^*=-W\)。
有限维时存在 \(W=[T,Q]\) 当且仅当
\[
                  P_\lambda W P_\lambda=0\quad\hbox{对每个 }\lambda.
 \tag{R39}
\]
可取自伴 \(Q\) 的非对角块为
\[
 P_\lambda QP_\mu={P_\lambda WP_\mu\over\lambda-\mu}
 \quad(\lambda\ne\mu).
 \tag{R40}
\]
其最小 Hilbert–Schmidt 范数平方为
\[
 \sum_{\lambda\ne\mu}
 {\|P_\lambda WP_\mu\|_{\rm HS}^2\over|\lambda-\mu|^2}.
 \tag{R41}
\]
真实无限截面问题更需要近简并块的一致控制；仅知道 \(W\) 反对称不提供 R39–R41。
R32–R34 是对这些准确条件的有限 Ising 检验。

## 7. 对 SCT 应力偶极的实际影响

[特殊共形主稿](special-conformal-flux.md) 已把 canonical Ward 前提下的障碍归约到
\[
 \mathfrak P_b^a(R;F_a)
 =\sum_x k^{b,R}_{ij}(ax)
       \left\langle Q_{ij}^a(x)F_a\right\rangle,
 \qquad
 k^{b,R}_{ij}(z)
 =2\eta_R(|z|)|z|^2(b\cdot n)(n_in_j-\delta_{ij}/3).
 \tag{R42}
\]
这里没有额外 \(a^3\)。本稿的直接用途是审核一个实际局域张量分量或 remainder
满足哪一类反射插入估计，并保留其外部源，而非直接把 R42 设为导数。

如果某个有界局域张量分量确实满足 R3，slab 宽度固定，
且两组外部包的反射范数在宏观间隙下有界，R18 给其单点混合插入
\(O(a^{1/2})\)。这是实际估计，却远未支付维数三应力求和的 \(O(a^{-3})\) 项数。
对增长支持的源，R14 的 \(\ell\langle F^2\rangle\) 也必须保留。
全壳的奇性不能当作固定宽度、固定范数的局域奇性。

此外，单一法向平面必须真正分隔相应外部包与 slab；
任意外部点配置不能无检查地套用同一个两腿表示。
反射奇性质也不自动覆盖对角无迹张量分量，或给出整个立方张量的相容应力归一化。

因此本批选择的下一项实际输入应是：为已明确的 \(Q^a\) 或迹/virial 余项，
证明比 R14 强的实际低能谱矩、受控的 R40 型外部矩元除法，
或直接证明 R42 的有符号抵消。反射正性已经给出的半导数不足以承担这个步骤。

## 8. 来源、独立推导与有限检查

- 必读入口、完整题面、input README、AGENTS.md、七点星、未闭合估计、
  SCT 应力偶极主稿均完整读取；未读取 AGENTS2，其他 unit 只读。
- peer 3.3.5
  [normal-regularity.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/normal-regularity.md)，
  blob fb1db4536b7a17c4698878e08b095524958397c1。
  核读 §2–3 的两种 RP、正收缩和真实法向差分证明；本稿只采用这一范围，
  不把高阶点态正则性链或固定幂极限作为本稿前提。
- peer 3.3.5
  [tensor-spectral-response.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/tensor-spectral-response.md)，
  blob d650d3abbe6e2ca50ee58f7e34ea6163df4fa977。
  完整读取，用于辨别已有的 OS primitive 与普通方差、源局域性缺口；
  HQ、融合衰减和实际 Gram 的长依赖链未在本稿复核或作为定理输入。
- R9–R16、真实 Ising strip 的 R31–R36 在本分支独立推导。
  root 独立建议的正 cycle 低 Fourier 检验，与本分支找到的精确真空饱和
  R23–R26 相容。这里不主张半导数估计的历史优先权。
- [reflection_stress_gap.py](../check/reflection_stress_gap.py)
  对 13 组有理参数精确检查 Ising strip 的局域插入、奇偶扇区、
  简并块、全正耦合的范数下界及真实自旋源矩元；
  6 个有限 cycle 检查仅验证显示的三角公式，不拟合临界指数。
  为保持有理算术，strip 脚本把 transfer 与 insertion 同除以 \(4\cosh^2K\)，其 odd_eigenvalues 字段可能大于一，并非正文 Perron 归一化正收缩的谱；共同正标量重缩放不改变简并障碍与交换子原函数范数下界，JSON 已明确记录两种规范及字段范围。
  [结果](../check/reflection_stress_gap.json) 全部通过。

当前结论不依赖 numerical spectrum、CFT unitarity、算符 matching，
也没有从辅助 Markov 反例推出目标模型的否定。

weyl_contact 分支的[独立复核](review-reflection-stress-gap.md)已完整核验
实际 strip 到自由态的算子转移、半导数常数与值域、cycle 等号、
近简并 Ising 块及真实自旋源的可达性；没有发现需修订的正确性问题。
