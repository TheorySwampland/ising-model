# Independent review of the native first-exit flux, Hardy audit and deletion potential

Research date: 2026-10-06 UTC. Reviewer: radial branch, independent unit 3.3.2, batch 15. The complete three staged documents below were read and reconstructed analytically. The first-exit theorem, the Hardy adoption audit, and the subsequent deletion-potential addendum are accepted within their stated scopes. No mathematical correction is requested.

The new native content is a strict first-exit flux surplus, its exact continuation-loss decomposition, a history-dependent IIC exit recursion, and a potential bound for finite deletions. These results do not prove a scalar scale recursion with a summable correction. The original fixed pure-power, all-real-mesh, non-Gaussian conformal-field target remains open.

## 1. Reviewed bytes and source scope

| Staged document, all in /workspace/scratch/721cd34a7607/ | Bytes | SHA256 | Computed Git blob |
|---|---:|---|---|
| batch15-amplitude-first-exit-flux.md | 24538 | 4190d50403616063c2a45bc2816fdaeb56f40dd59e05658a01e5a977cdb2a694 | a357ff0c805537def97466337fc055883bb03897 |
| batch15-amplitude-hardyaudit.md | 12189 | f744d51ea003af34d6cd18a00354578fb07122378f8d7cc549b67b7f77459584 | a70be4037516c65b9fbe33014f6f826e7b38e5bf |
| batch15-amplitude-deletion-potential.md | 10782 | 8d3489fab7bfffcc6313d95dc3fb762f7979541d9ecc43f947b6d2aa01166ded | b1637ba8ca7d3910f3b9879e1c89f98625366a9e |

The first two freezes were confirmed directly with the author. The Hardy audit's only preceding correction removed a comma in the exponent of its quotation of the primary bubble bound; the final bytes above were read. The later deletion-potential addendum leaves the PF and Hardy documents unchanged.

The complete peer Hardy author and review were also read:

| Repository source within peer 3.3.3/work/ | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| critical-bubble-hardy-growth.md | 10546 | fc7b6a9e885b49b49d32bb7dbfece789aa22b1da | 3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669 |
| review-critical-bubble-hardy-growth.md | 17201 | 1ac8e108bdd66cf4eb26aabae48a1ec70af15276 | eb0e9f21c17d3082131113f2e1d7cc3785827ce571db237daff74fa3b6529b25 |

Both are associated with checkpoint 6a427f00b537682e2eef2cadf3c0a1dd7f38467f by the independently fetched nontruncated tree, and their local copied bytes match. The copy paths and own-source fingerprints are recorded in batch15-radial-sources.json.

Additional full native reads for this review were work/review-source-normalized-return-flux.md, work/massive-green-covariance-boundary.md and work/green-localization-critical-flux.md. Complete peer adaptive-spectral-regularity.md had already been read in this branch; its §§1–4 were reconstructed again for the fixed-shift ratio. The original source-normalized-return-flux.md was also fully read. The relevant finite backbone arguments are repeated and independently checked in §§2–3 below.

The current IIC zero-edge formula is proved below from the fixed-cylinder primary theorem. The older full root-edge Poisson marginal is acknowledged as prior native work; this review does not adopt any additional assertion about its whole colored local law merely from that attribution. Likewise, the scalar EB construction underlying the massive-Green example was not newly reread as a separate file. The needed coefficients, kernel estimates, DCP-form check and two ratio subsequences are fully present in the massive-Green manuscript and were checked there.

The primary read scopes are recorded in §10. Neither the author's provenance statements nor another review's acceptance are treated as substitutes for the reconstructions here.

## 2. Finite prefixes and complete integer normalization

Fix a finite set \(S\ni0\), a finite graph \(\Gamma\) containing \(S\) and its neighbors, and a target \(z\notin S\). In a current with sources \(0z\), the deterministic exploration follows the first untested odd edge at its endpoint and records preceding failed even tests. Deleting the traversed odd trail changes the source parity to its endpoint and \(z\); removing tested-even edges changes no parity. Since \(z\notin S\), the exploration cannot stop inside \(S\).

A vertex can be revisited, but an edge cannot. Every traversed edge before the last belongs to \(E(S)\), and the final one is a cut edge. Every tested edge belongs to \(E(S)\cup\partial_E S\). Thus there are at most \(|E(S)|+1\) traversed edges, and the set of possible traversed trails is finite. Given the trail and deterministic ordering, the tested-even set is fixed. This proves that the complete prefix family \(\mathcal D(S)\) is finite independently of the target.

The integer counts on the explored edges remain unbounded. If \(T_\delta\) is the traversed set and \(K_\delta\) includes it and all failed tests, their complete parity sums are
\[
P_\delta=
\prod_{e\in T_\delta}\sinh J_e
\prod_{e\in K_\delta\setminus T_\delta}\cosh J_e.
\]
With \(H_\delta=\Gamma\setminus K_\delta\), exact summation gives
\[
G_\Gamma(0,z)
=\sum_{\delta\in\mathcal D(S)}
P_\delta\frac{Z_{v_\delta z}(H_\delta)}{Z_0(\Gamma)}
=\sum_\delta r_\Gamma(\delta)G_{H_\delta}(v_\delta,z),
\tag{PV1}
\]
\[
r_\Gamma(\delta)=
P_\delta Z_0(H_\delta)/Z_0(\Gamma).
\]
The residual source set is \(v_\delta\triangle z\), not \(0z\). A target-dependent impossible residual sector contributes zero. All current partitions use the same vertices, so no spin-volume factor appears.

Because \(v_\delta\notin S\) has not previously been visited, the entire prefix is also a complete first-target backbone from \(0\) to \(v_\delta\). This assertion uses the outside endpoint. It makes no assumption that the departure vertex \(u_\delta\) was visited for the first time.

For fixed \(K\), the ratio of vacuum partitions is the bounded local spin reweighting
\[
d_K=\left\langle
\exp\!\left[-J\sum_{uv\in K}\sigma_u\sigma_v\right]\right\rangle,
\qquad e^{-J|K|}\le d_K\le1.
\tag{PV2}
\]
At fixed target and prefix, free exhaustion passes this expectation and its corresponding two-point reweighting. Hence
\[
r(\delta)=P_\delta d_{K_\delta}>0,\qquad
G(z)=\sum_{\delta\in\mathcal D(S)}
r(\delta)G^{K_\delta}(v_\delta,z).
\tag{PV3}
\]
All sums are finite at this passage. No global connection event or infinite backbone is being declared continuous.

## 3. The unused-edge comparison is an injection of prefixes

For an edge unused by the traversed trail, differentiation gives exactly
\[
\partial_{J_e}\log r_\Gamma(\delta)=
\begin{cases}
G_{H_\delta}(e)-G_\Gamma(e),&e\notin K_\delta,\\
\tanh J_e-G_\Gamma(e),&e\in K_\delta\setminus T_\delta .
\end{cases}
\tag{PV4}
\]
Both signs are nonpositive by GKS: for the second retain only that edge. Decreasing any unused coupling therefore increases the complete-prefix weight.

Fix an exit edge \(uv\). Keep the induced graph on \(S\) and that edge, and remove every other edge. All removed edges were unused by this prefix. A removed failed test disappears from the ordered list of failures, and a removed untested edge affected no earlier decision. Thus the same traversed trail is a valid complete backbone to the new leaf \(v\) in the reduced graph.

Distinct original prefixes have distinct traversed trails because the exploration is deterministic, and those trails remain distinct after this removal. This is the needed injection; merely comparing a weight without checking its admissibility would not suffice. Summing the larger reduced-graph weights over the image is at most the full pair correlation to the leaf:
\[
\sum_{\delta:\,e_\delta=uv}r_\Gamma(\delta)
\le G_{\Gamma[S]\cup\{uv\}}(0,v)
=tG^S(0,u),\qquad t=\tanh J.
\tag{PV5}
\]
The leaf partition factor cancels after integrating \(\sigma_v\). Revisits to \(u\) cause no error. Summing all exit edges and taking the fixed-source limit proves
\[
\Psi(S):=\sum_\delta r(\delta)\le
\varphi(S):=t\sum_{\partial_E S}G^S(0,u).
\tag{PV6}
\]
This is the native finite free-domain first leg. It is not an arbitrary restriction of the bulk covariance.

## 4. Strict last-edge loss and the fixed-deletion IIC limit

For \(e=uv\), with the original homogeneous edge coupling \(J\) and \(g=G(e_1)\), single-edge removal gives
\[
G^{\{e\}}(v,z)=
\frac{G(v-z)-tG(u-z)}{1-tg}.
\tag{PV7}
\]
The denominator comes from the same reweighting as the numerator. The exact fixed-shift ratio \(G(z-w)/G(z)\to1\) then gives
\[
\lambda=\frac{1-t}{1-tg}
\]
as the far-endpoint ratio of this single-edge-deleted correlation.

GKS supplies \(g\ge t>0\). Conditional on all other spins, the field at one vertex has magnitude at most \(6J\); its disagreement probability with a fixed neighboring spin is at least \((1+e^{12J})^{-1}\). Thus \(g\le\tanh(6J)<1\), so \(0<\lambda<1\).

Every \(K_\delta\) contains its last edge. GKS therefore bounds each deleted continuation in (PV3) above by (PV7). Dividing by \(G(z)\), taking the far target limit, and using finiteness of the family gives
\[
1\le\lambda\Psi(S)\le\lambda\varphi(S).
\tag{PV8}
\]
Equivalently,
\[
\varphi(S)-1\ge\lambda^{-1}-1
=\frac{t(1-g)}{1-t}>0.
\]
This argument does not require the IIC theorem or assume the usual critical flux criterion. It is a strict native improvement by a fixed constant, not a scale exponent.

For the more detailed limiting record, let \(D_K=\{n_e=0\text{ for every }e\in K\}\). Direct finite current partitions give
\[
\frac{G^K(x,z)}{G(x-z)}
=\frac{\mu^{xz}(D_K)}{\mu_0(D_K)},\qquad
\mu_0(D_K)=d_K>0.
\tag{PV9}
\]
The event \(D_K\) is a bounded finite-coordinate zero-count cylinder. Panis's direction-independent single-pair local IIC theorem applies with \(s=t=1\). It proves the existence of
\[
a_K(x)=\frac{\mu_{x\infty}(D_K)}{d_K}\in[0,1].
\tag{PV10}
\]
The endpoint is sent to infinity after fixed \(x,K\) and free exhaustion. This requires no IIC theorem for the modified graph.

For the fixed finite exit family, (PV3) and (PV10) give the exact probability
\[
\pi_S(\delta)=r(\delta)a_{K_\delta}(v_\delta),
\qquad \sum_\delta\pi_S(\delta)=1,
\qquad a_{K_\delta}(v_\delta)\le\lambda.
\tag{PV11}
\]
Finite-family convergence is TV convergence of this finite record. The general allowance for zero amplitudes is necessary: removing all edges incident to \(x\) makes its zero-current cylinder incompatible with IIC root parity. The denominator stays positive.

For one incident edge, \(d_{\{e\}}=\cosh J(1-tg)\), so \(d_{\{e\}}\lambda=e^{-J}\). This independently verifies the cited zero-edge marginal. The full Poisson edge marginal is older native content, not an extra new theorem needed for (PV8).

## 5. Aggregate surplus, uniform cube errors and their limits

Define \(B_v=\sum_\delta r(\delta)G(v_\delta-z)/G(z)\) and similarly \(B_u\). The exact factorization and edge removal give the two nonnegative defects
\[
\mathcal D_S(z)=B_v-1,\qquad
\mathcal E_S(z)=\frac{B_v-tB_u}{1-tg}-1.
\tag{PV12}
\]
Their nonnegativity follows respectively from deletion by \(K_\delta\) and from the comparison \(K_\delta\supset\{e_\delta\}\). At fixed \(S\),
\[
\lim\mathcal D_S(z)=\Psi(S)-1
=\sum_\delta r(\delta)[1-a_{K_\delta}(v_\delta)],
\]
\[
\lim\mathcal E_S(z)=\lambda\Psi(S)-1
=\sum_\delta r(\delta)[\lambda-a_{K_\delta}(v_\delta)]\ge0.
\tag{PV13}
\]
The total loss splits into the unavoidable local last-edge loss \((1-\lambda)\Psi(S)\) and this further nonnegative history loss. No theorem makes the latter small.

For \(S=\Lambda_n\), \(R=\|z\|_\infty\ge6(n+1)\), all endpoint shifts have one-norm at most \(3(n+1)\). The audited relative-gradient estimate gives a common endpoint ratio error \(e^{O_\kappa((n+1)R^{-\kappa})}\), for fixed \(0<\kappa<1/3\). Positivity allows summation before estimating, so the aggregate error is
\[
\left|\mathcal D_{\Lambda_n}(z)-(\Psi(\Lambda_n)-1)\right|
+\left|\mathcal E_{\Lambda_n}(z)-(\lambda\Psi(\Lambda_n)-1)\right|
\le C_\kappa(n+1)R^{-\kappa}\Psi(\Lambda_n)
\tag{PV14}
\]
when the exponent is at most a fixed constant. There is no factor counting possible prefixes.

The cube has \(6(2n+1)^2\) cut edges. Finite-domain GKS and MMS give
\[
\Psi(\Lambda_n)\le\varphi(\Lambda_n)
\le Cn^2q(n)\le C H_n/n\le Cn.
\tag{PV15}
\]
To check the middle step, the cube \(\Lambda_{\lfloor n/3\rfloor}\) has \(cn^3\) vertices for large \(n\), all with one-norm at most \(n\), covariance at least \(q(n)\), and a uniformly positive Gaussian weight in \(H_n\). Bounded radii are absorbed separately. The final inequality is the infrared Gaussian sum.

Thus the absolute error in (PV14) is at most \(C_\kappa n^2R^{-\kappa}\), whereas the error divided by \(\Psi\) is at most \(C_\kappa(n+1)R^{-\kappa}\). This proves exactly the two distinct uniform ranges:

- Absolute aggregate convergence for \(1\le n\le R^\delta\), every fixed \(\delta<1/6\), choosing \(2\delta<\kappa<1/3\).
- Relative aggregate convergence for every fixed \(\delta<1/3\), choosing \(\delta<\kappa<1/3\).

The first range cannot be replaced by the second in an absolute assertion. These are estimates for the two displayed aggregate defects. They are not a growing-window TV theorem for every branch record or a uniform convergence rate for each individual \(a_{K_\delta}\).

## 6. Retained-history recursion and the exact edge response

In the graph with fixed \(K\) removed, a later prefix \(\eta\) adds a finite set \(K_\eta\) and has weight
\[
r^K(\eta)=P_\eta\,d_{K\cup K_\eta}/d_K.
\]
The same fixed finite factorization, divided by the original undeleted far covariance, gives
\[
a_K(x)=\sum_\eta r^K(\eta)
a_{K\cup K_\eta}(w_\eta).
\tag{PV16}
\]
Each shift \(w_\eta-x\) is fixed while taking the endpoint limit. If \(a_K(x)=0\), every positive-weight term on the right is zero. If it is positive, conditioning the original IIC on \(D_K\) is legitimate and yields
\[
p^K(\eta)=r^K(\eta)
\frac{a_{K\cup K_\eta}(w_\eta)}{a_K(x)}
=P_\eta
\frac{\mu_{w_\eta\infty}(D_{K\cup K_\eta})}
     {\mu_{x\infty}(D_K)}.
\tag{PV17}
\]
These probabilities sum to one. Vacuum and amplitude ratios telescope along consistent histories. The state contains the moving root and the entire deleted set, so this is not a scalar recursion for \(G\), \(H_N\) or the Gaussian variance.

The author addendum's exact single-edge response after history is correct. For \(e=uv\notin K\), let \(g_K=G^K(u,v)\). The finite edge-removal formula, followed by the fixed-target ratio limit, gives
\[
a_{K\cup\{e\}}(v)
=\frac{a_K(v)-t a_K(u)}{1-tg_K}.
\tag{PV18}
\]
The denominator is at least \(1-t>0\). It depends on the deleted graph, and the numerator also depends on the ratio of amplitudes at two different roots.

The root investigator requested a further diagnostic, which can be proved directly here. GKS in the \(K\)-deleted graph gives
\[
G^K(u,z)\ge g_KG^K(v,z),\qquad
G^K(v,z)\ge g_KG^K(u,z).
\]
After the same fixed limit, if \(a_K(v)>0\),
\[
\boxed{
g_K\le\frac{a_K(u)}{a_K(v)}\le g_K^{-1},
\qquad g_K\ge t.
}
\tag{PV19}
\]
The last inequality retains just the undeleted edge \(e\). This is stronger than the valid \(t\)-based bounds stated in the addendum. It confirms that iterating the homogeneous factor \(\lambda\) after a nonempty history is not the exact operation. No contraction or rate is inferred from this range.

## 7. Full Hardy reconstruction

The Hardy author H1–H21 and its complete review agree with the amplitude audit. Their input is the unsquared critical DCP bound
\[
c_0\le q(n)
\left[\chi_{4n}+n\sum_{k=0}^{4n}(k+2)q(k)\right]
\quad(n\ge n_0),
\tag{PV20}
\]
together with both MMS directions. The sharp length is infinite at the fixed critical point, so no upper scale restriction remains. Constants include the fixed \(1/\beta_c\) factor.

Put \(a_k=(k+1)q(k)\), and let
\[
K_{nk}=n^{-1}\mathbf1_{\{k\le4n\}},
\quad 1\le n\le N,\quad 0\le k\le4N .
\]
For \(w_j=(j+1)^{-1/2}\), the row bound is
\(\sum_kK_{nk}w_k\le Cw_n\), and the column bound follows from
\[
\sum_{n\ge\max(1,\lceil k/4\rceil)}n^{-3/2}
\le C(k+1)^{-1/2}.
\]
The \(k=0\) column is finite. Weighted row Cauchy–Schwarz followed by these two sums proves \(\|K\|_{2\to2}\le C_H\), with no logarithmic loss.

The upper MMS bound on infinity-norm shells gives
\(\chi_{4n}\le Cn\sum_{k\le4n}a_k\). The other term in (PV20) obeys the same bound. Thus
\[
c_1/n\le q(n)\sum_{k\le4n}a_k
=\frac{a_n}{n+1}\sum_{k\le4n}a_k
\le a_n(Ka)_n.
\]
Summing before using Cauchy–Schwarz gives
\[
c\log N-C\le C_H\sum_{k=0}^{4N}a_k^2.
\tag{PV21}
\]
For the reverse spatial comparison, use one-norm shells, not the former shells. Their cardinality is \(4k^2+2\), their covariances are at least \(q(k)\), and each shell with \(k\le4N\) is contained in \(\Lambda_{4N}\). Therefore
\[
\mathcal B_{4N}\ge\sum_{k=0}^{4N}a_k^2.
\]
Rounding \(N=\lfloor R/4\rfloor\) and retaining the onsite value proves the claimed all-real-radius bound \(\mathcal B_R\ge c\log(2+R)\).

For the annulus, remove columns through \(3r\) and sum rows from \(m\ge\max(n_0,3r+1,2)\) through \(N\). Writing \(A(r)=\sum_{k\le3r}a_k\) and \(E=\sum_{3r<k\le4N}a_k^2\), the exact row split gives
\[
c_1\log\frac{N+1}{m}
\le C_HE+\frac{A(r)}{\sqrt{m-1}}\sqrt E.
\tag{PV22}
\]
Every one-norm shell above \(3r\) lies outside \(\Lambda_r\), hence
\(E\le\mathcal B_{4N}-\mathcal B_r\). Young's inequality yields the stated history bound. The endpoint \(m=N\) is allowed. Cutting only at \(r\) would fail the spatial containment.

Infrared is first needed to simplify \(A(r)\le C(r+1)\). Choosing \(m\asymp(r+1)^2\), then \(N=\lfloor M/4\rfloor\), proves the annular lower bound for each fixed \(\gamma>2\), all sufficiently large \(r\), and every \(M\ge r^\gamma\). The coefficient
\[
\log M-2\log r\ge
\frac{\gamma-2}{\gamma-1}\log(M/r)
\]
has the right direction and threshold. This gives no fixed-ratio annular conclusion at all scales.

The amplitude audit's optional quadratic rearrangement is also valid. Solving (PV22) in \(\sqrt E\), with \(L=\log((N+1)/m)>0\), gives
\[
\mathcal B_{4N}-\mathcal B_r
\ge c\frac{L^2}{L+A(r)^2/(m-1)}.
\tag{PV23}
\]
This retains the same history; it is not an independent input.

Finally, the displacement count in the observation cube gives
\[
\frac{\mathbf1^TC_N\mathbf1}{(2N)^3}
=\sum_zG(z)^2
\prod_{i=1}^3(1-|z_i|/(2N))_+
\ge\mathcal B_N/8.
\tag{PV24}
\]
Its Rayleigh quotient proves the stated operator-norm lower bound. No stronger norm–susceptibility equivalence or additional inner exponent is assumed.

## 8. What the massive-Green comparison does and does not show

The complete massive-Green manuscript explicitly proves its MMS comparisons, infrared upper bound and the same unsquared form (PV20). Its adjacent-mass check is
\[
q_*(n)\ge c a_{j+1}/n,\qquad
J_*(4n)\ge c a_jR_j,\qquad
a_ja_{j+1}R_j\ge1/3
\]
when \(R_j\le n<R_{j+1}\). Bounded smaller integers are absorbed by positivity. Thus the entire Hardy deduction just reconstructed applies to that covariance, with its own actual inner history.

The same full manuscript proves the two distinct Gaussian ratio limits using the massive-kernel limits \(H_R(N)/N^2\to2\) for \(N/R\to0\) and \(H_R(N)/R^2\to1\) for \(R/N\to0\), and geometrically negligible neighboring masses. The complete shell and mixture estimates were read, including the portions initially omitted by a combined tool display and then reread separately. The Hardy consequence is therefore compatible with those already constructed scale oscillations.

This is a logical implication from old covariance assumptions, not a claim that the constructed covariance is Ising. The separate full native localization manuscript defines its masswise Dirichlet family and proves the exact cut identity
\[
\sum_{\partial_E S}Q_D^S(0,u)/D
=D^{-1}\int E_0e^{-m^2\tau_S}\,\mu(dm).
\]
For an atomless mass measure at zero, this tends to zero on growing cubes. It fails the actual Ising finite free-cut condition. Its uniform bulk bound is at most \(C H_*(n)/n^2\), and bounded changes from diagonal normalization do not remove that failure. The divergent Neumann zero mode is a different localization operation.

Consequently neither the Green comparison nor this review refutes the original Ising target. The PF strict lower constant strengthens the demonstrated mismatch of that particular finite-domain realization. It supplies no missing scale dependence or scalar amplitude Cauchy estimate.

## 9. Independent check of the new deletion-potential addendum

For an edge coupling \(s\) being reduced from \(J\) to zero, the finite spin derivative is
\[
\partial_s G_s(x,z)
=\langle\sigma_x\sigma_z\sigma_u\sigma_v\rangle_s
-G_s(x,z)G_s(u,v).
\]
GKS gives the nonnegative sign. The fourth Ursell inequality gives the upper bound
\[
G_s(x,u)G_s(z,v)+G_s(x,v)G_s(z,u).
\tag{PV25}
\]
For coincident labels this follows by the unit-spin reduction; for disconnected or zero-coupling graphs it follows by continuity of the complete finite spin sums. No division by a potentially zero pair partition is needed.

Bound each factor in (PV25) by its original undeleted finite-graph covariance, integrate one edge at a time, and then exhaust free volume with \(K,L,x,z\) fixed. Divide by the positive undeleted \(G(x-z)\), and only then send \(z\) to infinity. The fixed-shift ratios tend to one in this finite sum. This proves exactly
\[
\boxed{
0\le a_K(x)-a_L(x)
\le J\sum_{\{u,v\}\in L\setminus K}
[G(x-u)+G(x-v)]
\quad(K\subset L).
}
\tag{PV26}
\]
There is no infinite-volume differentiation. With infrared, this yields
\[
1-a_K(x)\le
\min\{1,\,2JC_{\rm IR}|K|/(1+d(x,K))\}.
\tag{PV27}
\]
Its constants are uniform over finite \(K\); the amplitude for each finite \(K\) is defined first.

The positivity criterion is valid. If \(x\) lies in a finite component of the deterministic graph with \(K\) removed, its correlation with a sufficiently remote target is zero by zero-field factorization. Conversely, an infinite component contains a vertex \(y\) far enough from \(K\) that (PV27) gives \(a_K(y)\ge1/2\). A finite surviving path of length \(\ell\) from \(x\) to \(y\) gives \(G^K(x,y)\ge t^\ell\), and GKS gives
\[
G^K(x,z)\ge G^K(x,y)G^K(y,z).
\]
The fixed far limit then gives \(a_K(x)\ge t^\ell/2>0\). This uses a surviving path, not an unproved finite-energy statement for a conditioned IIC.

For a cube first-exit prefix, all deleted edges lie in \(E(\Lambda_n)\cup\partial_E\Lambda_n\). Its exact cardinality bound is
\[
|K_\delta|\le6n(2n+1)^2+6(2n+1)^2
=6(n+1)(2n+1)^2=M_n.
\]
The first outside endpoint has one coordinate equal to \(n+1\) or \(-n-1\). Its outward ray uses only edges with both endpoints outside the cube and therefore avoids every tested or traversed edge. At distance \(\ell\) along the ray it is at least distance \(\ell\) from every endpoint of \(K_\delta\). Taking \(\ell_n=\lceil4JC_{\rm IR}M_n\rceil\) proves the uniform lower bound
\[
a_{K_\delta}(v_\delta)\ge\tfrac12t^{\ell_n}>0.
\tag{PV28}
\]
Every admissible finite cubic prefix consequently has positive IIC branch mass. The cost is exponential in a cubic edge count; no useful scale contraction follows from it.

For an old history confined to \(\Lambda_{n+1}\), at a later root of radius \(R\ge2(n+1)\), the potential bound gives \(1-a_K(x)\le C(n+1)^3/R\), uniformly over all such old histories. This is meaningful when the root is sufficiently far from the old deleted set. It does not estimate \(a_{K\cup K_\eta}(w)\) in the next exit kernel, because the new deletion lies near the new root. The monotonicity direction leaves that fresh loss unbounded below by the old-history estimate.

The complete DP1–DP19 addendum is accepted. The history-adjusted edge identity was checked in (PV18) and its optional stronger GKS ratio in (PV19). No original PF or Hardy source was changed by this review.

## 10. Primary checks, limit order and remaining target

The following primary scopes were read directly in this branch during this continuation:

- [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2): Definition 1.1 and \(L(\beta_c)=\infty\); Theorem 1.3 with its complete derivation (1.13)–(1.19); the complete Theorem 1.8 proof and Remark 1.9. The remark concerns \(\mathcal B_{16n}^2\), whereas the peer Hardy conclusion concerns \(\mathcal B_R\). The reflected-current input behind Theorem 1.3 remains the existing native/primary theorem; this review does not claim a fresh complete reconstruction of all of primary §2.
- [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): the finite switching and Ursell formulas (3.6)–(3.11); Proposition 5.3, especially its actual quadratic mass (5.16) and positive spectral representation (5.17); and complete Appendix A.3 through the transfer and finite-transverse passage (A.31). The unwarranted off-axis positive-measure shorthand is replaced by \(q(j)+G((j,x_\perp))\). Its decrease is positive and dominates the needed off-axis decrement. The printed general mass bound (A.21) is not used: the two-site quadratic mass is \(2+2G(x_\perp)\), not at most two. In the finite Ising transfer matrix, tensor positivity of the matrices \(e^{Jss'}\), conjugated by a positive transverse diagonal, independently supplies the required positive spectrum.
- [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1): the current definitions and Theorem 2.4, and complete §3.1, including the endpoint-Cauchy construction and (3.1)–(3.9). The earlier annular audit in this same branch also checked the full §5 decoupling and endpoint-weight proof. Here only the ordinary single-current local IIC conclusion for fixed zero-count cylinders is used. No \(d\ge4\) IIC geometry statement is applied in dimension three.

All limits preserve their order: complete finite current sums first; fixed finite edge deletions and fixed source endpoints during free exhaustion; fixed \(K,x\) or fixed finite prefix family during the far-endpoint limit; then deterministic choices of growing cubes for the explicitly uniform aggregate inequalities. The potential proposition quantifies uniformly over the already defined family of finite-deletion amplitudes. It does not interchange a growing-deletion set with the primary endpoint limit.

The retained variance identity has an exponentially small lattice alias in its relation to \(N^3H_N\). The scale derivative uses the exact \(k_N=\tfrac12\partial_{\log N}\log V_N\). A finite nonzero pure-power amplitude still requires convergence of its centered logarithmic primitive. None of (PV8), (PV13), (PV16), or (PV26) bounds that signed primitive.

Root requested this independent check after its own PF review and asked specifically about unused-edge injection, finite families versus unbounded counts, strictness, fixed-cylinder IIC scope, the two growing-window exponents and the history-adjusted edge identity. The author subsequently supplied the deletion-potential addendum, which was fully reviewed separately above. This is an independent mathematical reconstruction inside the same collaboration, with that exchange disclosed.

No mathematical executable, finite-graph enumeration, current cutoff, simulation or numerical extrapolation was used. Metadata checks identify the reviewed bytes only. This reviewer wrote only new batch15-radial scratch documents and records; no author, peer, canonical or existing repository file was edited.
