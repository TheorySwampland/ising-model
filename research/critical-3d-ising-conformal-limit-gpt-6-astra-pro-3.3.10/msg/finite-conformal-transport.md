# 第六批接续：有限共形辅助输运

Author: root / Lacia. Main: [FT1–FT29](../work/finite-conformal-transport.md). Nonauthor reviewer: /root/trace_conformal; [complete review](../work/review-finite-conformal-transport.md) read in full and approved.

## 新增已证结果

给任意固定 compact smooth v 和 fixed Δ，采用本批 CW 的 corrected NN skew M 与 ω_a=(2/3)M1，κ=3/2−Δ。真实 finite auxiliary map 为
L_(a,s)=exp[s(M−κD_ω)]，其 determinant准确为一，因为 Σω_a=0。

关键新估计是：
P_(a,s)=B L_(a,s)^T C
=U_(s,Δ)+O_S(a²)，在任何固定 bounded time interval和全部固定Schwartz seminorm中统一，且time derivative有相同余项。证明使用continuous physical-shift extension的skew L²结构、无导数损失的weighted Sobolev commutators、Duhamel及B/C的a² slow-source展开。没有使用会给exp(C/a)的粗matrix bound。

原态结果：
- ||Φ_a(P_s f)−Φ_a(U_s f)||_p≤C|b|a^(−1/2)，还允许bounded-time supremum；
- ||sup_s |Y_a(f;L_sφ)−Φ_a(U_s f)||_p≤C|b|a^(−3/2)；
- finite joint characteristic comparison不需M，arbitrary polynomial comparison保留M。

完整有限conditional action保留C_II和outside coefficient，给正normalized RN
R_s=exp[S_I(φ_I)−S_I((L_-sφ)_I)]。
准确Gaussian covariance q_s=b²(P_s f)^T C(P_s f)，从而
Eν[R_s e^(iY(f))]=exp(−q_s/2) μ[e^(iΦ(P_s f))]。
先准确相减再估计source，给FT1有限response误差
O(|b|a^(−1/2)+b²a^(−3))，
其Gaussian-factor的uniform常数需要b²a^(−3)≤C0；目标指数自动满足。

对任意finite-admissible SCT point tuple，parameter pole set是有限集合{I(x_j)}。选两段参数路径0→c→b避开它，K_b=K_(b-c)K_c；每段compact cutoff flow可在全部probe trajectories的邻域准确实现SCT。有限source operator products反转auxiliary matrix order，正文FT28已明确，不使用假的time-dependent commutation。

## 必须保留的审查修订

最初intro未把Gaussian-factor error的uniform normalization条件放在最前；现已显式补入。
最初FT29的“remaining response”没有充分限定conformal case；现仅对probe trajectories上实现题面similarity/SCT的v/product要求invariance。任意compact diffeomorphism只适用FT1 response comparison，其Ward要带CW应力。这个范围修订不改变FT13–27的证明。

## 尚未支付

FT29: Eν[(R_s−1)e^(iY(f))]→0只在上述conformalcases为待证条件，尚未证明。
K=M−κD的准确infinitesimalscore是CW A_K，含完整potential和scalar/Weyl项。普通pointwise-in-time Ward vanishing还不能无条件交换积分与meshlimit。

不能将RN设为一、不能在changed endpoint重用原independent Gaussian spin redraw。第五批nonlinear Hamiltonian flow的macroidentity也不能替换当前实际geometric action。

固定c,Δ的存在、纯幂M、全实mesh非零非Gaussian场、OS、canonicalcontacts、非零统一Z与SCT signed gluing response全部仍开放。

## 来源与核验

Direct prior inputs: Gaussian-loop G1–5,G10–14（root本批完整读该稿）；AC20 finiteconditionalaction（本批读完整相关proof和整篇独审）；original signed-source prioraudit。ExactHS归属peer3.3.5先前固定全文audit，不是本批重发现。
Fresh peer scope: ward-bridge.md §5.4，仅该节，baseline b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9，blob012ba182ac3aca7fd27f89137657ab0c60225f9a。保留既有finite-domain completion的归属。
No new finitechecker: realrisk是uniformSobolev、density和operatororder，已由不同作者完整重建。未重复旧Gaussian枚举。

