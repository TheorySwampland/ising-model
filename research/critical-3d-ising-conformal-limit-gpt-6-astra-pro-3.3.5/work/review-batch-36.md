# 第36批报告：第二阶段来源、冻结复制与导航核验

Ising **3.3.5**。同一非报告作者审查人：/root/gram_pair_review40。**Phase 2 PASS**：下列精确最终 source、组装、导航及其原件恢复与目录范围通过核验。本文件以新前缀接续原151 LF第一阶段审稿，其全部原字节恰一次保留为后缀。两个阶段合计仍为同一张第36批报告采纳审查票；MS、RM及所有祖先新增数学票均为0。实际发布、最终审计和完整发布后读回由后续独立记录给出，本审查不提前宣布它们完成。

**第一阶段来源记录的明确纠正。** 本人第一阶段 source 的 roles_and_votes.author_side_contributor 写成了 /root/same_component_moment_check41，这是代理路径记载笔误。冻结作者角色、assembly及本次最终 source所绑定的实际完整身份是 **/root/complex_strip_author/same_component_moment_check41**。这是同一个作者侧贡献者，不是新增人员，也不是独立审稿者；相关独立票始终为0。本人承担这处记录错误，现予明确纠正；已经交接的第一阶段审稿和source均保持原字节，错误不会通过重写历史被掩盖。

本阶段配套记录为 plain scratch 文件名 batch36-report-review-final-source.json；之后由[绑定审计](../input/batch36-source-binding-audit.json)绑定。当前冻结的[完整来源](../input/batch36-source.json)是所有下述原始JSON恢复的唯一新来源入口；[第36批报告](../output/batch-36.md)仅采用已完整独审的MS46与RM47。

## P2.1 精确冻结对象与本人的实际读取

|对象|字节 / LF / CR|SHA256|Git blob|
|---|---:|---|---|
|input/batch36-source.json|522118 / 5458 / 0|5d57ebccc0aea45329d30db12aac4acbed786450ad359a75636e635f10177ac1|27512e43218e50046cd9f0d55940d57bed64ae47|
|batch36-source-freeze.json|1341 / 38 / 0|66c0d930f2ce214d9d3b32b023234aa17e7f9bcf83e23d093e13ffb10e41d7b3|1283bc366d970eecce0e27c97366fd17b83c476f|
|batch36-assembly-freeze.json|21267 / 370 / 0|50dc4c2cebfbad950fbf7624f3f32b5e906693380a428f11b441b11be00f56c9|e7c5d4dc512470cbee0e0a5b65e3edbb1486f913|
|batch36-navigation-hunks.json|11315 / 134 / 0|954cf8c1474f8b16190cfef937425b3f6f0d66566d8b30fec321de25c1dcf271|6a9769a5652c138bebb3b988126895b93f8ce2b4|
|output/batch-36.md|16901 / 276 / 0|1a062cb03feb78ed9eef3d68904a1d089f084879252b00ea97fa2d5262d62235|ebfe66d00777aa4ae81eb887bee4c10a215c852e|

本人新完整读 source-freeze 1–38、assembly 1–190 / 191–370、navspec 1–134，以及 batch36-source-reading-projection.json 的 1–375 / 376–750 / 751–1125 / 1126–1473，全部无截断。该projection为73603 B /1473 LF，SHA256 9a3119dea6ef464625dbf3cb70bb3449f04167217731f92520d101e8f5569c49，blob 00576ac76a40597e48f96df89f92d82a7f711fcc。

本人独立逐字段验证：projection在source对象中只替换14个已精确恢复的raw正文字符串及完整575项baseline数组，其余每一个wrapper、索引、角色、格式、状态、commit/root/research/census与失败历史字段完全保留。此为本人对全部新source语义的完整读取，不借用root的读取；也不把“新读1473 LF projection＋复用本人已全读原件＋完整字节比较”写成“新逐行阅读5458 LF转义原文”。

第一阶段276 LF报告、313 LF作者freeze、331 LF实际35收据、151 LF第一阶段审稿和1827 LF第一阶段source已由本人完整读过并以相同身份复用。六份数学JSON来自本人已完整独审并最终全读的MS/RM包；三个root intake的204/209/160 LF也分别已由本人读完，保持各自真实时间和用途。本阶段不把root、作者或child的阅读转移给本人。

## P2.2 十四份原文：恢复的是UTF-8原字节

source的14个索引键与14个records一一对应，每个JSON Pointer严格指向其本人的body字段；所有body都从字符串直接编码为UTF-8，逐字等于相应冻结scratch文件。没有用重序列化JSON代替原字节。14份正文总计 **319346 B**，每份恰出现一次，身份重复并不重复存放正文。

|record key|原件角色|完整 LF|本人覆盖依据|
|---|---|---:|---|
|ms_author_source|MS作者来源|192|本人MS46全读，精确身份复用|
|ms_author_freeze|MS冻结|203|本人MS46全读，精确身份复用|
|ms_review_source|MS完整独审来源|558|本人MS46最终全读|
|rm_author_source|RM作者来源|376|本人RM47全读|
|rm_author_freeze|RM冻结|311|本人RM47全读|
|rm_review_source|RM完整独审来源|1072|本人RM47最终全读|
|report_author_freeze|整份报告及22输入冻结|313|本人本批第一阶段全读|
|report_phase1_source|第一阶段采纳来源|1827|本人最后写入后全文读回|
|previous35_actual_receipt|真实第35批发布/读回收据|331|本人第一阶段新全读|
|assembly_freeze|本次复制/状态/导航组装|370|本人本阶段新全读|
|report_author_draft|状态替换前完整报告|276|本人第一阶段新全读|
|root_original_source_intake|root原模型来源接收|204|本人RM47全读，按其早期范围复用|
|root_ms_review_intake|root的MS审查接收|209|本人RM47全读|
|root_rm_review_intake|root的最终RM审查接收|160|本人本批第一阶段新全读|

六数学JSON所记的120绑定、第一阶段整组181 owner/pointer绑定与60目标本阶段再次全部匹配。新的source/source-freeze/assembly还逐一核验42个现行path/hash记录；记录用途和原始JSON指针均保留。

source中的旧预冻结报告身份 f6d6636c…明确对应第一阶段作者freeze的历史条目，不是当前3c163c2a…报告的字节声明；本人没有恢复或冒称读过旧版。第一阶段source中五个导航身份原本对应11:54时点；本阶段依真实第35批raw及before cache核验这些旧值，而不是把合法的导航更新误报成输入破坏。除这些明确的历史/快照角色外，没有放过身份不符。

## P2.3 四份原样复制与两句状态替换

|冻结原件|已组装canonical路径|判定|
|---|---|---|
|batch46-nonisolated-root-score-payment.checkpoint.md|work/nonisolated-root-score-payment.md|全字节相等|
|batch46-independent-review.md|work/review-nonisolated-root-score-payment.md|全字节相等|
|batch47-root-mass-relative-propagation.checkpoint.md|work/root-mass-relative-propagation.md|全字节相等|
|batch47-independent-review.md|work/review-root-mass-relative-propagation.md|全字节相等|

四个映射同时等于作者freeze的采用范围、assembly和source记录。MS、RM的正文、数学独审与历史pending文本全部保留，后续开发48没有被追加进任何一份旧稿。

当前报告保持276 LF。本人从冻结draft按记录执行只读的whole-file前向变换，并从已组装报告反向还原，均逐字精确；全部不同的行严格只有 **LF7、LF276**。两个旧状态句及两个新状态句在相应变换点都恰出现一次。LF264的作者/审稿人/票数段和所有其他行完全未动。新的两句只说明第一阶段采纳已PASS、最终来源另行核验、实际发布以后续读回为准；没有提前写成第36批已成功发布。

报告的MS基本恒等式没有暗加RM适配。RM仍保留正确方向的删根到rest边缘律chi-square、同一个方差差额、条件期望内的随机根方差因子、固定实尺度的全记录次序和完整V。二次小时间得分上界没有被换成CV28相对误差结论。本阶段复核采用与范围，不再增加这些数学结论的票。

## P2.4 五导航六hunks与全文件逆变换

|导航文件|before 字节 / LF|after 字节 / LF|hunks|
|---|---:|---:|---:|
|ENTRY.md|36563 / 233|38063 / 243|1|
|README.md|60204 / 324|61342 / 332|1|
|input/README.md|37754 / 276|39010 / 284|1|
|work/ledger.md|146577 / 1098|148333 / 1108|1|
|work/open-estimates.md|111374 / 1369|112750 / 1377|2|

本人完整读过navspec全部134 LF及assembly中的全部新导航文本。五个before cache分别逐字等于第35批真实immutable raw和其manifest；每一hunk在实际应用顺序中有唯一old匹配，逆序有唯一new匹配。所有whole-file正向结果等于当前canonical文件，所有逆向结果等于完整before文件，不能只凭hunk外观宣布旧文保全。

新导航确实区分“已付非孤立根一阶得分的绝对时间积分”和仍未付的移动Hessian/初始四阶相对费用。原完整源、实际共同输出、均值内平方及原题全部量词保留；开发48明确排除。旧导航3300 LF在第一阶段只作字节核定，本阶段新读的是全部变更及其封装，配合whole-file逆变换；不把它改称3300 LF历史数学正文的新全文审查。

对10份已组装Markdown逐个检查了 **978** 个普通相对路径候选，全部指向现有文件或本批明确计划的最终报告审稿/绑定审计。没有数学表达式误识别，也没有其余未解目标。另查这些文件没有reference-style定义、图片链接或HTML href/src漏在此类扫描之外。新最终审稿在写入后另行按其canonical目的路径扫描；这些检查涉及路径存在性，不是外部URL可用性、公式数值或全站锚点验证。

## P2.5 原始收据、全树基线与尚待发布的范围

实际第35批仍为 commit **56ed875ab096b6dee08cf69cd0dc6506c6b605e7**，own tree **a77fbe48f87051cf0b3fbe2620f520a604dc026c**。其完整331 LF收据和31 LF操作记录在第一阶段本人新读，13份raw共1319389 B与575项完整基线已核。它实际只有1 tree /1 commit /1 nonforce expected-parent CAS，无放弃候选或拒绝；不能把其他自然批的事件搬给它。本阶段复用同身份收据及raw缓存，未声称自己新做了一次HTTP发布后读回。

初始36的11:27:14 main是61419cb74066e07578bc85bf318059d0393ee1d6。新preassembly于12:10:31读取的main是 **bc175f5bff3d515466877fba44e8a886c1953bf3**，root为48bce3fcb3eada0b64919cea5801f3bddf3645aa，research为182da41bce06aa4befb071b483cf82702a3e6b76。其raw为199962 B /5012 LF，SHA256 1a3d2352412efd6c9825ae4014dd298bc6c4ce8186d88d3686775165df62d5ca，blob 1f597f04c36459c82d984448c49b5a4f4058e95c。

两次snapshot的每个ref/commit/root/research/own衔接及13个子unit元数据均独立核验；两个own完整575项都等于实际35。preassembly的新peer commit消息和多个改变的foreign child哈希只是并发/路由信息，没有读入其证明正文或新增采用。process检查也只是PID/名称元数据，不能认定旧会话后台已终止。旧后台终止和未发布内容恢复仍为UNKNOWN。

assembly在12:10:44.490309一次组装；source于12:11:27.398732写成、12:11:27.422012冻结。本人12:16:30的whole-local核验得到当前 **575 blobs +6 dirs =581 entries**：与实际35相比只有四数学复制、报告、source这6个已出现的新文件，以及五个导航修改。564个旧非导航blob逐字和mode保全，0旧删除，目录集合不变。把这6新增移出并对五导航取精确逆变换，整个own Git树还原到实际35；当前局部assembled own哈希为6580b9e033de44e1f4aca196e98119ef57aff598，不能把它叫作远端发布提交。

最终审稿与绑定审计仍是计划中的两个新增canonical文件；加入后本批应为 **8新增 +5导航修改 =13路径**，全own为 **577 blobs +6 dirs =583 entries**。最终audit、manifest、候选父提交核定、非force CAS和完整13raw发布后读回尚属后续root工作，本次Phase2 PASS不把计划写成实际成功。

## P2.6 角色、来源边界与完整记录

最终source已在failure_and_recovery_record.phase1_contributor_path中记录本文开头的代理路径纠正，正确作者侧身份也已存在于冻结角色和assembly。该修正不动第一阶段原件、不产生新审稿人，不改变MS一票、RM一票及祖先零新增票。第一阶段从3635 LF来源草稿压成1827 LF的等价索引序列化历史亦继续保留；本阶段未重写它。

DSS、ADC、ADS仅按各人的真实既有范围采用。本人RM审查曾完整读六份FE/ID原文及其审计；root的对应两个peer审计没有新全文阅读，两种范围在source中正确分开。旧完整Q、有限孔洞及fixed-R极限接口的采用仍归DE及其原祖先，不移用四维Gaussian标度结论，也不把新wrapper当成新的外部证明。

本阶段没有失败工具调用或截断读取。第一阶段的路径笔误在其正式交接之后由root指出并由本人确认，故以这份后续记录纠正；不把它隐藏为“全历史无错误”。root此前的文件名路由、旧数学包的显示修复和真实35的既有历史也按原记录保留。另行NH48审查已暂停在新审稿草稿尚未最终交接的阶段，完全不属于本批数学输入或票数。

本阶段只新增本最终审稿和其最终source，未改任一冻结稿、第一阶段两件、canonical、其他unit、指南或远端。程序只处理文本/JSON、UTF-8字节、hash、路径、目录与Git树元数据；没有数学程序、枚举、模拟、符号/数值checker或旧测试。正式交接须在两新件最后写入后的本人全文读回与外部身份核定完成后进行。

**本阶段结论：第36批同一份报告的完整采纳及最终来源/复制/导航核验通过；零新增数学票，原始完整问题OPEN，实际发布待后续独立收据。**

---

## 第一阶段原始审稿：以下全文恰一次逐字保留

# 第36批完整采纳审查：Phase 1

2026-10-09 UTC。Unit：Ising 3.3.5。报告作者：/root。完整非作者采纳审查者：/root/gram_pair_review40。

**Phase 1 结论：PASS。** 本人完整审查冻结的第36批报告、作者 freeze、指定输入与实际第35批基线，没有发现必须修订的数学采用或来源问题。后续 source、四份数学文本复制、两句报告状态替换、导航组装及最终绑定仍需 Phase 2；本件不把尚未发生的组装和发布记为完成。两个阶段共用一张本批报告采纳票，不增加 MS、RM、RV、FE/ID 或其他祖先数学票。

## 1. 精确对象与个人范围

| 对象 | bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| batch36-report-draft.md | 16674 / 276 / 0 | 3c163c2ac283fa7ebe9d7ed7d9ebaa2aaa2a90502ed2e6278d946767b38eecab | b4c1a6eaeb9f25e13f76d70c108c5bbc66820357 |
| batch36-report-author-freeze.json | 15844 / 313 / 0 | 933c91eb9b7ec7a52a18c646041280818390d6d3e33893ef9796cde9305c13dc | 9c52927c65018f5601d636a9dc19c63d8c3a6cac |
| batch35-final-readback.json | 16507 / 331 / 0 | 9988d97723b0f752e0e3776562779d296e1fb0ac549e7c0228946e63806115d7 | 4092cf437ea638d7e2de0aceeb9f3bfba11a4032 |
| batch47-root-review-intake.json | 8947 / 160 / 0 | 2559ae337d5b15640e6a70ca1020731b7fad50386605374a6a26490e04a08e4b | 8ab0cfcfc9229efbded6cd88259d6a63801f484d |

本次本人新全文读报告 1–150、151–276，freeze 1–170、171–313，实际35 receipt 1–180、181–331，新 RM root intake 1–160，以及 actual35 publication-operation 全 31 LF；均无截断。另新读 CV 324–450，核对 CV23–28 与原预测残差边界。本人刚完成的 RM 五件共 2339 LF，以及此前 MS 五件共 1288 LF 的完整数学审查及最终自读回，按下文精确身份复用；没有重复宣称本次再全文读这些十件。

原题 19 LF、guide 31 LF、root 原来源 intake 204 LF 与 MS root intake 209 LF，复用本人开发47时的完整亲读及本次重新核定的相同字节。RP 266 LF、CV 494 LF、RV 五件的此前完整亲读和 DE 232–371、FD 209–252 的本人有界亲读，也按既有准确身份复用。PM 只作报告作者来源范围与身份核验；没有把 root 读 PM425–550 或旧其他文献的行为转借给本人。未读 AGENTS2.md。

初始36的 4914-LF JSON、实际35的完整575-entry manifest、parent/candidate/post snapshots 和13-file raw cache，只解析并核对文本／Git树／路径／字节元数据。初始36除了575个已全部逐项比较的 own entries 数组以外，其 ref、commit、root、research、13-unit census、状态与范围字段均在完整语义投影中亲读；不是4914行数学正文阅读，也没有新读其他 unit 的证明。

## 2. 原题与报告层次没有被缩减

原题仍要求指定三维最近邻、零场、临界 free 无限态，存在固定 \(\Delta_\sigma\in(1/2,1)\) 与 c>0，使全部 a↓0、无抽子列的场在 \(\mathcal S'\) 中收敛；全部实 Schwartz 混合矩收敛，极限满足 scalar OS 全部原要求，至少一个测试的边缘非 Gaussian，并有离对角光滑、规范化二点函数和完整 Möbius 协变，包括 special conformal transformations 的有限域条件。报告首节的概述明确回指未改的原题，末节继续保留所有缺口，没有把对象降为一个测试、某子列、某固定尺度或仅相似变换。

报告正确区分 MS 的有限图指定非孤立根恒等式、RM 的适配漂移／曲率改进、RM 的原模型固定-R完整记录传递。一般有限铁磁图与原三维无限态的结论分层清楚。它未将第35批的森林 GL 限制搬到 MS/RM，也未把 MS 的有限图 SDE 直接声明成一个无限维 SDE。

## 3. MS 的采用完整而且不多加适配前提

报告保留完整非负源 X、原 F、V、同一次隐藏 spin sample 与共同 Gaussian output。未观察坐标 q_i=0，但 X 不随观察集合截断。原 source-plus-vacuum 的 endpoint 权重、重复物理标记、normalized counting \(2^{-|U|}\)、删点与 incident interaction、补图均值零延拓都与已审 MS/NL/NW 一致。

对非孤立根标记 \(\phi_k=1_{\{C\ne\{k\}\}}\)，正确的量是
\[
 A_k=c_k-S_k=F_kE_{\mathcal Q_k}[R_C^2\phi_k],
 \qquad S_k=w_kr_{\{k\}}^2,\qquad a_k=F_kp_k.
\]
全场 cap \(0\le A_k\le a_kv_k\le a_k\) 明确归 RV28。MS 的 root drift 抵消以后，K 的 root 项与非root两项均保持原系数、正号及完整 source。FKG 用于任意实场的 covariance 与非负源；没有从零场高阶累积量符号推断 mixed-field 符号。

报告展示的 β、K、条件 Doob–Meyer 和 Itô 能量界，均是已审的 MS1–17 在同一原 law 下的结论。当前分节明确说 MS 恒等式与 cap-based 得分预算不需要 RM 的 \(q_iF_i\le\alpha w_i\) 适配条件。该澄清消除了第2节统一记号可能造成的额外前提印象。

β=2F√q 乘原 current mean，所以除以4F²得到的确是 \(p_k^2/4\) 的原平方均值得分预算；不能换成 current 二次矩。p_k=0 时 A、β、K 均零而 c_k=S_k 可非零；F_k=0 不分配 normalized Q。T→∞ 是完成每个有限时间预算之后的单调极限，报告没有把它称为无限体积结果。

## 4. RM 漂移和条件传播的采用

有效块 I_*={q_i>0,F_i>0} 与源外连通块分离正确。零 w_i 和零 F_i 都按未除法条件处理；源外分量的任意大 q 不进入 \(\rho\le\alpha\)。协方差 PSD 及 DSS 的逐项 mixed-field 上界给有效块 op 控制；报告没有假设 full/deleted covariance 差是 PSD。

辅助 ν 是删根 rest law，π 是 actual posterior 的 rest marginal；\(d\pi/d\nu=r\cosh H_k\)。条件方差恒等式正好对应 \(\chi^2(\nu\Vert\pi)\)，而不是反向。π 下有符号向量的 Cauchy–Schwarz 得
\[
 r^2\sum_{i\ne k}q_i(\delta_i^{\{k\}})^2\le\rho(v_k-r^2).
\]
源外零项允许报告把有效块的和写为全部 i≠k，没有加入未控制的率。

同一 \(D_k=w_k(v_k-r^2)\) 在 \(K_{\rm cov}\le\alpha(A_k-D_k)\) 和 \(K_{\rm sing}\le\rho D_k\le\alpha D_k\) 中抵消。随后加 root q_kv_kA_k 得相对漂移 \(K_k\le(\alpha+q_k)A_k\le2\alpha A_k\)。包括 w_k=0<F_k 的 q_k=0 分支，最后一步合法。两自旋 θ>0 家族证明的是 universal drift 常数的锐性；报告没有升级为原三维平均预算反例。

两个条件传播式的方向和因子正确：随机 \(\int_s^T v_k\) 留在 \(\mathcal F_s\) 条件期望内。时间改进为 \(p_k^2(1-e^{-b_kT})/4\)，不是把这个时间因子再平方。报告以同一真实完整 output 解释各项，没有独立化组件观测。

## 5. 曲率、T² 与原 V 归一的采用

正组件和的 log Hessian 下界来自两份各自 PSD 的 weighted spin covariance，以及 log-sum differentiation 多出的 PSD gradient covariance。有效坐标上
\[
 \nabla^2\log A_k\succeq-2\rho I.
\]
a_k>0 时 A_k 在全部有限实场严格正，故位移论证和全域 cap A≤a 可用。由半凸性得 \(4\rho A^2\log(a/A)\) 的 β² 上界，随后得到 \(4\rho a(a-A)\)。报告正确保留其前提和 ρ/a/b 为零的分支。

\(\psi_b(T)=\int_0^T(1-e^{-bu})\,du\le bT^2/2\)，配合 \(\rho b_k/2\le\alpha^2\)，给
\[
 \mathcal E_k(T)\le p_k^2
 \min\{(1-e^{-b_kT})/4,\rho\psi_{b_k}(T)\}
 \le p_k^2\min\{(1-e^{-b_kT})/4,\alpha^2T^2\}.
\]
两个上界取 minimum，报告明确没有相乘。

原 α=1 时，\(\sum_kq_kF_k^2p_k^2\le V\) 给完整 V 归一的补偿三阶得分积分界 \(\min\{1-e^{-2T},4T^2\}\)。β 中的 singleton 补偿不能删去，4 的来源与 \(2F_k\) 的平方一致。非负求和、root 因子、源、V 与 current mean-before-square 都保持原样；本批没有改用 J 或 T0 作分母。

## 6. 固定-R无限态和完整路径的采用

每个实 R≥1 先固定，w、λ、q、F、V 与 full X 一直是原高斯 profile 的量；finite boxes 使用同一 q1_H 和确定性 source tail，不引入 λ_H。原 Q 及 complete-record TV 明确归旧 DE Section6 的 FE/ID 输入。只条件化原 ordered pair 的第二 endpoint y=k，权重是 \(w_kF_k/V\)；source 的无穷 support 不等于无穷多个同时 physical marks。

报告的 M、M_C 是实际 free finite-hole 概率态中的归一指数矩。它保留 \(\ell^1\) field 的统一于 C 指数包络、同一 current record 的可数空间 TV／点态传递和正确补图 kernel；没有把 conditioning 原 spin on current 当成 fresh complement，也不写无穷 partition quotient。

原 Gaussian q 同时满足 \(\sum q_i<\infty\) 和 \(\sum\sqrt{q_i}<\infty\)。后一条件给完整 reference Wiener 的连续 \(\ell^1\) 路径及任意固定指数矩，有限 Gaussian 平移恒等式给原 actual density \(e^{-T\sum q/2}M(h(T))\)。报告保留共同参考空间和 finite H 外的纯噪声理解，而非换外层 law。

β 的 \(12W_R\sqrt{q_i}\) 与 K 的 \(5W_R\sum q_i\) 界控制可数 tail。先识别原 current mean，再以强 time/path ℓ² 收敛传递平方；bounded finite-past cylinder tests 经 monotone class 给完整过去的条件等式及不等式，随机 root-variance 因子有界可同时传递。报告没有偷用 finite-prefix innovations=complete innovations，也没有宣称 countable stochastic integrals 收敛。

逐个固定 R 传递同一终值常数，不表示得到 uniform-R 的 current TV 速率或统一外盒阈值。所用 W_R 等包络可以增长。报告对 finite T、infinite time、outer volume 和 original scale 的顺序没有交换。

## 7. RP5、CV28 与下一接口保持开放

本人新读 CV324–450 确认：CV25 的 cubic-normalized estimator error 仍有加性2t；CV28 所需的是所有原实 R、\(0<t\le\tau\) 上以 \(t^3V_RJ_3(R)\) 为尺度的相对上界。即使只固定一个正 t，该上界也未由当前输入证明。报告正确指出新 \(\mathcal E_k\) 的 T² 界并未识别为 CV25 的误差对象，因此不能直接代入并宣称降阶。

RP5 仍是原联合似然／同一真实 output 下的 moving Hessian/Gram square，分母保留初始第四能量。一次 field derivative 的时间积分、root variance 比较、初始斜率或局部有限图例都没有支付它。报告对任意 marks、高阶 source-sensitive relative tensor、正宏观第四幅度、固定幂全网格场与共形量词均留有明确缺口。

第35批的 bubble-square 下界和较大消失强度充分窗口按旧 RV 保留。开发48及随后的完整源族绝对 Hessian 候选没有进入本文任何结论。本报告可以提出后续 Hessian 或预测近似方向，但没有把尚未审过的候选记为已付。

## 8. 数学原件、来源身份和三份 root intake

| 原件 | main / source / freeze / review / review-source LF | 采用和票数 |
|---|---|---|
| MS46 五件 | 175 / 192 / 203 / 160 / 558 | 本人既有完整非作者数学票1；本报告新增0 |
| RM47 五件 | 404 / 376 / 311 / 176 / 1072 | 本人既有完整非作者数学票1；本报告新增0 |

freeze 的22输入全部匹配。六份数学 JSON 原件分别是 MS/RM 的 author-source、freeze、reviewer-source；其直接字典共120个现行 path/hash 绑定全部核定。作者和 root 是实质作者，child 属作者侧；root 的完全亲读、数学作者检查及本报告采用均不增独立数学票。Peer FE/ID 的人员与来源披露保留，不凭 unit 编号决定结论。

三份 root intake 时间不同：MS final intake 为11:00:04；47 source intake 为11:07:07，早于 RM30–33；47 final review intake 为11:47:30，记录其后实际整包接受。本人对前两件的完整亲读属于开发47的准确旧阅读，本次新读第三件；不会把早期 intake 当作最后404-LF稿全读证明，也不转借 root 的 FE/ID/PM/primary 行为。Root 新 intake 正确区分其四份 FE/ID数学主文／审稿的全文，与未新亲读的两份 source audits。

本次合计核对11个指定 JSON中的181个现行 path/hash 绑定，涉及60个命名目标，全字段相等。另有 freeze 的 $.history.initial_report_identity 明示初始276-LF报告16329B、SHA f6d6636c…，是前冻结版本历史，不是当前16674B、SHA3c163c2a…的 identity；没有把这一条作为现行 mismatch，也不宣称重新获得其旧全文。具体指针和完整身份在 companion source 中保存。

原有 pending/unfrozen 状态、作者前冻结修订、root 各次实际阅读、本人 RM 的 peer-audit 展示修复和 source-only 时间/FKG更正都保留原件。没有补写旧 source 以伪造当时已经完成的审查。

## 9. 实际第35批和575-entry基线

实际第35批 commit 为 56ed875ab096b6dee08cf69cd0dc6506c6b605e7，parent 为 1a31f4795a14620871a13422cc9085e5d9da12f8；root tree 为 a1dc2b6000d127e724e03608dc47b4d4082a8fa5，research tree 为 1aabff6f4b4acb88440f78826d2fe8bd0f15a6c6，own tree 为 a77fbe48f87051cf0b3fbe2620f520a604dc026c。新全文读的 receipt 与31-LF operation 一致：1次 tree、1次 commit、1次 nonforce expected-parent 更新，0拒绝、0弃 tree、0本次读重试。不能把实际第34批的不同历史挪到35。

本人逐项比较35 parent/candidate/post的完整 root/research children 和 own metadata，验证真实 parent/ref/expected SHA、candidate tree、published commit 的唯一 parent 及 post main ref 链接；所有 foreign children 从真实35 parent 保留。13个 immutable raw cache 的总1319389 UTF-8 bytes 与 receipt、manifest及当前 canonical逐字一致。这里是本人对已保存原始 raw 的字节核验，不冒称本人重新执行了 root 的 HTTP 下载或 publication finalizer。

初始36在11:27:14观察 main61419cb74066e07578bc85bf318059d0393ee1d6，完整 own575与上述真实35 manifest相同。其 commit message及13个 research child只是并发元数据；本批未新读其中其他 unit 的正文。全部13个 census条目与 research children匹配，地位均为 equal。

本人还直接对当前 own所有569个文件作字节/文件模式/目录层级核验，重新计算 Git Merkle树；得到同一 a77fbe48…、569 blobs、6 directories、575 entries。所有初始、candidate、post own数组均完整非截断且逐项相同。五个导航以真实35 raw／manifest／当前local三方固定：

| 导航 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| ENTRY.md | 36563 / 233 | 8b13165c9dd22363f43f4545ac298101aa44e273db957344b885f981006d4107 | 5a9969d8533bd964db49d015995f044aa99457a1 |
| README.md | 60204 / 324 | 592a806c326dad7cd2e54f76759a67e5ffde1872dc0b1e16e4b8eefd3db8098d | b8eba4616086c952fa1a1c1e54e92aca53ab38b7 |
| input/README.md | 37754 / 276 | 853f54078b5e9cc7dd72cd49227c1389c1a4e35248ca7db9f23e15ad7f6837a5 | 82260e0e9a968da3b481728714df837cffa7f6dc |
| work/ledger.md | 146577 / 1098 | 0d953eb3b7e1472de9bd0b626f8b9d7ef000bb33d1c9761f04832ee84d89613f | acc3fab8511abf32baf97993f6975ef8d83c619a |
| work/open-estimates.md | 111374 / 1369 | fa3e80e1b6ef4e12ca9c7be1ded42eba8076e62a1d271c271d467124954481a7 | 78f7bed1870b00fa0095271d480d934ffe2ff69f |

导航全文件在此只作字节基线检查，没有冒称本次再读其3300行旧数学或状态。其余564个旧非导航 blob 是后续应逐字保护的范围。Local guide cache 998B 与 remote root guide997B是分别保留的既有身份；没有声明它们互为逐字副本。Remote guide在actual35与initial36之间未变，guide和AGENTS2内容没有写入。

## 10. 后续允许的精确组装

| 冻结原件 | 唯一拟 canonical副本 |
|---|---|
| batch46-nonisolated-root-score-payment.checkpoint.md | work/nonisolated-root-score-payment.md |
| batch46-independent-review.md | work/review-nonisolated-root-score-payment.md |
| batch47-root-mass-relative-propagation.checkpoint.md | work/root-mass-relative-propagation.md |
| batch47-independent-review.md | work/review-root-mass-relative-propagation.md |

这四件应原字节复制。六份数学 JSON的各自角色和历史应完整绑定到本批 source；不得因采用而重写原 pending措辞。八个新增路径还包括 output/batch-36.md、work/review-batch-36.md、input/batch36-source.json、input/batch36-source-binding-audit.json。11:54元数据检查时八件均尚不存在，当前canonical只有真实35的569旧blobs。

报告只允许 LF7、LF276 两个完整状态句作后续字面替换；原句均恰出现一次，行位置吻合。LF264 已陈述数学审查完成，明确不在可改范围内。Phase2须核完整报告正向及反向字节相等，保留整个冻结原稿；本票不许可其他数学、来源或范围改写。

后续计划为8 additions加5导航changes，共13 changed paths、0deletion，最终577 blobs加6directories即583entries。五导航的具体hunks尚未在本阶段冻结，本阶段只核允许路径及真实基线；Phase2须再审每个实际hunk和全文件逆变换、全部source新wrapper／原始JSON恢复、最终审稿绑定及相对路径。实际新父提交、候选全树和nonforce ref更新必须在发布时核定，不能把本阶段的PASS记成已发布。

## 11. 真实过程和交接规则

本次Phase1截至写稿没有工具失败或展示截断。唯一非现行identity是freeze明确保存的旧报告历史对象，已准确分类，不是修复冻结稿。Root前冻结的猜测路径为空、早期276LF文字修订及旧35事件均在原freeze/receipt保留；本人不把它们改写成自己的操作。

本次仅新写本审稿及 batch36-report-review-phase1-source.json。原数学稿、审稿、来源、freeze、canonical、guide、其他unit及远端均只读。工具只用于文本、JSON、字节/LF/CR/hash、路径和Git树元数据，没有数学程序、枚举、模拟、符号／数值checker、旧测试或任何成功builder重跑。

旧会话后台终止与未发布内容恢复仍 UNKNOWN。当前树相等只证明所核定基线的一致性，不能证明旧后台停机或未知工作已恢复。两阶段报告票仅在各自实际范围内成立，原问题仍 OPEN。最后完整自读本件与 companion source 后，以外部精确身份正式交接；Phase2完成前不追加数学票。
