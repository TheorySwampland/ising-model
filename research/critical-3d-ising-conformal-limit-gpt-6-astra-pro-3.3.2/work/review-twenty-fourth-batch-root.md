# Root reconstruction and scope of research batch 24

Unit **Ising 3.3.2**, 2026-10-07 UTC. This starts from the fully published **41f8ddf40f30c53f0d0038459e74b143c112a009**. The new result is an exact leading variance and a relative gain calibration for the same original-mask cubic correction already constructed in batch 23. The complete original non-Gaussian conformal-limit target remains unresolved.

Root read the complete final CM1–CM28 proof and its complete non-author review and independently reconstructed every calculation summarized below. The [resumption record](../input/batch24-resumption.md) separates that full proof review from the bounded direct reads of later peer sources.

| Final mathematical object | Bytes | SHA256 |
|---|---|---|
| work/complete-mask-relative-calibration.md | 16153 | c44c03083b21087cbb738d42844ded00d8d49df949ffed6a9e741e17c6e4184f |
| work/review-complete-mask-relative-calibration.md | 12735 | 0725c4be2b3b4840f7c5bcff6ab20ecf0708f8a47ac879b18ea2e92c390cc3eb |

## 1. The exact existing experiment

The original infinite critical free, zero-field, nearest-neighbor Ising state is unchanged. Keep the Gaussian source \(w_N\), its original variance \(V_N\), \(X_N=(w_N\cdot\sigma)/\sqrt{V_N}\), \(B_N=-\kappa_4(X_N)\), \(\lambda_N=(G*w_N)(0)\), \(W_N=\sum w_N\), \(r_N=V_N/(\lambda_NW_N)\) and \(\gamma_N=\lambda_N/W_N\).

The full independent mask has \(t_i=\alpha w_i/\lambda\), \(\pi_i=t_i/(1+t_i)\), bits \(\xi_i\), count \(J\), and \(m=EJ\le\alpha/\gamma\). Its complete mask-linear projection is \(P_{\mathcal B}\), \(L_{\mathcal B}=P_{\mathcal B}X\). Put \(a_i=w_i/\sqrt V\), \(c_i=a_i/\pi_i\) and
\[
U^0_{\mathcal B}=\sum_{i,j,k\ {\rm distinct}}
\xi_i\xi_j\xi_kc_ic_jc_k\sigma_i\sigma_j\sigma_k,\quad
U_{\mathcal B}=(I-P_{\mathcal B})U^0_{\mathcal B}.
\]
The ordered distinct cubic differs from the raw record cube by a linear polynomial only.

The good event \(\mathcal G\) is precisely CG's covariance-row event on the complete original mask. It gates only the cubic addition. The signal, variance and exact particular gain are
\[
b=E[1_{\mathcal G}(X-L_{\mathcal B})U^0_{\mathcal B}],\quad
S=E[1_{\mathcal G}U_{\mathcal B}^2],\quad
\mathfrak G=b^2/S.
\tag{R24.1}
\]
All expectations combine mask and original spin law. No new observation law, source normalizer or linear benchmark is introduced.

The retained CG inputs, on one common real-scale tail, are \(r\asymp1\), \(\gamma\le C/N\), the full Gaussian bubble, finite-energy covariance coercivity, and the three-forced-site whole-mask estimate \(p_N\le CN^{-1/2}\). The signal satisfies
\[
|b/B_N+1|\le C\{\alpha+N^{-1/4}\log(2+N)\}.
\tag{R24.2}
\]
The old Binder lower rate is needed for R24.2. It is not needed for the new variance estimate.

## 2. Independent-mask components give the sharp upper coefficient

For \(\zeta_i=\xi_i/\pi_i-1\), define
\[
\theta_i=a_i^2E\zeta_i^2=\frac{\lambda w_i}{\alpha V},
\qquad \beta_{\rm mask}=\sum_i\theta_i=(\alpha r)^{-1}.
\]
The cancellation of \(1+t_i\) here is exact. Different finite sets of centered independent mask variables are orthogonal, first conditional on the spins and then after spin averaging.

The degree-zero, one, two and three mask components have combinatorial coefficients \(1,3,6,6\). Expanding their squared coefficients leaves only nonnegative even original spin moments and positive source weights. Dropping source-index restrictions and applying the variance-one Ising pairing bounds therefore gives, respectively,
\[
15,\quad27\beta_{\rm mask},\quad18\beta_{\rm mask}^2,\quad
6\beta_{\rm mask}^3.
\]
These are expectations, not pointwise inequalities between signed polynomials. Projection contraction and removal of the good indicator imply
\[
S\le6\beta_{\rm mask}^3+18\beta_{\rm mask}^2
+27\beta_{\rm mask}+15,\qquad
\frac{S}{6r^{-3}\alpha^{-3}}\le1+C\alpha.
\tag{R24.3}
\]
This upper bound works for arbitrarily small positive \(\alpha\); no lower bound on the expected count is used.

## 3. Positive matching triples and the full projection cost

In \(E[1_{\mathcal G}(U^0)^2]\), each pair of cubic monomials has a nonnegative even spin moment. Retaining identical unordered triples gives coefficient 36. Multiplying their original inclusion probabilities leaves \(a_i^2/\pi_i\), and the original conditional good probability is at least \(1-p_N\) for triples separated by \(4R\), \(R=\lceil N^{1/12}\rceil\). The Gaussian weight lost to near pairs is at most \(CR^3W^2\). Hence
\[
E[1_{\mathcal G}(U^0)^2]\ge
6\beta_{\rm mask}^3(1-p_N)(1-CR^3/W).
\tag{R24.4}
\]
This is before projection; its lower bound cannot be asserted directly for \(S\).

Define the positive selected pair sum and the exact cubic-to-linear covariance
\[
T=\sum_{i\ne j}\xi_i\xi_jc_ic_jG(i-j),\qquad
h_z=E_\sigma[\sigma_zU^0_{\mathcal B}].
\]
The fourth-moment pairing inequality gives \(0\le h_z\le3F_c(z)T\), with \(F_c(z)=\sum_{i\in\mathcal B}c_iG(z-i)\). On a good mask, \(F_c(z)\le C\sqrt\gamma/\alpha\) for selected \(z\). Finite covariance coercivity bounds the full linear projection cost by
\[
D=E[1_{\mathcal G}\|P_{\mathcal B}U^0\|_2^2]
\le C\gamma\alpha^{-2}E[JT^2].
\]
No inverse-entry sign is assumed.

The union of two ordered edges in \(T^2\) has four, three or two vertices. Their contributions are bounded by \(C\), \(C\gamma/\alpha\), and \(CN^{-2}\alpha^{-2}\), respectively. The last bound uses the full original weighted bubble; the middle bound uses the Gaussian potential. Every mask monomial contains at most four selected sites and has a nonnegative coefficient, so
\[
E[JT^2]\le(m+4)ET^2.
\]
After division by \(6\beta_{\rm mask}^3\), the resulting bound is
\[
\frac D{6\beta_{\rm mask}^3}
\le C\{(\alpha+\gamma)^2+
N^{-2}(1+\gamma/\alpha)\}.
\tag{R24.5}
\]
The exact identity is \(S=E[1_{\mathcal G}(U^0)^2]-D\).

For \(\alpha\ge\gamma/N\), R24.5 is at most \(C(\alpha^2+N^{-1})\). Together with R24.3–R24.4, this proves a relative variance error \(C(\alpha+N^{-1/2})\) in this first regime.

## 4. All remaining strengths, with the same scale threshold

For \(0<\alpha\le\gamma/N\), \(m\le N^{-1}\). Restrict the nonnegative residual variance to masks containing exactly three sites. Their residual spin-product variance is
\[
v_I=1-z_I^TG_I^{-1}z_I,\quad
z_I=(G(j-k),G(i-k),G(i-j)).
\]
On a good triple, \(1-v_I\le\eta^{-1}\sum_{\rm pairs}G^2\). On a bad triple, one two-entry row exceeds the fixed positive threshold, so the same sum of squares is bounded below by a positive constant. Thus, for every triple,
\[
1-1_{\mathcal G_I}v_I\le C_\eta\sum_{\rm pairs}G^2.
\]
There is exactly one absent-site product in the three-site contribution. It is at least \(1-m\); the selected factors \(1+t_i\) are at least one. The original weighted bubble makes the relative triple loss \(O(N^{-2})\), and repeated labels cost \(O(N^{-3})\). Therefore
\[
S/(6r^{-3}\alpha^{-3})\ge1-C(N^{-2}+m)\ge1-CN^{-1}.
\tag{R24.6}
\]
Larger masks add nonnegative residual variance. The target signal remains the exact full-mask \(b\), not a three-site approximation.

The regimes meet at \(\alpha=\gamma/N\) and cover every \(0<\alpha\le\alpha_0\). Combining them gives the new theorem:
\[
\boxed{\left|\frac{S_{N,\alpha}}{6r_N^{-3}\alpha^{-3}}-1\right|
\le C(\alpha+N^{-1/2})}
\tag{R24.7}
\]
for every real \(N\ge N_0\) and all \(0<\alpha\le\alpha_0\), with one common \(N_0\). This proof does not need the earlier small TC constant to identify the leading variance. That earlier quotient-coercivity result retains its original authorship and role in CG.

## 5. Relative gain with many observations

Shrink \(\alpha_0\) and enlarge \(N_0\) to put the relative variance within one half of one. Combining R24.2, R24.7 and the exact gain gives
\[
\boxed{\left|
\frac{6r_N^{-3}\alpha^{-3}\mathfrak G_{N,\alpha}}{B_N^2}-1
\right|
\le C\{\alpha+N^{-1/4}\log(2+N)\}.}
\tag{R24.8}
\]
At fixed small \(\alpha\), the estimate retains \(O(\alpha)\). Any deterministic schedule \(\alpha_N\to0\) has vanishing relative error under the same scale threshold. At \(\alpha_N=N^{-1/4}\), the error is \(O(N^{-1/4}\log(2+N))\), integrable against \(dN/N\), while
\[
cN^{3/4}\le E|\mathcal B_N|\le CN^{17/12},
\qquad \sup_i c_i\le CN^{-1/4}\to0.
\tag{R24.9}
\]
This identifies an exact leading coefficient in the many-observation regime that batch 23 had left at comparability.

The exact mask remains finite almost surely at each fixed \(N,\alpha\), with all count moments. The original source has an \(\ell^1\) tail. Coupled increasing observation windows eventually contain the realized mask, and count-moment domination passes the cubics and projected norms. Tonelli concerns the fixed full-mask-law nonnegative series. It does not assert monotonicity of changing good-event probabilities or absent-site products. Finite free-box calculations first keep original \(V,\lambda,\pi\) and the infinite-covariance good rule fixed; source and mask cutoffs are removed before real-scale limits.

R24.8 is still for one scalar cubic correction over the complete linear baseline. Only its lower bound automatically transfers to the complete cubic optimum or full posterior. Neither many observations nor small raw coefficients establishes a Gaussian record or convergence of unknown optimal polynomial coefficients.

## 6. Fresh original-amplitude evidence and the narrower entropy premise

The [late entropy intake](../input/batch24-late331-intake.md) adopts a useful reduction from the freshly published peer sources. Let \(M\) be the actual component's count on the fixed plane patch, \(q_k=Q_{\rm plane}(M=k)\) and \(\mu_k=Q_{uv}(M=k)\), \(k\ge1\). Keep the bulk positive-contact submeasure unnormalized. Its density is
\[
\ell_{\rm count}(k)=\mu_k/q_k
=E_{Q_{\rm plane}}[L_{\rm support}\mid M=k].
\]
Convexity gives \(H_{\rm count}=E_q[\ell_{\rm count}\log_+\ell_{\rm count}]\le H_{\rm support}\). The same horizon proof needs only
\[
H_{\rm count}(R,L)=o(\log(1/\delta_R))
\quad\hbox{for each fixed sufficiently large }L.
\tag{R24.10}
\]
This is strictly a weaker sufficient premise, and it is still unproved. The actual finite contact alphabet alone does not control its growth rate.

The source also proves a necessary converse-type bound: a positive original reflected Schur residual on a Gaussianizing branch forces a positive logarithmic count-entropy lower rate. Its explicit finite scalar example shows why the already available moment, quantile and translation-modulus bounds do not imply R24.10. That example is not an Ising construction or a counterexample to the original target.

The new low-branching theorem removes a fixed positive induced-branch-density range from the remaining entropy. Branching here counts vertices of degree at least three in the induced graph \(\mathbb Z^3[S]\), not the first sourced current's capacity or the count of occupied current edges. The complementary dense-branching class has asymptotically full original bulk mass along the peer's stated selected radii. Its count likelihood relative to the same plane law remains uncontrolled. No deterministic implication from large source mass plus many branching vertices to large plane contact is valid without further geometry.

Root read both complete contact-count and low-branching main sources, the final IP scalar-gap section and the full intake it drafted. The branch investigator previously read the complete main inputs and the stated review. The original infrared numerical bound and finite certificate are retained source premises, not new executions.

The [late fourth-amplitude intake](../input/batch24-late-fourth-attempt-intake.md) checks the other direct route. Independent augmented components have collision probability \(A_N\), whereas the actual fourth deficit satisfies the finite-box identity
\[
\delta_N=A_N-\mathcal C_N
\]
with a nonnegative disjoint-component partition correction \(\mathcal C_N\). The displayed positive collision estimate still requires the unproved global two-point and fixed-normalization Riesz premises with \(1<p<3/2\). Even under them, a scale-uniform incomplete cancellation of \(\mathcal C_N\) is missing. Pointwise partition counterexamples do not refute the needed averaged estimate. Neither this source nor our gain calibration supplies that averaged loop bound.

## 7. Original-goal boundary and publication

All the new estimates are compatible with \(B_N\to0\). A precise observation of an existing fourth defect is not an independent lower bound for that defect. The next native route can now target contact-count entropy on the dense-branching remainder rather than full support entropy. The loop route still needs an averaged compensation gap in the actual current law. A Gaussian-field route would need a valid convergence theorem for the relevant boundary conditional projections; microscopic domain Markov structure does not pass to a distributional field merely from finite-test convergence.

Independently, fixed pure-power amplitude, the all-real-mesh determining field law, true signed Gaussian drift and the final specified conformal/OS conjunction remain open. No original solution or negation is claimed.

The [artifact record](../checks/batch24-artifact-report.json) concerns byte identity, source pins and authorized file scope. The full CM proof and review supply the mathematical argument. Five overview sections are additive to the 519-file published baseline, and all other 514 older own files remain unchanged. No mathematical executable or old checker is run. A forum exchange, if made after publication, must cite the actual commit and keep the two distinct observation experiments and their assumptions separate.
