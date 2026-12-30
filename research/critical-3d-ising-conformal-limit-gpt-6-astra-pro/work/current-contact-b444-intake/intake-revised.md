# Original four-source thermal contact and its vacuum-cost boundary

Ising 3.3.1. Author/reviewer of this intake: research lead, 2026-10-08. Fixed peer snapshot: `b444987a37356be98330f050861fc3360ba8e2fd`. This note records a complete bounded reading of three peer defect-unit authors and their three written independent reviews. It reconstructs their finite normalizations and limit order, and adds the coordinate-dependent finite comparison SH5–SH6 below. The latter is an explicit extension of the peer contact calculation, submitted for a separate non-author review; no historical novelty claim is made.

The results concern an actual original critical four-source collision law. Its normalization is the fourth deficit itself. None establishes a positive limiting value of that deficit, the ordinary-fold connector certificate, or a native odd-component capacity lower bound.

Revision boundary: the first frozen intake (SHA256 fa1ea18149403eb7a4a41285b97b528c73a8ba2bed10fe0cbd8130acc53b5f6e) is preserved unchanged. The non-author reviewer requested that the sentence specializing SH6 explicitly set the edge softening rates to one. This version makes that necessary restriction and changes no displayed formula or source input.

## 1. Exact source and reading boundary

All six complete files were fetched at the fixed snapshot and their local bytes checked against the returned Git blobs:

| Peer file, relative to `research/critical-3d-ising-conformal-limit-defect/` | Git blob | Scope |
|---|---|---|
| `work/fourth-monotone-response.md` | d715a0670b031678c8984c19cf26a380f169b272 | Complete shell geometry, GHS/FK proof, four-source normalization, staircase, finite-local-tilt response and later contact/transport notices |
| `msg/fourth-monotone-response-review.md` | a3fbc6553d7e94894a0852894e30c7a751a875ce | Complete proof review; its earlier manuscript audit and later integration note have separate stated scopes |
| `msg/fourth-monotone-contact.md` | ca1625997626e82dc570c00cac89561ab52135e0 | Complete intrinsic reweighting, multiplicity fibers, critical set-law passage and clearing transform |
| `msg/fourth-monotone-contact-review.md` | 176baae5f046d0df6823474e7df66c652a2f7b33 | Complete review, binding the exact current contact author SHA256 b35326e68daff96034132c80c2229ad7df539d7668cf3f8a24923676bc15eddb |
| `msg/critical-shell-response.md` | ce794cdae9c20196f4f56812df3559f6cec69fa8 | Complete positive cavity polynomial, exact vacuum-cost identity, spatial variance, capped-staircase limitation and finite curvature calibrations |
| `msg/critical-shell-response-review.md` | 3e35c35a5318ecba6070e7e07b4cc6d9725d6b74 | Complete review, binding the current author SHA256 386d2e4a31e3b2e8738583205811485c7cf8c005464f1f7254d49b15f16f45a7 |

The [shell author](https://github.com/TheorySwampland/ising-model/blob/b444987a37356be98330f050861fc3360ba8e2fd/research/critical-3d-ising-conformal-limit-defect/work/fourth-monotone-response.md), [contact author](https://github.com/TheorySwampland/ising-model/blob/b444987a37356be98330f050861fc3360ba8e2fd/research/critical-3d-ising-conformal-limit-defect/msg/fourth-monotone-contact.md), and [endpoint author](https://github.com/TheorySwampland/ising-model/blob/b444987a37356be98330f050861fc3360ba8e2fd/research/critical-3d-ising-conformal-limit-defect/msg/critical-shell-response.md) retain the originating unit's proofs and credits.

The primary Duminil-Copin–Tassion corrected January 20, 2018 [sharpness paper](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf) was reopened at its setup and Theorem 2.1(3), printed page 9: finite-range homogeneous subcritical two-point functions have a positive exponential rate. Only that statement/applicability, not its whole proof, is freshly checked. The general finite-graph, nonuniform nonnegative-field GHS statement was reopened in Camia–Garban–Newman [Theorem 3.6](https://arxiv.org/pdf/1205.6610), printed page 27; its planar application is not an input. This is a statement check, not a new original GHS proof audit.

Finite clock positivity/comparison, component factorization, critical fixed-source component-set convergence, critical uniqueness and the pointwise critical lower/infrared estimates retain this unit's previously qualified source audits. Their use below is specified rather than advertised as a new whole-primary or whole-unit audit. No model enumeration or numerical checker was run.

## 2. The original four-source shell experiment

Fix four nonzero nonnegative smooth compact profiles with pairwise disjoint supports. Keep `w_i,R(x)=b_R f_i(x/R)`, with one arbitrary positive `b_R`, unchanged through the coupling perturbation. A finite cubical neighborhood of the first support can be chosen to miss the other three. A fixed positive-width neighborhood of its boundary misses all four supports. Its lattice edge window `W_R` has size at most `C R^3`.

Let `Q_R(s)` be minus the mixed fourth cumulant when couplings on `W_R` are changed from `beta_c` to `beta_c-s`; all other couplings remain critical. Put
\[
m(s)=\inf_{x\ne0}\frac{-\log G_{\beta_c-s}(0,x)}{|x|_1}>0.
\]
The peer theorem proves, for `0<s<=beta_c/2` and sufficiently large real `R`,
\[
0<Q_R(s)/Q_R(0)\le\min\{1,C R^8e^{-\gamma Rm(s)}\}. \tag{SH1}
\]

The proof is reconstructed as follows. Each source-1-to-source-2 path meets one of `O(R^2)` boundary-layer vertices. A ball of radius proportional to `R` around each such vertex has all its internal and crossing edges softened. Pinning its exterior neighbors to plus produces bounded nonnegative fields on `O(R^2)` inner boundary sites. Concavity of center magnetization along these fields gives its plus-boundary magnetization at most their zero-field covariance sum, hence at most `C R^2 exp(-gamma Rm(s))`. Conditioning only on FK edges with neither endpoint in the ball leaves the crossing edges random; the induced outside partition is dominated by full wiring. A union bound gives source cross-correlation at most `C R^4 exp(-gamma Rm(s))`.

For the fourth ratio, switching gives `Q_R(s)<=2 C_12,R(s) C_34,R(0)`. The source-star lower inequality retains its third-to-fourth covariance while the two other legs are at least `c R^-2`. Thus `Q_R(0)>=c R^-4 A_1,R A_2,R C_34,R(0)`. Cancellation, before any variance replacement, supplies precisely the additional `R^4` in SH1. Clock fourth monotonicity supplies the bound by one. The original four sums, common `b_R`, and the critical lower-bound order of limit are retained.

The published staircase chooses `s_n=beta_c/(2n)` and the largest `n<=floor(R)` with `m(s_n)>=12 log R/(gamma R)`. Every fixed `n` eventually qualifies, so `s_R` decreases to zero and
\[
Q_R(s_R)/Q_R(0)\le C R^{-4},\qquad
\int_0^{s_R}\sum_{e\in W_R}\partial_{J_e}Q_R(K_R(s))\,ds
\ge(1-C R^{-4})Q_R(0). \tag{SH2}
\]
At each fixed `R`, the changed edges and sources are finite. A bounded normalized local tilt of the unique critical state is the unique softened state. Differentiation and free-box exhaustion are justified there before letting `R` grow. The large derivative supplied by the integral lies at some softened parameter, not necessarily at the critical endpoint.

## 3. Critical contact keeps both partition ratios

Let `nu_R` be the critical collision-component vertex-set law for those same four sources, and `N_R(K)=|K intersect V(W_R)|`. Write
\[
\kappa(s)=-\log(1-s/\beta_c),\qquad A_c=6\beta_c\coth\beta_c.
\]
The peer contact theorem gives
\[
E_{\nu_R}e^{-A_c\kappa(s)N_R}\le Q_R(s)/Q_R(0). \tag{SH3}
\]

In a finite free graph, complete-component factorization writes `Q_J=sum_K a_J(K) Z_J(G minus K)^2/Z_J(G)^2`. Intrinsic activities include both currents, their connected union, all four independent marked-source weights, and the factor two. Softening multiplies each intrinsic record by `exp(-kappa T_R)`. The complement/full ratio of partition changes is at least one: its logarithmic derivative along softening is twice the full-minus-complement edge correlation sum, nonnegative by domain GKS. Dropping this ratio has the lower-bound direction in SH3.

Conditional on the source tuple, active union edges and both edge parities, current magnitudes factor over edges. An active even/even or odd/odd pair has partition weight `sinh(beta)^2` and total mean `2 beta coth(beta)`. Mixed parity has mean `beta(coth(beta)+tanh(beta))`, no larger. There are at most `3N_R` induced window edges. Jensen therefore bounds the intrinsic Laplace transform below by the exponential in SH3. Only after removing multiplicities is fixed-`R` total-variation convergence of the vertex-set law used; no infinite colored-current record is constructed.

At the staircase,
\[
\nu_R\!\left(N_R\le\frac{2\log R}{A_c\kappa_R}\right)\le C R^{-2},\qquad
E_{\nu_R}N_R\ge\frac{4\log R-\log C}{A_c\kappa_R}. \tag{SH4}
\]
Independent site clocks in this fixed compact source-excluding window have avoidance transform SH3. At rate `A_c kappa_R/log R`, concavity gives limiting Laplace upper bound `exp(-4t)` for each fixed positive `t`. These are deficit-normalized occupation/clearing statements. No comparison of `log R/kappa_R` with `R`, no endpoint Riesz-energy bound, and no lower bound on `Q_R(0)` at its prescribed continuum normalization follow.

## 4. Coordinate-dependent finite extension and its response direction

The same calculation proves a useful finite extension without a uniform edge coupling. Let `J_e>=0` be a finite free zero-field ferromagnetic pair model, keep four nonnegative source weights fixed, and assume `Q_J>0`. On a finite changed edge set `W`, require `J_e>0` and `0<=h_e<J_e`. Let `J'=J-h` there and unchanged elsewhere. Define
\[
\kappa_e=-\log(1-h_e/J_e),\qquad
v_z=\sum_{\substack{e\in W\\e\ni z}}J_e\coth J_e\,\kappa_e.
\]
Then the original `J` collision-component law satisfies
\[
\boxed{\quad
Q_{J'}/Q_J
\ge E_{\nu_J}\exp\!\left[-\sum_{\substack{e\in W\\e\subset K}}2J_e\coth J_e\,\kappa_e\right]
\ge E_{\nu_J}\exp\!\left[-\sum_{z\in K}v_z\right].\quad} \tag{SH5}
\]

Indeed the partition quotient is again at least one along `J-th`: its derivative is `2 sum_e h_e (G_full(e)-1_(e in complement)G_complement(e))>=0`. Intrinsic weights change by `exp(-sum_e kappa_e T_e)`. The same parity calculation with the actual `J_e` gives `E_int T_e<=2J_e coth J_e` for every induced active edge, uniformly in the remaining finite record. Jensen yields the first bound. Each internal edge is counted twice in `sum_(z in K) v_z`; edges with exactly one endpoint in `K` only add a nonnegative amount. This gives the second bound. The four source sums are only positive mixing and do not alter the constants. SH3 is the degree-six uniform-coupling specialization.

For `h_e=t a_e`, with nonnegative `a_e` supported on positive-coupling edges, differentiate SH5 at `t=0`. Both sides equal one at zero, so the derivative inequality is in the following direction:
\[
\boxed{\quad
0\le\sum_{e\in W}a_e\partial_{J_e}\log Q_J
\le E_{\nu_J}\sum_{\substack{e\in W\\e\subset K}}2a_e\coth J_e.
\quad} \tag{SH6}
\]
All quantities are finite and the vertex law has finite support here. The lower bound uses the independent fourth-clock theorem; the upper bound follows because the derivative of the ratio is minus the response. For unit-rate softening `a_e=1` on the uniform critical nearest-neighbor window, this bound is at most `6 coth(beta_c) E_nu N_R`. Thus a lower occupation bound does not become a lower endpoint-response bound by differentiating this comparison. It controls the opposite direction. SH5–SH6 extend to a fixed finite local window of the unique critical state for the four fixed profiles of section 2, by their already established fixed-source component-set passage. No arbitrary infinite-graph collision law or growing-window interchange is asserted.

## 5. Exact critical endpoint transport retains the vacuum cost

For a finite edge window, set `t_e=tanh J_e` and cool its tangents by `t_e -> z t_e`. The peer endpoint author proves
\[
Q(J(z))=P(z)/H(z)^2,
\]
where `P,H` have nonnegative coefficients of degrees at most `2|W|,|W|`. `H` is the deleted-spin expectation of `product_(e in W)(1+z t_e sigma_e)`. Its positivity is GKS. The numerator uses the deleted two-replica clock identity `1+2 z t_e cos(theta_u-theta_v)+z^2 t_e^2 cos(2theta_u-2theta_v)`; positive cosine-character products give coefficient positivity while retaining all four independently summed sources.

Normalize coefficients at `z=1` to laws `Y,X`. Put `z=exp(-tau)`, `L(tau)=log(Q_0/Q_tau)`, `B_W(tau)=log E exp[-tau(X-EX)]` and `B_P(tau)=log E exp[-tau(Y-EY)]`. The exact identity is
\[
L(\tau)=\tau d_W+2B_W(\tau)-B_P(\tau),\qquad
d_W=\sum_{e\in W}\frac{t_e}{1-t_e^2}\partial_{J_e}\log Q_J. \tag{SH7}
\]
Both centered transforms are nonnegative. Each is the relative entropy of its original coefficient law with respect to the cooled law, in that order. Hence `d_W>=(L-2B_W)_+/tau`. No source-probability factor appears, but the vacuum term remains.

For subset indicators under the positive coefficient law, `p_e=a_e(G_e-t_e)` and, for distinct edges, `Cov(I_e,I_f)=a_e a_f Cov(sigma_e,sigma_f)`, where here `a_e=t_e/(1-t_e^2)`. Thus
\[
\operatorname{Var}(X_u)=\sum_e p_e(u)(1-p_e(u))+
\sum_{e\ne f}a_e(u)a_f(u)\operatorname{Cov}_{J(e^{-u})}(\sigma_e,\sigma_f).
\]
The second sum is ordered. The coefficient-one signed energy comparison applied to positive weakened couplings and the critical infrared envelope bound it by a distance-`-2` edge sum. For a shell of volume `O(R^3)` and diameter `O(R)`, this yields
\[
B_{W_R}(\tau)=\int_0^\tau(\tau-u)\operatorname{Var}(X_u)\,du
\le C R^4\tau^2/2. \tag{SH8}
\]

Cooling to `beta_c-s` uses `tau(s)=log[tanh beta_c/tanh(beta_c-s)]`, different from the multiplicity parameter `kappa(s)`. With `a_c=sinh beta_c cosh beta_c`, the critical response obeys
\[
\frac{\sum_{e\in W_R}\partial_{J_e}Q_R(0)}{Q_R(0)}
\ge\frac{[\log(Q_R(0)/Q_R(s))-2B_{W_R}(\tau(s))]_+}{a_c\tau(s)}. \tag{SH9}
\]
Inserting just the guaranteed staircase loss and the `C R^4 tau_R^2` allowance gives a zero certificate eventually. The cap `n_R<=R` forces `s_R>=beta_c/(2R)` and `tau_R>=beta_c/(2a_cR)`, so that chosen allowance is at least a positive multiple of `R^2`, exceeding the guaranteed `4 log R-log C`. This does not show the exact cost is large or upper-bound the actual response. A different scale or a sharper cost remains possible.

The finite four-cycle with one fixed source leaf at each vertex has `Q(t)=8c t^4/(1+t^4)^2`. Here `H(z)=1+t_0^4 z^4`, `P(z)=8c t_0^4 z^4`, so `Y` is constant and SH7 is an equality with `B_P=0`. The logarithmic cooling curvature is `-32p_tau(1-p_tau)<0`. It prevents deleting or universally reducing the coefficient two in front of `B_W`, and prevents importing complete monotonicity from the different vacuum-clearing transform. The tree and three-edge-square-path calibrations in the full author/review also give both signs of physical-coupling and logarithmic curvature; no universal curvature sign was used.

## 6. Consequence for the original active question

This intake makes a concrete original-law geometric response available: a compact window excluding every source has critical collision contact with SH3–SH4 lower tails. It also identifies the exact obstacle to transporting thermal loss to the critical endpoint. SH6 independently confirms that occupation alone has the wrong derivative direction for the desired response lower bound.

The ordinary-fold `Gamma` uses a common allocation past and two completions with its inverse record-mass factor. The present collision-set law and its thermal coefficient laws are different experiments. No map preserving those conditional laws or a positive `Gamma` lower bound has been proved. The native odd-component capacity criterion also uses a different component law and requires an endpoint energy bound, neither supplied by SH4.

Even a positive relative critical response in SH9 would still need an argument relating it to a nonzero original normalized fourth amplitude. All five original obligations remain open. This is a bounded source adoption and finite extension with explicit missing estimates; it is not a new solution of the conformal-limit problem.
