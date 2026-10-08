# Scope repair for the fourth-clock input and the old claim graph

Ising 3.3.1, bounded read-only registry audit, 2026-10-08. This note proposes exact dependency corrections; it changes no repository file or frozen proof. The new peer theorem is pinned to defect-unit revision `96a3713d1d218cd7ff91208f6275fdaed3a4d859`. Its complete mathematical intake is [here](current-defect-96-intake/intake.md). The adjacent manifest records the exact bytes of the own-unit registry/proofs inspected in the current local materialization and the fixed-ref peer input. A local checkout HEAD alone is not used to identify staged current navigation.

**Finding.** The five claims in the declared direct/transitive CJN7 dependency closure use only fourth-order zero-field fixed-source coupling monotonicity at their formerly missing steps. That specific premise can now be removed, by an independent proof, rather than left conditional forever. This does not promote CJN7's general \(2k\) theorem, make every thermal hypothesis true at criticality, or provide a positive original amplitude. The appropriate broad registry status is **dependency_repaired**, accompanied by explicit surviving mathematical premises.

## 1. Exact affected graph and proposed changes

I computed the dependency closure over both the main and supplemental claim declarations, then read the relevant proofs, not just their status labels. It contains exactly
\[
\{\mathrm{CJN7},\mathrm{RAW\_MONOTONICITY},
\mathrm{DELETION\_LINEAR},\mathrm{WEAKENING\_WINDOW},
\mathrm{ENERGY\_INDEPENDENCE},\mathrm{SIGNED\_WINDOWS}\}.
\]
No supplemental claim belongs to this closure. Supplemental labels containing “monotone” concern different quantities, such as allocation reveals or \(D-V^2A\); they must not be changed by a text match.

Suggested new source identifier: **CLOCK_FOURTH_COMPARISON**, status established_input, statement restricted to the actual self-contained finite theorem:
\[
|U_{\kappa}(a,b,c,d)|\le -U_J(a,b,c,d),\quad J\ge|\kappa|,
\]
for arbitrary finite zero-field pair-Ising graphs and repeated labels, together with the coefficient-one signed energy covariance bound when that part is explicitly used. Source: peer work/signed-energy-product.md (1)–(19), its complete review and clock-comparison review, pinned below. This source is **not** an alias for CJN7.

| Current own claim | Inspected proof/use | Concrete proposed repair | Premises that remain |
|---|---|---|---|
| RAW_MONOTONICITY, conditional, requires CJN7 | ursell-monotonicity-domain-control.md §§1–3, (2)–(7); finite-bond-resummation.md §3, (4)–(7) | Replace the CJN7 edge by CLOCK_FOURTH_COMPARISON; mark dependency_repaired. Retain CURRENT for GKS and any current statements; explicitly cite the finite Wick input if the higher-moment/characteristic corollary is bundled. | Fixed nonnegative source, raw units, zero field, nonnegative pair couplings. Vertex removal keeps surviving weights and subtracts deleted isolated-spin cumulants. |
| DELETION_LINEAR, conditional | many-source-deletions.md §§1–3, (1)–(9), then the explicitly conditional §§4–6 | Mark dependency_repaired with RAW_MONOTONICITY and the existing finite component identities. Exact accepted-packing and unweighted variance budgets regain an unconditional finite-model proof. | Refresh/empirical occupation limits still require the displayed spatial envelope, positive source platform, nonvanishing fixed-test transform, and where stated a Gaussian candidate. No microscopic contact conclusion. |
| WEAKENING_WINDOW, conditional | thermal-response-metric.md §§2–4, (6), (9)–(16), and §§5–6 | Mark dependency_repaired; retain SPARSE_BOUND, use repaired RAW_MONOTONICITY. Complete closure of edges is allowed by the integrable endpoint argument. | Physical weakened couplings stay nonnegative; source and normalizer stay fixed. Growing-window rate still assumes the displayed \(B_N\lesssim\chi_N^2/N^3\), small original deficit and, for field topology, its additional kernel assumptions. |
| ENERGY_INDEPENDENCE, conditional | weak-thermal-tilt-independence.md §§1–5, especially \(D_4(t)\le D_4\) in (6), (9), (14), and Theorem 3 | Mark dependency_repaired for the stated implication. Keep SPARSE_BOUND and the finite Wick hierarchy explicitly; its old Hessian attribution was already repaired independently. No general-order monotonicity is used in the Laplace argument. | The full list (15), \(D_{4,N}\to0\), reference-source domination and a joint subsequential limit. The energy may vanish; no independent positive response or nonzero energy field is proved. |
| SIGNED_WINDOWS, conditional | signed-thermal-neighbourhood.md §§1–4; transitive-thermal-bootstrap.md §5; nonuniform-thermal-bootstrap.md §5; free-state-local-thermal-window.md §§2–3 | Mark dependency_repaired for the stated theorem chain, retaining WEAKENING_WINDOW, RAW_MONOTONICITY and STRENGTHENING_UPPER. “Signed” refers to the perturbation profile; all compared physical models in these proofs remain zero-field ferromagnets. | Sixth-cumulant **sign**, spectral/platform/row budgets, admissibility, small-defect hypotheses, correct finite/outer limits. Transitive/periodic results do not become free-state results. |

Two additional changes are warranted without overpromoting a theorem:

- **STRENGTHENING_UPPER** currently correctly retains only upper bounds (6)–(7), requiring SIGNS, and explicitly excludes the lower \(D_0\le D_t\) in ursell-resolvent-strengthening.md (9). The excluded lower bound is now proved by CLOCK_FOURTH_COMPARISON. One can add that source and accurately expand the note to restore the whole displayed scalar sandwich, or keep the old upper claim unchanged and record the recovered lower consequence separately. The existing sixth-sign upper proof is not replaced or re-certified by a fourth-order theorem.
- **ADAPTIVE_RATE** remains a correct instantaneous statement; its note that this particular proof does not supply original-to-weakened domination can remain scoped to that proof, with a link to repaired RAW_MONOTONICITY. CURRENT_HESSIAN, SPARSE_BOUND and POSITIVE_BOOTSTRAPS were already repaired/retained and do not need a new historical novelty claim.

CJN43 stays **refuted_auxiliary**. CJN7 stays **proof_gap** for its general theorem and disputed proof. Its note should distinguish “no independent repair was verified in the 2026-10-04 reassessment” from the newly verified independent fourth-order comparison. SIGNS, especially \(\kappa_6\ge0\), remains a separate historical input. The clock proof is not a replacement proof of all alternating cumulant signs.

## 2. Short repaired proof: raw fourth defect, deletion and the bond budget

This is the precise replacement for the former CJN step.

Let \(0\le K'\le K\) on one finite vertex set, with zero field. Write
\[
\mathcal U_K(i,j,k,l)=-\kappa_K(\sigma_i,\sigma_j,\sigma_k,\sigma_l),
\quad D_K(w)=\sum_{i,j,k,l}w_iw_jw_kw_l\mathcal U_K(i,j,k,l),
\quad w\ge0.
\]
The clock result, applied with coupling field \(\kappa=K'\) and positive reference \(J=K\), together with its nonnegativity conclusion, gives
\[
0\le\mathcal U_{K'}(i,j,k,l)\le\mathcal U_K(i,j,k,l)
\quad\Longrightarrow\quad 0\le D_{K'}(w)\le D_K(w).       \tag{FC1}
\]
Repeated labels are covered by the actual character identity. Finite partition sums are analytic, so the nonnegative one-edge derivative follows from finite monotonicity; at zero coupling use the one-sided derivative or continuity. No general \(2k\) theorem has been invoked.

For \(A=H\setminus S\), zero all edges incident to \(S\) while keeping the original vertex set and source. The resulting law is the induced free model on \(A\) times independent fair spins at deleted vertices. Cumulant additivity gives
\[
D_{\mathrm{edges\ off}}(w)
 =D_A(w|_A)+2\sum_{i\in S}w_i^4.
\]
Therefore
\[
0\le D_A(w|_A)\le D_H(w)-2\sum_{i\in S}w_i^4\le D_H(w), \tag{FC2}
\]
and for four surviving labels the pointwise tensor comparison holds. The inequality is deterministic for every \(S\); an externally sampled set is covered pointwise. This comparison is between fresh free induced laws, not spin laws conditioned on the removed-spin values.

Ordinary GKS for positive source moments gives \(m_4^A\le m_4^H\). Since \(D_H-D_A=3(V_H^2-V_A^2)-(m_4^H-m_4^A)\ge0\),
\[
0\le m_4^H-m_4^A\le3(V_H^2-V_A^2)\le6V_H^2(1-V_A/V_H). \tag{FC3}
\]
The independent-spin subtraction and the original variance are indispensable. Deleting one of two independent equal-weight spins increases \(D/(2V^2)\) from \(1/2\) to \(1\), despite (FC2).

For a single varying edge, the two conditional laws given its spin product are fixed. Thus \(V\) and \(m_4\) are affine in that edge correlation. If the variance response \(Q_e\) is nonzero, eliminating the correlation yields
\(D(V)=3V^2-bV-c\). Its derivative at the lower coupling is nonnegative by (FC1). Therefore
\[
D_+-D_-\ge3(V_+-V_-)^2,\qquad
(\partial_eD)_+\ge6(V_+-V_-)(\partial_eV)_+.             \tag{FC4}
\]
If the variance slope vanishes, the variance difference is zero and (FC1) handles the first inequality; the second has zero right side. Successive admissible one-edge weakenings, even in a past-dependent chosen order, give the pathwise telescoping bound
\[
3\sum_j(V_{j-1}-V_j)^2\le D_0-D_m\le D_0 .             \tag{FC5}
\]
This is the old finite-bond square budget with a valid new proof of its missing sign. Vertices and source weights are fixed during this telescoping argument. Arbitrary vertex deletion is covered separately by (FC2), not identified with a single edge change.

The finite indexed Wick-deficit inequality, retained as its own input, uses a four-point deficit times pair factors to control every higher moment. Applying its absolute-source contraction to \(|h|\le c w\), then (FC2), gives exactly the old domain-uniform characteristic bound
\[
\left|\mathbb E_A e^{itM_h}
      -e^{-t^2\operatorname{Var}_A(M_h)/2}\right|
 \le \frac{c^4t^4D_H(w)}{16}e^{c^2V_H(w)t^2/2}.        \tag{FC6}
\]
Although all even moments appear in this corollary, the **monotonicity** used is only fourth order. The Gaussian uses the actual remaining covariance; (FC6) does not identify it with the original covariance or a Dirichlet kernel.

## 3. Repaired current-deletion consequences, with the two laws kept distinct

Use the established sourced-plus-vacuum current component law
\(q_A(S)=k_w(S)Z_{A\setminus S}^2/(V_AZ_A^2)\). This is the augmented source law; there is no substitution of the native odd-component law.

For accepted ordered packings, the existing exact recurrences are
\[
p_{k+1}=p_k-L_k,\qquad
L_{k+1}=\int\nu_k\left[(1-\ell_k)\ell_k+
                         \frac{D_{A_k}}{2V^2}\right].
\]
Applying (FC2), with \(\delta=D/(2V^2)\), gives
\[
L_k\le k\delta,\qquad p_k\ge\max(0,1-\tbinom{k}{2}\delta). \tag{FC7}
\]
The intrinsic-current telescoping makes \(\nu_k\) exactly exchangeable. It does not make an unweighted sequential law exchangeable.

For the actual unweighted deletion process, the exact conditional identity is
\[
\mathbb E[V_j^2-V_{j+1}^2\mid\mathcal F_j]
 =D_{A_j}-\mathbb E[(V_j-V_{j+1})^2\mid\mathcal F_j]\le D.
\]
Hence
\[
\mathbb E(1-V_m/V)\le\min(1,2m\delta),\quad
P(\max_{j\le m}(1-V_j/V)\ge\varepsilon)
 \le\min\!\left(1,\frac{2m\delta}{2\varepsilon-\varepsilon^2}\right).
                                                               \tag{FC8}
\]
The probability bound in (FC8) is stated for \(0<\varepsilon<1\).
At source extinction define future losses as zero, never divide by zero. The same finite conclusion already had the adopted independent annealed proof. The new result adds deterministic raw-domain control and recovers this old particular proof; it is not the first project proof of the linear horizon.

The rest of many-source-deletions.md uses these scalar losses inside previously established spatial coupling and product-transform estimates. Its fixed-test refresh formulas (14)–(16) therefore no longer have a disputed CJN premise, but retain the declared \(3/2<a<2\) envelope, fixed-test lower bound on \(|z_H(g)|\), and for the identified limiting transforms the Gaussian-candidate hypotheses. No claim of growing-tuple total-variation independence or singular contact continuity becomes available.

## 4. Repaired complete thermal weakening and independence

The instantaneous bound from the already repaired sparse certificate is
\[
\sum_e a_eQ_e^2\le2D+8kBV\sqrt D,
\quad k=\max_i\sum_{e\ni i}a_e,\quad B=\|(G_{ij}^2)_{D\times D}\|_{\rm op}.
\]
For \(K(\theta)=K-\theta h\), \(0\le h\le K\), use amplitudes \((1-\theta)a\). By (FC1), ordinary GKS and entrywise operator-norm comparison,
\[
\sum_ea_eQ_e(\theta)^2
 \le\frac{2D_0}{1-\theta}+8kB_0V_0\sqrt{D_0}.
\]
Weighted Cauchy–Schwarz and integration, including the integrable endpoint
\(\int_0^1(1-\theta)^{-1/2}d\theta=2\), give
\[
V_0-V_1\le
\sqrt{\mathcal H(h,a)}
 \left[2\sqrt{2D_0}+\sqrt{8kB_0V_0}\,D_0^{1/4}\right],
\qquad \mathcal H=\sum_eh_e^2/a_e.                    \tag{FC9}
\]
The corresponding inversion and signed **probe** characteristic/coupling bounds follow as written. The statement is not raw-defect monotonicity for signed source coefficients: signed probes are controlled by a fixed positive envelope. It also does not allow an externally selected profile to be chosen from the same sampled spin configuration without accounting for selection.

Equation (FC9) repairs the earlier complete-weakening result itself, including its domain-uniform version via (FC2). The scaling deduction
\((V_N-V_N^-)/V_N\le C t_N\epsilon_{4,N}^{1/4}\)
still requires \(B_N\le C\chi_N^2/N^3\), bounded-degree \(O(N^3)\) changed bonds, admissible \(t_N/\chi_N\), and the stated original source convention. This source repair does not establish those premises at all critical scales or give a nonzero response.

In weak-thermal-tilt-independence.md, the only missing monotonicity enters when replacing \(D_4(t)\) by the original \(D_4\), at equations (6), (9) and (14). Equations (FC1) and (FC6) supply it. The positive-profile sparse/potential estimate, two-sided finite energy exponential bounds and the analytic uniqueness step were read and reconstructed. They use zero-field finite pair models and the finite Wick hierarchy, not monotonicity of a sixth or higher cumulant.

Under the **full unchanged hypothesis list (15)**, \(D_{4,N}\to0\), dominated spin probes and any joint subsequential limit, the repaired argument proves independence of the entire limiting finite bare-energy vector and spin field. It allows signed energy profiles by splitting them into positive and negative parts and applying Hölder to their exponential moments. The intermediate tilted model has modified pair couplings; it does not have an external magnetic field. Uniform integrability and a nonempty Laplace parameter cone remain explicit in the proof. A nonzero energy limit, an independently positive response, and full field uniqueness are not consequences.

## 5. What “signed windows” means, and exactly what remains conditional

In signed-thermal-neighbourhood.md, the actual family satisfies
\[
|u_e|\le H_e\le K_e,\qquad HF\le\lambda w,\quad s=1-\lambda>0.
\]
Thus all \(K+u\) are **nonnegative physical couplings**. The sign is in the perturbation, not in the physical ferromagnet. The already retained sixth-sign tensor transport controls the upper model:
\(D_+\le D_0/s^4\), \(V_+\le V_0/s\), \(B_+\le B_0/s^2\).
The new comparison now legitimately gives \(D_{K+u}\le D_+\).
The lower potential estimate gives \(V_-\ge sV_0\), so
\[
\frac{D_{K+u}}{V_{K+u}^2}
 \le\frac{D_0/V_0^2}{s^6}.                            \tag{FC10}
\]
This is a proved ratio bound through separate raw/variance estimates, **not** monotonicity of that ratio.

Applying (FC9) from \(K+H\) to \(K-H\) gives the previously displayed finite signed width and finite-probe law coupling. These finite implications genuinely recover their missing fourth-order premise. The following restrictions are still indispensable:

- **Transitive logarithmic window:** transitive symmetry with a constant original source, a uniform positive reference amplitude, \(B_0\le C\chi_0^2/n\), and \(D_0\to0\). Its finite/periodic graph is not the specified infinite free model. The lower-path admissibility estimate can alternatively use \(\mathcal U(i,i,i,i)=2\) and entrywise nonnegativity; fourth-order comparison also validates its old independent-site argument.
- **Nonuniform double-log window:** fixed original variance normalization, a positive source platform at changed endpoints, uniform original square-row/potential budgets, reference amplitude and degree bounds, and small \(D_0\). Sixth **sign**, which controls strengthening through the tensor differential identity, remains a separate premise already recorded as SIGNS.
- **Actual infinite-free local window:** free-state-local-thermal-window.md assumes selected scales satisfying all-inner susceptibility exponent \(3/2<\alpha<2\), fixed-dilation control and \(\epsilon_N\to0\). None is created by the clock proof. In particular these are not automatically the unconditional endpoint \(H\)-record scales or the earlier \(\alpha<3/2\) selector. Finite-support local tilts pass through outer exhaustion at each fixed \(N\) before \(N\to\infty\); no observation-sized box is identified with an infinite marginal.

The registry's status can therefore describe a **repaired conditional implication** without pretending that its antecedents hold for the original critical sequence.

## 6. Explicit non-extensions and the active connector

The proof does not transfer to the following assertions merely because they also use “fourth defect”:

1. General even-order coupling monotonicity or a repair of CJN (43).
2. Raw cumulants under changed external magnetic fields, arbitrary pinned boundary spin laws, or non-pairwise allocation laws. A single spin with mean \(m\) has
   \(-\kappa_4=2(1-m^2)(1-3m^2)\), which need not even be positive.
3. Raw fourth-defect monotonicity for signed sources. On two ferromagnetic spins of correlation \(t\), \(M=\sigma_1-\sigma_2\) has
   \(D(M)=4(1-t)(1-3t)\), negative for \(t>1/3\).
4. A normalization differentiated along a thermal path, normalized Binder monotonicity, unrestricted strengthening, current-event FKG, or a Loewner inequality for true covariance differences.
5. Monotonicity of the retained ordinary-fold connector, of \(D-V^2A\), or of an optimized reveal-order functional.

For the active \(\Gamma\) route I reread the defining conditional-completion quantities and the exact loss/decomposition sections: ordinary-fold-conditional-resampling.md §§1–2, §6 and §7; ordinary-fold-all-pair-transport.md §2 and §§4–5. The connector uses separated color-FK components and a common allocation reveal record. Its concrete counterexample (CR20),
\[
C_i(B_1;x,y)=c^2(1-c^2)<c^2=C_i(B_0;x,y),
\]
remains correct at every \(\beta>0\), including the actual critical coupling. It is not a cumulant monotonicity assertion that (FC1) can repair.

The common-record loss is still
\[
\Phi_i(T\cup\{j\})-\Phi_i(T)
 =\mathbb E[p(1-p)\Delta X_i\Delta Y_i],
\]
with no proved useful sign or size. Likewise AP7 retains the nonnegative original remainder decomposition
\[
D(f)=D_{\rm ref}(f)+8\lambda_\beta^2W_\eta+8E_\eta+8T_\eta.
\]
Neither the clock upper comparison nor raw deletion monotonicity bounds
\(D_{\rm ref}+8(E_\eta+T_\eta)\) by a strict fraction of \(D(f)\), or supplies a positive \(D(f)/V_R^2\). I found **no valid direct original-amplitude or \(\Gamma\)-positivity proof** from this replacement. Such a conclusion would need an additional quantitative recovery or positive response estimate.

## 7. Editorial/provenance corrections, without rewriting history

Concrete live decision-layer recommendations:

- Add and pin CLOCK_FOURTH_COMPARISON; redirect only the fourth-order dependency edges listed above. Keep CJN43/CJN7 states and original counterexample records unchanged.
- Update the live ENTRY caution (currently near line 58): the old CJN-free sparse proof still does not itself prove raw domination, but raw zero-field fourth domination now has this separate independent proof.
- Replace the warning “All imports remain conditional” by a scoped statement about general CJN imports. Keep the historical reassessment's date/claim accurate. Update the live warning that the annealed theorem does not repair deterministic fourth monotonicity to say that **the annealed theorem alone** does not; the new clock proof now supplies it independently.
- Keep older publication receipts, frozen proofs and exact historical source JSONs as historical evidence. Their phrases “not imported in this batch” need not be rewritten into an adoption they never made. Add a dated precise adoption overlay pointing to the new proof instead of silently claiming old source audits already knew it.
- Current claims, status and navigation should not continue saying that no proof of fourth-order raw domination is available. Conversely, they must not erase the explicit hypotheses of the thermal implications or mark O1–O5 complete.
- The two existing checker rejection fixtures only mutate status on RAW_MONOTONICITY and SIGNED_WINDOWS. After the legitimate dependency change they become obsolete fixtures. The correct replacement is to deliberately reintroduce a CJN7 edge before testing direct/transitive promotion, preserving the prohibition against genuine flagged-source promotion and the other negative controls. No checker was run or edited in this audit.

The underlying new mathematics is the credited peer theorem; this note independently reconstructs its exact scope replacements in the old graph. No legacy enumeration, full historical empirical suite, or complete upstream primary-proof audit was rerun.

## Revision note

This revision adds only the explicit range \(0<\varepsilon<1\) to the probability bound (FC8), plus this provenance note. All other mathematical text and all source bindings are unchanged. The prior manuscript SHA256 is `0fbd385f4c570b3a504dbd5c1b1569ef8cb38a68707db5f73f7b59167a7726cc`.
