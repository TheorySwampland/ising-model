# PCC18 完整四源空间界与 HSA/BAC 幅度余项：限定来源准备

2026-10-09 UTC；Ising 3.3.3；读取者 `/root/transport_review`。本件是已发表来源的限定接入，不是新定理或独审；**新增独审票 0，数学程序 0，收到的 helper 执行 0**。未读取 RM 未冻候选、request 或贡献账本。此前 own110、SO、OQ、FF 等冻包保持原字节。本人的 OQ/FF/KR/RH/AH 作者及 SO 审稿身份不构成这些祖先的新票。

结论先行：**PCC18 真正控制完整初始两条整数流中全部“带四个物理标记的分量”，并不止控制已经查询的位置；其常数和限序与 CT/XC 相合。但它没有控制 HSA/BAC 动态辅助实验中带 (f^2/s^2) 的幅度测度，因而不能支付双弱幅度余项或产生正 odd-spin 幅度。** 下一项尚缺的估计已经由 HSA23 和 BAC21–22 精确指定，不能重新把空间紧性申报成这个估计。

## 1. 实际来源、身份与阅读范围

本轮重新全文读取以下十件既有数学原稿/审稿。此前读过其中部分不等于本轮未读；表中范围均为本轮实际无截断全文，重复显示只计一次。规范发布横幅包含在其 LF 数中。

| 本地别名 | 全文 LF | 固定 Git blob | 用途 |
|---|---:|---|---|
| CT / CT-review | 243 / 296 | `2b6493be12992cd915ec327625fee959b443fab1` / `6e9002d5d4fcde6cc5ec0131b3ea6185c7448fc2` | 全实尺度、无孔外盒、未标准化反射屏与完整分量 |
| XC / XC-review | 308 / 316 | `0a9aab05b2cf9df2afea8df3e56ef6b8ac41bb39` / `618aa821f5dfecbaa516fb14a83902fe0cf3a775` | 四物理标签、三个配对、碰撞质量和杀死推前 |
| FE / FE-review | 215 / 139 | 以 source-ledger.json 精确绑定 | 直接复核 FE11 的两流屏、固定源路径常数和完整记录限序 |
| HSA / HSA-review | 309 / 252 | `2925c3ec80ec2cdd35d5aef4a9a91c3acfcee4c2` / `28fca436d0e09df9ac357b3dd1aafa695a729b69` | 实际命中源集平方支付和未付弱命中幅度 |
| BAC / BAC-review | 350 / 251 | `fb9fcdaa1711dd06aeb98721925f3cd43fcd18bd` / 以 ledger 精确绑定 | 正幅度分支压缩、双锚联合支付和双弱余项 |

上述全文合计 **2679 LF**。PCC 主384/完整审137 LF 保留刚完成 own110 的全文阅读；本轮又直接读主稿 LF150–195（46 LF），不把这46 LF再计作新的完整对象。OQ 主192/审165 LF 保留最近 SO 准备的完整阅读；这357 LF不新计。SO 作者的 `bac-hsa-intake.md` 本轮全文23 LF仅作来源定位，不能继承其阅读或审稿票。

CT 作者为 current_six_degree_continuation 与该链 root，完整审者 retained_profile_continuation；XC 作者为 retained_profile_continuation 与该链 root，完整审者 current_six_degree_continuation。后者同时是 CT 上游作者，其 XC 独审并非第二票 CT。HSA/BAC 作者 audit_scale，完整审者 audit_native；BAC 审稿记录仅修改旧 RB 审者归属的来源账本、主稿数学不变，正确旧 RB 审者为 audit_response。这里报告完整审稿已记录的修订，不声称本轮重新执行其 v1/v2 逆映射。

XC 两件由本轮 2 次 immutable `fetch_file` GET 取得，固定 ref `5529b376b2298f489d2c5f0fec5fdd0cb1dcb665`；CT/FE/HSA/BAC 从已有精确原串复制。所有正文与 root 已取得的同 ref 真树 `2c28e1be622da361be74f93caf60731efd8a400f` 逐 path/blob/bytes 核验，snapshot 本轮未重新获取。详细 SHA256、字节、LF/CR、旧来源路径、当前树绑定及阅读范围见 ledger。各来源后继未声称全仓穷尽检索。

本轮打开官方 [ADC arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，实际核对 §3.2 的式(3.7)–(3.11)/脚注3、§5.1 Proposition 5.1 的 MMS 比较、§5.3 Theorem 5.6 的适用域及显示证明。其滑动红外界明确允许 (d>2, \beta\le\beta_c)，两流无穷体积说明针对固定有限源。只采用这些有限范围，不引入该文的四维 Gaussian 主定理，不声称重新读全篇、ADS 全证明或全部反射正性祖先。web 记录是实际 tool 显示范围，不是原 HTML/PDF 全文身份；primary-scope.json 分别记录。

## 2. CT 的法则和尺度：何处已经付清

固定原临界零场自由态，(w_R(x)=e^{-|x|_2^2/(2R^2)})，(W_R=\sum w_R)，(\lambda_R=\sum w_RG)，(V_R=\sum w_R(x)w_R(y)G(x-y))，(Q_s=\{|x|_\infty\le s\})。CT2 的 MMS 与滑动输入给所有充分大**实数** (R) 的远场界 (G(z)\le C\lambda_R/[R^2(1+|z|_\infty)])（(|z|_\infty\ge R)），且 (W_R\asymp R^3, F_R\le\lambda_R, V_R\asymp W_R\lambda_R)。此段无 H、SQ、白噪声切线、Binder collapse 或 (\lambda_R\gtrsim R^{3/2}) 假设。

CT 的 (\mathcal Q_b) 是先按 (b_xb_yG(x,y)/V(b)) 选**有序物理 marks**，再取源 ((xy,0)) 的两条独立整数流，保留 x 的完整正 union 分量 C；y 也在 C，x=y 时物理根和可能孤立单点保留。其未标准化原子是 (b_xb_yW_{xy}(C)a_C^2)，总量 (V(b))。它不是当前记录条件下的后验、四源 Q、单色 odd cluster 或三个以上独立流的 union。

对每个确定 (0\le b_R\le B w_R/\sqrt{V_R})，CT6 为
\[
\sum_{C\not\subset Q_{MR}}W_{b_R}(C)a_C^2\le C B^2/M,\qquad R\ge R_0, M\ge4.
\]
一般源标准化概率仍需除 (V(b_R))，它可以任意小；不能把包络直接变成统一概率结论。规范全 Gaussian 源的 (V(w_R/\sqrt{V_R})=1) 才给 CT9 的 (\mathcal Q_{w_R}(C\not\subset Q_{MR})\le C_{CT}/M)。

CT6 的有限图增强只对**包含 (Q_{\lfloor MR\rfloor}) 及其外顶点边界、内无孔洞**的有限诱导自由图成立。系数仍以无限原 (V_R) 定标，故规范有限图概率必须是 (C_{CT}V_R/[M V_H(w_R|H)])。CT6/XC19 没有删掉该比率；只在固定 R 的真实外盒极限后比率趋1。动态 NS 的 (C_k-e_k) 通常有内部删边，不能套此有限图统一断言。

CT 的屏机制在 FE11 与完整 FER 中可直接核：未标准化出界质量由同一大偶环面上的六个反射二点型控制，每面系数2；外部加边使补域/全域分区比降低、避交量降低。它不是 current FKG，也不是六个不同实验。CT 先用 (Q_{MR/2}) 原系数截源且支付 Gaussian 尾，再用反射距离至少 MR 与真实 (V_R) 除掉源尺度。因此 (C_{CT}) 吸收12个面/屏因子、MMS/红外和 Gaussian 比较常数，只依固定模型，既非1也没有可用的显式数值。CT11 的 (M^{-1/2}) 是另一项平方 Hilbert 坐标尾，不是这里的分量概率。

## 3. XC 的三个配对和完整四源事件

在有限初始图和完整相同非负源下，XC6 的
\[
d\mathsf M_{4,0}=\frac{w_aw_bw_xw_y}{V^2 Z_0^2}\omega(n)\omega(m),\quad\partial n=ab\triangle xy,\quad\partial m=0
\]
质量是 (c=E X_w^4/V^2=3-2\delta)，**不是概率**。PCC 的完整改变源扩展 \(\bar N\) 正是该对象。它的四 marks 不是独立 (\pi\otimes\pi)；除 c 才得到完整改变源概率，其共同记录推前才是 proper Q。

在 marks+total-current 空间给每条边的每个整数复制加标签。每个可行颜色分配有同样的 cycle-space 计数。所有四个物理出现要么落在一个分量 A，要么在两个各含两次出现的分量 S；取消的 parity labels 不能从物理计数中删除。三个带标签配对 (ab|xy, ax|by, ay|bx) 各有质量1，且
\[
\sum_\pi\mathsf M_\pi=\mathsf M_{4,0}+2\mathsf M_{4,0}|_A,\qquad \mathsf M_{4,0}(A)=\delta.
\]
在 S 上恰一个配对可行。保留其一块完整分量及两色内部整数数据，求和另一对源，外部恰贡献 (Z_0(G\setminus C)^2V_{G\setminus C}(w))。该边际是 ([V_{G\setminus C}/V]\mathcal Q_w\le\mathcal Q_w)，不是“两块独立”或任意条件分布比较。

故对任意确定 U，XC10 控制的是**任一带四物理 marks 的完整初始正分量**离开 U 的事件：
\[
\mathsf M_{4,0}(E_U)\le 3\times2\,\mathcal Q_w(C\not\subset U)+\delta.
\]
它不要求已经沿查询走到远处，不是只看 stopped trace；但不涉及所有未标记 vacuum 分量。取 (U=Q_{MR}) 就是 PCC18 的 (6C_{CT}/M+\delta_R)。若写作完整 proper Q 的概率上界，右边须再除 c。一般全实 R 的该上界保留 \(\delta_R\)；只有在指定 \(\delta_R\to0\) 族上，才能由它获得先 R 后 M 的相应消失尾。CT 的 pair-component 界本身没有此 collapse 条件。

## 4. 从完整分量到 PCC 可预测空间旗标

PCC 使用原 nominal NS，两色实答均保留。奇答把新 charge 接到初始 a/b 的正 union，double-zero 不新增 charge；杀死答案的 query origin 在回答前已经选定。CP-consistent 的新投影 gate 若收到奇附件源，则该 target-free 附件内实际第一残余源等于 nominal 源；其有限正分量 parity handshake 把 gate 接到某个原已 rooted 的 charge。因此投影源、既往/current origins 与四 marks 都被初始带标记完整分量控制。

在无限附件上这一 gate 论证需要 KS/固定两流分量有限性；不能对无限分量直接作 parity 总和。FE 的固定源推前密度也不能删去：它含所选连接路径的 (t^{-2|\Gamma|}) 因子，虽足以逐固定源构造和完整记录 TV，却没有历史源均匀常数。这里复核 FE/FER 的明确证明范围；KS/ID 的其余全文保留原 PCC/XC 审查链，不伪称本轮全部重新阅读。

PCC 的可预测 (S_M(k)) 只记录当前/过去信息。首次空间失败被完整分量 E_U 包含；PCC10 的 first-hit measure 比较随后给 (\mathfrak D(S_M^c)\le\bar N(E_U))。这不是在 D 样本上条件化一个未来 N 续接。另一边端点和 toggled prospective source 需一格 buffer (Q_{MR+1})。CT/XC 的事件是完整的，因此保留最后 killing-query origin 并无问题；具体停止仍不能变更：PCC 保留 likelihood overshoot，prospective covariance 失败的答案不读。HSA/BAC 的 RA 最后 answered overshoot 只能在各自原 mask 内使用，不能声称与 PCC \(\nu\) 相同。

固定 R/M 的无限体积 upper bound可先取有限 marks/有限正路径 witnesses，通过原 free-current cylinders 后作正 Fatou，再增大有限集合；规范 V_H 和四阶矩按固定 Gaussian \(\ell^1\) 收敛。此路不要求局部弱收敛直接推出整分量事件等式。XC 的全时钟等式另需 KS 的 killed-tail 无损，不从上界 Fatou推出。所有 R 极限在固定 R 的原法则与完整源构造之后。

## 5. HSA/BAC 的对象为什么不能与上述分量替换

| 对象 | 图、源与取样 | 被估计的质量 |
|---|---|---|
| CT \(\mathcal Q_w\) | 原初始完整图；源pair+vacuum；原有序 pair prior | 完整带根分量概率 |
| XC/PCC \(\bar N\) | 原初始图；四源+vacuum；权 \(w_aw_bw_xw_y g(abxy)/V^2\) | 质量 c 的完整改变源测度 |
| HSA 辅助根 | 每个实际前缀的 \(D=C-e\)；源 \((uv\triangle xy,0)\)，u/v是该查询端点 | 条件于当前 prefix/target 的新辅助概率 |
| HSA \(\nu\) | 原 \(\mu\) 历史、\(w_xw_y/V\)、每步 \(th/d^2\) 与辅助事件 E | 总量 \(\nu(1)\le l\le\delta\) 的联合测度 |
| BAC \(\Lambda_C\) | 同一局部辅助数据，再乘 \(f_C^2/s_C^2\) | 无符号根幅度；不是概率 |

HSA 的辅助 event E 是 u/v 在 D 的 total support 中不连通；此时两个完整根簇 U 捕获四个 formal roots、外部两流为 vacuum，但它们不是初始 \(\bar N\) 的 a/b/x/y 簇。实际残余 S 是任意有限偶集，\(W=S\cap U\)，\(\chi_C=g_C(W)\)，\(f=g_{D\setminus U}(S\setminus U)\)，\(B=f^2/s_C^2\)。空 W 有 \(\chi_C=1\)，奇 hit 总数的幅度为0；不能把 NS S 当固定一对。

HSA13 支付 \(\int\chi_C^2 B\,d\nu\le l\)，强 hit 类费用 \(\varepsilon^{-2}l\)；HSA23 留下 \(\int_{\chi_C<\varepsilon_R}B\,d\nu_{rest,R}^{\sigma}\)。基准小质量 \(\nu(1)\le\delta\) 不给 unbounded B 的积分或空间尾。即使某同律空间尾已知很小，也不能省略幅度的联合可积性。

BAC 只对真实 target-blind 有限 one-vertex branch 分解作恒等式，不实际擦除 NS edges。不同 target fibers 保留两种路由 \(v_{xy}\) 与 \(R_{xy}\)，正测度推前精确为 \(\Pi_*\Lambda_C=R_{xy}\Lambda_B\)。同 fiber 幅度为0。对依赖完整 branch 数据的旧 \(\chi_C\) 过滤，需保留幅度偏置 branch kernel；不能仅因原分量contained就删掉它。

BAC16–21 支付 \(\chi_C\ge\varepsilon\) 或 \(\chi_B\ge\kappa\) 的联合类，费用是一次 loss 乘 \(\max\{\varepsilon^{-2},\Lambda_*\kappa^{-2}\}\)，\(\chi_B=g_B(S_B\cap U_B)\)，\(\Lambda_*=3M_{RA}/\rho\)。空间半径 M 与 RA likelihood-band 常数 \(M_{RA}\) 在这里必须区分。\(\chi_B\) 不是 PCC 的整个 projected source correlation，也不是 PCC 两种 prospective correlation 的最大值 Z_B；这些不同集合/图上没有被证明的可交换下界。PCC 小 Z_B 的捕获不是 BAC 强 \(\chi_B\) 类的频率。

## 6. 精确仍缺的估计与已排除的捷径

沿同一已指定 H/collapse 族、同原 RA mask/stop、目标权和最后 answered overshoot，取确定 \(\varepsilon_R,\kappa_R\in(0,1]\) 满足 \(\delta_R/\varepsilon_R^2\to0\)、\(\delta_R/\kappa_R^2\to0\)。BAC21 的剩余量为
\[
\mathfrak Y_R=\frac1{V_R}E_{\mu_R}\sum_{k,xy}w_xw_y 1_{k<\sigma(x,y)}z_{k,rest}^{xy}
\int 1_{\{\chi_C<\varepsilon_R,\ \chi_B<\kappa_R\}}\,d\Lambda_{C,k}^{xy},
\]
其中只计实际 nonbridge，图/源按 BAC 定义。**\(\mathfrak Y_R=o(1)\) 仍是需要的新上界**；BAC22 的同 H 必要下界与它相冲突，但现有空间结论尚未提供它。HSA24 的 \(\int\chi_C^{-2}d\nu=o(1)\) 是更强充分输入，也未付。

若研究者希望先截空间，则需要对**这同一个幅度测度**证明外尾可忽略，再证明球内双弱项消失。PCC18 只支付另一项初始测度；它既未完成前一步，也未完成后一步。原图 Q_(MR) 内点数随 R 增長，剩余删图的实际 joining witness 可以很长；许多相近源对也可使 joining length 大。空间 containment不提供 \(\chi\ge\kappa_R\) 或 source-count 上界，更不提供与 \(\log(1/\delta_R)\) 匹配的界。

固定前缀/固定偶源可用有限路径倾斜取得构造常数，但该常数随路径长度恶化；动态删图又不满足 CT 的无孔内盒条件。故“逐前缀套 CT 后平均”缺少的恰是历史/源/目标与幅度的联合估计，不是遗漏一个统一数值因子。这里不以一般图反例否定原 cubic；只陈述这些已证明前提没有给出所需比较。

PCC 已付的原 P 查询捕获、XC 的 extinction 加权质量、OQ/SO 的原 proper Q 时钟/空间占据、HSA/BAC 的 unsigned 辅助幅度都是不同接口。PCC 的 OC terminal 回答差能量仍为趋零上界；tightness、parity 捕获及 scaled transverse 响应均不能替代合法非负 odd-spin 试探的正重叠。原始非 Gaussian 共形极限问题仍 OPEN。

## 7. 执行与冻结边界

本轮源读取、2次 immutable source GET、primary open/find、静态哈希/复制和本文之外无其他操作。Python 只经 `uv run --no-project python` 作新目录身份/账本/冻结；没有图枚举、simulation、数值或符号数学检查。没有执行收到的 helpers，没有读 Forum 正文或发外部消息，没有修改旧包/仓库/远端。source-ledger 与 freeze 的 metadata核验不算数学程序或独审票。

本件依公开原稿/既有完整审稿作前提与范围比较，不为未读 RM 提供独审结论，也不假设已为其填上某步证明。目录中 preserved source 全串是阅读证据；未重新读的来源字段和 retained对象都明列，不继承其他 agent 的阅读范围。
