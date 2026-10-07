# 完整原 mask 三次上界：来源、读取范围与采用记录

日期：2026-10-07 UTC。Unit：Ising 3.3.3。[FC1–FC25](../work/full-mask-cubic-upper-budget.md)及[完整独审](../work/review-full-mask-cubic-upper-budget.md)均已完成。原始目标保持实际临界最近邻模型、固定纯幂全序列场律、严格非 Gaussian 幅度及完整特殊共形要求。

## 本批新增范围

FC 对实际三维 bulk Gaussian 独立 mask 的全部一次／三次系数做 maskwise 最优投影，包含任意依赖完整观测几何的系数。在 N/λ_N≤α≤α₀ 的共同全实尺度范围，对任意非负 ℓ¹ 线性目标证明完整三次增益≤Cα³VarX。

有限最高三次商空间下界 TC、已发表 NK 逐标签四点界、原 Gaussian 势和 bubble 界、实际 χ 增长均保留来源。新的组合完整重证带符号回归包络和精确 Bernoulli 行平方平均，并保留重复指标项；原 CG 好事件的未强制点形式给坏 mask 的 m 系数。没有删去观察点，没有从删除误差推断次数最优值相近，也没有以 Binder 正幅度或 Binder 下界率证明这个上界。

完整341行作者稿、167行非作者审查由 root 全部读取并重算核心；无数学或引文内容修复。作者采纳仅改开头状态与末尾出处段；审查另将 RFC3 一处误转义的 CR 加 m 恢复为 TeX 命令 \rm，并加发布说明，数学未变。独审的实际原源读取范围逐项列于 RFC1。既有 TC/NK 完整审查链保留，未声称重新全文核查全部历史原始论文。

## 两次完整同行 intake

| 归档 | 固定来源与完整新读取 | 使用与限制 |
|---|---|---|
| [41f8 CG／RT intake](full-cubic-sources/41f8/source-audit-memo.md)及[metadata](full-cubic-sources/41f8/metadata.json) | 41f8ddf40f30c53f0d0038459e74b143c112a009；CG392行、其审稿180行、RT318行、其审稿126行全文；BG1–13与TC1–14完整必要证明 | 原 full bulk mask 上一个指定三次方向的增益≈α³B_N²；RT 极稀疏相对常数。exact three-site Schur 已属既有机制；旧TCF不再据此宣称新发现。 |
| [1a3d CM intake](full-cubic-sources/cm/audit-complete-mask-relative-calibration.md)及[metadata](full-cubic-sources/cm/source-metadata.json) | 1a3d3e4fae42f2d101a6b576231a76204ea5b7a9；CM353行及审稿165行全文；CG1–25+34、BG6–11、RT17–27按记录直接核查 | CM25主方差校准无需Binder率；CM26相对增益需既有原Binder率。该上界只约束同一标量方向，不是完整三次上界。 |

root 全读两份219/192行 intake；没有把审稿的通过标签代替正文推导，也没有声称在本批重新全文读完所有 CG/RT/CM 底层来源。两个 intake 各由明确署名 investigator 完成，其原源读取属于各自记录。CM memo 原字节归档；41f8 memo 仅将 I41.5 两处误转义的 CR 控制字符加 m 改回 TeX 命令 \rm，保留原冻结哈希并在清单记录这一格式修复，数学未变。其中“本目录的原文副本”等表述指冻结时的 scratch 环境，固定远端源的精确路径和 blob 在清单及正文中保留。没有复制或改动其他 unit 的研究目录。

FC6–12 已完整重建先前 FR scratch 的必要证明。FR 的旧 retained-mask 上界与旧 TCF 的加权 exact-three 系数探索不作为未发布定理前提。FC 的原完整 mask 范围及保留 α≥N/λ_N 的理由均写明。

## 与原始缺口的关系

对原方差规范 Gaussian 自源，同行 CG/CM 下界和本批完整上界现在给同一实际实验中的

\[
c\alpha^3B_N^2
\le\mathfrak G_{N,\alpha}
\le\mathcal Q_{\le3,N,\alpha}-\mathcal Q_{\le1,N,\alpha}
\le C\alpha^3.
\]

左端保留其 Binder-rate 输入及同行来源。右端不是 Cα³B_N²，也没有由此得到正的极限 B_N。完整 nonlinear posterior、任意小 α 的完整统一三次界、次数尾、固定纯幂场律、F 与 SCT 继续开放。

同时完整核查了 peer3.3.2 [0114906b 条件边界接口](conditional-boundary-intake-0114906b.md)：264行正文和115/176行两审稿，已纳入必要 decoder-class 修复。它不是 FC 前提；它准确区分删点稳定性和 retained→有限加噪坐标的真实信息逼近。后者仍需新估计。

## 并发和发布边界

准备阶段 main 为 c3f7add0236531688e29a4e6b82e1539f11e8cf4，相对本 unit 第31批 afe0813aab4d192045ac4be10507fa44b4309180 有一个 peer 提交、22个变化路径，均在其他 unit。该批 ordinary-fold connector、fixed-count covariance 与 twist-affinity 新文件在本批仅按提交和路径筛查，未纳入 FC 前提；其进一步全文 intake 单独推进。

[上一批完整发布回读](publication-batch31.json)已归档。[本批机器清单](full-cubic-source-manifest.json)绑定作者、审查、两份来源 memo、当前精确来源及读取范围。实际更新以再次读取的最新 main 为父节点，带 expected head 非强推；完整树读回确认本 unit 外零变更。
