# 最新远端 frontier：BCR 与 FM 的有界只读接入

Ising 3.3.4；读取者 `/root/frontier_review`；2026-10-12 UTC。阶段为 source-only，新增候选独审票 0、祖先票 0。本件不是新的数学候选或对同行完整祖先链的独立认证。

## 1. 结论与固定切面

在本次完整读取的两组新结果中，**没有找到已支付原双 pair P 下宏观 attachment 响应正下界、实际 κ 尺度预算或 native 比较闭合的定理**。但两组都有具体增量：BCR 在原实验下把根响应的自项和线性项压成全实尺度消失误差，精确留下两个互异同色外部边界分量的质量；FM 在同一个实际 current/FK 耦合中证明两种簇质量渐近分离，从而限制直接借用大普通 FK 簇质量的路线。此判断只覆盖明确列出的两组正文与导航范围，不声称整个仓库没有其他结果。[BCR][FM]

首次读取前时钟为 2026-10-12 07:34:32 UTC。只读 `refs/heads/main` 后再读其 Git commit，固定实际 head 为 `e2b23524f92a8807ac1993f75d6ca8f174e81fa8`，commit 时间 `2026-10-12T07:33:26Z`，root tree `55a1ec411c55141d096942ba52ea1b7e35311e86`；ref/commit 读取在 07:35:00 UTC 前完成。比较端点为上一轮固定的 `2b3be30e2139654fd5ad7ad4953d7534b76b66e0`，root tree `266d3f6b23fb605ca980d54dd6a76410e86e42d8`。这是两个切面的树比较，未声称枚举期间的全部提交历史或冻结后的新 main。[初始回执](navigation-initial-receipts.json)

原目标仍是原最近邻、零场、临界自由无限态，以同一固定 c>0、Δ∈(1/2,1) 的纯幂归一化，在所有正实网格上形成唯一完整非高斯 S′ 场，同时满足全部实 Schwartz 混合矩、完整题定 OS/聚类、光滑离对角核、精确 Riesz 二点函数及所有 admissible Möbius/SCT 协变。两组正文均明示原题 OPEN；本件没有把条件矩传递桥重新列作独立未知，也没有把有限图或单一响应条件替代整个合取目标。[N2][FM]

## 2. 路径导航与选择边界

先读完整且 `truncated=false` 的 root/research 浅层 tree，再对改变的 peer 只读 unit 顶层、output 和 work 的浅层 tree。13 个其他 unit 中，3.3.2、3.3.3、3.3.5、3.3.6、3.3.7 的 subtree 改变，另 8 个 peer 的整个 subtree SHA 相同。Own 3.3.4 亦改变，但未进入其 subtree。其他 root 直接条目身份相同。这里的树身份相同是字节树判断，不是重新读过那些 unit 的全文。[分层差异](navigation-layered-tree-differences.json)

五个改变 peer 的 output 直接层共见 7 个新增路径及 4 个修改路径；work 直接层共见 26 个新增文件，无修改旧 work 叶、无删除。ENTRY/README 的改变只作 blob/size 导航，未下载其庞大历史全文。未穷尽 input/msg 的新增嵌套证据文件；仅沿选定两组报告的明确链接接入必要来源。大 peer333 的 work 使用 693/691 个直接条目的两次浅层读取，没有递归 tree 请求、Transport closed 或截断后冒称全树。

| Unit | 当前新增的导航信息 | 本次判断层级及选择 |
|---|---|---|
| 3.3.2 | Batch104：增长的局部 heating 窗口；普通物理 FK 与原 double-current 源质量分离 | 报告完整 130 LF；选择 FM 正文及完整独审。GLH 仅报告级，未给其新票。 |
| 3.3.3 | BCR：实际根响应中的同色互异边界分量对、原 source weight、消失误差 | 报告完整 106 LF；选择 BCR 正文、完整独审、作者与审者完整来源账。 |
| 3.3.5 | Batch38/39：冻结四阶张量中的实际来源缺损、全矩和路径尾；初始六阶/曲率及固定实尺度完整记录 | 两份报告明确选读；移动算子矩与共同正时间的原能量相对上界仍在报告中列为未付。不把报告当已全文审查这些正文。 |
| 3.3.6 | Batch22：正场下真实倾斜 complete-current 流；另一有限 star OS 接口 | 选读 TF 报告段落，OS 仅读导航标题及报告导言；TF 明示 moving exterior budget 的独立下界未证。 |
| 3.3.7 | Batch014：原条件协方差响应符号及有限揭示和；弱观测与三 pin 接口 | 选读 CC 报告段落及最终范围表；正的宏观揭示幅度仍未付，H2 自身仍是假设。没有全文接入三份正文。 |

这些选择依据 actual P、normalizer 和正下界的相关性，不按 unit 序号或贡献排名。选择在导航完成后、任何选定主文读取之前向 Root 交付，且当时已给出四个主文/审稿的精确 Git blob。全部 13 件本次实际下载文件的五项身份、完整/局部读域及观察时钟在来源账中逐项保存；导航报告和源作者的阅读不会自动变成本人的直接祖先阅读。[N1][N2][N3][N4][N5][N6]

## 3. BCR：实际原双 pair 律下的新归约

有限图阶段保留两个独立的原 ordered prior `π_w(a,b)=w_a w_b G_ab/V` 与 `π_w(x,y)`。生成第一 current 为 a△b 源、第二初始为真空；重复 physical marks 与完整正整数支撑保留。Live prefix 的第二残源仍可非空。Ordinary completion 按原 NS policy 运行，原 β 包含 queried integers，原池 E 与原 cap/guard/late/retained masks 都在。BCR 只将 RPF 已指定的 whole-χ/minimum-hit selectors 及允许的限制用于后续 padding 比较，不能扩展成任意 integer-predictable j。[BCR1–4][BCR-R]

用完整 raw 根 K、其内部两条 current 的全部整数、双零边界和四个 marks 生成较强的解析字段 𝒦。原查询可在该数据上逐步重建，因而 `Z=j W_E/λ` 可测。对 supported 完整 atom，factorial 权重才分成固定内部与两份独立外部真空。几何平均只依赖 K，是在完整条件化之后得出的结论；不能先忽略内部整数或把较强信息交给 Gaussian 观察者。[BCR5、9]

原两 current 的物理核在等 overlap 色跨边用 `p₁=1−exp(−2J)`。给定真实外部 joint `(q,Ω)`，外部 complete augmented 分量 D 与 K 有 n_D 条跨边，附着系数为 `h_D=1−exp(−2J n_D)`。不同 D 的附着仅在给定同一个根色后独立；平均根色得到单项 h_D/2，互异同色 pair 项 `h_D h_D′/2`。不能换成两个独立根币的 1/4，也不能在给定 Ω 后重抽独立外部颜色。[BCR6、10–12]

设 a_K=W_K，b_K 为附着质量的一阶外部平均，q_K^∂ 为无序、互异、同色外部分量的 h_D h_D′ 加权质量平均。正文逐项得到

\[
 V\bar r(K)=a_K^2+a_Kb_K+q_K^\partial,
 \qquad b_K\le2\sqrt{V\bar Y(K)}.
\]

这三个非负项属于同一个 actual root kernel；它们不是三个可以重新选择的辅助分布。[BCR13–14]

原临界 Gaussian 应用使用 **λ_B,R=(G*w_R)(0)**、原 V_R、固定 B 和 `p_D=tanh²β_c`。来自 PPD/GM/MPC/FCC 的四个原 unselected moment 合同保留：原池二阶矩、物理 Y 的二阶矩、原根质量二阶矩及 raw score 四阶矩；在使用后再显式付 j≤B。以

\[
 q_R=\lambda_{B,R}^2/V_R,\quad
 \theta_R=(105\sqrt3)^{1/6}(2q_R)^{1/3},\quad c_p=\sqrt2/p_D,
\]

原权重下的根响应满足

\[
 0\le\mathcal R_R-\mathcal B_R^\partial
 \le c_pB\bigl(\theta_R+2\,315^{1/8}\sqrt{\theta_R}\bigr)
 =O(BR^{-1/6}).
\]

既有原 Gaussian q_R≤C/R 用在所有实 R≥1；固定 B 时误差消失。它不需要 Binder collapse、正选择质量或正信号。Fixed-gate 版本必须在每项用同一个 gate；误差界不保证某一 gate 保留正信号。此处旧四个矩与 Gaussian 比较按 BCR 明列的祖先合同接入，本次没有重新完整审查这些祖先。[BCR15–20][BCR-R §5]

将 h_D h_D′ 去掉而保留真实同色、互异、触边条件得到 Ξ_R，则 `p₁²Ξ_R≤𝓑_R^∂≤Ξ_R`。RPF 的既有充分方向给原全池 `𝓙_R≥p_D²p₁²Ξ_R`。**实际 IRM 权重下 Ξ_R 的正下界仍未证明。** 仅一个大接触分量不能供给此 pair 项；由根路线衰减也不能倒推全池 𝓙、最优 Gaussian predictor 或 selected U² 的上界。[BCR21–23]

原 source weight 没有被省略。有限图真实求和保留两 ordered pairs、全部内部整数、实际 j 与 W_E；生成 prior 的 G_ab 只消一次 source partition，目标 prior 不变，外部两真空贡献 `Z₀(G\K)²`。临界版本改用实际 `E[Z|K]`，不写无限配分比，不假定 finite-box cap 等号处连续。正的 `E j` 不能自动控制还含 pool 与 boundary-pair 因子的积分。[BCR24–25]

与 FNC 的组合保留 signed 成本 C、非负补全增益 M 与非负删除误差 Q：`R=C+M+Q`。因此 `−Q≤C+M−B^∂≤ε_R`；只有明确固定 B/corridor 且 δ_R→0 的族，旧 Q 预算才使差趋零。没有新证明 C≥0 或任何正增益；有限四环符号校准不变成原临界格点的反例。[BCR26–28]

## 4. FM：普通物理 FK 与原 current 的同一实验分离

FM 先在原格点的有限自由最近邻子图、0≤J_e≤β_c、0≤w≤1 上工作。记 C=E X²、W=Σw、**λ_M=C/W**。普通 physical FK 的 pair-marked law 是 `w_xw_y 1_(x↔y) φ₀/C`；其 mark marginal 正是原 `w_xw_y G_xy/C`。它相对于独立 w/W 根的簇质量律作 S/λ_M size bias。这里是单副本 ordinary FK，不是 BCR 的外部 colored agreement-graph law。[FM1–4]

已归属 MC 的磁场 cosh 密度与 GKS 原图比较给原独立根律 `E tanh(hS)≤m_c(h)`。初等 size-bias 引理在 `m=m_c(1/λ_M)` 下给

\[
 Q^{\rm FK}(S\le L\lambda_M)\le\frac{Lm}{\tanh L},
 \qquad E_{Q^{\rm FK}}\sqrt{\lambda_M/S}\le\sqrt{2m}.
\]

移除 mark bias 显式支付密度二阶矩≤3，得到普通未加权 FK 的大簇事件下界。这个 inverse-half-moment 属于上述 FK size-biased S，不是原 current 的 κ 或诱导删图损失。[FM5–12]

在同一原 pair/current 实验中保留 sourced n₁ 和独立 vacuum n₂，令 A 是 n₁+n₂ 完整正支撑根簇的源质量；只给 n₁ 加独立 `1−exp(−J_e)` Bernoulli 边。该 ordinary FK marginal 恰是上述 pair-marked law。n₂ 仍在 A 内，但不是 augmentation 的输入；不能宣称整个 double-current 支撑被该 FK 图包含。[FM13–16]

One-visit switching 按原 prior 求和给 `E A=C⁻¹Σ_z w_z F_z²≤sup F`。若 `sup F≤Kλ_M`，在这个同一 joint law 内，union bound 与 Markov 得

\[
 P(A\ge\eta S)\le
 \min\{1,(1+\coth1)\sqrt{Km/\eta}\},\qquad0<\eta\le1.
\]

此处没有假定 A 与 S 独立。对完整原 Gaussian，来源包络保证固定 K；临界 susceptibility 发散与 magnetic continuity 给 λ_M→∞、m→0。因此 A_R/S_R 沿全部实 R 在该 joint law 下依概率趋零。[FM17–21]

FM 还得到原 FK 的 λ_M/m 大质量尺度，但没有证明它是 √C 的固定比例；比值 `λ_M/(m√C)=√(C/W²)/m` 仍无正下界。四阶簇质量中的 cluster-law variance 抵消未付。Subcritical 原 endpoint row 有对应的 cardinality ratio 结论，保留有限 χ 的实际端点权重；它仍不是 full induced-hole exterior covariance loss，不能据此估计 LNR 的逆损失行 J_R(s)。[FM22–29]

FM 的 critical complete-current 通行保留 F15–F23 及其 inherited colored-FK nonpercolation/localization 输入。本次全文读了 FM 自身的极限步骤与完整审稿披露，但没有新增对这些旧祖先或 ADCS 全篇的完整审计。有限质量引理和 subcritical row 对该特定 complete-critical 祖先的依赖与 critical full-source 应用分开记录。[FM §5–7][FM-R §4–5]

## 5. 两组结果不能互换的量

| 比较项 | BCR | FM | 本次接入的迁移边界 |
|---|---|---|---|
| 标记与权重 | 两个原 ordered pairs、actual j、Z=jW_E/λ_B | 原生成 pair/current 的 joint augmentation；未带 BCR 的实际 jW_E 权重 | 生成 marginal 的结论不自动成为实际选择后的边界响应下界。 |
| λ | (G*w)(0) | C/W | Gaussian 包络可比较，原式不能直接换名为同一量。 |
| 外部簇 | 删完整 K 后真实双真空 colored joint 的 augmented components | n₁ 加 single-current Bernoulli coins 的 ordinary FK 簇 | 普通 FK 大簇不等于 BCR 的两个 distinct same-color exterior boundary clusters。 |
| 正性 | 已有非负 pair 表示与消失误差 | ordinary FK 的正确尺度大质量事件；current/FK ratio 消失 | 都未支付原全池宏观响应、实际 κ 预算或 native surplus。 |
| 尺度 | 原固定 source 构造后，全实 R 的误差界 | 固定 source/outer-volume/mark-tail 后，全实 R 的质量比 | 这些全实尺度结论不等于原场 law 的全网格闭合。 |

这张表是对已读正文合同的范围比较，不构造新的 predictor、候选公式或迁移定理。保留 BCR 的精确根边界 pair 作为来源结论，也保留 FM 对 ordinary-FK 替换路线的限制；不把二者拼成未经证明的正幅度。

## 6. 来源、角色、身份与剩余读域

两组指定的 7 件正文/审稿/来源账/证据入口合计 1337 LF 全部由我亲读；BCR main、FM main 和 FM review 在 07:40:59 UTC 前读完，BCR 全 review、两份来源账和证据入口在 07:41:32 UTC 前读完。BCR1–28、FM1–29 及各自全部未编号证明、极限、来源与非结论均包含在此次全文读取中。这是 source-only 接入，不新增候选接受票。

BCR canonical main 的 SHA256 `42c6d681118c58d3c05f00e599a67ad1712bacf8a884dd39c6c7088249b3401a` 与完整独审精确绑定。07:42:17 UTC 的 exact-directory metadata 又确认 work/main 与 author/main 为同一 blob `0e24bf5a671649e37ac7e7d18f29f3251c197035`、32839 B；canonical review 与 raw complete review 同为 `e516379876b2a71d5358a9f16118a023600bf822`、25259 B。因此没有复制或假装重读另一套 raw 正文。[别名身份](canonical-source-bindings.json)

FM canonical main 的五项身份与全文独审直接列出的 SHA256/blob 匹配。FM 的完整来源表位于 main §7，审者的实际直接/部分来源范围在 review 各节；本次两件均已全文读，不冒称另有已读的独立 JSON source ledger。BCR 的作者源账 59 LF 和审者源账 88 LF 均完整读取；37 个祖先源、深层冻结与旧 helper 只保留账中的归属，不扩大为我本人重新读取或执行。

BCR 原作者文字保留形成期 RPF/FNC pending；后来完整审稿明确记录其已接收的旧 RPF review、后到 FNC review/acceptance。此历史不回写。BCR 唯一新作者与其完整非作者审者仍按原包记录；FM 的 author 与其 peer root reviewer 亦按原包记录。各处 `/root` 名称属相应 peer 的角色，不等于本任务 Root 或本人。既有审者的 source/helper 文本阅读、程序或裁剪恢复都没有转成本人的行为或票数。[BCR-A][BCR-S][BCR-R][FM-R]

本次 52 次 GitHub connector GET 均成功：39 次 metadata、13 次 exact file acquisition；没有数学程序、模拟、枚举、收到 helper 的代码体读取/执行/import、Git CLI、远端写入、peer 修改或 own 新候选目录访问。RADM/RRC 的形成与审查目录均未访问。已有大树 Transport closed 是前次任务背景，本次分层读取无该故障。全部全文读取均无显示截断。最终报告、完整来源账和 freeze 的真实自读与字节闭合另外记录，不预记 Root 已完整接收或采用。

[BCR]: https://github.com/ACACIA0047/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/boundary-cluster-pairs-in-the-actual-root-response.md
[BCR-R]: https://github.com/ACACIA0047/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-boundary-cluster-pairs-in-the-actual-root-response.md
[BCR-A]: https://github.com/ACACIA0047/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/boundary-cluster-pairs-and-actual-root-response/author/source-reading-and-contributions.md
[BCR-S]: https://github.com/ACACIA0047/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/boundary-cluster-pairs-and-actual-root-response/complete-review/source-reading-and-scope.md
[FM]: https://github.com/ACACIA0047/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/physical-fk-source-mass-separation.md
[FM-R]: https://github.com/ACACIA0047/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-physical-fk-source-mass-separation.md
[N1]: navigation-sources/332-batch104-report.md
[N2]: navigation-sources/333-continuation-boundary-cluster-pairs-and-actual-root-response-2026-10-12.md
[N3]: navigation-sources/335-batch-38.md
[N4]: navigation-sources/335-batch-39.md
[N5]: navigation-sources/336-batch-22.md
[N6]: navigation-sources/337-batch-014.md
