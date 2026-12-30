# 源对平均后的 allocation 尾界与真实完成边缘密度

Unit：Ising 3.3.4。SAD-v1 为本轮 Lacia 写成并自检的候选，**没有非作者整审，没有远端发表**。原始“三维临界 Ising 非高斯共形全标度极限”仍 OPEN。

## 本批实际增量

完整证明见 [SAD1–29](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-average-2026-10-13/source-average.md)。保留原 P60 两个有序 pair prior、两副真实整数流、完整 Gaussian、原 NS ordinary completion、有限物理 cap 和任意原 completed precolor 掩码 0<=F<=1。这里不需要 H/corridor，也不要求 F 随查询位置衰减。

定义
\[
 D_R=1+\lambda_R^{3/2}/R^2,\quad
 \Theta_R=\lambda_RD_R^2,\quad
 \Upsilon_R=\lambda_RD_R^3.
\]
SPL 已有的精确目标求和与点态逆两点函数界，给本批的加权伸缩指数尾
\[
 E_{\pi_R}\left[r_{ab}\exp\{c(r_{ab}/D_R)^{2/3}\}\right]\le C,
 \qquad r_{ab}=E_{\pi_R(x,y)}\xi_R.
\]
这不是 xi 的尾界。只有在合法投影之后得到目标盲的 ordinary 查询寿命，才使用这个平均。

原真实 pointed fee 因而满足
\[
 \mathfrak C_F(a_k>v\Theta_R)
 \le\min\{m_F,Cv^{-1/2}[\log(ev)]^{3/2}\},\quad v\ge1.
\]
它还给一个可同时验证“去掉多少实际费用”和“留下多大真实平方成本”的截断：对 0<epsilon<=1，
\[
 A_\epsilon=M\Theta_R\epsilon^{-2}\log^3(e/\epsilon),\qquad
 \mathfrak C_F(a>A_\epsilon)\le\epsilon,\qquad
 \kappa_G(A_\epsilon)\le C\Theta_R\epsilon^{-1}\log^3(e/\epsilon).
\]
G 必须是原有界、着色前可测的平方成本权，G=1 或 G=F^2 均可；不是任意无界 f 的上界。物理 cap 没有被改变，界中也没有留下它的数值因子。完整未截断平方成本仍未支付。固定小 cap 时，已有 CWE 的 cap-dependent 界可能更小；本批不是对其所有参数情形的一致改进。

## 完成后的边缘密度，而非虚假的全载体支配

令 omega 包含生成点和两副完整原电流，
\[
 \bar j_F(\omega)=E[j_F\mid\omega]
\]
只忘掉独立目标 pair。对不使用该 pair 的原输出统计 Q，
\[
 E[j_FQ]=E[\bar j_FQ]
\]
精确成立；没有重抽电流或改掉选择后的输出边缘。若观察者实际使用目标点，不能声称其完整后验仍相同。

本批用两次不同的 Cauchy 与合法前缀投影证明
\[
 E[\bar j_F1_{\{\bar j_F>v\Upsilon_R\}}]
 \le\min\{m_F,Cv^{-1/2}[\log(ev)]^{9/4}\},
 \qquad E\bar j_F^q\le C_q\Upsilon_R^{q-1}\quad(1<q<3/2).
\]
这是完整的目标遗忘边缘密度，不是仅有初始标记边缘，也不将该范数冒充原四标记 j_F 的同尺度范数。

## 原 pool 观察的接合

以 h_R=1+log Upsilon_R，和 SPL 的未选择联合指数界组合，可在实际未平均 j_F 上得到
\[
 E[j_FX_R^u\rho_R^v]\le C_{u,v}h_R^{2u+v}.
\]
X、rho 属于同一目标盲原核。接入原 BSC 的有限质量 hidden-selector 公式后，
\[
 0\le\mathcal J_R(j_F)\le Ch_R^3,\qquad
 |\mathscr R_{\psi,j_F}(\alpha)/\alpha-c_\psi^2\mathcal J_R(j_F)|
 \le C\alpha h_R^5.
\]
原显式 pool sign/tanh 测试不使用被忘掉的目标点；没有以无选择后验代替实际后验。alpha_R h_R^5->0 时可作同一原 J 的加性比较，仍不证明它具有正下界。归一化仍须除实际正质量。

必须保留归属：**粗的 O(log R) 混合矩与 log^5 观察后果，也可由已发表 AFC + SPL + BSC 推出。** 主稿第10节以 AFC 的 alpha=1/3,v=3/4 明确算出这一点，不认领共同后果的首次性。SAD 的重点是较细的源平均尺度、cap-independent allocation 截断以及精确目标遗忘后的密度界。已有红外界给 Theta_R<=CR^4、Upsilon_R<=CR^5；它们不是异常指数或实际渐近式。

## 接续与限制

[作者检查](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-average-2026-10-13/author-check.md)覆盖投影域、两次 Cauchy、对数优化、质量和观察域；[来源账](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-average-2026-10-13/source.json)记录固定 pin 与真实完整/局部读域。旧 FSD 五件原字节保留，另加[后冻结来源校准](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/full-space-density-2026-10-13/postfreeze-source-attribution.md)，承认并发 P82/P85 的已发表重叠。两份候选都没有独审票。

仍缺同一原实际响应的正下界，或能在原 deficit 尺度控制 high-allocation/clearing 的有符号联合估计。截断平方成本的尺度损失没有被消掉；原非高斯幅度、固定纯幂、全实 mesh 唯一场与全部 Schwartz 矩、OS/clustering 和完整 Mobius/SCT 没有闭合。本批不写旧 ENTRY，也不修改其他 unit。实际远端写入状态见包级 manifest，而非从候选文件的存在推断已提交。
