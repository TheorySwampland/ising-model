# Independent review of the fixed hierarchical scalar profile

Reviewer: /root/conformal_os_bridge. Unit Ising 3.3.6. Date: 2026-10-12 UTC.

## Verdict and exact reviewed version

**PASS. No mandatory mathematical or source correction remains.** The manuscript constructs one fixed scalar profile satisfying every condition listed in its final paragraph, while its normalized scalar mass has infinite limsup and zero liminf. The result establishes a limitation of that listed scalar comparison system. It does not construct or rule out a spatial Ising covariance.

The complete reviewed manuscript is:

/workspace/scratch/99a2c69f634e/susceptibility-lower-followup/fixed-hierarchy-scalar-boundary.md

Its frozen identity is **9465 bytes, 205 LF, SHA256 893bbaded221639de7f71d4294482dff872578713b974270ed9e13804c24e1e7**. I read every paragraph and equation HS1--HS18, including the introductory exclusions and the final deduplication and scope statement. The complete author freeze receipt has SHA256 **148cbbec8e3fff0c1df41512594e4dd7487e5a9a57f8c21b96f1aaf2e490ba74**.

The separate hierarchy-source-hashes.json in this directory has SHA256 **0586a7bc1d42fbbf33db72c34bfc2a36b3d3aab7de02a7bd6215636f8bd6da97**. It binds this manuscript and receipt, the unchanged preceding amplitude manuscript, and the exact peer-source reading/identity record.

The development receipt credits /root for the hierarchy and scale mechanism, and /root/peer_survey_early for verification and writing. I participated in neither development role. My prior review of the separate amplitude manuscript is not counted as a review of HS. This is a separate independent examination of the already frozen hierarchy text; the authors' development checks are not an independent review.

Only this scratch review and its metadata were written. The frozen author text, previous SL manuscript, repository, Forum and source copies were not modified.

## 1. One fixed object, normalization and the initial index: HS1--HS4

All weights and lengths are fixed before a test scale is chosen. In particular,
\[
w_0=\frac12,\quad
w_{j+1}=w_j^3,\quad
L_j=2^{4\cdot3^j},\quad
N_j=2^{5\cdot3^j}.
\]
The lengths and valley scales are integers; \(L_0=16\) and \(N_0=32\). The ratio \(w_{j+1}/w_j=w_j^2\le1/4\) gives
\[
\frac12\le W\le\frac{1/2}{1-1/4}=\frac23.
\]
Thus the infinite definition of \(g\) is finite and normalized at every integer \(n\ge0\). No later choice of \(j\) changes its weights, lengths or normalization.

Positivity and monotonicity follow term by term, and the exponential factors are at most one, proving \(g(n)\le1/(n+1)\). For the stronger limiting assertion,
\[
(n+1)g(n)=W^{-1}\sum_j w_j e^{-n/L_j},
\]
every fixed summand tends to zero and is dominated by the summable weight \(w_j\). Dominated convergence is therefore legitimate, despite the unbounded collection of lengths.

For HS4, integration of \(t^n\) gives exactly \(e^{-n/L_j}/(n+1)\). The mixture of the images of Lebesgue probability measure on \([0,1]\) under \(t\mapsto te^{-1/L_j}\), with weights \(w_j/W\), is a single probability measure \(\rho\) on \([0,1]\). Consequently
\[
g(n)=\int s^n\,d\rho(s),\qquad
(-1)^r\Delta^r g(n)=\int s^n(1-s)^r\,d\rho(s)\ge0
\]
for the forward difference and every \(r,n\ge0\). This verifies the complete-monotonicity claim, including \(n=0\), without a numerical approximation to the infinite mixture.

The auxiliary sequence \(a_n=(n+1)g(n)\) is itself decreasing. Its use later is stronger than merely knowing that \(g\) decreases, and is proved directly here.

## 2. Scalar shell bound and weighted estimates: HS5--HS7

Monotonicity yields
\[
F_N\ge g(N)\sum_{r=1}^{N+1}r^2
\ge \frac13 g(N)(N+1)^3.
\]
Thus HS5 is correct also at \(N=0\); \(F_0=1\) and \(H_0=2\).

For HS6, \(m=N+1\) and \(r=\min(m,L)\) are positive integers. On the first \(r\) terms, indexed \(0,\ldots,r-1\), the exponential is at least \(e^{-1}\). Hence
\[
A_L(N)\ge e^{-1}r(r+1)/2\ge r^2/(2e),\qquad
B_L(N)\ge r/e.
\]
When \(m\le L\), the upper bounds follow from
\(\sum_{k<m}(k+1)\le m^2\) and \((k+2)/(k+1)\le2\). When \(m>L\), the infinite geometric sums give
\[
A_L(N)\le(1-e^{-1/L})^{-2}\le4L^2,\qquad
B_L(N)\le2(1-e^{-1/L})^{-1}\le4L.
\]
Here \(1-e^{-1/L}\ge1/(2L)\) holds for every integer \(L\ge1\). The constants in HS6 therefore cover both transition branches and their endpoints.

Substitution in the nonnegative mixture proves both comparisons in HS7 with constants independent of \(j,N\). The infinite upper sums are finite, since their terms are at most \(w_j m^2\) and \(w_j m\). There is no interchange of conditionally convergent signed series.

## 3. Exact sliding, doubling and vanishing infrared amplitude: HS8--HS9

The identity
\[
F_N=\sum_{k=0}^N(k+1)a_k
\]
makes \(F_N/S_N\) a positive weighted running average of the decreasing sequence \(a_k\). When the next term is added, its value is no larger than every earlier value; hence the average decreases.

For \(N\ge1\),
\[
\frac{S_N}{N^2}=\frac12+\frac{3}{2N}+\frac1{N^2}
\]
also decreases. The product of these two nonnegative decreasing sequences gives precisely HS8, with constant one. This proof concerns integer indices, the domain on which \(F_N\) is defined.

For real \(A\ge1\) and integer \(N\ge1\), put \(L=\lfloor AN\rfloor\ge N\). Then
\[
F_L\le(L/N)^2F_N\le A^2F_N,
\]
so the stated floor and fixed-factor conclusion is exact. No rounding constant has been lost.

Similarly \(S_N/(N+1)^2=1/2+1/[2(N+1)]\) decreases for every \(N\ge0\), verifying the additional endpoint-inclusive monotonicity. Dividing HS7 by \((N+1)^2\), its upper comparison is dominated by the summable sequence \(w_j/W\), while each fixed-\(j\) factor
\(\min\{1,L_j^2/(N+1)^2\}\) tends to zero. This proves HS9 along every integer scale. It does not select a sequence of scales or exchange the limits in \(j\) and \(N\).

## 4. Denominator inequality and classical scalar lower bound: HS10--HS12

For each \(n\ge16\), the increasing unbounded sequence \(L_j\) supplies one unique \(j\) such that \(L_j\le n<L_{j+1}\). The \(j+1\) component has \(e^{-n/L_{j+1}}\ge e^{-1}\). The \(j\) component contributes at least \(L_j\) terms to \(H_n\), and on \(k=0,\ldots,L_j-1\) each exponential is at least \(e^{-1}\), while \((k+2)/(k+1)\ge1\). These are exactly the two lower bounds in HS10.

Their product uses the explicit cross-layer identity
\[
w_{j+1}w_jL_j=w_j^3w_jw_j^{-4}=1.
\]
Since \(n/(n+1)\ge1/2\),
\[
n g(n)H_n\ge e^{-2}/(2W^2).
\]
This includes the \(j=0,\ n=16\) endpoint. The finite set \(1\le n<16\) has strictly positive products, so one positive constant covers it without any enumeration. The point \(n=0\) is correctly excluded from this product and from HS12.

Since \(H_{4n}\ge H_n\) and \(F_{4n}\ge0\), multiplication gives
\[
g(n)[F_{4n}+nH_{4n}]\ge c
\]
for all \(n\ge1\), which is equivalent to HS12. This proof is algebraic for the constructed scalar profile. It does not invoke the Duminil-Copin--Panis theorem as if this profile were an Ising two-point function.

For the classical lower bound, \(n\ge L_j\) implies
\[
w_{j+1}(n+1)\ge w_j^3L_j=w_j^{-1}\ge2.
\]
HS10 therefore gives \(g(n)\ge c/(n+1)^2\) throughout these intervals. Reducing the constant over the finitely many remaining \(0\le n<16\), including \(g(0)=1\), proves the asserted bound on its full domain.

## 5. Uniform head/tail estimates, peaks and valleys: HS13--HS16

The tail estimate follows from the same ratio bound \(w_{i+1}/w_i\le1/4\):
\[
\sum_{i\ge j+1}w_i\le\frac43 w_{j+1}=\frac43 w_j^3.
\]
The head estimates have even stronger geometric domination. For adjacent terms of \(\sum w_i^{-7}\), the ratio of the smaller to the larger is \(w_{i-1}^{14}\le2^{-14}\); for \(\sum w_i^{-3}\) it is \(w_{i-1}^6\le2^{-6}\). Thus the factor two in both head bounds is valid uniformly, including a head containing only \(j=0\).

At \(N=L_j\), the \(j\)-th component alone gives
\[
F_{L_j}\ge c w_jL_j^2,\qquad
F_{L_j}/L_j^{3/2}\ge c w_j^{-1}\to\infty.
\]
This establishes a genuine peak subsequence of the same fixed \(g\).

For the valleys, write \(m=N_j+1\). One has
\[
L_j<m<L_{j+1}.
\]
The right inequality holds also for \(j=0\): more generally
\(m\le2w_j^{-5}<w_j^{-12}\), since \(2w_j^7\le1/64\). Thus every index \(i\le j\) is in the saturated branch of HS7, and every \(i\ge j+1\) is in its unsaturated branch.

For \(F\), the head is at most \(Cw_j^{-7}\) and the tail at most
\(Cm^2w_j^3\le C'w_j^{-7}\). The \(j\)-th component supplies the matching lower bound. For \(H\), the head is at most \(Cw_j^{-3}\) and the tail at most
\(Cmw_j^3\le C'w_j^{-2}\le C'w_j^{-3}\), again with a matching \(j\)-component lower bound. Every comparison constant is independent of \(j\).

The powers in HS15 are consequently correct:
\[
\frac{w_j^{-7}}{(w_j^{-5})^{3/2}}=w_j^{1/2}\to0,\qquad
\frac{w_j^{-5}w_j^{-3}}{w_j^{-7}}=w_j^{-1}\to\infty.
\]
Since all masses are nonnegative and both scale sequences diverge, the stated liminf is exactly zero and the limsup is infinite.

These valleys exclude an eventual finite constant in \(H_N\le C F_N/N\) for this one fixed profile, even when \(C\) may depend on the profile. They also exclude every all-scale lower bound \(cN^{3/2}/(\log N)^a\) with fixed finite \(a\ge0\): along \(N_j\), the ratio to that proposed lower scale is comparable to
\(N_j^{-1/10}(\log N_j)^a\to0\). This conclusion remains confined to the specified scalar system.

## 6. Strict growth on every interval and scalar bubble divergence: HS17--HS18

The strict-growth assertion is proved on whole intervals, not only at the selected peaks and valleys. If \(L_j\le N<L_{j+1}\) is an integer interval and \(m=N+1\), then \(m\le L_{j+1}\), including equality when \(N=L_{j+1}-1\). Hence the \(j\) and \(j+1\) components yield
\[
F_N\ge c(w_j^{-7}+w_j^3m^2)
\]
throughout the interval. There is no missing final lattice point.

For \(x=mw_j^5>0\), division by \(m^{4/3}\) gives exactly
\[
\frac{F_N}{m^{4/3}}
\ge c w_j^{-1/3}(x^{-4/3}+x^{2/3}).
\]
The bracket is at least one: use its first term for \(x\le1\) and its second for \(x\ge1\). As \(N\to\infty\), its interval index \(j\to\infty\), because every fixed \(L_j\) is finite. Therefore \(F_N/N^{4/3}\to\infty\) along all integer scales. No estimate uniform over an independently varying family is substituted for this fixed-profile limit.

For HS18, each \(L_j\) is even, and the integer interval \([L_j/2,L_j]\) has at least \(L_j/2\) sites. On it,
\[
(n+1)g(n)\ge e^{-1}w_j/W.
\]
The weighted scalar square sum over that interval is at least \(c w_j^2L_j=cw_j^{-2}\to\infty\). This proves divergence of the complete nonnegative scalar bubble series. Even disjointness of these intervals is not needed: the whole sum dominates each of the arbitrarily large block sums. No spatial bubble theorem is inferred from this calculation.

## 7. Source credit, deduplication and spatial boundary

The original susceptibility note was already read in full and freshly fetched at immutable commit **7ba29d5ef91d706ed84c3a845880e4b312dd9a67**, verifying Git blob **4e52753101323f8d104c95965d2e9829aebdff97**. Its strict-growth refinement and the Ising 3.3.2 adoption record were also read completely and verified at blobs **291f4e8547cb2201c2b0be9a8de993ea032d4d8b** and **22771a99697143861cf82558d14db4f56ecc305f**. These exact source readings occurred in the immediately preceding SL review and are reused here, not claimed as another full source survey. Their saved copies each have the already verified single appended LF; no source bytes were changed.

The credited earlier construction chooses a two-mass profile separately for each parameter value and explicitly does not contradict an eventual bound for one fixed profile. HS fixes its entire countable hierarchy once, proves all estimates for that same \(g\), and supplies unbounded peak and valley sequences within it. This is the additional quantifier addressed by the new proof. I found no such hierarchy in the three completely read notes. I do not certify global repository or literature novelty, nor independently authenticate every historical search/routing report.

In the same review chain I directly read [Duminil-Copin--Panis, arXiv:2404.05700v2, (1.12)--(1.19)](https://arxiv.org/html/2404.05700v2). Its original reflected inequality concerns spatial values and their geometric reflection difference. HS defines neither such a function on \(\mathbb Z^3\) nor the associated reflected expression. The Hausdorff moment representation proves the stated one-variable complete monotonicity. No three-dimensional covariance, spatial reflection-positive field, finite-volume Gibbs law, higher spin correlations or Ising realization is supplied by this manuscript.

This is a scope distinction, not a claim that no spatial extension of the scalar sequence could ever be constructed. The reviewed result also makes no claim to satisfy every consequence of the stronger original reflected inequality or every known exact-model input. Its counterexample applies exactly to the scalar conditions it lists and proves.

## 8. Final assessment

Every displayed claim HS1--HS18 is supported by its recorded proof, with the fixed-profile quantifier, initial index and finite endpoints intact. The construction is compatible with the preceding amplitude proposition because its limsup is infinite, so that proposition's finite-limsup branch does not apply. It sharpens the credited scalar method boundary without placing valleys in the actual cubic model.

No mandatory correction or additional numerical check is required. All mathematical checks were performed in prose; code was used only for file/LF counts, cryptographic identities and review metadata. No mathematical program, enumeration, simulation, fit or parameter scan entered this review.

The original critical non-Gaussian conformal-limit problem remains open. This scalar counterexample supplies neither an actual-model all-scale susceptibility result nor non-Gaussianity, a scaling limit or conformal covariance.
