# All joint component-mass moments under the original initial Gram measure

**Unit:** Ising 3.3.5. **Date:** 2026-10-12 UTC.
**Mathematical authors:** /root/advance_current_occupation and /root.
**Writing author:** /root/advance_current_occupation.
**Status:** new analytical author manuscript; separate full author readback,
source manifest, and freeze follow. There are **zero independent review
votes** for this result. The original three-dimensional critical non-Gaussian
conformal full scaling-limit problem remains **OPEN**.

This manuscript proves a finite joint-moment estimate for the unchanged
initial Gram law \(\Pi_0\) of RP/HM. It uses the original complete
source-plus-vacuum union components, including every integer current,
every positive even-current occupancy, and the retained root in repeated
endpoint channels. Its argument pays the Gram weight before dividing by
the initial tensor energy. It does not transfer a bare \(Q_k\) bound by
identifying \(Q_k\) with \(\Pi_0\).

For every pair of integers \(p,q\ge0\), the conclusion is
\[
 \boxed{\quad E_{\Pi_0}M_C^pM_D^q\le D_pD_q,\qquad
 D_0=1,\quad D_n=2^{-n}d_n\ (n\ge1),\quad
 d_n=(-1)^n\left.\frac{d^{2n}}{dz^{2n}}\sech^4z\right|_{z=0}.
 \quad}                                                        \tag{PG1}
\]
Thus the first values of \((D_n)_{n\ge0}\) are
\(1,2,14,188,4016\). The first moment 2, the same-component second
moment 14, and the mixed \((1,1)\) moment 4 retain their existing GM/HM
priority. The present contribution is the all-order four-endpoint network
payment and its joint original-\(\Pi_0\) consequences. OC3's stronger
bare-\(Q_k\) third-moment constant 10 is a different statement and is
not used in PG1.

For \(0\le\eta,\zeta<\pi/\sqrt2\), this gives the explicit bound
\[
 \boxed{\quad
 E_{\Pi_0}\bigl[\cosh(\eta\sqrt{M_C})
                    \cosh(\zeta\sqrt{M_D})\bigr]
 \le \sec^4(\eta/\sqrt2)\sec^4(\zeta/\sqrt2).
 \quad}                                                        \tag{PG2}
\]
No independence of \(C,D\) under \(\Pi_0\) is assumed. A uniform
positive-parameter \(E\exp(\lambda M)\) estimate and the actual
positive-time shared-density \(p_t^{-3}\) posterior payment remain OPEN.

## 1. Model, original law, and source-active block

Let \(\Lambda\) be a finite loopless graph with finite pair couplings
\(J_e\ge0\), free boundary, and zero-field spins
\(\sigma_i\in\{-1,1\}\). Missing pairs may be assigned zero coupling.
Keep the complete original nonnegative source and its covariance:
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad V=E_0X^2,
 \qquad q_i\ge0,\quad q_iF_i\le w_i.                           \tag{PG3}
\]
There is no graph-size, degree, acyclicity, observation-count, or source
scale restriction. The original finite Gaussian-source application
\(q_i=w_i/\lambda_R\) is included whenever its original adaptation
\(qF\le w\) holds. Neither its \(w\) nor its full \(V\) is replaced.
All source coefficients and rates in PG3 are finite real numbers.

Write \(I_* =\{i:q_i>0,F_i>0\}\). All weighted tensor indices and
weighted field derivatives below run over this set. Put
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad
 f_i=E_0Xs_i=\sqrt{q_i}F_i>0,\qquad
 A_{ij}=E_0s_is_j=\sqrt{q_i}G_{ij}\sqrt{q_j},\qquad
 \rho=\|A\|_{\rm op}.                                         \tag{PG4}
\]
Here and below \(D_q\) denotes the diagonal physical rate matrix on the
full graph; restrictions to \(I_*\) are stated when needed.

The source-active restriction loses no relevant channel. The nonnegative
finite high-temperature expansion gives \(G_{ij}>0\) within each
connected component of strictly positive couplings, while different such
components are independent. Consequently \(F_i>0\) precisely in the
components containing a positive source coefficient. Cumulants with one
full source and any pin in an independent source-free component vanish.
Deleting a source-root component leaves each source-free component
unchanged, so every deletion-difference row there is zero. Zero-rate rows
vanish after weighting. Rates on these irrelevant components are allowed
to be arbitrarily large. This is the existing HM/GM active-block reduction,
not a modification of the spin law or the experiment. [HM, §1]

Adaptation and entrywise nonnegativity give
\[
 (Af)_i=\sqrt{q_i}\sum_{j\in I_*}G_{ij}q_jF_j
       \le\sqrt{q_i}F_i=f_i,
 \qquad \rho\le1.                                             \tag{PG5}
\]
For completeness, the second conclusion is a genuine operator norm bound
on this block. For any real vector \(v\), apply
\(2|v_iv_j|\le v_i^2f_j/f_i+v_j^2f_i/f_j\) to the symmetric
nonnegative matrix \(A\). It yields
\[
 |v^{\mathsf T}Av|
 \le\sum_i\frac{v_i^2}{f_i}\sum_jA_{ij}f_j
 \le\sum_i v_i^2.
\]
All divisions here are by the positive \(f_i\) on \(I_*\); no
division by \(q_i\) is used. No spectral statement is required on
independent source-free blocks.

Use the normalized partitions
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\},
 \qquad Z_\varnothing=1.
\]
For \(F_k>0\), let \(W_{xk}(C)\) sum the original product weights
\(\prod_eJ_e^{n_e^1}/n_e^1!\,J_e^{n_e^2}/n_e^2!\) of two currents
on the induced graph \(C\), with sources
\((\{x\}\triangle\{k\},\varnothing)\), whose complete union
connects every vertex of \(C\) to \(k\) and contains both marks.
The weight is zero if a mark is absent. In particular
\(W_{kk}(\{k\})=1\): parity cancellation retains the marked root.
Set
\[
 \alpha_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\qquad
 Q_k(C)=\frac{\alpha_C^2}{F_k}\sum_xw_xW_{xk}(C),\qquad
 R_C(h)=\frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}{\alpha_C}.
                                                                  \tag{PG6}
\]
The original component decomposition normalizes \(Q_k\); equivalently
it is the mixture \(\sum_xw_xG_{xk}Q_{xk}/F_k\), with zero channels
given zero weight without dividing by their \(G_{xk}\). The definition
uses all integer currents and the full source. [RP, §1; AM59, §§2.1–2.2]

Extend complement means, covariances, and higher multilinear cumulants by
zero when any argument is deleted. At zero field put
\[
 B_C= A-\widetilde A_{\Lambda\setminus C},\qquad
 M_C=\sum_{i\in C}q_i=\operatorname{tr}_{I_*}B_C.                \tag{PG7}
\]
The trace equality holds on every positive-\(Q_k\) component with
\(F_k>0\). Such a component stays in the positive-coupling component
of its marked positive source, where every vertex has \(F_i>0\).
The matrix \(B_C\) is symmetric and entrywise nonnegative, with
\((B_C)_{ii}=q_i1_{\{i\in C\}}\). **No positive-semidefinite
deletion order is asserted for \(B_C\).**

For later clarity our one-source three-index tensor is denoted by \(P\):
\[
 P_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)
        =2f_k E_{Q_k}(B_C)_{ij},\qquad T_0=\|P\|_{\rm HS}^2.
                                                                  \tag{PG8}
\]
This is HM's \(\mathfrak a\), not HM's four-index pure-spin tensor
called \(P\). The identity is RP1 at zero field with its three
square-root rate weights. Define
\[
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).             \tag{PG9}
\]
This is precisely RP3/HM3. Norms and inner products sum over all ordered
physical indices in \(I_*\), including every diagonal and coincidence.
If \(I_*\ne\varnothing\), an active root satisfies
\(P_{kkk}=2f_kq_k>0\) and every supported pair satisfies
\(g_k(C,D)\ge q_k^2>0\). Thus \(T_0>0\), and PG8 verifies
\(\sum\Pi_0=1\). The square remains the square of the \(Q_k\)
mean. If \(I_*\) is empty, the source tensor vanishes and no normalized
\(\Pi_0\) or ratio by \(T_0\) is formed.

The bare root law PG6 is meaningful also for \(q_k=0,F_k>0\).
The Gram law PG9 uses only active roots. This distinction requires no
limiting division by \(q_k\) and does not discard a positive Gram term.

## 2. Exact signed-cumulant inputs and selected anchors

For \(2r\) labelled occurrences define
\[
 {\cal U}_{2r}(Y_1,\ldots,Y_{2r})
       =(-1)^{r-1}\kappa_{2r,0}(Y_1,\ldots,Y_{2r}).
\]
We adopt the finite internally proved AM59 statement: for every finite
order and repeated physical pins,
\({\cal U}_{2r}\ge0\) and
\(\partial_{J_{ab}}{\cal U}_{2r}\ge0\) for distinct pairs, including
the derivative at an absent edge of coupling zero. AM59 gives its own
marked-block/current proof; this manuscript does not assume an unverified
auxiliary statement in the CJN proof audit. The theorem statements remain
credited to the sources identified by AM59. [AM59, AM-2 and §§2–6]

Nonnegative multilinear arguments preserve the sign. For each component,
coupling monotonicity gives
\[
 D_C^{(2r)}={\cal U}_{2r}^{\Lambda}
          -\widetilde{\cal U}_{2r}^{\Lambda\setminus C}\ge0
          \quad\hbox{entrywise}.                              \tag{PG10}
\]
If all pins survive, turn all couplings incident to \(C\) down to zero
and integrate monotonicity. The surviving marginal is the induced
complement. If a pin is deleted, its extended complement argument is
zero, and the full sign proves the claim. This includes repeated pins
inside or outside \(C\), isolated retained spins, and nonnegative weights.

We use the old selected-pair inequality E15/OM10, whose derivation is
included to identify its exact scope. In a factor of degree \(2r\ge4\)
select two labelled occurrences \(a,b\), and let \(L\) be its other
\(2r-2\) occurrences. Then
\[
 0\le {\cal U}_{2r}(a,b,L)
 \le\sum_{\substack{S\subset L\\ |S|\ {\rm odd}}}
       {\cal U}_{|S|+1}(a,S)
       {\cal U}_{2r-1-|S|}(b,L\setminus S).                    \tag{PG11}
\]
To verify it, for distinct physical anchors let \(K(h)=\log Z(h)\).
The exact finite identity
\(\partial_{J_{ab}}K=K_{ab}+K_aK_b\) gives, after the labelled
\(2r-2\) derivatives and evaluation at zero,
\[
 \partial_{J_{ab}}{\cal U}_{2r-2}(L)
 =-{\cal U}_{2r}(a,b,L)
   +\sum_{\substack{S\subset L\\ |S|\ {\rm odd}}}
       {\cal U}_{|S|+1}(a,S)
       {\cal U}_{2r-1-|S|}(b,L\setminus S)\ge0.                \tag{PG12}
\]
Odd allocations are the only surviving ones by zero-field parity.
AM59 applies after adding an absent pair with coupling zero. If the
physical anchors coincide, differentiating an auxiliary constant
interaction \(t\sigma_a^2=t\) gives zero; the same finite identity
makes PG11 an equality. There is no appeal to a self-loop monotonicity
theorem. If a source occurrence is selected or allocated, first expand
\(X=\sum_xw_x\sigma_x\) and sum the physical-spin inequalities.
The source still occurs exactly once in each term. All labelled subsets
are retained when physical arguments happen to coincide. For \(r=2\)
there are **two** terms. PG11 never asserts an arbitrary fixed covariance
matching for a sixth or higher cumulant.

The coefficient bookkeeping is the old one-spin recurrence. Set
\[
 K_r=(-1)^{r-1}\kappa_{2r}(\varepsilon),\qquad
 \Pr(\varepsilon=1)=\Pr(\varepsilon=-1)=\tfrac12,
 \qquad K_1=1.
\]
Writing \(\ell(z)=\log\cosh z\), the identity
\(\ell''=1-(\ell')^2\) gives
\[
 K_r=\sum_{\substack{s=1,\ldots,2r-3\\s\ {\rm odd}}}
       {2r-2\choose s}K_{(s+1)/2}K_{(2r-1-s)/2},\quad r\ge2.
                                                                  \tag{PG13}
\]
Indeed differentiate the scalar identity \(2r-2\) times. Only odd
numbers of derivatives on its two \(\ell'\) factors survive at zero;
their signs, together with the minus sign, give PG13. In particular all
\(K_r\) are positive, and \(K_1,K_2,K_3,K_4=1,2,16,272\).
These are multiplicity costs of the complete selected-anchor split,
including both terms at \(r=2\), not proposed new Ursell signs.

## 3. Connected four-endpoint networks: cycle reduction

We now prove the network estimate needed for the original Gram weight.
Its formal graph is built before any physical values are assigned.

Consider a finite connected bipartite incidence multigraph with:

- four formal degree-one leaves labelled \(X,k,i,j\);
- \(n\) distinct formal internal variable vertices, each of degree two;
- factor vertices \(v\), each of even degree \(2r_v\ge2\), representing
  \({\cal U}_{2r_v}\) on its incident labelled occurrences.

Each internal variable is summed over \(I_*\) with one factor \(q\).
The three observation leaves carry their factors
\(\sqrt{q_k},\sqrt{q_i},\sqrt{q_j}\); the source leaf is the full
\(X\). All other occurrences in this unweighted description are physical
spins. The resulting nonnegative three-index tensor is denoted by
\(\mathcal N\). Distinct formal variables and leaves may subsequently
receive the same physical value. Multiple incidences between a variable
and a factor are allowed, and are not collapsed.

**Network claim.** For every such graph,
\[
 \boxed{\qquad
 \|\mathcal N\|_{\rm HS}
       \le \frac{\prod_vK_{r_v}}{2}\,\|P\|_{\rm HS}.
 \qquad}                                                       \tag{PG14}
\]
The factor \(1/2\) is essential; the terminal tree contains a single
fourth-order factor of one-spin cost \(K_2=2\).

### 3.1. A legal split lowers the actual cycle rank

Let \(F_{\rm fac}\) be the number of factors. The number of incidence
edges is \(E=2n+4\); the number of vertices is
\(V=n+4+F_{\rm fac}\). Since the graph is connected, its cycle rank is
\[
 \beta=E-V+1=n+1-F_{\rm fac},\qquad
 \sum_v(r_v-1)=n+2-F_{\rm fac}=\beta+1.                       \tag{PG15}
\]
These identities also apply to multigraph cycles of length two.

If \(\beta>0\), take a simple cycle. It contains a factor of degree
at least four. Otherwise every factor on the cycle has degree two, and
every variable there already has degree two, so every cycle vertex has
no edge leading out of the cycle. The cycle would be the whole connected
component, contrary to the presence of the four leaves.

Choose such a factor and its two incidences on this cycle as the selected
anchors in PG11. The remainder of the cycle is an external path joining
the two corresponding variable vertices without visiting the factor.
For a two-edge cycle the two vertices are the same internal variable;
the two incidences are still distinct anchors.

In each summand of PG11, replace the factor by its two child factors,
putting one selected anchor at each child as the formula prescribes.
The external path connects those children in the new incidence graph.
Every component remaining after removal of the old factor attaches to
at least one of its old ports, since the old graph was connected.
It therefore attaches to a child, and both children belong to the same
connected component. The entire replacement graph is connected for
**every** odd subset in PG11, not just for a chosen favorable subset.

The split redistributes the old incidences without adding or removing
an incidence edge. It leaves the variables and four leaves unchanged,
and increases \(F_{\rm fac}\) by one. Consequently \(\beta\) decreases
by exactly one. A source-free closed trace cannot separate at this step.
The argument concerns formal ports, so physical coincidences, zero
correlations, and assignments with zero product do not change it.

### 3.2. The terminal tree and its four arms

After finitely many legal splits the graph is connected and \(\beta=0\),
so it is a tree. PG15 gives \(\sum_v(r_v-1)=1\): exactly one factor
has degree four and every other factor has degree two. Equivalently the
tree identity \(\sum(\deg-2)=-2\), after its four leaves and all
degree-two variable vertices are counted, gives the same conclusion.
Removing the unique degree-four factor leaves four disjoint paths ending
at the four labelled leaves. There are no additional paths or closed
traces; all noncore factors and internal variables have degree two.

Let \(t_X,t_k,t_i,t_j\) be the numbers of covariance factors on these
four arms. There are \(n\) covariance factors in total, so
\(t_X+t_k+t_i+t_j=n\). Define for a nonnegative physical source
coefficient vector \(u\)
\[
 P(u)_{abc}={\cal U}_4(\textstyle\sum_xu_x\sigma_x,s_a,s_b,s_c).
\]
The terminal tree contracts exactly to
\[
 (A^{t_k}\otimes A^{t_i}\otimes A^{t_j})P(u),\qquad
                u=(D_qG)^{t_X}w.                              \tag{PG16}
\]
Each tensor power acts on its indicated ordered observation index.

Here is the weighting check, without dividing by a rate. On an observation
arm with one covariance and internal pin \(a\), its factors contain
\(\sqrt{q_k}G_{ka}q_a\). Pair one \(\sqrt{q_a}\) with the core
pin, leaving \(A_{ka}\). Iterating gives the stated power of \(A\).
An empty arm is the identity. On a one-covariance source arm the new core
coefficient is \(q_a\sum_xG_{ax}w_x=(D_qG w)_a\). Iteration places
\(D_q\) on the **left** of each \(G\), giving the source vector in
PG16. Only indices in \(I_*\) were summed; the full-graph formula is
equal to this restricted one. Indeed \(w\) is supported on source
components, \(G\) cannot connect to a source-free component, and a
zero-rate site contributes zero after multiplication by \(D_q\).

By PG3 and positivity,
\[
 0\le D_qGw=qF\le w,\qquad
 0\le (D_qG)^s w\le w\quad(s\ge0),\qquad
                  0\le P((D_qG)^s w)\le P(w)=P.              \tag{PG17}
\]
The last comparison is source linearity through the nonnegative
\({\cal U}_4(\sigma_x,s_a,s_b,s_c)\) kernel. Source sites with zero
observation rate remain present when the source arm is empty.
Using PG5 on the three observation legs and then entrywise norm
monotonicity proves that every terminal tree has norm at most
\(\|P\|_{\rm HS}\). The real spectral bound is used only on the
adapted source-active block. The auxiliary vector \(u\) is a proof
payment, never a replacement of the original source in the law.

### 3.3. The exact total splitting cost

At a factor of degree \(2r\), the child half-degrees are
\((|S|+1)/2\) and \((2r-1-|S|)/2\). Summing the products of their
one-spin costs over **all labelled odd subsets** gives \(K_r\) by
PG13; all other factors keep their costs. At a terminal tree the product
of costs is exactly \(K_2=2\).

Induct on \(\beta\). At zero, the terminal estimate just proved is
PG14 because its prefactor is \(2/2=1\). At positive \(\beta\), PG11
gives an entrywise upper bound by a sum of nonnegative child networks.
Use entrywise norm monotonicity, the triangle inequality, and the
induction hypothesis on each connected child graph. The sum of their
prefactors is \(\prod_vK_{r_v}/2\) by PG13. This proves PG14.
No current BK/FKG, covariance deletion PSD order, or arbitrary higher
fixed-matching inequality has been used.

## 4. The complete source derivative and its coefficient

For finite field differentiation let \(z\in\mathbb R^{I_*}\),
\(h_i=\sqrt{q_i}z_i\) on \(I_*\), and \(h_i=0\) elsewhere. Define
\[
 \mathcal C(z)=\operatorname{Cov}_h(s),\quad
 r(z)=\operatorname{Cov}_h(X,s),\quad
 d_C(z)=\sqrt{D_q}(m_h-\widetilde m_h^C),\quad
 H_C(z)=R_C(h)^2,\quad L_C(z)=M_C-\|d_C(z)\|^2,
 \qquad \Delta=\sum_{a\in I_*}\partial_{z_a}^2.
\]
The old RP8/HM4 exact identity, including its original normalization, is
\[
 f_kE_{Q_k}[H_C(z)L_C(z)]=(\mathcal C(z)r(z))_k.
                                                                  \tag{PG18}
\]
The factors \(f_k,Q_k,q,w\) are fixed at zero field. They are not
field-dependent normalizers to be differentiated. All sums are finite
over sites and components; finite partition analyticity justifies all
derivatives near zero.

For \(n\ge1\), define the three-index tensor
\[
 (\Gamma_n)_{kij}
 =(-1)^n\left.\partial_{z_i}\partial_{z_j}
             \Delta^{n-1}(\mathcal C(z)r(z))_k\right|_{z=0}.
                                                                  \tag{PG19}
\]
If \(S_k(h)=\sum_mq_m\operatorname{Cov}_h(\sigma_k,\sigma_m)
\operatorname{Cov}_h(X,\sigma_m)\), the same formula is
\((-1)^n\sqrt{q_k}\partial_i\partial_j\Delta^{n-1}S_k(0)\).
This is the conversion of the unweighted root to the weighted tensor;
it introduces no additional \(F_k\) or inverse \(q_k\).

Expand
\((\mathcal C r)_k=\sum_{m\in I_*}
\operatorname{Cov}_h(s_k,s_m)\operatorname{Cov}_h(X,s_m)\).
For one summand of \(\Delta^{n-1}\), the \(2n\) labelled derivative
occurrences are
\[
 i,j,\ell_1,\ell_1,\ldots,\ell_{n-1},\ell_{n-1}.
\]
The occurrences remain distinct even when some physical values agree.
Only even allocations between the two covariance factors survive at zero.
An allocation of \(2a\) derivatives to the first factor and \(2n-2a\)
to the second has common sign \((-1)^n\); after the sign in PG19 its
two factors are \({\cal U}_{2a+2}\) and \({\cal U}_{2n-2a+2}\).
Their common summation pin \(m\) connects the two factors. The other
internal variables are \(\ell_1,\ldots,\ell_{n-1}\), each with two
incidences. Its four formal leaves are \(X,k,i,j\). Thus every term is
exactly a connected four-endpoint network of §3, with \(n\) internal
variables and \(2n+4\) ports, before physical coincidences are assigned.

For an explicit weight check, suppressing the labelled arguments allocated
to each factor, one such term has the form
\[
 \sqrt{q_kq_iq_j}
 \sum_{m,\ell_1,\ldots,\ell_{n-1}}q_m\prod_{b=1}^{n-1}q_{\ell_b}
 \ {\cal U}_{2a+2}(\sigma_k,\sigma_m,\hbox{allocated spin slots})
 \ {\cal U}_{2n-2a+2}(X,\sigma_m,\hbox{remaining spin slots}).
                                                                  \tag{PG20}
\]
This contains each square-root rate on an external observation once,
each internal rate once, and the full source once. A physical equality
between \(m,\ell_b,k,i,j\) does not cancel any of these labelled weights.

There are \({2n\choose2a}\) such allocations for a fixed \(a\),
including all multiplicities. Apply PG14 to each, and sum by the triangle
inequality. The result is
\[
 \|\Gamma_n\|_{\rm HS}
 \le \frac12\sum_{a=0}^n{2n\choose2a}
                       K_{a+1}K_{n-a+1}\,\|P\|_{\rm HS}
 =\frac{d_n}{2}\|P\|_{\rm HS}.                                \tag{PG21}
\]
To verify the last equality, \((\log\cosh z)''=\sech^2z\) has
\(2a\)-th derivative \((-1)^aK_{a+1}\) at zero. Leibniz differentiation
of its square gives
\[
 d_n=\sum_{a=0}^n{2n\choose2a}K_{a+1}K_{n-a+1}>0,\qquad d_0=1.
                                                                  \tag{PG22}
\]
For example the sums give \(d_1=4\), \(d_2=56\), \(d_3=1504\),
and \(d_4=64256\). The source norm bounds for \(n=1,2\) are
respectively \(2\|P\|\) and \(28\|P\|\), consistent with the
older GM/HM payments. No computer coefficient calculation is needed.

## 5. Positive component extraction with repeated labels

All tensors in this section concern one fixed supported component \(C\).
Write \(\phi_C=\log R_C\). At zero, \(\phi_C(0)=0\) and
\(d_C(0)=0\); parity and PG10 give, for labelled derivative slots,
\[
 \partial^{2r}\phi_C(0)=(-1)^rD_C^{(2r)},\qquad
 \partial^{2r-1}(d_C)_u(0)
       =(-1)^{r-1}D_C^{(2r)}(u,\cdot),                         \tag{PG23}
\]
while the opposite parities vanish. In particular
\(D_C^{(2)}=B_C\) on the weighted block.

The labelled exponential formula for \(H_C=e^{2\phi_C}\) sums over
partitions of derivative occurrences into nonempty blocks. At zero only
even blocks remain. Every term of total degree \(2a\) has sign
\((-1)^a\), since a block of size \(2r\) contributes
\(2(-1)^rD_C^{(2r)}\); after removing that sign all factors and
coefficients are nonnegative.

For a nonzero even derivative of \(L_C=M_C-\sum_u(d_C)_u^2\), each
surviving allocation between the two \(d_C\)'s has odd sizes
\(2r-1,2s-1\). If their total is \(2b\), then \(r+s=b+1\).
Their sign is \((-1)^{b-1}\), and the minus sign in \(L_C\) changes
it to \((-1)^b\). All remaining factors and coefficients are
nonnegative. Also \(L_C(0)=M_C\ge0\). Consequently every labelled
Leibniz term of
\[
 (-1)^n\partial_{z_i}\partial_{z_j}\Delta^{n-1}(H_CL_C)(0)
\]
is nonnegative. This sign statement uses entrywise deletion differences,
not a PSD assertion about \(B_C\), and imposes no coordinate concavity
claim at a nonzero field.

Retain one specified positive subcollection: put no derivatives on
\(L_C\), and partition the \(2n\) derivative occurrences of \(H_C\)
into the designated pair \((i,j)\) and the \(n-1\) designated
diagonal pairs \((\ell_b,\ell_b)\). This one labelled partition
contributes
\[
 2^n M_C(B_C)_{ij}\prod_{b=1}^{n-1}(B_C)_{\ell_b\ell_b}
\]
after the sign \((-1)^n\) is applied. Even when \(i=j\), or when
some \(\ell_b\) coincide with each other or the external pins, this
is one particular partition of labelled occurrences. It receives its
factor \(2^n\) and no extra factorial. Other partitions with the same
physical tensor value remain nonnegative and can be dropped. Summing
the labelled internal values and using PG7 yields the exact lower bound
\[
 (-1)^n\partial_i\partial_j\Delta^{n-1}(H_CL_C)(0)
       \ge 2^n M_C^n(B_C)_{ij}.                                \tag{PG24}
\]

Define for every integer \(n\ge0\)
\[
 (c_n)_{kij}=2f_k E_{Q_k}[M_C^n(B_C)_{ij}].                     \tag{PG25}
\]
In particular \(c_0=P\) by PG8. For \(n\ge1\), differentiating
PG18 and applying PG24 gives the entrywise tensor inequality
\[
 \Gamma_n\ge2^nf_kE_{Q_k}[M_C^nB_C]
              =2^{n-1}c_n\ge0.
\]
Entrywise norm monotonicity and PG21 now imply
\[
 \boxed{\quad
 \|c_n\|_{\rm HS}
       \le2^{1-n}\|\Gamma_n\|_{\rm HS}
       \le2^{-n}d_n\|P\|_{\rm HS}=D_n\|P\|_{\rm HS}
       \quad(n\ge1).
 \quad}                                                        \tag{PG26}
\]
For \(n=0\) the same final norm statement uses \(c_0=P,D_0=1\)
directly; no \(\Delta^{-1}\) or fictitious \(\Gamma_0\) is used.
The factor \(f_k=\sqrt{q_k}F_k\) in PG25 is the same fixed factor
in PG18, so the root weight has been retained on both sides.

## 6. Payment in the original full Gram law

For fixed \(k\), the two components in PG9 are independent under
\(Q_k\otimes Q_k\) **before** multiplication by their Gram density.
For any integers \(p,q\ge0\), finite sums give
\[
 \begin{aligned}
 E_{\Pi_0}M_C^pM_D^q
 &=\frac4{T_0}\sum_{k\in I_*}f_k^2
       E_{Q_k\otimes Q_k}
          [M_C^pM_D^q\langle B_C,B_D\rangle_{\rm HS}]\\
 &=\frac4{T_0}\sum_{k\in I_*}f_k^2
       \left\langle E_{Q_k}[M_C^pB_C],
                     E_{Q_k}[M_C^qB_C]\right\rangle_{\rm HS}\\
 &=\frac{\langle c_p,c_q\rangle_{\rm HS}}{T_0}
 \le\frac{\|c_p\|_{\rm HS}\|c_q\|_{\rm HS}}{T_0}
 \le D_pD_q.
 \end{aligned}                                                 \tag{PG27}
\]
This proves PG1, including \(p=0\), \(q=0\), and \(p=q=0\).
The denominator is exactly \(T_0=\|P\|^2\), and the second component
is its full original component throughout. The calculation does not
replace \(\|E B_C\|^2\) by \(E\|B_C\|^2\), discard \(g\),
or assume a lower bound on a bare-current mean square. All active roots
are included in the Hilbert--Schmidt norm. In particular PG27 does not
assert the same universal bound for every fixed-root conditional Gram law.

## 7. Square-root exponential consequences and precise limits

The positive scalar coefficients satisfy
\[
 \sum_{n=0}^{\infty}\frac{d_n z^{2n}}{(2n)!}
                =\sec^4z,\qquad |z|<\pi/2.                   \tag{PG28}
\]
This is the Taylor series of \(\sech^4(iz)\); PG22 verifies positivity
of every coefficient. Apply Tonelli to the nonnegative double series of
the two hyperbolic cosines and use PG27 term by term. For
\(0\le\eta,\zeta<\pi/\sqrt2\), its two scalar sums are
\(\sec^4(\eta/\sqrt2)\) and \(\sec^4(\zeta/\sqrt2)\), which
proves PG2. These bounds are uniform over the entire finite class PG3;
no passage to a limiting component law was used.

Since \(e^x\le2\cosh x\) for \(x\ge0\), consequences include
\[
 E_{\Pi_0}e^{\eta\sqrt{M_C}}
       \le2\sec^4(\eta/\sqrt2),\qquad
 E_{\Pi_0}e^{\eta\sqrt{M_C}+\zeta\sqrt{M_D}}
       \le4\sec^4(\eta/\sqrt2)\sec^4(\zeta/\sqrt2).           \tag{PG29}
\]
For the total mass and the same allowed \(\eta\),
\[
 E_{\Pi_0}e^{\eta\sqrt{M_C+M_D}}
       \le4\sec^8(\eta/\sqrt2),                              \tag{PG30}
\]
using \(\sqrt{M_C+M_D}\le\sqrt{M_C}+\sqrt{M_D}\). Constants and
the allowed square-root parameter range are upper bounds, with no
sharpness assertion.

All fixed powers are uniformly integrable over any such family of
original Gram laws. For example define
\(J_n=\sum_{p=0}^n{n\choose p}D_pD_{n-p}\). Then
\(E(M_C+M_D)^n\le J_n\), and for real \(r\ge0\), integer \(n>r\),
and \(L>0\),
\[
 E_{\Pi_0}[(M_C+M_D)^r1_{\{M_C+M_D>L\}}]
                   \le J_nL^{r-n}.                            \tag{PG31}
\]
This also controls tails of any fixed product of powers by comparison
with the corresponding power of the total mass.

These statements concern the original **initial auxiliary** measure
\(\Pi_0\). RP5/HM15's actual posterior expression still contains one
common output and the factor
\[
 \frac{e^{-t(M_C+M_D)}}{g_k(C,D)}
 \int\frac{(p_{C,t}^0(y))^2(p_{D,t}^0(y))^2}{p_t(y)^3}
       \langle\mathsf H_C(h(t,y)),\mathsf H_D(h(t,y))\rangle\,dy.
\]
The moment proof supplies no relative bound on this signed
Hessian/score and shared-density kernel. It proves no uniform linear
\(e^{\lambda M}\) budget, no actual complete-observation relative
posterior estimate, no infinite nonlocal component-law construction,
and no critical conformal scaling limit. These remain OPEN.

## 8. Sources, priority, authorship, and review boundary

The companion source JSON gives exact paths, byte identities, actual
reading ranges, and the final protection boundary. The citations used
above refer to the following precise local proof sources:

- **RP:** `root-pair-posterior-budget.md`, especially RP1/RP3/RP8 and its
  original complete-current definitions. These are old identities.
- **HM:** `gram-component-second-moment.md`, especially HM1–4 and
  HM8–14. HM reproduces the older GM7 first-moment identity and establishes
  the original-\(\Pi_0\) same-component second moment 14, mixed moment 4,
  and total second moment 36. These are not new here.
- **AM59:** `all-order-coupling-monotonicity.md` at fixed branch commit
  `62990e040e160b802fbe00f9ccb04153aae9182e`, blob
  `46c8717eda97e0b68b39a30870c454fee9cbeb36`, with its full source, two
  complete independent reviews, and intake. Its finite internal proof
  supplies all-order signs and coupling monotonicity. Existing reviews
  of AM59 are not votes for this manuscript.
- **E/OM:** the old selected-pair E15 and its complete reconstruction
  OM10–11; the one-spin recurrence OM8; and OM's external-path method for
  connected two-endpoint networks. The original frozen OM main/source/
  freeze and the separate AM59 premise-adoption trio remain unchanged.
  The present proof reconstructs its needed recurrence and splitting
  mechanism and does not use the pending OM all-moment theorem as a
  black-box premise.

The source-side topology here has four endpoints, leaves a single
\({\cal U}_4\) core, and pays its three observation legs in tensor norm.
This is the new step permitting PG27 for the original Gram density.
The writer developed this bridge and its proof from the earlier joint
network work. Root supplied substantive author-side checks and refinements
of the cycle-rank reduction, the terminal \(K_2=2\) factor, the exact
\(\Gamma_n\) and \(2^{n-1}c_n\) coefficients, the ordered source
chain, and the joint \(\sec^4\) consequence. Root also contributed
the original OM all-order external-path direction. Both are on the
mathematical author side; neither supplies an independent vote.

A scoped search also located this unit's earlier discussion of peer
CMT130. The writer read only the stated portions of that local discussion
in this phase, not the peer CMT130 body. That report concerns a different
four-mark two-current law on a fixed \(\mathcal H_A\) envelope family;
it is a priority-scope lead, not a premise or a transfer to PG9. No
exhaustive literature-priority claim is made here.

Every proof and coefficient calculation above is analytic. No mathematical
program, simulation, enumeration, or symbolic verification was used.
`uv run python` is used only for file identities and JSON/LF checks.
New writes are confined to `occupation_research/pi_all_moments/`.
No frozen predecessor, other unit, repository or remote ref is changed;
no AGENTS2 body is read. Author readback and a separate author freeze
are administrative evidence, not mathematical approval. This complete
new result requires its own full nonauthor review before adoption.
