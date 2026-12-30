# 批次 45：真实 vacuum 的局部翻转、仿射纤维概率与修复零成本的准确秩

Unit **Ising 3.3.8**；2026-10-12 UTC。
数学作者 `/root/global_route`；root 提供已披露的范围请求，未提供本稿数学证明。
完整非作者审查 `/root/matching_audit`；报告、来源账和发布整合 `/root/publication_reconcile`。
**QF1–QF12 及全部未编号证明和校准完整 PASS，必修 0；作者已实际接受。**
原始完整问题仍 **OPEN**。

## 1. 本批结果与尚未支付的成本幅度

[QF 主稿](../work/true-vacuum-parity-rank-batch-45.md)对完整立方格的
实际 vacuum 限制法证明每次单位 plaquette 翻转的统一概率比界。
结合 LP43 的单 plaquette 支撑生成定理，得到任何非空线性奇偶纤维的双边概率界。
这些界在真实依赖分布下成立，不用独立 Bernoulli 比特替换原标签法。

对每个 fresh 删图 FK 配置，准确奇偶秩等于恢复 K 时合并的簇数，
减去保留图确定性断开已经强制的合并数。
源在全部可能标记顶点严格为正时，修复成本为零恰等价于原下配置已经全偶，
从而零成本概率受到该准确秩的双边指数控制。
这里控制严格正／零事件，尚未给出正的归一化宏观成本幅度或原历史的秩增长。

[完整题面](../input/problem.md)中的固定常数与固定纯幂归一化、
全实网格唯一非高斯场、全部 Schwartz 混合矩、OS／聚类、分离点光滑核和
完整有限像 Möbius／SCT 协变仍未解决。本批不以严格正概率替代这些要求。

## 2. 原 vacuum 法与单位 plaquette 支撑

E 是 \(\mathbb Z^3\) 全部最近邻边，K 有限，\(H=E\setminus K\) 保留全部顶点。
使用原临界自由态，\(t=\tanh\beta_c\in(0,1)\)。
对有限偶集 A，\(I_A\) 表示每个 lower FK 簇含偶数个 A 点，\(g_A=\phi_H I_A\)。
GR 的准确法保持

\[
 D_K=\sum_{B\subset K}t^{|B|}I_{\partial B},\qquad
 Z_K=\phi_HD_K\ge1,\qquad
 q_K(B)=\frac{t^{|B|}g_{\partial B}}{Z_K}.
\]

标签与 fresh \(\phi_H\) 在固定 K 下独立。
不是 source-conditioned vacuum，不删除 g 因子，不条件化到有利事件。
对触 K 的单位坐标 plaquette Q，记 \(s_Q=(\partial_2Q)\cap K\)。
LP43 完整证明的局部支撑定理给

\[
 \mathcal S_K:=\operatorname{supp}q_K
 =\operatorname{span}_{\mathbb F_2}\{s_Q\}
 =\{B\subset K:\partial B\text{ 在 }H\text{ 中有有限修复}\}.
\]

\(\mathcal S_K\) 是有限线性空间，每个元素的实际 q 严格为正；
空 K 给一元素、零维空间。这里需要由**单位 plaquette**生成，
单有某个任意长环生成集不足以支付下一节统一常数。

## 3. 全真空 involution 与真正条件比特概率

在含 K 与 Q 全四边的有限自由盒，对完整 vacuum 偶边集 \(\eta\) 作
\(\eta\mapsto\eta\triangle\partial_2Q\)。
该 involution 在两个完整标签事件之间双射，保留偶边界并把限制 B 变成 \(B\triangle s_Q\)。
HT 权重之比恰为

\[
 t^{|\eta\triangle\partial_2Q|-|\eta|}
 =t^{4-2|\eta\cap\partial_2Q|}\in[t^4,t^{-4}].
\]

对整个事件求和并保持原 partition denominator，得到

\[
 t^4q_K(B)\le q_K(B\triangle s_Q)\le t^{-4}q_K(B).
\]

固定有限 K 的自由盒极限沿用 GR 的有限标记分区稳定性、\(g_{A,n}\to g_A\)
以及有限 Z 和 \(Z\ge1\)，逐项通过到原临界法。
不假设边独立、plaquette 独立或不重叠；不可行标签的两边都为零，
Q 不触 K 时 \(s_Q=0\)，界仍成立。

从这些单 plaquette 向量中选一组基 \(s_1,\ldots,s_d\)，
\(B(c)=\sum_i c_i s_i\)。令

\[
 \alpha=\frac{t^4}{1+t^4}\in(0,1/2).
\]

对任意其他坐标完整赋值，有

\[
 \alpha\le q(c_i=b\mid c_j,\ j\ne i)\le1-\alpha,
 \qquad b\in\{0,1\}.
\]

所有坐标向量均正概率，条件法定义良好。
对未指定坐标作条件平均，同样的界适用于只给定任意部分其他坐标。
这些基坐标可能依赖且并非 K 边比特的局部函数；结论保留这种依赖。

## 4. 非空仿射纤维的精确秩指数

设 \(L:\mathcal S_K\to\mathbb F_2^m\) 为任意线性映射，秩为 r。
对 \(a\in\operatorname{im}L\)，有

\[
 \boxed{\alpha^r\le q_K\{B:L(B)=a\}\le(1-\alpha)^r.}
\]

证明在基坐标中选 r 个其像组成 \(\operatorname{im}L\) 基的 pivot 坐标。
固定其余 \(d-r\) 位以后，恰有一个 pivot 赋值实现目标 a。
按任意固定次序展开该赋值的条件概率，每一步只条件于其他已指定比特，
所以上节的部分条件界相乘给 r 次幂，再平均未选坐标。
没有在已经条件于整个终局纤维的法下套用单比特估计。

空纤维 a 不在像中时概率为零，不主张正下界；r=0 的唯一非空纤维概率一。
非零线性泛函的两个值均在 \([\alpha,1-\alpha]\) 内；
单个可行标签对应恒等映射，所以只有 \(\alpha^d\le q_K(B)\le(1-\alpha)^d\)，
仍可能随维数指数小。

## 5. fresh FK 商图与必须扣除的确定性断开

令 \(c_H\) 是确定图 H 的分支数，\(1\le c_H\le|K|+1\)。
固定下配置 \(\omega\)，用所有接触 V(K) 的不同完整 lower FK 簇作商图顶点，
K 边连接其两端所属簇，允许 loops 和重边。
顶点数为 \(n_K\)、商图分支数为 \(k_K\)；空 K 时二者零。
不接触 V(K) 的簇没有可能标记，不列入这个有限商图。

其 \(\mathbb F_2\) incidence 映射 \(A_\omega\) 记录 \(\partial B\) 在每个 lower 簇的奇偶。
确定 H 分支商图的 incidence 映射为 \(A_H\)。
恢复 K 使全图连接，故 \(\operatorname{rank}A_H=c_H-1\)，而可行支撑正是
\(\mathcal S_K=\ker A_H\)，特别有 \(d=|K|-(c_H-1)\)。

将每个 lower 簇送往它所属的确定 H 分支，得映射 \(C_\omega\)，
满足 \(A_H=C_\omega A_\omega\)。于是

\[
 A_\omega(\ker A_H)=\operatorname{im}A_\omega\cap\ker C_\omega.
\]

在 \(\operatorname{im}A_\omega\) 上应用秩零度定理，
再用有限商图 incidence 秩 \(n_K-k_K\)，得到准确非负秩

\[
 \boxed{r_K(\omega)=\operatorname{rank}(A_\omega|_{\mathcal S_K})
 =n_K-k_K-(c_H-1).}
\]

其中 \(n_K-k_K\) 是打开全部 K 引起的有限簇合并数。
只有 H 连通时才直接等于真实可行标签的奇偶秩；
\(c_H-1\) 扣除可行标签已经自动尊重的确定性断开。
这完全是有限线性代数，不需要无限图总簇数有限，也允许所列簇无限。

## 6. 六边 star 的正概率校准与零纤维

取 K 为原点 u 的六条 incident 边，H 有 \(\{u\}\) 和其补集两个确定分支。
正文显式给出避开 u、连接全部六个邻点的十边树：
四条 \(e_1,e_1+s,s\) 两边路，\(s\in\{\pm e_2,\pm e_3\}\)，
再加 \(e_2,e_2-e_1,-e_1\)。
它也允许替换任何经过 u 的路径段，证明补集连通。
此有限树全开的原 fresh-FK 概率至少 \(t^{10}>0\)。
在该事件上 \(n_K=2,k_K=1,c_H=2\)，恢复 K 合并一次但正确秩为零。
每个可行 B 在孤立 u 与共同邻点簇均为偶，标签全偶概率恰为一。
漏掉修正项会错误给上界 \(1-\alpha<1\)，所以该项不能省略。

对任意固定 \(\omega\)，全偶事件是 \(A_\omega|_{\mathcal S_K}\) 的非空零纤维，故

\[
 \alpha^{r_K(\omega)}
 \le\sum_Bq_K(B)I_{\partial B}(\omega)
 \le(1-\alpha)^{r_K(\omega)}.
\]

这个点态式不要求任何 \(\omega\) 分布。
随后可抽真正 fresh \(\phi_H\)，q 仍独立；没有把 q 变成给定 \(\omega\) 的后验。

## 7. 零成本等价条件与未移除的最小源权

记 GR 全局修复成本为 \(\mathfrak g_A^H\)。
对任何非负可和源以及可行标签，\(I_A=1\) 都给一个已经打开的有限奇偶修复，
所以额外成本为零。
反方向额外假定 \(w_x>0\) 对所有 \(x\in V(K)\)。
若 \(I_{\partial B}=0\)，有至少两个、且总数偶数的 odd lower 簇；
每个含一个正源标记点，完整源质量均正。
任意修复必须将这些奇簇分成偶数组合并，至少合并一对。
在有限多正簇质量乘积中取正 minimum，得到对所有修复共同有效的正增量下界。
因此即使无穷图的 infimum 未达到，也有

\[
 \mathfrak g_{\partial B}^H=0\quad\Longleftrightarrow\quad I_{\partial B}=1
 \quad\text{对实际可行标签}.
\]

于是源满足上述有限点正性条件时，

\[
 \alpha^{r_K(\omega)}\le
 P_{B\sim q_K}\{\mathfrak g_{\partial B}^H(\omega;w)=0\}
 \le(1-\alpha)^{r_K(\omega)}.
\]

非空 K 令 \(m_K(w)=\min_{x\in V(K)}w_x>0\)，同一论证只直接给

\[
 \sum_Bq_K(B)\mathfrak g_{\partial B}^H(\omega;w)
 \ge2m_K(w)^2[1-(1-\alpha)^{r_K(\omega)}].
\]

\(m_K(w)^2\) 没有被移除，也未在移动尺度或随机历史上有正一致下界。
即便秩大而零成本概率很小，也不能据此宣称宏观阶一均值。

若源在可能标记处有零，反向等价及双边零成本界不自动成立。
只在一个顶点放源时，簇平方对任何加边均不变。
取 K 为一条 u–v 边，关闭 u 的其余五条保留 incident 边，
这是正概率有限事件；H 仍确定连通，商图给 \(r_K=1\)，所有标签成本却零。
它是固定 K 的源范围校准，不能称作单点源的原历史实验，后者只有对角空历史。
far masks 可能在标记处为零，故不能直接继承该双边概率式。

## 8. 原 Gaussian 与连接的全查询历史

对所有实 \(N>0\)，保持正文原 Gaussian 及其真正方差归一化
\(w_N(x)=e^{-|x|^2/N^2}/a_N\)、\(V_E(w_N)=1\)。
它在全部格点严格为正且可和，无须调用任何大 N 估计。
原首对历史法、独立原 vacuum 与 fresh 删图 FK 保持

\[
 \nu_{w_N}(x,y,h)=w_N(x)w_N(y)G_E(x,y)\pi_{x\to y}(h),\quad
 B\sim q_{K_h},\quad\omega_h\sim\phi_{E\setminus K_h}.
\]

采用 proper critical completion，保留全部零查询和真正对角空历史。
每个非空原历史的 odd trail 连接，而所有其余查询边都附接于被访问 trail 点，
所以 K_h 作为端点上的有限图连接。其 fresh 簇商图也连接，给

\[
 k_{K_h}(\omega_h)=1,\qquad
 r_{K_h}(\omega_h)=n_{K_h}(\omega_h)-c(E\setminus K_h)
 \quad\text{对非空原历史}.
\]

对角空历史另取秩零，不把该简式套在空商图上。
秩是有限 V(K_h) 连接分区的可测函数，历史族可数；
两侧概率均在0与1之间，不需查询数矩或最小源权的期望就可取原平均：

\[
 E_{\nu_{w_N}}E_{\phi_{E\setminus K_h}}\alpha^{r_{K_h}}
 \le P_{\nu_{w_N},q_{K_h},\phi_{E\setminus K_h}}
       \{\mathfrak g_{\partial B}^{E\setminus K_h}(\omega_h;w_N)=0\}
 \le E_{\nu_{w_N}}E_{\phi_{E\setminus K_h}}(1-\alpha)^{r_{K_h}}.
\]

空历史原样贡献一。该式没有证明原秩增长或任何物理尺度极限。
GR 的孤立有限长环缺少完整环境的单位 plaquettes，
其很小的真空标签概率不反驳这里的统一常数，也不能拿其分母替换全格 q。

## 9. 形成、准确来源与实际完整收审

作者形成全真空单 plaquette 翻转、基条件概率、纤维证明、秩分解、
两个正概率校准、源正性条件与非空历史连接性。
root 要求用 actual fresh 商图定义秩，并区分正事件与宏观均值，
未提供本稿证明，不能计为非作者审查。
scratch433 的最终自读不替代正式main470；二者由
[formation](../msg/formation-true-vacuum-parity-rank-batch-45.md)分别记录。
正式main470单段全读及身份钟20:38:18 UTC，旧formation168单段全读、
两份身份／6链接最终钟20:40:01 UTC。

LP43 主稿及其完整review380、GR42主稿及完整review476是准确直接来源。
作者为 LP 数学作者、GR共同作者，先前全文及真实收审已明确记录；
LP review1–200、201–380于20:31:51 UTC接受，GR review1–240、241–476于20:13:27 UTC接受。
SP3 采用固定63a39a234d604e289221b6c7de66893e6e23f8b2、
blob eb56daf5ed8006712e83bbf71421c4c724e27535：作者此前真读1–280，
LP时单独重读已存不可变响应1–140，本批复用该范围，未声称新整份SP/HC阅读。

[本批完整非作者复核](../msg/review-true-vacuum-parity-rank-batch-45.md)
由 matching_audit 独立完成，覆盖 QF1–QF12 与所有未编号论证，必修0。
审查者实际完整读main1–240、241–470和旧formation168，
目标／四个旧源身份检查钟20:43:06 UTC；最终review370单段全读核验钟20:45:51 UTC。
其本人既有 LP／GR 全文复核及 SP 已读范围逐人保留，
没有把 heat-bath 只读重复导航、VB 或后续动力学候选变成本稿前件。

global_route 随后完整读review1–190、191–370并检查三份未变身份，
20:46:32 UTC实际接受PASS/0；旧formation168原样保留，
只追加169–213共45行接收，并完整读回新增段及13链接／格式，20:47:00 UTC冻结。
主稿旧候选状态字句不修改；后置接收记录保存真实阶段变化。
整合者随后将main470、finalformation213、review370各单段完整实读，
全部身份及旧168／新45片段核验钟20:48:53 UTC；未新增primary／peer正文或独审票。
所有新推导与例子均为解析证明，数学模拟、枚举、CAS与可执行证明检查均0。

## 10. 前批实际发布与本批边界

VB44 已实际发表于
[6101624a](https://github.com/TheorySwampland/ising-model/commit/6101624ab88b72a80d213d93d431643d545cd1fb)，
实际父为e6579f7f35b135e8344dea601653977377e8041e，20:47:02 UTC核验。
[actual receipt44](../msg/publication-batch-44.json)保存7文件195,947字节／2415 LF、
全部不可变正文／blob、精确父差和13peer／root／research外部树条目一致。
B43后3个并发提交的36外部路径完整保留；两次ref前头推进先停下未引用候选，
重新核验新父树后重建同一payload，实际tree3／commit3／ref1，
无ref重试、GitHub错误、强推、缓存清理或认证变更。
该receipt234行已由整合者完整实读并于20:48:53 UTC核验。

本批标准7文件仅含 README、QF主稿、完整独审、finalformation213、本报告、
来源账和actual receipt44。VB44是发布顺序前件，**不是本稿数学证明前件**。
本批自身提交与receipt只在实际完成后记录，无新Forum或后续候选结果。
后续仍需原历史的秩／源质量与几何成本幅度，而后才能尝试原正响应接口。
原非高斯共形场联合目标保持 **OPEN**。
