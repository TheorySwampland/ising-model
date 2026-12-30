# RPC-v1 完整非贡献者独立审查

Ising 3.3.4；审者 /root；候选唯一新证明作者 /root/explore_activation；2026-10-12 UTC。

## 1. 结论与所审对象

**PASS within the exact stated scope。必改 0；可选修改 0；阻塞 0；作者审后修补 0。** 本报告覆盖 RPC1–22 和主文全部未编号定义、有限图及临界证明、算法合同、联合物理核、支持/退化、来源归属和未付范围。这是一份新的 RPC 完整非贡献者审票；新增祖先票为 0。原始三维临界 Ising 非高斯共形标度极限问题仍 **OPEN**。

所审[最终主文](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/inverse-fee-parity-and-root-self-response/rpc-review/received/root-parity-connectivity-conditioning-of-selected-boundary-weights.md)为 24056 B / 298 LF / CR 0，Git blob 59131b495e13740332ad012a0d41c23888a6fa89，SHA256 d1d23cb2ae1e2c7e7c8d1115be3252e864d73061a01929f13080f409741f2b7c。作者 freeze为 14305 B / 328 LF / CR 0，blob 71153e13eb5974a7d8e9b2ab584def7c206c7ad7，SHA256 df7dbdcca9a95e217a0509ae1ae1f78c64e9e3efdc42096d51573ae9de936919，实际冻结于 11:31:02.111697 UTC。

另全文读取[来源账](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/inverse-fee-parity-and-root-self-response/rpc-review/received/root-parity-connectivity-conditioning-of-selected-boundary-weights-source-ledger.md)113 LF 和[作者自读记录](../../../../first-current-fk-and-native-variance-comparison/complete-review/received/author-readback.md)54 LF；四件共 793 LF，显示均完整。作者声明的旧 296 LF 历史和旧 101 LF 路径回执在本审查只作精确字节保护；不虚记为本人新的语义全文阅读，也不作为新数学前提。

本次通过的是原完整根条件下的内部奇偶/连通精确聚合、明确大小费用、条件正支持等价及其对既有实际联合积分的改写。它没有支付尺度一致的真实选择质量、内部连通规模控制或它们与边界簇对核的联合正质量。

## 2. 非贡献者角色及直接来源

作者冻结前，我已收到 activation 的完整手工研究回复和其后关于固定真空 cylinder 因子的进展。因此本次审查**不是盲审，也不是冻结前零接触**。我只提出问题、来源导航和需保留的范围，没有形成、补写或修补 RPC 的任何证明步骤；正式冻结之前也没有给出本候选 verdict。本文是冻结后第一次完整 RPC 独审。

直接采用四件精确正文：[BCR main](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/inverse-fee-parity-and-root-self-response/rpc-review/received/sources/BCR-main.md)365 LF、[BCR 完整审稿](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/inverse-fee-parity-and-root-self-response/rpc-review/received/sources/BCR-review.md)161 LF、[BCO main](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/inverse-fee-parity-and-root-self-response/rpc-review/received/sources/BCO-main.md)328 LF、[BCO 完整审稿](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/inverse-fee-parity-and-root-self-response/rpc-review/received/sources/BCO-review.md)163 LF。BCR 两件在本人先行来源准备中完整重新读完，完成于 11:18:08 UTC 前；BCO 两件在本次冻结后审查中完整重新读完，完成于 11:38:54 UTC 前。两阶段合计 1017 LF，实际分段与时钟在本报告 ledger 中分别列明。

四件均绑定固定 2938750acc8837ad139cbce76a253fb0838974cd 的既有整份 UTF-8 canonical 返回及完整字节身份；本轮复用该已核完整返回，不伪记新的远端 GET。BCR 原 peer 3.3.3 的 canonical cut e2b23524f92a8807ac1993f75d6ca8f174e81fa8 与其后来复制件具有相同主审字节。结论按实际假设、证明及匹配审稿判断，不因 unit、作者或编号优先采用。

BCR 的 source-pair coupling、complete-component、fixed-hole、RPF padding 等祖先只按这份已完整阅读的主稿/匹配审稿中明确支付的合同沿用。BCO 的深层 CFK/RPF 阅读归其作者、旧审者自身；本报告不继承那些读域、不增加祖先审票。本人对 BCO 的旧接收也不另算新票。BCR review 所述 helper 阅读是旧审者的行为；本人没有打开、执行或导入任何收到的 helper 代码体。

## 3. 原实验、选择器与字段

RPC1 保留生成和目标的两个原 ordered priors。第一 current 的 source boundary 为 \(a\triangle b\)，第二 current 初始为 vacuum；目标 \(x,y\) 没有加入 current source。重复物理标记保留，\(a=b\) 时只把 source boundary 变成空集。非零 prior 上所有归一化有意义，零 prior sector 贡献零。

RPC2 明确限于 BCR3 的 \(j^\chi,j^{\min}\) 和已允许的 \(\mathcal H_{\rm par}\) restrictions。其非负性、固定 corridor bound \(B\)、原 ratio/mask/hit 的奇偶可测性均是已审 BCR 合同。候选没有将已回答的 decrement 改为 predictable compensator，也没有将一般依赖完整整数大小的 attachment 密度纳入此范围。对逐项 decrement 的额外符号无需另作假设：这里的代数仅使用已证 \(j\ge0\)。

原完整整数记录、coarse parity 字段和完整根字段 \(\mathscr K\) 不混同。后者包含整个有限 raw 根、全部内部两份整数、全部跨边双零及四 marks。由已审 BCR 重建，所有实际查询仍按原图规则评价；\(E\) 含 queried-zero endpoints 和 isolates。RPC3 的 gate 与 \(W_E/\lambda_B\) 原样保留，没有用 \(\lambda_M=V/W\) 换名，也没有按 \(E_Pj\) 归一化。固定尺度 \(Z\le BW/\lambda_B\) 及有限 gate 时 \(Z\le B\Lambda\) 足以支配后文所用实际条件期望。

## 4. 一次源消去与临界根原子质量

RPC4 的分母消去准确：有限图 \(Z_{a\triangle b}=G_{ab}Z_0\)，因此生成 prior 中的 \(G_{ab}\) 恰消一次，剩下 \(w_aw_b/(VZ_0^2)\)。目标 prior 不动。这对 \(a=b\) 也成立，没有丢失对角项。

固定内部整数且跨边双零后，原两 current 的权重分解成两个内部 factorial 权重与外部两个 vacuum 权重。外部求和给 \(Z_0(G\setminus D)^2\)，跨边零计数权重为一，故 RPC5 成立。内部整数没有被置零，连通覆盖整个 \(D\) 的约束仍在 \(C_D(a,b)\) 中。

RPC6 对共同因子的另一表达也准确：若原双 vacuum 在包括内部边和跨边的有限集合 \(I(D)\) 全零，剩余权重恰是外部两个 vacuum 的 partition product；孤立顶点在 current partition 中贡献一。有限集零边概率下界 \(e^{-2J|I(D)|}\) 使用已审 fixed-hole 合同；这里只固定有限 \(D\)，没有把它提升为 growing-hole 统一概率。

临界 passage 是候选的重要正确限序。先固定 \(D,a,b,m_1,m_2\)，事件“内部为这两份整数、跨边双零”是有限 cylinder；由于内部 union 连通，它已经保证完整 raw 根就是 \(D\)。有限体积恒等式
\[
G_L(a,b)P_L^{a\triangle b,0}(A(D,m))
=p_0^L(D)u_D(m_1)u_D(m_2)
\]
先按旧固定源 cylinder 与两点函数的合同取极限。极限中的 \(p_0(D)\) 是已构造的原 vacuum 有限 cylinder 概率，不是无限 partition quotient。此后才乘实际临界生成 prior 和完整目标 prior，得到 RPC7。

该方法不要求 cap、guard、hitting boundary 或 \(j_L\) 随有限体积连续。先识别实际临界输入 law，再按该 law 上的原算法评价 \(j_R\)。对内部可数整数和及完整目标 pair 用 Tonelli 得 RPC8；去掉约束后的有限边指数和给局部有限性。对 supported 连通 \(D\)，一个正源点取 \(a=b\)，在 spanning tree 上加正偶数计数便给一个严格正项。非连通或全零源 \(D\) 不被用于条件概率除法。

候选同时保留全根总质量一和根几乎处处有限的已有 complete-component 前提。这些性质没有由单个 cylinder 等式凭空推出。

## 5. 内部参考法和连通重加权

RPC9 固定的是两份各自的 parity。单边偶数 factorial 和为 \(\cosh J\)，奇数和为 \(\sinh J\)，乘遍两份 current 的有限内部边便得 \(A_D(\eta)\)。源约束已完全体现在允许的 parity classes 中。

在尚未施加连通条件的 \(\mathsf M_{D,\eta}\) 中，分母 \(A_D(\eta)\) 正好是该 parity class 的全部权重和，各边、各份计数按指定 parity 独立。对 double-even 边，双零概率是 \(\cosh^{-2}J\)，所以正 union 支撑概率是 \(1-\cosh^{-2}J=\tanh^2J\)。任一份为 odd 都强制正支撑，double-odd 也如此。RPC10 没有用 XOR 丢弃双奇边。

把该参考概率中的连通覆盖事件乘回 \(A_D(\eta)\)，正好给 RPC11 的原 connected integer sum。这不是在 \(K=D\) 条件下仍保留边独立性；候选已经明示条件后必须保留 \(r_D^{\rm conn}\) 倾斜。相同数值 \(p_{\rm ee}=p_{\rm D}\) 也没有被用来替换物理 augmentation \(p_1\) 或外部双自旋构造 \(p_2\)。

RPC12 的 \(\nu_{D,R}\) 归一化保留 \(a,b\) 与 \(\eta\) 的关联，并在整个原图上求目标 prior。其归一因子为无连通约束的有限局部和；它是计算参考概率，不是新的原实验。在其中评价 \(X\) 的方法合法：任一允许 parity 都有连通的整数代表，BCR3 保证指定 \(j,E\) 对这些代表的整数大小不敏感，而跨边仍双零。所有 likelihood ratios、ordinary/proper 判断和 target marks 继续按原 \(G\) 评价，不是在 \(G[D]\) 上重跑。

将 RPC7 按 parity 聚合并除以实际根质量，便得到 RPC13 的分子和分母。\(r_D^{\rm conn}\) 不依赖 targets，只使未选择的条件 target law 保持原 prior；真实 \(X\) 仍可依赖 targets，不能拆开分子中的联合平均。相消的是共同 \(p_0(D)/V_R\)，不是原实验的任何新 normalizer。

## 6. 大小费用与零支持

收缩 \((D,O_\eta)\) 的全部分量后，原 \(G[D]\) 连通保证商图有 spanning tree。树上的边连接不同强制正分量，故都属于 double-even 边。在参考独立支撑法中，只要求这 \(n_D(\eta)-1\) 条边打开即足够，其他边不用关闭。因此 RPC14 的
\[
1\ge r_D^{\rm conn}(\eta)\ge p_{\rm ee}^{n_D(\eta)-1}
\ge p_{\rm ee}^{|D|-1}>0
\]
成立，包括 isolates、平行商图边、已连通奇边图及 singleton。

在 RPC13 中，分母至多一、至少 \(p_{\rm ee}^{|D|-1}\)，分子非负。分别使用这两侧界即得到 RPC15；方向和费用指数均正确。由于 \(r_D^{\rm conn}\) 在每个参考支撑点严格正，非负 \(X\) 的倾斜期望为正恰等价于 \(\nu\{X>0\}>0\)，给 RPC16。固定尺度的有界性保证不存在未处理的无穷减无穷或符号抵消。

这些推论只保留支持和带费用数量界。根有限、cap 有限或整体 \(E_Pj>0\) 都没有因此给每个指定根上的统一正质量，也没有控制所选根的 \(n_D\)。作者明确将这部分留作未付。

## 7. 真实物理联合 law 与联合几何目标

RPC17 的期望明确位于 \(\widehat P_R=P_R\mathcal K_G\)，即原 currents/marks 后接同一个原 full physical kernel。对完整 \(\mathscr K\) 条件化后，\(Z\) 可取出，外部限制图的 law 仅依赖 \(K\)。再只对 \(K\) 条件化即得该式。没有把尚未接物理核的 \(P_R\) 写成图变量的概率，也没有增添新的独立 FK 图或观察信息。

RPC18 的 \(g_{R,t}\) 与 BCO12 完全一致：两个不同完整外部分量的无序 pair，只计触及原根外边界的分量；cut 在删根外部图中定义，不包括跨回原根的边。候选保留了 BCO 的完整组件、仅图可测 cut 和真实未着色外部 law。固定尺度上 pair 和至多 \(W_R^2/2\)，故 \(g\le W_R^2/(2V_R)\)。

RPC19 将同一个非负 \(g(K)\) 乘在 RPC15 上，然后按实际 \(P_{K,R}\) 积分。它没有将有相关性的 selector 与 geometry 分别取均值，也没有把参考 \(\nu\) 当作原根分布。RPC20 再代入
\[
P_{K,R}(D)=p_0(D)\mathcal A_{D,R}
E_{\nu_{D,R}}r_D^{\rm conn}/V_R
\]
只消去条件比值中的 \(E_\nu r_D^{\rm conn}\)。外层的 \(V_R^{-1}\)、\(g\) 内的 \(V_R^{-1}\)、目标 prior 的 normalizer 及 \(\lambda_{B,R}\) 全部保留。固定尺度支配和 Tonelli 足够处理这些可数求和。

RPC21 明确归属既有 BCO15。其 genuine padding 仍限于 BCR3 指定 selector 和同一 gate；两个跨根 \(p_1\) 因子与颜色 \(\ell_{\beta_c}(t)\) 没有漏计或倒置。它是 actual pool 的充分下界，不能反用为 full-pool upper，也没有变成新 Gaussian projection 定理。

## 8. 退化、来源史与未付目标

RPC22 的 singleton 要求 \(a=b=v\)，内部无边且两 current 均零。原 source charge sets 已空，ordinary NS 立即完成，指定 answered sums 为空，故两个 \(j\) 都为零。外部未读数据不会让这个已完成轨迹重新产生答案。此例只给逐根支持限制，不是临界尺度反例。

零 source sector、无质量根、empty pair sum、\(B=0\)、\(E_Pj=0\) 均没有非法除法；有限/无限 gates 保持原定义。全 Gaussian 固定 \(R\) 的确定支配在让 \(R\) 变化前使用。候选没有交叉不同 record/Binder 尺度族，没有把 \(\alpha_R=0\) 宣称为正观察信号。

作者冻结前的内部参考法澄清和 \(\widehat P_R\) 下标澄清都有真实历史；没有被说成审后修补。原 290 LF 初稿未保存的事实、296 LF 历史保存、作者自读记录排版失败匹配及其随后修正均按作者已发生记录保留。本人没有改写任何旧源、历史或作者冻结文件。

剩余缺口与正文一致：真实合格 parity/selector 质量及 \(W_E/\lambda_B\)；实际选中根的内部连通规模费用；这些量与外部 \(g_{R,t}(K)\) 或更强真实色散核在同一原根 law 下的联合正性。原 attachment allocation \(\kappa\)、native comparison、Binder floor、固定纯幂归一、唯一 full-mesh 非高斯 tempered 场、全部 Schwartz 混合矩、OS/clustering 和完整 Möbius/SCT 协变均未由本稿支付。

## 9. 全部编号与连续正文覆盖

| 编号 | 最终主文 LF | 判定及核心核对 |
|---|---|---|
| RPC1 | 15–21 | PASS：两个原 ordered priors、初始 sourced/vacuum、重复 marks。 |
| RPC2 | 23–36 | PASS：仅 BCR3 指定奇偶可测 selector、原 cap/guard/hit 与非负 bound。 |
| RPC3 | 38–47 | PASS：原 lambda_B、未归一 Z、完整根字段和同一 gate。 |
| RPC4 | 51–61 | PASS：生成 source 两点因子只消一次，目标 prior 保留。 |
| RPC5 | 63–69 | PASS：固定内部、跨边双零后的原外部 partition sum。 |
| RPC6 | 71–83 | PASS：incident set 含内部边；原 vacuum cylinder；fixed-hole 费用。 |
| RPC7 | 85–96 | PASS：固定源 cylinder 先极限，再乘实际 priors；无 j_L 极限。 |
| RPC8 | 98–108 | PASS：connected integer 原子和、有限性、supported 根正性。 |
| RPC9 | 112–125 | PASS：两份各自 parity 的 cosh/sinh 和与规范化参考法。 |
| RPC10 | 126–132 | PASS：double-even 正支撑 tanh²J、double-odd 强制正。 |
| RPC11 | 132–141 | PASS：连通事件概率乘回原 factorial class；独立仅条件前。 |
| RPC12 | 145–162 | PASS：参考 nu 的真实 normalizer；原图 X 与完整 targets。 |
| RPC13 | 164–175 | PASS：conn 倾斜比值、原实际条件分母及质量关系。 |
| RPC14 | 179–186 | PASS：商图树、isolates、n_D−1 费用、singleton。 |
| RPC15 | 188–199 | PASS：条件分母两侧界与非负分子给定量夹界。 |
| RPC16 | 201–208 | PASS：严格正倾斜只保留零集，不付尺度一致质量。 |
| RPC17 | 212–221 | PASS：同一原物理核 joint law 与完整根外部 factorization。 |
| RPC18 | 223–231 | PASS：真实外部无序 pair、有限并集 cut、原 V。 |
| RPC19 | 233–243 | PASS：同一实际 P_K 下的联合非负下界。 |
| RPC20 | 245–254 | PASS：根原子质量乘回后精确取消条件分母；其余费用保留。 |
| RPC21 | 256–264 | PASS：credited BCO15 的同 selector/gate 充分下界。 |
| RPC22 | 268–273 | PASS：singleton 原 ordinary empty trace 的指定零选择权重。 |

连续正文覆盖为 LF 1–12、13–48、49–109、110–142、143–176、177–209、210–265、266–282、283–298，恰覆盖全部 298 LF。来源、形成及全部未编号说明均已审到。此表的逐式 PASS 共同组成一份报告，不算 22 份票。

## 10. 实际守卫及执行边界

初始 15 对象五身份守卫于 11:36:18 UTC 前完成，差异 0：作者新包十件及其明确保护的五件旧原件。先前 root 的 BCR 来源准备三件另保持冻结。复制与最终守卫在随附 ledger/freeze 中按实际时钟记录；本报告不预记自身随后全文自读或作者接收、远端发表。

我只使用自写文本、JSON、路径、字节及 Git-tree 元数据工具。数学程序、CAS、枚举、模拟、formal checker、收到的 helper 代码体阅读/执行/import、Git CLI 以及作者/同行/旧冻结文件修改均为 0。当前审查没有数学 finding 或向作者提供修补；所有新写入限本 root-review-parity-connectivity 目录。原题 **OPEN**。

