# BCR 原实验与物理核：后置只读来源准备

Ising 3.3.4；准备者 `/root/explore_occupation`。这是 **source-only 接入，新增独审票 0、祖先票 0**，不是新研究候选，也不是对未交付候选的预审。AFN-v1 已先行冻结；此次不修改其任何对象。原始三维临界非高斯共形标度极限问题仍为 **OPEN**。

## 1. 本次确实读了什么

按 parent 指定的固定切点 `e2b23524f92a8807ac1993f75d6ca8f174e81fa8`，我亲自完整读取下列五件，共 **702 LF**。其中主文与完整独审合计 526 LF，作者账、审者账与证据入口合计 176 LF。主文 BCR1–28、全部未编号证明、条件字段、临界通行和非结论均在实际阅读范围内；没有继承 frontier 或 peer 审者的阅读。

| 本地精确副本 | Bytes / LF / CR | 固定正文 Git blob |
|---|---:|---|
| [BCR 主文](sources/bcr-main.md) | 32839 / 365 / 0 | `0e24bf5a671649e37ac7e7d18f29f3251c197035` |
| [BCR 完整独审](sources/bcr-review.md) | 25259 / 161 / 0 | `e516379876b2a71d5358a9f16118a023600bf822` |
| [作者完整来源与贡献账](sources/bcr-author-source-ledger.md) | 12549 / 59 / 0 | `c9790e4671d7e911402f8ea5ab1b78c735339c54` |
| [审者完整来源与范围账](sources/bcr-review-source-ledger.md) | 10201 / 88 / 0 | `574da39a88dc86e40190137038e7f8baf8ef3df4` |
| [原证据包入口](sources/bcr-evidence-index.md) | 3851 / 29 / 0 | `a867233ca929dc5680be9b4e281de427b115c009` |

我重新解析了五份既有 GitHub connector receipt，核对 repository、精确 ref、canonical path、base64 全正文和 blob，并逐字节核对原件与新副本。BCR 独审 LF9 直接绑定主文完整 SHA256/blob。另完整读取 71 LF 的既有 `canonical-source-bindings.json` 元数据：其 author/main 和 work/main 是同一 blob/字节数，raw complete-review 与 work/review 亦同。该别名记录是既有远端目录观察的元数据；没有另行获取或假装重读重复 raw 正文。本轮没有新 GET，也不认证移动中的 main 仍停在这个切点。

## 2. 原概率、selector 与三个信息字段

BCR 从两个独立的原 ordered prior 开始：生成 pair 为 `π_w(a,b)=w_a w_b G_ab/V`，目标 pair 仍是同一原 `π_w(x,y)`；初始 currents 分别是 `a△b` 源和真空。重复 physical marks、singleton 与全部正整数支撑保留。初始第二 current 真空不代表 live prefix 的真实第二残源为空。[BCR1–2；完整独审 §2]

后续 padding 只适用于原 RPF/LH/IRM 已指定的 whole-χ、minimum-hit selectors 及其已准许限制。其 `d_k` 是真实回答后的 loss decrement，包含原 `k<ν`、cap、guard、late、retained masks 与固定 corridor ceiling；不是 predictable compensator。辅助 hit future 已积分进 normalized prefix rate，不能据此替换原 future。零辅助分母分支仍为零。奇偶可测性是这些具体比例中共同 integer-magnitude 因子相消的结论，不扩展为任意 integer-predictable selector。[BCR3–4；完整独审 §2]

三个字段各自保留用途：coarse parity `ℋ_par` 用于已证 padding 及 FNC 条件平均；含 queried integers 的 β 是原 Gaussian 观察者的共同记录；完整 raw 根 K、两 current 的全部 internal integers、双零 boundary 和四 marks 组成较强解析字段 `𝒦`。BCR 在最后这个字段上逐步重建原查询、j 和池 E，因而 `Z=jW_E/λ` 可测。其条件恒等式可允许一般非负可积 `𝒦` 权重，并不扩展另一个字段上的 selector/padding 合同。[BCR2、4–5、23]

## 3. 外部双真空与颜色／核的边界

原外部双真空分解先固定 supported 的完整 K 数据 atom。内部源与两份 internal factorial weights 已固定，双零边界使外部 normalizer 成为 `Z_0(G\K)^2`；目标 marks 留在条件字段内。这才得到两份独立的原外部真空 law。平均后的几何依赖只剩 K，是完成上述条件化后的结论，不等于 j 从一开始只看 K 的形状。[BCR5、9；完整独审 §3]

| 核或条件描述 | 参数 | 来源的实际作用 |
|---|---|---|
| 原两-current 物理核在相同 overlap 色的跨边 | `1−exp(−2J)` | raw 分量公平 q，随后原跨边 coins；原 augmented 分量再取第一-spin signs。 |
| 外部 joint `(q,Ω)` 给定 overlap 的等价 colored-FK 描述 | `1−exp(−4J)` | 是原外部双真空核的等价条件描述；不能代替跨根边界的前一参数。 |
| FNC 对 actual 第一 current 的辅助普通 FK 加边 | `1−exp(−J)` | 第二 current 保留；coarse parity 条件与完整 integer 条件的边核不同。 |

BCR 的边界系数 `h_D=1−exp(−2J n_D^∂)` 保留真实外部 joint law。不同外部分量的附着只在固定该 joint data 和**同一个**根色后独立；根色平均使互异同色 pair 的系数为 `h_D h_D′/2`。不能换成两个独立根币的 1/4，也不能给定 Ω 后重抽独立外部颜色。[BCR6、10–12；完整独审 §3–4]

## 4. 已有来源结论及其未付部分

BCR13 将同一根响应拆成非负的根质量平方项、根质量乘外部附着质量的线性项，以及两个互异同色外部边界分量的 pair 质量。原 P 下的四个旧矩经来源注明的 GM/PPD/FCC/MPC 合同接入；原 natural density 的参考双副本独立性没有被移到 selected law。[BCR13、16–19]

来源 BCR20 对固定 B 支付前两项，误差在原 homogeneous critical Gaussian 的全部实 R 上为 `O(B R^(−1/6))`。这里 `λ_R=(G*w_R)(0)`，不是 FM 的 `V_R/W_R`；这些 Gaussian 估计也不是 deleted graph 或任意 finite box 的估计。该误差本身不需要 Binder collapse、正选择质量或正 response。若加 fixed gate，每项必须使用同一 gate；没有证明某个 gate 保留正 signal。[BCR15–20；完整独审 §5]

剩余 `Ξ_R` 保留原 `Z=jW_E/λ` 和真实外部 joint law 中的同色、互异、触根边界三项要求。其已证方向只是原 RPF 的充分响应下界。一个大接触分量不足以产生这个 pair 项；根路线证书衰减也不能反推 full pool `𝓙_R`、最优 Gaussian predictor 或 selected `U²` 的上界。观察者始终只取得 β 与原 E 上的两份 Gaussian records，没有 latent K、外部图、raw q 或 coins。[BCR21–23；完整独审 §6]

BCR24–25 在有限图真实源和中保留两 ordered pairs、全部内部 integers、实际 j 和 W_E。生成 prior 的 `G_ab` 只消一次 source normalizer，目标 prior 不改；外部求和留下两份 vacuum partition。临界表达使用真实 `E[Z|K]`，不写无限 partition quotient，也不依赖 finite-box cap equality 的连续性。正 `E j` 不能代替含 pool 与 boundary-pair 因子的联合积分下界。[BCR24–25；完整独审 §7]

与 FNC 的组合仍保留 signed comparison cost、非负辅助增益和非负删除误差。只有明示 fixed-B、fixed-corridor、`δ_R→0` 的族，旧删除预算才使相应差趋零；这不建立 cost 非负或任何正增益。有限四环校准仍是有限原合同的校准。[BCR26–28；完整独审 §8]

## 5. 完整组件通行与来源深度

BCR §9 先在固定 supported finite root/internal-count/zero-boundary/mark atom 上做条件分解。随后用 CFK/SP 的完整组件 localization 与固定 hole 的正概率双零条件化识别外部核，恢复有限跨边和 summable Gaussian 源，最后才令实 R 变化。这里依赖已明列的 complete-component/nonpercolation 祖先合同，不能缩写成裸 local-TV，也不产生对 growing random hole 的统一正条件概率或 source-uniform escape rate。[BCR §9；完整独审 §9]

本人的旧 CFK、SP/P21、RPF、FNC、PPD 主文及完整匹配审稿共十件、2556 LF，已在此前本人准备或 RGT 审查中完整读过。本次仅选读本人旧账中的这十个精确身份与真实时钟记录，并重新核字节；没有把它们算作本轮新全文，也没有继承 BCR 审者的 5500 LF、37 copied ancestors、134/327 检查或其他源域。旧对象仍绑定它们自己的此前固定 cut，不被自动改标为 e2b。BCR 的完整 37 项 source manifest 未在本轮获取，因此不宣称为其每个 nested copy 都建立了新的正典对应；正式候选若需要尚未亲读的直接依赖，将按实际需要另行读取。

## 6. 形成历史、票数与执行

BCR 唯一新证明作者为 peer 3.3.3 的 `/root/selected_spin_route`，完整独审者为该 peer 的 `/root/main_frontier_audit`。其 peer root 的方向／后披露范围询问与旧来源身份按原账保留，不与当前 parent 同名混同。作者形成期 RPF/FNC review 尚未收到的 pending 文本不回写；完整 BCR 审稿及审者账披露后来收到 FNC 完整审稿及更晚的作者接受。证据入口报道 BCR 的实际 scoped PASS 与作者接受；本轮只完整读取指定五件，不把未打开的 acceptance/freeze/发布映射全文计入自己范围。[作者账；审者账；证据入口]

本阶段实际首次时钟 **08:46:27 UTC**；首次 BCR 主文正文读取 **08:47:39.663730**，主文两段连续覆盖至 365 LF；完整审稿两段覆盖至 161 LF；两份账及入口分别全文读取。五件全部语义阅读完成于观察时钟 **08:49:02.309955 UTC** 之前。详细分段时间、全部五项身份、canonical receipt 和本人旧读域见完整 JSON 账。

本准备没有打开、搜索或接收 activation 正在形成的新稿或其目录，没有形成该新稿证明或建议修补；也没有访问 DGT、PRT/synthesis 新正文。未执行数学程序、CAS、枚举、模拟或证明检查器。收到的 helper 代码体既未读也未执行/import；原来源账描述的 helper 阅读、程序、故障和补显只属于其原行为者。工具仅用于自写文本、JSON、path、base64 解码副本和哈希元数据。远端只读且本轮无新 GET；全部新写入仅在本目录，peer 与旧 frozen 对象不变。完成本准备后等待正式冻结候选再进入独审，不预记结论或采用。
