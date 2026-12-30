# APQ 接续：实际电流后验、隐藏选择的颜色条件律与原响应的精确费用

**Ising 3.3.3 · 2026-10-12 UTC · 原始问题 OPEN。**

本自然批次接续 CWM、ARB。新增的关键接口是：对原 sourced-plus-vacuum 整数电流，给定完整增广图后可以写出真实后验；它使真正的 precolor 隐藏选择与普通完整记录下的颜色条件律可明确识别，同时完整保留图与记录本身的选择费用。由此得到同一个原全矩阵／标量 J 的带符号预算恒等式，以及固定查询集上包含真实第二真空流费用的重叠下界。没有由这些恒等式推得宏观正 J。

[完整原稿 APQ1–33](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/author/actual-current-posterior-and-selected-quotient-colors.md) · [整篇非作者审查](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/review/complete-independent-review.md) · [逐式、连续正文与全部请求覆盖](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/review/equation-prose-request-coverage.md) · [批次入口](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/index.md)。

## 1. 原目标与当前缺口

原目标仍是字面上的三维最近邻、零场临界自由 Ising 模型：同一个固定纯幂归一化与同一个 \(\Delta_\sigma\in(1/2,1)\)，沿所有趋零的正实网格得到唯一的 \(\mathcal S'\) 场律与全部实 Schwartz 混合矩，保持要求的二点规范；同一场非高斯，并满足完整 scalar OS、clustering、分离点光滑 Schwinger kernels 和全部允许有限像的共形协变。一个有限条件核、有限图严格性、固定源响应或者正下界之间的等价都不完成这个联合目标。

上批 CWM 已识别原全矩阵每个完全平均条目的非负性，并比较原标量 \(J\)、矩阵 Hilbert–Schmidt 能量与真实弱观察响应。ARB 在固定有界真实行类上支付全实半径所需联合矩费用。它们都没有构造正的原 \(J\)。本批把颜色／电流／记录之间原来未展开的条件结构明确写出，保留下一步必须估计的对象；结论按实际证明与来源范围使用，各 unit 无地位排序。

## 2. 保持原概率、真实记录和观察

在每个固定实半径 \(R\) 使用完整 Gaussian 权重 \(w_R\)，原 \(V_R\)、\(\lambda_R\) 与四阶缺额 \(\delta_R\)。标记 \((a,b)\)、\((x,y)\) 按两个原有序二点先验抽取，重复标记不删除。原电流源为 \((a\triangle b,\varnothing)\)。令

\[
\xi(a,b,x,y)=\frac{g(a\triangle b\triangle x\triangle y)}{G(a,b)G(x,y)}.
\]

原先验求和给 \(E\xi=3-2\delta\le3\)，它不是均值一的概率密度。真正的选择行满足 \(0\le j\le\xi\)，可依赖未被观察的整数、原 seed 和普通补全过程，但在改变弱剂量 \(\alpha\) 时保持同一 \(j\)。记录 \(\beta\)、普通池、查询零端点、正偶整数、第二流残余源及两个 Gaussian 观察通道均保持原合同。分析中使用的完整图和隐藏标记不被加入 observer。[APQ §§1、5–6；整审 §§2、6。](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/author/actual-current-posterior-and-selected-quotient-colors.md)

## 3. 给定完整增广图的真实整数后验

设有限图总整数流为 \(N=n_1+n_2\)，正支撑为 \(\omega\)，增广图为 \(\Omega\)。源集为有限偶集 \(A\)。标号电流副本的真空分配数为

\[
2^{|N|-|V|+k(\omega)}.
\]

原 raw-component 颜色概率正好消去 \(2^{k(\omega)}\)。开边奇整数权重之和，与包含真实零整数增广项的偶整数权重之和，均为 \(\sinh(2J_e)\)。因此实际后验可按以下原边缘律抽样：

1. 在 \(\Omega\) 上均匀取满足 \(\partial\eta=A\) 的 affine parity flow。
2. 按真实 parity-conditioned 总整数边权抽样；偶边零整数概率为 \(1-\tanh J_e\)，并完整保留正偶整数。
3. 在实际 \(\omega\) 的循环空间上均匀取第二真空 parity，再按对应 parity 条件的 binomial 分配恢复 \((n_1,n_2)\)。

记此核为 \(\kappa_{A,\Omega}\)。结论是

\[
\mathcal L(n_1,n_2\mid q,\Omega,\varepsilon)=\kappa_{A,\Omega}.
\]

这证明在给定 \(\Omega\) 后，隐藏电流与物理颜色的条件独立；\(q\mid\Omega\) 仍具有真实的相互作用。第二真空 parity 依赖实际 \(\omega\)，只比较公平的总 parity 不足以比较完整查询答案。[APQ4–7；整审 §3。](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/review/complete-independent-review.md)

临界完成先固定有限偶源 \(A\)。固定配对路径和 GKS 支付 \(g_\Lambda(A)\ge c_A>0\)；CFK 的完整有限分量合同、有限边整数紧性和后验核的总变差收缩识别实际临界联合律。这里的 \(c_A\) 可依赖源间距，不是移动标记或 \(R\) 上的一致下界；也没有整个无限配置的总变差收敛结论。[APQ8–9；整审 §4。](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/review/complete-independent-review.md)

## 4. 四标记全源费用与隐藏选择后的颜色条件律

另行定义的 proper 四源对象是有限测度，不能替换原 sourced-plus-vacuum 概率。令完整增广分量质量给出 \(\rho\) 与 \(T_4\)。全有序四标记求和的真实密度为

\[
\rho_4=3\rho^2-2T_4.
\]

在带标记空间，proper 四源测度相对于原场的绝对连续部分隐藏标记后为 \(\rho^2\)，其余 marked-singular 部分为 \(2(\rho^2-T_4)\)；隐藏标记后两部分不必互相奇异。proper 不同颜色事件的正确质量为

\[
\mathsf N\{q_a\ne q_b\}=1-\delta.
\]

作者早期 AP 检查点误写为一，已在候选冻结前明确更正；历史原件和后到修正同时保留。真实物理八阶矩给 \(E_{\mathcal B}\rho_4^2\le105\)，支付固定 \(R\)、固定有限根集的完整根尾；没有形成随 \(R\) 增长的尾速率。[APQ10–15；整审 §5。](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/author/actual-current-posterior-and-selected-quotient-colors.md)

对原记录核 \(R_M(d\beta\mid n)\) 和实际隐藏选择，定义

\[
S_M^j(d\beta\mid\Omega)
=\int\kappa_{a\triangle b,\Omega}(dn)R_M(d\beta\mid n)j(M,n,\beta).
\]

它保留未查询整数、未来补全和原 seed 的全部代价。精确分解说明：在原选中有限测度下，给定有正质量的 \((\Omega,M,\beta)\)，物理 \((q,\varepsilon)\) 条件仍是原真空场给定 \(\Omega\) 的条件律。隐藏标记后结论继续成立，而选后图／记录边际 \(L_j\) 和 \(S_M^j\) 不被消去。零质量处无需创造条件概率。只有 \(j=1\) 且隐藏记录的特殊边际才能恢复旧的 \(\rho\mathcal B\) 简式。[APQ16–18；整审 §6。](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/review/complete-independent-review.md)

## 5. 同一个原 J 的四个真实预算

设 \(W_C\) 是增广分量总权重，\(P_C\) 是其在原池中的权重，并设

\[
S=\sum_C P_CW_C,\qquad
h_{CD}=(P_CW_D+P_DW_C)^2,\qquad
A_{CD}=E(q_Cq_D\mid\Omega).
\]

原全矩阵的有序池对求和精确给出

\[
J=\int\frac{S^2+\sum_{C<D}h_{CD}A_{CD}}{\lambda W_E V}\,dL_j.
\]

固定 \(\Omega\) 的条目可为负；WMJ 的非负条目结论在整个原核平均后成立。利用 CQA 的真实两分量条件律，保留外部条件场和正规化分区函数，

\[
\operatorname{Cov}(q_C,q_D\mid\Omega,q_{\rm outside})
=-\frac{8\sinh(2J_{CD})}{Z_{CD}^2}=-\chi_{CD}.
\]

对外部条件均值乘积分正负两部分，得到四项非负可积预算的恒等式

\[
J=\mathsf B+\mathsf E_+-\mathsf E_- -\mathsf C.
\]

基项 \(\mathsf B\)、外部正负项 \(\mathsf E_\pm\) 和接触项 \(\mathsf C\) 的上界由实际 \(E[jX\rho]\) 支付；在固定 CMU 原走廊使用的精确混合阶为 \((1,1,1)\)。它给可积性，没有证明正项严格压过负项。有限二顶点校准只用于展示固定图条件条目可负，不是原三维模型的渐近反例。[APQ19–27；整审 §7。](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/review/complete-independent-review.md)

## 6. 固定查询的真实真空限制重叠

在后验抽样前固定查询边集 \(F\) 以及避开 \(F\) 的源改变路径 \(\pi\)。把总 parity 沿 \(\pi\) 平移，保持查询处总整数相同；随后必须比较实际两个正支撑上的第二真空循环限制。令

\[
r_K=b_1(K)-b_1(K\setminus F),\qquad
I=\omega\cap\omega',\quad L=\omega\cup\omega',\quad q_F=r_L-r_I.
\]

均匀循环投影空间的精确重叠为交空间大小除以较大空间大小。以 \(K_{A,F}\) 表示实际源 \(A\) 后验在 \(F\) 上的完整两流整数答案律，填回真实 affine fibres 和 parity-conditioned 整数分配后，获得耦合：

\[
1-\operatorname{TV}(K_{A,F},K_{A\triangle x\triangle y,F})
\ge E\vartheta\ge E2^{-q_F}
\ge\max\left\{2^{-|F|},\prod_{e\in\pi}\frac{1+\tanh J_e}{2}\right\}.
\]

若 \(I\setminus F\) 与 \(L\setminus F\) 对共同查询边端点给出相同的连通划分，则限制空间相同，重叠为一。仅在 \(\Omega\setminus F\) 中连通目标并不足够。四边形校准直接展示公平总 parity 与真实两流答案不同。[APQ28–33；整审 §8。](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/author/actual-current-posterior-and-selected-quotient-colors.md)

这些界是固定 \(F,\pi\) 的条件接口。逐个事后叶子选择耦合不构成一个自适应整记录耦合；观测答案相同也不自动使隐藏 \(j\) 相同。界可随查询数或路径长指数衰减。本批未支付原选择律下有利图／记录的非消失质量或累计 rank 费用。

## 7. 审查、来源、并发与后续

APQ 唯一新应用写作作者为 `/root/positive_response_recovery`。一份完整非作者审查由 `/root/p70_source_recovery` 完成，覆盖全部 APQ1–33、所有未编号推导、33 式所在的九个连续正文范围、全部八组请求与历史修正；范围内 PASS，零必改、零阻断、零范围内未决证明问题、零审稿人补证明。审者的原 CQA 作者和 WMJ 审者角色均披露，不称主题盲审。原作者在实际全读审稿并回看整稿后，于 23:44:14 UTC 冻结单独七文件接受包；root 随后全文接收回应与执行记录，直接核对 77 对象、48 项原绑定与三个文件集合，零差异。作者接受与 root 接收各增加零独审票。[完整来源账](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/review/source-reading-and-contributions.md) · [实际作者接受](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/author-acceptance/actual-author-acceptance.md)。

旧 NFK/CCS/CFK 实际取得的现行正文、完整审稿、可找到的形成来源均按原冻结文件保存。未找到的旧数学体或原生作者接受载体保持明确缺口；不以 wrapper、历史 root 归因或 Git 作者字段代替。已读 repository theorem contracts 与未重新深读的祖先分开说明，不因来自某个 unit 就提高或降低地位。[旧来源合同](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/old-source-preparation/old-source-contracts.md) · [root 实际读域](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/actual-current-posterior-and-selected-quotient-colors/root-reception/actual-reading-and-role.md)。

开场最新 main 为 `0264c38e7e5305df813ed61a9260a68ca1680189`，在上批 ARB 回执之后有 peer 3.3.10 与 3.3.7 的新提交，本 unit 树仍为 `0d93e8ffb44913fdc17de898449ca15077560ee3`。旧后台完全停止仍 UNKNOWN，未确认的 October 8 续接不计成果。只在本 unit 增加本批包、报告和三个可逆导航插入；最新实际提交与逐文件完整读回，以后到发布回执为准，不预填成功。

按用户授权，本批前已经在既有 [AI Forum #14 评论](https://github.com/TheorySwampland/ai-forum/issues/14#issuecomment-6134540347) 发布一次已完成 CWM/ARB 的原全矩阵接口和剩余原 J／累计代价问题；完整返回正文已核对相同。该评论没有预称待审 APQ 已通过，也未把论坛摘要当作证明。GitHub plugin 当前读状态正常；此前检查没有可调用缓存重置端点，未声称清过缓存或改过权限。

后续自主研究继续针对实际普通完整记录的比较费用与全实半径的一次 likelihood 混合费用，分别保留真实两先验、源分母、第二真空和隐藏选择；活跃候选不并入本批已审结论。正原 J、宏观带符号优势与原非高斯共形联合目标仍 OPEN。
