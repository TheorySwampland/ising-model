# Parallel current sectors: a failed unit logarithmic modulus and a surviving uniform bound

Ising 3.3.1. Research date: 2026-10-06. Inspected remote baseline: `6564870944b493157f007b4cdd11c36293a12501`. Original obligation investigated: O3. The prescribed critical cubic-lattice CFT proposition remains unresolved.

The preceding [relay note](augmentation-relay-log-modulus.md) proves the sharp forest envelope `q(1-log q)` and serial composition, but leaves parallel blocks open. This note derives the exact parallel rule, including the induced pair-source sectors. A uniformly coupled six-cycle violates the unit-coefficient envelope. Serial repetition preserves that violation at arbitrarily small physical probabilities, including four distinct widely separated source labels on fixed-coupling cubic subgraphs. A separate common-source example also violates the envelope, but has defect close to one. These examples refute the proposed all-graph unit modulus, not every vanishing modulus and not the original critical-lattice statement.

On the positive side, all recursively constructed two-terminal series-parallel networks obey a size-independent logarithmic envelope with coefficient six, and a supplementary polynomial square-root envelope. These theorems concern the two opposite repeated-root channels, plus an explicitly stated pendant-source extension. They do not cover arbitrary four endpoints or arbitrary rank-one source averages on a general network. No non-Gaussianity is inferred.

[Exact checker](../checks/check_parallel_augmentation.py) | [Report](../output/parallel-augmentation-checks.json) | [Sources](../input/sources/parallel-augmentation-modulus.json) | [Self-review](review-parallel-augmentation-modulus.md)

## 1. Finite experiment and the two block data

Let B be a finite free zero-field pair-ferromagnetic graph with distinct ports u,v and finite couplings K_e>=0. Set

\[
 Z_B(A)=\sum_{\partial n=A}\prod_e K_e^{n_e}/n_e!,\qquad
 t_B=G_B(u,v)=Z_B(\{u,v\})/Z_B(\varnothing),\qquad q_B=t_B^2.
 \tag{1}
\]

All current partitions include their hyperbolic factors. Let n_1,n_2,n_3,n_4 be independent sourceless currents on B. Define

\[
 \eta_B=P\big(C_{n_1+n_2}(u)\cap C_{n_3+n_4}(v)\ne\varnothing\big).
 \tag{2}
\]

The original physical experiment with repeated source pairs uu|vv uses only two sourceless currents, retaining both root marks. Its contact probability is q_B, by finite switching. Also `D_4(u,u,v,v)=2G_B(u,v)^2` directly from sigma_u^2=sigma_v^2=1. Thus q is the physical mixed fourth defect for the two different single-site sources, while eta uses four independent currents. If the positive graph disconnects u and v, both q and eta vanish. At finite couplings distinct connected ports have 0<t<1.

The class studied below is defined constructively. Start from single edges, allow arbitrary finite nonnegative couplings, and repeatedly use either: series composition, identifying only the right port of the first network with the left port of the second; or parallel composition, identifying the two left ports and the two right ports, with no other vertex or edge overlaps. Multiedges are allowed as separately weighted current edges. This definition specifies all factorization assumptions; it is not a decomposition of an arbitrary cubic box.

For a single edge, `t=tanh K` and `eta=2t^2-t^4`. The two double-current samples independently open that edge with probability t^2, so contact occurs if at least one opens it.

## 2. Exact series and parallel laws

Write `(t_i,eta_i)` for two constituent networks, and `q_i=t_i^2`. Then

\[
 \boxed{t_{\rm s}=t_1t_2,\qquad
 \eta_{\rm s}=q_1\eta_2+q_2\eta_1-q_1q_2,}
 \tag{3}
\]
\[
 \boxed{t_{\rm p}=\frac{t_1+t_2}{1+t_1t_2},\qquad
 \eta_{\rm p}=1-\frac{(1-\eta_1)(1-\eta_2)}{(1+t_1t_2)^4}.}
 \tag{4}
\]

The series rule is the two-block case of the preceding relay note. For completeness, each sourceless current restricts to a sourceless current on both sides of the articulation: all vertices other than the articulation have even parity, and the handshake identity forces even parity there too. Partitions and the four independent restrictions factor. If the left cluster does not cross block 1, its contact in block 1 contributes `(eta_1-q_1)q_2`. If it does cross block 1, contact in block 2 contributes `q_1 eta_2`. The two cases are disjoint and exhaustive. This proves (3), and the spin two-point function factors across the articulation.

The parallel rule uses a different disintegration. A global sourceless current restricts in each block to either no sources or to the port pair uv. The two restrictions must have the SAME source set. Therefore

\[
 Z_{\rm p}(\varnothing)=Z_1Z_2(1+t_1t_2),\qquad
 Z_{\rm p}(uv)=Z_1Z_2(t_1+t_2).
 \tag{5}
\]

For one sourceless current, the probability that both restrictions are sourceless is `1/(1+t_1t_2)`. Conditional on its sector, the two block currents are independent with that sector's correctly normalized sources. This establishes the first identity in (4).

If ANY one of the four currents is in the nonempty uv sector, it contains a u-v path in each block. Its own augmented root component therefore contains both ports, so it meets the other augmented root component automatically. Consequently avoidance requires all four currents to be in the empty sector, an event of probability `(1+t_1t_2)^(-4)`.

On that event all block restrictions of the four currents are independent and sourceless. Global contact occurs if and only if contact occurs in at least one block. To justify the converse, if no block contact occurs, neither left block-root component reaches v and neither right block-root component reaches u. Global root components are then just the unions of their respective local root components; the blocks share only u,v, so no extra inter-block contact is possible. The two block avoidance events are independent. Multiplying their probabilities proves the second identity in (4).

Discarding the nonempty sectors would omit the factor `(1+t_1t_2)^(-4)`. Keeping two rather than four factors is also incorrect. Both shortcuts are rejected by the raw-current checker. No FKG ordering for current supports, no replacement by an effective edge, and no assumption of independent crossing events inside a block is used.

An informative variable is

\[
 h_B=\frac{1-\eta_B}{(1-t_B^2)^2}.
\]

Since `1-t_p^2=(1-t_1^2)(1-t_2^2)/(1+t_1t_2)^2`, equation (4) gives exactly

\[
 \boxed{h_{\rm p}=h_1h_2.}                                \tag{6}
\]

This multiplicative avoidance cost explains why a forest envelope need not be stable under parallel composition.

## 3. An exact six-cycle counterexample

Take two parallel three-edge paths, making a six-cycle with opposite ports. All edges have `K=log 7`, hence `tanh K=24/25` and `sech K=7/25`. Put `p=(24/25)^2`. For each three-edge path,

\[
 t_0=(24/25)^3,\quad q_0=p^3,\quad
 \eta_0=p^3[1+3(1-p)].
\]

Equations (3)--(4), or independent full-current enumeration, give

\[
 q=\frac{4p^3}{(1+p^3)^2}
 =\frac{186624000000000000}{189436992211447201},
 \quad
 \eta=1-\frac{[1-p^3(4-3p)]^2}{(1+p^3)^4}.
 \tag{7}
\]

For `phi(q)=q(1-log q)` one has

\[
 1-\phi(q)=\int_q^1-\log u\,du\ge\frac{(1-q)^2}{2}.
 \tag{8}
\]

The exact rational difference in this model is

\[
 \boxed{\eta-\left[1-\frac{(1-q)^2}{2}\right]
 =\frac{110461888905875669460134953151}
 {71772748036239814986457405621468802}>0.}                  \tag{9}
\]

Thus eta>phi(q), with no numerical logarithm or extrapolation in the certificate. The prior theorem for a four-cycle is unaffected; a six-cycle already lies outside that theorem's verified block class. This falsifies the extension of the UNIT coefficient to all finite cyclic blocks.

### Failure at arbitrarily small physical probabilities

Take a series chain of m copies of this same six-cycle, with repeated root sources at its two extremes. Its exact data are

\[
 Q_m=q^m,\qquad E_m=q^m[1+m(\eta/q-1)].
 \tag{10}
\]

Equation (9) implies `eta/q-1> -log q`. Hence

\[
 \boxed{Q_m\longrightarrow0,\qquad
 E_m>Q_m(1-\log Q_m)\quad\hbox{for every }m\ge1.}           \tag{11}
\]

Both probabilities still vanish. This does not disprove a logarithmic estimate with a larger constant or any other vanishing modulus.

The repeated labels are not essential to this counterexample. Attach two disjoint pendant paths to each extreme port, choose the two tips on the left as a,b and the two tips on the right as c,d. In each original sourced current its corresponding pendant source path is forced odd. All restrictions to the cyclic core remain sourceless. Tail decorations cannot connect the two core ports except through the core. Therefore the fixed ab|cd physical and independent-augmentation probabilities remain Q_m,E_m exactly. The four source labels are distinct.

A cubic nearest-neighbor subgraph realization also keeps all four distances large at one FIXED coupling. Realize block j as the six-edge perimeter with opposite ports `(2j,j,0)` and `(2j+2,j+1,0)`, for j=0,...,m-1. Consecutive perimeters share just the intervening port. Add length-m tails in the positive and negative third-coordinate directions at each extreme port. Their four tips have minimum max-norm distance 2m; maximum graph degree is four. All included edges have K=log 7 and all boundaries are free. Extra ambient cubic edges are omitted. This is not the full critical lattice law, and K=log 7 is not identified with beta_c.

## 4. A common nonnegative source counterexample

The unit logarithmic bound can fail even when BOTH source pairs use the same nonnegative source. The example below has defect close to one, so it does not reject a bound restricted to small common-source defects.

Take k=5 internally disjoint parallel paths of length m=12 between u,v. Every edge has K=log 50, so

\[
 t=2499/2501,\quad p=t^2,\quad s=1-p=10000/6255001<1/594.
\]

The graph has 57 vertices, 60 edges and maximum degree five. For one branch,

\[
 T=t^{12},\qquad \eta_0=p^{12}(1+12s),\qquad
 h=\frac{1-p^{12}(1+12s)}{(1-p^{12})^2}.
\]

For general m, differentiation in s gives

\[
 1-(1-s)^m(1+ms)
 =m(m+1)\int_0^s u(1-u)^{m-1}\,du\le\frac{m(m+1)}2s^2,
\]

while `1-(1-s)^m>=ms(1-s)^(m-1)`. Bernoulli's inequality consequently gives, when `1-2(m-1)s>0`,

\[
 h\le\frac{m+1}{2m[1-2(m-1)s]}.
\]

For our values this is strictly less than 9/16. Let g be the port correlation of the five-branch network and eta its rooted four-current contact probability. Explicitly,

\[
 g=\frac{(1+T)^5-(1-T)^5}{(1+T)^5+(1-T)^5},\qquad
 1-\eta=h^5(1-g^2)^2.                                    \tag{12}
\]

Now set w_u=w_v=1 and all other source weights to zero, and use w for BOTH source pairs. Since `M=sigma_u+sigma_v`, `V=2(1+g)` and `E M^4=4V`, the physical defect is

\[
 \delta=\frac{1+3g}{2(1+g)}.
\]

Any augmented source with distinct endpoints uv contains both ports. Independent augmented mixtures can therefore avoid each other only in the two ordered channel choices uu|vv or vv|uu. Their correct combined weight is `2/V^2`. Thus

\[
 1-\Theta_{\rm aa}=\frac{1-\eta}{2(1+g)^2}
 =\frac{h^5(1-g)^2}{2},\qquad
 1-\delta=\frac{1-g}{2(1+g)}.
 \tag{13}
\]

The strict rational estimate

\[
 4h^5(1+g)^2<16(9/16)^5=59049/65536<1
\]

implies `Theta_aa>1-(1-delta)^2/2>=delta(1-log delta)`. This is a true identical-source, original-G-weighted counterexample. Its large graph is evaluated through the PROVEN exact block identities and the displayed analytic bound, not through a claim of raw enumeration of 57 spins. It is a finite comparison graph, with a two-site source rather than the prescribed growing diffuse critical source. It does not refute a same-source constant comparison, a larger-coefficient logarithmic bound, or the original target.

## 5. A uniform bound on every two-terminal series-parallel network

**Theorem.** For every network constructed in Section 1, with its opposite repeated-root experiment,

\[
 \boxed{q\le\eta\le
 \min\{1,\ q[1+6\log(1/q)],\ 2\sqrt q-2q^{3/2}+q^2\}.}     \tag{14}
\]

Set the logarithmic term to zero at q=0. All constants are independent of the number of edges, depth of the construction, number of cycles and individual finite couplings. The coefficient six is not claimed optimal. Forest examples from the preceding note show that the logarithmic ORDER at small q cannot be replaced by O(q) on this class.

The lower bound follows either from the physical/augmentation inclusion or directly by induction in (3)--(4). For series composition it follows from eta_i>=q_i. For parallel composition, `(1-eta_i)<=(1-q_i)` and equation (4) give a bound even stronger than eta>=q. The q=0 cases follow from positive-component disconnection.

### 5.1 A polynomial envelope closed under both operations

Put `U(t)=2t-2t^3+t^4`, so `1-U(t)=(1-t)^3(1+t)`. On a single edge,

\[
 U(t)-(2t^2-t^4)=2t(1-t)^2(1+t)\ge0.
\]

For series composition, direct expansion gives

\[
\begin{split}
 U(xy)-[x^2U(y)+y^2U(x)-x^2y^2]
 =xy(1-x)(1-y)\,[x^2y^2+x^2y+xy^2-xy+2]\ge0.
\end{split}
 \tag{15}
\]

The bracket is positive because 2-xy>=1 and its other terms are nonnegative. The parallel rule closes EXACTLY:

\[
 1-\frac{[1-U(x)][1-U(y)]}{(1+xy)^4}
 =U\left(\frac{x+y}{1+xy}\right).
 \tag{16}
\]

Both operations are increasing in their eta inputs. Equations (15)--(16) prove the polynomial envelope by structural induction. It is at most 2t and at most one, so it already gives a topology-uniform vanishing square-root modulus.

### 5.2 Preserve the logarithmic order with a larger coefficient

Write

\[
 f(t)=t^2(1-12\log t),\qquad f(0)=0.
\]

For one edge, `2q-q^2<=q(1-log q)<=q(1-6log q)`. Suppose eta_i<=f(t_i). Series composition preserves this bound without any additive error:

\[
 x^2f(y)+y^2f(x)-x^2y^2=f(xy).                            \tag{17}
\]

For parallel composition put `z=(x+y)/(1+xy)`. If f(z)>=1 the bound is automatic. Otherwise z<1/4: f increases to one maximum and then decreases to f(1)=1, and
`f(1/4)=(1+12log 4)/16>17/16>1`, using log 2>2/3. Hence `x,y<=z<1/4` and `S=x+y<=17/64`.

Assume x,y>0; a zero input gives equality with the other block. Since `log(1+u)<=u`,

\[
\begin{split}
 f(S)-f(x)-f(y)
 &=2xy(1-12\log S)-12[x^2\log(S/x)+y^2\log(S/y)]\\
 &\ge xy[-22+24\log(1/S)]>8xy.
\end{split}
 \tag{18}
\]

The strict final inequality uses `log(64/17)>5/4`. It has the elementary rational proof

\[
 \log(64/17)=2\operatorname{atanh}(47/81)
 >2\left[47/81+\frac{(47/81)^3}{3}\right]>5/4.
\]

Also `sup_(0<t<1) f'(t)=24exp(-17/12)<9`, since e>8/3. As `S-z=Sxy/(1+xy)<=17xy/64`,

\[
 f(z)-f(x)-f(y)>(8-153/64)xy>4xy.                        \tag{19}
\]

Finally, the exact parallel rule and eta_i in [0,1] give

\[
 \eta_{\rm p}\le\eta_1+\eta_2+1-(1+xy)^{-4}
 \le f(x)+f(y)+4xy\le f(z).
 \tag{20}
\]

The inequality `1-(1+s)^(-4)<=4s` follows by integrating its derivative. This proves the logarithmic envelope by induction. Combining it with the probability bound and the polynomial envelope proves (14). All elementary logarithms in this proof are part of exact inequalities; the checker uses rational certificates rather than floating-point tolerances.

The source paths in the pendant extension of Section 3 do not affect these root data, so (14) also bounds those explicitly constructed four-distinct-label experiments. It is NOT proved here for arbitrary fixed source pairs located inside an arbitrary series-parallel network. Consequently there is no application of Jensen to a source average over such unproved channels.

## 6. Relation to the original obstruction

The conjectural unit modulus in the preceding relay note is now refuted as a general finite-graph input, including at arbitrarily small probabilities in fixed distinct-source channels. Its valid forest and serial-square theorems remain unchanged. For the actual growing common smooth source on the critical cubic lattice, no counterexample or upper modulus has been proved here. The common-source finite witness has delta close to one, and does not determine the small-delta branch needed by O3.

The parallel calculation retains a nonempty induced source sector whose contribution forces contact. It shows exactly why a bare factorization of sourceless restrictions, or compression to the port covariance alone, would miss the effect. Tracking BOTH t and eta gives a closed algebra for two-terminal serial/parallel composition and a uniform logarithmic-order estimate in that class. General interacting regions with more ports do not have this two-sector reduction; their actual source and connectivity partitions must still be controlled.

An extension on the full critical cubic geometry of ANY fixed common-source bound `Theta_aa,N<=omega(delta_N)` with omega(r)->0 would remain useful alongside the inherited conditional positive augmented collision. This batch supplies neither that extension nor the missing native capacity spread. No pure-power normalization, full spin-law limit, positive limiting fourth defect, final OS conjunction or complete conformal covariance is established.

## 7. Verification and maintenance boundary

The checker pins and imports the pre-existing exact spin/current oracle without changing it. It independently enumerates full current laws, grouped into zero, positive-even and odd classes whose weights sum every integer multiplicity. Six small networks test the recursive predictions against raw current collisions and independent spin correlations: a hexagon, a nonuniform cycle, three paths sharing both ports, a nested cyclic network, and zero/disconnected branches. A pendant hexagon tests a four-distinct-source channel independently. These computations do not obtain the predicted current laws from the series/parallel formulas.

The six-cycle counterexample is checked by the exact rational difference (9). The common-source large network is verified through exact block arithmetic and the analytic small-edge-failure estimate, not a large raw-current oracle. Equations (15)--(16) are proved by algebra above; the additional rational evaluations in the code are regressions, not an all-variable computational certification. The old unit-coefficient formula is retained as a FAILING candidate, never weakened inside its forest theorem. Missing parallel sectors and the wrong denominator power remain negative controls.

Evidence is written proof, mathematical self-review and independent finite oracles, not independent-agent, external-referee or proof-assistant certification. Every peer unit remains read-only with equal reference standing. Ordinary Git transport failed local DNS. A full checkout and its repository consistency checker remain unavailable; no partial-inventory substitution or changed validation rule is used. Central generated views are not claimed regenerated. Publication and read-back details are recorded separately after the actual branch operation.
