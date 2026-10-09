# Independent review: observation-subtree source reduction on cactus graphs

Ising 3.3.5. Reviewer: /root/unicycle_review29. Date: 2026-10-09 UTC. Complete independent nonauthor, nonblind mathematical review of the frozen development-cache-31 manuscript.

## 1. Verdict and exact frozen object

**PASS for CA1–CA34 and all intervening and unnumbered mathematical arguments in the specified author body. No mandatory amendment was found.** The theorem uses the stated observation-subtree port condition and the original source/rate adaptation. Its complete actual posterior tensor bound has no factor depending on the number of cycles. The original three-dimensional non-Gaussian conformal full scaling-limit problem remains OPEN.

Reviewed manuscript: [cactus-source-reduction.md](cactus-source-reduction.md).

| Frozen object | UTF-8 bytes / literal LF | SHA256 | Git blob |
|---|---:|---|---|
| Author main | 25641 / 413 | 359d4dcfe3a229dd4d1bec2e45c00d3ca099242ae7396c57093548bd3eb935fa | 5fc30b31bf8891e5d46d31cc6d03dfef65c094da |
| Author source ledger | 16926 / 355 | f2530322816e8e88f10249f1f4caaa23d525768b4f0c6ebf491b86f747cf0e08 | b5839170b380fe767597048a0dac189f814e5535 |
| Author freeze | 4167 / 70 | a522652ca63a3e6d63a42b8cb031e41bb537efb9b7c0cc74d862fe4580719d5b | ad924b6c25b5a079fe51a18097505889b6a90939 |

The scratch names are batch31-cactus-source-reduction.md, batch31-cactus-source-reduction.source.json, and batch31-cactus-source-reduction.freeze.json. I freshly read the main in complete ranges LF 1–150, 151–290, and 291–413, and read the entire source ledger and freeze. All returned chunks were untruncated. Exact source identities and control bytes were checked separately from the mathematical reasoning.

Root and /root/scale_review24 are substantive authors. I supplied no cactus construction, development, or amendment and changed none of their files. I reviewed the already frozen manuscript after assignment, so this is a nonauthor review. The assignment disclosed the route and targets, making it nonblind. My preceding complete independent UR review is historical input review, not a second UR vote or a substitute for checking the new global cactus argument.

## 2. Model, observation condition, and precise conclusion: CA1–CA6

The physical graph is finite, connected, and simple, with every nontrivial block either a bridge or a simple cycle of length at least three. The one-vertex graph is explicitly included. Couplings are finite and nonnegative, initial fields are zero, and zero-coupling edges remain in the topological block decomposition. Thus \(r_e=\tanh J_e\in[0,1)\); no strictly positive lower transmission bound is assumed.

The original finite deterministic vectors \(w,q\) are nonnegative and satisfy
\[
 X_w=\sum_xw_x\sigma_x,\qquad
 F_x=E_0[X_w\sigma_x],\qquad
 q_xF_x\le w_x.
\]
All source and covariance quantities refer to the full original graph. Observations have exactly one original coordinate per positive-rate physical vertex, with independent standard Gaussian noise. The observable source \(a\) is any deterministic \(0\le a\le w\), without changing the spin prior or observation experiment.

For nonempty \(O=\{q>0\}\), the minimal subtree of the block–vertex incidence tree spanning \(O\) defines the retained physical set \(R\). The hypothesis is that each retained cycle block has at most three retained physical ports. The result is
\[
 E\mathcal T_{H,q}(h(Y(u));a)
 \le(1+6\sqrt u)^2\mathcal T_{H,q}(0;w)
 \qquad(0\le u<\infty).
\]
The entire ordered triple tensor is included, with repeated labels. No spectral bound or small-strength assumption is imposed on this tensor theorem. When \(V_w>0\), both sides are divided by the original \(6V_w\). A zero source variance is not used as a denominator.

The sole quantitative input is the fixed tree theorem TP5, with its already stated finite TP26–TP30 response consequences. I freshly reread TP LF 1–75 and 306–375, containing these interfaces and the zero-source/single-vertex qualifications. The earlier complete TP main and review readings are recorded as historical, with their identities reverified. No new quantitative assertion is taken from a later report.

## 3. The incidence tree and its minimal observation subtree

Distinct cactus blocks meet only at separating physical vertices. Their usual block-cut incidence graph is a tree; inserting the nonseparating physical vertices as additional leaves gives the author's block–vertex incidence tree \(\mathfrak B\). Equivalently, an incidence cycle would give a route between different blocks avoiding their alleged separating vertices, contradicting the stated block decomposition. Zero couplings do not alter this topological fact.

The minimal connected subtree spanning a nonempty finite set of vertices in a tree is uniquely the union of their connecting paths. If there are at least two observed vertices, every leaf of that subtree must be observed, since an unobserved leaf could be removed while preserving the required connection. A block node is not an observation, so every retained block has degree at least two.

If both endpoints of an incidence edge belong to this connected subtree, its unique path is that edge, which is therefore also retained. Thus
\[
 P_b=V(b)\cap R,\qquad d_b=|P_b|
   =\deg_{\mathfrak B_O}(b).
\]
A bridge block has only two physical incident vertices, so a retained bridge has exactly two ports. A retained cycle under CA2 has exactly two or three ports. If \(O\) is a singleton, the subtree is precisely that physical vertex, with no block nodes. These facts justify every local replacement type used later.

## 4. The two attachment types and the global separator coefficient: CA7–CA8

Every component outside a connected subtree of a tree has exactly one attachment node in that subtree. Two distinct attachments, or two different connecting incidences to the same attachment, would create a cycle. The unique nearest-subtree projection of each eliminated physical vertex is consequently well-defined.

If the attachment is a retained physical vertex \(v\), deleting \(v\) separates the whole outside component from the remaining retained set. Its physical graph may contain arbitrarily many unobserved cycles, but it has only the one boundary spin.

If the attachment is a retained block \(b\), the connecting incidence is \(v-b\), where \(v\) is a non-port physical vertex of that block. Removing the block node leaves an incidence component containing \(x,v\) and no retained physical vertex: any retained vertex there would force the path through \(v\) into the observation subtree. The corresponding physical component away from block \(b\) attaches to that block only at \(v\). A second physical attachment would contradict the incidence-tree structure. A retained bridge has no non-port vertex, so this second case occurs only for a retained cycle. The case \(x=v\) is included.

For any zero-field branch attached through \(v\), its conditional partition sums for the two values of \(\sigma_v\) are equal by flipping all spins in that branch and the boundary value. Hence integrating the branch introduces only a spin-independent factor at \(v\). Its conditional mean is odd as a function of the binary boundary:
\[
 E[\sigma_x\mid\sigma_v]=\gamma_{xv}\sigma_v.
\]
The branch conditional law is unaffected by the rest of the graph once \(\sigma_v\) is fixed. Multiplying by \(\sigma_v\) and averaging in the original full graph gives \(\gamma_{xv}=G(x,v)\). The correlation is nonnegative by the finite ferromagnetic edge expansion and at most one by the spin bound. This identification is valid even when the branch has many cycles or a correlation vanishes.

Conditional independence at the separating spin then yields exactly the two cases in CA8. For attachment to a block, one first conditions on the non-port spin \(\sigma_v\), then uses the tower property to average it given \(\sigma_R\). There is no commutation assumption about a sequence of local source replacements. Every original source index is classified once by the global incidence-tree projection.

## 5. Arc conditioning and the positive source map: CA9–CA12

After integrating outside branches at their boundary spins, a retained cycle keeps only its original cycle interactions and fixed port spins. A non-port cycle vertex lies strictly inside a unique arc between consecutive ports. All other interactions can affect that arc only through its two fixed endpoints.

Writing its two subarc products as \(L,R'\), multiplication of the binary edge kernels gives
\[
 E[\sigma_v\mid\sigma_R]
 =\frac{L\sigma_p+R'\sigma_s}{1+LR'\sigma_p\sigma_s}
 =\alpha\sigma_p+\beta\sigma_s,
\]
with
\[
 \alpha=\frac{L(1-(R')^2)}{1-L^2(R')^2},\qquad
 \beta=\frac{R'(1-L^2)}{1-L^2(R')^2}.
\]
Both subarcs contain edges, so \(LR'<1\). Thus the denominator is positive even with zero transmissions. Both coefficients are nonnegative, and
\[
 \alpha+\beta=\frac{L+R'}{1+LR'}\le1,
\]
because \((1-L)(1-R')\ge0\). Other retained blocks meet this cycle only through ports already fixed by conditioning. They do not introduce additional internal fields into this calculation.

For a retained source index, the column of \(P\) is its own coordinate vector. For an outside component attached at a retained physical vertex, it is \(G(x,v)e_v\). For attachment at a retained cycle through a non-port vertex, it is \(G(x,v)(\alpha e_p+\beta e_s)\). These are exactly the three columns in CA11.

Every column is nonnegative and has total mass at most one. It follows by summing these columns that
\[
 E_0[X_a\mid\sigma_R]=X_{Pa}
\]
for every deterministic real source \(a\). The order conclusions use \(0\le a\le w\):
\[
 0\le Pa\le Pw,\qquad (Pw)_i\ge w_i\quad(i\in R).
\]
The latter inequality uses the identity column at the retained vertex itself, with every additional contribution nonnegative. Total coefficient mass cannot increase for nonnegative sources, since each original coefficient multiplies one column of mass at most one. No eliminated source is counted twice.

The map depends on the graph, couplings, and observation support. It does not depend on source coefficients, positive rate values within that support, strength, or realized output. Entire unobserved subcacti enter through a single separating-spin correlation rather than one quantitative inequality per cycle.

## 6. Boundary weights and why shared spins cause no gap: CA13

Condition on all spins in \(R\). The outside components attached at retained physical vertices sum to spin-independent factors. For those attached at retained blocks, first sum their physical spins except the non-port cycle attachment spin; this again leaves a spin-independent factor. The remaining variables to eliminate are the non-port vertices of each retained cycle.

Different retained blocks cannot share one of these eliminated vertices. A physical vertex incident to two retained block nodes lies on their connecting path in \(\mathfrak B_O\), hence belongs to \(R\). Therefore the remaining internal sums are disjoint across retained blocks. Performing them gives
\[
 \mu_0(\sigma_R)=\frac1{Z_R}\prod_{b\ {\rm retained}}\Psi_b(\sigma_{P_b}).
\]
This is a factorization of unnormalized boundary weights with one global normalization. It is not a product of independently normalized block marginals, and it makes no assertion of unconditional independence across blocks sharing a retained spin.

For a singleton retained set the product is empty, and integrating its entire complement gives a spin-independent weight. The resulting spin is fair. These observations verify CA13 for every observation-subtree shape.

## 7. Each two- or three-port boundary weight has a finite tree replacement: CA14–CA19

A two-port cycle has two nonempty arcs with transmissions \(r_1,r_2<1\). Its boundary factors combine as
\[
 (1+r_1\sigma_p\sigma_s)(1+r_2\sigma_p\sigma_s)
 =(1+r_1r_2)\left(1+\frac{r_1+r_2}{1+r_1r_2}\sigma_p\sigma_s\right).
\]
The effective transmission is nonnegative and strictly below one because
\[
 1+r_1r_2-r_1-r_2=(1-r_1)(1-r_2)>0.
\]
Hence CA14 gives one finite ferromagnetic edge, including when either or both arc products vanish.

A three-port cycle gives three arc factors, hence a triangle boundary weight. If any arc transmission is zero, its factor is constant and the other two edges form a tree on the ports; zero couplings among those remaining edges are allowed.

In the nonzero case, the isolated triangle correlations are the values in CA15. They are explicitly the correlations of this local boundary law, not an assumed marginal correlation formula inside an arbitrary environment. Re-expansion gives
\[
 (s+pt)(1+pst)-(p+st)(t+ps)
 =s(1-p^2)(1-t^2)>0.
\]
The cyclic versions imply \(0<\eta_i<1\) for all three transmissions in CA16. Each added star coupling is therefore finite. Arbitrarily large finite values need no uniform coupling bound because TP5 is already uniform over finite couplings.

The fair-center sum in CA18 has exactly the three required pair coefficients. Global spin flip removes every odd Fourier coefficient on three binary spins, so constant and pair coefficients determine the full local law. Equality of these isolated normalized laws means that their unnormalized boundary weights differ by one positive constant independent of the port spins. This is exactly sufficient to replace a factor inside CA13, even when several such factors share physical spins. The product of those constants is absorbed into the single global normalization and is not a budget loss.

Each center is new and specific to one block. Its source coefficient and observation rate are zero; its posterior mean may be nonzero. Extending \(P\) by zero center rows preserves every positivity, mass, and identity property already proved.

## 8. The global replacement is one tree: CA20–CA21

Every retained block is replaced by a connected tree on the same ports, perhaps with its own new center. Paths in the original incidence subtree therefore become connections in the replaced graph, proving connectedness.

Different blocks share at most one physical vertex. They cannot contribute duplicate edges between the same two ports, and distinct added centers introduce no duplicate vertices or edges. No replacement creates a loop. The assembled graph is therefore simple.

Let \(n_B\) be the number of retained blocks and \(n_Z\) the number of added centers. The incidence subtree has \(|R|+n_B\) nodes, so
\[
 \sum_b d_b=|R|+n_B-1.
\]
A retained bridge or two-port replacement has \(d_b-1=1\) edge. A zero-transmission three-port path has \(d_b-1=2\) edges. A three-port star has \(d_b-1+1=3\) edges, the extra one matching its one new center. Thus
\[
 |E(\widehat T)|=\sum_b(d_b-1)+n_Z
                =|R|+n_Z-1.
\]
The connected simple graph has exactly one fewer edge than vertices, proving it is a tree. For the singleton observation subtree it is the one-vertex tree. Coupling zeros affect probabilities but not this edge count.

Replacing every boundary factor by its proportional tree factor, summing the distinct new centers, and using CA13 gives equality of the entire retained physical joint law in CA21. No approximation, error summation, or multiplication of per-cycle inequalities has occurred.

## 9. Cumulants, actual outputs, source adaptation, and one TP application: CA22–CA26

For any finite field supported in \(R\), the likelihood depends only on retained spins. It leaves the conditional distribution of eliminated original spins given \(\sigma_R\) unchanged. CA12 therefore remains the valid conditional-source map under such a tilt, and CA21 ensures that the two retained-spin tilted laws agree.

Consequently every moment containing one occurrence of \(X_a\) and a product of retained spins equals the corresponding moment with \(X_{Pa}\) on the tree. Moments without the source also agree. Every term in the fourth-cumulant partition formula contains only one source slot, proving CA22. Repeated observed labels, and overlap between a source spin and an observed label, cause no exception. Multiple separate source slots are not being identified.

One may construct both full priors by first sampling the same retained-spin vector, then sampling the original eliminated spins and the tree centers conditionally on it, and finally adding common independent Gaussian or Brownian noise. Only original observed coordinates occur in the record. The actual output law is identical, and the Brownian records can agree at every time. Thus the fixed-field equality is integrated against precisely the same signal-plus-noise law, not a substituted distribution of external fields.

For \(W=Pw\), the one-source identity at zero field gives \(\widehat F_i(W)=F_i\) for every \(i\in R\). Original adaptation and the identity columns imply
\[
 \widehat q_i\widehat F_i(W)=q_iF_i\le w_i\le W_i.
\]
At an added center the inequality is \(0\le0\), with no condition on the center's posterior mean. The transformed subordinate source satisfies \(0\le Pa\le W\), and no adaptation of \(Pa\) itself is required.

All nonzero tensor weights have their indices in \(O\subset R\). Every ordered term, including repeated labels, therefore has the exact initial and actual-output identities in CA25. The resulting graph is one finite tree satisfying TP2. Applying TP5 once to this whole tree proves CA5 with exactly \((1+6\sqrt u)^2\). Neither the number of blocks nor the number of added centers changes this constant.

The folded variance is the variance of the original conditional expectation:
\[
 \widehat V_W=E\bigl(E[X_w\mid\sigma_R]\bigr)^2\le V_w.
\]
The proof correctly uses the unnormalized tensor identities before dividing by the original \(6V_w\). It never substitutes the smaller folded variance as the original denominator. Nonnegative correlations and diagonal terms give \(V_w\ge\sum_xw_x^2\), so \(V_w=0\) forces \(w=a=0\). Similarly \(\widehat V_W=0\) forces \(W=0\). A positive original variance with zero conditional source is handled without a quotient \(0/0\).

If \(O\) is empty, all weighted tensors are zero and no projection or tree construction is needed. If \(O\) is a singleton, the constructed one-vertex tree already supplies the argument. The source may be supported entirely away from observations, rates may vanish, and zero couplings may disconnect the probability law while leaving the topology connected. None of these cases introduces a division by a vanishing correlation.

## 10. The unchanged PM source and both response conversions: CA27–CA33

Assume the additional response conditions \(V_w>0\), \(\rho\le1\), and strength strictly below one. On \(O\), the original \(A\) uses retained two-spin moments and \(f\) uses one source occurrence. CA21 and CA24 therefore preserve \(A,f,\rho\), and \(b_T=(I+TA)^{-1}f\) exactly.

The deterministic calibration follows from
\[
 (Af)_i=\sqrt{q_i}\sum_{j\in O}G(i,j)q_jF_j
       \le\sqrt{q_i}\sum_{j\in O}G(i,j)w_j
       \le f_i.
\]
All entries are nonnegative. Since \(T\rho<1\), the grouped Neumann series converges and yields \(b_T\ge0\); the resolvent equation yields \(f-b_T=TAb_T\ge0\). Thus
\[
 0\le\sqrt{q_i}(b_T)_i\le q_iF_i\le w_i.
\]
This verifies the coefficient interval in CA28. The effective source is deterministic, with unobserved coefficients unchanged, and meets the subordinate-source hypothesis of CA5.

The correction to \(w\) is supported on \(O\), where \(P\) is the identity. Hence
\[
 Pa(T,u)=W-(T-u)\sum_{i\in O}(b_T)_i\sqrt{q_i}e_i,
\]
which is exactly the reduced tree's fixed-terminal PM source with the original resolvent, support, and rates.

In the common Brownian record the endpoint is sufficient: subtracting its linear interpolation leaves a Brownian bridge independent of the spin and endpoint. Conditional source means and the relevant one-source covariances agree under the two experiments. The linear coefficient remains optimal because
\[
 E[H_TH_T^{\mathsf T}]=T(I+TA),\qquad E[X_wH_T]=Tf.
\]
Therefore the original nonlinear residual agrees with the tree residual as in CA30. This equality depends on the posterior source projection, not on equality of unconditioned source variances.

CA31 is an application of CA5 to each deterministic effective source. Integrating against \(3u^2/T^3\) gives
\[
 \frac3{T^3}\int_0^T u^2(1+12\sqrt u+36u)\,du
 =1+\frac{72}{7}\sqrt T+27T.
\]
All finite-model conditional cumulants are bounded on finite intervals, so this time integration and its actual-law interpretation are valid without an additional interchange of limits.

TP29 and TP30 apply to the exact final tree with the preserved \(\rho\). When \(\widehat V_W>0\), multiply their normalized bounds by \(t^3\widehat V_W\), use
\[
 \widehat V_WJ_{3,\widehat T}
 =\frac{\mathcal T_{H,q}(0;w)}6,
\]
and then divide by \(t^3V_w\). This gives precisely both constants in CA33. If \(\widehat V_W=0\), then \(W=0\), the conditional source mean and \(f,b_T\) vanish, and \(N_H=0\). For an empty original record the same zero response follows directly from \(E[X_w]=0\) and the empty linear predictor, without defining \(P\). No general mixed-field covariance theorem on a cactus is needed; the fixed conversions are used on the reduced tree.

## 11. Rate heredity, examples, and limitations: CA34 and the unnumbered conclusions

If \(0\le q'\le q\), original adaptation persists with the same \(F,w\), and \(O'\subseteq O\). For nonempty \(O'\), every connecting path of its observations already lies in \(\mathfrak B_O\). Hence
\[
 \mathfrak B_{O'}\subseteq\mathfrak B_O,
\]
and the degree of a retained block cannot increase. This proves CA34 and preserves the port condition. The positive source projection may change when the support shrinks; the theorem then applies to the new projection with the same original source and variance, as stated.

A triangle block has at most three physical vertices, so every triangle cactus satisfies the condition for every observation set, irrespective of the number of blocks. For at most three observed physical vertices, each component adjacent to a retained block in the minimal subtree must contain an observation; otherwise that component could be pruned. These components are disjoint, so their number, the block degree, cannot exceed \(|O|\). This verifies the second automatic class. Arbitrary-length cycle blocks are allowed when their retained degree is at most three, and removed branches may contain arbitrarily many cycles and source mass.

The condition is sufficient, not necessary. In particular, topological zero-coupling edges are retained in its definition; failing the condition is not claimed to disprove a budget. A fully observed positive four-cycle has four ports and falls outside CA2. I freshly reread UR LF 454–518 for the stated method boundary, including UR44–UR47. The equal-coupling example obstructs exact binary latent-tree representation through the four-terminal correlation condition; it supplies no actual posterior-tensor counterexample.

The cactus hypothesis is also essential to the present proof. An arbitrary block with several independent cycles need not make an internal spin condition only on two consecutive boundary spins. Merely having a small observed boundary does not provide the arc separation or positive linear source map proved here. No original cubic-lattice claim follows.

All estimates concern one fixed finite graph and its actual finite experiment. There is no infinite-volume or observation-exhaustion passage, original scale-dependent rate normalization, positive limiting non-Gaussian amplitude, full-real-mesh uniqueness, or conformal-covariance theorem.

## 12. Fresh and historical sources are distinguished

| Object | Fresh reading in this CA review | Relevant historical reading |
|---|---|---|
| CA main | LF 1–150, 151–290, 291–413; complete | None used in place of current reading. |
| CA author source ledger | LF 1–355; complete | None. |
| CA author freeze | LF 1–70; complete | None. |
| TP main | LF 1–75 and 306–375; partial, complete returned ranges | Full LF 1–398 in my preceding UR review. |
| UR main | LF 454–518; partial, complete returned range | Full LF 1–539 and complete independent UR review in my preceding task. |
| TP independent review and freeze | Metadata identities reverified; no fresh body read | Full 421 LF review and 64 LF freeze read in my UR task. |
| UR author source and freeze | Metadata identities reverified; no fresh body read | Full 314 LF and 153 LF read in my UR task. |
| My UR review and its source ledger | Metadata identities reverified; no fresh whole-body read | Final full 321 LF and 506 LF readback before that delivery. |
| PM/PP main | Metadata identity reverified; no fresh body read | LF 1–328 and 661–807 read in my UR task. |
| TM main | Metadata identity reverified; no fresh body read | LF 1–157 read in my UR task. |
| Root AGENTS.md | Metadata identity reverified; no fresh body read | Full LF 1–31 read at the beginning of my UR review; instructions remain applicable. |

The quantitative TP main is 19896 bytes / 398 LF, SHA256 571617eafbd08c80750dae1428377a02019879ca523df2a1b1682f8cea313d8e, Git blob d57c59a75bd25a7cafaad877de2eec5f21ea85ad. The UR main is 33153 bytes / 539 LF, SHA256 35ac48ddedff2823f9ac56579ea2d7c6efe814e50c12ac4f713d5336872ebdd8, Git blob ec9163cb2a2863d9f61f79bc034c14acaa52fc2a.

My historical UR review has 31193 bytes / 321 LF, SHA256 8a3958f00b0ac3fe3debe3a679837271a7cf6d8cc5529f488850981dee0ec1bb, Git blob c5fde5eb813c6306759e11df0e0d297dbcfab590. Its source ledger has 19058 bytes / 506 LF, SHA256 0b1212a608660ba93d579bc692711a48a963444e022ac944086e5a51cc5f613d, Git blob 34e1de3149332f191e42da6e0bbf2f2ec455648e. That is one previously completed UR review, not a new vote produced by this CA task.

The CA author ledger's peer-intake discussion was read as an attributed provenance and scope record. I did not fetch or read the peer CY main/review, their old Defect or peer336 ancestors, the source supplement, or the new peer336 B13 body in this task. None is a premise of the cactus proof. No peer-current result or broader initial-monotonicity theorem is newly certified by this review, and no priority claim is made.

No new primary paper, original-problem body, full TM/PM body, TP review companion source JSON, or external theorem ancestry was read or adopted. The developing root CV/TP report consequence is not used. The TP publication commit reported in the author ledger remains a parent-reported receipt; this review checks the exact frozen local bytes and interfaces, not current remote main or publication state. All units have equal standing as sources.

## 13. Execution and final disposition

Mathematical required corrections: none. Failure or counterexample against the stated CA assertions: none. The proof's nontrivial new global steps were checked independently: unique outside attachments, positive full-graph source projection, the product of boundary weights, simultaneous finite tree assembly, and the single application of TP. Source checks and historical input reviews are not additional mathematical review votes.

All reasoning was analytic. Mathematical programs, enumeration, simulation, numerical experiments, symbolic proof checkers, and legacy checker replays: zero. Python was used only through uv run for text/JSON and exact metadata identities. AGENTS2.md was not read. Only the two authorized new batch31 independent-review scratch artifacts are written. No author file, previous review, repository file, other unit, or remote state is modified by this task.

The final handoff reports the completed whole-body readback and exact identities of this review and its source ledger. The source ledger binds all required frozen inputs and this review without containing its own identity.

**Final verdict: PASS for the exact CA1–CA34 manuscript and accompanying arguments at the identity in Section 1. The accepted result is the stated finite cactus observation-subtree budget and its restricted response consequences. The original three-dimensional non-Gaussian conformal full scaling-limit problem remains OPEN.**
