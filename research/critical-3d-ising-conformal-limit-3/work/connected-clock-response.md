# Connected fourth-response clock under actual cooling

Written 2026-10-12 from the clean batch baseline `5bde89b9`. The complete [entry](../ENTRY.md) was reread. The already established energy/insertion overlap, posterior-length budget, and finite-flow bound are not rederived here. The new conclusions concern the actual raw fourth deficit along the unchanged local cooling path, with its original critical source normalization.

For a fixed smooth envelope \(g\) that is strictly positive at every endpoint of the cooled edges, the previous extensive clock improves to the critical susceptibility scale:

\[
\boxed{
0\le-\frac{d}{d\theta}\log\Delta_g(\theta)\le C_g\chi_N,
\qquad
D_g e^{-C_g\chi_N\theta}\le\Delta_g(\theta)\le D_g,
\qquad 0\le\theta\le1.}
\tag{1}
\]

Here \(\Delta_g(\theta)=-\kappa_{4,Q_\theta}(X_g)\), \(D_g=\Delta_g(0)\), and \(X_g\) retains its original critical variance normalization. The actual energy and cooling set are unchanged. The clock is \(\chi_N\le CN^2\), replacing the preceding \(O(N^3)\) bound, without a lower bound on the changing covariance or a positive classical-amplitude assumption.

The original compact probe \(f\), which may vanish on that boundary shell, instead satisfies the uniform estimate

\[
\boxed{
0\le-\Delta_f'(\theta)
\le C_f\chi_N\Delta_f(\theta)^{3/4}D_f^{1/4},
\qquad
\Delta_f(\theta)\ge D_f(1-C_f\chi_N\theta)_+^4.}
\tag{2}
\]

The distinction between (1) and (2) is retained. The envelope is an additional comparison observable; it does not replace the original probe defining \(\theta_N^*\).

A separate [connected four-charge component theorem](connected-clock-component.md) bounds a local clock covariance by the probability that its exact source component meets the local insertion. Its proof pays the product-of-means subtraction by conditioning on the component and comparing the genuine sourceless exterior. This provides a connected refinement of the earlier uncentered flow ratio, but not a positive lower bound or a susceptibility-scale bound for that component's mass.

## Actual state and normalization

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\), and retain the original fixed buffered cube \(B_N\), all native edges meeting it, and the actual bounded local tilt:

\[
F_B=\{\{u,v\}:u\sim v,\ \{u,v\}\cap B_N\ne\varnothing\},
\qquad Y_B=V(F_B),
\qquad E_B=\beta_c\sum_{e\in F_B}\sigma_e,
\]

\[
\frac{dQ_\theta}{d\mu}
=\frac{e^{-\theta E_B}}{\mu e^{-\theta E_B}},
\qquad 0\le\theta\le1.
\tag{3}
\]

For a nonzero nonnegative finite source \(a\), fixed throughout this path, write

\[
X_a=\sum_ua_u\sigma_u,
\qquad
\Delta_a(\theta)=-\kappa_{4,Q_\theta}(X_a),
\qquad
F_{a,u}(\theta)=E_\theta(X_a\sigma_u),
\qquad
H_{a,u}(\theta)=-\kappa_{4,Q_\theta}(X_a,X_a,X_a,\sigma_u).
\tag{4}
\]

The physical probes below use their original critical variances to choose \(a\); no \(Q_\theta\)-variance renormalization is made. For fixed \(N\), all these sources have finite support, so all expectations and coupling derivatives are bounded local expressions.

Let \(\mathcal Q_\theta(A,B,C,D)=-\kappa_{4,Q_\theta}(A,B,C,D)\) for nonnegative spin sources, and put \(q_\theta(A)=\mathcal Q_\theta(A,A,A,A)^{1/4}\). The inherited DSS contraction gives the positive-source inequalities

\[
\mathcal Q_\theta(A,B,C,D)
\le q_\theta(A)q_\theta(B)q_\theta(C)q_\theta(D),
\qquad q_\theta(A+B)\le q_\theta(A)+q_\theta(B).
\tag{5}
\]

The adopted entrywise fourth sign gives \(H_{a,u}\ge0\) and \(\sum_ua_uH_{a,u}=\Delta_a\). Raw fourth-deficit monotonicity gives \(0\le\Delta_a(\theta)\le\Delta_a(0)\). Repeated labels also give \(\Delta_a(\theta)\ge2\sum_ua_u^4>0\), so its logarithm and fourth root are well defined at every fixed source scale.

## A source-sensitive connected derivative

For any pair \(e=\{u,v\}\), including a pair that is not an interaction edge, let
\(C_e^{(a)}=\partial_{J_e}[-\kappa_4(X_a)]\) at the current law. The exact product-cumulant identity and the adopted narrow mixed-sixth sign give

\[
\begin{aligned}
0\le C_e^{(a)}
&=4(F_{a,v}H_{a,u}+F_{a,u}H_{a,v})
-\kappa_6(X_a,X_a,X_a,X_a,\sigma_u,\sigma_v)\\
&\le4(F_{a,v}H_{a,u}+F_{a,u}H_{a,v}).
\end{aligned}
\tag{6}
\]

These are connected cumulants and normalized coupling derivatives. The mixed-sixth input, including repeated labels and arbitrary nonnegative pair couplings, is the explicitly scoped theorem already adopted in [collective-thermal-response.md](collective-thermal-response.md#source-sensitive-thermal-upper-bound). No eighth-cumulant sign or general higher-cumulant monotonicity is assumed.

Summing (6) over the actual cooled edges proves

\[
0\le-\Delta_a'(\theta)
\le4\beta_c\sum_ub_{a,u}(\theta)H_{a,u}(\theta),
\qquad
b_{a,u}(\theta)=\sum_{v:\{u,v\}\in F_B}F_{a,v}(\theta).
\tag{7}
\]

The coefficient \(b_{a,u}\) is exactly zero outside \(Y_B\). Each native edge contributes its two endpoint terms once. Define the deterministic original-law majorant

\[
L_N(a)=\max_{u\in Y_B}\frac{b_{a,u}(0)}{a_u},
\tag{8}
\]

when \(a_u>0\) throughout \(Y_B\). GKS gives \(F_{a,u}(\theta)\le F_{a,u}(0)\). Therefore (7), source positivity, and the exact contraction in (4) give the general multiplicative inequality

\[
\boxed{0\le-\Delta_a'(\theta)
\le4\beta_cL_N(a)\Delta_a(\theta).}
\tag{9}
\]

One may retain the smaller actual ratio \(\max_{u\in Y_B}b_{a,u}(\theta)/a_u\) under the time integral. The uniform bound (9) needs only the original critical two-point function.

## Susceptibility clock for the positive envelope

Choose a fixed \(0\le g\in C_c^\infty\) bounded below by \(m_g>0\) on a neighborhood of all scaled sites of \(Y_B\). Set

\[
V_{g,N}=\mu\left(\sum_xg(x/N)\sigma_x\right)^2,
\qquad a_{g,u}=g(u/N)/\sqrt{V_{g,N}},
\qquad X_g=\sum_ua_{g,u}\sigma_u.
\]

Let \(M_g=\|g\|_\infty\), and choose a fixed \(R_g\ge1\) containing every displacement between the energy endpoints and the source support. With the original critical susceptibility sum

\[
\chi_R=\sum_{|z|_\infty\le R}G_c(z),
\]

GKS gives, uniformly at the needed endpoints,

\[
F_{g,v}(\theta)\le F_{g,v}(0)
\le\frac{M_g\chi_{R_gN}}{\sqrt{V_{g,N}}}.
\]

Degree six and the positive envelope floor consequently give

\[
L_N(a_g)\le\frac{6M_g}{m_g}\chi_{R_gN}.
\tag{10}
\]

The normalization cancels exactly in this ratio. Equation (9) thus proves, with \(K_g=24\beta_cM_g/m_g\),

\[
0\le-\Delta_g'(\theta)
\le K_g\chi_{R_gN}\Delta_g(\theta),
\]

\[
\boxed{D_g e^{-K_g\chi_{R_gN}\theta}
\le\Delta_g(\theta)\le D_g.}
\tag{11}
\]

The inherited fixed-ratio susceptibility comparison \(\chi_{R_gN}\le C_g\chi_N\), recorded in [native-critical-rate.md, (W3)](native-critical-rate.md#relative-free-box-capture-without-a-classical-lower-amplitude), proves (1). The infrared bound gives \(\chi_N\le CN^2\) without choosing the sign of \(A_c\).

This is a statement about the same energy \(E_B\) and the same actual \(Q_\theta\) as before. The envelope may extend outside the cooled cube. Its original critical variance is still the denominator at every \(\theta\), including \(\theta=1\). At that endpoint (6)–(11) are obtained by continuity from nonnegative couplings; no positive lower bound on the cooled native coupling is needed for this argument.

## Original compact source without an endpoint floor

For the original \(f\), retain \(a_{f,u}=f(u/N)/\sqrt{V_N}\), \(X_f=X\), and \(D_f=\Delta_f(0)\). The ratio in (8) need not be finite because \(f\) may vanish on the cooling boundary. The following argument pays that issue instead of imposing a new source hypothesis.

For an integer translation \(z\), let \(X_{f,z}=\sum_ua_{f,u-z}\sigma_u\), with the same original normalizer. Critical translation invariance gives \(-\kappa_{4,\mu}(X_{f,z})=D_f\), and the actual cooled couplings lie below the critical ones. Thus

\[
q_\theta(X_{f,z})\le D_f^{1/4}
\quad\text{for every }z,\theta.
\tag{12}
\]

Choose the finite nonnegative kernel

\[
k_N(z)=\mathbf1_{\{|z|_\infty\le C_fN\}}
\sum_{|e|_1=1}G_c(z+e),
\]

with \(C_f\) large enough to retain every displacement between the source and \(Y_B\). It satisfies

\[
b_{f,u}(\theta)\le(k_N*a_f)_u,
\qquad \sum_zk_N(z)\le C_f\chi_N.
\tag{13}
\]

Outside \(Y_B\), the left side is zero. Let \(Y_{f,\theta}=\sum_ub_{f,u}(\theta)\sigma_u\). Source order, (5), and (12) give

\[
q_\theta(Y_{f,\theta})
\le\sum_zk_N(z)q_\theta(X_{f,z})
\le C_f\chi_ND_f^{1/4}.
\tag{14}
\]

Equations (7), (5), and (14) prove the first bound in (2). Integrating
\(\frac{d}{d\theta}(\Delta_f/D_f)^{1/4}\ge-C_f\chi_N\)
proves its second bound, after absorbing the factor four into the constant. The translated probes are comparison observables in the same actual law. No translation of \(Q_\theta\), variance renormalization, or homogeneous replacement of its critical exterior is used.

## Local pair part of the negative response

Let \(\alpha=(y,i)\), \(y\in Y_B\), \(i\sim y\), and \(L_\alpha=\mathcal N(y)\setminus\{i\}\), as in the existing insertion. For its actual regrouped coefficients \(0\le r_{\alpha,P}\le4\), define

\[
\mathcal P_a(\theta)
=\sum_\alpha\sum_{\substack{P\subset L_\alpha\\|P|=2}}
r_{\alpha,P}C_P^{(a)}.
\]

Every pair has distance at most two and every endpoint occurs with bounded multiplicity. Summing (6) now produces \(\sum_u\widetilde b_{a,u}H_{a,u}\), where \(\widetilde b_{a,u}\) is bounded by a fixed sum of source potentials within distance two. Its support is only one lattice shell beyond \(Y_B\). The truncated-kernel construction in (13) therefore applies with another fixed constant. It follows that

\[
\boxed{\mathcal P_f(\theta)
\le C_f\chi_N\Delta_f(\theta)^{3/4}D_f^{1/4}.}
\tag{15}
\]

If the fixed envelope \(g\) is positive on this additional shell, the pointwise coefficient domination from (10) instead gives

\[
\boxed{\mathcal P_g(\theta)\le C_g\chi_N\Delta_g(\theta).}
\tag{16}
\]

A positive macroscopic neighborhood in the envelope construction already covers the extra lattice shell for all large \(N\). The probe labels in (15)–(16) matter: (16) is not asserted for an original compact \(f\) lacking that positivity.

For example, through the original crossover,

\[
\int_0^{\theta_N^*}\mathcal P_f(\theta)\,d\theta
\le C_f\chi_ND_f^{1/4}
\int_0^{\theta_N^*}\Delta_f(\theta)^{3/4}\,d\theta
\le C_f\chi_N\theta_N^*D_f.
\tag{17}
\]

This improves the preceding \(N^3\theta_N^*D_f\) estimate for the pair term. The complementary previously paid bound \(\int\mathcal P_f\le C(1-b_*)\) may still be smaller. No established rate forces the new right side to vanish at \(\theta_N^*\).

## Connected component refinement and remaining requirement

The [four-charge component proof](connected-clock-component.md) uses the exact \(\mathbb Z_4\) edge weights
\(a_0=\cosh^2J\), \(a_1=a_3=\sinh J\cosh J\), \(a_2=\sinh^2J\).
Each nonconstant charge produced by four positive source labels has all its charged vertices in one nonzero-current component. The coincidence patterns \(1+1+1+1\), \(2+1+1\), \(2+2\), and \(3+1\) remain connected because no proper subset has total charge zero modulo four. Four copies of a single site give a constant character; assigning that term the empty component retains the actual \(\Delta_a\) normalizer and its zero connected response.

When this source component avoids the fixed local flow supporting a pair or quartet insertion, its exterior is the actual sourceless current on the deleted graph. Clock-character coupling monotonicity bounds that exterior expectation by the full-graph expectation. This pays the product-of-means subtraction and leads to a bound by \(\Delta_a\) times a local hitting probability, rather than merely by \(\Delta_a\). The finite-volume statement retains its exact current normalizer; any infinite-volume use retains the limiting occupation bound specified in that proof, without postulating a new localized infinite current record.

The resulting component mass controls the complete negative clock term, including the quartet term \(\Lambda_C\). Equations (15)–(16) give a separate susceptibility-scale bound for the pair part using the mixed-sixth sign. The quartet is an eight-label connected covariance and is not covered by that sixth-order identity. Neither a susceptibility-scale upper bound nor a nonzero lower bound for the required four-charge component occupation has been proved here.

The full-spin energy/insertion overlap also does not automatically supply an observed nonquadratic lower bound. For the actual noisy record \(Z\), its exact decomposition retains
\(\operatorname{Cov}(E,T)=\operatorname{Cov}(E[E\mid Z],E[T\mid Z])+E\operatorname{Cov}(E,T\mid Z)\).
The conditional term remains uncontrolled. Conditioning on a Gaussian source observation introduces the negative quadratic interaction \(-X^2/(2\varepsilon^2)\), so the positive FK completion argument cannot simply be applied to that posterior.

The new paid information is therefore a connected component localization formula, a genuine \(\chi_N\) multiplicative clock for an unchanged positive envelope, the original-source fourth-root clock, and the improved local pair budget. No positive negative-response floor, true crossover energy uniform integrability, or completion of the original non-Gaussian conformal-limit target is claimed.
