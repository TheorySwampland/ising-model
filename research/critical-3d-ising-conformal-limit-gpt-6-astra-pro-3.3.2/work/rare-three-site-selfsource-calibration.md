# Relative self-source calibration by a rare three-site reveal

Research batch 23. Unit Ising 3.3.2. The model throughout is the prescribed infinite-volume free, zero-field, critical nearest-neighbor Ising state on the cubic lattice. All source widths N are real. This note is separate from the frozen batch-22 bulk Gaussian/reveal calibration.

Projecting a distinct-site cubic against the **exact mask-dependent linear space** removes the complete-linear comparison error. For a sufficiently sparse deterministic mask, its first three-site sector can be computed directly in the original spin law. The resulting particular nonlinear predictor has a gain that calibrates the square of the original Gaussian fourth deficit with a **relative**, logarithmically integrable error. Neither a Gaussian observation law nor a positive limiting fourth deficit is assumed or obtained.

## 1. Sources and the original quantities

The finite mask projection and Schur-complement mechanism is established linear algebra, already used in peer 3.3.3 [complete-sparse-cubic-projection](https://github.com/TheorySwampland/ising-model/blob/67c8b2cc5939459aa2e53f5789241954927905c4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/complete-sparse-cubic-projection.md), Git blob `04b79d88514cb2a13f20395c275cd8e76dab9f8a`. Its §1, §3, the opening of §4 through SC24, and §7 were read: the actual complete degree-one/three mask space, normal ordering, and exact Schur gain are credited there. Its continuum theorem additionally assumes (P), (R), `1<p<3/2` and a selected actual law. None of those continuum conclusions is imported here; the calculation below is directly in the original lattice state.

The unchanged Gaussian source estimates and finite-energy coercivity are those of [bulk-gaussian-reveal-calibration](bulk-gaussian-reveal-calibration.md), final mathematical SHA-256 `4940a7679536b0299ad182814154d2081247eb3775b2425e683ae11775a9e3ef`, BG1–BG13. They retain their original 3.3.4 SO/WT and original-unit susceptibility attribution. The infinite-mask construction below is given explicitly. The native Binder lower bound is the already adopted all-real-scale estimate retained in [gaussian-law-flow-gradient-energy](gaussian-law-flow-gradient-energy.md), (6.1); it is not improved here.

At each fixed N set
\[
w_x=e^{-|x|^2/(2N^2)},\quad W=\sum_xw_x,\quad
F_w(x)=\sum_yw_yG(x-y),\quad\lambda=F_w(0),
\]
\[
V=\sum_xw_xF_w(x),\qquad a_x=w_x/\sqrt V,\qquad
X=\sum_xa_x\sigma_x,\qquad B=-\kappa_4(X)>0,
\]
\[
\gamma=\lambda/W,\qquad r=V/(\lambda W),\qquad
F_x=E[X\sigma_x]=F_w(x)/\sqrt V.
\tag{RT1}
\]
Here B is the full fourth deficit, so the Binder convention used elsewhere is `δ=B/2`. This note's γ is `λ/W`, comparable to `V/W²=rγ`, and is explicitly not set equal to it.

The retained actual estimates give, for all sufficiently large real N,
\[
0<c\le r\le1,\quad W\asymp N^3,\quad
cN^{-5/3}\le\gamma\le CN^{-1},\quad
\sup_xF_x\le C\sqrt\gamma,\quad
A_1:=\sum_xa_x\le C\gamma^{-1/2},
\tag{RT2}
\]
\[
\sup_y\sum_xw_xG(x-y)^2\le CN,\qquad
N^{3/4}\log(2+N)B\longrightarrow\infty.
\tag{RT3}
\]
The potential upper bound is the full Gaussian positive-definite bound `F_w(x)≤λ`; `λ≈χ_floorN` and the actual all-scale susceptibility bound yield RT2. The bulk square sum in RT3 follows by summing the infrared square inside radius N and bounding it by `CN^{-2}` outside. Every finite principal matrix of the original covariance satisfies
\[
G_I\succeq\eta I,
\qquad \eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
\tag{RT4}
\]
This follows by conditioning on the two checkerboard complements in finite free boxes and then taking fixed-site limits.

## 2. An actual mask and a particular cubic direction

For `0<α≤1/3`, independently of all spins take independent mask bits with
\[
t_x=\alpha w_x/\lambda,\qquad
\pi_x=t_x/(1+t_x),\qquad
\mathscr B=\{x:B_x=1\},\quad J=|\mathscr B|,
\quad m=\sum_x\pi_x.
\tag{RT5}
\]
The complete mask, including the absence information, is observed. Because `Σπ_x<∞`, J is finite almost surely, and
\[
m\le\alpha/\gamma,\qquad m\asymp\alpha/\gamma
\quad\hbox{when }t_x\le1.
\tag{RT6}
\]
No literal equality between m and `α/γ` is used.

For each realized finite mask, let `P_\mathscr B` denote orthogonal projection in the **original spin** `L²` space onto the span of its individual spins. Put
\[
L_{\mathscr B}=P_{\mathscr B}X
=F_{\mathscr B}^{\mathsf T}G_{\mathscr B}^{-1}\sigma_{\mathscr B},
\quad Q=E_{\mathscr B}E L_{\mathscr B}^2\le1.
\tag{RT7}
\]
This is the complete mask-dependent linear optimum. For the empty mask it is zero. The target has zero conditional mean given the mask by independence and spin flip, so an affine mask-only term adds nothing.

Define the **ordered, distinct-site** cubic
\[
U_{\mathscr B}
=\sum_{\substack{i,j,k\in\mathscr B\\\text{pairwise distinct}}}
\frac{a_i a_j a_k}{\pi_i\pi_j\pi_k}\sigma_i\sigma_j\sigma_k,
\qquad
U_{\mathscr B}^{\perp}=(I-P_{\mathscr B})U_{\mathscr B}.
\tag{RT8}
\]
Each unordered triple occurs six times. Repeated-site terms in a raw cubic are already linear in the observed spins, since `σ_i²=1`; excluding them loses no direction after this exact projection. This is projection against the actual mask covariance, not Gaussian Wick subtraction.

Let
\[
b=E_{\mathscr B}E[(X-L_{\mathscr B})U_{\mathscr B}],
\qquad S=E_{\mathscr B}E[(U_{\mathscr B}^{\perp})^2].
\tag{RT9}
\]
When `S>0`, the predictor
\[
P=L_{\mathscr B}+(b/S)U_{\mathscr B}^{\perp}
\]
has exact gain over the complete linear class
\[
\boxed{\mathfrak G:=2E[XP]-EP^2-Q=b^2/S.}
\tag{RT10}
\]
Indeed the projected cubic is orthogonal to every mask-linear statistic and `EXU^\perp=b`. This is one cubic direction with one deterministic optimized coefficient. It is not asserted to be the complete degree-three optimum, which can only have larger explained variance. No Gaussian benchmark is subtracted.

## 3. The signal and the forced three-site regression

Write `K_4=-κ_4≥0` for the actual four-point tensor, with repeated labels retained. If its first argument is X, it denotes contraction against the coefficients a. For a triple `I={i,j,k}`, let
\[
c_I(D)=E[(X-P_DX)\sigma_i\sigma_j\sigma_k],\qquad D\supseteq I.
\]
Since `EX²=1` and projection decreases residual variance,
\[
|c_I(D)|\le1.
\tag{RT11}
\]
Independence of the mask bits cancels the three inverse probabilities in RT8 exactly:
\[
b=\sum_{i,j,k\ \mathrm{distinct}}a_i a_j a_k
 E_{\mathscr R_I}c_I(I\cup\mathscr R_I),
\quad
b_0=\sum_{i,j,k\ \mathrm{distinct}}a_i a_j a_k c_I(I),
\tag{RT12}
\]
where `\mathscr R_I` is the independent mask on the complement of I. The same unordered I is used for all six permutations. Absolute convergence follows from RT11 and `Σa<∞`. Since the probability of any extra point is at most m,
\[
|b-b_0|\le2m A_1^3
\le C\alpha\gamma^{-5/2}.
\tag{RT13}
\]
This bound permits arbitrary signs of the full inverse coefficients; no favorable entrywise inverse inequality is invoked.

For exactly three observed sites write `u_I=G_I^{-1}F_I`. The residual is orthogonal to each of the three spins. Expanding the fourth cumulant therefore gives
\[
c_I(I)=-K_4(X,i,j,k)+\sum_{l\in I}(u_I)_l K_4(l,i,j,k).
\tag{RT14}
\]
For `l=i` the exact repeated-label identity is
\[
K_4(i,i,j,k)=2G(i,j)G(i,k),
\tag{RT15}
\]
and similarly for the other two labels. By RT4 and RT2,
`||(u_I)||_∞≤η^{-1}√3 sup_xF_x≤C√γ`.
Thus the absolute value of the total second term in RT14, after the ordered weighted sum, is at most
\[
C\sqrt\gamma\sum_i a_i
\left(\sum_j a_jG(i,j)\right)^2
\le C\sqrt\gamma\,(\sup_iF_i)^2 A_1
\le C\gamma.
\tag{RT16}
\]
Dropped distinctness restrictions only enlarge these nonnegative upper sums.

The first term in RT14 is the original self-source B, apart from coincidences among its three observed slots. A union bound over the three equalities and RT15 show
\[
0\le B-
\sum_{i,j,k\ \mathrm{distinct}}a_i a_j a_k K_4(X,i,j,k)
\le6\sum_i a_i^2F_i^2
\le C N^{-3}.
\tag{RT17}
\]
For the last estimate, `F_i≤λ/√V` and
`Σa_i²=W_2/V`, with `V≥cλW` and `W_2≈W≈N³`. Since `N^{-3}≤Cγ`, RT13–RT17 give the uniform signal estimate
\[
\boxed{|b+B|\le C(\gamma+\alpha\gamma^{-5/2}).}
\tag{RT18}
\]
The sign is negative because the unprojected self-source fourth cumulant is negative. The gain in RT10 squares it.

## 4. Exact leading variance from masks of size three

If `J≤2`, the cubic RT8 is zero. For `\mathscr B=I={i,j,k}`, put
\[
z_I=(G(j,k),G(i,k),G(i,j))^{\mathsf T},\qquad
v_I=1-z_I^{\mathsf T}G_I^{-1}z_I.
\tag{RT19}
\]
The vector z is exactly the covariance of `(σ_i,σ_j,σ_k)` with their product, since squared spins equal one. Hence v is its residual variance after linear projection; `0≤v_I≤1` and
\[
1-v_I\le\eta^{-1}[G(i,j)^2+G(i,k)^2+G(j,k)^2].
\tag{RT20}
\]
The size-three sector of S is therefore exactly
\[
\begin{split}
\alpha^3 S_3
={}&36(\lambda/V)^3
\sum_{i<j<k}w_iw_jw_k\,v_I\,
\prod_{x\in I}(1+t_x)
\prod_{x\notin I}(1-\pi_x).
\end{split}
\tag{RT21}
\]
Here `<` is any fixed ordering of the lattice. The coefficient 36 is the square of six ordered copies. The factor `α³` cancels the three factors `1/α` from `a_x²/π_x=(\lambda w_x/(\alpha V))(1+t_x)`. There is only one product over absent sites, not a second independent mask.

Suppose `\alpha/\gamma≤1`. Uniformly over I, the product after v in RT21 is `1+O(α/γ)`: the absent-site product differs from one by at most `Σπ≤α/γ`, while `Σ_{I}t_x≤Σ_xt_x=α/γ`. All constants here are absolute on this range. Also
\[
\sum_{i<j<k}w_iw_jw_k
=\frac16(W^3-3WW_2+2W_3)
=\frac{W^3}{6}(1+O(N^{-3})).
\tag{RT22}
\]
By RT20 and the full weighted bubble RT3,
\[
\sum_{i<j<k}w_iw_jw_k(1-v_I)
\le C W\sum_{i,j}w_iw_jG(i,j)^2
\le C N W^2.
\tag{RT23}
\]
Relative to `W³`, this is `O(N^{-2})`. It follows that
\[
\alpha^3S_3
=6r^{-3}\,[1+O(N^{-2}+\alpha/\gamma)].
\tag{RT24}
\]
This leading covariance correction is computed in the original lattice law and does not presume Gaussian three-site marginals.

## 5. The complete larger-mask tail and infinite support

For a Poisson-binomial count with mean m, its falling factorial moments satisfy `E(J)_k≤m^k`. For integers `j≥4`, the degree-six polynomial is bounded by a fixed constant times `(j)_4+(j)_5+(j)_6`: expand j⁶ into falling factorials and absorb its first three degrees into `(j)_4` on this range. Thus, if `m≤1`,
\[
E[J^6;J\ge4]\le C(m^4+m^5+m^6)\le Cm^4.
\tag{RT25}
\]
No Gaussian approximation to the count is used.

For all sites,
\[
\frac{a_x}{\pi_x}=
\frac{\lambda}{\alpha\sqrt V}(1+t_x)
\le C\sqrt\gamma/\alpha
\tag{RT26}
\]
when `t_x≤1`. The cubic obeys `|U_\mathscr B|≤Cγ^{3/2}α^{-3}J³`. Projection contraction is applied **inside each mask**, so
\[
\alpha^3S_{\ge4}
\le C\gamma^3\alpha^{-3}E[J^6;J\ge4]
\le C\alpha/\gamma.
\tag{RT27}
\]
Together with RT24, this proves
\[
\boxed{\alpha^3S=6r^{-3}(1+\theta_{N,\alpha}),\qquad
|\theta_{N,\alpha}|\le C(N^{-2}+\alpha/\gamma),}
\tag{RT28}
\]
whenever `t_x≤1` and `α/γ≤1`. In particular S is strictly positive once the displayed error is small.

For clarity, every object used above exists for the full infinite Gaussian support. At fixed N,α, the independent mask is finite almost surely and has exponential count moments, since
`Ee^{uJ}≤exp[(e^u−1)Σπ_x]`. The same product or factorial bounds for a deterministic tail set give vanishing all fixed integer moments of its tail count as that set recedes. Together with RT26 this gives all fixed moments of U and its tails, including sixth moments. The original X is bounded by `A_1<∞`. Each mask projection is a finite matrix operation with inverse bounded by `η^{-1}`, and its `L²` norm contracts that of the target. Consequently b and S are finite, and the direct sum of all finite mask-linear spaces has the projection used in RT7–RT10.

These statements may equivalently be obtained from finite experiments: fix N,α and a finite observation window, take free-box exhaustion with the original variance V unchanged, then enlarge the observation window. Finite-site spin moments and the covariance inverse pass first. Uniform count-moment bounds give the final `L²`/score passages. If the magnetic source is truncated during the free-box approximation, its `ℓ¹` tail is removed at fixed N with the same V. There is no new finite-box magnetic renormalization and no infinite posterior limit to identify. The uniform-in-N estimates RT18 and RT28 are applied only after these actual fixed-scale objects have been defined.

## 6. An all-real-scale relative theorem

Choose the deterministic strength
\[
\alpha_N=N^{-6}.
\tag{RT29}
\]
By RT2, `α_N/γ≤CN^{-13/3}→0`; all preceding size and strength conditions hold on a full real tail. The retained Binder lower bound implies, after increasing a fixed N₀,
`B_N^{-1}≤N^{3/4}\log(2+N)`. Consequently RT18 gives
\[
\left|\frac bB+1\right|
\le C\left[N^{-1/4}\log(2+N)
+N^{-13/12}\log(2+N)\right]
\le C N^{-1/4}\log(2+N).
\tag{RT30}
\]
The second exponent comes from `α γ^{-5/2}≤CN^{-11/6}` before division by B. In particular b is nonzero on this tail; the exact gain RT10 is strictly positive.

Define its calibrated value
\[
\mathcal R_N=6r_N^{-3}\alpha_N^{-3}\mathfrak G_N.
\]
Using RT28–RT30 and taking N₀ large enough that the variance error is below one half proves
\[
\boxed{
\left|\frac{\mathcal R_N}{B_N^2}-1\right|
\le C N^{-1/4}\log(2+N)\longrightarrow0
\quad\hbox{on every real }N\ge N_0.
}
\tag{RT31}
\]
Thus the relative calibration error, not only the absolute error, is logarithmically integrable:
\[
\int_{N_0}^\infty
\left|\frac{\mathcal R_N}{B_N^2}-1\right|\frac{dN}{N}
\le C N_0^{-1/4}\log(2+N_0).
\tag{RT32}
\]
Measurability follows by finite-window approximation: on compact scale intervals the Gaussian source tails and count moments are uniformly summable, and all finite probabilities and covariance matrices depend continuously on their deterministic parameters. No subsequence is selected in this integral.

This theorem is a calibrated gain of a particular original-mask cubic predictor over the **entire** original-mask linear class. The complete degree-three optimum, or the full nonlinear posterior, has a gain at least `\mathfrak G_N`; no matching upper bound for those larger classes is claimed. No comparison error `Q^R−Q^G` remains because both the trial and baseline belong to the same experiment.

## 7. Physical cost, rare events and scope

The expected number of observations tends to zero:
\[
cN^{-5}\le m_N\le CN^{-13/3}.
\tag{RT33}
\]
The leading cubic information comes from rare masks of size three. The inverse-probability coefficients in U become large as α decreases, and `S_N≈α_N^{-3}=N^{18}`. These are actual finite-moment random variables at each scale; the theorem is not a practical bounded-variance estimator, a Gaussian-record limit, or a uniformly integrable family of unscaled cubic records as N tends to infinity. The final predictor coefficient `b/S` and its score are defined by the exact original law.

The already known strict `B_N>0` at each finite scale is used quantitatively together with its retained lower rate. Even a relative observation calibration allows `B_N→0`; both calibrated values then vanish together. No positive macroscopic Binder amplitude, positive spatial heat gap, sign of GS12, pure-power normalization, full-field uniqueness or special conformal covariance follows.

## 8. Bounded antecedent check

The four original-unit copies at fixed `18cfbfb38e5737cf6ed73278376a59634ab1a7a2` were checked only in the following relevant ranges, not as a fresh full historical audit:

| Original-unit file | Git blob | Read scope and distinction |
|---|---|---|
| `boundary-regression-bound.md` | `8869d7cf49d1b57d023c80f8ea7dc925467c58b4` | Opening through the collapsed-cumulant bound: exact nonlinear projection/Taylor remainder and microscopic cubic warning; it does not give the present sparse self-source relative gain |
| `boundary-reveal-bound.md` | `0233d3561fb783329dc87d481ef853de9f62511f` | Independent random observation (9a): actual mask dose upper bound, which does not imply this lower gain |
| `ordered-reveal-decomposition.md` | `b58247a7dfd1a0fcaf956482110de73043cd29cf` | Finite convention, component identity and ordered remainder through (10): a distinct successive-deletion comparison |
| `non-gaussian-route.md` | `9f32accb643b70eb505707376d4a3d93d539aee1` | Original fourth-connection criterion and normalization scope; no historical higher spectator bound is adopted |

The 3.3.3 cubic source was fetched at fixed `67c8b2cc5939459aa2e53f5789241954927905c4`, its exact blob verified, and its reading ranges stated in §1. The finite projection/Schur mechanism is explicitly credited. The new conclusion is the all-real-scale original full-Gaussian self-source **relative** calibration, with a complete rare-mask error budget and no (P)/(R) premise. No repository-wide or literature-wide priority claim is made.
