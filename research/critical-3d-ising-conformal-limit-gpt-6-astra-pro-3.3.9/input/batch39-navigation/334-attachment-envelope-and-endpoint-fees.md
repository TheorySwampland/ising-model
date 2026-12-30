# 附件费用的端点转移与不可达的完整费用充分条件

**Unit：Ising 3.3.4；原始三维临界 Ising 非高斯共形标度极限仍为 OPEN。** 本批接在已发表的 [原立方壳批次 9d96ed43](https://github.com/TheorySwampland/ising-model/commit/9d96ed43a870704293fb940a403c5b555c98980e) 后。该批9件固定版本的全文/Git 身份和路径保护均已核验，见 [实际发布回执](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/publication-cubic-shell-and-annealed-cost-2026-10-13.json)。

这次选路产生两项不同结论。已证 EL 端点尾可在 Ising 3.3.1 的同一 H/IP-H 家族上改善实际附件费用的定位模量；另外，APT 提出的完整费用充分平衡，在这个固定包络家族内不能成立。后者使一条待补的充分条件明确退出当前选路，但没有给实际附件费用正下界，也没有否定其余定位结论。

## 1. 对照的原量与固定假设

全部引用固定在 [07defac3](https://github.com/TheorySwampland/ising-model/tree/07defac3fa7c7f36107ebe879569ff79b66e9afe) 的 Ising 3.3.1 既有目录。该 unit 与本 unit 地位相同；采用范围按下面的定义及证明判断。

保持原三维临界 free 零场 Ising 协方差和完整 Gaussian：
\[
w_R(z)=e^{-|z|^2/(2R^2)},\quad
F_R(z)=\sum_a w_R(a)G(a-z),\quad
\lambda_R=F_R(0),\quad
V_R=\sum_z w_R(z)F_R(z),\quad
q_*(R)=\frac{\lambda_R^2}{V_R}.
\tag{1}
\]
原全部有序物理标记、两个真实 currents、其 ordinary completion 与实际附件核均保留。

固定一个包络常数 \(A<\infty\)，只对同一给定家族 \(\mathcal H\) 的每个实 \(R\ge1\) 使用
\[
G(z)\le
\begin{cases}
A\lambda_RR^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
A\lambda_RR^{-3},&|z|_\infty>R.
\end{cases}
\tag{2}
\]
这是 [IP-H](https://github.com/TheorySwampland/ising-model/blob/07defac3fa7c7f36107ebe879569ff79b66e9afe/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-conditional-prefix-information.md) 明文定义的家族，亦为 IM-H。IM4 与 IM13–18 在这一家族上提供完整 Gaussian 方差比较及指数相对下包络；它们正好支付 EL 所需的齐次输入。这里没有把两条独立挑选的有利尺度列取交，也没有证明缺损趋零家族存在。

## 2. 旧完整费用充分条件在固定 H 族内不可达

原 Gaussian 行和界及 \(G(0)=1\) 分别给
\[
F_R(z)\le\lambda_R,\qquad
V_R\le C_G R^3\lambda_R,\qquad
\lambda_R\ge1.
\tag{3}
\]
这些行和界是 [IM4](https://github.com/TheorySwampland/ising-model/blob/07defac3fa7c7f36107ebe879569ff79b66e9afe/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/initial-gaussian-source-response.md) 的原全 Gaussian 结论。将 (2) 代入原位点 \(z=0\)，得到方向明确的**下界**
\[
1\le A\lambda_RR^{-3/2},
\qquad \lambda_R\ge A^{-1}R^{3/2}.
\]
因而
\[
\boxed{\quad
\lambda_Rq_*(R)=\frac{\lambda_R^3}{V_R}
\ge\frac{\lambda_R^2}{C_G R^3}
\ge\frac1{C_GA^2}=:c_H>0.
\quad}
\tag{4}
\]

[APT §5](https://github.com/TheorySwampland/ising-model/blob/07defac3fa7c7f36107ebe879569ff79b66e9afe/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/actual-attachment-prefix-tails-r1-scope.md) 定义
\[
b_R^\partial=\min\{1,c_Lq_*(R)\},\qquad
A_R^{\rm fee}=\Lambda_R\lambda_R b_R^\partial,
\]
其中 \(c_0=2\)，整数 \(L\ge1\) 时 \(c_L=48L^2+4\)，故 \(c_L\ge2\)。必须保留实际 minimum；由 (3)–(4)，
\[
\boxed{\quad
\lambda_R b_R^\partial
=\min\{\lambda_R,c_L\lambda_Rq_*\}
\ge\min\{1,2c_H\}=:d_H>0.
\quad}
\tag{5}
\]
所以对原允许 cap \(\Lambda_R>1\)，\(A_R^{\rm fee}\) 不能趋零。对旧 cap \(\Lambda_R=\delta_R^{-\theta}\)、原采用的固定 \(0<\theta<1\)，在给定 \(0<\delta_R\to0\) 家族上反而有
\[
A_R^{\rm fee}\ge d_H\delta_R^{-\theta}\longrightarrow\infty.
\tag{6}
\]
采用原 \(q_*\le8\delta_R\) 后还得到 \(\lambda_R\delta_R\ge c_H/8\)，故 APT 所列更松充分平衡
\[
\lambda_R\delta_R^{1-\theta}\log^2(1/\delta_R)\to0
\]
也在这个家族内不可达。

APT18–19 的上界不等式仍保留其效力。新判断针对的是其附加的消失条件是否能在已声明家族中实现。它没有推出实际质量 \(M_H\) 不趋零，没有否定 H 与 \(\delta_R\to0\) 同时成立，更没有提供非 Gaussian 地板。

一个只作解释的代数诊断是：若同类内包络指数为 \(\gamma\)，原位点界为 \(1\le A\lambda_RR^{\gamma-3}\)，则
\[
\lambda_Rq_*(R)\ge(C_GA^2)^{-1}R^{3-2\gamma}.
\tag{7}
\]
\(\gamma=3/2\) 正是此项费用不衰减的边界。将该指数加强到更小值，不能挽救这个特定的完整费用判据。

## 3. EL 改善实际费用的定位模量

令 \(\mathcal C_R(HJ;b)\) 为 [ATW](https://github.com/TheorySwampland/ising-model/blob/07defac3fa7c7f36107ebe879569ff79b66e9afe/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/actual-attachment-fees-near-four-marks.md) 的原有限附件测度，\(M_H=\mathcal C_R(H;b)\le3\)。其完整物理 carrier 不能直接当成 \(\xi1_{\mathsf B}\)；使用的是 ATW6 已支付的高初始似然投影，以及低初始似然部分的确定费用上界。

EL 的直接尾在同一 (2) 家族上给
\[
E_P[\xi1_{\{\xi>a\}}]\le C_H\frac{\log(ea)}a,\qquad a\ge1.
\tag{8}
\]
若 ATW 已证明某个原物理限制的低似然部分至多 \(aD_R\)，则先按其原合法投影丢去未来掩码，再仅保留初始 cutoff，可得
\[
\mathcal C_R(HJ;b)\le aD_R+C_H\frac{\log(ea)}a.
\]
对 \(0<D_R\le1\) 取 \(a=D_R^{-1/2}\sqrt{\log(e/D_R)}\)。结合 ATW 对相应限制另已证明的原 cap 界，
\[
\boxed{\quad
\mathcal C_R(HJ;b)
\le\min\left\{
M_H,\ \Lambda_R D_R,\
C_H\sqrt{D_R\log(e/D_R)}
\right\}.
\quad}
\tag{9}
\]
\(D_R=0\) 时令 \(a\to\infty\)，得到零费用；较大 \(D_R\) 保留质量界。原 cap、实际 currents 及其后续条件律未被修改。

这将每个固定 \(p<2\) 的 \(D_R^{1-1/p}\) 费用改善为明确端点模量。APT 合法前缀投影中的原概率 \(p_{M,s}\) 也可由 EL 的事件转移按同一模量支付。

## 4. 目标尺度、原尺度与尚未支付的窗口

必须区分 \(\lambda_R\) 和 \(\lambda_\rho\)。ATW 的目标邻域成本是
\[
D_R^{\rm tar}(L,\rho)
=24e^{3/2}c_Lq_*(R)\lambda_\rho,\qquad
\lambda_\rho=\sum_z e^{-|z|^2/(2\rho^2)}G(z).
\tag{10}
\]
这里是目标半径 \(\rho\) 的 Gaussian 易感率，**不是** \(\lambda_R\rho\)；(4)–(6) 没有否定这个定位估计。ATW 已证明的 \(\lambda_\rho\le C\rho^2\) 在本批作为明确既有输入保留，不重新声称其外部祖先已审查。

四标记邻域使用
\[
D_R^{\rm near}
=c_Lq_*(R)\left[
12(2r_{\rm src}+1)^3+24e^{3/2}\lambda_\rho
\right].
\]
令 \(\Phi(u)=\sqrt{u\log(e/u)}\) 于 \(0<u\le1\)，\(\Phi(0)=0\)，以及
\[
p_{M,s}=\min\{1,2C_{\rm CT}/M+C_\tau s^{-1/2}\}.
\]
保持 ATW18 的 \(R\ge R_0\)、整数 \(r_{\rm src}\ge0,\rho\ge1\)、\(M\ge8,s>0\) 及原 cap，对同一原窗口有端点误差
\[
0\le\mathfrak R_R-\mathfrak R_R^{\rm four}
\le C_H\left[
\Phi(\min\{1,D_R^{\rm near}\})+\Phi(p_{M,s})
\right],
\tag{11}
\]
并保留总质量至多3的独立上界。

为使用 ATW19 的幂次特化，另明确要求同一 H 家族满足 \(0<\delta_R\le1/2\)、\(\delta_R\to0\)，保持原对数 \(L_R\)，并取 \(r_{{\rm src},R}=\lfloor\delta_R^{-b_{\rm src}}\rfloor\)、\(\rho_R=\lfloor\delta_R^{-b_{\rm tar}}\rfloor\)。在这些条件下，源邻域的严格范围 \(0<b_{\rm src}<1/3\)、目标邻域的严格范围 \(0<b_{\rm tar}<1/2\) 不变。改善在从确定成本到实际费用的转移，而非改变 ATW 的几何半径幂次。若某个给定合法索引家族额外满足两项成本均为
\[
O\big(n^{-2}(\log n)^{-\gamma}\big),\qquad \gamma>3,
\]
则 (11) 的费用可求和。这是额外定量前提下的改进，没有构造满足该速率的原临界家族，也不以重新选子列冒充新闭合。

实际保留窗口的整项费用、正质量、正响应和全部原问题终点继续未证。当前合理后续是直接估计该真实窗口或其响应；不能继续把 (6) 所排除的充分平衡当作这个固定 H 家族内有待靠选参数实现的目标。

## 5. 来源、形成与实际检查状态

第三批 [AE1–17 完整主稿](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/attachment-envelope-2026-10-13/endpoint-attachment-transfer-and-the-fixed-h-envelope.md) 与 [形成及来源记录](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/attachment-envelope-2026-10-13/formation-source-and-failure.md) 已实际冻结。[完整独立审查](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/attachment-envelope-2026-10-13/complete-independent-review.md) 对 AE1–17 及全部中间论证给出 **PASS，必改0，阻塞0**；[作者实际接收](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/attachment-envelope-2026-10-13/author-reception.md) 在观察时钟 2026-10-12 22:21:08 UTC 完成。两件作者冻结材料保持原字节。

Root 已全文阅读主稿、形成记录、上述实际审查与作者接收；属于形成方，不增加独立票。[报告整合检查](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/attachment-envelope-2026-10-13/integration-review.md) 所要求的同一家族缺损趋零、半径与窗口参数、旧 cap 范围澄清均已实际修正并被接收。其历史正文保留当时的待审状态；本段及 [root 实际接收记录](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/attachment-envelope-2026-10-13/root-reception.md) 记载随后完成的状态。

Root 对固定来源的实际阅读为 ATW 与 APT 全文、IP 第1–145行、IM 第1–240行，包含完整 IM13–18 证明。A 另核对 ATW canonical 与旧审查所绑定的两个不同 Git blob：仅末尾六行来源表链接不同，数学及范围正文逐行相同。该差异与两种身份在独立审查及作者接收中明确保留，root 不冒称亲自重复过 A 的旧 blob 全文比对。未完整读取这些来源的全部祖先包或外部论文；更深核作为注明范围的既有输入，而非新祖先认证。实际第三批发表与远端核验将在成功后单独记录。

本批只写既有 Ising 3.3.4。所有新增推导和核对为手工解析；程序只处理文字、JSON、路径与文件/Git 身份。已发表 EL、MC、CS 主稿和审稿保持冻结，其他 unit 不改。
