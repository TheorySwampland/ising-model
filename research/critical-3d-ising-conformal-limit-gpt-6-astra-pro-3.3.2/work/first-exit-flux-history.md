# Native first-exit flux, its last-edge loss, and the retained history

Research batch 15, 2026-10-06 UTC. Repository source checkpoint: `6a427f00b537682e2eef2cadf3c0a1dd7f38467f`. This is a scratch manuscript for independent unit 3.3.2. No pre-existing repository file is modified. All spin and current laws below concern the prescribed critical, zero-field, unit-coupling nearest-neighbor Ising free state on Z³, or its explicitly stated finite edge deletions. The original fixed-power conformal-limit proposition remains open.

The new native result is a strict first-exit flux bound and an exact decomposition of its surplus. The one-edge deletion identity and the incident-edge IIC Poisson marginal are existing algebra and existing own-unit results; they are not counted as new. Their use on every final edge of a complete exit-prefix family gives the flux consequence below. The root investigator suggested identifying each fixed deletion response through the local IIC zero-current cylinder after the initial aggregate flux calculation was communicated. This collaboration is recorded explicitly.

## 1. Quantities and conclusions

Write

\[
G(x)=\langle\sigma_0\sigma_x\rangle,\quad
J=\beta_c,\quad t=\tanh J,\quad g=G(e_1),\quad
\lambda=\frac{1-t}{1-tg}.
\tag{PF1}
\]

The constants satisfy \(0<t\le g<1\), and therefore \(0<\lambda<1\). For a finite set \(S\ni0\), let \(\mathcal D(S)\) be the finite family of first-exit odd-backbone prefixes, defined precisely in Section 2. A prefix \(\delta\) ends with a cut edge \(e_\delta=u_\delta v_\delta\), with \(u_\delta\in S\), \(v_\delta\notin S\). It determines a finite set \(K_\delta\) of traversed and tested-even edges. Let \(r(\delta)>0\) be its complete, vacuum-normalized backbone weight and set

\[
\Psi(S)=\sum_{\delta\in\mathcal D(S)}r(\delta),\qquad
\varphi(S)=t\sum_{(u,v)\in\partial_E S}G^S(0,u).
\tag{PF2}
\]

Here \(G^S\) is the finite free Ising covariance in the original induced graph on \(S\). Every cut edge is counted once with its inside endpoint first. The new conclusion is

\[
\boxed{
\frac{1-tg}{1-t}=\lambda^{-1}
\ \le\ \Psi(S)\ \le\ \varphi(S)
\qquad(S\subset\mathbb Z^3\text{ finite},\ 0\in S).
}
\tag{PF3}
\]

In particular the native finite free-cut flux has a fixed positive surplus over one:

\[
\boxed{\varphi(S)-1\ge\frac{t(1-g)}{1-t}>0.}
\tag{PF4}
\]

No numerical value of the critical coupling or of \(g\) is used. This is a constant improvement of the already retained critical criterion, not an exponent estimate.

For any finite edge set \(K\), denote by \(G^K(x,z)\) the infinite-volume free covariance with precisely those edges removed. The fixed-deletion amplitude exists:

\[
a_K(x):=\lim_{\|z\|_\infty\to\infty}
\frac{G^K(x,z)}{G(x-z)}
=\frac{\mu_{x\infty}(n_e=0\ \forall e\in K)}
       {\mu_{\varnothing}(n_e=0\ \forall e\in K)}
\in[0,1].
\tag{PF5}
\]

Only the ordinary single-current local IIC is used here. A zero value is allowed. For a fixed \(S\), the limiting first-exit branch law is the genuine probability

\[
\boxed{
\pi_S(\delta)=r(\delta)a_{K_\delta}(v_\delta),\qquad
\sum_\delta\pi_S(\delta)=1.
}
\tag{PF6}
\]

Every branch has the last-edge bound

\[
0\le a_{K_\delta}(v_\delta)\le a_{\{e_\delta\}}(v_\delta)=\lambda.
\tag{PF7}
\]

The bare prefix weights therefore have mass at least \(\lambda^{-1}>1\); the deleted-domain continuation factors reduce them to a probability. They cannot be omitted from an attempted scale recursion.

## 2. A finite family despite unbounded integer counts

Begin in a finite free graph \(\Gamma\) containing \(S\), every lattice neighbor of \(S\), and a target \(z\notin S\). Use one fixed deterministic ordering of the nearest-neighbor edges. In a current with sources \(\{0,z\}\), follow the first unexplored odd edge at the current endpoint, testing earlier unexplored candidates for even parity. Continue until first leaving \(S\). Traversed edges are removed from further exploration; tested-even edges are removed as well.

The current odd subgraph has odd-degree vertices exactly \(0,z\). After a used trail is deleted its endpoint and \(z\) are the remaining odd vertices, so the exploration cannot get stuck at another vertex. The resulting trail can revisit vertices but not edges. Before the final step every traversed edge is internal to \(S\), and the final traversed edge is a cut edge. No edge at the final outside vertex is tested after stopping.

Thus a prefix uses at most \(|E(S)|+1\) traversed edges. Every edge it tests belongs to \(E(S)\cup\partial_E S\), also finite. The traversal and deterministic rule determine the tested-even set. Consequently \(\mathcal D(S)\) is finite and independent of the distant target. It may include prefixes whose residual source partition is zero for a particular target; those terms simply have zero probability.

Let \(T_\delta\) be the traversed edges, \(K_\delta\) the union of traversed and tested-even edges, and

\[
P_\delta=\prod_{e\in T_\delta}\sinh J
\prod_{e\in K_\delta\setminus T_\delta}\cosh J,
\qquad H_\delta=\Gamma\setminus K_\delta.
\tag{PF8}
\]

Both graphs keep the same vertex set; removal means setting those edge couplings to zero. Summing every allowed integer multiplicity on explored edges gives exactly \(P_\delta\). The traversed trail has parity boundary \(\{0,v_\delta\}\), including if it revisits vertices. Therefore the residual current has source \(\{v_\delta,z\}\), with symmetric difference understood when the points coincide.

Write \(Z_A(\Gamma)\) for the full current partition sum and \(G_\Gamma(x,y)=Z_{xy}(\Gamma)/Z_0(\Gamma)\). Exact positive summation gives

\[
\begin{aligned}
G_\Gamma(0,z)
&=\sum_{\delta\in\mathcal D(S)}
P_\delta\frac{Z_{v_\delta z}(H_\delta)}{Z_0(\Gamma)}\\
&=\sum_{\delta\in\mathcal D(S)}
r_\Gamma(\delta)G_{H_\delta}(v_\delta,z),\qquad
r_\Gamma(\delta)=P_\delta\frac{Z_0(H_\delta)}{Z_0(\Gamma)}.
\end{aligned}
\tag{PF9}
\]

There is no additional spin-volume factor: the two current partition sums refer to the same vertices. The prefix is also a complete first-target backbone from \(0\) to \(v_\delta\), since that outside vertex was not visited earlier. This gives the usual complete-backbone interpretation of \(r_\Gamma\).

No cutoff on current counts, infinite trail, or weak limit of a global connection event has entered (PF9).

## 3. Exhaustion retains the exact deleted graph

For any fixed finite edge set \(K\), put

\[
d_K=\left\langle\exp\left[-J\sum_{uv\in K}\sigma_u\sigma_v\right]\right\rangle.
\tag{PF10}
\]

For finite \(\Gamma\) the same expectation equals \(Z_0(\Gamma\setminus K)/Z_0(\Gamma)\), by comparing the spin partition sums on the same vertex set. The integrand is bounded and depends on finitely many spins. Free-box exhaustion therefore gives \(d_K\), with

\[
e^{-J|K|}\le d_K\le1.
\tag{PF11}
\]

The upper bound is monotonicity of the positive current partition sum under deletion. The covariance with those edges removed is exactly the local reweighting

\[
G^K(x,z)=\frac{\left\langle\sigma_x\sigma_z
\exp[-J\sum_{uv\in K}\sigma_u\sigma_v]\right\rangle}{d_K}.
\tag{PF12}
\]

For fixed \(x,z,K\), this is the free-box limit of the modified finite graph. Finite GKS implies \(0\le G^K(x,z)\le G(x-z)\), and that comparison passes to this limit. No new critical temperature is assigned to the graph with defects.

It follows that

\[
r(\delta)=P_\delta d_{K_\delta}>0,
\qquad
\boxed{G(z)=\sum_{\delta\in\mathcal D(S)}
r(\delta)G^{K_\delta}(v_\delta,z).}
\tag{PF13}
\]

All limits in this step are at a fixed target and a fixed finite prefix family. The target tends to infinity only later.

## 4. Complete-prefix weights are bounded by the native free-cut flux

The unused-edge monotonicity needed here is reconstructed in full in the own note `work/review-source-normalized-return-flux.md`, (LF3)–(LF5), which was read completely at the present checkpoint. For completeness its short proof is included.

Differentiate the logarithm of the finite weight in (PF9) in a positive unused edge coupling. For an untested unused edge the derivative is \(G_{H_\delta}(e)-G_\Gamma(e)\le0\). For a tested-even unused edge it is \(\tanh J_e-G_\Gamma(e)\le0\). The first assertion is GKS under edge deletion; the second is GKS after retaining only that single edge. Thus decreasing any unused coupling increases the weight.

For a prefix ending through \(uv\in\partial_E S\), retain only the original induced graph \(\Gamma[S]\) and that exit edge. Every deleted edge is unused by the prefix. Its inherited order still produces the same traversed trail: a deleted tested-even edge can only disappear from the list of failed tests, and an untested deleted edge affected no earlier choice. Distinct traversed trails remain distinct. Summing their increased weights is bounded by the complete correlation from \(0\) to the new leaf \(v\). Integrating that leaf spin yields

\[
\sum_{\delta:\,e_\delta=uv}r_\Gamma(\delta)
\le G_{\Gamma[S]\cup\{uv\}}(0,v)=tG^S(0,u).
\tag{PF14}
\]

The departure vertex \(u\) may have been visited earlier; no cut at its first visit is made. It is the outside endpoint \(v\) which is a new first target. Summing (PF14) and then taking the limit proves \(\Psi(S)\le\varphi(S)\).

## 5. The last-edge removal forces a strict gap

Take any lattice edge \(e=uv\) and \(z\notin\{u,v\}\). Using \(e^{-J\sigma_u\sigma_v}=\cosh J(1-t\sigma_u\sigma_v)\) in (PF12) gives the exact identity

\[
\boxed{
G^{\{e\}}(v,z)=\frac{G(v-z)-tG(u-z)}{1-tg}.
}
\tag{PF15}
\]

The factor in the denominator is strictly positive. The fixed-shift critical ratio satisfies

\[
G(z-w)/G(z)\longrightarrow1
\quad(\|z\|_\infty\to\infty)
\tag{PF16}
\]

for every fixed lattice \(w\), independently of direction. Section 8 records the quantitative version actually used, with its full spectral/MMS input audited separately. Thus the ratio of the right side of (PF15) to \(G(v-z)\) tends to \(\lambda\).

Every \(K_\delta\) contains \(e_\delta\). By GKS,

\[
G^{K_\delta}(v_\delta,z)
\le G^{\{e_\delta\}}(v_\delta,z).
\]

Insert this in (PF13), divide by \(G(z)>0\), use (PF15), and let the target tend to infinity. The family is finite, so

\[
1\le\sum_\delta r(\delta)
\lim_{\|z\|\to\infty}
\frac{G(v_\delta-z)-tG(u_\delta-z)}{(1-tg)G(z)}
=\lambda\Psi(S).
\tag{PF17}
\]

This proves (PF3)–(PF4) without using an IIC theorem. In particular the strict lower bound is not a circular consequence of the usual critical flux criterion.

To check strictness without any low-temperature assertion, GKS on a single edge gives \(g\ge t\). Given every spin other than \(\sigma_0\), the conditional field at \(0\) has magnitude at most \(6J\). Its chance of disagreeing with the fixed neighboring spin is at least \((1+e^{12J})^{-1}\). Hence \(g\le\tanh(6J)<1\). This proves \(0<\lambda<1\).

## 6. Fixed deletions have a genuine IIC amplitude

Let \(D_K=\{n_e=0\text{ for every }e\in K\}\) in the ordinary integer-current space. At fixed finite volume,

\[
\mu_\Gamma^{xz}(D_K)=\frac{Z_{xz}(\Gamma\setminus K)}{Z_{xz}(\Gamma)},\qquad
\mu_\Gamma^\varnothing(D_K)=\frac{Z_0(\Gamma\setminus K)}{Z_0(\Gamma)}.
\]

Consequently free exhaustion, still at fixed \(x,z,K\), gives

\[
\boxed{
\frac{G^K(x,z)}{G(x-z)}
=\frac{\mu^{xz}(D_K)}{\mu^\varnothing(D_K)},
\qquad \mu^\varnothing(D_K)=d_K>0.
}
\tag{PF18}
\]

Panis, arXiv:2406.15243v1, Theorem 3.1(3.1), applies to \(s=t=1\) and every bounded local ordinary-current event in dimension three. Its Theorem 2.4(2.9) controls all local events uniformly, and the full Section 3.1 endpoint-Cauchy proof was freshly checked. Since \(D_K\) is a finite-coordinate zero-count cylinder, its numerator converges to \(\mu_{x\infty}(D_K)\), proving (PF5). The current counts are never replaced by supports or by parities. The original measure is the free-box current limit specified in the primary definitions.

Finite GKS gives \(0\le a_K(x)\le1\). It also gives the useful, but fixed-root, monotonicity

\[
K\subset L\quad\Longrightarrow\quad a_L(x)\le a_K(x).
\tag{PF19}
\]

Zero cannot be excluded in general. If \(K\) contains all edges incident to \(x\), then the IIC root has odd source parity, while \(D_K\) forces it even; therefore \(a_K(x)=0\). The denominator remains positive. This is an actual-model example, not a comparison covariance. It does not show that a first exit from a cube has zero amplitude.

For an edge incident to the root, (PF15) gives \(a_{\{e\}}(v)=\lambda\). Equivalently, \(\mu_{v\infty}(n_e=0)=e^{-J}\). The latter identity is already part of the retained exact IIC \(\operatorname{Pois}(J)\) root-edge marginal in `local-odd-field-projection.md`, as explicitly recorded in the completely reread `review-root-source-palm.md`. It is cited here only to locate overlap. The strict exit-flux consequence uses all prefixes and was not present in the inspected earlier flux proof.

Divide (PF13) by \(G(z)\). Its branch probabilities are

\[
\pi_{S,z}(\delta)=r(\delta)
\frac{G^{K_\delta}(v_\delta,z)}{G(z)},\qquad
\sum_\delta\pi_{S,z}(\delta)=1.
\tag{PF20}
\]

Equations (PF5) and (PF16) show convergence to (PF6). Since the branch family is finite, this is also total-variation convergence of that finite record. These limits can alternatively be obtained by viewing the stopped-prefix event as a bounded cylinder of the pair current. No nonlocal current connectivity limit is needed.

## 7. The surplus is exactly a positive continuation loss

For \(z\) outside the fixed set and its neighbors, define two nonnegative quantities:

\[
\begin{aligned}
\mathcal D_S(z)&=\sum_\delta r(\delta)
\frac{G(v_\delta-z)-G^{K_\delta}(v_\delta,z)}{G(z)},\\
\mathcal E_S(z)&=\sum_\delta r(\delta)
\frac{G^{\{e_\delta\}}(v_\delta,z)-G^{K_\delta}(v_\delta,z)}{G(z)}.
\end{aligned}
\tag{PF21}
\]

Both signs follow from GKS in the precisely specified deleted graphs. Put

\[
B_v(S,z)=\sum_\delta r(\delta)G(v_\delta-z)/G(z),\qquad
B_u(S,z)=\sum_\delta r(\delta)G(u_\delta-z)/G(z).
\]

Exact factorization and one-edge removal give

\[
\boxed{
\mathcal D_S(z)=B_v(S,z)-1,\qquad
\mathcal E_S(z)=\frac{B_v(S,z)-tB_u(S,z)}{1-tg}-1.
}
\tag{PF22}
\]

Consequently

\[
\begin{aligned}
\lim_{\|z\|\to\infty}\mathcal D_S(z)
&=\Psi(S)-1
=\sum_\delta r(\delta)[1-a_{K_\delta}(v_\delta)],\\
\lim_{\|z\|\to\infty}\mathcal E_S(z)
&=\lambda\Psi(S)-1
=\sum_\delta r(\delta)[\lambda-a_{K_\delta}(v_\delta)]\ge0.
\end{aligned}
\tag{PF23}
\]

The total surplus has the explicit decomposition

\[
\Psi(S)-1=(1-\lambda)\Psi(S)
+\sum_\delta r(\delta)[\lambda-a_{K_\delta}(v_\delta)].
\tag{PF24}
\]

The first term is an unavoidable local last-edge loss. The second retains every further deletion in the path and its failed-edge tests. In particular, a claim that the unadjusted continuation loss tends to zero along expanding cubes is false: it is at least \(\lambda^{-1}-1>0\) in (PF23). No positive lower bound or vanishing theorem for the second term is supplied.

## 8. Quantitative control for the native cubes

The fully inspected peer `adaptive-spectral-regularity.md`, Sections 1–4, proves for every fixed \(0<\kappa<1/3\)

\[
|\log G(x+w)-\log G(x)|
\le C_\kappa\|w\|_1\|x\|_\infty^{-\kappa},
\qquad \|w\|_1\le\tfrac12\|x\|_\infty,
\tag{PF25}
\]

after a fixed large-distance threshold. Its proof uses the actual MMS bounds \(q(\|x\|_1)\le G(x)\le q(\|x\|_\infty)\), \(cn^{-2}\le q(n)\le Cn^{-1}\), coordinate/diagonal reflection monotonicity, and the positive quadratic transverse spectral test \(q(j)+G((j,x_\perp))\). It does not assume a positive measure for an individual off-axis entry. The integer interpolation and the \(n-1\) floor buffer were rechecked. The primary spectral statement is ADC v4 Proposition 5.3(5.16)–(5.17); its quadratic mass, rather than the inappropriate general mass bound printed in Appendix A.3, is used. No continuum derivative or critical exponent is assumed.

Set \(S=\Lambda_n\), with integer \(n\ge1\), and \(R=\|z\|_\infty\). All endpoints \(u_\delta,v_\delta\) have one-norm at most \(3(n+1)\). Suppose \(R\ge6(n+1)\), and put \(\epsilon=C_\kappa(n+1)R^{-\kappa}\). Equation (PF25) gives

\[
e^{-\epsilon}\Psi(\Lambda_n)
\le B_u(\Lambda_n,z),B_v(\Lambda_n,z)
\le e^{\epsilon}\Psi(\Lambda_n).
\tag{PF26}
\]

From (PF22), if \(\epsilon\le1\),

\[
\begin{aligned}
&|\mathcal D_{\Lambda_n}(z)-(\Psi(\Lambda_n)-1)|\\
&\quad+|\mathcal E_{\Lambda_n}(z)-(\lambda\Psi(\Lambda_n)-1)|
\le C_\kappa(n+1)R^{-\kappa}\Psi(\Lambda_n).
\end{aligned}
\tag{PF27}
\]

This bound has no sum over the number of possible prefixes. Positivity allowed all endpoint errors to be bounded by their common relative bound before summing.

There are exactly \(6(2n+1)^2\) cut edges of \(\Lambda_n\). Every internal endpoint has infinity-norm \(n\), so finite-volume GKS and MMS give

\[
\Psi(\Lambda_n)\le\varphi(\Lambda_n)
\le Cn^2q(n)\le C\frac{H_n}{n},\qquad
H_n=\sum_xG(x)e^{-|x|^2/(4n^2)}.
\tag{PF28}
\]

For the last comparison, retain the cube of radius \(\lfloor n/3\rfloor\) in \(H_n\), use its lower Gaussian weight and the lower MMS bound \(G(x)\ge q(n)\); bounded \(n\) are absorbed in the constant. Thus the right side of (PF27) is at most

\[
\boxed{C_\kappa H_nR^{-\kappa}\le C_\kappa n^2R^{-\kappa}.}
\tag{PF29}
\]

The second inequality is the native infrared Gaussian sum bound. For every fixed \(\delta<1/6\), choose \(2\delta<\kappa<1/3\): (PF27) converges to zero absolutely and uniformly for \(1\le n\le R^\delta\). The error divided by \(\Psi(\Lambda_n)\) converges uniformly for every \(\delta<1/3\), choosing \(\delta<\kappa<1/3\). Each \(\Psi(\Lambda_n)\) and its fixed-domain limiting defect were defined before selecting a growing window.

These statements concern the aggregate two positive defects in (PF21). They do not give a polynomial rate for every individual branch amplitude, nor for an entire growing-current record. At comparable scales \(n\asymp R\), the estimate gives no small error.

## 9. There is an exact recursion only when the deleted history is retained

Fix a finite deleted set \(K\), a root \(x\), and a finite observation set \(T\ni x\). Explore a first-exit prefix \(\eta\) in the graph with \(K\) deleted, using the inherited order and ignoring those edges. Let its endpoint be \(w_\eta\), and let \(K_\eta\) be its newly traversed/tested set, disjoint from \(K\). The same finite derivation gives weights

\[
r^K(\eta)=P_\eta\frac{d_{K\cup K_\eta}}{d_K}
\]

and, after the two fixed limits,

\[
\boxed{
a_K(x)=\sum_\eta r^K(\eta)a_{K\cup K_\eta}(w_\eta).
}
\tag{PF30}
\]

To see the limit precisely, divide the finite factorization for \(G^K(x,z)\) by the undeleted \(G(x-z)\), use (PF5) for each fixed finite union, and use (PF16) for each fixed shift \(w_\eta-x\). The family is finite. Equation (PF30) also holds when its left side is zero; then every positive-weight child amplitude is zero.

If \(a_K(x)>0\), the conditional IIC law given \(D_K\) exists and its exit probabilities are

\[
\boxed{
p^K(\eta)=r^K(\eta)\frac{a_{K\cup K_\eta}(w_\eta)}{a_K(x)}
=P_\eta\frac{\mu_{w_\eta\infty}(D_{K\cup K_\eta})}
                  {\mu_{x\infty}(D_K)}.
}
\tag{PF31}
\]

They sum to one. At finite target, conditioning the current on \(D_K\) is exactly the current in the deleted graph; the limiting conditioning is legitimate only because its limiting probability is positive. Equation (PF31) records that condition explicitly.

Concatenating consistent prefixes telescopes the vacuum ratios \(d_{K\cup K_\eta}/d_K\), as well as the amplitude ratios in (PF31). This is a valid path recursion on the enlarged state consisting of root plus all deleted history. It is not a scalar recursion for \(G\), \(H_N\), or \(V_N\). The coefficients still depend on the whole previously explored set through a positive IIC deletion probability. The fixed-root monotonicity (PF19) does not order successive transition amplitudes: both the root and the deleted set change, and after recentering the sets need not be nested.

Replacing \(a_{K\cup K_\eta}(w_\eta)\) by one is already contradicted by the last-edge bound. Replacing it by the single-edge constant \(\lambda\) leaves exactly the nonnegative history defect in (PF23), for which no smallness or summability has been proved. An upper bound on the full-space bubble cannot be silently changed into a lower bound for these conditional deletion probabilities; the currently audited bubble result is a lower bound in the first place.

## 10. What the bubble audit changes, and what remains for amplitude

The complete peer Hardy proof and its full review were inspected at their exact checkpoint blobs. Their global logarithmic bubble bound and their annular history inequality are valid. The companion audit reconstructs every step. They are consequences of the unsquared DCP inequality plus MMS (and the infrared upper bound for the simplified annular corollary). They are not independent assumptions added to that input, and no converse equivalence is claimed.

The previously retained massive-Green comparison satisfies precisely those covariance inputs: (MG1), (MG2), and the infrared bound are proved in its completely reread manuscript. It therefore satisfies the new Hardy bubble and history conclusions automatically. Adding those conclusions to the already assumed DCP-form condition does not remove its scale oscillations. That statement concerns the comparison covariance only. Its masswise killed finite-volume family still fails the actual native critical flux; the present strict lower bound merely strengthens that mismatch by a fixed constant.

The finite Ising/current structure gives the additional concrete information (PF3), (PF23), and (PF30). It exposes a persistent normalized continuation loss and a recursion with retained history. It does not control the relevant macroscopic history response. In particular (PF29) is useful only at separated scales. Iterating a fixed loss or a non-small bound at comparable scales does not yield a vanishing correction to a scalar dilation cocycle.

The actual Gaussian normalization still satisfies

\[
V_N=\pi^{3/2}N^3H_N(1+O(e^{-cN^2})),\qquad
\frac12\log\frac{V_N/N^{2\kappa_0}}{V_{N_0}/N_0^{2\kappa_0}}
=\int_{N_0}^N(k_R-\kappa_0)\,\frac{dR}{R}.
\]

A finite nonzero pure-power amplitude needs a finite real limit of this centered primitive for a suitable \(\kappa_0\). Neither the positive defect limit for fixed \(S\), the strict flux lower bound, nor the history recursion yields that Cauchy estimate. To use this route further one must estimate the actual history-dependent transition amplitudes at the growing scale needed for a scalar recursion, preserve their endpoint centering, and prove a summable or compensating signed correction. No such estimate is assumed here, and no claim is made that this is the only possible amplitude mechanism.

The fixed exponent, regular variation, pure-power amplitude, unique full non-Gaussian field law, final OS package, and Möbius covariance all remain open.

## 11. Reading, source scope, and verification

The source record `batch15-amplitude-sources.json` gives exact bytes, SHA256, Git blobs, checkpoint paths, and full versus partial reads. Complete own mathematical files read for this manuscript: `gaussian-amplitude-record.md`, `green-localization-critical-flux.md`, `gaussian-radius-memory.md`, `variance-density-envelope.md`, `massive-green-covariance-boundary.md`, `review-source-normalized-return-flux.md`, and `review-root-source-palm.md`. Complete peer reads: `critical-bubble-hardy-growth.md`, its review, and `adaptive-spectral-regularity.md`. The last peer's later bridge/current-coupling consequences are not needed.

Fresh primary checks: DCP arXiv:2404.05700v2, critical state/sharp length, Theorem 1.3 and its derivation, Theorem 1.8 and Remark 1.9; ADC arXiv:1912.07973v4, Proposition 5.3 quadratic spectral statement and relevant transfer proof; Panis arXiv:2406.15243v1, ordinary-current definitions and finite-source exhaustion, Theorem 2.4 with its dimensional scope, and the full Section 3.1 local-IIC construction. Panis's complete Section 5 mixing proof remains the previously retained theorem input; it was not freshly reconstructed here. No stronger nonlocal IIC theorem, whole-current spatial limit, or d≥4 susceptibility asymptotic is adopted.

No mathematical executable, simulation, or finite current enumeration was used. Python via `uv run` was used only for source-byte metadata. The proof is finite positive summation, exact local spin reweighting, GKS monotonicity, the audited microscopic ratio estimate, and the stated fixed-cylinder IIC limit.
