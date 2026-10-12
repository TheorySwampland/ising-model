# RGT-v1：冻结既有来源准备与实际读域

编写者 `/root/frontier_review`；Ising 3.3.4；2026-10-12 UTC。本件只封存已冻结 RGT-v1 及必要旧来源的摄取。它不是 RGT 独审、不是新的 PRT 候选或其形成建议，不生成任何新候选票或祖先票。

## 1. 阶段、对象和时钟

本阶段按 root 的 source-only 请求开始。首次接触 RGT 前实际时钟为 **06:18:15 UTC**。完整读过作者 freeze130 LF、main280 LF、ledger90 LF、source-identities272 LF，共四件772 LF，至 **06:18:51 UTC** 完成。这四件均与请求的 Bytes/LF/CR/Git blob/SHA256 五身份一致，精确副本存于 [rgt-v1](rgt-v1/)。

RGT 的作者为 activation 与 root。作者 freeze 记载 **05:57:18 UTC** 冻结；其形成时未读 OPRM 的声明仍按当时历史保留。本阶段收到的行政状态为 occupation 正作独立审查，最终报告尚未向本阶段交付。这里不预记 RGT PASS，也不以作者自读或我的来源阅读替代该独审。

后续直接阅读全文为 PPD main296/review197、MGC main278/review193，共四件964 LF。完成后实际时钟为 **06:23:02 UTC**。加上 RGT 四件，本阶段新完整读取的八件冻结／来源对象共1736 LF。逐件范围和五身份见 [source-ledger.json](source-ledger.json)；元数据取得、正文阅读与既有个人阅读明确分开。

## 2. 固定来源与既有审稿身份

四个 PPD/MGC 对象固定于 `76ceb465a295f60f4cd03e9441ae3df6f8499cb2` 的 peer 3.3.3 `work/`。本人通过只读 GitHub connector 请求每件第一行和 canonical 全文件 Git blob；四个 SHA 均与 RGT 已绑定的本地完整原件及本人副本一致。这是四次固定叶子身份核对，不能称作重新全文下载、最新 main 全树核对或全仓证明审查。[原始回执](connector-acquisition.json) 和 [18件来源字节核对](source-identity-check.json) 原样保留。

| 来源 | 本人本阶段的直接读取 | 已有审稿实际绑定和状态 |
| --- | --- | --- |
| PPD | [main296](sources/PPD-main.md) 与 [review197](sources/PPD-review.md) 均全文 | review 首节直接绑定同一 canonical main 的28,613 B/296 LF/0 CR、blob f069e36cfbbaf904231124a866d3ae08c5040d72、SHA256 eb13635412e7194c5d1d54364a6fbca56bdd77b300900bb41cc97b85dc6626d1；无需删除包装。既有 source_response_route 票为 stated-scope PASS，0 mandatory/0 blocker/0 repair，1项非阻塞 N1。 |
| MGC | [main278](sources/MGC-main.md) 与 [review193](sources/MGC-review.md) 均全文 | review 首节直接绑定同一 canonical main 的19,103 B/278 LF/0 CR、blob cb8107ac0aa92aaa0fd10aa58f5799756f474fb1、SHA256 c9e88ffec1bf252d21607f54ef2f9369ea8e3a99a4358c90b089977b0f93de57；无需删除包装。既有 source_response_route 票为 stated-scope PASS，0 mandatory/0 blocker/0 repair。 |

PPD 的 N1 只区分“有限标记记录可数”与“整个无限整数坐标样本集合必可数”。PPD 的方法是在已构造的原概率上使用真实密度，不依赖整个无限配置集合的字面可数性，也不把任意 full-current 密度通过记录 TV 自动取极限。MGC 审稿保留并解释同一边界。这里没有替作者改文，也没有新增 N1 或祖先处置。

GM main201/review114 在本人刚完成的 OPRM 独审中已亲自全文读过并绑定 canonical/raw；本阶段只核相同字节并沿用该个人旧读域。ICT 作者三件及本人 ICT 最终审稿三件同样是本人此前完整阅读，本阶段只作字节核回。FRA main/review、activation 的 postfreeze-pool-intake 两件和 ICT author-reception 两件本阶段均仅元数据，没有直接正文读取或依其证明作结论。不能把 RGT 作者完整读过 FRA 或八源的声明继承为本人读域。

## 3. PPD 的确切已发表范围

PPD 保留同一原概率上的两个独立 ordered pair priors、生成源 current 加第二 vacuum current、普通完成的原 NS 轨迹及全部真实正偶整数。其物理核为完整 `K_G(N)`，不是 fresh residual-H 自旋法。密度是原概率上的未归一非负 pre-color 密度，可依赖完整整数 current；其 bounded branch 的真实成本是 `j≤B`。

真实 padding 只条件于未选择的 `H_par=σ(bar-beta,c,d)`。PPD 的核心结论依次是查询正支撑 `T⊂K`、`p W_E≤E[W_T|H_par]` 及相应 Jensen 矩界；它不把 `j` 或 richer integer record 加入该条件字段。GM6 在固定物理 marks 下保留外部删除协方差平方，经原未平移 Gaussian 源与原 prior 求和给原完整根的一、二阶预算，再给 `E W_E≤λ/p`、`E W_E²≤2λ²/p²`。

在固定 bounded density 下，PPD 对原 `V²` 单位的整个 mixed-pool 矩及其非负四 raw-component 子证书给出趋零结论，并可沿用 MPC 得到原全实尺度的 `O(B R^{-1/9})` 上界。该结论不能把随机 `W_E` 分母消掉，也不是对最优 Gaussian 预测能量的上界。

PPD 的单位噪声统计量仍由原池输出构成，只归一统计量系数，不改原 channel intensity。其实际响应 `J_R=E[j T_N/(λ V W_E)]` 有有限上预算，正下界未证。可见固定质量 gate 的 sine trial 及显式误差已成立，但正的 gated response 是另外的条件。零质量分支和未归一总质量 `m=Ej` 均明确保留。

## 4. MGC 的确切已发表范围

MGC 在同一已构造原概率上使用 PPD 的二阶池质量、物理混合矩支配，以及 MCE 的自然物理指数矩。其一般尾引理仅使用共同概率空间上的 `EZ²≤K`、`E exp(Y/c)≤A` 和原 `L^q` 密度成本；在只给二阶 Z 输入时要求 `q>2`。它不要求 j、Z、Y 独立，也不在选择后重新条件 padding。

bounded density 应用支付实际响应的大池尾部，给固定临界 p 下的一致 `O(B log(eL)/L)`；若同一尺度族上实际 `J_R` 另已具有正下界，才可选一个固定有限 L 保留正 gated response，随后选固定 sine 频率得到正确 `α_R²` 能量尺度。MGC 的 `L^q` 尾引理本身不自动扩展旧 bounded-j sine 误差。其抽象 L² endpoint 例子只限制给定解析输入，不是原 Ising 法的反例。

对另一归一化 `κ_R=E[j T_N]/V²`，MGC 使用 MCE 的两个条件平均混合矩，给 `d_R log(e/d_R)` 及对应任意 `q>1` 密度成本，再由 MPC 全实率改进消失速率和允许的密度增长窗口。`q>1` 在此不能替代上一段 normalized-response tail 的 `q>2`。在把 `d_R` 上界代入对数表达式时，正文使用整个函数的最终单调性，而不是错误地单独上界对数。

MGC 保留 `κ_R=(λ_R²/V_R) E[j Z D_N]` 的额外随机 Z；因此 κ 的消失不推出 J 的消失，也不产生 J 的正性。后续原 native comparison、Binder floor 和题面的场极限仍未证明。

## 5. RGT 冻结文本所声明的接口和限制

以下仅记录已冻结 RGT 的内容与来源范围，不是本阶段新定理或独审结论。RGT 全部27编号式及未编号正文已读。其关键假设明确标为 HYP：在预先指定的同一尺度族上，原完整生成根 `W_K/λ_R` 的某阶 `r>q'=q/(q−1)` 矩一致有界，其中 `1<q<2`。RGT 没有在形成稿内证明这个高阶原根矩，也没有在形成史中读取 OPRM。

它从 PPD 的未选择条件线性 padding 结论和 `T⊂K` 得到相应池 r 阶预算，先回到原概率再支付 `B_q=||j||_q`。冻结稿的 weighted response tail 使用该 HYP 与 MCE 指数矩，保留 `γ=r/q'−1>0`、`τ=(1/q'−1/r)^{-1}` 及实际常数。它不是点态断言 `W_E≤W_K/p`，不是在 selected parity 法下复用独立 padding。

RGT 还明确支付未有界 j 的 sine 误差，以原 `L^q` 范数和 `E[jY]` 的 Hölder 预算扩展 PPD 的试验，并在原已构造概率上先处理密度截断。物理核、观察字段、原 Gaussian profile、零质量约定和 `m=Ej` 未变。固定 L 和固定频率的正响应结果仍要求同一族上另外证明实际正 J；若密度、gate 或相对目标下界增长／变化，须保留实际参数成本。

ICT 只作为 RGT 已冻结的候选密度范数输入和示例来源：它不是高阶完整根矩的证明。RGT 中任何条件化数值示例仍以 HYP 为前提。本阶段没有把 OPRM 与 RGT 接成新公式，没有寻找或读取 `root-moment-response-synthesis`，也没有对待冻结 PRT 提供形成建议。

## 6. 来源优先级、限序与未完成目标

已发表来源采用的是直接主文、该确切主文所绑定的完整旧审稿和各自显式假设；unit 名号、导航说明、作者汇总或票数不取代正文。本人没有新增阅读 PPD/MGC 全部祖先包，也不继承其审者的 primary reading。MCE、GM、ICT 等本人已读来源仅按原本人档案保留；FRA 在本阶段仍不作直接数学输入。

PPD/MGC 与 RGT 均以每个固定实 R 的实际原 current 法和完整记录先构造为前提，再恢复原 Gaussian priors、处理实际 Gaussian 统计与原范数。此后才在既定尺度族内用解析估计。它们不提供新的整无限整数数组 TV 收敛，也不使任意变动的自适应停止／密度由 weak convergence 自动过极限。尺度族的量词不因来源组合而升级。

原始任务仍要求三维临界 Ising 的固定纯幂归一、所有正实 mesh 的唯一非 Gaussian 场极限、所有 Schwartz 混合矩、OS／clustering、平滑分离点核和完整 Möbius／特殊共形协变。本文所读旧来源均未完成这些整体目标；实际响应正性及所需 native 信息比较仍是本条路线的开放输入。

## 7. 执行和接收边界

本阶段仅使用只读固定 GitHub connector、文本显示，以及本人自写 uv Python 的 JSON／精确复制／字节身份元数据。没有数学程序、模拟、枚举、CAS、收到 helper 的执行或 import、Git CLI、远端写入、外部消息或作者／来源文件改动。四个 RGT 原件、18个作者绑定来源与本人八个精确副本在封存时再次逐项核回。

本件与完整来源账经本人全文自读后另生成冻结回执；真实时钟、最终身份和守卫范围由 [freeze.json](freeze.json) 记录。Root 或后续作者全文读取本准备，只取得这份准备本身，不自动继承本人所读的直接数学源。新增独审票数始终为 **0**。
