# 2025–2026 原三维 Ising 文献的限定检查

Ising 3.3.9；2026-10-12 UTC。检索与合同阅读：`/root/source_split_review`。这是 root 指定的短文献 checkpoint，新增数学结论 0、完整审票 0；不修改仓库或任何冻结对象。

**结论：在下面的有限检索范围内，没有找到可直接支付原三维最近邻临界 Ising 非 Gaussian scaling limit、固定正第四归一化幅度，或所需原两-current 交叉下界的新定理。** 找到两篇真正接近的 2025 版本原文，并直接核了定理、模型和先决条件。这个结论不表示全球不存在相关成果，不是对 2025–2026 全部论文的完备检索。

## 1. 两篇实际深入到定理的原文

### A. Liu–Panis–Slade：环面非 Gaussian 性

[The torus plateau for the high-dimensional Ising model](https://arxiv.org/abs/2405.17353v2)，Yucheng Liu、Romain Panis、Gordon Slade。首次提交 2024-05-27；本次固定 **v2，2025-04-03**，期刊记录为 *Communications in Mathematical Physics* 406, 159 (2025)。[固定版本原文](https://arxiv.org/html/2405.17353v2)

Theorem 1.4 确实证明一个与尺度无关的正第四 cumulant 比下界。准确条件为：最近邻 Ising 的有限周期环面、**\(d>4\)**、充分大边长 \(r\)，以及 **\(\beta_*(r)=\beta_c-c_4r^{-d/2}\)**。若 \(S_r=r^{-d}\sum_x\sigma_x\)，其比值为 \(g=-\kappa_4(S_r)/(ES_r^2)^2\)，结论是 \(c_g\le g(\beta_*)\le2\)。

这支付的是该高维环面窗口的严格非 Gaussian 量。它没有给原 \(d=3\)、原临界 free 状态或完整 Schwartz 场的结论；文中 Conjecture 1.5 的具体极限分布也不能当成已证。作者还明确未证明 \(g\) 关于 \(\beta\) 的单调性，不能自行把这项下界从 \(\beta_*\) 推到 \(\beta_c\)。

**有用但尚未支付的文献接口。** 同文 Proposition 1.11 对任意 \(d\ge1\)、\(r\ge3\)、\(\beta>0\) 的最近邻环面给
\[
\sum_{x,y,z\in\mathbb T_r}|U_4(0,x,y,z)|
\ge\frac1{128d^2}\min\left\{
\beta\chi^2\partial_\beta\chi,
\frac{(\partial_\beta\chi)^2}{\mathsf B}
\right\},\qquad
\mathsf B=\sum_{x\in\mathbb T_r}\tau(x)^2.
\]
这里全部量都是同一环面、同一 \(\beta\) 的量。Appendix B 明示它延续早先微分不等式并补给证明，故不能宣称本次发现了全新的不等式。它提供有限周期模型的积分四点接口；原 Gaussian 源、原无限 \(\lambda_R\) 及相应导数／bubble 的统一支付并未由此完成。

### B. van Engelenburg–Garban–Panis–Severo：double-current one-arm

[One-arm exponents of the high-dimensional Ising model](https://arxiv.org/abs/2510.23423v2)，Diederik van Engelenburg、Christophe Garban、Romain Panis、Franco Severo。首次提交 2025-10-27；本次固定 **v2，2025-12-16**。[固定版本原文](https://arxiv.org/html/2510.23423v2)

Theorems 1.13–1.14 控制原 **sourceless + sourceless** 两-current 完整正支撑并的 one-arm 概率：\(d>4\) 时为 \(n^{-(d-2)}\) 的上下常数界；\(d=4\) 有 \(n^{-2}\) 加显式对数费用的双边界。两-current 的精确定义及 \(P^{\varnothing,\varnothing}(x\leftrightarrow y)=G(x,y)^2\) 已直接核读。

该文 Theorem 1.12 的 **\(d=3\)** 结果是无限体积 **FK-Ising** one-arm 下界 \(n^{-5/4-o(1)}\)，并明确假定二点临界指数 \(\eta\) 存在。它不是 sourced 两-current 的交叉定理，也不支付归一化第四 cumulant。原任务不允许新增 \(\eta\) 假设，亦不能把 FK 或 vacuum one-arm 律直接换成原有源根／端点混合法则。故本次不将其登记为原缺口的支付。

## 2. 本人直接读取的范围

以下行号是本次网页工具对固定 HTML 的返回行号，用于记录读深；应以版本和章节／定理号定位原文。只列用于本判断的实际读取段落，不声称全文审查任一论文或其祖先。

| 来源 | 本次直接读取的核心范围 | 未声称完成 |
| --- | --- | --- |
| A 的 arXiv abstract 页 | 8–31：版本、作者、摘要与期刊记录 | 不靠摘要替代下面定理 |
| A 的固定 HTML | 36–160：模型、Theorem 1.1、Corollaries 1.2–1.3、Theorem 1.4、Conjectures 1.5–1.6；214–236：Proposition 1.11 与 Theorem 1.4 的应用证明；648–693：Appendix B 归属说明、general torus 设置、Proposition B.1、优化归约及 current 设置开头 | 没有读完 Appendix B 后余证明、全篇 888 行或全部外部来源；不投完整证明票 |
| B 的 arXiv abstract 页 | 8–31：作者、版本、摘要及 v2 增补说明 | 不靠摘要判断三维定理 |
| B 的固定 HTML | 133–145：最近邻模型与临界状态；279–291：\(\eta\) 假设、Theorem 1.12 与边界；310–340：两-current 精确律、Theorems 1.13–1.14 及 bubble 比较；另直接读到 1337–1360 的三维条件证明 | 没有全文读 2084 行，没有独审所有 one-arm 或 current 探索证明；不继承作者的祖先阅读 |

## 3. 有限检索范围与停止点

检索共 15 条查询，主题为 2025–2026 的 `three-dimensional Ising`、`non-Gaussian`、`scaling limit`、`nontriviality`、`four-point lower bound`、`random current intersection/crossing`。检索限定 arXiv；作者目录查询另外限定 UNIGE／IHES。只把作者论文和作者官方研究目录作为来源，未把数值 bootstrap、MERA、量子 Ising、complete-graph 或其他模型摘要当作原三维定理。

实际导航另读 [Romain Panis 官方研究目录](https://www.unige.ch/~panisr/research.html) 的当前条目 0–161，以及 [Hugo Duminil-Copin 官方论文目录](https://www.unige.ch/~duminil/publi.html) 的当前条目 0–89。目录中 2026 的 mass-scaling／random-walk 工作分别标示高维适用范围；2025 的 Duminil-Copin–Panis 二点下界与 bubble 结果仍是我们已有来源的方向。这里只按目录作导航，没有打开第三篇正文，也不把目录更新日期当成定理证明日期。

主搜索也返回了明确为数值、近似或其他模型的条目，以及若干旧论文；它们停留在标题／摘要筛选，没有形成源采用。只深入上面两篇，未追逐第三篇、未扩建新的 fee 障碍链。

**处置：原缺口保持 OPEN。** 可保留 A 的 Proposition 1.11 作为明确、有版本的有限环面接口；本 checkpoint 不证明其原 Gaussian 版本，也不声称它此前未被本 unit 或同行使用。所有外部论文 hash 均未声称取得；本地文件的后继 hash 只绑定这份阅读记录。root 的后继采用和实际阅读另由本人记录。本次没有运行数学程序、修改已有冻结件、写入 repo 或发布论坛。
