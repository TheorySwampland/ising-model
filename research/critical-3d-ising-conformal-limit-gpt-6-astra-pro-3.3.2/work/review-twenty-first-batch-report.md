# Independent review of the twenty-first batch report

Unit **Ising 3.3.2**, 2026-10-07 UTC. This review is independent of the root report's author. Its source boundary is the actual frozen main 18cfbfb38e5737cf6ed73278376a59634ab1a7a2. It checks the new report against the proof bodies and their precise current, source and limit conventions. It does not turn an author's reconstruction or an earlier review label into an independent theorem.

**Verdict.** The frozen report and current handoff accurately state the three proved additions and the remaining original-model gaps. The required wording and formula repairs identified below have been applied. There is no unresolved mathematical repair request for the reviewed batch-21 text. This verdict does not certify a solution or negation of the original fixed-power non-Gaussian conformal-limit proposition.

## 1. Exact binding and reading scope

| Artifact | Bytes | SHA256 |
|---|---:|---|
| work/review-twenty-first-batch-root.md | 19859 | b6dc959af57248cf1a5ece042685342c475c8f46e0d9004fb3cb1b5c01505531 |
| README.md | 91000 | c7f21884f3fa4b6c0822a5fa3ab307d1c5b90e4e91c349e11d605d044b2bc8ea |
| ENTRY.md | 8545 | 43211d70d83adbf9f3bab37e91a3af721b864219b44c46b156998d36eff6c542 |
| output/status.md | 180953 | 36c5acb0c5b7e8171973a694c32fcdbb9801a5b9c6df9bc00b0ce3b9bfb10d46 |
| work/schwartz-defect-tangent.md | 20416 | 119352355451b4ae3c70dffff9f93532454b38445d1d94556b9e86f4b8eabf79 |
| work/weighted-clock-source-mass.md | 19452 | 1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0 |
| work/all-scale-linear-observation.md | 23495 | c96716a225b432a6bc9f723eda5935b8eb155468a57f88dbfbe34fc53c170817 |

The root reconstruction was read completely before and after its final repairs. The README's complete new latest-batch section, ENTRY's complete current-continuation section and its adjacent historical boundary, and all five new status subsections including B21.1–B21.11 were read. The original-obligations table was also checked. The whole-file hashes bind the bytes, but do not claim that every retained historical paragraph in the long README or status file was newly reread.

All three main manuscripts were read completely. The reviewer separately reconstructed all SD1–SD23 and WC1–WC21 in the two detailed reviews linked by the report. Those reviews record the exact upstream proofs and additional bounded priority checks actually read. For the current report, AL1–AL32 were also read completely and its strength accounting, conditional cumulants and final defect coefficient were recalculated. The peer's two-sided heat and smaller-bracket passages GHSC21–GHSC23 and its final equivalence were reopened directly from the frozen source copy, rather than accepted from a report label.

The defect/contact/forum intake was authored in this reviewer branch after the stated peer main proofs and source records were read. The deletion and heat investigators' wider upstream audit scopes remain their own stated scopes; this report review does not silently claim a fresh complete rereading of every upstream manuscript. In particular, the peer random-inverse comparison and nonlinear plane theorem retain their original proof provenance.

## 2. Schwartz scope and the first correction

The report consistently uses the original Gaussian variance \(V_N\). Its field \(\Psi_N\) is variance normalized and is not substituted for the original problem's required fixed pure-power normalization.

The comparison of separately standardized fourth defects is for every **fixed**, nonzero, nonnegative Schwartz probe. Its two directions use both raw fourth-defect and variance comparisons. The report correctly retains probe-dependent constants and excludes a uniform reverse constant for shrinking positive bumps. The single-seminorm upper bound does apply to arbitrary signed lists after positive-envelope control and polarization.

The displayed mixed bound has the correct factorial and defect powers:
\[
|\kappa_{2m}(\Psi_N(f_1),\ldots,\Psi_N(f_{2m}))|
\le \frac{(2m)!}{m}K_s^{2m}B_N^{m/2}\prod_i p_s(f_i).
\]
The factor \(1/n!\) in polarization and both powers of two from subset enumeration and sign decomposition have not been omitted. The convergence radius of the joint logarithmic series is proportional to \(B_N^{-1/4}\). Agreement with the entire MGF near zero and analytic continuation on the connected series domain prove its zero-free property without assuming signed-source Lee–Yang.

The report distinguishes that growing zero-free domain from a bounded source set on which the remainder is \(O(B_N^{3/2})\). It retains \(C_N\), the **prelimit** covariance, in the logarithm and Wick correction. No unproved covariance error \(o(B_N)\) is inserted. The single-four-block moment term has coefficient one in the partition sum; its cumulant already contains the required combinatorial normalization.

The normalized kernels are nonnegative measures including every diagonal lattice tuple, not measures proved to have positive limiting mass on every partial diagonal. Their Schwartz weighted bound gives a nonzero positive tempered limit because \(T_N(g^{\otimes4})=1\) and the same bound controls tails. Simultaneous continuum translations follow using nearest integer translations and the already normalized seminorm estimate, with an \(O(N^{-1})\) error. The report claims only cubic rotations, not all Euclidean rotations or conformal covariance.

The positive limiting correction along a Gaussianizing sequence is not a nonzero fourth cumulant of its Gaussian field limit. Its amplitude was divided by the vanishing \(B_N\). B21.1–B21.3 and the README preserve this distinction, as well as the unknown ratios \(V_{\lambda N}/V_N\) and \(B_{\lambda N}/B_N\).

The positive-cone triangle inequality, Lee–Yang power sums, polarization mechanism and classical fourth-cumulant Gaussianity principle keep their existing attribution. The report does not recast them as new theorems.

## 3. Actual observation classes, strength powers and the integrable error

The all-scale step uses the same infinite-state cube susceptibility on both sides of
\[
c_\rho\chi_{\lfloor N\rfloor}/N\le\lambda_N\le C_\rho N.
\]
Combining it with \(\chi_R/R^{4/3}\to\infty\) gives \(\lambda_N/N^{1/3}\to\infty\), and hence the needed \(\lambda_N/\log N\to\infty\) on the complete real-scale tail. This removes the selected-scale restriction from the indicated linear comparison. It does not remove the separate covariance row hypotheses of a nonlinear clearing theorem.

Every finite outer box keeps the infinite-state \(V_N\) and \(\lambda_N\). For signed quadratic forms the finite covariance is bounded through its positive coefficient envelope, rather than through a falsely asserted entrywise-to-Loewner implication. Thus the contraction and uniform profile bounds in AL6–AL7 have the stated finite-box meaning.

For \(t_i=\alpha\rho_i/\lambda_N\) and \(\pi_i=t_i/(1+t_i)\), the conditional means and covariances match exactly. The random-mask inverse remains inside the average. The old residual estimate contains \(q^G\le\alpha\), and therefore gives \(C\alpha^2\varepsilon_N\), not merely \(C\alpha\varepsilon_N\).

The reviewer recalculated the conditional odd cumulants. At order \(2\ell+1\), a single spin remains after taking the sitewise cumulant:
\[
\kappa_{2\ell+1}
=d_N^\ell\alpha^{-2\ell}
T\!\left(\prod_jg_j\,P_{2\ell-1}(t)\right).
\]
At orders three and five this gives \(d_N\alpha^{-2}\) and \(d_N^2\alpha^{-4}\) times bounded-moment spin statistics. The even fourth and sixth cumulants have sizes \(d_N\alpha^{-3}\) and \(d_N^2\alpha^{-5}\). The report does not replace the odd statistics by an unnormalized site count or assume their independence from the signal.

The sixth conditional-moment difference includes all seven terms in AL20, including \(10\kappa_3^2\). The mixed fourth difference includes the coefficient \(3T(h)\kappa_3(g,h,h)\). The linear terms and linear square agree because the first two conditional moments agree. Multiplying the remaining differences by the cubic coefficient \(O(\alpha^3)\), linear coefficients \(\alpha,-\alpha^2\), and normal-ordering coefficient \(O(\alpha^{-1})\) gives \(C\alpha d_N\). Adding the complete linear-baseline error and dividing by \(\alpha^3\) yields precisely
\[
C\left(\alpha+\frac{\varepsilon_N}{\alpha}
              +\frac{d_N}{\alpha^2}\right).
\]

The schedule \(\alpha_N=N^{-1/6}\sqrt{\log(2+N)}\) makes this \(O(N^{-1/6}\sqrt{\log N})\), uniformly in every sufficiently large real \(N\) and admissible finite free box. The fixed-\(N\) outer limit is justified by the finite observed set, summable magnetic source and finite-energy inverse bound. Its logarithmic-scale integral is finite.

The report correctly calls this an **observation calibration error**. It is not the signed GS12 forcing, does not prove an integrable physical scale drift, and does not identify a complete nonlinear posterior. The same covariance-generated arrays and finite normal-ordering constants are retained; a missing approximation rate to some separately postulated fixed continuum profiles is not assumed.

Finally,
\[
A^4\le D(X)D(Y)^3\le8D(X)n_N^6
\]
gives
\[
\frac{D(X)}2\ge\frac94
\left(\frac{A^2}{6n_N^3}\right)^2.
\]
Thus B21.7 and the root report's \(9/4\) coefficient are correct. The finite \(D(X)\) is normalized by the original \(V_N\), with finite variance at most one; it becomes the actual variance-one defect only after the outer limit. A positive lower bound for \(A_N\) or the calibrated score remains absent in every current statement.

## 4. Weighted mass, true stopping and the law distinction

The report retains the ordered source mixture of one sourced and one independent vacuum current. It does not discard repeated endpoint marks or vacuum paths in the marked full union component.

In the auxiliary one-record double-vacuum experiment, complete component factorization has the squared exterior partition factor. Multiplying the surviving covariance replaces one exterior factor and gives the exact Laplace identity, including the equal-mark case. The clock filtration leaves future clocks and remaining current records unrevealed. The rank-one rooted loss and weighted Cauchy–Schwarz then imply
\[
y'(t)\le-\frac{V}{A_\rho}y(t)^2,\qquad
Ee^{-tR_\rho}\le(1+tV/A_\rho)^{-1}.
\]
The report retains the requirement that rates are positive on the observing source support.

For \(\rho=w\), the scale is \(V/W\). Optimizing the exponential Markov bound at \(tV/W=\varepsilon^{-1}-1\) yields the stated \(\varepsilon e^{1-\varepsilon}\) bound for \(0<\varepsilon\le1\). Tonelli's gamma integral gives exactly \(\Gamma(1-r)\), only for \(0<r<1\). The constant-rate version and its negative moments already appeared in the read peer source; they are not newly attributed.

For successive fresh source-component deletions, the stopped product uses the sum of source mass removed **before** the stopped state. Its conditional scale before \(\tau_a\) is at least \((1-a)V_0/W_0\). Total removed source mass is at most \(W_0\), so the positive exponential bound has \(r_a=W_0^2/((1-a)V_0)\). The Chernoff event and integer convention are correct. A Poisson-form exponential-moment bound is not a Poisson law or a variance comparison.

The one-step Gaussian law is canonical by fixed finite-pair component screens, endpoint-mixture total variation and the deterministic omitted-source bound. Histories retain the conservative ordered finite-experiment limsup: first free-volume exhaustion at fixed source cutoff and \(N\), then source exhaustion. No unique infinite adaptive history or convergence of its stopping indicators is asserted.

At Gaussian scale, \(s_w(K)\) is tight away from zero and infinity after division by \(\chi_N\). Its fraction of total source mass is still of order \(\gamma_N\asymp\chi_N/N^3\). The old \(\delta_N\ge\gamma_N\) prevents an overlap between a vanishing-loss condition \(m_N\delta_N\to0\) and an order-one stopping condition \(m_N\gamma_N\gtrsim1\). The report does not use augmented mass as native odd-component capacity or as a positive surviving-pair covariance jump.

## 5. Heat equivalence, contact inputs and the original target

The current heat frontier is stronger than the old sufficient criterion. The reopened peer proof gives
\[
c_*\delta_N-C_\chi t\le g_N(t)\le h_N(t)
\le C_\chi t^{-3/2}\delta_N.
\]
If \(\delta_N\ge d>0\) on a tail, choose **once**
\(t_0=\min(1,c_*d/(2C_\chi))\). Then \(g_N(t_0)\ge c_*d/2\). Conversely a positive lower bound for \(g_N(t_0)\) at one fixed positive time gives a positive lower bound for \(\delta_N\).

The final report, README, ENTRY and B21.11 therefore correctly use **existence of one fixed heat time**, not positivity of the smaller bracket at every preassigned time and not a defect-dependent sequence of times. They do not claim that either equivalent positive estimate has been established.

The source/radial primitive comparisons retain their bounded endpoint terms and integrable remainder. Boundedness of an endpoint term is not its convergence or a sign for its primitive. A normalized spatial spectral measure is not declared a probability measure when its normalizing fourth defect vanishes.

The nonlinear plane theorem keeps its own selected-scale conditions. A plane-only clock has infinite \(A_\rho\) for a bulk observing source supported off that plane. Augmented-IIC overlap keeps its fixed-root, then increasing-radius order and its four-current law. No physical original-source joining conclusion is imported through that change of experiment.

The contact claims match the detailed intake: the symmetric descendant hypothesis is now discharged by a real covariance proof, while the outgoing-source error remains. The white-noise factor is independent of a spin tangent and survives bounded real magnetization tilts. Only one contact insertion is passed using contact \(L^2\) and spin moment bounds. Unproved higher-contact uniform integrability or a nonzero separated stress norm is not inserted.

All five original obligations remain open. The target is the prescribed critical lattice state, fixed pure-power normalization, all-real-mesh full field law, non-Gaussianity, the final OS conjunction and the complete allowed Möbius hierarchy. The report does not replace that conjunction by an auxiliary observation or deletion criterion.

## 6. Repairs, finite checks and publication boundary

The first report read exposed literal carriage-return/tab bytes replacing several rho/tau commands, and a form-feed byte replacing one README fraction command. The final frozen files have no control bytes other than newline. Inline mathematics was repaired. The README now explicitly states \(0<r<1\), and ENTRY explicitly says existence of one fixed heat time. The report's ambiguous diagonal wording was replaced by the exact nonnegative-measure statement discussed in §2.

The saved polynomial report was inspected. It records five Bernoulli cumulant polynomials at orders two through six and four additional moment/cubic identities, for nine checks. Their coefficients match AL16–AL20. This reviewer did not rerun the script merely to repeat the author's completed exact finite checks. These checks do not certify source normalizations, uniformity, infinite-volume passage or the critical scaling limit.

Whole-file hashes and the current-path byte scan identify the reviewed text; they do not replace its mathematical reconstruction. Final remote readback and concurrent-path preservation remain the publishing agent's responsibility. No remote mutation, forum post, peer-file change or repository-guide change was performed in this review.
