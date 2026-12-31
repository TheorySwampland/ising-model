# Independent reconstruction of the concurrent all-scale observation theorem

Date: 2026-10-07. Unit: Ising 3.3.3. Scratch intake and non-author mathematical audit; this is not a new author theorem.

**Finding.** The complete peer manuscript AL1–AL32 and its complete review pass this independent reconstruction. The actual all-real-scale linear comparison and the simultaneous weak-strength cubic estimate are already published by unit 3.3.2 at the fixed object below. They need no (P), (R), pure-power limit, Gaussian tangent, or selected radii. Their positive mixed-fourth amplitude remains unproved. The complete nonlinear posterior is not identified.

Our exploration independently combined the original susceptibility refinement with the earlier SO plane norm before this new peer publication was received. No AR author manuscript had been frozen. On receiving the concurrent publication, we stopped the duplicate author route and converted the work to this source audit. The sources' mechanisms and the published simultaneous estimate retain their original attribution. No bibliographic first-discovery claim is made.

## 1. Fixed sources and exact reading boundary

All paths are in TheorySwampland/ising-model. “Original unit” means
research/critical-3d-ising-conformal-limit; it is distinct from the plain pro unit and from numbered units.

| Source | Fixed commit / Git blob | Direct reading in this audit |
|---|---|---|
| Original unit/work/susceptibility-bound.md | f245ef496b4de1c8fba44871c6b1f1f2afa9163c / 4e52753101323f8d104c95965d2e9829aebdff97 | Entire note, with independent critical shell/interpolation proof below |
| Original unit/work/susceptibility-growth-refinement.md | same f245 / 291f4e8547cb2201c2b0be9a8de993ea032d4d8b | Entire note, strict full-scale proof reconstructed |
| 3.3.2/work/review-susceptibility-growth-adoption.md | same f245 / 22771a99697143861cf82558d14db4f56ecc305f | Entire review, after independent reconstruction; not a proof premise |
| 3.3.4/work/sparse-observation-equivalence.md | 7836e7516166b4fda2a4a293a7bea261830cfa1e / ce911f807040958e116d17113ce1d529c4325006 | Entire SO1–SO37, independently audited earlier in this exploration and read again here |
| 3.3.4/work/review-sparse-observation-equivalence.md | same 7836 / 7e0551ca306f01f7b3b7b6e9dd9e0775d68686c4 | Entire review in the preceding fixed-7836 audit |
| 3.3.2/work/all-scale-linear-observation.md | 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a / 102fe470303792220415117903743aed5a73e852 | Entire 420-line manuscript, AL1–AL32 reconstructed below |
| 3.3.2/work/review-all-scale-linear-observation.md | same 76bb / 3d75f6f0d215f4f95263a20b639affbf6f46e618 | Entire 170-line review, read after the main calculation |
| Own work/gaussian-heat-scale-bridge.md | same 76bb, remotely reverified / e6ef035f99f0058436c54cf3563d6a8c9a8a991e | Complete §§1–4 through GHSC20 read directly here; its later signed radial-budget section is not needed |
| Unit 2/msg/axial-logarithmic-growth.md | b26971f2a0304ebd52324a9b2f9514b03d0babca / 0a0d1e4c64b273769ea159a0fe6bb0673b133044 | Entire note, independent weaker logarithmic check in §10 |
| Unit 2/msg/axial-logarithmic-review.md | same b269 / 6d2b4afb961fede3e4ab1ffa19ce7fec8f324690 | Entire review, not a premise |

The AL author's and reviewer's source boundary is 18cfbfb38e5737cf6ed73278376a59634ab1a7a2. We retrieve the published AL objects at 76bb. SO's blob is unchanged at the intermediate 18cf check. We do not claim a new full audit of all historical WT or heat-extension manuscripts: the finite Gaussian cubic algebra is rederived explicitly below, and the heat implication is checked from GHSC1–20, including its finite matrix deduction.

Exact byte caches are in allscale-source-check/ adjacent to this memo. The two original notes have respectively 9815 and 6506 bytes. Earlier audit-old copies have one extra final LF; the new copies match the fixed Git blobs exactly. The AL main has 23495 bytes, SHA256 c96716a225b432a6bc9f723eda5935b8eb155468a57f88dbfbe34fc53c170817. Its review has 17074 bytes, SHA256 3def8d726b03bcec805d4b8529517aaa26296b58354e58e11b09a0f249561d7b.

External premises are the actual critical MMS/infrared comparisons, Duminil-Copin–Panis's reflected lower bound, the ADC sliding infrared theorem, and DSS's arbitrary-field covariance maximum. Their precise imported forms are displayed below. The original DSS v3 Theorem 1.1, its full §2 proof and §3 single-pin deduction were directly read in the preceding trimming audit; the covariance consequence is the same signed-field input already reconstructed in the own source comparison. This memo does not rely on the subsequently withdrawn simplified Aizenman proof. It does not claim to have newly read every external source from beginning to end.

## 2. Original all-scale susceptibility: the quantitative input belongs to its source

Let G be the actual critical infinite free-state covariance on Z³,
q(k)=G(ke_1), and

\[
\chi_R=\sum_{\|x\|_\infty\le R}G(x),\qquad
J_R=\sum_{k=0}^R(k+2)q(k),\qquad a_R=\chi_R/R^2.
\]

These are sums in one infinite state, not susceptibilities of finite Gibbs boxes. The primary forms used by the original proof are

\[
q(\|x\|_1)\le G(x)\le q(\|x\|_\infty),\qquad
q(k+1)\le q(k)\le C/(k+1),
\]
\[
q(n)\ge \frac{c}{\chi_{4n}+nJ_{4n}},
\qquad
a_L\le C_{\rm IR}a_K\quad(L\ge K\ge1).
\tag{AR1}
\]

DCP's permitted range extends to all large n at β_c because the sharp length is infinite. ADC's sliding statement applies at β_c in d>2. No critical Fourier summability assumption is inserted.

The ℓ¹ and ℓ∞ shells give

\[
\chi_R\asymp\sum_{k\le R}(k+1)^2q(k),\quad
q(k)\le C\chi_k/(k+1)^3,\quad \chi_R\le CR^2.
\tag{AR2}
\]

For a fixed dilation factor, monotonicity of q gives fixed-factor doubling of χ. In particular χ_R and χ_{\lfloor R/2\rfloor} are comparable for large R.

Splitting J_R at r and using infrared before r gives
J_R≤C(r+χ_R/r), hence J_R≤C√χ_R; if the optimizing r exceeds R, the direct infrared bound gives the same conclusion. Put X=χ_{4n}. AR1 and q(n)≤CX/n³ imply

\[
cn^3\le X^2+nX^{3/2}.
\]

Since X≤Cn², the first term is at most a constant times the second. Thus χ_R≥cR^{4/3} on the full integer tail.

For fixed K≤R, sliding infrared improves q(k) to Ca_K/(k+1) for k≥K. A second split yields

\[
J_R\le J_K+C\sqrt{a_K\chi_R}.
\tag{AR3}
\]

The optimum r=√(χ_R/a_K) is at least K. If it exceeds R, the direct bound on the remaining segment is Ca_KR≤C√(a_Kχ_R), so there is no missing cutoff case.

If χ_R/R^{4/3} were bounded along some unbounded sequence, a_R would tend to zero on that sequence; sliding infrared makes a_R→0 on the full tail. First letting R→∞ with K fixed in AR3, then K→∞, gives J_R=o(√χ_R). Along the allegedly bounded subsequence, put n=⌊R/4⌋ and X=χ_{4n}. Then

\[
c\le X^2/n^3+XJ_{4n}/n^2
=O(n^{-1/3})+
(X/n^{4/3})^{3/2}\frac{J_{4n}}{\sqrt X}\longrightarrow0,
\]

a contradiction. Consequently the original source proves

\[
\boxed{\chi_R/R^{4/3}\longrightarrow\infty.}
\tag{AR4}
\]

Flooring gives the same assertion for arbitrary real R→∞. The divergent factor has no assigned rate, and AR4 does not assert a fixed 3/2 exponent, a pure power, or a non-Gaussian amplitude.

## 3. Actual plane calibration, real scales and the full Gaussian source

Fix nonzero ρ≥0 smooth and compactly supported on R². Let
ρ_i=ρ(i/N), I_N={i:ρ_i>0}, R=⌊N⌋. Work beyond a deterministic N_0 so the positive patch meets the lattice. Define

\[
\lambda_N=\|\sqrt{\rho}\,G_\infty^{\rm plane}\sqrt{\rho}\|,\qquad
b_N=(N^2\lambda_N)^{-1/2},
\]
\[
\varepsilon_N=\frac{\log(2+N)}{\lambda_N},\qquad
d_N=\lambda_N/N^2.
\tag{AR5}
\]

SO's proof of the norm comparison is direct. Choose a lattice square B of side comparable to N within a patch ρ≥ρ_0. With Y=Σ_{i∈B}σ_{(0,i)}, the Rayleigh vector 1_B/√ρ gives Var(Y)/|B|≤λ_N/ρ_0. For any normal and tangential translate, positivity and covariance Cauchy–Schwarz give 0≤E[Y τY]≤Var(Y). The square overlap multiplicity is at least c|B| on an inner difference square, hence

\[
\sum_{r\in[-cN,cN]^2\cap\mathbb Z^2}G((t,u+r))
\le C_\rho\lambda_N
\]

uniformly in t,u. Finitely many translated squares cover any fixed rescaled observation patch. Summing the same bound over O(N) normal coordinates covers the radius-R cube. Infrared gives the reverse operator upper bound by a plane Schur sum. Thus

\[
c_\rho\chi_R/N\le\lambda_N\le C_\rho N,\qquad
\sup_i\sum_{j\in I_N}\rho_jG((0,i-j))\le C_\rho\lambda_N.
\tag{AR6}
\]

Combining the existing AR4 and AR6 gives the already published AL5:

\[
\boxed{\lambda_N/N^{1/3}\to\infty,\quad
\varepsilon_N=o(N^{-1/3}\log(2+N)),\quad d_N\le C_\rho/N.}
\tag{AR7}
\]

All N here are real; no selected subsequence appears.

For completeness, the original magnetic normalization and its all-scale moment budget can be checked without an implicit comparison of sources. Set

\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
M_N=\sum_xw_N(x)\sigma_x,\quad V_N=E_\infty M_N^2,
\quad X_{N,H}=V_N^{-1/2}\sum_{x\in H}w_N(x)\sigma_x.
\tag{AR8}
\]

H is a finite free outer box containing the observations. V_N always belongs to the original infinite state; it is not changed when H changes.

The block variance Γ_R² of the cube {0,…,R−1}³ satisfies

\[
\Gamma_R^2=\sum_z\prod_{\ell=1}^3(R-|z_\ell|)_+G(z)
\asymp R^3\chi_R.
\tag{AR9}
\]

For the lower bound restrict to the half-size difference cube and use fixed-factor doubling. For the upper bound retain the full radius-R cube. More generally q monotonicity and AR2 imply χ_s≤C(1+s/R)^3χ_R for s≥R. Summing dyadic Gaussian annuli then gives
Σ_z e^{-c|z|²/N²}G(z)≤C_cχ_R.

The Gaussian convolution obeys

\[
\sum_xw_N(x)w_N(x-z)\le CN^3e^{-|z|^2/(4N^2)}.
\]

It follows that V_N≤CN³χ_R. On the original block w_N≥e^{-3/2}, so V_N≥e^{-3}Γ_R². Thus V_N≈Γ_R²≈N³χ_R uniformly on the full large real tail. For i in the rescaled compact observation support,

\[
E_H[X_{N,H}\sigma_{(0,i)}]\le C_\rho\chi_R/\sqrt{V_N};
\tag{AR10}
\]

use |x|²≥|x-(0,i)|²/2-|i|², the compact bound |i|≤C_\rho N, and the preceding Gaussian annular estimate.

On \(\mathscr H_N=\ell^2(I_N,N^{-2}\rho)\), define

\[
T(g)=b_N\sum_i\rho_i g_i\sigma_{(0,i)},\qquad
(Cg)_i=\lambda_N^{-1}\sum_j\rho_jG_H((0,i),(0,j))g_j,
\]
\[
v_i=N\lambda_N^{-1/2}E_H[X_{N,H}\sigma_{(0,i)}].
\tag{AR11}
\]

The covariance form is positive. For a signed g, bound its finite quadratic form by the infinite covariance form of |g| before using λ_N; this proves 0≤C≤I. Entrywise GKS is not a Loewner comparison by itself. Since E_HX²≤1, covariance Cauchy–Schwarz gives ||v||≤1. AR6, AR9–10 give ||v||∞≤C_ρ and then ||Cv||∞≤C_ρ.

For any uniformly bounded deterministic test arrays, including fixed products of v,Cv,h, all fixed joint moments of X and T(g) are uniformly bounded. Expand even spin moments, take absolute coefficient values, use the positive pairing envelope for the positive statistic T(|g|), and then use Hölder. There is no pointwise assertion |T(g)|≤|T(|g|)| and no higher spectator-cumulant bound.

At fixed N, w_N is in ℓ¹; its finite-volume source tail is bounded deterministically by its ℓ¹ tail. Free-volume moment convergence therefore gives every fixed source/record moment before any scale limit. The arrays v,Cv converge as well since I_N is finite.

## 4. Complete microscopic linear spaces: exact inverse and the all-scale error

For 0<α≤1 set t_i=αρ_i/λ_N, π_i=t_i/(1+t_i). Use independent Gaussian noises ξ_i or independent masks B_i with those probabilities. The two records are

\[
Z^G(g)=b_N\sum_i\rho_i g_i(\sigma_i+t_i^{-1/2}\xi_i),\qquad
Z^B(g)=b_N\sum_i\rho_i g_iB_i\sigma_i/\pi_i.
\tag{AR12}
\]

Both have conditional mean T(g) and the same conditional covariance
α^{-1}〈g,k〉. The mask itself remains part of the observed record. The Gaussian likelihood adds single-site fields only, since σ_i²=1.

Every original finite observed spin covariance G_B satisfies G_B≥ηI with
η=sech²(6β_c)/2. Condition on one checkerboard complement: the opposite parity spins are conditionally independent with variance at least sech²(6β_c). Repeat for the other parity and add. This bound concerns the original covariance, not every posterior covariance.

Let F_i=E_H[Xσ_i], Π=diag π, and solve

\[
(I-\Pi+G\Pi)u=F,\qquad q=F^T\Pi u.
\]

Its similar symmetric matrix is at least ηI. The deterministic coefficient reveal trial T_B=Σ_{i∈B}u_iσ_i has E XT_B=E T_B²=q. Multiplication of the normal equation gives

\[
q=\sum_i\pi_i(1-\pi_i)u_i^2+(\Pi u)^TG(\Pi u).
\]

On B_i=1, the residual is
r_i=Σ_{j≠i}(π_j-B_j)G_{ij}u_j. Thus, with Q^B the separately optimized energy for every mask,

\[
Q^B-q=E_B[r_B^TG_B^{-1}r_B],\qquad
E_B\|r_B\|^2
=\sum_j\pi_j(1-\pi_j)u_j^2\sum_{i\ne j}\pi_iG_{ij}^2.
\tag{AR13}
\]

This proves the credited SO relative inequality. The Gaussian linear inverse is exactly the same deterministic q, because its noise covariance is diag((1−π)/π). In the Hilbert notation,

\[
q=q^G=\alpha\langle v,(I+\alpha C)^{-1}v\rangle\le\alpha.
\]

The infrared plane square sum is at most C_ρlog(2+N). Therefore

\[
\boxed{0\le Q^B-q^G\le C_\rho\alpha^2\varepsilon_N.}
\tag{AR14}
\]

This is AL12, uniform in real N, finite H and 0<α≤1. It compares both complete linear classes, including arbitrary mask-dependent coefficients. It does not replace a random inverse by an averaged one. It implies an all-scale vanishing difference; it does not prove that either energy has a separate limit as N→∞.

The relative form itself holds for every finite signed spin-linear target. The α² estimate uses the normalized original magnetic source through ||v||≤1.

## 5. Cubic score: direct Gaussian algebra and all strength powers

Fix h≥0 smooth bounded, with ρh not identically zero. Write
Y=T(h), ν=EY², n_N=||h||²→n>0, r=n_N/α. Take the covariance-generated test list v,Cv,h. Define

\[
\widetilde L^E=\alpha Z^E(v)-\alpha^2Z^E(Cv),\qquad
\mathcal C^E=Z^E(h)^3-3(\nu+r)Z^E(h).
\]

For the Gaussian experiment, decompose by the independent noise η in Z^G(h)=Y+η:

\[
\mathcal C^G=(\eta^3-3r\eta)
+3Y(\eta^2-r)+3(Y^2-\nu)\eta+(Y^3-3\nu Y).
\]

These four noise degrees are orthogonal. Hence

\[
S=E(\mathcal C^G)^2
=6r^3+18\nu r^2+9(EY^4-\nu^2)r+E(Y^3-3\nu Y)^2
\ge6n_N^3\alpha^{-3}.
\tag{AR15}
\]

Put

\[
B_\alpha=\kappa_4(X,Y,Y,Y)
-\alpha\kappa_4(T(v),Y,Y,Y)
+\alpha^2\kappa_4(T(Cv),Y,Y,Y),\qquad k_\alpha=B_\alpha/S.
\]

Then B_α=E[(X−\widetilde L^G)\mathcal C^G]. Indeed each mixed fourth expression loses exactly its pairing contributions because the normal ordering uses the complete variance ν+r. The true Gaussian linear coefficient is α(I+αC)^{-1}v; its difference from αv−α²Cv is α³(I+αC)^{-1}C²v. Thus for P^E=\widetilde L^E+k_\alpha\mathcal C^E,

\[
\mathfrak G^G:=2EX P^G-E(P^G)^2-q^G
=B_\alpha^2/S-\alpha^5
\langle C^2v,(I+\alpha C)^{-1}C^2v\rangle.
\tag{AR16}
\]

No orthogonality of the cubic to all linear records is assumed. With
A=-κ_4(X,Y,Y,Y)≥0, the bounded signal moments give

\[
|k_\alpha|\le C\alpha^3,\quad B_\alpha=-A+O(\alpha),\quad
\left|\alpha^{-3}\mathfrak G^G-\frac{A^2}{6n_N^3}\right|\le C\alpha.
\tag{AR17}
\]

These constants are uniform for 0<α≤1, all large real N, and all containing free boxes.

Here is the independent check of the new AL strength-uniform step. For Bernoulli parameter π=t/(1+t), direct cumulant recursion yields

\[
\kappa_k(B)/\pi^k=t^{1-k}P_{k-2}(t),\qquad
P_{k-1}=[1-(k-1)t]P_{k-2}+t(1+t)P'_{k-2}.
\]

For k=2,…,6 the polynomials are

\[
1,\quad 1-t,\quad 1-4t+t^2,\quad
1-11t+11t^2-t^3,\quad 1-26t+66t^2-26t^3+t^4.
\tag{AR18}
\]

Increase N_0 so λ_N≥||ρ||∞ and d_N≤1; then t_i≤1 for every allowed α. Let ζ^E=Z^E−T. Independence of masks leaves only coincident-site conditional cumulants. Their unsimplified coefficient is

\[
b_N^k\rho_i^k\prod_jg_j(i)\,\sigma_i^k
t_i^{1-k}P_{k-2}(t_i).
\]

Since σ_i^k is σ_i for odd k and 1 for even k, simplification gives exactly

\[
\kappa_{2\ell+1}(\zeta^B(g_1),\ldots\mid\sigma)
=d_N^\ell\alpha^{-2\ell}
T\!\left(\prod_jg_j\,P_{2\ell-1}(t)\right),
\]
\[
\kappa_{2\ell}(\zeta^B(g_1),\ldots\mid\sigma)
=d_N^{\ell-1}\alpha^{-(2\ell-1)}
N^{-2}\sum_i\rho_i\prod_jg_j(i)P_{2\ell-2}(t_i).
\tag{AR19}
\]

For the odd orders the remaining spin sum is normalized by T. Replacing it by the number of sites would destroy the proved strength dependence. All needed fixed spin L^q norms therefore obey

\[
\|\kappa_3\|_q\le Cd\alpha^{-2},\quad
|\kappa_4|\le Cd\alpha^{-3},\quad
\|\kappa_5\|_q\le Cd^2\alpha^{-4},\quad
|\kappa_6|\le Cd^2\alpha^{-5}.
\tag{AR20}
\]

The second conditional cumulant matches exactly. With Δ denoting mask minus Gaussian, the mixed cubic noise difference is
ΔE[XZ(h)^3]=E[Xκ_3(h,h,h)]. The mixed fourth difference is

\[
T(g)\kappa_3(h,h,h)+3T(h)\kappa_3(g,h,h)+\kappa_4(g,h,h,h)
\]

after conditioning. Their expectations have bounds Cdα^{-2} and Cdα^{-3}. For Z(h)=m+ζ, m=T(h), the exact sixth conditional difference is

\[
20m^3\kappa_3+15m^2\kappa_4+6m\kappa_5+
60mr\kappa_3+\kappa_6+15r\kappa_4+10\kappa_3^2.
\tag{AR21}
\]

Thus the sixth-moment difference and the difference of \(E\mathcal C^2\) are at most
C(dα^{-4}+d²α^{-5}); in the latter expansion the second moments agree and ν+r≤C/α.

The linear-square and X-linear parts of the score agree exactly. Multiplying the remaining differences by the actual coefficients gives

\[
|\Delta(2EXP-EP^2)|
\le C\{\alpha^3d\alpha^{-2}
+\alpha^3(\alpha+\alpha^2)d\alpha^{-3}
+\alpha^6(d\alpha^{-4}+d^2\alpha^{-5})\}
\le C\alpha d.
\tag{AR22}
\]

All correlations of the odd conditional cumulants with the original spins have been retained. Subtract AR14, then use AR17:

\[
\boxed{
|\mathfrak G^B-\mathfrak G^G|\le C(\alpha d_N+\alpha^2\varepsilon_N),\qquad
\left|\alpha^{-3}\mathfrak G^B-\frac{A^2}{6n_N^3}\right|
\le C\left(\alpha+\frac{\varepsilon_N}{\alpha}
+\frac{d_N}{\alpha^2}\right).
}
\tag{AR23}
\]

This is precisely peer AL22–23, not an additional own theorem.

## 6. Schedules, site cost, exact volume order and logarithmic integration

The explicit schedule α_N=N^{-1/6}√log(2+N) eventually lies in (0,1]. The weaker already-proved χ_R≥cR^{4/3} gives ε_N≤CN^{-1/3}log(2+N). Therefore the three AR23 terms are bounded respectively by

\[
N^{-1/6}\sqrt{\log(2+N)},\qquad
CN^{-1/6}\sqrt{\log(2+N)},\qquad
CN^{-2/3}/\log(2+N).
\]

This proves AL25 with one constant uniform in the outer box. The covariance-adapted schedule α_N=√ε_N+d_N^{1/3} gives error at most C(√ε_N+d_N^{1/3}); AR7 makes it little-o of the explicit schedule's displayed order. No unspecified rate for the divergent susceptibility factor is introduced.

At each fixed N and fixed α, I_N is finite. Every spin moment converges in free exhaustion, the Gaussian magnetic tail is ℓ¹, every mask covariance inverse is uniformly bounded by η^{-1}, and there are finitely many masks. The true complete linear energies, v,Cv, cubic coefficients and scores thus have outer limits. Apply the established finite comparison to these limits, then follow the deterministic α_N schedule over all real N. The uniform finite-box inequality also holds without taking this limit, but does not identify an infinite-dimensional posterior.

Since t_i≤1, t_i/2≤π_i≤t_i, and Σρ_i≈N²,

\[
E|B|\asymp_\rho\alpha N^2/\lambda_N=\alpha/d_N.
\]

For the explicit schedule, λ_N≤CN and λ_N≥cN^{1/3} give

\[
c_\rho N^{5/6}\sqrt{\log(2+N)}
\le E|B|\le
C_\rho N^{3/2}\sqrt{\log(2+N)}.
\]

AR7 makes the upper bound little-o of that last order. The sum of Gaussian precisions is exactly Σt_i, with the same comparison. The largest individual noise jump for bounded g is at most
C√d_N/α_N≤CN^{-1/3}/√log(2+N); this is not a comparison of complete experiment laws.

The error N^{-1/6}√log(2+N) is integrable against dN/N. Its tail integral is bounded by the same expression at the lower endpoint up to a constant. These are actual measurable full-scale functions: on a compact N interval embed all possible observed sites in one finite set; covariance entries and positive weights are continuous; sites with ρ_i→0 have π_i→0 and disappear continuously in the finite mask averages. λ_N stays positive. Gaussian source tails are uniformly summable on compact scale intervals. No chosen subsequence is being integrated. Only the calibration error is integrated, not a signed radial forcing.

## 7. Exact magnetic fourth constant and the heat implication

For positive spin-linear sources define D(X)=−κ_4(X). DSS's signed-field covariance maximum, twice differentiated at zero in an arbitrary real direction u, gives
−κ_4(σ_i,σ_j,M_u,M_u)≥0. Contracting i,j with positive coefficients proves that the Hessian of D on the positive cone is nonnegative. Convexity and degree-four homogeneity imply that D^{1/4} is subadditive there, by rescaling into its convex unit sublevel set. Differentiating at Y along X, with zero cases obtained by continuity, gives

\[
0\le-\kappa_4(X,Y,Y,Y)\le D(X)^{1/4}D(Y)^{3/4}.
\]

Since D(Y)=3ν²−EY⁴≤2ν²≤2n_N²,

\[
D(X)/2\ge A^4/(16n_N^6)
=\frac94\left(\frac{A^2}{6n_N^3}\right)^2.
\tag{AR24}
\]

This verifies AL31's constant. At finite volume E_HX² may be less than one, so its left side is half the raw fourth defect normalized by the fixed original V_N. Only after outer exhaustion does it equal the original Binder deficit δ_N, since E_\infty X_N²=1.

For completeness, the heat input used in AL32 was checked directly from GHSC1–20 rather than its review label. Write F_N=G*w_N, ψ_N²=w_NF_N/V_N. Positivity of the Gaussian Fourier series and evenness of G give

\[
w_N(x)F_N(0)\le F_N(x)\le F_N(0),\quad
\frac{w_N(x)^2}{\sum w_N}\le\psi_N(x)^2
\le\frac{w_N(x)}{\sum w_N^2}.
\]

The positive-source quartic norm is nonincreasing under probability convolution. With p_N=w_N/Σw_N and any even 0≤ζ≤1, put \(a_N(\zeta)=\sum_y\zeta(y)w_N(y)^2/\sum_yw_N(y)\). The exact Gaussian product identity yields

\[
(p_N*(w_N\zeta))(x)
=\frac{w_N(x)}{\sum w_N}
\sum_y\zeta(y)w_N(y)^2\cosh(x\cdot y/N^2)
\ge a_N(\zeta)w_N(x).
\]

Thus the normalized positive four-defect law assigns probability at least
a_N(ζ)^4 to the four endpoints all retained by ζ. For the cube |x|∞≤N, a_N≥e^{-3}/16, uniformly in real N≥1. This does not assert independent endpoints or FKG for that source law.

The full original magnetic matrix is

\[
L_N(x,y)=-\frac{\kappa_4(M_N,M_N,\sigma_x,\sigma_y)}{2V_N},\qquad
A_N(x,y)=\sqrt{\frac{w_N(x)w_N(y)}{F_N(x)F_N(y)}}L_N(x,y).
\]

DSS's Hessian gives PSD; the ordinary four-point sign gives entrywise nonnegativity; repeated σ_x²=1 gives diagonal A_N(x,x)=ψ_N(x)². Thus Tr A_N=1 and
〈ψ_N,A_Nψ_N〉=δ_N. Finite compressions plus the summable diagonal justify the trace-class passage. The entry identity is
ψ_N(x)A_N(x,y)ψ_N(y)=δ_NΠ^{(4)}_{N,12}(x,y).

Use exactly the fixed observation cutoff χ equal to one on [-1,1]³ and supported in (-2,2)³, and H_N=N²Δ_D on [-⌈3N⌉,⌈3N⌉]³. Its positive normalized ground state is

\[
v_N(x)=(\ell_N+1)^{-3/2}
\prod_{j=1}^3\cos\frac{\pi x_j}{2\ell_N+2},\quad
\lambda_{1,N}=6N^2\left(1-\cos\frac{\pi}{2\ell_N+2}\right)
\le\pi^2/12.
\]

On |x|∞≤N, v_N²≥27N^{-3}/(64·5³), while
ψ_N²≤π^{-3/2}N^{-3}. The genuine spectral inequality
e^{-tH_N}≥e^{-tλ_1}v_Nv_N^T, paired with A_N≥0 after cutoff congruence, gives a lower heat bound. Restricting both entries to the core is separately justified by entrywise positivity. Together with the four-endpoint core mass it gives

\[
h_N(t)\ge c_*\delta_N\quad(0<t\le1),\qquad
c_*=(e^{-3}/16)^4\,\frac{27\pi^{3/2}}{64\cdot5^3}e^{-\pi^2/12}.
\]

This reconstructs precisely the GHSC lower comparison used by AL32. It is the same source, its same variance, and the same observation geometry. The unrelated upper heat bound and signed radial-budget analysis are not required to make this implication.

If E_N is a valid AL25 error, AR23–24 now give

\[
\delta_N\ge\frac94[\alpha_N^{-3}\mathfrak G_N^B-E_N]_+^2,\qquad
h_N(t)\ge\frac{9c_*}{4}[\alpha_N^{-3}\mathfrak G_N^B-E_N]_+^2.
\]

A positive lower limit of the score or A_N is still absent.

## 8. General fixed-degree scope and block normalization

SO25 applies to every fixed finite bounded deterministic test list and every polynomial of fixed degree with uniformly bounded deterministic coefficients. It follows directly from the same conditional mean/covariance and the maximum jump

\[
J_N\le C_\alpha N^{-1/2}
\]

that its moments, mixed moments with X, and square differ between experiments by O_{\alpha,P}(N^{-1/2}). Combining this credited finite estimate with AR14 and the now-established full-scale AR7 gives

\[
|\mathfrak G_N^B(P)-\mathfrak G_N^G(P)|
\le C_{\alpha,P}\{N^{-1/2}+\varepsilon_N\}
=o_{\alpha,P}(N^{-1/3}\log N)
\]

along the full real tail, uniformly in finite outer boxes. This is a direct combination of published inputs, not a new mechanism. It does not cover increasing degrees, diverging coefficients, infinitely many test functions or full posterior optimality. The special cubic's simultaneous schedule requires the additional AL17–22 calculation; the generic fixed-degree constant does not provide one automatically.

The earlier SO source used \(\widetilde X=M_N/\Gamma_R\), whereas AL uses X=M_N/√V_N. Let k_N=√V_N/Γ_R. AR9–10 give 0<c≤k_N≤C uniformly. Then
\(\widetilde X=k_NX\), \(\widetilde v=k_Nv\), \(\widetilde A=k_NA\). The covariance C, Y, n_N and S are unchanged. The canonical polynomial and its complete linear optimizer are multiplied by k_N; every score and linear energy is multiplied by k_N², while the raw fourth defect is multiplied by k_N⁴. Consequently the credited all-scale bounds also hold at the earlier block normalization, with changed uniform constants. The Binder ratio is unchanged. This does not equate a block-normalized subsequence with a fixed-power full-grid field limit.

## 9. Scope for the current continuation

The accepted new peer inputs are actual all-real-scale complete-linear equivalence and its strength-uniform cubic calibration. They already include the α² improvement in the linear comparison and the simultaneous schedule. They supersede the old selected-scale restriction in our fixed-7836 source description when current results are used; that older frozen audit remains an accurate record of its source's own theorem.

The separate own row-clipping construction can use \(\varepsilon_N\to0\) and its stronger actual rate from AR7. Its posterior-loss and deterministic retained Dobrushin-row bounds are not statements proved by AL. Conversely, small complete-linear error and any fixed-degree moment comparison do not identify the full microscopic posterior with a limiting trace record.

Still missing are a nonzero limiting mixed-fourth coefficient, a positive Binder amplitude, a valid comparison with the nonlinear hidden boundary predictor, fixed-power full-scale field convergence and special conformal covariance. An actual nonlinear improvement at a fixed uncontrolled strength cannot replace the isolated weak-strength coefficient.

## 10. Independent weaker logarithmic consistency check

Unit 2's directly read LR8 gives
\(r^2G(re_1)/\log r\to\infty\) on the full integer tail. By MMS,
\(G((0,z))\ge q(2\|z\|_\infty)\). The same positive-patch Rayleigh test in §3 also gives

\[
\lambda_N\ge c_\rho\sum_{\|z\|_\infty\le c_\rho N}G((0,z)).
\]

There are 8k points on the nonzero two-dimensional ℓ∞ shell of radius k. For every fixed M, eventually q(2k)≥M log k/k²; summing these shells yields
\(\lambda_N\ge cM(\log N)^2-O_M(1)\). Hence λ_N/(log N)²→∞. This independently removes the older SO logarithmic error, but is strictly weaker than the already established polynomial consequence AR7. It is not the principal input to AL or to the present source intake.

The LR proof uses actual native axial positivity and the DCP denominator; neither (P), (R) nor a selected sequence occurs. This paragraph records a consistency check rather than a replacement of the stronger original susceptibility result.

## 11. Audit decision

No mathematical repair was found in AL1–AL32 at blob 102fe470303792220415117903743aed5a73e852. All displayed α powers, the complete mask-dependent inverse, original-source normalization, finite-volume order, real-scale quantifiers, site budget, measurable logarithmic integration, and the constant 9/4 were independently checked. The heat deduction was reconstructed from the directly read GHSC sections, not accepted solely through the peer review.

This memo remains a source intake and non-author audit. It creates no new own-unit priority claim and supplies no missing positive non-Gaussian amplitude.



## Publication adoption and reading record

The root read all 556 lines of the frozen source memo. Its exact prepublication identity is SHA256 aa48eef82ab9650813621328d370d30d70f17f1c638a828a4122a566e2efa5e4, Git blob 2cd48d736257fc9f01e17c7a9bc85aac9b79d992. All preceding mathematical text is preserved; only the explicitly listed problem-link relocation, if applicable, and this adoption note differ. Scratch paths in the historical text identify the investigated byte objects, not permission to edit another unit. Fixed repository commits and blobs remain the source references.

完整AL1–32、review及所需原Gaussian/χ/GHSC证明重建；规划AR在收到同期AL后改为来源审查，不冒领新定理。

Fixed source boundary: https://github.com/TheorySwampland/ising-model/tree/76bb137fbaa4b37527ad948e6eb10d8d02e0b08a . Later peer changes are not silently folded into this frozen reading.
