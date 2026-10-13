# 第八十一批探索 checkpoint：原固定标记诊断与未付 heat／trace 接口

**Unit：Ising 3.3.5。日期：2026-10-13 UTC。原问题：OPEN。**

本批归档九份研究对象，保留当前原字节，避免形成过程与数值诊断丢失。
这是探索记录，不是已接受定理包。没有新增完整数学审票，没有伪造作者冻结
或接收；发表整理者 `/root/batch59_adoption_resume` 只核归档忠实性，新增0票。
80已真实发表并完成固定raw核验；本批据其实际基线形成归档发表集合。

## 1. 归档范围和作者记录

| 原对象 | 原记录的角色与状态 | 归档目的 |
|---|---|---|
| [CDF heat/Hermite/trace](../work/exploratory-81/cdf-heat-hermite-trace-direction.md) | CDF独立推导heat/Hermite改写，root后补trace方向；未接受工作笔记 | 保留实际future-K表达和下一步未付收缩 |
| [SLP theta局部PSD](../work/exploratory-81/slp-theta-fixed-mark-local-psd-check.md) | SLP手推工作笔记，含TH1–18两种标记测试；未接受 | 记录特定反例搜索路线未成功的原因 |
| [重构与搜索笔记](../work/exploratory-81/current-reconstruction-and-probe.md) | root的R1–R3手推及两次float搜索记录；未接受 | 将原current重构依据与数值证据边界放在一起 |
| [explore.py](../work/exploratory-81/explore.py) | 原局部矩阵诊断脚本 | 保存原实现与采样配方 |
| [diagnostic-result.json](../work/exploratory-81/diagnostic-result.json) | 原浮点输出，未获独立数值认证 | 保存误差指标和极值案例 |
| [global_field_probe.py](../work/exploratory-81/global_field_probe.py) | 原场比值诊断脚本，同目录import explore | 保持原依赖关系 |
| [global-field-result.json](../work/exploratory-81/global-field-result.json) | 原浮点输出，未获独立数值认证 | 保存被测范围及最大比值案例 |
| [单自旋Wick／真实HS对照](../work/exploratory-81/slp-single-spin-wick-divergence-good-hs.md) | root与SLP共同作者，SW1–5未接受工作例 | 区分实际辅助Wick级数发散与真实费用有界 |
| [pinning／Schur归约](../work/exploratory-81/slp-fixed-b-local-psd-pinning-schur-reduction.md) | SLP与root共同作者，PS1–9未接受归约 | 明确一般固定B局部PSD仍缺的协方差比较 |

所有对象归到本unit新子目录 `work/exploratory-81/`，两脚本仍同目录。
本整理者只读代码，没有执行、import或重跑它们；结果JSON不重写或修整。
这九件不是EB80的数学前提，也不因发表归档而升级为已接受结果。

## 2. 原current重构的手推内容与代码对应

root笔记采用未归一化自旋分区和 Z_U(J,h)，Z_∅=1。
以旧已接受协方差/current恒等式为起点，定义

\[
b_k(C)=F_kQ_k(C)\frac{Z_V(J,0)^2}{Z_{V\setminus C}(J,0)^2}.
\]

笔记从双自旋和中提取指定Laurent单项式，给包含根k的T上三角递推

\[
2Z_T(2J,0)(G_T(2J)w)_k
=\sum_{C:\,k\in C\subseteq T}b_k(C)Z_{T\setminus C}(2J,0).
\]

此主张识别完整顶点组件律，而非逐边整数current配置；J和2J的有限自旋和
包含正偶current等全部原通道，不是截断current次数或仅用奇偶支撑。
笔记明确保留全部源坐标、重复端点和F=0的raw处理，单点系数b_k({k})=4w_k
与单边vacuum-channel例子用来检查常数。该手推尚无新的完整非作者审查。

只读脚本对应核对表明：`solve`在每个零扩展子集上计算J与2J的Z/G，
整数掩码升序保证真子集已处理；仅遍历含k的真子集，`t^c`恰是T\C。
回收Q时使用原F_k和Z(J)²的比例，B取完整G减删组件补图的零扩展G。
代码沿此公式计算，不暗换成单current或Bernoulli边组件。
这只是静态实现对应检查，没有执行结果重现、舍入误差证明或独立数学接受。

全部数值源严格正。笔记以固定 q_i=w_i/(Gw)_i 将原未加率矩阵符号通过
正对角合同转为实际观察标记符号；场比值中的固定q与根因子抵消。
这说明所测的是原有限适配类中的实际固定标记，不声称这些源等于原临界
三维题的Gaussian空间源。

## 3. 两次float搜索实际保存了什么

| 诊断 | 实际保存的搜索范围 | 原输出报告 |
|---|---|---|
| 局部矩阵PSD必要条件 | seed33580；240个连通6顶点cycle-plus-chord模型；每模型6根、21个无序矩阵标记，共30240个矩阵 | 最小λ_min／trace比值1.7061818803248579e−6，未找到负特征值 |
| 全场固定标记比值 | seed33581；120个连通7顶点模型，各25场，共3000个model-field对；所有根和标记 | 排除初始标记≤1e−10后，最大比值0.9999905981216312，未找到大于1的样本 |

局部搜索的最大Q质量误差1.5543122344752192e−15，最小计算概率
−4.246818871636075e−17；每模型另取一个场直接算自旋协方差核对，
最大绝对误差1.2545520178264269e−14。场搜索对应质量误差
1.9984014443252818e−15、最小Q为−7.277563741058165e−17。
负浮点尾数按原样保留，没有裁成0。

只读实现还限定了这些文字的精确含义：

- 局部搜索在trial编号为3的倍数时选近vacuum源；n=6配合该编号规则，
  特别源点实际只在0与3间轮换。每个模型仍检查全部6个根，不是只查源根。
- 场搜索包含五个尺度的混号Gaussian场与两点反向场，其余坐标小扰动。
  代码注释中的“hubs”是随机选的两个顶点，不要求它们是图论上的hub。
- 场脚本的候选chord循环也可能重采样cycle的wrap边(0,n−1)；其耦合仍正，
  cycle连通性不失。精确分布以原脚本为准，不能描述成所有cycle边均不再改变。
- 局部脚本只在相对最小值<−1e−7时提前返回，场脚本在比值>1+1e−6时提前返回；
  两份实际结果都到达预定总模型数，保存的极值本身也没有显示符号违例。
- JSON保存的是全局误差指标及极值案例，不是全部模型／场样本的数据集。
  root随后实测补记Python3.12.14（d0cb31）与NumPy2.3.5（6dc6de），未重跑数学脚本。
  脚本与seed保存算法／采样recipe；这仍不能保证跨平台或跨环境逐位相等。

这些负面搜索不证明一般PSD或全场最大值，未覆盖被排除的小标记、未取样的图、
耦合、源、场或图尺寸。没有严格数值认证；任何未来表观反例仍须另作认证和独审。

## 4. 未接受的heat／trace与theta接口

CDF笔记的H1保留原future-K两时刻权，将原费用写为Brownian heat表示；
H2是保留密度后的正Hermite平方级数，系数为热平滑的加权导数，不能换成
初始裸删除张量。H3指出直接三角估计会付环境tr(A²)，但原分母也带背景，
故它不是原H/Ubar反例。H4–H5的trace递推把下一步问题明确到两个标记收缩，
并未支付整个层级或证明其heat展开可和。此处只忠实记录工作主张。

SLP笔记包含对称K₂,n上两种vacuum端点标记：hub根／middle-middle标记，
以及middle根／two-hub标记。各自手推局部矩阵严格正定，再在一个固定有限图上
以足够小的正源扰动得到完整正源和q=w/(Gw)的正率类。
这只排除特定对称图、特定标记、近vacuum源类作为局部Hessian反例的路线；
不覆盖任意源、非对称耦合、所有标记或全场最大值。n=2的C4属于旧已付图类，
n=3才是这里真正的theta测试，旧图类优先权不重计。
固定模型源扰动连续性不能当作统一观察时间窗的依据。

## 5. 单自旋对照与固定B的精确未付归约

单自旋工作例保留原w=q=1、P=2、T₀=4及唯一原Gram原子，给出
Ubar(t)=e⁻ᵗ⁄² E sech³(√tG)、H_d(t)=2e⁻ᵗ⁄² E sech⁷(√tG)，
因此所有t≥0有H_d≤2Ubar≤2。另一方面，笔记对该模型的实际初始删除导数
而非DTH上界常数，给D^(2r)≥(2r−1)!3⁻⁽ʳ⁻¹⁾。
初始导数构成的辅助Wick正交级数，每项L²范数平方在任意t>0都不趋零，
故其部分和不Cauchy；实际sech²(√tG)仍有正常收敛的L² Hermite展开。
这是一份未接受的明确对照例：辅助级数失败可与真实费用全时有界并存。
它不主张逐点处处发散、排除其它求和方式，或解决三维模型。

pinning笔记先按原w_aG_ak/F_k分解完整Q_k。对每个非零纯端点通道Q_ak，
设真正标记b_C=B_C(i,j)≥0、m=E b_C；m=0时标记矩阵raw零，m>0才作代数
标记倾斜μ_b。两个物理端点S={a,k}始终属于C，普通Schur补给该通道的等价条件

\[
E_{Q_{ak}}[b_CB_C]\succeq0
\quad\Longleftrightarrow\quad
E_{\mu_b}(G_{V\setminus C})_{TT}
\preceq G_{TT}-G_{TS}G_{SS}^{-1}G_{ST},\qquad T=V\setminus S.
\]

零场spin flip使一／二pin条件均值在线性自旋坐标中精确线性，因而右侧等于
E Cov(σ_T|σ_S)。**这一Loewner比较本身尚未证明。** 两侧各自半正定和
逐项domain单调性均不足以给所需次序。逐纯通道成立足以恢复原全源混合，
某纯通道失败却不必在任意固定全源中保留，不能反向偷换量词。

重复端点通道将未付Schur残差化为Cov_Qkk(B_C(i,j),(B_C)_TT)的固定矩阵切片；
大协方差Gram半正定不意味着这个重排切片半正定。对对角标记，旧RP8沿任意
实场方向二次微分，PS9仍留下**减去**E[(B_Cv)_i²]的项，不能丢掉后称平方和证明。
加回原率只是正对角合同，零率标签raw零，没有替换源或重新选择观察。

原R1–R3与PS1–9使用的旧对象可从
[BSR](../work/original-gram-bridge-score-reduction.md)、
[FC](../work/four-cycle-current-domination.md)和
[RP](../work/root-pair-posterior-budget.md)导航查看。
这里提供直接阅读路径，不重做巨大祖先核验，也不把这些旧结果的接受地位
转给本批尚未接受的推导。

## 6. 归档边界与真实发表基线

[归档来源](../input/batch81-source.json)记录九件身份、实际读取深度、同目录脚本
依赖与未接受状态；[0票采用](../work/review-batch-81.md)只核归档忠实性。
九原对象总计44082 B / 1178 LF，全部原字节保留。原笔记的历史相对链接不改写，
不假称它们自动适用于新目录；必要旧对象由上面的BSR/FC/RP导航定位。
三旧对象链接只作阅读导航，不在本批重做祖先证明或新增数学采用。

[第80批真实回执](../input/batch80-publication-receipt.json)确认
c982aeda6aa72022a1926f30820c791853afe80d，nonforce CAS于08:34:03 UTC完成，
14件456170 B固定raw于08:34:19 UTC全等。本批以其真实own树
865b432cc94d979c1d23748a218f54ab98c80643为基线，不预签81远端发表。

本批严格16文件=9原对象+80回执+report/source/采用+3导航，13新blob与3既有导航修改。
另有work/exploratory-81一个新目录；1236 blobs/19目录/1255项变为
1249 blobs/20目录/1269项，1233旧非导航文件与全部既有路径/type/mode继承。
两脚本的同目录import关系保留；本整理者没有执行或import数学脚本。
候选只从真实基线加显式16路径及该目录构造，其他workspace对象不进入本批。
其他unit与并发main由root在真实发表时保留，本地采用不代表已CAS或已固定raw。

下一数学步骤仍需要原标记current平方表示、受控trace／平滑系数或真正的
原加权相对费用估计。本checkpoint没有支付原正时间HS、非线性预算、
无限体积或三维非高斯共形全标度极限；原问题OPEN。
