# Physical spin transport under a homogeneous line shift

Research date: 2026-10-08. This note lifts ordered allocations to the complete physical spins on a finite observed set. A majority choice of the root sign of each enlarged color cluster makes the extra orientation cost vanish unless at least two old observed components merge. Averaging that cost gives an endpoint bound in terms of the actual cross-layer spin correlations. For the prescribed homogeneous unit shift, a new two-point transverse telescope then proves a physical-strip entropy bound logarithmic in the transverse window at fixed depth. The same bound holds uniformly for every finite segment source, including unit strength.

The single-allocation profile telescope and its ordered infinite coupling are already established in [boundary-step-response.md](boundary-step-response.md). They are not new results here. The existing [physical-slice calculation](physical-slice-response.md), equations (10)–(21) and its trace-partition discussion, identifies the missing color information. The new ingredient below is a law-correct coupling of that information and its annealed endpoint estimate. No full-plane entropy bound uniform through all transverse depths is asserted.

## Finite physical coupling

Let \(H=(W,E)\) be finite, with two spins \(\sigma_a,\tau_a\) at each vertex and law

\[
P_h(\sigma,\tau)\propto
\exp\left\{\sum_{ab\in E}J_{ab}(\sigma_a\sigma_b+\tau_a\tau_b)
+\sum_{a\in W}h_a\sigma_a\tau_a\right\},
\qquad J_{ab}\ge0.
\tag{1}
\]

Take two rung fields \(h^0\le h^1\), with either sign allowed. Write \(P_i=P_{h^i}\), \(\alpha_a=\sigma_a\tau_a\), and

\[
M_i(a,b)=P_i(\sigma_a\tau_b).
\tag{2}
\]

For an observed folded set \(D\subset W\), \(P_i^D\) observes both physical spins at every \(a\in D\). Its Hamming distance counts the two spins separately. There is a coupling of the two full finite spin laws for which

\[
\boxed{
\mathbb E\,d_{\rm H}\big((\sigma^0,\tau^0)_D,(\sigma^1,\tau^1)_D\big)
\le\frac12\sum_{a,b\in D}[M_1(a,b)-M_0(a,b)].
}
\tag{3}
\]

Every entry in the sum is nonnegative. The coupling may depend on \(D\); a common optimal coupling for all observed sets is not claimed.

### Allocation and color domain

Set

\[
s=(\sigma+\tau)/2,\qquad d=(\sigma-\tau)/2,\qquad
A=\{a:\alpha_a=+1\}.
\]

Given \(A\), the nonzero \(s\) spins form a free Ising model with couplings \(2J\) on \(H[A]\), and the nonzero \(d\) spins form an independent such model on \(H[A^c]\). The color kernel depends on \(A\), not on \(h\). The accepted allocation FKG theorem gives stochastic order of the allocation laws. Choose an ordered coupling \(\Gamma(A,B)\) with \(A\subset B\), and put \(S=B\setminus A\).

For fixed \(A,B\), couple the plus color on \(A\) to that on \(B\), and independently couple the minus color on \(B^c\) to that on \(A^c\). The following construction handles either ordered pair \(U\subset V\).

### Majority root construction

Take free \(q=2\) FK configurations on \(H[U]\) and \(H[V]\), with edge parameter \(1-e^{-4J_{ab}}\). Extend the smaller graph by isolated vertices and zero omitted-edge parameters. Finite FK domain monotonicity and a monotone coupling give

\[
\omega_U\subset\omega_V.
\]

Thus each lower cluster in \(U\) lies in one upper cluster of \(V\). No localized exploration or conditional infinite-volume color law is needed.

In an upper cluster \(K\), let the lower clusters be \(C_i\), and put

\[
w_i=|C_i\cap D\cap U|,\qquad W_K=\sum_iw_i.
\]

Sample independent fair lower root signs \(\varepsilon_i\). Choose the upper root sign as the sign of \(\sum_iw_i\varepsilon_i\), using a new independent fair sign for a tie or when \(W_K=0\). This is a fair upper root by simultaneous sign reversal. Distinct upper clusters use disjoint sets of lower roots and independent tie coins, so the upper roots are independent. These assertions hold conditional on both bond configurations. Consequently both color-spin marginals are exactly their required free Ising laws.

At a common-allocation site, a color-spin mismatch changes both physical spins. The expected physical Hamming cost in \(K\) is therefore

\[
c_K=W_K-\mathbb E_\varepsilon\left|\sum_iw_i\varepsilon_i\right|
\le W_K-\max_iw_i
\le\sum_{i<j}w_iw_j.
\tag{4}
\]

The first inequality follows by averaging first over a root with largest weight:
\(\mathbb E_{\varepsilon_i}|w_i\varepsilon_i+x|=\max\{w_i,|x|\}\).
For the second, if the maximum weight is positive, its products with all remaining integer weights already sum to at least their total. All quantities vanish when no observed old vertex is present.

The last term in (4) counts unordered observed pairs connected in the upper configuration but not in the lower one. Since connectivity is monotone, averaging over the bond coupling gives

\[
\mathbb E\sum_Kc_K
\le\sum_{\{a,b\}\subset D\cap U}
\big[G_{V,2J}(a,b)-G_{U,2J}(a,b)\big].
\tag{5}
\]

Here the sum is over distinct unordered pairs, and \(G_{V,2J}\) is the free Ising propagator on the indicated induced graph. This step retains the exact normalized color laws.

At every site in \(S\), the allocation changes sign. Regardless of how the two orientation signs are coupled,

\[
\mathbf1_{\{\sigma_a^0\ne\sigma_a^1\}}
+\mathbf1_{\{\tau_a^0\ne\tau_a^1\}}=1.
\tag{6}
\]

Indeed the two physical products \(\sigma_a^i\tau_a^i\) are opposite. There is no additional root-alignment requirement behind this coefficient.

### Annealed endpoint reduction

Apply (5) in the two color channels and (6) on \(S\). Conditional on \(A,B\), the physical cost is at most

\[
\begin{aligned}
|D\cap S|
&+\sum_{\{a,b\}\subset D\cap A}
\big[G_{B,2J}(a,b)-G_{A,2J}(a,b)\big]\\
&+\sum_{\{a,b\}\subset D\cap B^c}
\big[G_{A^c,2J}(a,b)-G_{B^c,2J}(a,b)\big].
\end{aligned}
\tag{7}
\]

The two color couplings are independent conditional on \(A,B\). In each endpoint, their marginal color laws depend only on that endpoint's allocation. Thus integrating \(\Gamma\) preserves the independent conditional colors and produces the actual laws in (1).

Define

\[
S_i(a,b)=P_i(s_as_b),\qquad T_i(a,b)=P_i(d_ad_b).
\]

Their allocation integrands are respectively increasing and decreasing. Conditional color spin-flip symmetry gives

\[
M_i(a,b)=S_i(a,b)-T_i(a,b),\qquad M_i(a,b)=M_i(b,a).
\tag{8}
\]

The plus-color summand in (7), including its common-domain indicator, is bounded pointwise by the increment of
\(\mathbf1_{\{a,b\in A\}}G_{A,2J}(a,b)\).
If both vertices are in the smaller domain it equals that increment; if a vertex is newly added, the omitted increment is nonnegative. The same argument for complements bounds the minus-color term. Consequently their annealed sum is at most

\[
\sum_{\{a,b\}\subset D}
\big[(S_1-S_0)(a,b)+(T_0-T_1)(a,b)\big]
=\sum_{\{a,b\}\subset D}(M_1-M_0)(a,b).
\]

Also

\[
\mathbb E_\Gamma|D\cap S|
=\frac12\sum_{a\in D}[P_1\alpha_a-P_0\alpha_a]
=\frac12\sum_{a\in D}(M_1-M_0)(a,a).
\]

Adding the diagonal and unordered off-diagonal terms proves (3), together with entrywise nonnegativity.

## Physical entropy and canonical passage

Now use a finite folded cubic graph with physical degree at most six and every physical coupling of magnitude at most \(\beta=\beta_c\). Flipping one physical spin changes its Gibbs exponent by at most \(12\beta\). Summing paired weights shows that the same odds bound holds after any marginalization. Thus each log probability of the observed physical spin law is \(12\beta\)-Lipschitz in physical Hamming distance.

Writing \(J(P,Q)=D(P\Vert Q)+D(Q\Vert P)\), any coupling therefore gives

\[
J(P_0^D,P_1^D)\le24\beta\,\mathbb E d_{\rm H}.
\]

Together with (3),

\[
\boxed{
J(P_0^D,P_1^D)
\le12\beta\sum_{a,b\in D}[M_1(a,b)-M_0(a,b)].
}
\tag{9}
\]

This is a full physical-spin bound, not the entropy of the allocation projection. In particular,

\[
\operatorname{Aff}(P_0^D,P_1^D)
\ge\exp\left\{-3\beta\sum_{a,b\in D}(M_1-M_0)(a,b)\right\}.
\tag{10}
\]

The two Jensen entropy-affinity inequalities give
\(\operatorname{Aff}\ge e^{-J/4}\), which explains the constant.

For the canonical critical model, first fix \(D\) and exhaust symmetric free folded boxes. Both signed endpoint fields are critically dominated, so their actual local Gibbs laws converge. The finite set of two-point functions on the right of (9) converges. Every finite observed spin assignment has positive limiting probability by physical finite energy, so both entropies converge as finite sums. Equivalently, a subsequence of the finite observed couplings gives the canonical coupling in (3). This passage does not condition an infinite Gibbs law on its complete allocation, and does not posit an infinite free-color specification.

## Prescribed homogeneous geometry

Use the original twist sheet consisting of the negative physical bonds

\[
\{(x,0,z),(x,1,z)\},\qquad x\ge1.
\]

Fold through \(y=1/2\), with no gauge transformation:

\[
\sigma_{r,x,z}=\omega_{x,-r,z},\qquad
\tau_{r,x,z}=\omega_{x,1+r,z},\qquad r\ge0.
\tag{11}
\]

Both open layers are ferromagnetic. Their boundary rung field is

\[
h^0_{r,x,z}=\beta\mathbf1_{\{r=0\}}
\begin{cases}
+1,&x\le0,\\
-1,&x\ge1.
\end{cases}
\]

The homogeneous unit shift changes precisely the row \(r=0,x=1\) from \(-\beta\) to \(+\beta\), at every \(z\). Hence

\[
h^1_{r,x,z}=h^0_{r,x-1,z}\ge h^0_{r,x,z}.
\tag{12}
\]

Let \(\mu_0,\mu_1\) be these actual canonical physical Gibbs states. No infinite exponential insertion is used to define either state. Their cross-layer correlations \(M_i\) are as in (2).

For fixed \(r,r'\ge0\) and \(d\in\mathbb Z\), set

\[
F_{r,r',d}(x)
=M_0\big((r,x,0),(r',x+d,0)\big).
\]

Translation covariance of the canonical states gives

\[
(M_1-M_0)\big((r,x,0),(r',x+d,0)\big)
=F_{r,r',d}(x-1)-F_{r,r',d}(x)\ge0.
\tag{13}
\]

The same canonical local-stability mechanism used in the earlier one-point profile theorem now applies to this fixed two-point observable. Moving \(x\) to \(-\infty\) makes the locally observed rung field uniformly positive; the folded halves glue into the homogeneous critical ferromagnet. Moving \(x\) to \(+\infty\) makes the rung field uniformly negative; reversing the entire \(\tau\) layer gauges that model to the positive one. The cross-layer observable changes sign under this last gauge map. Therefore

\[
F_{r,r',d}(-\infty)=G_c(d,r+r'+1,0),\qquad
F_{r,r',d}(+\infty)=-G_c(d,r+r'+1,0).
\]

Nonnegative telescoping proves the new cross-pair identity

\[
\boxed{
\sum_{x\in\mathbb Z}
(M_1-M_0)\big((r,x,0),(r',x+d,0)\big)
=2G_c(d,r+r'+1,0).
}
\tag{14}
\]

Translation is used only after canonical exhaustion. No translation symmetry of a fixed transverse box is assumed.

## Full physical strip estimate

Let

\[
D_{R,L}=\{(r,x,0):0\le r\le R,\ |x|\le L\},
\qquad R,L\in\mathbb Z_{\ge0},
\]

and observe both physical spins at every folded site in this set. For each \(d=x'-x\), the finite \(x\)-sum in \(D_{R,L}^2\) is a sub-sum of the nonnegative series (14). Applying (9) gives

\[
\boxed{
J(P_0^{D_{R,L}},P_1^{D_{R,L}})
\le24\beta\sum_{r,r'=0}^{R}
\sum_{|d|\le2L}G_c(d,r+r'+1,0).
}
\tag{15}
\]

The complete orientation of every observed physical spin is retained. With \(H_n=\sum_{j=1}^nj^{-1}\) and \(H_0=0\), the accepted bulk infrared bound implies

\[
\boxed{
J(P_0^{D_{R,L}},P_1^{D_{R,L}})
\le24\beta K_{\rm IR}(R+1)^2[1+2H_{2L}].
}
\tag{16}
\]

For \(L\ge1\), the bracket is at most \(3+2\log(2L)\). Thus the physical entropy cost is \(O_{\beta,K,R}(\log(L+1))\) at each fixed depth range. The previous cut-boundary estimate grew linearly in \(L\) there. Equations (15)–(16) concern the fixed-strength homogeneous endpoints themselves.

## Uniform finite-source consequence

Let \(0\le t_z\le1\) be any deterministic profile, and change the selected physical row to

\[
h^{\mathbf t}_{0,1,z}=-\beta+2\beta t_z,
\]

leaving every other coupling unchanged. Its actual canonical field satisfies
\(h^0\le h^{\mathbf t}\le h^1\).
The same allocation-color monotonicity gives entrywise

\[
M_0(a,b)\le M_{\mathbf t}(a,b)\le M_1(a,b).
\]

Consequently

\[
\boxed{
J(P_0^{D_{R,L}},P_{\mathbf t}^{D_{R,L}})
\le12\beta\sum_{a,b\in D_{R,L}}(M_{\mathbf t}-M_0)(a,b)
\le24\beta\sum_{r,r'=0}^{R}\sum_{|d|\le2L}G_c(d,r+r'+1,0).
}
\tag{17}
\]

In particular \(t_z=\theta\mathbf1_{\{|z|\le N\}}\), \(0\le\theta\le1\), is the literal bounded finite Gibbs source
\(2\beta\theta\sum_{|z|\le N}\sigma_{0,1,z}\tau_{0,1,z}\).
Its full physical observation satisfies (15)–(16) uniformly in \(N\) and \(\theta\), including unit strength. Sending \(N\to\infty\) at \(\theta=1\) identifies the homogeneous endpoint locally by canonical stability, without defining an infinite likelihood on the full Gibbs configuration.

## Remaining limit and attribution

The new bound controls all observed physical spins simultaneously. It cannot be summed over depth columns by a conditional entropy chain rule: pinning previously observed physical spins would destroy the independent fair-root construction used here. At growing \(R\), the proved bound retains its displayed double depth sum. Its infrared envelope also remains logarithmic in \(L\) for fixed \(R\), so no uniform entropy bound for the entire infinite strip, or for the entire physical plane, follows.

The majority-root cost itself in (4) can be smaller than the pair-count bound. Estimating that retained cluster cost in the prescribed homogeneous geometry is one possible next route; no such asymptotic improvement is asserted here.

The subsequent [weighted whole-plane theorem](weighted-whole-plane-transport.md) gives one coupling of the complete physical plane with finite cost for weights of infinite total mass, and a uniform logarithmic transport rate from finite unit-strength sources to the homogeneous endpoint. It does not establish absolute continuity or an unweighted plane entropy bound.

The coordinating lattice-response agent supplied the majority-root refinement, the annealed \(M_1-M_0\) reduction, and the finite-source domination consequence. This author checked the joint-law construction, the diagonal coefficient, and the two-color event algebra, and derived the cross-pair telescope and strip estimate with the coordinator. These are development contributions, not an independent review. The earlier allocation profile, FKG, physical finite-energy, and canonical-state theorems are used at their accepted interfaces without rerunning their proofs. The [primary nonparticipating actual-file review](../msg/homogeneous-physical-color-transport-review.md) and [second independent actual-file review](../msg/homogeneous-physical-color-transport-second-review.md) both pass all 17 equations, the canonical and homogeneous limits, and the uniform finite-source consequence.

This canonical note preserves the [reviewed message source](../msg/homogeneous-physical-color-transport.md), including all 17 equations and their complete proof.
