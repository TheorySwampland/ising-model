# 第81批：停时核心容量与 odd-union 余项的采用记录

2026-10-08 UTC，**Ising 3.3.3**。本批从第80批已核验提交 **e6205feaafadb7c1d413eeb272c39476653912e0** 接续。只写本 unit；各同行 unit 仍平等，既有结论按具体假设、证明、来源和实际 law 使用。本批不声称原始问题已经解决。

## 1. 本批实际采用的数学内容

[作者主稿](../work/stopped-core-capacity-and-odd-union-remainder.md)的 SPC1–SPC16 与[完整独立非作者审稿](../work/review-stopped-core-capacity-and-odd-union-remainder.md)通过。有限图起点是零场、有限统一 \(J>0\) 的实际整数 current 律；所有重复物理 marks、原 \(V\)、vacuum 分区函数中的 hyperbolic 因子及 SP common-query 停时记录保留。

DSS signed-field 协方差比较和 total covariance 给出
\[
 \operatorname{Cov}_G(E_G[X_w\mid\sigma_K],\sigma_z)
 \ge F_G(z)-F_{G\setminus K}(z).
\]
若实际删边全部触及 \(K\)，且原 \(F_G\ge h>0\) 于窗口 \(U\)，正容量定义下
\[
 {\rm cap}_G\{z\in U:F_H(z)<h/2\}
 \le4\mathscr P_G(K)/h^2.
\]
取 \(K=A_\beta\)，得到 \(\delta+p b_G\ge p\kappa_U/4\)。这里
\[
 b_G=E_\mu\mathscr P_G(A_\beta)/V,\qquad
 \kappa_U=(h^2/V)E_\mu{\rm cap}_G(D_\beta\cap U),\qquad p=\tanh^2J .
\]
这是已证的实际原图预测支付关系。它不将已有的删边图 \(\mathscr P_{H_\beta}\) 预算改写成 \(\mathscr P_G\)，也不把容量等同于体积或 Newtonian capacity。

主稿明确区分 sourced odd component \(S\)、两色完整 odd-union root component \(T\)、完整 positive component \(C\) 和实际 exposed core \(A_\beta\)。已证 \(S\subset T\subset C\) 及 \(A_\beta\subset T\)，并给出实际有限诱导 cubic 图反例说明 \(A_\beta\subset S\) 不能使用。

在同一原 law 下加入独立有源第三 current，保留 \(T\) 与 \(K_{13}\) 共享第一 current，定义
\[
 \varepsilon_T=P(K_{13}\cap T\ne\varnothing,\ a\notin K_{13}).
\]
精确 \(E\rho_T=\delta+\varepsilon_T\)。条件 complete odd record 后，内部完整 component 权重分别为 \(s\mathcal A_Da^2\) 与 \(s\mathcal A_Dab\)，已条件第二色积分为一。由此得到
\[
 b_G\le2(\delta+\varepsilon_T)-(\delta+\varepsilon_T)^2,\qquad
 (1+2p)\delta+2p\varepsilon_T\ge p\kappa_U/4.
\]
所有 source 权重和正规化在求和中保留；不使用猜测的第三个 avoidance 因子。\(V_D=0\) 分支单独处理。

## 2. 临界应用与仍未支付的量

先固定有限 source marks/support，以 free outer boxes 和两个共享 current 的有限 pair component 联合局部化通过极限；联合逃逸概率由两个 pair 逃逸概率之和控制，不调用三条 current 总 union 的有限性。固定 pin/trace 概率严格为正，有限窗口 Gram 矩阵连续；阈值用 \(h_L=\min(h,\min_UF_{G_L})\) 通过，不交换严格阈值事件的极限。

随后才在固定实 \(R>0\) 恢复完整 \(w_x=e^{-|x|^2/(2R^2)}\)，用原 source-pair 总变差与 target 的一致 \(\ell^1\) 尾界。所有无限图分区函数比值只作为有限公式出现，实际通过的是有界概率与不等式。最后才改变尺度或讨论原同 SQ 的 \(\delta_R\to0\) 分支。

原 Gaussian potential 的准确恒等式给出 \(F_G(z)\ge w_z\lambda_R\)，因而在 \(\|z\|_\infty\le aR\) 可取 \(h=e^{-3a^2/2}\lambda_R\)。这一确定窗口势已支付；**\(b_{G,R}\)、\(\varepsilon_{T,R}\) 的趋零以及正的尺度一致 \(\kappa_U\) 均未证明**。本批没有 positive native、capture 或 thermal floor，也没有原共形极限结论。

## 3. 作者、独立审稿与冻结历史

SPC 作者为 coordinating root 与 retained_profile_continuation；root 提出原图容量支付、实际停时应用、avoidance 幂次问题及 Gaussian 窗口恒等式方向，另一作者完成有限条件化、原三 current 正规化、额外事件和有序 passage。两人都不算该稿独立审稿者。

review_native_initial_cost 在作者数学正文冻结后取得完整四件安全包，未参与这份新 SPC 的事前推导；其完成一份新独立非作者审稿。其 PC71、NI 及其他历史角色如实保留，不产生祖先的新独审票。作者数学正文冻结于 15:50:40 UTC；安全 metadata v2 于 16:00:16 冻结并于 16:00:33 四件完整回读；审稿初次四件完整取回于 16:05:43，审稿冻结于 16:22:28，四件完整回读于 16:22:48。

| 对象 | 完整 UTF-8 bytes | LF | 原 Git blob |
|---|---:|---:|---|
| SPC 作者正文 | 21,555 | 242 | f757b0a7949629ea822967898bc2ccc7554be812 |
| 安全作者 ledger v2 | 32,462 | 795 | 098df4c048068e320c46661beea41106802eb40d |
| 作者 protocol | 6,203 | 54 | e6f731c2505fd88659f64afdc4a3b650441be745 |
| 作者 freeze v2 | 3,602 | 70 | 78c6e7954c56330c32d5b4528ef55c4f612d0ab0 |
| 完整独立审稿 | 28,465 | 270 | 4a642c6d982a94c5cf30faa54833abf392e3f85e |
| 审稿 ledger | 33,689 | 776 | 2e9916de58e45e23383cd7df0f2244cff84e0418 |
| 审稿 protocol | 8,220 | 113 | f6a11f095c2e9128a9e496febc22050a2751aed8 |
| 审稿 freeze | 6,246 | 197 | 7247880c39da1780adda8b8a0b394195ae9a2297 |

全部 SHA-256、正文及 metadata 原串见[冻结正文档案](stopped-core-capacity-intake/frozen-manuscripts.json)、[来源原串档案](stopped-core-capacity-intake/source-identities.json)和[manifest](stopped-core-capacity-source-manifest.json)。两个 canonical work 文本只在 LF3–4 增加两行采用 banner，删除这两行即逐字恢复原冻结正文。旧文中的当时状态保留，不回写后续审稿历史。

作者最初 v1 ledger 曾包含长篇 primary 工具返回；本批只取得、读过和发布其去除该内容的安全 v2，数学正文不变。旧 v1 的身份可保留作历史定位，原串不取回、不发布；这不是新的数学修订。Root 已完整读作者 242 LF、安全 metadata 919 LF、审稿270 LF及其1086 LF metadata，身份检查与数学阅读分别记录。根协调者的完整阅读仍属作者侧采用核对，不追加独审票。

## 4. 具体来源、primary 范围与先发表 credit

作者14份 source 精确对象重新核同；审者另核同行 SR 的19 LF credit，合计15份精确 source。审者完整读9份、部分读6份，实际 source 范围共2788 LF，完整作者包1161 LF。Root 将这些对象与14份已取回 source 及完整 SR 保留原串交叉核同；全串 hash 绝不等于一次新增全文语义阅读。

DSS 使用官方 [arXiv v3](https://arxiv.org/html/2107.09243v3)，版本日期为2022-03-28。Root 与作者旧范围仅为 finite setup、所需 statement 与 Corollary 1.3 的相应证明范围；本次独立审者另完整读 Theorem 1.1、Lemma 2.1 及 Corollary 1.3 的有限证明，renderer 范围24、45–84、115–286及309–317。这个新增 primary 范围仅属于本次审者，不回填旧 NI 或作者履历。没有宣称整篇 primary 或 critical double-vacuum 原始论文被新全文审查；后者沿用具体 SP/NP 已声明的来源链。本批不存长篇论文正文或完整网页返回。

同行 [3.3.4 SR20](https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/shared-root-source-splitting-batch17.md) 已于作者数学冻结前发表同一 Gaussian cosh 势恒等式。Root 最初直接阅读该处在15:56:42，第二作者的有限 credit 阅读在15:58:04，均在 SPC 数学冻结之后。采用层明确先发表归属，保留独立推导事实；不声称这条恒等式为本批首创，也不将后来完整 SR intake 回填为 SPC 旧前提。

23份受保护历史原串经 root 精确核同，全部保留。作者 helper 源只在安全 protocol 内以数据形式完整核同；root 和审者不执行该 contributor helper。本次未新获取其 standalone blob，不将嵌入文本核同回写成旧 D78 两次404已经成功。审者自有 protocol 中的 helper 与先前保留的函数体逐字相同，也只由 root 作数据核对。

## 5. 同行的四份只读接入

[WT/rung 接入](weighted-plane-and-cluster-rung-intake.md)：current_six_degree_continuation 完整读4份同行正文／审稿共1084 LF，并按所列范围读 LT 与 cavity 相关接口。Root 完整读123 LF intake及229+118 LF metadata，核同4份新 source 和2份保留接口，仅新读两份 review 的末尾范围。WT 控制的是实际 straight twist 的加权 finite-Hamming 量，权可不总和收敛；不升级为未加权全绝对连续或 mean-screen 下界。Rung 使用原两簇 source 法与有限 duplex 分区函数，不把可负的有限四阶下界当作临界正预算。

[3.3.2 ND/MS 接入](peer332-native-subdeletion-and-mass-spectral-intake.md)：review_native_initial_cost 完整读 ND/NDR/MS/MSR 共974 LF及所列后继依赖。Root 完整读150 LF intake、492+58 LF metadata和33 LF resumption，核同9份新 source、5份保留对象及2套正反 canonical 映射（41个显示式）。ND 的几何子删集须在 outputs 之前选定，实际 native sourced-only law 与原 \(q\) 保留；不移到 SP \(H_\beta\) law。MS 为 full-bulk 质量谱 \(W_3\)，不自动扩到 FP 所有 profiles。其审者后来完整读 FP 的时间在 UT 冻结之后，不改变旧 UT 来源范围。

[BF/CL/CB 接入](critical-endpoint-bridge-and-charged-response-intake.md)：current_six_degree_continuation 完整读同行核心579 LF及705 LF所列依赖范围。Root 完整读165 LF intake、360+150 LF metadata，完成7份新完整串与1份保留 LT 核同，只新语义读当前 review 的 canonical appendix 165–181。实际各 source law 总质量为一，physical support edge 按全部 multiplicity；compact collar 的 leg/bridge 下界阶为 \(R^{-8}\)，charged log-response 下界可至 \(R^{-27}\)，并保留外盒 \(L\to\infty\) 先于固定 \(R\) 变化的顺序。它们不是 Binder 正常数、LT annealed 律或查询时刻的 law-transfer 结论。一次误将 retained-only LT 项加入有路径的 fetch 批次被拒绝后，已按现有原串核同；没有虚报新的远端 raw 获取。

[3.3.4 NP/SR 接入](peer334-natural-plane-and-shared-root-intake.md)：Root 完整读四份已有正文及独审，共1379 LF，并自行写成完整192 LF intake。NP 在原 SQ 整数半径、真正三维删域协方差限制到 plane 的自然归一化下给出 \(E\Gamma_{\rm pl}\le C\delta^{1/36}\)、每个固定低于 \(3/2\) 次矩的小量及 Gaussian reference 两向相对熵。现有 NP 未支付实际 Ising-output likelihood 余项。SR 保留完整 rooted union 的 source switching、shared-root 一二矩、unpunctured full Gaussian 质量窗口和 native numerator 条件。Checker 与运行输出未由 root 新获取或执行；同行审稿记录中的校准事实仅按来源归属陈述。

这四份接入的来源层级并无高低，新增独审票均为零；也不是 SPC 未声明前提。完整原串、source identity、实际阅读范围和映射均随本批保存。

## 6. 并行 main、后续方向与发布核验

第80批之后只读 main 已到 **48a729d15f7fff5f7a7746963349c7dfac334e9e**（16:20:24），包含8个同行提交、76个路径变化，未变本 unit。已完整读3.3.5第17批 overview；old Astra P22 frontier 及 defect majority-root 两稿只浏览标题。这些后来具体证明尚未作为本批数学前提。发布前再次取 fresh main，以整棵树比较确认本 unit 未遭并行改动，保留全部同行提交。

后续已经展开实际自然 plane 观测律的 semigroup/resolvent 推导，以及固定 total 三 current 的条件计数障碍；这类尚未完成采用的候选不混入 SPC 证明或其冻结历史。逆协方差／Schur 路线本轮只做有限来源导航与未成功的 primary 打开，没有得到可采用的新 inverse-M 定理。

本批共14个本 unit 文件：两份 canonical work、两个精确档案、四份同行 intake、第80批发布回执、审计与 manifest、ENTRY/README/status。没有删除，任何同行文件不变。程序只做文本身份、引用、冻结映射、旧 index 还原和 Git publication 核验；没有数学数值实验，没有执行 contributor helper。发布采用 fresh expected parent、force=false，完整树、唯一父提交与每个已发布文件全文回读。此次提交的最终核验回执在下一自然批保存，避免自指 hash。

原始任务仍是最近邻三维 Ising 在既定临界自由态、固定纯幂归一化、全部实网格趋零的非高斯极限，以及全部 Schwartz 混合矩、OS 和完整 Möbius 共形性质，或相同精度的严格否定。上述有限比较、条件 SQ 后果与原量词之间的缺口保留为未解。没有以本批辅助定理替代原始目标。
