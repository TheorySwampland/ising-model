# Own124 capped terminal mismatch: bounded read-only intake

Ising 3.3.3；接入者 transport_review；2026-10-09 UTC。本包只读接入已发表 CD-v2 及其完整审稿，新增数学审稿票 **0**、祖先审稿票 **0**。它不修改作者任何版本或审稿，不把本链 root/NI 与并发流同名角色判作同一个人，也不继承其未由本接入者实际读取的来源。原始非高斯共形标度极限问题仍为 **OPEN**。

## 1. 固定对象与实际读取

本次固定 commit `bc175f5bff3d515466877fba44e8a886c1953bf3`，真实 `commit.tree=48bce3fcb3eada0b64919cea5801f3bddf3645aa`。实际新取一次 immutable commit GET，返回作者提交时刻为 `2026-10-09T11:58:52Z`，父提交为 `91eacf29f11b91d8c1ec9e4f9755552800e7e44b`。随后对十一条指定文件路径作固定-ref GET，没有省略 ref 使用浮动 main。完整返回原样保存在 `acquisition.json`；每个 UTF-8 body 均独立计算 bytes/LF/CR/SHA256/Git blob，并匹配该返回 blob 及既有未截断完整树快照的真实路径。

树快照来自 root 已取得的 `joint-source-certificate-frontiers-navigation-race-parent.json`。本接入没有再次 GET 整树；独立序列化所有必要路径的十一条目录节点，重算 Git tree SHA，逐层接回刚实际 GET 的真实 commit.tree。`tree-chain-proof.json` 保存完整直接子项和来源快照身份。这区别于只相信路径列表或快照中的声明 SHA；也不声称独立重算了 Git commit 对象 SHA。

完整语义阅读：规范主稿 **209 LF**（4 LF 采用前缀及205 LF 完整 v2）、完整审稿 **87 LF**、报告 **74 LF**，合计 **370 LF**。主稿 CD1–18 及所有未编号文字均已读，审稿全部六节及报告全部六节均已读。完整原始 v2 因精确前缀逆映射而得到同一已读正文，不重复计205 LF；归档审稿亦不重复计87 LF。v1 仅完整保存、精确映射与差异阅读，未另声称 fresh 全文阅读。v2 amendment JSON 的全部字段已读；其余 JSON 是明确字段选读，详 `reading-scope.json`，不是完整祖先证明审查。

| 对象 | bytes / LF | 固定 Git blob |
|---|---:|---|
| 规范主稿 | 20451 / 209 | `2571f1fd42ba0e35835edc1f96a17e1487b91c5d` |
| 原始 v1 | 19094 / 205 | `93eccf5ff82bbedd1142e955a992d51d67510922` |
| v1 来源冻结账 | 30773 / 522 | `93ea5df83bd5eca1021f04c6042ed39758452c0e` |
| 原始 v2 | 19485 / 205 | `c50f99024ca763bb19d40e05875285f0ffab6672` |
| v2 amendment | 5346 / 81 | `8c92a73463017e4c4ba865d39af1342ad3f0bb58` |
| 规范及归档完整审稿，同原串 | 18496 / 87 | `cd85b100634c7d3da64d4bbf90bf03ea2cd4c2da` |
| review freeze | 19505 / 502 | `d23e19233115162d808912ebe40584c2c6dc681f` |
| 第124批报告 | 8347 / 74 | `1dd2b1227a300122923b69e4101e977efc1a91bc` |
| publication JSON | 42769 / 787 | `7488489256fd58689224b485d1a0bd4788d9ee19` |
| published source-identities | 28058 / 622 | `e0884d1357b19062031181314326cd3df46a8192` |

所有十一条路径、SHA256、URL和实际正文身份在本包 `source-identities.json`；六件 native frozen objects 全部与发表台账精确相符。此处两条审稿路径为相同 body，不是两份独审。

## 2. 版本及独审身份的准确解释

规范主稿严格等于 **966 B /4 LF 的行政采用前缀＋完整原始 v2**；移除此前缀逐字节恢复 v2。前缀只记录已发表采用状态和适用域，原稿内“独审尚待完成”仍是其当时历史状态。规范审稿与归档 review.md 整体字节相同，没有再加前缀。

独立核实 v1→v2 是 amendment 所列三处唯一 literal 替换：版本号、冻结前暴露史措辞，以及 CD11 后一段未来限制的可测性边界。正向完整替换精确生成 v2，反向完整替换精确恢复 v1；`v1-to-v2.diff` 只含两个行块。全部 **18 个编号显示和19个总显示式**逐字节不变。这是一次必要的范围修正，不是新公式或第二份独审。

问题是：对失配后完整记录再乘任意未来函数 \(0\le u\le1\)，得到的新完成密度虽仍被 \(J_g\) 支配，却未必在共同停止 \(\mathcal F_T\) 可测。v2 因而只无条件继承 **P 侧**终端上界及 fresh-spin 后果；若要原样使用 CD14 的 Q 积分，必须仍是所述 predictable \(g\)，或另明确有 \(\mathcal F_T\)-可测的新完成密度。主稿、完整审稿、报告和修订台账对此一致。

原记录署名：新作者 `/root/review_native_initial_cost`（该流简称 NI），完整非作者审者 `/root`。依其冻结记录，审者在 v1 冻结后首次取到新证明，随后提出上述一条范围修正；最终结论是 **PASS-v2，v1必修1已解决，剩余必修0、未决0**。不能重写成“v1从无问题”。其主审披露旧 QVL/CGP/CQT 等角色和实际来源读数；本接入保存这项证据，不把它转成自己的阅读或新增审票，也不凭角色名与本链代理建立同一身份。

publication JSON 明确是 **precommit** 清单，不是完成发布与全内容回读的事后回执。本次实际 immutable commit 和逐路径 GET 独立确认这些对象确已在指定已发表树内。两种时间状态没有冲突，不能用 precommit 自述伪造其后动作。

## 3. 此批真正支付的原完成费用

使用原源 \(w\ge0\)、原 \(V=\langle M_w^2\rangle\)、\(\delta=(3V^2-\langle M_w^4\rangle)/(2V^2)\)、\(c=3-2\delta\) 和 \(t=\tanh\beta\)。原 \(P\) 是生成标对的 pair-plus-vacuum 原名义 NS 完成律 \(\mu\)，再乘独立目标标对 \(\pi(x,y)=w_xw_yG_0(x,y)/V\)。真正 proper \(Q\) 则以 \(w_aw_bw_xw_yg_0(abxy)/(cV^2)\) 取四标，采 \((abxy,\varnothing)\) 两流，仍跑名义 \((ab,\varnothing)\) policy。它不是物理 pair-pair \((ab,xy)\) 法则，也不是成功事件归一化的另一个 Q。

共同停止 \(T\) 在目标分离答案之前结束，故不保留那一分离答案；普通完成 \(\tau\) 是原 P 继续运行的终点。观察 \(\nu\le T\) 使用原 CR 的优先序：先查 \(R_k>\Lambda\)，再查 \(k=T\)，再查 prospective covariance guard，再读取下一原答案。每个实际读取前缀满足 \(R_k\le\Lambda\)；导致似然越界的最后答案仍保留。此“最后越界答案”与 T 明确排除的“目标分离答案”是两个不同概念，不能混淆。

FD 的共同密度 \(L_k\) 非增，在活时 \(L_k\le\min(\xi,R_k)\)。OC 真正原重侧失配完成的 **实际递减密度** 为
\[
 J_g=\sum_{k<\nu}g_k(L_k-L_{k+1}),\qquad m_g=E_PJ_g,
 \qquad 0\le g_k\le1\text{ predictable}.
\]
失配后仍按原 P 完成至 \(\tau\)。从第一项非零已选递减处开始作非负望远镜求和，就有 \(J_g\le\min(\xi,\Lambda)\)。这是实际全记录密度的逐路径界；不能把它写成可预测补偿和 \(\sum g_kL_kv_k\) 的逐路径界，终端函数也不能任意移入该补偿恒等式。

对原 SP 终端分数 \(B_\tau=\ell_\tau+t^2q_\tau\)，沿用其确切 active pool、原 V 及删图协方差，旧输入是 \(0\le B_\tau\le1\)、\(E_\mu B_\tau\le\delta\)。由目标先验概率归一化及密度界，CD 支付
\[
 \int B_\tau\,d\mathfrak F_g
 =E_P[J_gB_\tau]\le\min(m_g,\Lambda\delta).
\]
因此就这些旧接口的明示假设而言，该 cap 成本确实闭合到 **较晚的普通终端**，而不只是在第一次失配查询时的较早图。这里不需要初始 \(L^p\)、逆迟源矩或平均查询寿命；也没有删除 \(\Lambda\) 系数。对更小的未来限制测度，仍有同类 P 上界并使用其自身质量。

## 4. proper Q 的共同时间域和仍未支付之处

所述 \(g\) 使 \(J_g\) 在 \(\mathcal F_\nu\subseteq\mathcal F_T\) 可测。原共同记录上的真实密度为 \(c\,dQ=R_T\,dP\)，支持上 \(R_T>0\)。故
\[
 cE_Q[(J_g/R_T)\ell_T]=E_P[J_g\ell_T]
 \le\int\ell_\tau\,d\mathfrak F_g
 \le\min(m_g,\Lambda\delta).
\]
非负 Radon–Nikodym 积分不要求另外知道 \(1/R_T\) 的逆矩。它没有证明 \(J_g/R_T\le\Lambda\)，也不能把 \(\ell_T\) 换成依赖 P 的 \(T\) 后完成图的 \(\ell_\tau\)，除非另给共同后续律。原稿在此明确分域，v2 修正尤其避免任意未来限制绕过可测性要求。

旧 \(B_p\delta^{1-1/p}\) Holder 完成界在其初始矩假设下仍可取最小值；\(\Lambda\) 增长很快时它可能更好。固定 \(\Lambda\) 的 \(O(\delta_R)\) 与 \(\Lambda_R=\delta_R^{-\theta}\)、\(0<\theta<1\) 的 \(\delta_R^{1-\theta}\) 都只是同一所述观察和已给 collapse 分支的后果。该上界不构造分支，也不自动给 \(m_g\ge m_0\)。若调用 PCC 正质量下界，其初始矩、占据或晚期条件仍必须保留。无 cap 的 \(\nu=T\) 统一常数、BFA 源敏感响应和正 Binder 幅度未由此得到。

## 5. Fresh-spin 结果不能变成 selected-spin 结果

CD16–18 明确继承 MC 的源适配 FK 耦合及 QVL 的 **删边**版本。对确定的有限终端删边图，重新抽取该图上的自由自旋，并用同一核耦合到原图自由自旋；原图侧条件边际对每条完整记录都相同，因而独立于该记录。对有限个确定性 \(|f_i|\le A_iw\)，同一核的平方误差由 \(A_*^2\ell_\tau\) 控制。

当 \(m_g>0\)，CD 新预算给这项已付机制的系数
\[
 W_2^2\le A_*^2\min\{1,\Lambda\delta/m_g\},
\]
以及有界全记录函数与 Lipschitz 探针函数的平方根因子化误差。零质量不形成归一化律。任意未来限制仍可用自己的非零质量和 P 终端界走这条 fresh-spin 路线；它不因此获得 CD14 的 Q 可测性。

这是真正按图 **新抽** 的自旋，不是原流已经选择、已经条件化或源倾斜后的原始自旋。没有识别两者的条件律，便没有 selected-spin/current-conditioned 响应传递。确定性有限探针域不自动扩成适应性探针、探针族期望上确界或原场极限。B39 QST/SFC 的固定 Schwartz 尾完成按其旧合同保持已付；本轮没有重读其底层证明，不能扩大它的范围或加一票。

## 6. 临界 passage、来源责任与接入结论

新稿明确先由固定标/有限源经过真实自由外盒，再在固定实 R 恢复完整可和 Gaussian 源；停止规则直接定义在这个实际极限律，而不把严格阈值指示函数通过弱收敛。实际完整终端只删有限边；逐个有限删边集用已有耦合取极限，再在可数有限边集上选择核。它既未假设无限删图的 spin 条件身份，也未宣称统一 R 的外盒率。重复物理标、空 trace、零 TV、零权和零质量都在原文保持。

这一接入未重新完整读取 CR/FD/OC/SP/PCC/CGP/FMV/MC/QVL/KS/IH/B39/BFA 的全部祖先主审。其公式在本稿中的使用和审者披露范围已完整读取；对更深来源仍按本次精确合同与既有独审记录引用，不把原审者1555 LF新全读、570 LF选读等转写成自己的读数。主稿的 bounded novelty 是“既有 capped observation＋实际原完成密度＋既有终端预算”的短组合；它不声称新建原 law 或全库优先。

在上述 bounded scope 内，实际正文、完整审稿、修订映射和报告未发现相互冲突。可将 CD-v2 作为带明确 \(\Lambda\)、共同时间可测性、原 P 完成及 fresh-spin 身份的已发表输入；不能当作正质量、native 正响应或原题解决。本次仅来源接入，不是第二份 CD 独审。

实际执行：十二次只读 Github GET 全成功（commit1、file11），无新的外部 primary 搜索/全文缓存；Forum 和 AGENTS2 正文未读。数学/符号/枚举程序 **0**、received helper **0**；三次自写 uv 元数据操作（路径清单、身份/映射/树核验、最终冻结），不把它们算数学测试。无本次 GET/元数据失败；较早稿件作者记载的404检索失败和store恢复仅作为其历史保留，不计本接入的执行。所有 repository、remote ref、旧包、原件均未改，只写本新 scratch 包。
