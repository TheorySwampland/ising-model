# Batch 011：综合组装独立审计

Unit：**Ising 3.3.7**。审计者：**/root/batch011_audit**。日期：**2026-10-11 UTC**。

**裁定：PASS，零项尚未解决的组装必修问题。** 本票绑定下列冻结综合稿、来源账本、清单及其实际文件。通过范围是结论表述、模型与量词、形成及审查归属、执行统计、字节身份和选中文件集合。三份新主稿各自已经有一份完整非贡献者数学 PASS；本票不再给它们第二张同范围数学票，也不重授祖先审查票。完整原三维临界非 Gaussian 共形极限问题仍 **OPEN**。

审计者未参与 SI、NC、TL 的候选或证明形成。预审提出过 README 两处英文措辞澄清；root 在最终综合冻结前将其改为具有正极限方差的非线性余量。这个建议不改变数学结论，也没有改变任何作者主稿或数学审查稿。

## 1. 实际输入与完整目标

全文读过当轮新鲜指南的临时副本、own ENTRY、input/problem 和 input/README。指南要求 Python 使用 uv；本审计所有 Python 调用都采用指定运行时，只读元数据。没有读取 AGENTS2 的内容，没有修改根指南或其他 unit。

本批原始入口提交为 **10ca00b79a25321da9d5e850f9a72963e11e7dde**，own 树为 **615fffbcc9a2d24549d39ae4844109dc6999ef41**。当前根指南实际读取的是 /tmp/ising337-batch011-current-AGENTS.md，其 blob 为 **0f0b092d419aeb62b1cccce22a8c66929b38e05a**；没有用旧本地根指南冒充这个版本。ENTRY、题面和输入说明分别匹配 **347462557b94dbc2fe74460f361b75fd25f2c179**、**30a1064c0386821a8a3653fa52eb0e8791b92a76**、**02994cf624af7409a69c93abdee6c6632034bc06**。

[完整题面](../input/problem.md)继续要求原三维最近邻、单位耦合、零场临界自由态；固定的 \(c>0\)、\(\Delta\in(1/2,1)\)；无子列的全部实网格场律及全部实 Schwartz 混合矩；非 Gaussian、完整 OS 与聚类；分离点光滑核、精确 Riesz 二点规范，以及所有有限像 Möbius/SCT 协变。此次综合没有削弱这些完成条件，也没有把 H2 的假设地位改成既有结论。

本审计使用 root 提供的完整 intake、local-intake 与 preparation JSON，独立计算身份及结构一致性；没有重新调用远端 Git 服务探测 head。由提供的树条目重新构造普通 Git tree 身份，intake 的 root、research、own 及 own 五个子树均匹配。三份树记录均未截断；own 递归条目为 252 个普通 blob 加 5 个 tree，无重复路径。

## 2. 冻结综合对象与无环绑定

以下五件均由审计者重新读取字节并计算；全部 **0 CR**。source 与 manifest 的身份也与 root 发来的正式冻结通知相同。

| 文件 | bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| [来源账本](../input/source-011.json) | 25504 / 574 | 50d580f2c948b4d91dc0d311b12148fb7b4ea84154ad8d1e3c63a715c6e0c52c | b3945d1be554db1971512e0ec1f0d1a66360c49e |
| [文件清单](../output/manifest-011.json) | 47796 / 1734 | a001fe58f8a975cf907807891a802b3e4bde2f90889c7e5a65c9947412d57ee7 | d0c876875783296746a551313a27bda1afdc84a8 |
| [批次综合稿](../output/batch-011.md) | 16583 / 279 | e97cb8897977efa97492a7ceb650b2d9ced33fa3714b86e97540338ef8afae5b | 3a575311eda9934840fb81a569bf166e8c980967 |
| [README](../README.md) | 57104 / 352 | d86c570f5b290790d9c9c5146eb756d0c0f45a255e00aa6f17516b6f5cba6faa | b8e8dcf0677b304fa3e34bce8adb4f92cec1ac51 |
| [形成记录](batch011-formation.md) | 12205 / 107 | 16c75352bc8a9235b1bb0e6e40530524041625cf58e0dcfd04d5d358ca6025cf | 04a20af3fafa06d4b33d26d840fcba58686add7b |

source 中 **33 条**完整文件身份记录全部匹配实际文件，包括 16 件旧依赖的身份；manifest 的 **18 件 covered files**也全部匹配。两处均逐一检查 bytes、LF、CR、SHA256 和标准 Git blob，没有只核对文件名或顶层状态字符串。

无环关系准确：source 绑定作者、审查、checker、形成记录、综合稿和 README；manifest 进一步绑定 source。manifest 排除自身、本票及本票交接的自身哈希，但把这三件保留在明确的 21 项选集中。本票绑定已经冻结的 manifest；[审计交接](batch011-audit-handoff.md)再绑定本票。最终发布收据另记实际发布对象，不能提前反向写入这些冻结文件造成哈希环。

## 3. 三份数学票与作者字节一一对应

三个正式审查和各自 handoff 都已完整读取。下面每个主稿身份同时出现在对应正式审查中；每个正式审查身份又被其 handoff 明确绑定。source 与 manifest 的记录和这些实际字节一致，三票均为 PASS、零项作者必修修正。

| 包 | 作者主稿 SHA256 | 正式数学审查 SHA256 | 唯一非贡献者审者 |
| --- | --- | --- | --- |
| [SI](../work/surface-influence.md) | cfd136a6ccbb2139cb4f11c1e441de726d205e89eef0512a1da185874e17794b | a2f521b92aed8f3e168e70d1bcad0ac498f12e16a5dfc40585353996633954e0 | root |
| [NC](../work/nonlinear-channel.md) | b1900b8670f9261e2fb0ab09d4a1435ea88205d2767199b35debb97e78b136f7 | 7ac1d87e5405676fe96bef4b734ec73a9a04007fe455423eb7dce8c454851091 | thermal_localization011 |
| [TL](../work/thermal-localization.md) | d65acb6b94ba5ec3e138dde1d7c4fdd24e95f03d78154687cbe9ec93c5ca89e0 | 30adb4f35b6e10fa631784392fd4d077bfd331d5c1366a001e074e07fe7ed18f | surface_influence011 |

SI 的实际镜像平均与源差分由 SI 作者形成，root 未提供其证明步骤。root 提供 NC 的棋盘条件方差引理，所以其 NC 组装阅读没有被计成独审。TL 作者在完成自身冻结后才独审 NC；SI 作者未参与 TL 的形成，且 SI 不作为 TL 的前提。这些归属在作者稿、交接、正式审查、形成记录与综合账本中相容。

作者稿中的“待审”头部是冻结时的历史状态，正式 PASS 由后出的审查字节和账本决定；本批没有为了消除这个历史字样而静默改动作者稿。TL 审查自身交叉引用及括号的三个修订组已经在其 handoff 中披露，其最终 531 LF 全文已再次完整读取。

## 4. 综合结论保留了原稿的精确范围

### SI：实际平均、H2 与固定离面源

[综合稿第 1–2 节](../output/batch-011.md)正确保留固定实光滑紧支撑源与平面之间的正距离、原临界自由态、全部小实网格，以及尚未证明的 H2。平方影响是
\[
 E_\pi\sum_z |D_zM_a(f)|^2\le C_f a^{2\Delta-1},
\]
其中 \(D_z\) 是全差，平均使用实际平面分布 \(\pi\)。没有升级为所有确定边界的一致平方和。主界只需已审 BS16 幂包络；平均协方差的精确响应系数另需 BS7–BS8，有限翻转仍只是两侧常数包络。源差分产生额外网格因子，没有假造格点核导数或 ordinary-surface 指数。

### NC：真实平面重采样的慢谱

[综合稿第 3–4 节](../output/batch-011.md)中的半群来自实际 plane marginal，每站点一个速率一条件重采样时钟。它没有被写成 bulk Glauber 动力学、二维最近邻模型或 Euclidean 法向时间。

综合保留了 \(W_a\) 的显式 \(O(a^\gamma)\) 能量预算与 \(N_a\) 的定性能量趋零之间的区别。没有把无速率的 \(\varepsilon_a=\|L_a-Z_a\|_2\to0\) 升级为幂率；\(t_a a^\gamma\to0\) 的记忆结论不附加 \(t_a\varepsilon_a^2\to0\)。奇非线性子空间的 Rayleigh 限制没有被写成一个未经支付的限制生成元或不变子空间结论。

两个校准的范围分开保存。十四点模型是真正的诱导最近邻自由域，但副本断开、宏观高度趋零、极限 covariance 为二维白噪声型，且其热浴能量只知有界。CW 加强有趋零能量和渐近三次检测器，但属于均值场图。两者均缺少原三维临界 Riesz H2 及指定无限态；本批只用它们否定一般推论捷径，没有称其为原题反例。

### TL：先完成无限体积，再保留真实环境

[综合稿第 5–6 节](../output/batch-011.md)准确使用所有跨边界边和任意混合正负外界图样。条件似然为
\[
 \sup_\eta\chi^2(\gamma_{R,\beta_c+\delta}^{\eta}
                 \Vert\gamma_{R,\beta_c}^{\eta})
 \le e^{72\delta^2 S_R}-1,
 \qquad 0\le\delta\sqrt{S_R}\le1/100.
\]
基准 \(S_R\) 是实际临界自由盒的总磁化二阶矩。TL 不采用 H2，DSS 的逐项比较也没有被升级为任意带符号方向的 Loewner 序。

对已形成的无限上侧 Gibbs 态，临界条件核仍按其实际外部环境分布混合。到原临界态的差异继续支付临界 plus 模量。场窗口完整保留
\[
 R_N/N\to\infty,\qquad
 \delta_N\sqrt{S_{R_N}}\to0,\qquad
 (N^3/\Gamma_N)a_{\lfloor R_N/2\rfloor}\to0.
\]
结论适用于所有充分大实数 \(N\)，不推广到参考方差可能为零的小尺度；允许 Gibbs 态不平移不变。强 \(\mathcal S'\)、全部 Schwartz 混合矩和整个变换的比较是窗口下的转移结论。同一固定纯幂规范的双向继承仍要求某侧已有正有限参考方差极限。没有自行产生纯幂、非 Gaussian、OS 或共形性。

IR 给出的 \(\delta R^{5/2}\) 是充分预算；实际 \(a_r\downarrow0\) 没有被赋予未知幂率。全实尺度非空窗口没有被写成无条件 \(N^{-q}\) 宽度，也没有被混同为旧 \(\delta_NN^2\to0\) 自由盒窗口的无限态扩展。

## 5. 执行统计与来源边界

[新 checker](../check/thermal_localization.py)及[完整 JSON](../check/thermal_localization.json)已全文只读。源码 SHA256 为 **335c5ef0b8fbf87affd7a51c1edd1ced98fde65be38999323fb2a8df8fd09925**，与唯一保存执行的 source_sha256 完全一致。记录为 Python **3.12.14**，execution_index **1**，开始 **2026-10-11T22:29:12.460919+00:00**、结束 **2026-10-11T22:29:14.470613+00:00**，PASS。

JSON、source 和 manifest 对 **1 次执行、40146 个 exact assertions** 一致，分类计数相加为同一总数。记录含 21 个场/边插入案例、5 个 ghost 案例，以及同环境混合和观察收缩。多数断言是逐配置正支持与振幅检查；有限有理数校准没有被当成相同数目的普遍定理、临界模拟或无限体积认证。其有理数放宽指数预算与一般解析证明的区别在 TL 独审中明确保留。

SI 与 NC 新数学程序为零；本批旧 checker 重跑和模拟为零。各独审未重跑 TL 程序。本审计自身同样为 **新数学程序 0、旧 checker 重跑 0、模拟 0**；所有脚本只计算文件、身份、树结构或账本计数，没有导入、执行或改写 checker。

来源账本与各实际 handoff 相容：DSS 的已读有限模型、主证明和推论范围按实际读者保留；ADS 只核对列明的定义、主定理与三维最近邻适用性，没有冒称新审全部 33 页随机流证明。TL 审者另读的 DCP-IR 与 ADC 陈述范围有独立读者字段；其 DSS 阅读承接 SI 阶段，没有被重复记录为 TL 新鲜重读。部分 semigroup 读取没有被哈希表变成全文读取，16 件旧依赖的身份核对也不构成祖先重审。

三个同伴 README 的行 1–55 仅作方向定位，采用的新同伴定理数量为零。搜索命中、失败页面、元数据 AttributeError、修复过的输出截断，以及零写入的 patch 格式拒绝均保留其实际性质，没有混入数学失败或成功计数。本审计没有新增外部检索或原文审查，没有读其他 unit 的证明，也没有重新核验 Forum 的历史页面；对这些操作的来源核对限于真实冻结记录之间的一致性。

## 6. 252 叶保留与 21 项选集

manifest 的全部 **252 条**旧叶身份与 intake 的实际完整树条目逐项一致；其紧凑、键排序 UTF-8 JSON 的 SHA256 为：

**2c72dd400af272f0d8c91460aff390012866ddc01ffbec55b6eed4bf0a41d673**。

预审时独立核对全部 252 个旧文件的本地 blob、SHA256 和字节数，均与 intake 一致。最终冻结后重新核对全部 **251 个非选旧叶**，仍全部不变；唯一选中旧叶是 README。其旧身份在 manifest 中完整保存，更新后的新身份见第 2 节。README 的 Batch 010 开始至末尾的整个历史正文，与预审读入的旧版本逐字相同；新增内容和 Current/Previous 标记已独立核读，没有抹去旧结果、失败记录或旧审查更正。

两个非提交旧缓存继续保持原字节，且不属于选集：

| 缓存 | bytes | SHA256 |
| --- | ---: | --- |
| check/__pycache__/time_response.cpython-312.pyc | 22678 | 45b9f65df920ee1f8fba0a0f99f4f1de505c497a8511500e83b351b78fa6992b |
| check/__pycache__/dual_surface.cpython-312.pyc | 12147 | 6d519610bb8e66dbf43429c41cbebf248e0a2ec477925d4f9a09f002cd0243f5 |

source 和 manifest 的选集逐项、按顺序一致，共 21 项，无重复、越界路径或意外旧文件替换：

| 类别 | 选中文件 | 数量 |
| --- | --- | ---: |
| 既有索引更新 | README.md | 1 |
| 综合与账本 | input/source-011.json；output/batch-011.md；output/manifest-011.json | 3 |
| 作者三主稿 | work/surface-influence.md；work/nonlinear-channel.md；work/thermal-localization.md | 3 |
| 作者三交接 | msg/surface-influence.md；msg/nonlinear-channel.md；msg/thermal-localization.md | 3 |
| 三份独立数学审查 | work/review-surface-influence.md；work/review-nonlinear-channel.md；work/review-thermal-localization.md | 3 |
| 三份数学审查交接 | msg/review-surface-influence.md；msg/review-nonlinear-channel.md；msg/review-thermal-localization.md | 3 |
| 形成记录 | msg/batch011-formation.md | 1 |
| 本次独立组装审计 | msg/batch011-review.md；msg/batch011-audit-handoff.md | 2 |
| 新程序及一次回执 | check/thermal_localization.py；check/thermal_localization.json | 2 |

其中 20 项是新增路径，README 是唯一更新路径；与 252 叶基线合并恰得拟发布研究树的 **272 叶**。以后单独增加 publication-011 收据才是 **273 叶**。两个旧缓存不计入这些远端树叶数。写本票前的本地枚举只有这两个待写审计文件尚缺，其余选中文件全部存在；除已知两个缓存外，没有意外新增文件。现存选中文件及非选旧叶均是非可执行普通文件。

## 7. 并发与实际发布的边界

preparation 快照为 **e4236609a078861347aefa98b074bdb254950c81**；root 树 **4c02f13720654721534f96482804d96e4518f314**，research 树 **65da83c209df2fbf853046177858c390ab6a895e**。提供的 preparation 记录与 source 一致，own 树和全部 own 条目保持 intake 身份；其他 unit 的并发变化没有被误列为本批成果。

实际 research 有 **15 个直属项、14 个非目标兄弟项**。根层有 7 个直属项；发布保留比较须以真正选用的最新父提交为准，逐项比较 root 层非 research 条目、research 层非本 unit 条目，以及本 unit 的所有非选叶。不能用 intake 到最终根树的直接相等来抹掉并发推进。

source 的发布协议要求新鲜实际父提交、完整树、选中文本完整回读，以及 expected_sha 的非强制 ref 更新，范围与授权相符。本票只核查准备资料和协议，**没有执行或认证尚未发生的 Git 发布、CAS 成功、最终父提交或 Forum 发帖**。这些实际结果只能在后出的 publication-011 收据中记录。本审计未调用 Git 或 Forum，写入范围仅为两件指定审计文件。

## 8. 本审计真实阅读范围与最终处置

本审计完整阅读：当前指南及三入口；三份新主稿和三份作者交接；三份正式数学审查和三份审查交接；TL 新代码与完整 JSON；冻结批次综合稿、形成记录及 source-011 全文。初始合并交接输出截断后，SI、NC 交接已分别全文补读；SI 主稿合并输出的缺口另读 LF258–322 补全。NC 正式冻结票与交接已完整再读；TL 审查的最终修订字节也已完整再读。

manifest-011 全字节读取并完整解析，全部语义字段展现核读，252 条基线身份逐项程序核对。README 全字节读入，最终新增段及衔接 LF1–26 完整核读，旧历史正文按原始字符串逐字比较。另只读旧 source-010、manifest-010 的结构字段与部分示例，用来理解既有无环记账约定；没有因这一元数据读取而审查任何旧数学结论。组装脚本仅定位读取 baseline digest 的序列化定义，未运行它。

本票确认：三份新数学 PASS 绑定正确，综合结论没有超出其前提，执行与来源边界真实，252 叶基线及 251 非选旧叶得到保留，21 项授权集合完整且无环。预审唯一提出的 README 歧义已经修正，当前没有剩余组装必修项。

**最终 PASS 限于上述冻结组装。** 原问题仍需 H2 与固定纯幂/全实网格极限、原 connected 非 Gaussian 下界、完整 OS/聚类及 Möbius/SCT 等尚未支付的证据。本批可作为保留全部限制的自然研究批次交给 root 进入实际发布核对。
