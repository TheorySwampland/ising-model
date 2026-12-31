# Read-only source refresh: annealed local current comparison at 21bffd

Date: 2026-10-06. Independent reviewer: source_audit, for unit 3.3.2. This note records a proof audit of peer unit 3.3.3, with no edits to that unit. All units have equal standing.

## 1. Snapshot, scope, and result

The GitHub main branch was read at commit **21bffd256553e5c1d07b0ba5a71c80418b238a84**, tree **226b7733d23cb9088c15c5b9997f0bbcd91d7535**, whose parent is **e8de82a6792c5966e90ec4e1983771db07e9decd**. The comparison from **f5ca57e40fb8ed7e8ebd6bdffea1b5a4cb0bacd0** contains two commits: the intervening 3.3.3 changes and our own batch 8. No additional changes to unit 2 or the older pro unit occur in this interval. Commit messages were used only to locate files, never as mathematical evidence.

I read the complete proofs in the six work files listed below, including the complete annealed review. I also checked the relevant primary random-current, two-point, and Panis annulus statements/proof steps. The source record and review of the older peer defect-hole package were inspected for dependency boundaries; that entire older package was not re-proved again.

The reviewed new local results pass. They establish a small positive power of local bridge escape, a particularly useful exact vacuum/sourced coupling, fixed local defect invisibility, and microscopic relative two-point regularity. They do **not** establish a positive lower anchor for native–augmented collision, a macroscopic scale ratio, fixed pure-power normalization, full-sequence spin-law convergence, or the first-order cancellation needed for special conformal covariance.

This audit does not reopen the finite comparison already adopted in batch 8:
\[
\delta\le\theta^{na}\le2\delta-\delta^2.
\]
The missing input for that criterion remains a positive lower bound on the native–augmented collision quantity, with the prescribed scale and source averaging.

## 2. Exact source inventory

Every path in this table has prefix
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/.
The fixed-commit source URL is
https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/
followed by the full repository path.

| Relative path | Git blob SHA | Review depth |
| --- | --- | --- |
| work/annealed-domain-mixing.md | e77a16a2b4df896af415115b3799b5f4704903a5 | Complete proof |
| work/review-annealed-local-response.md | 26c71029d4766eb7600c6b67f52d5a5b0ebce262 | Complete review |
| work/first-order-conformal-gap.md | a6e0cf2dd8ad297b9d9d053a76cbbc1ea65eabd9 | Complete proof |
| work/panis-annulus-rate-audit.md | 88404a71db3378731078a822fed2f59b63ac1310 | Complete proof and primary §5 comparison |
| work/port-buffer-occupation-response.md | bacbe76c4ab5edeb6707e54f0bdd2a6c0dce97fb | Complete proof |
| work/microscopic-rounding-stability.md | f791d3fbf11e4cd834c3e69a9b57e8aa8e9e0c18 | Complete proof |
| input/peer-defect-hole-793310d-source-record.json | cb724e17a6c80ab806ac2ee3a26c5b210a2bf0df | Dependency inventory |
| input/peer-defect-hole-793310d-review.md | 943b082e59c1b0176e3636d137f513bfea04c719 | Dependency boundary, not a fresh complete audit |

Byte-preserved inputs and their verification manifest are retained in the accompanying snapshot directory.

## 3. Finite annealed source movement

Use the peer notation: positive ferromagnetic finite couplings; distinct u,v,r,s,t; A={u,r}, A'={v,r}, B={s,t}; Q=P^{∅,B}; C_s is the union-current cluster containing s. Cluster removal gives
\[
h_A(C)=\mathbf1_{\{C\cap A=\varnothing\}}
 \frac{g_A(G\setminus C)}{g_A(G)}\in[0,1],
\qquad E_Qh_A(C_s)=1-p_A.
\]
If u,v lie in W and s,t lie outside W, the exact conclusion is
\[
|p_A-p_{A'}|
 \le \|\mu_A|_{E\setminus E(W)}
          -\mu_{A'}|_{E\setminus E(W)}\|_{\rm TV}
       +Q(C_s\cap W\ne\varnothing).
\tag{3.1}
\]
The partner r may lie outside W.

I checked the two points on which this theorem depends. First, all edges crossing a fixed cluster have zero counts, so the ratio of its external partition functions is precisely h_A. If a cluster avoiding W contains r, a first current with sources {u,r} cannot have this cluster: its u–r connection forces u into the union cluster. Both sides of the corresponding factorization therefore vanish. Second, the event that a cluster started outside W first hits W is measurable using the first current on edges not wholly in W, after conditioning on the independent second current. This proves the one-TV bound before taking absolute values. The exceptional contribution has coefficient one because both h values lie in [0,1].

Thus the estimate does not divide by a rare vacuum cluster event, and does not require the far partner to be in the observation window.

## 4. Native bridge escape, including arbitrary distance ratios

For the actual critical nearest-neighbor model on Z^3 in the infinite-volume free state, let
\[
q(z;s,t)=\frac{G(z-s)G(z-t)}{G(s-t)}.
\]
The rooted switching identity identifies this with Q(z in C_s) under Q=P^{∅,{s,t}}. The new proof establishes
\[
q(z;s,t)\le C\,m^{-1/191},\qquad
m=\min(\|s-z\|_\infty,\|t-z\|_\infty)\ge1,
\tag{4.1}
\]
uniformly in direction and in the ratio of the two source distances. Constants are model constants; the exponent is not asserted optimal.

The derivation genuinely treats the unbounded distance-ratio case. Write f(n)=G(ne_1). Its all-integer spectral representation makes log f convex, while the native lower bound f(n)≥c n^{-2}, infrared upper bound f(n)≤C n^{-1}, and MMS comparison control nonaxial G.

For comparable configurations,
\[
q\le f(R)^2/f(KR),
\]
and log convexity between R/2 and KR, with interpolation parameter 1/(2K−1), yields a strictly negative power. For widely separated sources, telescoping an additive gradient along a path of length O(m) first gives a difference bounded by
\[
C(m/M)f(\lfloor M/8\rfloor).
\]
Multiplication by the near factor G(s)≤C/m cancels m. Log-convex interpolation at the fixed ratio 192 then produces the exponent 1/191. This cancellation is essential: replacing the additive gradient prematurely by a relative gradient would not justify arbitrary source-distance ratios.

The additive gradient used is
\[
|G(x\pm e_i)-G(x)|
 \le C\|x\|_\infty^{-1} f(\lfloor\|x\|_\infty/4\rfloor).
\tag{4.2}
\]
Its proof uses the positive two-site transverse test in the axial reflection-positive spectral representation, followed by MMS comparisons. It does not import the problematic relative-gradient display from the literature without proof.

In particular, for a fixed finite set S,
\[
Q(C_s\cap S\ne\varnothing)
 \le C|S|\,\operatorname{dist}_\infty(S,\{s,t\})^{-1/191}.
\tag{4.3}
\]
This is an upper bound on hitting a fixed window; it is not a lower bound on hitting a random macroscopic native component.

## 5. Exact outside-cluster exchange and its quantifiers

The most reusable construction samples independent currents n_0,n_B with sources ∅ and B={s,t}. Let C be the component of s in their union. Exchange the two colors on every edge outside C and keep the colors inside C. All crossing edges have zero counts.

This transformation is an involution preserving weights and source constraints. The transformed B-sourced current agrees with the original vacuum current outside C. Consequently, for any fixed finite set of edges D,
\[
\|\mu_B|_D-\mu_\varnothing|_D\|_{\rm TV}
 \le Q(C\cap V(D)\ne\varnothing)
 \le\sum_{z\in V(D)}q(z;s,t).
\tag{5.1}
\]
The first inequality is finite-graph exact. It concerns full integer current counts, not only parity. The same coupling controls the complete single-current rooted records at a fixed finite root set S, since on {C∩S=∅} zero crossing edges prevent those rooted components from entering C.

These statements do not require Panis source mixing. They do not compare complete global configurations, whose source parities differ. They also do not automatically control a union formed by adding a third current, which may cross C.

For the infinite-volume application the proof passes the fixed finite-cluster identities through local current limits, then sums over finite clusters. The needed a.s. finiteness is explicitly supplied by the primary Aizenman–Duminil-Copin discussion in §3.2, footnote 3: under P^{A,B}_β, β≤β_c, the sum current has no infinite path of positive entries. This is available in dimension three and is not the four-dimensional triviality theorem. I re-opened that primary passage. This audit does not deduce complete-record convergence from local IIC convergence alone.

Finite bond perturbations also pass through bounded spin reweighting. For fixed finite support and fixed perturbation strengths, the parity toggle representing the perturbation is bounded, and its expectation is strictly positive. Applying (5.1) gives
\[
G^{\rm defect}(s,t)/G(s,t)=1+O_{\rm defect}(m^{-1/191}).
\tag{5.2}
\]
The constant depends on the entire fixed defect, including strengths and support. The statement supplies no uniform estimate for growing defects, random macroscopic holes, or an arbitrary conditioning with a small normalizing probability.

## 6. Global one-edge response: zeroth order only

For a fixed edge e={u,v} incident to the near source, the factorial current insertion changes the source from {u,r} to {v,r}. With the peer normalization L_e=n_{1,e}/(J_e\rho), where \(\rho=G(v-r)/G(u-r)\), the resulting identity is valid first for cylinder functions and then for arbitrary bounded measurable functions by equality of the finite measures and a monotone-class argument. Uniform finite-edge exponential tails justify the relevant limit.

For the nonlocal four-source connection indicator, the occupation covariance has the form
\[
\operatorname{Cov}(L_e,\mathbf1_E)
 =p_{vr;st}-p_{ur;st}+R_e,\qquad
0\le R_e\le q(u;s,t).
\tag{6.1}
\]
Panis qualitative near-source mixing controls the first difference through (3.1), and (4.1) controls the extra bridge event. Thus this covariance tends to zero when all three other sources recede, with the near edge fixed.

The quantifier is important. For each fixed inner scale and error ε, Panis chooses a finite outer observation radius; afterward the remaining sources go to infinity. There is no proven rate for this choice as a function of ε. Therefore (6.1) is not an o(lattice-spacing) estimate and does not justify the signed first-order Ward cancellation.

## 7. What the Panis annulus proof leaves unquantified

The primary source is Panis, arXiv:2406.15243v1, especially §5, equations (5.11)–(5.37). I read the relevant proof steps, rather than treating its qualitative theorem as a rate.

The event F_i in (5.12) allows a crossing by any current component. The backbone decomposition leaves a vacuum-current annulus crossing in a graph with the backbone deleted, see (5.18). The next steps compare that event to FK and use the absence of an infinite cluster as the outer radius tends to infinity, see (5.19)–(5.21). A separate outer FK annulus term and a regular-scale averaging error also remain. No quantitative three-dimensional annulus decay is stated there.

The new exact rooted-record coupling improves one piece:
\[
\mu_{uy}(\mathcal A(n,R))
 \le v_0(n,R)+C n^2(m-n)^{-1/191}
\tag{7.1}
\]
when both sources are outside the relevant scale m; v_0 is the vacuum annulus-crossing probability. The observation event is measurable from complete rooted records of the fixed inner boundary, hence the bound is uniform in the outer observation radius R. The term v_0(n,R) is still qualitative in this argument.

I also checked the warnings preventing incorrect shortcuts. Vacuum current loops can create a fixed-annulus crossing with a positive probability; a crude union bound over vacuum connections does not give a decaying annulus bound at the required growing scales. Switching a marked vacuum connection produces two pair-sourced currents, not the vacuum-plus-one-pair ensemble needed in (4.1). Finally, Panis's full exterior observation includes the far source's parity, so one cannot replace it by a vacuum law using a fixed-window triangle inequality.

## 8. Rounding, port conditioning, and weak conformal derivatives

The rounding note derives, for bounded one-step shifts at \(\|x\|_\infty=n\),
\[
|G(x\pm e_i)/G(x)-1|\le C n^{-1/47}.
\tag{8.1}
\]
A telescoping version gives
\[
|\log G(x+h)-\log G(x)|
 \le C|h|_1 n^{-1/47},\qquad |h|_1\le n/2,
\tag{8.2}
\]
after adjusting fixed constants along the path. In particular shifts o(n^{1/47}) are relatively invisible. The proof obtains this by dividing (4.2) by the MMS lower bound f(3n) and interpolating at a fixed axial ratio. It does not prove invariance under shifts comparable to n, regular variation, or a doubling limit.

The port-buffer note separates the conditional mean of a centered occupation X into a part visible from exterior counts Y and an additional part visible from the port partition Π. The exterior part is controlled by Panis mixing plus uniform exponential tails, at an α log(e/α) cost. The further port term remains. Its finite path example confirms that perfect exterior mixing and parity neutrality do not force the port covariance to vanish. The later annealed theorem bypasses this particular obstruction for the specific four-source event at zeroth order, not for every port-measurable observable.

The first-order conformal note correctly records that summation by parts passes a central lattice difference to a weak derivative under local L1 convergence and local boundedness; an o(a) pointwise convergence rate is unnecessary for that deterministic step. However, it assumes the channel limit and provides no reason for the resulting derivative sum to be zero. The displayed smooth similarity/permutation-invariant counterexample has a nonzero special-conformal derivative, confirming that these invariances alone do not supply the missing Ward identity.

## 9. Primary inputs and adoption boundary

Primary sources reopened for this audit:

1. Aizenman–Duminil-Copin, arXiv:1912.07973v4, https://arxiv.org/html/1912.07973v4 — finite switching in §3, critical sum-current finiteness in §3.2 footnote 3, MMS/infrared framework, Corollary 5.8 and its lower-bound proof, and the positive two-site test used for additive gradients.
2. Panis, arXiv:2406.15243v1, https://arxiv.org/html/2406.15243v1 — qualitative source-mixing scope and the detailed annulus proof in §5. The accepted v2 renumbers the mixing theorem; the prior unit source ledger already records the unchanged hypotheses, but equation references here deliberately point to v1.
3. The complete fixed-commit peer proofs inventoried in §2.

The existing native two-point, current, GKS/MMS, and reflection-positivity inputs remain visible dependencies. I checked their precise relevant statements and the new argument, but did not reconstruct every foundational theorem from first principles in this review.

Adoptable new information is local and one-sided: (3.1), (4.1), the exact coupling (5.1), fixed-defect consequence (5.2), and their stated local response/rounding consequences. None supplies the missing uniform positive collision anchor or a Cauchy estimate for normalized macroscopic sources. They are useful ingredients for a subsequent estimate only if that subsequent proof tracks a growing observation set, its probability cost, and the remaining vacuum annulus or port term explicitly.

