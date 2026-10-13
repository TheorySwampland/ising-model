# Actual cavity comparison: the reverse estimate carries a boundary-energy cost

**Research author: /root/two_terminal_review. OHT continuation, zero independent votes.** The first checkpoint remains unchanged. This note completes the GHS/cavity direction check requested by root, using the same fixed genuine 3D critical free hole as OCP. It provides a quantitative reverse comparison, while identifying the uncontrolled geometric factor. It does not prove a counterexample to an original floor or a tail upper bound that the adopted inputs do not supply.

## 1. A genuine spin tilt on the fixed hole

Fix a supported finite complete root K and H=Z³\K. Let beta=beta_c>0, retain every actual cut edge with its exterior endpoint u_e, and use the definitions
\[
 T_K=\sum_{e\in\partial_EK}\sigma_{u_e},\quad
 Q_H(K)=\langle T_K^2\rangle_H,\quad
 M_H=\sum_{z\in H}w_R(z)\sigma_z,\quad
 \lambda_R a_R(K)=\langle M_HT_K\rangle_H.          \tag{OHT12}
\]
All expectations on the right are in the actual zero-field free state of this fixed hole. If several cut edges meet the same u, its coefficient in T_K is that multiplicity. The cut is finite; |T_K| is bounded by its edge count, and |M_H|<=W_R. This supplies every finite-field derivative and power-series interchange below at fixed R,K.

For t>=0 define an actual Gibbs tilt of that hole state by
\[
 Z_K(t)=\langle e^{t\beta T_K}\rangle_H,
 \qquad
 m_K(t)=\frac{\langle M_H e^{t\beta T_K}\rangle_H}{Z_K(t)}.
 \quad m_K(0)=0,\quad m_K'(0)=\beta\lambda_R a_R(K). \tag{OHT13}
\]
Its field at u is t beta times the actual number of edges from u to K. At t=1 this is the usual Ising cavity obtained by pinning all spins of K plus in the full spin model. That identification holds first in finite free volumes; the fixed finite pin event has positive probability, so the same identification passes to the fixed free infinite state. Equivalently, the finite cut tilt above directly defines the limit, since its density is bounded above and below at fixed K.

The spin pin event and the original complete integer-current record are different conditionings. Here m_K is only a deterministic comparison functional of K. It is **not** asserted to be the original physical root response, the conditional mean under the full current record, or a sampled observer. In particular, the GRM/CMU full-field rho marginal is not a density formula for this pinning event.

## 2. The forward inequality has the opposite direction from the desired load bound

The finite correlation input is DSS Corollary 1.3, Cov_g(sigma_u,sigma_v)<=G_0(u,v), valid for ferromagnetic finite graphs with external fields. The primary model, exact statement, GHS qualification and full corollary derivation were checked; their scope is recorded in `sources/dss-operative-scope.md`. Its strictly high-temperature spatial-mixing consequences are not used here. GHS on the nonnegative field ray gives the same forward direction as the following direct covariance contraction.

With nonnegative source coefficients, FKG gives m_K'(t)>=0, while the covariance upper bound gives
\[
 0\le m_K'(t)
   =\beta\operatorname{Cov}_{H,t\beta T_K}(M_H,T_K)
   \le\beta\langle M_HT_K\rangle_H
   =\beta\lambda_R a_R(K).
\]
Integrating the derivative from zero to t proves
\[
 \boxed{\quad 0\le m_K(t)\le t\beta\lambda_R a_R(K),
 \qquad t\ge0.\quad}                                  \tag{OHT14}
\]
Thus an upper bound on m_K(1) cannot be inserted into OHT14 to obtain an upper bound on a_R. The valid rearrangement is a_R>=m_K(1)/(beta lambda_R). This explicitly rejects that inference; it does not assert that every other approach to the load must fail.

The same covariance contraction for T_K against itself gives
\[
 \frac{d^2}{dt^2}\log Z_K(t)
 =\beta^2\operatorname{Var}_{H,t\beta T_K}(T_K)
 \le\beta^2 Q_H(K).
\]
Because log Z_K(0)=0 and its first derivative at zero vanishes,
\[
 1\le Z_K(t)\le\exp\{t^2\beta^2Q_H(K)/2\}.          \tag{OHT15}
\]
Both inequalities retain the zero-field cut-spin energy. There is no R- or K-independent bound for Q_H in the adopted inputs.

## 3. A quantitative reverse bound, with its exact price

Global spin reversal in the free hole gives
\[
 \langle M_H e^{t\beta T_K}\rangle_H
 =\langle M_H\sinh(t\beta T_K)\rangle_H
 \ge t\beta\langle M_HT_K\rangle_H.                 \tag{OHT16}
\]
For completeness, the last inequality is justified coefficient by coefficient. In a finite zero-field ferromagnet, the expansion of each edge Boltzmann factor as cosh(J)[1+tanh(J)sigma_x sigma_y] expresses every spin-product moment as a quotient with a positive denominator and a numerator that is a sum of nonnegative edge weights with the prescribed odd-degree set. Repeated spins reduce by sigma_x²=1. Consequently every coefficient of M_H T_K^{2n+1} has nonnegative expectation. The sinh series may therefore be bounded below by its linear term. The argument passes through fixed finite-source/free-volume limits, and the summable full source by dominated convergence. No configuration-enumeration program is used.

Dividing OHT16 by the **upper** partition-function bound OHT15 and combining with OHT14 proves the genuine two-sided comparison
\[
 \boxed{\quad
 t\beta\lambda_R a_R(K)e^{-t^2\beta^2Q_H(K)/2}
 \le m_K(t)\le t\beta\lambda_R a_R(K),\qquad t\ge0.
 \quad}                                                   \tag{OHT17}
\]
For nonempty cut Q_H>0. Choose t_*=min{1,1/(beta sqrt(Q_H))}; monotonicity gives m_K(1)>=m_K(t_*), and t_*² beta² Q_H<=1. Hence
\[
 \boxed{\quad
 \frac{m_K(1)}{\beta\lambda_R}
 \le a_R(K)
 \le \sqrt e\,\frac{m_K(1)}{\lambda_R}
       \max\{\beta^{-1},\sqrt{Q_H(K)}\}.
 \quad}                                                   \tag{OHT18}
\]
The reverse bound has the explicit constant sqrt(e), and the required geometric factor is sqrt(Q_H), not an unrecorded constant depending on the root. For an empty cut, T_K=Q_H=m_K=a_R=0; OHT17–18 still hold, with no reciprocal of Q_H taken. The value t_* is an analytical interpolation parameter depending on a fixed root, not a modified original current or IRM continuation.

For the original finite measure mu_R(A)=E_P[jX1_A], any q>=0 and L>=0 therefore give the rigorous event reduction
\[
 \mu_R(a_R>L)
 \le \mu_R(Q_H>q)
 +\mu_R\!\left(
   \frac{m_K(1)}{\lambda_R}>
   \frac{L}{\sqrt e\max\{\beta^{-1},\sqrt q\}}
 \right).                                                \tag{OHT19}
\]
This is not a paid tail bound: neither right-hand tail is controlled by the adopted GRM/CMU statements for random K. It shows exactly what would have to be supplied if a cavity argument were used to establish the tightness needed in OHT10. Replacing the auxiliary pinned-spin functional m_K with a moment of the actual colored-current graph requires an additional law comparison, not a relabeling.

## 4. Why Binder collapse does not remove this price

The original deficit is delta_R=(3V_R²-E M_R⁴)/(2V_R²), at the fixed coupling beta_c. Its already paid amplitude consequence kappa_R²<=C_amp delta_R is the one used by OCP and the first checkpoint. It is not a distance from critical temperature or a uniform spectral gap on the random hole.

At fixed R,K the cavity is analytic and odd, so the exact small-field expansion starts as
\[
 m_K(t)=t\beta\lambda_R a_R(K)
 +\frac{t^3\beta^3}{6}\kappa_{4,H}(M_H,T_K,T_K,T_K)
 +O_{R,K}(t^5).                                         \tag{OHT20}
\]
The mixed hole cumulant is in a different source direction from the global Gaussian fourth cumulant defining delta_R. No adopted theorem bounds it uniformly by that global deficit while allowing the actual growing cut and its multiplicities. The remainder is likewise only a fixed-R,K statement. Using delta-collapse to interchange this expansion with a sequence of growing random roots would require precisely a new uniform geometric/mixed-source estimate.

The other elementary comparison, already proved as OHT11, is kappa_R² a_R²<=Q_H(K). Putting it into the OCP score ceiling costs E[jXQ_H], with no vanishing kappa² left over. GRM's Gaussian-weighted root and pool moments and its complete-field rho moments do not bound this unit-cut-weight correlation energy. F_H<=lambda and degree at most six give only a_R<=|partial_E K|<=6|K|. A bound for W_K/lambda cannot be substituted for the unweighted cardinality of a potentially far-reaching root.

Even a fixed-root spin-pinning comparison has root-dependent conditioning cost. The local finite-energy bound at degree six gives P_G(sigma_K=+) >= (1+exp(12 beta_c))^{-|K|}; this ensures positivity for fixed K, but does not give a uniform lower probability over growing roots. The corresponding conditional spin law cannot be averaged over the original jX-weighted current root while dropping that dependence. This argument is only a warning about an invalid law substitution; no inverse-probability bound is inserted into a claimed tail estimate.

## 5. What this audit actually pays

The first checkpoint pays a new application of existing moments: high-load actual coalescence cannot be concentrated on events of vanishing original jX mass, j mass or probability. Its constants are explicit, and it upgrades OCP's score-tail necessity without creating a floor. It also proves that an independently established load-tightness theorem would eliminate this root-coalescence route under collapse.

The present checkpoint pays the actual finite-hole cavity calculus and the reverse comparison OHT18. It rules out reversing GHS's forward inequality at no cost. The remaining geometric quantities in OHT19 are exposed rather than assumed bounded. The source inequalities themselves retain GKS/GHS/DSS attribution; no new general correlation theorem is claimed.

This does not prove that a_R is tight or nontight in the genuine 3D experiment, does not prove a positive high-load weighted floor, and does not upper-bound the entire original full-pool scalar J. The OCP low-load formulas and OWC spread/coalescence saturation comparison remain expressly credited old results. No theorem from NR's ongoing high-load contact investigation or from any new PE author comparison was read or adopted.

All steps are hand-derived. Only this new investigation directory is written; original OCP/PE/NR objects remain read-only. The scope and actual source reads are recorded separately. These two research checkpoints have zero independent-review votes and require a separate whole nonauthor review before being counted as reviewed new work. The original non-Gaussian critical conformal-limit target remains OPEN.
