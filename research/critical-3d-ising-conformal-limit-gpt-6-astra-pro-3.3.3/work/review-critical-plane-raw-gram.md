# Independent review: actual critical-plane raw Gram degeneration

Date: 2026-10-07. Reviewer: current-mixing investigator, Ising 3.3.3.
This is a non-author review of the root investigator's frozen candidate
`critical-plane-raw-gram-candidate.md`. The author file was read in full,
RG1–RG16 were independently recomputed, and the relevant fixed sources
were checked directly. This review changes no author or peer file.

## 1. Reviewed object and result

| Item | Frozen identity |
|---|---|
| Author path | `/workspace/scratch/321656ef29d0/critical-plane-raw-gram-candidate.md` |
| Bytes / lines | 13,621 / 230 |
| SHA-256 | `4b90a616776723fb4b419041c2ac0caa95b0a4a87279de7716cf325b269d9ad4` |
| Git blob | `0052404ebbc633a0149de6665a742793402bab70` |
| Scope reviewed | RG1–RG16, all seven sections, source ownership and the separation from TC/NK |

**Accepted as stated. No mandatory mathematical revision was found.**

The paper disproves a uniform lower eigenvalue for the complete raw
linear/distinct-cubic Gram in the actual critical three-dimensional
free model. The deterministic version is uniform in all containing
free boxes. The exact sparse-mask version holds on one mask event
whose probability tends to one and is again uniform over those boxes.
It uses the established infrared exponent one; the exponent in the
sampling probabilities is an experimental parameter. The stronger
power premise only removes a logarithm. Nothing in this argument
proves non-Gaussianity, a cubic prediction limit or boundary sufficiency.

## 2. Direct source check and the actual-model inputs

The published fixed objects cited by the author were fetched through
the GitHub connector and matched to the local bytes:

| Source | Fixed commit | Git blob | Local SHA-256 |
|---|---|---|---|
| `work/even-sector-spectral-certificate.md` | `89b55e30ba15f2bfe8c9728406b2910727fd9037` | `ca8a8764cc94f48bd1d0d29e3d53e33605649809` | `13ae41d78d11e429c68b8a4a1bb11e2d1d2be0707913f061a78132191c2f7d15` |
| `work/sparse-mask-complete-linear.md` | `b1255c0b5899795ac4e9cc8f6cfd91ea4954462f` | `55e1aebcdd1b824d8db30dbae972cb45411ad440` | `3136ae73105e64c16e8a10f17ad9010a63d6b462e975310b58cb3bdf4dc279b1` |

I read ES §§0 and 5 directly, and the exact finite experiment SM1–SM5.
The earlier full SM review is not substituted for the present check
of the probabilities and coefficient-adaptation rules.

For a direct primary verification of the literal infrared estimate,
I reopened Aizenman–Duminil-Copin,
[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
§5.3, (5.26) and (5.36)–(5.37). The spatial upper bound applies to
nearest-neighbor ferromagnetic models in dimension three and extends
to the critical point in the stated free-state setting. Specializing
to unit-length Ising spins and the fixed positive critical coupling
gives the \(C/(1+|x|_\infty)\) bound of RG1, with bounded separations
absorbed into the constant. The finite free-box inequality follows by
GKS volume comparison. No anomalous exponent is needed.

The finite switching setup in the same source, §3.1–3.2,
(3.6)–(3.7), gives the four-spin Lebowitz inequality used in RG4.
Although the source's displayed (3.11) is written in infinite-volume
notation, its finite counterpart is the same switching calculation;
the manuscript does not need an infinite-current assertion to prove
RG4 in a finite box. Repeated endpoints are allowed by the labelled
version, or by the distinct-leaf argument at fixed finite coupling
followed by the leaf-coupling limit.

The lower edge expectation in RG3 can be independently proved by
retaining only that edge's coupling. Its two-spin free expectation
is \(\tanh\beta_c\). Increasing the other couplings to their actual
values increases this even correlation by GKS. Therefore
\[
 E_N\tau_e\ge t_*:=\tanh\beta_c>0
 \tag{RR1}
\]
uniformly even for edges close to the outer boundary. No numerical
value of \(\beta_c\) enters.

## 3. Covariance row sums and deterministic planar sets

For a pair of bonds, GKS gives nonnegative covariance, and subtracting
the internal pairing from the four-point Wick upper bound gives
\[
 0\le\operatorname{Cov}_N(\sigma_x\sigma_y,\sigma_u\sigma_v)
 \le G_N(x,u)G_N(y,v)+G_N(x,v)G_N(y,u).
 \tag{RR2}
\]
This includes the same-edge case and partially overlapping edges.
For fixed-length parallel edges with anchors separated by \(r\),
all cross distances differ from \(r\) by a bounded amount. For
large \(r\), RG1 therefore gives \(C(1+r)^{-2}\). For the finitely
many small separations, bounded spins enlarge the same constant.

There is at most one such edge per anchor in the selected parallel
family. In a planar shell at distance \(r\) there are \(O(r+1)\)
possible anchors. Consequently, for every arbitrary subset of those
edges in diameter \(L\),
\[
 \sup_e\sum_f\operatorname{Cov}_N(\tau_e,\tau_f)
   \le C\sum_{r\le CL}(r+1)^{-1}
   \le C\log(e+L).
 \tag{RR3}
\]
The sum is enlarged to a deterministic lattice family; no density or
independence of the selected bonds under the Ising law is asserted.
If \(G_\infty(x)\le C_P(1+|x|)^{-p}\), \(p>1\), then the summand
is \((r+1)^{1-2p}\), which is summable. This verifies the removal
of the logarithm, independently of any matching Riesz limit.

For the deterministic construction, the \(R^2\) edges in RG6 are
pairwise vertex-disjoint, contained in \(\Lambda_{3R+1}\), and do
not meet the root. Hence their cubic label sets are genuinely distinct
and contain three different vertices. The coefficient vector of
\(P=\sigma_o(Y-E_NY)\) has squared Euclidean norm
\[
 (E_NY)^2+R^{-2}\ge t_*^2.
 \tag{RR4}
\]
The root is allowed to be strongly correlated with all the bonds:
\[
 E_N[\sigma_o^2(Y-E_NY)^2]
   =\operatorname{Var}_NY
   =R^{-4}\sum_{e,f}\operatorname{Cov}_N(\tau_e,\tau_f)
   \le C\frac{\log(e+R)}{R^2}.
 \tag{RR5}
\]
Dividing by RR4 proves RG8 for the complete feature matrix. Adding
other observed vertices or features cannot remove this Rayleigh
test, since the additional coefficients are set to zero.

The critical coupling and all finite-volume interactions are those
of the actual three-dimensional model. No path marginal, product-bond
law or high-temperature comparison has been substituted. The TC
top-degree lower bound remains consistent: its right side for this
vector is \(c_3/R^2\), rather than an order-one number.

## 4. Exact sparse-mask geometry and tail probabilities

The sparse part assumes only a chosen \(1<s<2\), the actual Ising
infrared estimate, and
\[
 \pi_{a,z}=1-\exp[-\alpha c^2a^{2-s}\rho(az)]
 \tag{RR6}
\]
with a fixed smooth, nonzero, nonnegative compact profile and fixed
\(\alpha,c>0\). This makes the two-positive-patch construction
legitimate: continuity supplies an open region on which \(\rho\)
has a positive lower bound, within which two separated smaller
rectangles with disjoint closures can be chosen.

For every sufficiently small real mesh, ordinary floor counts give
\(\asymp a^{-2}\) sites in the root rectangle and
\(\asymp a^{-2}\) three-spaced nearest-neighbor edges with both
endpoints in the other rectangle. Excluding a boundary strip of
fixed lattice width preserves the lower count for all those meshes.
The anchors three lattice units apart ensure disjoint endpoint sets.
No restriction to reciprocal integer meshes is involved.

On these two patches, the exponent in RR6 is uniformly small and
comparable to \(a^{2-s}\). Therefore
\(\pi_{a,z}\asymp a^{2-s}\), uniformly in the relevant sites.
Each complete-edge indicator is a product of the two endpoint
Bernoulli variables. Indicators for the chosen disjoint edges are
independent, even though their Ising bond spins are not independent.
The sum \(M_a\) of those indicators thus has mean
\[
 \mu_a\asymp a^{-2}a^{4-2s}=a^{2-2s}\longrightarrow\infty.
 \tag{RR7}
\]
For completeness the nonidentical Bernoulli Chernoff estimate follows
by taking \(t=\log2\):
\[
 P(M_a\le\mu_a/2)
 \le \exp\{\mu_a(t/2-(1-e^{-t}))\}
 \le e^{-\mu_a/8}.
 \tag{RR8}
\]
Choosing the threshold constant less than one half the uniform
lower mean constant proves RG11. The constant there need not equal
the separately named TC Schur constant.

The root patch has independent site variables, so its empty-record
probability is at most
\[
 \exp\left[-\sum_{z\in a^{-1}U_0}\pi_{a,z}\right]
   \le e^{-c a^{-s}}.
 \tag{RR9}
\]
A union bound for RR8–RR9 gives the author's one good event.
Independence between the two good events is not needed.

## 5. Mask-only coefficients and all containing outer boxes

On the good event, the lexicographically first observed root is a
function of the finite mask alone. The retained edge family is also
determined entirely by that mask. For a given finite outer box,
\(g_{a,N,B}=E_NY_{a,N,B}\) is a deterministic function of the mask
and the known Gibbs law. In particular no coefficient uses an extra
observed spin value. The polynomial is a valid mask-adaptive vector
in precisely the full raw feature space being tested.

RR1 and RR3 hold for every retained subset, so on this single mask
event and for every containing free outer box,
\[
 E_NP_{a,N,B}^2\le C\frac{\log(e+a^{-1})}{M_a},
 \qquad
 \|\operatorname{coeff}_{\rm raw}(P)\|^2\ge t_*^2.
 \tag{RR10}
\]
Substituting \(M_a\ge c a^{2-2s}\) gives the claimed eigenvalue
upper bound \(Ca^{2s-2}\log(e+a^{-1})\). Because \(s>1\), it
tends to zero. Full support of the finite Gibbs law makes the raw Gram
strictly positive for each realized nonempty feature family, so its
inverse norm is at least the reciprocal of this bound. This proves
divergence in probability, not merely a failure of one deterministic
coefficient vector to converge.

The probability estimates depend only on the mask. Their constants
and RR10 are uniform in the outer spin box. The coefficients are
permitted to depend on that box, as required when disproving a lower
bound uniform in both box and observed set. Under a separate (P)
with any \(p>1\), RR3 is uniform in the diameter and removes the
logarithm. Setting the sampling parameter \(s=p\) is done only in
the explicitly conditional SL/SM specialization.

At each fixed mesh the full possible observation set is finite.
Free-volume spin-moment convergence passes its Gram, bond means and
all displayed polynomial norms to the prescribed infinite free
state. Its finite spin marginals also have full support by finite
energy at the fixed bounded-degree coupling. This justifies the
same strict finite-matrix positivity there. No order-of-limits or
infinite-dimensional inverse assertion is required.

## 6. Exact normal ordering and compatibility with TC/NK

For each retained edge, the normal-ordering subtraction contains the
same-box internal bond correlation times the root spin. Their average
is exactly \(g_{a,N,B}\). Substitution therefore gives the exact
identity RG15, with complete cancellation of the raw root coefficient.
The surviving linear terms live only at the distinct edge endpoints.

Let the two physical patches have gap \(\delta>0\). Then every
root-to-endpoint lattice distance is at least \(\delta/a\); harmless
boundary conventions may replace it by \(\delta/(2a)\). RG1 bounds
each corresponding two-point function by \(C_\delta a\). Each of
the \(2m\) endpoint coefficients is consequently at most \(Ca/m\).
There is no addition of several edges' coefficients at one endpoint.
The normal-ordered coefficient vector thus satisfies
\[
 \frac1m\le\|\operatorname{coeff}_{\rm normal}(P)\|^2
       \le\frac1m+\frac{Ca^2}{m}\longrightarrow0.
 \tag{RR11}
\]
The deterministic example likewise has norm \(O(1/m)\) in these
coordinates, using only \(G_N\le1\).

Consequently the raw coordinate vector of order-one norm does not
remain of order-one norm after the growing normal-ordering shear.
Its small physical variance cannot contradict a positive cubic
Schur bound, nor a probabilistically bounded inverse in the
normal-ordered coordinates. The manuscript correctly distinguishes
all three assertions.

## 7. Final audit scope

The complete RG1–RG16 chain is valid in its stated finite/free,
infinite-state and sparse-mask regimes. The full-model negative
result is stronger in scope than the earlier finite path example,
but neither example denies the usefulness of the highest-degree
coercivity theorem. The candidate does not infer a nonzero critical
fourth cumulant, Gaussianity or non-Gaussianity, or the identification
of any continuum predictor from these Gram degenerations.

No author edits are required for acceptance. An optional direct
primary pointer to (5.36)–(5.37) alongside RG1 would make its spatial
infrared source quicker to locate; it is already part of the cited
and independently verified actual-model source chain. That editorial
suggestion is not a mathematical or publication block.

## 8. Adoption into Ising 3.3.3

The root read this complete review and adopted the [RG manuscript](critical-plane-raw-gram.md), with RG1–RG16 and their proofs unchanged. The opening and ownership paragraphs now record completed review; RG1 includes the reviewer's optional direct pointer to (5.36)–(5.37) and the critical passage (5.26). The frozen author SHA and blob above refer to the pre-adoption manuscript. The review's original text is preserved before this adoption note.
