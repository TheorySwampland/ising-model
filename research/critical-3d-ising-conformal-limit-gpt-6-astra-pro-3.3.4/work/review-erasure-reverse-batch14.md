# Independent audit of the credited complete-erasure lower reconstruction

2026-10-08 UTC, batch 14. Reviewer: native14. Author under review: erasure14. **PASS for the full EL1–EL20 lower proof and its countable construction, conditional only on the explicitly retained lattice/SQ/native-floor inputs. No correction to the frozen author manuscript is required.** EL21–EL22 are checked as a conditional combination, with a participation qualification stated below.

The reviewed manuscript is [erasure-binder-lower-reconstruction-batch14.md](erasure-binder-lower-reconstruction-batch14.md), frozen author v1: 17,464 UTF-8 bytes, 259 LF, SHA-256 `9ec6066941d34a94daa36a5cb7c04987e2692f39fd9b3cc66c969e4a3e4b5923`, Git blob `a96ce0bfbcd4946d5dcd4b498525f325cd4160e4`. Its entire text was read. The reviewer had no part in developing EL1–EL20. Before this manuscript was frozen, however, the reviewer sent the coordinator the observation that the adopted native floor absorbs EC8's explicit spatial remainder. Therefore the matching step in EL21 is **not counted as independent of its formation** by this review. Its algebra and the EL22 quantifiers are reconstructed in §7; a separate nonparticipant can cover that short combination.

The two original mathematical sources were read in full before the author proof was audited:

| Original source at commit `6e7c48b5a02105e248f7ca77c085e90682216006` | Bytes / LF | Git blob | Use in this audit |
|---|---:|---|---|
| [3.3.2 CG, complete-mask-cubic-gain](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-mask-cubic-gain.md) | 22,876 / 392 | `928d5da185b7ce6eddb3fa32dbb8e68ee253c194` | Full original mask-linear construction, forced-three estimate, fourth signal, and fixed-scale construction. |
| [3.3.2 CM, complete-mask-relative-calibration](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-mask-relative-calibration.md) | 16,153 / 353 | `5d294317a0bbc247aebcc3e14108e584c2c64622` | CM7–CM9's independent-mask variance upper bound, including every constant and the original normalization. |

Their cached bytes were independently checked against the complete frozen tree `4b5a1f1e4a40e53cc5f52914f865fc4469513685`. Full reading is not a new review claim for CG's imported highest-degree coercivity theorem, CM's variance lower theorem, or their separate all-real-scale Binder chain. None is needed below. The original CG/CM lower mechanism retains its attribution; the new author manuscript specializes it to the already retained SQ source and combines it with EC.

## 1. The experiment and the complete benchmark are preserved

Use exactly EL1: the original critical free zero-field spin law, positive full Gaussian weights \(w_i\), target \(X=\sum_iw_i\sigma_i\), variance \(V\), potential \(F=Gw\), \(\lambda=F_0\), and \(D=-\kappa_4(X)=2\delta V^2\). The independent mask probabilities are the original rational probabilities
\[
\pi_i=\frac{\alpha w_i/\lambda}{1+\alpha w_i/\lambda}.
\tag{ER1}
\]
No conditional spin or current law replaces this law. In particular, conditioning on inclusion of three deterministic sites later is only a way to evaluate a sum under ER1.

For each finite realized mask \(B\), \(G_B\) is positive definite. One direct check of the retained coercivity is to condition alternately on the two checkerboard complements in a finite free box. Conditional spin variances on the unconditioned color are at least \(\operatorname{sech}^2(6\beta_c)\). Taking the larger of the two resulting bounds gives
\[
u^{\mathsf T}G_Bu\ge\eta\lVert u\rVert_2^2,
\qquad \eta=\tfrac12\operatorname{sech}^2(6\beta_c).
\]
Fixed-site moment limits preserve this inequality. Thus the actual complete linear projection is
\[
L_B=P_BX=F_B^{\mathsf T}G_B^{-1}\sigma_B.
\tag{ER2}
\]
All observed sites occur in this projection, with arbitrary dependence of the coefficients on the full mask. Mask-only affine terms add nothing, since the mask is independent of the zero-mean spin field. The two-site principal matrix also gives \(0\le G_{ij}\le1-\eta\) for distinct sites.

Put \(c_i=w_i/\pi_i\), and let \(U_B^0\) be the ordered distinct-site cubic of EL9. The repeated-label terms in \((\sum_{i\in B}c_i\sigma_i)^3\) are linear because \(\sigma_i^2=1\); removing them therefore leaves its projection residual unchanged. For \(H_B=(I-P_B)U_B^0\), the variable \(h=1_{\mathsf G}H_B\) is orthogonal to **every** square-integrable mask-adaptive linear predictor, by conditioning on the full mask first. The complete direct-sum linear benchmark is consequently the same before and after adding \(th\).

With \(b=E[Xh]\), \(S=Eh^2\), the exact score identity is
\[
2E[X(L_B+th)]-E(L_B+th)^2-Q_{1,E}=2tb-t^2S.
\tag{ER3}
\]
The complete erasure posterior dominates this admissible predictor. For \(S>0\), optimizing the one scalar \(t\) yields \(\Delta_E\ge b^2/S\). This is above the full original linear optimum, including its original value on bad masks. It does not use an ordering of Gaussian and erasure nonlinear gaps.

The source conversion from CG/CM is exact: their normalized target is \(X/\sqrt V\), their raw cubic and residual are \(V^{-3/2}U_B^0\) and \(V^{-3/2}H_B\), their signal is \(b/V^2\), their variance is \(S/V^3\), and their fourth deficit is \(D/V^2=2\delta\). Their trial gain is therefore the unnormalized gain divided by \(V\).

## 2. Forced-three row control: both the local budget and the far budget close

The good event is the original full-mask event
\[
\mathsf G=\left\{\sup_{z\in B}\sum_{x\in B\setminus\{z\}}G_{zx}\le q_0\right\},
\qquad q_0=1-\eta/2<1.
\]
On this event, the Neumann series for \(G_B=I+(G_B-I)\) gives \(\lVert G_B^{-1}\rVert_{\infty\to\infty}\le(1-q_0)^{-1}\). Since \(F_i\le\lambda\), this proves EL6. It requires no entrywise sign for the inverse.

Fix \(h=\lceil R^{1/12}\rceil\) and a deterministic set \(I\) of at most three sites separated by more than \(4h\). After conditioning on \(I\subset B\), all other bits retain their original independent laws. Write \(m=\sum\pi_i\), \(v_h=C\alpha h^3/\lambda\). Every deterministic \(h\)-ball has unforced inclusion mass at most \(v_h\).

A selected root with two distinct selected neighbors within \(h\) gives an ordered local triple. For no forced vertex, summing the root's original inclusion probability and the two neighbor probabilities costs \(Cmv_h^2\). With one forced vertex in the root position the cost is \(Cv_h^2\). With that vertex in a neighbor position, sum first over roots within \(h\) of it, costing \(v_h\), and then over the other neighbor, costing another \(v_h\). Multiply by the at most three forced vertices and fixed ordering factors. A local triple has diameter at most \(2h\), so it cannot contain two of the forced sites. Hence
\[
P(\text{a local bad root}\mid I\subset B)\le C(m+3)v_h^2.
\tag{ER4}
\]
In particular, a forced root never receives an artificial factor \(\pi_z\), and the \(+3\) cannot be dropped.

For a fixed root \(z\), let \(Z_z\) be the sum of unforced selected entries at distance greater than \(h\). The retained potential bound gives \(EZ_z\le\alpha\); each summand is at most \(K/h\) by the actual infrared bound. Choose \(s=h/K'\) so that \(sG_{zx}\le1\) in this sum. Independence and \(e^u-1\le(e-1)u\) for \(0\le u\le1\) give
\[
\log Ee^{sZ_z}\le(e-1)s\alpha.
\]
For one fixed sufficiently small upper strength, Markov's inequality gives \(P(Z_z>\eta/4)\le e^{-ch}\). If \(z\) is unforced, its own bit does not enter \(Z_z\); the bound is unchanged after forcing the root selected. The deterministic contribution of forced far sites is at most \(3K/h\le\eta/8\) on one fixed scale tail. Outside ER4, there is at most one near neighbor, contributing at most \(1-\eta\). The entire row is then at most \(1-5\eta/8<q_0\) unless this far event occurs. Summing root probabilities, with at most three deterministic forced roots, gives
\[
P(\mathsf G^c\mid I\subset B)
\le C(m+3)\left\{(\alpha h^3/\lambda)^2+e^{-ch}\right\}.
\tag{ER5}
\]

Using the exact SQ bounds \(W\asymp R^3\), \(\lambda\ge cR^{3/2}\), and \(m\le\alpha W/\lambda\), its two near contributions are respectively \(C\alpha^3R^{-1}\) and \(C\alpha^2R^{-5/2}\). The far contribution is at most \(C(1+\alpha R^{3/2})e^{-cR^{1/12}}\). Thus ER5 is \(O(R^{-1})\) uniformly over the entire fixed interval \(0<\alpha\le\alpha_1\). No lower bound on the strength occurs in this calculation. This proves EL7–EL8, including the conditional rather than merely unconditional budget needed for the signal.

## 3. The fourth signal has no hidden inverse power of the strength

Let \(U=-\kappa_4\ge0\), including repeated occurrences. For a distinct observed triple, \(X-L_B\) is orthogonal to each of its three spins. All three disconnected pairings therefore cancel exactly, giving
\[
E[(X-L_B)\sigma_i\sigma_j\sigma_k]
=-U_X(i,j,k)+\sum_{z\in B}b_{B,z}U(z,i,j,k).
\tag{ER6}
\]
The signs of \(b_{B,z}\) are not fixed. Their absolute bound is used only after this exact cancellation.

For the first term, inclusion probabilities cancel against \(c_ic_jc_k\). The resulting nonnegative sum has weights \(w_iw_jw_kU_X(i,j,k)\) times \(P(\mathsf G\mid i,j,k\in B)\). Its unrestricted sum, including repeated feature labels, is the original \(D\). The channel estimate \(U_X(i,j,k)\le2F_jG_{ik}\) gives, for one specified near pair \(j,k\),
\[
\begin{aligned}
\sum_{i,j,k:\,|j-k|_\infty\le4h}w_iw_jw_kU_X(i,j,k)
&\le2\sum_jw_jF_j\sum_{|k-j|_\infty\le4h}w_kF_k\\
&\le CV\lambda h^3\le CV^2h^3/W.
\end{aligned}
\tag{ER7}
\]
A union over three pair choices covers every repeated feature label. On the remaining distant triples ER5 is applicable. If \(A\) denotes the positive retained first term, positivity gives
\[
0\le A\le D,\qquad D-A\le p_{R,\alpha}D+CV^2h^3/W.
\tag{ER8}
\]
The source occurrence inside \(U_X\) is fully retained; it is neither forced nor required to be distinct from the three features.

For the regression occurrence \(z\notin\{i,j,k\}\), bound \(1_{\mathsf G}|b_{B,z}|\le2\lambda/\eta\), take absolute values, and discard the good indicator. Four distinct flags are now present. Averaging them leaves precisely one factor \(\pi_z\) after the three feature cancellations, so
\[
|\text{outside regression contribution}|
\le\frac{2\lambda}{\eta}\sum_{z,i,j,k} \pi_z w_iw_jw_kU(z,i,j,k)
\le\frac{2\alpha}{\eta}D.
\tag{ER9}
\]
The restriction that these four indices be distinct may be dropped only because the final sum is nonnegative.

If \(z\) is a feature occurrence, the corresponding flag is already present and is counted once. The identity \(U(i,i,j,k)=2G_{ij}G_{ik}\), summed over the three positions and then over all indices, gives
\[
|\text{inside regression contribution}|
\le C\lambda\sum_iw_iF_i^2
\le C\lambda^2V.
\tag{ER10}
\]
There is no fourth inclusion probability in this expression. There is also no residual inverse inclusion factor. In particular, this term stays additive in \(\lambda^2V\) when \(\alpha\\) is extremely small.

Combining ER6–ER10 recovers exactly EL16. Its relative form uses the same-SQ floor, as explicitly declared by the author:
\[
\frac{\lambda^2V}{D}=\frac{\lambda^2}{2\delta V}
\le C\frac{\lambda/W}{\delta}\le CR^{-1/2},
\qquad
\frac{V^2h^3/W}{D}\le C\frac{h^3}{W\delta}\le CR^{-9/4}.
\tag{ER11}
\]
Here \(V\ge c_0\lambda W\), \(\lambda/W\le C/R\), and \(\delta\ge c_1R^{-1/2}\) all concern the same original source and the same SQ list. Together with ER5 this yields
\[
\left|b/D+1\right|\le C(\alpha+R^{-1/2}).
\tag{ER12}
\]
Choose one \(\alpha_1>0\) with \(C\alpha_1\le1/4\), and then one scale threshold with \(CR^{-1/2}\le1/4\). The resulting \(b\le-D/2<0\) holds for every positive strength below \(\alpha_1\), regardless of its decay or oscillation. No “sufficiently large scale depending on \(\alpha\)” is hidden in this passage.

## 4. The four independent-mask variance sectors and their constants

The sole Ising moment input for this part is ordinary Wick domination for a positive magnetic source:
\[
EX^2=V,\qquad EX^4\le3V^2,\qquad EX^6\le15V^3.
\tag{ER13}
\]
For completeness, the finite switching recursion was reread in [gaussian-detection-repair, §4](gaussian-detection-repair.md) and [contact-removal, §1](contact-removal.md). For distinct source marks \(A\ni x_1\), switching expresses \(G_{1j}S_{A\setminus\{1,j\}}\) as \(S_A\,P^{A,0}(x_1\leftrightarrow x_j)\). The first marked component contains another source, so summing over \(j\) gives the one-mark pairing upper recursion. Induction bounds the moment by its Wick sum. Attaching a separate leaf to every labelled occurrence, then taking its coupling to infinity, includes repeated marks while leaving the parent-graph marginal unchanged. Positive contraction with \(w\) gives ER13. This reasoning uses no sixth-Ursell sign and no withdrawn actual-spectator inequality. The general switching theorem itself remains the retained upstream finite identity; no new audit of its primary-paper proof is claimed.

Let \(\zeta_i=\xi_i/\pi_i-1\). Conditional on the spins, these variables are independent and centered, and the rational form of ER1 gives the exact cancellation
\[
\theta_i=w_i^2E\zeta_i^2
=w_i^2\frac{1-\pi_i}{\pi_i}=\frac\lambda\alpha w_i,
\qquad \mathcal N=\sum_i\theta_i=\frac{\lambda W}{\alpha}=\frac V{\alpha r}.
\tag{ER14}
\]
After expanding \(U_B^0\), different sets of \(\zeta\) indices are orthogonal: a nonempty symmetric difference supplies a centered factor which appears only once. This statement is applied under the original unconditioned mask expectation, after projection contraction and removal of the good indicator. It is not asserted under the good-conditioned mask.

For a given index set of size zero, one, two, or three, the coefficients are, respectively,
\[
\begin{aligned}
C_\varnothing&=\sum_{i,j,k\ {\rm distinct}}w_iw_jw_k\sigma_i\sigma_j\sigma_k,\\
C_i&=3w_i\sigma_i\sum_{\substack{j,k\ne i\\j\ne k}}w_jw_k\sigma_j\sigma_k,\\
C_{ij}&=6w_iw_j\sigma_i\sigma_j\sum_{k\notin\{i,j\}}w_k\sigma_k \quad(i<j),\\
C_{ijk}&=6w_iw_jw_k\sigma_i\sigma_j\sigma_k \quad(i<j<k).
\end{aligned}
\tag{ER15}
\]
After squaring, every spin moment term is nonnegative by GKS, including terms whose labels coincide. Thus relaxing the displayed restrictions gives the following separate bounds:

| Number of mask indices | Bound | Constant check |
|---:|---|---|
| 0 | \(EX^6\le15V^3\) | Six unrestricted magnetic factors. |
| 1 | \(9\sum_i\theta_i\,EX^4\le27\mathcal NV^2\) | The coefficient \(3\) is squared; \(\sigma_i^2=1\). |
| 2 | \(36V\sum_{i<j}\theta_i\theta_j\le18\mathcal N^2V\) | Unordered pairs cost at most one half of the square. |
| 3 | \(36\sum_{i<j<k}\theta_i\theta_j\theta_k\le6\mathcal N^3\) | Unordered triples cost at most one sixth of the cube. |

These are exactly the four CM7–CM9 contributions under the unnormalized convention. Conditional projection contraction gives
\[
\begin{aligned}
S&\le E(U_B^0)^2\\
&\le6\mathcal N^3+18\mathcal N^2V+27\mathcal NV^2+15V^3\\
&=\frac{V^3}{\alpha^3r^3}
  \left(6+18\alpha r+27\alpha^2r^2+15\alpha^3r^3\right).
\end{aligned}
\tag{ER16}
\]
All sectors are retained. A count estimate with spurious first or second factorial moments is not substituted in the very rare regime. Neither a lower variance bound nor a Gaussian observation law is needed.

## 5. The lower constant and its quantifiers are correct

Joint Cauchy–Schwarz gives \(|b|^2\le VS\), so ER12's nonzero signal already ensures \(S>0\). From \(b^2\ge D^2/4=\delta^2V^4\), ER3, ER16, \(c_0\le r\le1\), and \(\alpha\le\alpha_1\), one obtains
\[
\frac{\Delta_E}{\alpha^3V}
\ge\frac{c_0^3}{6+18\alpha_1+27\alpha_1^2+15\alpha_1^3}\,\delta^2.
\tag{ER17}
\]
The factor of four from \(D^2=(2\delta V^2)^2\) is canceled by the signal lower bound's factor \(1/4\). Thus the constant displayed in EL20 is correct. The scale threshold and the same fixed positive upper strength are independent of the chosen strength throughout. This proves the full EL1–EL20 assertion on the stated SQ tail.

This is a spatial theorem with quantitative signal retention. For example, the one-spin erasure posterior is already linear on every realized mask although its original Binder deficit is positive. It has no distinct cubic features and does not satisfy the large-scale retention argument above. The proof does not assert a universal finite-graph lower gap solely from \(\delta>0\).

## 6. The original countable record and ordered limits are justified

At fixed \(R\) and fixed \(\alpha>0\), \(\sum_i\pi_i<\infty\), so \(B\) is finite almost surely. For every finite \(u\ge0\), \(Ee^{u|B|}\le\exp((e^u-1)m)\). Also \(c_i=\lambda/\alpha+w_i\le\lambda/\alpha+1\), giving \(|U_B^0|\le C_{R,\alpha}|B|^3\) and an integrable sixth-count bound for its square. The target is bounded by \(\sum_iw_i=W<\infty\). Projection contraction yields all required joint \(L^2\) integrability.

For a growing deterministic observation window \(K\), the restricted mask \(B\cap K\) eventually equals the entire finite realized mask. The good event uses the original infinite covariance, so its indicator, finite inverse, and residual then agree exactly. Projection contraction gives an integrable dominating bound for squared residual differences; Cauchy–Schwarz handles the signal. It also makes the complete mask-linear energy and the direct-sum interpretation in §1 legitimate. Almost-sure finite support by itself would not suffice without this count domination.

Finite free-box calculations can first fix the magnetic and observation supports. The original \(V,\lambda,\pi\) remain fixed. The good rule still uses the original infinite covariance, which bounds each finite free covariance entry; no continuity at a changing row threshold is required. Fixed-site moments and uniformly invertible finite covariance matrices pass to the infinite free state. The deterministic magnetic \(\ell^1\) tail is restored at fixed \(R\); signed covariances pass by domination and nonnegative tensor sums by Tonelli. The SQ estimates and native floor are applied only to the resulting original infinite-state moments. Finally the observation window increases as above. The varying strength and scale are not moved into either passage.

These arguments close EL's §7 for the actual original experiment, including the very small-strength range. Constants depending on \(R,\alpha\) in this fixed-scale construction do not alter the uniform estimates already proved for the completed objects.

## 7. EL21–EL22: correct conditional combination, with the role boundary retained

This section checks the stated consequence of EC8 and ER17. The reviewer had already suggested its spatial-remainder absorption to the coordinator before author v1 was frozen, so this section does not claim independence from formation for that step. The nonparticipant fusion14 subsequently audited exactly the conditional EL21–EL22 combination in [review-erasure-binder-combination-batch14.md](review-erasure-binder-combination-batch14.md), with its own precise reading and scope record. EC8's entire new upper proof is not re-certified by this lower review; [review-erasure-factorial-batch14.md](review-erasure-factorial-batch14.md) separately records the reviewer's earlier limited EC audit.

The elementary fourth-moment bounds imply \(0<\delta\le1\). The adopted native floor gives
\[
R^{-1/4}\sqrt{1+\log R}\le C R^{-1/6}
\le C'\delta^{1/3}\le C'\delta^{1/(m+1)},\qquad m\ge2.
\tag{ER18}
\]
The first constant and scale threshold can be chosen independently of \(m\). The final inequality has the displayed direction because \(\delta\le1\) and \(1/(m+1)\le1/3\). This correctly absorbs EC8's spatial remainder into its \(C_m\\) term on the same SQ list. There is one common interval \(0<\alpha\le\alpha_1\le\alpha_0\); the scale tail is allowed to depend on fixed \(m\), but never on \(\alpha\).

For any subsequence of these radii with \(\delta_R\to0\), first take the supremum over that strength interval in the resulting sandwich. At each fixed \(m\), then take the scale limsup. Its upper bound is \(C(2/3)^m\); only now send \(m\to\infty\). This proves uniform collapse. Every prescribed positive strength schedule is bounded by this same supremum, even if its values decay arbitrarily fast or oscillate. Conversely, ER17 implies \(\delta_R^2\le C A_E(R,\alpha_R)\) for **each** such prescribed schedule, so its gain tending to zero forces \(\delta_R\to0\). These are the EL22 equivalences with the correct order of limits. No \(C_m\) is evaluated on a growing-degree schedule.

The logical implication from any independent positive limiting gain back to a positive Binder amplitude does not establish that premise. The result remains a characterization on selected SQ scales. It supplies neither a nonvanishing original fourth amplitude nor the fixed-power normalization, full-real-mesh uniqueness, or complete conformal covariance required by the original problem.

## 8. Exact audit coverage and retained dependencies

The strongest fragile points of the lower argument were reconstructed directly: the forced-neighbor positions and \(+3\) term; the conditional far-root sum on the full lattice; the precise inclusion cancellation in the outside and repeated regression legs; the \(V^2\), \(V^3\), and \(\alpha^3\) normalization changes; all four variance-sector constants; and the complete mask-linear direct-sum baseline. No mathematical gap was found in those steps.

The same-SQ source package and PC's already adopted native capacity floor are explicit inputs. PC §§6–8 were reread, including the finite original endpoint event and the fixed-scale source-moment passage, but the previous native-capacity upstream theorem and its primary source proofs are not newly certified by this lower review. CG/CM's all-real Binder-rate chain, CG's highest-degree coercivity, and CM's lower variance calibration are not imported. The ordinary finite switching identity, positivity, and original infrared estimate retain their prior proof provenance. EL21–EL22 additionally retain EC8/US/MP's fixed-order dependencies.

The source ledger `native14-erasure-reverse-review-sources.json` records exact cached and frozen identities, actual reading ranges, source URLs, roles, and this participation qualification. No author checker was rerun or counted as a proof audit here; this review is analytic. The existing NS v2, EC focused review, all author manuscripts, navigation files, and other units were left unchanged. No commit, reference update, or Forum action was performed by this reviewer.
