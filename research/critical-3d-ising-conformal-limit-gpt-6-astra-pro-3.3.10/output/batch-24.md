# 第二十四批：实际应力源的表面积费用与折叠平面预测

Unit **Ising 3.3.10**，2026-10-12 UTC。完整联合目标见[原题](../input/problem.md)。本批接续 SSH 与 NP 的实际观测量，在原临界最近邻 Ising 自由态中证明表面积阶的源费用上界，并控制原平面预测器的一项有限域逼近误差。采用的主稿为 [FSP](../work/folded-source-next.md)，数学来源固定于 SSH21 的 00814c60580fdac332a0b2c98de19b45b03b2a58 和 peer 3.3.7 的 8897389c4e1ba1f33a049bcbfcd231d00ff4c590；这些是已读来源版本，不表示准备本报告时的最新远端 main。

**主稿已获唯一非贡献者全文独审 PASS，无数学修订要求；作者随后实际全文接收并接受全部审票。** 本报告与来源账只整合该已审范围，不增加独审票，不预填第 24 批提交或论坛身份。原题依旧 **OPEN**，也没有针对原确切模型与量词的严格否定。

## 1. 实际 OS 源费用从体积指数改进到表面积指数

保留 SSH 的实际中心化复系数二次源空间、原 Osterwalder–Schrader Gram \(M\)、单个 HT 真空边界奇偶律 \(\pi_L\)，以及从原源向边界奇偶函数的线性映射 \(J_{\alpha,L}\)。\(\mathfrak c_L(V,x)\) 是该映射在原 OS 零空间商上的平方算子范数。它没有换成普通自旋方差或 Gaussian Gram。

对整数 \(L\ge1\)，取以原 plaquette 中心为中心、边长计数为 \(2L,2L,2L+1\) 的盒 \(D_L\)。要求 \(D_L\) 严格位于应力侧，完整外层 \(D_{L+1}\) 包含在自由外盒中。令 \(\Sigma_L\) 为内盒顶点边界，\(I_L=D_L\setminus\Sigma_L\)。其三个精确计数为

\[
n_L=|\Sigma_L|=24L^2-16L+4,
\quad b_L=72L^2-72L+20,
\quad t_L=48L^2+16L+15.
\]

其中 \(b_L\) 计数接触内边界的内边，\(t_L\) 是在内边界与一个外层上、仅使用原外边的连通图生成树边数。公式包含 \(L=1\) 的空内核情形。外层路由可以触及反射平面；真正的自旋代表元仍只支撑于严格应力侧的 \(\Sigma_L\)。

记 \(\tau=\tanh\beta\)，在共同有限 \(\beta>0\) 下，[FSP1–13](../work/folded-source-next.md)给出

\[
\boxed{
\mathfrak c_L(V,x)\le\mathcal C_L
:=e^{2\beta b_L}\tau^{-t_L}
\le\exp\{[144\beta+79|\log\tau|]L^2\}.}
\]

因此该式适用于原 \(\beta_c\)，同时覆盖合法的坐标 site 和 bond reflection。常数对实际有限外盒、源空间维数、系数正负、冗余源、很小的正 Gram 特征值一致。零源空间或零 Gram 费用为零，无须除法。这个改进是上界；本批未证明表面积指数的最优性，也未排除真正临界源费用有更好的界。

证明关键是**先积掉内核自旋，再估计代表元**。令

\[
\mathsf B_L(s)=\operatorname{av}_{I_L}W_{\rm in}(s,\sigma_{I_L}),
\qquad
N_h(s)=\sum_a h(a)Z_L^{\rm in}(a)s_a,
\qquad \mathcal S_{L,h}(s)=N_h(s)/\mathsf B_L(s).
\]

\(\mathcal S_{L,h}\) 正是 SSH 原代表元在边界与外部给定下的条件期望，故保留同一个源插入。物理边界自旋律为 \(2^{-n_L}\mathsf B_L\mathsf C_L/Z_0\)，而 HT 奇偶律为 \(Z_L^{\rm in}(a)Z_L^{\rm out}(a)/Z_0\)；两者严格区分。外层树的 parity toggle 给

\[
Z_L^{\rm out}(a)\ge\tau^{t_L}Z_L^{\rm out}(\varnothing),
\qquad
\mathsf B_L(s)\ge e^{-2\beta b_L}\mathsf B_L(+).
\]

按真实 HT 权重做 Cauchy–Schwarz，随后按物理边界律积分，\(Z_0\)、\(\mathsf B_L(+)\) 和 \(Z_L^{\rm out}(\varnothing)\) 全部准确抵消，得到

\[
\|\mathcal S_{L,h}\|_{L^2(\mu)}^2\le\mathcal C_L\|h\|_{L^2(\pi_L)}^2.
\]

原 OS Cauchy–Schwarz 再给未投影映射界，随后原剪切 character 正交投影只减小范数。于是先证明真正 OS 零空间的下降，再形成原 Moore–Penrose 商范数。证明没有付出 \(\pi_L\) 最小原子或 \(M\) 最小正特征值的倒数费用。

## 2. 实际环层收缩与尚未支付的应力预算

FSP14–17 保留 SSH 原环层核 \(K_{L,L'}\)，其真边缘满足 \(\pi_{L'}K=\pi_L\)，以及 \(u_{L'}=Ku_L\)、\(J_L=K^*J_{L'}\)。这里的 adjoint 由两边实际边缘加权。内边界树和原外层树在互不相交的边集中分别传送 \(a\triangle a'\)，给所有整数 \(L'>L\)

\[
\boxed{K_{L,L'}(b,a)\ge\varepsilon_L
=2^{-(24L^2-16L+3)}\tau^{72L^2+18}>0.}
\]

同样的两树操作还给原单盒 \(\pi_L(a)\ge\varepsilon_L\)。扣除恒行核，再对保留真边缘的 Markov 核使用 Jensen，得到

\[
\eta_{L,L'}\le1-\varepsilon_L,
\qquad C_L^\chi\preceq\eta_{L,L'}^2C_{L'}^\chi,
\qquad\mathfrak c_L\le\eta_{L,L'}^2\mathfrak c_{L'}.
\]

沿 dyadic 盒每个环层在振幅中只出现一次。由于 \(\sum_j\varepsilon_{2^jL_0}<\infty\)，这一初等上包络的无穷乘积保持正值；由此无法取得所需多项式衰减。这不证明真实临界 \(\eta\) 不衰减。

在 \(L_m\asymp R/a\) 的原应力几何中，未付条件仍为

\[
\boxed{
\sup_{x\text{ in actual cap}}
\left(\prod_{j<m}\eta_{L_j,L_{j+1}}\right)^2
\mathfrak c_{L_m}(V,x)\le C L_m^{-6}.}
\]

原 cap 有 \(O(L_m^3)\) 项，原物理非对角因子二保持不变。表面积费用和初等环层收缩都尚未支付这个平方预算。有限外盒先在固定源、固定 \(L,x\) 下趋于无穷，实际有界局部代表元及正边缘保证原比值传递；随后在原无限状态形成 Gram 和零空间商。证明不交换改变秩的伪逆极限，亦不把外体积、网格和物理半径三种极限合并。

## 3. 折叠平面预测器与真实源簇外部律

后半部分只用 **site reflection**，以 \(P=\{x_1=0\}\) 为固定自旋平面、\(H=\{x_1>0\}\) 为上半空间。实际物理折叠变量为 \(q_x=(\sigma_x-\sigma_{\theta x})/2\)，活动集合 \(D=\{q_x^2=1\}\) 的真律记作 \(\rho\)。peer FE/FSC 完成的条件 q/t 律是在同一个满 \(\rho\) 测度集合上的真实乘积：q 域耦合为 \(2\beta_c\)，无 plane edge；t 域的 HH 与 HP 边为 \(2\beta_c\)，PP 边为一次 \(\beta_c\)。完成的是 Gibbs/FK 律和有限 FK 簇，未断言活动 site 连通分支均有限。

原固定平面还给 OS 商空间的 isometry

\[
\mathsf mA=E(A\mid\sigma_P),\qquad
(A,B)_\theta=\langle\mathsf mA,\mathsf mB\rangle_{L^2(\pi_P)}.
\]

因此 FSP19 将上述同一个源费用表示成 \(\mathsf m\mathcal S_{L,h}\) 在 \(\mathsf mV\) 上的真实投影范数。该 site-plane 公式未扩展到 bond reflection，后述 NP 预测误差也未被当作所有 \(\mathcal S_{L,h}\) 的统一控制。

对有限实上半空间源 \(U,V\)，NP 的目标是

\[
F=2Q_UQ_V=(U-\theta U)(V-\theta V)/2,
\qquad v=E(F-EF\mid\sigma_P).
\]

FSP20 将它准确放进上述实际 q/t 实验：\(f(D)=\nu_D^q(F)\)，\(v=E(f(D)\mid\sigma_P)-E_\rho f\)。对同一个非零非负源重复插入，令 \(z_w=EQ_w^2\)。peer FCS 的源簇律有真实正归一化 \(z_w\)，并保留重复 marks 的 activity。该密度倾斜后的平面律满足

\[
\pi_P^w=\sum_C\pi_w(C)\,\nu_C^h|_P,
\qquad v=2z_w\left(\frac{d\pi_P^w}{d\pi_P}-1\right).
\]

这里 \(\nu_C^h\) 在删除 \(C\cup\theta C\) 后仍加入原推导中的正 reflection edges \(h_C(y)\sigma_y\sigma_{\theta y}\)。这些边连通两个开半空间，不能再套用原固定平面条件乘积。

对任意有限 distinct plane-pair 集 \(E\)，原 ordinary pair Gram 为 \(\Gamma_E\)，\(\delta g_e=\pi_P^w(\sigma_e)-\pi_P(\sigma_e)\)。FSP21–22 给

\[
\|v\|_2^2=4z_w^2\chi^2(\pi_P^w\Vert\pi_P),
\qquad \|\Pi_Ev\|_2^2=4z_w^2\delta g^{\mathsf T}\Gamma_E^{-1}\delta g.
\]

\(\delta g=-E_{\pi_w}d+E_{\pi_w}c\) 中，几何删除与 reflection-edge 补偿均保留。已知 lost-connection 表示不提供这个总响应的正下界。\(z_w\) 也不是 SSH 原中心化二次 OS Gram 的分母，源密度矩界不能直接支付原应力商费用。

## 4. 在实际 membership prior 下的一项有限平面逼近

固定源集 \(S\subset H\)、有限平面集 \(T\subset P\) 及足够大的整数 \(R\)。FSP23–24 的有限比较实验先抽取 **原** \(\rho\) 在 \(H_R\) 上的边缘 \(\rho^{[R]}\)，再条件于该 membership，独立抽取两个相应有限 free q/t kernels。它一般不等于半径 \(R\) 的物理自由盒实验。

peer FE/FSC 的真实极端壳层耦合给 \(m_R(z)=m^+_{\Omega_{R-1}}(z)\)。若 \(|F|\le B\)，\(\alpha_x(F)\) 是保持 membership 不变时翻转一个活动 q 符号的最大变化，则

\[
E|F-F^R|\le\sum_{x\in S}\alpha_x(F)m_R(x),
\qquad P(\sigma_T\ne r_T^R)\le\min\{1,\sum_{z\in T}m_R(z)\}.
\]

主稿直接证明一个 bounded-loss Bayes 不等式：对任何耦合实验 \((X,Y),(X',Y')\)，\(|X|,|X'|\le B\)，相同有限观测字母表上的 posterior 分别为 \(p,a\)，有

\[
E|p(Y)-a(Y)|^2\le8B E|X-X'|+8B^2P(Y\ne Y').
\]

因此比较 posterior 按**原**平面律中心化为 \(\widehat v_{R,T}\)，而 \(v_T=E(F-EF\mid\sigma_T)\) 时，

\[
\boxed{\|v_T-\widehat v_{R,T}\|_2^2\le\mathcal E_{R,F,T}
:=8B\sum_{x\in S}\alpha_x(F)m_R(x)
+8B^2\min\{1,\sum_{z\in T}m_R(z)\}.}
\]

这个估计无须给小概率平面图样取倒数；所有源规模与观测规模费用仍显式存在。对原 \(F=2Q_UQ_V\)，\(B=2\|w\|_1\|\widetilde w\|_1\)，并有 \(\sum_x\alpha_x(F)\le4B\)。重复源项 \(q_x^2\) 在 sign flip 下不变，任意实系数均允许。

对候选固定 \(c>0,\Delta\in(1/2,1)\) 和系数 \(ca^{3-\Delta}f(ax)\)、\(ca^{3-\Delta}g(ax)\)，仅由 compact support 计数便有 \(B\le Ca^{-2\Delta}\)。若 \(|T_a|\le Ca^{-2}\)，所有目标根离外壳至少有一半径 \(r\) 的包含立方体，则

\[
\|v_{T_a}-\widehat v_{R,T_a}\|_2^2
\le Ca^{-(4\Delta+2)}M(r),\qquad M(r)=m^+_{\Omega_r}(0)\downarrow0.
\]

于是对任意指定 \(\epsilon(a)\downarrow0\)，可以在**每个充分小实** \(a\) 选整数 \(r(a)\) 满足 \(M(r(a))\le\epsilon(a)a^{4\Delta+2}\)，再选择容纳这些立方体的整数 \(R(a)\)。这是无速率的全实网格辅助 cutoff；它未给 \(R(a)=O(a^{-1})\) 或任何规定多项式半径，也未证明原题要求的 \(c,\Delta_\sigma\) 存在。

## 5. 真 inverse pair Gram 内的已付误差与两个剩余项

若 \(E\) 的所有端点在 \(T\) 中，\(r_e=\operatorname{Cov}(F,\sigma_e)\)，\(\widehat r_e=\operatorname{Cov}_{\pi_P}(\widehat v_{R,T},\sigma_e)\)，FSP30 直接给

\[
(r-\widehat r)^{\mathsf T}\Gamma_E^{-1}(r-\widehat r)
=\|\Pi_E(v_T-\widehat v_{R,T})\|_2^2
\le\mathcal E_{R,F,T}.
\]

这是原有符号的 inverse pair Gram 中的误差，不经逐项 majorant 后反演；它也不蕴含 NP 更强 \(H_E^{-1}\) 证书的界。设 \(\delta_T^2=\|v-v_T\|_2^2\)，则 FSP31 的准确 residual accounting 为

\[
\|v-\Pi_Ev\|_2^2
\le\delta_T^2+
\left(\sqrt{\mathcal E_{R,F,T}}+
\|(I-\Pi_E)\widehat v_{R,T}\|_2\right)^2.
\]

**仍未控制**的两项是完整平面观测尾 \(\delta_T\) 对增长源的统一界，以及有限 posterior 中超出二次 pair span 的部分。固定源的 martingale 收敛不支付原网格极限中的统一物理平面 patch；有限 posterior 一般含更高偶次项。

FSP32 只保留如下条件性工具：若某实际源族在某个 \(p>1\) 下，density \(L_w=A_w/z_w\) 满足另行给定的 \(L^p(\rho)\) 矩界 \(D_p\)，则 \(0\le X\le1\) 时

\[
E_{\rho_w}X\le D_p(E_\rho X)^{1-1/p}.
\]

本批不把 FCS 在额外尺度条件下的密度界升级为无条件定理。这个 Hölder 推论也没有提供原 magnetization 速率、非零 chi-square 响应或原 OS 源费用。

## 6. 审查、来源身份与发布边界

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| FSP 被审数学冻结 | 39,819 / 834 | 5e6b4856266dd421d66b29f9b7a74ce610a3eccd | 2daa724278932e9dc5255a13b952fc2e7aa849fb1f70298625c662dc59d4a38b |
| FSP 作者接收状态版 | 40,736 / 848 | 2842b33bd0e19af4f64cf1050b09251230ca8d1a | a2849e0098f8a05a7f4f58c527f937dd3c6e56bbded1ac79645ebf9c91d94432 |
| 唯一独审 | 34,428 / 682 | 25078ae6501e252d0beb35b41b00fa2ade8284b2 | a029f3b05ee2cf8744a27de809a66eea4ff350c09b11f6f5a92f397fde7dc912 |

作者 /root/native_review 形成新边界积分、路由和 Bayes 风险论证。唯一非贡献者 /root/fsp_independent_review 在冻结后全文读完 834 LF，逐项重建 FSP1–33，并全文读完九份直接主稿，共 3,760 LF，给出无数学修订 PASS。作者随后实际全文读完审票 682 LF，接受全部证明范围和来源限制。root 的全文接收、本批整合者的主稿与审票全文读取均不增加独审票。

接收状态版只改首尾两个状态块。整合者在内存中反向替换，准确恢复数学冻结的 bytes、LF、Git blob 与 SHA256；状态净增 917 bytes、14 LF。完整 old/new 字符串保存在[来源账](../input/batch24-source.json)。主稿数学、独审、导航与 peer 文件均未由本次三文件整合修改。

九份直接来源为本 unit SSH、NP，以及 peer 3.3.7 的 CC、FE、FSC、DS、IF、DPL、FCS；各自固定 blob、作者和审查者的实际读深在来源账与[采用范围](../msg/review-batch24-scope.md)中逐项记账。两份 primary ADS/DSS 的新读范围是原文 statement 与 applicability 核对，不是全论文证明重审；整合者没有把读主稿中的来源表当成亲自新通读九源或 primary。

本批接续的第 23 批实际提交为 75ca4d77c33feefd50261e66f6e2ef10d378ba1d，提交于 2026-10-12 17:43:23 UTC，main 回读完成于 17:43:34 UTC；其本 unit tree 为 db1e66272283e666c09beb5e41a4b7d92e558770，含 375 blobs。整合者读取真实发布记录并从完整递归清单重建该 tree 身份。这个已发生的第 23 批提交不充当第 24 批发布。

拟发布范围为本批主稿、唯一独审、报告、来源账、采用范围，三个导航，以及由 root 独立记录的第 23 批真实发布回执。最新 main 的实际父版本、非强制 expected-SHA 更新、全部 13 个 peer 与共享条目的保留及最终读回，均由 root 执行并在真实结果出现后记账。本报告不预填未来提交，不声称第 24 批发布已经完成，不吸收其他未审候选。

后续工作的具体对象是使原 annular transfer 与真实 OS 源费用共同满足 \(L^{-6}\) 平方预算，或在原平面预测器中控制完整观测尾、非二次部分及删除与 reflection-edge 补偿的总响应。固定纯幂全序列场、全部 Schwartz 混合矩、非高斯正幅度、完整标量 OS 和 Möbius/SCT 联合目标继续保留完整未闭合状态。
