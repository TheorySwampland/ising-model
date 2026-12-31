# PTF-v1：完整独立非贡献者审查

Ising 3.3.1。审者 `/root/peer_audit_a`；作者 `/root/peer_audit_b`；日期 2026-10-12 UTC。本审查在正式冻结对象交付后进行，是非盲、非贡献者的完整数学审查。

**判定：PASS，限于原稿明确声明的有界失败记录和条件推论。** 全文 PTF1–10、全部未编号推导、原法则、退化端点、来源归属和剩余接口均通过；必须修订、可选数学修订、阻塞、未决异议、作者修订和审者数学修补均为零。本票没有证明新的正时间费用支付，也没有给旧 HM/DC/OGM 等增加独立票。它确认 PTF 精确记录了一个仍未完成的运输步骤，并正确排除了若干已发表的直接替换。

## 1. 精确对象、完整读取和独立性

作者三件均位于 `/workspace/scratch/feb981e0eb0a/peer_audit_b/original-weighted-fee-followup/`。在打开数学正文之前，已于 18:31:58.863906 UTC 核对交付身份。作者冻结时刻为 18:20:45.303125 UTC；本人不回填或改写其当时等待独审的历史状态。

| 作者对象 | Bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| positive-time-deletion-fee-attempt.md | 13093 / 163 | 9453e3de84fd0d4b17b0a6689a583f394fcf2c97e58881703ae078ffdbc85e41 | b777ef6c7ccb8c757562201691342a2c164bc79a |
| personal-source-ledger.json | 35319 / 37 | e4fe45b7ae298163dfe1fc27f76a3339bd1b24248141c39e4f405abb98ed9702 | e4614855955aa2325708f49184f57e3f5a5ba553 |
| attempt-freeze.json | 16732 / 61 | 1945e523d024f5f7d6baedead239269ce85f6d2f66e932e3ae961df5324d6cb6 | 3c638eab619394190bd8571bcf24ca1ded498c3c |

三件均为 UTF-8、CR0、末尾 LF。本人实际全文读完 163 + 37 + 61 = 261 LF，另完整读取作者 opening-source-guard 133 LF 和 remote-source-verification 101 LF。作者 ledger 的宽行亦逐段读完。一次随后合并的主稿/primary/aux 返回被总输出预算截断，已单独完整重读主稿 1–163；另一次 ledger 复读合并返回截掉 OGM-main 条目的一小段，已单独重读 ledger 22–27。没有留下未补正文，也没有把这些截断返回当作完整读取。

本人先前是本 unit 的 RL/IC/PS/PLF/PLCE/PLCT 等平面稿以及 NB 的作者，也是若干原池能量稿和有界失败记录的审者；其中 MP 的有限范围审查属于旧历史。这些角色如实保留。本人的 CEW 候选四件仍单独冻结，未作为本审查的数学输入。本人未参与 PTF 的新构造、公式、参数、写作或冻结前修补；root 只分配本次审查范围。双方其他旧稿的交叉作者/审者身份不互相增票。没有读取任何尚未正式交付的数学稿或审稿。

本次独立新读全部 14 份直接来源，合计 3417 LF，包括六组完整主稿/完整审查及 OGM/SFA 两份实际作者接收。随后独立通过 GitHub plugin 在各自固定 ref 重新取回全部 14 个完整 UTF-8 body，重新计算 bytes/LF/CR/SHA256/Git blob，与作者原副本及本审查副本逐字相等。没有把作者八份缓存的先前接收或六份远端检查冒称为本人的新检查。精确 URL、双副本身份、实际分段和采用范围在本人的 `source-ledger.json` 与 `remote-source-verification.json`；完整来源副本在 `sources/`。

| 直接来源 | 本人本次完整读取 | 固定 ref | 精确 Git blob |
| --- | ---: | --- | --- |
| [HM main](../input/received/p71/weighted-fee-intake-intake-HM-main-e49e6d01.txt) | 386 LF | A | e49e6d0194262ef4b723a353cd68af2b90aeeeb9 |
| [HM review](../input/received/p71/weighted-fee-intake-intake-HM-review-9ff0047d.txt) | 195 LF | A | 9ff0047ddcda28bd00ab88b49361b32bbd5f84eb |
| [OGM main](../input/received/p71/weighted-fee-intake-intake-OGM-main-83b12715.txt) | 470 LF | A | 83b12715ebba64c18abbe823cb5ba09babc3a01c |
| [OGM review](../input/received/p71/weighted-fee-intake-intake-OGM-review-c93ac695.txt) | 494 LF | A | c93ac695535a7690f18f32748facfd0d11d1b71f |
| [OGM acceptance](../input/received/p71/weighted-fee-intake-intake-OGM-acceptance-a9c1c6e2.txt) | 126 LF | A | a9c1c6e22255ab6a4a83eaf793974d04d9c771c1 |
| [SFA main](../input/received/p69/CPE-SFA-main.txt) | 270 LF | A | 9a55d0a7f9c0c13547586f58da9035cadf48fa1a |
| [SFA review](../input/received/p71/weighted-fee-intake-intake-SFA-review-4729c3c9.txt) | 177 LF | A | 4729c3c9df2ae06a2673d77f4935daa593fe76dd |
| [SFA acceptance](../input/received/p71/weighted-fee-intake-intake-SFA-acceptance-e9017acc.txt) | 69 LF | A | e9017accf774b227bef2f589468a009902aa93f4 |
| [DC main](../input/received/p72/QOL-author-DC-main-bc23af8a.txt) | 153 LF | B | bc23af8ab7624d2dcd305065830ca404554a6f73 |
| [DC review](../input/received/p72/QOL-author-DC-review-d83caca8.txt) | 158 LF | B | d83caca8eb3a9ae229894259a3223bec4b36e9df |
| [LME main](../input/received/p72/PTF-author-LME-main-314addf5.txt) | 183 LF | B | 314addf5fa4be5761df6939b606375c6b25a9651 |
| [LME review](../input/received/p72/PTF-author-LME-review-322ef952.txt) | 230 LF | B | 322ef95284e80ce44819cb415ad0b2e06840fbd3 |
| [LSN main](../input/received/p72/PTF-author-LSN-main-2a0ccc83.txt) | 264 LF | B | 2a0ccc832b690130c931801ea5670828bc644f8f |
| [LSN completed v2 review](../input/received/p72/PTF-author-LSN-review-c45ea047.txt) | 242 LF | B | c45ea047c38fdbea7aeb7df611ba03beb096dea4 |

A = `70b71b85b207307ffb5df0e468de5aba52c4839e`；B = `dd3ed35a005473b28f42ae94e23318e3863e9a19`，均在 `TheorySwampland/ising-model`。这不是对审查期间不断变化的 main 作全库穷尽声明。

## 2. PTF1：原 complete-current 与 Gram 归一化

有限零场 free pair ferromagnet、完整非负源和实际率保持不变。仅 \(q_i>0\) 的坐标进入观察矩阵；没有把零率顶点从自旋模型或源中删除。PTF 独立声明完整观察空间上的 \(0<\rho\le1\)，而非错误地仅凭 \(qF\le w\) 推出无源观察块的范数受控。HM/DC 的源活动块通过正耦合连通块因子化处理无源部分；其范数至多本稿完整观察范数，故初始预算可用这个较大的 \(\rho\) 表述。这个矩阵约定不改先验、原观察或源。

以 OGM2 的规范自旋计数 \(Z_U=2^{-|U|}\sum\exp(\sum J_e\sigma_e)\) 为准，每份整数 current 权是 \(\prod J_e^{n_e}/n_e!\)。完整 sourced-plus-vacuum union 的根分量为 \(C\) 时，所有跨越其边界的两流占据均为零，内部完整连通活动留在原分子，外部两份 vacuum partition 留下 \(Z_{\Lambda\setminus C}^2\)。这正是 PTF 所采用的补图平方，没有省掉完整边界记录。端点混合仍为 \(w_xG_{xk}/F_k\)；重复端点只消去奇源集合，物理根仍保留。

零场诱导域比较给对称、逐项非负的 \(B_C\)，且其对角为 \(q_i\mathbf1_{i\in C}\)。所以 \(M_C=\operatorname{tr}B_C=q(C)\)、\(\tau_C=\sum_{ij}(B_C)_{ij}^2\)。不需要也没有使用删除差的 Loewner 正性。每个原支持 \(C,D\) 都含活动根 \(k\)，故 \(g_k(C,D)\ge q_k^2>0\)，而 \(a_{kkk}=2f_kq_k>0\)。原 \(T_0\) 正且包括全部有序观察指标和碰撞指标。

展开 \(\sum_k\|2f_kE_{Q_k}B_C\|^2\) 恰好给 \(4\sum_k f_k^2E_{Q_k\otimes Q_k}g_k(C,D)=T_0\)。因而 PTF1 是概率，且只有 Gram 加权以前的两份 \(Q_k\) 独立。没有把均值的平方换成平方的均值，没有丢根求和或换为根条件预算。无活动根时不构造 \(T_0^{-1}\Pi_0\)；这是正文明确的退化分支。

这些对象是原有限 Gram/单输出接口。NS ordinary record 的两个 generating/target priors、实际 attachment selector、未来和停时并未由此表示。正文明确不提供这种映射；本票也不把本节称为 NS 正响应支付。

## 3. PTF2：一个实际输出及未归一化 pair 质量

给定同一原自旋，\(z=ts+B_t^{\rm raw}\) 的密度是 \(\varphi_t(z)\exp(z\cdot s-t\|s\|^2/2)\)。由于 \(\|s\|^2=\sum_iq_i=:q_\Sigma\) 确定，原输出密度为 \(p_t=\varphi_t e^{-tq_\Sigma/2}\zeta_\Lambda\)，物理场是 \(h_i=\sqrt{q_i}z_i\)。补图信号的完整坐标密度是 \(p^0_{C,t}=\varphi_t e^{-t(q_\Sigma-M_C)/2}\zeta_{\Lambda\setminus C}\)。删除坐标保留噪声；补图信号先验是诱导图先验。

因此 \(R_C=e^{-tM_C/2}p^0_{C,t}/p_t\)，两份平方相乘再乘唯一的原 \(p_t\)，得到 PTF2 精确的第三逆幂。四份分母仅消去一份；\(M_C+M_D\) 对重叠顶点计两次。把它改成 union mass、把两输出独立化或换成完整先验的外部边缘，均不是这个恒等式。原稿没有这些替换。

有限自旋和为场的指数线性函数，原零场对称给 \(\zeta_\Lambda\ge1\)。结合 Gaussian 尾，所有此处固定有限模型的积分及所用有限阶导数合法；不提供体积一致 Taylor 半径。正时间 \(N_{CD}>0\) 有限，\(\nu=N^{-1}p_tR_C^2R_D^2\) 只是归一化记号，每次使用都恢复 \(N\)。零时刻直接取 \(z=0,R_C=1,N=1\)；不把退化 Gaussian 当作正 Lebesgue 密度来除。

## 4. PTF3–4：已发表的零时间费用，来源与常数

本人完整核读 HM 的四阶场导数展开和 DC 的保留项。令 \(H=R_C^2,L=M_C-\|d_C\|^2,B=B_C\)，零场的非零 Leibniz 项为 \(H^{(4)}L,HL^{(4)}\) 和六个 \(H''L''\)。追踪重复导数指标后，纯矩阵部分为

\[
4\{(M_C^2+\tau_C)B_C+3M_CB_C^2+4B_C^3\}.
\]

具体地，\(H^{(4)}L\) 给 \(4M_C^2B_C+8M_CB_C^2\) 加第四删除项；六个混合项给 \(4\tau_CB_C+4M_CB_C^2+16B_C^3\)；\(HL^{(4)}\) 是余下非负第四删除收缩。这里 \(4\tau_CB_C\) 的确早已在 HM 完整展开中出现，并在 DC4–7 被完整保留和配入原 Gram 权。没有发现需要重新登记的零时刻提取。

第四删除项的非负性只采用 HM/DC 明示的有限零场四阶输入。本人直接核读 [CJN v2](https://arxiv.org/html/2207.12247v2) 的有限模型、重复针允许的 Theorem 1，以及 §4 的重复参数段；使用限定为 \(k=2\)。全针存活时删除相应耦合；有针被删时零延拓使补图项为零，并使用四阶符号。四次重复的被删自旋给 \(2q_i^2\)，不能用独立自旋的笼统零 cumulant 句子处理。没有重审整篇组合证明，也没有引入高阶或正场单调性。

DC 的 \(\Gamma\ge2c_{\rm ret}\) 配合 HM 的 \(\|\Gamma\|\le(4+8\rho+16\rho^2)\|a\|\)，以及原始完整根求和的 Cauchy–Schwarz，给出 PTF3 的 \(2+4\rho+8\rho^2\le14\)。\(K_2,K_3\) 的分子逐项非负，分母是原 \(g>0\)。归一化取消严格发生在 \(4f_k^2Q_k(C)Q_k(D)g/T_0\) 中，没有另换法则。

交换 \(C,D\) 给 \(E(\tau_C+\tau_D)\le28\)。更强的联合 36 不是把两个独立预算随意相加：两份完整 DC5 支付 \(M_C^2+M_D^2+\tau_C+\tau_D\)，再加两倍旧 HM 的 \(E M_CM_D\le(1+\rho)^2\)，得到 \(6+12\rho+18\rho^2\le36\)。PTF3–4 的归属和常数全部正确，但仅在零场初始原 Gram law 中成立。

## 5. PTF5–6：真实正时间费用与 Poincaré

PTF5 保留 \(\Pi_0,N_{CD}\)、同一输出及两份完整移动协方差差的 HS 平方；它是非负原加权量。\(t=0\) 时 \(\Delta_C=B_C,d_C=0\)，所以 \(\mathfrak D(0)=E_{\Pi_0}(\tau_C+\tau_D)\le28\)。这不产生随图、观察集合或尺度一致的正时间邻域。

为核实 OGM7 的可用性，本人还直接核读 [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3) 的有限模型及 Corollary 1.3。采用的是任意有限实场的二点协方差上界，结合有限铁磁正关联和零场域比较；不使用混合场下的单调删除差。各单独协方差为 PSD，且逐项不超过 \(A\)，故算子不超过 \(\rho I\)。这不是 \(\Delta_C\succeq0\) 的断言。全文论文证明未在本次重审。

精确 pair 密度的负对数 Hessian 为 \(t^{-1}I+3\mathsf C-2\mathsf C_C-2\mathsf C_D\succeq(t^{-1}-4\rho)I\)。旧 scalar Poincaré 归一化因而为 \(t/(1-4t\rho)\)，其 reversible generator 与实际时间的半 Laplacian generator 不混用。所有零场 zeta 在整体翻转 \(z\mapsto-z\) 下为偶，\(d_C,d_D\) 为奇，故在同一 \(\nu\) 下均值零；没有逐坐标翻转对称要求。

在加权 \(z\) 坐标，\(\partial_j(d_C)_i=(\Delta_C)_{ij}\)，没有额外 \(t,q_i\) 因子。逐坐标 Poincaré 后求和，得到 \(E_\nu\|d_C\|^2\le t(1-4t\rho)^{-1}E_\nu\|\Delta_C\|_{\rm HS}^2\)。对 \(D\) 同做，乘实际 \(N\) 并取原 \(\Pi_0\) 平均，就是 PTF6。\(4t\rho<1\) 的严格分母范围和零端点均正确。这是一条条件费用接口，未支付其右端。

## 6. PTF7–8：固定初始矩阵的漂移、curl 与条件积分

固定 \(U_k=E_{Q_k}(R_C^2B_C)\)。实际输出 expectation generator 为 \(\mathscr L=\tfrac12\Delta+m\cdot\nabla\)。商公式给 \(\mathscr LR_C=-M_CR_C/2\)、\(\nabla R_C=-R_Cd_C\)，所以单对质量导数含

\[
N'_{CD}=N_{CD}E_\nu[\|d_C\|^2+\|d_D\|^2+4d_C\cdot d_D-M_C-M_D].
\]

系数四来自同一输出两份 squared ratios 的梯度。原 OGM16 保持 \(\mathcal L'=-\mathcal M+\mathcal E_{\rm self}+\mathcal E_\nabla\) 和 \(\mathcal R_{\rm curl}=-\mathcal M+\mathcal E_{\rm self}+\mathcal E_{\rm curl}\)。\(\mathcal M\ge0\)；负质量没有消失，不利 self-score 保留为正费用。

展开 \(\partial_\ell U_{kij}=-2E_{Q_k}[R_C^2B_{C,ij}(d_C)_\ell]\) 的平方可得 \(\mathcal E_\nabla=4E_{\Pi_0}[NE_\nu(d_C\cdot d_D)]\le2\mathcal E_{\rm self}\)。左端是非负平方，不要求每个 pair 内积非负。对首两指标对称的三阶张量，旧全对称投影给半 curl 平方至多 \(3/2\) 倍梯度平方，故 \(\mathcal E_{\rm curl}\le3\mathcal E_{\rm self}\)。因此分别加原 self-score 后正费用总系数为三、四；代 PTF6 得 PTF7，原根、\(T_0,N\) 均保留。该推导不把固定 \(B_C\) 换为移动 Hessian。

若另有真实类一致假设 \(\mathfrak D(s)\le K\)，在同一严格时间区间可从 \(\mathcal M\ge0,\mathcal L(0)=1\) 积分；以终点分母界住 integrand 得 PTF8 的 \(3Kt^2/[2(1-4\rho t)]\)。有限模型光滑性足够支撑本段积分；类一致性必须来自所缺假设及共同 \(t_0\)，不能从每个模型分别连续推出。完整 \(\rho\le1\) 家族可用共同 \(t_0<1/4\)。这没有给 curl 的非正性，因为 PTF7 的正费用仍须与实际 \(\mathcal M\) 比较。

PTF6–8 属于作者明确标注的旧式直接后果，本票确认其代数，不给它们包装新支付定理。作者没有声称已证明 \(\sup_{R,\mathrm{approximants},s\le t_0}\mathfrak D(s)<\infty\)，也没有声称其发散。

## 7. 已发表叶子结果：真正排除的量词

LME 的固定三点路径使用 \(a=b=\gamma=1/2,w\equiv1,q=1/\max F\)。原 singleton \(Q_0(\{0\})=3/7\)，\(g(C,C)=13/32\)，其 Gram atom 为 \(117/(256T_0)>0\)。零场删除叶使 \(B_C(1,2)=0\)，但补偿外场下 \(\Delta_{12}=\gamma ba^2\tanh^2h_0\ne0\)。有限正时间真实 Gaussian 混合在全场空间有正密度，因此原 \(R_C^4\) 加权的该条目平方期望严格正。小时间二次场展开的系数为 \(\gamma^4a^2b^2(4+3a^2+4b^2)=23/1024\)，与 PTF 引用一致。

这个零右端只否定同一分量、同一条目的有限乘性支配。初始完整 \(\tau_C>0\)，其他矩阵条目和其他原分量仍可参与支付。本人没有把一个正 \(C=D\) atom 当成完整张量下界；完整 moving contraction 还有交叉项。

LSN 的同一完整有限星图原率是 \(q=2/(N+3)\)。在其固定有限场，原 \(R_C^4\|\Delta_C\|^2/\tau_C\) 的下界正比于 \((N+4)^2/(N+12)\)，故不存在遍历这个有限适配图类的统一逐场 HS 常数。图度增长，不能据此宣称固定临界立方图反例。

同时 LSN3 明确证明真实单叶平均 \(E[R_C^4\|\Delta_C\|^2]\le(16/9)(1+8t)\tau_C\)。其一自旋原边缘给 \(E\tanh^2(qt\sigma_0+\sqrt{qt}Z)\le qt\)，并未假设原全自旋独立；该真实率支付了秩一外部响应。PTF 保留了这项正结果，未用稀有坏场否定原平均。单叶、单星族的估计不足以覆盖 PTF5 全部根和两组件配对，更没有消去 PTF10 的逆 Gram。引用的是完成的 v2 审查，未借用中断或未找到的旧审稿。

## 8. PTF9：原 Gaussian 费用及 SFA 的有限采用

OGM 的 own-coordinate 吸收保留 \(a_tM_C+b_t\mathcal S\)，其中 \(\mathcal S=\sum_{i\ne j}q_iq_jG_{ij}^2\)；它支付了删除集外的对角 trace，而非全部原 off-diagonal 费用。在 PTF9 的原处方 \(q_R=w_R/\lambda_R,\lambda_R=F_R(0)\) 下，式中 \(\lambda_R^{-2}\) 和全部有序 \(x\ne y\) 都正确。不能换成 \(V_R/W_{2,R}\) 或另调率。

SFA 的 Gaussian 完成平方为 \(\sum_xw_R(x)w_R(x-z)=e^{-|z|^2/(4R^2)}\Theta_R(z/2)\)，且实中心下 \(\Theta_R\asymp R^3\)。先去 \(z=0\) 给 \(R^3(B_{\sqrt2R}-1)/\lambda_R^2\)；正定 \(G^2\) 的 Gaussian 宽度比较和固定正最近邻相关再给 \(\mathcal S_R\asymp R^3B_R/\lambda_R^2\)。因此统一支付要求的是原 same-scale bubble 上界，普通 Cauchy–Schwarz 的反向界不能代替它。

SFA 全文及完整审查只从其列明的原态输入获得全实尺度 \(O(R^4/\lambda_R^2)=o(R^{4/3})\) 等增长包络；共同 H/SQ 的显示条件才给 \(O(1+\log R)\)。后者的尺度条件和 shell logarithm 均不能删除。PTF 没有声称任意尺度族自动满足它们，也没有把缩小观察时间等同固定正时间支付。本人完整读了 SFA 的相关证明和接收，但没有新审所有 susceptibility/IR/BQC/NB 祖先；本票按 SFA 已明确的输入范围采用这些旧结论，零祖先新票。

另直接核读 [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2) 的模型、条件指数声明、Theorem 1.8 的显示证明和 Remark 1.9，仅作 SFA 范围复核。这些涉及 bubble 的下界和发散，不能支付所缺上界；整个 reflected-current 主定理及其他论文证明未在本次重审。PTF 不需要、也没有据此宣布原费用本身发散。

## 9. PTF10、极限顺序和完整失败结论

从旧原场 tensor 分解 \(\kappa_{4,h}(X,s_k,s_i,s_j)=-2f_kE_{Q_k}[R_C^2(H_C)_{ij}]\)，其中 \(H_C=\Delta_C-2d_Cd_C^{\mathsf T}\)，先在一个实际输出平方再求完整根，得到原实际第四 tensor 的 \(T_0\) 相对量。改用 \(\Pi_0\) 写时必须除回 \(g\)，并恢复 \(N\)，恰为 PTF10。两个 moving marks 的收缩可能带符号；其总体来自平方，不授权逐 pair 丢掉不利项。

PTF5 则是带原 \(g\) 的非负移动协方差范数费用，既没有 PTF10 的 \(g^{-1}\)，也没有完整 \(d_Cd_C^{\mathsf T}\) 修正。因此即使将来支付 PTF5，本稿首先得到的仍是固定初始 \(B_C\) 的 \(\mathcal L\) 控制。将原 \(\Pi_0/g\) 改为裸 \(Q_k\otimes Q_k\) 会留下 \(4f_k^2/T_0\) 和根求和；不能在用某个根矩后把这笔总费用忽略。正文的警告准确，没有暗中给真正 moving tensor 做比较。

PTF 的新代数是有限模型陈述；SFA 的确定性固定 \(R\) 原态协方差和只是按其原范围引用，不能当作一个新无限 current/观察实验。应用到原问题需要固定 \(R\) 完成外体积、complete-current/source 和观察逼近，保持相同原率、全源、完整 union 和单个实际输出，再讨论全实 \(R\to\infty\)。本稿没有证明这些新 passage，也没有重排极限，未把另选尺度、有限图连续半径或有限星/路径族替代原法则。

它不改变本 unit 原 unconditioned plane 参考法与未归一化 dense measure，不支付 PS16；也不支付 NS 选择质量、实际 attachment-density、P60.28 light-first/large-connector 余项或正 pool response。原 O1–O5 和完整纯幂、全实网格、全 Schwartz、非 Gaussian、OS/光滑核/共形合取仍 OPEN。这里的 PASS 是失败记录准确性与条件推导的 PASS，不是原问题进展票。

## 10. 全文覆盖、来源执行与处置

| 主稿范围 | 本票实质核查 | 结论 |
| --- | --- | --- |
| 开头、§1、PTF1 | 原 finite source/observer/两流、完整整数边界、重复根、初始 Gram、无活动根 | 通过，未与 NS 两先验相等同 |
| PTF2 和未编号 density 段 | 单个 actual 输出、诱导补图、noise、第三逆幂、两次 overlap mass、恢复 \(N\) | 通过 |
| §2、PTF3–4 | HM/DC 已有四阶删除前提、全标签系数、14/28/36、活动块与原 \(T_0\) | 通过，严格旧结果 |
| PTF5–6 | 原加权 fee、零端点、完整 observer 曲率、奇偶、正确坐标导数 | 通过，正时间右端未付 |
| PTF7–8 | 同输出 cross 四、固定 mark、self/gradient/curl 系数、负质量、共同区间和条件积分 | 通过，仅直接条件后果 |
| §4 的 LME/LSN 两项及连续解释 | 正原 atom、条目与范数、逐场与实际平均、特殊图族、完成 v2 审查 | 通过，不是真正全平均反例 |
| PTF9 及 SFA 引用 | 原 \(w_R/\lambda_R\)、删除对角、全实增长包络、共同 H/SQ 条件 | 通过，统一 fee 未付 |
| §5、PTF10、Disposition | 原实际 moving tensor、逆 \(g\)、\(T_0\)、符号、限序、NS/plane/原目标边界 | 通过，无新 payment theorem |
| §6、作者 ledger/freeze/两 aux | 逐件实际读域、author-side 历史、固定 refs、重复归属、FQE 分离 | 身份/范围核准，不冒称目击他人的历史工具过程 |

本次必要直接数学源全部由本人新读，旧 main/review 的阅读不转化为本次祖先新票；RP/AC/FCM 等只通过完整已读 HM/OGM/DC 的明确继承合同使用，没有冒称重新全读它们自己的全部文件或全 ancestry。作者 ledger 中 FQE、QSR、既有来源 intake 和旧 MP 的附带状态/导航是行政保护对象，不是新增 PTF 数学前提；本票未据其 metadata 取得新的数学读取或 review credit。

审查前守卫为 46 个原路径，另有 14 个本审查 exact source copies。正式冻结之前再次核对这一全体；实际结果及本报告、个人源账和远端核验的身份由单独 review-freeze 绑定。新文件只在 `ptf-review/`；所有作者、旧冻结、CEW、canonical、peer、shared、remote、Forum 均不修改。没有数学程序、枚举、仿真、CAS、数值积分、收到的 helper 或 Git 命令；Python 仅以 `uv run --offline python` 用于本人文本/JSON/字节/哈希/时间行政工作。AGENTS2 未读。

正式交接在完整读回本报告与个人源账、再建立并完整读回冻结文件之后进行。实际作者接收由 b 另行亲自完成；本票不代填接收或发布。**最终结论保持 PASS within the exact failed-attempt scope，零修订和零新支付定理。**
