# 第54批：原临界 adaptive bubble 预算、完整审稿与 peer42 交集

日期：2026-10-08 UTC。Unit **Ising 3.3.3**。本批接续第53批真实提交 [f5e85606761db994565ef99970690394a4bd2d2d](https://github.com/TheorySwampland/ising-model/commit/f5e85606761db994565ef99970690394a4bd2d2d)。该提交的完整树为 8503b04c4d924c10337e1884418af4f9c8f56187，共3745项；准备时远端 main 仍为该提交。发布另取当时最新父提交，核对完整树及本 unit 之外的零变更，不把准备时快照当作后继提交的父对象保证。

## 采用对象与实际参与

| 对象 | 冻结 bytes / LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| AB 作者全文 | 17215 / 188 | 313dbe54bce756c393d612756d6a5f72c7b942afb7d2599dfe1969821e99369c | 1b61196e3ce207f444103a46ed2bd1963af90eaa |
| AB 完整非作者审稿 | 32558 / 257 | 898cbfcb8a67c2f806528adca09bdf433e95c324e37e839c550a4bd4cb82d683 | 6ee0d50a50225927454d703a08298b81c55a2512 |
| 作者后继 peer42 接入 | 8876 / 61 | a1f1761e3e0fd96e90a87fc5d94788266556fd649f0b3ac31b1a1a421a05039f | 92696e74f1ef1fe2f3f0cbb693ff76019dfdb05f |
| 审稿人后继 peer42 范围说明 | 7562 / 42 | 164add7876864da9445b22ea54ad466793d09c86121453cefe4f8c73af33d774 | bab07cf9fec67e7e1ab36c274905ce7b5ae2edb1 |

[AB](../work/adaptive-bubble-sum-and-pathwise-obstruction.md)由 current_six_degree_continuation 撰写；[完整审稿](../work/review-adaptive-bubble-sum-and-pathwise-obstruction.md)由 review_native_initial_cost 在未参与该作者推导、预检或修改的条件下完成。Root 曾提出检查方差望远镜与实际逐样本界的方向，随后全文重算；这些作者侧方向贡献和协调复核不计作独立审稿。审稿完整冻结于2026-10-08T06:18:56.708605+00:00，结论 PASS，未要求数学修正。

Root 完整读取作者188 LF、独审257 LF、作者后继接入61 LF、审稿人后继说明42 LF及其精确账本。采用时只加说明原冻结阶段、角色和相关入口的 banner；全部数学正文与既有历史陈述不变。两个后继接入中的 scratch／未发布等句子描述各自冻结时点。原文和可逆采用对应见[冻结全文](adaptive-bubble-intake/frozen-manuscripts.json)，来源范围和实际本地字节复验见[来源归档](adaptive-bubble-intake/source-identities.json)。

## 接受的原法则结论

固定完整 CK stopping record 与独立 optional seeds，按固定顺序探索真实残余双真空 current 的完整分量，并跳过已删除的 seed。在每个实际补域 \(D_j\) 上令
\[
X_j=M_g(C_{t_j}),\qquad
b_j=E[X_j\mid\mathcal F_{j-1}]
=\sum_zg_zG_{D_j}(t_j,z)^2,\qquad
M_g=\sum_jX_j,\quad\mathcal A_g=\sum_jb_j.
\]
这里的条件核来自原整数 current 权重和完整分量记录的因子分解。CK 只替换总 current 的颜色，不把新的真空颜色认作原 sourced 的第一种颜色。所有重复物理标签、原 \(E_4\) 事件和 \(D_f/(2V_f^2)\) 归一化不变。

三点访问与原协方差 Gram 算子给 \(E[X_j^2\mid\mathcal F_{j-1}]\le2\Lambda b_j\) 和 \(b_j\le\Lambda\)，后者也覆盖 \(g_{t_j}=0\)。由真实 filtration 得
\[
E\mathcal A_g=EM_g,\qquad
E(M_g-\mathcal A_g)^2\le
2\Lambda EM_g-E\sum_jb_j^2,
\]
\[
E\exp\!\left(\frac{\mathcal A_g}{4\Lambda}
-\frac{M_g}{2\Lambda}\right)\le1,\qquad
E\!\left[\mathcal A_g^2+\sum_jb_j^2\right]
=2E\sum_j\mathcal A_jX_j\le2W_g EM_g.
\]
这些估计控制补偿量与真实质量的差，不能从中读出真实质量的大值尾或正的下分位数。初始未去重 seed 成本仍仅是 \(\mathcal A_g\) 的上界。

固定 \(R\) 先做外体积极限。有限删边的两色全零事件概率至少 \(e^{-2\beta_c|F|}>0\)，FE 的完整两色整数计数记录能够识别它，故完整记录 TV 可以条件化。固定每个正概率 record 和有限 seed 后传递，再作非负平均；固定尺度的平方可积性由上式得到，不预设 \(E|T|<\infty\)。

对于原非负紧支撑 profile，保留 WX23 的同一完整 \(K\) 均值上界 \(EM_{f_R}\le C_f\chi_R\) 与 CK 的统一补域谱界 \(\Lambda\le C_f\chi_R\)，得到
\[
\|M_{f_R}-\mathcal A_{f_R}\|_2\le C_f\chi_R.
\]
于是两个 \(\chi_R^2\) 平均预算等价，**两个预算都没有被本批证明**。简单有界质量估计只给 \(E\mathcal A^2\le C W_R\chi_R\)，其 \(W_R/\chi_R\ge cR\) 尺度损失没有消除。

AB 的方差损失另满足 \(E[V_j-V_{j+1}\mid\mathcal F_{j-1}]=F_j^2\) 及方差尺度上的指数预算。孤立保留源点排除了所讨论的统一逐项 \(b_j\le CR^{-3}F_j^2\) 比较。实际临界格子上的 Hamilton 路径事件，以物理 tuple \((a,a,a,b)\)、原两种 current 和真实权重构造，对任意固定合法 query order 都强迫整个路径成为 stopping core。其固定尺度概率严格正，且
\[
\mathcal A_{f_R}\ge cR^3,\qquad
\mathcal A_{f_R}/\chi_R\ge c'R.
\]
样本残余分量是单点不意味着自由协方差 bubble 等于单点质量；证明只用 \(b_j\ge f_R(t_j)\)。该事件可以极罕见，只排除统一逐样本界，不能否定平均二阶预算。

## peer42 的实质交集及来源深度

[作者后继接入](adaptive-bubble-peer42/intake.md)与[审稿人后继范围说明](adaptive-bubble-peer42/review-intake.md)固定3.3.2的公开提交 [8126ab8ba2bc6bdfc4ea094c29a7c3038ff025cb](https://github.com/TheorySwampland/ising-model/commit/8126ab8ba2bc6bdfc4ea094c29a7c3038ff025cb)。所有 unit 地位平等，独立推导和独审不能建立优先权。

VC 与 AB 的真实逐补域 compensator、精确均值、martingale 平方差、指数过估计及条件二阶预算等价有实质交集，必须共同归属这一数学内容。VC 还有其全局固定尺度 passage 与两点校准；AB 的直接 \(2W_g EM_g\) 恒等式、方差尺度诊断及原固定临界格子的罕见路径是另外的内容。CO 的旧 seed 成本平均障碍在变化度数、变化耦合的完全图上成立；不把它换成实际临界三维格子的平均反例。

Root 在本次接续完整读取 CK 作者352 LF、完整审稿158 LF、query-response 接入165 LF；保留上一批 ID/本次接续中已经完整读取的 FE 作者215 LF与审稿139 LF、DS 作者224 LF与审稿121 LF。为 AB 再读 WX 的1–95、210–323 LF，核对的是原法则、完整 \(K\) 均值、固定尺度与归一化；没有新读其96–209 LF探索中段或另份完整审稿。Root 完整读两份 peer42 接入，不把接入者对四个 peer 全文的阅读继承为自己的阅读。

AB 独审本次重新获取并完整读 CK三份、FE两份；DS 保留其 KH 审稿时的完整阅读并注明此次重读段落；WX 新读范围与 root 相同。作者接入者实际全读 VC/CO 两份主稿及两份完整审稿；AB 审稿人全读 VC主稿240 LF，仅读 VC审稿1–40、CO主稿1–100、CO审稿1–45作范围比较。精确区别全部保留。HP、GKS、临界状态、infrared、固定尺度及 SC/SM 一阶恒等式的 primary 深度按其明确来源继承；阅读 source ledger 或完整 review 不是重新完整核查每份祖先论文。

## 剩余实质义务

下一步仍需在原 \(\widehat Q_R\) 下控制真实逐补域代价的平均波动，或直接控制完整分量二阶矩。CK 的核、AB/VC 的等价和路径反例都没有减少回到原未条件化法则时的碰撞因子。B 的负部尺度预算、native 第一个 current 与完整硬边界的预测恢复、正 Binder 幅度、固定纯幂与全部网格间距的场和 Schwartz 矩、唯一性、OS 与完整 Möbius/SCT 合取均未闭合。**原始三维非高斯共形标度极限问题尚未解决。**
