# Entropy coupling of the two source explorations

Research date: 2026-10-09. Baseline: 21d2d30. Two legal color explorations admit a common prediction process built from their separate source posteriors. Its transcript law is within total variation \(\delta\) of the actual four-source coexistence transcript law, where \(\delta\) is the original normalized fourth deficit. An exact nonnegative entropy decomposition also bounds the overlap of the two source-induced query biases. At critical scale, both squared-bias budgets remain of order \(\log R\) under the coexistence law whenever \(\delta\) stays bounded away from one.

The new quantity is a mutual response on a shared history, with the opposite colors retaining their original dependence. A pointwise interior-posterior estimate also puts a positive fraction of each coexistence squared-bias budget outside every radius \(R^\lambda\), \(0<\lambda<1/2\), for one policy with a fair observed choice of color order. Both unnormalized budgets diverge outside balls of radius proportional to \(R\), without a claimed rate or positive normalized fraction there. The construction does not sample two independent source-conditioned clusters. It does not prove a positive macroscopic deficit: a spatial lower estimate for the overlap is still missing.

## Original marked law

Retain the finite free zero-field Ising graph, two-replica allocation, conditional plus and minus FK colors, and four independently drawn marks from [the original source exploration](../work/source-cluster-exploration-drift.md#original-marked-law). Initially the graph is a finite induced subgraph of \(\mathbb Z^3\), with uniform coupling \(\beta>0\). Write

\[
\begin{gathered}
W_i=\sum_xw_i(x),\qquad
M_i=\sum_xw_i(x)\sigma_x,\qquad C_{ij}=\mathbb E(M_iM_j),\\
\pi_{\mathbf x}=\prod_{i=1}^4\frac{w_i(x_i)}{W_i},
\qquad
q_{ij}=\frac{C_{ij}}{2W_iW_j},
\qquad
A=A_{x_1x_2}^+,\quad B=A_{x_3x_4}^-.
\end{gathered}
\]

All four marks keep this product prior in the original law \(\mathbb P\). The accepted joint-color identity is

\[
\boxed{
\delta=\frac{-\kappa(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
=1-\frac{q_\cap}{q_{12}q_{34}},
\qquad
q_\cap=\mathbb E(AB).
}
\tag{1}
\]

Assume \(q_{12}q_{34}>0\). If \(q_\cap=0\), then \(\delta=1\); the coexistence statements below are needed only when \(q_\cap>0\). Put

\[
\mathbb P^\cap=\mathbb P(\,\cdot\mid A=B=1),
\qquad
L=-\log(1-\delta).
\]

This is the actual joint source law. Its normalizer \(q_\cap\) is kept explicit and is not substituted for the two pair normalizers in (1).

## A legal two-color history

A policy may query an unknown allocation bit. It may query a plus or minus FK edge only after both endpoint allocation bits are known. A query of a plus edge is coded by its open indicator; a query of a minus edge is coded by its closed indicator. Thus value one is increasing in the common order

\[
(\eta,\omega^+,1-\omega^-).
\]

Inactive-color edges are deterministic. A policy uses all four marks and the full previous transcript, and never queries a coordinate twice. A realized adaptive record imposes no condition beyond its recorded answers. Its stopping time \(T\) determines both \(A\) and \(B\). In finite volume the horizon is bounded. Alternating the standard root explorations of \(C_{x_1}^+\) and \(C_{x_3}^-\), with cached allocation answers, is one example.

The plus-only endpoint-before-edge restriction is the one in [Alcalde López–Heeney–Lis, Lemma 3.3 and Remark 3.4](https://arxiv.org/html/2602.05886v1#S3.SS1). The following argument supplies the two-color extension used here at the independent-replica parameter \(U=0\). No statement about conditioning only on a source event is imported.

Fix a compatible history. Let \(K_+\) and \(K_-\) be its known plus and minus allocation sets. Every observed active open bond contributes \(2\sinh(2\beta)\) times equality of the two corresponding color spins. Every observed active closed bond contributes \(e^{-2\beta}\), independent of those spins. Consequently, after removing constants depending only on the history, the remaining allocation density is

\[
\boxed{
\mathbf1_{\{K_+\subset S,\ K_-\subset S^c\}}\,
Z_+^{\,\mathrm{hist}}(S)\,
Z_-^{\,\mathrm{hist}}(S^c).
}
\tag{2}
\]

Each factor is a zero-field ferromagnetic partition function with observed closed edges deleted and observed open edges imposing spin identifications. Crucially, both endpoints of every identification are in the corresponding fixed set \(K_+\) or \(K_-\). These vertices are present in that color for every remaining allocation.

Represent each identification by a ferromagnetic coupling \(J\to\infty\), dividing its partition function by the common factor \(e^J\) for each identified edge. For finite \(J\), the accepted induced-partition log-supermodularity applies, also with the fixed color vertices required to be present. The divisors are independent of the remaining allocation. Passing to the limit preserves the lattice inequality. Both factors in (2) are therefore log-supermodular; complementation preserves that property, as do the fixed allocation pins.

Conditional on the allocation and history, the unobserved FK colors remain independent. Each retains FK association with the observed open edges wired and closed edges deleted. Enlarging \(S\) increases the plus FK law and decreases the minus FK law. Hence the conditional law of \((\omega^+,1-\omega^-)\) is associated and its increasing expectations increase with \(\eta\). Combining this with allocation FKG proves association of the complete common order under the fixed history. In particular, \(A\) is increasing and \(B\) is decreasing.

Uniform original-law finite energy also survives both colors of query. An unobserved allocation vertex has no previously queried incident edge, by the endpoint restriction. Its two possible color insertion factors are \(2\mathbb E\cosh(2\beta\sum_{u\sim v}\sigma_u)\), between \(2\) and \(2e^{12\beta}\), even with the fixed identifications elsewhere. Thus its probability is in \([\epsilon_\beta,1-\epsilon_\beta]\), where \(\epsilon_\beta=(1+e^{12\beta})^{-1}\). For an active FK edge its open probability is between \(\tanh(2\beta)\) and \(1-e^{-4\beta}\); reversing a minus query preserves a uniform interval. Set

\[
\zeta=\min\{\epsilon_\beta,\tanh(2\beta),e^{-4\beta}\},
\qquad
\varkappa=\zeta(1-\zeta)>0.
\]

Every nondegenerate original query has \(p_t\in[\zeta,1-\zeta]\), and therefore \(p_t(1-p_t)\ge\varkappa\). These statements concern a fully recorded legal history under the original law. Neither source-conditioned nor coexistence-conditioned FKG is asserted.

## Source prediction

Let \(\mathcal F_t\) contain the marks and the first \(t\) answers. Before the next query \(\xi_{t+1}\), write

\[
a_t=\mathbb E(A\mid\mathcal F_t),\quad
b_t=\mathbb E(B\mid\mathcal F_t),\quad
h_t=\mathbb E(AB\mid\mathcal F_t),\quad
p_t=\mathbb P(\xi_{t+1}=1\mid\mathcal F_t).
\]

For a nondegenerate query let \(a_t^r,b_t^r\) be the child means, \(r\in\{0,1\}\). Original-history association gives \(a_t^1\ge a_t^0\) and \(b_t^1\le b_t^0\). On histories with \(a_tb_t>0\), Bayes' formula gives the separate source predictions and biases

\[
\begin{aligned}
p_t^A&=\mathbb P(\xi_{t+1}=1\mid\mathcal F_t,A=1),
&\alpha_t^A&=p_t^A-p_t
=\frac{p_t(1-p_t)(a_t^1-a_t^0)}{a_t}\ge0,\\
p_t^B&=\mathbb P(\xi_{t+1}=1\mid\mathcal F_t,B=1),
&\alpha_t^B&=p_t-p_t^B
=\frac{p_t(1-p_t)(b_t^0-b_t^1)}{b_t}\ge0.
\end{aligned}
\tag{3}
\]

These are original-law source posteriors at the same history. Under \(\mathbb P^\cap\), \(h_t>0\), and hence \(a_tb_t>0\), almost surely. Let \(s_t=\mathbb P^\cap(\xi_{t+1}=1\mid\mathcal F_t)\) be the actual joint prediction. It is not assumed to lie between \(p_t^A\) and \(p_t^B\).

Use \(P_t,P_t^A,P_t^B\) for the Bernoulli distributions with the corresponding parameters, and \(P_t^\cap=\mathrm{Bern}(s_t)\). Define

\[
\boxed{
z_t=\sum_{r=0}^1\frac{P_t^A(r)P_t^B(r)}{P_t(r)}
=1-\Gamma_t,
\qquad
\Gamma_t=\frac{\alpha_t^A\alpha_t^B}{p_t(1-p_t)}.
}
\tag{4}
\]

The identity follows by expanding \(p_t^A=p_t+\alpha_t^A\) and \(p_t^B=p_t-\alpha_t^B\). Equivalently,

\[
z_t=\frac{\mathbb E(a_{t+1}b_{t+1}\mid\mathcal F_t)}{a_tb_t}.
\]

Since \(\mathbb E(a_{t+1}b_{t+1}\mid\mathcal F_t)\ge h_t>0\) on coexistence histories, \(0<z_t\le1\) there. Normalize the product prediction by

\[
\widehat P_t(r)=\frac{P_t^A(r)P_t^B(r)}{P_t(r)z_t},
\qquad
\widehat p_t=\widehat P_t(1).
\tag{5}
\]

Its parameter satisfies \(p_t^B\le\widehat p_t\le p_t^A\), directly from (5), including limiting zero or one values. On a deterministic query all four predictions coincide; set both biases and \(\Gamma_t\) to zero, \(z_t=1\), and use that common deterministic prediction.

## A coupled prediction law

For fixed marks, put \(a_0=\mathbb P(A=1\mid\mathbf x)\), \(b_0=\mathbb P(B=1\mid\mathbf x)\), and \(h_0=\mathbb P(AB=1\mid\mathbf x)\). The two initial source probabilities depend on disjoint pairs of marks. Therefore

\[
\sum_{\mathbf x}\pi_{\mathbf x}a_0b_0=q_{12}q_{34},
\qquad
\bar\nu(\mathbf x)=\frac{\pi_{\mathbf x}a_0b_0}{q_{12}q_{34}}
\tag{6}
\]

is a probability law, the product of the two original pair-source mark marginals.

Define an auxiliary transcript law \(\mathbb Q\) as follows. Draw marks with \(\bar\nu\), and use the same legal policy, choosing every answer by \(\widehat P_t\). If \(z_t=0\), send the process to a cemetery state. Ordinary transitions have \(a_{t+1}b_{t+1}>0\). Consequently every ordinary completed transcript has \(A=B=1\). In infinite volume, \(\mathbb Q\) is also allowed a nonterminating transcript.

This construction combines two predictions on one shared allocation and edge history. Its marks and all query posteriors are specified by the original model. It is not a product law of colored configurations or clusters, and its initial change from \(\pi\) is exactly the explicit pair normalization in (6).

For comparisons with \(\mathbb Q\), write \(\mathbb P^\cap\) also for its pushforward to the marks and complete transcript, retaining the cemetery and nontermination outcomes with zero mass. The comparison is on this transcript space. All bias and information expectations below are expectations of transcript-measurable quantities under the actual marked model.

For every ordinary completed coexistence transcript, the separate Bayes factors telescope:

\[
\frac{P_t^A(\xi_{t+1})}{P_t(\xi_{t+1})}
=\frac{a_{t+1}}{a_t},
\qquad
\frac{P_t^B(\xi_{t+1})}{P_t(\xi_{t+1})}
=\frac{b_{t+1}}{b_t}.
\]

At completion \(a_T=b_T=1\). Including the initial marked density in (6), the exact transcript density is therefore

\[
\boxed{
\frac{d\mathbb P^\cap}{d\mathbb Q}
=\frac1{1-\delta}\prod_{t<T}z_t
\le\frac1{1-\delta}.
}
\tag{7}
\]

The derivative is zero on the cemetery and nonterminating parts of \(\mathbb Q\). In finite volume this is a direct calculation on finitely many transcripts.

In particular, \(\mathbb Q\ge(1-\delta)\mathbb P^\cap\) as measures. For \(0<\delta<1\), their difference divided by \(\delta\) is a probability measure. Hence

\[
\boxed{
\operatorname{TV}(\mathbb P^\cap,\mathbb Q)\le\delta,
\qquad
\mathbb Q(\text{cemetery or nontermination})\le\delta.
}
\tag{8}
\]

Here \(\operatorname{TV}=\frac12\|\cdot\|_1\). For \(\delta=0\), the two laws coincide. Thus a lower bound on an actual failure probability of this shared prediction process would lower-bound the original deficit, without the invalid independent-cluster replacement.

## Positive entropy decomposition

Taking logarithms in (7) gives the first exact decomposition:

\[
\boxed{
L=D(\mathbb P^\cap\Vert\mathbb Q)
+\mathbb E^\cap\sum_{t<T}[-\log z_t].
}
\tag{9}
\]

Both terms are nonnegative. This gives \(D(\mathbb P^\cap\Vert\mathbb Q)\le L\), uniformly in the number of queries.

The mark and query terms can be retained separately. The actual coexistence mark marginal is

\[
\nu_\cap(\mathbf x)=\frac{\pi_{\mathbf x}h_0}{q_\cap}.
\]

Tuples with \(h_0=0\) have no \(\nu_\cap\)-mass. Conditional association at the initial fixed marks gives \(h_0\le a_0b_0\). Define

\[
I_A=\mathbb E^\cap\log\frac1{a_0},
\qquad I_B=\mathbb E^\cap\log\frac1{b_0},
\qquad
I_\times=\mathbb E^\cap\log\frac{a_0b_0}{h_0}\ge0.
\]

Then

\[
\boxed{
D(\nu_\cap\Vert\bar\nu)=L-I_\times\ge0,
\qquad
L=D(\nu_\cap\Vert\bar\nu)
+\mathbb E^\cap\sum_{t<T}
\left[\mathrm{kl}(s_t\Vert\widehat p_t)-\log z_t\right].
}
\tag{10}
\]

The second formula is the entropy chain rule for (9). It explicitly retains the interaction in the four marked sources instead of averaging a fixed-tuple entropy with the wrong mark law.

For completeness, the pointwise query identity is

\[
\begin{aligned}
&\mathrm{kl}(s_t\Vert p_t^A)
+\mathrm{kl}(s_t\Vert p_t^B)
-\mathrm{kl}(s_t\Vert p_t)\\
&\hspace{16mm}
=\mathrm{kl}(s_t\Vert\widehat p_t)-\log z_t\ge0.
\end{aligned}
\tag{11}
\]

Indeed, for either answer \(r\), the logarithm on the left combines to
\(\log(P_t^\cap(r)P_t(r)/(P_t^A(r)P_t^B(r)))\), which differs from the log ratio to \(\widehat P_t\) by \(-\log z_t\). Zero terms have the usual relative-entropy convention. The actual joint query law is supported where both separate source laws are positive, so these expressions are well-defined. No order on \(s_t\) is used.

Since \(-\log(1-x)\ge x\) and \(p_t(1-p_t)\le1/4\), (4) and (9) imply, for every predictable selector \(0\le\chi_t\le1\),

\[
\boxed{
4\,\mathbb E^\cap\sum_{t<T}
\chi_t\alpha_t^A\alpha_t^B
\le L,
\qquad
\delta\ge
1-\exp\!\left[-4\mathbb E^\cap\sum_{t<T}
\chi_t\alpha_t^A\alpha_t^B\right].
}
\tag{12}
\]

The same first bound holds with
\(\min\{(\alpha_t^A)^2,(\alpha_t^B)^2\}\) in place of the product. In particular, it bounds the shared squared source response on queries in any prescribed spatial region. For disjoint regions the selected contributions add within the same bound. This is a statement under the actual coexistence law, with no query-count factor and no independent-cluster collision probability.

## Source information budget

The joint law still has to learn each source event. Its three query-relative-entropy costs are

\[
\begin{aligned}
K_0&:=\mathbb E^\cap\sum_{t<T}
\mathrm{kl}(s_t\Vert p_t)=I_A+I_B+I_\times,\\
K_A&:=\mathbb E^\cap\sum_{t<T}
\mathrm{kl}(s_t\Vert p_t^A)=I_B+I_\times,\\
K_B&:=\mathbb E^\cap\sum_{t<T}
\mathrm{kl}(s_t\Vert p_t^B)=I_A+I_\times.
\end{aligned}
\tag{13}
\]

For fixed marks these are respectively the entropies of conditioning the original law on \(AB=1\), the \(A\)-source law on \(B=1\), and the \(B\)-source law on \(A=1\). Their terminal likelihoods are \(1/h_0\), \(a_0/h_0\), and \(b_0/h_0\). Averaging with \(\nu_\cap\) proves (13). Only query costs appear: the mark costs are already retained in (10).

Put

\[
J_A=\mathbb E^\cap\sum_{t<T}(\alpha_t^A)^2,
\qquad
J_B=\mathbb E^\cap\sum_{t<T}(\alpha_t^B)^2,
\qquad
K_{\mathrm{pred}}=\mathbb E^\cap\sum_{t<T}
\mathrm{kl}(s_t\Vert\widehat p_t)\le L.
\]

There are two-sided bounds

\[
\boxed{
\begin{aligned}
\varkappa(I_A-K_{\mathrm{pred}})_+
&\le J_A\le I_A+2I_B+2I_\times,\\
\varkappa(I_B-K_{\mathrm{pred}})_+
&\le J_B\le 2I_A+I_B+2I_\times.
\end{aligned}
}
\tag{14}
\]

For the first lower bound, let
\(\ell_A(r)=\log(P_t^A(r)/P_t(r))\). This is increasing in \(r\), and \(\widehat p_t\le p_t^A\). The two-point entropy variational inequality and this ordering give

\[
\begin{aligned}
\mathbb E_{\mathrm{Bern}(s_t)}\ell_A
&\le \mathrm{kl}(s_t\Vert\widehat p_t)
+\log\mathbb E_{\widehat P_t}e^{\ell_A}\\
&\le \mathrm{kl}(s_t\Vert\widehat p_t)
+\log\mathbb E_{P_t^A}e^{\ell_A}\\
&=\mathrm{kl}(s_t\Vert\widehat p_t)
+\log\!\left(1+\frac{(\alpha_t^A)^2}{p_t(1-p_t)}\right)\\
&\le \mathrm{kl}(s_t\Vert\widehat p_t)
+\frac{(\alpha_t^A)^2}{\varkappa}.
\end{aligned}
\tag{15}
\]

The expected log likelihoods telescope to \(I_A\), proving the lower bound in (14). For \(B\), \(\ell_B\) is decreasing and \(\widehat p_t\ge p_t^B\); the same argument applies. If a separate source prediction is deterministic, its unsupported answer also has zero joint and product-prediction mass. The calculation restricts to that support, or follows by a limit; it requires no uniform source-law logit bound.

For the upper bound, the elementary square inequality and Pinsker's inequality give

\[
\begin{aligned}
(\alpha_t^A)^2
&=(p_t^A-p_t)^2\\
&\le2(s_t-p_t)^2+2(s_t-p_t^A)^2\\
&\le\mathrm{kl}(s_t\Vert p_t)
+\mathrm{kl}(s_t\Vert p_t^A).
\end{aligned}
\]

Sum and use \(K_0+K_A\) from (13). The other bound uses \(K_0+K_B\). This verifies the matching upper bounds without applying finite energy to the source or coexistence laws.

## Information after a stopping phase

For any legal stopping phase \(\tau\le T\), put

\[
J_A(\tau,T)=\mathbb E^\cap\sum_{\tau\le t<T}(\alpha_t^A)^2,
\qquad
K_{\mathrm{pred}}(\tau,T)=
\mathbb E^\cap\sum_{\tau\le t<T}
\mathrm{kl}(s_t\Vert\widehat p_t).
\]

Multiplying (15) by the predictable indicator \(\mathbf1_{\{\tau\le t\}}\) and telescoping from \(\tau\) to \(T\) gives

\[
\boxed{
J_A(\tau,T)
\ge\varkappa\left[
\mathbb E^\cap\log\frac1{a_\tau}
-K_{\mathrm{pred}}(\tau,T)\right]_+
\ge\varkappa\left[
\mathbb E^\cap\log\frac1{a_\tau}-L\right]_+.
}
\tag{16}
\]

The same statement holds for \(B\), with \(b_\tau\). The cost subtracted here is the actual continued product-prediction entropy, bounded by the original deficit entropy \(L\). It is not a new source-conditioning cost. A pointwise cap \(a_\tau\le u<1\) therefore gives \(J_A(\tau,T)\ge\varkappa[\log(1/u)-L]_+\). Turning this time-tail bound into a spatial bound requires a policy that has already queried all source-sensitive coordinates inside the chosen region.

## Actual critical law

At each fixed source scale, use the actual critical free state and the same original marks. The accepted [colored-cluster nonpercolation theorem](../work/colored-cluster-nonpercolation.md) makes each root color cluster finite almost surely under the original law. This remains true under \(\mathbb P^\cap\), which is an ordinary fixed-event conditioning with positive probability. Alternating the two root explorations, or completing one root exploration and then the other, therefore has finite \(T\) almost surely under both laws; no expected cluster-size bound is required.

A fixed pair of finite root-cluster records, together with any fixed local history, is a local cylinder. Their joint atom masses sum to one. The same countable-atom passage as in the accepted single-source interface therefore gives the two-root conditional limits. The two-color history association and original-query finite-energy bounds pass at each fixed history. This does not posit association under the coexistence tilt.

The prediction process \(\mathbb Q\) is defined by its finite-history kernels, with a cemetery state as above. It need not be assumed to terminate. Every finite completed transcript has exactly the density (7) in the actual law, and these transcripts carry all of \(\mathbb P^\cap\). Thus (7)–(10), including the nontermination bound, hold directly on the countable completed-transcript space with the remaining \(\mathbb Q\)-mass retained. The density is bounded by \(e^L\); its negative entropy part is integrable because \(-x\log x\le1/e\) on \(0\le x\le1\). In particular, the hazard sum in (9) is integrable.

The entropy identities (13) can also be passed by stopping at \(T\wedge n\). At fixed marks the remaining joint-source entropy is
\(h_0^{-1}\mathbb E[-h_{T\wedge n}\log h_{T\wedge n}]\), which tends to zero by bounded convergence. For the reference \(A\)-source law the analogous posterior is \(h_t/a_t\); its remaining entropy tends to zero under that law by the same bounded function. The \(B\)-source case is identical. There are finitely many source tuples at fixed scale, so averaging causes no extra limit issue.

For (15), the partial expected log likelihood is
\(\mathbb E^\cap\log(a_{T\wedge n}/a_0)\). Its difference from \(I_A\) tends to zero: at fixed marks,

\[
\mathbb E^\cap[-\log a_{T\wedge n}]
=h_0^{-1}\mathbb E[
-h_{T\wedge n}\log a_{T\wedge n}]
\le h_0^{-1}\mathbb E[
-a_{T\wedge n}\log a_{T\wedge n}],
\]

and the latter tends to zero by bounded convergence. The nonnegative query sums pass monotonically. For a stopping phase \(\tau\le T\), the same Bayes identity gives integrability of \(-\log a_\tau\) at fixed marks, using \(h_\tau\le a_\tau\) and \(-a_\tau\log a_\tau\le1/e\). Thus (16) passes as well. These arguments justify the budget bounds without an unbounded-logit or unbounded-time interchange.

Now take the original four fixed disjoint smooth source profiles at scale \(R\). The accepted homogeneous critical pointwise envelopes give, uniformly over original tuples,

\[
cR^{-2}\le a_0,b_0\le CR^{-1}.
\]

Thus, even though the actual coexistence mark law is \(\nu_\cap\),

\[
\log R-C\le I_A,I_B\le2\log R+C.
\]

If \(\delta\le\delta_*<1\), with fixed \(\delta_*\), then \(I_\times,K_{\mathrm{pred}}\le L\le-\log(1-\delta_*)\). Equation (14) proves

\[
\boxed{
J_A\asymp\log R,\qquad J_B\asymp\log R
\quad\text{under }\mathbb P^\cap.
}
\tag{17}
\]

The constants may depend on the fixed profiles, \(\beta_c\), and \(\delta_*\), but not on the number of revealed queries or the outer volume.

Combining (12) and (17), the normalized overlap obeys

\[
\boxed{
\frac{\mathbb E^\cap\sum_{t<T}\alpha_t^A\alpha_t^B}
{\sqrt{J_AJ_B}}
\le \frac{C[-\log(1-\delta)]}{\log R}.
}
\tag{18}
\]

The same upper bound holds for any spatially selected numerator. Both source budgets remain logarithmic, but their simultaneous action under coexistence has a separate entropy cost controlled by the actual deficit.

## Spatial budget under coexistence

This section uses the separately proved [maximum-interior-history estimate](../work/source-query-spatial-spread.md#maximum-interior-history) and its [shell-boundary consequence](../work/source-query-spatial-spread.md#pinning-estimate-at-the-original-coupling), equations (7)–(11). The complete derivation was read in its proof-review freeze, SHA-256 ce614765042c933475d581a59c3ea0355ec458fd75c1541c90b179d35e97995f; subsequent source and canonical provenance updates preserve that proof. The input is its pointwise cap on the original-law posterior, not its later entropy average under a different source law.

Assume every original first-pair and second-pair choice has \(\ell^1\) separation at least \(\rho R\), and that all supports lie in a set of diameter \(C_0R\). Both conditions hold for the original fixed disjoint compact profiles, with suitable fixed constants.

First fix the policy that completes the radial plus-cluster exploration before starting a legal minus-cluster exploration. For \(K_r^A=x_1+[-r,r]^3\cap\mathbb Z^3\), the radial phase queries every allocation coordinate in the cube and every internal plus edge, finishing the entire phase before any complete-cluster stop. Let \(\tau_r^A\) be its phase-end time. On \(AB=1\), \(x_2\notin K_r^A\) prevents an earlier complete-cluster stop. The credited pointwise estimate gives

\[
\boxed{
a_{\tau_r^A}\le \frac{Cr^2}{R},
\qquad 1\le r\le\rho R/6.
}
\tag{19}
\]

It holds under coexistence because these are the same original-law posteriors on compatible plus histories; conditioning further on \(B\) only changes how those histories are averaged.

Define the radius of an allocation query about \(v\) from the first root by \(\|v-x_1\|_\infty\), and the radius of a bond query \(uv\) by the maximum of the two endpoint distances. Every plus or allocation query after \(\tau_r^A\) in the first stage has radius greater than \(r\), because all internal coordinates have already been queried. Once the first stage is complete, \(A\) is known and \(\alpha_t^A=0\), including on later minus queries inside the cube. Thus the time-tail squared \(A\)-bias in (16) is precisely its spatial exterior budget for this policy. There is no assertion that the same equivalence holds for arbitrary interleaved interior minus queries.

Now draw a fair seed \(U\in\{A,B\}\), independently of the configuration and all four marks, and observe it in \(\mathcal F_0\). For \(U=A\), use the preceding plus-first radial policy; for \(U=B\), interchange the two colors and source pairs, complete the radial minus cluster around \(x_3\) first, and then determine \(A\). Previously known allocation bits are cached. This is one randomized legal policy, fixed independently of the radius \(r\).

The source events do not depend on \(U\). Its law remains fair under \(\mathbb P^\cap\), and the predictor's initial law is exactly \(\bar\nu\otimes\mathrm{Bern}(1/2)\). In particular, there is no seed entropy cost. More precisely, condition on each observed seed before applying (9)–(16): the original marks, \(q_{12},q_{34},q_\cap,\delta\), and \(L\) are unchanged, so each conditional query-prediction entropy budget is at most \(L\). One must not infer this conditional bound merely by conditioning the unconditional inequality.

Let \(\operatorname{rad}_A\) use root \(x_1\), let \(\operatorname{rad}_B\) use root \(x_3\), and define, under this one seeded coexistence law,

\[
J_{i,\mathrm{out}}(r)=
\mathbb E^\cap\sum_{t<T}
(\alpha_t^i)^2
\mathbf1_{\{\operatorname{rad}_i(\xi_{t+1})>r\}},
\qquad i\in\{A,B\}.
\]

Apply (16) and (19) conditional on \(U=A\), or their color-reversed versions conditional on \(U=B\), and discard the other nonnegative contribution. Since both seed values have probability one half,

\[
\boxed{
J_{A,\mathrm{out}}(r),\ J_{B,\mathrm{out}}(r)
\ge \frac{\varkappa_c}{2}
\left[\log\frac{R}{Cr^2}-L\right]_+,
\qquad 1\le r\le\rho R/6.
}
\tag{20}
\]

Here \(\varkappa_c\) is the preceding finite-energy constant at \(\beta_c\). The same seeded policy gives (20) for every displayed radius.

Under \(\delta\le\delta_*<1\), the upper bounds in (14) give \(J_A,J_B\le6\log R+C\). Consequently, for each fixed \(0<\lambda<1/2\),

\[
\boxed{
\liminf_{R\to\infty}
\frac{J_{i,\mathrm{out}}(\lfloor R^\lambda\rfloor)}{J_i}
\ge \frac{\varkappa_c(1-2\lambda)}{12}>0,
\qquad i\in\{A,B\}.
}
\tag{21}
\]

These fractions belong to the actual coexistence law and its observed seed. They are not the original single-source query measure \(\Pi_R\), and no change of measure between the two fractions was made.

There is also a weaker, rate-free conclusion at a radius proportional to \(R\). Define the ordinary original-coupling plus-boundary magnetization on a cube by

\[
m_c(d)=
\langle\sigma_0\rangle^+_{[-d,d]^3,\beta_c}.
\]

The accepted [critical uniqueness and boundary comparison](../work/thermodynamic-limit.md#source-and-normalization) give \(m_c(d)\downarrow0\). The [boundary-magnetization audit](../work/critical-modulus.md#boundary-magnetization-audit) records no applicable quantitative upper rate; none is assumed here.

For the maximal plus history on \(K_r^A\), the credited comparison bounds \(a_{\tau_r^A}\) by the ordinary magnetization at \(x_2\) with \(K_r^A\) pinned plus. Put \(d=\operatorname{dist}_\infty(x_2,K_r^A)-1\). A cube of radius \(d\) around \(x_2\) contains no pinned vertex. Conditional on its exterior, the original ferromagnetic DLR kernel is bounded above by its all-plus boundary kernel. Averaging gives

\[
a_{\tau_r^A}\le m_c(d).
\]

This comparison can first be made in any free box containing the cube and its external boundary, and then passed at fixed \(R,r\). It neither doubles the physical coupling nor conditions the original source law by an auxiliary FKG assertion.

Set \(r_R=\lfloor\rho R/6\rfloor\). For all large \(R\),

\[
d\ge \|x_2-x_1\|_\infty-r_R-1
\ge r_R-1,
\qquad
a_{\tau_{r_R}^A}\le m_c(r_R-1),
\]

and the same bound holds for the first minus exploration after interchanging colors. Repeat the conditional-seed argument for (20). It yields

\[
\boxed{
J_{A,\mathrm{out}}(r_R),\ J_{B,\mathrm{out}}(r_R)
\ge \frac{\varkappa_c}{2}
\left[\log\frac1{m_c(r_R-1)}-L\right]_+
\longrightarrow\infty
\quad\text{if }\delta\le\delta_*<1.
}
\tag{22}
\]

This is divergence of both unnormalized coexistence budgets outside macroscopic balls. Without an upper decay rate for \(m_c\), it does not imply a positive limiting fraction after division by \(J_i\asymp\log R\). Neither (21) nor (22) supplies a lower bound on simultaneous opposite-source response at the same query.

## Remaining spatial estimate

Equation (12) is a new lower certificate for the original deficit in terms of the two source responses on a common actual history. Equation (8) is also an actual-law coupling estimate, and (17) proves that the logarithmic source budgets survive simultaneous conditioning. Equations (20)–(22) give spatial exterior budgets under that same law. These conclusions do not give a positive lower bound for their overlap.

In particular, a policy that first certifies \(A\) has \(\alpha_t^A=0\) afterward, even while the second exploration still has information to learn. The result does not claim that two separate logarithmic budgets alone force mutual response. A spatially effective interleaving must produce a lower bound on the shared response before either relevant source is certified. High cluster complexity or collision of independently drawn source clusters is not a substitute.

The initial product prior, all four marks, the two pair normalizers, and the actual opposite-color dependence are retained throughout. No source profile, physical coupling, thermal collar, or cooling staircase is changed. No continuum limit, scaling exponent, positive macroscopic fourth amplitude, or bulk non-Gaussian theorem is proved here.

## Contribution and review

The author derived the two-color history extension, product prediction process, transcript density and total-variation comparison, exact mark/query entropy decomposition, and mutual-response bound. The author first obtained a lower bias budget by a Cauchy–Schwarz argument with the joint query entropy; the research lead proposed the sharper variational proof (15), which the author reconstructed and used here. The author derived the matching upper budgets, stopped-budget transfer, and critical passage. The graphical-estimate lead checked the local product-normalizer algebra during development and identified the need to prove, rather than assume, the two-color history extension.

The pointwise interior-posterior estimate is separately credited to the spatial-query source cited above. Discussion with its coordinating lead prompted the coexistence localization; the author derived the stopped transfer and the fair observed color-order construction, and the research lead requested its inclusion in this full packet. The research lead also proposed the macroscopic continuation using critical plus-boundary magnetization. The author reconstructed its DLR comparison and its application to the same seeded policy; the graphical-estimate lead also checked that continuation. These are development contributions.

The original marked joint-color identity, one-color exploration interface, induced-partition FKG theorem, critical cluster law, and pointwise two-point envelopes are credited inputs. The complete saved proof passed the [fresh nonparticipating review](two-source-exploration-entropy-review.md), covering all 22 tagged equations, the two-color history extension, the marked predictor and entropy identities, the stopped critical passage, and the seeded spatial conclusions without mathematical correction. The research lead and author also read the complete source and written review as development-side checks. The [canonical manuscript](../work/two-source-exploration-entropy.md) retains the full proof with destination-relative links. The complete canonical correspondence and the single predecessor pointer passed the [canonical transfer audit](two-source-exploration-entropy-review.md#canonical-transfer-audit). No shared navigation, source profile, physical coupling, thermal window, staircase, or commit is changed by this transfer.
