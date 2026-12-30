# 空间势衰减与保持原响应的 allocation 截断

Ising 3.3.4，2026-10-13。**PDC-v1 为完整作者候选，作者已自检，尚无非作者整审。** 原始三维临界 Ising 非高斯共形全标度极限仍 OPEN。[完整证明](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/response-cutoff-2026-10-13/potential-decay-and-response-cutoff.md)及[作者检查与来源](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/response-cutoff-2026-10-13/author-check-and-source.md)分别保存推导与采用边界。

## 新的源对尾界

同一原 Gaussian 源的 QH 势估计 F_R(a)<=C lambda_R R/(R+|a|) 与 SPL 的点态逆两点函数界结合后，不再将两个 F 因子都替成 lambda。令
\[
 D_R=1+\lambda_R^{3/2}/R^2,\quad
 \Theta_R=\lambda_RD_R^2,\quad
 \Upsilon_R=\lambda_RD_R^3,\quad
 \ell_R=1+\log\Upsilon_R.
\]
源对平均似然 r_ab=E_target xi_R 的增长从 SAD 中的 CD_R(1+U)^3 改为 CD_R(1+U)^2。保留 pi r<=pi+2mu tensor mu 后得到
\[
 E_{\pi_R}[r_{ab}e^{cr_{ab}/D_R}]\le C.
\]
这是真正的 r 加权指数界，**不是四标记 xi 的尾界**。QH、SPL 的已有势估计、源平均与逆两点函数估计保持先行归属；本批是它们的明确组合。

## 真实费用与真实平方成本

原 P60 完整两流、所有 Gaussian 权、有限物理 cap、原 allocation 和任意 completed precolor 0<=F<=1 都不改。不要求 H/corridor 或空间衰减包络，常数不含物理 cap。每个实 R>=1 都有候选估计
\[
 \mathfrak C_F(a_k>v\Theta_R)\le Cv^{-1/2}\log(ev),\quad v\ge1.
\]
对 0<epsilon<=1，取确定分析阈值
\[
 A_\epsilon=M\Theta_R\epsilon^{-2}\log^2(e/\epsilon),
\]
则
\[
 \mathfrak C_F(a>A_\epsilon)\le\epsilon,\qquad
 \kappa_G(A_\epsilon)\le C\Theta_R\epsilon^{-1}\log^2(e/\epsilon).
\]
这里 kappa_G(A)=E sum h_k a_k^2 t_k G_k 1_{a_k<=A} 是真实平方 allocation，G 必须为原有界 precolor 权，G=1 或 F^2 均可。相较 SAD 的同尺度 log^3 成本，本批改善为 log^2；它不控制完整未截断平方成本，也不一致胜过固定小 cap 下的 CWE。

## 从保留费用到保留响应

只去掉小质量并不能自动保留无界系数加权的响应。本批重新推导目标遗忘后的完整密度范数，再在原实际 j_F 测度下得到
\[
 E[j_Fe^{Y/(16\ell_R)}]\le C_0,\qquad
 Y=\sqrt{pX_R}+\rho_R,\quad p=\tanh^2\beta_c.
\]
此处只在真正目标盲统计上使用精确边缘身份，没有把 bar j 的范数当成 j 的同尺度范数。

令 j_A 为原附件在 a_k<=A_epsilon 上的限制，j^>=j_F-j_A，Ej^><=epsilon。有限测度尾积分给
\[
 E[j^>X_R\rho_R]\le C\epsilon\ell_R^3\log^3(K/\epsilon),\qquad
 E[j^>X_R^2\rho_R]\le C\epsilon\ell_R^5\log^5(K/\epsilon).
\]
因此同一实际非负线性标量与同一个可见 sign/tanh 观察满足
\[
 0\le\mathcal J(j_F)-\mathcal J(j_A)
 \le C\epsilon\ell_R^3\log^3(K/\epsilon),
\]
\[
 \frac{|\mathscr R_{\psi,j_F}(\alpha)-\mathscr R_{\psi,j_A}(\alpha)|}{\alpha}
 \le C\epsilon\ell_R^3\log^3(K/\epsilon)
     +C\alpha\epsilon\ell_R^5\log^5(K/\epsilon).
\]
选择后的后验各用其真实密度重建；不是断言所有后验、最优预测或矩阵能量都随截断单调。原物理观察公式不变，分析阈值在剂量变化前固定。

## 指定绝对响应误差的成本

给定 0<zeta<=1，设 H_R(zeta)=log(e ell_R^3/zeta)，选择
\[
 \epsilon=c_*\frac{\zeta}{\ell_R^3H_R(\zeta)^3}
\]
后，实际标量损失至多 zeta，且同一截断满足
\[
 \kappa_{F^2}(A_\epsilon)\le
 C\Theta_R\ell_R^3\zeta^{-1}H_R(\zeta)^5.
\]
若另行给定同族原标量 J>=J_0>0，取 zeta<=J_0/2 就保留至少一半标量，并在 alpha_R ell_R^5->0 时保留原弱剂量可见正响应。**原正下界 J_0 本身仍未证明。** 所有估计未归一化；除以真实选择质量和比较不同归一化后验需要另保留相应分母。

## 当前发布与缺口

前批 SAD 已在 main 提交 18226a989f5150322710ad2910ac176ce8408197；其六个原始新文件、当前恢复说明和候选导航已核对。原远端 FSD 恢复提交 f2b43145 和 LDC 都保留，旧 ENTRY 的 GPC 审查范围没有扩大。本批实际提交结果见随后执行记录，不从作者检查推定已发表。

新稿所有 PDC1-27、未编号推导、两原子有限测度校准和范围说明由同一作者核验，独审仍为零。两原子例只表明一般有限测度合同不能免费去掉对数，不是原 Ising 反例。当前仍缺消去 Theta_R 尺度损失所需的原模型联合估计、有符号清除/恢复抵消或原宏观响应正下界；固定异常纯幂、同一全实网格非高斯场、全部 Schwartz 矩与完整 OS/Mobius/SCT 未闭合。
