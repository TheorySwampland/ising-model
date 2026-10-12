# Batch 027：完整行政整合范围审查

**Ising 3.3.7；2026-10-12 UTC；scope reader：peer032。**

**结论：行政 scope PASS，当前冻结输入无必须修改项。** 本记录核对完整科学报告与已审 PSB v2 的一致性、来源及真实接收、精确版本保存、README 历史与计划发布边界；不构成 PSB 的第二份数学独审，不为旧 PK、CDG 或 peer MB 增加审票，也不表示 batch027 已经发布。原始完整非 Gaussian 三维临界 Ising 共形标度极限问题保持 **OPEN**。

## 1. 授权对象、角色与判定范围

Root 正式交付后，本人只创建本文件。PSB 的数学形成者是 **root / Lacia 与 audit_response**，完整新非贡献者数学审者是 **audit_020**。本人没有参与 PSB 候选形成；此次首次完整读 PSB main、review、accepted handoff 的用途是行政转录与范围核对。不能把读到完整证明重新命名为另一张独立数学票。

本人此前形成两份本批来源记录 remote-update-027 与 positive-kernel-source-audit-027；其旧证明读取是已公开的来源角色，不是 PSB 形成或完整数学审查。本人既往在 DBM/CWR/MIO/MISR 的作者角色，以及 FQE/MSC/MSIL/CDG/MCI 等不同对象的审者角色，也不延伸为本批新票。随后排队的 028 iid-mixture 手推有独立形成归属，在本次 scope 期间暂停，不并入 027。

本次重新实际全文读 root AGENTS.md，未读 AGENTS2.md；亦实际全文读 own input/problem.md 的 1–18。固定原题中的模型、归一化、全部实网格与联合结论以这份原题为准。行政结论只绑定下列实际冻结字节；后续真实 root 接收、manifest、commit、ref 更新和远端读回都仍是待完成动作。

## 2. 本次完整实际读域与对象身份

以下路径均相对于本 unit。表中的全文是实际分段显示并阅读；字节读取、hash 或 JSON 解析不自动记成语义全文。

| 对象 | Bytes / LF | Git blob | 本次实际语义读域 |
|---|---:|---|---|
| [科学报告](../output/batch-027.md) | 26065 / 281 | 591dcc61d41a5f38b099f2e3bc6dae00764ee615 | 全文 1–100、101–190、191–281 |
| [来源总账](../input/source-027.json) | 22103 / 312 | ea119ecbb740cf87c87ce5d550f8602413c61886 | 全文 1–105、106–210、211–312 |
| [审前 formation](batch027-formation.md) | 15086 / 74 | cc7be3d2019713f449f0eedfd8bc3a15a756add6 | 全文 1–74 |
| [README](../README.md) | whole 115872 / 546 | 40f8b06fdf56a0bdc7e03001b72b80d40a349474 | 新 prefix 全部 1–18；其后 528 LF 只作 exact-byte preservation，不称新全文历史阅读 |
| [PSB main v2](../work/plane-source-bayes-score.md) | 35648 / 486 | 84eea3e0c63918bf4d0e652444211a74d2337c6c | 全文 1–125、126–245、246–365、366–486；十节、PSB1–43 与未编号证明全部读到 |
| [PSB 完整新 review](../work/review-plane-source-bayes-score.md) | 38627 / 246 | dd1dba74053e1651e5310a2162407f8f25198400 | 全文 1–85、86–165、166–246；十七节全部读到 |
| [PSB accepted handoff](plane-source-bayes-score.md) | 25694 / 167 | 4d47fdf81b4741eadcac3a4ce5aeb9fa9e69e2fb | 全文 1–80、81–167，含全部版本反馈及实际接受 |
| [实际 026 publication receipt](publication-026.md) | 5560 / 46 | d039da7aad64621a86d7331a3d2208ca495e21f3 | 全文 1–46 |
| [实际 024–026 Forum 记录](forum-batches024-026.md) | 12400 / 97 | 40b9dec0e75bc11a52cc442e527f929ee16c1eec | 全文 1–97，含 17–97 的完整 81-LF 提交／读回 body |

相应 SHA-256 依上表顺序为：

1. Report：c65f62d1207f04c9283be7e1d64a1442cd655b5a25b06a4163405f17132df2eb。
2. Source：3e3bce8050b5cafa1e290365e78389b625834ac6d6dd04b1742f60c1c7e4afa4。
3. Formation 74-LF 前缀：056fb71a9ac408339afd4bfefb159a3fa8f7750436e08df02fc6aa74de69f48d。
4. README whole：89dd52171b648eb9b51f451702fb04cf34556b5258accf979e0197172a072a68。
5. PSB main：2e56c63a7f62103a8aaf1642e2a375ec0eacac7a70afb15c7a798f17a7205d68。
6. PSB review：6fb8b1d37ebd667de27e4ebd7544ba72ea4e4277311b5e73ba51851ad971568c。
7. PSB final handoff：0a7734bf6bafed0f417b8c4e49f9fd7fd9da313f247b6b8d474dca165911712f。
8. Publication026：cae37a92489862ef8c74bdcfe1b2c6f569fe5c3cdd56bfd397509f60f27ba39a。
9. Forum：d08daa0b316a74454145029a44aab8feb4de154678946a7416d82fd6808b923b。

本次实际重算字节，并逐项与 source 中对应 metadata 比较；所检 bytes、LF、Git blob、SHA-256、CR=0 和 final LF 均吻合。不存在由“metadata 取得成功”冒充上述完整语义读稿的步骤。

## 3. 两份本人来源记录：保留旧全读，不虚报 fresh whole

| 输入 | 精确冻结身份 | 原实际完整读回及本次动作 |
|---|---|---|
| [Remote-update-027](remote-update-027.md) | 23307 B / 233 LF；blob ab7900f1ae75b39cdfe32cea282efa22f9e0c7f7；SHA ac93e558eb8accec9240cace09fce8bc467238eb261172905c0f62f23cf68134 | 本人作为记录者已实际完整读回 1–233；原冻结后 clock 18:53:12 UTC。本次重核完整 identity 一致，未称再次 fresh whole。 |
| [PK source audit 027](positive-kernel-source-audit-027.md) | 21821 B / 236 LF；blob 37ef07789635a57e7b88a2f462e0ff8c6cf79e85；SHA b834f9da24f4cbb2a40e622b334eceb41fd3ff69be1db2e727cafdd23d072065 | 本人原实际读回 1–80、81–160、161–236，最后三处澄清又读 45–49、62–69、128–135；身份后独立 clock 19:18:22 UTC。本次重核相同冻结 identity，未重新宣称全读旧 primary。 |

Remote-update 的 fixed pin 是 e1b8039a7b5697e417034656ee580833b81ded1d。原记录中 .6 batch33 报告、MB 完整 main/review/actual acceptance 的读取属于本人；NV/TI/QC 保留报告级采用，其更早祖先按原记录的未读或有界范围处理。Root 完整读了本 intake，并不因此读过 MB 原证明。PSB 作者只采用报告／角色比较背景；完整新 review 也明确未把 MB 或该原 current/independent-replica source 当作 PSB 前件。

PK source audit 的全 PK605、旧完整 review100、IF159、必要定向源及外部原文读域均由该冻结记录承载。当前 source、main、handoff、review、report 和 formation 没有扩大成每位参与者均新读相同原文。本 scope 也不把本人的那次来源工作改成 PSB 全对象数学审查。

## 4. v1→v2 的实际版本与接收链

本次实际读取 handoff §7 的完整 old/new 文本，并在内存对当前 main 精确逆向两处替换。每个 new 文本恰出现一次，恢复后改变的行号恰为 **3、275**；没有写回任一数学对象。

恢复的完整 v1 main 是 **35637 B / 486 LF**，blob **dd33b46a7d56e5f7077a17c175da834f713ecf07**，SHA-256 **7bb7256c4d4065d271a0410289471cbf7815f8e15ea1d9c62e0d61186a2151e3**，与全部审稿／形成记录一致。LF3 是版本标记；LF275 是唯一的数学范围澄清：未归一化最优响应的等价在两方向都先要求 \(z\) 有上界且远离零。已编号公式与其余证明全部保留。

两个 handoff 历史前缀也由本次实际字节切分重算：

| 前缀 | Bytes / LF | Git blob | SHA-256 |
|---|---:|---|---|
| 原 v1 prehandoff | 19226 / 119 | 6a963affd2cb8506b26184527f2a5956b6bb0c9d | 5eaa338decbc6f49aa59ffbda361a1eeafe9a681600e90128eb2c50b243c9b90 |
| v2 审前 handoff | 22525 / 153 | 649e8888c72c9fae3cfbb5f974ab6146730e1980 | 72d44293f46baf898b1e0cf6f3fff5dcf8ed2af952e1390b46d10929ffbe6d1c |

作者 §8 的实际接受位于 154–167；前两级均精确保留。Main LF5 和旧 handoff 中仍有其冻结当时的 review pending，属于保存的审前状态；后置 complete review 与真实接受将当前链闭合，不需要也不应修改这些旧冻结句。

完整 review 记载审者实际全读 v1 后给出唯一范围意见，随后在 v2 冻结后重新完整读 main 1–170、171–335、336–486 与 prehandoff 1–80、81–153，身份后的 clock 为 19:47:47。其完整审稿自身读回、metadata 后的独立 clock 为 **19:56:30 UTC**。这是一项持续的 v1→v2 新独审流程，不是两票。

本次已实际读到作者本人在 handoff 159–167 的原接受：先完整读十七节 review 1–80、81–160、161–246，独立 clock **19:57:29**，随后无保留 ACCEPT 全部 PASS 与范围，只追加 §8；其读回／身份后的 clock 记录为 **19:58:18**。Formation 44 与 source 277–280 又记载 root 实际全读最终 review／接受，后置 **20:04:10** 的贡献者接受，以及原审者 **20:04:34** 对接受 append 的核准。各人记录的动作不替换为本人亲眼操作那些先前会话的声明，也均不增加数学票。

## 5. 原对象、源法与确定性区间的报告转录

报告 §§2–5 与 main PSB1–27、完整 review 对应段逐项一致。固定对象一直是原 \(\mu_{\beta_c}^{\mathrm f}\)、完整微观反射平面、非零有限非负 upper source \(w\)，不是新的 independent current 或 iid deletion 实验。

原 IF/FCS 身份的系数保留为
\[
 Q=(U-\theta U)/2,\qquad 2z=E v=V-C,\qquad
 E(Q^2\mid\mathcal B)=v/2,\qquad R=v/(2z).
\]
完整 \(Q^2/z\) physical tilt 的 plane marginal，与原同一 \(\mathbb B\) 下 complete q-component 有序 source marks、原 t colors 的 plane marginal 相同；全局 normalizer 是 \(z\)。主稿没有宣称 full spin tilt 后 q colors 仍 fair，也没有将 \(R\) 的预算用于 \(M_w/z\)、hidden-domain 或 full-spin density。

DSS 任意有限实 signed fields 经 WC 的 fixed-field free passage、固定 pattern 的 hard-pin limit、再完整 plane martingale 的次序，被报告准确保存。概率代价 \(e^{-2K}/\mu(B_\tau)\) 只服务固定 pattern。共同 a.s. 集来自可数 spin pairs 与有理 increasing cylinders，并不是对每个 null plane configuration 的 specification。

条件 FKG 与单点 finite energy 给
\[
 \nu_\beta=\operatorname{sech}^2(6\beta_c),\qquad
 \nu_\beta\sum_xw_x^2\le v\le V,\qquad
 0<\ell\le R\le\kappa=V/(2z),\quad\ell\le1\le\kappa.
\]
这是已审正源收缩范围；没有被报告扩大为 arbitrary signed-source Loewner covariance domination。DSS 与 IF/FCS 的来源所有权保持原样。

## 6. Bayes cone、熵方向、幅度和固定窗口

TV 约定为 \(d=\tfrac12E|R-1|\)，优化类是 \(0\le W\le1\)。报告完整保留
\[
 \sup B_W=2zd,\qquad
 4d^2\le J\le(\kappa-\ell)d,\qquad
 2d^2\le D(\pi_w\Vert\pi)\le\min\{J,\log\kappa\}.
\]
最优 \(W_*=\mathbf1_{\{R<1\}}\) 可取 even，但没有已证属于 FCS 非负系数 even-polynomial cone。因而两个原 complete-component deletion/repair 项不能各自套用 cone 的非负性；任意 bounded observer 的精确 response identity 与分别非负性被明确分开。

在 \(\kappa\le K\) 下，\(d,J\)、forward KL 和每个 fixed finite \(L^p\) error 的趋零等价。未归一化 \(\sup B_W=2zd\) 的双向比较另需 \(z\) 上界及远离零，main LF275 的唯一修订已准确进入 report139、README15、source34 和 formation28/36 的相应范围。

Reverse KL 仍是
\[
 2d^2\le D(\pi\Vert\pi_w)
 \le\frac{-\log\ell}{1-\ell}\,d,
\]
\(\ell=1\) 单独为零；没有统一正 \(\ell\) 时不并入 forward vanishing equivalence。Finite-window RN 是 \(r_N=E(R\mid\mathcal B_N)\)，\(d_N\uparrow d\)、\(J-J_N=E(R-r_N)^2\) 等均先固定源；无 arbitrary growing-window schedule 或错误的 supremum/weak-limit 交换。

## 7. H2-only、G 与无 H2/G 的新统一判据没有混用

| 合同 | 报告实际采用的已审结论 | 保留的边界 |
|---|---|---|
| 原固定有限 positive source，无 H2/G | 实际 RN、双侧区间、各 divergence 与固定窗口身份 | 只在 plane marginal；没有 fluctuation floor |
| H2，固定 \(c>0\)、\(1/2<\Delta<1\)、固定非零 smooth compact off-plane \(f\)，全部实 mesh | \(2z_a\to A_*=\mathcal Q(f,f)-\mathcal Q(f,\theta f)>0\)，\(\kappa_a\) 有界，\(\ell_a/a^{3-2\Delta}\to\nu_\beta c^2\int f^2/A_*\) | H2 本身未证；\(\mathcal Q\) 无额外 \(c^2\)，对角 Riemann sum 有 \(c^2\)；没有 uniform positive lower RN |
| H2 加额外完整 Gaussian branch G | 旧 PK33/CC31 已付完整微观 plane 上 \(v_a\to A_*\) 的每个 finite \(L^p\)，继而 exact TV 支付所有 mesh-dependent bounded observers | 不作为新 PK/PSB concentration 票；无 \(L^\infty\) convergence、速度或 reverse-KL convergence |
| 同一原态全部非零有限 positive upper sources，\(\kappa\le K\)，无 H2/G | 新 PSB36–43 的 positive-envelope qualitative modulus | \(K\) 固定；无已付正 floor、显式 modulus 或新原 scaling theorem |

新判据确实保持 \(X=U/\sqrt{2z}\)、\(Y=\theta U/\sqrt{2z}\)、\(S=X+Y\)、\(\Gamma_\kappa\) 对角 \(\kappa\) 与非对角 \(\kappa-1\)，以及 \(b=-\kappa_4(U+\theta U)/(2z)^2\)。报告没有把正包络换为反对称差，也没有用一般二页法的四矩吻合推完整 Gaussian。

实际已审路线先用 CDG/CP/WI 得全部复参数误差
\[
 e^{T^2(4K-2)/2}T^4b/24
\]
及所有 fixed-order labeled moment bounds，再用 actual conditional probability kernels 的 tightness、平均 self-product 和旧 abstract PK/ZZ rigidity。它调用抽象刚性而不是给 arbitrary source sequence 偷加 H2/G specialization。报告也保留了条件 variance 非 weak-continuous 的真实费用
\[
 \xi_L+2\sqrt K\sqrt{\xi_L},\qquad \xi_L=3K^2/L^2,
\]
先固定 \(L\) 取序列极限，再 \(L\to\infty\)，最后才用 \(R\le K\) 升级 finite \(L^p\)。

\(\omega_K(\varepsilon)\) 是实际 source class 的 supremum，空类取零；不存在已取得或 measurable maximizer 的额外断言。已审结论是 \(b\to0\Rightarrow d,J\to0\) 及其正 floor 的逆否判据；不是 \(d\to0\Rightarrow G\)，也不是有第四缺口就必有这个 plane diagnostic 的正 floor。相应标准 variance-squared deficit 仍除以 \((4\kappa-2)^2\)。Report193–251 与 main368–464 的该用途、量词和未付范围吻合。

## 8. 旧 PK 接收空缺、实际原证明与 JSON 校准

本 scope 确认 source、main、handoff、review、report 与 formation 均保留同一有界记录：在已检索的旧 PK 作者 handoff／batch013 档案中，没有找到“作者实际完整读旧 review 后 ACCEPT”的原记录。没有把旧 review handoff38LF、batch adoption、当前 root 接受或本次 PSB 作者接受冒充缺失的旧动作，也没有提升为全仓库不存在性结论。

另一方面，旧 PK605 与真正完整 review100 已被本人的来源审计、当前 PSB 作者、新数学审者和 root 按各自记录实际读取。新数学审稿明确列出所需原证明与原文读域，未用“缺少旧作者 ACCEPT”替代数学核查，也未因档案空缺自动判定旧证明为假。范围行政审查不再给那些旧源独立加票。

ZZ 官方来源的获取与阅读机制准确区分：本人的旧 source audit 保留 official HTML 的真实 HTTP200、精确 HTML/text identity 和全文 370-LF extraction 阅读；官方 web opens 的失败、Hardy 旧刊 OCR 与无 image pixels 的限制未被改写成浏览或视觉成功。Root 自己的官方 HTTP 重取、text repair 与原审者的缓存原文读取也各属本人动作，不相互借票。当前 scope 未新读那些外部论文，不增加它们的 fresh primary read claims。

Formation58 如实记载 source 冻结前 root 发现重复 JSON key 导致 review identity 被 prose 覆盖，随后拆为 review_scope 与 review_record 并全文读回最终版。本次用拒绝任何重复 key 的递归 JSON 解析实际确认最终312LF无重复 key；两个字段分别为 string 与 dict，完整 review bytes/LF/blob/SHA 恢复且与实际文件吻合。没有因此要求更改已冻结科学稿，亦不声称有缺陷版本曾被发布。

## 9. 026 发布与 Forum：真实历史，不预写 027 成功

两份实际记录本次均完整读到。Publication026 记载一个成功 expected-parent/non-force 更新及精确十路径 compare；Forum 记录真实 024–026 的一个 comment6131077839、81-LF body、读回17 comments与原16条未改。Created_at 为 null，没有编造远端创建时刻。这些当前语义读取不声称本人操作过其先前 ref update 或 Forum post。

本次另以 GitHub plugin 独立只读核对固定 baseline commit **fb22c4ebe822a3ba4c148fbdf56de3b2516a333e**：sole parent **f2185fdc71a2ebb7d1b090a8c61c32f231047a50**，root tree **abbf29cfbe8571198931765764d3ddbee44a474b**，committer date **2026-10-12T19:21:45Z**。固定 research directory 的实际 own entry 为 **d53e9b9a36f572e519dbd0d79dabbabc845804b1**，recursive tree 实际返回 truncated=false、477 entries、472 blobs。不是使用截断树或只复述 planned count。

本次没有重新穷尽验证 Forum 网络历史、026 的每次提交操作或所有 peer/shared 旧树；那些历史动作仍归真实 receipt。上面的 fresh plugin GET 只是对已发表 baseline 身份、own count 和后续计划的独立行政核对。所有 027 文本仍为发布前对象；没有本批 commit、ref update、canonical/raw readback 或 Forum 成功被预记。

## 10. README 与精确十三路径计划

本地 README 新 prefix 实际全文1–18，**3673 B / 18 LF**，blob **1fa8e8cadf0ee4139efbf77cbba6549036763b39**，SHA **7cbbf4a051551da857f3c18ed8fe0731fa6bbee5a1aa4ce0724e345ec3bd6c3d**。其余保留历史 **112199 B / 528 LF**，blob **d4ab9d8dc4110cf7e6f5884d6f1a91fc7ce59970**，SHA **851a253e132fb4834fc42f3f7c090cace48654c769aa9a0b1e9a773e8cfdc65e**。

本次从 fixed baseline plugin 取得原 README 全字节，只作 byte custody，不称新语义全读其历史。原件为 **113260 B / 538 LF**，blob **f39d452aaca22e6d7acda7496d9cdebdf8fd27ed**，SHA **ecb38c33c328d4735a9146ff0fbddebf6f9f6d28600ab79577fbea41f33bbed2**。唯一 literal “Batch 026 starts” 位于 byte offset1061；由此起的原历史与新 README 第19行起尾部逐字节完全相同。

Root 在 scope 期间另明确确认 manifest 的完整路径为 output/manifest-027.json。完整计划白名单为：

1. README.md。
2. work/plane-source-bayes-score.md。
3. work/review-plane-source-bayes-score.md。
4. msg/plane-source-bayes-score.md。
5. msg/publication-026.md。
6. msg/forum-batches024-026.md。
7. msg/remote-update-027.md。
8. msg/positive-kernel-source-audit-027.md。
9. output/batch-027.md。
10. input/source-027.json。
11. msg/batch027-formation.md。
12. msg/batch027-assembly-review.md。
13. output/manifest-027.json。

本次对真实 baseline tree 的完整 path 集核对：上述13项互异，其中只有 README 是原有路径，另12项在 baseline 均不存在。因此 **472→484** 是精确的计划计数；原471个非README旧 blob 必须保持原 path/mode/type/SHA。这不是说尚未创建的 manifest 或未来 candidate tree 已经通过远端验证。Scope、manifest 和后置 root formation append 的最终 identity 仍须进入实际 manifest／fresh-parent guard；manifest 自身 hash 不循环写入自身。

另外以真实 baseline path 集加本计划，检查 report、formation、PSB main/review/handoff 与 README新prefix的80个相对 Markdown 文件链接，均落在 baseline 或计划内。缺少某个旧文件的本地缓存不等于对应 published link 不存在；没有为此新建或修改旧源。

## 11. 最终范围结论与未完成的发布步骤

当前冻结 report/source/formation/README 与完整 PSB v2／review／真实 accepted handoff 相符，没有发现需要退回的行政或科学转录范围项。接受其作为 **一项已经完成新独审及作者接收的 PSB 对象的准确整合**，不是由本记录另作 PSB 证明判定。其 sole independent mathematical review 仍只有 audit_020 的一项 v1→v2完整流程。

全部原目标约束都仍明确为未完成：临界零场单位最近邻 free state；一个固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)；全正实网格同一 \(\mathcal S'\) law 与全部 real Schwartz mixed moments；同场非 Gaussian；完整 scalar OS 包括 clustering；smooth separated kernels、unit Riesz normalization；允许 finite image 的完整 Möbius／SCT 协变。H2、实际 compensated response floor、显式 Hardy/modulus rate 均没有在整合中变成已证。

028 remote intake、后续 iid-mixture/固定稀释消失准备、.4 root-star 报告筛选及 metadata-only later .10 changes 被明确排除。没有换掉实际 original source prior，也没有把 Bayes even optimizer 填入 FCS 小 cone，或将原 rung repair 删除后再称真实响应。

下一步应由 root **实际完整读取本 scope 后**记录真实接受或异议；若接受，只按既定权限追加 formation，保留当前74LF前缀。随后生成实际 manifest，并在 fresh remote parent 上核全部471旧nonREADME及所有peer/shared entries、精确13路径和 expected-parent 更新，再按真实结果记录 publication/readback。以上是尚待执行的边界，不是预记这些动作成功。

## 12. 执行、冻结与自身读回

本轮授权目标在写入前两次确认不存在。除创建本文件外，没有修改 PSB main/review/handoff、report/source/formation、README、两份 source intakes、任何旧稿、peer 或 shared 路径。所有 Python 均通过 uv run，只处理自行编写的文档、JSON、路径、hash、精确字符串逆向与字节保存；没有数学程序、数值实验、模拟、枚举、CAS、形式 checker 或旧测试。仓库网络只用 GitHub plugin，没有 git/curl GitHub 网络写读，没有 Forum/外部消息动作。

报告中已公开的 root 初始015 AGENTS2 事件继续保留；本轮未再读取该文件，也不通过重写过去记录来抹去事件。此次开始时一次旧工作区根 AGENTS 路径不存在，随后 rg 定位实际 repo root AGENTS.md 并全文读取；没有由失败路径猜读别的规则文件。

本文件保存后将实际全文分段读回，再重核它及绑定输入的身份，最后单独查询后置 clock。自身最终 bytes/LF/blob/SHA 与真实读回范围将在完成后另报 root，避免自引用 hash 与预记未来接收。该冻结后读回不增加数学票。**行政 scope PASS；原题 OPEN。**
