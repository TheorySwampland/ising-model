# Ising 3.3.3 接续 VAR：完整 allocation 的偶模比较

## 本批得到什么

本批采用两份通过完整非作者审查的无改动 v1。**SF 排除跨有限 ferromagnet 的统一线性缺陷上界；MP 在原临界三维模型上给分离宏盒的定量偶模下界。** 同时采用 peer 3.3.6 已有更强部分区间，保持原来源与假设。它们推进对可行上界的判断，尚未支付固定正非高斯幅度。

原联合问题仍是 [problem.md](../input/problem.md) 中实际零场、最近邻、自由临界 \(\mathbb Z^3\) Ising 的固定纯幂磁化场：一个固定 \(\Delta_\sigma\in(1/2,1)\) 和非零常数，对全部实网格 \(a\downarrow0\) 无需子序列地在 \(\mathcal S'\) 收敛，保留全部实 Schwartz 混合矩、标量 OS 条件、非高斯性、分离点光滑性、规范二点函数及含特殊共形变换的完整 Möbius 协变。有限模型反例和条件／定量局部下界不等于这一联合结论。

本批两主稿、两完整审查、精确执行证据和原始来源见 [数据包](../input/allocation-variance/README.md)、[来源与角色审计](../input/allocation-variance-source-audit.md)与[总清单](../input/allocation-variance-source-manifest.json)。

## 1. 共同物理量

令 \(\sigma,\tau\) 为同一个零场 Ising 模型的独立 replica，源 \(w\ge0\)，
\[
 X=\sum_iw_i\sigma_i,\qquad Y=\sum_iw_i\tau_i,\qquad
 V=EX^2,\qquad
 \delta=\frac{3V^2-EX^4}{2V^2}.
\]
观察 \(q_i=\sigma_i\tau_i\)，定义完整偶模及有限观察投影
\[
 m=E[(X^2+Y^2)/(2V)\mid q],\qquad
 m_I=E[m\mid q_I].
\]
已有条件 Jensen 给 \(\operatorname{Var}(m)\le1-\delta\)。本批检验能否把这个绝对上界替换为随 \(\delta\) 消失的上界，并为原临界模型建立能够与后续上界配合的下界。

## 2. SF：一般统一上界被实际有限模型排除

[SF 主稿](../work/subdivision-fk-even-mode-counterexample.md)和[完整审稿](../work/review-subdivision-fk-even-mode-counterexample.md)证明：任给有限 \(K\) 和 \(\varepsilon>0\)，存在一个实际有限、零场、非负 pair coupling 的 Ising 图及非负源，使
\[
 0<\delta<\varepsilon,\qquad \operatorname{Var}(m)>K\delta.
\]
这说明源、度数、耦合及有限图任意变化时，不能期待一个共同常数 \(K\) 支付 \(\operatorname{Var}(m)\le K\delta\)。

构造先固定有限 core，将每条 core 边换成一条私有路径，在路径上选择耦合以保持 core 自旋边缘完全相同。源只放在 core，因此 \(V\) 与 \(\delta\) 对所有细分长度严格不变。完整细图的 \(q\) 记录能够区分沿整条路径 allocation 相同的事件。随着路径变长，其 joint spin/open-edge law 趋于 peer 3.3.6 已有 FI 的原 finite-core law，而且完整偶模趋于 FI 的 \(\rho=S_2/V\)。

这一步改变了模型，并逐个证明 joint law 和条件偶模极限；没有在同一个模型上倒置信息处理方向。随后取固定 \(\beta<1\) 的 Curie–Weiss core、令 \(N\to\infty\)，主稿内的 Laplace 展开与有限分枝探索给
\[
 \delta_N\sim\frac1{N(1-\beta)^2},\qquad
 \liminf_{N\to\infty}\frac{\operatorname{Var}(\rho_N)}{\delta_N}
 \ge\frac{2\beta}{1-\beta}.
\]
最后先选 \(\beta\)，再选有限 \(N\)，再选有限细分长度，即得到上式。没有把固定 \(\beta\) 的渐近余项说成对 \(\beta\uparrow1\) 一致。

**适用范围限制直接来自构造。** core 度数随 \(N\) 增大，细分边耦合随路径长度增大，新增顶点源为零。它不是固定 \(J=\beta_c\) 的 cubic Gaussian-source 反例，也不是任何固定小强度弱噪声 channel 的反例。后者还要按其真实 covariance operator 重新归一化观察强度，完整 allocation 的识别能力不能自动传给较弱观察。

解析证明之外仅有一个精确 triangle-core fixture，及非作者审查者对同一代码的一次独立重放。没有用有限扫描代替渐近证明，报告也没有被称为原临界模型实验。

## 3. MP：原临界模型上的分离宏盒探针

[MP 主稿](../work/macroscopic-even-allocation-probe.md)和[完整审稿](../work/review-macroscopic-even-allocation-probe.md)先给任何有限零场 ferromagnet 的不等式，其中 \(V>0\)，两集合各含正源。设
\[
 G_{ij}=E\sigma_i\sigma_j,\quad F_i=\sum_jG_{ij}w_j,\quad
 O_A=\sum_{i\in A}\frac{w_i}{F_i}q_i,\quad B_A=EO_A^2,
\]
零源项删去；令
\[
 p_{AB}=\frac1V\sum_{A\times B}w_iw_jG_{ij},\qquad
 M_{AB}=\max_{A\times B,\;w_iw_j>0}\frac{G_{ij}}{F_iF_j}.
\]
则
\[
 \operatorname{Var}(m)\ge\operatorname{Var}(m_{A\cup B})
 \ge\frac{(2p_{AB}-2\delta V M_{AB})_+^2}{9B_AB_B}.
\]
这里允许重复物理 labels 和相交集合；有限态下没有隐藏完整源截断。

关键是保留所有有序源点的四阶 cumulant 费用。已发表的两点 covariance 系数给
\[
 \operatorname{Cov}(m,q_iq_j)
 =\frac{G_{ij}}V
 \{2F_iF_j+\kappa_4(X,X,\sigma_i,\sigma_j)\}.
\]
Lebowitz 符号使 \(Q_{ij}=-\kappa_4(X,X,\sigma_i,\sigma_j)\ge0\)，而
\(\sum_{ij}w_iw_jQ_{ij}=2\delta V^2\) 恰是原完整源缺陷。加权后，宏盒间原 pair 质量给 signal，整个四阶费用给误差。四矩的已有 pairing 上界给 \(EO_A^4\le9B_A^2\)，条件投影和 Cauchy–Schwarz 完成有限证明。

实际三维临界态使用原完整 Gaussian 源
\[
 w_R(i)=e^{-|i|^2/(2R^2)},\quad
 \lambda_R=F_R(0),\quad V_R=\sum_iw_R(i)F_R(i).
\]
在 peer 3.3.1 IM-H 的**同一个实尺度族**上，以 \(\pm R e_1/2\) 为中心、sup 半径 \(R/8\) 的两盒给
\[
 p_{AB}\ge c,\qquad V_RM_{AB}\le C,\qquad
 B_A,B_B\le CD_R,\quad
 D_R=1+\log_+(R^4/\lambda_R^2).
\]
原格点下包络、Gaussian 行界和旧 IR/H 较小包络求和各自保留出处。没有重新选另一个 SQ 族或用整数尺度替换实尺度。因此
\[
 \boxed{\quad
 \operatorname{Var}(m_R)\ge\operatorname{Var}(m_{A_R\cup B_R})
 \ge\frac{(c-C\delta_R)_+^2}{CD_R^2}.
 \quad}
\]
两盒都位于 \(I_R=\{|i|\le R\}\)，故该下界也适用于 \(m_{I_R}\)。每个固定 \(R\) 先在原实际二 replica law 上定义条件期望；Gaussian 的可和性支付全部源恢复。没有要求完整无限 current 染色 disintegration 与体积极限交换。

若同一族另满足 \(\delta_R\to0\)，此式最终给 \(c/D_R^2\)。它没有证明这个缺陷趋零族存在，也没有证明 \(D_R\) 有界，因此不能把它写成固定正极限方差或非高斯幅度。

## 4. 同行已有更强区间必须同时采用

MP 作者冻结后，peer 3.3.6 的 [WS/WA 接入](../input/allocation-variance/mp/postfreeze-peer336-batch08/postfreeze-intake.md)明确给出原源的 source-adapted 强度。记
\[
 c_{ij}=G_{ij}^2,\quad s_i=F_i^2/V,\quad
 u_i^2=s_i/(cs)_i,\quad A_{\rm ad}=\sum_i u_i^2s_i^2.
\]
既有 operator normalization、odd linear projection 与 QB hard partial defect，直接推出
\[
 \operatorname{Var}(m_{I_R})\ge(A_{\rm ad}-\delta_R)_+
 \ge(c/D_R-\delta_R)_+
\]
在同一 H 族上的界。其来源和独立重构见 MP 审稿第五节；这条直接采用不另计本轮新定理。

| 允许的参数区间 | 已有 WS/WA/QB 分支 | MP 分支 |
|---|---|---|
| \(\delta_R=o(D_R^{-1})\) | 给 \(D_R^{-1}\) 级下界，较强 | 给 \(D_R^{-2}\) 级下界 |
| \(\delta_R\) 小于固定阈值，但 \(\delta_RD_R\) 未必小 | 正部可能为零 | 仍给 \(D_R^{-2}\) 级下界 |
| 未控制 \(\delta_R\) 的一般尺度 | 只保留原正部表达式 | 只保留原正部表达式 |

表中仅比较已证不等式的适用区间，没有断言原模型实现了某个参数分支。可在同一个 \(m_{I_R}\) 上保留两下界的最大值，不能将 MP 宣称为唯一或统一最强的已知下界。

## 5. 同期接入：完整微观平面的线性步骤已有新进展

[peer 3.3.2 第76批的完整来源接入](../input/peer332-batch76-intake/read-only-intake.md)保存两主稿与两份完整既有审稿，1373 LF 已全文读取，零新增审稿票。HPC 已证明原 Gaussian 的完整微观 plane 最优线性残差
\[
 H_R^\infty
 =1-\|\Pi_PX_R\|_2^2/V_R
 \longrightarrow p_0(\kappa)\in(0,1)
\]
在每个原 NKO/SQ kernel 子列成立，无需 \(\delta_R\to0\)。紧性进一步给整个原 SQ tail 上 \(c\le H_R^\infty\le1-c\)。其具体谱与分母论证补上此前仅有逐 kernel 连续量时尚缺的反向线性能量界；不能再将这一线性步骤列为开放。

HPS 通过反射能量控制 source 近似，把线性能量连续性扩展到远离 plane、共同 compact 支撑、总变差统一有界的确定性 signed measures，包含点源和固定有限 prediction Gram。它未给连续点场赋予有限 ordinary variance。另用 peer 3.3.7 的实际无限 plane 条件乘积定理，HPS 识别
\[
 \|E[A_R\mid\mathcal F_P]-\Pi_PA_R\|_2^2
 \longrightarrow \mathcal R_\kappa(\mu,\mu)-J_\kappa(\mu)\ge0.
\]
这是 conditional predictor 超出线性包的能量。严格正的 Riesz 点源表达式仍需额外 kernel 假设，原 decoder 和常数归 peer 3.3.7。完整非线性条件期望的连续性、连续 trace 信息充分性和 CP6/CP14 仍未支付；线性 residual 的正楼板也不能沿投影包含关系变成非线性 residual 的正楼板。

## 6. 后续需要支付的估计

本批提示后续上界必须保留固定模型结构及观察强度。peer 3.3.6 的弱观察路线提出原归一化下
\[
 \operatorname{Var}(m_t)\le C t^2A
\]
在小固定 \(t\) 的一致界；当前完整 allocation 的 SF 与 MP 均不证明也不否定该界。零场低阶系数、未归一分子或确定方向的 Laplace 控制不能替代真实后验的随机分母。

原正电流 \(T\) 的平均 covariance capacity、ZA retained-avoidance 平均费用、native late-response 的充分预算继续开放。即便这些非高斯步骤之一获得突破，仍需按原问题分别完成固定纯幂、全尺度唯一性、矩传递及完整共形协变，不能以存在子序列或退化下界替代。

## 7. 提交与证据状态

所有规范稿件均与其被审查冻结字符串一致。数学审查恰为两项、两位非作者；SF 一次作者执行加一次非作者重放同一 exact checker，MP 零数学程序；root 的采用核对不增加独审票。本批只新增本 unit 文件，并对三个导航文件作可逆插入。其他 unit、并发本 unit 第91批及前序批次全部按真实远端保全。

[PRW 的真实提交与 44 件全文回读](../input/continuation-prw-publication-readback.json)在本批归档。本批当前文稿记录的是准备和采用；只有成功更新远端并完成每件不可变全文回读后，才能在独立回执中记录发布成功。原始三维临界非高斯共形标度极限仍未解决。
