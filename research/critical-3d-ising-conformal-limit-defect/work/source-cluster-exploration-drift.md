# Positive drift along the original source-cluster exploration

Research date: 2026-10-08. A legal exploration of the original plus cluster gives an exact nonnegative decomposition of the **averaged** deletion-minus-rung gap and a bounded positive functional comparable to the actual deficit. Each drift contribution is the product of the source-induced change in one query probability and the opposite-pair response to that query. The decomposition retains every compatible history implicitly, all four independent source weights, and both original pair normalizers.

The conditional expectation being tracked is the original-law posterior of the minus event, evaluated along source-conditioned histories. The actual source-law posterior remains a martingale. Their difference is an explicit conditional covariance; keeping that difference prevents a false application of FKG to the source tilt.

The full critical cluster is finite by the accepted nonpercolation theorem. The bounded certificate carried by sparse-defect clusters is exponentially negligible, even relative to the actual positive deficit, without any cluster-size moment. Thus the positive certificate can be restricted to the actual high-complexity cluster sector. A further lower estimate on the paired query responses is still needed for a positive macroscopic deficit.

## Original marked law

Let \(G=(V,E)\) be a finite induced cubic graph with free boundary, zero field, and uniform coupling \(\beta\in(0,\infty)\). Use the original two-replica allocation \(\eta\in\{0,1\}^V\) and its plus and minus FK colors. No minus FK edge or replica spin will be queried.

Take four nonzero nonnegative finite weights \(w_i\), and write

\[
W_i=\sum_xw_i(x),\qquad
M_i=\sum_xw_i(x)\sigma_x,\qquad
C_{ij}=\mathbb E(M_iM_j),\qquad
q_{ij}=\frac{C_{ij}}{2W_iW_j}.
\tag{1}
\]

Assume \(q_{12}q_{34}>0\). Independently of the joint-color configuration, draw all four marks with their original product prior

\[
\pi_{\mathbf x}=\prod_{i=1}^4\frac{w_i(x_i)}{W_i}.
\]

In this augmented law, let \(A=A_{x_1x_2}^+\) and \(B=A_{x_3x_4}^-\) be the two connection indicators, including their allocation requirement at repeated marks. Thus \(\mathbb P(A=1)=q_{12}\), \(\mathbb P(B=1)=q_{34}\). Write \(\mathbb P^A=\mathbb P(\,\cdot\mid A=1)\); this is exactly the original marked source law \(\mathbb P^{12,+}\).

The existing joint-color identity gives

\[
\boxed{
\delta:=\frac{-\kappa(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
=1-\frac{\mathbb E^A B}{q_{34}}.
}
\tag{2}
\]

Its derivation and all normalizations are recorded in [the canonical cluster interface](colored-cluster-domain-control.md), equations (16), (18), and (18a).

## Legal history and conditional sign

A deterministic policy may query an unobserved allocation bit. It may query an unobserved plus FK edge only after both endpoint allocation bits have been observed. The next query and the stopping decision may depend on all four fixed marks and the previous answers. A legal history therefore specifies allocation on a set \(K\) and plus bonds on \(H\subset E(K)\). Adaptivity imposes no additional condition beyond its recorded answers.

For such histories, the conditional law of \((\eta,\omega^+)\) is associated. This is the precise conditional statement in [Alcalde López–Heeney–Lis, Lemma 3.3 and Remark 3.4](https://arxiv.org/html/2602.05886v1#S3.SS1), with empty fixed boundary and Ashkin–Teller coupling \(U=0\). Its endpoint-before-edge restriction is essential. The primary statement and its proof were inspected directly; the following specialization also explains the ingredients used here.

If an observed edge has two known plus endpoints, its open state contributes \(2\sinh(2\beta)\) times the constraint that the two plus spins agree, and its closed state contributes \(e^{-2\beta}\), independent of the spins. Thus observed open edges identify spins in the known plus set, observed closed edges delete their plus-spin interaction, and their scalar factors depend only on the history. The remaining allocation weight is a modified ferromagnetic plus partition function times the untouched minus partition function, restricted to the observed allocations. The one-site insertion expansion and GKS make each induced partition function log-supermodular; fixed identifications in the always-present plus set cause no change to this argument. Complementation preserves log-supermodularity. Conditional plus FK has its usual association and is increasing when the remaining plus allocation is enlarged. Combining these facts gives association of \((\eta,\omega^+)\) under the fixed history.

Given the full allocation, the minus FK law is unchanged by any of these queries and remains independent of the plus FK data. Its connection mean

\[
g_{\mathbf x}(\eta)
=\mathbf1_{\{x_3,x_4\in\eta^{-1}(0)\}}
G_{G[\eta^{-1}(0)],\,2\beta}(x_3,x_4)
\tag{3}
\]

is decreasing in \(\eta\), by ferromagnetic domain monotonicity. Consequently, under every legal history, an increasing function of \((\eta,\omega^+)\) has nonpositive covariance with \(B\). This uses the original conditional law, not its source tilt.

Let \(\mathcal F_t\) contain all marks and the first \(t\) answers. Before query \(t+1\), put

\[
a_t=\mathbb E(A\mid\mathcal F_t),\qquad
b_t=\mathbb E(B\mid\mathcal F_t),\qquad
p_t=\mathbb P(\xi_{t+1}=1\mid\mathcal F_t).
\]

For a nondegenerate query, denote the two child means by \(a_t^r,b_t^r\), \(r=0,1\), and define

\[
u_t=a_t^1-a_t^0\ge0,\qquad
d_t=b_t^0-b_t^1\ge0,\qquad
c_t=p_t(1-p_t)u_td_t\ge0.
\tag{4}
\]

The signs follow by applying the conditional association above to the increasing query coordinate and respectively \(A\) and \(-g_{\mathbf x}\). Equivalently, their conditional covariances with the binary coordinate equal \(p_t(1-p_t)u_t\) and \(-p_t(1-p_t)d_t\). For a deterministic query set \(u_t=d_t=c_t=0\); no nonexistent child conditional probability is used.

## Covariance bookkeeping and complete cluster

Define the nonnegative conditional covariance deficit

\[
r_t=a_tb_t-\mathbb E(AB\mid\mathcal F_t)\ge0.
\]

The conditional covariance formula gives the exact recursion

\[
\boxed{
r_t=\mathbb E(r_{t+1}\mid\mathcal F_t)+c_t.
}
\tag{5}
\]

Indeed the covariance of the two child conditional means is \(-c_t\), while the averaged covariance within the children is \(-\mathbb E(r_{t+1}\mid\mathcal F_t)\). This retains both parts of the conditional covariance identity.

For two bounded legal stopping times \(\tau\le\upsilon\), telescoping (5) gives

\[
r_\tau
=\mathbb E\!\left(r_\upsilon+\sum_{t=\tau}^{\upsilon-1}c_t
\,\middle|\,\mathcal F_\tau\right).
\tag{6}
\]

In particular, grouping legal queries into complete-cluster blocks preserves nonnegative averaged contributions. The full transcript must remain in \(\mathcal F_\tau,\mathcal F_\upsilon\). Forgetting boundary allocation answers and retaining only the cluster sets is a different conditioning operation; (6) does not assert a pointwise sign for each coarse cluster score.

There is a complementary exact description at a completed plus-cluster history. Let \(S_1,\ldots,S_k\) be the disjoint completed plus clusters, \(I=\bigcup_jS_j\), and \(D=V\setminus I\). Retain any additionally observed exterior allocations. For the full exterior plus-allocation set \(L\subset D\), subject to those recorded pins, the density is proportional to

\[
Z_{G[L],\,2\beta}Z_{G[D\setminus L],\,2\beta}
\exp\!\left[-2\sum_{v\in L}B_I(v)\right],
\qquad
B_I(v)=\sum_{\substack{u\in I\\uv\in E}}\beta
=\sum_jB_{S_j}(v),
\tag{7}
\]

with the observed allocation pins imposed. Here the completed histories are obtained by exploring only edges incident to their growing plus clusters; no bond with both endpoints in \(D\) has been queried. Each boundary plus bond is closed, so its factor is exactly the one in the canonical full-cluster identity. Internal cluster records and the closed bonds between different completed clusters contribute only history-dependent constants. This proves (7), including addition of the residual fields. Its modular field and allocation pins preserve the exterior lattice condition and the opposite-pair covariance sign. Formula (5), rather than that fixed-history sign alone, controls the covariance of conditional means between successive histories.

## Positive drift in the actual source law

On source histories \(a_t>0\) almost surely. Bayes' formula gives

\[
\boxed{
p_t^A:=\mathbb P^A(\xi_{t+1}=1\mid\mathcal F_t)
=\frac{p_ta_t^1}{a_t},\qquad
\alpha_t:=p_t^A-p_t
=\frac{p_t(1-p_t)u_t}{a_t}\ge0.
}
\tag{8}
\]

For deterministic queries put \(\alpha_t=0\). Using \(b_t=p_tb_t^1+(1-p_t)b_t^0\), the original-law posterior satisfies

\[
\boxed{
\mathbb E^A(b_{t+1}-b_t\mid\mathcal F_t)
=-\alpha_td_t=-\frac{c_t}{a_t}.
}
\tag{9}
\]

Thus \(b_t\) is a bounded supermartingale along the actual source exploration. The source-law posterior itself is

\[
\mathbb E^A(B\mid\mathcal F_t)
=b_t-\frac{r_t}{a_t}.
\tag{10}
\]

It is a martingale, as it must be. Both \(b_t\) and \(r_t/a_t\) have source drift \(-c_t/a_t\); the latter assertion follows from (5) and Bayes' formula. On children with \(a_{t+1}=0\), also \(r_{t+1}=0\), and those children have source probability zero.

Let \(T\) be a legal stopping time that determines \(A\), for example completion of the root plus cluster. Pad the process by zero increments after \(T\). In finite volume it has a deterministic finite bound. At \(T\), \(r_T=0\) and \(\mathbb E^A b_T=\mathbb E^A B\). Define the nonnegative path functional

\[
\mathcal D_T=\sum_{t<T}\alpha_td_t.
\]

Summing (9), and then averaging the marks, yields

\[
\boxed{
\delta=\frac1{q_{34}}\mathbb E^A\mathcal D_T.
}
\tag{11}
\]

For the initial mean, \(b_0=G_G(x_3,x_4)/2\). Under \(\mathbb P^A\), the last two marks retain their independent original prior weights, so \(\mathbb E^A b_0=q_{34}\). This proves (11) with the original \(q_{34}\); the first normalizer is already exactly the conditioning by \(A\) in (8). Tuples with \(a_0=0\) have zero source probability and need no conditional construction.

Once the source is certified, \(a_t=1\), \(u_t=0\), and every later \(\alpha_td_t\) vanishes. Completing the cluster afterward is useful for its geometric identification, but does not produce additional source drift.

## Averaged deletion-minus-rung gap

Complete the full root cluster \(S=C_{x_1}^+\). Under the source event it is nonempty and contains \(x_2\). The canonical exact exterior law gives

\[
\frac{G_G(x_3,x_4)}2-
\mathbb E(B\mid \mathbf x,C_{x_1}^+=S)
=\frac12\bigl[\Delta_S(x_3,x_4)-\mathcal R_S(x_3,x_4)\bigr].
\]

Taking the tower from the full terminal transcript to this coarse cluster event and using (11) proves

\[
\boxed{
\mathbb E^A\!\left[\Delta_{C_{x_1}^+}(x_3,x_4)
-\mathcal R_{C_{x_1}^+}(x_3,x_4)\right]
=2\mathbb E^A\mathcal D_T\ge0.
}
\tag{12}
\]

This is an exact positive decomposition of the averaged compensated deletion loss. It does not make the individual cluster-conditioned scores nonnegative. In fact

\[
b_{T}-b_0+\mathcal D_T
\]

has mean zero under the source law, but its conditional mean given only the final cluster set need not vanish. That retained martingale term explains why signed coarse cluster scores and the positive exploration certificate can coexist.

For any measurable selector \(0\le H\le1\) on the complete source transcript, (11) also gives the genuine lower certificate

\[
\delta\ge\frac1{q_{34}}\mathbb E^A(H\mathcal D_T)\ge0.
\tag{13}
\]

This remains true when \(H\) depends on the final cluster geometry. Such a selected positive certificate is not identified with the selected signed sum in the coarse cluster decomposition.

## Bounded comparable certificate

Write \(g_t=\alpha_td_t\) and \(\mathcal D_n=\sum_{t<n\wedge T}g_t\), padding by zero increments after \(T\). The bounded supermartingale in (9) gives a useful tail inequality. Fix a finite horizon \(N\) and \(s\ge0\), and let

\[
\sigma_s=\min\{i<N:\mathcal D_i+g_i>s\},
\]

with \(\sigma_s=\infty\) if there is no crossing. Since \(g_i\) is predictable, \(\{\sigma_s=i\}\in\mathcal F_i\). The first-crossing condition gives \(\mathcal D_i\le s\) there. Moreover, telescoping the conditional drift gives

\[
\mathbb E^A(\mathcal D_N-\mathcal D_i\mid\mathcal F_i)
=b_i-\mathbb E^A(b_N\mid\mathcal F_i)\le b_i\le1.
\]

The event \(\{\mathcal D_N>s\}\) is exactly \(\{\sigma_s<N\}\). Consequently

\[
\begin{aligned}
\mathbb E^A(\mathcal D_N-s)_+
&\le\sum_{i<N}\mathbb E^A[
\mathbf1_{\{\sigma_s=i\}}(\mathcal D_N-\mathcal D_i)]\\
&\le\sum_{i<N}\mathbb P^A(\sigma_s=i)
=\mathbb P^A(\mathcal D_N>s).
\end{aligned}
\]

Monotone convergence of both sides yields the tail inequality

\[
\boxed{
\mathbb E^A(\mathcal D_T-s)_+
\le\mathbb P^A(\mathcal D_T>s)
\qquad(s\ge0).
}
\tag{14}
\]

Put \(m=\mathbb E^A\mathcal D_T=q_{34}\delta\). For integers \(k\ge2\), the layer-cake identity and (14) give

\[
\begin{aligned}
\mathbb E^A\mathcal D_T^k
&=k(k-1)\int_0^\infty
s^{k-2}\mathbb E^A(\mathcal D_T-s)_+\,ds\\
&\le k(k-1)\int_0^\infty
s^{k-2}\mathbb P^A(\mathcal D_T>s)\,ds
=k\mathbb E^A\mathcal D_T^{k-1}.
\end{aligned}
\]

Induction from the finite first moment proves all moment bounds. Summing their nonnegative exponential series gives

\[
\boxed{
\mathbb E^A\mathcal D_T^k\le k!\,m\quad(k\ge1),\qquad
\mathbb E^A(e^{\lambda\mathcal D_T}-1)
\le m\frac{\lambda}{1-\lambda}
\quad(0\le\lambda<1).
}
\tag{15}
\]

In particular, \(\mathbb E^A\mathcal D_T^2\le2m\) and \(\mathbb E^A e^{\mathcal D_T/2}\le1+m\le2\). The last inequality also uses \(m=\mathbb E^A b_0-\mathbb E^A b_T\le1\). These bounds are uniform in the number of queries and the volume. For any source event \(\Gamma\), with \(p=\mathbb P^A(\Gamma)>0\), conditional Jensen therefore gives

\[
\mathbb E^A[\mathbf1_\Gamma\mathcal D_T]
\le2p\log\frac{1+m}{p}
\le2p\log(2/p).
\tag{16}
\]

For \(p=0\) the left side is zero. This cap does not require that \(\Gamma\) be a stopping event or a predictable selection.

Define the bounded positive functional

\[
\mathcal H_T=1-e^{-\mathcal D_T}\in[0,1].
\]

The tail inequality also improves its comparison constant. Tonelli's theorem and elementary integration give

\[
\begin{aligned}
m-\mathbb E^A\mathcal H_T
&=\int_0^\infty e^{-s}
\mathbb E^A(\mathcal D_T-s)_+\,ds\\
&\le\int_0^\infty e^{-s}
\mathbb P^A(\mathcal D_T>s)\,ds
=\mathbb E^A\mathcal H_T.
\end{aligned}
\]

Combining this with \(1-e^{-x}\le x\) and (11) proves

\[
\boxed{
\frac12\delta\le\frac{\mathbb E^A\mathcal H_T}{q_{34}}\le\delta.
}
\tag{17}
\]

When \(m=0\), both \(\mathcal D_T\) and \(\mathcal H_T\) vanish almost surely. The comparison otherwise does not depend on the query count, the geometry of the cluster, the volume, or the source scale. Any measurable restriction of \(\mathcal H_T\) remains a nonnegative lower certificate after division by \(q_{34}\).

## Query information budget

Uniform finite energy is available under these legal histories before the source tilt. Put

\[
\epsilon_\beta=(1+e^{12\beta})^{-1},\qquad
\zeta_\beta=\min\{\epsilon_\beta,\tanh(2\beta),e^{-4\beta}\},
\qquad
\varkappa_\beta=\zeta_\beta(1-\zeta_\beta)>0.
\]

Every nondegenerate legal query has \(p_t\in[\zeta_\beta,1-\zeta_\beta]\). For a new allocation vertex, none of its incident edges was previously queried. Its plus and minus partition insertion factors are \(2\mathbb E\cosh(2\sum\beta\sigma_u)\), between \(2\) and \(2e^{2\sum\beta}\). Their ratio puts its full conditional allocation odds between \(e^{-12\beta}\) and \(e^{12\beta}\); conditional averaging gives the same interval for the legal past. For a plus edge with two known plus endpoints, FK conditional probabilities and averaging give

\[
\tanh(2\beta)\le p_t\le1-e^{-4\beta}.
\]

An edge with an endpoint known minus is deterministic and has zero contribution.

Let \(\mathrm{kl}(r\Vert p)\) denote Bernoulli relative entropy, and set

\[
\mathcal I=\mathbb E^A\log\frac1{a_0},\qquad
\mathcal J=\mathbb E^A\sum_{t<T}\alpha_t^2.
\]

For fixed marks, the likelihood ratio of a query answer under the source law and the original law is \(a_{t+1}/a_t\). Its log telescopes until \(a_T=1\) on the source event. Hence

\[
\boxed{
\mathbb E^A\sum_{t<T}\mathrm{kl}(p_t^A\Vert p_t)
=\mathcal I,\qquad
\varkappa_\beta\mathcal I\le\mathcal J\le\frac12\mathcal I.
}
\tag{18}
\]

The bounds use \(2(r-p)^2\le\mathrm{kl}(r\Vert p)\le(r-p)^2/[p(1-p)]\). They also cover a source probability zero or one for one answer, because the original nondegenerate query probability remains in the displayed interval.

The first-pair mark marginal under the source law is \(\pi_{12}(x,y)a_0(x,y)/q_{12}\), where \(\pi_{12}(x,y)=w_1(x)w_2(y)/(W_1W_2)\). Its relative entropy with respect to the original pair prior is \(\mathbb E^A\log(a_0/q_{12})\ge0\). Thus

\[
\mathcal I\le\log\frac1{q_{12}}.
\tag{19}
\]

The difference is precisely the information carried by the changed first-pair mark distribution. This avoids confusing the marked query budget with the complete augmented-law relative entropy.

## Actual critical exploration

Work now in the unchanged critical free state on \(\mathbb Z^3\). The accepted [colored-cluster nonpercolation theorem](colored-cluster-nonpercolation.md) makes the entire root cluster finite almost surely and identifies its actual source law. Use the standard root-cluster exploration with a fixed lattice-neighbor ordering: query the root allocation and then only unknown neighbors and edges incident to vertices already reached in its plus cluster. Its completion time is finite whenever that cluster is finite.

Every fixed legal history is a local cylinder. Joint root-cluster total variation also holds jointly with any fixed local cylinder: each fixed finite-cluster atom intersected with that cylinder is local, and the limiting countable atom masses sum to one. Consequently all finite-history conditional probabilities involving \(A,B\), the signs in (4), and the uniform original-query bounds pass from the free boxes to the actual critical law. No FKG assertion under source-only conditioning is needed in this passage.

The exploration time \(T\) is finite almost surely. Summing (9) up to \(T\wedge n\), then using bounded convergence for \(b_{T\wedge n}\) and monotone convergence for the nonnegative drift sum, proves (11)–(13) directly in that law. No finite expected cluster size is assumed. The predictable-crossing inequality passes by monotone convergence of both its stop-loss and tail terms, so the all-moment, exponential, and bounded-certificate arguments give (14)–(17) in the actual critical law as well. For (18), the remaining entropy is \(\mathbb E^A[-\log a_{T\wedge n}]\). At fixed marks it equals \(a_0^{-1}\mathbb E[-a_{T\wedge n}\log a_{T\wedge n}]\), which tends to zero by bounded convergence under the original law, since the terminal value is the indicator \(A\). There are finitely many source marks. Thus (18)–(19) also pass.

Keep the original source scale \(R\), assume the union of all four supports has maximum-norm diameter at most \(C_0R\), and assume first-pair separation in \(\ell^1\) is at least \(\rho R\), \(\rho>0\). The accepted all-direction critical lower bound and infrared upper bound give, uniformly on the first-pair marks of positive prior weight,

\[
cR^{-2}\le a_0\le CR^{-1}.
\]

Therefore, for all sufficiently large \(R\),

\[
\log R-C\le\mathcal I\le2\log R+C,
\qquad
\mathcal J\asymp\log R.
\tag{20}
\]

The two-point inputs are the same recorded bounds used by the canonical cluster and nonpercolation notes. The source scale and profiles are fixed during the free-volume passage; only afterward is \(R\) increased.

## Positive certificate on the complex cluster sector

Use any almost-surely terminating legal policy that completes the full root plus cluster. For example, query the root allocation and explore its cluster in breadth-first order, inspecting an edge only after querying an unknown endpoint allocation. The preceding bounded certificate does not require an expected bound on this exploration time.

Let \(\mathcal A_\gamma\) be the actual full-cluster sparse-defect event from [the canonical sparse sum](sparse-defect-cluster-sum.md), with \(\gamma=1/4096\), \(n=|C_{x_1}^+|-1\), and \(b(C_{x_1}^+)+c(C_{x_1}^+)\le\gamma n\). The accepted nonpercolation upgrade applies its geometric tail to the whole actual source cluster. For first-pair separation at least \(L\ge1\),

\[
\mathbb P^A(\mathcal A_\gamma)\le\frac{F_\gamma(L)}{q_{12}},
\qquad
F_\gamma(L)=\frac{2^{15}}{1-\theta}\theta^L,
\qquad \theta=\frac{99}{100}.
\]

Put \(\bar c=-\kappa(M_1,M_2,M_3,M_4)/(2\prod_iW_i)\). The boundedness of \(\mathcal H_T\) and its comparison to \(\delta\) give

\[
\boxed{
\frac{\mathbb E^A[\mathbf1_{\mathcal A_\gamma}\mathcal H_T]}{q_{34}}
\le\frac{F_\gamma(L)}{q_{12}q_{34}},\qquad
\frac{\mathbb E^A[\mathbf1_{\mathcal A_\gamma}\mathcal H_T]}
{\mathbb E^A\mathcal H_T}
\le\frac{8F_\gamma(L)}{\bar c}
\quad(\bar c>0).
}
\tag{21}
\]

The second inequality uses exactly \(\delta=\bar c/(4q_{12}q_{34})\). At critical scale, the accepted original-source bounds \(q_{12},q_{34}\ge cR^{-2}\), \(\bar c\ge cR^{-6}>0\), and \(L=\lceil\rho R\rceil\) yield

\[
\boxed{
\frac{\mathbb E^A[\mathbf1_{\mathcal A_\gamma}\mathcal H_T]}{q_{34}}
\le CR^4\theta^{\rho R},\qquad
\frac{\mathbb E^A[\mathbf1_{\mathcal A_\gamma^c}\mathcal H_T]}{q_{34}}
\ge\frac12(1-CR^6\theta^{\rho R})\delta.
}
\tag{22}
\]

This localizes a bounded positive implicit certificate to the actual high induced-defect cluster sector, retaining a fixed fraction of the actual deficit for all sufficiently large scales. Multiplying the signed coarse cluster sum by a selector and multiplying \(\mathcal H_T\) by that selector are different operations; only the latter is the nonnegative certificate in these bounds.

## Remaining estimate and contribution

The new identity is (11)–(12), with the exact conditional-covariance recursion (5), legal completed-history fields (7), and the bounded comparable certificate and positive-sector localization proved above. The existing pure-allocation Doob certificate does not by itself identify this actual source-cluster drift or its relation to the deletion-minus-rung compensation.

Equation (20) shows that the squared source-induced query bias has a logarithmic total budget. One precise remaining target can be expressed by the probability measure \(\Pi\) on source realizations and query times that weights time \(t\) by \(\alpha_t^2/\mathcal J\). It gives no mass to \(\alpha_t=0\), and (11) implies

\[
\delta=\frac{\mathcal J}{q_{34}}\,
\mathbb E_\Pi\frac{d_t}{\alpha_t}.
\tag{23}
\]

A lower bound of order \(q_{34}/\log R\) on the displayed \(\Pi\)-average would give a positive macroscopic deficit. No such lower bound is proved here. Extensive induced branch or cycle count alone is not a substitute: the queries must retain both source uncertainty and an opposite-pair response, and all drift vanishes after source certification. The result supplies a bounded positive aggregation with the compensation and the source normalizers intact, rather than the missing geometric lower estimate.

The [legal-query arm response](legal-query-arm-response.md) gives a lower certificate for this same response average. At an eligible plus-edge query, one history-selected unobserved pivot supplies \(\alpha_t d_t\ge c_{\beta}\alpha_t^2\theta_t/(1-p_t)\), where \(\theta_t\) is the probability of its specified isolated-minus four-arm event in the original closed child, conditioned on no alternate plus route between the queried endpoints. That arm kernel and the allocation-star contact kernel are averaged under the unchanged \(\Pi\), retaining all four marks and both pair normalizers. A lower arm-frequency bound and an unweighted sum over pivots remain unproved.

The [spatial spread theorem](source-query-spatial-spread.md) fixes one radial legal policy whose same query measure gives a positive limiting fraction of its mass to radii greater than \(\lfloor R^a\rfloor\), for every fixed \(0<a<1/2\). It proves the posterior cap \(a_{N_r}\le Cr^2/R\) after a complete ball has been exposed, using the primary theorem's joint ordering of allocation and bond histories and a pinning estimate at the original Ising coupling. The original source law and both normalizers remain intact. This spatial estimate does not lower-bound the partner response or place a positive fraction at distances comparable to \(R\).

The [two-source exploration entropy](two-source-exploration-entropy.md) uses one legal history for both colors and constructs a shared prediction law with total-variation error at most \(\delta\) from the actual \(AB\)-coexistence transcript law. Its exact marked entropy decomposition bounds the mutual query bias, while both coexistence squared-bias budgets remain of order \(\log R\) when \(\delta\le\delta_*<1\). One observed fair color-order policy gives positive exterior fractions at \(R^\lambda\), \(0<\lambda<1/2\), and unnormalized exterior divergence at a macroscopic radius. All four original marks and both pair normalizers remain. Neither a positive normalized macroscopic fraction nor the mutual-response lower bound needed for a positive bulk deficit is proved.

The research lead proposed studying the actual high-complexity source cluster and its compensated exterior response, and supplied the all-moment development. The coordinating contributor assigned the sequential full-cluster and martingale lane and derived the predictable-crossing tail inequality and its Laplace consequence improving the bounded-certificate comparison to one half. The author derived the marked source drift, its connection to the exact deletion-minus-rung gap, the critical passage and positive-sector localization, and independently checked the tail, moment, and bounded-certificate arguments. A collaborating contributor independently derived the legal-history covariance recursion, the source-tilt drift, and the finite-energy and entropy identities, and checked the stronger certificate. These are development checks. The completed [fresh nonparticipant review](../msg/source-cluster-exploration-drift-review.md) accepts equations (1)–(23) within the stated scope, without mathematical correction. Its reviewer and supporting reviewers were assigned after the source freeze and are distinct from the development contributors above. The completed [canonical correspondence and pointer audit](../msg/source-cluster-exploration-drift-review.md#canonical-correspondence-and-pointer-audit) accepts the full transfer and both canonical pointers. The [original message proof](../msg/source-cluster-exploration-drift.md) is the source of this complete canonical transfer.
