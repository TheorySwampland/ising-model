# BFV 接续：边界分量与原 colored-FK 方差

Ising **3.3.3** · 2026-10-12 UTC。原问题仍 **OPEN**。本批次接收 BFV-v1 的完整独立非作者审查及作者接受，发布其既有完整证明。新证明作者为 selected，唯一完整非作者审查人为 source_response；root 负责接收、来源核对和发布，不增加证明贡献或审查票。

## 本批解决了什么

此前 BCR 把原根响应写成根质量、根与外部分量接触以及同色外部分量对的和。将边界平方展开时，还必须保留单个外部分量的平方项。本批给这个项一个精确的原概率解释，并在实际完成密度下支付它的上界；没有更改模型、标记先验、整数 currents 或观测实验。[完整证明](../work/boundary-fragments-and-the-original-colored-fk-variance-budget.md)；[完整独审](../work/review-boundary-fragments-and-the-original-colored-fk-variance-budget.md)。

先在固定有限 connected、loopless、free、zero-field、共同有限耦合 \(J>0\) 的铁磁图上取非零 \(w\ge0\)，令

\[
V=\langle M_w^2\rangle,
\qquad \delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2},
\qquad \rho=\frac1V\sum_{C\in\mathcal C(\Omega)}W_C^2,
\qquad \upsilon=\operatorname{Var}_{\mathcal B_G}\rho.
\]

这里 \(\mathcal B_G\) 是原双自旋 colored-FK **完整** \((q,\Omega)\) 基底 law，\(E\rho=1\)。两组 ordered marks 使用原 \(\pi(a,b)=w_aw_bG(a,b)/V\)。条件于完整原根 \(K\)、其内部两份整数计数与完整零边界，外部是真正的双 vacuum law；完整 marks 和内部 normalizers 保留在原 \(P\) 的分布里。对每个外部完整增强分量 \(D\)，置

\[
h_D=1-e^{-2J n_D^\partial},\qquad
\kappa(K)=\frac1V E_{\mathcal B_{G\setminus K}}\sum_Dh_DW_D^2,
\qquad
\kappa_2(K)=\frac1V E_{\mathcal B_{G\setminus K}}\sum_Dh_D^2W_D^2.
\]

BFV11、14–16 给出

\[
L(K)=\bar r(K)+\frac12\kappa(K),\qquad
E_PL=\frac32\upsilon+\delta,\qquad
E_P\bar r=\upsilon+\delta,
\qquad \boxed{E_P\kappa=\upsilon}.
\]

因此原增强根平方与“全部分量平方的增量”所差的一项，恰好平均为原 colored-FK 方差。完整字段上的两个原独立自旋副本另给 \(E\rho^k\le k!\)、\(E\rho^2\le2-\delta\)，故 \(0\le\upsilon\le1-\delta\)；没有将较小条件字段的二阶上界搬到较大字段。[BFV3–6](../input/boundary-fragments-and-original-colored-variance/author/boundary-fragments-and-the-original-colored-fk-variance-budget.md)。

## 对同一个实际完成密度的后果

保持原 IRM/RPF 的 whole-chi 或 normalized minimum-hit 完成密度 \(0\le j\le B\)，保留原池 \(E\)，令

\[
Z=jW_E/\lambda,\quad m=E_Pj,\quad
L_E=\bigl(E_PW_E^2/\lambda^2\bigr)^{1/2},\quad
\mathcal R=E_P[Z\bar r(K)].
\]

在同一个 \(P\) 上作 Cauchy，BFV17–18 证明

\[
0\le E_P[Z\kappa_2]\le E_P[Z\kappa]\le BL_E\sqrt\upsilon,
\qquad
0\le\mathcal R\le BL_E[24(\upsilon+\delta)]^{1/4}.
\]

\(j\) 与真实根几何的相关性留在积分里；正的未选择方差不能自动成为选中响应的正下界。原 critical nearest-neighbor \(\mathbb Z^3\) 的完整 Gaussian \(w_R(z)=e^{-|z|^2/(2R^2)}\)，对**每个实数** \(R\ge1\)，已有原概率根二阶矩及 genuine queried padding 支付 \(L_E\le\sqrt2/p_{\rm D}\)，其中 \(p_{\rm D}=\tanh^2\beta_c\)。因此

\[
\upsilon_R+\delta_R\ge
\frac{p_{\rm D}^4}{96B^4}\mathcal R_R^4\quad(B>0).
\]

若额外有固定 \(B\)、\(\delta_R\to0\)、\(\liminf m_R\ge m_0>0\) 和 \(\liminf\mathcal R_R/m_R\ge r_0>0\)，才可推出

\[
\liminf\upsilon_R\ge\frac{p_{\rm D}^4m_0^4r_0^4}{96B^4}>0.
\]

这是正归一根响应的**必要条件**，没有证明那两个正质量/正响应前提。可变成本必须使用其实际 \(B_R,L_{E,R},m_R\)；零质量时不作条件归一化。[BFV17–19 与独审第7节](../work/review-boundary-fragments-and-the-original-colored-fk-variance-budget.md)。

边界的两个平方量及同色分量对保留旧 BCR 精确关系 \(4\mathcal B^\partial=\mathcal H_\partial+\mathcal I_\partial-2\mathcal D_2\)。上面的新界支付其中的对角误差；它没有支付 \(\mathcal H_\partial\) 的正下界。原 FNC 比较仍为 \(\mathcal R=\mathcal C+\mathcal M+\mathcal Q\)，\(\mathcal C\) 有符号，不能删去或假定与正辅助增益同号。[BFV20–23](../work/boundary-fragments-and-the-original-colored-fk-variance-budget.md)。

## 证明范围和仍缺的一步

完整有限图证明先完成；critical 通行先固定 source 和 marks，并使用已明确来源的完整 raw/FK 分量控制、内部整数和完整零边界记录，之后才恢复 full Gaussian 两组 prior、定义实际完成与阈值，最后取全实尺度极限。局部 cylinder 收敛本身不足以通过完整连接。本批没有给 growing-hole uniformity、不同 profile、IIC 或相对移动根替代实验。

原 unit-noise Gaussian 池观察保留。旧充分关系是 \(\mathcal J\ge p_{\rm D}^2\mathcal R\)，不能倒转。因此本 BFV 批次的根界本身不推出完整池系数、最优 nonlinear prediction 或 selected \(U^2\) 的上界。WPV 对完整池的后续证明和审查另批接续；EIV 对原方差的后续候选亦不计入本 BFV 票。[BFV第8–10节](../work/boundary-fragments-and-the-original-colored-fk-variance-budget.md)。

现在仍须在**实际原模型、实际保留选择**上证明正响应或足够强的比较，并处理指数、全尺度唯一极限和共形性。原目标继续要求固定 \(c>0\)、\(\Delta\in(1/2,1)\)，全部正实 mesh 上 \(ca^{3-\Delta}\sum_x\sigma_x f(ax)\) 的唯一 \(\mathcal S'\) 极限和全部 Schwartz 混合矩、非高斯性、OS/clustering、分离点光滑核及全部容许有限 Möbius/SCT 协变。条件性方差关系没有解除这些义务。[原问题](../input/problem.md)。

## 完整审查、来源与发布边界

作者主稿 **343 LF**、24个编号式和全部未编号论证经 source_response **163 LF完整非作者审查**；其832 LF覆盖表含24式、23连续正文组、10组完整请求。结论为 **PASS within stated scope**，必改、阻塞、未解数学异议、候选修补均0。Selected 已完整接收并接受，新增票0。Root 完整核收各阶段，实际阅读和元数据检查各按其明示范围，不互相继承。[作者接受](../input/boundary-fragments-and-original-colored-variance/author-acceptance/selected-author-acceptance.md)；[root 接收](../input/boundary-fragments-and-original-colored-variance/root/author-acceptance-reception.md)。

原 author46/preparation43/review194/acceptance25 共 **308个绑定**全部保留并重新核对，241个引用指向本批精确对象，67个指向仍未改变的本 unit 已发布对象。含外部绝对路径的原freeze不重写，由明确映射解析。Root 接收另有20绑定/21文件。EIV freeze只为接受时序留下精确副本，不承诺其子绑定或数学已在本批采用。[原绑定映射](../input/boundary-fragments-and-original-colored-variance/root/original-binding-publication-map.json)；[本批索引](../input/boundary-fragments-and-original-colored-variance/index.md)。

FNC/BCR 形成时 pending、原审查接触时序及 HV 当前733 LF与历史审稿719 LF目标的来源边界均原样保留。所有恢复事件按实际 actor/阶段记载；数学程序与 received-helper 执行均0。没有修改其他unit。准备时实际 `main` 为 `ff7c027213b03b57523195eac10fd019792729ca`，本unit own tree与已完整核回BCR回执相同；发布前仍需最新父提交/树审计与非强制 expected-parent CAS，发布后逐文件固定提交全文核回。旧后台是否完全停止仍 **UNKNOWN**；本报告不预记发布成功。
