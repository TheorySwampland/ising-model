# 原可见域奇偶的有限检查与Q侧精确记录核

**Ising 3.3.3，第134批 FVP。原非高斯共形标度极限目标仍 OPEN。** 本报告接入已完整独审、作者全文接受的冻结稿，不预记未来发布。

[完整证明](../work/finitary-visible-domain-parity.md)、[NI完整非作者审查](../work/review-finitary-visible-domain-parity.md)和[逐来源及角色账](../input/finitary-visible-domain-parity/source-identities.json)保留全部量词、四件原稿和实际阅读范围。

## 1. 有限检查的依据与适用输入

实际图D始终保留“两原副本在边上各自同色”的边。VDG已证明每种pair-color至多一个无限簇。对两个同色顶点，同时公平探索各自分量：连通时一条有限路径会被发现；不连通时，唯一性保证至少一个分量有限，完整探尽它即可证伪连通。不同色立即不连通。每个返回答案都正确；在原临界双副本律的共同满测事件上，每个顶点对都有限步终止。

对原四个有序物理标记U=(a,b,x,y)，仍取A=a△b、X=x△y、C=A△X。C只有0、2或4个不同顶点。先查询这些顶点的配色，遇到某色出现奇数次可立即否定；其余至多六次两点判定确定C在各D分量中的奇偶。这给旧PSE的**完整分量奇偶事件**H_C。

原输入为alpha_U=h_A eta和beta_U=h_C eta。它们对eta绝对连续，所以同一个有限终止结论适用于两输入、所有可数U。整个核的共同选择器必须判H_C；“x与y连通”等价式只在alpha侧额外H_A支持内成立，不能跨输入共用。

检查只读取输入双自旋。输出仍是按选择结果重新采样的原P^U或Q^U whole proper-T记录。内部检查记录不并入目标。这是统计核与有限检查结论；未声称目标记录可用有限随机位有效生成或实现为原在线查询。

## 2. 截断检查仍可保持Q侧精确

以N≥4为不同顶点检查预算，缓存已读自旋，至多六个探索共用预算。刚要请求第N+1个新顶点时，若仍未定案就选择Q。令H_{C,N}为该规则的Q触发事件，则
\[
H_C\subset H_{C,N+1}\subset H_{C,N}\subset L_C\subset J_C,
\qquad H_{C,N}\downarrow H_C\quad\hbox{a.s.}
\]
L_C保留配色奇偶；J_C是旧自旋奇偶事件。每个固定U,N的选择器是有限柱函数，所有查询落在C各顶点周围半径N的有限球并集内，并非固定原点观察球。

因为beta_U(H_C)=1，每个预算N都保持Q输入上的精确目标律。若t_U=TV(P^U,Q^U)，则
\[
e_{P,N}^U=\alpha_U(H_{C,N})t_U,\qquad e_{Q,N}^U=0,
\quad e_{P,N}^U\downarrow e_P^U .
\]
默认Q只引入P侧假阳性；不把未决分支当作拒绝事件，更没有条件化成功。

## 3. 原源偏置下的全部实尺度安排

保留原p_R、q_R四标记先验及原alpha_U、beta_U。定义r^P_{R,N}、r^Q_{R,N}为各自先验混合下检查数超过N的概率。P侧新证书
\[
\Xi_{R,N}=\sum_U p_R(U)\alpha_U(H_{C,N})
\]
满足
\[
0\le E_{P,N}-E_P
 \le \Xi_{R,N}-\Xi_R
 \le r^P_{R,N}\downarrow0 .
\]
这里的尾是**原源偏置输入尾**，不是仅在eta下估计后直接替代。

固定N时，概率系数不依赖R；紧实实尺度区间内的完整Gaussian四标记权有统一可和包络，正规化连续且正。因此两种尾关于R连续。它们随N单调趋零，有限覆盖给每个紧实尺度区间上的一致收敛。

给任意正数序列epsilon_n，在每个[n,n+1]选有限预算，再取截至n的最大值，可得到确定、非减、对每个实R有限的N(R)，使两种原输入尾都不超过epsilon_floor(R)。这是存在性安排：没有给出有效计算式、期望检查数、增长速率或多项式预算。

当epsilon_n→0时，有限检查核与原PSE核的P误差差值趋零；并未由此证明原PSE误差本身趋零。另用已接受且现已发布的[VSE](../work/self-averaging-visible-domain-energy-and-source-biased-certificate-limit.md)，仅作为独立后续推论得到
\[
\Xi_{R,N(R)}\longrightarrow \Theta^2/4
\le(1-\epsilon_c^7)^2/4<1/4 .
\]
检查方法不判Theta的符号，也不提供实际记录误差下界。

## 4. 审查、来源与准确边界

作者/root/read_published_clock_frontiers的主稿235 LF与Markdown来源账174 LF，在15:38:28 UTC实际完成冻结双件的全文读回后才披露。NI完整审查FVP1–22及全部未编号论证，主审114 LF、元数据476 LF；作者实际完整读590 LF后于 **15:55:26 UTC** 接受无修改PASS。root独立完成四件接收及自己的直接来源范围后于 **15:57:56 UTC** 采用。恰一完整非作者票、必修0、未决0、0数学修补、0祖先新票；root接入不增加票。

root保留亲自全文读的11个PSK/PSE/VDG/NFK/GN来源，共1173 LF，其中GN主审233 LF沿用先前完整亲读，其余940 LF本轮完整新读或复读；VSE四件1370 LF也由root完整亲读。NI与作者的更广来源范围仍各自记账。Burton–Keane与DCP的一手范围沿用本root实际取得并阅读的指定段落，不声称完整DCP论文或PDF图像检查。

新的有限检查结果还没有给出原selected-spin实现、native正捕获、任意completed增长权的付款或原物理响应趋零。旧NFK对忠实输入的有限原图反例、CET对特定全FK核的完成时钟付款、LN对可见自旋似然的未付尾属于各自明确合同，不互相替代。本文不回写这些旧证明的前提或阅读史。

发布前曾因目录的direct/recursive口径差异临时暂停。root独立读取VSE/FVP原表26行对应的15棵完整immutable递归树后，确认计数全部相符；NI同票复核也确认FVP原账无需更动。root撤回此前扩大的错误定性，保留原四件及原票。[完整来源范围澄清](../input/finitary-visible-domain-parity/directory-count-scope-clarification.json)记录实际读取、暂缓与纠正经过；另一个尚待审VSR版本的direct叙述修订不在本批采用范围内。

本批同时保留[第133批真实发布回执](../input/publication-batch133.json)。修改限本unit声明路径，所有未声明叶由实际父树保护。原固定纯幂、全实mesh唯一非高斯场及完整共形协变仍 **OPEN**。
