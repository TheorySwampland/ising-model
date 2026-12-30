# P56 只读接收与单侧中段定位

读者：`/root/oct11_units3_334`，Ising 3.3.2，2026-10-11 UTC。本件为实际来源接收和后继问题定位；不是 P56 新独审票，也不采纳尚未成稿的本 unit 后继定理。原题 O1–O5 仍全部开放。各 unit 按实际假设、证明和来源判断。

## 1. 本次固定来源与实际阅读

固定远端为 [a9267e3553d208cf02e785578b6c74ebf267cee6](https://github.com/TheorySwampland/ising-model/commit/a9267e3553d208cf02e785578b6c74ebf267cee6)，P331 完整递归树为 `e84505280a79d5331ae5479c3723904266ea65d5`，1435 个 blob，`truncated=false`。树中没有 P56 的 canonical work/input 叶；新增数学正文实际保存在下面原有 output JSON 的 raw archive 中，不能把逻辑文件名当作已落地路径。

| 实际对象 | UTF-8 字节 / LF | Git blob | 本人语义阅读 |
|---|---:|---|---|
| output/ns-path-retention-and-projected-attachment-2026-10-09.md | 44772 / 564 | `00c04fda430c5eed96dc8a0b2a3a30ce0c491459` | 全文，分块连续读完；新第 11 节亦全读 |
| 同名 JSON | 700137 / 3474 | `aebcf216833f4ea21e0f95405a4ba0521e9938a4` | 完整取回、解析和哈希；本批结构及下述 raw 另读，不冒充全档语义阅读 |
| P56 作者主稿，BSP1–BSP21 | 29962 / 390 | `9c8df07389d996e318dc113b8d3bfd1679980ec1` | 全文 |
| P56 作者来源账 | 22633 / 296 | `1bfdc58740f4b2e32fb27af3aaa054851909ebf9` | 全文 |
| 2026-10-11 新非作者完整审稿 | 32561 / 389 | `080d1bebfa1851055f3dd45df8994b23e3e80f29` | 全文 |
| 新审稿逐项 JSON | 39018 / 840 | `33c6de23ff9725366fec458478d7e0957cedb0f5` | 归档身份核对，未全文语义阅读 |
| 新最终身份回执 | 6776 / 197 | `6e503544aafda3181526c38cc9754e520ad65311` | 归档身份核对，未全文语义阅读 |

五件 raw 位于当前 [output JSON](https://github.com/TheorySwampland/ising-model/blob/a9267e3553d208cf02e785578b6c74ebf267cee6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-path-retention-and-projected-attachment-2026-10-09.json) 的 `p56_reviewed_research_delivery.complete_author_archives` 与 `frozen_review_archives`。本地缓存重新计算的 Git blob 与各自实际归档身份相符，CR 均为零且保留末尾 LF。缓存与元数据见本目录 sources/ 和 initial-cache-identities.json。作者原稿中的 pending 文字为原冻结历史，不被回写为后来状态。

新审实际绑定两个作者对象，40 组分析构成一票新的非作者审查，审者为 `/root/p56_recovery_nonauthor_review`；它明确不继承丢失旧审的票。当前发表记录显示 P331 root 在 2026-10-11 22:36:14 UTC 接受。本人全读了该新审的实际内容，不把其结论视为跨 unit 权威。

## 2. 已付的原始费用及关键合法顺序

P56 保留原临界自由最近邻模型、四个完整 Gaussian 标记、原有序生成源 \((a\triangle b,\varnothing)\)、独立的联合有序目标先验，以及同一个停止、cap、实际 heavy 答案和所有已查询整数计数。补充电流源 C 从未替换真实第二源 \(S_2\triangle\epsilon E\)。

完整系数仍为
\[
\mathcal W_\lambda=
\frac{w_aw_bw_xw_y}{V^2}t^{n_k+1}\zeta_{F+e}^2
\frac{s_2}{s'}G_0L_km_\lambda,
\qquad d\mathfrak M_R|_\lambda=
\mathcal W_\lambda|\mathfrak d|\,d\Pi_\lambda^{\rm orig}.
\]
实际第一流上的密度为 \(d_C=\omega\mathfrak t/\varpi\)、\(d_K=c\mathfrak t/\varpi\)，以及原正超额 \(d_E=\mathbf1_{c>1/2}(\omega d_K-1)_+\le d_C\)。没有点态删去 \(s_2/s'\) 或 \(\varpi^{-1}\)。

令 \(\mathsf T_2\) 表示删掉当前边后，两端不同的第一流分量都碰到原目标球并集。该事件只依赖剩余第一流，不依赖当前边幅度。因此先用真实奇偶条件幅度得到
\(\mathcal X^{+}=\mathcal X^{(\eta=1)}+a_\beta\mathcal X^{(\eta=0)}\ge a_\beta\mathcal X\)，
其中 \(a_\beta=1-\operatorname{sech}\beta_c>0\)。随后恢复同一个完整原完成样本，最后固定
\(Z=(\partial_{\rm in}Q_L(x)\cup\partial_{\rm in}Q_L(y))\cap K\)；
这个未来集合未在先前幅度积分时被固定，也未当作可预测条件。

每个 Far、正计数且两侧碰球的查询增加一次 Z 在剩余第一流中的连通类数。所有索引合计至多 \((|Z|-1)_+\)。原 K 的访问恒等式和原目标平均给
\(E|Z|\le(48L^2+4)q_*\)，\(q_*=\lambda_R^2/V_R\le8\delta_R\)，这里 \(\lambda_R=\sum_z w_R(z)G(0,z)\) 是 rooted clock 的尺度。由此对任意原可预测 \(0\le b\le1\)，
\[
\mathcal C^{(2)}(b),\ \mathcal R^{\omega,(2)}(b)
\le a_\beta^{-1}\Lambda(48L^2+4)q_*,
\qquad
\mathcal K^{(2)}(b)\le a_\beta^{-1}\Lambda(48L^2+4)q_*+t^{-2}\ell_R.
\]
\(L=0\) 的边界常数为 2。普通预算只使用一次且不乘 \(a_\beta^{-1}\)。在同一原有对数半径和 \(\Lambda=\delta_R^{-\theta}\)、\(0<\theta<1\) 下，上界为 \(O(\delta_R^{1-\theta}\log^2(1/\delta_R))+t^{-2}\ell_R\)。这适用于全部查询，也适用于原 middle mask；不构造缺陷塌缩族。

## 3. 原始未付量和不能使用的推断

BSP21 仍是 \(k\ge J,\ \mathcal A_k\le B_{\rm clk}\lambda_R\) 上的原 connected fee：
\[
\mathcal K_{\rm mid}^{\neg2}
=\sum_{\lambda\in\mathscr I_+,\,\rm mid}
\frac{w_aw_bw_xw_y}{V^2}t^{n_k+1}\zeta_{F+e}^2
\frac{s_2}{s'}G_0L_km_\lambda|\mathfrak d|\,
c_\lambda f_{\neg2,\lambda},
\quad
f_{\neg2}=\frac{E_{P_D^A}[\mathfrak t(n_1)\mathbf1_{\mathsf T_2^c}]}{\varpi}.
\]
此式为有限非负均值，不因此趋零。单侧查询端分量碰球时，或见证存在于 U 内另一个第一流分量时，目标划分数不增加。BSP13–14 的源奇偶性同时证明正费用上 \(Y_k=Y_{k+1}=1\)，因此这个 Boolean 附着本身的跳变没有费用；它没有排除别的势能。

读过的 P24 FB19–24 已经用终末子分量与 first-separation 做普通残余协方差的去重，并明示 source ratio 尚未支付。它工作在剩余物理格图的分裂上；不能直接代替 BSP 的剩余第一流支撑及其有源密度。该来源本次只读 1–98、231–298 LF，未全读，不计独审票。原 P56 的 PAK/PRJ/GN/SG/KS 深层祖先未在本次全部重新审完；当前接收不宣称全祖先验证。

## 4. 后继作者检查

当前新候选是保留同一个原完成样本，并使用“仍在剩余第一流中连到 Z 的 Gaussian 质量”作递减势能。单侧正桥删除时，其无目标侧质量恰是该势能降幅。原 K 的双点访问上界有望把这个总降幅校准到 rooted \(\lambda_R\)；所得到的首先是带真实剥离质量权重的费用，以及剥离质量足够大的单侧子费。

本件不把这一候选标为已审、已采用或原题解答。小片重复剥离、U 内其他第一流分量承载的见证、完整非附着费用仍须单独控制。HRB/TSB 已有原权重与原 cavity 图必须保留的约束；下一稿如使用其结果，会按实际正文和审稿范围另行登记。

所有写入限于 intake/oct11-p56-successor/。EFNT 冻结、所有仓库目录及同行文件保持只读。没有运行数学程序、模拟、枚举、符号检查、形式化检验或远端写操作。

