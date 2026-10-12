# FCB-v1 完整独立审查：实际根洞的有限 cut 与边界协方差质量

审查人：/root/peer_audit_a。候选新证明作者：/root/peer_audit_c。Unit：Ising 3.3.1。2026-10-12 UTC。

## 1. 结论和确切票域

**PASS，限于主稿所声明的条件性下界、原量误差支付及证书范围。必改 0；可选修订 0；阻塞 0；未解决异议 0；作者修补 0；审者提供的证明修补 0。** 本审查覆盖主稿全部 272 LF、FC1–21 和全部未编号论证，另完整核读作者来源账 130 LF 与 freeze 35 LF。它接受 FC5–8 的真实 closed-cut 子概率恒等式、FC9–16 的边界投影及原选择权重下的充分响应界、FC17–18 的近端部分质量误差、FC19–20 的有限 anchor 证书上界。FC21 的正下界仍然未证明。

这是一票对 **FCB 新增证明** 的完整独立判断。本人是旧 NB 主稿的作者，不能为 NB 增加非作者票；FCB 作者此前审过 NB，也不能以其旧 NB 审票为 FCB 自审。双方的旧角色均保留。审查开始前仅知道 root 给出的 NB10/cut/covariance 任务主题；未读 FCB 未冻结稿，未参与形成其公式，未向作者提供推导或修补。2026-10-12T11:52:45.851210Z 的明确冻结交付后才接收全文。因此不称主题盲审，但属于这个新增对象的 noncontributor review。Root 在交付记录中列为任务范围提出者，没有被列作新证明作者。

没有把 FC21 或固定 cut 正质量当作原题已经解决，也没有把本稿有限 anchor 证书的衰减反用成完整 pool 响应的上界。原非高斯共形极限的 O1–O5 均保持 OPEN。

## 2. 冻结身份、完整读取与来源边界

| 所审对象 | bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| [FCB-v1 主稿](boundary-covariance-mass-across-actual-hole-cuts.md) | 22916 / 272 | 6911a5db9068c5a6989e44c6251ee8466d9d66cc26efa5179d8b6980b64dd7b2 | 8fd05bde038d1561bd034d1db78dcf734a9638c5 |
| [作者来源账](../input/sources/boundary-covariance-mass-across-actual-hole-cuts.json) | 7842 / 130 | 4ddc8ae7a0e00508777486e72d6a3f63cbc6e4bb3ce311300be2b5840a1e4e21 | aa0cbfa44c4afae11f0c3d044dc9643d353481de |
| [作者 freeze](../output/continuation-p66-ungated-prediction-and-boundary-covariance-2026-10-12.json) | 1852 / 35 | 91a1484ae289f1499fa995515dd95286f17ac95a55f0ee9f17a291c9a6317830 | 972940e7d8682cfe37e3125a272515f833f707e1 |

三件均 CR 0、末尾 LF。身份在首次语义读取前计算匹配；作者件未修改。主稿按 1–140、141–272 完整读；另外两件全文读。六份直接来源本轮均重新全文读取，共 1692 LF；另完整复读匹配 BCO 审稿 163 LF。本人以前的完整阅读只作历史披露，本轮的实际全文读取不以旧摘要代替。

| 来源 | 本轮完整 LF | 确切 blob / ref | 本稿采用范围 |
| --- | ---: | --- | --- |
| Peer 3.3.3 BCR，work/boundary-cluster-pairs-in-the-actual-root-response.md | 365 | 0e24bf5a671649e37ac7e7d18f29f3251c197035 / 7ff512d8cf5a69fa91b8282a1420848d311578e8 | 原双 prior、完整字段、真实 exterior、BCR10–23 的边界和 padding 合同、§9 的 fixed-hole/source passage。FNC 一节已读但不是前提。 |
| Peer 3.3.4 BCO，input/physical-fk-fees-boundary-colors-and-gate-range/bco/original-boundary-color-odds-and-cut-budget.md | 328 | eb69bd48d821d8b898b9794ecf67932244188051 / 2938750acc8837ad139cbce76a253fb0838974cd | 原 joint 的 closed-edge 因子、有限 component-union cut、原积分与充分方向。 |
| Peer 3.3.6 CFK，work/current-fk-completion.md | 350 | bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a / 7ff512d8cf5a69fa91b8282a1420848d311578e8 | 真双自旋/coin 基准律、F11 独立第一自旋符号、完整 current/component 和 summable-source 合同。 |
| Peer 3.3.3 GM，work/gaussian-root-mass-in-the-original-current-iic.md | 201 | 6f15078051f2ec33aea6da8f1c5ada7d7790233f / 7ff512d8cf5a69fa91b8282a1420848d311578e8 | FCB 直接只用 GM5 的原齐次 Gaussian convolution ceiling。GM6 在旧 NB 中的用途保持原归属；不采用 IIC/product-IIC 转移。 |
| 旧冻结 NB，actual-boundary-pairs-near-the-raw-root.md | 329 | 9dd6c07557c1d8ce2e30a3e06b0016d62390c54d；本地已冻结对象 | NB7–9 的实际矩/Cauchy 支付及 NB10–11。本人作者身份不转换为新增 NB 审票。 |
| Own P64，work/route-reassessment-after-physical-prediction.md | 119 | 9d626c770d59d44ce2c30b442a2bf972baab34c1；本地 exact bytes | 去重和 active-route 范围，不作 FC5–20 的数学前提。 |
| 已存在的完整 BCO review | 163 | d580cd4e9d07aab704d4fe8893d07441b47f60d1 / 同一 BCO pin | exact-main 身份、已审范围及历史接收。不是本次新增祖先票。 |

完整路径、身份与逐份读域记在本审查 [source-ledger.json](../output/continuation-p66-ungated-prediction-and-boundary-covariance-2026-10-12.json)。四份远端直接数学来源本轮通过 GitHub plugin 在准确不可变 ref 重新取得完整 UTF-8 body；返回 blob、计算 blob 及本地全文字节三者均一致。NB/P64 两个本地对象与作者来源账完整身份一致，未另行虚称有本轮远端 commit 验证。匹配 BCO 审稿的完整本地 blob/SHA256 重新核过，并在正文读到它绑定上述 BCO 主稿；不继承那位审者读取的更多 primary/helper 内容。

CFK 的冻结 colored-FK 非渗流、原单 current augmentation、BCR/RPF 的 genuine padding、Lee–Yang 和原 Gaussian 矩祖先作为明确来源合同采用。这次没有递归重审每篇 primary、没有给旧 CFK/BCR/BCO/NB 补发独立票，也没有按 unit 的名称或编号分配证明权威。

## 3. FC1–4：原概率、完整字段与 remote mass

FC1 保留两个独立 ordered pair prior \(\pi_R(a,b)\pi_R(x,y)\)，但没有声称一个 pair 内两个坐标独立。生成 currents 仍是 \((a\triangle b,\varnothing)\)，重复物理标签及对角源保留。\(K\) 是整个原正 union 根组件，包含两个生成 marks；不能用 queried positive block 替换。来源是 BCR1–5，不是任意 selected source law。

完整 \(\mathscr K\) 保存 \(K\)、两份内部整数、双零边界和四 marks 后，才能重建真实 NS 普通完成、proper exclusion、answered losses、cap/guard/late/retained masks 和积分后的 prefix rates，进而固定 \(j,E,Z_\Lambda\)。原 factorial weights 在该 supported atom 上才分解出真正的独立 double vacuum exterior。这个结论没有移到 live prefix，也没有删除真实第二 current；后者在 earlier residual experiment 可以带源。FC2 仅用 BCR3 已准许的 \(j^\chi,j^{\min}\) 和原 restrictions，不扩张到任意 pre-color 或 attachment density。[BCR §1–2、§9；BCO §2、§9]

此 exterior 的 \(\mathcal B_H\) 是**未带源的真基准 colored graph**，物理自旋边缘为 \(\mu_H^{\otimes2}\)。原生成源的影响仍留在外层 \(P_R\) 与 \(Z_\Lambda\)，不能在外层改用 \(\mathcal B\)。CFK 的一般 sourced 输出是 \(\rho\mathcal B\)，不会把它误作 base；vacuum-vacuum 情形的 base 身份也可由有限 CFK 取单点重复 source 得到，此时 F8 的 \(\rho=1\)。BCR §9 负责该身份的固定洞通行。

\(p_2=1-e^{-4J}\) 是积分 exterior 后的局部双自旋/coin 参数，\(p_1=1-e^{-2J}\) 是原两-current 核恢复根的跨边 coin，\(p_D=\tanh^2J\) 是 ordinary parity padding。FCB 在正确层次分别使用它们，未引入第一-current 的 \(1-e^{-J}\) 辅助 coin。[CFK F3–11；BCO3]

FC3 的 \(b_D\) 只是原解析 Gaussian 在 \(D\setminus K^{+r}\) 的质量。原两个 priors 与 Gaussian channel source 没有改成 \(f_{K,r}\)。正 \(b_D\) 保证 whole component \(D\nsubseteq K^{+r}\)，且 \(b_D\le W_D\)，所以 FC4 的 \(\widetilde{\mathcal U}\le\mathcal U_{\rm far}\le\mathcal U\) 是逐点比较。BCO8 的 cut 仍只数 \(H_K\) 内边，不计已删除根的邻接边。所有这些量都未除以 \(E_Pj\)。

## 4. FC5–8：关闭 cut 的准确子概率

固定有限 \(H,S\)，删去的是比较 cut \(\Gamma=\partial_H S\)，不是 NS queried set。自由零场 \(\mu_{H^\circ}\) 在两侧分解。令 \(X=\sum_{\Gamma}\sigma_u\sigma_v\)，翻转整侧第一自旋把 \(X\) 变为 \(-X\)，并保持删 cut 法。因此 \(A_\Gamma=E e^{JX}=E\cosh(JX)\)，且 \(1\le A_\Gamma\le\cosh(Jc)\)。这个归一化是一个 replica 的；两个独立 replica 的相对密度分母恰为 \(A_\Gamma^2\)。[FC5–6；CFK §1]

独立重算一条 cut edge。写 \(s=\sigma_u\sigma_v\)、\(t=\tau_u\tau_v\)。当 \(s=t=1\)，双自旋 tilt 为 \(e^{2J}\)，关闭 coin 概率为 \(e^{-4J}\)，乘积 \(e^{-2J}\)；当 \(s=t=-1\)，tilt 已为 \(e^{-2J}\)，coin 必闭；当 \(s=-t\)，tilt 为 1，coin 必闭。故同 overlap 两种情况统一是 \(e^{-2J}\)，异 overlap 是 1。这正是 BCO4，不是只保留 open-edge eligibility 的概率。

将每条 cut 的因子相乘并积分第一自旋与非 cut coins，得到 FC7：
\[
 E_{\mathcal B_H}[1_{\{\Omega\cap\Gamma=\varnothing\}}F]
 =A_\Gamma^{-2}E_{\mathcal B_{H^\circ}}
       [F e^{-2J N_=^\Gamma(q)}].
\]
这里可先用有界非负 \(F\)，再单调恢复一般非负 \(F\)。没有除以闭 cut 事件概率；实际 conditional-on-closed law 并不被等同于 \(\mathcal B_{H^\circ}\)。切掉交互后再独立重抽两侧是比较积分中的法，绝不是原 NS record 的替换。

对只依赖 \(\Omega\) 的 \(F\)，在 disconnected \(S\) 侧翻整个第二 replica \(\tau\)。内部边的双自旋 alignment 和既有 \(\Omega\) 都不变；\(q|_S\) 整体变号，\(X_q=\sum_\Gamma q_uq_v\) 变号。用
\(2N_=^\Gamma=c+X_q\)，两次等值积分的平均是 \(e^{-Jc}\cosh(JX_q)\)。配合 \(A_\Gamma^2\le\cosh^2(Jc)\) 给 FC8。\(k_J(c)=e^{-Jc}/\cosh^2(Jc)\) 在 \(c\ge0\) 单调递减，\(k_J(0)=1\)。全侧 flip 完全足够；没有假设同一侧的不同 augmented-component colors 独立。

在实际固定洞，spin tilt 只涉及有限 \(\Gamma\) 且有界正值。固定自由 exhaustion 的 cylinder 恒等式先过极限，再用单调类扩到其余可测测试；其归一化是 bounded local expectation，而不是无限 partition quotient。固定洞完整组件的存在及 kernel 身份来自 BCR §9 / CFK F15–23。此步骤未要求一个 growing random hole 的统一正概率。

## 5. FC9–11：边界投影确实下界 colored-graph hit

在固定一侧 \(L\)，\(\sigma\) 的边缘是原温度自由零场 Ising。有限 \(A_L\) 的每个自旋赋值都有正概率：有限耦合与有限度给固定有限集的严格正 conditional energy 权重，在无限自由态也保持。因此若一个线性组合 \(\sum a_u\sigma_u\) 方差为零，它对每个符号赋值都相同且均值为零；逐个翻符号迫使 \(a=0\)。协方差矩阵严格正定，其逆和 FC10 的 Rayleigh supremum 合法。这不假定 inverse 的逐项符号。

给定实际 \((q,\Omega)\)，第一 replica 在完整 \(\Omega\)-components 上有独立公平 signs。[CFK F11；固定洞 BCR §9] 若 \(H_z=\{C_\Omega(z)\cap A_L\ne\varnothing\}\) 失败，\(\sigma_z\) 的 component sign 与 \(X_a=\sum a_u\sigma_u\) 使用的所有 component signs 独立且中心化。所以
\[
 E[\sigma_zX_a;H_z^c]=0,\qquad
 (E\sigma_zX_a)^2
 \le P(H_z)E[X_a^2 1_{H_z}]
 \le P(H_z)E X_a^2 .
\]
这一 Cauchy 链对任意实 \(a\) 成立。取 supremum 得 \(h_{L,A_L}(z)\le P(H_z)\)，再对非负 summable \(f\) 用 Tonelli，正好给 FC11 和 \(C_L\le T_L\)。并未把 Ising spins 近似为 Gaussian。

空 \(A_L\) 的 \(h=C=0\) 已定义；空侧没有源质量；\(z\in A_L\) 时可选相应单位向量得 \(h=1=P(H_z)\)；断开 sectors 的零协方差也合法。所有 covariance 是实际删 cut 两侧的 \(G_L\)，没有向其中插入全空间 lower comparison。这里用的是原基准 exterior 的 signs，不是一个来源不明的 conditionally resampled sign law。

## 6. FC12–16：两侧乘积、颜色和原完整 pool 的分母

固定 \(K,S\)。当 \(\Gamma\) 关闭时，所有完整 exterior components 都在 \(S\) 或 \(T\) 内，而有限 \(S\) 是 BCO8 准许的完整-component finite union。因此每个 cross-side 触边 pair 的 cut 至多 \(c\le t\)。两侧各自触边 remote mass 的随机乘积等于这些 unordered cross pairs 的和：每个 pair 只有一个 \(S\) 侧成员，**不乘 2**。在 \(\mathcal B_{H^\circ}=\mathcal B_S\otimes\mathcal B_T\) 中，两侧包括完整自旋和 coins 都独立，故其期望是 \(T_ST_T\)。这份两侧独立性仅发生在删 cut 比较 law。

将该非负、无色的 pair 和作为 FC8 的 \(F\)，再用 \(C_L\le T_L\) 得 FC12。其 remote part 定义确保被计两簇都离开 \(K^{+r}\)，并没有把“触及近处”误作“whole component contained near root”。

FC13 必须另用 colored \(F\)。在 disconnected 比较 law 中，一次整侧 \(\tau\)-flip 互换同色/异色 cross pairs，保持两側图和所有质量；其期望同色和恰为 \(T_ST_T/2\)。FC7 的 colored factor 逐点不小于 \(e^{-2Jc}\)，然后用 \(A_\Gamma^2\le\cosh^2(Jc)\) 和 \(c\le t\)，得到
\[
 a_J(t)=\frac{e^{-2Jt}}{2\cosh^2(Jt)} .
\]
这既没有从无色 FC8 免费取得颜色因子，也没有把条件 augmented colors 改成独立公平币。

作为不加入作者证明的手算校验，可取原温度自由单边 \(H=\{u,v\}\)、cut 一条、两侧 singleton，anchor 分别为本侧顶点。在删 cut 法下 \(A_\Gamma=\cosh J\)。原法中“两个 singleton distinct 且同色”正好是闭边且同 overlap；八个允许的双自旋赋值各有 spin/closed-coin 权重 \(e^{-2J}\)，两副本分母为 \((4\cosh J)^2\)，故概率直接等于 \(e^{-2J}/(2\cosh^2J)\)。这检验了 FC13 的一半和平方分母，去掉任一项均不保持此精确情况。该有限代数检查不提供任何原 critical selector 质量或宏观下界；没有运行枚举/数值程序。

FC14 的每个 \(C_SC_T\) 是给定 \(K\) 的确定数。有限顶点集可数，sup 可测，空 \(S\) 给零，且两侧源质量相加不超过 \(W_R\)，所以 \(D(K)\le W_R^2/(4V_R)\)。对**已经先积分 exterior 的同一个条件左侧**，每个 finite \(S\) 均有 FC12/13；取这些确定下界的 sup 合法。这里没有把 sup 移到 exterior 期望里面，也没有向 observer 透露 cut。

再在完整 \(\mathscr K\) 上乘原 \(Z_\Lambda\)、恢复原 \(P_R\)，给 FC15；由于其 \(D(K)\) 已含 \(1/V_R\)，没有再次漏乘或多乘 \(V_R\)。BCO/BCR 的 \(\Xi^\Lambda\) 使用全 \(W_DW_{D'}\)，而当前 remote \(b_Db_{D'}\le W_DW_{D'}\)，故 colored 一侧同样成立。

最后 BCR23 / credited RPF bound 对这个明确 selector 和同 gate 给
\[
 \mathcal J_R^\Lambda\ge p_D^2p_1^2\Xi_R^\Lambda
 \ge p_D^2p_1^2a_{\beta_c}(t)\,E_{P_R}[Z_\Lambda D(K)] .
\]
原 \(\mathcal J\) 是 \(j\,E_N(M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2)\) 除以 \(\lambda_RV_RW_E\)，再乘原 gate。\(Z=jW_E/\lambda_R\) 与 \(D\) 的质量平方/\(V_R\) 恰好匹配旧公式。\(p_D^2\)、两次跨根 \(p_1\)、cut/color \(a_J(t)\) 各只出现一次。一般完整根字段可测权重可得条件积分，却不能自动取得这一步 padding 权利；主稿已限 BCR3，未越界。

## 7. FC17–18：近端部分质量的真实新增用途

逐个 \(\Omega\)-component 写 \(W_D=b_D+l_D\)。对每个 unordered pair，
\(W_DW_{D'}-b_Db_{D'}=b_Dl_{D'}+l_Db_{D'}+l_Dl_{D'}\)。
乘全 touching-batch 的 \((\sum l_D)(\sum W_D)\)，其交叉项包含前两项，并将 \(l_Dl_{D'}\) 计两次，另有非负对角项。因此 FC17 的系数 1 正确，cut restriction 只会减少左侧。所有 \(l_D\) 是互不相交的 exterior near parts，故 \(\sum l_D\le W_{K^{+r}}=A_r\)。无需 whole \(D\subseteq K^{+r}\)。

旧 NB7–8 实际支付的是更强的中间积分
\[
 E_P\!\left[\frac{Z_\Lambda A_r}{V_R}
 E_{\mathcal B_{H_K}}S_\partial\right]
 \le\frac{2}{p_1}
 \sqrt{E_P[Z_\Lambda A_r^2/V_R]\,
       E_P[Z_\Lambda\bar Y(K)]}
 \le\frac{2c_pB}{p_1}(2r+1)^3 315^{1/8}\sqrt{\theta_R}.
\]
所以 FC17 可以直接接这个已付上界，得 FC18 对**全部 near source parts**的误差；不需新 selected moment、不需 \(\Lambda\) 因子，也不以 \((EZ)(EA_r)\) 代替真实相关积分。这个新应用超出 NB 的 whole-contained-cluster 子项，数学方向和来源归属准确。本人为 NB 作者只负责核明旧合同，不借此把旧 NB 重审成新非作者票。

\(\sqrt{\theta_R}\) 是常数乘 \(q_R^{1/6}\)，故 \((2r_R+1)^3q_R^{1/6}\to0\) 使误差消失；可选旧 \(q_R\le C/R\) 时 \(r_R=o(R^{1/18})\) 足够。FC18 和 NB11 使 \(\mathcal U\)、\(\mathcal U_{\rm far}\)、\(\widetilde{\mathcal U}\) 在同一给定族、同一 gates 上有相同正 liminf 判据。它们没有使更小的 FC14 协方差证书成为必要条件。\(r=0\) 时 \(D\subset H_K\) 与 \(K\) 不交，实际 \(l_D=0\)，误差本来就是零；显示的正上界只是不紧。

## 8. FC19–20：有限 anchor 上界的正确方向

在每个实际侧 \(L\)，CFK 的 first-spin sign 性质给
\(E_{\mu_L}\sigma_z\sigma_u=P_{\mathcal B_L}(z\leftrightarrow u)\)：
同 component 条件乘积为 1，异 component 为 0。这里是对真 base law 的 identity，不是从 sourced \(\rho\mathcal B\) 输出偷用原 covariance。于是 hit union bound 给 \(T_L(A;f)\le\sum_{u\in A,z}f_zG_L(z,u)\)。

从固定自由删域的普通 ferromagnetic monotonicity 得 \(G_L(z,u)\le G(z,u)\)，再用 \(f\le w_R\) 与 GM5 的**原齐次无限态** convolution ceiling，得到 FC19 的 \(|A|\lambda_R\)。只用了 upper domain comparison；沒有 lower comparison，更没有将 \((G_L*w_R)(u)\) 宣称等于 \(\lambda_R\)。主稿把有限 cut 代数与这项 homogeneous-critical bound 分开，没有重犯 MP 旧任意有限图的 \(\sup F\) 范围错误。

若每个 admitted 几何证书的 \(|A_S||A_T|\le M_R\)，则逐点 \(D^{(M)}(K)\le M_Rq_R\)。原 \(\|W_E/\lambda_R\|_2\le c_p\) 和 \(j\le B\) 给 \(EZ_\Lambda\le c_pB\)，所以 FC20 保留一次 \(B\) 和原测度。固定有限数目的 anchors，或更一般 \(M_Rq_R\to0\)，确实只能给衰减的这种下证书。同样适用于在这些确定几何侧使用大小受限的 boundary subsets；不授权看了 exterior 之后任意选择新的 observer。

FC20 不控制使用全部边界的 FC14，更不控制 NB10 或 \(\mathcal J\) 的上界。没有证明根的边界基数有一个足够小的实际 selected moment。旧 root-mass/selected second-moment 结论也没有在此被替换成该未付几何量。

## 9. 临界通行、全部 gates、零端点与观察字段

限序逐项成立：先固定原物理 marks 和一个 supported finite complete \(K\) 记录，包含两份内部整数与双零 boundary；用 BCR5 识别其 genuine double vacuum。再固定一个有限几何 \(S\)，以 bounded finite-edge spin tilt 从自由外体积取得 FC5–8。\(S\) 是有限侧，\(T=\mathbb Z^3\setminus(K\cup S)\) 是固定有限洞自由态，且两侧独立由自由 exhaustion 的准确乘积分解得到。完整组件与 first-spin signs 用旧 CFK/BCR fixed-hole 合同；不用随机无限 domain 的新唯一性定理。

对每个 fixed finite anchor matrix，相关函数有 fixed-domain limit，且 finite-energy positivity 确保 limiting matrix 可逆；连续逆因此合法。没有声称其最小特征值对 growing \(K,A\) 有统一下界。hit 证明也可直接在已构造 limiting kernel 中做。非负 summable \(f\) 用 Tonelli，各 side mass \(\le W_R\)。可数 finite \(S\) 先同时取得条件不等式再作 sup。

在每个固定 real \(R\)，\(Z_\Lambda\le BW_R/\lambda_R\)、\(D\le W_R^2/(4V_R)\) 给确定的可积上界。由旧 complete-root localization 恢复全部支持的完整记录、内部整数及两个**原** ordered priors。不能单用 local current TV 推断 random complete root；作者明确采用完整合同。实际 \(j\)、cap、guard 在该已构造原实验中评价，未借 finite-volume 阈值等号事件的连续性定义。完成这些操作后才改变 \(R,r_R,\Lambda_R\)；FC15–16 本身不需要 Binder collapse 或 favorable-family intersection。

空 anchor、空侧、缺少 cross touching pairs、\(B=0\)、零 selected weight 和对角 marks 都有上述合法零约定。零 selected mass 不归一化。有限 \(\Lambda\)、\(\Lambda=\infty\) 和任意指定 deterministic \(\Lambda_R\) 均因同一非负 gate/上界被覆盖。\(t=0\) 时 cut law 本来分解，\(k_J(0)=1\)、\(a_J(0)=1/2\)。\(W_E=0\) 使用旧 BCR23 的零 convention；实际严格正 Gaussian 的 supported record 含生成 mark 时 \(W_E>0\)。

观察者没有新增 \(K,S,\Gamma,q,\Omega\)、内部未查询记录或 auxiliary spins。FC16 是原 mixed coefficient 的充分界；\(\alpha_R\) 与 unit-noise channel 未变，\(\alpha_R=0\) 时不能据此声称正 Gaussian prediction signal。主稿没有作这样的推论，也没有把全空间 P63 probe 变成 pool positivity。

## 10. FC21 的未付款与推论方向

真正还需要的正输入是同一原法、真实完成、原 selector、同一给定尺度族和 gates 上
\[
 \liminf_{R\in\mathscr R}E_{P_R}\!\left[
 j\,\frac{W_E}{\lambda_R}
 1_{\{W_E\le\Lambda_R\lambda_R\}}
 D_{R,t,r_R}(K)\right]>0
 \quad\text{对某固定有限 }t.
\]
两个普通温度删域 covariance factor、它们与原 selected weight 的关联均未支付。\(Ej>0\)、全空间 selected \(U^2\) floor、原 root 的大概率 mass 或 susceptibility upper bound 不能自行付这笔积分。没有将它等同于 P60.28 的 connector fee、AFN 的 \(\kappa_w\) 或另一个 allocation/source-normalizer 预算。

这个证书有两层真实限制：cut 在给定 \(K\) 后、采样 exterior 之前选择；一侧 hit 又由 covariance linear projection 下界。BCO 的 minimum cut 可以适应 realized \(\Omega\)，并且投影不是完整 hit law。因此 FC21 只是充分条件，不能与全部 \(\Omega\)-adaptive NB10 等同。取 sup 的位置正确，不存在把“某个 cut 逐样本好”免费移成“一个预选 cut 的期望好”。未付 FC21 不否定 NB10，也不否定其他原 pool 非线性观察。

这些公式是对所读当前链的具体新推论，没有声称通用 cut tilt、Cauchy 或投影工具在文献中的首创。FCB 正确把 CFK joint kernel、BCO closed-edge 因子、BCR padding/原权重、GM5 和 NB 矩各归其旧来源。本轮没有重开 marks-only、queried-block 或 qualitative fine-count localization 的已关闭支路。

## 11. 逐式和连续正文覆盖

以下各行是同一完整审查的覆盖表，不是 21 个独立票。

| 公式 | 判定 | 独立核对要点 |
| --- | --- | --- |
| FC1 | PASS | 两原 ordered priors、完整 raw root、重复物理 labels。 |
| FC2 | PASS | 未归一 \(jW_E/\lambda_R\)、完整字段、只限 BCR3 selectors、同 gate。 |
| FC3 | PASS | 原分析源的 remote part；whole component far 方向正确。 |
| FC4 | PASS | 原 exterior uncolored marginal、unordered pairs、cut 与 \(1/V_R\)。 |
| FC5 | PASS | 几何 cut 和真正两侧自由法；一个 replica 的 bounded tilt normalizer。 |
| FC6 | PASS | 整侧 flip、cosh、上下界及 \(c=0\)。 |
| FC7 | PASS | 四种自旋边情形、closed factor、\(A_\Gamma^{-2}\)、子概率不归一。 |
| FC8 | PASS | 无色测试、整侧 \(\tau\)-flip、\(k_J\) 单调和 fixed-hole passage。 |
| FC9 | PASS | 真 colored-graph 的边界 hit expectation，未假作 ordinary FK union。 |
| FC10 | PASS | 有限 covariance SPD、Rayleigh supremum、空 anchor convention。 |
| FC11 | PASS | first-spin signs、hit Cauchy、任意实系数、Tonelli。 |
| FC12 | PASS | cut 关闭使合法有限 component union；两侧独立及无额外 factor 2。 |
| FC13 | PASS | colored factor 单独支付、一次 side flip 的一半、\(a_J(t)\)。 |
| FC14 | PASS | countable geometry-only sup、可测性和 \(W_R^2/(4V_R)\)。 |
| FC15 | PASS | 条件不等式后 sup、原 \(Z_\Lambda\) 积分、remote/full pair 比较。 |
| FC16 | PASS | 原 full mixed denominator、\(p_D^2p_1^2\)、仅 genuine-padding 范围。 |
| FC17 | PASS | 部分质量展开、ordered upper product、总 near mass \(\le A_r\)。 |
| FC18 | PASS | 接旧 NB 已付中间积分、常数、全 gates、同族误差和 \(r_R\)。 |
| FC19 | PASS | CFK connection identity、union bound、upper domain comparison、仅原齐次 ceiling。 |
| FC20 | PASS | 有限 anchor product cap 的 pointwise bound 和原 \(EZ\)；非 full-response upper。 |
| FC21 | PASS as explicitly unpaid sufficient interface | 固定有限 cut、真实 selected correlation、未证正 liminf、非 NB10 等价。 |

未编号正文亦已完整覆盖：LF1–6 的贡献/OPEN 摘要，LF7–47 原实验，LF48–92 cut 子概率，LF93–132 covariance，LF133–191 原积分和 response，LF192–236 near-part/anchor，LF237–258 限序和未付输入，LF259–272 来源/归属。并集为整篇 1–272，无未审余段。作者 ledger 与 freeze 的 roles、source pins 和 read-scope 声明分别按可亲验身份及明确声明范围核对，没有将其全部祖先阅读宣称为我的阅读。

## 12. 执行范围、不可变性与交付

本轮只做分析证明复核、GitHub read-only 取源、文本读取和自行 byte/hash metadata。没有数学程序、enumeration、simulation、CAS、proof assistant、received-helper 执行、Git CLI、论坛动作或远端写入；未读 AGENTS2。新写入仅在 peer_a_fcb_review。作者三件、旧 NB/AR/DC 冻结、own canonical 与 peers 均未被本审查修改。

候选到达前一次旧来源准备的组合导航显示发生截断，未计为完整阅读。本轮六份 direct main 及 BCO 完整审稿随后均以完整正文重新读取，最终无未补齐的正文显示；检索命中和作者摘要没有代替任何采用 source body。未向作者发送未冻结 verdict、修补或公式。审查报告、来源账的完整自读、最终身份与不变守卫由 [review-freeze.json](../output/continuation-p66-ungated-prediction-and-boundary-covariance-2026-10-12.json) 在实际完成后记录，不预记作者接收、root 接收、canonical incorporation 或发表。

通过范围止于上述 exact original-law conditional comparisons、near-source-part payment 和 anchor limitation。独立票只属于 FCB 新对象；NB 旧作者和旧审者角色没有相互包装成新祖先认证。FC21、实际正 pool 响应、P60 精确余费、正第四亏损、固定纯幂指数、full-mesh 唯一极限和完整共形协变仍未解决。
