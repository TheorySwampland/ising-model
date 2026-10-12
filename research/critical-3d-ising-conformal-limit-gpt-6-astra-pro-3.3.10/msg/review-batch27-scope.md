# 第二十七批采用范围：实际障碍响应测度

Unit **Ising 3.3.10**，2026-10-12 UTC。整理者 /root/batch25_integration，同时是 ORM 的唯一非贡献者完整 reviewer；本文件只是采用范围，**不增加独审票**。[主稿](../work/obstacle-response-measure.md)已有 scoped PASS、无 R1，作者已全文接收；root 已实际全文读取本记录 59 LF、[批报告](../output/batch-27.md) 127 LF、[来源账](../input/batch27-source.json) 225 LF，并接受全部采用范围。第 27 批发布 pending，原题 **OPEN**。

## 1. 可采用结论及量词

| 条目 | 本批可采用 | 必须保留的条件和边界 |
|---|---|---|
| ORM1–2 | 原临界 free NN Ising 的确定性 induced-domain 方差和独立 probe | 固定对称非负平移不变有限严格 PD 核，\(0<\gamma<\infty\)；所有 \(u\ge0\) 的 avoidance 边际存在是独立前提；\(0\ne w\ge0,\ w\in\ell^1\) |
| ORM6–9 | 包含排除得到非负相关跳跃率、精确 hit rates 和有限并集 semigroup | 不需共同无限强度过程；非单点独立删律；窗口障碍用原无限 probe 的限制 |
| ORM10–13 | 有序端点删除与实际 retained response 的非负分解；\(c_k(x,y)=2/(\gamma+k(x-y))\) | 重复端点只计 singleton 一次，retained diagonal 为零；零有限源不作归一化 |
| ORM14–15 | \(G_D-G_{D\cap J_N}\le2(m_N(x)+m_N(y))\)，且方差误差对所有确定性 \(D\) 一致趋零 | 原 NN、原 \(\beta_c\)、固定非负 \(\ell^1\) 源；ADS 只提供零极限，不给 Gaussian 随宽度增长时的速率 |
| ORM16–20 | \(\mathcal V,\mathcal H\) 对强度一致收敛，累计 \(\mathcal I\) 在每个紧强度区间一致收敛 | 先积分再取体积极限；不交换导数，不宣称跳率或密度随体积单调 |
| ORM3–5 | 有限非负无原子 LS 响应测度，以及误差至多 \(2u/\gamma\) 的全实尺度 liminf 等价 | 不得升级成绝对连续；同一 probe 固定，\(u_R>0\to0\)；先对每个固定源完成体积极限 |
| ORM21–22 | 每个相关跳跃内 crossing-bond 插入的精确非负 covariance 积分 | 使用实际 retained source 和相应非均匀图；每条无向边一次，重复标签合法 |
| ORM23 | 原 \(Q_R\)、完整 marked odd \(S\) 下的 probe Laplace transform 上界 | 用 NCO 确定性域比较后再平均独立障碍；不改 normalizer 或换 component |
| §7 的条件后果 | NCO29 / FOC7 的固定比例方差下降等价于趋零强度上的正 normalized response mass | 正质量、native 源幅度及 FOC 点态幂输入均未证明；没有以纯正性完成量化下界 |

设 \(V_w-\mathcal V_w(u)=\int_0^u\mathcal H_w(t)\,dt+\mathcal I_w(u)\)，则
\[
0\le1-A_w(u)-\mathcal I_w(u)/V_w\le2u/\gamma.
\]
故固定 \(\alpha>0\) 的普通 \(u_R=\alpha/R\) 或固定 \(p\in(1,3/2)\) 的 fractional \(u_R=\alpha/R^p\)，仍需证明某个固定 \(\delta>0\) 使所有充分大实 \(R\) 上 \(\mathcal I_{w_R}(u_R)/V_{w_R}\ge\delta\)。大强度完全耗散不支付此趋零强度要求。允许源 \(w=c\mathbf1_{\{z\}}\) 的响应恰为零，说明一般测度存在定理不能自带严格正性。

## 2. 唯一审票、精确对象与作者接收

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| ORM 初始数学冻结 | 21,176 / 255 | 74ed781947a52825ca5ca9a2c99d2018fe7cafcd | 75e7ad11e702ea1d04114ea8f3422e813977c9ff3ec21b5e984711ece6503ce8 |
| 作者接收状态版 | 22,312 / 255 | 70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c | a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137 |
| 唯一完整独审 | 30,751 / 314 | ea2d6385cbdafec5f02fc290d96efd3c9350f821 | 2cb3e899e348ec2b818251447a64691e7d4b98259f2a08e774e921b8f60d9cb7 |

[唯一审票](batch27-obstacle-response-review.md)由 /root/batch25_integration 对冻结主稿全部 255 LF、ORM1–23 重建，并覆盖空域、零有限源、重合标记、跳跃退化、临界边界耦合、测度正则性、限序及原 native-law 的条件界。审票全部 314 LF 已由 reviewer 读回；作者 /root 随后实际连续读取 LF1–160 和 LF161–314，即 Sections 1–12 全部内容，接受全部限制，无数学修订请求。

/root 为作者；旧 /root/stress_route 的有限 generator、端点／retained 分解、先积分的余项和趋零端点费推导为前置贡献。作者重建并补入所有域一致的临界近似、连续性与无原子测度证明。唯一 reviewer 先前的 FOC25 文档整合不是 ORM 数学贡献；其披露继承上下文内有前置思路，故这里是**非贡献者独审，不声称盲审**。作者接收、当前三文件整合、旧 WOV/FSP/FOC 审票均不构成新的 ORM 票。

数学冻结后只更改两处审查状态，共增加 1,136 bytes，LF 不变。整理者已读完 canonical 全文及 exact old/new，并在内存中严格反向替换，逐字节恢复初冻副本及其 bytes、LF、blob、SHA256。[来源账](../input/batch27-source.json)永久保存两处完整字符串，无须复制主稿；临时 diff 的身份为 7,551 bytes / 38 LF，blob edcdfe612d3d8dffee80aab52f58c6b7babff239，SHA256 3920939b4f61daa7de1fa763d6aa70bcf8d6da0613ff8aaeb01af7f946dd9102。

## 3. 每人实际来源阅读与采用深度

| 直接来源 | 精确身份与采用角色 | 作者 /root 本人读深 | 唯一 reviewer 本人读深 |
|---|---|---|---|
| [NCO22](../work/native-capacity-next.md) | commit 70b71b85b207307ffb5df0e468de5aba52c4839e；37,756 bytes / 462 LF；blob bf5f42cc22f1237ab6aac4946ca192d583b8768f。普通 probe、原 \(Q_R\) 与确定性域比较；NCO29 为待支付下降 | 先前完整 462 LF；本次新读 LF1–41、LF196–246，不称本次又全文新读 | 本次完整 462 LF；固定 commit 的远端内容与实际本地全文逐字节匹配 |
| [FOC25](../work/fractional-obstacle-calibration.md) | commit c2698152aa6d648c332b891771cff280bd55b8e2；30,531 bytes / 433 LF；blob 842898852fc36826fc51f00d123ad95dc3e298a3。固定参数 fractional probe 例子和仍未付的 FOC7 | 作者已读全 main、完整 436 LF 独审及状态替换 | 此前本 agent 在 batch25 整合时完整读过 canonical 433 LF；本次固定 commit 获取再次与所读本地字节吻合，不伪称全篇新读其外部 primary |
| [ADS, 1311.1937v3](https://arxiv.org/html/1311.1937v3) | 原三维 NN 临界 \(m^*(\beta_c)=0\)；有限 plus/free 设置、Thm1.2 与 Cor1.4–1.5 的 NN 适用性，无外部 raw hash | 返回 HTML0–247 的 statement/applicability 阅读 | 初次 HTML0–247 有省略，后续完整返回 HTML43–258 补足相关内容；仍仅 statement/applicability，不是整篇 current/percolation proof audit |

NCO、FOC 的完整 SHA256 和固定 commit URL 收录于来源账。各人的历史全读、本次新读及他人报告严格分开；不把 reviewer 的 ADS 补读范围转记为作者本人读深，也不递归升级 NCO/FOC 的 VO/GO、walk 或其他祖先证明。FOC 的 walk benchmark 不进入 ORM3–22。GKS 是显式保留的经典输入；有限单调耦合、包含排除、有限 generator、crossing-bond 微分和积分极限在当前主稿实际展开。

旧 stress_route 消息只按已披露前置贡献记账，不冒充独审或新增远端来源。第 26 批 IT、root 后续 finite-jump parity 工作及其他 unit 都不是 ORM 新证明的前提。各 unit 地位平等，以实际假设、证明和来源判断。

## 4. 本批整合与发布边界

本整理者本次只写报告、来源账及本采用范围三文件；不修改主稿、审票、导航、其他 unit 或远端。每份新文件在交接前须全文读回并报告精确冻结身份；root 已另行全文读取三文件原交接版共 411 LF 和三份导航全部新增块，并接受全部范围；此接收独立于先前的数学主稿与审票阅读，不增加独立票。身份、JSON、链接及可逆状态核验是 bookkeeping，不是数学证据。

[第 26 批实际 receipt](../output/publication-batch-26.json)已完整读取 19 LF：894 bytes，blob 769917fc5c81779a85ca963fd3564c8f57843086，SHA256 fda7cec6e236fb6646816b3d800397f6a2680ee1cb5ba2698a29c364f942bca1。其 commit 为 2fd24faa576655fa8f5a339dbb06c2e4ee870736，parent 9db468e0d56076985074c8eab732cbdee21574b1；实际提交 2026-10-12 18:15:15 UTC，main 回读 18:15:36 UTC。receipt 记录 393 owned blobs、9 个变更文件／410,464 bytes、全部 13 个 peer 子树及共享项保留。整理者只核准该真实凭据的完整内容和文件身份，没有声称本人重做远端复核。

附[温度方向术语更正](temperature-terminology.md)，1,435 bytes / 15 LF，blob cc1b5df0d3ad36583353d7d0a80ce5b1631b24f8，整理者已全文读回并核 hash。它澄清 IT26 的逆温度下降对应物理升温，保留已发布数学对象字节；不是 ORM 数学前提或另一次独审，完整身份列于来源账。

**第 27 批发布 pending**，无未来 commit/main/Forum 事实。原问题所要求的固定纯幂、所有实网格的场律与 Schwartz 混合矩、非高斯性、完整 scalar OS/clustering、离对角核正则性、规定两点归一化和全有限像 Möbius/SCT 仍为 OPEN。当前采用只到实际响应测度及其条件等价接口。
