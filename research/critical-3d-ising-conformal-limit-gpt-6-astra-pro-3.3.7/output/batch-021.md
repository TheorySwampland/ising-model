# Batch021: quadratic-energy cost, conditional wired rate, and marked-source capacity

Unit **Ising3.3.7**; 2026-10-12 UTC; root / Lacia. **All three complete mathematical reviews and actual author acceptances are recorded. Remote publication is not pre-recorded. Original target OPEN.**

## 1. Starting point and exact target

This batch starts from actually published own020, commit [cfca31fec54b809cc01e42a511132955586356fa](https://github.com/TheorySwampland/ising-model/commit/cfca31fec54b809cc01e42a511132955586356fa), whose own-unit tree is `f5acb59e6b36f01760624026937e8068264bb2ca` with404 blobs. The publication receipt is [publication-020.md](../msg/publication-020.md). That starting identity is not asserted to be the future publication parent: remote main is moving, and the final overlay must preserve the latest peer trees.

The original task is the same conjunction in [input/problem.md](../input/problem.md): one fixed `c>0` and `Delta in (1/2,1)`, the same normalization `c a^(3-Delta)` along all positive real meshes, a common non-Gaussian random tempered-distribution limit, all required real Schwartz mixed moments, full scalar OS including clustering, smooth separated kernels, Riesz-normalized two-point function, and covariance under every finite-image Möbius transformation including special conformal transformations. Conditional second-moment hypotheses, a geometric measure limit, and an upper mixing estimate do not by themselves establish that conjunction.

The initial all-unit audit remains [remote-main-audit-015.md](../input/remote-main-audit-015.md). All units have equal standing. This batch adds a bounded report-level intake of unit3.3.6 at an immutable pin; it does not promote that report into a fresh independent proof review or alter any peer file.

## 2. FQE: what an unrestricted folded quadratic estimate would require

Main: [folded-quadratic-energy-interface.md](../work/folded-quadratic-energy-interface.md). Review: [review-folded-quadratic-energy-interface.md](../work/review-folded-quadratic-energy-interface.md). Author record: [folded-quadratic-energy-interface.md](../msg/folded-quadratic-energy-interface.md).

Let `q_x=(sigma_x-sigma_theta(x))/2` and `r_x=(sigma_x+sigma_theta(x))/2` in the same original physical configuration. FPO020 disproved constant-one domination for unrestricted real signed bilinear matrices. FQE identifies a stronger necessary interface for any proposed finite common constant `C`:

\[
 \mathcal U(C):\quad
 E[(q^THr)^2]\le C\,\operatorname{tr}(H^TK^qHK^r)
 \quad\hbox{for every finite upper support and every real }H.
\]

The right-hand expression is an independent-vector reference second moment with the two actual covariance matrices. It does not assert that the actual folded vectors are independent. At every site `q_x r_x=0` remains exact.

First fix an arbitrary finite original block, and then translate it to height `R` above the reflection plane. Original physical DLR and the already proved critical plus-magnetization limit make that block and its reflected block asymptotically independent. The block is held fixed before `R` tends to infinity. With `H=P+A`, `P=P^T`, `A=-A^T`, and original block covariance `G`, the exact independent-block limits are

\[
 \lim_R E[(q^THr)^2]
   =\frac18\operatorname{Var}_\mu(\sigma^TP\sigma)
       +\frac14\operatorname{tr}(A^TGAG),
\qquad
 \lim_R\operatorname{tr}(H^TK_R^qHK_R^r)
   =\frac14\bigl(\|P\|_G^2+\|A\|_G^2\bigr).
\]

Here `||H||_G^2=tr(H^T G H G)`. Original finite energy gives a support-independent positive lower bound on `G`, using the two lattice parity classes. Consequently `U(C)` forces `C>=1` and

\[
 \operatorname{Var}_\mu(\sigma^TP\sigma)
       \le 2C\operatorname{tr}(PGPG)
 \quad\hbox{for every real symmetric finite }P.
\]

The two conditions characterize the comparison in the independent-block limits only. They are not a converse theorem for the original finite-distance problem. Optimizing a signed diagonal on two adjacent sites improves the necessary constant to `(1+g^2)/(1-g^2)`, where `g` is the original nearest-neighbor correlation and `0<g<1`. A strict violation of that threshold transfers back to every sufficiently large finite integer height. This does not rule out all larger constants.

The energy consequence keeps the original coupling and critical state. A finite even-torus infrared inequality, followed by an exact zero-frequency cancellation for the edge-incidence matrix `B`, gives the unconditional gradient-covariance bound

\[
 0\preceq M_E=B^TGB\preceq K_{\rm IR}I.
\]

Only a fixed finite edge set is passed through the torus local limit. No subcritical Fourier-convergence theorem is extended to criticality. For an arbitrary real edge-weight vector `a`, apply the necessary symmetric quadratic bound to `P_a=B diag(a) B^T`. The Schur product inequality yields

\[
 \mathcal U(C)\ \Longrightarrow\quad
 \operatorname{Cov}_\mu((\sigma_x\sigma_y)_{e\in E})
      \preceq \frac C2(M_E\circ M_E)
      \preceq C K_{\rm IR}(1-g)I.
\]

In particular, the susceptibility of the original local energy `epsilon_x=sum_{j=1}^3 sigma_x sigma_(x+e_j)` would satisfy

\[
 \chi_\varepsilon
   :=\sum_{z\in\mathbb Z^3}\sum_{j,k=1}^3
     \operatorname{Cov}_\mu(\sigma_0\sigma_{e_j},
                            \sigma_z\sigma_{z+e_k})
   \le3C K_{\rm IR}(1-g)<\infty.
\]

GKS gives nonnegativity for all nine direction pairs. The proof first fixes a finite displacement truncation, then takes the source-box limit, and only then expands the truncation. It does not presume summability before that step. The usual entrywise Lebowitz bound pays `|P|` entrywise and a support-dependent operator-norm cost; that calculation does not supply the required uniform constant.

Thus FQE shows the energy fluctuation condition that a general signed quadratic shortcut would have to establish. It proves neither that condition nor its failure, and does not identify energy covariance with an unproved limit of boundary-dependent temperature derivatives. No `H2`, `E_Delta`, Gaussian branch, energy exponent or macro response floor is introduced as an unconditional theorem.

## 3. CWR: an explicitly conditional wired-boundary power

Main: [conditional-wired-boundary-rate.md](../work/conditional-wired-boundary-rate.md). Review: [review-conditional-wired-boundary-rate.md](../work/review-conditional-wired-boundary-rate.md). Author record: [conditional-wired-boundary-rate.md](../msg/conditional-wired-boundary-rate.md). The manuscript equations use the prefix CWB.

This is the original nearest-neighbor model. Each unordered edge has exponent coupling `beta`, `|J|=6`, and `u` denotes the dimensionless field coefficient in the exponent. The sole unproved model input is

\[
 E_\Delta:\quad G_{\beta_c}(x)\le C_E(1+|x|)^{-2\Delta},
 \qquad \tfrac12<\Delta<\tfrac34.
\]

With `chi(beta)=sum_x G_beta(x)` and `B(beta)=sum_x G_beta(x)^2`, the complete cutoff estimate is

\[
 B(\beta)\le C L^{3-4\Delta}+C L^{-2\Delta}\chi(\beta)
       \le C\chi(\beta)^{(3-4\Delta)/(3-2\Delta)}.
\]

Duminil-Copin--Tassion's known sharpness and finite-set criterion pay finite susceptibility below criticality and the divergent critical endpoint. The free-state endpoint is checked directly with disjoint lattice shells and a fixed-pair monotone temperature/free-exhaustion limit. AF's original Ising inequality, used only in the infinite homogeneous high-temperature finite-susceptibility regime, is

\[
 \chi'(\beta)\ge\frac{6\chi(\beta)^2}{1+12\beta B(\beta)}.
\]

Integrating the reciprocal power toward the divergent endpoint yields the upper bounds

\[
 \chi(\beta_c-t)\le C t^{-(3-2\Delta)/(2\Delta)},\qquad
 B(\beta_c-t)\le C t^{-\zeta_\Delta},\qquad
 \zeta_\Delta=\frac{3-4\Delta}{2\Delta}.
\]

AF's general positive-field criterion gives a positive exponent only if the already available envelope exponent satisfies `Delta>9/14`, equivalently `zeta_Delta<1/3`. Its field/temperature shift is checked inside its actual admissible region. In this narrower window,

\[
 m(\beta_c,u)\le C u^{e_\Delta},\qquad
 e_\Delta=\frac{14\Delta-9}{18\Delta-9}>0.
\]

No true critical exponent has been selected or proved to lie in that interval. An envelope with a smaller exponent cannot be upgraded to invoke this conclusion.

For the actual finite cube `Omega_R`, the entire plus boundary is the nonuniform field `b_x=beta_c times the number of original crossing edges at x`. Its total weight is `6 beta_c (2R+1)^2`. Finite inhomogeneous-field GHS and Ott's finite-graph positive-field distance bound give

\[
 M(R):=m^+_{\Omega_R}(0)
  \le m(\beta_c,u)+6\beta_c(2R+1)^2\cosh(u)^{-R}.
\]

Ott's untruncated prefactor is at positive field and is bounded by one; it is not replaced by the zero-field envelope. The physical graph distance excludes the ghost. Taking `u=4 sqrt(log R/R)` retains the surface cost and gives

\[
 M(R)\le C(\log R/R)^{\kappa_\Delta},\qquad
 \kappa_\Delta=e_\Delta/2\in(0,1/6).
\]

Frozen DBM then applies this rate to its full, all-complete-exterior membership kernel. For a local real physical observable at each mesh, let `A_a=sum_i delta_i F_a` be the complete physical single-spin flip cost, and put the outer boundary at least `r(a)` beyond its support. The error is bounded by

\[
 \sup_\eta|\Gamma_{H_{R(a)}}T(F_a)(\eta)-\mu F_a|
  \le A_a M(r(a))
  \le C A_a(\log r(a)/r(a))^{\kappa_\Delta}.
\]

If `A_a=O(a^-q)`, a sufficient polynomial buffer is `r(a)=ceil(a^-p)` with `p kappa_Delta>q`. All normalizations and membership/TV factors are retained. For a cost of order `a^-Delta`, this sufficient buffer has `p>1` and diverges on the physical scale. It does not establish a fixed macroscopic or source-scale buffer.

**Scope of the linear illustration.** CWB37's zero-field linear source has `T(F_a)(D)=0` for every deterministic membership input by global flip symmetry of the canonical free sign kernels, and `mu F_a=0`. Its displayed cost calculation is valid, but that particular mean error is already identically zero. The example is a normalization calculation, not a newly nontrivial convergence theorem for that linear mean. The general CWB35 estimate and the physical wired-rate theorem retain their stated content. Failure of an upper bound to tend to zero never proves that the true error fails to vanish.

The proof uses readable primary formula text with precise scopes. Earlier oral descriptions of AF/DCT/Ott screenshot placeholders as visual formula readings were withdrawn before the author freeze; no image pixels were returned. AF's separately readable equation5.31 supplies the numerator lost by Appendix A OCR. The neighboring finite-torus theorem is not extended to all temperatures. The source ledger retains this correction and the actual text-reading ranges.

## 4. MSC: actual marked-component capacity and finite-energy limits

Main: [marked-source-capacity.md](../work/marked-source-capacity.md). Review: [review-marked-source-capacity.md](../work/review-marked-source-capacity.md). Author record: [marked-source-capacity.md](../msg/marked-source-capacity.md).

Use the already proved original FCS source law on complete finite active q FK components,

\[
 \pi_w(C)=\frac{W_C^2\mathbb B(E_C)}{z_w},\quad
 W_C=\sum_{x\in C}w_x,\quad z_w=\mu(Q_w^2)>0,
 \quad\nu_C(x)=\frac{w_x\mathbf1_C(x)}{W_C}.
\]

The source `w` is finite, nonnegative and nonzero; its portion of the marked component is `A_C=C intersect {w>0}`. The complete-component law has mass one. For any nonnegative kernel, its exact ordered-mark identity is

\[
 E_{\pi_w}\sum_{x,y}\nu_C(x)\nu_C(y)K(x,y)
  =\frac1{z_w}\sum_{x,y}w_xw_yK(x,y)\mu(q_xq_y).
\]

The proof cancels `W_C^2` and uses the unique complete component containing a fixed connected active pair. It retains q activity for repeated marks. It does not normalize separately inside each unmarked configuration or replace the physical fold by independent replicas.

Define regularized lattice Riesz capacity with `K_s(x,y)=(1+|x-y|)^-s` by the reciprocal of the infimum of energy over probability measures on a finite nonempty set. The diagonal is one. Under the explicit `H2+E_Delta` input at one fixed `c>0` and `1/2<Delta<1`, for a fixed nonzero nonnegative smooth compact source strictly above the plane and `w_a=ca^(3-Delta) f(ax)`,

\[
 z_a\longrightarrow z=\tfrac12[Q(f,f)-Q(f,\theta f)]>0.
\]

The H2 Riesz normalization has already included the fixed `c`; no extra `c^2` appears in this limit. Since `mu(q_xq_y)<=G(x,y)/2`, the full lattice shell estimate gives, for every fixed `0<s<d_*=3-2Delta`,

\[
 E_{\pi_a}\operatorname{Cap}_s(A_C)^{-1}
   \le C_s a^s,\qquad
 \pi_a\{a^s\operatorname{Cap}_s(A_C)\le\varepsilon\}
   \le\min(1,C_s\varepsilon).
\]

The scaled capacity is also bounded above deterministically by `(a+diam supp f)^s`. This upper bound is only for the source portion. Capacity monotonicity transfers the lower bound to the complete component, without controlling its outer excursion. At the endpoint the same proof gives `C a^d_* log(2/a)` for the expected inverse capacity; the corresponding lower-probability scale loses that logarithm. No uniform limiting critical energy is claimed.

For `nu_a=sum_x nu_C(x) delta_(ax)`, all laws live on probabilities on the same compact source support. Every real-mesh sequence has weak-law subsequences. For every such limiting random measure `nu`,

\[
 E\iint |u-v|^{-s}\nu(du)\nu(dv)\le C_s
       \quad(0<s<3-2\Delta).
\]

The finite-mesh energy uses `(a+|u-v|)^-s`; its atomic unregularized energy would be infinite. The proof passes bounded continuous truncated kernels through weak convergence of laws at fixed truncation, controls the mesh error explicitly, and then removes the truncation. A complete potential-sublevel covering argument gives one common probability-one event on which `nu` has no atoms, all strictly subcritical energies are finite, and

\[
 \dim_{\rm H}(\operatorname{supp}\nu)\ge3-2\Delta.
\]

This is stronger than a source-weighted diameter lower bound. It is a theorem about the specified source-weighted probability measures, not a full-cluster volume measure, unique geometry law, entire FK scaling limit, or bulk magnetization field. The classical energy/capacity method is credited and its needed direction proved directly. The exact continuum pair-intensity and non-determinism extension is reserved for022 and is not part of this candidate.

The remaining response condition is still

\[
 \frac{B_W}{2z_w}=E_{\pi_w}d_W(C)-E_{\pi_w}c_W(C),
 \qquad d_W(C)\ge0,\quad c_W(C)\ge0,
\]

for the actual plane-square source class of FCS. A large capacity does not yet bound this difference below. The positive reflection-edge compensation cannot be dropped, nor can a favorable geometric event be retained as a lower bound without controlling the omitted signed difference. No Gaussian branch is excluded by MSC.

## 5. Reviews, source scope and publication state

The three complete mathematical objects are separate. FQE does not assume CWR or MSC; CWR does not assume FQE or MSC; MSC does not assume either of the other new manuscripts. Root is a contributor to all three and supplies no independent review vote.

- FQE: author audit_response, contributors root and audit_response; complete noncontributor review by peer032 is frozen PASS. The author actually read all275LF and accepted the full review without reservation; the completed acceptance is appended to the unchanged58LF pre-review handoff.
- CWR: author peer032, contributors root and peer032; complete noncontributor review by audit_response is frozen PASS. The author actually read all154LF and accepted the full review, including the exact-zero linear-example scope; the completed acceptance is appended to the unchanged149LF pre-review handoff.
- MSC: author audit_020, contributors root and audit_020; complete noncontributor review by peer032 is frozen PASS. The author actually read all215LF and accepted the full review without reservation; the completed acceptance is appended to the unchanged120LF pre-review handoff. The initially proposed reviewer audit_response was reassigned before reviewing MSC, to permit parallel work. No extra vote is claimed.

The [source ledger](../input/source-021.json) and [formation record](../msg/batch021-formation.md) bind the exact main, pre-review handoff, review and actually completed acceptance identities. The separate [assembly scope record](../msg/batch021-assembly-review.md) checks this report and provenance against those objects; its own actual completion and read ranges govern that check. It is not another mathematical vote. No acceptance of an unread review or future remote publication is recorded here.

The bounded [unit3.3.6 report intake](../msg/remote-update-021.md) keeps the distinctions between native covariance upper bounds, signed posterior refinements, a positive but decaying collision response, and a conditional noncollision family. Its four full mathematical bodies were not newly read by root and are not premises of021. The [020 receipt](../msg/publication-020.md) records only the already completed actual publication and verification.

At final publication only the explicit own-unit021 whitelist may change. Every prior non-README blob and every peer/shared subtree must be preserved against the actual fresh parent. README history must use the exact published020 string. The final parent, commit and comparison results belong in a later receipt only after their real observation. No mathematical program, simulation, enumeration, CAS, formal checker or old test has run for these proofs; Python was used through `uv run` only for document and identity work. The old session's last-record time was not newly read.

The original fixed-normalization non-Gaussian full conformal scaling-limit problem remains **OPEN**.
