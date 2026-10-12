# 第 44 批：完整报告、来源、复制与导航接收

2026-10-12 UTC。Unit：Ising 3.3.5。接收核对者：`/root/review_source_defect`。本文件只接收本批精确冻结的报告及其保存、来源和导航边界，**零新增数学票**。CHD 与 CHU 各自已有一张完整独立非作者票；本次比对既有审查的采用范围，不再投第二票，也不为 CA、TP、RP 或更早祖先增加票。

## 1. 结论

**PASS，无必须修订项。** 第 44 批报告、来源、12 份原样复制对象、CHU 历史原文档案、第 43 批真实收据及三份导航新增段，与本审阅者已经完成的 CHD/CHU 完整数学审查一致。新 CHU 作者接收已完整实际阅读，其对象和结论准确，作者接收不增加独立票。

本批可在 root 全文接收本文件、将它精确复制至 `work/review-batch-44.md` 后，按冻结计划进入实际发布；目前四处指向该文件的链接只等待这一次复制。这里没有第 44 批的提交 SHA、ref 更新成功或 raw 读回收据，不把准备完成写成发布完成。原“三维临界 Ising 模型的非高斯共形标度极限”完整命题仍为 **OPEN**。

## 2. 本次精确冻结身份

自有目录为 `/workspace/scratch/d781838df207/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/`。以下都是实际文件字节计算值。

| 对象 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| `output/batch-44.md` | 13938 / 241 | `378fecc1cfba63f3be5b8b8a47911b2de247c410e98254e64a156e8d3b48f5e4` | `f0cc1d07c1a4a9bcc26dc8a59371487d09d23eee` |
| `input/batch44-source.json` | 24796 / 458 | `2242df26067c51963f97a6cd072bb48c08eb41e494453c4781ded15f65b78088` | `b316ecdf1a1222bb03a3d70005b2743e5717672c` |
| scratch `batch44/report-freeze.json` | 2423 / 68 | `897b59dc7d69038e319b65decfbc6a9b361b5e87ebef1198b93c0787d100ea8c` | `3bbd9fdcbf99c69c7df280f7474616f56e539ca0` |

冻结时间为 **2026-10-12T09:53:57.850384+00:00**。report-freeze 的 report/source/navigation 对象与实际文件及来源内相应对象完全一致；来源不写自身哈希，因此没有自哈希循环。实际报告与 `batch44/report-draft.md` 逐字相同，本接收也没有对报告做编辑。

## 3. 实际阅读与本次审查性质

本次完整实际阅读冻结报告 241 LF、冻结来源 458 LF、新 CHU 作者接收 52 LF、report-freeze 68 LF、copy-record 112 LF、navigation-record 50 LF、第 43 批 publication receipt 145 LF，以及三份实际 before/after diff 的全部新增文字和唯一旧标题变化。报告与来源各一次完整显示到文件终点；不是只读摘要或公式。

`batch44/prepare.py` 的 168 LF 已实际查看，并只读解析其 AST，取得三个实际插入的文字常量及复制路径；没有执行该准备脚本。基线 JSON 的全部结构与 672 个条目已完整解析、核身份并比对相关 canonical 对象；没有把目录元数据称作新数学证明阅读。35-LF 历史档案已完整解析，三段 raw UTF-8 与此前在 CHU 审查中全文读取的历史原件做精确往返核对；本次没有把再次解析原件身份写成新全文数学独审。

此前紧邻任务中已完成的全读、全审及其精确版本继续有效：CHD 正文 556 LF、来源 119 LF、冻结 64 LF、完整独审 290 LF、作者接收 62 LF；CHU 正文 156 LF、当前来源 167 LF、当前冻结 137 LF、完整独审 218 LF，以及其旧来源 147 LF、旧冻结 114 LF、38-LF 差分。本次对这些对象逐字复制与哈希复核，并将报告陈述逐项对照既有完整审查；没有另投票。另定向核对了实际复制 CHD 正文中的 CHD3–CHD5、CHD20 引用位置，与报告编号对应。

CA 正文 413 LF 与完整独审 278 LF 已在本次 CHU 数学审查任务中全文读过；TP 正文本轮链条的新读范围仅为 1–100 LF，TP 独审只核 canonical raw 身份，完整定量证明按 CA 原链继承。本采用核对不假装重新全读 TP 的 398 LF 或独审的 421 LF。原 RP/current 定义按 CHD 的既有精确来源与完整独审继承。

根 `AGENTS.md` 的 exploration 规则已完整阅读并遵守；未读 AGENTS2。本次只新增指定 scratch 接收文件，不修改任何冻结对象、已复制文件、导航、其他 unit、远端或论坛。

## 4. 十二份原样复制及审票绑定

已核对每项 scratch source 与 unit destination 的完整字节相等，再分别验证 Bytes、LF、SHA256 和 Git blob；12 个路径互不相同，均不在第 43 批旧 blob 集中。copy-record 与 source 中的 `copies` 数组完全相同；两份 `adopted_packages` 所绑定的正文、来源、冻结、独审、作者接收，均是对应数组中的同一个精确对象。

CHD 的五个 source 位于 `/workspace/scratch/d781838df207/actual_average_research/`，CHU 的五个 source 位于 `/workspace/scratch/d781838df207/cyclic_hub_compatibility_research/`。后两项分别来自 `batch44/chu-source-history.json` 与 `batch43/publication-receipt.json`。

| Unit destination | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| `work/cyclic-hub-deletion-obstruction.md` | 28294 / 556 | `5fcf268937728dbaf5f90e236b33346021d1bb5af8708b2aae34b4838973543c` | `782336ade55d08dd192bd91d76e816bff3c4838b` |
| `input/batch44-chd-author-source.json` | 8406 / 119 | `b960ecf25c1cb88719bf95cb1dac3a95e845059b953b501909f6030fc5e6287f` | `bafd255cb4457806a73f5c35bb5be15ae0d9c5ef` |
| `input/batch44-chd-author-freeze.json` | 3512 / 64 | `41ee39a37c9370aa3803826b3d42a710d7838974c9c4516f8d1d01d17d116d67` | `1ea6b6e24a4b46f0198857ab8e3cf22ab3cd0efd` |
| `work/review-cyclic-hub-deletion-obstruction.md` | 26067 / 290 | `9d42f069cb6eb805ace0618e79753ee7b96768d97b42e73a88c153393ddc07a6` | `7f379b91b952d03d32f0129ccd59c300d0610967` |
| `input/batch44-chd-author-acceptance.md` | 9647 / 62 | `1dafa98773a76200bfd478e95d99b757753e06d05a800409f5dd485d2a607296` | `92309a76bdcbd30985d757f03da1a02091ef57d9` |
| `work/cyclic-hub-original-energy-compatibility.md` | 12779 / 156 | `ee0e5436095096151aaacb8c2c628886660f33aa2bb345a3550ac822ed01c455` | `7b86bad6a3e9f81259296abd23afc89583b0c770` |
| `input/batch44-chu-author-source-v2.json` | 10706 / 167 | `369f30d166ebab888c11f110c41e3060b0aac8bdced2de4735fee8b6103564a2` | `71a76486211d1202df6f0bc3b971f112e3430d48` |
| `input/batch44-chu-author-freeze-v2.json` | 7688 / 137 | `c9e4d7070a1e3a8c104887a5570865d48b08cc6b6f78e9ef1d190737a37448bd` | `579df8c43c235d2be3a8eb4ce569da7035a9bbb9` |
| `work/review-cyclic-hub-original-energy-compatibility.md` | 24409 / 218 | `42965bf88e7fc66e2a19a352be8e1a6e01bc889bcfb7e40bd3da6762425836b3` | `b262d7761507c6a1605d7829058895b9fbe16779` |
| `input/batch44-chu-author-acceptance.md` | 6746 / 52 | `99ca2fa0a31fa8a4f37cce3fab5a1894134959dac6aa60022cb6225b2089269f` | `59bad3de6f4bc871501c687f26a6399197057bd6` |
| `input/batch44-chu-source-history.json` | 21184 / 35 | `bf3331d86df23a0362cf1ca059304291aca8fee42af218558a468bb4ec9b35bb` | `ee337d8b041cdad9067cbc0b8170b29b1dfb354c` |
| `input/batch43-publication-receipt.json` | 5176 / 145 | `4dab3991d23671f1445def5b0daae5e540a05f9a9e022ffae01e0c394a33d3d5` | `091da93a1447fbc182a65bf4ee5546046d4990af` |

CHD 作者为 advance_actual_average，root 的路线指导属作者侧贡献而不作独审；CHU 唯一作者为 root。两份数学独审均是 review_source_defect 对相应完整候选各自完成的新审查，并有各自不同的冻结身份和完整正文，不以一张票替另一候选。第 44 批采用这两张已完成的票；本接收零额外票。

## 5. 新 CHU 作者接收与来源历史闭合

新作者接收 52 LF 完整明确接受 CHU1–CHU8 和全部无编号、来源、量词与范围，不只接受主不等式。其四项绑定对象与 CHU 当前正文/source-v2/freeze-v2/review 完全一致。作者实际读取独审区间 1–130、131–235，覆盖其真实 218 LF；作者接收本身已由 root 在 1–100 全文读回，又由本审阅者完整阅读。作者无新增独立票，root 的旧 TP 作者/CA 共同作者身份也不因此改变。

接收正确保留：确定性 \(0\le a\le1\)、全部原物理观测与原速率、零时刻直接零场约定、所有有限正时间的实际 channel、原 \(T_{0,N}\) 和原 \(6V_N\)、完整 Brownian record 的有限模型充分性、latent 中心零源零速率而其相互作用仍存在，以及“没有逐原子计算两张完整 Gram law 或证明任意完整平均不同”的限制。未撤销旧 fixed-\(R\) passage。

历史档案保留的是三个实际 raw UTF-8 字符串；逐个解码后与旧文件字节完全相同，以下身份均已重算。

| 历史对象 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| 原 `cyclic-hub-original-energy-compatibility-source.json` | 9513 / 147 | `4c73d711908437a0d73eeedcdf4b0dddd4756337354c3539a59e9e30ef833469` | `fd8bf059cab4e6132d0d46bfd160fa4ed6136083` |
| 原 `cyclic-hub-original-energy-compatibility-author-freeze.json` | 6548 / 114 | `df4996d01279ff582ff559f62a019158696198f48014f1d8c4576e1f9029f5b9` | `974e60e5bfb3f8adccd9a66eee856229b2e17ba8` |
| `source-v1-to-v2.diff` | 2402 / 38 | `59e7e2404a49f5cdb00cecbd30a2deb1ac81077a9be5d813382078cbbd9697b4` | `bba4896610e2e2a4f0e609a36951b5a29c9fccc9` |

对 source-v2 去掉新增历史说明 `source_revision`，并将唯一原字段 `main.root_actual_read_scope` 恢复为 v1 值，解析后的 JSON 与原 source-v1 完全相同；从实际旧、新原文生成的统一 diff 与保存的完整 38 LF diff 逐字相同。数学正文未改，仍是 156-LF CHU-author-v1。修订纠正的是“1–180”读取记录与真实显示命令“1–230”的差别；正文实际只有 156 LF，两者都覆盖全文，不能称作数学 v2 或漏读数学正文后补审。

旧正文/来源/冻结中的待审字符串保留其冻结时状态；新 review 和作者接收解决后来的采用，不回改历史。归档 JSON 的 35 个外层 LF 不替代原件各自 LF，已做 raw roundtrip，未重排或规范化旧件。

## 6. 报告对 CHD 的采用忠实性

报告 §§2–4 保留原 \(N+3\) 顶点、全源 \(w_i=1\)、全部物理观测和精确 \(q_N=6/(3N+14)\)。三行 \(F_i\)、hub 度 \(N+2\)、原 \(P_{N,t}\) 与字段 \(h_i=\sqrt{q_N}O_i(t)\) 均与已审正文一致。报告中的 \(O_t=t s+\sqrt t Z\) 是每个固定时间的 endpoint law；完整路径仍是 CHU 明定的 Brownian 记录，没有把同一个固定 \(Z\) 的 \(\sqrt t Z\) 当成整条 Brownian 路径。

原删除 \(C=\{0\}\) 保留 \(M_N=q_N\)、\(\rho_N\le1\)、\(\rho_N\to1/2\) 及
\[
\tau_N=q_N^2\left(\frac{17}{6}+\frac{17N}{18}+\frac{N(N-1)}{16}\right)\longrightarrow\frac14.
\]
不存在逐分量统一 \(\tau_C\le K\rho M_C\) 的结论，与原 source、root law 的 admissibility 一起引用，没有把它升级为整个原平均的反例。普通叶主子矩阵的零对角和正交叉项确实禁止把标记视为 PSD；报告没有把 entrywise 正性当 Loewner 序。

在固定 \(0<t<1/4\) 下，报告保留原质量 \(\mathfrak Z_N=E_{P_{N,t}}R_N^4\) 和精确 \(\nu_{N,t}=R_N^4P_{N,t}/\mathfrak Z_N\)。其 \(u=t/2\)、centered \(Y\sim N(0,u)\)、严格质量极限 \(e^{3u/2}E\operatorname{sech}^3Y>1\)、正 score 极限的 \(1/2\) 系数及完整分母，与 CHD4–CHD5 一致。固定 \(K(t)\)、\(b(t)\) 的排除只是逐 pair、图上一致的指定支付；不把 \(\nu\) 换成 \(P\)，也不把 pair mass 设为一。

实际第五矩界 \(E_PR_N^5\le C_t=4e^{13t+t^2}\) 只用于相同固定 \(0<t<1/4\) 范围内的统一可积性；报告明确它不是逐输出上界。显式条件自旋分解、精确 Gaussian 和及消失涨落是已审解析证明的一部分，没有用未经证明的高维 CLT 或时间 Taylor 展开替代。

报告正确绑定原 \(Q_0(\{0\})=q_N(4/9)(3/4)^N>0\) 与唯一指定原 Gram atom \(\mathcal A_N=(0,\{0\},\{0\})\)。原 \(T_{0,N}\ge4q_N\)、\(\Pi_0(\mathcal A_N)\le(64/81)(9/16)^N\)、\(K_t=C_t^{4/5}\)、其质量贡献的 \(64K_t/81\)、两个 self-score 贡献的 \(1024K_t/81\) 以及删除质量额外 \(2q_N\)，均准确对应 CHD20。该单 atom 的指数衰减没有用来支付其余所有 atoms、证明一般 MC9 或控制 moving Hessian。报告、来源和三个导航都明确保留这一限制。

## 7. 报告对 CHU 的采用忠实性

报告 §§5–6 使用同一个 CHD 原有限实验，只允许确定性从属可观测量 \(X_a\)，未重调先验、source 总规范、速率或输出。CA5 的条件逐项指出：有限 cactus、唯一三端口循环、其余桥、全物理观测、原 source projection 恒等和 \(q_NF_i\le w_i\)。在 \(t>0\) 把 \(O_t/\sqrt t\) 代入 CA channel；\(t=0\) 按已链接完整 CHU 及作者接收的直接零字段约定，不定义 \(O_0/\sqrt0\)。

\[
\mathcal E_N(t;a)\le(1+6\sqrt t)^2T_{0,N}
\]
的 \(N\ge2\)、全部有限 \(t\ge0\)、确定 \(0\le a\le1\)、全部有序重复指标及原 \(T_{0,N}\) 保留准确。原正方差 \(V_N\ge N+3\) 和原分母 \(6V_N\) 没有换成 latent/source-\(a\)/删域方差；\(T_{0,N}\ge4q_N>0\) 避免零能量比值。固定时间的常数统一于 \(N,a\)，没有统一于无界时间的有界常数声明，也没有加入 CA5 本来不要求的 \(\rho\) 或小时间假设。

三条 latent 边的 \(\eta=\sqrt{2/3}\)、center 零来源零观测速率、三个物理边界自旋的完整 Fourier law 及未归一化权重正常数，均按完整 CHU 原稿采用。保持物理 prior 和任意实字段 posterior，以及同自旋同噪声的原实际记录，来自完整边界构型等式；不是只由三对二阶相关相等推断一般 posterior 等式。

报告准确区分两个删域图：删 0 后原边的相关 \(1/2\)，保留 latent 中心的路径相关 \(2/3\)，原 \(B_{12}=q_N/6\) 与增广零条目，以及 CHU8 的共同 full MGF 分母、\(1/6\) 系数和异号字段负差。它只排除从 full physical posterior identity 直接识别原 component/current/Gram/likelihood；没有声称算完两张完整 Gram law 或证明它们某个全平均的次序。

因此，“单个原 pair 支付失败”与“同族完整原实际 tensor 上界成立”在报告中是精确兼容的两个对象。CHU 只是既有 CA5 的应用及新的删域辨析，不是新 CA/TP 证明，不是一般 MC9、marked-cluster domination、moving/fixed Hessian 比较或三维网格极限。

## 8. Canonical 依赖、读域及排除项

来源的四个定量输入均与 baseline canonical blob 一致；各自 fresh raw 文件位于 `readonly_unit_sources/`，本次重新核其完整实际身份。既有完整 CHU 独审已列 SHA256、Bytes、LF；当前来源的四份 `actual_raw` 也与那些值全部一致。

| 本 unit 既有来源 | Canonical Git blob | 本批采用范围 |
|---|---|---|
| `work/cactus-source-reduction.md` | `5fc30b31bf8891e5d46d31cc6d03dfef65c094da` | 精确 CA5；完整 CA 正文已读。 |
| `work/review-cactus-source-reduction.md` | `f507d808abc9ee8950777d7fec42466bf6fe84f7` | unicycle_review29 既有完整 CA 独审，零新 CA 票。 |
| `work/tree-path-source-payment.md` | `d57c59a75bd25a7cafaad877de2eec5f21ea85ad` | TP5 接口；本轮新读只到 main 100 LF，完整证明由 CA 继承。 |
| `work/review-tree-path-source-payment.md` | `df578d40080ddc9495092ff856dd7ce1b53bf8fc` | 本轮只核 raw 身份，未声称新读完整审查，零新 TP 票。 |
| `work/root-pair-posterior-budget.md` | `016dbf0d0bddadbda6910aa0f24852657732f497` | 原 source-plus-vacuum current 与 Q/Gram 恒等式，按 CHD 链继承。 |

CA/TP raw 的不可变读取 commit 为 `6a604902b8b1a752cea1e9a0e74c2fe470bfeeea`；第 43 批基线保持这些相同 blob。原 `input/problem.md` canonical 为 `a7f72f81c2525372171d0ae3b6470d77a32bf8c6`；本地旧缓存为 2305 B/20 LF、SHA256 `8c3ee8807f1bc07ca1e65bb12d6164369ae87946d41243e0ae56a62e9630cd2f`、Git `6ea591be991a23159781de1a2ecdda2912ed3514`。实际验证去掉其一个末尾 LF 后得到 canonical blob，来源如实记录该缓存差异并不上传它。

source 内 `root_actual_reading.navigation` 的“将在接收前读 diff”是生成来源时的历史状态。root 在本次正式交接消息中明确报告已实际全文阅读所有导航 diff；本审阅者随后也完整独立读了实际 diff，因此接收时该读域已完成，无须回改冻结来源。其余作者读取、独审者读取和 metadata-only 范围分开记录，没有把任一方的读书行为挪作另一方新阅读。

ENTRY 中“各一张新票及独立作者全文接收”的“独立”按 root 正式交接说明，指另存一份作者接收文件；不指作者成为非作者 reviewer。报告 §7、source 各项票数及两份作者接收都明确作者侧零票，本接收按该一致含义接收。没有新增一名所谓独立作者或额外审票。

RSC 原 Q 增标记候选、AA sign/幅值添叶桥、BFV/WPV/EIV 等其他支线及搜索结果，均列作本批排除项。Princeton correction 页面只以 root 后续另一路搜索的 abstract/metadata 读域记录，未把未读 correction 公式或完整证明当作 CHD/CHU 输入。本审阅者本批未新读该网页，也未新增外部论文或 peer-unit 数学前提。十四 unit 的完整初始 survey 仍按第 38 批原记录；后续十三同行树元数据不是新证明亲读。

## 9. 三份导航的精确旧文保留

三个导航实际完整 diff 已逐段核语义。用只读 AST 取得作者三个插入常量，分别正向重建新文件，并删除该常量、对 ENTRY 恢复唯一旧标题后反向重建旧文件；两方向都与实际完整 bytes 相等。故没有仅靠行数或差分摘要来声称旧文保留。各插入块均 10 LF；ENTRY 另把“当前接续记录：第四十三批”改成“历史接续记录：第四十三批”，其余旧字节逐字恢复。

| 导航 | Before Bytes / LF / SHA256 / Git blob | After Bytes / LF / SHA256 / Git blob | 实际新增块 |
|---|---|---|---:|
| `ENTRY.md` | 49005 / 316；`42d475424d62454b32d8b2d937588a05750038ddfbd10eeaa641c54fb0cb1028`；`c9a3bb5fd70a334966d60ae74b46dfbaf343134b` | 50649 / 326；`4ec68e0d8555f2ac7f6347c354aaa22f9f2fe7b66d4e42971d2a5ffa8b65c79e`；`b4951033a8969004f3360b541c808b0409584940` | 1644 B / 10 LF |
| `README.md` | 70000 / 394；`5e7a1858fa143103930cb23388fd919d34e3939304a8d9f01471651bfd32e998`；`4d733ee33d14f956148e3b9ff3b928a389c869da` | 71544 / 404；`49b28392edf4742557d6c58216a88c38120f72b02852fe9e9ff3070eab2ab4f9`；`7ca9fc4b791de96d323893cfc225fc12405fcb6d` | 1544 B / 10 LF |
| `input/README.md` | 49412 / 353；`0c7df6370da502f32adab067249064537dd5d0ef210c74725781c7c6c92bd597`；`aa57cd0735c39401e8cdc0cde0df0ad586165789` | 50920 / 363；`f6f0b9a48d85ed12cac2b50257c729acac298fc1a157f84bae0e6b5bd303ea17`；`d313eea40b55862e05b2fb7fe036c111606274df` | 1508 B / 10 LF |

新增 ENTRY、README、input/README 对正时间范围、单 atom 只处理指定项、CHU 的 CA5 应用、原 \(T_0/6V\)、full posterior 与删域不同、零额外作者/报告票、原目标 OPEN 及既有 fixed-\(R\)/相对下界保持，均与报告和两个已审主稿相符。

## 10. 全部新相对链接及局部缓存区别

已检查报告、三份导航新增段以及本批六份 Markdown 复制件，共 10 份新 Markdown 文本中的全部链接：**33 个相对链接出现，13 个不同目标**。其中 **29 个出现已闭合**，其余 4 个均指向尚待精确复制的 `work/review-batch-44.md`，分别来自报告和三个导航。本审查正文只用路径文字，不增加新的 Markdown 链接；root 原样复制本文件后，这四处一并闭合。

CA 的 `work/cactus-source-reduction.md` 在本地部分 own 缓存中尚无同名文件，但在完整基线树中已经存在，且 canonical blob 与本次实际核验的 `readonly_unit_sources/cactus-source-reduction.md` 一致。首轮仅按本地 `exists` 的检查因此列出它；补充基线目标判断后确认为仓库内有效链接，不是冻结稿件的缺失或修订。其余闭合出现可直接从当前本地文件解析。所有解析出的目标均留在本 unit 范围。

唯一新外部 Markdown 链接是第 43 批 commit `69c71f2f5087ef28f44d57ad1076c1857f3cda98`，与实际提供收据、commit metadata 和基线一致。本次没有为该链接另做远端 GET，也不把本地链接检查称作新远端 raw 读回。

## 11. 第 43 批真实收据与第 44 批变更集合

第 43 批收据完整 145 LF 已实际读完；其原件与本批复制件逐字相同。收据的已发生事实与 root 交接、给定 commit metadata 及第 44 批基线一致：

| 项目 | 真实第 43 批记录 |
|---|---|
| Commit | `69c71f2f5087ef28f44d57ad1076c1857f3cda98` |
| Parent | `a51e6fad474fc39ee548ba45a898b6b56bd3ee87` |
| Committed UTC | `2026-10-12T09:36:37Z` |
| Verified UTC | `2026-10-12 09:37:16 UTC` |
| Root tree | `22764edda8a7b3fd2b22d75da90f38d6af4fdd7f` |
| Research tree | `273c808161a5f916345fc03a80d38ead463b7285` |
| Own tree | `88597f8aadb82b6b0b7b7705ccb8c33ed5402eeb` |

收据列出的 **14 个 raw_readback** 均为 true，且每项 SHA256、Bytes、LF、Git blob 已再次与当前原件或本批 navigation-before 的实际字节核对，并与 baseline 对应 blob 一致。其 11 新文件、3 旧导航、保护 652 个当时旧非导航、13 同行树与共享内容保留等发布记录与第 43 批采用边界一致。这里核的是提供的真实发布收据和实际本地字节，不宣称本审阅者重新下载了 14 个远端 raw。

第 44 批基线 root/research/own 均标为未截断，own 全集为 **672 entries = 666 blobs + 6 directories**；research 中有本 unit 及另外 13 个 unit。12 copies 加本报告、source、本接收，恰为 **15 个新路径**，全部与旧 blob 集不相交；只修改三个既有导航。因此拟变更 **18 文件**，保护的旧非导航集为 **663 blobs**；完成后应有 **687 entries = 681 blobs + 6 directories**。无新增目录，无需改变任何同行或共享条目。

该保护结论描述精确采用计划和按原 blob 基线重建的变更集合；实际第 44 批 ref 更新、最新父提交与全部未变 blob 的最终验证仍由真实发布步骤完成。报告/source 要求发布前再取当前 main 的实际父树、保留其他 13 unit 和共享/root 内容、expected-parent 非强制更新，并对全部 18 变更逐字 raw 读回后才写新收据。本接收没有提前填入那些未来成功事实。

## 12. 保存核对身份、剩余界限与裁定

本次额外只读控制对象也已核实际身份，便于复现保存边界；它们不是数学证明。

| Scratch 对象 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| `batch44/baseline.json` | 225096 / 5586 | `532e451253b8cf42cfc09fe011aa5d1f67ed0b103a7cb808135d06a0a35143cf` | `cba4c42249dc46914480025548f94c7c2502b663` |
| `batch44/copy-record.json` | 5016 / 112 | `d571d44a3b0193817a33bf5da0faf6e7ce93f8cec74e64cc49d85629c8d081bb` | `ef7b7c33d3382a98db1f44b5c3c7980504279075` |
| `batch44/navigation-record.json` | 1739 / 50 | `591a28e4c3cdb30a9b23ba9960fa0e2d7c9cb1fb4ca2c614c1ef8221814adbce` | `3e955b31482f0d71720435c8f32c9eb7ac6b5dd6` |
| `batch44/prepare.py` | 20405 / 168 | `c73ebf56adc3d7cdc9a3f7967d69b3c40b992fc8c788f1df4c738cd52c9e6660` | `3a6e2c5983c230bd78ad6ea9839fa95d13359bce` |

未运行数学程序、模拟、枚举、数值积分、符号证明或浮点诊断；所有执行均为只读身份、JSON、AST 字面值、exact diff、路径和集合核对。未执行作者准备脚本或任何发布器。本次只创建本接收文件，没有写入其自身哈希。保存后实际全文读回本文件，再核其前后身份与报告/source/导航/复制对象未变，最终交接给出本文件 SHA256、Bytes、LF 和 Git blob。

报告没有将单个坏 pair 的稀有性推广为全原平均支付，也没有将 CHU 的三端口 cactus 应用推广为三维增长多环图。原一般加权似然/费用、一般 MC9、moving tensor 支付、临界三维非高斯定量地板、全实网格唯一极限与完整共形协变仍待完成；旧相对下界与完整 fixed-\(R\) passage 保持原范围，报告没有相互抵消这些不同层次的状态。

**最终接收：第 44 批精确报告、来源、12 份复制及历史链、3 份导航增量与采用范围 PASS，无必须修订项；本文件零新增数学票。** 待 root 全文接收并原样复制本文件后，本批采用包与链接闭合；实际发布及验证收据另记，原目标继续 **OPEN**。

