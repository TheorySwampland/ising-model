# P21: sequential source stopping and retention under the other core's actual queries

2026-10-08 UTC. Ising 3.3.1. Author: `p21_retention`. Research draft for a natural P21 batch; no repository or peer file was edited while deriving this manuscript. The original O1–O5 remain open.

The two results are an exact accepted sequential representation of the original NS far branch, and a scale-free covariance-loss estimate for a nonnegative probe selected from the first stopped core before the second core is explored. The second estimate allows singular, source-adaptive first probes. It does not allow the second probe to be chosen after the second exploration. It also does not pay the first core's own query loss. Those distinctions are the mathematical scope of the result.

## 1. Fixed laws and a one-pair version of the common stopping algorithm

First let $G=(\mathcal V,E)$ be a finite loopless free zero-field Ising graph with the same finite positive coupling $J$ on each edge. Write $t=\tanh J$, $p=t^2$, and use the NS high-temperature parity partitions $\mathcal Z_A(K)$. Every graph obtained by deletion retains all vertices and source coefficients. A fixed nonzero nonnegative source $w$ has

\[
 V=V_G(w)=\langle M_w^2\rangle_G,\qquad
 D_G(w)=-\kappa_{4,G}(M_w),\qquad
 \delta=D_G(w)/(2V^2).
 \tag{SR1}
\]

The original $Q_w$ chooses two independent ordered $G$-weighted source pairs, samples their original sourced currents, and runs NS4 with fixed vertex and incident-edge orders. Its complete parity record is $\alpha$, its two exposed physical cores on the unjoined branch are $A_-,A_+$, and its actual common remainder is $H_\alpha=G\setminus F_\alpha$. Set $d_\alpha=0$ on the joined exposed branch and $d_\alpha=\operatorname{dist}_G(A_-,A_+)$ otherwise. Put

\[
 \mathsf{Far}=\{d_\alpha\ge3\},\qquad
 \epsilon_G=Q_w(\mathsf{Far}^c)\le\min\{1,p^{-2}\delta\}.
 \tag{SR2}
\]

The inequality is P19 AB5; it includes the original independent queried padding only through the proved collision lower comparison. No padding variables are added to the probability law $Q_w$ in this note.

Define a **one-pair augmented stopping law** $\mu_{G,w}$ as follows. Choose an ordered pair $a,b$ with law $w_aw_bG_G(a,b)/V$; sample one current with sources $a\triangle b$, and one independent vacuum current; run the same common two-color query rule with initial residual source vectors $(a\triangle b,\varnothing)$. Both parity values are queried on each selected edge. The resulting record is

\[
 \beta=(a,b,F_\beta,\eta_1,\eta_2),\qquad
 H_\beta=G\setminus F_\beta,\qquad
 \mu_{G,w}(\beta)
 =\frac{w_aw_b}{V}\,t^{N(\beta)}
 \left[\frac{\mathcal Z_0(H_\beta)}{\mathcal Z_0(G)}\right]^2.
 \tag{SR3}
\]

Here $N(\beta)=\sum_{e\in F_\beta}(\eta_1(e)+\eta_2(e))$. The cylinder proof is precisely NS4–NS6 with the second initial source empty: at stopping the exposed boundaries are $a\triangle b$ and empty, so both unqueried parities are independent vacua on $H_\beta$. This is not separate stopping of the two colors.

The exposed odd union has one physical core $A_\beta$, retaining $\{a\}$ if $a=b$. Every positive queried component touches a physical mark; parity balance places both marks in the same component; every queried edge touches that core. In particular,

\[
 F_\beta\subseteq\{e:e\cap A_\beta\ne\varnothing\},\qquad
 A_\beta\cup V(F_\beta)\subseteq\mathcal N_1(A_\beta).
 \tag{SR4}
\]

If $a=b$, both initial charges are empty and the record has $F_\beta=\varnothing$. The physical singleton is still present. Zero source coefficients merely give zero mass. Since deletion here is only of edges, $V_{H_\beta}(w)\ge\|w\|_2^2>0$; there is no source-extinction division.

## 2. Exact far-branch factorization, including the order of queries

Sample $\beta\sim\mu_{G,w}$, put $H_1=H_\beta$ and $v_\beta=V_{H_1}(w)/V\in(0,1]$, and then sample a second one-pair record $\gamma$ with source pair $c,d$ on $H_1$. The second physical source is in color 2, with color 1 vacuum; this is the color-swapped copy of $\mu_{H_1,w}$. Its core is $A_\gamma$, its query set is $F_\gamma\subset E(H_1)$, and $H_2=H_1\setminus F_\gamma$. Denote this normalized two-stage sampling law by $P^{\rm seq}$, and set

\[
 \mathsf B=\{\operatorname{dist}_G(A_\beta,A_\gamma)\ge3\}.
 \tag{SR5}
\]

The distance in this test is in the original graph $G$, not in $H_1$. The subprobability $v_\beta\mathbf1_{\mathsf B}\,dP^{\rm seq}$ is essential.

**Theorem 1.** Union of the two query records is a bijection from the sequential records satisfying $\mathsf B$ to the original NS records satisfying $\mathsf{Far}$. It preserves both physical source pairs and the actual final graph $H_2=H_\alpha$. For every nonnegative record functional $\Psi$,

\[
 \boxed{
 E_{Q_w}[\mathbf1_{\mathsf{Far}}\Psi(\alpha)]
 =E_{\beta\sim\mu_{G,w}}\!\left[
 v_\beta\,E_{\gamma\sim\mu_{H_1,w}^{\rm swap}}
 [\mathbf1_{\mathsf B}\Psi(\beta\cup\gamma)]\right].
 }
 \tag{SR6}
\]

**Proof of the record bijection.** On $\mathsf B$, the one-neighborhoods of the two final cores are disjoint. By SR4 the two query edge sets have disjoint endpoint sets. A query originating in one core cannot change any residual source bit or any unqueried-incident-edge list used by a query originating in the other core. A queried edge whose other endpoint lies outside its final core is double-even and creates no charge there.

Consequently the two local query traces may be interleaved by repeatedly choosing, among the two current local next origins, the first vertex in the common prescribed vertex order. Its incident-edge choice is the one in its local trace. This is exactly NS4 for both initial source pairs. All currently charged vertices lie in one of the two final cores: initially they are the physical marks, and a nonzero queried edge only creates a charge at a vertex in that same final core. The merged algorithm stops exactly when both local traces stop. This proves the forward construction; it does not reorder queries within a local trace.

Conversely, in an original far record, partition its queries according to the core containing the query origin. Every origin belongs to a final core by NS8, and distance at least three makes the assignment unambiguous, including queried zeros. The charges within the first core begin with $(a\triangle b,\varnothing)$, within the second with $(\varnothing,c\triangle d)$. Ignoring the other trace leaves the first available charged vertex in each own core and the same incident-edge history. Thus the first restricted trace is a legal one-pair augmented stop on $G$. Removing its edges changes no incident list at a second-core origin, so the second restricted trace is a legal color-swapped one-pair stop on $H_1$. The split is uniquely recoverable from the original record. A repeated pair contributes an empty trace and marked singleton, causing no exception.

**Proof of the weight identity.** The two SR3 weights, multiplied by the acceptance weight, are

\[
 \begin{aligned}
 &\frac{w_aw_b}{V}t^{N(\beta)}
 \frac{\mathcal Z_0(H_1)^2}{\mathcal Z_0(G)^2}
 \frac{V_{H_1}(w)}V
 \frac{w_cw_d}{V_{H_1}(w)}t^{N(\gamma)}
 \frac{\mathcal Z_0(H_2)^2}{\mathcal Z_0(H_1)^2}\\
 &\hspace{12mm}=
 \frac{w_aw_bw_cw_d}{V^2}t^{N(\beta)+N(\gamma)}
 \frac{\mathcal Z_0(H_2)^2}{\mathcal Z_0(G)^2}.
 \end{aligned}
 \tag{SR7}
\]

The right side is exactly NS6/AB1 for the merged record. Both the intermediate parity partition and the intermediate source variance cancel. This proves SR6. The proof uses two synchronously queried colors in each local stop, not two single-current stopping weights. $\square$

There is also a reverse factorization obtained by beginning with the second physical source pair. NS4's rule depends on the union of the charge vectors, so simultaneous exchange of source-pair labels and colors preserves the original law. Both factorizations use the same $\mu_{G,w}$ after standardizing the sourced color.

## 3. A bounded total-variation transfer for the complete first shadow

On $\mathsf{Far}$, call the first restricted record $\beta_-(\alpha)$. Its marginal subprobability has density

\[
 r(\beta)=v_\beta\,
 \mu_{H_1,w}^{\rm swap}\{\operatorname{dist}_G(A_\beta,A_\gamma)\ge3\}
 \quad\hbox{with respect to }\mu_{G,w},\qquad
 0\le r\le1,\quad E_\mu r=1-\epsilon_G.
 \tag{SR8}
\]

In particular, for every measurable $0\le\Phi\le1$ of the entire first record, including its actual one-step graph $G\setminus F_\beta$,

\[
 0\le E_\mu\Phi-
 E_{Q_w}[\mathbf1_{\mathsf{Far}}\Phi(\beta_-)]
 =E_\mu[(1-r)\Phi]\le\epsilon_G.
 \tag{SR9}
\]

This is measure domination before any conditioning. If a cemetery point is used for original non-far records, the total-variation distance of that probability law from $\mu$ is exactly $\epsilon_G$. If $Q_w(\mathsf{Far})>0$, the conditioned first-record law has total-variation distance at most $\epsilon_G$ from $\mu$: its density is $r/(1-\epsilon_G)$, with $r\in[0,1]$ and mean $1-\epsilon_G$. The extremal two-point bound for this bounded density, or direct integration of its positive part, gives the claim.

This transfer costs at most $p^{-2}\delta$. It is for the one-pair **stopped** record. It does not identify that record with the complete marked component of a sourced-plus-vacuum current pair. Nor does it identify the second-stage law on $H_1$ with an independent copy on $G$.

Setting $\Phi=1$ also yields the exact bookkeeping

\[
 \epsilon_G
 =E_\mu(1-v_\beta)
 +E_\mu\!\left[v_\beta\,\mu_{H_1,w}^{\rm swap}(\mathsf B^c)\right].
 \tag{SR10}
\]

The variance cost and the geometric rejection cost are both nonnegative and belong to the same experiment.

## 4. The mixed covariance budget for a single augmented stop

For any fixed finite ferromagnet $K$, let $\mathcal D_K(u,v,f,g)=-\kappa_{4,K}(M_u,M_v,M_f,M_g)$. The existing [two-source deletion proof](two-source-deletion-stability.md), equations (3), (7)–(9), gives two finite inputs:

\[
 \mathcal D_K(u,v,f,g)
 \le[D_K(u)D_K(v)D_K(f)D_K(g)]^{1/4}
 \quad(u,v,f,g\ge0),
 \tag{SR11}
\]

and, when $\mathscr K$ is the complete marked sourced-plus-vacuum component with source $w$,

\[
 E\,[C_K(f,g)-C_{K\setminus\mathscr K}(f,g)]
 =\frac{\mathcal D_K(w,w,f,g)}{2V_K(w)}.
 \tag{SR12}
\]

The deleted covariance is extended by zero on deleted vertices. SR12 follows coefficientwise from its equation (7), so different nonnegative $f,g$ need no new polarization assumption. SR11 uses DSS positive semidefinite fourth slices, not a positive semidefinite covariance difference.

Sample the one-pair stopping record from those same full currents, and let $K'=K\setminus F$. Its exposed core is contained in $\mathscr K$, and every queried edge touches that core. Hence $K\setminus\mathscr K$ is an induced subgraph of $K'$. For nonnegative $f,g$, GKS gives the pointwise comparison and then

\[
 \boxed{
 0\le E_{\mu_{K,w}}[C_K(f,g)-C_{K'}(f,g)]
 \le\frac{\mathcal D_K(w,w,f,g)}{2V_K(w)}.
 }
 \tag{SR13}
\]

The probes in SR13 are chosen before this one-pair stopping record is sampled. For $f=g=w$, it implies $E_\mu(1-v_\beta)\le\delta$, which is compatible with and sharper for that first term than the bound from SR10 alone.

We also use the already adopted **fourth-order zero-field raw monotonicity**

\[
 D_{K'}(u)\le D_K(u)\quad(u\ge0, K'\subseteq K
 \hbox{ by edge deletion}).
 \tag{SR14}
\]

Its independent self-contained source is defect's `signed-energy-product.md` (2)–(16), fixed at `96a3713d1d218cd7ff91208f6275fdaed3a4d859`, whose finite four-state clock comparison gives $|U_{K'}|\le-U_K$ coefficientwise. The precise own adoption and retained hypotheses are [FC1](fourth-clock-registry-scope-revised.md). No general-order CJN statement, normalized Binder monotonicity or field-conditioned comparison is used.

## 5. Genuine adaptive energy retention under the other exploration

Let $a_\beta,b_\beta\ge0$ be arbitrary finite coefficient vectors chosen from the first record $\beta$ and its deterministic graph $H_1$, before $\gamma$ is sampled. They may depend on the original source, the entire first query record and its covariance matrix. They need not have a pointwise envelope by $w$. Put $E_{a,\beta}=V_{H_1}(a_\beta)$, $E_{b,\beta}=V_{H_1}(b_\beta)$; set any displayed quotient to zero if its probe is zero.

For a sequential pair write

\[
 L_\beta^\gamma(a,b)=C_{H_1}(a_\beta,b_\beta)-C_{H_2}(a_\beta,b_\beta)\ge0.
\]

**Theorem 2.** Under the original NS law, using the unique split on $\mathsf{Far}$,

\[
 \boxed{
 E_{Q_w}\!\left[\mathbf1_{\mathsf{Far}}
 \frac{L_{\beta_-}^{\gamma}(a,b)}{\sqrt{E_{a,\beta_-}E_{b,\beta_-}}}\right]
 \le\sqrt\delta.
 }
 \tag{SR15}
\]

If instead the second probe is $f_\beta$ with $0\le f_\beta\le c_f w$, still chosen from the first record, then

\[
 \boxed{
 E_{Q_w}\!\left[\mathbf1_{\mathsf{Far}}
 \frac{C_{H_1}(a_\beta,f_\beta)-C_{H_\alpha}(a_\beta,f_\beta)}
 {\sqrt{V_{H_1}(a_\beta)V}}\right]
 \le c_f\delta^{3/4}.
 }
 \tag{SR16}
\]

**Proof.** Conditional on $\beta$, SR13 applies to the genuine second augmented stop on $H_1$, because the probes have already been selected. Since $D_{H_1}(a)\le2V_{H_1}(a)^2$ for a nonnegative source, SR11 gives

\[
 E_\gamma L_\beta^\gamma(a,b)
 \le\frac{D_{H_1}(w)^{1/2}
 D_{H_1}(a_\beta)^{1/4}D_{H_1}(b_\beta)^{1/4}}
 {2V_{H_1}(w)}
 \le\sqrt{\delta_{H_1}(w)}\sqrt{E_{a,\beta} E_{b,\beta}}.
\]

The integrand is nonnegative, so the $\mathsf B$ restriction in SR6 can be discarded for this upper bound. Multiplying by the **actual acceptance weight** cancels the intermediate source normalization:

\[
 v_\beta\sqrt{\delta_{H_1}(w)}
 =\frac{\sqrt{D_{H_1}(w)}}{\sqrt2 V}
 \le\frac{\sqrt{D_G(w)}}{\sqrt2 V}=\sqrt\delta,
\]

where the only last-step monotonicity is SR14. Integrating over the normalized first law proves SR15. No lower bound on $V_{H_1}(w)/V$ or removal of low-variance records is needed.

For SR16, coefficientwise nonnegativity of the fourth tensor and $f_\beta\le c_f w$ give $D_{H_1}(f_\beta)\le c_f^4D_{H_1}(w)$. Thus

\[
 \begin{aligned}
 &v_\beta\,\frac{E_\gamma L_\beta^\gamma(a,f)}{\sqrt{E_{a,\beta} V}}\\
 &\quad\le
 \frac{c_f D_{H_1}(w)^{3/4}(2E_{a,\beta}^2)^{1/4}}
 {2V\sqrt{E_{a,\beta} V}}
 =c_f\left(\frac{D_{H_1}(w)}{2V^2}\right)^{3/4}
 \le c_f\delta^{3/4}.
 \end{aligned}
\]

Again SR6 and positivity finish the proof. The original $V$ in SR16 is part of this exact cancellation. Replacing it silently by a probe-dependent or changed source normalization changes the stated bound. $\square$

These are actual $H_1\to H_\alpha$ loss estimates with arbitrary first-record probes in their own covariance-energy units. They avoid the $L^4\delta$ sparse-witness cost of applying a bulk coefficient envelope directly to two queried transversals. The theorem does not estimate $G\to H_1$ for a probe selected from that same first deletion, and does not cover a vector $b_{\beta,\gamma}$ chosen from the second core after $\gamma$ is read. Moving such a vector into the conditional expectation in the displayed proof would be an invalid step.

## 6. Positive-cone approximation and the survival of the first port set

For a single record put

\[
 D_\beta=\{z:\deg_{H_\beta}(z)>0\}\cap
 [A_\beta\cup V(F_\beta)].
 \tag{SR17}
\]

On an original far record, $D_{\beta_-}$ equals AB7's actual $D_-(\alpha)$. Indeed each exterior endpoint of a queried edge is attached to the appropriate core; $F_+$ has no endpoint in $\mathcal N_1(A_-)$, so it cannot change the degree of any vertex in the displayed first set. The same argument with colors exchanged gives $D_{\beta_+}=D_+(\alpha)$. Thus a nonnegative coefficient vector selected on the single-record active set remains a legal active-port vector in the actual common graph. This is a set equality; remote second-core deletion may still change all its covariances.

Suppose $a_\beta\ge0$ is selected on $D_\beta$, $0\le f_\beta\le c_f w$, and $V_{H_\beta}(a_\beta)\le C_aV$ for every relevant first record. Nonnegative-probe variance decreases under edge deletion. Expanding the signed square, without assigning any sign to a signed variance difference, gives

\[
 \begin{aligned}
 &[V_{H_\alpha}(f_\beta-a_\beta)
   -V_{H_\beta}(f_\beta-a_\beta)]_+\\
 &\qquad\le2[C_{H_\beta}(f_\beta,a_\beta)
             -C_{H_\alpha}(f_\beta,a_\beta)].
 \end{aligned}
\]

Combining with SR16 proves

\[
 \boxed{
 E_{Q_w}\!\left[\mathbf1_{\mathsf{Far}}
 \frac{[V_{H_\alpha}(f-a)-V_{H_{\beta_-}}(f-a)]_+}{V}\right]
 \le2c_f\sqrt{C_a}\,\delta^{3/4}.
 }
 \tag{SR18}
\]

In particular a genuine one-core positive-linear approximation, once established in its own actual one-step remainder, retains its squared-error quality after the other core's queries with this mean cost. The estimate is valid for sparse first weights. It pays a specific adaptive-retention problem; it does not itself establish that the one-core approximation has a useful initial accuracy.

For the canonical choice $M_{a_\beta}$ equal to the $L^2$ projection of $M_w$ under the actual spin law on $H_\beta$ onto the cone of nonnegative spin blocks on $D_\beta$, finite Gram positivity gives a unique minimizer. Scaling the minimizer within the cone yields

\[
 C_{H_\beta}(w,a_\beta)=V_{H_\beta}(a_\beta),\qquad
 0\le q_\beta:=V_{H_\beta}(a_\beta)/V
 \le V_{H_\beta}(w)/V\le1.
 \tag{SR19}
\]

The cone is finite dimensional and closed; the zero vector handles the empty active set. The rule is measurable on the countable space of finite records. Hence SR16 also gives the particularly direct assertion

\[
 \boxed{
 E_{Q_w}\!\left[\mathbf1_{\mathsf{Far}}
 \frac{C_{H_{\beta_i}}(w,a_{\beta_i})-
 C_{H_\alpha}(w,a_{\beta_i})}{V}\right]
 \le\delta^{3/4},\qquad i\in\{-,+\}.
 }
 \tag{SR20}
\]

The minus statement uses the displayed sequential factorization; the plus statement uses the reverse factorization. They are not two independent observations. A union bound therefore gives, for every $s>0$,

\[
 Q_w\!\left(\mathsf{Far},
 \max_{i\in\{-,+\}}
 [C_{H_{\beta_i}}(w,a_{\beta_i})-
  C_{H_\alpha}(w,a_{\beta_i})]>sV\right)
 \le2\delta^{3/4}/s.
 \tag{SR21}
\]

This is the input needed for a separate same-good-record joint estimate. No positive lower bound on $\mu_{G,w}\{q_\beta>1/2+\eta\}$, or on any other useful one-core capture event, is proved here. The proposed two-core Hilbert-angle synthesis has been set aside as the next sufficient condition: the separate P21 single-stop prediction budget proves that any positive mean single-core active capture suffices, without a half-variance threshold. That budget and `p21_energy`'s decorated-packing joint estimate are separate P21 contributions, not independent reviews of SR6 or SR15–SR21.

## 7. Critical passage and source order

The finite proofs are independent of dimension. For the prescribed critical application, first fix a real Gaussian source scale $L$, then a finite source cutoff and a physical source tuple in that cutoff, and use the adopted NS/P17 complete-record localization and total-variation passage through genuine free outer boxes. The one-pair law is covered by the same sourced-plus-vacuum marked-component localization: its query record is a function of the complete finite marked current record. For a fixed first record, the second law on its finitely edge-deleted graph is covered by conditioning the original fixed-source currents to vanish on those finitely many edges. This conditioning has positive probability for each feasible source pair; pairs with zero residual correlation have zero source mass. For fixed finite $F$, the residual spin law is a positive bounded local tilt of the original law, so every finite residual covariance converges.

The local record splitting and interleaving are finite deterministic statements. For each fixed record pair, $\mathsf B$ reads only its finite core distance up to the fixed threshold three and stabilizes in the free exhaustion. $v_\beta\in[0,1]$, SR15's normalized integrand is in $[0,1]$, and SR16's normalized integrand is at most $c_f$. The bound in SR18's integrand is at most $2c_f\sqrt{C_a}$. Finite-record truncation and bounded convergence therefore pass the displayed identities and inequalities. A probe rule may be fixed directly on the limiting countable record space and used on each matching finite-volume record; alternatively a covariance-defined rule such as SR19 passes by finite-dimensional continuity of its unique strictly convex minimization. The finite active sets and their degree tests eventually agree.

At fixed $L$, the full Gaussian is in $\ell^1$. Restore it by the original endpoint-and-current total-variation cutoff argument and deterministic source-moment tails from NS/P17. A $w$-dominated probe $f_\beta$ is cut off on the same source boxes, preserving $f_\beta^{(M)}\le c_f w^{(M)}$ before the cutoff is removed; first-record finite probes may be held fixed on each matching record. For a fixed finite deletion set, its full source variance and all cross covariances with a finite probe converge. SR11 and SR14 also pass through these fixed-source limits. The one-step energy constraint in SR18 can first be used with $C_a(1+o(1))$, because finite-box covariance is bounded by its same-deletion infinite covariance while the deterministic original source variance tends to $V$. Letting the factor tend to one gives the written constant. No source-dependent localization rate is required uniformly in growing $L$.

Only after the laws and estimates have been defined at each fixed real $L$ may $L\to\infty$. SR9 and SR15–SR21 then hold at all such real scales, with their actual $\delta_L$; no common regular-scale selection is needed for these identities. They do not prove $\delta_L\to0$, a positive lower bound on it, or a full scaling limit.

## 8. What has and has not been removed

The retained new cost is precise: a first-core-adaptive nonnegative probe can be tested against any first-record $w$-dominated bulk probe after the second actual deletion at cost $O(\delta^{3/4})$, in the first probe's own energy units. SR6 supplies the exact original-law normalization that makes this possible. A first-record arbitrary pair of positive probes has the $O(\sqrt\delta)$ version.

Three previously tempting shortcuts remain unavailable.

1. A small bulk deletion budget cannot directly be contracted against arbitrary coefficients chosen after **both** deletions. SR15 conditions before the second choice; its proof fails if a second-core optimizer is inserted there.
2. Individually positive semidefinite $G$ and $G_H$, with entrywise $G_H\le G$, do not give a Loewner order for their difference. No Gaussian Schur-complement or inverse M-matrix inference was made. Positive energy of a core measure alone does not identify the actual deleted covariance with a Dirichlet kernel.
3. The complete augmented component has the known occupation/energy estimates; its one-pair stopped core is a different smaller object. SR9 transfers the stopped record to original NS at small cost, but does not remove the complete-component-to-stopped-core gap.

The first core's own retained capture in $H_\beta$ is now a concrete remaining single-record question. The original active-pool mean remains open. This manuscript provides no independent positive geometric event, no positive same-law prediction mean, and no completion of O1–O5.

## 9. Reading and attribution

Actual complete local reads in this derivation: own P17 `ns-residual-covariance-budget.md`; P18 `ns-critical-transversal-obstruction.md`; P19 `ns-active-boundary-padding-interface.md`; P20 `ns-residual-positive-transport.md` and the P20 continuation frontier; `two-source-deletion-stability.md`; `fourth-clock-registry-scope-revised.md`; and `current-defect-96-intake/intake.md`. The original NS manuscript was read in full, including its finite algorithm, source factors, geometry, critical passage and stated boundaries. Defect's `signed-energy-product.md` was also read in full and its finite-group normalization, all-plus fourth-character identity and coefficientwise comparison were reconstructed. Its exact local bytes match the 96a3713 intake: SHA256 `2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5`, Git blob `4b31d0e121b4678328a042b8ca4518afc62bb4b0`.

The historical DSS primary proof and NS localization ancestry were not freshly audited in full in this subtask. SR11–SR13 use the stated finite DSS/current inputs in the fully read own two-source proof; the critical passage retains the exact inherited NS/P17 localization scope. A bounded text scan found no earlier local statement of the present accepted sequential stopping factorization; that scan is not a priority claim. Exploratory external searches about inverse covariance, generic MTP2, and general Ising non-Gaussianity supplied no mathematical input.

The sequential splitting and adaptive-retention derivation were supplied by `p21_retention`. The root separately checked the projection normalization and constants while exploring a half-capture synthesis; that route was subsequently set aside in favor of the separate single-stop prediction budget. `p21_energy` separately checked the disjoint-core trace interleaving for a different decorated complete-component packing argument; the two agents share the resulting trace discussion and are contributors to that interface, not whole-manuscript nonauthor reviewers. A separate full nonauthor review remains required before adoption. No numerical enumeration or formal proof assistant is claimed for these analytic results.
