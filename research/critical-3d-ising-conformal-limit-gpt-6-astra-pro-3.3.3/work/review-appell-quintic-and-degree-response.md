# Coordinating proof review: Appell bounds, the complete fifth layer, and the remaining degree tail

Publication note, Ising 3.3.3 batch 41 (2026-10-08 UTC): the complete coordinating review below is adopted unchanged, with its [source audit](../input/quintic-chain-source-audit.md) and [exact manifest](../input/quintic-chain-source-manifest.json).

2026-10-08 UTC. Ising 3.3.3. The coordinating reader did not author AP, QF, FI or DI. I read the complete AP, QF and DI manuscripts and their separate reviews, together with the complete FI comparison, reconstructed the finite proofs below, and checked the original observation law and limiting order. **AP1–19, QF1–32, FI1–5 and DI1–14 pass in their stated scope.** RDI11's additional weighted response consequence also passes. This is a mathematical review, not an inference from another review's verdict. No peer file was modified.

## 1. Exact objects, reading scope, and independent public overlap

The following SHA-256 values bind the complete frozen texts actually read. Their byte counts, Git blobs, source copies and adoption changes are also bound by the publication manifest.

| Object | Bytes / lines | SHA-256 |
|---|---:|---|
| AP author | 16619 / 234 | cca8ca5cf62fe7dcd3b137b1dc1219fc8bd193819e0c746779ae4ffb8f4db3fe |
| AP non-author review | 17307 / 189 | a66aed6f0076c5063901f01f740bcf65012342e92b36de05cc42254dcef29bc2 |
| QF author | 27694 / 406 | fc9d1c7d1ae02fdb08d9c485a1c20571e5de4674a9a8f1717e6daae9069bc095 |
| QF non-author review | 17384 / 149 | f804d69ae77e313d507ed20737b7ecbedc7858fff9fc5327cdf7f6084422b5ac |
| FI fixed-peer comparison and interface | 10319 / 95 | 7d48a1dbebf13590a00eba1bdfc8be745b01d317818f0e4bbf441a83213bf0d4 |
| DI intake and finite combinations | 21600 / 266 | 41e55f6eed8db3c0b93171274a56851f39f1bf9447ee5f935903d2734d3017c2 |
| DI non-author review, including RDI11 | 21349 / 224 | 09a61b629fa91ba66b9c1f9a0cd79f2672b898e7624c15a8bbb8d5c95ce69baa |

The QF reviewer authored AP, and states that participation explicitly. AP has its own separate complete non-author review; I independently reconstructed its proof here. The DI reviewer authored the earlier DU/RY reductions, with that participation disclosed. Neither review is represented as a new nonparticipating review of its reviewer's earlier work.

I additionally read the complete peer Ising 3.3.1 FS author (347 lines; blob b62514f71c2db74982970636fdd9c6e978971597) and review (197 lines; blob 2257b308c2ff9cabb9fe48d973a8b1cc04da0a56) at fixed commit 79d34fb48d5cc310980f6a5494705d1ed741af4a. The complete AB author (196 lines; blob 3681345e054af065266abe0aa3c6cc05b4581eed), review (170 lines; blob aa4749f204ac7424657362e4e00c31bfdca31db7) and frontier (281 lines; blob e608f185292c9dacc5cc3415b5895f77818db9cf) were read at DI's b9d27e43/0d8319c9 identical-byte pins. The frontier's other plane and ordinary-fold sections were read for context, not newly adopted as mathematical inputs. FS's adjacent author manifest was not newly fetched in this review.

FS was publicly available before this unit's adoption of QF. The frozen QF derivation and its review preceded this thread's acquisition of FS. The signed-source cut, constant 288, fifteen equality patterns and five-term direct budget have **contemporaneous independent proofs with FS's earlier observed publication**. They are not claimed as exclusively new to QF. Relative to that public FS checkpoint, the material additional conclusion is the same-mask Appell control of its complete cubic correction and the resulting complete degree-five bound. This comparison concerns observed exact objects, not unseen branches or drafts.

Own DS, FC, FB and the DU/RA/RY/HF chain retain their already recorded complete reviews. I freshly read NK lines 1–285 and 470–527, using only its complete finite sections 1–3, and contact-removal lines 1–90, using only its finite section 1. The contact source is peer 3.3.4 at f245ef496b4de1c8fba44871c6b1f1f2afa9163c, blob e3a32559d05ae9c9627b264246d94293fdd4fef3. The later planar power assumption in NK is not imported. I reopened the primary [Aizenman–Duminil-Copin finite switching formulas, arXiv:1912.07973v4 §§3.1–3.2](https://arxiv.org/html/1912.07973v4#S3), including (3.6)–(3.7), current normalization and (3.11). The normalized DSS and infrared/susceptibility inputs retain the preceding exact primary-audit scope; no new higher-order theorem from them is assumed.

## 2. AP: the finite upper bound uses the same law at every derivative

For a full-support finite cube law, the rate-one heat-bath energy is
\[
\mathcal E_\nu(f)=\sum_vE_\nu[(1-m_v^2)(\partial_vf)^2],
\qquad \partial_vf=\tfrac12(f|_{\sigma_v=1}-f|_{\sigma_v=-1}).
\]
A gap g gives Var(f)≤g⁻¹Σᵥ‖∂ᵥf‖². In the actual observed marginal, the original covariance-row majorant has row and column sums at most q<1. The normalized DSS influence bound persists under every further pin inside that original set. Coupled rate-one updates contract expected Hamming distance by e^{−(1−q)t}; a nonconstant finite eigenfunction has a nonzero Hamming Lipschitz seminorm, so its eigenvalue is at least g₀=1−q. This proves the required gap without assuming that heat bath preserves raw degree. The argument works for every q<1, including the original full-good q₀>1/2; it requires no pruning to a different class.

The formal Appell definition is
\[
A_S=[z_S]\frac{\prod_v(1+z_v\sigma_v)}{E_\nu\prod_v(1+z_v\sigma_v)}.
\tag{CQ1}
\]
The denominator has constant term one and is fixed with respect to the spin argument. For nonempty S, EA_S=0. Its leading raw monomial is σ_S. Taking a half difference at v inserts z_v in the numerator; its squarefree coefficient forces every remaining z_v exponent to zero. Hence ∂ᵥA_S=A_{S\setminus v} when v∈S, and zero otherwise, **in the same ν**. There is no derivative of a conditional law or analytic zero-free premise.

For p=Σ_{|S|=d}b_SA_S, Poincaré and that identity give u_d≤d g⁻¹u_{d−1}, with u₀=1. Thus the synthesis operator obeys
\[
\left\|\sum_{|S|=d}b_SA_S\right\|_\nu^2
\le u_d\sum_Sb_S^2,\qquad u_d=d!g^{-d}.
\tag{CQ2}
\]
The Appell polynomial is an admissible representative of the prescribed leading coefficients, so the complete top Gram after minimizing every lower degree satisfies S_d≤u_dI. It need not equal the Gram of A_d. The three-leaf star calculation EA_{123}σ₁=−2t⁴ checks explicitly that Appell degrees are not generally orthogonal.

DS supplies the distinct lower bound S_d≥c^dI with c=2^{−7}e^{−12β_c} in the actual cubic model, including arbitrary original pins. Let Q_d synthesize the true residualized top monomials and let I_v be the supports containing v. Projection onto D_{v,d}=ran(Q_d|_{I_v}) has squared norm
\[
 (S_dx)_{I_v}^{\mathsf T}(S_d)_{I_vI_v}^{-1}(S_dx)_{I_v}
 \le c^{-d}\|(S_dx)_{I_v}\|^2.
\]
Every top support occurs in exactly d such sets. Summing, then using S_d²≤u_dS_d, proves the frame constant min{n,d u_dc^{-d}}. This is the full vector bound; no diagonal-only estimate or independence of raw monomials was substituted.

The improved first Appell constant 1+q follows from the absolute centered-covariance majorant after pins. It yields \(\widetilde u_d=d!g_0^{-(d-1)}(1+q)\). Entrywise covariance domination is used through absolute quadratic forms and the symmetric row norm, not as a Loewner comparison. The ensuing mixed raising bound uses the creation Gram at level r+1, the reordered lowering sum at r and the diagonal norm bound one, giving L_r≤a_{r+1}+a_r+1. The diagonal estimate follows from positive A,B with A+B≤I, so ‖A−B‖≤1. These actual fixed-layer bounds are dimension independent but factorial in r; their reciprocal series is convergent. They do not satisfy the divergent criterion required by DU/RY for a full raw-degree Jackson theorem.

## 3. The exact six-label bound and source contraction

For distinct formal labels, a sourced current's component at label 1 contains another source. Switching gives
\[
S_A P^{A,\varnothing}(1\leftrightarrow j)=G_{1j}S_{A\setminus\{1,j\}}.
\]
Each probability is at most one and their sum is at least one. This proves the finite labelled recursion used by NK. Different leaves attached to repeated physical marks have an unchanged original marginal after summing the leaves; sending their couplings to infinity proves the same statement with every formal label retained. Zero-coupling cases follow by continuity. No continuum power input is involved.

Fix a forbidden pair 12. NK's decomposition κ₆=D−A₁−A₂−C+2W^{¬12}, with 0≤D≤A₁ and 0≤A₁,A₂,C≤W^{¬12}, gives −W^{¬12}≤κ₆≤2W^{¬12}. Each auxiliary matching count is exactly once. The argument supplies no sign of κ₆ and uses none.

For arbitrary nonnegative weights on the fifteen six-label matchings, put t=min_e max_{M:e∉M}b_M. A pairwise edge-intersecting family of these matchings has a common edge: two distinct members share one edge, and a third avoiding it cannot meet both residual two-edge matchings. The family with b_M≥t has no common edge, so contains two disjoint matchings. The minimum sum is at most 12t, yielding the factor 144. The union of such a pair is a six-cycle.

For a signed original linear source Z=Σz_xσ_x, first apply the bound for **each fixed forbidden pair**, then sum |z_x|. Its root-edge weight becomes H_i=Σ_x|z_x|G_{xi}. Only after that summation take the minimum over forbidden pairs. This is legitimate for arbitrary matching weights; it does not exchange a minimum with a source sum in the wrong direction. There are 60 unoriented cycles through the virtual root, or half the 120 oriented paths through five distinct feature sites. Therefore
\[
\sum_{|S|=5}|\kappa_6(Z,S)|^2
\le288\sum_{\text{ordered distinct }i_0,\ldots,i_4}
 H_{i_0}C_{i_0i_1}C_{i_1i_2}C_{i_2i_3}C_{i_3i_4}H_{i_4}
\le288H_B^{\mathsf T}C_B^4H_B.
\tag{CQ3}
\]
The constants are 2²·144/2=288. C_B=G_B−I has zero diagonal and nonnegative off-diagonal entries; C_B need not be PSD. The last step enlarges a nonnegative sum only after feature distinctness is accounted for.

On the original good event, write b=G_B⁻¹F_B, Y₁=X−b·σ_B and R_B=(I−C_B)⁻¹. From b=F−Cb follows |b|≤RF and H≤F+G|b|≤2RF. Positivity first bounds the path form by four times the RF form; symmetry, commutation and ‖R‖≤(1−q₀)⁻¹ then give
\[
\sum_{|S|=5}|\kappa_6(Y_1,S)|^2
\le\frac{1152}{(1-q_0)^2}\|C_B^2F_B\|^2.
\tag{CQ4}
\]
The random optimizer remains inside this maskwise proof. No positive inverse G_B⁻¹ or factorization of mask-dependent coefficients is asserted.

## 4. All fifteen mask equalities retain one probability per visited site

For deterministic F let S_F=Σπ_iF_i², κ=‖√ΠG√Π‖ and β_j=sup_iΣ_{k≠i}π_kG_{ik}^j. Expand the four-edge walk underlying E‖C_B²F_B‖². Adjacent equality has zero weight. The remaining canonical equality words are exactly:

| Words | Number | Bound for each word |
|---|---:|---|
| abcde | 1 | κ⁴S_F |
| abacd, abcad, abcbd, abcda, abcdb, abcdc | 6 | κ²β₂S_F |
| abaca, abacb, abcab, abcac, abcba | 5 | β₂²S_F |
| ababc, abcbc | 2 | κβ₃S_F |
| ababa | 1 | β₄S_F |

I independently checked each contraction. A two-step return costs β₂. A rooted triangle costs κβ₂ and its remaining edge κ. A rooted four-cycle is vᵀK²v≤κ²β₂. Two squared-edge excursions cost β₂². For a squared-edge triangle, Σπ_kC_{ik}C_{jk}≤β₂ by Cauchy–Schwarz, leaving the weighted squared-edge matrix with norm at most β₂. The two triple-edge words are products of the ordinary and cubed-edge matrices, with norms κ and β₃. The alternating two-site word costs the fourth edge-power row β₄. The Schur weight is √π on its positive support. Each **distinct visited site carries π only once**, including the triple-edge middle site.

Consequently
\[
E\|C_B^2F_B\|^2\le S_F\Psi,\qquad
\Psi=\kappa^4+6\kappa^2\beta_2+5\beta_2^2+2\kappa\beta_3+\beta_4.
\tag{CQ5}
\]
The exact checker and saved output were read completely: its 32 masks and independent fifteen-word sum give the same rational 357456401/14778086400000. I also read the FS crossing/star checker and its output completely. The symbolic proof establishes the estimates; these finite enumeration files are provenance/calibration, were not rerun in this root review, and are not evidence of a critical scaling theorem.

## 5. The complete cubic correction is controlled in the same mask

The one-auxiliary-variable formal identity gives E[ZA_S]=κ(Z,σ_S) for a single integrable target Z. It does not require Z to be observed or spin-linear. In the zero-field law, A₅ equals FS's W₅: raw product, minus ten pair contractions, plus fifteen disjoint two-pair contractions, minus five fourth-cumulant contractions. The inverse ordinary multiaffine series and exponential convention have the same squarefree coefficient.

Let u₃=(P_{≤3,B}−P_{≤1,B})X. Its squared norm is the full cubic gain Δ₃. Spin flip makes P_{≤4}X=P_{≤3}X, and the difference σ_S−A_S has degree below five. Thus the true response after every lower degree is
\[
r_{5,S}=\kappa_6(Y_1,S)-\langle u_3,A_S\rangle.
\tag{CQ6}
\]
By CQ2 and its adjoint, Σ_S|⟨u₃,A_S⟩|²≤120g₀⁻⁵Δ₃. This bound is uniform in the number of observed sites. It bounds the full correction without expanding eighth cumulants or controlling individual regression coefficients.

In FS's notation, ψ is the full linear-residualized cubic family, S₃=Eψψᵀ and H₃₅=Eψφᵀ. The map J₃z=zᵀS₃⁻¹ᐟ²ψ is an isometry onto the cubic addition; ψ is orthogonal to the fifth features' linear subtraction. Hence J₃*𝒜₅=S₃⁻¹ᐟ²H₃₅. This proves the missing FS20 factor directly:
\[
\|S_3^{-1/2}H_{35}\|_{\rm op}^2\le120g_0^{-5},\qquad
\|H_{35}^{\mathsf T}S_3^{-1}r_3\|^2\le120g_0^{-5}\Delta_3.
\tag{CQ7}
\]
Every object belongs to the same full good mask and original spin marginal. No product of two separately averaged random factors appears. Empty feature spaces contribute zero. DS's true fifth Schur lower bound gives
\[
\Delta_5\le2c^{-5}\left\{\sum_S|\kappa_6(Y_1,S)|^2+120g_0^{-5}\Delta_3\right\}.
\tag{CQ8}
\]
FS's crossing-partition counts 1,15,30,60 for types 8;6+2;4+4;4+2+2 are correct even at physical coincidences, since all eight formal labels remain. Its five-leaf star has h₃₅=−2t⁴(1−t²)(4t⁴+9t²+3)/(1+4t²)<0 and r₃<0, hence a nonzero positive correction. This is consistent with CQ7 and rules out simply dropping the correction. It is a finite induced star, not the infinite homogeneous critical model.

## 6. The actual complete fixed-degree theorem and scale interval

For any deterministic nonnegative summable original spin-linear source X, the observation mask remains
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
\lambda_N=\sum_xw_N(x)G(x),\quad
\pi_x=\frac{\alpha w_N(x)/\lambda_N}{1+\alpha w_N(x)/\lambda_N}.
\]
The positive covariance rank-one inequality FFᵀ≤V_XG and the Gaussian weighted kernel bound give S_F≤αV_X and κ≤α. The three uniform rows are β₂≤CαN/λ, β₃≤Cαlog(2+N)/λ and β₄≤Cα/λ. Centered annuli with weighted mass ≤min{Cr³,CN³} and the actual infrared bound justify these estimates for every row center. CQ4–5 yield the direct five-term budget
\[
CV_X\{\alpha^5+\alpha^4N/\lambda+
\alpha^3N^2/\lambda^2+
\alpha^3\log(2+N)/\lambda+\alpha^2/\lambda\}.
\tag{CQ9}
\]
The direct term alone is O(α⁵V_X) on the stated sufficient interval α≥Cmax{N/λ,λ⁻¹ᐟ³}. The original complete correction has only the cubic-size estimate CQ7, so that direct conclusion is not a complete α⁵ theorem.

FC gives the good cubic gain at most A_q‖C_BF_B‖², with A_q=8/[3c³(1−q₀)²], and its exact annealed second moment is at most (κ²+β₂)S_F. Pay the full bad-mask cost once for Δ₃+Δ₅≤V_X; FB supplies P(bad)≤Cα³ε_N. CQ8 then proves the finite full-mask upper bound
\[
V_XP(\mathsf G^c)+(1+240c^{-5}g_0^{-5})A_q(\kappa^2+\beta_2)S_F
+\frac{2304c^{-5}}{(1-q_0)^2}S_F\Psi.
\tag{CQ10}
\]
With λ≥cN^{4/3}, every term gives, on a common all-real scale tail and for every 0<α≤α₀,
\[
\boxed{0\le E_B(\|P_{\le5,B}X\|^2-\|P_{\le1,B}X\|^2)
\le CV_X\left[\alpha^3(1+\varepsilon_N)+\alpha^2N/\lambda_N\right].}
\tag{CQ11}
\]
Here ε_N→0 is the original factorial bad-row remainder. On N/λ_N≤α≤α₀, CQ11 is O(α³V_X), including α=N⁻¹ᐟ⁴ at large N. No source equality with w_N, pure power law, SQ restriction, Gaussian spin law, different observation channel or pruning is needed. The α²N/λ term remains for arbitrarily small strengths.

## 7. DI and RDI11 retain the genuine all-degree gap

At fixed N,α, Σπ<∞ and the original complete mask is finite almost surely. The full observed posterior g_B has an exact orthogonal raw-layer decomposition. Each mask's entire tail is at most V_X, so splitting good and bad first gives
\[
\operatorname{Tail}_d\le C\alpha^3\varepsilon_NV_X+
\sum_{k>d}c^{-k}\mathcal R_k,\quad
\mathcal R_k=E[1_{\mathsf G(B)}\sum_{|S|=k}r_{S,B}^2].
\tag{CQ12}
\]
The forced identity uses B^{(S)}=S∪B_{Sᶜ}, with every other original bit unchanged: ℛ_k=Σ_{|S|=k}π_SE[1_{𝔊(B^{(S)})}|r_{S,B^{(S)}}|²]. Its good event and the complete lower-degree projection remain inside that expectation. The unforced FB probability cannot be charged to each forced event. The finite-scale bound V_X(e^{m/c}−1), m=Σπ, is integrable but grows with N; m≥cαN on the stated tail.

AP additionally bounds the **true** response by ‖r_k‖²≤u_k‖P_kX‖², because r_k=Q_k*P_kX and Q_k*Q_k≤u_kI. Summing orthogonal layers and averaging gives RDI11:
\[
\sum_{k\ge1}\frac{\mathcal R_k}{u_k}
\le E[1_{\mathsf G}\|g_B\|^2]
\le\min(1,\alpha)V_X.
\tag{CQ13}
\]
For the last bound, reveal a deterministic mask in an order. The normalized DSS posterior jump at v has half-difference at most F_v, so its martingale increment has conditional variance at most F_v². Summing and averaging gives Σπ_vF_v²≤αV_X; projection contraction separately gives V_X. This is an actual dimension-independent weighted budget. Its inverse-factorial weights are in the opposite direction from the growing weights c⁻ᵏ in CQ12. It does not close that tail.

DI's additional full-form assumption 𝔈_ν(f)≥ΣΛ_i‖P_if‖², with common Λ_i→∞ for this same q₀ class and every permitted pin, does imply Tail_d≤V_X[Cα³ε_N+α/Λ_{d+1}]. The posterior energy is at most Σ_{v∈B}F_v². A retained-only q≤1/2 result would require its separate extension or transfer; AP already covers q₀, but with insufficient degree growth. An O(α³) consequence from the hypothetical form requires Λ_{d+1} of order α⁻², not merely a fixed d as α tends to zero. CP17's finite macroscopic tests remain a further issue.

The peer product-dimer calibration is exact. Each block has orthogonal raw layers 1;span{x,y};span{xy−t}, with heat-bath eigenvalues 0;1−t,1+t;2. Triangular raw/block conversion identifies the total-degree tensor filtration, so H≥(1−t)N_raw while the top ordinary coefficient Schur is (1−t²)^m. After pins the blocks are zero-field dimers and biased independent singletons. K_xy is t,−t,t on the dimer's three layers and zero across different blocks, giving the same all-pins L_r=t. This is a genuine Jackson theorem in that finite family, not a critical-model counterexample or a justification for unconditional tensor structure after marginalizing critical spins.

## 8. Limit order, adoption decision, and outstanding target

Keep source and observation supports finite, fix N and α, then exhaust finite free boxes. The good rule and probabilities use the original infinite-state covariance, which bounds every finite free covariance; hence the same rule suffices at every box. Finitely many moments and positive finite Grams pass all complete projections. Remove the target cutoff by its deterministic ℓ¹ tail and projection contraction. Finally use one coupled full mask: its almost surely finite realization eventually equals its increasing-window restriction. Projection energies are bounded by V_X; the stated nonnegative walk majorants and fixed-scale mask exponential moments justify the appropriate response passages. There is no uncontrolled passage of optimizer coefficients or exchange of the scale limit with an infinite degree sum.

AP/QF/FI/DI and the complete reviews may be adopted with tracked status, navigation and provenance changes. The mathematical formulas and arguments of the frozen texts need no repair. Older assertions that degrees beyond three had not yet been controlled describe their frozen checkpoints; the publication must point to CQ11 as the current degree-five improvement while retaining the genuine all-degree gap.

This batch proves a complete actual fixed-degree advance and closes FS's specified same-mask cubic-correction interface. It does not prove a full posterior tail, CP17, a positive actual fourth amplitude, a fixed-power full-grid field limit or complete special conformal covariance. The original non-Gaussian conformal-limit problem remains open. Subsequent Binder-sensitive or collision-conditioned candidates are not premises of this review and require their own complete proof and independent review.
