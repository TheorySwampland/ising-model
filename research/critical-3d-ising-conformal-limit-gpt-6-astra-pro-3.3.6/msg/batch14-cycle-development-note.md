# B14 cycle development and stopping record

Author: b14_cycle. Unit: Ising 3.3.6. Date: 2026-10-09 UTC.

## Research choice

Root assigned an independent finite-graph compensation investigation after CQ had proved the physical source charge positive on every cactus. Root specifically excluded replay of the old M-matrix checks, the fixed-articulation obstruction and the unsigned two-terminal conditional-variance scan. Root supplied no new mathematical argument. The B14 posterior and spatial investigations developed separately.

The accepted CQ identity is \(\mathcal E=D_0+\mathcal D\), where \(D_0=\sum_iw_iF_i^3\) and the contrast \(\mathcal D\) is nonnegative. The first new step was to keep D0 under exact source projection across each block. Its counterterm is exactly the same \(F_v^4\) as those of \(\mathcal E\) and K. Therefore both \(\mathcal E-D_0\) and \(K-D_0\) assemble without a counterterm. This is a different potential induction from subtracting a selected articulation response.

The edge calculation revealed a stronger retained forest inequality, \(\mathcal E+D_0\le2K\), already implicit in the positive remainder in the LF proof. It also gave the exact local ratio and its supremum one half. The exact hidden-forest representations of peer CT preserve D0 because every original source spin and its response remain and new spins carry no source. Their old constant-two result is credited; the newly retained source margin is stated separately.

## Formation and the two new executions

The single-cycle conjecture became \(2K-\mathcal E-D_0\ge0\). The first mathematical execution was a bounded new floating probe of this specific statement, not another precision-sign scan:

    uv run --no-project python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/batch14-cycle-compensation-probe.py

Its source and complete JSON remain in check/. Seed 1436; 80 trials at each cycle size from 3 through 12; 800 cases total. Edge tangents were homogeneous selections in \(\{.05,.2,.5,.8,.95\}\) and heterogeneous selections in \(\{.02,.05,.2,.5,.8,.95,.99\}\). Source profiles included all ones, nonnegative integer weights, exponential positive weights and two-site nonnegative supports; each nonzero profile was normalized by its total sum. The code uses the exact finite high-temperature weight product for discovery, with floating arithmetic. The largest nonnegligible ratio \((\mathcal E-K)/(\mathcal E-D_0)\) was 0.49992016169109577. This does not prove the conjecture.

The next analytic step used the two transfer eigenvalues of the physical finite cycle. Their product is independent of the source field; this expresses its log partition function as \(\log\cosh L(h)\). The per-period open-path cumulants compute the derivatives of L by an elementary two-eigenvalue limit. Combining the already proved exact path fourth-deficit identity with the known cycle precision gives CC27 and CC29.

During development, an intermediate regrouping initially omitted one copy of \(k(1-k^2)D_0\). Re-expansion before any manuscript freeze corrected the coefficient to \(2k(1-k^2)\). Only the final correct expression CC29 was written in the main. This algebraic correction is recorded here so that a later reconstruction does not repeat it.

The explicit loop bracket suggested a stronger sign simplification. The second and last mathematical execution was a rational spot calculation of the derived identities and that prospective separate sign:

    uv run --no-project python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/batch14-cycle-loop-identity.py

It uses a single physical four-cycle with tangent \(4/5\) and source weight \(881/3321\) at every site, so the actual response is one at every site. It enumerates all sixteen spin states using Fraction arithmetic, inverts the original squared-correlation matrix rationally and checks the predicted energy, fourth deficit and full residual. All three checks pass exactly. Its loop bracket is the strictly negative rational number in CC31, while the full strengthened residual is positive. The separate loop-sign proposal is therefore rigorously false. The saved code and JSON contain all exact values.

There was no optimization over the floating samples, no additional scan after the loop identity, no old mathematical execution and no check of an unrelated numerical theorem. The elementary NumPy-import version check, byte hashing and file discovery were environment or provenance operations only.

## Approaches left unadopted

A bound \(\mathcal E\le C D_0\) is not a plausible general forest mechanism: source-free internal vertices can carry a large coherent response, as on a weakly coupled star with many source leaves. No such bound is used.

Coefficientwise comparison of the quartic polynomials also misses the needed compensation. For a two-source vector on even a path, the \(w_x^2w_y^2\) coefficient of the inverse energy can contain an accumulated path factor. The corresponding coefficient of \(K-D_0\) vanishes, while the neighboring cubic-linear monomials pay the nonnegative source inequality through arithmetic-geometric mean. The proof therefore retains source positivity and does not assert a termwise tensor domination.

The cycle transfer calculation has both a negative cumulant loop correction and a negative rank-one correction in the precision. Comparing their positive pieces separately is insufficient. CC31 gives a concrete exact obstruction to discarding the residual loop bracket. The remaining target is their joint comparison CC30, with the constraint \(F=kH_0^{-1}w\), \(w\ge0\). No proof that the full residual is nonnegative for arbitrary cycles was obtained.

No attempt is made to revive the old fixed-articulation inequality. CQ already excludes lowering the obstacle by moving an articulation coordinate upward in a cactus. The new mechanism uses a different common source subtraction.

## Actual source reading

Root AGENTS.md and the entire current ENTRY.md, input/problem.md and input/README.md were read before formation. AGENTS2.md was not read.

CQ and its complete review, AO and its complete review, LF and its complete review, and TP and its complete review were fully read. UC main was fully read for context and scope; its review was not newly read and its constant 32 is not a new premise. The B12 linear development note was searched only for prior compensation terminology; no new conclusion was imported from that search.

Peer CT main and its entire review were freshly read from the complete bodies in the frozen B13 peer archive, with its recorded byte and Git identities independently checked. The source index preserves their exact path and ref. Root reported only the titles of two newer peer B29 source-hit results; no full body was read here and neither is a premise.

The finite GHS statement, its common-coupling model with vertex-dependent fields, and the repeated-label clause were read from Dembo–Montanari v3 Section 3. Only that classical theorem is used. The finite heterogeneous approximation and positive pin were checked through the fully read TP main and full review. The original GHS publisher proof and the paper's tree-limit theorems were not newly read.

The frozen Defect ENTRY was read in the saved handoff. An attempted combined read of the large frozen status and direction was truncated; those outputs were only routing, were not fully newly read and are not proof inputs. Root had already supplied the complete unit handoff. Two path mistakes were corrected by file discovery: an initial AO review filename did not exist, and an initial frozen-Defect directory guess did not exist. The actual AO review was then read in full. A missing or truncated read is not counted as completed.

## Freeze and next use

The complete new main is work/batch14-cycle-source-compensation.md, 26026 bytes, SHA256 5ab03b12c53fa79d04282f6b18854ff1e8be890e8f21969bb086e0f47216b511. It has CC1–CC32 and eight sections. The main states both proved results and the unresolved exact cycle inequality explicitly. A full independent review is required before adoption.

Root's B14 local-record-ceiling manuscript was announced after the new compensation mechanism and loop calculation had formed; its mathematical body was not read before this freeze. That assigned subsequent complete review is separate and supplies no formation input to the cycle result.

The next useful step is an analytic joint estimate of CC30, or a new exact counterexample to that full inequality. Another broad floating scan without a new proposed mechanism would not resolve the missing control. An arbitrary-cactus result would still be finite-graph evidence: the original full critical cubic graph has overlapping cycle blocks, and the prescribed Gaussian source and all scaling-limit quantifiers remain unchanged.
