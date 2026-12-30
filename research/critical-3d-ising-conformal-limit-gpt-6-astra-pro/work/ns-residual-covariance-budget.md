# P17：NS 原始残图的精确 source 方差预算与 port 下界边界

2026-10-08，Ising 3.3.1。本批接续 [P17 group comparison](stopped-source-hit-comparison.md) GP1–GP36。继承结果的只读基线统一为 [82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04](https://github.com/TheorySwampland/ising-model/tree/82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04/research)。各 unit 的结论按其假设、证明和来源使用。

本稿将已有的完整分量分解、accepted packing 与精确 B2/B4 exchange 组合到 NS 实际查询边删除后的 covariance。完整 physical marked-union 恒等式由这些已署名输入重新构造；不对该恒等式作历史优先权声明。新的研究作用是给真实 NS 残图一个原始 source 法律下的定量预算，并明确剩余的随机 port 捕获缺口。原始 O1–O5 均未完成。

## 1. 结果

在原始两条独立 sourced currents、两次相同非负 source `w` 的 `G` 加权有序端点实验中，令 `K^phys` 是两组物理 marks 所在完整 positive-union components 的并：meeting 时一个，nonmeeting 时两个。另令 `Q_w^aug` 为一条 sourced 加一条 vacuum current 的完整 marked component 法律，

\[
V=\langle M_w^2\rangle_G,\quad
D=-\kappa_{4,G}(M_w),\quad
\delta=D/(2V^2),\quad
\ell_K=1-\frac{V_w(G\setminus K)}V,\quad
s_2=E_{Q_w^{\rm aug}}\ell_K^2.
\tag{RC1}
\]

所有删除均保留原有 surviving source 与 couplings。精确有限图恒等式是

\[
\boxed{
E_{\rm phys}\left[1-\frac{V_w(G\setminus K^{\rm phys})}V\right]
=2\delta-s_2.
}
\tag{RC2}
\]

等价地，

\[
\boxed{
E_{\rm phys}\frac{V_w(G\setminus K^{\rm phys})}V
=E_{Q_w^{\rm aug}}\left(\frac{V_w(G\setminus K)}V\right)^2.
}
\tag{RC3}
\]

NS 的真实查询边集 `F` 满足每条边触及 exposed marked core，而该 core 包含于 `K^phys`。因此对 `H=G\setminus F`（删边，保留全部顶点）有逐记录 entrywise 比较

\[
G_H(x,y)\ge G_{G\setminus K^{\rm phys}}(x,y),
\]

右侧在被删顶点上延为零。由此

\[
\boxed{
0\le E_{\rm NS}\left[1-\frac{V_w(H)}V\right]
\le2\delta-s_2\le2\delta-\delta^2.
}
\tag{RC4}
\]

最后一步只用 `E_Q ell_K=delta` 与 Jensen。这里 `E_NS` 是原始 pair-pair source 法律和 NS padding 的未条件化期望，没有 `1/delta`。本结论无需确定删图的第四 cumulant 单调性，也无需第六 cumulant 的符号；甚至无需 annealed contraction 的不等式部分。它使用其更基础的精确活动 exchange。

## 2. 完整活动与原始 normalizer

设 `G` 为有限自由边界、零场、有限非负 pair couplings 的图。`Z_U` 为 vacuum current partition，`W_U=Z_U^2`；空图 partition 为一。`B_{2,w}(S)` 是在 induced `G[S]` 上，一条 `a triangle b` sourced current 加一条 vacuum current、其 union connected on all S 的 raw 权重，乘有序端点权重 `w_a w_b` 后求和。`B_{4,w}(S)` 则是两条 sourced currents、四个有序端点乘 `w_a w_b w_c w_d` 的相同 connected 活动。单点按 connected 处理；重复 physical marks 只在 parity 中抵消，仍留在源权重及分量事件中。

完整分量分解与四点 switching 给

\[
Q_w^{\rm aug}(K)
=\frac{B_{2,w}(K)W_{G\setminus K}}{V W_G},
\qquad
D_w(U)=\frac2{W_U}\sum_{\varnothing\ne S\subseteq U}
B_{4,w}(S)W_{U\setminus S}.
\tag{RC5}
\]

当前 source `w` 限制在相应 induced graph 上。活动中没有 ambient variance 或 endpoint correlation 的隐藏分母。后者在原始 `w_a w_b G_G(a,b)/V` 的 source 选择与 sourced-current normalizer 之间完全相消。

令 `P_phys` 先独立选择两组上述有序端点，再取各自原始 sourced current。其 physical meeting event `E4` 满足 `P_phys(E4)=delta`。两组 current boundaries 的颜色次序固定，交换第二个分量内部的两种颜色不改变 `B2`。

### Nonmeeting 分支

若两个完整 marked union components 是不交非空 `K,L`，所有跨越这些分量的 current counts 均为零，两个外部 currents 均为 vacuum。于是实际未归一化 joint law 是

\[
P_{\rm phys}(K_1=K,K_2=L,E_4^c)
=\nu_2(K,L)
=\frac{B_{2,w}(K)B_{2,w}(L)W_{G\setminus(K\cup L)}}{V^2W_G}.
\tag{RC6}
\]

这是 accepted packing 的原始 subprobability，质量 `1-delta`，不是 conditional-on-nonmeeting probability，也不是两个独立 augmented components 条件为 disjoint。

令 `a_K=V_w(G\setminus K)/V=1-ell_K`，并定义

\[
e_1=\frac{E_{Q_w^{\rm aug}}D_w(G\setminus K)}{2V^2}.
\tag{RC7}
\]

把 RC6 按第一次 augmented deletion 分解，第二次使用真实残图的一步 switching 方差损失 `D_w(G\K)/(2V_w(G\K))`，得到

\[
\begin{aligned}
L_2&:=E_{\rm phys}\left[1-\frac{V_w(G\setminus K^{\rm phys})}V;E_4^c\right]\\
&=E_{Q_w^{\rm aug}}
\left[a_K\ell_K+\frac{D_w(G\setminus K)}{2V^2}\right]\\
&=\delta-s_2+e_1.
\end{aligned}
\tag{RC8}
\]

若第一次后 source 灭绝，`a_K=0`、残图第四 defect 为零，该表达式仍为零，不需定义第二次 normalized law。

### Meeting 分支

此时 `K^phys=S` 是一个包含全部四个 formal marks 的完整 union component。其原始未归一化 law 为

\[
P_{\rm phys}(K^{\rm phys}=S,E_4)
=\frac{B_{4,w}(S)W_{G\setminus S}}{V^2W_G}.
\tag{RC9}
\]

无需先定义 conditioned quartic law。其质量由 RC5 为 `delta`。精确 annealed exchange（见下节来源）给

\[
E_{Q_w^{\rm aug}}D_w(G\setminus K)
=\frac2{V W_G}\sum_S B_{4,w}(S)V_w(G\setminus S)W_{G\setminus S}.
\tag{RC10}
\]

因此在 meeting 分支中，保留下来的 source 方差比例的未归一化均值恰为 `e1`，损失为

\[
E_{\rm phys}\left[1-\frac{V_w(G\setminus K^{\rm phys})}V;E_4\right]
=\delta-e_1.
\tag{RC11}
\]

RC8 与 RC11 相加，`e1` 精确抵消，证明 RC2。不能把 meeting 分支仅粗略支付为 `delta` 后遗漏这次抵消。

### RC10 的完整有限重建

将 RC5 的 quartic expansion 代入 `E_Q D(G\K)`，剩余 partition 抵消，得到

\[
\frac2{V W_G}\sum_{K\cap S=\varnothing}
B_{2,w}(K)B_{4,w}(S)W_{G\setminus(K\cup S)}.
\]

交换有限非负的 `K,S` 和；对固定 `S`，`K` 内和为
`V_w(G\S) W_{G\S}`，正是一次完整 component 分解。这个推导证明 RC10。若再用 `V_w(G\S)<=V`，便得到已存在的 annealed `E_Q D_rem<=D`；RC2 本身不需要这一步不等式。

## 3. NS 原始 query 图的比较

NS 的 stopping record `alpha=(a,b,c,d,F,eta1,eta2)` 含每条 queried edge 上两种 parity 的零与非零值。NS8 证明每个 query origin 均属于最终 exposed marked union core `A_alpha`，所以

\[
F\subseteq\{e:e\cap A_\alpha\ne\varnothing\}.
\tag{RC12}
\]

每条 exposed positive parity edge 都属于原始两 currents 的正 support，且 exposed core 的每个分量有物理 mark；因此 `A_alpha subset K^phys`。在 `G\K^phys` 的 induced graph 中没有任何 queried edge。它是实际 edge-deleted `H=G\F` 的 induced 子图。对保留坐标用 GKS，对删除坐标用零延拓，即得 RC4 前的 entrywise 比较。

独立 queried double-even padding 改变 ports 和 already-joined branch，但不改变 `F` 或 `H`。以上不等式可以在完整 original current law 中证明后对 `(alpha,xi)` 取条件期望；原始 `P_phys` 的 support 由 NS11 精确重建。没有将未来 `K^phys` 用作可执行 port 选择，`K^phys` 只作为证明中的支配 deleted set。

## 4. 宏观确定 block covariance 的实际残图保留

令 `f,g` 为确定 probe，满足 `|f_x|<=c_f w_x`、`|g_x|<=c_g w_x`。由于每个条目 `G_G-G_H` 非负，逐记录有

\[
|f^T(G_G-G_H)g|
\le c_fc_g\,w^T(G_G-G_H)w.
\]

故

\[
\boxed{
E_{\rm NS}|C_G(f,g)-C_H(f,g)|
\le c_fc_g V(2\delta-s_2)
\le c_fc_g V(2\delta-\delta^2).
}
\tag{RC13}
\]

这里不声称 `G_G-G_H` 每个记录均为 PSD。取 `f=g` 时左边仍是实际 scalar difference 的绝对值；对有符号 probe，它的未取绝对值差可为负。

设在选定尺度中，非负确定 block probes 满足

\[
C_G(f,g)\ge c_*V,\qquad
V_G(f)\le C_fV,\quad V_G(g)\le C_gV.
\tag{RC14}
\]

令 `Omega_good={C_H(f,g)>=c_*V/2}`。Markov 和 RC13 给

\[
P_{\rm NS}(\Omega_{\rm good}^c)
\le\frac{2c_fc_g}{c_*}(2\delta-s_2),
\qquad
\operatorname{Corr}_H(M_f,M_g)^2
\ge\frac{c_*^2}{4C_fC_g}\quad\text{on }\Omega_{\rm good}.
\tag{RC15}
\]

此处用 `V_H(f)<=V_G(f)`、`V_H(g)<=V_G(g)`，对非负 probe 成立。

### 4.1 GP 的确定 critical blocks 与原始 Gaussian normalizer

RC14 要求 covariance 相对同一原始 `V` 的下界；仅有相关系数为正不足以直接引用它。这里把 GP30–GP33 的实际尺度与该 normalizer 对齐。

固定非零非负 compact smooth profiles `f_i,f_j`，令

\[
W(u)=e^{-|u|_2^2/2},\quad w_L(x)=W(x/L),\quad
p_W=\sum_{z\in\mathbb Z^3}\sup_{u\in z+[0,1]^3}W(u)<\infty,
\quad c_i=\sup_u f_i(u)/W(u)<\infty.
\tag{RC15a}
\]

`c_j` 同理。选择固定 dyadic integer `K>=4`，大于这些 supports 并集的 l1 diameter；取 GP30 的 regular radii `R=KL`，其中 `L` 为足够大的 dyadic integer。记 `chi_R=sum_{x in Lambda_R}G(x)`，`a_i=(1/2) integral f_i>0`。GP32 给
`C_G(f_{i,L},f_{j,L})>=a_* K^{-3}a_i a_j L^3 chi_R`。

在边长 L 的格点方块上，原始 block-spin variance `s_L^2<=L^3 chi_R`。把 Gaussian source 分割为这些方块，逐块用系数 supremum 与相关非负，再用 L2 三角不等式，得到 `sqrt(V_{w_L})<=p_W s_L`。因此

\[
\begin{split}
V_{w_L}&\le p_W^2L^3\chi_R,\\
C_G(f_{i,L},f_{j,L})&\ge c_*V_{w_L},\qquad
c_*=a_*K^{-3}a_i a_j/p_W^2>0,\\
f_{i,L}&\le c_iw_L,\qquad
V_G(f_{i,L})\le c_i^2V_{w_L},
\end{split}
\tag{RC15b}
\]

最后一行对 j 同样成立。这完整验证 RC14 的 `c_f=c_i,c_g=c_j,C_f=c_i^2,C_g=c_j^2`，常数只依赖固定 profiles、K 与 GP 的 regularity constants。无限 Gaussian 的有限截断、外盒与残图期望由 §8 按固定 L 顺序处理。

因此，在**同一 regular L 集合**上，若考虑 `delta_{w_L}->0` 的分支，RC15 将正 bulk covariance 转移到真实 NS `H` 的大概率事件，其中 residual correlation 至少为 `c_*/(2c_ic_j)>0`。不能把该 regular 集合与任意预先指定 vanishing subsequence 的交集默认为无穷；此处没有消除该尺度量词。

这解决的是 bulk covariance 的删边费用。RC15 中的确定 block supports 不等于随机 `T_-`,`T_+`，也不保证被查询边切断后的 ports 对这些 block 有正投影能量。

## 5. 一个最小、精确的 bulk-to-port 捕获损失式

在每个固定有限 `H`，令 `A,B` 为不交 ports，`f,g>=0` 为非零确定 block profiles。记 `P_A^+` 为 `L2(mu_H)` 中向闭凸锥
`{M_a:a>=0, support(a) subset A}` 的 metric projection；`P_B^+` 类似。有限 spin Gram 正定保证闭性和唯一性。

设

\[
d_A^+(f)=\frac{\|M_f-P_A^+M_f\|_2^2}{V_H(f)},\qquad
d_B^+(g)=\frac{\|M_g-P_B^+M_g\|_2^2}{V_H(g)}.
\tag{RC16}
\]

锥中含零，且允许沿投影的正倍数方向变分，故投影 `Y_A=P_A^+ M_f` 满足 `<M_f-Y_A,Y_A>=0`，从而 `||Y_A||<=||M_f||`，同理对 B。将
`<M_f,M_g>-<Y_A,Y_B>` 分为 `(M_f-Y_A,M_g)` 与 `(Y_A,M_g-Y_B)`，Cauchy–Schwarz 给

\[
\boxed{
r_+(H;A,B)\ge
\left(\operatorname{Corr}_H(M_f,M_g)
-\sqrt{d_A^+(f)}-\sqrt{d_B^+(g)}\right)_+^2.
}
\tag{RC17}
\]

若任一投影为零且右侧为零，按零下界处理；若右侧为正，两个投影均非零，均为合法 nonnegative port sources。其方差不超过对应原 probe 方差，所以归一化的 `r+` 下界如式。因 `r+<=eta_lin<=eta_pred`，RC17 可直接接 GP26，且没有假设 inverse Gram 的系数为正。

RC17 是保留了完整 capture cost 的有限定理；RC4/RC13 没有控制 RC16。以下实际 original-NS family 给出明确边界，不能把这些费用置零。

## 6. 原始 NS dimer 负控

取 N 个互不相连、完全相同的铁磁 dimer，每条边 `t=tanh J in (0,1)`，全部 `2N` 顶点 source `w=1`。左端点集合为 `A_bulk`，右端点集合为 `B_bulk`。每个 dimer 的 `X_i=sigma_left+sigma_right` 有

\[
EX_i^2=2(1+t),\quad EX_i^4=8(1+t),\quad
-\kappa_4(X_i)=4(1+t)(1+3t).
\]

独立和给

\[
V=2N(1+t),\qquad
\delta=\frac{1+3t}{2N(1+t)},\qquad
V(M_{A_{\rm bulk}})=V(M_{B_{\rm bulk}})=N,
\quad \operatorname{Corr}(M_{A_{\rm bulk}},M_{B_{\rm bulk}})=t.
\tag{RC18}
\]

同一 dimer 内有序 source-pair 的总 `G` 权重为 `2(1+t)`，不同 dimer 的端点 correlation 为零。故每一次原始有序 pair 先均匀选一个 dimer，两 pair 独立选中不同 dimer 的概率 `1-1/N`。该分支的物理组永不连；NS 的真实 H 和 padding 也不能增加原图不存在的跨 dimer 边。因此三个 GP21 port statistics 均为零，不论同一 pair 的两个物理端点是否重复。

若两个端点不同，dimer 上 sourced current 的唯一 parity edge 必为奇，NS 最多查询这一条边，balance 后停止；若 pair 重复，其 parity source 为空，只有这一 pair 时不会触发查询。若两 pair 均重复，NS 立即停，`F=empty`；位于同一顶点时 already joined，位于同一 dimer 的不同端点时 H 保留原边，port statistics 为 `t^2`；位于不同 dimer 时仍为零。若两 pair 选同一 dimer 且至少一个不重复，NS 只查询该 dimer 唯一边；正 parity edge 已将两组物理 marks 连在同一 dimer，按 GP 定义三个统计均为一。

因此严格有

\[
E_{\rm NS}\eta_{\rm lin},\quad E_{\rm NS}\eta_{\rm pred},\quad
E_{\rm NS}r_+\le\frac1N\longrightarrow0.
\tag{RC19}
\]

其实三者相同，且可再算出等于 `delta`：条件同一 dimer 时，两个 source-pair 均 diagonal 且位于两个不同端点的概率为 `1/[2(1+t)^2]`，其统计 `t^2`，其他情形统计一；条件均 diagonal 且同端点者 already joined。于是该条件平均为
`1-(1-t^2)/(2(1+t)^2)=(1+3t)/(2(1+t))`，除 N 即 RC18 的 delta。

任意 NS record 最多删除两条 dimer 边，顶点全部保留。每删一条，原 source variance 减少 `2t`。若实际删除 m 条（`0<=m<=2`），则

\[
\ell_H=\frac{mt}{N(1+t)}\le\frac{2t}{N(1+t)},\qquad
\operatorname{Corr}_H(M_{A_{\rm bulk}},M_{B_{\rm bulk}})
=t(1-m/N)\ge t(1-2/N).
\tag{RC20}
\]

在实际 `H` 上，未删的 dimer 仍彼此独立，删边的两端成为独立自旋。因此还有精确的确定 bulk 预测与 hit 公式

\[
\frac{e_{M_{B_{\rm bulk}}}(A_{\rm bulk};H)}{V_H(M_{B_{\rm bulk}})}
=t^2(1-m/N),\qquad
P_H^{00}(A_{\rm bulk}\leftrightarrow B_{\rm bulk})
=1-(1-t^2)^{N-m}.
\tag{RC20a}
\]

第一个等式来自每个未删 dimer 中 `E[sigma_R|sigma_L]=t sigma_L`，删边 dimer 的条件均值为零；第二个等式来自各条未删边独立的 double-vacuum occupation probability `t^2`。原图对应 `m=0`。因此，**actual NS bulk covariance retention、正 bulk correlation 与正 bulk nonlinear prediction，甚至实际残图整个 bulk 间 vacuum hit 趋于一，仍可与随机 port energy 趋零同时成立**。这是否定仅用这些 graph-uniform 前提的桥；不是 connected critical cubic lattice 的反例，也没有 macroscopic separated smooth continuum blocks 的几何。

## 7. 当前三条路线的逻辑关系

[ordinary-fold](ordinary-fold-connector-defect-interface.md) OF1–19 的 `Gamma` 使用正 boundary rung 的同一原始 reflection fold、allocation conditional FKG 和一个共同 deterministic reveal past；其 `delta>=4b_beta Gamma` 只有单向。NS 的 parity record 和 actual edge-deleted H 不具有该 allocation law，本稿的 bulk retention 没有把 RC16 的 capture cost 改写为 ordinary-fold Gamma。

原始 [count-entropy challenger](contact-count-entropy-reduction.md) 的 `H_dense` 使用 bulk source component count 的未归一化 pushforward，以原始 plane count law `q_k` 为 denominator。即使其尚未证的 sublogarithmic rate 成立，已证后果是其指定全平面 clearing / reflected linear recovery；它不把完整平面变成 NS ports，也不支付 RC16。

[EC](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/erasure-complete-small-strength-batch14.md) / [EL](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/erasure-binder-lower-reconstruction-batch14.md) 已分别完整读：EC8–9 与 EL21–22 在同一 SQ source/mask 上给任意小正强度的完整 erasure characterization，EL 的有效 lower signal 为 `c delta^2`。它需要独立 positive same-experiment gain，既不能从 bulk linear correlation 推出，也不提供随机 port 的 nonnegative cone capture。

因此当前得到的是一个真正的 actual residual-graph 定量定理 RC2–RC15。它缩小了缺口：在 defect-vanishing 分支上，未付费的对象不再是整个 macroscopic bulk covariance 的 NS 删除损失，而是随机 port 对这些 bulk 方向的具体捕获能力（或另一种直接 port correlation 下界）。dimer family 显示该区别必须保留。

## 8. 有限源、真实外盒与完整 Gaussian source

**固定有限源的外盒通过。** 先在每个真实有限自由外盒上使用 RC2–RC4，始终使用该外盒的原始 V 与 delta。固定有限源的二、四点自旋矩通过自由外盒 exhaustion 收敛，故即使不构造无限随机残图，也立即有

\[
\limsup_{\Lambda\uparrow\mathbb Z^3}
E_{{\rm NS},\Lambda}\left[1-\frac{V_{w,\Lambda}(H)}{V_{w,\Lambda}}\right]
\le2\delta_{w,\infty}-\delta_{w,\infty}^2.
\tag{RC21}
\]

若要把左侧识别为原始无限 NS record 的期望，使用 [NS §6](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md) 已采用的 fixed-source localization，亦见 [P17 GP 的 fixed-scale passage](stopped-source-hit-comparison.md)。该输入使完整 marked current records 几乎必然有限，并在真实自由外盒下以 total variation 收敛，保留两色 parity 与零 crossing counts。NS stopping record 是这些有限记录的函数。固定有限 F 后，删边自旋法则相对原始法则的密度正比于 `exp(-sum_{e in F}J_e sigma_e)`，有界且严格正，故真实残图的有限局部矩收敛。先限制到有限个 stopping records，再用损失在 `[0,1]` 的界，即可通过 RC4；没有要求 growing-source localization 的一致率。若同时采用同一个 fixed-source localization 对辅助 `Q_w^aug` 的结论，完全相同的有限记录论证也通过 s2，因而保留 RC2 的精确项。RC21 不依赖先识别这个额外的右侧随机法则。

固定的有限 vertex deletion 也通过：在 locally finite lattice 上先删除其有限条 incident edges，再限制自旋坐标。这覆盖 RC2–RC3 中的真实 induced graph。不同 source scales 的极限不在此步骤交换。

**固定完整可和源的 cutoff。** 令 `w>=0` 可和且非零，`w^(M)` 为它在有限 source box 内的截断。写 `m=||w||_1`、`r_M=||w-w^(M)||_1`。对任意 edge 或 vertex deleted graph D，相关条目绝对值至多一，故一致有

\[
\begin{split}
|V_w(D)-V_{w^{(M)}}(D)|&\le2mr_M,\\
\left|\left(1-\frac{V_w(D)}{V_w}\right)
-\left(1-\frac{V_{w^{(M)}}(D)}{V_{w^{(M)}}}\right)\right|
&\le\frac{4mr_M}{V_w}\longrightarrow0.
\end{split}
\tag{RC22}
\]

第二行在 `V_{w^(M)}>0` 时使用 `V_{w^(M)}(D)<=V_{w^(M)}`，把 numerator difference 与原始 denominator difference 分开；该界对 D 完全一致。源截断因此同时控制 **law 和 loss functional**，不能只引用 endpoint total variation。

同一无限原图上的两次原始 pair law 的精确 total-variation 距离为 `1-(V_{w^(M)}/V_w)^2`；一次 pair 的距离为 `1-V_{w^(M)}/V_w`。这是把四个或两个 marks 限于 cutoff box 后再归一化的结果。给定 marks 的 current、NS 与 padding kernels 不依赖源系数，故相同 TV 界适用于完整记录。结合 RC22 和损失的 `[0,1]` 界，所有期望通过；对 s2 再用 `|x^2-y^2|<=2|x-y|`。此外 `|M_w-M_{w^(M)}|<=r_M` 与 `|M_w|<=m` 使每个固定矩一致收敛，因而 V、D、delta 也通过。

原始 Gaussian `w_L(x)=exp(-|x|_2^2/(2L^2))` 在每个固定 real L 可和，因此先取有限 source cutoff、真实 free outer limit，再在同一固定 L 移除 cutoff，便得到完整 source 的 RC4 与 RC13。对于 §4.1 的 compact block probes，source cutoff 取大到含其 supports 后，envelope 始终由同一个 Gaussian 及固定 `c_i` 支配。最后才允许 L 增长或取 GP 的 regular scales。未引入 pure-power normalizer、SQ 条件化或 collision 条件化。

## 9. 已有公式的有界范围检索与归属

本次先检索 own 的 deletion / physical / native 路径及 peer 的 native / deletion 路径中与 physical marked union、variance loss、`2 delta - delta^2` 相关的公式，再读取下表的数学范围。范围固定在 82493f8，未为确认优先权追逐更新的 main，也不声称穷尽仓库或文献。

| 已有文件与实际读取范围 | 已有结论及与 RC2 的区别 |
|---|---|
| [two-source deletion stability](two-source-deletion-stability.md)，全文 (1)–(15) 及证明 | 对一条 `Q_u^aug` 分量删除给混合 source 损失 `epsilon_(u,v)=D(u,u,v,v)/(2V_uV_v)` 和 field coupling；`u=v` 时均值为 delta。没有将两条物理 sourced currents 的完整 marked union 识别为该单分量。 |
| [physical IIC interface](physical-iic-deficit-interface.md)，全文 PI1–PI27 | PI12–PI17 给原始 physical nonmeeting 与一个 augmented complement 的 exact transfer，特别 `E_Q ell=delta`；这提供本稿的一步输入，而非任意新增独立真空的权限。 |
| [source-averaged transfer](source-averaged-current-transfer.md)，§§1–5；[sequential packing](sequential-source-packing.md)，§§1–5 | 已有 complete B2 activity、原始 nonmeeting ν2，以及 ν2 的精确 loss integrand；本稿 RC6 与 RC8 继承这些公式。旧 packing 上界不是本稿的前提。 |
| [annealed defect deletion](../../critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion.md)，全文 (1)–(23)，含 (8a) | B2/B4 完整分量分解与 (7)–(10) 的 exact exchange 已给出 meeting branch 所需全部活动代数。RC10 在 §2 完整重建其 equality。 |
| [visited deletion loss](../../critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss.md)，全文 (1)–(17)，含 (8a)、(15a) | (10) 已给 `E_Q[ell Z]=2delta-E_Q sum_x nu_x(1-r_x)^2`，并有 `2delta-delta^2` 上界；其 law 是 size-biased 单 augmented component，不是 physical pair-pair union。其 plateau / Gaussian profile bounds 没有成为 NS port capture 的证明。 |
| [native prediction kernel](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-prediction-hit-kernel.md)，NP1–NP16 的完整证明；原始 [native/augmented comparison](../../critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md) 的对应定理范围 | NP13 由 full-record avoidance 比较得到 `theta_na<=2delta-delta^2`；涉及一个 native odd component 与独立 full-domain augmented component，不是 RC2 的 source 法律。 |

上述读取范围中未见 RC2 按本稿的完整 physical-union expectation 形式陈述。这个有界检索不支持历史首创断言。贡献表述限于：**从已归属的 B2/B4 exchange 重建 exact marked-union identity，并组合到真实 NS 查询边残图及其 bulk covariance。** 相同的二次上界在已有不同法律中出现，不能仅凭常数变化把它们计作新工作。

## 10. 完整输入范围与有限检查

所有继承文件均按本稿开头的不可变 [82493f8 snapshot](https://github.com/TheorySwampland/ising-model/tree/82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04/research) 读取。相对链接方便当前仓库导航；本批同时撰写的 GP 属于同一个 P17 批次，不能标为该旧 snapshot 的文件内容。§9 已逐项区分一组 prior-art 的完整与部分范围；本节记录其余采用范围。

- [annealed defect deletion](../../critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion.md)：全文 (1)–(23)，含 (8a)，完整读并重建；RC5/RC10 用 (3)–(10)，RC8 对应 (18)–(21)。同目录 [review](../../critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion-review.md) 全文读取，review 标签本身未作为证明。
- [deletion variance clock](deletion-variance-clock.md)：§§1–4 及其 (3)–(8) 的 activity contraction / replica 关系；[clock review](review-deletion-variance-clock.md) 读至 §6/R15。未声称重审完整 lifetime extension。本稿最终采用的是已重建的 exact exchange。
- [replica deletion iteration](replica-deletion-iteration.md)：本次 §§1–4 与 (1)–(21)；旧 κ6 sign-only 常数只用于探索，最终 RC2–RC4 不需要它。
- [NS](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md)：NS1–20 和 §6 fixed-source passage；核心依赖 NS3、NS6、NS8、NS11–12。[FH](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-first-hit-prediction-cost-batch15.md) 前五节与 P17 [GP](stopped-source-hit-comparison.md) 完整稿另读。此处没有重新审阅 NS localization 所引用的全部 primary proofs；采用范围按 §8 明确保留。
- [ordinary fold](ordinary-fold-connector-defect-interface.md) OF1–19 全文；[count entropy](contact-count-entropy-reduction.md) C1–C16 全文；[ENTRY](../ENTRY.md) 与 current status 的 active-route 部分。
- [EC](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/erasure-complete-small-strength-batch14.md) EC1–32 全文、[EL](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/erasure-binder-lower-reconstruction-batch14.md) EL1–22 全文。其 primary DSS 没有在本轮重读原始证明，应用边界已在 intake 中区分。
- [annealed response operator](annealed-deletion-response-operator.md) §§1–3、[native hole neutrality](defect-controlled-native-hole-neutrality.md) 全文、[parity core comparison](parity-core-source-comparison.md) 全文用于区别 augmentation / native / NS 的法律，未将随机 hole law 混用。

独立 proof review 重建了 RC2 的两个原始分支、NS8 的所有查询边和重复源、源灭绝与 fixed-scale passage。另作三图的精确有限诊断：单点重复 marks、非均匀 source 的单边、含隐藏零源顶点的非均匀四环。既独立求和原始 ordered source / full support joint law，又从每边完整整数 current 的五个 exact parity/support 类重放 NS4。检查包括 ν2 的全部非 meeting joint masses、meeting retained variance、RC2–RC3、实际查询边 incidence、逐记录 `V_phys<=V_H<=V`、空查询与 double-zero query 分支。三个 dimer 尺寸另由精确 endpoint 枚举核验 RC19 的三统计均值等于 delta。有限检查使用 Fraction 算术，没有 current occupation 截断；它们校准公式与实现，不替代 §§1–3 的任意有限图证明。
