# Actual minimum-matching certificates under finite vertex deletion

Unit **Ising 3.3.10**. Formation author: `/root/native_response_continuation`, 2026-10-12 UTC. **One complete independent noncontributor review has returned scoped PASS; the author has fully received it without a mathematical change.** Root requested an actual-law examination of the finite matching certificate and received the developing statement and proof outline. This author reception adds no independent vote. This file does not alter the frozen IID28 or OP29 manuscripts. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. The actual object and the upper bound

Fix the actual critical inverse temperature \(\beta=\beta_c\in(0,\infty)\) of the homogeneous nearest-neighbor Ising model on \(\mathbb Z^3\). Write \(E\) for its unordered edges and \(t=\tanh\beta\in(0,1)\). All infinite states below are their actual free-exhaustion states. The finite-box arguments also apply at every fixed finite \(\beta>0\); no comparison between temperatures is used.

Let \(O\subset\mathbb Z^3\) be finite, let \(D=O^c\), and define
\[
 K(O)=\{\{x,y\}\in E:x\in O\text{ or }y\in O\},\qquad H=E\setminus K(O).
 \tag{MCD1}
\]
The graph \(H\) is represented on all lattice vertices, with the vertices of \(O\) isolated. For a nonnegative summable source \(w\), let \(z=w\mathbf1_D\) and \(W=\sum_xw_x\). Deleted vertices have zero source coefficient.

Sample \(\eta\) from the original free vacuum high-temperature edge law \(\mathbf P_E^\varnothing\), and independently sample \(\omega\) from the fresh free \(q=2\) FK law \(\varphi_H\). The vacuum variable is an even edge-bit set, with the finite-box weight \(t^{|\eta|}\). It is not the marked source-current law \(Q_R\). Put
\[
 A=\partial(\eta\cap K(O)).
 \tag{MCD2}
\]
This is a finite even vertex set. Enumerate all \(A\)-odd clusters of \(\omega\) as \(C_1,\ldots,C_N\), where \(N\) is finite and even, and set \(a_i=\sum_{x\in C_i}z_x\). All odd clusters are included, including those with zero source mass. The precise PM certificate is
\[
 \mathfrak m_A(\omega;z)=
 \begin{cases}
 2\displaystyle\min_{\mathcal P\text{ a perfect matching of }[N]}
       \sum_{\{i,j\}\in\mathcal P}a_i a_j,&N>0,\\
 0,&N=0,
 \end{cases}
 \qquad
 \mathcal C(O;w)=\mathbf E_{\eta}\mathbf E_{\omega}
          \mathfrak m_A(\omega;z).
 \tag{MCD3}
\]
The two laws in this product expectation are the original vacuum and the fresh deleted-graph FK law. The source affects the masses in the observable; it does not reweight either sampled law.

Call an elementary unit plaquette **mixed** if it contains both an edge of \(K(O)\) and an edge of \(H\). Let \(M(O)\) be their total number. The new upper bound is
\[
 \boxed{\quad
 \mathcal C(O;w)
 \le \frac{C_\beta W^2}{1+M(O)}
 \le \frac{C'_\beta W^2}{1+|O|^{2/3}}.
 \quad}
 \tag{MCD4}
\]
The constants are finite and depend only on the fixed \(\beta\) and lattice dimension, not on \(O\), its position or shape, \(w\), or the free-box exhaustion. For \(O=\varnothing\), the certificate is exactly zero. For \(W=0\), every assertion is also zero.

The previously proved actual PM comparison, adopted at the fixed source and law specified in Section 8, gives
\[
 0\le\mathcal C(O;w)
 \le \langle U_z^2\rangle_E^{\rm f}-\langle U_z^2\rangle_H^{\rm f}
 \le V_E(w),\qquad V_E(w)=\langle U_w^2\rangle_E^{\rm f}.
 \tag{MCD5}
\]
MCD4 is an upper bound on this particular lower certificate. It gives no upper bound on the actual retained-endpoint variance loss in MCD5.

## 2. A geometric supply of surviving parity markers

We first prove, for every nonempty finite \(O\),
\[
 M(O)\ge 2|O|^{2/3}.
 \tag{MCD6}
\]
For a finite nonempty vertex set \(B\), let \(\partial_E B\) denote its edge boundary. Let \(P_{12}B,P_{13}B,P_{23}B\) be its three coordinate-plane projections. Each nonempty line parallel to a coordinate axis contributes at least two boundary edges in that direction. Thus
\[
 |\partial_E B|\ge 2\bigl(|P_{12}B|+|P_{13}B|+|P_{23}B|\bigr)
 \ge 6|B|^{2/3}.
 \tag{MCD7}
\]
Here the second inequality uses the finite projection inequality \(|B|^2\le |P_{12}B|\,|P_{13}B|\,|P_{23}B|\), followed by the arithmetic-geometric mean inequality. For completeness, if \(a_{xy},b_{xz},c_{yz}\) are the indicators of the three projections, then
\[
 |B|\le\sum_{x,y,z}a_{xy}b_{xz}c_{yz}
 \le\|a\|_2\left(\sum_{x,y}\left(\sum_zb_{xz}c_{yz}\right)^2\right)^{1/2}
 \le\|a\|_2\|b\|_2\|c\|_2.
\]
The two latter inequalities are Cauchy-Schwarz, with the last square sum bounded by \(\sum_{x,y}(\sum_zb_{xz}^2)(\sum_zc_{yz}^2)\). This proves the required projection inequality directly.

Let \(e_1,e_2,e_3\) be the coordinate vectors. On the anchors of the first-direction edges set
\[
 k(x)=\mathbf1_{\{\{x,x+e_1\}\in K(O)\}}
      =\mathbf1_{B}(x),\qquad B=O\cup(O-e_1).
 \tag{MCD8}
\]
In particular \(|B|\ge |O|\). Write \(P_{ij}(x)\) for the unit plaquette anchored at \(x\) with directions \(e_i,e_j\), and let \(M_{ij}\) be the number of mixed plaquettes in that orientation. If \(j=2\) or \(3\), the first-direction edges at \(x\) and \(x+e_j\) lie on \(P_{1j}(x)\), so
\[
 \sum_x|k(x)-k(x+e_j)|\le M_{1j}.
 \tag{MCD9}
\]
For the first-direction variation consider \(P_{12}(x)\) and \(P_{12}(x+e_1)\). They share the second-direction edge at \(x+e_1\). If both plaquettes were unmixed, every edge of each would have the same membership in \(K(O)\); their shared edge would force those two memberships to agree. In that case \(k(x)=k(x+e_1)\). Consequently
\[
 |k(x)-k(x+e_1)|
 \le \mathbf1_{\{P_{12}(x)\text{ mixed}\}}
     +\mathbf1_{\{P_{12}(x+e_1)\text{ mixed}\}}.
 \tag{MCD10}
\]
Summing MCD9–10 and then applying MCD7 gives
\[
 6|O|^{2/3}\le 6|B|^{2/3}\le |\partial_E B|
 =\sum_{x,j}|k(x)-k(x+e_j)|
 \le 3M_{12}+M_{13}\le 3M(O),
\]
which proves MCD6. No regularity, connectedness or sparsity of \(O\) was used.

Each mixed plaquette has a vertex at which one of its incident plaquette edges belongs to \(H\) and the other to \(K(O)\). Such a vertex \(x\) belongs to \(D\), because the endpoint of an \(H\)-edge is retained. It satisfies
\[
 \partial(c\cap K(O))(x)=1
 \quad\text{for that plaquette cycle }c.
 \tag{MCD11}
\]
All plaquettes have bounded diameter, and a plaquette has only a dimension-dependent bounded number of other plaquettes whose vertex sets have \(\ell^\infty\)-distance at most two from its vertex set. A greedy selection therefore gives mixed cycles \(c_1,\ldots,c_m\) whose vertex sets have pairwise distance at least three, with
\[
 m\ge c_{\rm geom}M(O),\qquad m\ge1.
 \tag{MCD12}
\]
For example, conflicting plaquette anchors lie in a fixed finite cube around the given anchor and there are only three orientations; deleting all such conflicts at each step removes at most a fixed number of plaquettes. Choose a surviving marker \(x_r\in D\) satisfying MCD11 on each \(c_r\). The selected cycles are edge-disjoint, no other selected cycle meets a marker, and the sets of edges incident to distinct markers are disjoint.

## 3. Actual vacuum parity from cycle-toggle orbits

Begin in a finite free box \(\Lambda\) large enough to contain \(O\), every edge of \(K(O)\), the selected cycles and all marker incident edges. Sampling on the full lattice and then restricting is not needed for the finite law: these local objects are all interior to the box. The vacuum law on \(E_\Lambda\) is
\[
 \mathbf P_{E_\Lambda}^\varnothing(\eta)
 =\frac{t^{|\eta|}}{Y_{E_\Lambda}}
      \mathbf1_{\{\partial\eta=\varnothing\}}.
 \tag{MCD13}
\]
Toggling the four edges of any \(c_r\) preserves this even constraint. Partition the support of this finite law into orbits of the group generated by the selected toggles. Fix an orbit representative \(\eta_0\). Because the cycles are edge-disjoint, its configurations are uniquely
\[
 \eta(b)=\eta_0\mathbin\triangle
        \mathop{\triangle}_{r:b_r=1}c_r,
       \qquad b\in\{0,1\}^m.
\]
With \(k_r=|\eta_0\cap c_r|\in\{0,1,2,3,4\}\), their conditional weights factor exactly:
\[
 t^{|\eta(b)|}
 =t^{|\eta_0\setminus\bigcup_rc_r|}
       \prod_{r=1}^m t^{(1-b_r)k_r+b_r(4-k_r)}.
 \tag{MCD14}
\]
Thus the bits \(b_r\) are independent conditional on this orbit, and both values of each bit have probability at least
\[
 a_\beta=\frac{t^4}{1+t^4}>0.
 \tag{MCD15}
\]
This lower bound follows by checking \(k_r=0,1,2,3,4\) in the ratio \(t^{4-k_r}/(t^{k_r}+t^{4-k_r})\). It is uniform in the orbit, the box and the deletion set.

Let \(A=\partial(\eta\cap K(O))\) as in MCD2. MCD11 says that changing \(b_r\) flips \(\mathbf1_{\{x_r\in A\}}\). No other selected bit changes that marker parity. Consequently, conditional on the orbit, the marker parity variables are independent, each with probability of being odd in \([a_\beta,1-a_\beta]\).

It matters that the markers are retained. At any deleted vertex \(x\in O\), all original incident edges belong to \(K(O)\), so the vacuum even constraint forces
\[
 \partial(\eta\cap K(O))(x)=\partial\eta(x)=0.
 \tag{MCD16}
\]
The isolated deleted vertices cannot supply odd zero-mass clusters. The proof uses surviving markers with fluctuating boundary parity.

## 4. Fresh FK isolation without an independence assumption on FK edges

Independently of the vacuum sample, take the actual free \(q=2\) FK configuration on \(H_\Lambda=E_\Lambda\setminus K(O)\), with bond parameter \(p=1-e^{-2\beta}\). Conditional on all other edges, the open probability of a retained edge is either
\[
 p\quad\text{or}\quad\frac{p}{p+2(1-p)},
\]
according as its endpoints are or are not already connected without it. In particular its conditional probability of being closed is at least \(1-p=e^{-2\beta}\).

Let \(S_r\) be the set of \(H_\Lambda\)-edges incident to \(x_r\), and let \(I_r\) indicate that every edge in \(S_r\) is closed. It is the event that \(x_r\) is isolated in the fresh FK configuration. There are at most six such edges. Revealing them successively, conditional first on all edges outside \(S_r\), yields
\[
 \mathbf P(I_r=1\mid\omega\text{ outside }S_r)
 \ge (1-p)^6=:\delta_\beta=e^{-12\beta}>0.
 \tag{MCD17}
\]
The statement holds almost surely for the outside conditional law. If \(S_r\) is empty then \(I_r=1\), and the same bound holds.

The sets \(S_r\) are disjoint. Therefore every event determined by \(I_1,\ldots,I_{r-1}\) is measurable outside \(S_r\), and conditional expectation of MCD17 gives
\[
 \mathbf P(I_r=1\mid I_1,\ldots,I_{r-1})\ge\delta_\beta.
 \tag{MCD18}
\]
This is a sequential conditional lower bound, not independence of the FK indicators. If \(L=\sum_r I_r\), iterating the conditional moment bound gives, for \(s\ge0\),
\[
 \mathbf E e^{-sL}\le(1-\delta_\beta+\delta_\beta e^{-s})^m,
 \qquad
 \mathbf P(L<\delta_\beta m/2)\le e^{-\delta_\beta m/8}.
 \tag{MCD19}
\]
For the last inequality use exponential Markov with \(s=\log2\) and \(1-x\le e^{-x}\): the exponent is at most \(\delta_\beta m[(\log2)/2-1/2]\le-\delta_\beta m/8\).

Now condition on the entire fresh FK configuration and on the vacuum orbit. Independence of the two originally sampled laws leaves the product distribution of the toggle bits in MCD14 unchanged. Among the \(L\) isolated markers, the number
\[
 J=\sum_r I_r\mathbf1_{\{x_r\in A\}}
\]
has the same exponential lower-tail bound as a sum of independent Bernoulli variables with success probabilities at least \(a_\beta\). In particular its conditional probability of being less than \(a_\beta L/2\) is at most \(e^{-a_\beta L/8}\).

Each marker counted by \(J\) is a distinct singleton \(A\)-odd cluster, so \(N\ge J\) pointwise. Averaging over the orbit and FK configuration and using MCD19 gives
\[
 \mathbf P\left(N< b_\beta m\right)
 \le e^{-\delta_\beta m/8}+e^{-a_\beta\delta_\beta m/16}
 \le 2e^{-c_\beta m},
 \quad
 b_\beta=\frac{a_\beta\delta_\beta}{4},\quad
 c_\beta=\frac{a_\beta\delta_\beta}{16}.
 \tag{MCD20}
\]
The event and all constants are uniform in the sufficiently large finite free box. No source mass or positivity lower bound on any cluster mass was required.

## 5. Uniform random matching supplies an upper bound on the minimum

For a fixed even \(N\ge2\), a uniform random perfect matching pairs each distinct \(i,j\) with probability \(1/(N-1)\). Since the minimum of the matching costs is no larger than their average,
\[
 \mathfrak m_A
 \le\frac{2}{N-1}\sum_{i<j}a_i a_j
 =\frac{(\sum_i a_i)^2-\sum_i a_i^2}{N-1}
 \le\frac{W^2}{N-1}.
 \tag{MCD21}
\]
For \(N=2\), this is the exact identity \(\mathfrak m_A=2a_1a_2\) before its last inequality. For \(N=0\), the definition gives zero and no division is made. In all cases \(0\le\mathfrak m_A\le W^2\). The number of odd clusters is even because the disjoint cluster intersections partition the finite even set \(A\); the sum of their parities is \(|A|\) modulo two.

When \(m\ge2/b_\beta\), on the event \(N\ge b_\beta m\) one has \(N-1\ge b_\beta m/2\). Split the expectation in MCD3 using this event and MCD20:
\[
 \mathcal C_\Lambda(O;w)
 \le W^2\left(\frac{2}{b_\beta m}+2e^{-c_\beta m}\right).
 \tag{MCD22}
\]
For \(1\le m<2/b_\beta\), use the bound \(W^2\). Increasing a constant depending only on \(\beta\) in these two ranges proves
\[
 \mathcal C_\Lambda(O;w)\le\frac{C_\beta W^2}{1+m}
 \le\frac{C'_\beta W^2}{1+M(O)}
 \le\frac{C''_\beta W^2}{1+|O|^{2/3}}.
 \tag{MCD23}
\]
The second inequality uses MCD12 and the third uses MCD6. They absorb only dimension-dependent constants. This proves the finite-box bound with the required actual laws and with separately normalized probability measures.

## 6. Passage to the actual infinite free laws

Keep \(O\), the selected cycles and marker stars fixed while enlarging \(\Lambda\). For any fixed finite \(K\subset E\) and boxes containing it, set \(H_\Lambda=E_\Lambda\setminus K\). The actual vacuum marginal on \(K\) has the exact finite-box formula
\[
 \mathbf P_{E_\Lambda}^\varnothing(\eta\cap K=B)
 =\frac{t^{|B|}\langle\sigma_{\partial B}\rangle_{H_\Lambda}^{\rm f}}
 {\displaystyle\sum_{B'\subset K}t^{|B'|}
       \langle\sigma_{\partial B'}\rangle_{H_\Lambda}^{\rm f}},
 \qquad B\subset K.
 \tag{MCD24}
\]
To see this directly, sum the vacuum weight over the outside edge set \(\xi\subset H_\Lambda\) with \(\partial\xi=\partial B\). Its sum is \(Y_{H_\Lambda}\langle\sigma_{\partial B}\rangle_{H_\Lambda}^{\rm f}\), and the factor \(Y_{H_\Lambda}\) cancels in the normalized ratio. The denominator in MCD24 is at least the \(B'=\varnothing\) term, which equals one.

Fixed even spin moments in increasing free boxes converge by GKS and boundedness. There are finitely many terms in MCD24, so its probabilities converge to the actual original-vacuum marginal \(\mathsf q_K\). Their consistency for different finite \(K\)'s also follows by taking the limit of the finite marginal consistency equations. This is the same original free vacuum local law used by PM. No statement about finiteness of its edge components is needed.

The fresh free FK laws on \(H_\Lambda\) converge on every finite edge set under free exhaustion. One may use their increasing coupling: each fixed edge indicator then converges, and any fixed finite pattern has a convergent indicator. The product of the vacuum marginal on \(K(O)\) and the fresh FK marginal on the finite union of marker stars therefore converges as well. These products are justified by the independent sampling in every box and in the limiting definition.

In particular the random variable \(J\) above is a function of only those two finite local records. Its finite-box tail bound, obtained in the proof of MCD20 before the inequality \(N\ge J\), passes to the limiting product law. In the infinite fresh FK configuration, every isolated odd marker is still a distinct odd cluster, hence \(N\ge J\) still holds. The set \(A\) is finite, so there are only finitely many \(A\)-odd clusters, and their number is even even if an infinite FK cluster exists.

Thus MCD20 holds for the actual infinite product law without conditioning an infinite vacuum measure on an infinite orbit, or asserting total-variation convergence of full edge records. Its proof used conditional independent toggles only inside finite boxes and passed a fixed finite-record estimate to the limit.

For any summable \(z\), each possibly infinite cluster has well-defined nonnegative mass at most \(W\), and the total mass of its distinct odd clusters is at most \(W\). The finitely many cluster masses and their finite minimum-matching functional are measurable: connection events have finite path witnesses and masses are sums of countably many nonnegative measurable terms. MCD21 and the expectation split therefore apply directly in the limiting law to the full source. This proves MCD4 without exchanging a growing deletion set or growing Gaussian scale with the fixed-source free limit. Equivalently, PM's fixed-finite-\(K\) source-truncation passage applies; the direct local-tail argument above already pays the limit needed for this upper bound.

## 7. Consequences and the precise limitation

First fix a summable \(w\). For any sequence of finite deletion sets with \(|O_n|\to\infty\), MCD4 gives
\[
 \mathcal C(O_n;w)\longrightarrow0.
 \tag{MCD25}
\]
In particular, if \(O\) is any deterministic infinite set and \(J_n\uparrow\mathbb Z^3\) are finite windows, then \(O_n=O\cap J_n\) has increasing cardinality tending to infinity, and its actual finite-window certificate tends to zero. The source remains \(w\) throughout; its retained restriction is \(w\mathbf1_{O_n^c}\) for the relevant sample graph. The original vacuum law stays the original full-graph law, while the fresh FK law is correctly changed to each \(H_n\).

This statement concerns the direct exhaustion of the raw matching certificate. It does not rule out selecting an effective finite window or taking a supremum of justified finite-window lower bounds. It does not assert that the actual retained-endpoint loss vanishes. The finite-window covariance losses in MCD5 may remain positive while this lower certificate tends to zero.

For the unchanged full Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\), every real \(R\ge1\) obeys \(W_R\le C R^3\). Indeed the one-dimensional Gaussian sum is at most \(1+2\int_0^\infty e^{-s^2/(2R^2)}\,ds\le CR\), and the three-dimensional sum factors. Since \(V_R=V_E(w_R)>0\), MCD4–5 give the all-real-scale bound
\[
 \frac{\mathcal C(O;w_R)}{V_R}
 \le\min\left\{1,\frac{C_\beta R^6}{V_R(1+M(O))}\right\}
 \le\min\left\{1,\frac{C'_\beta R^6}{V_R(1+|O|^{2/3})}\right\}.
 \tag{MCD26}
\]
As a strictly conditional example, suppose \(V_R\ge aR^5\) and \(|O_R|\ge bR^2\) for positive constants \(a,b\) and all sufficiently large real \(R\). Then
\[
 \frac{\mathcal C(O_R;w_R)}{V_R}
 \le C_{\beta,a,b}R^{-1/3}\longrightarrow0.
 \tag{MCD27}
\]
Neither this variance-amplitude premise nor a corresponding cardinality property for an actual interlacement window has been established here. No random-interlacement asymptotic, intensity \(\alpha/R\) estimate, conditional nonempty-window law or stochastic comparison of obstacles is used in this manuscript. MCD27 is a deterministic conditional consequence of the actual Ising/FK upper bound.

The mechanism of the upper bound is specific and paid: many disjoint local cycle toggles create original-vacuum parity defects; actual fresh FK finite energy isolates a positive fraction of surviving markers; the minimum over all pairings is bounded above by the uniform random pairing cost. Numerous odd clusters can make the certificate small irrespective of whether they each carry a useful macroscopic source mass. Controlling the full covariance response therefore requires information beyond a lower bound on this unmodified minimum-matching functional, or an effective finite-window choice for which its mass can actually be proved.

## 8. Exact source scope and review boundary

The adopted PM source is peer unit 3.3.8's [parity-cluster-matching-response-batch-36.md](https://github.com/TheorySwampland/ising-model/blob/ac74e3002f425b522a0f48041e188390f34f3bf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md), fixed at commit `ac74e3002f425b522a0f48041e188390f34f3bf0`: **19,878 bytes / 524 LF**, Git blob `4e3f9737daefded8f2596191bc3c884f931dbda1`, SHA256 `8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389`. Its exact local copy is `native-comparison-source-PM36.md`. The present author previously personally read all 524 LF in two complete returned portions, LF1–265 and LF266–524. For this derivation, LF150–190, LF235–280 and LF345–410 were additionally read to check the exact matching factor, inclusion of every odd cluster, product law, finite marginal and full-source limit. These bounded re-reads are not counted as another full source audit.

PM10 defines MCD3, PM15–17 identify its actual original-vacuum/fresh-FK expectation and prove the lower comparison used in MCD5, and PM's entire fixed-finite-deletion/full-summable-source section specifies the infinite law. These statements were accepted only after reading their actual displayed proofs. Their source review or publication labels are not premises. PM's other history, path and source-law ancestors are not newly audited by this read. Other units have equal status; no hierarchy of unit labels is used to validate this source.

The new upper bound MCD4 and its proof MCD6–24 are derived here from the actual finite laws. The geometric counting, orbit factorization, sequential conditional FK bound, exponential moment calculation and uniform matching average are all displayed. GKS/free exhaustion and the ordinary finite FK edge conditional probabilities are the standard background used in the explicitly stated limits. No simulation, enumeration result, symbolic calculation or numerical experiment is mathematical evidence.

This proof does not adopt IID28, IT26, NCO, the pending OP29 manuscript or a repaired-environment theorem as an additional mathematical premise. It adds no source/current domination, pair-space Gram positivity, random-domain homogeneous Gram platform, actual interlacement response lower bound or native weighted-capacity amplitude. The sole complete independent noncontributor [MCD report](../msg/batch30-matching-certificate-decay-review.md), by `/root`, is 18,600 bytes / 135 LF, blob `373231090ab6272927ae64fd6b39048a026940d3`, SHA256 `1b8d3b0ae3dbcaf67e2e95db7745ca47a2e6ed2dd03fcc2c59fb0df8181bb8dd`, with scoped PASS and no mathematical REQUEST CHANGES. The author `/root/native_response_continuation` personally read its entire LF1–135, all Sections 1–9, and accepts every stated actual-law, retained-source, normalization, mixed-plaquette, finite-orbit, conditional-independence, local-limit, minimum-matching, conditional-scale, source-reading and unpaid-target restriction. The review is explicitly not blinded; the reviewer received the question, scope checks and developing outline, but supplied no formation proof or candidate edit. Only the first and final status paragraphs were changed after that review; reversing their exact stored old/new replacements recovers the initial 22,511-byte / 288-LF mathematical freeze, blob `b0f6b97ae9723bcc3c5920208a81fdf66f039a2d`, byte for byte. Author reception and subsequent navigation or publication integration add no independent vote; the original fixed-pure-power, all-real-mesh non-subsequence field and Schwartz-moment limit, non-Gaussianity, complete scalar OS including clustering, smooth separated kernels and full finite-image Möbius/SCT covariance remain **OPEN**.
