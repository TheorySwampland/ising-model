# Batch 20 read-only audit: relative deletion, visited loss, and anisotropic contact

Audit date: 2026-10-07. Auditor: Ising 3.3.2 child `early_unit_audit`. This is a written-proof audit, with all source copies outside the repository. No repository file, other unit, remote branch, or forum record was modified.

## 1. Source boundary and conclusions

The original requested boundary was `36721ad31a54f84965e18069de05c8c2c9e664d6`. The final boundary for this audit is **`ebb004c0d9f62e2e27cd89c79249941493201241`**, the actual parent of own batch 19. All six final main/review files and nine necessary repository dependencies were fetched at that fixed ref and checked against their Git blob hashes. The manifest is `batch20-minus2/source-manifest.json`. Original 367 copies and their manifest remain separately available.

The two contact files have identical blobs at 367 and ebb. The relative-defect change at ebb adds that the star example has zero endpoint forcing, corrector, and corrector energy at **every nonextinct history time**, with each remainder's own normalization. This addition is correct by the same leaf/isolated-spin permutation symmetry. The newly added visited-loss main and review were read in full. No later head is an input.

| Question | Audited answer | Exact scope |
|---|---|---|
| Is own `true-deletion-horizon.md` candidate H24, `E_Q[D_A/V_A] <= D/V`, proved? | **No.** | The relative theorem controls paths using an unnormalized-defect supermartingale and a deterministic lower comparison. The visited theorem controls loss after one-vertex visitation. Neither proves this randomly normalized one-step contraction. |
| Is a macroscopic positive lower bound on physical surviving-pair loss `Gamma_N` obtained? | **No.** | The new results retain a possibly vanishing initial defect. Neither an isotropic covariance-drop lower bound nor a positive scale-independent Binder bound is supplied. |
| Does the published contact theorem meet 3.3.5's hypothesis HQ? | **Yes.** | Its equation (42) uses exactly the same symmetric, trace-free bond field and all finite coefficient arrays. Complex arrays follow by polarization. The actual critical model theorem discharges this particular hypothesis of the previously audited 3.3.5 transfer. |
| What is new on the deletion route? | Two-sided relative history persistence, and a visit-conditioned loss identity with a fixed Gaussian-core estimate. | Relative persistence is sufficient on `m T/(DV) -> 0`; `m sqrt(delta) -> 0` follows from scalar Lee--Yang. The visited result does not improve that horizon. |
| What is new on the bond route? | A positive ordinary contact coefficient, a quadratic Fourier remainder, an exact Dirichlet bound, and axial second-order information. | These are actual covariance results. The separated OS conclusions are upper bounds; the transverse-first limit is not a compact three-dimensional source limit. |

The historical statement in the 731-based batch 19 audit that HQ's main proof was unavailable at that boundary remains a historical source statement. **It is not the current status:** the main proof and review are now published and were fully read here.

## 2. Relative fourth-defect persistence

Main: `research/critical-3d-ising-conformal-limit-2/msg/relative-deletion-defect.md`, final blob `6febd0c7eb433a039d7cfc3addb35535e0b26015`; review blob `dc858d173b9dd2998fe2063fdc73664816a13dad`. Main equations (1)--(28), both sharpness examples, exhaustion discussion, and the complete review were independently reconstructed.

### 2.1 Deterministic input and constants

For a finite free zero-field pair ferromagnet and unchanged nonnegative source, write

\[
V=EM^2,\qquad D=-\kappa_4(M)>0,\qquad T=\kappa_6(M)>0,
\qquad \delta=D/(2V^2).
\]

A genuine induced remainder is a simultaneous nonnegative coupling/source weakening. The imported magnetic theorem, from 3.3.1 `work/magnetic-resolvent-defect-persistence.md` blob `b4f2d23e84d25ab57415459d223c74e995b8860c`, gives

\[
\widetilde D\ge Dg\!\left(\frac{3T(V-\widetilde V)}{10D^2}\right),
\qquad g(z)=(1-\sqrt z)_+^2.
\tag{A1}
\]

Its finite proof passes. For the paired Lee--Yang product with power sums `S_j=sum r_k^j`,

\[
V=2(B+S_1),\quad D=12S_2,\quad T=240S_3,
\qquad \frac{10D^2}{3V}\le T\le\frac{10}{\sqrt3}D^{3/2}.
\tag{A2}
\]

The `r_k^2/S_2`-weighted Jensen inequality applied to `(1+t^2r)^{-1}` yields

\[
Vt-Dt^3/6\le m(t)
\le Vt-\frac{Dt^3}{6[1+Tt^2/(20D)]}.
\]

GKS gives `m_tilde(t)<=m(t)` for `t>=0`, including the decreased coefficients in the source observable itself. Comparing the weaker model's lower response with the original upper response and optimizing `1/(1+x)-z/x` proves (A1), with exactly `z=3T(V-V_tilde)/(10D^2)`. This uses magnetization order, not fourth-cumulant coupling monotonicity or an order of zeros.

For the finite-source use required here the scalar product can be justified directly: `|M|<=sum w` gives an even entire moment generating function of order at most one; multivariate Lee--Yang puts its zeros on the imaginary axis; ordinary Hadamard factorization at this order, followed by pairing, gives the product with `B=0` and `sum r_k<infinity`. Thus the finite proof does not need to infer genus one or square-summability merely from a general order-two bound. Newman--Wu's Section 1 weighted Lee--Yang statement and Proposition 13 were checked in the published primary source; the present audit makes no assertion that the short generic order-two Hadamard argument alone proves that proposition in its full generality. See [Newman--Wu, CMP 369 (2019)](https://link.springer.com/article/10.1007/s00220-019-03453-0), Section 1 and Proposition 13.

The magnetic main and its complete self-review were read. Its separate microscopic-hole theorem imports the older boundary screen; that full separate screen chain was not reopened here. The relative-history theorem only needs the finite deterministic comparison above, which was independently reconstructed.

### 2.2 Actual histories and bounded stopping

At time `j`, keep the original surviving source, draw the fresh source-plus-vacuum complete component in the actual remainder, and absorb extinction. Set

\[
R_j=D_j/D,\qquad v_j=V_j/V,\qquad \ell_j=1-v_j.
\]

The unchanged annealed activity theorem makes `R_j` a nonnegative supermartingale. The original variance budget is

\[
E(1-v_m^2)\le2m\delta,\qquad E\ell_m\le2m\delta.
\tag{A3}
\]

This is the earlier genuine unweighted deletion theorem, not conditioning on accepted packing. Every realized remainder is also a deterministic weakening of the initial model. If

\[
a_* =\frac{3TV}{10D^2},\quad
L_m=g(a_*\ell_m),\quad
b_m=\frac{3mT}{10DV},\quad
\varepsilon_m=1-g(b_m),
\]

then all `j<=m` satisfy `R_j>=L_m`, and convexity/decrease of `g` gives `E L_m>=g(b_m)`. The constants obey

\[
2m\delta\le b_m\le m\sqrt{6\delta}.
\]

For any stopping time `tau<=m`, optional sampling gives `E R_tau<=1`. The common pathwise floor gives `E(1-R_tau)_+<=epsilon_m`, and hence also `E(R_tau-1)_+<=epsilon_m`. This proves the stated `L^1` bound and, by stopped first upcrossing plus the same floor for downcrossing,

\[
P\!\left(\max_{j\le m}|R_j-1|>\eta\right)
\le\frac{2\varepsilon_m}{\eta}.
\tag{A4}
\]

There is no claim that `E max |R_j-1|` is controlled by the same expression, and no replacement of `E sum_{j<tau}D_j` by `D E tau`.

The normalized remaining defect satisfies `delta_j/delta=R_j/v_j^2` before extinction. On the event with maximal `|R_j-1|<=eta` and `1-v_m^2<=eta`, its maximal relative error is at most `2eta/(1-eta)`. The complement has probability at most `(2epsilon_m+2m delta)/eta`. Therefore `m T/(DV)->0` suffices for both relative histories, and `m sqrt(delta)->0` suffices with only the scalar defect available. All normalizers are identified; zero-source extinction is included in the bad event rather than divided by.

This is stronger than an absolute estimate on `D_j` when `D` is small. It is a statement about preserving an **existing** defect; it does not establish a positive initial or limiting defect. It also does not change the already proved absolute variance horizon `m delta->0` into a relative fourth-defect horizon of the same length.

### 2.3 The two sharpness examples and the ebb addition

The heavy independent-spin example has one weight `k` and `k^3` weights one:

\[
V=k^2(k+1),\quad D=2k^3(k+1),\quad
\delta=[k(k+1)]^{-1}.
\]

The actual deletion chooses a remaining site proportional to its squared coefficient. At `m` of order `k`, the heavy site is visited with nonvanishing probability while total normalized variance loss tends to zero; once it is removed, the remaining fourth defect is a vanishing fraction of the initial one. This is an actual source-deletion example, but its source is nonuniform.

The star supplement removes that particular source objection: `n` unit-source leaves, unsourced center, and `t_n=tanh(beta_n)=n^{-5/8}`. Its exact cumulants give

\[
V_n\sim n,\quad D_n\sim2n^{3/2},\quad
T_n\sim16n^{9/4},\quad \delta_n\sim n^{-1/2}.
\]

At `s` surviving leaves, the true integer-current probability of hitting the center is

\[
\frac{s t_n^2}{1+(s-1)t_n^2}.
\]

On every unforced tree edge, both currents are even and their sum is positive with probability `1-sech^2(beta_n)=t_n^2`; forced distinct-source edges are odd. This proves the transition without discarding multiplicities. Avoiding the center deletes one leaf; after a center hit, remaining sourced spins are independent. At `m=floor(c n^{1/4})`, avoidance tends to `exp(-c)`, the variance ratio still tends to one, and relative fourth-defect persistence fails on the hit event.

Leaf symmetry makes the native endpoint profile constant and hence its centered Schur forcing zero. The final ebb addition is valid: every nonextinct history remainder is another equal-coupling star or an equal-source independent-spin system, so the same forcing/corrector energy vanishes with that remainder's normalization. At extinction there is no endpoint probability space.

This obstruction permits growing degree and couplings tending to zero. It does **not** settle a bounded-degree fixed-coupling graph class, and does not furnish a counterexample for the prescribed Gaussian source in the actual critical cubic lattice.

## 3. Visited loss: exact positive information and the surviving gap

Main: `research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss.md`, blob `5643076271f091a8193151ca2ae1a05f827703af`; review blob `960e68a101120ee0bda96261af24d00cc0a3dbf6`. Main (1)--(17), including (8a), (15a), compact plateaux, and the full review pass reconstruction.

### 3.1 The exchange preserves the original current law

Let `Q` be the genuine sourced-plus-vacuum component law, `K` the full positive-support component, and `A=H\K`. Let

\[
F_x=(Gw)_x,\quad U_x=-\kappa_4(M,M,M,\sigma_x),\quad
p_x=F_x^2/V,\quad m_x=U_x/(2VF_x).
\]

The inherited occupancy and covariance deletion identities give

\[
Q(x\in K)=p_x,\qquad E_Q\ell=\delta,\qquad
E_QF_A(x)=F_x-U_x/(2V).
\]

For disjoint components `K,L`, the auxiliary **subprobability**

\[
\mu_2(K,L)=Q_H(K)\frac{V_A}{V}Q_A(L)
=\frac{B_{2,w}(K)B_{2,w}(L)Z_{H\setminus(K\cup L)}^2}
 {V^2Z_H^2}
\tag{A5}
\]

is symmetric before any normalization. Its total mass is `1-delta`. Exchanging which component contains `x`, then applying occupancy on `A`, proves the exact identity

\[
E_Q[\mathbf1_{\{x\in K\}}V_A]=E_QF_A(x)^2.
\tag{A6}
\]

At `V_A=0` the accepted weight is zero; no zero-variance component law is used. This argument does not change the unweighted `Q` in (A6). The independent replica coefficient check also passes: in the field `tw+h e_x`, the `t^2 h^2` coefficient cancels the terms involving `F_x E[M^3 sigma_x]`, retaining all repeated labels.

For `F_x>0`, put `r_x=F_A(x)/F_x` and `L_x=E_Q[ell | x in K]`. Then

\[
E r_x=1-m_x,\qquad L_x=1-E r_x^2,
\qquad 0\le r_x\le\mathbf1_{\{x\notin K\}},
\]

and therefore

\[
p_x\le m_x\le L_x\le
1-\frac{(1-m_x)^2}{1-p_x}\le2m_x-m_x^2.
\tag{A7}
\]

The middle upper bound is Cauchy--Schwarz on the avoidance event, not an independence approximation. The case `p_x=1` forces complete source extinction after that deletion by (A6), and all normalized quantities equal one. For `F_x=0`, no conditional expectation is asserted. The first selected endpoint has conditional mean loss exactly `m_x`, by polarization of the fixed-pair switching formula and the partner weights `w_b G(x,b)/F_x`; this is the inherited meaning sharpened by the visitation comparison.

### 3.2 Weighted visitation and its normalizer

On positive source support let

\[
\nu_x=w_xF_x/V,\qquad
Z(K)=\sum_{x\in K}\frac{w_x}{F_x}.
\]

Here `E_Q Z=1`, so `ZQ` is a probability measure, but it is not the original component law. The audited identity is

\[
E_Q[\ell Z]
=\sum_x\nu_xL_x
=2\delta-E_Q\sum_x\nu_x(1-r_x)^2,
\]

and its bounds are

\[
\delta\le E_Q[\ell Z]
\le2\delta-\sum_x\nu_xm_x^2\le2\delta-\delta^2.
\tag{A8}
\]

The equality uses `sum nu_x r_x=V_A/V`; merely knowing the separate means of `ell` and `Z` would not prove it.

### 3.3 Actual Gaussian core without an exponent

In the original translation-invariant critical state, set `w_N(x)=exp(-|x|^2/(2N^2))` and `H_N(x)=w_N(x)U_N(x)`. Translation invariance and coefficientwise positivity of the fourth-defect tensor give, by translating all four labels together,

\[
H_N(x+z)+H_N(x-z)
\ge2e^{-2|z|^2/N^2}H_N(x).
\]

The exact Gaussian factor is a hyperbolic cosine times the displayed exponential. Summing in `z` yields

\[
H_N(x)\le\frac{D_N}{\sum_z e^{-2|z|^2/N^2}}.
\tag{A9}
\]

The denominator is comparable to `N^3`. On a fixed core `|x|_infty<=LN`, positivity gives `w_N(x)>=c_L` and `F_N(x)>=c_L chi_N`. A Gaussian cube decomposition and the ordinary `L^2` triangle inequality give `V_N<=C N^3 chi_N`; no critical power law is required for this upper estimate. Thus

\[
\sup_{|x|_\infty\le LN}m_N(x)\le C_L\delta_N.
\tag{A10}
\]

In a genuine finite free box the original state is not translation invariant. The note correctly proves (A9)--(A10) in the infinite original spin state, then fixes `N,L`, passes the finite-source moments through outer-box exhaustion, and only obtains a limsup bound on the finite-box visit-conditioned loss. This does not identify an infinite complete-component law. It also does **not** authorize using the same core estimate inside arbitrary random remainders, whose translation invariance is lost.

The compact-plateau extension is sound with its stated extra dependency: the fixed-pair fourth-cumulant slice is PSD by the zero-field maximum in Ding--Song--Sun Corollary 1.3, equation (1.4). Successive Cauchy--Schwarz gives the positive-source four-linear Hölder inequality, hence fourth-root Minkowski; finite translated plateau covers then compare a fixed envelope defect with the original compact-source defect. This justifies the compact spatial estimate. The Gaussian argument above does not require this defect norm. The primary statement checked is [Ding--Song--Sun, arXiv:2107.09243](https://arxiv.org/pdf/2107.09243), Corollary 1.3 and its derivative consequence; the full primary induction proof was not re-certified in this audit.

### 3.4 Quartic law and why the horizon remains open

The genuine quartic-component law `R` uses two independently pair-selected sourced currents, conditioned on all four marked labels being in one full union component. Its conditioning mass is `delta`; its intrinsic normalization is `D Z_H^2/2`. The inherited full visitation proof gives

\[
R(x\in S)\le\frac{4F_xU_x}{D}
=\frac{4p_xm_x}{\delta},\qquad E_R Z\le4.
\tag{A11}
\]

Together with (A10), this gives a uniform comparison of **one-vertex** visits in a fixed Gaussian core after ordered exhaustion. It does not dominate the law `R` by `Q`, nor arbitrary component functionals, nor loss-weighted exceptional events.

The exact exposed remainder is, for every `a>0`,

\[
E_Q\ell^2\le\frac{\delta}{a}(2\delta-\delta^2)
 +E_Q[\ell^2\mathbf1_{\{\delta Z<a\ell\}}].
\tag{A12}
\]

An ordinary positive-probability lower mass quantile does not control this loss-weighted small-mass term. Moreover the actual sixth balance retains the separate law:

\[
\frac{T}{DV}=\frac6\delta E_Q\ell^2+2E_R\ell.
\tag{A13}
\]

Even a proof of `E_Q ell^2=O(delta^2)` must still address `E_R ell=O(delta)` to yield `T/(DV)=O(delta)`. These assertions are not proved. No longer relative horizon, candidate H24, or positive initial defect follows from the visit comparison.

## 4. Contact covariance: the quadratic remainder really is proved

Main: `research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md`, blob `b40f98171767a6d13992d307873b901de4184b8b`; review blob `25723314cc9e57e100a8c8f8433086dcbe091f7b`. Main (1)--(60) and the complete review were read and reconstructed, including the exceptional-fiber argument and the axial supplement. The earlier variance proof has only a dated explanatory addition relative to the previously audited blob; the original slicing proof is unchanged.

Use

\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
K_i(x)=\tfrac12[B_i(x)+B_i(x-e_i)],\qquad
Q=PK,\quad P=I-\mathbf1\mathbf1^{\mathsf T}/3.
\]

The theorem concerns ordinary centered covariance in the actual infinite critical free cubic state. It proves a bounded real symmetric multiplier `0<=F(k)<=CP`, an essential origin limit `kappa P`, and

\[
\|F(k)-\kappa P\|\le C\sum_j(1-\cos k_j)
\quad\hbox{a.e. on the torus},
\qquad \kappa\ge\operatorname{sech}^4(6\beta_c)>0.
\tag{A14}
\]

There is no assumed fixed-power field-law subsequence in this theorem.

### 4.1 Ordinary covariance, native transfer, and the essential limit

The previously proved two-direction ordinary variance estimate extends to the symmetric bond difference: its center has normal support at levels `-1,0,1`, and diagonal exchange sends it to its negative. The same two matrix slicings and body-diagonal infrared/Lebowitz summability give the vector `ell^2` covariance operator bound. Since each symmetric component is even under each axial reflection, its multiplier is separately even and real symmetric.

The actual-state positive transfer construction is legitimate for full closed-half-space cylinder functions. Site reflection conditions on the shared plane; axial one-step positivity uses the bond plane. Doubling, reflection Cauchy--Schwarz, and the ordinary `L^2` bound prove quotient contractivity. The corresponding diagonal translation uses the genuine site plane at level one, not a half-lattice shift.

For a scalar polarization `X_a=a^T K`, `a perpendicular 1`, shifting the source center to normal level one puts its support in layers zero through two. The correct axial sequence is `c_{n+2}`, not `c_n`. Its complete Hausdorff differences are nonnegative. Testing all finite tangential trigonometric arrays and intersecting countably many good fiber sets gives a positive measure `mu_{k'}` on `[0,1]`, with

\[
c_n(k')=\int\lambda^{n-2}\,d\mu_{k'},\qquad n\ge2.
\]

Riemann--Lebesgue excludes an atom at one. Splitting at `lambda=1/2` gives `f_a=g+R`, where the high part `g=int lambda^{-2}P_lambda dmu` decreases in the normal momentum and the explicit low part, including both removed lag-zero and lag-one coefficients, satisfies `|R'|<=50C_a sin(omega)`. The value `sum_{n>=2}n^2 2^{-(n-2)}=22` accounts for the constant. Fourier matching is in `L^1`; pointwise convergence of an arbitrary original Fourier series is not assumed.

Consequently `f_a-50C_a sum_j(1-cos k_j)` decreases coordinatewise in the distributional sense on the positive octant. Positive mollification gives ordered Lebesgue-point comparisons and then a uniform essential corner limit. Polarization and cubic component permutations force the matrix limit `kappa P`. This identifies an essential limit without evaluating an unspecified exceptional zero-momentum fiber.

The contact scaling follows by Fourier concentration of smooth lattice profiles near zero and Parseval. It is a covariance convergence theorem; Gaussianity of a field law or higher-moment identification is not supplied.

### 4.2 The index-two alias and the missing direction

For `S_ij=K_i-K_j`, use spatial basis `v=e_i-e_j`, `w=e_i+e_j`, `e_l`. It spans the index-two sublattice. Its spectral density is

\[
H_{ij}(\alpha,\eta,\zeta)=\tfrac12
\left[f_{ij}\!\left(\frac{\eta+\alpha}2,\frac{\eta-\alpha}2,\zeta\right)
+f_{ij}\!\left(\frac{\eta+\alpha}2+\pi,\frac{\eta-\alpha}2+\pi,\zeta\right)\right].
\tag{A15}
\]

Both the factor one half and the alias are necessary. Diagonal reflection makes `S_ij` odd; after shifting its center by `v`, its local support has normal levels one through three. Thus `-c_{n+2}` is a positive transfer moment sequence. The Poisson representation has the sign `H=-g+R`, and yields an approximate **increase** from normal momentum zero with error `C(1-cos alpha)`.

For almost every fixed remaining coordinate, the axial representations give uniformly bounded first and second derivatives whenever the differentiated coordinate stays away from zero. Hence there is a jointly locally Lipschitz representative away from the two coordinate axes. Good nonzero `eta` may tend to zero in (A15); the corresponding fiber-zero value is then at the continuous point `(eta/2,eta/2)`. This validates taking the limit without declaring the fiber `eta=0` good. Near `(pi,pi)`, periodic evenness kills each first derivative at its own pi; the one-coordinate second derivative bounds control the alias change by `C(s^2+t^2)`, with no mixed derivative needed.

The result is

\[
|f_{ij}(k_i,k_j,\zeta)-L_{ij}(\zeta)|
\le C(k_i^2+k_j^2)
\tag{A16}
\]

uniformly on the good remaining-coordinate fibers. Axial evenness converts `(t,-t)` to `(t,t)`, and the axial monotone correction sandwiches arbitrary coordinate pairs.

The third-coordinate step is genuinely matrix-valued. Polarization constants are proportional to `|a|^2`, so one common correction `M(k)=F(k)-A sum(1-cos k_j)P` decreases in Loewner order. Its closed-octant right limits exist. Uniform derivative control in every coordinate kept positive makes this convention compatible with holding that coordinate fixed while others tend to zero. Thus (A16) passes to the needed boundary axes and the origin remains `kappa P`.

Now `mathsf A(k)=kappa P-F(k)+A sum(1-cos k_j)P` is PSD. At `k=t e_l`, the pair estimates control its forms on `u_il` and `u_jl`. The relation `u_ij=u_il-u_jl` in this *same positive form* controls the previously missing direction. Three difference quadratic forms determine the two-dimensional trace-free symmetric matrix. This proves (A14); three unrelated scalar bounds would not suffice for this step.

### 4.3 Positivity of the contact and separated source conventions

For any finite actual edge coefficient array `c_e`, two finite-set DLR conditionings on opposite bipartite sublattices give

\[
\operatorname{Var}\!\left(\sum_e c_e\sigma_{e_-}\sigma_{e_+}\right)
\ge\operatorname{sech}^4(6\beta_c)\sum_e c_e^2.
\]

Conditional spins on each selected sublattice are independent, and their conditional variances are at least `sech^2(6 beta_c)`. For symmetric smooth profiles, the physical edge coefficients are the endpoint average of the profile, whose squared sum has the correct continuum limit. This proves the contact lower coefficient in (A14). It does not claim a uniform coefficient norm preservation for arbitrary lattice arrays after symmetric averaging.

Fourier Cauchy--Schwarz gives exactly

\[
\left|\operatorname{Cov}(Q(h),Q(g))
-\kappa\sum_x(Ph_x)^T(Pg_x)\right|
\le C\mathcal D(Ph)^{1/2}\mathcal D(Pg)^{1/2},
\quad \mathcal D(h)=\sum_{x,j}|h_{x+e_j}-h_x|^2.
\tag{A17}
\]

For genuinely separated reflected coefficient supports the contact vanishes exactly. The source estimates are `O(N)` for the squared OS norm of fixed smooth symmetric sources and midpoint sources (`C_c^2` for the endpoint-average error), and `O(N^2)` for common-anchor outgoing sources under the stated `C_c^1` assumptions. Midpoint sources remain explicitly centered. The midpoint remainder has coefficient size `O(N^{-2})`; the outgoing remainder only has `O(N^{-1})`. The infrared/Lebowitz ordinary remainder variance is respectively `O(1)` and `O(N^2)`, so their distinction is material.

Positive ordinary contact amplitude gives no positive separated OS norm: its contact term is exactly absent there. These upper bounds neither prove a finite continuum stress norm nor its divergence.

## 5. Axial supplement: what the second moment does and does not say

Main (47)--(60) passes with its specified boundary convention and order of limits. Uniform good-fiber convergence to a fixed canonical axis follows first away from normal momentum zero by equicontinuity, then near zero using the full quadratic bound (A14). The resulting axis coefficients `C_n^(j)` have a positive matrix Hausdorff representation for `n>=2`. They are **transverse zero-mode coefficients**, not point covariances at displacement `n e_j` and not an assumed absolutely summable transverse covariance series.

Abel summation at the origin first proves `sum_{n>=2}||C_n||<infinity`. The positive cosine identity and the quadratic modulus then prove

\[
\sum_{n\ge2}n^2\|C_n^{(j)}\|<\infty,
\qquad
\sum_{n\ge2}n^2 C_n^{(j)}
=\int\frac{4-3\lambda+\lambda^2}{(1-\lambda)^3}\,dM_j(\lambda).
\tag{A18}
\]

The high Poisson inverse-third kernel differs from this kernel by exactly `1/lambda`, harmless on `[1/2,1)`. Uniform twice differentiation is justified *after* (A18), and gives

\[
F(t e_j)=\kappa P+t^2B_j+o(t^2),\qquad
B_j=-C_1^{(j)}-\sum_{n\ge2}n^2 C_n^{(j)}.
\]

The lag-one term cannot be omitted and there is no asserted sign of `B_j`. Positive monotonicity of the large-lag coefficients and (A18) imply `n^3||C_n^(j)||->0`.

The cubic form `B_j=b_L R_j+b_T(P-R_j)` is correct, with `R_j=(3/2)(Pe_j)(Pe_j)^T`. The explicit nearest-neighbor contact multiplier `kappa P+2 sum_j B_j(1-cos k_j)` matches these axial jets. Its real-space bilinear form is the contact plus the `B_j`-weighted discrete-gradient product, with the stated factor. It vanishes between coefficient supports farther than one lattice step apart.

The remainder is still globally `O(|k|^2)` and only `o(t^2)` on each individual axis. No joint `o(|k|^2)` follows: finite inverse-third moments on the canonical axis do not give their uniform integrability as tangential momentum approaches zero. This is an explicitly retained gap, not fixed by uniform convergence of the unweighted densities.

For the finite observable averaged over a transverse square with normalization `|W_L|^{-1/2}`, the iterated limit is

\[
\lim_{N\to\infty}N\lim_{L\to\infty}
\|H_{N,L}\|_{\theta_j}^2=0.
\]

At fixed `N`, the Fejér kernel identifies the finite sum of canonical coefficients; their normal gaps are at least `2delta N`. Counting `O(N)` ordered pairs with a fixed sum and using the tail of (A18) yields the stated `o(N^{-1})`. There is no estimate uniform for `L` comparable to `N`. The fixed compact three-dimensional source bound remains `O(N)`.

## 6. Exact connection to the already audited 3.3.5 transfer

The previously read `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/dirichlet-fusion-transfer.md` at 731 has blob `a51e8ffcc5823000693a74635c7f653fd8845463`. Its DF2 defines exactly the same `B_i`, symmetric `K_i`, projection `P`, and field `Q`. Its HQ is (A17), with `D` denoting the same sum of squared lattice gradients. Arbitrary finite signed arrays are covered; real/imaginary polarization extends the actual theorem to the complex convention at an absolute constant cost. Its proof needs no positivity of kappa.

Therefore the conditional HQ premise of that **already audited** transfer is now supplied by an independently reconstructed actual critical-state theorem. Together with the native positive transfers and infrared/Lebowitz inputs already retained in batch 19, it yields the DF4/DF5 point estimates

\[
|\operatorname{Cov}(Q_i(x),Q_j(y))|
\le C(1+|x-y|_\infty)^{-5},\qquad
|\operatorname{Cov}(Q_i(x),B_j(y))|
\le C(1+|x-y|_\infty)^{-7/2},
\]

and the transfer's stated fixed-order lattice differences. No fixed-power field-law subsequence is needed for these lattice bounds. Any later statement involving a fixed-power continuum field still retains its own existence, normalization, geometry, and moment-convergence premises. The result is specifically for symmetric `Q`; the outgoing difference contains derivative descendants of the scalar bond field and is not silently replaced by `Q`.

This is a substantive new input for the anisotropic/contact route. It still provides upper bounds in the homogeneous original state. A random deleted region breaks that translation symmetry, and its incident-edge weakening includes a scalar thermal part. Applying these homogeneous trace-free covariance upper estimates does not produce a lower bound for the physical spin-pair covariance loss in that random region.

## 7. Interface to own physical surviving-pair deficit

Keep the notation of own batch 19 `work/true-deletion-horizon.md`, H28--H35. For `A` and `B=A\K`, the physical term is

\[
\Gamma_A=\frac1{V_A}E_{Q_A}
\sum_{x,y\in B}w_xw_y[G_A(x,y)-G_B(x,y)]\ge0.
\]

Its original current normalizer is `V_A^2 Z_A^2`: the component activity expression has numerator `sum_K B_{2,w}(K) Z_B^2 C_A(K)`. It is not the probability of an augmented current intersection.

Own endpoint decomposition gives `s_A<=delta_A-Gamma_A<=2s_A`, where `s_A=sum w_x F_A(x)^3/V_A^2`; at the original Gaussian scale, the difference is `O(N^{-1})`. The newly audited results do not lower-bound this surviving-pair term at the macroscopic scale. The relative persistence theorem accepts small `delta_N`; the visited bound compares conditional loss to the same `delta_N`; positive ordinary bond contact disappears on separated supports; the HQ fusion consequences are upper estimates. None supplies the missing sign or magnitude in the original Gaussian dilation/variance primitive.

Accordingly the original non-Gaussian conformal scaling-limit problem remains open at this source boundary. The new adoption is the actual HQ input plus the exact relative/visited interfaces. No original fixed-power normalization, positive macroscopic fourth defect, uniqueness of a full scaling limit, or higher special-conformal covariance is certified by these notes.

## 8. Read scope and verification record

Full new main/review reads: relative deletion (both pins plus complete diff), visited loss (ebb), anisotropic contact including axial supplement (identical at both pins). Full magnetic main and self-review were read; its finite comparison was reconstructed, while its unrelated imported microscopic-screen chain was not re-audited. Full predecessor quartic-visitation proof was read and reconstructed. The accepted-packing/annealed proof is identical to the previously fully audited blob and its factorization and sixth exchange were checked again for use here.

Necessary partial dependency reads: replica deletion §§1--3 through its scalar balance; current-hit finite convention, signed-field factorization, prediction remainder, and singleton (18); own endpoint-resolvent §3 ER15--ER21; fourth-defect source norm §§1--2. The anisotropic ordinary-variance original proof was audited previously and its complete ebb diff was checked. The 3.3.5 HQ definitions were compared directly; its transfer and native rotation/normal interface audit from batch 19 were retained without reopening unrelated long continuum chains.

Every newly materialized repository source is byte-for-byte verified against its remote Git blob. No numerical search, finite fixture, approximate current enumeration, or review verdict was used as a substitute for the arguments above. The manifest records both read scope and provenance, including the exact 367-to-ebb difference.
