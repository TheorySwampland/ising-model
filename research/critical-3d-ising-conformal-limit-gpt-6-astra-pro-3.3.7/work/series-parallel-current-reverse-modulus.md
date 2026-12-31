# 两端串并联网络的 random-current 反向交会模量

作者形成版 v1；批次候选 041。贡献者：root、peer032。完整新非贡献者审查尚未发生；本文不预记 PASS、作者接受或发表。

## 1. 结论、对象与量词

本文证明一个有限图比较接口。图上的每条标记边具有任意有限非负无量纲耦合 $K_e$，所有 currents 始终使用同一组 $K_e$，外场为零。主体为严格正边；允许零边是为处理连续退化。网络类别严格按第 3 节的两端串联、并联递归定义，不将它替换为未经证明的图论等价分类。

设网络端点为不同顶点 $a,c$，$G_{ac}$ 是该有限自由 Ising 图的两点函数。取四份独立 sourceless currents，记其和的两组为 $X=n_1+n_2, Y=n_3+n_4$，定义

\[
r=G_{ac},\qquad p=\mathbf P^{\varnothing,\varnothing}(a\leftrightarrow c)=r^2,
\qquad A=\mathbf P^{\varnothing,\varnothing,\varnothing,\varnothing}
  [\mathcal C_X(a)\cap\mathcal C_Y(c)\ne\varnothing]. \tag{SPR1}
\]

**定理 A（全部有限两端串并联网络）。** 对任何此类网络、任何上述边耦合，

\[
\boxed{r^2\le A\le E(r):=1-(1-r)^4\le4r.} \tag{SPR2}
\]

常数与边数、最大度、回路数、递归深度及耦合值无关。证明包括精确的二块串联递推和任意有限块并联递推，并保留并联端点奇偶标签的完整配分函数。

**定理 B（实际 source-leaf 有源 law）。** 在这样的网络端点 $a,c$ 各接一条严格正有限耦合的新叶边 $ab,cd$，其中 $a,b,c,d$ 两两不同。使用装饰后整张图上真正的独立 source laws $\mathbf P^{ab},\mathbf P^{cd},\mathbf P^\varnothing,\mathbf P^\varnothing$，定义第 7 节的真交会概率 $q_{\rm true}$ 和四流增强交会概率 $q_{\rm aug}$。则

\[
\boxed{q_{\rm aug}\le1-(1-\sqrt{q_{\rm true}})^4,\qquad
q_{\rm true}\ge[1-(1-q_{\rm aug})^{1/4}]^2\ge q_{\rm aug}^{\,2}/16.} \tag{SPR3}
\]

这是特定、精确可约化的有源几何上的非线性逆比较，不是任意四端点 source laws 的结论。原三维临界最近邻全图不属于这里假定的有限递归网络；原问题仍 **OPEN**。不使用 H2、Gaussian 分支、热侧或磁场估计，也不证明原物理平面的响应正下界。

## 2. 有限 current 规范与所用 switching 的自足证明

设 $\mathcal G=(V,E)$ 为有限无自环多重图；平行边各有独立标记，并在以下乘积中各出现一次。孤立顶点可保留。对整数 current $n=(n_e)_{e\in E}\in\mathbb N^E$，

\[
w(n)=\prod_{e\in E}\frac{K_e^{n_e}}{n_e!},\quad
\partial n=\{x:\sum_{e\ni x}n_e\text{ 为奇数}\},\quad
Z^B=\sum_{\partial n=B}w(n). \tag{SPR4}
\]

约定 $0^0=1$。当 $Z^B>0$ 时 $\mathbf P^B(n)=1_{\partial n=B}w(n)/Z^B$；若 $Z^B=0$，不定义该归一化 source law。任意有限非负 $K$ 下 $Z^\varnothing\ge1$。支持图仅保留 $n_e>0$ 的边，$\mathcal C_n(x)$ 始终含根 $x$，即使它是孤立点。

有限自由零场 Ising law 为

\[
\mu_{\mathcal G,K}(\sigma)=\frac{\exp(\sum_{e=xy}K_e\sigma_x\sigma_y)}{Z_{\rm spin}},
\qquad Z^\varnothing=2^{-|V|}Z_{\rm spin},\qquad
\mu(\sigma_a\sigma_c)=\frac{Z^{ac}}{Z^\varnothing}. \tag{SPR5}
\]

最后两式由各边指数展开并对每个自旋求和直接得到；此处 $ac$ 表示集合 $\{a,c\}$。因此 $r\ge0$，且不同端点、全部有限耦合时 $r<1$：有限自旋 law 对每个构型严格正，故 $\mu(\sigma_a\ne\sigma_c)>0$。如果正耦合支持中存在 $a$-$c$ 路径，沿路径各放一个单位 current 可知 $Z^{ac}>0$，于是 $r>0$。

本文只需以下经典 switching 特例，并在此付完证明：

\[
(Z^{ac})^2=
\sum_{\partial n_1=\partial n_2=\varnothing}
w(n_1)w(n_2)1_{\{a\leftrightarrow c\text{ in }n_1+n_2\}}. \tag{SPR6}
\]

固定总 current $N=n_1+n_2$，其边界为空。将每条边的 $N_e$ 个单位标记，再将各单位涂成两色。给定第一色数量 $n_{1,e}$ 的涂法数是 $\prod_e\binom{N_e}{n_{1,e}}$，恰与恒等式 $w(n_1)w(n_2)=w(N)\prod_e\binom{N_e}{n_{1,e}}$ 匹配。第一色边界是从单位边的二元选择空间到顶点奇偶空间的线性映射；其像恰为总支持图每个连通分量内有偶数个顶点的集合。所有非空纤维等势。因此第一色边界为空与为 $ac$ 的涂法数，在 $a,c$ 同分量时相等；不在同分量时后者为零。总边界为空保证第二色具有同一边界。对 $N$ 求和即得 (SPR6)。零权边无正单位，故也包含在该论证中。

除以 $(Z^\varnothing)^2$ 得

\[
\mathbf P^{\varnothing,\varnothing}[a\leftrightarrow c]=r^2. \tag{SPR7}
\]

这不是 FK 支配或更换温度。若 $X$ 连接 $a,c$，则其 $a$-簇包含 $c$，必与包含 $c$ 的 $Y$-簇交会，所以

\[
r^2\le A\le1. \tag{SPR8}
\]

交换两组独立 currents 同时交换端点，说明 $A(\mathcal G;a,c)=A(\mathcal G;c,a)$。下文可按组合方向给每块定向。

## 3. 网络递归边界与单边基例

**定义。** 两端网络带一对不同的有序端点。基本网络只有一条边及其两端。允许以下有限操作：

1. **串联：** 两个已构成网络 $\mathcal G_1(a,v)$、$\mathcal G_2(v,c)$ 的顶点集仅交于 $v$，边集不交，且 $a,v,c$ 不同；粘合后端点为 $a,c$。
2. **并联：** $m\ge1$ 个已构成网络 $\mathcal G_i(a,c)$ 只共享同一对端点 $a,c$，内部顶点两两不交，所有边仍分别标记；粘合后端点仍为 $a,c$。

本文的结论只涉及具有这样的有限构造树的网络。并联允许物理多边；没有用有效单边替换 current 支持。不给任意指定端点的 $K_4$-minor-free 图、一般树宽二图或无限串并联极限另行作等价断言。

对一条耦合 $K\ge0$ 的边，

\[
Z^\varnothing=\cosh K,\qquad Z^{ac}=\sinh K,
\qquad r=\tanh K. \tag{SPR9}
\]

每份 vacuum current 的边数为偶数；两份之和为空的概率为 $(\cosh K)^{-2}$，故一组打开该边的概率为 $r^2$。两根簇相交当且仅当至少一组打开该边。因此

\[
A=1-(1-r^2)^2=2r^2-r^4,\qquad
E(r)-A=4r(1-r)^2\ge0. \tag{SPR10}
\]

这些式子在 $K=0,r=0$ 仍有效。有限 $K$ 不达到 $r=1$。

## 4. 二块串联的精确 law 与交会递推

考虑 $\mathcal G_1(a,v)$、$\mathcal G_2(v,c)$。全图 vacuum current 限于一块后，其边界至多含共享顶点 $v$：其他顶点的全部邻边均在该块内。然而任何有限图的奇度顶点数为偶数，故 $v$ 也必须为偶。两块限制均为 vacuum currents。权重逐边分解，没有额外顶点因子，因而

\[
Z^\varnothing=Z_1^\varnothing Z_2^\varnothing,
\qquad Z^{ac}=Z_1^{av}Z_2^{vc},\qquad
r=r_1r_2. \tag{SPR11}
\]

有源配分函数的分解同样由端点奇偶决定：左块源为 $av$，右块源为 $vc$。全图每份 vacuum current 的两块限制独立；四份 currents 的全部块限制也独立。记 $p_i=r_i^2$，$A_i$ 为相应块的四流交会概率。

现在对全图 $X$ 的 $a$-簇按“是否在左块到达 $v$”作互斥划分：

* 若 $X$ 不从 $a$ 到达 $v$，其根簇完全留在左块。$Y$ 的 $c$-簇要与其相交，必须先在右块到达 $v$，其概率为 $p_2$。此后左块要求局部交会且 $X$ 不跨左块；该事件概率为 $A_1-p_1$，因为局部 $X$ 跨端本身蕴含局部交会。这一情形的概率为 $p_2(A_1-p_1)$。
* 若 $X$ 到达 $v$，概率为 $p_1$，则全图交会等价于右块中 $X$ 的 $v$-簇与 $Y$ 的 $c$-簇交会。如果 $Y$ 到达 $v$，两者已在右块公共端点相交，任何左块再交会不另计；如果 $Y$ 不到达 $v$，它不能进入左块，交会只能发生在右块。此情形的概率为 $p_1 A_2$。

两项仅在不同块之间使用独立性；没有把同一块的交会事件与跨端事件误当独立。故

\[
\boxed{A_{12}=p_2A_1+p_1A_2-p_1p_2,
\qquad p_{12}=p_1p_2.} \tag{SPR12}
\]

等价地，左侧交会事件与右侧交会事件的重叠恰为“第一组跨左块、第二组跨右块”，它们在关节 $v$ 相交，概率为 $p_1p_2$。因此不能把多个块的局部交会概率直接相加。

在 $m$ 块全部 $p_i>0$ 时迭代二块式，还得到校验用公式

\[
p=\prod_{i=1}^m p_i,\qquad
A=p\left[1+\sum_{i=1}^m\left(\frac{A_i}{p_i}-1\right)\right]. \tag{SPR13}
\]

其证明是将 (SPR12) 除以 $p_1p_2$，再归纳。零 $p_i$ 时不用这个含除法的式子，而用 (SPR12) 或原事件定义；第 8 节付清该退化。

## 5. 并联的奇偶标签与完整归一化

考虑 $m$ 个共享端点 $a,c$ 的并联块。全图 vacuum current 在第 $i$ 块内的边界只可能为 $\varnothing$ 或 $ac$：内部顶点必须偶，且两端点奇偶相同。令 $J\subseteq\{1,\ldots,m\}$ 记录后者的块。全图两端偶当且仅当 $|J|$ 为偶。因此

\[
Z^\varnothing=\left(\prod_i Z_i^\varnothing\right)d,
\quad d=\sum_{|J|\ {\rm even}}\prod_{j\in J}r_j
=\frac{\prod_i(1+r_i)+\prod_i(1-r_i)}2\ge1. \tag{SPR14}
\]

全图源为 $ac$ 则 $|J|$ 为奇，故

\[
Z^{ac}=\left(\prod_i Z_i^\varnothing\right)o,
\quad o=\sum_{|J|\ {\rm odd}}\prod_{j\in J}r_j,
\qquad r=\frac{o}{d},\qquad
1-r=\frac{\prod_i(1-r_i)}d. \tag{SPR15}
\]

式中空乘积为 1。这些是源配分函数的精确分解，包括全部 cycle parity；没有把并联桥当作无条件独立 Bernoulli 通路。

一份全图 vacuum current 的标签 law 为

\[
\mathbf P(J)=d^{-1}\prod_{j\in J}r_j,\qquad |J|\text{ even}. \tag{SPR16}
\]

给定一个正概率标签 $J$，各块 currents 独立，块 $j\in J$ 具有原耦合的 $ac$-source law，其余为原 vacuum law。若 $r_j=0$，所有包含它的标签权重为零，不需要定义不存在的归一化 $ac$-source law。

一份 current 若在任意块有源 $ac$，该块的支持必连接 $a,c$：每个支持分量含偶数个源，两个源不能分离。于是它所属的一组 $X$ 或 $Y$ 已跨端，必使两根簇交会。因此，全图不交会强迫四份 currents 的标签全为空。四份独立 current 同时标签空的概率精确为

\[
\mathbf P(J_1=J_2=J_3=J_4=\varnothing)=d^{-4}. \tag{SPR17}
\]

在此条件下，所有块、所有颜色的 currents 独立，且每块都具有其原 vacuum law。接下来核实“全图不交会”等价于“每块局部不交会”：局部交会显然推出全图交会。反之，若每块均不交会，则每块的两组都不能各自跨端，因为跨端立即蕴含该块局部交会。一条全图的 $a$-$c$ 简单路径在首次到达 $c$ 前只能使用一个块的内部，因此没有一组可经多个块绕行获得新的跨端连接。全图 $a$-根簇进入每块时只能从 $a$ 进入，全图 $c$-根簇只能从 $c$ 进入；它们在每块的限制恰为对应的局部根簇。共享端点也不会带来新的相交。故各块不交会的交就是全图不交会。

条件下各块事件独立，得到第二个精确递推：

\[
\boxed{1-A=d^{-4}\prod_{i=1}^m(1-A_i),
\qquad A=1-d^{-4}\prod_{i=1}^m(1-A_i).} \tag{SPR18}
\]

特别是，非空奇偶标签产生的自动交会概率 $1-d^{-4}$ 已在式内。丢弃这一项或把 $d$ 置为 1 都会改变实际 law。

## 6. 包络在两种组合下闭合

令 $E(r)=4r-6r^2+4r^3-r^4$。若两块满足 $A_i\le E(r_i)$，串联递推的系数均非负，故对 $r,s\in[0,1]$，

\[
A_{12}\le s^2E(r)+r^2E(s)-r^2s^2. \tag{SPR19}
\]

直接手工展开并因式分解得

\[
\begin{aligned}
E(rs)-s^2E(r)-r^2E(s)+r^2s^2
&=rs(1-r)(1-s)\,[4+rs(3-r-s-rs)]\\
&\ge0.
\end{aligned} \tag{SPR20}
\]

最后一步使用 $r+s+rs\le3$。这个多项式证明包含 $r=0,1$ 或 $s=0,1$ 的代数端点，不需要对零取对数或除以相关函数。结合 $r_{12}=rs$，包络对串联闭合。

对于并联，若 $A_i\le E(r_i)$，则 $1-A_i\ge(1-r_i)^4$。由 (SPR15)、(SPR18)，

\[
1-A\ge d^{-4}\prod_i(1-r_i)^4=(1-r)^4,
\qquad A\le E(r). \tag{SPR21}
\]

单边基例 (SPR10)、串联闭合 (SPR20)、并联闭合 (SPR21) 对构造树作有限结构归纳，证明所有网络的上界。下界已由 (SPR8) 证明。最后

\[
E(r)=r[1+(1-r)+(1-r)^2+(1-r)^3]\le4r, \tag{SPR22}
\]

故定理 A 完成。不同的有效串并联分解不改变 $r,A$ 的原始概率定义；任意一个合法构造树足以应用证明。没有对无限构造深度交换极限的主张。

## 7. 真实四源叶边变换与非线性逆模量

在原网络端点 $a,c$ 外分别加入新顶点 $b,d$，边 $ab,cd$ 的耦合为 $L_b,L_d\in(0,\infty)$。记装饰图为 $\widehat{\mathcal G}$。叶子的度为一，故 source 奇偶完全决定每条叶边 current 的奇偶；该边的计数依然是完整整数 current，而非只保留一条确定边。

真空 law 的两条叶边都为偶；$ab$-source law 中 $ab$ 边奇、$cd$ 边偶；$cd$-source law 则相反。每种情形限制到原网络后的源都是空：例如在 $ab$-source law 中，顶点 $a$ 的奇源被奇叶边恰好抵消。因此

\[
\begin{aligned}
Z_{\widehat{\mathcal G}}^\varnothing
 &=\cosh L_b\cosh L_d\,Z_{\mathcal G}^\varnothing,\\
Z_{\widehat{\mathcal G}}^{ab}
 &=\sinh L_b\cosh L_d\,Z_{\mathcal G}^\varnothing,\\
Z_{\widehat{\mathcal G}}^{cd}
 &=\cosh L_b\sinh L_d\,Z_{\mathcal G}^\varnothing.
\end{aligned} \tag{SPR23}
\]

由严格正叶耦合，这三个分母均正。归一化后，原网络限制正好为 $\mathbf P_{\mathcal G}^\varnothing$，并与叶边计数独立；四个独立全图 laws 的限制则为四份独立、同耦合的原网络 vacuum currents。

现在在装饰图上真正取

\[
(n_1,n_2,n_3,n_4)
\sim\mathbf P_{\widehat{\mathcal G}}^{ab}
\otimes\mathbf P_{\widehat{\mathcal G}}^{cd}
\otimes\mathbf P_{\widehat{\mathcal G}}^\varnothing
\otimes\mathbf P_{\widehat{\mathcal G}}^\varnothing. \tag{SPR24}
\]

定义

\[
\begin{aligned}
q_{\rm true}&=\mathbf P_{\widehat{\mathcal G}}^{ab,cd}
[a\leftrightarrow c\text{ in }n_1+n_2],\\
q_{\rm aug}&=\mathbf P_{\widehat{\mathcal G}}^{ab,cd,\varnothing,\varnothing}
[\mathcal C_{n_1+n_3}(a)\cap\mathcal C_{n_2+n_4}(c)\ne\varnothing].
\end{aligned} \tag{SPR25}
\]

叶边不可能产生新的 $a$-$c$ 简单路径，所以原网络 restrictions 与 (SPR7) 给出

\[
q_{\rm true}=\mathbf P_{\mathcal G}^{\varnothing,\varnothing}
[a\leftrightarrow c]=r^2. \tag{SPR26}
\]

增强事件在叶点 $b$ 交会也不会带来额外机制：第二组若到达 $b$，必先经过 $a$，而第一组本来就含 $a$，故在 $a$ 已相交；$d$ 同理。除去两片叶子后，四个限制的 law 独立同分布，重新配对 $(1,3),(2,4)$ 与 (SPR1) 的配对具有同一 law。于是

\[
q_{\rm aug}=A. \tag{SPR27}
\]

这里没有用 source prior 的比较、随机删域 law 的替换或源相关函数的粗界；(SPR23) 直接证明了规范化 law 的同一性。定理 A 立即给

\[
q_{\rm aug}\le1-(1-\sqrt{q_{\rm true}})^4\le4\sqrt{q_{\rm true}}. \tag{SPR28}
\]

两边均在 $[0,1]$，单调反解得

\[
q_{\rm true}\ge[1-(1-q_{\rm aug})^{1/4}]^2.
\tag{SPR29}
\]

由函数 $x\mapsto x^{1/4}$ 在 $[0,1]$ 上凹，或由 (SPR22) 的四项和上界，$1-(1-u)^{1/4}\ge u/4$。因此若 $q_{\rm aug}\ge\eta\in[0,1]$，

\[
q_{\rm true}\ge[1-(1-\eta)^{1/4}]^2\ge\eta^2/16. \tag{SPR30}
\]

这证明定理 B。在经典截断四点函数恒等式中，规范化因子仍为装饰图真正的 $2G_{ab}G_{cd}$；(SPR23) 给 $G_{ab}=\tanh L_b, G_{cd}=\tanh L_d$。本文不通过省略这些因子将 (SPR30) 转成一个未规范化、与叶耦合无关的四点函数下界。

## 8. 退化、长链校验与量词完整性

**零端相关。** 正权支持不连接 $a,c$ 时 $r=0$，所有 currents 都只能使用正权支持的边，两根簇留在不同确定分量，故 $A=0$。反之，存在正权路径即 $Z^{ac}>0$。这也说明串联中某块 $r_i=0$ 时，(SPR12) 的相应 $A_i,p_i$ 同为零，全图 $r=A=0$。并联的 $d\ge1$ 永不为零；零权 $ac$ 标签只按零权项处理。

**形式端点 $r=1$。** 对不同端点、有限耦合，它不实际发生。(SPR19)–(SPR21) 作为多项式或 $d\ge1$ 的有理式，在闭区间仍有效；其连续边界与 $r^2\le A\le1$ 强制 $A=1$ 一致。若另行用“短接两端”作代数恒等网络，它应赋值 $r=A=1$，作为串联单位、并联吸收对象；本文没有声称无限耦合下仍有有限整数 multiplicity 的 current 概率 law，也不对两端重合的对象套用四个不同源顶点的定理 B。

**零叶耦合。** 如果 $L_b=0$ 或 $L_d=0$，相应 source partition 为零，(SPR24) 不定义。因此定理 B 明确要求两条叶边严格正，而不以“连续性”虚构零概率条件源 law。

**多边及全有限量词。** 任意有限正耦合、多条标记平行边、任意有限构造深度都直接包括。没有要求共同的、预先给定的耦合上界 $K_e\le K_0$；因而特别覆盖全部有界正耦合的此类网络。没有体积极限、网格极限、路径长度极限与 source law 的隐含交换。

**长链校验与既有反例相容。** 若原网络为 $m$ 条边的串联链，各边 $r_i=\tanh K_i>0$，则 (SPR10)、(SPR13) 给

\[
q_{\rm true}=\prod_{i=1}^m r_i^2,\qquad
q_{\rm aug}=q_{\rm true}\left[1+\sum_{i=1}^m(1-r_i^2)\right]. \tag{SPR31}
\]

同耦合时写 $q=\tanh^2K$，即 $q_{\rm true}=q^m$、$q_{\rm aug}=q^m[1+m(1-q)]$。这一同耦合 source-leaf 长桥公式及它只排除统一线性逆比较的范围，已见 peer .3.5 的 `current-intersection.md`，不是本文首次提出。本文的新增接口是完整两端串并联递推和对整个递归类别闭合的非线性包络。长桥两概率同时趋零，与 (SPR30) 完全相容。

## 9. 对原缺口的意义与仍未付的成本

本结果排除了在这个精确 source-leaf、两端串并联类别中，用加深串联、堆积并联通路或提高该类别内循环秩，构造 $q_{\rm aug}\ge\eta>0$ 而 $q_{\rm true}\to0$ 的反例。关键是完整 current 奇偶约束：并联候选通路增加时，非空奇偶标签抬高端到端相关，归一化因子 $d$ 不允许被忽略。

下列问题仍未解决：一般有限图是否存在图一致非线性反向模量；即使底图两端串并联但四个源位于一般内部位置时的比较；原 $\mathbb Z^3$ 中四宏观分离源、H2 相关比控制下的可用比较；从原增强交会证书到实际二流交会或净删除减 rung 补偿响应的宏观正下界。

本文不给非串并联图做单调简化，因为删边或压缩图即使控制两点函数，也没有在此证明能以需要的方向控制两组根簇交会概率。也不将同温 FK、随机 agreement graph 或不同 current source laws 当作同一概率空间。原固定纯幂归一化、全实网格、全部 Schwartz 混合矩、OS 与完整 Möbius 协变目标均保持原题，不因这项有限图接口而改动。

## 10. 来源、形成归属与真实读取边界

**经典 primary。** Aizenman–Duminil-Copin，官方 [arXiv:1912.07973v4 HTML](https://arxiv.org/html/1912.07973v4)，§§3.1–3.2 给 current law、switching、真实截断四点函数以及四流增强比较，Appendix A.1–A.2 给相关删簇与比较证明。peer032 在本轮实际读取 HTML 提取 LF286–366、1404–1487；所用 (SPR6) 已在本文独立重现计数证明。原文 A14–A16 的标签呈现不一致没有作为本文新恒等式前件。没有声称阅读该论文全文或查看像素公式。

**直接 peer 对照，固定不可变 pin。** `e65a905a567399d70d277ba2c0201ba14aa859e0`，仓库 `TheorySwampland/ising-model`，peer unit `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/`：

* `work/current-intersection.md`，blob `7de25cc98189de53fab885f708044d6fae0378c6`，28,725 B / 549 LF。peer032 实际完整读 1–170、171–360、361–549；元数据后独立时钟 2026-10-13 01:44:45 UTC。采用其问题界定和既有长桥校准，不继承其旧审票。
* `work/single-current-occupancy.md`，blob `a7a78599ff9c6c0a09e032e6a7ca56a605fe14b9`，21,081 B / 460 LF。peer032 实际完整读 1–175、176–335、336–460；元数据后独立时钟 02:01:40 UTC。其真实单源簇删域证书被确认为已有接口，不在本文重复包装为新结果。

另对同 pin 的 `original-current-all-occupation-moments.md`、`triangle-block-current-domination.md`、`theta-uniform-slice-hitting-curvature.md`，peer032 仅实际读各 1–70 LF 导航和声明，未全读证明、独审或接受。它们均不是本文前件，也不据这些有限读域断言全仓不存在相同结论。上述两件完整 peer 正文的完整 review / author acceptance 未由本轮读取，本文不借其既有票。

root 报告其本人实际完整读同 pin 的 `current-intersection.md` 549 LF，以及 ADC 所需 LF286–366、1404–1487，后置时钟 02:00:49 UTC；另实际读 `triangle-block-current-domination.md` 1–175 LF，仅将其有限声明与本对象区分。该段是 root 的 actor-specific 读取通知，不冒充 peer032 的新读取。

**形成贡献。** root 提出有源四到二非线性筛查目标、警示并联 odd-path 配分函数陷阱、手核 theta 校准及二块串联/并联事件结构，并确定当前范围；peer032 完成两端递归网络的精确 current law、包络闭合、source-leaf 归一化和本文成文。两者均为本对象形成作者。既往 039 独审、040 形成或其他对象角色不延伸成本对象独审票。audit_response 被保留为拟议的非形成作者完整新审者；正式交付前没有其审查结论。

全文数学为手工推导；工具只用于来源文本、文件与字节身份。本文不以程序枚举、数值或 CAS 验证替代证明，不修改 peer 或共享文件。当前状态为完整作者形成稿、等待唯一完整新独审；原研究目标 **OPEN**。
