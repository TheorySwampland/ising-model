# 第五十四批 OM 发布采用核对

日期：2026-10-12 UTC。核对者：/root/advance_matrix_marks。
本稿是 Ising 3.3.5 的报告、来源、导航和精确发布范围采用核对。
它不构成第二次 OM 完整数学独审，**新增数学独审票为 0**。

**结论：PASS；报告、来源、导航和冻结对象的必须修订项为 0。**
采用对象是原 OM 三件、AM59 内部前提采用附注三件、RCO 新独审两件及 CO 真实作者接收两件。
完整非作者 OM 数学独审仅由 /root/review_current_occupation 提供 **1 票**；
/root/advance_current_occupation 与 /root 为数学作者，作者核查均计 0 独审票。
OC3、OC4、AM59、旧 E15、checkpoint 合并审及其他 unit 的旧票不转移。

## 1. 精确版本与真实阅读

本轮实际全文读取最终报告 1–85 LF、source 1–210 与 211–422 LF，
以及 ENTRY、README、input/README 三份完整差异 1–21、1–18、1–17 LF，输出均未截断。
准备阶段已实际全文读取 RCO 独审 1–190、191–377 LF 和 CO 作者接收 1–156 LF；
本轮逐字身份相同，复用这些实际阅读，不把作者或其他审阅者的阅读记到自己名下。

| 精确采用载体 | B / LF | SHA256 | Git blob SHA1 |
|---|---:|---|---|
| [最终报告](../output/batch-54.md) | 7544 / 85 | 0f425cf0c6e08149545095269bfb3000b59901ad15a1c919f77dda02b5021952 | df1d979fd1277e9dd9c46160613fbe9b0622209f |
| [最终来源](../input/batch54-source.json) | 20533 / 422 | 44dec60c9db91e446b31a844db70abe2d1c7c294e8e7cf4ec78bdfca099edd6b | d52e77403adaf91b9633637e2f7a073a61c32372 |
| batch54/report-freeze.json | 10157 / 257 | 9dbee34c7380209381065e347aef669e8f9516f89f05b31edc7b7eb55d06a64e | 6501c00fec5f7f9bf4d8cbd191303f010a9c7d04 |
| batch54/pre-review-manifest.json | 5991 / 130 | e88515547051da5b83d57ee315155468fa7ea1fdfe2f4248055e109d1c191ef6 | 797ec9c6b09fd027008cc1ee638e36dd2c7f41d0 |

两个 batch54 控制路径相对 /workspace/scratch/d781838df207/。
另实际全文读取 report-freeze 257 LF、pre-review-manifest 130 LF、root-reading-complete 63 LF、
count-derivation 54 LF、navigation-record 77 LF、new-link-record 219 LF 和上一批实际收据 184 LF。
baseline 的提交信息、浅层树和统计字段已读，完整递归树通过 JSON 解析及逐节点 Git 树哈希核查；
不声称对其 7804 LF 作过语义全文阅读。

RCO 与 CO 的两份 evidence 只亲读角色、决定、使用条件、证明覆盖、来源责任、实际阅读和保护结论等所需字段，
并对引用的身份记录进行机械核对；不声称两份 evidence 的 1435／1031 LF 全文阅读。
root 的 om-reception-confirmed 1014 LF 亦仅按接收／阅读字段及身份绑定解析，
不记作全文阅读。原 OM／采用附注六件不在本轮重开完整数学独审，
52 件身份保护也不等于 52 件正文阅读；没有为计票追加无关祖先材料。

## 2. 十件冻结原件与发布副本

下表十件在发布目录 work/ 中的副本，均与 source 所指的原研究文件逐字相等。
已对每件重算 bytes、LF、SHA256、Git blob，并对照 source、预审清单和作者冻结；
原件均 CR=0、NUL=0、以 LF 结尾。SHA256 的完整逐件清单保存在上述已绑定 source 中。

| work 下的文件 | B / LF | Git blob SHA1 |
|---|---:|---|
| original-current-all-occupation-moments.md | 31822 / 732 | 453bb1a9849a4697717470f5b80b214584a3deb8 |
| original-current-all-occupation-moments-source.json | 45813 / 1080 | 7bf325ef28dc2779cc848f0fe4deba1915fcc6e4 |
| original-current-all-occupation-moments-author-freeze.json | 7666 / 146 | 141a959ba3b20ef5af4da3b89edb26833e1da42f |
| om-am59-premise-adoption.md | 7325 / 146 | 8d0cb20cb517c0cd73184615addf13ec83e37b85 |
| om-am59-premise-adoption-source.json | 14087 / 415 | cadae2aa4cea0bb907c1d313cab7f71f4cc14c1b |
| om-am59-premise-adoption-author-freeze.json | 4906 / 132 | 8a9dfbc0a73738989cc6f773e97c231797694da2 |
| review-original-current-all-occupation-moments.md | 24328 / 377 | f5421a282fc618dfeedcb1967af6c61d3d0ad188 |
| review-original-current-all-occupation-moments-evidence.json | 55669 / 1435 | 814df91467076403b857d006d2c4a9185a68669a |
| original-current-all-occupation-moments-author-acceptance.md | 9674 / 156 | f1378b74cc9ac5a3f8aeada80063a906e81f48eb |
| original-current-all-occupation-moments-author-acceptance-evidence.json | 39554 / 1031 | e7afaa28f6720c3ea2fb1a33b0d2c35b2bf6ef76 |

原六件形成时的 pending、零票及外部前提表述是冻结历史，未被倒改。
后续完整独审和作者接收由独立新文件承载。CO 接收明确记录亲读 377＋1435 LF，
其接收正文／证据也分别完整读回；这是 CO 的接收事实，不是本核对者的额外阅读或数学票。
source 对 root 的共同作者资格和有限阅读范围记录如实，未将 root 核查记为非作者独审。

## 3. 报告采用内容与已接收范围对应

| 报告中的结论或前提 | 与新独审及作者接收的对应 |
|---|---|
| 原 law、完整 source 和 rates | 有限无自环 free 零场两体铁磁模型，有限非负耦合，完整 \(w\ge0\)、\(F=Gw\)、\(qF\le w\)、物理根 \(F_k>0\)。原 source-plus-vacuum 整数 current、正偶占据、重复指定根和零相关渠道处理均保留；允许 \(q_k=0\)。 |
| 无额外无源块谱帽 | 支付使用非负 source 链 \(GD_qF\le F\) 的迭代。无关无源独立块不进入该根组件及相连量，不对其 rates 强加全图谱帽。 |
| 全阶原 \(Q_k\) 矩 | \(E_{Q_k}M_C^n\le2^{1-n}d_{n-1}H_{n,k}/F_k\le2^{1-n}d_{n-1}\)，\(n\ge1\)，与 RCO §§2–5 及 CO §3 接收相符；只除以正 \(F_k\)，不除以根 rate。 |
| 连通网络与系数 | E15 选锚的因子外路径使每个拆分项保持连通，复杂度严格下降，终点为一条原 source 链；没有自由 trace 或任意六阶 fixed matching 假设。完整带标签分配给 \(d_{n-1}\)，指定组件配对给 \(2^{n-1}M_C^n\)，重复物理坐标和全部标签计数保留。 |
| 全阶内部前提 | AM59 的非循环顺序为 \(S_{\le m},M_{<m}\Rightarrow M_m\Rightarrow S_{m+1}\)。采用附注和新独审供应该内部证明；不将其说成首次发现已有定理，也不改判旧 CJN 辅助断言审计。旧 RP、Z/E15 与 WPT 归属保留。 |
| 第五阶较小前提分支 | OM §9 的 \(4016=64256/16\) 只用已接收的 \(k=2\) 接口及重复标签还原。未知高阶重复因子先作完整精确展开，再施加低阶正性和不等式，没有预借一般八／十阶符号。 |
| 平方根指数矩及 UI | 报告明确采用 \(0\le\eta<\pi/\sqrt2\)、\(z=\eta/\sqrt2\)，界为 \(1+\tan^2z/3-\frac43\log\cos z\)。非负级数的 Tonelli 与两次积分相符；每个固定 \(p>0\) 由更高整数矩得 UI。导航中的参数上界在该报告定义域内使用。 |

**OM28 必须保留 \(r\ge2\) 使用域。** 报告、source、三份新导航和 CO 接收均有明确限定。
它源于 \(s_t^2=q_t\) 的正阶外场导数；\(r=1\) 的空和不能等于 \(q_t\)。
实际高阶用途是 \(r=3,4,5\)，一阶矩由 OM16／RP8 的零阶等式独立处理。
该已接收限定不改变任何实际采用常数，也不要求改写原冻结正文。

通用前五常数 \(1,2,14,188,4016\) 记录准确。
旧 OC3 的裸 \(Q\) 三阶 **10** 更强，报告继续保留 10；
旧 OC4 的第四阶 188 及其较小前提范围也独立保留，不新增旧包票或声称最优性。
平方根指数矩不推出固定正 \(\lambda\) 的一般线性 \(E e^{\lambda M}\) 预算。
本批没有采用 PG 的原 \(\Pi\) 联合矩作为前提，亦不把本轮 PG 独审票挪到 OM。

## 4. 导航、链接与实际路径计数

三份被完整阅读的差异及原／新导航身份与 source 一致。
我从保存的第53批导航原文和当前新导航重新生成 unified diff，
分别精确等于已读的 ENTRY 21 LF、README 18 LF、input/README 17 LF。
README 与 input/README 只插入本批内容；ENTRY 另将前一批“当前接续”改为“历史接续”。
旧段落内容没有被整体替换；本轮没有声称重新全文阅读三个较长的旧导航。

从报告全文和三处新增导航块独立提取 **31 个链接 occurrence**，
其 origin、href、归一化目标与 new-link-record 逐项相同。
旧链接由固定基线 blob 核对，新链接由发布路径集合核对；
其中 **4 处**指向本新采用核对文件。它们在本稿加入最终路径集后均有目标，
不需要为了链接核查扩展旧文献全文审阅。

固定基线为实际第53批 commit 7abdd9eddb7560b6db0ef054dec9b9a90190e72c，
own tree eaa15ff1ec13105bab0f158106b61e2858b72454。
已解析全部 950 条递归树记录，并用其 mode、名称和子项 SHA 重算全部目录及 own/root/research 的 Git 树哈希，
与保存的固定值一致；三份树返回均未截断。计数由路径集合重新推导：

| 项目 | 固定基线 | 加入本稿的本批路径集合 |
|---|---:|---:|
| blobs | 931 | 945 |
| 目录 | 19 | 19 |
| 递归条目 | 950 | 964 |
| 新文件 | — | 14 |
| 替换既有文件 | — | 3，恰为三个导航 |
| 变更文件合计 | — | 17 |

14 个新文件等于 OM 十件、上一批实际收据、报告、source 和本采用核对。
对基线应用且仅应用这 17 个路径后，原 **928 个非导航 blob 的 mode/type/SHA 记录完全保留**，
包括恢复的历史批次及合并审阅材料。这里验证的是拟发布树的精确变更范围，
不是声称亲读了 928 个旧正文或已经完成本批远端发布。
变化均在本 unit 内；另 13 个 unit 及根／共享条目不进入变更集合。
实际发布仍须遵循 source 已列的最新 main 父树、own 基线一致和保留其他条目的规则；
本核对不预先认证未来 ref 更新。

## 5. 上一批收据与当前发布状态

已实际全文读取 [第53批实际收据](../input/batch53-publication-receipt.json) 184 LF：
7347 B，SHA256 720da2ac0e4f43125685573e0358dd49e1dbececd50f3cca08284331f1dc5a74，
Git blob 9ba57c504fbe080b9ef97cedef06b7ac72ef1a71。
其 commit、root/research/own 树与基线相同；14 项 raw 记录的 bytes 合计为 **398628**，
每项 Git/size 与固定树相同，并与相应当前文件或导航 before 副本的字节身份相同。
原固定提交 raw 全部相等与成功更新 ref 是该已形成收据记载的既成事实；
本轮没有重新请求远端 raw，也不把收据作者的操作记为本核对者的操作。

report-freeze 如实标注本批尚未发布。source 中“采用核对 pending”是其冻结时状态，
本新稿记录后续完成；两者无需回填。未来第54批 commit 和 raw 结果仍由实际执行后另立收据记录。
Checkpoint 历史批55–64与当前自然批54的编号关系在报告中交代清楚，没有覆盖恢复的历史文件。

## 6. 最终保护与未付目标

2026-10-12 19:37:09 UTC 的本轮独立机械核对 **360 项全部通过**，无差异：
16 件预审对象、7 件冻结控制的绑定、十件原件／副本逐字关系、
52 件接收保护集合、20 个从原 JSON 路径重新取出的 source/freeze 绑定、
4 项只在内存去掉恰好一个终末 LF 的 canonical 关系，以及上述树、计数、导航和链接核查均通过。
没有改写原缓存、原十件、既有导航、其他 unit 或远端。
本轮只使用 uv run 作字节、JSON、哈希、链接和树记账；
没有数学程序、旧数学测试复跑、随机枚举、模拟或符号计算，也未读取 AGENTS2 正文。

本轮唯一新增文件是 work/review-batch-54.md。
它落盘后须完整读回，并在最终交接给出非递归的新文件身份与新鲜保护检查结果。
不会把这一收尾身份检查冒称 OM 的第二张数学独审票。

采用结论限于已接收的有限零场原 \(Q_k\) 结果。
原 \(\Pi\) 倾斜联合矩、实际共同 \(p^{-3}\)、\(N_{C,D}\)、移动删除 Hessian、
正时间相对张量预算及其后的空间尺度／场论识别保持各自独立状态。
**原三维临界非高斯共形全标度极限完整问题继续 OPEN。**
