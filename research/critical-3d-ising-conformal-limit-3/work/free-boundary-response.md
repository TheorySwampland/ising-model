# Exact free-boundary deletion and its auxiliary response

Date: 2026-10-12. This note identifies an exact boundary weight that converts the prescribed critical Ising state into the actual free law on a separated finite domain. It retains the original magnetic normalizer and gives quantitative entropy and total-variation costs for this change of boundary law. No positive Coulomb-amplitude assumption is needed. The result does not give a free-boundary upper covariance estimate or exclude the branch \(A_c>0\).

The distinction matters for [auxiliary boundary scaling](auxiliary-boundary-scaling.md): convergence averaged over the original boundary law does not automatically survive the deletion weight below. The missing response is an explicit weighted expectation of the original boundary likelihood.

## Exact deletion

First work in a finite induced subgraph \(V\subset\mathbb Z^3\), with free boundary and the prescribed coupling \(\beta=\beta_c\). Write

\[
\mathcal Z_V=\sum_{\sigma\in\{-1,1\}^V}
\exp\left\{\beta\sum_{\{x,y\}\in E(V)}\sigma_x\sigma_y\right\},
\qquad B=\lambda I+\beta\mathsf A_V,
\qquad \lambda>6\beta.
\tag{1}
\]

The auxiliary parameter \(\lambda\) is fixed; it does not change any physical coupling. Let \(P\) be the exact joint law

\[
\sigma\sim\mu_V^{\mathrm f},\qquad
\phi=B\sigma+\xi,\qquad
\xi\sim N(0,B)\text{ independently},
\tag{2}
\]

and let \(\nu\) be its auxiliary marginal. For \(S\subset V\), put \(C=V\setminus S\), \(n=|S|\), and

\[
W_S(\phi_S)=\prod_{s\in S}\operatorname{sech}\phi_s,
\qquad a_S=E_\nu W_S,
\qquad \rho_S=W_S/a_S,
\qquad dQ=\rho_S\,dP.
\tag{3}
\]

Let \(q\) denote the auxiliary marginal of \(Q\). Then

\[
\boxed{
a_S=e^{-\lambda n/2}\,2^n\frac{\mathcal Z_C}{\mathcal Z_V},
\qquad
\sigma_C\text{ under }Q\sim\mu_C^{\mathrm f},
\qquad
\phi\mid\sigma_C=\tau\text{ under }Q
\sim N(B_{\cdot,C}\tau,B).
}
\tag{4}
\]

Here \(\mathcal Z_C\) includes only the original edges with both endpoints in \(C\). Thus if \(S\) contains every exterior neighbor of a finite set \(I\subset C\), the retained spins in \(I\) have exactly \(\mu_I^{\mathrm f}\). This is actual vertex deletion at the original coupling, with no residual boundary field or signed interaction.

For completeness, let \(\gamma_B\) be the centered Gaussian law of covariance \(B\). The exact joint density in (2) is

\[
P(\sigma,d\phi)
=\mathcal Z_V^{-1}e^{-\lambda|V|/2}
e^{\sum_{x\in V}\phi_x\sigma_x}\gamma_B(d\phi).
\tag{5}
\]

After multiplying by \(W_S\) and summing over \(\sigma_S\), the factor \(\prod_{s\in S}2\cosh\phi_s\) cancels, leaving

\[
2^n\mathcal Z_V^{-1}e^{-\lambda|V|/2}
e^{\sum_{x\in C}\phi_x\tau_x}\gamma_B(d\phi).
\tag{6}
\]

Gaussian integration gives

\[
\int e^{\phi_C\cdot\tau}\,d\gamma_B
=e^{\frac12\tau^{\mathsf T}B_{CC}\tau}
=e^{\lambda|C|/2}
\exp\left\{\beta\sum_{\{x,y\}\in E(C)}\tau_x\tau_y\right\}.
\tag{7}
\]

Equations (4) follow by normalization and Gaussian completion of the square. The deleted spins \(\sigma_S\), if retained as auxiliary variables in \(Q\), still have the original product Bernoulli kernel conditional on \(\phi\); they are not vertices of the free graph \(C\).

Let \(m_S\) be the number of edges in \(E(V)\) with at least one endpoint in \(S\). Then \(m_S\le6n\), and

\[
\boxed{
e^{-\lambda n/2-\beta m_S}\le a_S\le e^{-\lambda n/2}.
}
\tag{8}
\]

Indeed, for each fixed \(\tau\in\{-1,1\}^C\), the removed-edge energy has mean zero under independent uniform signs on \(S\). Jensen's inequality and the pointwise energy upper bound give

\[
2^n\le
\sum_{\eta\in\{-1,1\}^S}e^{\beta E_{\mathrm{removed}}(\eta,\tau)}
\le2^n e^{\beta m_S}.
\tag{9}
\]

Multiplying by the retained energy and summing over \(\tau\) proves (8).

## Infinite-state passage

Keep \(S\) and the separated finite interior \(I\) fixed and exhaust \(\mathbb Z^3\) by finite free graphs. The prescribed critical state is their free limit. The auxiliary vector \(\phi_S\) reads only the spins in \(S\) and their nearest neighbors, together with a Gaussian vector whose covariance is eventually the fixed matrix \(B_{SS}\). Thus bounded functions of any fixed collection of spins and auxiliary coordinates converge, as do their expectations after multiplication by the bounded continuous weight \(W_S\).

The bound (8) keeps the limiting denominator positive. Consequently the normalized tilted laws converge on every finite record. On the retained spins their limit is the free exhaustion law on \(\mathbb Z^3\setminus S\), and the marginal on \(I\) is exactly \(\mu_I^{\mathrm f}\). In this limit the representation in (4) remains valid on every finite auxiliary record, with \(\xi\sim N(0,\lambda I+\beta\mathsf A)\) independent of the retained free spins. All bounds below are uniform in the ambient graph and therefore persist in this limit. Infinite products over an entire plane are not used.

## Magnetic response with the original normalizer

Let \(U\) be a finite spin source supported in \(I\), and use the unchanged original normalizer

\[
Z(t)=E_P e^{tU},\qquad
L_t^S=\frac{E_P[e^{tU}\mid\phi_S]}{Z(t)},
\qquad
z_I^{\mathrm f}(t)=E_{\mu_I^{\mathrm f}}e^{tU}.
\tag{10}
\]

The density in (3) depends only on the observed boundary record. Hence it leaves the conditional source law given that record unchanged, and (4) yields the exact identity

\[
\boxed{
z_I^{\mathrm f}(t)
=Z(t)E_\nu[\rho_S L_t^S]
=Z(t)E_q L_t^S.
}
\tag{11}
\]

In particular, the free-domain correction to the original magnetic free energy is precisely

\[
\log z_I^{\mathrm f}(t)-\log Z(t)=\log E_q L_t^S.
\tag{12}
\]

The same statement holds for a vector source and every finite real parameter vector. No source normalizer has been dropped or replaced by an auxiliary normalizer.

For an odd source \(U\), both the original and deleted laws are spin-flip symmetric. Define

\[
h_S=E_P[U\mid\phi_S],\qquad
v_S=\operatorname{Var}_P(U\mid\phi_S).
\tag{13}
\]

Differentiating (11) at zero gives

\[
\boxed{
\operatorname{Var}_{\mu_I^{\mathrm f}}(U)
=E_q[v_S+h_S^2],
\qquad
\operatorname{Var}_P(U)=E_\nu[v_S+h_S^2].
}
\tag{14}
\]

Thus the desired free covariance control is an estimate under \(q\), not merely an averaged conditional estimate under \(\nu\). The auxiliary conditional law may contain signed Schur-complement interactions, so ferromagnetic covariance comparison cannot be applied to it without a separate justification.

## Entropy cost

Write \(q^S,\nu^S\) for the laws of \(\phi_S\). Since \(\rho_S\) depends only on this record,

\[
D(q\Vert\nu)=D(q^S\Vert\nu^S)
=E_q\log W_S-\log a_S.
\tag{15}
\]

Under (4), for every \(s\in S\),

\[
\phi_s=\beta\sum_{\substack{u\notin S\\u\sim s}}\tau_u+\xi_s,
\qquad |E[\phi_s\mid\tau]|\le6\beta,
\qquad \operatorname{Var}(\xi_s)=\lambda.
\tag{16}
\]

The elementary bound \(\log\operatorname{sech}x\ge-|x|\) implies

\[
E_q\log W_S\ge-n\left(6\beta+\sqrt{2\lambda/\pi}\right).
\tag{17}
\]

Together with (8) and \(\log W_S\le0\), this proves

\[
\boxed{
c_\lambda n\le D(q^S\Vert\nu^S)
\le(\lambda/2+6\beta)n,
\qquad
c_\lambda=\lambda/2-6\beta-\sqrt{2\lambda/\pi}.
}
\tag{18}
\]

The lower bound is useful for sufficiently large fixed \(\lambda\), when \(c_\lambda>0\). Jensen's inequality then gives the corresponding density cost

\[
\boxed{
\|\rho_S\|_{L^2(\nu)}^2
=E_q\rho_S
\ge e^{E_q\log\rho_S}
\ge e^{c_\lambda n}.
}
\tag{19}
\]

These are costs for the same original model and a fixed exact auxiliary representation. No scale-dependent physical parameter is introduced.

## Exponential separation of boundary laws

The distinction can be witnessed by an explicit bounded statistic, rather than inferred from divergent entropy. Choose once and for all

\[
\lambda\ge\max\{24\beta,32\log8\}.
\tag{20}
\]

For nonempty \(S\), let \(R\subset S\) be the larger of the two lattice parity classes, so \(r=|R|\ge n/2\). The Gaussian coordinates \((\xi_s)_{s\in R}\) are independent, because \(B_{su}=0\) for distinct sites of the same parity. Put

\[
J_s=\mathbf1_{\{|\phi_s|\le\lambda/2\}},\qquad
A_S=\left\{r^{-1}\sum_{s\in R}J_s\ge\frac12\right\}.
\tag{21}
\]

Under the original law, conditional on every spin,

\[
|E[\phi_s\mid\sigma]|\ge\lambda-6\beta;
\tag{22}
\]

under the deletion law, conditional on the retained spins, the corresponding absolute mean is at most \(6\beta\) by (16). In either case the distance to the relevant threshold is at least \(\lambda/4\). The Gaussian tail bound therefore gives, uniformly in the conditioning spins,

\[
E_\nu[J_s\mid\sigma]\le2e^{-\lambda/32}\le\frac14,
\qquad
E_q[J_s\mid\tau]\ge1-2e^{-\lambda/32}\ge\frac34.
\tag{23}
\]

The indicators on \(R\) are independent under each of these conditional laws. Hoeffding's inequality, followed by averaging over the spins, yields

\[
\nu(A_S)\le e^{-r/8}\le e^{-n/16},\qquad
q(A_S^c)\le e^{-r/8}\le e^{-n/16}.
\tag{24}
\]

Consequently, with total variation defined as the supremum over events,

\[
\boxed{
\|q^S-\nu^S\|_{\mathrm{TV}}\ge1-2e^{-n/16}.
}
\tag{25}
\]

For any sequence of nonempty finite separators with \(|S|\to\infty\), the statistic \(\mathbf1_{A_S}\) has \(L^2(\nu)\)-norm tending to zero but expectation under \(q\) tending to one. Hence ordinary \(L^2(\nu)\) approximation alone cannot imply approximation after the exact free-boundary change of law.

## Remaining response estimate

Suppose an original-boundary likelihood admits a decoder \(\ell_{N,t}\), and write

\[
r_{N,t}=L_{N,t}^{S_N}-\ell_{N,t}.
\tag{26}
\]

The free-boundary passage through that decoder requires an estimate such as

\[
\sup_{t\in K}\left|E_{q_N}r_{N,t}\right|\longrightarrow0
\tag{27}
\]

for compact source-parameter sets \(K\), together with control of \(E_{q_N}\ell_{N,t}\). The ordinary estimate \(E_\nu|r_{N,t}|^2\to0\), even uniformly on \(K\), supplies neither statement: the naive Cauchy–Schwarz transfer contains the density norm in (19), and (24) gives an explicit failure of any generic bounded-observable transfer. This does not prove failure for the particular magnetic residual in (26); that residual may have additional structure requiring a new argument.

Thus (11) is an exact native free-domain response formula, while (18) and (25) quantify why convergence for typical original boundary records does not settle it. A free-boundary upper covariance bound and any resulting exclusion of \(A_c>0\) remain unproved.
