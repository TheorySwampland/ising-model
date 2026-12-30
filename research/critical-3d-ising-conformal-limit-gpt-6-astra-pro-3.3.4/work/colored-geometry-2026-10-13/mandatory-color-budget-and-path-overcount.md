# Mandatory color budget and path overcount

Unit: Ising 3.3.4. Author: `/root/audit_root_star`. Date: 2026-10-13, Asia/Shanghai. Status: analytic continuation, awaiting an independent review. Original non-Gaussian conformal-limit problem **OPEN**.

Root requested a read-only audit of RS and DE at main `248d8ff0f6960e05850fb4d1ad5e43ac1554837c`, then authorized this continuation. The author and root independently noticed the conditional site-bond representation before exchanging that observation. Root discussed the route and suggested disjoint finite separators and true-cost extensions; the author supplied the complete statements and proofs below. The conservative contribution scope is recorded in formation-source-and-failure.md. Standard product probability, separator and series-parallel arguments are not claimed as new methods. No mathematical program, enumeration or simulation was used.

## 1. The unchanged conditional physical kernel

Keep RS/DE's original full pre-color field \(\mathscr D\), original ordered generating and target priors, complete integer currents, and complete raw components \(K_0,K_1,\ldots\). The generating physical mark lies in \(K_0\). Put \(x_i=W_{K_i}\), \(0<W=\sum_i x_i<\infty\); the critical application retains the full original Gaussian \(w_R\), its original \(V_R\), and every real \(R\ge1\). No observer, selector, ordinary completion, source or normalization is changed.

Let \(\mathcal Q\) be the quotient graph, with an edge \(ij\) precisely when the raw components share original edges, and let \(m_{ij}\) be their number. For the fixed original coupling \(J>0\), write
\[
 p=1-e^{-2J},\qquad s_{ij}=1-(1-p)^{m_{ij}},\qquad r_{ij}=s_{ij}/2.
 \tag{MC1}
\]
Condition additionally on the original root color \(q_0\). The variables
\(\xi_i=1_{\{q_i=q_0\}}\), \(i\ne0\), are independent Bernoulli \(1/2\); put \(\xi_0=1\). The indicators \(\zeta_{ij}\) that at least one original coin opens on interface \(ij\) are independent Bernoulli \(s_{ij}\), independent of all \(\xi\). Distinct interfaces use disjoint original edge sets. An infinite interface gives \(s_{ij}=1\).

The augmented root component is exactly the root component of the graph retaining vertex \(i\) when \(\xi_i=1\), and retaining interface \(ij\) when \(\zeta_{ij}=1\). Indeed every augmented path from the root stays in its root-color class, and within that class eligibility requires precisely the original interface coin event. The law does not depend on the value of \(q_0\), so integration over \(q_0\) changes nothing. This describes the **root component** by independent site and bond variables; it does not assert independence of all augmented quotient-edge indicators.

Write \(I_i=1_{\{i\leftrightarrow0\}}\) in this exact conditional experiment, so \(A_\Omega=x_0+\sum_{i\ne0}x_iI_i\). The representation is a direct reformulation of the inherited kernel, not an additional Ising theorem.

## 2. A deterministic mandatory-vertex improvement of DE

For a quotient vertex \(i\ne0\) connected to \(0\) in \(\mathcal Q\), define
\[
 M_i=\{v\ne0:\ v\text{ lies on every finite simple path from }0\text{ to }i\}.
 \tag{MC2}
\]
It includes \(i\) and is finite: it is a subset of any one witnessing finite simple path. It can be read from the raw quotient before colors or coins are sampled. The assertion that a specified vertex lies on every such path is a countable path predicate, so the construction is measurable. For vertices not connected to the root in the underlying quotient all connection bounds below are defined to be zero.

An augmented root connection to \(i\) forces \(\xi_v=1\) for every \(v\in M_i\). A joint connection to \(i,j\) forces this on \(M_i\cup M_j\). Thus the independent root-color variables give
\[
 E[I_i\mid\mathscr D]\le2^{-|M_i|},\qquad
 E[I_iI_j\mid\mathscr D]\le2^{-|M_i\cup M_j|}\quad(i\ne j).
 \tag{MC3}
\]
No independence of the two connection events is used. In particular the universal bounds are \(1/2\) and \(1/4\), since the union contains both distinct endpoints.

Keep DE's actual simple-path sum \(S_{0i}\) and minimal three-terminal tree sum \(L_{0ij}\), allowing either to be infinite. Define
\[
 \widehat u_i=\min\{S_{0i},2^{-|M_i|}\},\qquad
 \widehat v_{ij}=\min\{\widehat u_i,\widehat u_j,L_{0ij},2^{-|M_i\cup M_j|}\},
 \tag{MC4}
\]
and
\[
 \widehat B=
 \sum_{i\ne0}(2x_0x_i+x_i^2)\widehat u_i
 +2\sum_{0<i<j}x_ix_j\widehat v_{ij}.
 \tag{MC5}
\]
The inherited path/tree upper bounds and MC3 each bound the same conditional probabilities. Square expansion, \(I_i^2=I_i\), and nonnegative passage through finite mass sums therefore prove
\[
 \boxed{\quad
 B_-\le E_{\overline P}[A_\Omega^2-x_0^2\mid\mathscr D]
 \le\widehat B\le B_0\le W^2-x_0^2.
 \quad}
 \tag{MC6}
\]
The left inequality is the inherited RS lower budget. The new upper inequality is valid on the same countable law without any new component-size, path-series or integrability assumption. Define \(B_{\rm mand}\) by replacing the coefficients in MC5 by \(2^{-|M_i|}\) and \(2^{-|M_i\cup M_j|}\); the same argument also gives \(\widehat B\le B_{\rm mand}<\infty\).

For the same nonnegative pre-color density \(j\), multiplication and conditioning give
\[
 E_{\overline P}[j(A_\Omega^2-x_0^2)]\le E_P[j\widehat B].
 \tag{MC7}
\]
Both sides may be extended expectations; truncate \(j\) and use monotone convergence. The measure distinction follows DE's author clarification. This does not extend RS's unselected local-resampling lower comparison to \(j\).

## 3. Disjoint finite color separators

More generally, let \(C_1,\ldots,C_m\) be pairwise disjoint finite raw-vertex sets, disjoint from \(\{0,i\}\), each separating \(0\) from \(i\) in \(\mathcal Q\). Every augmented connection must meet a root-colored vertex of each \(C_k\). These necessary color events, and the endpoint color, involve disjoint independent coordinates. Consequently
\[
 E[I_i\mid\mathscr D]
 \le\frac12\prod_{k=1}^m(1-2^{-|C_k|}).
 \tag{MC8}
\]
For distinct \(i,j\), choose pairwise disjoint sets disjoint from \(\{0,i,j\}\), each separating the root from at least one of these endpoints. The same argument gives
\[
 E[I_iI_j\mid\mathscr D]
 \le\frac14\prod_{k=1}^m(1-2^{-|C_k|}).
 \tag{MC9}
\]
One may take minima with MC4 or over any countable specified collection of finite separator families. Every family must be determined from \(\mathscr D\), before the colors and coins; selecting it from the realized augmentation would invalidate the stated product calculation. Singleton separators recover the mandatory-color bounds, with endpoint vertices counted only once in the union. These bounds ignore coin failures, so no separate probabilistic assumption on the interface multiplicities is hidden in them.

## 4. Exact finite calibration: diamond overcount

This section is an original **finite-graph conditional-kernel** example. It is neither a critical cubic-lattice law nor a claim that the displayed raw atom has a uniformly positive probability as the graph grows.

For fixed \(J>0\), let \(D_{n,b}\) have articulation vertices \(v_0,\ldots,v_n\). Between \(v_{k-1}\) and \(v_k\) place \(b\) internally disjoint paths of length two, with internal vertices \(z_{k,\ell}\), \(1\le\ell\le b\). All original edges have coupling \(J\). Choose a fixed integer \(b>4/p^2\). The supported physical mark \(a=b_{\rm mark}=v_0\) and the two zero integer currents have positive probability on each finite graph. All raw components on this atom are singletons, and each interface has \(s=p\), \(r=p/2\). Keep the independent original target prior; it has no effect on this unselected conditional observable.

Each simple \(v_0\)-to-\(v_k\) path chooses exactly one of the \(b\) branches in each preceding block. Therefore
\[
 S_{0,v_k}=(bp^2/4)^k>1\quad(k\ge1).
 \tag{MC10}
\]
If \(0<i<j\), every root-to-\(v_j\) path contains \(v_i\). A minimal tree joining these three articulation vertices is exactly such a simple path: an additional branch would have a nonterminal leaf. Hence \(L_{0,v_i,v_j}=S_{0,v_j}>1\). DE thus assigns \(u_{v_k}=1\) and \(v_{v_i,v_j}=1\). For source weights satisfying \(c_0\le w_z\le1\), where \(c_0>0\) is fixed, its articulation terms alone give
\[
 B_0\ge c_0^2(n^2+2n).
 \tag{MC11}
\]
Uniform weights are one example; bounded positive restrictions of Gaussian weights are another. This finite illustration does not truncate the full Gaussian in MC1--9's actual critical application.

The true site-bond crossing is entirely different. Conditional on reaching \(v_{k-1}\), the next articulation is root-colored with probability \(1/2\); conditional on that, each branch succeeds with probability \(p^2/2\), independently over its internal vertex and its two coins. The new variables of each succeeding block are disjoint from the past. Thus
\[
 \Pr(v_k\leftrightarrow v_0\mid\mathscr D)=c^k,
 \qquad c=\tfrac12[1-(1-p^2/2)^b]<\tfrac12.
 \tag{MC12}
\]
If \(L\) is the last reached articulation index, the augmented cluster is confined to blocks through \(L\) and at most the internal vertices of the next block. Since \(w\le1\),
\[
 A_\Omega\le(b+1)(L+1),\qquad
 E A_\Omega^2\le(b+1)^2\sum_{k\ge0}(2k+1)2^{-k}
 =6(b+1)^2.
 \tag{MC13}
\]
This uniform bound includes all intermediary masses; it does not estimate only the articulation spine.

The new budget detects the same localization. Here
\[
 M_{v_k}=\{v_1,\ldots,v_k\},\qquad
 M_{z_{k,\ell}}=\{v_1,\ldots,v_{k-1},z_{k,\ell}\}.
\]
There are \(b+1\) nonroot vertices assigned to each block \(k\), each with mandatory set size \(k\); the union for vertices in blocks \(k,\ell\) has size at least \(\max(k,\ell)\). It follows that
\[
 \widehat B\le B_{\rm mand}
 \le2(b+1)\sum_{k\ge1}2^{-k}
 +(b+1)^2\sum_{k,\ell\ge1}2^{-\max(k,\ell)}
 =2(b+1)+3(b+1)^2.
 \tag{MC14}
\]
The double sum is \(\sum_{m\ge1}(2m-1)2^{-m}=3\). Thus the improvement controls an actual unbounded path-overcount error, not merely a fixed constant.

### The original finite normalization

For completeness the same example can retain its true Ising \(V_n=\langle(\sum_z w_z\sigma_z)^2\rangle\). Sum each degree-two internal spin:
\(\sum_{\sigma_z}\exp[J\sigma_z(\sigma_u+\sigma_v)]=2\cosh[J(\sigma_u+\sigma_v)]\).
The articulation marginal is the free one-dimensional Ising chain of coupling
\[
 K_b=\frac b2\log\cosh(2J),\qquad \tau=\tanh K_b\in(0,1),
 \qquad G(v_k,v_\ell)=\tau^{|k-\ell|}.
 \tag{MC15}
\]
Moreover \(E[\sigma_{z_{k,\ell}}\mid(\sigma_{v_r})_r]=\tfrac12\tanh(2J)(\sigma_{v_{k-1}}+\sigma_{v_k})\), and different internal vertices are conditionally independent given the articulations. Expanding these expressions shows that two vertices assigned to blocks at distance \(d\ge2\) have covariance at most \(\tau^{d-1}\); at distance zero or one, covariance is at most one. There are at most \(b+1\) vertices per nonroot block. Each covariance row is therefore bounded by a constant depending only on \(J,b\). With \(N_n=1+n(b+1)\), positivity and the diagonal terms give
\[
 c_0^2N_n\le V_n\le C_{J,b}N_n.
 \tag{MC16}
\]
Combining MC11, MC13--14 and MC16 yields, on this conditional raw atom,
\[
 \frac{E[A_\Omega^2-x_0^2\mid\mathscr D]}{V_n}=O(n^{-1}),\qquad
 \frac{\widehat B}{V_n}=O(n^{-1}),\qquad
 \frac{B_0}{V_n}\ge c_{J,b,c_0}n.
 \tag{MC17}
\]
The constants are fixed as \(n\) grows. The underlying finite graph is not asserted to be a nearest-neighbor cubic graph. Its growing-family raw-atom probability is unpaid. Accordingly MC17 disproves only a **universal conditional converse** from small actual excess to small DE budget; it does not disprove or prove an annealed critical-Ising estimate.

## 5. Audit consequence and remaining actual geometry

The full hand audit of RS1--19 found no blocking mathematical defect within its stated fixed-source and complete-kernel contracts. The important restrictions survive: finite-window connection events must be passed before their window increases; a physical diagonal source remains marked; both true residual sources must be respected; and the unselected local surgery cannot acquire an arbitrary completed density \(j\).

RS proves \(\eta_R\ge c_Jg_R\), with \(g_R=E_Px_0^2/V_R\), and hence comparison of \(\eta_R\) with \(t_R=\delta_R+3\upsilon_R/2\). It does not itself prohibit \(\eta_R\to0\). For example, **if** one also uses the original three-dimensional infrared row estimate \(\lambda_R\le CR^2\), then the already read WPV25 bound \(E_Px_0^2\le2\lambda_R^2\) and RS15 comparison \(V_R\ge cR^3\lambda_R\) give \(g_R\le C'/R\). The infrared input is not newly sourced or reproved in this note; this conditional calculation explains why a microscopic lower comparison alone cannot supply the desired macroscopic obstruction.

MC6 is an actual sharper upper bound on the original law. MC17 shows why a gate formulated only through the older path sum can be substantially stronger than actual gap collapse. For the prescribed full-Gaussian critical model, however, the missing estimate is still \(E_P\widehat B/V_R\), or a sufficiently strong original-probability geometric gate. Complete raw-component finiteness does not ensure many mandatory articulation components or small disjoint color separators. A quotient with a large biconnected region can have \(M_i=\{i\}\), leaving only the universal \(1/2,1/4\) caps. No distributional estimate of these separator profiles, no favorable critical gate, no selected positive response and no original non-Gaussian conformal limit is obtained here.

## 6. Source and reading scope

The author read root `AGENTS.md`, own `input/problem.md` and `input/README.md`; `AGENTS2.md` was not read. Own `ENTRY.md` was read for current navigation and task/tool rules, not treated as a proof. The following mathematical bodies were personally read in full. Their earlier independent review chains and deeper ancestors are not newly recertified.

- [RS main at fixed intake](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/original-root-star-and-field-tails/root-star/root-star-lower-budget-and-original-gaussian-comparison.md), blob `a9c1a58b6bd5d275a7409ec9989e125125e26bd0`; RS1--19 and all intervening calculations were hand checked.
- [RS complete scoped check](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/original-root-star-and-field-tails/root-star-check/complete-postfreeze-check.md), blob `ba0e27ec4e3ff2b2406a36e01209686e44266264`; its historical role and source-count correction remain its own.
- [DE main](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess/direct-excess-mass-budget.md), blob `2028585e8579025be6d97734fd7cdb562338a1bc`, together with [author measure clarification](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess-author-reception/author-acceptance-and-measure-clarification.md), blob `746a91559fc377554be32fc40f17006181107a55`.
- [WPV main at its cited fixed version](https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/whole-pool-response-and-colored-fk-variance.md), blob `70955b7d265d7c08499f22e7b78818a1eb3715eb`; adopted kernel, full priors, source-bias/moment identities and WPV25, not a new complete audit of CFK/SP or other ancestors.
- [GM main at its cited fixed version](https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-root-mass-in-the-original-current-iic.md), blob `6f15078051f2ec33aea6da8f1c5ada7d7790233f`; the RS audit uses GM5--6, not an IIC substitution for the original root law.

Three GitHub text searches for `site-bond`, `root-color`, and `site percolation` returned no hits. This is a bounded search observation, not proof of repository-wide novelty. No external literature theorem is newly adopted. The author's abstract two-Gaussian sign-mixture calibration, sent separately to root as a warning about Binder-only reasoning, is not used as an Ising input here.

Only this assigned unit subdirectory is written. Other units and frozen prior material remain unchanged. Independent review, integration and publication are future actions at this draft's creation and are not pre-recorded as complete.
