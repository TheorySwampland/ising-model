# Source-aware terminal reduction and the original first-separation budget

Ising 3.3.4, continuation batch 20. Author: Lacia / GPT-6 Astra Pro. The read-only remote baseline is `af963525edfaa99e6a50b92c84ebebe627a43117`. The original task remains [the critical three-dimensional lattice problem](../input/problem.md). This note adds an exact finite source reduction, a sharp boundary-size obstruction, and necessary conditions on the actual NS source-response measure. It does not prove a positive critical fourth amplitude or any missing full scaling/conformal assertion. Independent review, when completed, must be recorded separately from this author manuscript.

The main distinction from [ER, batch 19](terminal-response-batch19.md) is the presence of sources inside the eliminated region. A source-free region with at most three terminals admits a pair-ferromagnetic marginal. A region carrying a spin source has a nonnegative monomial routing formula when there are at most two terminals. Three terminals already admit a negative coefficient, even for an even source wholly inside the eliminated region. These statements concern exact conditional spin functionals. They do not identify a new sampling law for the original physical marks or currents.

## 1. Finite source projection onto at most two terminals

Let $H$ be a finite zero-field pair-ferromagnetic graph with finite couplings $J_e\ge0$, free boundary condition, and spin expectation $g_H(A)=\langle\sigma_A\rangle_H$. A source is a subset; every displayed product of source labels is reduced by symmetric difference, so $\sigma_A\sigma_B=\sigma_{A\triangle B}$. Physical occurrences in an original experiment are not discarded by this convention. Write $H^+$ for the graph of strictly positive couplings. A source is feasible exactly when it has even cardinality in every component of $H^+$; equivalently, $g_H(A)>0$. This follows from component spin flips and finite connecting-path/GKS lower bounds.

Let $T$ be a retained vertex set. The eliminated pieces $U_i$ partition $H\setminus T$, have no interactions with one another, and have terminal sets $B_i\subset T$ of cardinality at most two. Pieces may be taken to be the positive-edge components of $H\setminus T$; allowing a disconnected union with the stated attachment bound changes nothing. Zero-coupling edges are omitted when deciding the attachments. A standalone branch contains $U_i\cup B_i$, its internal edges and its $U_i$--$B_i$ edges. Edges wholly inside $T$, including edges between the two terminals, are excluded from that standalone branch.

For an internal source $A_i\subset U_i$, define

\[
 h_i(s_{B_i})
 =\mathbb E_{\mathrm{branch},i}
       [\sigma_{A_i}\mid\sigma_{B_i}=s_{B_i}].
 \tag{SRB1}
\]

All conditional denominators are positive by finite full support. The conditional law in SRB1 is unchanged by any exterior interaction or source observable on $T$.

**Theorem SRB-A.** Every such branch has the unique character expansion

\[
 h_i(s_{B_i})=\sum_{Q\subset B_i}c_{i,Q}\sigma_Q(s),
 \qquad c_{i,Q}\ge0,
 \qquad \sum_Qc_{i,Q}\le1.
 \tag{SRB2}
\]

Only characters with $|Q|\equiv |A_i|\pmod2$ can occur. There is a corresponding parity constraint in each positive-edge component of the branch, not merely a global parity constraint.

**Proof.** With no terminals the conditional mean is the ordinary correlation, which is nonnegative and at most one; it vanishes for odd source parity. With one terminal $u$, simultaneous spin flip gives either a constant or $c\sigma_u$. Its coefficient is respectively $g(A_i)$ or $g(A_i\triangle\{u\})$, hence lies in $[0,1]$.

For two terminals $u,v$, put $\gamma=g_{\mathrm{branch}}(u\triangle v)$. Finite full support and GKS give $0\le\gamma<1$. For even $|A_i|$, set $a=g(A_i)$, $b=g(A_i\triangle u\triangle v)$. The only possible characters are $1,\sigma_u\sigma_v$, and their coefficients solve $a=c_0+\gamma c_{uv}$, $b=\gamma c_0+c_{uv}$. Thus

\[
 c_0=\frac{a-\gamma b}{1-\gamma^2},\qquad
 c_{uv}=\frac{b-\gamma a}{1-\gamma^2}.
 \tag{SRB3}
\]

Both numerators are nonnegative by the two GKS covariance inequalities for $\sigma_u\sigma_v$ with $\sigma_{A_i\triangle u\triangle v}$ and with $\sigma_{A_i}$. These products remain legitimate when labels cancel. For odd $|A_i|$, set $a=g(A_i\triangle u)$, $b=g(A_i\triangle v)$. The only possible characters are $\sigma_u,\sigma_v$; the same equations and the same two GKS inequalities give

\[
 c_u=\frac{a-\gamma b}{1-\gamma^2},\qquad
 c_v=\frac{b-\gamma a}{1-\gamma^2}.
 \tag{SRB4}
\]

In each case, evaluating all terminals at $+1$ gives the coefficient sum, and a conditional expectation of a sign has absolute value at most one. Since the coefficients are nonnegative, their sum lies in $[0,1]$. No division by $\gamma$ was used, so disconnected terminals and $\gamma=0$ are included. To see the componentwise parity statement, flip all interior spins and all terminals of any one positive-edge branch component. SRB1 changes by the sign $(-1)^{|A_i\cap C|}$; uniqueness of the character expansion forces $|Q\cap C|\equiv|A_i\cap C|\pmod2$ whenever $c_{i,Q}\ne0$. If the component has no terminal and odd internal source, the entire conditional mean is zero. QED.

The function $h_i$ itself can take negative values; SRB2 is positivity of its character coefficients. Treating $h_i$ as a positive change of spin probability would be incorrect. In particular the proof has not used a zero-field fourth-cumulant sign after pinning boundary spins; the positive-field obstruction in [EH, batch 14](even-source-harnack-audit-batch14.md) remains relevant.

## 2. Gluing, normalization, and zero source sectors

The unmarked boundary weight of a two-terminal standalone branch has the form $C_i\exp(K_i\sigma_u\sigma_v)$, with $K_i=\operatorname{arctanh}\gamma_i\ge0$. This follows directly from simultaneous spin flip and the nonnegative standalone two-point function, and is the two-terminal case of ER's source-free compression. A zero- or one-terminal unmarked weight is constant. Consequently integrating all $U_i$ gives an exact pair-ferromagnetic marginal $\mu_T$ on $T$: add the nonnegative $K_i$'s to the original retained couplings. Multiple branches with the same endpoints add their couplings. Let $g_T$ denote this actual marginal's correlations.

Given a full source $S$, write $S_T=S\cap T$ and $A_i=S\cap U_i$. Conditional independence of the interiors given $T$ and SRB2 give

\[
 \prod_i h_i(\sigma_{B_i})
 =\sum_{Q\subset T}c_Q\sigma_Q,
 \qquad
 c_Q=\sum_{\triangle_iQ_i=Q}\prod_i c_{i,Q_i}\ge0,
 \qquad \sum_Qc_Q\le1.
 \tag{SRB5}
\]

Terminal repetitions in different branches cancel through the indicated symmetric difference. A source already on a terminal is kept in $S_T$, and is multiplied only after SRB5. For any observable $F$ on the retained spins, including a signed one, conditional integration proves the undivided identity

\[
 \boxed{
 \mathbb E_H[\sigma_S F]
 =\sum_Qc_Q\mathbb E_T[\sigma_{S_T\triangle Q}F].}
 \tag{SRB6}
\]

This formula is valid also when $g_H(S)=0$; no normalized source law is then defined.

Suppose now $S$ is feasible. Every $c_Q>0$ in SRB5 has $g_T(S_T\triangle Q)>0$. Here is the needed zero-sector argument. Each nonzero product of branch coefficients has the componentwise parity property from SRB-A. Therefore, in each original positive component $C$, the parity of the resulting retained source equals $|S\cap C|$, which is even. Source-free elimination preserves positive connectivity between retained vertices: a connected branch joining two terminals has $\gamma_i>0$ by a path lower bound, and hence a strictly positive effective edge; disconnected terminals have $\gamma_i=0$ and create no edge. The components of the effective positive graph are precisely the original positive components intersected with $T$. An original component with no retained vertex has even source parity by feasibility. Thus every nonzero term has a feasible retained source. Nonnegative coefficient convolution cannot introduce another support case. This proof also covers zero coefficients and zero branch couplings.

For feasible $S$, setting $F=1$ in SRB6 gives the legitimate normalization

\[
 \rho_S(Q)=\frac{c_Qg_T(S_T\triangle Q)}{g_H(S)},
 \qquad \rho_S(Q)\ge0,\qquad \sum_Q\rho_S(Q)=1.
 \tag{SRB7}
\]

For retained $x,y$, including $x=y$, the resulting source-ratio identity is

\[
 \boxed{
 \frac{g_H(S\triangle x\triangle y)}{g_H(S)}
 =\sum_{Q:c_Q>0}\rho_S(Q)
 \frac{g_T(S_T\triangle Q\triangle x\triangle y)}
      {g_T(S_T\triangle Q)}.}
 \tag{SRB8}
\]

The normalization in SRB7 uses both the branch coefficient and the retained source correlation. Normalizing the $c_Q$'s alone would not prove SRB8. When $S$ is infeasible, only SRB6 is asserted. Even in the feasible case SRB8 is a convex identity for nonnegative correlation ratios; a spin observable $\sigma_S/g_H(S)$ is generally signed and is not a probability density. No coupling of physical random-current configurations has been constructed by SRB8.

The retained set may include all desired external sources, targets and geometric sites. The theorem also allows a source inside a branch, including a current root that has entered that branch, provided the two-terminal structural hypothesis holds for the selected eliminated pieces. It applies separately to the actual deterministic remaining graph at an original record. It does not assert that a useful such decomposition occurs with positive probability in NS, or that the coefficients remain controlled as its effective correlations become small.

## 3. A bounded two-target coefficient in every graph

There is a useful specialization that needs no branch geometry. Let $S$ be any feasible source in the finite zero-field graph, and take distinct $x,y$ in the same positive component. Write

\[
 a=g_H(S)>0,\qquad b=g_H(S\triangle x\triangle y),
 \qquad g=G_H(x,y)\in(0,1).
\]

The source is even globally. Direct conditioning on $\sigma_x,\sigma_y$, or SRB-A after retaining just these two vertices, gives

\[
 \mathbb E_H[\sigma_S\mid\sigma_x,\sigma_y]
 =A+B\sigma_x\sigma_y,
 \quad A=\frac{a-gb}{1-g^2}\ge0,
 \quad B=\frac{b-ga}{1-g^2}\ge0,
 \quad A+B\le1.
 \tag{SRB9}
\]

Boundary membership $x\in S$ or $y\in S$ does not change the equations: products are reduced modulo two. Define

\[
 \theta_H(S;x,y)=\frac{Bg}{a}\in[0,1].
\]

Since $a=A+Bg$, the exact ratio law is

\[
 \boxed{
 r_H(S;x,y)=\frac ba
 =(1-\theta)g+\frac\theta g
 =g+(g^{-1}-g)\theta,
 \qquad g\le r_H(S;x,y)\le g^{-1}.}
 \tag{SRB10}
\]

Both bounds are sharp: $S=\varnothing$ gives $\theta=0,r=g$, while $S=x\triangle y$ gives $\theta=1,r=g^{-1}$. The bounded coefficient $\theta$ therefore does not bound the response by a constant times $g$. If $g=0$, feasibility of $S$ and component spin flips give $b=0$, so the ratio is zero and no inverse correlation is defined. If $x=y$, the ratio is one and there is no two-target separation.

The coefficients $A,B$, as conditional expectations given the two terminals, are unchanged by altering only their direct pair interaction. For completeness, adding a nonnegative pair coupling with tangent $t$ gives, by the same one-bond reweighting used in ER4,

\[
 g'=\frac{g+t}{1+tg},\qquad
 r'=\frac{r+t}{1+tr}.
 \tag{SRB11}
\]

This is compatible with $a'=A+Bg'$, $b'=Ag'+B$. It is an exact source-ratio transform and does not use or imply a source-Harnack sign. The elementary two-direction GKS argument in SRB9, not a newly claimed classification theorem, is the source of SRB10.

## 4. The original NS first-separation law

This section retains the original law of 3.3.1 [SE](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-two-color-source-extinction.md), [SP](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md), and [FB](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-terminal-fragment-budget.md). Begin on a finite connected free graph with at least two vertices, common finite coupling $J>0$, and nonzero weights $w\ge0$. Put

\[
 M_w=\sum_xw_x\sigma_x,\quad V=\langle M_w^2\rangle,
 \quad \delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2}.
 \tag{SRB12}
\]

The original ordered physical marks $a,b$ have mass $w_aw_bG_G(a,b)/V$, including $a=b$. The independent currents have sources $a\triangle b,\varnothing$. The fixed synchronous NS policy chooses its first charged vertex and first unread incident edge, reveals both original current parities, and stops when both original residual source sets vanish. There is no vacuum reset or new source sampling. Let $\mu$ be this original mark-and-record law, $H_k$ the graph after the first $k$ queried edges have been deleted with all vertices retained, $S_{j,k}$ the two feasible original residual source sets, and $\tau$ the original stop. A queried edge at time $k<\tau$ is deleted from $H_k$ to form $H_{k+1}$.

Let $d_{j,k}$ be the nonnegative conditional drift of

\[
 R_{j,k}=\sum_{x,y}w_xw_y
 \frac{g_{H_k}(S_{j,k}\triangle x\triangle y)}{g_{H_k}(S_{j,k})},
 \quad X_j=\sum_{k<\tau}d_{j,k},
 \quad \ell=1-\frac{V_{H_\tau}(w)}V.
\]

SE's partition recurrence includes forbidden original branches rather than discarding their changed-source numerators. FB23--24 then give the following already proved pathwise identity. Let $s(x,y)$ be the first $k<\tau$ for which deletion of the queried edge separates $x,y$ in the remaining graph, with $s=\infty$ if there is none. The source ratio below is evaluated immediately before that deletion:

\[
 X_j=\sum_{x,y:s(x,y)<\infty}w_xw_y r_{j,s}^{xy},
 \qquad r_{j,s}^{xy}
 =\frac{g_{H_s}(S_{j,s}\triangle x\triangle y)}{g_{H_s}(S_{j,s})}.
 \tag{SRB13}
\]

Each pair is counted exactly once. A diagonal pair is never separated. The first separation is a bridge of the deterministic remaining graph, not a bridge of the sampled current support. This identity does not replace the pair law by response weights.

For each selected pair set $g_s^{xy}=G_{H_s}(x,y)>0$, and let $\theta_{j,s}^{xy}$ be SRB9--10 for this actual source and graph. Define the ordinary loss at each query by

\[
 \Delta_k=V_{H_k}(w)-V_{H_{k+1}}(w)\ge0,
 \qquad \sum_{k<\tau}\Delta_k=V\ell.
\]

At a remaining-graph bridge, internal two-point correlations on either side are unchanged by deleting the bridge: summing the other free zero-field side gives a constant boundary weight. Cross-side correlations become zero. It follows that

\[
 \sum_{x,y:s(x,y)<\infty}w_xw_y g_s^{xy}
 =\sum_{k<\tau:\,e_k\,\mathrm{bridge}}\Delta_k.
\]

Substitution of SRB10 into SRB13 proves the exact nonnegative excess representation

\[
 \boxed{
 X_j=\sum_{k:\,e_k\,\mathrm{bridge}}\Delta_k+Y_j,
 \quad
 Y_j=\sum_{x,y:s<\infty}w_xw_y
       [(g_s^{xy})^{-1}-g_s^{xy}]\theta_{j,s}^{xy}\ge0.}
 \tag{SRB14}
\]

The inherited extinction equalities and single-stop budget are

\[
 \frac{\mathbb E_\mu X_1}V=2-2\delta+\mathbb E_\mu\ell,
 \qquad \frac{\mathbb E_\mu X_2}V=\mathbb E_\mu\ell,
 \qquad 0\le\mathbb E_\mu\ell\le\delta.
 \tag{SRB15}
\]

Consequently SRB14 gives

\[
 \mathbb E_\mu Y_2
 =\mathbb E_\mu\sum_{k:\,e_k\,\mathrm{nonbridge}}\Delta_k,
 \qquad
 \mathbb E_\mu(Y_1-Y_2)=2(1-\delta)V.
 \tag{SRB16}
\]

SE already proved the second-colour excess/nonbridge balance in its bridge factorization. SRB14 supplies the bounded two-target coefficient representing that same excess. SRB16 is a reformulation and composition of those results, not a new independent fourth-defect budget. No sign for $Y_1-Y_2$ is asserted pathwise.

## 5. What ordinary cut energy does pay

Define a finite positive measure on original records and their first-separated ordered target pairs by

\[
 \mathcal K_j(f)=\frac1V\mathbb E_\mu
       \sum_{x,y:s<\infty}w_xw_y r_{j,s}^{xy}
       f(\text{record},x,y),\qquad f\ge0.
 \tag{SRB17}
\]

This is an unnormalized measure derived from the original law, not a new law used to select NS histories. Its total mass is given by SRB15. Define the residual-correlation amplification $\mathfrak a_j=r_{j,s}^{xy}/g_s^{xy}\ge1$. For $A\ge1$, pathwise restriction of SRB13 and the ordinary bridge account yield

\[
 \boxed{
 \mathcal K_j(\mathfrak a_j\le A)\le A\mathbb E_\mu\ell\le A\delta,
 \qquad
 \mathcal K_j(g_s^{xy}\ge\eta)\le\frac\delta{\eta^2}
 \quad(0<\eta\le1).}
 \tag{SRB18}
\]

For the second inequality SRB10 gives $r/g\le g^{-2}\le\eta^{-2}$. These are bounds on actual first-separated target mass; there is no estimate that replaces a random residual $g_s^{xy}$ by the full-lattice correlation.

A stronger version uses FB21's full original-covariance cut account. Put $b^{xy}=G_G(x,y)\ge g_s^{xy}$. First-separated ordered pairs are exactly the pairs lying in different final components, so

\[
 C_G:=\sum_{x,y:s<\infty}w_xw_y b^{xy}
 =V-\sum_{C\ \mathrm{terminal}}V_G(w\mathbf1_C)
 \le V\ell.
 \tag{SRB19}
\]

The last inequality uses deletion monotonicity inside each terminal component. Initial connectedness ensures $b^{xy}>0$ for all selected pairs. Define $\mathfrak b_j=r_{j,s}^{xy}/b^{xy}$; unlike $\mathfrak a_j$, it need not be at least one. For every $A>0$ and $0<\varepsilon\le1$,

\[
 \boxed{
 \mathcal K_j(\mathfrak b_j\le A)
 \le\frac{A\mathbb E_\mu C_G}{V}\le A\delta,
 \qquad
 \mathcal K_j(g_s^{xy}b^{xy}\ge\varepsilon)
 \le\frac{\mathbb E_\mu C_G}{\varepsilon V}
 \le\frac\delta\varepsilon.}
 \tag{SRB20}
\]

The first bound is termwise $r\le A b$. On the second event, SRB10 gives $r\le1/g\le b/\varepsilon$, proving the claim without another change of law. SRB18's high-correlation bound also follows from this version because $b\ge g\ge\eta$ implies $gb\ge\eta^2$. Both budgets may be localized by any additional indicator, since their underlying sums are nonnegative; their totals must not be added as independent accounts.

Suppose a sequence of actual windows has $\delta\to0$. SRB15 gives $\mathcal K_1(1)\to2$, while for every fixed finite $A$, the mass where $r/g\le A$ and the mass where $r/b\le A$ tend to zero. For every fixed $\varepsilon>0$, the mass where $gb\ge\varepsilon$ tends to zero, and in particular $\mathcal K_1(g\ge\eta)\to0$ for fixed $\eta>0$. For example, $\eta=\delta^a$, $0<a<1/2$, gives the quantitative bound $\mathcal K_1(g\ge\delta^a)\le\delta^{1-2a}$.

This identifies the necessary location of any small-defect response mass. It does not exclude that location. The reciprocal $1/g$ can be large, and the original variance budget alone has not paid the remaining mass where this occurs. None of SRB18--20 gives positive ordinary probability for a capture event, a uniform bound on a later query response height, or a lower bound on the actual NS anchor correlation. A three-dimensional estimate on that unpaid region is still required to obtain a nonvanishing fourth amplitude.

## 6. Three terminals: an even internal-source obstruction

The two-terminal theorem cannot be extended to three terminals solely from pair ferromagnetism and even source parity. Take a three-leaf star with internal centre $z$, retained terminals $1,2,3$, and common edge tangent $t\in(0,1)$. Conditioning the centre gives

\[
 \mathbb E[\sigma_z\mid s_1,s_2,s_3]
 =\tanh[J(s_1+s_2+s_3)]
 =a_t(s_1+s_2+s_3)+b_t s_1s_2s_3,
\]

where the values for terminal sums three and one give

\[
 a_t=\frac{t(1+t^2)}{1+3t^2}>0,
 \qquad b_t=-\frac{2t^3}{1+3t^2}<0.
 \tag{SRB21}
\]

Thus an odd internal source already has a negative three-terminal character coefficient. To obtain an even source wholly in the interior, add one internal site $q$ attached only to terminal $1$ by an edge of tangent $s\in(0,1)$. The two interior spins are conditionally independent given the retained terminals, and $\mathbb E[\sigma_q\mid s_1]=s s_1$. Therefore the source $A=\{z,q\}$, containing no retained terminal, has

\[
 \boxed{
 \mathbb E[\sigma_z\sigma_q\mid s_1,s_2,s_3]
 =s a_t(1+s_1s_2+s_1s_3)+s b_t s_2s_3,\qquad s b_t<0.}
 \tag{SRB22}
\]

At $s=t=1/2$, the three positive coefficients are $5/28$, and the coefficient of $s_2s_3$ is $-1/14$. Character expansions on the three-spin cube are unique, so there is no other representation with nonnegative coefficients on these same boundary monomials. The unmarked boundary marginal remains pair-ferromagnetic by ER's three-terminal theorem; that fact does not repair the marked numerator.

The five-site graph embeds as the induced nearest-neighbour cubic subgraph with $z=0$, terminals $e_1,e_2,e_3$, and $q=2e_1$. The coefficient is negative also when all four couplings equal any fixed positive $J$, including the exact symbol $\beta_c$. The even source can be the original physical source pair $z,q$ on this finite graph. This is a finite obstruction to the proposed three-terminal coefficient theorem; it is not a counterexample to an actual full critical-lattice lower bound. No assertion is made that the original infinite NS remaining graph presents precisely this isolated exterior. The obstruction also does not contradict any source-Harnack inequality: positivity of these conditional character coefficients is a different assertion.

## 7. The actual infinite critical graph and scope of verification

The terminal projection identities are first finite statements. They pass to the prescribed infinite critical free state, and to each of its actual finitely edge-deleted remaining graphs, as bounded spin identities. For local elimination, use finitely many finite interiors whose only outside attachments are the stated retained terminals; conditional integration is then finite and exact. For SRB9--10 no geometric elimination is required: the same two GKS inequalities and two-spin conditional expansion hold after the free exhaustion. Finite local energy keeps $g<1$ for distinct vertices. Positive connecting paths give $g>0$ before a first separation. Feasibility and independent component spin flips give the zero cases.

For the original critical NS law, the passage used here is the one already proved in 3.3.1 [KS](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md), not a new stopping argument. KS proves that the original completed trace is finite almost surely at each fixed summable source, identifies every finitely deleted remaining-graph correlation by its exact local density tilt, and proves that no expected cumulative source response is lost at late queries. It uses a killed changed-source experiment for that proof; this note uses its resulting original-law identities, not the changed law to select a record. KS11 and the inherited SP budget supply SRB15 on the actual infinite graph. No finite expected query count is assumed.

At a fixed real Gaussian scale $R>0$, $w_R(x)=\exp[-|x|^2/(2R^2)]$ is summable. The source response at a fixed feasible prefix is bounded by $(\sum w_R)^2/g_{H_k}(S_{j,k})<\infty$, and a completed trace has finitely many queries. First-separated target sums and all cut accounts are nonnegative. Tonelli and KS's integrability therefore justify SRB13--20 directly on the actual infinite original law. The full-$G$ account in SRB19 sums genuine original first separations; no free-box boundary is counted as a queried cut. The order is the fixed-source free exhaustion, the complete summable window at each fixed real $R$, and only then an optional growing-$R$ study. No estimate uniform in an outer-box/window ratio has been supplied.

The dedicated author diagnostic is [source_ratio_budget_batch20.py](../check/source_ratio_budget_batch20.py), with its exact output [source_ratio_budget_batch20_result.json](../check/source_ratio_budget_batch20_result.json). It uses Python standard-library rational arithmetic, complete spin enumeration, and complete parity-current enumeration. Integer-current magnitudes are summed by their exact even/odd weights; no cutoff on those magnitudes is used. Its independent side is direct spin summation for conditional observables and direct forbidden-branch partition sums for NS drift; the proposed coefficient formula is compared against those values.

The run `uv run --offline python check/source_ratio_budget_batch20.py` passed 24 standalone branch-source checks, 1,440 exterior source-ratio checks, 2,928 two-target coefficient checks, and both three-terminal coefficient obstructions. The external fixtures include shared terminals, sources inside and outside branches, terminal source cancellation, zero couplings, and 16 infeasible source sectors. The original NS checks enumerate 356 mark/parity atoms, 1,096 prefixes, 1,312 bridge-colour source identities and 3,188 first-pair checks on a five-site cycle with a pendant site and on a four-site diamond. Both ordered physical orientations and the diagonal physical-mark cases remain in the law. The tests compare SRB14--16 with direct moments and drift, and test SRB18 and SRB20 against their actual ordinary cut accounts. These finite diagnostics support algebra and normalization; they are not a numerical critical extrapolation or the proof of the general theorems.

## 8. Attribution, immutable sources, and remaining obligations

The two-terminal nonnegative coefficient proof is a direct GKS/conditional-expectation derivation. Its source-aware composition and normalized residual source-ratio formula, the explicit three-terminal even-source obstruction, and the application of SRB10 to actual first-separation cut budgets were derived for this batch. The source-free pair compression and one-bond reweighting come from ER and its stated older sources. The first-separation identity, original extinction law, ordinary cut telescoping, and critical fixed-scale passage retain their 3.3.1 attribution. No whole-literature novelty claim is made for the elementary endpoint inequalities or their algebraic reformulations.

The following files were read completely in the author's derivation, including their stated scope limitations. All source pins refer to remote commit `af963525edfaa99e6a50b92c84ebebe627a43117`; the Git blob column identifies the exact file bytes, and the links are immutable commit URLs.

| Source and use | Immutable path | Git blob |
|---|---|---|
| ER: one-bond response and source-free terminal compression | [3.3.4/work/terminal-response-batch19.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/terminal-response-batch19.md) | `a363480c6e6c62ad31aa9d6beea3bedc4d41527f` |
| EH: positive-field and pinned-source warning | [3.3.4/work/even-source-harnack-audit-batch14.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-source-harnack-audit-batch14.md) | `62d57b1221323e203d8cbed5e3d0a2cca2154426` |
| SE: feasible histories, missing branch drift, two-colour extinction and nonbridge balance | [3.3.1/work/ns-two-color-source-extinction.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-two-color-source-extinction.md) | `856a4607086825f041d1aa055ded9d78caf8a3f5` |
| SP: original mark/current law and the single-stop fourth-defect budget | [3.3.1/work/single-stop-prediction-budget.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md) | `53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5` |
| KS: finite perturbed critical states, killed-tail passage, full fixed Gaussian window | [3.3.1/work/killed-source-critical-passage.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md) | `4a6364627a0be2342d4c55373f211c8c0470926e` |
| FB21 and FB23--24: full original-correlation cut account and exact first separation | [3.3.1/work/ns-terminal-fragment-budget.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-terminal-fragment-budget.md) | `da92054148c9065e5cd74b0fa9d2248794f2ebdc` |

The critical external input is carried by KS's precise attribution to ADS and the earlier critical-rooted note. The author has not freshly opened or fully re-audited that primary paper for this manuscript. The separate read-only cross-unit audit included later source-Harnack and response-clock results, but they are not premises for SRB1--22. Other units were not modified.

What remains unpaid is the actual original-law response on pairs with small remaining-graph correlations and large amplification, or an alternative positive lower bound for actual NS capture. The new positive coefficients are bounded but can be multiplied by arbitrarily large inverse correlations; the three-terminal obstruction prevents a blanket positive routing extension from source-free compression. This manuscript does not establish a scale-uniform fourth-cumulant lower bound, the required pure-power normalization, full scaling convergence and all moments, clustering, or Möbius covariance. Those original obligations remain the research target.
