# A terminal-graph information obstruction for the hidden-source transfer

2026-10-08 UTC. Ising 3.3.1 continuation, contributor peer_audit_b. Author candidate for a complete nonauthor review. All repository and peer files remain read-only. This note proves neither a positive critical fourth amplitude nor any original O1–O5 conclusion.

The first result is a quantitative obstruction to lifting the bounded allocation-source information of Ising 3.3.6 to the original NS terminal graph. It uses the previously retained fixed-coupling path calibration, but its conclusion is a new marginal relative-entropy lower bound: the gap persists after all source labels and all current parity answers are forgotten. The second result is an exact six-query cubic witness against a proposed deterministic whole-component containment step. It does not refute an averaged query-clock theorem.

## 1. The two original-record measures

Let the finite free graph be the path on vertices \(0,\ldots,N\), \(N\ge1\), with one fixed coupling \(J>0\) and
\[
t=\tanh J\in(0,1),\qquad
w_i=\exp[-i^2/(2N^2)],\qquad n=N+1,\qquad
\chi_t=\frac{1+t}{1-t}.
\tag{BI1}
\]
Thus \(e^{-1/2}\le w_i\le1\). Use the original NS source-pair law and unchanged synchronous query rule of SE/SP:

The estimates BI6–BI21 below in fact require only the displayed two-sided bound \(e^{-1/2}\le w_i\le1\), not the specific Gaussian formula. The main family remains BI1. An author finite diagnostic may therefore use \(w_i=1\) as an explicitly different calibration within the same bounded-weight statement.
\[
\pi_N(a,b)=\frac{w_aw_b t^{|a-b|}}{V_N},
\qquad V_N=E M_w^2.
\tag{BI2}
\]
After this ordered physical pair is sampled, take one current with sources \(a\triangle b\) and one independent vacuum current, at the same fixed \(J\). Every repeated physical pair remains. Let \(\mu_N\) be the complete original stopped-record law, \(\beta\) its completed record, \(F_\beta\) its queried edge set, and \(H_\beta=G_N\setminus F_\beta\) its actual terminal graph.

With the original first-color extinction increments define
\[
A_N(\beta)=\frac1{V_N}\sum_{k<\tau}\mathcal L_{1,k}(\beta),
\qquad
l_N=E_{\mu_N}\left(1-\frac{V_{H_\beta}(w)}{V_N}\right).
\tag{BI3}
\]
SE7–SE8 give
\[
m_N:=E_{\mu_N}A_N=2-2\delta_N+l_N,\quad
0\le l_N\le\delta_N,\quad m_N\le2,
\quad
\delta_N=-\kappa_4(M_w)/(2V_N^2).
\tag{BI4}
\]
For all sufficiently large \(N\), \(m_N>0\), and the response-selected completed-record marginal is
\[
d\widehat\mu_N(\beta)=\frac{A_N(\beta)}{m_N}\,d\mu_N(\beta).
\tag{BI5}
\]
It is exactly the marginal of the original measure on completed records and a distinguished query with weight \(\mathcal L_{1,k}/(V_Nm_N)\). The terminal graph is evaluated on the completed ORIGINAL record. It is not the graph after the forbidden parity answer in the changed-source killed experiment.

Write \(P_N=\operatorname{Law}_{\mu_N}(H_\beta)\) and \(Q_N=\operatorname{Law}_{\widehat\mu_N}(H_\beta)\). Then \(Q_N\ll P_N\). All entropies use natural logarithms.

## 2. A positive selected mass on exponentially rare terminal graphs

The elementary covariance bounds are
\[
e^{-1}n\le V_N\le\chi_t n.
\tag{BI6}
\]
The lower bound keeps the covariance diagonal, and the upper bound sums the fixed-\(t\) correlation row.

Let
\[
L_N=\{0,\ldots,\lfloor N/4\rfloor\},\qquad
R_N=\{\lceil3N/4\rceil,\ldots,N\},
\]
and let \(E_N\) be the event that one original physical mark lies in \(L_N\) and the other in \(R_N\), retaining both ordered orientations. Then \(|L_N|,|R_N|\ge n/4\), and every such pair has distance at least \(N/2\). Consequently
\[
\mu_N(E_N)\le e\,n\,t^{N/2}.
\tag{BI7}
\]

For each fixed distinct \(a,b\), the original finite-horizon response martingale gives
\[
E_{\mu_N}[A_N\mid a,b]
=
\frac{E(\sigma_a\sigma_bM_w^2)}
     {V_NG(a,b)}
-
E_{\mu_N}\left[\frac{V_{H_\beta}(w)}{V_N}\,\middle|\,a,b\right].
\tag{BI8}
\]
The second term is at most one. Every term in the first numerator is nonnegative by GKS; the two ordered target pairs \((x,y)=(a,b),(b,a)\) contribute exactly \(2w_aw_b\), because their spin product is one. Therefore
\[
E_{\mu_N}[A_N\mid a,b]\ge
\frac{2w_aw_b}{V_NG(a,b)}-1.
\tag{BI9}
\]
Multiplying by the ORIGINAL pair density BI2 and summing only \(E_N\) yields
\[
\begin{aligned}
E_{\mu_N}[A_N;E_N]
&\ge\frac2{V_N^2}
\sum_{(a,b)\in E_N}w_a^2w_b^2-\mu_N(E_N)\\
&\ge \frac{e^{-2}}{4\chi_t^2}-e\,n\,t^{N/2}.
\end{aligned}
\tag{BI10}
\]
No changed-source probability, collision conditioning, or lower bound on one rare endpoint probability is inserted.

Set
\[
c_{0,t}=\frac{e^{-2}}{4\chi_t^2},
\qquad c_t=\frac{c_{0,t}}4=\frac{e^{-2}}{16\chi_t^2}.
\tag{BI11}
\]
Choose \(N\) large enough that \(e\,n\,t^{N/2}\le c_{0,t}/2\). Equations BI4–BI5 then give
\[
\widehat\mu_N(E_N)\ge c_t.
\tag{BI12}
\]

On a tree the first current's odd support is the unique path between its physical marks, and the vacuum odd support is empty. In this original synchronous NS rule every internal edge of that path is queried. Any queried edge outside it is one of the at most two outward endpoint edges: an even answer creates no new charge outside the marked interval. Thus, for distinct marks,
\[
|a-b|\le |F_\beta|\le |a-b|+2.
\tag{BI13}
\]
For a repeated mark the algorithm stops at time zero and \(F_\beta=\varnothing\). BI13 is valid with its harmless upper bound in that case as well. This is the same original path geometry used in SE §8.1, with no reliance on integer-current magnitudes.

Define the event of the terminal graph alone
\[
\mathcal E_N=\{H:|E(G_N)\setminus E(H)|\ge N/2\}.
\tag{BI14}
\]
By BI12–BI13,
\[
Q_N(\mathcal E_N)\ge c_t,\qquad
P_N(\mathcal E_N)\le e\,n\,t^{N/2-2}
\quad(N\ge4).
\tag{BI15}
\]
The probability upper bound follows by summing the original pair law over \(|a-b|\ge N/2-2\); the number of ordered pairs is at most \(n^2\), and BI6 supplies the denominator.

This is already a statement after forgetting every physical mark and every parity answer. The terminal residual graph retains the rare-event information. Retaining the completed total-parity trace would also recover the unordered pair from its boundary, but that stronger observation is unnecessary.

## 3. Quantitative information separation

For probabilities \(Q\ll P\) and any event of masses \(q,p\), binary data processing and the elementary binary entropy bound give
\[
D(Q\Vert P)\ge
q\log(1/p)-\log2.
\tag{BI16}
\]
Using BI15, once its displayed upper bound on \(P_N(\mathcal E_N)\) is below one, proves
\[
\boxed{
D(Q_N\Vert P_N)
\ge c_t\left[
\left(\frac N2-2\right)\log(1/t)-\log(e n)
\right]-\log2.
}
\tag{BI17}
\]
In particular the terminal-graph divergence grows at least linearly in \(N\).

There are analogous quantitative failures of every fixed \(L^r\) density budget, \(r>1\). For \(L_N^{\rm term}=dQ_N/dP_N\), conditional Jensen on \(\mathcal E_N\) yields
\[
\boxed{
E_{P_N}(L_N^{\rm term})^r
\ge
\frac{c_t^r}
{[e n\,t^{N/2-2}]^{r-1}}.
}
\tag{BI18}
\]
In particular
\[
\chi^2(Q_N\Vert P_N)
\ge \frac{c_t^2}{e n}\,t^{-N/2+2}-1.
\tag{BI19}
\]
These are lower bounds, not claimed asymptotic equalities or optimized constants. The density family is not uniformly integrable: the events \(\mathcal E_N\) have \(P_N\)-mass tending to zero and \(Q_N\)-mass at least \(c_t\).

The same path family has vanishing original deficit, not a positive-deficit limitation. The exact sorted four-point identity
\[
-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
=2t^{(b-a)+2(c-b)+(d-c)}
\quad(a\le b\le c\le d)
\]
retains repetitions. Sorting costs at most \(24\), and summing the three gaps gives the already retained SE23 bound
\[
\delta_N\le
\frac{24e^2}{(1-t)^2(1-t^2)(N+1)}.
\tag{BI20}
\]
SE22 also gives, for the actual original active capture,
\[
q_\beta\le \frac{2e\chi_t^2}{N+1}
\quad\text{on every original record}.
\tag{BI21}
\]
Hence both its ordinary mean and its response-selected mean tend to zero. The positive response mass is not an active-energy witness.

The family is one-dimensional, with a changing finite path domain and the bounded Gaussian-shaped restriction BI1. It is not the full critical \(\mathbb Z^3\) Gaussian source and does not refute a three-dimensional estimate using that additional geometry. Its purpose is to exclude a graph-uniform information lift from the stated source ceilings.

## 4. Why the physical coloring ceiling does not pay this divergence

Use exactly the physical source of Ising 3.3.6 on each same finite path and same \(w\). Let \(X,Y\) be independent replica smearings, \(C=EX^2=V_N\), \(P=(X+Y)/2\), \(Q=(X-Y)/2\), and let \(\nu_N\) be the original two-replica allocation law. Its source densities are
\[
f=\frac{2E(P^2\mid\eta)}C,\qquad
g=\frac{2E(Q^2\mid\eta)}C,\qquad
b=\frac{f+g}{2}.
\tag{BI22}
\]
The symbol \(b\) here is that peer's common even density \(m\); it is renamed only to avoid confusion with the total response \(m_N\).

The peer's finite conditional-Jensen/Wick proof gives, on exactly these graphs,
\[
D(f\nu_N\Vert\nu_N)\le\log(3-\delta_N),\quad
E_{\nu_N}f^r\le(2r-1)!!\quad(r\in\mathbb N),
\tag{BI23}
\]
\[
D(b\nu_N\Vert\nu_N)\le\log(2-\delta_N),\quad
E_{\nu_N}b^r\le r!\quad(r\in\mathbb N).
\tag{BI24}
\]

Here is the finite derivation of the ceilings actually used. In the original two-replica law,
\[
f=E\left[\frac{(X+Y)^2}{2V_N}\,\middle|\,\eta\right],
\qquad
b=E\left[\frac{X^2+Y^2}{2V_N}\,\middle|\,\eta\right].
\]
Conditional Jensen and replica independence give
\[
E_{\nu_N}f^2\le
\frac{2EX^4+6V_N^2}{4V_N^2}=3-\delta_N,
\qquad
E_{\nu_N}b^2\le
\frac{2EX^4+2V_N^2}{4V_N^2}=2-\delta_N.
\]
For any mean-one nonnegative density \(h\), Jensen under \(h\nu_N\) gives
\(D(h\nu_N\Vert\nu_N)=E_{h\nu_N}\log h
\le\log E_{\nu_N}h^2\); zero-density terms use the usual zero convention.
This proves the two entropy bounds without a current-coupling or critical-limit premise. The higher \(f\) moments use the existing positive-smearing raw Wick hierarchy on the disjoint union of the two original replica graphs. For \(b\), expand the \(r\)-th power and use independence plus the same hierarchy:
\[
E_{\nu_N}b^r
\le 2^{-r}\sum_{j=0}^r{r\choose j}
(2j-1)!!(2r-2j-1)!!=r!,
\]
with \((-1)!!=1\). This is the already credited repeated-label Wick input, not a new assertion about alternating higher Ursell signs.

For orientation, the peer's finite current theorem identifies fair coloring of complete original sourced-plus-vacuum components with density \(b\), and fixing the marked component sign with \(f\) or \(g\). That finite coupling is credited there to Hansen–Jiang–Klausen. The obstruction BI17–BI24 uses only the finite physical densities and the elementary ceilings just derived; it does not import the peer's whole critical source coupling as a theorem.

BI17–BI24 prove that these uniformly bounded physical source informations, even together with all their displayed likelihood-moment ceilings and \(\delta_N\to0\), do not bound the relative entropy or any \(L^r\) density norm of the response-selected ORIGINAL terminal graph.

There is no contradiction with data processing. The peer's observable is a component coloring after current counts and source marks are hidden. The NS terminal graph is determined by those hidden parities and by the original nominal-source rule. No common Markov channel sending both coloring laws to \(Q_N,P_N\) has been proved; BI17 rules out any such graph-uniform channel compatible with the stated laws. A hypothetical common coupling would have to pay the conditional term in
\[
D(P_{\eta,H}\Vert Q_{\eta,H})
=
D(P_\eta\Vert Q_\eta)
+
E_{P_\eta}D(P_{H\mid\eta}\Vert Q_{H\mid\eta}).
\tag{BI25}
\]
The coloring marginal controls only the first term.

The killed-current identity has a further exact support issue. Its last parity answer is originally infeasible, so a killed transcript INCLUDING that answer has zero probability under the original nominal-source experiment. P24 HR5 compares predictable functions at the feasible prefix BEFORE that answer. It does not turn the completed changed-current graph into \(H_\beta\) under BI5. A post-query or final-graph score needs the original conditional completion kernel; replacing it by the changed-source completion is an additional change of law.

For reference, an actual bounded entropy lift would be sufficient to transfer the existing ordinary terminal-accessibility upper budget. If \(0\le Z\le1\), \(E_PZ^2\le d\), \(0<d<1\), and \(D(Q\Vert P)\le K\), then for any \(u^2>d\),
\[
E_Q Z\le u+\frac{K+\log2}{\log(u^2/d)}.
\tag{BI26}
\]
Indeed \(P(Z>u)\le d/u^2\), and BI16 bounds \(Q(Z>u)\). With \(u=d^{1/4}\), the right side tends to zero for fixed \(K\). Applying this to FB9c would require the entropy of the ORIGINAL response-selected terminal record, with \(d=\delta/t^2\). BI23–BI24 are not that hypothesis. This observation supplies no positive selected accessibility and no new critical amplitude.

If \(d=0\), then \(Z=0\) \(P\)-almost surely and also \(Q\)-almost surely by absolute continuity, so \(E_QZ=0\); the logarithmic formula is unnecessary.

## 5. A six-query cubic witness against whole-component containment

Here the coupling is exactly \(J=\beta_c\), on genuine finite free cubic boxes and then at the fixed-source critical passage. Choose
\[
a=(0,0,0),\quad x=(1,0,0),\quad
b=(10,0,0),\quad y=(11,0,0).
\tag{BI27}
\]
The four physical marks are distinct. Consider the first-color changed-source law with boundaries \((a\triangle b\triangle x\triangle y,\varnothing)\), retaining the original nominal initial sources \((a\triangle b,\varnothing)\).

Choose any finite connected tree \(\mathcal T_a\) rooted at \(a\), disjoint from \(x,b,y\) and their chosen separate decoration. On color 1 put count one on \(ax\), count two on every edge of \(\mathcal T_a\), and zero on all other edges touching the resulting component \(C_a=V(\mathcal T_a)\cup\{x\}\). Likewise put count one on \(by\), count two on an arbitrary finite tree \(\mathcal T_b\) rooted at \(b\), disjoint from \(C_a\cup\{x,y\}\), and zero on all other edges touching \(C_b=V(\mathcal T_b)\cup\{y\}\). On color 2 put zero on all edges touching either component. Outside \(C_a\cup C_b\), both currents are arbitrary vacua. Thus \(C_a,C_b\) are exactly two disjoint complete positive components, with canonical physical pairs \((a,x)\) and \((b,y)\). They are in the actual \(B_1\) alternative-pairing sector.

Use a preassigned vertex order choosing \(a\) before \(b\), and \(x\) before \(b\) after the first query; use an incident-edge order choosing \(ax\) first at \(a\). The first query returns parity \((1,0)\), and the ORIGINAL nominal sources become \((x\triangle b,\varnothing)\). The next five queries are precisely the five still-unread edges incident to \(x\). They all return \((0,0)\). Before the last one is deleted, the ambient cubic graph remains connected; hence every preceding original nominal source remains feasible. On deleting the last one, \(x\) becomes isolated, and the even answer makes the original source \(x\triangle b\) infeasible for the first time. Therefore
\[
\boxed{\kappa=6,\qquad
H_{\rm kill}=\mathbb Z^3\setminus\{e:e\ni x\},\qquad
U_{\rm finite}=\{x\}.}
\tag{BI28}
\]
The finite-box version has the same isolated vertex and one connected remaining box, once the box is large enough. The expression for \(H_{\rm kill}\) concerns the original ambient graph after the six queried edge deletions, not the support of the actual currents.

But the complete pre-query component \(C_a\) of this changed-source sample contains \(x\) and also \(a\) and its arbitrary decoration, all on the other residual component. It therefore straddles the cut. The component \(C_b\) lies entirely on the other side and can also be arbitrarily large. Neither full component lies inside the finite child. Querying and deleting the earlier positive edge \(ax\) is exactly what invalidates the proposed containment.

Every such specified component event has positive weight in the critical free-current law. One direct fixed-volume bound verifies that this is not a zero-probability formal configuration. In this section define explicitly the INTEGER-current partition
\[
Z_A^{\rm int}(H)=
\sum_{\partial n=A}\prod_{e\in E(H)}
\frac{\beta_c^{n_e}}{n_e!}.
\]
It differs from SE's parity partition \(\mathcal Z_A\); the hyperbolic factors are not discarded in the following calculation.
Let \(C=C_a\cup C_b\), let \(M\) be the finite number of original edges touching \(C\), and let \(W_{\rm int}>0\) be the product of the specified integer-current weights on those edges. In a containing free box \(\Lambda\), its conditional fixed-four-source probability equals
\[
W_{\rm int}
\frac{Z_0^{\rm int}(\Lambda\setminus C)^2}
{Z_{a\triangle b\triangle x\triangle y}^{\rm int}(\Lambda)
 Z_0^{\rm int}(\Lambda)}.
\tag{BI29}
\]
The sources are already exhausted inside \(C\). Since \(g_\Lambda(A)\le1\), the source partition in the denominator is at most \(Z_0^{\rm int}(\Lambda)\). Integrating the finitely many spins in \(C\) in the normalized spin partition gives
\(Z_0^{\rm int}(\Lambda)/Z_0^{\rm int}(\Lambda\setminus C)\le e^{\beta_c M}\).
Consequently BI29 is at least
\[
W_{\rm int}e^{-2\beta_c M}>0,
\tag{BI30}
\]
uniformly in the outer box. The event specifies finitely many edge counts and is compatible with every exterior vacuum. The already adopted fixed-source critical current passage therefore retains its positive probability. The full Gaussian source at each fixed real scale assigns positive weight to this four-mark tuple as well.

Both decorations can be chosen with arbitrarily large Gaussian source mass by taking a correspondingly larger source radius. The probability in BI30 may be extremely small and is not bounded uniformly over decorations or source scale. Thus the example refutes the deterministic inference
“at first killing, one complete marked component is contained in the finite child, so its mass is bounded by \(C\kappa^{3/2}\).”
It does NOT disprove the proposed averaged \(\Theta^{2/3}\) lower-tail clock estimate, does not meet a four-macroscopically-separated-marks condition, and does not preclude a different trimmed-component theorem with its own source law and lower-mass input.

## 6. Author finite diagnostic

The new scratch script p25_terminal_graph_check.py was executed once by the author with uv run --offline python; its captured result is p25-terminal-graph-check.json. It is a targeted finite diagnostic, not an inherited checker rerun, nonauthor review, or critical-scale experiment.

The path calibration uses the explicitly DIFFERENT uniform source \(w_i=1\), exact \(t=1/5\), and \(N=4,8,16,24\). These weights satisfy the bounded-weight generalization in §1. Natural vertex order with right-before-left incident edges makes the actual original parity trace exactly the interval \([\min(a,b),\max(a,b))\); all ordered pairs and all repeated marks remain.

Every probability, source moment, response, bridge sum and terminal-graph pushforward was computed with Fraction arithmetic. The initial inserted response was computed from the independent-bond algebra with means \(1/t\) inside the source interval and \(t\) outside, using \(h_i=m_{i-1}(1+h_{i-1})\) and \(R=n+2\sum_i h_i\). A separate sum of the actual bridge formulas verified \(\sum\mathcal L_1=R-V_H\) and \(\sum\mathcal L_2=V-V_H\) for every ordered pair. The direct sorted four-spin expansion independently verified both \(EX^4\) and \(3V^2-EX^4\), including every repeated tuple. The exact terminal pushforward was normalized under both measures, checked against \(m=2-2\delta+l\), and tested against the rare-event and density inequalities. Only evaluations of transcendental constants and logarithms, their diagnostic comparisons, and the displayed decimal summaries use floating arithmetic. The executed script and JSON retain their original shorter metadata wording; no raw execution artifact was retrospectively edited.

| \(N\) | Original \(\delta_N\) | \(P_N(\mathcal E_N)\) | \(Q_N(\mathcal E_N)\) | \(D(Q_N\Vert P_N)\), nats |
| --- | --- | --- | --- | --- |
| 4 | 0.3415256511 | 0.04002792646 | 0.6548940464 | 2.278690107 |
| 8 | 0.2013857773 | 0.001475752973 | 0.4386130228 | 3.820205356 |
| 16 | 0.1097068256 | 0.000002251256314 | 0.3364313904 | 7.466395929 |
| 24 | 0.07529445562 | 0.000000003540610170 | 0.3057647041 | 11.368520586 |

Across these four fixtures, the exact check covered 1,020 ordered pairs, 481,332 ordered four-tuples, 7,112 actual bridge locations, and 486 terminal-graph atoms. The JSON retains every exact pushforward atom rather than only these summaries. All assertions passed on the first execution.

The same execution included one finite cubic-box support/BFS fixture with the two count-one source edges and two length-three count-two decorations. It verified the four-source boundary, disjoint complete components, original feasibility before each query, actual changed-source feasibility throughout, first killing at query six, the singleton child, and the straddling component. It did not approximate \(\beta_c\), simulate current probabilities, or test the critical positive-cylinder passage. That last passage remains the analytic argument BI29–BI30.

## 7. Source and execution boundary

Direct fixed-ref peer reading used remote main af963525edfaa99e6a50b92c84ebebe627a43117:

- Ising 3.3.6, work/query-bridge.md, blob a80f73033dfcb39047a21e33364d5980e2d33ef0: complete physical source derivation and critical factorization read.
- Ising 3.3.6, work/current-color-source.md, blob bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8: finite source coupling, information bound and critical-output scope read.
- Ising 3.3.5, work/source-extinction-pairing-separation.md, blob 4a1be4ba84f75a622f75e97221bc2bc19768674a: complete same-law alternative-pairing decomposition read.

Own local files were supplied by root as hash-verified materializations of that remote snapshot. The mathematical reading here comprises SE definitions and exact response budget, its already read path calculation; P24 HR's first-kill and component-transport result; P24 FB in full; and SP through the exact original deficit decomposition and padding setup. The path law, path capture bound and deficit estimate are credited to SE; the new conclusion is the explicit positive selected mass on rare TERMINAL GRAPH events and resulting BI17–BI19, not a new ratio obstruction.

The contributor derived the entropy projection and six-query witness. Root proposed the candidate whole-component clock inference and requested its audit; its rejection is kept as a failure record. The one targeted author finite execution is disclosed in §6. No external paper or external primary ancestor was newly audited in this task, no peer result was edited, no Git operation or remote publication was performed, and no nonauthor review has yet been counted at this author freeze.

