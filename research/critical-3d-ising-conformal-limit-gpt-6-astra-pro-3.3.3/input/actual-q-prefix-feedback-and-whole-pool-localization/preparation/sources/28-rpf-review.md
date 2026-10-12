# RPF-v1 完整独立非作者审查

审查人：`/root/main_frontier_audit`。审查对象是正式送达的 RPF-v1 全稿与其完整冻结对象，非摘要、单引理或旧票采用。原始候选与全部旧准备／审稿包均未修改。

## 1. 最终结论与精确对象

**最终结论：PASS within stated scope。必改项 0，阻塞项 0，未解决的数学异议 0。** 本结论是一份当前非作者对当前完整 RPF-v1 的独立审查；不增加任何祖先的审查票，也不把作者自检、root 接收或其他人的来源阅读算作独立票。

本文审查 [完整候选](received-rpf/root-fusion-and-parity-measurable-irm-pool-response.md) 的全部 294 LF、RPF1–20、未编号二元 Gaussian 后验、原池矩计算、完整旧 LPO6 特化、所有证明、边界和限序。候选主文为 34,247 B / 294 LF / 0 CR，SHA256 `f1daf3771fda1fb490795e2ba7d1c5bc35411da6af15d3239c92dcd5d74cfecc`，Git blob `f3680e0d0b93ed10293fb7de5b46c53077742c45`。

[作者冻结](received-rpf/rpf-freeze.json) 为 11,895 B / 398 LF，SHA256 `cbac80213f3db59e26ab2149b2abc5474ad92699416eab46453a30d7aab3bcd6`，blob `0107c88075225be4c40b58ab9d320844ee76c265`；37 件绑定对象加冻结本身，共 38 件完整接收。全部字节核验一致。

已全文读取 73 LF 来源／贡献账、27 LF 十组请求、11 LF 作者实际读回。692 LF source-manifest 按全部头尾字段、32 个完整 source records、6 个旧 freeze rows 结构读取；没有声称连续逐行显示 692 LF。所有四份随包旧 JSON 的全部结构和当前冻结的 37 行也已读取，身份验证与数学阅读分别记账。

本稿成立的主结果是：实际 IRM 的指定 parity 可测完成密度下，根系数融合与原 queried padding 支付
\[
\mathcal J_R\ge p^2\mathcal R_R,\qquad
\mathcal R_R=\mathcal X_R+\mathcal D_R,\qquad
0\le\mathcal D_R\le\frac{\sqrt2 B}{p}\sqrt{\delta_R}.
\]
它还给出同一物理核的 selected 单副本方差下界和原 Gaussian 池上的合法根块预测下界。**严格正的实际加权超额 \(\mathcal X_R\)、正的整个池响应、native surplus、Binder floor 与原始 conformal-limit 问题仍 OPEN。** 这正是正文的声明范围。

## 2. 独立性、接触顺序与来源依据

本人 RPF 旧准备先行冻结：`rpf-review-preparation/freeze.json`，SHA256 `edaa10f4b23540192a1d6827608b1ae543a0442c735762e48fcb0b8ea6ddf32c`，72 件绑定；其冻结时间为 2026-10-12 04:19:03.406707 UTC。root 实际接收后才正式交付本候选。当前审查目录在 04:31:11.893625 UTC 核不存在后独占建立，接收身份核验于 04:36:20.840185 UTC 完成。

候选作者早先已冻结文件，不等于本人在准备期接触它。准备期知道研究主题，故不称主题盲审；此前没有 RPF 新正文、公式或证明接触。本人没有读取 root MGC/MCE/FNC、selected HV 或未分派的新稿。

当前新证明作者仅 `/root/selected_spin_route`。root 提供研究任务、来源导航与披露后的范围核对；所收账记载其没有本批新公式、证明步骤或修补。本人没有提供候选修补，也没有与作者共享新证明。下文独立推导是审查核对，未成为改写候选的共同贡献。

本人此前是 MSB、QAC、ACM、MPC、FCC、LPO 的实际完整非作者 reviewer；是 SSG、CMS、PPD 主稿及实际完整 review 的来源读者。PPD 197 LF 完整独审是在本人 LPO 冻结之后、RPF 准备期间正式收到并读完，原 LPO 的接触史不回写。其他 reviewer 的票和其个人阅读不转给本人。

本次 22 份数学 source bodies 共 5,159 LF，均能精确对应本人已完成的旧全文阅读。当前另按需重读 LH、IRM 全文及 IH/OC/CD、SP、CFK、GM、CMS、MPC、LPO、SSG 的明确证明范围；具体 LF 与固定 blob 见 [来源范围](source-reading-and-scope.md) 和 `source-object-coverage.json`。采用的是这些正文中的实际合同，不是 PASS 字样。

六份作者祖先冻结的 197 个绑定对象和本人旧准备的 72 个绑定对象均由本次 metadata 逐项核回；这些是当前真实身份核验，不是 269 次数学审查。没有新远端 GET 或新 primary 阅读；既有固定源与 primary 阅读边界保持原样。

## 3. 原实验、实际密度和两层信息字段：RPF1–3

原概率 \(P\) 先取生成有序对 \((a,b)\sim\pi\)，另独立取目标有序对 \((x,y)\sim\pi\)，只抽原始 \((a\triangle b,\varnothing)\) 两 currents。重复物理标签不删除；仅 source boundary 使用 symmetric difference。所有 \(V,\lambda,w\) 都是原图／原 source 的量。有限图先用连通、loopless、零场、free、统一正 coupling；homogeneous Gaussian 的矩上界另在原临界格点应用。

IH 的明确规则在第一 charged vertex 的第一 unread edge 同步查询两个颜色，以 nominal 原 charges 驱动；普通完成要求两个 residual source 都空。proper observation 在 prospective target separation 前停，原 cap/guard 按其固定优先顺序检查，造成 crossing 的允许答案被保留。RPF 保留了这些不同停止的语义。[IH1–8](own-old-source-support/IH-main.md)、[OC6–13](own-old-source-support/OC-main.md)、[CD3–7](own-old-source-support/CD-main.md) 给出实际来源合同。

对一个原 supported integer answer，原与 shifted 第一颜色概率均分解为 parity 概率乘同一条件 magnitude 核；第二颜色的 parity 与 magnitude 核都相同。因此答案似然比只取决于第一 parity。原 decrement 是
\[
d_k=1_{k<\nu}L_k\frac{(p_k(z_k)-q_k(z_k))_+}{p_k(z_k)},
\]
而不是在 terminal score 内可随意替换的 compensator \(L_k\operatorname{TV}(p_k,q_k)\)。全文一直使用这个真实 decrement。

IRM 的固定 image event、late index、cap/guard 与 prospective original-source maximum 均由原 parity history、marks、固定模型参数决定。LH auxiliary 期望积分后是同一 prefix 的确定数值；其归一 minimum-hit 核给予 hit 的条件概率确为 \((m_{\rm aux}-M_0)_+/m_{\rm aux}\)。零 auxiliary mass 伴随零 minor／零 decrement，因此置零不丢失 mass。

由此 RPF2 的两项密度确实在 \(\mathscr H_{\rm par}=\sigma(\bar\beta,x,y)\) 可测，且 \(0\le j^{\min}\le j^\chi\le1_{A_s}\xi\le B=K_0\)。这里固定的是 IRM corridor 的初始 sector bound，不是随 deficit 增长的数值 cap，也不是全 prior 上的统一 \(\xi\) bound。

RPF 的 richer \(\beta\) 沿用 SSG5–8 的完整四标 integer record，并保留 proper history；它包含上述 coarse field 的信息。因此正文 LF130 的 \(j\) 在 \(\beta\) 可测及后验抵消，与给定 observer 合同一致。解析证明额外条件化的 residual currents、完整 \(K\)、\(q\) 和 augmentation 没有交给 observer。

只有在原普通完成之后，真实 remainder 才是 \(P_{G\setminus F}^0\otimes P_{G\setminus F}^0\)。每个 double-even 查询边的两计数同时为零概率为 \(\operatorname{sech}^2J\)，故 union positivity 的概率为 \(p=\tanh^2J\)。边间独立，并与 remainder 独立。parity 可测 \(j\) 在该 coarse conditioning 中抵消，RPF3 正确。

这不能扩展到任意 integer-predictable mask、LPO 的 count atom 或看了 unexposed currents 的 selector。正文已明确排除这些扩展；RPF14 的较大 \(\mathscr K\)-可测权重范围也不会反向扩大 padding 定理。

## 4. 固定原核的根系数与融合：RPF4–6

固定实际 \(N\)，先平均独立 first-spin signs，得到 \(E_N[VU\mid q,\zeta]=b_N=\sum_Dq_DW_D^2\)。因此本稿 \(r_i=E_N[Uq_i]\) 恰为旧 CMS coefficient 除以原 \(V\)。旧 component flip 的两种 root-color 差给出 \(Vr_i\ge W_{K_i}^2\)，同时适用于任一 raw component。[CMS4–6](received-rpf/sources/cms-main.md)、[SSG17–19](received-rpf/sources/ssg-main.md) 的前提吻合。

设原边连接不同 raw components \(i,j\)，在旧独立 color law 中记 \(H=\{q_i=q_j\}\)。则
\[
P(H)=\tfrac12,\qquad q_i1_H=(q_i+q_j)/2,
\qquad V^{-1}E[b_Nq_i\mid H]=r_i+r_j.
\]
条件化后的颜色正是 fused raw component 的一个 fair color，其余 colors 仍独立；没有按新的 current law 重抽样。保留原 coins，强制该 current 边 positive 后 \(\Omega^+=\Omega\cup\{e\}\)。

若旧 augmented roots 尚不同，\(b_N\) 增量为 \(2q_iW_{D_i}W_{D_j}\)；乘 \(q_i\) 后正好得到 RPF5 的 \(2/V\) correction。旧 coin 已成功或其他 path 已连接时 correction 为零；原 raw roots 已相同时整个 kernel 不变。没有漏掉条件事件概率的一半，也没有把 sum 误成 average。

SP 的所有 queried edge 都触碰 connected marked core \(A\)，所有 queried odd edges 已将该 core 连接。固定 coarse record 和真 remainder 后，每个 padding bit 的翻转只会融合这个 raw root 或不变。RPF5 加 \(r_i,r_j\ge0\) 因而证明 RPF6。原 magnitude 的不同正值不会改变这个核的 positive-support partition。

此证明控制的是 \(r_K\)。它没有给 \(Y_N\)、\(U^2\)、完整 mixed fourth moment 或非根融合的单调性，也没有使用 sourced current 支持上的 FKG。正文保持了这些限制。

## 5. 真 padding 支付与全池同核比较：RPF7–9

旧 MPC 的 \(f_{ij}(q)=q_i1_{i\leftrightarrow j}\) 在固定 coins 下是 odd increasing function。独立 product colors 的 association 给 \(E f_{ij}f_{kl}\ge0\)，再平均 first-spin signs 后得到 mixed polynomial 的全部 source coefficients 非负。因此固定同一 \(N\)，把 \(w1_E\) 限制到 \(w1_T\) 是合法的 source 单调比较。[MPC5–12](received-rpf/sources/mpc-main.md) 的这个具体证明足够，无须对 CMS 对角不等式作非法 polarization。

每副本在实际 queried positive block \(T\) 上同色，故 \(M_T^1M_T^2=W_T^2q_K\)。于是 RPF7 的右端恰为 \(V W_T^2r_K\)，其 \(\mathcal J\) 分母仍是 \(\lambda V W_E\)。没有将 full pool 假设为一个 monochromatic component。

对 \(E\setminus A\) 的每个 vertex，以 parity record 选一条 incident anchor。若该 edge 有 odd query，vertex 已在 \(A\)，故这里的 anchor 必为 double-even；positive bit 把它连到 \(T\)。对 \(A\) 的确定部分和其余非负权重求和，得 \(E_\xi W_T\ge pW_E\)，再由 Jensen 得 \(E_\xi W_T^2\ge p^2W_E^2\)。

\(W_T\)、\(W_T^2\)、\(r_K\) 都是同一有限 independent-bit product 上的非负 increasing functions。独立核对 last-bit covariance 为 \(p(1-p)\Delta f\Delta g\ge0\)，得到 RPF8 的两项 association。先固定真 remainder，再平均；\(j,W_E\) 在 coarse field 固定，故
\[
E_P\!\left[j\frac{W_T^2}{\lambda W_E}r_K\right]
\ge p^2E_P\!\left[j\frac{W_E}{\lambda}r_K\right].
\]
这验证 RPF9 的方向和常数。相同 parity gate 必须同时插入两边；正文这么做，且没有声称固定 gate 必留正 response。所有量在固定 summable source 下有确定的 \(W,V,\lambda,B\) 界。

## 6. 合法 Gaussian statistic、后验与能量：RPF10–11

\(T\) 从 observer 的实际 queried counts 可知；只用其中原坐标的系数 \(\sqrt{w_z/W_T}\)，平方和为一。signal 系数之和恰为 \(\sqrt{\alpha_R W_T/\lambda_R}\)，两个 noise family 独立。原 profile 没有重新加 dose；\(W_T>0\) 由 supported generating prior 的 \(a\in T,w_a>0\) 保证。

固定记录时，两独立 global replica flips 保持 kernel 和 current-only selection 不变，并在四种 root signs 上传递。故 root signs independent fair，且
\[
E[U\mid\beta,\sigma_a^1,\sigma_a^2]
=r_\beta\sigma_a^1\sigma_a^2,
\qquad r_\beta=E_P[r_K\mid\beta].
\]
独立标准 Gaussian noises 不引入额外信息。二元 channel 的条件 likelihood ratio 是 \(\exp(2\sqrt\theta S)\)，得到正文未编号 tanh-product 后验及 \(r_\beta^2Q(\theta)^2\) 能量。这里只断言这个合法 block statistic 的后验，不把它称为整个 \(Y_E\) 的全部后验。

原生成 prior 平均的一点 root occupation 给 \(EW_K=\sum_z w_zF_z^2/V\)，其中 \(F=G*w\)。GM5 的原 homogeneous Gaussian bound \(F_z\le\lambda\) 及 \(\sum_z w_zF_z=V\) 给 \(EW_K\le\lambda\)。GM6 的两点 identity 在保留非负 deletion-square 后给 \(EW_K^2\le2\lambda^2\)。结合上一节 padding 与 \(T\subset K\) 正好得到原 \(EW_E\le\lambda/p\)、\(EW_E^2\le2\lambda^2/p^2\)。没有经过 IIC 极限，也没有改变 \(\pi\)。

直接 noise 平均给 trial 交叉积分 \(\alpha E[j(W_T/\lambda)r_K]\) 和平方积分 \(E[j(1+\theta_T)^2]\)。第一项用 RPF8 的 one-power 版本得到 \(\alpha p\mathcal R\)；第二项用 \(j\le B,T\subset E\) 给 \(m+2B\alpha/p+2B\alpha^2/p^2\)。

对概率 \(\mathfrak F/m\) 应用 projection/Cauchy 后乘回 \(m\)，确切得到 RPF11 的未归一能量分母；没有遗失或多添 \(m\)。有限任意图保持 exact trial moment，只有原 homogeneous critical Gaussian 才代入上述统一常数。零 mass 不作归一化；\(\alpha=0\) 时 response 为零且公式一致。

## 7. 有界正测试：RPF12

\(F_{t,L}=\tfrac12[1+1_{\rm gate}\sin(tS_1)\sin(tS_2)]\) 的值在 \([0,1]\)。每个 statistic 的 Gaussian 系数向量范数为一，两个副本互不重叠；gradient 的粗界 \(t/\sqrt2\) 有效。此为 fixed-record Gaussian-coordinate Lipschitz bound，不是把任意两个不同 records 放进同一连续 metric。

global \(q\)-flip 给 \(\int U\,d\mathfrak F=0\)。两个独立 unit noises 产生 \(e^{-t^2}\)，两个 fair root signs 产生 \(r_\beta\sin^2(t\sqrt{\theta_T})\)。当 gate 成立，\(t^2\theta_T\le t^2\alpha_0L\le\pi^2/4\)，故 \(\sin^2x\ge4x^2/\pi^2\) 可逐点用在非负 \(j r_\beta\) 上。

将条件期望中的 \(r_\beta\) 还原为 \(r_K\)，再应用同 gate 的 RPF8，得到 RPF12 原系数 \((4/\pi^2)e^{-t^2}t^2\alpha_Rp\)。没有 Taylor remainder 或未付 clipping sign。没有固定 \(L\) 的正响应支付，也没有在 \(\alpha_R\to0\) 时声称一个未缩放正常数。

## 8. 物理方差的删根恒等式：RPF13–15

固定 \(N\) 及其完整 raw root \(K\)，删除其 vertices 与所有 incident edges，surviving source 不变、deleted coordinates 置零。固定外部 raw colors/coins 后，外部 augmented components 在 root 的两种颜色下相同。令连接到 root 的 distinct plus／minus masses 为 \(c_i,d_j\)，总和 \(C,D\)，根质量 \(a=W_K\)。

加回 root 时，第一副本 conditional second moment 的两种增量为 \((a+C)^2-\sum c_i^2\) 与 \((a+D)^2-\sum d_j^2\)。其 half-sum 恰为 \(E[b_Nq_K\mid\text{outside}]\)。平均外部得到 RPF13；这一步是同一原 kernel 的 identity，并不是选后 spin law 等于 fresh law。

完整 \(\mathscr K\) 记录含四 marks、有限 \(K\)、内部两个 integer currents 及整个边界的两个零计数。原 query 总从 charged positive core 发出，core 在 \(K\) 内；出界 query 必读到两个零。因而逐步重建原 deterministic history，连同 ordinary/proper stop、correlation mask 与 \(j,W_E\)。这些 weights 确实在 \(\mathscr K\) 可测。

给定一个 supported 完整 \(\mathscr K\) atom，finite factorial weights 跨 zero boundary 分解；原 source \(a\triangle b\) 在 \(K\)，第二 source 本来为空，所以 exterior 的两项 partition 都是 vacuum。目标 pair 独立，只是条件记录中的 labels，不能把 proper shifted sources 加入这一步。未完成 prefix 的第二 residual source 仍照常非空。

vacuum CFK physical kernel 在该 surviving graph 的 joint spin marginal 为 \(\mu_{G\setminus K}^{\otimes2}\)。因此 conditional exterior second moment 平均后是原 source 的 \(V_{G\setminus K}(w)\)。对 \(\mathscr K\)-可测 \(g\) 积分得到 RPF14，外部 current-sensitive \(g\) 无此直接抵消；正文明确保留该限制。

SP8 给的是原 unselected 完整 root 的 \(E_P(1-v_K)=\delta\)，不是 query loss 的相等式。\(r_K\ge0\) 与 \(0\le j\le B\) 遂给 RPF15 的 \(E[jY_N]\ge m-B\delta\)。除以 \(m>0\) 得非严格的 selected 单副本二阶矩 floor；它不能通过平方变成 selected \(U^2\) 下界，也不能产生严格超额。

## 9. 加权分解、误差和 covariance：RPF16–20

取 \(g=jW_E/\lambda\)，其在每个固定 \(R\) 下有界且 \(\mathscr K\) 可测。RPF14 直接给 \(\mathcal R=\mathcal X+\mathcal D\)。GKS 删除比较使用 zero extension，故 \(0\le1-v_K\le1\)，并可将其平方期望压到 \(E(1-v_K)=\delta\)。

Cauchy–Schwarz 与已付原 pool second moment 于是给
\[
0\le\mathcal D\le
B\sqrt{E(W_E/\lambda)^2}\sqrt{E(1-v_K)^2}
\le\sqrt2 Bp^{-1}\sqrt\delta.
\]
常数中的 \(B\) 是一次而非平方、padding 是 \(p^{-1}\) 而非 \(p^{-2}\)。相同 gate 可在所有 integrands 内插入，平方界只会减小。

因为 \(\mathcal R\ge0\) 且 \(\mathcal D\ge0\)，\(\mathcal X\ge-\sqrt2Bp^{-1}\sqrt\delta\)，并且 \(\mathcal R\ge(\mathcal X)_+\)。配合 RPF9 得 RPF18 的两项 \(p^2(\mathcal X)_+\) 下界；没有反向使用不等式。

IRM 正质量断言只沿其已经 stipulated 的 fixed-corridor／image 输入 family 使用。LH whole-chi 在该 family 支配 IRM 原 \(f\)-mass，minimum-hit 至多损失旧 \(\delta\)，其正 lower liminf 是旧 IRM15–17 的条件结论。RPF 不另造 collapse sequence，不把增长 cap 当 fixed \(B\)，也不在 \(\delta=0\) 处新定义 old masks。

CFK F7–11 的 hidden-mark output 是 \(\rho\,\mathcal B\)，其中 \(E_{\mathcal B}\rho=1\)。平均 \(Y_N\) 等于在该 output 下平均 \(\rho\)，故 \(E_PY_N=E_{\mathcal B}\rho^2\)。RPF14 取 \(g=1\) 再用 SP8，得到 RPF19 第二式。二者均保留原独立目标 prior 的总质量一。

最后展开 \(E[Z(Y_N-1)]\) 就得到 RPF20。\(\operatorname{Cov}_P(Z,Y_N)\) 可以负，fusion 只控制 \(r_K\) 沿 padding 的变化，未给这个 covariance sign。正文没有丢掉该项，因此 unselected calibration 未被偷换为 selected 支付。

## 10. 完整旧 LPO6 特化和反例范围

独立从 \(p_r=t^ra_r/(a_0+ta_1)\)、\(q_r=t^rb_r/(b_0+tb_1)\) 相减可得
\[
p_0-q_0=\frac{t(a_0b_1-a_1b_0)}{\mathcal N\mathcal N'},
\qquad p_1-q_1=-(p_0-q_0).
\]
故正文的 heavy parity 方向正确，TV 是该绝对值；LH identity 给 \(|a_0b_1-a_1b_0|=H_{\rm aux}m^{\rm aux}\)。乘实际 decrement、\(\chi\)、\(\gamma\) 和 minimum-hit fraction，得到正文 LF260–264 的全部前因子。

\(\mu_R(\beta_k)\) 已含 generating prior；\(\pi_R(x,y)\) 是第二独立原 prior，不能遗漏或再乘一次生成概率。common 第二 parity 使用真正 \(S_2\) 的两个 partition terms，之后保留实际 magnitude；branch remainder sources 是 \((S\triangle r_*\partial e,S_2\triangle\eta\partial e)\)，随后只走原 ordinary future。normalizers \(\mathcal N,\mathcal N'\) 不能换成无源相关。

把 terminal score 换成 \((W_E/\lambda)r_K\) 非负且固定 \(R\) 有界，合法进入原 branch expectation；terminal gate 必须留在其中。zero minor 不选择 heavy parity，forced nonseparating bridge 零 cost，prospective separating answer 未读。whole-chi 只撤掉 clipped hit fraction，得到正文所述替换。

LH partner-current resummation 中的 \(s_2,G_0L\chi/s'\)、外部 source square、两个 ordered evaluations 并不定义这个 branch future；CGP13–15 的 plus-pin mixture 也有另一 graph、source weight 和 covariance。它们的旧质量／几何信息不能直接支付当前 weighted score。

LPO 已核实的 count atom 具有真实 positive hit，却只有趋零的 \(V_R^{-2}\) 原双 prior mass，且 early、高目标 correlation、重复物理 slots，排除在 IRM 的 retained family 外。本稿只用它说明 pointwise inference 的边界，没有把它当正质量平均反例。

RPF7 舍弃了 \(E\setminus T\) 与其 cross terms，因此 \(\mathcal R\) 或 \(\mathcal X\) 小不推出整个 \(\mathcal J\) 小。正文的路线是充分条件，非必要条件；natural／fresh discrepancy、full-domain Gaussian baseline 和 native surplus 也没有被合并。

## 11. 真正的临界 complete-kernel 通行与全实限序

有限图 algebra 先成立。CFK F15–16 只给 local integer-current construction；本审查没有用它单独通过 global connection。所需额外合同是 CFK F17–19 的原 source-averaged exit tail、完整 finite root component 与内部整数／closed boundary 的 countable-space total variation，以及 F20–23 的实际 coloring、FK output 和 summable source 恢复。

固定 source sector 可由有限辅助 source 的正概率 mark atom 提取，其 conditional current law 不依赖辅助 source 权重。固定多个 observer roots 的完整 records 包含整个 connectivity；或用 first-exit event 与 finite-volume limsup tail 再放大 exit box。这样才进入原实际 critical law，未更换任一应用中的原 prior。

在该实际 countable kernel，signed source mass sums 由 \(W_R^2\) 绝对控制。有限路径见证与 product-color／source subsums 可通过 bounded convergence；fair root color conditioning 的概率仍为一半。因此 fusion、mixed positivity 和 root deletion 不是新的 adaptive weak-limit 断言。

RPF14 再固定一个完整 finite \(K\) 的内部两个 integer arrays、整个 zero boundary 与全部 marks。这个完全指定的 atom 是有限 cylinder；其条件概率为正。有限体积 factorization 可通过该正概率的有限边条件律，而所有 atoms 的 total mass 一由 complete-root finiteness／tightness 支持。任意未指定的无限连接不能替代这个 atom。

尤其核对了正文固定 hole 的 physical-kernel 证明。设 \(F_{\rm hole}\) 是该有限 hole 的 incident edges；对 double vacuum，事件 \(E_0\) 为这些边两个计数全零，finite-volume 概率为 vacuum partition ratio 的平方。自旋有限 reweighting 至少 \(e^{-\sum_{F_{\rm hole}}J_e}\)，故 \(P(E_0)\ge e^{-2\sum_{F_{\rm hole}}J_e}>0\)，在 outer boxes 中统一。

在同一 conditional current／raw-color kernel 下，使用原 coins 后删去 hole edges，使 hole augmented components 成为原 augmented components 的子集。原 vacuum 的 colored-FK output 正是 base \(\mathcal B\)；其 nonpercolation 与 fixed-root exit tail 经上述正概率除数转移到固定 hole。然后 complete augmented components 与 first-spin colors 才可通行。有限 vacuum coupling 的 physical marginal 为 free product，故极限仍是 hole free product。

这一推导无需 current-law 的 deleted-domain monotonicity，也无需对任意增长随机 hole 有统一 tail。给定 \(\mathscr K\) 时 hole 已固定；随后 countable disintegration／有界 source moments 可平均。这补足了不能仅说“cylinder TV”便省略的物理 kernel 环节，正文自身已经写出所需论证，无审稿修补。

固定 sector、固定 source cutoff、outer free volume／complete records 在先；每个固定 real \(R\) 恢复两个全 Gaussian priors 时使用原 normalizers。\(|G_H|\le1\) 给 edge／vertex-deleted source variance 的统一 cutoff 界，kernel polynomials 有 \(W_R\) 的确定界。ordinary trace 在实际 law 中有限，observer 的池 Gaussian sums 也有限，full target 用 \(\ell^1\) tail 与 fixed-scale \(L^2\) projection 恢复。

IRM numerical thresholds 直接定义在已构造的 critical record；无需假设有限盒 equality-threshold events 连续。最后才让 \(R\to\infty\)。RPF17 是每个 real \(R\ge1\) 的有限尺度界，其 vanishing 只随已 stipulated \(\delta_R\to0\)；没有声称全尺度新 deficit rate。\(p,B\) 固定，\(\alpha_R,L,t\) 的限制和零 mass 约定均保留。

## 12. 来源、执行与最终适用边界

CFK review 的真实对象是 211 LF，不是旧 PPD metadata 中保留的 226-LF typo。当前 RPF 已明确纠正身份而未改旧文件。\(F_z\le\lambda\) 的原 homogeneous upper 来自 GM5；SSG31 提供 Gaussian 卷积的另一方向比较。RPF 的 pool moment 计算正确采用前者，没有将 upper 误归于 SSG31。

SP/NS 的 actual padding、旧 LH/IRM completion、CFK/CCS physical kernel、SSG/CMS root flip、MPC mixed positivity、PPD pool moments、LPO branch expansion 均保持旧归属。新的融合、其 padding 应用和 complete-root weighted variance 接口可从所列全文独立核出；审查未进行全仓库或全论文的 priority 搜索，故不作绝对首创断言。

当前操作只有只读 source/candidate 接收、文本阅读、手工数学推导，以及自写 `uv run --no-project python` 的 UTF-8／hash／JSON／LF 账。没有执行或 import received helper，没有数学程序、模拟、枚举或 symbolic checker，没有修改远端或 peer unit。三个旧-source 导航显示的 clipping 已在执行账逐项记录；候选 294 LF 和所有实质采用段落均完整阅读，clipped 导航不计全文。

逐 20 式、全部未编号论证和十组请求的判断见 `formula-and-request-coverage.json`；整个收到对象与精确旧来源阅读范围见 `source-object-coverage.json`、[来源范围](source-reading-and-scope.md)；[执行账](contact-and-execution.md) 与最终读回／freeze 给出实际完整包身份。材料数量与 SHA 一致不替代上述证明审查。

因此本完整非作者审查通过 RPF-v1 **已经声明并证明的范围**，不要求候选修订。严格正的 \(\mathcal X_R\)、正的全池 actual response 及原始 Z³ critical free-state 的固定纯幂唯一全实 mesh \(\mathcal S'\) 极限、全部 Schwartz mixed moments、OS/clustering、非 Gaussian 与全 Möbius 共形结论，均未由本稿闭合。
