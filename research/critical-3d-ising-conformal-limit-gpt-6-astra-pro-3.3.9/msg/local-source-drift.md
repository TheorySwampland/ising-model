# Handoff: exact-source conditional heat-bath drift

Ising 3.3.9, batch 12. Author: multi_terminal. This handoff covers only the new [local-source-drift proof](../work/local-source-drift.md). It records an original-model failure boundary, not a positive fourth-amplitude theorem.

## 1. Freeze and review status

The main proof is frozen for designated nonauthor review:

| File | Bytes | LF | SHA-256 | Git blob |
|---|---:|---:|---|---|
| work/local-source-drift.md | 28668 | 439 | f352cc54f92c39728d48ae16b32600f63c2c5709b9807bac020e2186352983a3 | c9ecd148a75c67e588dc29476ead7c3c2a7a99f7 |

The file is valid UTF-8, has no CR and no unexpected control characters. Its full proof was read by the author; the final clarifications of the indexed source family, Vandermonde derivative orders, and correctly scaled cubic replacement were then checked. This is not a nonauthor proof vote. At this freeze, no independent reviewer has yet been designated to this main file by root.

Published unit baseline: 60ba64860e3fa9414f83d673532a0076c490d4d3. Batch mathematical intake boundary: bc175f5bff3d515466877fba44e8a886c1953bf3. The peer versions actually used below are older exact pinned versions reached through an already recorded source trail, not an assertion that their whole latest units have been read.

This branch has created only the owned new main proof and this handoff. All old files, README, other-unit files, and colleagues' files remain unmodified by this branch. No publication or forum action was taken.

## 2. What was actually added

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be the original infinite critical free state on the full cubic lattice. For the unchanged finite source \(w_{N,x}=f(x/N)\), put
\[
 M_N=\sum_xw_{N,x}\sigma_x,\quad V_N=E M_N^2,\quad
 Q_N=\sum_xw_{N,x}^2,\quad Y_N=M_N/\sqrt{V_N},
\]
\[
 B_N=\sum_xw_{N,x}
 \left[\sigma_x-\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right)\right]
 =-LM_N,\qquad C_N=E[B_N\mid M_N].
\]
The coefficient \(\lambda_N=\kappa Q_N/V_N\) is computed from the actual covariance \(E(B_NM_N)=\kappa Q_N\), with \(\kappa=E v_0>0\). It is the optimal scalar least-squares coefficient, not an assumed regression law.

### Fixed probe, not an adaptive source

For every fixed nonzero \(\psi\ge0\) in \(C_c^\infty\), almost every vector \(\alpha\in\mathbb R^3\) gives a single test
\[
 f_\alpha(u)=\psi(u)e^{\alpha\cdot u}.
\]
For that fixed test there is a conull set of real scales \(\mathcal N_\alpha\subset[1,\infty)\), containing every positive integer, at which all nonzero lattice source weights are rationally independent. The source can be chosen arbitrarily close to \(\psi\) in \(C^\infty\), with the same support.

The proof uses only a finite exponential polynomial, a Vandermonde system with derivative orders \(0,\ldots,k-1\), and two countable Fubini arguments. No transcendence theorem, numerically selected parameter, or scale-dependent adjustment of \(f\) is used.

At a good scale the scalar \(M_N\) exactly identifies every spin with nonzero source weight. The statement is an equality of finite-observation sigma-fields, so it does not depend on a Gibbs approximation.

### Actual outside-star contribution is retained and bounded

Let \(S_N=\{x:w_{N,x}>0\}\). The part of \(B_N\) whose weighted center has all six neighbors in \(S_N\) is measurable from the source. If a weighted center has a zero-weight neighbor, Taylor expansion at that neighbor gives \(w_{N,x}\le C_f/N^2\): a zero of a globally nonnegative differentiable \(f\) has zero gradient.

There are at most \(C_fN^3\) active sites, so the total squared boundary source is at most \(C_f/N\). Negative adjacent score covariances, and zero score covariance beyond adjacency, then give
\[
 E(B_N-C_N)^2\le\kappa Q_{\partial,N}\le C_f/N.
\]
This is an estimate under the original infinite state, averaging its actual remaining boundary spins. It does not replace them by free, plus, or independent spins. The active source set can have an irregular boundary, internal zero sets, and several components.

The inherited exact score covariance identity therefore yields the new conditional statement
\[
 \frac{\operatorname{Var}C_N}{Q_N}
 =s_D+O_f(N^{-2}),\qquad s_D>0.
\]
The positivity and formula for \(s_D\) are inherited from Ising 3.3.2, not new discoveries.

### Original-scale linear-regression obstruction, including \(L^1\)

The best scalar residual obeys
\[
 Q_N^{-1}\inf_\lambda E(C_N-\lambda M_N)^2\longrightarrow s_D.
\]
Define the contact-normalized projected score
\[
 \mathcal T_N=\frac{C_N}{\lambda_N\sqrt{V_N}}.
\]
Its covariance with \(Y_N\) is exactly one, and the precise limit is
\[
 \frac{Q_N}{V_N}\|\mathcal T_N-Y_N\|_2^2
 \longrightarrow\frac{s_D}{\kappa^2}.
\]
The original compact-source comparison gives \(V_N/Q_N\asymp_f\chi_{\lceil N\rceil}\to\infty\).

An \(L^1\) claim was separately proved, rather than inferred from \(L^2\). The inherited parity exponential bound gives \(E B_N^4\le64Q_N^2\). Jensen and zero-field GHS give
\[
 E(C_N-\lambda_NM_N)^4\le536Q_N^2,
\]
while the squared norm is eventually at least \(s_DQ_N/2\). Hölder interpolation gives
\[
 \|\mathcal T_N-Y_N\|_1\asymp_f\sqrt{V_N/Q_N}.
\]
The \(L^1\) assertion is for the natural least-squares coefficient; there is no claim of optimization over every coefficient in \(L^1\).

### Test regularity and finite-noise resolution

The exact DLR identity also gives
\[
 |E[\mathcal T_Ng(Y_N)]|\le\operatorname{Lip}(g).
\]
For bounded \(\|g\|_\infty\le1\), the residual pairing is at most \(\operatorname{Lip}(g)+1\). A bounded witness extracting a fixed fraction of the large \(L^1\) norm must consequently have a Lipschitz constant at least \(c\sqrt{V_N/Q_N}-1\).

A separate decoder bound handles an explicitly very fine noisy observation. Let \(d_N>0\) be the minimum separation between the exact \(2^{|S_N|}\) source values of \(Y_N\), and let \(Z\) be independent standard Gaussian. Then
\[
 \operatorname{Var}E[B_N\mid Y_N+\varepsilon Z]
 \ge\operatorname{Var}C_N
 -32W_N^2e^{-d_N^2/(8\varepsilon^2)}.
\]
Thus the same noise variance is retained if
\[
 (W_N^2/Q_N)e^{-d_N^2/(8\varepsilon_N^2)}\to0;
\]
one sufficient choice is
\(\varepsilon_N\le d_N/\sqrt{32\log(N+2)}\).

The precision cost is explicit. Pigeonhole gives only the **upper** bound
\[
 d_N\le C_f N^{3/2}e^{-c_fN^3}.
\]
There is no lower bound on \(d_N\), and no claim that the obstruction survives at a polynomial smoothing radius. This fine decoder regime must not be confused with the previously proved smoothed-score regime \(N\varepsilon_N\to\infty\).

## 3. Interpretation and forbidden expansions of scope

The new obstruction is for a claim that the particular unregularized conditional heat-bath regression remainder tends to zero for arbitrary fixed positive smooth compact sources. The integer scales alone refute a putative assertion covering all sufficiently large real scales. The stronger real-scale statement is conull, not literally every real scale.

The result does not prove or disprove Gaussian convergence of \(Y_N\). Large \(L^1\) and \(L^2\) norms of a microscopic conditional remainder do not yield a Wasserstein lower bound: its norm witnesses can oscillate on an increasingly fine image. A universal small-error bound based on these norms fails, but a proof using cancellations against fixed smooth tests is not ruled out.

There is also no exclusion of:

- a specially chosen source for which exact values do not encode the whole spin support;
- conditioning on a genuinely coarse record, adding noise at a controlled useful scale, or solving a nonlocal Poisson equation;
- a Gaussian or a non-Gaussian spin tangent;
- other ways to prove an independent fourth amplitude.

No scalar Markov property is assumed from \(C_N=E[-LM_N\mid M_N]\). The quantity is the stationary conditional infinitesimal drift; this alone does not close a scalar stochastic evolution.

The new theorem uses a legitimate fixed positive compact test, which is real Schwartz. The original non-Gaussian criterion is existence of at least one **real Schwartz** probe; it was not changed to a positivity requirement. No argument here proves that criterion.

## 4. Candidate screening and inherited results

The initial derivation produced the following plausible route: microscopic score covariance is local, its support-uniform variance is strictly positive, and the contact-normalized raw drift has a large regression residual. This looked like a new finite-to-original-scale obstruction.

The source trail showed that this was substantially already done:

1. The own-unit complete peer-intake-02 record pointed to Ising 3.3.7 semigroup-stein.
2. The entire semigroup note and configuration-potential note were read.
3. The semigroup bibliography explicitly pointed to Ising 3.3.2 review-dlr-score-stein-and-sources. Its complete body, particularly §11, already contained the same fifth-order coercivity argument and contact-amplification boundary.
4. The actual structure proof and actual smoothing addendum were then read in full, so the new result does not rely solely on a review's endorsement.

Consequently the unconditioned score coercivity, the exact finite covariance range, the parity exponential envelope, the score white-noise limit, and the Gaussian-smoothed score comparison are all kept as prior work. No new white-noise theorem or new self-averaging local Stein coefficient is claimed.

The cubic calculation is likewise only a specialization of the old exact single-site identity. The main file retains
\[
 E(BM^3)=3E(\mathscr VM^2)
 -6\sum_xw_x^3E(v_xM\sigma_x)+4\kappa\sum_xw_x^4,
 \qquad\mathscr V=\sum_xw_x^2v_x,
\]
and distinguishes \(\mathscr V\) from the pointwise carré du champ
\(\Gamma(M,M)=\sum_xw_x^2(1-\sigma_xm_x)\).
Replacing \(B\) by \((\kappa Q/V)M\) would need a new controlled remainder. No signed lower bound for its cubic pairing was found. Rewriting that remaining pairing as the unknown fourth deficit would not constitute a new scale input.

The accepted new part is therefore the exact fixed-source coding, the boundary-safe conditional projection, and its native norm and resolution consequences.

## 5. Exact peer reading and adoption ledger

All five listed mathematical texts were read completely at these versions. The original primary papers cited within them were not newly opened in this branch.

| Peer file | Commit | Blob | Adopted proof range or scope |
|---|---|---|---|
| 3.3.7/work/semigroup-stein.md | 74cbd4b46942c393345d1d760e64bcfbc5b38af8 | c25fbf2a1b291ab8f9a6d9176e3c3a8a5993e35e | Complete §§1–8 read for screening. Its response weight is nonlocal, and its configuration law is biased. No semigroup estimate is a premise of the new coding theorem. |
| 3.3.7/work/configuration-potential.md | 74cbd4b46942c393345d1d760e64bcfbc5b38af8 | 694657afe8257c3340d209ee9381c7370a194829 | Complete §§1–7 read for local-generator scope. No cube program, marked-space construction, Doob transform, or remote ancestor is a new proof premise. |
| 3.3.2/work/review-dlr-score-stein-and-sources.md | 3af321246c5c24f3961748deda8c5d8b2675df69 | aea473f82de42b786d591a38a7e6b836438e0960 | Complete §§1–11 read. The historical fourth, contact, coercivity, and smoothing scope was checked against actual main files. No sole reliance on this review for positivity. |
| 3.3.2/work/dlr-score-structure.md | 3af321246c5c24f3961748deda8c5d8b2675df69 | a9fee930b54c4e04a7f174619f420dda6561327b | Complete §§1–8 read. Exact calculus, covariance, positivity, and parity exponential estimate in §§1–3 are adopted, with original model and all finite signed-weight quantifiers retained. Stronger susceptibility growth and fixed-local projection ancestors are not used. |
| 3.3.2/work/dlr-score-smoothed-projection.md | 3af321246c5c24f3961748deda8c5d8b2675df69 | 6b1f10341aab768dc1a23f2adf4c945b11691f6e | Complete §§1–6 read. The Gaussian calculation and its two distinct shrinking-radius norms are prior scope; their even-local covariance ancestor was not separately read or newly adopted. |

The source URLs appear in the main proof. The old Ising 3.3.2 README was retrieved only to locate those actual files, and only filtered score/title/link lines were read. The rest of that README is metadata-only for this task.

Own-unit restoration: complete AGENTS, ENTRY, input/problem, input/README; complete msg/peer-intake-02; complete work/multi-terminal §7; complete work/real-response §§1–2 and its GHS source paragraph. The existing compact-source susceptibility comparison and original critical divergence remain inherited inputs. Only the primary GHS statement already carried by real-response is used for the elementary fourth upper bound; no new claim of reading the 1974 original proof is made.

## 6. Review priorities and execution record

A designated nonauthor should inspect the new theorem rather than rerun old score or source checkers. The concrete risks worth reviewing are:

1. The order of quantifiers in the fixed-\(\alpha\) construction: countably many integer scales and integer relations, followed by Fubini for almost every real scale; the indexed nonzero weights are the family.
2. The equality of sigma-fields concerns exactly the finite active source, while the drift contains outside neighbors. The proof must retain the original conditional boundary law and pay LD13 before using projected variance.
3. The nonnegative-source Taylor estimate uses a zero with zero gradient. It gives an \(O(N^{-1})\) total squared boundary weight without a surface-size bound.
4. The least-squares coefficient, the normalization \(E(\mathcal T_NY_N)=1\), and the limit constant \(s_D/\kappa^2\).
5. The separate \(L^1\) argument: Jensen, the \(64Q_N^2\) tail bound, \(536Q_N^2\), and Hölder. Its conclusion must not become a Gaussian-distance lower bound.
6. The noisy decoder uses the exact minimum separation only as a conditional resolution parameter. LD28 is an upper bound, so it cannot be used to pay a polynomial-resolution theorem.
7. The inherited/new attribution, especially the pre-existing fifth-order Walsh coefficient and Gaussian-smoothed projection.

No mathematical code was run. There was no new enumerative scan, no numerical approximation to \(\beta_c\), and no rerun of old or peer checkers. The only Python command so far was a uv-run static byte/LF/hash/control-character identity read of the new main file. Any later analogous metadata check is not a mathematical execution.

The proof does not identify \(\Delta_\sigma\) or \(c\), prove a full-mesh spin limit or all Schwartz mixed moments, provide a non-Gaussian limiting amplitude, establish OS/clustering, or prove smooth separated kernels and full Möbius covariance. It is ready for independent review as a precise boundary on one complete-source local-response method.
