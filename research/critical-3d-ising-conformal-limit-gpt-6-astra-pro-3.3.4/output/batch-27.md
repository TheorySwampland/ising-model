# 第二十七批：相对两端口、目标补集占用与源补偿的准确边界

2026-10-09 UTC。Unit **Ising 3.3.4**。本批接续已发表并完整回读的[第26批研究](https://github.com/TheorySwampland/ising-model/commit/6626acc8eab5c44f1ef2b58439a70d1eb500fbf0)与[独立收据](https://github.com/TheorySwampland/ising-model/commit/7f26c865cd76dcfa5f9adc560e96e0fbec01cb76)。**原始三维临界 Ising 非高斯共形标度极限仍为 OPEN，既未证明，也未反驳。**

本批的有效增量是：BT 将第二色亲和预算扩至相对于其真实多源根区的两端口附件；TC 支付目标补集结构的亲和费用，并在原任意固定顺序下给出两类直接线性预算；RT 在一个共同固定径向顺序下进一步支付整个目标补集类的线性占用。NC 给出真正原始记录的源归一化补偿恒等式。不过，补记 NCS 证明其拟议标量截断组合在小缺陷分支上不能给正退出下界；这一限制与恒等式一起采用。

四组均有完整非作者审查。21份冻结原件、375841字节保留了原版本、作者源账、审稿及必要补记；旧的 pending 或候选措辞是原冻结历史，当前采用地位由本报告、补记与审查共同给出。

## 1. 原题和本批的实际概率律

[完整原题](../input/problem.md)要求同一个最近邻、单位耦合、零场的临界三维无限自由态，存在一个固定 \(c_{\mathrm{norm}}>0\) 与一个固定 \(\Delta_\sigma\in(1/2,1)\)，使
\[
\Phi_a(f)=c_{\mathrm{norm}}a^{3-\Delta_\sigma}
                  \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿全部实 mesh \(a\downarrow0\) 收敛到唯一非零实随机温和分布，且所有固定实 Schwartz 混合矩收敛。同一最终场还须非 Gaussian，满足完整标量 OS、欧氏对称与聚类，有光滑分离点相关、规范二点函数，并对每个有限可容许的 Möbius 映射包括 SCT 协变。单个 current 预算、尺度子列或条件场桥不替代这些联合量词。

继续取完整 Gaussian 源 \(w_R(x)=e^{-|x|^2/(2R^2)}\)，\(R\ge1\) 为实数，记
\[
X_R=\sum_xw_R(x)\sigma_x,\quad
V_R=EX_R^2,\quad \lambda_R=\sum_xw_R(x)G(x),\quad
\delta_R=\frac{3V_R^2-EX_R^4}{2V_R^2},\quad c=3-2\delta_R.
\tag{B27.1}
\]
这里 \(c\) 是四标签有限测度的质量，和题目的 \(c_{\mathrm{norm}}\) 不同。

原临界格点统一取微观参数 \(t=\tanh\beta_c\in(0,1)\)。所引用有限图的全历史比较也固定各微观边为同一个 \(t\in(0,1)\)，统一常数允许依赖这个固定参数。

原生成先验为 \(\pi_R(a,b)=w_aw_bG(a,b)/V_R\)。给定生成对，\(\mu^{ab}\) 是原 sourced-plus-vacuum 两色 NS 记录；附加独立目标先验 \(\pi_R(x,y)\) 得到 \(P\)。\(Q_1\) 用真实 \(\chi_4/c\) 四标记先验及第一色切换源；\(P_2\) 用原 \(\pi\otimes\pi\) 先验及第二色切换源。三者沿同一个 nominal 查询规则和共同的预分离停时。响应选中的 \(K/m\) 是另外一个对象。

以下仅列非零的非桥局部成本：不同目标 \(x,y\) 均在真实查询分量内；其他情形在本批相应局部成本定义中记零。在该分量上，令
\[
r_j=\frac{g_H(S_j\triangle\{x,y\})}{g_H(S_j)},\quad
b_0=G(x,y),\quad a=\frac{r_1}{b_0},\quad L_2=\frac{r_2}{b_0},
\quad Z=\frac ac .
\tag{B27.2}
\]
\(h_j^2\) 是该查询处目标切换前后 Bernoulli 核的平方 Hellinger 距离。亲和费用带 \(\sqrt a\) 权重；原线性费用为
\(J=r_1|q_1-p_1|\)，横向余项为 \(U=[J-J^0]_+\)，其中先行定理给 \(J^0\le t^{-2}\Delta_{xy}\)。将 \(P\) 目标先验消去后，线性总和仍须保留 \(w_xw_y/V_R\) 与原 \(\mu\) 历史。

所有统一正余量仍限于 SL-H 的**同一个固定常数**的尺度族。RA 的标记、上/下似然、协方差保留与 prospective clock 各旗标及优先级不变。计费前缀满足 \(\eta<Z<M\)、保留比至少 \(\rho\)、下一查询后的加权 clock 至多 \(s\lambda_R\)；造成退出的最后一次回答仍计入。

## 2. BT：相对于真实第二色根区的两端口比较

采用[BT完整证明](../work/relative-two-port-affinity-batch27.md)及[root完整非作者审稿](../work/review-relative-two-port-affinity-batch27.md)。在删去下一查询边 \(uv\) 的实际域 \(D\)，对四个 \(F\in\{\varnothing,uv,xy,uv\triangle xy\}\)，若
\[
g_D(S_1\triangle F)
=A\,g_D(S_2\triangle F)+B\,g_D(S_2\triangle uv\triangle F),
\quad A,B\ge0,\quad A+B>0,
\tag{B27.3}
\]
则有
\[
t^2\le r_1/r_2\le t^{-2},\qquad
h_1^2\le4t^{-2}h_2^2,\qquad
\sqrt{r_1/b_0}\,h_1^2
\le K_t\sqrt{r_2/b_0}\,h_2^2,\quad K_t=4t^{-3}.
\tag{B27.4}
\]

证明将第二色两坐标质量向量作用于正矩阵
\[
L=\begin{pmatrix}A&B/t\\tB&A\end{pmatrix}.
\]
两列和为 \(A+tB,A+B/t\)，比率介于1与 \(t^{-2}\)。先按列和倾斜再作 Markov 核，平方根坐标中倾斜的 Lipschitz 常数至多 \(2/t\)，后一步收缩 Hellinger 距离。同时比较两个列和期望得到源比率。矩阵可以奇异，例如 \(A=B\)；证明不求 \(L^{-1}\)，也不声称反向比较。

(B27.3)由一个实际两端口附件给出：查询边和两目标留在根区；第二色在附件内部没有源；两色源差只在附件及接口。附件条件期望为非负的 \(A+B\sigma_u\sigma_v\)。**根区可以保留两色共同的任意多源。** 既有 SRB/TK 的附件积分、条件正性和先行两端口支付保持来源归属，新增范围是相对于实际第二色多源根区的比较和对应全亲和支付。

HG匹配、EA端点互补与BT证书的一个并集，只需一次第二色预算：
\[
\mathcal H_{1,\mathrm{HG}\cup\mathrm{EA}\cup\mathrm{BT}}
\le K_t\mathcal H_2\le2K_tl.
\tag{B27.5}
\]
这里是带平方根似然的费用；没有撤销既有 KL 的截止条件。

BT还构造一个真实立方格、允许固定顺序下的正概率有限前缀，证明这个几何证书类严格扩大相应 HG/EA 证书。它含重复的生成/目标标记，因此不属于RA四宏观点好事件；它也不证明横向 excess 为正、宏观出现频率，或排除全部其他早先付款类别。

## 3. TC：目标补集结构与原顺序下的稀疏预算

采用[TC v2](../work/target-complement-clock-batch27.md)、[完整原审](../work/review-target-complement-clock-batch27.md)和[参数域补审](../work/review-target-complement-clock-domain-batch27.md)。

若在整个实际查询分量上，或在包含查询边和两个目标、并于共享顶点保留正确源奇偶的一顶点投影侧上，
\[
S_1\triangle S_2=\{x,y\},
\]
则
\[
r_1r_2=1,\qquad p_1=q_2,\quad q_1=p_2,\quad h_1^2=h_2^2.
\tag{B27.6}
\]
在保留的上似然带 \(a<cM\) 中，
\[
\sqrt{r_1/b_0}\,h_1^2
=r_1\sqrt{r_2/b_0}\,h_2^2
\le cM b_*\sqrt{r_2/b_0}\,h_2^2,
\quad 0<b_*\le1,\quad b_0\le b_*.
\tag{B27.7}
\]
所以整个目标补集亲和类的费用至多 \(2cMb_*l\)。取 \(b_*=1\) 总是合法；目标宏观分离时，原红外上界允许 \(b_*=\min(1,A_{\rm IR}/(1+\epsilon R))\)，保留 \(O(R^{-1})\) 改善。

正参数域不可省略。若目标类为空，仅“是其上界”会许可负数，使非负成本的右端预算为负；而后续 \(cMb_*\le3M\) 还需要 \(b_*\le1\)。TC v2 在统一定义中恰增加6个ASCII字节；原v1、原ledger及原完整审稿全部保留。原审没有单列这一通用域边界，补审明确记录了遗漏，不增加一张独审票。

直接线性预算使用更强的**整个查询分量**条件。在一个生成前缀，该条件最多确定两个有序目标 \((x,y),(y,x)\)。当查询原点 \(z\) 属于源差时，\(w_xw_y\le w_z\)。所有目标的计费前缀又落在同一条原记录的 clock 掩码内，故
\[
0\le\mathfrak U_{\mathrm{TC,diff}}^\sigma
\le\mathfrak J_{\mathrm{TC,diff}}^\sigma
\le\frac{2cMb_*s\lambda_R}{V_R}.
\tag{B27.8}
\]
对于任意查询原点，只要 \(|z|_2\le LR\)，Gaussian 权重给
\(w_xw_y\le e^{L^2/2}w_z\)，于是
\[
\mathfrak J_{\mathrm{TC,window}}^\sigma
\le\frac{2cMb_*e^{L^2/2}s\lambda_R}{V_R}.
\tag{B27.9}
\]
两个上界不要求先证明目标类非空，也不要求期望查询寿命有限。

在完整原 Gaussian 下，配对正负位移得到 \(F_R(z)\ge w_R(z)\lambda_R\)，故全部实 \(R\ge1\) 上
\[
V_R\ge\lambda_R\sum_z w_R(z)^2\ge e^{-3}\lambda_RR^3,
\qquad \lambda_R/V_R\le e^3R^{-3}.
\tag{B27.10}
\]
这一步不需要H选择。比如 \(L=\sqrt{\log R}\) 时，(B27.9)在宏观红外改善之前已有 \(R^{-5/2}\) 因子。**至多两个目标的计数不适用于所有一顶点投影侧的并集。**

TC的四个不同标记有限例子保留实际三条边回答和可达性，只说明某个允许顺序的局部几何扩大。对一个预先给定的任意顺序，其统一宏观 retained 频率仍未证明。

## 4. RT：共同固定径向顺序支付整个目标补集线性类

采用[RT v2](../work/radial-order-target-complement-batch27.md)及[response完整非作者审稿](../work/review-radial-order-target-complement-batch27.md)。固定一个与 \(R\)、标记和历史无关的环境序：先按 \(|z|_2^2\)，再按坐标字典序；固定每个顶点的入射方向序。每一步仍查询当前两色**带电集合并集**中最早的顶点。

这是一个重新构造的 \(\mu^{\rm rad}\) 记录律。物理自旋态、\(w_R,V_R,\lambda_R,\delta_R\) 和初始先验不变；实际记录、\(l^{\rm rad},T,\sigma,Q_1^{\rm rad},P_2^{\rm rad}\) 重新定义。RT作者与非作者审者逐项检查 NS/SP/KS/ES/HR/N/HG/AF/RA/SL 的顺序量词，重证真正终端概率、第二色预算、分离响应 clock 和标记控制。没有假设旧记录律或旧有限例子的事件质量等于新记录。

整个目标补集条件使两个目标都属于当前带电并集。查询原点 \(z\) 因而在固定径向序中不晚于 \(x,y\)，包括 \(z\) 是两色共同带电点、并非源差点的情形。于是
\[
w_R(x)w_R(y)\le w_R(z)^2\le w_R(z).
\tag{B27.11}
\]
沿用每前缀至多两个目标、同一记录的 prospective clock 与上似然带，得到
\[
\boxed{\quad
0\le\mathfrak U_{\mathrm{TC,rad}}^\sigma
\le\mathfrak J_{\mathrm{TC,rad}}^\sigma
\le\frac{2cMb_*s\lambda_R}{V_R}
\le2e^3cMb_*sR^{-3}.
\quad}
\tag{B27.12}
\]
宏观目标红外因子再给 \(R^{-4}\)。这个上界本身对全部实 \(R\ge1\) 成立，不需要H；统一参数的亲和下界仍保留原H条件。

另有不使用 clock、下似然或保留旗标的变体。只要求实际可预测掩码中 \(a<cM\) 及目标补集，每个顶点最多发起六次查询，故
\[
\boxed{\quad
0\le\mathfrak U_{\mathrm{TC,rad}}^M
\le\mathfrak J_{\mathrm{TC,rad}}^M
\le\frac{12cMb_*\sum_z w_R(z)^2}{V_R}
\le\frac{12cMb_*}{\lambda_R}.
\quad}
\tag{B27.13}
\]
上似然条件仍不可删。这是确定性可和的原记录 majorant，没有把查询数的均值当作有限。RT v2只补2字节的 \(b_*>0\)，两版本和完整可逆记录原样保存。

对其他固定顺序，远方共同带电原点可以先于较近目标；(B27.11)不自动成立。RT因此没有追溯支付任意顺序的远方共同原点类。它也不是peer332第一色优先协议：两种算法的带电选择、源律和终端实验分别证明。

## 5. 所需正占用进一步集中，但未从上支付

将HG/EA/BT与TC亲和类合成一个并集，使用同一第二色预算的**最大**系数
\[
K_*=\max\{K_t,3M\}.
\]
没有相加两个完整HG预算。RA的同一H分支、相同停止规则上，证书外的线性余项满足
\[
\mathfrak U_{\mathrm{rest}}^\sigma
\ge\frac{\sqrt{2\eta}}2
[\alpha_H-(9M+2K_*)\delta_R]_+-t^{-2}\delta_R.
\tag{B27.14}
\]
它来自先支付亲和再使用下似然带的方向，不是由亲和上界直接推出无截止线性上界。

Peer333的[SFN主稿及完整独审，精确路径见来源](../input/batch27-source.json)本批已直接全文读取。其先行恒等式保留实际分量局部源相关量
\(s_k=g_{H_k|C_k}(S_{1,k}\cap C_k)\)，给
\[
s_k^2J_{xy,k}\le\Delta_{xy,k}/(1+t\gamma_k)
\le\Delta_{xy,k},\qquad
\mathfrak U_{\{s_k\ge\kappa\}}\le\kappa^{-2}l.
\tag{B27.15}
\]
这里是原历史上的费用界；没有把初始先验矩当成后续 source-history 的逆矩。

在新径向实验中，BT23与(B27.12)直接给出已审的RT16：
\[
\begin{aligned}
\mathfrak U_{
\mathrm{rest}_{\mathrm{BT}}\cap\{s_k<\kappa\}
\cap\{I_{\mathrm{TC}}=0\},\mathrm{rad}}^\sigma
\ \ge\ &
\frac{\sqrt{2\eta}}2
[\alpha_H-(9M+2K_t)\delta_R]_+\\
&-(t^{-2}+\kappa^{-2})\delta_R
-\frac{2cMb_*s\lambda_R}{V_R}.
\end{aligned}
\tag{B27.16}
\]
其中TC指整个查询分量的目标补集。若较大的占用为无穷，只扣除已知有限的子费用，不写 \(\infty-\infty\)。假设同一H上存在 \(\delta_R\to0\)，取 \(\kappa=\delta_R^a\)、\(0<a<1/2\)，仍留下固定正的下极限。这个结论要求余区存在正**加权时间累计**，没有给其无权频率或上界。

TC已通过亲和预算把必要余项移到目标补集之外；RT不是这一事实的首次证明。RT的新贡献是一个共同允许实例中的整个目标补集**直接线性**上界及不依赖 clock 的变体。

## 6. NC：实际源归一化的补偿似然

采用[NC完整主稿](../work/source-normalizer-compensation-batch27.md)、[必须同时采用的NCS补记](../work/source-normalizer-scope-supplement-batch27.md)及[scale完整联合审稿](../work/review-source-normalizer-compensation-batch27.md)。

在整个实际残余图 \(H_k\) 上记 \(\bar s_{j,k}=g_{H_k}(S_{j,k})\)。全图分解给
\(\bar s_{1,k}\bar s_{2,k}\le s_k\)，其中 \(s_k\) 才是SFN的下一查询分量局部源量。辅助参考记录 \(\mathsf R^{ab}\) 在非桥查询给两色独立 Bernoulli 参数 \(\varrho=t/(1+t)\)；在桥上仍使用各自唯一可行的强制奇偶回答。它是可行记录树上的参考概率，**不是另一条物理 current law**。

设非桥删除后的端点相关为 \(\gamma_e\)，定义
\[
K_k=\sum_{\substack{i<k\\\mathrm{nonbridge}}}
\log\frac{1+t}{1+t\gamma_{e_i}},\quad
B_k=\sum_{\substack{i<k\\\mathrm{bridge}}}(\xi_{1,i}+\xi_{2,i}),
\quad b_t=\log(1/t),\quad
L_k=2K_k-b_tB_k.
\tag{B27.17}
\]
\(L_k\) 可以下降和为负，不是非负 clock。逐步相乘得到精确方向
\[
\boxed{\quad
M_k=G(a,b)\frac{e^{-L_k}}{\bar s_{1,k}\bar s_{2,k}}
=\frac{d\mathsf R^{ab}|_{\mathcal F_k}}
       {d\mu^{ab}|_{\mathcal F_k}}.
\quad}
\tag{B27.18}
\]
非桥的一个颜色增量为
\(\bar s_j(1+t\gamma_e)/[\bar s'_j(1+t)]\)；
桥上 \(\bar s'_j=t^{-\xi_j}\bar s_j\)，恰与 \(-b_tB\) 抵消。给桥另添独立Bernoulli会破坏可行参考质量。

在有限图的任意有界共同停止时，\(EM_\sigma=1\)。正常终端 \(\bar s_1=\bar s_2=1\)，故
\[
E_{\mu^{ab}}e^{b_tB_\tau-2K_\tau}=1/G(a,b).
\tag{B27.19}
\]
临界无限图的每个固定有限前缀仍有精确均值一的似然，但参考记录可能不终止。原 \(\mu\) 的几乎必然终止只给临界停时 \(E_\mu M_\sigma\le1\)；没有新参考的终端UI或质量一结论。

令 \(F_j=-\log\bar s_j\)。在有限图适用的共同停时，另有
\[
E\sum_{\mathrm{nonbridge}}
\{D(\mathrm{Ber}(p_1)\Vert\mathrm{Ber}(\varrho))
 +D(\mathrm{Ber}(p_2)\Vert\mathrm{Ber}(\varrho))\}
=-\log G(a,b)+EL_\sigma-E(F_1+F_2)_\sigma.
\tag{B27.20}
\]
临界终端不通过相减可能无穷的项沿用这个完整积分式。通常的似然乘积、相对熵和停时方法保留其标准归属；这里的具体工作是原两色记录、强制桥修正与源因子的准确实例化。

## 7. 截断先验界成立，但其标量组合不能产生正退出

先取 \(0<\kappa\le1\)、\(H\in\mathbb R\)。若在仍有下一查询的停时事件上 \(s_\sigma\le\kappa\)、\(L_\sigma\le H\)，(B27.18)给
\[
\mu^{ab}(A)\le\min\{1,\kappa e^H/G(a,b)\}.
\]
对原生成先验及独立目标先验平均，得到精确截断和
\[
P(A)\le\mathcal I_R(\kappa e^H),\qquad
\mathcal I_R(u)=\frac1{V_R}
\sum_{a,b}w_aw_b\min\{G(a,b),u\}
\le\min\{1,C_Ru\},\quad C_R=W_R^2/V_R.
\tag{B27.21}
\]
\(Q_1(A)\le M\mathcal I_R(\kappa e^H)\) 另用实际停时的 \(Z<M\)；这与辅助参考似然不同。

在RA原旗标均未退出时，再先检验 \(L>H\)，后检验 \(s_k\le\kappa\)，保留原旗标优先及最后回答。NC23的正确标量式为
\[
q_L\ge\frac13
\left[
\alpha_H-9M\delta_R
-3M\mathcal I_R(\kappa e^H)
-\sqrt{2/\eta}\,\delta_R/\kappa^2
\right]_+.
\tag{B27.22}
\]
原稿举出的粗兼容条件 \(\delta_RC_R^2e^{2H_R}\to0\) 是一个形式上充分的前提；它在所需 \(H_R\ge0\) 的实际应用中**不可能成立**。

原因是既有[源簇删除、GKS、切换与加权Jensen种子](../work/scale-transfer.md)已经给全部实际实尺度
\[
\delta_R\ge
\frac{\sum_aw_aF_a^3}{V_R^2}
\ge\frac{V_R}{W_R^2}=\frac1{C_R}.
\]
因此 \(H_R\ge0\) 时
\(\delta_RC_R^2e^{2H_R}\ge C_R\ge\delta_R^{-1}\)。
种子不需要H选择，重复标签和固定 \(R\) 的完整Gaussian过限均保留。不能把不可能的兼容速率列作仍待证明的实际缺口。

NCS还证明更强的、只在同一H族上的限制。原 \(\pi_R\) 的全Gaussian壳和给
\[
\pi_R\{G(a,b)>u\}\le\min\{1,K_A/(uC_R)\},\qquad
1-\mathcal I_R(u)\le\min\{1,K_A/(uC_R)\}.
\tag{B27.23}
\]
计算使用完整位移行
\(\sum_aw_R(a)w_R(a+z)\le\sum_aw_R(a)^2\)、SL-H内/外包络和包含对角的立方壳计数。这是弱尾估计，不假定 \(C_RG(a,b)\) 的一阶正矩统一有界。

结合种子，对任意固定 \(a,b>0\)，在同一H的假想 \(\delta_R\to0\) 分支上，一致于所有 \(H_R\ge0\)，
\[
\boxed{\quad
\inf_{0<\kappa\le1}
\{a\mathcal I_R(\kappa e^{H_R})+b\delta_R/\kappa^2\}
\longrightarrow a .
\quad}
\tag{B27.24}
\]
若 \(\kappa<\delta_R^{2/3}\)，第二项超过 \(b\delta_R^{-1/3}\)；否则第一项至少 \(a(1-K_A\delta_R^{1/3})\)。取 \(\kappa=1\) 给反向上界 \(a+b\delta_R\)。以 \(a=3M\)、\(b=\sqrt{2/\eta}\) 代入，由 \(3M>\alpha_H\)，(B27.22)的方括号在充分小缺陷时对**全部**这些标量阈值最终只有零正部。

这是所写的两个粗化步骤组合的实质失败，包括精确 \(\mathcal I_R\)，不仅是 \(C_Ru\) 的替代。它不证明真实补偿退出稀少、小源事件频繁，或保留实际源—目标—历史相关性后的估计不可能。原稿和原源表不回写；完整联合独审逐式重构NC1–25及NCS1–11后给出PASS，采用时必须保留这一范围修正。

## 8. 真实局部反例及尚未支付的依赖

NC24给一个允许固定顺序下的真实立方格前缀：相邻生成对的第一条边回答 \((1,1)\)，随后第一色源为空、第二色仍带源；下一非桥查询可再次使第一色出现源。对任何在可行源值上有限非负、满足 \(f(1)=0<f(\gamma)\) 的单色势，下一步条件期望严格大于当前零值。因此这些**未补偿单色势**不能普遍是原记录的超鞅。

这个有限例子不否定补偿方法，不提供宏观频率，也不是整个annealed费用界的反例。原TV前缀加权后仍留第二色/第一色残余源比；初始先验的消去并未自动消去实际后续历史因子。SFN的 \(s_k^2\) 权重不能被无条件初始逆矩直接删去。下一步需要保留实际两色源、目标切换与历史的联合依赖，或给证书外的真正空间时间付款。

尺度方面，任意坏尺度到一个固定H族的交会仍是另一项义务。关于最大H族及既有GW/DS/DC的下一份稿件另批审查，不作为本批证明前提。

## 9. 远端接续、同行前沿与来源深度

第26批研究6626acc的26个改变正文、897994字节在不可变提交下完整回读一致。独立收据7f26c865的24111字节也已完整回读；实际并发父是e2c394801d58df79670d49906fce31910e08e8f9，而非收据准备时的6626acc。其完整tree为a5e44068f41b67e1f93009a86840e5e68999ba7c、6952叶，本unit506叶。

本批先以7f26作只读语义入口。相对第26批更早64e28baf语义前沿，共有191条其他unit路径变化：331为18、332为13、333为139、335为21；本unit变化则是已完成第26批及收据的授权内容。装配前02:05:23 UTC再次获取main1234c931550c853691e306f335d25ef4360f3d4b、完整非截断tree21388647015c1a4a3ca0147616c6c7c677d0d123，6961叶。本unit506旧叶mode/type/blob仍全同，503个已物化正文逐blob匹配，3个远端旧叶沿base保留。新增12条路径变化均在其他unit。

[十三unit只读地图](../input/remote-main-intake-batch27.md)与[45项来源](../input/batch27-source.json)将身份、阅读和采用分开。新增全文报告是331 P31、333 budget/prior、raw/quotient、strong/weak及335 B23/B24；332只新读ENTRY的1–100 LF，不把完整取回的1446 LF当作全文读。

这些报告表明：quotient的完整分母和全次数预算已有实质进展，raw/quotient信息差也有精确定量，不能拼成同一实验的矛盾；335的固定强度三次响应与后验四阶预算仍有原law与相对上界缺口；DS的有界轴向条件分支和DC的非Ising校准范围明确。报告所链接的新主稿/reviews不是本批额外前提。

本批直接升级的是SFN的206 LF全文及117 LF完整独审、TK331 LF全文及其合并review中的TK完整段和最终范围。HG534 LF及其完整相关审段、KS146 LF等沿用已真实完成的读取；RT的作者和审者另重构顺序依赖，逐项记录全读/选读。没有把一位作者的源读取自动记为root的读取，也没有宣称重新完整审计所有外部primary论文。后继HS与联合历史振幅工作不进入本批采用。

## 10. 完整审查、版本保全与原题位置

| 包 | 作者或形成角色 | 完整非作者审查 | 当前采用 |
|---|---|---|---|
| BT | native；root只提出路线/范围，无证明形成贡献 | root，全BT1–23 | 采用原冻结主稿 |
| TC | scale；root对有限查询窗口有形成贡献 | response，全v1及独立域补审 | 采用v2、原完整审与补审；不增加票数 |
| RT | scale；root要求量词核对，没有新证明步骤 | response，全RT1–17及顺序依赖 | 采用v2；v1与2字节差异保留 |
| NC+NCS | native；root要求明确修正，无新不等式贡献 | scale，全NC1–25及NCS1–11 | 必须联合采用；不宣称正退出机制 |

21份原件包括4组主稿/完整审稿、全部作者源账、TC历史checkpoint与两个版本、RT两个版本、两份精确版本记录、TC域补审及NC范围补记。原串在新路径精确复制；[采用边界](../input/adoption-scope-batch27.md)、[manifest](../check/batch27-manifest.json)和[报告转录核对](../work/check-batch27-report-transcription.md)分别绑定。汇总转录核对不再计算数学独审票。

本批数学程序、模拟、枚举和旧checker运行次数均为零。字节、LF、CR、SHA256、Git blob、路径和父子tree核验属于材料完整性操作。BT审稿首次写入的JS语法错误发生在任何工具执行之前；NC审稿首次patch校验失败未写文件。阅读输出的截断均补齐所声明范围，不能算成数学检查通过。

仅本unit声明的新路径和六份旧导航可改。真正发表仍以最新远端完整父树为准，保护本unit并发身份、保留全部未选择叶，执行expected-head非强制更新并完整回读每个改变正文后，才另外记录成功收据。

本批将原NS的必要正占用集中到更小、概率律明确的实际余区，并证明了一条表面可行的标量补偿组合无法完成所需估计。原固定正临界四阶幅度、任意坏尺度与固定H的交会、固定纯幂与正归一化、全mesh唯一场及全部矩、同一最终场的非Gaussian性和完整OS/聚类、光滑规范相关及Möbius/SCT仍须按原题分别支付并联合成立。
