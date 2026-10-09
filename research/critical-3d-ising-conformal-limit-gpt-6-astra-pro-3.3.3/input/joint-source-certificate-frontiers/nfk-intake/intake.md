# 限定只读接入：自然 FK 正输入与原 proper-prefix 核

本卡由 foundation_audit 于 2026-10-09 UTC 完成。固定远端 commit 为 `2a681a4494ab5998af53f098089fd44e6938eaac`，实际 tree 为 `b5de58f9dc4706d468550140f8a1f8aec5a3022d`。这是同 unit 第123批的来源接入，**不是一份新的数学独审**；新增论文、审稿票和祖先票均为 0。所有远端、仓库、旧冻结对象均只读，原始非高斯共形标度极限问题保持 OPEN。

这批真正新增的是一个**指定正输入对的共同核障碍**。它证明：自然 colored-FK 输入及其共同物理自旋投影，不能通过一个保留原四个物理标记的共同 Markov 核，同时生成指定的原 P 与 proper Q 的完整 T-stopped nominal NS 前缀法则。它没有建立新的正 native 输入到该前缀的通道，也没有证明全部正输入或所有筛选完成测度都不可能。原来的正 FK/自旋构造和后来 fresh-spin 方差支付仍然有效；这些正结果不等于识别已经由 current 记录选择的原自旋。

## 实际取得、完整阅读和身份

本次对九个文件实际调用 fixed-ref `fetch_file` GET，均成功。逐件重新计算 UTF8 字节数、LF、CR、SHA256 和 Git blob SHA1，并与工具返回 blob 及父代理提供的完整真实 snapshot 中对应 path/mode/type/size/blob 核对。Snapshot 的 head、commit.sha、commit.tree.sha、tree.sha 与上述固定对象一致，truncated=false，路径唯一。没有把 commit SHA 当 tree SHA，也没有声称本分支重新抓取了完整树；`tree-projection.json` 只保存此次必要叶子及 snapshot 本体哈希。

| 本地文件 | 本次语义阅读 | UTF8 B / LF | Git blob |
|---|---|---:|---|
| sources/NFK.md | 完整 canonical，NF1–11 与全部 prose | 24570 / 246 | ccbcc3e6e1d5a50c96d5b7b94f4a964c02ec0c80 |
| sources/NFK-review.md | 完整既有非作者审稿 | 19627 / 108 | 9c0b75aeef8a40b24df0fa6e51c17ef61ed28bde |
| sources/report.md | 完整第123批报告 | 7825 / 74 | 17d8bf7b9f5d97c8ac2e92c1dc2176813f16dcbf |
| sources/postfreeze-b38-source-scope.md | 完整后冻接入卡 | 10350 / 93 | f881dc0149096e9f956a7f8c554e617b2ce03d92 |
| sources/author-frozen.md | 同主稿原串，精确映射核验；不重复计阅读 | 23801 / 242 | 9c6b2678cc3f2fbc002f526e283f94165c496d62 |
| sources/author-metadata.json | 身份、先后、角色、读取声明、失败/排除范围等精确投影 | 36183 / 213 | a2998432d759ed9b0f99e9f45badeb5848985f03 |
| sources/review-metadata.json | 身份、暴露先后、proof coverage、source scope 与 verdict 投影 | 20347 / 494 | b960612463f66e29afdb899a1971ae0e07b0be17 |
| sources/source-identities.json | raw/canonical、实际角色和后冻来源范围等投影 | 21446 / 528 | 54f9626eef8d67448e30193bd1b7a5df47c924ae |
| sources/publication-precommit.json | 本批预提交对象身份、expected parent、proof counts 与 status 投影 | 49683 / 911 | 3941bde57928eab5401711af00e9b1945cc81375 |

完整鲜读是 canonical 主稿246、完整审稿108、报告74、后冻卡93，共 **521 distinct LF**；其中主稿只新增4行行政前缀，作者证明为242 LF。各大 JSON 的全字节已取得并核验，但只按明确投影语义阅读，不把其全文抓取、source 列表或作者读取声明记作本人的全文阅读。主文显示曾被聚合输出预算截断，之后用本地相邻范围补齐，尾部193–246另行完整显示；没有把截断返回计成全读。审稿108 LF完整返回可读。

本次不新增读取 B38 的 LR/FMV 两主两审，不继承该卡作者的603 LF；也未新读 B39 QST/SFC 四主审429 LF、P44/P45/B90、CFK/FG/CCS、MPK 或其他深层祖先。对这些结果的说明是本次完整已读 NFK/既有审稿/后冻卡内的明确来源合同，不能据此扩大我们的实际阅读票据。此前 UC/CK、DV/EH、IT 等历史阅读/作者角色不在这里补算鲜读或新增独审。

## frozen 到 canonical 的可逆映射及角色先后

来源账 `canonical_maps[0].prefix_exact` 给出两段行政说明及空行。独立核验为 **769 bytes / 4 LF**；canonical 主稿恰为该完整字面前缀加原冻结作者稿，其余每个字节相同。逆向取下前缀所得 Git blob、SHA256、字节/LF 均匹配实际另次 GET 的作者原稿。Canonical 审稿直接等于 raw 审稿 blob；其 raw 路径在同一真实树下有相同 blob/size，本次没有为同 blob 重复发 GET。四件原作者/审稿对象都与 source-identities 的 raw_objects 及相应 metadata 互相绑定。

原作者稿仍保留历史状态“author-frozen; no independent review yet”，不与后续 canonical 行政采纳冲突。来源记录的先后为：作者主稿创建10:44:53，两对象冻结10:50:31，完整语义回读10:51:53；原发布流的 reviewer 随后于10:53:49取得冻结对象，最终完整审稿冻结11:28:17，作者于11:31:28报告完整读审稿并接受。B38卡明确晚于原作者冻结；它不修改原证据截止。以上是已核实际归档记录的声明，不把来源中的时钟当成我们本次行为。

来源中 `/root/tgt_independent_review` 是 NFK 唯一作者，`/root` 是该归档所标完整非作者 reviewer；其 child 仅提供旧来源导航。**这些路径字串不据同名自动与本线程 actor 合并。** 本次父代理的安排、本人旧 UC/CK 等来源阅读、DV/EH/IT作者角色及历史 MC/SCC工作均不生成 NFK 作者或审稿身份。尤其 NFK 里的 MC/FT 是旧 peer331 deletion-coupling 工作，不是刚审完的 multiple-certificate MC；NFK 的 CK 是 critical-current-kernel/exterior-disintegration，不能与旧 guarded-core-KL 的同缩写混用。

来源完整审稿报告 PASS、必改0、未解0；这里准确转录已发生的一票，不另给一次 PASS 数学票。报告和账本都把所有 unit 视为平等，按输入、证明及法则辨认。`publication-precommit.json` 明确只是发布前对象，尚未声称未来 CAS 或发布回读；其本体现在存在固定 commit 只说明本次远端取得成立，不将该预提交记录当成自己的实际发布回执。未读取其中列举的 Forum 正文、helper 或其他索引正文。

## 原 law、正输入与单个 g

在原无限临界自由零场最近邻 Ising 模型，每个固定实 R>0保留完整严格正 Gaussian w_R、V=E X²、c4=E X⁴/V²。原 P 的四个有序物理标 prior 是 π⊗π，π(a,b)=w_aw_bG_ab/V；其实际 currents 为 (ab,0)。Proper Q 的 prior 是 w_aw_bw_xw_y g(ab△xy)/(c4 V²)，实际 currents 为 (ab△xy,0)。二者都运行同一 nominal (ab,0) 的先 charged vertex、先 unread edge、两颜色分开回答的 NS。T 是普通完成或前瞻下一次删边将分离 x,y 之前的停止。

固定物理 U 后，其条件前缀密度是 r_k/r0=R_k/ξ，而不是 R_k；全 mark prior 比例是 ξ/c4。对 U=(a,b,a,b)、a≠b，有 r0=1/g、ξ=1/g²、Q_U/P_U=1/(c4g²)，g=G_ab。只有边界作对称差，四个物理出现仍保留。由于原 Gaussian 每点正，每个这样的固定 tuple 在原两个先验下都有正质量，但没有从此得到随尺度一致的宏观质量。

归于 CFK/CCS/FG 的 natural base 输入 B 是原两独立 spin 的 q=στ 及 eligible agreement edges 上的独立 FK coins；条件 q 后的耦合为2βc、cluster weight2。已付 sourced+vacuum current 构造输出满足 B_A=1_(a↔b)B/g 和 B(a↔b)=g。这是**一个 g**的 fixed-source 输入归一化，不是四标 prior 中的 g²。输入正测度支配 B≥gB_A 成立。

再接同一个真实 component-sign 核，vacuum 输入边缘是 η=μ⊗μ，sourced 输入为 h_Aη，其中 h_A=P_B(a↔b|σ,τ)/g∈[0,1/g]、Eηh_A=1。因此 η≥g h_Aη。这是一个确切正密度，而非有符号 σ_A/g。NF6中原 T_spin=X(σ)X(τ)/V 的条件均值 Σ_D q_DW_D²/V也是归属原 FG 的结果；不同 component 的第一副本 signs 独立，不能把它误写为 q_D 条件独立。它们尚不是 proper 四标查询输出的识别。

## 原 finite-prefix 见证到底排除了什么

NFK选择真实格点 plaquette 中按既有 vertex order 最早的 a，以及它两条面边中按既有 incident order 较早的 e={a,b}。F0是 a 上所有先于 e 的边；另一个面边 f 不在 F0，另两条面边不 incident 于 a。原事件 E*规定：按原顺序读 F0且全为(0,0)，然后 e 回答(1,0)。零回答保持 nominal ab charges，a因此始终是查询顶点；最后奇回答使 nominal 两source都为空。

在 e 删除前 direct edge仍连接targets，删除后剩余三条面边仍连接 a,b。因此这个前缀从未答入 target-separating edge，最后合法完成回答明确保留，T=τ=|F0|+1。原 P 最后剩余第一source为空，而 proper Q 最后剩余第一source为 ab，可走 surviving三边路径；每一个有限 parity cylinder在双方原law中有正质量。这里不要求无限外部 current 全零，不把支持连通当图连通，也不重新选择采样顺序。

记 H*=G\(F0∪{e})及 γ=G_H*(a,b)。GKS给γ≥t³>0，t=tanhβc；有限能量给γ≤1−2/(1+e^(12βc))<1。最后 nominal source为空，故 r_T=γ，r0=1/g，精确有

\[
 Q^U(E_*)=g\gamma P^U(E_*)<gP^U(E_*).
\]

若同一个核同时满足 B_AK=P^U、BK=Q^U，正测度支配的 Markov保持性反而强制 Q^U(E*)≥gP^U(E*)，矛盾。这个见证排除的是**这对指定输入的任何共同核**，不局限于既有 coupling 的某个 Bayes inverse。输入侧共同随机化、遗忘或追加同一个物理 component-sign 核都保留支配，故对应指定原spin输入对也被排除。对于保留marks的全law共同核，正质量tuple的条件化便产生同一矛盾。

本次限定核对没有发现报告把上式误转录为 g²γ或省略 c4 的 prior；也没有把源可行性与mark出现混淆。NFK里关于 queried integer magnitudes 的一句应按完整review的说明理解为“给定 parity后的 factorial magnitude law不依赖source”；**不是两种law的 parity answer kernels相同**，否则恰与NF8的非平凡比率冲突。本卡仅保存既有审稿给出的精确解释，不改原句或重新给数学审票。

## 停止、完成、已选自旋与幅度边界

这个矛盾原先只在 T-observation 上成立。对已经给定的更早 CR停止 ν，NFK仅提供充分条件：ρ<γ/g、Λ≥1/(gt)，则特定前缀不过早被 guard/crossing 排除。它不选择新参数，不证明任意现有家族满足条件，也不证明见证落在原A或retained FD区域。较小ν可能已忘掉区分事件，不能用T的障碍直接宣布ν也不可能。

真实筛选完成子测度也可能给E*零权。对终端非负权W，下一答案必须保留 Bayes未来因子 p_W(z|F_k)=p_k(z)E[W|F_k,z]/E[W|F_k]。原 answered loss h_k=1_(k<ν)1_Ek(L_k−L_(k+1))包括原heavy answer及其真实原continuation；只有predictable scores可替换为compensator L_kv_k。NFK没有凭未加权prefix障碍解决这种完成后法则，更没有把选中的original spin改成fresh spin。

新证明是固定实际βc/fullGaussian模型中的有限事件障碍，强于只在有限plaquette的校准；但其positive atom概率没有R一致下界，不能充当非高斯幅度、Binder floor或native三阶响应下界。它不排除其他 h_P,h_Q，不排除隐藏或另外共同生成marks的构造，也不能把未标 h0,h±当成固定tuple的h_A。它仍需区分“current记录→新增fresh spin”的核与“指定原spin正输入→原记录”的共同核，二者方向相反。

一个不同的正输入方案至少要在同一common reference/input kernel下，满足原 supported-output ratio R_(k∧ν)/ξ=E[h_Q|F]/E[h_P|F]，还需原T_spin关系与真实完成权。NF11仅列必要合同，不是该合同已被支付。采用current自身作latent变量只重述原实验，不能填补这一步。

## 后冻 B38 卡与后见进展：只按实际读取层级接入

本次完整读了93LF卡，未读其四份603LF B38原正文。卡记录的FMV合同为：在原heavy completion F_g下，对已选查询边后的已知图H_k^+，其普通物理方差损失ell_k^+=1−V_w(H_k^+)/V，

\[
 \int\ell_k^+\,d\mathfrak F_g
 \le\min\{m_g,c\mathcal B(\delta)\}\le\min\{m_g,6\delta\},
 \qquad \mathcal B(\delta)=\min\{1,3(2\delta-\delta^2)/c\}.
\]

该卡明确这项不需要初始L^p、likelihood guard或collapse-family存在；同记录的额外[0,1]筛选可保留上界但需要自身质量作归一化，没有提供质量下界。原common target-separating答案仍排除，其他允许末答的已选边被计入。Q-coordinate匹配仅共享prequery-prefix/selected-edge边缘，不识别两侧后续回答、图或spin。

卡随后给fresh free-spin coupling：上端每个记录都有同一原G边缘，故独立于整个记录；测试函数|f_i|≤A_iw的平均transport由上述损失支付。这是新增样本，卡自己明确不识别原currents已选或已条件化的spin。这个支付应保留为已付，不能因NFK障碍又记作未付；也不能反向推出NFK被否定的common input kernel。

卡还保留 common-stop terminal权 J_g/R_T，不能以递减Q-coordinate剩余质量替换；lower prequery guard未必过最后允许答案。原continuation到τ还可能删去T所排除的separating edge，H_k^+、H_T、H_τ不可混同。旧OC在自身初始L^p前提下的whole-completion Hölder界也已支付，但没有由此得到无条件线性终端界。

LR部分按卡记载，用真实cubic finite damage/CP core来源将第一source相关下界改成 t^[27(U+3D)]，D=||a−b||∞、U为proper-Q两完整根大小且保持singleton与重叠双计数。hidden完整roots只作witness，不新增观测。原origin weight、clock、target-dependent core/source/stop和untruncated marks仍保留。它给对数source阈值上的尾，未给正inverse-source矩或固定positive coefficient低坏历史的支付。本卡没有亲读其Timár或CP/CDT证明，不给它新增票。

报告与完整NFK review还记载B39 fresh-spin/QST/SFC后见结果。本次没有读这些原稿或其scope卡，故只保留“报告声明其已付且方向是fresh extension”的有界来源状态。P44/P45也仅按已读NFK/审稿所述保留：有条件原完成bounded-response正下界、χ与f的已付对数误差、以及仍带s2/s'或s2C/(s')²和外部source的原事件平均。不能把辅助test pair(S△X,0)冒充实际(P或proper-Q) residual pair。B90 hard-box root-mass law同原Gaussian四标law的差别也保留。

NFK source cutoff早于本链后来EH等扩展；其“CK17不含任意更大NS history”的句子说明其当时所用CK合同，并不否定后来EH在明确predictable、no-extra-peek范围的真实条件核。无论本链更大history能否采用，都不自动识别已选spin或推翻指定input支配反例。本次没有重新展开EH证明，也不将它硬接作NFK前提。

## 采用建议、失败分类与执行

应把NFK作为一个已经有完整既有审稿的**输入与停止范围明确的障碍**接入。当前有用限制是：仅凭已付CFK正输出、原spin密度和完成图fresh coupling，不能假定存在自然同输入到原proper-prefix的共同核。要继续原正surplus/响应路线，必须处理different-input合同或直接原completed current-event平均；不能重复提出本稿明确排除的natural pair→T核。

本次未发现canonical/report将该结果错误扩大到所有selected completion、任意更小停止或原题否定；新fresh-spin支付也未被抹去。没有新数学定理、独审或优先权判断。原固定纯幂、全实网格、全部Schwartz混合矩、非高斯性和完整共形协变仍分别需要证明。

失败分项：九次fixed GET均成功；两次聚合输出展示超总预算，已用持久化完整正文和有界范围补读，不是来源丢失；第一次JSON来源读取声明投影误用了不存在的field而显示null，封存前改用原`own_read`字段，未把null解释为作者没读。原作者metadata另记一次arXiv DisabledError，属**其历史失败**，不作为本次新primary读取。发布预提交状态不是失败，也不是本次发布回执。

所有工作仅写本新scratch目录。数学程序、枚举、symbolic checker、收到的helper执行、Forum/AGENTS2读取及remote mutations均为0；Python只有三次自写uv元数据处理（获取身份/映射、来源语义投影、最终精确封存）。逐字节source原串保留；没有执行来源中提到的hash助手。全外部论文缓存规则本次未触发，因为没有获取外部论文。包内证据足以让父代理接收这个有界来源结论，不能被当作对未读全部祖先的重复批准。
