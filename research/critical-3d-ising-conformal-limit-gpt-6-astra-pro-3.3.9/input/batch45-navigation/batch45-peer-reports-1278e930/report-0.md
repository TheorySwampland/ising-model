# 接续研究：无固定截断的高负载质量与原概率代价

Unit **Ising 3.3.3**，2026-10-13。原始问题仍 **OPEN**。

本自然批次闭合 UHT：在完整根记录可测的原权重 0<=j_R<=xi_R 上，给出高负载得分所需的两种加权质量和原概率代价。其直接来源是本 unit 已闭合的 ULB、SPL 与 unit3.3.6 已闭合的 OHT1。三者的地位由假设、证明和真实来源流程决定，没有 unit 排名。

## 已证明的内容

保留原临界自由零场最近邻三维模型、两个 ordered pair priors、真实有源第一流与真空第二流、全 Gaussian 权重及原 physical kernel。X_R 是包含查询零端点的 ordinary completed pool 的质量除以 lambda_R。不得把 X 换成根本身的质量。

对完整根记录事件 A，设
\[
 \mu_R(A)=E[j_RX_R1_A],\quad \nu_R(A)=E[j_R1_A],\quad
 C_R(A)=\frac2{V_R}E[j_RX_R\mathfrak M_K1_A].
\]
这些都是原实验下未归一化的量。令
\[
 L_R=E_{\pi_R}\left(\frac{F_aF_b}{V_RG_{ab}}\right)^2,\qquad
 \tau_R=1+\log L_R,\qquad 1\le L_R\le C R.
\]
存在固定常数 A_1,A_2>0，使每个实 R>=1 有
\[
 C_R(A)^2\le A_1\tau_R^4\mu_R(A),\qquad
 C_R(A)^2\le A_2\tau_R^6\nu_R(A).
\]
这两条允许 A 和 j 依赖独立 target pair。证明分别在真实有限测度 jX dP 与 j dP 中作 Cauchy，使用 SPL 的第一幂密度固定混合矩及 OHT1 的原核点态支配。它们不需要固定 j<=B。

若事件 A 不依赖独立 target pair，则进一步有
\[
 C_R(A)^4\le9A_2^2 L_R\tau_R^{12}P_R(A).
\]
这里先以 xi 支配 j，再对 target 求和；剩余 G_ab 与 L_R 费用均保留。j 本身可以依赖 targets。该普通概率式不适用于任意 target-dependent 交集，也不声称 L_R 是 E xi_R^2。

## 与真实高负载定位接合

真实负载逐条计入根 cut edge 的 free-hole 源，并保留外端点重复：
\[
 a_R(K)=\lambda_R^{-1}\sum_{e\in\partial_EK}F_{\mathbb Z^3\setminus K}(u_e).
\]
ULB 已证低负载部分
\[
 C_R(a_R\le\ell)\le b_R(\ell)
 =b_0\ell^2(1+\log R)^2/R.
\]
令 T_R={a_R>ell}，D_R=[C_R(whole)-b_R(ell)]_+，则
\[
 \mu_R(T_R)\ge\frac{D_R^2}{A_1\tau_R^4},\qquad
 \nu_R(T_R)\ge\frac{D_R^2}{A_2\tau_R^6},\qquad
 P_R(T_R)\ge\frac{D_R^4}{9A_2^2L_R\tau_R^{12}}.
\]
因此，假设一个实际 admissible family 有正 coalescence score floor，且 ell_R=o(sqrt R/(1+log R))，便得到相应带 tau 或 L 因子的 scaled liminf 下界。正 floor 本身尚未证明；这些式子没有给出统一正普通概率或统一正 selected mass。

反向作为充分条件，低负载项趋零且下列任一真实尾速率成立：
\[
 \tau_R^4\mu_R(T_R)\to0,\quad
 \tau_R^6\nu_R(T_R)\to0,\quad
 L_R\tau_R^{12}P_R(T_R)\to0,
\]
则 C_R(whole) 趋零。OHT1 的 recordwise 比较还给
\[
 0\le S_R(A)\le4C_R(A)/\eta^2,
\]
故相同条件使 spread score 消失。此为单向比较，没有 whole-J 上界。普通固定阈值 tightness 本身不能从本组带增长费用的不等式支付上述速率；本批也未构造否定更强定理的反例。

## 完整证明、整审与实际作者回应

完整包：[uncapped-high-load-mass-and-probability](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/uncapped-high-load-mass-and-probability/README.md)。

- 唯一新证明作者 /root；原主稿237 LF、22式、7节，native e183a0261e193d21b70e6d6659fcef0325bbf740，自初次保存后未改。
- 非作者 /root/p70_source_recovery 对整份候选、全部公式和未编号内容、八组请求及来源形成账完成单份192 LF整审，最终 native94096ab78541c5a7f694cf2564bac150868d2b9f：限所述范围 PASS，0必改、0阻断、0数学修补。
- 实际原作者 /root 在全文读取后于2026-10-13 04:54:23 UTC逐项接受，43 LF回应 native16376456fe6871e6e23a34b76026bafc2ae8b272。
- 一票来自整篇非作者审查。旧源票、纯来源准备、作者自检、逐项表和作者回应均不新增票。
- 审者私稿的 rho 可测性限定澄清与 root 转录“僅”恢复原文“仅”分别披露；首副本保留。两者均未修改候选数学。完整传输及确认记录随包保存。

主稿保留其冻结时“仍待审”的历史措辞；本报告和实际后继记录明确当前闭合过程，而不倒改历史。

## 原始目标与下一缺口

本批没有构造实际正高负载得分、真实正 jX 质量、充分的几何尾速率或正原响应 J_R。另一作者正在核查未选择原实验的几何高负载路线；其现场检查点未经本批采用，不能作为这里的来源或已闭合结论。

原题还要求固定纯幂归一化、全正实网格的唯一随机分布极限、全部 Schwartz 混合矩、同场非Gaussian性、OS与聚类、非对角平滑相关函数及包含特殊共形变换的完整 Möbius 协变。这些联合要求仍未完成；条件性质量费用不替代原问题的解答。

本批附带接收的 peer335 有限原Gram三包来源说明只作独立来源记录，不进入 UHT 证明。UMB/DQT 旧完整形成材料与真实作者回应的恢复缺口继续保留，未凭摘要重构。FLR 已独立发布，本包携带其上一实际回执的发布事实；不把 FLR 当作 UHT 前提。

## 操作边界

只写本 unit。发布必须再次读取远端 main，核对 own tree 未变化，保留其他 unit 和共享条目，并使用 expected parent 的非 force 更新。旧后台是否完全停止以及是否有未发布改动仍未知；本流程不冒称已排除。新的独立路径与并发保护避免覆盖已观察到的其他工作。

数学全部手推；本地执行器仍离线，无数学程序、无 received helper 执行和无本地 hash 宣称。GitHub native 访问当前正常，未发现可调用的缓存清理接口，也未声称已清缓存。固定提交全文回读与实际发布回执将记录真实随后发生的事实。
