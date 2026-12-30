# Ising 3.3.1 — P35：任意源行列式支配与保留 crossing 质量的信息下界

日期：2026-10-09 UTC。接续 [P34](ns-two-answer-information-budget-2026-10-09.md)。本批继续研究同一个原始 NS 实验及其实际加权信息成本。**原始 O1–O5 全部开放。** 完整证明为 [SD](../work/ns-source-determinant-retention.md)；本文件的审阅与发布状态须按实际结果登记。

## 1. 新增结论及其适用范围

第一项是无源分母的有限图不等式。对任意有限铁磁图 D、任意 source S、端点对 E={u,v} 和目标对 X={x,y}，所有重复标记均按对称差约去，有
\[
\boxed{
\left|g_D(S)g_D(S\triangle E\triangle X)
-g_D(S\triangle E)g_D(S\triangle X)\right|
\le g_D(E\triangle X)-g_D(E)g_D(X).
}
\]
E 不需要是 D 中的一条边，因而可以取为待查询边删除后的两个端点。证明也包括不可行 S、非连通 D 和重合的物理目标标记；没有除以可能为零的 source correlation。

第二项将此式应用于原 NS 的实际前缀。令 P 为原四标记／原记录概率，N1 为已有的 proper 第一色变源有限测度，R_k=dN1/dP 在前缀上的密度，Gamma 为其初始标记测度。其总质量 c=3−2δ≤3。只在原预分离／普通完成停时 T 之前观察，保留所有原 Gaussian 权重。

若一次查询的**至少一个可行回答**使实际 D=H−e 上的原 post-source correlation 不低于 epsilon，则该类查询的实际累计加权总变差满足
\[
\boxed{
E_P\mathbf1_A\sum_{k<\nu}R_k\mathbf1_{B_k}
       |\widehat p_k-p_k|
\le b_\varepsilon
:=\frac{(1+t)^2}{t^2\varepsilon^2}\,l
\le\frac{(1+t)^2}{t^2\varepsilon^2}\,\delta,
\qquad \nu\le T.
}
\]
这里 t=tanh(beta_c)，l 是同一原记录的平均普通协方差损失，A 是任意初始四标记事件，B_k 是回答之前即可判定的查询条件。此固定 epsilon 结论不使用 H 假设、似然上限、协方差保护或有限查询数期望。它支付的是 weighted TV，未声称这类查询的 KL 很小。

第三项使用一个明确构造的辅助有限子测度，保留原 crossing 质量，并将必要信息直接计入 B_k 的补集。这样可处理“只有一个可能回答的 source 足够大”的情形，而不需要从原 KL 中减去一个未受控的熵尾。

## 2. 行列式不等式为什么成立

在有限图上将两个 factorial currents 合并为总整数流 N，边界为 E triangle X。把 N 的每条边复制成可区分的单位边后，规定第一色边界为 A 的分配数等于
\[
h(N)\mathbf1_{F_A(N)},\qquad
h(N)=2^{|N|-|V(D)|+k(N)}.
\]
F_A 表示 N 的每个 support 分量都含偶数个 A 标记，k(N) 包括孤立顶点分量。h(N) 与 A 无关，来自有限图模二关联矩阵的秩。

当 u、v 在同一 support 分量时，F_S 与 F_{S triangle E} 相同；当它们在不同分量时，这两个可行性事件互斥。因此它们的 indicator 差的绝对值至多为 u、v 不连通的 indicator。该 indicator 的同一总流加权和恰为 Z_empty Z_{E triangle X}−Z_E Z_X。除以 Z_empty 的平方即得结论。

这是对标准 current 分配／switching 机制的一项具体应用。完整逐总流计数包含在 SD1–4；本批不主张基础 switching 原理的优先权。

## 3. 从局部差到同一原记录的累计预算

在实际 D=H−e 上设
\[
a=g_D(S),\ b=g_D(S\triangle E),\quad
a'=g_D(S\triangle X),\ b'=g_D(S\triangle E\triangle X),
\quad d=1+t g_D(E).
\]
非桥查询的原 odd 概率与变源 odd 概率分别为 tb/(a+tb) 和 tb'/(a'+tb')。精确代数与上一节不等式给出
\[
\boxed{
R_k|\widehat p_k-p_k|
\le\frac{\Delta\kappa_k}{d\,g_H(S)^2},
\qquad\kappa_k=G_{H_k}(x,y)/G_0(x,y).
}
\]
若 max(a,b)≥epsilon，边恢复公式保证 g_H(S)≥t epsilon/(1+t)。随后只使用原普通损失的非负望远镜恒等式 E_P(1−kappa_tau)=l，便得到 b_epsilon。非分离强制桥的两种核相同，成本为零；分离目标的查询按原 T 规则不回答。

有限行列式不等式通过固定有限 source／固定删边前缀的相关极限进入实际临界模型。后续阈值检验直接在已有的实际临界记录空间中定义；不需要让一个不连续的有限体积阈值事件穿过弱极限。限序、proper 密度、所有物理标记重合和全 Gaussian 混合均在 SD 第 6 节明确保留。

## 4. 小 TV 如何保留质量，并产生原 KL 下界

保留原概率 P、原 N1、原查询规则与原观察 nu。仅在 B_k 上把辅助比较核取为逐回答 min(P_k,Q_k)，在其余查询仍取 Q_k。辅助 alive-prefix 密度 M_k 满足
\[
M_0=\mathbf1_A\xi,\qquad
M_k\le\mathbf1_A R_k,
\]
且在所选查询上 M_{k+1}≤M_k 逐点成立。原 proper 密度的 uniform integrability 支付辅助测度的终止质量极限。其最终 surviving measure K 满足
\[
K\le N1|_A,\qquad
\Gamma(A)-K(1)\le b_\varepsilon,
\qquad
K(C)\ge n_A-b_\varepsilon,
\]
其中 C 是原 CR crossing flag，n_A=N1(C intersect A)。这里的 K 是证明中的有限子测度；alive-prefix measure 通常不是最终 surviving measure 的边际，因为未来仍可能损失质量。

采用非负、递增的凸势 H(z)=z log(1+z)。所选步骤使该势逐点不增；其余步骤中，H(z)−z log z 的凹性给出
\[
E_P[H(M_{k+1})\mid\mathcal F_k]-H(M_k)
\le M_k d_{\rm Ber}(\widehat p_k\Vert p_k)
\le\mathbf1_A R_k d_{\rm Ber}(\widehat p_k\Vert p_k).
\]
有限迭代及 Fatou 即可控制终止势，不假定终止熵的 uniform integrability。若右侧成本无穷，所得下界按扩展实数解释；没有相减两个无穷量。

在原 CR 观察下 P(C intersect A)≤c/Lambda。Jensen 把 K 保留的 crossing 质量转化为必要终止势；同一 IP-H 假设族提供初始 xi 的统一 Lp 界，1<p<2。最终得到
\[
\boxed{
E_P\mathbf1_A\sum_{k<\nu}R_k\mathbf1_{B_k^c}
 d_{\rm Ber}(\widehat p_k\Vert p_k)
\ge\theta(n_A-b_\varepsilon)J-C_{p,H}-c/e,
\quad \Lambda=\delta^{-\theta},\ J=\log(1/\delta).
}
\]
左侧始终是原 P 与原 R 加权的成本。辅助 K 的作用是提供可证的质量保留和势函数比较，未把原成本改成另一个物理流实验。

## 5. 幂次阈值与当前剩余问题

明确假设 delta_R→0，因而 J_R→infinity。一般充分条件为 delta_R epsilon_R^{-2} J_R→0。取任意固定
\[
\varepsilon_R=\delta_R^s,\qquad0<s<1/2,
\]
便有 b_epsilon J_R→0。当前估计本身不支持端点 s=1/2；原 exp(−sqrt(J_R)) 选择仍成立，但幂次选择使最终剩余条件更强。

在与原 CR/IP-H/HC 完全相同的假设族上，再移除既有的非负 canonical／branch 已付项和初始高 G0 区域的整段成本，得到
\[
\boxed{
\mathcal C_{\rm both\ bad}(A)
\ge\theta n_AJ_R-O(1)-o(1).
}
\]
n_A 仍是原 crossing mass，没有声称最终筛选后的成功质量等于 n_A。每个剩余非零成本查询满足：原 G0<delta_R^{alpha+theta/2}，且实际 D 上的**每个可行原 post-source correlation 都小于 delta_R^s**；HC 的弱 shifted-source 条件继续成立。两种回答都受约束，因此实际暴露的回答也满足这一小量条件。

进一步，边恢复公式和原 pre-answer cap 直接给出
\[
g_H(S)\le(1+t)\delta_R^s,\qquad
g_H(S\triangle xy)\le(1+t)\delta_R^{s+\alpha-\theta/2}.
\]
第二式在上述低 G0 区域成立。只有 s>theta/2 时，它才比 HC 的 delta_R^alpha 界渐近更强；因为 theta<1，可以同时选择 theta/2<s<1/2。原 source、shifted source、pre 图 H 与 post 图 D 仍是不同对象。

尚未证明的是这些剩余实际查询的累计信息均值上界，或足以产生原非高斯幅度的实际正捕获。两种相关都小，并不意味着该类查询稀少；有限期望查询数、剩余 source 分母下界和新的物理概率替换都没有被加入。

这仍只推进原目标 O3 的一条途径。固定纯幂归一化、全实数网格无子列唯一极限场及所有 Schwartz 混合矩、同一场非高斯、完整 OS/clustering、分离 n 点及全部 Möbius／特殊共形协变仍全部待完成。固定 L、原无条件 plane-count q 的细计数 KL challenger 不变。

## 6. 来源、作者与独立审阅

本批采用既有 IH/KS 的 proper 原记录及临界限序、SE 的两色 kernel、CR 的普通损失／crossing 质量／非负成本分配、HC 的同一假设族高 G0 支付。所有当前输入均按 [P34 receipt](https://github.com/TheorySwampland/ising-model/commit/09c8f860cd9b297fc4a108ae003b79e1ce09c6d2) 的不可变 blob 登记；没有新外部 theorem 或 peer source 被加入主证明。

Native 提供任意源行列式、实际 TV 预算、共同回答子测度和递增势的信息比较；root 提供一般误差判据、幂次阈值及 pre-source 推论，两者均为作者。旧 280 LF 作者稿保持字节不变；最终 316 LF 稿需要完整非作者独审，不能仅沿用旧稿的读取或 PASS。

审阅状态：最终 316 LF 的 SD1–25、所有未编号证明与 84 LF 作者 ledger 已经[完整非作者独审](../work/review-p35-source-determinant-retention.md)，结论 PASS，无需修订。精确身份和读取范围见[审阅记录](../input/peer-audits/p35-proof-review.json)。旧 280 LF 稿在该审阅中仅核身份，不冒称旧稿全文已审；最终稿的 PASS 来自最终全文。两份限定作者尝试保留在来源历史中，未独审、未作为本批前提或已付成本采用。数学证明未使用数值模拟或有限图枚举；结构 checker、作者检查、完整非作者审阅和 immutable 回读分别登记其实际范围。

## 7. 只读远端核对与发布状态

本批只读基线为 main 09c8f860cd9b297fc4a108ae003b79e1ce09c6d2，tree 为 ab67ad80e6d92b6f93e510f5552ba5a7fe8248cd（2026-10-09 03:15:51 UTC）。own subtree 为 1582612d2319cbe63aa786fd262eb8e59786b388，1288 个 canonical 文件与已核验 P34 receipt 一致。

本批只允许修改本 unit。每次内容／回执提交均将重新读取最新远端 parent 和完整 tree，核对旧 blob，使用 expected head 非 force 更新，并逐一回读全部变更文件。其他 unit 的并发变化按实际 parent 保留。

结构验证已通过：1295 个 canonical 文件、116 条当前记录、240 个 claims、65 个 sources；774 个当前依赖路径、769 个 blob pins、3065 个 Markdown 本地链接、13 个负控制、10 组／46 个恢复成员均通过。此检查只验证声明结构、链接、pins 与恢复字节，不认证数学证明或依赖声明的完整性。

### 已发生的内容提交与回读

内容提交为 [09afbf398b3634aa15335feadfd08aae871c1be5](https://github.com/TheorySwampland/ising-model/commit/09afbf398b3634aa15335feadfd08aae871c1be5)，实际 parent 为 7ab7d7d6dd94c4be2a4babedcca0c19ee262e293，tree 为 657eb66d596a230e92b31f91a182dd9902f9ffe3。提交时间为 2026-10-09T03:35:20Z，完整回读完成于 2026-10-09 03:35:41 UTC。main 通过 expected-head、非 force 更新成功。

12 个变更文件均逐一从该 immutable commit 回读，正文与 blob 全部精确一致；新增 7 个，零删除，零范围外变化。完整父子 tree 核查包括每个条目的 SHA、type 和 mode；除了本 unit 及必要祖先 tree 外，其他条目不变。内容 parent 保留 P34 receipt 之后其他 unit 的 133 项文件变化。

新 own subtree 为 5c361111c4feecb7187495a919b6bd483ce8878a，1295 个 canonical 文件与该提交匹配，重打包差异为零；最终非写入结构检查通过。本 receipt 只登记以上已观察事实，其承载提交和之后的回读须待真实发生后另行确认，不在正文预填未来 hash 或成功。全部记录见[机器回执](ns-retained-source-information-2026-10-09.json)。原始 O1–O5 全部开放。

