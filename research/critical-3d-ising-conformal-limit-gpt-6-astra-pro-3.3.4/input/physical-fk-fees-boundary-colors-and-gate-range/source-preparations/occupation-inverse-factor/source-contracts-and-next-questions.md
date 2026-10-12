# AFN 逆因子补集与二次 allocation：来源准备

Ising 3.3.4；/root/explore_occupation；2026-10-12 UTC。**仅作来源契约、未付量与研究问题的准备，没有新证明、修补或独审票。** 所有旧冻结件保持原样；没有访问 GPF、其他在审候选或新的远端主体。原题 OPEN。

## 1. 同一原实验

采用 AFN3 / RAD2 的原概率：两份独立的 ordered Gaussian pair prior，实际 currents 为 sourced first 加独立 vacuum second；目标 pair 不是新 current source。保留重复物理标记、正偶数边、根单点、原 NS / ordinary completion、实际 supported heavy 分支、第二答案与整数大小混合、每一个已经允许的有限 cap 及原 (k<\nu)。

本记录中的 \(w=w_R(z_k)\)，\(a=a_k=m_k\omega_k/\varpi_k\)。\(\lambda_B=(G*w_R)(0)\) 与 \(\lambda_M=V_R/W_R\) 只使用 FM20 的固定常数比较。\(\mathfrak m_R=m_c(1/\lambda_M)\) 不是 query mask \(m_k\)。AFN8 的 \(\mathsf D_R\) 已经把辅助 first-current FK coins 积分掉，属于原 completed-current score；没有让停止算法观察新随机变量。

## 2. 已支付的契约

| 来源 | 可以直接使用的已有结论 | 必须保留的范围 |
|---|---|---|
| [AFN 主文](../post-radm-fk-mass-exploration/physical-fk-normalization-of-actual-attachment-fees.md)；[完整审稿](../../activation/review-afn/review-physical-fk-normalization-of-actual-attachment-fees.md) | AFN14：\(\mathcal C(w\mathsf D_R)\le C_{\rm rel}\mathfrak m_R^{1/5}\)；AFN15：逆因子门内的原 weighted / local fee。 | 已固定的 \(E_{5/4}\)；门成本为 \(B\) 或 \(e^{u^2/2}B\)。门外实际 selected 质量未付。 |
| [FM 主文](../post-radm-fk-mass-exploration/sources/FM-main.md)；[完整审稿](../post-radm-fk-mass-exploration/sources/FM-review.md) | FM4 的原 marked size bias，FM9 的 FK 质量下尾，FM15 的原 current 一访均值，FM16 的 first-current-only augmentation，FM20 的 Gaussian 比较。 | 原生成 pair 平均；FM 全实尺度可限制到既有 family。它没有给实际 residual 多源历史的统一条件矩。 |
| [AGO 主文](../post-oprm-attachment-density/sources/AGO-main.md)；[完整审稿](../post-oprm-attachment-density/sources/AGO-review.md) | AGO15：\(\kappa_w=\mathcal C(aw)\le K_R=2\Delta c_R\lambda_B\)；AGO18：\(\mathcal C\{aw>H\}\le\min\{3,K_R/H\}\)；AGO25 支付整个低 \(a\) 扇区。 | 有真实 hit 的 fee 与删 hit 的 occupation 分开。完整未来限制不能经过 proper-Q 前缀换法。低 \(a\) 费用已有 \(HM_L\)，不重新署为成果。 |
| [AD2 主文](../post-oprm-attachment-density/sources/AD2-main.md)；[完整审稿](../post-oprm-attachment-density/sources/AD2-review.md) | AD2.5：\(E_P(j_F^2/Z_0)\le\kappa_f\)，有限 cap 下 \(\|j_F\|_2^2\le\Lambda\kappa_f\)；AD2.7 初始有界扇区。 | 平方成本含两份 allocation。初始门仍用原 P，不删真实质量分母；权重或 cap 的增长不会自行消失。 |
| [RADM 主文](../post-radm-fk-mass-exploration/sources/RADM-main.md)；[完整审稿](../post-radm-fk-mass-exploration/sources/RADM-review.md) | RAD8–10 的原粗投影与根时钟；RAD24 的同族 \(L^{3/2}\) 成本；RAD26 的 \(H\lambda_B\) 阈值 density tail；RAD30 的真实 \(\kappa\) 还原。 | \(\mathsf D_R\) 依赖 unread 第一流，不能固定在 RAD9 中。已付的大 density 尾不是大 inverse-D 尾。 |

这些是来源中已有的结论；本记录没有把表中公式重新证明或计作新结果。AGO / AD2 是本人与 root 的旧共同形成成果；RADM / AFN 的新作者为本人，独审为 activation；FM 作者和审者属于 peer 3.3.2，地位按其精确合同判断。

## 3. 两个仍然未付的原量

第一项正是 AFN17 留下的恢复项：

\[
 \mathcal R_R(B)=\mathcal C\!\left(w_R(z_k)\mathbf1_{\{\mathsf D_R^{-1}>B\}}\right).
\]

第二项仍是 \(\kappa_w=\mathcal C(a_kw_R(z_k))\)。AFN20 / RAD30 的实际还原保留 \(m_k^2\)、原 heavy 概率、真实第一源、第二答案／大小混合和剩余 \(\varpi_k\)。若尝试使用 \(\mathsf D_R\)，AFN21 明确留下

\[
 \mathscr U_k(\mathsf D_R)
 =\frac{\omega_k}{\varpi_k}E_{\alpha_k}[\mathfrak t_k\mathsf D_R],
 \qquad \alpha_k=P_{D_k}^{A_k},
\]

其中 \(A_k\) 是实际 post-heavy 第一源，完整实际第二流与已查第一整数固定。原合同只支付 \(\mathscr U_k(1)\le1\)。没有可将 FM 的生成源平均替换成这里任意稀有历史条件概率的合同。

## 4. 建议先选的有界问题

**建议研究原完成逆因子补集与有限 allocation 窗的交叉费用。** 对确定有限 \(B,H>0\)，仅定义待研究目标

\[
 \mathcal R_R(B;H)
 :=\mathcal C\!\left(
 w_R(z_k)\mathbf1_{\{\mathsf D_R^{-1}>B\}}
 \mathbf1_{\{a_kw_R(z_k)\le H\}}\right).
\]

这里 \(H\) 截断的是 \(a_kw_R(z_k)\)，不是 \(a_k\)，也不是原 loss cap \(\Lambda\)。该门只属于原 completed score，不改 NS 或生成实验。下一批可以先在原 (k<\nu\) 与有限 index horizon 上研究这个窗口，再明确是否得到可以统一去掉 horizon 的估计；本阶段没有进行这种推导。

选这个问题的来源理由是：窗外 \(aw>H\) 已有 AGO18，另一侧 \(\mathsf D^{-1}\le B\) 已有 AFN15。缺的是交叉窗内仍带真实 \(\mathfrak t_k\) 的 selected 质量。若以后得到窗口估计，还必须检查它与已有成本 \(K_R/H\)、\(B\mathfrak m_R^{1/5}\) 的阈值兼容性；目前没有选出或证明可行的 \(B_R,H_R\)。这只是问题划分，不是一条新支付定理。

**另一个可选问题是相同有限窗内的二次 allocation。** 其任务是对 AFN21 的原条件积分在实际历史权下求界，并保持第二份 allocation 与逆因子恢复成本。仅由 \(\mathscr U_k(1)\le1\)、\(\kappa_w\le K_R\) 或已有 Hölder 插值重新得到同一费用，不算新的进展。本准备没有形成该条件积分的证明或建议修补任何在审稿件。

## 5. 排除的已知捷径与本阶段边界

AFN16 的 \(P(\mathsf D_R^{-1}\le B)\le B/\lambda_M\) 是原概率界，不能支付其补集的 selected 质量。FM 的 \(A_R/S_R\to0\) 也没有这个选择密度。AFN18–19 已检验过“原 FM 概率乘增长的 RADM density norm”与确定性 \(2W_R\) 逆恢复：显示的上界证书不能趋零，不把这两条再提交为新路线。\(E\xi\le3\) 不是 UI；Gaussian 根质量门不是空间半径门；不同 source schedule 或尺度族不自动相交。

本次没有查移动远端 main：FM 沿用固定 e2b23524f92a8807ac1993f75d6ca8f174e81fa8 的准确原件；AGO / AD2 沿用本人既有 693be88fc9fbb52a58e1b5cdbd56b2cf75ad9f79 的 blob 绑定；RADM / AFN 采用准确本地冻结对象。来源阅读账明确当前定向重读与本人既有全文读域，未继承他人阅读。本阶段只提交上述研究问题，没有后续证明或原题解决声明。

冻结前的行政接续：root 已选择优先评估第一项有限 allocation 窗内的实际逆因子补集，并要求保留真实命中权重。root 另提供固定远端切点 7ff512d8cf5a69fa91b8282a1420848d311578e8 下 peer 3.3.2 的两组 magnetic-loss 主文／审稿路径；本阶段仅收到导航，未读取或采用其主体。它们的实际读取与后续研究另开阶段，不能回填本记录的读域或结果。
