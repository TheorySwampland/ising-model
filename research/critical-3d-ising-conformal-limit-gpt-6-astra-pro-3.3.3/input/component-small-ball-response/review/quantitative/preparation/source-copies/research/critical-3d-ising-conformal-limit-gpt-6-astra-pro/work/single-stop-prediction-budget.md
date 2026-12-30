# P21: an exact one-stop prediction budget in the original source law

2026-10-08 UTC. Ising 3.3.1. Author: p21_retention. This draft was written in scratch only. The original O1–O5 remain open.

The complete marked-component deletion identity, stopped-current conditioning and the HP vacuum-clearing identity give an exact decomposition of the original fourth deficit into the first query loss and a residual hitting form. The same residual hitting form dominates prediction of the original source. Independent queried padding then leaves at least a fixed fraction of every positive-cone active-port prediction. As a result, any positive mean capture in one actual stopped graph is a sufficient non-Gaussianity certificate; a half-variance threshold and two-core joint-good event are not needed for this sufficient route.

The new identity does not prove that the mean capture is positive. Nor is it an equivalence between capture and the fourth deficit: query loss and explicit HP slack may carry the deficit.

## 1. One sourced pair, two synchronously queried colors, and physical labels

Fix a finite loopless free zero-field Ising graph $G=(\mathcal V,E)$ with the same finite positive coupling $J$ on each present edge. Put

\[
 t=\tanh J,\qquad p=t^2,\qquad
 V=V_G(w)=\langle M_w^2\rangle_G,\qquad
 \delta=\frac{-\kappa_{4,G}(M_w)}{2V^2},
 \qquad 0\ne w\ge0.
 \tag{SP1}
\]

All deletions retain surviving original couplings and source coefficients. Edge deletion retains all vertices. When vertices are deleted, covariance is extended by zero at missing coordinates.

Choose an ordered pair $(a,b)$ with probability $w_aw_bG_G(a,b)/V$. Sample one current with sources $\{a\}\triangle\{b\}$ and one independent vacuum current. Let $K$ be the complete positive-union component containing the labelled vertex $a$; the source constraint also places $b$ in it. The case $a=b$ still marks $a$.

On these same two currents run NS4's common query rule with initial residual charges $(\{a\}\triangle\{b\},\varnothing)$: at the first charged vertex, query both color parities on its first unread incident edge; stop when both charge vectors vanish. The fixed vertex and edge orders are chosen before the currents. Denote the record by $\beta=(a,b,F_\beta,\eta_1,\eta_2)$, its exposed physical core by $A_\beta$, and $H_\beta=G\setminus F_\beta$. Its original law is

\[
 \mu_{G,w}(\beta)
 =\frac{w_aw_b}{V}\,
 t^{N(\beta)}
 \left[\frac{\mathcal Z_0(H_\beta)}{\mathcal Z_0(G)}\right]^2,
 \qquad
 N(\beta)=\sum_{e\in F_\beta}(\eta_1(e)+\eta_2(e)).
 \tag{SP2}
\]

Here $\mathcal Z_0$ is the NS even high-temperature parity partition. The source correlation has canceled against the sourced-parity normalizer. This is the one-pair augmented stopping law, with no collision conditioning, no fourth-deficit denominator, and no independently inserted current after the experiment.

The NS cylinder proof gives SP2 directly. At stopping the exposed boundaries are $\{a\}\triangle\{b\}$ and empty; both unqueried currents, including their integer multiplicities, are independent vacua on $H_\beta$. Every positive queried component was attached to a physical marked component when it was created. The final parity balances put the two physical labels together. Thus there is one exposed physical core and

\[
 F_\beta\subseteq\{e:e\cap A_\beta\ne\varnothing\},
 \qquad
 A_\beta\cup V(F_\beta)\subseteq\mathcal N_1(A_\beta).
 \tag{SP3}
\]

If $a=b$, both initial charges are empty: the trace is empty, $F_\beta=\varnothing$, and $A_\beta=\{a\}$. The unqueried currents may still have a nontrivial marked component. They are not replaced by the singleton.

## 2. Exact residual cloud of the padded core

Conditional on $\beta$, give every queried double-even edge its genuine independent union padding $\xi_e\sim\operatorname{Bernoulli}(p)$. Edges with at least one queried odd color are already positive. Let $B_{\beta,\xi}$ be this queried positive support and $T_{\beta,\xi}$ its physical marked component, retaining $a$ in the empty-trace case.

Every padded positive edge touches $A_\beta$, and all original odd queried edges belong to its one marked component. Consequently $B_{\beta,\xi}$ has only one nontrivial marked positive component, with vertex set $T_{\beta,\xi}$; every vertex outside it is isolated in $B_{\beta,\xi}$. The queried padding is independent of the two vacuum currents on the actual $H_\beta$.

For any graph $H$ and finite seed set $T$, write $\mathcal C_H(T)$ for the union of every component of a double-vacuum current on $H$ meeting $T$. Isolated seed vertices are included. The original support reconstruction then gives the exact conditional equality

\[
 K=\mathcal C_{H_\beta}(T_{\beta,\xi})
 \quad\hbox{in conditional law given }(\beta,\xi).
 \tag{SP4}
\]

Indeed a remainder component meeting $T$ attaches to its already connected queried support. A remainder component not meeting $T$ cannot attach through another queried component, because no such positive queried component exists. This argument includes every unqueried vacuum loop; it does not confine the complete current component to the exposed core.

Moreover every edge in $F_\beta$ touches $A_\beta\subseteq T_{\beta,\xi}\subseteq K$. Therefore, for each corresponding realization,

\[
 G\setminus K=H_\beta\setminus\mathcal C_{H_\beta}(T_{\beta,\xi})
 \quad\hbox{as induced graphs on the surviving vertices}.
 \tag{SP5}
\]

The equality is stronger than an inequality comparing two covariance kernels. It is what makes the next exact budget possible.

## 3. HP hitting form and the complete original deficit

For a fixed finite $H$ and observed set $T$, use the HP source-hit form

\[
 \mathscr H_{H,w}(T)
 =\sum_{x,y}w_xw_yG_H(x,y)\,
 P_H^{xy,0}\{K_x\cap T\ne\varnothing\}.
 \tag{SP6}
\]

A term with $G_H(x,y)=0$ is defined by its unnormalized current sum as zero. The labelled vertex $x$ is retained when $x=y$. If either endpoint lies in $T$, the source-hit mass equals $G_H(x,y)$.

HP (15b) proves the vacuum-clearing identity

\[
 \mathscr H_{H,w}(T)
 =V_H(w)-E_H^{00}V_{H\setminus\mathcal C_H(T)}(w).
 \tag{SP7}
\]

For completeness, reveal the entire collection of vacuum components meeting $T$, including all internal current records and zero currents on its boundary. Its untouched complement has a squared vacuum partition. Multiplication by the zero-extended $G_{\mathrm{rem}}(x,y)$ replaces this by a sourced-plus-vacuum partition whenever both physical labels survive. Summing the records is precisely the sourced component avoidance mass. Subtracting that avoidance mass from $G_H(x,y)$ proves SP7 coefficientwise, including the diagonal.

The complete original sourced-plus-vacuum component obeys the exact mixed-deletion identity from [two-source deletion stability](../../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/two-source-deletion-stability.md), (7)–(8), with both envelopes equal to $w$:

\[
 E\left[1-\frac{V_{G\setminus K}(w)}V\right]=\delta.
 \tag{SP8}
\]

This expectation is over the original ordered source pair and its two currents. Define $\ell_\beta=1-V_{H_\beta}(w)/V\in[0,1]$. Add and subtract the actual $V_{H_\beta}(w)$ inside SP8, then use SP4–SP7. The result is

\[
 \boxed{
 \delta
 =E_{\mu_{G,w}}\ell_\beta
 +E_{\mu_{G,w}}E_\xi
 \frac{\mathscr H_{H_\beta,w}(T_{\beta,\xi})}{V}.
 }
 \tag{SP9}
\]

No current or source law has changed in this calculation. The two terms are nonnegative, and each uses the original $V$.

Write

\[
 \mathscr P_{H,w}(T)
 =E_H\!\left[E_H(M_w\mid\sigma_T)^2\right].
\]

HP (12)–(14) gives $\mathscr P_{H,w}(T)=\mathscr H_{H,w}(T)-\mathscr S_{H,w}(T)$ with an explicit sum of nonnegative partition-ratio variances $\mathscr S_{H,w}(T)\ge0$. Nonnegative source coefficients are required for the summed slack sign. Thus SP9 becomes the exact three-term decomposition

\[
 \boxed{
 \delta
 =E_\mu\ell_\beta
 +E_\mu E_\xi\frac{\mathscr P_{H_\beta,w}(T_{\beta,\xi})}{V}
 +E_\mu E_\xi\frac{\mathscr S_{H_\beta,w}(T_{\beta,\xi})}{V}.
 }
 \tag{SP10}
\]

The target $w$ may overlap the observed set. HP explicitly covers this case, so no target mass is silently removed.

## 4. Isolated observed spins must be treated differently from disjoint-port prediction

Let $I=T\cap\{z:\deg_H(z)=0\}$ and $T^{\mathrm{act}}=T\setminus I$. Isolated spins in $I$ are independent fair signs, independent of the rest of the field. Since the target is the full $M_w$, these observed spins contribute directly:

\[
 \begin{aligned}
 \mathscr P_{H,w}(T)
 &=\sum_{z\in I}w_z^2+\mathscr P_{H,w}(T^{\mathrm{act}}),\\
 \mathscr H_{H,w}(T)
 &=\sum_{z\in I}w_z^2+\mathscr H_{H,w}(T^{\mathrm{act}}),\\
 \mathscr S_{H,w}(T)&=\mathscr S_{H,w}(T^{\mathrm{act}}).
 \end{aligned}
 \tag{SP11}
\]

The first equality follows by writing the conditional mean as the sum of the observed isolated-spin contribution and the conditional mean from the remaining field. Independence removes all cross terms. The second follows because vacuum clearing removes an isolated observed site and no other site from its component. The third is their difference.

Therefore the equality of active and full disjoint-port statistics in AB3 must not be reused for this overlapping target. For the active-port lower bound below, the nonnegative isolated contribution is simply retained in SP10 and may be discarded when taking a lower bound.

## 5. Independent padding retains positive-cone capture at the actual active pool

For a single stopped record define its deterministic possible active pool

\[
 D_\beta=
 \{z:\deg_{H_\beta}(z)>0\}
 \cap[A_\beta\cup V(F_\beta)].
 \tag{SP12}
\]

This set is read before padding and the remainder. It contains every possible $T_{\beta,\xi}^{\mathrm{act}}$.

For each exterior $z\in D_\beta\setminus A_\beta$, choose one queried edge joining $z$ to $A_\beta$. That edge is double-even: an odd queried value would already place $z$ in $A_\beta$. Chosen edges for different exterior vertices are distinct, because each has just one exterior endpoint. Let $I_z$ be its actual padding bit. For each $z\in D_\beta\cap A_\beta$, introduce an auxiliary independent Bernoulli$(p)$ bit $I_z$; the vertex is already in every true port, so this only discards available trial coefficients. All $I_z$ are independent and independent of the residual spin law, and

\[
 I_z=1\quad\Longrightarrow\quad z\in T_{\beta,\xi}^{\mathrm{act}}.
 \tag{SP13}
\]

For any finite $D$ define positive-cone prediction energy

\[
 \mathscr P^+_{H,w}(D)
 =\sup_{\substack{a\ge0,\ \operatorname{supp}a\subseteq D\\a\ne0}}
 \frac{C_H(w,a)^2}{V_H(a)},\qquad
 \mathscr P^+_{H,w}(\varnothing)=0.
 \tag{SP14}
\]

This is the squared norm of the metric projection of $M_w$ onto the closed cone of nonnegative spin blocks on $D$. Finite positive definiteness of its spin Gram gives a unique projection, and optimization along positive multiples of a ray gives SP14. It is at most the full conditional prediction and at most $V_H(w)$.

Fix a nonzero trial vector $a\ge0$ on $D_\beta$, and put $a^I_z=a_zI_z$, $E_a=V_H(a)$, $d_a=\sum_za_z^2$, $C=C_H(w,a)$, with $H=H_\beta$. The trial ratio is zero if $a^I=0$. Then

\[
 E C_H(w,a^I)=pC,\qquad
 E V_H(a^I)=p^2E_a+p(1-p)d_a.
 \tag{SP15}
\]

Since $a^I$ is supported in the true active port, Cauchy–Schwarz gives

\[
 \begin{aligned}
 E_\xi\mathscr P_{H,w}(T^{\mathrm{act}})
 &\ge E_I\frac{C_H(w,a^I)^2}{V_H(a^I)}\\
 &\ge\frac{p^2C^2}{p^2E_a+p(1-p)d_a}
 =\frac{C^2/E_a}{1+(1-p)d_a/(pE_a)}
 \ge p\,\frac{C^2}{E_a}.
 \end{aligned}
 \tag{SP16}
\]

The artificial bits are averaged out on the left. The last step uses $d_a\le E_a$, which follows from nonnegative coefficients and GKS. This is a one-sided thinning of an observer for one fixed target. It is not the two-sided factor $p^2$ from AB11, and is not a claim that arbitrary nonlinear capture is preserved by the same constant.

Choose the positive-cone maximizing ray in SP14 and put

\[
 q_\beta=\frac{\mathscr P^+_{H_\beta,w}(D_\beta)}{V}\in[0,1].
 \tag{SP17}
\]

Combining SP10, SP11 and SP16 yields the main lower certificate

\[
 \boxed{
 \delta\ge E_\mu\ell_\beta
       +E_\mu E_\xi\frac{\sum_{z\in T_{\beta,\xi}\setminus
                    T_{\beta,\xi}^{\mathrm{act}}}w_z^2}{V}
       +pE_\mu q_\beta
 \ge pE_\mu q_\beta.
 }
 \tag{SP18}
\]

One may retain the sharper trial factor in SP16 for the cone projection. The simpler constant $p$ is uniform over all records and all source scales.

The empty and repeated branches remain included. When $a=b$, the trace is empty and $T=\{a\}$; if $a$ has positive degree, it belongs to $D_\beta$ and the artificial thinning is valid. If $a$ is isolated, $D_\beta$ is empty, $q_\beta=0$, and the direct $w_a^2$ term in SP11 is retained. No positive contribution is lost by pretending that isolated observed spins do not predict an overlapping target.

## 6. Consequence for the original active research question

At the actual critical coupling let $p=\tanh(\beta_c)^2$, fixed independently of scale. For the original full Gaussian $w_L$ and the corresponding one-pair stopping law,

\[
 \delta_L\ge pE_{\mu_L}q_\beta,\qquad
 \mu_L\{q_\beta\ge\varepsilon\}
 \le\frac{\delta_L}{p\varepsilon}\quad(\varepsilon>0).
 \tag{SP19}
\]

Therefore a bound $E_{\mu_L}q_\beta\ge c>0$, or a fixed $\varepsilon>0$ capture event of scale-uniform positive probability, would prove a positive fourth-deficit floor on those same scales. The required threshold can be any positive $\varepsilon$. There is no need to exceed half the source variance or to construct two simultaneous good cores for this sufficient certificate.

For any record-measurable nonnegative trial $a_\beta$ supported on the actual active set $D_\beta$, SP14 gives $q_\beta\ge C_{H_\beta}(w,a_\beta)^2/[V\,V_{H_\beta}(a_\beta)]$, with a zero quotient when $a_\beta=0$. Thus a positive same-law mean of this explicit trial ratio also suffices; solving the cone optimization is not necessary.

This is still a new estimate to prove. The complete augmented component's known occupation measures do not themselves supply the actual stopped active pool with positive capture. The random ports are evaluated under the free spin law on the graph after their own query edges have been deleted. Replacing that graph by the full lattice reverses the needed comparison.

SP18 is not an equivalence. A positive query loss, isolated direct contribution, nonlinear-versus-positive-linear gap, or HP partition-ratio slack may carry a positive part of $\delta$ even when $E_\mu q_\beta$ is small. No bound of those terms by the positive-cone capture is asserted.

The separate P21 sequential-retention theorem still has its stated use: it controls another core's actual query loss on first-record nonnegative probes in their own energy units. The decorated-packing theorem supplies a same-law joint-good estimate. Those are genuine tools; SP18 shows that their stronger two-core half-capture synthesis need not be imposed as the next active sufficient estimate.

## 7. Fixed-source critical passage and full Gaussian restoration

First fix the physical source pair and a real source scale. The adopted NS/P17 sourced-plus-vacuum localization makes the complete marked current record and its stopping trace finite almost surely at criticality, and gives total-variation convergence through genuine free outer boxes. For fixed $\beta,\xi$, both $F_\beta$ and $T_{\beta,\xi}$ are finite. The actual double vacuum on $H_\beta$ is the original critical double vacuum conditioned to vanish on the fixed finite set $F_\beta$, a positive-probability event. Its finite marked components and local current laws have the same fixed-record passage.

SP9 and SP10 can also be passed without an extra unbounded cloud observable. For fixed finite source support, the difference of source variances in SP7 lies in $[0,V_H(w)]$. The finite HP clearing identity passes by fixed-seed component localization; alternatively its source-hit mass is a bounded function of the corresponding finite complete marked records. The finite full prediction is a continuous function of the joint spin law on the finite source and observation sets, with the usual zero-probability atom extension. Thus all normalized summands in SP9–SP10 are bounded by one and pass by finite-record truncation. No expectation of a cloud size or radius is used.

For each fixed real $L$, the full Gaussian is in $\ell^1$. Truncate $w_L$ on source boxes and then remove that cutoff using the unchanged endpoint-and-current kernels. The single-pair law has exact total-variation error $1-V_{w_L^{(M)}}/V_{w_L}$. For every edge- or vertex-deleted graph, the absolute covariance bound gives uniform convergence of the corresponding source variances. Conditional expectation is an $L^2$ contraction and $|M_w-M_{w^{(M)}}|\le\|w-w^{(M)}\|_1$, so the full-prediction quadratic form converges uniformly over observed sets at this fixed source scale. Cone projection onto a fixed finite active set is continuous in its finite Gram matrix and cross-covariance vector. These facts pass SP9, SP10 and SP18 with the original limiting $V$.

Only after these fixed-$L$ laws and identities are established may $L$ grow. SP19 consequently applies at all real Gaussian scales, and also on any explicitly stated scale class. A positive floor on a selected class does not by itself establish the original all-real-scale field limit, fixed power, unique law, full mixed moments, OS axioms or complete conformal covariance.

## 8. Evidence and contribution boundary

The finite current facts in SP2–SP5 are the one-source specialization of the original NS4–NS12 algorithm and cylinder/padding proof, read in full for the companion P21 sequential-retention manuscript. The complete marked-component variance identity is the exact current input (7)–(8) of the fully read own two-source deletion manuscript; its primary current ancestry retains that manuscript's source scope.

For the present derivation, HP was read from its finite conventions through (15c), including the signed-field component identity (6)–(7), all boundary normalization and partition-ratio variance terms (8)–(14), the overlap cases, and the complete clearing proof (15b). The actual use is SP7 from HP15b and the prediction/slack identity from HP12–14. No unproved lower comparison between hitting and prediction is assumed, and no special conformal result is imported. The one-side padding proof SP15–SP16 is reconstructed explicitly above; it follows the same independent anchor-edge construction as AB7–AB10 but retains its different one-side factor.

The new exact one-stop decomposition and its capture consequence were derived by p21_retention. Root and p21_energy separately checked the conditional cloud identification, the equality of the actual surviving graph, and the one-side Cauchy–Schwarz factor after receiving the proposal. These checks are disclosed as contributor cross-checks, not as an already completed independent whole-manuscript review. A separate full nonauthor review is required before adoption.

Root subsequently supplied the exact rational diagnostic `checks/check_single_stop_prediction_budget.py` and its result `checks/single-stop-prediction-budget-exact.json`. Its square and three-leaf-star fixtures have $p=9/25$, not the critical coupling. Integer-current edge classes, direct spin sums and finite cone optimization independently check the completion identity, original stopping density, padding law, three-part budget, isolated-observer split and positive-cone padding bound on those two graphs. The author has read the supplied result but does not claim an independent rerun here. This diagnostic is supplementary evidence; it is not a general proof or an asymptotic input. No formal proof assistant is claimed.
