# Spin-operator ceiling for direct allocation certificates
Publication navigation: [batch report](../../../../../all-strength-even-continuation/own106-107-intake/sources/output/continuation-spin-operator-and-pin-response-2026-10-09.md) · [complete nonauthor review](review-spin-operator-ceiling-for-direct-allocation-certificates.md) · exact frozen originals. The nonauthor review discloses prefreeze synopsis exposure without proof contribution; historical freeze statements below retain their original scope. The reviewed mathematical body is unchanged.


Unit: Ising 3.3.3. Author: review_native_initial_cost (NI). Date: 2026-10-09 UTC. Author freeze; independent nonauthor review pending. Root supplied the B13 intake task and source navigation, not a step of this proof. This is a narrow consequence for a particular proof certificate, not an upper bound on the physical deficit or on actual nonlinear prediction.

Peer Ising 3.3.6 B13 PS proves a complete positive-time even-posterior upper bound with the original source factor and actual denominator. Its CB proves an all-profile trace-cost obstruction and explicitly leaves open whether the additional spin-operator/time information in PS23 helps. The elementary source covariance below closes that possibility when the odd lower bound is the already available direct-Gaussian linear projection. It also treats the exact strong/weak class of direct-channel PS6. No physical-quotient analogue is asserted.

## 1. A source bound with the spin operator

Use the original finite free zero-field pair-Ising law, nonnegative nonzero source \(X=\sum_xw_x\sigma_x\), and
\[
 C=EX^2>0,\qquad F_i=E(X\sigma_{x_i}),\qquad
 s_i=F_i^2/C.
 \tag{SOC1}
\]
Observation indices \(i\in I\) label distinct noise copies; physical labels \(x_i\) may repeat. Put \(G_{ij}=E(\sigma_{x_i}\sigma_{x_j})\). For \(a_i\ge0\), define
\[
 K_a=D_{\sqrt a}GD_{\sqrt a},\qquad
 \rho_a=\|K_a\|,\qquad
 A_a=\sum_i a_i s_i^2,\qquad s_I=\max_{i\in I}s_i.
 \tag{SOC2}
\]
Empty sets have all these quantities zero. Every matrix norm is the Euclidean operator norm. In particular \(K_a\) uses \(G\), not the allocation covariance \(G^{\circ2}\).

The covariance matrix of the actual vector \((X,(\sqrt{a_i}\sigma_{x_i})_i)\) is positive semidefinite. With \(c_i=\sqrt{a_i}F_i\), its scalar Schur complement gives
\[
 K_a-\frac{cc^T}{C}\succeq0,\qquad
 \sum_i a_i s_i=\frac{\|c\|^2}{C}\le\rho_a,\qquad
 \boxed{A_a\le s_I\rho_a.}
 \tag{SOC3}
\]
No inverse of \(G\) is used. To check the middle inequality, use the unit vector \(c/\|c\|\) if \(c\ne0\); if \(c=0\), every term is zero. The last inequality is \(s_i^2\le s_I s_i\). Thus physical repetitions and singular covariance cause no exception. This argument in fact only needs a centered source and actual centered unit-spin covariances; no higher-cumulant or posterior comparison theorem enters it.

## 2. The actual direct-Gaussian linear odd projection

Let \(\sigma,\tau\) be independent original replicas, \(q_x=\sigma_x\tau_x\), and \(X'=\sum_xw_x\tau_x\). Keep the actual odd allocation source
\[
 d=E(XX'/C\mid q),\qquad Ed=0,\qquad
 E(dq_{x_i})=s_i,\qquad E(q_{x_i}q_{x_j})=G_{ij}^2.
 \tag{SOC4}
\]
These identities are the prior GA/WS interface, and also follow immediately by conditional expectation and replica independence. Observe
\(Y_i=\sqrt{a_i}q_{x_i}+N_i\), with independent standard Gaussian noises independent of the replicas. Then
\[
 \operatorname{Cov}(Y)=I+M_a,\quad
 M_a=D_{\sqrt a}G^{\circ2}D_{\sqrt a}\succeq0,\quad
 \operatorname{Cov}(d,Y)=v,\quad v_i=\sqrt{a_i}s_i.
 \tag{SOC5}
\]
Consequently the exact energy of the orthogonal projection of \(d\) onto the linear span of these raw observations is
\[
 L_a=v^T(I+M_a)^{-1}v
 \le\|v\|^2=A_a\le s_I\rho_a.
 \tag{SOC6}
\]
This is an upper bound on the linear projection, whereas \(E(E[d\mid Y])^2\ge L_a\) is a lower bound on the actual odd posterior. The directions must not be interchanged.

Let \(m=E(X^2/C\mid q)\) and \(\delta=(3C^2-EX^4)/(2C^2)\), as in the original GA experiment. If \(U_a\ge0\) is an upper bound on the common even-posterior variance, the usual linear-odd certificate for the original deficit is the nonnegative number \([L_a-U_a]_+\). Indeed the prior allocation-FKG interface gives \(\delta\ge E(E[d\mid Y])^2-\operatorname{Var}E(m\mid Y)\), and \(\delta\ge0\). Regardless of how \(U_a\) is obtained,
\[
 0\le [L_a-U_a]_+\le L_a.
 \tag{SOC7}
\]
The same ceiling holds when the weaker scalar lower bound for \(L_a\) is used.

## 3. The entire PS23 time range

In the notation of peer PS21–23, write \(a_i=t u_i^2\),
\(K_0=D_uGD_u\), \(\rho=\|K_0\|\),
\(A=\sum_i u_i^2s_i^2\), and
\(\Xi=\operatorname{Tr}K_0^2\).
Equation SOC3 yields \(A\le s_I\rho\). The actual applicability condition \(x=(36t\rho)^2<1\) of PS23 therefore gives
\[
 L_{tu^2}\le tA\le t s_I\rho\le s_I/36.
 \tag{SOC8}
\]
The last bound is strict when \(s_I>0\). At \(\rho=0\), the diagonal of \(K_0\) gives \(u=0\), and the projection and certificate vanish. At positive \(\rho\), SOC8 applies to every permitted time, every profile, and every trace cost. Thus even \(\rho/\sqrt\Xi\to0\) cannot give a positive uniform deficit from PS23 combined with the linear odd lower bound. This conclusion uses no optimization of its exponential upper bound and does not differentiate that bound.

## 4. The exact direct-channel PS6 domain

The restriction in SOC8 is sufficient for PS23. A slightly broader conclusion holds in the exact direct-channel class PS3–6 itself. Let
\[
 0\le r_i^+\le r_0<1,\qquad
 0\le r_i^-\le c_0r_i^+,\qquad
 c_0=6^{-1/(1-r_0)}.
 \tag{SOC9}
\]
For a balanced bit \(\varepsilon\), \(Y=\sqrt r\,\varepsilon+N\) has the reference mixture used in PS. Its posterior mean is \(\tanh(\sqrt r\,Y)\). Linear regression onto \(Y\), whose variance is \(1+r\), proves
\[
 b(r):=E\tanh^2(\sqrt r\,Y)
 =\|E(\varepsilon\mid Y)\|_2^2\ge\frac r{1+r}.
 \tag{SOC10}
\]
This holds also at \(r=0\), without a limiting division. For the direct channel \(e_i=b(r_i^+)\), hence
\[
 e_i\ge\frac{r_i^+}{1+r_0}
 \ge\frac{r_i^-}{c_0(1+r_0)}.
 \tag{SOC11}
\]
Suppose, as required by PS6, that
\(K_e=D_{\sqrt e}GD_{\sqrt e}\) has \(\kappa=\|K_e\|<1\).
Put \(z_i=\sqrt{r_i^-/e_i}\) where \(e_i>0\), and \(z_i=0\) otherwise. When \(e_i=0\), SOC10 and SOC9 force \(r_i^+=r_i^-=0\). Thus the identity and bound
\[
 K_{r^-}=D_zK_eD_z,\qquad
 \rho_{r^-}\le c_0(1+r_0)\kappa<c_0(1+r_0)
 \tag{SOC12}
\]
are valid in every degenerate case as well. This is diagonal norm comparison, not a claimed Loewner comparison between two different diagonal congruences.

Applying SOC6 to the actual weak output gives
\[
 \boxed{L_{r^-}\le s_I c_0(1+r_0)\kappa
 \le s_I c_0(1+r_0)\le s_I/3.}
 \tag{SOC13}
\]
The last non-strict bound uses \(c_0\le1/6\) and \(1+r_0\le2\). The middle bound is strict when \(s_I>0\); at \(s_I=0\), all terms are zero. With the PS6 even upper bound, every corresponding certificate is at most this quantity, independently of its determinant trace \(J\). This addresses the exact direct-channel hypothesis, rather than only the coarse sufficient condition of PS23.

The physical quotient has reliability variance \(b(r)^2\), not \(b(r)\). Its observed variables also differ from \(Y_i=\sqrt{r_i}q_i+N_i\). Neither SOC11 nor the claim about that raw linear projection is being transferred to the physical quotient.

## 5. Full critical source, copies and limit order

For the prescribed critical cubic free state, keep the full summable Gaussian source
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 \lambda_R=\sum_xG(x)w_R(x),\qquad R\ge1\text{ real}.
\]
The already proved WS4–5 and CB9–12 give
\[
 s_*(R)=\sup_i\frac{F_R(i)^2}{C_R}
 =\frac{\lambda_R^2}{C_R}
 \le\frac{\lambda_R}{W_{R/\sqrt2}}
 \le \frac{C_{\rm fixed}}R .
 \tag{SOC14}
\]
The last estimate is the established critical infrared input, used through CB; it is not reproved here and requires no two-sided power hypothesis or SQ restriction.

Every finite observation profile therefore has an \(O(R^{-1})\) ceiling in SOC8 or SOC13, with a constant independent of its positions, repetitions, strengths and \(R\) in the stated domains. Optimizing such certificates cannot produce a scale-uniform positive lower bound for \(\delta_R\).

The finite-source algebra uses actual covariances only. It passes through free-box limits for each fixed finite source and copied observation window. Restoring a fixed summable source converges uniformly as a random variable and preserves its positive original variance; alternatively all covariance identities apply directly in the infinite critical state. The full source is restored before \(R\) varies.

For countably many observation copies, assume the same uniform finite-restriction spin-operator bound. Apply SOC3 and SOC6 to each finite restriction. The projection energies increase to the projection energy onto the closed span of all raw observations and preserve the common ceiling. The PS6 actual-posterior conclusion additionally needs its own countable hypotheses, including its finite determinant cost; this note does not weaken those hypotheses or assert a full posterior completion from a bounded spin operator alone.

## 6. Credit and what remains open

PS owns the all-degree marked-source determinant and the true denominator bound. QNB owns the moving-reference norm bridge. CB owns \(A\le s_*\sqrt\Xi\), its all-profile full-Gaussian cost obstruction, and the explicit ceiling on the PS24 choice. WS owns the Gaussian source comparison; GA owns the actual allocation channel and exact odd linear projection. This note adds only SOC3 and its combination with the stated direct-channel applicability domains, including the balanced-bit comparison SOC10.

The new ceiling is for the specified linear-odd-minus-even-upper certificate. It is not an upper bound on \(\delta_R\), \(E(E[d\mid Y])^2\), nonlinear odd certificates, or the information available in hard records. It does not preclude a source-sensitive estimate usable beyond the spin-operator restrictions, a stronger nonlinear odd lower bound, or a different experimental mechanism. SD's actual random-domain mass retention is separate and does not identify that auxiliary free-domain experiment with a native conditional law. No original exploration hazard bound, native positive floor, non-Gaussian scaling limit, or conformal theorem has been proved.

The sources and actual full/selected reading scopes are recorded in the companion metadata. This is a new NI-authored narrow diagnostic, not an additional independent review of peer B13 or of NI's prior sources. No received code, mathematical program, numerical integration or finite-graph search was executed. All earlier frozen author and reviewer artifacts remain unchanged.
