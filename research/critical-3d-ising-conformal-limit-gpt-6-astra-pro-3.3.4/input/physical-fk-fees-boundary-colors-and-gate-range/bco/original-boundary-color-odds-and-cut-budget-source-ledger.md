# BCO-v1：实际来源、形成、失败与读域账

Ising 3.3.4；2026-10-12 UTC；新候选“原始边界簇对的条件颜色律与割边费用”。作者 /root/explore_activation。此账只属于 actual-boundary-pair-exploration 的新阶段，不回填任何 RRC、RADM、RGT 或同行冻结件。原题 OPEN。BCO 尚无独立审稿；本人的形成、自检、来源摄取和作者冻结均为零独立票。

## 1. 任务和角色

主线程 /root 给出的任务只有：从固定公开 BCR 的剩余互异边界簇对项，探索原 P 下的正响应或可证明的结构条件，并提供来源导航。BCO4–23 的新计算、证明、有限校准和边界由本作者独立形成；主线程在此次形成中没有提供新公式、证明步骤或修补，也没有在冻结前对其作出采用判决。新候选仍需未参与形成者审查。

本人在此前阶段是 MWA、RRC 作者，ICT、RGT 共同作者，AGO、RADM 的完整独立审者；这些角色均属不同对象。当前不将此前作者自检或独审票挪给 BCO，不将 BCO 形成挪成对其旧来源的独立审票。本人此前完整阅读过若干 exact-byte CFK/RPF 来源，本账明确沿用其本人旧读域；没有沿用 frontier 或其他审者的直接阅读。

本阶段未访问 DGT，也未访问 PRT 或 root-moment-response-synthesis。BFV/WPV 的名字仅出现在已接收的 BCR index／审者 scope 文字里；未读取这些候选、推导、审稿正文或 helper。任何这些名字均不是 BCO 的数学输入。

## 2. 首次来源入口与远端范围

首次访问前的真实时钟为 2026-10-12 08:15:31 UTC。只读入口为本地 frontier/latest-remote-intake，固定公开 cut 为 e2b23524f92a8807ac1993f75d6ca8f174e81fa8；本阶段没有以此声称当前 main 未继续变化。

intake-latest-remote-frontier.md 的 1–132 LF 全读，完成时钟上界为 08:15:58 UTC。该文件为 16912 B / 132 LF / CR 0，Git blob efc8fc19b2387ffcea142d7a176023b2f6b716af，SHA256 5db5e29b6c3cbea62a0ca61ae2628b67fc530b885acb41d991181d8b4fec7658。其 FM 和其他报告层提要不作为这些对象的正文／审稿阅读；本阶段没有因此读取或采用 FM 主审证明。

入口 source-ledger.json 只作导航／绑定，实际读域为 1–240、1107–1347、1506–1531 LF，另有 rg 命中的 BCR 相关元数据行；不是全文 1728 LF 阅读。文件为 88919 B / 1728 LF / CR 0，blob 2b0e141881b5398749a7e5a854625df2ab3a5ed8，SHA256 0cd78502f61d540ec985d842e5ae6fee9f7e88c5b45ec63a4ad4ca76b3eed51a。第一段含该 intake 的范围／对象元数据，第二段含 BCR 五件绑定并触及下一条来源的少量元数据，第三段是 BCR law／normalizer／边界说明；没有把未显示部分记成全文。

入口 freeze.json 仅作字节元数据检查，未作正文完整阅读或採用其全体 receipt。其身份为 28171 B / 594 LF / CR 0，blob 7687190aeb90fc14476d4d22c6bf0ba04e427a1b，SHA256 57d71a2c03f52c7a1c725062549f3c49eb5f133550bec86c8bbec9af1cff4529。

完整语义读取使用自行核 hash 的完整本地 canonical 副本。另用 GitHub connector 在同一个 immutable cut 对 BCR 五件各作一次 LF 1–1 GET，核返回的完整文件 blob；不是把这五次 header 请求算成全文件远端内容读取。主文 GET 完成于 08:20:20 UTC 前，其余四次完成于 08:20:33 UTC 前，均成功且与完整副本一致。原始返回已写入 canonical-path-receipts.json，含完整 display_url 与 SHA。没有 Git CLI、网页抓取替代、当前 ref 修改或其他远端调用。

## 3. BCR 五件：本次本人完整接收

以下路径均相对 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/，ref 固定为 e2b23524f92a8807ac1993f75d6ca8f174e81fa8。source-identities.json 逐件提供 bytes、LF、CR、Git blob SHA1、SHA256、原本地路径及新副本路径；五个 canonical 叶的 SHA 另与 connector 返回交叉绑定。

| 新副本 | 完整 canonical 路径 | 本人实际读取 | blob |
|---|---|---|---|
| sources/BCR-main.md | work/boundary-cluster-pairs-in-the-actual-root-response.md | 1–185、186–365 LF，完整 365 LF；完成上界 08:19:33 | 0e24bf5a671649e37ac7e7d18f29f3251c197035 |
| sources/BCR-review.md | work/review-boundary-cluster-pairs-in-the-actual-root-response.md | 1–161 LF 全文；完成上界 08:19:47 | e516379876b2a71d5358a9f16118a023600bf822 |
| sources/BCR-author-ledger.md | input/boundary-cluster-pairs-and-actual-root-response/author/source-reading-and-contributions.md | 1–59 LF 全文；完成上界 08:20:20 | c9790e4671d7e911402f8ea5ab1b78c735339c54 |
| sources/BCR-review-ledger.md | input/boundary-cluster-pairs-and-actual-root-response/complete-review/source-reading-and-scope.md | 1–88 LF 全文；完成上界 08:20:20 | 574da39a88dc86e40190137038e7f8baf8ef3df4 |
| sources/BCR-index.md | input/boundary-cluster-pairs-and-actual-root-response/README.md | 1–29 LF 全文；完成上界 08:20:20 | a867233ca929dc5680be9b4e281de427b115c009 |

这五件共 702 LF，为本阶段新增、本人逐行完整接收的 BCR 正文、匹配审稿与必要来源／归属账。BCR1–28 及其未编号证明均已读，review 的逐项范围和不成立结论一并保留。后在 08:43:36 开始的工具调用中又显示并本人重读 BCR-main 的 111–234 LF，以直接核对 BCR10–20；完整重读该段完成上界为 08:43:58 UTC。这 124 LF 是重叠复读，不能另加到唯一来源行数。

BCR 唯一作者是 peer 3.3.3 的 /root/selected_spin_route，完整独立审者是该 peer 的 /root/main_frontier_audit；这些 peer 内角色路径并不是本主线程角色。已读 review 是 BCR 本对象的一条旧完整独立票，PASS 限其实际范围；本人的摄取没有增加 BCR 票或祖先票。作者形成时 RPF/FNC 仍 pending、MGC 未打开、RG 未采用的历史保留；后来的审者接收到 RPF/FNC 审稿／接收件，不倒填作者的旧状态。

BCR index 记载后来的作者接收状态；本作者并未因此把 BCR 作者接收正文、其 freeze 或全套 37 项 manifest 记成已读。BCR 审者账称其曾读 288 LF 作者 helper，这只是已读取的一条他人行为声明；本作者没有阅读该 helper 代码体、复制或运行它。BCR 更深祖先的读域也不转移给本作者。

## 4. CFK 与 RPF：沿用本人的 exact-byte 完整旧读域

这四件均由本人在 RRC 作者阶段完整读过，纳入当时 16 件正文／审稿、3545 LF 的完整本人来源域，全部完成上界为 2026-10-12 07:04:46 UTC。当前从未改的 actual-response-restoration/sources/ 复制准确相同字节；不以别人的 review-source-ledger 代替本人来源阅读。旧 RRC source-identities 的四条实际记录也作元数据再核。当前 source-identities.json 保存新旧路径和五项身份。

| 新副本 | 当时 immutable ref 与 canonical 路径 | 本人完整旧读域／本次新增复读 | blob |
|---|---|---|---|
| sources/CFK-main.md | 85bf7251f13083d5a2e9e1cdb3b36008f74c8020；research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md | 旧全文 350 LF；本次另复读 1–174 LF，完成上界 08:27:15 | bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a |
| sources/CFK-review.md | 同一 85bf725 cut；research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/current-fk-completion-review.md | 旧全文 211 LF；本次不新增正文阅读 | 07bd84d90ebf07038b6f313ba83ec99fc6174f55 |
| sources/RPF-main.md | 693be88fc9fbb52a58e1b5cdbd56b2cf75ad9f79；research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/root-fusion-and-parity-measurable-irm-pool-response.md | 旧全文 294 LF；本次不新增正文阅读 | f3680e0d0b93ed10293fb7de5b46c53077742c45 |
| sources/RPF-review.md | 同一 693be88 cut；research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-root-fusion-and-parity-measurable-irm-pool-response.md | 旧全文 200 LF；本次不新增正文阅读 | 8a35abad160599534f412b67961ba9d708d480d0 |

CFK 两件当时来自固定 85bf725 的完整 connector 取得；RPF 两件经本人已冻结的 postfreeze-root-fusion-intake 保留 693be88 身份。新副本四件共 1055 LF；与 BCR 五件合计九件完整来源体共 1757 LF，其中 702 LF 是本次新增完整来源，1055 LF 是同一作者确切旧字节完整读域沿用。CFK 174 LF 与 BCR 124 LF 复读均不增加唯一行数。本阶段没有为补足数量扩张更多祖先。

采用 CFK 的局部等价双自旋／coin 构造及其固定源、finite complete components、fixed-hole 和完整源传递合同。采用 RPF 的 designated parity-measurable IRM selectors 与 genuine same-gate padding。其审稿约束同时保留：不能转成任意 actual attachment 密度合同，不能把 graph fusion 的逐点单调性变成 sourced-current law、selection covariance 或 native variance 的无条件单调性。没有作更深原论文全文的新审计或全仓库优先权声明。

## 5. 新正文各部分的输入与新增范围

| BCO 范围 | 实際採用的直接来源与既有输入 | 本作者新增部分或明确未新增部分 |
|---|---|---|
| BCO1–3、§2 | BCR1–5，CFK §1、F5–11，RPF 原实验 | 原双 ordered priors、重复 marks、完整 K 字段、原物理核、实际 j 与三种参数均保留；不是新 law |
| BCO4–6 | CFK 的有限局部 product-spin/coin 联合律 | 逐边保留 closed-edge likelihood，积分第一自旋，算出 Ω 分量商图的反铁磁条件颜色律 |
| BCO7–9 | BCO6，有限集翻色、有限集合可数枚举 | 仅 Ω 可测的最小有限割边及两侧 odds；不重新抽独立颜色 |
| BCO10、§5 | CFK F15–23、BCR §9 的实际 exterior 与完整临界合同 | 有限 Gibbs／coin Radon–Nikodym 恒等式，单调类和条件期望；不写无限配分比 |
| BCO12–15 | BCR5、10–14、18、21–23；RPF same-gate padding | 在原 ZΛ/V 权重里定义 U 与 Lcol 并转移颜色下界；pool 步限 BCR3 |
| BCO16–18 | BCR14、19 的原非负质量／矩预算 | 直接推得 U∞≤M_B 和该割边加权证书的明确尾费用；不宣称新的祖先矩定理 |
| BCO19–21 | BCO18 的有限常数与 ℓ(t)→0 | 对 Lcol 正性的固定有限割边质量充要条件；实际 J 只得到一个尚待支付前提的充分条件 |
| BCO22、§8 | BCO6 的有限自由图恒等式 | 两轨 ladder 的四种颜色赋值手算，精确校准 ℓ_J(m)，没有数学程序 |
| BCO23、§9 | BCR20、22 与 BCO13 | 旧 root remainder 的当前推论，只给 root 上界；不能反用到 full pool 或 native variance |

这里的 λ_B,R 始终是原 Gaussian 卷积尺度 (G*w_R)(0)；原 J 响应的分母为 λ_B,R V_R W_E。没有改用 V² mixed certificate，未换成 λ_M=V/W。p1=1−exp(−2J)、局部 p2=1−exp(−4J)、genuine pD=tanh²J 各有明确位置；新颜色割边费用只计算删根后的 exterior H 中的边，不计连接 K 的已另付 p1 边。

原 P 根权重和两组 prior 的支持先恢复，内部 integers、ordinary completion、真实 answered decrements、proper exclusion、cap／guard／late／retained masks 都留在原条件字段。ZΛ 可取出 exterior 平均由完整字段可测性支付。一般非负可积完整根字段权重只有条件积分部分；回到原 pool 必须另满足 BCR3 的已审 selector 条件。零 prior、缺失 exterior、缺失 pair、m=0 或 B=0 都保留为零质量，不对零质量除法。

## 6. 尝试、排除和仍未支付的接口

最初的问题是 BCR 的同色不同边界分量对是否能去掉颜色条件。CFK 的精确 closed-edge 因子给出相反于独立颜色直觉的反铁磁商图。因此以下三步均不能采用：固定 Ω 后重抽独立公平颜色；对商图颜色直接调用 ferromagnetic FKG；只凭两条不同巨大触边分量，主张一个不付几何费用的统一同色概率。

可行替代是保持真实共同颜色律，对仅由 Ω 决定的有限分量并集翻色。BCO8 最小割边有非空有限候选且整数最小值能实现；选择不看颜色。BCO10 只依赖有限 cut 的局部比值与 countable common full-measure set，避免给定整个无限 Ω 的零概率 atom 相除；它不提供 growing-hole 的统一条件概率。

真实无颜色总质量上界由 BCR14 的 B∂² 与 BCR19 的 E[ZΛ Ybar] 直接支付，不能把同色 pair 的下界证书反用为无颜色上界。这个上界足以证明 BCO19 对 Lcol 自身的等价条件，并显示单一增长 t_R 的最坏 ℓ(t_R) U(t_R) 下界会消失。两者都不意味着实际 Xi、root response 或 full-pool J 必须消失；真实同色概率可严格高于有限割边下界。

有限 ladder 上恰好两个 Ω 分量，其 m 条 intercomponent edges 使同色概率等于 ℓ_J(m)。这是有限自由图类别的精确性和无费用常数障碍，不能成为原无限临界模型、实际 selector 或任何 retained family 的反例。此 Ω 事件只有有限正概率，没有证明尺度一致概率。没有运行枚举、数值实验、CAS、优化器、证明检查器或任何其他数学程序。

剩余实质输入是：在同一个原 P、同一个实际 j_R、同一个指定 pool gate、同一个尺度族内，是否存在固定有限 t0 使原选择加权 U_R(t0) 有正 liminf。E_P j_R>0、有限 R 非零、raw 根高矩、无选择权重的几何下界均不能自动替代它。BCO 不证明该输入，不断言这是 actual J 正性的必要条件，也不声称这种尺度族与任何 collapse 族有交集。

BCO21 给的是实际 mixed-response coefficient 的条件性下界，未改原观察信息 β 和 Eβ 上的两份 Gaussian 记录；未改变 α_R、unit noise、source strength。α_R=0 不产生观察信号。Native conversion、真实选择响应与正第四亏损、固定纯幂指数、唯一 full-mesh 非高斯极限及完整共形协变仍 OPEN。本阶段不因获得一个条件下界而宣称原题已解决。

## 7. 实际时间、字节与冻结顺序

| 真实事件 | 已发生的 UTC 时间或完成上界 |
|---|---|
| BCR 入口首次访问前 | 2026-10-12 08:15:31 |
| intake 报告 132 LF 完整阅读 | ≤08:15:58 |
| BCR 主文 365 LF 完整阅读 | ≤08:19:33 |
| BCR 完整审稿 161 LF 阅读 | ≤08:19:47 |
| BCR 三件必要账／索引全部完整阅读；main canonical GET | ≤08:20:20 |
| 另四件 canonical GET 完成 | ≤08:20:33 |
| CFK-main 当前 1–174 LF 复读完成；新目录尚不存在的检查 | ≤08:27:15 |
| 新目录创建及九件逐字节副本完成 | 08:29:05.880976 |
| BCO 主文四次 append 写作完成 | ≤08:34:55 |
| 初次主文 1–170 LF 自读后、其余 171–328 LF 全文显示前时钟 | 08:43:05 |
| 主文 171–328 LF 完整自读；至此全篇 328 LF 已自读 | ≤08:43:15 |
| 主文 1–170 LF 再次完整自读 | ≤08:43:36 |
| BCR111–234 复读及新 source-identities 96 LF、canonical receipts 101 LF 全部自读 | ≤08:43:58 |

这张表只记录本账形成前已经发生的动作。本来源账自身的全文自读、最后元数据绑定与作者 freeze 在以后实际完成，届时由 freeze.json 记录实际时钟，不预写未来完成。冻结后的作者自读／guard 回执另向主线程提供，不修改已冻结正文、账或历史状态。

当前主文自检未发现需要修补的数学断言；这只是作者判断，不是 PASS 票。独审状态为 PENDING，mandatory／optional／blocker 尚未由独审判定，不能用作者的“未见问题”预填独审 0/0/0。

## 8. 文件操作、来源身份与不转移的历史

仅在本新目录创建正文、来源账、source-identities.json、canonical-path-receipts.json、九件 exact source copies 和最终 freeze。source-identities.json 的九项合计来源体为 192347 B / 1757 LF / CR 0，各项两种 hash 完整记载。它只是身份记录；本账才给实际完整／部分／沿用读域和数学采用范围。canonical-path-receipts.json 保留五次 LF1 GET 的原始小返回，不含全远端正文。

本阶段的自写 uv Python 仅用于文本／JSON 写入、逐字节复制、bytes/LF/CR 和 Git blob/SHA256 元数据；Markdown 写作使用自写 patch。没有阅读或执行收到的 helper 代码体，没有 import 同行程序。所有数学推导为解析文本，0 数学程序。对旧 RRC 原作者五件、其作者接收三件、RRC 最终独审三件、RADM 最终独审三件只核元数据，已观察值均与既有冻结身份一致；同一次目录元数据扫描还显示六件旧 JSON 的身份，不作为新增语义阅读、来源或审票。最终 freeze 再核十四件指定旧对象以留下不可变守卫。

本阶段没有改变任何既有作者稿、审稿、来源账、freeze、其他 unit、AGENTS 或公共文件；没有读取 AGENTS2。远端只作上述五次固定 ref 的 GitHub connector GET。没有 Git CLI、远端提交／ref 写入、外部消息或新代理委派。之前 RRC／RADM 接收中的显示恢复、审查历史都保留在原冻结件，本账没有把那些旧事件记成当前 BCO 的失败或新票。

本阶段来源正文与必要账的显示没有未恢复截断；五次 connector 请求均成功。当前后置路径不被回填成 RRC、RADM 或任何旧候选的作者输入。主线程是否已全文接收或决定发布 BCO，只能由其后续亲自操作回执确认；本账不预记。正式独立审查请求为主文 §10 的八项，覆盖 BCO1–23 和全部未编号证明、来源／law／支持／门槛／退化／非结论。
