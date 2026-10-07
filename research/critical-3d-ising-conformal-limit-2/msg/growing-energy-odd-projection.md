# Spin projection of a growing block energy insertion

Date: 2026-10-06. Uniform exponential moments for centered energy insertions in sourced currents extend the inherited local-odd projection theorem to a structured family whose support grows as a fixed positive power of the observation scale. The new estimate controls every fixed number of sources and overlapping energy blocks. It gives a quantitative \(L^2\) projection, convergence in every finite \(L^q\), and convergence to zero in strong \(\mathcal S'\), without a Gaussian scaling premise. The complete proof passes the [fresh independent review](growing-energy-odd-projection-review.md).

The [fixed local-odd projection](../../critical-3d-ising-conformal-limit/work/local-odd-projection.md) and [conditional quantitative mixing theorem](../../critical-3d-ising-conformal-limit/work/quantitative-current-mixing.md) are inherited inputs, not new results. The latter already treats growing observables, but its insertion constant for the energy family below grows like the block volume divided by susceptibility. The uniform centered-current estimate here removes that loss. It does not treat arbitrary growing local observables.

## Statement

Use the actual infinite-volume free critical nearest-neighbor Ising state \(P_c\) on \(\mathbb Z^3\). Assume
\[
 c(1+|x|)^{-p}\le G_c(x)\le C(1+|x|)^{-p},
 \qquad 1<p<\frac32,\qquad
 \chi_R=R^{3-p},\qquad A_p=\frac{1728p^2}{(p-1)^7}.
 \tag{1}
\]
For an integer \(R\ge1\) and real bond coefficients \(|b_e|\le B\), supported on edges with both endpoints in \(\Lambda_R\), define
\[
 Z_R(b)=\chi_R^{-1}\sum_e b_e[\sigma_{u_e}\sigma_{v_e}-G_c(u_e-v_e)],
 \qquad O_R=\sigma_0Z_R(b).
 \tag{2}
\]
Centering is always in the original critical state. Coefficients may vary arbitrarily with \(R\) and with the observation scale.

Let \(\mathbf P_c^S\) denote the original current law with even source set \(S\). These are full integer current counts, not parity configurations and not a component with sourceless augmentation. Set
\[
 U_R(n)=\frac1{\beta_c\chi_R}\sum_e b_e[n_e-\beta_cG_c(u_e-v_e)],
 \qquad \lambda_R=\mathbf E_c^{0\infty}U_R,\qquad
 D_R=O_R-\lambda_R\sigma_0.
 \tag{3}
\]
The IIC expectation exists and satisfies \(|\lambda_R|\le C_B\), uniformly in \(R,b\). The count centering in (3) is the original sourceless mean \(\beta_cG_c(e)\), not generally the mean under the sourced law.

For every fixed Schwartz \(f\), all sufficiently large real \(N\), and
\[
 1\le R\le N^{1/(4A_p)},\qquad
 \mathcal D_{N,R}(f)=N^{-3+p/2}\sum_x f(x/N)\tau_xD_R,
 \tag{4}
\]
one has
\[
 \boxed{
 E_c|\mathcal D_{N,R}(f)|^2
 \le C_{B,f}\left[
 N^{-(3-p)/2}+
 \frac{(1+\log\log N)^2}{\sqrt{\log N}}\right].
 }
 \tag{5}
\]
The translation \(\tau_x\) moves the whole block observable. Constants are uniform in the allowed radius and coefficient array. For every family \(R=R_N,b=b_N\) obeying (4), the residual tends to zero in every finite \(L^q\) on each Schwartz test, all fixed mixed residual moments vanish, and the residual fields converge in law to zero in strong \(\mathcal S'(\mathbb R^3)\). Neither convergence of the spin field nor convergence of \(\lambda_{R_N}\) is asserted.

## Imported input

The accepted [native energy estimate](native-energy-independence.md#energy-exponential-moment), which needs only the upper power bound and no Gaussian premise, supplies
\[
 \sup_{R,b}E_c e^{\eta_B|Z_R(b)|}\le C_B
 \tag{6}
\]
for bounded signed profiles in one radius-\(R\) block. Translation invariance and Hölder give the corresponding bound for any fixed number of translated blocks, including overlaps.

Write \(G_c(S)=E_c\sigma_S\), with \(G_c(\varnothing)=1\). Every finite even correlation is strictly positive. For \(|S|=2r\), ordinary Ising pairing and GKS give
\[
 G_c(S)\le\sum_\pi\prod_{\{a,b\}\in\pi}G_c(a-b),
 \qquad
 G_c(S)\ge\prod_{\{a,b\}\in\pi}G_c(a-b)
 \quad\hbox{for each pairing }\pi.
 \tag{7}
\]
Repeated labels are reduced by symmetric difference when specifying current sources. The ordinary pairing bound on a labeled spin product continues to include its repeated labels.

## Uniform source response

Let \(D\) be a union of \(k\) translated radius-\(R\) boxes, and let \(A_D\) be the adjacency matrix of their internal bonds, counted once. For neighboring \(u,v\), the two-sided power bounds and triangle inequality imply
\[
 \frac{G_c(a-u)G_c(v-b)}{G_c(a-b)}
 \le C\big[(1+|a-u|)^{-p}+(1+|v-b|)^{-p}\big].
 \tag{8}
\]
Indeed, unless \(|a-b|\) is bounded, at least one numerator distance is a fixed fraction of it; the bounded case is absorbed by the same constants. Either displayed power has sum at most \(C\chi_R\) over any translated radius-\(R\) box, uniformly in its other endpoint. Therefore
\[
 G_cA_DG_c\le M_{k,R}G_c\quad\hbox{entrywise},
 \qquad M_{k,R}\le C_k\chi_R.
 \tag{9}
\]
This is uniform in all endpoint positions, including coincident endpoints.

For precision, work first in a finite free outer graph \(H\), and restrict its covariance matrix to the block vertices and the finitely many endpoints of interest. Heating the selected bonds by \(t\ge0\), GKS and the zero-field Lebowitz inequality give
\[
 0\le C_H'(t)\le C_H(t)A_DC_H(t)
 \quad\hbox{entrywise}.
\]
Let \(C_0\) be the infinite critical covariance restricted to this finite index set. Initially \(C_H(0)\le C_0\). The positive quadratic matrix differential equation is cooperative in its entries. Its solution with initial value \(C_0\) is
\[
 Q(t)=C_0+\sum_{j\ge1}t^j(C_0A_D)^jC_0,
 \qquad Q'=QA_DQ.
\]
By (9) and multiplication by nonnegative matrices,
\((C_0A_D)^jC_0\le M_{k,R}^jC_0\). Differential comparison gives
\[
 G_{H,t}(a,b)\le Q(t)_{ab}
 \le\frac{G_c(a-b)}{1-tM_{k,R}},
 \qquad tM_{k,R}<1.
 \tag{10}
\]
All matrices here are finite. No inverse of an infinite critical covariance operator is used.

Exhaust \(H\) with the blocks and endpoints fixed. Heating by at most \(c_k/\chi_R\) gives \(G_{\rm heat}(a,b)\le2G_c(a-b)\), uniformly in all endpoints. If a real coupling array \(J\) differs from \(\beta_c\) only in these blocks, remains positive, and satisfies \(\sup_e|J_e-\beta_c|\le c_k/\chi_R\), GKS bounds its source correlation by that all-positive heating. Apply (7) in the heated and critical states to obtain
\[
 \boxed{0<G_J(S)/G_c(S)\le C_{k,m}\quad (|S|\le2m).}
 \tag{11}
\]
For the empty source set the ratio is one; for \(2r\) sources a bound \(2^r(2r-1)!!\) suffices. Source locations are arbitrary. Only this source factor may be bounded by positive heating: the signed centered partition ratio below must retain its exact coupling change.

## Centered count exponential moment

Let \(b^1,\ldots,b^k\) be bounded signed profiles in translated radius-\(R\) blocks, possibly overlapping. Put
\[
 U_j=(\beta_c\chi_R)^{-1}\sum_e b_e^j[n_e-\beta_cG_c(e)],
 \quad h_e=\chi_R^{-1}\sum_j\theta_jb_e^j,
 \quad J_e=\beta_c e^{h_e/\beta_c},\quad \Delta J_e=J_e-\beta_c,
 \tag{12}
\]
where \(G_c(e)=G_c(u_e-v_e)\). Comparing current source partition functions gives exactly
\[
 \mathbf E_c^S e^{\sum_j\theta_jU_j}
 =\frac{G_J(S)}{G_c(S)}
 E_c e^{\sum_e\Delta J_e[\sigma_{u_e}\sigma_{v_e}-G_c(e)]}
 \exp\!\left\{\sum_e(\Delta J_e-h_e)G_c(e)\right\}.
 \tag{13}
\]
The last centering correction is essential. On a sufficiently small fixed real parameter cube,
\[
 |\Delta J_e-h_e|\le C|h_e|^2,\qquad
 \sum_e|h_e|^2\le C_{k,B}R^3\chi_R^{-2}
 =C_{k,B}R^{2p-3}\le C_{k,B}.
 \tag{14}
\]
The exact centered spin expectation in (13) is bounded by (6) and Hölder. With overlaps, assign each selected edge to one block containing it; on that block \(\chi_R\Delta J_e\) is bounded by \(C_{k,B}\max_j|\theta_j|\). Choose the cube small enough for (6) after Hölder. This preserves the signs in the centered expectation. Equation (11) bounds the source factor. Summing over the finitely many parameter sign choices consequently proves
\[
 \boxed{
 \mathbf E_c^S\exp\!\left(\eta\sum_{j=1}^k|U_j|\right)\le C
 \quad (|S|\le2m).
 }
 \tag{15}
\]
Here \(\eta,C\) depend on \(k,m,B\) and the power constants, but not on \(R\), block centers, overlaps, profiles, or source locations.

The identities start in finite free volume. At fixed support and sources, take exhaustion before varying those data. In (10), the heated numerator is bounded against the infinite critical covariance; no uniform lower bound on a finite-volume source denominator is assumed. After exhaustion, (7) supplies the denominator comparison. Equivalently, for any fixed source set the finite denominator is eventually at least half its positive infinite value, with a threshold allowed to depend on that set. The same bounds at slightly larger parameters supply uniform integrability of the local count exponentials, passing (13) to the infinite sourced law. The resulting constants in (15) are uniform after passage. Taking the local IIC limit with \(R\) fixed then proves the existence and uniform bound of \(\lambda_R\).

## Overlapping spin insertion

Ordinary count products do not represent overlapping spin-energy insertions: repeating an edge requires falling factorials. The following analytic argument includes those corrections exactly.

For the corresponding spin energies \(Z_1,\ldots,Z_k\), define
\[
 F_S(\mathbf z)=
 \frac{E_c[\sigma_S\exp(\sum_jz_jZ_j)]}{G_c(S)},
 \qquad w_e=\chi_R^{-1}\sum_jz_jb_e^j.
\]
At fixed \(R\), \(F_S\) is entire because its spin observables have finite support. The exact source identity with additive complex couplings is
\[
 F_S(\mathbf z)=e^{-\sum_ew_eG_c(e)}
 \mathbf E_c^S\prod_e(1+w_e/\beta_c)^{n_e}.
 \tag{16}
\]
On a fixed small polydisk, \(|w_e|\le\beta_c/2\). Set \(r_e=\beta_c\log|1+w_e/\beta_c|\). Taking absolute values gives
\[
 |F_S(\mathbf z)|
 \le e^{\sum_e(r_e-\operatorname{Re}w_e)G_c(e)}
 \mathbf E_c^S e^{\sum_er_e[n_e/\beta_c-G_c(e)]}.
 \tag{17}
\]
Now \(|r_e-\operatorname{Re}w_e|\le C|w_e|^2\), whose sum is bounded as in (14). The real profile \(\chi_Rr_e\) is uniformly small on the same fixed union of blocks; assigning edges to blocks and applying (15) bounds the last factor. This real exponential domination also justifies (16) through free exhaustion. Thus \(F_S\) is uniformly bounded on a polydisk depending only on \(k,m,B\). Cauchy's derivative formula proves
\[
 \boxed{
 \left|E_c\!\left[\sigma_S\prod_{j=1}^kZ_j\right]\right|
 \le C_{k,m,B}G_c(S).
 }
 \tag{18}
\]
This includes coincident centers, overlapping supports, repeated edges, and repeated anchor labels after source reduction.

In particular,
\[
 |E_c[D_R\,\tau_xD_R]|\le C_BG_c(x)
 \quad\hbox{for every }x,R.
 \tag{19}
\]
Apply (18) to any fixed even number of translated residuals, use \(|\lambda_R|\le C_B\), and then apply ordinary pairing to their anchor spins. Expansion with absolute values gives
\[
 E_c\left|\sum_xw_x\tau_xD_R\right|^{2m}
 \le C_{m,B}
 \left(\sum_{x,y}|w_xw_y|G_c(x-y)\right)^m
 \tag{20}
\]
for absolutely summable real \(w\). Prove it first for finite support and then take the absolutely summable limit at fixed \(R\). Constants are uniform in \(R,b\), but may grow with \(m\); no Gaussian exponential-moment envelope for the smeared growing composite is claimed.

## Quantitative separated-window estimate

The inherited conditional current-mixing theorem gives
\[
 \varepsilon(n,L)\le C[\log(L/n)]^{-1/2},
 \qquad n^{A_p}\le L,
 \tag{21}
\]
for inner/outer event mixing and both source-independence statements. It applies to the full current-count sigma-fields. The inner restriction is within this total-variation error of its IIC restriction after the remote source escapes. The inner/outer assertion is event mixing, not total-variation comparison of their joint law to a product.

This is the deduction in [quantitative-current-mixing.md](../../critical-3d-ising-conformal-limit/work/quantitative-current-mixing.md), under the two-sided power hypothesis (1), not an unconditional quantitative theorem in dimension three. It uses the actual backbone decomposition and the sourceless law on the deleted graph:
\[
 \mathbf P_D^\varnothing[v\leftrightarrow w]\le G_D(v,w)^2\le G_c(v-w)^2,
 \qquad
 \mathbf P_D^\varnothing[\operatorname{Ann}(a,b)\text{ crossed}]
 \le Ca^2b^{-2(p-1)}.
\]
Its crossing errors are
\[
 C\{r^2m^{-p}+n^2r^{-2(p-1)}
       +M^pR_0^{-2(p-1)}+R_0^2L^{-2(p-1)}\}.
\]
The explicit separated power scales and two nested source comparisons in that note give \(A_p\). No polynomial FK one-arm bound is inserted. The imported decomposition is checked against the archived [ADC proof of Lemma 6.7](../../critical-3d-ising-conformal-limit/input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex) and [Panis deleted-backbone comparison](../../critical-3d-ising-conformal-limit/input/arxiv/2406.15243v2/source/SusceptibilityV1.tex); their higher-dimensional numerical powers are recomputed in the inherited conditional note, not used unchanged in dimension three.

When the two translated bond windows are disjoint, factorial insertion has no repeated edge and gives exactly
\[
 \frac{E_c[D_R\,\tau_xD_R]}{G_c(x)}
 =\mathbf E_c^{0x}[(U_0-\lambda_R)(U_x-\lambda_R)].
 \tag{22}
\]
The one-insertion identity is \(E_c[O_R\sigma_x]/G_c(x)=\mathbf E_c^{0x}U_0\). Translating the second window by \(-x\) changes its sources to \(0,-x\), so its IIC amplitude is the same \(\lambda_R\).

Apply (21) with inner radius \(R\) and outer cutoff comparable to \(|x|_\infty/2\), leaving the second window outside. Truncating each count insertion at height \(T\), layer-cake integration of event mixing costs \(C\varepsilon T^2\). The joint exponential bound (15) controls discarded product tails by \(Ce^{-cT}\), after reducing \(c\) if needed. Source independence controls each marginal mean relative to \(\lambda_R\) in the same way. Taking \(T\) proportional to \(1+\log(1/\varepsilon)\) gives
\[
 |E_c[D_R\,\tau_xD_R]|
 \le C_BG_c(x)\,\varepsilon[1+\log(1/\varepsilon)]^2,
 \qquad R^{A_p}\le |x|_\infty/2.
 \tag{23}
\]
Fixed lower cutoffs and harmless rounding are absorbed by increasing the final \(N\) threshold. Formula (22) is used only for disjoint windows; (16)--(19) treat overlap with its exact factorial correction.

## Field estimate

Split the covariance sum in (4) at \(|x-y|_\infty=N^{1/2}\). By (19), Cauchy--Schwarz, and a Schwartz lattice sum, the smaller-displacement contribution is at most
\[
 C_{B,f}N^{-6+p}N^3
       \sum_{|z|_\infty\le N^{1/2}}G_c(z)
 \le C_{B,f}N^{-(3-p)/2}.
\]
If \(R\le N^{1/(4A_p)}\), each larger displacement satisfies (23) for sufficiently large \(N\), and its error factor is bounded by
\(C_B(\log N)^{-1/2}(1+\log\log N)^2\). Finally, the power envelope and a Schwartz lattice convolution give
\[
 N^{-6+p}\sum_{x,y}|f(x/N)f(y/N)|G_c(x-y)\le C_f.
 \tag{24}
\]
These estimates prove (5). Spin-flip symmetry makes the residual centered.

Equations (20) and (24) give every uniform fixed even moment of the smeared residual. Interpolation with (5) yields every finite \(L^q\) convergence; Hölder gives all fixed mixed residual moments. The ordinary spin moment bounds also permit spin smears in such a product: its expectation tends to zero whenever at least one factor is a residual. Equation (24) can be bounded by one common Schwartz seminorm, for example a constant times \(\sup_u(1+|u|)^s|f(u)|\) squared with \(s>3\). Thus the residual characteristic functionals are equicontinuous and converge pointwise to one. The strong-dual Schwartz-space Lévy criterion used in the inherited field compactness argument proves convergence in law to zero in strong \(\mathcal S'\).

## Scope

The new input is uniform control of centered thermal count insertions under bounded numbers of original sources, with exact overlap handling. It removes the inherited growing insertion-norm loss for this structured family and permits a fixed positive power of \(N\). The small exponent in (4) is deliberately nonoptimal.

The blocks remain microscopic relative to \(N\). The theorem proves neither \(\lambda_R\to0\), a limit for \(\lambda_R\), energy-variance vanishing, a macroscopic response lower bound, nor Gaussian exclusion. Its count bound does not supply a mass lower bound for a native or augmented current component.

The number of blocks and source labels is fixed in every exponential estimate; no bound for an unbounded source sector produced by adaptive exploration follows.

The subsequent [rooted thermal response theorem](rooted-thermal-response.md), with [independent review](rooted-thermal-response-review.md), gives a decaying power lower bound on the unit-box coefficient and controls the actual additive thermal amplitude through a positive finite-current bridge projection. It does not remove this theorem's separation condition or establish a nonvanishing coefficient.

The later [thermal count factorization theorem](thermal-count-factorization.md), checked in [its independent review](thermal-count-factorization-review.md), imports the newly proved unconditional full joint-count TV estimate. Under this note's unchanged energy hypotheses, it extends the residual conclusion to every \(R_N=o(N^{1/600})\), with the explicit extra variance term \((R_N^{600}/N)^{3-p}\). It also controls the complete locally tilted count law and its averaged conditional law given the actual perturbed exterior. The original power assumption remains needed for the likelihood moments; the new current-mixing input alone needs no such assumption.
