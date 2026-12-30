# Independent review: regular guards and larger source windows

Reviewed 2026-10-07 by the peer-survey investigator, unit Ising 3.3.3. The author is the root investigator. The reviewer first reconstructed the proposed guard argument separately, then checked the complete frozen final manuscript, including its additional source-count-uniform relative and marked-record bounds. This record accepts only the object identified below.

## 1. Frozen object, verdict and precise improvement

| Field | Reviewed value |
| --- | --- |
| File | [regular-guard-source-windows.md](regular-guard-source-windows.md) |
| Bytes | 14,054 |
| Lines | 318 |
| SHA256 | cbf86ddf39ea82fb712b82425e3a077eed353f30e9d568caac8e47e9a0a69ba9 |
| Git blob | 0a78185182e39d8e0bbeea1e4ed5b1bf2ae7a799 |
| Fixed-odd predecessor | [4a7eb47e3617168dc00c4e2498d2d0b64eee5a16](https://github.com/TheorySwampland/ising-model/commit/4a7eb47e3617168dc00c4e2498d2d0b64eee5a16), author blob 2268ef099a200e597928b4e40fbc6f11e1f01a4e |
| Source-cardinality supplement used | logarithmic-source-cardinality.md, blob b964a223878dfb7cbfdf886f0ae898a0207956e2 |

**Verdict: accepted. No revision of the frozen author file is required.** The selected terminal regular radius provides the claimed bound for every short source pair, and its use in the quadratic theorem retains both source denominators. The proof establishes:

| Quantity | Verified scope |
| --- | --- |
| Single-current exterior root response | \(C_\nu/\log S\), uniformly for \(h\le S^\nu\), every \(\nu<1/5\), every sufficiently large real \(S\), and every common endpoint outside \(\Lambda_S\) |
| Odd spin-source ratio and relative mean root-port multiplicity | \(C_a[k/\log N+k^3N^{-c_a}]\), for root radius \(N^a\), \(a<1/30\), with thresholds independent of finite odd \(k\) |
| Joint exterior total counts and marked port partition | \(\min\{1,C_a[k/\log N+k^2N^{-c_a}]\}\) in that same root range |
| Complete local current law against any selected far pair or the current IIC | \(\min\{1,C_\delta[\sqrt{k/\log N}+k^2N^{-c_\delta}]\}\), for \(n\le N^\delta\), every \(\delta<1/90\) |

These are actual critical free-state estimates. The far ports may have arbitrary mutual separations, directions and finite diameter. The source count may vary after each finite-source law is constructed; \(k_N=o(\log N)\) gives the stated uniform convergence. Every displayed exponent endpoint remains excluded. The result supplies neither a power rate nor a non-Gaussian or conformal conclusion.

## 2. Sources and independent checking scope

The reviewer had already independently reconstructed the complete [quadratic-annular-source-comparison.md](quadratic-annular-source-comparison.md), the reflected single-current specialization in [growing-odd-source-factorization.md](growing-odd-source-factorization.md), the exact arbitrary-odd inverse mixture and its component-record passage, the corrected finite odd-source two-hit inequality, and [regular-annuli-susceptibility-upgrade.md](regular-annuli-susceptibility-upgrade.md). For this final review I reopened the quadratic theorem's original geometry and admissible marker definition, its \(g_*^{-1}\) coefficient, and the regular-annulus theorem's full two-radius and prescribed-separation quantifiers.

I also read all of [logarithmic-source-cardinality.md](logarithmic-source-cardinality.md) and independently reconstructed LC10–LC28 and its source-independent scale budget. In particular, no unnamed \(C_k\) from the older fixed-cardinality theorem is treated as a uniform constant. The supplement's actual local kernel and component-record limits were checked with its finite-source convention. Its separately written independent review is additional documentation, not a replacement for these calculations.

The immutable older inputs are the blobs listed in the author manuscript: regular abundance c952f5895a4d4627b8a140022169b56ca6ddb574 and quadratic comparison 69250e88477e475c0659aa22615b92fb5910a8e0. The root escape input ultimately comes from the peer finite-source folded identity and is specialized and fully normalized in the already reviewed GO9–GO10. The actual susceptibility lower bound belongs to the original unit and is retained with its proof and source scope in the abundance note. Peer and own-unit files have equal evidentiary status; what is used is their proved inequality with the displayed hypotheses.

The critical sliding, MMS and finite reflection inputs have their primary sources in [ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), and the folded identity in [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2). Their actual three-dimensional critical/free-state applicability was checked in the preceding independent reviews. This new argument does not import an exponent-existence conclusion, a high-dimensional triviality theorem, or an unpublished forum assertion.

## 3. GS6–GS7: the minimum is over all short pairs

Let \(R\) be one of the common P1–P4 regular dyadic radii. Its susceptibility growth property gives

\[
c\chi_R\le\chi_{2R}-\chi_R.
\]

Every site in that shell and \(Re_1\) lie in the full regularity interval \(\operatorname{Ann}(R/2,8R)\). P1 therefore bounds the shell sum by \(CR^3q(R)\). Combining this with the actual all-scale lower bound \(\chi_R\ge cR^{4/3}\) proves GS6:

\[
q(R)\ge c\chi_R/R^3\ge cR^{-5/3}.
\tag{RGW1}
\]

This use of the susceptibility lower bound is at the chosen regular radius. It does not assume the same point bound at every radius.

Set \(H=R/8\). For sufficiently large dyadic \(R\), \(H\) is an integer. For **any** distinct \(x,y\in\Lambda_H\), not just regular or axial short pairs,

\[
\|x-y\|_1\le6H=3R/4\le R.
\]

MMS and axial monotonicity give

\[
G(x-y)\ge q(\|x-y\|_1)\ge q(R)
\ge cH^{-5/3}.
\tag{RGW2}
\]

Hence the actual minimum \(g_*(H)\) satisfies the required bound. The conversion from \(R\) to \(H\) changes only a fixed factor. There is no deleted-graph source denominator here, and the root pair need not belong to an annular marker set.

The reflected bound GS4 is a statement about the source component of a **single current**. Division by its source correlation gives \(\rho_H(S)\le C/[Sg_*(H)]\). The quadratic theorem then still has its separate \(g_*(H)^{-1}\). Thus

\[
\frac{\rho_H(S)}{g_*(H)}
\le\frac{C}{Sg_*(H)^2}
\le C H^{10/3}/S.
\tag{RGW3}
\]

Both denominators are present. GS7 neither uses the larger two-current event with the wrong coefficient nor drops the quadratic normalizer. This is precisely the new improvement over the predecessor's all-radius \(H^4/S\) bound.

## 4. GS9–GS12: the guard supplies geometry without losing annuli

Choose fixed \(\nu<d\), \(\gamma_e>3/2\) and \(\gamma_e d<e<3/10\). This is possible exactly on the claimed sufficient range \(\nu<1/5\). The fixed separation multiplier \(Q\) in the final manuscript is at least 32 and at least every geometric/P4 multiplier required by the existing quadratic theorem. Increasing it to a dyadic integer is harmless. Its loss in the abundance constant is fixed before the scales or sources vary.

For \(m=\lceil S^d\rceil\), \(U=\lfloor S^e\rfloor\), the strict exponent gap gives \(U\ge m^{\gamma_e}\) for all sufficiently large \(S\). Select \(J\ge c\log(U/m)\) separated regular radii in \([m,U/2]\). Let \(R_*=R_J\), \(H=R_*/8\), and use only the first \(L=J-1\) radii for markers. Once \(J\ge2\), the last spacing gives

\[
H\ge Qm/8\ge4m,
\qquad H\le U/16,
\qquad R_{J-1}\le R_*/Q\le H/4.
\tag{RGW4}
\]

Every remaining marker lies at distance at most \(2R_{J-1}\le H/2\). The retained radii therefore satisfy the quadratic theorem's original \([m,H/2]\) requirement, with additional room. Near roots are inside \(\Lambda_h\), and \(m\ge6h\) holds uniformly for \(h\le S^\nu\). Also \(S\ge6H\) and \(S\ge4H+4\) hold eventually because \(e<1\).

The guard need not be comparable with \(U\). Its upper bound is sufficient for (RGW3); the spacing provides the needed lower bound. The remaining annulus count is read directly from \(L=J-1\), so no second abundance theorem on the shorter interval ending at \(H\) is assumed. Deleting one radius leaves \(L\ge c'\log S\), since \(\log(U/m)=(e-d)\log S+O(1)\).

The endpoint-dependent admissible marker sets from the quadratic manuscript's equation (3) are explicitly preserved in the final text. The guard only bounds their ambient annuli. In particular their original positive-proportion and common-root properties continue to hold for every exterior endpoint, with the same regularity constants. This step does not replace them by the full annuli later used for the odd-source local theorem.

Substitution of (RGW3)–(RGW4) into the unchanged quadratic inequality gives

\[
\mathfrak m_h(S)\le C\left[
S^{\nu-d}+1/\log S+S^{(10/3)e-1}\right].
\tag{RGW5}
\]

The two powers have negative exponents. This proves GS8 at **every** sufficiently large exterior scale, despite making an auxiliary regular-scale choice for each one. No external sequence is restricted to the regular radii. Endpoint uniformity is inherited from the quadratic theorem, not inferred from pointwise convergence in the endpoint.

## 5. Real radii and finite-volume order

The stated real-radius version is valid. If \(S\) is nonintegral, \(\Lambda_S=\Lambda_{\lfloor S\rfloor}\); the exterior count record and first-exit event are unchanged. Since \(H\) is integral and \(S\ge4H+4\), its integer part also satisfies that reflection threshold. The bound \(1/\lfloor S\rfloor\le2/S\) on the large-scale tail absorbs the only numerical change. The same rounding observation applies to real outer radii \(N\) and their finite lattice cubes. Strict exponent gaps handle all rounding in \(m,U,h,s,r,M\).

The proof combines infinite-volume inequalities that have already been established at each fixed finite choice of roots and radii. There is no need to make the guard regular in every finite free box. More explicitly, one can fix the selected guard and marker sets, use each containing box's own correlations and normalizers in the quadratic proof, and then pass to the actual law. The finite minima \(g_*^\Gamma(H)\) converge to the positive actual minimum because there are finitely many short root pairs. Each rooted escape event is a finite-edge first-exit cylinder, so the finite maximum of its probabilities also converges. The remaining finite two-hit bounds are passed through their pure-spin expressions, as in the original proof.

The reflected first-face bounds use their own symmetric free exhaustions. They reach the same critical free law; the proof does not require one finite graph to satisfy all mirror symmetries and all regularity statements at once. Only after these legitimate passages is (RGW2) substituted into the actual quadratic inequality.

The full exterior conclusion remains justified by the original retained-color argument and its extension from exterior cylinders, not by an assertion that local convergence implies full exterior TV convergence. All source positions are fixed during their respective exhaustions. The final bound has constants independent of those positions, which is sufficient for the displayed supremum; no uniform-in-endpoint volume convergence rate is required.

## 6. GS13: relative multiplicities and both root directions

The source-count-uniform relative estimate uses an exact identity stronger than an absolute mean-multiplicity comparison. With the notation in the frozen files,

\[
\lambda_x(h_W)=(1-e_x)/\Omega_x,
\qquad h_W\in[1/k,1],
\qquad e_x\le\beta_x.
\tag{RGW6}
\]

Let \(R=\Omega_v/\Omega_u\). Subtraction gives

\[
R-1=\Omega_v[\lambda_u(h_W)-\lambda_v(h_W)]
       +R e_u-e_v.
\tag{RGW7}
\]

Since the oscillation of \(h_W\) is at most \(1-1/k\), \(\Omega_v\le k\), \(R\le k\), and \(e_v\ge0\), this proves

\[
(R-1)_+\le(k-1)D_{uv}+ke_u.
\tag{RGW8}
\]

Here \(D_{uv}\) is the forward mixture bound defined in GS16. Swapping the roots uses \(D_{vu}\), whose averaging weights are \(\alpha_v\). This causes no hidden source factor. If \(t_p\) is the pair-current exterior TV for port \(p\), then \(0\le t_p\le1\), and

\[
D_{vu}\le D_{uv}+\operatorname{TV}(\alpha_u,\alpha_v)
          \le2D_{uv}.
\tag{RGW9}
\]

Alternatively both are bounded directly by the uniform pair modulus plus the same weight discrepancy. This makes the constant implicit in the manuscript's simultaneous root-direction estimate explicit.

For a positive \(R\), bounds \((R-1)_+\le B\) and \((R^{-1}-1)_+\le B\) imply \(|R-1|\le B\): when \(R<1\), \(1-R\le R^{-1}-1\). No assumption \(B<1\) is necessary. Equations (RGW8)–(RGW9) therefore bound the relative multiplicity with a constant times \(kD_{uv}+k(e_u+e_v)\).

For spin-source ratios, the pair-ratio estimate gives \(S_v/S_u\in[1-\eta,1+\eta]\), \(\eta\le CN^{a-\kappa}<1/4\), independent of \(k\). The exact relation \(f_x=S_x/\Omega_x\) and LC12 give the corresponding one-sided bound on \(f_u/f_v\), divided only by \(1-\eta\). Applying it in both directions and using (RGW9) again gives the same two-sided order, with an additional \(Ck\eta\) term. Every full source normalizer remains present.

Under GS15, \(h\le s^\nu\) and GS8 imply

\[
D_{uv},D_{vu}\le C[(\log N)^{-1}+N^{a-\kappa}],
\qquad e_x,\beta_x\le Ck^2N^{2b-\kappa}.
\tag{RGW10}
\]

The second estimate excludes the root component and sums only remote port-port pairs. Its source coefficients are bounded by GKS before the bridge estimate is used, so the constant is independent of the geometry and \(k\). Choosing \(c_a\le\min(\kappa-a,\kappa-2b)>0\) proves GS13 exactly. The factor \(k^3\) in its polynomial remainder is the product of the relative-tilt factor \(k\) and the port-pair cost \(k^2\). A first bound on \(|\Omega_v-\Omega_u|\) would have obscured the sharper logarithmic source dependence and is not used.

The parameter capacity is correct: \(a<\nu b<\nu\kappa/2\), with \(\nu<1/5\), \(\kappa<1/3\), allows every fixed \(a<1/30\). All choices and thresholds precede \(k\). The large right side when \(k\) is large is a valid bound and does not force another threshold.

## 7. GS14: the marked exterior costs only \(k^2\) in the remainder

The common inverse tilt changes exterior TV by at most its condition number \(k\). Restoring the two missing masses costs \(e_u+e_v\). On the complement of the nonroot source-hit event, wiring the buffer gives exactly the original marked port partition, with the actual root replaced by the common label \(\star\). Replacing that partition by its exterior function costs at most \(\beta_x\) under each law. Consequently the existing GO22 bound is

\[
\operatorname{TV}_{\rm marked}
\le2(\beta_u+\beta_v)+kD_{uv}.
\tag{RGW11}
\]

Unlike the relative-\(\Omega\) comparison, this expression has no factor \(k\) multiplying \(\beta_x\). Substituting (RGW10), and using \(k\le k^2\), gives precisely GS14 with polynomial remainder \(k^2N^{-c_a}\). The cap by one is legitimate for TV and needs no smallness assumption. The full exterior total counts and its partition are observed jointly; this is not merely a comparison of support events or pairwise connections.

For fixed \(k\), multiplying the relative \(\Omega\) error by \(\Omega_u\le k\) recovers absolute mean-multiplicity stability in the larger window. For growing \(k\), the manuscript correctly keeps the new statement relative. If \(k_N=o(\log N)\), its cubic polynomial remainder and the marked quadratic remainder both vanish, so the additional convergence assertions are sound.

## 8. GS17–GS20: the local source-count budget is preserved

The supplement's finite annular argument depends on the pair exterior theorem only through the value of \(\mathfrak m_M(s)\). Its other constants can be bounded independently of \(k\):

1. The coarse spin ratio remains between \(c/k\) and \(Ck\), obtained from pair transport and \(1\le\Omega_x\le k\). It requires only the source-independent small pair-ratio error.
2. The corrected two-hit main term on ordered annuli averages to \(d_j+O(kR_j/R_\ell)\) plus \(Ck g_\ell/g_j\). The same-annulus symmetric sum costs \(Ck\), not \(Ck^2\).
3. The nonroot correction is bounded by \(Ck\binom{k}{2}N^{-\kappa}/g_j\), where the smaller annulus supplies the reciprocal. All-ratio susceptibility sliding gives \(g_j^{-1}\le CM^2R_j/\chi_M\); geometric separation then sums the weighted reciprocals to \(CM^3/\chi_M\).
4. The actual local branch-hit cost is \(C[k n^2/r+\binom{k}{2}n^2N^{-\kappa}]\), with the original residual source law retained.

Thus LC26 and LC28 keep their exact source factors after replacing only LC6 by GS8. In particular the annular source deficit is bounded by

\[
B_k\le C[k/\log N+kN^{a-\kappa}+k^3N^{2b-\kappa}],
\tag{RGW12}
\]

and the corrected second moment's square root contributes at most

\[
Ck^{3/2}N^{(5a/3-\kappa)/2}/\log N,
\tag{RGW13}
\]

using the actual \(\chi_M\ge cM^{4/3}\). The annular reciprocal is averaged and bounded before taking a positive part. The source normalizers and nonroot correction have not been removed.

The local annuli are complete annuli selected for the odd-source comparison. They are independent of the separate protected admissible annuli used inside the pair exterior theorem. The final manuscript distinguishes the two selections and allows their fixed abundance exponents \(\gamma_\ell\) and \(\gamma_e\) to differ. There is no need to intersect their selected radii: the pair exterior result is already uniform in every near-root radius \(M\le s^\nu\).

The odd and singleton branch mixtures use the same complete local marker set and the identical component laws \(\mu_{uz}\). Comparing their normalized weights through one common mixture produces LC28. It introduces no pair-to-IIC error at the marker radius \(r\). The final pair-IIC comparison is at the original remote-port radius \(N\), with the selected \(p_0\in P\).

The scale constraints GS18 are feasible for every \(\delta<1/90\). Their limiting lower requirement is \(2\gamma_\ell\delta\to3\delta\), while their limiting upper capacity is \(\nu\kappa/2\to1/30\). After fixing strict gaps, \(r=N^\alpha,M=N^a,s=N^b\) gives \(L\ge c_\delta\log N\), all geometry and \(M\le s^\nu\), uniformly in \(k\) and source locations.

The enlarged range changes the useful elementary bound to \(a<\kappa/10\). It still makes every exponent in GS20 positive. In particular

\[
5a/6-\kappa/2<-5\kappa/12<0.
\]

Choosing \(c_\delta\) below half the minimum of the five positive exponent gaps, applying square-root subadditivity, and using \(k^{1/2},k,k^{3/2}\le k^2\), gives GS17. The pair-IIC term is absorbed because \(\delta<1/90<1/9\) and \(k\ge1\). The explicit rational parameters GS21 satisfy every displayed inequality, including the independent auxiliary pair-guard budget, and exhibit a window exponent strictly beyond the old \(1/108\) range.

## 9. Source-independent thresholds and complete counts

The supplement's inverse-tilt bound permits \(B_k\) to be large, using TV at most one for the corresponding normalized weight comparison. The coarse annular estimates are also valid for every finite \(k\). Thus the scale choices and thresholds need only the fixed geometry and the small two-point transport error; they do not secretly depend on a source-count smallness condition.

For each chosen finite source set and fixed scales, use the exact finite-volume source partitions and marker normalizers during exhaustion. The component-record identities pass by first retaining finitely many finite closed records and then using almost-sure finiteness of fixed-source total components. They are applied to the resulting actual infinite exterior law. The local count passage uses the common source-independent product kernel conditional on each edge-parity vector. Parity has finitely many configurations on a fixed window, and the supports of different parity kernels are disjoint. Therefore local parity convergence implies complete integer-count TV convergence, with no count cutoff. Finite marker mixtures also converge.

These passages need no convergence rate in volume uniform in \(k\). Once each finite-source limiting inequality has been proved with the explicit common constants, it holds simultaneously for all such finite source sets. Taking their supremum or letting \(k\) vary with \(N\) is then valid. No infinite-source current, conditioned boundary sector or source-weighted deleted-domain theorem is asserted.

## 10. What this review accepts and leaves unchanged

The new mathematical step is the terminal regular radius and its use to improve the two short-source normalizers. The finite switches, regular-scale theorem, source-exact inverse tilt, explicit annular source-count budget and common local mixture retain their existing provenance. The uniform relative-\(\Omega\) and marked-record consequences GS13–GS14 are also valid as written; the reversed-weight factor in (RGW9) is an expansion of their proof, not a needed alteration.

The proof leaves the logarithmic error type intact. It does not furnish a scale-integrable signed response, a positive critical four-point lower defect, fixed pure-power amplitude convergence, uniqueness of a full field limit, or special conformal covariance. The distinct local single-current and exterior total/marked observations are not combined into a new independence statement.

This is a mathematical and source-scope review. Hashes, byte counts and line counts identify the exact reviewed texts; no numerical current experiment or automated theorem checker was used. The author file and both frozen predecessor files were left unchanged. No peer unit was modified.
