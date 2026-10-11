# Complete independent review of FT1--FT26

**Unit:** Ising 3.3.10.  
**Batch:** 12, 2026-10-11 UTC.  
**Reviewer:** /root, not an author of FT1--FT26.  
**Reviewed manuscript:** [frontier-transfer-response.md](frontier-transfer-response.md),
author freeze Git blob `d79759fe7847955eada1c69cbb5a1e489947f56f`,
19327 bytes, 467 lines.  
**Verdict:** PASS for every stated finite-graph, original-mesh,
spin-record and specified fresh-mixture theorem, with their displayed
premises. This is not a proof of M0, a physical current posterior,
an averaged raw stress estimate or the original scaling-limit problem.

## 1. Read scope and independence

I read the complete 467-line frozen main text, including all proofs,
limit passages, source declarations and limitations, and the complete
70-line handoff. I reconstructed the binary martingale calculation,
the Hilbert-valued influence bound, stopping and mixture arguments.
The author sent the discovery and outline before this review; I did
not supply a mathematical step of FT1--FT26 before their freeze.
Receiving an author's proof is distinguished here from contributing
to its construction. My later growing-record extensions use FT and
are separate work; their author cannot count as an independent
reviewer of that downstream use.

For the external input I opened the exact primary version
[Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3),
read its finite graph and extended-field setup, the complete
Theorem 1.1, equation (1.3), and the adjacent corollary and remarks.
I did not reread the entire 13-page paper or independently reprove
its main inequality. The FT author's complete Section 2 reading is
reported separately in the main and screen; it is not my reading.
The downstream argument needs exactly Theorem 1.1, not a critical
mixing theorem. The arXiv version date is 28 March 2022 and the
displayed body date is 29 March 2022.

I also read the operative M1--M18 moment proof, DS24--DS30 in their
entirety, the MI opening through the finite pinning setup, and
EX25--EX28 with the fresh-sampling and signed-source discussion.
These are prior reviewed inputs. This review does not newly audit
the entirety of MI, DS or EX, or any screened peer unit.

## 2. Arbitrary previous pins and the coefficient one

The DSS substitution in FT1 is valid at each vertex. A previous pin
has infinite signed background field and zero added field; the new
vertex has zero background field and infinite positive added field.
Thus the minimum-finiteness condition is respected. The two sides
of the new pin are finite-volume conditional probabilities on
positive-probability events. Global spin symmetry in the unpinned
zero-field graph makes the unperturbed difference exactly
\(2G_\nu(x,u)\). Previously pinned coordinates have difference zero,
and the queried coordinate itself has difference two. Neither a
positive lower bound on a coupling nor a pattern-probability
denominator enters this step. Taking finite-field limits also
preserves the inequality.

For the ordered monotone coupling of the two conditional laws,
the expected coordinate discrepancy equals their mean difference.
Consequently the expected norm discrepancy of
\(\sum_xv_x\sigma_x\) is bounded by
\(2\sum_x\|v_x\|G_\nu(x,u)\). This proves FT4 for arbitrary
Lipschitz functions, including functions that are neither monotone
nor linear. One coupling is used for each actual history branch;
the proof does not posit a simultaneous coupling of every branch.
Absolute coefficient values correctly handle signed sources.

If \(p\) is the conditional probability of the next plus answer and
\(d\) the two conditional-expectation gap, the martingale increment
is \(d(1_{\{+\}}-p)\), and its conditional second moment is exactly
\(p(1-p)d^2\). The inequalities \(p(1-p)\le1/4\) and
\(|d|\le2Lh\) give \(L^2h^2\). Orthogonality of the successive
increments proves FT7--FT9 with coefficient one. The scalar field
has unconditional mean zero, so its prediction energy is the
variance appearing in this calculation. Independent spins attain
equality for the appropriate linear query; this only establishes
sharpness in the finite ferromagnetic comparison class.

The conclusion is an average squared prediction bound. It is not
an assertion that every rare pinned pattern has a small mean. FT9
correctly uses Cauchy--Schwarz against the actual square-integrable
record, rather than claiming uniformity over record-dependent
Lipschitz field tests.

## 3. Infinite volume, the original meshes and adaptivity

The passage through finite free boxes is legitimate. Correlations
of each finite downward graph are dominated by the original free
critical correlations. At a fixed mesh the scalar and Hilbert
field sums have deterministic, summable tails, uniformly over all
spin configurations. Finite spin patterns retain positive
probability in the infinite free state. Each finite pattern's
conditional expectations and moments therefore converge before
the box is removed. This supplies the finite-query inequality in
the intended infinite free Gibbs state, without exchanging a mesh
limit with a volume limit.

M0 controls attachments on exactly its given mesh set through the
integer-box argument, with the same normalization \(b_a\).
The common Hilbert envelope of DS24--DS30 is summable in the
required macroscopic box norm. Thus FT12--FT13 have
\(q_a^2|S|\), where \(q_a=a^3/|b_a|\), rather than
\(q_a^2|S|^2\). The pure-power application with
\(b_a=ca^{3-\Delta}\) and \(|S|=O(a^{-1})\) has the stated
exponents \(2\Delta-1\) and \(\Delta-1/2\). This application is
conditional on M0 and supplies no new mesh values or exponent.

For FT15 the initial independent seed reveals no information about
the original spins. A predictable next location contains no new
information beyond the previous answers and seed. Conditional on
that history, the next actual spin is governed by precisely the
pinned law used in FT1. A repeat query contributes zero martingale
increment, and can harmlessly be overcounted by a nonnegative
attachment cost. Stopping reveals no hidden information because
it is a stopping time in this same spin-only filtration.

For bounded stopping horizons the previous orthogonality proof
applies directly. Increasing horizons gives the stopped transcript
by martingale convergence. An almost surely finite stopping time
and a finite exact expected squared-attachment budget suffice;
finite \(ET\) is only a convenient sufficient bound. The maximal
constant four in FT16 is the usual squared-martingale maximal
bound. An auxiliary current, environment, or seed correlated with
unseen spins would invalidate this filtration matching, and is
explicitly excluded.

FT17 uses a fixed-radius Lipschitz cutoff of a fixed polynomial,
applies the proven estimate first, and then removes the cutoff by
uniform higher moments. This is the right order when no rate for
growing polynomial degree has been supplied. The finite field
evaluations are continuous linear maps of the DS Hilbert field.
The conclusion concerns all individually fixed Schwartz mixed
moments, with no uniformity in their number or degree asserted.

## 4. The fresh graph mixture and its retained mean term

FT19 explicitly draws the graph label first, then an independent
fresh free spin sample from that displayed graph's state. Within
one graph fiber the spin-record covariance is controlled by FT9.
The remaining fiber mean differs from the original mean and is
controlled by DS30's actual common second marginal. Their sum is
exactly the decomposition needed for FT20. Jensen or
Cauchy--Schwarz gives the displayed means of square roots and the
factor \(\sqrt2\) multiplying the downward coupling dose.

For a linear spin field every graph fiber still has mean zero.
The stronger prediction-energy statement FT22 therefore needs
only the spin-query budget. For nonlinear observables the graph
mean term cannot be removed and has correctly been kept in
FT20--FT23. Uniform moment bounds hold throughout the downward
class, so the mixture polynomial passage has the same valid
truncation argument as FT17.

EX25 is exactly the probability measure claimed here: complete
histories with their displayed masses, plus the explicit missing
mass sampled from the original free state. The record is observed
only in this newly sampled spin configuration. Its expected query
size and the mean deleted-edge count are two separate quantities.
FT25 pays both, with the fallback contribution treated correctly.
Nothing in this argument divides by a selected source mass or
relabels the mixture as a positive representation of all signed
source insertions. EX27 would prohibit the latter interpretation.

FT26 is simply the deterministic graph prediction inequality
divided by the already specified positive variance normalization.
It supplies no bound on a random earlier-graph budget and does not
resolve the screened CC checkpoint. The \(O(a^{-3})\) supremum
cost of the raw integrated stress is also retained: multiplying a
bounded-record theorem by that cost does not make it vanish.

## 5. Verdict and precise continuation

No mathematical correction was required. Every numbered FT claim
passes with its stated hypotheses. A status-only author update may
link this review; it does not change the reviewed mathematical
body. The review covers the full frozen main, not just a sample
calculation or its final formulas. No mathematical program,
simulation or old checker was rerun for this proof review.

The new useful input is a squared-attachment martingale budget for
real spin observations, and its honest transfer to an explicitly
fresh graph experiment. Turning fixed-observable control into a
statement about the whole random conditional law requires an
additional tightness and finite-net argument. Controlling a raw
stress record requires a separate cancellation or local response
estimate. Neither missing step is silently included in this PASS.

The original non-Gaussian conformal scaling-limit problem remains
OPEN, with its fixed pure normalization, full mesh limit and full
Ward/SCT requirements unchanged.
