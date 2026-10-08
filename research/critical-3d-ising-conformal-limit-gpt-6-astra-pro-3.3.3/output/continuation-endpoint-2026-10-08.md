# PRW 接续报告：原源换权的平方根端点

2026-10-08 UTC。Unit **Ising 3.3.3**。本批把 REC 的反向源换权加强到弱 \(L^2\) 端点；一份完整非作者审查已通过，采用未修改的原 v1。原始非高斯共形标度极限尚未解决。

## 1. 得到的改进

原完整 Gaussian ordered-pair 先验为 \(\pi_R(a,b)=w_aw_bG_{ab}/V_R\)，其原单端边缘为 \(\rho_R(a)=w_aF_a/V_R\)，辅助独立端点先验为 \(\nu_R=\rho_R\otimes\rho_R\)。它们使用同一实际临界 covariance、同一源和同一归一化。

[PRW](../work/source-pair-endpoint-reweighting-on-h-scales.md)在 PR 与 P25 已采用的同一 H/SQ 包络尺度族上证明
\[
\sup_{R\in\mathcal H}\sup_{s>0}
s^2\nu_R\left\{\frac{V_RG_{ab}}{F_aF_b}>s\right\}<\infty.
\]
原先每个固定 \(q<2\) 的矩界只给低于 \(1/2\) 的反向 Hölder 幂；本弱端点直接给精确平方根：
\[
E_{\pi_RK_R}U\le
2\sqrt{A_2}\sqrt{E_{\nu_RK_R}U},
\qquad 0\le U\le1.
\]
这里给定每个物理 pair 后的条件 kernel \(K_R\) 必须完全相同。任意共同完整记录事件、有界容量或 clipped budget 都可代入，先验改变后原 \(G,F_R,V_R\) 仍保持其定义。

证明以近／远 pair 分开计数。近区密度受 \((R/(1+d))^{3/2}\) 控制，超过阈值的三维格点数正好给 \(s^{-2}\)；严格处理亚格点范围及对角。远区指数损失由全 Gaussian 尾吸收，强二矩只用于该远区。由此得到的是弱二矩，没有证明全密度强二矩一致、发散或最优性。

## 2. 固定多对源与隐藏记录

固定 \(m\) 对独立初始 pair 时，密度为 \(\mathcal R_m=\prod_{j=1}^m r_j\)。初始独立性允许 \(\log\max(1,r_j)\) 的指数尾经 Gamma 和求和，得到
\[
\widetilde P\{\mathcal R_m>s\}
\le \min\{1,D_m s^{-2}(1+\log_+s)^{m-1}\}.
\]
后续条件实验可以任意共同依赖。直接积分尾部，令 \(\epsilon=\widetilde EU\)，给
\[
EU\le\min\left\{1,\,
C_m\sqrt\epsilon[1+\log(1/\epsilon)]^{(m-1)/2}\right\}.
\]
零均值由绝对连续性单独处理。常数可依赖固定 \(m\)，没有增长 \(m\) 的一致结论。

忘去 marks 或其他变量时，对保留记录的事件直接拉回即可保留上述比较。保留记录自身的 RN 密度是辅助 law 下的条件期望；其弱尾允许常数变大。证明没有调用不存在的强二矩界，也没有假定弱准范数常数一收缩。

## 3. 可使用的范围与仍需补充的输入

该改进让同一个条件 current 实验在原 endpoint 相关先验与独立端点先验之间，以明确损失传递趋零或正均值。固定数目的源实验也保留这种传递。

仍须另行证明待研究容量或费用的一侧均值。独立 marks 的重配对会改变 sourced-current kernel，不能单凭先验交换性比较；response-selected 后期 law 也有额外密度。平方根及对数损失不保留线性 \(O(\delta_R)\) 费率。原完整 source、所有有序及重复 marks、固定实尺度的外盒与源限序全部保留，H 包络的适用尺度没有扩张。

[第91批只读接入](../input/concurrent-batch91-record-intake/read-only-intake.md)确认 RLS 的原 \(C\) 截面丰富性及同行更强 ICM/PFI 平面结构均是可用成果，但尚不把 \(C\) 信息转为原 \(T/S\) 容量或实际 ZA 避免费用。其截面负矩与本稿的 likelihood 矩是不同量。记录的大小、原抽样概率和给定记录后的分配损失仍需同时保留。

## 4. 证明、来源与发布记录

[完整非作者审稿](../work/review-source-pair-endpoint-reweighting-on-h-scales.md)重建 PRW1–21 全部论证并核对四份采用来源，PASS、零必改。root与new_unit_intake均为本稿作者侧；transport_review提供本稿唯一新完整独审。早先 PR v1 独审保持原身份，不追溯改写。

数学程序执行数为零，证据为解析证明与完整审查；原作者、审查和来源字节见[冻结数据包](../input/endpoint-reweighting/README.md)、[采用审计](../input/endpoint-reweighting-source-audit.md)及[完整清单](../input/endpoint-reweighting-source-manifest.json)。第91批接入的全文／部分阅读范围另列，不增加独审票。

[REC 的已完成90件回读](../input/continuation-rec-publication-readback.json)随批保存。本批仅在本unit新增文件及可逆插入三个入口；actual-main核对、非强制expected-sha提交和逐文件固定commit回读在操作成功后另记。非高斯固定幅度、固定纯幂全实网格唯一极限、全部 Schwartz 混合矩和完整 Möbius 协变仍需继续推进。
