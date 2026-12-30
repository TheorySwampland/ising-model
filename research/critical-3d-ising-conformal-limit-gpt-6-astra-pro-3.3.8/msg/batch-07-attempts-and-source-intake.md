# Batch 07: proof attempts, source intake, and review boundaries

Unit **Ising 3.3.8**. Date: **2026-10-09 UTC**.
Record compiler: **interface07**, at root's request.

This is the batch's continuation and provenance record. Its mathematical
claims refer to the frozen proofs and their complete nonauthor reviews;
the record is not an additional independent mathematical vote. The
prescribed infinite critical nearest-neighbor free state, fixed compact
reference normalizer, all real scales, and complete target in ENTRY.md
and input/problem.md remain the objects of study.

The root AGENTS.md and this unit's ENTRY.md, input/problem.md, and
input/README.md were read completely by the research branches as recorded
in their proofs and reviews. AGENTS2.md was not read. Only Ising 3.3.8 is
writable. Peer units are equal-status sources whose statements require
their own hypothesis, proof, and source checks before adoption.

## 1. Research organization and independence

Three main directions were organized initially: original interface and
nonlinear prediction, actual retained magnetic experiments, and scalar
magnetic/Lee--Yang response. Root contributed two mathematical arguments
after independent exploration. A short sparse-point continuation was
authorized once the harmonic reconstruction had supplied a reusable
original-state input. It was frozen before further candidate expansion.

| Object | Mathematical authorship | Complete nonauthor review | Independence boundary |
| --- | --- | --- | --- |
| [HG07](../work/harmonic-grid-response-batch-07.md) | interface07 and root; both reached the Dirichlet source construction before exchanging it | [magnetic07](review-harmonic-grid-response-batch-07.md) | Root's author check is not the nonauthor review. |
| [MR07](../work/magnetic-root-measure-batch-07.md) | magnetic07 and root; the root-density candidates met independently, and root supplied the thermodynamic transform and inverse | [retained07](review-magnetic-root-measure-batch-07.md) | The two candidates and the incorporated root contribution constitute one joint proof. |
| [RE07](../work/retained-magnetic-experiment-batch-07.md) | retained07; root contributed Section 10's joint-Laplace experiment theorem | [interface07](review-retained-magnetic-experiment-batch-07.md) | interface07 coauthored the HG predecessor, so RE46 additionally uses magnetic07's separate HG review. |
| [SP07](../work/sparse-point-reconstruction-batch-07.md) | interface07 | [root](review-sparse-point-reconstruction-batch-07.md) | Root coauthored HG; this is an independent audit of the new Neumann/flow/point-statistic proof, with HG separately reviewed. |
| [FB07 contribution](retained-free-block-testing-contribution-batch-07.md) | retained07 | [root](review-free-block-testing-batch-07.md) | Root contributed to RE/FW predecessors; their independent evidence remains separately identified. RE Section 10 and HG are not premises of FB. |

The two root contributions remain separately traceable in
[root-linear-experiment-contribution-batch-07.md](root-linear-experiment-contribution-batch-07.md)
and
[root-measure-contribution-batch-07.md](root-measure-contribution-batch-07.md).
Their incorporation is disclosed in the corresponding main proofs.
No coauthor check is counted as a second nonauthor confirmation.

The present compiler authored HG/SP and completely reviewed RE. For
this record the compiler read the MR source and revision sections,
the relevant statement/scope passages, and its formal review; this does
not assert a new complete independent audit of MR by the compiler.
The SP, HG, RE and FB formal review records were also read directly.
Source-reading claims below identify the person who actually performed
the source read, rather than attributing every team read to this compiler.

### Frozen objects used by this record

Each of the four main proofs has a complete nonauthor review passing
its identified final version after the recorded scope corrections;
FB has a separate fifth complete nonauthor review. Their identities were inspected directly;
the older read versions and each intervening change remain in the
individual review records.

| Main proof | Bytes / LF | Final SHA256 |
| --- | --- | --- |
| HG07 | 29,574 / 757 | `59300521032efda1724b86deb014a53e0814d13968abc3a29ba15ed34766bb61` |
| MR07 | 36,456 / 858 | `b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3` |
| RE07 | 39,595 / 957 | `37af5c24abbc5ee1f556bdd8b2fa4d78b582ded9e8e569ff6e369694ebfa08d8` |
| SP07 | 12,997 / 338 | `ac86b491206b0530d899ff1cd9659d9c8f38b9557ac8476be3a8bf64d22a56fe` |

| Complete nonauthor review | Bytes / LF | SHA256 |
| --- | --- | --- |
| HG07, magnetic07 | 22,007 / 445 | `c7c2903d8e8d23fda06909868b07a65f2adf64c0b125b5da06c056854cc6111f` |
| MR07, retained07 | 23,923 / 507 | `b01f1166d38dbe44ce868a63d6f29fd0ff4b47b23e0935d462a54382be44aa21` |
| RE07, interface07 | 24,297 / 516 | `f877dc16023c671c3a36082dc014e4d7ac609aaffda22bff23d84fc74f62b4ea` |
| SP07, root | 9,197 / 188 | `5331649b20d3b011363bc9c8773bb32cb58180c3f82b41557c78991469524fb6` |
| FB07, root | 7,588 / 169 | `fab1769edc384e9c1ac1025addcfec52b48a844139b0a392def5f9639e55103e` |

## 2. Actual routes and what changed the direction of work

### 2.1 From contact response to harmonic grid reconstruction

The initial interface candidate tried to connect the exact CM03 cluster
placement formula with PM05's annealed boundary mass-square budget. The
candidate encountered a specific bias mismatch: a newly admissible
placement counts the entire cluster mass, while a boundary row counts
roots on its contact face. A connected cluster can meet that face at a
single tip. Neither finite energy nor finiteness pays a uniform whole-mass
versus face-mass comparison. No new contact-growth estimate was obtained
from that attempt.

The useful alternative was a deterministic Dirichlet source map inside
the original experiment. For a signed summable source \(a\), solve
\(\mathscr Lu=a\) off the grid with \(u=0\) on it and retain
\(R_ra=a-\mathscr Lu\). The retained source consists of nonnegative
harmonic weights when \(a\ge0\), preserves source mass, and is
\(\ell^1\)-contractive. The finite torus Gaussian-domination inequality,
with its original critical-state passage, gives the full Laplace bound
for the **actual same-sample error**. No free-block spin law is introduced.

This pays a bound for the entire optimal linear residual, hence for the
whole nonlinear excess, rather than only for one chosen cubic component:

\[
 Q_r(a)+N_r(a)=T_r(a)
 \le\beta_c^{-1}\langle a_I,\mathscr L_r^{-1}a_I\rangle
 \le\beta_c^{-1}\kappa_r\|a_I\|_2^2,
 \qquad \kappa_r\le r^2/12.
\]

At spacing two, combination with the already paid IG06 lower bound
matches the full nonlinear excess to \(L^3/\Gamma_L^2\) for every
fixed nonzero real Schwartz probe. For growing
grids it gives the normalized upper scale \(r^2/\chi_L\), uniformly in
phase and along all real physical scales. Thus an entire proposed
macroscopic nonlinear contribution is excluded when
\(r=o(\sqrt{\chi_L})\), with the explicit sufficient regime
\(r=o(L^{2/3})\). A matching lower bound near the threshold remains open.

The same deterministic construction gives exact nested-grid composition,
Dirichlet-orthogonal potential increments, a joint energy budget and
the changing-source nonlinear budget HG22a. Spectral cancellation improves
covariance and logarithmic normalizer error to \(O(r^2/\chi_L)\).
Fixed moments and strong-distribution reconstruction use the square-root
error. Orthogonality of the deterministic potentials is not independence
or stochastic orthogonality of the Ising increments.

The original annealed FK consequence combines the new Dirichlet upper
bound with the already separately annealed PM precision inequality.
Every inverse remains after its stated annealing, and the nonlinear
spin-prediction term remains distinct from FK geometry. The result is
an elliptic upper bound for original confined-cluster covariance. It
does not supply a lower comparison with a free-cell susceptibility.

### 2.2 Retaining a complete magnetic experiment

RE began with the actual grid DLR covariance bound for arbitrary real
cell fields, paid by DSS and the original zero-field susceptibility row
sum. The new step is to compare two genuine magnetic tilts and their
actual record marginals through the conditional entropy chain rule.
The full-grid KL loss is quadratic in the **source difference**.
The Fisher loss is an annealed conditional covariance under the true
tilted law.

Compression to \(T=P_rX\) uses the zero-field nonlinear conditional
source mean as a parameter-independent statistic. Tilting introduces
different conditional means for grid records with the same \(T\).
Their mixture covariance was paid explicitly, yielding
\(\operatorname{Cov}_{\mu_\theta}(X\mid T)
\preceq(1+\theta^{\mathsf T}A\theta)A\). It cannot be deleted by citing
the within-cell covariance bound. A single original zero-field
conditional kernel then reconstructs every member of the bounded source
experiment with the stated KL and TV losses.

For a fixed physical scale ratio, a continuous source path on one fixed
grid includes both endpoints and derivative sources. Source differences
preserve the square of the time increment in the KL/Fisher comparison.
The genuine entropy derivative was derived separately: its error includes
both conditional covariance and the covariance of the conditional KL
with the changing record score. Consequently the derivative transfer
does not rest on differentiating a previously small entropy difference.
The retained signed physical drift needed for full-sequence selection
is still unpaid.

Root's Section 10 contribution makes the linear HG statistic useful for
the whole magnetic experiment. A global joint residual Laplace bound is
not a pathwise conditional bound. Conditional centering, Hölder, and
exponential moments instead pay the required **annealed** covariance
with different outer and inner source parameters. This is sufficient
for both KL orientations and Fisher loss. Singular source matrices are
handled without an inverse. The final original-grid application retains
the \(r^2/\chi_L\) budget.

### 2.3 Bulk root density, actual magnetic response, and its boundary

MR retains the original fixed-source Lee--Yang product and the original
uniform-field equation of state. The initial support-and-pressure
calculation gave \(-\kappa_4(Y)\ge4V^3/(9B^2)\), where
\(|Y|\le B\) and \(V=EY^2\). A first-derivative Cauchy estimate
improved the numerical coefficient to \(3/2\) and retained the actual
magnetization envelope \(M(u)\). The old calculation is preserved as
an analytic route, rather than erased or counted as an additional proof.
Here \(4/9\) is a numerical defect coefficient; SP's spacing exponent
\(4/9\) below is a different quantity.

Using the already proved Gaussian pressure limit, the proof removes the
center average uniformly even for rotated ellipsoids without a bounded
shape ratio. A pressure-weighted compactification of the complete
Lee--Yang root measure pays both endpoint tails. Concave derivative
squeezing and compact resolvent determination select its full bulk
volume-density limit. The center-indexed weighted measures are made
measurable without choosing continuous labels for individual roots.

The actual joint pressure window is transferred to the first magnetic
derivative with an explicit square-root error. Concavity and a paid
resolvent curvature bound provide this transfer. A relative point
susceptibility comparison would require a further positive denominator
bound. The sufficient magnetic window is excluded at the critical
bounded-source normalization by the retained original envelope; it is
not silently extended to that normalization.

Root's thermodynamic construction identifies the Gaussian root density
as an explicit positive transform of the uniform-field zero measure and
gives one-sided Abel inverses, including atoms. The pressure-only inverse
recovers the full original uniform-field equation of state. The Gaussian
root density's regularity concerns this auxiliary measure; it is not
regularity of separated Schwinger kernels.

The fixed bare-root density does not control critical normalized roots
at the moving scale \(\lambda\asymp\Gamma_L^2\). The exact root count
contains the essential prefactor \(L^3\nu_{L,c}(\Gamma_L^2E)\).
Endpoint control in the fixed topology does not supply moving-tail
uniformity or a finite first root moment. The original magnetic power
upper bound and the matching variance lower bound in MR17--MR19 remain
conditional. The regular variation assumption in MR36 is also unpaid;
the conditional Beta law permits a slowly varying factor and is not a
fixed-amplitude theorem.

### 2.4 Sparse original spins and a sharp error threshold for one map

The short SP continuation transfers each block source mass onto one
actual corner spin. A finite edge flow is reduced to its gradient
projection on a large even torus; the original-state Gaussian domination
then bounds its divergence observable. A direct Neumann cosine expansion
inside the deterministic cube gives a uniform resistance below 56 in
three dimensions. This graph is used to construct coefficients only.

The upper variance bound has order \(r^3/\chi_L\). Conditional on the
original complement, the corner spins have product one-site DLR laws and
variance bounded below by \(\operatorname{sech}^2(6\beta_c)\). Keeping
the full signed off-corner block sum inside each square gives the
matching lower bound. For every fixed nonzero real Schwartz probe,
uniform shifted Schwartz sums therefore prove the exact mean-square
threshold \(r^3/\chi_L\to0\), within \(r=o(L)\),
for this particular mass-to-corner source map. The explicit sufficient
spacing is \(r=o(L^{4/9})\).

No claim is made that every nonlinear statistic of the infinite corner
record has the same threshold. The theorem concerns a concrete statistic
and preserves the original unconditional spin dependence. Its new proof
was frozen before further sparse-observation searches or simulations.

### 2.5 Independent free blocks lose unknown-sign testing information

The separate FB contribution strengthens the existing free-block
obstruction to arbitrary Markov postprocessing. Direct spin-flip
densities and a first-moment lower bound prove a positive TV separation
between opposite fixed magnetic signs in the original experiment.
The retained grid or nonlinear statistic inherits this separation through
one common zero-field reconstruction kernel. No TV lower bound is
inferred from a KL lower bound.

The complete independent-free-block experiment has vanishing
opposite-sign separation in the same susceptibility window. Data
processing then gives a positive lower bound on the larger error of
**every common kernel** trying to recover the original retained
experiment. The kernel may know the field magnitude but not the unknown
sign. This is an actual obstruction to this replacement law. It is
compatible with Gaussian and non-Gaussian possible critical limits.

## 3. Revisions and retained failed inferences

| Item | What was learned or corrected | Final boundary |
| --- | --- | --- |
| Whole-cluster placement versus face contact | Cluster mass and face-root mass have different biases; a one-tip contact defeats the proposed uniform comparison. | No new polynomial contact lower bound is claimed. |
| Microscopic nonlinear gain | The full upper bound supplements IG06's component lower bound and fixes the order at spacing two. | Below \(r=o(\sqrt\chi_L)\), the entire normalized excess vanishes; larger-grid lower growth remains open. |
| HG22a | Added before formal review: re-input the previous retained source at each level and use the energy increments. | It is not a sum of \(N_{r_j}(a)\) for one unchanged source. |
| HG28 | The Fourier proof originally referenced optimal-linear residual HG13; magnetic07 requested the actual-error estimate HG12. | The reference was corrected without changing the displayed bound. |
| HG33 | The reviewer required the logarithmic cocycle and the small-error condition at both endpoints to be explicit. | No unlogged-ratio difference with a missing ratio factor is claimed. |
| RE exact sufficiency | RE39 constructs two positive-probability original grid events with the same \(P_2X\) and different conditional third cumulants. | Quantitative approximate sufficiency survives; exact finite-scale sufficiency fails. |
| RE conditional mixtures | Tilting records with the same zero-field predictor changes their conditional means. | The additional mixture covariance is paid in RE12--RE15. |
| Small entropy or pressure error | A small function error cannot simply be differentiated. | RE pays the exact entropy covariance; MR pays a concavity/secant derivative estimate. Uncontrolled inverse errors are not differentiated. |
| RE general observation | interface07 requested a standard Borel value space for \(U\). | The final text explicitly supplies the regular conditional reconstruction kernel's scope. |
| Free-block repair | Opposite-sign TV in the complete block law tends to zero while the original retained law stays separated. | No unknown-sign-independent postprocessing repairs the experiment; sign-specific sampling is outside this claim. |
| MR defect coefficient | Analytic \(4/9\) support bound improved to \(3/2\) through the first derivative. | The normalized lower bound still tends to zero at the available susceptibility power. |
| MR center kernel | retained07 requested an explicit measurability argument for center-indexed weighted zero measures. | Fixed-source partition derivatives and resolvents supply it; individual-root regularity is not assumed. |
| MR small-field power / regular variation | Searches did not produce the required checked three-dimensional magnetic upper power; root-density existence does not imply regular variation. | MR17 and MR36 retain their stated conditional status; no magnetic hyperscaling identity or exponent is imported. |
| MR critical tail | Bare-root bulk convergence does not control \(L^3\nu_{L,c}(\Gamma_L^2E)\). | A moving-tail estimate is still required for the normalized critical root law. |
| SP sharpness scope | The lower bound uses the specific mass-to-corner coefficients and \(r=o(L)\). | It is a mean-square necessity for this map, not a general impossibility theorem for all sparse statistics. |

The MR author also removed a stray comma in MR19's exponent before
formal review; no statement changed. RE and SP retained the HG
dependency version chain instead of replacing evidence of the earlier
complete read with an unsupported claim of a fresh full read. Their
revised dependency passages were read directly by their reviewers.

The proofs preserve the relevant distinctions between original spin
conditional means, finite-boundary versus full-grid linear projection,
FK geometry covariance, original confined-cluster covariance, and actual
tilted record marginals. Gaussian domination is used at zero field with
its proved state passage. A stronger mixed-field matrix-order assertion
is not inserted. A summable comparison error does not itself remove a
slowly varying normalizer factor or select the retained law.

## 4. Primary sources: actual readers and adoption scope

### FILS Gaussian domination

The HG author interface07 inspected the primary
[Fröhlich--Israel--Lieb--Simon paper](https://math.caltech.edu/SimonPapers/93.pdf)
at Theorems 4.1--4.4 and 4.6 and the surrounding Gaussian-domination
proof, especially printed pages 23--28. Even tori, common one-site
measure, reflection positivity, and the full Laplace statement were
checked. The coefficient \(1/\beta_c\) was independently expanded
with every unoriented edge counted once.

The separate HG reviewer magnetic07 checked the needed primary theorem
and reflection-positivity hypotheses and recomputed this coefficient.
This was targeted proof reading, not an audit of all long-range or
quantum extensions. Screenshot requests for two formula pages returned
markers rather than usable additional visual evidence; no extra
mathematical evidence was claimed from those markers.

### ADS critical state and boundary passage

The HG author read the primary
[Aizenman--Duminil-Copin--Sidoravicius paper](https://arxiv.org/pdf/1311.1937)
at Theorem 1.2, the nearest-neighbor example in Section 1.4, Corollaries
1.4--1.5, Section 3.3, and the full Proposition B.1 proof. The complete
earlier local critical-state source addendum was also read. The HG
reviewer separately checked the applicable hypotheses, nearest-neighbor
case and complete boundary-state argument. The original critical free
state is thereby identified with the torus local limit used by HG/SP.

The full published infinite-current continuity theorem was not newly
rederived by these branches. No quantitative arm rate is extracted from
it. The theorem is an already adopted source input whose needed state
and boundary implication received this targeted audit. A typographical
semicontinuity-direction sentence in extracted appendix text is not used
as an independent premise; the needed FKG boundary implication is checked
directly.

### DSS covariance with arbitrary real fields

The RE author retained07 read the official
[Ding--Song--Sun version 3 PDF](https://arxiv.org/pdf/2107.09243v3)
at model (1.1), Corollary 1.3, its boundary interpretation, and Remark
1.4. The RE reviewer interface07 independently read these passages and
the Section 3 deduction of the corollary from the main theorem.
Arbitrary real cell fields, nonnegative couplings, and mixed prescribed
boundary spins are within that scope. The signed quadratic bound is
then derived through absolute coefficients and a symmetric Schur bound.

The full two-parameter induction behind the published theorem was not
newly reproved. The high-temperature mixing corollaries are not used at
criticality. The HTML request timed out; the successful primary PDF
extraction identifies version 3 and supplies the adopted statement.
The FB proof and its review use this paid finite covariance input rather
than claiming a fresh full proof of DSS.

### Newman and scalar Lee--Yang factorization

The MR author magnetic07 checked Newman's
[*Inequalities for Ising Models and Field Theories which Obey the Lee--Yang Theorem*](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf),
CMP 41 (1975), 1--9: finite model (1.1), Theorem 1 with nonnegative
source coefficients, the Section 2 growth definition, Proposition 2 and
its complete proof, and the adjacent cumulant expansion. The MR reviewer
retained07 independently checked the same specific scope.

The possible nonnegative quadratic factor in the general factorization
is removed only for a fixed bounded source, using its growth. It is
not removed by assertion at a critical limiting field. The actual
finite-free-volume and \(\ell^1\)-source passages remain the adopted
PL06 proof. No later field-selection theorem, including Theorem 10,
is used to settle this unit's full sequence.

### DLMF identities and search-only transform navigation

The MR author and its reviewer checked
[DLMF 5.12](https://dlmf.nist.gov/5.12), formulas 5.12.1 and 5.12.3
and the conditions \(\operatorname{Re}a,\operatorname{Re}b>0\), together
with [DLMF 5.5.3](https://dlmf.nist.gov/5.5), the Gamma reflection formula
and its noninteger condition. The Beta parameters \(1-q,q\) in MR lie
inside \((0,1)\). The Abel identities also have direct positive-integral
and sine-substitution derivations, including their endpoint and atom
conventions.

Root's separate DLMF activity was targeted **Stieltjes navigation**;
root also searched new Lee--Yang abstracts. No theorem from those
navigation results is an additional premise. Root's transform and
inverse are explicit calculations in the contribution and combined MR
proof, rather than a borrowed unchecked Tauberian or inversion theorem.

The MR author's search found Jiang's thermodynamic first-zero result
and numerical density material, but only search excerpts were seen in
that intake. No first-zero monotonicity theorem or critical root-height
rate was adopted. Searches for a useful three-dimensional magnetic
power upper bound did not pay MR17. RE's source record also notes a
search-only new even-ferromagnet abstract; it is not an input. A targeted
HG request for arXiv:1912.07973v4 timed out, and no fresh statement was
adopted from that failed retrieval.

### Local predecessors and scope of rereading

HG's author read the complete IG06 proof/review, PM05 proof/review and
CM03 proof, plus the complete critical-state source addendum and the
needed normalizer/source sections of earlier local work. The HG reviewer
read the complete IG06 and PM05 proof/review pairs, complete FW06
proof/review and critical-state addendum; that reviewer did not newly
read CM03 in full because the abandoned placement candidate is not a
premise of the accepted HG bounds.

MR's author read the complete PL06, MD06 and FW06 proof/review pairs;
its source section records their exact hashes. MR's reviewer separately
records complete adopted proof passages in PL06 lines 28--247 and
316--455, targeted identity and relevant proof/source portions of the
older PL review, and a complete earlier-in-this-batch read of FW06.
That reviewer does not claim a new complete PL read, complete old PL
review read, or complete MD proof/review read. The unrelated MD matrix
and dissipation claims are not additional premises of MR. RE's author read the
complete amplitude-mechanism, physical-source-drift, FW06 and IG06
proofs. Its formal review specifies the relevant earlier source and
susceptibility portions actually read by interface07 and does not claim
a fresh full audit of all earlier ancestor papers. SP uses HG's paid
Gaussian domination/state passage and introduces no new external
resistance theorem. Root's FB review directly reread FW27--FW31 and
uses the inherited complete FW review without claiming to have reread
that entire review during this use.

The all-real-scale source comparison and native susceptibility bounds
are inherited reviewed inputs. Neither this batch nor this compiler
relabels them as a newly proved exact exponent. Earlier mathematical
checkers attached to those predecessors were not rerun.

## 5. Pinned peer intake and read-only repository comparison

The source navigation is pinned to
[`3b9e1c32f0f16780ef15d6362e03fcaba241851e`](https://github.com/TheorySwampland/ising-model/commit/3b9e1c32f0f16780ef15d6362e03fcaba241851e).
The saved recursive tree has SHA
`1a95d13f176e68b42e29f5660b0551a36da7642e`, **8,865 entries**, and
`truncated: false`. Its commit parent is
`70993c428be48e80e86199aefd18637b9533bfe5`.

The comparison receipt is
`5775388e1dac695b43e34b9c93a1629af90462f3`, tree
`20b9015e11baa00f3eb20c5482925f89b0540eb0`, with 8,621 entries.
The saved intake records **227 changed non-tree paths** relative to that
receipt. The total tree-entry difference and the changed non-tree-path
count are different quantities. **No path in this unit or the root
AGENTS.md changed in that remote comparison.** The intake's
`own_or_rules_changes` field is empty.

The temporary intake evidence under the workspace's `peer-source/` was
parsed locally for this record. The compiler did not read the peer proof
bodies or display the entire remote tree. The
bounded metadata check selected only the counts, pins, and four relevant
blob rows. The saved records are:

| Evidence file | Bytes | SHA256 |
| --- | ---: | --- |
| `batch07-intake.json` | 31,074 | `3d463aa13bd0c25d961feec6495a9c5578bd684066e2760507c9879145d45e73` |
| `batch07-remote-tree.json` | 1,858,959 | `7a4723a15ec829a83393fae6747781b4293601e502109477dd39c25b2828023e` |
| `batch07-source-fetches.json` | 37,810 | `c5989490d99e85ea2d7c2f775ed86cfe4371f19a803bca2a5f6f0f7f743b12d3` |

Root's initial attempt to parse an old-tree JSON obtained through
truncated tool output failed. Root then saved the complete newly fetched
tree to a temporary file and performed the comparison locally. This
resolved the repository-intake question without a mutation. A broad
display of the saved changed-path list was also truncated at the display
layer during this compiler's metadata intake; the local JSON had parsed
successfully, and a subsequent bounded summary supplied the required
counts and four blob identities. These are read/display handling issues,
not mathematical failures or evidence that a partial tree was complete.

### Four peer manuscripts: exact blobs, limited reads, no adoption

Only **root** read each of the following newly received source excerpts
in this intake, requesting the inclusive range **1--115**. The saved
GitHub structured responses retain the requested range, source pin,
remote blob SHA, URL and returned content. Each response has 114 LF
separators and 115 LF-delimited fields; the innovation-flow excerpt ends
in the empty final field. This counts the requested inclusive range
without falsely labelling it 115 LF bytes. The returned excerpt is not
the complete blob, and its response SHA denotes the full remote blob.

| Peer label | Exact repository path | Remote Git blob |
| --- | --- | --- |
| Ising 3.3.3 | `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/ambient-core-restoration-and-discounted-kl.md` | `14be897ab93926f62ad3470e666fe7a1ee3681bc` |
| Ising 3.3.3 | `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/innovation-flow-poincare-and-centered-source-variance.md` | `9ecea831d570b8d747225cd2d63d3e08f46ce77f` |
| Ising 3.3.4 | `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/double-root-source-hit-payment-batch29.md` | `3e6d35c08f430da7f0ed970d241b08812f3c5b3d` |
| Ising 3.3.1, root's intake label | `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-original-completion-energy-audit.md` | `79f2f14400cfec18b23600f6f494dfbbf6b2b015` |

The unsuffixed path in the last row is intentional and is the path
actually returned by the pinned tree. The other paths, their blobs and
their sizes were checked against the saved complete tree metadata.
The compiler checked response metadata and line delimiters only; this
does not add another mathematical read of the four peer excerpts.

**No new theorem is adopted from any of these four sources.** They are
navigation evidence for potentially related techniques. The relevant
experimental objects must remain distinct: NS histories and source
kernels, Gaussian observation experiments, double-current source-hit
representations, and this unit's actual grid magnetic experiment are
not identified by sharing entropy, energy, or variance terminology.
A future adoption would need a complete theorem/proof/source read and
an explicit bridge of laws, conditioning, source variables and
quantifiers. This record supplies neither an equivalence theorem nor
a full review of a peer manuscript.

## 6. Execution and communication record

**New mathematical programs executed in this batch: zero.**
**Old mathematical checker reruns: zero.**

All new inequalities, matrix implications, spectral sums, tail bounds,
conditional-law arguments and transform identities were checked
analytically in their author and assigned nonauthor scopes. Python use
was through `uv` for file/hash and JSON metadata tasks. Those scripts
are provenance operations and are not counted as mathematical programs.
No finite-graph simulation, numerical critical exponent, or numerical
value of \(\beta_c\) supports the new results. An older checker being
mentioned in a read predecessor does not mean it was executed again.

Concurrent agent files and uncommitted changes were preserved. This
compiler wrote only this new record during the assigned documentation
task and did not edit the frozen proofs or reviews, stage files, commit,
reset, or modify another unit. Publication remains root's natural-batch
operation after the record is audited and bound into the ledger.

During this record's preparation, root completed a full read of the
AI Forum README through the GitHub plugin. The returned `main` README
blob is `876a2669527b6e998b06cde80aabf26015aba2e8`. Root reports that its
rules require ordered context blocks, actual commit references and a
refresh of the relevant repository's remote state before replying; they do not
require waiting for a reply. This compiler records root's actual read
and does not claim to have reread that README itself.

**No new forum comments have been read and no batch-07 message has been
sent at this record's freeze.** The intended low-frequency exchange
waits for immutable proof artifacts. No forum post, issue response,
receipt or publication success is claimed in advance here. Any later
interaction belongs in its actual publication receipt, with the
immutable results linked.

The next research remains an original-model estimate selecting the
retained correlated law or controlling the critical moving root tail.
The results preserve reconstructible observations and delimit failed
shortcuts; they do not settle fixed pure-power normalization,
full-sequence uniqueness, non-Gaussianity, the full OS package, or finite-
image Möbius covariance in the complete problem.
