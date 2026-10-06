# A signed thermal neighbourhood controlled by the original fourth defect

**Source qualification.** The conclusions here that import CJN coupling monotonicity (7) are conditional on an unresolved proof input; (7) itself is not refuted. The strengthened upper model is controlled; disputed raw domination and the lower-model weakening proof cannot be smuggled back into the signed result. See the [source reassessment](reassessment-2026-10-04.md) and [current registry](../input/research-plan.json) (`SIGNED_WINDOWS`).

Research date: 2026-10-04. This combines the NEW positive resolvent transport in `ursell-resolvent-strengthening.md` with the PREVIOUS complete-weakening metric in `thermal-response-metric.md`. The latter is rechecked and reused, not claimed proved anew. The result controls enhanced and reduced local couplings in the SAME finite box without assuming the enhanced model already has a small defect. It does not enlarge the earlier growing WEAKENING window to arbitrary growing strengthening.

## 1. An original-model criterion for every sign pattern

Let K be a finite free zero-field ferromagnetic pair model, w>=0 a fixed source, G its covariance, F=Gw, V=w^TGw, and D4=-kappa_4(M_w). Let H be a symmetric nonnegative zero-diagonal envelope with H_ij<=K_ij, supported on an edge set E_* with endpoints D. Take w_i>0 on D, allowing zero weights elsewhere, and assume

\[
 HF\le\lambda w\quad\hbox{entrywise},\qquad
 0\le\lambda<1,\qquad s=1-\lambda.                         \tag{1}
\]

For every deterministic SIGNED profile u with |u_ij|<=H_ij, the model K+u remains ferromagnetic and lies between K-H and K+H. These are actual pair couplings, not observation channels. The source and all normalization constants stay fixed.

The companion's positive theorem gives upper-model bounds D_+<=s^(-4)D4, V_+<=s^(-1)V and B_+<=s^(-2)B, with B=||(G_ij^2)_D||. For the lower model, differentiate F along K-tH. GKS and the four-point identity give

\[
 0\le-\partial_t F_i(K-tH)
 \le(GHF)_i\le\lambda F_i.
\]

Every factor on the first right side is bounded by its ORIGINAL value, and the last step uses (1). Integration to t=1 proves F_- >= sF and V_- >= sV. Therefore, uniformly over all sign patterns,

\[
 \boxed{sV\le V_{K+u}\le V/s,\qquad
       D_{K+u}(w)\le D4/s^4,\qquad
 \frac{D_{K+u}(w)}{V_{K+u}(w)^2}
          \le\frac{D4/V^2}{s^6}.}                         \tag{2}
\]

The raw-defect sandwich uses CJN's published monotonicity. It is not normalized-defect monotonicity. Equation (2) alone propagates a vanishing normalized fourth defect through a comparison neighbourhood. It does NOT say the limiting covariance is unchanged; the subcritical Curie--Weiss example in the companion disproves that inference.

## 2. Finite law stability from the weakening metric

Choose positive reference amplitudes a_e<=K_e on every changed edge. Let

\[
 k=\max_i\sum_{e\ni i}a_e,\qquad
 \mathcal H=\sum_e H_e^2/a_e.                              \tag{3}
\]

The full-weakening estimate from the previous batch, when applied to the upper model K+H and the decrease 2H, is admissible even when K-H has zero edges. Its cost is 4Hcal. Insert the upper-model bounds from the companion into that already proved estimate to obtain

\[
 \boxed{0\le V_+-V_-\le
 \mathcal L:=2\sqrt{\mathcal H}
 \left[\frac{2\sqrt{2D4}}{s^2}
              +\frac{\sqrt{8kBV}\,D4^{1/4}}{s^{5/2}}\right].}  \tag{4}
\]

In particular |V_(K+u)-V|<=Lcal. Reference amplitudes are coupling-comparison costs, not source weights or electrical resistances. Zero-envelope edges may be omitted; the empty perturbation has exactly zero width.

For any real signed probe coefficients |z_i|<=c w_i, entrywise sandwiching, with absolute values on the coefficients, gives

\[
 |V_z(K+u)-V_z(K)|\le c^2(V_+-V_-)\le c^2\mathcal L.       \tag{5}
\]

There is also a law coupling. Recall explicitly why the source-adapted FK coupling controls signed probes. In nested FK configurations, independently color each lower cluster by a fair sign. For an upper cluster with positive total source mass, let alpha_a be the fraction of that mass in its lower child cluster a; let the upper cluster inherit child a's sign with probability alpha_a, independently of the signs. For vertices in children a,b of the same upper cluster, the conditional covariance of their spin differences is 1+1_(a=b)-alpha_a-alpha_b, which is nonnegative and at most two. Distinct upper clusters give zero covariance. If the upper source mass is zero, use a fresh independent upper color; the same formula holds with all alpha_a=0. Both full spin marginals are correct, and the upper source's conditional mean given the lower colors and both FK configurations is the lower source. Its squared error is therefore exactly the variance loss. The nonnegative error covariance then bounds every probe |z_i|<=c w_i by c^2 times that loss, simultaneously in this same coupling. It is not the generally indefinite matrix G_upper-G_lower.

Reuse this coupling between K+H and K, and between K+H and K+u. Its upper spin marginal is the same. Disintegrate and glue the two couplings over that common upper spin; no vector martingale is claimed. The two squared probe errors are bounded by c^2(V_+-V) and c^2(V_+-V_(K+u)). The squared triangle inequality yields ONE coupling with

\[
 \boxed{E\sum_j|M_{z^j}(K+u)-M_{z^j}(K)|^2
             \le4\mathcal L\sum_jc_j^2.}                 \tag{6}
\]

This treats any fixed finite family simultaneously. The bound is on the expectation of the displayed sum, not the expectation of a supremum over all tests. It preserves the two full spin marginals but supplies no small microscopic total-variation distance.

Alternatively, the indexed Wick-deficit estimate gives an explicit characteristic comparison using D_(K+u)<=s^(-4)D4 and V_(K+u)<=V/s:

\[
 |E_{K+u}e^{ivM_z}-E_Ke^{ivM_z}|
 \le\frac{c^2v^2\mathcal L}{2}
       +\frac{c^4v^4D4}{16}(1+s^{-4})
                    e^{c^2Vv^2/(2s)}.                    \tag{7}
\]

The two Gaussians inserted in this comparison use the two ACTUAL probe variances. This is a finite calculation, not a Gaussian scaling hypothesis.

## 3. Uniformity in a deleted domain and optional external choices

First delete an arbitrary deterministic vertex set S and recompute its free induced model with the surviving original source. Every coupling/potential/cumulant used here is that of the actual remaining model. G_0^S<=G_0 entrywise and D4^S<=D4 by GKS and CJN with the isolated-spin correction. The retained envelope H_S satisfies H_SG_0^Sw_S<=lambda w_S on surviving vertices. Thus the same s, original B,V,D4, and full cost Hcal,k upper-bound (2) and (4) on every remainder. A zero surviving source gives zero source response and no division by that variance is used. The relative version of (2) for the remainder, if used, requires its own nonzero starting variance.

An external random deletion/profile may be chosen first. Conditional on it, the preceding comparisons apply, followed by fresh spin sampling. This does not permit a profile selected from the same upper spin sample to keep its original unconditional spin law without an additional argument. For fixed dominated probes, original-to-deleted loss and the signed-width cost can be combined by gluing through the true deleted model. Any stronger full-field topology still requires its own uniform kernel/tightness assumptions; (6) alone is a finite-probe statement.

## 4. Local scale corollary and relation to earlier results

Consider the finite outer free boxes used in this unit. Take a fixed nonnegative smooth source f, w_(N,i)=(N^3 chi_N)^(-1/2)f(i/N), and local selected bonds E_N. Assume their count is O(N^3), their degree is bounded, their original couplings are >=kappa>0, and f>=f_*>0 at their endpoints. For constants independent of N assume ONLY the following further inputs for this corollary:

\[
 F_{N,i}\le u_+\sqrt{\chi_N/N^3}\quad(i\in D_N),\qquad
 B_N\le C_Bm_N,\quad m_N=\chi_N^2/N^3,\quad
 \chi_N\to\infty.                                       \tag{8}
\]

The source-coefficient plateau in (8) is different from a lower bound on F_i. No lower endpoint-potential estimate and no spin-covariance row-sum bound are needed. These remain EXPLICIT selected-scale premises, not results newly established for all critical scales.

For any deterministic |b_(N,e)|<=b_*, set u_(N,e)=t b_(N,e)/chi_N and H_e=|t|b_*/chi_N on E_N. With degree d_0,

\[
 (H G_N w_N)_i/w_{N,i}\le L|t|,
 \qquad L=d_0b_*u_+/f_* .                                \tag{9}
\]

Choose any fixed t_0 with Lt_0<1. Eventually H<=K and a_e=kappa is admissible. Put epsilon_(4,N)=D4_N/V_N^2. Equations (2)--(4) give, uniformly in |t|<=t_0 and in ALL sign patterns,

\[
 \boxed{\frac{D4_N(K+u)}{V_N(K+u)^2}
       \le\frac{\epsilon_{4,N}}{(1-L|t|)^6},}             \tag{10}
\]

\[
 \boxed{\frac{|V_N(K+u)-V_N|}{V_N}
 \le C|t|\left[
    \frac{\sqrt{\epsilon_{4,N}/m_N}}{(1-L|t|)^2}
   +\frac{\epsilon_{4,N}^{1/4}}{(1-L|t|)^{5/2}}
            \right]
 \le C_{t_0}|t|\epsilon_{4,N}^{1/4}.}                    \tag{11}
\]

A nonempty endpoint set has B_N>=1, so m_N>=1/C_B. The last bound also uses epsilon_4<=2. If epsilon_(4,N)->0 and the reference variances are bounded, (6) transports any fixed dominated probe vector and its mixed moments to the same original subsequential law. Moment transfer uses the finite Ising pairing bound and V_+<=V/s. Full local field convergence needs joint tightness as usual and is not created by (11).

This is a CONSTRUCTIVE, quantitative two-sided comparison. It controls the raw defect of the stronger bounding model from the original defect, instead of assuming it is small or deducing signed-tilt convergence only after a limiting independence theorem. The earlier fixed-window O(sqrt(D4)) rate under stronger potential/row hypotheses remains better there. The earlier polynomially growing WEAKENING window remains valid and is not replaced by the restriction L|t|<1. Nor does this note assert arbitrary growing strengthening, an optimal radius for local thermal response, or uniform integrability of all corresponding microscopic Gibbs densities.

More generally, (4) is usable for an N-dependent envelope whenever its ACTUAL original-source constant lambda_N<1 and its cost make Lcal_N/V_N tend to zero. No physical singularity is inferred when the comparison resolvent reaches one; the majorant may diverge while the Ising covariance stays regular.

## 5. What this does and does not resolve

The new sixth-sign/tensor argument closes the previously explicit obstruction to using an original small defect after strengthening in a controlled neighbourhood. It does not provide the nonzero response required to prove a positive critical defect. The auxiliary mean-field family in the companion proves both that the fourth amplification factor is asymptotically sharp and that preserving Gaussianity can coexist with a changing variance. Those models use long-range added interactions and do not replace the fixed cubic model.

The source tensor, cutoff-free finite changes and signed profiles are all retained in the checker. General coupling-space comparison, the signed-box corollary and the mean-field first-order limit rely on the written proofs. The inherited FK transport and sparse-response lemmas are documented dependencies. The sparse-bond and complete-weakening reference scripts are rerun; the FK construction is reread and its error covariance is explicitly reconstructed above, without claiming its old suite was rerun. No independent-agent, proof-assistant or literature-wide novelty certification is claimed. Critical non-Gaussianity, pure-power normalization, unique full spin-field convergence and special conformal covariance remain separate unproved obligations.
