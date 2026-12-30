# Ising 3.3.5：断连恢复检查点与新的弱观测窗口

**原始“三维临界 Ising 模型的非高斯共形标度极限”目标仍未解决。** 本目录保存执行器断连时能够核验的研究材料、完整的新证明稿和真实交接记录，unit 仍是 Ising 3.3.5。

本检查点的只读基准是 main 的提交 **69b8293d480c7e244e7192c78c9b6473f58db18f**（2026-10-09 15:18:19 UTC 核对）。本 unit 的完整 **591 项（585 个文件、6 个目录）**仍逐项等于第 37 批的树 **43efe4bf946a04bc3f73f2153750742d778fba7f**。其他 unit 按各自假设、证明和来源评价。本次恢复工作仅写本目录，后续接收只新增专用路径并更新本目录 README；这个恢复分支的创建和追加都不更新 main。

第一份恢复材料已实际保存为[提交 04502b25ef52cc73e015dde87e87b1d38c8837f6](https://github.com/TheorySwampland/ising-model/commit/04502b25ef52cc73e015dde87e87b1d38c8837f6)，其 32 件文件均已逐件取回核对；[实际发布回执](receipts/04502b2-primary-checkpoint-readback.json)记录原 585 件保留、完整树比对和逐字节回读的范围。[后续接收记录](continuation-source.json)保存两项最终审稿、root intake、八阶作者说明和发布前的最新只读并发观察。初始 recovery-source.json 及全部冻结原文保留形成时的状态，不因后续完成而回写。

## 1. 本次可辨认的数学推进

第 54 项的完整 v3 证明稿为 [fifth-energy window v3](drafts/batch54-fifth-energy-window.unfrozen.md)，共 463 行；[来源记录](drafts/batch54-fifth-energy-window.source.unfrozen.json)共 270 行。两份原文已经按固定 Git blob 完成三名作者的全文回读，并由[外部冻结记录](drafts/batch54-author-freeze-v3.json)固定。文件名中的 unfrozen 和来源中的 pending 是形成时的历史文字；后来的回读、冻结和审稿状态在外部记录追加，不改写这两份原文。现已完成[一次完整非作者审查](reviews/batch54-independent-review.md)和[root 接收](intakes/batch54-root-review-intake.json)，覆盖 FW1–FW36、完整来源与冻结文件；[审查来源](reviews/batch54-independent-review-source.json)逐项保留新读、旧读复用和离线边界。该接收尚不构成 main 上的自然批次采纳。

在原有限模型、同一完整非负源立方体 \(0\le b\le w\)、原观测率及原方差 \(V\) 下，设
\[
T_0=\|\kappa_{4,0}(X_w,s^{\otimes3})\|_{\mathrm{HS}}^2,\qquad
J=T_0/(6V),\qquad \rho\le\alpha.
\]
新推导先对完整源证明无观察点数损失的 Hilbert 范数界，再利用原零场实际观测分布的奇偶对称性，对 source \(\kappa_7\) 和 \(L(\text{source }\kappa_5)\) 应用 Poincaré 界。导数与生成元的交换项只作用于新增的一个导数槽。两次实际 Itô 分解得到
\[
\mathfrak F_5(t)\le256\alpha^2T_0t+
 \mathcal D\,\rho^7V e^{2\rho t}t^3,
\]
以及
\[
\mathfrak F_4(t)\le e^{\Lambda_{\alpha,\rho}(t)}
\left[T_0(1+128\alpha^2t^2)+
 \frac{\mathcal D}{4}\rho^7V e^{2\rho t}t^4\right].
\]
常数 \(\mathcal D=\frac43A_7^2+\frac83B_5^2+(A_5+B_5)^2\) 及全部递推在主稿给出。这些有限模型界适用于每个有限 \(t\ge0\)；接回原 PM 终端源与响应比较时仍保留 \(0<T<1\)。

经过原有真实自由盒极限、有限观察窗口的下极限与 CV 平方误差恒等式，已完成独立复核的结论为：若 \(T_R\to0\) 且 \(T_R^4/J_3(R)\to0\)，则
\[
\frac{N_R(T_R)}{T_R^3V_RJ_3(R)}\longrightarrow1,\qquad
\frac{E|E[X_R\mid Y(T_R)]-\widetilde X_{R,T_R}|^2}
 {T_R^3V_RJ_3(R)}\longrightarrow0.
\]
这里 \(N_R(T)=E|E[X_R\mid Y(T)]-L_{R,T}|^2\) 是原非线性响应，\(L_{R,T}\) 是原最佳线性预测量，\(\widetilde X_{R,T}\) 是原校准三次估计量。\(J_3(R)\) 是原零场四阶张量能量的归一量；此处没有证明它具有尺度一致的正下界。

原 RV 已证明的真实 Ising bubble 界给出充分条件
\[
T_R^4\mathscr A_R\to0,\qquad
\mathscr A_R=\lambda_R^2/\mathcal B_R^2,
\]
以及显式充分窗口
\[
\frac{T_R^4R^3}{\log(2+R)}\to0.
\]
完整证明保留 \(T^2/J\)、\(T^3/J\) 两个中间界，并说明它们与最终 \(T^4/J\) 界的关系。这里只使用既有已核来源和新的手工推导，没有数值、符号计算、枚举、模拟或形式 Taylor 求和。

## 2. 各材料的实际状态

| 材料 | 可用内容与状态 |
| --- | --- |
| 第 37 批 | 已在 main 发布，提交 1c3a6cbe255be6c3823fcbd6295b958ee398ffc3；本次没有重跑其成功脚本。 |
| 第 38 批 | [261 行报告原稿](exact/batch38-report-draft.md)、[作者冻结](exact/batch38-report-author-freeze.json)、导航方案和初始并发快照均恢复为精确原字节；尚未 canonical assembly 或发布。 |
| SE50 | [root intake](exact/batch50-root-review-intake.json)精确恢复；main/source/freeze/review/review-source 五件目前尚未逐字恢复。既有完整审稿历史保留。 |
| BU51 | [author source](exact/batch51-binary-gaussian-relative-remainder.source.json)与[root intake](exact/batch51-root-review-intake.json)精确恢复；main/freeze/review/review-source 四件目前尚未逐字恢复。 |
| TF52 | main/source/freeze/review/review-source/root intake 六件均精确恢复，包括[完整主稿](exact/batch52-triple-cumulant-flow-payment.checkpoint.md)和[已完成审稿](exact/batch52-independent-review.md)。 |
| FF53 | [main](exact/batch53-fourth-frame-source-envelope.checkpoint.md)、[source](exact/batch53-fourth-frame-source-envelope.source.json)、[freeze](exact/batch53-fourth-frame-source-envelope.freeze.json)均精确恢复；[新完整非作者审稿](reviews/batch53-independent-review.md)已正式交接 PASS，[新审稿来源](reviews/batch53-independent-review-source.json)保留实际读取与离线限制，[root 最终 intake](intakes/batch53-root-review-intake.json)已完成，计一张完整非作者 FF 数学票；根作者侧核验不另计票。 |
| 第 38 批报告审稿 | [完整恢复草稿](drafts/batch38-phase1-review.recovery-draft.md)保存已经完成的数学/身份评估，其准备结论为 PASS；[恢复来源](drafts/batch38-phase1-review.source.recovery-draft.json)保存 190 条绑定与 71 项成功检查。两者明确不是原挂起文件的字节，也不完成正式 Phase1/Phase2 发布门槛。 |
| 第 54 项 | 最终 v3 完整非作者 PASS 与 root intake 均已完成，计一张 FW 数学票。v1/v2 原文继续独立保存在 drafts/history；FF53、54 均不进入自然第 38 批。 |
| 八阶作者说明 | [eighth-cumulant-boundary](notes/eighth-cumulant-boundary.author-note.md)保存重复对角相对界与完整张量分解的三项未付费用；三名作者侧成员完成各自所述检查，0 独立票，不新增自然批次。 |

精确恢复区现有 **17 份**文件，其 Git blob 均匹配各自既有冻结身份。完整映射、预期 SHA256、字节与行数，以及明确未恢复的输入，见 [recovery-source.json](recovery-source.json)。

## 3. 执行故障、恢复边界与并发事实

执行器的只读调用在创建进程前返回 409 Conflict / environment_offline / Environment is not connected。再次只读探测同样失败。此前对新的 batch38-finalize-readback.py 的一次 AddFile 最终返回 Failed to write file；本地是否有部分内容仍未观测。没有据此重试不确定写入或宣称 canonical 文件已经创建。

旧会话 6ac5f2af-2108-83ea-b33f-58982f276baf 的后台是否完全停止、其未发布内容是否恢复，仍为 **UNKNOWN**。完整 own-tree 相等是带时间的观察；本次通过唯一的新恢复分支与新增路径避免覆盖现有 unit。它不是旧后台的停止证明。

[当前只读快照](read-only-remote-snapshot.json)保留基准 ref/commit/root/research/完整 own-tree 和实际环境故障。第 38 批的初始快照则按原始字节独立保存在 exact 中，不回写早期观察。

有一份第 37 批 manifest 的已解析缓存可重新序列化，字节数和行数相同，但 Git blob **不匹配原件**。它只保存在 [reconstructed 目录](reconstructed/batch37-publication-manifest.parsed-snapshot.json)，明确不是原始字节；核实范围仅包括其完整 591 项 own-tree 与当前只读树相等。另一次 BU 审稿来源的序列化候选也未匹配，因此未列入 exact。未恢复不等于已经确认文件被删除。

精确原稿保留原本的相对链接和 scratch 路径作为来源事实。在这个恢复目录阅读时，请用 inventory 中的 original_path → path 映射寻找副本；不可为修正链接而改变冻结原文。

## 4. 恢复执行环境后如何接续

1. 先只读核对新的远端 main、完整 own-tree 和当前可观测活动。保持 Ising 3.3.5 与本来的研究目录；其他 unit、仓库根说明和人类 STATUS 保持原有所有权。
2. 检查本地原文件是否仍在并核验身份；把本目录的 exact 材料按明确映射恢复到新的隔离工作区时，逐件检查字节、LF/CR 与内容哈希。未恢复的九份数学原件、第 37 批实际 receipt 和原 manifest 继续单列，不凭记忆制造“同一原件”。
3. 第 38 批仍使用 SE50/BU51/TF52 的既定六份数学副本、原报告和五份导航方案。报告只允许冻结记录列明的两处状态整行替换；保留全部旧非导航文件。先完成正式 Phase1 新交付与 root intake，再做实际组装、完整 source、Phase2、最终 audit、最新父提交与非强制 expected-parent 更新及全量回读。
4. 已成功的第 37 批脚本不重跑。第 38 批 assembly/source/prepare 等辅助脚本在断连前仅创建，尚未执行；有的还没有完成代码全文回读。最终 readback 辅助文件的创建失败。根据实际文件状态决定下一步，不把工具等待结束当作写入成功或取消证明。
5. FF53 和第 54 项的最终完整非作者交接与 root intake 已完成。后续按自然研究批次采纳时，仍需完整的来源组装和发布回读；本恢复分支不自动并入第 38 批预定的 canonical 15 路径改动，也不应整分支合并来替代逐路径组装。

## 5. 仍须解决的数学问题

对于任何固定正 \(T\)，新版上界中还有不与 \(J_3(R)\) 成比例的加性项 \(\mathcal D e^{2T}T^4/56\)。当 \(J_3(R)\) 可能趋零时，这项没有给出固定正强度的相对控制。有限多个高阶初值界也不自动补上这个缺口。

已保存的[八阶作者说明](notes/eighth-cumulant-boundary.author-note.md)手工给出了重复观察指标对角部分的相对界，但尚未完成独立审查。这个张量只有六个自由观察指标，不等于完整八阶源张量的七个自由观察指标。原根分解进一步把未付费用写成六阶删除差的 Gram 商、第四阶删除差的高一级 Gram 矩和删除协方差的二次 Gram 矩；它们在每个有限模型都有限，缺口是尺度一致的原归一化控制，不能据此称为发散或不可能。有限阶改进后若仍留下加性 \(CVT^m\)，除以 \(6VJ\) 仍有 \(T^m/J\)。固定正时间需要相对传播闭合，或具备增长控制与独立收敛证明的全阶方法。

原问题还要求全实数网格的完整标度极限、全部 Schwartz 联合矩、OS 条件、非高斯性、离对角光滑相关函数、规定的二点幂律，以及包括特殊共形变换的完整 Möbius 协变。当前工作没有把这些要求降级，也没有宣告该合取已解决。原题见 [input/problem.md](../../input/problem.md)。
