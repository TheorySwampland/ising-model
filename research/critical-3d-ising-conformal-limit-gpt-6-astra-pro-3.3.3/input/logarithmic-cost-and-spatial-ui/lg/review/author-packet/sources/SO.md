# Gaussian spatial tails of the original Q occupation

Ising 3.3.3; SO-v1; author /root/new_unit_intake; 2026-10-09 UTC. Analytic successor requiring complete separate nonauthor review. This is an application and refinement of OQ's original-law clock, not a new root-switching theorem. No earlier frozen object or repository file is changed.

The proved conclusion is quantitative spatial tightness, at every real source width, for the actual Gaussian query occupation and its polynomially discounted information cost. A target-conditioned version is uniform on each fixed macroscopic target window. These statements do not pay the remaining high-core tail: a late nearby query may follow many remote queries. BAC/HSA's weak-source amplitude is a different joint measure and is not replaced by this occupation.

## 1. Actual laws and reused inputs

Work in the homogeneous free critical nearest-neighbor Ising state on the full cubic lattice, with fixed \(J=\beta_c>0\), \(t=\tanh J\), and degree bound \(\Delta=6\). Put
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad X=\sum_z w_R(z)\sigma_z,\quad
 V=EX^2,\quad F_z=E(X\sigma_z),\quad
 \lambda_R=F_0,\quad W_r=\sum_z e^{-|z|_2^2/(2r^2)},\quad
 c=EX^4/V^2\in[1,3].
 \tag{SO1}
\]
Every \(R\ge1\) below is real. No H/SQ family, exponent or collapse assumption is used. Keep OQ's proper four-mark Q exactly:
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(a\triangle b\triangle x\triangle y)}{cV^2},
 \quad D_{xy}=E(X^2\sigma_x\sigma_y),\quad
 q_{xy}^{\rm tar}=\frac{w_xw_yD_{xy}}{cV^2}.
 \tag{SO2}
\]
Actual initial currents have sources \((a\triangle b\triangle x\triangle y,\varnothing)\); the nominal algorithm is original NS with initial sources \((a\triangle b,\varnothing)\). Both colors are retained and update their actual residual parity. All physical repeated marks are retained. The common stop T excludes the target-separating answer as in OQ; every permitted answer causing another flag or clock exit remains counted at its prequery origin \(z_k\). No TIP pair invariant or conditional target resampling is used.

Let \(K_a,K_b\) be the complete positive-support components of the original two currents, and \(M_a(f)=\sum_{z\in K_a}f(z)\), with physical roots included. OQ4 supplies \(\sum_{k<T}f(z_k)\le\Delta(M_a(f)+M_b(f))\). OQ6–10 supply
\[
 E_Q\!\left[\sum_{k<T}w(z_k)\mid x,y\right]\le2\Delta\lambda_R,\qquad
 E_Q\sum_{k<T}f(z_k)\le\frac{6\Delta}{cV}\sum_z f(z)F_z^2.
 \tag{SO3}
\]
These are actual-Q upper bounds and need no assertion that either complete component is finite. WS4–5 give \(w_R(z)\lambda_R\le F_z\le\lambda_R\) and \(V\ge\lambda_RW_{R/\sqrt2}\). Define \(\rho_z=w_zF_z/V\) and \(\pi_{xy}=w_xw_yG(x-y)/V\). OQ15 gives
\[
 q^{\rm tar}\le c^{-1}(\pi+2\rho\otimes\rho),\qquad
 q^{\rm tar}_x\le3\rho_x/c,\qquad
 \rho_x\le w_R(x)/W_{R/\sqrt2}.
 \tag{SO4}
\]
Each endpoint marginal of \(\pi\) is \(\rho\). The upper measure in SO4 has mass \(3/c\), not one; the actual \(q^{\rm tar}\) still has mass one.

## 2. Elementary Gaussian constants and dilation

For \(s\ge1\) put \(A_s=e^3(1+\sqrt{2\pi}\,s)^3\). One-dimensional integral comparison bounds \(W_{sR}\le(1+\sqrt{2\pi}\,sR)^3\). On the cube \(|z_j|\le\lfloor R\rfloor\), \(e^{-|z|^2/R^2}\ge e^{-3}\) and the number of points is at least \(R^3\). Hence
\[
 \frac{W_{sR}}{W_{R/\sqrt2}}\le A_s\qquad(R\ge1).
 \tag{SO5}
\]
We also use the covariance-positive Gaussian dilation bound
\[
 \lambda_{sR}\le s^3\lambda_R\qquad(s\ge1).
 \tag{SO6}
\]
Here is a self-contained Fourier verification. The periodization of the Euclidean Gaussian density has lattice Fourier coefficients \(e^{-|z|^2/(2R^2)}\); computing its coefficients by partitioning the real integral into torus translates gives
\(\widehat w_R(k)=(\sqrt{2\pi}R)^3\sum_{n\in\mathbb Z^3}e^{-R^2|k+2\pi n|^2/2}\), with the usual torus convention. The positive, absolutely convergent summands imply \(\widehat w_{sR}(k)\le s^3\widehat w_R(k)\). Integrate against the actual finite positive covariance spectral measure used in WS4. Absolute summability of \(w_R\) justifies this operation even if G has an infinite susceptibility or an atom in its spectral measure. This is an elementary use of the existing WS spectral representation, not a new property of the Ising exponent. No radial monotonicity of G is assumed.

## 3. Actual query spatial exponential moments

For \(0\le\eta<1/2\), write \(s_\eta=(1-2\eta)^{-1/2}\). In SO3 choose \(f(z)=w_R(z)e^{\eta|z|^2/R^2}=w_{s_\eta R}(z)\), use \(F_z\le\lambda_R\), and then SO5:
\[
 \boxed{\quad
 E_Q\sum_{k<T}w_R(z_k)e^{\eta|z_k|^2/R^2}
 \le\frac{6\Delta\lambda_R}{c}A_{s_\eta}.
 \quad}\tag{SO7}
\]
At \(\eta=0\) the sharper \(2\Delta\lambda_R\) from SO3 remains available. Thus, for every \(L\ge0\) and \(0<\eta<1/2\),
\[
 E_Q\sum_{k<T}w_R(z_k)1_{\{|z_k|>LR\}}
 \le \min\!\left\{2\Delta\lambda_R,\,
 \frac{6\Delta\lambda_R}{c}A_{s_\eta}e^{-\eta L^2}\right\}.
 \tag{SO8}
\]
This is a spatial moment of a finite time-labelled occupation measure. It is not a bound on the largest radius ever visited or on an unweighted cluster size. Its normalization by \(\lambda_R\) is uniformly tight in R. SO7–8 are direct quantitative applications of OQ10 and WS, not independent replacements for their proofs.

## 4. The conditional spatial bound with the true denominator

Keep targets fixed. On a finite graph, the exact switching calculation behind OQ6, for any nonnegative observer f, is
\[
 D_{xy}E_Q[M_a(f)\mid x,y]
 =\sum_{z,b} f(z)F_z w_b\,g(b\triangle z\triangle x\triangle y).
 \tag{SO9}
\]
The same identity holds for the b-root. Four-label Lebowitz, valid also for physical repetitions, bounds the sum over b by \(F_zG_{xy}+F_xG_{zy}+F_yG_{zx}\). GKS in the original graph gives separately \(D_{xy}\ge VG_{xy}\) and \(D_{xy}\ge F_xF_y\): the second follows by summing \(g(abxy)\ge G_{ax}G_{by}\). There is no factor two in that second lower bound. Consequently, on the actual critical law after the upper-bound passage described below,
\[
 E_Q[M_a(f)\mid x,y]\le
 \frac{\sum_z f(z)F_z^2}{V}
 +\frac{\sum_z f(z)F_zG_{zy}}{F_y}
 +\frac{\sum_z f(z)F_zG_{zx}}{F_x}.
 \tag{SO10}
\]
All denominators are strictly positive; the Gaussian source is positive everywhere. We require only this inequality in the infinite law, not an infinite-volume partition identity or equality of nonlocal connection probabilities.

Take \(f=w_R1_{\{|z|>LR\}}\) and use \(f\le e^{-L^2/4}w_{\sqrt2R}\). The first term in SO10 is at most \(\lambda_RA_{\sqrt2}e^{-L^2/4}\). For the second, \(F_z\le\lambda_R\), \(F_{\sqrt2R}(y)\le\lambda_{\sqrt2R}\le2^{3/2}\lambda_R\), and \(F_y\ge w_R(y)\lambda_R\), giving at most \(2^{3/2}\lambda_Re^{-L^2/4}e^{|y|^2/(2R^2)}\); the third is the same with x. Two roots and OQ4 therefore prove
\[
 \boxed{\quad
 E_Q\!\left[\sum_{k<T}w_R(z_k)1_{\{|z_k|>LR\}}\mid x,y\right]
 \le2\Delta\lambda_R
 \min\!\left\{1,\,
 e^{-L^2/4}\!\left[A_{\sqrt2}
 +2^{3/2}\bigl(e^{|x|^2/(2R^2)}+e^{|y|^2/(2R^2)}\bigr)\right]\right\}.
 \quad}\tag{SO11}
\]
In particular, on \(|x|,|y|\le MR\), the bracket is at most \(A_{\sqrt2}+2^{5/2}e^{M^2/2}\). For each fixed M this gives a uniform conditional spatial tail, at all real R. There is no conditioning on a reached history or all four marks. One must not average the displayed endpoint exponentials by pretending the target law is \(\pi\); SO8 already gives the better unconditional bound without that attempted endpoint integration.

## 5. Spatial tails of polynomially discounted original information

For any measurable consistent CP core rule initially equal to the whole cubic graph, keep \(C_k\) and the actual conditional first-bit KL \(D_k\) as in OQ11–12. They obey \(D_k/(1+C_k)\le2B_{xy}\) at internal nonbridge queries, where
\[
 B_{xy}=h_t+\log(1/G_{xy}),\quad b_t=\log(1/t),\quad
 h_t=\log\frac{1+t^{-2}}{1+t^4}
 \max\!\left\{1,\left(\log\frac{1+t}{1+t\tanh(5J)}\right)^{-1}\right\}.
 \tag{SO12}
\]
This is the adopted FF/OQ pointwise statement, with its prospective fault and last permitted answer. It is not asserted for arbitrary holed initial graphs or an altered exploration.

The actual target second moment has the explicit bound
\[
 E_{q^{\rm tar}} B_{xy}^2
 \le H_R:=2h_t^2+\frac{288\,b_t^2 A_{\sqrt2}}{ec}R^2.
 \tag{SO13}
\]
Indeed \(G_{xy}\ge t^{|x-y|_1}\), so \(B^2\le2h_t^2+12b_t^2(|x|_2^2+|y|_2^2)\). SO4 gives \(E_q(|x|^2+|y|^2)\le(6/c)E_\rho|x|^2\); \(u\le(4/e)e^{u/4}\) and SO5 give \(E_\rho|x|^2\le(4/e)R^2A_{\sqrt2}\). This proves SO13 with the stated constants, and \(H_R\le C_J(1+R)^2\).

Define the positive measure \(\mathcal M_R\) on initial targets and query origins by integrating \(\sum_{k<T}w_R(z_k)\) under original Q. Its target marginal is at most \(2\Delta\lambda_Rq^{\rm tar}\) by SO3. Cauchy–Schwarz on this finite measure, not a second moment of the random clock, gives
\[
 \begin{aligned}
 E_Q\sum_{\substack{k<T\\\mathrm{internal\ nb}}}
 1_{\{|z_k|>LR\}}\,w_R(z_k)\frac{D_k}{1+C_k}
 &\le2\left[\mathcal M_R\{|z|>LR\}
           \int B_{xy}^2\,d\mathcal M_R\right]^{1/2}\\
 &\le4\Delta\lambda_R
       \sqrt{\frac{3A_{s_\eta}H_R}{c}}\,e^{-\eta L^2/2}
 \le C_{J,\eta}\lambda_R(1+R)e^{-\eta L^2/2}.
 \end{aligned}\tag{SO14}
\]
This holds for every \(0<\eta<1/2\); in particular choose \(\eta=1/4\) for \(e^{-L^2/8}\). Any further legitimate mask with values in \([0,1]\), or earlier common stop, only decreases the left side. The normalization \(\lambda_R(1+R)\) gives all-real uniform spatial tightness, but neither coefficient in SO8 or SO14 carries a small deficit factor.

## 6. Why the actual high-core remainder is still unpaid

Let \(\mathcal K_R(A)\) be the original left cost in SO14 without the spatial indicator and with prequery \(C_k\ge A\). The following honest consequence separates the paid tail from the missing near-origin term:
\[
 \mathcal K_R(A)\le
 C_{J,\eta}\lambda_R(1+R)e^{-\eta L^2/2}
 +E_Q\sum_{\substack{k<T,\ {\rm internal\ nb}\\
                     |z_k|\le LR,\ C_k\ge A}}
       w_R(z_k)\frac{D_k}{1+C_k}.
 \tag{SO15}
\]
No upper bound tending to zero uniformly in R for the second term has been established here. Earlier distant internal queries can increase \(C_k\), even when the present origin lies near the Gaussian center. A deterministic bound on the number of edges in \(B_{LR}\) bounds only queries originating there; it does not bound their prequery core counts after a remote excursion. SO8 controls weighted spend at distant origins, not the number of such queries. The small weights there prevent reversing that implication.

Equivalently, OQ20's sufficient original-Q joint moment still contains the unweighted size \(U=|K_a|+|K_b|\), or its tail together with \(B_{xy}M_w\). This manuscript does not bound that moment, assume U finite, or infer a high-C rate from the first weighted moment. No arbitrary-graph example is offered as a cubic averaged counterexample. A new control on the history preceding a near-origin query, or an appropriate original-Q unweighted root-size tail, is still needed. SO15 merely locates the remaining part after a proved spatial estimate; it is not a new necessary-and-sufficient criterion.

BAC/HSA are a further distinct issue. Their weak-source remainder integrates an exterior-feasibility square divided by a residual source correlation square, on actual \(\mu\)/targets/auxiliary double-root data. Its base finite measure has mass at most the ordinary deletion loss. BAC's genuine branch compression retains a possibly amplitude-biased branch kernel and a routing factor. Neither that measure nor its weak-hit indicator is \(\mathcal M_R\). No inequality transferring SO8 or SO14 to BAC21 or HSA23 has been proved. In particular, long joining length can come from many nearby hit sources; it need not imply a far query origin. The original source-square, branch and hit-subset results retain their authorship and their remaining joint weak-source obligation.

## 7. Limits, attribution and execution boundary

SO9 and its Lebowitz/GKS upper bound are first finite graph statements with arbitrary nonnegative summable observer. For a finite source cutoff and fixed targets, expose only finitely many root-to-observer connection witnesses. As in OQ Section 7, local current convergence in free outer boxes passes each fixed witness, bounded by the complete finite-box switched sum. Increase the witness region and observer support by nonnegative convergence. Finite-box correlations converge to their actual free values; for a fixed cutoff every summation over observer vertices used here is dominated by its summable Gaussian weight, and the finite positive denominators converge. This yields SO10 as an upper bound, without assuming convergence of whole components or their finiteness.

Then remove the finite Gaussian source cutoff at fixed R and fixed targets. The generating-mark mixture overlap is \(D_{xy}^{\rm cutoff}/D_{xy}\to1\); local bounded observables pass first. All spin sums converge by summability and \(0\le g\le1\). The root-mass observers are bounded by their deterministic summable total, so their mixture change is harmless; alternatively use finite observers before increasing their support. The old rooted-origin containment transfers the resulting bounds to every original query horizon and then the full permitted lifetime by nonnegative convergence. Spectral and Gaussian comparisons SO5–6 are applied only to the full homogeneous limiting covariance, not falsely to a finite free-box translation-invariant kernel.

SO7–8 instead apply OQ's already established actual-Q arbitrary-observer bound directly. For SO13–14 use the FF/OQ pointwise KL inequality on each actual finite prefix and Tonelli; there is no need to pass a randomly selected core through weak convergence. Targets retain their full proper q law and all allowed overshoot answers. Every statement is first at fixed real R; the constants subsequently make the stated spatial normalizations uniform. No growing-R/source/outer-volume exchange is asserted.

The author previously wrote CP/HC/SD and independently reviewed OQ/KR at their recorded scopes; the FF main and its complete review were read as sources, not reviewed anew by this author. These are disclosed upstream roles, not independent review of this new manuscript. Root supplied only the high-core research question and exact BAC source navigation, and received provisional results; no new mathematical proof step was supplied by root. This author derived SO5–15 independently using the cited OQ/WS/FF inputs. SO7–8 and SO14 are explicitly applications, while SO9–11 retain the exact conditional normalizer in the spatial refinement. No global priority or exhaustive literature search is claimed.

The bounded fresh dedup read consists of all BAC350, its complete review251, corrected source ledger172 and revision record63, all HSA309 and complete review252, and the root's 101-LF batch29 intake. OQ192 and WS210 were freshly reread; their complete prior reviews and the FF main/review are retained readings as listed in the source ledger. DRC's underlying full proof/review and later RCF ancestry were not newly read or adopted as proof premises here. BAC's provenance-only correction explicitly withdraws its author's claimed former RB review role: RB's actual reviewer is audit_response. The BAC main was unchanged, and its complete review PASS is retained with that correction. This intake creates zero additional review votes.

No mathematical program, numerical scan, graph enumeration, symbolic package or received helper was run. Only immutable source retrieval, text reading, new scratch writes and separately recorded identity metadata operations were used. All old packets and remote files remain unchanged. The original non-Gaussian critical amplitude and full conformal-limit problem remain open.
