# 完整非作者独审：原 current 的立方删除协方差与森林常数 6

Ising 3.3.5，2026-10-12 UTC。审者：/root/advance_matrix_marks（MM）。
被审 CDF 的数学作者为 /root/advance_current_occupation（CO）和 /root。
本审是冻结后的完整、非作者、非盲数学审查，覆盖 CF1–CF34、
全部未编号证明、反例、来源、量词及法律区分。

**数学与来源结论：PASS within the exact stated finite CDF scope。**
必改数学问题 0，必改来源问题 0，既定范围内阻塞 0。
本审提供 CDF 的 1 张新完整非作者数学票；CO/root 作者检查均为 0 票。
原三维临界非高斯共形全标度极限及原实际 posterior 预算仍 **OPEN**。

## 1. 冻结身份、独立资格与实际阅读

[被审正文](original-current-cubic-deletion-and-forest.md)、
[来源](original-current-cubic-deletion-and-forest-source.json)、
[作者冻结](original-current-cubic-deletion-and-forest-author-freeze.json)
的初读字节与正式交接完全相同：

| 对象 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| CDF main | 38793 / 934 | 851470723941e71b8ab0b7a4799fba31eb1f6dc955b82caf39c5a99a1ba88d8f | daa397e9af57b2cf2cd9290fde491ee1c718bb7c |
| CDF source | 51538 / 1324 | c4fb8ce9063f84aafd6d170b73305a3a84d548c682ddb7300c1bb762eb5b3623 | 586c2f36ae48dd60c3196eb13aa09ecdbf35ef32 |
| CDF author-freeze | 10405 / 243 | b02146f1808f282543d39e9ec491884e605a635eba939272d23d2a3f889e71f8 | 65e4a6fc111998fb729d501fb83312e6a68093d2 |

三件共 100736 B / 2501 LF，CR=0、NUL=0，末尾 LF 保留。
Source 末尾的额外空 LF 也属于冻结字节，不被重新序列化。

我在正式冻结前只收到 CDF 状态和文件名，没有读形成正文，没有提供
disjoint reroot、协方差矩阵、正源扰动、森林中位点、逐边比较或证明步骤。
Source 的 authors / formation / additional_helpers 与该事实相符。
我以前的 matrix-mark 作者工作、PG 独审及批次采用工作没有形成 CDF；
这些角色、root 的完整作者读取和旧 OC3/WPT 审查都不计为本审票。

本次实际读取如下。所有列出的最终输出均无中段截断；全文、部分读取
及纯字节检查分别记录，不把作者或其他审者的阅读转记给自己。

| 本次对象 | 实际 LF 范围 | 范围性质 |
|---|---|---|
| CDF main | 1–230、231–470、471–710、711–934 | 全文 934 |
| CDF source | 1–260、261–540、541–820、821–1080、1081–1324 | 全文 1324 |
| CDF freeze | 1–243 | 全文 243 |
| RP main | 1–267 | 全文 267 |
| OC3 main | 1–230、231–460 | 全文 460 |
| OC3 source / actual acceptance | 1–180、181–307 / 1–107 | 各全文 |
| WPT main | 1–220、221–440 | 全文 440 |
| WPT complete review / actual acceptance | 1–132 / 1–78 | 各全文 |
| Root DE/NW priority record / CDF author-reading record | 1–52 / 1–45 | 各全文 |
| DE main | 1–75、178–239 | 归属核对 137 LF，非全文 |
| NW main | 1–35 | 原 double-source 法律归属，非全文 |
| HM / DC main | 各 1–4 | 作者归属，非全文 |

共 16 个实读对象：12 件全文共 4389 LF，4 件部分读取共 180 LF，
合计 4569 个实际不同 LF。53 个保护文件的哈希不增加这项阅读范围。
Batch57 baseline 的 8132 LF 仅解析必要 JSON 元数据，不声称全文阅读；
旧 OC3 完整独审及其 evidence 没有在本轮重新全文读。
旧 OC3 的审查状态由其已全文读取的真实作者接收及精确保护对象核实；
OC3 的数学前提则由原证明本身重核，不以旧 PASS 代替推导。

## 2. 本票支付的范围与四种法律

| 命题 | 图与参数范围 | 本票结论 |
|---|---|---|
| CF14–CF21 | 有限零场 free 铁磁 pair 图，有限非负耦合，任意有限非负 q | 局部恒等式、同两 current 改根、协方差缺陷及矩阵 PSD/Loewner 等式成立；这些代数先于适配条件。 |
| CF6、CF22–CF23 | 同一有限类，完整 w≥0、非零，原 qF≤w | 原 full-source variance 根平均的保留费用三阶量 ≤6。 |
| CF24–CF26 | 五点 K₂,₃、同一有限正 J，正文明确的全正 w 与 qF=w | 一个具有严格正原率权的协方差项严格负；不是总和反例。 |
| CF7、CF27–CF34 | 另加“正耦合图为森林”，原完整 w/q，每个 F_k>0 | 固定根强费用比较成立；保留量 ≤6，裸三阶矩的森林最优统一常数恰为 6。 |

特别保留以下法律区分：

| 记号 | 准确对象 |
|---|---|
| Q_k | 按原 w_xG_kx/F_k 混合一条 source({k}△{x}) current 和一条 vacuum current 的完整 union 根组件。 |
| Q_ab | 同一种原两 current 法律、固定 a,b 的辅助组件 D；仅用于精确改根等式。 |
| barQ_X(k,C) | 根权 w_kF_k/V_X 乘原 Q_k；组件边缘是旧 NW2 的 ordered double-source-plus-vacuum 法律。 |
| Pi_0 | 原始双组件、完整 Gram 权重和初始张量归一化；仍与上述两种根法律不同。 |

CF15 的两个分别带 kx、ab 源的 currents 是一个不归一化组件分解工具，
不是把 Q_k 换成该联合实验；也没有第三条 vacuum current。
“Double-source”在 barQ_X 中指两个原 source 端点，
不能读成 CF15 的两条分别带源的 current。

## 3. CF8–CF14：物理标记、重复导数和系数

归一化自旋 partition 的因子 2^{-|U|} 使 Taylor 展开中的合法
奇偶项恰有系数 1。因此 CF8 的整数 current 和无需额外顶点因子。
在 CF9 中，根组件 C 内权重为 W_uv(C)，外部两条 vacuum 权重为
Z_{Λ\C}²，除全局 Z² 得到 G_uv Q_uv(C)，而不是 Q_uv(C) 自身。
重复 u=v 时奇偶源为空但标记仍在；W_uu({u})=1 正确。
删除域遗漏一个标记时相关表达式为 0，包括重复标记的情形。

RP 的 all-real-field covariance identity 给 CF10，微分时固定
零场 G_kx、Q_kx，有限组件和可逐项微分。
CF11 的第一式是 RP1 在零场的对称四阶式；令两次 slot 同为 c，
由 −κ₄(u,v,c,c)=2G_ucG_vc 和 β_cc=1_{c∈C} 得命中式。
这不是对任意 current 适应集合应用独立命中估计。

独立标记四个 Y slot 后，对
∂_c² log Z+(∂_c log Z)²=1 微分。
零场 spin flip 消去偶数 slot 分配；剩下四个 1+3 分配及其四个逆分配。
所以 CF12 的系数恰为 2，且任意物理重复不改变标记重数。
未使用一般六阶 cumulant 符号定理。

对 H=R²=e^{2φ}，零场 φ_ab=−β_ab，且
φ_abcc=2(G_acG_bc−T_acT_bc)。
四个标记 slot 的三个配对给
\[
 H_{abcc}
 =4(G_{ac}G_{bc}-T_{ac}T_{bc})
   +4\beta_{ab}\chi_c+8\beta_{ac}\beta_{bc}
 =4(G_{ac}\beta_{bc}+G_{bc}\beta_{ac}
       +\chi_c\beta_{ab}+\beta_{ac}\beta_{bc}).
\]
第二个等号中，展开 T=G−β 后原来的负一次乘积与配对项合成
一个正 β_acβ_bc。即使 a=b=c，仍是同三个标记配对，
不能额外添或删阶乘。

右侧 covariance 的同四次微分由 CF12 给出四项。
用 CF11 后，其中 G_ac、G_bc 两项恰与上式前两项抵消；
余下正是 CF14，系数无遗漏。此过程只用固定点源的代数，
不曾要求该点源与现有 q 单独构成适配实验。

## 4. CF15–CF18：同两 current 的不交改根

CF15 的左端按原组件分解成为
\[
 Z^{-2}\sum_{C\ni k,x,c;\ a,b\notin C}
 W_{kx}(C)\,Z_{\Lambda\setminus C}\,
 Z_{\Lambda\setminus C}^{a\triangle b}.
\]
这可直接在同两条全图 current 上逐项识别：
第一条源 k△x，第二条源 a△b；根组件 C 与 a,b 所在组件不交。
C 内第二条无源，C 外第一条无源，所以显示的两个 partition
恰好出现，所有跨组件边的两个计数均为 0。

先探索 a,b 的完整组件 D 时，其内部两条源次序是 (∅,ab)。
只在 D 内交换两条 current 的名称，乘积权不变，内部和为 W_ab(D)。
外部 U 上保留 (kx,∅) 原法律；其 kx 根组件命中 c 的总权为
Z_U² G^U_kc G^U_xc，正是诱导图中的 CF11。
因此再次用 CF9 得到 CF16。这里没有把一般 first hit 分裂成
独立 sourced 组件，也没有剥去原 union 的交替 vacuum 分支。

退化渠道可逐项检查：

- k=x：C 是两份 vacuum 的保留根组件；所用诱导图命中式为平方相关。
- a=b：D 的根同样保留；T_aa^C 正好强制 a 不在 C。
- 两组的任一物理端点重合：不交事件为空，右侧相应零延拓因子恒为 0。
- c=a 或 c=b：两端都为 0；c=k 或 c=x 则是正常含根命中，
  不需要除一个零长路径或另加计数。
- G_kx=0：共享三个观察 slot 不可能使两个跨独立块四阶 cumulant
  同时非零；右侧删除相关乘积至少有一个恒为 0。
- G_ab=0：包含这两个独立块的 connected cumulant 为 0，
  该项保留 raw 零权，不形成 Q_ab。

由 cumulant 对称性，
α_k=G_ab E_Qab T_kc=G_abG_kc−P_k，x 同理。
把 CF14 中 β_ab=G_ab−T_ab 展开，并使用原命中式，得到
\[
 G_{kx}G_{ab}E(\beta_{ac}\beta_{bc})-P_kP_x
 =G_{ab}G_{kx}E(\chi_cT_{ab})-\alpha_k\alpha_x.
\]
CF16 将首项变成 G_ab² E_Qab(T_kcT_xc)，
从而右侧准确等于 CF18 的协方差。
这是手工核出的等式，不依赖一个未经证明的关联正性。

最后乘原 w_xq_aq_bq_c 并作全部有序和：
\[
 \operatorname{tr}(AB_C^2)
 =\sum_{a,b,c}q_aq_bq_cG_{ab}\beta_{bc}^C\beta_{ca}^C.
\]
所以第一项为 F_k E_Qk J_C，第二项为 U_k/4；
右侧的第二变量是原 (T^D w)_c。这证明 CF5，
保留全部 source、q 权、重复 slot 及迹的两种非对角次序。

## 5. CF19–CF23：PSD 支付准确落在 full-source 平均

对固定 a,b,c，随机向量 (T_kc^D)_k 的 covariance matrix 为 PSD；
q_aq_bq_cG_ab²≥0。因此它们的和 K 为 PSD。
这里没有推论 B_C 为 PSD、K entrywise 非负或 (Kw)_k≥0。

V、U 的 kx 对称性来自原 pair-component 法律和 cumulant 对称性。
CF18 给 V−U/4=K。
我重新核过 OC3 main 中 OC7–OC16 的导数、迹和二次抵消：
其等式阶段不使用适配，适配到 OC18 的最后 chain 迭代才进入。
故任意现有有限 q 都可用 X=σ_x 写下等式的每一列；
这不是把原实验的 w 临时改成一个不适配点源去套概率上界。

旧等式的保留费用是 M³+3Mτ+6J。
减去 4V 后，剩余费用系数为 2，并得
\[
 \mathcal R=6\mathcal H+\mathcal U-4\mathcal V
           =6\mathcal H-4\mathcal K\preceq6\mathcal H.
\]
作者没有宣称 R 自身 PSD，也没有在 Loewner 序中擅自删去费用。
该约束在一个坐标上的结论与在一个实向量二次型上的结论不同。

对完整 w≥0、w≠0，有 V_X=wᵀGw>0，且
Σ_kw_kF_k=V_X。w_k>0 即有 F_k≥w_k>0，故 barQ_X 正常归一化。
它的组件边缘与已读 NW2 完全相同，包括 ordered 双 source 和重复根。
\[
 w^\mathsf T K w
 =\sum_{a,b,c:G_{ab}>0}q_aq_bq_cG_{ab}^2
     \operatorname{Var}_{Q_{ab}}((T^Dw)_c)\ge0
\]
是准确方差，没有把 scalar covariance 的每项设成非负。

原 qF≤w 给 GD_qF≤F；由于 GD_q entrywise 非负，
三次迭代和左乘 wᵀ 得 wᵀH w≤V_X。
代回上式证明 CF6，准确的方差系数为 −4。
再删去正概率下非负的 Mτ 和 J，才能得到裸矩 ≤6。
无须对别的源空分量强加全图谱帽；也不作新的 q/w 最优化。

## 6. CF24–CF26：有效的全正源单项反例

在 K₂,₃ 的原 Q_ab 下，每个 a–b 路径都经过 k 或 x，
故 D 至少删掉其中一个，T_kc^D T_xc^D 恒为 0。
D={a,b,x} 有严格正的原整数 current 权：
在 ax、bx 上第一计数各 1，内部其余计数及跨边为 0；
补集的 vacuum 和保留合法正权。其补集是正边 kc，
给 T_kc=u>0。对称事件给 T_xc=u>0，故 μ_kμ_x>0。

单点 w=δ_x 不能使 a,b,c 的 q 同时活跃，作者已在正式稿修复。
取 ε=μ_kμ_x/10、w=δ_x+ε1、q_i=w_i/(Gw)_i，
在同一固定有限图上得到全正 source、全正 rate 和准确 qF=w。
对 0≤T_kc≤1、0≤(T1)_c≤5，
两个参与 covariance 差的期望均在 [0,5]；
所以扰动 covariance 的绝对值至多 5，不是错误的逐项正性。
因此 CF26 给严格上界 −μ_kμ_x/2，
且乘子 q_aq_bq_cG_ab² 严格正。

F≥w 保证 q_i≤1；v=√q F>0 满足 Av=v。
作者的加权对称二项估计给 |zᵀAz|≤||z||²，结合特征值 1，
真实算子范数确为 1，没有用行和或把 q 重新缩小。

这严格否定单项 CF18 的普遍强支付和所提 deleted-correlation association。
它没有计算或判定包含全部其他 ordered/repeated slot 的 S_k 符号。
故它不反驳 aggregate 强费用、较弱费用、一般固定根裸三阶 6，
也不反驳 PSD 矩阵等式或原三维实际观测目标。

## 7. CF27–CF31：森林上完整整数 law 与逐边证明

割边一侧的源奇偶和唯一决定该边奇偶。
树上这些是全部限制，因此源 current 在 K=[k,x] 上奇、
其余边偶，vacuum current 全偶；原乘积权使各边计数独立。
强制边必占据，其他边的两份偶计数同时为零概率为 cosh(J_e)^{-2}。
于是 outside occupancy 恰为 u_e²，而非 u_e、单 current 概率，
或将正偶流删掉后的 odds-only 模型。k=x 时 K 为保留的单根，
每条边都是正常 outside 边。

树相关的 bond 展开给 G_uv=∏_[u,v]u_e。
删去连通 C 后，路径未碰 C 才保留原相关，因此 β_uv=G_uv 1_hit[u,v]，
包括 u=v 的单点路径。对 a,b,c 的中位点 v，
[c,a]∩[c,b]=[c,v]=I；连通 C 同时命中两路，当且仅当命中 I。
这一步只用树的唯一连接路，不是一般图命中事件的乘法闭包。

K 与 I 相交则概率 1；否则它们间唯一桥上的全部边占据，当且仅当
根组件碰到 I。桥不含 K 内强制边，故其概率是 ∏bridge u_e²。
其余枝条以完整原 law 积分，没有附加“不长枝”事件。
CF28 的均值乘积因子 G_acG_bc 和桥概率都准确。

四个标记 slot 的 tree cumulant 也可独立从 bond 展开核出：
四自旋矩对奇割计一次、偶割计零；两对相关的乘积计穿割路径数。
树的两个不同 2+2 slot 分割不能相交，所以所有 2+2 边若存在，
都有同一个 unordered slot partition。该 partition 内配对恰抵消四点矩；
另两种配对逐边各给奇割指数 1、2+2 指数 2。
若没有 2+2 边，三个配对乘积均为四点矩。
这证明 CF29 的 f(t)=min(t,4−t)，并覆盖重合物理 pins。

对每条边，令 r 为 a,b,c 在一侧的 slot 数，s,t 为 k,x 的侧指示。
被比较的两个指数分别是 f(r+s)+f(r+t) 与
|s−t|+r(3−r)+2δ_e。手工覆盖如下：

| 根位置 | r | 左指数 | 右指数与桥 |
|---|---:|---:|---|
| s≠t | 0、1、2、3 | 1、3、3、1 | K 穿边，δ=0；同为 1、3、3、1。 |
| s=t=0 | 0 | 0 | I 在根侧，δ=0，右 0。 |
| s=t=0 | 1 | 2 | I 在根侧或穿边，δ=0，右 2。 |
| s=t=0 | 2 | 4 | median 在另一侧；δ=1 当且仅当 c 在该侧，右 2+2·1_c。 |
| s=t=0 | 3 | 2 | I 全在另一侧，δ=1，右 2。 |
| s=t=1 | 全部 | 改选补侧 | 化为上面全部情形，f 的对称性保留指数。 |

因此左指数只可能比右指数多 2，
且恰发生于把 a,b 与全部 k,x,c 分开的边。
所有 u_e∈(0,1)，所以更大的指数给更小乘积：
CF31 不仅给不等式，还给正文明确的额外 ∏u_e² 精确因子。
若重复 pins 使该分割不可能，额外边集为空；没有漏掉该退化。
此表是完整解析分案，没有运行枚举或代数程序。

## 8. CF32–CF34：完整 source、零渠道与森林 sharpness

正权 x 必在根的正耦合树内；若 a,b,c 有一个在外，
connected cumulant 乘积为 0，而 β_acβ_bc 非零也要求三点全在根树内。
所以 CF31 对所有跨块项给原来的零项，不缩减或改写 source。

乘原 w_xq_aq_bq_c，再对全部 x 和 ordered 三元组求和，
得到 U_k≤4F_kEJ。代回旧恒等式，得到
F_kE[M³+3Mτ+2J]≤6H_{3,k}≤6F_k。
M、τ、J 的非负性足以给裸矩上界；J 的符号也可从全 entrywise
非负的三重迹和直接读出，不依赖 B 的 PSD 序。

零耦合边先删除，正图分成森林；不存在在 u=0 继续除桥积的问题。
孤立根、k=x、观察点重合都已在上述原 law 和 slot 证明中覆盖。
F_k>0 时 q_k=0 完全允许，不除 q_k 或 √q_k；
F_k=0 时不形成该规范化 Q_k。源空独立块的任意率不贡献根删除费用。
全 q=0 时三次式的两端全为 0。

两项手工系数核对有助于固定这些边界：单自旋有
M³+3Mτ+2J=6q³、U/4=Fq³、K=0；
正边根 k=0、w=(0,1)、q=(0,1) 时根未观测但源路强制，
保留量为 6、F_0=u、U_0/4=u、H_{3,0}=u。
它们仅核固定系数与边界，不以少数图代替森林证明或裸常数 sharpness。

Sharpness 所需的下界独立来自已完整读回的旧 WPT。
CF33 保留固定 u∈(0,1)、全部 w_i=u^{N−i}>0、
F_i=w_i(N−i+Σ_{d=0}^iu^{2d})、原 q_i=w_i/F_i；
原 source 端点均匀，完整 vacuum 延长概率 u²，根始终活跃，ρ=1。
WPT20 的原未重标质量收敛为 Exp(1)；
更关键的是 WPT21 的固定路径族有限指数界
\[
 \sup_N E e^{\theta M_C}
 \le(1-\theta)^{-1}+e^\theta/(1-u^2),\qquad 0<\theta<1.
\]
它乘上 sup_{x>B}x³e^{−θx} 给真实三次幂 UI，
所以 WPT22 才推出 E M_C³→Γ(4)=6。
结合新森林上界，森林 bare-third supremum 恰为 6。
没有将分布收敛当作 UI，也没有将旧路径下界宣称成 CDF 新构造；
barQ_X 的裸三阶 sharpness 没有由这条固定根族推出。

## 9. 未付目标、旧优先权及来源判定

CF4 加 CF5 给固定根精确式
F_kE[M³+3Mτ+2J]=6H_{3,k}−4S_k。
强费用等价于 S_k≥0；较弱充分费用等价于
4S_k+F_kE[3Mτ+2J]≥0。
K PSD 只支付 wᵀKw，不能支付一个 (Kw)_k。
一般图的这两个固定根比较和裸三阶 6 在本稿仍未证明，
K₂,₃ 的单项反例没有越过这个逻辑界限。

原 Pi_0 在 qF=w、T_0>0 时确有
\[
 \Pi_0(k,C,D)=\frac{4V_X}{T_0}\bar Q_X(k,C)Q_k(D)g_k(C,D).
\]
等式只认出原根因子 w_kF_k=q_kF_k²。
第二组件、完整 Gram 权以及准确归一化仍在；
barQ_X 上的矩不能直接替换这个加权 law。
同一实际输出的 (p_C^0)²(p_D^0)²/p³、inverse Gram、
moving Hessian/score 和原相对四阶预算均未支付。
有限森林定理也没有改变原三维 cubic lattice 的拓扑或 source。

本次 DE 指定段落确含更早 DE5 的非负 mixed-source 保留三阶等式、
DE7/DE19 的 10 上界及 DE17 的未付 pure-six 比较；
NW1–35 确含旧 NW2 原 double-source-plus-vacuum law。
CDF 正文已明确保留这些优先权，而实际新证明用已实读 RP/OC3 接口。
DE/NW 在本审只作上述归属检查，没有成为隐藏的新证明前提。
HM/DC 作者行及 OC3 内的明确重推支持相应旧重复-spin/迹公式归属。
WPT 下界、完整旧独审及真实接收继续归 Ising 3.3.9，不转票。

Source 的纯字节保护范围与作者真实读取范围分开；
service_interruption 的旧 899-LF 恢复身份是历史记录，
不能误当作当前 934-LF 正文的绑定来要求相等。
冻结时 pending / zero votes 保留历史意义。
本审不声称重新审完所有 RP/NW/NL、WPT/ALB/DG/CR/ADC 祖先，
也不作穷尽文献新颖性声明。

## 10. 机械证据、最终边界与处置

当前已实际核验 source 中全部 53 个旧保护对象，
按其原记录顺序与明确 JSON 序列化重建摘要：
f2eb4c03c35a7b47a9c2b36e09ce613a700d3c4f15162f44a7ec482a09280a1e。
14 个 direct/role identity 均从原 JSON 节点追回实际文件，
并核 main/source/freeze 与作者读取记录的反向绑定。
另核 OC3-source 的 7 个原 identity 节点；
RP/HM/DC 三组 cache=canonical+一个末尾 LF 均相符。
Batch57 的固定 commit 8349ed84188ebcb93e17beaa57fd9a6627b8887b
和 own.tree 中 OC3 精确 blob/size 也与 CDF 引用相符。
这是实际本地元数据核验，不声称新的远端 fetch。

原 provisional occupation 文件的既有 NUL 也原样保护；
它没有进入 CDF 数学前提或被归一化改写。
本轮没有数学程序、枚举、模拟、CAS、浮点检查或旧测试，
没有新的外部论文前提。所有证明检查为上述手工推导；
Python 仅通过 uv 作字节、JSON、LF/hash、链接和文本身份管理。
没有助手参与本次独审。AGENTS2 未读；旧冻结三件、
其他 unit、导航和远端均未由本审改写。

**完整数学决定为 PASS，0 必改数学／来源问题、0 既定范围阻塞，
仅本票 1 张新完整非作者 CDF 审查。**
新[证据文件](review-original-current-cubic-deletion-and-forest-evidence.json)
随后绑定本文实际身份、逐项证明检查、真实读取及最后保护 gate。
本文与证据写后都须实际全文读回，再报告外部最终身份，
不在尚未发生时预支自读或自哈希。
真实作者接收是下一步，应另建新件，保留本冻结包的原字节。
