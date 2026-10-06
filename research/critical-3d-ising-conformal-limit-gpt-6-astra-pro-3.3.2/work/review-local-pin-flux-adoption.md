# Independent audit of the local pinning flux remainder

Research date: 2026-10-06. Ising 3.3.2, batch-14 source branch. The two new peer files at commit `ebfb540c78310f8b4ed4da2ea20fb96508fa8633` were fetched read only, saved with exact API-verified Git blobs, and read in full. The entire supporting singleton-product transport proof was also fetched at that commit and independently reconstructed. All peer and existing own-unit files remain unchanged.

## 1. Verdict and what the theorem actually controls

The local-star fourth-cumulant subtraction, its columnwise pinned-spin interpretation, the finite-field covariance lower bound, the one-vertex deletion comparison, and the Perron comparison pass independent proof audit as stated. The result is a finite free nearest-neighbor cube theorem, valid for every fixed `β>0` and integer radius `R≥1` before any critical or infinite-volume limit.

With `C` the cube's zero-field correlation matrix, `A` its induced adjacency matrix, `s_y=∑_{x∼_S y}C_{xy}`, and `D_s=diag(s_y)`, the corrected nonnegative matrix is

\[
\widetilde T=C(A-D_s),
\qquad
\frac{\gamma_\beta}{3}\rho(CA)
\le\rho(\widetilde T)\le\rho(CA),
\qquad
\gamma_\beta=e^{-12\beta-72\beta(\tanh\beta)^{-4}}.
\]

The constant is positive and independent of `R`; it is not uniform as `β↓0`. At the actual critical point, both actual operator eigenvalues lie between constant multiples of `R` and `R²`, and their ratio is bounded away from zero. This does not identify either eigenvalue with the upper power.

The subtraction remains useful as an exact identity, but optimizing a fixed positive weight for the displayed global operator cannot reduce its radius power. No positive-semidefinite order is claimed for the remainder, and no lower bound on a particular boundary-flux component follows from this spectral comparison. The surviving signed radial source term in the own-unit scale equation is not estimated by this result; Section 8 identifies the missing bridge precisely.

## 2. Exact sources and reading record

| Source, in peer 3.3.3 `work/` | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| local-pin-flux-remainder.md | 18316 | 8dec6bbbc3677a11da512cef8155d14069e6958c | 0c66f6bc1506e855cfd3e4eab9bd84f8e37cef680382ce459254c25f1037bc55 |
| review-local-pin-flux-remainder.md | 12227 | a3765c01b427b97e021b8de3162301ccce05cd4b | 0ff9aa6d4f4ad64bd6e70db67dc8dc59d939a683f3ca5efc8224c9829230029d |
| exact-singleton-product-transport.md | 23870 | d1e49d2446f7d18e567958f4dfdfcd2ccf9e0337 | 68d7a5360dfd3ad085ca25357e84b8ae8053f08420800307e96eb1b4ecdc1482 |

Every section, proof, endpoint and scope statement in these three files was read. The peer review discloses its author's prior collaboration with the proof author; that review was checked against the proof rather than used as independent evidence by itself. The present source branch separately derived the steps below.

The supporting source-normalized Simon–Lieb proof and free-boundary flux operator proof were already read completely earlier in this same branch at commit `9996b6f663059cc14f1e9d1d6adf0dee2839449c`. Their blobs `9b34dd1fa00137e1210e3dd0ef1dc438a76767c7` and `5468eba6e3e891968c39c3e03ba18eac1efd4ca0` match the exact dependency fingerprints in the new manuscript. Their complete audit is retained in `batch14-source-review-finite-cube-adoption.md`.

The applicable primary portion of [Duminil-Copin–Lis–Qian, arXiv:2107.12880v2](https://arxiv.org/html/2107.12880v2#S3.SS2) was reopened: Section 3.2, the arbitrary-coupling convention, the full component/partition argument in Lemma 3.2, and Lemma 3.3 with its proof. The source-monotonicity statement puts added sources inside the target and permits an arbitrary other source set. The peer proof fixes the exploration orientation and proves its finite arbitrary-coupling instance directly. No planar crossing estimate or planar critical exponent is imported. This is a section read, not a complete reread of that paper.

## 3. Singleton transport: actual target and all current normalizers

The supporting transport theorem states, for every odd occurrence list `P`,

\[
D(u;P)\ge G(u,w)D(w;P),
\quad D(x;P)=\sum_{p\in P}G(x,p)g_{P\setminus p}-g_{xP}.
\]

The finite current proof begins with distinct roots and ports on a connected graph with positive couplings. If a current pair has sources `(T,{u,w})` instead of `(T,∅)`, it increases the probability that a mark `p` reaches the target `{u,w}`. To check this, expose the component `S` of `p` on the complementary event `S∩{u,w}=∅`. Both colors vanish on all crossing edges. The constrained inside-current sum and the complete outside partition for source `T\setminus S` are common to the two laws. Their record quotient is exactly

\[
\frac{g_{\{u,w\}}(G\setminus S)}{g_{\{u,w\}}(G)}\le1.
\]

GKS domain monotonicity proves the final inequality. The raw factorization handles all zero constrained partitions before any quotient is used. Overlap of `T` with the target is allowed because the exposed component misses the target. This is a target-pair comparison; it is not an ordering for arbitrary remote added sources or conditional on a fixed first current.

The native root-current law has sources `(∅,{x}∪P)` and root port count `K_x≥1` odd. Pair switching gives `D(x;P)=g_{xP}E(K_x−1)`. Adding `{u,w}` to the comparison current at root `w` puts the added pair in its own target and forces those roots to connect. Summing the preceding hitting comparison over ports shows that its expected root multiplicity is at least the original one, with the additional nonroot-port contribution retained.

The weighted switch between roots keeps a function of the total current and has exact factor

\[
g_{uP}E_{Q_u}[F;u\leftrightarrow w]
=G(u,w)g_{wP}E_{\widetilde Q_w}F.
\]

The source symmetric difference cancels the shared `w`, and both sides reduce to the same raw two-current denominator after their displayed spin factors are included. Taking `F=K_u−1` and separating the connected event produces the peer's sum of three nonnegative remainder terms. This proves the transport statement in that geometry.

For repeated ports, one finite pendant clone per occurrence makes the ports distinct and disjoint from the original roots. Conditional expectation of each clone spin is `t_L` times the corresponding original spin, and summing the clone spin leaves the original normalized law unchanged. Every term in the transport defect gains the same factor `t_L^{|P|}`, while `G(u,w)` is unchanged. Dividing this positive common factor proves the repeated-occurrence statement, including a root which is itself a port. Coupling continuity handles disconnected graphs and zero couplings without ever assigning a normalized current law to a zero source partition. No infinite pinning coupling is used.

The supporting ghost argument also correctly extends the singleton-product inequality to arbitrary nonnegative fields and even lists. For an even list one adds the ghost as a port; its covariance term vanishes because its conditioned spin is fixed. These extensions are fully read, although the local-star argument needs only the zero-field repeated-port transport.

## 4. The local star and exact differential identity

For `P=[u,x,y]`, all three pairing terms remain even when labels coincide. If the transported root is `x`, direct cancellation of the repeated `x` yields

\[
D(x;[u,x,y])=2C_{ux}C_{xy},
\qquad D(a;[u,x,y])=-U_4(a,u,x,y).
\]

Transport to `x` and separately to `y` yields two valid lower bounds. Averaging, rather than adding, gives

\[
-U_4(a,u,x,y)
\ge C_{xy}(C_{ax}C_{ux}+C_{ay}C_{uy}).
\]

Summing each undirected edge once contributes exactly `s_v` to the coefficient of `C_{av}C_{vu}`. Hence

\[
\mathcal R=-\sum_{\{x,y\}}U_4(\cdot,\cdot,x,y),
\quad
\mathcal R^{\rm rem}=\mathcal R-CD_sC\ge0
\]

entrywise. The usual finite derivative has the two orientations of the Wick cross products and therefore `C'=CAC−R`, with no extra factor two. Substitution gives

\[
C'=\widetilde TC-\mathcal R^{\rm rem},
\quad
\varphi'=(t'/t)\varphi+\widetilde T\varphi-t\mathcal R^{\rm rem}d,
\quad \varphi=tCd.
\]

Here `d` counts the missing cube neighbors and is fixed as `β` varies. The final remainder is part of the exact equation; dropping it is only an upper comparison. Entrywise positivity does not imply its positive-semidefinite order under signed tests.

## 5. Pinning, the ghost restriction and its diagonal case

Conditioning `σ_y=+1` removes `y` and leaves the original couplings on `S_y`, with fields `h_z=β1_{z∼y}` and total field at most `6β`. Zero-field spin-flip symmetry gives

\[
E[\sigma_a\mid\sigma_y=+1]=C_{ay},
\quad E[\sigma_a\sigma_x\mid\sigma_y=+1]=C_{ax}
\quad(a,x\ne y).
\]

It follows that each off-diagonal column of `T̃` is the sum of covariances under its own `y`-pinned law, while `T̃_{yy}=0`. In particular the term `a=x` is a conditional variance and cannot be omitted. Positivity is by GKS in that pinned finite model; the negative diagonal of `A−D_s` itself causes no contradiction.

For a finite zero-field graph `F` with nonnegative fields introduced by a ghost `g`, switching gives

\[
\operatorname{Cov}_h(\sigma_a,\sigma_b)
=\frac{\sum_{\partial n_1=\{a\}\triangle\{b\},\ \partial n_2=\varnothing}
w(n_1)w(n_2)1_{\{a\not\leftrightarrow g\}}}
{Z_0(\widehat F)^2}.
\]

For distinct `a,b`, the sourced current connects them, and switching the part joined to the ghost gives exactly `Z_{ag}Z_{bg}`. For `a=b`, both currents are vacuum; vacuum switching gives the connection probability `G_{ag}²`, leaving `1−m_a²`. Thus the same avoidance formula is valid for the variance case with its correct normalization.

Restrict both colors to zero on every ghost edge. The raw surviving sum is `Z_{a△b}(F)Z_0(F)`, and the ghost is isolated with current partition one. The ratio of raw vacuum partitions is

\[
Z_0(\widehat F)/Z_0(F)
=E_F\cosh(\textstyle\sum h_z\sigma_z)
\le e^{\sum h_z}.
\]

Therefore

\[
\operatorname{Cov}_h(\sigma_a,\sigma_b)
\ge e^{-2\sum h_z}G^F_{ab}.
\]

Both current denominators are present and there is no extra spin-counting factor two. This is a positive restriction in an unnormalized sum, not a claim of positive field Taylor coefficients for the normalized covariance. Applying it to the pinned star costs `e^{-12β}`.

## 6. Uniform one-vertex deletion in a free cube

Two different neighbors of `y` in the cube can be connected while avoiding `y` in at most four steps. Perpendicular directions use the other corner of their unit square. Opposite directions use an admissible perpendicular unit step from `y` and the four-edge detour through its translated neighbors. The cube has coordinate intervals of length at least three, so such a direction exists even when `y` lies on a face or edge; at corners all available neighbor directions are perpendicular. Every displayed intermediate vertex stays inside the cube and avoids `y`.

These detours show that `S_y` is connected, and their path correlations give `G^{S_y}_{nz}≥t⁴` for every pair of neighbors of `y`, including the diagonal value one. Restore the at most six incident couplings `K_z` from zero to `β`, keeping all other edges fixed. The arbitrary-coupling native Simon–Lieb inequality, rooted at `a∈S_y`, with separating set `S_y` and target `y`, gives

\[
C^K_{ay}\le\sum_{n\sim y}\tanh K_n\,G^{S_y}_{an}
\le\sum_{n\sim y}C^K_{an}.
\]

The exterior factor is exactly `C^K_{yy}=1`. At zero couplings the finite spin formula is continuous, so no zero-denominator current law is introduced.

Lebowitz gives `∂_{K_z}C^K_{ab}≤C^K_{ay}C^K_{bz}+C^K_{az}C^K_{by}`. In each resulting neighbor summand, shared-spin GKS and the fixed detour imply

\[
C^K_{ab}\ge C^K_{an}C^K_{nz}C^K_{zb}
\ge t^4 C^K_{an}C^K_{zb}.
\]

There are at most six terms and two orientations, so `∂_{K_z}log C^K_{ab}≤12t^{-4}`. The denominator is the same interpolating correlation throughout and is positive because `S_y` is connected. The diagonal correlation is one and has derivative zero. Increasing at most six couplings by `β` yields

\[
G^{S_y}_{ab}\ge e^{-72\beta t^{-4}}C_{ab}.
\]

This is a radius-independent finite-energy comparison derived with the available lattice detours. It is not an unsupported correlation comparison for an arbitrary graph with a cut vertex.

## 7. Perron bounds and the actual critical scale

Combining the preceding two lower bounds in each off-diagonal column gives

\[
\gamma_\beta B\le\widetilde T\le CA,
\quad B=CA-\operatorname{diag}(CA)\ge0.
\]

The diagonal of `CA` is `s_y≤6`, hence `CA≤B+6I`. Perron monotonicity gives `ρ(CA)≤ρ(B)+6`. Whenever `a∼y`, the sum defining `(CA)_{ay}` contains `C_{aa}=1`, so `B≥A`. The cube has minimum degree three, giving `ρ(B)≥3`; therefore `ρ(CA)≤3ρ(B)`. This proves the claimed factor `γ_β/3`. Symmetry of `CA` or `T̃` is not assumed. The positive adjacency entries also give irreducibility and the usual positive Perron-vector characterization of the infimum of weighted maximum-row bounds.

At `β_c`, the already audited critical finite-set flux criterion gives a fixed positive correlation mass on each of the nested free boundaries around a positive fraction of interior roots. Summing these disjoint boundaries produces row sums of order at least `R`, and the constant-vector Rayleigh quotient of the symmetric `C` gives `ρ(C)≥cR`. GKS gives `CA≥3tC`. The full-space infrared bound gives the upper row-sum estimate `ρ(CA)≤CR²`. These are the same actual-model hypotheses as in the prior operator note. The new ratio comparison transfers this interval to `T̃` without resolving its exponent.

## 8. Relation to the surviving full-source radial first moment

The own-unit far-source scale integrand has the form

\[
D_{f_N}(z)E_{\mathcal R_{N,z}}
[(q_N(p_I)-k_N)1_{\{L_d^I=0\}}],
\]

with `R` the actual complete surplus law on the prescribed infinite critical state. Its source marks, current bias `c_I−2`, full raw denominator `W_{f_N}`, and signed radial centering all remain present. The separately proved bad-event removal has an absolutely summable error even at `d=N/log(N)^γ`, `γ>1/3`; it does not estimate the displayed surviving term.

The peer operator identity differentiates the finite cube's bond coupling `β`, and tests a nonnegative boundary-degree vector. The radial identity differentiates a full-space Gaussian source width `N` at the fixed critical coupling, with the signed weight `q_N−k_N`. No identity has been given that turns the latter operation or source law into `R_rem d` or a bounded signed test of that matrix. These differences prevent directly substituting the Perron comparison or the positive pinned covariance bound into the surviving expectation.

Even if a finite-volume representation were supplied, the entrywise inequalities alone control nonnegative tests and magnitudes; they do not order the two signs of the radial centering. A sufficient new bridge would be an exact source-normalized formula for this far signed expectation in terms of the remaining matrix subtraction, followed by a cancellation or logarithmically integrable bound for that particular test. Neither the local-star extraction nor its spectral comparison provides such a formula or bound.

The matrix theorem therefore resolves a specific proposed simplification: subtracting the universal local pinned-star contribution and then optimizing a global positive norm leaves the same radius power. It does not rule out estimates using the complete remaining subtraction, a special boundary profile, a root-dependent test or another source identity. These remain legitimate research directions, with their missing first moment explicitly identified.

## 9. Frozen verification boundary

The three new files, their exact byte identities, the two already completely audited dependencies, and the primary section read are recorded in `batch14-source-pin-flux-input.json`. No mathematical executable, current truncation or graph enumeration was run. The supporting singleton manuscript describes its own checker; those execution counts are not represented as independently verified here. The arbitrary-graph transport and cube pinning arguments rest on the written proof audited above.

No change is made to the frozen complete Taylor density theorem. A separate concurrently audited growing-window pair-source theorem may improve its one-pair marginal modulus; the joint inner/exterior modulus and the fixed-positive-tilt far radial first moment require their own estimates. The original fixed-power, full-sequence non-Gaussian conformal-limit problem remains unresolved.

Formatting revision after the root's complete read: the Section 6 Simon--Lieb display now uses an explicit thin-space product between the hyperbolic tangent and exterior two-point factor. The previous comma was a display error; no proof or mathematical conclusion changed.
