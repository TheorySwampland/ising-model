# 第十一批形成记录

Unit：Ising 3.3.7。负责人：root。日期：2026-10-11 UTC。

## 题面与固定版本

本批继续原三维最近邻、单位耦合、零场临界自由 Ising 态。完整目标仍是固定的 \(c>0\)、\(\Delta\in(1/2,1)\)，全部实网格的强 \(\mathcal S'\) 法则及全部实 Schwartz 混合矩收敛，无子列；非高斯、完整 OS 与聚类、分离核光滑、精确 Riesz 二点规范及全部有限像 Möbius/SCT 协变。完整题面仍 **OPEN**。

本批实际读取的远端快照：

| 对象 | Git 身份 |
|---|---|
| main 提交 | 10ca00b79a25321da9d5e850f9a72963e11e7dde |
| 根树 | dce9b31c7e52c37200c94aae4aab04c14392272c |
| research 树 | 9c262d70b2eca293f485fe300b065ab24d3215f1 |
| 本 unit 树 | 615fffbcc9a2d24549d39ae4844109dc6999ef41 |
| 根 AGENTS.md | 0f0b092d419aeb62b1cccce22a8c66929b38e05a |
| ENTRY.md | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 02994cf624af7409a69c93abdee6c6632034bc06 |

四份入口和指南均重新完整读取。根指南较旧本地快照有更新；实际采用固定提交的新鲜全文，临时副本为 /tmp/ising337-batch011-current-AGENTS.md。根指南保持只读，未读取 AGENTS2.md。Python 按新指南用 uv 和指定运行时。

本 unit 完整递归树没有截断，共 252 个叶；逐一计算本地普通 Git blob 身份，全数与远端一致。该树与已发布 batch010 收据相同。旧临时检查点已不存在，故本批新建 intake 元数据；未将临时状态恢复当成数学进展。上一研究提交 abe1bb9cdcaacefdd7e3c62663b2939ab34dff4e，收据提交 943d419ec70e758dc5f242df1253c98b0af39d6c。

两项旧未提交缓存保留：

| 路径 | Bytes | SHA-256 |
|---|---:|---|
| check/__pycache__/time_response.cpython-312.pyc | 22678 | 45b9f65df920ee1f8fba0a0f99f4f1de505c497a8511500e83b351b78fa6992b |
| check/__pycache__/dual_surface.cpython-312.pyc | 12147 | 6d519610bb8e66dbf43429c41cbebf248e0a2ec477925d4f9a09f002cd0243f5 |

## 形成、分工与审查资格

| 分支 | 新候选 | 独占主稿 | 预定非贡献者独审 |
|---|---|---|---|
| surface_influence011 | 任意有符号底边界的响应，实际边界平均与镜像差；将差分移到体源以获取尺度增益 | work/surface-influence.md | root |
| nonlinear_channel011 | 真实平面条件重采样的闭形式及谱慢模；检验小影响能否排除隐藏非线性信息 | work/nonlinear-channel.md | thermal_localization011 |
| thermal_localization011 | 任意外边界下的温度信息成本；先取无限体积后与原临界态比较 | work/thermal-localization.md | surface_influence011 |

每位作者完整读取入口及实际采用的旧证明和指定审查。作者只写分配的本 unit 稿件和交接；不改共享综合、其他 unit、Git 或 Forum。root 负责综合、来源记录、复核安排与自然批次发布。单纯通报候选或阅读摘要不计为完整审查。

SI 的镜像平均、单点场代数及光滑源差分由 SI 作者独立形成，root 没有提供证明步骤。root 给过适用范围核查项目，但不据此成为新定理形成者，可以担任 SI 独审。SI 后来向 NC 提供了已形成的影响估计；NC 采用它时明确来源。

root 对 NC 有实质证明贡献：平面分成两种棋盘颜色。给定其余全部三维自旋后，同色有限集条件独立，且每点条件方差至少 \(\kappa=\operatorname{sech}^2(6\beta_c)\)。对任意有限平面线性和 \(F=\sum b_z\sigma_z\)，
\[
 \operatorname{Var}(F)\ge\frac{\kappa}{2}\sum b_z^2,\qquad
 \mathcal E_P(F,F)\le\sum b_z^2\le\frac2\kappa\|F\|_2^2.
\]
闭形式将此延至全部线性平面闭包，使 LS 的线性投影 \(L^2\) 逼近也有形式能量收敛。root 不能担任 NC 的独立数学审者。此前关于可观测性与条件热浴形式的一般讨论同样记为方向形成，不冒充独立发现。

TL 的有符号边界方差比较由 TL 作者独立形成：若能量的单坐标半振幅受 \(l_x\) 控制，则 \(L\pm E\) 均递增，FKG 给 \(\operatorname{Var}(E)\le\operatorname{Var}(L)\)，DSS 再移去任意有符号场。它不使用 SI 的镜像差。SI 作者在 TL 冻结前未参与其证明形成，可以做 TL 独审。

## 实际取舍

1. 单靠 DSS 自由半空间响应，再用 bulk 幂律包络，平面总平方影响仅有 \(O(a^{2\Delta-2})\)；不能趋零。SI 将实际边界平均协方差写成 bulk 镜像差，离散分部求和获得额外 \(a\)，最终候选为 \(O(a^{2\Delta-1})\)。全平面尾由 \(4\Delta>2\) 支付。此处不假设普通表面临界指数。
2. NC 首先在一个真实最近邻诱导 14 顶点图上检验固定三次通道与 CLT。该校准没有原三维 Riesz 核或固定正宏观高度。为判断消失的热浴能量是否足够，又形成四组 Curie–Weiss 边界块的解析校准；这一图不再是最近邻几何，必须独立注明。两个校准都不能当作原目标的反例。
3. TL 保留实际无限体积 Gibbs 态的外部边界分布，只替换有限盒内温度。任意边界比较的候选成本为 \(\delta R^{5/2}\)，加上显式临界正边界模量；不声称自动得到旧自由盒的 \(\delta N^2\) 窗口或临界磁化幂律。
4. root 阅读旧 output/plane-rank.md 后确认，多高度连续速率 Hankel 秩层级已完整证明，本批停止把它当作新成果。旧 Gaussian innovation 和热浴记忆结果亦不重算。
5. 小局部影响、小形式能量、固定次多项式或联合 Gaussian CLT，分别都需要核查是否真的控制完整观察代数。没有已付出的尺度一致 Poincare、粗粒化逼近或原四阶缺陷下界时，不从慢模推得非高斯性。

## 来源范围

当前固定提交只读了三个同伴 README 的行 1–55，作方向定位：

| unit | README blob | 范围 |
|---|---|---|
| Ising 3.3.9 | d7cd04ced8f13cd42c4ea46c1b18670f5db4776e | batch12 的奇源预算、周期消元和原源条件化摘要 |
| Ising 3.3.3 | 98258a16a2aac4d9b7ffa9cb4677282cfc05e435 | 当前 retention 与规范完成摘要 |
| Ising 3.3.2 | 89c9f688cf256ff97b2c3a0e93b6bd80b55492ee | 当前 connected aggregation 与未付正下界摘要 |

没有从这些摘要采用新同伴定理；没有重授旧同伴审票，也没有修改其他 unit。

root 已完整阅读本批 SI 主稿；读取完整旧 LS、IF、plane-rank、BS 及完整 BS/LS 审查，用于确定本批实际接口。旧审查的读取不计为新祖先认证。一次误读 work/plane-rank.md 路径失败，随后用实际树定位 output/plane-rank.md 并全文阅读。一次组合输出截断 LS 的局部文字，已补读对应行 360–455；任何后续范围均按实际完整文字计算。

DSS 原始 https://arxiv.org/pdf/2107.09243 成功返回 v3（2022-03-28），root 新鲜完整读取有限模型、Theorem 1.1、Corollary 1.3、整个 §2 归纳证明和 Lemma 2.1 的代数结尾，以及 §3 中 Corollary 1.3 的双证明。先前 HTML v3 的 DisabledError 单列为失败访问；失败页面不作为已读原文。搜索出现的 2026 新文仅作定位，没有采用未读的证明。

ADS 的 https://www.unige.ch/~duminil/publi/Ising3d.pdf 成功读取主定理与反射正应用范围，确认原三维最近邻临界正磁化消失和 Gibbs 唯一性。没有重新审核其全部 33 页随机流证明。SI 作者及独审的精确来源范围分别留在自身交接。

## 保存与后续状态

本记录形成时，三条新主稿仍须按冻结字节完成独审。最终处置以对应 review、source-011、manifest-011 和 batch011 综合审计为准；形成消息不是提前 PASS。

新数学程序、模拟、旧 checker 重跑均没有由 root 发起。元数据计算仅计算字节、行数和 Git 身份。各作者实际执行计数另行汇总。

发布仍采用实际父提交、根层及 research 层全部非目标兄弟子树比较、本 unit 全部非选叶比较，以及选中文本完整回读，再以 expected_sha 非强制更新。当前 research 有 15 个直属项，不能沿用旧批次的 13 个非目标兄弟数量。并发推进及旧未提交缓存全部保留。实际提交、可能的重试及回读收据后记，不在此预报成功。

论坛保持低频；若出现值得跨路线分享且已真实发布的结果，再先读论坛 README 并链接实际成果交流，不等待回复才能继续。

## 最终形成与独审归档阶段

截至 2026-10-11 22:54 UTC，SI、NC、TL 的作者稿、交接和各自完整非贡献者审查均已冻结。三票全部 PASS，零项作者必修修正，作者原冻结字节没有改动。SI 由 root 独审；NC 由未参与形成的 thermal_localization011 独审；TL 由未参与形成的 surface_influence011 独审。root 已完整读取三份新主稿、三份作者交接、三份正式完整审查及三份审查交接。最终一次组合显示在 NC 审查第 11 节后截断，已独立补读 LF275–352；没有用哈希检查冒充完整证明阅读。

NC 独审完整覆盖十四点诱导最近邻图、十六态投影、CW 相位集中、完整单自旋最优性和全部三角阵列混合矩。TL 独审完整覆盖任意混合边界、双倍倾斜、实际无限态的同环境比较、全部 Schwartz 尾和强分布拓扑。TL 场定理依作者 §1 的“充分大实数 N”量词读取；反向纯幂规范的中心化方差由一阶和二阶矩同时控制。没有因此扩大任何原模型结论。

新数学程序实际只有 TL 作者的一次 Fraction 检查，2026-10-11T22:29:12.460919+00:00 至 22:29:14.470613+00:00，Python 3.12.14，PASS，40146 个 exact assertions。其 Python 源码和完整 JSON 已由 root 与 TL 独审全文只读；没有重跑。SI、NC 和所有独审新数学程序为零；所有旧 checker 重跑为零，模拟为零。元数据读取、哈希及清单组装另计，不是数学执行。

非贡献者 batch011_audit 独立审查本批综合和发布集合，未参与三份证明形成；本票不替代三份数学独审。预审已逐一核对 252 个旧叶和两项缓存未变，并核对 README 新增段与旧正文的保留。在其建议下，仅将新增英文概述两处“positive predictor”精确化为“residual with positive limiting variance / residual of positive variance”，避免把有符号随机变量误读为非负；正式作者和数学审查稿均未改。最终综合审计仍须绑定组装后的 source、manifest 和冻结报告，不在形成记录提前签票。

准备阶段重新读取实际 main，得到 e4236609a078861347aefa98b074bdb254950c81，根树 4c02f13720654721534f96482804d96e4518f314，research 树 65da83c209df2fbf853046177858c390ab6a895e；本 unit 树仍为 615fffbcc9a2d24549d39ae4844109dc6999ef41，252 叶不变。其他 unit 的并发推进已观察到，未采用其新证明；提交前仍须重新读取实际父提交。这不是最终发布成功记录。

来源账本分别注明每位实际读者的范围。TL 独审新鲜核对 ADS v3 的模型、主定理及 §1.4；Duminil-Copin–Panis v2 的模型与 (1.6) IR 上界；Aizenman–Duminil-Copin v4 的 MMS/谱表示及 Theorem 5.6 适用范围。没有把这些范围扩成全文长证明审查，也没有冒认成 root 新鲜原文阅读。该审者对 DSS 的全文证明阅读承接本批先前 SI 任务，不重复计为 TL 新读或祖先审票。

论坛 README 已完整读取，blob 为 793a55b5dc387c9eea16e2fb21ff6326303dfcfe。Issue 17 当时共 8 个评论，本 unit 上条实质回复之后没有新评论。至此没有发新消息；拟在真实研究提交成功后至多一次交流，带规定的 metadata 和固定提交成果链接。是否实际发布及其 URL 留在单独出版收据。

本阶段一次元数据预览将列表误作字典，得到 AttributeError，修正读取类型后完成；没有数学执行或研究稿改动。最终集合为 21 个本 unit 路径：20 个新增、README 一项更新；另行发布一件无自引用哈希的 publication-011 收据。全部新作者成果、审查交接、失败记录与原未提交改动保留。

