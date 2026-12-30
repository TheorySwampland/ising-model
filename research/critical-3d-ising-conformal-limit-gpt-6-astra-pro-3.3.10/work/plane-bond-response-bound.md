# Local plane pair probes have a vanishing normalized covariance response

Unit Ising 3.3.10, batch 16. Author: `/root/survey_recent`; `/root` contributed the finite-range pair extension and its block-residual proof mechanism after receiving the NN draft. Date: 2026-10-12 UTC. Read baseline: `caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c`. **Accepted [independent noncontributor review](../msg/batch16-plane-bond-review.md), with author readback. Only this status clause changed after the reviewed v2 mathematical freeze; exact identities are in the [batch scope](../msg/review-batch16-scope.md). Original full problem OPEN.**

## 1. The concrete result

This note pays an upper bound for an actual reflected four-source cylinder response. It covers every finite signed linear combination of plane spin pairs of fixed microscopic range in a fixed physical patch, with its actual variance in the denominator. This includes the original tangential tracefree quadratic tensor stencils. At the target pure power the bound tends to zero without a Gaussian-field assumption. Under the separately stated actual half-space conditional-product identification, this is precisely peer CC's conditional-covariance response; that local quadratic witness class cannot pay CC's positive macroscopic target. The cylinder estimate itself requires no infinite conditional-Markov input. It does not control a finite nonlinear plane tilt, a growing-range plane observable, or the original three-dimensional signed retained SCT stress.

Use exactly the original zero-field unit-NN critical free state `mu` on `Z^3`, coupling `beta = beta_c`, plane `P = {0} x Z^2`, and reflection `theta(x_1,x_2,x_3) = (-x_1,x_2,x_3)`. Write `B` for the complete microscopic plane sigma-field and `pi` for its actual marginal. At any fixed mesh let

\[
U=\sum_x u_x\sigma_x,\qquad V=\sum_x v_x\sigma_x,
\qquad A_{UV}=\tfrac12(U-\theta U)(V-\theta V),
\tag{LP1}
\]

with finite real sources strictly above the plane. Set

\[
F_U(i)=\sum_x|u_x|G(x,i),\qquad
F_V(i)=\sum_x|v_x|G(x,i),\qquad
T_e=2\{F_U(i)F_V(j)+F_U(j)F_V(i)\},
\quad e=\{i,j\}\subset P.
\tag{LP2}
\]

Fix an integer `r>=1`. Let `E` be any finite set of distinct unordered pairs of different plane sites with `0 < ||i-j||_infinity <= r`. Aggregate duplicate pairs first and remove diagonal pairs, which are constants. Let

\[
W_\alpha=\sum_{e=\{i,j\}\in E}\alpha_e\sigma_i\sigma_j,
\qquad \alpha_e\in\mathbb R.
\tag{LP3}
\]

The exact original-model bounds are

\[
\boxed{\quad
\operatorname{Var}_\pi(W_\alpha)
\ge\frac{e^{-24\beta_c}}{K_r}\sum_{e\in E}\alpha_e^2,
\qquad
\frac{|\operatorname{Cov}_\mu(A_{UV},W_\alpha)|}
{\sqrt{\operatorname{Var}_\pi W_\alpha}}
\le \sqrt{K_r}\,e^{12\beta_c}
       \left(\sum_{e\in E}T_e^2\right)^{1/2}.
\quad}
\tag{LP4}
\]

Here `K_r = 10[(2r+1)^2-1]` is one explicit coloring bound. The ratio is used only when the aggregated `alpha` is nonzero. Its denominator is then strictly positive by the first bound. Coefficients may depend on the mesh and may have arbitrary signs and magnitudes; the range `r` is fixed. For nonnegative upper source coefficients, the factor 2 in `T_e` can be removed, using peer CC's actual reflection sign. No signed-source matrix order is asserted.

Now impose exactly GG's sampled M0 on the original mesh set `A`,

\[
X_a(f)=b_a\sum_xf(ax)\sigma_x,
\qquad
\sup_{a\in\mathcal A}\mu X_a(\rho_0)^2\le\mathfrak M,
\qquad q_a=a^3/|b_a|,
\tag{LP5}
\]

with the same platform bump and MMS scope as GG2/GG10. Take fixed real `f,g` in `C_c^infinity({x_1>0})`, separated from the plane by `eta>0`, and put `U_a=X_a(f)`, `V_a=X_a(g)`. If the endpoints of `E_a` lie in one fixed bounded physical plane patch `Q` and have the same fixed microscopic range `r`, then for every nonzero aggregated real coefficient vector

\[
\boxed{\quad
\frac{|\operatorname{Cov}_\mu(A_{U_aV_a},W_{\alpha_a})|}
{\sqrt{\operatorname{Var}_\pi W_{\alpha_a}}}
\le C_{f,g,Q,r,\eta,\beta_c}\,\mathfrak M^2\,
              \frac{q_a^2}{a}.
\quad}
\tag{LP6}
\]

This is uniform over all those finite edge sets and coefficients. For the target normalization `b_a = c a^(3-Delta)` with fixed `c>0`, `1/2<Delta<1`, it gives

\[
\frac{|\operatorname{Cov}_\mu(A_{U_aV_a},W_{\alpha_a})|}
{\sqrt{\operatorname{Var}_\pi W_{\alpha_a}}}
=O(a^{2\Delta-1})\longrightarrow0
\quad(a\downarrow0,\ a\in\mathcal A).
\tag{LP7}
\]

Neither H2, covariance convergence, a Gaussian branch, nor a non-Gaussian lower amplitude is assumed. Sampled M0 is not extended to unobserved meshes. If M0 holds on all sufficiently small real meshes, the same proof gives the all-real conclusion. If the separately credited reflection-conditional-product theorem is adopted, then `E(A_UV|B)=v_UV=Cov(U,V|B)` and each numerator above also equals `|Cov_pi(v_UV,W_alpha)|`.

## 2. The actual mixed response and its two-point upper bound

Since `W=sigma_i sigma_j` is fixed by reflection, expanding the actual cylinder and using reflection invariance gives `Cov(A_UV,W)=Cov(UV,W)-Cov(U theta V,W)`. All one-point means vanish. The disconnected cross pairings in the fourth-cumulant expansion cancel because the two plane sites are fixed by reflection. Thus, for real signed `u,v`, directly in the prescribed state,

\[
\operatorname{Cov}_\mu(A_{UV},\sigma_i\sigma_j)
=\kappa_4(U,V,\sigma_i,\sigma_j)
 -\kappa_4(U,\theta V,\sigma_i,\sigma_j).
\tag{LP8}
\]

No conditional kernel is used for LP8. For the conditional interpretation only, the actual half-space theorem used in peer CC14--16/PK10 says the open halves are reflection-conditionally-independent given the full microscopic plane. Expanding the conditional expectation of `A_UV` then gives `E(A_UV|B)=E(UV|B)-E(U|B)E(V|B)=v_UV`. Consequently its covariance with plane-measurable `W` agrees with `Cov_pi(v_UV,W)`. That identification does not import PK's Gaussian rigidity or H2 assumptions; its original IF/LS ancestry has not been newly audited by this author.

For any four individual physical labels, including repetitions, the zero-field fourth-Ursell sign and GKS give

\[
0\le D_4(x,y,i,j)
\le G(x,i)G(y,j)+G(x,j)G(y,i).
\tag{LP9}
\]

Indeed GKS gives `mu(sigma_x sigma_y sigma_i sigma_j) >= G(x,y)G(i,j)`, and subtracting this pairing from the definition of `D_4` gives the upper bound. The all-label sign is the owned GG3/GG7 input. Since `kappa_4=-D_4`, LP8, the triangle inequality, and `G(theta y,i)=G(y,i)` for `i` on the plane imply

\[
|\operatorname{Cov}_\mu(A_{UV},\sigma_i\sigma_j)|\le T_e.
\tag{LP10}
\]

For nonnegative upper coefficients, peer CC proves `D_4(U,V,i,j) >= D_4(U,theta V,i,j) >= 0`; hence only the first deficit is needed and `T_e/2` suffices. For arbitrary signed bond coefficients, linearity and Cauchy--Schwarz give

\[
|\operatorname{Cov}_\mu(A_{UV},W_\alpha)|
\le\sum_e|\alpha_e|T_e
\le\left(\sum_e\alpha_e^2\right)^{1/2}
       \left(\sum_eT_e^2\right)^{1/2}.
\tag{LP11}
\]

No cancellation is assumed in the last upper bound. A lower bound for the actual variance, proved next, is what makes LP11 useful for every signed choice.

## 3. A uniform variance lower bound for signed local pair sums

Put `d_r=(2r+1)^2-1`, an upper bound for the number of allowed partners of one plane site. Say that two pair blocks conflict if some endpoint of one is equal or NN-adjacent to some endpoint of the other. The two closed plane NN neighborhoods of a pair's endpoints have at most 10 vertices. There are at most `10 d_r` pairs with an endpoint in this union, including the given pair itself. Thus the finite conflict graph has degree at most `K_r-1`, and the elementary greedy algorithm colors it with `K_r=10 d_r` classes. Within a class the two-site blocks are disjoint and no physical NN edge joins different blocks. A selected pair need not itself be a physical interaction edge.

Choose a class `M` with `sum_(e in M) alpha_e^2 >= K_r^-1 sum_(e in E) alpha_e^2`. Condition the original infinite DLR state on all spins outside the endpoints of `M`. Given this exterior, the selected two-site blocks are independent. A block has conditional law

\[
P_e^\xi(s,t)=Z_{e,\xi}^{-1}
  e^{J_e st+h_1s+h_2t},
\qquad J_e=\beta_c\mathbf1_{\{i\sim j\}}.
\tag{LP12}
\]

If `J_e=beta_c`, each `|h_k|<=5 beta_c` and the absolute exponent is at most `11 beta_c`. If `J_e=0`, each `|h_k|<=6 beta_c` and the bound is `12 beta_c`. Consequently every one of the four configurations has probability at least `e^(-24 beta_c)/4`.

In this conditional two-spin Hilbert space let

\[
R_e(s,t)=st-\operatorname{Proj}_{\operatorname{span}\{1,s,t\}}(st).
\tag{LP13}
\]

The projection is well-defined by full support. `R_e` is orthogonal to each of `1,s,t`, and `E^xi(st R_e)=||R_e||_(2,xi)^2`. For every real `b,c,d`, orthogonality of the four Walsh characters under counting measure gives

\[
\sum_{s,t=\pm1}(st-bs-ct-d)^2
=4(1+b^2+c^2+d^2)\ge4.
\tag{LP14}
\]

Take the infimum under the conditional probabilities and use their lower bound. This gives `||R_e||_(2,xi)^2 >= e^(-24 beta_c)`. Residuals from different selected blocks are centered and orthogonal because the blocks are conditionally independent.

The full observable `W_alpha` may contain other nonphysical pair terms connecting different selected blocks; these terms are retained. Their projection onto any individual `R_e` vanishes: they are linear in each block they meet, and `R_e` is orthogonal to that linear factor. A term with one selected and one exterior endpoint is also linear and vanishes. The only pair with both endpoints in one selected block is its aggregated pair `e`. Therefore `E^xi(W_alpha R_e)=alpha_e ||R_e||_(2,xi)^2`. The sum of the orthogonal projections of `W_alpha-E^xi W_alpha` onto these residuals has squared norm `sum_(e in M) alpha_e^2 ||R_e||_(2,xi)^2`. Bessel's inequality gives

\[
\operatorname{Var}(W_\alpha\mid\xi)
\ge\sum_{e\in M}\alpha_e^2\|R_e\|_{2,\xi}^2
\ge e^{-24\beta_c}\sum_{e\in M}\alpha_e^2.
\tag{LP15}
\]

Total variance proves the first part of LP4. This is a finite DLR computation inside the actual infinite state, so it needs no increasing-volume passage, no mixing rate and no conditional uniqueness. Since `W_alpha` is plane-measurable, its variance under `mu` equals its variance under `pi`. Combining with LP11 proves the second part of LP4.

CC41 already proves a lower variance/likelihood cost for a uniform NN induced matching. The original author derivation extended it to all signed NN bond sums. Root then supplied the finite-range extension via local orthogonal residuals, which preserves cross-block pair terms correctly; LP12--15 give that proof in full. For the NN-only class an 18-color orientation/modulo-3 construction and direct two-spin Walsh bound improve the lower constant to `e^(-22 beta_c)/18`; no sharper constant is needed below.

## 4. Same-mesh source influence and the scale conclusion

For `ax` in the fixed upper source support and `ai` on the plane, physical separation is at least `eta`. The exact same-mesh GG10 argument gives

\[
G(x,i)\le C_\eta\mathfrak M a^6/b_a^2.
\tag{LP16}
\]

This does not require `i` and `x` to be reflected copies of two sites in the same cap: GG10's proof uses only their displacement and its lower distance. Its original platform pair counting pays the susceptibility bound on the actual mesh, and MMS bounds a point at this distance by the corresponding axis value. Translation invariance of the original state is unchanged.

The fixed compact sources have `sum_x |f(ax)| <= C_f a^-3`. Therefore

\[
\sup_{i\in P}F_{U_a}(i)\le C_{f,\eta}\mathfrak M q_a,
\qquad
\sup_{i\in P}F_{V_a}(i)\le C_{g,\eta}\mathfrak M q_a,
\qquad T_e\le C\mathfrak M^2q_a^2.
\tag{LP17}
\]

A bounded physical plane patch has at most `C_Q a^-2` lattice sites, each with at most `d_r` allowed partners. Thus its number of pairs is at most `C_(Q,r) a^-2`, irrespective of the chosen subset, and `(sum_e T_e^2)^(1/2) <= C M^2 q_a^2/a`. LP4 proves LP6. Substitution of the target fixed power proves LP7. All source sums and the pair set are finite at every fixed mesh; no random stopping or interchange with an unproved field limit occurs.

After adopting the conditional-product interpretation, the nonnegative sources/coefficients of CC24 have their original finite-reveal lower sum divided by `sqrt(Var W_alpha)` bounded above by LP6 as well. Hence those fixed-range plane-pair choices cannot yield the positive normalized lower bound CC26 at the target exponent. Arbitrary overall rescaling or centering of `W_alpha` cannot change this conclusion.

The actual CS4 tangential tensors belong to this class. On the plane, `Q^0_22(x)-Q^0_33(x)` is the difference of the pairs `{x-e_3,x+e_3}` and `{x-e_2,x+e_2}`, times `beta_c/2`; its constants cancel. The actual centered off-diagonal `Q^0_23(x+(e_2+e_3)/2)` is `beta_c/2` times the difference of `{x+e_2,x+e_3}` and `{x,x+e_2+e_3}`. Every endpoint stays on the plane; range `r=2` suffices. Any finite signed weighted combination, with its original midpoint evaluations retained, reduces to LP3 after pair aggregation. If all coefficients cancel the observable is constant and its response is zero; otherwise LP6 calibrates it by its strictly positive actual variance. This identifies the original tangential spin-two channels without adding a continuum stress identification.

## 5. Scope, relation to the original Gram, and remaining direction

The response in LP8 is a difference of two actual four-point cumulant channels. It is therefore a genuine four-source non-Gaussian observable, not a Gaussian auxiliary replacement. LP7 nevertheless shows that fixed-range local quadratic versions of this observable vanish at the displayed scale whether the bulk field is Gaussian or not. A positive normalized response must use more than this fixed-patch local pair class, such as growing-range plane pairs, sufficiently growing geometry, or a different observable whose local variance cost and response have separately been paid.

This does not bound `Var(v_UV)` from above: a collection of vanishing normalized covariances need not exhaust its fluctuations. It does not identify its optimal plane predictor. The plane has two-dimensional volume `O(a^-2)`; the original CS33 stress lives in a three-dimensional cap and has its own source derivatives and retained projection. Neither that geometry nor its full signed Sobolev estimate is replaced here. No lower bound for GG14's actual separated-window Gram discrepancy follows from LP7, and no conclusion about original `nu_a` history loss is drawn.

Original M0, the target pure-power choice, full-real-mesh field/moment convergence and uniqueness, positive non-Gaussian amplitude, complete OS/clustering, smooth separated kernels and full Möbius/SCT covariance remain unproved. The theorem is a quantitative obstruction to one concrete candidate witness class.

## 6. Source and formation scope

* Owned [GG](gaussian-gram-response.md), full current manuscript personally read: original model, M0 and sampled MMS estimate GG10; complete-label fourth deficit and arbitrary-pair GKS proof GG3/GG7; original distinct-pair Gram and its scope. Owned [CS](cubic-stress-response.md), lines 56--148 personally read, including the exact original CS4 stencils and its geometry/source scope. No new independent certification of their ancestors is claimed.
* Peer [CC](https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/conditional-cumulant.md), full body personally read: positive-source cylinder sign CC12, conditional interpretation CC14--16, finite reveal inequality CC24/26, and induced-matching variance cost CC41. The general signed result LP4 does not assume the stronger unproved signed-source Loewner order. Its cylinder proof also does not require the conditional-product ancestor; that theorem is needed only for the explicitly separated interpretation.
* Peer PK was retrieved and its sections 1--6 personally read as an alternative Gaussian-rigidity lead. No Hardy/Cramer or PK Gaussian hypothesis is needed in this proof. A web search for a signed covariance-order theorem yielded no adopted result.

Before forming LP4, one bounded exploratory script tested the proposed stronger signed response-matrix order on 13 uniform reflected NN geometries at five common couplings, followed by 500 nominal heterogeneous trials (larger geometries skipped). It found no negative direction. This is not a theorem, a sign certificate, an original critical calculation, or a premise of any LP formula. Exact rational arithmetic was used for a final quadratic test only if a negative numerical direction was found; none was. That scan is not promoted to an independent check of LP4. The proof above is analytic and uses no scan output. Root was informed of the original NN estimate after its derivation and subsequently supplied the finite-range extension, block-projection mechanism and cylinder-first presentation, which are mathematical contributions to this v2. Neither contributor can supply this manuscript's independent review.
