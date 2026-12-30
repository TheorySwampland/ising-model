# Complete independent review of the finite-graph complex-strip budget

Unit: **Ising 3.3.5**. Reviewer: **/root/complex_strip_review**. Review date: **2026-10-09 UTC**. Reviewed manuscript: [Complex-strip control of posterior cumulants on finite ferromagnetic graphs](complex-strip-posterior-budget.md), development manuscript 32. This development number does not determine its eventual natural publication batch.

## 1. Decision and exact object

**PASS — complete independent mathematical review of CS1–CS31 and every unnumbered claim and proof in the frozen manuscript. No mathematical correction is required.** The adopted inputs are precisely the finite-graph real-field comparison in Ding–Song–Sun, Corollary 1.3, and the previously proved finite zero-field repeated-label switching input identified below. No unreviewed tree, unicycle, cactus or peer result is a premise.

This is one new complete nonauthor review of this exact CS manuscript. The reviewer did not propose its route, derive its candidate statements, write the author manuscript, or participate in the author's partial audit. Root and complex_strip_author are its authors; their contributions do not constitute independent review votes. The separate strip_smalltime_audit checked a conditional local calculation and remains outside this complete-vote count.

| Frozen input | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| CS main | 22708 / 376 | af6be114f0b5f1fb2401c7fe914737f3223253f4d3378cf1e45062612b54424b | ff136a0a577de9481053fc67fe3b29cbef1c0608 |
| Author source ledger | 9888 / 191 | 736b79c3a9c9e44b889279050794fc827b419e51ec7d5dcfece6b69768767667 | 82dcc1e5c17c082ec9c7030282b896d302fb626a |
| Author freeze | 2732 / 57 | 059f3c5900bab569b958e78a5b9ffc6bdee965787b13e7988721ff49295c1c2e | 6eecce559940704e454c47702130eef539a92973 |
| Own CV input | 34170 / 494 | eeab68ca48dc7fc9df328d7a7fd1eeb31ff5f7384ebae96510a2219083831feb | 261f1dcec6eb14f25b8306609990bd82698aecc1 |
| Conditional partial audit | 4707 / 54 | 41e80fb7be135ee7d49961e452ab02c6d6354706e940e87cd5fd5f9b8e1a86b7 | 10e15b778745fbc968dd11290d09941bb30016b1 |

The complete author body was read as LF 1–200 and 201–376. The first combined display had aggregate truncation after its main-body item; LF 1–200 were displayed again in a bounded response, and the entire source ledger and freeze were also displayed again without truncation. Thus no omitted aggregate output is counted as a completed reading. The partial audit was read in full only after the reviewer had reconstructed the central algebra and actual-field conversion.

The conclusions accepted here are a finite-observation-count estimate on every finite ferromagnetic graph, and a relative small-strength estimate uniformly for bounded effective observation count. **The original three-dimensional critical Ising non-Gaussian conformal scaling-limit problem remains OPEN.** In particular, this review does not turn the explicit powers of observation count into a constant independent of the growing observation set.

## 2. Model and statement audit: CS1–CS9

The graph and its finite nonnegative pair couplings are retained throughout. Finite nonnegative \(w,q\), and a deterministic coefficient vector \(0\le a\le w\), are sufficient for all finite sums and derivatives used below. Allowing \(a\) to depend on a prescribed time parameter is harmless: at any chosen time the field interpolation differentiates a fixed coefficient vector. Allowing \(a\) to depend on the observed record would require a different argument, and the manuscript expressly excludes that case.

The weighted tensor is over the ordered set \(I^3\), including repeated physical vertices. The factor \(6V_w\) occurs only when passing from the unnormalized tensor to \(J\) and \(\mathcal Q_q\). No step silently replaces this denominator by a smaller source's variance. The effective set \(I_*=\{i:q_i>0,F_i>0\}\) is defined using the original zero-field \(F=Gw\), not a posterior covariance.

Bayes' formula gives the claimed actual field exactly. Conditional on a candidate spin configuration, the Gaussian likelihood has its spin-dependent term
\[
 \sum_i\sqrt{u q_i}\,Y_i\sigma_i
\]
and a correction \(-\sum_i u q_i\sigma_i^2/2\) independent of that configuration. Thus the posterior is the same full graph tilted by \(h_i=\sqrt{u q_i}Y_i\). Under the original signal-plus-noise experiment this is \(u q_i\sigma_i+\sqrt{u q_i}Z_i\), as in CS5. An observed subset retains the marginal of the original graph; it is not assigned a free Ising law of its own.

Theorem A needs neither source adaptation nor a bound on a covariance operator. Theorem B adds \(q_iF_i\le w_i\), with respect to the original source, and still needs no operator bound. CS9 requires \(V_w>0\) but contains no division by \(J\). The claimed limit of the ratio is separately restricted to \(J>0\). These distinctions are used correctly in the proofs.

## 3. Fresh primary verification and the adopted zero-field input

The reviewer freshly opened the official [Ding–Song–Sun arXiv v3 HTML](https://arxiv.org/html/2107.09243v3). The complete displayed setup and relevant statements were read at rendered LF 43–84; the version header was separately read at LF 0–42. The finite-graph setup at LF 48–50 permits arbitrary finite nonnegative pair couplings, with inverse temperature absorbed into them. Corollary 1.3 at LF 73–77 gives the entrywise covariance bound for arbitrary real fields. Its allowance of infinite boundary fields is more general than needed here. The header explicitly identifies v3 as 28 March 2022; the separately rendered later “Date” is not used to change that version identification.

The adopted assertion is exactly CS10, with no field-sign restriction. Remarks 1.2 and 1.4 rule out a general monotonicity assertion along a mixed-sign field ray, which CS does not invoke. An entrywise bound cannot simply be differentiated or interpreted as a matrix-order bound; the manuscript does neither. The complete DSS induction proof and subsequent applications were not freshly reviewed. This is verification and adoption of its stated theorem, not a new review of the entire external paper.

The second input is own [CV, Section 1, CV5](cubic-variance-cancellation.md), at immutable commit
[0e618aac9bc9d9567b46f627d9ea60d309b55c55](https://github.com/TheorySwampland/ising-model/blob/0e618aac9bc9d9567b46f627d9ea60d309b55c55/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/cubic-variance-cancellation.md).
The reviewer read local CV LF 1–120, including the exact unweighted switching identity and its repeated-mark and zero-partition conventions. A fresh fetch of that immutable complete raw body was compared with the complete local bytes and was equal. Only LF 1–120 count as a new mathematical reading; the complete-body byte comparison is not a complete CV proof reading.

Although CV's later normalized experiment uses adaptation and an operator bound, its displayed unweighted finite switching identity does not require either. CS adopts only that identity's zero-field sign and its nonnegative source linearity. It does not import CV's later response theorem or its six-spin estimates. No new complete review vote for CV, FD or their ancestors is claimed.

## 4. Zero-free strip and exact replica numerator: CS11–CS16

For \(z=r+ib\), positivity of the real Gibbs weights gives
\[
 Z(z)/Z(r)=E_r e^{ib\cdot\sigma}.
\]
If \(\|b\|_1\le1/2\), then every configuration satisfies \(|b\cdot\sigma|\le1/2\). Taking the real part before averaging gives the uniform lower bound \(7/8\). Consequently \(Z(z)\ne0\) and \(Z(r)^2/|Z(z)|^2\le64/49\). The real field \(r\) can be arbitrarily large and can have mixed signs. This argument never bounds \(Z(z)\) by a cancellation-prone complex numerator from below.

The analytic covariance has denominator \(Z(z)^2\), with no conjugation. Expanding the four products in
\[
 \frac12\sum_{\sigma,\tau}
  (\sigma_x-\tau_x)(\sigma_i-\tau_i)W_z(\sigma)W_z(\tau)
\]
gives two equal diagonal contributions and two equal off-diagonal contributions, hence exactly \(N_{xi}(z)\). This also holds when \(x=i\); no distinct-vertex assumption has entered.

For a fixed disagreement set \(D\), choosing \(t_D\in\{\pm1\}^D\) and \(s_{D^c}\in\{\pm1\}^{D^c}\) uniquely determines the ordered pair \((\sigma,\tau)=(s+t,s-t)\). Exchanging replicas is a different sign choice for \(t\), already included in the sum. There is no additional factor from that exchange.

For every edge,
\[
 \sigma_v\sigma_{v'}+\tau_v\tau_{v'}
 =2(s_vs_{v'}+t_vt_{v'}).
\]
An edge joining \(D\) to \(D^c\) has both displayed products zero. Fields act only on \(s_{D^c}\), since \(\sigma+\tau=2s\). The induced \(D\) model therefore has doubled nonnegative couplings and zero field, while the \(D^c\) model has doubled couplings and field \(2z\). This establishes CS13 without an omitted interaction across the two induced graphs.

The observable factor is \(2t_xt_i\) if \(x,i\in D\), and zero otherwise. Combining these facts gives precisely CS14 with coefficient two. As a direct algebraic check on the collision case, a single spin with \(x=i\) has \(N_{xx}(z)=4\); the formula gives \(2K_{\{x\}}=2\cdot2=4\). This is a symbolic consistency argument, not an executed enumeration.

The high-temperature expansion in CS15 is also exact. Summing each \(t_v\) removes every monomial with an odd exponent at \(v\); the surviving edge sets have boundary \(\{x\}\triangle\{i\}\), and each spin sum supplies a factor two. All edge factors \(\tanh(2J_e)\) are nonnegative. When \(x=i\), the boundary is empty and \(t_x^2=1\), giving the same formula. Disconnected or zero-coupling cases can give an empty admissible set, which contributes zero. The same expansion with the original couplings proves \(G_{xi}\ge0\).

Only the real zero-field factor \(K_D\) needs a positivity statement. For the other factor one uses
\[
 |Z_{D^c}(2J,2z)|\le Z_{D^c}(2J,2r)
\]
by the triangle inequality in its finite partition sum. Positivity of \(K_D\) then gives \(|N_{xi}(z)|\le N_{xi}(r)\), before any division. In particular the real numerator is nonnegative. Dividing by \(|Z(z)|^2\), applying CS11, and then applying the real-field DSS bound gives CS16. The doubled imaginary field on \(D^c\) does not require a separate zero-free assertion: its partition function is only bounded in absolute value from above.

These checks validate the entire complex step. No positivity of a complex probability law, no Hermitian covariance, and no sign of a mixed-field fourth cumulant is required.

## 5. Cauchy estimates and repeated occurrences: CS17–CS20

For the \(r\) independent auxiliary variables, the physical imaginary-field norm on the prescribed closed polydisc is at most
\[
 \sum_{v=1}^r|\operatorname{Im}\zeta_v|
 \le r/(2r)=1/2.
\]
This remains true when several \(j_v\) represent the same physical vertex, because merging their fields only decreases the applicable triangle-inequality upper bound. CS11 makes the denominator nonzero throughout this compact polydisc. Continuity gives a neighborhood of that compact set on which the finite quotient is holomorphic, so Cauchy integration on its boundary is legitimate.

Each auxiliary variable is differentiated exactly once. The Cauchy factor is therefore \(\prod_{v=1}^r (2r)=(2r)^r\), with factorial product one. Repeated physical coordinates mean repeated physical derivatives, not repeated auxiliary derivatives. For example, if two auxiliary coordinates both shift the same physical field, the coefficient of \(\zeta_1\zeta_2\) in \(f(h+\zeta_1+\zeta_2)\) is the physical second derivative, with its Taylor factorial already canceled by the cross term. Thus there is no missing factorial and no discarded repeated occurrence.

Finite partition-function differentiation identifies the mixed derivative of the analytic covariance with the \((r+2)\)-cumulant. This argument also permits collisions with \(x\) or \(i\). A global choice of a logarithm is unnecessary: the local derivative identities hold for the analytic moment quotients. CS17 is valid for every integer \(r\ge1\).

For \(r=2\), the coefficient is \(16\cdot64/49=1024/49<21\). For \(r=3\), it is \(216\cdot64/49=13824/49<283\). The rounded inequalities are written non-strictly against \(G_{xi}\), and hence remain correct at \(G_{xi}=0\). Those zero values force the corresponding cumulants to vanish, a fact used later.

For a fixed observed occurrence \(i\), multilinearity and \(0\le a_x\le w_x\) give
\[
 \sum_x a_x
  |\kappa_{4,h}(\sigma_x,\sigma_i,\sigma_j,\sigma_k)|
 \le21\sum_xa_xG_{xi}\le21F_i.
\]
Permuting the observed occurrences gives all three bounds on the same quantity and hence their minimum. The identical argument with the fifth cumulant gives the minimum over all four observed occurrences, including the future differentiation coordinate \(\ell\). This verifies CS19–CS20 without any field-dependent source adaptation.

## 6. Zero-field source comparison and diagonal payment: CS21–CS24

CS21 matches the precise unweighted CV switching identity. Its four labelled occurrences remain in the cumulant, while the current sources use symmetric difference. If a relevant current partition vanishes, the undivided identity supplies the zero interpretation. The proof never divides by a zero \(G_{xi}\) or tries to assign a conditional probability to an impossible current channel.

The source comparison in CS22 follows from multiplying a nonnegative kernel by \(a_x\le w_x\), then summing \(x\). Each zero-field source cumulant is nonpositive, so its square is monotone under this particular nonnegative-source comparison. This does not assert a general monotonicity of cumulants at mixed fields, nor a monotonicity under arbitrary signed source changes. No adaptation hypothesis is needed for this step.

The original zero-field law is invariant under simultaneous spin flip, and \(\sigma_i^2=1\). Consequently the fully diagonal source cumulant is
\[
 E_0[X_w\sigma_i^3]
 -3E_0[X_w\sigma_i]E_0[\sigma_i^2]=-2F_i.
\]
The ordered sum contains each triple \((i,i,i)\) exactly once with weight \(q_i^3\), yielding \(\mathcal T_q(0;w)\ge4D\). The argument uses an actual retained part of the tensor and does not infer a lower bound for an arbitrary separated channel.

Terms with a zero rate vanish by their weight; terms with any \(F_i=0\) vanish at every real field by CS19. Thus restricting the nonzero weighted sum to \(I_*^3\) is valid for both its initial and perturbed values.

For \(F_i,F_j,F_k\ge0\),
\[
 \min(F_i,F_j,F_k)^2
 \le(F_iF_jF_k)^{2/3}.
\]
Let \(b_i=q_iF_i^{2/3}\). Summing this inequality over all ordered triples gives \(S\le(\sum_i b_i)^3\). Hölder gives \((\sum_i b_i)^3\le n^2\sum_i b_i^3=n^2D\), with no unmentioned ordering or permutation factor. Repeated triples are part of both sums. No rate bound is used here.

Combining CS19 with this estimate and the retained diagonal lower bound gives
\[
 \mathcal T_q(h;a)\le441S
 \le441n^2D
 \le(441/4)n^2\mathcal T_q(0;w).
\]
The case \(n=0\) is treated directly, so no empty-set Hölder convention or division by \(n\) is necessary. This proves Theorem A. As the author correctly states, this proof does not need CS21–CS22 at all; its source comparison uses the absolute bound against the original \(F\), not the zero-field sign.

## 7. Irrelevant fields, actual \(L^2\) control and Theorem B: CS25–CS30

It would be incorrect to infer \(q_\ell\le1\) from adaptation when \(F_\ell=0\). CS25 resolves exactly this issue. For every real field, differentiation of the fourth cumulant in coordinate \(h_\ell\) gives a fifth cumulant; CS20 bounds its absolute value by \(283F_\ell\). If \(F_\ell=0\), this derivative is identically zero. Smoothness of the finite model permits integration along that real coordinate, so the evaluated fourth-cumulant function ignores it for all values of the other fields.

Removing such a coordinate from the argument of a function does not remove that physical vertex from the graph or replace the spin law. Nor does it claim that the remaining random fields are independent. The actual experiment and all original marginals remain fixed. This justifies zeroing irrelevant fields before the interpolation, even if their original rates are arbitrarily large but finite.

For \(i\in I_*\), \(F_i\ge w_i\) follows from nonnegative \(G\) and \(G_{ii}=1\). Since \(q_iF_i\le w_i\) and \(q_iF_i>0\), the complete chain in CS26 is correct and yields \(0<q_i\le1\). This argument is used only on \(I_*\).

For the actual random field,
\[
 E h_i(u)^2=u^2q_i^2E\sigma_i^2
 +uq_iE Z_i^2
 +2u^{3/2}q_i^{3/2}E[\sigma_i Z_i]
 =u^2q_i^2+uq_i.
\]
The last term is zero because the noise is centered and independent of the true signal. Neither spin independence nor independence of the different \(h_i\) is used. The \(L^2\) triangle inequality therefore gives CS27 on the actual joint probability space.

After zeroing irrelevant coordinates in the evaluated function, differentiating its straight real-field interpolation gives exactly the displayed fifth-cumulant integral. The coefficients \(a\) are fixed through that interpolation. Its absolute value is bounded by
\[
 283\min(F_i,F_j,F_k)\sum_{\ell\in I_*}|h_\ell|,
\]
using CS20 uniformly along the interpolation. This is a pointwise estimate before any random-field average, so there is no illicit independence assumption between the tensor and the field producing it.

For the weighted vector \(K_a(h)\), squaring and summing that pointwise estimate gives
\[
 \|K_a(h)-K_a(0)\|_{\ell^2}
 \le283\sqrt S\sum_{\ell\in I_*}|h_\ell|.
\]
Taking its actual \(L^2\) norm, then using \(\sqrt S\le n\sqrt D\le(n/2)\sqrt{\mathcal T_q(0;w)}\), proves CS28. The first factor \(n\) comes from the tensor sum; the second comes from the sum of absolute random fields. The result has coefficient \((283/2)n^2\), followed by one final square in CS8. There is no lost square root or extra tensor-order factor.

The zero-field vector \(K_a(0)\) is constant on this probability space and has norm at most \(\sqrt{\mathcal T_q(0;w)}\) by CS22. Minkowski now proves CS8 for every finite \(u\ge0\). Smallness of \(u\) is needed only to make the displayed coefficient close to one, not to make the inequality valid.

For \(a=w\), reverse triangle inequality in \(L^2(\ell^2)\) gives CS29 directly, with the exact initial norm \(\sqrt{\mathcal T_q(0;w)}\). Its lower side is truncated at zero before squaring, which gives \([1-\varepsilon_n(u)]_+^2\). Dividing by the common \(6V_w\), only when \(V_w>0\), gives CS9. This unchanged-source argument indeed does not use the zero-field source-sign input.

Before adaptation is applied, the same reasoning retains the exact field second moments and gives CS30 with \(\sum_{\ell\in I_*}\sqrt{u q_\ell+u^2q_\ell^2}\). It is therefore valid for arbitrary finite rates, as claimed. It does not on its own imply a model-uniform bound when those rates vary without a constraint.

## 8. Degeneracies, uniformity and the four-observation case

If \(V_w=0\), nonnegative \(G\) and \(G_{ii}=1\) imply \(V_w\ge\sum_xw_x^2\), hence \(w=a=0\). Every unnormalized source tensor is zero. The normalized objects are not defined in this case, and the manuscript does not claim otherwise.

If \(n\ge1\), at least one term \(q_i^3F_i^2\) in \(D\) is strictly positive. Thus \(\mathcal T_q(0;w)>0\). If \(n=0\), all weighted source tensors vanish at every real field by CS19. For \(V_w>0\), this proves the stated equivalence between \(J=0\) and an empty effective observation set. Its treatment of CS6, CS8 and CS9 is an actual zero equality, not a limit obtained by dividing by \(J\).

At \(u=0\), \(h=0\) exactly. The unchanged-source two-sided bound is an equality; the smaller-source upper bound is CS22. Zero rates, isolated vertices, disconnected graphs, zero couplings and repeated source/observation occurrences are all covered by the arguments already given. No inverse coupling or correlation is introduced.

For \(n\le4\), the coefficient in CS6 is at most \((441/4)\cdot16=1764\). Theorem A is pointwise at every real field, so its actual expectation gives CS31 at every finite \(u\). A four-cycle with all four vertices observed is included without an exact latent binary-tree representation. No cycle-specific algebra is needed and no tree-representation obstruction contradicts this estimate. The same conclusion holds with arbitrary finite hidden graph complexity when the effective observed set has at most four vertices.

For a fixed integer \(N\), \(\varepsilon_n(u)\le(283/2)N^2\sqrt{u+u^2}\to0\) uniformly over all allowed models with \(n\le N\). CS9 therefore proves the claimed ratio limit when \(J>0\), including varying models with \(J\to0\). It does not assert that this model-dependent tensor converges to one fixed limiting field or law.

If \(n\) grows, the displayed sufficient regime is \(n^2\sqrt{u+u^2}\to0\). With \(u\downarrow0\), the example \(u n^4\to0\) is valid by squaring that expression. Neither necessity nor an improvement over earlier critical-lattice shrinking-strength regimes is claimed. Taking the minimum of the two upper bounds under adaptation is legitimate; neither changes its explicit \(n\) dependence.

Consequently this work establishes a finite-graph theorem beyond tree representations but does not establish the original scale-uniform full-observation budget, a positive continuum amplitude, the critical exponent, full-sequence convergence, a non-Gaussian scaling field, the complete Osterwalder–Schrader requirements or special conformal covariance.

## 9. Coverage, provenance and execution boundary

| Reviewed part | Outcome |
|---|---|
| CS1–CS5 and deterministic-source convention | Original finite graph, original Gaussian posterior and denominator are consistent. |
| CS6–CS9 and unnumbered fixed-\(N\) limit | Proved by the subsequent arguments with exactly the stated assumptions and zero cases. |
| CS10 and external-source scope | Fresh DSS v3 verification supports the exact adopted entrywise statement. |
| CS11–CS16 | Zero-free strip, ordered replica multiplicity, induced-graph factorization, high-temperature positivity and analytic denominator all verified. |
| CS17–CS20 | All derivative orders \(r\ge1\), repeated physical occurrences, constants and source minima verified. |
| CS21–CS24 | Exact prior repeated-label input, source comparison, retained diagonal and ordered finite-sum payment verified. |
| CS25–CS30 | Zero-\(F\) field independence, adaptation scope, actual-field moments, Hilbert-space bounds and two-sided norm consequence verified. |
| CS31 and Section 7 unnumbered claims | Four-observation coefficient and all degeneracy and growing-count restrictions verified. |
| Section 8 and author source/freeze | Derivation versus imported input, reading versus retrieval, and author versus review roles are separated correctly. |

The reviewer freshly read root AGENTS.md in full and did not read AGENTS2.md. The author main, source ledger and freeze, CV, and the conditional partial audit were not modified. Only this new scratch review and its new companion source JSON were written. No repository file, other unit, remote ref, issue or external-person communication was changed by this review task.

All mathematical verification was analytic. No mathematical program, enumeration, simulation, symbolic checker, numerical grid, quadrature or legacy test was run. uv run python was used only for exact text identity, LF/CR counts, cryptographic hashes and JSON metadata. GitHub access was read-only and used for the exact CV source; the web lookup was used for the official DSS statement. One initial review-file patch expression failed JavaScript parsing before apply_patch could be called; correcting its string delimiters wrote the new review without changing any input.

The companion source JSON binds this complete review to the frozen inputs and records the actual fresh reading ranges, the repaired display truncation, the immutable CV byte equality, the primary retrieval references and the execution limits. It supplies one complete CS review vote and no new vote for the already proved inputs. No statement is made about termination of the old Ising session or recovery of its unpublished work.
