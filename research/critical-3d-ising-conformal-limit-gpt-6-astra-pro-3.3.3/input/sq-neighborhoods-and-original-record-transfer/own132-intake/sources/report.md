# 同一原尺度上的分离偶环矩与完成损失时钟比较

研究单元：**Ising 3.3.3**。第132批采用 CET-v1。原始“三维临界 Ising 模型的非高斯共形标度极限”问题保持 **OPEN**。本报告在实际提交前形成；未来 CAS 与发布后全文核验只由后续真实回执记录。

本批的新增结论是：把 CMT 的分离偶环方法推进到较弱的两点函数包络，并在 SUI 已有的同一组原尺度上，同时使用初始似然矩和 proper-Q 根矩，从而把 NWA 的完成损失近似推进到**平方 Gaussian 时钟权重**。并未更换原概率律、原完成规则或尺度集。

完整数学正文见 [CET](../work/separated-cycle-moments-and-completed-clock-transfer.md)，完整非作者审查见 [NI 审稿](../work/review-separated-cycle-moments-and-completed-clock-transfer.md)，逐来源与真实形成历史见 [来源账](../input/separated-cycle-completed-clock/source-identities.json)。

## 1. 较弱包络下能支付多少根矩

固定常数 \(A_0<\infty\) 和 \(3/2<\gamma<3\)。在满足 CET3 的尺度上，原协方差对 \(|v|_\infty\le R\) 有
\[
G(v)\le A_0\lambda_R R^{-3}
 \left(\frac{R}{1+|v|_\infty}\right)^\gamma,
\]
外部有 \(G(v)\le A_0\lambda_RR^{-3}\)。零位移包含在合同内；全 Gaussian 源没有截断。

原 proper-Q 先按 \(w_aw_bw_xw_y g(abxy)/(c_RV_R^2)\) 抽全部有序物理标记，再抽 \((abxy,\varnothing)\) 两条整数 current。根质量保留正偶数边、singleton 以及相同分量的双重计数。记 \(Z_a=M_a/\lambda_R\)、\(Z_w=(M_a+M_b)/\lambda_R\)，则每个固定
\[
1\le p<p_*(\gamma)=2+\frac{2(3-\gamma)}{2\gamma-3}
\]
都有一致 \(p\) 阶矩。

证明不把随机根质量换成均值。对任意固定奇数 \(n\ge3\)，先从 RM 的真实 Q 两点访问界得到近点费用 \(C\varepsilon^{3-\gamma}\)，再以 CMT 的形式配对把分离观察点分成两条开路径和至多 \((n-1)/2\) 个偶环。分离后的矩阵可不正半定；正确使用其对称性、非负元素和 Schur 算子范数界。截断 bubble 的费用是 \(C\varepsilon^{-(2\gamma-3)}\)。

在每条样本上先吸收重复观察点的对角项，随后才取期望。所得平方尾指数为
\[
\alpha_n=
\frac{(n-2)(3-\gamma)}
 {(2\gamma-3)(n-1)/2+(3-\gamma)}.
\]
\(\alpha_n\) 随奇数 \(n\) 趋向 \(2(3-\gamma)/(2\gamma-3)\)，以严格大于 \(p-2\) 的一个固定 \(n\) 作 Tonelli 积分即可。端点 \(p=p_*\) 未证。CMT 的 \(\gamma=3/2\) 对数 bubble 与全部固定阶矩仍是另一个已付端点定理，没有在本稿中作奇异常数极限。

## 2. 两类矩确实落在同一个已有尺度集

对每个固定 \(0<\eta<1\)，SUI 的原集合 \(E_\eta\) 是既有记录尺度的 dyadic 区间并，其下对数密度至少
\[
\frac{1-\eta}{3-\eta}.
\]
SUI 的原两点包络直接使整个 \(E_\eta\) 落在 CET 的 \(\gamma=3-\eta\) 家族中。因此在**同一 \(E_\eta\)**：

- 原独立 pair 标记先验 \(p_R\) 下，初始似然 \(\xi\) 有每个固定 \(1<p_0<3/(3-\eta)\) 的矩。
- 原 proper-Q 下，\(Z_w\) 有每个固定 \(q<p_*(\eta)=2+2\eta/(3-2\eta)\) 的矩。

这不是把两个正密度集合取交。它也不说明任意给定的 Binder-collapse 家族与 \(E_\eta\) 相交，更不把两种概率测度当作同一个测度。

## 3. 原完成损失比较及平方时钟

NWA 的显式自然输入核、实际已答似然下降 \(d_j\)、原 proper stop 和普通完成最后答案全部保留。令
\[
a_j=\lambda_R^{-1}\sum_{i<j,\ i<T}w_R(z_i)
\]
为当前答案之前的累计 Gaussian 时钟。使用当前点之后的时钟需要另证；本批始终使用这个 pre-answer 量。

NWA 的完整 current 误差分成两个不交支持的有限测度，其完成后总变差为 \(e_P+e_Q\)。每部分质量至多 \(m=\varepsilon_\xi\)；已有合法 cap 时可进一步取与 \(\Lambda\varepsilon\) 的较小值。这里完整 Q 对完整 P 并不绝对连续。

固定 \(2<q<p_*(\eta)\)，取 \(K\ge1\) 使 \(E_QZ_w^q\le K\)，并令 \(D=3\cdot6^qK\)。LC 的第一次可观测时钟命中论证只在共同前缀上改变概率；OQ 的原根包含关系给 \(a_j\le6Z_w\)。故原 P 完成损失的尾至多 \(DL^{-q}\)，而 Q 误差部分真正有 \(q\) 阶时钟矩。两边分别作尾积分和有限测度 Hölder，得到
\[
\int a^r\,d|\widehat{\mathfrak L}-\mathfrak L|
 \le\left(1+\frac q{q-r}\right)
 D^{r/q}m^{1-r/q},\qquad 0\le r<q.
\]
\(r=0\) 为 \(2m\)，\(m=0\) 时两边误差测度均零。若函数还含常数权重，另加 \(2m\)。未来函数在 Q 的奇异支持上必须有固定且满足相同增长界的可测延拓；未把原 P 的未来条件律换成 Q 的未来条件律。

GN 的 \(\varepsilon\le CR^{-2/3}\) 和 SUI 的原初始矩给
\[
m\le CR^{-\beta_0},\qquad
\beta_0=\frac23(1-1/p_0).
\]
所以同一 \(E_\eta\) 上的误差以 \(R^{-\beta_0(1-r/q)}\) 收敛，常数不依赖数值 cap。每个固定 \(\eta\in(0,1)\) 都允许选择 \(q>2\)，**平方权重 \(r=2\) 已付清**。

两组参数在正文与审稿中均逐项核算：

| 原尺度集 | 固定参数 | 平方时钟误差 | 下对数密度至少 |
|---|---|---|---|
| \(E_{1/2}\) | \(p_0=7/6,\ q=12/5,\ n=9\) | \(CR^{-1/63}\) | \(1/5\) |
| \(E_{7/8}\) | \(p_0=4/3,\ q=3,\ n=9\) | \(CR^{-1/18}\) | \(1/17\) |

对每个固定 \(0\le r<4\) 和 \(0<\kappa<(4-r)/18\)，可以先固定一组 \(\eta,p_0,q\)，在其原 \(E_\eta\) 上获得 \(O(R^{-\kappa})\)。尺度集可依赖 \(r,\kappa\)；没有同一集合同时达到所有极限选择的声明，也没有 \(r=4\) 或速率端点。

## 4. 这为什么仍没有关闭原问题

比较误差变小，只说明显式统计核对某些完成损失观测的近似变好。NWA21 的原 P-completed score 项仍留在核输出中；本稿没有证明该项或整个模拟 score 趋零。核可以调用目标 current 的全概率，它还不是由一个已选原自旋产生的物理构造。

平方时钟和更高的有限矩没有自动支付 early \(\lambda_R\) 级窗口的混合、逆剩余源因子、外部条件偏置或 native positive capture。固定纯幂归一化、全实 mesh 唯一极限、全部 Schwartz 混合矩、非高斯幅度以及完整 Möbius/SCT 协变仍是原联合目标的未付部分。这里只采用已经严格证明的中间结论。

## 5. 完整审查、来源与实际接续

CET 主稿由本会话 root 独立形成。原主稿 375 LF 与来源账 793 LF 于 15:25:55 UTC 完成冻结后全文读回，才交给 NI。NI 在 15:26:24 UTC 首次实际取得新证明，完整审查 CET1–34、全部未编号推导、两组参数、限序和范围。其主审 115 LF 与元数据 805 LF 实际冻结、远端核同并全文读回后交付。root 于 15:42:06 UTC 实际取回，完整阅读全部 920 LF / 61666 B，重取两作者件确认原串不变，于 **15:42:44 UTC 接受无修改 PASS：必修0、未决0、数学修补0**。

这是一个新的完整非作者审查，祖先新增票为零。NI 的 QOM/QBT/CD 作者及 SUI/CQT 旧审者角色，root 的 CMT/SUI/CQT 作者及 NWA 旧审者角色均保留。CMT/RUI/CRB/QOM 的已付内容、LC 的原停止命中、OQ 的原根包含、NWA 的完整误差分解、FE/CQT 的真实临界记录合同分别归属；没有继承别人未亲读的来源范围。

新鲜接续快照为实际 main 1fb99908b04c69c68ff083776abdfa4c26db736d、tree 3f27cfa40fcdfc1e285e91328f964ab8b4983c03，完整 16193 项。28 个所用既有路径保持原 blob。后到的 own SRP 报告与三导航插入已全文阅读作接续背景；其完整证明和旧审者身份没有计作本会话的新阅读或新票。peer334 HC 与 peer P53 在此仅为导航，未成为 CET 数学前提。最终写入前仍刷新实际父树，以完整叶比较保护所有未声明内容。

本批保留四件冻结原稿、两件 canonical、来源账与 [第131批实际发布回执](../input/publication-batch131.json)。所有操作限于 GitHub 与 root 自写的文字、身份及树管理；未运行数学程序、模拟、枚举、符号工具、received helper、shell 或文件系统操作。其他 unit 只读。原目标 **OPEN**。
