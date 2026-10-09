# Partition identities and a target-retaining core reciprocal process

Ising 3.3.3; author /root/new_unit_intake; 2026-10-09 UTC. Author candidate requiring complete separate nonauthor review. No earlier freeze or repository object is changed.

The finite high-temperature expansion identifies DH's compensator exactly, but that identity alone supplies no critical mean bound. A consistent target-retaining erasure process gives a further actual-law result: off-core queries produce no reciprocal compensator, and newly erased source factors become common killing instead of being discarded. The remaining compensation is carried only by queried nonbridges in the retained core. Its actual critical frequency and cost are still unpaid.

## 1. What the original finite partition ratio really is

Use a finite connected loopless free graph G with homogeneous coupling J>0 and t=tanh J∈(0,1). All vertices remain when edges are deleted. Following NS/SE/AD, write
\[
\mathscr Z_H(A)=\sum_{\eta\subset E(H):\,\partial\eta=A}t^{|\eta|},
\qquad g_H(A)=\mathscr Z_H(A)/\mathscr Z_H(0).
\tag{CP1}
\]
These are parity partition sums. They are not factorial-current partition sums, which contain the additional product of cosh J. Sources use symmetric difference and are feasible precisely when each component contains an even number of source vertices.

At a queried edge e=uv, with D=H−e and γ=G_D(u,v), the vacuum recurrence gives
\[
\mathscr Z_H(0)=\mathscr Z_D(0)(1+t\gamma).
\]
A bridge has γ=0. Therefore DH's compensator after any finite actual prefix F_k satisfies the exact identity
\[
\boxed{\quad e^{C_k}=(1+t)^{n_{\rm nb}(k)}
\frac{\mathscr Z_{H_k}(0)}{\mathscr Z_G(0)}.\quad}
\tag{CP2}
\]
The count is of edges which were nonbridges when queried. No parity answer is averaged away in this pathwise identity.

For the finite cycle rank b(H)=|E(H)|−|V(H)|+#components(H), deleting a nonbridge reduces b by one, whereas deleting a bridge does not change it. Consequently
\[
n_{\rm nb}(k)=b(G)-b(H_k).
\]
With \(\widehat{\mathscr Z}_H(A)=\mathscr Z_H(A)/(1+t)^{b(H)}\), CP2 reads \(e^{C_k}=\widehat{\mathscr Z}_{H_k}(0)/\widehat{\mathscr Z}_G(0)\).

For any feasible A, \(0<\widehat{\mathscr Z}_H(A)\le1\). To see this, choose a spanning forest. For each subset of its b(H) complementary edges there is exactly one forest subset with the required remaining boundary; its weight is at most one. Summing the complementary-edge weights gives (1+t)^b(H). Equivalently the normalized source sum is the expectation of \(t^{|\eta_{\rm forest}|}\) when the complementary bits are independent Bernoulli t/(1+t). This elementary representation does not make that product-bit law the original current law.

Now apply HC's algebraic factorization at one prefix: let B be a valid core of its query component, let s_B=g_B(S_B), and let v=g_H(S) be the global nominal-source correlation. Actual one-vertex attachments and other source components give
\[
v=\chi s_B,\quad
\chi=\prod_P g_P(A_P)\in(0,1],
\]
where P runs over the actual erased pieces with their correctly projected feasible sources. The exact effective factor from HC becomes
\[
\boxed{\quad
e^{C_k}\chi
=(1+t)^{n_{\rm nb}(k)}
 \frac{\mathscr Z_B(0)\prod_P\mathscr Z_P(A_P)}
      {\mathscr Z_G(0)}
=\frac{\widehat{\mathscr Z}_B(0)
             \prod_P\widehat{\mathscr Z}_P(A_P)}
       {\widehat{\mathscr Z}_G(0)} .
\quad}
\tag{CP3}
\]
The sourced core partition cancels. The denominator and the accumulated deleted-cycle normalization remain. Bounds of one on the numerator's normalized factors do not give a uniform bound on this ratio.

These absolute normalized partitions have no infinite-volume meaning here. In finite cubic subgraphs DH's finite-energy bound gives γ≤tanh(5J), hence κ_e≥κ_*>0. Delete cycle edges until a forest remains. CP2 then implies
\[
\widehat{\mathscr Z}_G(0)\le e^{-\kappa_* b(G)}.
\tag{CP4}
\]
In growing free cubic boxes this denominator tends to zero. Thus CP3 is not a legitimate definition by dividing two unspecified infinite partition functions.

There is a safe finite-prefix form. The ratio \(\mathscr Z_{G\setminus F}(0)/\mathscr Z_G(0)\) is the vacuum parity probability that every edge in the fixed set F is even. This is not the probability that all integer multiplicities vanish. Equivalently it is the finite product of \(1/(1+t\gamma_i)\) along the deletions. Through genuine free boxes this product converges by the fixed-deletion spin-correlation limits, and the finite nonbridge statuses stabilize once their alternate-path witnesses are present. This supplies CP2's critical interpretation without an infinite partition.

## 2. Why an arbitrary final core cannot erase the compensator's history

Here is a finite calibration, not a critical cubic averaged counterexample. Take a fixed four-cycle B with vertex v_m and three other distinct vertices b,x,y. Attach to v_m a stem v_0,v_1,…,v_m. At each v_i, i<m, attach a separate cycle of a fixed length ℓ≥3, sharing only v_i. All couplings equal the same fixed J. This is a finite cactus with maximum degree at most four; it is not the full nearest-neighbor critical lattice.

Use the original marked first source {v_0,b}, vacuum second source, and targets x,y in B. Choose an admissible fixed NS ordering so v_i precedes v_{i+1} and the core source b, and at v_i a cycle edge is queried before the forward stem edge, which precedes the other cycle edge. Consider the positive-probability prefix in which both first queried cycle bits are even, followed by first-color odd/second-color even on the forward stem edge, for each i<m.

The cycle query is a nonbridge with γ=t^{ℓ−1}. The stem edge is a bridge and has the stated forced bits. After its deletion the processed cycle is a source-free path component; the next nominal source is {v_{i+1},b}. Conditional on the physical marks, the probability of this prefix under either actual P or actual Q is
\[
(1+t^\ell)^{-2m}>0.
\]
Indeed each side-cycle parity is vacuum in each color, independently of the forced stem and the unobserved core; its zero-loop choice has probability 1/(1+t^ℓ). The original mark atom also has positive mass for any positive finite source weights.

At the final prefix the entire source-bearing query component is exactly the same fixed B, with the same projected source {v_m,b}. All other source components are empty, so χ=1, while
\[
e^{C_k}\chi
=\left(\frac{1+t}{1+t^\ell}\right)^m\longrightarrow\infty .
\tag{CP5}
\]
Targets retain exactly their original core covariance throughout. Every queried edge in the prefix was off the target route and had p=q, by the already proved AD cancellation. The later query in B may carry information; its current core is independent of m.

Thus the original effective factor is not determined or bounded by the current target/core graph alone. It retains previously destroyed off-route vacuum cycles. This does not prove an original Gaussian averaged failure: mark weights, prefix probabilities and original source normalization have not been removed. No full-cubic prefix construction or H-family frequency is claimed.

## 3. A consistent target-retaining erasure process

We now work on the original P/Q laws of DH at a nonzero nonnegative summable source w, with W_0=Σw, X_w=Σwσ, original variance V=E_G X_w², and δ=−κ_4(X_w)/(2V²), without changing either NS current or its policy. Put
\[
b_0=G_G(x,y),\quad Z_k=\frac{v'_k}{cb_0v_k},\quad
\alpha=W_0^2/V,\quad c=3-2\delta.
\]
The common stop T is before target separation or at ordinary completion. All four physical marks and both preceding parity records remain in the filtration.

Precisely, P draws the original ordered pair (a,b) from π_ab=w_aw_bG_G(a,b)/V and an independent indexing pair (x,y) from π; its currents have sources (a△b,∅). Q draws the four marks with density w_aw_bw_xw_y g_G(a△b△x△y)/(cV²), changes only the first current to source a△b△x△y, and runs the unchanged nominal NS policy. Repeated physical marks are included. Write l for the expected ordinary variance loss divided by V along the original μ record, so the adopted telescope gives 0≤l≤δ. These are the proper common-stop laws, not a separation-conditioned law.

The auxiliary retained graph B_k always contains both physical targets x,y in one connected graph. Its component in the actual H_k is decomposed into B_k and finitely many actual one-vertex attachments; other connected components are kept as exterior pieces. Sources are projected onto B_k by the exact AD/RB parity rule. Initially B_0 may be G, which is always allowed, or any such target-retaining core selected from the initial observed marks.

The following consistency rule is essential.

- If the next queried edge is outside B_k, keep B_{k+1}=B_k. The actual exterior graph is still updated by the original query.
- If the edge is in B_k, read the original answer whenever k<T. From B_k−e retain its component containing x,y, and optionally erase finitely many actual one-vertex attachments not containing targets away from their attachment vertex. The resulting B_{k+1} contains both targets. Any other component is an erased exterior piece.
- Erasures use only the reached prefix and actual graph/source data. They do not expose an unread parity, change the next query, resample a current or retain a future success flag. B may depend on the indexing targets; original target sums will keep that dependence.

Thus B only shrinks. No maximal infinite block tree is required. The trivial rule B_k equal to the current target component, with no nontrivial attachment erasure, is allowed. At any finite prefix only finitely many pieces have been chosen. Exterior queries can further delete or disconnect those pieces but cannot create a connection between two retained-core vertices.

Fix a deterministic choice rule on the complete finite marked parity prefixes, with deterministic tie breaking. Their state space is countable, so the selected graphs, projected sources and next-edge classifications are measurable functions of that prefix. The rule may depend on x,y and the nominal sources but not on which of the two laws generated the same prefix. Every displayed expectation retains its actual four-mark density; no averaging over a separately resampled target-dependent core is performed.

Let A_k be the nominal first source projected onto B_k, and write
\[
s_k=g_{B_k}(A_k),\qquad
s'_k=g_{B_k}(A_k\triangle x\triangle y).
\]
Both are positive. Since the target insertion changes no exterior projected source, the same exterior correlation factor multiplies them:
\[
\boxed{\quad
v_k=\chi_ks_k,\quad v'_k=\chi_ks'_k,\qquad
Z_k=\frac{s'_k}{cb_0s_k}.
\quad}
\tag{CP6}
\]
This source-ratio cancellation is AD/RB's existing local mechanism. The new assertion below is its consistent use over the actual history.

## 4. Exact update and common erasure killing

For an exterior query the two actual first-color kernels coincide, by AD11 or ordinary component factorization. Moreover A_k is unchanged under its observed source update, not merely equal in distribution.

To verify that last statement, consider one attachment at z. Projected charge at z is its nominal charge at z plus the parity of source vertices in the attachment away from z. If a queried edge avoids z, its two endpoint toggles change that parity by an even number. If it touches z, its toggles at z and at the other endpoint cancel in the projected charge. If the query disconnects a piece, its feasible resulting source has even parity, so removing that disconnected piece changes no projected charge. Other components do not affect A_k. Therefore s,s′ and the retained graph remain fixed on an exterior query.

For a query inside B=B_k, being a nonbridge or bridge is the same in B and the actual query component: one-vertex attachments cannot provide an alternate path between different core vertices. Its vacuum endpoint correlation after deletion is likewise the core one. Put
\[
D=B-e,\quad a=g_D(A_k),\quad b=g_D(A_k\triangle uv),
\quad\gamma=G_D(u,v).
\]
On an internal nonbridge both a,b are positive, s=(a+tb)/(1+tγ), and the actual first-color probabilities under P are a/(a+tb), tb/(a+tb). This is the actual core restriction of SE3, not a restarted source prior. The analogous statement holds under Q for A_k△xy.

After the answer η, before the new erasure the nominal core correlation is a or b. Actual component/attachment factorization of D gives
\[
a_\eta=\theta_\eta s_{k+1},\qquad
a'_\eta=\theta_\eta s'_{k+1},\qquad 0<\theta_\eta\le1.
\tag{CP7}
\]
The factor is identical for the two sources because all targets remain in B_{k+1}. If the erasure choice depends on both observed answers, θ denotes that same record-dependent factor and is still at most one. The common second-color kernel is retained.

At an internal bridge before T, both targets lie on the same side and the two laws have the same forced parity η. Before erasure, the feasible correlation is s/t^η (and s′/t^η). The same θ factorization applies. The target-separating bridge is excluded by T and is never answered in this construction.

Define the retained-core compensator
\[
C^B_k=\sum_{\substack{i<k\wedge T\\
 e_i\in E(B_i),\ e_i\ {\rm nonbridge}}}
\log\frac{1+t}{1+t\gamma_i}.
\tag{CP8}
\]
It ignores exterior queries. It is not obtained by deleting an arbitrary inconvenient part of DH's compensator while leaving its old potential unchanged.

## 5. The actual-law core reciprocal theorem

Define
\[
L_k=e^{-C^B_k}/s_k,\qquad
L'_k=cb_0e^{-C^B_k}/s'_k,
\]
held fixed after T. Then
\[
\boxed{\quad
L\text{ is a nonnegative P-supermartingale},\quad
L'\text{ is a nonnegative Q-supermartingale},\quad
Z_kL'_k=L_k .
\quad}
\tag{CP9}
\]

On an internal nonbridge, remove θ from CP7 temporarily. Multiplying the P probability of answer η by the uncompounded reciprocal increment and the compensating e^-κ produces the reference Bernoulli probabilities 1/(1+t), t/(1+t), exactly as in DH. Restoring θ multiplies each branch contribution by a number at most one. Summing also over the genuine second-color conditional answer proves the P-supermartingale inequality. The identical calculation under Q uses the shifted source. On an internal bridge the factor is t^ηθ≤1. On an exterior query s,s′ and C^B are constant, so both potentials are constant exactly. Finally CP6 proves the displayed likelihood identity at every prefix.

The proof is one-step conditional on the actual complete marked history. It uses no assertion that the changing projected source has its initial distribution, and no optional sampling equality at an unbounded stop.

The initial means are the same finite quantity
\[
\alpha_B:=E_PL_0=E_QL'_0\le\alpha.
\tag{CP10}
\]
Indeed CP6 and the initial proper density give equality. Also s_0≥g_G(ab), by its actual exterior factorization, so E_P(1/s_0)≤E_P(1/G_G(ab))=W_0²/V. If B_0=G, equality holds and the original α is retained exactly. With initial erasure the initial killed reference is tilted by the actual exterior factor χ_0; it must not be called the unmodified product Gaussian-mark reference.

Thus L_kdP=L'_kdQ is a common finite killed-prefix measure of initial mass α_B. At an internal nonbridge its first-color reference bit is Bernoulli t/(1+t), its second bit keeps the genuine conditional kernel, and the post-answer erasure kills by θ. At an internal bridge the killing is t^ηθ. At an exterior query the whole original common P/Q conditional kernel is retained, rather than replaced by independent Bernoulli bits. This last distinction is essential. The reference remains different from the original Q probability.

## 6. What the partition formula becomes under consistent erasure

For finite graphs, retain every erased piece with the graph it had at its erasure time, not its later actual exterior deletions. Let \(\mathcal P_k\) be this finite list of historical pieces, including target-free components detached by internal bridges. Let n_B(k) count internal nonbridge queries.

The vacuum recurrence on each queried core and the exact vacuum factorization when pieces are erased telescope to
\[
\boxed{\quad
e^{C^B_k}=(1+t)^{n_B(k)}
\frac{\mathscr Z_{B_k}(0)\prod_{P\in\mathcal P_k}\mathscr Z_P(0)}
     {\mathscr Z_{B_0}(0)}.
\quad}
\tag{CP11}
\]
The cycle-rank identity is
\[
n_B(k)=b(B_0)-b(B_k)-\sum_{P\in\mathcal P_k}b(P),
\]
so CP11 also has the corresponding normalized-partition ratio. Merely erasing an intact one-vertex attachment produces no compensator. Later queries inside that erased attachment do not appear in CP11. Using their final, further-deleted partition sums in place of the frozen-at-erasure pieces would be false.

This is the exact removal of off-core vacuum-history growth that CP5 shows cannot follow from an arbitrary final-core substitution. It is a change in the auxiliary reciprocal process, not a change in the original current experiment. It still leaves the vacuum cost of genuine internal nonbridge queries. On a cubic subgraph,
\[
\kappa_* n_B(k)\le C^B_k\le\log(1+t)n_B(k)
\tag{CP12}
\]
by the same finite-energy bound as DH. No spatial upper bound on n_B or on an exponential of C^B is proved.

## 7. Original source-weighted cost and a bounded-clock consequence

Targets are retained inside B_k. For an internal nonbridge, the original and shifted parity kernels, response ratio and target covariance decrement are their actual core values: exterior source factors cancel equally and the vacuum target factors are one. SFN8 therefore gives
\[
s_k^2r_k^{xy}|q_k-p_k|\le\Delta_{xy,k}.
\]
Exterior queries have q=p by the preceding exact cancellation. The original prefix cancellation and the unchanged ordinary variance-loss telescope yield
\[
\boxed{\quad
E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}s_k^2|q_k-p_k|
\le l/c .
\quad}
\tag{CP13}
\]
The core now depends on the targets, so this is not RB's single target-independent core with a factorized replacement target prior. Each target's exact core remains inside the original sum. The theorem does not aggregate those target-dependent cores into one independent routed observer or pay the GS source-potential time sum.

For clarity, the clock consequence can be proved directly for the new process; its bounded-spend/Hölder mechanism is the same one used in HC. Restrict to any original predictable sector k<σ≤T with Z_k<M. Let a_k≥0 be predictable, supported on internal nonbridge queries in that sector, and let Σa_k≤A_* pathwise. For any nonnegative supermartingale L′, the remaining-budget product \((A_*-\sum_{i<k}a_i)L'_k\) gives
\[
E_Q\sum a_kL'_k\le\alpha_BA_*.
\]
Since \(e^{-C^B_k}/s_k=Z_kL'_k\), Hölder on the actual cost measure, with exponents 1/3 and 2/3, gives
\[
\boxed{\quad
E_Q\sum_{k<\sigma}
(a_ke^{-C^B_k})^{2/3}|q_k-p_k|
\le (l/c)^{1/3}(M\alpha_BA_*)^{2/3}.
\quad}
\tag{CP14}
\]
Finite history truncations followed by nonnegative convergence justify the statement without finite mean lifetime. The final observed answer causing a likelihood or retention exit remains counted; all factors in its bound are pre-query.

LB's prospective Gaussian origin clock supplies A_*≤s_clk λ_R after retaining only internal queries. P31 AC already supplies the relative-covariance clock with total 1+log(1/ρ) on its retained sector, including the final downward crossing. Those existing clocks retain their attribution. CP14 does not remove e^-C^B or the small clock weights. It also does not bound KL by dropping its entropy secant.

Compared with the old HC factor e^Cχ, the new potential is constructed with a consistent target-retaining core over time. The old and new discounted expressions are not asserted to dominate each other pointwise for every erasure: χ may be very small. The substantive new statement is that an already erased exterior query generates exactly no additional C^B, with the missing normalization accounted for as common erasure killing, not silently discarded.

## 8. Actual critical passage and the remaining geometric input

The finite calculations apply at every feasible fixed-source prefix. For the actual critical free nearest-neighbor cubic state, first fix the physical marks and a finite revealed prefix. The graph is the original lattice with finitely many edges deleted. All chosen erasures must be actual finite collections of one-vertex attachments or detached components in that graph. A piece may be infinite; only finite source sets and finitely many factors occur. The construction does not require a maximal infinite block tree.

AD Section 6 and the inherited DH/RB passage supply finite correlation ratios for these genuine pieces. Source-connecting paths and any alternate queried-edge path have finite witnesses; limiting feasible correlations are positive. Restricting an actual separation to a free box cannot create an external cross-edge. Once the finitely many source connections are present, finite factorization and kernel cancellation pass through the genuine free limits. These statements are about local correlations and finite products, not infinite \(\mathscr Z\)'s or cycle ranks.

Define the erasure rule directly on the actual constructed infinite-prefix law, as with the prior stopping flags. It may use only the observed prefix and actual known graph; no discontinuous core-choice indicator is passed through an unproved weak-limit convergence. For each fixed history its finitely chosen valid erasures have the just-proved identities. Their one-step conditional bounds prove CP9 directly in that law. Bounded-horizon supermartingale estimates and nonnegative convergence then give CP13–14. No terminal UI or no-loss claim for L,L′ is needed.

Restore the entire nonnegative summable Gaussian at each fixed real R with original π,Q,V. CP10 gives the exact finite initial mass α when B_0=G, or its explicitly smaller actual value α_B under initial erasure. Nonnegative source/query sums are allowed without finite expected lifetime. Only afterward invoke any inherited H/SQ scale relation or P31/RB lower obligation. Nothing here enlarges those lower scopes to all real scales.

The actual initial cubic lattice can be kept as B_0=G, and the entire target component may remain the only useful retained core for a long time. No probability of useful erasure is proved. A quantitative payment would require control of the internal source/core evolution, the number or spatial clock density of its internal nonbridge queries, or a direct bound on the remaining tilted cost. The original α≈R³/λ_R on the accepted scale family is not cancelled by CP9.

P31 AC already pays branch amplification through a proper-source relative-covariance clock. P31 CR separately manufactures a crossing phase and re-establishes its logarithmic KL lower obligation. CP9 does not replace either proper measure by this killed reference, and CP14 does not pay CR's remaining core or long-and-extreme tail. RB's O(δ) source/vacuum branch mismatch remains paid. The present contribution localizes a reciprocal compensator to an explicitly consistent actual target core; the remaining quantitative critical occupation is open.

## 9. Source credit, roles and execution

NS/SE supply the parity partition convention, actual two-color cylinder kernel, residual source update and bridge feasibility. AD9–12 already prove one-vertex factorization, source projection and off-route kernel equality; AD Section 6 supplies the needed finite-deletion critical passage. RB supplies the actual source/vacuum attachment factors and their adopted interfaces. DH supplies the global reciprocal compensator, original α, common killed measure and its cubic finite-energy lower rate. The new finite partition bookkeeping uses those recurrences, and the new CP9 process uses a consistent target-retaining erasure rather than claiming the local factorization anew.

AD's complete 405 LF were freshly read by immutable blob fa12bff38d243fd0cfede5c07e791f51caeae0c7 before this manuscript. SE LF1–190 and NS LF1–125 were freshly reread for their actual partition/kernel/source conventions. The exact DH/SFN/RB/P31 full readings from the immediately preceding task are retained; DH LF1–170 and the full SFN body were additionally reread during author validation. Unneeded source-review or external-primary proofs are not claimed newly read. HC is this author's preceding frozen manuscript, whose separate root review completed while this candidate was being prepared. CP13–14 are proved explicitly here; the bounded-spend mechanism retains its HC attribution and is not claimed anew.

Root supplied the research direction and source/limit boundaries, and received progress formulas; root supplied none of CP1–14's derivation. All new derivations and the finite cactus calibration are author-side work of /root/new_unit_intake. No other researcher is being counted as an independent reviewer at this stage. The separate later review must check the dynamic source projection, erasure factors common to S and S△xy, exterior transitions, target-dependent summation and genuine critical limits.

No mathematical program, symbolic calculation, enumeration, simulation or numerical scan was used. Metadata operations only fetched exact source bytes, copied existing files and formed identity records. No existing frozen source, repository path or remote ref was modified. No actual-cubic averaged counterexample, positive uniform fourth-deficit floor, or completed non-Gaussian conformal scaling limit is claimed.
