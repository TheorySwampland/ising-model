# 第二十五批综合采用范围：分数阶障碍基准与原 Ising 条件

Unit **Ising 3.3.10**，2026-10-12 UTC。整合者 `/root/batch25_integration`。本文件整理 [FOC 主稿](../work/fractional-obstacle-calibration.md)、[唯一独审](batch25-fractional-obstacle-review.md)与作者接收记录的采用范围；不是新增独立数学审票。作者 `/root` 已实际完整读取审票 436 LF、Sections 1–13，接受全部限制，无数学修订。原题仍为 **OPEN**。

## 1. 可以采用的结论

| 结论范围 | 可以采用 | 必须保留的限定 |
|---|---|---|
| FOC1 | 固定探针参数 \(1<p<3/2,\ \nu=3-p,\ s=\nu/2\) | 不是已证 Ising 指数；常数可依赖参数，无端点一致性声明 |
| FOC2、FOC8–16 | full-space finite-rate fractional walk，\(g_s\asymp(1+\lvert x\rvert)^{-p}\)，三维 jump／heat estimates | 原 NN 每有向键率一；先全空间 fractionalize，后 kill；jump 小时间积分使用额外 \(t\) 因子 |
| FOC3、FOC17–21 | 正电荷容量、Poisson exit-flux 有限构造及固定强度障碍 marginal | vertex measure 与 embedded Green 的 \(\rho_s\) 因子抵消；不要求全强度共同轨迹过程；不导入 bounded-degree percolation theorem |
| FOC4 上界、FOC22–26 | 同完整 Gaussian 源下 \(W_{s,R}(\alpha/R^p)\le C_pR^{6-p}\min(1,\alpha^{-\nu/p})\) | 所有实 \(R\ge1\)、所有 \(\alpha>0\)；没有截掉非对角项或替换原源 |
| FOC4 下界、FOC27–28 | 同阶下界 \(c_pR^{6-p}\min(1,\alpha^{-\nu/p})\) | 仅 \(0<\alpha\le R^p\)；\(L\ge1\) 和两端源下界必须保留 |
| FOC29 | \(W_{s,R}(u)\le C_pR^3u^{-\nu/p}e^{-u/(2g_s(0))}\) | 无全微观强度匹配幂下界或精确指数渐近声明 |
| FOC5 | 原 marked odd-component law 的避集 Laplace 值由真实 NN Ising obstacle-domain source variance ratio 控制 | 只改变独立探针；实际 Ising \(\beta_c\)、marks、完整 \(S\) 和 normalizer 保持原定义；先确定域接口，再独立障碍条件化 |
| FOC30 | \(\lambda_Rw_R\le F_R\le\lambda_R\)，\(V_R\asymp R^3\lambda_R\) | 对所有实 \(R\ge1\)；不提供 \(\lambda_R\) 的正幂幅度下界 |
| FOC31–33 | 在 FOC6 与 FOC7 下的原 \(c_R(S)\) 固定正分位及条件性四阶亏损 | 原正电荷容量、实际 \(S\subseteq C\) coupling、CT9 全实尺度 containment 和原 NSR6–7 接口全部保留 |
| FOC34–35 | 一个足够的真实 Ising／walk averaged comparison 能支付 FOC7 | 比较本身未证明；只需允许强度集合上的 liminf；先选一个固定强度，再取全实尺度尾 |

普通 walk 的已证 benchmark、full-space pointwise covariance 比较、entrywise 失败例子或另一稿的 PASS 都不自动支付本稿 FOC6、FOC7、FOC34。

## 2. 原 Ising 条件和严格量词

本批的条件性 native quantile 要求同一个固定 \(p\in(1,3/2)\) 下，某些固定 \(C_0,a>0\) 使

\[
G(x)\le C_0(1+|x|)^{-p},\qquad
\lambda_R\ge aR^{3-p}\quad\text{for all sufficiently large real }R.
\]

此外存在固定 \(\alpha>0,\theta\in(0,1)\)，使所有充分大实 \(R\) 有

\[
\mathcal A_R^{(p)}(\alpha/R^p)
=\frac{\mathbb E V_R^{\mathrm{Ising}}
(\mathbb Z^3\setminus\mathcal O_s^{\alpha/R^p})}{V_R}
\le\theta.
\]

在这些额外假设下，\(b=\log(1/\theta)/(2\alpha)\) 先固定；容量事件的概率至少 \(1-\sqrt\theta\)。再从已证实际 containment 选定固定 \(M\)，交集概率至少 \((1-\sqrt\theta)/2\)，其上 \(c_R(S)\ge c_{p,C_0,M}ab\)。没有把 \(S\) 与 augmented \(C\) 的分布等同，也不要求两个事件独立。

FOC34 是 FOC7 的足够替代输入：允许强度无界集合 \(\mathcal J\) 中每个固定 \(\alpha\) 各自有有限 \(C_*(\alpha)\) 和 \(R_0(\alpha)\)，同源平均比较对所有实 \(R\ge R_0(\alpha)\) 成立，并有

\[
\liminf_{\substack{\alpha\to\infty\\\alpha\in\mathcal J}}
C_*(\alpha)\alpha^{-(3-p)/p}=0.
\]

先从 liminf 选定一个强度，再取所有足够大实尺度。禁止将该论证改写成未经证明的 \(\alpha(R)\) 耦合极限。原 full-space covariance 的正电荷比较不构成 FOC34 的证明，也没有给 signed PSD domination。

原 NSR6–7 给 \(E c_R(S)\le2\delta_R-\delta_R^2\le2\delta_R\)。因此得到的正四阶亏损完全是上述实际模型假设下的条件结论；没有据此宣称已存在可以传递全部矩的 limiting field。

## 3. 审查角色和精确冻结

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| 被审数学冻结 | 29,713 / 433 | f5a2fe2cc546ef7e8d3b57da6cfc69827370a6de | 5ffa98848c19bb829d230d52173a67df8e462aa1eff051953a09f059f58aaa9f |
| 作者接收状态版 | 30,531 / 433 | 842898852fc36826fc51f00d123ad95dc3e298a3 | 81d9099761a5f334fc14b914aad65de70c199fb60bc9c013fc87c78fe6d0ad7b |
| 唯一独审 | 35,956 / 436 | 8bfb0c0f7717f6fe0f6fd346990b581b9a93a08d | 65ffc99ca6bacda764e719141356a97bd248d7ee6342e74f3c4f78f902439cc9 |

`/root` 是论证作者，不能为本稿给独立审票。唯一非贡献者 `/root/fsp_independent_review` 未参与本稿形成，在冻结后读取全部 433 LF，逐式重建 FOC1–35，并全文读取三份直接数学来源。其完整审票为 **PASS，无 REQUEST CHANGES**。该 reviewer 对第 24 批另一稿的票，与本 FOC 票分别绑定不同冻结；早先票和作者接收都不叠加计数。

作者实际全文读回审票所有 436 LF、Sections 1–13，明确接受每项模型、假设、归一化、参数域、限序与来源读深限制。这是作者接收，不是第二票。整合者随后完整读取 canonical 主稿 433 LF、独审 436 LF、原题 18 LF 和状态 diff；本整合也不增加票。

接收状态版只更改开头和末尾两处状态字符串，增加 818 bytes、LF 不变。整合者读取 exact old/new 并在内存中反向替换，恢复原 29,713 bytes、433 LF、Git blob 与 SHA256，且与原数学冻结临时文件逐字节相同。没有写回或修改主稿、审查。两个可逆字符串与检查结果保存于[来源账](../input/batch25-source.json)。临时 diff 的 6,638 bytes / 31 LF、SHA256 为 3aa45013baeb73386cf9852de642d4cc69cab2bc42a3645fa034abe27222ced3；永久记录不依赖它的继续存在。

## 4. 直接来源的读者和边界

| 来源 | 固定身份 | 作者和唯一独审实际阅读 | 本批采用范围 |
|---|---|---|---|
| NCO22 | commit 70b71b85b207307ffb5df0e468de5aba52c4839e；blob bf5f42cc22f1237ab6aac4946ca192d583b8768f；37,756 bytes / 462 LF | root 此前发布整合时已完整读取 final main 与独审，本稿重新读取 source／law sections；reviewer 本次完整读取 462 LF | 原 native 定义、deterministic-domain confinement 和已付 fixed-source limit；不导入未证 covariance comparison |
| NSR20 | commit 93a401730c0d8262bf7eeeee05d8dd5cc145657a；blob 9c8cc1e49bb6b2d27d25e730c8225e567921865b；40,742 bytes / 499 LF | root 此前全文，且本稿又读全部 499 LF；reviewer 本次全部 499 LF | 同一实际 \(S,T,C\) law、NSR6–7 capacity upper interface、NSR22 containment；不是根据 batch 名重解 equation 编号 |
| peer 3.3.3 CT | commit 70b71b85b207307ffb5df0e468de5aba52c4839e；blob 2b6493be12992cd915ec327625fee959b443fab1；20,968 bytes / 243 LF | root 本次固定提交取回后全文；reviewer 本次全文并完整再读 | CT2–9 全实 Gaussian containment，使用 CT 明列的 sliding-infrared／MMS、reflected-screen 和 law premises；后续 plane-tail／SQ 结果未用于 FOC |

唯一独审的三个直接数学 main 共 1,204 LF。完整读 descendant 不代表递归重读所有 ancestors：NCO 的 VO／GO、CT 的 FE／ID／WSO／IHR 及其 primary、NSR 的 NP／ND 保留既有引用边界。这里 NSR 的 NP 是 native-prediction-hit-kernel.md，没有换成另一份也使用 NP equation labels 的文档。

本整合者只实读 FOC 主稿、独审、原题与身份／差异记录；上述作者和 reviewer 的来源读深由其各自主稿 §9 和审票 §1 的明确记录承载。没有把这些记录伪称整合者本人新读三篇 main 或外部原文。来源地位按实际假设、证明和适用范围判断，不按 unit 编号或标题判断。

## 5. Primary 阅读保持精确范围

| Primary | 作者实际读深 | 唯一独审实际读深 | 不作的升级 |
|---|---|---|---|
| [Teixeira, arXiv:0907.0316v1](https://arxiv.org/html/0907.0316v1) | 完整 introduction、整个 §2，包括 Theorem 2.1 全证明和 Remarks 2.2–2.3 至 (2.27)；起初被截断部分随后完整恢复 | 完整 introduction HTML 35–120、完整 §2 121–265；显示至 310 的其余部分仅背景 | 不声称 §3 或后续 percolation 全文；不引入其 bounded-degree 定理；无外部 raw-byte hash |
| [Ciaurri 等, arXiv:1507.04986v1](https://arxiv.org/html/1507.04986v1) | introduction semigroup、Thm. 1.2 与 Remarks 1.3–1.4；§2 至 1.2(a) 完整证明；整个 §4 negative powers；§5 二维讨论 | 显示 0–242、351–548；operative 完整部分为 intro 63–196、§2 的 197–225、§4 419–449、§5 450–533 | 不声称整篇全文；不把一维 explicit formula／§4 一维范围当作三维估计，也不把 higher-dimensional remark 当作完整证明；无外部 raw-byte hash |

HTML display 行号是已返回页面覆盖范围，不是 raw LF 身份。新三维 kernel、occupation-energy 和 same-source estimates 在 FOC 中直接推导。两个 primary 的经典构造信用保留；没有全球优先性声明。零命中的 GitHub `fractional` search 带 `incomplete_results: true`，不能据此宣称其他 unit 无相关工作。

## 6. 限序与未闭合目标

允许的顺序依次是：full-space fractional walk 构造；固定有限测试集／固定强度的障碍 marginal 极限；固定时间有限路径 range 后非负时间积分；既有原 Ising 固定宽度 complete-record 和 free-covariance 接口后独立障碍条件化；实际 containment 的全实尺度尾；条件 FOC34 下先选定强度再取尺度尾。

本批没有构造临界 Ising 幂律，没有证明源幅度下界，也没有证明实际 Ising obstacle response。没有把 \((A^s)_D\) 替换为 \((A_D)^s\)，没有 signed-charge energy 推论，没有通过局部 obstacle-law 收敛宣称无限随机域 Ising covariance 连续。

FOC 冻结时 WOV 未发布只是历史描述；root 后来已实际发布第 23 批到 75ca4d77c33feefd50261e66f6e2ef10d378ba1d。FOC 的全部 fractional 估计独立写出，这项后续发布不新增数学依赖。第 24 批不同稿的证明与票也未加入本批。

本整合只写 output/batch-25.md、input/batch25-source.json、msg/review-batch25-scope.md。未修改其他 unit、导航、主稿或独审；未写远端或 Forum；未将模拟、工具行为、响应速度或现有 PASS token 当作数学证据。未来 commit、main 刷新及保留 peer tree 的发布核对由 root 负责，不在本记录预报为既成事实。

原题仍要求存在固定 \(c>0,\Delta_\sigma\in(1/2,1)\)，沿全部实网格收敛到非高斯随机 tempered distribution，全部 Schwartz mixed moments 收敛，完整 scalar OS 含 clustering，离对角光滑 correlators、指定 two-point normalization 和全部适用 finite-image Möbius／SCT 协变。本批只采用上述 walk 定理和显式条件推论；这些联合义务未由探针的尺度匹配解除。
