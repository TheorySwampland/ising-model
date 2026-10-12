# 第56批发布采用核对：CNH 与 CSH 的原 source、精确范围和冻结载体

日期：2026-10-12 UTC。Unit：Ising 3.3.5。核对者：/root/advance_matrix_marks（MM）。

**结论：PASS；无必须修订项。本稿新增数学独审票为0。** 我是 CNH 与 CSH 的主要作者，本次任务是核对第56批最终报告、来源、已完成审查及作者接收的采用对应、原字节和发布路径，不构成对自己证明的独立审查。CNH 的完整非作者数学票仍只有 RSC 的1票，CSH 的完整非作者数学票仍只有 CO 的1票；root 的原 Gram 正锥与范围反馈属于作者侧贡献，计0票。两包的票分别归属，前驱票、作者接收、证据文件和本稿均不增票。

本批保留已审的有限单环范围，未采用随后提出的割集比较或任意更新命中候选。原三维临界非高斯共形全标度极限及原共同输出实际平均预算继续 **OPEN**。报告/source 中的本批发布和本稿采用核对 pending 是冻结时序记录，不能由本稿改写成提前完成的远端事实。

## 1. 精确核对对象与实际阅读

单位内相对路径以本 unit 为根。最终报告为 [output/batch-56.md](../output/batch-56.md)，最终来源为 [input/batch56-source.json](../input/batch56-source.json)。冻结和行政控制位于 /workspace/scratch/d781838df207/batch56/；十二件原数学文件分别位于 matrix_mark_research/general_field_followup/ 和 matrix_mark_research/source_completion_followup/，其采用副本位于本 unit 的 work/。

| 本次实际新全文阅读的对象 | 实际完整范围（LF） |
|---|---|
| 最终 batch-56 报告 | 1–121；完成元数据核查后另一次1–121读回 |
| 最终 batch56-source | 1–260、261–515 |
| ENTRY、README、input README 的最终导航 diff | 分别1–21、1–18、1–15 |
| CNH 主要作者接收正文 | 1–109 |
| report-freeze、pre-review-manifest | 分别1–285、1–146 |
| navigation-record、count-derivation、root-reading-complete | 分别1–77、1–58、1–65 |
| new-link-record、实际第55批 publication receipt 的本 unit 副本 | 分别1–205、1–184 |

以上新全文对象合计1819个不同 LF；报告第二次全文读回不重复计入。所有列出的最终范围均实际输出且未截断。此前在本连续会话的真实作者接收中，我已经完整读过 CNH 正文214/source197/freeze144/独审293，以及 CSH 正文434/source276/freeze217/CO新审438/新证据1349。CSH 本人新接收正文124及接收证据315也已完成保存后的实际全文读回和终验。本轮依据这些已完成阅读及如今逐件相同的字节核采用，不冒称再全文重读所有旧证明。

本轮对 cycle-reception-confirmed.json 1799LF 只读取必要的角色、读程、范围、计数和字段结构，程序解析全部对象/保护/绑定/规范化关系；不声称新全文语义阅读该控制。baseline.json 8004LF 只作 JSON 树和提交字段机械核查。五个旧 source/freeze 载体的来源字段、CSH 独审证据的来源和保护字段、作者接收证据的64个身份描述符也只作机械核验，不将此算作新的旧正文阅读。未读 AGENTS2 正文，未新读其他 unit 的数学正文，未运行任何数学程序或旧诊断。

| 关键冻结对象 | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| 最终报告 | 10258 / 121 | 233a6f9c49376017f47a3df3b1f20020faa55dcc0f1f425d2ae33a0401ee5803 | 6d51706ae3904fe1de41a60a11906ef0f9308468 |
| 最终 source | 24089 / 515 | dae66276e770360db35a06d777c4fe0a453cc285c8c9008f6f96bcef1ac31ae4 | 69167c7d35b97099cd3578ca86bd6e02df6d6159 |
| report-freeze | 12169 / 285 | 108831970685617cd7ad195b3dc75e2b25bb15df9090c2689e77eb120e87c4f8 | 102dfbdd93d4ea302afa2dddb0029cd07455e261 |
| pre-review-manifest | 6905 / 146 | 8cead7639df793e15d12ed991c8dc1c09ccd9344af292b72bc3d6797cabffed6 | 49037b33a1c0f06cdffa44cd837487e95ce275e5 |
| 根作者的 cycle-reception-confirmed | 78495 / 1799 | a458daab171580d3a56e9e18cd62615ed98b6aac96f8e99419adbd895710d475 | 3a82e614a03a31988f01670f64530c25944b036c |

root-reading-complete 的实际完成时间20:10:02 UTC 与 report-freeze 一致；报告121LF、source两段共515LF和三份diff的记录分别匹配。report-final.md 与本 unit 最终报告逐字节一致。root 原准备草案8880B/109LF、SHA256 ca452f52ac33d69efb6955fdcc30b47cee1a139304f88950a05315bc833b04d5、Git c2785403a7fc06ab40f05d9fcdcdeaef39ad968f 仍在其原路径，最终报告为另立文件。本人仅核草案冻结身份，不将 root 的全文阅读转记为本人阅读。

## 2. 已审数学被如何采用

**CNH 的特殊 source 条件没有被删掉。** 报告§1表和§3仍要求有限简单单环、至少三点、严格正有限耦合、任意独立有限实场，根 r 与 source b 是更新 i 的两个不同邻居。其避 i 原组件唯一为 V\i；原 current 权重不额外乘切边 cosh，端点费用的解析平方和任意 signed fields 的外部分区平方支付按原证明使用。CNH 的全部命中、coverage、固定 B 和同根 fixed-D 有序 Gram 只在这项特殊渠道假设下列出。没有把这个渠道单独当成全部原 source 的证明。

**CSH 采用了两个不同范围的定理。** 定理 A 支付任意 x、r、i、j 的 singleton，包含全部重合标签；定理 B 才将任意 x 下的集合命中及其非负 coverage 组合支付到“i 与 r 相邻”的情况。i=r 的含根支持论证另列。报告§5明确保留“i≠r 且不邻根”时的任意命中、非对角 B 和完整 g 缺口；该情形在本批只采用 singleton 及对角 B。标题中的任意原 source 不被用来取消更新位置限制。

报告§3保留 CSH 的完整弧规范化：内部自旋归一化传递矩阵满足 det M_A=4O_A，且 F_A=H_A+V_A≥O_A²/E_A+E_A。H_A 包含原 exterior 区间分区平方，V_A 包含全占据与单缺边项；并未将 current 压成只有奇偶的 Bernoulli 对象。强制点的场只从分子消失，全分母、腔场和两端有限场限制仍保留。弧恒等式由原 current 协方差身份先行建立，未以待证命中曲率为前提。

更新不在强制集时，原分子系数 α≥W_{xr}(V\i)/4>0、严格内点 cavity 比 λ 和两端余量保留在报告中；即使端点费用恰为零，严格凹二次式的内点余量仍支付严格性。x=r、j=r/x、x=j=r 的原重复源分子各自处理，没有用零长度弧代入冒充退化证明。CNH 与 CSH 使用的关键解析结论对应已完整审查并已真实接收的原件，本稿不将其重新记作自己的独立数学核查。

报告§4的邻根提升也保留必要支持条件：删 i 后是以 r 为端点的路径，避 i 原组件为前缀。若 P\{i} 非空，选距 r 最近的 j，hit(P)−hit(j)≥0 且在全部避 i 支持上为0；因此其曲率差是 (1−m_i²)E_Q[R_C²ψ]≥0。P={i} 另由含 i 正质量事件处理。一般标记的逐点大小并不直接给曲率大小，报告未作这种错误扩展。

## 3. 原 Q、R、full w、B 与 Gram 未被替换

报告§2以每个自旋归一化的原分区定义 W、Q、R，并保留分母 G_{xr}Z_V(h)²。Q_{xr} 是 source 与 vacuum 两份整数 current union 的完整指定根组件；x=r 只消去 parity source，指定根仍在。原删域均值在删除点零延拓，曲率为
\[
\mathcal G^\phi_{xr,i}
 =E_{Q_{xr}}R_C^2\phi(C)
   [\mathbf1_{i\in C}-(m_i-m_i^C)^2]
 =-\tfrac12(1-m_i^2)^2\,\frac{d^2U^\phi_{xr}}{dm_i^2}.
\]
本批采用后验坐标均值 m_i 下的凹性，没有换成物理场 h_i 的普通二阶导数。MCC 的原 current/坐标恒等式只按 source 的已注明范围使用；其采用 blob 86d0f16336222865464e8bca02c16ef1ad3c6186 与实际本地文件及 baseline 相同。

全部原 source 的混合系数恰为 w_xG_{xr}/F_r，其中 F=Gw、w≥0、F_r>0。报告保留每一个 x，包括 x=r，没有把 q 当 w、选择新权或重定 rates。原 qF≤w 等原问题接口没有被“小图上的更方便权重”替代；本批的固定标记解析结论本身也不另添无关谱帽。

删根 r 后的路径表示对非根 u,v（含 u=v）保留完整端点路径和沿路 tanh 乘积，根行列单列常数。B 的非负常数加命中表示与同根固定 D∋r 的
\[
g(C,D)=\sum_{u,v\in V}q_uq_v b_D(u,v)b_C(u,v)
\]
保留所有有序项、两种非对角次序、对角和重复标签。Gram 系数非负使用 b_D 条目非负，不依赖 B 为 PSD；root 的正锥归约优先权和作者侧0票明写。正耦合、有限场下 B 在 q_uq_v>0 时严格、g 在 q_r>0 时严格，报告同时说明这不是全场一致正下界。

对部分耦合趋零，报告只用同一环拓扑的非负连续延伸。单渠道保留极限 G_{xr}>0；完整原 source 使用 raw 求和，只要求极限 F_r>0，零质量渠道不归一化为0/0。不在 E_A=0 时继续除法，不延续严格性。源空独立块、零 rates 等也不因此被赋予额外全图谱帽。

**本批未采用新割集/任意更新候选。** 报告§5及source的边界同样未付一般 theta/一般图 B/g、任意递增标记、mark 产品、全局固定标记 domination。fixed-D 同場曲率不自动处理移动 D 或额外 R_D²；原 R_C²R_D²、N_{CD}、共同 p_t^{-3}、移动删除 Hessian、原相对四阶张量预算以及最终3D全尺度识别保持 OPEN。PG、PT、SAT 未被移入本批证明前提。这里的全图 all-mark 曲率反例边界与尚待证明的全局固定标记 domination 是不同命题。

## 4. 十二件数学原件、副本及审查接收关系

下表每项均重新核实际原件字节，并与本 unit 的同名 work/ 副本及 batch56_preparation/work/ 副本逐字节比较。所有 B/LF/SHA256/Git 身份同时与 final source、pre-review-manifest、report-freeze 及根接收记录对应；合计 **231509B / 4110LF**。

| 对象（完整公共前缀 CNH=cycle-neighbor-source-hitting-curvature；CSH=cycle-source-complete-hitting-curvature） | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| CNH.md | 12413 / 214 | ea4040e79c311b283949d5e448104cf1bd07f2244258911a31a29248b42bca37 | 415a56534dcc984892fbb9717f6f6821d52bfe94 |
| CNH-source.json | 10016 / 197 | 3cddf4550d40d325d22f9e77b65d823aac0f6393e78cf3d2ebc0935d4feabe74 | 187773b098ae325e76ac2de6ac0e58907a4da717 |
| CNH-author-freeze.json | 8105 / 144 | e05e27afabf865c54f3614de29fcd7f64edd5e1ed1c3e2909390d4497e7f8b3e | d0bc053a035bb76acadf171bfaec2d81903a3a88 |
| review-CNH.md（RSC） | 22726 / 293 | f8ba6641e00211f4e27d0487af2e660fa4ab619533a8c4d22730d9b7621d4aa9 | d13077f86183bf2d15f1e94db4c973dcdc98d40d |
| CNH-author-acceptance.md（MM） | 10408 / 109 | 4af1745836ff684681bcc6d83a8701f71ea0ce949050f831d010aa98b4c0df8f | f8cdf0d6b30b5c2fb5b085da6447ee0871eed5d4 |
| CSH.md | 21782 / 434 | 0d580d928caec72070e18754779fb012a2cd6267bed85dca709d6b2099eea461 | af895103d9d38f4ce08a618cce2ac516ebf38107 |
| CSH-source.json | 14362 / 276 | 3d0840cfdb052b32a5b63eea589845abe697dbf91ef4c79e29a06ec2a8dcfe14 | 4b7006eac3d7680395c732ab2dfaf24e32e2696f |
| CSH-author-freeze.json | 12292 / 217 | bfa007f80b62bd49bd27d03f4bb3cf481c6b77cc2fcd855b21a66df96596496a | e7d9c4cfe7fbe962c7eeb478b185f793880e0814 |
| review-CSH.md（CO） | 20453 / 438 | 7406401334404e04935ac5ba8b99fd57971830406758e75313a209eb6c27f6e0 | 41de807598ea41d4295549ca92fa3020e67918f4 |
| review-CSH-evidence.json（CO） | 58609 / 1349 | 5199e0eca7e16298a037378170e2d149f8f8b8018a47c4a42286ad5ca157b3cc | ba16a5c333716602627b987d7845cd45974990b1 |
| CSH-author-acceptance.md（MM） | 8896 / 124 | 3053bd07df750101ded7bb90963216701b745408b0b3ce58b006cb6414afdd59 | 9f6f79cac4cafb92e9ad6cc02c93d9582e10c2b2 |
| CSH-author-acceptance-evidence.json（MM） | 31447 / 315 | f57b3509014fdb9e7fde0c87157dbb9bc050233c78a4c57296d88b0e5d74928b | 6a33beb11067057e95fe0d54e58e69a073850402 |

CNH 采用的是 RSC 新完整非作者审查及本人已完成的主要作者接收，不增加不存在的 CNH 独审证据文件。CSH 采用的是 CO 新完整非作者审查、其单独证据以及本人真实接收两件。原主文/source/freeze 内的 pending、0票和原本地路径都保持历史字节，由后来的审稿与接收记录解释时序，未回写冻结正文。

## 5. 来源反向核验与保护证据

20:16:29.737375 UTC 的写前行政核验共 **723项，全部 PASS，0差异**。程序仅以 uv run 执行文件/JSON/哈希/链接/树核查。不是数学计算或有限样本验证。

| 实际原载体 | 逐项核对的身份描述符数 |
|---|---:|
| CSH-source.json | 14 |
| CSH-author-freeze.json | 15 |
| CNH-source.json | 10 |
| CNH-author-freeze.json | 11 |
| THS author-freeze.json | 19 |
| 合计 | 69 |

每一项都从根控制的 source_location 返回其原 JSON 文件和具体字段，核该字段原 path、bytes、LF、SHA256、Git 后读取目标真实字节；再独立递归枚举五个原载体，确认原69个位置无遗漏。各个重复绑定都与同一真实字节相等，不只接受根记录的 exact 标志。THS 的19项是既有来源保护，不把 THS uniform-field 表当作此次任意独立场证明，不复跑其算法。

CSH 主要作者接收证据的64个身份描述符全部重核，独审证据中的五个 carrier 身份和50件保护也核回实际文件。根控制的58个保护对象与作者接收的58个路径集合完全一致；按其规定的绝对路径排序、标准字段、UTF-8逐行 JSON 序列化，得到原58件保护摘要0a597848fdfe3fc9d8d674913f8548bfe27ae2592c158b019fbdac4bc663b29f。独审50件摘要仍为9b3a5f54adf94751b0672acfb96afa2936ec21b2b3bf1f2195acea042fec2cb0。并入十二数学原件后，交接前保护集合共60个不同旧对象。

两项 canonical 关系分别为原 AGENTS.md 与本 unit input/problem.md 的本地缓存恰等于指定 canonical 字节加一个末端 LF。实际剥去这一个 LF 后 B/LF/SHA256/Git 均相等，缓存未改；没有把 canonical 长度与缓存长度混写。冻结报告/来源/草案/控制/导航 before/after/diff 共21个对象另纳入交接前身份保护。哈希读取不声称全文数学阅读。

## 6. 已发生的第55批收据、导航与发布树

第55批实际提交为 fa6fdeae29dc130681241f080832edcf9318a0b1，Git时间20:04:11 UTC；其固定提交 raw 完成时间20:04:35 UTC。纳入本批的收据为8182B/184LF，SHA256 b62230ad54fcc734acb8f7988d539080c396a18e6c0ee72526cc785666600af0，Git2fdab0ae03e0595199e6ffc8bac638554326ff7c；它与 batch55/publication-receipt.json 原件逐字节相同。该收据14条记录、472846B及成功非force更新/全部raw精确/空失败列表已核；每条记录重新对照 baseline 对应 blob 与本地原文件，三导航用保存的第55批 before 字节。本次本人没有新发起远端读取，不把这些机械比对冒称自己的重新联网 raw 回读。

baseline 的 root/research/own 树均标为未截断；我由实际 JSON条目重算 Git Merkle 哈希，核所有19个单位子目录、单位根、research根和仓库根。提交至 root/research/own 的引用链与source、收据完全一致。起点 own 为 c0e46cc6c4250ecba3dbf5f58b54aeb3c2ef982c，956 blobs、19目录、975递归项；root为9fc86504d78d75c175e991d77d57cdf7583f10dd，research为4c15ef2df4985de59a223875be9e9d9b6e2ab5bc。

三份导航都由保存的 before 与当前 after 重新生成 unified diff，和已全文读过的冻结diff逐字节一致；before 的 Git 分别吻合 baseline。ENTRY 的438→448LF只插入新批并把第55批“当前”标题改成历史标题；README 的506→515LF与 input README 的485→493LF只插入新段，没有删改旧正文。标题以外的旧导航内容保留。报告和这三段新增导航重新抽得29个相对链接，其中恰4处指向本稿；其余目标全部存在，对应唯一既有 MCC 链接的旧blob也吻合。

最终路径集合由18件 pre-review-manifest 再加本稿构成，18件冻结总量498633B；19项全部唯一。和 baseline 的真实路径集合做差，结果恰为16个新文件及ENTRY.md、README.md、input/README.md三件替换，没有新增目录。以仅这19路径覆盖旧记录，得到972 blobs、19目录、991项；953个旧非导航文件按原 mode/type/SHA 逐项留在计划树中，历史 checkpoint 和合并审阅路径均在保留集合内。其他13个unit的树项及根/共享项保留是执行计划要求，不能在尚未发布时改写成新的远端完成事实。

发布仍须由 root 取执行时最新 main、核本 unit 起始树等于冻结 baseline、保留其他unit和共享项并作非force更新；真实收据只能在更新成功及全部固定提交 raw 回读后另建。本稿不发起远端写入，不预填本批未来commit。

## 7. 最终处置与不扩大范围

本批报告、source、三份导航、十二件采用对象和原来源对应一致，无必须修订项，可由 root 按上述冻结范围采用。唯一新增文件是本稿 work/review-batch-56.md；没有修改原报告/source/navigation、原 CNH/CSH/THS/SAT 或其他 unit，没有新增第二份采用证据文件，也没有对新割集/任意更新候选进行正式冻结。

本稿保存后的实际完整读回、同一723项行政检查再执行、60个旧保护对象及21个控制对象与写前身份比较、最初14项输入身份复核、19个最终路径及29链接全部存在核验，须完成后才正式交接本稿身份；最终非递归 B/LF/SHA256/Git 和真实终验时间由交接给出，不在本稿递归填自哈希。若发现差异即先报告，不回写冻结输入。

**本稿裁决为发布采用 PASS，必须修订项0，新数学独审票0。原问题 OPEN。**

