# Complete review of the FK boundary majorant candidate

Reviewer: `current_frontier`, Ising 3.3.2 continuation, 2026-10-09. This reviewer did not formulate BMQ, choose its route, derive its argument during development, or edit its manuscript. Participation in root's separate HLE conceptual discussion is unrelated to BMQ and is not presented as independence for HLE.

**Final disposition:** the frozen revised v3 is accepted after the one required v1 domain correction. Its exact identity, complete revised reading, root's separately coauthored strengthening, and the preserved version history are bound in the final addendum below. The initial v1 review is retained as an actual correction record.

## Subject and verdict

The exact completely read subject is `/workspace/scratch/cdace60ee3c4/intake/fk-boundary-majorant-candidate.md`:

* SHA-256: `3739b7e07c2519e016ceb21b66a0d5d0aa54f94ab621d3ec59b59306c4a0ca7e`.
* Git blob hash, computed without writing an object: `3948e57ef246f6d007564468148e91e2db5f8262`.
* Size: 13,818 UTF-8 bytes; 213 literal LF.
* All prose, source table and sixteen tagged displays BMQ1–BMQ16 were read completely, twice. All mathematical arguments below were independently reconstructed.

**Verdict for this exact subject: one minor domain clarification is required before unqualified acceptance.** The substantive estimates and the method-obstruction conclusion are valid on the intended actual root-set support. No normalization, coefficient, inequality-direction, source-scale, finite-volume or probabilistic correction is required. The sole issue is that BMQ8 asserts the inherited probability-ratio cost on zero-probability root sets without explicitly defining its extension there.

This is a mathematical review within the source scope below, not a formal proof certificate or a fresh complete audit of every external primary ancestor. Old review labels were not used as substitutes for checking the candidate.

## Required domain clarification

FBR5/FBR19 define the exact-cluster ratio and hence its logarithmic cost on sets of positive finite-free root probability. At homogeneous positive coupling these are precisely the connected induced vertex sets containing 0. A disconnected finite set containing 0 has both exact-root-set probabilities zero, so their quotient is undefined.

BMQ7 may harmlessly define its deterministic sums on every finite set containing 0. However, the subsequent phrase “for every finite K subset B_T” in BMQ8 identifies \(L_T\) with the inherited actual completion cost. Either of the following repairs is sufficient:

* Restrict BMQ8 to every set of positive \(\phi_T^{\rm f}\)-root probability, which includes every realization of \(K_T\) and leaves all probabilistic conclusions unchanged.
* Explicitly extend \(L_T(K)\) to zero-mass sets by the FBR21 boundary-integral expression, or equivalently the finite partition expression followed by its fixed-domain free limit. On positive support this extension equals the actual probability-ratio cost. The interpolation proof is valid for the extended function as well.

No change to a display's coefficients or to BMQ11–16 is needed. The issue was reported to root before completing this review. The reviewer has not edited the candidate. An acceptance of a revised version requires an explicit identity check and examination of its changed passage.

## Complete mathematical coverage

### BMQ1–3: the original scale family and lower covariance envelope

NKO1–2 use exactly \(w_R(x)=e^{-|x|_2^2/(2R^2)}\) and \(\lambda_R=(G*w_R)(0)\), on their existing SQ list \(R_j=\lfloor n_j/16\rfloor\) after its initial segment. Their \(\lambda_R\ge a_0R^{3/2}\) statement has no deficit-collapse premise. The max-form envelope in NKO2 implies BMQ2 after one harmless enlargement of the fixed constant near \(|z|_\infty=R\), where \(1+|z|_\infty\) can exceed R. No new scale selection, intersection of independently chosen scale lists, or new exponent is introduced.

The main IM proof was checked at its exact antecedent IM-H and complete lower-envelope derivation IM13–18. The inner shell estimate costs \(O(A\varepsilon^{3/2})\lambda_R\), with the lattice on-site remainder included. The Gaussian outer tail is \(o_M(1)\lambda_R\). Fixing both cutoffs retains half the susceptibility in a fixed macroscopic annulus, giving \(g(m)\gtrsim\lambda_R/R^3\). A smaller even axial n, comparable to R, has both \(g(n)\gtrsim\lambda_R/R^3\) and \(g(n/2)\lesssim\lambda_R/R^3\). The positive axial spectral representation makes \(\log g\) convex, so its secant lower bound extends this calibration to \(g(r)\gtrsim(\lambda_R/R^3)e^{-Cr/R}\). Lower MMS gives BMQ3. The direction of the convex-secant inequality is correct. Its bounded-real-scale remainder is separately covered by the fixed-coupling path bound.

The spectral/MMS statements remain imported original-full-lattice inputs. Neither this review nor BMQ applies that lower envelope to a free box, weakened graph, current source law or deleted graph.

### BMQ4–6: the actual finite-free bias and its denominator

The denominator is correctly \(\chi_{R,T}^{\rm f}=E_{\phi_T^{\rm f}}|K_T\cap B_R|\), from the ordinary physical FK Edwards–Sokal identity. It is not the original infinite-volume susceptibility, a Gaussian variance, a source-current partition, or a conditioned confinement denominator. The deterministic root contribution makes it strictly positive.

FBR24 applies at every real \(T\ge16R\) and gives \(\delta_{R,T}\le C_BR/T\). With fixed \(c\ge2C_B\), this pays \(\chi_{R,cR}^{\rm f}\ge\chi_R/2\). Summing BMQ3 on \(B_R\) pays \(\chi_R\ge a_1e^{-3a_2}R^{-3}|B_R|\lambda_R\gtrsim\lambda_R\); for \(R\ge1\), \(|B_R|\ge R^3\). Thus BMQ6 uses the correct finite-free denominator and requires no unproved lower estimate in the finite free model. Keeping c fixed is essential; the proof does not establish constants uniform in a growing c.

### BMQ7–9: exact coefficient and the overlapping interpolation

FBR17 is a sum over each outer edge e and each distinct edge f incident to K, with coefficient \(J_eJ_f\), multiplying the two ordinary Wick pairings. Homogeneous \(J_e=J_f=\beta_c\) gives exactly BMQ7. No factor 2 is missing outside the two terms, and orienting an edge merely interchanges the two pairings. For separated K the direct FBR14 edge exponential vanishes, yielding \(L_T\le\mathcal J_T\).

For general K, the full direct term is \(\beta_c\) times the number of outer edges with a K endpoint. Since K is inside the cube, this is exactly \(J(K,B_T^c)\), counted once per crossing edge.

The proposed two-parameter extension is correct. Fix t first. Scale every incident-K coupling by u. If f belongs to both interpolated edge sets, its coupling is \(ut\beta_c\), and its u derivative is \(t\beta_c\). For other incident-K edges it is \(u\beta_c\), with derivative \(\beta_c\). Differentiating the correlation of the fixed edge-spin observable produces BMQ9; it does not differentiate the observable or erroneously replace the common-edge coefficient by a second outer derivative. At u=0, every K vertex is isolated. An outer edge with a K endpoint then has zero correlation; otherwise it has the genuine induced-complement correlation. This is precisely the convention required in FBR14.

All these models are free, zero-field and ferromagnetic. GKS gives nonnegative edge-product covariance, and the ordinary Lebowitz inequality gives the two pairings. Repeated endpoints and coincident edges remain legitimate: for a shared endpoint the bound reduces to \(G_{bc}-G_{ab}G_{ac}\le G_{bc}+G_{ab}G_{ac}\), and for the same edge to \(1-G_{ab}^2\le1+G_{ab}^2\). Thus no separated-label condition has been silently imposed. Every weakened covariance is bounded by the original full-space G by GKS, and \(J_f(t)\le\beta_c\). The t,u integrals over unit intervals yield \(L_T\le\mathcal B_T\) on its specified domain.

The fixed-domain infinite-exterior passage is also correct. Once the outer finite free box contains \(B_T\) and all its neighbors, both finite edge lists are stable. At fixed t,u, domain monotonicity gives the corresponding genuine free correlation limits, with and without the finite deletion. The integrands have finite-sum bounds independent of the outer box. Dominated convergence passes the integrals with T,K fixed. The actual probability ratio has a positive fixed-K limit on its positive support, by finite-energy root-set cylinders, so the logarithm is legitimate. There is no simultaneous R/volume limit in this argument.

### BMQ10–11: distance bound and edge count

Every endpoint in the double edge sum lies in \(B_{T+1}\), hence each endpoint displacement has \(\ell^1\) norm at most \(6(T+1)\le6(c+1)R\). The original-full-space lower envelope consequently gives exactly the stated positive \(g_c\lambda_RR^{-3}\). The dependence \(g_c=a_1e^{-6a_2(c+1)}\) is retained and may be very small.

The cube has exactly \(6(2\lfloor T\rfloor+1)^2\) outward nearest-neighbor edges, including the distinct outward directions at edges and corners. Since \(2\lfloor T\rfloor+1\ge T\), this is at least \(6c^2R^2\). Six incidences per K vertex, and at most two such incidences per incident edge, give \(|E_K|\ge3|K|\). Combining the factors \(6\times3\times2\) yields

\[
d_c=36\beta_c^2c^2g_c^2,
\qquad \mathcal J_T(K)\ge d_c\lambda_R^2R^{-4}|K|.
\]

The last comparison to W_R is pathwise. Crucially the lower bound applies to the *deterministic majorant*, whose factors are all the original G. It does not reverse the Lebowitz inequality and gives no lower bound on the true boundary-response covariance or \(L_T\).

### BMQ12–14: quantile and positive-sector obstruction

Set \(a_R=d_c\lambda_R^2/R^4\). On \(\{\mathcal J_T\le M\}\), one has \(W_R\le M/a_R\). Therefore

\[
E_{\phi_T^{\rm f}}[W_R;\mathcal J_T\le M]
\le(M/a_R)\phi_T^{\rm f}(\mathcal J_T\le M)
\le M/a_R.
\]

Dividing by the genuine finite-free susceptibility and using BMQ6 proves BMQ12. This argument does not assume that W_R is concentrated in the unweighted FK law. The retained size bias is exactly what makes the small-cost probability estimate stronger than a divergent mean.

The SQ input \(\lambda_R^3/R^4\ge a_0^3R^{1/2}\) then gives BMQ13. It is valid for each fixed nonnegative M and for the stated moving thresholds \(M_R=o(\lambda_R^3/R^4)\). Dividing the unconditional bound by \(\nu^{\rm f}_{R,cR}(S_R)\ge p_0\) gives BMQ14 for every measurable sector, whether geometrically separated or not. No positive probability for any proposed separated sector is inferred. Divergence in conditional probability also implies divergence of every fixed positive conditional moment, without a separate uniform-integrability assumption.

### BMQ15–16: positive moment and Laplace bound

At each fixed R the box is finite. Since \(1+\theta>1\), Jensen gives \(E W_R^{1+\theta}\ge(E W_R)^{1+\theta}\) for every \(\theta>0\). Thus BMQ15 has the correct direction, including \(0<\theta<1\), and yields the displayed \(R^{\theta/2}\) lower growth. It does not apply concave Jensen to \(W_R^\theta\).

The split \(Ee^{-\mathcal J_T}\le P(\mathcal J_T\le M)+e^{-M}\) proves BMQ16. With \(M=(\log R)/2\), both terms give the claimed \(O_c(R^{-1/2}\log R)\) bound on SQ. The same upper bounds hold for the larger \(\mathcal B_T\). This is consistent with \(e^{-L_T}\ge e^{-\mathcal B_T}\): the decaying quantity is the available lower certificate, not an upper bound on the true Laplace factor.

## What is and is not excluded

FBR27 supplies positive confinement from a fixed positive bounded-cost quantile of the actual \(L_T\). The substitution \(L_T\le\mathcal J_T\) on a separated sector, or \(L_T\le\mathcal B_T\) globally, could certify such a quantile only by retaining positive mass where the substituted majorant is bounded. BMQ12–14 prove that this mass vanishes for every fixed threshold, even after conditioning on an event of probability at least p_0. Hence this particular sufficient strategy is rigorously unavailable at fixed \(T=cR\) on the stated SQ scales. The vanishing Laplace certificate gives the same obstruction directly.

This conclusion is stronger than a divergent majorant mean: a divergent mean could coexist with a bounded positive quantile, whereas convergence to infinity in probability cannot. It still excludes only the specified use of this deterministic majorant. The actual \(L_T\) could have a bounded positive quantile or even remain uniformly bounded while its majorant diverges. No failure of actual confinement, complete-plane capture, non-Gaussianity or the original conformal-limit proposition follows. A growing \(c_R\), a different majorant, or additional information about the exact response is outside the theorem. The candidate expressly retains these main distinctions; its suggested future changes are suggestions, not an exhaustive classification of all possible routes.

## Actual source reading and identity

All repository sources below were freshly retrieved at exactly `2b63a3ed6ada2947a7ee7d42574695effad34a52`. None was modified. Root `AGENTS.md` had already been completely read at blob `a25aef365903faa0f4faed1f8b6255385620b25d`; `AGENTS2.md` was not read.

| Source | Verified Git blob | Actual reading in this review |
| --- | --- | --- |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fk-root-mass-boundary-remainder.md` | `b2aac4ce2837e5819dd7662f3d374d09bf049031` | Entire 312-LF main manuscript, including all FBR1–31, source table and final historical note. FBR14–27 reconstructed directly. |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-continuum-operator-compactness.md` | `d8fa13ca3019913f8e2e4cbc9495f4cec8d6099a` | LF1–137, opening and Sections 1–3 including NKO1–11. Only NKO1–2 are BMQ premises. Remaining manuscript not read. |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/initial-gaussian-source-response.md` | `dcce50b03e3d44554820b73cd6cbe53f2b8e82dd` | LF1–101 and LF144–206. Exact IM-H, IM1–7, axial/MMS scope and the entire IM13–18 lower-envelope proof reconstructed. IM's later moment theorem not adopted. |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p25-source-localization.md` | `d3f1919d789ad76d3a226295dcee45b41470dcda` | LF73–113, complete existing IM reconstruction and its source qualification. The old review is contextual source evidence, not a review of BMQ; its author's primary readings are not this reviewer's readings. |

The optional peer source-pair-reweighting navigation file in BMQ's table was not retrieved by this reviewer because none of its results is a BMQ premise. The original BS primary reconstruction, NKO's SQ/SB ancestors, and external ADC/MMS/Edwards–Sokal/Lebowitz source papers were not freshly read in full. Their stated imported scope is retained; this review does not claim otherwise. The relevant finite GKS, covariance, interpolation and counting applications were independently checked above.

No mathematical program, simulation, finite-graph scan or old checker was run. Tools were used only to read pinned sources, read the candidate, compute its exact file identities and write this review. The only requested correction is the explicit domain of \(L_T\) outside actual positive root-set support.

## Final v3 binding and acceptance

After the foregoing review, boundary_frontier confirmed that version 3 was frozen and would remain unchanged pending this review. The reviewer then read the **entire revised v3**, including every tagged display BMQ1–BMQ16, the added untagged positive-support definition, all source rows and the complete authorship/revision record. This was a complete semantic reading, not only a comparison of the modified lines. Independently computed SHA-256, Git blob hashes, byte/LF counts and a direct byte comparison verify these identities:

| Exact object | Git blob | SHA-256 | UTF-8 bytes | Literal LF |
| --- | --- | --- | ---: | ---: |
| Original `fk-boundary-majorant-v1.md` | `3948e57ef246f6d007564468148e91e2db5f8262` | `3739b7e07c2519e016ceb21b66a0d5d0aa54f94ab621d3ec59b59306c4a0ca7e` | 13,818 | 213 |
| Corrected intermediate `fk-boundary-majorant-v2.md` | `1b740dcc8813e48256d7e6f7dcfee61829984a58` | `528147afdb2a9bf57b7c1727b7dc884f7133c18a993a3dfaa4bd0bc8a68ad04a` | 14,529 | 219 |
| Final `fk-boundary-majorant-candidate.md`, exactly equal to preserved `fk-boundary-majorant-v3.md` | `05cdc4bbe256de6bb279d48c01e6a02644386ab2` | `8227a9ca18e5d1133ffa1361028e9cfa1a1e95d290cc013a3fc27142654e3f22` | 16,308 | 230 |
| Fully read `fk-boundary-majorant-revisions.md` | `c3ffab8657fcbd3618c6380dc975b58b0d892ae8` | `ccc85ae7d01f373d2079fe4d152c72d26b6035bb89a211951d68d8f39366baff` | 3,751 | 36 |

The complete v1-to-v2 and v2-to-v3 diffs were also read. The v1-to-v2 diff contains only the required explicit domain repair, its separated-case qualification and the corresponding summary scope. The v2-to-v3 diff retains that correction, replaces BMQ16 and its rate explanation, updates the coauthor identification, and appends the actual revision history. No unreported premise or change to BMQ1–15 was inserted. Version 2 was examined through its complete diff from the fully read v1 and its independently checked identity; a separate fresh full semantic read of that intermediate body is not claimed.

### The required correction is satisfied

The new positive support is

\[
\mathscr K_T=\{K\subset B_T:0\in K,\ \phi_T^{\rm f}(K_T=K)>0\}.
\]

Since the finite nearest-neighbor FK model has \(0<p<1\), every connected vertex set containing 0 has a positive-probability root-cluster realization: open a spanning tree internally and close its boundary. Disconnected sets cannot be root clusters. Thus the characterization in v3 is correct. Both the actual-cost assertion BMQ8 and the separated invocation of FBR17 are now explicitly restricted to \(\mathscr K_T\). All probabilistic evaluations take place there almost surely under both the original finite-free law and its strictly positive root-mass bias. The deterministic sums retain their legitimate larger domain. The v1 domain issue is completely resolved, with no weakening of the probabilistic conclusion.

### The strengthened BMQ16 is verified for every alpha greater than zero

This enhancement was supplied by root after the original BMQ derivation, and v3 correctly records root as a mathematical coauthor. The reviewer supplied neither its idea nor its proof during development. Root's author-side check is not counted as an independent review.

For \(\alpha>0\), the already proved \(\mathcal J_T\ge a_RW_R\) gives

\[
E_\nu e^{-\alpha\mathcal J_T}
=\frac{E_\phi[W_Re^{-\alpha\mathcal J_T}]}{\chi_f}
\le\frac{E_\phi[W_Re^{-\alpha a_RW_R}]}{\chi_f}.
\]

The derivative of \(x e^{-\alpha a_Rx}\) is \(e^{-\alpha a_Rx}(1-\alpha a_Rx)\), so its nonnegative-axis maximum is exactly \(1/(e\alpha a_R)\). Since \(E_\phi W_R=\chi_f\), the preceding expectation is also at most one. Hence

\[
E_\nu e^{-\alpha\mathcal J_T}
\le\min\left\{1,\frac1{e\alpha a_R\chi_f}\right\}
\le\min\left\{1,C_c\alpha^{-1}\frac{R^4}{\lambda_R^3}\right\}.
\]

The coefficient \(C_c\) may be chosen independently of \(\alpha\), with its previously declared c dependence. The SQ lower susceptibility gives \(O_c(\alpha^{-1}R^{-1/2})\) at each fixed positive \(\alpha\), in particular \(O_c(R^{-1/2})\) at \(\alpha=1\). This removes the earlier threshold-split logarithm. If \(\alpha\) itself varies with R, the displayed min bound remains valid but no unqualified vanishing statement is being inferred. The larger \(\mathcal B_T\) satisfies the same upper Laplace bound. The direction relative to the true cost remains \(e^{-L_T}\ge e^{-\mathcal B_T}\), so only the deterministic-substitution certificate is shown to vanish.

### Final verdict and remaining scope

**Accept frozen v3, blob `05cdc4bbe256de6bb279d48c01e6a02644386ab2`, SHA-256 `8227a9ca18e5d1133ffa1361028e9cfa1a1e95d290cc013a3fc27142654e3f22`, for its stated theorem and scope.** All BMQ1–16, the positive root-set domain, the exact finite-free bias, the joint interpolation with common edges, the fixed-domain limit, the factor 36, positive-sector quantiles and every positive-moment claim have been checked. The enhanced all-alpha Laplace statement is included in this acceptance. There is no remaining requested correction.

The record contains one required v1 correction followed by a separate disclosed coauthor enhancement; it is not a no-correction pass. Source reading remains exactly the scope table above, with the added complete revision-ledger reading. No new external-primary or whole-ancestor audit is claimed. Neither v1, v2, v3, the author's ledger, a repository unit nor a remote ref was edited by this reviewer. The acceptance establishes the particular deterministic-majorant obstruction; the actual boundary-completion Laplace factor, confinement, non-Gaussian scaling amplitude and full conformal-limit problem remain unproved.
