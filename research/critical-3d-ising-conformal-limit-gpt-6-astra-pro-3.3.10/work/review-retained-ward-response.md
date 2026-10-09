# Independent review: retained-field Ward response

日期：2026-10-09。审阅者：/root，与主稿作者 /root/retained_ward 不同。  
审阅范围：[retained-ward-response.md](retained-ward-response.md) 的完整 RW1–RW30、全部条件与来源；完整读取后逐式重建以下关键步骤。  
结论：**批准 RW1–RW30 在所列范围内成立**。没有批准 RW30 的 vanishing、共同非零 \(Z_T\)、原场矩输入 \(M\) 或原题完整极限。

本审查不重跑作者的新有限检查，也不把既有 peer 独审当作本次独立推导的替代。新增有限检查只说明条件多项式公式在真实有限 Ising 盒上没有退化掉待估计的接触项；临界 mesh powers 由解析证明承担。

## 1. 原态、投影和来源的范围

给定奇色后偶色条件独立，是原最近邻 bipartite 模型的准确 Gibbs 性质。原自由态的 DLR 条件及有限偶色积分给 RW2 的有限 action difference。不能由此宣布保留态在任意形变后仍具有 RP；作者没有这样做。

每个原 \(Q^0\) pair 的两个端点同色且不同，故条件乘积准确等于两端条件均值乘积。RW4 的 half-grid center、对角 vertex 和 full contraction 因子二均与前批同一 tensor 相符。原 ordinary signed tensor variance 加 \(L^2\) contraction 给 RW5，未使用 OS contraction。

本次按 ref 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde 完整读取：

- peer 3.3.5 work/even-moment-response.md，blob 15b12eeb88d2fcd67d4b3a36eda922ee6b9a7141；
- peer 3.3.5 work/review-even-moment-response.md，blob dd50a195dd07ec659bdd238084871bdfb210df27。

实际采用范围仅主稿 EM10–EM21 的固定阶、固定 spin-even local function、signed source envelope 与 sublattice restriction。完整重建了 finite allocation / repeated labels / cycle summation；没有采用其 Gaussian-chaos 改良作为必要前提，也没有批准 raw tensor 高阶矩或改变 law 后的估计。

本次亲自打开的 primary：

- [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4#S3.SS1)，§3.1、Lemma 3.3、(3.5)–(3.7)；只用任意有限零场铁磁图的 switching。
- [Lebowitz, GHS and other Inequalities](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf)，§1 的 FKG 及 §2 的两副本 allocation 与配分函数证明；有限非负耦合背景与当前重复标签推导吻合。

没有把上述第一篇的四维平凡性结论外推到三维。原三维 \(G(x)\le C/(1+|x|)\) 输入继续采用本 unit 前批已核查的实际自由态来源链。

## 2. 条件方差的 L²：独立双 cross-factor 证明

审阅者另外重建 RW9 所需 \(p=2\)，不依赖 peer 的高阶结论。

先在有限自由铁磁图取两个不相交偶源集 \(A,B\)。用
\(Z(A)=\sum_{\partial n=A}w(n)\)，switching 给
\[
\begin{aligned}
&Z(A\cup B)Z(\varnothing)-Z(A)Z(B)\\
&\quad=\sum_{\partial n_1=A\cup B,\ \partial n_2=\varnothing}
w(n_1)w(n_2)\,
\mathbf1_{\mathscr F_A^c}.
\end{aligned}
\tag{RR1}
\]
\(\mathscr F_A\) 表示并电流的每个连通分量含偶数个 \(A\)-sources。
若其失败，某个分量含奇数个 \(A\) 与奇数个 \(B\)，所以存在 \(u\in A,v\in B\) 连通。先 union bound，随后 switch 这对 sources，得到
\[
0\le\operatorname{Cov}(\sigma_A,\sigma_B)
\le\sum_{u\in A,v\in B}
G(u,v)\,
\left\langle
\sigma_{A\setminus\{u\}}\sigma_{B\setminus\{v\}}
\right\rangle.
\tag{RR2}
\]
切换后带 \(\{u,v\}\) sources 的电流本身保证这两个点连通，因此没有额外概率因子或错误的不等号。

两个剩余簇的点数均为奇数。对它们使用 finite Ising Wick upper bound，每个配对至少还有一个 \(A\)-\(B\) cross pair。内部因子至多一。对固定局部簇、簇间距离 \(r\)，RR2 因而给 \(C(1+r)^{-2}\)。重合/相邻支撑只需用有限局部函数的 supnorm 放大常数。有限自由外图穷尽后原态仍满足此界。

\(v_x=\operatorname{sech}^2(\beta\sum_{y\sim x}\sigma_y)\) 是固定六点 spin-even 函数。有限 even Walsh expansion 给
\[
|\operatorname{Cov}_\mu(v_x,v_y)|
\le C(1+|x-y|)^{-2}.
\tag{RR3}
\]
对 Schwartz 权 \(f(ax)g(ax)\)，该核的三维 weighted double sum 是 \(O(a^{-4})\)，从而
\[
\|V_a(f,g)-EV_a(f,g)\|_2\le C b_a^2a^{-2}.
\tag{RR4}
\]
这一推导只提供固定局部偶量的二阶界，不能从此直接声称全部 \(L^p\) 有同一空间率。

## 3. Peer 全固定阶输入的独立核查

偶局部函数的 all-fixed-order bound 确实适用当前 \(v_x\)。

两副本经 \(s=(\sigma+\tau)/2,t=(\sigma-\tau)/2\) 变换，在分配集合 \(S\) 条件下是两个 \(2J\) 诱导图，分配权为 \(Z(S;2J)Z(S^c;2J)\)。有限 GKS 使 log partition 对非负 edge couplings 的 mixed derivatives 非负；移到同一 ambient vertex set 的孤立点因子借集合 cardinality 恒等式准确抵消，得到该分配权的 FKG lattice condition。

重复标签必须保留全部 occupied sites 的指示，再只在 spin moment 中取消偶重数。一个颜色的条件 moment 随 \(S\) 递增，另一个随 \(S\) 递减，因此 FKG 给方向正确的 opposite-color upper bound。它不是对任意 bond variable 宣称 association。

每个 even monomial 的两副本差都有每种颜色正奇数个标签。两个颜色分别用 repeated-label Wick upper bound，丢弃内部配对后，每个 insertion 的 cross degree 为正偶数。固定 moment order 下，原三维 \(1/r\) kernel 的 cycle trace / path attachment 求和给每个 insertion 一次 \(N^{-1}\) 增益。所需系数
\[
c_{N,x}=b_a^2 f(ax)g(ax)\mathbf1_{\{x\in E\}},
\quad N=a^{-1},
\]
满足 peer 的 envelope，幅度 \(L=C_{f,g}b_a^2a^{-3}\)。于是 RW9 的 \(C_p b_a^2a^{-2}\) 成立；颜色 restriction 仅作用于 coefficients，模型始终是 \(\mu\)。

此应用只需要固定 \(p\)，多项式部分实际用 \(p=4\)。不需要依赖 moment order 增长的 hypercontractivity，也没有将接触平均的结论转用到 raw 应力的高阶矩。

## 4. 正确的特征因子与 raw 应力幂

逐个 Bernoulli factor 的二阶 Taylor 系数正是
\[
1+imc-\tfrac12c^2
\]
与 \(\exp(imc-(1-m^2)c^2/2)\) 的系数一致。两因子模均不超过一，因此 telescope product 的误差为
\(C\sum_x|b_af(ax)|^3=O(|b_a|^3a^{-3})\)，没有 log branch 或除零问题。

设 \(q=EV_a(f,f)\ge0\)。准确乘数是 \(e^{+q/2}\)，因为条件相位带的是 \(e^{-V/2}\)。\(V\ge0\) 与 \(q=O(b_a^2a^{-3})\) 统一有界给
\[
|e^{(q-V)/2}-1|\le C|V-q|.
\]
乘上 raw stress 的 L² 预算 \(a^{-3/2}\)，得到
\[
\delta_a=b_a^2a^{-7/2}+|b_a|^3a^{-9/2}.
\tag{RR5}
\]
在 \(b_a=c a^{3-\Delta}\) 时，两项为
\(a^{5/2-2\Delta}\) 与 \(a^{9/2-3\Delta}\)，整个所需窗口都消失。

若先丢掉 deterministic \(q\)，则粗界会花
\(b_a^2a^{-9/2}=a^{3/2-2\Delta}\)，在所需窗口的一部分不能消失。主稿正确保留此因子。虽然 \(q\to0\)，在没有 raw response 上界时不能单独删除它。

RW14 允许任意 retained multiplier，是因为条件桥接只在 \(\nu\) 下用 \(\|H_a\|_\infty\le1\) 的 ordinary Hölder；没有给 \(H_a\) 假设光滑性，也未将它带入后面的微观 loop change of variables。

## 5. 正常乘积的全部分拆与 M 量词

RW17 仅是一个确定的 finite polynomial convention。条件 cumulant generating function 加上 \(-\bar q/2\) 后：

- singleton 是准确的 \(\Psi_a(f_r)\)；
- pair 是 centered \(D_a(f_r,f_s)\)，不能误换成 \(V_a\)；
- 大小至少三的 block 仍是实际单点 Bernoulli cumulant 之和，既不为零也不被宣布 Gaussian。

由指数生成函数的 coefficient identity 得 RW19，重复 probes 与重合格点只改变同一 source value，不改变 distinct insertion labels 的 partitions。

在一个误差分拆中，若存在 pair，则选一份 \(D\) 用 L⁴，raw tensor 用 L²，剩下 singleton product 用 L⁴；三个 Hölder 倒数相加为一。其余 non-singleton blocks 因 \(b_a^2a^{-3}\le C_0\)、\(|b_a|\le1\) 确定有界。若无 pair，就选一份 higher block 用 L∞ 的 \(O(|b_a|^3a^{-3})\)。这准确给 RW21，不需要 raw stress 的任何 \(p>2\) 矩。

前批 \(M\) 由一个非负测试的二阶界传到统一 Schwartz seminorm 下的全部固定 moments，因此也适用于这里的 \(g_a\) smooth source family，不仅是逐个固定 \(f\)。

二阶时没有 spectator singleton，故 projected tensor 的 centered comparison 不用 \(M\)。主稿未把此特殊事实扩大到 unprojected innovation 或全部普通高阶 products。完整 ordinary hierarchy 与 subtracted hierarchy 的等价使用有限 triangular partial-pairing transform，必须一起保留所有较低响应；单独一个未知高阶响应不能借 \(q\to0\) 删除较低项。

## 6. 原 loop 的 source 次序与误差

审查重新核算了 RW24：
\[
E[(\sigma_x-m_x)e^{ic_x\sigma_x}\mid O]
=i(1-m_x^2)\sin c_x.
\]
其余条件因子模至多一，乘以 \(b_ag(ax)\) 后总计
\(O(b_a^2a^{-3})\)。没有遗漏条件源噪声与相位之间的 covariance。

原 loop 的准确矩阵 source 是 \(g_a=M_af_a\)，其 smooth extension 为
\(v_h\cdot\nabla f+O_{\mathcal S}(a^2)\)。无 \(M\) 时原 \(G\) 界给
\(\|\Psi_a(g_a)\|_2=O(|b_a|a^{-5/2})\)。
它乘 RW13 的两项得到
\[
|b_a|^3a^{-9/2}+b_a^4a^{-11/2},
\]
再加直接 conditional contact 的 \(b_a^2a^{-3}\)，正是 RW25。用同一 L² 界支付 smooth source 的 \(a^2\) 差，得到 \(|b_a|a^{-1/2}\)。每项在目标 pure power 下消失。

整个 RW26 左侧乘同一正 bounded factor，故对同一个 fixed \(Z\)，whole response vanishing 与右侧 vanishing 等价。这个推论只需该因子上下有界，不需预先证明单个 raw response bounded。

多项式时微观有限差分只作用于 spin-field 变量，deterministic \(\bar q\) 系数保持固定。利用
\[
\Phi(g)\mathcal H(\mathbf f)
=\mathcal H(g,\mathbf f)+\sum_s\bar q(g,f_s)\mathcal H(\mathbf f_{\ne s})
\]
和完整 conditional partitions，可在没有 raw stress 的 source leg 处以
\(O(b_a^2a^{-3})\) 支付所有接触。故 RW27–RW29 的归一化与 \(M\) 条件一致。

## 7. 批准范围

RW30 现在是一个具体、仍未证明的 retained-law 混合估计；回到原 loop 的误差已经支付。作者明确没有把它当成 Gibbs symmetry，也没有从 discrete odd-spin action 偷用 continuum chain rule。

批准的新增内容是 deterministic conditional quadratic factor、raw stress weighted characteristic comparison、全部 fixed-degree Bernoulli contact partitions 及对应 Ward equivalence。统一非零幅度、trace/Weyl、SCT connecting region、纯幂全实网格极限与非 Gaussian 性继续开放。没有本次发现而尚未修正的数学问题。

