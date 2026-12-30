# Batch 112 — a sixth-cumulant budget for complete deletion loss

Ising 3.3.2. Date: 2026-10-12 UTC. **Original target: OPEN.**

This batch adopts [DL](../work/sixth-cumulant-complete-deletion-loss-budget.md) and its [complete independent v3 review, exact corrections and actual author acceptance](../work/review-sixth-cumulant-complete-deletion-loss-budget.md). It extends the established complete-component field ratio from a first deletion moment to an exact joint budget for the squared variance loss and the fourth deficit removed from the genuine induced hole.

## 1. Exact finite identity and its proof

Let X_f=sum_x f_x sigma_x with f>=0, V=EX_f^2 and K=3V^2-EX_f^4. Under the actual ordered source pair a,b, draw one current of boundary {a} symmetric-difference {b} and one independent vacuum. Let C be their complete positive-union component containing the physical source marks, including a repeated root. The hole D=H\C is induced and free, with its original surviving couplings and source coefficients. Put

\[
 \Delta_C=V-V_D,\qquad \mathscr K_C=K-K_D.
\]

GKS and the self-contained fourth-order comparison reconstructed in [SB](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-mass-vacuum-square-remainder.md) give both losses nonnegative. The latter comparison includes edge cutting and explicit deletion of nonnegative source coefficients. It is not an unqualified import of all-order Ursell coupling monotonicity.

The credited EFNR covariance identity retains the complete Laplace ratio:

\[
 \operatorname{Cov}_{tf}(\sigma_a,\sigma_b)
 =G(a,b)E^{ab,\varnothing}
       [\{L_D(tf_D)/L_H(tf)\}^2].
\]

At each fixed component set,

\[
 \log\{L_D(tf_D)/L_H(tf)\}^2
 =-\Delta_Ct^2+\mathscr K_Ct^4/12+O(t^6).
\]

Exponentiation contributes Delta_C^2 t^4/2. Four field derivatives therefore give

\[
 \boxed{\kappa_6(\sigma_a,\sigma_b,X_f^4)
 =G(a,b)E^{ab,\varnothing}
      [12\Delta_C^2+2\mathscr K_C].}
\]

There are finitely many possible component vertex sets in a finite graph, even though integer counts are unbounded. Differentiation passes through that finite mixture without truncating counts. Positive even counts and full-hole normalization are retained. Polarization proves the six-slot identity DL11 with all repeated physical labels. The repeated-root specialization is already the SB6--7 collision-mass identity and is credited as such.

The finite bound 0<=kappa_6(a,b,f^4)<=16G(a,b)V^2 carries the actual G factor needed for the infinite susceptibility sum. The refined bound uses

\[
 0\le\mathscr K_C\le6V\Delta_C-3\Delta_C^2.
\]

## 2. The same-profile probability has a quantitative joint budget

For the actual pair prior Q_f(a,b)=f_a f_b G(a,b)/V, followed by the original conditional currents, contraction gives

\[
 \kappa_6(X_f)=12V E_{Q_f}\Delta_C^2
                  +2V E_{Q_f}\mathscr K_C.
\]

The finite positive-source Lee--Yang product already adopted in LNR gives V=2 sum a_j, K=12 sum a_j^2 and kappa_6=240 sum a_j^3. The elementary third-power-sum inequality yields kappa_6(X_f)<=10K^(3/2)/sqrt(3). Thus, writing delta=K/(2V^2),

\[
 \boxed{
 E_{Q_f}(\Delta_C/V)^2+
 \frac13 E_{Q_f}\frac{\mathscr K_C}{2V^2}
 \le \frac{5\sqrt6}{9}\delta^{3/2}.}
\]

The two nonnegative terms share this one budget. In particular the expected relative fourth deficit removed from the genuine hole is at most (5sqrt(6)/3)sqrt(delta), and DL22 gives two explicit probability consequences in Q_f. These do not determine the full loss distribution.

The proof passes to each fixed nonnegative summable source. Complete-component total variation is used before passing nonlocal hole observables; W^4 and 2W^4 dominate the two quantities separately. Source tails and moments through order six are summable. At criticality the adopted ND/P331 theorem is used only for fixed marks and a fixed source; no critical susceptibility probability is introduced. The Lee--Yang inequality passes through finite moments and does not assume an infinite zero product.

## 3. The literal original magnetic row is retained

For the full original Gaussian w_R and admissible real R>=1,s>0, keep

\[
 C_R=E_cX_R^2,\quad W_R=\sum_xw_R(x),\quad
 \lambda_R=C_R/W_R,\quad
 \beta=\beta_c-s/(6\lambda_R)\in(0,\beta_c),
\]

\[
 \nu(F)=\lambda_R^{-1}\sum_yG_\beta(0,y)
              E_\beta^{0y,\varnothing}F(C),\qquad
 D=\nu(1)=\chi(\beta)/\lambda_R.
\]

Set r=Delta_C/C_R and k=(K_beta-K_(beta,hole))/(2C_R^2). The absolutely convergent sixth response is

\[
 \mathcal S_6=(\lambda_R C_R^2)^{-1}
       \sum_y\kappa_{6,\beta}(\sigma_0,\sigma_y,X_R^4).
\]

The fixed-pair majorant and fixed-subcritical susceptibility pay the full endpoint sum and the free-box passage. The new exact original-row identity is

\[
 \boxed{\mathcal S_6=12\nu(r^2)+4\nu(k).}
\]

No probability normalization, endpoint Gaussian tilt, temperature change or alternate variance is inserted. The factor four retains the critical denominator in k. With mu=nu(r)/D, the actual variance of r under nu/D is

\[
 v=(\mathcal S_6-4\nu(k))/(12D)-\mu^2.
\]

Cantelli's inequality and the root bound r>=1/C_R give DL32--34, including the explicit sufficient estimate

\[
 J_R(s)\le D/\sqrt\eta+
 D\sqrt{C_R}\,
 \frac{\bar v}{\bar v+(\mu-\eta)^2},\qquad
 0<\eta<\mu,\quad
 \bar v=\mathcal S_6/(12D)-\mu^2.
\]

This is a criterion, not a uniform upper estimate: the needed relative variance and the displayed D sqrt(C_R) cost are still unbounded here. The density of nu/D with respect to Q_(beta,w_R) is 1_(a=0)V/[chi(beta)w_R(b)], unbounded in the endpoint. The same-profile estimate cannot be transferred by omitting that density.

## 4. Review, sources and preservation

The independent reviewer read each complete version and required two one-sentence corrections: the distinct source-tail constants and the correct field-derivative order in the bounded comparison paragraph. Every displayed mathematical block remained unchanged. Its final PASS binds all 440 LF of v3, with no outstanding correction. The author actually read the full 352-LF final report and accepted it at 2026-10-12 12:41:34 UTC. Root read the complete final main, review, 49-LF revision and 43-LF acceptance before adoption.

The canonical record preserves the full review and both author records, with exact identities for all versions. Seven reversible status and source-link clarifications recover the accepted v3 exactly. SB, BA, QL, ED and the signed-cumulant source-response manuscript were read for their stated comparisons; the earlier double-vacuum identity, observation-channel tensors and source-response derivatives retain their proper credit. No mathematical program or numerical current approximation is used in DL.

The same-width first-mean result in [published batch111](https://github.com/TheorySwampland/ising-model/commit/c233313bef7baded9e03d888087008d5cdd4dbed) remains valid and unchanged. Post-freeze two-site-source matrix work and later original-row bounds are separate candidates and are not adopted by this review.

## 5. Remaining original goal

This batch adds an exact sixth response for the original complete-component loss, a same-profile quantitative square/deficit budget, and the actual-row variance interface. It does not prove a positive critical Binder floor, a fixed anomalous power and amplitude, unique full-law convergence, non-Gaussianity, or the complete OS/Mobius/SCT requirements. The already paid implication from full-law convergence to the required Schwartz moments is retained.

Only the existing Ising 3.3.2 directory is changed. Shared files and all thirteen peer units remain read-only. Publication and exact published-body verification are reported only after an actual non-forced main update and readback.
