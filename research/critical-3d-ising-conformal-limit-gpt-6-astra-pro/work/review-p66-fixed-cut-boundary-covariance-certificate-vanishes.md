# BCV-v1 完整独立数学审查

Unit：**Ising 3.3.1**。审者：**/root/peer_audit_a**。日期：2026-10-12 UTC。

## 1. 判决、唯一对象与角色

**PASS，范围限于 BCV1–20 对原加权几何 covariance-product 证书的衰减定理。必要修订 0，阻塞异议 0，未解决数学异议 0，审者修补 0。** 主稿没有在审查中改动，本文不提供替换证明来补救缺口。作者已有的有限图比较、保留 hit 因子的条件 Jensen，以及取 supremum 前的统一近部余项足以证明其结论。

该判决覆盖下列唯一冻结主稿全部 271 LF、所有 BCV1–20 和未编号论证。还完整阅读来源账 213 LF、作者 freeze 129 LF、探索说明 46 LF。四件总计 659 LF；不将重复读回累加为额外覆盖。

| 对象 | 精确身份 |
| --- | --- |
| 主稿 | /workspace/scratch/feb981e0eb0a/certificate-vanishing/fixed-cut-boundary-covariance-certificate-vanishes.md |
| 主稿字节 | 23,185 bytes；271 LF；CR 0；末尾 LF |
| 主稿 SHA256 | e4ef4d4f83975a27ef93bd395ecfbfec8b4880a1d08625a209cf3e54c7aab58d |
| 主稿 Git blob | f1e3c4caad5b4ed934b6f36b6f72706d4b206604 |
| 来源账 | 11,809 bytes；213 LF；SHA256 868efeb0da7125d7ff05b9febf3eb6c7d557e8a4229b531723e25fb0ce064f3a；blob 7eba1ce278a9c9b1e70fa4dd791861e2bd6d85f2 |
| 作者 freeze | 7,173 bytes；129 LF；SHA256 e2b2456f8471570cf24bff1b1488ce3f76d9487cefbdec9461c8ba2ce32994ef；blob 80e83e72ff887303a5f4563622cc33982e67e66c |
| 探索说明 | 7,579 bytes；46 LF；SHA256 6a3bbc5b25f32aba6de27763ceb8d9d7d26ba4cb829687298fa4574632e7a3b0；blob e0e1e97ad34080bd0313fe42198df8cad0050e02 |
| 作者冻结时间 | 2026-10-12T12:21:37.523796+00:00 |

我未参与 BCV 新步骤的形成，也没有在冻结前看到新稿或向 c 提供推导、补丁。冻结前只按 root 要求准备了已经采用的 ADS 和本 unit 旧来源，完成的旧来源准备记录时间为 12:14:48 UTC。正式收稿后才审查本对象。

我曾撰写本稿采用的旧 NB，并独立审查旧 FCB；这两项身份必须保留。NB 的既有作者接收、c 的旧 NB 审查、我的 FCB 审查及 c 的 FCB 接收均不增加 BCV 票数。本文只审 c 新增的 BCV 证明及其对旧输入的合法使用，不给 NB 另加独立票。作者账所载 root 角色是分配问题并要求明示范围，没有提供新公式或修补；我的独立角色不依赖把 root 当作 BCV 审者。

## 2. 实际来源阅读与采用边界

五份直接旧数学来源均在此前相邻工作中由我本人全文读过，完整内容不是由作者摘要替代；本轮再次读取下列 operative 段并重新核字节。此前全文阅读和本轮局部重读明确分开。

| 来源 | 固定身份 | 本轮新读范围及实际用途 |
| --- | --- | --- |
| FCB，272 LF | blob 8fd05bde038d1561bd034d1db78dcf734a9638c5；冻结 scratch 对象 | LF45–100、133–244；完整 cut 子概率、整侧 flip、跨侧乘积、近源部分和、固定洞/源顺序 |
| NB，329 LF | blob 9dd6c07557c1d8ce2e30a3e06b0016d62390c54d；冻结 scratch 对象 | LF160–234；原加权条件 Cauchy 与全部 gates 的 \(\eta_{R,r}\) |
| BCR，365 LF | blob 0e24bf5a671649e37ac7e7d18f29f3251c197035；ref 7ff512d8cf5a69fa91b8282a1420848d311578e8 | LF1–65、177–240、343–365；原 priors、完整内部 integers、真正 exterior、原矩与 all-real \(q_R\to0\)、固定洞 passage |
| BCO，328 LF | blob eb69bd48d821d8b898b9794ecf67932244188051；ref 2938750acc8837ad139cbce76a253fb0838974cd | LF151–226；原 \(Z_\Lambda\) 无序 pair mass 与 BCO17 的 \(M_B\) |
| CFK，350 LF | blob bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a；ref 7ff512d8cf5a69fa91b8282a1420848d311578e8 | LF1–35、113–165、175–185、256–330；实际 base 双自旋/coin law、F11 第一 replica signs、完整 component 与固定源恢复 |

以上五份此前全文总计 1,644 LF；本轮不重复计数的新读区间共 645 LF。它们的 exact SHA256、路径及之前实际全文读记录在配套 source-ledger 中列明。BCR、BCO、CFK 的本地内容已经在上一 FCB 审查中同固定远端全文逐字节比对；本轮再次核对同一冻结字节，没有将后来 main 或 intake 的摘要代入。

新开启的 primary 是 [ADS arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3)。我在收 BCV 前的旧来源准备中实际阅读了 §1.1 的 plus/free 定义与极限、§1.4 Corollaries 1.4–1.5 的三维最近邻适用条件、Appendix B Proposition B.1 及相关证明。所用事实只有原最近邻临界 plus 磁化为零以及有限 plus 体积的单调极限。没有完整重审 ADS 的随机流主证明，没有给它新的独立票，也没有导入一臂率。

同期只读的本 unit 旧来源是 overlap-buffer-saturation 全部 238 LF、critical-rooted-exhaustion LF1–80、killed-source-critical-passage LF1–78；它们提供已采用的有限条件自旋比较和固定删边解释。后两份不声称本轮全文读。BCV 不需要给任意无限随机删域另加唯一 Gibbs 状态前提。

我此前全文自读过自己的 FCB review、ledger、freeze；本轮又完整读了 c 的 FCB author-acceptance 61 LF 并核身份。它证实旧 FCB 有真实完整接收，不能替代新 BCV 审查。作者来源账里较早的“尚待 readback”状态由其后来独立 freeze 明确更新；这是历史记录，不是本稿审查悬空。

探索说明中的 isoperimetry、coercivity、reflected-screen 路径及额外 primary lookups 均被作者明列为未采用支路。我完整读其 46 LF 并检查其范围与主稿相符，但没有把那些支路引用逐篇重新审成 BCV 的数学前提。CFK 非渗流、BCR 的原矩与 padding 祖先也按实际旧来源合同采用，不声称本次递归全文重审它们。

## 3. BCV1–6：实际 law、权重、cut 与 covariance 定义

BCV1 的 \(\lambda_R,V_R,q_R\) 是原齐次临界 Gaussian source 的量，均有限且正；\(q_R\) 的 all-real 衰减来自 BCR20 及其明列的旧临界输入。本稿没有把这些尺度估计外推到任意有限图或 \(H_K\) 的新 source prior。

BCV2 保留两组独立的原 ordered priors 和原第一源流加第二 vacuum 流。重复 physical marks 保留，只在 current source set 中取 symmetric difference。\(K\) 是完整正支撑 union root，不能替成 \(T_\beta\)、charged core 或第一流分量。BCR5 只有在完整内部 integer arrays、完整 double-zero boundary 和全部 marks 的 \(\mathscr K\) 上才识别真正 double-vacuum exterior；稿中遵守此条件。

\(Z_\Lambda=j(W_E/\lambda_R)1_{\{W_E\le\Lambda\lambda_R\}}\) 是原非归一权重，没有删域重抽 source 或除以 \(E j\)。只用 BCR3 的 \(j^\chi,j^{\min}\) 及原合同允许的限制，\(B\) 固定。后文的解析 source \(f_r\) 只限制测试质量，没有改变生成实验、pool、padding 或 target law。

BCV3–5 的 \(S\) 是在 \(K\) 后、外部图抽样前选出的有限几何集合；\(\Gamma=\partial_{H_K}S\) 只数 exterior 边，不数通向 \(K\) 的边。\(T=H_K\setminus S\) 是实际自由删域侧。\(A_L\) 是全部有限根外边界在该侧的部分，没有固定 anchor 数量上限。

有限协方差矩阵 \(G_L[A_L,A_L]\) 正定：有限温度、有限度下每个有限自旋赋值都有正概率；若一个非零线性组合在所有赋值上为零则矛盾。因此 inverse 合法，固定 finite-hole 极限保留这个性质。没有使用 inverse 各项的符号。\(h\) 是单点自旋对 \(\operatorname{span}\{\sigma_a:a\in A_L\}\) 的投影能量，不是整个 source 的 covariance。

因 \(0\le h\le1\)、两侧 source 支撑不交，\(D\le W_R^2/(4V_R)\) 正确。\(f_r\) 随 \(r\) 增大而逐点减小，故同一 cut 的两因子及其 supremum 都单调。有限 \(S\) 可数，supremum 有明确定义，允许不达最大值。BCV6 使用的是 \(\beta_c\) 的 plus 磁化，绝不是 \(2\beta_c\) 的临界性。

## 4. BCV7–8：紧邻新 cut 的顶点也满足原温度 plus-box 比较

这是必须实质检查的新环节。有限 \(L\) 可以缺边或缺点；并不假定 \(z+Q_s\subset L\)。设 \(D=L\cap(z+Q_s)\)。由于 \(A\cap(z+Q_s)=\varnothing\)，先条件化全部 \(L\setminus D\) 自旋确实是扩大原 \(\sigma_A\) 条件场。

对每个实际外部赋值，内部 Hamiltonian 只有实际存在的边与由这些边产生的边界 fields。先以铁磁边界场序把所有现存外部 spins 提到 \(+1\)，所得 fields 非负。此步可从混合正负场开始，依据的是自旋随边界 fields 单调；没有在混合场下冒用耦合 GKS。

然后把缺少的 cube 顶点作为孤立零场 spins 添入。这不改变原 \(D\) 边际。此时才在非负 fields/couplings 中增加缺边、把内部耦合提高到 \(\beta_c\)、增加缺少的 cube 外侧 plus fields。现有来自 \(L\setminus D\) 的 fields 只能位于 cube 外边界；因为在 cube 内且属于 \(L\) 的点已经全在 \(D\)。所以终点确实是完整 translated plus cube，而不是在 cube 内另有多余 plus fields 的模型。

非负场 GKS 保证这第二阶段不会降低 \(\langle\sigma_z\rangle\)。用全 minus 外部赋值及整体翻转得到对称下界，最后在给定 \(\sigma_A\) 下平均统一上下界。于是 \(\|m_A\|_\infty\le m_s^+\)。

特别是，\(\Gamma\) 旁边缺失的邻点和边在实际条件 law 中保持不存在；补齐它们仅用于上比较。故无需 \(\operatorname{dist}(z,\Gamma)\) 下界。证明不把几何 cut 当原 plus boundary，不用 allocation domain 反射性，也没有对 current hit events 宣称随机单调性。此环节通过，无须修订。

## 5. BCV9–11：正确的独立 signs、Jensen 与保留的 hit 因子

使用的是 CFK 的实际 base 联合法：原温度的独立 \(\sigma,\tau\)，\(q=\sigma\tau\)，以及 doubly aligned 边上参数 \(1-e^{-4J_e}\) 的局部 coins。F11 断言给定完整 \(q,\Omega\)，第一 replica 的 \(\sigma\) signs 在完整 \(\Omega\)-components 上独立公平。它没有断言仅给定 \(\Omega\) 时不同 overlap colors 独立。

再给定 \(\sigma_A\)，若 \(z\) 的 component 未碰到 \(A\)，其第一 sign 仍公平；若碰到，任一已观察 anchor 固定其 sign。于是
\[
 \left|E[\sigma_z\mid q,\Omega,\sigma_A]\right|
 =1_{\{C_\Omega(z)\cap A\ne\varnothing\}}
\]
在 canonical spin extension 下逐点成立。右侧只依赖 \(q,\Omega\)，故 BCV9 用 \(\mathcal B_L\) 记它的期望是合法的。tower 与条件 Jensen 给出 \(E|m_A|\le\mathcal B_L(H_z)\)。没有在已选原 current record 条件下重新假设独立 signs；这一小引理在真正的外部 base spin marginal 中运用。

由于线性预测空间包含在所有 \(\sigma_A\)-可测函数内，\(h\le E m_A^2\)。再用
\[
 E m_A^2\le\|m_A\|_\infty E|m_A|
 \le m_s^+\mathcal B_L(H_z)
\]
得到 BCV10。这里保留了一整个 hit 概率因子。只保留粗略 \((m_s^+)^2\) 会丢掉随后需要的原 source 总预算；本稿没有犯此错。整个证明仅用解析上的条件场扩大，没有把额外信息交给原 Gaussian observer。

在实际几何中 \(z\notin K+Q_r\) 意味着 \(\operatorname{dist}_\infty(z,K)\ge r+1\)。任意外边界 anchor 距 \(K\) 至多一，所以 \(z+Q_{r-1}\) 不碰到 \(A_L\)，无论 \(\Gamma\) 在哪里。非负求和得到 BCV11 的 \(C_L^r\le m_{r-1}^+T_L^r\)。\(r=0\) 单独用旧 \(h\le\mathcal B_L(H_z)\)，没有引用未定义的 \(m_{-1}^+\)。

固定有限 \(A,z,s,K,S\) 后，free outer limits 给有限自旋分布收敛，正赋值概率保证相应 conditional means 的分母不消失。完整 signs 合同由既有固定洞 CFK/BCR passage 提供。稿中没有为随 \(R\) 增长的 \(A\) 要求统一 eigenvalue 下界，也没有把局部 counts 收敛当成完整 component 收敛。

## 6. BCV12–14：保留 \(A_\Gamma^2\) 的子概率与同一个原 pair mass

FCB 的 exact law 是
\[
 E_{\mathcal B_H}[1_{\Gamma\ {\rm closed}}F]
 =A_\Gamma^{-2}
 E_{\mathcal B_{H^\circ}}[F e^{-2\beta_c N_=^\Gamma(q)}].
\]
两个 spin replicas 各产生一个原 spin tilt normalizer，所以分母为 \(A_\Gamma^2\)。\(1\le A_\Gamma\le\cosh(\beta_c c)\) 来自单 replica 整侧翻转。没有除以 closed-cut 概率，也没有把该条件 law 称为自由 product law。

对 uncolored \(F\)，在已删 cut 的自由 product 中翻转整个 \(S\) 侧的第二 replica \(\tau\)，保持 \(\Omega,F\) 不变并把 \(\sum_\Gamma q_uq_v\) 变号。平均后得到 \(e^{-\beta_c c}\cosh(\beta_c\sum q_uq_v)/A_\Gamma^2\)，从而得到 \(k_t\)。独立的是断开的两侧 base measures；同侧各 overlap component 的颜色不需独立。\(c\le t\) 时使用 \(k_c\ge k_t>0\) 正确，\(t=0\) 时 \(k_0=1\)。

在原 closed-cut 事件上 \(S\) 是有限完整 \(\Omega\)-component 的并，所以每个跨侧触边 pair 的原 BCO cut 值至多 \(c\)。该 pair 有唯一的 \(S\) 端，因此两个 hit masses 的乘积恰为无序跨侧 pair sum，没有额外二倍。用两侧独立性取期望，再把该非负子和放入同一个原 exterior pair integral，得到
\[
 k_t T_S^rT_T^r/V_R\le\widetilde u_{R,t,r}(K).
\]
乘两个 BCV11 因子并取几何 supremum 即 BCV14。右端已经是在真实外部 law 中积分的、与 \(S\) 无关的量；没有把 \(\sup_S E_\Omega\) 变成 \(E_\Omega\sup_S\)。BCV13 的 \(u,\widetilde u,n\) 均沿用完整 components、原 \(V_R\)、原 BCO cut 和原 \(Z_\Lambda\) 外权重。

## 7. BCV15–16：近部差额的测试函数与统一余项

对每个固定 \(S\)，\(a_L=C_L^r,d_L=C_L^0-C_L^r,b_L=T_L^r,e_L=T_L^0-T_L^r\) 都非负，且 \(a_L\le b_L,d_L\le e_L\)；后一不等式是对 source 近部逐点使用旧 \(h\le hit\)，并非从两个不等式相减而来。因此 BCV15 的三项展开及逐项比较方向正确。

随机测试 \(F=X_S^0X_T^0-X_S^rX_T^r\) 在任意 \(\Omega\) 上通过 \(\Omega\setminus\Gamma\) 的侧内 components 定义。这一主稿冻结前已有的说明消除了在 open cut 图上 components 跨侧的歧义。\(F\) 非负、uncolored、依赖 cut 外图；所以可以直接放进 BCV12。在 comparison product law 下，独立性使 \(E F=T_S^0T_T^0-T_S^rT_T^r\)。

在原 closed cut 上，侧内 components 就是真正的原完整 components。每个测试中的跨侧 pair 触边且 cut eligible，其权重正是 \(W_DW_{D'}-b_D^rb_{D'}^r\)。故该随机测试是定义 \(V_R n_{R,t,r}(K)\) 的全体非负 pair 差额的子和。得到的
\[
 (C_S^0C_T^0-C_S^rC_T^r)/V_R
 \le k_t^{-1}n_{R,t,r}(K)
\]
使用同一个 \(n\)，与被尝试的 \(S\) 无关。

因此逐个 cut 的 \(C_S^0C_T^0/V_R\) 都至多 \(D_{R,t,r}+n/k_t\)，再取 sup 就得到 BCV16。没有减两个不同 maximizers，也不需要 sup 达到。余项是 source 近部质量，不限于某个完整 component 整体包含于 \(K^{+r}\) 的事件。这个范围恰由 FCB17–18 对 NB 已付中间积分的使用支持。

## 8. BCV17–18：全部 gates 的原非归一预算

BCO16–17 以实际 attachment \(h_D\ge p_1\) 和 BCR14 的条件二次矩给
\[
 E[Z_\Lambda u_{R,t}]
 \le \frac{2}{p_1^2}E[Z_\Lambda\bar Y(K)]
 \le M_B=\frac{2c_pB\,315^{1/4}}{p_1^2}.
\]
这里用原 \(p_D=\tanh^2\beta_c\)、\(c_p=\sqrt2/p_D\)、\(p_1=1-e^{-2\beta_c}\)，没有在外部 FK coin 参数与 parity padding 参数间混用。

FCB17 的逐样本近部差额至多 \(W_{K^{+r}}\sum_{D\in\mathcal D_\partial}W_D\)。NB7–8 支付的恰是其原外部条件积分及原 \(Z_\Lambda dP_R\) Cauchy，故
\[
 E[Z_\Lambda n]\le
 \eta_{R,r}=\frac{2c_pB}{p_1}(2r+1)^3
 315^{1/8}\sqrt{\theta_R},\qquad
 \theta_R=(105\sqrt3)^{1/6}(2q_R)^{1/3}.
\]
相关的原 pool、root、selection 没有被拆成独立均值；权重始终在同一真实积分中。BCV 没有把 NB 的整个近簇 sector 误说成足够支付所有近源部分，采用的是 FCB 已明确扩展后的 pointwise bound。

将 BCV16 乘 \(k_t\)，代入 BCV14，再在原 complete-record law 下乘 \(Z_\Lambda\) 并积分，正好给 BCV18：
\[
 0\le k_t E[Z_\Lambda D_{R,t,0}]
 \le (m_{r-1}^+)^2\widetilde{\mathcal U}
      +(\mathcal U-\widetilde{\mathcal U})
 \le M_B(m_{r-1}^+)^2+\eta_{R,r}.
\]
所有 \(V_R^{-1}\) 已经在 \(D,u,n,\mathcal U\) 定义中，原 \(\lambda_R^{-1}\) 在 \(Z_\Lambda\) 中，没有漏乘或重复乘。预算不出现 \(\Lambda\) 因子，故包含无 gate 和任意确定性 gate family。也没有 \(1/Ej\) 或一个先行正 selected mass 假设。

## 9. BCV19–20：固定 cut、all-real \(R\)、辅助半径与 growing cut

对每个固定 finite \(t\)，\(k_t>0\) 是常数。先固定整数 \(r\ge1\) 并取 all-real \(R\to\infty\)，由原 \(q_R\to0\) 得 \(\eta_{R,r}\to0\)。然后 \(r\to\infty\) 使 \(m_{r-1}^+\to0\)。这证明 \(E[Z_{\Lambda_R}D_{R,t,0}]\to0\)，不需要 plus 磁化的任何数量率。

对任意确定性非负整数 \(\rho_R\)，\(D_{t,\rho_R}\le D_{t,0}\)，所以 BCV19 的第二结论没有 \(\rho_R\) 的慢增长要求。其所有 \(j_R,\Lambda_R\) 一致性来自同一个固定 \(B\) 的预算，不等于对任意 integer-predictable mask 新授予 BCR3 合同。

作者给的替代辅助半径 \(r_R=\max\{1,\lfloor q_R^{-1/36}\rfloor\}\) 也正确。\(q_R>0\) 且趋零使 \(r_R\to\infty\)；\((2r_R+1)^3q_R^{1/6}=O(q_R^{1/12})\to0\)。这个 \(r_R\) 只用于解析分割，和命题中的任意 \(\rho_R\) 不混淆，也没有改变 source 或 observer。

BCV18 右端不依赖 finite \(t\)，故同一慢辅助半径给任意 finite-valued 确定性 \(t_R\) 的
\[
 k_{t_R}E[Z_{\Lambda_R}D_{R,t_R,\rho_R}]\to0.
\]
只有乘过 \(k_{t_R}\) 的结论在该范围得到证明。稿中明确没有除去随 \(t_R\) 衰减的 \(k_{t_R}\)。\(a_t/k_t=e^{-\beta_ct}/2\le1/2\) 正确，所以 FCB16 的整个显示 lower quantity 也趋零。没有给 \(t=\infty\) 一个正 comparison constant。

先完成 fixed-\(K,S,A\) outer-volume passage，再在 fixed real \(R\) 恢复 summable source、可数 finite \(S\) 及完整根记录和两组原 priors；最后才变化 \(R,r,t\)。所有 fixed-\(R\) 量由 \(W_R,V_R,\lambda_R,B\) 控制而可积。阈值、cap 和 guard 是在已构造的原 law 上求值，稿中不声称有限体积停止规则在 equality thresholds 上连续。

## 10. 零端点、观察场、结论边界与原问题

空 \(A_L\)、空侧、零 selection 和 \(B=0\) 按约定都给零，不取空 inverse 或除以 selected mass。\(t=0\) 可合法使用 \(k_0=1\)。\(r=0\) 的测试仍是 exterior 上完整 \(w_R\)，不把 \(K\) 本身算入 exterior。重复 marks、零 parity source 与 marked singleton 由原 BCR 约定继承，未删掉对角物理扇区。任意固定 nonzero Gaussian source 的 \(V_R,\lambda_R\) 均正。

正文中出现的 \(K\)、固定 sides、exterior sample、\(\sigma_A\) 以及完整 \(q,\Omega\) 都用于条件证明。没有把这些新信息提供给原 Gaussian observer，也没有以全空间非线性可预测性代替 pool 信号。主定理不涉及更换 \(\alpha_R\) 或新的噪声极限。

新结果严格排除了 FC14 的全 anchors、预选几何 cut、单点线性边界预测能量乘积作为固定 \(t\) 的正 FC21 证书。它超出了旧 FCB20 的 bounded-anchor 失败范围，原因是新的 plus-box hit 因子与统一近部余项；这是一项有内容的证书上界。

反向结论没有证明。BCV10 允许该线性预测能量仅占实际 hit mass 的趋零部分，所以证书趋零不能推出 \(\widetilde{\mathcal U}\)、\(\mathcal U_{\rm far}\)、\(\Xi\)、root response 或完整 \(\mathcal J\) 趋零。BCO 的 actual component cut 仍可在外部图实现后选择。原 NB10 的正量、P60.28 费用、原 pool 正响应和 O1–O5 仍未支付。没有把有限 cut 的充分证书失效说成真实响应不可能。

旧 FCB 的 lower inequalities 及其独立 PASS 不因新结果而失效；BCV 是证明其某一正前提在本 regime 不成立的分离续篇。没有修改旧 theorem，亦不把旧 review 算为 BCV 票。主稿这部分未编号范围说明与实际证明一致。

## 11. 冻结前核验与审查交付

本次审查完整覆盖所有公式和连续正文；核心局部比较、条件 Jensen、cut 子概率和 superseding remainder 均按实际法独立检查。未发现需要改稿的数学问题。没有 numerical smoke test、CAS、枚举、数学 checker 或收到的 helper；只用了源文本、书面推导及自写 byte/hash 账务程序。

在正式反馈前，完成本文与配套 ledger 的完整自读，重新核主稿、来源账、作者 freeze、探索说明和其 11 个旧 guard 身份，并另立 review-freeze。本文写入自己新的 scratch 目录；未改 BCV、FCB、NB、own canonical、peer、旧 review 或论坛，也未读 AGENTS2。未把作者未来接收预记为事实。

**最终判决：对上述精确冻结 BCV-v1 的完整、有限范围 PASS；必须修订与未解决异议均为零。** 此票只属于 c 的新 BCV 证明，原研究主问题仍未解决。
