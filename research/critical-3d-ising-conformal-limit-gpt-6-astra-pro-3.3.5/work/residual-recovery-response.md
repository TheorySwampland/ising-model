# 无迹源的有符号 Gaussian 预算与残余指数尾障碍

2026-10-08，第十四批。作者：spectral_coercivity。本文是独立推导稿，重要结论待另行非作者复核。
固定来源基线为 main `3e02da8521761cc4eb9cde1e75f6026c16565fb2`，tree
`45fb2888826361d9261de65d627c3f58cff23fbf`。
实际读取范围与继承边界见 [来源记录](../input/residual-recovery-source.json)。

研究对象仍为 [完整题面](../input/problem.md) 的三维临界无限自由 Ising 态。
本稿没有证明原 Gram residual 的统一指数尾，也没有证明实际热浴涨落谱的零原子消失。
新增结果包括原 Gibbs 奇偶 decimation 的同参数双边压强界、明确的二次/四次预测多项式，
一个可定量计算的有符号 Gaussian 压强预算、一个原 ferromagnetic 有限图中的精确反例，
以及把 ST29 改写成原无迹键源压强缺陷的准确接口。

Gaussian 参照使用的是**实际 Ising 两点函数**作为协方差；其有符号二次核的算符范数为
\(O(N^{-3/2})\)，Hilbert–Schmidt 平方有界。这与 ST39 的绝对红外包络不是同一个算符。
但从这个参照转回 Ising 所需的有符号二次型支配，在自由四边形上连二阶就失败。
另一个结构性结论是：减去已控制全部实指数矩的固定或充分慢 Gram score，
不改变统一指数可积半径。加深 Gram 层次本身不能自动修复 ST29。

## 1. 对象与已审输入

写 \(\mu_c=\mu_{\beta_c}^{\mathrm f}\)，固定
\(u\in\mathbb R^3\)、\(\sum_i u_i=0\)、\(|u|=1\)，以及实 Schwartz 函数 \(h\)。
尺度 \(N\ge1\) 为实数，\(h_x=h(x/N)\)。沿用 ST1 的对称无迹键源
\[
 F_N=N^{-3/2}\sum_x h_x\sum_i\frac{u_i}{2}
       (\sigma_x\sigma_{x+e_i}+\sigma_{x-e_i}\sigma_x)
     =\sum_{e=\{x,x+e_i\}}b_{N,e}\sigma_x\sigma_{x+e_i},
 \qquad b_{N,e}=\frac12N^{-3/2}u_i(h_x+h_{x+e_i}).
 \tag{RR1}
\]
每条无向边只计一次。所有和在固定 \(N\) 时绝对可和。
平移及立方对称给 \(\mathbb E_{\mu_c}F_N=0\)。
本稿采用 SS2 的普通二阶预算
\[
 \operatorname{Var}_{\mu_c}F_N\longrightarrow\kappa\|h\|_2^2,
 \qquad\sup_{N\ge1}\operatorname{Var}_{\mu_c}F_N<\infty.
 \tag{RR2}
\]
不把它升级为高阶矩或指数可积性。

对于 ST 的固定 Gram 层，\(F_N=D_N+R_N\)，且 SS17 已证明
\[
 \sup_{N\ge1}\mathbb E e^{T|D_N|}<\infty\quad(T<\infty).
 \tag{RR3}
\]
ST35–36 选出的充分慢层也满足 RR3。这里采用该明确阈值构造，而不是任意增长层。
ST29 所需的是存在 \(S>0,\eta>0\)，使
\(\sup_N\mathbb E e^{(S+\eta)|R_N|}<\infty\)。

本稿还采用原 \(G(x)=\mathbb E_{\mu_c}\sigma_0\sigma_x\) 的 pointwise 红外界
\(0\le G(x)\le C(1+|x|)^{-1}\)。它已在 ST 输入及独审中明确继承。
下文另外核对 **Fourier** 红外形式，不能由这个 pointwise 上界擅自推出算符序。

当前完整读取 ST 主稿与独审；重读 SS1–SS23 和 BR1–BR14。
HQ/DR/EL/CL 的整个外部链未在本稿重新审计，RR2–3 按这些既有独审的范围继承。

## 2. 原场与 Gram residual 的指数可积半径相同

对一族实随机变量 \((X_N)_{N\ge1}\)，定义
\[
 \rho(X)=\sup\{s\ge0:\sup_{N\ge1}\mathbb E e^{s|X_N|}<\infty\}
       \in[0,\infty].
 \tag{RR4}
\]
该定义不要求各个 \(N\) 在同一概率空间，但下述分拆需逐 \(N\) 同空间成立。

**命题 1。** 若 \(F_N=D_N+R_N\) 且 RR3 成立，则
\[
 \boxed{\rho(F)=\rho(R).}
 \tag{RR5}
\]
证明：若 \(0<s<r\) 且 \(\sup_N\mathbb E e^{r|F_N|}<\infty\)，令
\(p=r/s\)、\(q=r/(r-s)\)。三角不等式与 Hölder 给
\[
 \mathbb E e^{s|R_N|}
 \le (\mathbb E e^{r|F_N|})^{s/r}
     (\mathbb E e^{sr|D_N|/(r-s)})^{(r-s)/r}.
 \tag{RR6}
\]
因此 \(\rho(R)\ge\rho(F)\)。交换 \(F,R\)，使用同一个 \(D\)，得到反向不等式。
此论证也覆盖半径为零或无穷的情形。半径端点本身是否可积，不能由 RR5 推出。

故对任意预定 \(S\ge0\)，准确地有
\[
 \begin{split}
 &\exists\eta>0:\sup_N\mathbb E e^{(S+\eta)|R_N|}<\infty\\
 &\quad\Longleftrightarrow\quad \rho(F)>S
 \quad\Longleftrightarrow\quad
 \exists\eta'>0:\sup_N\mathbb E e^{(S+\eta')|F_N|}<\infty.
 \end{split}
 \tag{RR7}
\]
两侧余量 \(\eta,\eta'\) 不必相同；不能把端点等价写成相同常数的逐点矩界。
对充分慢层，ST36 给每个固定 \(T\) 在充分大 \(N\) 的统一矩界。
剩余有限尺度区间只经过有限个固定局部层，其一致范数有界，所以 RR3 在全部实 \(N\ge1\) 成立。

这不是说 Gram 抽取没有价值：它精确确定 Gaussian 接触和实际粗观测响应。
RR5 只说明它不能单凭已知 score 矩改变尚未控制的尾部类别。

## 3. 无迹键源的精确离散梯度结构

平移求和给
\[
 \sum_e b_{N,e}=N^{-3/2}\sum_i u_i\sum_xh_x=0.
 \tag{RR8}
\]
利用 \(\sigma_x^2=1\)，在原配置上逐点有
\[
 \boxed{F_N=-\frac12\sum_e b_{N,e}(\sigma_{e_+}-\sigma_{e_-})^2.}
 \tag{RR9}
\]
这一步保留 \(b_{N,e}\) 的符号。取绝对值之后，RR8 与本节结论均不能用于抵消。

用一个固定二阶 Schwartz 半范数
\[
 p_2(h)=\max_{|\alpha|\le2}\sup_y(1+|y|)^8|\partial^\alpha h(y)|
 \tag{RR10}
\]
控制下列确定量，常数只依赖固定维数：
\[
 \|b_N\|_{\ell^\infty}\le Cp_2(h)N^{-3/2},\qquad
 \sum_e b_{N,e}^2\le Cp_2(h)^2.
 \tag{RR11}
\]
定义每个顶点的对角补偿
\[
 d_{N,x}=\frac12\sum_{e\ni x}b_{N,e}
   =\frac14N^{-3/2}\sum_i u_i
       [h_{x+e_i}+h_{x-e_i}-2h_x].
 \tag{RR12}
\]
因此
\[
 \sum_xd_{N,x}=0,\qquad
 |d_{N,x}|\le Cp_2(h)N^{-7/2}(1+|x|/N)^{-8}.
 \tag{RR13}
\]
第二式由一维二阶 Taylor 的积分余项得到，包含所有实 \(N\ge1\)。

对于一般实变量 \(z_x\)，对应的两个二次多项式差为
\[
 \sum_e b_{N,e}z_{e_-}z_{e_+}
 =-\frac12\sum_e b_{N,e}(z_{e_+}-z_{e_-})^2
       +\sum_xd_{N,x}z_x^2.
 \tag{RR14}
\]
在 Ising 上最后一项严格为零，在 Gaussian 上则不为逐点零；下文不会删掉它。

## 4. 实际两点函数的 Fourier 与梯度预算

令 \(\mathbb T^3=(-\pi,\pi]^3\)，积分测度取 \(dk/(2\pi)^3\)，并写
\[
 \omega(k)=2\sum_i(1-\cos k_i),\qquad v_i(k)=e^{ik_i}-1.
\]
实际 \(G\) 的谱测度有密度 \(g\)，满足
\[
 G(x)=\int_{\mathbb T^3}e^{ik\cdot x}g(k)\,\frac{dk}{(2\pi)^3},
 \qquad 0\le g(k)\le\frac{C_{\rm IR}}{\omega(k)}\quad\text{a.e.}
 \tag{RR15}
\]
这里不使用任何最优常数。

来源与极限说明：[Aizenman–Duminil-Copin–Sidoravicius, arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3)
的 Proposition 1.3、(1.15)–(1.17) 给周期图非零 Fourier 模式界；完整读取的 §3.3，
特别 (3.13)–(3.18)，给亚临界零模式消失与 free 两点函数从下方连续到临界。
先固定 \(\beta<\beta_c\) 和有限支撑实系数 \(a_x\)，取周期体积极限，
其零模式项消失，得到
\[
 \sum_{x,y}a_xa_yG_\beta(x-y)
 \le C_\beta\int\frac{|\widehat a(k)|^2}{\omega(k)}\,\frac{dk}{(2\pi)^3}.
 \tag{RR16}
\]
亚临界周期局部极限是同一唯一 Gibbs 态。再令 \(\beta\uparrow\beta_c\)，
有限和中每个两点函数收敛，且 \(C_\beta\) 在临界左邻域有界，给 RR16 的临界版本。
此时不需要将带符号 \(a_xa_y\) 代入 entrywise Griffiths 比较。
三角多项式的二次型支配推出谱测度由 \(C_{\rm IR}\omega^{-1}dk\) 支配，故有 RR15；
\(\omega^{-1}\) 在三维可积，也排除了遗漏的零点原子。
这里的原子是**自旋空间 Fourier** 原子，不是尚未消去的热浴涨落谱 \(q_\infty\)。

取中心 Gaussian 场 \((\varphi_x)\)，协方差严格为 \(G(x-y)\)。
它是辅助参照，并不是把 Ising law 宣布为 Gaussian。
设 \(\xi_{x,i}=\varphi_{x+e_i}-\varphi_x\)，其边协方差算符 \(A\) 的矩阵 Fourier 乘子为
\[
 \widehat A_{ij}(k)=v_i(k)\overline{v_j(k)}g(k).
 \tag{RR17}
\]
故
\[
 \boxed{\|A\|_{\ell^2(E)\to\ell^2(E)}
        \le\mathop{\rm ess\,sup}_k\omega(k)g(k)\le C_{\rm IR}.}
 \tag{RR18}
\]
这是真实 \(G\) 导出的有符号梯度协方差预算，来源是 Fourier 算符界，
不是 ST39 的绝对端点包络上界。

附带地，有限能量给 \(g\) 一个严格正的非最优下界。
对有限支撑 \(a\)，给定奇子格后偶子格自旋条件独立，且每个条件方差至少
\(s_*:=\operatorname{sech}^2(6\beta_c)\)。全方差给
\(\operatorname{Var}\sum a_x\sigma_x\ge s_*\sum_{x\ {\rm even}}a_x^2\)，
交换奇偶后再取较大者，得到
\[
 g(k)\ge s_*/2\quad\text{a.e.}
 \tag{RR19}
\]
这里只用了零场最近邻 DLR 和二分格结构，没有用临界热浴谱隙。

## 5. 有符号 Gaussian 二次型的压强与全部固定阶矩

定义同一个源多项式在 Gaussian 场上的值
\[
 F_N^{\rm G}=\sum_e b_{N,e}\varphi_{e_-}\varphi_{e_+},\qquad
 J_N^{\rm G}=-\frac12\sum_e b_{N,e}\xi_e^2,\qquad
 V_N^{\rm G}=\sum_xd_{N,x}(\varphi_x^2-1).
 \tag{RR20}
\]
由 RR14，\(F_N^{\rm G}=J_N^{\rm G}+V_N^{\rm G}\)。三个变量均中心化：
\(G(0)=1\)，方向上的最近邻协方差相同，且 RR8、RR13 的总和均为零。
各和在固定 \(N\) 绝对可积并几乎处处绝对收敛。

在一个共同实 Gaussian Hilbert 空间中写 \(\xi_e=W(t_e)\)。
算子 \(T:\ell^2(E)\to\mathcal H\)、\(Ta=\sum_ea_et_e\) 满足
\(T^*T=A\)，所以 \(\|T\|^2\le C_{\rm IR}\)。
令 \(B_N=\operatorname{diag}(b_{N,e})\)，则 \(J_N^{\rm G}\) 对应自伴迹类核
\[
 K_N^{\nabla}=-\tfrac12TB_NT^*,\qquad
 \operatorname{Tr}K_N^{\nabla}=0.
\]
由 Schatten 理想性质和 RR11，
\[
 \|K_N^{\nabla}\|_{\rm op}\le C p_2(h)N^{-3/2},\qquad
 \|K_N^{\nabla}\|_{\mathsf S_2}^2\le C p_2(h)^2.
 \tag{RR21}
\]
不能把这个有符号核替换为先取绝对边系数的端点协方差核。

对角余项也对应同一个 Hilbert 空间上的迹类核 \(K_N^{\rm diag}\)，其迹为零。
Gaussian Wick 与 RR13 给
\[
 \begin{split}
 2\|K_N^{\rm diag}\|_{\mathsf S_2}^2
 &=\operatorname{Var}V_N^{\rm G}
 =2\sum_{x,y}d_{N,x}d_{N,y}G(x-y)^2\\
 &\le C p_2(h)^2N^{-7}
  \sum_{x,y}\frac{(1+|x|/N)^{-8}(1+|y|/N)^{-8}}
                   {(1+|x-y|)^2}
 \le C p_2(h)^2N^{-3}.
 \end{split}
 \tag{RR22}
\]
最后双和为 \(O(N^4)\)：对固定 \(x\) 的内和为 \(O(N)\)，再求和外权为 \(O(N^3)\)。
负号的交叉项只在上界处取绝对值，没有把它等同于正核。
又 \(\|K_N^{\rm diag}\|_{\rm op}\le\|K_N^{\rm diag}\|_{\mathsf S_2}\)。
因此同一个原 off-diagonal 多项式的完整核
\(K_N=K_N^{\nabla}+K_N^{\rm diag}\) 满足
\[
 \boxed{
 \operatorname{Tr}K_N=0,\quad
 \|K_N\|_{\rm op}\le C p_2(h)N^{-3/2},\quad
 \|K_N\|_{\mathsf S_2}^2\le C p_2(h)^2.}
 \tag{RR23}
\]
这是对辅助 Gaussian 的准确二次核的估计；不是对原 Ising 高阶 cumulant 核的估计。

写 \(v_N^{\rm G}=2\operatorname{Tr}K_N^2\)。对
\(2|t|\|K_N\|_{\rm op}<1\)，Gaussian 对角化给
\[
 \begin{split}
 \Gamma_N(t)&:=\log\mathbb E_{\rm G}e^{tF_N^{\rm G}}
 =-\tfrac12\log\det(I-2tK_N)\\
 &=\sum_{r\ge2}\frac{2^{r-1}}r t^r\operatorname{Tr}K_N^r,
 \end{split}
 \tag{RR24}
\]
并有
\[
 \left|\Gamma_N(t)-\tfrac12t^2v_N^{\rm G}\right|
 \le \frac{4|t|^3\|K_N\|_{\rm op}\|K_N\|_{\mathsf S_2}^2}
                {1-2|t|\|K_N\|_{\rm op}}.
 \tag{RR25}
\]
常数 4 不是最优值。证明只需
\(|\operatorname{Tr}K^r|\le\|K\|_{\rm op}^{r-2}\|K\|_{\mathsf S_2}^2\)
并对 \(r\ge3\) 求几何级数。
所以对每个固定 \(S<\infty\)，存在 \(N_S\)，使
\[
 \sup_{N\ge N_S,\ |t|\le S}\Gamma_N(t)<\infty,
 \qquad
 \Gamma_N(t)=\tfrac12t^2v_N^{\rm G}+O_{S,h}(N^{-3/2}).
 \tag{RR26}
\]
Gaussian 二次型在某些小 \(N\) 的大参数矩可能无穷；RR26 没有宣称所有 \(N\ge1\) 的所有实矩。
原 Ising 源在有界尺度区间的确定一致有界性将在 §7 单独处理。

方差还有一个明确极限。令
\[
 a_u(k)=\sum_i u_i(1-\cos k_i),\qquad
 \kappa_{\rm G}=2\int_{\mathbb T^3}a_u(k)^2g(k)^2\,\frac{dk}{(2\pi)^3}.
 \tag{RR27}
\]
则 \(0<\kappa_{\rm G}<\infty\)，并且
\[
 v_N^{\rm G}\longrightarrow\kappa_{\rm G}\|h\|_2^2.
 \tag{RR28}
\]
证明：RR18 使每个梯度协方差分量的 Fourier 乘子有界，因而其空间系数平方可和。
固定局部梯度平方多项式的协方差由 Gaussian Wick 给有限个这样的平方/乘积，故绝对可和。
对其平移和应用 Riemann 和与可和协方差的支配收敛，得到体积平方根尺度的方差极限。
对常数系数总和，二次型的 Fourier 符号是
\(-\frac12\sum_i u_i|v_i(k)|^2=-a_u(k)\)，给 RR27 的系数 2。
RR22 的 \(L^2\) 余项趋零，所以原 Gaussian off-diagonal 源有同一极限。
有限性来自 \(|a_u|\le C\omega\) 与 RR15；严格正性来自 RR19 及非零 \(u\)。

RR24–28 给 \(F_N^{\rm G}\) 的 Gaussian 极限、全部固定阶矩，以及所有固定有限实参数的
极限 Laplace 变换；有限多个 profile 用实线性组合处理。
这只是使用真实两点函数的**参照定理**。一般没有证明
\(\kappa_{\rm G}=\kappa\)，更没有从中得到原 \(F_N\) 的 Gaussian 极限。

## 6. 同耦合自由四边形：有符号 Gaussian 支配连二阶也失败

考虑嵌入方格的一张自由四边形，顶点按
\(a=(0,0),b=(1,0),c=(0,1),d=(1,1)\) 排列。
四条最近邻边均有同一 \(\beta>0\)，零外场；没有固定边界自旋。
这是原 ferromagnetic 类内的有限图，不是三维临界大体积极限。
取其准确无迹方向
\[
 Q=\sigma_a\sigma_b+\sigma_c\sigma_d
        -\sigma_a\sigma_c-\sigma_b\sigma_d
   =(\sigma_a-\sigma_d)(\sigma_b-\sigma_c).
 \tag{RR29}
\]
令 \(c_\beta=\cosh(4\beta)\)。直接枚举十六个配置得
\[
 Z=4(c_\beta+3),\quad
 G_{ab}=\frac{\sinh(4\beta)}{c_\beta+3},\quad
 G_{ad}=\frac{c_\beta-1}{c_\beta+3}.
 \tag{RR30}
\]
有四个条纹配置取 \(Q=\pm4\)，其 Boltzmann 权均为一；其余配置取零。
所以
\[
 \mathbb E Q=0,\qquad
 \operatorname{Var}_{\rm Ising}Q=\frac{16}{c_\beta+3},\qquad
 \mathbb E e^{tQ}=\frac{c_\beta+2+\cosh(4t)}{c_\beta+3}.
 \tag{RR31}
\]
现取匹配此**同一个**有限 Ising 两点矩阵的中心 Gaussian 向量 \(\varphi\)。
两个 Gaussian 差 \(\varphi_a-\varphi_d\)、\(\varphi_b-\varphi_c\) 的协方差为零，
各自方差为 \(8/(c_\beta+3)\)，故相互独立。
同一个二次多项式 \(Q^{\rm G}\) 满足
\[
 \operatorname{Var}_{\rm G}Q^{\rm G}=\frac{64}{(c_\beta+3)^2},\qquad
 \mathbb E e^{tQ^{\rm G}}
 =\left(1-\frac{64t^2}{(c_\beta+3)^2}\right)^{-1/2}
 \quad\left(|t|<\frac{c_\beta+3}{8}\right).
 \tag{RR32}
\]
因 \(c_\beta>1\)，有严格反向比较
\[
 \boxed{
 \operatorname{Var}_{\rm Ising}Q
   -\operatorname{Var}_{\rm G}Q^{\rm G}
 =\frac{16(c_\beta-1)}{(c_\beta+3)^2}>0.}
 \tag{RR33}
\]
因此同源、同两点矩阵的常数一 Gaussian 压强上界在原点附近已经失败。
公式对任意 \(\beta>0\) 成立，特别可取原临界参数 \(\beta=\beta_c\)，
但这不把该四顶点图称为三维临界态。
乘上 \(1/\sqrt2\) 可使方向向量归一化，严格失败保持。

这个例子说明 entrywise Lebowitz 四点截断非正不能在带符号边系数的二次收缩下保序。
它没有否定带非最优常数的上界，没有否定特殊三维大体积估计，也没有证明 ST29 为假。
另外，RR29 的各顶点 signed row sum 恰为零，所以这不是漏掉 RR14 对角余项造成的假反例。

## 7. 将未知估计集中为实际键倾斜的有符号压强缺陷

写原模型的准确压强差
\[
 \Pi_N(t)=\log\mathbb E_{\mu_c}e^{tF_N},\qquad
 \frac{d\mu_{N,t}^{\rm pair}}{d\mu_c}
     =e^{tF_N-\Pi_N(t)}.
 \tag{RR34}
\]
固定 \(N\) 时 \(F_N\) 有界，故所有实 \(t\) 合法。
当 \(h\) 紧支时这就是有限支撑真实最近邻键耦合扰动；一般 Schwartz 源仍绝对可和。
对任意预定紧参数集，充分大 \(N\) 后
\(\beta_c+t b_{N,e}\ge\beta_c/2\)，仍在 ferromagnetic 锥内。
本文没有用有负总耦合的模型替代它。

对 RR26 允许的充分大 \(N\)，定义
\[
 \mathcal D_N(t)=\Pi_N(t)-\Gamma_N(t).
 \tag{RR35}
\]
\(\mathcal D_N\) 可正可负；RR33 排除了把它无条件视为非正。
因两边均中心化，\(\mathcal D_N(0)=\mathcal D_N'(0)=0\)。

**命题 2。** 对固定 \(s>0\)，以下条件等价：
\[
 \sup_{N\ge1}\mathbb E_{\mu_c}e^{s|F_N|}<\infty
 \quad\Longleftrightarrow\quad
 \sup_{N\ge N_s}\max\{\mathcal D_N(s),\mathcal D_N(-s)\}<\infty.
 \tag{RR36}
\]
证明：\(e^{s|x|}\le e^{sx}+e^{-sx}\le2e^{s|x|}\)。
RR26 给 \(\Gamma_N(\pm s)\) 的统一上界，中心化及 Jensen 给它非负。
于是两侧压强的有界性等价。
有界实尺度区间 \(1\le N\le N_s\) 上，
\(\|F_N\|_\infty\le\sum_e|b_{N,e}|\le Cp_2(h)N_s^{3/2}\)
有统一有限界（常数可直接吸收 \(h\) 的 Schwartz 范数），所以不遗留小尺度例外。

实际倾斜方差给一个完整 Hessian 版本：
\[
 \mathcal D_N''(t)
 =\operatorname{Var}_{\mu_{N,t}^{\rm pair}}F_N
       -2\operatorname{Tr}\{K_N^2(I-2tK_N)^{-2}\}.
 \tag{RR37}
\]
右边第二项严格是该 Gaussian 二次型倾斜后的方差，而不是原 Ising 的两点比较项。
对 \(s>0\)、\(\varepsilon\in\{-1,1\}\)，积分给
\[
 \boxed{
 \mathcal D_N(\varepsilon s)=\int_0^s(s-r)
 \left[
   \operatorname{Var}_{\mu_{N,\varepsilon r}^{\rm pair}}F_N
   -2\operatorname{Tr}\{K_N^2(I-2\varepsilon rK_N)^{-2}\}
 \right]dr.}
 \tag{RR38}
\]
两个符号都需控制。括号正部的相同加权积分若统一有界，便是 RR36 的一个充分条件；
没有要求每个倾斜参数的方差分别一致有界。后者是更强但也足够的可检验条件。

RR2 和 RR28 只给 \(t=0\) 的缺陷二阶导数极限
\[
 \mathcal D_N''(0)\longrightarrow(\kappa-\kappa_{\rm G})\|h\|_2^2.
 \tag{RR39}
\]
其符号未知，且单点 Hessian 控制不能界定 RR38 的路径积分。
这明确指出从新 Gaussian cancellation 到真实压力仍缺什么：
需要**原有限实键倾斜下**的 source-specific 方差超额预算，
或直接对同一源的两端 \(\mathcal D_N(\pm s)\) 给统一上界。
普通磁化 DSS、无倾斜二点红外界及 entrywise Lebowitz 都没有提供该估计。

结合 RR7 与 RR36，任何在某个 \(s>S\) 得到的这种预算，都会提供 ST29 所需正余量，
从而触发 ST31–33 的真实键源响应接口。这里尚未得到该预算。

## 8. 零余量方差与全部矩仍不能代替指数尾

为核对逻辑边界，取独立变量
\[
 R_n=\begin{cases}
  n,&\text{概率 }p_n/2,\\
 -n,&\text{概率 }p_n/2,\\
 0,&\text{概率 }1-p_n,
 \end{cases}
 \qquad p_n=e^{-\sqrt n},
 \quad D_n=n^{-1/2}\sum_{j=1}^n\epsilon_j,
 \tag{RR40}
\]
其中 \(\epsilon_j\) 为独立公平符号，并独立于 \(R_n\)。
每个 \(n\) 的变量有界，\(D_n\) 有全部统一实指数矩并趋标准 Gaussian。
对所有有限 \(p\)，\(\mathbb E|R_n|^p=n^pe^{-\sqrt n}\to0\)，
所以 \(D_n+R_n\) 有 Gaussian law 极限和全部矩极限，剩余方差也趋零。
但对每个固定 \(s>0\)，
\[
 \log\mathbb E e^{sR_n}
 =\log(1-p_n+p_n\cosh(ns))
 =ns-\sqrt n-\log2+o(1)\longrightarrow\infty.
 \tag{RR41}
\]
在趋零的倾斜参数 \(t_n=n^{-1/2}\) 处，正尖峰概率趋 \(1/3\)，零值概率趋 \(2/3\)，
因此 \(\operatorname{Var}_{t_n}R_n/n^2\to2/9\)。
无倾斜方差趋零，却出现窄的巨大倾斜方差峰；这准确展示 RR38 所需路径控制不能由 RR39 替代。

RR40 是独立概率模型，用来反驳这些输入之间的一般推理，**不是 Ising 反例**。
它也没有否定 BR 的额外 Gibbs 结构能够最终给出 \(q_\infty=0\) 或指数尾。

## 9. 原 Gibbs 奇偶消去：同参数压强预算与四次预测

本节给一个原模型实际估计，不以 Gaussian 参照或 ST29 为前提。
令 \(\mathcal O\) 为全部奇子格自旋生成的 sigma 代数，
\(\mathcal E=\{x:x_1+x_2+x_3\text{ 为偶数}\}\)。对 \(x\in\mathcal E\)，写
\[
 H_x=\sum_{y\sim x}\sigma_y,\qquad m_x=\tanh(\beta_cH_x),\qquad
 B_{N,x}=\sum_{e=\{x,y\}}b_{N,e}\sigma_y.
 \tag{RR42}
\]
每条边只有一个偶端点，故逐配置
\[
 F_N=\sum_{x\in\mathcal E}\sigma_xB_{N,x},\qquad
 M_N:=\mathbb E[F_N\mid\mathcal O]=\sum_{x\in\mathcal E}m_xB_{N,x}.
 \tag{RR43}
\]
这里条件期望针对原 \(\mu_c\)。给定 \(\mathcal O\) 后，偶自旋彼此独立，单点场为 \(\beta_cH_x\)。
固定 \(N\) 的绝对可和性允许先取有限偶点集再取极限，得到精确式
\[
 \log\mathbb E[e^{tF_N}\mid\mathcal O]
 =\sum_{x\in\mathcal E}
   \bigl[\log\cosh(\beta_cH_x+tB_{N,x})-\log\cosh(\beta_cH_x)\bigr].
 \tag{RR44}
\]
RR43 还给 \(\mathbb EM_N=\mathbb EF_N=0\)；这是实际中心化，不是另行减去未知条件均值。

\(0\le(\log\cosh)''\le1\)，且
\(\sum_{x\in\mathcal E}B_{N,x}^2\le6\sum_e b_{N,e}^2\) 逐配置成立。
因此对**所有实 \(t\)、所有实 \(N\ge1\)**，
\[
 tM_N\le\log\mathbb E[e^{tF_N}\mid\mathcal O]
       \le tM_N+3t^2\sum_e b_{N,e}^2.
 \tag{RR45}
\]
对原奇子格边缘积分后，得到实际双边压强预算
\[
 \boxed{0\le\Pi_N(t)-\log\mathbb E e^{tM_N}
                 \le3t^2\sum_e b_{N,e}^2\le Cp_2(h)^2t^2.}
 \tag{RR46}
\]
最后使用 RR11。
因而 \(F_N\) 和这个明确的奇子格 predictor 的正负 Laplace 在**相同参数**处同时统一有界；
相应绝对指数矩在相同参数处也同时有界，包括可能的端点。
此处比 RR5 的一般开半径结论更强，但没有给出 \(M_N\) 自身的指数矩。

还可保留实际条件二次预算。写
\(V_N=\sum_{x\in\mathcal E}(1-m_x^2)B_{N,x}^2\)。
由三阶导数一致有界、RR11，
\[
 \log\mathbb E[e^{t(F_N-M_N)}\mid\mathcal O]
 =\tfrac12t^2V_N+\mathcal R_N(t),\qquad
 |\mathcal R_N(t)|\le C_h|t|^3N^{-3/2},\qquad
 0\le V_N\le6\sum_e b_{N,e}^2.
 \tag{RR47}
\]
这个随机 \(V_N\) 没有在实权 \(e^{tM_N}\) 下被替换为其无倾斜均值。
即使另有无倾斜的接触自平均，删除该实权仍需要相应可积性控制。

预测还可以化为最高四次的明确局部多项式，误差在一致范数中趋零。
置
\[
 S_{N,x}=\sum_{e\ni x}b_{N,e}=2d_{N,x},\qquad
 c_{x,y}=b_{N,\{x,y\}}-S_{N,x}/6\quad(y\sim x),\qquad
 M_N^0=\sum_{x\in\mathcal E}m_x\sum_{y\sim x}c_{x,y}\sigma_y.
 \tag{RR48}
\]
每个 star 上 \(\sum_{y\sim x}c_{x,y}=0\)。RR13 给
\[
 M_N-M_N^0=\frac16\sum_{x\in\mathcal E}S_{N,x}H_x\tanh(\beta_cH_x),
 \qquad \|M_N-M_N^0\|_\infty\le Cp_2(h)N^{-1/2}.
 \tag{RR49}
\]
原 \(\mu_c\) 对六个邻居的单点标签是可传递的：
\(\mathbb E[m_x\sigma_y]\) 对 \(y\sim x\) 相同。
因此每个修正 star 的均值为零，\(\mathbb EM_N^0=0\)。
这不要求邻居联合分布在任意六点置换下不变，只需立方对称的可传递性。

为写出精确系数，取任意六个符号 \(s_1,\ldots,s_6\)，任意实数 \(c_j\) 且 \(\sum_jc_j=0\)。
设 \(A_\beta=\tanh(2\beta)\)、\(B_\beta=\tanh(4\beta)\)。则
\[
 \begin{split}
 &\tanh\!\left(\beta\sum_{j=1}^6s_j\right)\sum_{j=1}^6c_js_j\\
 &=\frac{2A_\beta+B_\beta}{8}
       \sum_{|J|=2}\left(\sum_{j\in J}c_j\right)\prod_{j\in J}s_j
 +\frac{B_\beta-2A_\beta}{8}
       \sum_{|J|=4}\left(\sum_{j\in J}c_j\right)\prod_{j\in J}s_j.
 \end{split}
 \tag{RR50}
\]
证明：六点对称奇函数 \(\tanh(\beta\sum s_j)\) 的 Walsh 展开只有 1、3、5 次，
相应共同系数为
\[
 a_1=(5A_\beta+4B_\beta+\tanh6\beta)/32,\quad
 a_3=(-3A_\beta+\tanh6\beta)/32,\quad
 a_5=(5A_\beta-4B_\beta+\tanh6\beta)/32.
\]
这些由总自旋为 \(\pm2,\pm4,\pm6\) 的有限配置计数直接得到。
乘以 \(\sum c_js_j\) 后，常数和六次项都含 \(\sum c_j=0\) 而消失；
二次系数为 \((a_1-a_3)\sum_{j\in J}c_j\)，四次为
\((a_3-a_5)\sum_{j\in J}c_j\)，给 RR50。
四次系数在 \(\beta>0\) 严格负；它不可以直接扔掉或当成正 pair 耦合。

把 \(\beta=\beta_c\)、\(s_j=\sigma_y\)、\(c_j=c_{x,y}\) 代入 RR50，便给出了 \(M_N^0\)
的原配置、原奇子格边缘下的显式二次/四次有限范围源。RR46、49 给
\[
 -C_h|t|N^{-1/2}\le
 \Pi_N(t)-\log\mathbb E e^{tM_N^0}
 \le3t^2\sum_e b_{N,e}^2+C_h|t|N^{-1/2}.
 \tag{RR51}
\]
故 ST29 也等价于这个明确多体预测源的相应带余量指数预算。
这一步已实际控制消去的一层压强，尚未控制全部剩余预测压力。

为什么不能直接迭代同一公式：消去偶自旋后的奇子格边缘权含每个六点 star 的
\(\cosh(\beta_c\sum s_j)\) 因子；原先通过同一偶点相连的奇点由此耦合。
它不是原最近邻 pair 规格，下一步若继续使用六个独立近邻的条件式就换了模型。
所需的是在这个**真实诱导边缘**下继续控制 RR50 的二次和四次源，
或证明一个可组合的后续条件压力预算。本文尚未得到非可和相对恢复或这样的累计预算。

## 10. 方法筛查、有限校准与接续任务

完整读取原 unit 的
[gibbs-residual-response.md 固定版本](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit/work/gibbs-residual-response.md)，
blob `1271d31b6efdf81dec1c3d7ae113935154488499`。
其对象是线性磁化的真实 grid predictor；指数 UI 先由原磁化 Wick 上界取得，再经条件 Jensen 传给预测和创新。
其 association 和混号磁场 DSS 接口也依赖 increasing 磁化预测。
本稿的 \(R_N=F_N-D_N\) 没有这些性质。因此本次仅作完整方法筛查，未采用该稿未另审的整条源链。
它提供的条件 Laplace 操作不能作为 RR36 的缺失输入。

探索中保留的三个失败：

1. 继续增加已控全部实矩的 Gram score，不会改变 RR4 的半径；需要新的尾部证据。
2. 以绝对端点核否定实际 signed kernel 是错误的；RR23 确实有小范数。
3. 反过来以小 Gaussian 核证明原 Ising 有符号压强支配也错误；RR33 是同源有限图的严格失败。

有限校准只检查四边形精确权重、同协方差 Gaussian 方差、源的梯度/对角恒等式，
六邻居的精确 Walsh 恒等式、混号 pin 的单点条件压强界，以及显式 Gaussian 周期核的算符缩放。
它不计算未知的三维临界 \(\kappa\)、\(q_\infty\) 或真实有限倾斜压强。
脚本和结果身份见来源记录；未经非作者审查，不把数值一致当作无限体积证明。

最具体的新目标是 RR38 的 source-specific **实际 tilted variance excess** 积分。
可以尝试真实随机流的有符号高阶抵消，或给该积分一个有限块可组合上界；
不得把辅助 Gaussian 行列式当作已完成的比较定理。
BR 的非可和相对恢复仍是独立未闭合目标，本稿未声称改善其局部 star 的可和增益。
原题的非 Gaussian 全标度极限、非零重整化应力和完整 Ward/共形协变仍未建立。

## 11. 独立复核建议

优先核对 RR5 的开半径与端点量词；RR12 的二分之一因子；
RR15 的 Fourier 输入及亚临界到临界的有限二次型极限；
RR21–23 是否在同一个 Gaussian Hilbert 空间相加且保留对角项；
RR27 的归一化；RR30–33 的自由四边形与同源比较；
RR36 的小尺度处理；RR38 的负参数方向和准确倾斜 law。
还需核对 RR44 的实际条件概率、RR46 的同参数压强界、RR48–50 的 trace-free 修正与 Walsh 系数，
以及三个变量 \(F_N,M_N,M_N^0\) 的中心化和不允许重复假定最近邻结构的边界。
结论范围必须维持：Gaussian 参照预算已证，原 signed Ising 压强预算未证。
