# Contact contribution and a separated-block witness

Date: 2026-10-07. Status: proved below from the stated finite-moment and correlation inequalities; independent review is recorded separately. No critical exponent, scaling limit, or conformal symmetry is assumed in the lattice theorem.

All cumulant and variance statements use a spin-flip-symmetric state, hence zero odd moments. Finite zero-field free measures and the target critical free state have this property. Proposition 2 itself only needs translation invariance, a nonnegative two-point function, and finite second moments; this weaker scope should not be confused with the assumptions of the fourth-cumulant conclusions.

## 1. Three normalizations

Write \(G_{ij}=\langle\sigma_{x_i}\sigma_{x_j}\rangle\),
\(C=G_{12}G_{34}\), \(W=G_{13}G_{24}+G_{14}G_{23}\), and

\[
 U_4=\langle\sigma_1\sigma_2\sigma_3\sigma_4\rangle-C-W,
 \qquad E_{12;34}=\operatorname{Cov}(\sigma_1\sigma_2,\sigma_3\sigma_4).
\]

Thus \(-U_4=W-E_{12;34}\). In a zero-field ferromagnetic Ising model,

\[
 0\le -U_4\le W. \tag{1}
\]

The first inequality is Lebowitz; the second is GKS for the two even spin monomials. Both allow repeated source labels. They pass to any free-boundary infinite-volume limit for fixed finitely many sites. The current representation provides a second normalization when \(C>0\):

\[
 \frac{-U_4}{2C}
 =\mathbb P^{\{1,2\},\{3,4\}}(x_1\leftrightarrow x_3).
 \tag{2}
\]

Here source sets use parity cancellation, and the event is in the union of the two currents. In contrast, the even-channel deficit is

\[
 d_{12;34}=\frac{-U_4}{W}=1-\frac{E_{12;34}}{W},\qquad 0\le d_{12;34}\le1. \tag{3}
\]

A uniform bound on (3) for microscopic pairs is not a uniform bound on (2). Their exact ratio is \(W/(2C)\). A smeared field has a third normalization, \(-\kappa_4(M)/(2\langle M^2\rangle^2)\), and sums over four source positions. The theorem below quantifies the mass lost when some of those positions remain microscopically close.

Primary reference for the current convention and (2): Aizenman--Duminil-Copin, arXiv:1912.07973v4, §3.1--3.2, especially (3.8)--(3.11). Its four-dimensional Gaussianity theorem is not used here. Equation (1)'s upper bound is also a direct GKS consequence, so no estimate on a current intersection is needed for the contact theorem.

## 2. An exact endpoint bound

Let \(w_x\ge0\) have finite nonempty support and set

\[
 M_w=\sum_xw_x\sigma_x,\quad V_w=\langle M_w^2\rangle,
 \quad h_x=\sum_y w_yG(x,y),\quad
 \nu_w(x)=\frac{w_xh_x}{V_w}. \tag{4}
\]

Since \(G\ge0\), \(G(x,x)=1\), and some weight is positive, \(V_w>0\) and \(\nu_w\) is a probability measure. It is the one-endpoint marginal of the covariance-weighted pair distribution \(w_xw_yG(x,y)/V_w\).

For a set \(A\) of ordered quadruples define its contribution to the normalized fourth defect by

\[
 \delta_w(A)=\frac{1}{2V_w^2}
 \sum_{(x_1,x_2,x_3,x_4)\in A}
 \left(\prod_{i=1}^4w_{x_i}\right)(-U_4(x_1,x_2,x_3,x_4)). \tag{5}
\]

All summands are nonnegative. For the full set of quadruples,
\(\delta_w=\delta_w(A_{\rm all})=-\kappa_4(M_w)/(2V_w^2)\).

**Proposition 1 (one near pair).** For any distance relation \(R\subseteq V\times V\),

\[
 \delta_w\{(x_1,x_2)\in R\}
 \le\sum_{(x,y)\in R}\nu_w(x)\nu_w(y). \tag{6}
\]

**Proof.** Use (1) with the near pair in positions 1 and 2. Summing either cross pairing over positions 3 and 4 gives
\(w_xw_yh_xh_y\). The two pairings cancel the factor two in (5), giving (6). This is an inequality for the actual contribution, not only for a proposed lower estimate. No independence of spins or of current endpoints has been asserted. The product probability on the right is just the algebraic sum resulting from the two cross contractions. ∎

On \(\mathbb Z^d\), let \(A_r\) be the set of quadruples with at least one pair at \(\ell^\infty\) distance at most \(r\), where \(r\ge0\) is an integer. The union bound over six pairs yields

\[
 \boxed{\quad
 \delta_w(A_r)\le6\sum_x\nu_w(x)\nu_w(B_\infty(x,r))
 \le6(2r+1)^d\|\nu_w\|_\infty.
 \quad} \tag{7}
\]

## 3. No exponent is needed to control the endpoint atom

Assume only that the spin state is translation invariant and \(G\ge0\). Let
\(Q_L=\{0,\ldots,L-1\}^d\), \(M_L=\sum_{x\in Q_L}\sigma_x\), and
\(V_L=\langle M_L^2\rangle\). All assertions below also apply to translation-invariant periodic spin fields viewed on \(\mathbb Z^d\); coincident random variables at different periodic labels do not affect Cauchy--Schwarz.

**Proposition 2 (uniform atom bound).** For the indicator weight of \(Q_L\),

\[
 \boxed{\|\nu_L\|_\infty\le \frac{4^d}{L^d}.} \tag{8}
\]

**Proof.** Tile \(Q_{2L}\) by \(2^d\) translates of \(Q_L\). The triangle inequality in \(L^2\), together with translation invariance, gives

\[
 V_{2L}\le4^dV_L. \tag{9}
\]

On the other hand, the exact overlap formula gives

\[
 V_{2L}=\sum_{z\in\mathbb Z^d}
 \prod_{j=1}^d(2L-|z_j|)_+\,G(z)
 \ge L^d\sum_{\|z\|_\infty\le L-1}G(z). \tag{10}
\]

Nonnegativity of \(G\) is used in this lower bound. For every \(x\in Q_L\),
\(h_x\le\sum_{\|z\|_\infty\le L-1}G(z)\).
Combining (9)--(10) and dividing by \(V_L\) proves (8). In particular this proof neither assumes susceptibility doubling nor obtains it by presupposing a power law. ∎

**Corollary 3 (microscopic contact vanishes).** In this state,

\[
 \boxed{\delta_L(A_r)\le6\,4^d\left(\frac{2r+1}{L}\right)^d.} \tag{11}
\]

For \(r_L=o(L)\), the right side tends to zero. The conclusion holds at criticality, at high temperature, or in a symmetric ordered state, whenever the specified translation-invariant zero-field Ising inequalities hold. The dimension only enters the volume ratio and the explicit constant. For the target model \(d=3\), (11) reads \(\delta_L(A_r)\le384((2r+1)/L)^3\). The constant is deliberately coarse; its size does not affect the vanishing conclusion.

This proves that a scale-independent pointwise deficit for nearest-neighbor pairs cannot by itself survive summation into a nonzero block fourth amplitude. Even the **entire actual** contribution of all \(r_L=o(L)\) contacts disappears. A successful use of microscopic fusion must therefore establish a further estimate transferring it to pairs whose separation is a fixed positive fraction of the observation scale, or to some other collection carrying nonvanishing endpoint mass.

## 4. Smooth weight and the target field

The atom bound extends to \(w_x=f(x/L)\), where \(f\ge0\) is a fixed, nonzero smooth function of compact support. Such an \(f\) is a Schwartz test function as required by the problem.

Choose a cube containing the support, a smaller cube where \(f\ge m>0\), and \(M\ge\|f\|_\infty\). For all sufficiently large \(L\), the inner cube contains an integer translate of \(Q_n\) with \(n\ge bL\) for a fixed \(b>0\); the support difference set is contained in \(\{\|z\|_\infty\le AL\}\). Choose a fixed integer \(k\) so that \(kn\ge2AL+2\). Positivity, the overlap formula, and tiling by \(k^d\) translates give

\[
 V_w\ge m^2V_n,\qquad
 w_xh_x\le M^2\sum_{\|z\|_\infty\le AL}G(z)
 \le \frac{M^2 V_{kn}}{(kn/2)^d}
 \le\frac{M^2k^{2d}V_n}{(kn/2)^d}.
 \tag{12}
\]

Consequently \(\|\nu_w\|_\infty\le C_fL^{-d}\), and

\[
 \delta_{f,L}(A_{r_L})\le C_f'\left(\frac{r_L+1}{L}\right)^d\longrightarrow0
 \qquad(r_L=o(L)). \tag{13}
\]

Multiplying all weights by the field normalization \(cL^{\Delta_\sigma-d}\) does not change \(\nu_w\) or \(\delta_w\). If the second moments of the resulting fields stay bounded, the **unnormalized** fourth-cumulant contact contribution also vanishes, by multiplying (13) by \(2\operatorname{Var}(\Phi_{1/L}(f))^2\). This last implication uses bounded second moments, not their currently unproved convergence or a claimed exponent.

Conversely, if a subsequence has \(\delta_{f,L}\ge\varepsilon>0\), one may choose a fixed small \(\rho>0\) so that the contact bound at \(r=\lfloor\rho L\rfloor\) is below \(\varepsilon/2\). At least \(\varepsilon/2\) of the normalized defect must then come from quadruples with **all six separations** greater than \(\rho L\). This is a mass statement. It does not establish a uniform pointwise estimate on those quadruples.

### Fixed separated tests can be extracted

The following improvement arose in [independent review](review-contact-normalization.md), §7. It extracts a fixed geometry without assuming pointwise regularity.

**Proposition 4.** Under the preceding positive-defect subsequence assumption, there are four fixed nonnegative functions \(f_1,\ldots,f_4\in C_c^\infty\), with \(f_i\le f\) and pairwise separated supports, a further subsequence, and constants \(c_0,\eta_0>0\) such that

\[
 -\kappa_4(M_{f_1,L},M_{f_2,L},M_{f_3,L},M_{f_4,L})
 \ge c_0V_{f,L}^2,
 \qquad W_L\ge c_0V_{f,L}^2,
 \qquad E_L\le(1-\eta_0)W_L. \tag{13a}
\]

Here \(W_L,E_L\) have the four-block meaning defined in §5.

**Proof.** Choose \(\rho\) as above, and a finite nonnegative smooth partition of unity \(\theta_1,\ldots,\theta_N\) on a neighborhood of \(\operatorname{supp}f\), each with support of \(\ell^\infty\) diameter at most \(\rho/4\). Set \(f_i=f\theta_i\). For a lattice quadruple with all distances greater than \(\lfloor\rho L\rfloor\), the rescaled distances are greater than \(\rho\): the unscaled distances are integers. Every nonzero term of the partition expansion therefore uses four supports at pairwise distance at least \(\rho/2\). Let \(S\) be the fixed finite collection of such ordered index tuples. Positivity of \(-U_4\) permits extending each restricted sum to all source positions, so

\[
 \sum_{(i_1,i_2,i_3,i_4)\in S}
 \frac{-\kappa_4(M_{f_{i_1},L},M_{f_{i_2},L},M_{f_{i_3},L},M_{f_{i_4},L})}
 {2V_{f,L}^2}\ge\varepsilon/2.
\]

Since \(|S|\le N^4\), finite pigeonhole gives one fixed tuple on a further subsequence, with mixed defect at least \(c_0V_{f,L}^2\), where \(c_0=\varepsilon/N^4\). For those four tests, positivity and \(f_i\le f\) imply \(C_{ij}\le V_f\), hence \(W\le2V_f^2\). GKS gives \(E\ge0\), so \(W\ge-\kappa_4\ge c_0V_f^2\), and \(-\kappa_4/W\ge c_0/2\). Take \(\eta_0=c_0/2\). ∎

Finite pigeonhole only supplies the further subsequence. It does not prove a single tuple works at every scale, or that the original positive-defect subsequence exists. The statement clarifies that a nonvanishing fourth amplitude, if obtained, can be witnessed on fixed separated smooth supports rather than being supported only on lattice contacts.

## 5. A quantitative witness using four fixed tests

Let \(M_i\) be four nonnegative-weight spin sums, and write

\[
 C_{ij}=\langle M_iM_j\rangle,\quad V_i=C_{ii},\quad
 W=C_{13}C_{24}+C_{14}C_{23},\quad
 E=\operatorname{Cov}(M_1M_2,M_3M_4).
\]

Expansion into spin monomials gives

\[
 -\kappa_4(M_1,M_2,M_3,M_4)=W-E\ge0. \tag{14}
\]

Assume that an actual lattice estimate supplies

\[
 E\le(1-\eta)W,\qquad \eta>0,\quad W>0. \tag{15}
\]

For \(M=\sum_{i=1}^4M_i\), every mixed fourth cumulant in its multilinear expansion is nonpositive, including terms with repeated block labels. The 24 permutations involving all four blocks therefore imply

\[
 -\kappa_4(M)\ge24\eta W,\qquad
 \frac{-\kappa_4(M)}{2\operatorname{Var}(M)^2}
 \ge\frac{12\eta W}{(\sum_{i=1}^4\sqrt{V_i})^4}. \tag{16}
\]

The denominator bound is Cauchy--Schwarz. For four unit-variance block variables whose four cross-pair correlations are at least \(\rho>0\), (16) gives \(\delta(M)\ge3\eta\rho^2/32\).

For the target field, take \(M_i=\Phi_a(f_i)\) with fixed nonnegative \(f_i\in C_c^\infty\). If their second and fourth mixed moments converge, \(W_a\to W_*>0\), and (15) holds uniformly for all small \(a\), then

\[
 \kappa_4\!\left(\Phi\!\left(\sum_i f_i\right)\right)
 \le-24\eta W_*<0. \tag{17}
\]

Thus the fixed real Schwartz test \(\sum_i f_i\) witnesses non-Gaussianity. This is a sufficient implication, not a construction of the limit. The estimates (15), positive cross covariance limits, full-sequence moment convergence, the pure-power normalization, OS regularity, and Möbius covariance remain separate tasks.

## 6. Research consequence

The microscopic edge-insertion result in [even-fusion.md](even-fusion.md) supplies strict (3) on actual local bonds. The contact theorem proves why that result needs a mesoscopic transfer step before it can enter (15) for fixed continuum supports. [planar-method.md](planar-method.md) proposes a pair-specific conditional-projection estimate for precisely that step. No numerical value of \(\Delta_\sigma\) or \(\Delta_\varepsilon\) appears in (6)--(17).

## Source

- M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models*, arXiv:1912.07973v4 (2021), https://arxiv.org/html/1912.07973v4, §3 for finite-current identities; the proof above uses the elementary GKS/Lebowitz signs and rederives its normalization, tiling, and summation steps.
- The complete target is [input/problem.md](../input/problem.md). The statements in this note do not alter its quantifiers.
