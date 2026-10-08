# Review of the charge-stopping core

Review date: 2026-10-08. Complete actual-file audit of [the source proof](charge-stopping-core.md), equations (CS1)–(CS25), including (CS9a)–(CS9b), and [the canonical manuscript](../work/charge-stopping-core.md), equations (1)–(15). The audit covers the deterministic exploration, exact conditional law, full-current seed kernel, localized restoration, critical conditional estimates, cooling, contact, entropy, and source-scale reduction.

**Verdict: passed.** The mathematical statements and constants are correct. The exact vacuum sampling kernel is a finite-volume statement; the critical conclusions are conditional point and radius bounds obtained from internal-record convergence. The requested scope clarification was saved and reread: the source's critical-passage paragraph now lists only (CS8), (CS9), (CS9b), and (CS10), and explicitly retains (CS9a) as a finite-volume kernel. The canonical manuscript makes the same distinction. No correction remains outstanding.

The exploration and vacuum fiber were independently reconstructed before the saved source proof was read. The reviewer also contributed the localized restoration argument and exact seed kernel during development. This actual-file audit checks those saved formulations as well as the subsequently added cooling, entropy, and reduction arguments; it does not represent an independent authorship claim for the contributed lemmas.

## Exploration and geometric localization

With the manuscript's convention \(q=p+\operatorname{div}\eta\), the invariant is

\[
q=-\operatorname{div}(r|_{E\setminus F})\pmod4.
\]

An active vertex must therefore have an unqueried incident edge. Each step queries a new edge, so a finite graph terminates after at most \(|E|\) queries; once all edges have been read, the original charge constraint forces \(q=0\).

A queried vertex which is not an original mark and has no previously exposed nonzero incident residue has \(q=0\), so it cannot be chosen. Hence a newly exposed nonzero edge always attaches to a revealed component containing a physical mark, or starts one at a mark. Revealed zero residues change neither this invariant nor the active graph. At termination, \(\operatorname{div}\eta=-p\). Summing divergence over any exposed nonzero component shows that its number of physical marks is divisible by four. Every such component contains a mark, and exactly four distinct marks occur, so there is one component containing all four.

This proves both connectedness and \(A\subseteq K_{\rm sk}\subseteq K\). It also shows that every vertex from which an edge was queried belongs to final \(A\). Thus every queried edge meets \(A\), including a queried zero edge. In the cubic lattice, its other endpoint is within one lattice step, yielding

\[
F\subseteq E(U),\qquad U=V(F)\subseteq\mathcal N_1(A),
\qquad |F|\le6|A|,\quad |U|\le7|A|.
\]

The bounds require no minimality or acyclicity. These checks establish (CS2)–(CS5) and canonical (1)–(2).

## Cylinder law and original normalization

At a fixed admissible stopping record, every decision is determined by the original tuple and previously queried residues. Induction over the recorded sequence shows that any completion agreeing on \(F\) makes the same queries; terminal \(q=0\) is already determined by those values. There is no additional condition on an unqueried edge and no hidden selection probability.

The exposed flow carries all four original charges, so the remaining divergence is zero on \(H=G\setminus F\), with every vertex retained. Conversely every zero-divergence residue flow on \(H\) completes the record. Summing its weights gives exactly \(\Psi_0(H)\), proving (CS6)–(CS7) and canonical (3).

The source tuple contributes its original product \(\prod_iw_i(x_i)\). The denominator is the original charged source sum \(\mathcal A_G=D_G\Psi_0(G)/2\); neither the tuple law nor this normalization has been replaced. Conditional division cancels the charged denominator, leaving the unrestricted vacuum law on the fixed edge-deleted graph. Conditioning only on \(A\) would mix records with potentially different graphs and does not give this fixed-domain assertion.

## Exact full-current kernel

The exposed nonzero edges connect all of \(A\). The remaining residue support is free vacuum on \(H\), so its components meeting \(A\), together with those connecting exposed edges, give exactly the source skeleton's vertex set. Vacuum residue support is contained in a double-vacuum-current support. Switching gives the latter's point connection probability \(G_H(a,z)^2\), establishing (CS8).

The stopping rule reads only residues. Consequently the independent \(t_e^2\) decorations on zero-residue edges remain independent after the record is fixed. On \(H\), the full vacuum residue law and its decorations have exactly the support law of two independent sourceless currents, by the established fixed-total-multiplicity orientation/color identity. This is a statement about the remaining uncolored support, not an assertion that the original two sourced current colors become independent after conditioning on the auxiliary flow record.

If \(u\in U\setminus A\), every queried edge incident to \(u\) has residue zero and its other endpoint in \(A\). The probability that at least one such edge decorates open is

\[
\pi_u=1-\prod_{e=\{a,u\}\in F,\ a\in A}(1-t_e^2).
\]

Different outside vertices use disjoint queried edge sets; their seed indicators are therefore independent of one another and of the vacuum support on \(H\). Every seeded vacuum component joins the exposed graph, and any full-support path leaving that graph enters such a component. This proves both inclusions in the exact finite kernel (CS9a), hence canonical (4).

The union bound and switching give (CS9b), with the unweighted \(U\)-bound as a consequence. These inequalities also cover a point in a seed set through \(G_H(z,z)=1\). GKS gives \(G_H\le G_G\le G_c\), and the enlarged infrared constant includes the diagonal. Thus (CS9)–(CS10) and canonical (5) have the claimed inverse-square envelope, without any inverse joining probability.

## Localized restoration and radius

For disjoint \(U,T\), reveal the entire union \(C\) of double-vacuum-current components meeting \(T\), including their internal records and zero crossing currents. On avoidance of \(U\), every edge of \(F\subseteq E(U)\) lies wholly outside \(C\). Each complete record has probability equal to its intrinsic activity times \((Z_{G\setminus C}/Z_G)^2\). Its intrinsic activity is independent of the restored couplings, and

\[
\partial_{J_e}\log(Z_{G\setminus C}/Z_G)
=G_{G\setminus C}(e)-G_G(e)\le0.
\]

The same avoidance records are available before and after restoration. Their probabilities decrease termwise, proving (CS11) and canonical (6), including restoration from zero coupling by continuity. This uses only restoration inside the specified root set, not unrestricted monotonicity of double-current events.

The primary attribution was checked against [Duminil-Copin–Lis–Qian, §3.2, Lemma 3.2](https://www.ihes.fr/~duminil/publi/2021XORII.pdf#page=15), with statement on printed page 15 and proof on pages 16–17. The lemma permits arbitrary ferromagnetic graphs. The thermodynamic-limit author separately reported opening the IHES primary source, and the reviewer read the matching primary statement and proof. The manuscript supplies its own specialized proof, so no planar crossing or conformal-invariance result enters this step.

For \(L\ge2\), the target set at distance at least \(L\) from \(A\) is disjoint from \(U\subseteq\mathcal N_1(A)\). Reaching it from the full component requires a vacuum connection from \(U\) in \(H\). After restoring \(F\), every such connection from \(a\in U\) reaches the external boundary of the open cube of radius \(L-1\) about \(a\). The credited diagonal screen applies when the outer box contains that full cube and its boundary. Its six reflected distances are \(2(L-1)\), so the root probability is at most \(12K_* /(2L-1)\).

A union over \(U\), followed by \(|U|\le7|A|\), gives the manuscript's weaker convenient bound \(84K_*|A|/L\). The restoration first returns to the complete free box; the reflected screen is never applied directly to an arbitrary graph with deleted interior edges. The finite-box containment condition is stated and is sufficient for the later fixed-record limiting argument.

## Critical passage and moment

All active queried vertices lie in \(K\). Every queried edge leaving \(K\) has total current zero, so its residue is known to be zero from the component record. Therefore the actual finite critical component and its internal flow determine the exploration, including queried crossing zeros. Since all queries lie within its one-step neighborhood, finite-box and ambient query procedures agree once that neighborhood is contained in the box. Finite component tightness and the established internal-record total-variation convergence give convergence of the stopping record jointly with \(K\).

The record space is countable. At a fixed positive-probability record atom, joint-event convergence and convergence of its positive probability give convergence of bounded conditional probabilities. Fixed-edge-deleted spin correlations converge by the bounded local coupling tilt. For fixed record and fixed \(L\), the required screening cubes are eventually present. These facts pass the point bounds and radius bound to the actual critical law without constructing a global infinite vacuum remainder.

Since \(A\subseteq K\), the Hausdorff distance is the maximum distance from a filled vertex to \(A\). With \(M=84K_*|A|\ge1\), its integer tail implies

\[
\mathbb P(\mathcal D>s\mid\alpha)\le\min\{1,M/s\},\qquad s>0.
\]

The cases below one are trivial; above one use the integer threshold \(\lfloor s\rfloor+1\). Integration gives

\[
\mathbb E[\mathcal D^p\mid\alpha]
\le M^p+\frac{p}{1-p}M^p
=\frac{M^p}{1-p},\qquad0<p<1.
\]

Thus (CS12)–(CS14) and canonical (7)–(8), including constants and limiting scope, pass.

## Cooling and core contact

Along tangent cooling, the record query map is fixed. Its exposed weight changes by \(e^{-\tau T_{F,W}}\), while its entire vacuum fiber changes by \(\Phi_{G\setminus F}(\tau)\). Reweighting the exact record masses and using \(\mathcal A_u=D_u\Psi_{0,u}(G)/2\) proves (CS15), or canonical (10), with its full vacuum denominator present.

Differentiating the vacuum Ising-parity partition identity gives

\[
\mathbb E h(r_e)
=\frac{2t_e}{1-t_e^2}(G_H(e)-t_e)
\]

on retained edges. GKS bounds this mean by its full-graph counterpart; missing edges contribute zero and have nonnegative full-graph means. Hence \(M_G-M_{G\setminus F}\ge0\), and the derivative of the logarithmic vacuum quotient is exactly this difference. The quotient starts at one and increases during cooling. This verifies (CS16)–(CS17) and canonical (11).

The counting constant in (CS18) is six. A nonzero queried window edge has both endpoints in \(A\cap V(W)\). There are at most \(3|A\cap V(W)|\) such edges in the cubic lattice, and each contributes at most two. Zero residues contribute nothing. Therefore

\[
e^{-6\tau|A\cap V(W)|}\le e^{-\tau T_{F,W}},
\]

and the increasing vacuum quotient in the exact transform gives the upper bound by \(D_\tau/D_0\).

The softening parameter is correctly converted to

\[
\tau(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)}.
\]

It is the tangent parameter, not the distinct current-magnitude logarithm. At fixed \(R,s\), the core-window observable is bounded by the finite size of \(V_R\), and the normalized deficits pass by finite spin moments. The unchanged thermal-shell estimate therefore gives (CS19). At the established staircase, the ratio is at most \(CR^{-4}\). On \(|A\cap V_R|\le\log R/(3\tau_R)\), the exponential observable is at least \(R^{-2}\), giving failure probability \(CR^{-2}\). Jensen gives the mean lower bound \((4\log R-\log C)/(6\tau_R)\). Equations (CS18)–(CS20) and canonical (12)–(13) are correct, with no change of shell, source profile, or thermal staircase.

## Entropy and deletion cost

For the full charged endpoint-and-residue law, finite tangent cooling is an exponential-family tilt by the total window degree. The charged and vacuum reverse relative entropies satisfy

\[
L(\tau)=\tau\delta_0+B_0^G(\tau)-B_p(\tau).
\]

The same deterministic record map is used at both parameters. Its exact conditional vacuum fiber gives the entropy chain rule

\[
B_p(\tau)=\mathcal K(\tau)
+\mathbb E_{\zeta_0}B_0^{G\setminus F}(\tau).
\]

For a fixed record, subtracting the two vacuum exponential-family formulas gives

\[
B_0^G-B_0^{G\setminus F}
=\tau\mathcal M_W(0,F)-\int_0^\tau\mathcal M_W(u,F)\,du
\le\tau\mathcal M_W(0,F).
\]

Combining these identities yields (CS22) and canonical (14), with the displayed positive part justified by the independently established \(\delta_0\ge0\). The entropy difference itself need not be nonnegative, and neither manuscript asserts otherwise.

Because every queried edge meets \(A\), the remaining graph \(G\setminus F\) contains the induced complement \(G\setminus A\). Since \(A\subseteq K_{\rm sk}\), the latter contains \(G\setminus K_{\rm sk}\). GKS comparison of retained-edge means, with zero extension on removed edges, gives precisely (CS23) and canonical (15). The sets are fixed at the original sampled record while their comparison means are evaluated at the stated cooling parameter. All entropy conclusions are correctly restricted to finite volume.

## Source-scale reduction and scope

Connectedness and one original mark within radius \(C_0R\) give \(\operatorname{rad}A\le C_0R+|A|\). On \(|A|\le uR\), exceeding the radius threshold in (CS24) requires \(\mathcal D>vuR\). The conditional tail bounds this by \(C/v\); the complementary core-size event supplies the other term. This proves (CS24) and canonical (9). Concavity of the power \(p<1\), followed by the conditional moment bound, gives (CS25), including its extended-valued interpretation.

Tightness of \(|A|/R\) is a sufficient hypothesis for source-scale tightness of \(K\), not a conclusion of the present work. The exploration can absorb essential odd cycles and neutral cycles encountered before cancellation. No upper core-size estimate, improved unconditional escape exponent, or positive continuum fourth amplitude is established.

The source proof and canonical manuscript were both read in full. Only this review file was edited; no canonical, source, navigation, or peer file was changed, and no numerical experiment or commit was made.
