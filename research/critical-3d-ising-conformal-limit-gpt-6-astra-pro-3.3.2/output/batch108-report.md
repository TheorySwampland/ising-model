# Batch 108 — complete marked-component localization for fixed even sources

Ising 3.3.2. Date: 2026-10-12 UTC. **Original target: OPEN.**

This batch adopts [EN](../work/even-source-native-component-localization.md), [PC](../work/even-source-positive-current-localization.md), and their [separate complete independent verdicts](../work/review-even-source-component-localization.md). EN treats the union of all odd-edge components carrying any of a fixed even number of original marks. PC proves the stronger positive sourced-plus-vacuum component statement, retaining every internal integer count of both currents. The positive result has its own proof and review; inclusion of the smaller odd record alone would not prove it.

## 1. Actual experiment and critical result

For fixed m >= 1, sample 2m ordered marks with their original probabilities

\[
 \pi_{H,w}^{(m)}(x_1,\ldots,x_{2m})
 =\frac{(\prod_iw_{x_i})E_H\prod_i\sigma_{x_i}}
        {E_HM_w^{2m}},\qquad w\ge0,\quad M_w=\sum_xw_x\sigma_x.
\]

The source set is the symmetric difference of the marked singletons. Repeated marks remain in the record when their source parity cancels. Conditional on the tuple, the first current has that source set and the second current in PC is an independent original vacuum current.

For the actual critical nearest-neighbor model on Z3 and every nonzero nonnegative source supported in the cube of radius N, each retained marked union C satisfies

\[
 \mathsf Q^{(m)}_{c,w}(C\not\subset D_R)
 \le\min\{1,C_m N/(R-N)\},\qquad R\ge2N.
\]

Here D_R is the open cube, C_m is independent of the source shape and scale, and m is fixed. PC gives the same statement for the positive union and all its internal counts. No scaling exponent or continuum field is assumed. The critical claim uses the explicitly credited reflected-current, critical-uniqueness, MMS and sliding inputs; the local thermal energy-collapse ancestry enters only the later coupling-window consequence.

For either record type the genuine free-domain experiment has the exact identity

\[
 \|\mathsf Q^{(m)}_{c,w}-\mathsf Q^{(m),\mathrm f}_{D,w1_D}\|_{\rm TV}
 =\mathsf Q^{(m)}_{c,w}(C\not\subset D),
\]

and captures the corresponding fraction of the true source moment:

\[
 0\le1-\frac{E^{\mathrm f}_{D,\beta_c}M_{w1_D}^{2m}}
                 {E_cM_w^{2m}}
 \le\mathsf Q^{(m)}_{c,w}(C\not\subset D).
\]

The restricted source must be nonzero. Source mass outside D is allowed and counted as exit. The theorem compares complete finite marked records; it does not identify the entire unmarked current backgrounds on different infinite edge spaces.

## 2. The new finite mechanism

In a genuine finite reflection graph, attach a ghost to the nonnegative source in one half and its reflected ghost to the other half. For the two source sums M and M_theta, write V = E M^2 and C_theta = E M M_theta. The exact auxiliary partition and correlation numerators are

\[
 Z_h=E[\cosh(hM)\cosh(hM_\theta)],\qquad
 N_h=E[\sinh(hM)\sinh(hM_\theta)].
\]

In two actual augmented vacuum currents select the layer with exactly 2m ghost counts in the first current at the first ghost, and no other ghost counts. Its mass for an original marked-component hit is exactly

\[
 Z_h^{-2}\frac{h^{2m}E M^{2m}}{(2m)!}\,p_m(B).
\]

Every mark has a positive ghost edge even when its multiplicity is even. A hit by any of the original marked components therefore implies the positive two-current ghost hit. P331's finite screen bounds the latter by 2 N_h/Z_h. Wick comparison with a Gaussian pair and Jensen, evaluated at h = V^(-1/2), give

\[
 p_m(B)\le 2e^4(2m)!\,C_\theta/V.
\]

This selects a nonnegative layer and evaluates an inequality at a positive parameter. It never differentiates a normalized probability inequality coefficient by coefficient. The original moment denominator and both current partitions are retained. The same layer leaves the second original vacuum current unrestricted, which is the reason PC can prove the stronger positive-component event.

For deletion, the odd record factors with one ratio of even-parity partitions. The positive record factors with the square of the current-partition ratio. GKS makes each appropriate vertex-insertion ratio increase with the ambient graph. The resulting inside-record domination has one sign and gives the exact TV identity. Disconnected marked unions cause no difficulty because the insertion comparison holds for arbitrary vertex sets.

## 3. Infinite counts, full sources, and the thermal window

The critical proof uses the same original torus for all six reflections, with the companion fixed planes retained. The infinite-volume limit is taken at fixed source and observation box. EN passes parity cylinders from local spin convergence. PC separately derives every finite-edge integer-count atom and a uniform exponential local-count bound. This rules out escape of probability to infinite counts and identifies bounded finite-edge hit events. Only after that passage is the observation radius sent to infinity to prove finiteness of the marked union. Complete-record comparison then passes on its countable state space.

For a summable source w, conditioning all marks into a finite B has probability exactly

\[
 \frac{E M_{w1_B}^{2m}}{E M_w^{2m}}.
\]

The source-coefficient Wick estimate controls its deficit by m(2m-1)!! times the corresponding relative variance deficit. With HF's full Schwartz tails, for each fixed nonzero nonnegative Schwartz profile r one obtains

\[
 e^{(m)}_{c,r_N}(R)\le C_{m,r}(R/N)^{-1/2}.
\]

ES's complete current likelihood then transfers both records to actual free boxes at coupling beta_c + delta. In both cases the error is the critical exit probability plus twice the appropriate entire-current TV error. The already explicit HF schedule, evaluated at the actual box scale R_N, pays these costs while allowing delta_N N^2 to diverge slowly. EN also gives

\[
 1-e^{(m)}_{c,w}(R)
 \le\frac{E_{D_R,\beta_c+\delta}^{\mathrm f}M_{w1_{D_R}}^{2m}}
                {E_cM_w^{2m}}
 \le1+\sqrt{(4m-1)!!-1}\,\epsilon_{R,\delta}.
\]

The constants do not give a regime with a growing number of marks. Full-source tails are uniform for each fixed profile, not for an arbitrary changing family with uncontrolled spatial tails. The coupling is on the ordered side, corresponding to lower physical temperature; no infinite homogeneous supercritical state is identified.

## 4. Review and verified prior publication

The formation author was thermal_frontier, with root's formation participation disclosed. A new reviewer, component_localization_review, read both entire manuscripts and their direct mathematical inputs, checked every EN1--28 and PC1--14 formula, and gave separate complete PASS verdicts with zero required mathematical changes. Root then read both full manuscripts and the complete review and accepted their stated scope. The original author is no longer active in this continuation; no later author acceptance is invented. The canonical review preserves its entire independent original and an exact reversible map of editorial changes.

| Canonical object | Bytes / LF | Git blob |
| --- | --- | --- |
| EN | 32900 / 812 | b6b8907d96279c3e6f979ac206f7b01fe7dcdb61 |
| PC | 13221 / 299 | a93b63eb7829cbc85cde34c344b1929dd609abc2 |
| Complete independent review and reception | 48414 / 1012 | 40c36dae228d44dd108267f5617c1fb14aaefd8a |

[Batch107](https://github.com/TheorySwampland/ising-model/commit/389f475becfdae45a11832189797d917a81ed517) was actually published by a nonforce update from 59193a54b7b9fb042aa778fd6536368c4e1a6759. Its root tree b8ec289e1ef009d4e1a416644416a741d7ba8ad5 and own tree 294b460e6a93031f77fc8ca1508c8cf018e17438 were verified. All three new proof/review/report bodies were read back completely at the actual commit and matched the prepared bytes, finishing at 2026-10-12 09:25:02 UTC. Shared entries, every peer and all undeclared own files were preserved. This records a completed prior event and does not anticipate the present batch's eventual commit.

The present batch changes four new proof/review/report files and three own navigation entries. No other unit or shared repository file is modified. The proof review is analytic; no numerical experiment replaces the volume, count or source-tail arguments.

## 5. Remaining original problem

PC pays localization of actual positive geometry. Absolute TV does not pay LNR's inverse-loss factor r^(-1/2) under its different susceptibility-weighted root prior, rare-event relative errors, or growing normalized component-mass expectations. The source-averaged full-loss identity is a separately reviewed successor, not an implication claimed from PC alone. A positive critical Binder floor, fixed pure-power normalization, uniqueness of the full non-Gaussian law and complete OS/Mobius covariance remain open. The correct-full-law-to-required-Schwartz-moments implication remains paid at its established scope.
