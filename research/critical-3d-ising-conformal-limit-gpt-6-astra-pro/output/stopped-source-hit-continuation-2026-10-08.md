# P17：原始 NS port 下界、实际残图预算与全 unit 接续

2026-10-08 UTC。单位仍为 **Ising 3.3.1**，目录仍为
`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`。

本批先在不可变 [82493f8 快照](https://github.com/TheorySwampland/ising-model/tree/82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04/research)
只读梳理全部八个现有 unit，再只在本 unit 撰写。完整 own 文件和既有检查器所声明的依赖均按该快照恢复；全 unit 导航、原始目标与当前证明图已读，选路所需的证明正文按各自阅读台账核验。这里不声称逐字重读仓库全部历史文件。单位编号、时间先后和审稿标签都不是证明依据。

**本批有完整证明进展，原始 O1–O5 仍全部开放。** 两个主要结果是：

1. stopped source-hit/group prediction 比较把**真实 NS 随机 ports 的预测能量**转化为原始第四缺陷的下界；
2. credited B2/B4 exchange 给出 physical marked-union 精确损失，并支付**真实 NS 查询删边残图的 bulk covariance 损失**。

两者之间仍缺少随机 ports 捕获保留 bulk 方向的几何估计。有限 dimer 负控已经排除了仅凭 bulk 方差保留自动补上这一步的图一致推理。

## 1. 原始目标与已有结果

[固定问题](../input/problem.md)要求临界零场、单位最近邻耦合、无限体积自由态的三维 Ising 模型存在固定 `c>0` 和 `Delta_sigma in (1/2,1)`，使

\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
       \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

沿**所有实数** `a downarrow 0` 在 `S'(R^3)` 收敛，不抽取子序列，并有全部实 Schwartz 混合矩收敛。目标场必须真实非高斯，满足完整 scalar OS、Euclidean symmetry、reflection positivity、clustering、分离点光滑矩函数、规范化二点函数，以及包括 special conformal transformations 的全部允许 Möbius 协变。

| 义务 | 已有严格结果的作用 | 未完成部分 |
|---|---|---|
| O1 固定纯幂 | regular scales 与条件必要约束 | 指数和单一振幅的存在，去掉慢变因子 |
| O2 全序列场和全部矩 | 非零 susceptibility-normalized tangents、紧性、子序列矩收敛 | 指定归一化下的唯一全极限 |
| O3 非高斯 | 精确第四缺陷公式、已证上预算、有限下证书及本批原始 NS 下界接口 | 独立正原始幅度或另一真实非高斯见证 |
| O4 完整最终 OS | 适当归一化 tangents 的 Euclidean/reflection 结构及相关 regularity/clustering package | 指定 fixed-power 全极限上的完整合取 |
| O5 共形层级 | 分离点代表与条件约化 | special conformal covariance 和完整规范化层级 |

已有必要条件把候选指数进一步限制为 `1/2<Delta_sigma<3/4`，其前提是原始目标存在；它不是存在性结论。逐 unit 的成果、假设、来源与缺口见 [全八 unit frontier](../work/continuation-frontier-p17-2026-10-08.md)及其[范围审查](../work/review-continuation-frontier-p17.md)。

### 本轮纠正的旧 posterior 状态

旧 own 文档中的“完整 posterior 尾部仍缺失”有历史范围。完整读入的 MP 在原始 Gaussian/SQ 实验、固定正强度上给 complete matched-posterior vanishing；其 deterministic matched linear score 与完整 mask-adaptive erasure linear optimum 不同。

EC/EL 对同一原始 Gaussian/SQ rational mask 则给

\[
 c\delta_R^2\le A_E(R,\alpha)
 \le C_m\delta_R^{1/(m+1)}+C(2/3)^m,
 \qquad 0<\alpha\le\alpha_1,
\]

其中固定 `m` 的 spatial tail 不依赖 `alpha`。因此它覆盖任意预先给定的小正强度序列。MP 自身的 `alpha^-2` 尾部不能提供这个量词。上述 theorem 不自动扩展到 H/compact、任意 raw-spin approximation 或所有 real scales，也没有给出独立正增益。

## 2. GP：有限 group comparison 与原始下界

[GP 全文](../work/stopped-source-hit-comparison.md)和[完整非作者审稿](../work/review-stopped-source-hit-comparison.md)保留任意有限自由零场 pair ferromagnet、有限非负耦合与不交有限 sets `A,B`。记

\[
 h=P_H^{00}(A\leftrightarrow B),\quad
 L=E C_{\rm FH},\quad
 e_b(A)=E\{E[M_b\mid\sigma_A]^2\},\quad
 V_b=E M_b^2.
\]

`H_b(A)` 是完整 source-hit/clearing 核的 `b` 二次型。既有 HP/FH identities 与本批 telescoping、Cauchy 和 expected tail 分解给

\[
 \boxed{e_b(A)\le H_b(A)\le V_b(L+h)\le2V_bh},
 \qquad b\ge0.
 \tag{P17.1}
\]

对两侧非负系数、`r=Corr(M_a,M_b)^2`，另有

\[
 L\ge r(1-h)^2,\qquad
 h\ge g(r):=\frac{2r}{1+2r+\sqrt{1+4r}}.
 \tag{P17.2}
\]

P17.1 允许 observation side 使用实线性系数，故

\[
 h\ge\frac{F_{b,A}^{\mathsf T}G_H(A,A)^{-1}F_{b,A}}{2V_b}.
 \tag{P17.3}
\]

证明在成功 hit 后也先删除成功分量，再作 telescope；剩余 full-clearance 损失在条件期望中支付。它不假设随机 covariance drop 是 PSD，也不假设 current-support FKG。非负 target 的限制不能删除。

对非负目标及两个方向取有界 optimum，得到 `r_plus<=eta_lin<=eta_pred<=1`。在真实原始两-pair NS law、实际 `H_R=G\F_R` 与实际 ports 上，joined records 的三个量定义为一，有

\[
 \boxed{
 \delta_R\ge E_{\rm original}
       \max\{g(r_+),\eta_{\rm pred}/2\}
       \ge\tfrac12E_{\rm original}\eta_{\rm lin}.
 }
 \tag{P17.4}
\]

这里没有除以 collision probability，没有以额外 seed 数量重新归一化。`eta_lin` 使用真实 residual covariance Gram 矩阵；`eta_pred` 使用真实条件分布。

GP 的另一结论是：对固定有限个不交正 compact profile supports，原始无限临界 double vacuum 在一个共同无界 regular dyadic scale class 上有严格正的 pairwise connection 下界。该 connection 的路径不受固定宏观盒限制，且图未经过随机 NS 删边。这一真实临界格点结论不能直接代入 P17.4 的随机 ports。

## 3. RC：支付实际删边损失，并留下 capture costs

[RC 全文](../work/ns-residual-covariance-budget.md)由 `survey_332_333` 撰写，[完整独立审稿](../work/review-ns-residual-covariance-budget.md)由 `survey_334_335` 完成。完整 B2/B4 exchange、accepted packing 与一分量删除公式均保留原有归属；本批不声称 physical-union identity 的历史优先权。

设 `K` 为一 sourced 加一 vacuum current 的完整 marked component，`K_phys` 是两条原始 sourced currents 中承载四个 physical marks 的所有完整分量之并。令

\[
 V=\langle M_w^2\rangle,\quad
 \delta=-\kappa_4(M_w)/(2V^2),\quad
 s_2=E_{Q^{\rm aug}}
       \left(1-\frac{V_w(G\setminus K)}V\right)^2.
\]

精确结果是

\[
 \boxed{
 E_{\rm phys}\left[1-\frac{V_w(G\setminus K_{\rm phys})}V\right]
        =2\delta-s_2.
 }
 \tag{P17.5}
\]

nonmeeting branch 的期望损失为 `delta-s2+e1`，meeting branch 为 `delta-e1`；完整 component exchange 使 `e1` 精确消去。最终式不需要第六 cumulant 符号或 annealed contraction 的不等式部分。

NS 实际查询边都触及 exposed marked core，后者包含于 `K_phys`。因而

\[
 \boxed{
 E_{\rm NS}\left[1-\frac{V_w(H)}V\right]
       \le2\delta-s_2\le2\delta-\delta^2.
 }
 \tag{P17.6}
\]

对确定 probes `|f|<=c_f w, |g|<=c_g w`，进一步有

\[
 E_{\rm NS}|C_G(f,g)-C_H(f,g)|
        \le c_fc_gV(2\delta-s_2).
 \tag{P17.7}
\]

RC15a–b 把 `w_L=exp(-|x|^2/(2L^2))`、regular radius `R=K L`、unit-cell sum `p_W` 及固定 compact envelopes 全部与同一个 `V_wL` 对齐。如果 `delta_wL` 在这同一个 regular class 上趋零，确定 bulk profiles 的正相关在实际 NS remainder 上以高概率保留。

然而对于实际 ports `A,B`，还必须控制正锥投影误差

\[
 d_A^+(f)=\frac{\|M_f-P_A^+M_f\|_2^2}{V_H(f)},\qquad
 r_+(H;A,B)\ge
 \bigl(\operatorname{Corr}_H(M_f,M_g)
       -\sqrt{d_A^+(f)}-\sqrt{d_B^+(g)}\bigr)_+^2.
 \tag{P17.8}
\]

`P_A^+` 是到 ports 上非负线性自旋组合闭锥的 metric projection。完整证明保留两个误差，没有假设 inverse Gram 系数非负。

真实 NS 的 `N` 个不交相同 dimers、固定 `t=tanh J in (0,1)`、`w=1` 给

\[
 E_{\rm NS}\eta_{\rm lin}
 =E_{\rm NS}\eta_{\rm pred}
 =E_{\rm NS}r_+
 =\delta=\frac{1+3t}{2N(1+t)}\longrightarrow0.
\]

其 actual remainder 每次至多删两条边，但 bulk covariance loss 趋零、bulk correlation 和 full conditional prediction energy 保持正值，bulk vacuum hit 甚至趋一。该负控只反驳相关 graph-uniform 桥，不是连通临界 `Z^3` 或分离 smooth continuum blocks 的反例。

## 4. 极限与来源核验

有限结果先按固定有限 source 通过真实自由外盒，再在每个固定 real Gaussian width 移除 source cutoff，最后才改变尺度。GP 使用完整 parity-aware marked-record localization：ADS 的 free-times-plus 输入须先经 critical uniqueness 和有限局部 parity characters 转为 two-free law，不能跳过这一步。

RC 另外给对所有随机删除图一致的 `l1` functional tail：

\[
 |V_w(D)-V_{w^{(M)}}(D)|\le2\|w\|_1\|w-w^{(M)}\|_1,
\]

以及 normalized loss 的 `4||w||_1||w-w^(M)||_1/V_w` 界。这样 cutoff 同时控制 law 和 observable，而不只控制端点分布。

精确 author/reviewer、继承文件的 blob/SHA256/字节数、实际阅读范围分别记录在 [GP 来源](../input/sources/stopped-source-hit-comparison.json)、[RC 来源](../input/sources/ns-residual-covariance-budget.json)与[全 unit 来源](../input/sources/frontier-p17-all-unit-intake.json)。新的证明与审稿是本批新文件，没有被标成旧快照内容。

## 5. 已执行的校验与审阅

| 校验 | 实際运行及结论 | 边界 |
|---|---|---|
| [GP checker](../checks/first_hit_group_check.py) | 12 个精确 fixtures，82,025 个完整五态 edge assignments；[结果](../checks/first_hit_group_check_result.json)全部通过 | 独立 spin partitions 与完整 current support 权重，非 current occupation 截断；不替代一般证明 |
| [RC checker](../checks/check_ns_residual_covariance_budget.py) | 三图 709 个完整 physical marked-support records、952 个 fine parity/support/source records、180 个空查询、272 次 double-zero query incidence；另有三个 dimer checks；[结果](../checks/ns-residual-covariance-budget-exact.json)全部通过 | 校准 exact joint law、NS replay 与逐记录 variance sandwich，不提供临界正幅度 |
| GP 独审 | 最终全文及 finite-to-critical 组合已完成非作者审阅 | 保留已记录 primary 输入范围 |
| RC 独审 | 最终全文、Gaussian constants、actual-H dimer、uniform cutoff 已完成独立重建 | 与 checker 执行及历史证明阅读范围分别记录 |
| Frontier 范围审查 | 原始目标、八 unit 平等、强度量词、概率律及两条研究路线均通过 | 不替代每个 peer 历史证明的完整再认证 |

运行命令统一使用 `uv run --offline python`。仓库 consistency checker 已通过当前 987 个文件、2,271 个本地 Markdown 链接、447 个 blob pins、452 条 dependency paths、67 个 current records、13 个负控与 46 个 recovery members 的检查。其运行结果及发布后的实际回读在同名 [机器记录](stopped-source-hit-continuation-2026-10-08.json)中保留。有限检查、结构检查与数学证明的作用明确区分。

## 6. 接续问题与发布状态

当前唯一主路线是 P17.4 的**原始 residual-port 正均值**。具体候选是 P17.8 的真实几何 capture estimate；连通临界几何若不够，应另证同一 NS law 下的直接 port lower bound。现有 bulk retention 已支付，不能把它重复登记为新的正幅度。

唯一 challenger 仍为 `H_dense=o(log(1/delta_R))` 的原始 plane-count entropy：保持未条件化 `q_k` 分母和原本极限顺序。它即使成立，也仍需适当 physical/nonlinear 或 reflected gap。ordinary-fold `Gamma` 及其 common-past loss 保留为已有可用路线，不作为第二个同时 active task；`delta>=4b_beta Gamma` 不能反向使用。

数学内容已发布为 [ab7734f4ab627093577c92636c35452c23b169ed](https://github.com/TheorySwampland/ising-model/commit/ab7734f4ab627093577c92636c35452c23b169ed)，实际父节点为 `c553504985be857c390ae838b77df12beacf0d40`，内容树为 `bc2c64ad69f1a3c75dba2663965699ee11feaa8e`。非强制 main 更新使用该父节点作为 expected head，返回成功。09:42:45 UTC 再查 main 仍为此提交。

全部 27 个变更文件均以 immutable commit 作逐字回读，与待提交 bytes 完全一致；其中 23 个新增、4 个导航/registry 更新，没有删除。父树的 2,971 个外部 non-tree 项，以及 960 个未变 own 项，逐个按 path、SHA、mode、type 核对保持。相对起始快照的 88 个 peer 文件变更均保留；275 次、180 个不同 peer pins 未漂移。数学 source checkpoint 仍为 82493f8。

[独立发布范围审查](../input/peer-audits/p17-publication-scope-review.md.txt)与其精确[预发布 manifest](../input/peer-audits/p17-content-manifest.json)同时保留。独立审查直接核验的是 prepared payload 与固定9a父树；其关于随后 ab773 发布的段落明确标为 root-reported。根的实际 refreshed-parent、ref update 和 27 个 immutable readbacks 另在同名 JSON 记录。本次 receipt 更新只补真实操作证据与归档，不改变 GP、RC 或 frontier 的冻结数学 bytes。

原始问题尚未解决；本批没有把任何 O1–O5 标为完成。
