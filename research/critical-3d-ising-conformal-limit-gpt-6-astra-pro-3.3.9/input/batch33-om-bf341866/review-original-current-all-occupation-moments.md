# OM＋AM59 前提采用：完整非作者独立审阅

Ising 3.3.5，2026-10-12 UTC。审阅者：`/root/review_current_occupation`。
数学作者为 `/root/advance_current_occupation` 与 `/root`；两位作者的工作均不计独审票。
本审阅者未参与六件冻结对象的证明形成，本稿是该自然六件包的一次新的完整非作者数学审阅。

**结论：PASS；需要修改冻结对象的 required 项为 0。**
范围为 OM1–OM31、各节无编号证明、全部有序重复标签与零通道边界，
以及 OA1–OA2 和附注中以 AM59 内部证明替代原外部前提的完整接口。
本次新增完整 OM 独审票 **1**；不转移 OC3、OC4、AM59、Z/E 或 WPT 旧票，
不增加这些旧包的数学票。附注单独阅读不能产生本票。

**必要使用域：OM28 的重复自旋恒等式按 OM10–OM11 的正阶微分范围在 `r≥2` 使用。**
它不适用于 `r=1`：此时左边是 `U₂(s_t,s_t)=q_t`，空的右边为零。
原稿实际调用全部在 `r=3,4,5`，而一阶质量情形由 OM16 的零阶恒等式单独处理。
因此该使用域说明不改变任一实际证明或常数，不要求改写已经冻结的正文。

## 1. 精确审阅对象与阅读边界

原三件在 `occupation_research/fifth_followup/`；新增前提附注三件在
`occupation_research/om_am59_adoption/`。以下身份由本审阅者重新计算：

| 对象 | B / LF | SHA-256 | Git blob |
|---|---:|---|---|
| original-current-all-occupation-moments.md | 31822 / 732 | `91ce30f819ebbb4f062dd23ef23bea56ee4e92ab8d5ebe53a3433d867f7cd777` | `453bb1a9849a4697717470f5b80b214584a3deb8` |
| original-current-all-occupation-moments-source.json | 45813 / 1080 | `bf46a00938b081075f80691d3f633d02f332ce51530e544648e373d6a9d3c5bb` | `7bf325ef28dc2779cc848f0fe4deba1915fcc6e4` |
| original-current-all-occupation-moments-author-freeze.json | 7666 / 146 | `f8e3a0a90cd51b53dc2d64d34a45545522937b65a0bdeccf68ffb952a250fceb` | `141a959ba3b20ef5af4da3b89edb26833e1da42f` |
| om-am59-premise-adoption.md | 7325 / 146 | `c95b804acda854472f339e1d6d4f072c519dea06855a86069d50725a18b0540c` | `8d0cb20cb517c0cd73184615addf13ec83e37b85` |
| om-am59-premise-adoption-source.json | 14087 / 415 | `ae6c5f44c1d1977e6c686081160ef1ac927d436f85078a6e6fa09af2475e87ac` | `cadae2aa4cea0bb907c1d313cab7f71f4cc14c1b` |
| om-am59-premise-adoption-author-freeze.json | 4906 / 132 | `f75a805edc950ac10b14adff1bbc387319181f2023856935cadff41131d5d388` | `8a9dfbc0a73738989cc6f773e97c231797694da2` |

OM 正文实际完整读取 1–245、246–490、491–732 LF，准备阶段一次、
正式逐证明核对时又完整一次；source 完整读取 1–270、271–540、541–810、811–1080 LF，
freeze 完整读取 1–146 LF。OA 正文 1–146 LF、source 1–220 和 221–415 LF、
freeze 1–132 LF 均为本次完整实际读取。上述全部输出无截断。
作者自己的新读、旧读和截断补读记录没有被转记为本审阅者的阅读。

直接旧证明的实际阅读与使用如下；完整阅读不等于对稿内一切其他结论另投新票。

| 旧输入 | 本审阅者实际范围 | 此次证明用途 |
|---|---|---|
| RP，root-pair-posterior-budget.md | 先前完整 267 LF，当前身份及 canonical＋一 LF 关系重核 | 原 current 法则、全实场协方差式与 RP8 |
| HM，gram-component-second-moment.md | 先前完整 387 LF，含最近合并审的完整刷新；当前身份重核 | 原四阶 fixed matching、删除矩阵和旧界范围 |
| DC，gram-deletion-covariance-fee.md | 先前完整 154 LF；当前身份重核 | 零延拓及旧四阶前提范围 |
| Z，zero-field-sixth-and-energy-curvature.md | 本次新完整 1–200、201–348 LF | Z8–Z10 的精确八项选锚式及原优先权 |
| E，zero-field-eighth-tensor.md | 本次新完整 1–250、251–486 LF | E15 的旧全阶点态递推及其明确停止处 |
| AM59，all-order-coupling-monotonicity.md | 先前完整 341 LF，本次又完整 1–90、91–174、175–341 LF | 直接重构 AM1–AM21 的有限模型证明，不凭旧 PASS 接受 |
| AM59 source | 先前完整 266 LF，当前精确身份复核 | 固定来源、作者和证明边界 |
| OC3 七件 | 原独审及真实接收时均完整实读；当前原件保护 | 原 law/RP8 已复现接口、三阶 10 的旧范围 |
| OC4 原 main/source/freeze/review/evidence | 原完整独审时实读 498/598/97/341/786 LF；当前保护 | 四阶 188 与第五阶旧 OPEN 的历史边界；不是 OM 上界前提 |
| WPT 三件 | 原阶段完整实读 440/132/78 LF；当前固定 pin 身份保护 | 路径结果和优先归属，未作 OM 上界前提 |

AM59 的 Git 为 `46c8717eda97e0b68b39a30870c454fee9cbeb36`，source 为
`1e0763bcc81f4e29c03809c81d4e392d62941efd`；精确只读缓存来自 checkpoint
`62990e040e160b802fbe00f9ccb04153aae9182e`，并与实际 merge
`eeae4e81405a754d0312424f293e7496583c1cb0` 的树及收据绑定一致。
Z/E 的当前字节分别是 14434 B / 348 LF、21914 B / 486 LF，
Git `9723df8ef9c29c3045dd9116aa576f0a7bccaaa0`、`dc1eb4acf6a9715b2d8f721e7e39cac27e3e42ab`，
与该固定 merge 完全相等。RP/HM/DC/problem 的当前缓存只多一个末尾 LF，已在内存准确验证；未改缓存。

原 OM 来源中的 Z/E 旧 review、OA 来源中的 AM59 两份旧 review 及其来源、intake、
作者 CO 的合并审及证据，本审阅者没有据此声称新的全文阅读或继承票数；
其身份受保护，实际数学输入是亲读过的正文证明。OC4 后续作者接收材料也只按其当前身份保护，
不伪称本次全文接收。

官方 [CJN v2](https://arxiv.org/html/2207.12247v2) 的模型、定理和重复标签处理，
本审阅者先前实际读过返回区间 0–189、575–768，包含模型/定理 41–70 与重复标签 629–714。
没有全文重审其 Sections 2–3；本次未作新的远端读取，不宣称核过完整 Shlosman 或 Sylvester 原文。
自然六件包的内部前提链由下节直接核验的 AM59 供应，CJN 辅助断言的历史审计没有被覆盖。

## 2. OM1、OM4–OM7：法则、归一化与 source 支付

有限 loopless、零场自由 pair ferromagnet、有限非负耦合及
`w≥0, F=Gw, q≥0, q_iF_i≤w_i, F_k>0` 是全过程保持的条件。
根是未乘 `sqrt(q_k)` 的物理自旋；没有一步除以 `q_k`。
对 `x=k`，源奇偶相消只使源集合为空，标记根及 `W_kk({k})=1` 保留。
完整整数 current 权重包含一切正偶数占据，完整 union 组件亦包含 vacuum 延长。

归一化 `Z_U=2^{-|U|}Σ exp(...)` 的零场 current 展开没有额外二的幂。
对每个 source endpoint，组件外的两份 current 恰产生 `Z_{C^c}(0)^2`，
故 `Q_k(C)=a_C² Σ_x w_x W_xk(C)/F_k` 与原混合法则相同且总质量为一。
零相关 channel 用未归一化权重解释；只在总 `F_k>0` 时形成 Q。

OM6 的正权组件恒等式可由 AM59 §§2–3 的同一有限 current 计算再次确认：
在非负场加 ghost，固定带标签总 current 后交换根至 ghost 路径的两色，
把两个均值的乘积恰减去；余下根组件与 ghost 不连，组件外因子为 `Z_{C^c}(h)^2`。
先乘回配分函数，再用有限整函数恒等式延拓到全实场，不引入 signed current 概率。

RP8 在 OM5 中的完整 source 版本准确。作为接口复核，令
`mathcal L=(1/2)Δ+E_h(s)·∇`，则有限自旋的精确微分给
\[
\mathcal L\operatorname{Cov}_h(X,\sigma_k)
=-\sum_m q_m\operatorname{Cov}_h(X,\sigma_m)
                         \operatorname{Cov}_h(\sigma_k,\sigma_m).
\]
对组件 `H=e^{2φ}`，用 `∇φ=-d` 与
`Δφ=-M+|E_hs|²-|\widetilde E_hs|²`，直接得
`mathcal L H=-H(M-|d|²)`。将 OM6 对原 `w_x` 线性相加即是 OM5。
这里 F、Q、q 都是固定零场数据；组件个数有限，因此所有固定阶微分可以直接交换。
未使用正时间预算或新的观察实验。

`B=A-T` 在零场逐项非负、对角线为 `q_i 1_{i∈C}`，所以 `tr B=M`。
这些事实不蕴含 B 的 PSD，证明也没有使用这种顺序。
正权根组件只在 k 的正耦合连通块内；有 source 的该块上各 `F_i>0`。
不相关的 source-free 块在 B、组件比值和 mixed source 累积量中消失，
其 rates 无需满足全图的额外谱帽。

唯一链支付为 `GD_qF=G(qF)≤Gw=F`。G 和 `D_q` 非负，反复左乘给
`H_n=(GD_q)^nF≤F`，没有 trace、体积、源范数或最小正根 rate 的损失。

## 3. OA1–OA2、OM8–OM11：内部前提没有循环

AM59 的源头是两点函数的完整 current 非负展开 `S_1`。
精确协方差组件式的 `2m` 个带标签场导数给
\[
U(u,r,L)=\sum_C\omega_{ur}(C)\mathcal P_C(L),\qquad
\mathcal P_C(L)=\sum_{\pi\text{ even}}2^{|\pi|}\prod_{B\in\pi}D_C(B).
\]
该式首先是允许最高删除差带符号的多项式恒等式，不预先假定全阶正性。
在阶段 m，只已有 `S_j(j≤m)` 与 `M_j(j<m)`：较低删除差非负，
最高 `D_C(2m)` 仅用 `D_C(2m)≤U_Λ(2m)`，其依据是补图的 `S_m`。

标记导数列表中的 v 所在块，把它写成 `{v}⊔S`，S 为奇数个 occurrence。
剩余多项式阶数至多 `2m−2`，非负；因此允许只向上替换标记块。
组件求和仍是同一 marked pair 的较低阶精确式，给 AM17 的系数 2。
在 A 的 `2m` 个 root occurrence 上平均，固定 S 的系数为 `(2m−|S|)/m`；
交换额外 u/v 后取补集，再平均得到 `|S|/m`，两式的算术平均系数恰为 1。
于是 `U(u,v,A)≤mathcal C_uv(A)`；精确 coupling 微分是
`∂_J U(A)=mathcal C_uv(A)−U(u,v,A)`，先推出 `M_m`。
此后才取得最高删除差非负并由组件多项式推出 `S_{m+1}`。
原 induction 的起点、所有系数、有限求和和这一次序均成立。

因此 AM59 对所有有限零场 pair 图、重复 physical pins、零耦合给 OA1。
删图时，全部 pins 留存则切断所有触及 C 的耦合、保持补图边不动并积分单调性；
任何 pin 被删则其补图 observable 为零，由完整模型符号得到 OA2。
保留的孤立自旋仍是真自旋。先展开完整 `X=Σ w_x σ_x` 再相加，
以及乘上各 slot 的非负 `sqrt(q_i)`，均合法。

OM8 的独立自旋基线准确：不同独立物理自旋混合的 joint cumulant 为零，
所有 occurrence 同点时是 Rademacher cumulant，不能全部宣称为零。
`(log cosh)''=1−((log cosh)')²` 的正阶带标签微分给
\[
K_r=\sum_{s\text{ odd}}{2r-2\choose s}
 K_{(s+1)/2}K_{(2r-1-s)/2},\qquad r\ge2,
\]
以 `K_1=1` 开始，各项正。该标量计算不借用高阶 Ising 符号。

OM11 由 `∂_J K=K_ab+K_aK_b` 取 `2r−2` 个导数得到；
零场只留下两个 first derivative 因子的奇数分配，乘符号后首项是 `−U₂r`。
`M_{r−1}` 给 OM10。缺边可以在零处加入，重复锚则是 `σ_a²=1` 的常数耦合恒等式，
不是对自环调用外部定理。选到 X 时先展开 source，每项仍只有一次 X。
四阶的两个奇子集不可合并丢系数，给 `K_2=2`。

这完全实现 OA 的替代接口。原 OM 用 CJN 的历史表述仍然如实保留；
新六件采用链使用已经直接核验的 AM59，而不假装修复了 CJN 的被审计辅助步骤。
Z8–Z10 和 E15 的点态递推保持原作者与优先权，OM 的新内容是下一节的连通收缩。

## 4. OM12–OM13：每一个拆分项都保持连通

网络必须是正文给定的**连通**二分 incidence multigraph：
两个外 endpoint 各一次，n 个内部形式变量各两次且各携带一个 q，
每个因子有正偶数个端口。物理取值尚未赋予，形式变量之间可随后取同一点。
以下论证在赋值前完成，因此不会丢弃任何物理 diagonal。

1. 全图恰有两个奇度顶点，故有 root-to-source Euler trail。
   一个 `2r≥4` 因子被访问 r 次。取相邻两次访问的离开与返回端口 a、b，
   中间的 trail 不再经过该因子，在因子外把 a、b 连通。
   若两端口属于同一内部变量，外段就是经过该变量的两条 incidence 边，仍合法。
2. OM10 的每一个子集项均把 a、b 分到不同子因子，原外段因此连接两子因子。
   删除旧因子后，每个其余连通分块至少有旧入射端口；这些端口仍附着某一子因子。
   因两子因子已经互通，没有其他分块会被遗落。
3. 每个内部变量仍只出现两次且仍有一个 q；两个 endpoint 仍各一次。
   `Σ_f(r_f−1)` 每拆一次减一，两个子半阶均比被拆半阶小，所以归纳终止。
   选锚按形式图进行，不依赖 spin 值，不改变 summation weights。
4. 全部因子二价时，连通且仅两端点一价的图是单条链。
   独立闭环不能与该链相连而不产生高于二的度，所以没有游离 trace。
   沿链每个内部变量恰访问一次，最后一次完整 source 收缩是 F，结果正是 `H_n`；
   n=0 时是 `Cov_0(σ_k,X)=F_k`。

每个大小 s 的 occurrence 子集产生
`K_(s+1)/2 K_(2r−1−s)/2`，其个数是 `binom(2r−2,s)`；
总和由 OM8 恰还原 K_r。因此网络上界为 `(Π_f K_r_f)H_n`。
特别需要因子外的连接；任意预选两个端口未必足够。
这证明的是整体网络收缩，不能抽走网络上下文后解释为任意高阶 fixed matching。

## 5. OM14–OM17：完整 source 计数和组件正项抽取

`Δ^(n−1)` 的 `2n−2` 个 occurrence 保持成 `n−1` 对指定重复标签。
每个重复对两次导数的 `sqrt(q)` 合成一个 q；加上 S 中的 m，恰为 n 个内部变量。
在 Leibniz 项中，分到第一协方差 `2a` 次导数的选择数为 `binom(2n−2,2a)`。
两个因子半阶为 `a+1,n−a`，符号乘积为 `(-1)^(n−1)`，
两因子由共同 m 相连。root 与 source 各保持一个 endpoint。
故逐个完整网络应用 OM12 得
\[
0\le(-1)^{n-1}\Delta^{n-1}S_k(0)
\le\sum_{a=0}^{n-1}{2n-2\choose2a}K_{a+1}K_{n-a}H_{n,k}
=d_{n-1}H_{n,k}.
\]
最后一个等号是 `sech²` 的平方的精确 product rule；不是以一自旋数值代替一般图估计。

组件端，`φ^(2r)=(-1)^r D^(2r)`，`d^(2r−1)=(-1)^(r−1)D^(2r)`，
其他 parity 的导数为零。H 的每个指数分拆项总符号为 `(-1)^a`，系数为正。
L 的正阶 `2b` 导数把奇阶 `2a−1,2c−1` 分到两个 d，`a+c=b+1`；
加上 L 中的负号后总符号恰为 `(-1)^b`。其 order zero 是 M。
所以 HL 的全部带标签 `2n−2` 阶项在取出 `(-1)^(n−1)` 后非负。

保留 L 的零阶 M，并在 H 中只选 `n−1` 个指定重复对各自成块的那一个 partition，
得到 `2^(n−1)M Π_j B_(i_j i_j)`。这是一个有标签 partition，只出现一次，
没有额外 factorial。对这些指标求和就是 `2^(n−1)M^n`，因为 `tr B=M`。
不需要 L 在其他场处非负、不需要 B PSD，也不使用坐标凹性。

由有限 OM5 得
\[
2^{n-1}F_kE_QM^n\le(-1)^{n-1}\Delta^{n-1}S_k(0)
\le d_{n-1}H_{n,k}\le d_{n-1}F_k.
\]
只除以正 F_k。这证明所有整数阶的 OM2；`q_k=0`、q 的其他零坐标、
重复 source endpoint 和原 source-free 分块都没有新增例外。

## 6. OM18–OM19：正项求和、常数和 UI

`sech²` 的 `2a` 阶零点导数是 `(-1)^aK_(a+1)`，所以 `d_m≥0`。
`sec⁴ z` 的系数为 `d_m/(2m)!`，在 `|z|<π/2` 收敛。
取 `z=η/sqrt(2)`，`0≤η<π/sqrt(2)`，Tonelli 与 OM2 给
\[
E_Q\cosh(\eta\sqrt M)
\le1+2\sum_{n\ge1}\frac{d_{n-1}z^{2n}}{(2n)!}
=1+2\int_0^z(z-u)\sec^4u\,du
=1+\tfrac13\tan^2z-\tfrac43\log\cos z.
\]
积分由 `∫sec⁴u du=tan u+tan³u/3` 再积一次核对；z 的取值与收敛半径准确。
`e^x≤2 cosh x` 给 OM3 的第二式。它不使用观察时间 Taylor 级数或复杂场 current law。

手工递推核得：

| n | K_n | d_(n−1) | C_n |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 4 | 2 |
| 3 | 16 | 56 | 14 |
| 4 | 272 | 1504 | 188 |
| 5 | 7936 | 64256 | 4016 |

其中 `K_4=12·16+20·4=272`，`K_5=16·272+112·32=7936`，
`d_3=2·272+30·2·16=1504`，
`d_4=2·7936+56·2·272+70·16²=64256`。
先前 OC3 裸三阶 10 比一般公式的 14 更强；四阶 188 与 OC4 同数值，
不构成 OC4 新票或新的 sharpness。这里所有质量常数和 η 范围均未声称最优。

对每个固定允许的 η>0，Markov 给 `Q(M≥L)≤B_η exp(−η sqrt(L))`。
对任意固定实 p>0，选整数 n>p，则
`E[M^p 1_{M>L}]≤C_n L^(p−n)`，从而该有限模型族所有固定幂均 UI。
这比仅使用 OC3 的 p<3 范围多，来自新的更高整数阶证明；不倒改 OC3 的原审范围。
此平方根指数估计没有推出任一固定正 λ 的线性 `E exp(λM)` 普适上界。

## 7. OM20–OM27：双 U6、两种拆分和全部 36 项

暂用未加权 G、T、B。四场微分原 OM6 的指数分拆恰为
\[
U_6(a,b,c,d,e,f)=G_{ab}E_{Q_{ab}}
 \left[2D_4(c,d,e,f)+4\sum_{\text{3 pairings}}B_{uv}B_{st}\right].
\]
`D_4≥0` 由 k=2 删除前提给出，故这里一般六阶符号已经得到，不需要 k=3。

OM21 的 raw even-product coupling 导数由完整两 current switching 给非负的
`1_{u not connected v}` 权重，分母是 `Z_*²`；没有引入 current FKG/BK。
全部 surviving raw pins 可先按 parity reduction 化成 A 后比较切边；
若 pin 被删，则其零 observable 乘积为零，而 full even moment 非负。
这两个分支的顺序重要：不能先把已删的同点一对约成 1。
相同 coupling endpoints 的形式常数微分为零。

由 `U_4=Σ GG−m_4`，得 `0≤D_4≤Σ(GG−TT)`。
每个 pairing 有 `GG−TT=GB+BG−BB`，且 `2BB≤GB+BG`，所以
`2D_4+4Σ BB≤3Σ(GB+BG)`。
再用 `G_ab E_Qab B_st=U_4(a,b,s,t)/2`，恰得六个 coefficient `3/2` 的 OM23。
零相关 channel 只用未归一化式，重复锚用 marked `Q_aa`，source 先线性展开；
没有对零相关或 root rate 作除法。

对 V_k 第一因子用同锚 k,m，六个选择由内部四标签置换可令 covariance 为 G_ij，
余因子为 U4(k,m,l,t)。第二因子的锚选 i,j，四余标签为 X,m,l,t：

| 第二次选到的 pair | 每个首选的项数 | 连接关系 |
|---|---:|---|
| `{X,a}`，a∈{m,l,t} | 3 | 两个第四因子共享余下两个标签，source 经 a 接入；G_ij 接在第二因子 |
| `{a,b}`⊂{m,l,t} | 3 | 两个第四因子共享剩余 c，source 在第二因子；两 covariance 均有已接入端口 |

因此六乘六的 36 个形式图均连通，都有五个二价内部变量和两个四阶因子。
四阶网络成本逐个为 `K_2²H_5=4H_5`；计入两次 `3/2` 得
`36·(3/2)²·4H_5=324H_5`，完整验证 OM25。
同点赋值不减少这些带标签项数。

更强的 OM26 是 Z8–Z10/E15 旧八项式，选锚分别落在两个孩子中。
仅对度 2/4/6 的网络应用已证外路归纳，就给
`V≤K_3²H_5=256H_5`、`N_(6,4,2)≤32H_5`、`N_(6,2,2,2)≤16H_5`。
最后一型正文代表中的 G_ij 已经是第六因子外连接 i,j 的 covariance，
选这两个锚后全部八项仍连通。任意 U6 三对 fixed matching 并未被假设。
324 的首条路线有独立完整证明，但不是 256 或一般全阶界的前提。

## 8. OM28–OM31：仅 k=2 的五阶分支也完整成立

本节首先固定必要使用域 `r≥2`。对 `s_t²=q_t` 的形式常数耦合，
正阶 field 导数为零；沿 OM11 的有标签 product rule 得 OM28 的**等式**。
两个端口各带一次 `sqrt(q_t)`，无需额外 q 系数。
等式在尚未知道一般高阶符号时也有效，但不能用于 r=1。

六阶重复配置以 OM28 分为八个 covariance–fourth 乘积，
full 和 complement 各有同一等式；各低阶因子及其 deletion differences 非负，
故得到所需重复 D6 符号。若八阶配置至少有三个指定重复对，拆一对后余六个 slot
至少保留两个完整对；六阶孩子取得其中五个 slot，加上一个 anchor。
删去至多一个 occurrence 不能打破两个对，所以该六阶孩子仍有重复。
其他孩子是二阶或四阶。于是所有乘积 full≥complement≥0，得到这一限定 D8 符号。
任何删 pin 的项则用 full 正展开与 complement 零 observable。

五阶组件的八个 derivative occurrence 来自四个指定对。可能出现的高阶块恰如下：

| 组件块 | 获得的标签 | 已支付的删除符号 |
|---|---|---|
| φ 的六阶块 | 四个变量中的六个 derivative occurrence | 至少一个重复对的 D6 |
| d_u 的五阶导数 | 四个变量中的五个 occurrence，再加 u | 至少一个重复对的 D6 |
| φ 的八阶块 | 全部四个指定对 | 至少三对的 D8 |
| d_u 的七阶导数 | 八个 occurrence 中的七个，再加 u | 至少三完整对的 D8 |

其余块最高四阶。因此 §5 的全部 HL 符号证明在此只需上述限定 D6/D8，
即可保留指定 pair partition，得到 `Δ⁴(HL)≥16M⁵`。
没有在非重复任意八阶配置上调用更强删除定理。

source 的初始 profile 为 `2+10,4+8,6+6,8+4,10+2`，
系数 `1,28,70,28,1` 来自 `binom(8,0/2/4/6/8)`。
每个因子起初只有一个外 endpoint，后续拆分不合并 endpoint 集合，故始终至多一个。
全图只有五个内部形式变量，每个度二；八/十价因子至多涉及六个不同形式变量，
必有内部变量的两个端口在同一因子中。对这两个端口使用 OM28：
它们通过该内部变量连接，故每个孩子项保持连通且保留原 q。

这里应先作完**精确**重复展开，直至因子最高六阶，然后才使用低阶正性和网络不等式。
这样无需预先假定初始任意 U8/U10 为正，也无需在未知符号的余因子上乘不等式。
严格降低的拆分复杂度保证终止；每次标量成本由 OM8 精确汇总，
K4/K5 在此是有限展开的系数成本，而非偷偷引入的高阶物理符号前提。

低阶剩余网络只用 OM26、covariance 比较和四阶不等式，给
\[
\Delta^4S_k(0)\le
\{2K_1K_5+56K_2K_4+70K_3^2\}H_{5,k}
=64256H_{5,k}.
\]
与组件 16 及原 OM5、OM7 合并，`64256/16=4016`，即 OM31。
一般六阶非负由 OM20 提供；这个限定分支不要求 k=3，也未使用 OC4 的数值 188。
在自然六件包中，AM59 的 M2/S2 另外明确支付它所用的 k=2 接口。

## 9. 采用范围、优先权和最终保护

本票确认的是一般有限模型的原根 current 质量全整数阶界、所有固定实正幂 UI、
显式平方根指数矩，以及正文所列连通网络/双六阶和仅 k=2 的五阶结果。
RP/NW/NL 原 law 和 RP8、HM/DC 四阶接口、Z 八项式、E15 点态递推、
AM59 内部单调性证明及 WPT 路径结果均保留各自作者和实际范围。
本审阅者不凭作者或旧 review 的 PASS 替代这里的直接证明核对。

旧 OC3、OC4 冻结对象保持字节不变，数值 10、188 的旧票不重复计数。
本六件作者 CO/root 仍不能投其独立票；AM59 的两个原审也不转成 OM 票。
原 OM 与 OA 冻结时的 candidate/pending 状态是历史记录，由本新审稿及随后真实作者接收补充，
不倒改 source 或 freeze。

Q 的质量结果不等于原 Gram 加权 Π 下的联合质量定理。
CO/root 的另一个 Π 新稿不是输入；没有支付共同输出 `p_t³`、inverse-Gram、
moving 第四张量或 signed Hessian/score 的原正时间预算。
没有正半径观察时间 Taylor 结论，没有固定小正 λ 的线性质量指数预算，
也没有新的无限体积、全实网格、唯一性、非高斯性或共形全极限证明。
原题的全部三维结论继续 **OPEN**。

本次仅写本审稿与其新的 evidence；未改任何六件冻结对象、旧输入、其他 unit 或远端。
没有数学程序、枚举、模拟或符号计算；`uv run` 仅作 JSON、字节、LF、Git 和来源绑定检查。
AGENTS 31 LF 的此前实际全文阅读继续遵守，未读 AGENTS2 正文。
六件及 OA 的 12 直接旧对象、OM 的 29 继承旧对象共 44 个不同保护文件初验全部一致，
四个 canonical＋一终止 LF 关系也已精确在内存核验。

随附 evidence 逐件记录当前身份、实际新读/旧读/仅身份检查的区别、证明覆盖与该必要 `r≥2` 域。
最终交接前完整实际读回本稿和 evidence，再核上述冻结保护；
最终两个新文件的 B/LF/SHA/Git 在交接消息中报告，避免自哈希循环。
