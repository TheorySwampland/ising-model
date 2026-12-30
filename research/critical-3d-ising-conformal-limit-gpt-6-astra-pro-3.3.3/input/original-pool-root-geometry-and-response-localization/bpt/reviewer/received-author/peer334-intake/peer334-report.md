# 原增广超额质量：精确分解、三臂校准与直接预算

Unit：**Ising 3.3.4**。整理及直接预算作者：/root。日期：2026-10-12 UTC。原题 **OPEN**。

本批接续已实际发布并完成全量回读的 [PRA/FCL 批次](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/continuation-predictable-root-and-finite-cut-localization-2026-10-12.md)。新增的是原补边过程的超额质量恒等式、原 raw 三臂预算的适用范围校准，以及按不同端点构造的更紧直接预算。两份探索均已接受范围有限的后置纸笔检查；**新增正式候选票、祖先票均为 0**。它们没有支付原临界尺度估计，也没有把假设性门条件记作已证。

当前采用时须合读两处后置说明：[ARE 作者校准](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/are-author-reception/author-acceptance-of-postfreeze-tripod-calibration.md) 与 [直接预算作者测度澄清](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess-author-reception/author-acceptance-and-measure-clarification.md)。原冻结稿均保留原字节，历史 pending 字样由实际后续接收记录续接。

## 1. 原始目标与本批位置

原问题要求原临界零场最近邻 \(\mathbb Z^3\) Ising 自由态存在固定 \(c>0\) 和 \(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿**所有正实网格** \(a\downarrow0\) 得到唯一实 \(\mathcal S'\) 场律及全部阶实 Schwartz 混合矩。还须在同一个极限场上证明非高斯性、完整标量 OS（含聚类）、光滑分离核、规定二点归一化与有限像允许范围内的 Möbius／SCT 协变。固定纯幂、全实尺度、同场联合性都不能换成子列、逐尺度重标定或分别成立的对象。

前批已支付的两个有限范围输入保持原结论：PRA 给原可预测根质量分配的 \(O(\log\lambda_B)\) 费用界及指定门内收益；FCL 给有限割证书在小原边界部分的消失估计。PRA 的门外完整费用、FCL 的大原边界加权正贡献及两者与其他原假设族的共同尺度仍未取得。前批另完整摄取 WPV/EIV/GM 后明确：**raw 根二阶矩上界没有控制补边后的额外质量**。本批直接处理这个分离出来的量，未提升前批结论的适用范围。

## 2. 同一原概率法与真正缺口

沿用 WPV 的原 generating／target 两份 ordered priors、完整整数双 current、原 raw component 公平颜色和完整物理补边核。\(P_R\) 表示原 pre-color 法，\(\overline P_R\) 表示保留这些原数据的物理核延拓；两者不能在含增广图 \(\Omega\) 的期望中混写。这里使用的是 WPV 已完成的实际 critical 全源构造，不从局部 current 收敛额外推断完整连接。

取
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\qquad
 W_R=\sum_z w_R(z),\qquad
 V_R=\sum_{u,v}w_R(u)w_R(v)G(u,v),\qquad
 \lambda_{B,R}=\sum_z w_R(z)G(0,z).
\]
完整 raw 根 \(K\) 的质量为 \(W_K\)，原增广根质量为 \(A_\Omega\)。WPV 的未选输出身份及 WPV/GM 的原 raw-root 矩给
\[
 t_R:=\delta_R+\tfrac32\upsilon_R
 =\frac{E_{\overline P_R}A_{\Omega,R}^2}{V_R}
 =\frac{E_{P_R}W_{K,R}^2}{V_R}+A_{{\rm gap},R},
 \qquad
 0\le\frac{E_{P_R}W_{K,R}^2}{V_R}
 \le2\frac{\lambda_{B,R}^2}{V_R},
 \tag{AR1}
\]
其中
\[
 A_{{\rm gap},R}
 :=\frac{E_{\overline P_R}(A_{\Omega,R}^2-W_{K,R}^2)}{V_R}\ge0.
 \tag{AR2}
\]
所以即使某原假设族已经给出 raw 项的小性，仍须另外控制增广 gap；没有从 raw 大小直接跳到 \(t_R\)。

这些是同行 3.3.3 的来源结果，保持其原归属。精确 WPV／EIV／GM ref、主文与匹配完整审稿、root 先前亲自全文读取和 canonical 实取事实已保存在 [前批来源账](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/continuation-predictable-root-and-finite-cut-localization-2026-10-12.json)。EIV 的现有方差下界可随对数尺度消失，不能据其宣称 \(\upsilon_R\) 已有严格正的统一下界。

## 3. 原补边增量的精确恒等式

[ER 主稿](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/are/01-original-edge-revelation-identity.md) 固定一份仅供证明使用的确定补边枚举。查询和原停时均不改变。给定完整 raw 数据、全部原颜色与先前已揭示 coins，在第 \(i\) 步前写当前增广根质量为 \(A_{i-1}\)。

若待揭示边两端同色且恰有一端属于当前根，令 \(D_i\) 为另一端的**整个当前根外组件**，定义
\[
 Q_i=\mathbf1_{\{\text{同色且恰一端在当前根}\}}
      (2A_{i-1}W_{D_i}+W_{D_i}^2).
 \tag{AR3}
\]
先前发生的根外合并已经包含在 \(D_i\) 中，不能只用最初 raw 小块代替。原硬币 \(U_i\) 与该步之前信息独立，故
\[
 A_i^2-A_{i-1}^2=\mathbf1_{\{U_i\le p\}}Q_i,\qquad
 E[A_i^2-A_{i-1}^2\mid\mathcal F_{i-1}]=pQ_i,
 \qquad p=1-e^{-2J}.
\]
由非负增量、\(A_i\uparrow A_\Omega\le W\) 和可数求和，得到
\[
 \boxed{\quad
 A_{\rm gap}=\frac pV\sum_i E_{\overline P}Q_i .
 \quad}
 \tag{AR4}
\]
这是同一原物理核下的精确 gap 账，不是对其原临界期望的估计。若乘实际 pre-color 密度 \(j\)，它仍保留在每个原联合积分里。该辅助揭示索引也不等于真实 observer 的查询时钟。

## 4. 三臂上界及粗费用的后置校准

[TR 主稿](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/are/02-raw-component-tripod-upper-budget.md) 将完整 raw 分量编号为 \(K_0,K_1,\ldots\)，\(K_0\) 为根，\(x_i=W_{K_i}\)。对不同 raw 分量的界面大小 \(m_{ij}\) 设
\[
 r_{ij}=\tfrac12[1-(1-p)^{m_{ij}}],\qquad r_{ii}=0.
\]
固定有限 quotient 树的直接连接概率恰为其边权 \(\prod r_{ij}\)：树顶点同色给 \(2^{-|E|}\)，不同界面使用不相交的原 coins。**这不等于整张含圈 quotient 图是独立 Bernoulli\((r)\)。**

令 \(S_{ij}\) 为有限简单路径权重和，\(S_{ii}=1\) 只对应空路径；级数允许无穷。令 \(H_v=\sum_iS_{vi}x_i\) 和
\[
 \mathcal T_0=\sum_vS_{0v}H_v^2.
\]
三个实际连接端点含一棵有限最小连接树；其唯一中位点和三条互不重叠的臂给树上权重。将这些合法树臂扩大为全部臂三元组的非负和后，
\[
 E_{\overline P}[A_\Omega^2\mid\mathscr D]\le\mathcal T_0,\qquad
 A_{\rm gap}\le\frac{E_P\min\{\mathcal T_0-W_K^2,\ W^2-W_K^2\}}V.
 \tag{AR5}
\]
放大后的每个重叠臂项无需、也不能自动解释为相应事件的真实概率。

[GS 主稿](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/are/03-original-raw-geometry-gate-and-unpaid-cost.md) 提出原 pre-color 门 \(G_R\) 与确定有限 \(\Gamma_R\ge1\)，假如门内 \(\mathcal T_0\le\Gamma_RW_K^2\)，则先有精细原联合期望费用
\[
 \frac{E_P[\mathbf1_{G_R}(\Gamma_R-1)W_K^2]
       +E_P[\mathbf1_{G_R^c}(W_R^2-W_K^2)]}{V_R}.
 \tag{AR6}
\]
再用 raw 二阶矩放大，才得到粗费用
\[
 L_R=2(\Gamma_R-1)\frac{\lambda_{B,R}^2}{V_R}
       +\frac{W_R^2}{V_R}P_R(G_R^c).
 \tag{AR7}
\]
对整个 \(t_R\) 的对应粗上界则是 \(L_R+2\lambda_{B,R}^2/V_R\)。

occupation 在原稿冻结后的 [检查 §4–5](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/are-check/check-original-augmentation-and-raw-tripod-budget.md) 发现：在指定的原无限 critical \(\mathbb Z^3\) 支持上，raw 根有限非空、Gaussian 根质量正且 \(p>0\) 固定。它有一个外邻 raw 分量 \(v\)，\(r_{0v}\ge p/2\)。全空根项与经 \(v\) 的三臂项给
\[
 \mathcal T_0\ge(1+c_p)W_K^2,\qquad c_p=(p/2)^3>0.
 \tag{AR8}
\]
若 \(L_R\to0\)，由 \(V_R\le W_R^2\) 得 \(P_R(G_R^c)\to0\)，最终门有正概率，故 \(\Gamma_R-1\ge c_p\)。于是
\[
 L_R+2\lambda_{B,R}^2/V_R\le(1+c_p^{-1})L_R\longrightarrow0.
\]
反向由非负性成立。**GS2 末行和 GS3 的这两个粗费用具有相同的趋零门槛。** 不能继续把前者解释成严格较弱的零条件；这个结论没有自动覆盖 AR6 的精细联合期望。原作者已实际完整接收并接受这项解释收紧，原不等式及冻结字节未改。

有限两点图、零根外权的原 double-current 支持例还显示未截断三臂和可以含纯根冗余。它是一般有限 \(w\ge0\) 合同的校准，不是严格正 Gaussian 权重的实际 critical 反例。此观察归 occupation，不回填原 ARE 或 root 的形成范围。

## 5. 按不同端点构造的直接超额预算

[DE 主稿](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess/direct-excess-mass-budget.md) 由 root 在读完 ARE 三段后、继续接收其来源账与 freeze 期间开始形成思路，完整接收后写成。occupation 后置消息提供上述冗余动机；其正式检查正文并未在形成开始时预先收到。精确形成时间措辞曾在冻结前澄清，第一稿原字节保存在同包 history 中。

对 \(i\ne0\) 令
\[
 u_i=\min\{1,S_{0i}\}.
\]
对互异 \(0,i,j\)，令 \(\mathfrak T(0,i,j)\) 是连接三端点且所有叶子均为端点的有限树集合，定义
\[
 L_{0ij}=\sum_{T\in\mathfrak T(0,i,j)}\prod_{e\in T}r_e,\qquad
 v_{ij}=\min\{u_i,u_j,L_{0ij}\}.
 \tag{AR9}
\]
单点连接用简单路径并集上界；三点连接用有限最小树并集上界，并同时受两个单点连接概率约束。因此，实际原增广连接指标 \(I_i\) 满足
\[
 E[I_i\mid\mathscr D]\le u_i,\qquad
 E[I_iI_j\mid\mathscr D]\le v_{ij}.
\]
这里分别取有效上界的最小值，没有乘两个相关连接事件的概率。

新的 pre-color 预算是
\[
 \boxed{\quad
 B_0=\sum_{i\ne0}(2x_0x_i+x_i^2)u_i
       +2\sum_{0<i<j}x_ix_jv_{ij}.
 \quad}
 \tag{AR10}
\]
展开 \(A_\Omega=x_0+\sum_{i\ne0}x_iI_i\) 时，对角项保留 \(I_i^2=I_i\)，互异项按无序对乘二。由于 \(0\le u_i,v_{ij}\le1\) 与 \(\sum_ix_i=W<\infty\)，非负求和给
\[
 E_{\overline P}[A_\Omega^2-x_0^2\mid\mathscr D]
 \le B_0\le W^2-x_0^2<\infty,\qquad
 A_{\rm gap}\le\frac{E_PB_0}{V}.
 \tag{AR11}
\]
有限端点集合递增即可通过可数质量极限；没有附加路径级数、簇数或未加权体积的可积性条件。

每棵互异三端点最小树的中位点和三臂，把其权重逐项嵌入旧 \(\tau_{ij}=\sum_vS_{0v}S_{vi}S_{vj}\)。根／非根和非根对角项也有各自的支配项，故
\[
 \boxed{\quad
 B_0\le\min\{\mathcal T_0-x_0^2,\ W^2-x_0^2\}.
 \quad}
 \tag{AR12}
\]
这是弱的逐项改进；有限性本身不是相对旧全局 minimum 的新优势。无穷级数按完全非负展开解释，只减有限 \(x_0^2\)，不作无穷减无穷。

两 raw 分量时，
\[
 B_0=r(2x_0x_1+x_1^2)
    =E_{\overline P}[A_\Omega^2-x_0^2\mid\mathscr D].
\]
若 \(x_1=0\)，新预算与旧全局 minimum 同为零；因此不能拿该零外权例宣称对旧 minimum 的严格改进。它检验的是不同端点预算与真实条件超额的一致性。

## 6. 后置检查发现与实际作者接收

新检查者 /root/check_excess_budget 在 root 冻结前仅准备 ARE/WPV 来源，主稿冻结后才收到 DE 三核。其 [完整短检查](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess-check/postfreeze-paper-check.md) 对 DE1–12 的原合同条件、树上概率、对角展开、无穷求和和旧预算比较未发现阻塞性数学缺口，但实际发现了末段 selected 期望的测度记号问题。

冻结主稿把含 \(\Omega\) 左端写成 \(E_P\)。当前必须按 [作者接收说明](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess-author-reception/author-acceptance-and-measure-clarification.md) 使用
\[
 E_{\overline P}\!\left[j(A_\Omega^2-W_K^2)\right]\le E_P[jB_0],
 \qquad j\ge0\ \text{为同一个原 pre-color 可测密度}.
 \tag{AR13}
\]
\(j\) 在左端自然拉回核延拓空间。无界 \(j\) 可先截断后作非负单调收敛，容许扩展非负期望；没有因此证明其有限性或尺度界。

这项发现归检查者。root 收到其消息后确认，随后实际全文接收最终五件 475 LF，再写作者接收说明及 freeze 共 80 LF。检查者也已实际全文读取这两件并确认没有实质异议；[原样消息捕获](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/root-reception/checker-actual-reception-of-author-clarification.json) 保存发生顺序。原冻结稿未改，澄清不改变 DE1–12 的未选结论，也不支付临界费用。

## 7. 当前可用接口与未支付量

若同一实际 critical Gaussian 原法的事件 \(G_R\) 上有确定有限 \(\varepsilon_R\ge0\) 使
\(B_{0,R}\le\varepsilon_RV_R\)，则
\[
 A_{{\rm gap},R}
 \le\varepsilon_R+\frac{W_R^2}{V_R}P_R(G_R^c),
 \tag{AR14}
\]
以及
\[
 t_R\le2\frac{\lambda_{B,R}^2}{V_R}
          +\varepsilon_R+\frac{W_R^2}{V_R}P_R(G_R^c).
 \tag{AR15}
\]
这是一个充分接口，不是原题的等价重述，也未证明相应门实际存在或任何右侧项趋零。若用于某个原假设族，必须在同一族、同一原法、同一尺度上证明门内与门外估计；不能把未建立的无条件小性当成研究成果。

| 项目 | 本批已到达的范围 | 仍需的实际输入 |
|---|---|---|
| 补边 gap | 原 coins 的精确增量恒等式 AR4 | 原尺度上的增量和期望估计 |
| raw 三臂 | AR5 的条件上界，AR8 的粗费用校准 | 有效的精细原联合期望控制 |
| 直接预算 | AR10–12，有界且逐项不大于旧上界 | \(E_{P_R}B_{0,R}/V_R\) 的所需尺度控制 |
| selected 权重 | AR13 保留同一个 \(j\) | 其联合积分、门外费用与所需正质量 |
| PRA／FCL 接续 | 原已审范围保持 | 门外完整费用、大边界正响应与原尺度族交集 |
| 原完整极限 | 原目标与规范不变 | 固定纯幂、全实网格唯一联合极限及完整非高斯／OS／共形输入 |

具体后续工作应在原 raw 几何与原源分布上估计 AR10 的加权项，或给原可预测增量和可核查的尺度界；另取一个条件期望的名字、仅证明固定尺度有限，均不会减少这里的临界缺口。若改走正响应路线，也必须支付原密度、真实中间法及完整联合质量，而不能拼乘边缘下界。

## 8. 来源、读域和远端接续

各 unit 地位平等，本文按明示假设、实际证明和可核对来源使用结果。ARE 的 ER/TR/GS 归 activation；三臂粗费用校准归 occupation；DE 新预算归 root；DE 测度记号发现归新检查者。没有跨 actor 继承读域，也没有把作者自读计为独立审票。

Root 完整接收 ARE 九件 872 LF、occupation 检查三核 186 LF、ARE 作者后置接收 50 LF、新 DE 检查五件 475 LF；四件编码 connector 回执只核身份，不增加 root 本轮来源语义读域。WPV/EIV/GM 主文及匹配完整审稿复用前批实际亲读、精确固定 ref 实取和原字节绑定。所有数学推导均手工，程序只处理文本／JSON／路径／字节／hash／Git tree 元数据；收到的 helper 正文未读取、执行或导入。

前一批研究提交为 [478bc972](https://github.com/TheorySwampland/ising-model/commit/478bc972663b644c9d35f0eeb1a5d3c4c5b0922d)，81 件全部 whole canonical UTF-8 与实际返回原字节回读已完成；其事实回执 [3bf0f1a3](https://github.com/TheorySwampland/ising-model/commit/3bf0f1a3756c30bd602b300e25baa31db30cb8a7) 也已独立完成回读。只有此后才把本 unit 基线推进到 1720 叶对象。

本批准备时再次只读核对远端 main **00814c60580fdac332a0b2c98de19b45b03b2a58**：自身 1720 叶对象无变化，另有 22 个其他 unit 变更叶对象。Root 随后全文只读两份新 output 报告：[3.3.10 batch 21](https://github.com/TheorySwampland/ising-model/blob/00814c60580fdac332a0b2c98de19b45b03b2a58/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-21.md) 121 LF 和 [3.3.8 batch 33](https://github.com/TheorySwampland/ising-model/blob/00814c60580fdac332a0b2c98de19b45b03b2a58/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-33.md) 338 LF。前者报告实际剪切源传递且仍缺临界半阶收益；后者报告保留双簇源响应证书且仍缺正宏观原平均。这只构成新报告层面的导航，未阅读全文主证明和审稿，均不并入本批前提或新审票。

失败史也保持事实范围：ARE 早期流中断后，实际后续保存的稿件才被接收；frontier 的另一次来源准备服务流失败不被当作已完成阅读或未发布成果，新检查者实际重新做了限定来源准备。详见 [前批闭合与当前只读核对记录](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/history/previous-publication-closure-and-current-intake.json) 与 [本批完整来源账](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/continuation-augmented-root-direct-excess-2026-10-12.json)。

本批将按新鲜 main 和本 unit 原字节守卫提交，只修改自身前缀，保留所有并发的其他 unit 对象。具体研究提交、全量 canonical／原字节回读及其后独立事实回执，另按实际发生结果记录；此稿不预记尚未发生的发布成功。原始联合问题继续 **OPEN**。
