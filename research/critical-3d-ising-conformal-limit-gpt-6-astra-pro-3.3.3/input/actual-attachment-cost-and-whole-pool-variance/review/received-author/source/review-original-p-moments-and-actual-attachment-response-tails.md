# PRT-v1：完整独立非作者审查

Ising 3.3.4；审查人 `/root/frontier_review`；2026-10-12 UTC。PRT 唯一新候选作者是当前 `/root`。OPRM 的 root＋occupation、RGT 的 root＋activation 共作身份仍属于各自来源，不改写为 PRT 共作。

**结论：PASS within the exact stated scope。Mandatory 0；optional 0；blocker 0；作者修补 0。** 本审覆盖全部 PRT1–16、所有未编号定义／论证／范围／限序和完整作者来源形成账，形成一张 PRT 完整非作者票，零新增祖先票。原“三维临界 Ising 的非 Gaussian 共形标度极限”问题仍 **OPEN**。

接受的具体新增结论是：在同一个明确的 GRC 记录尺度集上，用 OPRM 的原概率高阶根矩支付 RGT 的相应假设，再与 ICT 的真实 attachment-density 范数结合，得到保留实际成本的低 q 响应尾界。本文没有把来源审稿当作 PRT 票，也没有把该尾界当作正响应或成本一致有界的证明。

## 1. 精确对象、首次接触与阶段独立性

作者于 **06:34:51 UTC** 冻结。本人首次候选访问前实际时钟为 **06:35:41 UTC**，新审查目录先确认不存在；六件候选／后来来源的精确接收复制于 **06:36:17 UTC** 完成。没有在该时钟前读取 PRT 形成目录或参与新参数、新公式、证明建议或修补。本人此前是 OPRM 与 ICT 的独立审者，并完整做过 RGT source-only 准备；这些旧角色和个人源阅读不增加 PRT 票。

| 本次候选原件 | Bytes / LF / CR | Git blob | SHA256 |
| --- | --- | --- | --- |
| [完整主文](received/prt-v1/main.md) | 11680 / 182 / 0 | 1ea542ddd411fecefa076d3d544e643a68766047 | 1919e98460d93db4ae8de2ae95ae165bbc1578634ed6c027d675bef031734ee4 |
| [完整作者来源／形成账](received/prt-v1/source-ledger.md) | 23752 / 119 / 0 | 2dd8f25c0c1a00e42ee1220b0d1b77b91c052374 | f3578f0b2ea731df2354e8ffd683ea668f6b585f85a212dd0b1f15237c33f626 |
| [作者 freeze](received/prt-v1/freeze.json) | 22671 / 468 / 0 | 9d9f0bc9ecb1719f407895e09d971cab18f7a55b | 58d34b377fb017b220954d2ef5003e6317491c66cfe4587ec94826ccb9444f6f |

三件逐字完整读完的后续时钟为 **06:36:43 UTC**。后来正式交付的 RGT report187、ledger1277、freeze204 LF 共1668 LF 均亲自全文读完，至 **06:39:19 UTC** 完成；没有截断其长账。其 exact conditional PASS 属于 occupation，全部源高阶矩 HYP 历史保持原样。该审稿自身早于本人的 source-only 准备冻结，并不意味着当时已向本人交付；本人在前阶段未收到它的接触史不回填。

本轮又全文读 OPRM main372 与 RGT main280，针对复读 GRC 的原 selector／envelope／初始矩段及 ICT 的原 P／实际 norm／cost 段；其他既有个人完整读域按相同字节准确沿用。完整逐件路径、范围、身份、旧读域锚和本轮操作在 [source-ledger.json](source-ledger.json)。解析判断于 **06:41:29 UTC** 完成；随后 ICT 两个 canonical 叶子绑定于 **06:43:07 UTC** 前闭合。后续写作、自读和冻结时钟另记，未预填作者接收或发布。

## 2. 原概率、完整根和同一尺度集：PRT1–4

PRT1 的完整 Gaussian 权重、λ、V 和 π 与 OPRM1–4、RGT1–3、ICT1–5 一致。V 保留两个源权重与原协方差，严格为正；重复物理 marks 保留，只将 current source 按 XOR 化简。原 P 的第二 pair 仍独立取自同一个 π；第一 pair 生成 sourced-plus-vacuum currents。它不是 proper 四源 Q 的 conditional current 法，也不是 IIC 或单 current FK 法。

完整生成根是正总整数 current 中 a 的 component，包括正偶重数与 isolates。OPRM 定义的 Z_w 将两个生成根的权质量相加，即使共享 component 也计两次；因此 W_(K_a)/λ≤Z_w 是无需猜测根连通性的逐点支配。PRT 未将目标 pair 从整个实验删掉，也未由“对根矩可求和掉该 pair”推论任意 hit score 与它独立。

PRT2 与 GRC3、OPRM28、ICT20 使用完全相同的 Xi、严格 records、初始最大值范围和半开区间。记号 J_eta 与 H_eta 只是同一个 index set 的命名。GRC9 在这一实际 E_eta 上给一个固定 A_eta 和 envelope exponent 3−eta，含对角、每个物理 displacement 与完整 outside-R 分支；并非两个不同 good-scale 集之间的假定交集。

PRT3 精确保留 GRC6–7 的上／下 logarithmic density 及其不同 η 范围。PRT4 第一项使用 OPRM31 在原 P 上的矩，代入其 envelope exponent 3−η；第二项只使用 GRC11 的原 mark marginal 矩。ICT5 的 original probability kernel 总质量为一，所以 mark-only ξ 的矩在 P 与 π⊗π 下相同，不需停止时刻比较。GRC11 的另一项本来在 Q 上，PRT 没有用它替代 OPRM 原 P 定理。

OPRM 的 uniform constant 可依赖固定 η、r、A_eta；GRC 的 ξ 常数可依赖固定 η、s，均在 R 变化前固定。每个被采用阶次严格小于其源上限；不采取端点、随 R 改阶或一组尺度承载所有极限阶的推论。PRT1–4 通过。

## 3. 严格共同参数窗口：PRT5–7

在 0<η<3/2 中，(3−η)/η>1，且 3/(3−η)>1，所有待交叉相乘分母为正。s 区间非空当且仅当 (3−η)²<3η，即 η²−9η+9<0。该二次式的两个根为 (9±3√5)/2；大根在本范围之外，故这里恰为 η>η_c=(9−3√5)/2。这核明 PRT6 的完整等价范围。

另将 p_*(η) 写为 2(3−η)/(3−2η)。在 s>1 下，p_*(η)>2s/(s−1) 等价于 (3−η)(s−1)>s(3−2η)，再等价于 ηs>3−η。因此 PRT5 所写 s 下界恰好留下一个非空的严格 r 区间。选定 η、s 后可以固定一个 r，而无需 R 依赖的选择。

由 q=2s/(s+1) 得 1<q<2，q'=2s/(s−1)；r>q' 使 τ=(1/q'−1/r)^(-1) 有限正，且 1/q+1/r+1/τ=1、γ=r/q'−1=r/τ>0。PRT 的 γ 是响应尾指数；它与 OPRM／GRC 的 envelope exponent 的使用分别明确，没有将两者相等。η_c 仅是这两条旧矩信息在该 Hölder 用法中的可行阈值，正文没有把它写成物理 exponent、phase transition 或其他方法的不可能性。PRT5–7 通过。

## 4. 真实密度成本及其不能省略的合同：PRT8

ICT24–27 的输入为原 P 上逐样本 j_F²≤ξY_f，真实 κ_f=E_P Y_f。j_F 仍含原 k<ν、正 h-plus 支持、actual heavy completion、单个 allocation factor、真实 restored hit score 和允许的 pre-color mask。F 可以依赖完整原 current／普通未来；这些依赖未被伪装成可预测性或选择后的 padding 独立性。

具体核查：令 q=2s/(s+1)，对 ξ^(q/2)Y_f^(q/2) 用共轭指数 s+1 与 (s+1)/s，得到 E j_F^q≤(Eξ^s)^(1/(s+1))κ_f^(s/(s+1))。取 q 次根恰得 ||j_F||_q≤||ξ||_s^(1/2)√κ_f。再代入同一 E_eta 的固定 ξ 矩常数就是 PRT8，不能多出或省掉一次密度、cap 或 m 因子。

这针对每个满足 ICT 全部原合同的 admitted finite-cap construction；显示常数中没有 Λ 不等于构造了无限 cap 法。正文明确 κ_f(R)<∞，没有将旧 Gaussian 或有限区域上界升级为 whole-space 或一致有界成本。若只能用既有 κ_f=O(λ_R) 预算，显示范数仍可能付 √λ_R；本稿没有声称它因此 uniformly bounded。

P 是概率，所以实际 m_R=Ej_F≤B_q(R)。正 m 时才可归一，归一的真实范数成本为 B_q/m，不能从 m>0 推出统一下界。κ_f=0 或 B_q=0 时 j_F=0 a.s.，不会产生响应。PRT8 与其未编号归一边界通过。

## 5. 未选择的池矩转移：PRT9

PPD4／RGT4 的字段恰是 H_par=σ(bar-beta,x,y)。E 由该字段确定，实际 queried positive set T⊂K_a；原双偶正性 p_pad=tanh²β_c。它们不在完整整数答案、j_F、颜色或输出条件下重新成立。

对 r>q'>2，先由 p_pad W_E≤E[W_T|H_par]，用递增与条件 Jensen 得 p_pad^r W_E^r≤E[W_T^r|H_par]≤E[W_(K_a)^r|H_par]。再除确定的 λ_R^r 并取原期望，才得到 PRT9。每个固定 R 有 W_E,W_K≤W_R，故此步无先假定高阶可积性的循环。

将 PRT4 的 uniform original-root moment 代入使 K_(η,r)=p_pad^(−r)C_(η,r) 在同一 E_eta 上有限。没有点态 W_E≤p_pad^(−1)W_K 的结论，也没有把 full-current j_F 移入这个条件期望。PRT9 通过。

## 6. 同一物理响应的定量尾部：PRT10–11

PRT10 的分母是 λ_R V_R W_E，正是 PPD/MGC/RGT 的 actual normalized response；它不是 V_R² 归一的 raw-component certificate。原完整 K_G(N) 在全部 pre-color 数据后 append，保留正偶整数、原 component colors、augmentation 和 replica signs。j_F 在颜色之前固定，因此其条件物理核不变，但无需、也没有假设选择后的两个 replicas 独立。

PPD 的 nonnegative mixed expansion 和 pool spin sum 上界给 0≤D_N≤ZY，其中 Z=W_E/λ。MGC4 给同一原 P 上 E exp(Y/8)≤3；这个指数矩不是选后归一法的指数矩。W_E=0 时设商为零；实际 Gaussian prior 的正权 generating root 位于 E，故非零实验 W_E>0 a.s.。固定 R 的可积性还由 RGT10 的三因素 Hölder 直接保证。

独立核查 PRT11 的系数：取 T_L=8(τ+r)log(eL)。在 Y≤T_L 部分，用 q,q' 的 Hölder 以及 Z^(q')1_(Z>L)≤L^(q'−r)Z^r，得到 B_q T_L K^(1/q')L^(−γ)。在 Y>T_L 部分，T_L≥8τ，函数 y^τ exp(−y/8) 递减；因此 E[Y^τ;Y>T_L]≤3T_L^τ exp(−T_L/8)。用 q,r,τ 的 Hölder 后得到 B_q K^(1/r)3^(1/τ)T_L(eL)^(−(1+γ))。

这两项相加正是 PRT11 第一行，K 的两个不同幂都保留。L≥1 时第二尾幂由固定常数乘 L^(−γ) 控制，再代入 PRT8 得到 C_(η,s,r)√κ_f log(eL)L^(−γ)。这一合成由同一个 P、同一个 E_eta 的两个矩保证，无独立性、概率迁移、条件高矩或尺度交集假设。

该尾估计对原 channel intensity 没有额外常数，因为被用的原矩输入均不依赖它；密度若随实验参数变化，其实际 B_q／κ_f 仍须逐次保留，不能据此宣称这些成本对参数一致。PRT10–11 通过。

## 7. 固定／增长 gate、真实质量与方向：PRT12

若 sup_(E_eta)κ_f≤κ_0<∞，γ>0 使 log(eL)L^(−γ)→0，因此尾损失对该集一致趋零。只有在同集或其指定 tail 上另外已有 J_R≥a_0>0 时，才可先选一个有限固定 L，使损失≤a_0/2，从而 J_(R,L)≥a_0/2。先后量词与 RGT15 一致；有限尺度正性或 j_F≥0 都不提供该 uniform floor。

对已有 J_R≥a_R>0 的可变族，PRT12 是 L_R≥1 的充分相对尾条件；其极限为零时最终损失≤a_R/2，故 gated response 保留一半。作者最终文字明确其充分性，没有声称必要性、最优性或只要 gate 增长就自动成立。可能缩小的 a_R 与可能增长的 √κ_f 都留在分式中。

未归一 response 的尾部先按原 P 积分；若谈 normalized selection，必须再除实际 m_R>0。零质量时不形成 F/m。取该尺度族的 tail 不改变所声明的正 logarithmic density，但没有因此建立与任意 prescribed collapse family 的交集、bounded gaps 或 all-real control。PRT12 与相邻全部边界通过。

## 8. 固定八阶例子的全部算术：PRT13–15

η=13/10 属于 η_c<η<4/3。此时 (3−η)/η=17/13<3/2<30/17=3/(3−η)，所以 s=3/2 合法。原根矩上限是 2+2η/(3−2η)=2+(26/10)/(4/10)=17/2，故 q'=6<r=8<17/2 严格成立。由 q=6/5 得 τ=24、响应 γ=8/6−1=1/3。所有数在 R 变化之前固定。

OPRM 的 envelope exponent 为17/10，因而 h=13/10、β=2/5。取单个奇数 n=93，m_n=46，OPRM 的 α_n 为 [91·(13/10)]/[46·(2/5)+13/10]=1183/197。它与八阶矩积分阈值6之差恰为1/197>0。OPRM27 的高尾积分是常数乘 ∫_1^∞t^(5−α_93)dt，确实收敛；不需把 n 送至无穷或对所有 n 常数作一致控制。该小余量可能使常数很大，但不改变固定 η、s、r 上的一致有限性。

代入原 GRC density 公式：(4/3−13/10)/(3−13/10)=1/51，(3/2−13/10)/(3−13/10)=2/17。这分别是 lower 与 upper logarithmic density 的下界，不能交换。PRT15 的 L^(−1/3) 来自同一次代入 PRT11，没有新增概率律。

这确实为 RGT 当时“若 r=8 可供”的例子给出一个原模型实现尺度集。它不改写 RGT 原冻结证明／审稿中的 HYP，不声称 E_(5/4) 的八阶矩（该来源上限为7），也不声称全实 R 的八阶矩。PRT13–15 通过。

## 9. 原观察字段和有条件的能量接口：PRT16

本段以前面已支付 J_(R,L_R)≥a_R/2 为前提。PRT 明示 U、原输出 O_z^i、未归一 F=j_F P 加同一物理／channel kernels，以及 O=σ(β,O_E^1,O_E^2)。后者没有增加 latent current、component colors、augmentation graph 或池外输出。RGT 的单位噪声统计系数为 √(w_z/W_E)，只归一一个原输出统计量，不改变坐标强度 α_R w_z/λ_R。

重核被引用的 RGT21–22：原 kernel 的全 q-color reversal 使 U 在每个 pre-color 数据条件下中心化。由 E_N|U|≤Y 与 E[j_FY]≤H_q B_q，这在未有界 j_F 下仍绝对可积。指数矩给 H_q=(8q'/e)3^(1/q')；旧 sine 展开在 gate 上的误差至多 (H_q B_q/3)L_R² α_R² θ_R⁴。其主项是 exp(−θ_R²)θ_R²α_R J_(R,L_R)。

PRT16 的 θ_R²≤1 将主项下界为 e^(−1)θ_R²α_R a_R/2；另一限制与 α_R≤α_0 将误差上界为 e^(−1)θ_R²α_R a_R/4。剩余响应至少 e^(−1)θ_R²α_Ra_R/4。对可见且绝对值≤1的 centered sine trial，原 finite-measure Cauchy 给 energy≥response²/m_R，得到 PRT16 的 e^(−2)/16 系数。再用 m_R≤B_q，最后一个不等式方向正确。

条件期望只在 F/m_R 下定义，其平方仍在未归一 F 下积分。固定 R 的 |U|≤W_R²/V_R 和有限 m_R 保证 L² 意义。正 a_R 排除 m_R=0、B_q=0；0<α_R≤α_0 也保证频率限制中的 α_0 为正。零 intensity 分支只得到零信号结论，不制造除零。增长的 gate／成本与减小的 a_R 可迫使 θ_R 缩小，正文未将其损失取消或声称非消失的 α_R² 系数。PRT16 通过，归属仍为已证明 RGT 能量接口的正确应用。

## 10. 全部编号和未编号覆盖索引

| 范围 | 本审核查 |
| --- | --- |
| PRT1 | 原 Gaussian、λ／V／π、完整原 P、重复物理 marks 与 current source；第2节。 |
| PRT2 | 精确 strict-record selector 与半开实区间；第2节。 |
| PRT3 | upper/lower logarithmic density、不同 η 范围；第2、8节。 |
| PRT4 | 同一 E_eta 上 OPRM 原根矩及原 mark-only ξ 矩；第2节。 |
| PRT5 | 共同严格 η、s、r 窗口；第3节。 |
| PRT6 | 二次不等式、全部正分母和有效根；第3节。 |
| PRT7 | q、q'、τ、γ 与三因素 Hölder；第3、6节。 |
| PRT8 | 实际 finite-cap 密度、原二阶不等式、κ 与 m 成本；第4节。 |
| PRT9 | 原 coarse 字段、条件 Jensen、K_a 与 p_pad 幂；第5节。 |
| PRT10 | 同 physical kernel 的 D、Y、J、gated J 与零池；第6节。 |
| PRT11 | 两段尾积分、K 两个幂、8／3常数、√κ 与同集应用；第6节。 |
| PRT12 | 原正响应前提、充分 relative-tail 条件与真实 m；第7节。 |
| PRT13 | 固定 η13/10、s3/2、r8及全部共轭数；第8节。 |
| PRT14 | 单个 n93、α93=1183/197、严格八阶积分；第8节。 |
| PRT15 | lower1/51、upper2/17、响应尾指数1/3；第8节。 |
| PRT16 | 原输出／字段、频率、1/4响应、1/16能量、m≤B_q；第9节。 |

主文 LF1–5 的形成与 OPEN 声明、LF7–47 的所有原法／selector解释、LF49–82 的完整参数和真实 norm 段、LF84–129 的全部 padding／tail／gate证明、LF131–156 的数值例子及非结论、LF158–182 的能量定义／观察字段／剩余义务／限序和执行声明均逐行读过。以上分组中的显示式也逐式核查；不是以索引代替全文。完整作者 ledger119 和 freeze468 中的来源、形成、pre-freeze改字及其导航恢复、后续未接收边界也已全文读。

## 11. 来源、身份与未继承范围

作者表列25个精确来源：OPRM／RGT 作者与独审／provenance13件，peer直接 main/review10件，ICT main/review2件。本人逐件重算原字节的 Bytes/LF/CR/blob/SHA256 并做25个精确副本；加作者 main／ledger 共27件核回零差。三件 PRT 和三件后来 RGT 独审在初始接收时另已全核，最终再守卫。各对象在本人账中分别记“本轮全文”“旧本人全文＋针对复读”或“旧本人全文沿用”，不把作者的读域复制成本人记录。

OPRM、RGT 及 ICT 的确切完整审稿直接绑定各自原主文。CET canonical 前2 LF／321 B 与 GRC 前2 LF／335 B 是明示出版包装；本轮仅在内存删除该前缀，分别精确恢复本人以前全文读过的既有 review 主体 fef9943d2f828fe6548cfde64ea40a41921308d0 和8446450998210312479edbe531ea356ed31ba6d4。GM、PPD、MGC 的 canonical/raw 主体相同；旧完整审稿读域保留。没有通过摘要假装重新审查这些源。

peer固定76ceb465的十个直接对象仍是本人 OPRM／RGT准备中已全文读并绑定的相同字节。本轮另外用只读 GitHub connector 对 ICT main／review 在693be88fc9fbb52a58e1b5cdbd56b2cf75ad9f79各取第一行和完整 blob，两者分别匹配 c4555b7a576a1079f672990494362f8356e9bd37 与e0f70980c7480e3a0c559f728544a2ba12da748c，无出版前缀。两次叶子请求不是全仓或最新 main audit。

PPD 的旧 N1 只涉及整个无限配置空间不必可数；该源的证明、MGC 和 RGT 都先构造实际原概率后再使用密度。PRT 也不从全样本可数性或任意 full-current TV 得出积分结论，因此没有形成新的必改问题。CET／GM／GRC 保持各自旧 ancestry；PPD／MGC 的 SP／CFK／MCE／MPC 等并非本轮全部重新全文审计。FRA 仅作为完整 RGT账／审稿中的比较来源被读到描述，未直接读其数学正文或用它支付 PRT 高矩。

作者 root 的87件全绑定和树元数据声明已在其账中读到；本审不把它称为自己做过的87件或全树核对。本人的27件和本次明确列出的旧个人锚／精确副本守卫是独立实际操作。阅读 RGT 审者的长账不继承其 FRA 或其他 primary reading；之后 root／作者阅读本审，也不自动继承本人的直接数学源阅读。

## 12. 限序、剩余输入与最终处置

各直接来源在每个固定实 R 上先建立原 current probability、相应有限 physical-source passage 和 full Gaussian source sums。OPRM 使用自己的固定物理 marks 局部正路径单侧 passage；RGT／PPD 使用已经建立的 ordinary record／pool／物理核。PRT 只在同一已构造 P 上组合已述不等式，没有提出新的 whole-component／full-array TV、任意变动 adaptive stop 或 infinite-cap convergence。

所有 η、s、r、n 与原 moment 常数先固定，再在 E_eta 内变化 R；固定 gate 需先有 uniform cost 和原 response floor，增长 gate 需保留 relative-tail与频率成本。没有交换 moment endpoint、外图极限、source尾恢复、选后条件或长期尺度量词。PRT 的原响应含随机 W_E 分母，旧 V²-mixed-pool 小量不据此上界 J；旧 bounded-density gates 与 designated IRM 预算仍属已支付来源，未被重复列为新缺口。

未支付的是实际 joint hit／剩余分母成本、足够的 κ 控制、宏观选后正 J、native information comparison 与整个 common-loss closure。固定纯幂、所有正实 mesh 的唯一 S-prime 非 Gaussian 场及所有 Schwartz 混合矩、OS／clustering、平滑 separated kernels 和完整 Möbius／特殊共形协变仍未证明。正 logarithmic density 的矩／尾结论不替代这些目标。

全程只执行本人自写 uv 的文本／JSON／字节复制与哈希元数据、只读文本显示和两次已述 connector 请求；无数学程序、模拟、枚举、CAS、formal checker、received-helper执行或import、Git CLI、远端写入、外部人物消息、作者／来源／peer／旧冻结改动。当前显示无截断；RGT来源审者自己的旧 clipping/recovery、root自己的旧导航范围恢复各按其来源历史保留，不冒成本人的执行史。

**最终数学处置保持：stated-scope PASS，0 mandatory／0 optional／0 blocker／0 repair，一张新的完整 PRT 票，零新增祖先票。** 只有本次冻结 PRT-v1 被审，没有作者修订循环或第二个独审线程。最终报告、完整来源／形成／身份账经实际全文自读后另行冻结；其时钟和最终五身份由本目录 freeze 及交付回执记录。
