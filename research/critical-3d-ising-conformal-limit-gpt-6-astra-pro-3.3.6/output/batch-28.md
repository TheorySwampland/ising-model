# Batch 28: open-pin association, arbitrary square exteriors, and a range-tracked plane projection

Unit: **Ising 3.3.6**. Repository intake: remote `main` at **e939f2339f308fb4fa47d9b16a4aa76b033fcab3**, following the verified B27 publication **36b27315e515a7a0ef3e9293890310c4987f8401**. This is a natural mathematical batch, with three complete nonauthor reviews and separate author acceptances. The original non-Gaussian conformal scaling-limit proposition remains **OPEN**.

## 1. What this batch establishes

The [WB manuscript](../work/batch28-ordinary-blue-open-pin-association.md) proves positive association in the appropriate mixed order for the actual ordinary two-replica blue law, including compatible membership and open-edge pins. It also proves the actual infinite critical free-state bounded-cylinder passage. The [SQ manuscript](../work/batch28-square-exterior-baseline.md) removes B27's two-terminal restriction for the uniform square: any finite zero-field ferromagnetic exterior may attach to all four vertices, and the mean native variance stays above the free-square baseline. The [PV manuscript](../work/batch28-range-tracked-plane-projection.md) gives an explicit growing-range budget for the full mixed-degree plane estimate and identifies exactly which ordinary-L2 projection it controls.

These results have different premises and conclusions. Association within one physical law does not order different exterior couplings. A fixed square does not cover an arbitrary growing cubic region. A projection onto local plane polynomials does not bound the full plane predictor or supply the reflected-norm virial approximation. The remaining distinctions are part of the accepted results.

| Result | Paid statement | Remaining quantitative or structural input |
| --- | --- | --- |
| WB1–23 | Mixed-order association, with finite compatible membership/open-edge pins, for the actual ordinary pair-and-coins law; actual critical cylinder passage | Closed-edge pins and full strong FKG; physical coupling/exterior comparison; a positive macroscopic amount |
| SQ1–25 | Arbitrary finite ferromagnetic exterior above the fixed free uniform-square baseline; fixed critical plaquette and GS-native-loss corollaries | Arbitrary cyclic core, inhomogeneous square, growing Gaussian/cubic source, positive field, comparison of two nontrivial exteriors |
| PV1–18 | Explicit range cost uniform in the microscopic range, slowly growing mixed-degree classes, and the exact ordinary-L2 projection/residual identity | Full plane predictor norm, actual Ward/virial construction, same-OS-norm approximation OS40 |

## 2. WB: the actual ordinary blue law under open pins

Let two independent finite free zero-field Ising configurations on a finite graph $H$ have couplings $J_e\ge0$. Write $q=(\sigma-\sigma')/2$, $t=(\sigma+\sigma')/2$, and $D=\{q\ne0\}$. The q-blue and t-blue edges use the actual eligible independent coins with probability $1-e^{-4J_e}$. The order increases $D$ and q-blue edges and decreases t-blue edges.

Compatible pins may specify finitely many vertices in $D$ or its complement and finitely many open edges of either color. Their mandatory endpoint sets must be disjoint, and every forced edge must have positive coin parameter. For every positive compatible event of this form, all real increasing finite-configuration observables have nonnegative covariance in the mixed order. In particular each color is associated, and a q-increasing observable and a t-increasing observable have nonpositive covariance.

The proof retains the full normalized finite law. With normalized partition functions $Z_A(K)=2^{-|A|}\sum e^{K\cdot\sigma\sigma}$, the pinned domain posterior is proportional to

\[
 \mathbf1_{M_-\subset A\subset V(H)\setminus M_+}
 Z_A^{F_-}(2J)Z_{A^c}^{F_+}(2J).
\]

The constrained partition function forces equal spins across each already open edge. WB proves its domain log-supermodularity directly from GKS, including cyclic redundant constraints by a finite-coupling limit. Conditional on the domain, the two sectors are independent free $q=2$ random-cluster measures, with the prescribed open edges contracted. The conditional q-kernel increases with the domain; the t-kernel decreases. Conditional association and the covariance decomposition then prove the joint statement. All finite normalizers and the direction of the second color are retained.

Adding q-open or $D$-membership pins raises mixed-increasing means; adding t-open or complement-membership pins lowers them. This is a comparison of conditioning events for one fixed physical law. WB does not identify changing an original external coupling with one of these operations.

For the actual critical infinite free state, finite pin probabilities remain positive by a local finite-energy bound. Free-box cylinder convergence therefore transfers the finite theorem to bounded cylinder tests, and to the stated bounded monotone limits when their products converge. This uses neither uniqueness of an infinite native $2\beta_c$ state nor an infinite partition-function quotient.

The closed-middle-edge example from B26 still has a negative conditional edge covariance. Open pins preserve the proven association, while an arbitrary closed-edge conditioning is not covered. The finite example alone does not decide infinite critical strong FKG. See the [complete WB review](../msg/batch28-review-blue-association.md).

## 3. SQ: all four terminal attachments, with the actual squared exterior weight

Let $S$ be an induced uniform four-cycle at finite coupling $J\ge0$. A finite zero-field ferromagnetic graph $H\supset S$ may attach an arbitrary exterior to any of its four vertices, keeping the four internal couplings fixed. For every nonnegative source supported on $S$, let $F_S$D$$ be its variance in the actual native free Ising graph $D\cap S$ at coupling $2J$. Then

\[
 E_{\rho_H}F_S\ \ge\ \frac12 C_{S,J}^{\mathrm f}.
\]

The right side is the original-coupling free-square source variance. This is a comparison with that fixed baseline, rather than monotonicity along arbitrary already nontrivial exteriors.

Integrating the physical exterior gives a strictly positive function

\[
 \psi(\sigma_S)=\sum_{A\subset S,\ |A|\ \mathrm{even}}c_A\sigma_A,
 \qquad c_A\ge0,\quad c_\varnothing>0.
\]

The actual two-replica density is
\(\psi(\sigma)\psi(\sigma')/(E_{\mu_S}\psi)^2\).
Thus SQ proves the required coefficient covariance for every ordered even-even pair $A,B$, including $A\ne B$. It does not replace the true squared multiplier by a one-replica or one-terminal approximation.

For adjacent root pairs the symmetrized native kernel is a positive sum of membership indicators. Opposite roots produce a negative all-four-vertices correction. With $t=\tanh$2J$$, one of these kernels is

\[
 K_{13}=t^2(I_{123}+I_{143})-
 \frac{2t^6}{1+t^4}I_{1234}.
\]

That term is retained. The proof reduces the eight even spin characters to a four-element subgroup and its edge coset, and gives twelve analytic covariance classes covering all 64 ordered tests. In the difficult class, the remaining bracket becomes

\[
 2b+\frac{8b^3}{(1+b)^2}\ge0,
 \qquad b=\frac{t^2}{2-t^2}.
\]

The second opposite root pair follows with its own transformed character labels. Nonnegative source weights then assemble the entire variance. Zero coupling, diagonal terms, missing roots, empty characters and repeated labels are treated explicitly.

The finite polynomial observable has an immediate fixed-plaquette critical free-state limit. Combining it with the already accepted complete conditional law from GS gives, for a source supported on that one plaquette,

\[
 0\le E(F-F_S)\le
 \frac12(C_\infty-C_{S,\beta_c}^{\mathrm f}).
\]

The GS dependency belongs to this last complete-domain interpretation. The finite SQ theorem itself is finite and self-contained. General growing supports, positive fields and intermediate-exterior monotonicity remain unproved. See the [complete SQ review](../msg/batch28-review-square-exterior.md).

## 4. PV: explicit range cost and the exact projection it controls

This route uses the fully read P3310 PL and M proofs at immutable commit **a1652b10811853f33f8edecee321b1136deec823**, together with the accepted B22 OS bridge. It keeps PL's actual critical law and sampled one-bump moment premise. The [ledger](../input/batch28-plane-source-ledger.md), [comparison](../input/batch28-plane-source-comparison.md) and [exact source wrapper](../input/batch28-plane-source-bodies.json) record which source bodies were read completely and which navigation material was only boundedly read.

Let $b_a\ne0$ be real, let $q_a=a^3/|b_a|$, and assume the stated common one-bump second-moment bound $\mathfrak M$ on the sampled mesh set. This $q_a$ is unrelated to the Gaussian effective-volume ratio $q_R=C_R/W_R^2$. Fix a physical plane patch and real compact sources strictly separated from the plane. Let $B_a$ be their literal reflected two-source response. For every centered squarefree plane polynomial $W$, with arbitrary signs, mixed degrees and microscopic diameter at most the integer $r\ge1$, PV gives

\[
 \frac{|\operatorname{Cov}(B_a,W)|}{\sqrt{\operatorname{Var}W}}
 \le C\mathfrak M^2\frac{q_a^2}{a}\,\Gamma_{\beta_c}(r),
\]

where

\[
 n_r=(2r+1)^2,\qquad
 \Gamma_\beta(r)=(3r+2)n_r(n_r-1)
 e^{6\beta n_r}2^{(n_r-1)/2}.
\]

The hidden constant and the small-mesh threshold are independent of all finite $r$. PV proves that quantifier from the conditional Walsh lower variance bound, uniform whole-plane attachment estimates and the fixed patch anchor count. It does not substitute a growing range into an unspecified fixed-range constant.

Since

\[
 \log\Gamma_\beta(r)
 =(24\beta+2\log2)r^2+O_\beta(r+\log(r+1)),
\]

the additional target power $b_a=c\,a^{3-\Delta_\sigma}$, $\Delta_\sigma>1/2$, permits the strict sufficient budget

\[
 \limsup_{a\downarrow0,\ a\in\mathcal A}
 \frac{r_a^2}{\log(1/a)}
 <\frac{2\Delta_\sigma-1}{24\beta_c+2\log2}.
\]

In particular $r_a=o(\sqrt{\log(1/a)})$ gives decay for the entire mixed-degree class. The exponent and the one-bump premise remain hypotheses here; neither is newly established for the original target normalization.

Let \(\mathcal L_{a,r,Q}\) be the actual finite-dimensional centered ordinary-L2 space of these plane polynomials, and \(\Pi\) its orthogonal projection. For $Z_a=B_a-EB_a$, the bound gives \(\|\Pi Z_a\|_2\le\varepsilon_a\). The literal conditional expectation $v_a=E[Z_a\mid\text{all plane spins}]$ exists without the separate PL25 half-space product assertion, and \(\Pi v_a=\Pi Z_a\). If $d_a=\operatorname{dist}(v_a,\mathcal L_{a,r,Q})$, then

\[
 0\le\|v_a\|_2^2-d_a^2=\|\Pi v_a\|_2^2
 \le\varepsilon_a^2.
\]

When \(\varepsilon_a\to0\), proving $d_a\to0$ is equivalent to proving \(\|v_a\|_2\to0\). Neither new assertion is paid just by finite-dimensional density at each separate mesh.

B22's needed same-reflected-norm approximation of an actual Ward/virial observable, OS40, is still unpaid. The OS norm is bounded by ordinary L2 in the applicable algebra; the inverse direction is unavailable. An actual local DLR residual can be OS-null and have positive ordinary variance. A two-source ordinary projection bound therefore supplies no all-OS-unit-vector estimate. See the [complete PV review](../msg/batch28-review-plane-projection.md).

## 5. Complete reviews, source identity and publication formation

| Manuscript | Development authors | Complete nonauthor reviewer | Verdict |
| --- | --- | --- | --- |
| WB, 270 LF / 20411 bytes | root | peer_survey_recent | PASS; all four correction/objection/repair counters zero |
| SQ, 313 LF / 18249 bytes | peer_survey_early, root development | conformal_os_bridge | PASS; all four counters zero |
| PV, original 270 LF / 17536 bytes | conformal_os_bridge, root routing | peer_survey_early | PASS; all four counters zero |

Root completely read all three manuscripts, complete reports and receipts, source ledgers/manifests/freezes and author acceptances. Root reception and development supply no independent review vote. Prior authorships and prior source reviews keep their disclosed historical roles. Each new manuscript has one complete nonauthor review.

The [formation wrapper](../input/batch28-review-and-formation.json) preserves the exact frozen review receipts and author acceptances. Two separately accepted publication-only transformations are explicit: SQ's original review contained two CR bytes in intended TeX commands; its separate publication report replaces exactly those bytes by literal backslash-plus-r. PV's separate publication main changes exactly five inline link targets on LF7, with the same immutable source versions. Original bodies and original receipts remain embedded byte-exact. These transformations add no mathematical correction or independent vote.

Root rechecked the 12 WB, 28 SQ and 34 PV bound file identities. The root's fresh canonical WB check compares four complete UTF-8 bodies and Git blobs; the PV check compares eight. Root newly read the entire PL, PL review, source/scope record, B18 report and M body. The old OS body retains root's earlier complete author reading; ENTRY is navigation-only for root. The primary Lebowitz/PIMS readings, two distinct PIMS URLs and renderer limitations remain as individually recorded. A search-result snippet and a report-only peer intake do not add an unstated theorem premise.

The [B28 intake](../input/batch28-intake.md) preserves the earlier 14-unit read-only survey and this bounded update. No peer unit or shared root file is edited. The [verified B27 publication receipt](../msg/publication-batch27.json) records its exact commit and the already verified Forum comment; it is not reposted. B28 publication and full remote readback are recorded after the actual write, with their receipt carried into the next natural batch.

## 6. Next concrete research obligations

The actual finite-exterior coefficient covariance is now paid for uniform squares. The next research batch investigates its closure under one-vertex block gluing and the two-arc formula on more general cycles. These are author developments outside the present three verdicts. A general cyclic theorem would still have to reach the actual growing cubic source and provide an amount at the original macroscopic normalization.

For the Gaussian critical source, B27 already gives finite-observation relative recovery of the actual half-Binder deficit. A positive continuum lower amount remains missing: relative recovery of a possibly vanishing deficit does not give a floor. The other outstanding original targets include the exponent and fixed amplitude, every-real-mesh field uniqueness with Schwartz mixed moments, and the full specified conformal and OS conclusions. No result in this batch closes those remaining targets.
