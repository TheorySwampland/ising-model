# Uniform finite-strength smooth sufficiency for bulk Gaussian and erasure records

Adopted in Ising 3.3.3, batch 48, after the [complete nonauthor review](../../../../../../work/review-finite-strength-smooth-record-sufficiency.md). The theorem gives uniform finite smooth noised-record sufficiency for all bounded Lipschitz targets of the declared finite profile vector, in both original full bulk experiments and all 0<alpha<=M for fixed M. The same-SQ Binder-vanishing condition and the retained-boundary distinction remain. Mathematical text unchanged; [source audit](../../../../../finite-strength-general-target-source-audit.md).

2026-10-08 UTC. Ising 3.3.3. New coordinating-root author manuscript, requiring complete nonauthor review. The new arguments are a spectral polynomial replacement for the small-strength spatial resolvent, a uniform finite-record energy comparison, and the composition with a small-strength energy bound. Upstream FA, LP, LG, LC and CI retain their separate authors and review roles. Their frozen bodies are not changed. The root proposed the noisy-latent direction preceding LP and authored FA; this document does not describe those contributions as independent root audits.

The conclusion is conditional on the original Gaussian-source Binder defect tending to zero along the same SQ list. It concerns full bulk records and every bounded Lipschitz function of a fixed finite collection of smooth bulk spin observables. The original retained separating-boundary problem remains a distinct question.

## 1. Model, records and the uniform assertion

Use the prescribed infinite critical free nearest-neighbor Ising state on Z³, and the original SQ radii R. Write
\[
w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
\lambda=\sum_iw_iG(0,i),\quad
V=E X_w^2,\quad \delta_R=-\kappa_4(X_w)/(2V^2),
\qquad \mu_i=w_i/W.
\tag{SA1}
\]
The existing Gaussian convolution and SQ estimates give
\[
c_0W\lambda\le V\le W\lambda,\quad
W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2.
\tag{SA2}
\]
Fix d finite and bounded Lipschitz functions φ₁,…,φ_d on R³. Put
\[
v_i^a=w_i\varphi_a(i/R),\quad T_R^a=X_{v^a}/\sqrt V,
\quad B_0=\sum_{a=1}^d\|\varphi_a\|_\infty^2.
\tag{SA3}
\]
Then E|T_R|²≤B₀. At each fixed R all source sums are absolutely convergent. Fixed smooth compactly supported spin observables are included, by dividing their profiles by the positive Gaussian w at continuum scale. The case B₀=0 is immediate; below assume B₀>0.

Fix any M<∞. For 0<α≤M retain the original site calibration s_i=αw_i/λ and π_i=s_i/(1+s_i). Write the two full records in coordinates
\[
Y_i^G=\sqrt{s_i}\sigma_i+N_i,\qquad
Y_i^E=(1+s_i)B_i\sigma_i/\sqrt{s_i},
\tag{SA4}
\]
where all Gaussian noises and Bernoulli flags are independent of the spins. The E coordinates retain the entire original mask: zero identifies B_i=0, and a nonzero coordinate identifies the observed spin. Thus their countable sigma-field is exactly that of (B,σ_B). The two records have exactly the same covariance
\[
C=I+A,\qquad A=\sqrt S G\sqrt S,\qquad \|A\|\le\alpha.
\tag{SA5}
\]
For fixed smooth compact tests h_j, define
\[
Z_{R,\alpha}^{\bullet,J}
=\left(\sum_i\sqrt{\mu_i}\,h_j(i/R)Y_i^\bullet\right)_{j\le J},
\qquad Z_{R,\alpha}^{\bullet,J,\epsilon}
=Z_{R,\alpha}^{\bullet,J}+\epsilon\eta_J,
\tag{SA6}
\]
with independent standard η_J. Define the uncentered posterior energies
\[
\mathcal P_{R,\alpha}^{\bullet}(F)
=E|E[F(T_R)\mid Y^\bullet]|^2,\qquad
\mathcal P_{R,\alpha}^{\bullet,J,\epsilon}(F)
=E|E[F(T_R)\mid Z_{R,\alpha}^{\bullet,J,\epsilon}]|^2.
\tag{SA7}
\]
Let BL₁ be the real functions on R^d with absolute value and Euclidean Lipschitz constant at most one.

**Theorem.** There is one fixed countable family (h_j) in C_c^∞(R³), independent of R, α and F, such that on every subsequence of the same SQ list with δ_R→0,
\[
\boxed{\quad
\lim_{J\to\infty}\lim_{\epsilon\downarrow0}\limsup_R
\sup_{0<\alpha\le M}\sup_{F\in\mathrm{BL}_1}
\left[\mathcal P_{R,\alpha}^{\bullet}(F)
-\mathcal P_{R,\alpha}^{\bullet,J,\epsilon}(F)\right]=0,
\quad \bullet\in\{G,E\}.
\quad}
\tag{SA8}
\]
Every bracket is nonnegative by data processing after adjoining η_J to the full record. Supremum over the two possible experiments may also be put inside the limit. The result allows strengths depending on R within any fixed bounded interval, including α_R→0. It does not give a bound after division by α_R³, or allow unbounded strengths α_R→∞.

## 2. A spectral polynomial removes the small-strength spatial restriction

This section is independent of Binder vanishing. On L²(μ_R) set
\[
(\mathsf T_R h)(i)=\lambda^{-1}\sum_jG(i-j)w_jh(j).
\tag{SA9}
\]
LC proves that this is positive self-adjoint with spectrum in [0,1], is a contraction on ℓ∞, and satisfies the lattice translation estimate
\[
\operatorname{Lip}_R(\mathsf T_Rh)
\le \operatorname{Lip}_R(h)+C\|h\|_\infty.
\tag{SA10}
\]
Here Lip_R is R times the maximum nearest-neighbor difference. The estimate is proved by shifting the convolution onto wh and using the Gaussian width inequality λ_(cR)≤c³λ_R. Its constants are uniform in all real R≥1. There is no regularity assumption on G beyond LC's original positive translation-invariant covariance hypotheses. The exact ℓ² isometry is (Uh)_i=√μ_i h_i, with A=αU𝕋_RU⁻¹.

For a profile φ define φ_R(i)=φ(i/R) and
\[
H_{R,\alpha}=(I+\alpha\mathsf T_R)^{-1}\mathsf T_R\varphi_R.
\tag{SA11}
\]
The original Neumann series in −α𝕋 requires α<1. Instead put
\[
q_\alpha=\frac{\alpha}{2+\alpha},\quad q_M=\frac M{2+M}<1,
\quad
p_{N,\alpha}(t)=(1-q_\alpha)
\sum_{n=0}^N(-q_\alpha)^n(2t-1)^n.
\tag{SA12}
\]
For 0≤t≤1 the infinite series equals (1+αt)⁻¹, and its remainder is at most
\[
\sup_{0\le t\le1}|(1+\alpha t)^{-1}-p_{N,\alpha}(t)|
\le(1-q_\alpha)\frac{q_\alpha^{N+1}}{1-q_\alpha}
\le q_M^{N+1}.
\tag{SA13}
\]
The spectral theorem therefore gives
\[
\|H_{R,\alpha}-p_{N,\alpha}(\mathsf T_R)\mathsf T_R\varphi_R\|_{L^2(\mu_R)}
\le q_M^{N+1}\|\varphi\|_\infty.
\tag{SA14}
\]
No positivity of the resolvent on ℓ∞ is asserted. The approximation uses its L² spectrum. For each fixed N, the approximant is a polynomial of degree N+1 in 𝕋_R, with coefficients uniformly bounded for α∈[0,M]. Iterating SA10 gives
\[
\|\mathsf T_R^n\varphi_R\|_\infty\le\|\varphi\|_\infty,
\quad
\operatorname{Lip}_R(\mathsf T_R^n\varphi_R)
\le\operatorname{Lip}(\varphi)+Cn\|\varphi\|_\infty.
\tag{SA15}
\]
Thus, at each fixed degree, the approximants have uniform sup and scaled Lipschitz bounds. Their bounds may grow with N; N is fixed before spatial approximation. This is sufficient.

Use LC's multilinear interpolation, fixed smooth partitions on compact cubes, and uniform Gaussian μ_R tails. They approximate each such uniformly bounded Lipschitz family in L²(μ_R), uniformly in R and α, by a finite span of fixed compact smooth tests. First choose N to make SA14 small, and only then choose the compact cube and partition. Enumerating the required tests for successive errors yields a fixed countable family, simultaneously for the d profiles. The approximation error for the exact H functions tends to zero in L²(μ_R). This argument does not require uniform pointwise bounds for the exact resolvent at α≥1.

## 3. The full deterministic regression scores and added noise

Let K_R=E[T_RT_R^⊤], and let B_R have columns B_R^a=E[Y^G T_R^a]=√SGv^a/√V. Gaussian regression uses
\[
m_{R,\alpha}(Y)=B_R^\top C^{-1}Y,\qquad
H^\mathrm{lat}_{R,\alpha}=K_R-B_R^\top C^{-1}B_R\succeq0.
\tag{SA16}
\]
Linear series are defined by L² limits; no Gaussian sample is an ℓ² vector. The exact normalized coefficient identity is
\[
(C^{-1}B_R)^a_i
=\sqrt\alpha\,c_R\sqrt{\mu_i}\,H^a_{R,\alpha}(i),
\qquad c_R=\sqrt{W\lambda/V}\in[1,c_0^{-1/2}].
\tag{SA17}
\]
Since C≤(1+M)I, the spatial approximation in §2 gives numbers e_J↓0 and a finite constant C_M such that
\[
E|m_{R,\alpha}(Y)-m_{R,\alpha,J}(Z^{G,J})|^2
\le C_M\alpha e_J\qquad(0<\alpha\le M,\ R\ge1),
\tag{SA18}
\]
where the finite predictor is the best linear vector predictor from the listed tests. Linear covariance matching makes the same statement true with Y^E and Z^{E,J}. The difference is an orthogonal linear projection error, so passing from one trial approximation to the best linear projection can only decrease it.

Delete continuum linear dependencies among the tests. For each fixed J the noise Gram matrix
\[
\mathsf K_{R,J}=(\sum_i\mu_i h_j(i/R)h_k(i/R))_{j,k\le J}
\tag{SA19}
\]
converges to the positive definite Gram matrix in the normalized Gaussian measure on R³. Hence its least eigenvalue is at least c_J>0 for sufficiently large R, uniformly in α. The full record covariance adds a positive term to this matrix. Moreover covariance Cauchy--Schwarz gives B_R^a(B_R^a)ᵀ≤E|T_R^a|² A, and consequently
\[
E|m_{R,\alpha}(Y)|^2\le\alpha B_0.
\tag{SA20}
\]
The coefficient matrix of the finite best linear predictor therefore has squared Hilbert--Schmidt norm at most αB₀/c_J. Evaluating that predictor on the added ε-noise, and then minimizing over all linear predictors on the noised record, gives
\[
E|m_{R,\alpha}(Y)-m_{R,\alpha,J,\epsilon}(Z^{G,J,\epsilon})|^2
\le C_M\alpha e_J+\epsilon^2\alpha B_0/c_J.
\tag{SA21}
\]
Orthogonality of the earlier projection and independence of η give this squared-error bound with no cross-term. The same deterministic covariance statement holds for E.

## 4. Gaussian latent comparison on every compact positive strength interval

Fix 0<a≤α≤M, with a fixed before the scale limit. FA proves
\[
\tau_R:=\sup_{0<\beta\le4M}
\|p_{R,\beta}^G-N(0,I+A_{R,\beta})\|_{\rm TV}\longrightarrow0
\tag{SA22}
\]
under the same SQ Binder-vanishing hypothesis. Only TV is needed here. No large-strength inverse moments or χ² convergence are asserted.

LP's exact degradation from strength 4α to the pair (Y^G_α,θT_R+Z₀) still works. Indeed its coefficient matrix D=S_α⁻¹/²[v^1,…,v^d]/√V satisfies ||D||²_HS≤B₀/(c₀α). Choose one θ>0 with θ²B₀/(c₀a)≤3. Then 4⁻¹(I+θ²DDᵀ)≤I for every R and α∈[a,M]. Adding the independent Gaussian covariance complement creates exactly the original weak diagonal experiment and an independent noisy target observation. Under the matched strong Gaussian law it creates the exact covariance-matched joint Gaussian reference.

At these larger strengths the argument does not import MG's small-strength likelihood equivalence. The required countable linear sums have the same bounded second-moment covariance under the two input laws. Construct their common versions in L² of the dominating measure (p+Q)/2, then take a common almost surely convergent subsequence for the finitely many additional outputs. Define an arbitrary value on the common null set. This defines one measurable degradation kernel for both laws. The same construction supplies versions of the regression means in SA16. Independent Gaussian families with the positive complementary covariance exist by their consistent finite covariance matrices.

LP's conditional characteristic-function comparison now has error at most 4(exp(|t|²/(2θ²))+1)τ_R for each fixed frequency t, uniformly in α∈[a,M]. The uniformly bounded Fejér polynomials and the second-moment bound B₀ then give
\[
\zeta_R(a,M):=\sup_{a\le\alpha\le M}
E_{p^G}\,d_{\rm BL}\left(
\mathcal L(T_R\mid Y^G),
N(m_{R,\alpha}(Y^G),H^\mathrm{lat}_{R,\alpha})\right)^2
\longrightarrow0.
\tag{SA23}
\]
The frequency set is fixed before the scale limit, so no uniform deconvolution at unbounded frequencies is used. All target arrays here obey the same envelope. The spatial profile hypothesis is unnecessary for SA23 alone, but is needed for SA18 and the theorem.

For F∈BL₁, the function x↦E F(x+(H^lat)¹/²N_d) is bounded by one and one-Lipschitz. As in LP, retain this same full latent covariance while replacing its mean by m_(R,α,J,ε). The finite-record trial and the orthogonal conditional-expectation projection give
\[
0\le\mathcal P^G(F)-\mathcal P^{G,J,\epsilon}(F)
\le2\zeta_R(a,M)+2C_M\alpha e_J
+2\epsilon^2\alpha B_0/c_J,
\qquad a\le\alpha\le M.
\tag{SA24}
\]
There is no replacement of the full latent covariance by the finite conditional covariance. This proves the Gaussian version on compact positive strength intervals, with the desired scale, noise, test-count order.

## 5. Complete nonlinear energy comparison at all bounded strengths

For F∈BL₁, the weighted spin Lipschitz envelope of LG is
\[
b_i=V^{-1/2}\left(\sum_a(v_i^a)^2\right)^{1/2}
\le \sqrt{B_0}\,w_i/\sqrt V,
\qquad V_b=E(\sum_i b_i\sigma_i)^2\le B_0.
\tag{SA25}
\]
The original normalized DSS half-jump, with monotone coupling under common real fields and signed pins, gives |a_i(F)|≤A_i^b:=Σ_x b_xG(x,i) for every single-site channel background. This is LG's fully stated general target extension, not an assumption that F itself is monotone or centered.

Although LG's stated SQ range was α≤1, its finite theorem only needs π_i≤1/2. By SA2, for each fixed M and all sufficiently large R, uniformly in α≤M one has s_i≤M/λ≤1 and thus π_i≤1/2. Its exact finite telescope is therefore available on this tail. The spatial bounds used in GLM9–10 use only π_i≤s_i and homogeneity in α; they remain
\[
\max\{\pi_*,\beta_*\}\le C\alpha\sqrt{1+\log R}/R,
\qquad \|\sqrt\Pi G\sqrt\Pi\|\le\alpha.
\tag{SA26}
\]
The exact target slope bound and rank-one covariance budget in LG then give, for all sufficiently large R,
\[
\sup_{F\in\mathrm{BL}_1}
|\mathcal P^E_{R,\alpha}(F)-\mathcal P^G_{R,\alpha}(F)|
\le C B_0\alpha^2\sqrt{1+\log R}/R,
\qquad 0<\alpha\le M.
\tag{SA27}
\]
The common prior mean squared cancels, so this is valid for the uncentered energies used here. No Binder-vanishing hypothesis is needed for SA27. The point of the eventual smallness is the individual site precision s_i, not the macroscopic operator norm α.

We also need a direct estimate at strengths near zero. Reveal channels one at a time in a finite observation set. The erasure energy increment for F is π_i a_i²(1-m_i²)≤π_i(A_i^b)². The Gaussian increment is a_i² M(s_i,m_i)≤s_i(A_i^b)², using the exact binary bound M(s,m)≤s(1-m²) from LG8. These bounds hold for arbitrary s_i≥0. The martingale increments for the centered target are orthogonal. Covariance Cauchy--Schwarz on Z_b gives
\[
\sum_i s_i(A_i^b)^2\le\|\sqrt S G\sqrt S\|V_b\le\alpha B_0.
\]
Consequently both complete original records satisfy
\[
0\le\mathcal P^\bullet_{R,\alpha}(F)-(E F(T_R))^2
\le\alpha B_0,\qquad \bullet\in\{G,E\}.
\tag{SA28}
\]
For the erasure channel use π_i≤s_i in this last budget. The inequality holds at every fixed R and α and does not require δ_R→0. The full-record passage uses the same ordered limits as LG: finite outer boxes at fixed finite source and observation sets, then the absolutely summable target-source limit, then increasing full observation windows. Its finite Gaussian replacement only adds real fields; no nonlocal spin interaction is introduced.

## 6. Compatible finite-record limits, uniformly over BL targets

Fix J, ε>0 and a positive compact strength interval [a,M]. We prove
\[
\sup_{a\le\alpha\le M}\sup_{F\in\mathrm{BL}_1}
|\mathcal P^{G,J,\epsilon}_{R,\alpha}(F)
-\mathcal P^{E,J,\epsilon}_{R,\alpha}(F)|\longrightarrow0.
\tag{SA29}
\]
This finite-record assertion does not require Binder vanishing. It uses the original spins in both experiments and the conditionally stable noise computation from CI, whose precise normalization is restated below.

Set
\[
S_R^j=(W\lambda)^{-1/2}\sum_i w_i h_j(i/R)\sigma_i.
\tag{SA30}
\]
The second moments of the finite vector (T_R,S_R¹,…,S_R^J) are uniformly bounded, by positivity of G and the Gaussian envelopes. In particular the T profiles need not be compactly supported. Their bounded Gaussian envelope already controls their second moments and gives tightness. The Gaussian finite records are exactly
\[
Z_{R,\alpha}^{G,J}=\sqrt\alpha S_R+N_{R,J},
\qquad N_{R,J}\sim N(0,\mathsf K_{R,J}),
\tag{SA31}
\]
with the noise independent of all spins. The erasure records have the same conditional means and the noise vector
\[
N_{R,\alpha}^{E,j}
=\sqrt{\lambda/(\alpha W)}
\sum_i h_j(i/R)\big[(1+s_i)B_i-s_i\big]\sigma_i.
\tag{SA32}
\]
Conditioned on the entire spin field, its summands are independent and centered, and their covariance sum is exactly 𝕂_(R,J). Indeed Var((1+s_i)B_i−s_i)=s_i and σ_i²=1. For any fixed vector of coefficients multiplying these J noises, each scalar summand has absolute value at most
\[
C_{J,h}\sqrt{\lambda/(aW)}\max(1,M/\lambda)
\longrightarrow0.
\tag{SA33}
\]
Here λ≤CR² and W≍R³, while M is fixed. The conditional variance sum stays bounded and converges to the corresponding Gaussian Gram variance. The third-order characteristic-function remainders are bounded by the maximum jump times that variance sum. The quadratic logarithm remainder is controlled by the maximum single variance times the variance sum. Both bounds tend to zero uniformly over spin configurations and α∈[a,M]. Thus the conditional characteristic functions converge uniformly to those of the independent Gaussian noise with limiting covariance 𝕂_J. This proves stable convergence jointly with any tight spin-measurable finite vector, including (T_R,S_R). No field scaling limit or Gaussianity of that spin vector is assumed.

For clarity about uniformity, take any sequence R→∞ and any α_R∈[a,M]. Extract a subsequence with α_R→α_* and (T_R,S_R) converging jointly in law. Both finite experiments (T_R,Z^(G,J)) and (T_R,Z^(E,J)) then converge to the same law (T,√α_*S+N_J). After the independent εη_J, their finite noised observations likewise share the same limit.

For every fixed bounded continuous F, finite-noise posterior-energy continuity, proved in CP12 and independently checked in CI, now implies that the two energies converge to the same number. One direct formulation is to integrate the common ε-Gaussian kernel against the joint law of (T_R,Z_R). Its denominator and F-weighted numerator converge locally uniformly in the observation coordinate; the limiting denominator is continuous and strictly positive. On compact sets the posterior energy integrand therefore converges. Outside them its absolute value is at most ||F||∞² times the observed density, whose total tails are uniformly tight. This proves convergence of the full integral, without a global lower bound on the density. Boundedness of F is sufficient here; no moments of its conditional density are invoked.

Upgrade this to the whole BL₁ class as follows. For L<∞, its restrictions to the ball of radius L have a finite sup-norm e-net, chosen from the class itself by compactness of its uniformly bounded equicontinuous restrictions. Every F has an F_ℓ in that finite net with
\[
E|F(T_R)-F_\ell(T_R)|^2
\le e^2+4P(|T_R|>L)\le e^2+4B_0/L^2.
\tag{SA34}
\]
For either posterior-energy functional and any unit-bounded F,H, conditional expectation is an L² contraction and
\[
|\mathcal P(F)-\mathcal P(H)|\le2\|F(T_R)-H(T_R)\|_2.
\tag{SA35}
\]
Hence the supremum of the two-experiment energy difference is bounded by the maximum difference for the finite net, plus 4√(e²+4B₀/L²). The finite net differences vanish along every extracted subsequence described above. First let R tend to infinity, then L to infinity and e to zero. A sequence contradicting uniformity in α would have such an extracted subsequence, so SA29 follows. This argument handles scale-dependent choices of F in the supremum; it is stronger than testing a single F after extraction.

## 7. Complete erasure sufficiency and the small-strength endpoint

Use the exact three-term identity, at the same R, α, J, ε and F,
\[
\begin{aligned}
\mathcal P^E(F)-\mathcal P^{E,J,\epsilon}(F)
={}&[\mathcal P^E(F)-\mathcal P^G(F)]\\
&+[\mathcal P^G(F)-\mathcal P^{G,J,\epsilon}(F)]\\
&+[\mathcal P^{G,J,\epsilon}(F)-\mathcal P^{E,J,\epsilon}(F)].
\end{aligned}
\tag{SA36}
\]
Bound the first bracket by SA27, the second by SA24, and the third in absolute value by SA29. The first and third vanish at fixed J, ε uniformly in α∈[a,M]; SA23 removes the Gaussian posterior error on the same Binder-vanishing SQ subsequence. Therefore, for both experiments,
\[
\limsup_R\sup_{a\le\alpha\le M}\sup_{F\in\mathrm{BL}_1}
[\mathcal P^\bullet(F)-\mathcal P^{\bullet,J,\epsilon}(F)]
\le2C_M M e_J+2\epsilon^2 M B_0/c_J.
\tag{SA37}
\]
The family of tests came from §2 for the fixed M and profiles. It is independent of a. Send ε down to zero at fixed J, and then J to infinity. This proves zero loss uniformly on each positive compact interval.

For 0<α<a the finite noised-record posterior energy is at least the common prior mean squared. SA28 therefore bounds its complete-to-finite loss by αB₀≤aB₀. Splitting the supremum over (0,M] into (0,a) and [a,M] gives, after the stated ordered limits, an upper bound aB₀. Since a>0 was arbitrary, the upper bound is zero. This proves SA8.

This last argument does not claim uniformity of SA23 as α→0. It uses a separate exact small-strength bound on the prediction energy itself. Thus no deconvolution constant is sent to infinity at the same time as R. Gaussian and erasure records also need not be coupled to each other; the three energies in SA36 are numbers from their separately specified original experiments.

## 8. Ordered limits, source roles and remaining original gap

At fixed width and strength, all original target and countable-record limits are those proved in the cited complete-source theorems. FA takes finite outer boxes before invoking fixed-order infinite-state cumulant bounds, then passes to full countable outputs through cylinder approximation. LG takes finite free outer boxes, target-source removal and observation-window exhaustion in that order. LC constructs deterministic spatial coefficients in the one prescribed infinite state. These conventions are retained. The new polynomial argument involves a fixed finite polynomial before each smooth spatial approximation and does not interchange a lattice-scale limit with a growing polynomial degree.

At the scale stage for SA23, a, M and the deconvolution frequencies are fixed. At the finite-energy stage J and ε are fixed before R. SA8 sends R first, ε second, J third, and finally uses arbitrary a to cover the small-strength endpoint. M stays finite throughout. There is no rate assumption on δ_R beyond its convergence to zero along the already specified SQ subsequence, and no claim that such a subsequence exists.

Source chain and reading roles: FA is the root's frozen fisher-moment-complete-density.md (236 LF), with a separate complete native nonauthor review; LP is current's frozen latent-posterior-weak-comparison.md (325 LF), read completely by root before this derivation and independently reviewed by old; LG is old's frozen lipschitz-target-complete-channel-comparison.md (204 LF), likewise read completely by root and separately reviewed by current. Current's early normalized-half-jump discussion and its upstream role are disclosed in the LG review. LC and CI were fully read in root's preceding batch47 adoption; LC's exact spatial argument, the old review's participation in its noise subpart, and CI's independent noise review retain their stated roles. Published GLM143–222 and SQ1–150 were freshly reread for the strength-independent spatial bounds and actual scale construction. Their previously completed source audits are not replaced by this narrower fresh reread. Exact source bytes are recorded in the accompanying source identity file.

The new assertions here are SA13–21 at arbitrary finite strength, the explicit all-finite-strength application of FA/LP in SA22–24 without using large-strength likelihood equivalence, the strengthened range and small-strength estimate SA27–28, and the uniform all-target finite-energy comparison and composition SA29–37. They require a complete new nonauthor review before adoption. The statement does not retroactively enlarge the scopes of the frozen source manuscripts.

SA8 has the full finite-noise, all-bounded-Lipschitz form for these bulk records. Its coordinates are functions of the original complete bulk Gaussian or erasure record. It does not show that they are measurable in a retained separating boundary, recover complete microscopic boundary information from that record, or identify the conditional limit with the original plane CP17 law. No latent posterior TV, erasure/Gaussian experiment equivalence, positive critical Binder amplitude, fixed-power unique scaling limit, or conformal covariance is deduced. Those distinctions locate the remaining work on the original Ising question.
