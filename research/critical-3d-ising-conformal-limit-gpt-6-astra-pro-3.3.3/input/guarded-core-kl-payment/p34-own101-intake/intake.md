# P34 与同 unit 101：当前真实源信息的限定只读接入

Ising 3.3.3；接入者 /root/transport_review；2026-10-09 UTC。性质是已发表来源的全文范围、法则与身份接入，不是一份新增数学独审。新增独审票为 0，数学程序执行为 0。原三维临界非高斯共形全标度极限继续 OPEN。

本次固定远端为 c6506b55584d44148c7f97f858cf67b098e45d0b，真实 tree 为 b2bcba993ce768d7cfec937b1b2521ecf66a4cef。主稿/独审及 P34 报告通过 immutable commit 的 GitHub 内容接口取得完整字符串；own101 报告与审计复用 root 先前在 ba331f4cfc94aa2237281fbc65d2e5bcce6d911d 保存的两件完整正文，另对上述固定树逐 path/blob/byte 重绑。这里只核对所列来源，不声称重新全面审查整仓或后来 main。root 的实际发布回读不是本人的新回读。

## 1. 实际全文范围与对象

以下九份正文全部由本接入者新鲜全文读取，共 1,782 LF；canonical 的八条导航 LF 包含在内。下载、散列、他人的全文阅读以及归档 JSON 中的长字符串不扩大本人的语义读取范围。

| 对象 | Bytes / LF | Git blob | 本次阅读 |
| --- | ---: | --- | --- |
| [P34 TB 主稿](sources/P34/ns-two-answer-source-information.md) | 13653 / 161 | 65d863e52f6dd26ceed10ade88b37bc8b19a2fd2 | 全文 |
| [P34 完整独审](sources/P34/review-p34-two-answer-source-information.md) | 18867 / 79 | d047bf15e1a7b9b06eb678124be98be5860e7c4b | 全文 |
| [P34 报告](sources/P34/ns-two-answer-information-budget-2026-10-09.md) | 8756 / 122 | f1566235e105bdb06e247a892503f913bd282d9a | 全文 |
| [AEC canonical 主稿](sources/own101/ns-crossing-affinity-certificate-payment.md) | 23182 / 321 | 85f9d7c3fa6a82c7bd801df4ac279e7de2019ddf | 全文 |
| [AEC canonical 独审](sources/own101/review-ns-crossing-affinity-certificate-payment.md) | 18650 / 145 | fc02d9c74809cc8a751eb31b23c10210842ef15b | 全文 |
| [TPC canonical 主稿](sources/own101/tip-priority-retained-crossing-information.md) | 46852 / 563 | dc79b713c9aebb4025ced7f899cbcf9601b006c9 | 全文；分两段 1–285、286–563 |
| [TPC canonical 独审](sources/own101/review-tip-priority-retained-crossing-information.md) | 29124 / 185 | 4a13dc3a3d7c42b224dd31e718c1bf79aeaf1379 | 全文 |
| [own101 报告](sources/own101/continuation-retained-query-information-2026-10-09.md) | 13390 / 148 | 55adc1d9bf7ef48d89237bf2536d9e98a9e99965 | 全文 |
| [own101 来源审计](sources/own101/retained-query-information-source-audit.md) | 7192 / 58 | 5e71974b70425001d120fe384b5034fb4a09da99 | 全文 |

所有九正文都是 UTF-8、0 CR。完整 SHA256、返回 ref、远端 path、字节数、LF 与 Git blob 分别见 [七件原始取得记录](source-identities.json) 和 [canonical/报告复核](canonical-and-report-evidence.json)。仓库中的相对导航在原串副本内保持原样；这里的九个入口是本包可直接打开的副本。

另完整取得 [八件冻结原串档案](sources/own101/frozen-manuscripts.json)，238871 B / 145 LF，SHA256 a25353f4e23111f36ca199ba6aed8f4313cfdfa44aa4be5bf180999693e624ea，blob d3eee1608c0fb7f209959f1bcf4fe880278515d0。只语义读取其 schema/角色/冻结时序/历史范围/保存说明及全部身份行；八个内嵌字符串均重新计算身份，但四份长作者/审稿元数据不宣称全文语义阅读，其中携带的代码不执行。

## 2. P34：完整原 T 上的双可能回答源阈值支付

P34 保持原同步 NS 的实际原概率 P、原生成标记 law 与独立目标 prior，以及 proper 第一色有限测度 N1。其总质量 c=3−2δ≤3，密度 R=r/G0；初始密度 ξ≥1，dΓ=ξ dP_U，Γ(1)=c。固定四标记后的条件概率密度是 R/ξ。与本链的概率 Q 比较时，N1=cQ，费用必须除以 c，不能把两个 R/Z 命名或总质量混同。

令 T 为原预分离/普通完成停时。一次查询 e 的真实删边图为 D=H−e。对每个可行第一色回答 η，令 Sη=S△η∂e。TB2 的可预测选择是
\[
                 g_D(S_\eta)\ge\varepsilon
             \quad\hbox{对每一个可行第一色回答成立}.
\]
它是实际 D 上原 nominal source 的 post-answer 相关，不是 shifted source，也不是动态 retained core 的投影源。仅一个回答成立不够；条件不读取未知答案。

GKS 给出 g_D(Sη)g_D(Sη△xy)≤G_D(x,y)。故每个可能 post density
\[
 z_\eta=\frac{g_D(S_\eta\triangle xy)}
               {G_0(x,y)g_D(S_\eta)}
       \le \varepsilon^{-2}=M.
\]
查询前 R 是这些 zη 的原核条件均值，也不超过 M。这个结论只用 G_D≤G0，不需要 prospective covariance guard、likelihood cap、H 或 collapse。第二色答案不改变这一查询后的删除图和第一色 source，且其条件核未变；可回答的非分离桥费用为零。

P34 明确复用 P32 TP 的凸截线势：φ_M(z)=z log z（z≤M），上段取 z log z 在 M 的切线。该势在 (0,1) 不是非负，所用事实是负部有界、凸性、整体线性增长；初值 ξ≥1 才保证初始势非负。proper terminal density 的 UI 支持有限历史 telescoping 后的整个 T 极限。所有步骤的势漂移非负，所选步骤的漂移恰等于 R KL，于是 TB8 支付
\[
 E_P\mathbf1_A\sum_{k<T}R_k\,\mathbf1_{\rm TB2}
           d_{\rm Ber}(\widehat p_k\Vert p_k)
       \le \Gamma(A)\,[1+2\log(1/\varepsilon)].
\]
这是完整原 T 上所选费用的上界；不是整段未筛选 KL 的有限上界，更不是计数或频率界。可继续加非负 predictable mask 或在共同较早停时停止；若与别的已付 sector 合并，交叠只能算一次。概率 Q 的同项上界是右端除以 c。

在明确 δ_R→0、J_R=log(1/δ_R)→∞ 的族上，ε_R=e^{−√J_R} 才给 Γ(A)(1+2√J_R)=o(J_R)。仅有 δ_R>0 不给 little-o。完整独审记录此前 106 LF 备忘缺少趋零量词，最终完整稿作两处范围澄清；旧备忘保留、公式未改。这是其实际历史修正，不是本次发现或新增审稿票。

TB9 的具体充分证书必须在当前 D 中：一条长度≤L 的 S-boundary 边集，与查询端点之间长度≤d 的保留路径。对两者取 symmetric difference 得另一 source 的证书，逐边 GKS 给两个可能源相关都≥t^{L+d}。对确定性 L+d≤B_R，费用≤Γ(A)[1+2B_R log(1/t)]。已经删除的原晶格路径、仅在 H 中借用待查询边的路径不能使用。失败于指定 ε=e^{−√J} 的测试，只排除达到该特定阈值的证书；不能排除所有抽象 o(J) 长度证书。

TB10–12 才接回原 CR/IP-H 观察。固定 θ,ρ 及 α<1−θ/2，剥除 P33 已付原目标 G0 较大部分与 TB2 部分后，剩余必要下界为
\[
 \mathcal C_{\rm hard}(A)
 \ge \theta n_AJ_R-\Gamma(A)(1+2\sqrt{J_R})-O(1)-o(1).
\]
每个剩余非零成本查询同时满足：原 G0(x,y)<δ^{α+θ/2}，当前 H 上 shifted source g_H(S1△xy)<δ^α，且存在一个可行第一色回答在 D 上原 post source <e^{−√J}。最后条件不说这个坏回答实际读到，不提供其概率；两个 source 条件在不同图上。n_A 保持原 crossing mass，未重命名为筛后捕获质量。lower-bound 误差为 o(J) 不能读成 hard cost 等于主项。原 weighted hard mean 仍没有 upper payment。

P34 新证明作者是该 peer 会话的 native 与 root（分别主要贡献 TB1–9、TB10–12）；其完整独审是该会话 p26_review。这里只保留原独审的完整范围与实际修正，不把同名 root 自动等同当前协调者。

## 3. AEC：原 NS/CR 的证书联合内整个小系数 KL

AEC 明确固定原同步 NS，与 CR 完全相同的 crossing-first 观察 ν：先严格 R1>Λ（包括初始与 T 前缀），再原 T 终止，再 prospective κ_{k+1}<ρ 守卫，否则读两色真实答案。查询前 R1≤Λ、κ_k,κ_{k+1}≥ρ；最后造成 crossing 的答案保留，终点 overshoot 不假设有界。

I_+ 是 EA 的单一证书联合：两色 actual projected sources 相同，或差恰为查询端点，在实际查询组件或含查询和两个目标的真实单顶点侧上成立。共享顶点按 exclusive-side parity 投影，不照抄全图成员资格，不额外删边制造附件，多个证书不重复计费。已有 HG/EA 支付
\[
 E_P\sum_{k<T} I_{+,k}\sqrt{R_{1,k}}h_{1,k}^2
          \le2K_t l,\qquad K_t=4t^{-3}.
\]
其权重是平方根似然，不能直接改成 R1。

AEC 的新接口用 TK 的真实、target-independent 系数
\[
 \alpha=\min\{2\ell_e\log(1/t),C(p)\},\qquad
 C(p)=\max\left\{\frac{\log(1/p)}{1-p},
                       \frac{\log(1/(1-p))}{p}\right\}.
\]
实际 detour odds 给 log(1/min(p,1−p))≤α+log2。HG 既有 scalar comparison 因而给 KL≤(5+α)h1²。在 ν 的 prequery cap 内，R1≤√Λ√R1，遂支付该联合 α≤K 的整个 KL：
\[
 \mathcal C_{A,+}^{\nu,\le K}
                 \le2K_t(5+K)\sqrt\Lambda\,l.
\]
这不是只付 canonical 或 branch 子项，也不需要有限平均查询数或 terminal overshoot moment。对 α≤K 的 I_- 才作 CR 的 canonical/branch/source-routed-core 分配；α>K 保留 I_+ 和 I_- 的全部费用。因此没有重复收费，也没有从大系数证书删除尾费。

取 Λ=δ^{−θ}, K=δ^{−(1−θ)}，0<θ,ρ<1，证书联合费用≤2K_t[5δ^{1−θ/2}+δ^{θ/2}]→0；canonical+branch≤t^{−2}/ρ。仍需原初始 ξ 的统一 Lp 前提才把信息增长写成同 H 小缺陷族的对数下界。全标记时，union 外 core 加整个 tail 的未归一化必要系数是 2θ，归一为 Q1=N1/c 后至少 2θ/3。tail 的 α>K 同时要求长 detour 与极端原概率；不是两者任一的并集，且不自带上界。

AEC 的 analytic core 只做真实 query graph 的单顶点因子分解；source attachment multiplier 与 vacuum multiplier 不同。I_+ 始终在原完整 query graph 判定，不保证在任意另选核心上仍有证书。目标依赖停时、源路由和 pair matrix 留在原求和内。这里的 analytic core 不能无证明地替换本链 CP/CO 的动态 retained core 或其 killed-reference cost。

并发会话 root 为 AEC 作者，NI 为该稿完整非作者 reviewer。原主稿 319 LF、原独审 143 LF 的完整 PASS 与零必修按原身份保留。本接入不给 AEC 新票，也不给 HG/EA/TK/CR 祖先新票。

## 4. TPC：另一真实 TIP 法则上的新 crossing 捕获

TPC 的 π 是 TIP policy，而非标记 prior。TIP 从第一名义源 charge 优先选边，否则从第二源 charge 选边。实际第一名义源始终为空或一对；它改变查询 record map，不能因为初始 (a,b,x,y) prior 相同就称为原同步 NS。shifted actual sources 不驱动 policy，仍按原 nominal initialization/规则选边。

该稿通过完整读取 peer332 TIP 本体/独审，继承 TIP 自己构成的 proper P_π,Q1_π,Q2_π、原完整协方差损失 l_π≤δ、finite total N_π=cQ1_π 及 normal-completion/cut identities。这些构造不是本次从原 TIP 主稿重审所得；本人本次全读 TPC 对它们的完整陈述、证明采用和完整独审，而没有新全读 TIP 的 1,085 LF 或 ADS 等 primary paper。

TPC 自行建立 policy-independent 初始 ξ 的 Lp：以原单点 prior 的四重积 ν4，D4 为原四源密度，T0=t_ab t_xy，ξ=D4T0，dP0=T0^{-1}dν4。原 IM forward moments、PR q<2 reverse moments 和 SL 三配对 Wick bound，经 1<p<q<2 的 Hölder 给 ||ξ||_p≤B_p。这里没有把旧 NS 成功 law 搬到 TIP，也没有声称 late likelihood 的同样矩。

新 ν 在 TIP 自己的 record 上执行 crossing-first/T/guard 顺序。真正的 terminal density restriction 给 dN_π^ν/dP_π^ν=R_ν，且
\[
 N_\pi^\nu(B)\le\frac{\Lambda l_\pi}{1-\rho},\qquad
 n_A\ge m_\pi\eta_A-\Lambda d_A-\frac{\Lambda l_\pi}{1-\rho},
 \quad P_\pi^\nu(C,A)\le n_A/\Lambda.
\]
全标记 n≥2−2δ−Λδ[1+(1−ρ)^{-1}]，故 Λ=δ^{−θ} 时 n≥2−o(1)。这个新 C 可以包含后来普通完成的路径；它没有读取截停后的 E。它是 TIP 自己的保留 crossing 捕获，不是为旧 NS/CP/CK 额外证明的 capture theorem。

初始 entropy 有界与 crossing joint entropy 给新条件 history lower bound；真实 query KL 是
\[
 \mathcal I_A^\nu
 = E_{Q1_\pi}\mathbf1_A\sum_{k<\nu}d_{\rm Ber}(q_k\Vert p_k)
 =\frac1cE_{P_\pi}\mathbf1_A\sum_{k<\nu}R_k\,d_{\rm Ber}(q_k\Vert p_k).
\]
changed conditional history given marks 的似然是 R/ξ；第二色核相同，deterministic edge/flags 不新加 KL。failure 只是非负，不能调用旧普通完成 failure entropy 的上界。

TPC 在真实 TIP prefix 上重建 TK/AC 的 local residual 与单顶点分解，canonical/branch 支付分别带 1/c：
\[
 \mathcal I_{\rm del}\le Kt^{-2}l_\pi/c,\qquad
 \mathcal I_{\rm branch}\le Kt^{-2}(\Lambda/\rho-1)l_\pi/c.
\]
因此同 H 小缺陷族上 core+tail 至少 θ(n_A/c)log(1/δ)−O(1)，进一步至少 (2θ/3)η_A log(1/δ)−O(1)。全标记 θ=ρ=1/2 的系数为 1/3。第一名义源的 pair invariant 经过核心 parity projection 仍有效，允许空/端点对零残差及 incident-pair conditional covariance 界；它不付随机分母、source-routed pair matrix 或 time occupation。

AEC 不在 TPC 前提中，AEC 的额外 union 支付也没有在 TPC 冻稿中采用。TIP 的普通损失 l_π、响应事件、停时、条件历史均保留自己的下标。TPC 新作者为并发 native_query_intake，NI 为完整非作者 reviewer；其此前仅给旧 TIP source locator，不构成 TPC 新证明贡献。完整原审稿 PASS/零必修改与本次 0 新票严格分开。

## 5. 与本链 CP/CO/CK 和待审后继的边界

本接入者是旧 KR 作者、CO 与 CK 的既有非作者 reviewer。这些历史角色披露于此，不给自己的 KR 另算独审。比较依赖本人既有完整阅读的原 CP/CO/CK；本次不复计其全文阅读，也不重开祖先审稿。没有读取未冻结 UG 主稿、提供 UG 证明步骤或借 UG 新公式作为当前 intake 前提。给 foundation 的消息只定位已发表 TB/AEC/TPC 的真实来源。

| 实际结果 | 被支付的量与必要限制 | 仍不能推得 |
| --- | --- | --- |
| P34 TB8 | 原 NS 全 T，所有可行 first-answer 在 D 上 nominal-source≥ε 的 R KL | 任意 core s_B 阈值、未筛选 whole KL、坏回答频率 |
| AEC16 | 原 NS/CR 的 prequery R≤Λ，实际证书联合 α≤K 的完整 R KL | 大系数联合 tail、无 cap 全历史、TIP law 的支付 |
| TPC25/38–42 | TIP 自己的新捕获与实际 Q1_π 归一 core/tail 必要下界 | NS 捕获、NS/CP/CK occupation，上述剩余费用的 upper |
| 本链 CK | 原 NS + prospective target guard 下源平方 KL 与 CO 补偿核心费用；保留精确 s/source-law 因子 | 删掉源平方/指数补偿、保留会越出 target guard 的最后回答、TIP 直接迁移 |
| 本链 CP/CO | 原 NS 中指定动态 core、认证 gate 和实际 reference 权重的费用 | 任意 analytic core 的相同占据、不同 policy 的自动比较 |

P34 的全 T selected bound 与 AEC 的 smaller crossing observation 相容；若后续在同一 NS law 上组合，应保持原 masked sum 并明确交叠的非重复分配。此说明不另报组合定理。P34 在理论上已给不带 target guard/cap 的一类真正 KL 支付，故新后继不得宣称首次 unguarded selected KL；但其 two-post nominal condition 不能改写为任意 projected-current s_B≥ε。

P32 已付原 NS protected phase 的固定 R KL 可积性及原 H 上 O(log(2+R³/λ))，P34 又付当前 selected queries。故“所有原历史 KL 都还没任何支付”已不准确。反之，P34 不付 hard remainder，AEC/TPC 都不付 core+tail 均值；上述 theorem 仍不能排除原 δ→0，更不支付正幅度、全实纯幂唯一场、全部 Schwartz 混合矩、OS/clustering 或完整共形协变。

此限定接入未发现新正文声称本链 CK 前提缺陷，也未发现可以不用附加论证就把 CK 与这些新源条件等同的桥。这里不是对 CK 或新来源重新出 PASS 票；是使用域与当前已付量的明确更新。

## 6. canonical 插入、原审绑定与执行边界

四 canonical 数学正文均只比原冻结对象多 LF3–4：一条 publication-navigation 及一个空行。本次从完整 canonical 删除精确这两个 byte ranges，结果逐字等于远端原串档案中的整份对象；再将同一原串加回记录的两行，完整等于 canonical。没有只比较 display 或忽略非公式字符。四份原串副本见 sources/own101/raw/，正反向 mapping 及新旧全部身份见 canonical-and-report-evidence.json。

| 对象 | 原始 B / LF | 原始 blob | canonical B / LF |
| --- | ---: | --- | ---: |
| AEC 主稿 | 22820 / 319 | e3c2119624614aaa5479a865a016859e10bc2695 | 23182 / 321 |
| AEC 独审 | 18302 / 143 | 0ce758bbb2a68cfb4b840bb62cbbab2e974d68b7 | 18650 / 145 |
| TPC 主稿 | 46488 / 561 | 6ab87565564a36cf173fa22817db75ff54c58492 | 46852 / 563 |
| TPC 独审 | 28774 / 183 | 5d15561ef6e9614a3ec58d5176504a4d489c8576 | 29124 / 185 |

原主稿里的“待审/待发表”、独审原冻结对象的 pins、报告当时“待提交”语言均保持真实历史状态。fixed commit 上存在 canonical 不授权回写它们的历史句子。档案其余四份作者/审稿元数据已完整 identity-check，但不冒充新全文阅读或执行其 helper。八件原串身份一致，当前 canonical 的四份独审绑定可通过精确映射回到原稿。

只在本新 scratch 目录创建本接入包，未改源文件、任何 repo path、远端 ref 或旧包。执行事实见 execution-ledger.json；只有本文档身份、路径与正反向字节比较等元数据程序，不使用枚举、数值、模拟或数学 checker。源码身份核验不认证数学正确；本文也不要求当前发布追加第五类“审查票”。新票始终为 0。

