# 第十五批原生路线晚到接入：LQ 已直接取得条件质量下分位数

2026-10-08 UTC。阅读与比较：native15。固定提交 d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf，树 c08e65dfc3668ffc057cda102b152bb272739076。本文在本单元首次命中稿的数学 v1 冻结后形成；该稿不依赖这项晚到定理。

**当前结论必须更新：对每个固定非零非负 Schwartz 自源，原始四物理点碰撞条件律下的质量、正核心占据及 total-odd 质量的正下分位数已经得到，不再需要先取得二阶矩预算。LQ 使用真实删分量半群和演化势的指数下界直接证明这一点。真实完整质量的二阶矩预算仍未闭合，回到原始未条件化实验仍带原碰撞概率 \(\delta_R\)。**

本次实际全文读完下表两份 canonical 主稿和审稿，并重构新的有限半群组合、阈值计算、固定实尺度传递及本单元接口。没有重新完整读取 LQ 的所有历史 CL/CLK/DS/FE/ID 等祖先正文或外部原论文；相关输入保持该稿及完整审稿明列的已审来源深度。下文不是用一条审查标签代替这次实际阅读，也不把本次有限重构写成整个历史链的第二份完整独审。

## 1. 精确来源与角色

来源均在 3.3.3/work/，通过 GitHub plugin 先读取固定 commit/tree，再取得精确 blob。独立计算的 byte count 和 Git blob 与该固定树逐项一致。

| 实际读取对象 | UTF-8 bytes / LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| [collision-mass-laplace-quantile.md](https://github.com/TheorySwampland/ising-model/blob/d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/collision-mass-laplace-quantile.md) | 19,739 / 267 | c4d0c3a670f17bfffa4f6e2510fb8722faae00c046cfd7a0300cea42836eda17 | 90b84607033aa38d92a7aed10fe3130232645c5f |
| [review-collision-mass-laplace-quantile.md](https://github.com/TheorySwampland/ising-model/blob/d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-collision-mass-laplace-quantile.md) | 36,900 / 359 | 43c2d3b22161a1675a043ecd0bab198b9192c3342672f6103ade6542a7bf1967 | be7baf8942a0b6113d9387d9d46cff6cb630d3c7 |

两份均全文读取，包括各自新加的采用段和完整历史冻结正文。因此本表不是审稿引用的较短 19,436-byte、265-LF 作者 raw 或 357-LF 原始审稿身份。没有将这些不同正文的 hash 混用。

数学作者为 peer 的 current_six_degree_continuation 与 root：前者提出正半群组合，后者保留演化中的势 \(\Phi_g(U)\)，将较弱的初始常数预算加强为闭合指数演化。两者都是作者贡献。完整非作者审查者为 review_native_initial_cost；其更早 NI/RP/UE/KH/HG/AB/CS 审查角色有披露，但不构成额外的独立票数。本次 native15 没有参与 LQ 的形成，独立重构以下组合；本人是本单元 FH 首次命中稿的作者，故后文对 FH 的接口检查不是 FH 的独立审查。

## 2. 实际律、原始分母与有限输入

在固定有限自由铁磁图 \(H\) 上，源 \(f\ge0\) 非零。对每个诱导剩余域 \(U\)，保留原源在 \(U\) 的限制，并记
\[
 D(U)=-\kappa_{4,U}(X_f),\quad
 F_z(U)=E_U(X_f\sigma_z),\quad
 q_z(U)=-\kappa_{4,U}(X_f,X_f,X_f,\sigma_z).
 \tag{I15L1}
\]
这里 \(q_z\) 是 rooted fourth deficit；它不是本单元 FH 中的线性预测能量 \(q_i\)。消失源与已删根取零。

原始有序物理 tuple 的质量为 \(f_af_bf_cf_dG(a,b)G(c,d)/V_f^2\)，随后仍是原来的两条带源流；所有重复物理位置保留。其四标记连接事件 \(E_4\) 满足
\[
 Q_f(E_4)=\delta_f=\frac{D(H)}{2V_f^2},\qquad
 \widehat Q_f=Q_f(\,\cdot\mid E_4).
 \tag{I15L2}
\]
观察者 \(g\ge0\) 只用于计量 \(K\) 的质量，满足固定点态支配 \(g\le a_0f\)。它不重新抽样物理端点。令
\[
 \Phi_g(U)=\sum_zg_zF_z(U)q_z(U),\quad
 r_g=\frac{\Phi_g(H)}{D(H)},\quad
 c_g=5a_0 F_*,\quad F_*=\max_zF_z(H).
 \tag{I15L3}
\]

对真实双真空的完整根分量 \(C_w\) 作删除，\(U'=U\setminus C_w\)，精确 clearing 与 raw 混合源收缩给
\[
 \begin{split}
 (I-K_w)D&=2T_w,&
 (I-K_w)q_z&=2T_w^{[z]},\\
 E_w(F_z-F'_z)&=F_wG_U(z,w),&
 \sum_z f_zT_w^{[z]}&=T_w.
 \end{split}
 \tag{I15L4}
\]
所有 source slots 独立求和，保留重合点；混合 \(T_w^{[z]}\) 没有除以另一个混合 deficit。LQ5 的有限 localization 为
\[
 F_zq_z\le2T_z\le4F_zq_z.
 \tag{I15L5}
\]
其下界的 source-addition 比较要求被加源 \(\{a\}\triangle\{z\}\) 包含于目标 \(\{a,z\}\)。LQ 与完整审稿都保留这一条件，并用含重复 occurrences 的恒等式
\(1_{b\leftrightarrow z}+1_{c\leftrightarrow z}+1_{d\leftrightarrow z}
=1+2\,1_{\{b,c,d,z\ {\rm joined}\}}\) 完成重复点检查。这里没有一般 multihit 单调性。

另一个必要输入是确切第四阶 clock 比较，得到确定诱导删点域上的 \(F'_z\le F_z\)、\(q'_z\le q_z\)。这不是任意高阶 cumulant 单调性；已删源系数必须随顶点一起删去，不可留在新孤立自旋上。本次用其在 LQ/完整审稿中的明确有限重构作为已审祖先输入，没有假装新读了全部 CLK 原文。

## 3. 新组合确实给闭合的势演化

令 \(L_g=\sum_wg_w(K_w-I)\)、\(Q_g=-L_g\)。后者是算子，不是原始概率律 \(Q_f\)。由 I15L4--5，
\[
 \Phi_g(U)\le Q_gD(U)\le4\Phi_g(U).
 \tag{I15L6}
\]
正性使每个乘积损失非负。对
\(F_zq_z-F'_zq'_z=F_z\Delta q_z+q_z\Delta F_z-\Delta F_z\Delta q_z\)
只丢掉末尾非负交叉损失，得到两项上界。第一项先用 \(F_z\le F_*\)、\(g_z\le a_0f_z\) 和 raw 收缩：
\[
 2\sum_{z,w}g_zg_wF_zT_w^{[z]}
 \le a_0F_* Q_gD(U)\le4a_0F_*\Phi_g(U).
\]
第二项先对 \(w\) 的源系数求和：
\[
 \sum_{z,w}g_zg_wq_zF_wG_U(z,w)
 \le a_0F_*\sum_zg_zq_zF_z=a_0F_*\Phi_g(U).
\]
因此每个真实后代域都满足
\[
 0\le Q_g\Phi_g(U)\le c_g\Phi_g(U).
 \tag{I15L7}
\]
这里的关键是右端保留当前 \(U\) 的势；若过早把它替成初始的 \(F_*D\)，将失去本次闭合的指数微分不等式。

有限状态 Markov 半群 \(P_t=e^{tL_g}\) 是正算子，故
\[
 \frac{d}{dt}P_t\Phi_g(H)
 =-P_tQ_g\Phi_g(H)\ge-c_gP_t\Phi_g(H).
 \tag{I15L8}
\]
这只对正半群施加不等式，未把非正的 \(Q_g\) 当成保持序的算子。积分得到
\[
 D(H)-P_tD(H)\ge
       \frac{\Phi_g(H)}{c_g}(1-e^{-c_gt}).
 \tag{I15L9}
\]

真实 complete-component clearing 使 \(K_w\) 幂等、两两可交换；多个查询可由同一原双真空的完整分量揭示实现。raw marked mass 在补图上的分区函数平方与外部真空记录抵消。独立 rate-\(g_w\) clocks 随后给出已审 DS 恒等式
\[
 \frac{P_tD(H)}{D(H)}
    =E_{\widehat Q_f}e^{-tM_g(K)}.
 \tag{I15L10}
\]
这是一条辅助删分量半群与原碰撞条件律的标记变换恒等式，不把两种整条路径律等同，也没有在原两流实验中添加第三条流。

## 4. 下分位数直接来自 Laplace 短缺

I15L9--10 给所有 \(t\ge0\)
\[
 1-E_{\widehat Q_f}e^{-tM_g}
    \ge\frac{r_g}{c_g}(1-e^{-c_gt}).
 \tag{I15L11}
\]
对 \(s,t\ge0\)，\(1-e^{-tM}\le ts+1_{\{M>s\}}\)。取
\(s=\eta r_g\)、\(t=-\log\eta/c_g\)，其中 \(0<\eta<1\)，得到
\[
 \widehat Q_f(M_g>\eta r_g)
 \ge\frac{r_g}{5a_0F_*}
      (1-\eta+\eta\log\eta).
 \tag{I15L12}
\]
括号严格为正；\(\eta=1/2\) 给
\[
 \widehat Q_f(M_g>r_g/2)
      \ge \frac{(1-\log2)r_g}{10a_0F_*}.
 \tag{I15L13}
\]
零观察者只给正确的零下界；全过程不除以 \(r_g\)。恒等式在 \(t=0\) 的一阶导数另给 \(r_g\le E_{\widehat Q_f}M_g\le4r_g\)，但这条均值比较不是分位数证明的替代。

## 5. 全 Schwartz、全大实尺度与 total-odd 窗口

先固定一个充分大的实 \(R\)。源 \(f_R\) 与受支配观察者 \(g_R\) 都在格点 \(\ell^1\)，物理 tuple 是可和的有限源集合混合；没有一条带无限奇偶源的流。外盒上的源/观察者只作同一系数限制。已审 complete-record 定理与 \(D_R>0\) 给实际条件记录的 TV 极限。固定 \(R\) 时质量有确定上界 \(\sum g_R\)，其 Laplace 变换因此通过。

势的极限也没有隐藏尾部：\(|F_{R,n}(z)|\le W_R\)、\(|q_{R,n}(z)|\le C W_R^3\)，故观察者尾贡献至多
\(C W_R^4\sum_{z\notin J}g_R(z)\)。先固定有限 \(J\) 通过局部矩，再移除尾部。SX13 给统一于外盒及其后代的 \(F_*\le B_R=C_f\chi_R\)，可以从有限证明起就用较大的 \(5a_0B_R\)。先通过这一固定 \(R\) 的 Laplace 不等式，随后从极限式推阈值概率；无需跨越移动阈值事件，也无需外盒截断在所有随机删域上一致。

固定非零非负 Schwartz \(f\) 有正核心。SX 的整数平移覆盖与正锥第四根比较给正核心指标 \(\psi_R\) 满足
\[
 f_R\ge m\psi_R,\quad D(\psi_R)\ge c_fD_R,\quad
 \sup_zF_R(z)\le C_f\chi_R.
\]
核心内 \(F_{\psi_R}(z)\ge c_f\chi_R\)，而非负源系数给
\(F_{f_R}\ge mF_{\psi_R}\)、\(q_{f_R}\ge m^3q_{\psi_R}\)。因此
\[
 \Phi_{\psi_R,R}\ge c_f\chi_RD_R,\qquad
 \Phi_{f_R,R}\ge m\Phi_{\psi_R,R}.
 \tag{I15L14}
\]
这里只切换观察者，原四个 source slots 全部仍为 \(f_R\)。I15L13 对 \(g=f_R\) 及 \(g=\psi_R\) 分别使用后，得到所有充分大实 \(R\) 的正条件质量与核心占据分位数。

再用已完整读取的 SX4：
\[
 E_{\widehat Q_R}(M_R-121O_R)_+^2
 \le C_f\{(1+\log R)^2+\chi_R/R\}=o(\chi_R^2).
 \tag{I15L15}
\]
在正质量事件上剔除这个小误差即得 \(O_R\ge c_f\chi_R\) 的固定正条件概率。最后只用 \(E M_R\le C_f\chi_R\) 和 Markov 上尾截断，得到
\[
 \widehat Q_R(a_f\chi_R\le O_R\le M_R\le b_f\chi_R)
       \ge p_f>0.
 \tag{I15L16}
\]
这里 \(O_R\) 是同一两流总奇数边 incident vertices 的源质量。它不是任何一条原生单流的 odd component。完整 Gaussian 源包含在上述范围；无需另挑好尺度。

## 6. 与 FH 首次命中成本的可用组合与不可移植部分

本单元已冻结的 [FH](../work/native-first-hit-prediction-cost-batch15.md) 在原始未条件化 \(Q_{w_R}\) 上定义首次命中预测成本 \(\mathcal C_R\)。其新结论是
\[
 E_{Q_{w_R}}\mathcal C_R^k\le k!\delta_R,\qquad
 E_{Q_{w_R}}(e^{s\mathcal C_R}-1)
       \le\delta_R\,s/(1-s).
 \tag{I15L17}
\]
FH 所用一步 \(q_i\) 是二点 Gram 投影；LQ 的 \(q_z\) 是第四阶 rooted deficit。这两者没有被识别。

两个结果可以放在同一原始实验中：LQ 的 \(K,O_R,M_R\) 属于原始物理 pair-pair 流，NS/FH 的同步两色记录及首次命中探索也是这两流的实际可测装饰。因此在 \(E_4\) 条件下，I15L17 只通过已证明的非负上界给
\[
 E[e^{s\mathcal C_R}\mid E_4]\le\frac1{1-s}.
 \tag{I15L18}
\]
没有在条件化后重新宣称 FH 的逐步剩余真空律仍成立；逐步证明已在未条件化原律中完成。

取 \(s=1/2\)，选固定 \(K_f\) 使 \(2e^{-K_f/2}\le p_f/2\)，即可与 I15L16 相交：
\[
 \widehat Q_R
 \bigl(a_f\chi_R\le O_R\le M_R\le b_f\chi_R,\
              \mathcal C_R\le K_f\bigr)\ge p_f/2.
 \tag{I15L19}
\]
这是兼容的条件窗口及成本上界，没有给出 \(\mathcal C_R\) 的正下界。未条件化后依旧只有
\[
 Q_R\bigl(E_4\cap\{\text{I15L19 的窗口}\}\bigr)
           \ge(p_f/2)\delta_R.
 \tag{I15L20}
\]
同理，FH 中首次桥接分量在对侧核心上捕获的质量已有二阶矩上界，并不等于 LQ 的完整 \(M_R\)。LQ 的完整质量下分位数也没有证明首次桥接分量捕获其固定比例。这个几何与残余预测接口仍缺下界。

**接续判断。** 不再把“先证明完整质量二阶矩”列为得到这些条件分位数的必需步骤。SMV/SX 的完整质量、total-odd、全 seed-cost 及负 clearing 部分的二阶矩预算仍是更强的未解问题。FH 自动控制的是新的首次命中成本；LQ 新控制的是原碰撞条件律的真实质量下分位数。两者在各自范围内都有实质进展，但都没有消去原始 \(\delta_R\)，也都不证明固定纯幂规范、完整实网格非高斯极限或 Möbius 协变。
