# 第 52 批采用核对：已接受 OC3 的报告、来源和发布集合

Ising 3.3.5，2026-10-12 UTC。采用核对者：/root/review_current_occupation。

**PASS；required 修订为零；本次新增数学票为 0。** 本审稿核对冻结 report-v1 对已经完整独审、真实作者接收的 OC3-author-v1 的采用，以及报告/source、精确副本、三份导航 diff、发布路径与计数。它复用我此前实际完成的 OC3 完整独审，不重投 OC3 数学票，也不把这次发布采用核对称为一张新的数学独审。

## 1. 冻结对象与判定范围

| 对象 | bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| output/batch-52.md | 10798 / 188 | 088190b309ee8e38bbd98f496f2f20e920d15c5ca6389b63100ce7573f3a186b | b18c1ad210b0c07d1dc6cca681f991d872e21b40 |
| input/batch52-source.json | 37858 / 835 | ae6165c0fc1d3f8db340316331c42eea5acc4098da9234cf92ece593830d12bb | 9926d7c40a1b9395b059f7e3a774bc01779effa7 |

判定绑定这两个精确版本及下文列出的三份导航结果。数学主体、source、freeze、原独审、作者接收及同行原对象都保留原始字节。冻结来源中的 pending reception 是形成时的真实状态；状态推进由本新增审稿给出，不回写旧冻结件。

[报告](../output/batch-52.md)、[本批来源](../input/batch52-source.json)、[OC3 完整独审](review-original-current-occupation-third.md)及[其证据](review-original-current-occupation-third-evidence.json)组成此次采用的直接载体。原独审覆盖 OC1–OC21、全部未编号证明、实验和来源边界，结论为一张完整 PASS、零必须修订。数学作者为 /root/advance_current_occupation，完整独审者为我；root 的协调、接收与发布、作者接收、旧 RP/HM/DC 或 WPT 的票均增加零张 OC3 数学票。

## 2. 本次亲读与准确复用

本人本次实际完整阅读报告 1–188 LF；source 依次读 1–280、281–560、561–835，覆盖全部 835 LF；三份导航完整 diff 分别为 ENTRY 21 LF、README 18 LF、input/README 17 LF。完整 diff 随后按冻结 before 和当前 after 重新生成，并逐字比对相同。

我还本次完整读了已复制入本 unit 的作者接收 1–107 LF 和接收证据 1–436 LF，并核对它们与原 occupation_research 对象逐字相同。一次合并展示未被用作全文凭据；随后对这两件作单独完整展示，实际阅读从首行至末行无中段截断。作者接收中记录的审稿 1–120、121–240、241–356 及证据 1–200、201–400、401–589，是作者自己的真实接收记录，没有转写成我的本次阅读范围。

以下控制资料也已实际阅读并核其绑定：batch52/report-freeze.json（199 LF）、pre-review-manifest.json（130 LF）、count-derivation.json（53 LF）、navigation-record.json（50 LF）、oc3-reception-confirmed.json（367 LF）、peer-raw-readbacks.json（39 LF）、copy-record.json（101 LF）及 new-link-record.json（266 LF）。第 51 批真实收据本次全文读 1–310 LF。

本次没有再把旧数学包逐件重读冒称为新工作。我此前已经实际全文阅读并独立重建的 OC3 main/source/freeze（460/307/62 LF）、本人最终独审及证据（356/589 LF）、RP/HM/DC 完整载体（267/387/154 LF）在重新核身份后复用。旧 AGENTS 的 31 LF 和完整原题的 20 LF 亦沿用本人此前真实全文阅读；没有读取 AGENTS2。batch38-source 仍只按此前亲读的 RP/HM/DC 来源定位范围使用，不宣称其全部 275 LF 已人工重读。

WPT 的同身份 pinned main/review/acceptance（440/132/78 LF）也是我此前完整阅读的准确复用。本人不把 root 本次从固定提交获取的 raw readback 记为自己的新远端获取，不新增同行或祖先审查票，不认证同行旧浮点程序。

batch52/baseline.json 的 6432 LF 整体作 JSON 机械解析、路径集合和 Git tree 摘要重构；这不是人工逐行阅读全部旧论文，也不是对基线全部数学内容重新审阅。三份导航采用“完整 diff 人工阅读＋before/after 全字节比较”，不宣称重新人工读完其所有历史正文。

## 3. 报告的数学采用准确

报告完整保留有限、无自环、自由边界、零场 pair ferromagnet，有限 \(J_e\ge0\)，原非负完整 source \(X=\sum_xw_x\sigma_x\)，\(F=Gw\)，\(q\ge0,\ q_iF_i\le w_i\)。原端点按 \(w_xG_{xk}/F_k\) 混合后，仍取 source \(\{x\}\triangle\{k\}\) 与 vacuum 整数 current 的全部正支撑 union 根组件，正偶数 multiplicities 和 vacuum 延长均在内。

重复 \(x=k\) 不移走标记根；零相关渠道按零权处理；\(F_k=0\) 时不形成归一化法则；所有 \(F_k>0\) 的未加权物理根均覆盖，包括 \(q_k=0\)。source-free 独立 coupling 块不贡献删除差，报告没有把活跃块条件夸大为全图无条件谱帽。原 Gaussian source/rates 的应用保留其实际适配条件，没有自行补出无限体积或临界尺度通行。

报告采用的精确结论与我原审稿完全一致：
\[
 F_kE_{Q_k}\!\left[M_C^3+3M_C\tau_C+
                   6\operatorname{tr}(AB_C^2)\right]
 =6[(GD_q)^3F]_k+U_k,\qquad
 0\le U_k\le4[(GD_q)^3F]_k.
\]
其中 \(B_C=A-T_C\) 是零延拓删除差，仅使用其对称性、逐项非负和 \(\operatorname{tr}B_C=M_C\)，没有假设 \(B_C\succeq0\)。两个指定的四阶 fixed matching 保留完整 source 并把 \(U_k\) 收成一条原 \(H_{3,k}\) 链；\(GD_qF\le F\) 的非负迭代完成付款。

报告列出的组件侧
\[
 \Delta^2(HL)=4M^3+12M\tau+
 8M\operatorname{tr}(AB)+32\operatorname{tr}(AB^2)
\]
与源侧 \(24H_{3,k}+4b^{\mathsf T}v+4W_k+4U_k\)、二场恒等式
\[
 b^{\mathsf T}v+W_k
 =2F_kE_{Q_k}[M\operatorname{tr}(AB)+\operatorname{tr}(AB^2)]
\]
均是已审原式的准确采用。减去精确二场等式后才得到三阶结论；报告没有把 \(\operatorname{tr}B^3\) 或 \(M\operatorname{tr}(AB)\) 的取消换成粗绝对值估计。根不乘 \(\sqrt{q_k}\)，有序/重复发生位置均保留。OC3 此处使用重复自旋恒等式，没有新增一般四阶删除符号、CJN 新前提或任意高阶 matching。

含保留费用的上界为 10，单孤立自旋 \(q=1\) 给 \(1+3+6=10\)；零根率的单正边例也按原实验给同一保留费用。报告正确说明这些例子不证明裸三阶的 10 最优。原 \(Q_k\) 三阶界只给 \(0<p<3\) 的一致可积性及二阶尾 \(10/L\)，没有宣称由 OC3 单独获得三阶本身一致可积或正参数指数矩。

WPT 所需的固定路径矩极限带有其自己的真实一致可积性支撑，故采用下常数 6 是合法的；三阶上界 10 不以 WPT 为前提。报告准确给出
\[
 6\le\sup E_{Q_k}M_C^3\le10,
\]
没有把该路径家族的 \(m!\) 极限升级为全有限类 \(m!\) 上界。WPT 的 source、原 rate、归一化和原 current 归属保持原样。

原实际共同输出下的 \(\Pi_0\)、各 \(N_{CD}\)、\(R_C^2R_D^2\)、共享 \(p_t^3\) 分母、inverse-Gram 和 moving Hessian/score 仍未支付。原三维固定纯幂、全部正实尺度的非高斯共形完整极限及所有指定混合矩保持 OPEN。后续 OC4 和一般场候选独立形成、独立审阅，不构成本批数学前提；冻结材料关于其当时未审状态的记载不因后续进展被回写。本次也不把另外的 OC4 数学票加入 OC3 票数。

## 4. 真实作者接收与全部精确副本

作者接收确实针对当前原独审的精确 26046 B / 356 LF 和 21205 B / 589 LF 两件，接收证据包含其完整读回、14 件保护对象和内部绑定。本人重新计算了：

- 原 source 的 main 绑定、author-freeze 的两件 main/source 绑定；
- 原 review-evidence 的 review 绑定，以及 12 个非导航输入的初验/终验身份；
- author-acceptance-evidence 对接收正文的绑定及全部 14 个保护对象；
- 三个 RP/HM/DC 本地副本等于 canonical 加恰好一个末尾 LF 的关系。

这些检查全部通过。原审稿证据中后来由 root 更新过的两件导航没有被混入“仍与历史同字节”的 12 个非导航对象。HM source 的 281–393 是原显示命令上界，实际正文止于 387；作者接收和本批 source 已明确口径，没有改旧 source 或增加新数学前提。

11 份精确副本逐件直接比较了原始字节，并同时重算 bytes/LF/SHA-256/Git blob：

| 本 unit 目标路径 | bytes / LF | Git blob |
|---|---:|---|
| work/original-current-occupation-third.md | 19087 / 460 | 7ec8c671b0f17e7db7ef75e7a545709ae01dec80 |
| work/original-current-occupation-third-source.json | 13391 / 307 | f7110909cc2d29122bb314dc301235075d653ae7 |
| work/original-current-occupation-third-author-freeze.json | 2340 / 62 | 2f9e6443b05a30476d6269b435a420518aa8d128 |
| work/review-original-current-occupation-third.md | 26046 / 356 | b39d74728bb0c9daa2991d2e6d104fedd8db243a |
| work/review-original-current-occupation-third-evidence.json | 21205 / 589 | e342ce20cc60bf0044e09f5bc1ddb179ada9b350 |
| work/original-current-occupation-third-author-acceptance.md | 10417 / 107 | 9b860f4f268f2f059c3e5fef63f3cf5fa5e671ae |
| work/original-current-occupation-third-author-acceptance-evidence.json | 14263 / 436 | 259f4e62ff9e01b300fee5cec4163951714609a2 |
| input/batch52-peer-wpt-main.md | 24731 / 440 | 7a86ec21b99b3ad9908685f18a752106fcceb916 |
| input/batch52-peer-wpt-review.md | 13622 / 132 | 97467949f68098a05b26b06f9c111551e3747f9a |
| input/batch52-peer-wpt-acceptance.md | 9378 / 78 | 0459279a3f6d0b7cbe42a0325540608ba86d5f3e |
| input/batch51-publication-receipt.json | 11492 / 310 | b596cdb565cabdd7e602916ee2f97d71373b60cf |

每项 SHA-256 的完整清单已绑定在本次全文核读且未修改的 batch52-source、copy-record 和 report-freeze 中，三份清单一致。没有对这些复制对象添加末尾 LF、改路径文字、改历史 pending 或改作者角色。

WPT 三件固定 repo/ref 为 TheorySwampland/ising-model 的 4df1a13a71a6d8f7d496d51d2186f4be167560b3、单元 3.3.9。source、root 接收记录和 peer-raw-readbacks 中的三个原固定提交 raw 记录完全一致，并与本人此前完整读过的三件缓存及本次副本同字节。本次只核这些已有记录和本地字节，没有再向远端发起同行读取。

第 51 批收据明确记录真实非强制更新、提交 6b50a565ad415fa538c062a7b8f5d9f444c1b656、30 个互异变更路径及每项 exact raw readback；其末态为 776 blobs、6 directories、782 entries。本人核对全部 30 个记录的路径/blob 与本次 baseline 对应，三份导航 before 也正是该收据末态。没有把计划收据或首版计数当作真实已发布结果。

## 5. 三份导航与链接核对

三份当前导航结果的绑定如下：

| 路径 | bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| ENTRY.md | 61643 / 408 | 257c4f48573d5f424bb801cd8a02298ed84e458973e660a3ea8eda5e9eb0db9b | dec9a720db3e56ee6aea008f808ddca9ac302913 |
| README.md | 81935 / 479 | be8bbef057b5c055ed0090f169724db200e99d500ddf0903150eaf3b500ba0ff | 72548909d4158706a74e49704c8f2b997724274f |
| input/README.md | 66461 / 455 | 9fd12e8a8ac65108467ce6895e3569c863bb52dbee70fcc6b09fafdd6ca7a30e | fb0901267676367d28e52f6fc1a601dd6737e530 |

完整 diff 只插入本批信息，另将 ENTRY 的第 51 批“当前”标题变为“历史”。数学范围、票数和 OPEN 边界与报告一致，原历史导航正文没有被改写。三个 diff 的 SHA-256 分别为：

- ENTRY：a9228ba336c5e1ca5ffba1372b23c98eda75a7360aaa1ad68cb8df691a17244e。
- README：00cea6aefff063ecc78e188384fbfde3f894026a07d9eed2e946e88de8a94dce。
- input/README：c6a37f5bd44d6f7181d57aa222f741f4289d3ebbe5f8d779fa5f6d438102edae。

本人从完整报告及三个 diff 的新增行重新提取、按 origin 解析本地链接，得到恰好 44 项，与 new-link-record 全表逐项相同：报告 17、ENTRY 8、README 7、input/README 12。最初只有报告、ENTRY、README 指向本文件的三个链接等待新增审稿；本文件形成后，最终核验要求全部 44 个目标实际存在。旧导航中的全部历史链接不被冒称为本次新增链接检查范围。

## 6. 发布路径集合、树计数与保护边界

基线是实际第 51 批提交 6b50a565ad415fa538c062a7b8f5d9f444c1b656，其树身份为：

| 层级 | Git tree |
|---|---|
| root | 8ca549bf3cda4cc6578bb66ed7ab6da8a0901ff6 |
| research | 8f531ce6603dfa312d4ea4f08203ab2387466df7 |
| 本 unit | ba6ddcdde7a64c06e65169495f828db2f89163cb |

三个 baseline tree 响应均标为 untruncated。本人从其完整条目按 Git 的 mode、文件名排序、NUL 分隔和原始 SHA 字节重构 root、research、本 unit 及六个子树，全部摘要一致；层级链接与真实收据一致。没有只抄来源给出的计数。

令 \(O\) 为基线 776 个 blob 路径集合，\(P\) 为 source 指定的 17 个最终变更路径。机械核对得到：

| 集合关系 | 实际结果 |
|---|---:|
| \(\lvert P\rvert\)，无重复路径 | 17 |
| \(\lvert P\setminus O\rvert\)：11 精确副本＋报告＋source＋本采用审稿 | 14 |
| \(P\cap O\)：ENTRY、README、input/README | 3 |
| \(\lvert O\cup P\rvert\) | 790 blobs |
| 所有新路径的父目录均已存在 | 6 directories 不增加 |
| 最终递归条目 | \(790+6=796\) |
| \(\lvert O\setminus P\rvert\) | 773 个旧非导航 blob |

预审 manifest 的 16 个互异路径恰为 \(P\setminus\{\text{work/review-batch-52.md}\}\)，本审稿加入后是 17 项完整集合。count-derivation、source 与 report-freeze 的每个计数字段均等于上述集合运算；没有把尚未落盘的额外报告、OC4 文件或重复路径加入计数。

773 的保护是发布树中旧非导航条目的继承约束，不是声称本地缓存有全部 773 个文件。本次本地其中实际存在 201 件，另 572 件没有本地正文；我记录并核对了 773 路径的本地存在性及现有 201 件原始字节，未从缺失缓存合成或重写仓库旧对象。该有序快照的 SHA-256 为 9ac59996dc6e5a94907bab2fdb4b2859cb49dad212f5c9fef4dbdf647deff173；口径为按路径排序的 \(\{path,identity\}\) 数组，不在本地的 identity 为 null，UTF-8 JSON、键排序、逗号/冒号无额外空格，identity 含 bytes/LF/SHA/Git/CR/NUL。

本次还另建并终验 48 个实际存在的关键输入快照，涵盖 16 项预审集合、11 个原复制来源、控制 JSON、三份 before/diff 和所用旧非导航输入；重复路径去重后计数为 48。报告/source、三导航、全部冻结数学与证据及控制对象保持初验身份。

对拟议发布，旧非导航 mode/type/SHA 应从基线继承，其他 13 个 unit 及 root/research 共享条目不在修改集合。报告已正确要求最终发布时使用当时真实最新父树、非强制预期父提交更新、成功后的全部变更逐字读回及真实收据。本审稿完成的是当前采用和集合审查，不是声称第 52 批远端更新或逐字读回已经发生。

## 7. 验证方式、终验与最终判定

本次只新增 work/review-batch-52.md；没有编辑报告、source、导航、旧数学冻结件、控制材料、其他 unit 或远端。没有数学枚举、数值模拟、符号程序或旧测试复跑。Python 仅通过 uv run 执行行政 JSON、字节、链接、路径集合与 Git blob/tree 核验。一个行政输出表达式的 Path 写法错误已在内存中的核验命令更正，随后完整检查通过；它不涉及数学程序、输入修订或证据取舍。

本稿写毕后实际完整无截断读回，并重新执行精确副本、绑定、导航 diff、计数与链接核验，比较全部 48 个关键输入及 773 路径缓存快照。只有本稿为新增对象；最终本稿 bytes/LF/SHA/Git 在交接消息单独报告，避免自含摘要循环。

**最终采用结论：PASS，required 修订 0，新增 OC3 数学票 0。** OC3 保持已有一张完整非作者独审及真实作者接收；本批采用没有扩大该票、同行票、原实验或任何 OPEN 目标的范围。
