# 第二十八批采用范围：独立删点校准

Unit **Ising 3.3.10**，2026-10-12 UTC。整理者 /root/batch25_integration，**不增加独审票**。[IID 主稿](../work/iid-dilution-calibration.md)的唯一 reviewer 是 /root/batch24_integration，其[完整审票](batch28-iid-dilution-review.md) scoped PASS、无 R1；native 作者与 root 贡献者均已实际全文接收。root 已实际全文读取本记录 63 LF、[报告](../output/batch-28.md) 136 LF、[来源账](../input/batch28-source.json) 281 LF，接受全部采用边界，第 28 批发布 pending，原题 OPEN。

## 1. 数学采用范围

| 条目 | 已支付结论 | 必须保留的条件与限制 |
|---|---|---|
| IID1–2 | iid 顶点保留 \(q\) 到 iid 边保留 \(q^{1/3}\)，再到 \(\operatorname{atanh}(q^{1/3}\tanh\beta)\) 的方差比较 | \(0\le\beta\le\beta_c\)，\(q\in[0,1]\)，任意固定非负 \(\ell^1\) 源含零源；每个样本先归一化 |
| IID6–8 | 全格六半边 coupling 与逐样本 GKS／源增加 | 两场各有正确独立边际，彼此不须独立；边界顶点仍使用六个原半边；右侧保留孤立自旋完整源 |
| IID9–12 | 单个 tangent 的 normalized fractional-linear 方差及分别凹性，独立坐标 Jensen | 参数是 \(\tanh J_e\)，不是 \(J_e\)；不推广为相关坐标联合凹性或 current 支持序 |
| §4 | 每个固定样本的 free 极限、完整源尾部控制和 disorder 平均 | 固定源先行；只需 \(\lVert w\rVert_1^2\) 支配，不作增长尺度的统一 cutoff 声明 |
| IID3–5 | 同一完整 Gaussian／原 \(V_*,D_*,\varepsilon_*\) 的 IT 两分支校准 | 实 \(R\ge1\)，固定 \(0<\beta_*\le\beta_c\)；\(D_*>0\) 是固定尺度结论；maximum 两项都保留 |
| IID13–16 | 明确逆温度减量和充分 iid 强度 \(u_R=B_{\theta,\beta_*}L_R\) | \(0<\theta<1\)，\(\varepsilon_*\le\theta^2\varepsilon_0\)，\(0<L_R\le B^{-1}\)；幅度 \(\lambda\ge aR^2\) 与临界小亏损仍是额外假设 |
| IID17–19 | 原 \(Q_R\)、完整 marked odd component 下的基数 Laplace 上界与严格尾事件 | 只在此取 \(\beta_*=\beta_c\)；保持重合物理标记、源 normalizer 和 NCO complete-record 输入；不是 weighted-capacity 下界 |
| IID20–22 | 正电荷 Dirichlet 容量与 \(\operatorname{cap}_g(Q_L)\le CL\)，排除全格 iid 删除集被普通 interlacement 包含 | 每有向 NN 跳跃速率一，固定有限 \(v\ge0\)，固定 \(\rho\in(0,1]\)；不排除其他特定方差比较、尺度依赖有限窗比较或证明 fractional 情形 |

精确核心式为
\[
\mathbb EV_\beta(D_q;w)
\le\mathbb EV_{\beta,\omega_{q^{1/3}}}(w)
\le V_{\operatorname{atanh}(q^{1/3}\tanh\beta)}(w).
\]
一般源的 \(q=0\) 情形左边为零，右两项仍含 \(\sum_xw_x^2\)；\(\beta=0\) 时左边为 \(q\sum_xw_x^2\)。后续 Gaussian 归一化严格为正，校准常数却不要求对 \(\beta_*\downarrow0\) 一致。减小逆温度对应减弱 Gibbs interaction，正减量对应物理升温；[历史术语说明](temperature-terminology.md)不改变 IT 冻结公式。

若采用 IID15 的两项小量条件与其允许强度，则 \(A_R^{\rm iid}(u_R)\le\theta\)，并仅在临界原律接口得到
\[
Q_R\!\left\{|S|>\frac{\log(1/\theta)}{2u_R}\right\}\ge1-\sqrt\theta.
\]
其阈值为常数乘 \(V_R/(R^5\varepsilon_R^{2/3})\)。没有以基数替代几何或 source-weighted Ising capacity 的能量分母；没有给新 Binder 指数。临界源幅度和小亏损均未由本批支付。

## 2. 精确审票、两位贡献者接收与可逆状态

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| IID 数学初冻 | 19,394 / 219 | 4e21b937639e5907fb565b0855b86d223612b739 | 1d4fedd63b1c574e7c632662fbeeedb12889b8bae7137d59b633e8e86c9dd8e9 |
| native 接收状态版 | 20,454 / 219 | 615582b90d2eca18aeb209d320f37ee351b6e65c | 7fb8cb5d5304b2efb165529e6be5dcc2a7ab5e075a38f301b4eea0019add225d |
| 唯一完整 IID 独审 | 29,536 / 320 | e85bd4d8aff1e372b6948b4fdc75642c43cfdbd8 | 059445adb4663b2174c4676ab77038a34aa573c4c7b271c7ffac50264c4ee452 |

root 提供六半边构造和基数接口；native 提供 tangent 凹性、实际有限／无限律、IT 合成与容量阻碍。两者均不能提供 IID 独审票。reviewer b24 此前审查 IT、整合旧导航，没有贡献 IID 的数学；其非贡献者身份及非盲审说明在审票内明确。旧 IT 票、两位作者接收及本次文档整合均不另计 IID 票。

native 实际全文读取当前审票 LF1–165、166–320，即 Sections 1–14；root 另读初冻 LF1–120、121–219 和审票 LF1–160、161–320。两位均接受所有 normalized-law、六半边边界、Jensen 独立性、固定源限序、原 record 输入、阈值／幅度、cardinality-only、ordinary capacity、global containment 及来源读深限制，无数学修订。

仅 LF3、LF219 两个状态段改变，增加 1,060 bytes、LF 不变。整理者全文读过初冻、canonical、审票和 exact old/new，已亲自反向替换，逐字节恢复初冻及其全部身份。[来源账](../input/batch28-source.json)永久保存精确两段，不依赖 scratch 继续存在。临时 status diff 为 6,177 bytes / 82 LF，blob dd0897cad0684d65a8b95fa6407b89d90be2095f，SHA256 50a49b19fc705415b4c50e81ccb8e641d8c63a5da7619a9c0bd145832c450bbc。root 数学接收当前实际记录为 1,252 bytes / 21 LF，blob c94e04b953caa7a148fed608a053e8170f236c03、SHA256 78dad531a16d140bbc8be40ce81ce8ffdb36269f71f81e802b966e3920e17dff；整理者已完整读回，记录另含 root 对全部 82 LF status diff 的阅读与独立逆向核验，内容不替代 native 自己的接收。

## 3. 直接来源及各自实际阅读

| 来源 | 精确身份与角色 | native 作者本人 | root 贡献者本人 | 唯一 reviewer b24 本人 | 当前整理者本人 |
|---|---|---|---|---|---|
| [IT26](../work/native-temperature-response.md) | commit 2fd24faa576655fa8f5a339dbb06c2e4ee870736；21,602 bytes / 290 LF；blob 45a20db26c280f154ae5a694d0a7eafa8b69ae7d。IID3–5、15–16 的同源温度界与正 \(D_*\) | 形成 IT，先前完整初冻 290 LF 与独审 298 LF，接受状态修订；本次记录 immutable plugin 核查 | 先前 IT 整合已报告完整初冻 290 LF 与独审 298 LF；本次 IID 接收不被改写成又一次 IT 全读 | 此前完整独审 IT；本次重新全读 canonical LF1–160、161–290 | 本次全读 canonical 290 LF；首次长回显的中段省略已由 LF75–240 完整补读恢复 |
| [NCO22](../work/native-capacity-next.md) | commit 70b71b85b207307ffb5df0e468de5aba52c4839e；37,756 bytes / 462 LF；blob bf5f42cc22f1237ab6aac4946ca192d583b8768f。原 native law、NCO18–22 和 ordinary probe | 本次新读 LF1–100、170–255，含全部采用的 finite confinement 与既有 record-limit 接口 | 先前全读 462 LF；本次新读 LF1–41、196–246 | 本次全读 LF1–235、236–462，共 462 LF | 先前完整 462 LF；本次新读 LF1–100、170–255 |

完整 SHA256、固定 URL 和各人远端核查界限见来源账。作者当前记录的 immutable plugin 核查属于作者；reviewer b24 明确只作当前本地 identity 核准，不声称新的远端回读；整理者本次也没有重做这两项远端获取。当前完整 IT 阅读不升级为 DSS/CJN 整篇新 proof audit，NCO 阅读不升级为 NSR complete-record／VO/GO／infrared 或 interlacement-paper 祖先全读。

OC scratch 是 native 的形成 provenance；整理者此前完整读过其 116 LF，但其 parity 与 hypothetical comparison 部分不是 IID 输入。CDG peer 文件是 native 报告的 bounded overlap read，不是本定理前提；reviewer／整理者均未把该 overlap 或其祖先转作已新审证明。后续 parity 证书不进入本批。各 unit 地位平等，按实际假设、推导与来源采用。

## 4. 整合、前批凭据与未闭合目标

整理者只写本批报告、来源账和本采用范围；没有改主稿、审票、导航、peer 或远端。交接前逐份全文读回并给出冻结身份；root 已另行实际全文读取三份新文档共 480 LF 和三份导航全部新增块并接受其范围；这没有借用先前主稿或审票的阅读，也不增加独审票。这些身份、JSON、链接及可逆检查是 bookkeeping，不是数学证据。

[第 27 批实际 receipt](../output/publication-batch-27.json)的 19 LF 已全文读取：895 bytes，blob 79f938988b7b200deed9332d95efd4245a53eb76，SHA256 ee93a58f7f30e3d7c22e758d91450656e230838ebbc2baa55fce66af651dc984。其 commit 为 6b7e5da0cef605f91d518621e50f480cf9ab9e24，parent eeae4e81405a754d0312424f293e7496583c1cb0；提交 2026-10-12 18:32:05 UTC、main 回读 18:34:23 UTC；10 个变更文件／428,599 bytes，400 owned files，全部 13 个 peer 子树和共享项保留。这里只核准 root 的真实既成凭据，没有声称整理者本人重做远端验证。

**第 28 批发布 pending。** 全格 containment 障碍不等于排除某个源方差比较；iid cardinality 界不等于正 native weighted-capacity 幅度。实际 correlated-obstacle 方差下降、临界幂／幅度输入、全实网格场与 Schwartz 矩、非高斯性、完整 scalar OS/clustering、离对角正则性、规定两点归一化及全有限像 Möbius/SCT 原题仍为 OPEN。
