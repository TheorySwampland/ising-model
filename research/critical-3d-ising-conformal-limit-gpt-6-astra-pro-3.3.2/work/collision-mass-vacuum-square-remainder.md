# Clock monotonicity and the remaining variance-loss budget

Research batch 32, **Ising 3.3.2**, 2026-10-08. This companion is by branch_energy_audit, with a [complete non-author review](review-collision-mass-vacuum-square-remainder.md) by occupied_proof_review. The [source index](../input/batch32-source-index.json) binds the complete author text, exact provenance replacements and source-reading scopes. The frozen signed-remainder manuscript is unchanged: its derivation did not assume general fourth-deficit monotonicity. The independently reconstructed finite clock comparison is supplied here as a new input. The original fixed-lattice non-Gaussian conformal-limit target remains open.

The clock theorem makes the cross-loss term in the self-source collision calculation nonnegative on every finite ferromagnetic graph. It also makes the full product loss nonnegative. Consequently the unknown second-moment budget can be written using only the negative part of the averaged squared-variance-loss difference. No sign or uniform critical bound for that remaining difference is proved here.

## 1. Finite law and unchanged sources

Let H be a finite free zero-field Ising graph with finite nonnegative pair couplings J. Fix f >= 0, not identically zero. In every induced graph A use exactly the surviving coefficients f restricted to A. Define
\[
 X_f=\sum_{a\in H}f_a\sigma_a,\quad
 V=\langle X_f^2\rangle_H,\quad
 D=-\kappa_{4,H}(X_f),\quad
 F_z=\langle X_f\sigma_z\rangle_H,\quad
 q_z=-\kappa_{4,H}(X_f,X_f,X_f,\sigma_z),\quad
 F_*=\max_{z\in H}F_z.
 \tag{SB1}
\]
The nonnegative four-point kernel gives q_z >= 0 and D=sum_z f_z q_z >= 2 sum_z f_z^4 > 0. All repeated source occurrences are included.

The original probability Q samples four ordered physical marks a,b,c,d with weight f_a f_b f_c f_d G_ab G_cd / V^2 and then exactly two independent currents with source boundaries a triangle b and c triangle d. Terms of zero weight are omitted. Let E4 be the event that all four physical marks belong to one full positive-union component K. Retain each marked location when its source parity cancels. Thus
\[
 \delta=Q(E4)=\frac{D}{2V^2},\qquad
 \widehat Q=Q(\,\cdot\mid E4),\qquad
 M_f(K)=\sum_{z\in K}f_z.
 \tag{SB2}
\]
This is the same law as SM2 in [the signed-remainder companion][SM]. An auxiliary double-vacuum deletion used below is not part of the definition of Q. No source-pair-plus-vacuum, Palm, native odd-component or tilted law replaces this collision-conditioned law.

## 2. The independently proved fourth-order comparison

The primary input is [Signed energy product bound][CLK], read in full at repository commit 29b0c25b8764898bb24a2923ecec48dee1841edc. Its finite proof supplies, for arbitrary finite real couplings kappa and nonnegative J >= |kappa|, the normalized comparison
\[
 |U_{4,\kappa}(a,b,c,z)|\le -U_{4,J}(a,b,c,z).
 \tag{SB3}
\]
Repeated vertices and zero couplings are allowed. This statement does not depend on the qualified general-order CJN proof.

Here is the relevant reconstruction, retaining its normalization. For independent Ising replicas sigma,tau set
z_x=(sigma_x+tau_x)/2+i(tau_x-sigma_x)/2. These variables range over the four-state clock group, and sigma_x sigma_y+tau_x tau_y=2 cos(theta_x-theta_y). For an integer charge vector q let f_q(theta)=cos(q dot theta). The uniform duplicated clock group has the positivity property
\[
 E_{\theta,\phi}\prod_{j=1}^m
       [f_{q_j}(\theta)+\varepsilon_jf_{q_j}(\phi)]\ge0,
 \qquad \varepsilon_j\in\{-1,1\}.
 \tag{SB4}
\]
To see this, write theta=(pi/4)(a+b), phi=(pi/4)(a-b), with a,b modulo eight and the same coordinatewise parity. The map has two preimages per vertex and sends uniform measure to independent uniform clock configurations. Sums of characters become twice a cosine product; differences become minus twice a sine product. If r is the number of differences and F(a) is the resulting product of cosines and sines, the integral is
2^m (-1)^r 32^{-|H|} sum_p (sum_{a congruent p mod 2} F(a))^2.
It is nonnegative for even r. For odd r, inversion a -> -a preserves every parity class and makes each inner sum zero.

Put g_e(theta)=cos(theta_x-theta_y) for e=xy. The clock system at couplings L has density proportional to exp(2 sum_e L_e g_e). For the two systems the exponent splits as
\[
 \sum_e(J_e+\kappa_e)[g_e(\theta)+g_e(\phi)]
 +\sum_e(J_e-\kappa_e)[g_e(\theta)-g_e(\phi)].
\]
The coefficients are nonnegative. The exponential series is absolutely convergent since all characters are bounded and the graph and couplings are finite. Expanding it and using SB4 with one extra character sum or difference proves
\[
 {\cal Z}_J{\cal Z}_\kappa
       (\langle f_q\rangle_J^{\rm clk}
          \pm\langle f_q\rangle_\kappa^{\rm clk})\ge0.
\]
The mixed product of partition functions is retained and is strictly positive; division gives
\[
 |\langle f_q\rangle_\kappa^{\rm clk}|
 \le \langle f_q\rangle_J^{\rm clk}.
\]
The two-replica identity for the all-plus charge is
\[
 \left\langle\cos(\theta_a+\theta_b+\theta_c+\theta_z)
                         \right\rangle_L^{\rm clk}
     =-\tfrac12 U_{4,L}(a,b,c,z).
\]
It is a pointwise replica calculation followed by expectation and remains valid for repeated labels. This proves SB3, including the factor one in the deficit comparison.

In particular, if A is an induced subgraph and a,b,c,z lie in A, cut every edge incident to H minus A on the original vertex set. The retained spins have precisely the free A law. Apply SB3 with these nonnegative cut couplings and the original J. This gives
\[
 0\le -U_{4,A}(a,b,c,z)\le -U_{4,H}(a,b,c,z).
\]
Multiply by the unchanged nonnegative f_a f_b f_c and sum only a,b,c in A; enlarging that sum to H is allowed because every full-graph kernel is nonnegative. For z outside A define q_z^A=0. Ordinary GKS gives the parallel statement for F. Hence, for every deterministic A subset H,
\[
 0\le q_z^A\le q_z,\qquad
 0\le F_z^A\le F_z,\qquad
 0\le F_z^Aq_z^A\le F_zq_z.
 \tag{SB5}
\]
This proof handles the source restriction explicitly. It does not replace f restricted to A by a newly chosen profile. Since SB5 holds for every set, it also holds pointwise for a random deleted set, without any association assertion about current events.

## 3. Clearing identities and the reduced budget

Draw two independent sourceless currents in H, let C_w be their complete component of the physical root w, and put A=H minus C_w. An isolated root is included in C_w. Write E_w^{00} for this auxiliary law. If z is deleted, F_z^A,q_z^A and all rooted quantities in A are zero. Otherwise the quantities in A use the actual free induced graph.

Use the unnormalized collision masses T_z,T_zw from SM3 and the mixed-source mass T_w^{[z]} from SM4, whose source slots are (f,f,f,delta_z). The exact identities retained in SM3--SM6 are
\[
 \begin{gathered}
 q_z-E_w^{00}q_z^A=2T_w^{[z]},\qquad
 \sum_z f_zT_w^{[z]}=T_w,\qquad
 E_w^{00}(F_z-F_z^A)=F_wG_{zw},\\
 T_z-E_w^{00}T_z^A=T_{zw},\qquad
 D E_{\widehat Q}M_f=2\sum_z f_zT_z,\qquad
 E_{\widehat Q}M_f\le4F_* .
 \end{gathered}
 \tag{SB6}
\]
They keep all ordered source sums and physical coincidences. T_w^{[z]} is never divided by q_z. These are exact clearing/switching identities, not assertions obtained by inserting an arbitrary extra event into a one-pair identity.

For the squared scalar variance loss define
\[
 \begin{gathered}
 \Gamma_z(H)=E_z^{00}(V-V_{H\setminus C_z})^2,\qquad
 2T_z=4F_zq_z-6\Gamma_z(H),\\
 A_{zw}=F_zq_z-E_w^{00}(F_z^Aq_z^A),\\
 B_{zw}=\Gamma_z(H)-E_w^{00}\Gamma_z(A),\qquad
 C_{zw}=E_w^{00}[(F_z-F_z^A)(q_z-q_z^A)],\\
 \mathfrak A_f=\sum_{z,w}f_zf_wA_{zw},\quad
 \mathfrak B_f=\sum_{z,w}f_zf_wB_{zw},\quad
 \mathfrak C_f=\sum_{z,w}f_zf_wC_{zw}.
 \end{gathered}
 \tag{SB7}
\]
Gamma_z(A), when z survives, uses a fresh double-vacuum draw in A. It does not resample in H. All two-hub sums are ordered.

Subtract the displayed identity for 2T_z after deletion and apply SB6. Expand the product loss using
uv-u'v'=u(v-v')+v(u-u')-(u-u')(v-v').
The exact SM8--SM9 identities become
\[
 \begin{gathered}
 2T_{zw}=4A_{zw}-6B_{zw},\\
 A_{zw}=2F_zT_w^{[z]}+q_zF_wG_{zw}-C_{zw},\\
 D E_{\widehat Q}M_f^2=4\mathfrak A_f-6\mathfrak B_f.
 \end{gathered}
 \tag{SB8}
\]
No sign of B was used in this calculation.

SB5 makes every A_zw and C_zw nonnegative. Moreover, pointwise 0 <= q_z-q_z^A <= q_z, so SB6 gives
\[
 \begin{aligned}
 0\le\mathfrak C_f
 &\le\sum_{z,w}f_zf_wq_z\,E_w^{00}(F_z-F_z^A)\\
 &=\sum_zf_zq_z\sum_wf_wF_wG_{zw}\\
 &\le F_*\sum_zf_zq_zF_z
 \le F_*^2D .
 \end{aligned}
 \tag{SB9}
\]
No second-moment bound is used in SB9.

Sum the second line of SB8, discard the now nonnegative C term for an upper bound, and sum the shifted fourth source before estimating it:
\[
 \begin{aligned}
 0\le\mathfrak A_f
 &\le2F_*\sum_wf_w\sum_zf_zT_w^{[z]}
      +\sum_zf_zq_z\sum_wf_wF_wG_{zw}\\
 &\le2F_*\sum_wf_wT_w+F_*^2D\\
 &=F_*D E_{\widehat Q}M_f+F_*^2D
 \le5F_*^2D .
 \end{aligned}
 \tag{SB10}
\]
Using the same f in the four source slots and in both hub weights is essential to the contraction sum_z f_z T_w^{[z]}=T_w.

For x^- = max(-x,0), SB8--SB10 give the claimed two-sided estimate:
\[
 \boxed{\qquad
 \frac{6\mathfrak B_f^-}{D}
 \le E_{\widehat Q}M_f^2
 \le20F_*^2+\frac{6\mathfrak B_f^-}{D}.
 \qquad}
 \tag{SB11}
\]
For the lower bound, if B_f is negative use A_f >= 0 in the exact identity; if B_f is nonnegative the assertion reduces to positivity of M_f squared. The upper bound follows by replacing minus B_f by B_f^- and using SB10. This reasoning does not discard a signed term in the wrong direction.

For comparison with the unchanged SM remainder R_f=4C_f+6B_f, SB9 also yields
\[
 \mathfrak R_f^-\le6\mathfrak B_f^-
 \le\mathfrak R_f^-+4\mathfrak C_f
 \le\mathfrak R_f^-+4F_*^2D .
 \tag{SB12}
\]
The middle inequality follows directly by considering B_f >= 0 and B_f < 0. Thus the old remainder and the new remaining term have equivalent negative-part budgets at the potential scale. The main improvement is that the first loss has a proved sign on arbitrary finite ferromagnetic graphs; the theorem has not proved that either B_f or R_f is nonnegative.

## 4. Fixed-scale critical passage and the remaining criterion

Use exactly the critical setting retained in SM Section 7: the prescribed infinite critical free state on Z^3, a fixed nonzero nonnegative smooth compact profile f with a positive core, and f_R(x)=f(x/R). Write chi_R for the centered box susceptibility of this infinite state. Fix R and all source coefficients before exhausting by true free outer boxes H containing their full support.

The retained potential comparison and the fixed-source actual conditional-law passage give
\[
 F_{*,R,H}\le C_f\chi_R,\qquad
 D_{R,H}\longrightarrow D_R>0,\qquad
 E_{\widehat Q_{R,H}}M_{f_R}^2
       \longrightarrow E_{\widehat Q_R}M_{f_R}^2 .
 \tag{SB13}
\]
The potential bound uses GKS comparison with the infinite critical covariance. The moment passage follows from the adopted complete-current support construction at fixed R: M_{f_R} is bounded by W_R=sum_x f_R(x), independently of the outer box. No limiting law of a signed deletion summand, no uniform-in-R convergence rate, and no interchange with the large-R limit is asserted.

Define the nonnegative extended number
\[
 b_R=\limsup_{H\uparrow\mathbb Z^3}
        \frac{(\mathfrak B_{f_R,H})^-}
             {D_{f_R,H}\chi_R^2}.
 \tag{SB14}
\]
Taking the fixed-R limit in SB11, with the uniform potential bound, gives
\[
 \boxed{\qquad
 6b_R\le
 \frac{E_{\widehat Q_R}M_{f_R}^2}{\chi_R^2}
 \le20C_f^2+6b_R .
 \qquad}
 \tag{SB15}
\]
For the left inequality use convergence of the middle moment before taking the limsup of the nonnegative budget. For the right one can take the limsup of the finite upper bounds. Thus the assertions of a uniform bound on the actual normalized second moment, a uniform bound on b_R, and the original SM22 remainder criterion are equivalent, up to the displayed constants. SB12 gives the direct equivalence with SM22 as well.

The required bound sup_{R sufficiently large} b_R < infinity is not established here. If b_R <= K_f were proved, the retained positive-core mean lower bound E_{\widehat Q_R}M_{f_R} >= c_f chi_R and Paley--Zygmund would give
\[
 \widehat Q_R(M_{f_R}\ge\tfrac12c_f\chi_R)
 \ge \frac{c_f^2}{4(20C_f^2+6K_f)} .
 \tag{SB16}
\]
This is a conditional consequence with an unproved premise. The unconditioned original law still multiplies the displayed conditional probability by D_R/(2V_R^2). Therefore even that premise would not by itself provide a positive Binder amplitude or solve the non-Gaussian conformal-limit problem.

## 5. What remains unsigned, and what the other new results control

SM14--SM15 retain an exact common-double-vacuum representation of B_f. Its distinct-component contribution contains
\[
 J_{ST}=V-V_{H\setminus S}-V_{H\setminus T}
              +V_{H\setminus(S\cup T)}.
\]
The clock comparison concerns a fourth cumulant. It does not make this mixed deletion difference of the second moment nonnegative. SM19--SM20 give a cyclic finite-graph negative J_ST and a negative contribution to the rooted squared-loss difference. Those calculations remain compatible with SB5. They do not prove that the fully averaged B_f is negative, and this note supplies neither such a counterexample nor a proof of its positivity. A genuine averaged estimate for B_f is still needed.

For orientation, the fresh main also contains the fully read thermal-contact theorem and its review, the thermal-shell theorem and review, the critical component tightness theorem and review, the escape theorem, and the critical-endpoint shell transport and review. None is a premise of SB3--SB12. Their laws, observers and directions distinguish them from the remaining criterion:

- Thermal contact retains four fixed pairwise separated nonnegative profiles and their original collision-conditioned component-set law. It gives a lower occupation tail in a compact shell disjoint from all four source supports. Its bound is E exp(-A_c kappa_R N_R) <= C R^-4 and hence P(N_R <= 2 log R/(A_c kappa_R)) <= C R^-2. The thermal scale log R/kappa_R has no proved comparison with chi_R or even R. This is not an upper second moment for the self-source observer f_R.
- The logarithmic escape refinement gives component-radius tightness at R^4/log^2 R, with fractional moments below one, under those separated-source laws. That scale is much larger than R. It does not improve the self-source compact deterministic bound M_{f_R} <= W_R or control its susceptibility-normalized second moment.
- Critical endpoint shell transport retains a source-free coefficient-law variance correction. Its available C R^4 tau_R^2 allowance makes the specified capped-staircase lower certificate eventually zero. That statement is not an upper bound on the actual response, nor a bound on the different quantity B_f in SB7.
- The new usable input here is the general finite clock comparison itself. It applies to overlapping and repeated sources and therefore gives SB5 for the self-source law, without transferring a separated-source estimate across normalizations.

All these critical results take outer exhaustion at fixed R before sending R to infinity. Reweighting a separated-profile collision law into a self-source collision law would require control of the corresponding fourth-deficit normalization ratio. No such ratio is inserted implicitly here.

## 6. Source and role boundary

The finite derivation uses the actual self-contained clock proof, ordinary GKS, and the exact identities already reproduced in SM. It does not rely on a PASS label, general current positive association, a current event monotonicity shortcut, the qualified general-order CJN input, or an infinite parity conditioning argument.

The freshly read finite comparison and its review are bound at the exact main pin stated above:

- [CLK] canonical proof: research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md, Git blob 4b31d0e121b4678328a042b8ca4518afc62bb4b0, 11,241 UTF-8 bytes / 303 LF, SHA-256 2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5.
- [CLKR] written review: research/critical-3d-ising-conformal-limit-defect/msg/signed-energy-product-review.md, Git blob ea7d2b39e8d9b95ac7eef359b0dc595babf773ef, 9,803 bytes / 163 LF, SHA-256 05986342cb7a4136782fc46922cd8bb50e5c240f15c409275679bab60f04f6b6. It was read in full as an audit cross-check; its verdict is not a proof input.
- [SM] complete companion supplied for this batch: work/collision-mass-signed-remainder.md, immutable candidate Git blob c979d46cbec1fa60fd524d72a55d55d31984e2a8, 22,621 bytes / 349 LF, SHA-256 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07. It was freshly read in full as the finite identity source and the retained critical-limit interface. At this intake it was not yet published on main. This is not an additional independent final review of SM.

The current separator-clearing proof was also fully read at the same main pin: defect/work/current-separator-clearing.md, blob 440d8d44244fcecfae0be17ece6f5d2b2bf9a54b, 13,361 bytes / 268 LF, SHA-256 ae85992fb50fd14ac09e8fe4b1958af2cd7fe5d5e7f5dab17cbbbe81d1cfd28b. Its complete-component identities agree with the retained SM identities; its later thermal-contact summary is not silently added to the frozen SM proof.

The auxiliary fresh reading just described was an exclusion and scope comparison. The current thermal-contact source is defect/msg/fourth-monotone-contact.md, blob ca1625997626e82dc570c00cac89561ab52135e0, SHA-256 b35326e68daff96034132c80c2229ad7df539d7668cf3f8a24923676bc15eddb; current work/critical-component-tightness.md in that unit is blob 99cf7a736cc936304fe10bfc8f072caabad07b11, SHA-256 585e66be8b0608ae0b1c0755d60e98d5d292ddfe2683ab2fdd928a110204f4e2. Their complete reviews and dependencies read during this intake are separately recorded in the reading ledger. The axial logarithmic peer deduction was freshly read in full, but its external primary theorems were not reopened in this task. The primary sharpness and GHS papers behind the thermal path were not freshly reopened either. No claim of a new independent primary-source audit of those asymptotic inputs is made.

The author previously contributed the occupied-branch local and weighted results. They are not used as independent proof premises here. This is a new contributed deduction, independently reviewed by occupied_proof_review, who did not contribute to its derivation. After draft freeze, root gave the author a one-object storage assignment to create only the immutable raw SB blob; canonical assembly and publication remain root's responsibility. No other unit, remote reference, Forum entry, or frozen manuscript was changed in preparing it. No historical novelty beyond the stated new combination is claimed.

[CLK]: https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md
[CLKR]: https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/msg/signed-energy-product-review.md
[SM]: collision-mass-signed-remainder.md
