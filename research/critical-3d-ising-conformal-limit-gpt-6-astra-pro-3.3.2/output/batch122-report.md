# 第 122 批：完整 current 删除与奇簇匹配的原测度接口

**Unit：Ising 3.3.2。原始问题：OPEN。**

本批 PML 闭合的是一个真正作用于原始完整删除损失的下界接口。
有限图奇簇匹配机制来自 Ising 3.3.8 的 PM / batch 36；
本批精确对齐完整顶点洞、完整源、固定参数无限体积极限，
并把结果接到本 unit 原严格次临界根 current 测度的逆平方根积分。
原有限图结果的来源和本 unit 的新接续证明分别保留。
本文件的数学采用范围由完整主稿、完整独审及实际接受确定；
实际 commit 与远端读回只由后续真实发布回执记载。

## 1. 原始目标与本批实际完成的工作

原始目标仍是三维最近邻临界 Ising 的非高斯共形标度极限。
它要求固定 Δ_σ∈(1/2,1) 与固定正的纯幂归一化，
沿所有趋零实网格得到随机 tempered distribution 的完整极限，
包括实 Schwartz 测试函数的混合矩、欧氏对称、反射正性、聚类、
非高斯性、分离点相关的正则性、两点纯幂以及完整 Möbius / 特殊共形协变。
已有正确场律到 Schwartz 混合矩的接续保持原适用范围；
本批没有支付原问题的关键临界尺度估计或非高斯结论。

本批的[完整主稿](../work/complete-current-deletion-parity-matching-bridge.md)
有 PML1–25 和全部未编号证明。
[完整独审与真实接受入口](../work/review-complete-current-deletion-parity-matching-bridge.md)
保留 279 LF 全文非作者报告、218 LF 实际作者接受和 84 LF 审查者实际接受核对。
完整审查为 PASS、零项必改、主稿零修订。

本批得到的核心关系是

\[
L_{K_C}(f1_{C^c})=d_C(f),\qquad
\Delta_C(f)=T_C(f)+d_C(f),\qquad
0\le M_C(f)\le\mathcal R_C(f)\le d_C(f).
\]

因此

\[
\Delta_C(f)\ge T_C(f)+M_C(f).
\]

这是完整删除损失的下界。
它随后给原逆平方根积分一个上侧证书；
单独证明正的平均匹配费用，仍不足以控制证书中的小值尾。

## 2. 为什么需要遮罩源与完整删洞

固定非负源 f，定义原图的零场二次型

\[
V_E(f)=\sum_{x,y}f(x)f(y)G_E(x,y),\qquad
F_E(x)=\sum_y f(y)G_E(x,y).
\]

C 是确定的有限顶点集合，D=C^c。
K_C 包含原图所有碰 C 的边，包括 C 内部边及后来在 current 样本上为零的边。
删边图 H 保留 C 的孤立顶点，其余部分是真正删去 C 的诱导域 D。
这不是把洞边界 wired，也不只删除某一次 current 的正支撑边。

完整 loss 和触碰项为

\[
\Delta_C(f)=V_E(f)-V_D(f1_D),\qquad
T_C(f)=2\sum_{x\in C}f(x)F_E(x)-V_E(f1_C).
\]

T_C 收齐所有至少一个端点在 C 中的有序对，
C×C 部分只计一次，不能简单以两倍一阶触碰和替代。
剩余项为

\[
d_C(f)=V_E(f1_D)-V_D(f1_D)\ge0.
\]

若对 H 使用原未遮罩源，洞内孤立自旋仍有对角方差；
该边删除量与完整顶点删除量并不相等。
本批使用 z_C=f1_D，孤立洞点源质量精确为零，因而
V_H(z_C)=V_D(f1_D)，从而 L_{K_C}(z_C)=d_C(f)。
这一步是从 peer 有限图 edge-deletion 结果到完整 vertex-deletion 的直接对齐。

## 3. 匹配下界来自哪一个概率律

对每个固定 C，先取原图真实高温展开 vacuum η 的 K_C 边模式，
由其删边边界得到 A。该模式的权重使用原 vacuum marginal 和原 normalizer。
它不是给定原根 current component 后该 current 自身的奇偶律。
随后另外取 H 上的 fresh、自由、完整删边 FK 配置。

在该 fresh 配置中列出全部 A-odd FK 簇，包括 z_C 质量为零的奇簇。
每个簇的质量用同一个完整非负遮罩源 z_C 计算。
对该偶数个奇簇作完美匹配，费用为配对质量乘积之和的两倍，
取其最小值；没有奇簇时费用为零。
M_C 是对 fresh deleted FK 和原 vacuum 模式依次取均值后的最小费用。
它在固定 C 后才成为确定的辅助核。

PM 的有限图证明对源平方使用全部簇质量，包含同簇和对角项。
奇偶约束与 fresh source-square 比较发生在同一个 H，
保留零质量奇簇对于正确最小匹配和事件定义都不可省略。
其受约束 outside-law 响应给出中间量 ℛ_C，满足 M_C≤ℛ_C。
本批遮罩对齐再给 ℛ_C≤d_C。
这些都是均值层面的比较；并未声称每个 fresh FK 样本的费用都小于真实 d_C。

这部分有限图机制明确 credit 给
[PM 原稿](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md)、
[完整 PM 独审](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-parity-cluster-matching-batch-36.md)及
[实际形成与作者接受](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-parity-cluster-matching-batch-36.md)。
各 unit 平等；本批判断基于上述对象的具体假设、完整证明与真实接受。

## 4. 两个不同的无限体积极限

第一层是固定有限洞 C、固定有限 β>0、固定非负 ℓ¹ 源。
finite free FK 的有限顶点簇分割可通过单调耦合与有限连接路径稳定。
原图 vacuum 的有限边 marginal 由实际 partition-function 比值极限构造，
并由一致性得到辅助无限体积真 vacuum。
该构造没有把一个未经定义的无限条件律当成既有输入。

源平方和最小匹配量都有完整源尾控制；
先对有限支持稳定有限簇分割，再通过统一 ℓ¹ 尾误差接续完整源。
因此原有限盒序列中的原 vacuum、fresh 真删域与 source-square 一起得到极限。
固定洞层面允许无限 FK 簇，不要求此处的 β 严格次临界。

第二层才是本 unit 原根 current 的固定严格次临界行。
其 β_R(s)<β_c 固定后，原双 factorial-current 的 local count 接续、
one-visit 恒等式与有限 susceptibility 给出 complete component 的逃逸控制。
正路径保证固定源端点的两点函数为正，
由此先得到完整 component 几乎处处有限和有限顶点集合分布的接续。

不能以局部 weak convergence 自动代替完整 component 收敛，
也不能把该固定参数估计当作临界或对变化 R、s、y 的一致估计。
原 endpoint 行有可求和 majorant；完成固定行接续后才允许写原 ν 积分。
整个过程中 source partitions、两个 current 各自的 factorial weights、
所有正偶数 count 以及 y=0 时物理 root 0 都保持原定义。

EFNR / LNR 的已读主稿、完整报告与真实作者接受提供原行与命名祖先接口；
没有新声称完整重读 HP、CL、NW、ZCC、sharpness 的所有初级文献。
FH 的固定有限域 full-source 结构是已完整读过的直接来源，
peer 的 critical history probability law 没有代替这里的原次临界 current 测度。

## 5. 原始 Gaussian 行与 inverse-half 证书

令实 R≥1，使用原 Gaussian

\[
w_R(x)=\exp\{-|x|^2/(2R^2)\},\quad
W_R=\sum_xw_R(x),\quad
C_R=V_{\beta_c}(w_R),\quad
\lambda_R=C_R/W_R.
\]

对使 β_R(s)=β_c−s/(6λ_R) 为正且严格次临界的固定参数，
记 C 为原两 current 正支撑并集中的完整 root component。
原始有限测度为

\[
\nu_{R,s}(dC)=\frac1{\lambda_R}\sum_y
G_{\beta_R(s)}(0,y)\,
\mathbb P_{\beta_R(s)}^{\varnothing,\,0\triangle y}
\{\mathcal C_0\in dC\},\qquad
\nu_{R,s}(\Omega)=D_\chi=\frac{\chi_{\beta_R(s)}}{\lambda_R}.
\]

这里没有额外的 w_R(y)，也没有把 ν 归一为概率一。
y=0 的源集虽为空，root component 仍从物理顶点 0 定义。
M_C 的辅助原 vacuum / fresh FK 平均在给定完整 C 后另行定义，
不能混入原 ν 的归一化。

令 F_0=∑_y w_R(y)G_{β_R(s)}(0,y)。
Gaussian touch 的两个下界按最大值合并：

\[
T_C\ge\max\left\{2F_0-1,\ F_0\sum_{x\in C}w_R(x)^2\right\}.
\]

不能将两个下界相加。
令

\[
r_C=\Delta_C/C_R,\qquad
a_C=(T_C+M_C)/C_R,\qquad
b_R=(2F_0-1)/C_R.
\]

完整比较与 root 对角给出

\[
C_R^{-1}\le b_R\le a_C\le r_C\le1.
\]

定义 J=∫r_C^(−1/2)dν，J_match=∫a_C^(−1/2)dν，
J_touch=∫(T_C/C_R)^(−1/2)dν，则

\[
D_\chi\le J\le J_{\rm match}\le J_{\rm touch}
\le D_\chi\sqrt{\frac{C_R}{2F_0-1}}.
\]

精确层积分保留有限测度基准项：

\[
J_{\rm match}=D_\chi+
\frac12\int_{b_R}^{1}\eta^{-3/2}
\nu_{R,s}\{T_C+M_C\le\eta C_R\}\,d\eta.
\]

封闭阈值的原子、b_R=1 的退化积分与固定行 inverse-function 接续已在全文证明。
可行的小损失事件还必须同时满足两个 Gaussian touch 限制与匹配限制；
这给出有用的 joint-event 结构，但没有支付其原 ν 质量。
一个平均正匹配费用不能控制负半次矩，尤其不能删掉 D_χ 基准项。

## 6. 审查、真实接受与 root 接收

| 角色 / 对象 | 实际范围 | 身份与结果 |
| --- | --- | --- |
| 共同形成 | /root/successor_intake_audit 与 /root | 固定洞、遮罩与原 ν 接口的形成；二者均不计非作者审票。 |
| 完整非作者独审 | /root/microscopic_response_independent_review；279 LF 全稿报告 | blob df6024e3d4b8fa55e5dd505ed1e5a274ead1ed90；PASS，零必改。 |
| 实际作者接受 | 218 LF 全文；实际全读报告、681 LF 台账及153 LF冻结后接受 | blob a2caefdcdf6ce77177d11f8b9ffa936c6db134b8；全部证明、来源、角色与未付范围接受。 |
| 独审者实际核对 | 84 LF 记录；全文读218 LF接受与153 LF冻结并核三对象 | blob eaffafb961c09cd245e5f6b66e1d9b0ea2042067；17:30:47 UTC 真正闭环。 |
| root 实际共同作者接收 | 原样72 LF记录与15 LF identity guard | blob 661d456d905c06baae64c3e9be78a267583e8f1c；17:55:42 UTC 已完成所列全读及身份核对。 |

root 的原记录明确给出截断后的真实补读范围；
报告、作者接受或主稿的完整读取不由 hash、摘要或子代理的读域代替。
该记录同时区分实际新读、既有本人完整读取、raw URL 的纯字节重建与大容器结构核对。
包装者已亲自完整读 root 的72 LF及15 LF记录，再原样纳入本批档案。
包装与协调不产生第二份 PML 独立审查，也不产生第二份 PM 审查。

EFNR 的实际104 LF作者接受与 LNR 原157 LF完整报告、43 LF接受、41 LF冻结
从既有大型档案的 original_utf8 成员精确取得。
LNR 原报告与 canonical 报告间的13个 URL 替换具有完整正向及逆向字节对应。
已发布状态没有被当作实际接受。
原始 pending 记录保留当时内容，通过后来真实记录接续，不修改历史状态文字。

## 7. 本批文件与可复核包装

| 新文件 | 内容 |
| --- | --- |
| work/complete-current-deletion-parity-matching-bridge.md | 完整 canonical PML 主稿；仅两处状态 / 入口与九个固定来源 URL 的可逆替换。 |
| work/review-complete-current-deletion-parity-matching-bridge.md | 简明读取入口，以及完整独审、真实接受、真实核对三个原样 fenced Markdown 成员。 |
| input/batch122-source-records.json | 56 个原路径、43 份不同完整原字节体；每份以 original_utf8 保存，字节相同才合并。 |
| input/batch122-source-index.json | 全原路径索引、每份身份与 JSON pointer、全部可逆修改、原样 span、旧档案精确成员和实际 root 接收范围。 |
| output/batch122-report.md | 本报告：已付接口、概率律、极限顺序、source credit 与未付估计。 |

[原记录档](../input/batch122-source-records.json) 和
[完整索引](../input/batch122-source-index.json) 保留所有 raw 路径；
三份 review wrapper 内原文的相对 intake 链接作为历史坐标保留，
按原路径 lookup 定位，不会改写成虚假的当前相对网页。
每份 original_utf8 反解后与相应原路径全字节相等。

canonical 主稿的11项替换全部正逆可重建；
25 个展示公式、181 个行内公式和 PML1–25 的顺序、完整字节均不变。
包装对主稿没有数学修订，三份审查闭环正文也没有任何措辞或 URL 改写。
四个大型 batch100 / batch102 容器按固定 a55 pin 的精确路径与身份引用，
用到的四份原成员则另在本批原样保存，避免丢失旧 raw 索引。

九份主稿直接来源全部以 a55f101d6bedfb2343391a50de0b8e6659af19f8 固定。
其余形成、接收和独审档案是来源证据，不被自动增加为数学前提。
后续 MD 与 peer batch37 / batch38 既不是本批 PML 的形成输入，也未被归入本批档案。
实际 source 读取范围由每个行为者自己的记录确定；
档案打包、去重、计算字节或 hash 均不等于对所有成员作一次新增语义全读。

## 8. 实际前序与仍然开放的关口

前序 GT 第121批已由 root 实际发布，commit 为
4c14d330620cd5d8a42b44c25f04377767e7d44c，实际 parent 为
ac74e3002f425b522a0f48041e188390f34f3bf0；六份变更正文完整读回在17:52:12 UTC完成。
这项事实来自 root 的真实发布回执消息及已全读的72 LF接收记录，
包装者没有声称自己另作了一次远端发布或全量读回。
第122批自己的采用、commit、导航变动和远端读回不提前登记。

本批新增一个精确且在原测度上成立的匹配核下界，
消除了 edge / vertex、零源奇簇、normalizer、固定洞极限和原行接续中的接口混用。
它未证明尺度有效的 joint small-loss tail 或原 susceptibility mass 上界。
零场 outside-law 响应也没有给出有外场时的 localized-response 上界。
没有从 J≤J_match 反向声称真实 J 发散，
也没有从 M_C 的一个正均值推出正临界 Binder 或非高斯极限。

继续推进需要支付原 ν 下 touch 与 matching 联合小值事件的质量，
并在所需尺度上控制其 η^(−3/2) 层积分与 susceptibility 基准项，
或者形成另一条同样保留原 current law 和 normalizer 的真实损失估计。
这些任务、非高斯性及完整原始共形目标继续开放。

本准备仅写新 intake 包装目录；原作者、reviewer、所有冻结文件、
其他 unit、导航和远端均保持各自实际状态。
没有执行数学程序、数值、模拟、枚举、CAS 或旧 checker；
Python 仅用于文档字节、hash、JSON、原样 span、链接和可逆替换核对。
