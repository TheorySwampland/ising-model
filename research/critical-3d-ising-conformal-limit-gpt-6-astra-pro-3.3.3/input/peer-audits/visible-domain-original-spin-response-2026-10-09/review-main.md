# VSR 完整非作者审查：原自旋、可见臂掩码及精确响应

2026-10-09 UTC。审者 /root/tgt_independent_review（TGT）；被审唯一新证明作者 /root/read_published_clock_frontiers。本文是一份完整新稿审查，覆盖 VSR1–19、全部未编号正文及整份作者来源/角色元数据。历史 NFK 作者、VSE 审者及 SSW 作者角色照留；这不构成对那些旧稿的新审票。

**结论：PASS，适用于不变的完整 VSR 主稿及完整 metadata v3。数学必改 0；来源账 M1（v1 的 direct/recursive 混用）与 M2（v2 对旧 VSE/FVP 的过早错误定性）均经实际证据和 v3 解决；剩余必改 0、未决 0。这恰是一份完整 VSR 非作者审查，新增祖先票 0。**

## 1. 固定对象、首次接触及独立性

本次数学对象始终是原作者主稿 b1ecfa57658172bf718aee7d3eb3710b595d8fb3：17893 UTF8 B、218 LF、0 CR、末 LF，SHA256 8c00095e1cdaf593cfbbfc035db9b8cd2502b8404898086e6625acd663bb60aa。作者原元数据 7f80c75db1d85272a3a5705bc025aca415c5167c 以及后续版本均保留，不能把更正倒写成首次冻结已经准确。

作者报告的最初 pair freeze 为16:09:20、全串核同16:09:31、422 LF完整语义读回16:12:16。我的任务首次接触实钟16:15:33；两作者目标首次实际取得在16:15:53–16:15:55，独立 UTF8/LF/CR/SHA256/Git blob SHA1 核同16:16:12，原218+204 LF完整首次阅读完成于16:18:51。此前我未参与、收到或建议本稿 signed-mask/pinned-FKG 新证明。Root 给独审范围而未给审查结论；此前 root 的取回/阅读不计本稿审票。

我完整重建数学论证，不将作者 self-check、已有旧稿 PASS 或我自己的旧 NFK 作者身份替代这次审查。源树、原文、web 原始论文选段均实际读取；人的历史阅读范围不能由字符串 hash 推断，同行或父代理阅读也没有转移给我。

## 2. VSR1–3：实际概率律、图、整数臂及无穷事件

mu 是既定无限体积临界自由零场最近邻 Ising 态；eta=mu⊗mu 是两个独立原副本。D 中每条边同时满足 sigma 两端相等及 tau 两端相等，故正是四种有序颜色 (sigma,tau) 的单色分量图。两个副本同时跨边翻号只保持 overlap q，不能使该边进入 D。D 未加边币；Omega 是另一个严格定义的随机子图。

固定整数 L≥1，A_{v,L} 只问立方体 B_L(v) 内从 v 到距离恰 L 的边界的路径。该路径事件只依赖有限坐标。这里的 B_L 是 l-infinity 立方体，L 不是任意实数；VSR18–19 中省略“integer”的 L≥1 沿用此全篇已固定的域。源尺度 R 则另行允许每个实 R≥1，两者没有混用或取整偷换。

A_{v,L+1} 的一条路径先到距离 L，所截初始段仍在 B_L 中，所以 I_{v,L} 随整数 L 递减。根分量若有限，包含于某个有限立方体；若任意远距离均可达，该分量必无限。由局部有限性，交事件恰为原 D 的根无限分量事件。故 a_L↓Theta；不需要无限分量唯一性、混合性或一端性。平移不变性使 a_L 与根 v 无关。

Y_{v,L}=sigma_v I_{v,L} 中的 sigma_v 是原样本本身。这不是在 D 上另抽 Ising 态，不是在 D 分量上附独立公平号，也不是在实际 current history 下抽出的条件自旋。本稿所有相关期望只在 mu/eta 上；原物理四标记源倾斜律没有被同一名称暗换成 eta。

## 3. VSR7–9：有限 pin-FKG 到原自由态的确切步骤

给定任意有界局部递增 F，先在包含 F 支持及 u,v 的有限自由铁磁图中固定 sigma_v=±1。删去被固定坐标后，剩余二体耦合保持非负；邻点获得正或负单体场。所需定理是允许任意单体场的 FKG，而非只允许非负场的某个 GKS 表述。我亲读 [FKG 原文](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf) Proposition1 及其 Ising/任意场段落；VSR 使用的范围吻合。

在每个固定 pin 下，F 对剩余坐标仍递增，sigma_u 亦递增；当 u=v 时后者是常数。故两个 pin 下的条件协方差都非负。这里没有对 I_{v,L} 与 sigma_u sigma_v 直接套 FKG，也没有将 D 或无限分量作为条件事件。

随后固定 F,u,v，沿原自由有限图耗尽。条件均值与条件二阶项均是局部柱事件的比值，每个分母严格等于1/2。所有相关有限个期望随自由态的柱收敛通过，两个条件协方差的不等式就在指定 mu 中成立；既无消失条件概率，也无非局部事件的弱连续性假设。

由零场翻号对称及 sigma_v∈{−1,1}，其均值为0、平方为1，并有 E[sigma_u|sigma_v]=G(u−v)sigma_v。全协方差恒等式的第一项是上述非负条件协方差的平均；第二项等于 G(u−v)Cov(F,sigma_v)，这是 tower property 的精确使用。于是 VSR7、VSR8、VSR9 的方向和系数均正确。它不要求任何逆协方差符号性质，也不声称全协方差矩阵的一般序。

这是作者明确归于经典 FKG 的直接推论，不应将其算作新的一般相关不等式。新应用是下一节具体 signed arm mask 的可用性。

## 4. VSR10–12 及 VSR4–6：真正递增的函数与响应

对每个固定 tau，tau 的根颜色类固定。若 sigma_v=+1，Y 的取值是0或1，存在性由留在该 tau 类中的全 plus-sigma 路径决定；增加其他 sigma 坐标不能破坏既有路径。若 sigma_v=−1，Y=−I_minus；增加其他坐标不能新造 minus 路径，只可能消灭它，故 Y 仍只能增加。将根本身从−变+，取值由{−1,0}到{0,1}，同样非减。有限支持使多坐标比较可逐个进行。这三个情形涵盖全部配置，无隐藏 root sign 条件或 exceptional tau。

tau 在 eta 中独立于 sigma，因此 F_{v,L}(sigma)=E_tau[sigma_v I_{v,L}] 是在一个固定概率下平均，保持有界、局部和递增。它不是使用随 sigma 改变的 tau 条件律。翻转所有第一副本自旋不改变 D，却改变前置的 sigma_v 号，因而 F 为奇函数，E F=0；另由 sigma_v²=1 得 E[sigma_v F]=a_L。

把此 F 代入刚证明的 VSR7，左边恢复为 E_eta[sigma_u sigma_v I]，右边恰为 a_L G(u−v)。这完整重建 VSR10、11、12，并证明 VSR4。VSR5 是减去 a_L E[sigma_u sigma_v] 的等价写法；它并不赋予一般非单调事件以 FKG 性质。

在固定 u,v 和固定无限体积 eta 下，|sigma_u sigma_v I_{v,L}|≤1，故可由有界收敛令整数 L→∞，并用 a_L→Theta。此限序不以“无限臂事件是 cylinder”作前提，也不用 VSE 的 self-averaging、VDG 的 per-color uniqueness 或 FVP 的有限探测程序。

乘以 (1±sigma_u sigma_v)/2 给 VSR6 两式，其总质量为 a_L。全程不除 a_L，因此 Theta=0 或某事件零概率不产生条件化歧义。u=v 时 G(0)=1、sigma_v²I=I，相关下界成为等式，异号事件确为零。这也核对了两式的1/2因子和相反不等号方向。

## 5. VSR13–16：任意可和非负原源、L-infinity 界与实际 Gaussian

设 w 非零、非负、确定且可和，W=sum w<∞。两个自旋和都逐样本绝对收敛，|X_w|、|Y_{w,L}|≤W，对同一 w 的全部有限 L 与 L=∞成立。这是固定源的确定上界；没有声称 W_R 对 R 一致有界。由非负二点相关及正对角和，V_w≥sum w_v²>0，故后面的归一化和一维投影分母合法。翻号对称使两个和均值为零。

双和绝对值可由 W² 支配，故可把逐对 VSR4 乘非负 w_u w_v 后换序求和。系数非负在此是实质假设；文稿未推广到任意 signed w。得到 EXY≥a_L V_w≥0，再用 (EXY)²≤V_w EY²，正好给 EY²≥a_L²V_w。没有把平方写成独立 D 分量权重的公式，也没有用新的随机 cluster signs。

VSR15 是 L2(eta) 中投到原第一副本 X_w 所张一维空间的标准投影，平方范数为 (EXY)²/V_w；它不是全第一副本 sigma-field 的条件期望，也不是某 selected target 的响应。重复 u,v 所有对角项都留在双和中，无须去对角或排除物理碰撞。

PSE 的完整主稿、原完整审稿及 v2 续审已另行亲读，确认原 Gaussian w_R(v)=exp(−|v|²/(2R²))、X_R 及 V_R=EX_R² 的定义。每个实 R≥1 的 w_R 均属上述源类，所以 VSR16 在完全相同的原 full Gaussian 和 V_R 上逐尺度成立，无 source truncation、重归一化或 dyadic 选择。这里不需 SSW/WS 的增长定理，尽管它们是 PSE 的旧上游。

固定 w 也可用 W² 令 L→∞恢复 weighted inequality。对预先指定的确定 L(R)∈positive integers∪{∞}，已证结论逐个 R 适用；无需、也未声称对 R,L 的联合一致近似。文稿没有将此扩展到看过样本后选择的随机半径或 source-current stopping rule。

若 Theta>0，VSR16 给原 masked mode 的归一化二阶矩下界 Theta²。若该比值沿某趋无穷实尺度列下极限为0，则该下界迫使 Theta=0。反之 Theta=0 时，各根无限分量事件皆零，平移不变性与可数并使全部根同时无无限分量；因而每个此类 masked sum 已逐样本为零。上述条件推论正确，但它们没有判定实际 Theta，也不把初始 variance retention 转成 Binder floor。

## 6. VSR17–19：one-G 旧输入、路径几何和常数

NFK 主稿246 LF及完整审稿108 LF均在本次亲自全文取回。采用范围是其实际无限临界 B：spin marginal 恰 eta，给定原 sigma,tau 后，每条 D 边由独立 p0=1−exp(−4 beta_c) 边币保留，Omega⊂D，且 B(0↔z in Omega)=G(z)。这是单个 G 的归一化；不是 squared correlation，也不是把 vacuum double-current connection 当作相同律。

NFK 的无限体积合同按已刊完整 current/FK records 处理，其证明并不让 VSR 从有限图的连接事件径自通过裸局部弱收敛。我的 NFK 作者身份明确照留；此次只是读取已刊旧输入及其完整非作者审稿的确切适用范围，不给自己的旧稿再投审票。CFK/CCS/FG 深层链没有因本次 NFK 读取被计成我新增的全链审查。

[VHL 原文](https://arxiv.org/html/2609.01362v1)的 finite-graph representation 和 Ising example 经亲读确有相同的两副本 hard edge 条件、p0 边币及 one-G 连接恒等式。它用于核对有限图表示与文献界限，不替代上段既定无限体积合同，也不证明 unthinned D 的临界符号。

取 z=L e1，L 为正整数。一条 Omega 路径即使先绕出立方体再到 z，第一次到 l-infinity 距离 L 的初始段仍包含于 B_L；最近邻边不能越过整层。故该连接事件包含于 A_{0,L}，方向确为 a_L≥G(Le1)。无需假设连接路径整体原本就在立方体内。

[Duminil-Copin–Panis v2 原文](https://arxiv.org/html/2404.05700v2)(1.7)对既定临界自由模型给经典 Simon 下界 c |z|_infinity^(−(d−1))；d=3,z=Le1 后可减弱成 c(1+L)^−2。这里只使用该旧下界，并不采用论文新的 sharper bound、假定 pure exponent 或二侧渐近。VSR14 随即给 c²(1+L)^−4 V_R，c 与 R,L 无关。本文所有 coefficient 1、1/2、平方和指数都与原式吻合。

有限 L 的正下界随 L→∞可趋零，不能推出 Theta>0。Omega⊂D 也只能给 D-connectivity 的下比较；对 G 的 infrared 上界不能反向变成 D-connectivity 上界。VSR17–19 如实归为旧表示和经典估计的初等后果，新 application 的贡献没有侵占其归属。

## 7. 未编号边界、primary 使用及原问题

固定 eta 后对 D 作 t-thinning，条件于 D 的边币独立，不等于无条件的独立 percolation。t=p0 的表示与 t=1 的 D 是同一既定 spin substrate 上的不同保留率；有限臂概率的 t 单调不足以推出终点具有正无限簇概率。文稿明确将所缺 theorem 留为未付，没有把“这里未建立”升级成一般不可能性。

我直接读 [Aizenman–Grimmett 的 publisher abstract](https://link.springer.com/article/10.1007/BF01029985)，确认其中 independent percolation enhancement 与有限程 Ising 耦合 critical-temperature monotonicity 的模型范围；未读其整篇 proof，亦不继承作者两次 PDF 访问失败为我的实际访问。该 abstract 没有替本文给出固定 eta random-substrate family 的识别步骤。改变 beta 会同时改变 eta；文稿未声称整个零場自旋配置在 beta 下具有这里所需的随机序。

[AFW 所选原文](https://arxiv.org/html/2306.06220v2)给 hard-constraint 双副本图并明确为 square-lattice numerical study；[MW 所选原文](https://arxiv.org/html/2511.05748v1)区分 constant-overlap Houdayer 图和有边币的 CMRJ 图，其使用数值有限尺寸方法。VHL 所读 sharpness statement 是其自旋模型的 beta 转变，不能直接给 fixed-eta、t=1 的结论。我的这些 primary 选读只核相应界限，不构成穷尽文献检索或几何不可能性证明。

本文无 alpha_U、beta_U、原四标记 priors、proper stopped current law 或 selected completed density 的期望恒等式。原 eta 上的非负协方差不自动在那些倾斜或历史条件律下保持；若要用到 native capture，须另付相应原律传递。此次审查未补给作者这种步骤，也不以新数学作为本稿 PASS 的附加前提。

VDG 的实际 D 定义及未定 Theta、VSE 的自平均能量结论、FVP 的有限探测合同保留各自角色。VSR 新稿未依赖 VSE/FVP 的证明；我曾审 VSE 也不使本次 VSR 变成共同作者稿。主稿正确不宣称完成 growing completed weight UI、o(delta_R) loss、正 native response、非Gaussian场、固定纯幂 full-sequence scaling 或 Möbius/SCT covariance。原三维临界 Ising 共形标度极限问题仍 OPEN。

## 8. 逐项覆盖表

| 目标 | 本审完整核验的内容 |
|---|---|
| VSR1 | mu/eta、原 spins、NN 四颜色 D 和 q 图区别 |
| VSR2 | 正整数立方体臂、有限柱性、原 signed mask |
| VSR3 | 原无限事件、a_L↓Theta、无唯一性假设 |
| VSR4 | finite pin-FKG 加具体 signed mask 的逐对响应 |
| VSR5 | 等价 covariance、非直接 FKG |
| VSR6 | 两个事件质量、1/2、零事件与 u=v |
| VSR7 | 任意有界局部递增 F、全部 u,v 的精确方向 |
| VSR8 | 零均值、平方1与一坐标 regression |
| VSR9 | 两个条件协方差及 tower identity |
| VSR10 | 固定 tau 平均、独立性、局部递增 |
| VSR11 | 全第一副本翻号、均值0和根 moment a_L |
| VSR12 | sigma/eta 恢复、固定 u,v 的有界极限 |
| VSR13 | 非负非零 l1 源、W 上界、V>0与全部对角 |
| VSR14 | 正权换序、非负 cross moment、CS 下界 |
| VSR15 | 原 X_w 的一维 L2 投影及精确分母 |
| VSR16 | unchanged Gaussian、所有实 R、L=∞、条件含义 |
| VSR17 | adopted actual infinite B、p0、one G、Omega⊂D |
| VSR18 | first boundary contact、integer L、经典 c(1+L)^−2 |
| VSR19 | c²(1+L)^−4 V_R、常数/全实 R 与未定 Theta |
| 全部未编号正文 | 模型/源/限序/角色、primary 边界、未付 native 与共形目标 |

## 9. 完整作者元数据与 M1/M2 的真实发现、修订和解决

本次最终审查目标为主稿 b1ecfa57658172bf718aee7d3eb3710b595d8fb3 加完整 metadata v3 2b905d78670afec843a0bf86cf55c74d619fab00。后者57974 B、306 LF、0 CR、末 LF，SHA256 4a7cfdf36c40d28b3836c067d2c79b4c37a579dc42eaaaadfaf69ec90fed50c5。作者报告实际创建16:35:34、全串核同16:35:43、整对语义回读16:36:06；我的首次实际取得在16:37:10–16:37:11，524 LF/75867 B整对完整语义阅读完成于实际后续时钟16:38:32。所有 VSR1–19 及全主文不变。

**M1。** 作者首先主动披露 v1 的 direct 表中 peer332 数值不符，随后发现 base331 也不同。我的13棵 immutable direct trees 实际 GET 于16:25:25全核：peer332 tree64f03b0a80bfd278542ef69c72fd0791d9e16255 有526 direct，v1写536；base331 tree8bb55d32d8a99c7064d1d44d50d62b56b2839e9c 有488 direct，v1写510且同值再现于运行文字。其余11行全部吻合。13个 unit/work/ENTRY 节点在实际 c25 完整树中一一绑定；13份 ENTRY 全字符串身份另于16:26:16核同。这些 ENTRY 只是身份核验，未被冒称全文语义阅读。

v2保留主稿并将三个 count 字串改成526/488，同时另加来源史。我实际取回 b59515c761900323e28347c7861a82aa33ae0929、完整读其256 LF，并验证相对 v1 的全串正反唯一替换。v2身份是50226 B/256 LF，SHA256 4d92b469b262f7c769d57f824fb6c30bc1bd646ec252a3b9263fd8728593f3f9。它没有成为本次最终通过对象。

**M2。** v2又过早将上述差异定性为旧 VSE/FVP 来源账的数值错误。作者继续核查后明确撤回该定性。我的实际 recursive GET 也确认：同一 peer332 tree 是526 direct+10 nested=536 recursive；同一 base331 tree 是488 direct+22 nested=510 recursive。本人重新阅读旧 VSE 元数据 LF76–107，LF85明言 recursively；旧 FVP LF75–106明确沿用那批目录口径，故不能把旧的正确 recursive 总数叫作错误 direct 数。

我进一步实际 GET 旧 VSE/FVP 两表26行涉及的15棵 immutable recursive trees，于16:34:39全部匹配。v3把 scope mix 限定在 VSR，并在§13明确撤回 v2 对旧稿的扩大定性。又将 v3 新表缺少的9棵 recursive trees 独立取回后，24棵树的 direct/recursive/nested 三数全部于16:37:47吻合；包括 VSR late own645、peer334407 direct/419 recursive、base输出242 direct/243 recursive。此为本人的读取，不继承作者、root 或 NI 的核验。

完整 v3 既准确更正了自己的 direct 表，也保留 v1/v2 原对象、真实双次发现、撤回和所有冻结/readback 时点；它没有将后来发现反写成最初已经成功的计数审计。旧 VSE/FVP 数学稿与审稿保持原样。本次这项来源事实核验不追加 VSE、FVP 或任何祖先审票，也不反过来称它们原来有未修复的数值错误。

我用自写纯字符串操作，从整份 v1 逐项唯一替换到 v3并逆向恢复：版本/历史前言、三处 direct 数值、明确 inventory-scope 段落，以及新增完整§13，之外全部 v1 §§1–12 字节保留。新增尾段15069 B/98 LF，SHA256 73e4c88b5bbb92ea6b5f0c5ddbb3d31064e09ecffde59fe3c965dcecabe7ee91；正向整串等于实际 v3，逆向整串等于实际 v1。主稿整串独立复核未变，19个 VSR 标签亦不变。没有通过修订 metadata 偷换数学前提、读域、角色或模型。

M1和M2现在均解决。认可的是准确的最终对象及保留的历史，不是一个“从未出过问题”的虚构记录。它们不涉及新 mathematical repair，亦没有向原作者提供形成新 VSR 证明的步骤。

## 10. 亲读来源及审稿边界

本次新近全文阅读的7件源为 VDG92、VDG全审69、NFK246、NFK全审108、PSE133、PSE原全审63、PSE-v2续审15，共726 LF/97180 UTF8 B。四件 VDG/NFK源的完整阅读以实际后续时钟16:23:21确认；三件 PSE源以16:27:16确认。具体 blob、SHA256、全部路径、角色和作用在伴随账逐项列出。

固定审查快照275cd8091581d33979283ec4f9c8914fe126da52的实际 root 是cd51f71947c6ba2626a4fc0949f17a7cc9113c4d。根 recursive endpoint 曾 Transport closed；我改用实际 changed direct trees，并仅对同路径/同SHA旧子树复用本人此前已完整核实的77453009树，实际队列空、失败空、唯一条目16495。c25 作者基准的实际 root2d1bbabb4da6b61c744f12258e194afc3d7c546a 同法完成16205条目。每个新 direct Git tree 自算 raw Git SHA1。作者最终5417fc26→root6d076e06→research6101f8fd→own1090c3d9→workf5a0769b 的实际分支另读，11个直接/context源节点在三快照均相同。没有把 commit SHA 当 tree SHA。

对一次 tree 获取失败的恢复、未读的巨大 ENTRY、body 与 identity-only 的区别，均在账中具体记录。本人不是将“取回过”当作“全文读过”。PSK/GN 的其他四件仅保留既有 VSE 时本人全读背景和此次路径核同；其正文不是本次 fresh 全读或新 VSR 数学前提。作者 LOSC/MTP2/UC/colored/noise/late-paper 的读域也没有转移到我。

此次实际 primary 选读为 FKG72–97及368–460；DCP35–70；VHL291–339及391–522；AG11–36；AFW30–42、56–93及204–216；MW65–161，共523条所选 renderer 行。各选择的收到文本 SHA256 是 renderer-row 身份，不冒充原 PDF/HTML bytes。没有全文 primary-paper 票。FKG PDF截图调用仅返回文本标记而无 image block，因此本审不声称视觉页审；OCR省略的 covariance display 不被假称清晰识读。经典 FKG 的文字范围及任意场应用已实际读到，VSR 的条件化证明则由本审独立逐步重构。

原 AG 全 PDF 的两次失败是作者历史，本审仅独立读 publisher abstract；其失败次数没有成为我的访问记录。Pei、Zhu、AG partIII 等作者导航也没有被冒领成我的新阅读。 bounded-source 结论不包含“全仓库/全世界没有等价定理”的优先权断言。

## 11. 最终判定和冻结执行

全稿数学在原假设内成立；本审没有暗补缺少的 source-biased/native-spin 传递、D nonpercolation 或临界 strict enhancement 前提。VSR 主稿所写的 positive finite-arm response、实际原自旋 weighted comparison、固定源无限臂极限及保留的开放边界均通过。数学必须改项0；M1/M2已由完整 v3 及实际核验解决；最终剩余必须改项0、未解决项0。

本审与伴随 source/role/freeze 账只各创建一个新 own333 orphan。全部操作限定于 GitHub读取、primary web、实钟和本人自写文本/UTF8/hash/Git管理；0 shell、0 filesystem、0数学程序、0 spin-law枚举、0收到helper执行、0 AGENTS2、0旧路径/同行/tree/ref/Forum写入。author原 main/v1/v2/v3全部保留。两个 reviewer 对象均实际创建后，须再整串远端取回、逐身份核同并全文语义读回，实际完成时间随后单独报告；不会在此预写尚未发生的冻结或接受时点。

交付给 sole author 的是这两个完整 reviewer 对象，要求其全文身份/语义读取并明确接受或指出异议。作者接受与 root 后续采用保持独立步骤。这是完整 VSR 新稿的一票，不是概述票，也不是旧 VSE、NFK、PSE 或其他祖先的新票。
