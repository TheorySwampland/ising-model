# One radial NS instance pays the entire whole-component target-complement occupation

2026-10-09 UTC. Ising 3.3.4. Author: audit_scale. Complete analytic candidate, prepared for independent nonauthor review. All earlier frozen files, including TC v1 and its source ledger, remain unchanged. This is a separately named instance of the original allowed NS construction. It is not an equality between its trace law and an earlier instance with a different ordering.

The new observation is that both targets are charged whenever the whole query-component source difference is exactly their two-point set. The first-charged-vertex rule places the query origin before both targets. A single radial order, fixed independently of scale and marks, then compares the actual target weights to the actual Gaussian clock increment. This pays even common-charge origins, with no remote-origin remainder in this instance. The proof does not infer a linear cost bound from an affinity bound and does not require a finite expected lifetime.

## 1. The one fixed ordering and its unchanged physical input

Fix once and for all the total order on lattice vertices obtained by increasing
\[
 (|z|_2^2,z_1,z_2,z_3),
 \tag{RT1}
\]
using lexicographic comparison after the squared-radius entry. Every radius shell is finite, so this is an ambient well-order with finitely many predecessors for each vertex. Fix the six incident directions once, for example \(+e_1,-e_1,+e_2,-e_2,+e_3,-e_3\). The order at each vertex is the restriction of this direction list. Use these exact orders in every free outer box and in the infinite graph.

Neither order depends on R, generating marks, targets, current realizations, source ratios, or stopping flags. They are one legitimate choice allowed by NS4. The radial tie order need not make the trace translation or rotation invariant; none of the adopted probability or clock arguments requires either invariance of the trace.

The physical model is still the original infinite critical free nearest-neighbour Ising state on \(\mathbb Z^3\), with \(t=\tanh\beta_c\). At each fixed real \(R>0\) use its entire source
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 X_R=\sum_z w_R(z)\sigma_z,\quad
 V_R=E X_R^2,\quad
 \delta_R=-\kappa_4(X_R)/(2V_R^2),\quad
 \lambda_R=\sum_z w_R(z)G(0,z).
 \tag{RT2}
\]
These spin quantities and the pair prior \(\pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R\) do not depend on a query order. The four-source initial prior \(\chi_4/c\), \(c=3-2\delta_R\), and the initial affinity margin A are also unchanged.

Let \(\mu_R^{\rm rad}\) be the actual record law obtained by sampling that pair and independent currents with sources \((a\triangle b,\varnothing)\), then applying NS4 with RT1. At every step choose the first nominal charged vertex in \(S_{1,k}\cup S_{2,k}\), reveal both parities on its first unread incident edge, and update both source sets by their respective observed bits. Stop at their simultaneous extinction. Let \(\tau^{\rm rad}\), \(H_k^{\rm rad}\) and \(F_k^{\rm rad}\) denote its actual time, residual graph and revealed set.

This defines a deterministic exploration map of the same physical current sample space. Its pushforward generally differs from the pushforward for another fixed order. In particular define anew
\[
 l_R^{\rm rad}=E_{\mu_R^{\rm rad}}
       \left(1-\frac{V_{H_{\tau^{\rm rad}}^{\rm rad}}(w_R)}{V_R}\right),
 \qquad m_R^{\rm rad}=c-1+l_R^{\rm rad}.
 \tag{RT3}
\]
No equality \(l_R^{\rm rad}=l_R^{\rm old}\), equality of residual graphs, or transfer of a particular positive old-prefix event is asserted.

## 2. Why the full adopted chain permits this one simultaneous instance

The dependency check concerns the mathematical uses of the order, not just whether the word “fixed” occurs in a statement.

| Input actually used | What its proof requires of the order | Radial instantiation |
|---|---|---|
| NS4–6, NS8, NS §6 | Deterministic first charged vertex/first unread incidence, ambient-compatible restrictions; the cylinder and rooted-core induction | RT1 has exactly these properties. Both colours still use one common query set. |
| SP2–9 | The same cylinder, one exposed marked core, every queried edge touching it, and complete-current clearing | The core induction is independent of ranking. It gives the new \(l^{\rm rad}\le\delta\). |
| KS3–11 and Lemma KS-A | Fixed finite sources, positive-prefix feasibility, a finite complete rooted odd union, no repeated edge query | These imply finite normal/killed lifetime for RT1 exactly as for any fixed allowed order. |
| N1–4 and HG4–14 | Same nominal rule in each comparison law, stop before target separation, proper finite terminal prefix probabilities | Rebuild all three prefix laws with RT1. Their densities and common normal mass use \(l^{\rm rad}\). |
| ES8–9 and HR4–22 | Charged origins remain in the rooted component; deterministic replay of decorated components; at most six queries per origin | No spatial symmetry of ranking is used. The same radial rule is used in each replay. |
| AF7–14 and RA1–22 | Initial spin-prior overlap, proper stopped likelihood, ordinary deletion, HR tail, and deterministic first-exit flags | Initial A and its H-family margin stay the same; all history-dependent objects acquire the radial superscript. |
| SL11–15 | First-killing cylinder cancellation and \(0\le K_{\rm kill}(\mathbf u)\le1\) | The new killing probability is different, but its domination by the same \(\chi_4\) is unchanged. |
| T's local \(J^0\le t^{-2}\Delta\), SFN8–11, EA and BT | Local identities on the actual feasible residual graph followed by the preceding same-law accounts | Apply to each radial prefix. No two-point persistence, charge-priority rule or source cardinality restriction is added. |

Here is a reconstruction of the points where merely relabelling an arbitrary law would be insufficient.

First work in a finite connected free box. For any full parity completion of a given prefix, RT1 chooses the same next edge, since it uses only the nominal charges and exposed edges. At a simultaneous stop both unexposed boundaries are empty. The NS partition-cylinder cancellation therefore gives SP2 with the radial stopping record. Every newly exposed positive edge attaches to the existing marked core, because its origin is charged; this induction uses no property of which charged vertex was ranked first. The two original marked occurrences lie in the final core, even when repeated marks require the empty-trace convention. Thus the complete positive component K contains at least one endpoint of every queried edge. SP's conditional cloud identity and the equality of the cleared induced graphs hold unchanged. Its exact deficit decomposition yields
\[
 0\le l_R^{\rm rad}\le\delta_R,\qquad
 \frac1{V_R}E_{\mu_R^{\rm rad}}\sum_{k<\tau^{\rm rad}}
 \Delta_k=l_R^{\rm rad},
 \quad
 \Delta_k=V_{H_k}(w_R)-V_{H_k-e_k}(w_R)\ge0.
 \tag{RT4}
\]

For the critical passage, KS's fixed finite-source tilts preserve finiteness of every complete two-current component. Original nominal charged vertices remain in the odd union rooted at the original a,b under each of the two changed-source experiments as well. This finite set has only finitely many incident edges, and no edge is queried twice. A feasible charged vertex always has an unread incidence. Thus the radial original and killed/normal changed procedures terminate almost surely for every fixed tuple. This proof uses no lifetime moment and no probability comparison between two orderings.

For a fixed finite query horizon, there are only finitely many possible histories, all within that horizon's graph-distance neighbourhood of the original marks. Their radial choices agree in every sufficiently large outer box because the ambient order restricts consistently. Fixed-source spin/parity convergence and eventual deleted-graph feasibility then give their limiting prefix probabilities. The finite rooted-component record determines the completed radial history. KS's countable terminal-cylinder sum and killed-tail argument apply. Restore the full summable Gaussian source at fixed R, using the original pair and four-mark tails, before varying R. The source-dependent finite-path constants are never made uniform in R.

On the infinite radial experiment form \(P^{\rm rad}\) by appending an independent target pair with prior \(\pi_R\). Form \(Q_1^{\rm rad}\) using the initial prior \(\chi_4/c\) and actual current sources \((a\triangle b\triangle x\triangle y,0)\); form \(P_2^{\rm rad}\) using the unchanged product-pair prior and sources \((a\triangle b,x\triangle y)\). Each follows the same nominal radial rule initialized at \((a\triangle b,0)\). Stop all three before the first queried deletion that would separate x,y, or at normal extinction. Call this actual common time \(T^{\rm rad}\). N/HG's feasibility argument and the finite lifetime just proved give genuine probability laws, with
\[
 \frac{dQ_1^{\rm rad}}{dP^{\rm rad}}\bigg|_{T^{\rm rad}}
 =\frac{r_{1,T}^{xy}}{c\,b_0},\qquad
 \frac{dP_2^{\rm rad}}{dP^{\rm rad}}\bigg|_{T^{\rm rad}}
 =\frac{r_{2,T}^{xy}}{b_0},\qquad b_0=G(x,y).
 \tag{RT5}
\]
Their stopped likelihoods are uniformly integrable at this fixed R by their terminal density identities. They are not likelihoods obtained by transporting an old trace law to new prefixes.

In particular, with \(E^{\rm rad}\) the pre-separation terminal event,
\[
 d^{\rm rad}=P^{\rm rad}(E^{\rm rad})\le l^{\rm rad},\quad
 cQ_1^{\rm rad}(E^{\rm rad})=c-1+l^{\rm rad},\quad
 \mathcal H_2^{\rm rad}\le2l^{\rm rad}.
 \tag{RT6}
\]
The normal completion measure has density
\(1_{(E^{\rm rad})^c}G_{H_\tau}(x,y)/G(x,y)\le1\)
and mass \(1-l^{\rm rad}\), just as HG requires.

For the clock, the potentially delicate HR transport is also order-compatible. ES8's normal-stop pairing inclusion uses the boundary of the exposed first-colour path, not the path's query order. ES9's excluded killing sector uses the untouched positive target path in another complete component and the rooted-core property. HR then swaps whole coloured component records, reconstructs the nominal killed history using the chosen ambient order, and constructs each legal replay with that same order. The marginal deletion density changes through the radial record, but the exact formula and its domination remain valid. On the noncollision sector each origin belongs to one of the two decorated complete components and can originate at most six distinct edge queries. The deterministic visit bound and the order-free component moment estimates give the same constants:
\[
 cQ_1^{\rm rad}\{E^{\rm rad},
       C_{T+1}^{\rm rad}>s\lambda_R\}
 \le l^{\rm rad}+\min\{24/s,576/s^2\}.
 \tag{RT7}
\]
The prospective final separating origin is included. This is a separation-response tail; it is not a full \(Q_1^{\rm rad}\) clock moment.

Use RA's exact first-exit priority on these newly defined laws: bad initial marks, upper \(Z\ge M\), lower \(Z\le\eta\), retention \(\kappa<\rho\), prospective clock \(C_{k+1}>s\lambda_R\), then normal/pre-separation termination. Write \(\sigma^{\rm rad}\). All thresholds, including equality conventions and the last overshooting answer, are unchanged. At every counted prefix,
\[
 c\eta<a_k=r_{1,k}/b_0<cM,\qquad
 C_{k+1}^{\rm rad}\le s\lambda_R,\qquad
 \kappa_k\ge\rho.
 \tag{RT8}
\]
SL's initial response bound is unchanged in constants because its new mark marginal is \(\chi_4 K_{\rm kill}^{\rm rad}\le\chi_4\). AF's A and its H-family constant \(\alpha_H\) concern the initial spin prior only. Consequently the same H family, the same choices of M,η,ρ,s and the same macro-mark localization bounds support RA's lower estimate in this radial instance. None of this asserts that an arbitrary old response event has its old mass after changing the order.

## 3. The charged-target predecessor lemma

The following first assertion holds for every original fixed order, before choosing RT1. At an actual nonbridge query in component \(C_k\), suppose
\[
 x\ne y,\quad x,y\in C_k,\qquad
 (S_{1,k}\triangle S_{2,k})\cap C_k=\{x,y\}.
 \tag{RT9}
\]
Then x and y each belong to exactly one of the two source sets, and therefore both are in the global charged union. If z is the query origin, NS4 gives
\[
 z\preceq x,\qquad z\preceq y.
 \tag{RT10}
\]
This is a pointwise consequence of the original minimum rule, even when other components carry charges.

For RT1, RT10 implies \(|z|_2\le\min(|x|_2,|y|_2)\). Hence for every real R>0,
\[
 w_R(x)w_R(y)\le w_R(z)^2\le w_R(z).
 \tag{RT11}
\]
It does not matter whether z belongs to the difference or the common source \(S_1\cap S_2\). This is precisely the missing weight comparison for the remote common-charge origins in an arbitrary-order version of TC.

If both targets lie in the macro cube \(Q_{KR}\), RT10 also forces \(|z|_2\le\sqrt3 KR\). Thus in this radial instance no whole-component TC query with those targets has origin outside that Euclidean window. This is a deterministic exclusion, not a probability tail and not an estimate of their retained frequency.

At a fixed generating prefix the source difference in the query component is already determined without the indexing target. Condition RT9 therefore permits at most two ordered target pairs, the two orders of its two distinct points. The argument uses the whole query component. A union over multiple one-vertex projected-source witnesses does not have this target sparsity, and is not included in the theorem below.

## 4. Full whole-component linear payment on the original radial law

Let \(I_{\rm TC,k}^{xy}\) be RT9's indicator. Further predictable yes/no masks may be included. Let \(J=r_1|q_1-p_1|\), \(0\le J^0\le t^{-2}\Delta_{xy}\), and \(U=[J-J^0]_+\), exactly as in T/RA/TC. Define
\[
 \mathfrak J_{{\rm TC},{\rm rad}}^\sigma
 =\frac1{V_R}E_{\mu_R^{\rm rad}}
 \sum_{k<\tau^{\rm rad}}\sum_{x,y}
 w_R(x)w_R(y)\,
 1_{\{k<\sigma^{\rm rad}(x,y)\}}I_{\rm TC,k}^{xy}J_{xy,k}.
 \tag{RT12}
\]
Only nonbridge queries are included; other terms are zero or omitted by the common stop. Define \(\mathfrak U\) with U in place of J. All source labels, target weights and actual radial histories in this definition are kept. We do not replace it by an independent vacuum observation.

Choose \(0<b_*\le1\) bounding the original \(b_0=G(x,y)\) on the counted target sector. One can always take \(b_*=1\). On a retained macro-separated sector the inherited infrared bound allows \(b_*=\min(1,A_{\rm IR}/(1+\epsilon R))\). At every counted term RT8 gives
\[
 0\le U\le J\le r_1<cM b_*.
\]
Together with the at-most-two-target count and RT11, the unnormalized contribution of any one prefix is bounded by \(2cM b_*w_R(z_k)\). Different target-specific first-exit masks only remove terms. On the unchanged single generating record their surviving indices are all contained in the common set \(C_{k+1}^{\rm rad}\le s\lambda_R\). Its nonnegative increments imply pathwise
\(\sum_{k:C_{k+1}^{\rm rad}\le s\lambda_R}w_R(z_k)\le s\lambda_R\).
Therefore
\[
 \boxed{\quad
 0\le\mathfrak U_{{\rm TC},{\rm rad}}^\sigma
 \le\mathfrak J_{{\rm TC},{\rm rad}}^\sigma
 \le \frac{2cM b_*s\lambda_R}{V_R}
 \le2e^3cM b_*sR^{-3}\qquad(R\ge1).
 \quad}
 \tag{RT13}
\]
The last comparison is TC8a, reproduced here to specify that no H selection enters it. With \(F_R(z)=\sum_yw_R(y)G(z-y)\), reflection symmetry of the original spin kernel gives
\[
 F_R(z)=w_R(z)\sum_vw_R(v)G(v)\cosh(z\cdot v/R^2)
 \ge w_R(z)\lambda_R.
\]
Thus \(V_R\ge\lambda_R\sum_z w_R(z)^2\), and the cube
\(|z|_\infty\le\lfloor R\rfloor\) gives
\(\sum_z w_R(z)^2\ge e^{-3}R^3\).
These are spin/source identities; no spatial symmetry of the radial trace was used.

For fixed M,s the upper bound is \(O(R^{-3})\), or \(O_\epsilon(R^{-4})\) when the counted targets have fixed macro separation. It covers the entire whole-component target-complement class in this instance, including its common-charge origins. It is valid independently of whether that class has positive mass or contains a uniformly retained macro witness. It is a direct bound on linear J and U, not a reverse use of TC's Hellinger payment.

## 5. A clock-free upper bound that still retains the likelihood bound

There is a second deterministic estimate. On any actual radial history, each vertex originates at most six queries, since every query consumes a different incidence and no edge is reread. Let \(M_k^{xy}\in[0,1]\) now be any predictable mask, not necessarily a first-exit mask, supported on RT9 and on \(a_k<cM\), and with \(b_0\le b_*\). Define \(\mathfrak J_{{\rm TC},{\rm rad}}^{M}\) by RT12 with this mask on the completed original record. RT11's stronger squared weight gives pathwise
\[
 \sum_{k<\tau^{\rm rad}}\sum_{x,y}
 w_R(x)w_R(y)M_k^{xy}J_{xy,k}
 \le 2cM b_*\sum_{k<\tau^{\rm rad}}w_R(z_k)^2
 \le12cM b_*\sum_z w_R(z)^2.
\]
It follows that
\[
 \boxed{\quad
 0\le\mathfrak U_{{\rm TC},{\rm rad}}^{M}
 \le\mathfrak J_{{\rm TC},{\rm rad}}^{M}
 \le \frac{12cM b_*\sum_z w_R(z)^2}{V_R}
 \le\frac{12cM b_*}{\lambda_R}.
 \quad}
 \tag{RT14}
\]
No prospective-clock cutoff, lower likelihood barrier, retention barrier or mean lifetime is used in RT14. The upper likelihood condition is still essential to this proof and has not been removed. The Gaussian source remains full. The formula is a finite fixed-R upper estimate; it vanishes along any scale family on which \(\lambda_R\to\infty\). No separate susceptibility-divergence input is needed for RT13, which supplies the stronger explicit decay on the original RA sector.

The unrestricted current lifetime is almost surely finite by the adopted fixed-source construction, but the deterministic summable majorant above would also control the indicated nonnegative sum along any infinite edge-nonrepeating run. Thus no hidden expectation of the unweighted query count appears.

## 6. Relation to the necessary remainder and to the original problem

All local HG/EA/BT certificates and the source-feasibility weight in SFN are evaluated on the new actual radial prefixes. Their proofs use the same source ratios and RT4–7, so their valid statements retain their constants with \(l^{\rm rad}\). For example BT23 gives, on its same-H small-deficit branch and any \(0<\kappa\le1\),
\[
 \mathfrak U_{{\rm rest}_{\rm BT}\cap\{s_k<\kappa\},{\rm rad}}^\sigma
 \ge
 \frac{\sqrt{2\eta}}2[\alpha_H-(9M+2K_t)\delta_R]_+
 -(t^{-2}+\kappa^{-2})\delta_R,\qquad K_t=4t^{-3}.
 \tag{RT15}
\]
Here \(s_k=g_{H_k|C_k}(S_{1,k}\cap C_k)\), and rest means the complement of BT's once-counted geometric certificate union. No source weight is silently dropped. Subtracting the finite RT13 upper bound proves
\[
 \mathfrak U_{{\rm rest}_{\rm BT}\cap\{s_k<\kappa\}
                 \cap\{I_{\rm TC}=0\},{\rm rad}}^\sigma
 \ge
 \frac{\sqrt{2\eta}}2[\alpha_H-(9M+2K_t)\delta_R]_+
 -(t^{-2}+\kappa^{-2})\delta_R
 -\frac{2cM b_*s\lambda_R}{V_R}.
 \tag{RT16}
\]
If the larger occupation is infinite this is understood by removing a finite paid subcost, not by subtracting two infinite quantities. At \(\delta_R>0\) the earlier choice \(\kappa=\delta_R^a\), \(0<a<1/2\), retains its earlier meaning. At zero deficit keep a fixed positive \(\kappa\).

TC already removes the whole target-complement affinity class through a different valid payment, including its one-vertex version. RT16 is therefore not presented as the first way to put a positive remainder outside whole-component TC. The substantive new conclusion is the direct full linear upper estimate RT13 in one simultaneous allowed radial instance, and RT14's additional deterministic incidence estimate. It resolves this instance's remote common-origin clock obstruction without resolving the unmatched small-source occupation outside the certificates.

The physical original problem specifies the critical spin model and scaling goal, not a compulsory arbitrary enumeration of an auxiliary exploration. A theorem about \(\mu_R^{\rm rad}\) is consequently a legitimate original-model route. It does not establish any comparison of its difficulty, capture or success frequency with another permitted ordering. It does not imply a positive critical fourth-amplitude floor, all-real transfer from H, a fixed-power unique field limit, OS reconstruction, or conformal covariance.

## 7. What remains for a genuinely arbitrary fixed order

RT10 remains true for every original fixed order. What fails without radiality is the implication RT11. A spatially distant common-charge vertex can precede nearer targets; pre-query charge membership alone does not prevent it. The earlier TC query-window estimate remains valid for those original instances.

A separate elementary actual-kernel observation does not yet close that gap. On whole-component TC, \(q_1=p_2\). Under the original prefix law the two current answers are conditionally independent, so their mismatch probability is
\[
 d_k=p_1+p_2-2p_1p_2\ge|p_1-p_2|,
 \qquad J=r_1|p_2-p_1|\le r_1d_k.
 \tag{RT17}
\]
When the common origin and its other endpoint are both outside \(\{x,y\}\), an unequal answer toggles those two endpoints in \(S_1\triangle S_2\), changing its restriction to this nonbridge query component from a two-point to a four-point set. Other components' differences remain unchanged. This charges a departure, not its possible later returns. Subsequent component splits and source updates must be retained. No bound on the number of returns or its original weighted mean has been proved here. This observation is not used in RT13–16.

Thus an arbitrary-order remote-common-origin occupation is not retrospectively declared paid. Nor is the old four-distinct-mark calibration, made with a specified different permitted ordering, asserted to be a radial or uniformly macro-retained witness.

## 8. Exact reading, attribution and verification record

The new mathematics consists of the charged-target predecessor argument, its one fixed radial instantiation after the dependency audit, the direct RT13 whole-class payment, and the incidence variant RT14. Audit_scale supplied these proof steps. Root requested the audit of policy quantifiers and a separately named radial law after receiving the predecessor observation; root did not supply these derivations. Root's earlier formation contribution to TC's bounded-window extension remains credited there and is not relabelled here.

Fresh reads in this continuation: complete BT main, its full source ledger, SFN's complete 206-LF main and complete 117-LF review; complete KS; complete HR; complete ES; NS LF1–200 and200–266 (whole current file); SP LF1–165 through the entire needed deficit decomposition; critical-rooted LF1–160 through the complete rooted-record convergence proof and subsequent context; N LF1–115; HG LF1–230 and470–507; AF LF54–155; complete RA; and SL LF105–193. An initial combined SFN/review/BT output truncated: SFN's complete main was visible, the entire SFN review was then read separately, and BT missing opening/end ranges were separately supplied before finishing the whole-main read. A broad navigation search also truncated and is not counted as a complete source read.

Earlier complete reads and reviews of N/T/TV/AF/RA/HG/LB/RB/SL remain those documented in the TC and RA ledgers. They are not invented fresh readings or new independent review votes. The new audit checks how their proofs use the fixed order and reconstructs the common radial instance; it is an author dependency audit, not an independent re-review of every upstream theorem. SFN's exact checker and its reviewer's replay are read only as the review's execution report; neither was rerun or newly audited as code. No external primary paper has been freshly reopened; the critical-current ancestry remains the precisely attributed KS/critical-rooted input.

The source ledger binds each directly used local byte string and actual reading range, with cached pinned-tree matches where available. BT and TC are separately frozen local inputs; this manuscript does not claim they have been published merely because their files exist. TC v1, its source ledger and all repository files are unchanged. No mathematical program, finite enumeration, simulation, symbolic computation or checker was executed. Only text, identity and source-tree operations were used. Independent nonauthor review is required before adopting this candidate.
