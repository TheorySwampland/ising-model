# Actual inverse-cost amplitude of the sliced odd trial

Ising 3.3.3. STA-v1. Joint authors: /root and /root/transport_review. 2026-10-09 UTC. New author candidate, requiring complete nonauthor review. All earlier frozen objects remain unchanged.

The existing ST trial is a genuine nonnegative odd spin observable on the actual terminal deleted graph. ST18 already bounds its true covariance cost from below. The later CGP theorem controls the spatial tail of the **same original completed mismatch measure**. Combining these gives a conditional upper bound for the inverse true cost. It is different from CGP's divergence of a particular ray-based upper envelope. The result concerns the ST one-vertex-per-slice trial, not OT's nearest-active-vertex map or every possible odd trial.

## 1. Original completed measure and the precise trial

Use the original critical nearest-neighbor zero-field free cubic state and the full source
\[
w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
F_R(z)=\sum_xw_R(x)G_0(x,z),\quad
\lambda_R=F_R(0),\quad V_R=\sum_zw_R(z)F_R(z).
\tag{STA1}
\]
All radii below are actual real \(R\ge R_0\), increasing \(R_0\) to at least one if necessary. The old WS4–5/CT calibration gives fixed constants
\[
F_R(z)\le\lambda_R,\qquad
c_0R^3\lambda_R\le V_R\le C_0R^3\lambda_R,\qquad \lambda_R>0.
\tag{STA2}
\]
No pure-power law or deficit-collapse hypothesis is used for these comparisons.

Draw the original generating ordered pair with probability \(w_aw_bG_0(a,b)/V_R\), its original two integer currents of sources \((a\triangle b,\varnothing)\), and run the original nominal NS policy to ordinary completion. Its complete terminal record has law \(\mu_R(d\beta)\), finite queried set \(F_\beta\), actual free residual graph \(H_\beta=G\setminus F_\beta\), and actual active pool \(D_\beta\). This \(H_\beta\) has no pins or external fields; remaining nearest-neighbor couplings are the original ones. Repeated physical marks are retained.

Independently supplement the original target prior \(\pi_R(x,y)=w_xw_yG_0(x,y)/V_R\), and write \(P_R=\mu_R\otimes\pi_R\). For the already specified common observation \(\nu\), initial restriction and predictable retained mismatch test, keep the actual answered decrement
\[
h_\beta(x,y,k)=1_{\{k<\nu\}}1_{\mathcal G_k}(L_k-L_{k+1})\ge0,\quad
j_\beta=\sum_{xy}\pi_R(x,y)\sum_kh_\beta(x,y,k),\quad
d\mathfrak F_R=j_\beta\,d\mu_R,\quad \mathcal M_R=\mathfrak F_R(1)\le3.
\tag{STA3}
\]
The answer that creates a crossing and its unchanged original continuation are retained as in OT/CGP. In a terminal statistic, \(h\) is not replaced by its predictable expected decrement. The old bound \(\sum_kh\le\xi\), with \(\xi=g_0(abxy)/(G_0(a,b)G_0(x,y))\), is used exactly in that original law.

Fix \(1<p<2\), put \(r=1-1/p\), and denote
\[
B_{p,R}=\|\xi\|_{L^p(P_R)}.
\tag{STA4}
\]
Statements using this number require it to be finite. On a family, the uniform hypothesis \(B_{p,R}\le B_p<\infty\) is explicit, not obtained from spatial containment. This is the initial-mark moment inherited by the original history, not a late-prefix inverse-source moment.

Use **ST's** map: choose a coordinate \(i\) maximizing the generating-pair separation and a different coordinate \(j\). In each occupied \(i\)-slice \(n\) of the queried endpoint set, select its maximal-\(j\) vertex \(z_\beta(n)\), with the old deterministic tie rule. ST proves that these are distinct active vertices, with a surviving outward ray. On \(j_\beta>0\) retain its exact probability
\[
p_\beta(n)=j_\beta^{-1}\sum_{xy,k}\pi_R(x,y)h_\beta(x,y,k)
\,1_{\{(u_k)_i=n\}}.
\tag{STA5}
\]
There is one selected vertex per slice; \(p_\beta\) need not be uniform. This support statement is not valid for OT's different nearest-active map without further argument.

Let \(m_\beta(n)=\sum_xw_R(x)G_{H_\beta}(x,z_\beta(n))>0\). The old ST7–9 trial has coefficients \(\sqrt{V_R}p_\beta(n)/m_\beta(n)\), actual overlap \(\sqrt{V_R}\), actual covariance cost and averaged score
\[
\begin{split}
C_\beta&=V_R\sum_{n,l}p_\beta(n)p_\beta(l)
\frac{G_{H_\beta}(z_\beta(n),z_\beta(l))}
{m_\beta(n)m_\beta(l)},\\
Y_\beta&=C_\beta^{-1},\qquad
b_R^{\rm slice}=\int Y_\beta\,d\mathfrak F_R .
\end{split}\tag{STA6}
\]
All weighted quantities are zero on \(j_\beta=0\). Both labels in the quadratic form belong to the same actual record. Expanding the integral retains one \(1/j_\beta\) and both residual responses. No second physical sample or source normalizer is introduced.

## 2. A fixed-radius bound on the inverse actual cost

Let \(\mathcal E_M\) be the terminal event that every original query origin lies in \(Q_{MR}=\{|z|_\infty\le MR\}\), \(M\ge4\). The actual completed-measure escape bound from CGP4 and CT is
\[
\mathfrak F_R(\mathcal E_M^c)\le B_{p,R}(C_{\rm CT}/M)^r .
\tag{STA7}
\]
For completeness, every query origin lies in the original generating pair-plus-vacuum positive component. CT bounds that component's escape by \(C_{\rm CT}/M\). For a terminal event \(E\), the actual loss bound gives \(\mathfrak F_R(E)\le E_{P_R}[\xi1_E]\le B_{p,R}\mu_R(E)^r\). This is the old CGP transfer, not a changed-law probability estimate. Its spatial form needs no clock truncation.

The cost inequality used here is precisely the old ST18 mechanism, with the source response identified by STA1. Deletion comparison gives \(m_\beta(n)\le F_R(z_\beta(n))\le\lambda_R\). Every zero-field ferromagnetic residual covariance entry is nonnegative and its diagonal is one. The probabilities in STA5 are nonnegative. Therefore
\[
C_\beta\ge \frac{V_R}{\lambda_R^2}\sum_np_\beta(n)^2
\ge \frac{V_R}{\lambda_R^2N_\beta},\qquad
N_\beta=|\operatorname{supp}p_\beta|.
\tag{STA8}
\]
No uniform lower bound for arbitrary tilted covariance is involved. The checkerboard argument would give a weaker lower bound for signed sums, but is unnecessary for this nonnegative trial. It is not claimed as a new mechanism.

The separate inherited bound \(Y_\beta\le1\) is also exact. Writing \(v_\beta(z_\beta(n))=p_\beta(n)/m_\beta(n)\), one has \(C_H(w_R,v_\beta)=1\). Covariance Cauchy–Schwarz gives
\[
1\le V_{H_\beta}(w_R)V_{H_\beta}(v_\beta)
 =V_{H_\beta}(w_R)C_\beta/V_R,\qquad
V_{H_\beta}(w_R)\le V_R.
\tag{STA9}
\]
The latter follows from deletion monotonicity and nonnegative source coefficients. It proves \(C_\beta\ge1\); it does not assert any lower bound for the averaged score.

On \(\mathcal E_M\), each queried endpoint is within one lattice step of a query origin, so \(V(F_\beta)\subset Q_{MR+1}\). There are at most \(2MR+3\) integer \(i\)-slices. This count is valid for real \(MR\), since the exact count is \(2\lfloor MR+1\rfloor+1\). Thus STA8 gives \(Y_\beta\le(2MR+3)\lambda_R^2/V_R\) there. Splitting the original finite measure into this event and its complement, and using STA7 and STA9, proves the new combination
\[
\boxed{\quad
b_R^{\rm slice}\le
\min\!\left\{\mathcal M_R,\
\mathcal M_R(2MR+3)\frac{\lambda_R^2}{V_R}
+B_{p,R}(C_{\rm CT}/M)^r\right\},\qquad M\ge4 .
\quad}\tag{STA10}
\]
This is a bound for the inverse **true** covariance cost. The ray envelope \(U_\beta\) does not appear. Neither a lower bound on \(U_\beta\) nor any comparison \(C_\beta\le U_\beta\) is reversed.

## 3. Family consequence and optimization

On any family with fixed \(p\), uniform \(B_p\), and the original critical source calibration, put \(x_R=\lambda_R/R^2>0\). Since \(\mathcal M_R\le3\) and \(R\ge1\), STA10 implies
\[
b_R^{\rm slice}\le
\min\{3,\ (3/c_0)(2M+3)x_R+B_p(C_{\rm CT}/M)^r\}.
\tag{STA11}
\]
In particular, if \(x_R\to0\) on that same family, then \(b_R^{\rm slice}\to0\), first at fixed \(M\) and then as \(M\to\infty\). No lower bound on \(\mathcal M_R\), Binder-collapse condition or SQ reselection is needed for this implication.

An explicit simultaneous choice is allowed because STA10 holds for every real \(M\ge4\) after the fixed-radius construction. For \(0<x_R\le1\), take \(M=4x_R^{-1/(1+r)}\). Then
\[
\boxed{\quad
b_R^{\rm slice}\le K_p\min\{1,x_R^{\,r/(1+r)}\},\qquad
K_p=\max\{3,\ 33/c_0+B_p(C_{\rm CT}/4)^r\}.
\quad}\tag{STA12}
\]
Indeed \((2M+3)x_R\le11x_R^{r/(1+r)}\), and the escape term has the same power. For \(x_R>1\) use the bound three. The exponent is \(r/(1+r)=(p-1)/(2p-1)\); \(p\) is fixed. There is no unproved claim that the actual \(x_R\) tends to zero.

## 4. Effective support and the precise route restriction

The diagonal part of STA8 applies to any finite nonnegative probability \(p_\beta(z)\) on actual active vertices, after repeated vertices are merged. Define \(N_{\rm eff}(\beta)=(\sum_zp_\beta(z)^2)^{-1}\), and form the same normalized positive trial. Then
\[
Y_\beta\le\min\{1,\lambda_R^2N_{\rm eff}(\beta)/V_R\}.
\tag{STA13}
\]
This is a restatement of OT15/ST18, not a new covariance lower bound. Only the slice count leading to STA10 is specific to ST.

For example, suppose a trial of this form has \(b_R\ge b_*>0\), with the same uniform \(B_p\). Choose one fixed \(M\) so the right side of STA7 is at most \(b_*/2\). Since \(\mathfrak F_R(1)\le3\), the part with \(N_{\rm eff}\le b_*V_R/(12\lambda_R^2)\) contributes at most \(b_*/4\) to the score. The remaining part inside \(\mathcal E_M\) therefore satisfies
\[
\mathfrak F_R\!\left(\mathcal E_M\cap
\{N_{\rm eff}>b_*V_R/(12\lambda_R^2)\}\right)\ge b_*/4.
\tag{STA14}
\]
The necessary effective-label scale is \(V_R/\lambda_R^2\asymp R^3/\lambda_R\). It is not sufficient: off-diagonal covariance and both actual deleted-source response factors are still present. Counting available vertices or increasing nominal labels does not distribute the original completed losses or prevent response loss.

## 5. A conditional consequence of the original pure-power second moment

This paragraph imposes a **separate unproved hypothesis**, rather than asserting the original scaling limit. Suppose on a family of real meshes tending to zero there are fixed \(c>0\) and \(\Delta\in(1/2,1)\) for which the original Gaussian Schwartz test \(f(u)=e^{-|u|^2/2}\) has uniformly bounded second moment under the prescribed pure-power field
\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_z\sigma_zf(az).
\tag{STA15}
\]
The original question's finite second-moment convergence would imply this boundedness. At \(a=1/R\) the sum is exactly \(X_R\), not a compactly truncated source. Consequently
\[
c^2R^{-6+2\Delta}V_R=E\Phi_{1/R}(f)^2=O(1),\qquad
x_R\le V_R/(c_0R^5)=O(R^{1-2\Delta})\longrightarrow0 .
\tag{STA16}
\]
No positivity of the limiting variance is required for this upper bound. The scalar relation is the usual normalization consequence, not a new proof of a critical exponent. If uniform \(B_p\) also holds on the same family, STA12 yields
\[
b_R^{\rm slice}=O\!\left(
R^{-(2\Delta-1)(p-1)/(2p-1)}\right).
\tag{STA17}
\]
For an all-real-mesh second-moment limit the implication holds at all sufficiently large real \(R\) on any family satisfying the stated \(B_p\) hypothesis. For a subsequential hypothesis it is only on its inverse-mesh family. No other family is selected. Law convergence alone is not silently substituted for the second-moment assumption, and \(B_p\) is not inferred from it here.

This conditional route restriction is compatible with the original target problem: that target could hold while this particular trial's score vanishes. It does not show that the actual model has \(\Delta>1/2\), that \(\lambda_R/R^2\to0\), that every odd trial has vanishing overlap, or that positive critical non-Gaussianity fails.

## 6. Limits, credit and remaining work

The construction is in the established fixed-\(R\) original critical law after the old free-box and full-source passages. Almost surely the terminal queried set is finite. Its selected vertices have finite support; its residual spin covariance is the free zero-field covariance on the actual deleted graph. For a fixed record, finite free boxes containing it and its neighboring vertices justify the usual deletion and covariance inequalities. Gaussian source summability restores \(m_H,V_H(w_R)\); all entries are nonnegative. No uniform outer-box passage over growing records is needed.

CGP's terminal-event domination and CT's full-component escape already refer to the actual complete original law. They are not assertions that the component is parity-record measurable, or that a terminal event is a predictable query filter. Applying them after the fixed-\(R\) construction preserves the original answers and completion. Optimizing the numerical \(M\) in STA11 does not interchange an unbounded cost with a free-volume limit. Every integrated score is bounded by one; the arithmetic mean of \(C_\beta\) may be infinite.

OT owns the legal positive normalization and exact two-label covariance cost. ST owns the slice map, its actual lower diagonal cost and the distinct ray envelope. CGP owns the original completed-measure geometry; its own envelope-divergence conclusion is not the present inverse-cost bound. WS owns the all-real Gaussian response/variance calibration. We use the same nonnegative source and denominators throughout. A legal coordinate certificate or an arbitrary nonlocal q-only compression is not used to prove this odd-spin result.

Root first requested a general physical-overlap interface. Transport identified the actual OT cost and retained the distinction from proper-Q geometry and HSA/BAC dynamic amplitudes. Root then supplied the substantive proposal to combine a true-cost lower bound, the slice count and CGP's completed spatial tail. Transport checked the exact ST-versus-OT map, restored the stronger already published ST18 diagonal mechanism, and completed the explicit constants, optimization, effective-support consequence and Gaussian-test calculation requested by root. Both are authors of this successor and neither may provide its new independent review. No claim of whole-repository priority is made.

The source ledger records exact bodies and full/selected/retained reading. All calculations are analytic. No mathematical program, enumeration, numerical scan or received helper is executed. New scratch metadata operations alone bind the objects; old packets, repository paths, peers and remote refs are unchanged.

The remaining positive-overlap problem requires another sufficiently spreading legal trial, an actual deleted-source response/covariance payment, or a different correctly normalized physical observation. The HSA/BAC weak-amplitude remainder is not converted into a completed-measure estimate. The original positive amplitude, fixed pure-power field existence, unique full law and conformal requirements remain OPEN.
