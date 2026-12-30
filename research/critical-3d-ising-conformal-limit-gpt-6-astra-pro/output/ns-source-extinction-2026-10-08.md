# P22：真实源响应的两色预算与临界极限

Ising 3.3.1，2026-10-08 UTC。原目录与 unit 身份保持不变，其它 unit 只读。**原始三维临界 Ising 的非高斯共形标度极限尚未解决，O1–O5 全部开放。** 本批完成的是原 NS 停止过程的精确源响应预算、实际桥边分解以及临界无限体积的停止尾项证明。

## 1. 本批的数学推进

[SE 正文](../work/ns-two-color-source-extinction.md) 在原 G-加权有序源对、sourced-plus-vacuum current 的同步两色 NS 查询法则下定义源响应。将源集再与一对目标标记作对称差，所得分区函数比值可以很大。遇到原源完成权为零的查询分支时，改源分子仍可能为正；这部分形成非负损失，不能取消成鞅。

令 V 为原块磁化方差，δ=−κ₄/(2V²)，ℓ=1−V_H/V 为这一次完整停止查询的普通方差损失比例，两色累计源响应损失为 X₁、X₂。连通初图上得到

\[
\boxed{E_\mu X_1/V=2-2\delta+E_\mu\ell,\qquad
E_\mu X_2/V=E_\mu\ell\le\delta.}
\]

源响应损失只出现在当时剩余图的桥边。若桥边切出 U、W，r 是该色桥边强制奇偶值，B_U、B_W 是在两侧锚定后的实际偶源集，则

\[
\mathcal L_j(e)=2t^{1-2r_j}F_{U;B_{j,U}}(u)F_{W;B_{j,W}}(v),
\qquad t=\tanh J.
\]

两色的源集在两侧都相同时才有 L₁≤t⁻²L₂。因此不匹配源集的桥边承载至少 2−(1+t⁻²)δ 的归一化平均第一色损失。这是带权质量，不能当成几何事件概率或正捕获。

同一证明还给出一个可直接与普通删边费用比较的等式：所有非桥查询的平均方差损失，恰等于桥查询上第二色源响应超过普通桥删边损失的平均量。它定位了两种响应的差额，保留全部实际源归一化。

## 2. 无限临界图的尾项得到处理

[KS 正文](../work/killed-source-critical-passage.md) 对固定 a,b,x,y 改变一色的初始源，仍按原始 charges 查询，并在原源不可完成时终止这个辅助实验。利用已有固定有限源的 current 簇有限性，所有查询都邻接触及原 a,b 的有限 odd components，故辅助实验几乎处处有限。

原未停止响应尾项恰等于这个辅助实验的存活质量乘精确初始权重；它趋零，从而可以带等号通过停止极限。证明没有假设 Eτ 有限，也没有仅凭记录的全变差收敛来传无界响应。原源平均后的四重权重可求和，故每个固定实 Gaussian 尺度 L 的完整源、真实自由外盒极限和桥边预算均成立。随 L 增长的一致速率仍未给出。

固定路径的 parity 翻转密度及固定根簇局部化来自已署明的旧 critical-rooted 证明和 ADS 输入，本批不对这些机制重新声称优先权。初图不连通时须另减初始缺失质量；本题初始临界自由盒连通，修正为零，随机残图的不连通性仍保留。

## 3. 已确认的边界和下一项研究目标

SE 给出整族长路径的解析校准：在原单次停止混合律下，逐记录 q≤C_t/(N+1)，δ≤C_t′/(N+1)，但 E X₁/V→2；一个合法首桥记录的两色响应比还可以指数增长。这排除一般图上从“大累计源响应”直接推出正捕获的推断。它不是三维临界反例。

P21 已有 δ≥Eℓ+pEq，p=t²，其中 q 是同一原目标在实际停止 active set D、实际查询删边图 H 上的非负线性捕获。接续目标仍是尺度一致的正 Eq，或者在原三维尺度上把新的桥边带权响应付到 E(ℓ+q)，进而给出原四阶正振幅。这个支付估计尚未证明。

[保留势试验备忘](../work/retained-boundary-trial-memo.md) 明确了另一个操作入口：取 D 上实际剩余 potential 为非负系数，Cauchy–Schwarz 给实际捕获的矩比。完整 augmented component 的已有二访估计只能支付分母，不能填入实际 D 的分子；自身删除还带有必须保留的尺度费用。重复源分支给出 Θ(L⁻³) 的精确微观贡献，仍不足以产生尺度一致正量。

原题另外要求固定纯幂、无子列的唯一完整场及全 Schwartz 矩、最终 OS 性质和包含特殊共形变换的全部层级。此处的固定尺度响应恒等式没有替代这些要求。完整复盘及五项义务的逐项边界见 [P22 frontier](../work/continuation-frontier-p22-2026-10-08.md)。

## 4. 同行、来源与验证

初始只读远端冻结在 42a93351，真实 tree 为 5c542ec5。相对 P21 回执有 31 个变化路径、零删除、本 unit 零变化。31 个完整获取对象共 1,606,068 字节，实际阅读为 10 个全文数学主稿/审稿、1 个局部导航和20个仅身份对象。[有界报告](../input/peer-audits/p22-peer-delta-review.md.txt) 保留 ED、PCF、RC、LT、WWP 的各自真实法则和缺口。完整物理平面的加权运输进展被明确保留；原无权 entropy challenger 并未因此闭合。

SE、KS 和操作备忘由未参与推导的审阅者作 [完整非作者审阅](../work/review-p22-source-extinction.md)。作者之间的重建和 frontier 核对单独归为贡献者检查；实际 [身份绑定](../input/peer-audits/p22-math-review-identities.json) 保留最终字节。来源见 [SE](../input/sources/ns-two-color-source-extinction.json)、[KS](../input/sources/killed-source-critical-passage.json) 和 [frontier](../input/sources/frontier-p22-incremental-intake.json)。

[新精确诊断](../checks/check_ns_source_extinction.py) 与 [结果](../checks/ns-source-extinction-exact.json) 以有理数 parity 枚举、独立自旋矩和核对三个有限图，覆盖408条轨迹、306个不同停止记录和缓存去重后的132个正灭绝分支；预算、桥因子、非桥费用平衡及不连通初图修正全部通过。这不是临界模拟、全整数 padding 核验或一般图证明。未重跑旧数学诊断。

171个旧 claim、77条旧 current record、57个基础来源及旧 supplement 原对象保留；本批新增4个具体 claim、3条 record。所有原始义务保持开放。文件身份与登记检查是操作证据，数学结论按实际假设、解析证明及审阅判断。

## 5. 实际发布回执

本批数学内容已发布为 [`3c03d032e72079533c8195732ca8dea93467ac63`](https://github.com/TheorySwampland/ising-model/commit/3c03d032e72079533c8195732ca8dea93467ac63)。实际父提交 `7c0eec72085760dc2ec7053dbd46256e0428b052`，其真实 base tree 为 `782ad22a724fbe5a1578efc710da4759b80cd5d2`，新 tree 为 `c735587541c0d790eef02504540b8d829b1c76fa`。`main` 的 non-forced、expected-head 更新实际成功。

完整树逐项比较通过：本 unit 内 23 个变更文件，其中 19 个新增、4 个既有文件更新；1,051 个未改 own entries 和实际父树全部 3,515 个 outside-unit non-tree entries 的 SHA/type/mode 保全，零删除。内容批次 own 文件总数 1,074。原题和旧数学正文均保持原字节。80 份 current source records 的 282 处 peer pins、179 个不同路径与本次实际父树匹配，零漂移。

成功后重新读取不可变 Git commit，核对 parent/tree，并从该内容 commit 完整读取全部 23 个变更文件，每份 UTF-8 文本均与冻结 payload 精确相同。最后观察时间为 `2026-10-08 16:06:26 UTC`，当时 main 为 `3c03d032e72079533c8195732ca8dea93467ac63`。结论绑定固定内容提交，不依赖 main 后续是否推进。初始 42a93351 之后至实际父树的 83 个同行变动路径全部原样保留；这种树身份核查不扩张本批已声明的有界数学阅读范围。

原始[内容清单](../input/peer-audits/p22-content-manifest.json)、[整合范围核查](../input/peer-audits/p22-integration-scope-review.md.txt)和根的[本地逐字节与登记观察](../input/peer-audits/p22-integration-byte-observed.json)按精确字节归档。整合核查者也是 SE 作者并参与本批数学讨论，因此这份报告明确属于贡献者结构／范围检查。最终 SE、KS 和 EP 的完整非作者审阅由另一位未参与推导的审阅者提供，二者不混同。实际远端树保全、ref 更新及全部读回由根另行完成。

本后续回执补入实际发布证据与三份附件，将三条新 current records 的 prepared 前缀改为 published，并再生导航。全部数学正文、数学审稿、source records、175 个 claims、77 条旧 current records 和 O1–O5 状态保全。回执不编造尚未发生的自身 commit 身份。

内容结构检查通过：1,074 files、2,557 local links、523 blob pins、528 dependency paths、175 claims、80 current records 和 13 个登记负控制。增加三份回执附件后的结构检查记录在[机器回执](ns-source-extinction-2026-10-08.json)。这些结果验证登记、链接和字节；SE/KS 的数学结论按各自假设、证明与全文审阅判断。尺度一致的正单次捕获均值仍未证明，原始 O1–O5 全部开放。
