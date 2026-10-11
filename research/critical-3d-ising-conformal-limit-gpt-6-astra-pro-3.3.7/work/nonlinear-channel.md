# 非线性平面预测的慢谱与低阶隐藏通道

Ising **3.3.7**，batch **011**，2026-10-11 UTC。作者：`/root/nonlinear_channel011`。完整题面仍 **OPEN**。

**形成与审查状态。** 下文平面热浴、谱推论和两个校准模型由本作者形成；§3 的棋盘条件方差引理由 root 提供并经作者逐项核证，是明确的共同形成贡献。实际平面影响平方和输入属于另一个作者的 [surface-influence](surface-influence.md)，其冻结主稿及交接已全文核读，不计作本稿新证明。本文不能由这些贡献者自行给予独立审查票。NC 作者稿待非贡献者独审；SI 的独审状态以其单独的正式审查文件为准。

## 1. 结果、前提和准确范围

本文保留一个原模型条件结论，以及两个用来检验推论强度的完整有限模型。

在尚未证明的 H2 下，[LS](linear-screening.md) 已证明：固定非零实
\(f\in C_c^\infty(\{t>0\}\times\mathbb R^2)\)，原临界无限自由态中的
\[
 U_a=\Phi_a(f),\qquad
 M_a=E[U_a\mid\mathcal B],\qquad
 L_a=P_{\mathcal L}U_a,\qquad
 N_a=M_a-L_a
 \tag{NC1}
\]
满足
\[
 \|N_a\|_2^2\longrightarrow R_\Delta(f)>0 .
 \tag{NC2}
\]
这里 \(\mathcal B\) 是**全部微观平面自旋**的 sigma-field，
\(\mathcal L\) 是这些单自旋的实闭线性包；本文的 \(L_a\) 是预测变量，不是 LS 中用同一字母表示的预测能量。

新增的噪声结论是：采用 SI 的实际边界影响界以后，\(N_a\) 的能量落在原平面边缘法的**单点热浴慢谱**中。其 Dirichlet 能量趋于零，而且在
\[
 t_a=o(a^{-\gamma}),\qquad
 \gamma=\min\{2\Delta-1,\ 2-2\Delta\}>0
 \tag{NC3}
\]
的时间上，保留全部极限预测能量 \(R_\Delta(f)\)。这是一个原微观边界信息的缓慢松弛结论。它没有把辅助热浴时间认作 Euclidean 法向坐标，也没有给原三维全自旋 Glauber 动力学的临界指数。

若另外假定 bulk 法则极限 Gaussian，LS46 又使这部分慢信息对每个固定有限光滑 trace 的固定连续或多项式响应渐近正交。本文证明这两件事可以同时成立于完全明确的铁磁有限模型序列。单调性、低单点影响、低阶微观多项式通道以及趋零 Dirichlet 能量，均不能单独替代缺失的连续边界信息传递估计。

H2、固定纯幂的原场全实网格收敛、全部混合矩、非 Gaussian 性、完整 OS 和 Möbius 协变均没有在此得到证明或否定。

### 1.1 采用的两个新旧接口

H2 的精确内容与 LS 相同：固定 \(c>0\)、\(1/2<\Delta<1\)，对每一对实紧支撑光滑 bulk 测试及所有实 \(a\downarrow0\)，两点协方差收敛到归一化 Riesz 核。它不是已经证明的临界指数假设。

LS36 给出显式平面变量
\[
 Z_a=c\,a^{2-\Delta}\sum_{z\in\mathbb Z^2}p_f(az)\sigma_{(0,z)},
 \qquad
 \varepsilon_a:=\|L_a-Z_a\|_2\longrightarrow0,
 \tag{NC4}
\]
其中
\[
 p_f(z)=\int_{t>0}\int_{\mathbb R^2}
 f(t,w)\frac{1-\Delta}{\pi}
 \frac{t^{2-2\Delta}}{(t^2+|z-w|^2)^{2-\Delta}}\,dw\,dt .
 \tag{NC5}
\]
它光滑且衰减为 \(O((1+|z|)^{-(4-2\Delta)})\)，因而属于 \(L^1\cap L^2\)。LS 没有给 \(\varepsilon_a\) 的收敛速率。

SI 的输入按其全差约定写为
\[
 \sum_{z\in\mathbb Z^2}
 E_\pi |D_zM_a|^2
 \le C_f a^{2\Delta-1},\qquad
 D_zF=F(\tau^{z,+})-F(\tau^{z,-}),
 \tag{NC6}
\]
其中 \(\pi\) 是原临界态在实际平面上的边缘法。该结果使用原模型的条件半空间乘积、DSS 边界比较和 H2，并对 signed \(f\) 用非负光滑包络支付绝对值。本文不重新形成或重新归属其影响证明。

## 2. 实际平面边缘法的热浴形式

写 \(\tau_z=\sigma_{(0,z)}\)、
\(\mathcal B_z=\sigma(\tau_y:y\ne z)\)，并令
\[
 K_zF=E_\pi[F\mid\mathcal B_z],\qquad
 m_z=E_\pi[\tau_z\mid\mathcal B_z],\qquad
 v_z=1-m_z^2 .
 \tag{NC7}
\]
条件化的是其余全部平面自旋；两侧 bulk 自旋已经按原平衡态平均。因此这不是在平面上另放一个最近邻二维 Ising 模型。

在 \(L^2(\pi)\) 上定义
\[
 \mathcal E_P(F,G)
 =\sum_z\langle (I-K_z)F,(I-K_z)G\rangle_\pi,\qquad
 \mathcal D_P=\{F\in L^2(\pi):\mathcal E_P(F,F)<\infty\}.
 \tag{NC8}
\]
极化在有限能量域上由 Cauchy--Schwarz 收敛。采用半差
\(\delta_zF=D_zF/2\)，二值条件法逐点给出
\[
 \mathcal E_P(F,F)
 =\sum_z E_\pi[v_z(\delta_zF)^2]
 =\frac14\sum_zE_\pi[v_z(D_zF)^2].
 \tag{NC9}
\]
各站点的更新时钟速率为一，包含更新后保留原值的事件；没有额外的二倍或总体积时钟因子。

### 命题 NC1：形式、有限能量和半群

\(\mathcal E_P\) 是稠密、闭、保守的对称 Dirichlet 形式，其非负自伴算子记为 \(A_P\)，半群记为 \(P_t=e^{-tA_P}\)。在有限平面 cylinder 函数上，
\[
 A_PF=\sum_z(F-K_zF),
 \tag{NC10}
\]
只有该函数所依赖的有限站点有贡献。并且
\[
 \kappa\le v_z\le1\quad\pi\hbox{-a.s.},\qquad
 \kappa=\operatorname{sech}^2(6\beta_c)>0.
 \tag{NC11}
\]

**证明。** 每个 \(K_z\) 都是 \(L^2\) 正交投影。有限 cylinder 函数只在有限站点有非零投影差，故域稠密。若 \(F_n\) 在
\(\|F\|_2^2+\sum_z\|(I-K_z)F\|_2^2\)
的范数下为 Cauchy，先取其 \(L^2\) 极限，再逐分量使用 \(I-K_z\) 的有界性和 Fatou，即得极限仍在域中且按形式范数收敛。这证明闭性。

对每个 1-Lipschitz 正常收缩 \(C\)，在给定 \(\mathcal B_z\) 后取两份条件独立自旋，
\[
 \operatorname{Var}(C(F)\mid\mathcal B_z)
 =\tfrac12E[(C(F)-C(F'))^2\mid\mathcal B_z]
 \le \operatorname{Var}(F\mid\mathcal B_z).
 \]
求和给 Dirichlet 性质；常数一的能量为零。闭形式的表示可直接由最小化
\(\|F-G\|_2^2+\lambda\mathcal E_P(F,F)\)
得到自伴 resolvent，再由谱定理得到 \(P_t\)。当 \(0\le G\le1\) 时截断到 \([0,1]\) 同时减小两项，所以 resolvent 及其半群保持这个区间，常数一不变。这给保守 Markov 半群。对 cylinder \(F\)，形式配对只剩有限和，正交投影的自伴性给 NC10。

最后，原最近邻单点 DLR 给定其余**全部三维自旋**后的条件均值位于
\([-\tanh(6\beta_c),\tanh(6\beta_c)]\)。再条件到较小的 \(\mathcal B_z\)，塔式期望保留这个区间，故 \(1-m_z^2\ge\kappa\)。这也保证翻转及半差在 \(L^2(\pi)\) 等价类上良定义。这里不需要半群的谱隙、混合速率或 plane 边缘法的有限程性。\(\square\)

形式的基本构造沿用已经核读的 [semigroup-stein §2、§5](semigroup-stein.md) 及其[完整独立审查](../msg/semigroup-stein-review.md)的投影形式方法；这里把条件投影改为真实平面边缘法并重新证明。没有采用该旧稿的 Poisson/Stein 权重、四阶恒等式或选中时间结论。

### 命题 NC2：光滑 trace 的精确能量

平面平移不变性使 \(\bar v=E_\pi v_z\) 与 \(z\) 无关。任意实 \(\ell^1\) 平面系数 \(b\) 满足
\[
 \mathcal E_P\!\left(\sum_zb_z\tau_z\right)
 =\bar v\sum_zb_z^2,\qquad \kappa\le\bar v\le1.
 \tag{NC12}
\]
因而对固定实 Schwartz \(h\)，
\[
 \mathcal E_P(T_a(h))
 =c^2\bar v\,a^{4-2\Delta}\sum_zh(az)^2
 =c^2\bar v\,a^{2-2\Delta}
       \left(\int_{\mathbb R^2}h(z)^2\,dz+o(1)\right),
 \tag{NC13}
\]
其中 \(T_a(h)=ca^{2-\Delta}\sum_zh(az)\tau_z\)。同式对 NC5 的 \(p_f\) 成立，特别
\[
 \mathcal E_P(Z_a)=O_f(a^{2-2\Delta}).
 \tag{NC14}
\]

**证明。** 有限系数和的半差恰为 \(b_z\)，NC9 给等式。对 \(\ell^1\) 和，截断在 \(L^2\) 及系数 \(\ell^2\) 中收敛，闭性延拓等式。NC13 是二维 Riemann 和；NC5 的光滑性及平方可积的多项式尾给相同 Riemann 和结论。这一能量计算不需要 H2；H2 用于另外的方差及预测极限。\(\square\)

## 3. 原平面线性空间上的一致形式上界

本节引理由 **root 提供**，本作者核证后纳入。它支付了从 LS 的 \(L^2\) 近似到定性 Dirichlet 近似的额外一步。

### 命题 NC3：棋盘条件方差

对每个有限实平面系数向量 \(b\)，
\[
 \left\|\sum_zb_z\tau_z\right\|_2^2
 \ge \frac{\kappa}{2}\sum_zb_z^2,\qquad
 \mathcal E_P\!\left(\sum_zb_z\tau_z\right)
 \le\frac2\kappa\left\|\sum_zb_z\tau_z\right\|_2^2.
 \tag{NC15}
\]
第二式延拓至整个 \(\mathcal L\)：每个 \(F\in\mathcal L\) 属于 \(\mathcal D_P\)，且
\[
 \mathcal E_P(F)\le\frac2\kappa\|F\|_2^2.
 \tag{NC16}
\]

**证明。** 把系数支撑按 \(z_1+z_2\) 的奇偶分成 \(S_{\rm e},S_{\rm o}\)。固定其中一色 \(S\)，条件于 \(S\) 外的全部三维自旋。这是有限独立集，内部没有最近邻边；原有限集 DLR 条件法是单自旋条件法的乘积。条件方差等于
\(\sum_{z\in S}b_z^2(1-\tanh^2 h_z)\)，而 \(|h_z|\le6\beta_c\)。全方差公式遂给
\[
 \operatorname{Var}_\mu\!\left(\sum_zb_z\tau_z\right)
 \ge\kappa\sum_{z\in S}b_z^2 .
 \]
两色取最大值，至少为总和的一半。自旋翻转不变性使有限线性和均值为零，故方差是其 \(L^2\) 范数平方。再用 NC12 及 \(\bar v\le1\) 得 NC15。

若有限线性和 \(F_n\to F\) 于 \(L^2\)，将 NC15 用于差 \(F_n-F_m\)，得到它们在形式范数下亦为 Cauchy。闭性给 NC16。这里也说明系数在 \(\ell^2\) 中有唯一极限，但没有要求由该 \(\ell^2\) 极限直接重建未控制的逐点自旋和。\(\square\)

特别，LS36 真正给出
\[
 \mathcal E_P(L_a-Z_a)\le\frac2\kappa\varepsilon_a^2\longrightarrow0.
 \tag{NC17}
\]
若没有 NC15，单纯的 \(L^2\) 收敛不能推出 NC17；把这个有界形式引理省略会留下真实缺口。

## 4. 非线性预测的慢谱定理

取原临界无限自由态、NC1 的固定严格上半源，并采用 H2、LS 和 NC6 的 SI 输入。定义
\[
 W_a=M_a-Z_a,\qquad \gamma=\min\{2\Delta-1,2-2\Delta\}.
 \tag{NC18}
\]

### 定理 NC4：能量、谱尾与记忆

以下结论沿**全部实网格** \(a\downarrow0\) 成立。

1. 原非线性预测 \(N_a\) 属于 \(\mathcal D_P\)，且
   \[
   \mathcal E_P(W_a)\le C_f a^\gamma,\qquad
   \mathcal E_P(N_a)^{1/2}
   \le C_f a^{\gamma/2}+\sqrt{2/\kappa}\,\varepsilon_a
   \longrightarrow0 .
   \tag{NC19}
   \]
2. 令 \(\Pi_{[\lambda,\infty)}\) 是 \(A_P\) 的谱投影。任意
   \(\lambda_a>0\) 满足 \(a^\gamma/\lambda_a\to0\)，则
   \[
   \|\Pi_{[\lambda_a,\infty)}N_a\|_2
   \le\varepsilon_a+\sqrt{C_f a^\gamma/\lambda_a}
   \longrightarrow0.
   \tag{NC20}
   \]
   因而任选 \(0<\eta<\gamma\)，阈值 \(\lambda_a=a^\eta\) 趋零时，低于该阈值的谱质量仍趋于 \(R_\Delta(f)\)。
3. 任意 \(t_a\ge0\) 满足 \(t_a a^\gamma\to0\)，则
   \[
   \boxed{\quad
   \langle N_a,P_{t_a}N_a\rangle_\pi
   \longrightarrow R_\Delta(f)>0 .
   \quad}
   \tag{NC21}
   \]
   若用平稳热浴耦合表示，这等价于
   \(E[(N_a(\tau_{t_a})-N_a(\tau_0))^2]\to0\)。

**证明。** NC9、\(v_z\le1\) 和 SI 给
\(\mathcal E_P(M_a)\le C_fa^{2\Delta-1}\)。
NC14 及形式半范数的三角不等式给
\[
 \mathcal E_P(W_a)^{1/2}
 \le C_fa^{(2\Delta-1)/2}+C_fa^{1-\Delta}
 \le C'_fa^{\gamma/2},\quad 0<a\le1.
 \]
NC17 和 \(N_a=W_a-(L_a-Z_a)\) 给 NC19。两个正指数的使用都不可省略。

谱定理直接给
\[
 \|\Pi_{[\lambda,\infty)}W_a\|_2^2
 \le\lambda^{-1}\mathcal E_P(W_a).
 \]
谱投影是 \(L^2\) 收缩，而 \(\|N_a-W_a\|_2=\varepsilon_a\)，得到 NC20。

再令 \(Q_t=(I-P_t)^{1/2}\)。因为 \(A_P\ge0\)，
\(\|Q_t\|_{2\to2}\le1\)，且 \(1-e^{-t\lambda}\le t\lambda\)。因此
\[
 \begin{split}
 \langle N_a,(I-P_t)N_a\rangle_\pi^{1/2}
 &=\|Q_tN_a\|_2\\
 &\le\varepsilon_a+\|Q_tW_a\|_2\\
 &\le\varepsilon_a+\sqrt{t\,\mathcal E_P(W_a)}
 \le\varepsilon_a+\sqrt{C_ft a^\gamma}.
 \end{split}
 \tag{NC22}
\]
用 LS 的 \(\|N_a\|_2^2\to R_\Delta(f)\) 即得 NC21。平稳 Markov 配对的平方差为 NC22 左侧平方的二倍。\(\square\)

NC21 的时间范围比直接把 NC19 代入 \(t\mathcal E_P(N_a)\) 更强：它不要求 \(t_a\varepsilon_a^2\to0\)。原因是先在同一个半群下用 \(L^2\) 收缩比较 \(N_a\) 与 \(W_a\)，再对有显式能量预算的 \(W_a\) 作时间估计。没有为 LS36 虚构速率。

### 推论 NC5：不存在只留下线性慢模的统一谱隙

设 \(\mathcal H_{\rm odd}\) 为全局翻转下的奇 \(L^2(\pi)\) 函数空间。上述条件下，不存在 \(c_0>0\) 使所有
\[
 F\in\mathcal D_P\cap\mathcal H_{\rm odd}\cap\mathcal L^\perp
 \]
都满足
\[
 \mathcal E_P(F)\ge c_0\|F\|_2^2.
 \tag{NC23}
\]

**证明。** \(M_a,L_a,N_a\) 都是奇函数，且 \(N_a\perp\mathcal L\)。NC2、NC19 使 \(N_a\) 的 Rayleigh 商趋零，直接排除 NC23。\(\square\)

这是对原模型的一项条件谱限制。去掉“奇”或“均值零”会让常数函数产生无意义的零能量反例；本结论明确排除了这个平凡情形。它是限制到该函数子空间的 Rayleigh 商断言，不声称 \(\mathcal L^\perp\) 在 \(A_P\) 下不变。

### 4.1 Gaussian bulk 分支的准确含义

若再假定 LS46 所需的 Gaussian bulk 法则极限，则对每个固定有限 Schwartz 平面向量 \(\mathbf T_a\) 与固定有界连续或多项式 \(H\)，
\[
 E[N_aH(\mathbf T_a)]\longrightarrow0,
 \tag{NC24}
\]
同时 NC21 成立。于是潜在 Gaussian 分支所要求的隐藏通道可以是**慢的非线性边界信息**，并不必是热浴的高频噪声。

NC24 没有对 \(a\)-依赖 decoder 一致；NC20 也没有把低热浴谱空间识别成连续 trace 的 Wiener chaos。要由这些结果推出非 Gaussian 性，需要新的原模型结论把该慢谱的信息送入有限光滑 trace 的响应中，或直接送入 bulk connected correlation。以下两个精确模型检查说明这些接口不是一般概率论的自动结论。

## 5. 一个真实最近邻有限域：三次通道经过 CLT 后仍然隐藏

本节温度为任意固定有限 \(\beta>0\)，也可代入真实的 \(\beta_c\)。图是 \(\mathbb Z^3\) 的**实际诱导自由域**，不是人为增加的非最近邻耦合；但其副本序列不是原无限临界态，也没有 H2。

### 5.1 十四点反射域与精确条件法

在坐标 \((t,y,z)\) 中，取平面端点
\[
 D=\{(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)\}.
 \]
上半部分含中心 \(u^+=(1,0,0)\) 及端点上方的四个点
\((1,\pm1,0),(1,0,\pm1)\)；下半部分是其反射，中心为 \(u^-=(-1,0,0)\)。共十四点，所有实际最近邻边耦合为 \(\beta\)，域外自由。

每个中心到每个平面端点恰有一条两步路径，中间自旋无其他边；不同端点不相邻。消去一个两步路径的中间自旋，得到
\[
 \sum_{\eta=\pm1}e^{\beta\eta(s+\tau)}
 =C_\beta e^{Js\tau},\qquad
 \tanh J=(\tanh\beta)^2,\quad J>0,
 \tag{NC25}
\]
其中 \(C_\beta\) 与 \(s,\tau\) 无关。可由 \(s\tau=\pm1\) 两种情况直接核对。故原十四点域在 \(u^\pm,\tau_1,\ldots,\tau_4\) 上的边缘法就是等耦合 \(J\) 的 \(K_{2,4}\) 法。

令 \(S=\sum_{i=1}^4\tau_i\)。其平面边缘法和中心条件均值为
\[
 \nu_J(\tau)=Z_J^{-1}\cosh^2(JS),\qquad
 m(\tau)=E[u^\pm\mid\tau]=\tanh(JS),
 \quad
 Z_J=\sum_{\tau\in\{\pm1\}^4}\cosh^2(JS).
 \tag{NC26}
\]
给定全部四个平面端点，上半部分（中心及其四个中间点）与下半部分条件独立；分别消去中间点后，两个中心的条件法也是乘积。所有十六种边界配置严格有正概率，边缘法在任意端点置换下不变。

### 命题 NC6：严格三次余量

最优完整平面线性预测为 \(\ell=\lambda_JS\)，其中
\[
 \lambda_J=\frac{E_{\nu_J}[mS]}{E_{\nu_J}S^2}.
 \]
令 \(n=m-\lambda_JS\)。则 \(n\perp\tau_i\) 对全部四个 \(i\) 成立，并且
\[
 v_J:=E_{\nu_J}n^2>0.
 \tag{NC27}
\]
更准确地，令 \(T=\sum_{1\le i<j<k\le4}\tau_i\tau_j\tau_k\)，则
\[
 m=a_JS+d_JT,\qquad
 a_J=\frac{\tanh4J+2\tanh2J}{8},\qquad
 d_J=\frac{\tanh4J-2\tanh2J}{8}
 =-\frac{(\tanh2J)^3}{4(1+\tanh^22J)}<0.
 \tag{NC28}
\]
因此 \(n\) 是精确的、次数至多三的奇微观多项式。

**证明。** 全支撑使平面 Gram 矩阵正定。最优系数在四端点置换下不变，故必为共同系数 \(\lambda_J\)。对称奇函数 \(m\) 的 Walsh 展开只可能有一、三次对称项。可在 \(S=4\) 与 \(S=2\) 的配置上分别解出 NC28：此时 \(T=4\) 与 \(T=-2\)，\(S=0\) 时两者都为零，负总自旋情形由奇性给出。双角公式给 \(d_J<0\)。

如果 \(v_J=0\)，全支撑迫使 \(\tanh(JS)=\lambda_JS\) 在全部配置成立，从 \(S=4,2\) 得 \(\tanh4J=2\tanh2J\)，与 \(J>0\) 时的严格双角不等式矛盾。\(\square\)

一个可直接核对的正余量公式是
\[
 \begin{split}
 Z_J&=2\cosh^2(4J)+8\cosh^2(2J)+6,\\
 v_J&=
 \frac{2\cosh^2(4J)\cosh^2(2J)
       [\tanh4J-2\tanh2J]^2}
 {Z_J[\cosh^2(4J)+\cosh^2(2J)]}>0.
 \end{split}
 \tag{NC29}
\]
证明只需按 \(|S|=4,2,0\) 分组。若其概率为 \(w_4,w_2,w_0\)，线性回归残差是
\[
 \frac{w_4w_2(\tanh4J-2\tanh2J)^2}{4w_4+w_2}.
 \]
代入 \(w_4=2\cosh^2(4J)/Z_J\)、\(w_2=8\cosh^2(2J)/Z_J\) 就是 NC29。

### 5.2 独立副本与真实光滑平面采样

把十四点域按切向向量 \(4j\) 平移，
\(j\in\{0,\ldots,m-1\}^2\)。不同副本最近点距离至少二，因而其并集仍是诱导自由域且不同副本独立。写 \(r_j=j/m\)、\(a_m=1/(4m)\)，固定平面端点偏移 \(d_i\in\{(\pm1,0),(0,\pm1)\}\)。定义
\[
 \begin{split}
 U_m^\pm(g)&=\frac1m\sum_jg(r_j)u_j^\pm,\\
 T_m(h)&=\frac1m\sum_j\sum_{i=1}^4
                h(r_j+a_md_i)\tau_{j,i},\\
 M_m(g)&=\frac1m\sum_jg(r_j)m(\tau_j),\\
 L_m(g)&=\frac{\lambda_J}{m}\sum_jg(r_j)S_j,\qquad
 N_m(g)=\frac1m\sum_jg(r_j)n(\tau_j).
 \end{split}
 \tag{NC30}
\]
测试可取实 \(C_c^\infty((0,1)^2)\)，有限多个测试同时使用。

### 命题 NC7：高斯极限、完整线性最优性及隐藏量词

\(M_m\) 是实际完整微观平面条件均值，\(L_m\) 是其全部单自旋线性空间的最佳预测，且
\[
 \|L_m(g)-\lambda_JT_m(g)\|_2=O_g(m^{-1}),\qquad
 \|N_m(g)\|_2^2\longrightarrow v_J\int g^2>0
 \tag{NC31}
\]
对非零 \(g\) 成立。每个有限 \(U_m^\pm,T_m,N_m\) 向量联合收敛到 centered Gaussian 向量，其全部固定混合矩也收敛。极限 \(N(g)\) 与整族有限光滑 trace 联合独立。因此对每个固定有限 trace 向量及固定有界连续或多项式 \(H\)，
\[
 E[N_m(g)H(T_m(h_1),\ldots,T_m(h_k))]\longrightarrow0.
 \tag{NC32}
\]

**证明。** 独立副本及每个副本的条件乘积给 \(M_m\)；不同副本的自旋协方差为零，NC6 的逐副本线性最优性给 \(L_m\)。光滑性使
\(h(r_j+a_md_i)-h(r_j)=O_h(m^{-1})\)。
每个副本内只有四项，副本之间独立且均值为零；平方后求和得到 NC31 第一式。第二式是独立方差相加及 Riemann 和。

给任意有限向量作实线性组合，可写为
\(m^{-1}\sum_jX_{m,j}\)，其中独立、centered 的 \(X_{m,j}\) 一致有界。固定 Fourier 参数下，单项特征函数的 Taylor 展开及对数展开给
\[
 \log E e^{itX_{m,j}/m}
 =-\frac{t^2}{2m^2}EX_{m,j}^2+O_t(m^{-3}),
 \]
一致误差求和为 \(O_t(m^{-1})\)。协方差的 Riemann 和收敛，证明 Gaussian 极限。任意固定阶的矩展开中，含只出现一次的副本指标的项为零；其余指标划分给一致高阶矩界。阶数至少三的单副本累积量经归一化求和为 \(O(m^{2-k})\)，趋零；配对项给 Gaussian 混合矩。

每个副本 \(E[n\tau_i]=0\)，故 \(N_m\) 与每个实际采样 trace 的协方差已经精确为零。Gaussian 联合极限使它们独立。刚才的高阶界给 NC32 对有界连续及固定多项式的统一可积性。\(\square\)

当 \(g\ge0\) 时 \(M_m(g)\) 对每个边界自旋单调增加。每个单点全差至多 \(C_g/m\)，所以最大单点影响趋零。\(N_m\) 是次数至多三的微观多项式，并非连续 Gaussian trace 的三阶 Wiener chaos；局部三次项的归一化和生成了额外的 Gaussian 极限变量。

### 5.3 单点热浴噪声的精确控制

在每个副本的真实边缘法 \(\nu_J\) 上定义四站点单位时钟热浴生成元
\[
 A_0=\sum_{i=1}^4(I-K_i).
 \]
每项是正交投影，故 \(0\le A_0\le4I\)。副本乘积热浴中，加性函数保持加性，谱定理给
\[
 \begin{split}
 \mathcal E_m(N_m(g))&\le4\|N_m(g)\|_2^2,\\
 \langle N_m(g),e^{-tA_m}N_m(g)\rangle
 &\ge e^{-4t}\|N_m(g)\|_2^2 .
 \end{split}
 \tag{NC33}
\]
这已足够说明有界 Dirichlet 能量与固定时刻噪声稳定性不会消除 NC32 的隐藏信息。这里能量一般不趋零，所以下一个模型另校准原模型 NC19 的更强性质。

**准确限制。** NC30 的 bulk 中心物理高度为 \(a_m\)，趋近零；域由互不相连的固定小块组成，其极限 covariance 为二维白噪声型。没有原题的严格正 macroscopic 高度、三维 Riesz H2 或指定无限 Gibbs 态。因此本例只是否定一般推论接口，并非原完整命题的反例。

## 6. 趋零 Dirichlet 的铁磁校准：四组 Curie--Weiss 副本

本节给一个进一步的完整有限二体铁磁模型。它保持实际边缘法的单点单位时钟，并且所有点的相互作用行和一致有界；相互作用图是均值场图，**不属于原最近邻几何**。其用途是检查“隐藏预测已经很慢”能否自动排除 Gaussian bulk 极限。

### 6.1 模型、行和及精确条件均值

固定 \(K>1,J>0\)。一个块含边界自旋
\(\tau_{i,k}\)，\(1\le i\le4,\ 1\le k\le r\)，以及上下中心 \(u^\pm\)。Gibbs 指数为
\[
 \frac K{2r}\sum_{i=1}^4
          \left(\sum_{k=1}^r\tau_{i,k}\right)^2
 +\frac Jr(u^++u^-)\sum_{i,k}\tau_{i,k}.
 \tag{NC34}
\]
平方中的对角项是常数；每组内不同点的二体耦合为 \(K/r\)，中心到每个边界点的耦合为 \(J/r\)。全部二体耦合非负，零外场，有限自由图全支撑。边界点的行耦合和至多 \(K+2J\)，中心的行和为 \(4J\)，故有一个与 \(r\) 无关的有限能量常数。

令
\[
 s_i=r^{-1}\sum_{k=1}^r\tau_{i,k},\qquad
 V_r=\sum_{i=1}^4s_i.
 \]
给定边界，两个中心独立且
\[
 m_r=E[u^\pm\mid\tau]=\tanh(JV_r).
 \tag{NC35}
\]
边界边缘法相对四个独立、零场 Curie--Weiss 组的密度正比于
\(\cosh^2(JV_r)\)，这是介于 \(1\) 和 \(\cosh^2(4J)\) 之间的有界连续权重。

### 引理 NC8：相位混合的自足证明

令 \(m_K\in(0,1)\) 为
\[
 \operatorname{arctanh}(m_K)=Km_K
 \tag{NC36}
\]
的唯一正解。单个自由 Curie--Weiss 组的 \(s_i\) 依分布趋于
\(\tfrac12(\delta_{m_K}+\delta_{-m_K})\)。在 NC34 的边界法下，
\[
 (s_1,\ldots,s_4)\ \Longrightarrow\
 m_K(\epsilon_1,\ldots,\epsilon_4),
 \quad
 P(\epsilon)\propto
 \cosh^2\!\left(Jm_K\sum_i\epsilon_i\right),
 \tag{NC37}
\]
十六个符号配置均有正概率。每个有界连续函数的期望也收敛。

**证明。** 令二项熵
\(H(p)=-p\log p-(1-p)\log(1-p)\)，端点按连续值定义。磁化 \(x=(2k-r)/r\) 的未归一化权重是
\(\binom rk e^{rKx^2/2}\)。对全部 \(k\)，
\[
 \frac1{r+1}e^{rH(k/r)}
 \le\binom rk\le e^{rH(k/r)} .
 \tag{NC38}
\]
上界来自参数 \(p=k/r\) 的二项分布单点概率至多一；\(k\) 是该分布的一个众数，所以其概率至少 \(1/(r+1)\)，给下界。端点也成立。

因此指数率函数由
\[
 \psi_K(x)=\tfrac K2x^2+H((1+x)/2)
 \]
决定。对 \(0<x<1\)，\(\psi'_K(x)=Kx-\operatorname{arctanh}x\)。
\(\operatorname{arctanh}x/x\) 从一严格增加到无穷：其导数分子的
\(x/(1-x^2)-\operatorname{arctanh}x\)
在零处为零且导数为 \(2x^2/(1-x^2)^2>0\)。故正临界点只有 NC36 的 \(m_K\)，在它之前导数正、之后负。对称性表明全局最大点恰为 \(\pm m_K\)。

在这两点的任意固定小邻域之外，连续函数 \(\psi_K\) 与最大值有严格间隙。NC38 用至多 \(r+1\) 个格点作上界，并用最靠近 \(m_K\) 的一个格点作配分函数下界，给出该补集概率趋零；多项式因子不能抵消严格指数间隙。自旋翻转对称性使两个相位的极限权重各为二分之一。这证明单组混合，不需要未给出处的相位定理。

四组独立法的联合极限为四个独立公平符号乘 \(m_K\)。乘上有界连续权重 \(\cosh^2(J\sum s_i)\)，其归一化常数也收敛且至少为一，得到 NC37。\(\square\)

### 命题 NC9：完整线性最优性、正余量和消失能量

在 NC34 的实际边界法 \(\pi_r\) 下，定义
\[
 \lambda_r=\frac{E[m_rV_r]}{EV_r^2},\qquad
 \ell_r=\lambda_rV_r,\qquad
 n_r=m_r-\ell_r .
 \tag{NC39}
\]
则 \(\ell_r\) 是 \(u^\pm\) 到全部 \(4r\) 个边界单自旋的最佳线性预测，
\(n_r\) 与全部这些自旋正交。令 \(j=Jm_K>0\)，则
\[
 \lambda_r\longrightarrow\lambda_j/m_K,\qquad
 E_{\pi_r}n_r^2\longrightarrow v_j>0,\qquad
 \mathcal E_r(n_r)\le C_{K,J}/r.
 \tag{NC40}
\]
这里 \(\lambda_j,v_j\) 正是 §5 对参数 \(j\) 的明确回归系数和 NC29 的正数；\(\mathcal E_r\) 是 \(\pi_r\) 的每站点速率一的实际单点热浴形式。

**证明。** 模型在四组置换和每组内任意置换下不变，这些置换对全部 \(4r\) 个边界点作用传递。全支撑使 Gram 矩阵正定，唯一最优线性系数必在这些置换下不变，因此全部相等；完整线性预测正是 \(\lambda_rV_r\)。其分母为正。NC37 给
\[
 EV_r^2\to m_K^2E_{\nu_j}S^2>0,\qquad
 E[m_rV_r]\to m_KE_{\nu_j}[\tanh(jS)S].
 \]
这证明 \(\lambda_r\) 的收敛及一致有界性，也使残差方差趋于 \(v_j>0\)。

一次边界自旋翻转使 \(V_r\) 改变 \(2/r\)，而 \(\tanh\) 的导数至多一，所以半差满足
\[
 |\delta_{i,k}m_r|\le J/r,\qquad
 |\delta_{i,k}n_r|\le(J+|\lambda_r|)/r .
 \]
热浴条件方差因子至多一，全部 \(4r\) 个点求和给
\[
 \mathcal E_r(n_r)
 \le4r(J+|\lambda_r|)^2/r^2
 \le C_{K,J}/r .
 \]
没有把独立组的更新规则冒充实际 tilted 边缘法的更新规则；最后一步对该实际法的每个条件方差直接成立。\(\square\)

### 6.2 一个真正的渐近三次检测器

把 NC28 的系数用参数 \(j=Jm_K\) 取值。以下边界自旋多项式的次数至多三：
\[
 Q_r=
 (a_j/m_K-\lambda_r)\sum_i s_i
 +\frac{d_j}{m_K^3}\sum_{i<k<l}s_is_ks_l.
 \tag{NC41}
\]
由于三个因子属于不同组，展开成个体自旋后仍是次数三，不会生成高阶项。NC37 的极限支持上 \(s_i=m_K\epsilon_i\)，NC28 恰给 \(Q_r=n_r\) 的极限值。因此有界性、连续性与系数收敛给
\[
 \|n_r-Q_r\|_{L^2(\pi_r)}\longrightarrow0,\qquad
 \|Q_r\|_2^2\longrightarrow v_j>0 .
 \tag{NC42}
\]
每个 \(s_i\in[-1,1]\)，NC41 的系数一致有界，单点半差为 \(O(1/r)\)，故 \(\mathcal E_r(Q_r)=O(1/r)\) 也可直接得到。本例的 \(m_r\) 并非精确三次函数；被证明的是实际条件残差的 \(L^2\) 三次逼近。

### 命题 NC10：慢而隐藏的 Gaussian 极限

取 \(m^2\) 个 NC34 的独立副本，令组大小 \(r=r_m\to\infty\)。在副本宏观标签 \(r_q=q/m\) 上，对实光滑测试定义
\[
 \begin{split}
 U_m^\pm(g)&=m^{-1}\sum_qg(r_q)u_q^\pm,\\
 T_{m,i}(h)&=m^{-1}\sum_qh(r_q)s_{q,i},\\
 M_m(g)&=m^{-1}\sum_qg(r_q)m_{r_m,q},\\
 L_m(g)&=\lambda_{r_m}\sum_iT_{m,i}(g),\\
 N_m(g)&=m^{-1}\sum_qg(r_q)n_{r_m,q}.
 \end{split}
 \tag{NC43}
\]
则完整微观平面条件均值和完整单自旋线性预测分别正是 \(M_m,L_m\)。任意固定有限向量 \(U_m^\pm,T_{m,i},N_m\) 联合收敛至 Gaussian，全部固定混合矩收敛，并且
\[
 \begin{split}
 \|N_m(g)\|_2^2&\to v_j\int g^2>0,\\
 E[N_m(g)H(\mathbf T_m)]&\to0
 \end{split}
 \tag{NC44}
\]
对每个固定有限**带组别的**光滑 trace 向量及固定有界连续或多项式 \(H\) 成立；严格正号要求 \(g\ne0\)。实际单点单位时钟热浴满足
\[
 \mathcal E_m(N_m(g))\le C_g/r_m,\qquad
 \langle N_m(g),P_{t_m}^{(m)}N_m(g)\rangle
 \longrightarrow v_j\int g^2
 \quad\text{若 }t_m=o(r_m).
 \tag{NC45}
\]

**证明。** 逐副本条件化和线性正交给 NC43 的最优性。单副本观测 \(|u^\pm|,|s_i|,|m_r|,|n_r|\) 均一致有界，NC37--NC40 给其全部有限混合矩的极限。因此 NC7 中的 Taylor、指标划分及 Riemann 和证明对三角阵列一致适用；不要求 \(r_m\) 与 \(m\) 有特别的增长关系。

NC39 的完整自旋正交性使 \(E[n_rs_i]=0\) 对每个组别 \(i\) 成立。因此 Gaussian 联合极限中的 \(N\) 与全部这些彩色 trace 独立；统一高阶矩给 NC44。最后副本独立使 Dirichlet 能量相加，
\[
 \mathcal E_m(N_m(g))
 =m^{-2}\sum_qg(r_q)^2\mathcal E_{r_m}(n_{r_m})
 \le C_g/r_m .
 \]
对非负自伴生成元用
\(\langle F,(I-P_t)F\rangle\le t\mathcal E(F)\)，得到 NC45。\(\square\)

\(g\ge0\) 时 \(M_m(g)\) 仍对每个边界自旋单调。最大单点影响为 \(O((mr_m)^{-1})\)，完整线性最优预测已经被一个固定 smooth 总 trace 变量捕获；即使允许四个组别的 smooth 观测也不能看见极限 \(N\)。实际热浴时钟没有减速，慢性来自真实 Gibbs 响应的 \(O(r_m^{-1})\) 能量。

这个模型同时满足：有限二体铁磁、零场、统一行耦合和与有限能量、反射条件乘积、全部微观最优线性预测的 smooth 实现、单调条件均值、低单点影响、渐近三次残差、联合 Gaussian 光滑极限，以及正预测余量的趋零热浴能量。它仍缺少原题的最近邻几何、三维临界 Riesz 协方差及指定无限态。因此 NC19 的新慢性结论很有内容，却不能仅靠这些一般性质变成非 Gaussian 证明。

## 7. 取舍、可继续的原模型问题与执行边界

### 7.1 已排除的捷径

- 从 Gaussian bulk 与有限 smooth trace 的联合极限，不能交换全微观条件 sigma-field 与极限。§5 已在真实有限最近邻自由域中保留了这个缺口。
- 条件磁化的单调性与最大单点影响消失不足以控制其非线性预测。两个模型的 \(M_m\) 都单调；\(N_m=M_m-L_m\) 本身不必单调。
- 微观 Walsh 次数有界不等于“是连续 trace 的某个固定 Wiener chaos”。§5 的三次接触组合产生一个新的 Gaussian 场，§6 的渐近三次集体组合还能非常慢。
- 有界或趋零 Dirichlet 能量不把低谱子空间识别成光滑 spin trace 的函数。NC20 给谱位置，NC24 给可见性，它们是不同的量词。
- 一个只在 \(\mathcal L^\perp\) 上假设正谱隙的论证也不可用：NC5 直接表明它在 H2 与 SI 下不成立。

### 7.2 精确的下一估计

若要利用本路线排除 Gaussian 分支，需要原最近邻临界几何提供额外的紧性或信息传递。例如，应证明 NC20 涉及的具体 \(N_a\) 慢谱投影，在保持二阶范数的同时，可以由**固定有限**光滑 trace 的固定响应逼近，或直接证明这部分正能量给 bulk 某个 connected 四点响应正下界。

这个说法不能只写成“低能量所以紧”：§6 的低能量反例已经否定这样的普遍推理。需要明确具体函数空间、边界几何、允许的 decoder 量词以及逼近范数；尤其不能悄悄允许 decoder 随 \(a\) 变化后仍调用 LS46。

本文没有新造一个未经证明的谱收敛、Poincare、log-Sobolev、Gaussian invariance principle 或原模型有限 chaos 假设。原模型 slow-sector 结论及两个失败证书是本批可保留内容。

### 7.3 来源与实际读取范围

先完整读了当前远端 `AGENTS.md` 的本地快照、本 unit 的 ENTRY、input/problem 和 input/README；没有读取 AGENTS2。其余实际读取范围如下：

1. `work/linear-screening.md`（483 LF）及 `work/review-linear-screening.md`（325 LF）。首次合并工具显示在 LS 后段出现截断，另读 LS LF340--483 补全；实际采用 LS1、LS36、LS39--LS46 及审查所核的对象和量词。没有重跑旧 Fourier 证明或 checker。
2. `work/deletion-prediction.md`（367 LF）及 `work/review-deletion-prediction.md`（229 LF）。采用其有限条件预测的正交观点及原 DLR 局部函数范围；NC25--NC45 均在本文直接重建，不沿用旧 cube 的高温多项式或其数值输出。
3. `work/semigroup-stein.md` 的 LF1--140、220--345，即有限投影热浴与无限闭形式、谱时间预算的完整相关证明；另读 `msg/semigroup-stein-review.md` 全文。采用范围是投影形式和谱计算的标准方法。没有采用或新增复核票到其 Stein/零偏、source-pair、四阶或 susceptibility 祖先结果。
4. SI 主稿及其交接的实际最终读取范围、身份和采用状态见配套 `msg/nonlinear-channel.md`。本稿只采用 NC6 指定的影响平方和，不把形成者沟通当成独立审查。

本批新推导自足：十四点域的两步消元、四自旋三次系数、回归余量、独立块 CLT、Curie--Weiss 二项熵相位混合及噪声界均在正文完整证明，没有把原始文献中未核对的模型极限定理作为黑箱。无需新的外部技术来源或软件库。

**数学程序：零次新运行，零次旧 checker 重跑，零次模拟。** 未新增 `check/nonlinear_channel.py` 或 JSON。实际元数据读取、哈希和字节身份计算另记于交接，不与数学验证混计。作者自查与 root 的共同形成均不是独立审票。完整题面保持 OPEN。
