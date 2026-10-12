# APM：实际单对密度比较与 KH 显式实现的完整独立非作者审查

Ising 3.3.9；指定审查者 /root/overlap_subdivision_review；数学作者 /root/repeated_sector_bounds；2026-10-12 UTC。本票为非作者、非盲完整审查，不是作者接收或发布记录。

## 1. 判定与精确采用范围

**PASS，最终采用冻结 v3。** 本次完整核查 APM1–25、全部未编号证明、结论、来源说明和范围限定。数学均成立；继承接口 APM4–8、APM24–25 的使用与其原有限 law 一致。相对于实际全文读到的 KH，增量限于 APM9–11 的一般实际密度比较，以及 APM18–23 的显式参数、常数和原法则实现。星形实际有理因子、正率连续性、独立 block 放大和弱连接正支撑机制已经见于 KH，不计作 APM 新发现。没有必须修改的数学项目。v1 的 CR 已由作者另存 v2 修复；冻结后发现的归属遗漏已由作者另存 v3 更正。本票同时绑定三版历史和最终 v3，计 **一张 APM 完整独立非作者数学票**。

通过的核心结论是：在一列显式有限连通树上，所有源为 1、所有观察率严格正，原适配条件 \(q_iF_i\le w_i\) 与严格统一谱裕量 \(\rho\le17/30\) 同时成立；存在每个有限规模均有正原 current Gram 权重的同根 pair \(C_m=D_m\)，满足
\[
q(C_m)=\frac1{4m}\to0,\qquad
\mathfrak Z_{C_m,C_m}(t)
\ge \exp\!\left[-\frac{3/8+t/2}{m}\right]z(t)^m\to\infty
\]
对每个固定有限 \(t>0\) 成立，且 \(z(t)>1\) 来自同一个原实际输出下的精确星形积分。

这阻断仅依赖被删集合内部观察量、并在该量趋零时局部有界的统一逐 pair 上界。它没有反驳原 Gram 平均 \(\mathcal L(t)\) 的一般图上界：本显式族逐个是树，完整平均反而有 \(\mathcal L(t)\le1\)。正原 atom 不等于典型 atom；删除中心改变互相观察的外部叶子的相关性，是本例保留下来的费用。

本人在冻结前只确认等待角色，未打开新主稿，未与作者共同提出、推导或修改其数学。收到精确冻结身份后才开始全文独审。Root 指出 CR 字符并安排作者另存 v2，本人核准唯一转换；作者随后主动报告 KH 查重，root 要求归属修订，本人完整读取相应旧成果后独立核查 v3 的实际增量。这些排版和归属修订没有向作者提供新证明步骤；本票在其间始终未冻结。Root 的任务指派、作者的实际接收和之后的采用均不增加本票的独立性或票数。没有给 KH、ALB、RP、GL、TG、FC、MC 或任何祖先新增独审票。

## 2. 三版冻结对象、全文读取与修订的精确范围

路径均相对于 /workspace/scratch/8adc72944d9b/。下列 SHA256 与 Git blob 都由实际原始 bytes 重新计算。

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| actual-pair-mass-obstruction.md，受保护 v1 | 29,266 / 477 / 1 | 4aff41419d9754bbf20b91704a16e41ea6f0fca3fbf642cbb7427565612b9596 | 18c5412c557818e8d062b40c1e501943d3c74d4a |
| actual-pair-mass-obstruction-v2.md，排版清洁版 | 29,267 / 477 / 0 | 488825a52616fbc82f118ce300f222331c9ed05f91da7f717ab2bba29721fbdd | f2f80d7d1973596a08f8077dafcfbbb1e5d681be |
| actual-pair-mass-obstruction-v3.md，最终归属版 | 36,613 / 502 / 0 | aa6d2c97423f4b75f409ef86d55977a054e8fe270b596bdb914c2f424e1bcbc4 | a58ef5bc76e30d552bd4012a3f9f957e4f5a2368 |

v1 已分三段全文读取。初次显示工具按 CR 也分行，故显示为 478 行；它的实际 LF 数仍为 477，并无缺页。唯一瑕疵在 APM14 的实际 LF 第 227 行，零基 byte 区间 [11457,11458)，值 0d。其前文已经明确定义两个独立 folded 正态幅度，数学含义没有歧义。

作者随后另建 v2。本人实际检验整个字节串：
\[
\mathrm{v2}=\mathrm{v1}[0:11457]\ +\ (5c\ 72)\ +\ \mathrm{v1}[11458:].
\]
结果为真；5c 72 是字面 backslash+r，后面的 m 保留，恢复排版指令 rm。没有其他字符、公式、来源或角色变化。随后 **完整读取 v2 的全部 477 LF**，含所有编号和未编号文字。v1 保持原字节；v2 首部仍写 APM-author-v1、审查尚待完成，是被保护的历史角色文字，不倒填后出的审票状态。

在本票冻结前，作者通知其首次读到旧 KH，承认其包含相同星形核心和弱连接族原理，并按 root 要求另作 v3。本人实际读取整个 v2→v3 差异，再 **完整读取 v3 的全部 502 LF**。变动限于标题、版本/角色、KH 归属、来源表、形成经过和最后的增量范围；“latest FC”改为形成时检查的固定 commit，也没有扩大图类。全部 41 个陈列数学块逐字符串相同；未编号数学论证、假设、数值常数和证明步骤亦逐段核对无变动。最终采用 v3，不将这个 provenance 修订算第二次数学形成或第二票。下文 APM 编号均指该最终 v3；CR 历史行号明确属于 v1/v2。

## 3. 实际读取的直接来源与继承边界

本轮完整读 RP 的 266 LF 和 GL 的 330 LF；GL 初次合并输出中末段被截，已经另读 317–330 补齐。ALB 三件是在本人上一份只读 intake 中实际完整读取的相同 canonical blobs，本轮重新核对缓存身份，复用该已读范围。TG/FC 只为本票所需的继承图类、完整平均和现有审查接收范围作定向读取，不能把作者对这些来源的全文阅读声明变成本人的新全文阅读。

### 3.1 原有 13 件直接来源

| 缓存对象 | Canonical Git blob | 本人实际阅读及用途 |
|---|---|---|
| peer_alb_reference/actual-magnitude-leaf-bridge.md | 3f4efc6588e650fe86d9045d9a61c4f114cc09f0 | 先前全文 493 LF；原幅度/符号 law 与共同输出。本轮身份复核 |
| peer_alb_reference/review-actual-magnitude-leaf-bridge.md | d5297b8af1d29678f74aa3f7d76c14fdbf9846ad | 先前全文 297 LF；既有完整票的采用范围。本轮身份复核 |
| peer_alb_reference/batch46-alb-author-acceptance.md | cde7a61ce498c955576af8161b2184b99620b412 | 先前全文 58 LF；实际作者接收。本轮身份复核 |
| peer_alb_upstream/root-pair-posterior-budget.md | 016dbf0d0bddadbda6910aa0f24852657732f497 | 本轮全文 1–133、134–266；原 current、Gram、实际密度和退化规范 |
| peer_alb_upstream/gram-likelihood-forest-payment.md | 3fbd1217a482f7cbcdcbcf95e5a30b98ee68906b | 本轮全文 330 LF；直接重建 GL7、12、14–19 及剩余边界 |
| peer_alb_upstream/mass-curl-likelihood-interface.md | e821fff6a3d7b041b8aca91b6af6fc36631125f3 | 本轮 106–175；核 MC1–3 共同密度和已有质量生成元。其余正文未新读；不采用 MC9 |
| peer_alb_upstream/actual-pair-score-contraction-v2.md | 2f6aa32af5e703565a1f52d4289a52457f8b2341 | 本轮仅 bytes/LF/SHA/Git 身份复核，未新读正文；非 APM9–23 前提 |
| peer_fc47_reference/triangle-block-current-domination.md | c78de06b3c39c4261075b62ac9912fb92f8b5626 | 本轮身份及关键词导航，不称新全文阅读；不重审全部 TG 证明 |
| peer_fc47_reference/review-triangle-block-current-domination.md | a70062c8a71ffdd5423cc40f41e757cea98fe0d1 | 1–32、168–215、281–293、364–369；既有角色、原源/Gram/实际输出、图类及边界 |
| peer_fc47_reference/triangle-block-current-domination-author-acceptance.md | d524dab52a41c6dd1f224439e7ca64d0388da799 | 本轮全文 56 LF；现有完整审票与原作者接收身份 |
| peer_fc47_reference/four-cycle-current-domination.md | 738ebd9e701914d40cd3644722b098d3dcb59938 | 本轮 506–604，§§10–11；FC50–57 与限定图类。FC1–49 未在本轮全文审 |
| peer_fc47_reference/review-four-cycle-current-domination.md | e17b7608d4da2af7170850af3b74830ac402157a | 1–35、277–360、427–442；303–321 曾截断，另读补齐。实际密度、固定 Gram、角色和边界 |
| peer_fc47_reference/four-cycle-current-domination-author-acceptance.md | b2c6d51523d0da6a7b392de757c76bdd17dfdd17 | 本轮全文 64 LF；既有完整票的实际作者接收 |

上述 13 件实际缓存的 Git blob 全部等于 APM §8 表中身份；bytes、LF、SHA256 亦实际重算。这里 RP/GL 缓存就是 canonical bytes，分别 15,923 B / 266 LF、21,137 B / 330 LF；TG/FC 旧审票所说其历史缓存多一个终端 LF，不与本次 canonical 缓存混淆。来源表中的作者全文阅读属于作者自述，本票只登记上表本人实际动作。

旧 RP/GL 独审和全部 NL/NW、TP、DC 祖先没有在本轮重新全文审查；peer source/freeze ledger 除下面明确列出的 KH 记录外也没有新全文阅读。原有限 current 身份按所指明的 RP/GL 合同继承。DSS 的外部论文与 correction 页面本轮未新打开，不声称检查其全文证明；APM9–23 的直接论证不用未见 correction 公式。TG/FC 的扩展只在已读主结论与既有审票/接收明确给出的范围内说明。原完整问题、own ENTRY/输入说明和 root AGENTS.md 的先前完整读取继续有效；本轮未读 AGENTS2.md。

### 3.2 KH 查重、精确来源与实际历史接收

本轮通过 GitHub 只读接口固定 peer commit 604f48fa9ea582e9ca6f7bfa635d894f74d118e9，并核对其 work 目录绑定，随后按 exact blob 全文读取 KH 主稿及完整审票；本地缓存原始 bytes 身份相同。该固定 head 的仓库 tree 为 e5855b1440c9917509fb2cd70e07133768380d44。提交标题只作导航，不作数学采用依据。

| peer_joint_upstream/ 内对象 | Bytes / LF | Canonical Git blob | 本人实际读取深度 |
|---|---:|---|---|
| mass-truncation-kernel-obstruction.md | 19,037 / 319 | 1ef076b7b482cf292b887e88fffdd1e751031a5e | 本轮完整全文；KH1–10 和未编号证明、限制 |
| review-mass-truncation-kernel-obstruction.md | 19,891 / 166 | f44854206ebcdcbe1ef02c1edf994aeb90433892 | 本轮完整全文；指定非作者完整 PASS、原比例率和有限 pair 范围 |
| kh-author-source.json | 12,067 / 193 | e225e9c9c644283f4a2cb0bec1629df8b4586d2f | 全 byte 身份及原 wrapper body 等同性核对；未新全文读其语义 |
| kh-author-freeze.json | 4,081 / 69 | 0298586fc6595571ccda1b85eae8d94b13bff1c3 | 全 byte 身份及原 wrapper body 等同性核对；未新全文读其语义 |
| kh-review-source.json | 16,574 / 323 | 0fbff641742ee25075db70514a998f1148e2b259 | 全 byte 身份及原 wrapper body 等同性核对；未新全文读其语义 |
| kh-batch34-report-author-freeze.json | 12,426 / 266 | bc1a83b0209830590d5a46ea1a044c7f58dbfae7 | 本轮完整全文；peer root 实质共作者的历史阅读/采用记录 |

KH 主稿 SHA256 为 fb4b9150af9ef633b9783d87c341812a54a8e740916e6db4540172c3667b018d；完整审票为 964b79891b627d7f51818133fb598f89591048d83b8303f7670a824c312d34b6；历史 report-author-freeze 为 20b253e15c4484af59e4d8c9abec5dd19d8f20e3824045bd3a0348bbdd848ac4。六个缓存均重算 bytes、LF、CR、SHA256 和 Git blob；均无 CR。这里的 319/166 LF 是原 canonical 对象，不将 Development 42 与自然采用批次 34 混为不同定理。

上述四个 JSON 实际从固定 head 的 input/batch34-source.json 读取，其 canonical blob 为 21aef2d3521c87682b8c4abb9ebc2148ce7e355a。本人按 /records/kh_author_source/body、/records/kh_author_freeze/body、/records/kh_review_source/body、/records/report_author_freeze/body 提取字符串并逐 byte 与四个缓存比较，全部相同；另读 wrapper 的 schema、adopted_math、pending_and_excluded 和 canonical_bindings 字段。没有声称全文读这个大型 wrapper，也没有把前三个 JSON 的身份检查算成其语义全文阅读。

完整 KH 审票明确记载唯一指定非作者审者 /root/gram_pair_review40 的 KH1–10 PASS。实际全文读到的 report_author_freeze 明确把 peer /root 与 /root/complex_strip_author 记为 KH 实质共作者，记载 peer root 已全读 main319、source193、freeze69、review166、review-source323，共 1070 LF，并按精确边界采用 KH1–10。该历史记录足以核准 v3 对 **peer root 实质共作者接收** 的有限表述；它不是另一实质作者的新接收，不是本人新全读 1070 LF，不是另外一张数学票，也不是本次替旧作者补造的 receipt。本次有界定位未见单独命名 KH author-acceptance 文件，不由此作“全仓绝无此文件”的断言。原 KH 主稿里的 checkpoint/pending 文字是未改动的历史状态，后出 freeze/审票/采用记录与之不冲突。

### 3.3 KH 与 APM 的逐项比较：已付机制和有限增量

| 项目 | 已全文读到的 KH | 本票对 APM v3 的采用 |
|---|---|---|
| 原单星质量增益 | KH5–6 已有实际密度比、三次逆幂抵消和同一 \((1+3a^2)/(1-a^2)^3>1\) | APM12–15 是具体参数和 ALB folded-amplitude 表达；不计新机制 |
| 小正率与弱连接 | KH §4、§6 已有统一实场 envelope、有限维 dominated continuity、正源/正率/正 coupling 与原 current 支撑 | APM16–17 的连续性原则及 APM18–23 的族原理归于既有 KH |
| 共同删除坐标 | KH 采用固定维度连续性，没有在完整主稿或审票中给出任意 \(E\subset C\cap D\) 的条件 inverse-cubic Jensen 比较 | APM9–10 的精确 \(e^{-2tq(E)}\) 比较是相对于这些已检查来源的增量 |
| 相互作用扰动 | KH 用固定 N 的 coupling 连续性；没有该固定 rates、两诱导外域不变的两侧 RN 比较 | APM11 的 \(e^{\pm3\operatorname{osc}V}\)、特别 \(e^{\pm6H}\) 是相对于这些来源的定量增量 |
| 家族参数和原源 | KH 叶源为 1、中心源 \(\delta_N>0\) 且可趋零；原率始终 \(q=w/\lambda\)，小参数选择可依赖固定 t | APM 给 \(w\equiv1\)、固定叶率、一条不依赖 t 的显式参数序列、严格 \(17/30\) 谱界和精确原 Q 公式；但 m>1 时其 rates 不与 w 成比例 |
| 所反驳的对象 | KH1、KH8–9 直接控制实际 moving kernel \(\Psi=E[R_C^4\|H_C\|_{\rm HS}^2]/g(C,C)\)，含独立 product mass 放大 | APM 只证明 likelihood mass 发散；不能把它描述为在所有方面加强了 KH，或把 KH 的 moving 结论抹去 |
| 原平均边界 | KH10 已保留稀有原权并可使指定 weighted contribution 消失；GL 已付森林固定 mark 完整平均 | APM24–25 与“正 atom 不等于典型 atom”均为继承/边界说明，不计新原则 |

为核准第六行，本人从 KH8 的实际 product law 核对其混合 block 的 \(-2d_r d_s^{\mathsf T}\) 项及有序 \(N(N-1)\) 因子，原质量因子是 \(u_\delta(t)^N\)，moving 下界含 \(u_\delta(t)^{N-2}\)。KH 固定 N 恢复正连接，保持原 \(q=w/\lambda\)、正 current atom；KH10 的小原权结论也保留原归一化。APM 没有推翻这些结论。APM 的时间独立显式实现与 KH 的原比例率/moving 结论各有不同范围，不能省去任一前提后比较强弱。

v3 §8 的归属更正据上述全文比较通过；在 APM 形成时是否首次读 KH 是作者的具名形成披露，本票记录所收到的时序及后出的精确版本，不声称能够独立见证作者所有此前未读行为。这里“增量”始终相对于明确读过的来源，未做全库或全球文献优先权证明。

## 4. APM4–8：原 law、全源、原根与初始 Gram

### 4.1 相同输出空间与第三逆幂

\(Z_U\) 的 \(2^{-|U|}\) 归一化与 RP/GL 一致。有限图、有限实场给每个 partition 严格正，空诱导图取 1；故任意删除集合的 \(R_C=\zeta_{V\setminus C}/\zeta_V\) 合法。一个集合是否在某个 current component 支撑中，不影响这个确定性有限配分比的定义。

对 APM5 逐 spin 求 Gaussian 密度，得到
\[
p_q(y)=\varphi_V(y)e^{-t\sum_iq_i/2}\zeta_V(\sqrt{tq}\,y).
\]
删除实验仍在同一空间，只把 C 内信号设为零，外部取诱导 Ising law；因此
\[
\frac{p^0_{C,q}}{p_q}=e^{tM_C/2}R_C,\qquad
E_{p_q}[R_C^2R_D^2]
=e^{-t(M_C+M_D)}\int(p_C^0)^2(p_D^0)^2p_q^{-3}.
\]
指数、两个平方和第三逆幂均正确。一个原 Ising 样本及一个共同实际输出贡献一个 \(p_q\,dy\)，不能拆成两个独立输出。\(q_i=0\) 时保留该坐标的纯噪声，所有对应因子相消；这不是删除物理源或更换观察实验。

这些有限 Gaussian 积分存在：spin mixture 只有有限个有限平移，分子与分母的指数包络至多产生有限线性指数，Gaussian 尾可积。既有有限 partition bound 也足够。此处没有维数一致性断言，后面的发散不与每个有限模型的有限性冲突。

### 4.2 完整 current union、重复根和原 Gram 正权

APM7 的 \(W_{xk}\) 是内部两条整数 current 的完整 union 连通权，第一源为 \(\{x\}\triangle\{k\}\)，第二为 vacuum。外部双 vacuum 恰给 \(Z_{V\setminus C}(0)^2\)，不能少一个平方。\(x=k\) 时奇源消去而 marked root 保留，特别 singleton 的内部权为 1。端点混合仍是原 \(w_xG_{xk}/F_k\)，没有随 field、观察率或被挑选 atom 改写 w。

APM8 与 RP2–3 相符：初始第四张量求和包括全部有序 \(k,i,j\) 和所有重合标签；\(-\kappa_4(X,s_k,s_i,s_j)=2f_kE_{Q_k}B_C(i,j)\) 给所述 \(T_0\)。均值保留在 HS 平方内，两份原 \(Q_k\) 的展开给精确 Gram 归一化。

零场 ferro 诱导域比较给 \(B_C\) 对称、entrywise 非负；不使用 \(B_C\succeq0\)。每个 active-root pair 都含 k，故 \(B_C(k,k)=B_D(k,k)=q_k\) 且 \(g_k(C,D)\ge q_k^2>0\)。存在 active root 时 \(T_0>0\)；无 active root 时不用比值。目标树族全部 w、q 正，所以完整目标 Gram 无此退化。后文零中心率仅是固定 ratio 的辅助计算，不定义该零率根的 normalized Gram。

## 5. APM9–11：两条实际质量比较逐式核查

### 5.1 共同删除坐标与条件 Jensen

关键前提是 \(E\subset C\cap D\)。保持同一 spin law，只改变 E 上观察率，所以实际外坐标边缘 \(p_R(y_R)\) 不变；这是原实验的边缘，不能与诱导删除实验混为一谈。两种分子因 E 内全部删除，均恰含独立 \(\varphi_E\)。于是积分 E 后留下
\[
\int\frac{\varphi_E^4}{p_q(\,\cdot\mid y_R)^3}
=E_{\varphi_E}\!\left[\left(\frac{p_q(\,\cdot\mid y_R)}{\varphi_E}\right)^{-3}\right]\ge1.
\]
这里似然比的 \(\varphi_E\) 均值恰 1，\(u^{-3}\) 在正域凸，Jensen 方向正确。不能把条件分母直接删掉或误作已归一化的 pair law。

辅助零率 channel 的实际全密度恰是 \(\varphi_Ep_R\)。从原 \(M_C+M_D\) 到辅助值减去 \(2q(E)\)，因此剩下的常数正是 \(e^{-2tq(E)}\)，不是 \(e^{-tq(E)}\) 或相反方向。\(t=0\)、空 E 或 E 上原率为零时退化也一致。APM9–10 全部通过。原 \(Q_k\) 由不变的 spin law 与 source 固定；率改变会影响 \(B_C,f,T_0,\Pi_0\)，本比较不运输这些 Gram 归一化。

### 5.2 两个诱导外域不变的相互作用改变

由 \(e^{\min V}\le E_\mu e^V\le e^{\max V}\)，原 prior RN 比在 \(e^{-\Omega}\) 与 \(e^\Omega\) 之间。对同一 Gaussian kernel 积分保留该点态界，故实际 output density 之比亦在同一区间。假设中的外域是**删除后的诱导模型**，不是原完整模型在外部 spins 上的边缘；添加中心内部边只改变后者的相关结构，不改变前者。

两份诱导外域不变，给 APM6 的两个 numerator density 原封不动；观察率相同，外部指数也不变。只比较同一个 denominator 的第三次幂，得到 \(e^{\pm3\Omega}\)。非负新增 pair coupling 总和 H 给 \(\Omega\le2H\)，于是 \(e^{\pm6H}\) 正确。连接 chain 的所有新增边都在 \(C_m=D_m\) 内，确实满足此条件。

APM11 未比较两模型的 current 权、Gram 权或 \(T_0\)。后续只用此式运输一个已定义的 fixed-pair integral，并在原连通目标图另验其支撑；没有跨模型偷带概率归一化。APM11 全部通过。

## 6. APM12–17：星形实际积分、严格增益与正率连续性

以下仍逐式独立核对候选全文，但不因重新推导而计作新发现：实际有理因子和正率连续性已见 KH5–6、§4；本节采用的是 v3 明示归属后的具体计算。

### 6.1 精确星形展开与实际符号权

树上叶相关为 \(\theta^2=1/4\)。中心场为零时，原叶边缘的二点项与被删中心后两独立叶模型分别给
\[
\zeta_V(0,h_1,h_2)=\cosh h_1\cosh h_2(1+u_1u_2/4),
\qquad
R_{\{0\}}=(1+u_1u_2/4)^{-1}.
\]
APM12 的分母来自原完整模型，不能因诱导外域两叶独立而把原两叶也独立化。

设 \(v=t/4\)。在给定原 spins 后，\(|N(v\sigma_i,v)|\) 的分布不依赖 \(\sigma_i\)，且 noises 独立，故两个幅度确为独立 folded \(N(v,v)\)，并独立于**整个**原 spin 样本。正负密度之比给
\[
P(\varepsilon_i\mid a_i,\sigma_i)
=\frac{1+\varepsilon_i\sigma_i\tanh a_i}{2}.
\]
对零场原二叶边缘平均，单项均值为零、二点均值 \(1/4\)，所以
\[
P(\varepsilon_1,\varepsilon_2\mid a_1,a_2)
=\frac{1+b\varepsilon_1\varepsilon_2}{4},
\qquad b=\tfrac14\tanh a_1\tanh a_2.
\]
四个 sign outcomes 分成两个 product 符号，各自总质量 \((1\pm b)/2\)。乘原 \(R^4\)，恰得
\[
\tfrac12[(1+b)^{-3}+(1-b)^{-3}]
=\frac{1+3b^2}{(1-b^2)^3}.
\]
没有 fair-sign replacement，也没有 pair-normalized amplitude 倾斜。APM13 中的三次幂是实际 law 已支付的抵消，不能换四次幂。

### 6.2 \(z(t)>1\) 的量词和精确上常数

每个固定有限 \(t>0\)，\(0<a_i<\infty\) 几乎处处，从而 \(0<b<1/4\)。有理式相对 1 严格增加。以 \(r=b^2\) 写，其导数为 \(6(1+r)/(1-r)^4>0\)，端点值为
\[
\frac{1+3/16}{(1-1/16)^3}=\frac{19\cdot256}{3375}=\frac{4864}{3375}.
\]
因此 \(1<z(t)\le4864/3375<\infty\)，t=0 则为 1。无需一个对 t 一致的严格 gap；后文固定 t 后令 m 增长，\(z(t)>1\) 已足够。APM14–15 的独立积分定义和全部量词通过。

### 6.3 恢复正中心率与实际连续性

APM9 对 E={0} 直接给 \(e^{-2t\epsilon}z(t)\)。对每个固定 \(t>0\)，总可取充分小且正的 \(\epsilon\) 使此值大于 1；需要有限适配时也可同时取 \(\epsilon\le1/2\)。该辅助观察率阈值不是最终树族参数的定义。

APM17 另外给了不用未知阈值的真实连续性。完整 star expansion 的
\[
A_*=1+u_1u_2/4,\quad B_*=(u_1+u_2)/2
\]
满足
\[
A_*^2-B_*^2=(1-u_1^2/4)(1-u_2^2/4)\ge9/16,\quad A_*>|B_*|.
\]
故对全部实 \(h_0\)，\(A_*\cosh h_0+B_*\sinh h_0\ge\sqrt{A_*^2-B_*^2}\ge3/4\)。这给确定性 \(R^4\le(4/3)^4\)。固定 spin 样本与 noises，在 \(\epsilon\downarrow0\) 时叶场不变、中心场几乎处处趋零，有限 partition 连续性加该支配即给原实际期望收敛。

这里是在**率参数 \(\epsilon\)** 上用共同 noises 耦合固定时刻实验，不把不同 t 共用同一个 Z 的样本曲线误称 Brownian observation。\(Q_0(\{0\})=(3/4)^2/F_0=9/32\)、\(F_0=2\) 与原完整端点 law 一致。零率只用于 ratio 连续性；每个 \(\epsilon>0\) 根 active。APM16–17 及未编号正权说明通过。

## 7. APM18–20：连通树、全正源和谱裕量

弱连接多星机制的先行归属为 KH8、§6。本节及后两节审的是 APM 的显式参数、全正等权源、适配/谱常数、精确原 Q 公式及其定量证明；不重复登记族原理为新成果。

目标图有 m 个中心、每中心两叶和 m−1 条中心 chain 边；共 3m 个顶点、3m−1 条边，连通无环。所有实际存在的边耦合正且有限；m=1 时没有 chain 边，也无遗漏约束。全源 \(w_i=1\)，叶率 \(1/4\)、中心率 \(1/(4m^2)\) 全正，不删物理源或观察坐标。

\(a_m=\tanh(1/(16m^2))\le1/16\)。树的唯一 path product 给：

- 从中心 \(c_r\) 看第 s 个 block，总相关为 \(2a_m^{|r-s|}\)；故 \(F_{c_r}=2S_r\)。
- 从一叶看本 block，总相关为 \(1+1/2+1/4=7/4\)；看每个其他 block，总相关为 \(a_m^{|r-s|}\)；故 \(F_\ell=3/4+S_r\)。

两侧几何和 \(S_r\le1+2\sum_{d\ge1}a_m^d=(1+a_m)/(1-a_m)\le17/15\)。乘实际率，中心得 \(17/(30m^2)\)，叶得 \(113/240\)；二者均不超过 \(17/30<1=w_i\)。所有原适配都已支付。

谱界用全观察矩阵，不是删去低率中心后的子矩阵。取 \(v_i=1/\sqrt{q_i}\)，因为本例 w=1，
\[
\frac{(Av)_i}{v_i}=q_i\sum_jG_{ij}=q_iF_i\le17/30.
\]
对任意实 x 用
\[
2|x_ix_j|\le(v_j/v_i)x_i^2+(v_i/v_j)x_j^2
\]
并对称求和，得 \(|x^{\mathsf T}Ax|\le(17/30)\sum_i x_i^2\)，因此 \(\rho\le17/30\)。没有把 entrywise 界当成 PSD 删除序，也没有把 q 当概率权。总观察率 \(m/2+1/(4m)\) 发散，与固定谱界兼容；选中集合内部率恰 \(1/(4m)\)。APM18–20 及 APM1 的常数通过。

## 8. APM21–22：原 current 支撑、完整计数与正 Gram atom

对树上原 endpoint channel，第一 current 的 parity 在唯一 endpoint path 奇、其余偶，第二 current 全偶。奇边必进 complete union。偶边两份 current 都为零的条件概率是 \(\cosh(J)^{-2}\)，因此 union 开率为 \(\tanh^2J\)；各 off-path edges 独立。这是完整两-current union，不能换成一条单 current 的奇路径。

若精确组件是全体中心 \(C_m\)，source endpoint 必在中心；叶 endpoint 必强迫对应叶在组件，贡献为零。对 \(x=c_j,k=c_1\)：

- 原端点权为 \(a_m^{j-1}/F_{c_1}\)。
- j−1 条中心 path 边强制在内。
- 剩下 m−j 条中心边需以 off-path 开率 \(a_m^2\) 全开。
- 全部 2m 条叶边需以概率 \(3/4\) 全闭。

相乘得到 \(a_m^{j-1+2(m-j)}=a_m^{2m-j-1}\)，再对全部 j 求和，正是 APM21。该式保留 repeated-endpoint j=1；m=1 的指数为零，恢复 \(9/32\)。没有少算 unforced 中心边、漏一个叶边或遗漏外部已求和 current。每个有限 m 有 \(a_m>0\)，所以总和严格正。

删除所有中心后，诱导图中的全部叶独立；原图同 block 两叶相关仍为唯一 path product \(1/4\)。加权后两个有序 off-diagonal 条目各为
\[
\sqrt{1/4}\,(1/4)\sqrt{1/4}=1/16.
\]
共有 2m 个这样的有序条目，故
\[
\tau_{C_m}=\|B_{C_m}\|_{\rm HS}^2
\ge2m(1/16)^2=m/128.
\]
此处只取一个合法非负平方子和，其余跨 block、中心行等条目不需丢失身份，也不用声称等号。\(C_m=D_m\) 使 Gram 因子恰为该 HS 平方。

结合 \(f_{c_1}^2=\epsilon_mF_{c_1}^2>0\)、有限正 \(T_0\)，得到原 \(\Pi_0(c_1,C_m,C_m)>0\)。没有只证任意固定 mark 的 ratio 后冒称它属于原 Gram 支撑。APM21–22 全部通过。

## 9. APM23：两次比较合成及每个固定正时间的极限

第一步只为比较 integral，去掉中心 chain 形成 m 个独立 star。删除 \(C_m\) 的诱导模型在连接前后均为孤立叶；APM11 可用。加回相互作用总量为
\[
H_m=(m-1)/(16m^2)\le1/(16m),
\]
因此原目标质量至少为 product-star 质量乘 \(e^{-6H_m}\)。

第二步只在该 auxiliary product model 使用 APM9，把共同删除的中心率置零，代价 \(e^{-2tM_{C_m}}\)。此时 original spin blocks 独立，完整实际输出密度按 blocks 因子化；每个 block 内仍是**同一个输出给两个相同 C**。故 pair integral 的积恰为 \(z(t)^m\)，不是两个独立观测的乘积。

\(C_m\) 在 disconnected auxiliary graph 未必能是一个 root component，不妨碍它的有限 \(R_C\) 定义；该处没有构造辅助 \(Q_k,\Pi_0\)。原连通图的权重已经在 APM21–22 独立验正，两项比较没有 transporting 该权重。

所以
\[
e^{-6H_m-2tM_{C_m}}z(t)^m
\ge e^{-3/(8m)-t/(2m)}z(t)^m,
\]
常数和不等式方向与 APM23 一致。对任意预先固定有限 t>0，
\[
m\log z(t)-(3/8+t/2)/m\longrightarrow+\infty.
\]
所有目标参数先按 m 显式给出，均不依赖之后选择的 t。没有把 t=0 的曲率当作统一余项，没有交换 m 极限和 t 微分，没有使用极限 \(\Pi_0\) 或 infinity coupling。也没有证明 t 随 m 一起趋零时的统一发散；正文未声称这一更强量词。APM2、APM23 和逐 pair 局部有界上界的反证结论通过。

## 10. APM24 与未编号曲率说明：继承计算范围正确

GL7 的 actual innovation SDE 在固定 pair 上的 drift 为
\[
S\{\|d_C\|^2+\|d_D\|^2+4d_C\cdot d_D-M_C-M_D\}.
\]
交叉系数 4 来自共同 innovation 的 quadratic covariation。t=0 时 \(d_C=d_D=0\)；均值差的初始 diffusion 矩阵分别是 \(B_C,B_D\)。因此初始 K 项期望的一阶导数是
\[
\tau_C+\tau_D+4\langle B_C,B_D\rangle_{\rm HS}.
\]
对实际期望再微分一次，前一阶 \(-(M_C+M_D)\) 再乘同一负常数，给 \((M_C+M_D)^2\)。APM24 的三个初始值及系数均正确。所需有限右导数由有限 spin 指数包络与 Gaussian moments 支付，不要求整个观察时间 Taylor 级数收敛。

辅助零中心率 star 仅两个加权叶 off-diagonal 为 \(1/16\)，所以 \(\tau_C=1/128\)、M=0。C=D 时二阶导数为 \(6\tau_C=3/64\)，Taylor 的二分之一系数给 \(3/128\)，与正文 \(z(t)=1+(3/128)t^2+o(t^2)\) 一致。这里没有形成 inactive-root 的 \(\Pi_0\)。

GL12 的显式陈述虽为平均式，其证明先给 fixed-pair SDE 与初始 variations，故 APM 作为直接 fixed-pair specialization 继承恰当。MC2–3 的定向原文也确实已有 quotient generator 和完整 Gram mass balance。APM 未把它们重新归为新生成元定理，未采用 MC9，未用 GL13 的初始平均曲率充当正时间上界。

## 11. APM25：森林完整平均没有被该 atom 反例推翻

本人完整读取并核对 GL 的 forest 证明，必要步骤如下。固定原 endpoint channel，强制 path P 不变；每个 off-path branch 的初始开率为 \(p_e=\tanh^2J_e\)。以其真实 hanging subtree partition \(z_v\) 和 mean \(m_v\) 写 branch sum，
\[
K_v=(1-p_e)z_v^2+p_e\prod_wK_w.
\]
精确 tree spin sum 给
\[
z_v^2(1-m_v^2)=\prod_w z_w^2(1-\theta_{vw}^2m_w^2),
\]
归纳即得 \(K_v=z_v^2(1-p_em_v^2)\)，倾斜后 normalized branch 开率为
\[
p_e(h)=\frac{p_e(1-m_v^2)}{1-p_em_v^2}\le p_e.
\]
所有分母在有限 field/coupling 下正；用共同独立 uniforms 得 inclusion coupling。该归一化仅处理 endpoint channel 的相对分布，原倾斜总质量另为
\[
\eta_{xk}(h)=\operatorname{Cov}_h(\sigma_x,\sigma_k)/G_{xk}\le1.
\]
树上 cavity regression slopes 各不超过 \(\theta_e\)、根 variance 不超过 1，支付这一质量；重复根用空 path 与根 variance。随后按不变的原端点权 \(w_xG_{xk}/F_k\) 混合，得对全部非负 increasing marks 的 GL18。既未把 subprobability mass 当 1，也未换源。

树上固定初始矩阵条目恰为
\[
B_C(i,j)=\sqrt{q_iq_j}G_{ij}\,
1_{\{C\cap[i,j]\ne\varnothing\}},
\]
重复 path [i,i]={i} 也包括。它们是非负 increasing marks，所以
\[
0\le U_k(h):=E_{Q_k}[R_C(h)^2B_C]\le U_k(0)
\]
entrywise。按同一 h 完成两个原组件和，才得到
\[
E_{\Pi_0}R_C(h)^2R_D(h)^2
=\frac4{T_0}\sum_kf_k^2\|U_k(h)\|_{\rm HS}^2\le1.
\]
最后对**一个原实际输出**积分，得每个有限时间的 \(\mathcal L(t)\le1\)。此论证无需 adaptation 才成立；adaptation 另用于数值初始费用。本票没有把它误作逐 pair 比较或 \(\mathcal L'(t)\le0\)。

这也解释为何单个正 atom 质量可发散：完整正平均保留了该 atom 的原微小权重。正性只保证可用于反驳“所有 pair”命题，不保证在原 \(\Pi_0\) 下有一致质量。APM 不曾证明该 atom 权重有正下界，也没有用它声称平均发散。

已读 FC §10、匹配审票 §§11–15 和完整作者接收，确认其扩展图类为边、三角和 chordless 四环按单顶点拼接的有限图；一般更大二连通块及三维 box 不在内。本票本身不重新审 FC1–49 或 TG 全部拼接证明；APM25 所需树结论已经由上面的直接 GL forest 范围核清。APM 的 FC 补充是准确的已审范围说明，不被当作一般图证明。

## 12. 量词、原问题与没有支付的事项

本票采用下列严格区分，无需数学改稿：

1. **“原 pair”指原 law 与原权重。** 构造的 finite graph、全源 w 与率 q 确实按 APM18 明示选定，其 \(Q_k,\Pi_0\) 均由这些原输入生成，之后不倾斜端点权。它不是在固定三维临界格点上找到的 pair。
2. **适配率类不等于原 lattice 的比例率处方。** 本例 w=1，而 m>1 时中心率与叶率不同；该族在 APM1 的一般 finite adapted rate 类内，并未满足原 Gaussian 路线另有的 \(q_i=w_i/\lambda_R\) 共同比例形式。故反证结论限于正文已写出的 APM1 类，不自动否定该更窄处方。中心 chain coupling 随 m 变小，也不是全部边固定 \(\beta_c\) 的三维原态。
3. **正内部率不等于内部率有统一下界。** 每个有限 m 的中心率正、source 为 1、root active；极限内部总率可趋零，完全在本定理量词内。没有把一个 rate=0 的 normalized root 当作极限对象。
4. **一般图完整 \(\mathcal L\) 仍未解决。** 该族的完整 \(\mathcal L\le1\)，一般图的 APM3 既未由本文证明也未被本文反驳。按 \(\tau_C,\tau_D\) 的逐 pair bound、它们在原 Gram 下的指数矩或其他 signed cancellation 均未给出。
5. **固定 \(B_C\) 与 moving \(H_C\) 不同。** 同一期望中的 posterior covariance/score 组合、原完整第四 tensor、原正四点幅度均未由单对反例或 forest fixed-mark 界支付。也不撤销其他已在自身前提下证明的树上 tensor 或 fixed-R 结果。
6. **没有原尺度场结论。** 原题依旧要求同一固定 \(c>0\)、\(\Delta\in(1/2,1)\) 的纯幂规范，全正实 mesh 无子序列的同一极限场，全部实 Schwartz 混合矩、非 Gaussian、完整 scalar OS/clustering、光滑分离 Schwinger kernels、规范二点函数及含 SCT 有限定域的完整 Möbius covariance。本 APM 没有完成其中的合取目标。完整正 Gaussian 是当前选定探针，不缩减原题的全部 Schwartz 要求。

正文 §1、§6–8 对上述剩余边界的说法与其有限结论一致。第 2 项是对“under APM1”精确范围的接收说明，不是要求作者补一个不同率处方的新反例，更不是将原问题改写为此有限图任务。

## 13. APM1–25 逐条覆盖及全部未编号说明

| 编号 | 本票核查位置与结果 |
|---|---|
| APM1 | §7：全正源、原适配、全矩阵谱界，常数 17/30；通过 |
| APM2 | §§8–9：每个有限 m 正原 Gram atom，q 内部量趋零，固定 t 发散；通过 |
| APM3 | §§1、11–12：精确平均问题保留，未声称被反驳；范围通过 |
| APM4 | §4：任意删除集合有限正 normalized ratio，包括辅助无 component 支撑集合；通过 |
| APM5 | §4：一个原 spin 样本、全空间实际 Gaussian channel、零率嵌入；通过 |
| APM6 | §4：两个外域平方、共同输出第三逆幂与指数；通过 |
| APM7 | §4：完整 source-plus-vacuum union、外域平方、原端点权和重复根；通过 |
| APM8 | §4：原有序 tensor、mean inside square、正 Gram 与 raw-zero 规范；通过 |
| APM9 | §5.1：E 必在共同删除集，正确指数差和比较方向；通过 |
| APM10 | §5.1：条件 likelihood 的均值 1 与 inverse-cubic Jensen；通过 |
| APM11 | §5.2：诱导外域不变、原 prior/output RN 与 3Ω/6H 常数；通过 |
| APM12 | §6.1：原 star partition 和诱导独立叶 ratio；通过 |
| APM13 | §6.1：原 folded 幅度、相关 signs、四个 outcome 全计数；通过 |
| APM14 | §6.2：原产品幅度积分；v2 排版修复原样保留于最终 v3，数学通过 |
| APM15 | §6.2：每个固定 t>0 的严格 gap、4864/3375 与 t=0；通过 |
| APM16 | §6.3：正中心率比较和小正率的存在；通过 |
| APM17 | §6.3：确定性 field envelope、实际率耦合与支配收敛；通过 |
| APM18 | §7：连通 finite tree、显式全正 w/q、原 k/C/D；通过 |
| APM19 | §7：所有 block 的 path products 与 S 几何和；通过 |
| APM20 | §7：中心/叶适配和 weighted Schur 谱界；通过 |
| APM21 | §8：原端点和、forced/off-path/closed 全计数、m=1 与重复根；通过 |
| APM22 | §8：两个有序 leaf entries、m/128 下界、完整正 Gram atom；通过 |
| APM23 | §9：原目标→辅助 product→零中心率的两次比较、固定 t 极限；通过 |
| APM24 | §10：已有 actual innovation、共同噪声系数和有限初始导数；继承通过 |
| APM25 | §11：forest subprobability、原 source 混合、完整 Gram 同输出平均；继承通过 |

未编号文字也已核对：首段作者与非盲角色披露；不替代原法则的 auxiliary experiment；有限积分类与 raw-zero 边界；star 的额外连续性和正 singleton；q 非概率权；全时间独立的显式参数；生成元去重与曲率非统一余项；原权很小与 typicality 的区别；FC 扩展图类；来源阅读自述、程序使用披露和未采用 correction；KH 后冻结查重、历史共作者接收、逐项增量与形成说明；最终受审范围及另存作者接收要求。上述内容没有被只看编号表代替。

## 14. 程序、保护范围与交接

作者 §8 明确披露此前有固定 field 的探索程序及 822 个检查，且不将其作为实际 Gaussian integration 或 APM9–23 的证明。本票未运行或复核该数学程序/输出，故不独立认证该诊断数量、覆盖域或“未发现反例”的统计；这些不是本票通过新定理的前提。作者对数学 exploration 与行政 hashing 的区分正确，未将前者伪称纯 provenance。

本独审没有运行数学程序、数值积分、扫描、CAS、随机模拟或 inherited helper。Python 全部经 uv run --no-project python，只用于原始文本显示、bytes/LF/SHA256/Git blob、CR 定位、完整版本差异、陈列块相同性和原嵌入 body 字节核对；这些不充当证明证书。GitHub 调用全为只读固定来源/目录/blob 获取。所有比较、星形积分、计数、常数和极限均按本票的解析推导逐式检查。

本审查唯一新增写入为本文件。v1、作者另建的 v2/v3、全部 peer 缓存、已有 SOR、既有 intake、own repo snapshot 及任何 remote 均未修改；AGENTS.md 未改、AGENTS2.md 未读，未打开未审 size/core 或新 joint 候选。写毕后完整实际回读本票并重核 v1/v2/v3 及直接来源身份，在交接消息给出本票完整 bytes、LF、SHA256 和 Git blob；本文件不嵌入自身最终 hash。未冻结草稿不是先前独审票；本次只有这里交出的一个最终版本。

**最终结论：一张完整 APM 非作者 PASS，精确绑定冻结 v3；数学不需修订。** v1→v2 的唯一 CR 排版转换及 v2→v3 的归属/来源修订均已实际核对；KH 已有的星形和弱连接机制不计新成果，APM 的相对增量和其一般 adapted rate 范围按 §§1、3、12 采用。作者仍须实际全文读取这份最终审票并另存接收，不能将预先的期待当作实际接受；root 后续采用也不增票。原三维非 Gaussian 共形标度极限完整目标保持 **OPEN**。
