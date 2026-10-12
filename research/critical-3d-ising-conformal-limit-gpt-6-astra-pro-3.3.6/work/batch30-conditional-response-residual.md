# Small-strength conditional response in the actual selected Gaussian pool

Ising 3.3.6, 2026-10-12 UTC. Authors/development: **/root/conformal_os_bridge and /root**; root supplied the PN conditional-response direction, and the present author derived the estimates below. This is an author manuscript awaiting complete nonauthor review. PN and GC remain frozen.

**Result.** For PN's unchanged pre-color selection and actual pool observer, its canonical projected full tanh probe has response at most \(C_B\alpha(\sqrt\alpha+\sqrt{\lambda_R/W_R})\). The full-minus-projected response has leading term
\(\kappa^2\alpha[V_R/(\lambda_RW_R)]\int\operatorname{Var}(U_R\mid\mathcal O_{R,\alpha})\,d\nu_R\),
with an explicit remainder of that order. Thus the response expansion holds whenever \(R\to\infty\) and \(\alpha_R\to0\), with **no relative-speed condition**. A separate strong-norm expansion has a sufficient extra condition stated below. These statements concern the canonical conditional expectation of the literal full probe, not every bounded pool probe.

## 1. Same law, normalization, observer and paid inputs

At every real \(R\ge1\), use the original infinite critical free zero-field nearest-neighbor Ising state, its full summable Gaussian source and original normalizers:
\[
 w(z)=e^{-|z|_2^2/(2R^2)},\quad W=\sum_z w(z),\quad
 V=\mu\Big(\sum_z w(z)\sigma_z\Big)^2,\quad
 \lambda=\sum_z w(z)G_c(0,z),\quad
 s=\lambda/W,\quad v=V/(\lambda W).
 \tag{SR1}
\]
Here \(s\) is a source ratio, not OPP's deficit-plus-colored-variance parameter. Retain PN/SSG's original two ordered mark priors, both integer currents, ordinary completion, full record \(\beta\), and actual finite site pool \(E=E_\beta\), including queried-zero endpoints. Append the unchanged current/color/augmentation/physical-spin kernel. Let \(0\le j\le B<\infty\) be the same actual completed **pre-color** density. It need not be measurable in \(\beta\). Multiplying the full law by \(j\) gives the finite measure \(\nu\) of mass \(m\).

Keep the deterministic original channel, for finite \(\alpha\ge0\),
\[
 Y_z^i=\sqrt{\alpha w(z)/\lambda}\,\sigma_z^i+Z_z^i,\quad
 \mathcal O=\mathcal O_{R,\alpha}=\sigma(\beta,Y_E^1,Y_E^2),\quad
 M_i=\sum_z w(z)\sigma_z^i,\quad X_i=M_i/\sqrt V,\quad
 U=X_1X_2,\quad \tau=\alpha v.
 \tag{SR2}
\]
The noises remain independent of the entire pre-noise experiment. All conditional expectations below use \(\nu/m\) when \(m>0\), and all norms and integrals use \(\nu\). At \(m=0\), every displayed unnormalized energy, norm and response is defined to be zero; no conditional probability is formed. The case \(B=0\) is included this way.

Write \(r=W_E/W\), \(p_{\rm D}=\tanh^2\beta_c\), and define fixed constants
\[
 A_B=\frac{2B}{p_{\rm D}^2},\quad Q_B=105\sqrt2 B,\quad
 K_B=\sqrt{210}B,\quad H_B=3\sqrt{105}B,\quad
 D_B=\sqrt{A_BQ_B}.
 \tag{SR3}
\]
The old WPV26/OPP21 pool bound, PN7–8, SSG29–31 and SAC2–4 give
\[
 \begin{gathered}
 \int W_E^2d\nu\le A_B\lambda^2,\qquad
 \int r^2d\nu\le A_Bs^2,\qquad 0<s\le1,\quad s\le C/R,\quad c_G\le v\le1,\\
 u_2:=\int U^2d\nu\le3\sqrt3B,\qquad
 u_6:=\tfrac12\int U^2(X_1^2+X_2^2)d\nu\le H_B,\\
 \int X_i^4d\nu\le K_B,\qquad \int U^4d\nu\le Q_B.
 \end{gathered}
 \tag{SR4}
\]
For the last line, the actual unnormalized physical density is at most \(Bh\) relative to \(\eta=\mu\otimes\mu\), with \(\|h\|_{L^2(\eta)}^2\le2\). Cauchy and the original eighth-moment ceiling \(E_\mu X^8\le105\) give respectively \(B\sqrt{2\cdot105}\) and \(B\sqrt2\cdot105\). Only this reference pair is independent. The pool bound is used before selection via \(j\le B\); no conditional padding law after selection is asserted.

Let \(F\), \(\mathcal H\), \(F^{\mathcal H}\) and \(F^{\mathcal O}\) be exactly PN10–16:
\[
 \begin{gathered}
 F=\tfrac12[1+\tanh(T_1)\tanh(T_2)],\quad
 T_i=\sum_z\sqrt{w(z)/W}\,Y_z^i,\quad
 F^{\mathcal H}=E[F\mid\mathcal H],\quad F^{\mathcal O}=E[F\mid\mathcal O],\\
 u=E[U\mid\mathcal O],\quad I=\int u^2d\nu,\quad
 K=\int(U-u)^2d\nu=u_2-I,\quad S=F^{\mathcal H}-F^{\mathcal O}.
 \end{gathered}
 \tag{SR5}
\]
The field \(\mathcal H\) contains \(\mathcal O\), the pre-color variables and the full physical pair. Thus \(U\) is \(\mathcal H\)-measurable. Both the conditional projection and the observer in SR5 are allowed to vary with \(\alpha\); no derivative of a conditional expectation or comparison between different selected laws will be taken.

## 2. One global sign gives a uniform small-strength energy bound

The original kernel has separate global replica-flip symmetries with the pre-color variables fixed. Indeed, for the first-replica flip send every raw-component color \(q\) to \(-q\), and every augmented-component first sign to its negative. Equal-color eligibility and the augmented graph are unchanged, the second replica \(q\sigma^1\) is unchanged, and all independent fair-sign/color laws are preserved. A second-replica flip uses global \(q\)-reversal alone. This is the old SSG/SAC symmetry, now used with the original record and \(j\) retained. In particular \(\int U\,d\nu=0\). An arbitrary spin-dependent pre-noise selector would not have this guarantee and is outside this statement.

For an upper bound only, fix the origin and reveal
\[
 \mathcal A=\sigma\big(\beta,j,(\sigma_z^1\sigma_0^1)_z,(\sigma_z^2)_z\big),
 \quad \epsilon=\sigma_0^1,\quad
 U=\epsilon U_*,\quad
 U_*=\frac{\big(\sum_z w(z)\sigma_z^1\sigma_0^1\big)M_2}{V}.
 \tag{SR6}
\]
Every generator of \(\mathcal A\) is invariant under the first flip. For every \(\mathcal A\)-event, that measure-preserving involution swaps its two values of \(\epsilon\), so \(\epsilon\) is a fair sign conditionally on \(\mathcal A\), also under the selected probability. \(U_*\) and the pool are \(\mathcal A\)-measurable. This argument applies directly to the countable spin pair and does not condition on an event specifying one infinite configuration.

The enlarged observation contains \(\mathcal O\). Given \(\mathcal A\), the second replica's signal is already known and its noise supplies no information about \(\epsilon\). The first channel has sufficient statistic
\[
 L=\sum_{z\in E}\sqrt{\alpha w(z)/\lambda}\,
                   (\sigma_z^1\sigma_0^1)Y_z^1
   =t\epsilon+\sqrt t\,Z,\qquad t=\alpha W_E/\lambda,
 \quad E[U\mid\mathcal A,Y_E^1,Y_E^2]=U_*\tanh L.
 \tag{SR7}
\]
The pool is a set of sites; repeated marks or repeated queried endpoints do not duplicate a Gaussian coordinate or its dose. The original repeated-mark probabilities remain in the law. The factor in \(t\) is one channel, since the second physical replica has been revealed in this enlargement.

For the fair binary channel, \(Q(t)=E\tanh^2(t+\sqrt tZ)=E\tanh(t+\sqrt tZ)\). The identity follows by conditioning the hidden sign on its observation. Subtracting \(E\tanh(\sqrt tZ)=0\) and using the one-Lipschitz property gives \(Q(t)\le t\); also \(0\le Q(t)\le1\) and \(Q(0)=0\). This is SSG20/OPP10's old binary calculation. Conditional Jensen and Cauchy now give
\[
 \boxed{\quad
 I\le\int U^2Q(\alpha W_E/\lambda)d\nu
 \le\frac{\alpha}{\lambda}
       \left(\int U^4d\nu\int W_E^2d\nu\right)^{1/2}
 \le D_B\alpha .
 \quad}
 \tag{SR8}
\]
No small Binder deficit or colored-FK variance is needed. The extra orbit and spin information was used only for this upper bound, not granted to the actual observer. In particular, at \(\alpha=0\), \(I=0\).

## 3. A genuinely pool-measurable baseline

For \(a\ge0\) let \(\gamma_a(x)=E\tanh(x+\sqrt a Z)\), and write \(g=\gamma_1\). Each is odd and one-Lipschitz, hence \(|\gamma_a(x)|\le|x|\). Put
\[
 \mu_i=\sqrt{\alpha/(\lambda W)}M_i=\sqrt\tau X_i,\quad
 \mu_{E,i}=\sqrt{\alpha/(\lambda W)}\sum_{z\in E}w(z)\sigma_z^i,\quad
 \zeta_i=\sum_{z\in E}\sqrt{w(z)/W}\,Z_z^i,\quad
 T_{E,i}=\mu_{E,i}+\zeta_i .
 \tag{SR9}
\]
Conditional on all pre-noise variables, \(\zeta_1,\zeta_2\) are independent \(N(0,r)\). PN16 gives the exact formula
\[
 F^{\mathcal H}
 =\tfrac12[1+\gamma_{1-r}(\mu_1+\zeta_1)
                   \gamma_{1-r}(\mu_2+\zeta_2)].
 \quad
 H_0:=\tfrac12[1+\gamma_{1-r}(T_{E,1})
                   \gamma_{1-r}(T_{E,2})]\in L^2(\mathcal O,\nu).
 \tag{SR10}
\]
Unlike a noise sum with its unknown spin signal subtracted, \(T_{E,i}\) is an actual observable. \(r\) is determined by \(\beta\). Thus \(H_0\) is a bounded legal pool function. Gaussian averaging combines variances \(r\) and \(1-r\), so its pre-noise conditional mean is \(\tfrac12[1+g(\mu_{E,1})g(\mu_{E,2})]\). Mean-zero \(U\), the Lipschitz bound, Hölder with powers \(4,4/3\), and \(0\le r\le1\) give
\[
 \begin{split}
 \left|2\int U H_0d\nu\right|
 &\le\frac{\alpha}{\lambda W}\int |U|W_E^2d\nu
 =\frac{\alpha}{s}\int |U|r^2d\nu\\
 &\le\frac{\alpha}{s}Q_B^{1/4}
       \left(\int r^{8/3}d\nu\right)^{3/4}
 \le c_B\alpha\sqrt s,\qquad c_B=Q_B^{1/4}A_B^{3/4}.
 \end{split}
 \tag{SR11}
\]
The final division by \(s>0\) leaves \(\sqrt s\), not an inverse power of \(\alpha\).

Define
\[
 a_B=\tfrac12(K_B^{1/4}+A_B^{1/4})^2,\qquad
 b_B=\left[2\{\sqrt{A_BK_B}+A_B\}\right]^{1/2}.
 \tag{SR12}
\]
Then
\[
 \boxed{\qquad
 \|F^{\mathcal H}-H_0\|_2
 \le a_B\alpha+b_B\sqrt{\alpha s}.
 \qquad}
 \tag{SR13}
\]
Here is the full norm calculation. Set \(d_i=\mu_i-\mu_{E,i}\). The two-factor Lipschitz inequality bounds the absolute difference in SR13 by
\(\tfrac12\{|d_1|(|\mu_2|+|\zeta_2|)+|d_2|(|\mu_{E,1}|+|\zeta_1|)\}\).
We have
\(\|\mu_i\|_4\le\sqrt\alpha K_B^{1/4}\) and
\(\|\mu_{E,i}\|_4\le\sqrt\alpha A_B^{1/4}\):
the second follows from \(W_E^4\le W^2W_E^2\) and SR4. Hölder and Minkowski therefore bound the two signal-product terms, including their half factor, by \(a_B\alpha\).
For each noise term, conditional independence and \(d_i^2\le2\mu_i^2+2\mu_{E,i}^2\) give
\[
 \int d_i^2\zeta_{3-i}^2d\nu
 =\int r d_i^2d\nu
 \le2\alpha s\{\sqrt{A_BK_B}+A_B\}=b_B^2\alpha s .
 \tag{SR14}
\]
Indeed \(\int r\mu_i^2\le\tau s\sqrt{A_BK_B}\), while
\(\mu_{E,i}^2\le\alpha r^2/s\) and
\(\int r^3\le\int r^2\le A_Bs^2\).
The two noise terms and their half factor give the other term of SR13. No higher pool moment has been assumed.

## 4. Canonical projected response and the conditional-variance main term

Since \(H_0\) is \(\mathcal O\)-measurable, two exact projection identities imply
\[
 \mathcal R_{\rm pool}:=2\int U F^{\mathcal O}d\nu
 =2\int U H_0d\nu+2\int u(F^{\mathcal H}-H_0)d\nu .
 \tag{SR15}
\]
Combining SR8, SR11 and SR13 proves, at every finite \(\alpha\ge0\),
\[
 \boxed{\quad
 |\mathcal R_{\rm pool}|
 \le C_1\alpha^{3/2}+C_2\alpha\sqrt s,\qquad
 C_1=2a_B\sqrt{D_B},\quad C_2=c_B+2b_B\sqrt{D_B}.
 \quad}
 \tag{SR16}
\]
In particular the pure observed-noise part was removed by an observable baseline before Cauchy was applied. It was not treated as an independent response obstruction.

Let \(\kappa=g'(0)=E\operatorname{sech}^2 Z>0\). The third derivative of tanh has absolute value at most two, so the deliberately loose Taylor bound \(|g(x)-\kappa x|\le|x|^3\) holds for all real \(x\). Together with \(|g(x)|\le|x|\) and \(\kappa\le1\), it gives
\[
 |g(x)g(y)-\kappa^2xy|\le |xy|(x^2+y^2).
 \tag{SR17}
\]
The pre-noise mean of the full probe is \(\tfrac12[1+g(\mu_1)g(\mu_2)]\). Thus the same selected sixth-moment ceiling in SR4 proves
\[
 \mathcal R_{\rm full}:=2\int U Fd\nu
 =\kappa^2\tau u_2+e_{\rm full},\qquad
 |e_{\rm full}|\le2H_B\tau^2 .
 \tag{SR18}
\]
No differentiation of \(\mathcal O_{R,\alpha}\) has occurred.

PN17's exact response gap is
\[
 \mathcal D:=\mathcal R_{\rm full}-\mathcal R_{\rm pool}
 =2\int (U-u)S\,d\nu .
 \tag{SR19}
\]
Since \(K=u_2-I\), SR8, SR16 and SR18 yield the explicit main-term estimate
\[
 \boxed{\quad
 |\mathcal D-\kappa^2\alpha vK|
 \le2H_B\tau^2+\kappa^2D_B\tau\alpha
       +C_1\alpha^{3/2}+C_2\alpha\sqrt s .
 \quad}
 \tag{SR20}
\]
Consequently, on any already stipulated family with fixed \(B\), \(R\to\infty\) through real scales and \(\alpha_R>0\) tending to zero,
\[
 \mathcal R_{\rm pool}=o(\alpha_R),\quad I=O_B(\alpha_R),\quad
 \mathcal D/\alpha_R-\kappa^2v_RK_R\longrightarrow0,
 \qquad
 \mathcal D=o(\alpha_R)\ \Longleftrightarrow\ K_R\longrightarrow0.
 \tag{SR21}
\]
The equivalence uses \(c_G\le v_R\le1\), \(\kappa>0\), and \(K_R\ge0\). No relation between \(s_R\) and \(\alpha_R\) is required. Because \(I=O_B(\alpha_R)\), the last condition is also equivalent to \(u_{2,R}\to0\) in this joint limit. This is an asymptotic criterion for the canonical response difference, not a newly constructed family.

## 5. What follows, and does not follow, for the strong conditional residual

A precise stronger-norm expansion is also available, with a distinct sufficient regime. Put
\(A_{\rm spin}=\tfrac12[1+g(\mu_1)g(\mu_2)]\),
\(N=F^{\mathcal H}-A_{\rm spin}\), and
\(R_{\rm spin}=A_{\rm spin}-\tfrac12-\tfrac12\kappa^2\tau U\).
Conditional on the pre-noise variables, each \(\gamma_{1-r}(\mu_i+\zeta_i)\) has variance at most \(r\) by the independent-copy one-Lipschitz variance identity. The two factors are independent and have respective means \(g(\mu_i)\). Their product variance gives the first estimate below. For the second, SR17 and the additional bound on its left side by \(2|xy|\) imply
\(R_{\rm spin}^2\le\tfrac12\tau^3U^2(X_1^2+X_2^2)\).
Hence
\[
 \|N\|_2^2\le\tfrac14\{A_Bs^2+2\tau s\sqrt{A_BK_B}\},
 \qquad \|R_{\rm spin}\|_2^2\le H_B\tau^3.
 \tag{SR22}
\]
Projection contraction under the same selected probability now gives
\[
 \left\|S-\frac{\kappa^2\tau}{2}(U-u)\right\|_2
 \le \rho_R:=
 \sqrt{H_B}\tau^{3/2}
 +\tfrac12\{A_Bs^2+2\tau s\sqrt{A_BK_B}\}^{1/2}.
 \tag{SR23}
\]
Along \(R\to\infty\), \(\alpha_R\to0\), with the additional sufficient condition \(s_R=o(\alpha_R)\), this proves
\[
 \left|\frac{\|S_R\|_2}{\alpha_R}
       -\frac{\kappa^2v_R}{2}\sqrt{K_R}\right|\longrightarrow0,
 \qquad
 \|S_R\|_2=o(\alpha_R)\ \Longleftrightarrow\ K_R\to0 .
 \tag{SR24}
\]
The relative-speed condition is sufficient for this norm estimate; it is not asserted necessary. Without it, SR19–21 still show that \(\|S_R\|_2=o(\alpha_R)\) requires \(K_R\to0\), because \(K_R\le3\sqrt3B\). No strong-norm sufficiency outside the displayed regime is claimed.

For example, on the same already specified fixed-\(B\), mass-\(m_0\) family where SAC14 gives \(u_{2,R}\ge c_*>0\) eventually, and with \(\alpha_R\to0\), SR8 gives \(K_R\ge c_*/2\) eventually. SR20 then gives, for every sufficiently large real scale on that family,
\[
 \mathcal D_R\ge\frac{\kappa^2c_Gc_*}{4}\alpha_R,\qquad
 \|S_R\|_2\ge
 \frac{\kappa^2c_Gc_*}{8\sqrt{3\sqrt3B}}\alpha_R .
 \tag{SR25}
\]
Here SR19 and Cauchy give the norm bound. The constants follow once the vanishing error in SR20 divided by \(\alpha_R\) is below \(\kappa^2c_Gc_*/4\). SAC supplies this positive \(u_2\) premise on a stipulated small-deficit family; this manuscript supplies neither that family's existence nor its positive mass. SR25 needs no relative-speed condition.

## 6. Fixed-law passage, sources and exact scope

Everything is first defined on the already constructed original critical law at fixed real \(R\). The original source sums converge absolutely, and the full Gaussian statistics converge in L2 because their coefficient vectors have squared norm one. The actual pool is finite almost surely. Its sums, dose and \(H_0\) are therefore defined directly on the unchanged record. Conditional Gaussian averaging is justified after fixing the pre-noise pool; multiplication by the pre-color \(j\) leaves that kernel intact. The orbit construction uses measurable countable coordinates and a finite symmetry group. It does not take an infinite-volume limit of a new conditional phase. These are the inherited SSG/WPV/OPP fixed-law and source-restoration contracts.

At \(\alpha=0\), \(U\) has zero conditional mean given the independent Gaussian pool and the pre-color record, \(I=0\), and \(F^{\mathcal H}=H_0\) is already \(\mathcal O\)-measurable. Thus \(S\), both responses and their difference vanish. All ratio assertions are restricted to positive \(\alpha\). The cases \(r=0\) and \(r=1\) use the ordinary zero-variance Gaussian conventions; no conditional density is divided by either quantity. Positive \(V,\lambda,W\) retain their original meaning throughout.

The twelve baseline proof/formation source bodies total 2973 LF / 275736 bytes; one additional later P64 report is retained for report-level comparison below. The new source ledger and manifest record their immutable paths, bytes and actual reading scope. PN main and its complete review were freshly fetched at **db36a56e508f6d96656ccec4fa663adfa3f03024**, at this unit's work/batch29-selected-pool-noise-gap.md and msg/batch29-review-selected-pool.md, and match the original frozen bodies exactly. This author authored PN and accepted its sole independent review; that history is not a review of the present manuscript.

The other ten bodies are the same completely personally read and byte-checked SAC/SSG/WPV/OPP main/review/source records used by PN, at their retained **e939f2339f308fb4fa47d9b16a4aa76b033fcab3** and **7ff512d8cf5a69fa91b8282a1420848d311578e8** pins. This investigation freshly reread PN, SAC, SSG and OPP main texts completely; its other source readings are exact-version personal reuse, with targeted rereads identified in the ledger. No new remote GET or recursive ancestor review is claimed for those ten copied sources.

SSG already supplies the global-flip symmetry, binary posterior bound, full probe and source/moment comparisons; WPV supplies the original pool moment; SAC supplies its conditional selected-\(u_2\) payment; OPP supplies a different complete-predictor upper bound under deficit plus colored-variance collapse. PN already isolates the exact conditional covariance SR19 and distinguishes it from exterior Gaussian noise. The new step here is the orbit energy bound combined with the observable \(H_0\) subtraction, paying the canonical response residual without a relative-speed condition. In the complete bounded source packet and targeted text check, that displayed combination and its SR20–25 consequences were not already present. This is not a repository-wide novelty claim. All source theorems and previous reviewers retain their credit.

After the analysis and initial main were written, but before this freeze, root identified the newly published 3.3.1 P64 report. I freshly fetched and completely read its 115 LF / 11842 bytes at **b3549e13a19c56a3318d9d6ac78fcb5955aa8545**, output/continuation-p64-prediction-at-weak-observation-strength-2026-10-12.md. It reports an earlier two-global-phase upper enlargement, an \(\alpha^2\) optimal-energy bound on a fixed pool-mass gate using Binder plus colored-variance collapse, and a gated full-observer information residual. That priority for relative-phase enlargement is retained; no novelty is claimed for the enlargement idea itself. P64's proof, paired review and formation were not read or adopted here. SR instead keeps the original ungated selection and treats the canonical full-probe projection with the joint small-\(\alpha\), large-\(R\) bounds above. It does not improve or supersede the reported gated theorem. The report supplies no proof premise to SR1–25.

No stronger double-orbit energy rate or higher pool moment is needed or asserted. In particular, SR16 does not bound \(2\int U H\,d\nu\) for every bounded \(\mathcal O\)-measurable \(H\). Cauchy from SR8 would only give the generic order-\(\sqrt\alpha\) bound for a bounded centered pool test, which leaves possible order-\(\alpha\) responses open. Nor does this small-strength result decide fixed positive strength. The ordinary full-probe noise variance remains irrelevant to the response obstruction proved here.

All new calculations are analytic, using only the exact adopted finite-model, moment and critical-law contracts and elementary Gaussian conditioning. No new external primary theorem, mathematical program, enumeration, scan or simulation is used. Python via uv run handles only file/text/JSON identities. Only this new scratch directory is written; old author/reviewer freezes, source originals, repository, Forum and other units remain unchanged. AGENTS2, Actions and unassigned candidates are not read.

The original positive actual pool amplitude, native/Binder surplus, actual virial approximation and complete non-Gaussian conformal scaling limit remain **OPEN**.
