# 第五批交接：完整辅助势的有限非线性流

日期：2026-10-09。作者：/root/auxiliary_transport。主稿：[auxiliary-chain-response.md](../work/auxiliary-chain-response.md)，AC1–AC32 及 AC28a–c。状态：全部已通过 /root/retained_ward 的[非作者独审](../work/review-auxiliary-chain-response.md)，作者已完整读回初审及 §9 有限原自旋核补审，无需数学修订，现冻结；不修改研究索引、不提交远端。

## 主结果

同一真实 plaquette 矩阵 M=A_h/(2a²)，定义 r=Cφ−tanh φ。有限支撑的实际非线性流

\[
\dot\phi=M r
\]

严格保持指定原 Ising 辅助态的完整作用及体积。处理 C 的指数非局域性时，先由无限态 IBP 推导活动集合 I 上的条件有限维密度；二次核必须是 C_II，外部线性项 c_out 保留。全局 ODE、行动量守恒、Jacobian 一及精确 stationarity 随后均成立。

原始联合表示给 r=η+(σ−E[σ|φ])，两项不独立，但 Cauchy–Schwarz 加两个 sub-Gaussian 界足够。准确慢源速度为

\[
-b_a\langle MC f_a,r\rangle.
\]

因此不需 (M) 即有

\[
\|\sup_{|s|\le T}|Y_a(f;\phi_s)-Y_a(f;\phi_0)|\|_p
\le C T|b_a|a^{-3/2},
\]

也有同一负阶 Hermite 范数中的 L² 路径界。把每个端点按原条件 Bernoulli 法则回抽自旋，保留同一族 uniform，使 s=0 自旋完全一致，得到原 Ising 端点耦合

\[
\|\Phi_a(f;\sigma_s)-\Phi_a(f;\sigma_0)\|_p
\le C(1+T)|b_a|a^{-3/2}.
\]

常数一支付两端 Gaussian 场差，不声称该端点界处处含 |s|。目标归一化下，任意 T_a 满足 (1+T_a)a^(3/2−Δ)→0 都宏观平凡。固定有限时间表的联合特征比较不需 (M)；任意固定多项式混合比较仍保留 (M)。单一时刻边缘精确一致，不等于已经证明标度极限。

## 实际原自旋更新

无需操作无限组自旋：更新只改变 I，读 I 加一层 NN collar。给定 σ 只采有限联合 Gaussian (ζ_I,η_I)，协方差为

\[
\begin{pmatrix}B_{II}&I\\I&C_{II}\end{pmatrix},
\]

再置 φ_I=(Bσ)_I+ζ_I、c_out=σ_I+η_I−C_II φ_I。远处 σ 在外部项中精确消掉。条件 uniform、有限 ODE、端点阈值实现原模型的有限支撑 Markov 核 K_s。原 Gibbs 条件边缘保持，K_s^*=K_−s，因此对两个时间方向对称化给详细平衡。投影后 K_s 不声明构成半群。

## 额外的精确接触结构

1. 令 d=E sech²φ_0，严格有 Cov(r_x,r_y)=C_xy−dδ_xy，且 E[r_xσ_y]=dδ_xy；重复点的条件涨落没有删除。
2. 对每个 λ>6β，δ=(λ+6β)^−1−d>0。证明使用 HS 独立 onsite Gaussian 的二阶及以上 Hermite 投影；tanh 对任何有限背景都不是 affine，因此给 score covariance 的严格 ℓ² 正下界。这是 score 接触扇区的 gap，不是临界自旋质量。
3. 相同实际 M 的初始场速度有匹配方差极限
   \[
   a^3b_a^{-2}\operatorname{Var}(\dot Y_a(f)|_{s=0})
   \to \delta(\lambda+6β)^{-2}\int(v_h\cdot\nabla f)^2.
   \]
   不把初始方差下界当作有限时间位移下界。
4. 对 spin-measurable F 有精确单点 flip 接触公式；与原 spin 特征相位配对的 b r(g_a) 为 O(b²a^-3)，无 (M)。

## 研究含义与失败记录

这条路线成功构造了真正有限的完整势保测流，同时严格证明它在目标场上只作用为恒等。因此，不能把“完整辅助作用已不变”认作几何 Ward 已建立。原线性 Mφ 的作用仍留下完整势，统一非零 Z_T 仍未求出。

保留的 secant 计算给准确有向边通量

\[
D_U(s,t)=(t-s)(\tanh s+\tanh t)-2(\log\cosh t-\log\cosh s),
\]

以及 Taylor-free 积分和 min(4|t−s|,|t−s|³/3) 界；实际粗糙 φ 没有小增量，故未产生 a 的增益。peer 已有四点非零 witness 只归属引用，没有重复枚举或声称新发现。

## 来源与独审重点

本 unit 完整 ENTRY、input/problem、input/README、Gaussian 主稿和独审、open-estimate §10 已完整读取。peer 3.3.5 下列文件均按 commit 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde 全文读取：

- auxiliary-field.md，blob e6262a97d57b0160c67e64d2c2db599939728941：准确表示、指定自由态、conditional spin、指数 C、vertex/edge Gaussian 和 IBP。
- auxiliary-ward.md，blob 5c8a4255d7e5fb152973034cb8aaacf39489742a：准确线性 Ward、非线性循环 witness、微观增量障碍；条件性连续结论未采用。

重要审查点：条件有限维密度的 disintegration；C_II 与 B_II^-1 的区别；源 MC 次序；r 分解的非独立性；Hermite 正下界；负阶范数求和；增长时间和端点混合矩量词；有限 Gaussian 实现及 K_s 的 adjoint 而非 semigroup。

没有新增数值 ODE 检查，因为数值保能量或有限抽样不验证所需的精确 stationarity 与 mesh-uniform 估计。该批采用解析完整证明与非作者复核，避免重跑已经审过的 Gaussian contraction enumeration。

