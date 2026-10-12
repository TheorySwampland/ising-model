# Source insertion bounds for the complete isolated-leaf source contribution

Unit **Ising 3.3.8**, batch 31. Date: 2026-10-12 UTC.
Author: **/root/linear_response**. Complete nonauthor review is pending.

**Result.** A source-insertion identity controls the joint
source-mass/parity expectation left outside [LP29](full-parity-leaf-product-obstruction-batch-29.md).
More precisely, retain the entire contribution carrying the isolated
vertex's source weight \(w_a\) in its conditional covariance, with
the actual closure probability, the actual block normalizer, all
nonempty parity terms and all block/order choices. The maximum
\(\mathfrak U_K\) defined below satisfies
\[
 0\le\mathfrak L_K\le\mathfrak U_K\le R_K,\qquad
 E_\nu\mathfrak U_{K_H}(w)
       \le\min\{V,24tF_*^2\}.
 \tag{LM1}
\]
For the original variance-one Gaussian family the last bound is
\(O(N^{-1})\) for every real \(N\ge4\).

This controls a larger concrete contribution than the products in
LP29, by a new argument. It gives no upper bound on the remaining
exterior covariance, the full block increment or the true response.
The original non-Gaussian conformal scaling-limit problem remains open.

## 1. Same target, current graphs and exact parity expansion

Begin on a finite free nearest-neighbor graph of the cubic lattice;
all vertices remain after edge deletion. The homogeneous coupling
is \(\beta>0\), and
\[
 t=\tanh\beta,\qquad p=1-e^{-2\beta}=\frac{2t}{1+t},\qquad
 c_0=2t(1-t)(1-p)^4.
 \tag{LM2}
\]
Infinite statements use exactly the prescribed critical free state
and its free finite-deletion states. The source \(w\ge0\) is fixed
before sampling, nonzero, and in infinite volume has
\(W=\sum_xw_x<\infty\). For free \(q=2\) FK on \(J\), write
\[
 G_J(x,y)=\varphi_J(x\leftrightarrow y),\quad
 F_J(a)=\sum_xw_xG_J(a,x),\quad
 F=F_E,\quad F_*=\sup_aF(a)\le W,\quad
 V=\sum_aw_aF(a)>0.
 \tag{LM3}
\]
For finite \(K\subset E\), keep the observable and response
\[
 S^K(\omega)=\sum_{x,y}w_xw_y
 1_{\{x\leftrightarrow y\text{ in }\omega\cap(E\setminus K)\}},
 \qquad
 R_K=E_{\varphi_E}S^K-E_{\varphi_{E\setminus K}}S^K,\quad
 0\le R_K\le V.
 \tag{LM4}
\]
The upper law is the original full law, the lower law is the fresh
deleted law, and every restoration continues to ignore all of \(K\)
in \(S^K\).

For a finite even vertex set \(A\), let \(I_A\) indicate that every
open cluster contains an even number of marked vertices from \(A\).
Put \(\Psi_J(A)=E_{\varphi_J}I_A\). In particular
\(\Psi_J(\varnothing)=1\), and
\(\Psi_J(\{a,x\})=G_J(a,x)\) when \(a\ne x\).
Every \(I_A\) is increasing, since merging clusters preserves
the even-count condition whenever it holds.

Let \(E\setminus K\subset J\subset E\) be the current graph,
and let a nonempty \(B\subset K\) be absent from \(J\). Write
\(\partial C\) for the odd-degree vertex set of \(C\subset B\).
The current block density and increment are exactly
\[
 \begin{split}
 D_B&=\sum_{C\subset B}t^{|C|}I_{\partial C},&
 Z_{J,B}&=E_{\varphi_J}D_B
       =\sum_{C\subset B}t^{|C|}\Psi_J(\partial C),\\
 \frac{d(\varphi_{J+B}|_J)}{d\varphi_J}
   &=\frac{D_B}{Z_{J,B}},&
 \Delta_B&=\frac1{Z_{J,B}}\sum_{C\subset B}t^{|C|}
                   \operatorname{Cov}_{\varphi_J}(S^K,I_{\partial C}).
 \end{split}
 \tag{LM5}
\]
This follows by coloring current clusters with independent fair signs
and expanding \(\prod_{e=\{u,v\}\in B}(1+t\sigma_u\sigma_v)\).
Common Edwards--Sokal factors \(1-p/2\) cancel. Thus
\(1\le Z_{J,B}\le(1+t)^{|B|}\); the actual \(Z_{J,B}\) is used below.
All covariances are nonnegative by association. Empty-boundary
subsets, including cycles, have constant indicator and covariance zero.

## 2. The entire source contribution under an actual leaf event

For \(a\in A=\partial C\ne\varnothing\), choose a retained edge
\(f=\{a,z\}\in E\setminus K\). Define
\[
 \begin{split}
 L_{J,a}&=J\setminus\operatorname{star}_E(a),&
 H_{K,a}&=E\setminus(K\cup\operatorname{star}_E(a)),\\
 Q_{J,a,z}&=\{\omega_e=0:
       e\in(J\cap\operatorname{star}_E(a))\setminus\{f\}\},&
 q_{J,a,z}&=\varphi_J(Q_{J,a,z}).
 \end{split}
 \tag{LM6}
\]
Because \(a\) has odd \(C\)-degree, some incident \(B\)-edge is
missing from \(J\). Hence \(Q_{J,a,z}\) closes at most four edges,
and its actual probability obeys
\[
 (1-p)^4\le q_{J,a,z}\le1.
 \tag{LM7}
\]
The event includes any earlier restored edges still incident to \(a\).
We use its actual probability, not just the displayed lower bound.

Write \(L=L_{J,a}\). On its exterior law define
\[
 M_{K,a,z}=\sum_{x\ne a}w_x
   1_{\{z\leftrightarrow x\text{ in }\omega\cap H_{K,a}\}},
 \qquad
 J_{A,a,z}=I_{A\mathbin{\triangle}\{a,z\}}\text{ on }L .
 \tag{LM8}
\]
The source mass uses only edges outside all of \(K\), though
the law is the actual current exterior \(\varphi_L\).
The parity indicator can use all of \(L\), including earlier
restorations. Since \(a\ne z\) and \(a\in A\), the symmetric
difference removes \(a\), toggles \(z\) and remains even.

Under \(Q_{J,a,z}\), \(a\) is a leaf. Its bit \(Z=\omega_f\)
is Bernoulli\((t)\), independent of the exterior \(\varphi_L\).
The open/closed weight ratio is
\(p/[2(1-p)]=t/(1-t)\). With \(M=M_{K,a,z}\) and
\(J_A=J_{A,a,z}\), the exact identities are
\[
 I_A=ZJ_A,\qquad
 S^K=S_{\rm ext}^K+w_a^2+2w_aZM.
 \tag{LM9}
\]
Here \(S_{\rm ext}^K\) has both source indices different from \(a\).
For the first identity, a closed leaf leaves a marked singleton;
an open leaf moves its mark to the exterior cluster of \(z\).
This also handles \(z\in A\), when its existing mark cancels.
For the second, a leaf creates no new path between exterior vertices.

All three exterior observables are increasing. Expanding gives
\[
 \begin{split}
 \operatorname{Cov}(S^K,I_A\mid Q_{J,a,z})
 &=t\operatorname{Cov}_{\varphi_L}(S_{\rm ext}^K,J_A)\\
 &\quad+2w_a\left[tE_{\varphi_L}(MJ_A)
             -t^2(E_{\varphi_L}M)(E_{\varphi_L}J_A)\right].
 \end{split}
 \tag{LM10}
\]
The expression in square brackets equals
\(t(1-t)E(MJ_A)+t^2\operatorname{Cov}(M,J_A)\), so is
nonnegative. Define the actual source contribution
\[
 \Lambda_{K,J,a,z}(A)=
 2q_{J,a,z}w_a
 \left[tE_{\varphi_{L_{J,a}}}(M_{K,a,z}J_{A,a,z})
 -t^2(E_{\varphi_{L_{J,a}}}M_{K,a,z})
       (E_{\varphi_{L_{J,a}}}J_{A,a,z})\right],
 \tag{LM11}
\]
and let \(\alpha_{K,J}(A)\) be the maximum over the eligible
\(a\in A,z\), with an empty maximum zero.
Put \(\alpha_{K,J}(\varnothing)=0\).

The selected-pattern covariance inequality is the one proved in
BH26. Its signs are as follows: each fixed-pattern FK law is
associated; increasing the pattern gives a stochastically larger
remaining law by a common-uniform heat-bath coupling; hence
conditional means of increasing observables increase with the
pattern. The pattern marginal is itself associated. Both terms
in total covariance are therefore nonnegative. Keeping the
chosen pattern with its actual probability and dropping only the
first nonnegative term of LM10 gives
\[
 0\le\alpha_{K,J}(\partial C)
 \le\operatorname{Cov}_{\varphi_J}(S^K,I_{\partial C}).
 \tag{LM12}
\]
If there is no eligible leaf, this follows directly from association.
There is no requirement that the optimal closure events for
different subsets \(C\) occur together.

## 3. Transfer the mass mark, then sum by source insertion

Fix a nonempty even \(A\), an \(a\in A\) and an eligible \(z\).
For every \(x\ne a\), the following pointwise inclusion on \(L=L_{J,a}\)
holds:
\[
 1_{\{z\leftrightarrow x\text{ in }\omega\cap H_{K,a}\}}\,
 I_{A\mathbin{\triangle}\{a,z\}}
 \le I_{A\mathbin{\triangle}\{a,x\}}.
 \tag{LM13}
\]
When \(x=z\), the indicators on the two sides have the same
parity set and the connection is automatic. When \(x\ne z\),
the retained connection puts \(x,z\) in the same \(L\)-cluster.
Toggling both marks there changes its count by an even number
and does not change any other cluster's parity. Thus the
even-count event on the left implies the one on the right.
This includes cases where \(x\) or \(z\) was already in \(A\).
The isolated \(a\) is absent from both resulting parity sets.

Summing LM13 with the original nonnegative source gives
\[
 E_{\varphi_{L_{J,a}}}(M_{K,a,z}J_{A,a,z})
 \le T_{J,a}(A):=
     \sum_{x\ne a}w_x\Psi_{L_{J,a}}(A\mathbin{\triangle}\{a,x\}).
 \tag{LM14}
\]
The right side does not depend on \(z\). Using \(q\le1\) in
LM11 and discarding its subtracted nonnegative product, then
bounding a maximum by the sum over its possible endpoints, yields
\[
 0\le\alpha_{K,J}(A)
 \le2t\max_{a\in A}w_aT_{J,a}(A)
 \le2t\sum_{a\in A}w_aT_{J,a}(A).
 \tag{LM15}
\]
There is no factor counting the retained-neighbor choices,
because LM14 removed their dependence before the maximum.

Here is the exact finite source-insertion identity used to sum
the last expression. For \(a\ne x\) and any graph \(L\) disjoint
from \(B\),
\[
 \sum_{C\subset B}t^{|C|}
           \Psi_L(\partial C\mathbin{\triangle}\{a,x\})
     =Z_{L,B}\,G_{L+B}(a,x).
 \tag{LM16}
\]
Indeed the free Ising spin law on \(L+B\) is obtained from the
one on \(L\) by multiplying by
\(\prod_{e=\{u,v\}\in B}(1+t\sigma_u\sigma_v)\) and dividing
by \(Z_{L,B}\). Insert \(\sigma_a\sigma_x\) and expand.
Powers of each spin reduce modulo two, giving the displayed
symmetric difference. Fair FK cluster colors identify the
old spin moment with \(\Psi_L\) and the new two-point moment
with \(G_{L+B}\). The cosh factors cancel. No history law is
changed by this auxiliary finite-graph identity.

Apply LM16 with \(L=L_{J,a}\). It has \(a\) isolated.
If \(a\notin\partial C\) and \(x\ne a\), then the parity set
\(\partial C\triangle\{a,x\}\) contains the marked singleton \(a\),
so that term is zero. Consequently, with
\[
 \mathcal U_{K,J}(B)=
 \frac1{Z_{J,B}}
 \sum_{\substack{C\subset B\\\partial C\ne\varnothing}}
            t^{|C|}\alpha_{K,J}(\partial C),
 \tag{LM17}
\]
interchanging finite nonnegative sums in LM15 and using LM16 gives
\[
 \mathcal U_{K,J}(B)
 \le2t\sum_{a\in V(B)}w_a
       \frac{Z_{L_{J,a},B}}{Z_{J,B}}
       \sum_{x\ne a}w_xG_{L_{J,a}+B}(a,x).
 \tag{LM18}
\]
\(V(B)\) denotes the vertices incident to \(B\). The restricted
sum over \(C\) with \(a\in\partial C\) was exactly extended
by zeros, not by changing an odd/even source multiplicity.

The two comparisons in LM18 are in the correct current graphs.
Since \(L_{J,a}\subset J\), monotonicity of every parity indicator
gives \(Z_{L_{J,a},B}\le Z_{J,B}\) term by term in its expansion.
Since \(B\) was absent from \(J\),
\(L_{J,a}+B\subset J+B\subset E\), whence
\(G_{L_{J,a}+B}(a,x)\le G_E(a,x)\).
Therefore
\[
 \mathcal U_{K,J}(B)
 \le2t\sum_{a\in V(B)}w_a\bigl(F(a)-w_a\bigr).
 \tag{LM19}
\]
The subtraction is exact because \(G_E(a,a)=1\).
The index \(x=a\) was excluded throughout LM13--LM18;
there was no use of a set \(\{a,a\}\) to represent two
canceling spin insertions. The case \(x=z\) was separately
paid in LM13.

## 4. All block choices and comparison with the product certificate

For an ordered partition \(\mathbf B=(B_1,\ldots,B_s)\) of
finite \(K\), let \(J_{i-1}=(E\setminus K)\cup\bigcup_{j<i}B_j\).
Define
\[
 \mathcal U_K(\mathbf B)=\sum_i\mathcal U_{K,J_{i-1}}(B_i),
 \qquad
 \mathfrak U_K=\max_{\mathbf B}\mathcal U_K(\mathbf B).
 \tag{LM20}
\]
The empty partition is used for \(K=\varnothing\).
Otherwise there are finitely many ordered partitions. Blocks
have arbitrary sizes and shapes and can share vertices.
Every partial packing, with any restoration order, can be
completed by restoring other edges singly. Its nonnegative
partial sum is bounded by the displayed maximum.
LM5 and LM12 telescope with the same \(S^K\), giving
\[
 0\le\mathfrak U_K\le R_K\le V.
 \tag{LM21}
\]

Let \(h_w(a)=w_a(F(a)-w_a)\ge0\). Within each block every
vertex has at least one incident block edge, so
\[
 \sum_i\sum_{a\in V(B_i)}h_w(a)
 \le\sum_i\sum_{\{u,v\}\in B_i}(h_w(u)+h_w(v))
 =\sum_{\{u,v\}\in K}(h_w(u)+h_w(v)).
 \tag{LM22}
\]
The equality uses edge disjointness only. Thus, uniformly
over all ordered partitions and their maximum,
\[
 \mathfrak U_K
 \le\min\left\{V,\,
     2t\sum_{\{u,v\}\in K}
       [w_u(F(u)-w_u)+w_v(F(v)-w_v)]\right\}
 \le\min\left\{V,\,2tF_*
                  \sum_{\{u,v\}\in K}(w_u+w_v)\right\}.
 \tag{LM23}
\]
This pays repeated block endpoints without assuming they
were visited in the original observer history.

The certificate is pointwise at least the one in LP29.
FKG gives \(E(MJ_A)\ge EM\,EJ_A\); with LM7,
\[
 \Lambda_{K,J,a,z}(A)
 \ge 2t(1-t)(1-p)^4 w_a(E_{\varphi_L}M)(E_{\varphi_L}J_A)
 =c_0w_a\widehat F_{K,J,a}(z)
                 \Psi_{L_{J,a}}(A\triangle\{a,z\}).
 \tag{LM24}
\]
Maximizing, summing all subsets with the same actual normalizer,
and then maximizing partitions proves
\(\mathfrak L_K\le\mathfrak U_K\). The new upper bound on
\(\mathfrak U_K\) came from source insertion, not by reversing
this lower comparison or LP's earlier estimate.

## 5. The original probability, all-real Gaussian bound and limits

Use precisely the original critical ordered pair/history law,
with every zero query in \(K_h\), no repeated queried edge,
and the genuine empty history \(K_h=V_h=\varnothing\)
for diagonal pairs:
\[
 \nu(x,y,h)=\frac{w_xw_yG_E(x,y)}{V}\pi_{x\to y}(h),\qquad
 \nu(a\in V_H)\le F(a)^2/V,\qquad
 E_\nu\!\left[F_*\sum_{\{u,v\}\in K_H}(w_u+w_v)\right]
 \le12F_*^2.
 \tag{LM25}
\]
These are the original completed-history hit and shifted-source
consequences proved in BH6--BH12 and restated in AP/LP.
The kernel is the deterministic-neighbor-order parity trail.
Its proper completion is the unconditional HC input, and its
hit proof uses original sourced-plus-vacuum switching,
independently of optional M0 field assumptions.

For clarity, the last inequality assigns a queried edge to
its actual active endpoint. At most six distinct edges are
assigned to each visited \(a\), giving
\(\sum_{a\in V_h}(6w_a+\sum_{|d|_1=1}w_{a+d})\).
After the hit bound, use \(F(a)^2\le F_*F(a)\) and
\(\sum_aw_{a+d}F(a)=E(X_dX)\le V\) for each shift \(d\):
translation invariance preserves the variance of the full
shifted source. The coefficients sum to twelve.
The other endpoint of a zero query need not be visited.
All sums are nonnegative and the source is summable;
no mean number of queries is used.

Combining LM23 with LM25 proves LM1, with the unchanged
original weights and denominator. The finite maximum already
satisfies LM21, so is automatically integrable.
History-dependent or randomized choices of the blocks and
their order cannot exceed that pointwise maximum.

For \(g_N(x)=e^{-|x|^2/N^2}\), \(A_N^2=G_E(g_N,g_N)\)
and \(w_N=g_N/A_N\), the original normalization has \(V_N=1\).
The full-spectrum and Poisson estimate PB25--PB31 gives
\(n_{{\rm eff},N}=F_{*,N}^{-2}\ge c_{\rm eff}N\)
for every real \(N\ge4\). Hence
\[
 E_{\nu_N}\mathfrak U_{K_H}(w_N)
 \le\frac{24t}{n_{{\rm eff},N}}
 \le\frac{24t}{c_{\rm eff}N}\longrightarrow0,\qquad
 \nu_N\{\mathfrak U_{K_H}(w_N)\ge\epsilon\}
 \le\frac{24t}{\epsilon c_{\rm eff}N}\quad(\epsilon>0).
 \tag{LM26}
\]
No new temperature estimate or bound on block growth is needed.

The preceding identities are first proved for fixed finite \(K\),
finite sources and finite free graphs. Increase boxes containing
all used blocks and incident stars in a monotone free FK coupling.
Retained connections have finite path witnesses. For finite even
\(A\), the event \(I_A=1\) also has a finite witness: pair the
marked vertices in each cluster and choose connecting paths.
Thus the parity indicators, products and finite subset sums
converge in that coupling. Fixed closure events have positive
probability by LM7; their conditional expectations pass by
probability ratios. All actual normalizers remain at least one,
so LM16 and the normalized inequalities pass as well.

Then restore a summable source. A discarded tail of mass
\(\epsilon\) changes quadratic targets by at most \(2W\epsilon\),
and \(M\), its expectation and its expectation times a bounded
parity indicator by at most \(\epsilon\). There are only finitely
many choices at fixed \(K\), so sums and maxima pass. Apply
LM25 under the already proper infinite history law only after
this pointwise construction; its histories have finite \(K_H\).
Finally vary the real \(N\). No bound on \(W_N\) uniform in \(N\)
is assumed. These limits require no moment of the number of
subsets, blocks, visited vertices or queried edges.

## 6. Remaining contribution and exact scope

The theorem includes the entire \(w_a\) term in LM10, not just
its FKG product part. It also uses the actual \(q_{J,a,z}\)
and \(Z_{J,B}\), every nonempty parity subset and every
eligible leaf selected separately for it. But LM10 still has
the nonnegative term
\[
 q_{J,a,z}\,t\,
        \operatorname{Cov}_{\varphi_{L_{J,a}}}
                          (S_{\rm ext}^K,J_{A,a,z}).
\]
That exterior covariance carries no explicit endpoint source
weight \(w_a\) and is not controlled by LM18--LM23.
The rest of total covariance outside the selected closure
event also remains. Therefore the true increment \(\Delta_B\)
and \(R_K\) have not received the displayed upper bound.

The new obstruction rules out macro mass from the specified
isolated-leaf source contribution even when joint mass/parity
correlations are kept intact. It does not rule out collective
exterior response, prove that the original response vanishes,
or infer Gaussianity. The finite-K strict positivity and OF/CF
decaying floors remain compatible with it. All other requirements
of the original conformal scaling limit remain unproved.

## 7. Sources and formation boundary

| Source | Exact adopted scope |
|---|---|
| [BH26 main](local-block-response-and-history-obstruction-batch-26.md), 850 LF, SHA256 d538f898317cc54472921c2b8c25bbeb92e7e5d2778a4cb0c96b28dc7ec0f00e, blob 1e92ba47792b17605cb6ee604724d86c54f0ef52 | Previously completely read; new LF30--240 and LF345--575 were read for AP28. Original law, completed-history hit, shifted covariance, current density and selected-pattern covariance signs are the adopted predecessors. |
| [BH26 complete nonauthor review](../msg/review-local-block-history-obstruction-batch-26.md), 321 LF, SHA256 e1544d3d3f45e862e367bde04b2ff97e4e40f7afee123071a7b5007d52355fc7, blob c7e488f93b38de090dafabfdb29b11a714a2db4f | The complete PASS / mandatory-zero review by root / Lacia was actually read and accepted before AP/LP. Source reception is not another independent vote. |
| [LP29 main](full-parity-leaf-product-obstruction-batch-29.md), 442 LF, SHA256 5894225d8445d1a10514c3875832c90a4b0645e96ed319206f964745cd85844d, blob ddf88df7ccdf3074edbfdc004c251d46fbb35e5a | This author wrote and completely read the frozen final main. It identifies the raw joint mass term and supplies the explicit product certificate compared in LM24. LM13--LM19 give a new direct proof for the larger contribution; no later LP review outcome is assumed. |
| [PB18 main](pinned-prefix-budget-batch-18.md), 746 LF, SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406, blob 90601621a72a9435522d2fb255ba101c73c89f33 | Previously completely read; LF410--605 freshly covered in B26. PB25--PB31 supply only the original all-real Gaussian normalization/effective-size estimate. No new primary IR result is adopted. |

The source-insertion identity LM16 is rederived from the finite
spin expansion, including its source-index restriction.
The original SP/HS/HC ancestry and actual reading scopes remain
those in BH26 and its complete review; no new ancestor vote
or equality of unavailable old/current source bytes is asserted.
Related work is judged by its actual experiment and proof;
no exhaustive priority claim is made.

The author independently formed the mass-mark transfer,
source insertion, full \(w_a\) contribution and actual-probability
extension after LP29 was frozen. Root selected batch 31 and
requested complete scope and index accounting; root supplied
no new proof step or repair. Actual formation, self-read and
later independent review reception are recorded separately.
No mathematical program or old diagnostic rerun was used.
