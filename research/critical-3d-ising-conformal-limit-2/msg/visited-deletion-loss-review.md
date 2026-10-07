# Review of variance loss conditioned on a visited vertex

Date: 2026-10-07. Reviewer: Lacia. **Verdict: pass.** Lacia read the complete [main proof](visited-deletion-loss.md), equations (1)–(17), including the final additions (8a) and (15a), after independently reconstructing the exchange identity, conditional and weighted loss formulas, Gaussian translation estimate, compact-source comparison, and remaining second-moment obstruction. The accepted-packing factorization in [annealed deletion](annealed-defect-deletion.md), the complete [replica deletion proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/replica-deletion-iteration.md), the complete [current-hit proof](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md) and [quartic visitation proof](../../critical-3d-ising-conformal-limit/work/current-visitation-identity.md), the native [endpoint-profile derivation](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/endpoint-resolvent-interface.md), and §§1–2 of the [defect-norm proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-norm-spatial-converse.md) were read to verify the mathematical inputs and overlap. No substantive correction is required. This is a written-proof audit; no diagnostic program or numerical extrapolation was used.

## Finite exchange

The source contraction of the inherited singleton identity gives exactly \(Q(x\in K)=F_x^2/V\), including repeated source marks. The covariance deletion identity, contracted against the unchanged source, gives \(E_QF_A(x)=F_x-U_x/(2V)\). These are statements about the complete sourced-plus-vacuum positive-support component and the genuine induced free remainder.

Using the intrinsic activity notation of the annealed input, the subprobability in (5) is
\[
\mu_2(K,L)=\frac{B_{2,w}(K)B_{2,w}(L)W_{H\setminus(K\cup L)}}{V^2W_H}
\]
for disjoint nonempty components. It is symmetric before normalization, and its total mass is \(E_Q(V_A/V)=1-\delta\). Integrating a visit in the first position and exchanging positions gives \(E_Q[V_A\mathbf1_{\{x\in K\}}]=E_QF_A(x)^2\). At extinction the accepted weight is zero, so no law with a zero variance denominator is used. This auxiliary exchange does not change the actual one-deletion law in the conclusion.

The coefficient check was reconstructed separately. Write
\[
a(t)=1+\frac V2t^2+\frac{EM^4}{24}t^4+O(t^6),\qquad
b(t)=F_xt+\frac{E[M^3\sigma_x]}6t^3+O(t^5).
\]
In the replica field identity, the \(h^2\) coefficient of \(ff_{tt}-f_t^2\) is \(aa''-(a')^2+bb''-(b')^2\). Its \(t^2\) coefficient is \((EM^4-V^2)/2\): the two terms containing \(F_xE[M^3\sigma_x]\) cancel. In a remainder containing \(x\), the corresponding coefficient of \(f_A(tw+he_x)^2\) is \(V_A+F_A(x)^2\); in a remainder missing \(x\), it is zero. Division by \(V\) and the identity \(E_QV_A=(EM^4-V^2)/(2V)\) reproduce (4). This calculation retains every repeated-label contribution and agrees with the component proof.

## Conditional and weighted loss

For \(F_x>0\), division of (4) by \(Vp_x=F_x^2\) gives \(L_x=1-E_Qr_x^2\). Together with the mean identity, this proves (7) with the original normalizer. Since \(r_x=0\) on the visit event and \(0\le r_x\le1\) otherwise,
\[
1-m_x=E_Qr_x\le1-p_x,\qquad
E_Qr_x^2\ge\frac{(1-m_x)^2}{1-p_x}\quad(p_x<1).
\]
The bound \(r_x^2\le r_x\) gives \(m_x\le L_x\), and ordinary Jensen gives the weaker upper bound \(2m_x-m_x^2\). Thus the support gain and every inequality in (8) have the stated direction. If \(p_x=1\), (4) forces \(V_A=0\) almost surely and all three normalized quantities equal one. If \(F_x=0\), the visit has zero probability; the note correctly makes no conditional assertion. The extension of \(\Phi\) is continuous on its stated triangular domain because \((1-m)^2/(1-p)\le1-p\).

The normalized cubic expression is precisely the inherited endpoint profile, since \(E[\sigma_xX^3]/E[\sigma_xX]=E[\sigma_xM^3]/(VF_x)\). The present argument adds its relation to actual visit-conditioned variance loss.

For (8a), polarizing the two deletion-source slots of the inherited covariance identity while fixing the observing source gives \(G(a,b)E_{Q^{ab}}(V-V_A)=-\kappa_4(\sigma_a,\sigma_b,M,M)/2\). Given the first ordered mark \(a=x\), the exact partner distribution is \(w_bG(x,b)/F_x\). Dividing by \(G(x,b)\) on positive-mass channels and averaging gives \(E[V-V_A\mid a=x]=U_x/(2F_x)\), hence the selected-endpoint loss mean is \(m_x\). Positive \(w_x\) makes this conditioning legitimate; repeated marks are included and zero-pair-mass channels are omitted before division. Its attribution as an inherited switching consequence is appropriate.

On positive source support, \(F_x\ge w_x>0\), so every denominator in (9) is legitimate. The identities
\[
\sum_x\nu_x=1,\qquad \sum_x\nu_xm_x=\delta,\qquad
E_QZ=1,\qquad \sum_x\nu_xr_x(A)=V_A/V
\]
follow by direct contraction. In particular, \((w_x/F_x)p_x=\nu_x\), which proves the first equality in (10) without changing the visit law. Expanding \((1-r_x)^2\) gives the exact remaining equality. Summing (8) and applying Jensen to \(m_x\) yields every step of (11). Thus \(ZQ\) is a probability measure with the stated loss mean. As a normalization check, independent spins give \(r_x=\mathbf1_{\{x\notin K\}}\), \(m_x=p_x=L_x=w_x^2/V\), and equality in the lower weighted bound.

## Gaussian core

Put \(H_N(x)=w_N(x)U_N(x)\). Exact translation of all four tensor labels expresses \(H_N(x\pm z)\) using the same nonnegative summands as \(H_N(x)\), multiplied by
\[
e^{-2|z|^2/N^2}e^{\mp z\cdot(a+b+c+x)/N^2}.
\]
Adding the two signs produces twice a hyperbolic cosine, proving (12) with exactly the factor two in the exponent. Summing over all integer \(z\) makes each left-hand sum equal to \(D_N\), and proves (13). Absolute convergence follows already from bounded spin cumulants and \(w_N\in\ell^1\). Elementary lattice counting gives \(S_N\asymp N^3\) for \(N\ge1\).

For \(|x|_\infty\le LN\), positivity on \(x+\Lambda_N\) gives
\[
F_N(x)\ge e^{-3(L+1)^2/2}\chi_N,\qquad
w_N(x)\ge e^{-3L^2/2}.
\]
For the variance bound, partition into disjoint lattice cubes of side \(\lfloor N\rfloor\). Their diameter in the maximum norm is at most \(N\), so each unweighted cube sum has variance at most \(N^3\chi_N\). Entrywise covariance positivity bounds each weighted cube sum by its coefficient supremum times this standard deviation. The sum of the Gaussian suprema is bounded uniformly in \(N\ge1\), since \(\lfloor N\rfloor/N\ge1/2\). The \(L^2\) triangle inequality therefore gives \(V_N\le CN^3\chi_N\). Consequently
\[
m_N(x)\le\delta_N\frac{V_N}{S_Nw_N(x)F_N(x)}\le C_L\delta_N.
\]
This argument requires translation invariance and fourth-tensor positivity in the original state, with no covariance power law or defect norm.

At fixed \(N\), the Gaussian coefficient sum and all fixed-degree moments are finite. Deterministic coefficient tails, followed by free-volume convergence on finite supports, give the stated convergence of \(V,D,F_x,U_x\). A fixed observation core contains finitely many vertices, and each limiting \(F_x\) is strictly positive. The finite conditional inequality may therefore be bounded by \(2m_{N,H}(x)\), maximized on this finite core, and then passed to the outer-box limsup. This proves (15). Translation invariance is never applied inside a finite free box or a random remainder. The order of exhaustion before varying \(N\) is explicit and sufficient; no convergence of whole current components is inferred from spin-moment convergence.

For (15a), the specified experiment with two independently chosen source pairs and two sourced currents, conditioned on one complete component containing all four marks, has conditioning probability \(D/(2V^2)=\delta\). Its component law is therefore precisely the intrinsic quartic law in the annealed input. The old visitation bound becomes
\[
R(x\in S)\le\frac{4F_xU_x}{D}=\frac{4p_xm_x}{\delta}.
\]
For positive \(F_x\), division by \(Q(x\in K)=p_x\) gives the ratio bound \(4m_x/\delta\). For \(F_x=0\), both visitation probabilities vanish. At fixed Gaussian scale, the coincident-label terms give \(D_N\ge2\sum_xw_N(x)^4>0\), and the core has positive limiting \(p_x\). Moment convergence and (14) therefore yield the stated finite-core limsup ratio with constant \(C_L\). This is only a comparison of one-vertex occupation probabilities; it supplies no domination of full component laws or loss-weighted component observables.

## Compact plateau

For the source in (16), choose a smooth compact envelope equal to at least one on both \(J\) and the bounded union of the translated source supports \(\operatorname{supp}f+J-I\). Translating by the exact integer vector \(y-x\) yields
\[
U_{w_N}(x)\le\|f\|_\infty^3U_{g_N}(y),\qquad y\in NJ\cap\mathbb Z^3.
\]
There are order \(N^3\) such \(y\), and their sum is at most \(D(g_N)\) because \(g_N\ge1\) there. This verifies the first averaging step without requiring regularity of the cumulant tensor in its endpoint.

The inherited fourth-root Minkowski bound has a valid stated input: fixed-pair fourth-cumulant slice positivity gives the positive-source four-linear Hölder inequality, hence \(D(u+v)^{1/4}\le D(u)^{1/4}+D(v)^{1/4}\). A finite cover by translates of a smaller cube where \(f\) has a positive lower bound, with a margin before lattice rounding, gives \(g_N\le C\sum_{j=1}^k\tau_{z_{j,N}}w_N\). Tensor positivity, that Minkowski bound, and translation invariance imply \(D(g_N)\le C_{f,g}D(w_N)\) for all sufficiently large \(N\). Thus (16) follows with the credited dependency.

The plateau susceptibility comparison also needs no exponent. If \(\Gamma_n^2\) is the variance of the spin sum on a lattice cube of side \(n\), its overlap formula and a cover of a side-\(2n\) cube by eight translates give
\[
2^{-6}n^3\chi_n\le\Gamma_n^2\le n^3\chi_n.
\]
Covering a side-\(N\) cube by finitely many cubes of side proportional to \(rN\), then applying the \(L^2\) triangle inequality, proves \(\chi_N\le C_r\chi_{rN}\) for each fixed \(r>0\), with harmless integer rounding. On an inner positive plateau this gives \(F_N(x)\ge c_f\chi_N\), while a compact-support cube cover gives \(V_N\le C_fN^3\chi_N\). Combining these inequalities with (16) proves the compact version of (14), and the same fixed-core exhaustion proves its version of (15).

## Remaining moment and scope

On \(\{\delta Z\ge a\ell\}\), one has \(\ell^2\le(\delta/a)\ell Z\). Taking expectations and using (11) proves (17), with the displayed strict exceptional event accounting for the complement exactly. For fixed \(a>0\), the first term is \(O(\delta^2)\); the loss-weighted exceptional term is an additional requirement. A lower ordinary quantile for \(Z\) does not control that term, because it need not describe the records carrying \(E_Q\ell^2\).

The annealed sixth-order identity gives exactly \(T/(DV)=6E_Q\ell^2/\delta+2E_R\ell\). The inherited visitation theorem indeed supplies \(E_RZ\le4\) for the separate quartic-component law, and does not identify that law with \(Q\). Hence even a strengthened squared-loss estimate must still address the quartic loss term before implying \(T/(DV)=O(\delta)\). The note correctly claims neither this ratio bound nor an improved relative-deletion horizon.

The singleton hit formula, native cubic profile, replica field identity, accepted-pair symmetry, fourth-root norm, and quartic visitation bound are credited as inherited inputs. The exchange identity, its conditional and weighted consequences, and the spatial profile estimate are the deductions audited here; this review makes no literature-priority claim. All statements preserve the original source and the complete augmented deletion law. They supply no positive limiting defect, normalization primitive, or conformal-limit conclusion.
