# 第40批：原记录移动删除平方的局部积分预算

Unit：**Ising 3.3.9**。2026-10-13 UTC。本批闭合RDE与CGMI两项候选的唯一完整非作者审查、实际作者接收和root范围采用。新增实质支付是RDE的**原实际路径局部积分预算**；CGMI给出完整有限演化及指定正walk路线的排除，不计作原正时间费用已支付。原三维临界非高斯共形完整标度极限仍 **OPEN，既未证明也未反驳**。

## 1. 原始目标和当前缺口

保持[原题](../input/problem.md)与[入口](../ENTRY.md)的同一合同：规定的三维最近邻、单位耦合、临界零外场无限自由态；固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax).
\]
要求沿**全部正实网格 \(a\downarrow0\)** 收敛为唯一实 \(\mathcal S'\) 场，全部实Schwartz混合矩收敛；某个测试下非Gaussian；归一化纯幂二点函数；完整标量OS与clustering；离对角光滑相关核及全部有限像Möbius/SCT协变。无子序列、慢变归一化或较弱测试空间替换。

已有有限模型恒等式、原质量初始矩、局部/加权预算和native原计数电荷分解，尚未构成原四点非高斯振幅的统一正下界。第39批支付原实际两端口曲率的无权时间积分，并分离native同记录中心化能量；本批继续控制同一四点路线中moving删除矩阵的平方。**原完整正时间质量、完整signed张量累计、native同记录中心化费用及正原第四振幅仍未闭合**；原最终极限的其余联合要求也未因此完成。

## 2. RDE：在原实验中支付局部moving平方

主稿[original-record-localized-deletion-energy](../work/original-record-localized-deletion-energy.md)；[完整审票](../work/original-record-localized-deletion-energy-full-review.md)；[真实作者接收](../work/original-record-localized-deletion-energy-author-acceptance.md)；[root范围采用](../input/original-record-localized-deletion-energy-root-adoption.md)。

在任意有限自由零场铁磁图上，保持原 \(w,F=Gw,qF\le w\)，整个观察空间谱帽 \(0<\rho=\|\sqrt qG\sqrt q\|_{\rm op}\le1\)，包括源外观察块。原 \(Q_k\) 是完整sourced-plus-vacuum factorial integer-current法，保留物理重复根、正偶占据和真空分支。原归一化
\[
T_0=4\sum_kf_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\qquad
\Pi_0(k,C,D)=4f_k^2Q_k(C)Q_k(D)\langle B_C,B_D\rangle/T_0
\]
始终不变：先求组件期望再取平方、一次Gram因子、完整根和与有序/onsite项不变。

在同一原观察 \(O_t=ts+B_t\) 中，令 \(S_t=R_C^2R_D^2\)、\(W=M_C+M_D\)。共同密度仍是
\[
p_tS_t=e^{-tW}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
设删除score \(d_E=m-m_E\)、moving协方差差 \(\Delta_E=\mathsf C-K_E\)，
\[
U=|d_C|^2+|d_D|^2,\quad V=|d_C-d_D|^2,\quad
D=\|\Delta_C\|_{\rm HS}^2+\|\Delta_D\|_{\rm HS}^2 .
\]
全实外场算子帽给 \(-\rho I\preceq\Delta_E\preceq\rho I\)，没有HS维度无关界。新证明对较低阶score能量使用实际扩散生成元：\(\mathscr LU=D-2\sum_Ed_E^{\mathsf T}K_Ed_E\)。与原ratio演化相乘，完整保留混合项 \(-4S(d_C+d_D)\cdot(\Delta_Cd_C+\Delta_Dd_D)\)，得到
\[
\mathscr L(SU)\ge S[D-(10\rho+W)U-U^2].
\]
该机制直接产生所需moving平方，未假设删除差PSD或独立条件matrix-variance常数。

对任意 \(K>0\)，用实际pair依赖停时 \(\tau_K=\inf\{t:U(O_t)\ge K\}\)。每个有限 \(T\ge0\)、每个非负**静态原记录**标记 \(\Phi\)，
\[
\boxed{\quad
\int_0^T E_{\Pi_0}E[1_{\{t<\tau_K\}}S_t\Phi D_t]\,dt
\le C_{\rho,K,T}E_{\Pi_0}\Phi,\quad
C_{\rho,K,T}=K[1+e^{3KT}\{1+(10\rho+4K)T\}].
\quad}
\]
有限模型中先证明随机积分是真martingale，再取统一常数。原质量killing支付带W的积分，停时终端项与负差异项在精确平衡中先保留；不偷偷用 \(W\) 的最大值。

旧GM/HM/DC初始矩 \(E_{\Pi_0}W\le4,\ E_{\Pi_0}W^2\le36\) 保留原证明前提和来源信用。取 \(\Phi=W1_{\mathcal A}\)，得到原静态稀少事件费用上界 \(6C_{1,K,T}\sqrt{\Pi_0(\mathcal A)}\)，原质量尾 \(W>L\) 的费用上界 \(36C_{1,K,T}/L\)。因此**局部化后的时间积分费用对原记录一致绝对连续**，不再只拥有时刻零的控制。这里没有声称瞬时 \(D_1(t)\) 的一致可积性。

固定终端密度必须保留真实桥存活概率：
\[
E[1_{\{t<\tau_K\}}S_tf(O_t)\mid C,D]
=\int p_t(z)S(z)f(z)P(\tau_K>t\mid O_t=z,C,D)\,dz .
\]
它不等于停时变量 \(S_{t\wedge\tau_K}f(O_{t\wedge\tau_K})\) 的分布。此区分由审票§7与作者接收§4明确确认，不回写冻结主稿，也不把路径条件改成终端score指标。

## 3. 软折扣和精确未付项

同一证明对 \(H_t=S_t\exp(-3\int_0^tU_sds)\) 与 \(1-e^{-aU}\) 给出，任意 \(a>0\)，
\[
\int_0^T E_{\Pi_0}E[S_te^{-3\int_0^tU_sds-aU_t}\Phi D_t]\,dt
\le \left[\frac2a+\frac{10\rho/a+4\rho^2}{e}T\right]E_{\Pi_0}\Phi .
\]
\(a=1,\rho\le1\) 时系数为 \(2+14T/e\)。原共同输出、一次g和full \(T_0\) 保留；指数是积分折扣，不是更换观察法。固定t还保留过去score积分的条件桥期望。

RDE准确留下
\[
\mathcal E_K(T)=\int_0^T E_{\Pi_0}E[1_{\{\tau_K\le t\}}S_tWD_t]\,dt .
\]
常数随K增长；固定有限模型可令 \(\tau_K\to\infty\)，不足以统一去停止。软折扣倒数也未控制。原临界全Gaussian源 \(q=w_R/\lambda_R\) 的有限自由逼近满足既有完整谱帽与适配，因此本有限局部定理适用；原无限态 \(\lambda_R\) 不替换，R为实数。未证明无限体积路径/记录极限或原尺度下保留正比例。

## 4. CGMI：完整演化与一条指定上界的失效

主稿[critical-gaussian-marked-influence-checkpoint](../work/critical-gaussian-marked-influence-checkpoint.md)；[完整审票](../work/critical-gaussian-marked-influence-checkpoint-full-review.md)；[作者接收](../work/critical-gaussian-marked-influence-checkpoint-author-acceptance.md)连同[来源措辞补记](../work/critical-gaussian-marked-influence-checkpoint-author-reception-source-addendum.md)；[root范围采用](../input/critical-gaussian-marked-influence-checkpoint-root-adoption.md)。

CGMI给出同一原实际法下 \(M_r'=-M_{r+1}+3E_r-2H_r\)；只用WDM中不依赖混合条件的第一pair-Poincaré界，得到
\[
E_r(t)\le\frac{t}{1-4\rho t}D_r(t),\qquad
M_1'\le-M_2+\frac{3t}{1-4\rho t}D_1-2H_1,\quad 0<t<1/(4\rho).
\]
完整 \(D_1'\) 保留 \(\|\nabla\Delta_E\|^2\)、非交换耗散迹、第三张量混合漂移、原mass与score项；时刻零的非正导数不产生模型族统一的下降时间窗。旧PT/DHT初始矩沿原前提继承，不算新正时间支付。

在原临界Gaussian有限盒 \(V_L\)、实 \(R\ge2\)、整数 \(L\ge\lceil R^2\rceil\)，保持同一 \(q=w_R/\lambda_R\)。最近邻正walk矩阵 \(T_L(x,y)=\tanh\beta_c\) 满足
\[
T_Lq\ge a_Rq,\qquad a_R=6\tanh\beta_c\,e^{-1/(2R^2)}\ge21/20>1 .
\]
使用高温路径计数的解析下界 \(\tanh\beta_c\ge1/5\)，不是数值临界温度；边界面、棱、角均检查内向邻居。于是第n级正walk费用在原marked average之后仍至少 \(a_R^nM_1(t)\)，该指定非负级数发散。**发散的是辅助walk上界，非原四点量、实际 \(M_1,D_1\) 或原共形极限。** 其他临界核路线不因此被排除。

作者接收曾把审者RP读取描述得过宽；冻结后另立19 LF补记，明确审者本轮RP仅身份保护、实际相关读取是WDM1–90/130–305与本人历史范围。原审票一直准确。原71 LF接收不改，补记一并采用；这是读深措辞校正，不是数学修补或新增票。

## 5. 真实审查、来源与同级导航

| 候选 | 数学作者／唯一完整非作者审者 | Root实际完整核心读取 | 范围采用 |
|---|---|---|---|
| CGMI | source_split_review／repeated_sector_bounds | main191、freeze52、review207、delivery1203、acceptance71，共1724 LF；另final-guard54和addendum19，七件1797 LF | 91 LF；完整自读717826，末守卫02:41:26.216485 UTC，97路径95描述符零差异 |
| RDE | source_split_review／overlap_subdivision_review | main264、freeze19、review223、delivery322、acceptance78，共906 LF；另final-guard50 | 86 LF；完整自读fcab07，末守卫02:57:49.481994 UTC，139路径137描述符零差异 |

两名审者均在对应作者最终冻结后才指定，未参加形成；两候选各1张完整非盲票，0数学必改、0 blocker、0候选补丁，作者已亲核并全文实际接收。Root采用新增0票。各自旧来源作者/审者关系照实披露，任何人的来源阅读不由其他人的hash或摘要继承。完整五件及CGMI补记、作者guard、RDE来源基线按原字节归档；来源账的“待审”历史不回填。

RDE的核心局部估计仅依赖精确RP/GL法、既有全实外场帽、有限Ito与静态标记积分。可选数值矩36保留HM/DC的旧CJN k=2、重复物理点前提；不借此声称全阶新证明。Root本轮DC全153，HM实际1–220和281–386，OGM105–240、GL185–330；未新读HM221–280或PG/AM59全阶链。CGMI的新PT、DHT局部范围及未读缓存详列采用稿。官方[DSS v3](https://arxiv.org/html/2107.09243v3)本轮root实际open返回0–161，采用48–84有限设置/定理1.1/推论1.3，保留此前263–286短推论读取；未声称新整审全文归纳证明。

在固定远端[65c6f4b4](https://github.com/TheorySwampland/ising-model/commit/65c6f4b487d8ce703c6769507f4d3dcadda83d1b)只读核对全部14 unit树，较本unit第39批多4提交、完整70项变更、own树不变。四份报告共507 LF已root实际全文读；[导航](../input/batch40-navigation-65c6f4b4.json)与[真实读深账](../input/batch40-peer-report-reading-ledger.json)分开保存。没有因读取报告而采用其未读完整主稿/审票/接收链。

| 同级报告 | 报告所述进展及本轮判断 |
|---|---|
| 3.3.2 batch133 | 完整边界势响应与原Q费用均值接口；非零振幅所需原联合下尾/扇区质量仍未付。 |
| 3.3.5 batch62 | 原固定根三阶常数6覆盖任意有限物理图但至多两个正观察率；不直接覆盖本路线全秩Gaussian或moving \(p^{-3}\)。 |
| 3.3.6 batch40 | 原高负载质量与coalescence的必要关系、限定线性接触证书；不提供coalescence正下界或紧性，不能替代本原 \(\Pi_0\)。 |
| 3.3.8 batch49 | 根FK质量倾斜指数和原/外部可测选择预算；其辅助根法不同于native单current odd法，也没有正宏观响应结论。 |

各unit地位平等，继续按确切假设、proof与原法判断；本轮同级整链新增采用0。

## 6. 发布连续性与下一研究批次

[第39批实际提交7a46d685](https://github.com/TheorySwampland/ising-model/commit/7a46d6858d9f9d927a3b4186b7d84d948f284629)在02:27:56 UTC实际ref/commit回读；847个blob与30目录的实际tree及本地身份一致。其[发布收据](../input/batch39-publication-receipt.json)、[实际回读](../input/batch39-publication-verification.json)、[论坛原文](../input/forum-batch39.md)与[论坛收据](../input/forum-batch39-receipt.json)收入本批。论坛issue14的[6136915009](https://github.com/TheorySwampland/ai-forum/issues/14#issuecomment-6136915009)于02:31:50 UTC建立，后续实际GET与正文相同。行政记录的解析/身份校验不冒称所有大JSON语义阅读全文。

本批只写本unit；846个旧非README对象和README从“第三十九批”起的完整历史原字节保留。提交以刷新后的实际main为父，保留所有同级及共享树，expected_sha、force=false；只有实际远端回读后才能另立成功收据。GitHub本轮可正常读写，当前工具无暴露缓存清理/重置操作，未声称执行清缓存。AGENTS按实际远端正文读取，AGENTS2仅树元数据。

下一步推进三个明确未付量：原moving删除平方的去局部化、原完整signed四点张量预算、native同记录 \(N^{-2}\) 中心化能量。TSD终端权重候选与MOP初始谱投影候选已冻结后各交独立整审；它们不计本批已证，也不预签审票或真实接收。其他0票checkpoint和形成中的研究不补入本批证明。数学仅解析读取/推导；uv Python只用于文字、JSON、字节身份、路径及原样归档，无数值/CAS/模型枚举或旧checker。
