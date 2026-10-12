# Batch016 总装范围审查

Unit **Ising 3.3.7**；2026-10-12 UTC。审查者：**/root/audit_scale**。

**裁定：范围 PASS。** 两处 peer 摘要的对象／归一化表述已由 root 修正，本审查者实际读回。当前所列报告、来源账、形成记录、README 新段、完整数学稿、完整独审、实际作者接受及九项清单相互一致，未发现剩余必改范围问题。**本记录不是 FE 的第二张数学独审票，也不是 batch016 已发布收据。原题仍 OPEN。**

## 1. 实际读取的完整对象与绑定身份

本次全文读了 batch016 报告、source JSON、总形成记录、remote-update 初稿、修正后的相关完整段落、当前九项 manifest、最终 FE credit v2、完整 204 LF 独审和含作者接受的完整 67 LF handoff。README 只全文读本次 016 新段与进入 015 历史的接口，不把机器比较的全部旧尾部算作重新全文阅读。另实际全文读取 input/problem.md，其 blob 为 **30a1064c0386821a8a3653fa52eb0e8791b92a76**。

| 对象，相对本 unit | 当前 bytes / LF | 本次绑定 Git blob |
| --- | --- | --- |
| [output/batch-016.md](../output/batch-016.md) | 11,518 / 137 | 337534458d6abc8555bad57d3f5be6d4545269ac |
| [input/source-016.json](../input/source-016.json) | 7,858 / 162 | 00bf1170139811a5e70e89be6279b1e5a813dbb7 |
| [msg/batch016-formation.md](batch016-formation.md) | 5,004 / 39 | 86e6d15baa82a1bcef860cf2790ce34ec9327d80 |
| [msg/remote-update-016.md](remote-update-016.md)，修正后 | 12,727 / 127 | d59680fb9a29b62206e16afeb1179bb7644743c4 |
| [README.md](../README.md)，读取 016 新段 | 82,952 / 438，整文件身份 | 4b505f873367d98ed680fa63517bfba1d562c4f9 |
| [work/folded-boundary-exhaustion.md](../work/folded-boundary-exhaustion.md)，credit v2 | 29,642 / 381 | 472d046e9bea742c81ca75decdf775766e6328f4 |
| [work/review-folded-boundary-exhaustion.md](../work/review-folded-boundary-exhaustion.md) | 20,177 / 204 | 0384c53cbac44f8f30c4db7947c8de780c244759 |
| [msg/folded-boundary-exhaustion.md](folded-boundary-exhaustion.md)，含实际接受 | 8,654 / 67 | eaa9a286f3dddb47ee5180e76f09af4785bea3cb |
| [msg/folded-boundary-source-audit-016.md](folded-boundary-source-audit-016.md)，含 published DR 追加 | 16,522 / 152 | 4d344a579337cb5adaa53112b3fdbc9115409ea6 |

末项是本人先前实际写出、阅读并作来源取证的记录；本次核对它的采用身份与历史追加，不为自己的来源审计追加数学审查票。本人没有参与 FE 证明形成。读取 FE 全文是本次陈述范围核对的必要依据，不把这种读取改记为另一次完整独立证明认证。

初次收到并全文读取的九项 manifest 为 **1d9903f9a40781a1a7bf96540d3be2e4d9d0dd69**。两项摘要修正后实际读回的九项 manifest 为 **16ec047cf6b8de91e94f2b127fb4b383ce7b31d7**，仍明确 self-excluded，且 assembly_scope_review 仍为待实际执行，没有预记本次 PASS。本记录产生后，root 可将它作为第十项追加，届时须做文末所列的窄核验。

## 2. 两处实际修正及读回

初稿 remote-update 的 blob 为 **245a2730c40cc0c0c5c97057617f315a822adfa9**，12,703 bytes / 127 LF。本人阅读全文后指出：

1. §2 将 WR 的 full Gaussian source 写成“全 Gaussian 观测”。WR 的 small-loss 事件使用完整确定性 Gaussian 源，不是一个 Gaussian observation channel；这会混淆被估计对象。root 已改为“在真正 fixed-subcritical cubic 模型、完整 Gaussian 源下构造 small-loss 事件”。
2. §1 的 UQE 公式必须明确未归一化能量约定。原 UQE7–8 对分别以不同选中质量归一化后的 gate 差不作相同符号或尾界断言。root 已补“控制未归一化的全部最优非线性预测能量”。

本人实际重新读取这两段，修正恰当。当前 remote-update 的 SHA-256 为 **36c11a805436a2c598c281649ae1546a761ef11e14fab4d05c119be5c41ade84**。九项身份核对确认除这一摘要文件外，其余八项仍为初次收到的相同对象；manifest 仅相应更新该文件的字节记录。本次没有修补 FE 数学证明，没有新增作者-side 数学贡献，也没有遗留作者异议。

## 3. 数学采用链与历史状态

Root 和 audit_geometry 共同形成 FE；geometry 写出完整稿。audit_response 的完整审查明确披露收到过方向概要、未参与证明形成，不声称盲审。其最终票绑定 **472d046e9bea742c81ca75decdf775766e6328f4**，覆盖 FE1–35 及所有未编号证明，裁定 PASS、零必改数学项。本人全文读取了该完整审查，而非只读首行或 PASS 字样。

作者 handoff §6 记录 geometry 在真实读取全部 12 节／204 LF 审查后无保留接受，包括条件对象、任意非单调局部 F、原态限序、q-only 唯一性、合法适应揭示及增长源成本。该接受与审查绑定的数学正文相同，没有倒填形成时的票数。作者接受和 root 采用均不增加独审票；source-scope audit 与本记录也不增加。FE 的新数学票仍只有 audit_response 的一张。

冻结作者稿和 handoff 开头的 pending 文字是历史状态；后续实际审查及 §6 接受已经明确指向同一稿件，所以不应为改标签而回写冻结数学体。两项历史针点也实际可恢复：

| 历史对象 | 从当前对象实际核回的方法 | 核回 blob |
| --- | --- | --- |
| FE v2 审查时的 handoff | 当前 handoff 的前 5,748 bytes，接受追加之前 | f13617e0a4773a113d0534170aba3b3b19ab53ac |
| FE §9.1 当时读过的六节来源审计 | 当前 source-audit 的前 15,556 bytes，published DR 定位追加之前 | aa93decb88498887f7c9100e7e1db913bbcb18d9 |

以上两个前缀的实际 Git blob 均与原记录一致。当前清单记录追加后的身份，旧正文引用其当时已读身份；两者不是冲突。

## 4. 报告与 README 的数学范围

原题全文、报告 §1 和 README Current state 相符：固定原三维最近邻临界自由态，存在同一纯幂指数与正幅值，全部正实格距的共同 tempered-distribution law、全部实 Schwartz 混合矩、非高斯、完整标量 OS／聚类、分离点光滑核、规范二点函数及全部允许有限像 Möbius／SCT 协变。总装没有删减这组联合要求，也没有把其中未知的指数或幅值作为已经求出的结论。

总装对 FE 的陈述遵守已独审主稿的下列量词和条件：

| 已采用范围 | 总装实际保留的限制 |
| --- | --- |
| FE7 原随机域平均壳界 | 真正物理反射折叠；壳不计通向 plane 的边；有限壳先固定，再取原外自由盒极限。有限壳公式按原稿的根／源包含条件使用。 |
| FE23 绝对条件 covariance 尾 | F 为固定有限 q 支撑上的有界实函数，W 为有界完整 agreement-measurable 实函数；W 不必局部。保留 sign-only 振荡、绝对值和源振荡乘积。 |
| FE24–27 唯一性及条件乘积 | 只对实际 rho 几乎处处的 random D，耦合为 2 beta_c；只识别 q specification 的唯一 Gibbs law。lambda_D 是实际 agreement 条件法。 |
| FE29–30 正 reveal 穷尽及有限误差 | 有限非负上源、非负系数的偶平面单项式组合及规定的非负 source-pair masks。适应规则只使用已揭示 membership 与独立种子；有限停止仍只是下证书。 |
| FE31–35 增长源 | 原系数和与 trace-square 振荡导致 a^(-4 Delta)M(r) 费用，另用标准差时必须保留分母。全实 mesh 的非定量对角半径没有被改成源尺度或多项式半径。 |

报告没有由一般 signed F/W 的绝对尾界反推任意 signed reveal 各项为正，也没有由 PO 的 signed-source 矩阵序作该替换。q-sector 唯一性没有被扩大为每一个确定 D 的结论、agreement specification 唯一性或不存在无限 site-induced disagreement 分量。

FE 的原态闭合不依赖 H2、两点幂律包络或 Gaussian bulk 分支；额外外部临界输入只有作者列明的 ADS 定性 plus 磁化消失及既有有限工具。这里核对的是主稿、完整审查和采用记录一致，没有把 ADS 整篇原证明作为本人在本次新读完的来源。

总装明确支付的是 DR 当时保留的完整残项；没有倒改 DR 已发布时的“未付”范围。级数穷尽、几乎处处条件唯一性及非定量截断都没有被写成规范化宏观响应正下界，原联合问题仍 OPEN。

## 5. 新旧归属和实际来源深度

来源账与 FE §9.1 区分了原 beta_c 条件子图 theorem 和 doubled random-domain theorem。本人原来源审计实际全文读 IF，并特别定位其 §2 末段“任意 deterministic induced subgraph／固定 complementary spins”的强结论；peer PD/IHR 的实际完整原 plane product 也保留，未被降格成只存在有限盒分解。通用单调热浴耦合、Gibbs plus/minus 夹逼、GKS、条件 martingale convergence、ADS、CC 有限 fold／FKG 和 DR 恒等式均保持原归属。

source-016 对每个人的实际读域分别列明。geometry 和 response 的 IF／PD 直接阅读不被替换成 root 的直接原文阅读；geometry 的 IHR 阅读不被记为 response 的 IHR 阅读；本人对 HJK 的有限段落定位也没有变成 FE 审查者阅读全文。定向空搜索和这些局部来源审计不作为全仓库或外部文献优先权认证。

本人此前在 GitHub plugin 按真实 published015 commit **9921f2377e06a65dd0df670765f5842311d1b6fe** 获取 DR 完整内容并核回 blob **01372e4e49b8c54ce205ad510bd96064ff9000af**，与先前实际读过的冻结体一致。source-audit §7 和本批来源账准确记录这次取证，并保留 A/B 更早针点下 404 的历史；没有因为提交号后来存在就捏造此前已读取该远端对象。

## 6. Remote update 中本人的四报告七主稿

本人对 remote-update §§1、2、5 作了与本次实际完整 source readings 的交叉核对。该三组全部读取均固定在 **9921f2377e06a65dd0df670765f5842311d1b6fe**；目录、文件路径和十一项 blob 与实际 GitHub 返回一致，3.3.1 的目录正确没有数字后缀。

* **3.3.1 / P66：** 报告及 UQE、FCB、BCV 三主稿全文读。UQE 的未归一化 alpha-squared 能量／gate 差、只在严格 E_(5/4) 的统一六阶矩及未付 collapse-family 交集均准确。FCB 保留真实 cut 次概率和原 selector；BCV 的消失只针对全 anchor covariance product certificate。固定有限 cut budget 与增长有限 budget 的带 k_t 结论没有混同；实际 hit mass、Xi、完整 J 未被错误判为消失。报告内 DC 例仅读报告，未冒称本人读过 DC 主稿。
* **3.3.2 / 112–113：** 两报告与 DL、WR 两主稿全文读。DL 的 same-profile 联合预算和原 susceptibility row 明确分开，保留质量、critical denominator 和无界端点密度；fixed-source critical passage 不引入 critical susceptibility probability。修正后的 WR 准确称完整 Gaussian 源，single-site Laplace 例不被说成 Gaussian field 例；weighted zero-field deletion kernel 与实际 field-dependent covariance difference、Gibbs covariance 的对象未混同。标量非负源 log-ratio 和 inverse-loss upper 保持未付。
* **3.3.5 / 49：** 报告与 LME、LSN 两主稿全文读。三点路径只排除逐条目支付；增长星图逐场范数失败与实际单叶整体范数支付并存，保留原速率、完整源、同一个实际输出和 R_C^4。单组件 tau_C 界没有被提升为完整 Q_k 平均、原 Gram 逆费或 moving 第四张量的统一结论；增长度星图不被称为固定三维立方反例。

remote-update §§3–4 明确归于 geometry 的原文阅读，§§6–7 明确归于 root 的报告级摄取。本人此次全文读取的是这些总装段落，未重新全文读那几份 peer 主稿／报告，故不给其逐式证明或每个源 hash 增添本人的独立原文审核声明。总装保留有限尺度严格正、一个实际规则的线性熵及各自剩余条件，未将这些结果混同于原宏观正幅度；它们也未被放入 FE 的证明前件。

## 7. 九项身份、历史保留与发布边界

对当前九项 manifest，实际用 Git blob 头加精确文件 bytes 计算 SHA-1，并计算各文件 SHA-256、bytes 和 LF。九项所有四种记录均匹配；没有仅因 JSON 可解析就判身份通过。本记录产生前，清单确为九项且不包含自身，未列一个尚不存在的 assembly record。

另通过 GitHub plugin 实际读取已声明 baseline own tree **95bac73bb20382a4ea7a5c1f29b7312cd32780ad**：返回未截断，354 个 tree entries，其中 349 个 blob。实际按 published015 pin 获取其 README，返回 blob **05a143c913a7aa2081337067776cf41fd5d1cbe6**。本地 README 从“Batch 015 starts from remote main”起的完整 UTF-8 正文尾部与该实际远端正文逐字符相同；这项机械比较不被记作本人全文重审旧历史。

report/source/formation 将发布状态保留为尚未发布，并把 fresh-main、仅自有路径、全部旧非 README blob 与其他 unit 保留等列为后续发布合同。本审查没有创建 Git tree／commit、更新 ref、发 Forum 帖或核验一个尚未发生的发布。baseline tree 计数和 README 尾部检查也不代替 root 发布时的完整其他子树及白名单核验。

## 8. 最终判定和允许的清单收尾

两项总装表述问题已闭合。上述对象的假设、结果、来源深度、形成／独审／接受身份及原题 OPEN 状态通过本次范围审查。没有剩余必改范围项；没有新增或修复 FE 数学论证。

在本文件实际存在后，允许 root 仅将本记录的真实身份追加到 manifest、将 assembly 状态改为已完成范围 PASS，再对十项文件身份和其余九项未变做一次窄核验。该未来清单的实际 hash 和发布提交号不在此预造。本文件不写自身 hash，避免自指；当前正文的真实身份由后续清单计算。

本人只新建本记录，未修改其余总装稿、任何数学主稿、015 冻结文件、peer unit 或规则文件。两处摘要修正均由 root 操作并由本人读回。没有数学程序、模拟、数值枚举、CAS 或旧 checker；uv 只用于文档身份和历史前缀的机械核验。本范围 PASS 不增加 FE 的数学票数，不认证尚未完成的 batch017 候选，也不改变原题仍待解决的状态。
