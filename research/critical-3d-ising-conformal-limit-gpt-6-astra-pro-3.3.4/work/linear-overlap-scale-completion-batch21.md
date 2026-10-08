# Actual linear-overlap recovery: localization, residual certificates and its bubble scale

Ising 3.3.4, batch 21. Mathematical checkpoint: **dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef**, 2026-10-08 UTC. Derived by audit_scale; the coordinator co-developed the closed full-space optimization and residual certificate in §4. Neither contributor is an independent reviewer of this manuscript. Frozen batch-20 manuscripts are unchanged.

The source is the complete original Gaussian magnetic source at each real width. The observation law retains its source-induced fourth moment. Three results are proved here:

1. Finite energy makes the actual overlap matrix uniformly coercive, including signed observers. For each fixed source width its possibly unbounded infinite matrix has a canonical closed form, a bounded inverse, and a residual certificate for the entire deterministic linear optimum.
2. The certificate has a summable, explicit spatial tail. This controls the contribution of exterior control variates through their complete residual, not merely their small marginal signal.
3. For the predetermined cube observer at the source scale, its actual recovery fraction is comparable to the inverse normalized bubble cost. The established susceptibility refinement implies that this fraction decays more slowly than inverse source width. It does not give a positive limiting recovery fraction or a gap above the one-third threshold.

## 1. Exact inputs and reading boundary

All repository identities in the table refer to the checkpoint above. These are source identities, not claims that every ancestor of a source was freshly audited.

| Source, relative to research/ | Git blob | Actual adoption |
|---|---|---|
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/linear-overlap-schur-batch20.md | 92f7426eab397b2e70a6a89135249cb1dbb04f11 | Complete manuscript read in batch 20 and its original-law definitions, Gram identity and one-third ceiling rechecked here. |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/two-point-kernel.md | 6664464961c1a768dc82634ccb0080502720060a | Selected §1–3: the actual free critical covariance, MMS averaging, sliding-scale bound and the scope of covariance subsequences. |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/scale-orbit.md | cc909f3fe9e2b039afcadf4a21fed9ac5319c0fb | Selected §4–5: all-scale susceptibility estimates; regular variation, a tangent and a fixed pure power are distinct assertions. |
| critical-3d-ising-conformal-limit/work/susceptibility-bound.md | 4e52753101323f8d104c95965d2e9829aebdff97 | Full manuscript: infinite-state susceptibility lower bound, radial shell comparisons and the limitations of exponent inferences. |
| critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b | Full manuscript fetched at this immutable ref: strict all-scale growth and its fixed-earlier-scale order of limits. |

The author also reopened the primary [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2), footnote 1, (1.6) and Theorem 1.3, and [Aizenman–Duminil-Copin v4](https://arxiv.org/html/1912.07973v4), Theorem 5.6, (5.24), to check the applicable model, dimension and scale quantifiers. This was a statement-level primary-source check, not a new full review of either paper. The first unit's two displayed susceptibility derivations above were read in full. The Gaussian potential estimates needed below are rederived rather than imported from an unreviewed peer summary.

Let μ be the prescribed infinite-volume critical free state. Write

\[
 G(x)=\mathbb E_\mu\sigma_0\sigma_x,\qquad
 \chi_R=\sum_{\|x\|_\infty\le R}G(x),\qquad R\ge2.
 \tag{LL1}
\]

The actual inputs are positivity, translation and reflection symmetry, the nearest-neighbor Gibbs specification, GKS/Lebowitz, MMS, and

\[
 G(x)\le {A\over1+\|x\|_\infty},\qquad
 G(x)\le {A\chi_r\over r^3}\quad(r=\|x\|_\infty\ge1),
\]
\[
 \chi_L\le A(L/R)^2\chi_R\quad(L\ge R\ge2),\qquad
 \chi_R\le AR^2,\qquad
 {\chi_R\over R^{4/3}}\longrightarrow\infty.
 \tag{LL2}
\]

Changing between real radii and their integer parts only changes constants. Constants denoted A or c can change from line to line and depend only on the fixed model, unless a dependence is stated. No critical exponent, homogeneous covariance, covariance uniqueness or pure-power amplitude is assumed.

## 2. Source potentials and the actual output law

For real R≥2, put

\[
 w_x=e^{-|x|_2^2/(2R^2)},\quad X=\sum_xw_x\sigma_x,
 \quad h_x=\mathbb E(X\sigma_x)=(G*w)_x,\quad
 V=\mathbb E X^2,\quad\lambda=h_0.
 \tag{LL3}
\]

Every source is complete. Its sum is bounded for each fixed R. Positivity and Gaussian annuli, with the sliding estimate, give

\[
 \lambda\asymp\chi_R,\qquad
 \sum_xw_x\asymp\sum_xw_x^2\asymp R^3.
\]

Indeed the cube of radius R gives the lower bound for λ, and the annulus of radius 2^jR contributes at most a constant times exp(−c4^j)χ_(2^(j+1)R). The sum is bounded by Aχ_R. Since G is even,

\[
 h_x=w_x\sum_z w_zG(z)\cosh(x\cdot z/R^2)\ge w_x\lambda.
\]

The discrete Gaussian has nonnegative Fourier transform by its Poisson sum. Convolution with the positive-definite covariance G is consequently positive definite, so h_x≤h_0. Thus

\[
 \boxed{w_x\lambda\le h_x\le\lambda,\qquad
 V\asymp R^3\chi_R.}
 \tag{LL4}
\]

For r=||x||∞≥2R there is also a uniform remote-potential bound

\[
 \boxed{h_x\le {A R\chi_R\over r}.}
 \tag{LL5}
\]

To prove it, split the source sum at ||y||∞=r/2. For the inner part, MMS averaging and sliding give G(x−y)≤Aχ_R/(R²r), and the Gaussian source mass is O(R³). For the outer part,

\[
 w_y\mathbf1_{\{\|y\|_\infty>r/2\}}
 \le e^{-r^2/(16R^2)}e^{-|y|_2^2/(4R^2)}.
\]

The potential of the latter Gaussian is at most its value at zero, O(χ_R). Its exponential factor is bounded by AR/r. This proves LL5 without any pointwise lower power law.

Take two independent original replicas σ,τ, and let Y=Σwτ. The positive lift used and identified with the original finite-observation law in MR/RL/LO gives joint density (X+Y)²/(4V) for S=+1 and (X−Y)²/(4V) for S=−1, relative to μ⊗μ. Each sign has probability one half. Its output marginal ν has density

\[
 {X^2+Y^2\over2V},\qquad q_x=\sigma_x\tau_x.
 \tag{LL6}
\]

For every finitely supported real a, define T_a=Σa_xq_x. Then

\[
 k_x=\mathbb E(Sq_x)={h_x^2\over V},\qquad
 \mathsf B_{xy}=\mathbb E_\nu(q_xq_y)
 ={G(x-y)\mathbb E_\mu[X^2\sigma_x\sigma_y]\over V},
\]
\[
 H_a=k\cdot a,\qquad R_a=a^{\mathsf T}\mathsf B a,
 \qquad\Theta_a={H_a^2\over R_a}.
 \tag{LL7}
\]

Zero statistics are assigned Θ=0. All coefficients and observation sets are deterministic; no mark, current or hidden component is disclosed. The source response in the second matrix is retained. The elementary GKS and Lebowitz estimates give the entrywise bounds

\[
 G(x-y)^2\le\mathsf B_{xy}
 \le G(x-y)^2+{2h_xh_yG(x-y)\over V}.
 \tag{LL8}
\]

LL8 is not a Loewner comparison with the entrywise lower matrix. Its uses for signed a below take absolute values or use different genuine positive forms.

## 3. Coercivity and an exterior linear-prediction comparison

Set

\[
 \kappa_\beta={1\over2}\operatorname{sech}^2(6\beta_c)>0.
 \tag{LL9}
\]

For a finite spin linear combination U=Σb_xσ_x, condition first on the odd sublattice. The even spins are conditionally independent, and each conditional variance is at least sech²(6β_c), because a site has six neighbors. Consequently Var U is at least that constant times Σ_even b_x². Conditioning on the even sublattice gives the corresponding odd sum. Taking their average proves

\[
 b^{\mathsf T}G b\ge\kappa_\beta\|b\|_2^2.
\]

One may make the infinite-volume step entirely through finite free boxes: their even and odd conditional laws are finite products, every local field has absolute value at most 6β_c, and the same constant holds even at the boundary. For a fixed finite b, the covariance inequality passes to the prescribed free-box limit. Equivalently the infinite Gibbs specification gives the same two conditional product laws. Spin-flip symmetry identifies the covariance with G. No uniqueness assumption for all critical Gibbs states is needed.

On a finite observation set K, the matrix

\[
 \Gamma_{xy}={\mathbb E[X^2\sigma_x\sigma_y]\over V}
\]

is positive semidefinite and has diagonal one. The Schur product theorem applied to G_K−κβI and Γ_K yields

\[
 \boxed{\mathsf B_K\succeq\kappa_\beta I.}
 \tag{LL10}
\]

This is an actual output-law lower bound, uniform in the source width and the finite observation set, including signed coefficients. It is not an upper boundedness assertion about the infinite matrix.

The complete Gaussian source creates no additional volume hypothesis in this passage. First hold a finite source truncation and K fixed and take the free-box limit of their finitely many spin moments. Then remove the source truncation: at fixed R the omitted spin sum is bounded uniformly in every configuration by its summable Gaussian tail. All moments in V, h and Γ therefore converge, with V>0. Alternatively Γ is directly the Gram form E[X²(Σbσ)²]/V of the already constructed infinite state. Thus neither a finite-domain covariance nor a different tilted state has replaced the prescribed law.

There is another genuine form comparison. Cauchy–Schwarz gives Γ_K≽h_Kh_Kᵀ/V. Schur multiplication by G_K therefore gives

\[
 \mathsf B_K\succeq {D_hG_KD_h\over V}.
 \tag{LL11}
\]

The Gaussian source is strictly positive everywhere, so each h_x>0. Optimizing the resulting quotient after setting b=D_ha proves

\[
 \boxed{\Theta_K^*\le {h_K^{\mathsf T}G_K^{-1}h_K\over V}\le1.}
 \tag{LL12}
\]

The last expression is the ordinary linear prediction fraction for X from the original spins on K, using their actual covariance G. It can be used with K outside a prescribed region. LL12 does not give a uniform exterior prediction estimate unless that separate covariance-space problem is actually bounded.

## 4. The full deterministic linear optimum and its residual

Fix R throughout this section. LL5 gives k∈ℓ²(ℤ³). LL8, the infrared bound and the bounded potential h≤λ show that every column of B belongs to ℓ²: for fixed y and x sufficiently far from the source and y, its entry is O(||x||∞^−2). There is no claim that B is a bounded operator on ℓ².

Define T on finite sequences by a↦T_a in L²(ν). It is closable as a map from ℓ². Indeed, if a_n→0 in ℓ² and T_a_n→Z in L²(ν), then, for every fixed j,

\[
 \langle Z,q_j\rangle
 =\lim_n\langle a_n,\mathsf B e_j\rangle_{\ell^2}=0.
\]

But Z belongs to the closed linear span of the q_j, so Z=0. Let T̄ be the closed operator, and let B_F=T̄* T̄ be its positive self-adjoint form operator. Equivalently, it is the Friedrichs extension of the positive symmetric matrix operator on finite sequences. LL10 passes to the closed form, hence

\[
 \mathsf B_F\succeq\kappa_\beta I,\qquad
 \|\mathsf B_F^{-1}\|\le\kappa_\beta^{-1}.
 \tag{LL13}
\]

The range of T̄ is closed: a Cauchy sequence of its outputs is Cauchy in ℓ² by LL10, and closedness supplies its limit in the range. Therefore its range is precisely the closed L²(ν) linear span of all finite overlap statistics. This specifies the observation class. It does not assert convergence of canonical box partial sums for every arbitrary ℓ² coefficient sequence.

For precision about the core and the operator extension, the form domain is the completion of finite sequences in the norm (||a||₂²+||T_a||²)^(1/2), realized as the graph domain of T̄. A finite a has the column-sum vector Ba∈ℓ²; the identity ⟨T_a,T_b⟩=⟨Ba,b⟩ extends from finite b to that graph domain by density. Hence a is in the operator domain of B_F and B_Fa=Ba. This verifies the extension used below without assuming an entrywise-defined bounded operator on all of ℓ².

With a_*=B_F^−1k, form duality shows that T̄a_* is the orthogonal projection of the hidden sign S onto this closed linear observation space. Indeed its pairing with every finite T_a equals k·a=E(ST_a), and finite statistics form a core. It follows that

\[
 \boxed{
 \Theta_\infty
 :=\sup_{a\text{ finite},\,a\ne0}\Theta_a
 =\langle k,\mathsf B_F^{-1}k\rangle
 =\lim_{K\uparrow\mathbb Z^3}k_K^{\mathsf T}\mathsf B_K^{-1}k_K.}
 \tag{LL14}
\]

The limit is monotone along finite boxes, or any nested exhaustion. The finite-support variational identity is the ordinary quadratic supremum of 2k·a−aᵀBa. Passing over the form core proves LL14; no inverse of a formally unbounded covariance matrix has been silently used.

For every finite a, Ba∈ℓ² and a lies in the operator domain of B_F, because the Friedrichs extension extends the finite matrix operator. Put

\[
 J(a)=2k\cdot a-a^{\mathsf T}\mathsf B a,
 \qquad r(a)=k-\mathsf B a.
\]

Completing the square in the closed form gives the exact error and its coercive bound:

\[
 \boxed{
 \Theta_\infty-J(a)
 =\langle r(a),\mathsf B_F^{-1}r(a)\rangle
 \le\kappa_\beta^{-1}\|r(a)\|_2^2.}
 \tag{LL15}
\]

For the actual optimizer a_K=B_K^−1k_K, extended by zero, J(a_K)=Θ_K* and the residual is zero on K. Hence

\[
 \boxed{0\le\Theta_\infty-\Theta_K^*
 \le\kappa_\beta^{-1}
 \sum_{x\notin K}\left|k_x-\sum_{y\in K}\mathsf B_{xy}(a_K)_y\right|^2.}
 \tag{LL16}
\]

The subtraction in this residual is essential. A small exterior signal k alone does not bound the improvement from exterior variables correlated with the existing observer; those variables can cancel its noise. LL16 retains that correlation. All entries are actual moments of the unchanged source and output law. To use it numerically, those moments themselves need rigorous input bounds; no effective critical moment evaluation or finite-volume convergence rate is supplied here.

The already proved LO1 applies to every finite quotient in LL14, so it also gives

\[
 \Theta_\infty\le{1+\delta_R\over3-\delta_R},\qquad
 \delta_R={3V^2-\mathbb EX^4\over2V^2}.
 \tag{LL17}
\]

This extension introduces no new proof of the LO ceiling. In particular full-space optimization does not bypass its missing positive gap.

## 5. A rigorous spatial tail for the full residual

Let finite a be supported in the cube of radius m. For r=||x||∞≥2max(R,m,1), LL4–5 and the infrared estimate imply

\[
 k_x\le {A\chi_R\over Rr^2},\qquad
 \mathsf B_{xy}\le {A\over r^2}\quad(y\in\operatorname{supp}a).
 \tag{LL18}
\]

For the second inequality, the G² term is O(r^−2). Its source-response term is at most Aχ_R/(R²r²), which is also O(r^−2) by χ_R≤AR². Thus

\[
 |r(a)_x|\le {A\over r^2}
 \left({\chi_R\over R}+\|a\|_1\right),
\]
\[
 \boxed{\sum_{\|x\|_\infty>L}|r(a)_x|^2
 \le {A\over L}\left({\chi_R\over R}+\|a\|_1\right)^2,
 \quad L\ge2\max(R,m,1).}
 \tag{LL19}
\]

The last step sums the lattice shell r² against r^−4. LL15 therefore admits a finite interior residual sum plus LL19's explicit exterior remainder. This is a fixed-source certificate; its dependence on R and the actual coefficients is displayed, not suppressed.

An observer supported wholly outside a radius sR, s≥2, also has the simpler uniform bound obtained directly from LL10 and k∈ℓ²:

\[
 \boxed{\sup_{\operatorname{supp}a\subset\{\|x\|_\infty>sR\}}
 \Theta_a\le {A\over\kappa_\beta}
 {\chi_R^2\over R^3s}
 \le {A\over\kappa_\beta}{R\over s}.}
 \tag{LL20}
\]

The supremum first runs over finite deterministic signed observers and then their closed linear completion. Consequently observers entirely beyond radius R^(2+ε) have recovery tending to zero for every fixed ε>0. The displayed estimate does not prove negligible recovery beyond every large fixed physical multiple sR. Nor does LL20 alone bound the improvement obtained by adding exterior control variates to interior data; that question uses LL16.

## 6. The actual scale of a predetermined cube observer

Let A_R={x:||x||∞≤R}, choose a_x=1_(A_R)(x), and write

\[
 b_R=\sum_{\|z\|_\infty\le R}G(z)^2,
 \qquad D_R={R^3b_R\over\chi_R^2}.
 \tag{LL21}
\]

The symbol b_R denotes a bubble sum, not a field normalization. Cauchy–Schwarz gives D_R≥c>0. The claim is an actual original-law comparison valid at all real R≥2:

\[
 \boxed{\Theta_{\rm cube}(R)\asymp D_R^{-1}
 ={\chi_R^2\over R^3b_R}.}
 \tag{LL22}
\]

First LL4 gives h_x≍χ_R throughout A_R, and V≍R³χ_R, so H_a≍χ_R. The unweighted bubble energy is

\[
 E_a=\sum_{x,y\in A_R}G(x-y)^2\asymp R^3b_R.
 \tag{LL23}
\]

For the lower bound, restrict displacements to the cube of radius R, where the overlap multiplicity of A_R with its translate is at least cR³. For the upper bound use displacements up to radius 2R. MMS and axial monotonicity give b_(2R)≤Ab_R: if q(n)=G(ne_1), the same ℓ¹/ℓ∞ shell argument as for χ gives b_R≍Σ_(n≤R)(n+1)²q(n)², and the extra shell is bounded by AR³q(floor R)²≤Ab_R. Floor changes at real radii are harmless by fixed-factor comparison.

The second quadratic quantity from LO5 satisfies

\[
 J_a={1\over V}\sum_{x,y\in A_R}h_xh_yG(x-y)
 \le A\chi_R^2.
 \tag{LL24}
\]

Here h≤λ≍χ_R, the covariance sum over the cube is O(R³χ_R), and V≍R³χ_R. Since this a is nonnegative, LL8 can legitimately be summed to obtain

\[
 E_a\le R_a\le E_a+2J_a.
\]

The inequality χ_R²≤|A_R|b_R makes J_a≤AE_a. Thus R_a≍E_a, proving LL22. This proof retains the actual fourth response between its GKS and Lebowitz bounds; it does not assert that response vanishes or that the output is Wick Gaussian.

There is a useful unconditional interpolation bound:

\[
 \boxed{b_R\le A\sqrt{\chi_R}.}
 \tag{LL25}
\]

For 1≤r≤R, LL2 and monotonicity give

\[
 G(z)\le A\min\{(1+r)^{-1},\chi_R(1+r)^{-3}\}
 \quad(\|z\|_\infty=r).
\]

Sum the squared first bound for r≤sqrt(χ_R), whose total is O(sqrt(χ_R)), and the squared second bound beyond that cutoff, whose total is O(χ_R²χ_R^(-3/2)). If the cutoff exceeds R, the infrared estimate alone yields O(R)≤O(sqrt(χ_R)). The origin is absorbed since χ_R≥1. Combining LL22, LL25 and the fully credited strict susceptibility refinement gives

\[
 \boxed{\Theta_{\rm cube}(R)\ge
 c{\chi_R^{3/2}\over R^3},\qquad
 R\Theta_{\rm cube}(R)\longrightarrow\infty.}
 \tag{LL26}
\]

No rate is assigned to the final divergence. In particular it permits Θ_cube→0. Along any chosen sequence, a uniform positive lower bound for this specific cube observer is equivalent, up to model constants, to bounded D_R. The complete optimized observer may behave differently; LL22 is not an equivalence for the signed optimum over all observation sites.

## 7. What the estimates do and do not pay

LL14–19 close the definition and fixed-source truncation problem for the entire deterministic linear class. They do not establish a uniform continuum operator limit. LL22 isolates the exact two-point scale cost of one simple actual observer and LL26 supplies a nonzero all-scale quantitative lower bound. Neither result makes that lower bound cross one third.

This is not merely a missing numerical constant in a Wick calculation. With the notation of LO5, the lower certificate obtained by discarding the favorable fourth response is H_a²/(E_a+2J_a); the exact Gram decomposition already gives E_a+2J_a≥3H_a². Such a certificate itself cannot exceed one third. A positive critical gap still needs quantitative original fourth response, or a different proved recovery mechanism.

There is a second obstruction to writing a continuum variational problem without further assumptions. Weak convergence of the normalized covariance, including its known subsequence regularity away from the origin, does not itself justify squaring that kernel. The cube's cost D_R is a concrete manifestation of this extra requirement. A continuous overlap-noise form needs control of the normalized bubble measure and its possible concentration, as well as the mixed original fourth slice. This manuscript assumes neither that control, covariance uniqueness, contact removal, nor a pure-power law. It does not choose a tangent and relabel it as the all-scale target.

The missing original input remains a deterministic actual observer with Θ≥1/3+η uniformly at large Gaussian source widths, or another sufficient positive-deficit certificate. Even that input would not by itself finish fixed pure-power normalization, all-real-mesh field and mixed-moment convergence, or full admissible Möbius covariance. No finite enumeration, numerical critical extrapolation or mathematical checker replay is used in this manuscript.
