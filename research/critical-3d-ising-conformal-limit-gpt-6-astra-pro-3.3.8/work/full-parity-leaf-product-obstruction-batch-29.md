# Full parity expansion with the actual normalizer: the leaf-product obstruction

Unit **Ising 3.3.8**, batch 29. Date: 2026-10-12 UTC.
Author: **/root/linear_response**. Complete nonauthor review is pending.

**Result.** All positive terms of a restored edge block's cluster-color
expansion can be used with its actual current-stage normalizer.
For every nonempty odd-degree vertex set, isolate any one eligible
retained leaf, use the current exterior law, and apply FKG to the
resulting source-mass/parity product. The entire resulting certificate,
maximized over all block shapes, sizes, packings and restoration orders,
still satisfies the original-history bound
\[
 0\le E_\nu\mathfrak L_{K_H}(w)
 \le\min\{V,(12c_0/t)F_*^2\}.
 \tag{LP1}
\]
The original variance-one Gaussian specialization is \(O(N^{-1})\)
for every real \(N\ge4\). This includes the coarse-normalizer,
two-endpoint certificates of [AP28](arbitrary-block-packing-obstruction-batch-28.md).
The upper bound is on a precise lower certificate. It does not bound
the true outside response from above. The source mass before FKG
factorization, and the full covariance, remain distinct quantities.

## 1. The original response and the current exterior

First work on a finite free nearest-neighbor graph of the cubic lattice,
keeping all vertices after deletion. The homogeneous coupling is
\(\beta>0\), with
\[
 t=\tanh\beta,\quad p=1-e^{-2\beta}=\frac{2t}{1+t},\quad
 c_0=2t(1-t)(1-p)^4.
 \tag{LP2}
\]
The infinite statements concern exactly the original critical free
state and free finite-deletion states. Fix \(w\ge0\), not identically
zero, before sampling; in infinite volume \(\sum_xw_x=W<\infty\).
Write \(\varphi_J\) for free \(q=2\) FK on graph \(J\), and set
\[
 G_J(x,y)=\varphi_J(x\leftrightarrow y),\quad
 F_J(z)=\sum_xw_xG_J(z,x),\quad
 F(z)=F_E(z),\quad F_*=\sup_zF(z)\le W,\quad
 V=\sum_{x,y}w_xw_yG_E(x,y)>0.
 \tag{LP3}
\]
For finite \(K\subset E\), the same retained target is used throughout:
\[
 S^K(\omega)=\sum_{x,y}w_xw_y
 1_{\{x\leftrightarrow y\text{ through }\omega\cap(E\setminus K)\}},
 \quad
 R_K=E_{\varphi_E}S^K-E_{\varphi_{E\setminus K}}S^K,\quad
 0\le R_K\le V.
 \tag{LP4}
\]
The upper law is the original full law; the lower one is the fresh
deleted law. Earlier restorations do not alter the observable.

For any finite even vertex set \(A\), let \(I_A(\omega)\) be one
if every open cluster contains an even number of members of \(A\).
Define
\[
 \Psi_J(A)=E_{\varphi_J}I_A,\qquad
 I_\varnothing=1,\quad\Psi_J(\varnothing)=1,\quad
 \Psi_J(\{a,b\})=G_J(a,b)\quad(a\ne b).
 \tag{LP5}
\]
The indicator is increasing: merging clusters preserves the condition
whenever it already holds. This gives graph monotonicity for every
\(\Psi_J(A)\), without reducing a many-vertex event to a two-point event.

Consider a current graph \(E\setminus K\subset J\subset E\).
For a vertex \(a\) and retained \(f=\{a,z\}\in E\setminus K\), put
\[
 L_{J,a}=J\setminus\operatorname{star}_E(a),\qquad
 H_{K,a}=E\setminus(K\cup\operatorname{star}_E(a)).
 \tag{LP6}
\]
The vertex \(a\) is isolated in both graphs and \(H_{K,a}\subset L_{J,a}\).
In an exterior configuration define
\[
 M_{K,a,z}=\sum_{x\ne a}w_x
 1_{\{z\leftrightarrow x\text{ through }\omega\cap H_{K,a}\}},
 \qquad
 \widehat F_{K,J,a}(z)=E_{\varphi_{L_{J,a}}}M_{K,a,z}.
 \tag{LP7}
\]
This field uses the actual current exterior law, while its paths
ignore all of \(K\). The graph of allowed paths is fixed; its law can
be affected by previously restored edges. Monotone graph coupling
and containment in full-graph connections give
\[
 F_{H_{K,a}}(z)\le\widehat F_{K,J,a}(z)
 \le F_E(z)\le F_*.
 \tag{LP8}
\]
For nonempty even \(A\) define
\[
 m_{K,J}(A)=
 \max_{\substack{a\in A\\\{a,z\}\in E\setminus K}}
 w_a\widehat F_{K,J,a}(z)
             \Psi_{L_{J,a}}(A\mathbin{\triangle}\{a,z\}).
 \tag{LP9}
\]
An empty maximum is zero, and set \(m_{K,J}(\varnothing)=0\).
Every maximum is finite. The symmetric difference removes \(a\)
and toggles \(z\); thus it is even and does not contain the isolated
\(a\). If \(A=\{a,z\}\), it is empty and LP5 applies.

## 2. All parity terms give a paid leaf-product lower certificate

Let a nonempty block \(B\subset K\) still be absent from \(J\).
Writing \(\partial C\) for the odd-degree vertices of a subset
\(C\subset B\), the exact density on old \(J\)-edge coordinates is
\[
 \frac{D_B}{Z_{J,B}},\qquad
 D_B=\sum_{C\subset B}t^{|C|}I_{\partial C},\qquad
 Z_{J,B}=E_{\varphi_J}D_B
        =\sum_{C\subset B}t^{|C|}\Psi_J(\partial C).
 \tag{LP10}
\]
Indeed give each \(J\)-open cluster an independent fair sign and
expand the product of \(1+t\epsilon_{C(u)}\epsilon_{C(v)}\)
over the new edges. A sign average is exactly \(I_{\partial C}\).
The common Edwards--Sokal factors \(1-p/2\) cancel. In particular
\(1\le Z_{J,B}\le(1+t)^{|B|}\), but LP10 keeps the actual normalizer.
With the same \(S^K\), the exact block increment is
\[
 \Delta_B=
 \frac1{Z_{J,B}}\sum_{C\subset B}t^{|C|}
       \operatorname{Cov}_{\varphi_J}(S^K,I_{\partial C}).
 \tag{LP11}
\]
All the covariances are nonnegative by FK association. A subset
with empty boundary has \(I_{\partial C}=1\) and covariance zero,
including nonempty cyclic subsets. Every other boundary has positive
even cardinality; no restriction to two vertices is made.

Fix such a \(C\) and write \(A=\partial C\ne\varnothing\).
If LP9 has no eligible leaf, its zero lower bound follows from
association. Otherwise choose an eligible pair \(a,z\).
As \(a\) has odd \(C\)-degree,
at least one \(B\)-edge at \(a\) is absent from \(J\).
Close every other currently present edge at \(a\), except \(f=\{a,z\}\).
There are at most four. The actual current-law probability of these
closures is at least \((1-p)^4\).

The conditional-covariance inequality used here has all its signs
paid. Fixed-edge-pattern FK laws are associated. Increasing the pattern
coarsens the imposed boundary partition and stochastically increases
the other bits, as follows by a common-uniform heat-bath coupling.
The conditional expectations of increasing observables are increasing
functions of the pattern, whose marginal is associated. Thus both
terms of total covariance are nonnegative, and any selected conditional
covariance can be retained with its actual pattern probability.
This is the BH26 conditional estimate, also restated in AP28.

Under the closures, \(a\) is a leaf. Its bit \(Z=\omega_f\) is
Bernoulli\((t)\), independent of the exterior law
\(\varphi_L\), \(L=L_{J,a}\). Put
\[
 J_A=I_{A\mathbin{\triangle}\{a,z\}}\text{ on the exterior}.
 \qquad\text{Then}\qquad I_A=ZJ_A.
 \tag{LP12}
\]
If \(Z=0\), the isolated cluster \(\{a\}\) contains one mark from
\(A\), so \(I_A=0\). If \(Z=1\), the mark at \(a\) is transferred
to the exterior cluster containing \(z\). Adding a mark there
modulo two is precisely the displayed symmetric difference.
This also proves the formula when \(z\in A\), including the
empty resulting set. All the other clusters retain their parities.

Let \(S_{\rm ext}^K\) be the retained quadratic target with both
indices different from \(a\), and abbreviate \(M=M_{K,a,z}\).
Since a leaf gives no new path between exterior vertices,
\[
 S^K=S_{\rm ext}^K+w_a^2+2w_aZM.
 \tag{LP13}
\]
\(S_{\rm ext}^K,M,J_A\) are all increasing exterior observables.
Using the independent \(Z\) and then FKG gives
\[
 \begin{split}
 \operatorname{Cov}(S^K,I_A\mid\text{closures})
 &=t\operatorname{Cov}_{\varphi_L}(S_{\rm ext}^K,J_A)\\
 &\quad+2w_a\{t(1-t)E_{\varphi_L}(MJ_A)
                  +t^2\operatorname{Cov}_{\varphi_L}(M,J_A)\}\\
 &\ge2w_at(1-t)E_{\varphi_L}(MJ_A)\\
 &\ge2w_at(1-t)\widehat F_{K,J,a}(z)
                        \Psi_L(A\mathbin{\triangle}\{a,z\}).
 \end{split}
 \tag{LP14}
\]
Paying the closures and maximizing the leaf for each subset proves
\[
 \operatorname{Cov}_{\varphi_J}(S^K,I_{\partial C})
       \ge c_0m_{K,J}(\partial C),\qquad
 \Delta_B\ge
 \mathcal L_{K,J}(B):=
 \frac{c_0}{Z_{J,B}}
 \sum_{\substack{C\subset B\\\partial C\ne\varnothing}}
                  t^{|C|}m_{K,J}(\partial C).
 \tag{LP15}
\]
Each term is a numerical inequality in the same current law.
Different chosen closure events need not occur simultaneously.
Unlike a frozen all-deleted cavity, LP15 keeps the potentially
larger current-stage field and parity probability.

## 3. The actual normalizer pays the entire positive expansion

The same parity transfer has a second use. The graph \(L_{J,a}+f\)
is contained in \(J\), and \(a\) is a leaf in that smaller graph.
Its free FK law has exactly the independent leaf bit used above.
Graph monotonicity for \(I_A\) therefore gives
\[
 \Psi_J(A)\ge\Psi_{L_{J,a}+f}(A)
     =t\,\Psi_{L_{J,a}}(A\mathbin{\triangle}\{a,z\}).
 \tag{LP16}
\]
There is no closure probability in LP16: this is a comparison of
two free graph laws, not a conditional expectation identity in
the original current law. The closure cost in LP15 remains paid.

Let \(V(B)\) be the endpoints of the edges in \(B\), and put
\(\eta_w(B)=\max_{v\in V(B)}w_v\). Every \(a\in\partial C\)
lies in \(V(B)\). Combining LP8 and LP16 gives, for each nonempty
boundary and its maximizing leaf,
\[
 m_{K,J}(\partial C)
 \le \frac{F_*}{t}\,\eta_w(B)\,\Psi_J(\partial C).
 \tag{LP17}
\]
If the maximum is zero the inequality is immediate. Substitution
in the exact normalizer in LP10 yields
\[
 \begin{split}
 \mathcal L_{K,J}(B)
 &\le \frac{c_0F_*}{t}\,\eta_w(B)
       \frac{\sum_{\partial C\ne\varnothing}
                    t^{|C|}\Psi_J(\partial C)}{Z_{J,B}}\\
 &=\frac{c_0F_*}{t}\,\eta_w(B)
       \left(1-\frac{\sum_{\partial C=\varnothing}
                              t^{|C|}}{Z_{J,B}}\right)
 \le\frac{c_0F_*}{t}\,\eta_w(B).
 \end{split}
 \tag{LP18}
\]
Both sums are over subsets of \(B\). Empty-boundary terms in the
denominator are retained with their exact weight. No factor
\((1+t)^{|B|}/Z_{J,B}\), path-counting estimate, bound on \(|B|\)
or numerical restriction on \(\beta\) is needed.

An ordered partition \(\mathbf B=(B_1,\ldots,B_s)\) of \(K\)
consists of disjoint nonempty edge blocks covering \(K\).
Set \(J_{i-1}=(E\setminus K)\cup\bigcup_{j<i}B_j\) and define
\[
 \mathcal L_K(\mathbf B)=
       \sum_i\mathcal L_{K,J_{i-1}}(B_i),\qquad
 \mathfrak L_K=\max_{\mathbf B}\mathcal L_K(\mathbf B).
 \tag{LP19}
\]
For \(K=\varnothing\) the empty partition has value zero.
Otherwise there are finitely many ordered partitions. They
include all restoration orders. Any selected partial packing
can be completed by restoring the remaining edges singly;
its nonnegative partial certificate is bounded by this maximum.
The same-target telescope and LP15 give
\[
 0\le\mathfrak L_K\le R_K\le V.
 \tag{LP20}
\]

For each block choose a vertex attaining \(\eta_w(B_i)\)
and one incident edge \(e_i\in B_i\). Distinct blocks yield
distinct chosen edges, even when they share vertices. Thus
\[
 \sum_i\eta_w(B_i)
 \le\sum_i\sum_{v\in e_i}w_v
 \le\sum_{\{u,v\}\in K}(w_u+w_v),\qquad
 \mathfrak L_K\le
 \min\left\{V,\frac{c_0F_*}{t}
                     \sum_{\{u,v\}\in K}(w_u+w_v)\right\}.
 \tag{LP21}
\]
This holds before taking any maximum or history expectation.
The dependence of the actual normalizer and current exterior
on earlier blocks does not change the bound.

For comparison with AP28, graph monotonicity in LP8 and LP5 gives
\[
 m_{K,J}(A)\ge
 \max_{\substack{a\in A\\\{a,z\}\in E\setminus K}}
 w_aF_{H_{K,a}}(z)\Psi_{H_{K,a}}(A\mathbin{\triangle}\{a,z\}).
 \tag{LP22}
\]
For \(A=\{a,b\}\), the right-hand candidates are exactly the
true-cavity pair terms in AP5, including \(z=b\).
Together with \(Z_{J,B}\le(1+t)^{|B|}\), this shows that the
new certificate contains each AP two-endpoint block certificate.
Completing any AP packing to an ordered partition proves
\(\mathfrak C_K\le\mathfrak L_K\) pointwise. This comparison
uses the displayed definitions, not a premise that the complete
true block covariance has already been estimated from above.

## 4. Original histories, Gaussian consequence and infinite passage

Use exactly the original ordered source-pair/history probability,
with all zero queries in \(K_h\), each edge queried at most once,
and the actual empty history \(K_h=V_h=\varnothing\) for a
diagonal pair:
\[
 \nu(x,y,h)=\frac{w_xw_yG_E(x,y)}{V}\pi_{x\to y}(h),\qquad
 \nu(a\in V_H)\le F(a)^2/V.
 \tag{LP23}
\]
The kernel is the deterministic-neighbor-order parity trail,
proper for each fixed pair by the unconditional HC completion
input used in BH26. The hit inequality is the original SP/HS
switching inequality reproduced in BH6--BH8, before optional
M0 field hypotheses. Its infinite passage first restricts to
completion in at most a fixed number of queries, passes those
finite cylinders to the free limit, then uses proper completion.

Assigning an actual query edge to its active endpoint gives
at most six edges at each genuinely visited \(a\). The other
endpoint of a zero query need not be visited. Hence
\[
 \begin{split}
 \sum_{\{u,v\}\in K_h}(w_u+w_v)
 &\le\sum_{a\in V_h}\left(6w_a+
                              \sum_{|d|_1=1}w_{a+d}\right),\\
 E_\nu\!\left[F_*\sum_{\{u,v\}\in K_H}(w_u+w_v)\right]
 &\le12F_*^2.
 \end{split}
 \tag{LP24}
\]
To see the last step explicitly, insert LP23 and use
\(F(a)^2\le F_*F(a)\). For each fixed shift \(d\),
\(\sum_aw_{a+d}F(a)=E(X_dX)\le V\), where
\(X_d=\sum_aw_{a+d}\sigma_a\) and \(X=\sum_aw_a\sigma_a\);
translation invariance gives both variances \(V\).
There is a coefficient six at shift zero and six unit neighbor
coefficients. Nonnegative sums and \(w\in\ell^1\) justify every
interchange. LP21 and LP24 prove LP1 without a query-count moment.
History-dependent maximization or randomization of partitions
does not alter the original law or its denominator.
The vertex selected in LP21 need not have been visited;
LP24 pays both endpoints through the actual active-endpoint map.

For the same Gaussian family as PB25--PB31,
\[
 g_N(x)=e^{-|x|^2/N^2},\quad
 A_N^2=G_E(g_N,g_N),\quad w_N=g_N/A_N,\quad
 V_N=1,\quad n_{{\rm eff},N}=F_{*,N}^{-2}\ge c_{\rm eff}N
 \quad(N\ge4\text{ real}).
 \tag{LP25}
\]
Only that previously paid full-spectrum/Poisson input is used.
At each real scale, LP1 and Markov's inequality yield, for every
\(\epsilon>0\),
\[
 E_{\nu_N}\mathfrak L_{K_H}(w_N)
 \le\frac{12c_0}{t\,n_{{\rm eff},N}}
 \le\frac{12c_0}{t c_{\rm eff}N}\longrightarrow0,\qquad
 \nu_N\{\mathfrak L_{K_H}(w_N)\ge\epsilon\}
 \le\frac{12c_0}{t\epsilon c_{\rm eff}N}.
 \tag{LP26}
\]
There is no restriction on growth of block lengths or parity
set sizes and no new estimate of the value of \(\beta_c\).

For completeness, all graph inequalities were proved first in
finite volume. Fix finite \(K\), a finite source and a proposed
ordered partition. Increasing free FK boxes can be coupled
monotonically. For a finite even set \(A\), \(I_A=1\) has a
finite witness: pair its marked vertices inside each cluster
and select finitely many connecting paths. This proves convergence
of every parity indicator used above. Retained connections have
the same witness property with \(K\) omitted.
The finitely many products and sums in \(D_B,Z_{J,B}\) pass;
the denominators stay at least one. The fixed closures have a
positive probability lower bound, so their conditional
expectations pass by probability ratios.

Next restore the summable source. A removed tail of mass
\(\epsilon\) changes a quadratic target by at most \(2W\epsilon\)
and every field in LP7 by at most \(\epsilon\). At fixed \(K\)
the number of blocks, subsets, eligible leaves and ordered
partitions is finite, so sums and maxima pass without a uniform
count estimate. Now average under the already proper infinite
law LP23; its \(K_H\) is finite. LP20 supplies integrability,
and LP24 supplies the sharper bound. Finally let \(N\) vary.
No bound on \(W_N\) uniform in \(N\) is assumed.

## 5. What remains outside the theorem

Every nonempty parity term is covered, with the actual current
normalizer and the current exterior product in LP14. Nevertheless,
the certificate uses the particular last step
\[
 E_{\varphi_L}(MJ_A)
 \ \ge\ E_{\varphi_L}M\ E_{\varphi_L}J_A .
\]
The theorem bounds the sum of the products on the right.
It does not give the corresponding upper bound for the left,
where the source mass is correlated with the collective parity
event. The other nonnegative covariance terms in LP14, the
parts outside the chosen closure event, and the full block
increment are also not bounded above by LP18 or LP21.

Thus changing only the block size, expanding more parity terms,
using the exact normalizer or optimizing the restoration order
cannot produce a macroscopic lower mass through the stated
leaf-product construction. Genuine collective source-mass
correlations remain a separate route. In particular
\(\mathfrak L_K\le R_K\) cannot be reversed, and LP26 does not
imply that the true response vanishes. Positive finite-K response
and the OF/CF decaying floors remain compatible. The original
full non-Gaussian conformal scaling limit remains open.

## 6. Sources and authorship

| Source | Exact scope |
|---|---|
| [BH26 main](local-block-response-and-history-obstruction-batch-26.md), 850 LF, SHA256 d538f898317cc54472921c2b8c25bbeb92e7e5d2778a4cb0c96b28dc7ec0f00e, blob 1e92ba47792b17605cb6ee604724d86c54f0ef52 | The author previously read the full frozen main, and freshly covered LF30--240 and LF345--575 while preparing AP28. Original law, actual hit, shifted covariance, block density, conditional covariance signs and fixed-K passage are the adopted predecessors. |
| [BH26 full nonauthor review](../msg/review-local-block-history-obstruction-batch-26.md), 321 LF, SHA256 e1544d3d3f45e862e367bde04b2ff97e4e40f7afee123071a7b5007d52355fc7, blob c7e488f93b38de090dafabfdb29b11a714a2db4f | Root / Lacia reviewed the whole BH argument with PASS and zero mandatory changes; the author actually read and accepted the complete review before AP28/LP29. This is source reception, not a new review vote. |
| [AP28 main](arbitrary-block-packing-obstruction-batch-28.md), 430 LF, SHA256 cfd4733c1575b782b5ba6fbb9fe00203ff363c7fe3ad8fff0e8d766aabc4b9de, blob 10c0e88934f1ec65fb82b7ee9b2f6187226c3ae4 | The author wrote and completely read the final frozen main. Its explicitly delimited coarse-normalizer two-endpoint family prompted this new extension and is compared by definitions in LP22. AP's independent review was pending when the LP candidate was formed; no future review outcome is used as a premise. |
| [PB18 main](pinned-prefix-budget-batch-18.md), 746 LF, SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406, blob 90601621a72a9435522d2fb255ba101c73c89f33 | Previously completely read; LF410--605 freshly covered in B26. PB25--PB31 alone supply the original Gaussian normalization and the all-real effective-size bound. No new primary infrared or temperature theorem is adopted. |

SP/HS/HC source identities and reader scopes remain as recorded in
BH26 and its full review. No old scratch freeze is silently equated
with a current published source. Other-unit numbering gives no
priority, and no exhaustive novelty claim is made.

The author independently formed the exact-normalizer comparison,
the parity transfer for all even \(A\), and the current-exterior
extension after freezing AP28. Root selected batch 29 and required
the full parity, law, normalization and limit scope; root supplied
no new mathematical step or repair. Complete actual formation,
self-read and later review reception are recorded separately.
All new mathematics is hand derivation; no mathematical program
or old diagnostic rerun was used.
