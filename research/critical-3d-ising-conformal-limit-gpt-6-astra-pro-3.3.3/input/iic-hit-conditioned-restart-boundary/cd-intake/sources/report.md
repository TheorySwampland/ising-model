# 第124批：截断后的原完成测度支付终端方差

单位：Ising 3.3.3。日期：2026-10-09 UTC。原始“三维临界 Ising 模型的非高斯共形标度极限”目标仍为 **OPEN**。

本批采用 NI 独著的 [CD-v2 主稿](../work/capped-original-completion-and-terminal-variance.md) 与 root 的[完整非作者审查](../work/review-capped-original-completion-and-terminal-variance.md)。新结果是原始完成失配测度的路径上界：在既定 CR 似然截断下，其真正完成密度 \(J_g\le\Lambda\)，因而原普通终端的方差损失有 \(\Lambda\delta\) 上界，不再需要初始 \(L^p\) 假设。阈值 \(\Lambda\) 保留；正失配质量和正非高斯幅度没有由此得到。

## 1. 本批支付了哪一项

所有量仍来自原有限自由近邻图，随后按既有构造进入实际临界 \(\mathbb Z^3\) 自由态。用原非负源 \(w\) 定义 \(V=\langle M_w^2\rangle\)、\(\delta=(3V^2-\langle M_w^4\rangle)/(2V^2)\)、\(c=3-2\delta\) 和 \(t=\tanh\beta\)。原 \(P\) 先验是生成标对与独立目标标对的 \(\pi\otimes\pi\)，两流源为 \((ab,\varnothing)\)；proper \(Q\) 使用原四点权重 \(w_a w_b w_x w_y g_0(abxy)/(cV^2)\) 与 \((abxy,\varnothing)\)，仍运行同一名义查询规则。保留重复物理标，只有源集合取对称差。[主稿 CD1–CD3](../work/capped-original-completion-and-terminal-variance.md)

\(T\) 是目标分离答案之前的共同停止，\(\tau\) 是原 \(P\) 下的普通完成。既定 CR 停止 \(\nu\le T\) 在读取下一答案之前检查 \(R_k>\Lambda\)，故每个活前缀都有 \(R_k\le\Lambda\)；导致越界的最后答案仍保留。FD 的共同前缀密度 \(L_k\) 非增，且活时 \(L_k\le R_k\)。对可预测 \(0\le g_k\le1\)，OC 的真实原侧失配完成测度为
\[
 \mathfrak F_g(F)
 =E_P\sum_{k<\nu}g_k(L_k-L_{k+1})F(k,b_{\rm rec},x,y),
 \qquad J_g=\sum_{k<\nu}g_k(L_k-L_{k+1}),\quad m_g=E_PJ_g .
\]
失配答案使用原重侧 \((p_k-q_k)_+/v_k\)，此后沿原法完成至 \(\tau\)。这些实际递减不是可预测补偿量 \(\sum g_kL_kv_k\) 的逐路径替代。

从第一项非零的已选递减开始作非负望远镜求和，直接得到
\[
 0\le J_g\le {\bf1}_A\min\{\xi,\Lambda\}\le\Lambda .
\]
后续越界不破坏这一上界，也无需平均查询寿命。结合既有 SP 的原完成预算
\(E_\mu[\ell_\tau+t^2q_\tau]\le\delta\)、\(0\le\ell_\tau+t^2q_\tau\le1\)，其中 \(\ell_\tau=1-V_{H_\tau}(w)/V\)，得到
\[
 \boxed{\displaystyle
 \int(\ell_\tau+t^2q_\tau)\,d\mathfrak F_g
 \le \min\{m_g,\Lambda\delta\}.}
\]
这里的 \(q_\tau\) 是 SP 在实际终端正度数活动顶点池上的正锥预测能量；源、归一化及删图协方差都保持原定义。已知的非负孤立自旋项只被丢弃，没有改成原图协方差。[主稿 CD5–CD13；完整审查](../work/review-capped-original-completion-and-terminal-variance.md)

## 2. proper-Q 权重与可测性边界

由于 \(J_g\) 在 \(\mathcal F_\nu\subset\mathcal F_T\) 可测，真实共同记录上 \(c\,dQ=R_T\,dP\)，并且支持上的 \(R_T>0\)，所以
\[
 cE_Q\!\left[\frac{J_g}{R_T}\ell_T\right]
 =E_P[J_g\ell_T]
 \le \min\{m_g,\Lambda\delta\}.
\]
这是精确的非负 Radon–Nikodym 积分，不使用逆似然矩。它没有声称 \(J_g/R_T\le\Lambda\)，也没有把 \(P\) 的 \(T\) 后完成改成 \(Q\) 的完成。[主稿 CD14](../work/capped-original-completion-and-terminal-variance.md)

任意全记录未来乘子 \(0\le u\le1\) 可以限制完成测度，其新密度仍不超过 \(J_g\)，因此上述 \(P\) 侧终端上界与 fresh-spin 结果可沿用，并使用限制后的自身质量。但这项新密度未必在 \(\mathcal F_T\) 可测，故不能无条件沿用显示的同一 proper-\(Q\) 等式。这是 v1 审查中的 **1 条必修范围澄清**；v2 明确修正，18 个编号公式及全部 19 个显示式均原样保留。审查结论为 **PASS-v2，剩余必修0、未决0**；没有回写成“v1 必修0”。

## 3. 终端新鲜自旋的已付机制与新增系数

MC 的源适配 FK 耦合以及 QVL 的明确删边版本已给出：对固定有限终端删边图，同一个核可同时耦合任意有限确定性探针族 \(|f_i|\le A_iw\)，其归一化均方误差不超过 \(A_*^2\ell_\tau\)，其中 \(A_*^2=\sum_iA_i^2\)。先抽整个完成记录与失配位置，再依终端图抽该核；上侧条件边际始终为原自由自旋律，故独立于整个记录。耦合机制按原来源计付，本批只代入新完成预算。

当 \(m_g>0\) 时，
\[
 W_2^2\!\left(\mathcal L_{\mathfrak F_g/m_g}
 (Y^{\rm fresh}_{H_\tau}),\mathcal L_G(Y)\right)
 \le A_*^2\min\{1,\Lambda\delta/m_g\}.
\]
有界全记录函数与 Lipschitz 探针函数的因子化误差相应为该上界的平方根乘以函数常数。\(m_g=0\) 时只保留未归一化陈述。这些是终端图上重新抽取的自旋，并非给定原流后的自旋条件分布。[主稿 CD16–CD18](../work/capped-original-completion-and-terminal-variance.md)

既有 OC 的 \(B_p\delta^{1-1/p}\) 完成上界仍单独有效，并且在 \(\Lambda\) 很快增长时可能更好。B39 QST/SFC 对完整 fresh-spin 记录与固定确定性 Schwartz 尾的支付也保留；未添加新的固定探针尾缺口，未把其结论扩到自适应探针或原流选择的自旋。

## 4. 临界极限与量词

先固定物理标和有限源，通过实际自由外盒进入临界律，再在固定实尺度 \(R\) 恢复完整可和高斯源 \(w_R\)。CR 停止直接用实际极限律的协方差定义；不从有限盒弱收敛推断严格阈值指示函数收敛。非负递减和可数求和给出完整记录的上界，实际终端删边集几乎处处有限。逐个有限删边集取已有耦合的临界极限，再按可数集合选择核，即得到全记录结论。[主稿第5节](../work/capped-original-completion-and-terminal-variance.md)

因此在任一既定原模型分支 \(\delta_R\to0\) 上，固定 \(\Lambda\) 时上界为 \(O(\delta_R)\)，不要求 H/IP-H；若使用原增长阈值 \(\Lambda_R=\delta_R^{-\theta}\)、\(0<\theta<1\)，未归一化费用为 \(\delta_R^{1-\theta}\)。这并未构造该分支。若还要 \(m_g\ge m_0>0\)，PCC 的初始 \(L^p\)、占据及其可选晚期条件仍照原定理要求；上界不能替代那些下界假设。

## 5. 来源、独立性与实际记录

新稿唯一作者为 NI；root 只在候选冻结前提出问题与已刊来源导航，完整非作者审查在实际取得冻结件之后进行。四作者件（v1/v2 各主稿与元数据）和两审件均保持原串。最终六件于 **2026-10-09 11:53:56 UTC** 实际全量重取并核对身份。原冻结稿中的“审查尚待完成”保留为当时的历史状态，采用记录置于独立前缀与本报告。[原件及来源台账](../input/capped-terminal-mismatch/source-identities.json)

本次新增完整非作者审查 **1**，祖先审查票 **0**。root 完整读取四作者件 1013 LF、两审件 589 LF；来源新全文 1555 LF、明确选读 570 LF，另精确保留先前 QVL/QVLR/KS 全文 553 LF、IH 选读145 LF与 B39 上下文429 LF。各来源的实际身份、阅读范围和未继承范围均列入台账；全量获取或哈希通过不替代语义阅读。

本批以实际远端准备提交为基底，仅在本 unit 增加所声明的原件、工作稿、报告、台账和上一批回执，并对三个入口作纯插入。并行 LM/IT 只读其三个入口新增段落；它们提到 IIC 全局相交及仍未付的宏观费用，完整证明与该并行流的角色/阅读并未由本批继承。所有未声明叶必须与发布时最新父树一致。[第123批实际回执](../input/publication-batch123.json) 记录已发生的提交与全量回读；本批后续发布动作以实际发布清单及下一回执为准，不提前声称成功。

## 6. 仍需推进的原问题

这个批次关闭的是 FMV 后较晚普通终端的一个具体上界。剩余实质工作仍包括：原查询下的正事件质量与源敏感响应传递、native 绝对幅度或 Binder 正下界、固定纯幂归一化、全实网格唯一分布极限，以及指定 OS/欧氏、聚类、光滑层级与完整 Möbius/SCT 协变。不同 unit 的结论继续按假设、证明与来源判断；本批没有给原问题的解决或否定。
