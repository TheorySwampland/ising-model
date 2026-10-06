# Review of all-degree covariance-Wick control

Date: 2026-10-06. Reviewer: Lacia, boundary-information route. The final target is [wick-hessian-control.md](wick-hessian-control.md), previously named wick-cycle-control.md. This review independently reconstructs the local amplitude argument, the full pair-diagonal theorem (P1)–(P23), and the Gaussian moment consequence (G1)–(G5). The root entry and input were read earlier in this exploration. No old unit was modified and no commit was made.

**Verdict: pass within the stated hypotheses.** The proof establishes pair-diagonal uniform integrability at every fixed unmarked covariance-Wick degree. With the additional Gaussian positive-envelope moment hypothesis, it establishes strong spatial \(L^2\) convergence to zero at every such degree. Its marked extension remains a triple-collision assertion. This review invokes the previously established matched \(L^q\) and output log-Sobolev theorems from [matched-sobolev-audit.md](matched-sobolev-audit.md); it does not claim a fresh certification of every proof in that inherited dependency.

## Cell normalization and auxiliary amplitude

The full-cell convention is necessary and is now explicit: every observed square has area \(a^2\), lies in a fixed larger bounded region, and every kernel is extended by zero. Consequently the coordinate-to-step map is exactly isometric, including repeated indices and boundary cells.

The local change is a change of squared amplitude \(w=I+\lambda P_Q\), with \(\lambda=\varepsilon^{-(2-p)}\); the signal amplitude is multiplied by \(w^{1/2}\). The equality of nonzero spectra with \(K^{1/2}wK^{1/2}\) and the local Schur bound give the asserted uniform operator bound. The four cubic trace terms have bounds

\[
C,\qquad C\lambda\varepsilon^2,\qquad
C\lambda^2\varepsilon^{6-3p},\qquad
C\lambda^3\varepsilon^{6-3p}.
\]

They are uniformly bounded for \(1<p<4/3\). In particular, mixed terms involving coordinates outside \(Q\) have been retained. The convolution estimate \(k^{(2)}(z,w)\le C(|z-w|+a)^{2-2p}\) and the integrable triangle product independently give the exponents in (12)–(14).

The matched likelihood bound first controls whitened Hermite coefficients by Gaussian hypercontractivity, then controls the unwhitened coefficients using only \(\|R^{1/2}\|\), not a dimension-dependent trace. For an unchanged mark \(U\), Hölder gives the exponent

\[
1+\frac{4(r-1)}{4-r};
\]

it is below the available \(q>1\) when \(r>1\) is sufficiently close to one. A uniform fourth moment of \(U\) therefore supplies the required fixed-degree marked bound after the amplitude change.

The tensor transformation is exact, so three selected label positions in \(Q\) cost \(\lambda^{-3}\). A cover with \(O(\varepsilon^{-2})\) enlarged squares then gives \(\varepsilon^{4-3p}\). Label positions may represent the same physical site; their multiplicities occur in the product weight and are not discarded. The restriction \(a\le\varepsilon\) is correctly retained for this cover argument.

## Native covariance and score

Association and DSS supply the entrywise statement \(0\le D_{ij}\le K_{ij}\). Together with the native Brownian filtering estimate \(M_{ij}\le(K^2)_{ij}\), this proves

\[
\mathbb E F_{ij}^2\le K_{ij}(K^2)_{ij}.
\]

No invalid Loewner domination of \(D\) by \(K\) occurs. The operator bound on \(D\) instead follows by testing entrywise domination against absolute values.

Direct expansion with \(\mathbb E[mY^{\mathsf T}]=K\) verifies

\[
s=m-KR^{-1}Y,\qquad
\nabla s=K^2R^{-1}-F,\qquad
\mathbb E ss^{\mathsf T}=M-K^2R^{-1}.
\]

The diagonal score and gradient bounds then follow from the commuting positive functions of \(K\). In particular, the step-kernel bound on the diagonal of \(K^3\) implies \((K^3)_{ii}\le Ca^2\), which is exactly the normalization needed to control both \(s_i/a\) and its gradient.

Applying the output log-Sobolev inequality coordinatewise gives uniform integrability of the squared physical score amplitude. This is stronger than its pointwise second-moment bound and is needed to exclude spatial spikes. The truncation estimate (P14) is valid by Cauchy–Schwarz over the true output law. The global score norm is uniformly Lipschitz and has bounded mean square; log-Sobolev concentration supplies every fixed finite moment. Thus the localized score outer product tends to zero in \(L^2(P;L^2(D^2))\), as claimed.

For the deterministic term \(H=K^2R^{-1}\), the decomposition \(H=K^2-K^3R^{-1}\) is also sound. Positivity and Cauchy–Schwarz bound the second term's physical kernel uniformly; this avoids assuming that \(H\le K^2\) entrywise.

## Hessian and tensor recovery

The exact identity is \(\nabla_y^2h=h[H-F+s\otimes s]\). The covariance-deficit, deterministic-kernel, and score-entropy estimates give pair-local \(L^2(P)\) smallness of the bracket, with its spatial Hilbert norm.

The transfer from \(P\) to the matched Gaussian reference uses

\[
\mathbb E_Q\|hA\|^r
\le
(\mathbb E_P\|A\|^2)^{r/2}
(\mathbb E_Qh^{r/(2-r)})^{(2-r)/2}.
\]

The permitted interval \(1<r<2q/(q+1)\) is nonempty and is the correct one. Hilbert-valued Gaussian hypercontractivity follows by Jensen from the scalar theorem, and Hermite coefficient extraction is therefore justified for the pair-localized physical Hessian.

The two physical derivatives each contribute an additional \(R^{-1/2}\). Consequently the coefficient in (P20) has \(R^{-1}\) in its first two indices and \(R^{-1/2}\) in each remaining index. These first two indices are not already unwhitened. Undoing the remaining whitening commutes with pair localization. Recovering the first two indices uses

\[
\mathcal T_N=(I+K)_1(I+K)_2C_N.
\]

The operator \(K:L^2(D)\to L^4(D)\) is uniformly bounded because \(p<3/2\). Hölder on a two-dimensional ball then gives

\[
\|\mathbf1_{\{|z_1-z_2|\le\varepsilon\}}K_1A\|_2^2
\le C\varepsilon\|A\|_2^2.
\]

The same argument handles \(K_2\), and the operator bound handles the additional \(K\) in the double correction. This recovers the physical tensor and proves (P1). The cutoff acts on physical continuum coordinates and commutes with smoothing in the Gaussian output variable. The argument includes portions of repeated-site cells when \(\varepsilon<a\); unlike the auxiliary covering argument, it needs no restriction \(a\le\varepsilon\).

## Gaussian moment consequence

Under the separately stated Gaussian positive-envelope moment limit, the nonnegative native gap between the Gaussian pairing sum and the raw even moment has \(L^1\) norm tending to zero. In the covariance-Wick expansion, every partial-matching factor uses variables disjoint from those in the remaining raw-moment gap. The integrable covariance envelope and Fubini therefore transfer this \(L^1\) convergence to each fixed covariance-Wick kernel.

Away from all pair diagonals, the finite pairing expansion has a uniform pointwise bound. Its \(L^1\) convergence then implies \(L^2\) convergence there. The pair theorem controls the complement, including all repeated-site cells. Summing over finitely many label pairs proves (G5). Whitening contracts the tensor norm, so the inherited fixed-degree/OU bridge applies without a degree cutoff or constants uniform in degree.

## Scope

The theorem does not prove a pointwise cycle-cover inequality, a marked pair theorem, the hypothetical Gaussian branch, or microscopic boundary saturation. Its new unconditional content, under the stated covariance envelope and inherited native observation estimates, is the fixed-degree unmarked pair-local uniform integrability. The conditional Gaussian moment consequence is sufficient for the matched likelihood bridge. The separate mixed-source transfer is reviewed in [source-filtering-review.md](source-filtering-review.md).
