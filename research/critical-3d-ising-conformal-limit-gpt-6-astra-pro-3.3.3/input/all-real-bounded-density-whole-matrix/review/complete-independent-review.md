# ARB-v1 完整非作者审查

审查人：`/root/blc_adoption_recovery`；unit：Ising 3.3.3。当前 `/root` 是 ARB 唯一新应用作者。本审查针对正式交付的整篇冻结稿，不是一个引理的复核，也不增加 F5/FQE/WD/WMJ 的来源审查票。

## 1. 整篇结论与精确对象

**PASS within the stated scope，接受未修改的 ARB-v1。必改项 0，阻塞项 0，未解决数学异议 0，建议作者修补项 0，新增证明假设 0。** 这是一份完整非作者审稿的一票；此前两份纯来源准备、作者自检、WMJ 的旧审查与 root 接收均不计入本票。

| 正式审查对象 | Bytes / LF / CR / final LF | SHA256 | Git blob |
|---|---|---|---|
| `all-real-bounded-density-whole-matrix.md` | 12675 / 160 / 0 / true | `b45b0300310bdd1aa5d1c1e7acab3855123068b7fcc88114b2c57ee04e2de2e3` | `9b6e7dc9c13c9b5ff7d5e31ab14047395538c666` |
| `candidate-freeze.json` | 15665 / 447 / 0 / true | `4a3f6446a19ae1276f68e7205f3e38181372cfe8394c4307fb634da365565d12` | `a440d918cc2258e32f46f0c4197dc6e6304d5293` |

候选在 2026-10-12T22:39:31.927032+00:00 冻结，12 个成员加 freeze 共 13 文件。本人在正式交付后完整亲读其全部 13 文件 / 1364 LF，包含全部 ARB1–15、所有未编号段落、完整八组请求、作者自检、形成与后到 source-ready、两个来源 specification、初始 receipt、最终 freeze 和两份惰性程序文本。61 项实际身份比较及 1 个完整候选集合检查，0 差异；该结果的全部 866 LF 内容已亲读。身份检查不是数学证明。

通过的实际新结果是：对一个固定有限 B，真实 precolor 行满足 `0 <= j_R <= min(B,xi_R)` 时，FQE 的原池第五矩及原 physical marginal 的 factorial 矩支付三个原联合成本，从而把 WMJ 的全矩阵比较和 WD 的原观察弱强度误差统一推广到每个实 R >= 1。FQE 的原非线性能量上界又给该全矩阵的全 surplus 上界。这里没有支付任何正 J、正响应、surplus-collapse family 或原共形极限。原问题仍 **OPEN**。

## 2. 非作者身份与实际来源深度

本人在看 ARB 前已经分别封存 F5/FQE/WD 准备与后到 WMJ 准备，freeze SHA256 分别为 `b89635ddd9917cde69ea01514a76871a58c0bf141333a029ccced3410755cc52`、`48ae9f296dd7e837848caeb5030a146fa10cf39f77555c752f7baf445b6992c1`。第二包等到实际 WMJ 作者接受正式交付后才封存。两个包均 0 新数学、0 预票，并排除当时 live ARB；本次直接核验其固定身份和实际使用的旧来源。没有回写先前角色。

我知道课题方向，不称主题盲审。过去的完整 QRC/CQA 非作者审查与 BLC 续接接收不使我成为 ARB 作者。当前 parent 是本稿作者；WMJ 的作者 `/root/positive_response_recovery`、整审者 `/root/p70_source_recovery`，以及 peer 3.3.6 WD 的同名 root 均按各自实际角色区分。本人没有在交付前给 root ARB8、任何新应用步骤、参数、修补或推荐 verdict。

直接数学来源的四套 main/完整 review 共 **1917 LF**，四份实际作者接受共 **498 LF**，合计 **2415 LF**，均为本人此前确实完成、当前字节相同的全读：F5 292/104/198，FQE 270/115/156，WD 405/268/56，WMJ 251/212/88。此次另重读 FQE 主文第 1–180 行、WD 主文第 1–150 行、F5 主文第 170–292 行，重叠不作新的整篇计数。其余当前 source-ready 及来源角色对象的实际全读列在 `source-reading-and-scope.md`。

采用的是这些全读原文的明确合同。F5 更深 FTD/Defect/CTP 链、FQE 的 LQE/PPD 等证明、WD 的 P64/UB 及 WMJ 的 MPC/CFK 机制，在本审中不被另加新结论或独立祖先票；所需 fixed-R/kernel/countable 契约已经由实际全读的直接来源给出。原 source reviewer 的递归阅读不变成本人新阅读。

## 3. ARB1–3：同一原实验、固定行类与条件商

ARB 沿用全 Gaussian 的原 V 和 lambda，两个独立有序 prior、初始 sourced-plus-vacuum 完整整数流、实际后续 residual sources、ordinary completion 和 beta。物理标签重合只影响 source parity，不删原 ordered 求和项或增添观察噪声。E 保留原 root 和 queried-zero endpoints。完整正偶数流不被删去。

ARB1 中 X 是原池 W_E/lambda，U 是原 M_1 M_2/V，rho 来自完整 augmented components；它没有把 F5 的完整 raw generating component 当作 rho 的组件。原 kernel 在 full graph、完整 raw components 上先给独立 fair q，再用原 equal-color coins 增广，最后给 augmented components 独立 first signs。没有先揭露 Omega 后仍称 q 独立。

ARB2 清楚把一个固定 B > 0 写成类的条件。RPF 真正的 chi/minimum-hit 行及其允许 mask 必须同时保持 j <= xi 和 j <= B；原 caps/guards、retained/source/late masks、实际已答 decrement、integrated hit probability 和 ordinary future 都保留。WMJ1–5 的每固定 R 行合同容许此类，正 retained mass 的 corridor 条件不被拿来作为全实正质量定理。ARB 也没有把 uncapped row 说成有固定上界。定理可应用于所给真实行，而不保证其中存在正响应行。

因为 P_R 是概率且 E xi <= 3，m <= B 和 m <= 3 同时成立，故 M_B = min(B,3) 正确。j 可依赖 beta 未显示的 currents/targets，但必须 precolor，并在改变 alpha 时保持同一完整行。它不能看 q、first signs 或 Gaussian noise。这里的有界性不需要 j 是 beta 可测。

在 d_beta > 0 时，ARB3 的实际 C_zt 正是 E[j U sigma_z^1 sigma_t^2 | beta]/d_beta。将隐藏 j 放到外面会改变条件律，原稿没有这样做。dnu_j 的总质量是 m；所有 H、J、能量及响应均未除以 m。原 Gaussian root 保证 supported W_E > 0；形式零池及零质量直接置零，不定义除零商。固定 R 的 |U| <= W_R^2/V_R、X <= W_R/lambda_R 同时保证后面的固定-R 总和可积。

## 4. ARB4：第五矩确实是整个原池的全实输入

F521 先在每固定实 R、固定物理 root 上完成 outer-volume 到完整 current-component record 的 passage，再混合原 ordered root/endpoint prior，最后才取所有实 R 的 supremum。原 infinite lambda 与实际 finite root denominator 的不同角色没有被改动。本稿只用已支付的原 pair-law 第五矩，不另取统一 component-TV 速率。

真正从 raw component 到池的是 FQE2–5：只对 raw component 的非负函数，未用的 target prior 与 ordinary record kernel 各质量一；然后在原 unselected parity field 下用 p_D W_E <= E[W_T | H_par]、T subset K_a 及条件 Jensen。这个结论支付 queried zeros，不能改成 pathwise W_E <= W_K 或在 j 条件下再用同样 padding。ARB4 直接取已完成 FQE5，之后才插入 j，顺序正确。

常数确为 p_D = tanh(beta_c)^2，C5 = (73368 + 259 * 10^12)/16，K5 = p_D^(-1) C5^(1/5)，所以 E X^5 <= K5^5。附加 probability kernel 不改变 X 的 P_R marginal。没有把第五矩 ceiling 升格为第五矩 UI、任意高阶池矩或指数矩。

## 5. ARB5–7：来源偏置与 first-sign 条件域

FQE7 明确提供的是隐藏 mark 后的 physical marginal `barP_(q,Omega) = rho B_(q,Omega)`，不是全 integer-current 或给定 beta/j 的 density。rho 是这个 marginal 的可测函数，因此对于每个整数 n >= 1，E_barP rho^n = E_B rho^(n+1) <= (n+1)!。这正是 ARB6 的额外一阶；不能写成 n!。

固定全 pre-sign 数据后，j 和 X 已固定；令 S = sum_C W_C^2。两个 magnetization 分别为 sum W_C epsilon_C 和 sum q_C W_C epsilon_C。fixed q 只翻转第二组系数的符号，因此每组独立 fair-sign sum 的二、四、八矩分别不超过 S、3S^2、105S^4。对两 magnetizations 应用 Cauchy 得

\[
E_\epsilon|U|\le S/V=\rho,\qquad
E_\epsilon U^2\le3S^2/V^2=3\rho^2,\qquad
E_\epsilon U^4\le105S^4/V^4=105\rho^4.
\]

此处从未假设两 replicas 在 selected law 下独立。四、八矩的 even-multiplicity 展开由对应 Gaussian moment 支配，是 WMJ15/WD23 所述同一 sign payment。每固定 R 下 sum W_C <= W_R，故有限和极限可由支配收敛通过；这一步发生在已经构造的 complete kernel 上，不从 current cylinders 单独推出完整组件定理。

## 6. ARB8：三个联合成本逐一成立

先在原 full probability 上以 j <= B 去掉 j，再使用 ARB7 的 first-sign 界。这样留下的是该同一概率上的 X/rho 联合矩，而非声称二者独立或把 physical density 转到 current space。

| 原成本 | 条件 sign 界后的矩 | Holder/Cauchy 与已付矩 | 最终常数 |
|---|---|---|---|
| E[j U^4 X^4] | 105 B E[X^4 rho^4] | 指数 5/4、5；使用 E X^5 和 E rho^20 <= 21! | K_B = 105 B K5^4 (21!)^(1/5) |
| E[j U^2 X^3] | 3 B E[X^3 rho^2] | 指数 5/3、5/2；使用 E X^5 和 E rho^5 <= 6! | D_B = 3 B K5^3 (6!)^(2/5) |
| E[j |U| X^2] | B E[X^2 rho] | Cauchy；(E X^4)^(1/2) <= K5^2，E rho^2 <= 3! | T_B = B K5^2 sqrt(6) |

第三行中的概率空间 L4 <= L5 因 P_R 的质量为一而成立，不是在质量 m 的 selected measure 上无条件使用。第一行的 rho 次数是 4*5 = 20，第二行是 2*(5/2) = 5；额外 source factor 因而确为 21!、6!，没有遗漏来源偏置。所用阶数都固定有限，常数无需优化，也没有以 growing order 的 factorial 界推出指数池矩。

所有原 marginal 上界均已在每实 R >= 1 统一支付，B 也是一次固定，所以三个常数在该真实类上统一。这里不再需要 CMU 的 corridor mixed moment：被 B 支配的是原 j 本身，没有把 E xi <= 3 错当成 xi 的二阶或更高阶矩。若让 B 随 R 增长，表中常数也增长；本稿明确排除由此作无条件 uniform 推论。

## 7. ARB9：完整矩阵而非单一方向

WMJ9 在每固定 R、完整原核平均后给实际 selected C_zt >= 0。其证明域是固定原 N/coins 后的 independent raw colors，随后再经非负 precolor j 的真实条件 tower；无 corridor 正性假设。因此 ARB 可以使用它的 fixed-R 版本而不搬用 WMJ16 的旧 uniform K_D。

对于实际 ordered pool pairs，eta = w_z w_t/W_E^2 是概率，Lambda = nu_j eta 的质量是 m。g = X C_zt >= 0 满足 integral g = J、integral g^2 = H；实际 Q_beta 下 Jensen 给 integral g^4 <= E[j U^4 X^4]。这不是用 integral H_beta^2 代替所需的逐 entry fourth moment。

对 g^2 = g^(2/3) g^(4/3) 用指数 3/2、3，便得 H <= J^(2/3) K_R^(1/3)；再以 ARB8 支付 K_R。finite-measure Cauchy 的另一式才是 J^2 <= m H。上界没有额外 m。零 m 或零成本时直接给零量；J = 0 时由非负 g 或已得不等式推出 H = 0。真实 Gaussian pool 权重正，不产生额外零权方向。

WD 的 A 对 e tensor e 的 Hilbert–Schmidt 分解仍为 H_beta = k_beta^2 + ||A - k_beta e tensor e||_HS^2。ARB 控制整个 H，所以也控制余项；不是删去一个非负余项后反向估计整个矩阵。没有新 positive-semidefinite 结论。

## 8. ARB10–11：原观察、每固定 R 的 WD 定理及系数

WD7 的第一式明示每个实 R 的真实误差为 12e alpha E[j U^2 X^3]；WD9 后续 prose 明示第一式在 corridor 外也成立，成本为 2 alpha E[j |U| X^2]。旧 corridor 只用于该文随后的统一 M_D 常数。当前手稿从这两条固定-R 定理代入 ARB8，得到 L_B = 12e D_B 与 2 T_B，未非法推广一个只在 corridor 内成立的 expansion。

原输出始终是 beta 和原两 Gaussian pool channels，一物理 site 每 replica 一份 noise。B_beta 由真实 selected 条件矩阵作为 beta 的确定可测函数；reference G 仅定义其 L1 系数，F_quad 用的是实际 Y。hidden currents/target 没有被额外展示。WD 的 countable-observer 构造及实际输出版本已由旧全读 main/review 接收；这里既不重选 conditional law，也不把一次有限维形式求和当作新的无限维证明。

WD 的 small alpha-X expansion 与 large alpha-X phase upper enlargement 保留原证明用途。该 enlargement 不成为新观察；原 errors 用 polynomial costs，不需要 E exp(cX)。因此代入 ARB8 对每个有限 alpha > 0 都合法；有界测试的 signed response 在误差超过主项时未被断言为正。改变 alpha 前先固定完整 j_R，旧 mask 参数不随 channel strength 偷换。

旧 Gaussian bilinear moment 给 E_gamma B_beta^4 <= 9 H_beta^2，故 sqrt(H_beta)/3 <= E_gamma |B_beta| <= sqrt(H_beta)。而 k_beta >= 0 且 k_beta <= sqrt(H_beta)，先逐 record 比较再积分，得 J/3 <= B。上界由 nu_j 上 Cauchy 得 B <= sqrt(m H)，再用 m <= M_B 与 ARB9 得 ARB11。没有把均值移入平方根后作错误反向 Jensen；系数 B_(R,j) 与 vacuum law B_R 的角色也已区分。

## 9. ARB12：五个正下极限的每一方向

固定 B 时，M_B 和 K_B 为有限正数。由 ARB9，J 有正 floor 则 H >= J^2/M_B 有正 floor；H 有正 floor 则 J >= H^(3/2)/sqrt(K_B) 有正 floor。由 ARB11，J 的正 floor 推出 B 的正 floor，而 B 的正 floor 配合 B <= sqrt(M_B) K_B^(1/6) J^(1/3) 也推出 J 的正 floor。

对任意已给定的 diverging real-radius family 和 deterministic positive alpha_R -> 0，ARB10 的绝对误差趋零，所以 E/alpha_R^2 与 H、两个 response/alpha_R 与 B 分别具有相同的正 liminf 性质。上述两向比较串起了全部五项，不要求再限制 R 与 alpha_R 的相对速度。它没有构造一个 collapse family，也没有支付其中任何一个正前提。

这五项均未除以 m。零质量子列使所有量为零，正 floor 自动不能成立，不造成条件概率的除零。当前统一估计如再除以 m，需要另付正质量下界来保持统一误差；文中没有隐去这一代价。alpha = 0 的原能量和响应为零；ratios 的使用范围始终是 alpha > 0。

## 10. ARB13–15：全 surplus 与正确的固定强度极限

由 j^2 <= B j，B_(2,R)^2 = E_P j^2 <= Bm <= min(B^2,3B)，所以所述 L2 norm 上界准确。FQE 的通用 precolor density 定理不要求这个 j 来自其特定 attachment 实例；这里的实际有界行符合 FQE6/9。q = 2 严格位于 q > 5/3 内，p_q = 20，没有取一个未付 endpoint。

FQE10 恰给 ARB14 的同一未归一质量 energy 上界。其常数 C20 = [1 + 2 sqrt(2) (3/2)^(1/20)]^2，Psi20 是 FQE8 的 source-biased modulus；它的零分支和 s log(1/s)^19 -> 0 保证 Psi20(s) -> 0。不是把原 deficit delta 独自当作这个 modulus 的参数。

每固定 R 及其固定 j，让 alpha -> 0；WD7 或 ARB10 的有限实际误差给 E(alpha)/alpha^2 -> H。ARB14 的右侧不依赖 alpha，故得到 H 的界。再用 J >= 0 和 J^2 <= mH 取平方根，给 J <= sqrt(m C20 B_(2,R)) K5 Psi20(s)。这一步没有交换 supremum 与极限、没有改变 scale family，也没有向 m = 0 的条件商延伸；零质量按原定义直接成立。

s 仍是原 vacuum full-field variance 加原 fourth deficit，范围 [0,1] 来自 FQE7。原稿没有声称 delta -> 0 就使完整 variance 消失，没有把 CQA 的 conditional large-component 条件作为已付预算，也没有从这些 upper bounds 推出正 J。ARB14 的非线性能量 theorem 仍归 FQE；本稿新增的是它对 whole H/J 的这项具体应用。

## 11. 自检、形成、来源结束状态与程序边界

完整 41-LF author selfcheck 的每组都与正文一致。三项 mixed-moment 手算的指数与 source factorial 已在 §6 独立核对，原商和质量次数见 §§3、7、10，strength 极限和每方向比较见 §§8–9。没有依靠作者的自述替代本审数学判断，也没有需要作者补写的隐藏假设。

初始 formation/specification/receipt 如实保留 WMJ pending。后到 addendum 绑定已完成的 WMJ main、完整 review 和真实原作者接受；后者在 22:28:01.843882 UTC 冻结，本人的第二来源准备在 22:31:17.936531 UTC 冻结，root 的实际 WMJ 接收在 22:36:42.227862 UTC 冻结，均早于 ARB 的 22:39:31.927032 UTC 实冻及本次交付。由实际已读 fixed objects可核这条结束状态，没有把后到来源倒填成初始已采用。

root 声明 ARB 最早想法在 21:53 与 21:58:10 之间但未单独 timestamp，第一保存更晚；本审不为该 first-thought claim 补造独立证据。root 声明两份来源准备未改公式、仅更新 status prose；本审可以直接确认自己的准备未提供新数学或修补，及正式交付本身的内容/身份，不声称亲读过所有历史 live draft 或亲历作者所有早期调用。

F5 canonical 与其 reviewed raw 之间的一处 FTD-link 迁移、FQE 的两处 link 迁移，在本人第一准备的实际作者接受与 fixed literal register中已全读并核身份；此次完整 root mapping receipt 再次保留该角色，未把两个不同 blob 宣称相同。WD 和 WMJ 的当前 fixed bodies 与本人既有完整阅读逐项匹配。这里不复跑收到的 mapping helper，也不新增那十五套祖先审查。

收到的 45-LF source helper 与 69-LF finalizer 已完整作为惰性文本读完，仅做 file/JSON/hash/inventory 操作；没有被执行、import、source、adapt 或拿作本审代码来源。本审初验程序在阅读它们之前已独立写成、从实际文件全读并运行。作者所述 wrapper parse failure、patch validation failure、过程枚举错误和 recovered combined display 各保持其历史归属，不冒称是本审失败或本审亲历。当前本审无截断、无数学程序、无远端操作；完整执行账另列。

## 12. 全篇覆盖与剩余原问题

`formula-and-request-coverage.json` 逐项覆盖 ARB1–15、五节全部未编号内容、标题/状态、八组请求、自检及所有 packet 文本；`source-reading-and-scope.md` 记录本人的真实完整/保留/重读/仅身份阅读深度。冻结会绑定当前 exact candidate、实际直接来源和本审记录，metadata 次数不作证明次数。

此一整篇非作者票通过的是固定有界真实行类上的全实成本支付及其 all-real whole-matrix/original-output 后果。它不证明 uncapped 或 growing-cap uniformity，不证明任何正原响应，不给出完整 variance-collapse family，也不解决 pure-power normalization、唯一全实 mesh spin field、全部 mixed Schwartz moments、非 Gaussianity、OS/clustering 或规定的共形协变。原始目标仍 **OPEN**。
