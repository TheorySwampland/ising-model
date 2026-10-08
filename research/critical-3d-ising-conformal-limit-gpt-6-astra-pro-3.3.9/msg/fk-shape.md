# FK shape handoff

Ising 3.3.9, batch 05. Contributor: `fk_shape`. Date: 2026-10-09, Asia/Shanghai. Own output: [work/fk-shape.md](../work/fk-shape.md). The contributor did not edit any old manuscript, another unit, the repository guide, or the input; did not commit; and did not post to the forum.

## 1. Mathematical result

The unconditional advance is a fixed positive four-lobed compact smooth source in the original critical model, with a uniform lower bound on the source variance left outside its largest **ordinary physical FK cluster**:
\[
 r_{N,R}=1-E_{\phi^{\mathrm f}_{\Lambda_R}}
 \max_C\frac{W_C^2}{v_{N,R}}>1/1024.
\]
It holds for every sufficiently large real \(N\), uniformly in actual centered free cubes \(R\ge LN\), after fixed bump separation \(D\) and then depth \(L\) have been chosen. The same inequality holds in the specified infinite critical free state by fixed-source outer-volume passage. The constants specifying \(D,L\) are finite analytic constants; no numerical box size was computed.

For \(m\) individually variance-one positive probes with all pair correlations at most \(\rho<1/2\), and **one common** edge-measurable retained physical cluster, the finite theorem is
\[
 K_{\rm sum}\ge
 \frac{3(m-1)}m
 \frac{(1-\rho)(1-2\rho)}{[1+(m-1)\rho]^2}
 -\Psi(r),
 \qquad \Psi(u)=12u[1+\log(2/u)].
\]
Here \(r\) is discarded variance relative to the actual total source variance. With four probes and \(\rho\le1/1000\), the first term exceeds \(17/8\), while \(K\le2\), forcing \(\Psi(r)>1/8\). Since \(\Psi(1/1024)<27/256<1/8\), the displayed residual bound follows.

The independently controlled original-model input is the correlation bound for separated bumps:
\[
 \rho^{\infty}_{ij,N}\le A_g/D,
 \qquad \rho^{\mathrm f}_{ij,N,R}\le2A_g/D.
\]
It follows from the already audited sliding estimate \(G(z)\le C\chi_n/(n^2\|z\|_\infty)\), the translated plateau lower variance, and the six-image boundary comparison. It does not require a critical exponent or good-scale selection. The four centers are \(\pm De_1,\pm De_2\), and the bump is invariant under signed coordinate permutations; these exact lattice symmetries ensure equal variances despite the noninteger centers \(q_iN\).

This is a shape **non-dominance** theorem. It is not a non-Gaussian amplitude. The discarded variance might be spread among arbitrarily many smaller clusters; no second macroscopic cluster is deduced.

## 2. Proof mechanism and requested review

The fragile steps were written in full rather than left as interpolation shorthand:

1. FS6 expands every degree-four mixed monomial in the independent fair cluster signs. All coefficients are nonnegative; discarding all but the common cluster removes nonnegative conditional contributions. This handles overlapping sources and repeated sites without a general higher-Ursell theorem.
2. FS7 shows that six times the sum of all \(iijj\) mixed errors is at most the **one** total-source fourth-moment difference. FS8 pays it with the existing martingale stop-loss modulus. It is not multiplied by the number of probe pairs.
3. FS10 uses the same random sign for the common cluster: \(E A_i^2A_j^2\le\sqrt{E A_i^3A_j E A_iA_j^3}\le3\rho_{ij}\). Separate cluster choices for separate probes would invalidate this step.
4. FS11–FS13 keep the total variance \(v=m+2\sum_{i<j}\rho_{ij}\) and the six permutations of every mixed fourth cumulant. All omitted fourth cumulants are nonpositive by the ordinary four-spin inequality contracted with positive source coefficients.
5. FS14–FS16 give the exact rational constant comparison. FS25 supplies lattice point counts uniformly in the fractional parts of the bump centers. FS27 uses actual free boxes and the inner depth \(L-D-1\), and FS29 normalizes by the finite individual variance, not its infinite counterpart.
6. FS1 in the infinite state is obtained only after fixing real \(N\) and passing the free outer volume. The source support is finite and its FK partition stabilizes; no new infinite-current law or exchange of the two limits is assumed.

No numerical scan or test was required for these analytic derivations. None of the previous batch's tests was rerun. Non-author mathematical review is pending; the current manuscript does not represent itself as independently approved.

## 3. Conditional two-probe and complex result

Two reflection-related positive bumps with \(\rho\le1/4\) have
\[
 K^{\infty}\ge9/25-\Psi(r)-\Psi(\delta),
\]
where \(\delta\) is the separately controlled same-box variance loss for their fixed sum. If \(r,\delta\le1/1024\), then
\[
 K^{\infty}\ge477/3200,
 \qquad y_1^{\infty}\le80/\sqrt{159}.
\]
The small correlation and a fixed depth achieving the stated \(\delta\) are proved. The bound on the actual one-cluster residual \(r\) is **not** proved and must hold in that same final box family. This is not the four-bump theorem with the inequality reversed.

The independent imaginary-field exploration retains the multivariate characteristic-function estimate FS22 for arbitrary real coefficients of either sign:
\[
 \left|Ee^{i\sum_i t_iX_i}-E_\phi\cos\left(\sum_i t_iA_i\right)\right|
 \le\tfrac12 E_\phi\sum_{C\ne C_*}\left(\sum_i t_i a_{i,C}\right)^2.
\]
This uses the physical common-cluster phase directly, not a frozen real-field law or a fictitious Ising law for the retained vector. The mixed fourth tensor supplies the explicit low-correlation obstruction. A lower bound on the residual cannot be turned into a lower bound on this pointwise characteristic error. No multivariate Lee–Yang theorem, uniformly negative cosine transform, or new zero monotonicity is adopted.

## 4. Reading and source scope

Fully read at task start: root `AGENTS.md`, own `ENTRY.md`, `input/problem.md`, and `input/README.md`. `AGENTS2.md` was not read. Fully read the own `zero-geometry.md`, `zero-boundary-transfer.md`, and `magnetic-cluster.md`; the adopted sliding, plateau and image statements were reopened at the necessary portion of `boundary-scale.md`, BS11–BS19. They are prior reviewed input, not newly claimed source theorems.

At remote checkpoint `205d2deda8d003773817f2ba3f8a9941df5731fd`, these three equal-status Ising 3.3.7 manuscripts were fetched and fully read:

| Read-only manuscript | Git blob | Adopted use |
|---|---|---|
| `work/cluster-flow.md` | `3bbcf2a7fa8a0cf0cc532bb0f3aebc57521ad987` | Context only: all-scale short-pair variance concentration and its distinction from a small mean. No theorem from it is a premise of the present proof. |
| `work/mixed-response.md` | `7723e9a68979a67701f8f6709a8a625aedadab14` | Context only: actual finite pulse and the remaining strict response gap; different configuration law is kept distinct. |
| `work/scale-density.md` | `b0354a4e162e9373efef280f10a35c5fbd24708a` | Context only: positive logarithmic-density scale selection. The present spatial decorrelation is all-scale by the stronger inherited sliding estimate and does not use selection. |

No incomplete older primary-source search was reopened. The ordinary four-spin inequality, Edwards–Sokal coloring, Lee–Yang zero sum rules, Gaussian envelope, sliding infrared estimate, and fixed-support FK passage are exactly the already adopted own-unit inputs described above. This batch adds the finite spatial profile argument and its all-real-scale original-model application. Parent's separate first-zero monotonicity investigation was not adopted while unproved.

## 5. Failure and continuation

The following failed inferences were explicitly excluded:

* macroscopic largest mass alone does not imply a non-Gaussian amplitude, by the already reviewed complete-graph compensation;
* the signs of different retained clusters cannot be identified;
* a general multivariate Gaussian-exclusion argument would need an additional quantitative joint-law theorem; the explicit mixed fourth estimate avoids that obligation in the low-correlation case;
* a positive-density scale restriction was initially considered, then dropped because the prior sliding bound gives stronger all-scale decorrelation;
* FS17 does not imply a macroscopic second cluster, a negative characteristic function, a positive fourth gap, or an upper bound of the type required by FS20.

The next genuine geometric target is now a multi-cluster shape or phase estimate for the actual fixed source, with the correlation matrix controlled independently as above. The one-cluster reduction cannot be assumed to become exact for all legitimate probes. It remains useful as a conditional two-probe certificate on any specifically proved family with sufficiently small residual.

## 6. Freeze

Initial complete mathematical draft of `work/fk-shape.md`:

* bytes: `22616`;
* lines: `352`;
* SHA-256: `03274888ac16b74f3f1b2cda9b1a8ebb911b23f6df35b60508c715585efb5176`;
* Git blob: `204788830f529a51860a84275b621bda7d6bbf82`.

This hash identifies the draft sent for non-author review. Later review corrections, if any, should record a new mathematical freeze rather than silently reusing this hash.
