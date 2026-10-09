# Full source posterior through two FK layers and random overlap pins

**Batch 15, posterior branch. Author: GPT-6 Astra Pro 3.3.6.**  
Status: frozen author manuscript for a subsequent nonparticipant review. The original three-dimensional critical Ising conformal-limit problem remains open.

## 0. Result and scope

This note gives an upper bound for the **complete odd source posterior** in the actual pair-Ising observation experiment. Its right side is the connection probability between two squared-mass-biased source clusters in two independent copies of the original free FK model, joined by independent vertical pins. It includes every multisite interaction in the observer. It permits arbitrarily strong symmetric local channels, hard overlap observations, and repeated physical sites.

The key identity is for an enlarged experiment in which both original FK partitions are revealed. Conditional on those partitions, overlap observations form a binary synchronization problem on their bipartite incidence graph. The exact source contraction requires the square of each original cluster's source mass. Omitting the resulting bias of the FK configuration would change the answer.

A consequence which needs no further cluster geometry is
\[
 {\cal J}_d(Y)
 \le \min\{1,\,3s_*[B^2+B]\},\qquad
 B=\sum_x\varepsilon_x,\qquad s_*=\sup_x\frac{E(X\sigma_x)^2}{EX^2}.
 \tag{FI0}
\]
Here \(\varepsilon_x\) is the reliability of the entire local record at physical site \(x\). For the full critical Gaussian source, the already established \(s_*(R)=O(R^{-1})\) gives vanishing **full** odd information whenever \(B_R=o(\sqrt R)\), including \(o(\sqrt R)\) arbitrary hard overlap sites. No small-channel hypothesis, spin-operator contraction, trace bound, or restriction to additive scores is needed for this sufficient condition.

This is a source-sensitive upper bound and a structural criterion. It does not prove a positive or vanishing original fourth-cumulant deficit, nor estimate the marked connection probability for a macroscopic critical observation scheme. A quantified gap caused by revealing the FK partitions appears in Section 8.

The channel/percolation mechanism has prior literature: Abbe and Boix, *An Information-Percolation Bound for Spin Synchronization on General Graphs*, arXiv:1806.03227v2, Theorem 3.6 and Section 6. The conditional quadratic comparison below was derived in this branch before that lookup, and is proved here. No historical priority is claimed for that comparison or for synchronization information percolation. The present research-unit contribution is its exact original-Ising, full-source contraction, its squared FK marking, its consequences for the B14 multisite remainder, and the explicit enhancement gap.

## 1. Original source and physical channels

First let \(\Gamma=(V,E)\) be a finite graph with finite nonnegative pair couplings \(J_e\), zero field, and free boundary condition. Let \(\sigma,\tau\) be independent spins with that original Ising law. For fixed nonnegative weights \(w_x\), not all zero, define
\[
 X=\sum_xw_x\sigma_x,\qquad X'=\sum_xw_x\tau_x,\qquad
 C=EX^2>0,\qquad H=\frac{XX'}C,\qquad q_x=\sigma_x\tau_x,
\]
\[
 d(q)=E(H\mid q),\qquad F_x=E(X\sigma_x),\qquad
 s_x=\frac{F_x^2}C.
 \tag{FI1}
\]
All expectations, \(C\), and the law of \(q\) in FI1 are original. In particular \(EH=0\), \(EH^2=1\), \(Eq_x=0\), and \(E(Hq_x)=s_x\). The infinite free state, full summable source, and countable observer are restored in Section 7.

At distinct physical sites \(x\in I\), suppose the record has balanced binary symmetric kernel
\[
 K_x(dz\mid b)=(1+bT_x(z))\mu_x(dz),\qquad b\in\{-1,1\},
 \qquad
 \varepsilon_x=\int T_x^2\,d\mu_x\in[0,1].
 \tag{FI2}
\]
The law of \(T_x\) under \(\mu_x\) is symmetric, and \(|T_x|\le1\). The local noises are conditionally independent given the complete original spins, and each local kernel depends on the spins **only through \(q_x\)**. Consequently the observer's conditional law given the full spins is \(\bigotimes_x K_x(\cdot\mid q_x)\) before any source insertion.

The actual direct Gaussian allocation and the physical paired quotient have respectively
\[
 \varepsilon_x=b(r_x),\qquad \varepsilon_x=b(r_x)^2,
 \tag{FI3}
\]
where \(b(r)\) is the balanced one-spin Gaussian posterior square. Explicitly, the direct record is \(Y_x=\sqrt r\,q_x+N_x\), with \(T_x=\tanh(\sqrt r\,Y_x)\). For the physical quotient take independent original spin records \(U_x=\sqrt r\,\sigma_x+N_x\) and \(V_x=\sqrt r\,\tau_x+N'_x\), retain \((|U_x|,|V_x|,\operatorname{sgn}U_x\operatorname{sgn}V_x)\), and use \(T_x=\tanh(\sqrt r\,U_x)\tanh(\sqrt r\,V_x)\). Simultaneously reversing both physical spins and both raw outputs leaves that quotient fixed, so its kernel depends only on their product before any source averaging. The balanced local reference yields the product reliability \(b(r)^2\). This is the physical local kernel of B13 PS and B14 LR. Both FI3 kernels satisfy FI2 at every finite strength. A hard observation of \(q_x\) has \(\varepsilon_x=1\).

For \(Y=(Y_x)_{x\in I}\), the complete odd energy is
\[
 {\cal J}_d(Y)=E\{E[d(q)\mid Y]^2\}
             =E\{E[H\mid Y]^2\}\le1.
 \tag{FI4}
\]
The equality uses the q-only kernel. This is an actual-posterior quantity: with \(\mu=\bigotimes_x\mu_x\),
\[
 D(y)=E\prod_x(1+q_xT_x(y_x)),\quad
 N(y)=E\!\left[H\prod_x(1+q_xT_x(y_x))\right],
 \qquad
 {\cal J}_d(Y)=\int_{\{D>0\}}\frac{N(y)^2}{D(y)}\,d\mu(y).
 \tag{FI5}
\]
Thus no reference-product numerator is substituted for the posterior energy. The proof bounds this complete ratio by comparing experiments.

## 2. A conditional quadratic comparison with independent erasures

**Lemma 1.** Let \(B\in\{-1,1\}\), let \(U\) be any square-integrable real target, and let \(\mathscr F\) be any side-information sigma field. Suppose an output \(Z\) has kernel FI2 with input \(B\) and is independent of \((U,\mathscr F)\) conditional on \(B\). Its reliability is the deterministic number \(\varepsilon=\int T^2d\mu\). Let \(Z_{\rm er}\) instead reveal \(B\) with independent probability \(\varepsilon\), and otherwise give a failure flag. Then
\[
 E\{E(U\mid\mathscr F,Z)^2\}
 \le E\{E(U\mid\mathscr F,Z_{\rm er})^2\}.
\]

**Proof.** Set
\[
 a=E(U\mid\mathscr F),\quad v=E(B\mid\mathscr F),\quad
 c=E(UB\mid\mathscr F)-av.
\]
Conditionally on \(\mathscr F\), the predictive output density is \(1+vT\), and
\[
 E(U\mid\mathscr F,Z)=a+\frac{cT}{1+vT}.
 \tag{FI6}
\]
On \(|v|<1\), integration, \(\int T\,d\mu=0\), and symmetry give the exact increase in squared conditional mean:
\[
 c^2\int\frac{T^2}{1+vT}\,d\mu
 =c^2\int\frac{T^2}{1-v^2T^2}\,d\mu
 \le\frac{\varepsilon c^2}{1-v^2}.
 \tag{FI7}
\]
For a binary variable,
\[
 E(U\mid\mathscr F,B)
   =a+\frac{c(B-v)}{1-v^2},
\]
so the last expression is exactly the increase under the independent erasure channel. If \(|v|=1\), \(B\) is already known from \(\mathscr F\), \(c=0\), and both increases vanish. Conditional Cauchy--Schwarz gives \(c^2\le\operatorname{Var}(U\mid\mathscr F)(1-v^2)\), so the endpoint convention and integrability are legitimate. This proves the lemma. \(\square\)

Apply the lemma successively to each physical record, using \(U=H\) and all other current records as \(\mathscr F\). They may contain any already replaced erasures. Given the selected bit \(q_x\), its independent local noise is independent of \(H\) and those other records. The latent spins and their correlations are never replaced. Therefore
\[
 {\cal J}_d(Y)
 \le E_A E\{E(H\mid q_A)^2\},
 \qquad A=\{x:\xi_x=1\},\quad
 \xi_x\ \hbox{independent Bernoulli}(\varepsilon_x).
 \tag{FI8}
\]
The complete success and failure flags are present. Since their law is independent of the original spins, conditioning on a realized mask gives exactly the original hard-\(q_A\) law on the right. This is an \(L^2\)-prediction comparison; a Blackwell ordering at reliability \(\varepsilon\) is neither asserted nor needed.

## 3. Two original FK layers and their incidence graph

For one original replica take the free FK measure \(\phi_J\) with cluster weight 2 and edge parameters
\[
 p_e=1-e^{-2J_e}.
\]
The elementary identity
\[
 e^{J_e\sigma_u\sigma_v}
 =e^{J_e}\{(1-p_e)+p_e{\bf1}_{\{\sigma_u=\sigma_v\}}\}
\]
gives the Edwards--Sokal coupling: first sample the FK edges, then assign independent fair signs to their connected components. This is the FK law of the original single replica. It is not the \(2J\) agreement-graph law and does not use \(1-e^{-4J_e}\).

Couple \(\sigma,\tau\) to independent \(\omega,\omega'\sim\phi_J\). Write their components as \(K,L\), their fair signs as \(\alpha_K,\beta_L\), and their original source masses as
\[
 a_K=\sum_{x\in K}w_x,\qquad b_L=\sum_{x\in L}w_x.
\]
Conditionally on the partitions,
\[
 X=\sum_K a_K\alpha_K,\qquad
 X'=\sum_L b_L\beta_L,
 \tag{FI9}
\]
and, in the original normalization,
\[
 E_{\phi_J}\sum_Ka_K^2=C.
 \tag{FI10}
\]

For a hard pin mask \(A\), form a bipartite multigraph. Its left vertices are the components of \(\omega\), its right vertices are the components of \(\omega'\), and a pin at \(x\in A\) joins \(K(x)\) to \(L(x)\). Its observed edge label is
\[
 q_x=\alpha_{K(x)}\beta_{L(x)}.
\]
Equivalently, put the two FK configurations on two copies of the original graph and open a vertical edge at each pin. Use \(K\leftrightarrow_A L\) for connection in this incidence graph.

Given both partitions and all observed labels, compatible component colors are uniform. Each connected incidence component retains exactly one free fair sign: its other colors are obtained from products of observed labels along paths. All observed cycle products are consistent because they were generated by the original colors. Hence
\[
 E(\alpha_K\beta_L\mid\omega,\omega',q_A)
   =\alpha_K\beta_L\,{\bf1}_{\{K\leftrightarrow_A L\}}.
 \tag{FI11}
\]
The right side is measurable with respect to the stated information. When the two vertices are disconnected, their independent component signs give conditional expectation zero.

Before conditioning on labels, the distinct characters \(\alpha_K\beta_L\) are orthonormal over the independent fair colors. Squaring the conditional expectation of FI9, averaging those colors, and then averaging the partitions and mask yields the exact enlarged-experiment identity
\[
 E\{E(H\mid\omega,\omega',A,q_A)^2\}
  =\frac1{C^2}E_{\phi_J\otimes\phi_J,A}
      \sum_{K,L}a_K^2b_L^2
      {\bf1}_{\{K\leftrightarrow_A L\}}.
 \tag{FI12}
\]
It is \(H\) which is projected after adding the partitions. One must not assume
\(E(d\mid Y,\omega,\omega')=E(H\mid Y,\omega,\omega')\):
the q-only identity justifying FI4 applies to the original observer, and adding the hidden partitions changes that conditional-independence statement.

## 4. Squared source marking and the complete posterior theorem

Define a probability measure on a partition with one marked component by
\[
 \nu_w(d\omega,K)=\frac{a_K^2}{C}\,\phi_J(d\omega).
 \tag{FI13}
\]
FI10 normalizes it. Sampling \(\omega\) from the original \(\phi_J\) and then picking \(K\) proportionally to \(a_K^2\) is in general **not** FI13. The configuration marginal in FI13 has density \(\sum_Ka_K^2/C\) relative to \(\phi_J\).

An equivalent sampling description makes its original-source provenance explicit:
\[
 \pi_w(x,y)=\frac{w_xw_yG(x,y)}C,\qquad
 G(x,y)=E(\sigma_x\sigma_y)
       =\phi_J(x\leftrightarrow y).
 \tag{FI14}
\]
First sample the ordered pair \((x,y)\) with law \(\pi_w\), then sample the original FK law conditioned on \(x\leftrightarrow y\), marking their common component. Summing over ordered pairs gives FI13. Diagonal pairs \(x=y\) are retained, and their conditioning is vacuous. Pairs of zero probability contribute nothing.

Take two independent samples \((\omega,K),(\omega',L)\) from \(\nu_w\), and independent Bernoulli vertical pins with probabilities \(\varepsilon_x\). Define
\[
 {\mathfrak C}_w(\varepsilon)
  =P_{\nu_w\otimes\nu_w,\varepsilon}
       (K\leftrightarrow_A L).
 \tag{FI15}
\]

**Theorem 2 (full source connection bound).** In the original pair-Ising experiment of Section 1,
\[
 \boxed{\quad
 {\cal J}_d(Y)\le {\mathfrak C}_w(\varepsilon)\le1 .
 \quad}
 \tag{FI16}
\]

**Proof.** FI8 replaces each local channel by independent hard reveals without decreasing the relevant squared conditional mean. Adding the two original FK partitions can only increase that mean by the Hilbert-space projection identity. FI12 and FI13 identify the resulting energy with FI15. The rightmost inequality follows because FI15 is a probability. \(\square\)

No approximate likelihood or reference denominator enters this proof. The biased FK law is a precisely defined upper-bound experiment; the source and overlap law on the left remain FI1.

Let \(\mathcal A_{\rm site}\) be the closed subspace of sums of arbitrary centered functions of individual complete physical-site records, as in B14 LR. The projection of \(E(H\mid Y)\) onto this subspace has energy \(J_{\rm site}\). Orthogonal decomposition therefore gives
\[
 {\cal J}_d(Y)=J_{\rm site}+{\cal R}_{\rm odd},
 \qquad
 0\le {\cal R}_{\rm odd}
       \le {\mathfrak C}_w(\varepsilon)-J_{\rm site}.
 \tag{FI17}
\]
This controls all interactions between sites, of every degree. If a channel-specific certificate is
\({\cal J}_d(Y)-\operatorname{Var}(E[X^2/C\mid Y])\ge\eta>0\),
then FI16 necessarily gives \({\mathfrak C}_w(\varepsilon)\ge\eta\).
A positive original deficit without that particular channel certificate has no such implication. Conversely a positive FI15 does not imply a positive certificate.

### 4.1 An exact noisy intermediate experiment

There is also an exact source identity before erasure replacement. Conditionally on the partitions, let
\[
 Q_{KL}=E(\alpha_K\beta_L\mid Y,\omega,\omega'),\qquad
 I_{KL}=E(Q_{KL}^2\mid\omega,\omega').
\]
Then
\[
 E\{E(H\mid Y,\omega,\omega')^2\}
   =\frac1{C^2}E_{\phi_J\otimes\phi_J}
          \sum_{K,L}a_K^2b_L^2 I_{KL}.
 \tag{FI18}
\]
To justify the absence of cross terms, replace every output by its sufficient statistic \(T_x\). Flipping one component color and simultaneously negating all incident \(T_x\) preserves the conditional joint law, because the reference laws are symmetric. It changes the sign of exactly those posterior characters incident to that component. For distinct pairs \((K,L)\ne(K',L')\), a component appearing in exactly one pair makes \(E(Q_{KL}Q_{K'L'})=0\). This proves FI18. Applying Lemma 1 to target \(\alpha_K\beta_L\) in this conditional synchronization model gives \(I_{KL}\le P_\varepsilon(K\leftrightarrow_A L\mid\omega,\omega')\), another route to FI16. FI18 is not needed for the simpler proof above.

## 5. Source occupation, arbitrary strength, and the critical source

For one squared-mass-marked source cluster, define its occupation probability
\[
 \zeta_x=\nu_w(x\in K)
        =\frac{E_{\phi_J}W_x^2}{C},\qquad
 W_x=\sum_{y\in K(x)}w_y.
 \tag{FI19}
\]
The first moment is \(E_{\phi_J}W_x=F_x\).

The rooted FK moment comparison used here is the \(k=2\) case of peer 3.3.3 FRA, *root-mass-fk-moments-and-current-attachment*, main and independent review fully read at the intake revision. It also follows directly from the repeated-label Wick inequality already proved in this unit's DL7. Here are the actual steps. Given the FK partition,
\[
 E(\sigma_x X^3\mid\omega)
  =W_x^3+3W_x\sum_{K\ne K(x)}a_K^2\ge W_x^3.
\]
The original zero-field ferromagnetic four-spin inequality, including coincident labels, gives
\[
 E(\sigma_xX^3)\le3F_x C.
\]
Indeed expand the three copies of \(X\), bound each four-spin moment by its three pairings, and sum the nonnegative weights. Consequently Cauchy--Schwarz and Jensen imply
\[
 (E_{\phi_J}W_x^2)^2
   \le(E_{\phi_J}W_x)(E_{\phi_J}W_x^3)
   \le3F_x^2C,
 \qquad
 s_x\le\zeta_x\le\min\{1,\sqrt{3s_x}\}.
 \tag{FI20}
\]
This use of the rooted third moment does not identify FI13 with FRA's first-mass-rooted law. They are different source biases.

For a deterministic mask \(A\), let \(h(A)=\nu_w(K\cap A\ne\varnothing)\). Connection in FI15 requires each of the two marked clusters to contain a pin. The two marked configurations are independent conditional on \(A\), so
\[
 {\mathfrak C}_w(\varepsilon)\le E_A h(A)^2,\qquad
 h(A)\le \min\left\{1,\sum_{x\in A}\zeta_x\right\}.
\]
The exact second moment of a sum of independent pin indicators now gives
\[
 {\cal J}_d(Y)\le {\mathfrak C}_w(\varepsilon)
 \le
 \min\left\{1,\,
   \left(\sum_x\varepsilon_x\zeta_x\right)^2
   +\sum_x\varepsilon_x(1-\varepsilon_x)\zeta_x^2
     \right\}
\]
\[
 \le
 \min\left\{1,\,
  3\left(\sum_x\varepsilon_x\sqrt{s_x}\right)^2
  +3\sum_x\varepsilon_x(1-\varepsilon_x)s_x
     \right\}.
 \tag{FI21}
\]
This spatially weighted form can be used without discarding the source profile. In particular, for \(B=\sum_x\varepsilon_x<\infty\),
\[
 {\cal J}_d(Y)\le
 \min\{1,\,3s_*(B^2+B)\}.
 \tag{FI22}
\]
For \(n\) deterministic hard sites the second term in FI21 vanishes, and
\({\cal J}_d(Y)\le\min\{1,3s_*n^2\}\).

Now take the prescribed critical nearest-neighbor free state on \(\mathbb Z^3\), with the **full** source
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 X_R=\sum_xw_R(x)\sigma_x,\quad C_R=EX_R^2,\qquad R\ge1.
\]
B14 LR24, whose complete proof and review were read, gives at every real scale
\[
 s_*(R)=\sup_x\frac{E(X_R\sigma_x)^2}{C_R}
       \le \frac{C_{\rm src}}R.
 \tag{FI23}
\]
Its inputs are the Gaussian covariance maximization, the original variance lower bound
\(C_R\ge\lambda_R W_{R/\sqrt2}\), and the established critical infrared upper bound
\(G(x)\le c/(1+|x|)\), giving \(\lambda_R=O(R^2)\) and \(W_{R/\sqrt2}\ge c'R^3\).
The infrared theorem is credited in LR to Duminil-Copin--Panis, arXiv:2404.05700v2, equation (1.6); no independent proof of that theorem is claimed here. FI23 is inherited, not a B15 improvement.

Combining FI22--FI23 gives
\[
 {\cal J}_{d,R}(Y_R)
 \le\min\left\{1,\frac{3C_{\rm src}}R(B_R^2+B_R)\right\}.
 \tag{FI24}
\]
Thus \(B_R=O(1)\) gives \(O(R^{-1})\), and \(B_R=o(\sqrt R)\) gives \(o(1)\) for the complete odd posterior and its multisite remainder. Hard observations on any \(n_R=o(\sqrt R)\) physical sites are included regardless of their positions. Direct or physical-quotient channel strengths may vary with \(R\), need not be small, and need no strong/weak pairing for this conclusion. Source restoration precedes the limit in \(R\).

FI24 is only a sufficient regime. It is not a threshold claim. At a macroscopic pin budget, FI16 remains valid but this occupation bound may be 1.

## 6. A conditional incidence-matrix criterion

FI16 keeps the actual FK geometry and can be useful beyond FI22. Fix the two partitions. Collapse all parallel pins between \(K,L\) into one edge, with conditional probability
\[
 P_{KL}
 =1-\prod_{x\in I\cap K\cap L}(1-\varepsilon_x).
 \tag{FI25}
\]
The cells \(I\cap K\cap L\) are disjoint, so the resulting edge indicators are independent conditionally on the partitions. For finite observations there are finitely many incident components; append isolated marked components when needed, with zero rows or columns.

Suppose the nonnegative rectangular matrix \(P\) obeys \(\|P\|_{\rm op}<1\). Every connection contains a simple alternating path. The union bound over such paths is bounded further by the sum over all alternating walks, whose nonnegative weights are products of the relevant matrix entries. Hence
\[
 P_\varepsilon(K\leftrightarrow_A L\mid\omega,\omega')
 \le
 \min\left\{1,\,
       [P(I-P^{\mathsf T}P)^{-1}]_{KL}\right\}.
 \tag{FI26}
\]
The series is \(\sum_{j\ge0}(PP^{\mathsf T})^jP\), convergent under the stated norm condition. A repeated-edge walk is used only as an extra nonnegative algebraic term after the simple-path union bound; it is not assigned the probability of repeated independent uses of an edge.

For any partition-measurable event \(\mathcal G\) on which \(\|P\|_{\rm op}<1\), the complete posterior therefore satisfies
\[
 {\cal J}_d(Y)
 \le P_{\nu_w\otimes\nu_w}(\mathcal G^c)
 +E_{\nu_w\otimes\nu_w}
  \left[
   {\bf1}_{\mathcal G}
   \min\{1,[P(I-P^{\mathsf T}P)^{-1}]_{KL}\}
  \right].
 \tag{FI27}
\]
Both terms retain the squared source bias. A small unweighted
\(\phi_J\otimes\phi_J\) bad-event probability is not automatically enough.

If along the actual critical sources and channels the two terms in FI27 tend to zero, then the complete odd posterior tends to zero. This is a precise sufficient criterion in terms of the original model's two FK layers; it can be considered even when the old spin trace or the total local budget is large. This note does not prove those source-weighted critical estimates. For infinite incidence graphs one may first apply finite path bounds and use monotone exhaustion; no infinite inverse is being postulated.

## 7. Physical copies, the infinite free state, and full-source limits

### 7.1 Repeated observations

Suppose copies \(i\) have physical locations \(x_i\), independent local noises conditional on the original spins, and individual reliabilities \(e_i\). Lemma 1 first replaces the copies individually. Revealing \(q_x\) at least once is equivalent, for predicting \(H\), to a single reveal at \(x\) with probability
\[
 p_x=1-\prod_{i:x_i=x}(1-e_i).
 \tag{FI28}
\]
The union flags are independent across physical sites. Given each union flag, the more detailed copy flags are independent of the spins and do not change the posterior. Consequently FI16 and FI21 apply with \(\varepsilon_x=p_x\).

A sharper option is to process the complete same-site record first. The product local kernel is again a binary symmetric channel; let \(\varepsilon_x\) be its balanced posterior square. The B14 LR binary recursion, or Lemma 1 with \(U=q_x\) under its balanced prior, gives
\[
 \varepsilon_x\le
 1-\prod_{i:x_i=x}(1-e_i)
 \le\sum_{i:x_i=x}e_i.
 \tag{FI29}
\]
Use this actual grouped reliability in FI16 whenever it is known. No independence between copies after forgetting \(q_x\) is asserted.

For direct Gaussian q-observations, grouping uses their total signal-to-noise strength. Grouping already formed physical quotient records does not in general give reliability \(b(\sum_i r_i)^2\). Pooling the underlying raw spin records and then taking a quotient is a different local experiment; its resulting q-only kernel must be checked separately before applying this theorem.

### 7.2 Finite-volume passage

Use the monotone free FK exhaustion of the prescribed infinite free state. For any fixed finite set of vertices, its FK connectivity partition converges under the monotone coupling: a connection in the limiting union uses a finite path and therefore occurs in some sufficiently large box; a disconnected pair remains disconnected. The independent component-color construction then gives the prescribed limiting finite spin marginals. No assertion about an agreement-graph posterior is used.

For finitely supported source and finitely many observed sites, FI12 depends only on the connectivity partition of the finite union of source and observer sites. Components with zero source mass may still mediate paths and are retained through that finite induced connectivity information. Thus the exact enhanced identity and its inequalities pass to the infinite free state.

The original finite-observer posterior also passes. Hard \(q_A\) atoms are positive in the limiting finite-energy Ising law. For the finite collection of atoms, posterior means are finite ratios with convergent numerators and positive denominators. For a general local kernel, its finite-dimensional output law is a finite mixture over the same q-atoms; FI8 reduces the desired bound to the hard-erasure atoms. One can alternatively use the variational characterization of conditional-projection energy and bounded targets. This argument does not require absence of infinite FK clusters.

### 7.3 Restore the full summable source

Fix one scale. Let \(w\ge0\) be summable and truncate only the source to finite sets \(S\), with tail \(\eta_S=\sum_{x\notin S}w_x\to0\) and total mass \(W=\sum_xw_x\). Then
\[
 |X-X_S|\le\eta_S,\qquad C_S\to C>0,\qquad
 X_SX'_S/C_S\longrightarrow XX'/C
\]
uniformly. Every original observer projection consequently converges in \(L^2\).

For each partition, write \(S_w(\omega)=\sum_Ka_K^2\). Since cluster masses are nonnegative,
\[
 0\le S_w-S_{w{\bf1}_S}\le2W\eta_S.
\]
The difference of the two-layer FI12 numerators is at most \(4W^3\eta_S\), uniformly in both partitions and the pin mask: expand the difference of products of squared masses, retain their nonnegative coefficients, and use \(S_w\le W^2\). The connection indicators do not depend on the source. Thus the exact source-biased connection expression passes to the full source with the original \(C^2\). The marked probability laws in FI13 have the same limit. The occupation estimates pass by the same bounded or monotone convergence.

This restoration is performed for each real \(R\) before taking \(R\to\infty\). No truncated variance, alternate source normalization, scale subsequence, or conditional FK law is inserted.

### 7.4 Countable records

Exhaust a countable observer by finite copy sets. Conditional expectations of the bounded fixed-source target \(H\) form an \(L^2\) martingale, so their squared norms increase to the complete posterior energy. Under independent erasures, a connection between the marked components is witnessed by a finite path and hence by finitely many vertical pins. The FI15 events therefore increase to the full connection event. Passing FI16 is immediate.

At a fixed site the grouped posterior is a bounded martingale, so its reliability increases to the full local reliability; FI28--FI29 pass with the usual decreasing products. FI21--FI22 pass by monotone sums, with an infinite right side understood as the trivial bound 1. This countable extension imposes no density-uniform-integrability or trace hypothesis. It uses independent local records at a prescribed physical schedule. For independent random metadata, condition on it first and average the displayed bounds. An adaptive spin-dependent schedule requires a separate conditional-kernel argument and is not included.

## 8. The information added by the FK partitions is measurable

Even a single-site observer shows why the upper-bound experiment cannot be read as a reconstruction lower bound.

For one physical site \(x\) with any FI2 kernel, \(Eq_x=0\) and \(E(Hq_x)=s_x\) give
\[
 E(H\mid Y_x)=s_xT_x(Y_x),\qquad
 {\cal J}_d(Y_x)=\varepsilon_xs_x^2.
\]
Given the FK partitions, all color characters except the incident pair remain orthogonal to the one local record. Therefore
\[
 E(H\mid Y_x,\omega,\omega')
  =\frac{a_{K(x)}b_{L(x)}}C\,T_x(Y_x).
\]
The conditional q-bit is still balanced, so its output reference law is \(\mu_x\) and the enhanced energy equals \(\varepsilon_x\zeta_x^2\). Orthogonal projection yields the exact added energy
\[
 E\left|
   E(H\mid Y_x,\omega,\omega')-E(H\mid Y_x)
   \right|^2
   =\varepsilon_x(\zeta_x^2-s_x^2)\ge0.
 \tag{FI30}
\]
For one site the erasure comparison itself is exact; this loss is entirely caused by revealing the partitions. In general \(\zeta_x\ne s_x\). Replacing the squared-mass occupation by the first-moment expression \(s_x\) would erase actual added information and is not justified.

More generally the unknown quantity
\[
 E\left|
 E(H\mid A,q_A,\omega,\omega')-E(H\mid A,q_A)
 \right|^2
\]
is exactly the gap between FI12 and the original erasure posterior. It can be positive. A useful upper bound on FI15 needs no control of that gap; a lower-reconstruction conclusion from FI15 would need additional input. No such input is supplied here.

## 9. Relation to adopted work, development boundary, and checks

Peer 3.3.3 SOA, *squared-source-complete-odd-allocation-budget*, already controls the complete actual odd posterior in the PS strong/weak domain:
\[
 {\cal J}_d(Y^-)
 \le \frac{A_e}{1-\kappa^2}
       \exp\!\left(\frac{J}{1-\kappa^2}\right)
       P(\kappa^2,J),
 \qquad
 A_e=\sum_i e_i s_i^2,\quad
 J=\operatorname{Tr}(K^2).
 \tag{FI31}
\]
Here \(P\) is the explicit nonnegative rational polynomial in SOA6; the complete-posterior budget is SOA7, with exactly its hypotheses, original denominator treatment, copy law, and countable extension. Its main and full nonauthor review were read at immutable revision 96ba7624f113684ccb593facf70e3261f019304d. Under a common fixed bound \(\kappa\le\bar\kappa<1\), it already gives full \(O(R^{-1})\) at uniformly bounded \(J\), and its stated growing-logarithmic regimes; those conclusions are not B15 novelty. The canonical intake main includes a later navigation addition beyond the original body frozen for that review. Their distinct hashes and the review's original-body boundary are preserved in the intake and development note.

FI16--FI27 use a different sufficient hypothesis and allow hard or arbitrarily strong records. FI24 may be weak for broadly distributed small reliabilities: a large \(B\) can coexist with an effective SOA operator budget. Neither bound is declared to dominate the other. B14 LR's additive ceiling remains useful as the exact subtraction in FI17. B14 CM's critical Curie--Weiss mixture proves a separate model calibration; no scalar mixing identity is imported into the cubic state.

The k=2 rooted moment in FI20 is credited to the fully read FRA main and independent review, and also to this unit's proved DL7. FRA uses a first-mass root bias in its own central statement; the present squared-cluster mark is not relabeled as that bias. Other fetched peer manuscripts were comparison or routing sources, with their exact reading scopes recorded in the intake. Their theorems are not premises here.

A newly authored exact-rational check, [batch15-posterior-fk-incidence.py](../check/batch15-posterior-fk-incidence.py), enumerates a four-cycle original ferromagnet with nonuniform source, nonuniform positive couplings, five copied BSC overlap observations, one repeated physical site, and one hard copy. It independently evaluates the original \(N^2/D\), the original hard-erasure energy, and all enhanced cluster-color posterior atoms, rather than testing only the formula's own implementation. It checks 4,096 FK-pair/mask instances, including incidence cycles, exact equality in FI12, the comparison chain, the rooted occupation bound, singleton enhancement losses, and conditional scalar gains. All assertions pass. Approximate displays are
\[
 {\cal J}_{\rm noisy}=0.3766940701661947
 <{\cal J}_{\rm erasure}=0.38527148510327364
 <{\mathfrak C}_w=0.5429133220367964
 <E_Ah(A)^2=0.5776139817787557.
\]
The exact rationals and counts are in [batch15-posterior-fk-incidence.json](../check/batch15-posterior-fk-incidence.json). Execution used uv run --no-project python. No old small-field or covariance-only checker was rerun. This finite check verifies algebra and boundary cases; it proves no critical cluster estimate.

The remaining critical task for this route is a source-weighted two-layer connection estimate outside the inexpensive occupation regime, or quantitative control of the partition-enhancement gap when a lower reconstruction statement is desired. The original deficit floor, fixed-time non-Gaussianity, all-mesh scaling limit, exponent, OS properties, and Möbius covariance are not solved by this manuscript.

## Sources and exact provenance

- B14 LR main and review: [local-record ceiling](batch14-local-record-ceiling.md), [review](../msg/batch14-local-record-ceiling-review.md); full read, adopted original source, copy handling, projection subspace, and critical source bound.
- B14 CM main and review: [critical mixture](batch14-posterior-critical-mixture.md), [review](../msg/batch14-posterior-critical-mixture-review.md); full read, scope calibration only.
- B13 PS main and review: [marked source budget](batch13-posterior-marked-source-budget.md), [review](../msg/batch13-posterior-marked-source-budget-review.md); full read, adopted physical q-only channels and original-source notation.
- DL main and review: [directional Laplace](allocation-directional-laplace.md), [review](../msg/allocation-directional-laplace-review.md); full read, repeated-label four-spin/Wick input.
- Peer SOA, FRA, their complete reviews, canonical/original review boundaries, exact complete fetched strings, Git blob checks, and other routing intake: [batch15-posterior-peer-intake.json](../input/batch15-posterior-peer-intake.json).
- Emmanuel Abbe and Enric Boix, *An Information-Percolation Bound for Spin Synchronization on General Graphs*, [arXiv:1806.03227v2](https://arxiv.org/abs/1806.03227v2), 11 June 2018; [HTML](https://arxiv.org/html/1806.03227v2). Read scope: model and main theorem definitions plus the complete proof section 6, not a complete-paper review. This source is credited for the synchronization information-percolation mechanism; Lemma 1 and all source contractions are proved above.

