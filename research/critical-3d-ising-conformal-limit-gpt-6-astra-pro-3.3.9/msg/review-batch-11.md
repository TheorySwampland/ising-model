# Batch 11 final integration and scope review

Unit: **Ising 3.3.9**. Date: **2026-10-09 UTC**. Reviewer: **multi_terminal**, assigned by root after the four designated mathematical reviews.

**Verdict: PASS for the final integration, provenance and scope.** The report, README update, assembly record and source index accurately summarize the frozen mathematical results after the owner-executed scope corrections recorded below. This review does not add a fifth mathematical review or another proof vote on any of the four manuscripts.

The full original critical Ising conformal-limit question remains open. No necessary condition, finite graph calibration, response comparison or auxiliary-field approximation in the report is promoted to a positive original fourth amplitude or a completed field limit.

## 1. Final objects and review independence

The binding is to these final actual UTF-8 bytes:

| Object | Path | Bytes / LF | SHA256 | Git blob |
|---|---|---:|---|---|
| Batch report | output/batch-11.md | 17,558 / 358 | a281800a4ccf5ae9e8544c85d36af728ef183e8714b1c8d988556bf594df7f03 | 88641254e735ebdbb5f6f0d4b6d12fd0d123670d |
| README | README.md | 59,963 / 699 | 83b54655573fba4d78234404aa95ee07249b93d517fd7bd962d911bc722d37ed | f729e5c132b4677837a6c995f02ab3cae5751b77 |
| Assembly record | msg/assembly-scope-11.md | 15,581 / 82 | 1083c35f277c2f98e9c5ff710219da1e369ee6e892ab646ff21f673585dff739 | 4429e571229dc764a2459618db9a0c3c062441d4 |
| Intake record | msg/intake-11.md | 6,389 / 63 | 4dbab7feb20a872975bd1128420ffcc51782524e0a11d2eb9a6e8c97c60edbdf | 485e4784664259aa7d9b047abfa329478b96b182 |
| Source index | input/source-11.json | 53,447 / 888 | c8263165be26694005b7fe644332c88ffd6a0cf6507b6a713477ce895118538e | 019db5bd18c14d78229f8e2a468f68593299fbda |

All earlier assembly freezes of these objects are superseded. In particular, source-index blob 324c9865cd3f9c357295dc88b90ea2b1cf5f7763 is historical; the current index is 019db5bd18c14d78229f8e2a468f68593299fbda.

The only designated mathematical reviews remain:

| Main | Author | Frozen main blob | Designated reviewer | Final mathematical-review blob |
|---|---|---|---|---|
| work/radial-counterterm.md | root | 6524a4396ba90ee9bc9c0a4702e4347b77aabb7e | multi_terminal | 278b337dcc5b2004c009f3016a0760505fdb0572 |
| work/pin-source-response.md | multi_terminal | 64b0a19ab1fd3c25c80c35b2c14d9157e1c4f56b | root | 921c07eaa2ca19501e01b4aaf6da724512fa2a0c |
| work/multi-port-budget.md | cycle_scale | c61f2228aa7f1c81ebc3e0d18a8ad682bc50abd7 | patch_response | 8d016e955c0ca1390d00fb7e82546e573bc35e39 |
| work/magnetic-window.md | patch_response | e5f3a966d5af1991c197106e07fd68a62fdf6951 | cycle_scale | b076b286896df7b567fbd59ed1a68f71de073630 |

The current reviewer authored PSR and formally reviewed RCA in the separate [RCA review](review-radial-counterterm.md). Consequently this integration audit is neither an independent PSR proof vote nor an additional RCA proof vote. Reading MW and MP for this report does not create another designated mathematical review of them. All author handoffs and complete designated reviews retain the separate identities recorded in [source-11.json](../input/source-11.json).

Only this new review file was written by the integration reviewer. The owner made the requested summary/intake corrections, and the source-index assembler updated its bindings. No author main, author handoff, designated mathematical review, mathematical program or saved mathematical output changed during this audit.

## 2. Actual reading and static checks

The complete ENTRY.md, input/problem.md and input/README.md were reread during this audit, in addition to their complete batch-intake reading. The batch guide was already read for this batch; AGENTS2 was not read.

The actual reading for integration was:

- Complete [batch report](../output/batch-11.md), [assembly record](assembly-scope-11.md), [source index](../input/source-11.json) and [intake](intake-11.md), followed by every final changed passage and the complete structural difference of the final source index.
- README opening and current conclusion, the complete new eleventh-batch section, reading-entry table and continuation section. No new complete reading or proof review of the historical first-through-tenth-batch bodies is claimed.
- Complete MW and MP main manuscripts, complete author handoffs, and complete designated MW and final MP mathematical reviews.
- The already completed full reading of the reviewer's own frozen PSR main/handoff, followed by the complete designated root PSR review.
- The already completed full RCA main/handoff reading and the reviewer's separate complete RCA review, with unchanged identities. Its actual RE reading remains the scope recorded in that review.
- Complete author Watson program, complete independent verification program and complete saved independent output, read statically. The author output was parsed for its complete schema, term count/range, recorded status and declared analytic dependencies; its full bytes were checked. This integration reviewer did not manually recompute the 101 large integers or execute their verification.

Two initially combined tool displays were truncated. The omitted assembly/index portions were recovered and read; a truncated display was not treated as a complete read. The final index was parsed in full before comparing its complete structured difference with the earlier version.

The metadata audit compared every locally bound declared identity field with the actual file bytes. There are **36 local bindings to 35 unique files**: 35 records contain the full byte/LF/SHA256/blob tuple, while the repository guide is the additional explicitly blob-only binding. The duplicate local binding is the final MP review, referenced both under its manuscript and under the exact diagnostic. All declared fields match; the full local identity records have zero CR bytes. The source index itself was also checked at the independent final identity in Section 1.

The **10 named remote blob records** remain remote source or candidate metadata in this audit. No peer document was newly fetched or silently reread to enlarge its source ticket. This count is not a claim that all ten were mathematically adopted; the index explicitly separates the two located-but-unread peer pointers and the delimited roles of the read documents.

Python was used through uv for JSON parsing, byte identities and static checks only. Neither Watson program was imported or executed. No old diagnostic, new graph enumeration, symbolic mathematical computation, numerical quadrature or parameter scan was run for integration.

## 3. Original problem and the completed scope corrections

The complete original criterion is preserved:

\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
             \sum_{x\in\mathbb Z^3}\sigma_x f(ax),
 \qquad c>0,\quad \Delta_\sigma\in(1/2,1).
\]

One fixed exponent and one fixed positive constant must work for the prescribed infinite-volume critical nearest-neighbor unit-coupling free state. Convergence must hold as **all real** \(a\downarrow0\), without subsequence extraction, in \(\mathcal S'(\mathbb R^3)\), together with every mixed moment of every finite list of real Schwartz probes.

The non-Gaussian criterion is that at least one real Schwartz probe has a non-Gaussian limiting scalar law. It does not require that the witnessing probe be nonnegative. Nonnegative probes are the present research route to a sufficient certificate; the input problem itself is unchanged.

The required limiting functions must satisfy the full scalar OS axioms, including regularity, Euclidean invariance, symmetry, reflection positivity and clustering; be smooth away from coincidences; have the exact two-point normalization; and obey the stated conformal weights for every Möbius map on every allowed distinct finite tuple whose images are also finite. Special conformal transformations are included. None of the four new notes pays all these requirements.

The integration audit identified and the owners completed the following changes:

1. The report's final target list, the assembly record's initial target list and the intake's original-task paragraph had abbreviated the criterion as a positive source or probe. Root changed all three to **at least one real Schwartz probe** and retained a correction history. These were summary transcriptions, not changes to the problem or proofs.
2. The report's MW opening now explicitly gives an original finite free nearest-neighbor subgraph, couplings \(0\le J_e\le\beta_c\), a nonzero nonnegative source, a cap \(A\ge\max_xw_x>0\), and \(h\ge0\). Those hypotheses already appear in the mathematical source or its stated original-graph application.
3. The README MW equality window now displays \(0\le h\). Its MP collective-response summary explicitly retains the actual endpoint condition \(v_+\ge\eta V_N\).
4. The report's RCA finite signed-source summary now explicitly uses a common nonnegative envelope and common variance normalization.

Every owner-executed difference was read and checked against the existing mathematical scope. The final source-index differences consist of these owner identities, their final-status wording and the recorded scope-correction history. No new theorem or source adoption was inserted through the index update.

The initial report, README, assembly and intake blobs listed in that history are not current bindings. The four mathematical manuscripts, their handoffs, all four mathematical review verdicts, and both Watson program/output pairs remained unchanged.

## 4. Multi-port budget: original density and actual collective response

The report preserves the separation between three domains in MP:

- The finite cavity identity works for finite simple ferromagnetic graphs at arbitrary finite real site fields.
- The uniform degree-five bounds use \(J_e\le\beta_c\), with the strict original critical transmission supplied by the FSS/Watson argument.
- The original-scale conclusions use actual nearest-neighbor subgraphs of \(\mathbb Z^3\), free boundary conditions, retained couplings in \([0,\beta_c]\), and a fixed nonzero nonnegative smooth compact source or its actual restriction.

The common \(V_N\) is always the full source variance in the prescribed infinite critical free state. A graph's own variance is \(v_H\), not \(V_N\). All sufficiently large real N, arbitrary finite outer depth and the actual source restriction \(0\le w\le w_N\) are retained.

The required strict input is
\[
 \beta_c\le\mathcal W/6,\qquad
 \mathcal W<153/100,\qquad
 \beta_c<51/200<\operatorname{arctanh}(2499/10000).
\]
FSS is applied to the original reflection-positive cubic model only. The deleted graph receives no unproved reflection positivity or infrared inequality. Its arbitrary mixed-field covariance is paid separately by the exact finite cavity recursion.

For \(Q=H\setminus S\) of degree at most five, the nonlinear \(g_0=E_H(M_w\mid\sigma_S)\) uses the actual zero-field marginal on S. Its residual pressure comparison uses that same fixed function and same marginal at every h. It is not differentiated to produce a magnetic-response order, and no Lee–Yang property for \(g_0\) is assumed.

The source weights \(a_s\le(\kappa*w)(s)\), their summable spatial tail and the whole-space original source potential give
\[
 \frac{v_H}{V_N}
 \le \frac{C_f}{\chi_n}
       +\frac{C_f}{N^3}\sum_{s\in S}a_s.
\]
The fixed-thickness neighborhood and density conclusion are thus source-local and independent of the containing volume. Counting a huge remote S cannot replace the missing local weight. Taking S to be all positive-coupling degree-six vertices is legitimate, and yields a **necessary** local-density condition.

The exact five-sixths edge fraction and single extensive biconnected block refer to the specified odd-side-length lattice cubes after staggered matching deletion. They are not asserted for every outer shape. Degree-five variance control and the restoration bound do extend to arbitrary allowed finite outer shapes. The complete physical source remains permitted.

The stronger collective field conclusion explicitly assumes a true endpoint retaining \(v_+\ge\eta V_N\). It yields actual pressure/magnetization increments and a nonnegative edge-energy integral, on the stated original normalization and positive windows. The report and corrected README retain this condition. It does not assert that every finite box or restricted source automatically retains that fraction.

Finally,
\[
 3\sum_e(\Delta v_e/V_N)^2\to0
\]
bounds only the already known microscopic squared-increment certificate. It does not bound the complete \(\Delta D\), does not imply \(K_N\to0\), and cannot be replaced by the square of the total variance increment. A positive collective pressure or magnetization change may be paid by Gaussian variance restoration. The report correctly leaves the nonlinear fourth remainder unpaid.

## 5. Magnetic window: comparison-class limits and full Schwartz sources

The original-lattice envelope \(m_c\) is justified for the named finite free subgraphs by nonnegative coupling/vertex addition. An abstract finite graph outside that class would need its separately verified homogeneous-mean envelope. The corrected report does not silently apply the original \(m_c\) to arbitrary stronger graphs.

The actual source tilt is \(hw_y\). For each observation point x, the covariance in \(\mathcal U^+\) is that of the **same graph** at the uniform field \(hs_x\). The variance-loss budget uses the same graph at the uniform field \(Ah\). None is replaced by a positive-field covariance from a graph with different couplings or boundary.

The finite weight-level optimization applies only to \(\mathcal U^0\), whose residual uses zero-field covariance. The source cap A and zero endpoint are retained. Its lower budget and equality window concern the optimized **upper estimate**, not the actual magnetization:
\[
 0\le h\le c_f\chi_n^{-3/2}
 \quad\Longrightarrow\quad \mathcal U^0(h)=h v.
\]
The report states this distinction explicitly. In normalized parameter \(t=h\sqrt{V_N}\), its width has order \(N^{3/2}/\chi_n\); no fixed positive lower width is asserted.

For nonnegative Schwartz f, the actual whole source is preserved, including the full Gaussian profile. The proof uses a fixed core only to allocate a covariance-tail error. It first holds N fixed and pays source/outer-volume passages, then applies the uniform all-real scale bounds. It does not replace f by an N-dependent cutoff.

For every fixed retention fraction and error tolerance, the stated approximate window is uniform over the actual retained patches. A fixed \(t_0\) proportional improvement implies \(\chi_n\gtrsim N^{3/2}\) at **each successful scale**, without proving that successful or unsuccessful scales exist. An eventual certificate would have to satisfy that necessity on all its eventual scales.

The homogeneous-comparator exponent already belongs to 3.3.6 MC14–MC16. The report attributes it there and describes the new extension as stability under the defined per-observation clipping, genuine retained patches and complete Schwartz tails. The old source-current radius ancestor is not imported.

The DCT input is only a small-positive-field lower bound \(m_c(q)\ge c q^{1/3}\), not an all-field assertion or a magnetic upper rate. Its printed coefficient/large-field issues and each reader's actual primary-text domain are recorded separately. The integration reviewer did not add a new DCT proof or PDF-reading ticket.

The zero-field loss budget \(h[v-v_F(Ah)]\) makes a same-graph positive-field covariance reduction a concrete possible next input. Even a variance loss alone does not pay the complete optimized upper estimate's intercept and residual. The report does not describe it as a sufficient fourth-amplitude certificate.

MW's floor-based susceptibility and the report's \(n=\lceil N\rceil\) notation are compatible through its proved fixed-ratio comparison; the constants may be changed uniformly. This does not introduce an integer-only restriction or a new exponent.

## 6. Complete-source pins: response cost and necessary amplification

PSR keeps the same complete nonnegative source in the actual nonnegative-field or finite simultaneous-pin law. The original infinite-state application proceeds through fixed finite source/field/pin experiments before varying N. It does not substitute a one-port decomposition or erase source terms that become deterministic after pinning.

The displayed cost is truly a two-point source potential:
\[
 m\le\sum_i\tanh(h_i)F_i,\qquad
 \Theta_N=V_N^{-1/2}\sum_i\lambda_iF_N(i).
\]
Each hard-pinned physical vertex contributes coefficient one once. This is not an input involving the unknown fourth Binder amplitude. Finite containing-graph versions preserve their own zero-field variance \(V_{H,0}\); the report explicitly avoids replacing it by the infinite reference \(V_N\).

The augmented zero-field spin is used for the even part only. Its actual field normalizer, odd component and the centered fourth corrections survive in the bound on \(D_h-D_0\). Positive-field \(D_h\) is not assumed nonnegative, and the report does not apply the zero-field FT theorem directly to it.

The entire comparison and positive/imaginary-axis windows concern this one complete positive source. The report says all moments of **that scalar source**, without upgrading the scalar coloring to the original requirement of all real Schwartz mixed moments. Direct positive-axis derivative inequalities use the genuine FKG/GHS field comparison; a pressure inequality is not differentiated.

The small-cost conclusion excludes a macroscopic **change** under the selected pin/field perturbation. It does not upper-bound the unperturbed original K. A fixed normalized original source field has cost approaching t and lies outside this vanishing-cost obstruction.

The actual root-forgotten mixture satisfies
\[
 d\bar\mu/d\mu_0=1+M/W,\qquad
 K=\frac{-\kappa_{3,\bar\mu}(X)}{a_*}+2a_*^2,
 \quad a_*=\sqrt V/W.
\]
Its small distance does not remove the factor \(1/a_*\), which diverges on the original source scale. Keeping the root instead has the distinct joint information cost \(\log2\). No native marked-current law is silently identified with that mixture.

The finite star is an exact calibration with changing degree and couplings. It demonstrates the failure of an overstrong logical inference, not a positive amplitude construction for the fixed critical cubic model. Existing root-average and six-pair near-diagonal statements retain their prior PG/3.3.1 attribution; PSR adds its actual pin-tensor interface rather than claiming the old separation budget anew.

## 7. Radial counterterm: signed class and return order

The report and index properly distinguish the existing RE1–RE12 signed orthant expansion and RE25–RE26 nearest-neighbor-only obstruction from the new concrete action-and-field compensation. The original target remains ferromagnetic J. The auxiliary \(\widehat J_T\) may be signed at distance two.

Coercivity proves an ordinary positive finite probability density. It does not imply auxiliary ferromagnetism, GHS, Lee–Yang or reflection positivity. The heat-bath comparator is the original attractive target; its validity does not require attractiveness of the auxiliary sign marginal.

The source errors have the stated orders
\[
 a_N\lesssim_f T_N^{-2}\sqrt{N^3/\chi_n},\quad
 b_N\lesssim_f(T_N\chi_n)^{-1},\quad
 \alpha_N\lesssim_f\sqrt{N^3/\chi_n}\,m_c(C/T_N^2).
\]
Here b is a conditional noise variance proxy. The random noise itself has not been removed. The whole construction concerns all sufficiently large real T.

A sequence chosen from qualitative critical continuity exists, but no polynomial upper bound on its needed pinning strength is obtained. The square-root comparison applies only to this explicitly modified auxiliary family. The scalar smooth-source correction is paid by an actual discrete Laplacian estimate; it does not retune the original Ising field's fixed pure-power normalization.

Finite-list signed-source transport requires the now explicit common nonnegative envelope and common reference variance. It gives no full \(\mathcal S'\) limit by itself. A zero-transfer application still requires a contour and minimum-modulus margin.

For a finite containing H the comparison target is that H's actual finite free Ising model. The prescribed infinite free state is reached in the separate thermodynamic-first passage. The locally stabilizing range-two boundary coefficients, no-zero-atom step and DLR passage were paid in the designated RCA proof review. The report does not claim auxiliary-state uniqueness, validity for every signed Gibbs state, or an auxiliary critical surface.

## 8. The single new exact proof obligation and its two executions

The mathematical computation record is consistent across MP, its handoff, the designated review, the saved outputs, the report and the index:

| Role | Method | Recorded mathematical executions |
|---|---|---:|
| Author Watson certificate | Fixed binomial/multinomial return-count formula with integers and Fraction | 1 |
| Designated independent verification | Add one coordinate axis at a time from the zero-dimensional initial condition | 1 |
| MW, PSR, RCA analytic branches | Analytic proofs and calibrations | 0 |
| Present integration audit | Read/parse/hash only | 0 |

The author computes half-times \(m=0,\ldots,100\), corresponding to times \(0,\ldots,200\). The independent recurrence is
\[
 C_d(m)=\sum_{k=0}^{m}
 \binom{2m}{2k}\binom{2k}{k}C_{d-1}(m-k),
\]
with \(C_0(0)=1\) and \(C_0(m>0)=0\). Its source neither imports nor executes the author's program. The two implemented formulas are distinct representations of the required finite count.

The saved designated verification checks all 101 return counts, sequence counts and reduced probabilities, all 15 rational fields, the complete schema/text and seven final exact budgets. These are its recorded checks, not a fresh execution by the integration reviewer. The infinite Fourier/tail estimate, FSS normalization, arbitrary-field recursion and lattice proofs remain analytic obligations handled by the main and its designated review.

The only review revision was the MP review's transcription of \(C_\kappa\): it now uses the main's fixed \(\beta_*=51/200\). The final review is 8d016e955c0ca1390d00fb7e82546e573bc35e39. The old 21bd3984077bc28a804b61a5f481a5f0e6a05965 appears only in revision history. All four MP author objects and both independent verification objects retained their frozen bytes, and no mathematical calculation was repeated for this text correction.

## 9. Provenance, remote metadata and publication boundary

Mathematical adoption remains pinned to intake 3f4424e14234e47fa5fc8c49252d5959a7e515cd. The report does not silently adopt mathematics from the later 5a056161436b238ea1ed3c6f3983a4d1a839e4fb checkpoint.

The initial recorded 205 additions and 25 modifications, with no deletions, sum to 230 peer metadata changes. They are not 230 document readings or theorem adoptions. The later record is explicitly a nonrecursive root/research comparison with four changed research children; it does not claim a new full leaf count. This reviewer checked the consistency of the preserved records, not a fresh remote repository inventory.

The source index distinguishes actual full peer-body reads from targeted primary reads, historical reviewed inputs, unused suggestions, abstracts and failed opens. In particular:

- RE's first expansion and class obstruction remain existing 3.3.7 results.
- MW's prior homogeneous exponent retains 3.3.6 attribution; its 3.3.2 changing dense-graph calibration is not called an original cubic counterexample.
- The 3.3.6 high-coupling cycle failure is restricted to its stated strengthened margin and is not used as a premise of MP.
- PSR's 3.3.4 cubic-damage and 3.3.5 initial-Gram notes retain their actual law and ancestry restrictions and are not PSR premises.
- FSS and DCT reading tickets belong to the explicitly named readers and their recorded page/section domains. Reading those scope accounts does not add a primary-paper ticket for the assembler or this integration reviewer.
- AF screening, the 2026 abstracts, unread source pointers and failed direct opens are not upgraded to adopted quantitative three-dimensional theorems.

The report is linked to the previous actual publication ef5a180ba073b5acfea3b8acfe3cb65e88d3256d. No future commit, publication parent or forum receipt is invented. The eventual expected-head publication and complete preservation check remain separate owner actions.

The unchanged own-subtree and old-file preservation claims are the recorded intake/publication obligations. This scope audit does not claim to have independently rechecked all 195 historical non-README files or every remote child. The four author pairs, four designated reviews and both exact program/output pairs are explicitly bound and preserved in the final index. Other units remain read-only.

The index refers to this later scope review only by path. This review can therefore bind the already frozen index without a circular hash dependency. No index change is required merely to add this review's identity.

## Final disposition

**Integration/scope PASS.** The corrected report, README, assembly, intake and final source index preserve the actual hypotheses, original normalizations, source classes, limit orders, designated review identities, source attributions and execution counts.

The next original-model positive input remains unpaid: either a collective nonlinear/fourth remainder beyond Gaussian variance restoration, a sufficiently strong same-graph spatial magnetic response estimate, an amplified whole-source pin curvature lower bound with its actual root law and reuse costs, or an auxiliary-side nonlinearity together with a paid return margin. None of these is inferred from the present necessary budgets.

The original fixed pure-power and all-real-mesh field/moment limit, at least one real Schwartz non-Gaussian witness, complete OS and clustering properties, separated smooth kernels with exact two-point normalization, and full Möbius-domain covariance remain the completion standard. This review closes the batch's integration gate only.
