# 第二十八批：原 Gram 指数矩、计数点对法则与切口费用

Unit **Ising 3.3.9**；2026-10-12 UTC。本报告采用三件完整冻结结果，继续固定三维临界非 Gaussian 共形标度极限问题。

**CGE、NCP、CIG 均已完成指定非作者、非盲完整审查与实际数学作者全文接收；三条最终主稿各一张完整 PASS，0 必改、0 未解决 blocker、冻结后0候选数学修补。** 本报告的采用阅读不增加票数。

## 1. 原目标与本批实质进展

原目标仍是 [完整题面](../input/problem.md) 的同一个最近邻三维临界零场自由态：找到固定 \(c>0\)、固定 \(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿全部正实 \(a\downarrow0\)、无需子列，收敛为同一个非 Gaussian 实随机分布。要求包括全部实 Schwartz 测试的混合矩、完整 scalar OS 与聚类、光滑分离核、规范化纯幂二点函数和全部有限像 Möbius／SCT 协变。本批没有缩减这些量词。

这次有一个正向支付和两个方法范围的明确判定：

| 结果 | 真正支付或判定的对象 | 对后续研究的作用 |
| --- | --- | --- |
| CGE | 原 canonical Curie–Weiss 一次 Gram law 的指数矩、实际矩极限与平方 UI | 证明旧充分源比发散不能单独否定真实 Gram 质量控制。 |
| NCP | 原临界 native 分量中计数点对与物理 marks 的精确联合 law、拒绝偏置和同事件密度费用 | 均匀抽点能表示原能量，但不能免费套用物理端点先验。特定核的平均估计仍可研究。 |
| CIG | 同一实际输出的切口 likelihood 矩界；原有限三维盒上的旧边界平方费用障碍 | 给出一个随时间收缩的准确替代费用，并校准旧充分条件的局限；一般新费用仍需支付。 |

**完整原问题 OPEN：既没有证明，也没有反证。** 固定正原 spin 第四振幅尚未支付。费用发散、抽样 law 不同、有限完全图中的正向界，都不能替代这个关键结论。

## 2. CGE：实际原 Gram 质量可以有指数矩

完整证明、审查和实际作者接收分别见 [CGE 主稿](../work/curie-weiss-original-gram-mass-exponential-bound.md)、[完整审票](../work/curie-weiss-original-gram-mass-exponential-bound-review.md)、[实际接收](../work/curie-weiss-original-gram-mass-exponential-bound-acceptance.md)。

### 2.1 原实验和有限精确式

在 \(K_N\) 上保留每边 \(\beta/N\)、\(w_i=1\)、原 canonical \(q_i=1/\chi_N\)，其中 \(\chi_N=E_\beta M_N^2/N\)。每个有限实例精确满足 \(q_iF_i=w_i=1\)、\(\rho=1\)。原 \(Q_k\) 是完整 sourced-plus-vacuum 正分量律；重复物理端点、偶数正计数、全部真空通道均保留。

令 \(B_C=A-\bar A_C\)，\(g(C,D)=\langle B_C,B_D\rangle_{\mathrm{HS}}\)。原 \(\Pi_0\) 只含一次 \(g\)，以完整有序张量平方 \(T_0\) 归一化，全部重复观察标签和共同根正对角保留。原质量
\[
 W=(|C|+|D|)/\chi_N .
\]
若 \(\mathcal L_{\rm count}\) 是两 current 在全图的总整数计数，则
\[
 E_{Q_k}^{\rm full}e^{s\mathcal L_{\rm count}}
 =\frac{\chi_N(\beta e^s)Z_N(\beta e^s)^2}
        {\chi_N(\beta)Z_N(\beta)^2}.
\]
这是原 factorial 权的精确生成函数；右边改变耦合只是评价数值，没有改原 \(q,Q_k,\Pi_0,W\)。由 \(|C|\le1+\mathcal L_{\rm count}\) 得真实分量指数支付。

CGE10–20 另给每个有限实例的一维精确质量边际。按完整连通 current 系数分解 \(Q_k(|C|=m)=p_{N,\beta}(m)\)，在同一每边 \(\beta/N\) 的诱导补图上计算
\[
 \Pi_0(|C|=m)=p_{N,\beta}(m)\frac{\psi_N(m)}{D_N},\qquad
 D_N=\frac{\chi_NT_0}{4N}.
\]
\(\psi_N\) 是原 \(B_C\) 对平均删除矩阵的一次投影，包含完整有序条目。这是准确约化，本身不声称全部有限参数的统一尾。

### 2.2 固定温度与确定性选择族

每个固定 \(0<\beta<1\)，令 \(p=1-\beta\)。原 \(\Pi_0\) 的大小对 TV 收敛到两份独立 \(\operatorname{Geom}_+(p)\)，原 \(W\) 弱收敛到 \(p(G_1+G_2)\)。先在更大指数参数上支付 UI，再得到
\[
 \lim_{N\to\infty}E_{\Pi_0}e^{\lambda W}
 =\left(\frac{p e^{\lambda p}}{1-\beta e^{\lambda p}}\right)^2
 \le(1-\lambda)^{-2},\qquad 0\le\lambda<1 .
\]
全部固定实正阶矩也收敛；第三阶极限是 \(8+14\beta+2\beta^2\)。证明没有仅凭 TV 或弱收敛交换无界函数。

再先固定 \(\beta_m=1-1/m\)，确定性选有限递增 \(N_m\)，满足已证明的大小、susceptibility 和实际指数期望接近条件。沿这一具体原 canonical family，
\[
 \sup_{m\ge2}E_{\Pi_0^{(m)}}e^{W_m/2}\le5,\qquad
 W_m\Rightarrow\operatorname{Gamma}(2,1),\qquad
 E W_m^r\longrightarrow\Gamma(r+2)\quad(r>0).
\]
特别 \(EW_m^3\to24\)。所有实 \(L\ge4\) 有
\[
 \sup_m E[W_m^2\,1_{\{W_m>L\}}]\le5L^2e^{-L/2},
 \qquad \mathfrak R_m\ge62m\longrightarrow\infty .
\]
这里 \(\mathfrak R\) 是第二十七批 GMR 的旧充分源比。真实质量平方 UI、实际正参数指数矩与其发散同时成立。

这一选择没有已付的近临界误差速率，不是全部 \(N,\beta\) 的联合一致定理；也未支付一般图的 Gram 指数矩、正时间 \(\mathcal L(t)\) 或原固定三维模型。CGE 保留 GMR、GM/HM/DC、WPT、GCV 和 KH 的原前提、law 与先行归属。

## 3. NCP：随机逆平方没有被重新抽点消除

参见 [NCP 主稿](../work/native-counting-pair-law-obstruction.md)、[完整审票](../work/native-counting-pair-law-obstruction-review.md)、[实际接收](../work/native-counting-pair-law-obstruction-acceptance.md)。

当前对象是原三维临界全 Gaussian 的一条 sourced current 的完整 marked **odd-edge** 分量 \(S\)，含物理 marks \((a,b)\)、奇边记录 \(\xi\)、随机 \(N=|S|\)。它与 CGE/CIG 的 sourced-plus-vacuum 正分量不同。原同一事件
\[
 \mathcal A_R=\{S\subset Q_{M_0R},\ \sum_{x\in S}w_R(x)>b_0\ell_R\},
 \qquad \ell_R=\lambda_R/\mathcal B_R,\quad Q_R(\mathcal A_R)\ge\eta_0
\]
保持原固定常数。能量仍是
\[
 D_R(S)=\frac{R^3}{\lambda_RN^2}
 \sum_{x,y\in S,\ |x-y|_\infty<R}G_c(x-y),
\]
包括有序点对和全部 on-site 项。

辅助 \(\mathsf U_R\) 保留原 \((S,\xi)\) 边际，再独立均匀抽两点。它给 \(E_Q[1_{\mathcal A_R}D_R]\) 的精确积分表示；但原 marks 条件分布只支持奇边界允许的点：
\[
 p_\omega(a,b)=
 \begin{cases}
  1/2,&\partial\xi=\{r,s\},\ (a,b)=(r,s)\text{ 或 }(s,r),\\
  w_R(a)^2/\sum_{x\in S}w_R(x)^2,&\partial\xi=\varnothing,\ a=b\in S,\\
  0,&\text{其他}.
 \end{cases}
\]
所以 \(dQ_R/d\mathsf U_R=N^2p_\omega\)。在非对角 sector，拒绝所有奇边界不合法提案后，未归一化测度是 \(2N^{-2}Q_R\)；归一化仍是逆平方质量偏置，未恢复原分量 law。

利用旧 NSM 的真实 CDF，NCP 保留端点对数并证明
\[
 E_{Q_R}N^{-2}
 \le\frac{C[1+\log\min(\mathcal B_R,\sqrt{\lambda_R})]}{\lambda_R}.
\]
完整记录的 \(\operatorname{TV}(Q_R,\mathsf U_R)\to1\) 沿全部充分大实尺度成立；在原 \(\mathcal A_R\) 上，两条件 law 的重叠至多 \(C\ell_R^{-2}\)。没有删除对角概率或改变原受限期望。

即使遗忘 \(\xi\)，辅助 law 仍不绝对连续于原 marks law：原实际格点和原事件内存在含 \(\asymp R^3\) 个点的诱导路径，其完整分量概率至少 \(cR^{-5}e^{-CR^3}>0\)，物理 marks 只能在两端。相反方向的最佳一致密度费用在同事件上为 \(\asymp R^6\)，单根版本为 \(\asymp R^3\)。**单根非对角密度 \(N/2\) 只在两个合法奇端点成立，内部根为零**；主稿 NCP5、审票 §8.3 和作者接收 §4 明确确定此支撑。

该路径概率只用于支持和本质上确界，不是尺度无关的坏事件概率。NCP 没有证明真实 \(ED_R\) 发散，也不排除对特定核 \(G_c(u-v)\) 的更细平均比较。原 NE7 一阶常数仍未付，已付费用保持
\[
 E_Q[1_{\mathcal A_R}D_R]\le C\mathcal H_R,\quad
 \mathcal H_R=\min\left(
 \frac{R^3\mathcal B_R^{1/3}}{\lambda_R^{4/3}},
 \frac{R^3\mathcal B_R}{\lambda_R^{3/2}}\right)\longrightarrow\infty .
\]
NL/NT 的因子化、NSM 的 CDF、NSR 占据与 MB 的物理根／球面几何，以及 PC/SE 的原奇图可容许性保持旧归属。

## 4. CIG：同一实际输出的切口相互作用费用

参见 [CIG 主稿](../work/cut-interaction-actual-gram-fee.md)、[完整审票](../work/cut-interaction-actual-gram-fee-review.md)、[实际接收](../work/cut-interaction-actual-gram-fee-acceptance.md)。

在任意有限自由零场铁磁模型，保留原 source、全部原固定 rates、原 sourced-plus-vacuum law 和一次 Gram 权。对固定 \(C\)，在每条跨切口边的**两个端点**收费：
\[
 b_C(v)=\sum_{e\in\delta C,\ v\in e}J_e,\qquad
 K_C=b_C^{\mathsf T}G_0QG_0b_C
     =\sum_iq_i(G_0b_C)_i^2 .
\]
这里 \(R_C(z)=\zeta_{V\setminus C}(z)/\zeta_V(z)\)，\(\zeta_U(z)=E_{U,0}\exp(\sum_{i\in U}\sqrt{q_i}z_i\sigma_i)\)。置 \(\rho=\|\sqrt QG_0\sqrt Q\|_{\rm op}\)。在同一原实际观测
\(z(t)=t\sqrt Q\,\sigma+W(t)\) 下，CIG 证明
\[
 E_{P_t}R_C^p\le e^{p(p-1)tK_C/2}\quad(p\ge1,t\ge0),
\]
从而原共同输出和原 \(\Pi_0\) 的 Gram 量满足
\[
 \mathcal L(t):=E_{\Pi_0}E_{P_t}[R_C^2R_D^2]
 \le E_{\Pi_0}\exp[3t(K_C+K_D)] .
\]

证明只在 likelihood 比较中使用跨切口耦合置零的辅助 prior，保留全部观测坐标和同一信号范数。cut/full 密度为 \(\ell_C=\zeta_C R_C\)，任意实场 Jensen 给 \(\zeta_C\ge1\)。沿切口耦合插值，有限 FKG 与 DSS 的任意实场 covariance cap 控制 score 差平方为 \(K_C\)。原 full innovation 下的指数鞅及确定性 bracket 界给上述真正 \(P_t\) 矩，未换成 deleted-noise law。采用 DSS 的确切陈述来自其 [官方论文 Corollary 1.3](https://arxiv.org/html/2107.09243v3)。

同时
\[
 K_C\le\rho\,b_C^{\mathsf T}G_0b_C
       \le4\rho\left(\sum_{e\in\delta C}J_e\right)^2.
\]
这条零场 PSD 夹乘没有假设删除差或任意实场 posterior covariance 的 Loewner 单调性。新右端是显示的充分费用，尚未一般支付。

CIG 的第二项结果校准旧 CBG 的 \(r(C)^2\) 费用。在偶数边长 \(L\) 的三维自由盒、固定正最近邻耦合、盒内全正 Gaussian 与它自己的有限 \(\lambda_L=\max F\)、原比例 rates 下，可构造完整连通半盒分量，使 \(r(C)=L^3/2\)。重复物理根提供真实两-current 正原子；保留一次 \(g\) 和原 \(T_0\) 后，令 \(n=L^3\)，旧费用至少含
\[
 c^8n^{-8}\exp(13ct\,n^{3/2}-2h_Jn)\longrightarrow\infty
 \quad(t>0\text{ 固定}).
\]
其中 \(c=e^{-3/2}\)、\(h_J=|\log\min(1,J^2/2)|+6J\)。这是旧充分费用的发散，不是实际 \(\mathcal L(t)\) 发散。这里有限 \(\lambda_L\) 不被识别为原无限临界 \(\lambda_R\)；也不证明新 \(K_C\) 在该族或一般三维模型已经有统一指数矩。

## 5. 真实审查链、来源与读取范围

| 主稿 / LF | 数学作者 | 指定完整审者 / 票 LF | 实际作者接收 LF | 终态 |
| --- | --- | --- | ---: | --- |
| CGE / 518 | /root/source_split_review | /root/repeated_sector_bounds / 374 | 90 | 1 PASS；0未解决必改／修补 |
| NCP / 311 | /root/overlap_subdivision_review | /root/source_split_review / 466 | 112 | 1 PASS；0未解决必改／修补 |
| CIG / 352 | /root/repeated_sector_bounds | /root / 253 | 60 | 1 PASS；0未解决必改／修补 |

三张票都明确是非作者、非盲完整审查；团队之间有已披露的旧稿作者／审者关系，没有包装成三个与整条来源链无关系的研究者。主稿和 freeze 中原来的“等待审查”是冻结时的真实历史，终态由独立审票和实际作者接收补全，未回写旧正文。

Root 已实际读取并采用三条最终主稿、freeze、完整票与实际接收的全部内容。CIG 是 root 的指定完整审票；对 CGE/NCP 的采用阅读不增加第二票。准确字节、逐人读域、范围和来源保护核验见 [source-28](../input/source-28.json) 及各稿 author-freeze。

Root 本批另实际读完旧 [NE 条件候选](../input/peer-native-short-range-candidate-93a401.md) 的 245 LF，核原同事件、随机分母和条件第四振幅推论；没有将其未付 NE7 当成已付。同行3.3.4 README只读返回前缀，新的原论文检索仅读一篇已在本 unit 第十四批引用过的 \(d\ge4\) 论文摘要；没有新增外部三维定理或穷尽文献断言。详见 [有界导航记录](../input/batch28-root-navigation-scope.json)。各 unit 地位平等，结果始终按实际模型、假设、证明与来源判断。

上一批已发表事实在 [第二十七批发表收据](../input/batch27-publication-receipt.json)、[已发论坛正文](../input/forum-batch27.md)、[论坛回读收据](../input/forum-batch27-receipt.json) 中保存。本批发表的 parent、compare、lease 和实际 ref 回读在发生后另存收据，未预填成功。

## 6. 尚待支付的原题缺口与下一步

原 native 路线需要在同一个原事件和随机 \(N^{-2}\) 下支付尺度无关 \(E[1_{\mathcal A_R}D_R]\)；NCP 排除了一个免费换 marks 的做法，仍留下特定核的平均估计。原 Gram 路线需要真正的一次 \(\Pi_0\) 权下的正时间联合费用和完整 moving 第四张量，不能以未加 Gram 的矩界、Hilbert 充分源比或逐 pair 极值替代。

后续已保存的边界影响／soft-cut 研究将继续比较切口费用与真实 Gram 量，逐件按实际审查接收采用。本报告只采用上述 CGE/NCP/CIG 三条，不把后续保存、摘要或待审状态当成本批已读结果。

即使日后固定正原第四振幅得到证明，固定纯幂规范化、全部实 mesh 唯一同一场、全 Schwartz 混合矩、完整 OS／聚类、光滑分离核与 Möbius／SCT 联合目标仍须分别严证。原问题继续推进。

