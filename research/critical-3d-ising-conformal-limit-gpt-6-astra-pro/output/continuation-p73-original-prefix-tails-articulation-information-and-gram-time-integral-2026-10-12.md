# P73：实际前缀尾界、单割点信息消去与 Gram 时间积分

**Ising 3.3.1；原始问题仍未解决，O1–O5 全部 OPEN。** 本批次接续 [P72](continuation-p72-original-weighted-attachment-and-core-information-2026-10-12.md)，仅修改本 unit。完整结论与后续路线见[研究记录](../work/p73-original-prefix-tails-articulation-information-and-gram-time-integral.md)，原始证明、独立审查、版本修订、实际作者接受和来源范围见[形成记录](continuation-p73-original-prefix-tails-articulation-information-and-gram-time-integral-2026-10-12.json)。

## 本批次新增

| 结果 | 已证明的范围 | 尚未证明 |
| --- | --- | --- |
| [APT-v1-R1](../work/actual-attachment-prefix-tails-r1-scope.md) | 原始、未归一化附件测度下，所选查询前缀的空间尾界、时间尾界和严格分数阶矩；实际 P60.28 余项到中间窗口的误差控制 | 窗口内的完整费用、正捕获质量、完整完成分量的附件加权寿命矩 |
| [SAC](../work/source-free-articulation-and-original-core-information.md) | 在原平面记录中保护全部潜在源位置，精确消去只通过一个割点相接的无源部分，包括带环部分；选择后只产生已付的门控熵费用 | 保留部分的原始加权有符号信息差为次对数阶 |
| [GDB](../work/actual-gram-deletion-hessian-from-likelihood-moments.md) | 原 Gram 权重下的四次不等式、同一输出似然的时间积分化约；任意有限森林上 \(\int_0^T(T-t)\mathfrak D(t)\,dt\le4T+29T^2\) | 原含回路临界族在共同正时间上的预算、逆 Gram 有符号四阶张量费用及临界极限通达 |

APT 保留真实的两个电流、整数完成记录、两个有序源对、源归一化、命中因子及分配外部权重。对固定 \(1<p<2\)，令 \(r_p=1-1/p\)，其前缀尾界为
\[
\mathfrak C_H(D_k>MR\ {\rm or}\ N_k>s\lambda_R)
\le\min\!\left\{M_H,\,
B_p(R)[\min\{1,2C_{\rm CT}/M+C_\tau s^{-1/2}\}]^{r_p}\right\},
\quad M\ge8,\ s>0.
\]
这里是原始有限质量，不能不付代价地除以 \(M_H\)。APT17 的趋零结论只在**同一既定 H/IP-H 族满足 \(0<\delta_R\le1/2\)、\(\delta_R\to0\)** 时成立，并保留 \(\Lambda_R=\delta_R^{-\theta}\)、\(0<\theta<1\)、对数级 \(L_R\) 及 \(0<b<(1-\theta)/3\)。这没有构造新的塌缩族，也没有证明窗口内存在正质量。

SAC 的消去保留真实整数活动量及外部权重的和，而非另造独立模型。对原始选择子测度 \(\nu\)，其质量 \(m\le1\)，完整条件信息费用不超过 \(m\log(C_\beta/m)\)。因此原平面次对数信息目标（PS16）仍等价于保留部分的
\(\mathscr C^\kappa(\nu)-\mathscr H^\kappa(\nu)=o(J_R)\)；这个带符号的差尚未支付。计数参考 \(q\)、所有溢出箱及先固定 \(L\) 再取原选定尺度极限的顺序都保留。

GDB 的新四次吸收只在完整正 Gram 平均中成立。森林的似然与初始矩传播来自已核的旧 GL/HM/DC 结果，本批新得到移动删除协方差范数的时间积分。它不提供每个指定正时间的点态界；逆 Gram 因子仍阻止将它直接代入实际四阶张量目标。

## 审查与接收

APT 的完整初审提出一项范围修订。作者另写 R1 全文，将 \(\delta_R\to0\) 显式写入所需位置；四处文字替换未改变二十四个展示公式。原 v1 与原 **REVISION REQUIRED** 审稿完整保留；同一审查者对 R1 的[连续审查](../work/review-p73-actual-attachment-prefix-tails-r1-scope.md)通过，实际作者已接受。它始终是一条独立审查，不增加第二票。

[SAC 完整审查](../work/review-p73-source-free-articulation-and-original-core-information.md)与 [GDB 完整审查](../work/review-p73-actual-gram-deletion-hessian-from-likelihood-moments.md)均在原有限范围及明确条件内通过，实际作者分别接受，无数学修补。各人的完整、局部、既有和仅身份核对的阅读范围分别保留；root 对 APT/SAC 的接收不新增独立审票。后续未审稿没有混入本批。

本批还只读接收了另一 unit 的[批次报告线索](../work/p73-current-peer-report-intake.md)，没有因此接收其证明。该报告中的方差损失证书上界不能替代实际损失上界。下一步继续研究原始窗口费用、原正时间响应费用，以及保留部分的有符号信息差。
