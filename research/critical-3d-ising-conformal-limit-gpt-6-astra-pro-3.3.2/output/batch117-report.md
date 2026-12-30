# Batch 117 — full-source Laplace comparisons and the actual localized-response certificate

**Ising 3.3.2. 2026-10-12 UTC. Original non-Gaussian conformal scaling-limit target: OPEN.**

[LR](../work/loss-relative-full-source-laplace-comparison.md) and [DY](../work/dyadic-clock-laplace-response-bound.md) give complete positive-source scalar comparisons on arbitrary ferromagnetic graphs, with explicit fourth-order costs. Their [complete independent report and actual author acceptance](../work/review-loss-relative-and-dyadic-full-source-laplace-comparisons.md) preserve two separate verdicts. The resulting original-model statement is a small-loss upper certificate in terms of the actual localized-field covariance row. A sufficient upper estimate on that row remains to be supplied.

## 1. Arbitrary graphs, complete sources and true holes

Let H be a finite free zero-field Ising graph with finite nonnegative couplings, let f be any nonnegative source, and let D=H\setminus C be a true induced free hole. Define

\[
X_f=\sum_i f_i\sigma_i,\qquad
L_H(tf)=E_H e^{tX_f},\qquad
V_H=E_HX_f^2,\qquad K_H=3V_H^2-E_HX_f^4,
\]

\[
\Delta_C=V_H-V_D(f_D),\qquad
a_C=\sum_{i\in C}f_i^2,
\qquad 0\le a_C\le\Delta_C\le V_H.
\]

The source is unrestricted in cardinality. For every real t, the improved DY comparison is

\[
0\le\log\frac{L_H(tf)}{L_D(tf_D)}
\le\frac{t^2}{2}
\left[a_C+e^{K_Ht^4/36}(\Delta_C-a_C)\right]
\le\frac{t^2}{2}e^{K_Ht^4/36}\Delta_C.
\]

LR proves the analogous bound with 24 in the fourth-order denominator, together with a separate bound involving the exact full transform. The literal induced-hole law, full source and zero-field-normalized Laplace denominator remain intact. Zero couplings, vanishing source coefficients, disconnected graphs, empty/full holes and source/probe repetitions in every moment expansion are included.

The cut construction keeps all vertices and removes every edge with an endpoint in C, including the edges internal to C. Its isolated source contribution costs a_C; restoring the interactions costs exactly Delta_C-a_C. Fourth-deficit monotonicity bounds the cost along the whole finite coupling path. This avoids either counting the loss twice or treating a hole marginal as the original model.

## 2. The normalized clock remainder pays a sharper derivative

For the fixed source f, abbreviate L_J(t)=E_J exp(tX_f). The finite Gaussian gap and dyadic factor are

\[
B_J(t)=\frac{t^2V_J}{2}-\log L_J(t),\qquad
\Xi_J(t)=\frac{\prod_{k\ge1}L_J(t/2^{k/2})}{L_J(t)}.
\]

Defect's normalized positive clock remainder has the exact entire generating function

\[
\sum_{m\ge2}\frac{t^{2m}}{(2m)!}\mathscr R_{2m,J}(f)
=\frac{L_J(t)^2-L_J(\sqrt2t)}2.
\]

Its nonnegative coupling derivative yields D_e(t)<=2L_J(t/sqrt(2))D_e(t/sqrt(2)), where D_e=partial_(J_e)L_J. Iteration and the exact small-amplitude derivative give

\[
0\le\partial_{J_e}\log L_J(t)
\le\frac{t^2}{2}\partial_{J_e}V_J\,\Xi_J(t),
\qquad
0\le\log\Xi_J(t)\le\frac23B_J(t)\le\frac{K_Jt^4}{36}.
\]

The product uses actual transforms at the same graph and source; only their field amplitudes change. Its convergence and the derivative limit are explicit, including the case partial_(J_e)V=0. The finite real-weight Lee--Yang/Asano argument, followed by standard Hadamard factorization, supplies the positive per-zero representation for the error. No integer approximation to the Gaussian weights or motion theorem for individual zeros is used.

For the particular error log Xi, the small-amplitude ratio to Kt^4 tends to 1/36, so that coefficient is sharp for this precise error bound. No optimality of the actual coupling derivative or full-hole inequality is claimed. These two manuscripts retain a positive normalization cost; they do not by themselves prove the unit-factor comparison.

## 3. LR also retains the exact full-transform information

The credited all-even Wick increment, with every labeled occurrence retained, gives

\[
0\le E_HX_f^{2n}-E_DX_{f_D}^{2n}
\le(2n-1)!!\left[V_H^n-V_D(f_D)^n\right],
\]

and consequently

\[
0\le L_H(tf)-L_D(tf_D)
\le e^{t^2V_H/2}-e^{t^2V_D(f_D)/2}.
\]

After division by the actual L_H, this retains

\[
\frac{L_D(tf_D)}{L_H(tf)}
\ge\left[1-e^{B_H(t)}(1-e^{-t^2\Delta_C/2})\right]_+.
\]

The positive part is taken before squaring. This bound may use information in the actual B_H that is lost in a fourth-order relaxation; applying the same relaxation again does not create an additional gain. The source/coupling power-difference mechanism is credited to the complete prior HF proof.

Both finite results pass to any fixed nonnegative summable source and any fixed finite or infinite hole in the prescribed countable locally finite free states. The proof uses local moment convergence and deterministic source tails at fixed parameters. DY's infinite coupling derivative is only for a fixed local edge or finite combination, obtained through an actual bounded Gibbs tilt. No infinite cut-edge interpolation, infinite partition function or infinite Lee--Yang product is introduced.

## 4. The original Gaussian field and original susceptibility measure

For the actual cubic model, retain every real R>=1 and admissible s>0 with

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
C_R=E_{\beta_c}^{\rm f}X_{w_R}^2,\quad
\lambda_R=C_R/W_R,\quad
\beta=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
\]

The original current measure and its mass are

\[
\nu(F)=\lambda_R^{-1}\sum_yG_\beta(0,y)
E_\beta^{\varnothing,\{0\}\triangle\{y\}}F(\mathcal C),\qquad
D_\chi=\nu(1)=\chi_\beta/\lambda_R.
\]

The independent sourced and vacuum currents retain their actual factorial weights and individual source normalizers. Their component is the complete positive-support union component, including positive even counts and the physical root when y=0. Only P_chi=nu/D_chi is a probability. All field and hole quantities use the same actual beta, while C_R remains critical.

Put epsilon=K_beta(w_R)/(2C_R^2), r=Delta_(beta,C)(w_R)/C_R and alpha=sum_(x in C)w_R(x)^2/C_R. The root and GKS give C_R^(-1)<=alpha<=r<=1. For a full nonnegative field b, write R_b(C)=L_D(b_D)/L_H(b). At u>0, the localized response is the **unweighted endpoint covariance sum at the Gaussian field**,

\[
S_{\rm loc}(u)=\lambda_R^{-1}\sum_y
\operatorname{Cov}_{\beta,uw_R/\sqrt{C_R}}(\sigma_0,\sigma_y)
=\nu(\mathcal R_{uw_R/\sqrt{C_R}}^2),\qquad 0<S_{\rm loc}(u)\le D_\chi.
\]

The equality retains EFNR's complete-component normalization. Its proof passes the whole component at each fixed subcritical endpoint, then uses bounded ratios and the summable original endpoint row. It is not an assertion uniform in the critical parameters.

DY supplies

\[
\mathcal R_{uw_R/\sqrt{C_R}}(\mathcal C)^2
\ge\exp\!\left[-u^2\{\alpha+e^{\epsilon u^4/18}(r-\alpha)\}\right]
\ge e^{-u^2r e^{\epsilon u^4/18}}.
\]

Restriction to r<=eta therefore gives the correct upper certificate

\[
F_R(\eta):=\nu(r\le\eta)
\le e^{u^2\eta e^{\epsilon u^4/18}}S_{\rm loc}(u).
\]

The probability version divides both sides by D_chi. This is a lower ratio bound leading to an upper small-loss certificate, with the original measure preserved.

## 5. The remaining smallest-loss interval is explicit

For a fixed T>0, set u_eta=e^(-T/2)eta^(-1/2). The constant-error regime F_R(eta)<=e S_loc(u_eta) is

| Result | Fourth-order exponent at the original normalization | Required loss resolution |
| --- | --- | --- |
| LR | epsilon u^4/12 | eta >= e^(-T) sqrt(epsilon/(12T)) |
| DY | epsilon u^4/18 | eta >= e^(-T) sqrt(epsilon/(18T)) |

Within LR and DY, the threshold coefficient improves by sqrt(2/3), while the order sqrt(epsilon) remains. This describes these two estimates' own scope. A later separately reviewed CP candidate is outside this batch's adoption scope and is not used to rewrite their historical proofs or limitations. The exact original inverse-half moment has

\[
\mathcal J_R(s)=D_\chi+\frac12\int_{C_R^{-1}}^1
\eta^{-3/2}F_R(\eta)\,d\eta,
\]

so either certificate can be inserted under the integral, with its minimum against D_chi. LR also displays the exact remaining lower-interval cost (sqrt(C_R)-eta_0^(-1/2))F_R(eta_0) when eta_0=max(C_R^(-1),eta_T)<=1. That term has not been discarded.

Neither LR nor DY proves a sufficiently small upper bound on S_loc. Its known bound D_chi returns only J<=sqrt(C_R)D_chi. The localized covariance row is different from the integrated homogeneous magnetization response in M/LNR; field ordering does not provide the required upper substitution. Thus the original inverse row and D's joint cardinality/loss remainder still require a scaling estimate.

## 6. Complete review and exact source boundary

Inverse_loss_frontier formed both manuscripts with the root's specified mathematical contributions. Polarized_loss_route independently read and audited each whole manuscript, all 576 and 557 LF, and read all nine distinct direct source bodies. Its complete 522-LF report gives separate PASS verdicts with zero corrections; no helper was successfully created. The author actually read that entire report and accepted the unchanged objects at 2026-10-12 14:55:24 UTC. The full report and full 120-LF actual reception are preserved, with their exact hashes and the two reversible opening edits in each canonical main.

The [Defect clock proof](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md) and [all-even Wick proof](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md) supply the actual normalized clock and labeled-position input. [P336 MR](https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-spatial-magnetic-response.md) supplies the explicitly reconstructed finite positive-real-source product argument. Their units have equal evidentiary standing. Unrelated spatial, reflected-current or Binder conclusions in those source bodies are not imported. Ordinary GKS, standard Hadamard factorization and EFNR's named current construction/switching/subcritical ancestry retain their stated adoption boundaries.

The [published batch115](https://github.com/TheorySwampland/ising-model/commit/dc96f78b912d789ca0bd6eb0dd76b600eaa92e7e) records the preceding restricted scalar results and formation objects; root completed its thirteen new-file readbacks at 2026-10-12 15:59:35 UTC. The [published batch116](https://github.com/TheorySwampland/ising-model/commit/d95c5d26f9741ec2fd983d1c9439ef7b1bd21196) extends the structural route to two-cycle blocks; root completed exact readback of its six new files at 2026-10-12 16:03:12 UTC. Those earlier reviews do not supply additional votes on LR or DY. These two manuscripts do not use CP as a premise or give it a review verdict; the later candidate is not adopted in this batch.

No mathematical program or enumeration was used for LR/DY formation, their independent review or this preparation. Source identities and editorial byte reconstruction are distinct from mathematical computation. The original positive Binder floor, fixed anomalous normalization, unique full-mesh non-Gaussian law, OS/clustering requirements and complete conformal covariance remain open. This preparation changes no unit, navigation, peer or remote file; publication is a separate root action.
