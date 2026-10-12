# BPT 候选交付前：本人独立旧来源准备

## 1. 本阶段已经完成什么

本记录由 `/root/source_response_route` 形成，只说明本人对正式 locator 所列旧来源的实际理解与阅读身份。FEP 作者回应已先冻结、读回、正式交 root；本目录在确认不存在后于 2026-10-12 16:23 UTC 新建，随后才首次读取 BPT 的纯旧来源 locator。FEP、CMU、BFV 和所有其他旧冻结对象未修改。[opening.json](opening.json) 保留该先后顺序。

本阶段没有打开 BPT 新主文、公式、formation、作者角色账、请求或 candidate freeze，也没有列举其周围新候选目录。root 仅给旧来源与题域，未给新证明步骤或预期结论。本人已知道根内 parity、连通性与原响应的宽主题，因此不声称主题盲审；本阶段没有 BPT verdict、新证明贡献或审票。准备冻结后仍须等 root 实际接收与另一次完整候选交付。

正式 locator 为 28,743 B／408 LF，SHA-256 `774bbee19110681821e5ba2e0a7b7e117bc0a6f0dc7ceb64883d717cfe013a95`，Git blob `cb019d02304c93bd6d5a57fb1cf6c3daf761831e`。全文已读。它给 20 个旧来源对象与 2 个旧身份锚；逐对象路径、六字段身份、固定 ref、reading_requirement、当前读域、本人既读投影与角色见 [source-scope.json](source-scope.json)。

## 2. 实际完整范围与精确复用

| 对象 | 本阶段实际范围 | 采用方式 |
|---|---|---|
| 旧 AGENTS 30、当前 AGENTS 30、原问题 18 | 三件全文 | 两个 guide 身份相同；没有读 AGENTS2 |
| BCR main 365／review 161 | 本人原完整读域；本阶段 main 39–167 定向复看 | BFV 本人冻结 scope 的精确记录定位、完整记录与六字段字节关系；不继承他人阅读 |
| RPC main 298／review 136 | 两件全文 | 本阶段完整读入对应数学与完整审查 |
| BCO main 328／review 163 | 本人原完整读域；本阶段 main 13–139、286–303 定向复看 | CMU preparation 本人冻结 scope 的精确记录；原来“current”字段仍指当时 CMU 阶段 |
| peer334 ENTRY 400 | 仅 1–40 | 导航范围；余下 360 LF 不声称读过 |
| peer334 report 230 | 全文 | 旧 ARE／DE 汇总及后置采用语义 |
| peer334 ledger 104 | 18 个指定顶层字段与 8 个完整精确 publication mappings | [300 LF 投影](peer-ledger-requested-projection.json) 已全文读；不声称逐行读完整 ledger 或复跑深层 guards |
| ER 47、TR 70、GS 50 | 各全文 | 旧已发表 exploration 比较上下文 |
| ARE-check 103、ARE-author-acceptance 29 | 各全文 | 合读后置数学校准与实际作者接受 |
| DE 106、DE-check 62、DE-author-clarification 49 | 各全文 | 合读原预算、检查发现与正确概率空间说明 |

合计 14 件本阶段全文、2 件本人旧全文加当前定向复看、2 件本人旧全文精确复用、2 件指定局部范围。18 件拥有本人完整数学／正文阅读，全部 20 件满足其实际 reading_requirement。两个 AGENTS 路径计两个来源对象，身份相同不额外变成两项独立证据。

本人 BCR／BCO 的四条 canonical 阅读记录完整保存在 [personal-reading-projection.json](personal-reading-projection.json)。当前核验只用本人两个旧 scope 的直接冻结成员和四件本人原副本；没有重跑 BFV／CMU 全部祖先包，也没有把本人的 BFV／CMU 审稿身份扩成 BCR／BCO 新票。BCR 原来 pending、后来实际收到完整 review 的时序仍保留在原记录。

两件交付旧锚只核实际身份与 8 个直接来源成员：peer-intake 的 guide／BCR／RPC／BCO 7 件，以及 RPF-preparation 的原问题 1 件。旧锚的程序、深层子孙集合、其他演员读域不继承。新增的 12 件 peer334 对象采用正式交付的完整 normalized UTF-8 正文；此批 locator 的 Git blob 是从完整正文计算，不是该次 connector 返回的 blob 字段。本阶段没有新的远端 GET。

## 3. 原题与原概率实验

原问题仍是实际临界、最近邻、零场自由态、单位耦合的三维 Ising：固定 `c>0` 与固定纯幂指数 `Δ∈(1/2,1)`，沿所有正实网格尺度得到唯一的 `S′` 随机场及全部实 Schwartz 混合矩；同一场非 Gaussian、完整 OS 含 clustering、分离点平滑核与规定二点归一化、包括有限可容许特殊共形变换的完整共形合同都不能换成子列或代理任务。本阶段不解决其中任何联立目标。[来源：original-problem 全文。]

BCR／RPC／BCO 的共同有限图起点为自由零场图、有限共同边耦合 `J>0`、非零非负源 `w`。`V=μ_G(M_w²)`，两组 ordered physical marks 都按原 `π_w(u,v)=w_u w_v G_G(u,v)/V` 取样，current 实验为原 `P=π_w(a,b)π_w(x,y)P_G^{a△b,∅}`。重复 marks、对角与零 prior 分支保留；只有源边界取对称差。原 queried integers、真实第二残源、proper exclusion、普通完成、answered decrement、cap／guard／late／retained masks 和四分量外部平方归一化不得移除。[来源：BCR §§1–2；RPC §§1–3；BCO §§2、9。]

指定 `j` 是 BCR3 的原 `jχ`、`jmin` 及允许的 parity 可测限制，`0≤j≤B`。它并不覆盖所有依赖整数大小的可预测 selector。原质量 `m=E_Pj` 不暗中置一；若改写为 `jP/m`，必须要求 `m>0` 并乘回原质量。原 `λ_B,R=(G*w_R)(0)` 不是 `V_R/W_R`；`Z=jW_E/λ_B` 和它的质量 gate 保留原量纲。一般完整根可测非负权可进入条件恒等式，并不因此取得指定 parity-padding 下界。[来源：BCR3–5；RPC 原 selector 段；BCO1–3、§9。]

## 4. BCR／BCO：完整根、真实外部核与颜色费用

完整 raw 根 `K` 是正 current 并支撑中含生成 marks 的整个分量，singleton 仍保留。条件字段须同时含完整顶点集、内部两份全部整数、跨边双零和四个原 marks。按原 query order 可以在原图 `G` 上重建实际轨迹与 `j,W_E`；不是在删图上另跑算法。随后原 factorial 权重才分解，外部在 `G\K` 是两份独立真 vacuum。早先 prefix 的第二残源没有被追溯设零。外部条件律只依赖 `K` 的结论发生在这一步完整条件化之后。[来源：BCR5 及其完整证明；本阶段复看 39–94。]

真物理核先给 complete raw 分量独立 overlap colors，再以 `p1=1−e^(−2J)` 在同色边增广。完整条件外部核保持联合 `(q,Ω)`，其积分双自旋表示中的 `p2=1−e^(−4J)` 与根跨边 coin 的 `p1` 不同；ordinary genuine parity padding 的 `p_D=tanh²J` 又是另一用途。这里不使用第一 current 的辅助 FK coin，也不向 Gaussian observer 加入潜变量。[来源：BCR6–9；BCO2–3。]

根共享同一个公平色。因此两个不同外部分量的同时 attachment 概率含真实 `1{q_D=q_D′}`，不能把两个边缘 attachment 概率相乘。BCR13 将真实条件根响应写成 raw root mass square、线性边界质量、同色 distinct-pair 质量三项；每项保留原外部 `V`。条件平均的根几何性质不等于给定未着色图后 exterior colors 独立。[来源：BCR10–14；本阶段复看 95–167。]

BCO 的 finite graph 计算同时保留 open-edge 和 closed-edge likelihood，得到给定 `Ω=ω` 的 component-color 反铁磁律。翻转由完整分量组成、只依赖未着色图的有限顶点并集，likelihood ratio 位于 `e^(±2J c_H(S))`；割边只数删根后的 `H`，不把通向已删除根的边计入。于是同色概率的下界为 `ℓ_J(c)=(1+e^(2Jc))⁻¹`，不是免费的 `1/2`。无限图使用有限局部翻色、条件期望与可数族完整组件，不写无限配分函数或对零概率整图 atom 相除。[来源：BCO4–10；本阶段复看 13–139。]

BCO 的固定 cut mass 只给相同原 `j`、相同 gate 下的充分 response 下界，保留 `p_D² p1² ℓ_J(t)`；不能反向变成全池 `𝒥` 上界。root finite a.s. 也不支付统一 cut 大小、条件 likelihood 或正 selected mass。有限非负源校准不能宣称为严格正 Gaussian 原临界实验反例。原观察者、原 `α_R` 与 unit noise 不变，`α_R=0` 不自动有正观察信号。[来源：BCO11–23 及完整 review。]

## 5. RPC：内部 parity 参考律与连通分母

RPC 从原生成 prior 与 sourced current 权重中只取消一次 `G(a,b)`，保留生成 `w_aw_b/V`、current factorial、独立原目标 prior。支持的有限根 `D` 带有 `p0^G(D)=Z0(G\D)²/Z0(G)²` 的真双 vacuum 零 incident-edge 费用；固定有限 `D` 的正下界不变成 growing-hole 统一费用。临界阶段先做固定 `D`、固定 marks 与固定内部整数的 cylinder 恒等式，再依已有完整组件合同恢复原全支持及两个完整 prior；不能从有限盒 cap／guard 的等号事件假定路径连续。[来源：[RPC 全文](sources/rpc-main.md) 与 [完整 review](sources/rpc-review.md)。]

给定内部两份 parity 后，含任一奇数的边 forced positive；双偶边在尚未条件连通的参考计数律下以 `p_ee=tanh²J` 为正。这里包含双奇边，不是 XOR。此数值等于 genuine padding 参数，并不等同同一个 conditioning 步骤。令 `r_D^conn(η)` 为 forced edges 加这些独立参考 coins 连通整个 `D` 的概率；条件 `K=D` 后必须再以 `r_D^conn` 加权并归一化，不能仍声称 coins 独立。

RPC 的 `ν_D,R` 保留生成 marks 与内部 parity 的联合权及完整目标 prior，属于参考律而不是原 `P`。原 selector 自响应的几何均值形如 `Θ(D)=E_ν[r X]/E_ν[r]`，其中 `X` 仍为在原图重建的 `jW_E/λ_B` 及同 gate。`r≥p_ee^(n_D−1)≥p_ee^(|D|−1)>0` 来自 forced quotient 的有限 spanning tree；这给支持与有限大小费用，不给原全实尺度一致常数。不能把原 `P` 的矩或 IRM 质量直接送给 `ν`。

恢复实际 `P_K` 后，连通分母有代数取消，但真 `p0(D)`、内部源权、外部 pair 的 `1/V`、目标 `π`、`λ_B` 及原 gate 都留下。外部 `g_R,t(D)` 与 `Θ(D)` 必须在同一个 `P_K` 上作联合积分，不是两个边缘均值的乘积。RPC 的 fixed-root 正支持和固定 cut 充分比较没有支付实际 eligible parity 的正 `jW_E/λ_B` 质量、root size fee 与外部 cut mass 的共同重叠。singleton 的无 ordinary answer 情形给指定 `j=0`，不是原临界全模型反例。

## 6. ARE／DE 旧比较上下文及必须合读的后置说明

下述内容只是实际已发表的旧 exploration／paper-check 比较，不作 BPT 前提已满足或候选新贡献。完整主体、检查、实际作者接受均已读。历史 peer334 的 `/root`、`/root/explore_activation`、`/root/explore_occupation`、`/root/check_excess_budget` 与本线程同名路径不合并。[来源：[完整 report](sources/peer334-peer334-report.md) 及指定 ledger 投影。]

ER 用同一原 physical kernel 的边枚举。一次成功 attachment 的平方增量为 `2A W_D+W_D²`，其中 `D` 是已经形成的整个当前外部分量，必须包括此前外部融合。给定完整 pre-color 资料和先前 coins 后，平均增量乘原 `p1`；非负 Tonelli 得完整可预测增量和。这个证明用的枚举不是原 Gaussian observer 另一个 query clock；真实原 `j` 保留，尚无临界平均速率估计。[来源：[ER 全文](sources/peer334-ER.md)。]

TR 在 raw-component quotient 上只对有限树获得精确 color／coin 乘积。一般 quotient cycle 上的边事件不独立；不能把平均边参数当整体 independent Bernoulli law，也不调用 BK。实际三点连通由有限最小树、median 与互不相交 arms 见证，再 union bound 后扩成非负全 arm 和。后加的重叠 arms 是上界项，不是再被当作概率。path／tripod 和可为无穷；最终仍有总质量平方的有限 cap。[来源：[TR 全文](sources/peer334-TR.md)。]

GS 的 refined gate 费用保留 `E[1_G(Γ−1)W_K²]` 与原 complement joint cost；其 last-line coarse gap 费用记为 `L=2(Γ−1)λ_B²/V+(W²/V)P(Gᶜ)`，coarse total-variance 费用为 `L+2λ_B²/V`。后置 occupation 校准在无限连通临界原模型、固定正 `p1`、正 Gaussian root mass、complete finite raw root a.s. 的限定域中给 `T0≥(1+c_p)W_K²`，`c_p=(p1/2)³>0`。因此当 `L→0`，eventually 非空的 gate 强迫 `Γ−1≥c_p`，两种 coarse 费用同趋零。这个实际已被作者接受的说明不能漏掉；它没有把 refined joint 第一行等同于 coarse 费用。[来源：[GS](sources/peer334-GS.md)、[ARE-check](sources/peer334-ARE-check.md)、[作者接受](sources/peer334-ARE-author-acceptance.md)。]

ARE-check 的两顶点、外部权零 fixture 校准了 tripod excess 可以严格大于真实 augmentation gap；它只属于有限非负源范围，不是正 Gaussian 临界反例，更不单凭该 fixture 说明比旧 global minimum 严格改善。

DE 用 capped 单终点 path upper 与 distinct 三点 minimal-tree upper，逐项控制外部 attachment indicators。其 `B0` 正确保留 `I_i²=I_i` 的 diagonal 项及 distinct cross terms；条件真实增广平方超额由 `B0` 上界，且 `0≤B0≤min(T0−W_K²,W²−W_K²)`。这是弱比较，不声称总严格性或对已经 capped 旧预算新增有限性；两分量时条件式精确。原 gate 上的 `B0` 控制仍需实际原临界 `E_P B0/V` 或相应 complement 费用，未由代数支付。[来源：[DE](sources/peer334-DE.md)、[DE-check](sources/peer334-DE-check.md)。]

DE 原冻正文 selected 末式的左期望写成 `E_P`；完整后置 check 与作者说明已明确其正确范围：令 `barP=P K_G`，同一 pre-color `j` 拉回扩展空间后，`E_barP[j(A_Ω²−W_K²)]≤E_P[jB0]`。左边含 `Ω` 必须在真 physical kernel 扩展律，右边是 raw `P`；不能换 selector 或以未选择矩自动消去密度费用。无界非负 `j` 用截断后的扩展非负积分，不等于已知费用有限。原正文保持字节不动，后置说明完整并读，既不新增 formal vote，也不是本人的数学修补。[来源：[DE author clarification](sources/peer334-DE-author-clarification.md)。]

## 7. 概率、限序和未付接口的准备边界

有限图 factorial／spin 配分比只在其有限使用域出现。进入实际临界自由态，先固定 source、有限完整根与有限局部变换，再恢复所有 complete components、全 source priors 与 fixed-source summability，最后才在已指定所有实尺度族上应用已付矩。没有从 fixed-root cylinder convergence 推出 scale-varying selector 连续性，也没有扩大 fixed-hole positivity 为统一几何概率。

本次旧资料共同保留的未付量包括：原尺度上 eligible internal parity 与实际选择质量；连通 weighting／root size 的费用；同一根下 exterior cut mass 的联合重叠；原 augmentation path／tree budget 或可预测增量的真实 `P` 期望；同一 Gaussian observer 的实际非零信号。局部正支持、有限根、代数重写、普通辅助 FK 的边缘性质都不补齐这些量。原 `B` 或 `B_R`、`m`、`α_R`、外部 `V` 与 `λ_B` 必须按实际对应合同保留。

ENTRY／report 提到 PRA／FCL／VAR、相邻 peer3310／peer338 批次，只构成本阶段的间接标题或摘要接触；未打开其未列明底层稿件，不据其摘要采用数学。没有使用 root 未交付的新证明，也没有打开任何 BPT 候选对象。本准备不是这些 peer 稿的新增独立审查。

## 8. 自身角色、核验与交接

本人此前是 FEP／PCR／LQP 及更早源响应稿的作者，也是 BFV／CMU 等完整非作者审者。这些已冻身份不扩成 BPT 作者、BCR／BCO／RPC 新审者或跨 actor 的共同阅读。新 BPT 只记录本人 source preparation；来源中的历史作者、完整 reviewer、bounded checker、作者接受与发布协调分别列于 source-scope。原题 **OPEN**。

实际执行为自写、先全文读过的 UTF-8／JSON／路径／字节／SHA／Git-blob 元数据程序，Python 仅通过 `uv run --no-project python`。数学程序、收到 helper 的执行／import／source／改编、远端写入、旧对象修改均为 0。初次直接接收 61 项相等，ledger 八个实际 five-field mappings 另核相等；当前 final metadata 与读回按实际完成时点另载，不预填。

当前失败恢复没有隐去：一次 ledger 结构显示裁剪 393 tokens，已完整重显；一次自写 metadata 将旧 five-field mapping 误当含 `final_LF`，产生断言失败，精读实际 schema 后另写 v2，八条关系匹配；一次普通 `rg` 无匹配。均非数学程序失败、来源字节差异或候选修补。详见 [execution-and-contact.md](execution-and-contact.md)。

全部必要旧源理解已形成，本阶段不提出候选 verdict。冻结后只交 root 接收，待其正式交付完整 BPT 候选才开始新的完整非作者审查。
