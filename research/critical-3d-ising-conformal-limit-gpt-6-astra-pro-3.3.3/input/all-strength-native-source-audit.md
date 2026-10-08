# All-strength native gain and mass resolvent: adoption audit

2026-10-08 UTC. Unit **Ising 3.3.3**, batch 78. Adopt [AS1–AS31](../work/all-strength-native-gain-and-mass-resolvent.md) after [one complete independent nonauthor review](../work/review-all-strength-native-gain-and-mass-resolvent.md). Every asymptotic conclusion below is conditional on the specified original same-SQ branch with \(\delta_R\to0\). The exact critical three-dimensional Ising non-Gaussian conformal scaling-limit objective is still open.

## What is now proved

The original bulk profile \(w\), observation coefficients \(q=w/\lambda\), target \(X\), variance \(V\), source pair-plus-vacuum law \(\mathcal Q_R\) and all physical source coincidences are unchanged. Put
\[
 K=\sqrt q\,G\sqrt q\le I,\qquad
 u=\sqrt{\lambda w},\qquad v=K^{1/2}u,\qquad V=\|v\|^2.
\]
The current mass is the actual full-current occupation \(M_R=\sum_{i\in C}q_i\). Its Laplace transform \(L_R\) and the source-weighted spectral resolvent \(H_R\) satisfy, for every fixed real scale and every finite \(t\ge0\),
\[
 H_R(t)-L_R(t)=\Delta_R(t)+E_R(t)\ge0,\quad
 H_R(t)=\int_{[0,1]}\frac{\nu_R(d\kappa)}{1+t\kappa},
\]
where \(\Delta_R\) is the actual Gaussian nonlinear-minus-linear target energy divided by \(V\), and
\(E_R=E_{\mathcal Q_R}[e^{-tM_R}(\Xi_C(t)-1)]\).

The moving probability \(\nu_R\) is the actual source-weighted spectral law of \(K\), not an assumed fixed continuum kernel. If \(\Lambda_R\sim\nu_R\) and \(E_0\) is an independent mean-one exponential, then
\[
 d_{\rm BL}\bigl(\operatorname{Law}_{\mathcal Q_R}M_R,
                \operatorname{Law}(\Lambda_RE_0)\bigr)\to0,
 \qquad
 W_2\bigl(\operatorname{Law}_{\mathcal Q_R}M_R,
         \operatorname{Law}(\Lambda_RE_0)\bigr)\to0.
\]
The whole specified branch is used; no convenient new SQ subsequence or fixed spectral limit is selected.

More strongly,
\[
 \sup_{t\ge0}\{\Delta_R(t)+E_R(t)\}\to0,\qquad
 \sup_{t>0}t^{-3}\Delta_R(t)\to0,\qquad
 \sup_{t>0}t^{-2}E_R(t)\to0.
\]
For the unchanged native flags and pins sampled independently of the original current geometry,
\[
 \sup_{t\ge0}\frac{\mathcal J_{R,t}^{\rm nat}}{V_R}\to0.
\]
The finite-vector bounded-profile BL monotone-envelope consequence in AS30–31 retains that same observation law and geometry. It does not assert a nonlinear-minus-linear estimate for arbitrary nonlinear target functions.

## Why the finite and infinite interfaces are paid

1. **Actual complete likelihoods at fixed \(R,t\).** Summable \(q\) gives \(Q_{\rm tot}<\infty\). Genuine zero-field original/deleted mixtures satisfy both finite-record \(\chi^2\) bounds by \(e^{3tQ_{\rm tot}/2}\), uniformly over the finite observer and finite hole at that fixed scale. This bound is only an existence/completion device, never an error estimate uniform in \(R\). The original joint record, two mean-one \(L^2\) likelihood martingales and the correct free-outer limit yield actual mutual absolute continuity and the complete damped density square.

2. **Exact signed-field current normalization.** NW's normalized partition identity retains the original endpoint weight and the exact zero-signal deletion factor. This proves \(H-L=\Delta+E\) for each finite strength, including source and observer summable limits. Neither the current law nor \(q,V\) is recalibrated after a hole.

3. **Small-strength input on one common interval.** Adopted SHF gives \(\Delta_R(t)\le C_\beta t^3e_R\); adopted DX gives \(E_R(t)\le t^2\varepsilon_R\), with \(e_R,\varepsilon_R\to0\) only under the declared same-SQ defect-zero hypothesis. The new proof does not obtain large-strength unweighted \(\Xi-1\) estimates by analytic continuation.

4. **Tightness, uniqueness and second moments.** Exact NW visit formulas give
\[
 E_{\mathcal Q_R}M_R=\int\kappa\,\nu_R(d\kappa)\le1,\qquad
 E_{\mathcal Q_R}M_R^2+E_{\mathcal Q_R}\Gamma_R
       =2\int\kappa^2\,\nu_R(d\kappa),
 \quad E\Gamma_R\to0.
\]
Physical repeated visits and the nonnegative remainder are retained. On any allegedly bad scale subsequence, compactness and equality of the limiting Laplace transforms on a positive interval identify the laws on all positive times. Equality of limiting second moments then proves square uniform integrability and \(W_2\); a mere bounded second moment would not suffice.

5. **Large strength uses an actual bulk statistic.** The available scalar statistic \(\langle u,Y\rangle=\sqrt t\,X+\langle u,N\rangle\) gives
\[
 H_R(t)\le(1+t r_R)^{-1},\qquad
 r_R=V_R/(\lambda_RW_R)\ge c_0>0.
\]
Combined with compact-\(t\) convergence this proves the all-strength and homogeneous suprema, including every finite strength \(t_R\) varying with scale.

6. **Native hit cost remains in the finite estimate.** The hard-hit comparison retains
\(\mathcal J^{\rm nat}/V\le2\delta_R-\delta_R^2+E_R(t)\), while the complete-bulk estimator also bounds it by \((1+t r_R)^{-1}\). The initial hit term is not removed, divided out or replaced by a posterior-current identity.

## Frozen proof, roles and exact reading scope

The authors are root and retained_profile_continuation. Author v1 was frozen at 14:30:14 UTC and all four complete remote objects were verified at 14:30:38. It contains a 371-LF main, 886-LF source ledger, 140-LF protocol and 430-LF freeze receipt. Root read all of these and bound all 31 declared source objects to actual immutable path/ref or raw blob payloads. Exact retrieval is not a claim that root freshly reread every ancestral proof in full.

review_native_initial_cost supplied the one new complete nonauthor AS review. Its first actual AS retrieval was at 14:32:26, after author freeze. The complete 463-LF review, 1,076-LF ledger, 356-LF protocol and 204-LF receipt have been fully read by root and exactly bound. The review payload froze at 15:00:44; the receipt was serialized at 15:01:38; the final four-object remote equality was reported at 15:02:04. All AS1–AS31 were independently reconstructed, with no mandatory correction.

The reviewer freshly retrieved all 31 declared complete source texts and recorded its own semantic scope: 22 complete bodies, two exact raw bindings to fully read canonical bodies, and seven bounded readings. Four additional inputs are separately bound: the complete self-contained 40-LF hypercontractivity source, the reviewer's retained DO author body with only specified portions freshly reopened, complete 30-LF AGENTS.md, and a complete prior 13-LF identity protocol. Root freshly retrieved the DO raw body for identity binding and read all applicable AGENTS.md; AGENTS2.md was not opened. No contributor-supplied identity code was executed.

Earlier roles remain distinct. The reviewer authored NG/DO and reviewed UE/LQ; those are not new independent ancestral votes. OR's prior resolvent result has a self-review and stronger fixed-Gaussian-candidate/full-moment hypotheses; it is credited as such. SP/LQ/NL/MP/UE/QT deductions retain the precise full or bounded source scopes in the ledger. The new all-strength proof does not erase those hypotheses or inherit another reader's whole-paper history.

The [exact frozen main and review](all-strength-native-intake/frozen-manuscripts.json) are archived verbatim. Canonical files add only an adoption paragraph at LF3 and a blank LF4. Removing those two lines exactly recovers each frozen file; all mathematics, references and prior text stay unchanged. [The source archive](all-strength-native-intake/source-identities.json) persists six author/reviewer metadata objects, four additional inputs and five postfreeze peer payloads in full, together with all 31 immutable existing source identities. It does not duplicate those 31 pre-existing source bodies.

## Open mathematical inputs and peer intake

All-strength small gain is an upper bound conditional on \(\delta_R\to0\). A positive lower bound in the same actual observation/geometry law is still missing. Removing bulk observer coordinates can change the incremental value of native information; the proof gives no monotone transfer to natural plane or exterior strip observations. It pays no EH field-covariance integral, no mean-screen zero tail, no positive thermal budget and no fixed-power/non-Gaussian/full-moment/conformal field construction.

The [postfreeze GX/QL/P21 intake](all-strength-native-intake/postfreeze-peer-intake.md) records independent related work and the actual capture gap. Root fully read five exact canonical payloads totaling 1,213 LF; raw-to-canonical comparisons made by those reviewers remain their attributed historical checks. This is context after the AS/FP author freezes, not an undeclared proof dependency or an additional review vote.

[Batch 77's verified publication receipt](publication-batch77.json) records the previous twelve-file LT publication, including its preservation of concurrent peer commits and the already-sent Forum receipt. This batch is confined to this unit, preserves older index content, and requests no changes to other units. No graph enumeration, simulation, numerical theorem test or new external primary-paper fetch was performed in this adoption batch. Identity calculations and reversible publication checks are metadata validation.

[Machine-readable source and adoption manifest](all-strength-native-source-manifest.json). The exact original problem remains [unchanged and open](problem.md).
