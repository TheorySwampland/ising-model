# 第105批：给定原 native 硬记录后的适应性平面查询

2026-10-09 UTC。Unit **Ising 3.3.3**。原非高斯共形联合目标 **OPEN**。本批采用 [PQC 主稿](../work/native-informed-plane-queries-under-intensity-ceilings.md)和[完整非作者审查](../work/review-native-informed-plane-queries-under-intensity-ceilings.md)：PQC1–21及全部未编号证明、过限、边界 **PASS，零必修**。新作者 retained_profile_continuation；独审 review_native_initial_cost（NI）。root负责研究方向、完整阅读及发布，不增加独审票。

## 1. 结果和实质假设

即使在开始时免费给出原单 sourced current 的完整 marked odd component 几何和其中所有新自旋值，某一明确查询类仍无法把原 bulk Gaussian 源的归一化均方误差降到零。在同一既有 SQ、原 \(\delta_R\to0\) 分支，允许的总剂量可以增长为 \([\log(1/\delta_R)]^\alpha\)，任意固定 \(0<\alpha<1\)。

关键假设是每个物理点真正的、可预测的查询强度有确定上限。这个上限在给定完整自旋配置后仍由已观察历史决定；不能仅在较小的可见过滤中取条件平均后才成立。完整 transcript 包括答案、位置、时间、决策和独立随机 seed。下一节把整个 transcript 放进一个已付的真实独立记录，从而使最终下界覆盖该类所有非线性估计器。

这没有证明原 current 探索满足该上限。固定点的提问若是强制发生，就不在这条结论内；后来随意给它加一个时钟也不能补齐假设。

## 2. 原律、原速率和同一概率空间中的完整支配

保留原临界自由最近邻零场自旋、全源
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 X_R=\sum_xw_R(x)\sigma_x,\quad V_R=EX_R^2,\quad
 \delta_R=-\kappa_4(X_R)/(2V_R^2).
\]
独立采样原有序 source marks，概率为 \(w_R(a)w_R(b)G(a,b)/V_R\)，再取一个 sourced current 的完整 marked odd component \(S_w\) 和元数据 \(U\)。重复物理根保留；不给 hard set 加真空或正偶边。初始记录为 \(\mathcal H_R=\sigma(U,\sigma_{S_w})\)。

观察只在原平面 \(P=\{0\}\times\mathbb Z^2\)。取
\[
 \zeta_R(u)=e^{-|u|^2/(2R^2)},\qquad
 \Lambda_R=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|,\qquad
 q_{(0,u)}=\zeta_R(u)/\Lambda_R ,
\]
其余 \(q_i=0\)，并保留自然平面归一化 \(\Lambda_R\asymp\lambda_R/R\)。这不是 bulk 速率。

策略在任意有限物理时段 \([0,T]\) 内逐个查询，一次事件对应一个物理点，没有同时不同点的 batch。独立算法 seed 可以预先给出。给定完整自旋与过去，真实事件强度仍为已观察历史的可预测函数，并且
\[
 0\le\gamma_i(t)\le a(t)q_i,\qquad
 S=\int_0^Ta(t)\,dt<\infty ,
\]
其中 \(a\) 为确定函数。不能加入另一个不受预算约束的观察通道。

在每个固定 \(R,S\)，采样完全独立的 Poisson proposal list，强度 \(a(t)q_i\,dt\)，总均值 \(S\sum_iq_i<\infty\)。每个 proposal 有独立 uniform 标记。按实际历史以 \(\gamma_i(t)/(a(t)q_i)\) 接受 proposal，就逐步重现策略的完整记录；零分母处接受概率设零。给定完整自旋后的 next-event hazard 和生存概率证明两者的联合律相同。

知道全部 proposals、uniforms、seed、初始 hard record，以及每个曾被 proposal 命中点的真实自旋的观察者，可以重建整个策略 transcript \(\mathcal A_T\)。其 hit mask \(B_S\) 独立，且
\[
 \Pr(i\in B_S)=1-e^{-Sq_i}.
\]
给定这个 mask，其他 proposal 元数据与自旋及 \(U\) 独立。因此条件投影支配精确给
\[
 E\,E[X_R\mid\mathcal A_T]^2
 \le E\,E[X_R\mid U,\sigma_{S_w},B_S,\sigma_{B_S}]^2
 =P_{\mathcal H_R}^{\exp}(S).
\]
所有失败 flags 保留。没有把适应性选出来的集合单独条件化后，假装其后验还是未改的自由 Ising 律。

## 3. 已付的独立记录比较与定量延拓

[第104批 EGC](continuation-erasure-gaussian-native-comparison-2026-10-09.md)对这个独立支配记录给
\[
 P_{\mathcal H_R}^{\exp}(S)
 \le P_{\mathcal H_R}^{G}(S)+A_R(S\eta_R+S^2B_R),
\]
其中原 \(A_R/V_R\le1\)、\(\eta_R\le2\lambda_R^2/V_R\le C/R\)，以及
\[
 B_R\le C R\log(2+R)/\lambda_R .
\]
EGC 只应用到独立 proposal mask；其 mixed Gaussian/hard 生成元绝不改成适应性记录的生成元。

MNP 的原 auxiliary positive source \(a_R=w_R+BR\zeta_R1_P\) 给两份等质量的非负有限谱/占据测度，质量 \(m_R=V_{a_R}/V_R\in[1,C]\)。将它们除以 \(m_R\)，直接应用 NDT 已证的非负角多项式 Laplace 逼近，再乘回，得到
\[
 \sup_{s\le S}g_a(s),\ \sup_{s\le S}g_w(s)
 \le C\sqrt{(1+S)/N}+C7^N\delta_R^{1/68},\qquad N\ge2 .
\]
NDT拥有该构造性模量，MNP拥有 auxiliary source 的小时间预算和点时刻 native 比较；本稿没有新增分析延拓速率假设。谱零原子也未被删除。

写 \(D_w=(P_R^G-P_R^{\rm lin})/V_R\)，则 \(D_w\le g_w\)。MNP在固定时刻的实际 pin covariance 非负性给
\[
 J_w(s)/V_R\le J_a(s)/V_R
       \le C\delta_R^{1/17}+g_a(s).
\]
这里用点时刻比较，所以没有插入 MNP 的另一个 \(E\sup_s\) 过程不等式的 \(T^2\) 系数。原 native law 与 \(V_R\) 贯穿每个差值。

令
\[
 N_R=\left\lfloor\frac{\log(1/\delta_R)}{136\log7}\right\rfloor .
\]
只在 \(N_R\ge2\) 时使用此估计；其他半径保留有限剂量比较和普通风险界。\(7^{N_R}\delta_R^{1/68}\le7^{-N_R}\) 由这个具体整数选择支付，不作未量化的慢对角选择。

## 4. 完整后验风险下界

记 \(P_R^{\rm plane}\) 为 \(X_R\) 投影到所有平面自旋的闭实线性张成所解释的能量。每个 Gaussian 线性估计器的自旋信号方差之外，还要承担独立噪声方差，所以 \(P_R^{\rm lin}(s)\le P_R^{\rm plane}\)。只有把前述 nonlinear/native 误差真正付完，才能把这个线性关系用到任意策略的完整后验风险：
\[
 \frac{E(X_R-E[X_R\mid\mathcal A_T])^2}{V_R}
 \ge 1-\frac{P_R^{\rm plane}}{V_R}
 -C\!\left[
 \delta_R^{1/17}+\sqrt{\frac{1+S}{N_R}}+7^{-N_R}
 +\frac SR+\frac{S^2R\log(2+R)}{\lambda_R}
 \right].
\]
常数在所述 SQ 上与策略、seed、物理时段和包络形状无关；它们只通过 \(S\) 进入。

原零场负四阶核逐项非负，全重合物理指标项为2，因此
\[
 \delta_R\ge\frac{\sum_xw_R(x)^4}{V_R^2}\ge cR^{-7}.
\]
这里仅使用原 Gaussian 源的 \(\sum w_R^4\asymp R^3\) 及 \(V_R\le CR^5\)，是继承的弱有限尺度估计，不是新的正 Binder 常数。它保证 \(\delta_R>0\) 和 \(N_R\le C\log(2+R)\)。

在同 SQ、原 \(\delta_R\to0\) 分支上，\(S_R=N_R^\alpha\)、\(0<\alpha<1\)，或更一般确定非负 \(S_R=o(N_R)\)，使全部误差趋零。例如最后一项至多 \(CR^{-1/2}[\log(2+R)]^{2\alpha+1}\)。已有 MPC5 的原微观完整 hard-linear 平面余量
\[
 1-P_R^{\rm plane}/V_R\ge c_{\rm pl}>0
\]
遂给出
\[
 \liminf_{\substack{R\to\infty\\R\in{\rm same\ SQ},\ \delta_R\to0}}
 \inf_{\text{所述强度上限与总剂量 }S_R\text{ 的策略}}
 \frac{E(X_R-E[X_R\mid\mathcal A_{T_R}])^2}{V_R}
 \ge c_{\rm pl}>0 .
\]
该下界包括所有非线性估计器，并已经免费给予完整 native hard record。它既没有证明假设分支存在，也没有与该分支构成矛盾。

## 5. 完整过限与下一处真正缺口

每个固定 \(R\) 的完整 proposal list 几乎必然有限。截到观察窗口 \(I\) 时，出现窗口外 proposal 的概率至多 \(S\sum_{i\notin I}q_i\to0\)；没有这种 proposal 时，两边策略 transcript 完全相同，包括使用完整初始 native 值的决策。固定 \(R\) 下 \(|X_R|\le W_R\)，因此风险和源尾都能先完成。EGC/MNP/NDT自己的真正 free outer、完整 native/source/observer 过限先行，具体 SQ增长剂量最后插入，不需要改变初始 hard record 的策略极限定理。

另一方面 \(S_R/\Lambda_R\to0\)，所以独立支配记录在每个指定平面点的命中概率趋零。若下一步必须查询某个由历史选出的新点，或有同时大批查询，不能仅凭这些点的边际次数事后声明 PQC 假设成立。把真实必要探索接入这种预算，或支付一个能够容纳集中查询的新预算，仍是实际原模型问题。

本批不提供 positive native capture/capacity、不控制实际 current/NS 的查询强度和后期 response 权重、不推广到增长平面数或完整硬平面的非线性余量。原幅度和非高斯性、固定纯幂的全网格唯一分布与全部矩、指定 OS/聚类、分离光滑核和完整 Möbius/SCT联合目标继续开放。

## 6. 完整审查与存档

root 完整阅读新 main222、author metadata239、review85、review metadata382，共928LF，于03:50:20 UTC记录；联合输出曾截断的 review 开头已另全文重显 LF1–16。NI新读 NDT364、NDTR160、MPC238、MPCR122共884LF，另选 MNP270、MNPR95共365LF；其刚完成的 EGC/MNP/NA/NP读取按实际历史保留。作者同样区分新读、旧完整读和选读。MPC由NI原先证明、UPF/FPG由本稿作者参与的历史均披露，不增加祖先独审票。

[精确四原串](../input/predictable-plane-query-intake/frozen-manuscripts.json)、[分角色来源账](../input/predictable-plane-query-intake/source-identities.json)、[采用审计](../input/predictable-plane-query-source-audit.md)和[第104批真实发布回执](../input/publication-batch104.json)保留所有实际事件。EGC在本稿历史冻结时的原始状态不回写；本批来源账另记录它后来已经在第104批发表。canonical只加两LF导航，三导航文件只作插入，所有同unit并行研究和peer原叶子保留。
