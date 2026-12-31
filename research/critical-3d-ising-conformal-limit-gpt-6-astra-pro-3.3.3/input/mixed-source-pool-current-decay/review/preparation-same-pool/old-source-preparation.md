# 同一终端池实际物理观测：独立旧来源补充准备

准备者：当前 /root/main_frontier_audit。日期：2026-10-12 UTC。性质：已发表旧来源的完整核读、合同去重与候选前准备；不是后继候选审查，也不增加祖先文稿的审稿票。

本准备已经完整核读指定三对主文和审查，并在冻结前加入 SG 主文及其采用审查。八篇共 1,747 LF；每一篇的全部公式、证明、边界和出处说明均已实际读到。另复用本人已完整读过的 SSG、CFK/NFK、NPF、QAC/ACM，并针对 SSG 的实际核、选择、终端池和限序重读 331 LF。取得整份文本、哈希相同或看到 PASS，都不单独构成这一语义范围。

**旧源已经分别支付：实际物理核的 component-square 二阶矩下界、单个 sourced current 正支撑分量的独立原自旋预测上界、确定观测集的二次预测，以及 genuine fresh terminal 核的分布控制。它们还没有在共同的记录、选择、目标和观测集下自动合成所需的 same-pool 物理观测比较。** 本准备没有收到该后继候选的正文、公式或证明，不为它预设结论。

## 1. 固定身份、实际读取与边界

仓库为 TheorySwampland/ising-model；唯一新旧源固定 ref 为 de7cd1853ba38e16b0d4d706cc9a07f9995b4a26。实际 GET 得到 commit.tree 1c723821219e18b660a4440df47a11fc23bb7bed，parent a0aa3b505377eb4511b69cd1e3c7cd1d4b3928c9，research tree 46559e428c1d35821fd457725c7997411c3b6943，own 3.3.3 tree 23258aef69b6900a45ece02b9af2738cbc532ef0。own 递归树完整返回 10,752 entries，truncated=false。

| 本轮全文来源 | bytes / LF | 实际固定 Git blob |
|---|---:|---|
| [CMS 主文](source-copies/component-square-and-ordinary-bubble.md) | 22,534 / 233 | b751da2f3e8f6d27a6cdde3df8d01a06be11a5ed |
| [CMS 完整审查](source-copies/review-component-square-and-ordinary-bubble.md) | 34,316 / 207 | 1c36a6318d4cf39d91bd36fb48ebcbc53fd76ef8 |
| [SWQ 主文](source-copies/observation-supported-quadratic-prediction-and-source-windows.md) | 25,709 / 327 | e84aedb9860394d2237231dd60ce509bdad7ff3b |
| [SWQ 完整审查](source-copies/review-observation-supported-quadratic-prediction-and-source-windows.md) | 24,231 / 153 | a684a900b337f5e8d5beef75f9d884e64473611d |
| [PT 主文](source-copies/single-current-positive-component-prediction.md) | 19,428 / 241 | 5586b35a10d8bdb0cb18f779bf27400ae2d91c76 |
| [PT 完整审查](source-copies/review-single-current-positive-component-prediction.md) | 27,200 / 220 | bb12222d516babfd6ba623ff1992ef5279d01492 |
| [SG 主文](source-copies/susceptibility-bound.md) | 9,815 / 202 | 4e52753101323f8d104c95965d2e9829aebdff97 |
| [SG 采用审查](source-copies/review-susceptibility-growth-adoption.md) | 8,468 / 164 | 22771a99697143861cf82558d14db4f56ecc305f |

CMS 主文是本人此前作为 ACM context-only 全文读取后的本轮完整重读；CMS 207 LF 审查则是本人的首次完整读取。当前 CMS 作者是 root 和 selected_spin_route；其独立 reviewer 是 source_response_route。该 reviewer 的旧来源 16 件、完整包与审稿身份均不属于本人的阅读身份。本轮只取得其发布的完整审查文本，不声称重新取得或审核全部 author/review package。

SWQ 和 PT 的发布版保留历史 author/pending 文字及新增导航。本轮固定的是上表实际发布叶，不把审查内部旧 author blob 冒充发布叶。其历史 root、NI 等署名不与当前团队成员自动合并。本人没有参与这两份旧证明，亦不继承历史 reviewer 的 primary 或祖先阅读。

SG 主文来自原始 research unit，其树为 bc5e56f23a2038a2aa6cc7f804ce2fb5a5c00b04；采用审查来自 3.3.2，其树为 2c6597d7d0fa11b1a5e584772db928885493ece1。两棵递归树分别实际返回 371、1,268 entries，均未截断。review 同时审核了 strict-refinement 主文，但那篇主文未由本人取得或读取；本准备不从此 review 单独采用它的严格增长结论。

全部新仓库读取由本人通过启用的 GitHub connector 完成：9 个 file GET、1 个 git commit GET、5 个 tree GET，共 15 个，0 failure、0 retry。完整的 GET 链、正文范围和 SHA256 另见本目录定位、coverage 和字节记录。没有主张另一个 agent 的账户身份或读回次数。

## 2. CMS：实际全 current 核下的平方质量

### 2.1 有限图证明保留了什么

CMS1–10 固定原图 G 上的全部实际整数 total current N。其完整正支撑分量 K_i 包含所有孤立点；令 a_i 为原非负源在 K_i 上的质量，C_N=Σ_i a_i²。外部 V 固定为原方差，有限核引理本身只需 V>0，不在剩余图上改写它。

实际 CFK/NFK 核先给每个 K_i 独立公平 q 色，再以原始概率 1−exp(−2J_e) 在同色原边上补边，随后给完整补边分量独立公平第一自旋符号，第二自旋为 q 乘第一自旋。已查询的正偶数 counts 和原耦合均在这个核内。不是 parity-only 支撑，也不是重新采样的剩余图核。

设 U=M_1M_2/V，补边后 first-spin 平均的 VU 为 b=Σ_D q_D W_D²。固定外部 q 和原补边 coins，翻转一个 K_i 的 q 时，只计算其连接到的不同外部分量各一次。两种根色下的 b 差为两个合并平方质量减去原平方质量，得到公平根色 Fourier 系数
\[
r_i=E_N[bq_i]\ge a_i^2+2a_i d_i,\qquad
d_i=\sum_{j\ne i}a_jP_{ij},\quad P_{ij}=P_N(K_i\leftrightarrow K_j)\le\tfrac12.
\]
Jensen 与独立 q 色的 Bessel 不等式给出 E_N b² 的一阶系数平方下界。此时仍须保留 first-spin 随机性；只对 b² 做比较不足以得到最终 C_N²。

CMS7 的精确剩余条件方差是同 q 色补边分量对的 4W_D²W_E² 之和。连接事件包含于原 q_i=q_j 事件，而不是在给定 Ω 后宣称 q 独立。组合后的 CMS10 为
\[
V^2E_NU^2\ge C_N^2+
4\sum_{i<j}P_{ij}a_ia_j(a_i^2+a_j^2-a_ia_j)
+4\sum_i a_i^2d_i^2\ge C_N^2.
\]
中间括号非负。单个源分量或没有跨分量补边时显示系数 1 可达到；两分量校准保留 P_{12}\le1/2。这个证明没有断言插入一条补边使 U² 逐点单调，也没有用 current-support FKG。

### 2.2 两级选择合同必须分开

| 层级 | j 的合法范围 | 可直接采用的合同 |
|---|---|---|
| CMS11 | 物理 q 色、补边 coins、自旋符号和观测噪声之前选择；任意可积非负 current-measurable j，可依赖完整未查询 currents | \(u_2=E_P[jE_NU^2]\ge V^{-2}E_P[jC_N^2]\) |
| CMS15–17 | j 是实际完整 ordinary record β 的可测函数；例如合法 completed decrement 及其全记录投影 | 可以先用 β 条件下的 residual vacuum 核，继而得到 bubble 和 loss 证书 |

以上第一层不要求 j 只看已查询记录。第二层不能容许额外窥见未查询 currents 后还沿用未加权的 residual-vacuum conditional expectation。当前 parent 在读到本人进度简称后重申了这一区分；本人完整 CMS 阅读已经识别它，该接触也单独记录为旧源核对，不是后继候选公式。

在真正 ordinary completion，完整记录 β 给出
\(N=z^1+z^2+m_1+m_2\)，且 \(m_1,m_2\mid\beta\) 是删去已查询边后的 H_β 上两份独立真空 currents。此分解只提供积分律；实际物理核仍是 C_G(N)，不是 C_H(m_1+m_2)。

对 record-measurable j，原真空 double-current 恒等式给 residual score
\(\mathcal B_H(w)=\sum_{x,y}w_xw_yG_H(x,y)^2\)，其中对角项为一。补入已暴露正支撑只能合并 current 分量，故 C_N 至少为 residual 平方质量。条件 Jensen 再给
\[
E[U^2\mid\beta]\ge(\mathcal B_H/V)^2,\qquad
u_2\ge (V/W^2)^2\int(1-\ell_\beta)^4\,d\mathfrak F .
\]
这里先用 weighted Cauchy 得到 \(\mathcal B_H\ge V_H^2/W^2\)，再令 \(\ell_\beta=1-V_H/V\)。整个比较保留原 V。

若 0≤j≤B、m=E_Pj>0，则原 P 的 loss 预算给 \(d_\ell=\int\ell\,d\mathfrak F\le\min(m,B\delta)\)，于是
\[
u_2\ge m(V/W^2)^2(1-d_\ell/m)^4
\ge m(V/W^2)^2(1-B\delta/m)_+^4 .
\]
m=0 时只保留零量，不组成商。固定 IRM ξ-sector 的真实 B=K 不随另一个 cap schedule 自行变大；反过来也不能无条件假定存在固定 B。

对原 full Gaussian 源，CMS18 证明 V_R/W_R²→0：固定 displacement 截断后令 R→∞，再放大截断，使用原无限态 G(z)→0。因而上述 loss-only 证书的系数趋零；这不是 u_2 的上界，也不是 u_2→0 的反例。CMS19 另外列出的 \(V^{-2}E[jC_N^2]\) 正下界条件未由该 loss 压缩付清。

### 2.3 临界通行

有限根色代数与 critical passage 分开。无限态采用旧 IH/CFK 的实际固定源 current 核、完整 N/Ω 标记分量及所需根色翻转下的非渗流结论；没有从有限 cylinder 收敛直接推任意连接事件。固定 R 时 w 可和、总质量 W 有限，先作有限 Bessel 和 Rademacher 截断再放大；真正 complete ordinary record 几乎处处有限。先固定 marks、sources、record 后取 genuine free outer limit，再恢复 full source，最后才变化 R。任意 discontinuous current-only j 在实际临界原法则上定义，不以形式极限取代其条件律。

## 3. PT：单 current 正支撑分量的预测，仍有另一 vacuum 附着

PT1–4 的模型是有限零场 ferromagnetic free 图，非负非零源 w、v。Z_A 是 normalized spin/current partition，孤立点与空域贡献一；没有多出的 2^{|A|}。ordered marks 的原概率与 sourced-current 概率合并成 raw weight \(w_aw_b\mathsf w(n)/(V_wZ_U)\)，使零相关 sector 不必除以零。a=b 时仍保留物理根。

设 S_1 为第一 sourced current 的 marked odd 分量，T_1 为同一 current 的完整正支撑分量，C_{12} 为加入独立真空后的分量。S_1⊆T_1⊆C_{12}；严格包含可以由正偶数 count 给出，但这种有限正权构型不宣称宏观频率。

独立第二 sourced current 的 marks x,y 保留原 v prior。混合第四缺陷 \(\delta_{w,v}\) 是两份 sourced currents n_1+n_3 的总并中 a↔x 的概率，允许任意颜色交替；它不是两个单色分量相交。全部重复物理 labels 的 switching 归约、对角与零 sector 均被保留。

对完整 first-current record τ=(a,b,T,n_1 内部 counts) 条件化，所有 crossing counts 恰为零。外部 D=U\T 上的 n_1 是真正 vacuum(D)。给定的连接概率 ρ_T 是 vacuum(D)+source(U) 总并触及 T；不是把 source(U) 改成 source(D)。

用相同内部 component 活动 A_v(B) 分解两种 avoidance 事件，PT9–11 给
\[
1-h_T=s_T E_{Q_v^D}a_T(B)^2,\qquad
1-\rho_T=s_T E_{Q_v^D}a_T(B),
\]
其中 \(s_T=V_v^D/V_v\in(0,1]\)，\(a_T(B)=Z_DZ_{U\setminus B}/(Z_UZ_{D\setminus B})>0\)。两个外部 partition 因子分别保留其真实图和次数；不需要 a_T≤1，也没有 unequal-domain switching。若 V_v^D=0，对角 positivity 强制 v 在 D 为零，h_T=ρ_T=1，先处理该分支再用商。

在 genuine probability Q_v^D 上 Cauchy 给 \((1-\rho_T)^2\le s_T(1-h_T)\)，再按未改变的第一 current 法则取平均并用 Jensen，得到
\[
P(T_1\cap C_{34}\ne\varnothing)\le2\delta_{w,v}-\delta_{w,v}^2.
\]
HP 输入的 deterministic observed-set 身份是 prediction=hit−非负 remainder。其带实际边界的 signed-field current 展开保留 conditional partition ratio 的方差；只有在非负 v_xv_y smearing 后才能作此方向比较，未用 Loewner 矩阵下界。由此 PT5：
\[
E_w\mathscr P_v(T_1)/V_v
\le P(T_1\cap C_{34}\ne\varnothing)
\le2\delta_{w,v}-\delta_{w,v}^2.
\]

这里 \(\mathscr P_v(A)=E_{\mu_G}[E_{\mu_G}(X_v\mid\sigma_A)^2]\) 是对每个固定 A 在原自旋法则上的 deterministic functional。先由 current 抽样 T 再代入这个函数，不把该原 spin 实验条件化到同一 N。这一点不等于 SSG 的 ν_β 或 CMS 的固定-N 物理核，正是后续 same-pool 比较必须保留的区别。

PT14–15 在原实际 G 上控制非负 trial capacity，以及 T_1\S_1 的预测和 capacity；finite spin full support 给正定性，Hilbert Cauchy 和非负源给正确方向。它支付第一 current 内部的正偶数附着，不支付独立 vacuum 的新增部分。

PT16 对 \(C_{12}\cap C_{34}\) 作准确 disjoint split。尚未控制的第二项保留所有 alternating paths。Capacity subadditivity 给 PT17 的方向是
\[
E\operatorname{Cap}_v(C_{12}\setminus T_1)
\ge E\operatorname{Cap}_v(C_{12})-(2\delta_{w,v}-\delta_{w,v}^2).
\]
这是剩余附着的必要下预算，不是其上控制；不能把 C_{12} 的 quantile 反向移到 T_1 或 S_1。

无限态使用 FE/ID 的两份固定源 current complete-record TV。T_1、S_1 从 sourced-plus-vacuum 的完整记录提取；两独立 pair records 可传 hit 事件，而两 sourced currents 的加入事件使用另一合法两-current 记录。没有假定独立四-current 全并有限。对 finite observed sets 的 predictor 用 full-support finite marginal ratios 通行，然后以有限 set-family 截断配合 TV 取平均。固定 R 再恢复原 ℓ¹ 源，其 mark truncation TV 为 1−V_cut/V；最后才能变 R。δ_R→0 仅作为条件性后果，不制造该 branch 或全尺度速率。

## 4. SWQ：支持集必须在实际观测集中，并且预先确定

### 4.1 状态、分支与目标

SWQ1–8 保留实际 critical free G、全 Gaussian w_R、原 V_R 和 λ_R，q=w/λ，S=√q σ。采用的 normalized covariance K 满足 0≼K≼I、K≥0、Ku≤u、1≤λW/V≤κ_*。其渐近结论另外采用 UT1 的指定 SQ deficit-collapse branch、归一化协方差 envelope、IR，以及固定有限源 envelope/固定有限强度天花板下的 UT4；不是单靠 δ_R→0 的所有 branch 定理。

I、b 都是 deterministic，可随 R 改变，但不能看当前 currents、自旋、输出或随机 native geometry。要求 |b|≤w 且 supp b⊆I。目标 B=X_b 的归一化始终是原全源 V；V_b=0 也允许。Gaussian record 为 I 上实际强度 t q 的观测，t 只取单个有限非负数，包含 t=0。

实际线性预测器用 d_b=K_Iu_b、u_b=b/√q 和 \((I+tK_I)^{-1}\)。对 supported class 定义的 nonlinear gap n、centered conditional-variance fluctuation h、quadratic approximation error a、linear-predictor fourth-cumulant c 均在规定 branch 消失。二次 raw response 接近 \(2(p_b/V)^2\)，并非 raw response→0。

### 4.2 紧强度、尾部和高阶矩的付款不同

SWQ9–12 的有序三重 tensor 包含重复 slots。将强度加 h=1/2，同时修正目标，WTC 的 actual reverse density 及三次 Poincare 给常数 384。用固定次数 resolvent polynomial 处理 signed coefficient envelope，得到
\[
\Theta_R(T)\le768\,\epsilon_R(B_n,T+1/2)+192\,\eta_T^{\,2n+2},
\quad
B_n=1+\tfrac12(2^{n+1}-1),\quad \eta_T=T/(1+T).
\]
先固定 T,n 后取 R，再取 n；不让 n(R) 先增长，也不把逆传递换成参考 Gaussian density。

因为目标真在 I 内，\(t^{-1/2}u_b\cdot Z=B+\)独立 Gaussian noise，噪声方差至多 λW/t。这一可观测试验支付 SWQ13 的 scalar tail。它对观测集外的全源剩余部分没有同样的无误差结论。

DSS 在 finite arbitrary real fields 下提供 entrywise covariance control；absolute-vector comparison 推出 operator ceiling I，signed B 的 posterior variance ceiling 是 V，不是 V_b，也不是 Cov_h≼K 的矩阵次序。SWQ14–16 使用实际有限输出 Poincare 常数 \((e^{2t}-1)/(2t)\)，even/odd symmetry 消去导数均值，二次 Poincare 后在第二个 B slot 上展开得到系数 6。这个展开依赖 supp b⊆I。高强度时另用 variance ceiling 与 scalar tail，避免让指数 Poincare 常数进入 t→∞。

SWQ17–21 独立支付 squared predictor 的矩：实际 signal 加 Gaussian noise 的 proxy 由
\(t(t+1)k^2/(1+tk)^2\le1\) 得到，所有有限 t 下 fourth/sixth moments 统一。L² 的均值预测误差配合 sixth moment 才能控制平方差，不是仅凭 L² 收敛。

紧强度的 fourth cumulant 用 fixed-degree physical envelope 和所有重复 labels 的零场 Lebowitz kernel；对 signed b 取 absolute coefficients，没有宣称 signed cumulant 总为负。大 t 则把 supported linear predictor 与 B 比较。先 R、再多项式次数、最后 T 的次序使 c→0。中心平方恒等式 Var(L_b²)=2p_b²+κ_4(L_b) 得到 raw energy 校准。

### 4.3 原全目标的返回和随机池限制

SWQ22–27 只令 B=X^I，\(r=\operatorname{Var}(X-X^I)/V\)。所有比较在同一 O_I 上。由非负 remainder source 的 fourth moment 得到
\[
\operatorname{Var}(X^2-(X^I)^2)\le12rV^2,
\quad
\|Q-(\widetilde L^2-\widetilde p)\|_2^2/V^2\le2a+24r,
\]
以及 centered conditional-variance bound 2h+96r。常数 12、24、96 的两次平方与 centering 均有原 proof 支持。这里 tilde L 预测 supported X^I；原全目标的 optimal partial-record L 一般有 covariance vector P_IKu，而不是 K_Iu_I。不能用二者的 L² 近似直接替换平方。

只有对 deterministic r_R(I)→0 的窗口，才得到 all-finite-strength uniform conclusion。SWQ28–30 另给每个 real R、每个有限 t>0 的直接 quadratic reconstruction：真实观测 Y=X^I+N_v，n=v/V，e=r+n，
\[
0\le2(1-\delta)-E Q^2/V^2\le3(4+n)e,
\quad
|EQ^2/V^2-2(p/V)^2|\le2\delta+(16+3n)e .
\]
X−Y 与 X+Y 共享相反符号的噪声，证明只用各自 fourth bound 及 Cauchy，不误用独立性。空 I、零 supported target 都有原意义；没有 t=∞ 实验。

Countable I 的完成先在固定 R、有限 t 用 genuine free boxes、实际 finite fields、summable source tails，再用 conditional-projection martingale、strong resolvent 和 WTC 的 repeated-slot tensor bounds。R 最后才变化。确定性 supremum 允许预定 t_R 快速增大，但不是 pathwise supremum、output-selected time、随机终端池或额外 hard-pin posterior。I 包含半径 L_R 且 L_R/R→∞ 的立方体是足够条件；固定宏观半径或微观 plane 不自动满足。

本轮完整读了 SWQ 主文和完整审查，并逐项核对这些 proof contracts；未把 UT/WTC/AE/IFP 的全部祖先及 primary 新审核一遍。若后继稿只调用较窄的 SWQ28–30，仍须逐字保留它的同一原法则、deterministic I、目标和噪声条件；不能凭本文所谓 uniform 把 I 换成条件选出的随机池。

## 5. 与本人 SSG、fresh-transfer 和反集中旧源去重

本人的 SSG 421 LF 主文和另一当前 reviewer 的完整 261 LF 审查早已全文读过；本轮重读主文 LF18–143、145–274、347–421，共 331 LF。复用身份表给出准确旧文件、sha256 和当前 own de7 tree 叶的绑定；这些是本人旧读，不是 SSG reviewer 身份。CFK 来源属于 3.3.6，本轮不伪造该 unit 的新 de7 body GET。

SSG5–8 已明确实际 integer-record posterior：普通完成后剩余两 current 都是 vacuum(H)，但 exposed counts 仍进入原 C_G。Parity record 时还须按实际 cosh/sinh 条件计数分布积分。Fresh μ_H⊗μ_H 来自丢弃 exposed current 并换成 C_H 的另一构造。二者有相同 residual parity 不意味着有相同 physical kernel。

SSG9–11 已处理完整记录密度 j 和早期记录 Bayes 因子。对 complete-record measurable j，完整 β 的物理核不变；较早 b_k 下则必须保留
\(E_P[jC_G(N;\cdot)\mid b_k]/E_P[j\mid b_k]\)。
原自然双自旋 prior 是 h_w η，η=μ_G⊗μ_G，E_ηh_w=1、E_ηh_w²≤3。Selected unnormalized density h_F≤B h_w；它不能换成 η，或换成另一个未标记 quadratic lift。

SSG12–16 已经给出 hard-spin 区别：两物理 generating marks 在同一个 N/Ω 分量，其每副本自旋必相等；fresh H 的对应相关一般小于一。包含 marks 的 full possible terminal pool 因而有固定条件 hard-TV 下界。它是同一个自然 selected joint 中 conditional laws 的区别，不是 μ_G 与 μ_H 的宏观标量 W₂ 反例。通过原 Gaussian profile 后，两点 TV 带 d(s_a)d(s_b)，原单点强度趋零时该特定试验也趋零。

SSG17–23 只将 record-measurable、经实际 conditional current law 认证属于 source N-component 的 B_β 当作 monochromatic block。Full possible pool E 含零 query 的端点，不能自动认作这种 block。对于合法 B，root response A_β、R_β，累计原强度 t_B 和 Q(t) 给 exact conditional Gaussian prediction。记录侧信息明确保留。

SSG22 已有 hard-observation oracle：若 a∈E，单副本 hard prediction 下界 A_β²/V；上界为原 Ω 分量中触及 E 的平方质量总和除 V 的条件均值。上界来自额外揭示 q、Ω，不意味着这个 oracle 可由原观察者取得。全 Gaussian record 的正 U-response 与同一 E 上的原观测预测是不同实验。

SSG30–32 使用原 profile \(s_z=\alpha w_R(z)/\lambda_R\)；R≥1 时 \(V_R\ge c_GW_R\lambda_R\)。响应保留 u_2、u_6、B、m 和 1/m；α→0 的代价不消失。QAC 和 ACM 已由本人完整独审、保持冻结，其 small-ball/density 方法给条件性 selected-moment 与 full-Gaussian response；固定 B 与增长 B 有不同有限尺度要求。这些后继于 SSG 的已审结果不等于 terminal-pool native surplus。SSG 原正文当时写未支付 u_2 的历史状态，也不抹去后来的 QAC/ACM 条件结果。

此前 39 件 fresh-terminal 准备已完整核读 QVL22–23、CD16–18、NPF13：在各自 proper-Q 或 original-P 记录、真实 envelope/density/mass 和原归一化下，它们已经将 variance loss 化为 genuine fresh finite-vector 分布控制及完整记录 decorrelation。NPF 的 full-pool prediction 预算也已存在。它们先选择 current/record 再采样 fresh free spins；并未把 ν_β 或 C_G(N) 识别为这个 fresh kernel。此旧结论无需再改称新成果。

## 6. SG：实际临界自由态、全部整数与实尺度

SG 的 \(\chi_N=\sum_{|x|_\infty\le N}G(x)\) 求和的是实际无限体积 critical free G。不是边界随 N 改变的 finite-box susceptibility。主文完整写出、本人可采用的弱界是每个整数 N≥1 的
\[
cN^{4/3}\le\chi_N\le CN^2.
\]
源的 critical exponent、SQ、连续极限及选取特殊尺度均不是前提。按 χ_R=χ_floorR 定义，在 R≥1 调整固定常数后覆盖全部实 R；这是单调取整，不是 regular variation。

SG 明列 nonnegative correlations、MMS 轴向比较及轴向单调、IR 上界 q(k)≤C/(k+1)，以及 Duminil-Copin–Panis v2 Theorem 1.3 的 denominator inequality。本人实际打开 [官方 DCP v2](https://arxiv.org/html/2404.05700v2)，读模型/free limit、MMS footnote 1、(1.6)、Definition 1.1、Theorem 1.2 statement 和 Theorem 1.3 的完整书面推导至 (1.19)。L(β_c)=∞ 使临界端覆盖全部足够大整数；有限小尺度由 χ_N≥1 吸收。未新审 Theorem 1.2 证明、critical continuity 全链或 MMS/IR 原始论文的整篇证明。

主文的 F_N=Σ(k+1)²q(k) 与 χ_N 通过两种 shells 比较；q 单调给固定倍率 doubling。将 H_N=Σ(k+2)q(k) 在 r 处分开，IR 控制前半，F 控制后半，优化后 H_N≤C√χ_N，包括 r>N 分支。设 X=χ_{4n}，原分母和 q(n)≤CX/n³ 给 \(cn^3\le X^2+nX^{3/2}\)；IR 的 X≤Cn² 压掉第一项，得到 X≥cn^{4/3}。没有把 q(n) 的下界错误地用于整个更大 ℓ∞ box。

近临界扩展限于 β∈[β_c/2,β_c)、1≤n≤L(β)。SG 使用未重编号的 (1.19) 保留 q_β(floor(n/4))、χ_n 和 H_n，所以不在 sharp-length cutoff 上偷换四倍尺度。只得到该区间的 weak power bound 及 L≤Cχ^{3/4}；不把临界 little-o 统一搬到近临界。

原 compact nonnegative ψ 且有固定正 plateau 时，cube convolution 和 fixed-factor doubling 给 \(V_a\asymp a^{-3}\chi_{\lfloor1/a\rfloor}\)。因此 a^{-13/3}、a^{-5} 的方差上下界以及对应 inverse-square-root bounds 覆盖所有足够小实 a。该 ψ 合同不是对任意 signed Schwartz 源的正下界，也不是自动改写 Gaussian λ_R 或剩余图方差。

SG 另写的 bubble-divergence limsup restriction 和 scalar comparison family也全部读完：它们不产生每尺度 3/2 下界；比较族不是实际 Ising 相关或原题反例。该 bubble 定理的 primary 完整证明未在本补充准备重读，亦不是这里同池核合同的新增输入。

采用 review164 LF 全文读完，包括其 strict-refinement、sliding IR 和 weighted extension 讨论；但其 strict 主文 susceptibility-growth-refinement.md，blob 291f4e8547cb2201c2b0be9a8de993ea032d4d8b，未取得、未读。本准备不借这个 review 采用 χ_N/N^{4/3}→∞、对应 little-o、非紧性或额外 weighted exponent。也未新读 ADC sliding-IR primary。review 的阅读是完整的，采用范围仍小于它的结论范围。

## 7. 同池后继任务留下的精确接口

| 现有证据 | 已经覆盖 | 仍需后继稿逐字说明 |
|---|---|---|
| CMS11 | 原全 N 物理核中任意合法 current-only j 的 u_2 下界 | 该下界如何进入所需同一 pool 的可观察 prediction；不能把 record 限制误加到 CMS11 |
| CMS15–17 | record-measurable j 下 ordinary residual bubble/loss 证书 | j 若依赖未查询 N，如何支付额外条件化；vanishing V/W² 系数如何处理 |
| PT5/PT15 | 独立原 spin functional 在单 sourced-current T 上的预测和 capacity 上界 | 实际 terminal E、加入 vacuum 的 C\T、以及 source-selected physical kernel 的关系 |
| SWQ | 确定 supported target/window，在指定原法则与 branch 上的完整二次控制 | 随机/记录条件选择的 E 是否仍有同一可用定理，且不得重新定 profile |
| SSG | 实际 integer posterior、两点 hard-TV、认证 source block 的 exact response、hard/Gaussian oracle | full E 的合法 observer、原 source/selection density 和累计原 dose；侧信息是否合法 |
| QAC/ACM | 有真实 B,m 和 branch 条件时的 selected moment、原 full-Gaussian response | same-pool 比较与 native surplus；Gaussian calibration 自身已有正 response |
| QVL/CD/NPF | genuine fresh kernel 的 loss-to-distribution 和 full-pool budget | 实际 current-selected kernel 与 fresh kernel 的新比较，不可重述已付 fresh 结论为新发现 |
| SG 弱界 | 实际 critical 全整数/all-real susceptibility 与固定正 compact probe 的粗方差尺度 | 原 Gaussian/physical-kernel/随机删图应用各自仍需原合同；不采用未读 strict refinement |

这些接口只是候选前旧源边界。本人不从题目方向猜测后继正文，不构造或提供它的新引理，也不给未交稿件预置 PASS。若候选后来只重述已付 fresh 分布结论，应据实指出覆盖；若提出同池新比较，应逐项检验 measure、target、observer、selection 和 critical passage。

## 8. 接触、执行与冻结结论

当前工作目录是在实际确认不存在后新建的 same-pool-physical-preparation。本轮没有改动 fresh-terminal-preparation 的 39 个冻结件或更早 MSB/QAC/ACM/准备包，没有读取 selected-agent 未交付新稿目录、AGENTS2、Forum bodies、FFB 或后继 candidate。仅新旧源路径、主题和 author roles 已知，因此不宣称 topic-blind。

Root 当前消息有两项实质旧源说明：CMS 两级 j 合同的澄清；SG 两篇路径和其本人 primary 阅读范围。本准备保留该接触史，并以本人实际全文和 primary 阅读形成自己的 scope。Parent 的发布/readback 数字不冒充本人 GET。本人的旧 MSB/QAC/ACM 完整独审角色保持不变；本轮对 SSG、CMS、SWQ、PT、SG 不新增独立 review 票。

所有 Python 都是本人临时编写并由 uv run --no-project python 运行的 bytes、UTF-8、JSON、SHA256、Git blob 与 freeze metadata 处理。没有运行数学程序、枚举、模拟或收到的 helper。一次只读 JS 分行输出因未声明标识符失败，随后用明确数字范围成功重读；无正文缺读或截断。一次手工 blob filter 的 NPF 拼写遗漏只用于临时定位，最终按本人已冻身份表的实际值重做，未写成错误固定证据。

本目录保存八篇完整 exact body、根 AGENTS 原串、定位及阅读合同、实际 source/旧包 integrity 和 freeze。外部 DCP primary 只保存 URL、身份、实际阅读范围和本人的短说明，没有保存论文全文、原始页面正文或整页图片。数学图表和数字实验均不需要。

**补充准备充分完成，候选正文尚未收到，candidate verdict=null；原研究目标仍 OPEN。** 后继正式交付发生在本准备冻结后，其新接触和审查必须另立目录/新包；不得回写这份已冻准备。
