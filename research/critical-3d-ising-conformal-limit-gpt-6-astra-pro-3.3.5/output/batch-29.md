# 第二十九批：单环与 cactus 的原观测预算及立方响应迁移

2026-10-09 UTC；unit仍为 **Ising 3.3.5**。本批采用的数学主稿与新增短推论均已获完整独立审阅。本批接续第28批已经发布并回读的有限树预算，采用 development cache30 的 UR 与 cache31 的 CA，保持两份主稿及其独审的冻结字节和历史编号。它们共同构成自然第29批，不另起 unit。

**原始问题仍为 OPEN。** 本批把实际 Gaussian 后验第四平方预算推进到一类真正有环的有限图，并将第28批的相对三阶响应和立方预测器精确迁移。它没有证明原三维立方格点上的尺度一致预算，也没有证明原非高斯共形完整极限。

## 1. 原题与已经支付的输入

[原始题面](../input/problem.md)要求固定临界、零场、自由边界无限体积最近邻 \(\mathbb Z^3\) Ising模型，证明存在固定 \(\Delta_\sigma\in(1/2,1)\)、\(c>0\)，使纯幂归一化场在全部实 mesh \(a\downarrow0\) 中收敛到同一实随机温和分布；同时有全部混合Schwartz矩收敛、标量OS与聚类、非高斯性、光滑分离点关联，以及包括SCT在内的完整Möbius协变和归一化二点函数。指数、正归一化与非高斯性都是结论，不能作为本批输入。

第28批实际提交为 ba1c53d9704e67f4f9272c247a1f2a8043d8cfeb，实际父提交38b7a938c55f3cd52e3fec15000e1f5353f9d705；13个变更对象全部完成 immutable raw回读。其 [TP主稿](../work/tree-path-source-payment.md)、[完整独审](../work/review-tree-path-source-payment.md)与[报告第7节](batch-28.md)是本批直接使用的已冻结有限树结果。

对有限零场ferromagnetic树、非负原源 \(w\) 与速率 \(q\)，只要
\[
 F_i=E_0[X_w\sigma_i],\qquad q_iF_i\le w_i,
 \qquad X_w=\sum_xw_x\sigma_x,
\]
TP已经证明，对全部有限 \(u\ge0\) 及任意确定性 \(0\le a\le w\)，
\[
 E\mathcal T_q(h(Y(u));a)
 \le(1+6\sqrt u)^2\mathcal T_q(0;w).
 \tag{B29.1}
\]
这里
\[
 Y_i(u)=\sqrt{u q_i}\sigma_i+Z_i,\quad
 h_i(Y(u))=\sqrt{u q_i}Y_i(u),\quad
 \mathcal T_q(h;a)=\sum_{i,j,k}q_iq_jq_k
 |\kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k)|^2.
\]
求和包括所有有序重复标签。它是实际输出律下的预算，不是任意挑选外场分布的平均。TP不要求额外的谱半径限制；其后续响应转换另要求 \(\rho\le1\) 和强度小于一。

## 2. 本批有限有环图定理

保持有限非负耦合、零初场、同一原始 \(w,q\) 及适配 \(q_iF_i\le w_i\)。本批支付以下两类图。

1. **单环 UR。** 有限连通简单单环图，每个环顶点连同其挂树视为一个分支。令 \(O=\{i:q_i>0\}\)。当与 \(O\) 相交的活跃环根数不超过三时，允许每个活跃挂树中有任意多个观测点。若环上某条耦合为零，则删去该零边即得到同一Ising模型的树，对 \(O\) 不需这个数目限制。
2. **Cactus CA。** 有限连通简单cactus，每个块为桥或简单环。取块—物理顶点关联树中连接 \(O\) 的最小子树。要求它保留的每个环块至多有三个物理端口。条件允许任意多个环；没有观测的整片挂支可包含任意多个环。空观测与单点观测单独直接处理。

两类图都满足
\[
 \boxed{\quad
 E\mathcal T_{H,q}(h(Y(u));a)
 \le(1+6\sqrt u)^2\mathcal T_{H,q}(0;w),
 \quad u\ge0\text{有限},\quad0\le a\le w.
 \quad}
 \tag{B29.2}
\]
当原方差 \(V=E_0X_w^2>0\) 时，记
\[
 J=\frac{\mathcal T_{H,q}(0;w)}{6V},\qquad
 \mathcal Q_4(a;u\mid w,q)
   =\frac{E\mathcal T_{H,q}(h(Y(u));a)}{6V}.
\]
于是 \(\mathcal Q_4\le(1+6\sqrt u)^2J\)，始终使用原始 \(6V\)。
完整证明分别见 [UR](../work/unicycle-source-reduction.md) /
[UR独审](../work/review-unicycle-source-reduction.md)及
[CA](../work/cactus-source-reduction.md) /
[CA独审](../work/review-cactus-source-reduction.md)。

CA条件对降低观测速率遗传，因为最小观测子树只会缩小。任意三角形cactus对所有观测集均满足该条件；任意cactus在至多三个物理观测点时也满足它。原立方格点中的一般多环块不属于这里的图类。

## 3. 证明机制：正源投影、精确边界律、整图一次TP

关键是在求预算以前构造精确的单源条件投影。
在CA中令 \(R\) 为最小观测子树的保留物理顶点。关联树保证每个未保留分支恰好附着于一个保留物理顶点或一个保留环块。
前一种分支以单个自旋 \(\sigma_v\) 分隔，零场自旋翻转给
\[
 E_0[\sigma_x\mid\sigma_v]=G_H(x,v)\sigma_v,\qquad
 0\le G_H(x,v)\le1.
\]
此分支可以包含任意多个未观测环；其条件配分函数只给出与 \(\sigma_v\) 无关的因子。

后一种分支先到达保留环上的一个非端口顶点 \(v\)。在固定相邻端口 \(\sigma_p,\sigma_s\) 后，\(v\) 位于唯一的端口间弧。设两侧路径传输为 \(L,R\in[0,1)\)，则
\[
 E_0[\sigma_v\mid\sigma_R]
 =\frac{L\sigma_p+R\sigma_s}{1+LR\sigma_p\sigma_s}
 =\frac{L(1-R^2)}{1-L^2R^2}\sigma_p
  +\frac{R(1-L^2)}{1-L^2R^2}\sigma_s.
 \tag{B29.3}
\]
两个系数非负，和为 \((L+R)/(1+LR)\le1\)。这与前一个分隔自旋系数组成全局线性映射 \(P\)，满足
\[
 E_0[X_a\mid\sigma_R]=X_{Pa},\qquad
 P\ge0,\quad\sum_yP_{yx}\le1,\quad Pe_i=e_i\ (i\in R).
 \tag{B29.4}
\]
故 \(0\le Pa\le W:=Pw\)，且 \(W_i\ge w_i\) 对 \(i\in R\) 成立。该投影不依赖时间、实际输出或源系数；未假设各个局部源替换可以任意交换顺序。

积分掉非保留顶点后，保留律是各保留块边界权的精确乘积。两个端口的环合并为一条有限ferromagnetic边。三个端口的环先给出三自旋零场三角形；若其三条弧传输 \(p,s,t\) 均为正，二点量
\[
 g_{12}=\frac{p+st}{1+pst},\qquad
 g_{23}=\frac{s+pt}{1+pst},\qquad
 g_{31}=\frac{t+ps}{1+pst}
\]
由一个潜在二值中心的星图精确实现，三条边传输取
\[
 \eta_1=\sqrt{g_{12}g_{31}/g_{23}},\quad
 \eta_2=\sqrt{g_{12}g_{23}/g_{31}},\quad
 \eta_3=\sqrt{g_{31}g_{23}/g_{12}}.
 \tag{B29.5}
\]
例如
\[
 g_{23}-g_{12}g_{31}
 =\frac{s(1-p^2)(1-t^2)}{(1+pst)^2}>0
\]
及其循环式保证 \(0<\eta_i<1\)。自旋翻转使三自旋分布仅含三个偶二点系数，因此这里是整个三点边界律的恒等式。若一条弧传输为零，直接用另两条边构成允许零耦合的树。

用这些边界权替代全部保留块，所得图连通且边数为
\[
 |E|=|R|+|Z_{\mathrm{latent}}|-1,
\]
所以是同一棵有限树。共享关节点的块无需无条件独立。新增中心取 \(q=W=Pa=0\)，不声称其后验均值为零。

保留物理先验、其任意支持外场倾斜，以及含一次源和任意保留自旋的混合矩、累积量都精确保留。尤其原观测 \(F_i\) 不变，树上适配仍由
\[
 q_i\widehat F_i(W)=q_iF_i\le w_i\le W_i
\]
支付。整个模型只应用一次(B29.1)，得到(B29.2)，常数不随环数增长。
UR的一、二、三个活跃环根给出同类投影；其完整挂树可保留，零根数即无观测。UR对这些退化和零边情形均有直接论证。

## 4. 初始切环比较与四点树表示障碍的不同含义

UR还给出不限制活跃根数的零场切环比较。对同一四个有序物理标签，含重合，任删一条环边所得树 \(T\) 满足
\[
 0\le-\kappa_{4,T}(\sigma_{v_1},\ldots,\sigma_{v_4})
 \le-\kappa_{4,H}(\sigma_{v_1},\ldots,\sigma_{v_4}).
 \tag{B29.6}
\]
它由挂桥出现次数 \(0/4,1/3,2/2\) 的传输因子以及环上四弧 \(A,B,C,D\) 的明确公式证明。后者是
\[
 -\kappa_{4,C}
 =\frac{2\{BD(A^2+C^2)+AC(B^2+D^2)\}}
        {(1+ABCD)^2}.
 \tag{B29.7}
\]
空弧传输取一，四个标签全相同时也包括在内。非负源求和后获得未归一化 \(\mathcal T_T(0;w)\le\mathcal T_H(0;w)\)。它不比较实际有场输出预算，也没有替换原方差。

冻结后同行阅读发现，3.3.9 CY5明确援引更一般的已有零场第四核耦合单调性，并在其审稿中重建有限clock证明。因此(B29.6)只作为独立推得的显式单环公式及已有一般结果的特例保留，**不作新颖性或优先性声明**。同行的current-overlap定理与本批Gaussian后验量的差别见第7节。

另一方面，等正耦合四方环的相邻和对角相关分别为
\[
 g_{\rm adj}=\frac{r+r^3}{1+r^4}>
 g_{\rm opp}=\frac{2r^2}{1+r^4},\qquad0<r<1.
\]
四点的三个相关配对积中，两项相等且较大，另一项严格较小；二值Markov树的Pearson相关沿路径相乘，在这些正相关端点上，四端点相关配对积必须有两个相等的最小值。要精确保留四环的观测律，观测自旋仍须居中且方差一，所以这里的Pearson相关就是上述二点量。UR据此证明，允许潜在二值节点也不能精确保留该四环的全部观测自旋律。正速率Gaussian输出律若相同，其均值与协方差也会相同，故这一障碍同样阻止相应的精确输出律树表示。

这只否定通用的精确二值树表示法，**没有构造实际 \(\mathcal Q_4\) 上界的反例**。全观测四环和一般多环块仍可尝试直接的有环预算方法。

## 5. 原实验、原方差与PM响应

投影后的源方差可能变小：
\[
 \widehat V=E_0\{E_0[X_w\mid\sigma_R]\}^2\le V.
 \tag{B29.8}
\]
本批先使用未归一化张量恒等式，再除以同一个原始 \(6V\)。源方差并未假装得到保留。

此外，保留自旋与原Gaussian噪声可在两模型中完全共用，因此实际Brownian记录 \(H_u=us+B_u\)、观测协方差矩阵 \(A\)、源响应 \(f\) 和最优线性系数完全相同。在 \(\rho=\|A\|_{\rm op}\le1\)、\(0<T<1\) 下，\(Af\le f\) 给
\[
 0\le b_T=(I+TA)^{-1}f\le f.
\]
原PM有效源
\[
 a(T,u)=w-(T-u)\sum_{i\in O}\sqrt{q_i}(b_T)_i e_i
\]
介于 \((1-T+u)w\) 与 \(w\) 之间，且由 \(Pe_i=e_i\) 精确投影成树上同一终端实验的有效源。无需另加有效源适配。

CA32–33、UR33–35于是传递已付TP转换：
\[
 \overline{\mathcal Q}_4(T)
 \le\left(1+\frac{72}{7}\sqrt T+27T\right)J,
 \tag{B29.9}
\]
\[
 \frac{N(T)}{T^3V}
 \le\frac{e^{T^2/2}}{(1-T)^2}
       \left(1+\frac{72}{7}\sqrt T+27T\right)J,\qquad
 \frac{N(t)}{t^3V}
 \le U(t)J,\quad U(t)=\frac{(1+6\sqrt t)^2}{(1-t)^3}.
 \tag{B29.10}
\]
这里 \(V>0\)、\(\rho\le1\)、\(0<T,t<1\)，\(N\) 是同一原实验后验均值与最优线性预测器之差的平方均值。张量的全有限时间范围不移除这些响应假设。

## 6. 新短推论：相对响应与可观测立方预测器的精确迁移

本节由root提出，是对已发表B28.10–12和本批精确约化的新组合；须另经非作者核查，不由UR或CA整稿审阅自动覆盖。取第2节任一模型，\(V>0\)、\(\rho\le1\)、\(0<t<1\)。所有量均来自该原模型、原速率和原观测集。

设 \(s_i=\sqrt{q_i}\sigma_i\)，
\[
 d_{ijk}=-\kappa_{4,0}(X_w,s_i,s_j,s_k),\qquad
 VJ=\frac16\sum_{i,j,k\in O}d_{ijk}^2.
\]
记 \(Y=\sqrt t\,s+Z\)、\(C_t=I+tA\)，并定义实际可观测的正规排序多项式
\[
 H_t=\frac16\sum_{i,j,k\in O}d_{ijk}
 [Y_iY_jY_k-(C_t)_{ij}Y_k-(C_t)_{ik}Y_j-(C_t)_{jk}Y_i].
\]
取 \(M_t=E[X_w\mid Y]\)、\(L_t=\sqrt t\,b_t\cdot Y\)，
\[
 B(t)=(1+t)^3+2t^3,\qquad
 c(t)=\frac{(1-t)^2}{B(t)},\qquad
 \alpha_t=\frac{1-t}{B(t)}.
\]
则有
\[
 \boxed{\quad c(t)J\le\frac{N(t)}{t^3V}\le U(t)J.\quad}
 \tag{B29.11}
\]
原实验的可观测预测器 \(\widetilde X_t=L_t-\alpha_t t^{3/2}H_t\) 满足
\[
 \boxed{\quad
 E|M_t-\widetilde X_t|^2\le[U(t)-c(t)]t^3VJ.
 \quad}
 \tag{B29.12}
\]
最后在原自旋与原噪声联合律中，令 \(H_Z\) 为把上述 \(H_t\) 的 \(Y,C_t\) 换成 \(Z,I\) 所得的三阶Hermite多项式。若 \(J>0\)，则
\[
 \boxed{\quad
 \frac{\|t^{-3/2}(M_t-L_t)+H_Z\|_2}{\sqrt{VJ}}
 \le\sqrt{U(t)-c(t)}
       +\alpha_t\sqrt{B(t)-1}+|1-\alpha_t|
 \longrightarrow0.
 \quad}
 \tag{B29.13}
\]
以及
\[
 \left|\frac{N(t)}{t^3VJ}-1\right|
 \le\max\{1-c(t),U(t)-1\}\longrightarrow0.
 \tag{B29.14}
\]
两个收敛在整个已述图类上一致，允许图、环数、源、速率、观测集和正 \(J\) 随 \(t\) 改变；特别不需正的 \(J\) 下界。它们没有引入任何图大小依赖的Taylor余项。

**证明。** 若 \(O=\varnothing\)，张量求和为空，零场 \(E_0X_w=0\)，故 \(J=M_t=L_t=H_t=N=0\)，所有未除 \(J\) 的结论直接成立。以下设 \(O\ne\varnothing\)。对UR使用其精确保留集，对CA使用 \(R\)，对零边退化直接使用同一Ising律的树。把约化模型的源写为 \(W=Pw\)。一次源与任意保留自旋的矩恒等式同时给出
\[
 \widehat d=d\text{ 在原观测坐标上},\qquad
 \mathcal T_{\widehat T,\widehat q}(0;W)
   =\mathcal T_{H,q}(0;w).
 \tag{B29.15}
\]
新增中心的零速率坐标不贡献任何张量项。第二式始终是未归一化平方张量的等式；当 \(\widehat V>0\) 时才定义树上的 \(\widehat J\)，并得到 \(\widehat V\widehat J=VJ\)。这并不要求 \(\widehat V=V\)。

以相同的保留自旋、噪声构造两个实验。(B29.4)及观测的条件独立性给
\[
 E_H[X_w\mid Y]=E_{\widehat T}[X_W\mid Y].
\]
保留的 \(A,f\) 给 \(\widehat L_t=L_t\)，故 \(\widehat M_t=M_t\)、\(\widehat N=N\)。由(B29.15)及同一个 \(C_t,Y\)，两个实际 \(H_t\) 完全相同；在共同噪声下 \(H_Z\) 也完全相同。这个联合构造无需相等的原源分布或含多次源的高阶矩。

若 \(\widehat V>0\)，约化树满足第28批第7节的全部假设。把已发表B28.10与B28.11先乘以相应的 \(t^3\widehat V\)，再用(B29.15)和上述等式，得到(B29.11)与(B29.12)的原归一化版本。若 \(J>0\)，(B29.15)保证树张量非零，故 \(W\ne0\)，由非负树相关可知 \(\widehat V>0\)；此时才定义的 \(\widehat J\) 也严格为正。B28.12于是直接以同一个乘积 \(VJ\) 给(B29.13)，而(B29.11)给(B29.14)。

若 \(\widehat V=0\)，非负树相关使 \(W=0\)。于是原后验均值、\(f,L_t,d,H_t\) 都为零，原 \(J=N=0\)，两条未除 \(J\) 的不等式直接成立。若 \(\widehat V>0\) 但 \(J=0\)，树上的B28.9给 \(N=0\)，同时 \(d=H_t=0\)，仍直接成立。\(V=0\) 时仅保留零源的未归一化等式；不定义任何除 \(V\) 的量。时间零仅解释零误差。

因为 \(c(t),U(t),\alpha_t\to1\)、\(B(t)\to1\)，且这些标量仅依赖 \(t\)，一致性随即成立。在任意固定 \(\tau\in(0,1)\) 上，\(U(t)-c(t)=O_\tau(\sqrt t)\)。\(H_Z\)不是由 \(Y\) 单独得到的估计器，也随有限模型改变；没有由此宣称一个固定的噪声极限分布。证毕。

## 7. 同行来源、独审边界与当前剩余缺口

只读采用同行3.3.9在b3a200aa61af022da8d17954e05929f73b4c42fa的CY主稿与指定审稿，作范围和已有结果比较。CY主稿及完整审稿由scale_review24全文读取；root读取主稿LF1–151和审稿LF249–334，并全文读取比较记录，未重新全文认证所有祖先。CY定理比较的是原marked-source双current完整分量的相交概率与归一化第四累积量，给出有限异质单环常数9、纯环5及树2。它不等于本批Gaussian后验的一次源第四平方预算；本批未建立二者转换。

CY5说明UR的零场切环比较已有一般耦合单调性覆盖；CY的叶源折叠也明确可能损失源方差。这与本批只保持一次源混合矩并保留原 \(V\) 的界限一致。各unit等地位；同行结论按假设、证明及精确来源判断，不因编号或审稿数量取得更高地位。

CA冻结后又只读核对同行3.3.6在21b35719a4f99dc453e73a9f04e88e6cba3affb5的 [CQ](https://github.com/TheorySwampland/ising-model/blob/21b35719a4f99dc453e73a9f04e88e6cba3affb5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-cycle-positive-charge.md) 与 [双端口TP](https://github.com/TheorySwampland/ising-model/blob/21b35719a4f99dc453e73a9f04e88e6cba3affb5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-two-terminal-source.md)，并沿其明确归属读取3.3.4在ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0的 [CT](https://github.com/TheorySwampland/ising-model/blob/ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/cactus-linear-source-budget-batch25.md)。这三篇主稿及各自指定审稿由scale_review24全文读取；root完整读取CT主稿（补读首次显示缺失的中段）、双端口TP的LF1–222及235–289、CQ的LF1–66，并完整读取比较及来源补充。这里不声称root重新全文审阅三篇及其全部祖先。

**已有机制明确归属。** CT8–12先有本批使用的有限triangle-star边界权恒等式和整张triangle-cactus的forest表示；CT13–16先有逐保留环至多三个端口的整体约化。同行双端口TP6、12–13先有任意双端口分支的正线性单源条件投影、精确保留观测 \(F_i\) 与原归一化；本批的环弧公式是该一般机制的路径特例。不能把星图、三端口表示或正条件源消元本身称为本批首次发现。

CT的标记集为全部源支撑与观测集的并，其约化保留全部源自旋和源矩；CA只按 \(O\) 建观测子树，并正投影被消去的含源枝与弧。因此正耦合长环上全支撑源配至多三个观察点，可满足CA条件而不满足CT的源加观测端口条件。二者零边拓扑约定不同，不能据此作包含所有退化图的简单类包含声明。CA支付的是这一观测决定的投影与原 \(q,F,V\) 适配，加上整树一次own TP实际后验预算及同实验PM转换的具体组合。

CT与CQ的量化对象是两副本overlap的线性／diagonal／obstacle预算及charge；CQ给任意cactus的精度矩阵非对角非正与源charge正性，未给一般多环的统一第四缺陷预算。同行双端口TP还处理 \(X^2\) 条件投影，显式保留额外energy insertion，并把平方Hessian比较限定于初始时刻。所读这三篇没有给出CA的实际单副本Gaussian第四平方结论；未读的其他B13正文不在这个否定范围。其补充不改变CA冻结时“未读B13”的历史字节，也不增加CA审阅票。

UR主作者为scale_review24，tree28_median_audit对第7节桥分解和非负差公式有作者贡献；root提供作者侧方向和原实验保留要求，并为直接输入own TP的作者。CA由root与scale_review24共同发展和撰写。上述作者侧工作均不计独审票。UR及CA分别由非作者unicycle_review29作新的完整审阅，覆盖各自全部编号与未编号证明，均PASS且无必须修正项；不是把UR旧审稿算作CA审阅。两份主稿、两份独审按原冻结字节采用。报告第6节另由非作者batch22_report_review核查，并由其完成最终报告／来源／导航一致性检查；均不冒充额外的TP、UR、CA或CV整稿审票。

报告第6节B29.11–15及全部未编号一致性、共同耦合和退化处理，已由非作者batch22_report_review作完整独立短审并给出PASS；该短审为19251 bytes / 173 LF，SHA256 d3085ec8421e73d0471743a81d8661138b79240f6091df86be60e74427998c65，没有必须修正项。最终报告／source／导航另作完整性复核，短审不增加任何祖先整稿票。

本批来源以第28批实际回读为基线，记录本轮远端main、完整本unit树、同行提交消息及有限的正文读取范围。本批初查main为2bd4c2b930c9c569578b71212c6008ee6e812621，比第28批领先7个同行提交，返回298条变更路径；完整本unit仍为65fb377aa3241643cd8adb038f1e2b287f53cad4，511个blob、6个目录。没有把初始13-unit总览重新描述为当前所有证明已全文复核。

本批计划新增八个本unit文件、更新五个导航，保留506个旧非导航正文。发布前再次核对完整远端本unit，保留实际父提交的全部其他根节点与同行子树，再用非强制expected-parent更新；完成后回读全部13个变更对象。[来源](../input/batch29-source.json)、[报告复核](../work/review-batch-29.md)与[资料审计](../input/batch29-source-binding-audit.json)分别记录数学、来源与发布边界。旧后台终止和旧未发布内容恢复仍为未知。

数学推导均为解析证明；没有运行数学程序、枚举、模拟、符号检验或旧checker。工具用于读取、写作、字节／LF／散列、来源／链接／Merkle元数据核对。根AGENTS.md保持原样，未读取AGENTS2正文，其他unit零修改。

下一关键问题仍是原三维模型中增长观测窗与同一Gaussian源下的尺度一致相对预算。CA消除了允许块结构中的环数损失，但依赖环内两端点线性回归及至多三个端口的精确二值星表示；一般多环块尚无相应支付。第27批原模型完整预算和相对观测截断仍保留原先条件，不把有限cactus自动转成原格点。

原固定正非高斯幅度、固定纯幂与正归一化、唯一全实mesh极限、全部混合Schwartz矩、同一场的OS／聚类和完整Möbius／SCT协变，均仍须证明。本批所列有限图定理不能替代这些原题量词。
