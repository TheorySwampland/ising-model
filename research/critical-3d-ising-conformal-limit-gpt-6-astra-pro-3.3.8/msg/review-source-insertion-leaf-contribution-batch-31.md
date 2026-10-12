# B31 完整非作者复核：源插入与整个 isolated-leaf 源项

Ising **3.3.8**。完整非作者审者：**/root / Lacia**。
日期：2026-10-12 UTC。

**完整 PASS，必修0。** 本票覆盖冻结主稿473 LF、LM1–LM26、
全部未编号证明、原概率法、source-index 退化、常数、限序及范围。
只新增一张 LM 独审票；原始共形标度极限问题仍 **OPEN**。

## 1. 确切对象和实际阅读

| 对象 | 冻结身份 |
|---|---|
| [LM 主稿](../work/source-insertion-leaf-contribution-batch-31.md) | 473 LF / 20,007 bytes / CR0 |
| SHA256 | 0cd16193f4db5b1b9a5ce1837613aaa4197c6485220b3bd939693682b6e94528 |
| Git blob | 5052565803d1feadba3a68b343dd831978f4c6a5 |
| [交审 formation](formation-source-insertion-leaf-contribution-batch-31.md) | 175 LF / 10,246 bytes / CR0 |
| formation SHA256 | 78685e608b050bb0fe963ec21df8221c1fc4fffc022b1258aed92e5768f88057 |
| formation Git blob | e30a68960f4cef2ad10210f71b6fdb22f732fa22 |

我完整读取主稿连续1–255、256–473及全部formation175，每次显示完整。
随后经 uv run 核定两个文件的 bytes、LF、CR、其他 C0、SHA256 和
Git blob；LM1–LM26各一次依序出现。全部匹配，未改作者字节。

唯一新证明作者是 /root/linear_response。作者独立形成连接上的标记
转移、完整 block 展开中的自旋源插入、孤立 a 的零项扩充，并自行
将结果加强到实际关闭概率与整个携带 \(w_a\) 的条件协方差部分。
我选择批号，要求核定全部实际可证范围与索引，但未给出新证明
步骤、修复或源插入公式。此前 BH/AP/LP 的完整独审和 PB 共同作者
身份分别保留；不因此成为 LM 作者，也不增加本票以外的 LM 票。
LP 审稿在 LM 形成时尚未被作者接收的历史状态准确，不应倒改。

## 2. LM1–LM7：原量与当前密度

源非零非负，抽样前固定，无限时可和。有限自由立方子图度数至多六，
所有顶点保留；无限结论使用指定临界自由态及自由有限删边态。
\(t=\tanh\beta\)、\(p=2t/(1+t)\)，W有限给F有界和V正。
\(S^K\) 始终只用非K路径，上法为原全图FK，下法是真正K-deleted法；
单调性和目标包含关系给 \(0\le R_K\le V\)。这不是完整方差损失。

每个偶集合的簇 parity indicator 递增，空集合恒一。当前 J 包含
retained 图并可能包含已恢复 K 边，B 尚未恢复。公平簇着色的有限
spin 展开给 LM5 的精确密度和协方差和，公共常数消去，实际分母
\(Z_{J,B}\ge1\)。空边界的非空环子集也有零协方差；其分母权重仍保留。
没有将当前分母或当前图替换为初始删图。

对 \(a\in\partial C\)，奇度确保一条 incident B 边仍缺失。选 retained
f后当前至多四条其他 incident 边需要关闭，因此实际
\(q_{J,a,z}\in[(1-p)^4,1]\)。先前恢复边也包括在这个事件内。
没有假定所有关闭事件独立，且后续证书保留真实q，而非只保留其下界。

## 3. LM8–LM12：整个带源权的协方差部分

外部法为真正当前 \(L_{J,a}=J\setminus\operatorname{star}(a)\)。
M只沿真正H中的retained路径，\(J_A\)则按L中完整连接检验转移后的
奇偶；这两种路径范围不能互换。转移集合删除a并切换z，处理z已在A
及结果为空两种情况，a不留在外部parity集合中。

在全闭事件下，leaf位Z独立于外部且为Bernoulli(t)，其开闭比是
\(p/[2(1-p)]=t/(1-t)\)。closed leaf有一个奇标记singleton；open leaf
把a的标记移到z簇，故 \(I_A=ZJ_A\)。leaf不会连通两个原外部簇，
因此 \(S^K=S_{\rm ext}^K+w_a^2+2w_aZM\)。独立展开正好给
\[
 t\operatorname{Cov}_L(S_{\rm ext}^K,J_A)
 +2w_a[tE_L(MJ_A)-t^2(E_LM)(E_LJ_A)].
\]
方括号又等于 \(t(1-t)E(MJ_A)+t^2\operatorname{Cov}(M,J_A)\)，
所以非负。LM11保留其整个表达式，乘实际q，然后对eligible a,z取最大。

固定pattern下FK关联，条件均值随pattern单调，pattern边际也关联，
这使全协方差的两部分非负。因而可乘真实pattern概率留下条件内
协方差，再只删去 \(S_{\rm ext}^K\) 项。LM12 的方向和费用正确。
空候选用零，空边界另定零；不同C各取最大不要求事件同时实现。

## 4. LM13–LM19：新标记转移与源插入的全部索引

我单独重建了这部分，而不是由 LP 乘积上界反推较大的联合量。
若x=z，LM13的连接自动成立，两边的parity集合相同。若x与z不同，
retained连接保证它们在同一L簇；在该簇同时切换两个标记不改变模二
计数，其他簇不变。所以
\[
 1_{\{z\leftrightarrow x\text{ through }H\}}
 I_{A\triangle\{a,z\}}\le I_{A\triangle\{a,x\}},\qquad x\ne a.
\]
即使x或z原来已在A，此论证仍成立。a在两边最终集合中都被删除。
乘非负源并求和得LM14，右边与z无关，这一点避免了额外neighbor倍数。

由q≤1并丢掉被减的非负乘积，\(\Lambda\le2tw_aT_{J,a}(A)\)。
先对a取最大再用非负和支配，得到LM15；无eligible leaf时零仍满足它。

LM16先在有限图证明。B与L边集不交，补边因子为
\(\prod_{e\in B}(1+t\sigma_u\sigma_v)\)，其spin期望就是Z。
插入 \(\sigma_a\sigma_x\)，逐点使用 \(\sigma_v^2=1\) 后恰得
\(\partial C\triangle\{a,x\}\)。公平簇着色识别旧moment为Ψ，
新两点moment为G，于是
\[
 \sum_{C\subset B}t^{|C|}\Psi_L(\partial C\triangle\{a,x\})
 =Z_{L,B}G_{L+B}(a,x),\qquad a\ne x.
\]
这是辅助当前图的精确恒等式，不改变原历史先验。

固定a后 \(L_{J,a}\) 不依赖C或z，故可合法按C求和。在该图a孤立；
若 \(a\notin\partial C\)，转移集合仍含单独标记a，对应Ψ严格为零。
因此限制 \(a\in\partial C\) 的和被精确补全为所有C，空边界也只补零。
这没有平均错误的当前图，也没有改变奇偶multiplicity。

LM18中的比值 \(Z_{L_{J,a},B}/Z_{J,B}\le1\)，因为L包含于J且各
parity indicator单调，逐项比较即可。\(L_{J,a}+B\subset J+B\subset E\)
给G比较。全部x=a从始至终排除，最后才以 \(G_E(a,a)=1\) 写成
\[
 \mathcal U_{K,J}(B)\le2t\sum_{a\in V(B)}w_a(F(a)-w_a).
\]
没有用普通集合 \(\{a,a\}\) 错代表两个可抵消插入；x=z也已独立处理。
这一步不依赖新温度界、history矩或未经给出的外部定理。

## 5. LM20–LM26：分块、原平均及全部极限

有限K的有序分块数有限，空K用空分块。部分packing可补剩余单边，
目标不变、增量非负，所以最大 \(\mathfrak U_K\le R_K\le V\)。
块可共享顶点，只要求边不交；LM22把每个block顶点的非负
\(h_w(a)=w_a(F(a)-w_a)\) 至少计入一条incident block边，再按K边精确
合并。这正确支付共享顶点的重数，给LM23的逐历史上界。

实际q的下界和FKG给 \(\Lambda\ge c_0w_a(E_LM)(E_LJ_A)\)。
每项同一Z归一化并取相同有序分块最大，故 \(\mathfrak L_K\le\mathfrak U_K\)。
新U上界来自源插入；这一包含关系本身不支持反向推理。

LM25保持原有序source-pair G权重、原deterministic parity trail、
所有零查询及对角空历史。BH中原SP/HS switching hit和无M0的HC完成
分别支持 \(\nu(a\in V_H)\le F(a)^2/V\) 与有限K几乎必然。
每条查询边赋给实际active endpoint，每点至多六条；另一端不必被访问。
六个零位移加六个neighbor位移，结合原平移源方差V和Cauchy–Schwarz，
给 \(E_\nu[F_*\sum_{e\in K}(w_u+w_v)]\le12F_*^2\)。
因此原平均为至多24tF_*²，且由U≤V自动可积；无需查询数或选择数的矩。

PB25–PB31的原方差一Gaussian/full-spectrum/Poisson结论是
\(n_{{\rm eff},N}\ge c_{\rm eff}N\)，对每个实N≥4成立。
代入LM23–LM25得到LM26，Markov给同一非负U的概率上界。
所有block大小、形状、排序、随机选择与原history依赖都先被逐历史
最大支配；没有重加权ν或改变V，没有新的纯幂归一化假设。

有限证明先固定K、有限源和所有局部stars。自由增图耦合下，retained
连接有有限路径witness；有限even parity事件可在每簇内配对marked
vertices并选择有限路径，因此也有有限witness。有限乘积、展开和、
源插入等式随之通过；Z≥1，固定关闭事件的条件期望由正概率比值通过。
再补可和源，二次尾误差至多2Wε，M、EM和E(MJ)尾误差至多ε。
固定K时全部choices有限，最大亦可通过。之后才用原已完成history法
积分，最后变化实N；未假定W_N一致有界或进行不可积history长度的交换。

## 6. 完整范围、来源与判定

本稿确实包括raw E(MJ)、被减乘积、真实q、真实Z和整个选定leaf的
\(w_a\) 协方差部分。剩余 \(qt\operatorname{Cov}_L(S_{\rm ext}^K,J_A)\)
没有显式 \(w_a\)，也不受新源插入预算控制；其他pattern与pattern之间
的协方差同样没有得到该上界。因此U≤R不能反向，U平均消失不证明
真实R消失、Gaussian性或原题。BH有限K正性和OF/CF衰减下界均相容。

直接源是[完整BH850](../work/local-block-response-and-history-obstruction-batch-26.md)、
[BH独审321](review-local-block-history-obstruction-batch-26.md)、
[完整LP442](../work/full-parity-leaf-product-obstruction-batch-29.md)的定义，
以及[PB746](../work/pinned-prefix-budget-batch-18.md)的指定结果。
这些主稿和已有审稿此前均已完整读取；我的LP完整独审206也已全文回读。
LM16在本稿自含重导，不用未读外部文章。SP/HS/HC当前/旧冻结与逐人
实际读域沿BH精确账本保留，本次没有新外部全文抓取或新增source审票。
LP作者后续接受的消息已收到；截至本审稿不另声称读过其接受追加全文。

数学程序、数值实验、图枚举、CAS、形式证明器及旧诊断重跑均为0。
Python仅经uv run做文档身份、控制字节、标签与链接核验。
只新建此审稿，不改冻结主稿、formation历史、其他unit或共享文件。

**全部LM1–LM26及未编号论证完整PASS，必修0。** 作者之后必须实际
完整读取再记录接受；本票不预填未来接受或发布状态。
