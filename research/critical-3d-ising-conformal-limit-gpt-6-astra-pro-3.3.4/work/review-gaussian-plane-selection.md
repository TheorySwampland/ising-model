# Independent review of full-Gaussian plane-contact selection

Date: 2026-10-07, batch 9. Reviewer: augmentation_bridge, not the author of [gaussian-plane-selection.md](gaussian-plane-selection.md).

**Verdict: PASS for GP1–GP16 with the stated all-real-scale count selection, selected-radius hit and concave-count selections, and ordered finite-volume limits.** The complete frozen manuscript was covered, and all new estimates, normalization factors and quantifiers were independently reconstructed. No mathematical correction is required.

| Frozen main-file identity | Value |
| --- | --- |
| SHA256 | 30a1af8f633f76ee282406a458e674a05fa8a7a3e9c546930aebc050507c92e8 |
| Git blob | 6bfcb2deaa076bb260b6b2414c0d7279f7d157c4 |
| Bytes / lines | 11,583 / 201 |
| Status at review freeze | Author proof complete; independent non-author review pending |

GP1–GP15 were read completely at SHA256 4fb39cb4c1c16833ee9b58cd2272c883b99eb73925a924efe98ae767c8df5723. The final GP16 addition was then read completely, with exact text comparison verifying that the preceding and following text stayed unchanged. The reviewed text retains explicit source sets \(\{a\}\triangle\{b\}\) and states correctly that the finite loss and visited-loss denominators use the original variance. Subsequent selection densities have their own displayed normalization. The author and reviewer exchanged the intended scope and the uniform-strength issue; this is a separate reconstruction, not blind refereeing.

Administrative readback: the final main header links this passed review. The 11,610-byte, 201-line version has SHA256 9695090fc7f25e491047598295aaa750b641db09e7bacc179419c27ccbb93992 and Git blob 6e37961c8ea4dd128cf34f843b12dfa25a242a33. Exact comparison found only the third-line header change. A further readback of the source-pair mass in Section 4 confirmed the single-orientation definition discussed in review Section 5 below; the frozen proof identity above remains unchanged.

## 1. Sources read and adopted scope

The four fixed peer sources used by the manuscript were covered in full, with these identities checked through the GitHub plugin:

| Fixed source | Blob |
| --- | --- |
| [visited-deletion-loss.md at 52d694c](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss.md) | 5643076271f091a8193151ca2ae1a05f827703af |
| [visited-deletion-loss-review.md at 52d694c](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss-review.md) | 960e68a101120ee0bda96261af24d00cc0a3dbf6 |
| [plane-vacuum-clearing.md at 240b360](https://github.com/TheorySwampland/ising-model/blob/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md) | e39f83ea54d14ea2c8072afc47f96e87500d5aed |
| [plane-vacuum-clearing-review.md at 240b360](https://github.com/TheorySwampland/ising-model/blob/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing-review.md) | fd4ba969ad4997a03efcac111257d45c693eabc5 |

The visited main and review were read completely during the immediately preceding PB audit. For the refreshed plane main, the finite-identity through smooth-source block of 10,230 characters and the final ordered-exhaustion/source block of 4,395 characters were compared exactly with the previously fully read 52d version and found identical. The updated header, all three inserted sections, and all review supplements were read completely. The earlier review prefix of 7,909 characters was unchanged. Thus the new query obstruction, compact-source selection and whole-plane localization were inspected in context rather than inferred from titles.

The Gaussian spatial averaging used here is exactly visited (13), whose proof was reconstructed below. The selected endpoint contact quantile and fixed-endpoint component passage are adopted with the hypotheses and source chain in the fully read plane main and review. This audit does not claim a new full primary-paper reconstruction of the entire upstream SQ theorem. Its count-selection result does not use SQ. The unrelated query obstruction and whole-plane patch estimates are not additional hidden premises for GP10.

The reviewer had already completely audited PB1–PB44 and wrote [review-plane-clearing-bridge.md](review-plane-clearing-bridge.md). The Gaussian variance and endpoint comparisons used in GP4 were independently recomputed here for \(R=\lfloor N\rfloor\), including \(N\in[R,R+1)\).

## 2. GP1–GP3: the exact original finite law

The source pair has the probability \(w_N(a)w_N(b)G_H(a,b)/V_H\). Its two currents have boundaries \(\{a\}\triangle\{b\}\) and \(\varnothing\); the entire marked component is retained. For repeated labels the parity is empty, but the labelled vertex is still in the component. Thus GP3 concerns the augmented complete component of the original source pair, not the smaller component of a single current.

Every loss is
\[
 \ell_H=1-V_w(H\setminus K)/V_H
\]
with the original finite-box source coefficients and the original \(V_H\). Ordinary GKS makes it a number in \([0,1]\). Source extinction gives loss one without creating a zero denominator.

The singleton switching contraction gives \(p_z=F_H(z)^2/V_H\). The one-deletion identity gives \(E_Q\ell_H=\delta_H\). Finally the finite visited-loss theorem gives
\[
 L_z\le2m_z,\qquad
 m_z=\frac{U_H(z)}{2V_HF_H(z)}.
\]
Since \(F_H(z)\ge w_N(z)>0\) on the observed plane,
\[
 E_Q[\ell_H\mathbf1_{\{z\in K\}}]
 =p_zL_z
 \le\frac{F_H(z)U_H(z)}{V_H^2}.
\]
The factor two cancels exactly. The bound neither replaces \(V_H^2\) by a remainder variance nor creates a quartic defect under a selected law.

## 3. GP4–GP8: all-scale Gaussian bounds and a single finite-volume tail

For every real \(N\ge1\), \(R=\lfloor N\rfloor\) satisfies \(N/2\le R\le N\). Cube overlap and finite cube covers give the actual-state comparison
\[
 \Gamma_R^2\asymp R^3\chi_R,\qquad
 \chi_{\lceil LR\rceil}\le C(L+1)^3\chi_R.
\]
The Gaussian has a uniformly positive plateau on a scale-\(R\) cube. Its coefficient suprema on translated such cubes have a uniformly summable Gaussian tail. GKS for nonnegative coefficient envelopes and the \(L^2\) triangle inequality therefore give \(V_N\asymp R^3\chi_R\).

For \(z\in\Pi_R\), restrict the endpoint sum to \(x\in z+[-R,R]^3\). There \(|x|^2\le9R^2\), so the quoted bound \(w_N(x)\ge e^{-6}\) is conservative and valid. This proves \(F_N(z)\ge c\chi_R\). The shifted-Gaussian upper bound in GP4 and the susceptibility cover bound yield \(F_N(z)\le C\chi_R\) by dyadic shells. None of these estimates requires selected radii, a power-law asymptotic, or translation invariance inside a finite or punctured graph.

For GP5, write the nonnegative fourth-cumulant tensor as \(\mathcal D(a,b,c,z)\). In
\[
 A_N(z)=w_N(z)\sum_{a,b,c}w_N(a)w_N(b)w_N(c)\mathcal D(a,b,c,z),
\]
translate all four labels by \(u\) and by \(-u\). The two Gaussian multipliers are
\[
 e^{-2|u|^2/N^2}
 e^{\mp u\cdot(a+b+c+z)/N^2}.
\]
Their sum is at least \(2e^{-2|u|^2/N^2}\). Summing the resulting inequality in \(u\), and using \(\sum_zA_N(z)=D_N\), proves
\[
 A_N(z)\le D_N/S_N,\qquad
 S_N=\sum_ue^{-2|u|^2/N^2}\asymp N^3.
\]
The exponent has the correct factor two. Bounded spin cumulants and the \(\ell^1\) Gaussian justify the source sums. On \(\Pi_R\), \(w_N(z)\ge e^{-1}\), so \(U_N(z)\le CD_N/R^3\).

Since \(|\Pi_R|\asymp R^2\), the two estimates in GP6 have exactly the orders
\[
 \frac{\sum_{\Pi_R}F_N^2}{V_N}
 \asymp \frac{R^2\chi_R^2}{R^3\chi_R}
 \asymp t_R,
\]
\[
 \frac{\sum_{\Pi_R}F_NU_N}{V_N^2}
 \le C\,\frac{R^2\chi_R(D_N/R^3)}
                   {R^6\chi_R^2}
 \le C\delta_N t_R.
\]
Here \(t_R=\chi_R/(R+1)\), and \(a_Rt_R=1\) remains exact.

At fixed \(N\), all source sums of the degrees used in GP7 converge by first truncating the deterministic Gaussian tail and then using free-volume spin convergence on finite supports. Positivity of the fourth tensor gives
\[
 D_N\ge2\sum_xw_N(x)^4>0
\]
from the four-coincident-label terms. This is positivity at a fixed scale; it is not a nonvanishing limiting amplitude.

The passage from GP6 to GP8 can be made explicitly multiplicative despite the absence of a uniform exhaustion rate. If \(T_N\le C_0\delta_Nt_R\), choose the outer-box threshold so that
\[
 |T_H-T_N|\le\delta_Nt_R,\qquad
 \delta_H\ge\tfrac12\delta_N.
\]
Then \(T_H\le2(C_0+1)\delta_Ht_R\). Likewise the positive limiting contact mean permits a fixed fractional error in that mean. The constants are universal; the threshold is allowed to depend on \(N\). This proves precisely GP8, without assuming finite-box quartic monotonicity or a bound uniform in \(N\) for that threshold.

## 4. GP9–GP10: count selection at every real scale

The finite plane has a positive contact mean because each of its vertices has positive original visit probability. Hence the density
\[
 \frac{dQ_H^{\rm count}}{dQ_H}
 =\frac{\mathcal M_R}{E_{Q_H}\mathcal M_R}
\]
is well defined and integrates to one. Its mean loss is exactly the ratio of the two quantities controlled in GP8:
\[
 E_{Q_H^{\rm count}}\ell_H
 =\frac{E_{Q_H}[\ell_H\mathcal M_R]}
        {E_{Q_H}\mathcal M_R}
 \le C\delta_H.
\]
Taking the fixed-\(N\) outer-box limit superior gives GP10. This proves the stated all-real-scale quantifier, including scales outside the selected sequence. No lower contact quantile is used.

The theorem is formulated using finite \(Q_H\) laws followed by an ordered limit superior. It does not require a separately constructed full infinite-Gaussian component law, and it does not identify count selection with a new spin Gibbs measure.

## 5. GP11–GP12: the same original source before taking any strength supremum

For the hit-selection result, the restriction is that the integer \(R=\lfloor N\rfloor\) belongs to the selected sequence. The contact quantile concerns every cross pair in \(A_R^+\times A_R^-\) and the normalization \(a_R=(R+1)/\chi_R\). It is unchanged when the Gaussian source scale ranges over \([R,R+1)\).

On those blocks \(w_N\ge e^{-9}\). The original ordered-pair mass of the single orientation \(A_R^+\times A_R^-\) therefore has the lower bound
\[
 \alpha_H\longrightarrow\alpha_N
 \ge\frac{cR^6h_R}{CR^3\chi_R}\ge c'>0.
\]
There is no missing factor two: only this one positive portion of the full original pair sum is needed. In this GP manuscript, \(\alpha_H\) is explicitly the single-orientation sum displayed above; the total mass of both ordered orientations would be \(2\alpha_H\). This differs from the peer plane note's compact-source mixture coefficient \(2C_H/V_H\), which includes both orientations from its definition. The denominator here is the full \(V_H\), and neither the source nor its loss is replaced by a cross-block source.

At fixed \(N,R\), the cross-endpoint set is finite. The cited component passage gives convergence of each finite-valued plane count. Thus every cross pair has the same reduced positive quantile on a sufficiently large outer-box tail. Taking the maximum of the finitely many thresholds and also enforcing \(\alpha_H\ge\alpha_N/2\) yields GP12.

Most importantly, this argument fixes one count event \(a_R\mathcal M_R\ge b\). Its threshold has no dependence on \(\lambda\). This supplies the uniform finite-volume tail needed for GP15, rather than merely convergence for each separate positive strength. Only these finitely many cross endpoints need current-component convergence; all remaining full-Gaussian source terms stay in nonnegative sums or convergent spin moments.

## 6. GP13–GP15: uniform independent-mark-hit selection

Independent marking has conditional hit probability
\(g_\lambda(K)=1-e^{-\lambda a_R\mathcal M_R(K)}\).
Bayes' rule, followed by marginalizing the marks, therefore gives exactly GP13. The conditioning changes the component law by the displayed density, while \(\ell_H\), \(V_H\) and \(\delta_H\) continue to refer to the original Gaussian source.

On the single finite-volume tail from GP12,
\[
 p_{\lambda,H}\ge c(1-e^{-b\lambda})
 \ge c(1-e^{-b})\min\{1,\lambda\}.
\]
The second inequality follows from concavity between zero and one and monotonicity above one. Thus the denominator is positive for every \(\lambda>0\), with a bound uniform as the strength approaches either endpoint of that range.

The two separate numerator estimates are
\[
 E_Q[\ell_Hg_\lambda]\le E_Q\ell_H=\delta_H,
 \qquad
 E_Q[\ell_Hg_\lambda]
 \le\lambda a_RE_Q[\ell_H\mathcal M_R]
 \le C\lambda\delta_H.
\]
Combining and dividing proves the claimed \(C\delta_H\) bound with one constant for every positive \(\lambda\). Taking the strength supremum on this same tail and only then the fixed-\(N\) outer-box limit superior is valid. The conclusion permits deterministic strengths depending on \(H\) and \(N\); it is not an assertion about a strength chosen from the realized component.

At fixed \(H,N\), the small-strength statement is also correct:
\[
 \frac{g_\lambda}{\lambda a_R}\longrightarrow\mathcal M_R,
 \qquad
 0\le\frac{g_\lambda}{\lambda a_R}\le\mathcal M_R.
\]
Dominated convergence gives convergence of the normalizers to \(E_Q\mathcal M_R>0\), and then convergence of the densities in \(L^1(Q_H)\). This is the asserted total-variation convergence to count selection. No uniformity in \(N,H\) of this small-strength limit is claimed, and strength zero itself is not a conditioning law.

## 7. GP16: the entire nondecreasing concave class

Let \(n=|\Pi_R|\) and \(s=bt_R\). The single event in GP12 has positive probability, so \(0<s\le n\). If \(f:[0,n]\to[0,1]\) is nonzero, nondecreasing and concave with \(f(0)=0\), then \(f(n)>0\) and
\[
 f(s)\ge(s/n)f(n)>0.
\]
Thus every denominator used in the displayed comparison is legitimate, even when the functions vary with the scale or outer box.

For \(u\le s\), monotonicity gives \(f(u)\le f(s)\). For \(u\ge s\), concavity applied to \(s=(s/u)u+(1-s/u)0\) gives \(f(u)\le(u/s)f(s)\). Consequently
\[
 E_Q[\ell_H f(\mathcal M_R)]
 \le f(s)\left(E_Q\ell_H+\frac{E_Q[\ell_H\mathcal M_R]}s\right)
 \le (1+C/b)\delta_H f(s),
\]
whereas
\[
 E_Q f(\mathcal M_R)
 \ge f(s)Q(\mathcal M_R\ge s)\ge c f(s).
\]
Division proves GP16 with one constant independent of \(f\). The same \(H_0(N)\) works because both the joint first-moment bound and this one quantile event were fixed before choosing \(f\). One may therefore take the supremum over the complete deterministic class inside the finite-volume tail, followed by the outer-box limit superior. This is a supremum of expectations under the displayed deterministic selections, not a random choice of \(f\) after seeing the component.

The linear member reproduces count bias; that member already has the stronger all-scale theorem GP10. General concave-count selection in GP16 still requires selected \(R\). The proof does not estimate a general nonconcave or spatial-arrangement-dependent selection.

## 8. Verdict and remaining scope

All GP1–GP16 statements pass. The count-bias bound holds at every real source scale after its own free exhaustion. The hit-selection and nondecreasing concave-count bounds hold uniformly over their full displayed classes when the integer plane radius is selected, with each supremum taken before the outer-box limit superior. All selections retain the full original Gaussian, all current multiplicities, repeated source labels and the original loss normalizer.

On a branch where the original fourth deficit tends to zero, these explicitly selected single-component mean losses tend to zero as well. This is compatible with PB's positive cumulative loss over a growing deletion history. It gives no bound for an arbitrary loss-dependent tilt, no control of the same selection on random punctured remainders, and no improved deletion horizon.

No numerical checker, current cutoff, simulation or fitted exponent was used in this review. The proof consists of the exact finite identities, the reconstructed Gaussian spatial inequality, and the explicitly ordered limiting argument. It does not prove a positive macroscopic fourth amplitude, a Gaussian magnetic limit, fixed-power normalization, uniqueness or full conformal covariance.
