# FEC-v1 完整独立审查：五边收缩与原根 signed jet

Ising 3.3.1。审者：/root/peer_audit_b；唯一新作者：Lacia /root。审查对象是作者在 2026-10-12T15:38:17.676347+00:00 冻结的 FEC-v1。**结论：PASS 全部 FEC1–20 及未编号正文，严格限于稿中明列的有限原模型与完整 signed jet 预算。必改、可选修改、阻塞、未解决审查异议、审者修补和作者修订均为零。** 原稿保持不变。本票不证明第五占据矩或原三维非 Gaussian 共形极限。

## 1. 精确对象、实际阅读与独立性

四件作者对象位于 /workspace/scratch/feb981e0eb0a/p69-five-edge-contraction/：

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| five-edge-rooted-cumulant-contraction.md | 23415 / 293 / 0 | b4020fa1f48c2ec0bffcb89ebf8e08cc6ee40d767593b239ed1cbc131acad19b | 60f14d858ae60af17cd2fa183358d6675244c8f4 |
| author-source-ledger.json | 24880 / 574 / 0 | 32ec8c3723f598ae65d4b2675fccb7888901e23504bd23a46916af80f8e51ab8 | f2545e92d755bf9602796a84df242fd6dff9161e |
| remote-source-verification.json | 4312 / 69 / 0 | 70a4c379d27e447f60486b97a3bfdb127bb221fc7d647a1f5b49cfe1f4ad3d23 | c6cad9031641d8dffe977129672f446e2f8d6f60 |
| author-freeze.json | 10431 / 238 / 0 | 290f4603ebb67473491b576b62a6ab023c6f0ba6d5b59f7e139bbb69cdd4c7d8 | 336efb8f1f372c0863aa20331090889ae9eb341a |

四件均有最终 LF。本人收到正式冻结交接后才首次打开新候选；初始身份守卫时间为 2026-10-12T15:43:31.368536+00:00。实际全文读域是主稿 1–150、151–293；来源账 1–220、221–440、441–574；作者远端 receipt 1–69；作者 freeze 1–238。合计 1174 LF，全部输出完整，无未补回的截断。不是依据摘要或旧 PASS 作出结论。

本人此前是 UQE 的非贡献者审者、LQE/CPE/LAC 的作者；LAC-v1 已在 FEC 交接前独立冻结，root 正另行审查它。本人没有提供 FEC 的匹配选择、图分裂、常数、导数公式或修补，也未在冻结前访问其新稿。此前收到的仅是后续审查安排与已经发表的 QFM/C4D 来源导航。当前重建发生在 FEC 作者冻结之后。因此这是 FEC 新证明的一张完整非贡献者审票；披露同一研究协作和旧来源角色，不宣称与所有祖先隔绝的盲审，也不把相互审查的另一份候选算作本票证据。

## 2. 完整覆盖与通过范围

| 覆盖 | 核验对象 | 结论 |
|---|---|---|
| FEC1–4、§1 | 原有限法、源与率、零根率、逐项向量界、原场导数 | PASS |
| FEC6–9、§2 | 带号记号、四阶界、精确参考匹配的六阶界、自环恒等式 | PASS |
| FEC10–14、§3 全部四小节 | 五条内部边、外叶限制、连通分裂、单六阶／双六阶、自环归纳与费用 | PASS |
| FEC5、15、§4 | 八个标签方向全部分配、五边图、符号和 73368 | PASS |
| FEC16–17、§5 原身份 | 源加真空完整整数流、原根分母、补域零延拓、有限 ratio | PASS |
| FEC18–20、§5 新后果 | 虚变量仅作有限 jet 记号、原期望、原有序 pair 混合 | PASS |
| §5 余款、§6 及全部未编号文字 | 第五矩与无限 signed jet 未付、来源归属、读深、执行和原题边界 | PASS within its stated scope |

通过的数值结论是有限模型中
\[
0\le\Delta^4\Phi_k(0)
\le73368\,v^{\mathsf T}A^4f,
\qquad
0\le E_{Q_k}\mathcal J_C
\le73368\,\theta_{4,k}\le73368.
\]
原有序 pair 混合另给
\[
0\le E_{\mathcal Q}\mathcal J_C
\le73368\,\frac{f^{\mathsf T}A^4f}{V}\le73368.
\]
这些是完整有符号 jet 的期望预算，未变成每个 \(\mathcal J_C\) 的正号、绝对值预算、第五矩或无限体积定理。

## 3. FEC1–4：原源的向量收缩没有遗失根费用

有限零场、自由边界、有限非负 pair 耦合的假设与 [QTM §§1–2][qtm]、[QFM §1][qfm] 一致。源是原 \(X=\sum w_x\sigma_x\)，率是原 \(q_i\ge0\)，保留 \(q_iF_i\le w_i\) 及完整谱条件。正文没有用 \(\sum q_i\le1\) 替代这两个合同，也没有删除可能无源的观察块。

在 \((Af)_i\) 中，原两个 \(\sqrt q\) 因子给
\[
(Af)_i=\sqrt{q_i}\sum_jG_{ij}q_jF_j
\le\sqrt{q_i}\sum_jG_{ij}w_j=f_i.
\]
二点条目非负，故反复乘同一个非负矩阵给 \(A^4f\le f\)。同样，
\[
v^{\mathsf T}f=\sum_iq_iG_{ki}F_i
\le\sum_iG_{ki}w_i=F_k .
\]
因此 FEC3 的上下界和唯一根分母 \(F_k>0\) 均得到支付。根向量 \(v_i=\sqrt{q_i}G_{ki}\) 的根自旋未乘 \(\sqrt{q_k}\)，所以 \(q_k=0\) 完全合法；证明没有除以任一率或单独的 \(F_i\)。在本有限收缩步骤，逐项适配已足够给最后的源界；保留的谱条件没有被错误地从零源块上的 \(0\le0\) 推出。

非零非负源使 \(V=w^{\mathsf T}Gw>0\)，因为 \(G_{ii}=1\) 且其他条目非负。无源的物理独立块和零相关扇区由原概率与零向量条目处理，不需要一个统一正相关下界。后文的图收缩仍保留所有观察指标；没有把这些块从原实验中任意删去。

FEC4 中的 \(\Phi_k\) 是同一原有限 pair-ferromagnet 的两份 covariance 乘积；物理场为 \(h_i=\sqrt{q_i}z_i\)。有限图和有限参数保证零处各阶导数存在。每一个导数产生该场下普通 cumulant，零场后才使用整体 spin-flip。没有对实际 Gaussian posterior 使用零场 ferromagnetic 定理。

## 4. FEC6–9：逐一核对三个直接有限输入

### 4.1 四阶固定配对及使用的 observable 类

[QTM9][qtm] 从原 ghost-current covariance identity 和二点删域 GKS 重建
\[
0\le-\kappa_4(a,b,c,d)\le2G_{ac}G_{bd},
\qquad
-\kappa_4(a,b,c,d)\le2G_{ad}G_{bc}.
\]
取两界平均即为 FEC7 的交叉两项，系数各一。FEC 的 \(U_4=-\kappa_4\) 与此一致；[QFM19–20][qfm] 使用相同带号约定。FEC6 对一般偶阶只是记号，不赋予一般 \(U_8,U_{10}\) 正号。

在本图类中，每个 argument 是加权 spin、未加权根或原非负线性源，恰在这些界的多线性扩展范围内。该范围并不意味着对任意非线性奇 observable 另有同样不等式。原源的非负展开用于证明确定性 cumulant 界，不改变本任务的原源先验。物理重复先保留 occurrence 标签，再在 moments 中按自旋乘积求值。

### 4.2 六阶直接 \(9/4\) 定理及其精确匹配量词

本人本轮完整读 [FM6 F1–F25][fm6] 和[完整 FM6 审稿][fm6r]，并独立核对所需的 F1–F12 机制。三副本 odd modes 的正交式将相互作用变为三个正系数 \(1/3\) 的边项。局部八个 spin states 分为两个 \(t^1=t^5=0,t^3=\pm3\) 状态与六个
\[
(t^1,t^3,t^5)=(2\zeta^k,(-1)^{k+1},2\zeta^{-k}).
\]
因此非零局部迹的号是 \((-1)^q\)；纯 \(t^3\) 的非零情形也有偶数次数。三枚 charge-3 source 加每条 charge-3 边的两枚贡献，总号为负；六枚 charge-1 source 的总号为正。绝对收敛只用有限图与有界 modes，实际三副本 partition 分母严格正。

六个 charge-1 的 replica-block 展开，块型 \(6,4+2,2+2+2\) 的系数分别为 \(3,-3,6\)，除以三正好是六阶 cumulant 的 \(1,-1,2\)。这也独立核准所用 \(U_6\ge0\)，没有借用未读的一般全阶 Ursell 符号或耦合单调性。

对三／三 charge split，三种块型及交叉条件产生 FM6 F9。固定参考匹配的八个 transversals 给：非参考 pair 入选概率 \(1/4\)；reference、分享一边和完全 avoiding matching 的交叉概率分别是 \(1,1/2,1/4\)。这里 union 的 alternating cycles 数依次为三、二、一。十二个非参考 pairs 在 GKS 下把每个 one-shared-edge matching 计两次，于是
\[
U_6\le\frac94D-\frac34\sum_{e\notin M_0}B_e+\frac32 C_b
\le\frac94D .
\]
每一步仍按六个正式位置计数，所以重复物理标签和零 couplings 都不要求除法或 clone 极限。

FEC8 因而确实对**任一指定参考匹配 \(M_0\)**成立，且右侧恰是避开其全部三对的八个 matchings。后续可以根据当前 tensor 图的外部路径重新选 \(M_0\)。这不升级为任意八个 matchings 的结论。FM6 F23–F25 的 clock-dependent 常数二及其后验／热响应应用在整篇源中已读到，但不作为 FEC 的输入；审者也未新读取其整条 clock 祖先或 Sylvester 原 PDF。

### 4.3 自环精确恒等式与率因子

[QFM19][qfm] 的恒等式可直接在有限 log partition 上重建。在保留所有独立标签的方向中，对 \(K_{jj}+K_j^2=q_j\) 作 \(2r-2\) 次导数。零场仅奇数个方向落到每份 \(K_j\) 的分配存留。移项后，两子 cumulant 的符号与 \(U_{2r}=(-1)^{r-1}\kappa_{2r}\) 正好抵消，给 FEC9 的系数一的子集和。

两枚所选 \(s_j\) 分别进入两个新 cumulant；每份已有自己的 \(\sqrt{q_j}\)，所以不应再乘或除一个率。\(q_j=0\) 时全部有关项为零。剩余方向可含 \(X,\sigma_k\) 和额外重复，独立方向微分仍成立。即使根率为零，也可在完整 physical log partition 中给未加权根单独方向，不需要从零率坐标恢复它。

这是一条作用于真实自环两端的精确恒等式。某个求和赋值中两个不同抽象边恰有相同物理索引，并不能制造图论上可保证使用的自环；FEC 明确保留这一边界。

## 5. FEC10–14：五边图的全部情形与连通性

### 5.1 图类、终点和复杂度

这里的图是 tensor contraction multigraph，不是 physical Ising 图或两流正支持。五条内部边给十个内部半边，两条外叶边再给两个内部 incidence，所以内部度和为十二。每个内部顶点至多一枚外叶，故至少有两个内部顶点；每个正偶度至少二，最大可能度十。FEC11 的常数列确实覆盖整个类。

全二度时，连接性和恰有两个一度外叶排除任何另立闭环，得到经过五条内部边的唯一根到源链。沿其五个原观察索引有序求和，两个端点给 \(v,f\)，四个中间二阶 tensor 给 \(A\)，故正好是 \(v^{\mathsf T}A^4f\)。没有漏掉一个 \(A\) 或出现独立的 \(\operatorname{tr}A^m\)。

二分裂前后度和相同、内部顶点增加一，因此 \(\mathfrak c=\sum(\deg-2)/2\) 减一；六阶 matching 替换成三个二度顶点则减二。该非负整数给终止，不依赖物理自旋数、图大小或最小正率。

### 5.2 四阶分裂的奇偶连接保证

在无自环的偶度顶点删去后，假设每个剩余分量只通过一条边附着。对每个剩余分量作 degree-sum parity，原内部顶点均偶而切断边数为一，故其所含外叶数必须为奇数。度至少四会需要至少四枚外叶，和总数二矛盾。

于是可以选择两个 internal half-edges，其外端在删点后由同一分量连接；有自环时直接选两半边。把这对分别放进两个新偶度顶点，避开旧顶点的原路径或转换后的自环边连接两个新顶点，其余分量仍至少附着其一。FEC7 的两项都把选中的 \(a,b\) 分开放置，故两项各自保持连通，内部边和每个观察索引未改变。这一步在所有其他因子已非负时才乘不等式；原四阶机制仍归于 QFM21。

### 5.3 唯一无自环六阶顶点

在全体度不超过六、恰有一个六阶且它无自环时，先分裂所有四阶顶点合法，因为所有旁乘因子为 \(U_2,U_4,U_6\ge0\)，且每次仍连通。

这枚六阶顶点必带一枚外叶：否则其六个 half-edges 需要六条不同内部边，与总数五矛盾。删去它后，其他内部顶点均二度；其余结构由五个断端和另一枚外叶组成路径，而非有支叉的图。原连接性排除 detached cycle。因此恰有一个断端沿外部路径通向另一枚外叶，其余四个断端被两条外部路径成对连接。

据这些实际路径定义 \(M_0\)：把当前 external occurrence 与通向另一外叶的断端配对，另四个断端按两条外部路径配对。任一完全 avoiding \(M\) 与 \(M_0\) 不共享边。两个 perfect matchings 的并是偶交替圈；六个位置不允许把无共同边的并拆成多个短圈，因为这种拆分必含二圈。故并为一个六圈。把 reference 中的外部配对解释为通向另一外叶的实际路径，圈恰被打开成一个根到源链，其余外部路径与匹配边都在该链上。

所以八项全部是 FEC10，且没有游离 trace。费用为 \(8(9/4)=18\)。选择参考匹配依赖当前图的外部路径，发生在应用已对所有指定 \(M_0\) 成立的有限定理之前；这是合法的逐图选择，没有交换模型律或随机条件分布。

### 5.4 两枚六阶顶点

两枚六阶已经用尽十二个内部 incidences，故没有其他内部顶点，并且各带一外叶。若无自环，五条内部边全在二者之间，这是 QFM 明确未处理的下一图型。

第一枚六阶可取任意一个参考匹配，因为每个替换 matching 总将唯一外部 occurrence 与一个内部 occurrence 配成一对，其余四个内部 occurrence 配成两对。所有三个新二度顶点各仍连接到未替换的另一枚六阶顶点，整图保持连接。旁边的六阶 cumulant 非负，所以第一替换合法。

其后的单六阶图是上一小节的精确类型；它需要根据新的外部路径选自己的参考匹配。FEC 明确允许重选，没有声称两次参考匹配相同。第二步费用再为十八，合计 \(18^2\)。带自环的双六阶情形归入下一步的精确分裂，而非遗漏。

### 5.5 自环、高阶未知符号和费用归纳

度至少八的顶点若无自环，至多一外叶使其至少 incident 七条不同内部边，与五条矛盾。因而每个 \(U_8,U_{10}\) 顶点都有可用自环。六阶自环也可按同一精确式分裂。先精确展开含未知符号高阶因子的乘积，保持全部边、外叶限制和连通性，再在子图中继续归纳；没有将 \(U_8\) 或 \(U_{10}\) 当作非负乘子。

全精确阶段结束后，只有 \(U_2,U_4,U_6\)。无六阶的图由四阶分裂完成；单六阶和双六阶均已覆盖；不存在三枚六阶，因为总度只有十二。所有末端链非负，所以归纳既给上界，也给完整收缩的下界零，而不推出单个任意高阶 tensor 的符号。

手工核对自环子集费用：
\[
\begin{aligned}
d=6:&\quad 4(1)(2)+4(2)(1)=16\le18,\\
d=8:&\quad 6(1)(18)+20(2)(2)+6(18)(1)=216+80=296,\\
d=10:&\quad 8(1)(296)+56(2)(18)+56(18)(2)+8(296)(1)\\
&\quad=4736+4032=8768.
\end{aligned}
\]
每个分支保留其余顶点的原 scalar costs，子项和至多旧顶点的 cost。四阶两分支的和为 \(2=c_4\)，无自环六阶的和为十八，二度为一。于是 FEC12 的 \(\prod c_{\deg}\) 归纳完整闭合。所有运算是有限有序和；平行边、物理碰撞、零 rates 和不连通 physical 模型不改标签数或符号论证。

## 6. FEC5、15：第四 Laplacian 的完整八方向计数

在 \(\Delta^4\Phi_k\) 中把四次 trace 各自的两枚方向保留为八个标签。任意子集分配到第一 covariance，余者到第二；只有偶数 \(j\) 存留。两阶数为 \(j+2\) 和 \(10-j\)，四条 trace edges 加原 dot-product edge \(m\) 总计五条。原 \(m\) 边使最初两顶点相连，各有原一枚外叶，恰符合 FEC12。

两个普通 cumulant 的带号系数积是
\[
(-1)^{j/2}(-1)^{(8-j)/2}=(-1)^4=1.
\]
所以没有另留负号，也没有把正上界乘上一项未知符号。各分配个数为二项式系数；即使 trace pairs 或物理位置相等，仍须保留全部这些 occurrence 分配。

| \(j\) | 标签分配数 | 度数 | 每项 cost |
|---:|---:|---|---:|
| 0、8 | 各 1 | \(2,10\) 或 \(10,2\) | 8768 |
| 2、6 | 各 28 | \(4,8\) 或 \(8,4\) | 592 |
| 4 | 70 | \(6,6\) | 324 |

故
\[
2(8768)+56(592)+70(324)
=17536+33152+22680=73368.
\]
每项均由同一个 \(v^{\mathsf T}A^4f\) 支付，FEC3 再支付原 \(F_k\)。该计数没有丢掉 \(j=4\) 中四条 trace edges 全跨两顶点的情形；那正是新的双六阶五平行边。常数不宣称最优，十八而非更小的六阶 cost 如实反映所采用的直接 \(9/4\) 输入。

## 7. FEC16–17：原两条完整 current 的 identity

本人重新核对 [QTM2、5–7][qtm] 的完整有限重建与[其完整审稿][qtmr]，并对照 [QFM2、5][qfm]。原 \(Q_k\) 先按 \(w_xG_{xk}/F_k\) 选择 \(x\)，再取 sources 为 \((x\triangle k,\varnothing)\) 的两条独立完整整数流。相同标记只取消奇边界，不删除 physical root；\(x=k\) 的真空通道、positive even edges、内部支路及两个 exterior partitions 均保留。

正 physical field 的 ghost construction 中，固定总多重图后对可区分 edge copies 沿仅依赖总图的 root-to-ghost 路径换色，是权重保持 involution。原 factorial 权由固定总计数下的 coloring binomials 恢复；不连 ghost 的根分量留下原 internal weight 与两份准确补域 partitions。按原源求和给
\[
\operatorname{Cov}_h(X,\sigma_k)=F_k E_{Q_k}H_C(z).
\]
\(Q_k,F_k\) 都是零场固定对象。零通道先在未归一化和中置零；有限 real partitions 正，恒等式从正象限解析延拓到全部实场，不建立负 ghost coupling 的概率。FEC16 的比值再除以其零场值，并平方，恰为这个 \(H_C\)。使用 normalized partition 或普通 partition 的固定 \(2^{|C|}\) 因子在这个双比值中抵消；QTM 的原 current 权和概率本身仍用其一致 normalized 约定。

补域 spin 在删点上零延拓。令原物理均值差为 \(\delta_i\)，则
\[
B_h^C(i,i)=\mathbf1_C(i)-2m_i\delta_i+\delta_i^2.
\]
从恒定平方 \(K_{ii}+K_i^2=1\) 沿原 \(X,\sigma_k\) 两方向求导，得到
\[
(\partial_i^2+2m_i\partial_i)\operatorname{Cov}_h(X,\sigma_k)
=-2\operatorname{Cov}_h(X,\sigma_i)\operatorname{Cov}_h(\sigma_k,\sigma_i).
\]
同一算子作用于 \(H_C\) 给 \(2H_C(\delta_i^2-\mathbf1_C(i))\)。逐项乘原 \(q_i\) 并求和即是 FEC17。观察率通过加权 spin 和 \(\|d_C\|^2\) 各有正确的一个 \(q_i\)；未插入 Gram 密度、场依赖的端点先验或额外 source renormalization。

## 8. FEC18–20：有限 signed jet 和原 pair 混合

有限零处 partition 非零，因此只在零处取任意固定有限阶的 Taylor jet 合法。FEC18 的 \(z\mapsto iz\) 是这一有限 jet 的符号记法；\(d_C(iz)=i g_C(z)\)，解析继续的是实变量平方和 \(\sum_i d_{C,i}^2\)，所以
\[
S_C-\sum_i d_{C,i}(iz)^2=S_C+\sum_i g_{C,i}(z)^2.
\]
这不是带复共轭的 Hermitian norm 或虚场概率。全部系数最终为实，四次 Laplacian 总阶八的因子 \(i^8=1\)，从而 FEC19 的等号与非负期望方向准确。

虽然 currents 的计数无上界，有限图只有有限个可能的分量集合 \(C\)，其原零场概率已由收敛 factorial 和定义。因此对这一个固定有限集合的 expectation 作有限阶微分合法，不需要尚未证明的高阶 moment UI、统一复场半径或无限体积 signed-jet dominated convergence。FEC5 除以原 \(F_k>0\) 得 FEC19；单个 \(\mathcal J_C\) 的正号从未用来交换或丢项。

原 pair 先验 \(\pi(k,x)=w_kw_xG_{kx}/V\) 正好混合原 \(Q_k\)，根权为 \(w_kF_k/V\)，和为一。零权扇区先省略再作根分母除法。\(H_C,d_C,S_C,\mathcal J_C\) 取决于同一 \(C\)、原模型和原 rates，没有新根参数。因
\[
\sum_kw_k v_k=f,\qquad
\sum_kw_kF_k=V,\qquad
\|f\|^2=\sum_iq_iF_i^2\le\sum_iw_iF_i=V,
\]
加权 FEC19 精确给 FEC20；再由 \(A^4f\le f\) 得最后的常数。这里没有将 Gram 加权 law、四标记 selected law 或实际 NS attachment density 当成原 pair law。

## 9. 剩余义务及 bounded novelty

[QFM §7][qfm] 及[完整 QFM 审稿 §8][qfmr] 明确给出五平行边的无自环双六阶图，指出其四边算法的保证到此停止；不是原第五矩或一般 cumulant 的反例。[FM6][fm6] 已经提供固定参考 matching 的六阶界。FEC 的新应用是把该实际量词用于五边连接图的单／双六阶情形，并计算完整八方向 trace。四阶 split、自环 identity、六阶 sign/constant 和原 current identity 归属清楚。此比较限于实际完整读取的这些直接源，不是全仓或全球优先权断言。

FEC19 仅给完整 signed jet 的 expectation 上界。要提取 \(E_{Q_k}S_C^5\)，还须在同一 jet 中辨识最高占据项，并下界所有额外 signed deletion-cumulant terms；旧 QFM14–18 支付的是第三 traced jet 的两种负部，不能自动覆盖第四 jet。原稿没有提供这个额外下界，且明确保留未付义务。因此本票也不从 FEC19 推出第五矩、第四矩自身 UI、正指数矩或实际 Gaussian full-predictor bound。

本有限稿未构造或过限无限-volume signed partition-ratio jet。CTP 与 C4D 原 current passage 在作者账里只是 frontier/scope 比较；本票没有把它们的原 moment passage 变成 FEC 的 signed-jet passage。那些 source bodies 的本人旧阅读记录也不增加 FEC 票数。没有在本稿中引入 lattice scale \(R\) 的全实极限、Gaussian window 或新的 rate normalization。

原题仍要求同一个固定纯幂归一化、唯一全部正实 mesh field law、全部实 Schwartz mixed moments、正非 Gaussian 振幅、完整 OS／聚类、光滑分离 kernels 及全部允许的 Möbius／SCT covariance。有限五边预算没有关闭其中任何整个目标合取。

## 10. 个人来源读账、执行边界与最终处置

六个直接 proof/review bodies 均由本人在本轮从固定 main 70b71b85b207307ffb5df0e468de5aba52c4839e 独立取得完整 UTF-8，并与作者只读原件及新审者副本逐字节匹配 returned Git blob。此后再次实际全文读取，未以先前 LAC/CPE 阶段的阅读或 PASS 代替：

| 来源 | 本轮实际完整读域 | LF / Git blob |
|---|---|---|
| QTM main | 1–150、151–300、301–446 | 446 / d2c2d13b9574f837e7350e869320bfdd1e511b44 |
| QTM review | 1–120、121–240 | 240 / d250e1d21f5105cfa13088205fc750c2783a40de |
| QFM main | 1–150、151–300、301–412 | 412 / 9ab176a4ae374e0260e6349207fcc313a6499e85 |
| QFM review | 1–105、106–205 | 205 / a7d9c8bab22d97dccccee35aa9b98cd88a36871d |
| FM6 main | 1–145、146–277 | 277 / 5e3351da943f6e806f4743979ae4b14213e9fb6f |
| FM6 review | 1–149 | 149 / 7fdc6d795ea7dd41d7a8bd1dde518d1625796246 |

共六件 1729 LF，全部完整。QTM/QFM 的已读 source reviews 各保留它们的非盲与先行依赖角色；FM6 review 披露作者形成时的 formula exposure。本人未把这些票的作者自报递归读取当成本人的 primary 阅读，未新打开全部 ALB/RP/GM/HM、SI/clock、CJN/BCS 祖先或各原作者 freeze。采用的有限 identities 和直接 replica 机制已在所读主稿中完整重建，并在本票独立检验；普通有限零场 GKS 是明列的既有比较前提。

根 AGENTS 本轮另从同一个固定 ref 完整读取并核 blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a。AGENTS2 未读。作者的四件、全部十二保护来源、LAC-v1 的三件及其旧冻结保持不变；只在新的 fec-review/ 写审稿、个人 metadata 与精确 source copies。审者不写 canonical、peer、shared、Forum 或任何远端 ref。

数学程序、枚举、模拟、CAS、旧 checker、收到脚本执行均为零。证明检查是上述逐式推理与手算。自写 uv Python 只处理文本、JSON、UTF-8 与 hashes。两次行政 staging 失败分别是 JS 安全 delimiter 检查在调用进程前停止，以及合并 source payload 过长在进程创建前被拒绝；改成逐文件复制后全部成功。它们未改任何原件。另一次对不存在的本地 AGENTS 路径的只读查询失败，随后用固定远端原件完成实际阅读；无遗漏的 protocol 内容。

**最终处置：FEC-v1 的全部 FEC1–20、完整图论归纳、原有限 law/normalizers、所有计数符号、来源和未编号限制 PASS。必改 0；可选修改 0；blocker 0；未解决异议 0；proof repair 0；作者修订 0。** 本报告、个人来源账与审查 freeze 完成后均须实际全文自读，再交作者实际接收。只产生这一张 FEC 新证明票；作者接收、root 汇总、归档和发布不增票，不自动支付下一 jet 的 signed deletion fees。

[qtm]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-third-moment.md
[qtmr]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-third-moment-review.md
[qfm]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-fourth-moment.md
[qfmr]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-fourth-moment-review.md
[fm6]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-matching-sixth-ursell-and-initial-fourth-budget.md
[fm6r]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-fixed-matching-sixth-ursell-and-initial-fourth-budget.md
