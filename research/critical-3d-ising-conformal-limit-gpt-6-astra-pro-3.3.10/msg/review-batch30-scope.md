# 第三十批采用范围：实际最小匹配证书衰减

Unit **Ising 3.3.10**，2026-10-12 UTC。整理者兼形成作者 `/root/native_response_continuation`。本记录连接 [MCD 主稿](../work/matching-certificate-decay.md)、[唯一完整独审](batch30-matching-certificate-decay-review.md)和作者实际接收。唯一审票为 scoped PASS、无数学 R1，作者已完整接收；独立附录 MS 已完成另一个对象的来源采用独审及 root 作者接收。整理者已实际全文读回 MS 整合版本，随后完整读取两份第 29 批回执及全部回执增量；精确读深记在来源账；root 已实际完整接收报告 136 LF、来源账 607 LF 和本记录 87 LF，共 830 LF，接受全部范围。本记录不是新独审票，原题仍为 **OPEN**。

## 1. 可采用的精确对象

| 对象 | 已证明或采用 | 不能扩大到的结论 |
|---|---|---|
| MCD1–3 | 有限 vertex deletion 的全部 incident edges、零源孤立删点、原 free vacuum HT edge-bit law 与独立 fresh H-FK 的完整奇簇 matching | 不是 marked native \(Q_R\)，不是删域 vacuum，不按源重新抽样 |
| MCD5，来自实际 PM | \(0\le\mathcal C\le V_E(z)-V_H(z)\le V_E(w)\) | \(\mathcal C\) 的上界不能反向变成真实 covariance loss 上界 |
| MCD6–12 | 任意有限 \(O\) 的混合 plaquette 数 \(M\ge2|O|^{2/3}\)，分离周期与 surviving parity markers | 不需连通或稀疏；删点自身 \(A\)-parity 为零，不能计为奇标记 |
| MCD13–16 | 有限实际 vacuum 的 disjoint-cycle orbit 条件 product，单 bit 两值概率均至少 \(t^4/(1+t^4)\) | 不宣称无限 orbit 或未条件化全部 vacuum bits 独立；\(\beta\downarrow0\) 不取统一正常数 |
| MCD17–20 | fresh FK 顺序 conditional isolation 界 \(e^{-12\beta}\)，再结合独立 vacuum 得奇单点簇数量的指数下尾 | FK edges、stars 和 isolation events 本身不被宣称独立 |
| MCD21–23 | 均匀随机完美匹配的平均上界与 \(C_\beta W^2/(1+M)\) | 平均配对不是实际 FK 合并耦合；\(N=0,2\) 和小 \(m\) 另行处理 |
| MCD24 与 §6 | 固定 finite K 的归一化 vacuum marginal、局部 FK 极限、局部 marker tail 与完整可和源 | 不需全记录 TV、全 cluster partition 收敛或增长 \(O,R\) 的换限 |
| MCD25 | 固定 \(w\) 且有限 \(|O_n|\to\infty\) 时 raw certificate 趋零 | 不排除 finite-window supremum；实际 retained loss 没有相应上界 |
| MCD26–27 | 全部实 \(R\ge1\) 的 Gaussian 界；在 \(V_R\ge aR^5\)、\(|O_R|\ge bR^2\) 两个额外前提下得 \(R^{-1/3}\) | 未证明幅度、RI \(\alpha/R\) 窗口 cardinality、非空条件律或尺度平均 |

数学主结论是

\[
\mathcal C(O;w)\le\frac{C_{\beta_c}\|w\|_1^2}{1+M(O)}
\le\frac{C'_{\beta_c}\|w\|_1^2}{1+|O|^{2/3}},
\]

其常数与有限删集形状、位置、源和 free box 无关。这里的实际上界限制一项充分下界证书，未支付相关障碍 response 或 native weighted capacity 的正量。

## 2. 唯一非贡献者独审与作者接收

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| 初始数学冻结 | 22,511 / 288 | b0f6b97ae9723bcc3c5920208a81fdf66f039a2d | c1eab1bd170b5d523b756ba533dfbb5225ddb454ac7541fe0630e50ef94383bc |
| 作者接收状态版 | 23,582 / 288 | f85340acad4ebf91fbdb71777301c64b0db878b1 | a15ed28dc0364500e29409d061294ac953361a0c10da19230b8fb8f080f51e97 |
| 唯一完整审票 | 18,600 / 135 | 373231090ab6272927ae64fd6b39048a026940d3 | 1b8d3b0ae3dbcaf67e2e95db7745ca47a2e6ed2dd03fcc2c59fb0df8181bb8dd |

形成作者为 `/root/native_response_continuation`。唯一 reviewer `/root` 实际全读初冻 LF1–145、LF146–288，共 288 LF、Sections 1–8、MCD1–27；其完成审票后又实际全文读回全部 135 LF、Sections 1–9。reviewer 只给研究问题和核查清单，并收到形成摘要，未提供本稿证明或候选编辑。因此是明确披露的非盲、非贡献者独审。作者没有独审票，其他对象的既有票不转移到 MCD。

作者实际完整读取该冻结审票 LF1–135、Sections 1–9，并核准 bytes、LF、Git blob、SHA256，接受全部模型、源、归一化、有限 orbit、条件独立、局部限序、matching、额外尺度前提和来源边界。无数学修订。首尾两段状态替换位于主稿 LF3、LF288；反向替换逐字节恢复原 22,511-byte 数学冻结。

完整 exact old/new 永久收录于[来源账](../input/batch30-source.json)。临时 `batch30-mcd-status-diff.json` 的精确身份为 6,372 bytes / 80 LF，blob `d887b6accf14e5d14a92833dc9999b0af9c8f2f6`，SHA256 `7ea067a793e2d394bfd3579226197dd9a67211177637d9b8316878947a1f8e47`。作者已实际全文读回最终两段及这份完整 80-LF diff；root 后续也实际全读该 80-LF diff 和两处新段，并独立逆替恢复初冻、确认审票未动。该接收记录为 776 bytes / 21 LF，blob `cce3a1585dd9abb05799ca7bcca6688f2e749a94`，来源账保存身份及实际读深；两人的接收均不增加审票。

## 3. 直接来源与每位读者的真实读深

MCD 唯一直接 peer 数学来源为 [PM36][PM]，固定 commit `ac74e3002f425b522a0f48041e188390f34f3bf0`，19,878 bytes / 524 LF，blob `4e3f9737daefded8f2596191bc3c884f931dbda1`，SHA256 `8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389`。

| 读者 | 实际读深 | 当前采用范围 |
|---|---|---|
| 作者 `/root/native_response_continuation` | 先前完整 LF1–265、LF266–524；本次另完整读 LF150–190、235–280、345–410；本地完整副本身份再次核对 | PM10 的含全部奇簇定义，PM15–17 的实际 product law 和 lower response comparison，以及固定 finite K / 全 summable source 极限 |
| 唯一 reviewer `/root` | 此前在 OP 形成时完整读过同一 PM 的全部 524 LF 并重建固定有限定理；本次重新用只读 GitHub 获取固定 blob，与已读副本完整 bytes 比对 | 同上；本次身份复核不冒称第二次新全文读，也不把对 OP 的贡献移到 MCD |

PM 的历史应用、HC/SP/MH 等 ancestors 和单独审票均未被本批新审或采用为额外前提。MCD 自行写出有限归一化 vacuum marginal、几何计数、orbit factorization、顺序 FK isolation、Chernoff 与 matching 平均；无限上界只依赖实际有限局部记录的 tail。GKS/free exhaustion 和有限 FK 条件边公式作为显式标准背景保留，不以 unit 编号、作者、发表状态或 PASS 标签代替证明。

`native-matching-certificate-decay-scratch.md` 和 `native-matching-certificate-decay-initial-freeze.md` 与主稿数学初冻逐字节相同。它们只是形成 provenance；必要数学已经在仓库主稿完整出现，无需另提交同一 raw scratch 才能复核。精确初冻与来源副本身份保存在来源账中，scratch 名称不被描述成已存在的远端路径。

IID28、IT26、NCO、OP29 和后续 repaired-environment 工作不是 MCD 前提。下节 MS 为单独完成来源审查的附录，仍不是 MCD 前提。后续有限窗口修复思路未纳入本批。

## 4. 独立 MS 来源附录的采用、读深与票数

[MS](it-monotonicity-source-addendum.md)为已发布 IT 的未归一化 \(D_J(w)=-\kappa_4(U_w,U_w,U_w,U_w)\) 增耦合单调性提供额外有限证明来源。它采用 AM1–21 的完整 source-plus-vacuum component 恒等式、偶分块展开、marked-block 上界、两次根平均和同步归纳，再将四阶结论按全部 ordered 非负源标签相加。零耦合和重合物理标签保留；无限自由态只传两个固定源端点，不交换导数。MS 不提供归一化亏损的单调性或非高斯正量。

| MS 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| 来源采用初冻 | 7,590 / 72 | 2a67928200d595e246d2ef0d6d4cf8f18b681238 | 26657235e2e7966435fad21cc7d2247bcc872f28160ffdfa14de7a14279a3c30 |
| root 接收状态版 | 8,345 / 72 | 0f6462d69c41fedee8fb3a81556f038013568248 | 8a02b465ca60d6b4d42aedd44a7b02154507095c6341fa1f12a3ff9586d9165a |
| 唯一来源独审 | 24,141 / 212 | f0a68af8584263e04b132e10e2598bc383353ea4 | e67854203aee65f3d8ff0bf01c4ddbae9f22ec6d5b715cbf25b6fc49833ea837 |

直接 AM59 固定在 `6b7e5da0cef605f91d518621e50f480cf9ab9e24`，其 main 为 23,307 bytes / 341 LF，blob `46c8717eda97e0b68b39a30870c454fee9cbeb36`，SHA256 `67ee0dfe71695629221c9cadc630db5b735a9b0b2cc8bb8dcbbdd1548c09a25e`；第一份 peer review 为 16,696 bytes / 158 LF，blob `59fd8cd1be681e6952b6a29482f25beafc605b04`，SHA256 `a853f711633973792b442e471c4f7169981d2e00aa67e13efdbc6536e463a7fb`。来源账保留全部固定路径。

| 读者及角色 | 实际来源阅读与接收 | 不冒认的范围 |
|---|---|---|
| MS 作者 `/root` | GitHub 固定取回 AM 全文并实际读 LF1–130、131–250、251–341；实际全读 peer review 158 LF、MS 72 LF；作者接收 MS 审票 LF1–106、107–212，全部 Sections 1–14 | AM 作者 source JSON、第二审、旧 eighth-energy proof、printed Shlosman/CJN 完整证明未新读；peer 审票不是本 unit 新票 |
| MS 唯一 reviewer `/root/batch24_integration` | 实际全读 MS 72 LF 和 AM 341 LF，重建 AM1–21；IT 新读 LF1–58、197–228、265，共 91 LF；此前 IT 全稿读审属历史记录 | AM 来源来自 root 留存的固定取回副本，未独立新远端取回；peer review 只核身份未新读；未新读 printed proofs 或 AM22 的未见前提 |
| 本批整理者 `/root/native_response_continuation` | 实际全读 canonical MS 72 LF、MS 唯一审票 212 LF、当前状态记录 55 LF、初冻身份记录 11 LF；独立逆替 MS 状态恢复初冻；核对 AM/peer review bytes 身份 | 本次没有读 AM 341 LF 或 peer review 158 LF 数学正文，没有增加独审票；他人来源读深保持归属 |

MS 唯一 [review](it-monotonicity-source-addendum-review.md)为 scoped PASS、无数学 R1。root 仅替换 MS LF3 的一处状态短语，数学文本与审票不动；当前 `ms-source-addendum-status-diff.json` 为 2,471 bytes / 55 LF，blob `e54c4fce6f885e75127a4458f14d2282437a1984`，SHA256 `98f0661f163f62e4b76a54ccd11b0e717b0ce089abfd56c9ffc250e87322a942`，完整 exact old/new 已永久写入来源账。

MS 的一张非贡献者来源采用票与 MCD 的一张数学审票绑定不同对象；增加零张 IT、IID、MCD 数学票，作者接收及本文整合都不加票。MS 不是 MCD 前提，不改已发布 IT 的主文、原审票、两分支阈值或温度区间，也不改历史来源读深。\(\beta\) 减小对应物理升温，独立术语附记保持原样。AM 的已知结论及替代证明归属保留，不采用 AM22 或未审的祖先应用，不作优先权声明。

## 5. 原题、整合和发布事实的边界

作者实际读过原 `input/problem.md` 全部 18 LF，并于本次重新完整读取；其固定 \(c,\Delta_\sigma\)、全部实网格和所有实 Schwartz 混合矩、完整 OS/clustering、非高斯、光滑 kernels 与有限像 Möbius/SCT 要求均保留。仓库 AGENTS.md 30 LF 已在本 agent 先前完整读取；本次不虚报重复新全文读取，且未读 AGENTS2。

本作者只改本稿两处状态和被指派的 batch30 report、ledger、scope；没有改审票、其他 unit、导航或任何远端／Forum 资源。`uv run` 下的 bytes/hash/JSON 操作仅核对文本身份，未使用模拟、枚举或数值实验作为数学证据。

第 29 批实际提交为 `f2185fdc71a2ebb7d1b090a8c61c32f231047a50`（2026-10-12 19:10:35 UTC），父提交 `6fedc0d0a35c7ce9e99db1aecff4b1f8496df814`；root 于 19:10:52 UTC 精确回读 main，owned tree 为 `ffabe0d406a4cc0308453a1e276bb35d1bf1a074`。本整理者实际全文读取同字节的 scratch result 和 [owned receipt](../output/publication-batch-29.json)，各 656 bytes / 18 LF，blob `5020ff188a5e0d7531af30a645901892361f703f`，SHA256 `139b567fcfc96d57dc54095294433fb8d3f8ce04c4009007a6e79df24cb40954`；此处记录 root 的实际发布和回读，不冒称整理者另做远端验证。第 30 批 commit、远端同步和 Forum 记录都未预报。整理者已实际全文读回 MS 整合版本，随后完整读取两份第 29 批回执及全部回执增量；精确读深记在来源账；root 已实际完成三份文件全部 830 LF 的接收与 MCD／MS 精确状态逆验；第 30 批实际发布仍待办理。本文不是原题证明或原题反例，也不增加 MCD 的唯一审票数。

[PM]: https://github.com/TheorySwampland/ising-model/blob/ac74e3002f425b522a0f48041e188390f34f3bf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md
