# 第三十七批：条件 FK 接线控制真实损失，有限腔费用随强度消失

**Unit：Ising 3.3.10。日期：2026-10-12 UTC。状态：唯一完整非贡献者独审 scoped PASS、零数学 R1；root 与写作作者均已实际完整接收，主稿仅两处状态更新，数学未改。三份批次文档已整合，root 已完成最终文档接收；本批实际发布 pending。原始问题 OPEN。**

## 1. 得到的是哪一个真实损失比较

[CWC 主稿](../work/conditional-wiring-cavity-bound.md)使用原始三维、零外场、单位最近邻耦合的临界 Ising 自由态。固定确定性、非零、非负且可求和的源 \(w\)，令 \(V_w=G_E(w,w)>0\)，二次和保留有序端点和对角项。原始完整高斯 \(w_R(x)=e^{-|x|^2/(2R^2)}\) 在每个实数尺度 R 都适用，源与方差归一化不变。

独立探针为实际普通障碍边际，\(g=(-\Delta)^{-1}\) 采用每条有向最近邻边速率 1、总速率 6：
\[
P(\mathcal O^u\cap F=\varnothing)=e^{-u\operatorname{cap}_g(F)},\qquad
A_w(u)=\frac{\mathbb E V_w((\mathcal O^u)^c)}{V_w}.
\]
记 \(\gamma=g(0)\)，\(\theta(u)\) 为原点属于某个无限空缺分量的概率。对于有限截断 \(O_N=\mathcal O^u\cap Q_N\)，在其真实删图和同一保留源 \(z_N=w\mathbf1_{O_N^c}\) 下，定义两个正概率条件事件的 FK 增量 \(C^P_N,C^J_N\)。本批证明
\[
0\le\frac{\mathcal I_w(u)}{V_w}\le1-A_w(u)
\le \underbrace{\liminf_{N\to\infty}
 \frac{\mathbb E\min\{C^P_N,C^J_N\}}{V_w}}_{\mathfrak W_w(u)}
 +2[1-\theta(u)]+2[1-e^{-u/\gamma}].
\]
这里 \(\mathcal I_w\) 是 ORM27 的实际累积保留端点响应。minimum 在同一个障碍样本上先取，再作障碍期望；scalar liminf 在期望之后、固定 \(w,u\) 时取。最后两项随普通强度 \(u\downarrow0\) 消失。没有改换原 obstacle law、vacuum law、FK law、温度或源归一化。

## 2. 两个条件事件及其真实分布

对有限删除边集 K，令 \(H=E\setminus K\) 保留所有顶点。实际原 vacuum 在 K 上的奇边限制 B 满足
\[
D_K=\sum_{B\subset K}t^{|B|}I_{\partial B},\qquad
q_K(B)=\frac{t^{|B|}\phi_H(I_{\partial B})}{\phi_HD_K},
\qquad d\psi_K=\frac{D_K}{\phi_HD_K}\,d\phi_H,\qquad t=\tanh\beta_c .
\]
\(\psi_K\) 是全图真实 FK 法在 H 边上的边际。主稿分别用高温展开和 Edwards–Sokal 簇着色重建这两个恒等式，并在固定有限 K 下合法取无限自由体积极限。

采用 peer LP43 的共同修复集 \(P(K)\)：所有碰到 K 的单位小方格中保留的边，满足 \(|P(K)|\le12|K|\)。有限 plaquette 填充证明它修复每一个实际可行完整标签。令 \(\mathsf Q_K\) 为 P 全开，\(\mathsf J_K=\{D_K=d_K\}\) 为密度达到可行最大值；则
\[
\phi_H(\mathsf Q_K)\ge t^{|P(K)|}>0,\qquad
\mathsf Q_K\subseteq\mathsf J_K,\qquad
\psi_K(\cdot\mid\mathsf T)=\phi_H(\cdot\mid\mathsf T)
\quad(\mathsf T=\mathsf Q_K,\mathsf J_K).
\]
两个增量都是 \(\phi_H(\mathsf S_H(z)\mid\mathsf T)-\phi_H\mathsf S_H(z)\)。所需 association 来自真正全图 FK 边际，不能由任意递增密度倾斜代替。条件事件包含关系本身不给出两个条件增量之间的大小关系。

饱和也等价于 QF45 的修正 rank 为零：
\[
r_K=n_K-k_K-(c_H-1)=0.
\]
其中 \(c_H\) 是确定删图分量数；删图不连通时不能省略修正项。本批不采用 QF 的额外 fiber 概率或费用幅度结论。

## 3. 从同分量路径等式到有限腔费用

若两个端点在同一个确定 H 分量中，任何全图开放路径给出的 K 标签都可行。在饱和事件上，该标签及路径的保留部分在每个 H 开放簇中均具有偶边界，因此两个端点已经在 H 中相连。于是对支撑在同一确定分量内的非负源，完整同源损失满足
\[
0\le G_E(z,z)-G_H(z,z)\le\min\{C^P_K(z),C^J_K(z)\}.
\]
一般源还可能跨不同确定分量，主稿明确保留相应 fragmentation 项。

有限顶点障碍只有一个确定无限保留分量。把保留源拆为该分量上的 \(z_\infty\) 和有限腔上的 \(z_{\mathrm{fin}}\)，其额外损失至多 \(2G_E(z_{\mathrm{fin}},w)\)。任何在后续 fresh FK 实验之前选定的、几乎必然有限的 \(O'\subseteq\mathcal O^u\)，即使依赖完整障碍，均满足
\[
\mathbb E\,2G_E(z_{\mathrm{fin}},w)\le2[1-\theta(u)]V_w .
\]
原因是全局无限空缺路径在删去较小障碍 \(O'\) 后仍保留。端点源被移除的费用另由精确二次恒等式控制为 \(2[1-e^{-u/\gamma}]V_w\)。这些费用用原协方差加权，因而无需高斯幅度或 \(W^2/V_w\) 的估计。随机子集选择的可测性来自可数有限集合上的真实 quenched 核；不允许用同一个随后 fresh FK 样本选择其图或源。

## 4. 普通强度与固定源的两个极限

标准离散游走的 \(g_{\rm disc}=6g\)，故标准 interlacement level 为 \(6u\)。有限避集概率唯一决定障碍子集法。Sidoravicius–Sznitman 的已有定理提供某个正强度下几乎必然的空缺渗流；主稿用独立 dyadic 障碍的尾并集及强度单调性，证明 \(\theta(u)\to1\) 对所有正实数 \(u\downarrow0\) 成立。这里不要求无限空缺分量唯一，也不给速率或 fractional 扩展。

无限障碍的物理方差极限使用 ORM27 的一致删域近似。对每个确定诱导域 D，
\[
0\le V_w(D)-V_w(D\cap Q_N)\le
2W\sum_{x\notin Q_N}w_x+
4W\sum_{x\in Q_N}w_xm_N(x)\longrightarrow0.
\]
\(m_N\) 是原模型全盒 plus 磁化；采用 ADS 已有的 \(m^*(\beta_c)=0\)，并用有限单调自旋耦合重建估计。只在固定可求和源下使用支配收敛，未给随高斯尺度统一的截断速率。由 \(D_N\cap Q_N=D\cap Q_N\)，物理 \(V_w(D_N)\) 确实下降到 \(V_w(D)\)，再取期望和上式的 scalar liminf。没有对条件增量断言 N 单调性、无限条件法或交换期望与 liminf。

## 5. 两个校准与仍未支付的估计

原始“把指定边强制打开”的期望增量不大于相应全开条件增量。一个真实有限最近邻矩形环给两者严格差异；这一计算不证明无限全立方图中特定 LP selector 的 raw 增量与真实 response 之间有统一比较。

另取两源点 \(-e_1,e_1\)，删掉它们的全部最近邻。二者在删图中孤立，两个条件增量和 outside response 均为零，但真实同源损失至少 \(2t^2>0\)。这是实际有限顶点障碍，说明一般确定障碍需要有限腔费用；不是高斯宏观或普通小强度平均的反例。

对每个确定非零非负可求和 \(w_R\)、\(u_R\to0\)，先在固定实数 R 下完成截断极限后，
\[
\mathfrak W_{w_R}(u_R)\to0
\ \Longrightarrow\ 1-A_{w_R}(u_R)\to0
\ \Longrightarrow\ \mathcal I_{w_R}(u_R)/V_{w_R}\to0 .
\]
真实损失具有正 liminf 必须要求条件预算有正 liminf；反向充分性没有成立。P 的位置局部不使完整 FK 簇源质量或其条件影响局部化。尚无条件预算的宏观估计，也不能把已知 raw 最小匹配退零改写成真实 response 的上界。

## 6. 精确冻结、来源与接收

形成贡献者是 **/root** 和 **/root/native_response_continuation**。唯一完整非贡献者审稿人为 **/root/batch24_integration**，其历史 RWM32、UMT34 形成角色及 UG41 来源审计另行披露；独审后整理本批三份文档增加零票。

受审初冻为 **42,811 B / 455 LF**，blob **e0ec8d3fa53dc8a41b3757a34232bf7fb0065af9**，SHA256 **7f7c63d844d984bf1a1dc62be32c002653b44d372bf3b6c5de77daa70ba85e29**。唯一[完整审票](../msg/batch37-conditional-wiring-cavity-review.md)为 **32,619 B / 193 LF**，blob **a34079faf91d09485a7125d7488219c2c2034369**，SHA256 **65fd0b6491df78c9d774e5494a06c69ff3c6d723ba3cb198357af36013f1d887**，覆盖全部 CWC1–35、未编号证明和来源边界，scoped PASS、零数学 R1。

审稿人已实际全文读回193 LF审票及436 LF交接。root 另于 **22:10:42 UTC** 实际完整接收审票1–100／101–193和全部436 LF交接；写作作者于 **22:12:02 UTC** 实际接收同一审票及交接，首次截断的交接221–436已完整补读。两人均接受全部范围，增加零票。作者148-LF接收记录后来仅把一句“Gaussian normalization”澄清为“variance normalization V_w”，未改变接收时间、范围、数学稿或审票，也不是数学 R1；精确逆向词组差异保留在来源账。各历史记录的 pending 字段按创建时刻保留，由后续真实记录说明当前状态。

root 只更新主稿 **LF3／LF445** 两个状态段。当前 canonical 为 **43,498 B / 455 LF**，blob **771c76d6a98d8cf99730c0db1e72f7b01924a608**，SHA256 **0105854b440f03df34c63305c292349c47b19a1900a4cf6c1ea086ae431d088d**；逆替精确恢复完整受审初冻，数学修改为零。root 于22:14:38 UTC实际全文读回状态差异及新增导航块，最后两处导航表述澄清于22:15:13 UTC读回。文档整合者随后实际完整读取49-LF主稿差异、79-LF导航差异、148-LF最终作者回执及61-LF词组差异，并读取主稿两处最终状态；没有修改这些文件。

直接数学来源为 peer GR42、LP43、QF45 的实际密度、局部修复与 rank，以及本 unit ORM27、NCO22 和 LOR31 的明确接口；[主稿来源表](../work/conditional-wiring-cavity-bound.md#10-exact-sources-actual-reading-and-formation-boundary)和审票给出全部 immutable 链接。审稿人本次新读仓库正文 **1,273 LF**：GR319、LP361、QF162、ORM255、NCO148、LOR28；三个 peer 源的 immutable blob 已重新通过 GitHub plugin 核对。作者和 root 的独立实际读深保留在[来源账](../input/batch37-source.json)，不因接收审票而继承。SS08 仅采用完整末定理及其 concluding proof 的既有结论，未重新审完整 renormalization；S07 的有限避集法唯一性和 ADS 的原模型零磁化分别按实际读取范围记录。

所有原始记录、可逆状态差异和[采用范围](../msg/review-batch37-scope.md)已在本批文档中保存；原始完整 source record 只保存一次，其内部两份源读取记录仍分别归属。没有用数值、测试或提交状态代替证明。普通 \(u_R=\alpha/R\) 下的宏观正 retained response、native-capacity 幅度、Binder 非高斯缺口、全实 mesh 场和 Schwartz 混合矩极限、完整 OS/clustering 及 Möbius/SCT 仍未解决。

上一批[第36批实际回执](publication-batch-36.json)为 **639 B / 17 LF**，已由本批文档整合者实际全文读取：commit **e6df1162fac28bab371d3dfc387e75e3aa46b622**，21:56:18 UTC 提交，21:56:55 UTC 精确 main 回读，owned tree **cbc28e053745fd07c3cb9cb9eb0cbdb53cde84d7**、456 blobs。它不是第37批提交，也不是本批数学前提。root 已完成最终文档接收；本批提交和远端回读只能在实际完成后另记。原题 **OPEN**。
