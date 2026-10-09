# Fixed free patches and a single-positive-pin third-response interface

Ising 3.3.3. Source/use and exploratory checkpoint, 2026-10-09 UTC. This is not a new proof of positive amplitude, a new peer review, or a solution of the original problem. The peer manuscripts remain unchanged. All new algebra below was reconstructed by retained_profile_continuation; root selected the question and later independently sent the same GKS upper bound with an optional GHS refinement. That optional refinement is not an input here. No new independent-review vote is asserted.

## 1. Actual reading and adopted scope

At immutable commit b9057f247df0f5710b1020c1c8bf2b73db043c0a, peer 3.3.9's complete batch-07 report, fourth-order-transfer.md (FT1–27) and its complete review, and field-scale-07.md (FS1–33) and its complete review were read. Their exact identities are in the accompanying metadata. The final FT review resolves its two displayed-source qualifications; the final FS review resolves its zero-source wording.

The directly used finite coupling-order proof was also read in Defect's signed-energy-product.md and complete review at c70b75741b7c07cd559acbfcfb434bf24c40c240. Its four-state positivity, mixed partition normalization and two-replica identity were reconstructed. Only its finite zero-field fourth-Ursell comparison is used. Signed infinite-state uniqueness and current phase corollaries are not adopted here.

Peer 3.3.9's boundary-scale.md was read at the first pin through LF 290: the genuine finite/free-state variance comparison, reflection argument, susceptibility sliding estimate and fixed-source variance bounds. This is a selected read of its 620 LF, not a new full audit of that paper or of its external primary ancestry. FS's primary Simon paper was not newly opened. The direct GHS primary attempts described in the metadata did not provide a proof text and supply no premise.

Write \(D=-\kappa_4(M)\), \(K=D/v^2\) with \(v=EM^2\). For coupling/source ordered finite zero-field ferromagnets and nonnegative sources, the verified FT input is
\[
0\le D_+-D_-\le3(v_+^2-v_-^2),\qquad
(v_-/v_+)^2K_-\le K_+.
\tag{PI1}
\]
Separately normalized \(K\) need not be monotone. The comparison is not a conditional native-current or mixed-sign-boundary comparison.

For the original compact positive smooth source \(w_N(x)=f(x/N)\), any fixed free patch \(H_N=\Lambda_{\lceil LN\rceil}\) whose interior contains a positive point of \(f\) has
\[
q_{f,L}\le v_N^{\rm patch}/V_N\le1,\qquad
v_N^{\rm patch}\ge c_{f,L}N^3\chi_{\lceil N\rceil}.
\tag{PI2}
\]
The patch source is \(w_N1_{H_N}\). Here all sufficiently large real \(N\) are allowed, and \(q_{f,L}>0\) is independent of scale. The proof fixes a smaller positive plateau and fractional scale before varying \(N\), uses an integer center translation, then susceptibility sliding. FT consequently transfers a positive patch defect multiplicatively. It does not produce that defect.

FS supplies a positive local magnetic spectral representation and exact bridge/star gains. Its own original-cubic limitation is decisive: a single retained bridge or bounded-degree one-spin junction has an explicit fourth certificate, normalized by \(V_N^2\), at most \(C_f(\chi_{\lceil N\rceil}/N^3)^2\le C_f/N^2\). This upper bound concerns those certificates, not the actual defect. Summing such bridge formulas after their blocks have become connected is not justified.

## 2. An exact finite single-pin reduction

Take any finite free zero-field ferromagnetic pair Ising model and a nonzero source \(w\ge0\). Put
\[
M=\sum_xw_x\sigma_x,\quad v=EM^2,\quad
F_x=E(\sigma_xM),\quad
D_x=-\kappa_4(\sigma_x,M,M,M)
=3vF_x-E(\sigma_xM^3).
\tag{PI3}
\]
All sums keep repeated physical labels. Lebowitz's fourth sign, also furnished by the verified finite clock proof, gives \(D_x\ge0\). Termwise GKS applied to \(\sigma_x\sigma_i\) and \(\sigma_j\sigma_k\) gives
\[
E(\sigma_xM^3)\ge F_xv,\qquad 0\le D_x\le2vF_x.
\tag{PI4}
\]
Repeated labels cause no exception: spin products reduce in the same GKS inequality before contraction.

Let \(E_x^+\) be the actual spin law conditioned on \(\sigma_x=+1\), and let \(\kappa_{3,x}^+(M)\) be its centered third cumulant. Spin flip, including \(P(\sigma_x=+1)=1/2\), gives
\[
E_x^+M=F_x,\quad E_x^+M^2=v,\quad
E_x^+M^3=E(\sigma_xM^3).
\]
Consequently
\[
-\kappa_{3,x}^+(M)=D_x-2F_x^3.
\tag{PI5}
\]
Equivalently this is the negative derivative at \(h=0\) of the actual conditional variance under the tilt \(e^{hM}\) of \(E_x^+\). For nearest-neighbor cubic Ising the unpinned spins live on \(H\setminus\{x\}\), with the actual positive fields \(J_{xy}\) only at the remaining neighbors of \(x\); the constant \(w_x\) in \(M\) does not affect the third cumulant. There is no Gaussian-output averaging or frozen FK-color substitution.

Choose the root with the deterministic probability
\[
\pi_x=\frac{w_xF_x}{v}.
\]
It is precisely the first-endpoint marginal of the ordered two-source weight \(w_xw_yG_H(x,y)/v\), including \(x=y\). This does not identify the conditional spin kernel \(E_x^+\) with a native-current geometry-conditioned law. Sites with zero root mass are omitted. At every site with \(w_x>0\), \(F_x\ge w_x>0\).

Set
\[
A_x=\frac{D_x}{vF_x},\quad b_x=\frac{2F_x^2}{v},\quad
Y_x=\left[\frac{-\kappa_{3,x}^+(M)}{vF_x}\right]_+
=(A_x-b_x)_+ .
\tag{PI6}
\]
No GHS sign is needed. By PI4, \(0\le A_x\le2\), so \(0\le Y_x\le2\). Multilinearity and PI5 give the exact useful difference
\[
K=E_\pi A_x,\qquad
K-E_\pi Y_x=E_\pi\min(A_x,b_x).
\]
In particular
\[
0\le K-E_\pi Y_x
\le2E_\pi(F_x^2/v)\le 2F_*^2/v,\qquad F_*=\max_{x:w_x>0}F_x.
\tag{PI7}
\]
The finite uniform bound on the new root observable has therefore been proved, not assumed. If one separately invokes GHS at the nonnegative pinned fields, the positive part can be removed; that refinement is not required or claimed as a newly verified premise here.

## 3. Actual fixed-patch scale and the unpaid positive quantity

Apply PI3–7 to the genuine patch and its restricted original source in PI2. Domain monotonicity and bounded support yield \(F_*\le C_{f,L}\chi_{\lceil N\rceil}\). Together with PI2 and the adopted all-scale infrared susceptibility upper bound \(\chi_n\le Cn^2\), this gives
\[
0\le K_N^{\rm patch}-E_{\pi_N}Y_{N,x}
\le C_{f,L}\frac{\chi_{\lceil N\rceil}}{N^3}
\le \frac{C_{f,L}}{N}.
\tag{PI8}
\]
No SQ subsequence, \(\delta\to0\) assumption, changed coupling, or continuum normalization is used in PI8. The patch constants are fixed before the real scale varies.

For explicit quantifiers, if \(K_N^{\rm patch}\ge k>0\) on specified large scales and the PI8 error is at most \(k/4\), then
\[
\pi_N(Y_{N,x}\ge k/2)\ge k/8.
\tag{PI9}
\]
Indeed \(E_{\pi_N}Y\ge3k/4\), while \(EY\le k/2+2P(Y\ge k/2)\). Conversely, any verified \(\pi_N(Y_{N,x}\ge a)\ge p>0\) gives \(K_N^{\rm patch}\ge ap\). The finite-to-original comparison PI1 then gives
\[
K_N^{\rm original}\ge q_{f,L}^{\,2}ap.
\tag{PI10}
\]
This is a conditional criterion, not a paid lower bound. Positive original amplitude has not been proved equivalent to positive amplitude on an arbitrary chosen small patch; the transfer used here is only from that patch to the original model.

The exact outstanding local input is a scale-uniform positive mean, or equivalently a positive bounded-root quantile, of \(Y_{N,x}\) under \(\pi_N\). Patch variance alone, a one-spin prediction variance \(F_x^2\), the nonnegativity of \(D_x\), and the FS one-junction certificates do not supply it. No transfer of this root observable to the marked odd native set \(S\), single-current positive component \(T\), augmented component \(C\), or adaptive query history is established.

For PI1 applied to the original state, keep each finite source and patch fixed, pad by isolated zero-source vertices, enlarge genuine outer free boxes and pass bounded local moments first. Only then vary \(N\). The present criterion itself is stated on finite actual patches, so it needs no infinite partition function or infinite-current conditional kernel.

## 4. Status and attribution

This card records seven fully read repository texts (1,824 LF), one selected repository read (LF 1–290 of 620), exact independent algebra, and a still-unpaid positive-response criterion. It is not an independent review of those ancestors. Their existing author/reviewer roles and votes remain unchanged.

The bounded positive-part route was independently derived here before root's parallel message proposing the same GKS bound with GHS. Root agreed to retain the positive-part route without importing the optional GHS refinement. No historical novelty is claimed for the spin-flip identity or general GKS algebra. The use of FT's fixed-patch input is credited to peer 3.3.9, and its finite fourth coupling order to Defect.

No mathematical program, numerical checker or received helper was executed. No repository path, branch, tree, ref, peer manuscript, or Forum was modified. The original non-Gaussian conformal scaling-limit objective remains open.
