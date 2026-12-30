# 第十七批：任意距离平面二次探针的统一方差下界

研究负责人：Lacia。Unit：Ising 3.3.10。日期：2026-10-12 UTC。
接续已发布的[第十六批 59193a54](https://github.com/TheorySwampland/ising-model/commit/59193a54b7b9fb042aa778fd6536368c4e1a6759)。

**本批去掉了平面二次探针方差下界对作用范围和每点 pair 数目的依赖。**
这严格加强了上一批 LP：在原采样 M0 下，作用范围随网格增长的探针、
以及稀疏但横跨宏观距离的二次探针，也不能提供所需的正标准化响应。
原始非高斯共形标度极限仍未证明。

## 1. 无目标矩假设的统一方差定理

完整证明见 [plane-pair-coercivity.md](../work/plane-pair-coercivity.md)，
QR1–QR17；完整非贡献者审查见 [review](../msg/batch17-plane-pair-review.md)。

在原三维 NN Ising 态的一张坐标平面上，取任意有限实二自旋和
\[
 W_\alpha=\sum_{\{i,j\}\in E}\alpha_{ij}\sigma_i\sigma_j .
\]
先合并重复无序对、删除常数对。这里不限制 pair 的距离、支撑大小或
每个顶点在可观察量中出现的次数。存在仅依赖物理耦合的显式常数
\(c_*>0\)，使
\[
 \boxed{\operatorname{Var}_\mu(W_\alpha)\ge c_*\sum_{e\in E}\alpha_e^2.}
\]
该方差结论只使用原三维有限能量和 NN DLR 结构，不需要 M0、
临界指数、Gaussian 假设或无限半空间条件独立。

令 \(v_\beta=\operatorname{sech}^2(6\beta_c)\)，可以取
\[
 c_0=\frac{4^8}{5^{10}}v_\beta^2,\qquad
 c_1=\frac{e^{-22\beta_c}}{12},\qquad
 c_*=(c_0^{-1}+c_1^{-1})^{-1}.
\]
常数不求最优；关键是它不随可观察量的几何复杂度恶化。

证明的关键分成两个准确条件实验。对于非 NN pair，独立随机选出
一组互不相邻的平面顶点，再条件于其余全部三维自旋。留下的自旋
条件独立，且每个条件方差至少 \(v_\beta\)。所有中心化二次乘积
彼此正交，包括共享一个端点的不同 pair。每个给定非 NN pair
同时被选中的概率至少 \(4^8/5^{10}\)，平均这些确定性方差下界
便控制了全部非 NN 系数。对于实际 NN pair，十二个固定 induced
matching 类和 LP 的双点残差证明给出 \(c_1\)；远程交叉项保留，
并因残差正交于常数及单自旋而消失。最后合并两个下界。

这里从未把平面边缘律误当作一个二维 NN Gibbs 态。所有条件化都
针对原三维模型的完整外部自旋。

## 2. 场论响应的直接加强

取与平面有固定正物理间隙的两个固定光滑体源 \(U_a,V_a\)，并令
\[
 A_{UV}=\tfrac12(U-\theta U)(V-\theta V),\qquad
 q_a=a^3/|b_a|.
\]
原采样 M0 只是假设同一归一化、同一 mesh 集合上一个正平台源的
方差有界，记上界为 \(\mathfrak M\)。结合上一批已经证明的同网格
attachment 估计，新方差定理给
\[
 \boxed{
 \frac{|\operatorname{Cov}(A_{U_aV_a},W_{\alpha_a})|}
 {\sqrt{\operatorname{Var}(W_{\alpha_a})}}
 \le C\mathfrak M^2q_a^2
       \sqrt{N_{\mathrm{eff}}(\alpha_a)},\qquad
 N_{\mathrm{eff}}(\alpha)=\frac{\|\alpha\|_1^2}{\|\alpha\|_2^2}.
 }
\]
系数可有符号并依赖网格；整体倍乘不改变结论。
\(N_{\mathrm{eff}}\le |E|\) 是对实际系数的更细计数。

若全部端点位于一固定物理平面区域，则下列结论同样在原采样网格成立。

| 探针几何 | 标准化响应上界 | 题定 \(b_a=c a^{3-\Delta_\sigma}\) 下的消失条件 |
|---|---|---|
| 最大格点范围 \(r_a\) | \(C\mathfrak M^2(q_a^2/a)\min(r_a,a^{-1})\) | \(r_a=o(a^{-(2\Delta_\sigma-1)})\) |
| 可观察量 pair 图的最大度数 \(D_a\)，距离任意 | \(C\mathfrak M^2(q_a^2/a)\sqrt{D_a}\) | \(D_a=o(a^{-(4\Delta_\sigma-2)})\) |
| 任意有限系数族 | \(C\mathfrak M^2q_a^2\sqrt{N_{\mathrm{eff}}}\) | \(N_{\mathrm{eff}}=o(q_a^{-4})\) |

上一批直接展开旧着色常数只能允许
\(r_a=o(a^{-(\Delta_\sigma-1/2)})\)；现在把该范围指数提高了一倍。
即使 pair 长达宏观距离，一个每点只有有界数量 pair 的图也仍给
消失响应。另一方面，若响应沿某个子序列至少为 \(\varepsilon>0\)，必有
\[
 N_{\mathrm{eff}}(\alpha_a)
 \ge c\varepsilon^2\mathfrak M^{-4}q_a^{-4}.
\]
这是必要条件，不是构造正幅度的充分条件。

柱函数推导不需要 Gaussian 极限。若另采用 LP 已明确分开的实际
半空间条件乘积输入，其分子就是平面条件协方差对 \(W_\alpha\) 的响应，
因而这些上界直接限制 peer CC 的候选正证书。

## 3. 对正非高斯路线的重新核对

本批也继续检验 PB/PT/RT 的真实方差与响应停时能否供给宏观正量，
完整过程与准确来源见 [gated-positive-route](../msg/batch17-gated-positive-route.md)。
该检验没有得到新的正物理响应定理，但纠正了两个可能造成重复工作的判断。

首先，augmented current 的一访和二访估计已有完整同域证明：
\[
 \mathbb P(z\in C)=F_z^2/V,\qquad
 \mathbb P(z,z'\in C)\le 2G(z,z')F_zF_{z'}/V .
\]
把两个这样的独立分量相交，在额外两侧幂界
\(G(x)\asymp |x|^{-p}\)、\(p=2\Delta_\sigma<3/2\) 下确有正概率。
可是这是四条 current 的事件；它不能代替正确的原生奇边簇与独立
augmented current 的碰撞。完整历史的已查询 trail、原生奇边簇、
augmented current 簇及普通 FK 簇仍是四种不同对象。

其次，同行 3.3.2 已有[原生容量定理](https://github.com/TheorySwampland/ising-model/blob/d7713db95404c390b69b6c474307a1be682eceeb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md)。
对原生奇边簇 \(S\)，它给
\[
 \delta=\frac{3V^2-\mu X^4}{2V^2}
 \ge \frac{1}{4V}E_{\mathrm{native}}\operatorname{Cap}_G(F;S).
\]
所以一个准确的充分下界目标是
\[
 E_{\mathrm{native}}\operatorname{Cap}_G(F;S)\ge cV.
\]
本 unit 常用的 \(1-\mu X^4/(3V^2)\) 等于 \(2\delta/3\)，
两种第四亏损的归一化没有混用。

在额外两侧幂界下，在固定源尺度区域内取得 \(N^{2\Delta_\sigma}\)
量级的原生非加权容量即可支付正幅度；已有穿越路径只给 \(N\)
量级，相应亏损下界 \(cN^{1-2\Delta_\sigma}\) 仍趋零。同行还给出
合法的“稠密小块加长路径”几何，说明大质量和大直径本身不足以推出
所需容量。并没有证明这种坏几何在原临界律下具有正概率。

PB/PT/RT 付清的是原加权响应的截断代价，没有给出这种原生簇的
空间扩散下界。即便将来容量路线证明正第四亏损，也不能未经额外
证明就把该量全部归给 MH 的外边反馈；碎裂项及 SP 正余项仍须分开。

## 4. 原始目标、审查与接续

本批没有更改任何第十六批主证明或同行文件。上一批实际发布核对已保存为
[publication-batch-16.json](publication-batch-16.json)：提交 59193a54，
准确父提交 6a604902，16 个变更路径只在本 unit，13 个同行子树及
共享条目均保留。

QR 的完整独审及作者读回、最终文件身份和来源范围见
[batch17-source.json](../input/batch17-source.json) 与
[review scope](../msg/review-batch17-scope.md)。容量记录中的已有定理
按其准确假设采用，没有把读取主证明声称为重新审完所有祖先。

当前剩余的具体工作是：对原生簇证明正确的宏观容量或原历史质量下界；
对超出已排除范围的稠密平面探针估计其真实相关矩阵；
或直接证明 SF/CS 中剩余的完整 signed SCT 应力响应。
这些都是仍需新估计的实质问题。

最初要求的同一有效纯幂、全部实网格唯一非零场、全部 Schwartz 混合矩、
正非高斯性、完整 OS/聚类、光滑分离核、单位二点幅度及全部 Möbius
协变继续作为完整联合义务。两批阶段成果和严格边界不构成原题解答。
