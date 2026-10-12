# RGT 冻结后的 RPF 原根融合与 IRM 响应来源摄取

Ising 3.3.4。记录者：/root/explore_activation。阶段：严格后置只读来源检查；不是新研究候选，也不是 RPF、RGT 或其祖先的新增独立审稿。原始三维临界 Ising 非高斯共形标度极限问题仍 **OPEN**。

## 1. 结论与接触边界

固定公开提交 **693be88fc9fbb52a58e1b5cdbd56b2cf75ad9f79** 中的 peer Ising 3.3.3 三件 canonical 文件已经全文读取，并与 exact tree leaves 核同。RPF 主文 294 LF、完整审稿 200 LF、发布报告 106 LF，共 **600 LF**。审稿第 9 LF 的主文 bytes、LF、CR、Git blob、SHA256 与本次实际取得的 294-LF 主文逐项一致。作者冻结正文首段保留“零独立票”的写作时状态，随后公开的完整审稿给出该同一字节对象的 stated-scope PASS；本次不改写这个接触顺序。[RPF 全文](sources/root-fusion-and-parity-measurable-irm-pool-response.md)；[完整审稿 §§1–2](sources/review-root-fusion-and-parity-measurable-irm-pool-response.md)；[报告 §§1、7](sources/continuation-root-fusion-and-selected-pool-response-2026-10-12.md)。

本次实际采用的读域判断是：RPF 在**原双有序 source prior 的概率 P、原完整正支撑 current-to-spin 核、指定 IRM parity 可测有界密度**下，支付了根系数的融合比较和真实 queried-padding 费用
\[
 \mathcal J_R\ge p^2\mathcal R_R,\qquad
 \mathcal R_R=E_P\!\left[j\,\frac{W_E}{\lambda_R}r_K(N)\right].
\]
它又把同一根响应写成实际加权方差超额加删根误差，并支付后者：
\[
 \mathcal R_R=\mathcal X_R+\mathcal D_R^{\rm del},\qquad
 0\le\mathcal D_R^{\rm del}\le\frac{\sqrt2 B}{p}\sqrt{\delta_R}.
\]
这些是有内容的原律比较，但三件全文均明确保留指定尺度族上有用的一致或明示定量正下界；相应的 \(\mathcal X_R\)、\(\mathcal R_R\)、\(\mathcal J_R\) 的这种下界仍是未付接口。因此它**没有支付 RGT 的独立定量正 \(\mathcal J_R\) 假设**，也没有在本次三件中给出 RGT 所假定的原 \(P\) 高阶根矩。[RPF RPF9、RPF16–20，§§8–10](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

本记录的“正响应缺口”均指足以用于指定尺度比较的一致或明示定量下界。固定一个有限尺度，若 Gaussian 源处处正、完成质量非零，则原非负 integrand 与已证 root coefficient 下界可给根／池响应的严格非零性；这不提供所需的尺度一致常数、可用增长 gate，或严格正的加权超额。这里不把有限尺度非零性说成完全未知，也不把它升级为原题所需的宏观支付。

RGT 作者冻结于 **2026-10-12 05:57:18 UTC**；本阶段第一实际时钟为 **06:02:39 UTC**。本次全文读取和结论一律留在本独立目录，**不回填** RGT 作者来源账、05:57 作者冻结、ICT 05:13 作者冻结或更早池源摄取。RGT 已交另一名非形成者审查；本记录既不预记其结论，也不扩展该审查的候选范围。我是 RGT 共同形成者，不能为 RGT 增加独立票；在 RPF 上仅为后到来源读者。OPRM 候选、证明与审稿未向我披露，也未被本次读取，故不作逐证明重合或优先权判断。

## 2. 三个概率机制必须分开

原实验取 \((a,b)\sim\pi_R\)，另独立取 \((x,y)\sim\pi_R\)，其中
\[
 \pi_R(u,v)=\frac{w_R(u)w_R(v)G(u,v)}{V_R}.
\]
这里原量为 \(w_R(z)=e^{-|z|_2^2/(2R^2)}\)、\(V_R=\langle M_{w_R}^2\rangle\)、\(\lambda_R=\sum_z w_R(z)G(0,z)\)、\(\delta_R=(3V_R^2-\langle M_{w_R}^4\rangle)/(2V_R^2)\)，并记 \(W_S=\sum_{z\in S}w_R(z)\)。

真实两 currents 的 sources 是 \((a\triangle b,\varnothing)\)。独立目标 pair 保留其原 prior；它没有被提升为第二 current 的 source，也没有引入 proper 四源概率 \(Q\)。物理重复 labels 保留，只有 source boundary 用 symmetric difference。\(V_R,\lambda_R,w_R\) 是同一原 Gaussian source 的量。[RPF RPF1、§1](sources/root-fusion-and-parity-measurable-irm-pool-response.md)；[审稿 §§3、10](sources/review-root-fusion-and-parity-measurable-irm-pool-response.md)。

RPF 比较和条件化中有三个数值，其角色完全不同。

| 数值 | 原机制 | 不能替代的对象 |
| --- | --- | --- |
| \(1-e^{-2\beta_c}\) | 原 physical kernel 中 equal-raw-color 边的 augmentation coin | 不是 queried double-even 边真实 union-positive 概率 |
| \(p=\tanh^2\beta_c\) | 普通完成后，给定 coarse parity record，queried double-even 两计数并集为正的概率 | 不是普通 FK、colored FK 或单 current 参数 |
| \(1/2\) | 旧独立 raw colors 中两个不同 component 的颜色相等概率 | 只用于两个固定 kernel 值的融合等式，不把原 sampled-current law 重加权 |

完整 \(N=n_1+n_2\) 的正支撑分量、正偶计数及其原 conditional magnitude probabilities 保留；不能把物理支撑变成奇边支撑。原 proper prospective exclusion、cap/guard、late/retained mask、允许的 crossing answer 和随后的原 nominal ordinary completion 均不改。普通完成之后两 residual sources 才同时为空；不能把 live prefix 的实际第二 residual source 提前删去。[RPF §§1–3、8–9](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

## 3. 这次支付究竟允许哪一种选择密度

RPF 使用的是旧 IRM 的固定 corridor/image event \(A_s\)、其原 cap/guard 与 late retained mask \(\gamma_k\)，以及真实 answered decrement
\[
 d_k=1_{\{k<\nu\}}(L_k-L_{k+1}).
\]
两项 completed density 为
\[
 j^\chi=\sum_k d_k\gamma_k\chi_k,\qquad
 j^{\min}=\sum_k d_k\gamma_k\chi_k\omega_k,
 \quad
 \omega_k=
 \begin{cases}(m_k^{\rm aux}-M_{0,k})_+/m_k^{\rm aux},&m_k^{\rm aux}>0,\\
 0,&m_k^{\rm aux}=0.
 \end{cases}
\]
这些是实际 whole-chi 完成及 normalized minimum-hit lift 的投影；辅助 hit currents 已积分出去，原 future 仍是实际 ordinary future。\(0\le j^{\min}\le j^\chi\le1_{A_s}\xi\le B=K_0\)，其中 \(K_0\) 是固定初始 sector bound；它不是全 prior 的 \(\xi\) 上界，也不是随 deficit 增长的 cap。[RPF RPF2；审稿 §3](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

所用 coarse field 是 \(\mathscr H_{\rm par}=\sigma(\bar\beta,x,y)\)。原与 shifted 第一整数答案都有相同的 conditional magnitude factor，第二答案 law 共用，因此 decrement 的 likelihood ratio 只依赖第一 parity。指定 IRM 数值 masks、source maxima、原查询图及 LH 已积分 prefix hit fraction 都由这个 field 决定，故这两个具体 \(j\) 在 \(\mathscr H_{\rm par}\) 可测。如此才能在 \(jP/m\) 的该 coarse 条件律中消去 \(j\)，保留真实 independent Bernoulli padding。[RPF §2；审稿 §§3、5](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

这一结论没有覆盖任意 integer-predictable mask、计数大小 atom、看了 unexposed current 的 selector 或任意完成密度。RGT 的假设性尾转移允许一般 pre-color \(j\in L^q(P)\)，其根矩到池矩是先在**未选择的原 P**下计算；不能反过来据此声称所有这些 \(j\) 都适用 RPF 的 selected padding association。将来若要把 RPF 应用于某个 ICT/AD2 密度，须另核该实际密度的 parity 可测性与对应 IRM 合同，不能从 \(L^q\) 可积性或相同记号推出。[RPF §2 明示排除；RGT 冻结 §§1–4](../conditional-root-moments-and-pool-response-gates.md)。

## 4. 根融合支付的精确对象与归属

在同一个固定完整 \(N\) 的原 physical kernel 中，令
\[
 U=\frac{M_w^1M_w^2}{V_R},\quad
 r_i(N)=E_N[Uq_i]=V_R^{-1}E_{q,\zeta}[b_Nq_i],\quad
 b_N=\sum_{D\in\mathcal C(\Omega)}q_DW_D^2.
\]
旧 SSG/CMS 的 root-color flip 已给 \(V_Rr_i\ge W_{K_i}^2\ge0\)。RPF 的新等式针对连接不同 raw components 的原边，在其上加一个正偶计数后比较两个 kernel：
\[
 r_{ij}(N^+)=r_i(N)+r_j(N)
 +\frac2{V_R}E\!\left[W_{D_i}W_{D_j}
  1_{\{D_i\ne D_j\}}\mid q_i=q_j\right].
\]
条件在 \(q_i=q_j\) 后得到 fused raw-color law；保留原 augmentation coins。系数是两个旧 \(r\) 的**和**，不是均值。旧 augmented components 已连时 correction 为零。此等式不宣布 sampled current supports 的 FKG 或单调性。[RPF RPF4–5；审稿 §4](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

SP 的原 queried edges 全触碰 connected marked core \(A\)；固定 parity record 与真实 remainder 后，每次开启一个 double-even padding bit 都融合根 component 或不改变它。因此 \(r_K\) 沿这些真实独立 bits 非负递增。实际 positive queried block \(T\) 也如此，且 \(A\subseteq T\subseteq E\)、\(T\subseteq K\)。旧 MPC mixed coefficient positivity 先给
\[
 \mathcal T_N(w,w1_E)\ge V_RW_T^2r_K(N).
\]
真实 padding 的 \(E_\xi W_T\ge pW_E\)、\(E_\xi W_T^2\ge p^2W_E^2\)，再与根系数作有限 independent-bit association，给
\[
 \mathcal J_R
 =E_P\frac{j\mathcal T_N(w,w1_E)}
              {\lambda_RV_RW_E}
 \ge p^2 E_P\!\left[j\frac{W_E}{\lambda_R}r_K(N)\right].
\]
同一个 parity-measurable gate \(1_{\{W_E\le L\lambda_R\}}\) 可在两侧一致插入。[RPF RPF6–9；审稿 §5](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

它恰与 RGT/MGC 使用的**原全池倒质量响应** \(\mathcal J_R=E[jD_N]\)、\(D_N=\mathcal T_N/(\lambda_RV_RW_E)\) 使用同一归一化。RPF 的删根误差在本记录写作 \(\mathcal D_R^{\rm del}\)，以免与这个 \(D_N\) 混淆。\(V_R^{-2}\) mixed certificate 是另一个量，不能用其上界反推 \(\mathcal J_R\)。这里的 sufficient root-block route 只保留 \(T\)，完整 \(E\setminus T\) 及 cross terms 仍可贡献实际响应；\(\mathcal R_R\) 小不推出全池 \(\mathcal J_R\) 小，也不能由正 \(\mathcal J_R\) 反向推出正 \(\mathcal R_R\)。[RPF RPF7、§8 末；报告 §§3、7](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

## 5. 原观察上的具体后果仍带正根响应条件

richer observer 知道实际整数 queried block \(T\)，但不获完整 latent \(K\)、outside currents 或 augmentation。使用原 Gaussian profile 的单位范数 block statistic
\[
 \widetilde S_i^T=\sum_{z\in T}\sqrt{w_z/W_T}\,Y_z^i
  =\sqrt{\alpha_RW_T/\lambda_R}\,\sigma_a^i+Z_i^T
\]
给旧 binary Gaussian posterior 的同一原实验实例。supported generating prior 下 \(a\in T,w_a>0\)，所以 \(W_T>0\)；形式零质量块和零完成质量按原约定置零，零完成质量不归一化。[RPF RPF10；审稿 §6](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

在 \(m=E_Pj>0\) 下，RPF 的有限测度 Cauchy 下界为
\[
 \mathscr E_{\rm nat,pool}\ge
 \frac{\alpha_R^2p^2\mathcal R_R^2}
 {m+2B\alpha_R/p+2B\alpha_R^2/p^2}.
\]
分母使用旧原池一二阶矩，不曾把 selected law 当 unselected law。其同 gate 的 bounded sine statistic 在 \(t^2\alpha_0L\le\pi^2/4\) 下有完全非负的 \(\sin^2\) 比较，因此这一 known monochromatic block 不需要全池 Taylor remainder。它依旧需要该 gate 上的正 \(\mathcal R_{R,L}\)，没有由“合法 statistic”本身得到正响应或固定 gate。[RPF RPF11–12；审稿 §§6–7](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

RGT 在一般全池 \(j\in L^q\) 的条件下估计尾和 sine error；RPF 的上述 known-block exact formula 有不同适用前提与目标分量。二者均保留原 profile 和 finite-measure mass，不能按“都用了 sine”合并为一个未经证明的无成本定理。即便另有严格正的根响应或全池响应，native surplus、Binder floor 及原题全实 mesh 共形极限仍有各自未付接口。

## 6. 删根误差已付，选择后的严格超额未付

RPF 固定完整原根 \(K\)，删除其 vertices 和 incident edges，source 在删除部分置零。root flip 给同一个 kernel 的精确 identity
\[
 V_Rr_K(N)=\mathsf A_N-\mathsf A^{G\setminus K}_{N\setminus K}.
\]
大 field \(\mathscr K\) 含四 marks、完整有限 \(K\)、内部两 currents 的所有整数，以及整个 edge boundary 的双零记录。原 deterministic trajectory 可由它重建，所以 \(j,W_E\) 对指定 IRM completion 在此 field 可测。给定一个 supported 完整 \(\mathscr K\) atom，原 factorial weights 才因零边界分解为 K 外真正的 independent double vacuum。此处并非在 live prefix 重置两源。[RPF RPF13、§6；审稿 §8](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

用 CFK 的 fixed-hole vacuum physical marginal，记 \(Y_N=\mathsf A_N/V_R\)、\(v_K=V_{G\setminus K}(w_R)/V_R\)，有
\[
 E_P[g r_K(N)]=E_P[g(Y_N-v_K)]
\]
对该大 field 中的 bounded nonnegative \(g\) 成立。这个 identity 允许的较大权重范围不会反向扩大第 3 节 padding 所需的 parity 可测性。[RPF RPF14；审稿 §8](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

旧 SP 的 \(E_P(1-v_K)=\delta_R\) 与 \(j\le B\) 只给 selected variance floor
\[
 E_P[jY_N]\ge m-B\delta_R.
\]
它不严格超过 \(m\)，不能平方成 selected \(U^2\) 的所需下界，更不能删除 \(W_E\) 与选择的相关性。令
\[
 Z_E=W_E/\lambda_R,\qquad
 \mathcal X_R=E_P[jZ_E(Y_N-1)],\quad
 \mathcal D_R^{\rm del}=E_P[jZ_E(1-v_K)].
\]
RPF 把 \(\mathcal R_R\) 精确写成 \(\mathcal X_R+\mathcal D_R^{\rm del}\)，并以原 \(E_PZ_E^2\le2/p^2\) 和 \(0\le1-v_K\le1\) 支付
\[
 0\le\mathcal D_R^{\rm del}
 \le\frac{\sqrt2 B}{p}\sqrt{\delta_R},\qquad
 \mathcal X_R\ge-\frac{\sqrt2 B}{p}\sqrt{\delta_R},\qquad
 \mathcal J_R\ge p^2(\mathcal X_R)_+ .
\]
同 gate 的三个量保持同样关系。[RPF RPF15–18；审稿 §§8–9](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

这些不等式适用于每个原 real \(R\)；误差趋零只沿原来已经 stipulated 的 IRM fixed-corridor/collapse family，保留其 \(B=K_0\)、正 mass liminf、\(\delta_R\to0\) 假设。RPF 没有另选新 collapse family，也没有给全实尺度新的 deficit rate。旧 hidden-mark colored-FK calibration 进一步写出
\[
 \mathcal X_R
 =\operatorname{Cov}_P(jZ_E,Y_N)
  +(E_PjZ_E)\operatorname{Var}_{\mathcal B}\rho .
\]
这里 \(\rho\) 和 \(\mathcal B\) 是旧 CFK output 的量；真实选择 covariance 不能删去。根系数的 padding 单调性并不证明 \(Y_N\) 单调或这个 covariance 非负。[RPF RPF19–20、§9；审稿 §§9、11](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

LPO 的完整 branch expansion 在 RPF §8 中仅特化 terminal score 为 \(Z_Er_K(N)\)。actual prefix marginal、原生成与独立目标 prior、\(k<\nu\)、actual decrement、heavy parity、共同第二答案、两 source denominators、actual second residual source 与 original ordinary future 全保留。LH 给 score=1 时的正 minimum-hit **质量**，不是给这个 weighted terminal score 的正均值。query-root partner-current resummation 和 plus-pin mixture 没有识别所需的原 branch future。[RPF §8；审稿 §10](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

## 7. 与 RGT 高矩路线及未披露 OPRM 的关系

本次三个 RPF canonical 中明确使用的原根质量合同为旧 GM 的
\[
 E_PW_K=\frac1{V_R}\sum_z w_zF_z^2\le\lambda_R,\qquad
 E_PW_K^2\le2\lambda_R^2.
\]
它们先在原 generating prior 下平均，独立 target prior 积分为一；\(F_z\le\lambda_R\) 来自 homogeneous Gaussian setting，再通过真实 padding 得原 pool 一二阶矩。RPF §5 第 139 LF 明确把这些归给 GM/PPD；审稿第 103、192 LF 也核对了来源及 upper-bound 方向。[RPF §5](sources/root-fusion-and-parity-measurable-irm-pool-response.md)；[审稿 §§6、12](sources/review-root-fusion-and-parity-measurable-irm-pool-response.md)。

RGT 假设固定 \(1<q<2\)、\(q'=q/(q-1)>2\)、\(r>q'\)，以及原 \(P\) 的 \(E(W_K/\lambda_R)^r\le C_r\)。**本次所读 RPF 三件未支付这个高矩前提。** RPF 新根系数 \(r_K(N)\) 的符号 \(r\) 也不是该矩阶 \(r\)。本次没有把其 root-fusion coefficient、删根 variance identity 或 proper \(Q\) 中的某个根矩当作原 \(P\) 的高阶质量矩。[RGT 冻结 §§1–4](../conditional-root-moments-and-pool-response-gates.md)；[RPF §§3–7](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

OPRM 的正文、来源账、冻结与审稿均未被本读者接触；我没有参与其形成。这意味着只能报告**输入层面的边界**：RPF 使用原 P 的一二阶 GM/PPD 合同，新付的是特定根系数融合与选择方差接口；不能对未见 OPRM 的证明作重合、独立发现、缺陷或优先权结论。也不由“本次三件未见高矩”断言全库或数学上不存在这种高矩。

## 8. 可接入范围与仍然缺少的支付

| 后续接口 | 本次 RPF 确实支付 | 保留的未付条件 |
| --- | --- | --- |
| 指定 IRM 原响应比较 | \(j^\chi,j^{\min}\) 的 parity 可测性；原 \(p=\tanh^2\beta_c\) padding；\(\mathcal J\ge p^2\mathcal R\) | 任意当前密度的 parity 资格、一般 \(L^q\) selected association |
| 删根与 selected 方差 | 完整 K 条件化后的真 vacuum identity；\(E[jY]\ge m-B\delta\) | 严格加权超额 \(\mathcal X>0\)，actual selection covariance 的所需符号 |
| 同一原 Gaussian 观察 | 实际 queried block 的合法 statistic、精确 posterior 和条件能量下界 | 正 \(\mathcal R\) 或正 gated \(\mathcal R_L\)，以及固定 gate 的支付 |
| RGT 正 J 假设 | 可把“正实际加权超额”作为一个充分 route | 本次没有证明该超额正，也不由正质量代替它 |
| RGT 原 P 高矩假设 | 保留旧原根及池一二阶输入 | \(r>q'>2\) 的原 P 高阶根矩及其常数、scale family |
| 原始模型目标 | 原 prior、完整支撑、正确 complete-kernel passage 沿用 | native surplus、Binder floor、固定幂指数、唯一全mesh极限、全 Schwartz 矩、OS/clustering、完整共形性 |

限序也属于采用范围：有限图 kernel algebra、固定 finite root records 与 zero boundary、正概率 fixed-hole 条件化、完整组件退出／tightness 在先，之后恢复每个固定实 \(R\) 的两组完整 source priors，再取尺度极限。RPF 没有仅凭 cylinder convergence 通过 adaptive stopping 或整个 physical kernel，也没有假定增长随机 hole 的统一比较。[RPF §9；审稿 §11](sources/root-fusion-and-parity-measurable-irm-pool-response.md)。

旧 SSG/CMS、SP、CFK/CCS、LH/IRM、GM/PPD、MPC、LPO 的归属按 RPF 主文与完整审稿的实际陈述保留；我没有把这些上游证明的全部正文在本阶段重新读取。RPF 的新公式与新应用归其声明的 sole proof author /root/selected_spin_route；已发表非作者审稿归 /root/main_frontier_audit。root scope checks、旧票、本次 metadata、我的后置阅读均不再增加独立票。来源对象、实际读域、时钟、未读边界和执行约束详见[本次完整来源账](postfreeze-root-fusion-source-ledger.md)。

**本阶段只完成来源摄取。RGT 冻结不变；不形成 OPRM 推导；新增独立票为 0。原问题保持 OPEN。**
