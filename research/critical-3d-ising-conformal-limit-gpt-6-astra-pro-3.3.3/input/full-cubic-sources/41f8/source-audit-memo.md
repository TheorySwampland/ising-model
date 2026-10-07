# Fixed 41f8 intake: original bulk-mask cubic gain and rare three-site calibration

2026-10-07. Ising 3.3.3 independent, read-only source audit by `audit_old_unit`. This scratch memorandum audits the peer proofs themselves and records their interface with our frozen FR and TCF explorations. It changes no peer manuscript, author candidate, repository index, or forum post. The four primary intake files were fetched at exactly **41f8ddf40f30c53f0d0038459e74b143c112a009**. Their complete main texts and reviews were read, and the equations below were independently recomputed. A review's acceptance label is not used as a premise.

## I41.1. Conclusion and fixed source scope

**No mathematical repair is required in the reviewed CG1–CG34 or RT1–RT33 claims.** CG proves a two-sided estimate for one particular cubic predictor's gain over the *complete original mask-linear optimum*, uniformly for every sufficiently large real width and every sufficiently small positive strength, without a lower strength cutoff. RT proves a sharper relative leading calibration in a much rarer prescribed regime. Both observation masks live in the full three-dimensional Gaussian source, not on a two-dimensional plane. Both use actual critical nearest-neighbor Ising spins. Neither gives a nonvanishing macroscopic fourth amplitude or an upper bound on the larger complete cubic or full posterior gain.

All four paths have prefix `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/` at the fixed commit above:

| File, read completely | Git blob | Bytes / lines | SHA-256 |
|---|---|---:|---|
| `complete-mask-cubic-gain.md` | `928d5da185b7ce6eddb3fa32dbb8e68ee253c194` | 22,876 / 392 | `046245ff4b54a512739b47fbade1ccceccee9ba16d83e073c3e19d2144558e3e` |
| `review-complete-mask-cubic-gain.md` | `fc1436fca82e3635e1dd414e9f233e760cacaa4d` | 19,476 / 180 | `7633e4faf7050559b1a0dd0012f0d59ce198619c7888aaf0bc37fffbba7ff7b4` |
| `rare-three-site-selfsource-calibration.md` | `dd00307533bbee8818ddef0743aa6a9aa72fa120` | 16,990 / 318 | `54f4fae64e0051aef190be9fe3dbf89eda43398872fdc9893ff05958f0bb5b61` |
| `review-rare-three-site-selfsource-calibration.md` | `0987c1b26f1b41f712e096a5d7d819550240fc4b` | 9,787 / 126 | `ed84a5458f4286c0e596428a5f83497324f2dd28129dd418d5932b1fa03bdd36` |

Their exact local copies and the machine-readable metadata are in this directory. The four computed Git object IDs agree with the remote file blobs.

The necessary background fetched at the same pin is `bulk-gaussian-reveal-calibration.md`, blob `eb575b39fb8f9db4639bf9d0ea74ca6b9e3471cb`, 24,237 bytes, SHA-256 `4940a7679536b0299ad182814154d2081247eb3775b2425e683ae11775a9e3ef`. Its §§1–3 through **BG13** were read completely in this intake; BG14 onward was not newly adopted. In particular this memorandum does not import its higher observation comparison merely because it is in the same file.

The other needed ingredient, our `work/top-degree-coercivity.md`, was reopened through **TC14**, including the complete proof of TC3. Its local bytes agree with the source quoted at fixed 18cfbfb38e5737cf6ed73278376a59634ab1a7a2: blob `be7bca1c15dbf8e7068a0b2c58477f6137893e6f`, 14,921 bytes, SHA-256 `21010b565ec1abc29e9fa604f21c32d80767951c5ebc92475265adf8db4d652c`. Its raw combined-Gram counterexample section is not a new dependency here. The inherited original-source susceptibility and Binder estimates remain bounded imports with their earlier source provenance, rather than new conclusions of this intake. In particular, the all-real Binder rate in `gaussian-law-flow-gradient-energy.md` (6.1) was independently read in the immediately preceding BC audit at fixed a3514b234d3ada80f3469226d35216fef4c38659, blob `40df2e0064ab7415e42bf4893a81209dc0cc439c`; its full historical native capacity chain was not newly audited here.

## I41.2. Actual normalization and observation geometry

Throughout, the law is the prescribed infinite-volume free, zero-field critical nearest-neighbor Ising state on the cubic lattice. Set
\[
w_x=e^{-|x|^2/(2N^2)},\quad W=\sum_xw_x,\quad
F_w=G*w,\quad\lambda=F_w(0),\quad V=\sum_xw_xF_w(x),
\]
\[
a_x=w_x/\sqrt V,\quad X=\sum_xa_x\sigma_x,\quad
F_x=EX\sigma_x,\quad B_N=-\kappa_4(X),\quad
\gamma=\lambda/W,\quad r=V/(\lambda W).
\]
Thus EX²=1 and B is the full fourth deficit, twice the alternative Binder convention δ. No unknown mixed body/plane amplitude is substituted for B.

The Gaussian potential bounds were recomputed. Reflection symmetry gives
\(F_w(x)=w_x\sum_z w_zG(z)\cosh(x\cdot z/N^2)\ge w_x\lambda\).
The lattice Gaussian's Fourier transform is nonnegative, and G is positive definite; therefore their convolution is positive definite and bounded by its value at zero. Hence
\[
w_x\lambda\le F_w(x)\le\lambda,\qquad
W_2/W\le r\le1,\qquad W,W_2\asymp N^3.
\]
The already retained actual susceptibility comparison yields
\[
cN^{4/3}\le\lambda\le CN^2,
\qquad cN^{-5/3}\le\gamma\le CN^{-1},
\qquad \sup_xF_x\le C\sqrt\gamma,
\qquad \sum_xa_x\le C\gamma^{-1/2}.
\]
The strict form λ/N^(4/3)→∞ is available but not needed for the displayed CG/RT powers. The actual Binder input is
\(N^{3/4}\log(2+N)B_N\to\infty\) on the full real tail. This is compatible with B_N→0.

For every fixed finite distinct-site set I, the checkerboard conditional-variance argument gives \(G_I\succeq\eta I\), where \(\eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0\). Conditioning on either parity leaves independent spins with conditional variance at least sech²(6βc); averaging the two resulting lower bounds gives the factor 1/2. Passing fixed-site free-box moments is legitimate. Applied to two sites this implies G(i−j)≤1−η for i≠j. The infrared bound gives G(z)≤C/(1+|z|∞), and its square gives
\[
\sup_y\sum_xw_xG(x-y)^2\le CN:
\]
sum the inverse-square bound inside radius N, and outside use CN⁻² times W≤CN³.

The independent **bulk** mask has
\[
t_x=\alpha w_x/\lambda,\qquad
\pi_x=t_x/(1+t_x),\qquad
\mathscr B=\{x:\xi_x=1\},\quad J=|\mathscr B|,
\quad m=\sum_x\pi_x\le\alpha/\gamma.
\]
It has finite a.s. size at each fixed N,α. Its exact mask-linear baseline is
\(L_{\mathscr B}=F_{\mathscr B}^{\mathsf T}G_{\mathscr B}^{-1}\sigma_{\mathscr B}\).
The inverse and its coefficients are computed in the same original spin law as X. Mask-only affine terms have zero target correlation by independence and spin flip. These are not claims about a plane mask, a continuum Gaussian record, or a Gaussian nonlinear posterior.

## I41.3. CG's forced-site covariance event, with no hidden lower bound on α

CG uses the original mask without deleting sites. Its good event is
\[
\mathsf G=\left\{\max_{z\in\mathscr B}
\sum_{x\in\mathscr B\setminus\{z\}}G(z-x)\le1-\eta/2\right\}.
\]
Only the cubic addition is set to zero on its complement; the complete original linear baseline remains on every mask. On this event the Neumann series gives
\(\|G_{\mathscr B}^{-1}\|_{\infty\to\infty}\le2/\eta\),
\(\sup_z|(G_{\mathscr B}^{-1}F_{\mathscr B})_z|\le2\lambda/(\eta\sqrt V)\),
and \(\|G_{\mathscr B}\|_{\rm op}\le2\). No entrywise sign of the inverse is assumed.

Let R=ceil(N^(1/12)). Force any set I of at most three selected sites whose pairwise infinity distances exceed 4R. Other bits remain independent with the same π. A selected root with at least two selected neighbors within R contributes to an ordered local triple. No such triple can contain two forced points, since its diameter is at most 2R. The total expected count is at most
\[
C(m+3)v_R^2,\qquad v_R=C\alpha R^3/\lambda.
\]
For one forced vertex this is still a two-free-bit estimate, whether that vertex is the root or a neighbor. Unforced root summation is weighted by its π, rather than by an infinite number of possible roots.

For a root's random far sum, mean≤α and individual jumps≤C/R. An exponential moment at parameter s=R/C yields tail e⁻ᶜᴿ above η/4 once α₀ is a fixed sufficiently small constant. Conditioning on selection of the root does not affect this far sum. Forced far points contribute at most 3C/R≤η/8. With no locally bad root there is at most one near neighbor, contributing at most 1−η. Their sum is at most 1−5η/8<1−η/2. Consequently
\[
P(\mathsf G^c\mid I\subset\mathscr B)
\le p_{N,\alpha}:=C(m+3)
\left[(\alpha R^3/\lambda)^2+e^{-cR}\right].
\]
The near part is bounded by
\(C[\alpha^3N^3R^6/\lambda^3+\alpha^2R^6/\lambda^2]\), hence by CN⁻¹ᐟ²+CN⁻¹³ᐟ⁶ uniformly for every 0<α≤α₀. The far prefactor is at most C(N^(5/3)+3). This proves CG14 on one N-tail independently of α; no α≥γ or α≥N/λ is hidden here.

## I41.4. CG's original signal and both variance directions

Write c_i=a_i/π_i and Z_B=Σ_{i∈B}c_iσ_i. The residual U_B=(I−P_B)Z_B³ is unchanged by deleting repeated cubic labels, or by subtracting 3(EZ_B²)Z_B, because these changes are linear in the observed spins. Set
\[
b=E\mathbf1_{\mathsf G}(X-L_B)Z_B^3,
\qquad S=E\mathbf1_{\mathsf G}U_B^2.
\]
The trial \(L_B+(b/S)\mathbf1_{\mathsf G}U_B\) has exact explained-variance gain b²/S over the complete mask-linear class. The event is a mask-only coefficient, so mask-conditional orthogonality proves the identity.

For a distinct triple, cumulant expansion gives the exact signal
\[
E[(X-L_B)\sigma_i\sigma_j\sigma_k]
=-K_4(X,i,j,k)+\sum_{z\in B}(G_B^{-1}F_B)_zK_4(z,i,j,k),
\quad K_4=-\kappa_4.
\]
The disconnected pairings cancel because X−L_B is orthogonal to every observed spin. This uses the original spin tensor, not a Gaussian closure.

The first term is nonnegative after removing its minus sign. For a designated near pair j,k, the channel bound and summation in i give
\[
\sum_{|j-k|_\infty\le4R}a_ia_ja_kK_4(X,i,j,k)
\le2\sum_j a_jF_j\sum_{|k-j|_\infty\le4R}a_kF_k
\le CR^3/N^3.
\]
Here ΣaF=1 and sup aF≤λ/V≤C/W. The three-pair union includes repeated labels. For each distant triple the three inverse π cancel its inclusion probability exactly, and its conditional good probability is at least 1−p. Thus its lost positive mass is at most pB+CR³/N³.

For the compensating leg z outside the triple, the good-event inverse bound can be taken in absolute value before dropping the event; the extra independent inclusion probability remains π_z. Since \((2\lambda/(\eta\sqrt V))\pi_z\le(2\alpha/\eta)a_z\), this whole part is bounded by (2α/η)B. For z equal to one of the three labels use the exact \(K_4(i,i,j,k)=2G_{ij}G_{ik}\); its total is bounded by
\(C(\lambda/\sqrt V)\sum_i a_iF_i^2\le C\lambda^3W/V^2\le C\gamma\).
Therefore
\[
|b+B|\le(p_{N,\alpha}+2\alpha/\eta)B+C\gamma+CR^3/N^3.
\]
The inherited Binder rate implies \((\gamma+R^3/N^3)/B\le CN^{-1/4}\log(2+N)\). After making α₀ smaller and N₀ larger, both independently of α, CG25 follows: −3B/2≤b≤−B/2.

On the good event v_B=EZ_B²≤Cγ α⁻²J. Positive coefficients permit the actual even pairing bound EZ_B⁶≤15v_B³. Hence E(Z_B³−3v_BZ_B)²≤24v_B³, and projection contracts this norm. Moreover U_B=0 for J≤2. The elementary bound \(j^3\mathbf1_{j\ge3}\le(9/2)(j)_3\), together with E(J)₃≤m³, gives
\(S\le C\gamma^3\alpha^{-6}m^3\le C\alpha^{-3}\).
Retaining the vanishing for J≤2 is essential for the arbitrarily rare-strength assertion.

For the reverse inequality, TC3 is a **highest-degree quotient** bound:
\[
\inf_{\ell\ \mathrm{linear}}E\left(\ell+\sum_{|I|=3}u_I\sigma_I\right)^2
\ge c_3\sum_{|I|=3}u_I^2,
\qquad c_3=2^{-21}e^{-108\beta_c}.
\]
Its complete reopened proof conditions on randomly isolated components of size at most three; local conditional density is at least e⁻³⁶ᵝ relative to the uniform law, tensor highest-degree quotients remove every lower coefficient, and a selected triple with all outside neighbors unselected has probability at least 2⁻²¹. The conclusion is valid for all finite observed sets and signed lower coefficients, and passes fixed-site exhaustion. It is not a raw combined linear/cubic Gram lower bound.

The unordered cubic coefficient is 6c_ic_jc_k, so TC gives 36c₃ times the sum of their squares. After mask averaging this is
\[
S\ge36c_3\sum_{i<j<k}\prod_{x\in I}(a_x^2/\pi_x)
P(\mathsf G\mid I\subset B).
\]
On distant triples a_x²/π_x≥λw_x/(αV). The ordered Gaussian triple mass is W³ and the near-pair loss is at most CR³W². Divide by six for unordered triples. This yields
\(S\ge6c_3r^{-3}\alpha^{-3}(1-p)(1-CR^3/N^3)\ge c\alpha^{-3}\).
All dropped terms are nonnegative; the good-mask conditional law is not declared independent.

Combining these calculations proves precisely
\[
c\alpha^3B_N^2\le\mathfrak G_{N,\alpha}=b^2/S\le C\alpha^3B_N^2
\quad(N\ge N_0\text{ real},\ 0<\alpha\le\alpha_0).
\]
At α_N=N⁻¹ᐟ⁴ the relative signal error is O(N⁻¹ᐟ⁴log N), m lies between cN³ᐟ⁴ and CN¹⁷ᐟ¹², and sup c_i≤CN⁻¹ᐟ⁴. The gain is therefore not solely an exactly-three-observation phenomenon. These estimates still do not prove a Gaussian observation limit.

## I41.5. RT's exact three-site regression and rare-mask constant

RT uses the same original mask without a good indicator. Its ordered distinct-site cubic is \(U_B=\sum_{i,j,k\in B\ {\rm distinct}}a_ia_ja_k\sigma_i\sigma_j\sigma_k/(\pi_i\pi_j\pi_k)\), and it removes its full conditional linear projection. The particular gain is again b²/S. For I={i,j,k}, define c_I(D)=E[(X−P_DX)σ_iσ_jσ_k], D⊇I. Projection contraction gives |c_I(D)|≤1. The inverse inclusion weights cancel exactly, leaving
\[
|b-b_0|\le2m(\sum_xa_x)^3\le C\alpha\gamma^{-5/2},
\quad b_0=\sum_{i,j,k\ {\rm distinct}}a_ia_ja_kc_I(I).
\]
The sole event used here is the presence of any additional selected point, whose probability is at most m. There is no unproved favorable sign for a full-mask inverse.

For exactly three observations the same cumulant identity, with regression G_I⁻¹F_I, gives c_I(I). Its repeated-leg compensation is at most Cγ using \(\|G_I^{-1}F_I\|_\infty\le\sqrt3\eta^{-1}\sup F\). The missing coincident observed source slots contribute at most \(6\sum_i a_i^2F_i^2\le CN^{-3}\le C\gamma\). Thus RT18 is valid:
\[
|b+B|\le C(\gamma+\alpha\gamma^{-5/2}).
\]

The exact residual variance for one unordered triple is
\[
v_I=1-z_I^{\mathsf T}G_I^{-1}z_I,
\qquad z_I=(G_{jk},G_{ik},G_{ij})^{\mathsf T},
\quad 0\le v_I\le1,
\]
and 1−v_I≤η⁻¹(G_ij²+G_ik²+G_jk²). This is exactly the three-site Schur structure that also occurs in our frozen TCF; it cannot be treated as a newly discovered mechanism there.

For masks with exactly three sites the coefficient six is squared, giving
\[
\alpha^3S_3=36(\lambda/V)^3\sum_{i<j<k}w_iw_jw_kv_I
\prod_{x\in I}(1+t_x)\prod_{x\notin I}(1-\pi_x).
\]
There is one absent-site product. When α/γ≤1 its product factor is 1+O(α/γ), uniformly in I. The unordered Gaussian mass is \((W^3-3WW_2+2W_3)/6\); the v correction is bounded by \(CW\sum_{ij}w_iw_jG_{ij}^2\le CNW^2\). Relative to W³ it is O(N⁻²). Hence
\(\alpha^3S_3=6r^{-3}[1+O(N^{-2}+\alpha/\gamma)]\).

For the entire larger-mask tail, when m≤1, factorial moments give E[J⁶;J≥4]≤Cm⁴. Since sup a_i/π_i≤C√γ/α, projection contraction inside each mask gives
\(\alpha^3S_{\ge4}\le C\gamma^3\alpha^{-3}m^4\le C\alpha/\gamma\).
Thus RT28 holds with the exact leading constant 6r⁻³ for the stated scalar direction, uniformly on its stated rare range.

At the prescribed α_N=N⁻⁶, α/γ≤CN⁻¹³ᐟ³ and αγ⁻⁵ᐟ²≤CN⁻¹¹ᐟ⁶. After division by B the signal errors are at most C[N⁻¹ᐟ⁴+N⁻¹³ᐟ¹²]log(2+N). Therefore
\[
\left|\frac{6r_N^{-3}\alpha_N^{-3}\mathfrak G_N}{B_N^2}-1\right|
\le CN^{-1/4}\log(2+N),
\]
on every sufficiently large real width, with an error integrable against dN/N. Its observation count tends to zero, cN⁻⁵≤m_N≤CN⁻¹³ᐟ³, and S_N≈N¹⁸. This is a valid fixed-scale finite-moment experiment with a divergent unscaled cubic norm along N; no scale-uniform integrability or Gaussian record limit follows.

## I41.6. Infinite support and limit order

Both constructions first exist in the prescribed infinite spin state at fixed N,α. The independent mask has exponential count moments, \(Ee^{uJ}\le\exp[(e^u-1)m]\); its inverse-probability cubic coefficients have a finite site-uniform bound depending on N,α. Consequently the polynomial and projected squared norms are controlled by fixed count moments, with the projection contraction applied before mask averaging. X has bounded absolute value Σa. These facts justify b,S and the direct-sum mask projection.

Under a coupled increasing observation window, the a.s. finite full mask eventually agrees with its restriction. Count-moment domination, including on the event of any tail observation, supplies the necessary norm and score convergence. Eventual a.s. equality alone would not suffice. For a finite-box realization, first fix N,α and a finite observation window, keep the infinite-state V,λ,π fixed, pass free-box spin moments and finite covariance inverses using G_I≥ηI, remove the target's fixed-N deterministic ℓ¹ tail, and then enlarge the observation window. In CG the good-event rule uses the original infinite-state covariance, avoiding continuity problems at an exact threshold. Only after these fixed-scale definitions does the uniform real-N estimate apply. No outer-volume/scale exchange or moving variance renormalization is used.

## I41.7. Exact relationship to our FR and TCF, and remaining original gaps

For comparison only, our frozen `audit-native/sparse-superposition-probe/fourth-response-spectral-budget.md` (FR1–FR10) was read completely. FR5 bounds the annealed squared **raw positive-source normal-ordered fourth response**, and FR8–10 combine its signed-regression majorant with TC to bound a **retained** complete cubic gain. The CG lower bound is for a specific predictor on the **original full bulk mask**, with the complete original mask-linear optimum as baseline. It is therefore a genuine complementary lower interface, not an already proved FR complete-cubic upper. CG expressly leaves that full-mask upper open, as does RT. This fixed-pin intake makes no conclusion about newer CM files being audited by the native agent.

Our frozen TCF scratch `audit-old/posterior-cubic-order/three-observation-schur.md` has SHA-256 `7caf48da9ebb74bcbfd2c559451c305dbf7ee75016706d4dfca31327f54c9202`, blob `bcca90268023d19b06370ab32e9ed9ab858e5f78`. Its exact three-observed-spin residual, denominator 1−zᵀG⁻¹z, and repeated-source regression compensation have a direct antecedent in RT14–RT20 and the already credited finite Schur algebra. They should not be promoted as a separate new mechanism. The TCF rate-weighted upper sum over all exact-three-mask coefficients for a general positive target, bounded by C_βκ³V, is not stated or proved in these four peer files. It remains a potentially distinct finite spectral upper estimate; its finite-window α→0 remainder depends on total observation dose and does not establish the macroscopic all-mask α³ bound. No priority claim beyond this bounded comparison is made, and the frozen TCF file was not rewritten.

CG's reusable new input is stronger than a purely formal cumulant equivalence: it controls an actual signed global linear-regression correction, keeps the positive self-source signal with a uniformly controlled three-forced-site event, and bounds its actual residual variance above and below. RT gives a same-experiment relative calibration with a quantified rare-mask error. Neither supplies an independent positive lower bound on B_N. If B_N tends to zero, both calibrated gains can tend to zero at exactly their prescribed rates.

Accordingly the original non-Gaussian amplitude A>0 (or a positive macroscopic Binder amplitude), pure-power full scaling law/uniqueness F, and special conformal covariance remain open after adopting precisely these inputs. There is no full posterior convergence, no all-degree tail estimate, no transfer of these bulk predictors to a fixed plane trace, and no comparison to a complete nonlinear Gaussian posterior. A future full-mask **complete cubic upper** would require a separate argument; it would still not establish a strictly positive original amplitude. The current intake does not infer such an upper from a small posterior deletion loss or from the two-sided bound for a single cubic direction.

**Final scope verdict:** all stated CG and RT conclusions above are accepted within their explicit hypotheses and orders of limits. Their fixed-source byte records and the exact bounds, rather than unit status labels, determine this conclusion. No peer or repository file was changed.
