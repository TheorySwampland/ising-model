# Arm response at a legal source query

Research date: 2026-10-08. An eligible plus-edge query has an exact partner-response formula in its original closed child. A four-arm event through one still-unobserved allocation vertex gives a quantitative lower bound for that response. The source bias of the edge is bounded by its closed-child probability of having no alternate plus connection. This factor cancels against the same event in the response bound, giving a lower certificate proportional to the **actual squared source bias**.

The note also gives an exact positive decomposition of the allocation-query response and a full FK-star contact kernel under arbitrary legal partial histories. The two-neighbor insertion inequality already appears in [the earlier bulk allocation certificate](smooth-bulk-allocation.md), equations (18)–(22); that inequality is an input mechanism here. The new edge likelihood, actual isolated-pivot event, and source-bias cancellation apply it to the unresolved response average in [the original source-cluster exploration](source-cluster-exploration-drift.md). No positive lower bound on the resulting arm frequency is assumed or proved.

## Law and history

Work first in a finite induced cubic graph \(G\), with free boundary, zero field, and uniform coupling \(\beta\in(0,\infty)\). Use the original two-replica allocation \(\eta\), plus FK graph \(\omega^+\), and minus FK graph \(\omega^-\). Draw the four marks independently with the unchanged nonnegative weights \(w_i/W_i\), where \(W_i=\sum_xw_i(x)>0\). Let
\[
A=A_{x_1x_2}^+,\qquad B=A_{x_3x_4}^-,
\qquad
q_{ij}=\frac{C_{ij}}{2W_iW_j},
\qquad
M_i=\sum_xw_i(x)\sigma_x,
\qquad
C_{ij}=\mathbb E(M_iM_j).
\]
Repeated marks retain their allocation requirement. Assume \(q_{12}q_{34}>0\), and write \(\mathbb P^A=\mathbb P(\,\cdot\mid A=1)\).
The original normalized deficit is
\[
\delta=\frac{-\kappa(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}.
\]

A legal history \(h\) records all four marks, allocation on a set \(K\), and plus bonds only on edges whose two endpoint allocations were already observed. It never queries minus bonds or replica spins. The policy and every auxiliary choice below may depend on that full history. All conditional laws without a superscript \(A\) are laws of the original marked model.

For a nondegenerate next query \(\xi\), put
\[
p=\mathbb P(\xi=1\mid h),\qquad
p^A=\mathbb P^A(\xi=1\mid h),\qquad
\alpha=p^A-p,\qquad
d=\mathbb E(B\mid h,\xi=0)-\mathbb E(B\mid h,\xi=1).
\tag{1}
\]
On source histories \(\alpha,d\ge0\), as proved in the exploration note. Deterministic queries have zero contribution.

The precise legal-history facts used here are those established there. The conditional allocation law satisfies the lattice condition. Observed open edges identify their known-plus spins; observed closed edges with known-plus endpoints delete their plus-spin interaction. Their scalar factors depend only on the history. Given the full allocation, the remaining plus model is a free zero-field ferromagnet with these identifications and deletions, while the minus model is the untouched free ferromagnet on its allocated domain. The two conditional FK colors are independent. Their pair-connection means respectively increase and decrease with the remaining plus allocation.

An unobserved allocation vertex has no incident previously queried edge. This property is used in both insertion calculations below.

For constants, write
\[
r_\beta=1-e^{-4\beta},\qquad
a_\beta=1-\frac{r_\beta}{2},\qquad
t_\beta=\frac{r_\beta}{2-r_\beta}=\tanh(2\beta),
\qquad
s_\beta=\frac{t_\beta^2}{1+t_\beta^2},
\qquad
c_\beta=\frac{s_\beta^2}{4}.
\tag{2}
\]
Here \(r_\beta\) is the FK edge parameter for the conditional Ising coupling \(2\beta\); it is different from the query probability \(p\).

## Allocation response

Suppose the next query is an unobserved allocation \(\eta_v\), and write \(z=x_3,w=x_4\). Let \(\nu_j\) be the law of all remaining allocation bits conditional on \(h,\eta_v=j\). Conditional lattice monotonicity gives \(\nu_0\preceq\nu_1\). For a remaining allocation \(\xi\), let \(D(\xi)\) be its minus domain, excluding \(v\), and set
\[
f_0(\xi)=G_{G[D(\xi)\cup\{v\}],2\beta}(z,w),\qquad
f_1(\xi)=G_{G[D(\xi)],2\beta}(z,w),
\]
with absent endpoints assigned value zero. Both functions decrease as the remaining plus allocation grows, and \(f_0\ge f_1\). The response has the exact split

\[
\boxed{
d_v=
\left[\mathbb E_{\nu_0}f_0-\mathbb E_{\nu_1}f_0\right]
+\mathbb E_{\nu_1}(f_0-f_1).
}
\tag{3}
\]

Both terms are nonnegative. The second is a direct minus-domain insertion response under the **original plus child** \(h,\eta_v=1\). The first accounts for the change of the remaining allocation distribution. No association under the source tilt is used.

For the FK calculation, fix \(\xi\) and suppose \(z,w\in D(\xi)\). Let \(\phi_D\) be the free minus FK law on \(G[D]\) at coupling \(2\beta\), and let \(N=N(v)\cap D\), \(m=|N|\le6\). For an old configuration \(\omega\) and a subset \(F\) of the \(m\) star edges from \(v\), let \(k_\omega(F)\) be the number of distinct old FK clusters touched by \(F\). Define

\[
T(\omega)=
\sum_{F\subseteq N}
r_\beta^{|F|}(1-r_\beta)^{m-|F|}
2^{-k_\omega(F)}.
\tag{4}
\]

The old graph plus an isolated vertex has the harmless extra component factor two. Opening \(F\) merges that new component with \(k_\omega(F)\) old components, giving the relative factor in (4). Consequently the marginal law of the old bonds after adding the star is
\[
\frac{T(\omega)\,\phi_D(d\omega)}{\phi_D(T)}.
\]
One has \(0<T\le1\). Opening old bonds can only merge the clusters touched by \(F\), so \(T\) is increasing.

Let \(C_z,C_w\) denote the old minus FK clusters. When \(C_z\ne C_w\), let \(V_{z,w}(\omega)\) be the same sum as (4), restricted to star subsets touching both clusters. With \(C=\{z\leftrightarrow w\text{ in }\omega\}\), direct splitting according to whether the old connection already exists gives

\[
\boxed{
f_0(\xi)-f_1(\xi)
=\frac{\operatorname{Cov}_{\phi_D}(T,\mathbf1_C)}
{\phi_D(T)}
+\frac{\phi_D[\mathbf1_{C^c}V_{z,w}]}{\phi_D(T)}.
}
\tag{5}
\]

Both terms are nonnegative by FK association. Thus (3) and (5) separate the response into allocation transport, the change of the old FK marginal, and connection through the newly inserted star.

The last term has a useful full-star lower kernel. On \(C^c\), put
\[
n_z=|N\cap C_z|,\qquad n_w=|N\cap C_w|.
\]
The inequality \(k_\omega(F)\le |F|\) gives
\[
\begin{aligned}
V_{z,w}(\omega)
&\ge
\sum_{\substack{F\subseteq N\\
F\cap C_z\ne\varnothing,\ F\cap C_w\ne\varnothing}}
r_\beta^{|F|}(1-r_\beta)^{m-|F|}2^{-|F|}\\
&=
a_\beta^m
\left[1-(1-t_\beta)^{n_z}\right]
\left[1-(1-t_\beta)^{n_w}\right].
\end{aligned}
\tag{6}
\]
For the last equality, the weighted star subsets have total mass \(a_\beta^m\) and independent inclusion probability \(r_\beta/(2a_\beta)=t_\beta\). The two required neighbor sets are disjoint.

Return now to the actual conditional minus FK graph in the original plus child \(h,\eta_v=1\). Set the integrand below to zero if either root is absent from the minus allocation, if the two roots coincide, or if a root equals \(v\). Define
\[
\mathcal K_v(h)=
\mathbb E\!\left[
\mathbf1_{\{C_z\ne C_w\}}
\left[1-(1-t_\beta)^{|N(v)\cap C_z|}\right]
\left[1-(1-t_\beta)^{|N(v)\cap C_w|}\right]
\,\middle|\,h,\eta_v=1
\right].
\]
Equations (3)–(6), \(\phi_D(T)\le1\), and \(m\le6\) prove

\[
\boxed{
d_v\ge a_\beta^6\mathcal K_v(h).
}
\tag{7}
\]

In particular, if \(Q_v(h)\) is the plus-child probability that two distinct minus root clusters both meet \(N(v)\), with the same zero conventions, then

\[
\boxed{
d_v\ge a_\beta^6t_\beta^2Q_v(h)
=\frac{r_\beta^2a_\beta^4}{4}Q_v(h).
}
\tag{8}
\]

When \(v\) equals a partner mark, the separate exact formula is \(d_v=\mathbb E(B\mid h,\eta_v=0)\), because the plus child kills \(B\). The zero convention makes (7)–(8) valid but does not retain this additional endpoint contribution. When the partner marks coincide away from \(v\), the displayed two-cluster kernel is zero and the nonnegative transport term may still contribute.

The earlier allocation certificate already retained two-neighbor insertion terms. Equations (3)–(7) additionally identify the exact conditional FK normalization and all local contact multiplicities under legal histories with recorded plus wiring and deletions. The edge-query result below supplies the new cancellation against the source bias.

## Exact edge response

Let the next query be an unobserved plus edge \(e=\{u,v\}\), whose two endpoints are already known plus. Condition further on its closed child, and write \(\nu=\mathbb P(\,\cdot\mid h,e=0)\). Let
\[
I=\{u\leftrightarrow v\text{ using plus edges other than }e\},
\qquad
k(\eta)=\mathbb E_\nu(\mathbf1_I\mid\eta),
\qquad
g(\eta)=\mathbb E_\nu(B\mid\eta),
\qquad
\bar k=\mathbb E_\nu k.
\]
The function \(k\) increases and \(g\) decreases with the remaining plus allocation. The conditional minus mean \(g\) is the same in the open child, since only a plus edge was queried.

In the spin/FK density, a closed known-plus edge has scalar weight \(e^{-2\beta}\). Its open weight is \(2\sinh(2\beta)\) times the constraint that its endpoint plus spins agree. In the modified closed-child plus graph that agreement probability is \((1+k)/2\). Thus the conditional open-to-closed weight ratio is
\[
\frac{e^{4\beta}-1}{2}(1+k(\eta)).
\]
After normalization, the two allocation laws and the partner response satisfy

\[
\boxed{
\frac{d\nu_{\mathrm{open}}}{d\nu_{\mathrm{closed}}}(\eta)
=\frac{1+k(\eta)}{1+\bar k},
\qquad
d_e=\frac{-\operatorname{Cov}_\nu(g,k)}{1+\bar k}.
}
\tag{9}
\]

These are original conditional laws. In particular, the response vanishes if \(k\) is constant, as when the endpoints are already wired or have no possible alternate route in the remaining plus graph.

## One unobserved pivot

Choose an allocation vertex \(a\) not observed in \(h\), distinct from \(z=x_3,w=x_4\). It is automatically distinct from the known endpoints \(u,v\). Choose four distinct physical neighbors \(r,s,\ell,m\) of \(a\). No choice is made when these conditions cannot be met, and the resulting certificate is then zero.

Condition \(\nu\) on all allocations except \(\eta_a\), and call the remaining assignment \(\xi\). Let \(P\) be its modified plus graph and \(D\) its minus graph, both with \(a\) removed. Let
\[
R_+(\xi)=\frac{Z_{P+a}}{Z_P},\qquad
R_-(\xi)=\frac{Z_{D+a}}{Z_D}.
\]
The plus graph retains all recorded identifications and deleted edges. Since \(a\) was unobserved, all its incident edges are unqueried and its insertion has the original couplings \(2\beta\). Both ratios have the form \(2\mathbb E\cosh(2\beta\sum_{\text{same-color neighbors}}\sigma_x)\), so \(R_\pm\ge2\). Hence
\[
\pi_a(\xi):=\nu(\eta_a=1\mid\xi)
=\frac{R_+}{R_++R_-}.
\tag{10}
\]

Write \(k_j(\xi),g_j(\xi)\) for the two connection means with \(\eta_a=j\). Domain monotonicity gives \(k_1\ge k_0\) and \(g_0\ge g_1\). The conditional lattice condition makes \(\pi_a(\xi)\) increasing in \(\xi\). Each \(k_j\) increases and each \(g_j\) decreases, so
\[
\bar k(\xi)=(1-\pi_a)k_0+\pi_ak_1,\qquad
\bar g(\xi)=(1-\pi_a)g_0+\pi_ag_1
\]
are respectively increasing and decreasing. The marginal law of \(\xi\) is associated. Total covariance therefore yields

\[
\boxed{
-\operatorname{Cov}_\nu(g,k)
\ge
\mathbb E_\xi\!\left[
\pi_a(1-\pi_a)(g_0-g_1)(k_1-k_0)
\right].
}
\tag{11}
\]

The omitted term is \(-\operatorname{Cov}_\xi(\bar g,\bar k)\ge0\). Thus no unproved sign of a covariance projection is being used.

Define a two-arm event from \(x,y\) to \(r,s\) to mean
\[
\{x\leftrightarrow r,\ y\leftrightarrow s,\ x\nleftrightarrow y\}
\ \cup\
\{x\leftrightarrow s,\ y\leftrightarrow r,\ x\nleftrightarrow y\}
\]
in the indicated color. It includes the color membership of all its vertices. Let \(T_+(\xi)\) be its probability from \(u,v\) to \(r,s\) in the modified plus graph \(P\); let \(T_-(\xi)\) be its probability from \(z,w\) to \(\ell,m\) in the minus graph \(D\).

If a chosen connector neighbor is absent from its required color, that arm term is zero and the corresponding lower bound follows from monotonicity. Otherwise each full insertion increment is at least the increment obtained by retaining only the chosen two spokes at \(a\), by GKS. Summing that added spin reweights the old model by a constant times
\(1+t_\beta^2\sigma_r\sigma_s\). Its pair-response increment is
\[
\frac{t_\beta^2
\operatorname{Cov}(\sigma_x\sigma_y,\sigma_r\sigma_s)}
{1+t_\beta^2G(r,s)}
\ge s_\beta
\operatorname{Cov}(\sigma_x\sigma_y,\sigma_r\sigma_s).
\]
The Edwards–Sokal decomposition gives
\[
\operatorname{Cov}(\sigma_x\sigma_y,\sigma_r\sigma_s)
=\mathbb P(\text{two arms in distinct clusters})
+\operatorname{Cov}_{\mathrm{FK}}
(\mathbf1_{\{x\leftrightarrow y\}},\mathbf1_{\{r\leftrightarrow s\}}).
\]
The last term is nonnegative. Endpoint-neighbor coincidences are allowed; if wiring makes the separated-arm event impossible, its probability is zero. Therefore

\[
k_1-k_0\ge s_\beta T_+(\xi),\qquad
g_0-g_1\ge s_\beta T_-(\xi).
\tag{12}
\]

This is the two-neighbor insertion step from the earlier allocation argument, now applied within the exact legal closed child.

## Actual isolated-pivot event

Define \(E_a\) in the actual closed-child joint-color configuration by all of the following requirements:

* The pivot \(a\) is minus, and every incident minus FK edge at \(a\) is closed.
* There are plus two arms from \(u,v\) to \(r,s\) in distinct plus clusters.
* There are minus two arms from \(z,w\) to \(\ell,m\) in distinct minus clusters.

These minus-edge conditions define a latent event; the exploration does not query them. All recorded history pins, open-edge identifications, and closed-edge deletions remain imposed.

Given \(\xi\), let \(d_-(\xi)\) be the number of minus neighbors of \(a\). Requiring the minus star to be entirely closed isolates its spin. Its spin sum is two, and each same-color closed edge contributes \(e^{-2\beta}\). Thus its conditional weight is
\[
\lambda_-(\xi)=\frac{2e^{-2\beta d_-(\xi)}}{R_++R_-}.
\]
Conditional on this isolated-minus event and \(\xi\), the remaining colors are independent with exactly the modified-plus and free-minus laws defining \(T_+,T_-\). Consequently

\[
\boxed{
\mathbb P_\nu(E_a\mid\xi)
=\lambda_-(\xi)T_+(\xi)T_-(\xi),\qquad
\frac{\pi_a(1-\pi_a)}{\lambda_-}
=\frac{e^{2\beta d_-}R_+R_-}{2(R_++R_-)}
\ge\frac12.
}
\tag{13}
\]

The last inequality follows from \(R_\pm\ge2\). Combining (11)–(13), then using \(1+\bar k\le2\) in (9), proves

\[
\boxed{
d_e\ge c_\beta\,\mathbb P(E_a\mid h,e=0),
\qquad
c_\beta=\frac14
\left(\frac{\tanh^2(2\beta)}{1+\tanh^2(2\beta)}\right)^2.
}
\tag{14}
\]

There is no path-length factor or loss from a uniform allocation finite-energy bound. The actual isolated-pivot probability pays the conditional allocation variance in (11).

## Cancellation against the source bias

The plus arms in \(E_a\) are separated, so \(E_a\subset I^c\). Let
\[
\theta(h)=\mathbb P(E_a\mid h,e=0,I^c)
\]
when this conditioning event has positive probability, and set \(\theta=0\) otherwise. Recall \(\bar k=\mathbb P(I\mid h,e=0)\).

On \(I\), the edge \(e\) is redundant for the source connection \(A\). Its conditional closing probability is \(1-r_\beta=e^{-4\beta}\), whether or not \(A\) is imposed. Under the original legal history, both \(A\) and \(I\) are increasing plus events, so association gives
\[
\mathbb P^A(I\mid h)\ge\mathbb P(I\mid h).
\]
Therefore
\[
\begin{aligned}
1-p^A
&\ge (1-r_\beta)\mathbb P^A(I\mid h)\\
&\ge (1-r_\beta)\mathbb P(I\mid h)
=(1-p)\bar k.
\end{aligned}
\]
The last equality computes \(\mathbb P(e=0,I\mid h)\) in two ways. Subtracting from \(1-p\) gives the exact useful bound

\[
\boxed{
\alpha\le(1-p)(1-\bar k).
}
\tag{15}
\]

If \(\alpha>0\), necessarily \(\bar k<1\), so \(\theta\) is well-defined in the nondegenerate closed child. Equations (14)–(15) now give

\[
\boxed{
\frac{d_e}{\alpha}
\ge\frac{c_\beta}{1-p}\theta(h),
\qquad
\alpha d_e
\ge c_\beta\frac{\alpha^2}{1-p}\theta(h)
\ge c_\beta\alpha^2\theta(h).
}
\tag{16}
\]

Only association under the original legal history was used. No FKG assertion was made after source conditioning or after conditioning on \(I^c\).

The pivot and its neighbor quadruple may be chosen as measurable functions of the full history before the edge query. A maximum over finitely many candidate choices is also allowed, since each yields (14) and (16) with the same constant. An unweighted sum over all pivots or all neighbor quadruples has not been proved and cannot be inserted into these inequalities.

## Actual information-weighted certificate

Consider a legal policy terminating when the source event is determined, with zero increments afterward. Use the original quantities \(\alpha_t,d_t,p_t\) from (1). Let
\[
\mathcal J=\mathbb E^A\sum_t\alpha_t^2.
\]
When \(\mathcal J>0\), let \(\Pi\) be the already defined actual source-history measure assigning weight \(\alpha_t^2/\mathcal J\) to query time \(t\). It gives no mass to \(\alpha_t=0\).

At an allocation query \(v\), use \(\mathcal K_t=\mathcal K_v(h_t)\) from (7). At an eligible edge query, choose at most one pivot/quadruple as above and use \(\theta_t=\theta(h_t)\); set it to zero when no admissible choice is made. The accepted source-drift equality, together with (7) and (16), proves the new bound

\[
\boxed{
\delta
\ge\frac{\mathcal J}{q_{34}}\,
\mathbb E_\Pi\!\left[
\mathbf1_{\{\mathrm{allocation}\}}
\frac{a_\beta^6\mathcal K_t}{\alpha_t}
+
\mathbf1_{\{\mathrm{eligible\ edge}\}}
\frac{c_\beta\theta_t}{1-p_t}
\right].
}
\tag{17}
\]

Every conditional arm probability in this formula is explicitly an original-law child probability, evaluated at histories drawn with the unchanged \(\alpha_t^2\)-biased source law. It is not asserted to equal an arm probability conditioned additionally on \(A\).

For a bounded version, put \(Z_t=\mathcal K_t\) at allocation queries, \(Z_t=\theta_t\) at eligible edge queries, and \(Z_t=0\) at deterministic queries or omitted choices. Since \(0\le Z_t\le1\), \(\alpha_t\le1\), and \(1-p_t\le1\), (17) implies

\[
\boxed{
\delta\ge
\frac{\mathcal J}{q_{34}}\,
\min\{a_\beta^6,c_\beta\}\,\mathbb E_\Pi Z_t.
}
\tag{18}
\]

All four marks remain independently drawn with their original weights before conditioning on \(A\). The first normalizer is exactly \(q_{12}\) in that source law, and the last two marks and \(q_{34}\) in (17)–(18) are unchanged. No source coordinate has been replaced by the auxiliary pivot or connector neighbors.

If \(\mathcal J=0\), the accepted drift equality and zero query biases give \(\delta=0\); there is no need to define \(\Pi\). When \(\mathcal J>0\), small \(\delta\) forces the bounded arm functional \(Z_t\) to have small average under this actual query-weighted law. A lower estimate for that average remains a geometric problem.

## Critical passage and scope

Keep the original finite source profiles fixed and exhaust the critical free state on \(\mathbb Z^3\). The [accepted nonpercolation theorem](colored-cluster-nonpercolation.md) makes the full clusters of both colors finite almost surely. This probability-one event survives conditioning on any positive finite legal history. The theorem gives joint total-variation convergence for any fixed finite family of typed root clusters, also jointly with fixed local history events. Connections and disconnections are passed using this total-variation statement.

For a fixed legal history and an allocation query, the contact kernel in (7) is a bounded function of the minus root clusters and the finitely many neighbors of the queried vertex. For a fixed edge query and chosen pivot, \(I\) and the arm parts of \(E_a\) are bounded functions of finitely many typed root clusters, while the pivot-isolation requirement is local. Their joint probabilities with the history therefore converge. A fixed finite candidate family also passes through its maximum; no maximization over infinitely many pivots is needed. Original nondegenerate query probabilities remain positive by the established legal-history finite-energy bound. Whenever \(\alpha>0\), (15) also guarantees the positive denominator defining \(\theta\).

Thus the finite conditional inequalities (7), (14)–(16) pass to the actual critical conditional histories. This does not require an infinite-volume partition function for the modified graphs, convergence of a disintegration by the entire allocation, or an infinite sum over counterfactual pivot domains. The exact covariance and partition calculations above are finite derivations of inequalities involving the actual limiting events.

For an almost-surely terminating legal critical policy, apply those conditional inequalities on each finite history, then sum the nonnegative query contributions. The accepted actual-source drift identity and query budget justify (17)–(18) directly, without a finite expected exploration time. A standard complete-root-cluster policy terminates almost surely by nonpercolation.

At the original critical source geometry, with union-of-supports maximum-norm diameter at most \(C_0R\) and first-pair \(\ell^1\) separation at least \(\rho R>0\), the existing result \(\mathcal J\asymp\log R\) identifies the remaining sufficient target as an arm average of order \(q_{34}/\log R\). The present note proves the response comparison leading to this target; it does not prove that the required arm events occur with that frequency. The volume limit is taken with the original source scale fixed before \(R\) grows.

The arm factor cannot be removed from a history-uniform edge bound. For example, a legal policy can first reveal all allocations in a finite box, then query uncertain plus edges before source certification. Given that complete allocation, the minus partner law is independent of all plus edges, so \(d_e=0\), even though a source-pivotal plus query can have \(\alpha_e>0\). Accordingly (18) is a certificate for the specified arm functional, not a positive lower bound uniform over all policies.

## Source and review

This complete proof was transferred from [the research source](../msg/legal-query-arm-response.md), preserving every equation and proof step.

The research lead requested a new lower response under the actual source-query bias. The author derived and checked the exact allocation-transport and FK-star split, the contact-multiplicity kernel, and the legal-history and critical passages. One contributing calculation independently checked that star kernel and its actual biased-history consequence. Another derived the eligible-edge likelihood, the isolated-pivot lower event, and the source-bias cancellation. The author independently reconstructed their conditional covariance, insertion ratios, constants, and event normalization. The coordinating contributor independently checked the full star kernel, the edge bias inequality, and the complete one-pivot calculation before the proof was written.

These are development contributions. The completed [fresh nonparticipant source review](../msg/legal-query-arm-response-review.md) accepts equations (1)–(18) and their stated finite-volume and critical consequences, with no mathematical correction. The older pure-allocation certificate and source-drift theorem remain accepted inputs; no new macroscopic deficit or critical arm-frequency estimate is claimed. The completed [canonical correspondence and pointer audit](../msg/legal-query-arm-response-review.md#canonical-correspondence-and-pointer-audit) also accepts the transfer and the exact arm-response pointer.
