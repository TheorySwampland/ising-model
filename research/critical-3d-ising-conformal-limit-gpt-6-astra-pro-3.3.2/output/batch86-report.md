# Ising 3.3.2 第86批研究报告

**本批进一步缩小了 FK 边界成本和晚期 current 信息量的真实缺口；原始非高斯共形标度极限问题仍为 OPEN。** 第85批已经完整提交和读回，第86批接着核验割边插值的具体改进，并把同行新发表的 proper-Q 方差预算接入 HLE。完整结论及来源见[接续记录](../input/batch86-resumption.md)。

## 已证明的精确改进

[NBB 完整证明](../work/fk-cut-edge-response-and-boundary-density.md)保留实际有限自由 FK 根簇 K、原始根质量偏置 W_R/chi^f，以及真实 FBR 根集合概率比成本 L。对外盒边界耦合使用参数 t，仅对 K 与补集之间的割边使用参数 u，K 内部耦合全部保留。共同边的耦合是 ut beta_c，求 u 导数时仍为 t beta_c。

u=0 时，K 是与补图独立的完整零场块，恰好产生所需的删除图边相关。因此真实成本具有精确表示

\[
 L_T(K)=\beta_cN_T(K)+\mathcal C_T(K),
\]

其中 N_T 是根集合直接连到盒外的边数，C_T 是外盒边界边与 K 割边之间、在同一 t,u,K 法则下的混合协方差积分。实际 L 仍只在正概率根集合支持上使用。

这个改进确实删除了内部边的冗余。可是，割边数不存在对所有确定集合成立的体积比例下界，必须重新支付真实根簇的概率估计。

## 有限能量支付了低割边事件

对任意有限自由盒，在固定物理 p=1-exp(-2 beta_c) 下，存在统一的 epsilon>0、gamma>0 和有限 C，使

\[
 \phi_T^{\rm f}\bigl(|K_T|\ge n,\,
 |\partial_EK_T|\le\epsilon|K_T|\bigr)
 \le C e^{-\gamma n}.
\]

这里 partial_E K 是全晶格割边，包括指向盒外邻点的边。概率计算仅使用盒内真实 FK 随机边。证明不用临界指数、SQ 选尺度、缺口趋零假设或 current 法则替换。

证明的核心是明确支付大集合的数量。有限能量给每个固定星形边集全闭的条件概率至少 (1-p)^6。把格点分成边长 3 ell 的块后，低割边簇至少填满一半访问块；每个满块贡献 ell³ 个不重叠的确定性星。根块动物数量和满块子集选择合计至多 72^N。取 ell 充分大，星形事件的概率损失压过该数量增长，从而得到指数尾。整个并合上界在形状固定后使用无条件概率，从不在“已知 K”或“已知满块”的条件下误用有限能量。

尾和进一步给出

\[
 E_{\phi_T^{\rm f}}
 [|K_T|;\ |\partial_EK_T|\le\epsilon|K_T|]
 \le C_0,
\qquad
 \nu_{R,T}^{\rm f}
 (|\partial_EK_T|\le\epsilon|K_T|)
 \le \frac{C_0}{\chi_{R,T}^{\rm f}}.
\]

因此，在真实根质量偏置下，低割边扇区的概率随 susceptibility 发散而消失。

## 割边版确定性上界仍失效

在原有 SQ 尺度上，固定一个充分大的盒子放大倍数 c；无需缺口趋零前提。令 J^cut 为精确割边协方差换成原全格点二点函数乘积后得到的确定性和。原有下界给

\[
 J_{cR}^{\rm cut}(K)\ge
 d_c\frac{\lambda_R^2}{R^4}|\partial_EK|.
\]

结合刚证明的真实概率估计，

\[
 \nu_{R,cR}^{\rm f}(J_{cR}^{\rm cut}\le M)
 \le
 \min\!\left(1,\frac{C}{\lambda_R}
 +C_cM\frac{R^4}{\lambda_R^3}\right)
 \longrightarrow0
\]

对每个固定有限 M 成立。任何概率保持正下界的条件扇区也保留这一结论。全部固定正阶矩发散，而

\[
 E_\nu e^{-\alpha J_{cR}^{\rm cut}}
 \le
 \min\!\left(1,\frac{C}{\lambda_R}
 +C_c\alpha^{-1}\frac{R^4}{\lambda_R^3}\right),
 \qquad \alpha>0.
\]

alpha=1 时仍为 O_c(R^(-1/2))。常数依赖固定 c，不对增长的 c_R 作一致断言。

以上排除了“仅去掉内部边，再对全空间乘积和作分位数估计”的修复。它没有证明真实 L 发散。L<=B^cut=beta_c N_T+J^cut 只给 exp(-L)>=exp(-B^cut)；该下界证书趋零，不代表真实约束概率趋零。

## ARV：信息损失所在图仍保留几乎全部自由方差

同行 QVL 已证明同一实际 proper-Q 记录下的普通方差删除预算不超过 B(delta)<=6delta/c。[ARV 完整证明](../work/affinity-retained-free-variance.md)保留 HLE 下停与其原始归一化，令

\[
 d_k=1-\frac{V_w(H_{k\wedge\nu_\epsilon})}{V}.
\]

当前查询边在回答前已经确定，两种回答删除同一条边。因此 d_(k+1) 在当前查询上可预测，能够与 affinity 密度 M 作精确的离散分部计算，得到

\[
 E_P[M_{\nu_\epsilon}d_{\nu_\epsilon}]
 +\int d_{k+1}\,d\mathfrak H_A^\epsilon
 \le c\epsilon^{-1/2}B(\delta)
 \le\frac{6\delta}{\sqrt\epsilon}.
\]

这里 c=3-2delta 是四阶矩质量，与 NBB 的盒子放大倍数不是同一个量。这个线性预算在每个固定实 Gaussian 尺度成立，本身无需 SQ、缺口趋零或统一初始 Lp 前提。

把它接到 HLE 原有结论时，仍须完整保留同一 H/IP-H 缺口趋零族、固定 1<p<2 下统一 B_p、Lambda_n=delta_n^(-theta) 且 0<theta<1，以及 n_A>=n_0>0。取 epsilon=n_0/12，对任意固定 0<zeta<1，原来的晚期弱源查询类还能加入

\[
 V_w(H_{k+1})>(1-\delta_n^\zeta)V.
\]

排除质量只有 O(delta_n^(1-zeta))；原证明的余量足以保留同一 Hellinger occupation 阈值 n_0/48 和同一原始 P 概率下界 (n_0/(8B_p))^(p/(p-1))。

新增内容是以 affinity 损失加权的线性方差预算。普通原始 P 下的方差保留此前已有 Markov 界，不能重复记作新进展。整个剩余图的自由方差也不代表活跃奇块已经捕获正能量；这些自由场与实际源 current 条件下的自旋仍需区分。

## 现在缺少什么

真实边界协方差等于同一弱化法则下的两个交叉配对项，加上非正的第四累积量：

\[
 \operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)
 =G(a,c)G(b,d)+G(a,d)G(b,c)+\kappa_4(a,b,c,d).
\]

确定性上界同时丢掉了这个抵消和弱化相关函数对 t,u,K 的依赖。内部边冗余现在已经处理；下一项真正缺少的估计，是实际 beta_c N_T+C_T 在真实根质量法则下有一个统一有界的正分位数。把非负成本分成壳层不会自动产生这种抵消。

NBB 由 boundary_frontier 撰写，ARV 由 current_frontier 独立组合和撰写；两份完整独立非作者审阅均由未参与对应证明形成的 global_frontier 完成：[NBB 审阅](../work/review-fk-cut-edge-response-and-boundary-density.md)、[ARV 审阅](../work/review-affinity-retained-free-variance.md)。精确身份、来源深度和实际修订历史保存在[来源索引](../input/batch86-source-index.json)。源图、全晶格／盒内边界、动物数量、极限顺序和质量偏置均在正文中明确记录。报告中两处加号遗漏已另行修正，未改任何冻结主稿。元数据校验不代替数学证明。

同行最新 proper-Q 方差删除预算的[只读对照](../input/batch86-qvl-intake.md)另行保留；它是 ARV 的明确输入，没有混入 NBB 或已冻结 HLE 的假设。fixed pure-power 振幅、全网格场律唯一性、非高斯正振幅以及完整 OS／Möbius／Ward 结论仍待原始模型的新估计。
