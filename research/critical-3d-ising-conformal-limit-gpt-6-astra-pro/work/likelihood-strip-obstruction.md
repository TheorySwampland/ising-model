# Bounded likelihood control and an exponential moment obstruction on a fixed-width strip

Ising 3.3.1. Research date: 2026-10-07. Read-only remote baseline: `6a427f00b537682e2eef2cadf3c0a1dd7f38467f`. Original obligation investigated: O3. The prescribed critical cubic-lattice CFT proposition remains unresolved.

The preceding partition-ratio note leaves a truncated second-moment criterion after an unbounded-degree clique-chain counterexample. This continuation establishes two distinctions. First, at any fixed threshold greater than one, the two truncated conditions are equivalent to vanishing augmented contact on a vanishing-defect branch; the exact bounded metric is total variation of the normalized switched pair, not control of its marginals. Second, an untruncated moment can diverge exponentially even on the induced width-three square-lattice strip, with every edge at one fixed finite coupling and every source weight equal to one. Both contact probabilities nevertheless vanish at rate O(1/m). A fractional moment of order 39/20 also diverges. Thus bounded degree, fixed treewidth and a homogeneous local geometry do not repair this likelihood-moment route.

This is a source-preserving finite-model result and a diagnosis of a proposed estimate, not a counterexample to the original critical lattice or to a universal contact modulus. The strip coupling below is K=log 7, not a claimed critical coupling. No literature-wide priority is claimed.

[Source record](../input/sources/likelihood-strip-obstruction.json) | [Checker](../checks/check_likelihood_strip_obstruction.py) | [Self-review](review-likelihood-strip-obstruction.md)

## 1. Actual measures and inherited first moment

Let H have finite vertex set Omega, zero field, free boundary and finite nonnegative pair couplings. Fix w>=0, w nonzero, and put M=sum_x w_x sigma_x, V=E M^2 and delta=(3V^2-E M^4)/(2V^2). Draw an ordered pair with its actual probability w_a w_b G(a,b)/V; draw the corresponding sourced current and an independent vacuum current; keep the complete positive-support component of the marked a. Denote its nonempty vertex-set law by Q. Repeated marks remain even when the parity sources cancel. Two independent Q samples have intersection probability Theta. The physical delta uses only two sourced currents, whereas Theta uses four currents. Only their marginal probabilities, not a naive samplewise event inclusion, are ordered.

For induced U let Z(U) be the vacuum CURRENT partition, W(U)=Z(U)^2, and V_U the restricted-source variance in the genuine free induced graph. Z(empty)=1 and V_empty=0. The raw weight B(U) of a connected marked sourced-plus-vacuum component spanning U obeys

\[
 W(U)V_U=\sum_{\varnothing\ne S\subseteq U}B(S)W(U\setminus S),
 \qquad Q(S)=\frac{B(S)W(\Omega\setminus S)}{W(\Omega)V}.
 \tag{1}
\]

Both counts on every edge crossing a complete component vanish. Outside it both currents are sourceless. Summing those outside currents proves (1), with B({x})=w_x^2 and no multiplicity cutoff. For disjoint nonempty S,T put

\[
 R(S,T)=\frac{W(\Omega)W(\Omega\setminus(S\cup T))}
 {W(\Omega\setminus S)W(\Omega\setminus T)}\ge1.
 \tag{2}
\]

GKS proves vertex-set log-supermodularity of Z: its one-vertex partition ratio is an expectation of a cosh with nonnegative even-spin expansion, whose coefficients and old correlations increase upon domain enlargement. Apply that supermodularity to the two complements and square. This is not a source-conditioned partition inequality.

Write mu=Q tensor Q and D={S cap T=empty}. Finite switching gives 1-delta=E_Q[V_(Omega minus S)/V]. Inserting (1) into the complementary variance gives the positive subprobability

\[
 \nu(S,T)=\mathbf1_D\,\mu(S,T)R(S,T),\quad
 \nu(1)=1-\delta,\quad
 \nu_1(S)=Q(S)s(S),\quad s(S)=V_{\Omega\setminus S}/V\in[0,1].
 \tag{3}
\]

These are the exact identities of [partition-ratio second moments](partition-ratio-second-moment.md), Sections 1--2, reconstructed with their normalizers. They are not new discoveries. The underlying finite physical/current formulas are Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 3 and Appendix A. The switched pair is not identified with two independent physical components before switching.

For q>=1 define the unconditioned moment

\[
 H_q=E_\mu[\mathbf1_D R^q].
 \tag{4}
\]

All quantities are finite on a fixed finite graph. The question concerns uniformity as the graphs and sources change.

## 2. Fixed truncation is equivalent to the original contact question

Let c=Theta-delta=E_mu[1_D(R-1)]>=0. For any FIXED L>1 define

\[
 u_L=E_\mu[\mathbf1_D\mathbf1_{R>L}R],\qquad
 v_L=E_\mu[\mathbf1_D\mathbf1_{R\le L}R^2].
\]

**Proposition 1.** On every finite experiment,

\[
 \boxed{u_L\le\frac{L}{L-1}c,\qquad
 1-\delta-u_L\le v_L\le1-\delta-u_L+Lc.}
 \tag{5}
\]

Indeed R<=L(R-1)/(L-1) on R>L. On 1<=R<=L, R<=R^2<=R+L(R-1). Integrate these two pointwise comparisons and use (3). No estimate on the tail's unweighted probability replaces u_L.

Conversely the inherited truncated Cauchy--Schwarz estimate is

\[
 (1-\delta-u_L)^2\le(1-\Theta)v_L.
\]

Putting epsilon=max{0,v_L-1} gives, including the zero-mass branch,

\[
 \boxed{\Theta\le\min\{1,2\delta+2u_L+\epsilon\}.}
 \tag{6}
\]

Consequently, along ANY sequence with delta_N->0, the following are equivalent for EVERY fixed L>1:

\[
 \boxed{\Theta_N\to0
 \quad\Longleftrightarrow\quad
 u_{L,N}\to0\text{ and }\limsup_N v_{L,N}\le1.}
 \tag{7}
\]

Under these equivalent conditions v_(L,N)->1. This does not make (6) useless: independent spatial estimates for its two quantities would prove the desired comparison. It does mean that the criterion, at fixed cutoff, has not reduced the mathematical content of the vanishing-contact problem. An N-dependent cutoff still needs separately verified bounds; (5) does not supply them from delta_N alone.

## 3. Exact bounded metrics and the distinction between joint and marginal control

For delta<1 normalize the switched pair to rho=nu/(1-delta), and let qhat be its first marginal. Then

\[
 \boxed{\|\nu-\mu\|_{L^1}=2\Theta-\delta,
 \qquad \|\rho-\mu\|_{\rm TV}=\Theta,
 \qquad \|\widehat Q-Q\|_{\rm TV}\le\delta.}
 \tag{8}
\]

The L1 norm in the first expression is the sum of absolute masses of the signed measure, not probability TV. On D, nu>=mu; on D complement nu=0. The positive and negative masses are respectively Theta-delta and Theta. After normalization, d rho/d mu=R/(1-delta)>=1 on D and zero elsewhere. Thus its negative part has mass exactly Theta, proving the probability-TV identity.

For the marginal, d qhat/dQ=s/(1-delta), E_Q s=1-delta, 0<=s<=1. The chord bound for |s-(1-delta)| on [0,1] gives E|s-(1-delta)|<=2delta(1-delta), hence the last inequality in (8). Both marginals are identical by symmetry. The product-coupling bound also yields

\[
 \left|\|\rho-\widehat Q\otimes\widehat Q\|_{\rm TV}-\Theta\right|
 \le2\delta-\delta^2.
 \tag{9}
\]

At delta=1, (2)--(3) imply Theta=1 and nu=0; rho is NOT defined. Nothing divides by zero. Thus on a small-defect branch, controlling both marginal responses does not itself control the remaining joint dependence.

For comparison, the untruncated chi-square divergence is exactly

\[
 \boxed{\chi^2(\rho\|\mu)=H_2/(1-\delta)^2-1.}
 \tag{10}
\]

It can therefore be arbitrarily ill-behaved even when (8) tends to zero. The next theorem realizes this in a bounded-degree homogeneous induced lattice strip, rather than only in the earlier growing-degree clique chain.

## 4. A fixed-width homogeneous induced strip

Let H_m be the nearest-neighbor induced graph on

\[
 \{1,\ldots,m\}\times\{0,1,2\}\times\{0\}\subset\mathbb Z^3,
 \qquad m\ge1.
\]

Retain EVERY edge between these vertices. Every edge has the fixed coupling K=log 7; every vertex has source weight one. This is a connected, free, zero-field, planar strip with 3m vertices and maximum degree four. It has a path decomposition with two consecutive columns per bag, of size at most six. There are no hidden source-free vertices, nonlocal edges, variable couplings or disconnected dilution.

Put

\[
 t=\tanh K=24/25,\quad p=t^2,\quad
 a=2p^3,\quad b=\frac{a}{7^{1/5}},\quad
 \epsilon=7^{-6},\quad c_0=\frac{\epsilon^2}{1296p^2}.
 \tag{11}
\]

**Theorem 2.** For all m,

\[
 3m\le V_m\le36\epsilon^{-1}m,
\]
\[
 \boxed{\delta_m\le\min\{1,40824\epsilon^{-3}/m\},\qquad
 \Theta_m\le\min\{1,6912\epsilon^{-4}/m\},}
 \tag{12}
\]

while

\[
 \boxed{H_2(H_m)\ge c_0a^m,\qquad
 H_{39/20}(H_m)\ge c_0b^m.}
 \tag{13}
\]

Exact rational comparisons give a>3/2 and a^5>7, hence b>1. It follows that both physical and augmented contact vanish, while these untruncated moments diverge exponentially. Already the nine-vertex H_3 fixture has H_2>3 by exact induced-partition evaluation; its defect is large, and the small-defect assertion comes from (12), not that fixture. The large constants in (12) are deliberately unoptimized. They prove an all-length statement and a limit, not useful finite-size thresholds or a critical coupling estimate.

### 4.1 Exact column law and uniform contraction

A column spin s=(s_0,s_1,s_2) has eight possible states. Set v(s)=s_0s_1+s_1s_2. Its original spin weight is

\[
 \prod_{j=1}^m e^{K v(s_j)}
 \prod_{j=1}^{m-1}e^{K s_j\cdot s_{j+1}}.
 \tag{14}
\]

The finite chain is Markov after its future columns are summed. If b_(j+1)(t)>0 is the actual future weight, let pi_j(t) be proportional to e^{Kv(t)}b_(j+1)(t). Then its conditional transition is

\[
 P_j(s,t)=\frac{e^{K s\cdot t}\pi_j(t)}
 {\sum_u e^{K s\cdot u}\pi_j(u)}
 \ge e^{-6K}\pi_j(t)=\epsilon\pi_j(t).
 \tag{15}
\]

No free-boundary message is omitted: pi_j depends on the remaining finite chain but not on s. Write each row as epsilon pi_j+(1-epsilon)Ptilde_j(s,.). Probability TV contracts by at most r=1-epsilon per step. Iteration shows that a vector of observables in columns at or before i and one in columns at or after j have joint law within r^(j-i) in TV of the product of their two ACTUAL marginals. Conditioning on the earlier last column, applying the row contraction and extending by the common future kernel proves this for entire vectors, not only individual spins.

Spin flip makes every one-spin mean zero. Thus for vertices in columns i,j,

\[
 |G(x,y)|\le2r^{|i-j|},\quad
 0\le F_x=\sum_yG(x,y)\le6\frac{1+r}{1-r}\le12/\epsilon.
 \tag{16}
\]

The harmless factor two also covers equal columns. GKS gives V_m>=3m, and summing (16) gives its upper bound in (12).

### 4.2 Fourth cumulants retain all repeated column labels

Let X_j be the sum of the three column spins, so |X_j|<=3 and M=sum_jX_j. For a sorted quadruple i<=j<=k<=l of nonidentical column indices, split at its largest positive gap g. The product of the two group marginals is within r^g in TV of the original joint law, by (15). Its mixed fourth cumulant is zero because the two nonempty groups are independent. Both laws retain zero individual means. The zero-mean fourth-cumulant polynomial has one fourth moment and three products of second moments. A TV change d changes it by at most

\[
 (2+3\cdot4)\,3^4d=1134d.
\]

The bound uses absolute values and therefore does not silently drop the 3+1, 2+2 or 2+1+1 patterns. If all four columns coincide, |kappa4(X_j)|<=4*3^4<1134. In every case, putting r_*=r^(1/3),

\[
 |\kappa_4(X_i,X_j,X_k,X_l)|\le1134r_*^{\max(i,j,k,l)-\min(i,j,k,l)}.
 \tag{17}
\]

There are at most 24 orderings of each sorted tuple. Summing its first column and three nonnegative gaps gives

\[
 0\le-\kappa_4(M)\le\frac{27216m}{(1-r_*)^3}.
\]

Its nonnegativity is the finite ferromagnetic fourth-defect identity, not a general Markov-chain assertion. Since 1-(1-epsilon)^(1/3)>=epsilon/3 and V_m>=3m, the delta bound in (12) follows. This is an analytic summation of the complete four-index cumulant, not inference from two-point decay alone.

For augmented contact use the original one-visit switching identity Q(x in K)=F_x^2/V_m (ADC (A.10), source-contracted). The two augmented samples are independent, so a union bound over all 3m vertices and (16) give

\[
 \Theta_m\le\sum_x\big(F_x^2/V_m\big)^2
 \le 6912\epsilon^{-4}/m.
 \tag{18}
\]

No conjectural reverse comparison, altered strip law, or infinite-volume current construction is used.

### 4.3 Exponentially many connected two-part covers

For each binary word eta in {0,1}^m, let S_eta contain the whole top row and exactly those middle-row vertices with eta_j=1. Let T_eta be its complement, containing the whole bottom row. These 2^m ORDERED pairs are distinct, disjoint and cover all vertices. Both induced subgraphs are connected, their sizes sum to 3m, and each has at least m vertices.

Conditional on their two individual current parities on any finite U, edge counts are independent across edges. If both parities on an edge are even, their union is open with probability 1-sech(K)^2=p; if at least one is odd, it is certainly open. Independent edge uniforms therefore couple an iid Bernoulli-p subgraph below the double-current support, also after source averaging. A fixed spanning tree of a connected U is all open with probability p^(|U|-1), whence

\[
 \frac{B(U)}{W(U)}=V_UQ_U(K=U)
 \ge |U|p^{|U|-1}.
 \tag{19}
\]

The variance lower bound uses its genuine all-one restricted source. No independence of unconditioned current edges is asserted. Infinite count multiplicities have already been summed in sech(K).

For S union T=Omega, the exact contribution to H_2 simplifies to

\[
 Q(S)Q(T)R(S,T)^2
 =\frac{[B(S)/W(S)][B(T)/W(T)]}{V_m^2}
 \ge\frac{m^2p^{3m-2}}{V_m^2}.
 \tag{20}
\]

Summing these positive terms and inserting V_m<=36epsilon^(-1)m proves H_2>=c_0a^m. Edges between S and T are still in H_m; it is their partition factor which cancels at exponent two, not a deletion of those edges from the physical model.

There is exactly one vertical crossing edge in each column, and a middle horizontal crossing precisely where consecutive eta bits differ. Thus the cut size is at most 2m-1. In the normalized spin convention,

\[
 \sqrt{R(S,T)}=\frac{Z_H}{Z_SZ_T}
 =E_{S\otimes T}\exp\bigl(K\sum_{e\in E(S,T)}\sigma_{e_-}\sigma_{e_+}\bigr)
 \le e^{K|E(S,T)|}.
 \tag{21}
\]

The powers of two in current and spin partitions cancel because S,T cover Omega. Therefore R<=7^(4m-2). A term in H_(39/20) is its H_2 term times R^(-1/20), at least that term times 7^(-m/5). Repeating (20) proves the second bound in (13). Its exponential base is certified by a^5>7, without evaluating a fractional power numerically.

## 5. What this resolves, and what it does not

For the strip family, (5),(12) prove u_(L,m)=O_L(1/m) and v_(L,m)=1+O_L(1/m) for EVERY fixed L>1, while (13) diverges. Equation (8) gives rho_m->Q_m tensor Q_m in probability TV at rate O(1/m). Nevertheless (10) diverges exponentially; the order-39/20 likelihood moment does too. The normalization 1-delta_m tends to one, so rare conditioning in that normalization is not the explanation.

This removes the growing-degree and nonlocal-clique qualifications from the earlier second-moment obstruction. It does not remove the temperature/state qualification: H_m is a thin finite induced strip at K=log7, not the critical infinite cubic Gibbs state or its marginal. No upper bound on the critical tail u_L or critical v_L, no failure of those bounds in the critical state, and no positive critical fourth defect follows. The existing bounded-treewidth contact theorem is consistent with (12), but is not needed to prove it here.

Fixed-cutoff control is an equivalent reformulation of the remaining contact question. It becomes progress toward O3 only when independently estimated from the actual critical spatial structure. Likewise the near-correct switched marginals in (8) cannot stand in for joint independence. A purely bounded-degree, fixed-width or positive-moment argument will not suffice. The unresolved source-preserving separator contraction and the alternative native-capacity lower bound remain the two concrete routes; further untruncated moment estimates are not treated as a new positive mechanism. Fixed pure-power normalization, full-sequence field convergence, the final OS conjunction and full conformal covariance remain separate open obligations.

## 6. Executed evidence and maintenance boundary

The new checker hashes two prior files before importing them. All induced spin partitions and the complete-component recurrence are inherited, unchanged routines; they are not falsely labeled independent of those earlier routines. Their Q law is independently checked against the unchanged raw integer-current oracle on the smaller fixtures. The likelihood L1/TV identities, both marginal normalizers, fixed-threshold estimates, connected two-part covers, crossing-edge counts and the exact H_2 cancellations are checked separately.

An independent eight-state column moment recursion retains the actual finite boundary weights. For m<=3 its second and fourth moments agree with direct full-spin sums. Additional finite lengths check the recurrence, not the asymptotic theorem. Actual backward messages give 1600 rational transition-minorization checks. The fractional lower bound uses twentieth powers and an exact fifth-power comparison, with no floating tolerance. The general Bernoulli coupling, vector mixing, all-pattern cumulant summation and infinite-length limits are the written proofs, not conclusions drawn from the small-strip values.

Evidence is complete analytic derivation, mathematical self-review and separately implemented exact finite calculations. There is no independent-agent, external-referee or proof-assistant certification. Only new Ising 3.3.1 paths are writable; all peer units and shared instructions remain read-only. Ordinary Git transport was attempted and failed local DNS. A full checkout and its consistency checker were not obtained; central generated views are not claimed regenerated. No validator was weakened and the previously blocked separate manuscript was not retried. Actual publication and read-back hashes are recorded after execution.
