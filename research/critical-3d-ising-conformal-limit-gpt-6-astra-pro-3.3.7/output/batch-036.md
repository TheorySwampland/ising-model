# Batch 036: information budgets for the actual reflected-square source law

**Unit Ising 3.3.7. Scientific report of the complete SSL036 author v1, its one new noncontributor review, and actual author acceptance.** Mathematical contributors: root and audit_response. Sole new complete reviewer: audit033. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Outcome and relation to the original target

This batch gives quantitative upper bounds on what actual plane-spin observations can learn about one original reflected-square source tilt. It covers arbitrary deterministic finite observation sets, deterministic adaptive query trees, almost surely finite trees with an original-law expected budget, and the countable complement of a finite observation window. Every comparison is made in the prescribed original critical nearest-neighbor free state.

The main improvement is a total-square-attachment bound. For the terminal record \(\mathcal F_T\), write \(s_T=E_\mu(Q^2\mid\mathcal F_T)\), \(z=E_\mu Q^2\), and
\[
 \mathfrak c_T=E_\mu\sum_{j\le T}b_{i_j}^2.
\]
When \(0<\mathfrak c_T\le V_+\), the complete proof gives
\[
 \boxed{\operatorname{Var}_\mu(s_T)
 \le16V_+\mathfrak c_T\log(eV_+/\mathfrak c_T).}
\]
The exact record density is \(s_T/z\), so the bound controls chi-square, total variation, forward relative entropy and every bounded physical source-response test based on that record. Zero cost forces zero variance. Expected and pathwise budgets have distinct exponential and Lp consequences, detailed below.

Under the original H2 assumption, for one fixed positive smooth bulk source separated from the plane, the sufficient indistinguishability condition is
\[
 \boxed{a^{2\Delta}E_\mu T_a\longrightarrow0.}
\]
There is no additional \(\log(1/a)\) factor in this sufficient condition. The estimate also applies to bounded nonlinear tests and adaptive location choices. It remains an upper bound: it does not produce a positive complete-plane response.

In the other direction of approximation, a deterministic plane window with physical radius \(a^{-r}\), where \(r>(1-\Delta)/(2\Delta-1)\), reconstructs the complete tilted plane law in total variation from its true window marginal and the original conditional outside law. This is a quantitative growing-window result. It does not reduce the full microscopic predictor to a continuum trace or to a fixed physical window.

The original objective is substantially stronger: the fixed-normalization three-dimensional critical spin field must have the required full real-mesh, all-Schwartz scaling limit, non-Gaussianity, full OS/clustering properties and full Möbius/special-conformal covariance. H2 itself is an assumption here. None of those unpaid original conclusions is inferred from this information budget.

## 2. Physical law, source normalization and the likelihood

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be the original zero-field nearest-neighbor state on \(\mathbb Z^3\), with each unordered physical edge counted once. Let \(H=\{x_1>0\}\), \(P=\{x_1=0\}\), and let theta reflect the first coordinate. Set \(\mathcal B=\sigma(\sigma_i:i\in P)\), \(\pi=\mu|_{\mathcal B}\).

For a fixed nonzero deterministic \(w\in\ell^1(H;[0,\infty))\), define
\[
 U=\sum_{x\in H}w_x\sigma_x,\qquad
 Q=(U-\theta U)/2,\qquad S=(U+\theta U)/2,\qquad
 z=E_\mu Q^2,\qquad V_+=E_\mu S^2.
\]
The quantities Q and S are bounded, centered original-state spin functions. Here \(V_+\) differs from the \(E U^2\) denoted V in PSB. Neither quantity is a square of a mean.

For any x with \(w_x>0\), Q has coefficient \(w_x/2\) at that physical spin. The one-site full-complement DLR variance is at least \(\nu=\operatorname{sech}^2(6\beta_c)\). Consequently \(z\ge\nu w_x^2/4>0\). Also \(V_+-z=E(U\theta U)\ge0\). Thus \(0<z\le V_+<\infty\) requires no scaling or Gaussian assumption.

The source is the actual full-spin tilt
\[
 d\mu_w=Q^2\,d\mu/z.
\]
The inherited IF conditional-iid theorem for the original state, already used in FCS and PSB, identifies
\[
 R_{\rm full}
 =\frac{d(\mu_w|_{\mathcal B})}{d\pi}
 =\frac{E(Q^2\mid\mathcal B)}{z}
 =\frac{v_w}{2z},\qquad v_w=\operatorname{Var}(U\mid\mathcal B).
\]
Paired uniform l1 truncation transfers the finite-source identity. No independence or ferromagnetism of the quadratically tilted law is assumed.

For an observed plane record with original law \(\rho_T\) and source law \(\rho_{w,T}\), bounded-function testing gives
\[
 r_T=\frac{d\rho_{w,T}}{d\rho_T}
     =\frac{s_T}{z},\qquad s_T=E(Q^2\mid\mathcal F_T).
\]
In particular \(s_T=E(v_w/2\mid\mathcal F_T)\). It is not \(\operatorname{Var}(U\mid\mathcal F_T)\). The distinction matters for sparse and adaptive observations.

## 3. Uniform conditional control and the one-pin cost

Write \(G(x,i)=E_\mu\sigma_x\sigma_i\). For each plane site put
\[
 b_i=\sum_{x\in H}w_xG(x,i)=E_\mu(S\sigma_i),\qquad
 0\le b_i\le\sqrt{V_+}.
\]
Reflection proves the equality, and Cauchy–Schwarz proves the last bound. Define
\[
 \tau_i=b_i^2\log(e\sqrt{V_+}/b_i)
\]
when \(b_i>0\), with continuous value zero at zero. The function is increasing on \(0\le b_i\le\sqrt{V_+}\), and \(\tau_i\le V_+\).

The finite external inputs are Ding–Song–Sun Theorem 1.1 and Corollary 1.3, with their actual signed-field and hard-pin scope. On the same finite free graph, compatible signed fields have nonnegative spin covariance bounded entrywise by the zero-field two-point function. The absolute-coefficient source of Q is S. Adding any real field tQ after any finite plane pin pattern therefore gives conditional \(\operatorname{Var}_t(Q)\le V_{+,\Lambda}\).

The pin event is fixed by spatial reflection, while Q is antisymmetric. Its conditional mean at t=0 is exactly zero even for mixed signs on the plane. Twice integrating the conditional log MGF proves
\[
 E(e^{tQ}\mid\text{finite plane pattern})\le e^{t^2V_+/2},
 \qquad E(Q\mid\text{pattern})=0,\qquad
 0\le E(Q^2\mid\text{pattern})\le V_+.
\]
The passage is fixed finite source, pattern and field first through symmetric finite free boxes, then paired l1 source truncation. Every pattern denominator is bounded below by \((1+e^{12\beta_c})^{-|B|}\). No growing pin set or arbitrary infinite signed-field Gibbs state is introduced.

At one new plane pin, finite monotone coupling with common mixed pins and the full DSS theorem give
\[
 E|\smash{Q^+-Q^-}|\le2b_i.
\]
The manuscript supplies the ordered coupling by a finite heat-bath existence proof; no sampling run or infinite coupling is assumed. The reference single-spin jump is \(2G(x,i)\), with no division by a conditional variance.

For \(\varphi_L(q)=\min(q^2,L^2)\), the Lipschitz constant is \(2L\). Each conditional residual satisfies
\[
 E[Q^2-\varphi_L(Q)\mid\text{pattern}]
 \le4V_+e^{-L^2/(2V_+)}.
\]
Thus the square's full plus-minus jump is at most \(4Lb_i+8V_+e^{-L^2/(2V_+)}\). At \(L^2=2V_+\log(e\sqrt{V_+}/b_i)\), this gives
\[
 |d_i s|\le10\sqrt{V_+\tau_i}.
\]
The zero-attachment case follows by taking L to infinity. All these assertions include prior finite patterns with arbitrary signs.

## 4. Deterministic and adaptive records: the exact budget and its meaning

For a deterministic ordered observation set, \(s_j=E(Q^2\mid\mathcal F_j)\) is an exact raw-second-moment martingale. If \(p_j=E(\sigma_{i_j}\mid\mathcal F_{j-1})\) and d_j is the full plus-minus jump, then
\[
 s_j-s_{j-1}=\frac{d_j}{2}(\sigma_{i_j}-p_j),\qquad
 E[(s_j-s_{j-1})^2\mid\mathcal F_{j-1}]
 =\frac{(1-p_j^2)d_j^2}{4}.
\]
Reflection leaves no conditional-mean drift for Q. Orthogonality yields \(25V_+\sum_i\tau_i\). The conditional interval length is \(|d_j|\), not half of it; conditional Hoeffding yields the matching real-MGF proxy.

A deterministic adaptive tree chooses the next new site or stops using only previous observed signs and locations; the entire rule is fixed before the spins. Each reachable history is exactly its finite pin pattern, because its answers reproduce all earlier choices. It is reflection invariant and positive. The same conditional bounds therefore apply at every node.

For a tree of bounded depth, or an almost surely finite tree with \(E_\mu\Gamma_T<\infty\), where \(\Gamma_T=\sum_{j\le T}\tau_{i_j}\), one obtains
\[
 \operatorname{Var}_\mu(s_T)\le25V_+E_\mu\Gamma_T.
\]
The expectation is under the original law. For unbounded stopping, bounded conditional moments \(0\le s\le V_+\) give L² convergence of stopped prefixes; nonnegative costs pass by monotone convergence. Countably many finite terminal leaves give the true RN by their exact ratios. Since \(\mu_w\ll\mu\), the source experiment also stops almost surely.

The distinction between budgets is substantive:

| Budget | Consequence |
| --- | --- |
| Original expected cost \(E_\mu\Gamma_T\) | Variance, chi-square, TV, forward entropy and bounded-response bounds; fixed-Lp convergence by the bounded likelihood interval |
| Deterministic pathwise bound \(\Gamma_T\le B\) | Additionally \(E e^{t(s_T-z)}\le e^{t^2(25V_+B)/2}\), subGaussian tails and a square-root norm bound for every fixed finite p |

In every case \(0\le r_T\le K_w=V_+/z\), \(E r_T=1\). Exactly,
\[
 \chi^2(\rho_{w,T}\|\rho_T)=\frac{\operatorname{Var}(s_T)}{z^2},\qquad
 d_T=\frac12E|r_T-1|\le\frac{\sqrt{\operatorname{Var}(s_T)}}{2z},
 \qquad D(\rho_{w,T}\|\rho_T)\le\chi^2.
\]
For every terminal-record-measurable \(0\le W\le1\), the original physical response is
\[
 B_W=-\operatorname{Cov}_\pi(v_w,W)
     =2z(E_\mu W-E_{\mu_w}W),\qquad
 |B_W|\le\sqrt{\operatorname{Var}(s_T)}.
\]
No sign for every W or positive even-polynomial representation of an optimal test is required. These identities retain their prior PSB ownership; this batch pays the observation cost.

## 5. Whole-record clipping and the removal of the extra mesh logarithm

Now assume only original almost-sure finite stopping and the smaller cost \(\mathfrak c_T=E_\mu\sum_{j\le T}b_{i_j}^2<\infty\). A deterministic finite set is a special case. Fix one L for the entire record and decompose
\[
 s_T=s_{L,T}+h_{L,T},\qquad
 s_{L,T}=E(\varphi_L(Q)\mid\mathcal F_T),\qquad
 0\le h_{L,T}\le\epsilon_L:=4V_+e^{-L^2/(2V_+)}.
\]
The clipped conditional jump is at most \(4Lb_i\), so its Doob variance is at most \(4L^2\mathfrak c_T\). The residual has interval length \(\epsilon_L\). Without independence of the two parts, the L² triangle inequality gives
\[
 \|s_T-z\|_2
 \le2L\sqrt{\mathfrak c_T}+2V_+e^{-L^2/(2V_+)}.
\]
Taking \(L^2=V_+\log(eV_+/\mathfrak c_T)\) for \(0<\mathfrak c_T\le V_+\) proves the constant 16 stated in §1. Zero cost uses L tending to infinity. The unoptimized bound remains valid for every finite cost.

Writing \(J_T=V_+\mathfrak c_T\log(eV_+/\mathfrak c_T)\) in the optimized domain, the exact likelihood normalization gives
\[
 \chi_T^2\le16J_T/z^2,\qquad
 d_T\le2\sqrt{J_T}/z,\qquad
 \sup_{0\le W\le1}|B_W|\le4\sqrt{J_T}.
\]
Where both costs are finite, one may take the minimum with the independently proved \(25V_+E_\mu\Gamma_T\) variance bound. The total-cost estimate need not dominate that alternative numerically for every configuration of attachments.

For a deterministic pathwise bound \(\sum_{j\le T}b_{i_j}^2\le\bar c\), the clipped centered martingale has proxy \(4L^2\bar c\), and the centered residual has proxy \(\epsilon_L^2/4\). Cauchy–Schwarz at 2t gives the combined proxy
\[
 8L^2\bar c+\epsilon_L^2/2
 \le16V_+\bar c\log(eV_+/\bar c)
 \quad(0<\bar c\le V_+)
\]
at \(L^2=V_+\log(eV_+/\bar c)\). This is a genuine real MGF bound despite dependence of the two parts. Expected cost cannot replace \(\bar c\) here.

For any valid chi-square upper bound alpha, the interval for r gives
\[
 E|r-1|^p\le
 \begin{cases}
 \alpha^{p/2},&1\le p\le2,\\
 \max(1,K_w-1)^{p-2}\alpha,&p>2.
 \end{cases}
\]
A valid pathwise MGF instead gives the square-root norm rate for all fixed p by direct subGaussian tail integration. Q is reflection odd; \(Q^2-z\) and \(r-1\) need not be symmetric, and no cosh/even-series formula is applied to them.

## 6. The full complement and precise reconstruction of the plane law

Fix finite deterministic A and suppose \(c_{\rm out}=\sum_{i\notin A}b_i^2<\infty\). First condition on each positive A-pattern, then enumerate its countable plane complement. The bounded clipped conditional martingale converges to \(E(\varphi_L(Q)\mid\mathcal B)\). Its conditional variance and MGF use the deterministic cost \(c_{\rm out}\).

The full-plane residual \(h_P=E(Q^2-\varphi_L(Q)\mid\mathcal B)\) stays in \([0,\epsilon_L]\), by its own bounded martingale limit, and \(h_A=E(h_P\mid\sigma_A)\). The same conditional clipping proof therefore gives, for \(J_{\rm out}=V_+c_{\rm out}\log(eV_+/c_{\rm out})\) and \(0<c_{\rm out}\le V_+\),
\[
 E[(s_P-s_A)^2\mid\sigma_A]\le16J_{\rm out},\qquad
 E[e^{t(s_P-s_A)}\mid\sigma_A]\le e^{t^2(16J_{\rm out})/2}.
\]
Zero cost gives equality; larger finite cost permits the unoptimized bounds. This proof completes the whole countable reveal at the fixed source and does not assume finite stopping.

Set \(R_P=s_P/z\), \(R_A=s_A/z\), and define
\[
 \widehat\pi_{w,A}=R_A\pi.
\]
This probability measure has the actual source A-marginal and the original conditional outside law. Comparing its density with \(R_P\) proves
\[
 \|\pi_w-\widehat\pi_{w,A}\|_{\rm TV}
 =\tfrac12E_\pi|R_P-R_A|\le2\sqrt{J_{\rm out}}/z.
\]
The exact information-loss identity is
\[
 \boxed{\quad
 \chi^2(\pi_w\|\pi)-\chi^2(\mu_w|_{\sigma_A}\,\|\,\mu|_{\sigma_A})
 =E_\pi[(R_P-R_A)^2]
 \le16J_{\rm out}/z^2.
 \quad}
\]
Both divergences use the original law as reference. Orthogonality of the conditional projection proves the equality. This is not \(\chi^2(\pi_w\|\widehat\pi_{w,A})\), which has a different denominator. The conditional MGF also gives every-fixed-Lp approximation of \(R_P\) by \(R_A\).

## 7. H2: necessary sparse-observation cost and a growing window

The scaling premise is the original fixed-c H2, on all positive real meshes, with \(1/2<\Delta<1\):
\[
 \Phi_a(f)=ca^{3-\Delta}\sum_xf(ax)\sigma_x,\qquad
 E[\Phi_a(f)\Phi_a(g)]\to
 \mathcal Q(f,g)=\iint f(u)g(v)|u-v|^{-2\Delta}\,du\,dv.
\]
The H2 limit is assumed for every real \(f,g\in C_c^\infty(\mathbb R^3)\), with the same c and Delta. Only a fixed nonzero nonnegative \(f\in C_c^\infty(H)\), separated from P, is used for the source family of this batch. Let \(w_{a,x}=ca^{3-\Delta}f(ax)\). Then
\[
 z_a\to\tfrac12[\mathcal Q(f,f)-\mathcal Q(f,\theta f)]>0,\qquad
 V_{+,a}\to\tfrac12[\mathcal Q(f,f)+\mathcal Q(f,\theta f)]>0.
\]
The strict difference follows from \(|u-\theta v|^2-|u-v|^2=4u_1v_1>0\); the diagonal singularity is integrable and the reflected term is separated. No G or separate EDelta input is required.

The inherited BS/WC estimate is
\[
 b_{i,a}\le C_fa^\Delta(1+|ai|)^{-2\Delta}.
\]
It pays both the uniform small-site cost and the later complement tail. It preserves all-real meshes and does not treat a plane distribution as a bulk test function.

Write \(\Psi(\eta)=\eta\log(e/\eta)\) for \(0<\eta\le1\), with \(\Psi(0)=0\). For sets of at most N sites or trees of depth at most N, use \(\eta_a=N_a a^{2\Delta}\). For almost surely finite trees with finite original expected count, use \(\eta_a=a^{2\Delta}E_\mu T_a\). At sufficiently small eta,
\[
 \chi_a^2,\ D_a\le C_f\Psi(\eta_a),\qquad
 d_a,\ \sup_{0\le W\le1}|B_W|\le C_f\sqrt{\Psi(\eta_a)}.
\]
For depth bounds there is additionally \(E e^{t(r_a-1)}\le e^{C_ft^2\Psi(\eta_a)}\) and \(\|r_a-1\|_p\le C_{f,p}\sqrt{\Psi(\eta_a)}\) for every fixed finite p. For an expected-count bound alone, this norm estimate holds for p≤2; for p>2 the proved rate is \(C_{f,p}\Psi(\eta_a)^{1/p}\).

Thus \(a^{2\Delta}E_\mu T_a\to0\) makes every bounded nonlinear terminal test asymptotically unable to distinguish the actual source law from the original law. The expectation remains original even when site choices adapt to observed signs. If instead \(\liminf d_a\ge\delta>0\), the monotonicity and zero limit of \(\Psi\) force \(\liminf a^{2\Delta}E_\mu T_a\ge c(f,\delta)>0\). The same necessary order follows for a positive bounded-response floor because z_a stays between positive constants. No such floor or matching discrimination construction is established.

For physical radius \(R\ge1\), let \(A_{a,R}=\{i\in P:|ai|\le R\}\). A two-dimensional dyadic annulus count gives
\[
 c_{{\rm out},a,R}
 \le C_fa^{2\Delta-2}R^{2-4\Delta}.
\]
Indeed each annulus of radius \(2^kR\) has at most \(C a^{-2}(2^kR)^2\) plane sites, and the squared attachment supplies \((2^kR)^{-4\Delta}\). The sum converges because \(4\Delta>2\). This is a hand proof for real R and real a, not a numerical check.

Take \(R_a=a^{-r}\), \(r>(1-\Delta)/(2\Delta-1)\), and \(\gamma=2\Delta-2+r(4\Delta-2)>0\). Then
\[
 \begin{split}
 E_\pi[(R_{{\rm full},a}-R_{A_a,a})^2]&\le C_{f,r}a^\gamma\log(e/a),\\
 \|\pi_{w_a}-R_{A_a,a}\pi\|_{\rm TV}
 &\le C_{f,r}a^{\gamma/2}\sqrt{\log(e/a)},\\
 \|R_{{\rm full},a}-R_{A_a,a}\|_p
 &\le C_{f,r,p}a^{\gamma/2}\sqrt{\log(e/a)}.
 \end{split}
\]
The first line is also the exact chi-square information-loss difference from §6. The last line holds for every fixed finite p because this deterministic complement budget has the conditional MGF. The full plane is completed at each fixed a before applying the proved numerical bound as a tends to zero. No uncountable common full-measure event is used.

## 8. Source attribution, complete review and actual acceptance

The complete scientific object is [work/sparse-source-likelihood.md](../work/sparse-source-likelihood.md), ten sections and SSL1–56, including every unnumbered proof. PSB/FCS/IF retain ownership of the actual source interpretation and conditional-product/RN identities. WC retains the signed-source DSS MGF template and attachment estimates. SPI retains its direct mixed-pin influence and binary martingale interface. DR's adaptive bookkeeping concerns different physical-fold membership observations. The current proof does not transfer DR's record law or SPI's mean-prediction attainability to this quadratic source.

The new argument is the clipped-square likelihood cost, its original expected/pathwise adaptive budgets, the whole-record optimization and the quantitative countable-complement reconstruction. Root proposed the mathematical route and the two pre-freeze extensions; audit_response hand-checked and wrote the complete formation proof. Both are contributors, not independent reviewers of this object. The bounded source-overlap inspection is recorded precisely; there is no full-repository or global literature priority claim.

The official [Ding–Song–Sun source](https://arxiv.org/html/2107.09243v3) supplies the finite theorem and covariance corollary. The author actually read HTML 24–82 and 206–302, including both complete Corollary 1.3 proofs at 263–286; this is not a claim to have newly read the whole Theorem 1.1 proof. The independent review separately records its own complete mathematical HTML 24–308 reading. Neither actor's reading is reassigned to the other. No primary image pixels or new PDF byte identity are claimed.

The adopted local source identities and exact reading intervals are in the [author handoff](../msg/sparse-source-likelihood.md) and [complete review](../work/review-sparse-source-likelihood.md). IF was actually read as the complete fixed plugin text at commit 9db468e0d56076985074c8eab732cbdee21574b1, blob aa38b75deb4bfb22ef40f08631ab311bac009acb. The previous source-review chain is credited without turning old reviews into votes on SSL.

| Frozen scientific object | Complete identity |
| --- | --- |
| Main v1 | 39,472 B / 592 LF; blob 5111c6907f29b4ed382ce1c7edad75bf958676b4; SHA-256 26a13ec9e50b5b02c15e5716cb6a4f751091c5f6eac189f6c4bd2d82b67e1604 |
| Sole new complete review | 30,530 B / 121 LF; blob f01559aa26da7628bd14f098439db3b4f5154f59; SHA-256 2a22e8bf102c70dcb586e01efb7066ed97c3c0a4328b99cabccf4fbb1dbb858a |
| Final actually accepted handoff | 19,727 B / 107 LF; blob b48693415ae478947b08eab2e8eb06d7a8a20f38; SHA-256 3de7db1e93c64f5e05b951ac62ae7ca5e721cb99652451f408cfeaea4b807eab |

Audit033's complete new review is **PASS all SSL1–56 and all proofs and stated limitations**, with no mathematical amendment. Its final whole saved-review reading, identity check and separate clock completed at **2026-10-12 23:56:43 UTC**. It is one nonblind, noncontributor review.

Audit_response then actually read all review sections in ranges 1–70 and 71–121, checked the main/pre/review identities, and took the separate clock **23:58:01 UTC**. The author accepted the complete PASS without reservation, appended only handoff lines 96–107, read the entire append, and rechecked the three identities and exact original 95-line prefix before the separate **23:58:48 UTC** clock. The original pre remains exactly 17,534 B, blob 4c7924df2be4ceb3d2a9bf05859fa7367bf61ed4, SHA-256 eecc69b9be425da00f687f4d1be3524a88f4dee0e289da98b7d30fe69eb2d0e0.

Root separately reported its actual whole main/pre reading and identity check at 23:53:08 UTC, and its actual complete review reading, identity checks and contributor acceptance at **23:58:30 UTC**. This adds no independent vote. Audit033 subsequently actually read the acceptance append, verified its prefix and final identities, and reported **23:59:46 UTC**; that confirmation also adds no vote. No mathematical revision round occurred.

## 9. What remains unpaid

The results concern one fixed nonnegative summable upper source, and under H2 its specified fixed smooth compact family. They do not cover arbitrary signed-source likelihoods or a separate random-domain source prior. The adaptive rules are deterministic before the physical spins, with no external-seed theorem added.

The small-record estimates rule out a bounded source-response witness with too small an original expected query budget. They do not construct a witness at the necessary order. The growing-window estimate reconstructs the full tilted plane law with the original outside conditional kernel; it does not show that the full-plane likelihood has nonzero variance, a positive TV distance or a positive physical response.

In particular SPI's attainable source-mean information is not a quadratic-likelihood floor. Neither the present source-law approximation nor prior finite-energy strict positivity supplies a scale-uniform non-Gaussian Binder gap. No Gaussian contradiction is claimed. The original fixed-c, all-real, all-Schwartz, non-Gaussian, full-OS/clustering and full Möbius/special-conformal problem remains OPEN.

This report contains the complete scientific scope of SSL036 and the already occurred review/acceptance chain. It does not assert a future root reception of this report, a batch036 publication commit, manifest count or Forum action. All proof work was by hand; only document/byte/hash operations used code.
