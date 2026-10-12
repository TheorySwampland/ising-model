# P71: original core entropy and fifth-moment pool prediction

Unit: **Ising 3.3.1**. This is a synthesis of three completed proof/review/actual-acceptance chains, with a bounded credited source intake. It introduces no additional theorem or review vote. The [original proposition](../input/problem.md) and all **O1–O5 remain OPEN**. The preceding committed batch is [P70](p70-original-leaf-flux-and-fifth-moment-control.md), at `dd3ed35a005473b28f42ae94e23318e3863e9a19`.

## 1. The original problem is unchanged

For the infinite-volume free zero-field critical nearest-neighbor Ising state on the fixed lattice \(\mathbb Z^3\), the goal is a fixed exponent and amplitude in
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax),
 \qquad c>0,\quad \tfrac12<\Delta_\sigma<1.
\]
Every real mesh must converge without subsequences in \(\mathcal S'(\mathbb R^3)\), with all real Schwartz mixed moments, to the same non-Gaussian field. The target also requires the full scalar OS/clustering conjunction, a smooth separated correlation hierarchy, normalized two-point function, and covariance under every allowed Möbius transformation including special conformal transformations. The sharper necessary interval \(\Delta_\sigma<3/4\), conditional on that target, supplies no existence theorem. Selected or susceptibility-normalized tangents do not settle the stated normalization and uniqueness.

## 2. PLCE pays the original conditional leaf entropy

[PLCE](original-plane-leaf-core-conditional-entropy.md), with its [complete independent review](review-p71-original-plane-leaf-core-conditional-entropy.md), keeps the original bulk-source law \(P=Q_{uv}\), the original ordered plane-pair law \(Q=Q_p\), their actual source normalizers, and the exact exterior partition weight. Its positive-edge support refinement integrates integer magnitudes; it does not add entropy of those magnitudes, colors or endpoints. The selected dense numerator remains an unnormalized submeasure; the reference includes all count bins, overflow and cemetery mass.

The deterministic pruning protects all off-plane vertices, plane vertices incident to a positive off-plane edge and a distinguished plane root. Every removed component is a one-attachment plane tree; cycles and multiply attached structures remain in the core. On a fixed core, its actual forest law is a subcritical independent-bit tree law multiplied by a decreasing validity/exterior factor. The plane-source change is an increasing ordered source-distance factor \(T\). In particular the same-root contribution uses the mutual-distance sum, not a product that counts a shared arm twice. The old exact critical-coupling bound ensures the strict auxiliary integrability used before passing to the infinite forest limit. This is association in the auxiliary independent bits, not a new FKG assertion for the original conditional current law.

With \(\theta=E[T\mid\text{core}]\), PLCE proves \(1\le\theta\le C_\beta\). For every permitted selected dense submeasure \(\mu_N\), of actual mass \(m_N\le1\), its conditional leaf entropy satisfies
\[
 0\le \mathcal L_N\le m_N\log(C_\beta/m_N)
 \le\log C_\beta+e^{-1}.
\]
The zero-mass branch is continuous. No mass is silently normalized away.

Write \(\mathcal R(\mu_N)\) for the original fine-count within-bin entropy, \(\mathcal C_N\) for the core information at the coarse bin, and \(\mathcal H_N\) for the core information at the full count, exactly as in PLCE. Its disintegration gives
\[
 \mathcal R(\mu_N)+\mathcal H_N=\mathcal C_N+\mathcal T_N,
 \qquad 0\le\mathcal T_N\le\mathcal L_N.
\]
All three information terms retain the original reference and selection. Consequently
\[
 \mathcal C_N-\mathcal H_N
 \le\mathcal R(\mu_N)
 \le\mathcal C_N-\mathcal H_N+m_N\log(C_\beta/m_N).
\]
On the existing PS family, with \(J_R=\log(1/\delta_R)\to\infty\) at fixed observation \(L\), PS16 is equivalent to \(\mathcal C_{N_R}-\mathcal H_{N_R}=o(J_R)\). The signed difference matters: requiring \(\mathcal C_{N_R}=o(J_R)\) would be a stronger sufficient condition. Neither condition is paid here.

## 3. PLCT pays a further original count cutoff

[PLCT](original-plane-core-count-tail-and-entropy-cutoff.md), with its [complete independent review](review-p71-original-plane-core-count-tail-and-entropy-cutoff.md), retains the PLCE core and original source/exterior laws. Let \(d\ge1\) be its plane-core size and \(M=d+n\) the whole plane count. The shifted auxiliary parameter remains strictly below both branching and marked-distance thresholds. Its exact exponential-tilt normalization yields constants \(\eta,b>0\), \(A=2b/\eta>2\) and \(C_\beta^*<\infty\) such that
\[
 E_P[e^{\eta M}\mid\text{core}]\le e^{bd},\qquad
 E_Q[e^{\eta M}\mid\text{core}]\le C_\beta^*e^{bd}.
\]
The original \(Q\) bound includes cores with zero bulk-source weight. This comparison integrates the actual ordered plane-source tilt; an unweighted branching comparison alone would not give it.

For the finite positive-count event \(E_u=\{M>Ad+u\}\), PLCT pays the original \(P\) probability by \(e^{-\eta u}\) and its count moment by \(K_\beta e^{-\eta u/2}\), with the explicit source constant for \(Q\). Infinite/cemetery records remain in the reference and are not absorbed into a renormalized finite-core law.

Only the numerator is cut. Let \(\widehat\mu_N=\mu_N\mathbf1_{E_u^c}\), and use the original all-count reference lower bound from PS. For \(V_p\ge2\) and \(u_R=4\eta^{-1}\log V_p\), the exact mixture-information payment gives
\[
 |\mathcal R(\mu_N)-\mathcal R(\widehat\mu_N)|
 \le c_{\rm ref}K_\beta V_p^{-2}+(5\log V_p+1)V_p^{-4}
 \le C'_\beta V_p^{-2}.
\]
This is uniform in the record box \(N\). At the existing polynomial \(N_R\), the earlier spatial error remains \(C_L/R\). On the retained sector,
\[
 d\ge (M-u_R)/A.
\]
The PLCE entropy identity applies to this extra selected numerator as well. The unpaid challenger is therefore still precisely \(\widehat{\mathcal C}_{N_R}-\widehat{\mathcal H}_{N_R}=o(J_R)\), after the now paid leaf and count-cutoff errors. The proof supplies no decay of this core difference and no positive macroscopic core mass. Its separate macroscopic tail is conditional on the explicitly displayed scale \((R+1)/\chi_R\), without assuming that scale tends to zero.

The order remains fixed \(R,L,N\) and finite collars first, then original free-state exhaustion, then \(u_R,N_R\) and the selected \(R\)-family with \(L\) fixed, and \(L\) last. This plane result is not an every-real-scale theorem.

## 4. FQE uses the paid fifth moment on the original pool

[FQE](fifth-current-moment-and-all-real-quadratic-prediction.md), with its [complete independent review](review-p71-fifth-current-moment-and-all-real-quadratic-prediction.md), uses the original two ordered Gaussian source priors, complete sourced-plus-vacuum currents, the actual ordinary NS record, the original physical kernel and two independent Gaussian channels. The source-moment marginalization applies only to a function of the complete first component. Genuine unselected parity padding then gives, on every real \(R\ge1\),
\[
 \|X_R\|_5\le K_5,\qquad X_R=W_E/\lambda_R,\qquad
 K_5=C_5^{1/5}/\tanh^2\beta_c,\quad
 C_5=(73368+259\cdot10^{12})/16.
\]
The underlying fifth moment is the separately proved P70 F5 theorem. FQE adds its application to the original density/prediction interface; it does not recertify the F5 ancestors.

For a genuine nonnegative pre-color density \(j_R\), put \(B_{q,R}=\|j_R\|_q\), keep its actual selected mass, and retain the original observer \(\mathcal O_R=\sigma(\beta,Y_E^1,Y_E^2)\). With \(s_R=\delta_R+\operatorname{Var}_{\mathcal B}\rho\in[0,1]\), the old explicit \(\Psi_p(s)\to0\), and
\[
 5/3<q<\infty,\quad p_q=\frac{10q}{3q-5},\qquad
 0<\gamma<3-5/q,\quad p_{q,\gamma}=\frac{10q}{3q-5-q\gamma},
\]
FQE pays the whole unnormalized nonlinear energy and its observable gate tail:
\[
 \mathcal E_{j_R}(\alpha)\le
 C_{p_q}\alpha^2 B_{q,R}K_5^2\Psi_{p_q}(s_R)^2,
\]
\[
 0\le\mathcal E_{j_R}(\alpha)-\mathcal E_{j_R\mathbf1_{\{X_R\le L\}}}(\alpha)
 \le D_{p_{q,\gamma}}\alpha^2 B_{q,R}K_5^{2+\gamma}L^{-\gamma}.
\]
These hold for finite \(\alpha\ge0\), with zero energies at zero intensity. Strength-normalized statements use \(\alpha>0\). The old hidden-density extension uses conditional-ratio convergence and domination, not monotonicity under an unobservable density cutoff. The endpoint \(q=5/3\), equality in the gate exponent and \(s_R\to0\) are not supplied.

For the actual finite-cap attachment density, FQE retains all hit, stop, inverse allocation and zero-quotient conventions. If \(1<\Lambda_R<\infty\), \(m_F\) is its actual mass and \(\kappa_R\) its true cost, then for \(5/3<q\le2\),
\[
 B_{q,R}\le m_F^{2/q-1}(\Lambda_R\kappa_R)^{1-1/q}.
\]
At \(q=2\), for example, \(p_q=20\), \(\gamma=1/4\), \(p_{q,\gamma}=40\) and the fee is \(\sqrt{\Lambda_R\kappa_R}\). Normalized energy divides by the same actual positive mass. Merely asserting that the mass is positive does not control this ratio.

The finite query-origin subclass pays \(\kappa_R\le36C_0|D_R|/R\) on every real scale. Thus bounded \(\Theta_R=\Lambda_R|D_R|/R\) pays the uniform density and gate costs, including \(\Lambda_R\le C R^a\), \(|D_R|\le C R^{3b}\) with \(a+3b\le1\). The boundary budget is allowed without the older logarithmic scale penalty; energy still needs the stated small-\(s_R\) or explicit fee-decay balance. Fixed finite origins and bounded caps have vanishing mass upper bounds and do not yield positive capture. The unrestricted all-space fee and P60.28 complement remain unpaid.

The source-contract table credits LQE, CPE, QEC, LQP, RADM and the actual attachment inputs at their real scale families and exponents. The FQE review records one nonblocking locator precision: the RADM projected norm is at RAD18 and RAD22–24; RAD28–30 concern later hit/cost consequences. The frozen candidate is unchanged.

## 5. Bounded source intake and remaining research decision

The [weighted-fee intake](p71-original-weighted-fee-source-intake.md) has zero new theorem or independent-review votes. It preserves the original one-Gram law, credits the already paid HM source-relative moment fees, and separates them from the actual positive-time same-output density involving \(p_t^{-3}\). Existing OGM and SFA formulas retain their off-diagonal fee and actual critical scale bounds. No divergence theorem or positive-time payment is inferred. P60.28 still contains the true second-current answer, all queried integer factorials, actual priors, hit/future factors and supported inverse allocation.

The active route remains actual NS pool capture/response or payment of its original weighted connector cost. FQE supplies a usable stronger upper interface, not a lower signal. The sole plane challenger is now the original signed core-information difference after PLCE/PLCT's paid errors. A conditional core-channel obstruction would need its original unconditioned mass before it could say anything about PS16. Neither a fixed finite graph nor a freely changed reference resolves that problem.

## 6. Formation, scope and publication boundary

PLCE and PLCT each have a sole author a, complete noncontributor reviewer c, and actual author acceptance. FQE has sole author b, complete noncontributor reviewer root, and actual b acceptance. All three scopes have zero requested mathematical revisions, repairs, added assumptions or unresolved mathematical objections. Earlier source roles and nonblind review are explicit. Root reception adds no extra vote.

Root personally received all 23 mathematical core objects (3893 LF), all three intake objects (891 LF), and three additional remote receipts (362 LF). The FQE review separately records 31 direct source objects (9038 LF), distinguishing 2598 fresh LF from 6440 retained same-person LF. These totals do not claim fresh full reading of every historical cache or recursively complete primary-source ancestry. The [formation record](../output/continuation-p71-original-core-entropy-and-fifth-moment-prediction-2026-10-12.json) preserves those exact depths, actual acceptance times, historical pending states, raw originals and reversible canonical link mappings.

Before assembly, current main `9db468e0d56076985074c8eab732cbdee21574b1` retained the own P70 tree and all 1613 own blobs matched. Publication changes only this unit and preserves newer other-unit/shared nodes. The existing consistency checker is for file/dependency/source/metadata integrity; it is not a proof test. No mathematical program, simulation, numerical enumeration, CAS or received source helper was executed. Actual P70 publication and Forum receipts are retained; the enclosing verified P71 commit will supply this batch's publication identity.
