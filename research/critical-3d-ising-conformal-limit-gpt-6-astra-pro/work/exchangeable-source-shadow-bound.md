# P21 — 同一单侧事件的可交换双侧下界，以及原始 NS 的 shadow 转移

2026-10-08 UTC。Ising 3.3.1。作者工作稿，未提交；只写 scratch，没有改动任一研究 unit。原始 O1–O5 全部开放。

本稿证明一个**有限图原始概率律**下的共同事件下界。一个单 sourced-plus-vacuum stopping record 上有概率 $m$ 的事件，在原始 NS 的两个相隔至少三步的停止核心上同时发生的概率，下界是 $m^2-O(\delta^{1/3})-p_{\rm pad}^{-2}\delta$；当这个下界为正时，两侧事件不能完全互斥。其根据是完整 B2 分量的可交换 accepted packings；没有将原物理分量当成独立样本。事件可以直接读取各侧的停止记录和该记录对应的单删边图，但实际两侧测试还必须使用共同残图。

本稿也写出完整 physical positive components 的同一窗口低能量事件的联合后果。这个后果与 NS exposed cores 的低能量仍是不同对象。现有 augmented 一／二次访问公式没有被转移给 stopped cores。

贡献边界：根代理提出用任意固定阶可交换 packing 支付同一 Good 事件的两侧交集，并给出计数方差推导；`p21_energy` 独立重构全部归一化、给出 bounded-score 版本、B4 交换重构及 decorated-component 到 NS shadow 的桥；`p21_retention` 独立核查该桥的双向局部查询交换，包括 queried-zero 边触及另一个完整分量但不触及其 exposed core 的情形。三者均为这些部分的贡献者；本稿不冒称完整非作者审阅。同批的 [single-stop prediction budget](single-stop-prediction-budget.md) 是另一项独立推导；其 SP18 以任意正的真实单删图 cone-capture 均值作为充分输入，不要求半方差阈值。本稿在 §8 说明该结果对下一步选路的影响，不把它列入 EJ1–EJ21 的证明依赖。

## 1. 模型、四种不同记录

先固定有限自由、零场、有限非负 pair couplings 的图 $G$，及同一非零非负源 $w$。所有 induced deletions 保留存活的原系数。记

\[
V=V_w(G)=\langle M_w^2\rangle_G>0,
\qquad D=D_w(G)=-\kappa_{4,G}(M_w),
\qquad \delta=D/(2V^2)\in(0,1].
\tag{EJ1}
\]

`Z_A` 为 vacuum **integer-current** partition，`W_A=Z_A^2`。它与 NS 使用的 cosh-factored parity polynomial 不混用。

四种对象分别是：

1. $q_G^{\rm aug}$：一次原 ordered pair $w_aw_bG(a,b)/V$，加该源 current 与独立 vacuum current；读取其 complete positive marked component $K$。
2. $\nu_k$：在原归一化 $V^k$ 下，$k$ 个完整、互不相交的 B2 分量的 accepted subprobability。
3. $q_G^{\rm sh}$：在第一种真实 augmented 实验上运行 NS 的“两个残余 parity boundary 均平衡即停止”算法；这里只存在一组物理 pair，另一色为 vacuum。它的记录记 $\beta$，核心为 $A_\beta$，真实单删边图为 $H_\beta=G\setminus F_\beta$。
4. $Q_w^{\rm NS}$：两组原 ordered source pairs 的共同 NS parity stopping law，即 AB1 的原始法。它的共同残图是 $H_\alpha=G\setminus F_\alpha$。

所有 source repetitions 保留物理标记。第 3 种在 $a=b$ 时可以立即停止、$F_\beta=\varnothing$、$A_\beta=\{a\}$；完整 augmented $K$ 仍可能更大。这个例子已经说明第 1 和第 3 种对象不能等同。

本稿采用已经重建的有限 complete-component 与 fourth switching 身份，按 P17 RC5 的记号为

\[
q_G^{\rm aug}(K)=\frac{B_{2,w}(K)W_{G\setminus K}}{VW_G},
\qquad
D_w(A)=\frac2{W_A}\sum_{\varnothing\ne S\subseteq A}
B_{4,w}(S)W_{A\setminus S}.
\tag{EJ2}
\]

这里 $B_2,B_4$ 是各 induced component 内的 intrinsic raw current 活动，包含全部 multiplicities 与 physical marks，不含 ambient variance 或 source correlation 分母。对 $V_w(A)=0$，对应非空源活动为零；不会定义一个零归一化的 source law。

## 2. 已有 accepted packing 及其重构

对有序、两两不交、非空的 $K_1,\ldots,K_k$，令

\[
A_j=G\setminus\bigcup_{i\le j}K_i,
\quad v_j=V_w(A_j)/V,
\quad \ell_j=1-v_j.
\]

逐次采样法的每一步保留 original acceptance factor $v_j$。因此

\[
\begin{aligned}
\nu_k(dK_1\cdots dK_k)
&=\prod_{j=0}^{k-1}v_jq_{A_j}^{\rm aug}(dK_{j+1}),\\
\nu_k(K_1,\ldots,K_k)
&=\frac{\prod_{i=1}^k B_{2,w}(K_i)\,W_{A_k}}{V^kW_G}.
\end{aligned}
\tag{EJ3}
\]

零剩余方差之后的继续权重为零。有限图可使用全部完整 countable integer-current records，因为其非负 raw sums 绝对可和；也可以先对每个 $K_i$ 求完内部和。`k=0` 取空 tuple 的质量一。于是 

\[
M_k=\int\nu_k\le1,\qquad
L_k=\int\nu_k\ell_k,
\qquad
M_{k+1}=M_k-L_k,
\]

\[
L_{k+1}=L_k-\int\nu_k\ell_k^2+
\int\nu_k\frac{D_w(A_k)}{2V^2}.
\tag{EJ4}
\]

这些 raw laws、对称性、recurrences 及

\[
L_k\le k\delta,
\qquad 1-M_k\le\varepsilon_k:=\min\{1,\tbinom{k}{2}\delta\}
\tag{EJ5}
\]

均已有正文：`many-source-deletions.md` (2)–(6)，并由 `fourth-clock-registry-scope-revised.md` FC7 及其完整审稿恢复为有效有限结论。旧稿开头的历史 CJN 警示按该明确 overlay 解读。本稿不声称第一次获得 $k\delta$ 或二项式质量界。

为避免本稿的新概率论部分再依赖一个未展开的 deterministic fourth monotonicity 输入，下面另给 **同一旧界** 的 B2/B4 exchange 证明。令

\[
T_k:=\int\nu_k\frac{D_w(A_k)}{2V^2}.
\]

代入 EJ2，交换 $k$ 个 B2 分量与一个 B4 分量 $S$ 的非负和，得精确恒等式

\[
\boxed{
T_k=
\sum_S\frac{B_{4,w}(S)W_{G\setminus S}}{V^2W_G}
\left(\frac{V_w(G\setminus S)}V\right)^k
M_k(G\setminus S).
}
\tag{EJ6}
\]

右端 $M_k(G\setminus S)$ 是**该真实 induced remainder 自己的** normalized accepted mass。若其源灭绝且 $k\ge1$，整个括号乘积按零解释；$k=0$ 时按一。理由是固定 $S$ 后，剩余的 intrinsic $k$-packing raw 和恰为 $V_w(G\setminus S)^kW_{G\setminus S}M_k(G\setminus S)$。没有将这些剩余分量改成原图独立 samples。

EJ6 中前系数总和为原 physical meeting probability 

\[
\sum_S B_{4,w}(S)W_{G\setminus S}/(V^2W_G)=\delta.
\]

普通 GKS 给 $V_w(G\setminus S)\le V$，而任何 accepted mass 至多一，故 $0\le T_k\le\delta$。EJ4 因而给 $L_{k+1}\le L_k+\delta$，从 $L_0=0$ 得 EJ5。该证明是 P17 RC10 一次 B2/B4 exchange 的多分量重构，不是一般高阶 Ursell 耦合单调性定理，也不宣称其常数比已修复的 FC7 更好。

### 2.1 所需边缘比较

把 $\nu_k$ 的最后 $k-j$ 个坐标积掉，得到一个小于等于 $\nu_j$ 的 submeasure：给定前 $j$ 步，所有后续 acceptance factors 的总成功概率至多一。因此

\[
\nu_k^{(1)}\le q_G^{\rm aug},\qquad
\nu_k^{(1,2)}\le\nu_2\quad(k\ge2).
\tag{EJ7}
\]

第一差测度质量是 $1-M_k\le\varepsilon_k$；第二差测度质量是 $M_2-M_k\le\varepsilon_k$。EJ3 对称，因此这些事实适用于任何一个或两个指定坐标。比较是 submeasure 比较，不是 independence。

## 3. 任意同一 bounded score 的双侧下界

上述 $K$ 可以附带任意 intrinsic marked-component decoration：内部两色 counts、ordered physical pair，及额外独立随机数。其 raw weight 仍为各坐标活动的乘积，所以 EJ3–EJ7 全部保留。该 decoration 必须按相同规则作用于各坐标，不可读取 tuple 的其他分量后再改变它。

对同一 measurable $f\colon\text{decorated }K\to[0,1]$，记

\[
m=E_{q_G^{\rm aug}}f,\qquad b=E_{q_G^{\rm aug}}f^2,
\qquad c_2=\int\nu_2 f(K_1)f(K_2).
\]

**定理 EJ-A。** 每个整数 $k\ge2$ 都有

\[
\boxed{
c_2\ge
\frac{k(m-\varepsilon_k)_+^2-b}{k-1}
\ge m^2-\frac{\operatorname{Var}_{q_G^{\rm aug}}f}{k-1}
-k^2m\delta.
}
\tag{EJ8}
\]

第一式还可以把 $\varepsilon_k$ 换成实际 $1-M_k$。负的右侧只表示平凡下界，左侧始终非负。

**证明。** 在 $\nu_k$ 上令 $Z=\sum_{i=1}^k f(K_i)$。EJ7 给

\[
\int\nu_k Z\ge k(m-\varepsilon_k)_+,
\qquad \int\nu_k f(K_1)^2\le b.
\]

对质量为 $M_k\le1$ 的有限 submeasure 用 Cauchy–Schwarz，若 $M_k>0$，

\[
\int\nu_k Z^2\ge \frac{(\int\nu_k Z)^2}{M_k}
\ge k^2(m-\varepsilon_k)_+^2.
\]

若 $M_k=0$，则 $m\le1\le\varepsilon_k$，右端为零，同一结论直接成立。由对称性，

\[
\int\nu_k Z^2
=k\int\nu_k f(K_1)^2
+k(k-1)\int\nu_k f(K_1)f(K_2).
\]

再用 $f(K_1)f(K_2)\ge0$ 与 EJ7，得到 EJ8 第一式。第二式用

\[
(m-\varepsilon)_+^2\ge m^2-2m\varepsilon,
\quad b-m^2=\operatorname{Var}f,
\quad
\frac{2km}{k-1}\binom{k}{2}\delta=k^2m\delta.
\]

这里没有先取两个边缘的 good probabilities 再假定其交集。证明使用了所有有限 $k$ 的**同一**可交换扩充。QED。

对事件 

\[
\mathsf G=\{f=1\},\qquad q_G^{\rm aug}(\mathsf G)=m,
\]

取 $f=\mathbf1_{\mathsf G}$，EJ8 成为

\[
\nu_2(\mathsf G\times\mathsf G)
\ge m^2-\frac{m(1-m)}{k-1}-k^2m\delta.
\tag{EJ9}
\]

这不推出任意两个不同事件 $\mathsf G_-,\mathsf G_+$ 的乘积下界。例如选择两种互斥的宏观端点定位，需要新的 mixed-profile 或其它 joint argument。后面的应用特意在两个坐标上使用同一原 source、同一固定窗口、同一阈值函数。

因为 $\operatorname{Var}f\le1/4$，可给一个简便而未声称最优的统一版本。若 $0<\delta\le1/8$，取 $k=\lceil\delta^{-1/3}\rceil$。令 $x=\delta^{-1/3}\ge2$，则 $k-1\ge x/2$、$k\le3x/2$，故

\[
\frac1{4(k-1)}+k^2\delta
\le \frac{11}{4}\delta^{1/3}<3\delta^{1/3}.
\]

若 $\delta>1/8$，$m^2-3\delta^{1/3}<0$，由非负性处理。因此

\[
\boxed{c_2\ge m^2-3\delta^{1/3}.}
\tag{EJ10}
\]

任意给定模型仍可使用 EJ8 的实际整数最优化，避免粗常数。EJ10 是一个 same-score 非负下界，不是 finite-law independence 或全函数 FKG。

## 4. 完整 physical nonmeeting 分量的意义

在原两 sourced currents、两 ordered pairs 的实验中，physical nonmeeting 分支的两个 complete marked positive components 的 joint subprobability 正是 $\nu_2$，由 P17 RC6。第一分量内部是 sourced color 1 加 vacuum color 2；第二分量交换颜色后也是同一 B2 decoration。所有跨分量 counts 为零，未标记外部的两个 currents 都为 vacuum。

因此 EJ8–EJ10 是**原始 source law**下的结论，保留 $V^2$，不是 conditional-on-collision 或 conditional-on-nonmeeting 的定理。即使 $\delta\to0$，这也不使 $\nu_2/(1-\delta)$ 在 total variation 中接近两个独立 augmented components；旧 `sequential-source-packing.md` (13) 已明确反驳这种替换。

### 4.1 一个精确的低能量应用

固定有限观察集 $U$，固定 $\chi>0$、$g_*>0$，并假设

\[
G(x,y)\ge g_*\quad\text{对所有 }x,y\in U.
\]

对完整 augmented 分量 $K$ 定义 

\[
\mu_K(x)=\chi^{-1}\mathbf1_{\{x\in K\cap U\}},
\quad M(K)=\sum_x\mu_K(x),
\quad I(K)=\sum_{x,y}\mu_K(x)G(x,y)\mu_K(y).
\]

假设其**同一真正 augmented law**满足三个明确数值界

\[
E M\ge a_1>0,\qquad E M^2\le a_2<\infty,
\qquad E I\le a_3g_*<\infty.
\tag{EJ11}
\]

令 $q_0=a_1^2/(4a_2)$，定义同一事件

\[
\mathsf G=\{M\ge a_1/2,\ I\le 2a_3g_*/q_0\}.
\]

Paley–Zygmund 与 Markov 的一次 union bound 给 $q_G^{\rm aug}(\mathsf G)\ge q_0/2=:m_0>0$。在此事件上，归一化正测度 $a_K=\mu_K/M(K)$ 满足

\[
a_K^{\mathsf T}G a_K\le C_*g_*\quad\text{其中 }C_*=\frac{8a_3}{q_0a_1^2}.
\]

EJ10 因而证明，在原 physical nonmeeting 分支，两个完整分量在**同一** $U$ 内同时有该正低能量测度的概率至少 

\[
\boxed{m_0^2-3\delta^{1/3}.}
\tag{EJ12}
\]

两分量在格点上不交；无需把 $U$ 切成两个不同窗口。原 full-kernel 的跨协方差满足 $a_{K_1}^{\mathsf T}G a_{K_2}\ge g_*$。因此本事件上的 **full-$G$** 正块平方相关至少为 $C_*^{-2}$。这里的 $G$ 标签不能改成 NS 的 $H_\alpha$：完整 $K_i$ 包含尚未查询的真实 vacuum growth，通常不是一个 port，且其测度没有在 NS 停止时即可读出。

EJ11 的输入可通过已经采用的 augmented 一／二次访问公式逐项检查。令 $F_x=(Gw)_x$，则

\[
\begin{aligned}
E M&=\frac1{\chi V}\sum_{x\in U}F_x^2,\\
E M^2&\le\frac2{\chi^2V}\sum_{x,y\in U}G(x,y)F_xF_y,\\
E I&\le\frac2{\chi^2V}\sum_{x,y\in U}G(x,y)^2F_xF_y.
\end{aligned}
\tag{EJ13}
\]

所有 diagonal 与重复标记都保留。对原临界 Gaussian、固定 $U_L$ 的窗口 lower/potential/variance inputs，前两项给正且有限的常数；第三项还要支付普通 bubble。足够的 dimensionless 条件是

\[
\frac{L^3}{\chi_{8L}^2}\sum_{\|z\|_\infty\le C L}G(z)^2\le C'.
\tag{EJ14}
\]

既有严格内尺度 envelope $G(z)\le C\chi_{8L}L^{-a}(1+\|z\|_\infty)^{a-3}$、$a>3/2$，若适用于所需全部位移和 diagonal，可以通过壳层和给出 EJ14。无条件 endpoint $a=3/2$ 的 H 尺度一般保留一个 $\log L$，不能据此断言统一 $a_3$。本稿不证明这种更强 envelope 在原始全部尺度成立，也不从数值临界指数推定它。

旧 `source-cluster-capacity-and-deletion.md` 已有单侧正 Riesz 能量测度及其空间假设；本稿的新用途是 EJ8 对同一事件的原始双侧 joint transfer。有限 Riesz 能量和临界 $G$-能量并非自动相同；EJ13–EJ14 把后一项所需的 bubble 费用直接保留。

## 5. 把 B2 decoration 合法映射到单 augmented NS shadow

现在为 NS 应用假设全部 present couplings 统一为有限 $\beta>0$，令

\[
t=\tanh\beta,\qquad p_{\rm pad}=t^2\in(0,1).
\]

采用 AB1 的同一预先固定 vertex order 与每顶点 incident-edge order。两色都在每条 query 中被读取。以下 single shadow 总把其 sourced color 记为第一色；物理第二分量在应用该规则前交换颜色标签。

给定完整 marked B2 record 

\[
\mathfrak k=(K,a,b,n_s|_{E(K)},n_0|_{E(K)}),
\]

把所有跨 $K$ 边的两色 counts 设为零，在原 ambient $G$ 中运行单 pair NS。内部是该 record 的真实 counts；$G\setminus K$ 上的 counts 可任意补成两个 vacuum，因为算法永远不读取它们。证明是：所有 charged vertices 都由物理 source 或已读 odd 边产生，始终在已暴露 odd union 的 marked core 内，而其顶点属于 $K$；每个 query 至少一端在该 core。查询一条跨 $K$ 的零边不会激活其外端。

于是 shadow

\[
\beta=\mathfrak s_G(\mathfrak k)
\tag{EJ15}
\]

是 intrinsic full-component record 的确定函数，允许其 geometry 读取原 ambient adjacency。完整 augmented 实验按 EJ2 先分解 $K$ 后，未标记外部 vacuums 对此函数无作用。因此 $q_G^{\rm aug}\circ\mathfrak s_G^{-1}=q_G^{\rm sh}$ **恰好是**真正原 single sourced-plus-vacuum NS law。

把这个相同的 $\mathfrak s_G$ 附加到每个 EJ3 坐标，不会破坏 raw product 对称性。它与“在第 $j$ 个已经删去先前分量的图上运行一个算法”的记录不同；这里每个 shadow 的 ambient query graph 均为同一个 $G$。其可交换性来自 complete-component decoration，不来自一个未经证明可交换的 stopped-record 逐次法。

## 6. Far 时两个 shadow 与共同 NS 的双向查询交换

在原 physical nonmeeting 分支，完整分量为不交 $K_1,K_2$。由各自真实内部 counts 及边界零 counts 生成 $\beta_1,\beta_2$。令其 exposed physical cores 为 $A_1,A_2$。

**引理 EJ-B。** 在这同一个原 two-current record 上，下列条件等价：

- 两个 shadow cores 满足 $\operatorname{dist}_G(A_1,A_2)\ge3$；
- 共同 NS 最终处于 AB 的 $\mathrm{Far}=\{d_\alpha\ge3\}$ 分支。

在这些条件下，共同 NS 是两个 shadow traces 的合法交错，

\[
F_\alpha=F_{\beta_1}\mathbin{\dot\cup}F_{\beta_2},
\quad A_-=A_1,\ A_+=A_2,
\quad H_\alpha=G\setminus(F_{\beta_1}\cup F_{\beta_2}).
\tag{EJ16}
\]

**正向证明。** 每条 shadow query 的两端均在 $\mathcal N_1(A_i)$。距离至少三使两个一邻域不交。一个 shadow 的 query 因而不改变另一个 shadow 的 charged set、已查询边状态或下一个 incident-edge 选择。全局最小 charged vertex 只决定下一步从哪个局部 trace 取出。归纳重放所有 steps，恰为共同 NS 的确定规则。一个局部 residual boundary 平衡后，其 query trace 结束；另一侧的查询不会重新激活它。最终两个局部 boundary 都平衡且两 cores 相距至少三，故共同 Far。

**反向证明。** 对一个最终 Far 的共同 NS record，每个 query origin 位于最终 $A_-$ 或 $A_+$。P19 AB 的暴露结构保证所有已查 odd-positive 分量均带 physical marks，且每条 queried edge 都接触某个 exposed core。把 query 按 origin 所在最终 core 分成两个 subsequences。Far 使所有两端所在的一邻域不交，因此一个 subsequence 不会改变另一个的 query 状态；其初始 charges 恰为所属 physical pair，另一色为空；其最终两色 boundary 均平衡。按相同局部 edge order 逐步归纳，每个 subsequence 就是对应的单 pair NS trace。在 physical nonmeeting 分支，该 subsequence 只读相应完整 $K_i$ 的内部 counts 与其真实零 boundary counts，故它等于 EJ15 的 shadow。QED。

此证明还覆盖一个 queried-zero edge 的外端属于另一个完整 $K_j\setminus A_j$ 的情形。该外端不成为本 trace 的新 charge，也不成为另一 trace 的 query origin；Far 时它甚至不在另一 shadow 的一邻域内。不能把完整分量 $K_i$ 的不交直接当作一邻域不交，真正使用的是最终 exposed cores 的距离。

对于单 shadow 定义完整 possible active pool

\[
D_\beta=
\{z:\deg_{G\setminus F_\beta}(z)>0\}\cap
\left(A_\beta\cup
\{z\notin A_\beta:\exists x\in A_\beta,\ xz\in F_\beta\}\right).
\tag{EJ17}
\]

Far 上 $F_{\beta_j}$ 的两端都在 $\mathcal N_1(A_j)$，所以它不触及另一侧的任一 pool vertex；故其 degree test 不变。也没有另一核心顶点落入本 pool。因此

\[
D_-(\alpha)=D_{\beta_1},\qquad
D_+(\alpha)=D_{\beta_2}.
\tag{EJ18}
\]

这是**集合与局部 degree** 的相等。单删 covariance $G_{G\setminus F_{\beta_i}}$ 和共同真实 covariance $G_{H_\alpha}$ 一般仍不同，因为另一侧远处的删边可以改变本侧 self-energy 或跨相关。

对任意共同 NS Far record，即使 full physical currents 之后会 meeting，也能用相同的 origin 分拆定义两个合法单 pair parity shadows。EJ16 的确定记录关系仍成立；它们在该分支上未必来自两个不交 complete B2 分量。下面仅用原 physical nonmeeting 的 submeasure 做下界，额外分支的非负贡献全部保留在左侧。

## 7. 原始 NS 的 same-score 下界

令 $f(\beta)\in[0,1]$ 是**同一个**单 shadow record 的 measurable score。它可使用该 record 的 $A_\beta,D_\beta,F_\beta$，以及由固定 ambient model 算出的 $G$ 或 $G_{G\setminus F_\beta}$。它也可要求 record-measurable 非负 probe 的一个能量或捕获阈值。它不能在计算第一侧时读取第二侧 record。两侧 sourced color 均按 EJ15 规范化。

写

\[
m=E_{q_G^{\rm sh}}f(\beta),\qquad
b=E_{q_G^{\rm sh}}f(\beta)^2.
\]

在共同 Far 上记 origin 分拆为 $\beta_-(\alpha),\beta_+(\alpha)$，在其外整个 integrand 置零。

**定理 EJ-C。** 在原 two-pair NS law 下，对每个整数 $k\ge2$，

\[
\boxed{
E_{Q_w^{\rm NS}}\!\left[
\mathbf1_{\rm Far}f(\beta_-)f(\beta_+)\right]
\ge
\frac{k(m-\varepsilon_k)_+^2-b}{k-1}
-p_{\rm pad}^{-2}\delta.
}
\tag{EJ19}
\]

从而，对每个固定整数 $k\ge2$，

\[
\boxed{
E_{Q_w^{\rm NS}}[
\mathbf1_{\rm Far}f(\beta_-)f(\beta_+)]
\ge m^2-\frac{\operatorname{Var}_{q_G^{\rm sh}}f}{k-1}
-k^2m\delta-p_{\rm pad}^{-2}\delta.
}
\tag{EJ20a}
\]

另按 EJ10 选择 $k$，得到独立的 uniform bound

\[
\boxed{
E_{Q_w^{\rm NS}}[
\mathbf1_{\rm Far}f(\beta_-)f(\beta_+)]
\ge m^2-3\delta^{1/3}-p_{\rm pad}^{-2}\delta.
}
\tag{EJ20b}
\]

证明：在 decorated $\nu_2$ 上取 $f\circ\mathfrak s_G$，其单侧 mean 与 second moment 正是 $m,b$。EJ8 给两 shadow 的 product 下界。EJ-B 的双向关系把 shadow-not-Far 事件放入该 same original physical experiment 的 NS-not-Far 事件。AB5 已证明 

\[
Q_w^{\rm NS}(d_\alpha\le2)\le p_{\rm pad}^{-2}\delta.
\]

因为 score product 至多一，移除这些 records 至多损失此质量。剩余 

\[
\nu_2(\text{shadow Far};f(\beta_1)f(\beta_2))
=E_{Q_w^{\rm NS}}[
\mathbf1_{\rm Far}\mathbf1_{E_4^c}f(\beta_-)f(\beta_+)]
\]

是主张左侧的 submeasure。这里 $E_4^c$ 只在 full current space 上用于辨認 $\nu_2$，没有把它错误地当作 parity stopping sigma-field 事件。于是 EJ19 成立。$\nu_2$ 已经是质量 $1-\delta$ 的 nonmeeting subprobability；此步骤不再额外扣一次 $\delta$。EJ20 由 EJ8–EJ10 得到。

一个直接推论是：对任意保持 $p_{\rm pad}\ge p_*>0$ 的模型/source 序列，若 $\delta_n\to0$ 且 $\liminf m_n\ge m_*>0$，则

\[
\liminf_n E_{Q_n^{\rm NS}}[
\mathbf1_{\rm Far}f_n(\beta_-)f_n(\beta_+)]\ge m_*^2.
\tag{EJ21}
\]

函数 $f_n$ 可以随模型和尺度改变。这是 finite uniform estimate 的后果，不需要把 changing threshold events 通过某个 weak measure limit，也不要求 Gaussian field convergence。单侧 score 的正 mean 是明确前提，不是本稿结论。

## 8. 对低能量／自捕获路线的具体意义与剩余缺口

取一个固定宏观窗口 $U_L$，在每个 single shadow 的 $D_\beta\cap U_L$ 上选择非负归一化 trial measure，或计算 full-$G$ 的正 capacity。用相同阈值定义 $f_L=\mathbf1_{\mathsf G_L}$。EJ18–EJ21 说明：如果能证明这个 **single augmented-stopped law** 的单侧事件概率有固定正下界，则原 NS 的两个真实 active pools 同时满足相同 full-kernel energy 条件，且 Far 的概率费用已支付。

这里可以使用同一个窗口，因为两 pool 已在格点上分离；full-$G$ 的窗口内 lower bound 不要求另外指定 left/right source-window events。若非要固定两个不同空间窗口，就不能直接将 EJ19 解释成其交集下界。

也可把 $f_L$ 设成一个真实单删 $H_\beta$ 上的正 cone-projection 捕获事件。EJ19 允许这种选择，因为 score 仍由一个 decorated record 决定。这是给后续实际残图 retention 合成的接口。EJ18 只保证同一系数向量在 common $H_\alpha$ 的同一 pool 上仍是合法 probe；其能量与跨协方差如何变化，需要另一项估计。

同批 [single-stop prediction budget](single-stop-prediction-budget.md) SP18 进一步给出 $\delta\ge p_{\rm pad}E_{q_G^{\rm sh}}q_\beta$，其中 $q_\beta=\mathscr P^+_{H_\beta,w}(D_\beta)/V_G(w)$ 是真实单删图上的非负 cone-projection 捕获比例。因此，对这一更短的充分路线，下一项所需输入只是原 single-stop law 下的正捕获均值；半方差阈值和两个同时好事件都不必额外要求。SP18 仍没有证明这个正均值，亦没有把它与 $\delta$ 等同。本稿的同事件双侧工具保留以上独立适用范围。

本稿未证明：

- 原 single augmented-stopped core 或 active pool 的临界尺度 positive-energy／positive-capture 事件具有固定正概率。
- EJ11–EJ14 的完整 augmented occupation 下界可以推给这个较小的 stopped set。完成 CP 的 marked odd-union closure 同样仍缺 double-even 接枝的回传；CP/PB collision windows 带有其原来的 $\delta$ 因子。
- 两条 full-$G$ 好测度在同一 $H_\alpha$ 中有正的跨协方差保留。EJ19 本身不是这个定理。
- 正原始 active-pool mean、正 all-real-scale fourth amplitude、原题 O1–O5 中任何一项。

本稿精确支付的是此前不能从两个单侧概率自动获得的**同时好**事件。若采用本稿的双侧路线，还要给出各单侧好事件并支付所用 probes 的真实残图代价；若采用 SP18 的单侧充分路线，则所缺正输入直接是 $E_{q_G^{\rm sh}}q_\beta$ 的尺度一致下界。两条路线都保留各自的真实 source law 与实际残图，没有把 fixed-radius positive volume 当成 capacity 的必要条件。

## 9. 极限与实际阅读范围

EJ1–EJ20 先在每个有限图成立。对 prescribed critical free $\mathbb Z^3$，先固定真实 Gaussian scale $L$、有限 source cutoff、同一固定 query order 与固定观察集合。原 single augmented complete-component records、原 physical two-current complete records、NS parity shadows 采用既有 fixed-source localization／complete-record total-variation passage；shadow 是这些 complete finite records 的函数。其所有外部查询只在有限一邻域，固定 record 在足够大外盒内的 trace 与原图相同。

证明 EJ8 的 $k$-packing 只用作有限图上的 algebraic extension。将最终 EJ19 通过外盒极限只需其两边已有的一／二 current-record laws、$V,\delta$ 和 bounded $f$，**无需声称已经构造一条无限图的全 lifetime 或无限阶 packing law**。若 $f$ 含 covariance threshold，可先把目标无限 free covariance 与每个固定有限 deletion 的 kernel 固定为 record 的确定数据，再对有限 boxes 的 records 应用同一个 bounded measurable function；complete-record TV 支付其极限，不借用 threshold continuity。若后续合成要求真正 finite-box covariance projections 的极限，须另按其有限 Gram continuity／threshold formulation 处理，不能与这里的固定函数说法混淆。

然后在同一个固定 $L$ 移除 Gaussian source cutoff。source choice 的 original pair-mixture TV、$\ell^1$ tail 和 $G\le1$ 支付 $V,\delta$；算法一旦 physical marks/currents 固定就不再读取 source coefficients。只有这些 fixed-$L$ 对象定义后才取 $L\to\infty$。$k$ 在传递 finite graph inequality 时先固定；EJ20 的最终显式 bound 则可直接沿任意尺度序列使用。没有 uniform growing-current no-escape rate。

本次实际阅读（均只读）：

- root `AGENTS.md` 全文；没有读 `AGENTS2.md`。
- own `ENTRY.md` 的初次整次输出曾被组合工具总长度截断，实际完整读取的是其 P20/P19/P18/P17 当前导航部分；本稿不把全部旧历史导航称为新全文审计。
- own P20 frontier、P18 `ns-critical-transversal-obstruction.md` 全文 NC1–33、P19 `ns-active-boundary-padding-interface.md` 全文 AB1–25、P20 `ns-residual-positive-transport.md` 全文 RG1–14。
- own `source-cluster-capacity-and-deletion.md`、`native-mean-bubble-bridge.md`、`screened-deletion-response.md`、`parity-core-source-comparison.md` 全文，用于核查原 law、已有能量与未获准 law substitution。
- own P17 `ns-residual-covariance-budget.md` RC5–RC11 及其 complete-activity 推导；本稿数学继承的是这些已采用有限身份，不冒称本次重审其全部 upstream primary history。
- own `sequential-source-packing.md`、`sequential-occupation-and-contact.md`、`deletion-variance-clock.md`、`many-source-deletions.md`、`fourth-clock-registry-scope-revised.md` 全文。FC7 已明确修复旧数值界；固定-test weak occupation refresh 并非 EJ19 的 changing-event lower theorem。对这些全文和 own work 的 bounded `rg` 查询未发现 EJ8/EJ19 同式，但这不构成 repository-wide 或文献 first-priority 声明。
- peer 3.3.4 `complete-parity-native-cost-batch16.md` 在根固定 `a90af0420fb0806ecde26ca486c8c398ee2bb63a` 的 scratch 下载件全文 CP1–26；本代理未全文读其独立审稿或 PB 祖先。其 exact blob 由 peer-intake 代理记录为 `0e0cd0918e89ce1b61bff5107103c41e500e6051`。它是方法选择与范围核查，不是 EJ1–EJ20 的数学依赖。
- 外部探索检索没有产生本稿新采用的 primary theorem。打开了 Lauritzen–Uhler–Zwiernik arXiv:1905.00516 v3 的 Gaussian inverse-M-matrix／symmetric-Ising 段及 v1 PDF入口；未采用一般 Ising covariance inverse 的 M-matrix 性质。全文 single/current visitation ancestry 仍按现有 source records 继承，不把这次搜索说成其新的完整审计。

没有运行小图枚举，没有做 proof-assistant certification；数学证据是以上解析证明及其待完成的独立审阅。文件仍是 scratch 作者稿，不能据此声称已提交或已发布。
