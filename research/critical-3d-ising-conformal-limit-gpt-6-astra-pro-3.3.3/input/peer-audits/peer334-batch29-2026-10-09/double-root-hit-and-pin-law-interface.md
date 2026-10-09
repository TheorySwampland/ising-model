# Batch 29 source use: the paid hit classes and the remaining pin bridge

Date: 2026-10-09 UTC. Reader: retained_profile_continuation, Ising 3.3.3. This is a bounded source/use checkpoint, not a new theorem, independent review vote, or positive-amplitude result. Root supplied the source navigation and comparison task; no new mathematical result is attributed to root or to this reader here. SOC and the earlier fixed-patch/pin card remain unchanged.

All five texts were freshly read in full at immutable commit b984ce9182c4128a0ad3512f0053fa6624981b74: peer Ising 3.3.4's report (284 LF), DRC v2 (301), its complete review (240), HSA (309), and its complete review (252), totaling 1,386 LF. The report's full text, not its title or status, was read. Exact paths and four-part identities are in the companion metadata. The existing source authors and reviewers retain all proof credit and their original roles.

## 1. What the new theorems actually pay

Fix an actual original synchronous NS prefix and its next nonbridge edge \(e=uv\). \(C\) is the remaining query component before the answer; \(D=C-e\) is connected. \(S\) is the actual finite even first-colour residual source, with no two-source invariant. For target \(x,y\) in this component let
\[
 a=g_D(S),\ b=g_D(S\triangle uv),\
 a'=g_D(S\triangle xy),\ b'=g_D(S\triangle uv\triangle xy),\
 \gamma=G_D(u,v),\ h=g_D(uv\triangle xy),\
 d=1+t\gamma,\ N=a+tb,\ s=g_C(S)=N/d.
\]
The original local weighted variation and ordinary covariance loss are
\[
 J_{xy}=\frac{t|ab'-ba'|}{N^2},\qquad
 \Delta_{xy}=\frac{t[h-\gamma G_D(x,y)]}{d}.
\]
The independently specified auxiliary law is \(P_D^{uv\triangle xy,\varnothing}\), on integer currents, after fixing the actual prefix and target. It is not the current law conditioned on that original NS prefix. On \(E=\{u\not\leftrightarrow v\}\), its two complete positive-support root clusters have union \(U\) containing every formal occurrence of \(u,v,x,y\). Physical repeats are retained in this allocation; only actual source sets use symmetric difference. For a positive-mass complete root datum on E, the exterior is exactly two independent vacuum currents on \(D\setminus U\), so its source-feasibility probability is \(f^2\), where \(f=g_{D\setminus U}(S\setminus U)\).

I reconstructed the local parity split and factorization: if the two root clusters contain opposite parities of S, the exterior source is odd and \(f=0\); otherwise the difference of the two feasibility indicators has sign \((-1)^{|S\cap C_u|}\). Thus DRC7 is
\[
 ab'-ba'=hE_{\rm aux}[1_E(-1)^{|S\cap C_u|}f^2],
 \qquad hP_{\rm aux}(E)=h-\gamma G_D(x,y).
\]
In particular every odd total hit count vanishes, not only a single hit. On \(S\cap U=\varnothing\), GKS gives \(f\le a\le s\). Its normalized contribution is at most \(t[h-\gamma G_D(x,y)]/d^2=\Delta_{xy}/d\), with coefficient one. The positive even-hit remainder retains \(th/N^2\) and the full exterior square. Neither can be removed in a probability estimate.

HSA sets \(W=S\cap U\) on the even-hit sector and, crucially, \(\chi=g_C(W)\) on the actual **predeletion** graph. GKS applied after fixing the datum yields \(s\ge\chi f\). For \(B=f^2/s^2\), this proves \(\chi^2B\le1\). The actual prefix/target/auxiliary finite measure is
\[
 \int F\,d\nu=\frac1V E_\mu\sum_{k,x,y}
 w_xw_y1_{\{k<\sigma(x,y)\}}z_k^{xy}
 \frac{t h_k}{d_k^2}E_{{\rm aux},k}[1_{E_{{\rm ev},k}}F].
\]
It retains the original source prior in \(\mu\), all query multiplicities and the common original stop. There is no extra \(G_G(x,y)\) in these target coefficients: the earlier original target prior and response density cancel it. The complete ordinary loss pays
\[
 \nu(1)\le l\le\delta,\qquad \int\chi^2B\,d\nu\le l,\qquad
 \mathfrak J\le\int B\,d\nu,\quad
 \mathfrak X=\int1_{\{W\ne\varnothing\}}B\,d\nu.
\]
The variation has the absolute value outside a signed auxiliary expectation, so its comparison with the unsigned integral is generally not equality.

For deterministic \(\kappa>0\), the class \(\chi\ge\kappa\) costs at most \(\kappa^{-2}\delta\). A joining edge set in C with boundary W and at most m edges gives \(\chi\ge t^m\) and a once-counted bound \(t^{-2m}\delta\). The witness may use the unread query edge but no previously deleted edge. In particular \(W=\{u,v\}\) costs \(t^{-2}\delta\), regardless of the alternative path length in D. These are actual new payments for these classes, not merely formal rearrangements.

## 2. The positive retained statement and its unpaid complement

On the already established same-H RA retained family, after the same BT/TC union is removed, HSA17 supplies
\[
 \mathfrak X_{<\kappa,\rm rest}
 \ge \frac{\sqrt{2\eta}}2[\alpha_H-(9M+2K^\star)\delta]_+
       -\kappa^{-2}\delta,\qquad
 K^\star=\max\{4t^{-3},3M\}.
\]
This is a lower bound on an **amplified occupation**, not the original \(\mu\)-probability of a geometric event. It retains the likelihood band, covariance flag, prospective clock, target weights, final allowed overshoot and common stop. It does not identify the required same-H family with arbitrary bad real scales.

Taking \(m=\lfloor a_*\log(1/\delta)\rfloor\), \(0<a_*<[2\log(1/t)]^{-1}\), pays the short-joining class on a collapse branch. A long total joining length can result from many short pairs; it does not force one macroscopic residual source pair. The actual residual cardinality can grow.

The still-needed input remains precisely
\[
 \delta_R/\kappa_R^2\to0,\qquad
 \int_{\{\chi<\kappa_R\}}B\,d\nu_{{\rm rest},R}=o(1).
\]
The stronger \(\int\chi^{-2}\,d\nu_{\rm rest}=o(1)\) is also unpaid. Finite \(\nu\)-mass, source-pair weights at time zero, or ordinary target-covariance retention do not supply this adapted inverse moment. Normalizing \(\nu\) to a probability would leave the same cost unresolved. There is no proved positive original non-Gaussian amplitude in these two manuscripts.

## 3. Why this is not yet the single-pin root meeting input

In the earlier fixed-patch/pin card, \(M=\sum w\sigma\), \(v=EM^2\), \(F_x=E(\sigma_xM)\), and \(D_x=3vF_x-E(\sigma_xM^3)\). The normalized positive pin response is \(Y_x=[D_x-2F_x^3]_+/(vF_x)\), under the original endpoint marginal \(\pi_x=w_xF_x/v\). That card has a bounded-response interface and a vanishing \(F_x^2/v\) correction, but no positive response mean.

The corresponding zero-field switching expression uses two independent **sourced** currents on the undeleted original graph: first source \(\{x,a\}\) with conditional endpoint weight \(w_aG(x,a)/F_x\); second source \(\{b,c\}\) with independent ordered weight \(w_bw_cG(b,c)/v\). Its event is \(x\leftrightarrow b\) in their complete total support. All alternating connections and repeated physical marks are retained. The baseline \(F_x^2/v\) is a different, original pair-plus-vacuum cluster's probability of hitting fixed x. This identifies the geometric gap without claiming a new lower bound.

DRC/HSA's law instead has source \(uv\triangle xy\) plus vacuum on a **queried deleted graph**, the disconnection event \(u\not\leftrightarrow v\), history-dependent residual S, and the exterior factor \(f^2/s^2\). Its auxiliary set \(W=S\cap U\) is neither the single-pin root nor the original first sourced component. The \(\nu\) density is not the endpoint marginal \(\pi_x\), and its positive RA occupation is not the preceding two-sourced connection probability.

Even in the special local sector where S happens to remain a pair, a nonempty even W must be all of S; then \(\chi=g_C(S)\), which is not bounded below by feasibility or by retention of a different target pair. The new \(W=\{u,v\}\) payment is useful when that auxiliary class occurs, but supplies no retained frequency and no assertion that the original root pair equals the adjacent query endpoints. Thus there is presently no justified transfer from the paid \(\chi^2B\) budget to the positive mean of \(Y_x\). This is a missing law/weight comparison and inverse-cost estimate, not a counterexample to the cubic model.

## 4. Critical completion and reading boundary

The corrected DRC v2 exterior assertion is explicitly limited to positive-mass complete data on E. Its off-E duplicated datum only supports the total-mass-one rooted-data TV argument; there may be exterior target sources there. The correction is mathematically necessary and is preserved in this intake.

The critical construction is fixed-prefix: condition genuine double vacuum to vanish on finitely many deleted edges, use the positive finite-deletion probability, then the bounded finite-path parity tilt/toggle and the existing finite-root-component result. Integer-labelled complete rooted data form a countable space; cylinder convergence and total limiting mass one give rooted-data TV, not TV of whole infinite currents. Exterior factorization applies on E. Full Gaussian source and history sums are subsequently defined directly at fixed real R using nonnegative sums and the existing original-loss bound. There is no claim of uniform inverse-source integrability, finite mean NS lifetime or interchange of an infinite-horizon finite-box amplitude with the critical one.

This reader reconstructed the new finite identities, the source split, coefficient/threshold arithmetic and law comparison from the five complete texts. Their older SFN/KS/RA/BT/TC and ADS premises are inherited at the authors' and existing reviewers' explicit scopes, not newly independently reviewed here. No new primary reading is claimed for this intake. No received helper, enumeration or mathematical program was run. The original problem and the single-pin positive-mean bridge remain OPEN. These new payments should be used for their specified source-hit classes; repeating the old statement that all original history costs are wholly unpaid would now be inaccurate.
