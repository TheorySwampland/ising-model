# P29：首次高匹配似然比截停与保留响应的信息义务

**Ising 3.3.1。原始三维临界 Ising 非高斯共形标度极限仍未解决，O1–O5 全部开放。** 本批证明一个新的停止观察：首次出现两色局部源匹配且第二色似然比过大时，停止继续读取原 NS 记录。损失的整个第一色源质量可由实际删除损失支付；保留响应仍有原来的必要对数信息量。此前的匹配源成本因此可以使用固定似然比阈值。

## 发布状态

<!-- P29_PUBLICATION_START -->
本批数学内容已发布为 [79e3bb3](https://github.com/TheorySwampland/ising-model/commit/79e3bb3b82b0909a79f5f83135f84f4e3f225b27)，实际父提交为 1df43871dec744a8aa23e7777142eebf5263a7d8，tree 为 2c0a461ead355e1081de8265ad412ab937ae8d6f。提交时间 2026-10-09T00:41:33Z；以 expected-head 检查作非强制更新。全部 12 个变动文件（7 新增、5 更新）已于 2026-10-09 00:41:54 UTC 完成逐字内容及 Git blob 回读。父子完整 tree 比较确认零删除、零其他 unit 改动；本地全部 1,229 个本 unit 文件与内容提交完全一致。

发布父提交相对本批初始只读基线的 3 个 peer blob 变化由最新父 tree 原样保留；这里只核对保存，不把其导航或状态当作新的数学前提。

本页和同名 JSON 补记上述已经发生的内容发布与回读。此回执不声称自身未来提交或回读已经发生；MC 及其完整独立审稿的冻结字节不变。
<!-- P29_PUBLICATION_END -->

## 1. 原目标与当前远端

[原始题面](../input/problem.md)要求在固定临界自由态和固定最近邻耦合下，以同一个固定指数和正幅度作纯幂归一化，得到沿全部实数细网格的唯一实温和场极限与全部 Schwartz 混合矩；同一场还须非高斯，满足完整标量 OS 公理、聚类、光滑分离点相关函数、精确二点归一化及包含特殊共形变换的完整 Möbius 协变。本批的观察截停和信息估计只推进原非高斯性路线，没有完成该联合命题。

P28 [内容 608d4b0](https://github.com/TheorySwampland/ising-model/commit/608d4b0c7548a225b38057faef6b4ed588ec7d8a)和[回执 a680ce6](https://github.com/TheorySwampland/ising-model/commit/a680ce65c09730b078d39464c13cab69bb4ab7a8)已经发布。18 个内容变动文件和 4 个回执文件均已逐字回读；本地 1,222 个本 unit 文件与回执 tree 完全一致。

P29 开始时实际只读 main 为 866213b0def489375cd4629b9ca86cc06700ee44，tree 为 7903f6e53854c4b0b55a464a6aba82618bc79dfa。本 unit tree 仍为 f3a35ebe2c4bffed2d5beadf246b9e9b643756f0，全部 1,222 个文件再次匹配。相对 P28 回执的 21 个 blob 变化均属于其他 unit；它们不是本证明的新增前提。[十三 unit 地图](../work/continuation-frontier-p26-2026-10-08.md)的平等地位与实际阅读边界保持不变。提交前仍须取最新实际父 tree。

## 2. 同一原 NS 试验上的合法停止观察

[MC 完整证明](../work/ns-matched-likelihood-censoring.md)保留 [IH](../work/ns-predictable-prefix-information.md) 的全部 Gaussian 源、原方差 \(V\)、生成点与独立目标点的原概率 \(P_U=\pi\otimes\pi\)、原两色电流和原查询规则。\(T\) 仍在首次分离目标的查询之前或正常完成时停止。\(E\) 表示前一种终止类型。

第 \(j\) 色在实际剩余图的源响应比记为 \(r_{j,k}\)，并置
\[
R_{1,k}=r_{1,k}/G_{xy},\qquad L_{2,k}=r_{2,k}/G_{xy}.
\]
第一色改变源后的联合有限测度 \(N_1\) 总质量是 \(c=3-2\delta\)，初始标记测度是 \(\Gamma\)；第二色改变律 \(P_2\) 是总质量一、初始标记仍为 \(P_U\) 的概率。IH、[HG](../work/ns-second-color-hellinger-budget.md) 和 [KS](../work/killed-source-critical-passage.md)已分别证明实际终止密度、质量一及有限寿命。它们的联合密度是 \(R_{1,T}\) 与 \(L_{2,T}\)，不能混用归一化。

“匹配”指两色在实际查询分量内源相同，或在真实一顶点分解的查询侧上投影源相同，并且两目标都在查询侧。它允许共同投影源非空，另一侧源不同。HG 已证明此时 \(r_1=r_2\)，原查询核和改变源查询核也分别相同。

固定 \(M>1\)，定义
\[
\sigma=\inf\{k<T:\text{匹配且 }L_{2,k}>M\},
\quad S=T\wedge\sigma,\quad B=\{\sigma<T\}.
\]
这是对同一记录的停止观察；没有重新抽取电流，也没有将原律条件化到避开 \(B\)。保留成功
\[
E'=E\cap B^c
\]
是 \(S\) 时可观察的事件：被截停的记录直接记为未保留，不揭露其未观察的未来是否属于 \(E\)。严格阈值直接在已经构成的实际临界概率和相关函数上定义，因而不要求有限外盒的阈值测试在极限恰为 \(M\) 时稳定。

## 3. 支付的是整个第一色截停质量

限制已经可积的真实终止密度到 \(S\) 的停止 sigma-field，得到
\[
\frac{dN_1^S}{dP^S}=R_{1,S},\qquad
\frac{dP_2^S}{dP^S}=L_{2,S}.
\]
在 \(B\) 上，匹配给 \(R_{1,S}=L_{2,S}>M\)。所以
\[
N_1^S(B)=P_2^S(B),\qquad P_2^S(B)\ge M P^S(B).
\]
HG 的全程 \(\|P_2-P\|_{\rm TV}\le l\) 在停止观察下保持，立即给
\[
\boxed{N_1^S(B)\le\frac{M}{M-1}l,\qquad
P^S(B)\le\frac{l}{M-1}.}
\]
关键是先证明两种源密度在首次截停处相等，再使用第二色 TV 预算；单独知道原律中的 \(B\) 很稀少不够。

原成功第一色质量为 \(m=2-2\delta+l\)。保留质量 \(m'=N_1(E\cap B^c)\) 满足
\[
m'\ge2-2\delta-\frac{l}{M-1}.
\]
固定 \(M=2\) 时，\(m'\ge2-3\delta\)，在假想小缺陷族上趋近二。对任何初始四标记事件 \(A\)，若其原响应概率是 \(\eta_A\)，也有
\[
m'_A\ge m\eta_A-\frac{M}{M-1}l.
\]
因此原有固定正响应质量的宏观初始区域仍保留固定正质量。以上支付在每个固定实数 \(R\) 的原临界律上成立，不需要 H 假设。

## 4. 保留响应的信息下界重新证明

令 \(g\) 为原成功响应四标记密度，\(g'_A\) 为保留响应在 \(A\) 上归一化后的标记密度；两者都相对于原 \(P_U\)。删除正子测度给
\[
0\le g'_A\le(m/m'_A)g.
\]
现在才使用 [IP](../work/ns-conditional-prefix-information.md) 的**同一明确 H 假设族**及 \(1<p<2\) 的原 \(L^p(P_U)\) 界。对固定正质量区域，保留标记的相对熵仍有统一上界；未采用端点 \(p=2\)。

保留成功事件在原 \(P^S\) 下的概率至多为 \(P(E)\le l\le\delta\)。支持在该事件上的保留响应，其联合相对熵至少是 \(J=\log(1/\delta)\)。减去已经有限的初始标记熵，得到新的条件历史下界
\[
I'_A\ge J-C_{p,\eta_0},\qquad \eta_A\ge\eta_0>0.
\]
这一步对新的停止观察重新证明；没有假定被删掉的旧 KL 尾很小，也没有逆用数据处理不等式。

定义真实原权重成本
\[
\mathcal C'_A=E_P\mathbf1_{\{U\in A\}}
\sum_{k<S}R_{1,k}
d_{\rm Ber}(\widehat p_{1,k}\Vert p_{1,k}).
\]
完整停止熵链给 \(\mathcal C'_A=\int_A D(\widehat K_1^{u,S}\Vert K^{u,S})\,d\Gamma(u)\)。对保留成功和失败作精确二元混合，保留非负失败项，得
\[
\mathcal C'_A+\mathcal H'_A\ge m'_A I'_A,
\quad0\le\mathcal H'_A\le\Gamma(A)\log2.
\]
这里新失败分支包含在仍有源时主动截停，不能使用 [UF](../work/ns-normal-completion-information-budget.md) 的正常完成上界。只用它的非负性已经足够证明
\[
\mathcal C'_A\ge m'_A J-O_{p,\eta_0}(1).
\]
所有主熵项用非负的扩展实数恒等式处理，允许其无穷；不存在 \(\infty-\infty\)。

## 5. 固定阈值后，真实匹配与无源侧的联合成本有界

在 \(k<S\) 的每一个匹配查询上，首次越阈定义保证 \(L_{2,k}\le M\)。截停测试本身没有绕行长度限制，因而这个保证覆盖所有仍被观察的匹配查询。

设实际替代路径长至多 \(D\)，\(t=\tanh\beta_c\)，\(K_D=\log(1+t^{-D-1})\)。HG 与 [VQ](../work/ns-vacuum-side-query-information.md)分别给
\[
\mathcal C'_{A,\rm match}(D)\le2\sqrt M(4+K_D)l,
\qquad\mathcal C'_{A,\rm vac}(D)\le K_Dl.
\]
VQ 应用前先去掉目标依赖的 \(k<S\) mask，以非负子和控制；没有将它误当成目标无关的图 cutoff。

两类证书的并集只计一次，无须假设它们不交，故
\[
\mathcal C'_{A,\rm paid}(D)
\le[8\sqrt M+(2\sqrt M+1)K_D]\delta.
\]
固定 \(M=2\)、在固定 \(R\) 的原律构成之后选择 \(D_R=\lceil1/\delta_R\rceil\)，显式得到
\[
\begin{aligned}
\mathcal C'_{A,\rm paid}(D_R)
\le{}&(2\sqrt2+1)\log(1/t)\\
&+\delta_R[8\sqrt2+(2\sqrt2+1)(\log2+2\log(1/t))].
\end{aligned}
\]
因此该并集成本为 \(O_t(1)=o(J_R)\)。更大的 \(D_R=\lceil J_R^\alpha/\delta_R\rceil\)、固定 \(\alpha<1\) 也给 \(O_t(J_R^\alpha)=o(J_R)\)。两项都来自同一个实际 \(l_R\)，不能据此当成两份独立的缺陷正幅度。

## 6. 剩余成本的精确位置

直接以非负 summands 定义余项：只保留 \(k<S\) 中不具备匹配/无源侧证书，或者实际绕行长大于 \(D_R\) 的 query/target 对。记它为 \(\mathcal C'_{A,\rm rem}\)。非分离桥成本为零；首次分离查询没有被观察。于是
\[
\mathcal C'_{A,\rm rem}(D_R)
\ge m'_A J_R-O_{p,\eta_0,t}(1).
\]
由于 \(m'_A\ge m\eta_A-2l\)，将主系数改回 \(m\eta_A\) 只损失 \(2\delta_R J_R=o(1)\)。此前宏观初始区域的领先响应质量得以保留。

**高匹配似然比不再是保留观察内的一类查询**：首次这样的答案之前观察已经停止，且整个第一色丢失质量已经支付。这不表示原未截停的 KL 尾可忽略，它仍可能很大或无穷。本批证明的是几乎全部成功响应在较短观察上仍必须产生对数信息；余下不匹配源或长绕行成本的上界仍未证明。

主线下一项是这个实际余项的上界，或同一实际停止 active pool/剩余图能量的原平均支付。独立备选仍是原固定 \(L\) plane-count 的 weighted fine-count KL，保留 P27 粗熵结果与 P28 两项接口限制，没有新开初始矩或有限图目录路线。

| 原始义务 | 当前状态 | 尚需内容 |
|---|---|---|
| O1 固定纯幂与正幅度 | OPEN | 同一指数和归一化覆盖全部实数细网格。 |
| O2 全标度场与全部矩 | OPEN | 同一固定归一化下的唯一场极限及全部混合矩。 |
| O3 非高斯性 | OPEN | 原模型固定正 witness 及其到最终场的转移。 |
| O4 OS 与聚类 | OPEN | 同一最终场上的完整公理组合。 |
| O5 Möbius 相关层级 | OPEN | 光滑、精确归一化及包括 SCT 的协变。 |

即使今后在该 H 假设族排除小缺陷分支，其他全实尺度、场/矩与共形步骤也须分别建立。

## 7. 独立审阅与来源边界

[完整独立非作者审稿](../work/review-p29-matched-likelihood-censoring.md)和[精确版本记录](../input/peer-audits/p29-proof-review.json)绑定 MC1–MC33 全文。审阅者 fresh 全读 IP 的 490 行，其他输入复用明确记录的既有完整审阅并核对身份。root 与 native 的数学校正、重建和证明贡献属于作者工作，不计为独立审阅。

[个别来源记录](../input/sources/ns-matched-likelihood-censoring.json)将所有实际前提固定到已发布 P28 内容 commit；[本批总记录](../input/sources/p29-censored-query-information.json)区分初始远端核对与数学来源。冻结稿开头如实保留写作时 P28 发布尚在完成的顺序，当前采用由实际 commit 与 ledger 记录，未改动该历史文字。没有新的外部 primary 定理、peer 定理或数值/符号/枚举程序被用作证明。

<!-- P29_VALIDATION_START -->
实际完整装配检查已通过：索引 1,229 个文件、106 条当前记录、218 个 claims、61 个 sources；核对 700 条来源/依赖路径、695 个 blob pins、2,854 个本地 Markdown 链接。13 项 negative controls 及 10 组、46 个成员的恢复字节核对均通过。生成状态已刷新；这些检查只验证声明的结构、来源身份和字节，不认证数学正确性。完整数学审阅另见本页绑定审稿。
<!-- P29_VALIDATION_END -->
