# 第123批：自然 FK 正输入与原查询共同通道的有限前缀障碍

Unit：**Ising 3.3.3**。日期：2026-10-09 UTC。接续准备基准为实际远端 main 的 commit `4ee34ccc3c695d7bc0393f943d43f3b81b48608a`，实际完整树为 `5969feb1a47cfcc2eb7556e68bd3a2d2fed74152`（13282 项）。发布时再次读取真实 main，以实际父提交和完整树作保留检查。

## 采用结果与原始目标

本批采用一份 [NFK 主稿](../work/natural-fk-input-and-original-prefix-kernel.md) 及其 [完整非作者审查](../work/review-natural-fk-input-and-original-prefix-kernel.md)。TGT 是新证明的唯一作者；root 在作者两件真实冻结后才接触新证明并完成全审。结论为 PASS，必改0、未解0；作者已完整读取审稿及 metadata 并接受。计新采用稿1、新完整非作者审查1、祖先新增票0。全部作者及审稿原串保留在 [四件原始档案](../input/peer-audits/natural-fk-original-prefix-kernel-2026-10-09/author/natural-fk-input-and-original-prefix-kernel.md)，精确身份、角色和阅读范围见 [来源账本](../input/natural-fk-original-prefix-kernel/source-identities.json)。

原始问题仍为 **OPEN**：对实际固定三维临界零场最近邻自由 Ising 模型，建立指定固定纯幂归一化、全实网格极限、强 tempered-distribution 法则与全部 Schwartz 混合矩、非高斯性及完整共形协变，或给出该命题的严格否定。本批证明的是一个指定共同通道构造的障碍，既不构造目标极限，也不否定原始命题。

## 有限原记录中的严格比较

记 \(g=G_0(a,b)>0\)、\(t=\tanh\beta_c\)，并保留原 \(c_4=\langle M_w^4\rangle/V^2\) 正规化。取实际四个物理标为
\[
 U=(a,b,a,b),\qquad a\ne b.
\]
物理重复保留，只有流边界取对称差。固定该 tuple 后，原 \(P^U\) 的第一流有边界 \(ab\)，proper \(Q^U\) 的第一流为真空；第二流均为真空。二者都使用原 nominal \(ab\) 的 NS 顺序，并在原共同停止 \(T\) 前记录答案。不能把这个条件律的密度比与全四标先验混在一起：全局四标 prior 的比例在该 tuple 上仍为 \(1/(c_4 g^2)\)。

[NFK 的有限前缀证明](../work/natural-fk-input-and-original-prefix-kernel.md) 从真实格点 plaquette 构造一个有限前缀事件 \(E_*\)：取 plaquette 上最早的根 \(a\)，先读完指定边之前的所有原顺序 incident 边并得到双零，再在该边读到 \((1,0)\)。最后这个答案保留。删掉这些已读边后，plaquette 的另三条边仍给出 \(a\) 到 \(b\) 的路径，所以没有读入 target-separating 答案，事件在两个原条件律中都具有正概率。若 \(H_*\) 是该实际删图，令
\[
 \gamma=G_{H_*}(a,b).
\]
GKS 的路径下界和有限能量给出
\[
 0<t^3\le\gamma\le1-2(1+e^{12\beta_c})^{-1}<1.
\]
原前缀 Radon–Nikodym 恒等式随后给出
\[
 \boxed{\quad Q^U(E_*)=g\gamma\,P^U(E_*)<g\,P^U(E_*).\quad}
\]
这里只使用固定有限格点事件及实际临界相关函数。没有对边顺序重新采样，没有把生成标换成不相交新标，也没有隐藏最后一次回答。

## 指定自然正输入为何不能产生这两种记录

[CFK](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md) 与 [FG](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-fourth-geometry.md) 的既有实际输入可以写成基础正概率 \(B\) 及
\[
 B_A=\frac{\mathbf1_{\{a\leftrightarrow b\}}}{g}\,B,
 \qquad B\{a\leftrightarrow b\}=g.
\]
这里是一个 \(g\)，不是 \(g^2\)。于是 \(B\ge gB_A\)。如果一个共同 Markov 核 \(K\) 能同时满足
\[
 B_AK=P^U,\qquad BK=Q^U,
\]
正测度的支配关系会强制 \(Q^U\ge gP^U\)，与上述同一个 \(E_*\) 矛盾。该输入支配在输入侧的共同随机化、遗忘和原物理两副本自旋投影后仍成立，因此相应的已明确自然自旋输入对也受此障碍约束。

这和 [MPK](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/marked-prefix-kernel-obstruction-batch35.md) 的既有结果采用相同的正核支配原则，但输入对象和见证不同。MPK 对未标的二次/四次自旋输入及原四标 prior 给出障碍；本批对指定 CFK 正输入，在一个固定、具有正质量的物理 tuple 内给出实际查询事件。共用的原则不另计新成果。

## 适用边界与已付部分

结论需要保留这个原 tuple 与该有限前缀。它不排除其他正输入对或隐藏、另生成物理标的构造；任意更小停止也可能不显示这个事件。对于已经指定的 CR 停止，主稿给出的充分条件是 \(\rho<\gamma/g\)、\(\Lambda\ge1/(gt)\)，不声称任意阈值都保留见证。筛选后的真实完成子测度可能给 \(E_*\) 零质量，不能把本结论直接套用到它。

在每个固定实尺度的全 Gaussian 权重下，该 tuple 的原质量为正，但本批没有对这个质量给尺度一致下界。因此有限前缀障碍不能充当 Binder 正幅度、native 三阶响应绝对下界或全场非高斯性的证明。

[独立保存的 B38 后冻来源卡](../input/natural-fk-original-prefix-kernel/postfreeze-b38-source-scope.md) 保留作者对 LR/FMV 的完整来源读取。root 完整读取的是这张93行卡，不继承作者603行原来源全读。FMV 已支付原失配查询图上的无初始 \(L^p\) 线性方差损失；OC 的旧初始 \(L^p\) 条件已经支付普通完成终端的 Hölder 上界。二者不能重记为未解决。更强的终端界需要自己的证明，本批 NFK 不提供它。

root 在审查前后亲自完整读过 Ising 3.3.4 的 QST/SFC 主稿与全审共429行，范围见 [第122批后冻记录](../input/complete-proper-q-critical-records/postfreeze-terminal-source-scope.md)。这些结果从已经抽取的原 current record 构造 fresh-spin 核，保证上端自旋边缘与完整记录独立；这个方向并不产生“原正自旋输入到原前缀”的共同核。相应 fresh-spin 支付与本批障碍相容。

## 后续仍需补足的原律接口

主稿末节把剩余选择写为精确的正输入合同：如采用不同输入密度 \(h_P,h_Q\)，需要同一个核并且在支持上有
\[
 \frac{R_{k\wedge\nu}}{\xi}
 =\frac{E[h_Q\mid\mathcal F_{k\wedge\nu}]}
        {E[h_P\mid\mathcal F_{k\wedge\nu}]}.
\]
还要把这个具体正输入与实际自旋观测量及真实失配后完成权重联系起来。单独的 signed source density 不是正输入，终端权重的条件 Bayes 公式仍须保留未来因子。直接估计原 \(I_R=H_{\mathcal E}(\chi)\) 是另一条尚需实际原律估计的路线。本批没有把某个假设中的 collapse family 当成已经存在。

从原目标看，尺度一致的非高斯下界、固定幂标度与全实网格唯一性、角向/应力估计和完整 SCT 协变仍需各自的定理。任何一项局部查询或 fresh-spin 上界都不自动完成这些要求。

## 实际接续与发布记录

本批保留四件作者/审稿原串，canonical 主稿仅增加可逆的行政说明，canonical 审稿为原串。B38 来源卡也按原 blob 安装，不给它新增证明或审稿票。[第122批实际发布回执](../input/publication-batch122.json) 原样随本批安装；该回执记录的是已经发生的发布与核验，不预填本批未来事件。

本轮实际读取了适用 AGENTS.md 与三个索引中的新增 DV/EH 段落。DV/EH 在此仅作最新工作导航；本批没有读取其主证明而冒充接收或追加投票。三个索引采用单一可逆插入，其余所有同 unit 和其他 unit 的叶子都按发布时真实完整父树逐一保留。最终父提交、声明文件集、并发保留和实际发布状态分别由本批清单及后续真实回执记录。
