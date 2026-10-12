# B29 完整非作者复核：真实分母下的全部奇偶 leaf 乘积证书

Ising **3.3.8**。完整非作者审者：**/root / Lacia**。
日期：2026-10-12 UTC。

**整稿 PASS；必修修改 0。** 覆盖冻结主稿全部442 LF、LP1–LP26、
全部未编号论证、原概率法、常数、source/graph/history 极限与不推出项。
本票是 LP 的一份完整独审，不是 BH、AP、PB 或 peer 来源的新增审票。
原始非高斯共形标度极限问题仍 **OPEN**。

## 1. 对象、实际阅读与独立性

| 对象 | 冻结身份 |
|---|---|
| [LP 主稿](../work/full-parity-leaf-product-obstruction-batch-29.md) | 442 LF / 19,577 bytes / CR0 |
| SHA256 | 5894225d8445d1a10514c3875832c90a4b0645e96ed319206f964745cd85844d |
| Git blob | ddf88df7ccdf3074edbfdc004c251d46fbb35e5a |
| [交审 formation](formation-full-parity-leaf-product-batch-29.md) | 168 LF / 9,398 bytes / CR0 |
| formation SHA256 | dc8a29a9a52809d3018aa5a968658a6727f127369094e1f819b4d0bb881b70ee |
| formation Git blob | 255cd450d537cebd0d829b37c3a1b708d64fc669 |

我完整读取主稿连续1–250和251–442，两个显示均完整；再完整读取
formation168。随后经 uv run 实核 bytes、LF、CR、其他 C0、SHA256、
Git blob，以及 LP1–LP26 各一次依序出现，均吻合。没有改这两个文件。
本表继续绑定历史交审 formation，不预绑定作者未来的接受追加。

唯一新证明作者是 /root/linear_response。作者先独立提出两奇端点的
actual-normalizer 比较，继而形成所有非空偶集合的 leaf 标记转移，
再把真删图乘积加强为当前 exterior 法下的乘积。我选定批号并要求
核定全部奇偶、分母、退化与限序；没有提供新公式、证明步骤或修复。
我对 AP、BH 的独审和对 PB 的共同作者身份均已披露，不使我成为
新 LP 证明的作者，也不产生额外 LP 审票。

LP 形成时作者尚未接收 AP 审稿；主稿/formation 的历史陈述准确。
作者后来实际读取并接受 AP 审稿，这发生在 LP 冻结之后，未倒改
LP 主稿。另在 LP 冻结后作者提出 B31 的 raw 联合质量候选；该候选
不在本票范围，不是 LP 前件，也不能据其尚未审定状态改变本票结论。

## 2. LP1–LP9：同一目标、当前 exterior 与所有偶集合

有限图为度数至多六的自由立方子图；无限图为指定临界自由态。
全部删边保留顶点。\(t=\tanh\beta\)、\(p=2t/(1+t)\)，
\(c_0=2t(1-t)(1-p)^4>0\)。源在抽样前固定，非零非负；无限时可和。
于是 \(F_*\le W\)、V正，二次目标有界，固定 K 的所有量有定义。

LP4 始终用忽略全部 K 的 \(S^K\)，上法为原全图 FK，下法为真正
K-deleted FK。图单调性与 \(S^K\le S^\varnothing\) 给 \(0\le R_K\le V\)。
此前恢复的 K 边只改变分布，不改变目标所允许的连接路径。

任意有限偶集合 A 的 \(I_A\) 是每个 open cluster 都包含偶数个
A 顶点的 indicator。合并簇保持这个性质，因此它递增，\(\Psi_J(A)\)
随图增加。空集合为一，两点集合为连接概率。这不是将所有多点
spin correlation 擅自分解成两点函数；每个 parity 事件完整保留。

当前 \(L_{J,a}=J\setminus\operatorname{star}(a)\) 包含真正
\(H_{K,a}=E\setminus(K\cup\operatorname{star}(a))\)。两图都隔离 a。
LP7 的 M 只使用 H 中的路径，却按当前 \(\varphi_L\) 取期望；这两个
角色清楚分开。图单调耦合及路径包含关系给
\(F_H(z)\le\widehat F_{K,J,a}(z)\le F_E(z)\le F_*\)。
排除源点 a 不损失 H 场中的任何项，因为 z不同于孤立 a。

LP9 在 \(a\in A\) 与 retained leaf 上取有限最大。\(A\triangle\{a,z\}\)
删除 a 并切换 z，仍为偶集合且不含 a。若 \(A=\{a,z\}\)，结果为空，
应使用 \(\Psi_L(\varnothing)=1\)。空候选为零，另将空 A 的 m 定为零。
这些定义同时覆盖零源权、无 eligible leaf 和多点退化情形。

## 3. LP10–LP15：完整正展开与精确 leaf 条件协方差

当前 B 全部尚未恢复，故 B 与 J 边集不交。公平独立的 FK 簇着色
使补边密度在旧坐标上正好为
\[
 D_B/Z_{J,B},\qquad
 D_B=\sum_{C\subset B}t^{|C|}I_{\partial C},\quad
 Z_{J,B}=\sum_{C\subset B}t^{|C|}\Psi_J(\partial C).
\]
Edwards–Sokal 的公共因子消去；空子集给分母至少一。主稿一直使用
真实当前分母，既不冻结为初始删图，也不代换成粗分母。
同一目标下的真实增量是 LP11 的协方差和除以 Z。各项非负；空边界
包括非空环子集，其 indicator 恒一，协方差恰为零。因此保留所有
非空边界就保留了整个可能非零的正展开，而不仅是两奇端点。

对所选 \(A=\partial C\ne\varnothing\) 的任何 \(a\in A\)，a有 incident
C 边，而它在 J 缺失。保留 \(f=\{a,z\}\notin K\) 后，其余当前存在
的 incident 边至多四条；实际全闭概率至少 \((1-p)^4\)。这包含此前
恢复边的关闭费用。空 eligible 集合直接用零下界，不需强行构造 leaf。

固定 pattern 后 FK 仍关联；提高已见 pattern 会合并边界分块并随机
增加未见边。两个递增条件均值随 pattern 递增，pattern 边际关联，
故全协方差的两个部分均非负。因而可以保留指定 pattern 的条件
协方差并乘真实概率。这里没有把无条件 FKG 当作全部所需论证。

全闭后 leaf 位 Z 独立于真实 \(\varphi_L\) 外部，服从 Bernoulli(t)。
LP12 的关键转移有两个完整分支：Z为零时含 a 的 singleton 奇数，
原 \(I_A\) 为零；Z为一时 a 的一个标记加入 z 所在外部簇，模二切换
z 正好给 \(I_A=Z I_{A\triangle\{a,z\}}\)。若 z 原来已标记，两个标记
抵消；其他簇的奇偶不变。空转移集合也包括在内。

leaf不会在两个外部点间新建路径，故
\(S^K=S_{\rm ext}^K+w_a^2+2w_a ZM\)。外部三量均递增，独立展开给
\[
 \operatorname{Cov}(S^K,I_A\mid\mathrm{closures})
 =t\operatorname{Cov}_L(S_{\rm ext}^K,J_A)
 +2w_a\{t(1-t)E_L(MJ_A)+t^2\operatorname{Cov}_L(M,J_A)\}.
\]
保留 \(2w_at(1-t)E_L(MJ_A)\)，再用 FKG 下界为乘积，恰得 LP14。
支付全闭费用、每个 C 分别取最大并正向求和得到 LP15。
各最大对应不同 pattern 并不要求那些 pattern 同时发生；这里求和
的是同一当前法下已经证明的数值不等式。

## 4. LP16–LP22：真实分母的统一费用与 AP 包含关系

\(L_{J,a}+f\subset J\)，且 a 在较小图中为 leaf。因此图单调性与
同一奇偶转移给出
\[
 \Psi_J(A)\ge t\Psi_{L_{J,a}}(A\triangle\{a,z\}).
\]
这是两个自由图法的比较，LP16 不需要额外关闭概率；LP15 中真正
使用条件事件的费用仍独立保留。混淆这两种比较会错乘或漏乘费用，
冻结主稿没有这样做。

\(a\in\partial C\subset V(B)\)，故 \(w_a\le\eta_w(B)\)。结合
\(\widehat F\le F_*\)，对每个最大候选均有
\(m_{K,J}(\partial C)\le(F_*/t)\eta_w(B)\Psi_J(\partial C)\)。
将全部非空边界的正项放回真实 Z，所得分式正好为
\[
 1-\frac{\sum_{C\subset B:\partial C=\varnothing}t^{|C|}}{Z_{J,B}}
 \in[0,1].
\]
零边界的全部环权没有丢掉，分母归一化完全支付。因此每块至多
\((c_0F_*/t)\eta_w(B)\)，不依赖块的大小、形状或 A 的基数。

固定 K 的有序分块有限。每块恢复前使用它真正的当前 J；同一目标
telescope 给总证书至多 R。任意部分 packing 可用剩余单边补完，
增加非负项后被有序分块最大支配。空 K 对应空分块。
每块选最大源权顶点及本块一条 incident 边，不同块的所选边不同，
即使共享顶点也成立。故最大满足 LP21 的一次 K 边端权和上界。
对当前图、分母或排序取最大不会重新引入块数因子。

LP22 的两个因子分别在当前 L 下大于等于真 H 下的对应量。
两点边界时，包括 z 等于另一个奇端点的情形，H 候选恰为 AP5。
再由 \(Z_{J,B}\le(1+t)^{|B|}\) 以及其他边界项非负，逐块 LP 证书
支配 AP 的 coarse-normalizer 两奇端点证书。补完整 packing 后
\(\mathfrak C_K\le\mathfrak L_K\)。这是定义级比较，并未假定 AP
的证书就是完整真实协方差，也未依赖未来的 AP 审查结果。

## 5. LP23–LP26：原历史平均、全实 Gaussian 与限序

原 source-pair 权重仍为 \(w_xw_yG_E(x,y)/V\)，使用原 deterministic
parity trail、全部零查询与对角空历史。采用 BH 已重导的原 SP/HS
hit 界 \(\nu(a\in V_H)\le F(a)^2/V\)，以及 HC 的无 M0 proper completion。
无限 hit 的来源限序仍是先限完成查询数、有限 cylinders 过自由盒，
再放开完成数；没有新添未加权长度矩。

每条查询边赋给当时真实 active endpoint，每点至多六条。
另一端不必被访问，LP24 仍把两个端权通过 active endpoint 支付。
一个零位移系数六加六个邻居位移，结合
\(\sum_a w_{a+d}F(a)=E(X_dX)\le V\) 和 \(F(a)^2\le F_*F(a)\)，
精确给 \(E_\nu[F_*\sum_{e\in K}(w_u+w_v)]\le12F_*^2\)。
平移源方差仍为 V，Tonelli 处理非负和，不需要临界 G 空间可和。
这里的访问映射与每块选择的最大源顶点不同；主稿明说后者无需被访问。

于是 \(E_\nu\mathfrak L_K\le\min\{V,12c_0F_*^2/t\}\)。
PB25–PB31 提供原完整谱、Poisson 与方差一 Gaussian 的
\(n_{{\rm eff},N}\ge c_{\rm eff}N\)，对每个实 N≥4 成立。
代入给 LP26 的平均上界，Markov 给同一非负证书的概率上界。
常数不依赖分块、奇端点数、query数或N；没有采用新温度数值或纯幂。

有限图论证先固定 K、有限源和有序分块。任意有限偶 A 的 parity
条件都有有限 witness：在每个满足偶数条件的簇内配对其标记，选
有限多连接路径。自由增图耦合因此传递所有 I、retained 连接、有限
和与乘积；Z至少一。全闭是概率统一正的固定 cylinder，其条件期望
由比值传递。这个论证没有对任意非局部事件直接使用弱收敛。

可和源尾质量 \(\epsilon\) 改变二次量至多 \(2W\epsilon\)，每个
current exterior 场至多 \(\epsilon\)。固定 K 时全部选择有限，故最大
也能传递。之后才用已完成的原历史法平均；\(\mathfrak L_K\le V\)
提供自动可积性，hit/shift 给更强上界。Gaussian N 最后变化，未要求
W_N 一致有界，也未交换增长 source 与 uncontrolled history 极限。

## 6. 证明范围、来源与最终判定

本稿确实去掉 AP 的粗分母和两奇端点限制，并保留了更强的当前
exterior 因子。它证明的是指定乘积证书的上界。LP14 的
\(E_L(MJ_A)\ge E_LM\,E_LJ_A\) 不能反向；本票没有据乘积界推出
raw 联合项、其他非负协方差项、关闭事件外、完整增量或 R 的上界。
任何后续 raw 结果必须有另一个已核定的证明。有限K正响应及OF/CF
衰减下界与本稿相容；非高斯场极限、固定纯幂、全网格唯一性、混合矩、
OS/聚类、光滑核与完整 Möbius/SCT 仍未由这里得到。

直接源链是完整 [BH850](../work/local-block-response-and-history-obstruction-batch-26.md)
和[独审321](review-local-block-history-obstruction-batch-26.md)、完整
[AP430](../work/arbitrary-block-packing-obstruction-batch-28.md)的显式定义，
以及 [PB746](../work/pinned-prefix-budget-batch-18.md) 的指定 Gaussian 结论。
这些完整主稿及已有审稿我此前均已完整读取；AP 的新完整审稿240
由我形成并全文回读，原formation185与后续append186–227已分别完整
接收。此次不新增任何 BH/AP/PB 源票。SP/HS/HC 的当前/旧冻结和
reader-specific 读域继续用 BH 的精确记录，没有新读外部全文的声明。

没有新外部 primary 抓取、数值温度前提、Watson 公式或未完成候选
进入 LP。各 unit 按模型、假设、证明与实际来源范围接收，编号无优先性。
数学程序、数值实验、图枚举、CAS、形式证明器及旧诊断重跑均为零。
文档核验只通过 uv run；本任务只新建此审稿，未修改作者冻结件、
其他 unit 或共享文件。

**完整 LP1–LP26、全部未编号步骤 PASS，必修0。** 作者的后续全文
读取与接受尚待实际发生，不能由这份审稿代为宣称。
