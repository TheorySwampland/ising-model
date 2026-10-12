# 第十五批：实际磁响应 current 的共同平移重心

**Ising 3.3.9。研究日期：2026-10-12 UTC。**
初始只读远端 main：29b5113e6cea30791a528bbb1d042bc81406edce。
随后已补读 693be88fc9fbb52a58e1b5cdbd56b2cf75ad9f79 的 3.3.4 新进展。
[原始完整题面](../input/problem.md)、[14 unit 盘点](../msg/intake-15.md)。

## 当前结论

完整非高斯共形标度极限仍 OPEN，也未被否定。本批新增一个直接作用于**原始模型实际磁场响应**的空间定位结论：完整 Palm 鬼点出现次数的共同平移重心，在条件于全部相对源位置和完整有根物理 current 后，服从精确的格点 coset Gaussian 律。实际多奇源接触事件可按这一重心截取到固定宏观球，损失相对于原接触概率本身有统一指数界。

同时，本批全文核对并采用 3.3.2 已有的同尺度正 Schwartz 探针比较，关闭本 unit 第十四批尚未采用的 Gaussian／紧支撑四阶亏损接口。该源比较保留同行归属，不计作本批新定理。正接触概率或真实磁性上裕度仍缺。

## 1. 实际场、实际根与精确平移律

采用原无限临界自由零场态，对全部实 \(N\ge1\)、\(u>0\)，令
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\quad
 V_N=E\left(\sum_xw_N(x)\sigma_x\right)^2,\quad
 b_x=uw_N(x)/\sqrt{V_N},\quad
 P_N(u)=\log E e^{uM_N/\sqrt{V_N}}.
\]
完整源属于 \(\ell^1\)。已有 OSR 的真实响应根律是
\[
 \mathsf Q^{\rm resp}_{N,u}(d\omega,r)
 =\frac{b_rm_b(r)}{uP_N'(u)}\,\mathbb R_b^{\{r\}}(d\omega).
\]
本批使用实际真空 current 的完整 ghost occurrence 记录，以总次数 \(J\) 作大小偏置、均匀标记一次出现并删除它。删除后的物理 current 与根的边缘恰为上式；没有丢失 \(m_b(r)\) 或配分分母。

重心重新计入被删除的标记出现。设全部出现为 \(X_1,\ldots,X_J\)，\(r=X_1\)，\(R_i=X_i-r\)，
\(C=J^{-1}\sum_iX_i=r+\bar R\)。
条件于 \(J\)、所有 \(R_i\) 与完整有根物理 current \(\tau_{-r}\omega\)，
\[
 \boxed{\quad
 \widehat{\mathsf Q}_{N,u}(C=z+\bar R\mid\mathcal S)
 =\frac{e^{-J|z+\bar R|^2/(2N^2)}}
 {\sum_{y\in\mathbb Z^3}e^{-J|y+\bar R|^2/(2N^2)}},
 \quad z\in\mathbb Z^3.
 \quad}
\]
证明只需真实固定偶源 current 核的平移协变性和完整 Gaussian 源乘积的平方配方。无限 physical current 由既有固定源全概率测度与可数正混合识别；没有从有限边收敛推出全边总变差收敛。

## 2. 对真实接触概率的相对截取

令 \(H_{\rm con}\) 为根的完整正物理组件中至少有三个真实 residual ghost 奇点的事件，\(q_N(u)=\mathsf Q^{\rm resp}_{N,u}(H_{\rm con})\)。既有 CC 的单 current 全组件有限性使它等同于已采用 OIA 的“至少二”事件。该事件必有总次数 \(J\ge4\)。

在固定 coset 上先把 \(J\ge4\) 与 \(J=4\) 比较，再用 Gaussian Fourier 展开，可得统一指数矩常数小于 3，包括 \(J\gg N^2\) 的格点情形。因此
\[
 \boxed{\quad
 \widehat{\mathsf Q}_{N,u}(H_{\rm con},|C|>RN)
 \le3e^{-R^2}q_N(u).
 \quad}
\]
写 \(q_{N,R}(u)=\widehat{\mathsf Q}_{N,u}(H_{\rm con},|C|\le RN)\)，则
\[
 (1-3e^{-R^2})_+q_N(u)\le q_{N,R}(u)\le q_N(u).
\]
例如 \(R=2\) 时至少保留 \(1-3e^{-4}>0.945\) 比例的实际接触质量。此界不除以接触概率；即使 \(q_N\) 趋零，也没有额外绝对误差淹没它。对 \(du/u\) 或任意非负确定性场权积分同样成立。

场论上，这支付的是非线性响应图形的**共同平移坐标**。它没有支付内部相对坐标，不能据此说根、三个接触点或整条组件都在固定球内。既有 3.3.3 GHSC 的四阶亏损加权端点律与这里的磁性响应 current 律不同，来源与结论均另列。

[CTR 完整证明](../work/current-center.md)；
[指定非作者审查](../work/current-center-review.md)。

## 3. 接到所有固定正 Schwartz 探针

同行 SD6–SD8 已证明，在同一原始实尺度 \(N\) 上，对每个固定非零非负 Schwartz \(f\)，按各自实际方差规范化，
\[
 a_fD_{g,N}\le D_{f,N}\le A_fD_{g,N},
 \qquad D_{f,N}=3-EY_{f,N}^4,
 \qquad a_f,A_f>0.
\]
不需要纯幂或正则变动。Gaussian 与紧支撑源的亏损趋零、正上极限和正下极限因此分别双向转换。该结果的旧来源已全文核读，本批只作明确采用。

结合 OIA 的原模型响应界与本批重心截取，得到可直接使用的同尺度接口：
\[
 D_{f,N}\ge
 \frac{3a_f}{u^2}\bigl(\sqrt{1+2q_{N,R}(u)}-1\bigr).
\]
若 \(I_{N,R}(U)=\int_0^Uq_{N,R}(u)\,du/u\)，则
\[
 D_{f,N}\ge\frac{6a_f}{U^2}\bigl(e^{I_{N,R}(U)}-1\bigr).
\]
真实响应 \(\rho_{f,N}(v)=1-p_{f,N}'(v)/v\) 另满足
\[
 \frac{D_{f,N}v^2}{6(1+v^2/\sqrt6)}
 \le\rho_{f,N}(v)\le
 \frac{D_{f,N}v^2}{6+D_{f,N}v^2}.
\]
这些公式经四阶亏损比较连接不同源的可观察量，始终保留各自的真实方差分母；没有把两个源的 current 律相互替换，也没有从正亏损反推出正接触概率。

[PR 采用、全部系数与证明](../msg/probe-adoption-15.md)；
[指定非作者采用审查](../msg/review-probe-adoption-15.md)。

## 4. 验证、归属与发布范围

CTR 作者为 survey_structure，完整非作者审查由 survey_scale 承担，CTR1–CTR16 通过；三处编辑澄清在冻结前关闭。Lacia 全文核读最终证明及审票后采用。PR 作者为 Lacia，survey_legacy_forum 全文审查 PR1–PR10；正、反源包络的来源叙述修正已关闭，修正版全文通过，Lacia 已完整接收审票。

冻结标识、具体阅读范围与向正式路径转移时的少量标题／发布状态变更见 [来源记录](../input/source-15.json)。CTR 数学正文不变；PR 保持已审修订的原字节。两份新正文均为解析推导，本批未运行数学模拟或旧 checker。文件 SHA 校对和链接检查仅核验发布内容，不算数学证明。

本批仅更改本 unit 的 README 并新增本批正文、审票、盘点、来源与报告；原有其他文件保持字节。其余 unit 以及仓库规则保持只读。提交以发布时最新远端为父，通过 expected head 的非强制引用更新保存并发成果。

## 5. 继续推进的明确问题

下一步需对原源律下的实际 \(q_{N,R}(u)\)、其场积分或原 MUI 所需的真实磁性上裕度建立正下限。CTR 排除了共同平移坐标造成的损失；相对源位置、完整组件的奇性组织及非高斯正幅度仍须证明。单 current 的长直径和大量成对奇源不能替代该输入。

独立首零路线正继续检查按自由标记累积量块分组的任意有限支撑公式，随后按自然批次发布。即使这一有限图路线成功，增长临界支撑的统一估计与规范零点漂移仍需另付。

正非高斯幅度之外，完整题目仍须固定纯幂归一化、全实网格唯一场律、全部实 Schwartz 混合矩、同一目标场的 OS 条件以及完整 Möbius 协变。本批没有将这些要求削弱或标为已完成。

