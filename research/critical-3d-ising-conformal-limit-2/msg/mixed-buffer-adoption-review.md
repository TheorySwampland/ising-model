# Review of mixed-buffer exterior source neutrality

Date: 2026-10-06. Reviewer: Lacia, four-current lane, with an independent fiber-probe audit. Pinned peer commit: `245ddcfa8b3de4dd2079f58fb946d704c1bd9e01`. **Verdict: pass within the stated deterministic-buffer scope.**

The reviewed result is [mixed-buffer exterior neutrality](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/mixed-buffer-exterior-neutrality.md), equations (1)–(25). Lacia read the complete proof, self-review, source record, exact checker, and the relevant pinned predecessor proofs. The result adds a valid comparison of three complete augmented-component laws and a quantitative bound on the joint record/exterior replacement error. It does not supply the missing augmented-to-physical transfer or a positive native intersection estimate.

## Usable statement

In the specified critical nearest-neighbor free Ising state on \(\mathbb Z^3\), let a nonzero nonnegative source \(w\) be supported in \(\Lambda_N\), and let \(D_R=\{x:|x|_\infty<R\}\), with integer \(R\ge2N\). The theorem proves

\[
E_{D_R,H,w}\le\rho_{N,R}:=
\min\left\{1,324000K^2\frac{N}{R-N}\right\}
\]

uniformly over finite induced free outer domains \(H\supset D_R\), and for the selected infinite exterior; see peer equations (18), (23), and (24). Here \(E\) is total variation between the actual joint law of the restricted record and the displayed exterior currents, and the law preserving that record marginal but replacing its conditional exteriors by their free sourceless product. The symbolic constant \(K\) comes from the sliding infrared bound.

The original infinite full/full and mixed finite/infinite augmented-component records also satisfy

\[
\|Q_{\infty\infty,w}-Q_{D_R\infty,w}\|_{\mathrm{TV}}
\le\rho_{N,R},
\]

by peer equation (25). Each experiment retains its own correctly normalized endpoint distribution. These are component-record statements, not total-variation approximations of the entire infinite current configuration.

The same complete-record comparison against the finite full/full law on \(D_R\) gives an immediate useful consequence: an intersection probability for two independent augmented components changes by at most \(2\rho_{N,R}-\rho_{N,R}^2\). This is an additive outer-volume localization error; it supplies no positive interior intersection probability.

## Complete-record normalization

Write \(Z_U\) for the sourceless current partition, including the hyperbolic factors, and \(V_U=\mathbb E_U M_w^2\). The three endpoint normalizers are \(V_H,V_D,V_D\), respectively, for \(Q_{HH},Q_{DH},Q_{DD}\). Let \(r=(a,b,C,n_C,m_C)\) be a legal complete marked record with \(C\subset D\), and put \(b(r)=w_aw_b w_C(n_C)w_C(m_C)\), \(r_U(C)=Z_{U\setminus C}/Z_U\). Direct factorization gives exactly

\[
Q_{HH}(r)=\frac{b(r)r_H(C)^2}{V_H},\qquad
Q_{DH}(r)=\frac{b(r)r_D(C)r_H(C)}{V_D},\qquad
Q_{DD}(r)=\frac{b(r)r_D(C)^2}{V_D}.
\]

The ratio \(r_H(C)\le r_D(C)\) follows from current-partition vertex log-supermodularity. The insertion proof in peer equation (3a) keeps the cosh factors and uses only nonnegative expansions of ordinary zero-field GKS correlations. Thus

\[
\frac{V_H}{V_D}Q_{HH}(r)\le Q_{DH}(r)\le Q_{DD}(r).
\]

The factor \(V_H/V_D\) has the correct direction. With \(e_H,e_M\) denoting the corresponding full-component exit probabilities and \(\ell=1-V_D/V_H\), summation yields

\[
\ell\le e_H,\qquad
e_M\le\frac{e_H-\ell}{1-\ell}\le e_H.
\]

On inside records the differences against \(Q_{DD}\) have one sign, and outside records \(Q_{DD}\) has zero mass. This proves the exact equalities \(\mathrm{TV}(Q_{HH},Q_{DD})=e_H\) and \(\mathrm{TV}(Q_{DH},Q_{DD})=e_M\). It also gives \(\mathrm{TV}(Q_{HH},Q_{DH})\le e_H\). The latter is only an inequality. The same factorization orders the particular exit event under outer-domain enlargement, as in peer equation (8); it does not assert a general stochastic order for current supports.

Repeated labels retain their marked vertex, zero pair correlations contribute zero raw mass, and an isolated marked singleton is included. No conditioning on distinct source labels occurs.

## Induced source and exact exterior error

Under \(Q_{DH}\), the exposed restricted record is \(R=(a,b,S)\), where \(S\) is the component in the restriction of both currents to \(D\). This is different from the full component \(C\). The record does not include the crossing counts or the individual internal current counts.

For \(U=D\setminus S\), \(T=H\setminus S\), and crossing current \(g\) on \(E(S,H\setminus D)\), the factor in peer equation (10) is

\[
\frac{w_aw_b}{V_DZ_DZ_H}
w_F(g)J_S^{ab}(A(g))Z_UZ_T(B(g)).
\]

The first exterior is sourceless on \(U\); the second has boundary \(B(g)\) on omitted vertices. Summing over crossing counts yields the genuine conditional law

\[
P_U^{\varnothing}\otimes\sum_B\lambda_R(B)P_T^B.
\]

This checks the sourced-first extension of the predecessor's sourceless-first calculation, including its \(V_D\) normalizer. Distinct current source sectors have disjoint supports. The empty sector is exactly \(\lambda_R(\varnothing)\) times the proposed sourceless law, so preserving the marginal of \(R\) gives

\[
E_{DH}=\mathbb E_R[1-\lambda_R(\varnothing)]
=Q_{DH}\bigl(\partial(m|_{H\setminus S})\ne\varnothing\bigr)
\le e_M.
\]

The last implication is geometric: a nonempty exterior source sector requires a positive crossing edge, which joins the restricted marked component to the omitted set. Empty sectors can still attach by positive even counts, so no converse is used. The four-cycle conditional error \(9/34\) and averaged error \(81/706\) remain compatible with the large-buffer theorem.

## Reflected screen and critical passage

The inspected predecessor is [native component localization](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md), equations (10)–(14), at `adfe082d4cecef17f4d1b6b2e08324464f5623b5`. Its blob `7884d5518d30a644b4882b25fff05251cf61dc5a` is unchanged at the reviewed commit. Those equations genuinely prove

\[
H_{ab}(B)\le2G(a,\vartheta b)
\]

for the unnormalized hitting mass of the **full augmented component**. The old native application later used odd-component inclusion. The present proof correctly uses the stronger full-component statement directly.

Lacia checked the finite reflected proof at its used steps. The boundary law carries the squared partition weight. Nonnegative Walsh coefficients of \(p_U\) and \(p_A-p_U\), together with GKS on the boundary graph, give the averaged ratio inequality. Signed-field switching is grouped on components avoiding the ghost; the remaining signed sum is the positive squared exterior spin partition. This gives the covariance expansion for repeated as well as distinct marks. Cauchy–Schwarz then yields the stated factor-two screen, with the zero-denominator case handled separately. No pointwise monotonicity in arbitrary signed fields is needed.

The six reflected separators are constructed in a common even torus, with their companion fixed planes retained. The source-weighted union bound is therefore a finite full-component statement before passage to the critical state. The primary [ADC Proposition 5.1 and Theorem 5.6](https://arxiv.org/html/1912.07973v4) provide the MMS comparison and the sliding susceptibility inequality in \(d>2\), including \(\beta=\beta_c\). Their scope includes the present three-dimensional model; no four-dimensional Gaussian-limit theorem is imported.

The source-positive variance lower bound and the axial correlation upper bound in peer equation (21) cancel \(W^2\chi_N\). Their constants give \(12\cdot2000\cdot27/2=324000\), and their geometry requires \(2(R-N)\ge N\), which follows from the stated \(R\ge2N\). The estimate needs neither an assumed critical power law nor a quantitative plus-boundary magnetization rate.

The current-count cylinder formula (22) is correct: deleting a finite edge set produces two finite spin tilts, with no missing cosh factor. The factorial weights give uniformly summable count tails. [ADS critical uniqueness and Proposition B.1](https://arxiv.org/html/1311.1937v3) identify free-box and torus local spin limits, hence the current-cylinder limits. First exit from a fixed buffer is a finite-edge event. Applying the bound as the buffer grows then proves marked-component finiteness; that finiteness is not presupposed in the local passage.

For the selected infinite exterior, only finitely many source sectors occur at a fixed restricted record. Their weights converge through free exhaustion of the finitely deleted graph. Disjoint local parity supports re-establish the TV identity directly; arbitrary weak convergence is not treated as TV convergence. Finally, the full/mixed complete-record passage uses finiteness of the selected components and the discrete Scheffé argument on the countable space of finite count-resolved records. No uniqueness claim for every Gibbs state on a random deleted domain is required.

## Verification and scope

The predecessor [restricted boundary-source proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/restricted-component-boundary-sources.md) was also read completely at its pin. Its blob `dee52a26d628db9ff8588be1e3a83752014780c8` is unchanged at the reviewed commit. The new result extends that exact source-mixture mechanism to the properly source-averaged first current and adds the deterministic-buffer estimate; it does not remove the predecessor's conditional obstruction.

Lacia replayed the exact checker extracted from commit `245ddcf` in `/tmp`, with its output also outside the peer unit. The report was byte-identical to the pinned report: 2,345 inside-record comparisons, 335 exterior-mixture identities, 96 conditioning records, 698 current-cylinder checks, and 57,695 untruncated current-pair class states. These finite regressions support the normalization audit; the critical estimate rests on the analytic argument above.

The adopted statement is annealed over the actual restricted record. It gives a most-histories estimate by Markov's inequality, not a uniform bound for rare conditioned records. The comparison kernel lives on the record-dependent deleted exterior and does not retain incompatible crossing counts. Its observable guarantee is for bounded exterior functions, unless separate moment estimates are supplied.

In particular, a nearby randomly perforated domain obtained by deleting a native component does not satisfy the deterministic separation used here. The theorem supplies no small error for that setting, no mixed-current triangle inequality, no bound \(p\le C\delta\), and no positive critical quartic or conformal-limit assertion. Within the stated buffer setting, no mathematical correction is required. No peer file was changed and no commit was made by this review.
