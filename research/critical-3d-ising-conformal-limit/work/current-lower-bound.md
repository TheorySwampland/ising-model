# Current lower bound

This second geometric pass examines whether the reflected-current inequality and the recently constructed FK incipient infinite cluster supply the missing strict non-Gaussian estimate for the [specified critical nearest-neighbor model](../input/problem.md). It obtains an exact FK separator criterion, an explicit obstruction to transferring ordinary FK intersection estimates, and a cluster-mass fluctuation criterion. None presently proves the required lower bound on the full critical \(\mathbb Z^3\) lattice. All new calculations below are elementary deductions, with the imported theorem identified separately. Source inspection date: 2026-09-29.

## Inverse FK coupling

Work first on a finite free graph with constant edge coupling \(\beta>0\). Write \(\mathbb P^S\) for the current law with source set \(S\). Sample
\[
n\sim\mathbb P^S,\qquad
\omega_e\stackrel{\mathrm{iid}}\sim\operatorname{Bernoulli}(1-e^{-\beta}),\qquad
\eta_e=\mathbf1_{\{n_e>0\}}\vee\omega_e.
\tag{1}
\]
The law of \(\eta\) is the free FK-Ising law conditioned on every cluster containing an even number of sources. For \(S=\{x,y\}\), this is exactly FK conditioned on \(x\leftrightarrow y\). The coupling is [Panis, Proposition 2.6](https://arxiv.org/pdf/2406.15243v2), following the [Lupu-Werner coupling](https://arxiv.org/pdf/1511.05524).

The inverse conditional law reveals which connectivity the sprinkling can conceal. Put \(H=\{e:n_e\text{ is odd}\}\). Given \(\eta\), the graph \(H\) is uniform among all subgraphs of \(\eta\) with \(\partial H=S\). To check this, consider one \(\eta\)-open edge. Its total odd-current weight is \(\sinh\beta\). Its total even-current weight is
\[
(1-e^{-\beta})+(\cosh\beta-1)=\sinh\beta.
\]
Every permitted parity graph therefore has the same weight. Given \(\eta,H\), edge counts are independent. An edge of \(H\) is always in the current support; an edge of \(\eta\setminus H\) belongs to the current support with probability
\[
r=\frac{\cosh\beta-1}{\sinh\beta}=\tanh(\beta/2).
\tag{2}
\]
Thus the unaugmented current support is a uniform source-parity subgraph together with independent retention, at parameter \(r\), of the other FK-open edges. This conditional description follows from the edge weights in (1); it is not a new assertion attributed to the cited paper.

## Exact transfer obstruction

Consider the path graph with vertices \(v_0,\ldots,v_{L+2}\). Use source pairs \(S_1=\{v_0,v_1\}\) and \(S_2=\{v_{L+1},v_{L+2}\}\). There are \(L\) corridor edges between the two source edges. Let
\[
p_L=\mathbb P^{S_1,S_2}
[v_0\leftrightarrow v_{L+2}\text{ in }n_1+n_2],\qquad t=\tanh\beta.
\]
On a tree the source set fixes every edge parity. Both currents are even on each corridor edge. Their even counts are independent across edges, and each is zero with probability \(1/\cosh\beta\). A corridor edge is therefore present in the union with probability
\[
1-\cosh(\beta)^{-2}=t^2.
\]
The source edges themselves are forced open in the corresponding current. Hence
\[
p_L=t^{2L}.
\tag{3}
\]
As an independent algebraic check, the path Ising correlations give \(G(v_i,v_j)=t^{|i-j|}\), \(S_4(v_0,v_1,v_{L+1},v_{L+2})=t^2\), and \(U_4=-2t^{2L+2}\). Dividing by \(2G(v_0,v_1)G(v_{L+1},v_{L+2})\) again yields (3).

Now sample independently \(\eta_1\sim\phi(\cdot\mid v_0\leftrightarrow v_1)\) and \(\eta_2\sim\phi(\cdot\mid v_{L+1}\leftrightarrow v_{L+2})\), as in (1). Free FK on a tree has independent open edges of parameter \(t\). Conditioning forces the respective source edge, leaving the corridor edges independent. Let \(X\) be the number of consecutive corridor edges reached by the first FK source cluster from the left, capped at \(L\), and define \(Y\) from the right for the second cluster. Then \(X,Y\) are independent and
\[
\mathbb P(X\ge k)=\mathbb P(Y\ge k)=t^k,\qquad 0\le k\le L.
\]
The FK source clusters intersect precisely when \(X+Y\ge L\). Therefore
\[
\begin{aligned}
P_L^{\mathrm{FK}}
&=\sum_{k=0}^{L-1}(1-t)t^k t^{L-k}+t^L\\
&=[1+L(1-t)]t^L,
\end{aligned}
\qquad
\frac{p_L}{P_L^{\mathrm{FK}}}
=\frac{t^L}{1+L(1-t)}\longrightarrow0.
\tag{4}
\]
This rules out a graph-independent positive-factor lower transfer from ordinary conditioned FK source-cluster intersection to the sourced-current connection probability.

There is an even stronger conditional version. Condition both FK graphs to be the entire open path. Their source clusters then intersect with probability one. In the inverse coupling, each corridor edge is retained independently with parameter \(r\) in each current, so
\[
\mathbb P[v_0\leftrightarrow v_{L+2}\text{ in }n_1+n_2
\mid\eta_1=\eta_2=\text{full path}]
=[1-(1-r)^2]^L\longrightarrow0.
\tag{5}
\]
Both counterexamples hold at any fixed finite \(\beta>0\), including the number \(\beta_c(\mathbb Z^3)\). The path embeds as a subgraph of \(\mathbb Z^3\), but it is not the full nearest-neighbor critical lattice. Equations (4)-(5) disprove the proposed comparison from coupling information alone; they do not disprove a lower bound using additional three-dimensional critical geometry.

## FK separator route

For an FK configuration with \(x\leftrightarrow y\), define the mandatory-vertex set
\[
M_\eta(x,y)=\{u:u\text{ lies on every }\eta\text{-open path from }x\text{ to }y\}.
\]
Endpoints are included. A current with sources \(\{x,y\}\) contains an \(x\)-to-\(y\) path, and its support is contained in \(\eta\). Consequently
\[
M_\eta(x,y)\subseteq C_n(x).
\tag{6}
\]
For two independent couplings, intersection of the mandatory sets forces intersection of the unaugmented current source clusters, which forces the union-connectivity event controlling the four-point cumulant. Thus
\[
p(x_1,x_2,x_3,x_4)
\ge(\phi^{12}\otimes\phi^{34})
[M_{\eta_1}(x_1,x_2)\cap M_{\eta_2}(x_3,x_4)\ne\varnothing],
\tag{7}
\]
where \(\phi^{ij}=\phi(\cdot\mid x_i\leftrightarrow x_j)\). This is a genuine lower comparison, unlike ordinary FK cluster intersection.

For a finite region \(D\), let
\[
a_{ij}(u)=\phi^{ij}(u\in M_\eta(x_i,x_j)),\qquad
b_{ij}(u,v)=\phi^{ij}(u,v\in M_\eta(x_i,x_j)).
\]
Independence of the two FK samples and Cauchy-Schwarz applied to the size of the intersection give
\[
p(x_1,x_2,x_3,x_4)
\ge
\frac{[\sum_{u\in D}a_{12}(u)a_{34}(u)]^2}
{\sum_{u,v\in D}b_{12}(u,v)b_{34}(u,v)},
\tag{8}
\]
provided the numerator is positive. Everything in (6)-(8) is finite-volume; estimates uniform in sufficiently large free boxes pass to the limiting correlation-ratio definition of \(p\) used in [the first route note](non-gaussian-route.md).

The concrete new target is a bounded ratio of the denominator of (8) to its numerator for four macroscopic separated source regions. It asks about separator vertices of conditioned FK clusters, not their total volume or ordinary crossing probability. Neither the IIC theorem nor the reflected two-point inequality supplies these separator probabilities. This route is only sufficient; it may be stronger than the true current-intersection mechanism requires.

## IIC quantifier

In this section only, finite-source current laws mean the infinite-volume critical laws at \(\beta_c\), whose existence is part of the framework used by the cited paper.

[Panis' IIC theorem](https://arxiv.org/pdf/2406.15243v2), Theorems 1.1 and 3.1, gives local FK/current limits with roots fixed and partners tending to infinity in \(d\ge3\). The current mixing statement, Theorem 2.5, has the order \(\forall n\,\exists N(n,\varepsilon)\); it does not assert a proportional choice \(N=O(n)\) in three dimensions.

Positive connection does admit a useful passage to this local limit. For fixed roots \(x,z\), write the event that they connect in the union as the increasing union of events that they connect using edges in a finite box. Local convergence then proves
\[
\liminf_{|y|,|w|\to\infty}
\mathbb P_{\beta_c}^{xy,zw}[x\leftrightarrow z]
\ge\mathbb P^{x\infty,z\infty}[x\leftrightarrow z].
\tag{9}
\]
Indeed, first keep the witnessing box fixed, pass its probability to the local limit, and then increase the box. Thus it would be incorrect to dismiss every positive connection estimate just because connection is not a cylinder event.

For the four-point scaling problem, however, \(|x-z|\) itself grows, while all four source separations are of the same macroscopic order. Formula (9) fixes the roots before sending their partners away. A scale-uniform lower IIC meeting estimate and control of the approach to that limit at comparable separations remain missing. Existence of an infinite cluster in the rooted conditioned limit does not establish either property.

## FK mass cancellation

Another proposed route is to prove that some critical FK cluster has a positive rescaled mass. The exact fourth moment shows the additional control this requires. Derive (10)-(13) in a finite free box first. For each fixed \(a\) and finitely supported weight, masses and moments are bounded by deterministic powers of \(A_a\sum_x f_x\). Under the monotone free FK coupling, the cluster partition restricted to that finite weighted support converges as the box grows. Hence these identities pass to the infinite-volume free state, justifying the notation below. For a nonnegative finitely supported test weight \(f_x\), include \(A_a=c\,a^{3-\Delta}\) in
\[
w_C=A_a\sum_{x\in C}f_x,\qquad
M_2=\sum_Cw_C^2,\qquad M_4=\sum_Cw_C^4.
\]
In the Edwards-Sokal coupling, conditional on the FK partition the cluster signs \(\varepsilon_C\) are independent symmetric signs, and
\[
X=\Phi_a(f)=\sum_C\varepsilon_C w_C.
\]
Expanding these independent signs gives
\[
\mathbb E[X^2\mid\mathrm{FK}]=M_2,\qquad
\mathbb E[X^4\mid\mathrm{FK}]=3M_2^2-2M_4,
\]
and therefore the exact identity
\[
\kappa_4(X)=3\operatorname{Var}(M_2)-2\mathbb E M_4.
\tag{10}
\]
Combining (10) with the weighted current identity of the first note gives
\[
2V_a(f)^2\overline p_a(f)
=2\mathbb E M_4-3\operatorname{Var}(M_2).
\tag{11}
\]
The negative contribution of large clusters can be canceled by fluctuations in the conditional variance.

For example, let \(Z\) be a standard normal variable and choose one abstract cluster weight \(w=|Z|\), independently of a symmetric sign \(\varepsilon\). Then \(X=\varepsilon w\) is exactly Gaussian, its cluster weight exceeds any fixed positive threshold with positive probability, and
\[
\mathbb E M_4=3,\qquad\operatorname{Var}(M_2)=2,
\qquad\kappa_4(X)=0.
\]
This example only concerns a random-sign cluster representation; it is not an FK-Ising construction. It proves that positive macroscopic mass plus that representation alone cannot rule out Gaussianity.

A sufficient additional estimate is, for some fixed \(\varepsilon,\delta>0\),
\[
\operatorname{Var}(M_2)
\le(2/3-\varepsilon)\mathbb E M_4,
\qquad
\mathbb E M_4\ge\delta V_a(f)^2.
\tag{12}
\]
Then (11) yields \(\overline p_a(f)\ge3\varepsilon\delta/2\). A mass event
\(\mathbb P[\max_Cw_C\ge r\sqrt{V_a(f)}]\ge q\)
implies the second estimate with \(\delta=qr^4\), but supplies no bound for the first. Lebowitz's inequality supplies only the endpoint coefficient \(2/3\), at which cancellation remains possible. This identifies the precise extra fluctuation estimate needed by a large-cluster approach.

At the four marked-point level the same cancellation is
\[
U_4(x_1,x_2,x_3,x_4)
=\sum_{\{ij,kl\}}
\operatorname{Cov}_\phi(\mathbf1_{x_i\leftrightarrow x_j},
\mathbf1_{x_k\leftrightarrow x_l})
-2\phi[x_1,x_2,x_3,x_4\text{ all connected}].
\tag{13}
\]
To derive it, sum the three pair-connection intersections. Configurations with two even clusters contribute once, whereas a four-source cluster contributes three times and must be counted once in the spin fourth moment. Subtracting the three covariance products gives (13). Thus even an all-four FK connection lower bound requires a quantitative upper bound on the covariance sum to force a strict cumulant.

## Reflected inequality limitation

The reflected-current theorem gives, with \(R_n\) reflection in \(x_1=n\), a lower bound of the form
\[
\beta_c\sum_{\substack{x,y\in\Lambda_n\\y\sim x}}
[G(0,x)-G(0,R_nx)]G(y,R_ny)\ge c>0.
\tag{14}
\]
In [Duminil-Copin-Panis, equations (2.25)-(2.28)](https://arxiv.org/pdf/2404.05700v2), the proof initially retains a correlation in the complement of a random reflected cluster. Griffiths monotonicity then replaces that correlation by its full-domain value. The resulting bound (14) contains only two-point quantities; the deleted-domain information has been discarded.

The insufficiency of the resulting inequality can be tested explicitly. Let \(H=-\Delta_{\mathrm{lat}}\) on \(\mathbb Z^3\), let
\[
\tfrac12<\Delta\le\tfrac34,\qquad
\alpha=(3-2\Delta)/2\in[3/4,1),\qquad
K_\alpha(x)=\frac{H^{-\alpha}(0,x)}{H^{-\alpha}(0,0)}.
\]
The denominator is finite because \(2\alpha<3\). This is a Gaussian covariance, and it is reflection positive: use the positive resolvent mixture
\[
H^{-\alpha}=\frac{\sin\pi\alpha}{\pi}
\int_0^\infty s^{-\alpha}(H+s)^{-1}\,ds.
\]
The fractional-power lattice asymptotic is discussed in [Michta-Slade, Theorem 1.3(ii) and equation (1.28)](https://alea.impa.br/articles/v19/19-38.pdf). The following direct Fourier argument supplies the uniformity in direction needed here. Use the unnormalized nearest-neighbor Laplacian, with symbol
\[
h(k)=2\sum_{j=1}^3(1-\cos k_j)=|k|^2+O(|k|^4),
\]
and choose a smooth cutoff \(\chi\), supported inside \((-\pi,\pi)^3\) and equal to one near zero. For \(0\le j\le3\), the derivatives of
\(R(k)=\chi(k)[h(k)^{-\alpha}-|k|^{-2\alpha}]\)
have magnitude at most \(C|k|^{2-2\alpha-j}\) near zero. In particular, its third weak derivatives are integrable, since \(\alpha<1\) makes \(|k|^{-1-2\alpha}\) integrable in three dimensions. The remaining torus function \((1-\chi)h^{-\alpha}\) is smooth, so its Fourier coefficients decay faster than any power. Choose a coordinate with \(|x_j|\ge|x|/\sqrt3\) and integrate by parts three times. The Fourier coefficient of \(R\) is then \(O(|x|^{-3})\), with a constant independent of the direction of \(x\).

To identify the principal term, compare \(\chi(k)|k|^{-2\alpha}\) with the full Euclidean Riesz multiplier. Its discarded tail \((1-\chi(k))|k|^{-2\alpha}\) is smooth near zero, and its third derivatives are integrable at infinity because they are \(O(|k|^{-2\alpha-3})\). Applying the same integration-by-parts identity in the sense of tempered distributions bounds the tail transform by \(O(|x|^{-3})\) away from \(x=0\), even though the tail itself need not be integrable. The Riesz transform formula therefore gives
\[
H^{-\alpha}(0,x)
=\frac{\Gamma(3/2-\alpha)}{4^\alpha\pi^{3/2}\Gamma(\alpha)}
|x|^{2\alpha-3}+O(|x|^{-3}),
\]
uniformly over nonzero lattice directions as \(|x|\to\infty\). After division by \(H^{-\alpha}(0,0)\), this proves
\[
K_\alpha(x)=c_\alpha|x|^{-2\Delta}(1+o(1)),
\]
with uniform error in direction.

For \(x_1<n\), the difference of massive resolvents between \(x\) and its reflection \(R_nx\) is the killed-walk resolvent in the half-space \(\{z_1<n\}\). It is nonnegative. Integrating the resolvents proves
\(K_\alpha(x)-K_\alpha(R_nx)\ge0\) throughout \(\Lambda_n\).
Restrict the sum in (14) to
\[
n/8\le x_1\le n/4,\qquad |x_2|,|x_3|\le n/8,
\qquad y=x+e_2.
\]
There are at least \(c n^3\) such edges for large \(n\). The asymptotic and the fixed ratio between \(|x|\) and \(|R_nx|\) give
\[
K_\alpha(x)-K_\alpha(R_nx)\ge c_\Delta n^{-2\Delta},
\qquad
K_\alpha(y-R_ny)\ge c_\Delta n^{-2\Delta}.
\]
Every other summand is nonnegative, so
\[
\sum_{\substack{x,y\in\Lambda_n\\y\sim x}}
[K_\alpha(x)-K_\alpha(R_nx)]K_\alpha(y-R_ny)
\ge c_\Delta n^{3-4\Delta}\ge c_\Delta.
\tag{15}
\]
Multiplication by any fixed positive \(\beta_c\) only changes the constant. The centered Gaussian field with this covariance has identically zero fourth cumulants. Thus the critical two-point inequality (14), even together with reflection positivity and a power law in the allowed range, does not imply non-Gaussianity. This example does not satisfy the hypotheses of the full nearest-neighbor Ising theorem and makes no claim about its near-critical conclusions. Its purpose is to identify information that a successful use of the reflected-current proof must retain beyond its stated two-point consequence.

## Next estimate

Two sharper quantities survive this audit as possible research targets: intersection of mandatory separator sets in (8), and a strict deficit from the FK mass-variance cancellation in (12). They are distinct from ordinary crossing or cluster-volume estimates. The reflected-current proof suggests retaining the random deleted-domain correlation rather than discarding it by monotonicity; an identity or inequality converting that retained deficit into one of these quantities would be new input. The local IIC construction provides rooted limiting objects for that investigation, but currently gives neither a scale-uniform intersection estimate nor the mass-fluctuation deficit.

## Review

The inverse coupling, both path counterexamples, the mandatory-set comparison, the fixed-root IIC passage, and the mass-cumulant identities were independently checked by a second agent. Another agent independently checked the fractional Gaussian construction, its reflected resolvent identity, and the exponent in (15). The finite-tree and Gaussian counterexamples have deliberately restricted logical scopes: neither is a counterexample to the exact critical \(\mathbb Z^3\) conjecture.
