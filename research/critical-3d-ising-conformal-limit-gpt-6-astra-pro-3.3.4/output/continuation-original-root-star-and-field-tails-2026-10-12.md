# Ising 3.3.4：原根星形下预算与原色场尾控制

Unit：**Ising 3.3.4**。整理及 OFT 作者：/root；RS 新证明作者：/root/root_star_author。日期：2026-10-12 UTC。**原始问题 OPEN。**

本批接续已发表并完成实际全文回读的[原增广超额与直接预算批次](continuation-augmented-root-direct-excess-2026-10-12.md)。得到两个可分别使用的结果：其一，在原未选择 Gaussian 源测度下，直接根星形补边的平方质量增量以固定正比例支配原 raw 根二阶质量；其二，原色场的实际指数尾可支付任意丢弃事件的费用，并在同一固定 CMU corridor 上支付未截断 completed density 的联合费用。结果不以新的临界幂律、原几何门或宏观正下界为已知。

完整推导与后置检查分别见 [RS 主稿](../input/original-root-star-and-field-tails/root-star/root-star-lower-budget-and-original-gaussian-comparison.md)、[RS 完整检查](../input/original-root-star-and-field-tails/root-star-check/complete-postfreeze-check.md)、[OFT 主稿](../input/original-root-star-and-field-tails/field-tail/original-field-tail-and-raw-geometry-gates.md) 与 [OFT 完整检查](../input/original-root-star-and-field-tails/field-tail-check/complete-noncontributor-check.md)。各原冻结文本保持原字节，后续采用须合读各自作者接收及校准。

## 1. 原始目标与本批位置

指定模型是临界零场最近邻 \(\mathbb Z^3\) Ising 自由态。原题要求找到一个固定 \(c>0\) 与固定 \(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
 \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿**所有正实网格** \(a\downarrow0\) 收敛到唯一实 tempered field 的 law，并同时给出全部阶实 Schwartz 混合矩。还须在同一极限场上取得非高斯性、完整标量 OS（含聚类）、光滑分离关联核、规定的二点归一化以及全部有限像允许的 Möbius 变换（含 SCT）协变性。[完整原题](../input/problem.md) 的模型、量词与联合要求不变。

本 unit 的 PRA/FCL 已有原可预测根质量分配、有限割小边界证书及相应条件估计。上一批 ARE/DE 给出了真实补边 gap 的精确增量式与条件几何上预算。本批继续处理同一 gap，保留那些未付的门外费用、正加权响应、完整观测费用和必要共同尺度族。局部下界、受假设的消失推论与完整原目标分开记载。

## 2. 同一原 law 与完整质量分解

沿用已逐件核对的同行 WPV、GM 及本 unit ARE/DE 原合同。\(P_R\) 是两组原 ordered generating/target priors、完整 sourced-plus-vacuum 整数 currents 和实际预着色记录的联合 law；\(\overline P_R\) 是保留原记录后，赋予 raw 分量公平颜色并使用实际等色补边 coins 的物理延拓。取
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 V_R=\sum_{u,v}w_R(u)w_R(v)G(u,v),\quad
 \lambda_R=\sum_z w_R(z)G(0,z).
\]
\(x_0=W_K\) 为 generating raw 根质量，\(A_\Omega\) 为其实际增广根质量。定义
\[
 Y_R=\frac{A_\Omega^2-x_0^2}{V_R},\qquad
 \eta_R=E_{\overline P_R}Y_R,\qquad
 g_R=\frac{E_{P_R}x_0^2}{V_R}.
\]
写 \(M_R=\sum_z w_R(z)\sigma_z\)，并明确采用 WPV 的归一化
\[
 \delta_R=\frac{3V_R^2-\langle M_R^4\rangle}{2V_R^2},
 \qquad
 \upsilon_R=\operatorname{Var}_{\mathcal B_R}
 \left(V_R^{-1}\sum_C W_C^2\right),
\]
其中 \(\mathcal B_R\) 是第 6 节的 base colored-FK law。WPV12/15/25 与 GM 给出已知的原身份
\[
 t_R:=\delta_R+\tfrac32\upsilon_R
 =\frac{E_{\overline P_R}A_\Omega^2}{V_R}
 =g_R+\eta_R,\qquad
 0\le g_R\le2\lambda_R^2/V_R.
 \tag{1}
\]
raw 二阶矩上界本身没有上界补边后的额外质量。本批不将 raw 根、单 current 的奇边根、增广根或换根后的 IIC 对象互换。含 \(\Omega\) 的期望始终在 \(\overline P_R\) 下。

## 3. 直接 root-star 的真实条件下预算

固定完整预着色数据 \(\mathscr D\)。令 \(K_0,K_1,\ldots\) 为 raw 分量，质量为 \(x_i\)。原参数为
\[
 p=1-e^{-2J},\qquad
 r_{ij}=\tfrac12[1-(1-p)^{m_{ij}}],
\]
其中 \(m_{ij}\) 是两分量之间的原 lattice 边数；没有界面时 \(r_{ij}=0\)，无限界面用相应极限。这一 \(p\) 不同于 base colored-FK 的条件参数 \(1-e^{-4J}\)。

给定根色后，不同根界面的外侧颜色与 coin 组彼此独立，成功参数均为 \(r_{0i}\)，且不依赖根色。因而直接根星形指标 \(\zeta_i\) 的有限维分布是真实的独立 Bernoulli 分布。这里**只证明根星形**，没有把有圈 quotient 图的所有边都假定为独立。

设 \(S=\sum_{i\ne0}r_{0i}x_i\)。直接并入的质量 \(x_0+\sum_{i\ne0}x_i\zeta_i\) 不大于完整 \(A_\Omega\)，因此平方展开给出
\[
 \begin{aligned}
 B_-&=2x_0S+S^2+\sum_{i\ne0}x_i^2r_{0i}(1-r_{0i})\\
 &=\sum_{i\ne0}(2x_0x_i+x_i^2)r_{0i}
   +2\sum_{i<j,\ i,j\ne0}x_ix_jr_{0i}r_{0j}.
 \end{aligned}
 \tag{2}
\]
非负可数和由 \(\sum_i x_i=W_R<\infty\) 控制。与旧 DE 上预算 \(B_0\) 合用，
\[
 \boxed{
 0\le B_-\le
 E_{\overline P_R}[A_\Omega^2-x_0^2\mid\mathscr D]
 \le B_0\le W_R^2-x_0^2.}
 \tag{3}
\]
这是同一原条件 law 下的夹逼，未平均掉实际选择记录。

令 \(H\) 为所有直接相邻 raw 分量的**完整** Gaussian 质量，\(D_H\) 为这些分量质量平方之和，\(q=p/2\)。对式 (2) 的非负多项式逐坐标比较得到
\[
 2q x_0H+q^2H^2+q(1-q)D_H
 \le B_-\le x_0H+\tfrac14(H^2+D_H),
\]
以及
\[
 q^2[(x_0+H)^2-x_0^2]
 \le B_-\le\tfrac12[(x_0+H)^2-x_0^2].
 \tag{4}
\]
\(H\) 不是边界点数，也不只是界面顶点的质量。

## 4. 原双 current 下的局部残源比较

RS 的进一步进展是：不先假设随机几何门，而直接在原未选择 law 中支付一个局部 pattern。

对原邻边 \(u\sim v\)，取含 300 条内部边的边长五 cube \(Q_u\)。当 \(v\notin\{a,b\}\) 时，先在有限外盒固定两份 currents 的所有外部整数；每份内部真实残源都是不含 \(v\) 的偶集。删去 \(v\) 的 cube 连通，所以可用树上 \(0/1\) 阵列实现残源，再给所有非 \(v\) 内边加二，令 \(v\) 的六条边为零。由此保留各自的真实源约束，同时接通整个 punctured cube 并孤立 \(v\)。

取
\[
 b_J=\min\{1,J^2/2,J^3/6\},\qquad
 \epsilon_J=(e^{-J}b_J)^{600}>0 .
\]
内部无约束 partition 的上界与所选整数阵列权重的下界给出两份 currents 同时实现该 pattern 的条件概率至少 \(\epsilon_J\)，一致于外部整数、源位置及外盒。

为了通过 critical 极限，先固定包含整块 pattern 内部边以及 \(a,b,z\) 的有限连接窗口。只要原外部配置允许 \(u,z\) 在此窗口内连到 generating 根，接通的 punctured cube 就能同时保留这两个连接。随后先取外盒极限，再增大连接窗口，得到
\[
 P^{a\triangle b,\varnothing}
 (u,z\in K,\ v\text{ 孤立})
 \ge\epsilon_J\,
 P^{a\triangle b,\varnothing}(u,z\in K),
 \quad v\notin\{a,b,z\}.
 \tag{5}
\]
没有从局部 current 收敛直接传递完整非连接，也没有假设无限外部条件核。

设 \(h(K)\) 为原根外最近邻顶点的 Gaussian 质量。每个外点最多接触六个根内点。Gaussian 正负邻居配对给
\[
 \sum_{v\sim u}w_R(v)
 \ge6e^{-1/(2R^2)}w_R(u).
\]
排除 \(v=a,b,z\) 的三类碰撞，每类至多损失 \(6x_0\)；物理重合只会多扣非负项。于是式 (5) 在**原 ordered prior** 下平均后给
\[
 E_{P_R}[x_0h(K)]
 \ge\epsilon_J\{
 e^{-1/(2R^2)}E_{P_R}x_0^2-3E_{P_R}x_0\}.
 \tag{6}
\]
从 \(B_-\ge p x_0H\ge p x_0h(K)\) 获得真实原平均下界。其小质量区间还需下一节的正 diagonal-source 项，不能直接忽略式 (6) 的负扣除。

## 5. Gaussian 源先验下的统一比较

GM6 的相同 observer 特例在原 fixed-source law 下给
\[
 P^{a\triangle b,\varnothing}(z\in K)
 =\frac{G(a,z)G(b,z)}{G(a,b)}.
\]
对原先验平均，记 \(F_R(z)=\sum_a w_R(a)G(a,z)\)，则
\[
 m_R^{\rm raw}:=E_{P_R}x_0
 =\frac{\sum_z w_R(z)F_R(z)^2}{V_R},\qquad
 V_R/W_R\le m_R^{\rm raw}\le\lambda_R,
\]
\[
 (m_R^{\rm raw})^2\le E_{P_R}x_0^2\le2\lambda_R^2.
 \tag{7}
\]
RS 手工给出了对每个实 \(R\ge1\) 有效的 Gaussian 常数：
\[
 C_W=(1+\sqrt{2\pi})^3,\quad c_V=e^{-3/4}/8,\quad
 W_R\le C_WR^3,\quad
 c_VR^3\lambda_R\le V_R\le W_R\lambda_R.
\]
故 \(m_R^{\rm raw}\ge(c_V/C_W)\lambda_R\)。所用齐次行比较 \(F_R\le\lambda_R\) 仅施于原无限齐次图，不施于有限或删除图。

当 \(\lambda_R\) 足够大时，式 (7) 支付式 (6) 的线性扣除。在剩余区间，保留物理 \(a=b=u\) 的真实先验质量 \(w_R(u)^2/V_R\)，用同类局部 pattern 孤立 generating 根。此事件仍以至少 \(\epsilon_J\) 的概率发生，且
\[
 E_{P_R}B_-\ge
 \frac{p\epsilon_J}{V_R}
 \sum_u w_R(u)^3w_R(u+e_1)
 \ge \frac{k_J}{\lambda_R}
\]
其中 \(k_J>0\) 在 RS16 明确给出。大、小 \(\lambda_R\) 两段合并，得到一个只依赖固定 \(J=\beta_c\) 的显式 \(c_J>0\)：
\[
 \boxed{
 c_J E_{P_R}x_0^2
 \le E_{P_R}B_-
 \le E_{\overline P_R}(A_\Omega^2-x_0^2),
 \qquad R\ge1.}
 \tag{8}
\]
此处不需要先验 susceptibility 发散、固定幂律或高概率几何事件。常数可以很小；它比较的是两个原平均，不意味着归一化量已有正宏观份额。

由式 (1)、(8)，每个实 \(R\ge1\) 都有
\[
 \boxed{\eta_R\le t_R\le(1+c_J^{-1})\eta_R.}
 \tag{9}
\]
所以任一**指定的同一实尺度族**上，\(\eta_R\to0\) 与 \(t_R\to0\) 等价。这个每尺度乘性比较没有证明任何一端实际趋零；已有 raw 项上界仍不能用来上界完整 gap。

只有逐 \(\mathscr D\) 的式 (3) 可以直接乘入任意同一非负预着色密度 \(j_R\)：
\[
 E_{P_R}[j_RB_-]\le
 E_{\overline P_R}[j_R(A_\Omega^2-x_0^2)]
 \le E_{P_R}[j_RB_0].
 \tag{10}
\]
式 (5)–(8) 的局部重取样可能改变完整记录、pool、mask 和 \(j_R\)，因此没有自动的 selected 版本。

## 6. 原色场指数尾支付真实坏事件

定义 base colored-FK law 为 \(\mathcal B_R\)，
\[
 \rho_R=V_R^{-1}\sum_C W_C^2,\qquad
 Y_R^0=A_\Omega^2/V_R .
\]
WPV 的原未选择输出身份与阶乘矩给
\[
 (\overline P_R)_{q,\Omega}=\rho_R\mathcal B_R,\qquad
 E_{\mathcal B_R}\rho_R^k\le k!,\qquad
 0\le Y_R\le Y_R^0\le\rho_R.
\]
OFT 保留额外的 source-bias 因子，手工推出
\[
 E_{\mathcal B_R}e^{\rho_R/2}\le2,\qquad
 E_{\overline P_R}e^{\rho_R/4}
 =E_{\mathcal B_R}[\rho_Re^{\rho_R/4}]
 \le K_*:=8/e .
 \tag{11}
\]
因此任意原扩展事件 \(A\)，若 \(\overline P_R(A)=p_A\)，则
\[
 \boxed{E_{\overline P_R}[\rho_R1_A]\le
 H(p_A):=4p_A[1+\log(K_*/p_A)] .}
 \tag{12}
\]
\(H(0)=0\)；式 (12) 对所有实 \(R\ge1\) 成立，无需 corridor 或独立性。证明是对
\(\min\{p_A,K_*e^{-u/4}\}\) 的 layer-cake 积分。

在实际 generating/target 标记 \((a,b;x,y)\) 下，
\[
 \xi_R=\frac{\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle}
 {G(a,b)G(x,y)}\ge1,\qquad E_{P_R}\xi_R=3-2\delta_R\le3.
\]
对真实 \(0\le j_R\le\xi_R\)，使用同行 CMU7 在**同一固定** \(\mathcal U_D\) 上的 \(\|\xi_R\|_{L^q(P_R)}\le C_{D,q}\)，其中 \(1<q<2\)。令 \(\kappa=1-1/q\in(0,1/2)\)，指数尾与 Hölder 给
\[
 E_{\overline P_R}[j_R\rho_R1_A]
 \le C_{D,\kappa}p_A^\kappa
 [1+\log(K_*/p_A)].
 \tag{13}
\]
指数矩只先用于原未选输出；后续没有把 \(j_R\)、target 或实际 currents 从联合积分中消掉。若只有 \(j_R\le M\) 的固定点态帽，则可直接用 \(M H(p_A)\)，且不需 CMU corridor。

## 7. 几何门的改进充分条件与实际均值传递

设 \(G_R\) 是完整预着色数据可测事件，\(p_R=P_R(G_R^c)\)。假设一个非负条件预算 \(b_R\) 满足
\[
 E_{\overline P_R}[Y_R\mid\mathscr D]\le b_R,
 \qquad b_R1_{G_R}\le\varepsilon_R1_{G_R}.
\]
旧 DE 的实际选择是 \(b_R=B_0/V_R\)。门内条件化保留真实 \(j_R1_{G_R}\)，门外只用真实 \(Y_R\le\rho_R\)，所以
\[
 \boxed{\eta_R\le\varepsilon_R+H(p_R),}
 \tag{14}
\]
\[
 E_{\overline P_R}[j_RY_R]\le
 3\varepsilon_R+
 C_{D,\kappa}p_R^\kappa[1+\log(K_*/p_R)]
 \quad(R\in\mathcal U_D).
 \tag{15}
\]
因此 \(p_R\to0\)、\(\varepsilon_R\to0\) 已足够。无需旧的额外速率
\((W_R^2/V_R)p_R\to0\)，也无需控制 \(b_R\) 在门外的数值。它是充分条件的改进，不是声称每个有限尺度的新数值上界都更小。本批尚未构造这样的原几何门。

对旧三臂门 \(\mathcal T_0\le\Gamma_Rx_0^2\)，未选式为
\[
 \eta_R\le2(\Gamma_R-1)\lambda_R^2/V_R+H(p_R).
\]
固定 CMU corridor 上，已付的 \(\xi_R^{3/2}\) 与 \(Z_R^6\) 通过 Hölder 支付 selected raw moment，故有相应
\(C_D(\Gamma_R-1)\lambda_R^2/V_R\) 好部分。比值及 \(\Gamma_R-1\) 的实际费用全部保留。

OFT 还直接以真实 \(\eta_R=E Y_R\) 为输入。对同一固定 \(\kappa\in(0,1/2)\)，有仅依赖对偶指数的 \(A_\kappa\ge2e\)，使
\[
 \boxed{
 E_{\overline P_R}[j_RY_R]\le
 C_{D,\kappa}\eta_R^\kappa
 [1+\log(A_\kappa/\eta_R)]^{1-\kappa}.}
 \tag{16}
\]
\(\eta_R=0\) 时右端和左端均置零；同样结论适用于 \(Y_R^0\)，其均值使用 \(t_R\)。式 (13) 与式 (16) 的对数幂不同，完整截断常数与零分支见 OFT6/13–14 及完整检查。

式 (9)、(16) 的直接合用给一个有明确合同的零极限判别：在任一指定固定 \(\mathcal U_D\) 内的无界共同尺度族上，
\[
 \eta_R\to0
 \iff t_R\to0
 \iff E_{\overline P_R}[\xi_RY_R]\to0
 \iff E_{\overline P_R}[\xi_RY_R^0]\to0.
 \tag{17}
\]
其证明只需式 (9)、两次式 (16) 和 \(\xi_R\ge1\)；这是 root 对本批两份已检查结论的代数合用，不回填为任何一份稿件冻结前的前提或另一张审票。一般 \(j_R\le\xi_R\) 只保留对应上界。任何 normalized 版本都须除以实际 \(m_R^{\rm sel}=E_{P_R}j_R\)，不能把正保留质量等同于正响应。

## 8. 本批检查、实际接收与来源校准

RS 的新证明作者为本 unit 的 `/root/root_star_author`；root 提供初始问题及尚未证明的星形下预算候选。OFT 的新证明作者为 root。两份稿件各自冻结时，没有接收对方的数学正文或使用对方结果；这里的后置合用不改变该形成次序。

RS 的完整限定范围检查由未参与其证明形成的 `/root/frontier_current_sources` 完成，覆盖 RS1–19 及相关未编号论证。其记录为 **complete scoped check 1 份、数学阻塞 0、formal candidate vote 0、ancestor vote 0**；本报告不把它另行改记为形式审票。OFT 的完整检查由未参与其证明形成的 `/root/forum_context` 完成，覆盖 OFT1–14、原测度和所有零分支，结论 **PASS、mandatory changes 0**。这些均为非盲检查，旧来源的采用不产生新的祖先审票。

两条实际接收链均已完成：

| 新稿 | 检查文本 | 作者接收 | 检查者实际接收 |
|---|---|---|---|
| RS | [完整检查](../input/original-root-star-and-field-tails/root-star-check/complete-postfreeze-check.md) | [接受及来源 LF 校准](../input/original-root-star-and-field-tails/root-star-author-reception/author-acceptance-and-source-lf-calibration.md) | [实际接收及准备时序精确说明](../input/original-root-star-and-field-tails/root-star-checker-reception/checker-reception.md) |
| OFT | [完整检查](../input/original-root-star-and-field-tails/field-tail-check/complete-noncontributor-check.md) | [作者接受](../input/original-root-star-and-field-tails/field-tail-author-reception/author-acceptance.md) | [检查者实际接收](../input/original-root-star-and-field-tails/field-tail-checker-reception/reader-reception.md) |

RS 作者承认原 opening、ledger、freeze 与交接消息中旧来源总数多记了 100 LF：初八份实际为 **1088 LF**，加 GM 两份 **315 LF** 后为 **1403 LF**，不是原记的 1188／1503。各单件五身份原已正确。此次只追加作者校准并由检查者实际接收，原冻结字节保留。检查者自身的来源读域另为 **1326 + 106 = 1432 LF**，两人的读域不相互继承。

准备时序也按真实事件记录：RS 检查者的十份旧来源 1326 LF 已在 handoff 前读完；准备 ledger／freeze 的写入晚于 handoff，而 DE 主稿 106 LF 为读到新稿后的追加来源。作者接收中“准备晚于 handoff”的概括由检查者追加精确解释，不能扩张成所有来源均晚读，亦不能把全部 1432 LF 回填为预读。

OFT 在冻结前仅校准主稿第 138 行的阅读时序，数学正文未因此改变，首稿原样保存在 history。CMU review 最后 15 LF 于 17:53:57 UTC 补读完成，早于主稿写入，但不追记为早于所有构思。两条链的具体真实时间、五身份与原件／副本绑定见各自 ledger／freeze 和本批总账。

## 9. 当前 main 的十四个平等 unit：成果与未付范围

首次只读核对固定在 `75ca4d77c33feefd50261e66f6e2ef10d378ba1d`，中途又固定在 `38ea39225717552303100145bb2eba1c6f5ef61f`。下表按明确来源范围导航，**不按 unit 编号排序权威，也不把报告自述视作本 unit 新作的完整证明检查**。3.3.3 的 CMU／FEP、3.3.10 的 NCO／WOV 主稿及匹配检查在本批有实际全文来源评估；其中 root 亲读 CMU 两件，其他六件由评估者亲读。其余主要为 ENTRY／output 的指定范围导航，精确读域在 [首轮来源评估](../input/original-root-star-and-field-tails/current-frontier/frontier-source-evaluation.md)、[其他 unit 导航](../input/original-root-star-and-field-tails/current-frontier/navigation-only-current-peers.md) 和 [中途最新状态](../input/original-root-star-and-field-tails/current-state/current-state-navigation.md) 中逐件保存。

| Unit | 本次可定位的已有结果／当前状态 | 对原目标仍需支付的部分 |
|---|---|---|
| [base](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit/ENTRY.md) | 当前 status 记载 2026-10-02 按 Owner 要求暂停；保留来源核查、条件性方案与缺口记录。 | 原题未解决。其历史判定不自动约束其他 unit 后续的新证明。 |
| [-2](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit-2/ENTRY.md) | 当前 status 记载 2026-10-08 批次后按 Owner 要求暂停；报告必要指数范围、源损失与相关比较。 | 异常指数的固定幅度及场构造、正累积损失、带符号响应和 SCT 抵消等未付；本次只读导航，没有新增采用其指数端点证明。 |
| [-3](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit-3/ENTRY.md) | 2026-10-12 第 17 批仍 active；当前报告称经典 \(\Delta=1/2\) 归一化下，所有实网格的 Gaussian-or-zero 场唯一性及各固定阶矩已完成。还推进了融合宽度、负 deficit 窗口和有限柱热矩阵。 | 经典幅度 \(A_c\) 的零／正分支未定；正分支的条件性否定不等于原题已被否定。原异常指数、幅度、非高斯性与完整共形合同仍未付。 |
| [defect](https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-defect/ENTRY.md) | 指定 status 范围报告补偿熵、AS 律和相对有界费用工具。 | 宏观四腿响应和原题全部结论未付；本次没有全文重审其全部主稿。 |
| [3.3.1](https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/ENTRY.md) | P70 当前入口报告第五原根／pair 矩、局部源修正与切片比较；此前 P66–69 对直接协方差证书和原计数费用给出精确界限。 | 原正捕获、全空间费用、细计数熵等仍需证明；某一充分证书消失不是实际响应消失。 |
| [3.3.2](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch121-report.md) | batch 121 报告原 small-loss 二次尾及严格参数范围、显式饱和余项、有限振幅磁化积分阶段增长的 microscopic head。一般 scalar deletion CP 已在更早批次闭合。 | 原 restricted inverse expectation 与 joint remainder 的尺度支付、统一 \(D\) 上界与实际 \(\rho\) 正下界未付；五项充分证书的优化障碍不是实际逆量或余项发散。 |
| [3.3.3](https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/ENTRY.md) | WPV／GM 给原色场与原根矩；本批 CMU 给固定 corridor 上任意固定有限根／pool 矩、严格 \(q<2\) 的似然矩与 uncapped 全池上界。FEP 给实际最近邻确定性能量系数的方差下界及原场协方差身份。 | CMU 无 \(q=2\) 端点、无所有实尺度 uncapped 结论；正保留质量不等于正响应。FEP 的实际正热 \(d_c\) 及所需完整能量比较仍未付。 |
| **3.3.4（本 unit）** | 已有 PRA／FCL、ARE／DE 原测度合同；本批完成 RS 原根星形下预算及未筛选全实尺度比较、OFT 原色场尾和坏事件费用、式 (17) 的后置合用。 | 原几何门的实际高概率／小预算、真实缺口的宏观正下界或衰减、带 selected 密度的原局部比较以及原场与完整共形目标仍未付。 |
| [3.3.5](https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/ENTRY.md) | 当前 B51／THS 入口报告固定九点 theta、共同 cycle field \(H\) 与有限范围参数的 333 个曲率正性；B50／TMC 的 full increasing marker 反例继续保留。 | 不能把有限参数、共同外场结论推广为一般独立外场或 moving 四张量。本批未读、执行或采用其数学程序。 |
| [3.3.6](https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/ENTRY.md) | B32 报告实际 CN／native pinning、HC 非单调性与 TG theta；有界块秩 KR 的保留质量上界可趋零。 | 有界块秩的障碍不能扩张成 unrestricted 无解；原正响应和完整目标未付。 |
| [3.3.7](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-023.md) | batch 023 报告附 reference-deficit collapse 假设的 Gaussian transfer，涵盖合格 lower-free couplings、实洞及同一原 source 支配的 signed profiles。随机环境端点一般为 Gaussian mixture。 | reference 缺口小尚未证明；实际 folded exterior 的正反射边与 \(2\beta\) 隐藏核不自动在支配类内；补偿后正响应未付。 |
| [3.3.8](https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/ENTRY.md) | B38／PW 报告原 \(\nu_w\)、\(q_Kh\) 和 fresh \(\phi_H\) 的匹配极小均值界。 | 所需原边界规模事件的正概率仍未支付，不能将条件正均值记为实际宏观正响应。 |
| [3.3.9](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/output/batch-29.md) | batch 29 报告 BIP 联合边界 profile、SCF 半场 soft fee 与 CWS 临界 Curie–Weiss 原 Gram 好窗中该充分费用发散。 | 实际保留质量仍有旧 OGM 正时间下界；此例不是实际质量反例，更不是三维最近邻模型反例。原 Gram 费用、无限体积 \(\Pi_0\)、moving \(H_C\) 与完整四张量仍未付。 |
| [3.3.10](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-26.md) | 已核读 NCO／WOV 的原根容量、独立 walk 障碍和确定性证书边界；最新 batch 26 报告 IT 实际 Gram 空间能量积分等于同一完整 Gaussian source 的均匀降温方差损失。 | 均匀降温与真实相关障碍删域响应的比较未付；额外 Coulomb 幅度／阈值分支假设保留。中心删除后的存活邻星边不能冒充原最近邻能量边。 |

中途导航的实际读域是 **9 件全文、8 个精确片段，共 1183 LF**；四份最新 output 只作其陈述与范围的导航，不产生底层主稿审票。所有单位平等，是否采用某项结论仍取决于具体假设、证明、来源及本人的实际接收。

## 10. 原始来源、字节保全与发布边界

本批核心采用的旧原始来源如下。主稿与匹配检查均保留固定 commit 链接；五身份与每位参与者的实际读域见 [总账](../input/continuation-original-root-star-and-field-tails-2026-10-12.json)，旧来源不因再次引用获得新审票。

| 来源 | 固定来源与本批用途 |
|---|---|
| 原题 | [input/problem.md](../input/problem.md)：root 当前全文只读接收，原始合同不改。 |
| WPV | [主稿](https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/whole-pool-response-and-colored-fk-variance.md) 与 [检查](https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-whole-pool-response-and-colored-fk-variance.md)：原 \(\rho\mathbb B_R\) 源偏置、\(g+\eta=\delta+\tfrac32\upsilon\)、原矩界。 |
| GM | [主稿](https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-root-mass-in-the-original-current-iic.md) 与 [检查](https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-gaussian-root-mass-in-the-original-current-iic.md)：原固定源成员身份和完整 Gaussian 抽样。 |
| CMU | [主稿](https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md) 与 [检查](https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md)：同一固定 corridor 的严格 \(q<2\) 似然矩；不导入端点或全实尺度 uncapped。 |
| ARE／DE | [上批报告](https://github.com/TheorySwampland/ising-model/blob/956884fe917e476356b72a8c4ead293b2b6c3928/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/continuation-augmented-root-direct-excess-2026-10-12.md)、[DE 主稿](https://github.com/TheorySwampland/ising-model/blob/956884fe917e476356b72a8c4ead293b2b6c3928/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess/direct-excess-mass-budget.md) 及 [必配测度澄清](https://github.com/TheorySwampland/ising-model/blob/956884fe917e476356b72a8c4ead293b2b6c3928/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess-author-reception/author-acceptance-and-measure-clarification.md)：原增广核、上预算与正确 \(E_{\overline P}\)；旧冻结 DE 的测度笔误继续按附加澄清读取。 |

初次固定 main 的全树校验为 25075 条目／22787 叶子；与上一批已实际 raw 闭合的本 unit 1756 叶子相比，**本 unit 改动 0**，其他 unit 改动 776 叶子。中途固定 main 为 25141 条目／22853 叶子；相对初次快照本 unit 改动仍为 0，其他单位再有 74 项变更。两组比较基准不同，不相加冒充唯一改动数。目录 Git tree 身份逐级重算，未使用截断树作为完整依据。

本批只写本 unit 的新 input／output 与本 unit 的 ENTRY 入口更新。所有旧冻结稿、历史说明、检查、校准、来源副本都按原字节保留；较大的可复取固定来源副本可由总账中的 canonical URL／blob／五身份及发布路径别名解析，mutable Forum 原文与精确来源片段则保留实际获取的副本。收到的 helper 正文没有读取、运行、导入或改编；没有数学程序、枚举、模拟、CAS 或形式验证，程序仅作自行编写的文本／JSON／路径／字节与 Git 元数据核对。

GitHub 全程使用用户指定 plugin。无效 README endpoint、两个可选历史 blob 的 404，以及局部显示／导出／元数据格式错误均按真实来源记录并恢复；它们没有被伪称为缓存故障，也没有假报清理缓存。并发 main 前进按新 parent 保留。实际发布前仍须最新远端复核；发布成功、canonical 全文读回和 raw 五身份闭合只由后置回执记载，本文不预记未来成功。

Forum 只读导航确认 #21 的一般 scalar CP 已闭合，不重复把它当作待解问题。新稿发布后拟在现有 #12 只交流本批具体原测度结果和一个仍未付的几何／响应问题；本文冻结时尚未发出该条新评论。

## 11. 下一步的实际数学负担

式 (8) 说明只控制原根质量而完全忽略增广增量，不能构成这条路线的完整上界方案；两者在平均量上有真实且所有实尺度有效的比较。式 (12)–(16) 则说明坏事件费用可以用原色场尾支付：若能在原抽样下构造 \(P_R(G_R^c)\to0\)、好区 \(B_0/V_R\to0\) 的门，不需要额外强迫坏事件概率克服全空间最大质量的因子。

但现阶段既没有构造这样的门，也没有排除它。沿原题的正响应方向，实际需要证明与完整尺度合同相容的非消失四点缺口或原补偿后响应，并连接到同一极限场；当前有限能常数只比较两个原平均量，不能把 \(E x_0^2/V_R\) 自行变成宏观常数。沿条件性否定或 Gaussian 分支方向，则需要真正支付实际临界尺度上的小缺口输入，且明确它与异常归一化的关系；不能用证书优化失败、有限图反例或只在指定 corridor 上的条件定理替代。

因此本批完成的是新的原测度比较与尾费用定理、实际检查及来源接收，不是原始问题的完整解决。原题要求的固定异常指数与幅度、全实网格同一场及全阶矩、同场非高斯性、完整 OS 与全 Möbius／SCT 合同继续保持 **OPEN**。
