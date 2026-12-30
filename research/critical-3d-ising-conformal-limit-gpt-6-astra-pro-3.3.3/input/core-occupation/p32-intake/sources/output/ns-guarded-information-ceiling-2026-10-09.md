# P32：协方差保护阶段的完整信息上界与尾部超越量

**Ising 3.3.1。原始三维临界 Ising 非高斯共形标度极限仍未解决，O1–O5 全部开放。** 本批得到同一原模型观察阶段的完整累计信息上界：核心和尾项在每个固定实数尺度下均有限；在原有明确 H 假设族上，总成本至多按普通协方差尺度的对数增长。仍未得到排除高斯化所需的更小增长率。

## 发布状态

<!-- P32_PUBLICATION_START -->
**内容已发布并逐文件精确回读。** 提交 [1fecd89](https://github.com/TheorySwampland/ising-model/commit/1fecd89b276024269a5c27dbcda86453a2d48744)，实际父提交 `1234c931550c853691e306f335d25ef4360f3d4b`，提交时间 2026-10-09T02:11:14Z。完整 tree `81fed7003c3979e697a5c99c4170abd85affa16c`，本 unit tree `1fa89074c92d196d5f5022e8b7c9699a6f37f565`。

在 2026-10-09 02:11:54 UTC，全部 18 个变更文件（13 个新增、5 个现有）均已从该不可变提交回读，文本及 blob 身份逐项一致。完整父子 tree 差异与声明集合完全相同；0 个本 unit 以外改动，0 个删除。非强制 expected-head 更新成功；保留了自 P31 回执以来其他 unit 的 172 处文件变化。全部 1,268 个本 unit 文件与该提交一致，重新打包为零差异。

GI、TP 和非作者审稿的固定字节在发布中完整保留。这里仅记载已经发生的内容发布与回读；本回执自身的后续提交、身份和回读不预先宣称完成。
<!-- P32_PUBLICATION_END -->

## 1. 原目标、远端衔接与研究范围

原始题面要求一个固定指数 \(\Delta_\sigma\in(1/2,1)\) 和一个固定正幅度，使三维最近邻临界自由 Ising 自旋沿全部实数细网格收敛为唯一实温和场，所有 Schwartz 混合矩同时收敛；同一个场还要非高斯，满足完整 OS 与聚类，并有光滑分离点相关函数及包括特殊共形变换在内的 Möbius 协变。纯幂、全尺度唯一性、非高斯幅度和共形性都是待证结论。[当前计划](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/research-plan.json)没有将其中任何一项记为完成。

P31 的[内容 b30254c](https://github.com/TheorySwampland/ising-model/commit/b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9)和[回执 59a1981](https://github.com/TheorySwampland/ising-model/commit/59a19812091cadd7a1271cf4684dc5d2b54e2bd5)均已发布并逐文件回读。本批基线及 02:07:00 UTC 写入前只读复查的 main 均为 1234c931550c853691e306f335d25ef4360f3d4b，完整 tree 为 21388647015c1a4a3ca0147616c6c7c677d0d123，本 unit tree 为 8a14120a2eedbc64e9e14c445e13d4486c7a5026。全部 1,255 个本 unit 文件与 P31 回执及远端完全一致，没有假定旧会话另有未发布成果。

本批的主定理始终使用原 NS 查询律和 P31 的同一个 CR 观察 \(\nu\)，没有改换 source、目标先验或成功事件。其他 unit 仍只读，单位编号不构成证据等级。[十三 unit 地图](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/continuation-frontier-p26-2026-10-08.md)与本批的[有界 peer 导航](../input/peer-audits/p32-bounded-peer-navigation.md.txt)、[读取范围](../input/peer-audits/p32-bounded-peer-navigation.json)区分摘要、正文与 primary 的不同阅读深度；导航中的新定理没有自动成为本批前提。

## 2. GI：把终点似然控制为初始标记的函数

[GI 完整证明](../work/ns-covariance-guarded-information-bound.md)使用原 full-Gaussian 四标记概率 \(P\)、proper 第一色有限测度 \(N_1\)，以及原初始测度 \(\Gamma=\xi P_U\)。它们的总质量为
\[
N_1(1)=\Gamma(1)=c=3-2\delta.
\]
固定标记后的条件似然是 \(R_1/\xi\)，并非 \(R_1\) 或 \(R_1/c\)。

对实际剩余图 \(H\)、任何可行源 \(S\) 与仍连通的目标 \(x,y\)，GKS 的两个方向分别给出
\[
g_H(S\triangle xy)\ge g_H(S)G_H(x,y),
\qquad
g_H(S)\ge g_H(S\triangle xy)G_H(x,y).
\]
因此
\[
\boxed{
G_H(x,y)\le
\frac{g_H(S\triangle xy)}{g_H(S)}
\le G_H(x,y)^{-1}.}
\]
第二个方向只需把 GKS 的两个单项式改成 \(S\triangle xy\) 与 \(xy\)；没有引入新的相关不等式假设。

CR 的保护规则在答案前检查删除该边后的普通相关，所以全部被观察的前缀，包括真正引起首次跨越的最后一个答案之后，仍满足
\[
G_{H_k}(x,y)\ge\rho G_0(x,y).
\]
将两式组合得到
\[
\boxed{
\rho\le R_{1,k\wedge\nu}
\le B_{xy}:=\frac1{\rho G_0(x,y)^2}.}
\]
这个上界随原始目标标记和物理尺度变化，可以大于跨越阈值 \(\Lambda\)，但不再随查询次数、晚期源点数或终端绕行长度变化。它没有给每个源配分函数一个统一正下界。

GI 更一般地适用于同一原记录的合法观察 \(\sigma\le T\)，只要其终点实际协方差仍满足这个保护条件。用于本批结论的 \(\sigma\) 恰为已经证明过的 CR \(\nu\)。

## 3. 完整累计成本在每个固定尺度下有限

同一原 Bernoulli 信息链的实际成本是
\[
\mathcal C_A^\sigma
=E_P\mathbf1_A\sum_{k<\sigma}
R_{1,k}\,d_{\rm Ber}(\widehat p_{1,k}\Vert p_{1,k}).
\]
由 proper 停止密度与上面的界，
\[
\boxed{
\mathcal C_A^\sigma
\le\int_A\log(B_{xy}/\xi)\,d\Gamma
\le\int_A\log B_{xy}\,d\Gamma<\infty.}
\]

最后一个有限性不是额外假设。原初始四源密度准确为
\[
\Gamma(a,b,x,y)
=\frac{w_aw_bw_xw_y}{V^2}
g_0(a\triangle b\triangle x\triangle y).
\]
其自旋相关在 \([0,1]\) 中；原格路径 GKS 给
\(G_0(x,y)\ge t^{|x-y|_1}\)，\(t=\tanh\beta_c\)。Gaussian 权重可积其距离，因此上面的标记对数积分有限。证明先完成这一步，再展开终点熵减初始熵，避免两个无限量相减。全过程不需要 \(E\tau<\infty\)。

这支付了 P31 以前尚未建立的**完整阶段可积性**。CR 分解中的普通部分、附件放大、实际源加权核心与完整尾项都是非负部分，现在每项在固定 \(R\) 下都有限。旧的未受协方差保护的整段信息不在该结论范围内。

## 4. 正常完成分支降低尺度项系数

[UF](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-normal-completion-information-budget.md)给的是旧原终点事件 \(E^c\) 上的测度
\[
N_1|_{E^c}=zP,\qquad0\le z\le1.
\]
把这份已经构成的子测度投影到 \(\sigma\)，其密度 \(f_\sigma\) 仍至多一。剩余正子测度是旧成功 \(E\) 的投影，其初始边缘 \(\Gamma_E\) 总质量为
\[
m=2-2\delta+l\le2
\quad(0<\delta\le1/2).
\]
这里没有把未来 \(E\) 告知观察，也没有把 UF 的结论套在 CR 的新 failure 上。

用 \(f\log r\le r/e\)、\(1\le\xi\le B_{xy}\)，GI 得到
\[
\boxed{
\mathcal C_A^\sigma
\le m_A\log(1/\rho)
+2\int_A\log(1/G_0(x,y))\,d\Gamma_E
+\Gamma(A)/e,}
\qquad m_A=\Gamma_E(A).
\]
因此承担尺度对数的质量是旧成功质量 \(m_A\)，而非整个第一色质量 \(\Gamma(A)\)。

## 5. 同一 H 假设族上的对数上界与晚期矩

完整阅读并复用的 [IM](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/initial-gaussian-source-response.md)在原有明确 H 包络上证明
\[
G_0(x,y)\ge
c_H\frac{\Theta_R}{R^3}
\exp\!\left(-C_H\frac{|x-y|_1}{R}\right),
\qquad \Theta_R=(G_0*w_R)(0).
\]
这个下界只用于原未删格点 \(G_0\)，没有移植到自适应剩余图。

四点 Wick 上界逐配对求和后，\(\Gamma\) 的每个单标记边缘至多为原 Gaussian pair 边缘的三倍。因此 \(|x-y|/R\) 的一阶及所有固定指数矩均可积，常数不随尺度增长。令
\[
\mathsf S_R=\log\!\left(2+\frac{R^3}{\Theta_R}\right),
\]
便得到本批完整上界
\[
\boxed{
\mathcal C_A^\sigma
\le2m_A\mathsf S_R+m_A\log(1/\rho)+C_H.}
\]
特别地，对全部标记，
\[
\boxed{
\mathcal C^\nu
\le4\mathsf S_R+2\log(1/\rho)+C_H.}
\]

同一个路径上的标记上界还真正给出所有 \(p>1\) 的**晚期停止矩**
\[
\boxed{
E_P R_{1,\sigma}^{p}
\le C_{H,p}\rho^{1-p}
\left(\frac{R^3}{\Theta_R}\right)^{2(p-1)}.}
\]
尺度损失完整保留。这些矩来自刚证明的实际协方差保护，没有把 IM 的双标记初始矩误写为四标记晚时矩，也没有宣称未缩放似然具有全尺度统一 \(L^p\) 界。

## 6. TP：一次终端超越量取代累计尾部的不确定性

[TP 完整证明](../work/ns-rare-answer-tail-information.md)仍使用同一个 CR \(\nu\)。对联合系数
\[
\alpha_k=\min\{2\ell_k\log(1/t),\,C(p_k)\}
\]
的尾项 \(\alpha_k>K>2\log2\)，原较小的奇偶答案概率满足
\(\min(p_k,1-p_k)<e^{-K/2}\)。稀有与常见答案都按原查询前的 \(p_k\) 判定。

TP 在 \(z\log z\) 超过 \(\Lambda\) 后作凸切线延伸，将实际 tail 精确分成三个非负部分：
\[
\mathcal T_A(K)
=\mathcal J_A(K)+\Omega_{A,\mathrm{rare}}(K)
+\Omega_{A,\mathrm{common}}(K).
\]
Proper 密度的凸势望远镜和给
\[
\mathcal J_A(K)\le\Gamma(A)(1+\log\Lambda).
\]
由于真正的首次跨越只可能有一个最后答案，常见答案引起的超越量满足
\[
\boxed{\Omega_{A,\mathrm{common}}(K)\le2\Gamma(A)e^{-K}.}
\]
这没有把每步小概率乘以一个未经证明有限的查询次数。

反向 GKS 的标记上界进一步给
\[
\boxed{
\Omega_{A,\mathrm{rare}}(K)
\le\int_A
\left[\log\frac1{\rho\Lambda G_0(x,y)^2}\right]_+d\Gamma
<\infty.}
\]
因此通过这份尾项分解也证明实际 tail 有限，无须终端绕行长度的一阶矩。原 v1 中这个可积性缺口由 v2 明确补上；v1 的旧来源范围没有被改写。TP 与 GI 共享 root 的反向 GKS 推导，TP 的凸势及稀有/常见分解由 native 推导；二者不被当成两份独立证据。

在 \(\Lambda=\delta^{-\theta}\)、\(K=\delta^{-(1-\theta)}\) 且 \(\delta\) 足够小时，常见答案项很小，但 \(\mathcal J_A\) 仍可能与 \(\log(1/\delta)\) 同阶，稀有答案项的标记上界也未被证明具有所需的小量率。

## 7. 现在剩下的确切比较

结合 P31 的必要下界与本批 GI 完整上界，在同一 H 假设族、原成功初始区域有固定正质量时，
\[
\boxed{
\theta n_A\log(1/\delta_R)-O(1)
\le
\mathcal C_{A,\mathrm{core}}^{\nu_R,\le K_R}
+\mathcal C_{A,\mathrm{tail}}^{\nu_R,>K_R}
\le
2m_A\mathsf S_R+m_A\log(1/\rho)+C_H.}
\]
\(n_A\) 是 CR 新跨越的源质量；\(m_A\) 是旧成功的初始源质量，两者没有混为同一个量。实际核心的源、图、附件因子和随目标及历史变化的求和权重完整保留。

当前右端不会自动小于左端。本批证明了完整均值的有限上界和明确尺度率，却没有证明
\[
\mathcal C_{\mathrm{core}}+\mathcal C_{\mathrm{tail}}
=o(\log(1/\delta_R)).
\]
进一步推进需要缩小这两个实际成本，或证明一个足以产生矛盾的更尖锐关系。已有结果仍容许缺口随尺度变小，不能据此宣布非高斯幅度、场极限或共形性成立。

固定 \(L\) 的平面细熵挑战者保持原 \(q\)、未归一化 dense 子测度及全部 overflow。本批[插入计算](../input/peer-audits/p32-plane-count-insertion-audit.md.txt)与[作者读取记录](../input/peer-audits/p32-plane-count-insertion-audit.json)仅归档为有界作者尝试：完整原参考律的一侧 count 插入比较仍留下 singleton-normalizer 和 factorial 成本，没有得到细分箱 KL 的次对数支付。它没有列入 GI/TP 的独立 PASS，也没有新增已采用的熵结论。

## 8. 审稿、来源与装配核验

[完整独立审稿](../work/review-p32-guarded-information.md)及其[精确身份记录](../input/peer-audits/p32-proof-review.json)分别绑定 GI 和 TP 的全部最终证明。作者侧检查不计为独立审稿。GI 没有数学修订；TP 最后只修正两个乘积排版，并明确代入尺度阈值时须满足 \(K>2\log2\)。

[GI 来源](../input/sources/ns-covariance-guarded-information-bound.json)、[TP 来源](../input/sources/ns-rare-answer-tail-information.json)和[本批总记录](../input/sources/p32-guarded-information-ceiling.json)保留完整阅读、既有阅读复用和未新审 primary 的不同范围。IM 全文和既有源/审稿记录已由独立审阅者实际检查；其 H 家族、未删格点及双标记对象的限制完整保留。此次没有新增未经全文核查的 peer 定理或外部 primary 假设。

这两份证明没有数值实验、图枚举或模拟程序。文件、链接、来源 pin 和计划依赖的装配检查与上述数学判断分别记录。其他 unit 文件不在写入范围内，提交始终从实际最新父 tree 只更新本 unit，并使用非强制 expected-head 检查。

<!-- P32_VALIDATION_START -->
已实际运行本 unit 的完整装配检查，结果通过：1,268 个索引文件、112 条当前记录、231 条 claim、64 条 source；748 条当前来源依赖路径与 743 个 blob pin；2,992 条本地 Markdown 链接，494 个 Markdown 文件；645 条声明依赖边、822 条路径引用。13 个负对照按预期拦截，10 组共 46 个恢复对象的精确字节一致。

这些检查只核验声明的元数据、依赖、文件、链接及固定字节，不证明数学命题，也不宣称依赖声明天然完备。数学审稿和实际远端提交／回读另外记录。
<!-- P32_VALIDATION_END -->

