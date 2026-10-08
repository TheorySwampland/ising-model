# Bounded observation profiles and genuine retained smooth records

Adopted in Ising 3.3.3, batch 49, after the [complete independent review](review-bounded-profile-retained-smooth-sufficiency.md). Root read the entire 558-LF author and 323-LF review. The complete profile theorem has each fixed bounded strength range; the original retained rule has its separate positive-margin range. A fixed strip is covered, and the original microscopic plane remains open. The frozen mathematical body is unchanged.

2026-10-08 UTC. Unit **Ising 3.3.3**. New retained-profile continuation author manuscript, awaiting complete nonauthor review. The coordinator supplied the previous current/mixing investigator's unfinished bounded-profile/retained-record sketch. This continuation fills the weighted resolvent, hard-strip translation estimate, exact joint degradation, original-mask exhaustion, and finite-noise comparison. Those starting ideas, and the separate FA/LP/LG/SA/CR/BL sources, retain their authorship. No independent priority claim over those sources is made.

There are two different strength ranges. Complete profile Gaussian and erasure records have the finite-smooth-record conclusion on every fixed bounded strength interval. The **original CR rule with threshold one half** has it in the explicitly smaller range in which its row margin is positive. Keeping those ranges separate is necessary. A fixed macroscopic strip is included; a microscopic separating plane with its own covariance calibration is not covered.

## 1. Exact model, profile class, and two assertions

Use the prescribed zero-field critical nearest-neighbor free Ising state on Z³ and the **same original SQ radii**. All sums and observations are first defined at fixed R in that state. Write

\[
w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
\lambda=\sum_iw_iG(0,i),\quad X_w=\sum_iw_i\sigma_i,
\quad V=EX_w^2,\quad \delta_R=-\kappa_4(X_w)/(2V^2),
\quad \mu_R(i)=w_i/W.
\tag{RP1}
\]

The existing Gaussian convolution and SQ inputs are

\[
c_0W\lambda\le V\le W\lambda,\quad W\asymp R^3,
\quad cR^{3/2}\le\lambda\le CR^2,
\quad 0\le (G*w)_i\le\lambda,
\tag{RP2}
\]
\[
G(i,j)\le C\frac{\lambda}{W}k_R(i,j),\quad
k_R(i,j)=\max\!\left\{1,\left(\frac R{1+|i-j|_\infty}\right)^{3/2}\right\},
\quad
\sup_i\sum_jw_jG(i,j)^2
\le C\min\{R,\lambda^2(1+\log R)/W\}.
\tag{RP3}
\]

The two terms in the last minimum are the actual infrared square estimate and GLM9. They imply the rate
\(b_R=\sqrt{1+\log R}/R\to0\). No power law or prescribed continuum covariance is assumed.

Fix a profile

\[
r(x)=r_0(x)\mathbf1_\Omega(x),\qquad
0\le r_0\le L,\quad L\ge1,
\tag{RP4}
\]

where r₀ is globally bounded Lipschitz and Ω is an intersection of finitely many open affine halfspaces, with nonempty interior. Ω=R³ is permitted. Assume r₀ is positive at some point of Ω, so r has positive Gaussian-measure mass. An open strip between two parallel planes, with any fixed positive macroscopic thickness, is an example. The finite collection of its boundary planes is fixed as R varies. Put r_i=r(i/R), I_R={i:r_i>0}, and define the finite positive measure ν_R(i)=r_i μ_R(i). It is not generally a probability measure.

Fix a finite vector of bounded Lipschitz target profiles φ₁,…,φ_d and set

\[
v_i^a=w_i\varphi_a(i/R),\qquad
A_R^a=V^{-1/2}\sum_i v_i^a\sigma_i,\qquad
B_0=\sum_a\|\varphi_a\|_\infty^2,
\quad E|A_R|^2\le B_0.
\tag{RP5}
\]

The case B₀=0 is immediate. Fixed compact smooth bulk targets are included. No target-support inclusion in Ω is required.

For α>0 use exactly the independent site channels

\[
s_i=\alpha w_i r_i/\lambda,\quad \pi_i=s_i/(1+s_i),
\qquad Y_i^G=\sqrt{s_i}\sigma_i+N_i,\quad
Y_i^E=(1+s_i)B_i\sigma_i/\sqrt{s_i},\qquad i\in I_R.
\tag{RP6}
\]

All flags and noises are independent of the spins. Zero-profile coordinates are omitted; they carry no spin information. Every E coordinate identifies both its flag and, when selected, its spin. Thus the complete E sigma-field is exactly that of (B,σ_B), with B={i:B_i=1}. Its mask is almost surely finite because Σπ_i≤αLW/λ<∞. The G record is countable and is not assumed to be an ℓ²-valued random vector.

For h∈C_c^∞(R³), define the fixed smooth coordinates

\[
Z_{R,\alpha}^{\bullet}(h)
=\sum_{i\in I_R}\sqrt{\nu_R(i)}h(i/R)Y_i^\bullet,
\qquad \bullet\in\{G,E\}.
\tag{RP7}
\]

The sums are finite for fixed h and R. A finite vector of them is denoted Z^{\bullet,J}; its independent ε-noised version is Z^{\bullet,J}+εη_J. For any specified observation O let
\(\mathcal P_O(F)=E|E[F(A_R)\mid O]|^2\).
BL₁ denotes the real functions bounded by one and one-Lipschitz for the Euclidean distance.

**Complete-profile theorem.** Fix M<∞. There is a single fixed countable family (h_j)⊂C_c^∞, independent of R, α and F, such that, on every subsequence of the same SQ list on which the original δ_R→0,

\[
\lim_{J\to\infty}\lim_{\epsilon\downarrow0}\limsup_R
\sup_{0<\alpha\le M}\sup_{F\in\mathrm{BL}_1}
\left[\mathcal P_{Y^\bullet}(F)
-\mathcal P_{Z^{\bullet,J}+\epsilon\eta_J}(F)\right]=0,
\qquad \bullet\in\{G,E\}.
\tag{RP8}
\]

The tests can depend on the fixed M, r and target profiles. The defect in this condition is always that of X_w in RP1, not a newly normalized strip source.

For the retained assertion keep the **same original rational mask** from RP6, and define its complete original covariance rows and retained set by

\[
Q_i(B)=\sum_{j\ne i}B_jG(i,j),\qquad
T(B)=\{i\in B:Q_i(B)\le1/2\},\quad D(B)=B\setminus T(B).
\tag{RP9}
\]

This is CR's original one-pass rule with K=G and q=1/2; no resampling or change in probabilities is made. Let \(\mathcal T=(T,\sigma_T)\), and keep the original deterministic coefficients in

\[
Z^T(h)=\sqrt{\frac\lambda{\alpha W}}
\sum_{i\in T}(1+s_i)h(i/R)\sigma_i.
\tag{RP10}
\]

**Retained-profile theorem.** Suppose \(0<\alpha\le\alpha_0\) and \(\alpha_0L\le1/4\). Under the same conditional SQ hypothesis, a family as in RP8 satisfies the stronger original-to-retained-finite assertion

\[
\lim_{J\to\infty}\lim_{\epsilon\downarrow0}\limsup_R
\sup_{0<\alpha\le\alpha_0}\sup_{F\in\mathrm{BL}_1}
\left[\mathcal P_{Y^E}(F)
-\mathcal P_{Z^{T,J}+\epsilon\eta_J}(F)\right]=0.
\tag{RP11}
\]

In particular one may replace the first energy in RP11 by \(\mathcal P_{\mathcal T}(F)\). At every fixed R,α,J,ε the exact ordering is

\[
\mathcal P_{Z^{T,J}+\epsilon\eta_J}(F)
\le\mathcal P_{\mathcal T}(F)
\le\mathcal P_{Y^E}(F).
\tag{RP12}
\]

For the first inequality adjoin independent η_J to the retained record; it does not change its posterior. The noised coordinate is a function of that enlarged record. For the second, T and σ_T are functions of B and σ_B. These are genuine measurable coarsenings, not identifications of differently named records.

## 2. The hard-strip estimate: a uniform weak-L² kernel bound

For every lattice center i and t≥1, RP3's kernel obeys

\[
\mu_R\{j:k_R(i,j)>t\}\le C t^{-2}.
\tag{RP13}
\]

Indeed, the set lies in a cube of radius R t^{-2/3}. Its μ mass is at most C times the cube's lattice count divided by R³. If R t^{-2/3}<1 it is empty, because 1+distance≥1. Otherwise the count is at most C R³t^{-2}. This includes the innermost atom and centers outside the Gaussian bulk. For t<1 the mass is at most one.

For every lattice set E, layer-cake integration, split at t of order μ_R(E)^{-1/2}, consequently gives

\[
\sup_i\sum_{j\in E}\mu_R(j)k_R(i,j)
\le C\sqrt{\mu_R(E)}.
\tag{RP14}
\]

For zero mass both sides vanish. For positive mass m≤1, use the estimate tm+C/t at t≥1, with the constant enlarged when the optimizing t would be below one. This is a weak-L² estimate; no false uniform strong-L² bound is used. The latter has GLM's logarithm.

Let ℓ∈Z³ be nonzero, u=|ℓ|_∞/R≤1, and let
\(E_\ell=\{j:\mathbf1_\Omega((j+\ell)/R)\ne\mathbf1_\Omega(j/R)\}\).
Crossing the boundary of an intersection requires crossing one of its finitely many affine planes. Thus E_ℓ lies in a union of slabs of continuum thickness at most C u. Their discrete Gaussian mass satisfies

\[
\mu_R(E_\ell)\le C_\Omega(u+R^{-1})\le C_\Omega' u.
\tag{RP15}
\]

Here is a lattice justification that does not assume rational plane normals. Replace each site j/R by its cell of side 1/R. A cell meeting a slab lies in that slab enlarged by C/R. On this cell, w_j is bounded by a fixed constant times the wider continuous Gaussian exp(−|x|²/4). Since W≍R³, summing site weights divided by W is bounded by the integral of this Gaussian over the enlarged slab. Its integral in the normal direction is at most a constant times the thickness, uniformly in the affine offset and orientation. Sum over the finitely many planes. The last inequality uses u≥1/R for nonzero lattice ℓ. For ℓ=0 the difference is identically zero.

## 3. Weighted resolvent profiles really have spatial compactness

Define on lattice functions

\[
(\mathsf T_0 h)(i)=\lambda^{-1}\sum_jG(i-j)w_jh_j,
\qquad
(\mathsf T_r h)(i)=\lambda^{-1}\sum_jG(i-j)w_jr_jh_j.
\tag{RP16}
\]

By RP2, T₀ is an ℓ∞ contraction and T_r has ℓ∞ norm at most L. On L²(ν_R), T_r is self-adjoint and positive: the corresponding symmetric kernel is the original positive semidefinite spin covariance. Its norm is at most L by the Schur bound using the positive potential. Equivalently, the isometry \((U_rh)_i=\sqrt{\nu_R(i)}h_i\) onto ℓ²(I_R) gives

\[
A=\sqrt S G\sqrt S=\alpha U_r\mathsf T_rU_r^{-1},
\qquad 0\preceq A,\quad \|A\|\le\alpha L.
\tag{RP17}
\]

Null ν coordinates have been omitted. These claims first hold on finitely supported sequences and extend by the displayed bounds. Positivity in the quadratic-form sense and nonnegativity of the kernel have distinct roles; no entrywise-to-Loewner inference is made.

For a bounded lattice h define its scaled one-half Hölder seminorm by

\[
[h]_{R,1/2}=\sup_{i\ne j}
\frac{|h_i-h_j|}{(|i-j|_\infty/R)^{1/2}}.
\]

Then

\[
\|\mathsf T_rh\|_\infty\le L\|h\|_\infty,
\qquad
[\mathsf T_rh]_{R,1/2}
\le L[h]_{R,1/2}+C_r\|h\|_\infty.
\tag{RP18}
\]

To prove the translation part, move ℓ from the correlation kernel to the source:

\[
(\mathsf T_rh)(i+\ell)-(\mathsf T_rh)(i)
=\lambda^{-1}\sum_jG(i-j)
[w_{j+\ell}r_{j+\ell}h_{j+\ell}-w_jr_jh_j].
\]

For u≤1, split the bracket into a change of h, a change of r, and a change of w. The h contribution is at most L[h]_{R,1/2}√u. The Gaussian derivative bound is
\(|w_{j+\ell}-w_j|\le Cu\,w_{\sqrt2R}(j)\).
Its convolution is at most Cu λ_{√2R}≤Cu 2^{3/2}λ, by LC's exact width inequality; this costs C L||h||∞u. The r change is at most Lip(r₀)|ℓ|₂/R plus L 1_{E_ℓ}. Its smooth part costs C Lip(r₀)||h||∞u. RP3, RP14 and RP15 bound the remaining contribution by C_r||h||∞√u. For u>1 use the sup bound on both outputs and √u≥1. This proves RP18. The calculation uses no derivative estimate for G.

The starting functions \(a_R^a=\mathsf T_0\varphi_{a,R}\) have uniform sup bounds and uniform scaled Lipschitz bounds by LC17, hence uniform one-half Hölder bounds. Repeated application of RP18 shows that, for each fixed n, the family T_r^n a_R^a has uniform sup and one-half Hölder bounds. Constants may grow with n and with the fixed profile; n is not allowed to grow during a scale limit.

Write

\[
H_{R,\alpha}^a=(I+\alpha\mathsf T_r)^{-1}a_R^a,
\quad q_\alpha=\frac{\alpha L}{2+\alpha L},
\quad
p_{N,\alpha}(t)=(1-q_\alpha)
\sum_{n=0}^N(-q_\alpha)^n(2t/L-1)^n.
\tag{RP19}
\]

On 0≤t≤L this polynomial approximates (1+αt)^{-1} with error at most q_M^{N+1}, where q_M=ML/(2+ML)<1. Thus spectral calculus gives

\[
\|H_{R,\alpha}^a-p_{N,\alpha}(\mathsf T_r)a_R^a\|_{L^2(\nu_R)}
\le q_M^{N+1}\sqrt L\,\|\varphi_a\|_\infty,
\qquad 0<\alpha\le M.
\tag{RP20}
\]

This is an L² spectral statement, not an ℓ∞ positivity assertion for the resolvent at large α. At each fixed N, expand the polynomial into powers of T_r. Its coefficients are uniformly bounded over α∈[0,M]. RP18 therefore supplies a uniformly bounded one-half Hölder family on the scale R.

Multilinear interpolation on the cells R^{-1}Z³ gives continuous extensions with the same uniform Hölder modulus up to a dimension constant. To check the sub-mesh case, the interpolation gradient is at most C R^{1/2}[h]_{R,1/2}; a displacement t≤1/R changes its value by at most C R^{1/2}t≤C√t. For larger displacements, nearby grid points and the lattice Hölder bound suffice. Uniform discrete Gaussian tails and ν_R≤Lμ_R control the complement of a fixed compact cube. A fixed smooth partition there therefore approximates the family in L²(ν_R), uniformly in R and α. First choose N using RP20; only then choose the cube and the partition. Enumerating the resulting finite test families at successive accuracies proves

\[
\lim_{J\to\infty}\sup_{R,\,0<\alpha\le M}
\sum_a\inf_{h\in\operatorname{span}(h_1,\ldots,h_J)}
\|H_{R,\alpha}^a-h(i/R)\|_{L^2(\nu_R)}^2=0.
\tag{RP21}
\]

Only the same SQ R are needed for the hard-boundary step. For globally Lipschitz r without a hard boundary, the direct translated-source Lipschitz estimate gives this spatial conclusion under LC's all-real-scale hypotheses instead.

## 4. Exact regression coefficients and noise at the chosen finite tests

Both complete records have covariance C=I+A and the same cross-covariance with the target. Let K_R=E[A_RA_R^⊤] and let the columns of the cross-covariance matrix B^{lat} be \(\sqrt S Gv^a/\sqrt V\). The Gaussian regression parameters are

\[
m(Y)=(B^{lat})^\top C^{-1}Y,
\qquad H^{lat}=K_R-(B^{lat})^\top C^{-1}B^{lat}\succeq0.
\tag{RP22}
\]

The positive Schur complement also follows by projecting the actual target vector onto the closed full linear record span. All linear series are L² limits. Direct substitution gives the exact coefficient formula

\[
(C^{-1}B^{lat})_i^a
=\sqrt\alpha\,c_R\sqrt{\nu_R(i)}H_{R,\alpha}^a(i),
\qquad c_R^2=W\lambda/V\in[1,c_0^{-1}].
\tag{RP23}
\]

Covariance Cauchy–Schwarz, applied to each latent coordinate and \(\sqrt S\sigma\), gives
\(B_a^{lat}(B_a^{lat})^\top\preceq E|A_R^a|^2 A\).
Taking the rank-one operator norm and using RP17 proves
\(E|m(Y)|^2\le\alpha L B_0\).
Since C≤(1+ML)I, RP21 implies numbers e_J↓0 such that the best finite linear vector predictor m_J obeys

\[
E|m(Y)-m_J(Z^{\bullet,J})|^2\le C_{L,M}\alpha e_J.
\tag{RP24}
\]

The equality of covariances makes this bound identical for G and E. Passing from a constructed trial to the best finite linear predictor only decreases its squared error.

At fixed J the deterministic noise Gram matrix

\[
\Gamma_{R,J}(j,k)=\sum_i\mu_R(i)r_i h_j(i/R)h_k(i/R)
\longrightarrow\int r(x)h_j(x)h_k(x)\,d\gamma_3(x)
\tag{RP25}
\]

converges by Riemann sums, with γ₃ the standard Gaussian probability measure on R³. The only profile discontinuities lie on finitely many planes, a Lebesgue-null set, and the test supports are compact. Delete linear dependencies in the limiting L²(rγ₃) space. Such a null smooth combination vanishes at every active lattice point: {r₀>0}∩Ω is open, and continuity promotes its almost-everywhere vanishing there to pointwise vanishing. Thus this deletion loses no record. Each remaining fixed finite Gram matrix has least eigenvalue at least c_J>0 eventually. The finite regression coefficient matrix has squared Hilbert–Schmidt norm at most αL B₀/c_J. Adding independent εη_J and reoptimizing therefore gives

\[
E|m(Y)-m_{J,\epsilon}(Z^{\bullet,J}+\epsilon\eta_J)|^2
\le C_{L,M}\alpha e_J+\epsilon^2\alpha L B_0/c_J.
\tag{RP26}
\]

The cross term vanishes by independence of the added noise. All fixed-J statements precede the scale limit; no uniform lower Gram bound in J is asserted.

## 5. The complete profile posterior comes from the original bulk channel

Fix 0<a≤α≤M. To obtain the joint observation (Y^G,θA_R+Z₀), start with the **original bulk** Gaussian channel of strength 4Lα, having precision 4Lα w_i/λ at every lattice site. Define
\(D_a=(\alpha w/\lambda)^{-1/2}v^a/\sqrt V\).
Its columns obey \(\|D\|_{HS}^2\le B_0/(c_0\alpha)\). As an operator from all-site ℓ² into ℓ²(I_R)⊕R^d, take

\[
\mathcal L h=
\left(\left(\frac{\sqrt{r_i}}{2\sqrt L}h_i\right)_{i\in I_R},
\frac\theta{2\sqrt L}D^\top h\right).
\tag{RP27}
\]

Choose a fixed θ>0 with θ²B₀/(c₀a)≤3L. Then
\(\mathcal L^*\mathcal L\preceq\tfrac14I+\theta^2DD^\top/(4L)\preceq I\).
Add an independent Gaussian family with covariance I−LL*. Conditioned on the actual spins, its output has mean (√S σ,θA_R) and total noise covariance exactly I. Thus the result is exactly the declared profile channel together with an independent noisy target observation. This remains valid when r vanishes at every target source site. No inverse of the profile r is used, and no nonlocal spin likelihood is subjected to DSS.

The finitely many added target rows are ℓ². Define their common measurable linear versions under the actual strong-output law p and its matched Gaussian law Q in L²((p+Q)/2), using the same bounded covariance and a common almost surely converging subsequence of finite sums. This is the SA/LP countable construction; it needs no large-strength likelihood equivalence. The independent complementary Gaussian family exists from its consistent positive finite covariance matrices.

FA22 gives \(\tau_R=\sup_{0<\beta\le4LM}\|p_{R,\beta}^{bulk}-Q_{R,\beta}^{bulk}\|_{TV}\to0\) on the stipulated same-SQ Binder-vanishing subsequence. Data processing through RP27 bounds the joint profile/noisy-target TV error by τ_R. The reference has exactly the actual covariance blocks C,θB^{lat},I+θ²K_R. Its latent conditional Gaussian is therefore N(m(Y),H^{lat}) from RP22.

For clarity, the remaining LP argument uses only that joint TV bound. For each fixed frequency t, the bounded function exp(|t|²/(2θ²))exp(it·U/θ) removes the independent target noise. Comparing its complex-weighted marginal measures and also the Y marginals yields

\[
E_p\left|E[e^{it\cdot A_R}\mid Y^G]
-e^{it\cdot m(Y^G)-t^\top H^{lat}t/2}\right|^2
\le4\left(e^{|t|^2/(2\theta^2)}+1\right)\tau_R.
\tag{RP28}
\]

The actual target second moment is at most B₀. The Gaussian latent has the same second moment under Q; evaluating its conditional tail under p adds at most the Y-marginal TV error. On a fixed compact target box, cutoff and Fejér averaging approximate the whole BL₁ class by globally unit-bounded trigonometric polynomials with one fixed finite frequency set and uniformly bounded coefficients. Outside the box use those two second-moment tails. Thus, first keeping the box and frequencies fixed as R→∞ and only then enlarging them, one obtains

\[
\zeta_R(a,M):=\sup_{a\le\alpha\le M}
E_p d_{BL}\!\left(\mathcal L(A_R\mid Y^G),
N(m(Y^G),H^{lat})\right)^2\longrightarrow0.
\tag{RP29}
\]

The derivation is uniform over all deterministic profile arrays 0≤r_i≤L for this posterior comparison alone. Fixed spatial regularity is needed separately for RP21. No latent total variation or convergence of K_R to a unique matrix is claimed.

For F∈BL₁, the function x↦E F(x+(H^{lat})^{1/2}N_d) is unit-bounded and one-Lipschitz. Keep this **same full latent covariance** and use the finite noisy mean from RP26 as a trial. Orthogonal conditional-expectation projection gives

\[
0\le\mathcal P_{Y^G}(F)-\mathcal P_{Z^{G,J}+\epsilon\eta_J}(F)
\le2\zeta_R(a,M)+2C_{L,M}\alpha e_J
+2\epsilon^2\alpha L B_0/c_J.
\tag{RP30}
\]

This establishes the Gaussian finite-test estimate on every compact positive strength interval.

## 6. Complete erasure comparison and the actual finite noise law

The weighted spin-Lipschitz envelope of F(A_R), F∈BL₁, is
\(b_i=V^{-1/2}(\sum_a(v_i^a)^2)^{1/2}\le\sqrt{B_0}w_i/\sqrt V\).
Its positive-source variance is at most B₀. LG's ordered coupling and original normalized DSS half-jump give the bound
\(|a_i(F)|\le A_i^b:=\sum_x b_xG(x,i)\)
after every allowable background of local Gaussian fields and signed pins. This is an imported finite mechanism, not a monotonicity assertion about F.

For π from RP6, RP3 and the two square bounds give

\[
\sup_i\sum_j\pi_jG(i,j)^2
\le C\alpha L\min\{R/\lambda,\lambda(1+\log R)/W\}
\le C\alpha L b_R,
\qquad \|\sqrt\Pi G\sqrt\Pi\|\le\alpha L.
\tag{RP31}
\]

The left sum includes the diagonal, so it bounds both π_* and the off-diagonal hybrid budget. At each fixed M, s_i≤ML/λ≤1 eventually, uniformly in α≤M. The exact LG telescope is then applicable even though the macroscopic norm αL need not be small, and gives

\[
\sup_{F\in\mathrm{BL}_1}
|\mathcal P_{Y^E}(F)-\mathcal P_{Y^G}(F)|
\le C B_0\alpha^2L^2 b_R.
\tag{RP32}
\]

The common prior mean squared cancels. Independently, revealing channels one at a time, each erasure increment is at most π_i(A_i^b)² and each Gaussian increment is at most s_i(A_i^b)². Rank-one covariance Cauchy–Schwarz yields Σs_i(A_i^b)²≤αL B₀. Thus at every fixed R,α,

\[
0\le\mathcal P_{Y^\bullet}(F)-(EF(A_R))^2\le\alpha L B_0,
\qquad \bullet\in\{G,E\}.
\tag{RP33}
\]

Neither RP31–33 nor the following finite noise computation assumes δ_R→0.

Write \(S_R^j=(W\lambda)^{-1/2}\sum_i w_i r_i h_j(i/R)\sigma_i\). The finite vector (A_R,S_R) has bounded second moments. The Gaussian records decompose exactly as
\(Z^{G,J}=\sqrt\alpha S_R+N_{R,J}\), with independent noise covariance Γ_{R,J}. The erasure records have the same conditional signal and centered noises

\[
N_{R,\alpha}^{E,j}
=\sqrt{\frac\lambda{\alpha W}}
\sum_{i\in I_R}h_j(i/R)[(1+s_i)B_i-s_i]\sigma_i.
\tag{RP34}
\]

Conditionally on all spins, these summands are independent and centered, and their covariance sum is **exactly** Γ_{R,J}: Var((1+s)B−s)=s. For α∈[a,M] the maximal summand in any fixed linear combination is at most
\(C_{J,h}\sqrt{\lambda/(aW)}\max\{1,ML/\lambda\}\to0\).
The third-order characteristic-function error is at most a constant times that jump bound times the total variance; the logarithm's quadratic remainder is controlled by maximal single variance times total variance. Both vanish uniformly over spins and α∈[a,M]. Hence the erasure noise converges stably to N(0,Γ_J), independent of every jointly converging spin vector.

To prove uniformity, take any α_R∈[a,M], extract α_R→α_* and a joint weak limit of (A_R,S_R). Both (A_R,Z^{G,J}) and (A_R,Z^{E,J}) converge along it to the same (A,√α_*S+N_J). At fixed ε>0, CP12's Gaussian-convolution argument identifies the limits of each finite noised posterior energy for every fixed bounded continuous F: the density and bounded-target numerator converge locally uniformly, the limiting density is positive on compacts, and tails are controlled by tightness. For uniformity over BL₁, use a finite sup-norm net on {|A|≤K}; the squared target-approximation error is at most e²+4B₀/K². Every posterior energy changes by at most twice the L² target change. First take the scale limit for the finite net, then K→∞ and e→0. A contradicting α_R sequence would have the extraction just described. Consequently

\[
\sup_{a\le\alpha\le M}\sup_{F\in\mathrm{BL}_1}
|\mathcal P_{Z^{G,J}+\epsilon\eta_J}(F)
-\mathcal P_{Z^{E,J}+\epsilon\eta_J}(F)|\longrightarrow0.
\tag{RP35}
\]

Combine RP32, RP30 and RP35 by adding and subtracting the two Gaussian energies. Send R first, ε↓0 second, J→∞ third. This proves RP8 on [a,M]. On 0<α<a, RP33 bounds every complete-to-finite loss by a L B₀. The test family was chosen for M and is independent of a; finally letting a↓0 proves RP8 as stated. There is no uniform deconvolution claim as α↓0 and no α³ normalization.

## 7. The same original retained mask: exact deletion budgets

For the rule RP9, its original row means and variances satisfy

\[
m_i=E Q_i\le\frac\alpha\lambda\sum_jw_jr_jG(i,j)
\le\alpha L\le1/4,
\quad
v_i=\operatorname{Var}Q_i
\le\sum_j\pi_jG(i,j)^2\le C\alpha L b_R.
\tag{RP36}
\]

Thus the original row margin γ=1/2−sup_i m_i is at least 1/4. In particular it must not be replaced by the Binder defect δ_R. Each row test excludes its own flag, so P(i∈D)=π_iP(Q_i>1/2). The original CR Chebyshev estimate and LG's normalized target half-jump, used exactly as in BL5, give

\[
0\le\mathcal P_{Y^E}(F)-\mathcal P_{\mathcal T}(F)
=E|E[F(A_R)\mid B,\sigma_B]-E[F(A_R)\mid T,\sigma_T]|^2
\le C B_0\alpha^2L^2 b_R.
\tag{RP37}
\]

For every fixed original mask, reveal D after T and add the orthogonal binary martingale increments. The slope bound is uniform over previous signed pins. Then average the deletion probabilities and use Σπ_i(A_i^b)²≤αL B₀. Spin independence of B and T(B) gives E[F(A_R)|B,σ_T]=E[F(A_R)|T,σ_T]. The retained flags are never treated as independent. This proof also keeps the Euclidean envelope B₀ from LG instead of imposing separate coordinate Lipschitz weights with an unnecessary dimension factor.

CR additionally gives, on **every** retained mask, both rows and columns of the actual retained-spin influence matrix at most 1/2, and complete one-spin conditional probabilities in [1/4,3/4]. Further pins are allowed **within T** for the latter interval. Arbitrary hidden external pins need not preserve it. These are genuine retained marginal statements, not a product-measure approximation.

Now subtract the finite records. By the exact rational calibration,

\[
Z^E(h)-Z^T(h)=\sum_{i\in D}a_i(h)\sigma_i,
\quad a_i(h)=\sqrt{\lambda/(\alpha W)}(1+s_i)h(i/R),
\quad
\sum_i\pi_i a_i(h)^2
=\sum_i\mu_R(i)r_i(1+s_i)h(i/R)^2.
\tag{RP38}
\]

This last quantity is at most L(1+αL/λ)||h||∞². At this retained strength range it is at most C L||h||∞². CR16, using the original rows, their same positive margin, and the deterministic coefficients a_i(h), therefore proves

\[
E|Z^E(h)-Z^T(h)|^2
\le C\alpha L^2 b_R\|h\|_\infty^2,
\quad
E|Z^{E,J}-Z^{T,J}|^2\le C_{J,h,L}\alpha b_R.
\tag{RP39}
\]

No inclusion probability of the dependent retained mask replaces π. For reference, CR16 follows by conditioning on B and bounding the deleted-record square by Σ_i a_i² B_i1_{Q_i>q}(1+Q_i); the centered row inequality E[(1+Q_i)1_{Q_i>q}]≤(1+q)v_i/(q−m_i)² then gives the result. It requires no maximum-row union bound. RP37–39 are unconditional same-SQ estimates and already vanish uniformly for 0<α≤α₀.

## 8. Fixed noise turns the retained coordinate budget into the right energy budget

The following elementary observation keeps the relevant information loss explicit. Couple (A,Z,Z') on one probability space and let η be an independent standard J-dimensional Gaussian. The two joint laws
\(p=\mathcal L(A,Z+\epsilon\eta)\) and \(q=\mathcal L(A,Z'+\epsilon\eta)\)
obey

\[
\|p-q\|_{TV}\le C\epsilon^{-1}E|Z-Z'|.
\tag{RP40}
\]

Indeed, condition on (A,Z,Z') and compare the translated Gaussian kernels. Integrating their density derivative along the segment between their means gives a bound C|Z−Z'|/ε: the directional L¹ derivative equals ε^{-1}E|N(0,1)|. Average this bound and take the supremum over joint tests. This argument is for the finite ε-smoothed coordinate, not for either unsmoothed complete record.

For any joint law of a target and an observation, and every |F|≤1, the posterior energy has the exact variational formula

\[
\mathcal P(F)=\sup_{g:\,|g|\le1}
E[2F(A)g(Z)-g(Z)^2].
\tag{RP41}
\]

The supremum ranges over measurable g and is attained by the conditional mean. Each integrand has absolute value at most three. Therefore changing the joint law by TV distance t changes this energy by at most 6t, uniformly over all such F. Apply RP40 with the same actual spins and original mask, then RP39 and Cauchy–Schwarz. At every fixed J and ε>0,

\[
\sup_{0<\alpha\le\alpha_0}\sup_{|F|\le1}
|\mathcal P_{Z^{E,J}+\epsilon\eta_J}(F)
-\mathcal P_{Z^{T,J}+\epsilon\eta_J}(F)|
\le C_{J,h,L}\epsilon^{-1}\sqrt{\alpha_0 b_R}
\longrightarrow0.
\tag{RP42}
\]

The square root rate is sufficient because ε remains fixed until after the scale limit. Unlike the stable central limit calculation, RP42 needs no lower bound on α and no regularity of F. It also does not need Binder vanishing.

Finally write the exact difference

\[
\mathcal P_{Y^E}(F)-\mathcal P_{Z^{T,J}+\epsilon\eta_J}(F)
=[\mathcal P_{Y^E}(F)-\mathcal P_{Z^{E,J}+\epsilon\eta_J}(F)]
+[\mathcal P_{Z^{E,J}+\epsilon\eta_J}(F)
-\mathcal P_{Z^{T,J}+\epsilon\eta_J}(F)].
\tag{RP43}
\]

The first bracket is controlled by RP8 on (0,α₀], the second in absolute value by RP42. RP12 makes the full left side nonnegative. In the order R→∞, ε↓0, J→∞ this proves RP11 and its retained-to-finite consequence. RP37 independently quantifies the full-to-retained portion, but is not misused as a proof of the retained-to-finite portion. The latter uses the new finite-coordinate comparison in RP42.

The noiseless fixed finite coordinates are already functions of the retained record. Since adding ε-noise can only decrease their energy, the same argument also implies

\[
\lim_{J\to\infty}\limsup_R\sup_{0<\alpha\le\alpha_0}
\sup_{F\in BL_1}
[\mathcal P_{\mathcal T}(F)-\mathcal P_{Z^{T,J}}(F)]=0.
\tag{RP44}
\]

RP44 does not justify taking ε=ε_R↓0 inside RP11 before R, or a TV comparison of noiseless records. The fixed-ε theorem is what is needed for continuity under weak limits.

## 9. Fixed-width exhaustions and compatible limits

The finite channel and pruning inequalities are proved first in finite free outer boxes containing fixed finite target and observation supports. Their mask rule always uses the fixed infinite-state G as its majorant; the finite-box covariance is bounded by it entrywise. Positive reference-source variances and the weighted operator norm are bounded by the stated infinite-state budgets using nonnegative quadratic forms at absolute coefficient vectors, not Loewner monotonicity. Take free-box exhaustion first. Finite spin atoms have positive limiting probabilities; fixed finite Gaussian mixtures have local positive densities and uniform Gaussian tails. Thus the finite posterior energies pass to the prescribed state.

At fixed R, all v^a are absolutely summable. Their deterministic omitted tails make the target vector, and every globally Lipschitz target function, converge uniformly over spins. Remove these source cutoffs next. Finally increase observation windows I_n to I_R, using a single original Bernoulli family and a single Gaussian family. Gaussian conditional expectations converge by the increasing-sigma-field L² martingale theorem.

For pruning, apply RP9 to B∩I_n with rows summed over that original restricted mask. The complete original B is almost surely finite, so B∩I_n=B eventually for each outcome; its retained set and finite record then also agree eventually with their complete versions. Although these retained sigma-fields need not increase, their posterior means have the explicit form E[F(A_R)|σ_{T_n}] because their geometries are spin independent. Once T_n=T they are exactly the same function of the same spins. Bounded convergence passes their energies for |F|≤1. The fixed compact test records themselves have deterministic bounds at fixed R,α, so their eventual equality passes the finite-record second moments. The uniform finite-window inequalities RP37–39 therefore pass to the full original masks. All of this is done before varying R; no uniform outer-exhaustion speed is required.

At fixed positive α, or along α_R in a positive compact interval with α_R→α_*, the bounded second moments permit joint subsequence extraction of A_R and all countably many spin signals S_R^j. RP34–35 identify the joint full finite record limits as √α_* S+N, with covariance (Γ(j,k)) and Gaussian noise independent of the spin-signal vector. RP39 makes every fixed retained coordinate share this same joint limit in the retained strength range. Thus the h_j really are compatible coordinates of a retained limiting record in the actual profile normalization.

For any such chosen joint subsequential limit, RP11's retained-to-noised-finite conclusion and the elementary CP12–CP14 interface identify the complete retained posterior energy with the posterior energy given the resulting countable limit record, for each fixed BL target. At finite J use CP12; next remove ε using the lower-semicontinuity/Markov-smoothing argument in CP14; finally increase J by the L² martingale theorem. This is a conclusion for the selected profile experiment and its selected joint limit, not existence or uniqueness of the original field scaling limit. No corresponding stable Gaussian-noise identification is asserted for arbitrary α_R→0 merely from RP11; that endpoint uses the separate vanishing-energy bound RP33.

## 10. Relation to CP17 and the remaining actual boundary problem

The retained part of RP11 has the precise order and measurability required in the **form** of peer CP17: complete retained sigma-field on the left, fixed compatible smooth coordinates of that same retained record plus independent noise on the right, and all BL functions of the fixed declared target vector. This is now proved for the specified bounded macroscopic profile experiment, conditional on δ_R→0 along the original SQ list. It does not change the peer CP17's intended microscopic separating-boundary experiment into this one.

In particular a macroscopic strip may geometrically separate two supports, but its **sparse retained** record does not inherit the finite Ising domain Markov property of the complete separating spins. The complete-boundary-to-original-sparse term in peer CP10 remains an additional recovery problem. The proof above has not controlled that term or established all-strength saturation.

The discrepancy with a microscopically calibrated plane is quantitative. If its intended precision is α ρ(z/R)/λ_R^{plane} at sites (0,z), writing it in RP6's bulk units requires the lattice profile

\[
r_R(0,z/R)=\frac{\lambda_R^{bulk}}{\lambda_R^{plane}}
\frac{\rho(z/R)}{e^{-|z|^2/(2R^2)}},\qquad r_R=0\text{ off that plane}.
\tag{RP45}
\]

For a fixed nonzero compact nonnegative plane profile, CR's infrared bound gives λ_R^{plane}≤C_ρR, while SQ gives λ_R^{bulk}≥cR^{3/2}. On a positive profile patch this forces ||r_R||∞≥c_ρ√R. It therefore violates the fixed bounded-profile premise even before one addresses its shrinking support. A fixed strip of width η has its own finite constants; no bound above permits setting η=1/R or taking a growing profile height during the scale limit. This is an explicit limit of this proof, not a counterexample to the plane theorem.

No δ_R→0 subsequence is constructed here. The original positive Binder-amplitude problem, fixed pure-power normalization, full all-mesh unique S′ limit with all Schwartz mixed moments, and full Möbius covariance remain open. The result is a genuine completion of a retained-information interface for the stated profile law, with its hypotheses and remaining boundary recovery kept visible.

## 11. Sources and exact reading roles

The new proof uses the actual complete frozen FA and SA author manuscripts, read in full, together with the complete frozen LP, LG and LC manuscripts, also read in full for this continuation. The complete SA review was read for its accepted range and source participation. FA22, LP's characteristic-function/Fejér argument, LG's finite arbitrary-field half-jump and binary replacement, and SA's spectral/finite-record composition retain their separate authors. This manuscript proves the profile modifications rather than silently expanding their bulk statements.

Published CR1–CR30 and BL1–BL16, including their adoption/scope paragraphs, were read completely and their relevant finite estimates were reconstructed in §§7–9. The complete published BL review was read. CR's complete 510-line historical review was not newly reread in this continuation; its corrected restriction of additional probability-bound pins to T is explicit in the published author and retained here. Published GLM lines 135–248 were freshly read for the exact SQ kernel, both square budgets and their strength homogeneity. The original SQ construction, all FO tensor proofs and the primary DSS proof are inherited through their already audited source chain, not newly claimed full reads here.

The peer Ising 3.3.2 CP1–CP17 author, from the exact saved immutable-source copy whose identity is in the adjacent manifest, was read completely. Its finite Gaussian smoothing and conditional-projection interface are credited; no historical novelty is claimed for RP40–41 either. No peer file, repository file, prior author, or frozen review was changed. Exact source bytes, Git blob identities, actual reading ranges and this author's freeze are recorded beside this manuscript. Complete independent review of RP1–RP45 and the ordered-law passages is required before adoption.
