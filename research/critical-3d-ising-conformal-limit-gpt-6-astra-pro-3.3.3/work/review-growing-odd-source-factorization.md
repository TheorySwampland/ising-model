# Independent review: quantitative odd-source transport and growing-window IIC

Reviewed 2026-10-07 by the independent peer-survey investigator, unit Ising 3.3.3. The author is the current-mixing investigator. This review reconstructs the finite identities, estimates and order of limits in the frozen author file. Acceptance by another investigator is not an input to this review.

## 1. Frozen object, verdict and scope

| Field | Reviewed value |
| --- | --- |
| File | [growing-odd-source-factorization.md](growing-odd-source-factorization.md) |
| Starting remote main | [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c) |
| Bytes | 29,646 |
| Lines | 607 |
| SHA256 | 351d8203e20c1d994167ffa371bb26b4c07ebaa91f49b7584ec927d4a4bea3cb |
| Git blob | 2268ef099a200e597928b4e40fbc6f11e1f01a4e |

**Verdict: accepted for the stated fixed-cardinality actual critical conclusions. No revision of this frozen author object is required.**

For each fixed odd positive integer \(k\), the proof establishes the complete local single-current comparison GO4 and the current IIC limit GO3, uniformly for \(n\le N^\delta\), \(\delta<1/108\), with error \(C_{k,\delta}(\log N)^{-1/2}\). All distinct remote ports may be chosen anywhere outside \(\Lambda_N\); neither their mutual separation nor a bound on their diameter is needed. It also establishes GO5: odd spin-source ratios, mean root-port multiplicity and the joint exterior-total/marked-port-partition law have error \(C_{k,a}/\log N\) for root windows of radius \(N^a\), \(a<1/36\), and a suitable larger power buffer.

These conclusions use the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). No pure-power assumption, near-critical estimate or extra-source Gaussian approximation enters. The local law retains every nonnegative integer edge count. The exterior in GO5 includes crossing edges and the complete marked connectivity partition. The proof does not combine the local and exterior records into a new independence statement.

The reviewer checked all fixed-\(k\) mathematical assertions in this author object. This acceptance does not cover a subsequent cardinality-dependent extension or a modified file with a different hash. The exponent endpoints are not included. The original fixed-amplitude non-Gaussian conformal-limit problem remains open.

## 2. Dependency audit and actual critical applicability

The argument has an acyclic dependency chain:

1. The critical two-point lower and upper bounds, spectral relative regularity and bridge estimate.
2. Finite folded-current switching at an actual source, giving a rooted single-current escape estimate.
3. Abundance of full regular annuli, followed by the existing quadratic pair-current exterior comparison.
4. The finite arbitrary-odd multiplicity mixture, its inverse tilt and the nonroot source-hit bound.
5. The corrected odd-source annular second moment and the common local mixture.
6. The existing pair-current IIC theorem at the original remote scale.

In particular the desired odd-source ratio is not assumed in the pair exterior estimate. The earlier fixed-root-window odd-source convergence theorem is not being promoted to growing windows by an unspecified uniformity argument.

I independently read the complete proofs in [quadratic-annular-source-comparison.md](quadratic-annular-source-comparison.md), [odd-source-total-current-mixing.md](odd-source-total-current-mixing.md), [regular-annuli-susceptibility-upgrade.md](regular-annuli-susceptibility-upgrade.md), and the corrected finite two-hit and critical limiting portions of [odd-source-annular-deficit.md](odd-source-annular-deficit.md). I also reconstructed the relative-gradient and bridge proofs in [adaptive-spectral-regularity.md](adaptive-spectral-regularity.md), the root-excluding switch and boundary estimate in [source-multiplicity-response.md](source-multiplicity-response.md), and the finite local switch and complete-count/IIC limiting argument in [growing-window-pair-source-iic.md](growing-window-pair-source-iic.md). For GO30 I checked the annealed formula, its exterior measurability, factor two and bound (21) in [three-port-annealed-annular-response.md](three-port-annealed-annular-response.md).

The full reflected finite-source proof in peer [finite-source-reflection.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/finite-source-reflection.md), especially FS2–FS5, was read independently. The peer files are evidence through their displayed proofs and identified source objects, with the same status as own-unit proofs. No unpublished forum claim is used.

The primary source checks included [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §3.2 and footnote 3 for the infinite-current passage, the MMS/spectral discussion and Theorem 5.6; [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorem 3.1 for the current IIC and the regular-scale definitions; and [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Lemma 2.3 for the folded mechanism. The applicable statement of Panis's IIC theorem has dimension \(d\ge3\), fixed finite source cardinality and arbitrary ways of sending the remote endpoints to infinity. Its existence result does not provide the new quantitative rate. The primary critical two-current finiteness assertion is used only after every finite source position is fixed. No whole critical transverse Fourier summability assertion is substituted for the finite tests used in the own-unit spectral proof.

## 3. Rooted reflection: one current, coefficient one, two denominators

This is the first delicate new substitution. Fix distinct \(a,b\in\Lambda_H\) and one vertex plane \(x_i=\varepsilon S\), with \(S\ge4H+4\). Both sources are strictly on the same side. On a symmetric finite free graph, fold the two half-current configurations, retaining plane edges. At fixed folded counts, label strands. Every left/right strand allocation has the same weight before its multiplicity is summed. Toggle the allocation of a deterministic folded path from \(a\) to the plane. Its boundary changes precisely the source \(a\) to \(\theta a\); the source \(b\) remains fixed. The same folded configuration and deterministic path remain available on the target side, so this is an involution.

In the target source sector \(\{b,\theta a\}\), an ordinary source path connects opposite sides of the plane. Hence the folded-hit event is automatic there. The original-sector folded-hit mass is exactly \(Z_{b,\theta a}\), with coefficient one. An original path from \(a\) to its first plane hit is a folded hit, which gives the required inequality for that original event. This is a statement about a single sourced current, not an application of the older two-current screen bound.

To pass to the prescribed infinite-volume law, fix the cube and source positions. For each of the six faces, use its own symmetric free exhaustion and the event of hitting that face before the first exit of the fixed cube. This event depends on a finite set of edge counts. Each exhaustion converges to the same free infinite current law. Summing the six resulting bounds is legitimate. The source-reflection distance is at least \(2S-2H\), so the critical infrared upper bound gives

\[
G_{ab}\,\mu_{ab}(C_a\not\subset\Lambda_S)
\le \sum_{i,\varepsilon}G_{b,\theta_{i,\varepsilon}a}
\le C/S.
\tag{RG1}
\]

With \(g_*(H)=\min_{a\ne b\in\Lambda_H}G_{ab}\ge cH^{-2}\), this proves

\[
\rho_H(S)\le C/(Sg_*(H))\le CH^2/S.
\tag{RG2}
\]

The existing quadratic exterior theorem contains **another** factor \(g_*(H)^{-1}\). It is not absorbed into (RG2). Therefore its actual tail is

\[
\rho_H(S)/g_*(H)\le CH^4/S,
\tag{RG3}
\]

as in GO10. The older peer \(H^5/S\) cost came from bounding a larger annular-crossing event. The replacement by the rooted event is valid because this is precisely the sufficient event retained by the quadratic theorem: the designated short sourced component stays inside the observation buffer. Other components meeting the exterior are allocated without changing the observed exterior colors. No requirement that every component avoid the exterior is introduced.

## 4. Quadratic exterior comparison and the \(1/6\) root range

The finite quadratic proof retains its original observation, source normalizers and ordered double switch. The first retained-current gain is nonnegative and bounded by its pure-spin gain. The second insertion is performed with the same finite normalizers. In particular, the short-source denominator that produces \(g_*^{-1}\) is visible before the escape bound is inserted. The quadratic weight \(2U-U^2\) replaces the square-root concentration loss by \(\operatorname{Var}U\); its finite remainder is bounded using the rooted escape event above. The far-leg normalization cancels in the comparison of the normalized annular weights. These facts give exactly

\[
\mathfrak m_h(S)\le C\left[h/m+L^{-1}+H^4/S\right]
\tag{RG4}
\]

under the hierarchy of GO12. This inequality concerns the full single-current exterior, not just total positive support or finite exterior cylinders.

The regular-annulus upgrade supplies \(L\ge c_\gamma\log(H/m)\) for every fixed \(\gamma>3/2\) when \(H\ge m^\gamma\). Its proof uses the actual lower susceptibility exponent \(4/3\), upper exponent \(2\), and a sliding susceptibility bound to select a positive fraction of dyadic growth blocks. Within those blocks the argument reconstructs the entire P1–P4 regularity interval needed by the quadratic proof. Thus this is an all-sufficiently-large-scale result; no subsequence lower bound from bubble divergence is used.

For \(\nu<1/6\), fixed \(\nu<d\) and \(\gamma d<e<1/4\) exist with \(\gamma>3/2\). Choosing \(m\asymp S^d\), \(H\asymp S^e\) makes the first and last terms in (RG4) decay polynomially, uniformly for \(h\le S^\nu\), and makes \(L\) proportional to \(\log S\). All geometric conditions eventually hold because every exponent inequality is strict. This independently verifies GO15, including its uniformity in the far endpoint and growing near-root radius. A claim at \(\nu=1/6\) would not follow from this budget.

## 5. The arbitrary-odd inverse mixture is exactly normalized

For fixed sources and a finite buffer, define \(f_x,S_x,\alpha_{x,p},\lambda_x,\nu_x,K_x\) exactly as in GO16–GO17. Finite switching gives both

\[
S_x=f_x\Omega_x,
\qquad d\lambda_x/d\nu_x=K_x/\Omega_x.
\tag{RG5}
\]

The mixture weights sum to one. Each component adds the same independent current with sources \(P\setminus\{p\}\) when comparing roots \(u,v\); this is a common Markov kernel even if two far ports are adjacent or arbitrarily far apart. There is no replacement of that current by vacuum.

For the common exterior function \(\widehat K_W\), first-entry paths use all crossing edges. Under \(\nu_x\), its value is exactly \(K_x+M_W^{x,P}\). Consequently the inverse tilt \(h_W=1/\widehat K_W\) gives the positive submeasure in GO19, whose missing mass is

\[
e_x=E_{\nu_x}(M_W^{x,P}/\widehat K_W)\le\beta_x(W).
\tag{RG6}
\]

The tilted normalized measure is within TV \(e_x\) of \(\nu_x^{\rm ext}\). For a common positive function bounded between \(m\) and \(M\), normalized tilting increases TV by at most \(M/m\). One direct proof writes the difference on an event \(A\) as \((P-Q)[h(\mathbf1_A-Q_h(A))]/P(h)\); the oscillation of its numerator integrand is at most \(M\). Here the condition number is at most the fixed \(k\). This proves the first bound in GO20.

Also

\[
\Omega_x^{-1}=\lambda_x^{\rm ext}(h_W)+e_x/\Omega_x.
\]

The oscillation of \(h_W\) on the relevant supports is at most \(1-1/k\). Subtracting this identity at the two roots and multiplying by \(\Omega_u\Omega_v\le k^2\) gives exactly the coefficient \(k(k-1)\) and the two \(k e_x\) costs in the second bound of GO20. Using \(f_x=S_x/\Omega_x\) and \(\Omega_v\ge1\) then proves GO21. No full odd source normalizer is discarded.

The marked partition comparison in GO22 is also correct. When no nonroot source-bearing component hits \(W\), wiring \(W\) merges only portions belonging to the root component among the marked components. Components carrying other ports remain outside \(W\). Hence the full marked partition equals the common exterior-wired partition off an event of probability at most \(\beta_x(W)\). Adding these two replacement costs to the exterior TV bound gives the displayed coefficient.

The actual nonroot hit estimate uses only port-port pairs. After the first switch excludes the root, a residual source component meeting the buffer must contain another remote port. The source coefficient is bounded by one using GKS before the bridge estimate is inserted. An extra vacuum is used only to upper-bound that residual single-current connection. This establishes

\[
\beta_x(\Lambda_s)\le C_\kappa {k\choose2}s^2(N-s)^{-\kappa},
\tag{RG7}
\]

uniformly for the root anywhere in the buffer. The \(s^2\) is a first-entry boundary cost, not a volume cost. No terms involving a root-port separation are incorrectly estimated as remote.

Equations (RG5)–(RG7) and the path-length estimate \(\eta\le C_\kappa hN^{-\kappa}\) therefore yield GO23 with constants independent of \(h\). The only cardinality dependence used here is finite algebra and (RG7); this review retains the author's fixed-\(k\) formulation. Choosing \(a<\nu b\), \(b<\kappa/2\), \(\nu<1/6\), \(\kappa<1/3\) verifies GO5 for \(a<1/36\).

## 6. Closing the deficit and keeping one common annular mixture

Apply GO23 with the near-root radius \(h=M\). Every annular marker \(z\) and \(u\) lies in that same radius. Thus \(f_z/f_u\in[1-\varepsilon_N,1+\varepsilon_N]\) uniformly in all markers. Averaging against \(G_{uz}/V_j\) gives the bound on \(A_j^P/V_j\) before taking its reciprocal. Since \(\varepsilon_N\le1/2\), the positive-part deficit satisfies

\[
\mathcal D_P\le2\varepsilon_N.
\tag{RG8}
\]

The weights \(2(L-j)/L^2\) have total at most one. The positive part is retained before summation, and the source denominator remains the full critical \(f_u\). This closes the actual deficit in the predecessor, without using a signed cancellation or a pointwise deleted-domain mixing assertion.

For three ports the optional GO30 follows from the exact annealed formula of the predecessor. A nonroot marked component contains two ports and is counted twice; \(1\le\Omega_u\le3\). The first-entry avoidance indicator is an exterior function, and comparison of the one changing pair current costs \(\mathfrak m_{2R_j}(s)\). These facts give \(2\Omega_u\le6\), with the far-leg error \(CR_jN^{-\kappa}\). There is no uncharged bad-record event in that good-record term.

The essential final comparison uses the identical finite marker set on both sides. Let

\[
\Lambda_*={1\over L}\sum_j\sum_{z\in\mathcal A_j}
{G_{uz}\over V_j}\,\mu_{uz}|_{E(\Lambda_n)}.
\tag{RG9}
\]

The switched odd-source mixture differs from (RG9) only through the normalized weight tilt \(f_z/f_u\), so its TV distance is at most \(2\varepsilon_N\). The switched mixture for the chosen pair \(up_0\) differs from the same measure through \(G_{zp_0}/G_{up_0}\), with cost \(2\eta_N\), \(\eta_N\le CMN^{-\kappa}\). The common factor in each annular normalizer cancels exactly. Each component law remains the same \(\mu_{uz}\).

I checked the predecessor's corrected two-hit inequality and its application here. Its correction concerns a nonroot remote-source component under the marked residual law; an uncorrected pair inequality would fail already on its explicit finite three-arm example. After choosing the better orientation for different annuli, the correction is charged to the smaller regular radius. The bound \(g_j\ge cR_j^{-5/3}\) is used only at regular radii, where it follows from regularity and the actual susceptibility lower bound. The resulting second-moment correction is \(CM^{5/3}N^{-\kappa}/L^2\). Its square root is exactly the \(M^{5/6}N^{-\kappa/2}/L\) in GO35–GO36. The residual branch's source-hit cost is \(C_k(n^2/r+n^2N^{-\kappa})\), with the branch still carrying its true source set. No finite branch distribution is changed.

Apply that same finite annular theorem to both \(P\) and the singleton \(\{p_0\}\). Its singleton instance is valid: the extra nonroot correction vanishes or is harmlessly overestimated, and the remaining far-leg and local hit terms have the displayed bounds. Triangle inequalities through (RG9) then give GO36. In particular no term \(\eta_1(n,r/2)\) occurs. The proof never sends each marker current \(\mu_{uz}\) to the IIC at the much smaller radius \(r\). The sole final pair-to-IIC comparison is made for \(p_0\notin\Lambda_N\) at the original radius \(N\). This verifies the claimed removal of the second radius loss.

## 7. Limit order and the complete records

There are two different infinite-volume passages, and both are legitimate in the stated order.

For the odd mixture and marked partition, first fix every source and the buffer. Finite-source two-current components are almost surely finite in the prescribed critical free law, as used in ADC §3.2. Truncate to finitely many finite component records, including their zero crossing counts. Each such record is a cylinder and converges under local current convergence. The limiting finite records exhaust probability one; hence the truncated mass control suffices to pass the finite source identities and bounded marked observables. The infinite identities are then applied to the actual infinite exterior laws. This does not infer convergence in TV of the entire finite-volume exterior from local convergence.

For the local annular theorem, first fix \(N,n,r,M,s,P,u\) and the finite marker set selected using the critical infinite-volume regular scales. In every finite free box, use that box's own spin correlations, mixture weights and positive normalizers. Finite pure-spin expressions bound the second moments and source-hit terms before the limit; these finite collections converge to the quantities estimated in the full critical state. The small infinite-volume source-ratio bound is never inserted into a finite-volume identity as if it held there.

On a fixed finite observed edge set, condition on the parity vector. The conditional count law is the product kernel GO37, independent of the source set and containing box. It is normalized by \(\cosh J_e\) or \(\sinh J_e\), and different parities have disjoint count supports. Consequently local full-count TV is exactly parity TV, and the finite number of parity probabilities converges. Finite mixtures inherit this convergence. No integer cutoff, uniform-integrability assertion for raw counts, or interchange of an unbounded count supremum is needed.

The pair-IIC predecessor additionally keeps its chosen markers fixed while the auxiliary remote endpoint tends to infinity, taking an outer bound such as half that endpoint's distance. Its far-leg error then tends to zero, and the existing direction-independent IIC limit applies. The regular-annulus upgrade changes only the annular abundance exponent in that proof and gives GO8 for every \(\delta_0<1/9\). In the new theorem the sources and all scales may vary with \(N\) only after the above passages have established uniform inequalities. The constants contain no hidden dependence on fixed source positions or marker radii.

## 8. Exponent budget and final consequence

The simultaneous strict inequalities are

\[
2\delta<\alpha,\quad \gamma\alpha<a<\nu b,
\quad b<\kappa/2,
\quad \gamma>3/2,\quad\nu<1/6,\quad\kappa<1/3.
\tag{RG10}
\]

Their limiting lower demand is \(3\delta\), and their limiting upper capacity is \(1/36\). Thus they can be satisfied for each \(\delta<1/108\). Choosing them once, and then rounding \(r=N^\alpha,M=N^a,s=N^b\), gives \(L\ge c\log N\), \(\varepsilon_N\le C_k/\log N\) and polynomial decay of the other errors. In particular

\[
2\delta-\alpha<0,\qquad 2b-\kappa<0,
\qquad a-\kappa<0,\qquad2\delta-\kappa<0.
\]

Also \(a<\kappa/12\), so the remaining square-root correction exponent satisfies

\[
5a/6-\kappa/2<-31\kappa/72<0.
\]

All rounding and constant separation requirements are absorbed by the strict gaps for sufficiently large \(N\), uniformly for \(1\le n\le N^\delta\). The explicit interior parameter example GO44 satisfies these inequalities. Substitution in GO36 proves GO4 with error \(C_{k,\delta}/\sqrt{\log N}\). Choose \(\delta<\delta_0<1/9\) and apply the pair-IIC bound to \(up_0\) at the same outer radius \(N\); its addition proves GO3.

Tensoring with the same independent vacuum preserves the local comparison, and summing the two currents contracts TV. These are valid consequences. A bounded odd insertion list with repetitions reduces modulo two to a positive odd source set; taking the maximum over finitely many remaining cardinalities gives the stated repeated-list version. None of these observations implies uniformity when the insertion count itself grows.

## 9. Verification record and remaining research boundary

This is a mathematical source and proof review. The file hash, byte count, line count and Git object identify the reviewed artifact; they are not evidence that a theorem is true. No simulation, finite-count cutoff or numerical theorem checker was used. The frozen author file was left unchanged.

The new results close the previously retained arbitrary-fixed-odd annular source deficit and turn the exact finite multiplicity mechanism into quantitative transport on growing windows. They do not supply a lower non-Gaussian four-point defect, an integrable signed scale response, a fixed pure-power normalization, uniqueness of the full spin-field limit, or the special-conformal Ward identity. Their inverse logarithmic rates and their separate local/exterior observation spaces must be retained when using them in a further batch.
