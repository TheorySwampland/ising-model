# Review of the critical stopping-record entropy passage

Review date: 2026-10-08. Focused actual-file audit of [stopping-core-separator-cost.md](stopping-core-separator-cost.md), the section “Actual critical stopping entropy,” equations (14)–(18), and the averaged endpoint inequality (19). The audit concerns a fixed original source scale \(R\), the unchanged four source profiles, a fixed finite window \(W\), and a finite cooling parameter.

**Verdict: passed.** The uniform likelihood bounds justify total-variation convergence at both endpoints and convergence of the genuine relative entropy of the limiting stopping-record laws. The deletion means and their record averages are uniformly bounded, so no moment of the core size is required. The proof does not assume a global infinite exterior-current law.

The finite stopping-record fiber, its baseline critical total-variation theorem, and the finite entropy chain rule are accepted inputs. The geometric proof of the new separator bound is outside this focused assignment. Its bounded deterministic cost is used when checking the final averaged inequality. Neither the earlier separator theorem nor those accepted proofs was rerun.

## Density and unchanged record map

Let \(m=|W|\), and fix \(u<\infty\). Tangent cooling multiplies each residue weight by \(e^{-u h(r_e)}\) on \(W\). Each degree belongs to \(\{0,1,2\}\); the full window degree lies in \([0,2m]\).

At a stopping record \(\alpha=(\boldsymbol x,F,\eta)\), the exposed degree \(T_{F,W}\) uses \(F\cap W\), while the residual vacuum degree uses \(W\setminus F\). These edge sets are disjoint. Therefore
\[
e^{-2mu}\le
e^{-uT_{F,W}}\Phi_{\Lambda\setminus F}(u)
\le1.
\]
The charged normalizer ratio
\[
a_\Lambda(u)
=\mathbb E_{\rho_{0,\Lambda}}
e^{-u\sum_{e\in W}h(r_e)}
\]
lies in the same interval. Dividing proves exactly the two-sided density bound in (15):
\[
e^{-2mu}\le f_{u,\Lambda}\le e^{2mu},
\qquad |\log f_{u,\Lambda}|\le2mu.
\]
A bound obtained by separately allowing \(2m\) degrees in both exposed and unexposed parts would lose an unnecessary factor; the manuscript correctly retains the disjoint split.

For finite \(u\), cooling preserves the support of the finite residue law. The source coefficients and deterministic query map are unchanged. Hence the two finite stopping-record laws have the same support, and (14) is their exact Radon–Nikodym derivative. The endpoint mixture retains the original product of the four source weights and the original charged normalizer.

## Fixed-record local limits

The local-spin justification for \(\Phi_{\Lambda\setminus F}\) is valid for every fixed finite record, even though the possible record sizes are unbounded.

To see the normalization explicitly, use the baseline spin law \(\mu_{0,\Lambda}\) and put
\[
D_F(\sigma)=\exp\left[-\sum_{e\in F}J_e(0)\sigma_e\right],
\qquad
C_{F,u}(\sigma)=
\exp\left[\sum_{e\in W\setminus F}
(J_e(u)-J_e(0))\sigma_e\right].
\]
Once the box contains the fixed edge sets, the parity-partition identity gives
\[
\Phi_{\Lambda\setminus F}(u)
=
\left(
\frac{\mu_{0,\Lambda}(D_F C_{F,u})}
{\mu_{0,\Lambda}(D_F)}
\right)^2
\prod_{e\in W\setminus F}
\frac{\cosh^2J_e(0)}{\cosh^2J_e(u)}.
\]
The observables are positive, bounded, and local for this fixed \(F\). Their denominator has a positive lower bound depending on \(F\), which is sufficient for pointwise convergence. Derivatives at each fixed \(u\), or on a fixed compact parameter interval, insert only bounded local spin sums. This verifies the stated limits of the normalizer and its first derivatives without constructing an exterior flow.

The same argument with \(F=\varnothing\), together with convergence of the fixed-source spin moments defining \(D_{u,\Lambda}\), proves convergence of \(a_\Lambda(u)\). Its lower bound \(e^{-2mu}\) survives, so the limiting \(a(u)\) is positive. In particular the cooled mixed deficit remains positive.

No uniform local-tilt lower bound over all \(F\) is needed. Fixed-record convergence is combined later with bounds independent of \(F\).

## Countable record law and actual relative entropy

Use the common countable space of finite query records. The accepted baseline theorem gives
\(\zeta_{0,\Lambda}\to\zeta_0\) in total variation. At every positive \(\zeta_0\)-atom, its finite query interpretation stabilizes and its finite-volume mass is eventually positive. Thus the pointwise limit of \(f_{u,\Lambda}\) is defined there by the local limits just checked.

Extending \(f_{u,\Lambda}=1\) off its finite-volume support causes no problem: it preserves the uniform bounds, changes no finite law, and is eventually irrelevant at every positive limiting atom. Define \(f_u\) on the remaining zero-mass atoms arbitrarily within the same bounds.

The required convergence is an elementary bounded-density argument:
\[
\begin{aligned}
\|f_{u,\Lambda}\zeta_{0,\Lambda}-f_u\zeta_0\|_1
\le{}&
e^{2mu}\|\zeta_{0,\Lambda}-\zeta_0\|_1\\
&+\sum_\alpha\zeta_0(\alpha)
|f_{u,\Lambda}(\alpha)-f_u(\alpha)|
\longrightarrow0.
\end{aligned}
\]
The second term tends to zero by dominated convergence on the countable space. Since each measure on the left before passage is normalized, \(\sum_\alpha f_u(\alpha)\zeta_0(\alpha)=1\). Consequently \(\zeta_u=f_u\zeta_0\) is the actual total-variation limit of the cooled finite stopping-record laws. It is equivalent to \(\zeta_0\), with the same bounded likelihood ratios.

For the reverse record entropy,
\[
\mathcal K_\Lambda(\tau)
=-\sum_\alpha\zeta_{0,\Lambda}(\alpha)
\log f_{\tau,\Lambda}(\alpha).
\]
The logarithms are uniformly bounded by \(2m\tau\) and converge on positive limiting atoms. Applying the same total-variation and dominated-sum argument gives
\[
\mathcal K_\Lambda(\tau)\longrightarrow
-\sum_\alpha\zeta_0(\alpha)\log f_\tau(\alpha)
=D_{\rm KL}(\zeta_0\Vert\zeta_\tau).
\]
This checks the stronger conclusion in (16), rather than only lower semicontinuity of relative entropy. The proof also yields
\(0\le\mathcal K(\tau)\le2m\tau\).

These are actual entropy statements for the countable stopping-record laws. They do not identify a relative entropy of an unconstructed infinite current configuration.

## Deletion mean and scalar entropy

For every fixed record and parameter,
\[
0\le M_F(u)\le2m,\qquad
0\le M_\varnothing(u)-M_F(u)\le2m.
\]
Finite edge deletion and finite cooling give the pointwise limits by the preceding local-spin argument. The same bounds hold in every finite volume. Hence varying bounded functions of the record converge in expectation under \(\zeta_{0,\Lambda}\to\zeta_0\): split the expectation difference into a total-variation term and a dominated pointwise-convergence term.

Likewise,
\[
B_0^F(\tau)=\tau M_F(0)+\log\Phi_F(\tau)
\]
is the limit of its finite vacuum exponential-family entropy and satisfies
\[
0\le B_0^F(\tau)\le2m\tau.
\]
These bounds justify convergence of its record average. Dominated convergence in \(u\in[0,\tau]\) then justifies the parameter integrals in (18); no unbounded core observable enters.

The finite charged exponential-family scalar has the same bounded-degree control. Its mean window degree can also be written, using the conditional fiber, as the record average of
\[
T_{F,W}+M_F(0),
\]
where the two terms use disjoint portions of \(W\). Thus its scalar limit exists without a full exterior-flow limit. The manuscript correctly interprets full charged-flow entropies only through these local scalar limits.

Finally, the finite derivative of \(\log D_u\) has a local-spin expression involving only the fixed source supports and the finite cooling window. Convergence of the relevant bounded local observables and positivity of \(D_0\) identify its limit with the actual critical \(\delta_0\). No interchange with a thermodynamic derivative of an extensive partition function is required.

## Chain rule, sign, and averaged certificate

The finite entropy identity has the signs
\[
L(\tau)=\tau\delta_0+B_0^\varnothing(\tau)-B_p(\tau),
\qquad
B_p(\tau)=\mathcal K(\tau)
+\mathbb E_{\zeta_0}B_0^F(\tau).
\]
The preceding convergence checks therefore pass it exactly to (17). For a fixed record,
\[
\partial_u\log\Phi_F(u)=-M_F(u),
\]
so subtraction gives precisely
\[
B_0^\varnothing(\tau)-B_0^F(\tau)
=\tau\mathcal M_W(0,F)
-\int_0^\tau\mathcal M_W(u,F)\,du,
\]
as asserted in (18). The deletion mean is nonnegative; the entropy difference itself need not be.

The deterministic cost bound used in the final step is
\[
0\le\mathcal M_W(0,F)
\le\mathfrak C_W(V(F))\le m_*|W|.
\]
The last bound makes the random optimized cost integrable without a moment assumption on \(|A|\), \(|F|\), or a covering content. The set of finite enclosing domains is countable. Passing each fixed-domain inequality first and then taking its infimum is legitimate and makes no unsupported interchange of an infimum with a limit or expectation.

Combining (17)–(18) gives
\[
L(\tau)+\mathcal K(\tau)
\le\tau\delta_0+
\tau\mathbb E_{\zeta_0}\mathcal M_W(0,F)
\le\tau\delta_0+
\tau\mathbb E_{\zeta_0}\mathfrak C_W(V(F)).
\]
The established nonnegativity of \(\delta_0\) justifies the positive part in (19). Every average remains under the original critical record law, and the same four source profiles occur at both endpoints.

## Scope and verification

The proof is valid for each fixed original \(R\), finite \(W\), and finite \(\tau\). Its uniform bounds are uniform in outer volume and stopping record; they are not asserted to remain uniform when \(|W|\), \(\tau\), or the source scale varies. No source-scale tightness or nonzero limiting fourth amplitude follows from this passage alone.

The assigned source section and endpoint inequality were read and reconstructed in full. A second independent narrow read confirmed the density, total-variation, relative-entropy, and varying-observable arguments. The unrelated formatting issue in the finite-domain annotation of (10) was reported to the author and repaired; the geometric derivation of (1)–(13), the later calibration, and any forthcoming canonical manuscript are outside this review's scope.

Only this focused review was written. No accepted proof was rerun, no source or separator file was edited, and no numerical experiment or commit was made.
