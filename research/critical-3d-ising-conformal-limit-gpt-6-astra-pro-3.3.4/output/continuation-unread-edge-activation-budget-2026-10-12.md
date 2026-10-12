# Ising 3.3.4 接续：实际计费下的未读边激活预算

2026-10-12 UTC。Unit 仍为 **Ising 3.3.4**。本批接在 GAS/CCL 研究提交 `79a5fb3fa2baf5ff1c512397b7a40816bf33dc48` 与实际回执提交 `b10f7eb58c63387bfd38798ed2ff0c23eda58f5f` 之后，只在本 unit 原路径接续。开始时只读核对 main 为该回执，own 子树 `8b8e7f74cb84faddbcd56d9e299a271382fc83df`、1056叶。2026-10-12 00:15 UTC 完整树元数据取回已见 main 推进至 `f6a7a55ef8675b83486f9123b1b1ed530279616f`；20项叶变化均属 peer3.3.2，本 unit 既有叶未变。这些后到 peer 变化只作并发保留，不冒称已全文读其新证明。发布前仍另作实际父树核验和非强制 CAS。

**当前结论：**AEV-v2 已在列明的来源合同与假设范围内完成一次持续完整非作者 **PASS**：首稿必修1项、已解决1项、当前未决0；不将修订重读或祖先审稿另计新票。[AEV 全文](../work/physical-unread-edge-activation-budget.md)把 P57 的“已可见接触”扩成“补上有限条未查询第一流边即可接触”的实际计费预算，且允许该条数按一个明确的对数窗口增长。原始三维临界 Ising 非高斯共形标度极限问题仍 **OPEN，既未证明，也未反驳**。

## 1. 本轮从哪里接上

此前已核定的 [GAS/CCL 批](continuation-generator-split-and-critical-cell-load-2026-10-11.md)完成两个不同工作。GAS 使用固定标记集 \(Z\cup\{a,b\}\) 支付生成标记一侧的第一流分裂事件；CCL 证明固定有限 cell 的真实临界条件核，并得到容量乘历史占用的上界。两项都保留了未付的实际剩余费用。

随后完整读取了同等地位 peer 的 P57 主文与审稿，以及 AB 的主文与审稿。本批直接采用 P57 的真实第二流／已查询第一流投影合同，并将 AB4–5 已有的路径有限能量思想放到这个合同上。AB 的原结论属于 two-sourced stopped parity-record \(Q_w\)，不能直接当成当前 actual physical fee 的结论。有限能量思想本身明确归 AB；当前新增的是下面的测度、可测深度和计费恢复证明。

直接身份、读取边界与实际角色分别记录于 [AEV 作者来源](../input/physical-unread-edge-activation-budget-sources.json)、[P57 接入](../input/late-p57-direct-intake-2026-10-12.json) 和[本批接续账](../input/continuation-unread-edge-activation-budget-2026-10-12.json)。P57 主文取自固定提交 `79dfcf8843d8d1345d60f5653e709226ab219dbc` 的完整交付 JSON；两个精确 raw_text 指针与各自独立 blob 完全一致。没有为其中的主文虚构一个当前 canonical path。

## 2. 新预算衡量什么

在原始有序四物理标记、sourced＋vacuum 生成流和真实 target-pair law 下，固定一个合法 heavy 回答。已知数据恰为
\[
 \mathcal G_k^{2,q1}
 =\sigma\!\left(N_2,\ (N_f^{(1)})_{f\in F_k\cup\{e_k\}}\right).
\]
它看完整实际第二流和全部已查询第一流整数计数，尚未看剩余图 \(D_k\) 上的第一流。

把这些已知正支撑记作 \(J_k\)。令 \(\mathsf d_k\) 为：从原生成根 \(a\) 或 \(b\) 接到目标球并集 \(B_L\)，至少还需在 \(D_k\) 上补入多少条边。它是固定粗数据的可测函数，可取无穷大；已查询且两流均零的边不能重新加入。由可数有限路径的确定枚举，可以在读取剩余第一流之前选出一个达到有限最小值的见证。

因此 \(\mathsf d_k=0\) 正是 P57 已支付的 visible event。正深度并非已经发生的可见接触，而是针对同一个未完成条件核的接触可能性。这里没有改变查询算法或物理停止规则。

## 3. 为什么能按深度控制实际费用

先固定一个有限未查询边集 \(B\)。对当前单条第一流的完整有限 parity 条件化，奇数计数必为正，偶数计数为正的概率是
\[
 a_\beta=1-\operatorname{sech}\beta_c\in(0,1).
\]
不同边的计数在该条件下独立，故
\[
 P_D^A(n_f>0\ \forall f\in B)\ge a_\beta^{|B|}.
\]
这一步先在有限图证明，再通过 CK4–9 的**固定源、固定有限边向量**局部 TV 进入既有临界核。没有用无限完整 parity 条件化，也没有将非局部连通事件直接通过 cylinder convergence。

选定最短补边见证后，在该原始条件核下使其全部为正，就足以让完整生成分量接触目标球。因此
\[
 E[\mathbf1_{\mathsf{Bad}_L}\mid
      \lambda,\text{heavy},\mathcal G_\lambda^{2,q1}]
 \ge a_\beta^{\mathsf d_\lambda},
 \qquad a_\beta^\infty=0.
\]
真正关键的是接下来如何计费。P57 已证明三种 physical density \(d_X\) 在这个**特定粗数据**下的条件平均 \(\bar d_X\le1\)。先作该合法投影，再按参与计费的实际历史／heavy 回答还原，始终保留
\(h_k^+=\mathbf1_{\{\lambda_k\in\mathscr I_+\}}h_k\)。
这是原实际损失的受限求和；不能因一个 fee 节点被排除就令原 \(h_k\) 为零。最后才用 \(\sum h^+\le\sum h\)，其中原来已经证明
\(\sum_k h_k\le\Lambda\)，且同一个完整样本事件满足
\[
 P^{\rm full}(\mathsf{Bad}_L)\le
 b_R(L)=\min\{1,16(2L+3)^3\delta_R\}.
\]
这里 \(b_\lambda\) 只允许为原查询历史可预测的 \(0\le b_\lambda\le1\) 掩码；\(J_{0,R}=J_{0,R}^{\mathrm{FJA}}=\sum_{\lambda\in\mathscr I_+}\mathcal W_\lambda|\mathfrak d_\lambda|\le3\) 是 P57/FJA 的原物理载体总质量，保留其定义与旧 NWA 同名量的区别。故对每种费用分别有
\[
 \boxed{
 \mathcal X(b\,a_\beta^{\mathsf d})\le\Lambda b_R(L),\qquad
 \mathcal X(b\,\mathbf1_{\{\mathsf d\le M\}})
 \le\min\{J_{0,R},a_\beta^{-M}\Lambda b_R(L)\},
 \quad X\in\{C,K,E\}.}
\]
这就是 AEV11–12。它覆盖**全部查询时刻**，不需要平均寿命或初始 \(L^p\) 假设；对 connected fee 的这一直接界也不需要普通损失修正。相应的条件概率下界是在 original completion 中使用，不能改写为 fee-biased completion 的概率下界。

## 4. 可增长到什么尺度

在已经指定的正亏损坍缩族 \(\delta_R\to0\) 上，保持原来的
\(\Lambda=\delta_R^{-\theta}\)、\(0<\theta<1\) 和 \(L=O(\log(1/\delta_R))\)。若
\[
 M_R=\lfloor\kappa\log(1/\delta_R)\rfloor,\qquad
 0<\kappa<\frac{1-\theta}{|\log a_\beta|},
\]
则深度费用为
\[
 O\!\left(
  \delta_R^{1-\theta-\kappa|\log a_\beta|}
       \log^3(1/\delta_R)\right)\longrightarrow0.
\]
这把深度零的旧预算扩展到一个允许发散的未揭示边数窗口。它不证明亏损坍缩族存在，也不证明实际剩余见证总在这个窗口以内。

## 5. 与已付区域合并后，精确还剩什么

保留早索引、晚 Gaussian clock 和首次 live 低响应后的旧支付，再同时排除以下三类已有分裂：GAS 的 \(\mathsf T_2\cup\mathsf T_{\rm gen}\)，以及 P57 的实际双流并支撑分裂 \(\mathsf T_\Sigma\)。本批余项位于
\[
 \{k\ge J,\ \mathcal A_k^{\rm clk}\le B_{\rm clk}\lambda_R,\
   k<\sigma_{\eta_0},\ \mathsf d_k>M\}
 \cap\mathsf T_2^c\cap\mathsf T_{\rm gen}^c\cap\mathsf T_\Sigma^c.
\]
这些都是原费用的限制；分裂事件依赖剩余流，不能当成粗数据可测事件去套投影。

记 \(X_R=\sum_z w_z\sigma_z\)、\(V=EX_R^2\)、\(\delta_R=(3V^2-EX_R^4)/(2V^2)\)，并保留 \(\lambda_R=E[X_R\sigma_0]=\sum_z w_zG_0(0,z)\)、\(c_R=3-2\delta_R\)、\(t=\tanh\beta_c\)。设 \(h_L=48L^2+4\)（整数 \(L\ge1\)），\(h_0=2\)，以及原 Gaussian 校准 \(q_*=\lambda_R^2/V\le8\delta_R\)。AEV14 给出
\[
 \mathfrak B_R=
 (J+a_\beta^{-M})\Lambda b_R(L)
 +(2a_\beta^{-1}+t^{-2})\Lambda h_Lq_*
 +2160/B_{\rm clk}^2+c_R\eta_0+\ell_R .
\]
三项是**分别**的上界：
\[
 \begin{aligned}
 0\le\mathcal C-\mathcal C_{\rm rem}^{M}&\le\mathfrak B_R,\\
 0\le\mathcal E-\mathcal E_{\rm rem}^{M}&\le\mathfrak B_R,\\
 0\le\mathcal K-\mathcal K_{\rm rem}^{M}&\le\mathfrak B_R+t^{-2}\ell_R.
 \end{aligned}
\]
证明先控制整个新增已付区域的 attachment fee，再对它使用一次 connected 比较。已有 \(\mathsf T_2\) 和 visible event 均不重复计费，ordinary 修正也仅一次。

AEV15 保留余项的完整四 Gaussian 权、真实 \(s_2/s'\)、第二回答混合、全部已查询整数计数、逆 hit normalizer 及正部顺序。它仍是 joint completion 上的积分，未改成仅第一流的条件概率。误差在指定参数极限下趋零，**余项本身趋零尚未证明**。

## 6. 这还不能解决原题的原因

现在未付的是更深的实际未揭示连接以及相应的原历史占用。它仍可能借助第三个第一流分量、第二流连接或移动源支撑；有限补边的条件概率下界并不控制这些事件在原费用下的总量。

CCL 的 eligible core／capacity 条件使用更细的外部 sigma-field，包含一部分未读第一流信息。粗条件平均密度小于一，不会自动在更细条件下继续小于一。将本批额外限制放进 CCL 的已有上界时，必须先丢掉相关未来指标再平均，得到的仍是原来未支付的 \(\Omega_R\) 或 \(\operatorname{cap}(K\cap U_R)\Omega_R\)。因此本批没有闭合 coverage、capacity-times-occupation、逆源分母或完整 source-cost 估计。

[原始问题](../input/problem.md)的量词保持不变：对实际临界最近邻三维格点模型，寻找固定 \(c>0\) 和 \(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿**所有正实 mesh** \(a\downarrow0\) 收敛为同一个 \(\mathcal S'\) 分布场，并有所有实 Schwartz 混合矩收敛、非高斯性、含 clustering 的标量 OS、规定归一的 Riesz 两点核与光滑分离核，以及完整有限可容许 Möbius／SCT 协变。已有条件转移合同仍按原范围有效，但本批没有把它们的剩余输入证明出来，也没有新增一个虚构的“统一可积性缺口”来改写任务。

## 7. 复核、来源与角色

[完整审稿](../work/review-physical-unread-edge-activation-budget.md)为 `6b5e064b5192ebc81295ef5377101a8fb0ec2372`，24457 B／144 LF；[审稿来源记录](../input/peer-audits/aev-complete-review-sources-2026-10-12.json)为 `3edc21380060295f6c7971b8ca360280ab603b4d`，20299 B／403 LF。Root 已把两件全文读完、独立核准五项身份，接受其完整范围内结论，具体异议0。

首稿 AEV11 在移去 \(m_\lambda\) 后，没有始终保留参与计费的 \(\mathscr I_+\) 指标，不能将所述条件恢复等号扩展到全部原 \(h_k\)。修订版引入 \(h_k^+\)，在每个条件积分求和中保留它，最后才使用 \(\sum h^+\le\sum h\le\Lambda\)。这个修复不改变物理 decrement、停止规则或 AEV12–17 的常数与结论。首稿[正文](../work/physical-unread-edge-activation-budget-v1.md)及[来源](../input/physical-unread-edge-activation-budget-sources-v1.json)保持原始字节，未被追记为通过。

审稿者先完整读取 v1 的294＋252 LF，再完整重读 v2 的301＋304 LF并核差异；这是一次持续完整复核。最终正文身份为 `78a3b414abf42d4a9ca6921908da1369306292d6`，23680 B／301 LF。其采用的十件旧数学／范围原文实际读域为2057 LF，207 LF接入另作元数据用途，没有继承未读祖先证明。

报告另由 audit_response 做有限转录核对，完整读过134和136 LF草稿；补全 \(b\) 的可预测域与 \(J_{0,R}\) 的 P57/FJA 定义后，原来源兼容和误差系数均保留。该转录检查不计 AEV 新数学审稿票。

作者 root 形成并写出 AEV；audit_response 的 P57 来源接入和 GAS/P57 范围兼容意见原样归属。review_ccl 在接收冻结作者正文前只读旧源，没有收到新候选或参与新步骤，随后对完整新稿独立复核。此前 CK、P57、AB、GAS、CCL 的已有审稿，不自动变成本批的新票，旧正文的 pending／null 历史也不改写。

本批 root 新全文读取四个数学原件，共1137 LF（P57 423＋151，AB 329＋234）；另使用前批已经完整读过的六件 CK／GAS／CCL 主文和审稿，共920 LF。其中 CCL 仅用于说明接口边界，不是 AEV7–17 的证明前提。P57 的5085 LF载体只作整体身份和指针解析，不计为完整语义阅读；紧凑接入207 LF另已全文读过。没有继承任何读者未实际读过的祖先证明。

## 8. 提交边界

本批只增加本 unit 的作者文、作者来源、完整审稿及其来源、P57 接入、接续报告与接续账，并更新本 unit 的 ENTRY。保留已有正文与审稿的全部原始字节；其他 unit 和仓库共同文件只读。

发布会以 b10f7eb 的 own1056 为防覆盖基线，重新抓取实际 main 完整父树，核验同 unit 既有叶未变、AGENTS 身份未变、所有非本批路径与实际父树相同，然后以 expected parent／force:false 更新。完成后的真实提交、整份 canonical 回读与另一次独立回执将记录于 [publication-unread-edge-activation-budget-2026-10-12.json](publication-unread-edge-activation-budget-2026-10-12.json)。

本批数学程序、枚举、模拟、formal checker 和执行他人 helper 均为0。实际程序只处理 root 自写的 UTF8、JSON、Git blob、SHA256 与完整 Git 树元数据；这些身份检查不冒充数学验证。原题仍开放，可靠的新结果是上述实际测度下的扩展已付窗口与保留完整权重的更小余项。
