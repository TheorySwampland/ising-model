# 完整非作者复核：原始 NS active-boundary / padding 接口

2026-10-08，Ising 3.3.1，P19。审阅者 survey_332_333；作者 survey_334_335。此稿只记录独立数学复核，不修改作者正文、P18 或 peer unit。

## 1. 被审版本与结论

最终作者文件：[ns-active-boundary-padding-interface.md](ns-active-boundary-padding-interface.md)。

- 最终作者 SHA-256：6b56cdf259e2988d473d0bbc686895bbc18734183407439c5e9dff74f86bc06c。
- 最终作者字节数 / LF：23,498 bytes / 329 LF。
- 最终作者 Git blob：8bae8ab5597e92c8f744fd895df9dbc31930e053。
- 首轮完整审读的 v1 为 a236733426658ee05c07071866d64c19241b6516f1d5f573be871fcb8fddd9f3，21,971 bytes / 327 LF，Git blob 3fce01d05f5bb462479485a52eb3e2963e99e289。

审阅结论：在本文明确的假设和来源深度内，最终正文 AB1–AB25 通过完整非作者复核，无剩余数学阻断点。v1 的阈值 passage 没有被视为通过；本结论绑定修正后的最终 payload。

v1 的全部 AB1–AB25 已全文读完并逐项重构。有限主定理无数学阻断点。审阅要求修订了一处 infinite passage 的范围：不能仅由逐记录 \(R_n\to R\) 和有界性，声称 \(\{R_n\ge\varepsilon\}\) 的概率通过外盒极限；\(\varepsilon\) 可以是原子。AB25 应直接在极限的可数合法记录空间，针对已经给定的关系使用 Tonelli 和双向计数。最终版本对此的处理和其余定义澄清在 §11 绑定。

本审阅者没有提出 AB 的主命题，也没有编辑作者稿。在作者冻结前收到部分公式后，曾将独立重构的 thinning/Cauchy 证明与范围反馈给作者；本次复核重新检查完整正文。另一个 ns-parity-activity-tilt 稿由本审阅者撰写，它不作为本 AB 审阅的数学输入。审阅角色和标签不能替代以下具体证明。

## 2. 原始 NS 权重、记录与残图

AB1 是 NS6 的直接重写：
\[
Q_w(\alpha)
=\frac{w_aw_bw_cw_d}{V_w^2}
t^{\sum_{e\in F}(\eta_1(e)+\eta_2(e))}
\left[\frac{Z_0(G\setminus F)}{Z_0(G)}\right]^2 .
\]
\(Z_0\) 是 even-parity polynomial。两色共同查询到残余源同时清空，才得到同一图 \(H=G\setminus F\) 上的两个独立 vacuum remainders。所有 queried zeros 都属于记录；没有将两个各自停止的 query sets 拼成一个新法。

每组 source pair 保持原始 \(w_aw_bG(a,b)/V_w\)。所以四个源的总分母是 \(V_w^2\)，没有 deficit 分母。重复 pair 保留物理根，empty-query 分支也保留。NS7–NS8 的核心事实正确使用：所有 exposed positive components 都带原始 mark；最后是一组或两组 marked cores；每条 queried edge 至少一端在 exposed union A 中。

AB2 的 \(E_\alpha E_\xi h=\delta_w\) 因而属于原始 two-sourced-current 概率律。Padding 仅在 queried double-even edges 上独立以 \(p=t^2\) 开边；实际 H 保持不变。

## 3. AB3：删掉孤立 port spins 的精确含义

在零场自由 H 中，degree-zero spin 是独立公平符号。设 ports S、T 不交，则孤立 target 与全部 observer 独立，其条件均值为零；孤立 observer 也不影响剩余 field 的条件分布。

对正 target \(M_b\)，去掉其孤立坐标使 prediction numerator 不变，variance denominator 减去这些系数平方。优化允许把这些坐标设为零，所以 full \(\eta_{\mathrm{pred}}\) 与去掉孤立点后完全一致。对 \(\eta_{\mathrm{lin}}\)，孤立 observer 对其它变量的 covariance 为零，Gram 的相应块是独立单位阵；最优系数可以取零，故等式同样成立。对 \(r_+\)，cross covariance 不变而分母只增加独立平方项，结论也相同。

一个孤立 vacuum component 只有自己的顶点；由于两组 ports 不交，它不能同时碰到两组。因此 hitting probability 也不变。某侧 active set 为空时，上述四个统计都定义为零。AB3 没有将“positive degree”误当“确有跨组连接”。

## 4. AB4–AB6：近 cores 付费与原始正质量

固定有限 parity record \(\alpha\)，原图最短路径在读取未来 remainder 之前由 \(\alpha\) 和 ambient graph 选定。条件于完整有限两色 parity fields 后，每条路径边若至少一色 odd，则 union 必开；若两色 even，则两 current counts 都为零的条件概率为 \(\operatorname{sech}^2\beta=1-p\)。不同边的 magnitude kernels 独立。因此路径全开概率至少为 \(p^{d_\alpha}\)。

路径的端点位于已有的 marked exposed cores 内，其内部 occupied edges 因而把全部 marks 连接。对尚未查询的 parities 再平均，得到
\[
E_\xi h(\alpha,\xi)\ge p^{d_\alpha}.
\]
这一步是有限模型内的完整 parity 条件化；无限结论由既有固定记录 passage 取得，不要求对整个无限 parity field 条件化。

\(d=0\) 时 cores 已 joined，左右均为一；\(d=\infty\) 时采用 \(p^\infty=0\)。在 \(\{d_\alpha\le r\}\) 上 \(p^{d_\alpha}\ge p^r\)，故
\[
\delta_w\ge p^r Q_w(d_\alpha\le r).
\]
AB5 的方向正确。AB6 只是
\[
Q(E_L,d_\alpha\ge3)\ge Q(E_L)-Q(d_\alpha\le2)
\ge p_0-p^{-2}\delta_L .
\]
它沿 P18 已指定的同一个 regular class 使用；没有把任何 arbitrary subsequence 默认与该类有无穷交集。

## 5. AB7–AB8：真正可用的 active pool

若 \(d_\alpha\ge3\)，两组 one-neighborhoods 不交。由每条 queried edge 都触 A，任何 padded path 从 minus core 到 plus core，要么含一条直接 core-to-core edge，要么经过一个同时邻接两 cores 的外点。两种情况均迫使原图距离至多二。因此所有 padding outcomes 都仍 unjoined。

可能 active pool D 的定义有两部分：core 内在 H 中 degree-positive 的顶点，以及 core 外、经一条 queried edge 邻接该 core 且在 H 中 degree-positive 的顶点。后一条 queried edge 必为 double-even，否则该外点已经属于 exposed union A。

真实 active port 是 D 的子集。反之，对每个外点 z 选一个 queried double-even anchor edge，它开时 z 必进入对应 port。不同外点的 selected edges 不同，因为每条 anchor 恰有一个 endpoint 在 A 外；两侧的 selected edges 也不相同。这个 disjointness 使实际 Bernoulli variables 相互独立。

对 core 内总已可用的 active 点，额外独立添一个 Bernoulli(p) selector，只用来丢弃 trial coefficients。这样整组 D 上的 selectors 都独立同分布。辅助 selectors 没有改变 NS law，也没有打开 H 中已经删除的边。

## 6. AB9–AB11：完整正系数相关优化的常数比较

固定 \(\alpha\) 后先取确定非负 \(a,b\) 支持于不交 D pools。记 \(d_a=\sum a_z^2\)，\(d_b=\sum b_z^2\)。独立 thinning 给
\[
EC_I=p^2 C,\qquad
EV_{a^I}=p^2V_a+p(1-p)d_a,
\]
以及 b 的对应式。由于两侧 selectors 独立，
\[
E[V_{a^I}V_{b^I}]=EV_{a^I}\,EV_{b^I}.
\]
当某一向量为零，定义 normalized trial correlation 为零；cross numerator 同时为零，不发生除零。

令 \(X=C_I/\sqrt{V_{a^I}V_{b^I}}\)、\(Y=\sqrt{V_{a^I}V_{b^I}}\)，在上述零分母分支两者都取零。Cauchy–Schwarz 给
\[
E X^2\ge\frac{(E C_I)^2}{E[V_{a^I}V_{b^I}]}
=\frac{C^2/(V_aV_b)}
 {[1+(1-p)d_a/(pV_a)][1+(1-p)d_b/(pV_b)]}.
\]
这是 AB10 的全部系数，既没有丢掉 \(p\) 也没有把两个相关 variance 当独立 spin observables；独立的是两侧 coefficient selectors。

GKS 与 \(a,b\ge0\) 给 \(d_a\le V_a\)、\(d_b\le V_b\)，所以两个方括号均至多 \(1/p\)。每个 trial 都包含在真实 ports 中，辅助 selectors 可以在左端平均掉。对 deterministic \(a,b\) 优化得下界 \(p^2r_+(H;D_-,D_+)\)。

上界由 AB3 删去孤立 spins，再用真实 active sets 包含于 D。于是
\[
p^2r_+(H;D_-,D_+)
\le E_\xi r_+(H;T_-,T_+)
\le r_+(H;D_-,D_+).
\]
这是完整 nonnegative block optimization，未限制为 uniform weights；它不是 full nonlinear observation 在 thinning 下的双向比较。较大的 \(\eta_{\mathrm{lin}},\eta_{\mathrm{pred}}\) 只继承该 \(r_+\) 下界。

固定有限 D 时 coefficient simplices 紧。非负 normalized vector 的 variance 至少其 coefficient squares 之和，因而至少 \(1/|D|\)。所有 finite Gram entries 的连续性足以使 \(r_+\) 连续并使优化可测。没有在看过 vacuum remainder 后选 sources。

## 7. AB12–AB14：原始 parity-law 下的 bounded lower criterion

Near 与 far parity events 不交。在 near event 用 AB4 的 \(p^2\)；在 far event 用已采用的 GP22 \(h\ge r_+/2\)，再用 AB11。相加正好是
\[
\delta_w\ge
p^2Q_w(d_\alpha\le2)
+\frac{p^2}{2}E_{Q_w}[\mathbf1_{\{d_\alpha\ge3\}}R_\alpha].
\]
两项都使用原始 Q，不除以近核概率、collision probability 或 deficit。\(R_\alpha\in[0,1]\)，且在 near branch 定为零。

故 hypothetical \(\delta_L\to0\) 强迫 near-core probability 和 \(E R_\alpha\) 同时趋零。反过来，若能证明原始 far-record 的 \(R_\alpha\) 有正平均，就排除该 vanishing branch。当前证明没有提供这个平均。

这一步清楚地把 queried padding 从一个特定 \(r_+\) lower criterion 中消去。它并没有宣称 P18 的某个特定 full-G minimizing profile 在扩大 port set 后拥有单调 retention ratio。

## 8. AB15–AB19：one-neighborhood capacity 上界

对于 full original covariance G，若 z 与 x 相同或相邻，\(G(z,x)\ge t\)：相同点用 \(1\ge t\)，相邻点用单边模型及 GKS。两次 GKS 对 spin products 的比较给
\[
G(z,z')\ge
G(z,\pi z)G(\pi z,z')
\ge G(z,\pi z)G(\pi z,\pi z')G(\pi z',z')
\ge t^2G(\pi z,\pi z').
\]
重复 anchors 和重复 labels 都由同一个 covariance inequality 包含；不要求 \(\pi\) 注入。

把任意 normalized positive weight a 推到 S，令
\(\bar a_x=\sum_{\pi z=x}a_z\)。则 \(\bar a\) 仍是 S 上的 probability vector，并且
\[
a^TGa\ge t^2\bar a^TG\bar a\ge t^2/\operatorname{Cap}_G(S).
\]
取 infimum 再求倒数便得到 AB17。左端是普通 set monotonicity。这个证明必须使用原图 G；H 中 anchor edge 已删，不能沿它声称一跳 correlation 至少 t。

若 \(z\in T_\pm\cap U_\pm\)，它自己在 core 或有一个相邻 core anchor。因此它在
\(\mathcal N_1(A_\pm\cap U_\pm^{+1})\) 中。AB18 由 AB17 得到，空集采用最终稿的零 capacity 约定。

AB19 从 P18 的 integrand 丢去 \(0\le(1-\lambda_*)^2\le1\)，再分别用 AB18，系数为 \(t^{-4}\)。略放大的固定窗口仍满足同一 regular \(m_R\) 几何时，每个 scaled capacity 至多一，故正的 \(\mathcal B_L\) 确实要求两侧 exposed-core capacities 的非消失联合概率。它不从两个边缘正概率推出联合概率，也不声称已经证明所需事件。

对 P18 特定 straight-core parity record，所有 padding outcomes 都只在 one-neighborhood 内。AB17 与 NC30 因而把 scaled full-G capacity 的衰减推广到该 parity record 的所有 padding outcomes。该 parity record 的原始质量仍至多
\[
e^{-10}t^{2L}\rho_L^2/V_L^2\le e^{-10}t^{2L};
\]
这里取 P18 的同一 Gaussian source factors 与 \(V_L\ge1\)。所以此结论没有控制整个原始 average，也不蕴含所有 padding 下实际 H 的 nonlinear \(\eta_{\mathrm{pred}}\) 趋零。

## 9. AB20–AB21：保留已有容量，而不是创建容量

对非空 D 的 minimizing normalized positive a，每个 thinned set 的 capacity 至少
\[
\frac{(\sum_z a_zI_z)^2}{(a^I)^TG(a^I)}
\]
（零向量时取零）。再次用 Cauchy–Schwarz，且
\[
E\sum_z a_zI_z=p,\qquad
E[(a^I)^TG(a^I)]
=p^2a^TGa+p(1-p)\sum a_z^2\le p\,a^TGa,
\]
得到 \(E\operatorname{Cap}(D^I)\ge p\operatorname{Cap}(D)\)。

令 \(X=\operatorname{Cap}(D^I)/\operatorname{Cap}(D)\in[0,1]\)。从 \(EX\ge p\) 与
\[
EX\le p/2+(1-p/2)P(X\ge p/2)
\]
得 \(P(X\ge p/2)\ge p/(2-p)\)，包括阈值原子的正确方向。

这是给定一个已经具有容量的 D 后的 Bernoulli probability。它不提供 D 在原始 parity law 下具有该容量的概率；也不把两侧 good-capacity events 和 residual retention events 当成独立。

## 10. AB22–AB25：合法记录的有限能量与实际缺失的 surgery

AB22 要求两条输出都先被验证为同一个 NS algorithm 的 legal records，并且 physical source tuple 相同。因此 AB1 中四个 source factors、\(V_w^2\)、full graph partition 恰好取消，只留下
\[
t^{N(\alpha')-N(\alpha)}
\left[\frac{Z_0(H_{\alpha'})}{Z_0(H_\alpha)}\right]^2.
\]
改变 marks 则必须额外保留四个 coefficients 的比值；主式没有省略一个应该存在的 source-correlation 因子。

单边 even polynomial 分解给
\[
Z_0(K)=Z_0(K\setminus e)
[1+tG_{K\setminus e}(x,y)],
\]
从而 AB23 的范围为 \([(1+t)^{-1},1]\)。将两个 F 之间的 symmetric-difference edges 逐条加入或删去，再用 \(|\Delta N|\le s\) 和 \(0<t<1\)，正好得到 AB24 的 \(t^{\pm s}(1+t)^{\pm2r}\)。

该比值不证明一个 arbitrary cycle modification 会生成 legal stopping record。算法一旦 residual sources 都为零便停止，不能自行加查询；局部 parity 改动也可以改变很远的后继 query sequence。作者准确保留这两个障碍。

对于已给定 relation \(\mathscr R\subseteq\mathrm{Input}\times\mathrm{Good}\)，若每个 input 至少 M 个不同 outputs、每个 output 至多 K 个 preimages，且每对满足 \(Q(y)\ge cQ(x)\)，则
\[
KQ(\mathrm{Good})
\ge\sum_{(x,y)\in\mathscr R}Q(y)
\ge c\sum_{(x,y)\in\mathscr R}Q(x)
\ge cM Q(\mathrm{Input}).
\]
这就是 AB25。所有项非负，所以对可数 record space 直接使用 Tonelli 仍成立。该 proof 不需要 Good 事件有连续概率边界；它只需要 relation、probability ratios 和 multiplicity bounds 在该模型中已经成立。

本稿没有构造 relation，也没有支付 \(M_Lc_L/K_L\) 的尺度下界。正确 statement 是一个需要实际 legal-history / entropy 证明的充分引理，不能称 finite energy 已提供 macroscopic capacity。

## 11. 无限临界 passage 与最终修订绑定

对固定 finite source tuple，NS / P17 已采用的 critical localization 给 finite complete records 的 total-variation passage。对固定 \(\alpha\)，F、A、D 有限，实际 residual spin law 由 bounded local density 取得；对应 finite Gram entries 收敛。AB11 的 simplex bound 保证 \(R_\alpha\) 连续，并在所有记录上落在 \([0,1]\)。

因此 AB5 的最终稳定距离事件、AB11–AB14 的连续 bounded quantities 可由有限记录截断和 TV 通过。完整 Gaussian 的 source tails 在固定尺度下随后处理，不能交换为 growing-scale localization theorem。

AB16–AB19 可直接在 limiting original spin covariance 中证明；规定 regular-window geometry 后的 scaled capacities 有界。Joined branches 的 integrand 必须先定义为零，而不是把未定义的 \(A_\pm\) 乘以零。

v1 对 AB25 的阈值 passage 措辞在完整审阅中被要求修订。正确路线是：先对每一对固定 legal records 通过 AB22–AB24 的概率比和有限能量界；然后在 limiting countable record space，针对假设已经建立的 relation，直接作 §10 的 Tonelli 双向计数。不能仅凭 \(R_n\to R\) 宣称 \(\mathbf1_{\{R_n\ge\varepsilon\}}\to\mathbf1_{\{R\ge\varepsilon\}}\)。

最终作者 6b56cdf259e2988d473d0bbc686895bbc18734183407439c5e9dff74f86bc06c 的 329 LF 已再次全文回读，原始字节的 SHA-256、bytes、LF 与 Git blob 已独立重算。所要求的修订均落实：

- AB15 起对全部后续式明确 \(\operatorname{Cap}_G(\varnothing)=0\)。
- AB19 在 joined branch 先将整个 integrand 定义为零，不赋予不存在的 two-core sets。
- AB11 后的近核旁句只作用于仍然 disjoint 的 \(d=1,2\)；\(d=0\) 直接使用统计值一。
- §9 对 AB5、AB11–AB14 使用固定整数距离事件的最终稳定性、连续优化统计与 bounded record passage。
- AB19 的 full-G capacity 可以始终以已经取得的 original infinite kernel 为固定参考；其支持在确定有限窗口，scaled capacities 有界。
- AB25 明确拒绝未付的阈值概率收敛，直接在 limiting countable legal-record space 作 Tonelli 双向计数；AB22–AB24 只对固定 record pair 通过外盒极限。

这些修订没有增加一个未经证明的 positive-mean 前提或结论。最终版本的有限定理及其声明的 critical passage 均已核过；首稿中更宽的阈值 passage 句子不列为已验证结论。

## 12. 来源深度与剩余研究边界

本轮为本审阅实际读取并使用：

- 最终作者全文 AB1–AB25、§§1–9；对 v1 已作完整重构，对最终修订另外逐字回读后绑定。
- peer native-two-parity-stopping-batch14：本轮重读 NS1–NS13 的全部采用内容及完整 §6 / NS21–NS23；基础 source law、query incidence、padding independence、fixed-scale passage 都在该范围内。其更早 primary localization 证明仍沿用已有限定，不宣称本轮重审了全部历史文献。
- own stopped-source-hit-comparison：此前已读完整 P17 GP1–GP36 并重构 finite group factor-two argument；本轮重新读 GP21–GP28 和 fixed-scale passage。AB13 只使用其中 \(h\ge r_+/2\)、原始 \(V_w^2\) normalization、bounded statistic conventions。
- P18 冻结作者 62a7614baff27f8d7ee8c04674a44c8f1245838891f9bf47053e011441442db2：本审阅者是其 NC1–NC31 主推导作者，已经完整回读该 payload；此处对 NC6/NC17/NC30 的使用是明确的既有来源采用，不伪称对自己原稿做无参与作者审阅。
- 作者 source ledger 中其他 prior-art scans 只属于其作者阅读记录；本审阅没有将那个 inventory 全部当作自己新读内容。AB1–AB25 不依赖那些比较稿额外假设。

本稿没有运行新的模型枚举，也没有借未验证的 finite sample extrapolation 判定任何临界极限。已核定理清楚地分开：原始 near-core cost；实际 H 的 complete active-pool / padding 常数比较；full-G one-neighborhood capacity 必要条件；legal-record surgery 的精确 likelihood 与尚未构造的概率引理。

原始 \(E R_\alpha\) 正性、P18 \(\mathcal B_L\) 的联合下界、ordinary-fold \(\Gamma\) floor，以及原始 O1–O5 都没有由这些有限定理获得。该研究的有效推进是缩小了独立 padding 的作用范围，并把剩余概率几何与实际 residual covariance 的缺口写成了可直接审阅的对象。
