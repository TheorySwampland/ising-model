# Independent review of the full small-strength relative calibration

Research batch 24. Unit Ising 3.3.2. This is a non-author review of [complete-mask-relative-calibration](complete-mask-relative-calibration.md), including its complete CM1–CM28 proof and all limiting and scope statements. The reviewer authored the earlier CG input, which received its separate complete non-author review; authorship of that input is not a substitute for the reconstruction below. All new variance formulas in CM were independently derived.

The reviewed final object has 16,153 bytes, SHA-256 c44c03083b21087cbb738d42844ded00d8d49df949ffed6a9e741e17c6e4184f, Git blob 5d294317a0bbc247aebcc3e14108e584c2c64622. Relative to the initial 15,903-byte object, SHA-256 09db37f63341f259dcbb9669146a1253af9af2d958b9c15096215e03bc5de5a9, only the Section 6 limiting-order wording was refined. CM1–CM28 are unchanged. The final paragraph was reread and the byte identity independently verified before this review was bound.

No mathematical formula required correction. One limiting-order sentence was made precise during this review: the positive countable series are evaluated in the already constructed full-mask law. Growing windows that recompute their good event or absent-site product do not form a monotone family. Their passage uses the separately proved eventual equality and moment domination; Tonelli applies to fixed-law nonnegative series.

## 1. The experiment and original normalization

CM retains exactly the experiment of CG: the original infinite-volume free critical nearest-neighbor Ising state; its full Gaussian source normalized by the actual original V; independent rational-mask probabilities π_i=t_i/(1+t_i), t_i=αw_i/λ; the original covariance-based good event; and complete projection against all spins in each realized mask. No source, observation set, source variance, or baseline is changed in this refinement.

The distinct ordered cubic U⁰ differs from the raw record cube only by a mask-linear polynomial, since σ_i²=1. Its exact projected residual and its target correlation b therefore agree with CG. The gain b²/S remains the gain of one scalar cubic addition above the entire original mask-linear optimum. The complete cubic and full posterior classes can have larger gains.

The inherited conditions c≤r≤1, W≈N³, γ≤CN^{-1}, full weighted bubble, finite covariance coercivity and all-real Palm estimate are precisely the conditions used in the variance calculation. The Binder lower rate is needed only to convert CG's additive fourth-signal errors into the relative CM6 and CM26 estimates. It is not a hidden premise of CM25.

## 2. Independent mask expansion and its constants

For ζ_i=ξ_i/π_i−1,
\[
a_i^2E\zeta_i^2
=a_i^2(1-\pi_i)/\pi_i
=\frac{\lambda w_i}{\alpha V},
\qquad
\sum_i a_i^2E\zeta_i^2
=\frac{\lambda W}{\alpha V}
=\frac1{\alpha r}.
\]
This verifies CM7 exactly; there is no extra factor 1+t_i in this noise variance. The symbol β in this section is an auxiliary variance parameter, not the Ising inverse temperature.

Conditioning on the spins makes different sets of centered mask variables orthogonal. The coefficient of one noise index is 3a_iσ_i times an ordered pair sum excluding i; the coefficient of two indices is 6a_ia_jσ_iσ_j times a remaining source sum; the coefficient of three is 6a_ia_ja_kσ_iσ_jσ_k. These are exactly the combinatorial coefficients of CM8.

The squared coefficient bounds use nonnegative even spin moments and nonnegative source coefficients after expanding the squares. They are not pointwise comparisons of random polynomials. The four contributions are bounded by
\[
15,\quad 9\cdot3\sum_i\theta_i=27\beta,\quad
36\sum_{i<j}\theta_i\theta_j\le18\beta^2,\quad
36\sum_{i<j<k}\theta_i\theta_j\theta_k\le6\beta^3.
\]
The constants 15,3,1 are the actual positive-source Ising pairing upper bounds at original variance one. This proves the unconditional raw distinct-cubic second moment bound.

Projection contracts separately inside each mask, after which the good indicator can be discarded for the upper bound. Division by 6β³ yields
\[
S/(6\beta^3)
\le1+3/\beta+(9/2)\beta^{-2}+(5/2)\beta^{-3}
\le1+C\alpha
\]
uniformly for small α, because β^{-1}=αr≤α. Thus the variance upper bound has no requirement α≥γ and no rare-count lower-moment error.

## 3. Positive matching triples and projection subtraction

In the square of U⁰, every pair of cubic monomials has an even nonnegative spin expectation. Keeping only the identical unordered triples gives the lower bound with coefficient 36 in CM11. Independent selection cancels one selected probability against the two inverse probabilities at each of the three sites, leaving a_i²/π_i and the conditional probability of the original full-mask good event.

The CG Palm estimate applies on triples with pairwise distance greater than 4R. Their total Gaussian weight is W³/6 up to relative O(R³/W). Hence
\[
E[1_{\mathsf G}(U^0)^2]
\ge6\beta^3(1-p_N)(1-CR^3/W).
\]
The coefficient is six after dividing the ordered Gaussian triple sum by its six permutations. This is an unprojected variance lower bound; the note correctly subtracts the full projection cost rather than claiming that positivity alone survives projection.

The fourth-moment pairing bound gives
\[
0\le h_z=E_\sigma[\sigma_zU^0_B]
\le3F_c(z)T_B
\]
for all z, including z equal to a cubic index. On a good mask, F_c(z)≤(1+q_0)sup c_i≤C√γ/α for every selected z. Together with G_B≥ηI this proves the maskwise projection-cost bound
\[
h^{\mathsf T}G_B^{-1}h
\le C\gamma\alpha^{-2}JT_B^2.
\]
No sign for G_B^{-1} is needed.

The T_B² moment estimate was separately expanded by the size of the union of its two ordered edges:

- Four distinct endpoints contribute at most one, by the squared full covariance contraction Σa_i a_jG_{ij}=1.
- Three distinct endpoints give at most 4Σ_i(a_i²/π_i)F_i². Using F_w≤λ gives Σ_iw_iF_i²≤λ, so this is at most Cλ²/(αV)=Cγ/α.
- Two distinct endpoints give at most 2Σ_{i≠j}(a_i²a_j²/(π_iπ_j))G_{ij}². The original weighted bubble and V≈λW bound this by CN/(α²W)=CN^{-2}α^{-2}.

Every coefficient is nonnegative. For a mask monomial with at most four distinct selected sites, inserting J multiplies its expectation by |A|+Σ_{x outside A}π_x≤m+4. Therefore E[JT²]≤(m+4)ET², without treating any retained indicator as independent.

The normalized projection cost consequently is
\[
\frac D{6\beta^3}
\le C(\alpha^2+\alpha\gamma)
       (1+\gamma/\alpha+N^{-2}\alpha^{-2})
=C\,O\!\left((\alpha+\gamma)^2+
                   N^{-2}(1+\gamma/\alpha)\right).
\]
The equality here indicates the displayed upper expression up to fixed constants; its expansion has the terms α²,2αγ,γ²,N^{-2},γN^{-2}/α. These are exactly the terms retained in CM17.

For α≥γ/N, γ≤CN^{-1} gives D/(6β³)≤C(α²+N^{-1}). Subtracting this cost from the positive matching-triple lower bound and combining with the upper estimate proves CM19. The scale threshold is independent of α.

## 4. The very small strength range

When α≤γ/N, m≤N^{-1}. For a three-site mask I, the exact residual variance of σ_I is
\[
v_I=1-z_I^{\mathsf T}G_I^{-1}z_I,
\quad z_I=(G_{jk},G_{ik},G_{ij}).
\]
This has 0≤v_I≤1 and 1−v_I≤η^{-1}Σ_{pairs}G_{xy}².

If the good event fails on that three-site mask, a row has two off-diagonal entries summing to more than q_0. Their squared sum is then greater than q_0²/2. Thus
\[
1-1_{\mathsf G_I}v_I
\le C_\eta\sum_{\{x,y\}\subset I}G_{xy}^2
\]
covers both good and bad triples. This is the essential lower-bound refinement: it charges the bad three-site masks to the same original weighted bubble as the regression loss.

The exact size-three sector has one absent-site product, not two. Its selected coefficient is
\[
36\left(\frac{\lambda}{\alpha V}\right)^3
 \prod_{x\in I} w_x(1+t_x).
\]
The absent product is at least 1−m and the extra selected factors are at least one. The weighted loss from v_I and the good event is at most CNW², which is O(N^{-2}) relative to W³. Distinctness costs O(N^{-3}). It follows that
\[
S/(6\beta^3)\ge1-C(N^{-2}+m)\ge1-CN^{-1}.
\]
Larger masks only add nonnegative residual variance. This variance argument does not approximate b by an exactly-three-site target regression; b remains the original full-mask signal from CG.

The two strength ranges cover every 0<α≤α_0 at one common N_0. Together with the same upper bound, they give CM25 with error C(α+N^{-1/2}). There is no gap near α=γ/N and no omitted regime α≪γ.

## 5. Gain normalization, uniform quantifiers and nonrare schedule

Write
\[
s_{N,\alpha}
=\frac{S}{6r^{-3}\alpha^{-3}},
\qquad e_{N,\alpha}=b/B+1.
\]
Then the exact algebra is
\[
\frac{6r^{-3}\alpha^{-3}\mathfrak G_{N,\alpha}}{B^2}
 =\frac{(-1+e_{N,\alpha})^2}{s_{N,\alpha}}.
\]
Choose one α_0 sufficiently small and one N_0 sufficiently large so |s−1|≤1/2 throughout their common range. CM6 and CM25 give CM26 directly. The Binder lower rate enters only through e.

For fixed small α the stated estimate retains an O(α) error; it does not assert a vanishing error as N alone grows. Every choice α_N→0 has vanishing relative error because the bounds and scale threshold hold simultaneously in α. This includes both the rare RT schedule and the many-observation schedule α_N=N^{-1/4}.

At the latter schedule, the signal term controls the final rate O(N^{-1/4}log(2+N)), which is integrable against dN/N. The retained count and jump estimates follow from m≈α/γ:
\[
cN^{3/4}\le m_N\le CN^{17/12},
\qquad
\sup_i c_i\le C\sqrt\gamma/\alpha_N
 \le CN^{-1/4}.
\]
They establish neither a Gaussian record limit nor convergence of a complete mask-dependent projection. The manuscript states this restriction accurately.

## 6. Full support, fixed-law series and read-scope correction

At fixed N,α the full mask is finite almost surely and has exponential count moments. The per-selected-site coefficient c_i is bounded over the lattice at that fixed scale. The original Gaussian source is absolutely summable. These properties give all the required sixth-count and spin-source domination.

For coupled growing observation windows, the realized finite mask eventually stabilizes exactly, as do its good event, finite Gram matrix and projected residual. This proves the window passage with the displayed moment domination. It does not prove monotonicity of the recomputed good event weighted sums or of their changing absent-site products.

The final manuscript makes the distinction explicit. Once the full law has been constructed, the sums in CM11 and CM22 contain fixed full-mask conditional probabilities or fixed absent-site probabilities. Their nonnegative countable series are justified by Tonelli. This also applies to the deterministic positive sums in CM16 and CM23. Those are distinct statements from a window-by-window monotone limit.

The finite free-box realization keeps the original V,λ,π fixed, passes a fixed observation window and optional ℓ¹ source cutoff first, and increases the observation window afterwards. The good rule uses the infinite covariance from the start, avoiding a threshold-continuity claim for row sums under exhaustion.

The logarithmic integral is well defined. The good rule on a fixed finite mask depends only on the original covariance and η, hence does not itself vary with N or α. Finite-window mask probabilities and Gaussian-source coefficients are measurable, indeed continuous in those deterministic parameters where required. On compact N intervals and away from α=0, Gaussian source tails and count-moment bounds are uniform. Their limit provides measurability for b,S and the score along α_N=N^{-1/4}.

## 7. Outcome and limits

CM1–CM28 prove the stated full-interval leading variance and relative gain calibration. The proof newly determines the leading variance of the existing CG trial; it does not relabel the inherited signal, mask law, Binder lower rate, susceptibility estimate or finite projection algebra as new results. The exact three-site normalization is correctly credited to RT.

This review found no mathematical defect. The limiting-order wording described above was the only requested precision change.

The result is a two-sided relative estimate for one particular original-mask cubic correction over the complete original linear baseline. Its upper bound does not transfer to the complete cubic optimum or full posterior. It remains compatible with B_N→0 and therefore supplies no independent positive macroscopic fourth amplitude, heat response, full-law uniqueness, pure-power normalization or special conformal covariance.
