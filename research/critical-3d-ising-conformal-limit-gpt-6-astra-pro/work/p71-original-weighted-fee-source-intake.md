# 原矩到实际带权费用：有界旧来源核查

Ising 3.3.1。记录人 `/root/peer_audit_c`，2026-10-12 UTC。本目录的 p71 字样只是 scratch 名称，不分配自然提交批次或新 unit。原 O1–O5 仍 OPEN。

**本次没有形成一个支付实际正时间费用或 NS 正响应的新 lemma。** 核查确认：原初始 Gram 二矩已有先行支付；新原律占据矩并不直接消去实际 Gram 归一化、共同输出的第三逆密度或 P60.28 的 query/source 权重。本记录给出所尝试的精确代入及留下的因子，供下一次选择实际费用时排重；不作一般不可能性断言，不增加任何外部 unit 或旧稿审票。

Root 只给“检查原实际带权费用、逆因子及正响应”的任务范围。本人独立选择并读取下列已发表对象；root 后来只交接已闭链 QEC 的位置和范围。本次没有打开 QEC 作者/审查目录，也未在正式交接前打开 `f5-review/` 草稿。其正式冻结审查到达后，本人暂停本 intake，完整读完三件 1,856 LF，核对全部 40 个保护路径，并于实际 17:32:02.272730 UTC 另记 F5 作者接收；该接收已全文自读。此处仍仅用既有 C4D 的旧原律混合费用界作代入例，不将 F5 审查过程算作本 intake 新数学审查，所有旧冻结原文不改。

## 1. 实际读域和原字节

下表十件数学主文、完整旧审及既有接收，本次均实际全文读取，合计 2,838 LF。peer 对象固定在 `70b71b85b207307ffb5df0e468de5aba52c4839e`；P60 两件另以其既有 Git blob 完整复取，并核对本 unit 已发表原字节 archive 的精确 JSON 槽。每份返回 UTF-8 都与保存的原字节相等。下载和 hash 没有被充作正文阅读。

| 对象 | 实际全文 LF | 精确 Git blob |
| --- | ---: | --- |
| [OGM 主文](../input/received/p71/weighted-fee-intake-intake-OGM-main-83b12715.txt) | 470 | `83b12715ebba64c18abbe823cb5ba09babc3a01c` |
| [OGM 完整旧审](../input/received/p71/weighted-fee-intake-intake-OGM-review-c93ac695.txt) | 494 | `c93ac695535a7690f18f32748facfd0d11d1b71f` |
| [OGM 作者接收](../input/received/p71/weighted-fee-intake-intake-OGM-acceptance-a9c1c6e2.txt) | 126 | `a9c1c6e22255ab6a4a83eaf793974d04d9c771c1` |
| [HM 主文](../input/received/p71/weighted-fee-intake-intake-HM-main-e49e6d01.txt) | 386 | `e49e6d0194262ef4b723a353cd68af2b90aeeeb9` |
| [HM 完整旧审](../input/received/p71/weighted-fee-intake-intake-HM-review-9ff0047d.txt) | 195 | `9ff0047ddcda28bd00ab88b49361b32bbd5f84eb` |
| [SFA 主文](../input/received/p69/CPE-SFA-main.txt) | 270 | `9a55d0a7f9c0c13547586f58da9035cadf48fa1a` |
| [SFA 完整旧审](../input/received/p71/weighted-fee-intake-intake-SFA-review-4729c3c9.txt) | 177 | `4729c3c9df2ae06a2673d77f4935daa593fe76dd` |
| [SFA 作者接收](../input/received/p71/weighted-fee-intake-intake-SFA-acceptance-e9017acc.txt) | 69 | `e9017accf774b227bef2f589468a009902aa93f4` |
| [P60 原稿](../input/received/p71/weighted-fee-intake-intake-P60-main-203517a7.txt) | 423 | `203517a7055ce2837c21d5b926fdf3bc3db213d2` |
| [P60 完整旧审](../input/received/p71/weighted-fee-intake-intake-P60-review-f427cdc4.txt) | 228 | `f427cdc4a56f2f43fcddbacf40536c2e0bffbde2` |

另完整重读已发表 P69 路由、CPE 主文、P64 reassessment 和 P65 路由共 602 LF；随后完整复取固定 P69 发布 ref `a5c9fe4f1ff0f2bb6ceecf46f4032a5eb82de912` 的四份 body，逐字节核准刚读的本地版本。它们用于固定本 unit 的任务合同及已有接口，不冒充 CPE/AFN 全部祖先的新审查。新旧个人读域及每份 bytes、SHA256、blob、路径都在来源账中。

C4D v2 主文、完整审查、作者接收是本人此前 F5 准备中已经逐件完整读取的相同字节；本轮只核身份并采用其既有原律混合费用界。没有新读 OGM 的 AC/FCM 全部祖先、HM 的 RP/GM 全部祖先、CJN 论文完整证明或 SFA 的全部 primary 证明。HM 的另名作者接收本轮未定位或读取；不补造接收链。

## 2. 原初始 Gram 二矩已经支付

OGM2–3 与 HM3 保留同一个完整 sourced-plus-vacuum root law：源端点权为 \(w_xG_{xk}/F_k\)，两份原 integer currents 的边界为 \((x\triangle k,\varnothing)\)，完整 positive-union 分量为 \(C\)。对重复端点，物理根仍在分量中；零率不删除物理自旋。定义 \(B_C=\sqrt Q(G-\bar G_C)\sqrt Q\)、\(M_C=\operatorname{tr}B_C\)、\(f_k=\sqrt{q_k}F_k\)，则

\[
 a_{kij}=2f_k E_{Q_k}(B_C)_{ij},\quad
 T_0=\sum_{kij}a_{kij}^2,\quad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]

这是一个 **单个** Gram 因子。独立性只属于加此因子之前的 \(Q_k\otimes Q_k\)。所有有序及重复物理标签保留。对 active root，\(g_k(C,D)\ge q_k^2>0\)；没有 active root 时不形成 \(T_0\) 归一化。

HM13–14 已在其有限模型、非负 full source、\(qF\le w\) 及明确第四 Ursell deletion premise 下证明

\[
 E_{\Pi_0}M_C^2\le14,\qquad
 E_{\Pi_0}M_CM_D\le4,\qquad
 E_{\Pi_0}(M_C+M_D)^2\le36.
\]

这个支付来自完整根求和后的 source-tensor 比较：HM8、12 给 \(\Gamma\ge2c_2\)、\(\|\Gamma\|\le28\|a\|\)，其中 \(c_{2,k}=2f_kE_{Q_k}[M_C^2B_C]\)。因此其 RHS 与同一个 \(T_0=\|a\|^2\) 相配。它不是把一个绝对原 \(Q_k\) 矩除以 \(T_0\) 后叫作统一量。该先行推导、常数和 scope 不重新登记为本 unit 新定理。HM 只明示采用 CJN Theorem 1 的 \(k=2\)，不采用更高阶或正场单调性。

## 3. 对一个实际逆 Gram 因子的直接代入留下什么

在上述有限非退化合同中，对非负 \(Z_k(C)\)，原定义直接给

\[
 E_{\Pi_0}\frac{Z_k(C)}{g_k(C,D)}
 =\frac4{T_0}\sum_k f_k^2 E_{Q_k}Z_k(C).
\]

因此，即使有对每个原 root 一致的原律尾界 \(E_{Q_k}Z_k(C)\le b(T)\)，这次代入所得仍是

\[
 E_{\Pi_0}\frac{Z_k(C)}{g_k(C,D)}
 \le b(T)\,\frac{4\sum_k f_k^2}{T_0}.
\]

这就是本次实际尝试留下的明确 source-normalizer 因子。作为完全既有的实例，C4D25 对原 \(\tau_C=\|B_C\|_{\rm HS}^2\) 给 \(E_{Q_k}M_C^2\tau_C\le124/\sqrt6\)，代入的右侧仍须乘这个因子。若另有同原律的 \(M_C^2\tau_C\) 统一可积性，代入只能把常数换成其尾模量，不能凭此移除原 \(T_0\)。本段是定义级核查，不声称这个正 majorant 就等于移动张量或 NS 的费用。

没有在本次已读材料中支付此因子的尺度一致上界，也没有证明它在原三维模型发散。HM 的相对 source-tensor 推导说明，仅报告“原 \(Q\) 矩有界”会遗漏一个实质合同。继续更高原矩而不处理这个相对权重，并不自动回答当前问题。

## 4. 正时间仍是一个共同 actual 输出

OGM4–5 及 HM15 使用一份原 spin sample 和共同 Gaussian/Brownian 输出。两个删域的零信号密度 \(p^0_{C,t},p^0_{D,t}\) 都相对于相同完整坐标，删除坐标仍有噪声；它们不是原 spin law 的外部边缘。精确式为

\[
 p_t R_C^2R_D^2
 =e^{-t(M_C+M_D)}
       \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
\]

真正 posterior fourth tensor 的 mark 是 \(H_C(h)=C(h)-\bar C_C(h)-2d_C(h)d_C(h)^{\mathsf T}\)。HM15 中还保留

\[
 \frac{N_{C,D}(t)}{g_k(C,D)}
 E_{\nu_{C,D,t}}\langle H_C,H_D\rangle_{\rm HS},
 \qquad N_{C,D}(t)=E_{P_t}R_C^2R_D^2.
\]

初始 Gram 概率的正性不赋予每个 moving mark 内积正性；初始质量二矩也没有删去 \(p_t^{-3}\)。OGM13 确实支付了原固定 \(B_C\) 的 Gram likelihood，但其界是 \(\mathcal L(t)\le\exp\{\Phi_\rho(t)\mathcal S\}\)，\(0\le t\rho<1/8\)，仍需同一个 deterministic \(\mathcal S=\sum_{i\ne j}q_iq_jG_{ij}^2\)。OGM18 的 curl sign 另留实际 \(q_*\)，不是 OGM13 的无条件推论。

SFA7 将原三维 Gaussian 率下这笔费用精确归结为 \(\mathcal S_R\asymp R^3 B_R/\lambda_R^2\)，\(B_R=\sum_xw_R(x)G(x)^2\)。其完整旧源核查只给所有实尺度的增长上包络及指定 common H/SQ 尺度的 \(O(1+\log R)\)，没有给所需 \(B_R\le C\lambda_R^2/R^3\)。SFA 也没有证明费用发散。其结果是原态确定性核查，不是新的无限 observation/current passage。

## 5. P60.28 是另一个实际加权合同

已全文读取的 P60.3–8 和 28 把它写为

\[
 \sum_{\lambda\in\mathscr I_+}
 \mathcal W_\lambda|\mathfrak d|b_\lambda
 \frac{\omega_\lambda}{\varpi_\lambda}
 E_{\Pi_\lambda^{\rm orig}\otimes\beta_\lambda}
 [H_\lambda^{\rm old}F_{\varepsilon,\lambda}^{\rm rem}
   1_{\mathsf E_\lambda}1_{\{\kappa_G>r\}}].
\]

这里 \(\Pi_\lambda^{\rm orig}\) 仍混合真实 second answer 和真实第二残流，保留所有已查整数及 factorial magnitude kernels；\(\beta_\lambda\) 是另加的 source-dependent test current。\(\mathcal W_\lambda\) 含两份原 ordered Gaussian priors、真实 heavy answer 的恢复、\(s_2/s'\)、旧 cap 和原 mask。\(\omega/\varpi\) 只作原支持上的零安全除法；并无逐点 allocation 上界一。\(F_\varepsilon^{\rm rem}\) 控制某个 unread first component，并非完整 \(K^{\rm orig}\) 的小质量事件。

P60 用一项具有明确增量的 same-sample potential 支付其另一侧 mask。该证明没有把任意 completed future score 放入 positive-count thinning。原矩给完整 \(K^{\rm orig}\) 的尾，不给以上 indexed measure 的尾；本次未建立把它们等同或以统一密度相比较的估计。

完整重读的 [P65 路由](p65-boundary-remainder-and-attachment-recovery.md) 另记录 AFN 尝试留下 \(\nu_R^\star(1_{\{\Gamma_{R,k}>B\}})\)，\(\Gamma_{R,k}=[w_R(z_k)\mathsf D_R]^{-1}\)，并保留 \(BA_s(R)\) 与同一个 record family 的平衡。\(\mathsf D_R\) 含原 two-current mass 和 first-current ordinary-FK mass 的 proof-coin 条件平均，原 query-origin 权的倒数也仍在。这里只用它固定尚未支付的合同；不冒充本轮重审 AFN 的全部主文、旧审及祖先。原 \(M,\tau\) 的界不能通过改称 law 来支付这项积分。

## 6. 本次研究处置

停止将“初始 Gram 二矩”或其直接尾式当作新研究方向；HM 已有精确原权支付。没有产出新 positive-time inverse-density/moving-tensor 比较，没有付 P60.28 的 actual inverse tail，也没有原 actual selected mass/response 下界。没有用固定有限图例、均值正质量或泛概率反例替代它们。

Root 已交接 QEC 完成范围：原 pre-color \(L^2\) 密度的二次能量带其显式 logarithmic cost；其正质量和 Gram 核仍未付。本轮仅收到该任务消息，不读取或给 QEC 新审票，也不把它倒放进上述先行 source proofs。下一有效推进仍应对原 NS 的实际加权 joint hit/connector 积分，或其保持同一 priors/observer 的定量费用作估计。这里对 peer Gram 公式的核查不另开第三主路线。

所有本轮数学阅读来自上述精确 body 和此前本人已完整读过的明确 C4D 对象。程序仅处理文本、JSON、clock、bytes、hash 和 source equality；没有数学程序、枚举、模拟、CAS、received script 或 checker。仅新增这个 scratch intake 及原字节副本；没有更改 F5/FTD、旧 proof/review/acceptance、canonical、peer、远端或 Forum。此前 FCB/BCV/FTD/F5 作者和其他旧审者角色均保留，本记录不新增任何数学审票。
