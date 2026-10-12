# 第51批 v2：完整采用核对

核对者：`/root/review_leaf_norm_final`。日期：2026-10-12 UTC。

**结论：PASS，无必须修订项。** 首版 R51-1 的发布计数错误已由独立的 v2 报告/source/diff 和另版导航修正，实际最终路径集合支持 27 个新文件、3 个导航替换、30 个变更，以及 776 blob / 6 directories / 782 entries。首版报告/source/审稿保留原字节，首版 REQUIRE REVISION 的历史不被回写。

本次是完整第二版采用核对，**新增数学票 0**。THS-author-v1 仍只有本人此前完成的那一张完整独立非作者 PASS；本次复用真实完成的 THS 数学审查和首版采用核对，没有重投，也没有重跑数学程序。原三维非高斯共形完整目标及一般场、实际 \(\Pi_0\) 预算继续 **OPEN**。

## 1. 本轮实际阅读与证据范围

| 新读取对象 | 实际人工阅读 |
|---|---|
| `output/batch-51-v2.md` | 全文 163 LF |
| `input/batch51-source-v2.json` | 1–210、211–420、421–617；全文 617 LF |
| `input/batch51-revision-v2.diff` | 1–150、151–284；全文 284 LF，含报告、source 和三导航的全部 v1→v2 差异 |
| baseline→v2 三导航 diff | ENTRY 23 LF、README 20 LF、input README 21 LF；全部实际显示并读完 |
| v1→v2 三导航 diff | 完整内容已在上述 284 LF 总 diff 中实际读完；独立文件分别 13、13、22 LF，另作逐字核验 |
| v2 report-freeze / count-derivation | 全文 115 / 79 LF |
| v2 pre-review-manifest / navigation-record | 全文 234 / 68 LF |

v2 new-link-record 的全部 71 条、基线完整树清单、原 freeze 的全部 19 项、新 evidence 的全部 19 项及 root reception 的全部绑定均完整程序解析。原系数 JSON 再次完整解析其 333 cases、113 表和 1581 对存储整数，未执行新的逐系数数学重建。程序解析、散列及差异比较不等于人工逐位阅读全部系数数据。

首版核对中本人已真实全文读取报告 161 LF、source 511 LF、完整三导航 diff、主要作者接收 92 LF、本人 THS 审稿 212 LF、新 runner 100 LF、实际复现结果 27 LF、root reception 212 LF、第50批 receipt 157 LF及相应控制/恢复程序；首版审稿 154 LF 已真实全文读回。本次在这些实际完成范围上复用，未借用作者或 root 的阅读声明补足自己的阅读。

THS 原完整审查实际读域仍按原 212 LF 审稿记录：正文 342 LF、source 221 LF、freeze 239 LF、generator 260 LF、helper 211 LF、不同算法 verifier 325 LF、新 harness 187 LF、新结果 323 LF 均已读；系数 JSON 人工只显示 1–90 LF，代表性 14 对系数另在正文中读过，完整逐系数比较由此前新路径程序完成。MCC、TMC、RP 的精确依赖阅读范围没有在本次升级。

根 `ising-model/AGENTS.md` 的 31 LF 已由本人在同一持续会话实际全文读取，当前身份重核不变。未读 AGENTS2 正文。所有 Python 均用 uv run；本轮只新建本审稿，没有修改任何被冻结对象或访问/修改远端。

## 2. R51-1 的纠正与动态路径计数

我从实际第50批基线 own 树解析得到 749 个 blob、6 个目录，共 755 entries。基线身份仍为：

| 层级 | 身份 |
|---|---|
| 实际 commit | `774e457522af712e2ed4eb56d7d2cbe8f9341ff6` |
| root tree | `298ea6d8703ba5daae7aa9876fe5dc0122dff76d` |
| research tree | `fbee5f72026eb02b765820ae96c96f5934d8a2d0` |
| own tree | `ffaf5a1ffebf72bf67210488e4661140f4c2dab9` |

这些树在本人首版审查中已经由 Git tree 编码完整重建通过；本轮重新计算基线文件身份，内容未变，并再次从实际树条目集合计数、检查保留范围。

首版的 25 项预清单是 22 个新路径和 3 个既有导航；加首版审稿后本应为 772 blob / 778 entries。v2 正确披露原先 773/779 各多 1，并把首版审稿的最终 18559 B / 154 LF 身份绑定为修订来源，没有将其 REQUIRE REVISION 改写成历史 PASS。

本次重新构造的路径集合是：

\[
\{\text{首版25项}\}\ \cup
\{\text{首版review，v2 report，v2 source，v2 diff，v2 review}\}.
\]

两个集合不相交；并集恰为 30 个互异路径。v2 预清单有 29 个互异对象，只缺正在产生的本审稿；与 source 的 `final_manifest_paths`、`revision_extra_paths` 和 count-derivation 的各集合逐项完全一致。

| 来自实际集合的计数 | 结果 |
|---|---:|
| 原基线 blob / directories | 749 / 6 |
| 新路径 | 27 |
| 替换的既有路径 | 3：ENTRY.md、README.md、input/README.md |
| 最终变更路径 | 30 |
| 最终 blob | \(749+27=776\) |
| 最终 directories | 6 |
| 最终 entries | \(755+27=782\) |
| 保留旧非导航 blob | \(749-3=746\) |

27 个新文件也可逐类核对为：19 份原精确副本、1 个 runner、3 个保留的首版 report/source/review、4 个 v2 report/source/diff/review。新文件全部位于已有目录中，没有因本地 check 曾未物化而误加一个远端目录。上述结果与 v2 source、report、input README、report-freeze 和 count-derivation 全部一致。**首版 R51-1 已闭合。**

## 3. 所有 v1→v2 变化均已核实

我从实际首版报告/source 字节、保存的三份 v1 导航字节及当前 v2 对应字节，独立重新生成五份 unified diff。加上原差异文件的三行说明后，与完整 18666 B / 284 LF 归档 diff 逐字相同，没有未显示的额外变化。

报告变化只有标题版本、首段非负/严格正措辞的澄清、新增修订事实与动态计数说明，以及采用 source/review 链接转到 v2。其余完整正文实际阅读后与首版相同。

首段澄清正确：对于固定系数 \(c_\alpha\ge0\)，曲率对标记线性，
\[
\mathcal G^{\sum_\alpha c_\alpha\phi_\alpha}
=\sum_\alpha c_\alpha\mathcal G^{\phi_\alpha}.
\]
原常数/路径基标记的曲率均严格正，故非负组合曲率非负；非零组合严格正。零组合不误称严格正。该说明是既有正锥结论的精确表述，不构成另一个证明或数学票，且与后文零速率退化给零、活跃根 fixed-D Gram 严格正一致。

完整解析两版 source 后，实际变化的顶层字段精确限于 `root_actual_reading`、`report`、`navigation`、`reception`、`publication_policy`、`revision`。其余字段逐项相等，包括数学包身份/角色、19 份副本、原来源映射、runner、完整成功复现结果、恢复历史、采用范围与所有 OPEN 边界。阅读记录只补充 root 对首版的实际接收，并将新版本最终阅读标明为接收前要求；本核对者不把这些作者声明当成自己的读取。

三导航的 v1 精确字节保存在 `batch51/v2/navigation-v1/`，与首版 source/导航记录和首版实际终验身份一致。分别重建 v1→v2 和 baseline→v2，共六份导航 diff，全部逐字吻合独立保存的文件。修改仅涉及本批 v2 修订说明、链接及更正后的动态计数；相对于原基线，保留先前把第50批标题标为历史的那项变化。其他历史正文无额外改动。

## 4. 数学采用边界与原唯一一票保持

v2 未修改任何 THS-author-v1 数学冻结件。采用范围仍是固定九点 theta 图、\(J_0=\operatorname{arsinh}(1/2)\)、根0/更新8，八个共同环场 \(H\) 与更新场 \(s\) 为任意有限实数。全部九源含重复根，乘常数及 36 条删根树路径，共333项原曲率严格正。

原完整 source-plus-vacuum 电流组件、无限占据、\(Z_{\mathrm{outside}}^2/(G_{xa}Z_V^2)\)、半分区 \(2^{-|D|}\)、曲率 \(4z^2/[G_{xa}(A+zB)^4]\)、连通染色因子和 \(2^{18}/2^{10}/2^{58}\) 缩放均保留。reciprocal 中心16、0/32次系数为零、\(Y=4\sinh^2H\ge0\)、正 content 与全部系数条件的陈述未变。

证明仍包含113个 primitive 表、1581对整数和333×33=10989个展开系数位置的完整精确 computer-assisted 证书。此前完整独审采用不同算法重建；本轮只核其身份、完整数据及记录绑定，没有把历史浮点诊断转为证明。

原固定初始 B 条目及 fixed-D 的完整有序 Gram 保留所有权重、根行列、对角及非对角两个次序；使用非负正锥，不假设删除矩阵 PSD。先固定 D 求曲率，再乘同场 \(Q_a(D)R_D^2\) 求和的顺序未变；没有把整个 pair 对象误当成固定标记求二阶导数。

一般独立场、其他根/更新、一般耦合、产品闭包及原实际 Gaussian-mixture 平均均未获得证明。\(\Pi_0\)、inverse-Gram、moving deletion matrix、第四张量及完整三维极限仍待解决；后续实际平均必须保留同一输出、\(R_C^2R_D^2\)、每个 \(N_{CD}\) 与完整 \(p_t^3\) 分母。TMC 的 all-mark 反例与原 B/g、全局固定标记 domination D 的区别保留。

主要作者及 root 共同作者角色未变；原 uniform_slice_audit 条件检查、作者接收、root 接收、首版/本次采用核对及迁移复现均不新增数学票。冻结 source/freeze/证书的历史 pending 不被回写。

## 5. 旧保护、反向绑定与迁移记录终核范围

19 份原精确副本共 1,254,240 bytes，本轮再次直接读取各原路径与 canonical 副本逐字比较，全部相等；与首版及 v2 的记录一致，runner 原 4028 B / 100 LF 也保持不变。

原 freeze 的 9 个冻结对象、3 个非证明诊断、7 个旧来源共 19 项，新独审 evidence 的19项、root reception 的19项全部重新解析并逐项核实实际 bytes/LF/SHA256/Git blob。freeze 自身、新 review/harness/evidence、7个接收对象、旧 canonical 映射与 RP 单末尾 LF 缓存关系都保持。首版报告/source/review没有变更。

实际迁移复现结果文件及原 raw replay 重新核身份，并与 v2 内嵌的完整结果对象相等：333/113/1581/10989，规范多项式 SHA256 为 `94de1d1e1aa1f95cfbcef7c2cdbd75c853394c24f3045198ea423c7af33d03f5`。原实际完成时间仍为 `2026-10-12T13:20:18.914769+00:00`，没有伪装成一次新运行。此前 stage 失败未进入数学程序、恢复只补目录/runner/控制并重核19副本，以及随后一次成功运行的历史原样保持。

相较本人首版终验，原保护快照的变化精确只有三份已另版授权替换的导航；它们原 v1 字节完整保存并匹配。所有其他初始保护对象及控制文件保持原身份。本次对 v2 冻结文件及29项预清单另建内存快照，交接前再次读取比较，不写额外校验文件。

746个旧非导航树条目按 mode/type/path/SHA 保留；本地实际物化174项，164项直接匹配 canonical，10项保持原有单最终 LF 缓存差异，未作任何规范化写回。剩余572项只核基线树条目保留，没有冒称本轮重新读取其字节。174项实际本地字节也已纳入本次前后快照。root/research共享对象和另13个unit不在变更集合中，未修改、未新增数学采用。

## 6. 链接与关键冻结身份

从保留的首版报告、完整 v2 报告及 baseline→v2 三导航新增行重新提取 Markdown 链接，得到与 v2 new-link-record 完全相等的 **71条链接多重集合**。本审稿写入前68条实际目标已存在；另3条分别来自v2报告、ENTRY、README，均指向 `work/review-batch-51-v2.md`。本审稿落盘后，交接前须再核这3条实际存在，不把冻结 pending 字段预先改成完成。

| 新对象或导航 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| output/batch-51-v2.md | 11487 / 163 | `51ebdf3117987f7ebe0460a91c94d7e5b186ed96aeac69467ca7e767a27a1b9f` | `1b750e249e130aa95b2f89c2af78fe9fb609826e` |
| input/batch51-source-v2.json | 29870 / 617 | `2036916b62351e48202fa22ce4cbbacedb215aca9d25459bbdd3202e4706ba66` | `c91f7768ce5229bafae0ec938b37899bae7ee44b` |
| input/batch51-revision-v2.diff | 18666 / 284 | `85debaa228f138cc3bc8e7a521d2cbd7162ade526e4b37ad84e62b82ee8bcf25` | `4ae05e65ce7ead27c074ed4cf44e95248a04d031` |
| work/review-batch-51.md（首版保留） | 18559 / 154 | `8072cfb3c7651c4e7145e2efe57522f17a95fc2ef42a582a5965ce0d55a2657c` | `765ccc3bad261931f2143d0d25bb0bbed8e36b72` |
| ENTRY.md（v2） | 60372 / 398 | `0692c4c8a766e69b0dd4572b398b7009cc129e39156a972c583bd6a363ae92a1` | `252d55155f3c861c76fa51c6448b08ed89a44356` |
| README.md（v2） | 80843 / 470 | `96e352dbc25780dbd01d136f7a099cff31bd88c7248bb8eaa2ac438b2155d6bc` | `0a8b59fd48b41f6821cb572c975a3e5ef8518240` |
| input/README.md（v2） | 64722 / 445 | `397a9503689e6f52f46d30d68233418954fc6e4a29035ef5d7eb3979647ccb24` | `08895be64f78a10abd61e8943f2bbae358ed0233` |

下列控制文件均位于 `batch51/v2/`，全部只读；身份由实际字节计算：

| 控制文件 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| report-freeze.json | 3983 / 115 | `f3ca45d03d0c856d62e83e2e7be354d6334d6aae94162b5491b5c2352d0f0662` | `bb63664a5d62c1b985790dab66e24300c03a872c` |
| pre-review-manifest.json | 10519 / 234 | `758bf711b5c98043148fe9b47de74f1ece62979f2366cf3f05c1adc4048a03a0` | `0ae5c78761368f6e4a3e8855ea0509cb2af22e18` |
| navigation-record.json | 2369 / 68 | `0d9b43ed3b24501369c316681a451c18364277d38a407d9d0885aac44f5e2d54` | `eb2eaf85711a3b423d981bb4d1d67e66d22a31df` |
| new-link-record.json | 13731 / 428 | `07d73f102d3956cd47b2f307a592133958115609713883555fec7245037e80a1` | `3a4051746735670cc922acf46b2c8bc48951f17c` |
| count-derivation.json | 2925 / 79 | `7431948338f977811189fecee5232ec77df77e040377b32c25e1edca97db3566` | `c5635ae1e66fb06e42091245051967ce14da4cc3` |

## 7. 最终裁决与交接

v2 的实际文件集合、动态计数、首版纠错记录、完整差异、原冻结包与反向绑定、阅读/角色/复现边界均通过。**采用核对 PASS，无必须修订项，新增数学票0。** 本结论只适用于上列冻结v2及本审稿组成的实际集合，不构成远端发布或后续新增文件的预先确认。

最终交接仅在本人实际全文读回本审稿、再核全部旧/新保护字节与19项反向绑定、完整diff及71条链接后发出；最终 bytes/LF/SHA256/Git blob 和终验时间另在交接消息给出，避免自哈希改变文件。原三维非高斯共形完整问题仍 OPEN。

