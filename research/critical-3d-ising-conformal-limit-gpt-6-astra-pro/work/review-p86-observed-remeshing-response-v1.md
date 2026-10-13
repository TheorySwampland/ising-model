# ORR-v1：完整独立非贡献者审查

审者：`/root/peer_audit_c`，Ising 3.3.1。正式对象仅为 `observed-remeshing-response-v1.md`，Git blob `bcfcc6fe4c6b5d56807bd5e47e1101359a5acc71`，17676 bytes / 269 LF。作者为 `/root/plane_core_successor`。本报告形成后另作真实冻结；以下判决覆盖全文，不是定向核查或作者摘要的复述。

## 1. 完整判决与审查身份

**PASS，严格限于全部印出的有限 smooth-probe Gaussian 观测范围。** ORR1–ORR22、各未编号证明、固定状态与量词、两向费用、signed 一阶/二阶分离和最终非结论均完成手工核对。没有必须修改、可选数学修改、阻塞问题或未解决异议；没有给作者数学修补、改写作者对象或新增假设。本次只产生一条 ORR 完整独立审查，祖先新增票为零。

审者未参加 ORR 的公式、参数、证明、初稿或修补形成。正式 handoff 之前只知道将审一个后继对象；2026-10-13 05:06:00.679913 UTC 才建立本人的五件接收 opening guard。本人此前是其他批次作者及审者，包括 APT/ATW 等作者和该作者 SAC/R2C/OCT/RXT 的审者；当前该作者被安排审本人已冻结的 CWE。这里是公开身份的非盲互审，不是假称彼此不知身份。CWE 没有进入 ORR 前提，本人没有因互审关系转移旧票。审读期间仅问过 base PW 的旧审稿路径，作者回复未定位；未交换 ORR 新推导或修补。

本人新鲜全文读完作者四核心 820 LF 及 postread 73 LF，共 893 LF。直接来源新鲜全文是 SD 主文 590 / 完整审稿 246、DR 主文 372 / 完整审稿 164、base PW 主文 431，共 1803 LF。另有准确的非 operative 比较范围，详见第 8 节和个人账；没有继承作者、root 或旧审者的读域。没有运行数学、有限枚举、CAS、模拟或收到的程序。

## 2. ORR1–ORR5：真正完整密度、方向及固定外极限

约定 `(T_pi sigma)_x=sigma_(pi^{-1}x)` 后，推前密度在新自旋变量上的作用量为原边 `{x,y}` 映到 `{pi x,pi y}` 的作用量。因此 ORR2 的正项是 `E_pi \ E`、负项是 `E \ E_pi`，方向正确。有限个有限块只改变有限边；选包含支持及其邻域的自由盒后，顶点置换是盒内全配置的双射，两个配分函数严格相同。因此这里没有遗漏的自由能正规化，`mu exp B_pi=1` 是精确式。

每个固定 a 的置换必须先固定，再取自由外盒极限。其密度是有界 local 函数，先与 cylinder test 相乘通过局部极限，再用 monotone class 延至 bounded measurable spin test，所写顺序成立。常数可以随块数和 a 爆大，稿件没有把这个固定 a 的有界性当成统一小参数。没有用 Gibbs 对任意块置换的不变性替代 pushforward 恒等式。

Schwartz 系数在固定 a 绝对可和，故 X 与 D 是原无限自旋上的字面可测量。重新编号给 `D(f)=b_a sum_x [f(a pi x)-f(ax)] sigma_x`，与 ORR6 一致。f_i 可以重复或线性相关；加入正的 eta² I_m 噪声后 p 与 p^pi 处处为正，因此不需要 probe Gram 矩阵可逆。

ORR5 的 conditional RN 恒等式保持原 sigma 与独立 Gaussian kernel：对任意 bounded observed test 积分时，`mu[r_pi F(X+eta G)]` 正是推前自旋 law 下的原观测，亦为原 sigma 下 `F(X+D+eta G)`。这不是把 r_pi 替换成某个潜变量上的 shift likelihood，也不是只保留有限多项式系数。完整观测 density 的定义正确。

## 3. ORR6–ORR9：实际零电荷 signed 源与联合指数矩

每块内部 pi 是双射，故该块的 j_f 总和精确为零；各块之外 j_f 为零。这个性质比总源为零更强，且由具体块结构而非只由 displacement bound 得到。SD4–SD5 的偶 torus gradient Gaussian domination，在每条无向边计一次的约定下给 `t² E(j)/(2 beta_c)`；扩展到指定临界自由态使用其明确的 critical uniqueness 链。ORR 只需有限零总源，不使用 SD 非零电荷补偿或其后独立性贡献有特殊边界的 SD33b。

对每块减去 h_B，Cauchy–Schwarz 加块内 Poincare 给 `E(j_f) <= C M_a² ||j_f||²`。内部边预算因块互不相交而至多全局 Dirichlet 预算；不会多出块数或跨块 exterior 项。位移至多 sqrt(3) a M_a，且 a M_a<=1 保证线段上的 Schwartz 权统一可比。于是 `|j_f(x)| <= C a M_a q_8(f)(1+|ax|)^(-8)`，平方求和给 `C M_a² a^(-1) q_8(f)²`，再乘前一 M_a² 正是 ORR8 的 M_a^4 a^(-1)。任意位置与任意有限块数都被整个格点上的可和权控制。

对每个 u，真实 signed 源为 sum_i u_i j_fi，仍逐块零电荷。梯度 seminorm 的 Cauchy–Schwarz 给 `q_8(sum u_i f_i)² <= |u|² sum q_8(f_i)²`，故 ORR9 的**联合全实指数矩**成立。这里不需要从固定 p 的 Lp 常数推指数矩，也没有从 mgf 不等式推出任意阶逐系数不等式。b_a 可为任意实数，平方进入 V；V=0 时各方向 mgf 迫使 D=0，零误差约定正确。

## 4. ORR10–ORR15：实际投影、Gaussian 完全平方与余项

在固定 sigma 下，观测 shift 的 density ratio 为 `L=exp(G dot D/eta-|D|²/(2eta²))`。给 Z 条件化后，其 numerator 恰为 `mu phi_eta(z-X-D)`。D 可以完全依赖 X；所需独立性仅是原 Gaussian noise 与 sigma 独立。ORR10 与 ORR5 只说两个不同潜变量表达有同一观测投影，稿件明确没有声称 `r_pi=L`。

设 Y=G dot D/eta、t=|D|²/eta²。固定 D 的 Gaussian 积分给 E L=1、E L²=e^t、E Y=0、E Y²=t、E YL=t。展开平方即得 `E(L-1)²=e^t-1`、`E(L-1-Y)²=e^t-1-t` 和 `E[Y(L-1-Y)]=0`。ORR12 三式常数和方向正确。本文没有把这种给 sigma 的 Gaussian 正交性假定为给 Z 投影后的正交性；后续只使用 conditional Jensen。

用独立 H 写 `exp(s|D|²)=E_H exp(sqrt(2s) H dot D)`，再使用 ORR9，是正 integrand 的 Tonelli 运算。条件 `2sV<1` 下 E_H exp(sV|H|²)=(1-2sV)^(-m/2)，ORR13 成立。q<=1/8 时 W=|D|²/V 满足 E exp(W/4)<=2^(m/2)。Taylor 的非负 integral remainder 给 `e^(qW)-1-qW <= (q²/2)W²e^(qW)`；`W²exp(-W/8)<=256` 足够推出 ORR14。没有从一个 mgf 上界中减去未知均值来错误控制余项。

ORR9 的中心 directional sub-Gaussian 界给 E|D|²<=mV，二阶导数由已有指数尾合法化。Conditional Jensen 配合上述两种平方积分给 `||R-1||² <= (1-2q)^(-m/2)-1 <= C_m q`、`||A||² <= m q` 和 `||E|| <= C_m q`。最后一个是 norm 的 q 阶，非仅 q^(1/2) 阶；它来自完整二阶 Gaussian remainder，正是后续 a^(-2) 结论所需。m 固定时，中值定理在 q∈[0,1/8] 上给有限 C_m。没有未披露的 X moment 或 field-tightness 前提。

## 5. ORR16–ORR17：两向费用与 signed test 的真实 law

正向 bound 对应 chi²(Q||P)。反向直接在同一原 mu 上以 base `X'=X+D`、reverse displacement `D'=-D` 应用相同 Gaussian 论证，观测 endpoint 正是 P。D' 保留 ORR9 的全实 sub-Gaussian 界，因此得到 chi²(P||Q)；无需、也没有在非齐次推前状态上新假设 Gaussian domination。两向 KL 分别由 log t<=t-1 的 usual chi-square upper bound 得到。每方向分母都是它自身的真实正 Gaussian-mixture density。

ORR17 左侧使用 ORR5/10 与同一原 mu⊗gamma 对 F(Z) 积分，其差就是 E[E(Z)F(Z)]。Cauchy–Schwarz 得打印的 C_m q 费用。对任意 L²(P) test，R∈L²(P) 保证改变 law 的积分绝对可积，bounded truncation 合法；不需要假定 F 在 Q 下另有 L² 界。对光滑且一阶导有界的 F，给 sigma 做 Gaussian integration by parts 时 D 是常量，正得 `E[D dot grad F(X+eta G)]`，没有额外 eta 因子或符号翻转。这里支付的是完整 signed density 的 nonlinear remainder，不是让 signed first response 本身消失。

## 6. ORR18–ORR20：全部 mesh、块大小和噪声量词

代入 `b_a=c a^(3-Delta)`，V/eta² 的尺度准确为 `M_a^4 a^(5-2Delta)`。设 `M_a^4 a^(3-2Delta)->0`，则 q_a=a²乘该趋零量，故 q<=1/8 最终成立。第一 norm 除以 a 后为 `C M_a² a^(3/2-Delta)`，其平方正是上述假设；第二 remainder norm 除以 a² 后为 `C M_a^4 a^(3-2Delta)`。因此 ORR19 两个结论在同一完整实 mesh 家族上同时成立，无需另抽子列。固定 M、Delta∈(1/2,1) 包含在其中。

剩余 A/a² 的现有上界是 `C M_a² a^(1/2-Delta)`，ORR20 次幂正确。即使固定 M，该上界在所需 Delta 区间也不给消失或统一有界性。稿件明确不把增长的 upper bound 当实际 lower bound。对随 a 改变而 L²(P_a) norm<=1 的 test，ORR17 同一个 operator norm 估计仍可除以 a²，故该 uniform test statement 合法。

Gaussian 代数本身允许 eta 随 a 变而要求 q<=1/8；核心归一化结论明确固定 eta>0、m 和 probe list。它不通过 eta→∞ 隐藏响应，也不声称 vanishing-noise 或 growing-m 的统一估计。没有 field law、非零 covariance 或 moment convergence 的未列入假设。

## 7. ORR21–ORR22、全部范围文字与实际原题缺口

DR17 的 plaquette anchors 可置入互不相交 side-two cubes，N_a约为a^(-3)。DR6–9/18 的完整原 law 分离证明已亲读：中间真实非负耦合的逐点有限能量、给 core exterior 的真实条件独立、variance tower 和 affinity 都保留了原外态，没有用 KL 下界错误代入 Pinsker。它给原 full-spin TV→1，与 ORR 的 fixed smooth noisy-probe chi²→0 可同时成立。这里不需要依赖未作为本稿前提的 PRC 审票，也不需要运行有限 checker。

ORR22 的右式确为旧 exchange-stress E17–E20 的正逆局部循环 signed density sum，其左式是同时置换的完整正 density。本文没有删除跨块 nonlinear factors，没有声称两个表达相同，更没有将 A_a 匹配为唯一应力插入。本文的新分析发生在完整 finite-dimensional observed density 层面，不控制未观测 exterior spin record、全部 raw-density norms 或持续增长的 microscopic observation list。

FT 的 finite auxiliary source transport 与其 FT29 的剩余 conformal response、RT 的原 retained-cycle 标量腿及未付 stress matching、GO 的 coordinatewise pure-field posterior 适用范围，按第 8 节的准确有界原文核对，与这里的非结论相符。这些不是 ORR 定理前提。ORR 的 microscopic bounded-block physical displacement趋零，不是固定宏观旋转/SCT。没有推出 stress identification、Möbius/Weyl covariance、field existence/uniqueness、pure-power normalization 或 non-Gaussianity，O1–O5 与 PS16 状态维持 OPEN。

## 8. 完整来源与有界来源的个人读域

全部 source body 固定在 `35f87d3788a8f96c278efccab56869ddf112e7c2`。本人独立 fresh GitHub 取回并与作者保存的原字节核同的成功完整 body 共九份；这不表示九份都做了全文数学审查。

| 来源 | 本人实际新读 | 本次采用范围 |
|---|---|---|
| SD main / review | 590 LF 全文，分 1–210、211–430、431–590；246 LF 完整审稿 | 零总电荷 signed-source mgf、指定临界态、Dirichlet 变分；其余已读但不递归采用 |
| DR main / review | 372 LF 全文，分 1–215、216–372；164 LF 完整审稿 | 块内零电荷费用、原 endpoint law；ORR21 另用其完整 TV 分离证明 |
| base PW main | 431 LF 全文，分 1–220、221–431 | 已有 Gaussian projection/first-component 方法归功；conditional norm-limit、rotation corollary 非本稿前提 |
| FT main | 1–110、270–358，共 199 LF | 固定源输运与 FT29 未付范围的比较；未读完整 FT 审稿，不采用其定理 |
| RT main | 1–75、350–414，共 140 LF | 原 retained-law 范围与未付 matching 比较；未读完整 RT 审稿，不采用其定理 |
| GO main | 1–90，共 90 LF | diagonal-coordinate likelihood 与 dense-readout 禁止转移的明示边界；不采用 diffusion theorem |
| EX main | 237–292，共 56 LF，另关键词导航 | ORR22 的 E17–E20 定义与正规化；不采用其 Ward theorem，不冒全文或整审阅读 |

五份完整来源共 1803 LF；四份非operative比较共 485 LF。加五作者件 893 LF，本轮上述不同实际文本共 3181 LF；重复显示和导航摘要不另计全文。SD/DR 旧完整审稿含读回作者修订与最终批准，主稿当前 published body 亦明示完成审查。本轮没有找到或虚构另一个现代格式 author-acceptance packet。SD33b 的旧 reviewer 贡献排除已读，但 ORR 不使用该块。

base PW 的 `work/review-projected-ward-score.md` 和 base `msg/` 均返回 404。本人又导航 base 根目录、完整 work listing、handoff/output 的完整小树，以及 status/research-ledger 的 PW 命中行；仅找到主稿与旧全文审查的文字记录，没有独立审稿体。作者随后仅确认其旧索引同样没有该审稿。**没有把上述旧 PASS/审查叙述冒记为本人已读完整旧票。** PW 仅方法归功，ORR10–17 的 Gaussian 论证已在本稿与本审查完整重建，因此这个档案边界不留下 ORR 数学前提缺口。

FILS gradient Gaussian domination 和 ADS critical uniqueness 作为 SD 明确、已完整审读的 classical primary chain 使用；没有声称本次新读其外部 PDF 或重新独立证明这些公认定理。新的 nine-body API 验证与 source-copy equality 在个人来源账和 remote 账中分列，不继承作者的 API 成功或语义读深。

## 9. 保全、执行与最终范围

五作者原件及接收副本身份由 opening guard 固定；暂停的 `observed-remeshing-response.md` 只按作者文本变化记录作为 custody 对象，不作正式证明或多出一稿的审票。最终保护记录只声称本人实际核过的路径，绝不继承作者 730 个路径的全核声明。两个禁用原 TCL-review 目录没有打开、hash、复制或遍历。

本报告、本人来源账及 remote 核验在完整自读后另作真实 freeze 和 postread。报告自身形成不是给作者修补；作者没有在审查中改稿。所有旧冻结和 CWE 保持原样，source/header 的历史 pending 或 reviewer 贡献状态没有回写。

**最终判决仍是完整 stated-scope PASS。** 必改=0，可选数学修订=0，阻塞=0，未决异议=0，审者修补=0，作者改稿要求=0，新增假设=0。一条新 ORR 独立审查、零祖先票。真正未付的是 a^(-2) 归一化的原 conditional first response 及其 stress/conformal identification，而非本文已经控制的 complete-observed nonlinear remainder。
