# B28 完整非作者复核：任意块 packing 的两奇端点证书限制

Ising **3.3.8**。完整独审者：**/root / Lacia**。
日期：2026-10-12 UTC。

**结论：PASS，必修修改 0。** 本票覆盖冻结主稿全部 430 LF、
AP1–AP24、所有未编号证明、原概率法、常数、限序、来源与范围。
这是 AP 新证明的一份完整非作者复核；不是新增的 BH、PB、SP、HS
或其他 unit 的独审票。原始非高斯共形标度极限问题仍 **OPEN**。

## 1. 冻结对象与实际形成边界

| 对象 | 确切身份 |
|---|---|
| [AP 主稿](../work/arbitrary-block-packing-obstruction-batch-28.md) | 430 LF / 19,059 bytes / 0 CR |
| 主稿 SHA256 | cfd4733c1575b782b5ba6fbb9fe00203ff363c7fe3ad8fff0e8d766aabc4b9de |
| 主稿 Git blob | 10c0e88934f1ec65fb82b7ee9b2f6187226c3ae4 |
| [交审形成记录](formation-arbitrary-block-packing-batch-28.md) | 185 LF / 10,582 bytes / 0 CR |
| 形成 SHA256 | 107abf31cb0258cee961c8414e5b6336aeb1aace787051eef670e792d1b59a17 |
| 形成 Git blob | a9c1352b90dd62268da61dcd31175f0e25a2962c |

我先完整读取主稿连续 1–235、236–430，再完整读取形成记录 185 LF；
各次显示均完整。随后经 uv run 实算两个文件的 bytes、LF、CR、
SHA256 和 Git blob，全部吻合。没有修改主稿或交审形成记录。
未来作者的审稿接受追加应保留这个历史交审身份。

唯一 AP 新证明作者是 /root/linear_response。作者先提出带温度条件
的全路径候选，随后自行发现 edge-disjoint packing 不需要该条件，
再独立提出任意两奇端点子集的根边计费。我选择研究批次、要求明确
原法、实际 normalizer 和四个以上奇端点的范围，并叫停不再必要的
Watson 搜索；没有提供新公式、根边选择、子集求和步骤或修复。
本票是在冻结后独立逐步重建所得。此前 BH 独审与 PB 共同作者身份
不会被算作 AP 作者贡献，也不增加本票以外的 AP 审票。

作者在 AP 冻结后另提出 actual-normalizer 及更广奇端点候选，
另行安排在 B29。那些尚未审定的后续论证没有进入本次 PASS，
也不是 AP 任一步骤的前提；本票不把后来的候选倒填进冻结主稿。

## 2. AP1–AP7：对象、同一响应与有限最大

\(t=\tanh\beta\)、\(p=2t/(1+t)\)、\(\lambda=t/(1+t)\)，
\(c_0=2t(1-t)(1-p)^4\)。任意有限正 \(\beta\) 下常数为正。
有限图是自由边界立方晶格子图，度数至多六；删除后保留所有顶点。
无限结论使用指定临界自由态及真正有限删边自由态。

源在抽样前固定，非零非负；无限时总质量 W 有限。因此 F 至多 W，
二次目标有界，V 正。AP4 的上法在全图 FK 下计算忽略全部 K 的
连通性，下法是真正 K-deleted FK；两者计算同一 \(S^K\)。
图单调性给非负差，而 \(S^K\le S^\varnothing\) 给 \(R_K\le V\)。
这里没有将外部响应偷换为完整方差损失。

AP5 的最大遍历两个方向与各至多六条 retained 边，空候选给零。
其图 H 同时删除全部 K 和所选端点的整个 star，不含已经恢复的 K
边。两端点来自具体 C 的奇边界时，各至少缺一条本块边；至多十二
候选这一通用上界足够。若 retained leaf 的另端就是第二奇端点，
下文的外部连接事件恒为一，公式仍然有效。

AP6 保留所有 \(|\partial C|=2\) 的 C，包括另外含环或偶度连通分量
的 C；没有将 C 错认成一条简单路径。每个非空 B 是 K 的任意子集。
AP7 的 blocks 可以不连通、共享顶点、共享 retained 边，也可不覆盖
K，只要求 K 边互不重叠。固定有限 K 时所有 packing 有限，因而
最大真实存在。空 K、空 packing 和所有候选为零均与定义相容。

## 3. AP8–AP10：当前块密度与正展开

依所选次序恢复 packing 的各块，最后恢复剩余边。每一项使用同一
\(S^K\)，差非负且严格 telescopes 为 \(R_K\)。辅助恢复序号不是
原 observer 的查询序号。当前 J 包含全部 retained 边，并可能含
此前恢复的 K 边；当前 B 与 J 的边集不交。

对 J-open clusters 作独立公平着色，补一条边的因子为
\((1-p/2)(1+t\epsilon_u\epsilon_v)\)。常数在归一化时消去。
展开并对着色求期望，得到
\[
 D_B=\sum_{C\subset B}t^{|C|}I_{\partial C},\qquad
 \frac{d\varphi_{J+B}|_J}{d\varphi_J}
 =\frac{D_B}{E_{\varphi_J}D_B}.
\]
每个簇与 \(\partial C\) 的交集均为偶数，恰是着色平均非零的条件。
合并两个满足偶数条件的簇仍满足该条件，所以 \(I_A\) 递增。
零边界项的 indicator 恒为一；两奇端点时正好是两点连接 indicator。
空子集贡献一，全部 indicators 至多一，因此
\(1\le D_B\le(1+t)^{|B|}\)，无需 B 的形状或大小限制。

由于目标忽略 B，真实增量等于展开的协方差和除以真实期望分母。
所有协方差由 FK 关联性非负。丢弃非两奇端点项，再用分母上界，
得到 AP10 的下界。其方向正确，没有先冻结 J，也没有把
\(E_JD_B\) 与 \((1+t)^{|B|}\) 宣称相等。

## 4. AP11–AP13：每个子集的真实 leaf 费用

对每个被保留的 C，所选奇端点 a 必有一条 incident C 边；这条边
在当前 J 缺失。另选 retained \(f=\{a,z\}\)。度数至多六，所以
当前其他至多四条 incident 边需要关闭，包括已恢复但不应留在 a
处的 K 边。FK 的逐边开概率至多 p，故这个实际 pattern 的概率
至少 \((1-p)^4\)，不要求不同关闭事件独立。

这里不只使用无条件关联性。固定边 pattern 后剩余 FK 法关联；
提高 pattern 会合并边界分块并随机增加其余边。两个递增函数的
条件均值因而随 pattern 递增，而 pattern 的边际也关联。
全协方差的条件内项与条件均值项均非负，可以保留指定全闭 pattern
并支付其实际概率。主稿已经把这两个符号环节逐一给出。

关闭后 a 为 leaf。外部法是真实当前 \(L=J\setminus\operatorname{star}(a)\)，
leaf 位 Z 独立于该外部法且服从 Bernoulli(t)。M 只沿外部非 K 边
计算 z 的源质量；\(J_b\) 则可使用此前恢复的 K 边。
完整目标与连接事件严格等于
\[
 S^K=S_{\rm ext}^K+w_a^2+2w_a ZM,
 \qquad I_{a,b}=ZJ_b.
\]
这保留全部源；没有忽略同簇内其他质量或将 M 误放到全 J 连接中。

独立展开给
\[
 \operatorname{Cov}(S^K,I_{a,b}\mid\mathrm{closures})
 =t\operatorname{Cov}(S_{\rm ext}^K,J_b)
 +2w_a\{t(1-t)E(MJ_b)+t^2\operatorname{Cov}(M,J_b)\}.
\]
外部三者递增，故可留下正项，再用 \(E(MJ_b)\ge EM\,EJ_b\)。
最后才把当前 L 与真正 H 比较。M 在 H 下恰给 \(F_H(z)\)，
\(J_b\) 给 \(G_H(z,b)\)；孤立 a 的源不贡献前一项。
每个 C 分别取最优方向与 retained leaf，得到数值协方差下界
\(c_0m_K(\partial C)\)。对不同 C 不需要同时实现其最优关闭事件。

代回 AP10 并沿同一目标求和，任意 packing 的证书均不超过 R。
取有限最大后仍有 \(0\le\mathfrak C_K\le R_K\le V\)。
这也已经给出了原历史平均下的自动可积性。

## 5. AP14–AP17：任意大小、形状与 packing 的统一计费

选择每个 C 的最大值实现方向 a，再选择实际属于 C 且 incident
于 a 的边 \(e(C)\)。奇度保证这样的边存在；零 maximum 时任选
一奇端点及 incident C 边即可，所有不等式仍成立。
由 \(F_H\le F_*\)、\(G_H\le1\)，
\(m_K(\partial C)\le F_*(w_u+w_v)\)，其中 \(e(C)=\{u,v\}\)。

关键并不是路径数量，而是根边确实属于 C。对固定 \(e\in B\)，
去掉其余所有边界、方向及选择限制后，精确有限和为
\[
 \frac{\sum_{C\subset B:e\in C}t^{|C|}}{(1+t)^{|B|}}
 =\frac{t(1+t)^{|B|-1}}{(1+t)^{|B|}}=\lambda.
\]
这在每个正 \(\beta\) 都成立，不需要 \(5\lambda<1\)，也没有用
临界温度数值或未经审定的 Watson 公式。于是 AP16 的 block 上界
成立；packing 的 K 边不交正好允许再合并为一次 K 边端权和。
在逐历史上界后取最大，不会付选择数量或熵的额外因子。

简单路径的全路径 C 是 AP6 的一个正项，故任意长度的 BH 路径
证书被 AP17 纳入。也可用所选首边彼此不同、\(\lambda^\ell\le\lambda\)
直接证明这较小子类的上界。主稿区分了任意重叠路径总和与
edge-disjoint packing；前者没有被这一步无条件涵盖。

## 6. AP18–AP22：原法、实际访问和常数 12

AP18 保留原临界 G 加权有序 source pair、原 deterministic-order
parity trail 和原归一化 V；所有零查询仍计入 K。对角 pair 用空
历史。原完成性给每条实际历史有限 K，不要求平均长度有限。

AP19 是 BH 已逐步重导的原 SP/HS hit 界。有限有源流加独立真空流，
访问蕴含总流连接；在这两个指定源集下标记副本 switching 给两点
函数乘积。无限时先限完成查询数，再取有限 cylinder 的自由盒
极限，最后用原 proper completion 放开；不借 M0 或新的场假设。
用恰好原 source-pair 权重求和，给 \(\nu(a\in V_H)\le F(a)^2/V\)。

AP20 把每条不同的 queried edge 赋给查询当时真正被访问的 active
endpoint。每点最多六条，故所得端权总和至多
\(\sum_{a\in V_H}(6w_a+\sum_{|d|_1=1}w_{a+d})\)。
零回答的另端不必被访问，证明没有犯这个替换错误。
这个 active-endpoint map 与上一节的 C 根边 map 是不同的映射。

在同一平移不变自旋态中平移整个源，方差仍为 V；两个源和有界，
故 Cauchy–Schwarz 给 AP21 的 \(0\le\sum_a w_{a+d}F(a)\le V\)。
未平移项恰为 V。Tonelli、hit 界及一次 \(F(a)\le F_*\) 因而给
\[
 E_\nu\left[F_*\sum_{\{u,v\}\in K_H}(w_u+w_v)\right]
 \le\frac{F_*^2}{V}(6V+6V)=12F_*^2.
\]
临界 G 无须空间可和；\(E|K_H|\) 与 \(E|V_H|\) 无须有限。
先逐历史取任意 packing 或最大，再平均，完全保留原概率法。

## 7. AP23–AP24、全部无限 passage 与不推出项

有限证明先固定 K、有限源及所有需要的 incident stars。自由 FK
在增图耦合中增加；每个连接有有限路径 witness，有限 terminal
parity 条件也由有限连接 witness 检验。忽略 K 的连通性同样通过。
指定关闭事件是正概率 cylinder，条件期望可用比值传递。
这足以传递当前密度与协方差比较，没有对任意非局部事件直接
套用弱收敛。

再补可和源，尾质量 \(\epsilon\) 改变二次目标至多 \(2W\epsilon\)，
改变线性 F 至多 \(\epsilon\)。固定 K 时 choices、subsets、blocks
和 packings 均有限，故求和和最大均可传递。之后才对已经完成的
原历史法平均；最后变化 Gaussian N。全程没有交换不可积历史长度
与带符号期望，或要求 W 对增长的 N 一致有界。

AP23 保留原 \(w_N=g_N/A_N\)、\(V_N=1\)。PB25–PB31 提供对每个
实 \(N\ge4\) 的 \(n_{{\rm eff},N}\ge c_{\rm eff}N\)。由 AP1 得
\[
 E_{\nu_N}\mathfrak C_{K_H}(w_N)
 \le\frac{12c_0\lambda}{c_{\rm eff}N},\qquad
 \nu_N(\mathfrak C_{K_H}\ge\epsilon)
 \le\frac{12c_0\lambda}{\epsilon c_{\rm eff}N}.
\]
第二式是同一非负证书的 Markov 界。常数不依赖块长、形状、packing
个数、恢复顺序或 N；这里没有重新估计 \(\beta_c\) 或假定纯幂归一化。

AP15 依赖粗分母，AP10 丢弃四个及更多奇端点项；本稿没有证明
这些被丢弃的范围受同一论证约束。后续 B29 候选需另外独审。
最关键的方向仍是 \(\mathfrak C_K\le R_K\)：证书平均消失不推出
真实 R 或其原平均消失，更不推出 Gaussian 极限。BH 的有限 K
严格正性、OF/CF 的衰减正下界均与本结果相容。宏观正反馈、完整
原始共形标度极限定理仍未得到。

## 8. 实际源链、程序与整稿判定

直接数学前件为 [BH850](../work/local-block-response-and-history-obstruction-batch-26.md)
及 [BH 完整审稿321](review-local-block-history-obstruction-batch-26.md)，
身份如 AP 的来源表。我此前完整读取 BH 的 1–440、441–850 并形成
其完整非作者审稿，完整回读该审稿321；本次不重复宣称一张 BH 票。
BH 原形成244及作者追加245–289均已按实际范围接收。

[PB746](../work/pinned-prefix-budget-batch-18.md) 和其完整审稿此前
已全文接收；我是 PB 共同作者之一，这里采用其已付谱与 Gaussian
结论，不称新的 PB 独审。SP/HS 当前证明与旧审稿目标、HC 的完成
输入以及 reader-specific 的实际范围继续按 BH 完整审稿和来源账
分开记录。本次没有新抓取或全文复核那些 peer/primary 来源。
各 unit 的来源地位按确切模型、前提、证明和已读范围判断。

AP formation 记录的未完成 Watson/FILS 等导航是作者实际未采用
的探索。我完整读取该形成说明，没有自行核定其中外部公式，
也没有把它们纳为 AP 的温度前提或本票的数学来源。

本次没有数学程序、数值积分、随机模拟、图枚举、CAS、形式证明器
或旧诊断重跑。Python 只经 uv run 做文件身份、控制字符、公式标签
和本地链接等文档核验。精确有限子集和 AP15 是手推的代数恒等式。
只新建本审稿；未改主稿、形成历史前缀、其他 unit 或共享文件。

**整稿判定：AP1–AP24 与所有未编号步骤完整 PASS，必修 0。**
作者须实际完整读取这份审稿并记录接受；本票不预填该未来动作。
