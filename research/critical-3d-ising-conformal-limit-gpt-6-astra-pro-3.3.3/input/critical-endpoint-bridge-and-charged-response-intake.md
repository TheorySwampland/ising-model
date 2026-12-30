# Critical endpoint bridges and charged response: bounded source intake

2026-10-08 UTC. **Ising 3.3.3. Read-only intake by current_six_degree_continuation.** All six defect-unit sources are pinned to commit **387d31403691ad471cde07debffd4647b82b4ed1**. This checkpoint reports existing results and their interfaces; it is not a new theorem, a fresh independent-review vote, or a priority comparison. No peer or earlier frozen object was edited.

## 1. Conclusion and exact scale powers

The current canonical bridge theorem proves a polynomial lower bound at the **homogeneous critical endpoint**, in the already chosen source-excluding thick collar, for every original pair of source labels. It does not infer that endpoint bound from an integrated response. Its improved current powers are \(R^{-8}\) for the ordinary-leg response and actual support-bridge expectation, and \(R^{-27}\) for the charged logarithmic response. These are quantitative estimates uniform over the stated original labels and all sufficiently large scales, with constants depending on the fixed profiles and geometry. They decay with scale and do not provide a nonzero uniform macroscopic floor. [BF, (4), (21)–(24); BFR, strengthened argument and canonical-transfer audit]

| Quantity in the unchanged original experiment | Bound supplied by the sources |
| --- | --- |
| \(\mathcal L_R(a,b)=\sum_{e\in W_R}\partial_{J_e}\log G_c(a,b)\), each original \(a\in S_{1,R},b\in S_{j,R}\), \(j=2,3,4\) | \(\mathcal L_R(a,b)\ge cR^{-8}\) |
| \(\mathbb E_{\beta_c}^{ab,\varnothing}N_{W_R}(a,b)\), sourced current plus independent vacuum | \(a_c\mathcal L_R(a,b)\ge cR^{-8}\), \(a_c=\tfrac12\sinh(2\beta_c)\) |
| Original weighted three-leg sum \(\sum_{e\in W_R}\Lambda_{R,e}\) | \(\ge cR^{-8}\) |
| Charged response \(\delta_R^{\rm resp}(0;W_R)=-\partial_u\log\bar c_R(0)\) | \(\ge cR^{-27}\) |
| Physical cooling response \(\mathcal R_R(0)/Q_R(0)\) | Same \(cR^{-27}\) power, by the fixed factor \(a_c\) |

The superscript “resp” is used only in this intake to distinguish the source's logarithmic response from a Binder deficit or the separately normalized exploration quantity. The canonical theorem and its final review support the improved powers above; earlier weaker powers discussed in the review are development history, not the current result. [BF; BFR; CL, (14)]

## 2. Original geometry, sources, and exact normalization

There are four fixed nonzero nonnegative smooth profiles with pairwise disjoint compact supports \(K_i\). An already chosen finite union \(P\) of axis-parallel cubes contains \(K_1\) in its interior and excludes the other supports. With all supports at sup-norm distance at least \(10\eta\) from \(\partial P\), the collar is
\[
 \Omega=\{x:\operatorname{dist}_\infty(x,\partial P)<3\eta\},\qquad
 W_R=\{e:\operatorname{mid}(e)/R\in\Omega\},\qquad |W_R|\le CR^3.
\]
Neither convexity nor alignment of a source pair with a single face is assumed. BF retains this collar and the original four profiles. Its distant reflected auxiliary points estimate correlations; they are not new physical source labels, added cooled edges, or a replacement staircase. This is not a statement for arbitrary full Gaussian source mixtures. [BF, setup and reflected-difference proof; FM, geometry]

The original independent source weights are
\[
 \rho_{i,R}(x)=\frac{f_i(x/R)}{\sum_y f_i(y/R)},\quad
 \omega_R(\boldsymbol x)=\prod_{i=1}^4\rho_{i,R}(x_i),\quad
 \bar c_R(J)=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)c_{q_{\boldsymbol x}}(J)
            =\frac{D_R(J)}{2A_R}>0,
\]
where \(q_{\boldsymbol x}=\sum_i\mathbf1_{x_i}\), \(D_R\) is the negative mixed fourth cumulant and \(A_R\) is the product of the four original source masses. The common scale factor in the field weights is fixed during all coupling changes. Each pair weight \(\rho_{1,R}(a)\rho_{j,R}(b)\) has mass one; the sum over \(j=2,3,4\) has total mass three. There is no favorable-tuple selection, hidden source-frequency penalty, or \(G_c(a,b)\)-reweighting in these averages. [CL, (1); FM, four-source normalization; BF, (3)]

On the original interval \(0\le s\le\beta_c/2\), the physical cooling coordinates are
\[
 J_e(s)=\beta_c-s\mathbf1_{W_R}(e),\qquad
 u(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)},\qquad
 -\partial_u J_e=a(s)=\tfrac12\sinh(2(\beta_c-s))
\]
on the cooled edges. Thus
\(\delta_R^{\rm resp}(0;W_R)=a_c\,\mathcal R_R(0)/Q_R(0)\).
The derivative is logarithmic and divides by the actual positive source mean \(\bar c_R\). A lower bound on this ratio alone does not give a lower bound on the normalized fourth amplitude itself. [CL, original path; BF, (24); FM, (3), (7)]

## 3. Where the two polynomial exponents come from

BF uses the accepted homogeneous infinite critical envelopes
\[
 c(1+\|x-y\|_\infty)^{-2}\le G_c(x,y)
 \le C(1+\|x-y\|_\infty)^{-1}.
\]
The lower envelope is applied after free exhaustion, not as an arbitrary finite-box boundary estimate. This intake read BF's application, not fresh proofs of its earlier propagator and allocation inputs. [BF, credited inputs]

For a bond reflection \(\theta\) and \(x,y,z\) in its same chosen half-space, the folded allocation argument gives
\(H_\theta(x,y)=G_c(x,y)-G_c(x,\theta y)\ge0\) and
\(H_\theta(x,y)\ge\tfrac12H_\theta(x,z)H_\theta(z,y)\).
For \(m\ge1\), the axial sequence \(g_m=G_c(0,me_1)\) has nonnegative decreasing decrements, and the telescoping argument gives
\(g_m-g_{m+1}\ge c g_m^2\ge c(m+1)^{-4}\).
For a selected crossing edge and a source at normal depth \(n+1\), the deterministic envelope level \(h\ge cR^{-2}\) and the minimal auxiliary depth \(M\le CR^2\) yield
\[
 H_\theta(a,u)\ge c(n+1)h^5\ge c(n+1)R^{-10}.
\]
The fixed-\(R\) auxiliary depth does not change the physical observation or perturbation. [BF, (6)–(18); BFR, full strengthened proof]

The switching determinant comparison retains the pair normalizer:
\[
 \partial_{J_e}\log G_c(a,b)\ge
 \frac{|G_c(a,u)G_c(b,v)-G_c(a,v)G_c(b,u)|}{G_c(a,b)}.
\]
Along the chosen coordinate-monotone path, the comparison \(G_c(b,v)\ge G_c(b,a)\) cancels the displayed denominator exactly. It does not spend a second \(R^{-2}\) lower bound for the source pair. The path has at least \(cR\) edges crossing the unchanged collar; the normal depths have bounded multiplicity along its three coordinate legs, so their sum is at least \(cR^2\). The local \(R^{-10}\) bound therefore sums to \(R^{-8}\). [BF, (19)–(21); BFR]

For the charged estimate, CL retains the **full** positive Gram form, every incident feature, and its exact parity normalizer. Its auxiliary charge shifts only define trial vectors; they do not replace the original physical source. The three-leg product \(p_q=G_{12}G_{13}G_{14}\) is at least \(cR^{-6}\); the spatially refined trial norm is at most \(CR^{-2}\). Cauchy–Schwarz with the untouched original tuple weights then gives
\[
 \mathscr R_{R,e}\ge cR^{-10}\Lambda_{R,e}^{\,2},\qquad
 \Lambda_{R,e}
 =\sum_{j=2}^4\sum_{a,b}\rho_{1,R}(a)\rho_{j,R}(b)
                   \partial_{J_e}\log G_c(a,b).
\]
Dividing by the actual \(\bar c_R(0)\le CR^{-2}\), and only then summing over at most \(CR^3\) edges, gives
\[
 \delta_R^{\rm resp}(0;W_R)
 \ge cR^{-8}\sum_{e\in W_R}\Lambda_{R,e}^{\,2}
 \ge cR^{-11}\Big(\sum_{e\in W_R}\Lambda_{R,e}\Big)^2
 \ge cR^{-27}.
\]
The middle power is \(R^{-11}\), not an unnormalized constant. These are CL's existing normalized inequalities with BF's new lower bound inserted; this intake adds no higher-cumulant sign assumption. [CL, (7), (13)–(14); BF, (24)]

## 4. Actual current law and the outer/source order

In finite volume, with \(G_J(a,b)>0\) and probe coupling \(J_e>0\), the current weights are
\(w_J(n)=\prod_f J_f^{n_f}/n_f!\), with source sums \(\mathfrak Z_A(J)\).
Given \(a,b\), the two independent currents have boundaries
\(A=\{a\}\triangle\{b\}\) and \(\varnothing\) and joint normalizer
\(\mathfrak Z_A(J)\mathfrak Z_\varnothing(J)\).
The event \(\mathcal B_e(a,b)\) removes the **whole physical edge** from the union support, including all its multiplicities, and asks whether this disconnects \(a,b\). It is empty on a repeated diagonal pair. The bridge numerator contains \(\sinh J_e\cosh J_e\): positive even vacuum counts are retained. Consequently
\[
 \partial_{J_e}\log G_J(a,b)
   =\frac{1-t_e^2}{t_e}\,\mathbb P_J^{A,\varnothing}(\mathcal B_e),
 \qquad t_e=\tanh J_e .
\]
This is a support-pivotal statistic, not a path length, total-odd mass, first-current native mass, or count in an unrelated component. [CB, (CB1)–(CB2), bridge identity and fixed-scale passage]

CB identifies the actual infinite critical source-plus-vacuum law using its credited fixed-source complete-current inputs. At fixed \(R\), a finite cooling window changes that law by the normalized density
\[
 L_J=\prod_{e\in W_R}(J_e/\beta_c)^{n_{1,e}+n_{2,e}},
 \qquad
 \frac{L_J}{\mathbb E_{\beta_c}^{A,\varnothing}L_J}.
\]
The density factorizes between the two currents after normalization. Its denominator is positive at each fixed source/window/parameter; no scale-uniform lower bound for it is claimed. Complete root records comprise the finite component, both internal integer-current arrays, and the zero boundary counts. Their total-variation convergence is not total variation of whole infinite current fields. [CB, (CB15a)–(CB15d)]

At the homogeneous endpoint, for an outer box \(\Lambda_L\) with \(L\ge2C_0R+1\), CB further gives
\[
 \|\operatorname{Law}_{\Lambda_L}(\mathscr R_a)
             -\operatorname{Law}_\infty(\mathscr R_a)\|_{\rm TV}
 =\mathbb P_\infty(C_a\not\subset\Lambda_L)
 \le\min\{1,CR^2/L\},
\]
and the bridge-expectation error, including the unchanged weighted three-leg average, is at most \(CR^5/L\). Each fixed-\(R\) original source sum is finite and passes with its original weights. These statements first fix sources, window and parameter, then exhaust; the critical lower bound enters after that outer limit. They neither give a same-size-box approximation nor a uniform cooled tail. [CB, (CB15e)–(CB16)]

## 5. What the staircase and other lower-bound interfaces still require

FM's original staircase remains
\[
 s_n=\beta_c/(2n),\quad
 n_R=\max\{1\le n\le\lfloor R\rfloor:
                  \mathfrak m(s_n)\ge12\log R/(\gamma R)\},\quad
 s_R=s_{n_R}\downarrow0.
\]
Its cap gives \(s_R\ge\beta_c/(2R)\); it is not an arbitrarily shorter perturbation chosen to fit another bound. FM proves \(Q_R(s_R)/Q_R(0)\le CR^{-4}\), and hence integrated loss at least \((1-CR^{-4})Q_R(0)\) and integrated logarithmic response at least \(4\log R-\log C\). The large mean-value response occurs at some intermediate \(t_R\in(0,s_R)\). BF's polynomial critical endpoint floor does not locate this large loss at zero. FM's normalization cancels the original \(A_{1,R}A_{2,R}C_{34,R}(0)\) before scale estimates; no new source-frequency choice pays for that conclusion. [FM, (8)–(9), (15)–(19); BF, endpoint qualification]

**LT is a different actual law.** LT compares the activity derivative with the weighted physical thermal covariance in its same annealed vacancy spin law. Its finite expanded-graph bridge interpretation samples endpoints with
\[
 {\cal Q}^{\rm ann}_{c,d}(a,b)
   =\widetilde c_a\widetilde d_bG_K(a,b)/A,\qquad
 A=\sum_{a,b}\widetilde c_a\widetilde d_bG_K(a,b),
\]
then samples the two independent currents at that very annealed expanded coupling vector. Its edge statistic has weights
\((q_{\pi_1(e)}+q_{\pi_2(e)})K_e(1-t_e^2)/t_e\).
BF's unweighted collar count uses fixed independent pair weights at homogeneous critical couplings. It gives no uniform lower estimate on the actual annealed complements or on this expanded graph at positive dose. LT keeps the full-plane result as an actual spin comparison, not an infinite-current construction on a countably doubled graph with unbounded internal couplings. Its order remains fixed \(R\), then the same SQ limit at bounded dose, then dose to infinity. [LT, (LT21)–(LT25), remaining lower bound]

**The exploration interface retains its own division.** IR's navigation audit reports the already separate source-cluster identity
\(\delta^{\rm expl}=(\mathcal J/q_{34})\mathbb E_\Pi(d_t/\alpha_t)\),
with \(\mathcal J\asymp\log R\) and query-time weighting by \(\alpha_t^2/\mathcal J\); its missing lower estimate is of order \(q_{34}/\log R\) for that specific average. The source-cluster theorem itself was not newly reread for this checkpoint, so this is identification of the interface recorded in IR, not a new adoption or reproof of that theorem. None of the six read sources supplies an identity transferring the BF lower bound to that query-time law. One must not replace this \(\delta^{\rm expl}\) by \(-\partial_u\log\bar c_R\). [IR, positive exploration certificate]

Thus the reusable result is a quantitative homogeneous critical support-bridge/charged endpoint floor in the exact original compact-source experiment. A uniform macroscopic fourth-amplitude floor, LT's average mean-screen contraction, and an original native positive lower bound remain unpaid by these statements. This does not diminish the proved polynomial endpoint improvement; it specifies its normalization and law.

## 6. Reading, provenance, and roles

The three requested objects IR (77 LF), BF (321 LF), and BFR (181 LF) were read completely: **579 unique source lines**. The direct dependencies were retrieved completely and read in the following bounded ranges: FM 1–114 and 169–238 (184 LF); CB 1–40 and 103–326 (264 LF); CL 1–48, 85–234, 236–281, and 349–361 (257 LF). These total **705 targeted lines**, not full rereads of all three dependencies. The omitted mixed-charge algebra and integrated-capture proof were not certified anew. The critical allocation/propagator primary sources and the separate exploration/conditional-information papers were not freshly audited.

LT is retained exact author v1, already fully read in this agent's earlier LT independent review; this intake separately reread LF245–287 and 318–337 (63 LF) for the endpoint law and open lower-bound interface. The earlier LT vote is not counted again. This agent authored upstream ID/IHR/CT work cited elsewhere in the dependency graph and formerly reviewed LT; those roles are distinct from the present read-only peer intake. In particular CB's use of IHR is credited ancestry, not a new independent validation by its author.

All six peer Git blobs match their computed UTF-8 identities at the stated immutable pin. BFR's final canonical audit binds the exact currently read BF/CL/CB/FM SHA-256 values; its historical proof-source/preimage claims were read but those extra artifacts were not fetched or re-audited here. IR is a navigation/integration audit, not a substitute for BF's proof or the separate papers it summarizes. The companion ledger records exact identities, reading ranges, an output-truncation qualification, and the historical retained LT source. No simulation, enumeration, graph search, or mathematical program was run.

Pinned source links: [IR], [BF], [BFR], [FM], [CB], [CL]. The adopted [LT] link is verified to retain the earlier frozen mathematical body; its exact raw author identity and display-only adoption difference are recorded separately in the ledger.

[BF]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-defect/work/pair-critical-bridge-floor.md
[BFR]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-defect/msg/pair-critical-bridge-floor-review.md
[IR]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-defect/msg/endpoint-positive-exploration-integration-review.md
[FM]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-defect/work/fourth-monotone-response.md
[CB]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-defect/work/pair-current-bridge-response.md
[CL]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-defect/work/parity-charged-leg-response.md
[LT]: https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/local-thermal-and-vacancy-response.md
