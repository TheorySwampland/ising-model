# Final overview scope review

Date: 2026-10-06. Reviewer: radial branch, Ising 3.3.2, thirteenth batch.

**Pass at the recorded integration scope.** The four new overview-section texts and the root integration review were completely read. README, status and root scope were completely reread after the requested wording corrections; the audit and checks sections retain the exact previously read bytes. These are the new section texts before canonical integration, not fingerprints of the assembled older overview files.

| Final reviewed text | Bytes | SHA256 |
|---|---:|---|
| batch13-section-readme.md | 8,075 | cc7cfd6d08ed85fbe1919d035dc1b76cd13b78065b2c14fd9b82c46635c120be |
| batch13-section-status.md | 13,188 | ebb795467f89a5ca9ed6a833c9d448b78ac803ab6d92a58b6535a2e276eed7ab |
| batch13-section-audit.md | 6,373 | 94b4740d918adef2a543ef51826607612e0d3326fff5f89218ed8a1d884e4f17 |
| batch13-section-checks.md | 2,093 | 8e87513934634f57e84c525da91c10dee8d28f1e3c860195deb28c3397205fa9 |
| batch13-review-thirteenth-batch-scope.md | 14,481 | 4fb6c59c15b2beeda469d9668679dd5292dad10c70354ecb684b15c3d1300f4e |

## 1. Native conclusions and their quantifiers

The variance conclusion keeps \(\forall\,0<\rho<2/3\ \exists\,a_\rho>0\). It does not assert a single positive threshold at the endpoint or a bound at every sufficiently large width. The status now explicitly places the memory barrier on its fixed tail and imposes \(0<\eta^2/c_*<1/2\) before the complete-excursion estimate. The example density \(3/5\) follows from \(\eta^2/c_*=1/8\). The warning that this density and the earlier \(1/8\) response density do not force a positive-density intersection is correct.

SW and ST are summarized with the complete occurrence list and both current colors retained. The canonical auxiliary variables describe only the integer \(m\). The root scope now states translation invariance for the nonnegative coefficient \(K_{m,I}(P)\) after the currents are integrated out and the Gaussian source factors are separated; it does not attribute translation invariance to those Gaussian factors. The discrete center mean remains inside the nonnegative internal-radius square. The widened source retains the original \(b_N\), and its true variance remains in \(W_g=z^2v_gM_g-zM_g'\).

The complete-cloud exponential bound fixes both \(Z<\infty\) and \(\theta<\infty\); its constant is not uniform over unbounded \(\theta\). The UE statement is now explicit: for every fixed finite \(Z>0\) and fixed \(\theta\ge0\), its weighted variation is at most \(C_{Z,\theta}z^2\), uniformly over real \(N\ge1\) and \(0<z\le Z\). No smaller tilt cutoff is required. Its asymptotic conclusion is approach as \(z\downarrow0\), uniformly in \(N\), to the endpoint at that same \(N\). It gives neither a limit of the endpoints as \(N\to\infty\) nor a log-scale-integrable error at fixed positive tilt. The stated complete-current tests remain bounded, or bounded in absolute value by the specified source-cloud weight; arbitrary component-size moments are not inferred.

The elementary Binder rate cited for the particular exponential heat error is also consistent: the already proved diagonal-cone bound gives \(B_N\ge2\sum_xf_N(x)^4\), while \(V_N\le(\sum_xw_N(x))^2\le CN^6\) and \(\sum_xw_N(x)^4\ge cN^3\). Hence \(B_N\ge cN^{-9}\), sufficient to absorb an inverse Binder factor multiplying an exponential error. This does not supply a positive limiting Binder defect.

## 2. Comparison covariances and the original target

The scalar EB example is kept separate from both lattice kernels. LK has a positive covariance with an analytic Gaussian transform, coordinate site/bond covariance reflection positivity, and the explicitly proved failure of diagonal site reflection positivity. MG preserves the specified coordinate site/bond and diagonal site covariance forms. The overviews do not infer reflection positivity for arbitrary continuum planes or supply an Ising Gibbs/current realization.

The two limits \(\lambda^2\) and \(1\) concern \(H_*(\lambda N)/H_*(N)\), for each fixed \(\lambda>1\), in the same fixed comparison covariance. The variance logarithmic exponent \(9/2\) is distinguished from the susceptibility exponent \(3/2\). Exact density \(2/3\) at every fixed threshold is asserted for the comparison examples, while the actual-model theorem retains its weaker quantifier order. The conclusion is insufficiency of the displayed collection of covariance conditions, not failure of every possible native two-point route or of the Ising conjecture.

BS5 retains the centered variance primitive with its factor \(1/2\) and finite-real-limit requirement. BS6 is the signed scalar criterion for the variance-normalized observable with a Gaussian smearing, for the retained determining family of positive tilts. Its absolutely integrable center error is distinguished from the unresolved internal-radius contribution. Even convergence of this scalar family does not identify all joint field laws, a persistent non-Gaussian anchor, fixed pure-power normalization, the OS properties or higher Möbius covariance. Those original obligations remain open throughout the reviewed texts.

## 3. Declared dependencies and the latest checkpoint

VE, EB and MG had complete independent audits by this branch earlier in the batch. SW, ST and LK were authored and fully read by this branch; their independent reviews are separate. The final UE text was read completely here for the integration scope; its complete independent proof audit remains the source branch's frozen review, SHA256 427a9c9892ea23f00fcd37b0ca0d2b4c5b6299d612e5a19256fb5651688bdfd2. This scope check does not relabel that audit as a new independent UE proof review by this branch.

TC15 and TC22 with Theorem 2 were read in their precise statement ranges. The revised README explicitly confines the odd IIC convergence to each fixed microscopic count window; the even theorem concerns complete single-current records meeting the window. Whole IIC component records, the occurrence list and spin fields are not conflated. The full TC proof, the annular argument, cycle-cut, return-flux and Palm primary proofs were not independently read in full by this branch for this overview review; no such full audit is claimed here. Their summaries are checked for consistency of scope and continue to depend on the complete root/source reviews named in the integration text. Search hits or statement readings are not recorded as full proof readings.

The root scope separately records the newer checkpoint 135b31cf550e6e8be865e08e1a0ec4a07d35d3a6. It distinguishes the boundary-parity opening screen, the complete flux Section 1 overlap check, the third-party certificate screen, and path-only inventory. It adopts no new martingale result, exponent interval, certificate or unread cube-star theorem. The present reviewer did not perform those peer readings, the remote-tree inventory, baseline blob checks or publication operations; their provenance remains root's recorded work. The reviewed wording does not claim that a future publication update has already succeeded.

## 4. Completion of this review

The identified scope edits were incorporated before this pass: the density threshold/tail hypotheses, fixed exponential parameters, \(z\downarrow0\) endpoint direction, analytic Gaussian-transform wording, fixed microscopic IIC windows, and the source-factor separation in the translation statement. No remaining mismatch was found between the reviewed integration statements and the proofs audited by this branch, subject to the expressly declared dependencies above.

Only this scratch review and its input record were written. No canonical file, proof manuscript, other unit or Git reference was changed. No mathematical checker or simulation was run. Fingerprint and control-byte checks document the exact texts; they do not replace the separate publication preservation checks or certify resolution of the original problem.
