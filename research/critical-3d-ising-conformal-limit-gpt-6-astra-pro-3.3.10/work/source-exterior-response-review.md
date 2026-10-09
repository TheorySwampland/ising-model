# Review of the source-completing exterior response

**Unit:** Ising 3.3.10.  
**Batch:** 11, 2026-10-09.  
**Reviewer:** /root, Lacia; not the EX author.  
**Reviewed manuscript:** [source-exterior-response.md](source-exterior-response.md).  
**Frozen proof blob:** 047a5ca36107e37e58247c174918bc12354d7472,
27,590 bytes, 664 lines, EX1–EX28.  
**Verdict:** PASS for the stated finite identities, fixed-mesh limits,
truncation estimate and auxiliary field comparison. The actual critical
query-length, signed local-record and raw-stress estimates remain open.

## 1. Scope of the independent reconstruction

The reviewer read the complete 664-line frozen manuscript and rebuilt
the cylinder conditional law, source-completion algorithm, full local
tensor transfer, thermodynamic truncation and field-mixture argument.
The checks below are analytic, including all parity and normalization
cases. No numerical checker was run.

The reviewer had discussed the prospective complete-source construction
with the author and warned that a sourced graph measure cannot simply
be called the signed source-inserted spin law. This coordination preceded
the manuscript and is disclosed; this is a complete nonauthor proof
review, not a blind review.

The required AGENTS.md, ENTRY.md, input/problem.md and input/README.md
were read completely at baseline
3f4424e14234e47fa5fc8c49252d5959a7e515cd.
No other unit or AGENTS2.md was used in this review.

Adopted unchanged owned input was checked at its actual equation:

- [CF](current-fusion-response.md), current batch reread of the complete
  bounded-parity tensor section and four-bond removal argument,
  CF14–CF21. CF was already reviewed and published in batch 10.
- [DS](deletion-stability-response.md), current batch reread of
  DS22–DS30, including the entire fixed Hilbert-space construction.
  The reviewer authored DS and reconstructed its finite coloring
  argument before its independent batch-10 review.
- [WM](ward-matching-response.md), current batch reread of WM4–WM14:
  the original-mesh box bound, actual vertex/plaquette definitions,
  off-diagonal multiplicity, vacuum mean and connected split.

The exact distinct-edge factorial identity is proved afresh in EX13
and checked below. The Peccot backbone reference is background for
classical provenance; none of its external theorems is needed for this
review's proof. No claim of a new full review of that source is made.

## 2. History cylinder and residual source

Fix a finite free graph and a deterministic query rule. If two parity
configurations agree with a particular history on its queried edges,
induction over the rule gives the same next edge and the same stopping
decision. Thus the event is exactly the specified cylinder, even though
the query set was chosen adaptively.

For a recorded pattern \(k\subset K\), the decomposition
\(\eta=k\cup\zeta\) with disjoint edge sets has
\[
 \partial\zeta=B\triangle\partial k,\qquad
 t^{|\eta|}=t^{|k|}t^{|\zeta|}.
\]
This proves both the probability and residual law in EX3. A queried
zero contributes no factor \(1-t\). Its exclusion from the residual
edge set is nevertheless necessary: restoring such an edge would
change the residual partition function.

The next-edge partition function splits into the edge-absent term
and \(t\) times the source-toggled edge-present term. Hence EX4 keeps
the correct denominator when one alternative is impossible. A history
of zero probability is excluded, rather than assigned a conditional
probability through a zero denominator.

**Conclusion:** source completion, not merely following an arbitrary
geometric path, is the exact criterion for a vacuum residual law.

## 3. Complete plaquette table and the conditional direction bias

The four-cycle has an internal boundary of even cardinality. For any
fixed boundary there are exactly two internal parity graphs, differing
by the complete cycle:

| Boundary | Internal weights |
|---|---|
| Empty | \(1,t^4\) |
| Adjacent pair | \(t,t^3\) |
| Opposite pair | \(t^2,t^2\) |
| Four corners | \(t^2,t^2\) |

This accounts for all eight even boundary sets and all sixteen edge
patterns, without an enumeration script. The exterior source is
exactly \(B\triangle S\), including physical sources at a corner.
Summing each internal class proves EX6.

Both shear-active classes have internal weight \(2t^2\). Dividing
their difference by their sum cancels this common factor and gives
EX7. This cancellation is conditional on being in their union; it
does not assert that the probability of that union is constant when
the internal coupling is varied.

The overall shear normalization also checks:
\[
 2\kappa_\beta t^2
   =\frac{\beta}{2}(1-t^2)^2
   =\frac{\beta}{2}(\cosh\beta)^{-4}.
\]
The conversion of four deleted HT edge factors back to the spin
partition function contributes the inverse power, yielding precisely
CF21's \(\beta/2\) divided by the four-edge restoration partition
ratio. No tensor-wide scalar is inferred from this one component.

## 4. Source completion really terminates on a finite NN graph

After every query, the boundary of the unrevealed odd graph is the
current residual source set. At an active residual source its
unrevealed odd degree is odd and therefore positive. Searching its
incident unqueried edges must find an odd edge.

An odd edge moves the active source to its other endpoint, or removes
two residual sources when that endpoint was already a source.
Previously visited vertices cause no failure: the invariant concerns
the unrevealed edges, not a vertex-simple path.

Every move consumes a fresh odd edge. A finite graph cannot support
infinitely many such moves; failure to terminate would require one
more move by the same invariant. This proves termination and
\(\partial k_h=B\).

Each move queries at most six edges, including all unsuccessful
zero-parity queries before its successful odd query. Thus
\[
 L_h\le |K_h|\le 6L_h.
\]
There is no uncounted final inspection after completion. When
\(B=\varnothing\), the rule stops immediately, giving the empty
history and no artificial vacuum exploration.

Terminal histories form a disjoint complete partition in the finite
box. Applying the already proved cylinder formula gives EX11 and
EX12 with their full normalizers. The integer-current lift is also
correct: conditional on parity, distinct counts are independent
parity-conditioned Poisson weights. Zero parity allows positive even
counts; every queried edge is still deleted from the new graph.

## 5. The tensor transfer preserves the actual observable

For distinct edges \(S\), subtracting one from each positive current
count gives
\[
 \left(\prod_e\frac{\beta^{n_e}}{n_e!}\right)
             \prod_{e\in S}\frac{n_e}{\beta}
       =\prod_e\frac{\beta^{n_e-1_S(e)}}{(n_e-1_S(e))!}.
\]
The boundary changes by \(\partial S\). Division by the sourced
partition function proves EX13, including cycles and overlaps of
spin endpoints.

Conditioning a fixed edge polynomial on a complete history leaves
the queried factors as their scalar \(t_0\) or \(t_1\). The remaining
distinct-edge factors are averaged under the vacuum law and become
ordinary spin bonds by the same factorial identity. This proves EX15.
It is not necessary, and would be incorrect, to introduce a joint
spin/parity probability with conditional spin-bond mean \(t_1>1\).

For the two paths in a plaquette,
\[
 (\tau_a-\tau_d)(\tau_b-\tau_c)
    =2(\sigma_1\sigma_2-\sigma_0\sigma_3).
\]
The factor \(\beta/4\) in EX16 is therefore correct. The diagonal
formula in EX17 is exactly the trace subtraction of WM9 at the
same vertex. Its sum over \(i\) remains zero after every history.
The contraction retains factor two for \(i<j\), the physical
plaquette midpoint and the absence of an \(a^3\) prefactor.

Distinct edge-polynomial representatives of the same spin function
need not coincide for a fixed history. EX18 correctly asserts
equality only after the complete weighted average. This matters for
any later source insertion: a path chosen after observing the
history is not justified by this calculation.

## 6. Query hitting, the free limit and the missing-mass error

Untouched component neighborhoods give identical original and
recorded local tensors. Every touched term is uniformly bounded
because all edge records have modulus at most \(\coth\beta\).
This proves the first EX20 estimate pointwise.

The component incidence count is exact: an NN edge belongs to two
vertex stars, each with three diagonal component indices, and four
coordinate plaquettes, each with off-diagonal weight two. Thus
\(2\cdot3+4\cdot2=14\) is a valid bound in the second EX20 estimate.
EX21 then keeps the actual sourced history probability.

The HT/spin conversion in EX22 has the stated sign and power:
\[
 \mu_\Lambda e^{-\beta\sum_{K}\tau_e}
  =(\cosh\beta)^{-|K|}
       \frac{Z_\varnothing(E_\Lambda\setminus K)}
            {Z_\varnothing(E_\Lambda)}.
\]
Multiplying by \(t^{L_h}(\cosh\beta)^{|K_h|}/G_{B,\Lambda}\)
gives the history weight exactly. All numerator observables are
bounded and local at fixed history. Toggling a fixed finite edge set
of boundary \(B\) gives \(G_{B,\Lambda}\ge t^{|S_B|}>0\), uniformly
over sufficiently large boxes.

There are finitely many histories with at most \(N\) queries: their
edges lie in a finite graph neighborhood of the finite source set.
Their probabilities therefore have a finite-sum limit. The missing
mass \(q_{B,N}\) is allowed to remain positive; no interchange with
an infinite connection event is hidden.

On the incomplete sector the original polynomial in parity means is
bounded by \(M_{\mathcal P}\). This gives EX24 before any assertion
of infinite-volume completion. A uniform expected query bound is
sufficient for completion by Markov's inequality, but neither such
a bound nor its necessity is claimed.

For a raw tensor the deterministic bound contains
\(\mathcal A(E)=O(a^{-3})\). Consequently qualitative completion
does not imply a paid scaling remainder. The order of limits in the
manuscript, first volume at fixed mesh and fixed sources, is valid.

## 7. The exact positive experiment to which DS applies

EX25 first samples the specified history or fallback outcome, then
samples the corresponding free spin law. Conditional on a complete
history, all deleted couplings are zero and all others remain
\(\beta\). Thus DS applies with deterministic dose
\(\beta|K_h|\) on that branch.

Each branch's DS coupling has the same original-law second marginal.
Averaging couplings retains that marginal and gives
\[
 W_2^2\le
  2\beta\mathfrak M^2\mathcal W(\rho_H)^2q_a^2
                 \sum_{h\in\mathcal H_N}\pi_B(h)|K_h|.
\]
The original fallback can be coupled identically. The mixture
claim does not require a translation-invariant deleted state.
The DS fixed-moment estimate averages by Cauchy–Schwarz because
its higher moments are uniform over all downward graphs.

The record \(\mathcal P(X_h)\) remains in EX15, so this auxiliary
field law cannot be substituted into arbitrary physical
\(\sigma_B\)-inserted expectations. The impossibility test EX27
is decisive: such a positive law would give expectation \(1/G_B>1\)
to a variable of modulus one. In the actual infinite NN state the
one-site conditional bound gives \(G_B\le\tanh(6\beta)<1\) for
nonempty \(B\), while the finite toggle gives its strict positivity.

EX28 follows from the recorded observable, the truncation bound and
the explicit fallback. It leaves three unpaid objects: the raw
stress in the deleted mixture, the local query record and the
incomplete mass. Whole-field convergence in \(H^*\) pays none of
these automatically.

## 8. Adoption decision and continuation

All EX1–EX28 formulas are accepted as stated at the frozen proof
blob. No mathematical correction was required. The important
zero-parity clarification was already present in that frozen draft.

The valid new research interface is now explicit: source completion
produces an exactly normalized vacuum residual law, with a bounded
local tensor record and a quantitative incomplete-sector remainder.
The missing estimate concerns their signed source average at the
actual critical scaling. A guessed short geometric path, an
unconditional vacuum hitting probability, or qualitative almost-sure
completion cannot replace it.

This review proves no all-mesh critical field limit, fixed exponent,
non-Gaussianity, scalar OS reconstruction, stress normalization,
source Ward contact or vanishing special-conformal shell.
