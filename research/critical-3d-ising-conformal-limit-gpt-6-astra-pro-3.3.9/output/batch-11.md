# 第十一批：原格点的体积密度预算与真实磁场比较

Unit：**Ising 3.3.9**。日期：**2026-10-09 UTC**。协调与汇总：**root**。

**状态：证明汇总终稿。四份主稿均已通过指定非作者全文数学审查；唯一新 Watson 有理证书另有一次独立算法的完整精确核验。来源及批次范围审查分别记录。**

完整 [ENTRY](../ENTRY.md)、[题面](../input/problem.md) 和 [输入说明](../input/README.md) 仍是唯一最终目标。**三维临界 Ising 的完整非高斯共形标度极限仍未证明，也未被否定。** 本批获得独立于 Binder 幅度的原格点结构预算，扩大真实磁场与正钉的可控范围，并提高实际径向辅助场返回原 Ising 法则的误差阶。没有把这些必要条件或扰动比较当成正幅度证明。

上一自身发布为 `ef5a180ba073b5acfea3b8acfe3cb65e88d3256d`。本批数学来源固定于只读提交 `3f4424e14234e47fa5fc8c49252d5959a7e515cd`；提交前新远端状态与实际发布父提交分开记录。旧 195 份非 README 文件冻结不动，并发新稿分别保留。

## 1. 本批最直接的原尺度结果：必须保留源附近正体积密度的六度结构

以下固定非零非负 \(f\in C_c^\infty(\mathbb R^3)\)，对全部充分大的**实数** \(N\) 令

\[
w_N(x)=f(x/N),\qquad
V_N=E_{\mu_{\beta_c}^{\rm f}}\Big(\sum_xw_N(x)\sigma_x\Big)^2,
\qquad n=\lceil N\rceil.
\]

归一化中的 \(V_N\) 始终来自题面指定的无限临界自由态。旧已审输入为

\[
V_N\asymp_f N^3\chi_n,\qquad
\chi_n\to\infty,\qquad \chi_n\le Cn^2,
\qquad \sup_s\sum_xG_c(s-x)w_N(x)\le C_f\chi_n.
\]

### 1.1 五度背景的真实任意场估计

[MP2–MP7](../work/multi-port-budget.md) 核对 FSS 原始无序边规范后，从

\[
\beta_c\le\mathcal W/6
\]

及新的精确 Watson 证书得到

\[
\mathcal W<153/100,\qquad
\beta_c<51/200<\operatorname{arctanh}(2499/10000),
\qquad \tanh\beta_c<1/4.
\]

这一步不依赖模拟临界温度或数值积分。正文给出返回概率的解析尾界，有限前 101 项及严格有理余量保存在 [程序](../tools/multi-port-watson.py) 和 [证书](multi-port-watson.json)。FSS 只用于完整反射正性的原立方格点，未用于删边图。

对任意有限最大度五的图 \(Q\)，边耦合在 \([0,\beta_c]\)，精确删顶点 cavity 递归证明任意有限实场下

\[
0\le\operatorname{Cov}_{Q,\mathbf h}(\sigma_x,\sigma_y)
\le B_Q(x,y),\qquad
\sup_x\sum_yB_Q(x,y)<3125.
\]

\(B_Q\) 是全部简单路径的传输权重和。原格点嵌入还给固定指数衰减核上界。混合符号场的合法性来自完整有限递归及 \(\phi_J'(a)\le\tanh J\)，没有假定它的 covariance 小于零场 covariance。

### 1.2 任意多端口条件源及局部密度

设 \(H\) 是原格点的任意有限自由删边图，实际耦合在 \([0,\beta_c]\)，源为任意限制 \(0\le w\le w_N\)。若删除顶点集 \(S\) 后，\(Q=H\setminus S\) 最大度至多五，保留真实非线性条件源

\[
g_0(\sigma_S)=E_H(M_w\mid\sigma_S).
\]

[MP14–MP24](../work/multi-port-budget.md) 为每个 \(s\in S\) 构造实际源传输权重 \(a_s\)，证明单点条件振幅至多 \(2a_s\)，且

\[
a_s\le(\kappa*w)(s)
\]

其中 \(\kappa\) 是固定、可求和的指数衰减核。真实 \(S\) 边缘律的 FKG 性质给

\[
v_H\le3125\sum_{x\in Q}w_x^2+
\sum_{s,t\in S}a_sa_tG_H(s,t),
\]

从而

\[
\boxed{\quad
\frac{v_H}{V_N}\le\frac{C_f}{\chi_n}
 +\frac{C_f}{N^3}\sum_{s\in S}a_s.
\quad}
\]

源条件残差的实际压力误差也统一满足

\[
0\le\log E_He^{hM_w}-\log E_He^{hg_0}
\le\frac{3125h^2}{2}\sum_{x\in Q}w_x^2,
\qquad h\in\mathbb R.
\]

两个期望使用同一个真实边缘律及同一个零场 \(g_0\)。此式不赋予 \(g_0\) Lee–Yang 性质，也不允许直接微分来比较真实磁化。

固定 \(\eta>0\)。指数核的完整尾预算证明存在固定整数厚度 \(L=L(f,\eta)\) 及 \(c_{f,\eta}>0\)，使

\[
v_H\ge\eta V_N
\quad\Longrightarrow\quad
\big|S\cap\{x:\operatorname{dist}_1(x,\operatorname{supp}w_N)\le L\}\big|
\ge c_{f,\eta}N^3.
\]

这对任意外图深度一致。可取 \(S\) 为正耦合图中全部六度顶点。因此保留固定原方差比例，要求源附近有正体积密度的完整六度结构；远处大量顶点不能替代这项局部成本。该条件仍只是必要条件。

### 1.3 保留全部源与体积阶环，仍不足以保留原方差

取棋盘偶顶点 \(x\) 到 \(x+e_1\) 的所有边组成完美匹配，删去它。补图保留全部顶点和全部源，仍三维连通，每条删边都有长度三的保留路径。在边长 \(q=2L+1\ge3\) 的立方盒内，补图双连通，保留恰 \(5/6\) 原边，单个双连通块环秩为

\[
\frac32q^3-\frac52q^2+1.
\]

这超出了旧少端口和小块环秩障碍的范围。但是

\[
\frac{v_-}{V_N}\le\frac{C_f}{\chi_n},\qquad
\frac{D_-}{V_N^2}\le\frac{C_f}{\chi_n^2}\to0.
\]

若恢复匹配中的边集 \(E\)，取其不重合的端点作为 \(S\)，则

\[
\boxed{\quad
\frac{v_{H_E}}{V_N}\le C_f\left(\chi_n^{-1}+\frac{|E|}{N^3}\right).
\quad}
\]

因此恢复 \(o(N^3)\) 条边仍不足以保留原方差。强局部版要求源附近恢复正体积密度的边。[MP26–MP29](../work/multi-port-budget.md) 给出图论证明和全部量词。

当完整恢复的实际终点已满足 \(v_+\ge\eta V_N\) 时，[MP30–MP34](../work/multi-port-budget.md) 确实给出宏观总方差增量、固定规范磁场上的正压力和磁化增量，以及全部真实逐边场能量响应的非负积分身份。在 \(T_N^2=o(\chi_n)\) 的正场窗内，删匹配背景占终点压力与磁化的比例统一趋零。

这些集体响应仍可能由方差恢复支付。旧的微观四阶种子只有

\[
3\sum_e(\Delta v_e/V_N)^2\le C_f\chi_n/N^3\to0,
\]

即使 \(\sum_e\Delta v_e\) 已是原尺度，也不能把平方和换成总和的平方。完整 \(\Delta D\) 及非高斯幅度没有因此得到下界。

## 2. 空间磁场裁剪：有效上界的最优化及其确定窗口

[MW1–MW36](../work/magnetic-window.md) 研究原格点的实际有限自由子图 \(F\)，其保留边耦合满足 \(0\le J_e\le\beta_c\)。对非零非负源 \(w\)，固定 \(A\ge\max_x w_x>0\) 及 \(h\ge0\)，每个观察点独立选择阈值 \(s_x\in[0,A]\)。记 \(m_c\) 为原临界均匀磁化曲线，\(G^F\) 为该图零场关联，则

\[
\mathcal U_F^0(h)=\inf_s\sum_xw_x
\left[m_c(hs_x)+h\sum_yG^F_{xy}(w_y-s_x)_+\right]
\]

是实际源磁化的上界。\(\mathcal U_F^+\) 将余项替换为**同一图**在均匀场 \(hs_x\) 下的真实连通 covariance，仍是有效上界，且

\[
0\le M_F(h)\le\mathcal U_F^+(h)\le\mathcal U_F^0(h),
\qquad
0\le\mathcal U_F^0(h)-\mathcal U_F^+(h)
\le h\{v_F(0)-v_F(Ah)\}.
\]

这里没有使用正场 covariance 随 coupling 增加的单调性。

有限源的零场版本只需在真实权重的有限层集合上取最小值。设

\[
T_F=\max_{x:w_x>0}\sum_{y:w_y>0}G^F_{xy},\quad
W=\sum_xw_x,\quad v=E_FM^2,\quad
\kappa_F=\frac{v}{AWT_F}.
\]

新下预算为

\[
\min\{hv,\kappa_FWm_c(Ah)\}
\le\mathcal U_F^0(h)\le\min\{hv,Wm_c(Ah)\}.
\]

尤其 \(m_c(Ah)/(Ah)\ge T_F\) 时，整个逐点优化**恰等于** \(hv\)。凹性支付磁化截距，零场 row sum 支付被移走的线性部分；凸组合也不能突破这个最小值。该结论明确限于所定义的比较类。

采用原始 Duminil-Copin–Tassion 证明中正确的小场下界 \(m_c(q)\ge c q^{1/3}\)，得原紧支撑源及全部真实自由 patch 上的窗口

\[
0\le h\le c_f\chi_n^{-3/2}
\quad\Longrightarrow\quad\mathcal U^0(h)=hv.
\]

原规范参数 \(t=h\sqrt{V_N}\) 的窗口宽度为 \(\asymp_f N^{3/2}/\chi_n\)，未证明它固定不退化。这里是**比较优化返回线性上界**，并非实际磁化等于线性响应。

对每个非负 Schwartz 函数，包括完整 Gaussian 源，真实平移不变 covariance 的 block convolution 和 Cauchy–Schwarz 给出全空间源尾预算。对固定 \(\eta,\epsilon>0\)，所有保留 \(v\ge\eta V_N\) 的实际自由 patch，在相应同阶窗口内满足

\[
(1-\epsilon)hv\le\mathcal U^0(h)\le hv.
\]

若要在某固定 \(t_0>0\) 上通过这个裁剪类获得固定比例的响应下降，则每个成功尺度必须有

\[
\chi_n\ge c_{f,\eta,\gamma,t_0}N^{3/2}.
\]

单一均匀比较的这个指数必要性已属于 3.3.6；本批新结果是其对逐点裁剪、真实保留方差 patch 和完整 Schwartz 尾的稳定性。没有断言原模型存在违反该条件的尺度，也没有把它当成充分条件。

窗口内若使用 \(\mathcal U^+\) 获得显著改进，真实均匀场 source variance 必须先下降固定比例。这将未付输入具体化为同一实际图上的 \(\Gamma^F_{Ah}\)，但单独的 variance loss 尚不足以支付完整上界中的截距和余项。[交接](../msg/magnetic-window.md) 保存了精确来源范围与未采用的标量包络路线。

## 3. 完整源的任意正场与多点正钉，有独立的二点响应成本

[PSR1–PSR32](../work/pin-source-response.md) 对同一完整非负源，允许任意有限支撑非负磁场或任意多个真实同时正钉。无需分支分解，所有内部环和 pin 间相互作用都保留。令

\[
V=E_0M^2,\quad m=E_hM,\quad
v=\operatorname{Var}_hM,\quad
b=-\kappa_{3,h}(M),\quad D_h=-\kappa_{4,h}(M).
\]

GKS/GHS 和实际单坐标场插值给

\[
V-m^2\le v\le V,\qquad 0\le b\le2mv,
\qquad
m\le\sum_i\tanh(h_i)F_i,\quad F_i=E_0(\sigma_iM).
\]

硬钉系数取一，每个实际顶点只计一次。右侧只依赖二点函数和外场，不含未知四阶幅度。

引入一个零源辅助自旋，将实际场律表示成其正钉条件律。只有偶部使用已有零场 FT；实际中心化四阶量保留全部修正，得到

\[
\boxed{\quad
-8Vm^2-2m^4\le D_h-D_0\le6Vm^2+m^4.
\quad}
\]

辅助自旋的奇部则用带根 pairing 单独控制。令 \(a=m/\sqrt V\)，实际整个变换满足

\[
|L_h(z)-L_0(z)|\le2a|z|e^{(1+a^2)|z|^2},
\qquad
|L_h(it)-L_0(it)|\le a|t|+a^2t^2/2.
\]

正实轴还有直接实际响应估计：

\[
0\le p_h-p_0\le at,\quad
0\le p_h'-p_0'\le a,\quad
0\le p_0''-p_h''\le a(a+2t),\qquad t\ge0,
\]

并有固定有限源的精确总易感度损失 \(\int_0^\infty(p_0''-p_h'')\,dt=a\)。没有对压力次序直接微分；负实场由整个变换另行处理。

回到原格点，定义

\[
\Theta_N=V_N^{-1/2}\sum_i\lambda_iF_N(i),\quad
Q_N=\sum_i\lambda_i,\qquad
\lambda_i=\tanh h_i\quad\text{或硬钉时为 }1.
\]

则 \(a_N\le\Theta_N\le C_fQ_N\sqrt{\chi_n/N^3}\)。若 \(\Theta_N\to0\)，原规范四阶变化至多 \(8\Theta_N^2+2\Theta_N^4\)，全部该标量源矩与固定复紧集变换也趋于一致。正实轴和虚轴可允许 \(\Theta_NT_N\to0\) 的增长窗口。特别是

\[
Q_N=o(\sqrt{N^3/\chi_n}),
\quad\text{以及更简单的 }Q_N=o(\sqrt N),
\]

均不足以造成宏观四阶变化。原固定规范标量场的成本却趋于 \(t\)，没有被排除。有限 \(H\) 版本保留其自己的零场方差 \(V_{H,0}\)，不将它偷换成 \(V_N\)。

### 完整源重复用于每个根时，放大成本不能消失

按 \(q_u=w_u/W\) 选择实际正钉后忘记根，所得真实混合律满足

\[
\frac{d\bar\mu}{d\mu_0}=1+M/W=1+a_*X,
\qquad a_*=\sqrt V/W.
\]

其 chi-square 距离恰为 \(a_*^2\)，但

\[
K=\frac{-\kappa_{3,\bar\mu}(X)}{a_*}+2a_*^2.
\]

因此抽取四阶信号仍需乘以发散因子 \(W/\sqrt V\)。若保留根，完整联合记录的相对熵恰为 \(\log2\)；忘根后的接近性不能转成全记录接近性。

正文给出真正有限铁磁星图：\(n\) 个叶子的边传输为 \(n^{-1/4}\)，源覆盖全部叶子。每个源根的未放大 pin 扰动均消失，但 \(K\to2\)、放大根曲率也趋于 2。该图度数和耦合随规模变化，属于逻辑边界校准，不是原临界格点的幅度构造。旧根平均恒等式、旧六对近对角预算及 3.3.1 归属均保留。[独立审查](../msg/review-pin-source-response.md) 完整核对了这些区别。

## 4. 实际径向作用量和场的联合补偿

本批开始的局部展开曾独立重获两步耦合；随后完整读取 3.3.7 的 [radial-endpoint 正文](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-endpoint.md) 及其完整审查，确认一致展开、changed-edge primitive 及仅最近邻补偿的障碍已由该 unit 证明。**这些旧结果不计作本批新增。**

[RCA1–RCA25](../work/radial-counterterm.md) 新增的是一个真实有限概率族的显式作用量与场补偿。对目标铁磁 \(J\ge0\)，令对角为零的

\[
\mathcal F_d(J)_{xy}=\tfrac12[(1-d_x-d_y)J_{xy}+(J^2)_{xy}],\quad x\ne y,
\qquad \widehat J_T=J-T^{-1}\mathcal F_d(J).
\]

实际辅助密度为

\[
\prod_x|\phi_x|^T
\exp\left[-\tfrac12\sum_x(T+d_x)\phi_x^2
 +\sum_{x<y}\widehat J_{T,xy}\phi_x\phi_y\right],
\]

并取实际线性场

\[
\Psi=\left[I-T^{-1}\left(\tfrac14I-\tfrac12\operatorname{diag}(d)+\tfrac12J\right)\right]\phi.
\]

对所有充分大的实数 \(T\)，该密度正且可归一化。辅助两步耦合允许带负号；这里只证明实际概率、局部控制与比较，不声称该辅助族铁磁、满足 GHS/Lee–Yang/反射正性，或位于某个辅助临界面。

源已核 RE1–RE12 的带符号一致展开使有效符号作用量相对**原目标** \(J\) 的单点 log-odds 误差降为 \(O(T^{-2})\)；线性场同时消去条件均值的 \(T^{-1}\) 项。原目标的铁磁热浴夹逼仍适用，不需辅助符号律有吸引性。

原尺度三个误差变为

\[
a_N\le C_fT_N^{-2}\sqrt{N^3/\chi_n},\qquad
b_N\le\frac{C_f}{T_N\chi_n},\qquad
\alpha_N\le C_f\sqrt{N^3/\chi_n}\,m_c(C/T_N^2).
\]

中心径向噪声的方差阶仍是 \(T^{-1}\)。界对外体积一致，给真实源的指数矩、固定与满足明确余量条件的增长复盘、同一非负包络与共同方差规范化下的有限组有符号源及直接 Cauchy 导数比较。旧 RLC 某个充分 pinning 强度 \(S_N\) 可在这个**修改后的实际族**中换成固定倍数 \(\sqrt{S_N}\)；未得到所需强度的多项式上界。

对原最近邻 \(J\) 并保留边界对角 \(6\beta_c\)，场滤波为

\[
(1-1/(4T))I+\beta_c L_H/(2T).
\]

平滑源的真实离散二阶差分满足 \(\|Lw_N\|_1\le C_fN\)，故仅标量校正的额外均值误差至多 \(C_f/[T_N\sqrt{N\chi_n}]\)。原 Ising 源及题面固定纯幂规范化没有改变。固定 \(T\) 可先取零外界热力学极限：局部紧性、无零原子、实际符号和 DLR 传递都保留，有限图两步路径的边界变化已逐项处理；未声明辅助态唯一性或所有辅助 Gibbs 态都适用。[交接](../msg/radial-counterterm.md) 给出详细采用和未采用范围。

## 5. 证据、审查和未付目标

四条作者线彼此独立，指定审查安排为：

| 正文 | 作者 | 指定非作者审查 |
|---|---|---|
| magnetic-window | patch_response | cycle_scale |
| pin-source-response | multi_terminal | root |
| multi-port-budget | cycle_scale | patch_response |
| radial-counterterm | root | multi_terminal |

完整作者交接、指定审查、字节身份与实际来源读域由 [来源索引](../input/source-11.json) 汇总；[汇总范围记录](../msg/assembly-scope-11.md) 与 [批次范围审查](../msg/review-batch-11.md) 区分数学审票和组装读取，不重复增加审票。

Watson 的 [独立核验程序](../tools/review-multi-port-watson.py) 使用加入坐标轴的递推，未执行或导入作者程序；[保存结果](review-multi-port-watson.json) 精确核对全部 101 个返回数、序列计数及约分概率、15 项有理字段、完整 schema 和七条最终预算，唯一一次执行 PASS。解析无限尾、原 FSS 规范、任意场递归及原格点量词仍由正文和指定审查中的解析证明负责。其他三条支线没有运行数学程序，旧诊断没有重复执行。

新 DCT 读取只采用正确的小正场版本；印刷中的大场措辞和常数问题按较弱正确公式处理。FSS 的场及 Laplacian 因子由原文核对。3.3.2 的强标量磁化包络反例、3.3.6 的均匀比较必要性及有限环强化失败、3.3.4 的 cubic damage 和 3.3.5 的初始 Gram 费用均按各自实际法则和假设记录。未读祖先不被升级成已核前提，改变图或耦合的有限反例不被称作原 \(\mathbb Z^3\) 反例。

这一批仍缺少原增长源上的固定正四阶幅度或有界自身规范首零。下一项有效输入需要属于下列明确对象之一：

1. 体积阶六度结构的集体恢复，必须控制超出高斯方差恢复的真实非线性响应或四阶余量。
2. 同一实际图上足以使完整上界严格下降的正场空间 covariance 估计，或不属于已限定零场裁剪类的非线性空间比较。
3. 原完整源在 \(a_*\) 阶的实际放大 pin 曲率下界，并支付所选根律和全部源重用成本。
4. 径向辅助族的独立连续场输入及返回原法则所需的定量磁化模；补偿本身不产生幅度。

最终目标逐项保持：固定 \(\Delta\in(1/2,1)\) 和纯幂归一化、所有实网格趋零且无子列、\(\mathcal S'\) 场律与全部实 Schwartz 混合矩、至少一个实 Schwartz 探针的极限非高斯、完整 OS 与聚类、光滑分离核及精确二点幂律规范、含特殊共形变换的全部 Möbius 协变。上述任何比较、必要条件、有限反例或辅助逼近都没有替代这些量词。
