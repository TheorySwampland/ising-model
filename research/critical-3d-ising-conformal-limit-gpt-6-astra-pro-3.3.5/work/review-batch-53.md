# 第 53 批 OC4 发布采用核对

Ising 3.3.5，2026-10-12 UTC。采用审阅者：/root/review_current_occupation。

**PASS；必须修订项 0；本次新增数学票 0。** 本稿核对[第 53 批报告](../output/batch-53.md)、[来源](../input/batch53-source.json)、OC4 七件精确副本、真实作者接收、上一批实际发布收据、三导航及候选发布集合。OC4 原完整非作者数学票仍只有本审阅者先前完成的那一张；作者 CO、root 的接收和本次采用都不增加 OC4 票，也不转移 OC3、AM59、WPT 或 OM 票。

## 1. 已经完成的实际阅读与精确绑定

本次实际无截断完整读取：报告 1–94 LF；来源 1–374 LF；OC4 作者接收 1–118 LF；接收证据 1–280、281–543 LF；第 52 批实际收据 1–282 LF；ENTRY、README、input/README 的完整 diff 各 21、18、17 LF。控制目录的 report-freeze 211 LF、root-reading-complete 34 LF、count-derivation 48 LF、pre-review-manifest 106 LF、navigation-record 77 LF、新链接表 240 LF 也实际完整读取。

baseline 7716 LF 只实际显示 1–180 LF，其余以完整 JSON 解析和逐树 Git 重算检查；root reception control 1197 LF 实际显示 1–165 LF，另外读取其完整 reading/scope/external-input 字段并解析全部 63 个来源位置绑定。没有把这些机械检查冒称为两份控制 JSON 的人工全文阅读。

原 OC4 main/source/freeze/review/evidence 的先前实际全文范围分别是 498/598/97/341/786 LF，原[完整独审](review-original-current-occupation-fourth.md)确实覆盖 OF1–OF18、全部未编号证明、重复标签和零通道边界。本次仅复用这些同身份实读及原审票；作者接收两件则是本次新的完整实读。WPT 的 440/132/78 LF 三件和 RP/HM/DC 的 267/387/154 LF 均有本审阅者先前完整实读，未改写成当前新票。

| 采用对象 | B / LF | SHA-256 | Git blob |
|---|---:|---|---|
| output/batch-53.md | 6301 / 94 | `3ac150bbce1fa9b72855b96372a5e126fbeeb95fe84da36fc41c6b3735c59c83` | `1589f5181d55e938d0d08b673f00f919dcb1f921` |
| input/batch53-source.json | 17094 / 374 | `aef2adc3b89441c2a13086f34607da59ea9134cc6de6f4f8c497d2b251b6e7be` | `c6f2d04195833d26af15e8ed47e886734b5383ce` |
| input/batch52-publication-receipt.json | 14470 / 282 | `8787a5359849143def780cffa9e8a81e034474903487a7044d04ea100b227b7b` | `6f4fe0b1ff75625278c1fd8102dcc05f42703a4b` |

七件 OC4 从 occupation_research 原路径到本 unit 的 work 同名路径逐字相等，LF、SHA-256、Git 与冻结来源逐项吻合。它们的简明对象表如下；完整 SHA-256 已在本批来源逐件绑定。

| OC4 文件 | B / LF | Git blob |
|---|---:|---|
| original-current-occupation-fourth.md | 22041 / 498 | `f6dceea8925b61c2eddc155dbca7f2530fda40bf` |
| original-current-occupation-fourth-source.json | 23421 / 598 | `b7a9f92205bcc0811698726de97ade78ca50d665` |
| original-current-occupation-fourth-author-freeze.json | 3859 / 97 | `a9babab0bcf5a6017b4c8f48fef8cdf22c798a1c` |
| review-original-current-occupation-fourth.md | 28849 / 341 | `bdc9dda07bc61419d9d5f816f916faa0cec17301` |
| review-original-current-occupation-fourth-evidence.json | 30369 / 786 | `faa31af21f5919b787d9079fb7aa4b7cd6cedf22` |
| original-current-occupation-fourth-author-acceptance.md | 7446 / 118 | `433344d4b4753e2489c916ce141902b1dd83ad7f` |
| original-current-occupation-fourth-author-acceptance-evidence.json | 19919 / 543 | `f2949c35ec1754dcfd274c87fc9ab339a90e1dcb` |

[作者接收](original-current-occupation-fourth-author-acceptance.md)及[接收证据](original-current-occupation-fourth-author-acceptance-evidence.json)真实绑定原稿三件和最终独审两件。作者实际亲读独审 1–120、121–240、241–341 LF，以及证据 1–200、201–400、401–600、601–786 LF；这些是作者的阅读，未转记成本审阅者的当前新读。来源到正文、freeze 到正文/来源、review evidence 到 review，以及接收证据的 22 个保护输入均重核一致。root control 的 63 个绑定不止核其声称的 hash，也回到所指原 JSON 位置逐项核对。RP/HM/DC/problem 的 canonical 加恰一个终止 LF 在内存重核，无缓存改写。

## 2. 报告采用的数学范围准确

报告保留有限无自环、自由边界、零场 pair ferro、有限非负耦合、完整 \(X=\sum_xw_x\sigma_x\)、\(w\ge0\)、\(q\ge0\)、\(qF\le w\) 和 \(F_k>0\)。\(Q_k\) 是原 source-plus-vacuum 整数 current 的完整 union 根组件；未加权物理根允许 \(q_k=0\)，重复 source/root 保留标记根，正偶占据与 vacuum 延长没有删去。

原审已经支付的两端费用被准确采用：组件端仅保留一个指定三对 partition，给 \(8M^4\)，没有多出 \(3!\)；源端 32 个有标签偶分配展开为 192 个单四阶网络与 280 个双四阶网络，Euler trail 所选 matching 保持一条完整 source 链，费用 \(192\cdot2+280\cdot4=1504\)。由同一完整 source 的 \(GD_qF\le F\) 迭代，只除以 \(F_k>0\)，得
\[
E_{Q_k}M^4\le188\,[(GD_q)^4F]_k/F_k\le188.
\]
这里没有删除差 PSD、任意局部 matching、游离 trace、源范数或根率倒数的附加假设。

后果严格是 \(0<p<4\) 的 \(E[M^p1_{\{M>L\}}]\le188L^{p-4}\)，尤其三阶尾 \(188/L\)。四阶有界单独不证明第四次方 UI。原 [WPT 固定副本](../input/batch52-peer-wpt-main.md)在原 pin `4df1a13a71a6d8f7d496d51d2186f4be167560b3` 下的路径矩收敛及其 UI 给下常数 24，因此 \(24\le C_4^*\le188\)；它没有提供一般有限图上界，188 未被宣称最优。

冻结 OC4 的精确外部阶数仍是 CJN Theorem 1 的 \(k=2\)，与旧 HM6/DC 一致；重复六阶删除差由平方自旋恒等式还原，不新增一般 \(k=3\) 前提。本审原有官方 v2 模型/定理和重复标签实读范围保留，没有新增整篇组合证明或 Sylvester 原文核毕的声称。

[AM59](restart-2026-10-12-0118/all-order-coupling-monotonicity.md)的有限内部证明和既有[合并说明](checkpoint-merge-2026-10-12/README.md)提供另一来源。本审阅者已在先前合并审、随后同身份正文复核中直接核清 AM59 的非循环证明和 \(M_2+S_2\) 删除桥：surviving pins 切边比较，deleted pins 作零 observable。该采用保留原 CJN 辅助断言审计，不倒改 OC4 的旧来源。OM 或新的 Π 联合矩工作均不是本批前提；本次不对 AM59、OM 或其他后续包另投票。

## 3. 真实前批收据与候选发布集合

[第 52 批收据](../input/batch52-publication-receipt.json)记录实际非 force 更新成功：提交 `024a732982749110f974f4f4719cec47509d11ef`，真实父提交 `462b7549abcd3e884526f2bce83735e16363dd64`，提交时间 18:50:52 UTC，21 件共 537346 B 在 19:00:01 UTC 完成固定提交 raw 比较。其最后观察到更晚 main 的记录没有被误当作该不可变提交的失败或回退理由。本次未重新远端取回；重新逐件比较这 21 个记录与现存精确正文（旧导航取本批 navigation-before 缓存）及 baseline blob，数量、字节总和、21 个 Git/sha/LF 绑定全部一致。

baseline 的 root/research/own 树与该收据分别是 `d8d835cafd8bbec7463ef37145b0229716398d33`、`29251c02f8c79d54977ca4af6c4f2fe942febe28`、`a5e0a7f34746c7064cd910f085fb96dd39f0e2fa`。三个返回均未截断；实际重算 root、research、own 根及其 19 个子目录，共 22 个 Git tree，全部与记录一致。

发布路径由来源、count-derivation 和 13 件 pre-review manifest 交叉核对；补入本审稿后恰为 14 条不同路径：

| 分类 | 件数 | 组成 |
|---|---:|---|
| OC4 精确新副本 | 7 | 作者正文/来源/冻结、原独审/证据、作者接收/证据 |
| 其余新文件 | 4 | 第 52 批实际收据、本批报告、本批来源、本采用审 |
| 改动既有文件 | 3 | ENTRY.md、README.md、input/README.md |

因此 11 新加 3 导航为 14 变更；920 blobs / 19 dirs / 939 entries 变为 931 / 19 / 950。按 baseline 加此明确覆盖集合构造候选树，917 个旧非导航 blob 全部原样继承，没有新增目录。此前 checkpoint 的 117 件历史恢复文件及 9 件合并审文件、冻结 batch52 v1/v2 报告/来源/采用审和所有其他旧非导航均在这些继承项内。

候选变化均限本 unit；research 中另外 13 个 unit 树及根和共享对象没有进入覆盖集合。实际发布须仍以执行时真实最新 main 为父、保留当时其他 unit 的树，并执行非 force 更新；本稿 PASS 针对此冻结候选和采用范围，不预报第 53 批成功提交或 future raw 回读。实际成功由后续新收据记录。

## 4. 三导航、链接和历史状态

三导航 after/before/diff 的 bytes/LF/SHA/Git 全部重核；before 与固定第 52 批 baseline、实际收据一致。用两份完整正文重新生成 unified diff，与保存的 21/18/17 LF 逐字相等。ENTRY 增加第 53 批入口并仅将旧第 52 批 v2 标题改成历史入口；另两份只增加本批段落，旧内容保留。

报告与导航新增段落的全部 Markdown 链接独立提取后，恰与控制表的 34 次链接 occurrence 一致；其中 4 次指向本稿，其余指向已有 baseline blob 或本批精确新对象。本稿落盘后这 4 次采用审链接也都有真实目标。不是对全部历史导航链接重新宣称一次全量审计。

原 OC4 正文/source/freeze 中的零票、待审、OF17 未支付及作者接收时的后续候选状态，均按各自形成时间保留。原数学已有一票及作者真实接收由各自新件承载。root 19:03:30 UTC 的 report/source/diff 实读由另一个 reading-complete 记录承载；本批冻结来源的 preparation/pending 文字无需反向覆盖。

## 5. 写入范围与终验

本次只新增本稿，所有冻结对象、导航、旧稿、其他 unit 和远端均只读。行政初验在 19:14:38 UTC 对 69 个不同现存输入保存保护身份，无差异；13 件 pre-review manifest、七件副本、22 个旧保护对象、63 个来源位置绑定、四个 canonical 关系、前批 21 件收据绑定及 22 个 tree 均通过。最终完整实际读回本稿后再检查同一保护集合，并在交接消息报告本稿的最终 B/LF/SHA/Git，避免自哈希循环。

全部 Python 仅以 uv run 作字节、JSON、链接和 Git 检查。没有数学程序、枚举、模拟、符号计算或旧数学测试复跑；AGENTS 31 LF 的既有全文阅读继续遵守，未读 AGENTS2 正文。原 \(Q_k\) 质量矩不等于原 Gram 加权 \(\Pi_0\) 的实际正时间预算；共同输出分母、inverse-Gram、单个 \(N_{CD}\)、移动 Hessian/score、一般线性指数质量预算以及完整三维非高斯共形全极限仍未由本批支付，原完整题目继续 **OPEN**。

