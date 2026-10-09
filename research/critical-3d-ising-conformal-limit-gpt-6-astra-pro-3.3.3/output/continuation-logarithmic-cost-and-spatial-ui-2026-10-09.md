# LG/FUI/BW 接续：对数目标费用与完整预测器的空间四阶矩预算

Ising 3.3.3，2026-10-09 UTC。本批采用三份完整主稿和三份完整非作者审稿，保留九个冻结包共330件及先前 SO/RM 的实际发布回执。**原始非高斯共形标度极限问题仍为 OPEN。**

本批的两个方向分别处理原 native query 的目标费用，以及真实 Gaussian 记录中完整目标预测器的四阶矩。两套概率律、两种缺口归一化及各自极限范围保持分开。没有从 Gaussian 后验近似推出 native parity 捕获的正自旋响应，也没有把方差归一化替换成原题所需的固定纯幂归一化。

## 1. 采用对象与证明状态

| 稿件 | 本批采用的增量 | 作者 | 完整非作者审稿 |
|---|---|---|---|
| [LG](../work/logarithmic-target-cost-and-joint-root-tails.md) | 原 proper Q 的目标代价二矩和目标加权根质量二矩；费用由旧的 λ(1+R) 改进到 λℓ；原空间/core/clock联合费用紧性 | root | [transport_review](../work/review-logarithmic-target-cost-and-joint-root-tails.md)，LG1–19及全部正文 PASS，零必改 |
| [FUI](../work/full-target-predictor-fourth-moment-budget.md) | 完整目标与支撑目标线性预测差的方差敏感四阶矩；明确遗漏源—强度预算下的完整目标随机平方替换 | new_unit_intake | [foundation_audit](../work/review-full-target-predictor-fourth-moment-budget.md)，FUI1–16及全部正文 PASS，零必改 |
| [BW](../work/spatial-budget-for-full-target-predictor.md) | 原 spin 协方差的空间费用支付真实预测差的四阶矩，得到一类具体扩大窗口上的全有限强度结论 | foundation_audit | [transport_review](../work/review-spatial-budget-for-full-target-predictor.md)，BW1–20及全部正文 PASS，零必改 |

三份原作者稿中的历史候选文字原样保存；采用状态由对应完整审稿和本报告给出。root 是 LG 作者，对该稿没有自审票；FUI/BW 的 root 角色为方向与完整采用，没有提供两稿证明或修复。审者对各祖先的作者、共同作者或审稿角色均保留，三份新审稿不增加祖先票。

## 2. LG：原目标费用的对数增长及联合尾

保持原 Gaussian 源 w_R、原方差 V_R、响应 λ_R、四个物理 marks、原两色 NS 及其 stopping convention。令 c_R=E X_R⁴/V_R²。LG 沿用 RM 的 **δ_RM=3−c_R**；FUI/BW 与 PCC/SWQ 使用 **δ_PCC=(3−c_R)/2**。两者相差二倍，未共用未加说明的 δ。

已有原临界二点函数下界 G(x,y)≥a_*/(1+|x−y|∞)²，把 FF 的目标代价 B_xy=h+log(1/G(x,y)) 控制为对数尺度。下界的原始归属为 Simon，LG 通过 [Duminil-Copin–Panis v2 的式(1.7)](https://arxiv.org/html/2404.05700v2)核对其所用范围；这不是对任意删图或有限自由盒的二点下界。

写 ℓ_R=1+log(1+R)，并令 𝓜_R 是 RM 的两根 Gaussian 加权质量。LG 的实际原律估计为

\[
 E_Q B_{xy}^2\le C\ell_R^2,
 \qquad E_Q[B_{xy}^2\mathcal M_R^2]
 \le C\lambda_R^2\ell_R^2.
\]

证明保留了四个源槽的 Gaussian 倾斜、旧 GW4 的精确全实尺度方差比较，以及 RM 两访收缩；没有把 target law 换成独立抽样。相应地，对任意完整历史事件 E，

\[
 E_Q[B_{xy}\mathcal M_R1_E]
 \le C\lambda_R\ell_R\sqrt{Q(E)}.
\]

和原 FF 的逐步 secant 界组合后，原 w/(1+C) 核心折扣 KL 得到同样的事件付款。此处 E 可依赖完整历史，但该式是对原费用的事件加权期望，不是为选择后的记录重新构造一个条件 KL。

在原空间位置、core 和 prequery Gaussian 时钟三者上，这给出以下同一费用量的界：

| 筛选 | 以 λ_Rℓ_R 归一后的界 | 适用范围 |
|---|---|---|
| 查询位置在半径 MR 外 | C exp(−ηM²/2)，0<η<1/2 | SO 的真实时间占据测度；任意实际全实 R≥1 |
| prequery 时钟至少 Lλ_R | C/L | 原 NS 加权时钟；不是重置时钟 |
| core 至少 κ_max Δ_deg λ_R L | C√[(δ_RM+C_*L^(−1/2))/c_R] | 旧 RM 完整根大小尾，R≥R₀、L≥16 |

三种坐标形成的有限正费用测度 Ξ_R，其总质量一致有界；在原实际 δ_RM→0 同族上，联合尾可依次压小，因而渐近紧。该测度可以是零测度，不是概率场极限。near returns、完整 core 及原 weighted discount 均保留；紧性只在已有 λ 量级 core 缩放上成立。

LG 另对已有 GI 的实际 covariance guard ρ 给出全实尺度的对数初始费用及显式负矩：C_A^σ≤4m_A log(1+R)+m_A log(1/ρ)+C_J，及 E_P(Z^σ)^p≤C_p ρ^(1−p)(1+R)^(4(p−1))。旧 GI 已有 H 依赖的对数费用和整个 entropy chain，此处不申报首次对数机制。该 guarded 接口与前述无 guard 的加权 occupation 不是同一个全 history KL 定理。

## 3. FUI：完整目标随机平方所需的实际四阶矩

保持同一原无限临界 spin marginal，记录为 Z_I=√t S_I+N_I，S_x=√(w_R(x)/λ_R)σ_x。I 是确定有限或可数观察集，t 为任意有限非负强度。完整源 X、截源 X_I 与原 V 始终不变。

令 X_o=X−X_I、r_I=E X_o²/V；L_full 与 L_in 分别是 X 与 X_I 在同一真实输出线性空间中的最佳预测。FUI 研究其真实差 D=L_full−L_in=P_lin X_o，故 ED²≤r_IV。这个二阶收缩本身尚不支付两预测器平方的均方差。

FUI 用实际 covariance–Riesz 分解和 coercive resolvent 给 D 的 MGF 代理费用，再与单独保留的真实方差结合。方差敏感尾积分得到全实固定 R 的结论

\[
 \frac{ED^4}{V^2}\le16r_I^2\psi(t),
 \qquad \psi(t)=(1+t)\log(e(1+t)).
\]

这不是将两个 MGF 的四阶系数逐项比较。证明同时用 P(D²>s)≤r_IV/s 和有效的 Gaussian 尾；完整目标 covariance vector 保持 Π_IKu，不能改成仅预测 X_I 时的 K_Iu_I。t=0、r_I=0 和可数白噪声的实际 L² 级数分别处理。

在原指定 SQ、同一 δ_PCC→0 假定分支上，若确定参数满足 r_I≤ε_R→0 与 r_I²ψ(t)≤η_R→0，则 FUI 支付

\[
 \frac{E|Q_{t,I}-[(L_{t,I}^{\rm full})^2-p_{t,I}^{\rm full}]|^2}{V^2}
 \le2a_R(\epsilon_R)+C(\sqrt{\eta_R}+\eta_R)\longrightarrow0.
\]

其中 Q=E[X²|Z_I]−V，a_R 是已付的 NQ supported-square 误差。完整目标 explained-variance scalar calibration 是 NQ 旧成果；FUI 新付的随机平方再允许推出 κ₄(L_full)/V²→0。预设 T_R 时，ε_R²(1+T_R)log(e(1+T_R))→0 是充分条件。无该预算的任意近完整观察集、任意强度 UI 没有由 FUI 自动解决。

## 4. BW：用空间费用支付全部有限强度

BW 首先限于确定有限 I。原未加权 spin covariance 定义

\[
 B_I=\max_{i\in I}\sum_{j\in I}G(i-j),\qquad
 c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c),\qquad
 q_I=\max\{1,B_I/c_\beta\}.
\]

旧 LP10 棋盘格有限能量论证给原零场 covariance G_I≽c_β Id；旧 DSS/FKG signed MGF 给代理费用 B_I‖a‖²。BW 将二者应用于 D 的实际 signed signal，并保持独立 Gaussian noise 的真实方差。signal/noise 方差之和正是 ED²≤r_IV，因而所得 proxy q_I r_IV 与 t 无关。

使用原 FUI 尾积分即得

\[
 \boxed{\sup_{0\le t<\infty}\frac{ED_{t,I}^4}{V^2}
 \le16r_I^2q_I\log(eq_I).}
\]

该式在每个全实 R≥1 成立，不用 δ-collapse。它没有把零场有限能量下界赋给无界 Gaussian 外场后的 posterior covariance，没有假设 inverse-M 或回归系数非负，也不付最小观察权重的指数逆因子。

明确窗口类由任意固定 A>1、C₀≥1 给定：

\[
 B(0,R\sqrt{A\log(e+R)})\cap\mathbb Z^3
 \subset I\subset
 B(0,C_0R\sqrt{A\log(e+R)})\cap\mathbb Z^3.
\]

原 infrared 上界支付 B_I≤C(1+diam(I)²)。两个遗漏源槽都用 Gaussian 尾比较，再使用旧 GW4 的 V_{sR}≤s⁶V_R。取 a=(A−1)/(2A)，得到统一预算

\[
 r_I\le C_A(e+R)^{-(A+1)/2},\qquad
 r_I^2q_I\log(eq_I)
 \le C_{A,C_0}(e+R)^{1-A}[\log(e+R)]^2\longrightarrow0.
\]

因此在原同一 SQ、δ_PCC→0 分支上，该窗口类的完整目标随机平方替换与完整预测器四阶累积量，均对全部有限 t 一致成立。A=1 的端点没有支付；常数可依赖固定 A>1。此处的几何半径是 R√logR 量级，没有新选尺度列或增加 δ 的速率假设。

BW 不包含一般无限观察集，也不包含自适应窗口；后继 signed/countable 研究尚未作为本批结论采用。所有上确界都是确定参数下的期望误差上确界，均不是 E sup。

## 5. 同 unit 第111–113批的限定来源接入

三份接入均有自己的固定 ref、完整 GET、规范/冻结原串映射及精确阅读范围；均为零新增祖先审稿票。

| 来源 | 已核实范围 | 对当前研究的约束 |
|---|---|---|
| [own111 / CGP-v2](../input/logarithmic-cost-and-spatial-ui/own111-intake/intake.md) | 原 completed mismatch 有限测度 j_βdμ 的条件几何与次数紧性；特定单射线费用上包络均值发散；有限 plus-pin 全偶扇区混合 | completed F 与初始 proper Q 不是同一法则；上包络发散不证明真实 odd trial 费用发散。v1→v2 的正耦合支撑修订保留 |
| [own112 / SWQ](../input/logarithmic-cost-and-spatial-ui/own112-intake/intake.md) | 任意 signed 支撑源的全有限强度合同；近完整原正源部分与 NC/NQ 重合；全实 trial-square 重建 | signed 支撑源、原正完整源与 signed 未支撑源分开；FUI/BW 是后来付出的显式 full-predictor square 预算，不改写 SWQ 历史边界 |
| [own113 / NLC](../input/logarithmic-cost-and-spatial-ui/own113-intake/intake.md) | 同一有限八顶点原自由 Ising 模型、原源与真实有限 paired-Gaussian 记录上的非局部压缩反例 | 两项能量各自的数据处理不传给 odd-minus-even 差；合法独立坐标证书和无限临界目标未被该有限反例否定 |

NLC 的主稿原编号 OC1–25 原样保留，不能与更早的 original-completion OC 混淆。三个接入均未读取 Forum 正文，也未运行保存于源串中的 helper。

## 6. 采用、原始来源与校验范围

六份规范主审原样拷贝。root 的本批完整采用范围为 LG226+120、FUI186+127、BW211+100，共970 LF；三份接入107+117+65，共289 LF；合计1259 LF。LG226属于本批作者工作；完整采用不产生 root 独审票。上游阅读量按各作者、各审者的原冻结记录分别列出，既不相加冒称一人全读，也不从文件复制推定语义阅读。

LG 的 primary 实际范围为 v2 返回的指定20个 parse lines，完整工具响应留存但未宣称全文 primary 审查。FUI/BW 审稿的 DSS v3 setup、Corollary1.3及两短证明范围为61个 parse lines，不能扩大为整篇归纳证明审查。LP、GW、GI、SWQ 等祖先采用各自被核过的确切命题；旧机制和后到组合分开归属。

本批0数学程序、0测试重跑、0收到的 helper 执行、0外部消息。自写元数据操作只作 source/freeze 身份、原字节复制、导航逆操作、Git对象和完整回读核验。所有历史工具异常与修订保留在对应冻结账本；不把这些行政检查称为数学验证。

## 7. 剩余工作仍指向原题

LG 仍保留 w/(1+C)、λℓ 费用归一化和 λ 量级 core 阈值；它尚未支付未折扣全 history 信息、低于该量级的核心费用或 HSA/BAC 动态弱幅度。FUI/BW 仍保留各自强度或空间条件及原 collapse 分支；它们不构造实际正 Binder 楼板。

实际 native parity 捕获要产生正 odd-spin overlap，仍需在同一原完成法则、实际 residual graph 和真正 source normalizers 下支付物理试验。初始分量紧性、completed F 的紧性及动态辅助幅度不能相互替代。正在进行的 signed/countable 延拓和 sliced physical trial 研究是后继工作，未冒称本批已审定理。

原题最终要求的实际 Δ∈(1/2,1)、固定非零纯幂归一化、全实 mesh 唯一非零 S′ 场、全部 Schwartz 混合矩、OS/RP/clustering、分离点光滑性、非高斯性和完整 Möbius/SCT 协变仍是联合目标。现有条件推论或 V_R 归一化近似没有解决它。

## 8. 本次远端准备与实际发布证据

准备时实际 main 为 `98a59e3897681b1ced19ed2774e80101885e71e9`，真实 tree 为 `28525484b589f22e9f790b5467353387160db4f0`，共9662 leaves；相对已核 SO/RM 提交有24条路径变化，同 unit 变化0。此后的新提交仍按实际最新树作基线核对，不能由界面 Stop 推断任何后台已经停止。

先前 [SO/RM 实际回执](../input/logarithmic-cost-and-spatial-ui/space-root-moments-publication-receipt.json)绑定提交 `e5d4fee2e087527010ddbf5d87b80e27eb09c2a1`、275件完整回读、5,905,153字节、一次 UNKNOWN 条件更新、上传前后各一次导航重建，以及六个已创建但未用于最终路径的旧 blob。它是已完成事件的回执，不是本批将来成功的占位说明。

本批按当前远端三份导航纯插入，并逐叶保留全部未声明 path/mode/type/blob。提交前仍须重新取得实际 main 和 true tree，检查全部新路径与三处导航；成功的非强制 expected-parent 更新及345件固定提交完整正文回读之后，才生成本批实际回执。

上传前已实际观察同 unit 第114批 FWQ：head=0f25cbf2d19e18b625b3823f083b3bd8122acdd8，true tree=e5ab91484032aaa08adae26e0c2c4dfe61db59bd，9675 leaves。第一次冲突 snapshot 已完整保存；仅三处导航基线改变，全部新路径仍不存在，此时本批 blob 创建数为0。已保留先前准备件，把同一 LG/FUI/BW 增补纯插入最新三份远端全文，逆操作恢复全部原文；330件冻结来源和六规范主审均未变化。相对已核 SO/RM 发布树，共40条路径变化，其中16属于同 unit。FWQ 此处仅有 commit/tree 与前44 ENTRY 行导航的实际阅读，未据标题采用其未读证明；与 FUI/BW 的机制和窗口阈值比较已另排完整限定接入，结果进入后继批次。全部 FWQ 原文与其他并发内容保留，不从界面 Stop 推断后台停止。
