# 固定 07:33:59 观察的后到报告接入

audit_response，Ising 3.3.4。范围是只读报告级前沿，不是新主稿独审或定理采用。旧 TH、FPW、MPK、RSO 与其来源/审稿均不修改；不追查更晚 main。

旧基线 `batch34-intake.json`：main `bf4742c6d7a807d73aaed7d50d36f2e3db1b3a91`，tree `346e31c90afddb82d1c5c9b81aa4da55c43bdb63`，9753 blob leaves。新观察 `batch34-live-observation-0735.json` 实际记录时间为 **2026-10-09 07:33:59 UTC**：main `2b63a3ed6ada2947a7ee7d42574695effad34a52`，tree `84d89f9b36e9ae0ede0fcbf7d26d4c336d692e8d`，10103 leaves。两树均完整未截断。

逐叶比较共 358 条变化：3.3.3 新增342、修改3；3.3.5 新增8、修改5；没有删除，其他各 unit 无变化，本 unit 709 个旧叶全同。按直接 `research/<unit>/output/<report>.md` 选 canonical 报告，并剔除 status/导航、publication 收据与深层 source mirrors 后，恰有以下两份新增报告，没有改动的旧 canonical 研究报告。旧 NLC 报告被复制进 source mirror，不是一次新报告阅读。

| unit / canonical path（相对其 unit） | blob | bytes / LF | 本轮实际阅读 |
|---|---|---:|---|
| 3.3.3 `output/continuation-logarithmic-cost-and-spatial-ui-2026-10-09.md` | `46ab8c76c09e7d6dcbe9e5d0422510fee41a5192` | 14057 / 153 | 不可变 blob 全文153 LF，无截断；LG/FUI/BW 链接主稿与审稿均未读。 |
| 3.3.5 `output/batch-31.md` | `158d9a6a78444d13b810c1f66913cec21405f3e3` | 16627 / 172 | 不可变 blob 全文172 LF，无截断；ET/RP 链接主稿与审稿均未读。 |

新读两报告共30684字节、325 LF。两正文都逐字匹配新树的 path/blob/size；没有从报告“已完整 PASS”的字样替自己增加独审票。为识别 RSO 同名接口，本轮另只读本地 `next-batch-retained-source-root-occupation.md` LF1–105；这是上下文选段，不是完整 RSO 审稿或新证明采用，其身份另记账、不计入两报告统计。

## 3.3.3：LG 的原费用与两个完整预测器合同

LG 使用原四物理 marks、原 NS、proper Q、完整 Gaussian 源 w、原 V 与 λ。其 δ_RM=3−c，与 PCC/FUI/BW 的 δ_PCC=(3−c)/2 相差二倍。不能共用未标明的 δ。原临界二点下界 G(x,y)≥a/(1+|x−y|∞)² 用在初始原 lattice；报告未将它延伸到任意删图/有限 free box。

令 ℓ_R=1+log(1+R)，B_xy 是 h+log(1/G(x,y))，𝓜_R 是原 Q 两根 Gaussian 加权质量。报告给 E_Q B²≤Cℓ_R²、E_Q[B²𝓜_R²]≤Cλ_R²ℓ_R²，故任意完整历史事件 E 的费用 E_Q[B𝓜_R1_E]≤Cλ_Rℓ_R√Q(E)。四个源槽、原目标法则和两访收缩保留；不是重抽独立目标，也不是选择后的新条件 KL。

这将既有 FF 的 **w/(1+C) 核心折扣** KL 费用从 λ(1+R) 改到 λℓ。归一后空间尾 ≤Cexp(−ηM²/2)（0<η<1/2）、原 prequery clock≥Lλ 的尾 ≤C/L；core 阈值仍是 κ_max Δ_deg λ L，其尾由旧 RM 的 δ_RM 与 L^{-1/2} 项支付。联合有限正费用测度在原同一 δ_RM→0 族上渐近紧，但可以是零测度，不是一个概率场极限。

LG 对实际 covariance guard ρ 另给全实对数初始费用与负矩界；它和前述无 guard 但带权/折扣的 occupation 不是同一个全 history KL 定理。**w、折扣、λ 量级 core 和动态弱幅度尚未去掉**。因此这是可能改善费用量级的后继输入，不已支付 TH 的正 bulk trial、RSO 的 inverse-source remainder 或 MPK 排除的共同核。

FUI 使用真实单副本 Gaussian 记录 Z_I=√t S_I+N_I，S_x=√(w_R(x)/λ_R)σ_x；I 为确定有限或可数集，t 为有限非负强度。完整源与原 V 不变。D=L_full−L_in=P_lin(X−X_I)，r_I=E(X−X_I)²/V，且 ED²≤r_IV。报告的额外四阶预算是

\[
E D^4/V^2\le16r_I^2(1+t)\log(e(1+t)).
\]

它保留 actual covariance vector Π_IKu、真实方差及 variance-sensitive tail，不把 small L² 直接平方，也不把 MGF 系数作逐项比较。在原指定 SQ、同一 δ_PCC→0 分支上，r_I≤ε_R→0 且 r_I²(1+t)log(e(1+t))→0 支付完整目标随机平方替换及完整 predictor 四阶累积量。可数观察被包括，但额外强度/遗漏源预算没有消失。

BW 对确定有限 I 令 B_I=max_iΣ_jG(i−j)、c_β=½sech²(6β_c)、q_I=max{1,B_I/c_β}。零场 covariance floor 与 signed signal 的 absolute-coefficient proxy 给全实固定 R、全部有限 t 的界

\[
\sup_{0\le t<\infty} E D_{t,I}^4/V^2
\le16r_I^2q_I\log(eq_I).
\]

这是原零场先验与独立 Gaussian noise 的预算，不把 floor 赋给无界外场下的 posterior covariance。报告中的明确窗口在内半径 R√(Alog(e+R)) 与固定 C_0 倍外半径之间，A>1、C_0≥1 固定。它给 r_I≤C_A(e+R)^{−(A+1)/2} 及 r_I²q_Ilog(eq_I)≤C_{A,C_0}(e+R)^{1−A}log²(e+R)→0，从而在原 SQ/collapse 分支上得到该窗口类全部有限强度一致的 raw-square 与累积量结论。A=1、一般无限 I、自适应 I 不在已付类；sup 是确定参数的期望误差上确界，不是 E sup。

这份后到报告要求继续收窄“完整预测器四阶/UI 尚未付”的泛称：上述明确 FUI/BW 类已被报告宣称付出并有独审。它与已完整读的 FWQ/FPW raw 部分直接相关；本轮未读新三对主审，所以不独立判定每个常数/几何类的最强包含关系。报告自己的 FWQ 接入仅是提交/树及44行导航，不应误当作者已全文比较 FWQ。FPW 的一般 countable clipped-full-square 接口、随机 NS active-set 迁移仍须分别判断，不能因本报告而写成无条件全覆盖。

## 3.3.5：欧氏复管与原根对的精确平均

ET 是有限 zero-field pair-ferromagnet、有限非负耦合、确定有限观测 I、固定 q≥0 的结果。令 A=Cov_0(D_√qσ)、ρ=||A||。DSS entrywise 比较配绝对向量给 Cov_r(s)≼ρ Id，**不是**一般错误的 Cov_r(s)≼A。报告给欧氏虚部开管 ρ||Im θ||²<2 的无零点界及内管分母≥1/2，实部不受限，ρ=0 单独处理。

对 0≤a≤w，方向/算子界保留 f_i=√q_iF_i；例如四阶 injective norm ≤16ρ||f||，五阶 ≤108ρ^{3/2}||f||。不能将 injective norm 改为 HS 平方和。逐项适配 q_iF_i≤w_i 时的源—Schur 支付是既有代数。报告用泛解析多项式和独立双 spin 家族分别排除“无维数解析球界直接支付 HS”和“粗标量 ρ²||f||² 被初始四阶能量统一支付”的指定中间步骤；不是实际相对预算或原 critical lattice 的反例。实际输出 θ(u)=us+√uZ 为实向量，不存在据此宣称的出管概率。

RP 限于有限无自环 free 图、有限非负耦合、非负源及固定非负率。Q_k 是旧源加 vacuum **union root component 律**，不是 PCC 的 proper stopped Q。完整原源、原 V、重复根和 induced complement 均保留。实际后验张量是先取 E_{Q_k}[R_C(h)²H_C(h)] 再取 HS 平方；初始张量同样保留均值平方。

报告以两个先独立 Q_k 根分量 C,D，加初始正 Gram g_k(C,D)=〈B_C,B_D〉≥q_k² 后，按初始张量能量 T_0 归一成 Π_0。加权后 C,D 不再声称独立；Π_0 也不是实际后验分量律。没有有效根时直接零张量，不定义比值。

其精确 Q_4(t)/J=E_{Π_0}Ψ 保留一个实际输出积分，密度项是 (p_C^0)²(p_D^0)²/p³、加 exp[−t(q(C)+q(D))] 和 g_k^{-1}；删图 likelihood 使用 induced-complement Ising 信号及被删坐标的纯噪声。它既不是两次独立输出期望，也不是删除观测但保留原先验的 NC/NQ/SWQ 实验。核 Ψ(0)=1，正时可有符号，不能拿一个正几何概率替代。

报告已付逐根 E q(C)≤1、E[q(C)²+Γ_C]≤2，以及保留 R_C² 的实际加权 score 平均抵消。有限星图显示：在共同分量质量指数矩仍有上界时，特定根的 Jensen 损失至少 N/9，因此仅凭这些矩上界不足。它未否定完整精确联合预算、所有根的加权平均或无限临界实际模型。剩余是 Π_0 下联合 likelihood、Gram 分母及后验 Hessian/score 抵消；没有直接给 TH/MPK 的 common marked-record kernel，也没有无代价给 RSO 换根律。

## 对本 unit 冻结路线与总目标的影响

| 对象 | 这次报告层能确认的范围变化 | 不能据此推出 |
|---|---|---|
| TH | 新报告不改变原 P 两流 union、独立 pair target、实际 residual-spin endpoint/two-target 预测与完成有限测度的区分。 | 不把 Gaussian full-predictor 近似当作 native completed bulk 正能量。 |
| FPW | FUI/BW 继续给明确完整 raw-square 的四阶/窗口合同；泛称该问题全未付不准确。与先行 FWQ 的归属须维持。 | 不把确定窗改为随机 active set，不把有条件 raw-square 当无条件 countable full-strength UI，也不覆盖 clipped 接口而不核域。 |
| MPK | 两报告没有陈述从真正 M²/M⁴ spin tilts 到原 PCC all-four-mark P/Q 的共同核；LG 仍区分原 Q 归一化。 | 不因另一个 root-pair 后验表示撤销固定 R 初始标记障碍；也不把该障碍扩成 Gaussian 后验比较不可能。 |
| RSO | LG 提供 target-weighted 原 complete-root 二矩和 λlogR 费用量级；RSO LF1–105 的原两色/可预测 A₂ sector 仍须保留。 | 不删除 A₂∈{∅,x△y}、原 retained guards、origin Gaussian weight 或尚未可积的 inverse source；不把 RP 的 Q_k/Π_0 换成 proper Q。 |

两报告都明确原题 OPEN。固定 Δ∈(1/2,1)、非零纯幂归一化、任意实 mesh→0 的唯一非零 S′ 场、所有 Schwartz 混合矩、指定 OS/RP/clustering、分离点光滑核、非高斯性及完整 Möbius/SCT 协变仍是联合义务；相对方差归一化近似和有限图预算未完成这些义务。

本次0数学程序、0枚举/仿真/旧checker、0新主审证明采用、0新增独审票、0 primary 新读、0 repo/冻结原件写入。只有不可变报告获取、缓存、JSON/字节/完整树比较和新 scratch 备忘。所有 Python 都通过 `uv run --no-project python`。两个完整报告、本地 RSO 选段及全部实际身份在 companion ledger 独立记录；不继承它们作者/审者的祖先阅读。
