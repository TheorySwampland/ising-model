# Source-feasibility-weighted payment for actual NS nonbridge information

Ising 3.3.3. Author: foundation_audit, 2026-10-08 UTC. Scratch continuation after the complete peer334 batch23 P/T intake. Author proof; a complete separate nonauthor review is required. All existing frozen objects and peer files are unchanged.

The result pays a source-weighted part of the actual original-history cost for **every feasible residual source**, without a target projection or transverse-zero condition. The weight is the square of the local source correlation in the queried component. Consequently all nonbridge queries with a fixed lower source correlation and balanced original parity odds have an O(delta) information budget in the actual critical full-Gaussian experiment. Removing that source weight, or paying the extreme-odds part, remains open. No positive critical fourth-deficit floor or conformal limit is proved.

The proof uses a direct absolute-minor consequence of the old exact two-current feasibility identity, then the one-bond and original-law identities already established in peer334 N/P/T. The underlying switching mechanism and entropy secants are credited to those sources. In particular the two special empty/queried-edge source classes in the preceding local RA draft are already P15–19 and are not claimed here as new results.

## 1. A finite correlation minor bound from the existing feasibility identity

On a finite free zero-field ferromagnetic graph L, with finite nonnegative couplings, write g(A)=E_L sigma_A. Source labels use symmetric difference. For any even sets A,B,C,

\[
 \boxed{\quad
 |g(A)g(A\triangle B\triangle C)-g(A\triangle B)g(A\triangle C)|
 \le g(B\triangle C)-g(B)g(C).
 \quad}                                                   \tag{SFN1}
\]

The right side is nonnegative by GKS. Here is the full finite switching derivation. For an integer total current N let F_A(N) be the event that every positive-support component of N contains an even number of A-vertices, including isolated vertices. The existing `parity-discrepancy-source-coupling.md`, section 5, equation (7), gives

\[
 g(A)g(A\triangle D)=g(D)P_L^{D,0}(F_A).
 \tag{SFN2}
\]

For completeness, fix N of boundary D and replace each occupied edge by its N_e labelled units. If M=sum_e N_e and k is the number of support components including isolates, the incidence map over F_2 has rank |V(L)|−k. A first-color subset with boundary A exists exactly on F_A and, when it exists, there are 2^{M−|V|+k} such subsets. This number is independent of A. The empty first-color boundary is always feasible. Summing these equal labelled-color fibers with the weight product_e J_e^{N_e}/N_e! gives SFN2, including all integer counts and their binomial multiplicities. No count truncation or color-dependent switching path is used.

If g(D)=0, both products in SFN2 are zero: feasibility of A and A triangle D would imply feasibility of D. Thus the undivided version holds without assigning an impossible sourced probability. Now take D=B triangle C. Where F_B holds, F_A and F_{A triangle B} have the same indicator. Therefore

\[
 \begin{split}
 &g(A)g(A\triangle D)-g(A\triangle B)g(A\triangle C)\\
 &\quad=g(D)E_L^{D,0}[1_{F_A}-1_{F_{A\triangle B}}],\\
 &|1_{F_A}-1_{F_{A\triangle B}}|\le1_{F_B^c},\qquad
 g(D)P_L^{D,0}(F_B^c)=g(D)-g(B)g(C).
 \end{split}                                               \tag{SFN3}
\]

This proves SFN1. The final step is an elementary event inequality on the same total-current law, not a sign rule for a higher Ursell function. Sets may overlap arbitrarily. If B or C is empty, both sides vanish. Taking D empty in SFN2 also gives g(A)^2=P_L^{0,0}(F_A), the probability interpretation of the later weight.

## 2. The local NS quantities on their actual component

First consider the original finite connected free graph G with one fixed coupling J>0, t=tanh J. Fix a nonzero nonnegative source w, retain it after all edge deletions, and put

\[
 V=E_G X_w^2,\quad \delta=-\kappa_{4,G}(X_w)/(2V^2),\quad c=3-2\delta\in[1,3].
 \tag{SFN4}
\]

The original law mu samples ordered marks with probability w_a w_b G_G(a,b)/V, then independent currents with sources (a triangle b,empty). The fixed NS rule queries both parities on the first unread edge at the first charged vertex and stops at tau when both residual source sets vanish. This is exactly SP's one-pair specialization of NS4–6. Sources can acquire arbitrary feasible even cardinality during synchronous queries; no two-source persistence is assumed.

At a live original prefix beta_k, let H=H_k, let e=uv be its next edge, and suppose e is a nonbridge. Let mathscr C be its component in H, D=H minus e on that component, and S=S_{1,k} intersect mathscr C. The same component persists after the deletion. Define the **local source correlation before deletion**

\[
 s_k=g_{H|_{\mathscr C}}(S)\in(0,1],\qquad
 \gamma=G_D(u,v),\quad a=g_D(S),\quad b=g_D(S\triangle uv).
 \tag{SFN5}
\]

Every residual component has even source parity. Thus all relevant local sources are feasible and a,b are positive. Correlation factorization cancels sources in other components. In particular s_k is not the possibly smaller correlation of the complete global residual source. By SFN2 it is the square root of the source-feasibility probability under an auxiliary double vacuum on this actual component; this interpretation does not replace either original NS current by vacuum.

For a target pair x,y in mathscr C abbreviate

\[
 g=G_D(x,y),\quad h=g_D(uv\triangle xy),\quad
 a'=g_D(S\triangle xy),\quad b'=g_D(S\triangle uv\triangle xy),\quad N=a+tb.
\]

The genuine conditional first-color kernels and response are

\[
 p=\frac{tb}{N},\quad q=\frac{tb'}{a'+tb'},\quad
 r=\frac{a'+tb'}N,\quad s_k=\frac N{1+t\gamma}.
 \tag{SFN6}
\]

All target labels and repetitions are retained, and only their source products are reduced. Targets in another single component have q=p. Targets in different components have zero shifted source weight and are omitted. A repeated x=y has r=1 and q=p. Thus the target sums below may be restricted to the queried component without losing any cost.

## 3. The local source-weighted variation bound

Peer T6 and the ordinary one-bond identity give

\[
 r|q-p|=\frac{t|ab'-ba'|}{N^2},\qquad
 \Delta_{xy}=G_H(x,y)-G_{H-e}(x,y)
             =\frac{t(h-\gamma g)}{1+t\gamma}\ge0.
 \tag{SFN7}
\]

Apply SFN1 on D with sets A=S, B=uv, C=xy. It gives |ab'−ba'|<=h−gamma g for every residual source, not just P's projected sectors. Multiplication by s_k^2=N^2/(1+t gamma)^2 proves

\[
 \boxed{\quad
 s_k^2 r|q-p|\le\frac{\Delta_{xy}}{1+t\gamma}\le\Delta_{xy}.
 \quad}                                                   \tag{SFN8}
\]

This is the new useful finite comparison. The source normalizer has not been dropped: its square appears explicitly as s_k^2 on the left. SFN8 also holds when the ordinary drop is zero, forcing the actual parity difference to vanish. All source coincidences were already included in SFN1. Summing the unchanged nonnegative target weights gives

\[
 s_k^2\sum_{x,y}w_xw_y r_{xy}|q_{xy}-p|
 \le\frac{\Delta_k}{1+t\gamma_k},\qquad
 \Delta_k=V_{H_k}(w)-V_{H_k-e_k}(w).
 \tag{SFN9}
\]

External source factors cancel before applying SFN1; using the complete global source correlation in place of the local s_k would give a weaker bound and would conceal that cancellation.

## 4. Exact original-law averages and entropy consequences

Use precisely N22's common-stop laws, as adopted in P/T. P samples mu and an independent ordered target pair from w_xw_y G_G(x,y)/V. Q has initial mark density w_aw_bw_xw_y g_G(ab triangle xy)/(cV^2), first current source ab triangle xy, second vacuum, and the unchanged nominal NS policy. Both stop normally or **before** the first query whose deletion separates x,y. Write this time T. Q is the full common-stop probability, not IP's terminal first-killing response conditioned on separation.

At a pre-separation prefix its density with respect to P is r/[cG_G(x,y)]. On a nonbridge, current target feasibility is the same as having survived every earlier separator: deletions never merge components. The original target factor G_G(x,y) cancels, yielding for any nonnegative predictable prefix/target weight f,

\[
 E_Q\sum_{k<T,\ e_k\text{ nonbridge}}f_k|q_k-p_k|
 =\frac1{cV}E_\mu\sum_{k<\tau,\ e_k\text{ nonbridge}}
   \sum_{x,y}w_xw_y f_k r_k^{xy}|q_{xy,k}-p_k|.
 \tag{SFN10}
\]

This is T21's existing identity with local TV. The second-color kernel is the same in both experiments. Every stop flag is retained; no future event or unread answer is used in f. The ordinary pathwise telescope and SP9 give E_mu sum Delta_k/V=l<=delta. Therefore SFN9 proves the actual anchor-free budget

\[
 \boxed{\quad
 E_Q\sum_{k<T,\ e_k\text{ nonbridge}}s_k^2|q_k-p_k|
 \le l/c\le\delta/c.
 \quad}                                                   \tag{SFN11}
\]

The sum of conditional one-step TVs is not the TV distance between completed histories. This theorem neither identifies them nor imports a history lower bound for a different query policy.

For KL use exactly the two entropy secants already proved in peer T11–16:

\[
 C(p)=\max\left\{\frac{\log(1/p)}{1-p},
                  \frac{\log(1/(1-p))}{p}\right\},\qquad
 D(\operatorname{Ber}q\Vert\operatorname{Ber}p)\le C(p)|q-p|.
 \tag{SFN12}
\]

At a nonbridge p is strictly between zero and one. Hence the completely unrestricted weighted entropy consequence is

\[
 E_Q\sum_{k<T,\ e_k\text{ nonbridge}}
 \frac{s_k^2}{C(p_k)}D(\operatorname{Ber}q_k\Vert\operatorname{Ber}p_k)
 \le l/c\le\delta/c.
 \tag{SFN13}
\]

To state an unweighted-sector bound, fix 0<eta<1 and 0<kappa<=1, and let

\[
 \zeta_k=\min(b_k/a_k,a_k/b_k),\quad
 \epsilon_\eta=\frac{t\eta}{1+t\eta},\quad
 C_\eta=\frac{\log(1/\epsilon_\eta)}{1-\epsilon_\eta}.
\]

On zeta_k>=eta, p_k and 1−p_k are at least epsilon_eta, so C(p_k)<=C_eta. These are actual **source odds** on H−e, not the vacuum anchor gamma. Equations SFN11–12 imply

\[
 \boxed{\quad
 E_Q\sum_{k<T,\ e_k\text{ nonbridge}}
 1_{\{\zeta_k\ge\eta,\ s_k\ge\kappa\}}
 D(\operatorname{Ber}q_k\Vert\operatorname{Ber}p_k)
 \le\frac{C_\eta}{c\kappa^2}l
 \le\frac{C_\eta}{c\kappa^2}\delta.
 \quad}                                                   \tag{SFN14}
\]

The weighted version on zeta>=eta has s_k^2 on the left and no kappa^{-2} on the right. No target projection, E=F=0 or W=0 is required. No lower probability or response frequency for s_k>=kappa is proved.

One explicit geometric sufficient class is a residual local source admitting an edge subset Gamma in H's queried component with boundary S and at most L edges. Repeated application of GKS to the bond spin products gives
g_H(S)>=product_{e in Gamma}G_H(e)>=t^{|Gamma|}>=t^L.
Thus SFN14 pays this bounded source-joining-length class, with coefficient C_eta t^{-2L}/c. The paths may include the queried edge; the source correlation is measured before deletion. This includes any adjacent two-point local source, regardless of whether its joining edge is the next queried edge. L must remain fixed for the stated uniform constant, and no assertion that typical critical sources admit such a bounded joining set is made.

## 5. Fixed-real-Gaussian critical scope

All statements SFN8–14 hold on the prescribed actual infinite critical free cubic state for the full original Gaussian w_R at **each fixed real R**, with its unchanged V_R, pair prior and NS rule. The needed probability construction and stopped density are exactly the adopted NS/SP/SE/KS/N/P/T fixed-source construction. There is no new source-averaging prior or graph restriction.

The finite minor inequality SFN1 concerns finitely many spin correlations. It passes under genuine free outer-box convergence, including finitely deleted edges, without passing a global current event or writing an infinite partition function. At each actual finite prefix there are finitely many residual source vertices and deleted edges. Component factorization of the free state is the product factorization on its actual disconnected graph; connections between the finitely many marked sites have finite path witnesses, and all feasible even-source correlations are positive. The source-weight and odds thresholds in SFN14 are applied directly to these limiting prefix quantities, not by passing a discontinuous indicator through a weak-convergence assertion.

At fixed R the full Gaussian is summable. All source-weighted target and query sums in SFN9–14 are nonnegative; the actual prefix identity SFN10, Tonelli and the already proved ordinary-loss telescope establish the displayed expectation bounds. The local source correlation squared is at most one and SFN9 supplies the paid majorant. A finite expected query count, scale-uniform source tilt, source-cardinality bound and entropy uniform integrability are unnecessary. Only afterward may R vary.

This result pays weighted information, not its unweighted complement. On an H family where N10 already gives the actual total information lower requirement, let I_bad retain queries with zeta<eta or s<kappa. Then positivity and SFN14 give

\[
 I_{\rm bad}\ge\frac{2-2\delta+l}{c}\log(1/\delta)-C
                 -\frac{C_\eta}{c\kappa^2}\delta.
 \tag{SFN15}
\]

This is only a necessary concentration of a hypothetical divergent cost. It inherits exactly N10's H-family assumptions and proves neither an upper bound on I_bad nor an all-real deficit floor. Initial macroscopic source pairs may already have small correlation; no fixed kappa lower bound is presumed for them.

## 6. Comparison with the adopted P/T frontier and verification

Peer334 P proves projected-source payment with all nonnegative canonical endpoint coefficients and the source-induced odds anchor. T improves this to the zero/controlled transverse determinant error, and gives explicit unpaid original-history transverse occupation terms. Those results remain useful even if s_k is arbitrarily small. Conversely SFN14 can pay sources with a fixed positive s_k without requiring either projection or a vanishing transverse term. These scopes are complementary; neither result supplies a general bound on T's unweighted transverse occupation sum. The old RA two-class result is fully attributed back to P in the frozen postfreeze intake.

The common-total identity SFN2 and its labelled-incidence proof are already equation (7) and the following paragraph of own `parity-discrepancy-source-coupling.md`. That source was freshly read, with the needed finite proof reconstructed above. SFN1 is its immediate absolute-event-difference consequence; no historical priority for switching or generic correlation inequalities is claimed. The application to the actual source-weighted nonbridge account is stated explicitly so that its new input and retained denominators can be audited.

The four current peer334 P/T main/review objects were read completely at fixed commit 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde. N22 and its complete review were fully read in the preceding intake; NS and SP were freshly read completely for RA, with SE and RHC in the bounded scopes recorded there. No primary-paper theorem beyond those inherited finite mechanisms is imported, and no new whole-primary-paper audit is claimed. Exact source identities and reading scope accompany this frozen candidate.

The one new exact checker uses one square plus pendant leaf, all exp(J)=2, and five positive nonuniform original source weights. It independently computes all 32 spin states and sums all integer double-current counts into 3125 exact support/parity categories, with no count cutoff. It verifies 256 all-even-source feasibility identities and 4096 minor cases, including repetitions and vanished minors. It then retains every one of the 100 original ordered-source/parity atoms and the unchanged synchronous NS policy. Its 2000 local target checks and original-law weighted-TV average pass; 1136 nonzero local checks lie outside the empty/queried-edge source classes. Those counts include repeated visits of the same local algebraic state across original atoms, not 2000 independent graph fixtures. The test is one finite calibration, not a critical-frequency estimate or parameter scan. The sole author execution of this final checker passed; no independent replay is claimed here.

The derivation was supplied by foundation_audit. Root requested the general actual-history continuation and received formula progress notices; no root mathematical derivation was used. The candidate and checker must receive a complete separate nonauthor review before adoption. No earlier peer intake or author-side calculation counts as that vote. All original non-Gaussian conformal-limit obligations remain open.
