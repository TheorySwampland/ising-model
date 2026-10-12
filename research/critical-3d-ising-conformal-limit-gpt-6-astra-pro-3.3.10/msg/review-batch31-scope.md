# 第三十一批采用范围：局部实际响应下分量

Unit **Ising 3.3.10**，2026-10-12 UTC。本记录由形成作者兼文档整理者 `/root/batch25_integration` 撰写，连接 [LOR 主稿](../work/local-obstacle-response-floor.md)、[唯一完整审票](batch31-local-obstacle-response-review.md)、[报告](../output/batch-31.md)和[永久来源账](../input/batch31-source.json)。它不增加独审票。唯一非贡献者 `/root/native_response_continuation` 已完整独审、scoped PASS、无数学 R1；作者实际接收全部 235 LF、Sections 1–12，并仅更新两段状态。root 已实际全文接收初冻、两份初冻记录、完整审票与状态差异，并接收本批三文档全部 612 LF 和导航新增 117 LF。原题 **OPEN**。

## 1. 对象及不可扩大的范围

| 对象 | 已完整审查的精确结论 | 采用边界 |
|---|---|---|
| LOR1–6 | 原 NN Ising、固定非负可和源、ORM 实际探针及 \(d\mathcal I_w\ge c_\beta\kappa_k\mathcal L_e(w)e^{-uc_3}du\) | 不换源归一化；一般 \(\kappa_k\) 或源重叠允许为零；非零结论要求其乘积正 |
| LOR7–9，已有 PM18–20 | 当前图精确 FK density、direct-merge 公式及非负 outside reweighting | 单边公式给予 PM 既有来源署名；不主张 outside remainder 可忽略或反向比较 |
| LOR10–15 | 保留源固定为 \(w\mathbf1_C\)，逐中心两边恢复，度数六有限能量提供统一局部项 | 只恢复原 NN 边；各步分别正确归一化；B 内边后置；允许共用保留邻点、空集合和零源 |
| LOR16–19 | 真实相关 trace rates 的两容量之差与当前三点 avoidance 因子 | rates 不归一成概率；不假设独立删点；不另乘或漏掉容量总率 |
| LOR20–22 | 使用 ORM 的 \((2+2U/\gamma)E_N(w)\) 误差，先积分后固定源体积极限，得到 Borel 测度次序 | 不交换导数与极限，不称全响应测度 AC；残余 singular continuous 部分未排除 |
| LOR23–25 | 带 \(y\in[0,1]\) 约束的三点最小能量与 \(\kappa_k\) 显式式 | 中心负荷不可放行；\(d_k\le0\) 必须取中心荷零的分支 |
| LOR26–32 | ordinary 与每个固定 fractional probe 的 \(\kappa_k>0\) | 用真实 \(Q_sk=\delta_0\)、衰减及垂直正跳率；\(s=(3-p)/2\)，先 full-space fractionalization 后 killing；不取参数端点统一常数 |
| LOR33–35 | 原 cubic 有限 \(O_n\) 的实际 retained loss 有固定正下界，而 MCD raw certificate 趋零 | 只否定该 raw certificate 对全部此类损失的统一正比例控制；不是原题反例，MCD 不是前面下界的前提 |
| LOR36–37 | 所有实 Gaussian 尺度的局部重叠与当前显式 normalized floor 至多 \(c_\beta\kappa_k u\) | 该局部式在所需 \(u_R\to0\) 下趋零；不是实际响应上界；宏观 \(\delta\) 未付 |

原题要求固定纯幂归一化、全部实网格的非子列场律与所有实 Schwartz 混合矩、非高斯、完整 scalar OS/clustering、光滑 separated kernels 和有限像 Möbius/SCT 协变；本批未解除这些联合义务。

## 2. 作者、唯一 reviewer 与实际接收

初冻为 **30,767 bytes / 351 LF**，blob `b2c71d27ab26cc269eb4cf847e782b8d3cbc6485`，SHA256 `8a1872b9f9b7c90ea3232a1d4bd1eaf666f75073580e54ec1639b302172dc2ba`。作者实际最终全文读回 LF1–135、136–245、246–351，Sections 1–9 / LOR1–37；初冻副本逐字节一致。58-LF initial JSON 与 143-LF source JSON 也已完整读回，精确身份见来源账。

Root 只提出研究问题、收到声明及纲要，没有提供形成证明、反例、修补或候选编辑。后续 root 已实际完整读取初冻 351 LF 和两份初冻 JSON；首次组合输出的遗漏通过单独读 LF245–318 完整补齐，逐式接收其范围。这是整合接收，零独审票。

Native 在 root 指定其为预定 reviewer 前，收到过纲要及一个随后立即撤回的范围询问；native 明确确认未开展该研究，没有提供推导、建议、反例、修补或文字。这是披露的非盲 intake，不是 LOR 形成贡献。其既往 MCD 作者身份只属于直接来源，不能被写成本稿形成或另一张本稿审票。此前 ORM/OP 审票也不转移到 LOR。

唯一 reviewer 实际全读初冻 LF1–120、121–240、241–351，并完整读回自己的 235-LF 审票。该审票为 **28,601 bytes / 235 LF**，blob `c5bf7f1798f28f8fdf5f7f46a957ab9ea9186eec`，SHA256 `a8a4ab711a12d9c906c764cfe34e86a17ba5179de9f29027a8c0b780fc263e21`。作者随后实际读取 LF1–120、121–235，接受全篇 Sections 1–12 的每项范围，无数学修改。唯一完成票数为一，作者接收零新票。

主稿只在 LF3、345 更新状态；canonical 为 **32,107 bytes / 351 LF**，blob `4b119c649a2a581c4566d3314da767842c053fee`，SHA256 `98aab7574a852fb7a37f18e0990fa6e0f220140c9a73096e0b3e1c756f740064`。完整 whole-line exact old/new 永久收录于来源账，逆替逐字节恢复初冻，审票原字节未动。作者也实际全读两处新段及 71-LF `batch31-lor-status-diff.json`；该记录 6,459 bytes，blob `64434eae4335e280cb3905dbc3dfe1496f3df051`，SHA256 `e824b5c04e0ae58eebf75d659e466c20c8502e276f7d3046dd6326b963d7a95a`。root 对三文档全部 612 LF 和导航新增 117 LF 的实际接收已完成；原数学初冻精确逆验通过。

## 3. 直接来源与逐人实际读深

| 来源 | 作者实际新读与先前范围 | 唯一 reviewer 本次实际阅读 | 本稿用途 |
|---|---|---|---|
| PM36，peer 3.3.8，固定 commit ac74e3002f425b522a0f48041e188390f34f3bf0 | 先前完整 524 LF 和固定 GitHub bytes 比对；本次 LF265–320 | LF1–70、265–320；先前完整 524 LF 仍为历史阅读 | PM18–20 单边精确归一化与 direct-merge 下界；不递归 current/history ancestors |
| ORM27，commit 6b7e5da0cef605f91d518621e50f480cf9ab9e24 | 作者先前为其唯一 reviewer；本次完整 canonical 255 LF | 新读完整 LF1–255 并重建 operative 限序 | 有限 trace generator、实际 retained response、fixed-source integrated limit/error；ADS 仅保留既有 statement/applicability |
| NCO22，commit 70b71b85b207307ffb5df0e468de5aba52c4839e | 先前全文 462 LF；本次 LF53–67、251–311 | LF53–67、251–311，未新读全稿 | ordinary probe 生成元、非负荷容量和 avoidance normalization；不增 VO/GO/record 祖先读深 |
| FOC25，commit c2698152aa6d648c332b891771cff280bd55b8e2 | 先前整合完整 main/review；本次 LF1–110、147–176 | 连续 LF1–210、211–273；采用 FOC1/8–11/17–21，未新审整篇 walk benchmark | 固定参数、full-space generator、Green Fourier 式与已有 probe；LOR 自证所需衰减 |
| MCD30，canonical blob f85340acad4ebf91fbdb71777301c64b0db878b1 | 本次完整 288 LF；本次未重新完整读其独审 | LF1–78、222–268；先前为其形成作者并完整接收原独审，不给自己新增票 | 只用于 §7 的实际 raw matching 上界及形成动机；不是前面响应下界的前提 |

唯一 reviewer 的实际来源阅读来自其已完整接收的审票，不继承作者或 root 的读深。本次 reviewer 核对完整本地源字节，没有另做远端取回或打开新的 primary paper。Root 对初冻主稿和 source JSON 的全文接收也不被误写成五份源文的本次全文新读。各源 bytes、LF、blob、SHA256 集中保存在来源账，不以 unit 编号、作者或发表标签判断真假。

本来源账另记录已知的 MCD 第 30 批真实回执；LOR 初冻来源记录的历史 pending 是当时记录快照，不回写，也不据消息接收次序推断两个事件的先后时刻。MS/AM、IID、IT、OP 和其他未审后续候选不是本稿新增数学前提。无新外部 primary proof audit；ADS、CRSTV、Sznitman 读深不扩张。程序只用于文本/hash/JSON 核验，不作为数学证据。

## 4. 已发生的前批发布与当前边界

作者已完整读取同字节的 [owned 第 30 批回执](../output/publication-batch-30.json)与 scratch result，均为 **658 bytes / 19 LF**，blob `7d209bf257e6e9ed8b64dcc4f2fa51ed62450265`，SHA256 `5de9c892c23c43341c4641b1a144b3b7f3e576e1e5408f65336524220935dfcb`。它记录 root 于 19:27:09 UTC 提交 `c436a282bd67687ab5ae9d507c321c206772d59b`，parent `14485eb4a9f6020e73fadfcca4eed432d8e53a9d`，于 19:27:23 UTC 精确回读同一 main；420 owned blobs、11 changed paths、514,415 changed bytes，13 个其他 unit/shared tree 保留。本作者没有另做远端验证或提交。

第 31 批唯一独审及作者实际全文接收已完成；三文档及导航新块的 root 实际完整接收已完成，publication 仍 pending，不预报远端事件。Root 对数学初冻和初冻记录的完整接收已发生。本作者只编辑被指派的第 31 批三文档、主稿状态和相关 scratch；导航、审票、其他 unit 和远端各自保持其授权边界。本文不是独审票，也不宣称原题解决。
