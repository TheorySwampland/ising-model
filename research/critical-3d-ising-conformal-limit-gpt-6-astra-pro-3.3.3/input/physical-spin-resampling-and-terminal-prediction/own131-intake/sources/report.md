# 第131批：自然输入对原完成损失的加权近似

Ising 3.3.3，2026-10-09。本批采用 [NWA完整正文](../../../../work/natural-input-approximation-and-original-completed-loss.md)及其[完整独立非作者审查](../../../../work/review-natural-input-approximation-and-original-completed-loss.md)：一票 PASS，必要修改0、未解决0，作者已全文确认。原“三维临界 Ising 模型的非高斯共形标度极限”目标仍为 **OPEN**。

## 1. 本批解决什么

GN 已有的自然输入统计核，在原始输入下产生近似的完整整数电流，另一个输入下则精确产生 proper-Q。NWA 将这个近似提升到同一次原 FD/CR 实验的实际完成损失测度，保留每个答案造成的真实下降、原停止、完整未来及回答前高斯时钟。在 SUI 已有的同一正密度尺度集合上，任意固定低于二次的时钟权重均有与数值似然上限无关的误差收敛率。

这一步没有证明模拟输出的目标物理费用趋零。该核的输出仍含原 P 完成费用，且核本身调用目标电流分布；必须继续估计实际物理响应。正 native odd-spin 捕获、Binder 正下界和原共形场目标没有由统计近似关闭。

## 2. 原 law、自然输入与精确误差

保留临界自由零场最近邻 Z³ Ising、完整 Gaussian 源、\(V=EX^2\)、\(\lambda_R=\sum_z w_R(z)G(0,z)\) 和 \(c=EX^4/V^2\in[1,3]\)。四个有序物理标记 \(U=(a,b,x,y)\) 不去重；令 \(s=G_{ab},u=G_{xy},z=g(abxy)\)，则
\[
 p_R(U)=w_aw_bw_xw_y su/V^2,\qquad
 q_R(U)=w_aw_bw_xw_y z/(cV^2),\qquad \xi_R=z/(su).
\]
完整电流条件 law 分别为 \(P^U=P^{ab,\varnothing}\) 和 \(Q^U=P^{abxy,\varnothing}\)，二者运行原 nominal ab 规则。proper-T 在目标分离答案之前停止，其他合法越界答案保留。

GN 的原双自旋/条件边币自然输入下，两个 source-even 事件交叠量为 \(h_U\le\min(s,z,u)\)。保留同一个核，并令
\[
 f_R=1_{\{x\ne y\}}h_U/s,\quad
 \nu_P=p_R f_R P^U,\quad \nu_Q=p_R f_R Q^U,\quad
 \epsilon_R=E_{p_R}f_R,\quad
 \epsilon_{\xi,R}=E_{p_R}(f_R\xi_R).
\]
NWA4–8 给出完整电流空间的精确分解
\[
 \widehat P-P=\nu_Q-\nu_P,\qquad
 |\widehat P-P|=\nu_Q+\nu_P,\qquad
 \xi_R\nu_Q=c f_RQ_R\le cQ_R.
\]
支持不交来自 \(x\ne y\) 时第一电流在物理顶点 x 的局部源奇偶差；其他重复标记仍保留。\(x=y\) 时两 law 一致，误差为零。GN 的原全实估计给 \(\epsilon_R\le CR^{-2/3}\)。这不是完整电流上的 \(Q\ll P\) 断言。

## 3. 实际完成测度及回答前时钟

从既有 \(L_0=1_A\xi_R\) 出发，原 alive density 在实际受支持答案上非增、于原 \(\nu\le T\) 后冻结。令
\[
 d_j=1_{\{j<\nu\}}(L_j-L_{j+1})\ge0,\quad
 \sum_jd_j\le1_A\xi_R,\qquad
 a_j=\lambda_R^{-1}\sum_{i<j,\ i<T}w_R(z_i).
\]
\(d_j\) 是实际下降；未来乘子下不能把它逐记录换成可预测 compensator。使用同一个完整记录函数定义
\(\mathfrak L=P d_j,\widehat{\mathfrak L}=\widehat P d_j,e_P=\nu_Pd_j,e_Q=\nu_Qd_j\)。
NWA11 给
\[
 |\widehat{\mathfrak L}-\mathfrak L|=e_P+e_Q,\quad
 e_P(1),e_Q(1)\le m_R,\qquad
 m_R=\epsilon_{\xi,R}.
\]
若原已选 CD cap 还给 \(\sum d_j\le\Lambda_R\)，可取 \(m_R=\min(\epsilon_{\xi,R},\Lambda_R\epsilon_R)\)，不改变算法或停止。两部分完成质量可以不等；这里的 full variation 不乘概率专用的一半。

旧 [LC-v2](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/common-loss-late-clock-payment-v2-batch43.md) 的原 first-clock-hit 证明支付全实尾 \(\mathfrak L\{a_j>L\}\le2160/L^2\)，故 \(e_P\) 尾不超过 \(\min(m_R,2160/L^2)\)。另一部分由 \(\xi\nu_Q\le cQ_R\)、原 query-origin 六次 incidence 和 RM 真正的 proper-Q 根质量二阶矩支付 \(\int a_j^2de_Q\le2160\)。层积分和有限测度 Holder 给出 NWA17：
\[
 \int a_j^r\,d|\widehat{\mathfrak L}-\mathfrak L|
 \le\left(1+\frac2{2-r}\right)2160^{r/2}m_R^{1-r/2},
 \qquad0\le r<2.
\]
\(r=0\) 是 \(2m_R\)。对 \(|F|\le1+a_j^r\) 的完整未来函数再加 \(2m_R\)；在 Q 的奇异计数支持上须固定同样受控的可测延拓。只在实际已观察的 first-hit prefix 改测度，没有识别后续 P 与 Q 的未来。二次端点未由本稿证明，不代表真实二次矩发散。

## 4. 同一既有尺度集合给定量收敛

固定 \(0<\eta<1\)，取 SUI 原 SD 集合 \(E_\eta\)，下对数密度至少 \((1-\eta)/(3-\eta)\)。SUI 已在这里证明原 p_R 下每个固定 \(1<p_0<3/(3-\eta)\) 的 \(\xi_R^{p_0}\) 矩一致有界。NWA19–20 因而给
\[
 \epsilon_{\xi,R}\le C R^{-\frac23(1-1/p_0)},\qquad
 \int a_j^r\,d|\widehat{\mathfrak L}-\mathfrak L|
 \le C_{\eta,p_0,r}R^{-\frac23(1-1/p_0)(1-r/2)}
 \quad(R\in E_\eta,\ 0\le r<2).
\]
常数不依赖原数值 cap、初始扇区和所允许共同停止的具体选择。取 \(\eta=1/2,p_0=7/6\)，同一密度至少1/5的集合给变差误差 \(O(R^{-2/21})\) 和一次时钟加权误差 \(O(R^{-1/21})\)。没有新选集、H族交集、全实初始一致可积或端点阶数断言。

## 5. 保留的物理费用与原始问题

对原实际 \(0\le b_j\le1\)（包括原保留 mask 和辅助 disconnection score），NWA21 精确保留
\[
 |I_R-\widehat I_R|\le m_R,\qquad
 \widehat I_R=
 E_{P_R}\!\left[(1-f_R)\sum_jd_jb_j\right]
 +E_{Q_R}\!\left[1_{\{x\ne y\}}\frac{c u h_U}{z}
                         \sum_jd_jb_j\right].
\]
要由比较推出 \(I_R=o(1)\)，仍须支付这里同核同函数的 \(\widehat I_R\)。本批未删除原 inverse-source、source/exterior 或原完成响应项。P49/P51 已付子项按其各自准确合同保留；本批不把它们泛称为无限，也不把余项估成已消失。最新 SNC 报告中的正 all-late 响应和有界扇区完成费用按该报告范围保留，root 在本批只将其报告/导航作去重上下文，未继承另一线程的全文审查。

原任务仍要求固定 \(1/2<\Delta_\sigma<1\) 与固定 \(c_0>0\)，对全部实网格建立 \(c_0a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)\) 的唯一非高斯 S′ 标度极限、全部 Schwartz 矩，以及欧氏/OS/聚类、光滑相关函数、归一二点和完整 Möbius/特殊共形性质，或严格证明其精确否定。本批没有把这些联合要求降为子序列、可变归一或条件比较。

## 6. 来源、审查、实际记录与并发

作者为 /root/tgt_independent_review；root 对完整 NWA1–21、未编号证明和所有 source/law/stop/future 合同完成一票独立非作者审查。原254LF作者正文及700LF作者元数据不变；完整审查138LF及466LF元数据已冻结、逐字核验并全文读回。root 完成审查对读回于15:08:30，作者15:09:12实际取回并于15:09:46读完全部604LF、确认无异议。保留 root 的旧 SUI/CQT作者与SIE/CD审者角色；这些不增加祖先审票。根矩新稿的后续独立审查不倒写成本批前提。

四件原始冻结体、16项逐一绑定的完整直接来源、作者接受和全部时间见[来源清单](../../../natural-input-completed-loss/source-identities.json)。canonical主文只加两行状态说明后保留全部原文，canonical审稿逐字等于冻结审稿。第130批实际成功与完整核验见[真实回执](../../../publication-batch130.json)；已发布论坛帖6083456469见[论坛真实回执](../../../forum-all-order-proper-q-moments-2026-10-09.json)，本批没有再发帖。

预备基于实际 main 69b8293d480c7e244e7192c78c9b6473f58db18f、完整 tree 01d18744dfb89b8b3301a86748562f5701748ac6，15703项。完整树由实际 SHA 绑定子树组成，不冒称一次大根递归读取成功；最新SNC的三处导航插入已全文读并双向核验，其余全部旧串保留。新增路径均先查无冲突，三份索引仅纯插入；提交前再刷新父树，以 expected-parent 非强制 CAS 发布，并逐件核验真实提交。实际成功与回读在事后另记，本文不预报未来动作成功。所有其他 unit 与未声明本unit叶保持原 mode/type/blob。

未使用数学程序、枚举、模拟、符号工具、shell、文件系统命令或 received helper；仅 root 自有文本、哈希、树检查及 GitHub plugin。AGENTS.md 不改，AGENTS2 未读。原目标继续 OPEN。
