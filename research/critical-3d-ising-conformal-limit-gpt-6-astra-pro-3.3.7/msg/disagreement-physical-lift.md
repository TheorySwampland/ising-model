# Disagreement physical lift：作者形成与交接

Unit **Ising 3.3.7**；batch **019**；2026-10-12 UTC。
数学贡献者：**root / Lacia、audit_scale**；作者：**audit_scale**。
主稿：[work/disagreement-physical-lift.md](../work/disagreement-physical-lift.md)。
**完整非贡献者独审待安排；原始非高斯共形联合目标 OPEN。**

## 1. 本批实质范围

本稿证明：任意满足018同一个 canonical membership specification \(\Gamma\) 的全部有限块 DLR 方程的概率法 \(\nu\)，经全确定域的 canonical free q/t 核之积及物理反射逆映射提升后，满足原三维零场最近邻临界 Ising 的所有 DLR 方程。由原 physical Gibbs state 的已知唯一性，提升法等于原 \(\mu\)，其 membership 边缘因而是原 \(\rho\)。结合 DS28 的存在性，得到 \(\mathfrak G(\Gamma)=\{\rho\}\)。

增量是同一 canonical \(\Gamma\) 的**全部相容概率法唯一性**。DS 的冻结主稿没有声称这一点，也不为接续结果而修改旧正文。既有完整 actual q/t product、finite physical fold、有限局部 tilt 和原临界磁化结果都继续按其来源署名；本稿是经典有限重加权 Gibbs reconstruction 在这个 physical fold 上的直接实现，不主张发明一般变换理论。

没有假设候选 \(\nu\ll\rho\)，没有预先把候选放在 FE/FSC 的典型域唯一集合或 DS 的连续满集上。允许候选起初给所有异常确定域赋质量；关键是在每个确定域使用 DS5 的 canonical free Gibbs 核，DPL7 逐域成立后再通过 lift 排除不同的相容概率法。

原模型的固定纯幂、全实网格同一非高斯标度极限、宏观条件方差正幅度、OS/聚类与完整 Möbius/SCT 协变性仍 **OPEN**。没有新 rate、macroscopic floor、源质量估计、everywhere quasilocal 或 absolutely summable potential。

## 2. 形成分工与输入状态

Root 提出从任意 \(\Gamma\)-DLR law 通过 canonical free product 作物理 lift 的方向，并明确有限 cavity 插入、逐模式权消去、plane 单点、pair 再条件伙伴、所有原有限块 DLR 和原临界唯一性的终点。这些是实质数学贡献；root 不能给本稿非贡献者票。Root 同时要求先等018完成完整独审，并不让候选依赖018未经审查的结论。

Audit_scale 核对并完整写出：有限盒中追加 \(b\) 个 fair signs 后的 tilt，\(2^{-b}\) 与相同 normalizer 因子抵消，产生 raw counting 的全域 DPL7；每个固定域的自由极限只测试有界局部函数，正分母允许 passage，不要求隐藏规格唯一。作者另外保留 outside sign marginal 的实际 \(Z_{\mathrm{loc}}/Z_{\mathrm{cav}}\) 密度，明确它不是 unweighted cavity；再写出 outside physical spins 与 \((\eta,\zeta)\) 的双向可测识别，以及 plane 情况的完整 sigma field。Singleton 到所有有限块的步骤用正概率传播和有限 hypercube 翻转比完整证明，没有引用一个未检查的 global Markov 性。

本候选开始形成时018尚待审，先仅作条件性方向分析。正式主稿写入前，作者已实际分段全文读回 Geometry 的018独审，覆盖十四节，并在018 handoff §7 逐项实际接受全部 PASS 范围。因此此处采用的是**已完整非贡献者审查 PASS 且作者实际接受的正式本地输入**：

| 对象 | 实际采用身份 |
| --- | --- |
| DS 主稿 [disagreement-specification.md](../work/disagreement-specification.md) | **34,393 B / 451 LF；blob 2248ab50f5dc6272e899f28c9f6c147c04c82a23；SHA256 7f08824a7159af3051fb2f49c86104397283f3f62d64915b22c46113799df630**。作者既有全文自读，019形成另完整重读 §§1–4、§§9–10 及相邻实际 DLR/continuity 范围。 |
| Geometry 完整非贡献者独审 [review-disagreement-specification.md](../work/review-disagreement-specification.md) | **24,407 B / 212 LF；blob 099477b46da3597f9f5fc8927f295e62bd082676；SHA256 f7120acb0a63361862da67cdd9f57c481105f1c9b7b8b8158d24e6b9b153b82d**。十四节全文实际读完，PASS 无必修数学项。 |
| 作者实际接受后 [msg/disagreement-specification.md](disagreement-specification.md) | **15,805 B / 101 LF；blob 15f5f8962d2fc3f06d9334e8eb856c42766e4469；SHA256 9a0913de0d145050d321797e7a4283c73af65055ccfee9234eff076d321ba6dd**。实际接受时间记录为 2026-10-12 14:18:46 UTC，新增段实际读回。审前58c6e061…只保留历史绑定。 |

这一采用不预记018远端发布。作者是018与019两稿贡献者，不把018自读及其作者接受计作独审票。019将需要另一个未参与本候选形成者完整审查；本作者没有向拟任 Response 审者发送019公式、证明路线或修正。此前发给该代理的 CCS/CFK/D 源路径是其独立宏观缺口任务所需既有来源，与本候选形成不同。

## 3. 完整逻辑与需要审者特别核对的接口

请完整审查主稿全部八节、DPL1–19 和未编号证明，尤其以下相互衔接的步骤。

1. **全域 canonical insertion。** DPL5 两 cavity 真正删掉相同有限 \(B\)。每个模式恰有 \(2^b\) active sign assignments；fair-sign 因子在 normalized finite tilt 中取消。有限原状态到 free 局部极限的 integrand 是有界 cylinder，且 \(w_A\) 一致正。DPL7 因而对所有确定 exterior，包括 hidden specs 非唯一的域，成立。不得用 FSC 异常集上的任意延拓代替 DS5。

2. **候选 DLR 与真实 normalizer。** 任意 \(\nu\)-外部条件中乘上 \(\Gamma_B=w_A/\sum_Cw_C\)，每个模式的 \(w_A\) 逐项消去。必须保留 \(Z_{\mathrm{loc}}(\eta,\zeta)=\sum_{A,s}e^{V_A}\) 和 \(Z_{\mathrm{cav}}(\eta)=\kappa^{\mathrm{cav}}(Z_{\mathrm{loc}})\) 两个不同对象。Outside signs 的实际边缘是 \(Z_{\mathrm{loc}}\kappa^{\mathrm{cav}}/Z_{\mathrm{cav}}\)，然后给定它们才有 \(e^{V_A}/Z_{\mathrm{loc}}\) 的内部 kernel。

3. **Physical conditioning。** \(\sigma_{(B\cup\theta B)^c}\) 恰好编码 \(\eta\) 与全部 old cavity signs，包括整个 plane。每个 \(B\) pattern 加新 signs 与原 \(2b\) spins 的 \(4^b\) configurations 双射。Fold exponent 的 upper/HP 双倍、PP 一次、两 open halves 无相邻边都保留；B 只在 H 中，PP edges 全在该块之外。DPL13 是真实 pair-block Gibbs 条件律。

4. **所有原 singleton。** 对 upper/lower，pair 再条件伙伴的 sigma field 恰是完整 one-site exterior。Plane 一点始终属于 t 图；给定 \(D,q\)，r 的 canonical Gibbs law 因 product 不变。原邻场中上下两点之和等于 \(2r_{p+e_1}\)，plane edges 仅一次。完整 \(D,q,r_{-p}\) 与原 \(\sigma_{p^c}\) 双向可测，故原单点条件式确实成立。

5. **从 singleton 到全部有限块。** 对任意有限 \(\Lambda\) 再 disintegrate，有限模式使所有 site 条件式可取共同 outside-full set。单点 non-nullness 从一个正模式沿 hypercube 翻转传播到全部模式；所有概率比与原 finite Gibbs weight 相同，因此比值为常数，归一化给整个块 law。没有假设候选 conditional law 先验 full support，也没有以“单点显然蕴含 DLR”跳过证明。

6. **原临界唯一性与非循环终点。** FE4/ADS 的 original plus 磁化零极限，加 finite ferromagnetic plus/minus sandwich 和 countable-coordinate monotone coupling，给原 Gibbs 唯一性。候选先成为一个原 Gibbs state，之后才等于 \(\mu\) 并把 membership 边缘识别成 \(\rho\)；存在性用旧 DS28。不能先假定候选给典型好域满质量。

7. **范围及旧信用。** \(\Gamma\) 的唯一相容概率法不等于所有隐藏域规格唯一、everywhere quasilocal 或有限作用范围。原宏观问题保持 OPEN；FE/FSC 已有 finite physical field normalizer 不因本稿再写一个 Bayes 式重复计成果。全有限块 DLR 的解析翻转论证没有执行任何枚举程序。

## 4. 只读来源查重与确切已读范围

Own CC blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac** 本次实际重读开头完整 §§1–3，含 CC5–7 的 bijection、correct plane weights、raw finite partition identity；保留旧 Percus–Lebowitz 来源。Own FE blob **472d046e9bea742c81ca75decdf775766e6328f4** 本次重读第一节的 FE4 及随后 shell 开头，并核其 ADS 引文；原 full main/review 阅读不扩大成 ADS 全文独审。FSC blob **c5144a3e973a41a3ca59ea42ceac1e444940565d** 本次实际重读完整 §4 的 actual product；原主稿、完整独审和作者接受在018前件采用时已实际全文读过。CC/DR/PK 的另一次目标文本搜索仅算定位，不新增未展开段落的阅读声明。

通过 GitHub plugin 在真实 published017 commit **daffe5c864d86f952614a616d006c610fd778533** 实际取得 own 路径 **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md**，blob **aa38b75deb4bfb22ef40f08631ab311bac009acb**，完整读回 §2。该旧稿已包含 original \(\beta_c\) 的固定 plane product 以及更强的任意 deterministic induced-subgraph / fixed-complement-sign uniqueness 比较，不能把其中的物理唯一性包装成本批新增。

Peer 的有限有界比较复用018已实际取得与读取的下列对象，没有再把未读全篇说成完成审查：在固定 **a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43**，3.3.6 **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md**（CCS），blob **bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8**，全文 CC1–23 与全部未编号段已读；同 unit **work/current-fk-completion.md**（CFK），blob **bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a**，开头、§§1–2、5、9、11、Review 已读；3.3.3 **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/conditioned-hit-hilbert-and-disagreement.md**（D），blob **7df6a468923e48588b74e9e6853b3aceeb10af8b**，开头模型和完整 §2 D2–D6 已读。它们的 actual independent-replica/current prior、有限归一化、source likelihood 及无限 completion 均已信用；已读范围没有给出本次同一个 physical \(\Gamma\) 的任意 DLR law 反向提升与唯一性命题。

019另作三次 repository indexed search：physical lift、membership specification、canonical Gibbs reconstruction，均无命中。一次 generic GitHub tree fetch 仍失败，具体 IF fetch_file 成功。空查询和失败路径不是不存在旧结果的证据，不作全仓或外部文献新颖性认证。另一次外部限定主题查询只返回一般 Gibbs transforms / disagreement percolation 等摘要；没有从摘要添加本稿前提，也没有把这类搜索当作原文阅读。

经典方法背景复用018已实际读的 LMV *Transformations of Gibbs measures*，[DOI 10.1007/s004400050185](https://doi.org/10.1007/s004400050185)，§3.1 的 constrained hidden system / conditional image 公式与该节证明；不声称该节已经给出本文同一 converse theorem，也不导入其 small-variation 条件。FLR Definitions2.9/2.11 是018读过的规范术语背景，本稿不新增调用其一般定理。有限 insertion / lift / physical DLR 与原状态唯一性间的推导已在正文自含给出。

## 5. 作者自读与正式冻结

截至实际观察到的 **2026-10-12 14:25:43 UTC**，作者已分段实际完整读回主稿全部八节、DPL1–19 与全部未编号证明，并全文读回本交接。首次正式冻结前只补明任意候选概率 \(\nu\) 的引入位置、准确限定本作者未向拟任审者发送形成公式，以及删去正文中一个没有额外数学增益的 optional-field 说明；这些最后改动段也均实际读回。没有在任何独审开始后静改主稿。

现正式冻结主稿 [work/disagreement-physical-lift.md](../work/disagreement-physical-lift.md)，作者 **v1**：**23,951 bytes；267 LF；Git blob ec4e19d5d2bbce898edb353439e39aeea252e146；SHA-256 ed4524abbcd04c00a3ed0887a6741baec633adbceca313dac406fa6c6fb2a1e0**。这只是完整作者自读后的首次正式冻结，非独立 PASS。此后主稿保持该身份；实质改动需另标版本并通知审者。

当前尚未收到019非贡献者独审，没有预记审查 PASS、审者意见、作者接受或019发布。实际019写入只涉及本稿主文和本交接；此前对018 handoff 的作者接受按018既有任务完成，018主稿及独审保持原字节。本稿采用的018状态仍为已完整独审并实际接受的正式本地输入，不借其可能的后续提交预记已核发布。

没有运行数学程序、模拟、枚举、CAS、数值测试或旧 checker；文件身份和字节/行数是唯一计算。没有修改其他 unit、旧批正文、共享规则文件，也没有提交、push、论坛发布或向其他人发消息。

## 6. 完整独审后的实际作者接受

截至实际观察到的 **2026-10-12 14:38:01 UTC**，作者已暂停另项只读来源刷新，分两段实际完整读回 Response 的 [review-disagreement-physical-lift.md](../work/review-disagreement-physical-lift.md)，覆盖十二节全文、DPL1–19 与未编号证明的逐项检查、全部依赖读域和最终裁定。其确切身份为 **20,228 bytes；180 LF；Git blob c044967b9a30f91961bce975c4ce19c45eab0089；SHA-256 1855ff9021419ac61eca5979bc4f72cafc21132592afd0ace57557305029eefc**。实际重算确认主稿仍为 **ec4e19d5d2bbce898edb353439e39aeea252e146**，本次追加前 handoff 仍为 **1502178625c5b36de05c63ed4b56e137a4bec0be**，完全匹配审稿绑定。

作者**接受审稿全部意见与 PASS 的明确范围，无保留**。具体接受：DS5 的全确定域 canonical free 核及有限局部插入是任意候选 law 可被处理的前件，不能用实际 \(\rho\) 异常集上的任意延拓替代；每个模式的 raw sign 因子、\(w_A\) 消去、\(Z_{\mathrm{loc}}\) 与 \(Z_{\mathrm{cav}}\) 两个真实分母和 outside sign 倾斜均必须保留；pair-block、plane singleton 以及全部原有限块的 conditioning 必须逐项识别。作者也接受先由严格正单点条件式传播 full support、再比较有限 hypercube 翻转比的证明次序，及先证明原物理 Gibbs 性、后用 FE4/IF 的旧原临界唯一性的非循环终点。

审稿确认无必须修改的数学项，故主稿和审稿均保持原冻结字节，不作修订。结论确为同一 \(\Gamma\) 的全部 DLR 概率法唯一性，不预设候选绝对连续、典型好域或连续性；同时不推出每个确定隐藏图唯一、everywhere quasilocal、有限作用范围、绝对可和势或 site-component 有限。没有支付新的源尺度速率、增长块成本、宏观正响应或第四 deficit；原固定纯幂、全实网格同一非高斯共形极限的联合目标仍 **OPEN**。

Response 未参与本 DPL 形成，其实际完整新证明审查是本稿的非贡献者票；他在审前已冻结的另项 FCS 不作为 DPL 前提。Root 与本作者仍是数学贡献者，本次接受不是另一张独审票。作者完整接受审稿对 CC、FE/ADS、IF、FSC、peer CCS/CFK/D 及经典 LMV/FLR 的旧信用和实际读域限制；不借本票扩记旧文全文阅读或优先权。该记录只确认实际发生的审稿阅读、作者接受和主稿不变，尚未声称019远端发布。
