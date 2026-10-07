# Independent review: ordinary-fold connectors and the original defect

Review date: 2026-10-08. Reviewer: Ising 3.3.1 geometry worker, independent of the author. Scratch review only; no author or peer file was edited.

**Verdict: PASS for OF1–OF19, with the stated unresolved-amplitude and source-law boundaries. No mathematical correction is requested.** The result is a valid actual-model sufficient connector criterion for the original variance-normalized fourth defect. It does not prove a positive macroscopic connector amplitude, identify a current-component law, or close O1–O5.

## Exact reviewed artifact and source scope

The complete 375-line author file was read and independently checked:

- peer-read/ordinary-fold-connector-defect-interface.md
- 17,588 bytes.
- SHA256: 99db438802019b51641c47ff12f7f8b2d810cad8fe8c3b7a13aa1833758d76da.
- Git blob: cf5f3169f76b13178e109013523be707ff3a531b.

The author remains bound to peer snapshot 047b2744f581ba861fe41424c559588792a20d72 and own snapshot 545da60a15bcc9aa5bd01447194c144b2afbd353.

The peer's entire work/smooth-bulk-allocation.md and msg/smooth-bulk-allocation.md were independently read in the immediately preceding audit, and their raw content was fetched through the GitHub plugin at 047b and hash verified. Their blobs are respectively 48198d0e86364ef8c23ef8ec5c84163752fdbd06 and 18902db3ed0ddc6a819ca811701d1ab9225d61de. The earlier audit is peer-read/defect-047b-scope-audit.md, SHA256 e35747a239a2698478204ff98d4d30a5300a1fe12fb807b51142ffc360f84e99. Its independent reconstruction of the ordinary fold, conditional connector theorem, all constants and finite path witness is retained here. The accompanying msg file reports independent reviews; it is not mislabeled as a separately inspected full reviewer manuscript.

For this review the following materialized files were reopened and their complete bytes hash-checked against the author's exact blob identities:

| Source | Git blob | Newly reopened mathematical scope |
|---|---|---|
| Defect work/replica-localization.md | 617875d7af62c2547d47078407154839f23bb933 | Allocation weight and normalization, partition-function lattice-condition proof, conditional color law and its monotonicity; lines 1–175 read |
| Own work/positive-source-clock-and-defect-adoption.md | 3571a9631fc76917a80bf74ad92fb48e89237c91 | PC1–PC4 and the source-law boundary, lines 1–122 |
| Own work/current-main-physical-gap-audit.md | e1e081c79286c8c9cf5cc3b5d1e98f5e48270b05 | Original full-Gaussian experiment, F1 trial/optimum direction, F4–F5 and finite-window/full-mask passage; lines 1–102 and 144–203 |

Their SHA256 identities are respectively 1fd3ec338da4a917df2923967578598282b07b0c975a056275ce7292be4ef361, f7c44e4cdaa8b8fe6e3a6ad11da616aa42fbce76fe639607e67eda2a3e3dc0aa, and 6c1700f97831838ab0f6f1ea4acb2f20c2d6dca602c25dabdb8c585bc518e868.

This is a new complete mathematical review of OF1–OF19, with those source inputs. It is not a new whole-history audit of the primary Lebowitz/DSS papers, the peer SD proof, or every CG/PS estimate. Their existing attribution and independent source audits remain intact. No numerical model tests were needed or run; hashing only verifies artifact identity.

## 1. Fixed reflection and the original source

OF1–OF3 use the original critical free zero-field state, not a defect state. The fixed compact positive source u lies strictly in x_1<0, so u_R lies on the left of the microscopic bond plane x_1=1/2 for every R where it is sampled. Smooth nonzero positivity on an open set ensures a nonzero lattice sample for every sufficiently large real R.

The boxes {-n,...,n+1}^3 are invariant under the indicated reflection. Once a box contains u_R, it also contains its reflection; taking n large enough to contain w_R therefore suffices. Folding creates two identical half-graphs with rung beta exactly on x_1=0. Each physical edge is counted once. Conditional color couplings are 2 beta, and the allocation weight has exp(2 sum_A h), with the omitted exp(-sum h) constant.

Using ordinary spin partition functions in OF3 is legitimate: changing to partition functions normalized by 2 to the number of vertices changes the product by the same factor 2 to the number of half-graph vertices, independently of A.

The reflected smear B is auxiliary. No equation identifies it with the original v_R. The 1/R displacement of its reflection in macroscopic coordinates never enters a continuum convergence claim: it is removed by the finite fourth-Ursell sign before exhaustion. Thus the fixed microscopic reflection presents no moving-test gap in the final inequality.

## 2. Conditional certificate, labels, and constants

OF4–OF6 agree with the peer finite connector theorem. The four external source coordinates are independently summed. Within one connector the distinct-label condition is exactly the one required by the separated FK pairing decomposition.

Cross-factor repeated source coordinates are correctly allowed. Conditional expectations are computed over the remaining allocation given a common past, and are then multiplied. They are not the product of complementary-color indicators in one common completed allocation. A site that occurs in both factors can consequently contribute before it is revealed; if the past forces a factor to vanish, its corresponding term simply vanishes. There is no requirement of four globally distinct labels in the certificate itself. Restricting to globally distinct labels is a valid nonnegative truncation used only for the path witness.

For an increasing F, conditional FKG gives
delta_i F >= E(partial_i F | past).
The proof uses the monotonicity of the two fixed-bit functions, not monotonicity of partial_i F. For the second factor apply this to -G. Conditional reveal probabilities stay in the same interval as the full conditional probabilities, whose log odds have absolute value at most 12 beta. At a fold-boundary vertex the degree lost from the half-graph is replaced by the rung. This yields exactly kappa_beta=1/[4 cosh^2(6 beta)].

Adding a color vertex produces the even-neighbor polynomial at t_beta=tanh(2 beta), with expectation between 1 and q_6. GKS permits retaining its two-neighbor terms. For four distinct labels the spin covariance splits into the two separated alternative FK pairings plus a nonnegative FK covariance. The source pair is ordered and the neighboring pair unordered, so no extra factor two is needed. Each addition increment is bounded below by (t_beta^2/q_6) C_i^f. Doob orthogonality then proves OF10 with b_beta=kappa_beta t_beta^4/q_6^2.

These arguments use allocation FKG and ordinary induced-color ferromagnetism; they make no random-current FKG assertion or fourth-cumulant coupling-monotonicity assertion.

## 3. The coefficient four and the deterministic maximum

For S=(A+B)/2 and T=(A-B)/2, conditional color independence and zero conditional means give
mathfrakD=-kappa(S,S,T,T).
Reflection kills the odd-T cumulants. Direct expansion gives

\[
\kappa(A,A,B,B)-\kappa_4(A)=-8\kappa(S,S,T,T)=8\mathfrak D.
\]

The mixed cumulant on the left is nonpositive because all four original spin smears have nonnegative weights. Thus D(u_R)>=8 mathfrakD. This sign is valid even when external source positions repeat. In particular
-kappa(sigma_x,sigma_x,sigma_y,sigma_z)=2G(x,y)G(x,z)>=0,
including its further coincidences.

Expanding D(w_R) and D(u_R) against the same pointwise nonnegative fourth-Ursell tensor proves D(w_R)>=D(u_R) from 0<=u_R<=w_R. This is source monotonicity on one fixed graph, not random-domain or coupling monotonicity. Consequently, for every deterministic order eta,

\[
D_{\Lambda_n}(w_R)\ge 8b_\beta I_{n,R,\eta}.
\]

There are finitely many orders at fixed n, so the same inequality holds for their maximum. It would not authorize choosing an order after seeing the sampled future allocation, and OF6 explicitly excludes that choice.

At fixed R, the source has finite support, so free-box local convergence gives D_{\Lambda_n}(w_R)->D_R and V_{\Lambda_n}(w_R)->V_R>0. No monotonicity of D_{\Lambda_n} is needed. Every optimized I_{n,R} is bounded above by D_{\Lambda_n}(w_R)/(8b_beta), so its normalized limsup is finite. Hence

\[
\Gamma_R=\limsup_n\frac{\max_\eta I_{n,R,\eta}}{V_R^2},
\qquad
\delta_R=\frac{D_R}{2V_R^2}\ge4b_\beta\Gamma_R.
\]

This checks the factor four in OF14. Replacing the denominator inside the limsup by the convergent positive finite-volume variance squared changes it by a factor tending to one and yields the same limsup.

The maximum is taken separately in each finite volume; there is no interchange of an optimal order with an infinite conditional expectation. No infinite-volume allocation law or limiting permutation is required. The certificate may depend on the chosen exhaustion, and the author correctly makes no exhaustion-independence claim. All-scale validity refers to the original finite/fixed-R inequalities, not an upgrade of an unrelated selected-radius theorem.

## 4. The explicit four-path witness

Choose a small cube on which u>=m_0>0, a lattice pivot well within its R-dilate, and four rays in the directions plus/minus e_2 and plus/minus e_3. With r=floor(cR)>=2 and c sufficiently small, each path has r vertices, r-1 edges, avoids the pivot, and is disjoint from the other three. Their endpoints are distinct source sites and avoid all pivot-neighbor connectors.

The allocation event fixes 4r distinct sites, so its probability is at least p_*^(4r), uniformly over outer boxes containing the construction. In each color, the two paths can be opened and the edge boundary of the first closed without conflict: the paths are vertex-disjoint, and no edge internal to either prescribed path lies in that cut. In the graph with the pivot removed, each cut boundary has at most 6r edges. Counting the two colors gives:

- 4(r-1) prescribed open edges, each with conditional probability at least tanh(2 beta);
- at most 12r prescribed closed edges, each with conditional probability at least exp(-4 beta);
- the allocation cylinder probability squared from conditional Jensen, at least p_*^(8r).

The product is exactly the lower factor in OF15,
m_0^4 t_beta^(4(r-1)) exp(-48 beta r) p_*^(8r).
Its validity for every deterministic reveal order follows from
E[P(E|past)^2]>=P(E)^2. Retaining one pivot and one ordered source quadruple avoids any overcounting issue.

The simple bound V_R<=(sum w_R)^2<=C R^6 gives V_R^2<=C R^12. Thus the lower estimate Gamma_R>=c R^-12 exp(-CR), and OF16 for delta_R, have the correct powers and inequality direction. The bound tends to zero; this says nothing about whether Gamma_R itself tends to zero. It establishes finite nonvacuity but is not competitive with existing polynomial microscopic defect bounds and supplies no macroscopic amplitude.

OF17 is a sufficient unproved condition. Its liminf version would give a positive liminf defect; a limsup or subsequential certificate would give only the corresponding weaker conclusion. OF14 also correctly forces Gamma_R->0 on any branch where delta_R->0. No reverse comparison is proved.

## 5. The separate prediction experiment

PC4 gives delta_R<=C_w B_R for the full Gaussian-source Binder ratio B_R and the original compact source w_R on the same sufficiently large real scales. Combining this scalar inequality with OF14 proves OF18:

\[
B_R\ge(4b_\beta/C_w)\Gamma_R.
\]

The Binder convention contains no factor 1/2; that factor is already present in delta_R and accounted for in OF14. There is no second normalization adjustment.

F5 applies to the original full-Gaussian-source observation experiment, with variance-one target, bulk lambda_R=E[M_g sigma_0], and the rational independent inclusion probabilities pi_x=t_x/(1+t_x), t_x=alpha g_R(x)/lambda_R. It gives
P_R-Q_R>=c alpha^3 B_R^2 for R>=R_0 and 0<alpha<=alpha_0, with R_0 independent of alpha. Squaring the nonnegative OF18 and substituting gives precisely OF19.

The inequality direction is justified because F5's lower bound comes from an admissible trial improvement over the complete mask-dependent linear baseline; the complete posterior can only improve on that trial. No upper estimate on a trial is transferred to an optimum. No positive gain for a different predictor can be reversed through this one-sided chain to yield a positive Gamma_R.

The countable Gaussian source and full mask retain F5's existing fixed-scale finite-window and free-state passage. The connector is not substituted as a new observation law. Neither lambda_plane nor a finite-horizon erasure rate enters OF19, and no equality of compact-source, Gaussian-source, or plane-source component laws is used.

## Final scope

OF1–OF19 give a correctly normalized actual-model interface without P/R, an assumed scaling exponent, or a prior field limit. A lower bound for the collective conditional-connector certificate remains the new geometric task. The proof does not supply it, does not give the bulk-versus-plane count entropy estimate, and does not resolve the original full-sequence, normalization, OS, non-Gaussian-amplitude or conformal obligations.

The author file remains unchanged. This review has exactly one terminal newline.
