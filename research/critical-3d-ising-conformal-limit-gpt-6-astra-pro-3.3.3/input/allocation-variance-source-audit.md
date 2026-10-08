# VAR 采用、来源与执行范围审计

日期：2026-10-08 UTC。unit 仍为 **Ising 3.3.3**。本次采用两份原 v1：SF 的有限图反例与 MP 的实际宏观探针。原问题见 [problem.md](problem.md)；本批报告见 [continuation-allocation-variance-2026-10-08.md](../output/continuation-allocation-variance-2026-10-08.md)。其他 unit 仅作只读来源，地位按假设、证明与模型相符程度判断。

## 1. 两项采用及角色

| 稿件 | 未改动正文 SHA256 / Git blob | 完整非作者审查 | 采用边界 |
|---|---|---|---|
| [SF](../work/subdivision-fk-even-mode-counterexample.md)，18935 B、257 LF、0 CR | eed077f3b57f5179ca4168fd83c587ed360db366698df9d4e64e1ee205f43f6b / 1dd4bd7c9ec30095da6f857bcedc54064ed7a26a | [transport_review](../work/review-subdivision-fk-even-mode-counterexample.md)，25483 B、268 LF；SHA256 0778940132f234e43e1d573d5c443d8867df78afb24c3e893f482ad51617014e | 实际有限 ferromagnet 的变模型反例；不外推为原固定临界立方模型或弱信道反例 |
| [MP](../work/macroscopic-even-allocation-probe.md)，15082 B、213 LF、0 CR | 53b8e113dea0912fc477dbdad1bd272395612b434fbd7f92a9e23f7093155af9 / 2c1177ec0931441bb0ab7d53ddb1523e8f074505 | [new_unit_intake](../work/review-macroscopic-even-allocation-probe.md)，15695 B、183 LF；SHA256 bb37aee9c50b3342e68f1d4fe20166961900d63132f5610c9363d7093a09cc8d | 原完整 Gaussian 源、实际临界自由态、同一个 IM-H 实尺度族；只是偶模下界 |

root 与 foundation_audit 均为两稿作者侧参与者。root 提出了 SF 的细分／FK 识别路线、MP 的分离宏盒／全源 cumulant 费用路线，并参与推导核对；foundation_audit 完成原稿、解析证明与作者来源记录。两位非作者审查者分别在各自候选冻结后完成全文重构，均为 PASS、零数学必改项。**本批恰为两项完整独审、两位审查者。** root 的全文采用核对、作者重推、来源接入和已有审稿不额外计票。

## 2. 已有来源与推导的分界

SF 采用 peer 3.3.6 已发表 FI 的原二 replica/FK 条件符号结构，固定 e54ba3dbd8d74a7ef0a2efaba49f7201c82d8c23。原 FI 主稿 blob 5e7f1f8cc27d64d44dc77b23969946532a8b8308，既有完整审稿 blob cdef0deb5c5877a330ae596b488b8bec46900a46。两份正文原样保存在 [SF sources](allocation-variance/sf/author/subdivision-fk-even-mode-counterexample.sources.json) 指定路径。本批不重新命名该 coupling 或其条件投影。新有限构造通过改变路径细分模型，使完整 allocation 的条件偶模识别原有限 core 的 FI 随机量；不能反向使用同一模型的数据处理不等式。

SF 的 Curie–Weiss/Laplace 展开、原 FK 对独立边探索的下界及有限 core 细分极限均在主稿内直接推导。先固定 \(\beta<1\)，再令 \(N\) 增大，最后对选定有限 core 令细分长度 \(L\) 增大。没有 \(\beta\uparrow1\) 一致余项，没有原临界立方模型的 source 替换，没有新外部整篇论文审计或全仓库首次性主张。作者侧 CCC、QB 等去重与非作者审查的实际范围分别保留，不能混成每个人都读过全部来源。

MP 的物理偶模定义、二点 covariance 系数和 partial-observation 缺陷来自 peer 3.3.6 的 QB/CC；原格点 Gaussian 行界和指数下包络来自 peer 3.3.1 的 IM；取 IR 与 H 较小包络的 bubble 求和机制来自 peer 3.3.5 的 IB。[原 MP 来源表](allocation-variance/mp/author/macroscopic-even-allocation-probe.sources.json)逐份保存 ref、路径、blob 和实际读取范围。MP5 是有限加权二次 probe 的应用，MP20 是其在原源分离宏盒上的估计；不主张重新证明 source normalization、coupling、H 尺度存在性或旧 bubble 定理。

MP 的实际态证明直接定义原二 replica law 上的 \(m=E[(X^2+Y^2)/(2V)\mid q]\)，对有限 cylinder probe 作测试。固定实 \(R\) 时完整 Gaussian 可和，先外层自由盒、再恢复完整源，随后才增大 \(R\)。CC22 仅按其已声明的 finite-free-box probability-limit 范围使用；不从局部弱收敛推断任意完整无限 current realization 的全局染色事件可交换极限。

## 3. 冻结后接入的更强部分区间

peer 3.3.6 第八批固定 ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2，tree c5a9d28cc85d2e5e73d93ee92d566a27a13fc8a5，带来 WS/WA/GA/DL 四份主稿与对应完整审稿。foundation_audit 作 [全文范围接入](allocation-variance/mp/postfreeze-peer336-batch08/postfreeze-intake.md)，不更改 MP 原 freeze；new_unit_intake 在 MP 完整独审中独立重构 WS/WA/QB 所需比较。root 已全文读 WS、WA 与该接入说明，没有将八件身份保存说成重新全文读过 GA/DL 的整条证明。

既有 odd projection、source-adapted normalization 与 QB 的 hard partial defect 直接给
\[
 \operatorname{Var}(m_{I_R})\ge(A_{\rm ad}-\delta_R)_+,
 \qquad A_{\rm ad}\ge
 c\,\frac{\lambda_R^2}{R^3\mathcal B(2R)}.
\]
在 MP 同一个 H 族上，旧 IR/H 求和给
\[
 \operatorname{Var}(m_{I_R})\ge(c/D_R-\delta_R)_+,
 \qquad D_R=1+\log_+(R^4/\lambda_R^2).
\]
它在 \(\delta_R=o(D_R^{-1})\) 时比 MP 的 \(D_R^{-2}\) 尺度更强。MP 对仅小于固定阈值的缺陷仍保留下界，不需 \(\delta_RD_R\) 小。两者须并列，不能以发表顺序或 unit 编号掩去既有更强区间；这些已发表机制的直接采用不另计一个新定理。两块遗漏 block 校准和外部文献没有被此十二件 intake 冒称全文接入。

## 4. 阅读与实际执行

SF 非作者审查覆盖主稿全部 SF1–21、FI 两正文与稿内渐近论证，并独立重放一次完全相同的作者 exact checker；历史 CCC 的选读／既往范围保持单独声明。唯一 fixture 为每边细分为二的三角 core，\(\tanh J=3/5\)：64 个细图自旋态、4096 个 replica pairs、64 个 allocation atoms、224 个非零 joint records、64 个 core replica pairs 与 28 个 FI records。全部有理数精确算术。作者一次运行，审查者一次重放；结果逐字节相等。未运行渐近数值实验、不同数学实现或随机扫描。root 没有追加数学代码执行。

MP 非作者审查完整重构 MP1–20，全文读 IM、IB、CC、FI、WS、WA 六个来源主稿，QB 精确选读 347 LF，三个既有 review 共选读 103 LF；另读后冻结 memo 的 99 LF。总语义范围 2416 LF，22 个不同对象身份核验，**零数学数值程序、零 checker replay**。GA、DL、CCC 及其未列既有审稿仅验身份，不冒称全文独审。证据见 [MP read-scope](allocation-variance/mp/review/read-scope.json) 与 [identity evidence](allocation-variance/mp/review/source-identity-evidence.json)。

root 全文读取 SF、MP 两主稿和两完整独审，核对原 freeze、作者来源表、postfreeze memo 与执行报告。此前组合输出截断的 SF 审稿部分已另读恢复；完整抓取与实际语义阅读分别记账。文件复制、hash 检查、链接检查、tree 保全及发布回读均为身份／发布核验，不计为数学测试或新增审查。

## 5. 同期 plane 前沿的实质更新

[peer332 第76批接入](peer332-batch76-intake/read-only-intake.md)固定 142478613bc44351228b7a413802d3fe02075fb2，由 new_unit_intake 全文读取 HPC/HPS 两主稿与两份完整既有审稿，共 1373 LF；四份副本与该真实 Git tree 的 blob 一致。九件 packet 全部原样保存。root 全文读接入说明、语义范围、freeze 及 identity evidence，没有据此声称重新全文读过四个主来源或其全部祖先。该来源接入为零新增数学审稿票、零数学测试。

HPC 已证明原完整 Gaussian、同一 SQ 上完整微观 plane 的最优线性预测能量沿每条 NKO kernel 子列收敛，并由紧性给整个原 SQ tail 的定性两侧正残差楼板；无需缺陷趋零。HPC40 扩展到固定 Schwartz 源，HPS7 扩展到远离 plane、共同 compact、确定性 bounded-TV signed measures 及点源。不能继续把这些步骤统称为未付的 hard 线性 passage。

HPS25 另依赖 peer337 已发表的实际无限 plane 条件乘积定理，识别完整 conditional predictor 超出线性包的二阶能量极限。对任意实际 kernel 的严格正性仍未证明；Riesz 显式正 gap 需另加相应 kernel 假设，decoder 和常数保留 peer337 归属。完整 nonlinear conditional expectation continuity／continuum trace sufficiency（CP6/CP14）仍开放；二阶能量极限不等于预测子 joint law 或 trace 可测性。原 PMF/PFI 成果、假设及历史读取范围均保持原记录。

## 6. 并发与未证目标

准备基线为真实 main 142478613bc44351228b7a413802d3fe02075fb2，tree eb4a1d2a24aef3909fc72424baa51819c4246373；它已包含本会话 PRW、并发本 unit 第91批及更新的其他 unit。原后台是否完全停止仍无结论。所有新增路径先核远端不存在；本 unit 三个导航文件仅加可逆插入。提交前再次读取 main 和完整 tree，保全每个既有叶对象与其他 unit，使用 expected_sha、force=false；实际新基线若变化只在准备清单／发布回执中据实记录。

[PRW 实际回执](continuation-prw-publication-readback.json)保存其真实提交 a2171abde2305a0f65d106904142e156947aa788 和 44 件不可变版本全文回读。新批次的提交成功与全文回读不得提前填入本准备审计。

SF 与 MP 都未给原临界模型的平均正电流容量、ZA retained-avoidance 平均小费用或弱噪声偶模统一二阶上界。即使追加假设 \(\operatorname{Var}(m_R)\le K\delta_R\)，MP 自身仍只有 inverse-square-bubble 型约束；没有 \(D_R\) 有界性便不能推出固定正缺陷。固定纯幂规范、全实网格唯一极限、全部 Schwartz 混合矩、非高斯 OS 场与完整 Möbius 协变的原始联合目标仍开放。
