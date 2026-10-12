# Native kernels under uniform coloring of double-current components

## An exact failure of monotonicity under support inclusion

**Unit:** Ising 3.3.6. **Development:** `/root/native_covariance_development`, following the primary-source lead supplied by `/root`. **Date:** 2026-10-12 UTC. **Status:** complete author manuscript prepared for a new, separate nonauthor review. This is later-batch development, outside the frozen NQ manuscript and its current review. No independent verdict is claimed.

### Abstract

For two independent finite, free, zero-field ferromagnetic Ising replicas at original strengths $J$, let $\eta$ be their pointwise product and let $K_S(\eta)$ be a conditional native spin moment. The native model has strengths $2J$ on the agreement edges of $\eta$. We give a normalized current-level proof of the sourceless and one-sourced specializations of the Hansen–Jiang–Klausen coupling. The covariance of two native kernels is thereby an exact difference of expectations of one common component-coloring function under ordinary and sourced double-current support laws. That function need not be increasing under support inclusion. On a $K_4$ with finite positive original strengths, the supports $\{12\}\subset\{12,34\}$ both have positive ordinary double-current probability, but the conditional color average of $K_{12}$ decreases from $61/80$ to $58/80$. A closed formula proves the same failure on an open family of parameters. This obstructs a particular monotone-test argument; it does not give a negative native covariance. The general nonseparating disjoint-pair covariance sign and the original conformal target remain **OPEN**.

## 1. The original law and its native conditional moments

Let $G=(V,E)$ be a finite undirected graph without loops, with finite original strengths $J_e\geq0$. All Ising measures in this manuscript have free boundary and zero field. Write $v=|V|$, and use the normalized partition convention

\[
 Z_G(J)=2^{-v}\sum_{\sigma\in\{-1,1\}^{V}}
  \exp\!\left(\sum_{ij\in E}J_{ij}\sigma_i\sigma_j\right),
 \qquad
 \mu_J(\sigma)=\frac{2^{-v}}{Z_G(J)}
  \exp\!\left(\sum_{ij\in E}J_{ij}\sigma_i\sigma_j\right).
 \tag{HC1}
\]

For $S\subset V$, let $\sigma_S=\prod_{i\in S}\sigma_i$, with $\sigma_\varnothing=1$, and let $g_S=\mathbb E_{\mu_J}\sigma_S$. Take two independent replicas $\sigma,\sigma'$ with law $\mu_J$, and set $\eta_i=\sigma_i\sigma_i'$. For an overlap configuration $\eta$, define the agreement edges

\[
 E_\eta=\{ij\in E:\eta_i=\eta_j\}.
 \tag{HC2}
\]

The change of variables $\sigma_i'=\eta_i\sigma_i$ is bijective. Its joint weight in $\sigma,\eta$ has exponent

\[
 \sum_{ij\in E}J_{ij}\sigma_i\sigma_j(1+\eta_i\eta_j)
   =\sum_{ij\in E_\eta}2J_{ij}\sigma_i\sigma_j.
\]

Consequently, writing $Z_{E_\eta}$ for the partition on the spanning graph $(V,E_\eta)$,

\[
 \rho_J(\eta)=\frac{2^{-v}Z_{E_\eta}(2J)}{Z_G(J)^2},
 \qquad
 \nu_\eta:=\mathcal L(\sigma\mid\eta)=\mu_{(V,E_\eta),2J},
 \qquad
 K_S(\eta):=\mathbb E_{\nu_\eta}\sigma_S.
 \tag{HC3}
\]

This keeps every original normalization and the required factor $2$ in the native strengths. In particular,

\[
 \mathbb E_{\rho_J}K_S=g_S,
 \qquad K_S(-\eta)=K_S(\eta).
 \tag{HC4}
\]

The latter identity holds because global overlap reversal leaves $E_\eta$ unchanged. For a pair $S=\{i,j\}$, the kernel is zero when $i,j$ lie in different native components; otherwise it is their free native two-point correlation. The current expansion below shows $0\leq K_S\leq1$ for every even $S$, as well as $g_S\geq0$.

## 2. A fully normalized current coupling

### 2.1 Current notation and the elementary expansion

A current is an element $n\in\mathbb N_0^E$. Its boundary, weight, support, and component count are

\[
 \partial n=\left\{i\in V:\sum_{e\ni i}n_e\text{ is odd}\right\},
 \quad w_J(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
 \quad \omega(n)=\{e:n_e>0\},
 \quad \kappa(n)=\kappa(V,\omega(n)).
 \tag{HC5}
\]

Isolated vertices are counted in $\kappa$. At an edge with $J_e=0$, the factor is $1$ when $n_e=0$ and $0$ otherwise. For $T\subset V$, put

\[
 Z_G^T(J):=2^{-v}\sum_\sigma\sigma_T
   \exp\!\left(\sum_{ij\in E}J_{ij}\sigma_i\sigma_j\right)
   =\sum_{\partial n=T}w_J(n)
   =g_T Z_G(J).
 \tag{HC6}
\]

To prove the middle equality, expand each exponential into its power series and take the uniform spin average. The resulting monomial has nonzero average exactly when its parity at every vertex matches $T$. All original exponential series are absolutely convergent because $G$ is finite and every $J_e$ is finite, so the expansion and averaging are legitimate. The surviving weights are nonnegative. This also proves the asserted nonnegativity of native moments by applying the same formula to $(V,E_\eta)$ at strengths $2J$.

When $Z_G^T(J)>0$, let $\mathsf P_J^T$ denote the probability law $w_J(n)/Z_G^T(J)$ on currents with boundary $T$. Let $\mathbf P_J^{\varnothing,T}$ denote the traced support law of $n_1+n_2$, where $n_1,n_2$ are independent with respective laws $\mathsf P_J^\varnothing,\mathsf P_J^T$. Since current entries are nonnegative, the support of the sum equals the union of the individual supports. The ordinary double current is the case $T=\varnothing$.

### 2.2 The parity count for splitting a current

**Lemma 1.** For any fixed current $n$, let $M=\sum_e n_e$. Regard its $M$ edge copies as individually labeled. The number of subsets of these copies that have even degree at every vertex is

\[
 2^{M-v+\kappa(n)}.
 \tag{HC7}
\]

**Proof.** Choose a spanning forest of the labeled multigraph. There are $v-\kappa(n)$ forest edges. Select an arbitrary subset of the other $M-v+\kappa(n)$ edge copies. This fixes the parity that the forest edges must correct at each vertex. The sum of these prescribed parities in each component is even, since every selected nonforest edge contributes at both endpoints. Remove the leaves of each tree successively: the prescribed parity at a leaf uniquely decides whether its incident forest edge is selected; update the neighbor's parity and continue. At the root the remaining parity is zero by the even total. Thus each choice of nonforest edges has exactly one even completion, and every even subset is obtained exactly once. This proves HC7. The argument includes isolated vertices and parallel copies. $\square$

For a fixed $n$ with $\partial n=T$, every split $n=n_1+n_2$ satisfying $\partial n_1=\varnothing$ automatically has $\partial n_2=T$. The number of labeled choices realizing a particular vector $n_1\leq n$ is $\prod_e\binom{n_e}{(n_1)_e}$. Hence HC7 gives the exact convolution

\[
\begin{aligned}
 &\sum_{\substack{n_1+n_2=n\\\partial n_1=\varnothing,\ \partial n_2=T}}
     w_J(n_1)w_J(n_2)\\
 &\qquad= w_J(n)
    \sum_{\substack{0\leq n_1\leq n\\\partial n_1=\varnothing}}
       \prod_e\binom{n_e}{(n_1)_e}
   =w_J(n)2^{M-v+\kappa(n)}
   =2^{\kappa(n)-v}w_{2J}(n).
\end{aligned}
 \tag{HC8}
\]

A current with $\partial n\ne T$ cannot occur in this sum. No probabilistic comparison is used in the parity count or in HC8.

### 2.3 Joint law and both conditionals

**Theorem 2.** Let $T\subset V$ have $g_T>0$, including $T=\varnothing$, where $g_\varnothing=1$. Define

\[
 Q^T(n,\eta)=\frac{2^{-v}}{Z_G(J)^2g_T}\,
  w_{2J}(n)\,
  \mathbf1_{\{\partial n=T\}}\,
  \mathbf1_{\{\omega(n)\subset E_\eta\}}.
 \tag{HC9}
\]

Then $Q^T$ is a probability law with the following properties:

1. Its current marginal is the law of $n_1+n_2$ for independent original-strength currents with boundaries $\varnothing,T$.
2. Its overlap marginal is $K_T(\eta)\rho_J(\eta)/g_T$.
3. Conditional on either $n$ or its support $\omega$, the overlap is obtained by independently assigning a fair sign to every component of $(V,\omega)$.
4. Conditional on $\eta$ with $K_T(\eta)>0$, the current is a single current with boundary $T$ at native strengths $2J$, restricted to $E_\eta$.

**Proof.** For fixed $n$, the compatibility condition in HC9 says precisely that $\eta$ is constant on each support component. There are $2^{\kappa(n)}$ such colorings. Therefore

\[
 Q^T(n)=\frac{2^{\kappa(n)-v}w_{2J}(n)
                    \mathbf1_{\{\partial n=T\}}}
                  {Z_G(J)^2g_T}.
 \tag{HC10}
\]

By HC6 and HC8, this is exactly the convolution of the normalized current laws $\mathsf P_J^\varnothing$ and $\mathsf P_J^T$; in particular it sums to one. For fixed $n$, all compatible colorings have identical mass in HC9. Their uniform law depends only on $\omega(n)$, so conditioning on the trace instead of the multiplicities preserves the same uniform component-color law.

For fixed $\eta$, summing HC9 over $n$ and using HC6 on the agreement graph yields

\[
 \sum_n Q^T(n,\eta)
  =\frac{2^{-v}Z_{E_\eta}^T(2J)}{Z_G(J)^2g_T}
  =\frac{K_T(\eta)\rho_J(\eta)}{g_T}.
 \tag{HC11}
\]

If this mass is positive, division by it leaves the current law $w_{2J}(n)/Z_{E_\eta}^T(2J)$ on $\partial n=T$, $\omega(n)\subset E_\eta$. This proves all claims. $\square$

In particular, $Q^\varnothing$ uses the actual ordinary overlap law $\rho_J$, not a replacement allocation law. For nonempty $T$, HC11 specifies the precise tilt of that same original overlap law. A positive-source normalization is needed only for the sourced formulation. If $g_T=0$, nonnegativity and HC4 imply $K_T=0$ almost surely under $\rho_J$, so its covariance with any bounded native kernel is zero.

### 2.4 Relation to the primary source

The finite traced coupling in Theorem 2 is the specialization $A=\varnothing,B=T$ of Hansen–Jiang–Klausen, Proposition 3(a,b), [arXiv:2506.10765v2](https://arxiv.org/html/2506.10765v2). Their full relevant proof is in Appendix B.2, using Appendix A.25, A.27 and A.29. The source was read beyond its abstract; exact returned HTML ranges are recorded in `source-ledger.md`. HJK use an unnormalized spin partition and primarily traced currents. HC1–11 derive all constants under this manuscript's normalized convention and give the current-multiplicity form directly. The coupling itself is not claimed as a new result here.

## 3. The common coloring test and the covariance comparison it would need

For any support $\omega\subset E$, let $\mathcal C(\omega)$ be the set of spin colorings constant on every component of $(V,\omega)$. Define the deterministic function

\[
 h_S(\omega)=2^{-\kappa(\omega)}
               \sum_{\eta\in\mathcal C(\omega)}K_S(\eta).
 \tag{HC12}
\]

The native kernel in this definition always uses the full original graph $G$: its agreement edges are $E_\eta$, which can strictly contain $\omega$. It would be incorrect to replace the native graph by the current support. For example, two distinct current components may receive the same color, making additional original edges available to the native Ising model.

By Theorem 2, $h_S$ is the conditional color average of $K_S$ under every $Q^T$ on its positive-probability supports. Thus the same function appears in both expectations in the following identity:

\[
\begin{aligned}
 \mathbb E_{\mathbf P_J^{\varnothing,T}}h_S
    &=\frac{\mathbb E_{\rho_J}(K_SK_T)}{g_T},
 &\qquad
 \mathbb E_{\mathbf P_J^{\varnothing,\varnothing}}h_S&=g_S,\\
 \operatorname{Cov}_{\rho_J}(K_S,K_T)
    &=g_T\left[
       \mathbb E_{\mathbf P_J^{\varnothing,T}}h_S
        -\mathbb E_{\mathbf P_J^{\varnothing,\varnothing}}h_S
      \right].
\end{aligned}
 \tag{HC13}
\]

This is an exact reformulation for $g_T>0$, valid for even $S,T$ without a common root or separator assumption. It gives no sign by itself. A proposed proof using stochastic domination of the sourced support law over the ordinary one would also need $h_S$ to be an increasing support test. The theorem below disproves that latter assertion. No domination assertion about the two current laws is made here.

There is also a direct total-covariance decomposition. With $\omega$ distributed according to the ordinary double-current trace and with uniform component coloring conditionally on $\omega$,

\[
\begin{aligned}
 \operatorname{Cov}_{\rho_J}(K_S,K_T)
   ={}&\mathbb E_{\mathbf P_J^{\varnothing,\varnothing}}
       \!\left[\operatorname{Cov}(K_S,K_T\mid\omega)\right]\\
     &+\operatorname{Cov}_{\mathbf P_J^{\varnothing,\varnothing}}
                       (h_S,h_T).
\end{aligned}
 \tag{HC14}
\]

The counterexample to monotonicity of $h_S$ does not assign a negative sign to either term of HC14 or to their sum.

## 4. Exact failure of support monotonicity on $K_4$

### 4.1 Positive original strengths and positive-probability supports

Let $G=K_4$, with vertices $1,2,3,4$. Specify the strengths through their **native** hyperbolic-tangent parameters:

\[
 \tanh(2J_{12})=a,\qquad \tanh(2J_{34})=b,\qquad
 \tanh(2J_{13})=\tanh(2J_{14})=
 \tanh(2J_{23})=\tanh(2J_{24})=t,
 \quad 0<a,b,t<1.
 \tag{HC15}
\]

Equivalently, each original strength is one half of the inverse hyperbolic tangent of its displayed parameter. In particular, all six original strengths are finite and strictly positive. Fix the supports

\[
 \omega=\{12\},\qquad \widetilde\omega=\{12,34\},
 \qquad \omega\subset\widetilde\omega.
 \tag{HC16}
\]

Both are positive-probability supports of the actual ordinary double current at original strengths $J$. For $\omega$, take $n_1(12)=2$, all other entries of $n_1$ zero, and $n_2=0$. For $\widetilde\omega$, take $n_1(12)=n_1(34)=2$, all other entries zero, and $n_2=0$. Both first currents are sourceless; both zero second currents are allowed. The probabilities of these particular current pairs give the explicit lower bounds

\[
 \mathbf P_J^{\varnothing,\varnothing}(\omega)
       \geq\frac{J_{12}^2}{2Z_G(J)^2}>0,
 \qquad
 \mathbf P_J^{\varnothing,\varnothing}(\widetilde\omega)
       \geq\frac{J_{12}^2J_{34}^2}{4Z_G(J)^2}>0.
 \tag{HC17}
\]

These checks concern the supports of currents with multiplicities; a one-edge traced support need not itself have even graph degree. Its positive current multiplicity can be even, as it is here.

### 4.2 The three native correlations

Conditioning on either support forces $\eta_1=\eta_2$. Since $K_{12}$ is invariant under global overlap reversal, its conditional expectation can be computed with the root component assigned color $+1$. The only remaining distinction is whether zero, one or both of vertices $3,4$ have color $+1$. Put $x=t^2$. Let the corresponding native correlations be $f_0,f_1,f_2$.

When neither intermediate vertex is plus, the root native component consists of the single edge $12$, so $f_0=a$. When precisely one intermediate vertex is plus, the root component is a triangle: the direct edge has parameter $a$, and the two other edges have parameter $t$. Averaging the intermediate native spin $\tau$ in its high-temperature factors gives

\[
 \frac12\sum_{\tau=\pm1}(1+t\sigma_1\tau)(1+t\sigma_2\tau)
     =1+x\sigma_1\sigma_2.
\]

Multiplying by the direct factor $1+a\sigma_1\sigma_2$ therefore yields

\[
 f_0=a,\qquad f_1=\frac{a+x}{1+ax}.
 \tag{HC18}
\]

When both intermediate vertices are plus, all six original edges belong to the native graph. Write $r=\sigma_1\sigma_2$ and $u=\sigma_1+\sigma_2$. Each pair of edges through an intermediate spin $\tau_i$ has factor $1+xr+tu\tau_i$. Taking the independent uniform average over $\tau_3,\tau_4$, including the native edge $34$, gives

\[
\begin{aligned}
 &\mathbb E_{\tau_3,\tau_4}^{\mathrm{unif}}
   [(1+xr+tu\tau_3)(1+xr+tu\tau_4)(1+b\tau_3\tau_4)]\\
 &\qquad=(1+xr)^2+b t^2u^2
   =1+x^2+2bx+2x(1+b)r.
\end{aligned}
 \tag{HC19}
\]

The omitted edge cosh factors are independent of the root spins and cancel in the correlation. Write

\[
 D=1+x^2+2bx,\qquad N=2x(1+b),\qquad q=\frac ND.
\]

Here $D-N=(1-x)^2>0$, so $0<q<1$. Multiplication by the direct factor $1+ar$ shows that

\[
 f_2=\frac{aD+N}{D+aN}
     =\frac{a+q}{1+aq},\qquad
 q=\frac{2x(1+b)}{1+x^2+2bx}.
 \tag{HC20}
\]

Every formula HC18–20 is for the actual native model at strengths $2J$, not for a model whose original strengths have the displayed hyperbolic tangents.

### 4.3 Uniform component coloring and the exact decrement

Under $\omega$, the components are $\{1,2\},\{3\},\{4\}$. After fixing the root color, the two remaining colors are independent fair signs. The probabilities that zero, one or both intermediate vertices join the plus component are $1/4,1/2,1/4$. Under $\widetilde\omega$, the components are $\{1,2\},\{3,4\}$, so zero and two plus intermediates each have probability $1/2$. Therefore

\[
 h_{12}(\omega)=\frac{f_0+2f_1+f_2}{4},\qquad
 h_{12}(\widetilde\omega)=\frac{f_0+f_2}{2},\qquad
 h_{12}(\widetilde\omega)-h_{12}(\omega)
      =\frac{f_0+f_2-2f_1}{4}.
 \tag{HC21}
\]

Now choose

\[
 a=b=\frac12,\qquad t=\frac1{\sqrt2},\qquad x=\frac12.
 \tag{HC22}
\]

Direct substitution in HC18–20 gives

\[
 f_0=\frac12,\qquad f_1=\frac45,\qquad q=\frac67,
 \qquad f_2=\frac{19}{20}.
 \tag{HC23}
\]

**Theorem 3.** With the finite positive original strengths defined by HC15 and HC22, the two positive-probability supports in HC16 satisfy

\[
 h_{12}(\omega)=\frac{61}{80},\qquad
 h_{12}(\widetilde\omega)=\frac{29}{40}=\frac{58}{80},
 \qquad
 \boxed{h_{12}(\widetilde\omega)-h_{12}(\omega)=-\frac3{80}<0.}
 \tag{HC24}
\]

**Proof.** Insert HC23 into HC21. The positive-probability and strength claims were proved in HC15–17. $\square$

The decrease is compatible with ordinary native domain monotonicity. At this point $f_0<f_1<f_2$, but the first gain $f_1-f_0=3/10$ exceeds the second gain $f_2-f_1=3/20$. Joining the current components $\{3\}$ and $\{4\}$ leaves each vertex's color marginal fair while removing the two mixed-color possibilities. The change is governed by the second difference in HC21, not by the sign of the individual domain increments.

### 4.4 A parameter family with the same strict sign

The rational example is part of a finite-parameter family. Write

\[
 F_a(z)=\frac{a+z}{1+az}=a+(1-a^2)\frac{z}{1+az}.
\]

Since $f_0=F_a(0)$, $f_1=F_a(x)$, and $f_2=F_a(q)$, HC21 gives

\[
\begin{aligned}
 \Delta(a,b,x)
  &:=h_{12}(\widetilde\omega)-h_{12}(\omega)\\
  &=\frac{1-a^2}{4}
       \left(\frac{q}{1+aq}-\frac{2x}{1+ax}\right)\\
  &=\frac{(1-a^2)x\,[b(1-2x-ax)-x^2-ax]}
          {2(1+ax)[1+x^2+2bx+2ax(1+b)]}.
\end{aligned}
 \tag{HC25}
\]

For completeness, the numerator in the middle difference, after putting $q=N/D$, is $N(1+ax)-2x(D+aN)$. Substitution of $N=2x(1+b)$ and $D=1+x^2+2bx$ reduces it to $2x[b(1-2x-ax)-x^2-ax]$, which proves the last equality.

All factors in the denominator and the prefactor $(1-a^2)x$ are strictly positive for $0<a,b,x<1$. If $x\geq1/2$, then $1-2x-ax\leq-ax<0$, and the square bracket in HC25 is strictly negative. In particular,

\[
 \Delta(a,b,x)<0
 \quad\text{for every }0<a,b<1,\quad \frac12\leq x<1.
 \tag{HC26}
\]

The region $0<a,b<1$, $1/2<x<1$ is open and nonempty. The explicit point HC22 also has a full neighborhood with negative difference, by continuity and the strict value HC24. This is a parameter stability statement on one finite graph, with no scaling or thermodynamic claim.

## 5. Precise scope and the remaining covariance problem

The obstruction disproves the universal assertion

\[
 \omega\subset\widetilde\omega
 \quad\Longrightarrow\quad
 \mathbb E[K_S(\eta)\mid\omega]
       \leq\mathbb E[K_S(\eta)\mid\widetilde\omega]
 \tag{HC27}
\]

when the conditional expectations use the exact uniform component coloring supplied by the current coupling. It fails even for a native pair kernel, a finite $K_4$, finite positive strengths, and two conditioning supports of positive probability. Thus the support-order comparison suggested after HC13 lacks an increasing test. The theorem does not assume, prove, or disprove stochastic domination between sourced and ordinary current laws.

The two comparisons must remain distinct. HC24 concerns values of a conditional mean at two support configurations. The native covariance in HC13 concerns two complete probability laws integrated against that mean. A negative difference at two configurations does not determine the integrated difference. Likewise, HC14 includes conditional-coloring covariances as well as a covariance of the means. No negative value of $\operatorname{Cov}_{\rho_J}(K_{12},K_{34})$ is claimed or established here.

The finite shared-root, separator, covariance-ceiling and star-response results in the previously frozen NQ manuscript remain separate. None is needed to prove HC1–27, and this manuscript changes none of their frozen bytes or review claims. No upper covariance estimate is used as a lower estimate. The present result also does not depend on a finite-cactus mass ceiling and does not imply a statement about critical macroscopic variance.

The unpaid finite question remains whether $\operatorname{Cov}_{\rho_J}(K_{ij},K_{kl})\geq0$ for arbitrary disjoint pairs without a separator hypothesis. HC13 is an exact current representation of that question. HC24–27 eliminate one universal monotonicity premise that could otherwise appear to answer it. The original non-Gaussian conformal target remains **OPEN**.

## 6. Provenance, execution and review status

The root supplied the HJK primary-source lead after reading its abstract, and directed research toward the unpaid general covariance sign. This agent then read the full relevant finite coupling statements and proofs, recalculated the normalized current coupling, developed the sourced expectation identity, and obtained the $K_4$ support obstruction and parameter formula by hand. These are developer activities. The source coupling is credited to HJK; neither its discovery nor its published proof is attributed to this continuation.

The first substantive development checkpoint is `checkpoint-01.md`, with its exact metadata recorded in `checkpoint-01-receipt.json`. The complete source-reading record is `source-ledger.md`; `source-manifest.json` records file identities and the source locator. A new nonauthor must assess the complete frozen manuscript and its source scope before any independent review status can be recorded.

Only `native-covariance-general-followup/` was written in this task. The earlier NQ freeze, other agents' directories, other units, repository objects and Forum objects were read-only. No mathematical, numerical, symbolic, enumeration, parameter-scan, simulation or Actions program was run. All displayed algebra, parity counts and rational evaluations are hand analytic. Python, where used, was invoked only with `uv run --no-project` for text, file, JSON, byte, hash and LF metadata. `AGENTS2.md` was not read and no received helper script was run.
