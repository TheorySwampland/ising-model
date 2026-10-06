# Self-review: common-source contact on a cycle cover

Ising 3.3.1. Research date: 2026-10-07. Read-only baseline `e9edc94d1622c33f8b807ad1bb9c20044298184e`. This is self-review of [the complete proof](cycle-cover-common-source.md), with separately evaluated finite spin, current and transfer expressions. It is not an independent-agent review, referee report or formal certificate.

## Model and source scope

The principal theorem concerns a cycle C_n, n>=3, at arbitrary finite nonnegative edge couplings. The two source pairs use one common nonnegative vector and the original G-weighted ordered endpoint distribution. Physical contact uses two sourced currents; independent augmentation uses four independent currents. Repeated endpoints keep their vertices marked. No claim is made for every fixed endpoint channel, for distinct sources without a proved comparison, or for the original infinite critical cubic graph.

If one cycle coupling is zero, the positive graph is a forest; its existing stronger common-source theorem supplies that case. The periodic proof treats strictly positive t_i with full loop product r<1. Individual t_i may approach one across models. No uniform lower bound on 1-r is assumed when taking the fixed-model line-cover limit. Uniformity of the final constants follows instead from the explicit relation between r and the actual cycle defect.

## Complete loop cost

The pair high-temperature expansion has precisely two connecting arcs and partition 1+r. Its minimum correlation is at least 2sqrt(r)/(1+r); the covariance diagonal satisfies that bound as well. Nonnegative source weights therefore give V/W^2 at least the same quantity. The pinned-GHS deduction delta>=V/W^2 is rederived with the original source, finite positive pin fields, and repeated-label convention. It uses the external GHS inequality only in its legitimate nonnegative-field pair-ferromagnet scope, as inspected on printed page 88 of Lebowitz's paper.

Combining these estimates gives r<=delta^2, and the sharper r<=(1+r)^2 delta^2/4. This is a budget for the entire ring enclosing the source geometry. It is not a local plaquette estimate inside another Gibbs graph. Disjoint copies provide an explicit source dilution guard: their total defect is divided by the number of copies, while each copy's loop product stays fixed.

## Periodic source and magnetic density

The cover root is restricted to one representative cell while its second source mark ranges over the whole line. The normalizer is the variance per cell v, not the variance V of the ring. Summing all deck translates, including nonzero winding displacements for coincident projected marks, proves V=alpha v with alpha=(1-r)/(1+r).

The normalized transfer matrix has determinant t_i even after applying the source field. The determinant of its one-period product is consequently the constant r. Its two eigenvalues near zero field are lambda_+(h) and r/lambda_+(h), and the trace is the exact finite-cycle moment generating numerator. This gives the positive fourth-derivative correction 3(1-alpha^2)v^2, hence Delta=alpha delta+6r/(1-r^2). Delta is a density ratio and need not lie in [0,1]. Omitting that correction is tested as a false identity, rather than being absorbed into an error convention.

The m-period open chain can be represented by a transfer product after adjoining a zero-source leaf; summing that leaf is a field-independent factor. At each fixed r<1, finite-dimensional analytic spectral decomposition gives the source logarithmic transform m log lambda_+(h)+O(1), with its derivatives controlled near h=0. It follows that V_m/m and D_m/m have the stated limits. No exchange of a varying ring family with a uniform-gap limit is used.

## Parity projection and exact normalization

A cycle sourced current has either a simple source arc or, only for repeated marks, empty/full-loop parity. The good event retains the short arc and requires empty parity for the independent vacuum current. It does not require the entire positive support to be acyclic. Conditional on the arc, off-arc support edges open independently with probability tanh(K_i)^2, after summing every integer multiplicity.

The projected cover interval and that cycle configuration have the same VERTEX component law. Tail exploration first exposes distinct projected edge labels; if those labels would repeat, all vertices have already been visited, and the vertex output is fixed. This does not prove equality of edge sets or full internal integer records. The singleton arc and n-1-edge arc are both included.

The raw short-arc sum is U=(1+r)V-r sum_i w_i^2. In one actual augmented experiment its probability is p=U/[(1+r)^2 V]; in the representative cover pair law the corresponding probability is U/v. Their ratio is (1-r^2)^(-1), which is greater than one. The comparison retains this factor twice for two independent components. Source paths winding a full period or more stay in the full cover law and project to the complete ring.

Two projected components intersect when one lift meets ANY deck translate of the other. The proof therefore uses the sum J over all such translates. It never identifies projected contact with one relative-lift event or treats different translate events as independent. J is finite because the source displacement and the two Bernoulli tails have finite mean span at each fixed periodic model. An explicit positive-probability pair of disjoint lifts whose projections meet is retained as a countercheck.

## Contact-density limit

For a fixed quadruple inside an open line segment, clipping the augmented tails does not change contact: if both full components meet beyond an end, both have already crossed the same boundary vertex. The internal Bernoulli variables and source correlations coincide exactly with those in the infinite line. This equality concerns contact, not equality of the entire truncated and infinite current ensembles.

Reindex the nonnegative four-source contact sum by a first root in one cell, the relative position of the other labels and a common cell shift. The number of shifts retaining the quadruple in m periods, divided by m, is at most one and tends to one. Its dominating sum is v^2 J, finite by the span bound. Dominated convergence gives m Theta_m -> J. The predecessor forest theorem consequently bounds the FULL translate sum by (1+tau) Delta. It would not suffice to bound a contact probability for two roots in a single chosen lift.

## Constant and extension audit

For delta<=1/4 the loop product is at most 1/16. The alpha/(1-r^2)^2 factor is at most one, while the winding terms contribute at most 17r. The sharper loop budget and the rational inequality 17*289/1024<5 produce the quadratic error. Above delta=1/4 the constant-four theorem follows from Theta<=1. The constants are safe bounds, not optimality claims.

A source-free graph attached at one articulation cannot connect distinct cycle vertices. Spin-flip symmetry makes its partition factor independent of the articulation spin, and current parity makes every attachment restriction sourceless. Contact in that attachment forces contact at its articulation already. Source-bearing attachments or attachments with two shared vertices are not included. Disjoint components preserve the constant-four theorem by their squared variance weights; the quadratic refinement is explicitly not transported through arbitrary component dilution.

## Executed check

The immutable source-fan oracle's SHA-256 is checked before running its computations; the Python module import precedes that hash check. The oracle is not edited. Independent exact spin sums give the physical defect, while zero/positive-even/odd current classes give source partitions, physical contact, augmented component laws and the good-parity submeasure. Every integer count is summed analytically within those three classes; no count cutoff or statistical sampling is used.

Seven cycle fixtures cover unequal couplings, hidden zero-source sites, a single-site source, positive winding, genuinely small defects, and a broken zero-coupling cycle. There are 2,421 original physical endpoint channels, 179 projected-arc comparisons, 116 good-sector vertex records and 1,917 nonzero current classes in these fixtures. A separate pair of joined triangles checks a source-free one-point attachment. These numbers are regression coverage, not a proof of the infinite cover limit.

The transfer implementation multiplies formal two-by-two polynomials through degree four independently of the cavity-density calculation. Both are checked against direct cycle spin moments. Cover tail formulas are compared with all complementary cycle Bernoulli masks for each tested arc. The good current submeasure is evaluated from raw current classes rather than derived from the claimed normalization identity. The expression for J in the code is explicitly obtained from the inherited forest density formula; the general summation identity for J is supplied by the written proof, not a fictitious enumeration of an infinite line.

The new script was replayed with byte-identical reports. The prior common-source forest checker was rerun unchanged and matched its saved report. Final run counts and hashes are recorded in the delivery manifest. No independent reviewer or proof assistant has certified the cyclic theorem.

## Research decision and maintenance

The result preserves a source-bearing ring instead of paying for its removal, and upgrades the previous one-feedback-vertex comparison to a uniform linear bound on this class. Its limiting obstruction is now the interaction of multiple source-bearing cycles, whose joint parity sectors do not have a single loop weight or a two-eigenvalue trace. Per-cycle iteration would lose the exact source law and is not licensed by this proof. No positive critical defect, fixed pure-power normalization, full-sequence field law, final OS conjunction or conformal covariance is obtained.

The initial five-file export could not be published because only read actions were exposed. During the publication continuation at baseline `4060cc9aa992a3ab9456849165191a791faffa8e`, the proof and checker were re-read and the checker replayed byte-identically. This review corrects only its prior description of the oracle import/hash order; the mathematical proof, checker, and saved result are unchanged. Actual successful publication is recorded separately after the ref update. Other units and shared repository files remain read-only. Ordinary Git still failed DNS, and no full-checkout consistency run or central view regeneration is claimed.
