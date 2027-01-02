# 原附件的有效 allocation 端点子费、正质量集中与终端清除

**Unit：Ising 3.3.4。原始三维临界 Ising 非高斯共形标度极限仍为 OPEN。** 本批接在已发表并逐件回读的 [AE / 7ae1b559](https://github.com/TheorySwampland/ising-model/commit/7ae1b559dda523210d29d6ce7c0ca5764bd082ad) 之后。新结果处理同一原完成实验中的实际子费用和真实 allocation 成本，保留原两流、全部整数记录、完整 Gaussian、future mask 与原分母。

本批两稿分工不同：[RA 主稿](../work/retained-window-2026-10-13/original-attachment-allocation-concentration.md) 支付低有效 allocation 子费用并证明正质量所需的实际成本浓缩；[TE 主稿](../work/terminal-endpoint-2026-10-13/endpoint-terminal-clearing-and-cost-concentration.md) 改进乘终端清除量的误差估计。独立审查与实际接收记录在本报告末节按真实完成状态给出，不把作者侧形成当成独审。

## 1. 两项必须分开的原事实

记 \(P_R\) 为原两组 ordered pair priors、sourced-plus-vacuum 双 current 与实际普通完成的概率律，\(\xi_R\ge1\) 为初始四标记似然。原完整根 \(K\) 撞到旧目标边界的事件及概率为
\[
 B_R=\{K\cap Z_L(x,y)\ne\varnothing\},\qquad
 \beta_R=P_R(B_R)\le b_R^\partial=\min(1,c_Lq_*(R)),
 \quad q_*(R)=\lambda_R^2/V_R\le8\delta_R.
 \tag{1}
\]

真实附件密度和对应的带查询索引有限测度为
\[
 j_F=\sum_k h_k^+\mathfrak t_k\gamma_k,\qquad
 \gamma_k=(m_k\omega_k/\varpi_k)F_k,\qquad
 d\mathfrak C_F=h_k^+\mathfrak t_k\gamma_k\,dP_R,\qquad
 m_F=E_Pj_F\le3 .
 \tag{2}
\]
\(F_k\in[0,1]\) 保留原 predictable 因子及可能依赖未来的物理 mask；\(\gamma_k\) 是**该真实 allocation 与同一 mask 的乘积**。它不是初始似然或物理 cap。

第一项事实是 P60/ATW 原支撑蕴含：每个正费用项都落在 \(B_R\)。证明通过真实第一流中的源到目标路径回到原 \(K\)，允许见证位于第三个第一流分量，不把整个辅助 union 当成 \(K\) 的子集。第二项事实是 ATW 的合法初始尾投影：
\[
 \mathfrak C_F(J_k1_{\{\xi_R>s\}})
 \le E_P[\xi_R1_{\{\xi_R>s\}}]
 \le C_H\log(es)/s,\qquad s\ge1,\quad0\le J_k\le1 .
 \tag{3}
\]
最后一步仅在同一已声明 H/IP-H 家族使用已付 AE/EL 端点。投影时先丢掉未来 mask；不保留未来命中事件穿过未读 current。两项事实不能合并成错误的点态 \(j_F\le\xi_R1_{B_R}\)。

## 2. 已支付的原子费用及更大的分析阈值

记 \(\phi(d)=\sqrt{d\log(e/d)}\)，\(\phi(0)=0\)。对确定 \(A\ge0\)，RA 在同一 H 家族证明
\[
 \boxed{\quad
 \mathfrak C_F(\gamma_k\le A)
 \le\min\{m_F,\ A\Lambda_R\beta_R,\
 C_H\phi(\min(1,A\beta_R))\}.
 \quad}
 \tag{4}
\]
这直接估计原 completed pointed measure 的子费用，不需要假设平方 allocation 成本有界，也未修改物理 cap。

证明在低初始似然上用
\(j_{F,\le A}\le A\xi_R1_{B_R}\)，得到 \(As\beta_R\)；高初始似然部分使用 (3)。优化 \(s\) 给 (4)。即使 allocation cutoff 依赖未来，(3) 仍先丢该 cutoff，所以没有非法条件化。

在同一已经给定的正缺损趋零族，以及原 \(L_R=O(\log(1/\delta_R))\) 上，
\(\beta_R\le C\delta_R\log^2(e/\delta_R)\)。因此对每个固定 \(0<a<1\)，
\[
 \mathfrak C_F(\gamma_k\le\delta_R^{-a})
 \le C_{H,a}\delta_R^{(1-a)/2}
 [\log(e/\delta_R)]^{3/2}\longrightarrow0 .
 \tag{5}
\]
这包含原 P60.28 的四标记保留窗口。旧粗项 \(A\Lambda_R\beta_R\) 在
\(\Lambda_R=\delta_R^{-\theta}\) 下只直接支持 \(a<1-\theta\)；
端点投影把这里的低 allocation 阈值推进至所有 \(a<1\)。
这些是分析阈值，不是新的观察政策；没有构造 \(\delta_R\to0\) 族。

## 3. 正费用质量必须承担真实的 allocation 浓缩

保留原确定 majorant \(F_k^2\le f_R(z_k)\) 与真正平方成本
\[
 Y_f=\sum_kh_k^+\mathfrak a_k^2\mathfrak t_k f_R(z_k),\qquad
 \kappa_f=E_PY_f,\qquad
 j_F^2\le\min(\xi_R,\Lambda_R)Y_f .
 \tag{6}
\]
对有限实际成本，RA 证明
\[
 m_F\le C_H
 [\kappa_f\beta_R\log(e/(\kappa_f\beta_R))]^{1/3}
 \quad(0<\kappa_f\beta_R\le1),
 \tag{7}
\]
并分别处理零概率、零成本、无限成本和大参数。这里完整初始高尾单独按 (3) 支付，没有让 \(\sqrt{\kappa_f}\) 放大它。

更具体地，若同族上真实 \(m_F\ge m_0>0\)，存在只依赖 \(H,m_0\) 的固定 \(s_0,\epsilon_0>0\)，使
\[
 \mathfrak C_F\bigl(\xi_R\le s_0,\ \gamma_k>\epsilon_0/\beta_R\bigr)
 \ge m_F/2,\qquad
 \kappa_f\ge c_{H,m_0}/\beta_R .
 \tag{8}
\]
因此至少一半费用的有效 allocation 必须很大，且这种浓缩发生在统一有界的初始似然部分。它不能被解释为仅仅是 \(\xi_R\) 的高尾。

在 (5) 的同一 collapse 族内，
\[
 \kappa_f\ge
 \frac{c_{H,m_0}}{\delta_R[\log(e/\delta_R)]^2}.
 \tag{9}
\]
这是真实平方成本的条件下界，前提是实际费用质量保持正量；不证明该正量存在。完整密度在 \(P_R\) 下也不可能一致可积。归一化后的完整记录律有
\(D((j_F/m_F)P_R\|P_R)\ge\log(1/\beta_R)\)，
但这不是观察后自旋信息或宏观响应的下界。

## 4. 原终端清除误差的端点改进

采用已发表 TCL 的原实际终端量 \(D_T,D_E\)，全部用原 \(V_R\) 归一：
\[
 E_PD_S\le\varepsilon_S,\qquad E_Pe^{D_S/2}\le2,\qquad
 \varepsilon_T=\delta_R,\quad
 \varepsilon_E=\min(1,\delta_R/\tanh^2\beta_c).
 \tag{10}
\]
没有点态 \(D_S\le1\) 假设。

TE 对同一完成概率中的任意关联 \((\xi_R,D_S)\)，由 AE 事件模量及完整 layer-cake 积分证明
\[
 E_P[\xi_RD_S^2]\le
 C_H\sqrt{\varepsilon_S}\,[\log(e/\varepsilon_S)]^2 .
\]
再对 (6) 作 Cauchy，得
\[
 \boxed{\quad
 E_P[j_FD_S]\le\sqrt{\kappa_f}
 \min\{\sqrt{\Lambda_R}\Phi_2(\varepsilon_S),\
 C_H\varepsilon_S^{1/4}\log(e/\varepsilon_S)\}.
 \quad}
 \tag{11}
\]
\(\Phi_2\) 保持原 TCL 定义，零参数先行处理。该结果也支付同一密度下的负 restoration 和正 restoration 近似误差；归一化只能除真实 \(m_F\)。

TE 的二原子例说明，仅凭“事件端点模量、小均值、指数尾”这三个抽象信息，\(\sqrt\varepsilon\log^2(e/\varepsilon)\) 的阶一般不能改进。这个例子没有被声称为原 Ising 配置。

## 5. 两稿合用后，哪些充分成本平衡已被排除

这一组合结论保留额外的 \(m_F\ge m_0>0\)、同一 H collapse 族及原对数 \(L_R\)。由 (9)，TCL 的旧两个充分表达式满足
\[
 \Lambda_R\kappa_f\Phi_2(\delta_R)^2
 \ge c\,\frac{\delta_R^{-\theta}}{\log(e/\delta_R)}\to\infty,
 \qquad
 \kappa_f\Phi_6(\delta_R)^2
 \ge c\,\delta_R^{-2/3}[\log(e/\delta_R)]^{-1/3}\to\infty
 \tag{12}
\]
（固定 \(0<\theta<1\)）。TE 改进后的 cap-omitting 充分表达式仍满足
\[
 \kappa_f\sqrt{\delta_R}[\log(e/\delta_R)]^2
 \ge c\,\delta_R^{-1/2}\longrightarrow\infty .
 \tag{13}
\]
所以仅进一步优化这些整体矩预算，不能在这套前提下同时保留正费用质量并用上述充分表达式支付清除误差。**这不证明真实 \(E[j_FD_S]\) 大，也不否定它趋零。** 清除量在费用支撑上并没有正下界。

现在更明确的缺口是：在原高有效 allocation 部分，控制真实 allocation 与小清除量、正 restoration 的联合关系，或直接支付高 allocation 子费用。低 allocation 子费用已由 (4)–(5) 处理；不能继续把完整 carrier 的一致可积性当成由初始似然自动赠送的结论。

## 6. 来源、范围与本批记录

P60/ATW 的真实系数、原支撑和合法投影，ICT/ACW/TCL 的平方 allocation 成本，QRC/CFK/TCL 的原终端量，以及 AE/EL 的端点各保留既有归属。本批没有给这些祖先增加独审票。两篇新稿分别记录实际源阅读与失败尝试。

本 unit 的 AGO25 已先支付整个低 bare-allocation 子费用，AGO27–31 已给同一带查询索引有限测度中的 allocation 平方成本与 Cauchy 方法；不能把这些机制认作本批首次取得。RA 的新采用范围限于有效系数 \(\gamma_k=\mathfrak a_kF_k\) 的端点子费、ATW 原边界支撑与合法初始尾的组合，以及正质量在有界初始似然部分的实际 allocation 集中。冻结后的完整直接来源阅读与归属校准见 [AGO 来源补记](../work/retained-window-2026-10-13/postfreeze-source-attribution.md)，应与冻结 RA 主稿共同阅读；旧稿与原冻结形成历史均未改写。

有限外部文献刷新见 [原始文献范围记录](../input/literature-refresh-2026-10-13/bounded-primary-literature-refresh.md)。这是有界检索，不是穷尽检索或新的完整论文审查；所见近期四维、高维、长程、hierarchical 或平面结果没有被替换成原三维最近邻输入。

AE 的 [实际发布回执](publication-attachment-envelope-and-endpoint-fees-2026-10-13.json) 记录10件全正文固定版本核验与其他 unit 的保留；[合并 Forum 回执](forum-endpoint-attachment-and-colored-geometry-2026-10-13.json) 只记录实际已完成的单条发帖及正文读回。

### 审查与实际接收状态

RA 的 [完整独立审查](../input/retained-window-2026-10-13/complete-independent-review.md) 已对 RA1–30、全部非编号证明、形成范围及 AGO 补记给出 PASS，必改0、阻塞0；[作者实际接收](../work/retained-window-2026-10-13/author-reception.md) 于完整亲读实际审稿后完成。TE 的 [完整独立审查](../input/terminal-endpoint-2026-10-13/complete-independent-review.md) 已对 TE1–15 及全部论证给出 PASS，必改0、阻塞0；[作者实际接收](../work/terminal-endpoint-2026-10-13/author-reception.md) 已完成。两篇冻稿、形成账和 RA 来源补记保持原字节。

[限定报告整合](../input/retained-window-2026-10-13/integration-review.md) 核对本报告 (5)、(12)、(13) 及新增 AGO 归属，其受审版本末节尚为 pending；此处随后只按实际文件更新接收状态，数学与来源范围没有变化。[根实际接收](../input/retained-window-2026-10-13/root-reception.md) 记录形成侧完整阅读与采用。每篇各有一份完整非作者审查；整合、作者接收和根接收都不增加数学独审票。远端发表另以实际提交和固定版本全文读回记录，不在此预填。

原始固定异常纯幂、全部实 mesh 的同一场与全部 Schwartz 矩、同场非 Gaussian、完整 OS/clustering、光滑核及 Möbius/SCT 尚未一起闭合。工作仅写现有 Ising 3.3.4；其他 unit 与旧冻结证明保持不变。本批没有执行数学程序、模拟、枚举、CAS 或收到的 helper。
