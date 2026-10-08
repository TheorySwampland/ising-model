# Source audit and target-state pressure bound

Date: 2026-10-09 (Asia/Shanghai). Unit: Ising 3.3.9. Source branch: `zero_source`.
Repository baseline: `27f594bc58edea146ca5e5fe31786d3809807ef5`.

## Result

This branch establishes the pressure comparison needed by a Newman-type non-Gaussianity criterion directly for the specified infinite critical free state. The proof fixes the order of limits and uses finite-range Gibbs conditioning and ordinary FKG association. It does not require the disputed higher-cumulant coupling monotonicity argument.

For an integer cube \(B\), write \(S_B=\sum_{x\in B}\sigma_x\). If \(P(h)\) is the infinite-volume pressure difference between homogeneous dimensionless fields \(h\) and \(0\), then

\[
\log\mathbb E_{\mu_{\beta_c}^{\mathrm f}}e^{hS_B}\leq |B|P(h).
\tag{1}
\]

For any finite positive source \(0\leq w_x\leq A\mathbf1_B(x)\), with \(V_w=\mathbb E S_w^2>0\), this gives

\[
\log\mathbb E e^{tS_w/\sqrt{V_w}}
\leq |B|P(A t/\sqrt{V_w}).
\tag{2}
\]

A uniform upper bound on the right side with strictly subquadratic growth supplies a positive normalized fourth-cumulant defect. The pressure upper bound and its matching variance amplitude remain unproved for the target model. Thus (1)–(2) repair a theorem-application and measure-order issue; they are not a new positive continuum amplitude. No novelty relative to the literature is claimed.

The independent boundary input usable by the main branch is

\[
b_\ell:=\langle\sigma_0\rangle^+_{[-\ell,\ell]^3\cap\mathbb Z^3,\beta_c,0}
\downarrow0.
\tag{3}
\]

Its exact primary source and the absence of a rate in the adopted result are recorded below.

## Convention

The magnetic parameter \(h\) below is the coefficient of \(\sum_x\sigma_x\) in the Gibbs exponential. In particular it already includes a factor of inverse temperature if a source uses a physical magnetic field. Set

\[
Z^\mathrm f_\Lambda(h)=
\sum_{\sigma\in\{-1,1\}^{\Lambda}}
\exp\left(\beta_c\!\sum_{\{x,y\}\subset\Lambda:\,x\sim y}\sigma_x\sigma_y
+h\sum_{x\in\Lambda}\sigma_x\right),
\]

and

\[
P(h)=\lim_{n\to\infty}\frac1{|\Lambda_n|}
\log\frac{Z^\mathrm f_{\Lambda_n}(h)}{Z^\mathrm f_{\Lambda_n}(0)}.
\tag{4}
\]

Here \(\Lambda_n\) is any fixed-shape rectangular van Hove exhaustion. The finite-range thermodynamic limit exists; a direct boundary comparison below identifies the same limit for the moment generating function under the already constructed infinite state. \(P\) is even, convex, and \(P(0)=0\). Let \(\mu=\mu_{\beta_c}^{\mathrm f}\). It is translation invariant, spin-flip invariant, and FKG associated, by passage from finite free boxes for bounded local observables.

The ordinary FKG theorem is Proposition 1 of Fortuin–Kasteleyn–Ginibre, *Correlation inequalities on some partially ordered sets*, CMP 22 (1971), 89–103, [DOI](https://doi.org/10.1007/BF01651330), [original PDF](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf). The proposition and its proof were read. The coordinatewise spin lattice is finite and distributive. Nonnegative pair couplings make its Gibbs weight log-supermodular, so the theorem applies to increasing real functions. Iteration applies to finite products of nonnegative increasing functions.

## Boundary comparison

For a finite set \(\Lambda\), let \(\partial_e\Lambda\) be the nearest-neighbor edges with exactly one endpoint in \(\Lambda\). Given an exterior spin configuration \(\tau\), the conditional Gibbs weight differs from the free weight by

\[
\exp H_\partial(\sigma,\tau),\qquad
H_\partial(\sigma,\tau)=\beta_c
\sum_{\substack{x\in\Lambda,\,y\notin\Lambda\\x\sim y}}
\sigma_x\tau_y.
\]

Consequently \(|H_\partial|\leq\beta_c|\partial_e\Lambda|\). The conditional expectation of \(e^{hS_\Lambda}\) is a ratio of partition functions with the same exterior condition, so

\[
e^{-2\beta_c|\partial_e\Lambda|}
\frac{Z^\mathrm f_\Lambda(h)}{Z^\mathrm f_\Lambda(0)}
\leq
\mathbb E_\mu[e^{hS_\Lambda}\mid\sigma_{\Lambda^c}=\tau]
\leq
e^{2\beta_c|\partial_e\Lambda|}
\frac{Z^\mathrm f_\Lambda(h)}{Z^\mathrm f_\Lambda(0)}.
\tag{5}
\]

The inequality is uniform in \(\tau\). Averaging over the DLR boundary and dividing the logarithm by \(|\Lambda|\) proves

\[
\lim_{n\to\infty}\frac1{|\Lambda_n|}
\log\mathbb E_\mu e^{hS_{\Lambda_n}}=P(h).
\tag{6}
\]

Only the ratio \(|\partial_e\Lambda_n|/|\Lambda_n|\to0\) is used. The infinite state is fixed throughout (5)–(6); it is not replaced by a finite free state at the growing observation scale. No estimate uniform in a simultaneous magnetic/volume limit is being asserted by (6).

## Tiling proof

Let \(B=\prod_{j=1}^3\{0,\ldots,L_j-1\}\), up to translation, and let \(\Lambda_n\) be the disjoint union of \(n^3\) translates \(B_i\) forming a rectangular box. For \(h\geq0\), each \(e^{hS_{B_i}}\) is a nonnegative increasing spin function. FKG and translation invariance give

\[
\mathbb E_\mu e^{hS_{\Lambda_n}}
=\mathbb E_\mu\prod_{i=1}^{n^3}e^{hS_{B_i}}
\geq\prod_{i=1}^{n^3}\mathbb E_\mu e^{hS_{B_i}}
=\bigl(\mathbb E_\mu e^{hS_B}\bigr)^{n^3}.
\]

Divide the logarithm by \(n^3|B|\), use (6), and obtain (1). Spin-flip symmetry proves the same result for \(h<0\). The proof actually works for every rectangular block, and needs no reflection positivity once the state and pressure are given.

For completeness, comparison of positive source weights also follows from FKG. Write

\[
K(\mathbf h)=\log\mathbb E_\mu
\exp\left(\sum_xh_x\sigma_x\right)
\]

for a finite nonnegative field vector. At any such vector,

\[
\partial_{h_x}K(\mathbf h)
=\frac{\mathbb E_\mu\left[\sigma_xe^{\sum_yh_y\sigma_y}\right]}
{\mathbb E_\mu e^{\sum_yh_y\sigma_y}}\geq0,
\]

because \(\sigma_x\) and the exponential are increasing and \(\mathbb E_\mu\sigma_x=0\). Increasing the coordinates from \(t w_x/\sqrt{V_w}\) to \(tA\mathbf1_B(x)/\sqrt{V_w}\), for \(t\geq0\), proves (2); spin flip covers negative \(t\).

The existing [Lee–Yang route](../../critical-3d-ising-conformal-limit/work/lee-yang-route.md), read at the baseline above, gives a sharper comparison by differentiating the local-field tilt and using homogeneous-field monotonicity. The purpose here is the independent FKG/DLR proof of the pressure comparison, not a claim to improve that source-response estimate.

## Exact pressure scale

Let \(X_w=S_w/\sqrt{V_w}\), so that \(\mathbb E X_w=0\), \(\mathbb E X_w^2=1\), and \(X_w\) is symmetric. Since \(\cosh u\geq1+u^2/2\), (2) implies the unconditional lower bound

\[
|B|P(A t/\sqrt{V_w})
\geq\log\mathbb E e^{tX_w}
\geq\log(1+t^2/2).
\tag{7}
\]

Thus the scaled pressure is already bounded away from zero for every fixed \(t\ne0\). An upper bound at that same scale is the nontrivial input. Thermodynamic nonanalyticity and divergence of susceptibility do not supply it.

Here is a precise quantitative form of the missing upper condition. Define

\[
g_w=-\kappa_4(X_w)=3-\mathbb E X_w^4.
\]

For the positive Ising source, ordinary Lee–Yang and the canonical product give

\[
0\leq\frac{t^2}{2}-\log\mathbb E e^{tX_w}
\leq\frac{g_wt^4}{24}.
\tag{8}
\]

The constants can be checked directly: write the normalized zeros as \(\pm i\rho_j\), use \(2\sum_j\rho_j^{-2}=1\) and \(g_w=12\sum_j\rho_j^{-4}\), and sum \(0\leq u-\log(1+u)\leq u^2/2\) with \(u=t^2/\rho_j^2\). For finite support, boundedness gives exponential type one; the product has no quadratic exponential factor. The infinite-state positive-source Lee–Yang property follows by finite enclosing-box limits and Hurwitz. This uses neither pointwise signs of all mixed Ursell functions nor monotonicity of cumulants under coupling changes.

For a sequence of positive sources \(w_R\leq A_R\mathbf1_{B_R}\), it follows from (2) and (8) that

\[
|B_R|P(A_Rt_*/\sqrt{V_R})\leq t_*^2/2-\varepsilon
\quad\Longrightarrow\quad
g_R\geq\frac{24\varepsilon}{t_*^4}.
\tag{9}
\]

Here \(t_*>0\) and \(\varepsilon>0\) must be independent of \(R\). This is a sufficient condition at one fixed normalized source, not an extra conclusion of pressure existence.

A convenient stronger hypothesis is: for some \(1\leq p<2\) and \(0<C,C_0<\infty\),

\[
P(h)\leq C|h|^p\quad(0<|h|\leq h_0),\qquad
\sup_R |B_R|\left(\frac{A_R}{\sqrt{V_R}}\right)^p\leq C_0,
\qquad \frac{A_R}{\sqrt{V_R}}\longrightarrow0.
\tag{10}
\]

Then for each fixed \(t\), the normalized log-mgf is eventually at most \(CC_0|t|^p\). Choose

\[
t_*\geq\max\{2,(4CC_0)^{1/(2-p)}\}.
\]

For all sufficiently large \(R\), (9) holds with \(\varepsilon=t_*^2/4\), giving \(g_R\geq6/t_*^2>0\). For a fixed smooth compact source at scale \(R\), a hypothesized variance lower bound \(V_R\geq vR^{2(3-\Delta)}\) matches (10) at \(p=3/(3-\Delta)\). With \(\Delta\in(1/2,1)\), this lies in \((6/5,3/2)\). This algebra identifies the pressure exponent and amplitude that would be needed; it does not establish either.

The following regular-variation extension is an independent derivation in this unit, also reviewed independently by the real-response branch. Put \(a_R=A_R/\sqrt{V_R}>0\), and assume

\[
a_R\longrightarrow0,\qquad
\lim_{a\downarrow0}\frac{P(ta)}{P(a)}=t^p
\quad\text{for every fixed }t>0,\quad p<2,\qquad
\sup_R |B_R|P(a_R)\leq C_0<\infty,
\]

where \(C_0>0\). Choose a fixed \(t_*\geq\max\{2,(8C_0)^{1/(2-p)}\}\). Regular variation at this one fixed value gives \(P(t_*a_R)\leq2t_*^pP(a_R)\) for all sufficiently large \(R\), and hence

\[
|B_R|P(t_*a_R)\leq2C_0t_*^p\leq t_*^2/4.
\]

Equations (2), (8), and (9) then give \(g_R\geq6/t_*^2>0\) eventually. The order of quantifiers is essential: choose \(t_*\) first, then let \(R\) grow. No joint limit in \(t\) and \(R\), uniform regular-variation estimate in \(t\), or Potter bound is used. This deduction is not attributed to the unread Newman original; the regular-variation and scaled-pressure assumptions remain unproved inputs for the target three-dimensional model.

## Boundary input

The adopted primary result is Aizenman–Duminil-Copin–Sidoravicius, *Random currents and continuity of Ising model's spontaneous magnetization*, CMP 334 (2015), 719–742, [DOI](https://doi.org/10.1007/s00220-014-2093-y), [arXiv:1311.1937v2](https://arxiv.org/pdf/1311.1937v2).

Theorem 1.2 and Corollaries 1.4–1.5 were inspected together with their applicability conditions. Conditions C1–C4 are translation invariance, nonnegative couplings, summable couplings, and irreducibility. The nearest-neighbor model on \(\mathbb Z^3\) satisfies these, is reflection positive, and has a transient associated random walk. The conclusion is zero spontaneous magnetization at criticality and uniqueness of the critical Gibbs state. Monotonicity of plus-box states then gives (3), and their limit coincides with the problem's infinite free state. No polynomial or logarithmic decay rate for \(b_\ell\) is imported.

For a recent scope check, van Engelenburg–Garban–Panis–Severo, *One-arm exponents of the high-dimensional Ising model*, [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), dated 16 December 2025, was read at Theorems 1.2, 1.4, 1.12, and 2.21. Their three-dimensional Theorem 1.12 is a conditional **lower** bound assuming existence of \(\eta\). The paragraph after it says that a polynomial upper bound for either infinite-volume or wired-box one-arm remains open in \(d=3\). The homogeneous-field upper estimate of Theorem 2.21 requires \(d\geq4\). No matching three-dimensional \(b_\ell\) or \(m_c(h)\) upper input was obtained from this paper.

## Source trail

The unfinished source checkpoint is [unit 3.3.2's batch 9 note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lee-yang-ghs-literature-checkpoint-batch9.md), read in full at the baseline. Its unverified items remain distinct from adopted inputs.

| Source | What was inspected | Status for this unit |
| --- | --- | --- |
| C. M. Newman, *Critical point inequalities and scaling limits*, CMP 66 (1979), 181–196, [DOI](https://doi.org/10.1007/BF01197334) | Publisher record and abstract. Ordinary public PDF routes did not yield the original full text. | Original theorem/proof audit remains incomplete. Equations (1)–(10) above are an independent special-case derivation, not a claim to have read the original proof. |
| S. B. Shlosman, *Signs of the Ising model Ursell functions*, CMP 102 (1986), 679–686, [DOI](https://doi.org/10.1007/BF01221652), [Euclid locator](https://projecteuclid.org/euclid.cmp/1104114545) | Publisher record; Euclid's PDF endpoint returned a security-check page. | No new theorem adopted. In particular this locator is not a positive scale-amplitude input. |
| S. B. Shlosman, *Relations Between Cumulants of Random Fields with an Attraction*, 1988, [Math-Net](https://www.mathnet.ru/eng/tvp3736), [DOI](https://doi.org/10.1137/1133098) | Official bibliographic record and advertised original Russian PDF endpoint. Download failed. | Original proof remains unread. |
| Ellis–Newman, *Necessary and sufficient conditions for the GHS inequality with applications to analysis and probability*, Trans. AMS 237 (1978), 83–99, [DOI](https://doi.org/10.1090/S0002-9947-1978-0492131-8) | Official AMS PDF endpoint. Both standard public URL shapes returned HTTP 403. | No result imported from a synopsis. |
| Marchetti–Requardt–Wreszinski, *A mathematical theory of the critical point of ferromagnetic Ising systems*, [arXiv:2312.14757v2](https://arxiv.org/html/2312.14757v2) | Appendix B, hypotheses A–I, Theorem B.1, Corollaries B.3–B.5, and their proof references. | Useful dependency locator. B.1(iv) explicitly needs an upper scaled-pressure bound (B.0.4), pressure regularity H, and comparison I; B.4 adds matching pressure/variance powers and logarithmic amplitudes. The appendix points back to Newman for the main proof. Its transcription contains visible inconsistencies, so it is not used as a replacement proof or as an established three-dimensional amplitude theorem. |
| Jiang–Newman, *Thermodynamic limit of the first Lee–Yang zero*, [arXiv:2210.03602v2](https://arxiv.org/pdf/2210.03602v2), [DOI](https://doi.org/10.1002/cpa.22159) | Model definition, Theorem 1, Proposition 1, and the proof of Proposition 2 through equations (25)–(32). | The model has finite free domains and a homogeneous unnormalized magnetic field. Critical pinching from (27)–(32) only uses ordinary Lee–Yang and divergent second susceptibility. Its full monotonicity argument invokes the separately questioned coupling theorem. Neither version gives an \(O(1)\) variance-normalized first-zero distance. This was already distinguished in the baseline Lee–Yang route. |

The retrieval failure is not evidence that these papers contain no useful theorem. Conversely, a title, abstract, or later citation does not validate an unstated scale estimate. The current independently justified branch uses FKG, DLR, ordinary Lee–Yang, and the audited critical-continuity theorem; it leaves the scaled-pressure upper amplitude visible.

## Continuation

The main batch's mesoscopic response argument can use (3) immediately without assuming a decay exponent. A stronger explicit rate for \(b_\ell\), or a directly proved pressure estimate at \(h\asymp V_R^{-1/2}\) strong enough for (9), would be material new input. Repeating the general Lee–Yang sign theorem, mere pinching, or pressure nonanalyticity would not supply that input.
