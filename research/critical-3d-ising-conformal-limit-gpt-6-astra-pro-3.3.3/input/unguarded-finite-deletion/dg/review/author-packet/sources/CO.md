# Compensated occupation for cores erased at certified roots

Ising 3.3.3; author /root/foundation_audit; 2026-10-09 UTC. New author manuscript requiring a separate complete nonauthor review. All previous freezes and repository objects remain unchanged.

CP removes off-core queries from a reciprocal compensator, but their original first-color kernels are not the Bernoulli kernels in KR. A concrete restriction on when an attachment may be erased resolves that geometric problem. If its attachment vertex has already been reached through positive edges queried inside the retained core, exterior excursions cannot create an uncertified core entry. The original two-color law, projected sources and common erasure killing are retained. This gives a full-lifetime bound and a late-clock tail for CP's core-compensated occupation, and a discounted TV bound without a deterministic clock budget. It does not remove the remaining core discount or pay the original unweighted history.

## 1. Original laws and a measurable erasure rule

First let G be a finite connected loopless free zero-field ferromagnetic graph of degree at most an integer Δ≥1, with one finite coupling J>0 and t=tanh J∈(0,1). Parallel edges, if present, count separately in the degree. Take nonzero w≥0 and retain every source coefficient after edge deletion. Write
\[
W=\sum_z w_z,\quad X_w=\sum_z w_z\sigma_z,\quad
V=E_GX_w^2,\quad F_z=E_G[\sigma_zX_w],\quad
\pi_{ab}=w_aw_bG_G(a,b)/V,
\quad c=3-2\delta,\quad \alpha=W^2/V.
\tag{CO1}
\]
Under P the generating pair and the indexing pair have law π_abπ_xy, and the two currents have boundaries (a△b,0). Under Q their four-mark prior is w_aw_bw_xw_y g_G(a△b△x△y)/(cV²), the first current boundary is a△b△x△y, and the second is vacuum. Both follow the same **nominal** (a△b,0) NS rule. T is nominal completion or the prefix before the next edge deletion would separate x,y. That separating answer is not observed. Physical repetitions are retained; only source boundaries use symmetric difference.

Use CP's actual, nested, target-retaining core B_k and start with B_0=G. A query is internal if its edge lies in B_k immediately before its answer; put I_k=1 for that event. The core contains both x,y. Its actual target component consists of the core plus genuine one-vertex attachments; other components are exterior. Exterior queries leave B fixed. Internal queries delete their edge, retain the component containing both targets, and may then erase finitely many additional genuine one-vertex attachments. The actual graph and both nominal source boundaries always receive their original updates.

Define a historical edge set and a rooted certificate:
\[
E_k^{\rm int,+}
=\{e_j:j<k\wedge T,\ I_j=1,\
            \eta_{1,j}=1\ \hbox{or}\ \eta_{2,j}=1\},
\qquad
\mathcal R_k=C_{E_k^{\rm int,+}}(a)\cup C_{E_k^{\rm int,+}}(b).
\tag{CO2}
\]
Singleton roots a,b are retained. The graph in CO2 lives on the original vertices and retains these already queried edges for this historical certificate; it is not the remaining graph. In particular an edge stays in CO2 even after one of its endpoints leaves B. Positive edges from exterior queries are not added to this certificate.

Impose the following rule, in addition to CP's conditions:

**An optional one-vertex attachment may be erased only if its attachment vertex belongs to \(\mathcal R_{k+1}\), computed after the current internal answer and before that erasure.** Entire target-free components detached by an internal bridge may be discarded without this certificate, because they have no remaining edge to the core.

The rule is a restriction on an actual finite recorded history, not an assumption about its mean cost or a new conditional probability law. Erasure may depend on both observed bits and on the targets, but is selected by the same deterministic rule under P and Q. It reveals no unread bit. The trivial rule of no optional erasures is allowed. Another explicit allowed action is to erase any valid target-free one-vertex piece attached at the current internal query origin, provided that vertex is retained: the proof below shows the origin is already certified. Arbitrarily many internal sources may remain. No empty-source, two-source, matched-color or source-size restriction is imposed on an erased piece.

## 2. The CP potentials, with every erasure factor retained

Let A_k be the nominal first source projected onto B_k by the actual parity rule, and set
\[
s_k=g_{B_k}(A_k),\qquad
s'_k=g_{B_k}(A_k\triangle x\triangle y),\qquad
b_0=G_G(x,y).
\]
These finite-source correlations are positive. CP proves that the same exterior source factor multiplies s and s', hence the genuine global likelihood is Z_k=s'_k/(cb_0s_k). Its core compensator and reciprocal processes are
\[
C^B_k=\sum_{\substack{j<k\wedge T\\I_j=1,\ e_j\ {\rm nonbridge}}}
\log\frac{1+t}{1+tG_{B_j-e_j}(u_j,v_j)},
\quad
L_k=e^{-C^B_k}/s_k,\quad
L'_k=cb_0e^{-C^B_k}/s'_k.
\tag{CO3}
\]
They are held after T. We use CP9–10 exactly:
\[
L_k\,dP|_{\mathcal F_k}=L'_k\,dQ|_{\mathcal F_k},
\qquad Z_kL'_k=L_k,\qquad
E_PL_0=E_QL'_0=\alpha.
\tag{CO4}
\]
B_0=G is the reason for the exact initial α. After division by α the reference marks have law (w_a/W)(w_b/W)π_xy. This is an auxiliary initial law, not a redefinition of P or Q.

For clarity the needed reference transitions are recalled with their normalization. On an internal nonbridge, set D=B−e, a_η=g_D(A△η∂e), and γ=G_D(u,v). The actual first P probability is t^ηa_η/[(1+tγ)s]. After the two observed answers (η,ξ), CP's erasure factorization is a_η=θ_(η,ξ)s_next, with 0<θ_(η,ξ)≤1. Exactly the same θ multiplies the shifted source, because both targets are retained. Thus, if K_2 is the genuine conditional second-color kernel,
\[
P(\eta,\xi\mid\mathcal F_k)\frac{L_{k+1}}{L_k}
=\frac{t^\eta}{1+t}K_2(\xi)\theta_{\eta,\xi}.
\tag{CO5}
\]
Under Q the identical formula holds with L'. An internal allowed bridge has a common forced first bit η and retained mass t^ηθ_(η,ξ). At an exterior query L and L' are constant, and the **whole original common conditional kernel** is kept. Its first bit need not be dominated by Bernoulli(t). None of those exterior factors is reset or erased.

## 3. Geometric invariant for certified erasure

Two deterministic assertions hold at every live prefix generated by the nominal policy, irrespective of the probability assigned to its feasible answers:

1. Every current nominal source vertex of either color that lies in B_k belongs to \(\mathcal R_k\).
2. Every actual exterior piece meeting B_k meets it at a single vertex in \(\mathcal R_k\). Detached components do not meet B_k.

Initially B_0=G, the only nominal sources are a,b and the second boundary is empty. Both assertions hold. Suppose the next query is internal. Its origin z_k is a nominal source vertex in B_k, hence belongs to \(\mathcal R_k\). If either answer is positive, that edge is added to the historical set, certifying both its endpoints. If both answers are zero, no new source vertex is created. Therefore every new nominal source inside the pre-erasure core is certified. Restricting to the new core does not spoil that fact. A whole detached component cannot later touch the core. Each additional erased attachment has a certified root by the rule. Previously exterior attachments absorbed into a newly erased piece acquire no second connection to the new core; their combined exterior piece meets the new core only at its newly certified root. Other old attachment roots stay certified whenever they remain in B.

For an exterior query, a changed nominal source inside B can occur only at the root where that exterior piece touches B. The root is already certified. Both endpoint toggles entirely outside B are irrelevant to the first assertion. Exterior deletion can disconnect pieces, but cannot create a new connection to a second core vertex. B and the historical certificate remain fixed, so both assertions continue to hold.

This proves, in particular,
\[
I_k=1,\ k<T\quad\Longrightarrow\quad z_k\in\mathcal R_k.
\tag{CO6}
\]
The induction uses the nominal first boundary even under Q; its actual changed boundary may contain x,y, but those labels do not become new policy roots. This distinction is essential to the generating-root average below. It also keeps the actual second boundary, which may be nonempty after earlier answers.

The invariant does not require exterior positive first edges to be contained in the certificate. They may lead through uncertified exterior vertices. Any later effect on B still enters at a certified root. This is the additional ingredient that is absent from KR's argument for the global potential and from an arbitrary CP erasure rule.

## 4. Pre-sampled realization and one physical FK configuration

Sample the reference marks (w_a/W)(w_b/W)π_xy. Independently sample a complete original vacuum parity field ζ_2 on G, edge uniforms U_e and V_e, and independent uniforms for post-answer erasure killing. Use the original nominal policy and common stop, together with the certified erasure rule.

On an internal nonbridge, take the first bit to be 1_{U_e≤t/(1+t)} and the second to be ζ_2(e), then keep the post-answer record with probability θ_(η,ξ). On an internal forced-even bridge the first bit is zero. On an internal forced-odd bridge retain its first bit one only when U_e≤t; otherwise kill the trajectory. For a retained bridge read the second bit and apply its common θ killing. On an exterior query use V_e to sample the original P first conditional kernel, read ζ_2(e), and apply no additional killing.

This realizes the normalized CP reference on every live finite prefix. To verify it, fix a complete observed two-color cylinder. Its earlier selected edges, core choices, branch classifications and all θ values depend only on the marks and previously read bits. The restrictions imposed on U, V and killing uniforms involve previously used variables and no unread ζ_2 coordinate. Every vacuum completion matching the observed second bits follows the same cylinder. Thus the next second kernel is exactly the original vacuum conditional kernel with its actual updated residual boundary; all unused uniforms are still independent. CO5, its bridge form and the unchanged exterior kernels give the required prefix masses inductively. θ may depend on both answers; killing is performed after those answers and is not factored into separate color events.

A prefix is live before its potentially killing query. Its origin therefore contributes to the pre-query occupation even if the answer is killed. A failed forced-odd bridge can be killed before reading its second bit, since no subsequent record survives. These conventions agree with CO4's pre-query density.

Set
\[
\omega=\zeta_2\cup\{e:U_e\le t\}.
\tag{CO7}
\]
Every positive edge in the historical internal set is contained in ω on a surviving prefix: its first bit required U≤t/(1+t)≤t or a surviving odd bridge U≤t, or its second bit belonged to ζ_2. The additional θ killing only removes trajectories. The exterior first bits are not asserted to belong to ω. By CO6 every live **internal** query origin nevertheless lies in C_ω(a)∪C_ω(b).

KR6's finite count identifies the unconditional ω marginal. For any open set E_0,
\[
\Pr(\omega=E_0)
=\frac{t^{|E_0|}(1-t)^{|E|-|E_0|}}{\mathscr Z_G(0)}
\,2^{|E_0|-|V(G)|+k(E_0)}.
\]
Indeed all even ζ_2⊂E_0 have the same displayed edge weight, and their number is the binary cycle-space count. This is free FK with cluster weight 2 and edge parameter 2t/(1+t)=1−e^(−2J). Isolated vertices and parallel edges are included. Its original two-point identity is φ_G(z↔a)=G_G(z,a). This is the already credited parity/FK mechanism from KR and FRA, not a new general coupling. The reference's erasure and survival may depend on ω; the dominating marginal is taken on the entire pre-sampled space, without conditioning FK on survival.

## 5. Full internal occupation under the unchanged original laws

Every edge is queried at most once, so each vertex is selected as an origin at most Δ times. CO6–7 give, pathwise on the reference space,
\[
\sum_{\substack{\text{live prequeries }k\\I_k=1}} f(z_k)
\le\Delta\sum_z f(z)
\left[1_{\{z\leftrightarrow a\text{ in }\omega\}}
+1_{\{z\leftrightarrow b\text{ in }\omega\}}\right]
\qquad(f\ge0).
\tag{CO8}
\]
No constraint is imposed on the number or mass of exterior queries. If a=b, nominal extinction is immediate and the left side is zero. Overlapping root clusters are only overcounted on the right.

Let \(\mathsf R_B\) denote the pre-sampled probability including cemetery trajectories. Equality of live-prefix masses, Tonelli, and the original FK two-point function now prove
\[
\boxed{\quad
E_Q\sum_{k<T}I_kL'_k f(z_k)
=E_P\sum_{k<T}I_kL_k f(z_k)
\le\frac{2\Delta W}{V}\sum_z f(z)F_z.
\quad}
\tag{CO9}
\]
Indeed the common left side equals α E_{\mathsf R_B}Σ_live I_k f(z_k); the target prior integrates to one in the bound, and the generating roots are independently distributed as w/W. Root-cluster independence is unnecessary. A nonnegative predictable spend bounded by I_k f(z_k), with any additional stopping masks, obeys the same upper bound.

In particular,
\[
\boxed{\qquad E_Q\sum_{k<T}I_kL'_k w(z_k)\le2\Delta W.\qquad}
\tag{CO10}
\]
For the actual cubic graph this is 12W. The elementary deterministic budget ΣI_kw(z_k)≤ΔW and CP's supermartingale spending lemma already give ΔαW; the minimum is valid. CO10 improves that coefficient when α>2 and controls the complete internal lifetime without adding a prospective Gaussian-clock stop. It is a compensated original-law estimate, not an upper bound for E_QΣI_kw(z_k).

## 6. Late internal-clock tail

Define the predictable internal clock A^B_k=Σ_{j<k∧T}I_jw(z_j). Let M_a=Σ_{z∈C_ω(a)}w_z, and similarly M_b. CO8 bounds its total live spend, including a killing-query origin, by Δ(M_a+M_b).

The already proved FRA3–4 give, for 0<u<1/2,
\[
E_{\phi_G}[M_a e^{uM_a^2/V}]
\le F_a(1-2u)^{-3/2},\qquad
E_{a\sim w/W,\phi_G}[M_a e^{uM_a^2/V}]
\le (V/W)(1-2u)^{-3/2}.
\]
These are original physical FK mass moments. They concern neither a target-conditioned FK law nor an arm probability. The pairing proof retains every repeated physical source label.

For h≥0, (x+y)1_{x+y≥h}≤2x1_{x≥h/2}+2y1_{y≥h/2}. Apply this to the total root masses and exponential Markov to each marginal. Multiplying by α yields, for L≥0,
\[
\boxed{\quad
E_Q\sum_{k<T}I_kL'_k w(z_k)1_{\{A^B_k\ge L\}}
\le B_u(L):=4\Delta W(1-2u)^{-3/2}
\exp\!\left[-\frac{uL^2}{4\Delta^2V}\right].
\quad}
\tag{CO11}
\]
One may take the minimum with 2ΔW. At u=1/4 and Δ=6 this is 48√2 W exp[−L²/(576V)]. The clock is the internal one, not the clock of all exterior and internal queries. A smaller nonbridge-only internal clock gives a valid further restriction; the potentially much larger complete exterior clock does not follow from CO11.

This is the same rooted-moment tail mechanism as KR11, now for the certified-core reference. Its scale remains √V. At L=s_clkλ_R on V_R≈R³λ_R, the exponent is only of order s_clk²λ_R/R³; no uniform fixed-s_clk decay is claimed.

## 7. A CP discounted TV estimate without a clock budget

Take any common stopping time σ≤T with pre-query Z_k<M on its counted sector, and keep all original good-mark, covariance-retention or other predictable restrictions that are desired. Write d_k=|q_k−p_k|. CP13 gives
\[
E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}s_k^2d_k\le l/c\le\delta/c.
\]
Every exterior query has d_k=0 by actual one-vertex/component factorization. Allowed bridges also have zero discrepancy. Positive-cost queries are therefore internal nonbridges, although both colors and all exterior histories remain in the underlying process.

Since e^(−C^B_k)/s_k=Z_kL'_k, CO10 and d≤1 imply
\[
E_Q\sum_{k<\sigma,\mathrm{nb}}
\frac{w(z_k)e^{-C^B_k}}{s_k}d_k
\le2\Delta MW.
\]
Hölder on the genuine time-labelled cost measure d_kdQ, first through bounded query horizons, proves
\[
\boxed{\quad
E_Q\sum_{k<\sigma,\mathrm{nb}}
\bigl(w(z_k)e^{-C^B_k}\bigr)^{2/3}d_k
\le (l/c)^{1/3}(2\Delta MW)^{2/3}.
\quad}
\tag{CO12}
\]
On the additional predictable sector A^B_k≥L, replace 2ΔW by min{2ΔW,B_u(L)}. The source-square budget only decreases under that restriction. No finite mean lifetime or prior finiteness of the unweighted cost measure is used.

The last permitted answer causing a likelihood, retention or optional clock exit is counted through k<σ with its actual pre-query factors. The target-separating answer is excluded by T from the start. An after-answer Z bound is never inserted. TV's d≤1 does not pay the KL secant.

Compared with CP14, this is specific to origin weights and the certified erasure rule, but it needs no deterministic clock budget A_* and gives a late internal-clock tail. CP's coefficient-one target-retaining source-square payment is preserved; an L_* attachment-routing factor is not introduced. KR's HC theorem instead uses its own different core and effective factor. Neither discounted left side is declared pointwise smaller than the other.

On the accepted normalization W_R≈R³, the right side still has the source-scale factor of order δ_R^(1/3)R². Both w_R(z_k) and e^(−C^B_k) remain on the left. The inverse tilt is
\[
1/L'_k=Z_ke^{C^B_k}s_k.
\tag{CO13}
\]
Thus the new occupation bound does not by itself control the unweighted original Q occupation. The actual cubic estimate C^B≥κ_*n_B remains; no sufficient exponential moment of its inverse discount has been established. No positive original non-Gaussian amplitude follows.

## 8. Why the proof is not an arbitrary-core transfer

Under CP an exterior first bit retains its actual conditional kernel. It can be a forced odd bridge with conditional probability one and with no new CP killing at that query. KR's rule “a positive first edge requires U≤t” is false there. Also, erasing an attachment with an uncertified root can leave a nominal charge outside the core. A later original exterior path can reach that root without any internal positive edge certifying it. A post-erasure factor θ paid once does not make an independent Bernoulli edge test true on every later exterior step.

These facts pinpoint the failure of copying KR's all-positive-union containment to arbitrary CP histories. They do not rule out a subtler coupling of θ with erased-piece geometry, or a direct mean estimate for unrestricted CP. No new general-graph or actual-critical counterexample is asserted. The present certificate supplies a sufficient **implementable history rule**, not an assumed bound for the desired cost. It allows arbitrary projected sources and keeps all θ factors; it does not require that a useful attachment exists often.

## 9. Actual critical passage and source order

For the free critical cubic state fix the four physical marks and a finite query horizon. Use the existing NS/DH/CP finite-source prefix law. At each reached prefix the actual graph has only finitely many deleted edges, the nominal boundaries are finite, and the rule chooses finitely many genuine one-vertex pieces. Pieces may be infinite; CP supplies their positive finite-source factorization and the common θ. Their source connections and every actual alternate path have finite witnesses. No infinite parity partition or cycle rank is used.

The core choice and certificate are defined directly on the actual countable prefix law. We do not pass a discontinuous chosen-core indicator through a weak limit of arbitrarily selected finite-box cores. Presample the actual original vacuum parity field, independent U/V and killing uniforms. Conditional on each observed finite cylinder, the argument in Section 4 gives precisely the limiting second-source kernel and CP transitions. Finite-coordinate parity/FK convergence, or the finite parity count followed by free exhaustion, identifies ζ_2∪{U≤t} with the physical free critical FK configuration. The certified-origin induction is deterministic on these prefixes.

CO8 can first be summed through a finite horizon and over finite test sets. Original FK two-point identities and FRA's fixed-source moments then give CO9–11 in the actual law. Nonnegative convergence extends the histories and spatial test sums. No absence of reference mass loss at infinity or finite mean lifetime is required; exterior histories are not claimed to obey the new bound. The reference construction remains meaningful on infinite trajectories even if no lifetime assertion for that auxiliary law is invoked.

At each fixed real R restore the entire original Gaussian w_R, with its own original W_R,V_R,F_R,π_R and Q_R. The initial common mass is exactly W_R²/V_R. Nonnegative mark sums average the two roots against w_R/W_R and the targets against their original π_R; no growing-source uniformity of a fixed-source tilt is needed. The test f=w_R and its finite source mass make the displayed bounds finite. Only after these fixed-R statements may one apply inherited H/SQ scale relations. The theorem does not import an H envelope into a random deleted domain or turn a subsequence normalization into an all-real lower bound.

## 10. Attribution, actual reading and author boundary

CP supplies the nested target-core process, common source factors, L/L' transitions, source-square payment and critical passage. Its complete 271-LF main was reread in full for this continuation. Its complete nonauthor reviewer was this author; that past review does not certify this new extension. DH/SFN are also this author's earlier work and retain their separate reviews. NS supplies the unchanged policy and rooted-source induction. The new geometric induction here must additionally handle exterior original kernels, and uses the certified attachment-root condition for that purpose.

KR's frozen 176-LF main was received and read completely only after its author freeze. Its full 196-LF review was subsequently read after root reported PASS. KR supplies the newly established pre-sampled second-vacuum/reference-first construction, original FK root averaging, full-lifetime compensation and the rooted-mass tail mechanism. FRA's canonical 207-LF main and 123-LF complete review were freshly read in full; only FRA1–4 and the credited coupling convention are used. Their external pairing/Edwards–Sokal ancestry is adopted at that stated scope, without claiming a fresh complete primary-paper audit.

The actual new contribution is the certificate restriction, its two geometric invariants despite exterior original kernels, the CP realization with post-answer common θ killing, and CO9–12 for that genuine core process. The root supplied direction and received candidate formulas but supplied no proof step. Transport received this candidate after freezing KR and explicitly supplied no derivation or repair; that exchange is recorded as author-side coordination, not independent review. No contribution from KR's reviewer to the new proof is presumed. All source identities and fresh/retained reading ranges are separately bound.

The latest peer334/335 intake was previously read as a bounded memo, not as a fresh reading of its six peer main proofs in this task. It reports further paid affinity certificates and remaining original core obligations; none is used as a new theorem premise here. No repository-wide absence or priority claim is made. This is a continuation of actual occupation analysis, not another unit or a change of the original research problem.

No mathematical program, symbolic checker, graph enumeration, simulation or numerical scan was written or run. Only new-directory source copying and identity metadata use Python, through uv run. All earlier source, author and review freezes remain unchanged. A complete separate nonauthor review of this entire new candidate is required. The unweighted original history cost and the original non-Gaussian conformal scaling-limit obligations remain open.
