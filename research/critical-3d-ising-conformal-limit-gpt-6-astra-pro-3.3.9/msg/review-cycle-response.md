# 第七批环核心与完整电流交叠：指定非作者全文审查

审查者：`complement_mass`。作者：`cycle_remainder`。
日期：2026-10-09 UTC。研究 unit：Ising 3.3.9。

**结论：PASS，限于 CY1–CY33 的确切有限 simple graph、非负同源、零场及其明确比较对象。**

纯异质环的 \(I\le5\delta\)、每个正耦合连通分量至多含一环时的
\(I\le9\delta\)、固定正连通核心加任意附树的
\(I\le2\gamma_\Gamma^{-1}\delta\) 均得到完整证明。
未发现需要修改数学结论、归一化或常数的错误。没有批准原三维格子
上的统一反向比较或正非高斯幅度，因为正文明确未证明这些结论。

## 1. 审查对象、角色与读取范围

全文读取的实际冻结对象为 [cycle-response.md](../work/cycle-response.md)：

| 项目 | 实际正文 |
| --- | --- |
| UTF-8 字节 | 33,494 |
| LF 行数 | 814 |
| SHA-256 | `ad059495c4a3fc3645194df0c05415ec49a0137959bdf660d68a3f30f24498ca` |
| Git blob | `5d06af4454db46bb8221e930a08a7d7127522035` |
| 数学标签 | CY1–CY33 |

任务消息最初列出 33,113 字节 / 808 LF；实际开始读取时已为上表版本。
立即向根报告差异，根随后确认作者最终冻结与此完全一致；增加部分为
\(\rho_\Gamma>0\) 的路径说明、\(\pi_*w\) 定义和 pinned 来源身份。
此次审查自开始即读取并覆盖这些内容，不把早期数字误当审查对象。

审查者未参与 CY 的研究推导或数学稿编写。根提供了需要重点检验的
结论与疑点；这些只是审查任务，并非证明。全文读后独立重建下面的
叶消去、区间活动权重、周期密度、转移矩阵、两切口和核心四点比较。
未修改作者正文；本文件是单独的非作者证据。

既有 [vacuum-remainder.md](../work/vacuum-remainder.md) 的原 Q、
VR4–VR10 三实验与 \(\mu,r\) 约定，以及有限森林 raw 边和与比较，
按本次接口所需读取；其 [原独审](review-vacuum-remainder.md) 的冻结、
结论及前三节也读取。旧森林主定理作为已经通过复核的输入，不把此次
接口核对记为另一份旧稿全文审查。DG 的原 law、删域恒等式与 Jensen
直接项已在本批 CM 研究中核读，此处再次按所需系数核对。

两个新的关键 peer 正文均在固定远端
`c70b75741b7c07cd559acbfcfb434bf24c40c240` 全文读取：

| 正文 | Git blob | 本次采用／核查边界 |
| --- | --- | --- |
| Defect `work/signed-energy-product.md` | `4b31d0e121b4678328a042b8ca4518afc62bb4b0` | 自含有限群证明及式 (16) 的非负耦合四阶核单调；在下面独立重建。不采用其式 (17) current phase 或无限 signed-state 祖先。 |
| 3.3.6 `work/batch12-linear-unicyclic-budget.md` | `0b4aa752c342d406f7fbbfcd3b9e545324a1389d` | UC15–16 两切口覆盖及其完整证明。其 observation、logistic、优化和旧森林能量前提不是 CY 的前提，也不算此次采用。 |

作者提及的 3.3.1 pinned-GHS 全文未另行读取；CY31 自身给出了所需完整
有限条件累积量推导，下面从 GHS 与精确条件矩重建。没有以作者的
阅读记录代替审查者亲自读取。

## 2. 相同原源与 raw 归一化

各处保持
\[
\pi_w(a,b)=w_aw_bG(a,b)/V,
\qquad (\partial n_1,\partial n_3)=(a\triangle b,\varnothing),
\]
以及两个独立原 Q 分量，各有独立无源电流。重复标记仍是物理标记。
\(D=-\kappa_4(M)/2\)、\(\delta=D/V^2\)、
\(\mathscr H=V^2I\)、\(\mathscr R=\mathscr H-D\) 的系数始终一致。

特别是森林输入为 \(\mathscr R\le D\)、\(\mathscr H\le2D\)，
而不是对不同归一化后的两个模型直接比较 \(I\) 或 \(\delta\)。
无源分量以 \(V=D=\mathscr H=0\) 的 raw 约定处理，没有除零。

DG 恒等式的被积函数在 \([0,1]\)：
\[
\delta=E_Q(1-V_{H\setminus K}(w)/V).
\]
故 \(K=V(H)\) 这一**完整顶点集**事件的概率确实至多 \(\delta\)。
这不要求所有物理边都被电流占据。另由直接项和带源 Jensen 得
\(\delta\ge V/W^2\)，与纯环后面使用的系数相符。

旧 \(\mu\) 的质量为 \(1-\delta\)，并非一；只有需要时且
\(\delta<1\) 才能归一化。CY2 只使用已经证明的
\(0\le R^{\rm sh}\le R\)，没有再除以 \(1-\delta\)。
\(\delta=1\) 时该测度为零、交叠概率为一，全部新结论仍有正确解释。

## 3. 叶消去的三个等式

取叶 \(u\)、父点 \(v\)、\(t=\tanh J\)、叶权 \(\alpha\)，
余图源为 \(w\)，并记 \(B=E_R(M_w\sigma_v)\)。桥的精确零场密度
为 \(1+t\sigma_u\sigma_v\)。因此
\[
V_H=V_R(w)+2t\alpha B+\alpha^2,
\qquad \widetilde w=w+t\alpha\delta_v,
\quad \widetilde V=V_H-(1-t^2)\alpha^2.
\]

CY7 的投影 subprobability 可以从三个原标记扇区完整重建：

* 两标记都在 R：两桥电流均为偶数，去桥后正是 R 的原源与无源电流；
  叶不能把两个不同的 R 分量连接起来。
* 一标记是 u，另一标记是 b∈R：有源桥电流为奇数，必连到 v；相关权
  \(G_H(u,b)=tG_R(v,b)\) 给两种次序的 \(t\alpha w_b\)。
* 两标记同为 u：R 上是两条独立无源电流。两个桥计数同时为零的
  概率是 \(\operatorname{sech}^2J=1-t^2\)；否则投影是 v 的完整
  双无源分量，留下正好 \(t^2\alpha^2\) 的有效 diagonal 源权。

这给出了 R 上的同一 \(Q_{R,\widetilde w}\) 与权重
\(\widetilde V/V_H\)，以及空投影质量
\(s=\alpha^2(1-t^2)/V_H\)。桥计数与余图电流在固定桥奇偶后独立，
并非假设带源电流 FKG。

对两个独立拷贝，R 内交叠的概率为
\((\widetilde V/V_H)^2I_{R,\widetilde w}\)。若两个非空投影都含叶 u，
则两者也都含 v，已经在 R 内计数。仅余“至少一份是叶单点”事件，
其概率为 \(2sp-s^2\)，其中
\(p=(\alpha+tB)^2/V_H\)。乘 \(V_H^2\) 后得到
\[
\mathscr H_H-\mathscr H_R(\widetilde w)
=(1-t^2)[(1+t^2)\alpha^4+4t\alpha^3B+2t^2\alpha^2B^2].
\]
CY8 的三个系数均正确。

另从四阶矩直接展开，独立得到
\[
D_H=D_R(w)+4t\alpha\mathcal K_R(M,M,M,\sigma_v)
+6t^2\alpha^2B^2+4t\alpha^3B+\alpha^4.
\]
有效余图源的展开中，相应三、四次项为
\(4t^3\alpha^3B+t^4\alpha^4\)，二次项相同。
故 CY9 与 CY10 分别为
\[
D_H-D_R(\widetilde w)
=(1-t^2)[(1+t^2)\alpha^4+4t\alpha^3B],
\]
\[
\mathscr R_H-\mathscr R_R(\widetilde w)
=2t^2(1-t^2)\alpha^2B^2.
\]
这里 \(\mathcal K(M,M,\sigma_v,\sigma_v)=B^2\) 指的是均值
\(E(M\sigma_v)\) 的平方，正文随后的多项式采用了这个正确解释。

这些是任意余图上的桥恒等式，不要求余图为森林。\(t=0\) 的孤立叶
给两项 raw 量各增 \(\alpha^4\)；\(\alpha=0\) 的无源叶只可能沿
父点延长分量，无法创造新的交叠事件，故 raw 量不变。所有零源、
重复标记扇区均已支付。

CY12 的逐叶迭代也成立。叶更新保持每一个尚存点的源响应，故消去
某条附树桥时出现的外侧有效权正是原 \(A_e\)，内侧响应正是实际
删去整个外子树后的 \(B_e\)。这保证表达式与消叶顺序无关。
CY13 中每段桥的传递因子合计恰好覆盖其余段，
\(t_j^2A_j^2B_j^2=q^2A_e^2B_e^2\)，故旧 subdivision 公式可用于
附树桥；没有将它用于任意环边。

## 4. 纯环：活动权重、周期求和与完整顶点例外

此节明确限定 simple cycle、长度 \(m\ge3\)、\(0<t_e<1\)。
其电流零源配分为
\[
Z_C=(1+P)\prod_e\cosh J_e,
\qquad P=\prod_e t_e.
\]
采用 spin partition 除以 \(2^{|V|}\) 的 current 约定，没有遗漏
顶点计数常数。

每个真连通顶点子集的诱导图是一条长度小于 m 的路径。在指定一周期
内选其左端点，lift 唯一。真子集和其补集各为路径，两条 cut 边不同。
完整分量的两份跨边计数都为零，因而
\[
V_CQ_C(K=\pi A)=\frac1{(1+P)^2}
\frac{c_w(A)}{Z_A^2}\prod_{e\in\partial A}(1-t_e^2).
\]
CY16 的循环因子平方及两个 boundary 因子均正确。

内部活动权重 CY18 也可直接重建：有序标记 x,y 之间的路径在第一条
电流中为奇数，所以必被占据并贡献 \(\prod_{[x,y]}t_e\)；其余
内部边的两电流均偶数，至少一份非零的概率为 \(t_e^2\)。
对角标记给空有源路径，全部边用偶数占据概率。因此没有丢失 diagonal
或无内部源权扇区。所得活动权重由
\(\|w\|_\infty^2L^2P^{\lfloor(L-1)/m\rfloor}\) 控制。

**完整顶点集不能代入这个 proper-interval 公式。** 环中恰缺一条边时
分量仍可能含全部顶点，covering line 中表面的两个边界会对应同一物理
边。作者将此整个事件独立以 \(Q(K=V(C))\le\delta_C\) 处理，避免了
重复支付闭边因子。两个独立拷贝的异常事件联合至多 \(2\delta_C\)。

对固定两个区间长度，相交的相对位置不超过 \(L_A+L_B-1\)。与上述
指数尾结合，CY20 双区间和绝对收敛。对于 n 周期自由路径，受外端点
影响的活动权重至多改变一个固定的边界因子；被影响的区间必须触及
端点或长度足以跨过端点。按区间长度、相对位置和距端点距离求和，
只有固定周期参数下的 \(O(1)\) 余量。因此
\[
\mathscr H_{T_n}/n\longrightarrow\mathfrak h.
\]
一个周期内有 m 个首区间左端点，n 周期中有 n 份；这里除的是周期数
n，不是顶点数 nm，没有漏乘 m。

若两个 proper 环子集相交，至少一个 B 的周期平移与 A 的 lift 相交。
用这些平移事件的和上界交叠指示，然后把两区间长度扩大到全部有限
长度，得到 \(\mathfrak h/(1+P)^4\) 的 raw 上界。每份独立 Q 给一个
\((1+P)^{-2}\)，所以四次幂正确；有序标记已在 c 中，不再添二。
这个过程不是原环 Q 与周期路径 Q 的概率 pushforward 比较。

应用旧有限森林 \(\mathscr H_{T_n}\le2D_{T_n}\) 后得到
\[
I_C\le2\delta_C+
\frac{2d}{(1+P)^4V_C^2},
\qquad d=\lim_nD_{T_n}/n.
\]
全过程只对有限 raw 正和取极限，未构造无限周期源的归一化标记律。

## 5. 转移矩阵与纯环常数 5

矩阵 \(T_i(h)_{s,t}=e^{J_i st+hw_i s}\) 的行场分配在环 trace 中
恰好给每个源一次。\(\det T_i=2\sinh(2J_i)>0\) 且与 h 无关。
一周期乘积在实场有严格正项，因此两个本征值正且不相等；零场比为
P。有限谱隙给零附近的解析分支，spin flip 使其为偶函数。

常行列式意味着 \(\lambda_-(h)=\lambda_-(0)e^{-y(h)}\)，其中
\(y=\log[\lambda_+(h)/\lambda_+(0)]\)。所以 exact cycle MGF 是
\[
\log L_C(h)=y(h)+\log(1+Pe^{-2y(h)})-\log(1+P).
\]
有限开路径的两个边界向量有非零解析 Perron 系数；本征值比在一个
足够小的复邻域内仍严格小于一。除去一个解析 \(O(1)\) 边界项后，
\(\log L_{T_n}/n\to y\) 局部解析。故二、四阶导数极限被支付。
这些解析邻域及边界常数允许依赖当前固定环，最终普适比较常数无需
它们对全部环统一。

置 \(a=(1-P)/(1+P)\)、\(b=4P/(1+P)^2\)，独立四次展开得到
\[
V_C=av,
\qquad D_C=ad-\frac32bv^2.
\]
负修正项必不可少。将其代回上一节，正修正项是
\(12P/[(1+P)^3(1-P)^3]\)，还不能直接视为 \(\delta\) 的倍数。

环两点函数 \((A+B)/(1+P)\)、\(AB=P\) 给每个 formal pair 的下界
\(\rho(P)=2\sqrt P/(1+P)\)，包括 diagonal 的 1。
结合 \(\delta_C\ge V_C/W^2\) 得 \(\delta_C\ge\rho(P)\)。
于是修正项可支付为
\[
I_C\le
\left[2+\frac2{(1+P)^3(1-P)}
+\frac{6\sqrt P}{(1+P)^2(1-P)^3}\right]\delta_C.
\]
对 \(P\le1/64\)，中项至多 2，末项至多
\((3/4)(64/63)^3<1\)，所以常数小于 5。
对 \(P\ge1/64\)，\(\delta_C\ge16/65\)，直接用 \(I_C\le1\)
给常数 \(65/16<5\)。这覆盖全部有限异质正环，不需长度或源位置
控制。存在零环边时本来就是森林，不用将退化参数塞进此转移证明。

## 6. 新 M4 来源的独立有限重建

CY29 需要的是未归一化 \(D_{T_j}(w)\le D_H(w)\)。本次亲自读取
Defect 的完整自含证明，并按下列步骤重新构造其有限正耦合结论。

在每个点上取 \(a,b\in\mathbb Z/8\mathbb Z\)，限制二者同奇偶，
共 32 对。映到
\(\theta=\pi(a+b)/4\)、\(\phi=\pi(a-b)/4\) 的两份 Z4 角后，每个
目标对恰有两个原像：解 a 模 4 后有两个模 8 选择，b 随之确定。
因此该映射确实产生两份独立均匀 clock 配置。

对任意整数 charge 的 real character，sum 与 difference 分别成为
\(2\cos A\cos B\) 与 \(-2\sin A\sin B\)。给定共同奇偶类，任意
这些因子的乘积积分变成一个平方乘 \((-1)^r\)，r 为 minus 因子数。
r 偶数给非负；r 奇数时反演 a↦−a 保持奇偶类并反转内部函数符号，
每个平方前的和已为零。这证明了包括重复 charge 与重复因子的正性。

在混合两模型密度中，把指数写成
\[
\sum_e(J_e+J'_e)[g_e(\theta)+g_e(\phi)]
+\sum_e(J_e-J'_e)[g_e(\theta)-g_e(\phi)]
\]
（各模型的 clock 相互作用为 \(2J_eg_e\)）。当
\(0\le J'_e\le J_e\) 时所有系数非负。对 leading target sum 或
difference 展开，所有积分非负，且保留完整混合正配分母。
于是 real character 的正模型期望随耦合增加，并且非负。
零耦合直接允许，无需未控制的极限。

两 Ising replicas 的变量
\(z=e^{-i\pi/4}(\sigma+i\tau)/\sqrt2\) 是 Z4 clock 的精确双射。
四个 z 的实部期望，按两 replicas 的偶数项展开为
\[
\frac12\left[
G_{12}G_{34}+G_{13}G_{24}+G_{14}G_{23}-G_{1234}\right]
=-U_4/2.
\]
每个 crossing product 在六个二 replica 项中恰好出现两次；四点同位
时该 character 恒为一，恰好给 \(-\kappa_4(\sigma)/2=1\)。
所以 formal repetitions 也在同一有限代数内。

这支付了 CY5，包括把切口耦合设为零的情形。它是正耦合下的四阶核
单调，不是任意带源电流连通事件的 FKG 或归一化 overlap 单调。
审查没有采用 signed-state uniqueness、current phase 公式、源中另引的
一般高阶单调结论或外部 Ginibre 原文作为隐藏前提。

## 7. 附树的两切口覆盖与常数 9

以 \(-\log t_e\) 作为环边长。若有边长至少总长一半，可重复选该边；
否则选两个避开顶点的对径点，其所在边不同。任意包含两条完整选边的
弧，补弧只能落在两边之间的一段空隙内，长度至多总长一半。因此
被两切口共同命中的弧，其乘积不大于另一弧乘积。

这逐情形给
\[
G_H(x,y)\le[G_{T_1}(x,y)+G_{T_2}(x,y)]/(1+P).
\]
切口分属两弧时右分子恰为 A+B；同属一弧时右分子为较大弧乘积的
两倍。重复选边和 diagonal 均被包含。不同附树根之间有相同路径
因子；同根附树的整个边际不受切环影响，使用 \(2/(1+P)\ge1\)。
这与亲自全文读取的 336 UC15 证明一致，归因准确。

对附树桥 e，必须在实际删去其完整外子树的 remainder 上应用覆盖，
才能得到 \(B_e^H\le(B_e^{T_1}+B_e^{T_2})/(1+P)\)。正文正确这样做，
没有对完整 F 覆盖后减 \(t_eA_e\) 而遗留额外正项。

平方后有
\[
\sum_{e\notin C}r_e^H
\le\frac2{(1+P)^2}
\sum_{j=1}^2\sum_{e\notin C}r_e^{T_j}
\le\frac2{(1+P)^2}(D_{T_1}+D_{T_2})
\le\frac4{(1+P)^2}D_H.
\]
中间只扩大非负森林边和，最后一步用本次已核 CY5、同一原源以及
raw D。叶消去还给 \(D_C(a)\le D_H(w)\)，纯环余项至多
\(4D_C(a)\)。两者相加正好是
\[
\mathscr R_H\le[4+4/(1+P)^2]D_H,
\qquad I_H\le[5+4/(1+P)^2]\delta_H\le9\delta_H.
\]

断连图的 \(D_j\) 相加；原 Q 选中正耦合连通分量 j 的概率为
\(V_j/V\)，两份独立 Q 只可能在同一分量相交。因此
\(\mathscr H_H=\sum_j\mathscr H_j\)，没有连通分量数损失。
零源分量不参与除法，孤立点和所有零边已由此前 raw 约定覆盖。

## 8. 固定多环核心：pinned GHS 与四腿归约

正连通有限核心的所有两点相关都严格为正：保留任一正路径后用 GKS
给严格正路径乘积下界。故 \(\rho_\Gamma>0\)。固定一个 formal 点 x
并条件 \(\sigma_x=+1\)，其余自旋只获得非负相邻外场。
零场翻转对称性给精确条件矩：奇数条件矩等于原矩插入 \(\sigma_x\)，
偶数条件矩等于原偶数矩。因此
\[
\kappa_{3,x}^+(\sigma_a,\sigma_b,\sigma_c)
=U_4(x,a,b,c)+2G_{xa}G_{xb}G_{xc}\le0.
\]
不同剩余点使用 GHS；重复点使用
\(\kappa_3(\sigma_a,\sigma_a,\sigma_b)
=-2E\sigma_a\operatorname{Cov}(\sigma_a,\sigma_b)\le0\)；
若某点本身被 pin，第三累积量为零，等式仍成立。因而
\(\gamma_\Gamma\ge\rho_\Gamma^3\)。取达到最小相关的 x,y，以
quartet \((x,x,y,y)\) 得 \(\gamma_\Gamma\le\rho_\Gamma^2\)。
CY31 包含全部重复标记而非只取四个不同核心点。

把全部核心顶点识别成一个根后，附树仍组成一棵真树。核心环被删除
是一个有限比较图定义，没有引入无限耦合 current measure。
相同附树内的两点函数不变；不同核心根之间只有一个核心相关因子，
所以两点比较分别为 1 与 \(\rho_\Gamma\)。

对四点下界 CY32，桥 density 的独立重建给：

* 4+0：未使用一侧自由积分消去，四阶核完全不变。
* 3+1：另一侧两点响应与桥 t 因子同时从四点矩及三项 pair product
  中提出，留下原侧的四阶核。
* 2+2：四点矩与同侧 pair product 消去，两项 crossing product 相等，
  得 \(t^2G_L(a,u)G_L(b,u)G_R(c,v)G_R(d,v)\)。

若某个外子树含至少两个 formal positions，以上三情形直接给所需比较：
外树中的因子不变，内侧最多两个相关因子各损失 \(\rho_\Gamma\)，
总损失至多 \(\rho_\Gamma^2\)，仍不少于 \(\gamma_\Gamma\)。
此处的内侧 remainder 仍含同一正连通核心。

若所有外子树至多有一个 formal position，就用 1+3 沿各独有外树路径
逐一搬到核心根。两条源腿若共享一个外向边，其外子树会含至少两个
formal positions，与假设矛盾。因此提出的路径因子在两模型中完全
相同，最后剩余的核心核至少为 \(\gamma_\Gamma\)，识别树根的
四次重复核则等于一。零路径因子只产生两边零项，不引入除法。

对原非负源四次求和，得到
\(D_T(\pi_*w)\le\gamma_\Gamma^{-1}D_H(w)\)。这里合并根上的权重
确实是 \((\pi_*w)_y=\sum_{\pi x=y}w_x\)，不是换用一个新的任意探针。

最后的 raw overlap 上界也独立核对成立。叶消去过程中 \(A_e\) 相同，
真实 remainder 中 \(B_e^H\le B_e^T\)，CY8 增量在非负 B 上单调。
核心末项满足
\(\mathscr H_\Gamma(a)\le V_\Gamma(a)^2\le(\sum a_z)^4\)，
最后一项正是合并单根的 raw overlap。故
\[
\mathscr H_H\le\mathscr H_T\le2D_T
\le2\gamma_\Gamma^{-1}D_H.
\]
除以原 \(V_H^2\) 给 CY33。源有效化、根识别后的 source law 均已显式
保留，未将其归一化方差替换到原 H 的结论中。

## 9. 通过范围与剩余问题

本次没有运行模拟、旧 checker 或数学扫描。校核方式是一般参数下的
有限桥代数、活动因子计数、绝对求和、二阶转移矩阵谱分析，以及
精确有限群正性。没有用有限小图数值通过替代上述证明。

通过范围严格遵守正文的 simple graph 限定：纯环长度至少三，不把
平行边组成的二环或含自环 multigraph 隐含加入。核心识别中出现的
loops 被显式去掉，所得比较树仍满足所用森林定理。若将来需要原
multigraph 扩展，必须说明电流聚合与完整分量 law，当前无需该扩展。

CY1 的常数统一于每个分量至多一环的类；CY33 则仅统一于固定正连通
核心的任意附树，允许核心自己多环，但 \(\rho_\Gamma\) 与
\(\gamma_\Gamma\) 均可能随核心增长退化。它没有给三维临界立方盒的
尺度一致常数。两切口、proper interval lift 和单一 \(1+P\) 因子的
作用边界在正文中明确，没有把周期一维辅助极限换成原三维标度极限。

因此准予采用：CY7–CY13 的任意核心桥投影与 raw 身份、CY27 的纯环
比较、CY30 的异质单环附树比较、CY31–CY33 的固定多环核心结果，及
CY2 对原 \(\mu\) 交互余项的相应有限类控制。
原三维正四阶幅度、规范化 Lee–Yang 零点控制、固定纯幂、全实网格场
与 Schwartz 混合矩、完整 OS 与 clustering、分离点光滑性和 Möbius
共形协变继续开放。
