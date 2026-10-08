# Spatial response integration review

Research date: 2026-10-08. **Verdict: PASS.** The final saved changes in [README.md](../README.md), [output/status.md](../output/status.md), and [research-direction.md](research-direction.md) agree with the canonical statements and their recorded reviews. The requested wording and link corrections were read back in all three final diffs. No correction remains.

## Audit scope and provenance

The audit covers only this continuation's navigation additions, changed next-estimate paragraphs, and new review-table entries. The scientific baseline is `970758d81338059fa170a37f5c0ce2e671485f4a`. Metadata inspection confirmed the eight cited batches:

| Commit | Scientific batch |
| --- | --- |
| `21587a0` | Junction depth-plane response |
| `30b7521` | Two-source junction response |
| `d7367df` | Local vacuum entropy and retained plaquette floor |
| `d63411b` | Spatial coupling information |
| `18fddff` | Annealed dense-mask normalization |
| `ac3dcb0` | Separated dense-block observation |
| `e34f4d0` | Plane and slab susceptibility fluctuation, with the abstract half-source obstruction |
| `970758d` | Charged-cut orbit and parity response |

The coordinating reviewer had participated in developing and promoting the two junction results. Their mathematical independence is supplied by the existing actual-file reviews, rather than claimed anew here. Three delegated readers separately compared the other assigned navigation groups with their complete canonical files and existing reviews: local cooling, retained cost, and spatial information; dense masks and dense observations; and susceptibility fluctuation, the supporting obstruction, and charged parity. The coordinating reviewer also read the relevant canonical statements and limitations and all three complete navigation diffs. Existing reviews retain their disclosed development provenance.

This is a navigation and scope audit. No old proof, verifier, numerical scan, or test was rerun. Only this review file was written; the navigation corrections were made by the research lead.

## Junction response

The [plane theorem](../work/junction-plane-response.md) and [its review](junction-plane-response-review.md) support the exact fixed-junction mass

\[
\sum_{x,z}\operatorname{Cov}_J(X_1,\alpha_{r,x,z})
=\frac{2G_c(0,2r+1,0)}{\sinh(2\beta_c)}.
\]

The summaries retain allocation positivity, the complete transverse–longitudinal plane at fixed depth, the depth-uniform transverse modulus, and the exact weighted allocation transport. They do not identify these allocation couplings with ordered physical-spin couplings. No longitudinal spreading rate, connected disagreement geometry, or axial inverse-square little-o estimate is inferred from plane summability.

The [two-source theorem](../work/junction-two-source-response.md) and [its review](junction-two-source-response-review.md) retain the raw inward rectangle, fixed row-one coupling, pressure difference, local anchor correction, and nonsingular extension through equal plateaus. Reversed plateaus remain included. The value error is inverse length, and it is the source ratio \(Q_N\) itself that converges in \(C^2\) at rate \(O(N^{-1/5}(1+\log N)^{4/5})\). Its Hessian entries are actual absolutely summed conditional-covariance differences on whole quadrants. The navigation correctly leaves the fixed-lag half-diagonal, native tail, and second inverse-gap endpoint open.

## Local cooling and retained cost

The [local vacuum theorem](../work/local-vacuum-entropy.md) and [its review](local-vacuum-entropy-review.md) concern finite-support nonnegative tangent cooling with finite amplitudes. The centered scalar remains exactly \(B(f)=v_c\sum_e f_e+\log\Phi(f)\), with \(0\le B(f)\le C\sum_e f_e^{3/2}\). The finite-support physical tilt and cosh normalization are retained; no infinite vacuum law is introduced. The physical energy comparison permits finite edge deletion, but that does not turn a finite tangent amplitude into an infinite one. The summaries draw no query-count or source-scale fourth-deficit conclusion.

The [plaquette floor](../work/retained-plaquette-cost-floor.md) and [its review](retained-plaquette-cost-floor-review.md) count each retained response edge only once, with a distinct queried plaquette witness allowed outside the response window. The coefficient \(c_\square=2a_c\beta_c^3e^{-40\beta_c}\), original stopping-record law, and inequality \(\mathfrak R_W\ge\mathcal M_W^{\rm ret}\ge c_\square B_W^\square\) are preserved. Queried zero residues remain deleted edges. The count is not equated with query count; it can vanish when every response edge is queried. No retained-cost upper bound or macroscopic obstruction is inferred from this local floor.

## Spatial information

The [spatial information theorem](../work/bulk-coupling-information.md) and [its review](bulk-coupling-information-review.md) distinguish two domains. For arbitrary critically dominated signed endpoint fields, the ordered inverse-square budget \(\mathcal Q\) gives each directed entropy at most \(\mathcal Q/2\) and affinity at least \(e^{-\mathcal Q/8}\). The 81 induced matchings give square-sum separation. Finite \(\mathcal Q\) implies equivalence of the complete physical laws; divergent \(\mathcal S\) implies singularity. The region \(\mathcal S<\infty=\mathcal Q\) remains undecided.

The nonlinear Jeffreys bound \(C\sum_e r_e^{3/2}\) is restricted to nonnegative physical decreases from the homogeneous critical ferromagnet, including its proved infinite \(\ell^{3/2}\) extension. It is not transferred to arbitrary signed baselines or arbitrary pairs of inhomogeneous decreases. The stated window powers \(\min\{s^2R^4,s^{3/2}R^3\}\) agree with the theorem. No thermal exponent or source–vacuum cancellation is asserted.

## Dense geometry and observation

The [dense-mask theorem](../work/dense-mask-normalization.md), [source review](dense-mask-normalization-review.md), and [canonical review](dense-mask-normalization-canonical-review.md) concern uniform combinatorial averages of actual finite full-strength masks. The exact denominator is the all-mask average \(A_n\). Its physical spin marginal is a zero-seam block with two minus exteriors, with mean \(O(\log n)\) and no exact centering assumption.

The displayed Gaussian ratio retains matching parity and the central range \(|m|=O(\sqrt n)\), with \(v=1-t_c^2+t_c^2\chi_{\rm mid}\ge1+2t_c^4>1\). Balanced occupancy means averaging over every mask with exactly \(n/2\) shifted rows along even \(n\), rather than selecting one fixed mask. Kink density is explicitly assigned to the partition-weighted mask law, including its central-occupancy conditioning. The denominator retains a possible \(O(\log n)\) logarithmic boundary correction; no nonzero correction or constant normalized asymptotic is asserted. Extreme occupancy and the isolated interval cost remain outside the conclusion.

The [dense-block theorem](../work/dense-block-observation-transfer.md) and [its review](dense-block-observation-transfer-review.md) retain every physical spin in the displayed growing cubes, with \(R\ge8\). Both directed Rényi bounds for \(\alpha>1\), the entropy bounds, and infinite-record equivalence match the proved scope. The common DLR interior kernel is a finite-region identity. Reverse reveal order is used separately for each finite collection; the infinite record is reached through its actual natural-prefix likelihood martingale. The summaries claim neither bounded densities for the displayed \(j^8\) geometry nor a dense-plane or complete-slab equivalence result.

## Conditional susceptibility and transport

The [plane theorem](../work/plane-susceptibility-fluctuation.md) and [its review](plane-susceptibility-fluctuation-review.md) use the physical finite source \(B_N=2\beta_c\sum_{i=-N}^NX_i\). The \(L^2\) norm uses the same law as the conditional susceptibility. Its comparison with the unconditional variance is \(O(\sqrt N(1+\log(2N))^{3/2})\), with no observation-cardinality cost. The actual complete-plane passage does not assume an infinite-halfspace factorization.

The [slab theorem](../work/slab-susceptibility-fluctuation.md) and [its review and addendum](slab-susceptibility-fluctuation-review.md) retain the thickness cost and the actual mixed law \(Q_{s,t}\). For fixed \(\gamma\ge0\), \(\varepsilon>0\), integer \(0\le h<N\), and \(h\le\gamma\log N\), the sufficient margin is correctly stated as

\[
8\beta_c^2K^2|t-s|^2+24\beta_c\gamma\le1-\varepsilon.
\]

The normalized error then has the stated \(N^{-\varepsilon/2}(1+\log(2N))^{3/2}\) upper bound for either endpoint's own susceptibility and variance under this same mixed law. It does not replace the opposite uniform-endpoint expectation. The final wording correctly says that the proved absolute-error bound does not reach logarithmic control; it does not lower-bound the actual error.

The supporting [finite-energy half-source obstruction](finite-energy-half-source-obstruction.md) and [its review](finite-energy-half-source-obstruction-review.md) remain in `msg/`, and all three navigation links now use that destination. The construction obstructs the proposed uniform logarithmic reverse-entropy estimate from the listed joint information inputs. It is an abstract finite model, not a nearest-neighbor cubic-Ising counterexample, and it does not rule out every reverse-entropy bound or the use of additional spatial Ising structure.

## Charged orbit and parity

The [combined canonical theorem](../work/charged-cut-parity-response.md) and [complete source and integration review](charged-cut-parity-review.md) are final. The navigation preserves the original four profiles, physical deficit, and thermal collar. The binary quotient identifies the actual normalized cut response with its retained orbit covariance up to absolute error \(CR^6e^{-cR^2}\), or \(CR^7e^{-cR^2}\) after the original cut sum. No positive lower bound for that covariance follows. The four-phase example remains a positive-probability pointwise sign diagnostic, without a typicality or averaged-sign claim.

The separate four-replica parity representation has a positive auxiliary source law and critical entropy at most \(6\log R+C\). Its finite-window cooling likelihood compares the same auxiliary source law across cooling parameters. The cooled entropy bound retains \(L_R(u)\), so critical entropy is not promoted to a cooled logarithmic bound. The thermal identity retains its conditional-kernel term, and the finite four-mark example retains the singular response mass outside the source support. Neither quotient law is identified with the original charged-current or collision law.

## Final correction and completion boundary

The final saved diffs incorporate every requested correction: the three supporting-note links, the precise uniform logarithmic obstruction target, \(C^2\) convergence of \(Q_N\), the slab parameter domains, upper-bound-only error language, partition-weighted kink density, balanced occupancy averaging along even lengths, and possible logarithmic boundary correction. The direction's final charged-batch hash also matches the scientific baseline. No theorem statement needed alteration during this integration audit.

The revised next-estimate paragraphs preserve the original four separately smeared bulk legs, critical law, normalization, and thermal staircase. Source-scale retained loss, queried-count control, source–vacuum cancellation, and a macroscopic positive fourth deficit remain open. The native tail and second inverse-gap endpoint, individual corner normalization, shape Ward identification, positive complete-plane overlap, and uniform-endpoint logarithmic entropy are not reported as solved.

Full-mesh bulk convergence, every Schwartz moment, the existential pure-power normalization, a positive non-Gaussian amplitude, and full Möbius covariance remain the unchanged completion requirements. This navigation integration supplies no reduction of that goal.
