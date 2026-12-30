# P30：任意实际源的信息分割、双顶点界面与多附件支付

**Ising 3.3.1。原始三维临界 Ising 非高斯共形标度极限尚未解决，O1–O5 全部开放。** 本批在同一个原 NS 试验及 P29 停止观察上，证明两组新的实际信息成本上界：任意可行源都有一个由普通删边损失支付的非负成本部分；具有指定分离结构的源，其完整查询成本可以支付。余项仍是原模型中的实际非负成本，其累计平均尚无所需上界。

## 发布状态

<!-- P30_PUBLICATION_START -->
本批内容已在 2026-10-09T01:07:56Z 发布为 [提交 ddeaa1d](https://github.com/TheorySwampland/ising-model/commit/ddeaa1d4e58e4f43676a6be3272ab8557f7742b1)，实际父提交为 `3ead7f4c655e240d01ef94aed1f01f8525aef24a`，tree 为 `abee5f3e91f9e65b989bd7df1d6b59c1f40ef56b`，本 unit tree 为 `9dfa492f7a659fcdec420bcbfd8fb6210ca58a96`。从实际最新父 tree 只更新了本 unit 的 18 个路径，其中 13 个新增、5 个既有文件更新；删除数和其他 unit 变动数均为零。非强制 expected-head 更新成功，初始核对到实际父提交间的 39 个 peer blob 变化完整保留。

在 2026-10-09 01:08:42 UTC 对全部 18 个变动文件逐一按不可变 commit 回读，文本与 Git blob 均完全一致；完整父子 tree 的差异恰为这 18 个路径。本地全部 1,242 个本 unit 文件与内容 tree 再次逐 blob 一致。该内容回读事实由[机器记录](ns-source-information-payments-2026-10-09.json)保存。本次后续回执只更新已经发生的内容发布事实与记录状态，不预报回执自身的提交或回读。
<!-- P30_PUBLICATION_END -->

## 1. 原始目标、当前成果与远端连续性

[原始题面](../input/problem.md)指定三维最近邻、单位耦合、零外场的临界无限体积自由态。所求不是仅有某个方差归一化的子列极限，而是同一个固定指数和正幅度下的完整联合命题。各义务及当前边界仍按[研究计划](../input/research-plan.json)分别判断：

| 原义务 | 当前可用成果与缺口 |
|---|---|
| O1：一个固定纯幂和归一化常数，且 \(1/2<\Delta_\sigma<1\) | 已有必要指数限制和尺度选择工具；尚未构造所需固定指数、固定正幅度并排除慢变因子。 |
| O2：沿全部实数网格的 \(\mathcal S'(\mathbb R^3)\) 收敛及所有 Schwartz 混合矩 | 已有归一化切向场的紧性、非零性与合格子列矩极限；指定纯幂下唯一完整极限仍未证明。 |
| O3：同一最终场非高斯 | 本批推进原 NS 查询信息的实际支付；仍没有所需一致正四阶缺陷，且最终场的构造和转移义务仍在。 |
| O4：完整标量 OS、欧氏对称和聚类的合取 | 已有归一化切向场的对称与反射正性证明；指定最终场及全部所求性质的联合结论仍缺。 |
| O5：光滑分离点相关函数、精确二点归一化和全部允许的 Möbius 协变 | 已有合格归一化切向场的分离点解析代表；特殊共形变换及指定最终场的完整相关函数层级仍未完成。 |

P29 的[内容提交 79e3bb3](https://github.com/TheorySwampland/ising-model/commit/79e3bb3b82b0909a79f5f83135f84f4e3f225b27)与[回执 9068123](https://github.com/TheorySwampland/ising-model/commit/906812314bd65c6f0d025415d69c142402224b29)已逐文件回读。本批初始只读 main 为 `cf5a6bf17b80cf14e5503967a5e59f090b0073cd`，tree 为 `6d3c3b3a3db190a98ecf2b9b088bd288d630c7ce`；本 unit 的全部 1,229 个文件仍与 P29 回执一致，own tree 为 `b0970b4fd794a3b981c2486be7b56f2763d304e8`。相对回执的 39 个变化均属其他 unit。

装配前再次只读 main `a001459d35231f05e4138666ceb04658f157270c`，本 unit tree 仍相同。新增的 3.3.4 batch25 只作为随后导航记录，不属于这两份已冻结证明的新增前提。发布从届时实际最新父 tree 构造，使用非强制 expected-head 更新；不使用本地不完整历史推送，也不预设旧会话有未发布成果。

[原十三 unit 地图](../work/continuation-frontier-p26-2026-10-08.md)继续保留全部同等地位。[本次有界导航](../input/peer-audits/p30-bounded-peer-intake.md.txt)及[逐文件读取范围](../input/peer-audits/p30-bounded-peer-intake.json)记录在固定 `866213b` 上对十二个其他目录的更新查看；导航、全文阅读和数学采用分开记录。新采用的 peer 数学内容仅为 3.3.4 T-v2 中完整阅读并重构的有限行列式与 Bernoulli 弦线接口。该接口本身也明确没有支付横向累计平均。

## 2. 保留原概率、原源权和 P29 停止观察

继续使用 [IH](../work/ns-predictable-prefix-information.md)、[SP](../work/single-stop-prediction-budget.md)与 [MC](../work/ns-matched-likelihood-censoring.md) 的原模型。生成源与独立目标源都保留完整 Gaussian 权重，目标点律为
\[
\pi(x,y)=\frac{w_xw_yG_{xy}}{V},\qquad
V=\sum_{x,y}w_xw_yG_{xy}.
\]
普通 NS 删除损失满足
\[
l_R=\frac1V E_\mu\sum_{k<\tau}\Delta_k\le\delta_R,
\quad
\Delta_k=V_{H_k}(w)-V_{H_k\setminus e_k}(w),
\quad
\delta_R=\frac{3V^2-\langle M_w^4\rangle}{2V^2}.
\]

MC 在首次出现既有局部源匹配且第二色似然比 \(L_2>M\) 的查询前停止继续观察。固定 \(M=2\)，其整个第一色截停质量至多 \(2l_R\)，保留成功质量至少 \(2-3\delta_R\)。本批不扩大该匹配测试，也不改变停止时刻 \(S\)。

对原初始响应质量固定为正的四标记区域 \(\mathcal A\)，只在 MC/IP 明确规定的同一 H 假设族上使用
\[
\mathcal C'_{\mathcal A}
 =E_P\mathbf1_{\mathcal A}\sum_{k<S}
 \frac{r_{1,k}}{G_{xy}}
 d_{\rm Ber}(\widehat p_{1,k}\Vert p_{1,k})
 \ge m'_{\mathcal A}\log(1/\delta_R)-O(1).
\]
这里的源权重、剩余图和查询前缀均为实际对象。上面的必要对数下界含 H 前提；下文的局部及删边损失上界在每个固定实数尺度成立，不需要 H 前提。旧的未截停 KL 尾仍可能很大或无穷。

## 3. TK：任意可行源的实际 KL 非负分割

[TK 完整证明](../work/ns-transverse-query-information.md)从实际非桥查询 \(e=uv\) 出发。在 \(H^-=H\setminus e\) 上记
\[
a=g_{H^-}(A_{\rm src}),\quad
b=g_{H^-}(A_{\rm src}\triangle u\triangle v),\quad
N=a+tb,\quad t=\tanh\beta_c.
\]
两次 GKS 给出非负系数 \(A,B\)，使 \(a=A+B\gamma\)、\(b=A\gamma+B\)，其中 \(\gamma=G_{H^-}(u,v)\in(0,1)\)。目标源的两个实际分子分解成对应二端点比较项与有符号残差 \(E,F\)。实际行列式满足
\[
a b_{xy}-b a_{xy}
=(A^2-B^2)(h-\gamma g)+W_{xy},\qquad
W_{xy}=aF_{xy}-bE_{xy}.
\]
该有限代数接口来自完整阅读、重构并保留署名的 [peer T-v2](../input/peer-audits/p30-peer334-transverse-source.md.txt)；本 unit 的原概率、临界通过与停止熵链仍由自己的既有证明提供。

令 \(I=r\,d_{\rm Ber}(\widehat p\Vert p)\)、\(J=r|\widehat p-p|\)。TK 证明
\[
J^0=\Lambda\Delta G_{xy},\qquad
0\le\Lambda\le t^{-2},\qquad
U=[J-J^0]_+\le\frac{t|W_{xy}|}{N^2}.
\]
实际替代路径长度为 \(\ell_e\) 时，[AD](../work/ns-articulation-detour-information.md)给 \(I\le2\ell_e\log(1/t)J\)。因此在 \(\ell_e\le D\) 上，可以直接分割实际成本：
\[
I^{\rm del}=\min\{I,2D\log(1/t)J^0\},\qquad
I^\perp=[I-2D\log(1/t)J^0]_+.
\]
这两个量非负且逐项相加等于 \(I\)。第一项的原平均满足
\[
\boxed{\mathcal C^{\rm del}_z(D)
\le2D\log(1/t)t^{-2}l_R.}
\]
它允许任意实际可行源、任意初始区域及目标依赖的可预测限制 \(z\)。证明先用原 \(\pi\) 消去 \(G_{xy}\) 分母，再在非负目标和内去掉限制，最后使用普通删边望远镜和。没有漏掉晚时源权重，也没有比较实际 KL 与另一个比较概率的 KL。

在每个固定尺度先构成临界律，再取 \(D_R=\lceil1/\delta_R\rceil\)，得到 \(O_t(1)\) 的实际成本支付。横向项被 \(U\) 的实际占用平均控制；这个平均还没有所需上界。

## 4. 两种系数取小值，尾项须同时满足两个条件

Bernoulli KL 的另一条上界只使用原查询概率：
\[
d(q\Vert p)\le C(p)|q-p|,\qquad
C(p)=\max\left\{\frac{\log(1/p)}{1-p},
\frac{\log(1/(1-p))}{p}\right\}
\le2\log\frac1{\min(p,1-p)}.
\]
TK 因而使用
\[
\alpha_k=\min\{2\ell_{e_k}\log(1/t),C(p_k)\}.
\]
在 \(\alpha_k\le K\) 上按同样的 min/正部公式分割实际 \(I\)，删边部分的累计成本至多 \(Kt^{-2}l_R\)。超阈值查询必满足
\[
\boxed{\ell_{e_k}>\frac{K}{2\log(1/t)}
\quad\text{且}\quad
\min(p_k,1-p_k)<e^{-K/2}.}
\]
这是两个条件的交集。稿件没有把其原概率或信息成本判为小量。

令 \(D_R=\lceil1/\delta_R\rceil\)、\(K_R=2D_R\log(1/t)+2\)。TK 保留旧 MC 匹配/无源短绕行并集，对其余查询应用新分割，得到四个实际非负部分：旧已支付成本、新删边成本、新横向成本和系数尾项。前两项均为 \(O_t(1)\)。同一 H 族上因此有
\[
\boxed{\mathcal C^{\perp,\alpha}_{\mathcal A,\rm new}
+\mathcal C'_{\mathcal A,\rm tail}
\ge m'_{\mathcal A}\log(1/\delta_R)-O(1).}
\]
下一项决定性输入应是这两个实际平均的相反方向上界，例如其和为 \(o(\log(1/\delta_R))\)。当前恒等式及局部估计没有提供该输入。

## 5. 双顶点界面上，横向项精确消失

TK 还证明一个完整成本可支付的具体结构。若实际查询根区域含 \(u,v,x,y\)，它与外部的所有边都只从 \(u,v\) 两点接入，且根内没有其他实际第一色源，则条件于根部自旋后的完整源乘积只能是
\[
E[\sigma_{A_{\rm src}}\mid\sigma_{B_{\rm root}}]
=A+B\sigma_u\sigma_v.
\]
这里用的是有限 Gibbs 条件独立和全局偶性，再由原 GKS 确定系数；没有使用条件 GKS。两目标位于根中，故两个目标分子的残差同时为零，\(E=F=W=0\)。保留系数范围内的全部实际查询成本因此属于删边支付部分。

外部源的个数不受限制，源在 \(u,v\) 上的重复记账已排除。界面必须恰在查询边的两个端点；任意其他二顶点分离集不自动给出同一结论。它是可预测的实际结构证书，当前没有证明多数原 NS 前缀具备该证书。

## 6. MV：多个单顶点附件以及查询端点源

[MV 完整证明](../work/ns-multiside-source-information.md)允许实际查询分量由一个连通根和有限多个单顶点附着的连通侧块组成；侧块本身可以无限。查询边和两目标均在根中。对每个附件，先按其内部源的奇偶性确定连接点处的边界，再用对称差定义根部投影源。实际连接点源只计入一次。

高温奇偶配置的限制与粘合给精确分解，所有附件源因子在 \(r,p,\widehat p\) 中消去。若根部投影源为空，则取得原 VQ 系数；若投影源恰是查询边端点对 \(\{u,v\}\)，则用反方向 Bernoulli 弦线取得至多 \(t^{-2}\) 倍系数。两个证书的并集只计一次，得
\[
\boxed{\mathcal C'_{\mathcal A,\mathsf F}(D)
\le t^{-2}K_Dl_R,\qquad
K_D=\log(1+t^{-D-1}).}
\]
空投影部分的系数仍为 \(K_Dl_R\)。与旧 MC 匹配部分取并集，在同一个 \(S\) 前满足
\[
\mathcal C'_{\mathcal A,\rm match\cup\mathsf F}(D)
\le[8\sqrt M+(2\sqrt M+t^{-2})K_D]\delta_R.
\]
固定 \(M=2\)、\(D=D_R\) 后仍为 \(O_t(1)\)。根部端点源情形无需两色源匹配；其源响应可能超过普通两点比，但该权重已经在局部恒等式中支付，未被省略。

MV 对新并集的剩余成本给出单独的必要对数下界。TK 最后一节的四项等式使用旧 MC 并集；本报告保留两份已审证明各自的确切分割，不把二者未经书写的合并等式当作另一个已审定理。

若目标进入带源附件，精确分解会留下
\[
\frac{g_{H_i}(A_i\triangle x\triangle z_i)}
{g_{H_i}(A_i)G_{H_i}(x,z_i)}.
\]
GKS 给它的是下界一，不能替代所需上界。这部分、其他根部源及长实际绕行的成本均未支付。MV 没有给新证书出现频率或原质量的下界。

## 7. 证明审查、临界通过和下一条估计

[完整独立审稿](../work/review-p30-source-information.md)与[冻结身份记录](../input/peer-audits/p30-proof-review.json)分别绑定 TK 和 MV 全文。root 与 p26_native 的 min/正部和归一化讨论属于作者贡献；p26_allocation 与 root 的多附件及端点源扩展属于作者贡献。p26_review 未参与这些新结论的构造，完整重构了两份稿件。唯一修订是 TK26 中缺失的一处 LaTeX 反斜线，修订后字节身份已重新绑定。全文开头保留作者阶段的待审/待发布措辞，当前采用状态由审稿与本批来源记录给出。

[TK 来源](../input/sources/ns-transverse-query-information.json)、[MV 来源](../input/sources/ns-multiside-source-information.json)和[本批总来源](../input/sources/p30-source-information-payments.json)保留精确输入、署名与阅读边界。peer T-v2 全文已读取，但新采用只限于在 TK 中重新证明的有限 GKS/行列式及弦线接口；其 P/N 祖先、完整改变律结论、后续报告和所有引用论文并未因此被宣称重新全文审查。

所有局部恒等式先在有限自由图证明，再对固定真实前缀、有限源与实际结构证书通过临界外盒极限。阈值和存在性证书直接在已经构成的实际临界律上定义。累计估计使用非负求和与原删边预算；没有假设有限平均查询寿命、统一正源分母、阈值指示函数收敛或未证明的无穷熵可积性。无需数值、符号枚举或模拟程序；文件与依赖检查只负责装配一致性。

当前仍只保留一个主路线和一个不同挑战者。主路线继续求实际横向占用与长绕行且极端原概率尾项的累计上界，或同一实际剩余图上的停止能量转移；再多的局部回归恒等式、初始矩估计和固定图例不能替代这个平均支付。不同挑战者仍为固定 \(L\)、原无条件平面计数参考 \(q\)、未重新归一化的 dense 子测度下的细分箱 KL，包含全部溢出箱；[CB](../work/plane-count-coarse-entropy.md)的粗熵支付及 [SM](../work/plane-count-source-move-audit.md)/[RP](../work/plane-count-reflection-gluing-audit.md)的确切边界保持不变。

即使下一步排除了这一明确 H 族上的高斯化，也仍须分别完成原纯幂、全部实数尺度、完整场与矩、OS 及共形转移。没有将这组必要步骤标为已完成。

<!-- P30_VALIDATION_START -->
实际装配检查已通过：1,242 个本 unit 文件、108 条当前研究记录、222 项声明、62 项来源；检查了 717 条当前来源路径及其中 712 个 blob pin、2,898 条本地 Markdown 链接、486 份 Markdown 文件、608 条声明依赖边与 790 处路径引用。13 个负控制及 10 组、46 件既有恢复材料的精确身份检查均通过。该检查只证明登记、链接与冻结字节的一致性；数学依据是上面的完整独立审稿。检查器未修改，没有运行数学模拟或枚举。
回执状态更新后的复核仍通过；本地链接数为 2,899，其余上述数量不变。此处仅记录已执行的装配复核。
<!-- P30_VALIDATION_END -->
