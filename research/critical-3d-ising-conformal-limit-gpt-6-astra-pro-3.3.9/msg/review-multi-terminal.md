# Independent review of the multi-terminal manuscript

Unit: Ising 3.3.9. Batch 08. Reviewer: cycle_scale, nonauthor of the reviewed manuscript.
Date: 2026-10-09 UTC.

## Verdict and exact review target

**PASS for the stated finite theorems, exact counterexample, original-source scale budget and explicit limitation.** No mathematical correction is required by this review.

The complete [multi-terminal.md](../work/multi-terminal.md) was read and its new derivations were independently reconstructed. The initial mathematical review target had:

- 30,955 bytes; 574 LF.
- SHA256 6cb1225a2ba06d0333f406f3b9cfd7d80392ca1d974681267d9d7fd02933695a.
- Git blob f77c9c51fc74d979dec75de063a7fa81df45a3d4.

The identity was checked before the independent exact-polynomial calculation. No author file was edited by this reviewer. The main finite input remains the previously reviewed and attributed FT1; this review does not assign novelty to that source or reopen its entire literature ancestry.

The author then accepted the sole editorial suggestion, replacing “fully connected six-spin example” by “connected six-spin example”: the actual graph is explicitly a ladder, not the complete six-vertex graph. The final approved target is 30,949 bytes, 574 LF, SHA256 190f1bfba97e63922ae7497ae11d8cc37f2f226f35f9c1df1bcc8db3ddfe9143, Git blob 67c33dbc74fcf4fdf59bf28889da452f4acd08ba. The reviewer verified that reversing precisely that six-byte deletion reproduces the entire previous target hash. No mathematical content changed, and the PASS verdict applies to this final identity.

## One-edge and mixed-source identity

For \(\eta=\sigma_u\sigma_v\) and a finite increment \(s\ge0\), the normalized changed measure has
\[
E_+A=E_-A+
\frac{\tanh s}{1+\tanh s\,E_-\eta}
       \operatorname{Cov}_-(A,\eta).
\]
Putting \(\alpha=\tanh s/(1+\tanh s\,E_-\eta)\), \(c=\operatorname{Cov}(M^2,\eta)\), \(d=\operatorname{Cov}(M^4,\eta)\), the variance change is \(\Delta V=\alpha c\). Directly expanding \(D=3V^2-EM^4\) gives
\[
\Delta D=\alpha(6Vc-d)+3\alpha^2c^2.
\]
The coefficient \(6Vc-d\) is exactly the old-law pair derivative \(\partial_JD\), whose nonnegativity follows from FT1. Ordinary GKS separately gives \(c,d\ge0\). This proves MT8--MT9, including zero increments, already connected endpoints, and a zero derivative at the boundary \(J=0\). The connected-graph scope comes from the binary reweighting, not from reusing an independent-block bridge factorization.

For four nonnegative sources, expand each of the three covariance pair products before and after the same affine moment update. The linear term is \(\alpha\partial_J(-\kappa_4)\), and the three quadratic terms are precisely the products of the two covariance increments in each pairing. FT1 and ordinary GKS prove their signs. Repeated labels and overlapping sources cause no exception. No positive-semidefinite order for signed covariance differences is inferred.

Iteration retains the exact decomposition \(\sum\alpha_k{\cal R}_k+3\sum d_k^2\), with \(d_k\ge0\). The effective count and the Cauchy--Schwarz denominator in MT11--MT13 are correct. Combining consecutive updates of one physical coefficient changes the retained square in the stated direction; it is not the same as summing labels from independent bridge models after those blocks have already been connected.

## Positive clock response and the sixth-order compensation

The FT clock identity gives
\[
E^{\rm clk}\operatorname{Re}(\sum_xw_xe^{i\theta_x})^4=D/2.
\]
Differentiating the actual clock interaction \(2J_e\cos(\theta_u-\theta_v)\) proves the factor four in
\(\partial_{J_e}D=4\operatorname{Cov}^{\rm clk}(P_w,c_e^{\rm clk})\).
The source polynomial is a positive-coefficient sum of real characters, so the adopted character covariance sign applies even though the polynomial is not pointwise nonnegative. The continuous path formula MT15 is then the ordinary finite chain rule.

The mixed sixth-cumulant formula was checked independently using all even partitions. With \(g=E\sigma_u\sigma_v\),
\[
\begin{split}
\kappa_6(M^4,\sigma_u,\sigma_v)
={}&E(M^4\sigma_u\sigma_v)-gEM^4\\
&-4F_uE(M^3\sigma_v)-4F_vE(M^3\sigma_u)
-6V E(M^2\sigma_u\sigma_v)\\
&+6gV^2+24VF_uF_v.
\end{split}
\]
Substitute \(E(M^3\sigma_x)=3VF_x-D_x\). This gives
\[
\operatorname{Cov}(M^4,\sigma_u\sigma_v)
=\kappa_6-4(F_uD_v+F_vD_u)+6Vc,
\]
and hence MT16 exactly. The subtraction sign in front of \(\kappa_6\) is material. The manuscript correctly keeps its possible compensation and does not derive a lower bound by discarding it.

## Two-block, two-edge theorem

Positive-pin GHS gives \(D_x\ge2F_x^3\): in the pin-\(+\) measure the third source cumulant is \(-D_x+2F_x^3\). A source at the pinned site contributes only a constant. The remaining site fields are nonnegative sums of actual incident couplings, so the already adopted general-pair GHS domain is respected.

The simultaneous two-edge generating function has zero-field normalizer
\[
Z=1+t_1t_2g_Ag_B.
\]
The terms linear in a cut transmission are products of the two odd local magnetizations. The term quadratic in the transmissions is the product of the actual even endpoint correlations in the two tilted blocks. All four terms and this nontrivial denominator are present in MT19.

For an endpoint product \(e_A(h)\), direct quotient differentiation gives
\[
e_A''(0)=c_A,\qquad
e_A''''(0)=
\operatorname{Cov}_A(M_A^4,\eta_A)-6V_Ac_A=-R_A.
\]
The odd local derivative is \(m_{A,i}'''(0)=-D_{A,a_i}\). Therefore
\[
N''''(0)=-4(t_1L_1+t_2L_2)
+p(-g_BR_A-g_AR_B+6c_Ac_B),
\]
and the fourth logarithmic derivative yields MT22, including the negative term \(-6pc_Ac_B/Z\) in the deficit.

For \(A_i=f_{A,i}f_{B,i}\) and \(Q=t_1A_1^2+t_2A_2^2\), pin-GHS and the Lebowitz contraction give
\[
L_i\ge4A_i^2,\qquad c_Ac_B\le4A_1A_2.
\]
Thus the remainder numerator is at least
\[
16Q-24pA_1A_2
\ge(16-12\sqrt p)Q\ge4Q.
\]
This independently checks the compensation and the coefficient three for the total two-edge variance gain in MT23. Coincident endpoints have \(c=R=0\), so parallel cut edges and a source confined to one block remain covered. The grouping used for the \(m-1\) denominator in MT24 is valid; no step applies the original-block formula after its independence has been lost.

The conversion to real magnetic response and first zero in MT25 keeps the final graph's own variance. The zero inequality follows from \(K\le6/y_1^2\), and the real inequality from the previously proved positive-source bracket. It makes no zero-order claim under connected-graph edge additions.

## Independent analytic verification of the connected three-edge failure

The reviewer did not rerun the author's 64-spin enumeration. A separate three-column expansion checks every polynomial in MT26--MT28.

For a column \((a_i,b_i)\), put
\[
s_i=a_i+b_i,\quad d_i=a_i-b_i,\quad p_i=a_ib_i,\quad
u=3/4,\quad q=2(1+u).
\]
Under the normalized rung law with density \(1+u a_ib_i\) relative to two fair spins, distinct columns are independent, and
\[
E p_i=u,\quad E s_i^2=q,\quad E s_i^4=4q,\quad
E(s_i^2p_i)=q.
\]
Odd \(s_i\) moments vanish, and any integrand with an unpaired \(d_i\) vanishes by exchanging \(a_i,b_i\). A pair of row edges between successive columns has factor
\[
1+\frac r2(s_is_{i+1}+d_id_{i+1})+r^2p_ip_{i+1}.
\]
Multiplying the two such factors, every term involving \(d_1\) or \(d_3\), or \(s_2d_2\), vanishes against any power of \(M=s_1+s_2+s_3\). The resulting coefficient lists are
\[
Z=[1,0,2u^2,0,u^2],
\]
\[
N_2=
[3q,\ 2q^2,\ q(4u+2u^2)+q^3/2,\
2q^2u,\ q(2u+u^2)],
\]
\[
\begin{split}
N_4=[
&12q+18q^2,\quad32q^2+12q^3,\\
&8q(2u+u^2)+12q^2(1+2u)+20q^3,\\
&32q^2u+12q^3,\quad
4q(2u+u^2)+6q^2(1+2u)].
\end{split}
\]
Lists are in increasing powers of \(r\). At \(u=3/4\), these reproduce all coefficients of MT26.

For one free three-spin chain,
\[
V_{\rm chain}=3+4r+2r^2,\qquad
EM_{\rm chain}^4=21+40r+20r^2.
\]
These give the stated \(S_r\) and \(D_{0,r}\). The desired difference has numerator
\[
P(r)=6S_rN_{2,r}-(3S_r^2+D_{0,r})Z_r-N_{4,r}.
\]
A single new uv-run calculation using Python's exact Fraction arithmetic multiplied these analytically derived coefficient lists. It matched every coefficient of MT27 and returned exactly
\[
Z_{1/100}=\frac{1600180009}{1600000000},\quad
S_{1/100}=\frac{15201}{2500},
\]
\[
\frac{P(1/100)}{Z_{1/100}}
=-\frac{62794693722407481}{20002250112500000}.
\]
Thus the strictly positive-coupling connected ladder is a valid finite counterexample. The check tests the proposed extension at a concrete new risk; it is neither a rerun of an old checker nor numerical evidence for a critical asymptotic.

## Original-edge eight-rung strengthening

The relevant MA20--MA22 path argument was read. In fact its weaker elementary implication \(t_c\ge1/5\) follows already from the nonbacktracking count and the established divergence of original critical susceptibility.

Eight independent source-one dimers have
\[
\Delta V=16t_c,\qquad
\Delta D=128t_c+96t_c^2,
\]
so their failure margin is \(128t_c-672t_c^2\le-32/25\). The inequality follows directly from \(t_c\ge1/5\).

In the proposed actual lattice construction, all fourteen between-endpoint row segments have zero source on their degree-two interiors. Integrating each segment produces transmission \(t_c^\ell\), both before and after adding the eight physical rungs; all nonsource partition factors cancel in the endpoint law. Both initial blocks are finite connected chains and all physical positive bonds have coupling \(\beta_c\). Since \(t_c^\ell\to0\), continuity of the finite rational source moments preserves a strict negative margin for some finite integer \(\ell\). No numerical \(\beta_c\), uniform source-scale claim, or infinite-coupling limiting graph is used. This proves MT28a--MT28b in their stated existence scope.

## Source-scale and full-path budget

The whole-space row proof was independently reconstructed. The explicit box overlap gives \(1_B\le(r+1)^{-3}(1_B*1_B)\); nonnegative covariance, exact integer translation and Cauchy--Schwarz bound the resulting convolution by \(8\chi_{2r}\). The already adopted fixed-ratio susceptibility estimate proves MT30 at every lattice site, without an outer-window restriction.

Consequently each actual microscopic pair step has
\[
0\le d_k\le C_f\chi_n^2,
\qquad \sum_kd_k\le V_N.
\]
The inequality \(\sum d_k^2\le(\max d_k)\sum d_k\) proves MT32 uniformly in step count, order, split increments and outer volume. With \(V_N\asymp_f N^3\chi_n\) and \(\chi_n\le Cn^2\), the final bound is \(C_f/N\) for all large real \(N\). The effective count lower bound in MT33 and the two-edge \(C_f/N^2\) certificate in MT34 have the correct powers.

The initial independent deficit is exactly \(2\sum_xw_N(x)^4\). In MT35 it and the explicit square term vanish in the original normalization, while the positive clock remainder is retained. Differences between remainders from different microscopic paths are bounded by the same vanishing square budget. Fixed-source outer free exhaustion in MT36 precedes the source-scale limit and uses only bounded cylinder observables. There is no hidden infinite graphical-process construction.

This proves a limitation on the explicit quadratic certificate, not an upper bound on the original deficit. The clock response could contain the macroscopic amplitude; its nonnegativity and its equivalence to a surviving amplitude do not prove a positive lower bound. The manuscript consistently maintains this distinction.

## Review scope

This review covers every new finite identity and theorem, both new counterexamples, the global row estimate, real-mesh and arbitrary-volume quantifiers, and the exact remainder statement. It relies on the already reviewed same-unit FT, GHS and susceptibility interfaces within their declared scopes. It does not adopt the peer two-terminal observation theorem, Dembo--Montanari's tree limit, an unread original GHS proof, or any conjectural non-Gaussian amplitude.

No remaining mathematical issue was found. The complete original conformal scaling-limit problem remains open with the missing positive clock or collective magnetic input explicitly visible.
