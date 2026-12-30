# P28：原查询信息的两项实际支付与计数接口审计

**Unit：Ising 3.3.1。三维临界 Ising 模型的非高斯共形标度极限仍未解决，原始 O1–O5 全部开放。** 本批在原 NS 过程中支付两类真实的后期查询成本，并给独立 plane-count 路线记录两个有明确边界的接口审计。四份最终数学稿已经完整独立非作者审阅。

## 发布状态

<!-- P28_PUBLICATION_START -->
本批数学内容已发布为 [608d4b0](https://github.com/TheorySwampland/ising-model/commit/608d4b0c7548a225b38057faef6b4ed588ec7d8a)，实际父提交为 b22e10ade123c367ce992ae387a661b27893cca7，tree 为 45b601ba9862ae50ba3e0cbd6b61662484b2b8b6。提交时间 2026-10-09T00:27:45Z；以 expected-head 检查作非强制更新。全部 18 个变动文件（13 新增、5 更新）已于 2026-10-09 00:28:02 UTC 完成逐字内容与 Git blob 回读。父子完整 tree 比较确认零删除、零其他 unit 改动；本地全部 1,222 个本 unit 文件与该内容提交完全一致。

发布父提交相对本批初始只读基线的 64 个 peer blob 变化由最新父 tree 原样保留。这里只核对并行保存，不声称已阅读全文证明。

本页和同名 JSON 补记上述真实内容发布与回读事实。此回执不声称自身未来的提交或回读已经发生；数学稿与独立审稿的冻结字节未改。
<!-- P28_PUBLICATION_END -->

## 1. 题面与远端连续性

[原始题面](../input/problem.md)固定临界自由态、最近邻单位耦合的三维 Ising 模型，要求同一个固定指数 \(1/2<\Delta_\sigma<1\) 和固定正幅度，使纯幂归一化场沿全部实数细网格收敛，包含全部 Schwartz 混合矩；同一极限必须非高斯，并满足完整标量 OS 公理、聚类、分离点光滑相关函数、精确二点归一化以及所有允许的 Möbius 协变，特别是特殊共形变换。本批没有把子序列、方差归一化、局部信息界或条件化推论提升为这些联合结论。

P27 已发布为[内容 a8597ad](https://github.com/TheorySwampland/ising-model/commit/a8597ad04857ea135b394d574afd3aea50d1b4d9)及[回执 a6834b8](https://github.com/TheorySwampland/ising-model/commit/a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33)。全部 19 个内容变动文件、4 个回执变动文件已逐字及 blob 回读；本地 1,209 个本 unit 文件与回执版本完全一致。P28 开始时再次只读确认 main 为该回执。

第一次装配前，实际 main 已到 f765fc2d8608ebb10daf02ee41620d5db431b3ac，tree 为 aca8f70655e830eb0268e2d0fdb47c3b98c9bd61。本 unit tree 仍为 37f7210a1aeabcf0305fcbeb1e808ddb71ed0280，所有 1,209 个文件再次匹配；相对本批初始基线的 51 个 blob 变化全部属于其他 unit、没有删除。它们的后续证明没有在本批新采用；发布时还会再次取最新实际父 tree。

[十三 unit 的有界阅读地图](../work/continuation-frontier-p26-2026-10-08.md)和 [P27 报告](ns-predictable-information-continuation-2026-10-08.md)继续区分完整证明阅读、导航阅读和继承来源。所有 unit 地位平等；本批只修改 Ising 3.3.1，不假定退休会话存在未发布成果。

## 2. 主线的原对象

沿用 [IH](../work/ns-predictable-prefix-information.md) 的原 full-Gaussian 生成端点律与独立同律目标端点。\(P\) 表示四个标记和原 NS 查询前缀的联合概率；\(T\) 在首次分离目标的查询之前停止，若不分离则在正常完成时停止。\(H_k\) 是实际已删边图，\(S_{j,k}\) 是第 \(j\) 色的实际残余源。

记
\[
r_{j,k}=\frac{g_{H_k}(S_{j,k}\triangle x\triangle y)}{g_{H_k}(S_{j,k})},
\qquad G_{xy}=g_H(x\triangle y).
\]
目标第一色成本仍是
\[
\mathcal C_R=E_P\sum_{k<T}\frac{r_{1,k}}{G_{xy}}
 d_{\mathrm{Ber}}(\widehat p_{1,k}\Vert p_{1,k}).
\]
没有用初始源比代替这个后期权重。所有 summands 非负，允许总和无穷。

原普通记录的方差删除损失记为 \(l_R\)，[SP](../work/single-stop-prediction-budget.md) 给 \(0\le l_R\le\delta_R\)。P27 已证明 \(\mathcal C_R\le m_R I_R\le\mathcal C_R+(3-2\delta_R)\log2\)，并由 [UF](../work/ns-normal-completion-information-budget.md) 将正常完成的条件历史余项支付到 \(l_R\)。在且仅在原 [IP-H 假设族](../work/ns-conditional-prefix-information.md)上，\(I_R\) 有 \(J_R-C\) 的必要下界，其中 \(J_R=\log(1/\delta_R)\)。全成本的次对数上界依然没有证明。

## 3. VQ：原删除损失支付无源查询侧

[VQ 完整证明](../work/ns-vacuum-side-query-information.md)首先处理查询分量第一色源为空的情况。它还允许真实的一顶点分解 \(C=H_0\cup H_1\)、交点为 \(z\)：查询边和两个目标都位于 \(H_0\)，第一色所有源位于另一侧，允许 \(z\) 本身带全局源。诱导到查询侧的边界仍为空。这个分解必须在实际 \(H_k\) 中成立，不增加人工删除。

令 \(p_e^0=tG_{H_k\setminus e}(u,v)/(1+tG_{H_k\setminus e}(u,v))\)，\(t=\tanh\beta_c\)。单边重权恒等式与 GKS 给
\[
r_{1,k}(\widehat p_{1,k}-p_{1,k})
=(1-p_{1,k})[G_{H_k}(x,y)-G_{H_k\setminus e}(x,y)]\ge0.
\]
对 \(q\ge p\)，Bernoulli 相对熵的凸弦界是
\[
d_{\mathrm{Ber}}(q\Vert p)
\le\frac{q-p}{1-p}\log\frac1p.
\]
两式合并，精确消去 \(1-p\)。乘原目标 prior 后，原 \(G_{xy}\) 分母消去；对所有认证目标求和至多为该次真实方差删除量。多种分解证书只定义一次 yes/no 事件，不重复计数。于是对任何初始四标记事件，均有
\[
\mathcal C_R^{\rm vac}(p_e^0\ge\varepsilon)
\le l_R\log(1/\varepsilon)\le\delta_R\log(1/\varepsilon).
\]

若实际删边图中仍有长度至多 \(D\) 的替代路径，则
\[
\mathcal C_R^{\rm vac}(\ell_e\le D)
\le l_R\log(1+t^{-D-1}).
\]
这个显式常数允许在每个固定实数 \(R\) 的原临界律已构成后取
\[
D_R=\lceil1/\delta_R\rceil,
\qquad \mathcal C_R^{\rm vac}(\ell_e\le D_R)=O_t(1).
\]
更一般地，\(D_R=\lceil J_R^\alpha/\delta_R\rceil\)、固定 \(0\le\alpha<1\)，成本为 \(O_t(J_R^\alpha)=o(J_R)\)。这不是先选择增长外盒，也不涉及 plane 路线的 \(L\)。

没有证书的带源区域、跨分解两侧的目标、以及更长实际绕行仍未支付。跨侧目标留下额外源比；GKS 只给该放大因子至少为一，不能给所需的上界。更长绕行留下一个相对于有限删除损失测度的对数矩，知道其总质量至多 \(\delta_R\) 不足以控制该矩。

## 4. HG：完整第二色 Hellinger 预算与匹配源支付

[HG 完整证明](../work/ns-second-color-hellinger-budget.md)改变第二色的实际初始源为 \(x\triangle y\)，保留第一色、原名义源、原查询规则与同一个提前停止 \(T\)。四个初始标记仍服从原概率 \(P_U\)，没有第一色的 \(\Gamma\) 重权。

[KS](../work/killed-source-critical-passage.md)对这个实际改变源过程给有限寿命；逐有限前缀消去配分函数之后，再对真实终止 cylinders 求和，证明
\[
L_{2,T}=\frac{r_{2,T}}{G_{xy}},\qquad E_P L_{2,T}=1,
\]
及其停止似然的一致可积性。只写出形式鞅不足以得到这一步。

在正常完成部分，第二色改变律 \(P_2\) 与 \(P\) 共用有限测度
\[
F=zP,\quad z=\mathbf1_{E^c}\frac{G_{H_\tau}(x,y)}{G_{xy}}\in[0,1],
\quad F(\Omega)=1-l_R.
\]
因此
\[
\|P_2-P\|_{\rm TV}\le l_R,
\qquad H^2(P_2,P)=E_P(\sqrt{L_{2,T}}-1)^2\le2l_R.
\]
这里 \(H^2\) 不含通常可选的 \(1/2\) 因子。没有从小 TV 或 Hellinger 直接推出小 KL。

更强的是精确逐查询恒等式。令 \(h_{2,k}^2\) 为两种第二色 Bernoulli 核的平方 Hellinger 距离，则
\[
E_P\sum_{k<T}\sqrt{\frac{r_{2,k}}{G_{xy}}}\,h_{2,k}^2
=H^2(P_2,P)\le2l_R\le2\delta_R.
\]
第一色核相同，查询的源无关附属计数也相同；有限时域 affinity 逐次望远镜求和，平方根似然的一致可积性和非负项的单调收敛分别处理极限。全程不假设平均查询次数有限。

若两色在真实查询分量内源相同，或者在真实一顶点分解的查询侧上**投影源相同**，且两个目标都在该侧，则
\[
r_{1,k}=r_{2,k},\quad p_{1,k}=p_{2,k},\quad
\widehat p_{1,k}=\widehat p_{2,k}.
\]
投影源通过非交点源的奇偶数决定交点电荷，允许共同投影源非空，另一侧的两色源可以不同。

当 \(L_{2,k}\le M\)、实际绕行长至多 \(D\)，一个完整证明的标量界 \(d\le(4+\log B)h^2\) 与 [AD](../work/ns-articulation-detour-information.md) 的实际绕行 odds 界给
\[
\mathcal C_R^{\rm match}(M,D)
\le2\sqrt M\,[4+\log(1+t^{-D-1})]l_R.
\]
例如取 \(M=\delta_R^{-1}\)、\(D=\lceil\delta_R^{-1/4}\rceil\)，右侧为 \(O_t(\delta_R^{1/4})\to0\)。一般 \(M=\delta_R^{-a}\)、\(D=\lceil\delta_R^{-b}\rceil\) 在 \(a/2+b<1\) 时衰减。

这是第一色原成本的一个真实子成本。匹配条件、后期似然比 cutoff 与实际绕行 cutoff 均有实质作用；HG 没有支付其补集。无源侧与匹配侧有重叠，可以用两个非负上界控制并集，但不能把同一 \(l_R\) 当成互相独立的两份缺陷预算，也不能由此宣称总成本已受控。

## 5. 独立备选：计数细熵的两个有界审计

仍保持 [CB](../work/plane-count-coarse-entropy.md) 的原 plane-count 参考 \(q\)、未归一化 \(\mu_{\rm dense}\)、全部箱内整数计数和整个 overflow。已支付的粗熵为至多 \(\tfrac14\log J_R+C_L\)，未支付的等价目标是原 weighted within-bin KL 的 \(o(J_R)\) 率。

### 局部换源与无限体积可积性

[SM](../work/plane-count-source-move-audit.md)证明：在同一完整 connected support \(S\) 内，两个相邻候选端点 \(a,a'\) 的内部两电流活动满足
\[
tW_S(a',b)\le W_S(a,b)\le t^{-1}W_S(a',b).
\]
证明固定其他边计数，按删去该边后是否仍连通区分偶/奇边计数和；双曲函数比均落在该区间。在共同包含两候选端点和另一物理端点的同一 support family 中，分别归一化后 count RN 比位于 \([t^2,t^{-2}]\)，KL 至多 \(2\log(1/t)\)。

该条件不可删去：原两种源律各有不共同命中的 records；沿 support 路径逐步换源给的是 \(O(R)\) 方法预算，不能给所需的次对数率。这不是实际 KL 的 \(O(R)\) 下界。

本批还修正了候选稿的一个积分问题。原无限体积律下，源响应乘积未证可积，有符号循环余项的负部也未证可积，不能分别取期望后写成 \(+\infty-\infty\)。现在先限制到有限完整 support 集合 \(S\subset[-N,N]^3\)，两项分别有限；移除 cutoff 时只取成对右侧的整体极限，或将精确合并括号留在期望内部。该修正不改变已发布 P27 粗熵证明。原 fine-count KL 没有因此得到新支付。

### Count 条件化后的反射拼接

[RP](../work/plane-count-reflection-gluing-audit.md)在原 critical cubic 正概率有限 cylinders 中，构造奇偶边界相同的半电流 records，plane footprints 为 \(A,B\)；拼接后的完整 component 计数为 \(|A\cup B|\)。固定同一个包围盒 \(K\)，对全部 unused touching edges 指定零，得到共同且严格为正的外部分区因子 \(Z_{H\setminus K}^2/Z_H^2\)。加入相同的大块偶电流可使全部组合满足原 dense 条件，同时保持 footprints 和源边界。

精确计数、后续 compact bin 和 overflow 可得到
\[
\begin{pmatrix}0&1\\1&1\end{pmatrix},
\]
首个 compact bin 可得到
\[
\begin{pmatrix}1&1&0\\1&1&1\\0&1&1\end{pmatrix}.
\]
两者行列式均为 \(-1\)；实际正权重只作正对角合同变换，保留负二次型。因此不能在**直接 half-current-record 拼接层**加上这些 count/dense 条件后，继续无条件援引正 Gram 表示或反射正性。

负方向依赖半记录选择，并非只依赖端点的向量。将每个端点的全部 records 聚合之后是否还有特殊正性仍然开放；本稿没有反驳该端点聚合核，也不构成原宏观熵目标的反例。固定 \(R,K\) 的 cylinder 严格正概率不意味着大尺度统一正质量。

## 6. 下一项实际估计与原始义务

主线仍是原 NS 成功前缀成本。VQ/HG 已支付实际的部分后期信息，因此本批有别于继续增加初始矩或有限图例目录。下一步检验对大匹配似然比的首次截停，是否能保留正的响应质量及同一初始 \(L^p\) 信息下界；该论证属于后续批次，未在 P28 宣称成立。即使这一截停有效，不匹配投影源和足够长的实际绕行仍需新的上界。

备选只保留原计数细熵；SM/RP 的接口障碍已经写清，不再追加类似图例。原端点聚合比较若要采用，必须在原参考律、源权重和 count 条件下完整证明。

| 原始义务 | 状态 | 仍需建立 |
|---|---|---|
| O1 固定纯幂与正幅度 | OPEN | 同一固定指数及归一化覆盖全部细网格。 |
| O2 全标度场与全部矩 | OPEN | 唯一全实网格极限及全部 Schwartz 混合矩。 |
| O3 非高斯性 | OPEN | 原模型固定正 witness，并转移到题面最终场。 |
| O4 完整 OS 与聚类 | OPEN | 在同一个最终场上满足全部要求。 |
| O5 完整 Möbius 层级 | OPEN | 光滑、精确归一化的相关函数及特殊共形协变。 |

必要对数信息下界只作用于原 IP 的同一明确 H 假设族。即使最终在该族排除小缺陷分支，也仍须另行支付全部实尺度的固定归一化、场/矩、OS 和共形转移。

## 7. 审阅、来源与装配检查

[完整独立审稿](../work/review-p28-query-information-payments.md)与[精确版本记录](../input/peer-audits/p28-proof-review.json)绑定 VQ/HG/SM/RP 的最终全部字节。root 与 native 的数学贡献及检查均明确属于作者侧；p26_review 没有撰写这些证明步骤。审稿 fresh 全读 SP、KS、LM、CS、FC，其余输入按既有完整阅读和重新核对的身份复用，没有扩大为新的 primary 全文审计。作者阶段的 scratch/pending 字样作为冻结文本历史保留。

[总来源记录](../input/sources/p28-query-information-payments.json)与四份个别 source JSON 分别说明模型、源律、停止、限序、证明依赖和适用边界。没有运行数值、符号或图枚举程序；独立完整数学审阅与路径、元数据、字节检查分开记录。

<!-- P28_VALIDATION_START -->
实际运行本 unit 的完整 materialized-checkout 一致性检查并通过：1,222 个文件、105 条研究记录、215 条 claims、61 条 sources；核对 689 个当前依赖路径、684 个来源 blob pin、2,830 个本地 Markdown 链接与 479 份 Markdown。登记图包含 577 条依赖边与 767 个路径引用；13 项负向控制和 10 组 / 46 个 recovery 成员身份检查通过。

该检查只验证已声明元数据、实际路径、来源身份及 recovery 字节，不认证数学证明，也不声称声明依赖穷尽。数学结论由上述完整独立审稿承担；没有将检查通过提升为原问题解决。
<!-- P28_VALIDATION_END -->
