# A squared-correlation port cost for the original current response

**Unit Ising 3.3.2. Formation coauthors: /root and /root/geometry_bridge.
Writer: /root/geometry_bridge. Complete independent review and actual author
acceptance are preserved in the [PH review reader](review-port-hilbert-schmidt-loop-cost-and-original-row.md).
The original critical non-Gaussian conformal-limit target remains OPEN.**

The accepted [MP theorem][MP] bounds the actual common cut normalizer by
an alternating-loop series. We give a dimension-free matrix bound for that
series, an explicit admissible cut reduction, and a lower response score
whose only geometric denominator is a sum of squared port correlations.
For the complete component under the original susceptibility endpoint row,
that cost has a genuine first moment of order at most
\(\chi_\beta[1+\log(1+\chi_\beta)]\), uniformly below criticality.
Its actual finite-volume first moments also converge at each fixed parameter.
The response numerator still needs a lower-tail estimate under that same row.

## 1. Finite ports and the retained common denominator

Let \(H\) be a finite zero-field ferromagnetic pair-Ising graph with finite
nonnegative couplings \(J_e\). Fix a nonempty vertex set \(S\), write
\(D=H\setminus S\) for the full induced complement, and select distinct
actual cut edges \(e_i=p_i a_i\), with \(p_i\in S,a_i\in D\),
\(1\le i\le m\). Physical endpoints may repeat; an actual edge appears once.
Choose base transmissions \(0\le q_i\le\tanh J_{e_i}<1\).
All correlations in \(S,D\) use their actual free induced laws with the
original internal couplings; \(G_F(u,v)=E_F(\sigma_u\sigma_v)\) and
\(V_F(f)=E_F(\sum_{x\in F}f_x\sigma_x)^2\).
For \(f\ge0\), put \(X_D=\sum_{x\in D}f_x\sigma_x\)
and retain the ordered quantities
\[
 \begin{split}
 d_{H,S}(f)&=\sum_{u,v\in D}f_uf_v\{G_H(u,v)-G_D(u,v)\},\\
 T_{H,S}(f)&=\sum_{(u,v):\,u\in S\ {\rm or}\ v\in S}f_uf_vG_H(u,v),\\
 \Delta_{H,S}(f)&=V_H(f)-V_D(f1_D)=T_{H,S}(f)+d_{H,S}(f).
 \end{split}
 \tag{PH1}
\]
The cut response numerator is the actual MP two-index numerator
\[
 N_2(q;f)=\sum_{i<j}q_iq_jG_S(p_i,p_j)
       \operatorname{Cov}_D(X_D^2,\sigma_{a_i}\sigma_{a_j})\ge0.
 \tag{PH2}
\]
Repeated exterior endpoints give a zero covariance, because their spin
product is one. Repeated internal endpoints instead give correlation one.
These statements do not cancel any distinct cut-edge index.

For comparison transmissions \(u_i\in[0,q_i]\), retain the original
internal couplings, use \(K_i=\operatorname{arctanh}u_i\) on the selected
cut edges and remove the other cut edges. These are genuine ferromagnetic
reductions. With normalized spin partition sums, their exact marginal is
\[
 M_u(\sigma_D)=E_S\prod_i(1+u_i\sigma_{p_i}\sigma_{a_i}),\qquad
 \mathfrak D(u)=E_DM_u,\qquad
 \frac{d(\mu_{H_u}|_D)}{d\mu_D}=\frac{M_u}{\mathfrak D(u)}.
 \tag{PH3}
\]
Indeed the partition ratio is
\(Z_{H_u}/(Z_SZ_D)=(\prod_i\cosh K_i)\mathfrak D(u)\).
Only the cosh factors cancel in the marginal density. Every factor in
\(M_u\) is strictly positive. Expanding over even cut-index subsets and
using GKS on the ordered terms of \(X_D^2\) makes all numerator covariances
nonnegative. Retaining the two-index terms together, then restoring the
original cut by GKS, gives the already accepted MP comparison
\[
 d_{H,S}(f)\ge
 \frac{\operatorname{Cov}_D(X_D^2,M_u)}{\mathfrak D(u)}
 \ge\frac{N_2(u;f)}{\mathfrak D(u)}.
 \tag{PH4}
\]
Thus the joint numerator is under one actual denominator. Multiple ports
may enter the same true component of \(D\); no artificial independent
copies or unchanged \(S\)-marginal assumption enter PH3--4.

Define the symmetric, entrywise nonnegative port matrices
\[
 (A_0)_{ij}=1_{i\ne j}\sqrt{q_iq_j}\,G_S(p_i,p_j),\qquad
 (B_0)_{ij}=1_{i\ne j}\sqrt{q_iq_j}\,G_D(a_i,a_j).
 \tag{PH5}
\]
Only the index diagonal is zeroed. These matrices need not be positive
semidefinite, and \(A_0B_0\) need not be symmetric. Let
\[
 \begin{split}
 P_*&=\|A_0\|_{\rm op}\|B_0\|_{\rm op},\qquad
 H_*=\|A_0\|_{\rm F}\|B_0\|_{\rm F},\\
 E_\partial&=\tfrac12(\|A_0\|_{\rm F}^2+\|B_0\|_{\rm F}^2)
 =\frac12\sum_{i\ne j}q_iq_j
       \{G_S(p_i,p_j)^2+G_D(a_i,a_j)^2\}.
 \end{split}
 \tag{PH6}
\]
Here the operator norm is the Euclidean singular-value norm, and the
Frobenius norm is the square root of the sum of squared entries. Consequently
\(0\le P_*\le H_*\le E_\partial<\infty\). Empty matrices have all these
costs zero.

## 2. A Hilbert--Schmidt bound without positive semidefiniteness

For every integer \(k\ge1\), entrywise nonnegativity and Frobenius
Cauchy--Schwarz give
\[
 0\le\operatorname{Tr}((A_0B_0)^k)
 \le H_*P_*^{k-1}.
 \tag{PH7}
\]
To prove the upper bound, use the exact factorization
\((A_0B_0)^k=A_0(B_0A_0)^{k-1}B_0\) and
\[
 |\operatorname{Tr}(A_0Y)|\le\|A_0\|_{\rm F}\|Y\|_{\rm F},\qquad
 \|(B_0A_0)^{k-1}B_0\|_{\rm F}
 \le\|B_0A_0\|_{\rm op}^{k-1}\|B_0\|_{\rm F}.
\]
The operator norm of \(B_0A_0\) is at most \(P_*\).
The first trace inequality follows directly by pairing entries with the
transposed entries of \(Y\); it assumes no matrix positivity. For \(k=1\)
the right side of PH7 is simply \(H_*\). If \(P_*=0\), one of the two
matrices is zero, so \(H_*=0\) and every trace vanishes. This handles the
zero case without a division or a convention for a logarithmic quotient.

Scale the transmissions by \(u_i=a q_i\), where \(0\le a\le1\), and write
\(t=a^2\). The two matrices scale to \(aA_0,aB_0\), and the numerator
scales to \(tN_2(q;f)\). If \(tP_*<1\), PH7 bounds the whole loop series:
\[
 \begin{split}
 \mathscr L_t
 &=\frac12\sum_{k\ge1}\frac{t^k\operatorname{Tr}((A_0B_0)^k)}k\\
 &\le\frac{tH_*}{2}\sum_{k\ge1}\frac{(tP_*)^{k-1}}k
 \le\frac{tH_*}{2(1-tP_*)}.
 \end{split}
 \tag{PH8}
\]
For \(P_*>0\), the intermediate upper bound is exactly
\(-H_*\log(1-tP_*)/(2P_*)\). We will only need the final elementary bound.
Since \(\rho(tA_0B_0)\le tP_*<1\), the accepted MP9 theorem applies to the
actual denominator in PH3 and gives
\[
 1\le\mathfrak D(aq)\le e^{\mathscr L_t},\qquad
 d_{H,S}(f)\ge t e^{-\mathscr L_t}N_2(q;f).
 \tag{PH9}
\]
MP9's labelled double-Wick and alternating-cycle proof is the input here.
PH7--8 replace its dimension-times-spectral-radius trace estimate; they
do not claim a new raw Wick theorem or transfer the spin law to Gaussians.

First, \(t=(1+2H_*)^{-1}\) has \(tP_*<1\) and
\(\mathscr L_t\le H_*/[2(1+H_*)]<1/2\). More directly for a single
squared-correlation cost, choose
\[
 a_\partial=(1+2E_\partial)^{-1/2},\qquad
 u_i=a_\partial q_i,\qquad
 \mathscr L_{a_\partial^2}
 \le\frac{H_*}{2(1+2E_\partial-P_*)}
 \le\frac{E_\partial}{2(1+E_\partial)}<\frac12.
 \tag{PH10}
\]
All denominators are positive, and
\(\rho(a_\partial^2 A_0B_0)\le E_\partial/(1+2E_\partial)<1\).
The actual reduced couplings \(\operatorname{arctanh}(a_\partial q_i)\)
are finite and at most \(J_{e_i}\). We obtain the finite theorem
\[
 \boxed{\quad
 c_\partial(H,S;f):=\frac{e^{-1/2}N_2(q;f)}{1+2E_\partial}
 \le d_{H,S}(f),\qquad
 \Delta_{H,S}(f)\ge T_{H,S}(f)+c_\partial(H,S;f).
 \quad}
 \tag{PH11}
\]
There is no explicit port-count factor in this denominator. The geometric
cost can still grow with the hole; this is not a uniform bound on that cost.
For a slightly stronger two-norm version, \(t=(1+H_*+P_*)^{-1}\) in PH8
gives \(d\ge e^{-1/2}N_2/(1+H_*+P_*)\). PH11 retains the single cost
whose original-row first moment is controlled below; no optimization is needed.

All degeneracies remain literal. An empty cut or one selected edge has
\(N_2=0\) and zero loop series. Zero transmissions remove their terms
continuously. Repeated physical marks stay at their distinct indices as in
PH2 and PH5. If \(H_*=0\), the unscaled product has no loop trace and
\(\mathfrak D(q)=1\), so MP also gives \(d\ge N_2(q;f)\).
In particular \(B_0=0\) need not force \(N_2=0\): distinct actual exterior
components can have a nonzero joint response. Conversely, nilpotence of
\(A_0B_0\) does not imply \(P_*=0\). Zero source, source supported in
\(S\), disconnected induced graphs and \(D=\varnothing\) require no
additional division. No strict positive score is asserted for every hole.

## 3. Fixed finite holes and the entire summable source

Now use the original cubic model at a fixed \(0<\beta<\beta_c\), and fix
a finite \(S\). Take every actual cut edge and \(q_i=q=\tanh\beta\).
For a containing free box \(\Lambda\), the complement is the actual induced
\(D_\Lambda=\Lambda\setminus S\). Eventually every incident edge of \(S\)
is present, so the finite port list is fixed. Let \(D=\mathbb Z^3\setminus S\).

For a fixed nonnegative \(f\in\ell^1\), finite-source approximation and
free-hole local convergence pass each marked covariance in PH2. Explicitly,
discarding source mass \(\varepsilon\) changes \(X_D^2\) by at most
\(2\|f\|_1\varepsilon\) pointwise, and its covariance with a spin product
by at most \(4\|f\|_1\varepsilon\). Every \(B_0\) entry converges,
\(A_0\) is fixed, and the finite sum defining \(E_\partial\) converges.
The same ordered summable-source argument passes \(T,d,\Delta\).
Thus
\[
 E_{\partial,\Lambda}(S)\longrightarrow E_\partial(S),\qquad
 N_{2,\Lambda}(q;f)\longrightarrow N_2(q;f),\qquad
 0\le c_\partial(S;f)\le d_S(f),\quad
 \Delta_S(f)\ge T_S(f)+c_\partial(S;f).
 \tag{PH12}
\]
Here \(c_\partial\) retains PH11's closed formula. The proof takes the
finite comparison before this limit, so no infinite determinant or uniform
loop-series passage is required. It keeps the hole and parameter fixed;
no uniform convergence over growing holes or near criticality is asserted.

## 4. The original current law, full Gaussian and actual row limit

For clarity, the finite lattice current weight is
\(\omega_{\Lambda,\beta}(n)=\prod_e\beta^{n_e}/n_e!\), with source
partition \(\mathcal Z_\Lambda^A=\sum_{\partial n=A}\omega(n)\).
Here \(0\triangle y=\{0\}\triangle\{y\}\).
The two independent current factors have the separate denominator
\(\mathcal Z_\Lambda^\varnothing\mathcal Z_\Lambda^{0\triangle y}\),
and the original endpoint prefactor is
\(G_\Lambda(0,y)=\mathcal Z_\Lambda^{0\triangle y}/\mathcal Z_\Lambda^\varnothing\).
At \(y=0\), the source sets are both empty and the physical vertex zero
is still the root. Positive even edge counts are retained. Write \(S\)
for its complete component in \(n_1+n_2\), using edges of positive count.
The spin graphs on \(S\) and its complement always contain all their
induced original edges, rather than just occupied current edges.

At fixed \(\beta\), let \(g(z)=G_\beta(0,z)\), \(\chi=\sum_zg(z)<\infty\).
The endpoint probability and its actual finite counterpart are
\[
 Q=\frac1\chi\sum_y g(y)P_\beta^{\varnothing,0\triangle y},\qquad
 Q_\Lambda=\frac1{\chi_\Lambda(0)}
       \sum_{y\in\Lambda}G_\Lambda(0,y)P_\Lambda^{\varnothing,0\triangle y},
 \quad \chi_\Lambda(x)=\sum_{y\in\Lambda}G_\Lambda(x,y).
 \tag{PH13}
\]
Finite susceptibilities at distinct roots are not identified. All positive
lattice channels have nonzero partitions. On a general graph a channel
with zero prefactor would instead be omitted, not assigned a zero-denominator law.

For the original magnetic row fix admissible real \(R\ge1,s>0\) and
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 C_R=E_{\beta_c}^{\rm f}X_w^2,\quad\lambda=C_R/W,
 \quad\beta=\beta_c-\frac{s}{6\lambda}\in(0,\beta_c).
 \tag{PH14}
\]
The deletion loss remains \(\Delta_S(w)=V_\beta(w)-V_{\beta,D}(w1_D)\)
at this same subcritical parameter; only the normalizer \(C_R\) is critical.
No endpoint factor \(w_y\) enters PH13. The original finite measure is
\(\nu=\lambda^{-1}\sum_y g(y)P^{\varnothing,0\triangle y}=D_\chi Q\),
with its actual mass \(D_\chi=\chi/\lambda\). The comparison transmissions
of PH10 only change an auxiliary spin comparison, never these current laws.
Every original component contains zero, so its ordered touch is at least
\(w_0^2G(0,0)=1\). PH12 and GKS give
\[
 1\le T_S(w)+c_\partial(S;w)\le\Delta_S(w)\le C_R,
 \qquad
 \mathcal J:=\nu\!\left(\sqrt{C_R/\Delta_S(w)}\right)
 \le\mathcal B_\partial:=
 \nu\!\left(\sqrt{\frac{C_R}{T_S(w)+c_\partial(S;w)}}\right).
 \tag{PH15}
\]
At this fixed \(\beta\), EFNR makes the complete component finite almost
surely for every fixed endpoint, and hence under \(Q\).
The score is measurable on the countable space of finite vertex sets.
EFNR's complete-component theorem applies to this positive-count union,
not to a skeleton or an entire infinite current configuration.

The actual finite-row limit in PH15 is paid as follows. Keep the infinite
\(C_R,\lambda,\beta\) fixed and use \(w1_\Lambda\) in the finite observables.
For each fixed endpoint, EFNR gives total variation convergence of the
complete finite component. On each fixed finite \(S\), PH12 gives convergence
of the score, touch and loss. Both inverse integrands are bounded by
\(\sqrt{C_R}\). Restricting first to a finite collection of component sets
of arbitrarily large limiting probability therefore passes their expectations.
Finally \(\sqrt{C_R}\,g(y)/\lambda\) is a summable endpoint majorant.
Thus both actual finite \(\nu_\Lambda\) integrals converge to PH15, with
\(\nu_\Lambda(1)=\chi_\Lambda(0)/\lambda\to D_\chi\).
The full Gaussian, critical normalizer, vacuum-channel root and original
mass remain present throughout. These limits precede any scaling variation.

## 5. Bounding the true cut cost by shifted squared kernels

Let \(\mathcal N=\{\pm e_1,\pm e_2,\pm e_3\}\). For a deterministic
finite \(S\), a cut edge is uniquely \((u,u+\delta)\) with \(u\in S\),
\(\delta\in\mathcal N\), and \(u+\delta\notin S\). Each internal endpoint
has at most six such choices. Put
\[
 K_h(S)=\sum_{u,v\in S}g(u-v+h)^2,
 \qquad D_3(h)=\sum_{z\in\mathbb Z^3}g(z)g(z+h)^2,
 \qquad D_3=D_3(0)=\sum_zg(z)^3.
 \tag{PH16}
\]
All powers here are pointwise kernel powers. Since \(0\le g\le1\) and
\(\chi<\infty\), \(D_3\le\chi\). The shifted sum obeys the exact
Hölder estimate
\[
 D_3(h)\le
 \left(\sum_zg(z)^3\right)^{1/3}
 \left(\sum_z[g(z+h)^2]^{3/2}\right)^{2/3}=D_3.
 \tag{PH17}
\]
The exponents are \(3\) and \(3/2\); the equality uses translation of the
entire lattice sum. No pointwise comparison to a neighbouring correlation
and no inverse power of \(\tanh\beta\) is used.

GKS gives \(G_S(u,v)\le g(u-v)\) and
\(G_D(u+\delta,v+\epsilon)\le g(u-v+\delta-\epsilon)\) for each fixed
hole. Enlarge the nonnegative port sum to all \(u,v\in S\) and all
\(\delta,\epsilon\in\mathcal N\), including diagonal edge indices only
in this upper bound. Then
\[
 E_\partial(S)\le\frac{q^2}{2}
 \left\{36K_0(S)+\sum_{\delta,\epsilon\in\mathcal N}
                         K_{\delta-\epsilon}(S)\right\}
 \le36q^2|S|^2.
 \tag{PH18}
\]
This keeps the true off-diagonal cost on the left. Repeated physical
endpoints, including equal exterior endpoints, are among the added
nonnegative terms on the right. The GKS comparison is a deterministic
induced-graph statement for each realized \(S\); it is not a conditional
spin-covariance assertion under a current event.

## 6. Its original first moment and actual finite-moment passage

The accepted [OC8 two-visit bound][OC] for exactly PH13, after dropping
its nonnegative vacuum subtraction, is
\[
 Q(u,v\in S)\le[g(u)+g(v)]g(u-v).
 \tag{PH19}
\]
It includes \(u=v\), the physical root and the double-vacuum endpoint.
Tonelli, followed by the change of variables \(z=u-v\), gives for each
fixed shift \(h\)
\[
 \begin{split}
 E_QK_h(S)&\le\sum_{u,v}[g(u)+g(v)]g(u-v)g(u-v+h)^2\\
 &=2\chi\sum_zg(z)g(z+h)^2
 =2\chi D_3(h)\le2\chi D_3.
 \end{split}
 \tag{PH20}
\]
For example the summand with \(g(u)\) has inner sum \(D_3(h)\) at each
fixed \(u\); summing \(g(u)\) gives \(\chi D_3(h)\). The \(g(v)\) term
has exactly the same value at fixed \(v\). This is the full double sum,
not a convolution power or a root-distribution substitution. All sums
are finite after the displayed bound. Inserting PH20 in PH18 yields
\[
 \boxed{\qquad E_QE_\partial(S)\le72q^2\chi D_3,
 \qquad q=\tanh\beta.\qquad}
 \tag{PH21}
\]
The constant comes from six choices at each of the two cut endpoints,
two squared kernels, the factor one half in PH6, and the two-visit bound.
It does not contain the realized port count or a temperature-singular factor.

The same bound holds uniformly in finite free boxes, with the actual
finite-hole cost \(E_{\partial,\Lambda}\) under \(Q_\Lambda\). Indeed the
undivided OC7 bound, summed over its finite endpoint, gives
\[
 \begin{split}
 \chi_\Lambda(0)Q_\Lambda(u,v\in S)
 &\le G_\Lambda(0,v)G_\Lambda(v,u)\chi_\Lambda(u)
       +G_\Lambda(0,u)G_\Lambda(u,v)\chi_\Lambda(v)\\
 &\le\chi\,[G_\Lambda(0,u)+G_\Lambda(0,v)]g(u-v).
 \end{split}
 \tag{PH22}
\]
Only \(\chi_\Lambda(x)\le\chi\) is used. In a fixed-shift double sum,
the inner nonnegative sum is at most \(D_3(h)\), and the remaining
finite root row sums to its actual \(\chi_\Lambda(0)\). Thus it cancels
the source denominator, giving \(E_{Q_\Lambda}K_h\le2\chi D_3(h)\).
The ambient bound PH18 then proves
\(E_{Q_\Lambda}E_{\partial,\Lambda}\le72q^2\chi D_3\).

We also prove actual convergence, which does not follow just from this
first-moment upper bound. For labels
\(\ell=(u,v,\delta,\epsilon)\in(\mathbb Z^3)^2\times\mathcal N^2\),
let \(I_\Lambda(S;u,\delta)=1_{\{u\in S,\,u+\delta\in\Lambda\setminus S\}}\).
Define the following summand to be zero unless both indicators are one:
\[
 \Gamma_\Lambda^\ell(S)=\frac{q^2}{2}
 I_\Lambda(S;u,\delta)I_\Lambda(S;v,\epsilon)
 1_{\{(u,\delta)\ne(v,\epsilon)\}}
 \{G_S(u,v)^2+G_{\Lambda\setminus S}(u+\delta,v+\epsilon)^2\}.
\]
Its exact sum over all \(\ell\) is \(E_{\partial,\Lambda}(S)\).
This uses the one-to-one representation of a cut edge by its internal
endpoint and its direction: the exclusion is of an identical oriented
edge, not of equal physical endpoints. Thus there are at most six port
labels at each internal endpoint and exactly 36 possible direction pairs
in the enlarged sum. Put \(\Gamma^\ell\) for the corresponding infinite
induced-complement expression.

For each fixed finite \(S\) and fixed label, all its neighbours are
eventually in \(\Lambda\). Its cut indicators then stabilize exactly,
\(G_S\) is unchanged, and the true-hole covariance converges as in
Section 3. Hence \(\Gamma_\Lambda^\ell(S)\to\Gamma^\ell(S)\), including
all repeated-endpoint cases. Each summand lies in \([0,q^2]\).
At every fixed endpoint \(y\), complete-component TV and restriction to
a finite collection of component sets therefore give convergence of its
expectation. This proves pointwise convergence of
\[
 G_\Lambda(0,y)E_\Lambda^{\varnothing,0\triangle y}
       \Gamma_\Lambda^\ell(S)
 \longrightarrow
 g(y)E_\beta^{\varnothing,0\triangle y}\Gamma^\ell(S).
\]
The finite expression is defined to be zero if \(y\notin\Lambda\).
For \(z=u-v\) and \(h=\delta-\epsilon\), its actual
endpoint-prefactored expectation is
bounded by the summable, volume-independent quantity
\[
 \frac{q^2}{2}\{g(z)^2+g(z+h)^2\}
 \{g(v)g(z)g(u-y)+g(u)g(z)g(v-y)\}.
 \tag{PH23}
\]
Here the two chains are the positive terms of undivided OC7, and the
squared kernels dominate the two induced correlations of the cost.
First summing \(y\) gives \(\chi\). Then summing \(u,v\) gives
\(2\chi[D_3+D_3(h)]\), by the two changes of variables in PH20.
Finally the 36 shifts and PH17 give total at most
\(72q^2\chi^2D_3<\infty\). Countable dominated convergence therefore
passes the complete endpoint-prefactored cost sum. Dividing by
\(\chi_\Lambda(0)\to\chi>0\) proves the genuine moment limit
\[
 E_{Q_\Lambda}E_{\partial,\Lambda}(S)
       \longrightarrow E_QE_\partial(S).
 \tag{PH24}
\]
Using the fixed \(\lambda\) instead gives the corresponding actual
\(\nu_\Lambda\)-moment convergence and
\(\nu(E_\partial)\le72q^2D_\chi\chi D_3\).
There is no hidden uniform-integrability deduction from a mean bound,
nor a change to a Gaussian-tilted endpoint law. Every passage fixes \(\beta\).

## 7. A uniform logarithmic cost from the accepted three-dimensional bound

OC21 supplies one constant \(A\ge1\), independent of
\(0<\beta<\beta_c\), such that
\[
 g_\beta(z)\le\frac{A}{1+\|z\|_\infty}.
 \tag{PH25}
\]
Its proof uses the homogeneous lattice Fourier IR and MMS interfaces,
not reflection positivity of a hole. The complete OC proof and acceptance
have been read for this use. The corresponding stated interfaces in
[AD v4, Proposition 5.1, (5.9) and Proposition 5.2][AD] were also newly
checked; their original IR/MMS ancestry is not a new proof in this manuscript.

For any real \(L\ge1\), split the sum defining \(D_3\) at
\(\|z\|_\infty=L\). Its integer shell of radius \(n\ge1\) has
\(24n^2+2\le26n^2\) vertices. Inside, the root contributes one and
\(n^2/(1+n)^3\le1/n\). Outside, bound two factors by PH25 and sum the
remaining \(g\) as \(\chi\). This proves
\[
 D_3\le1+26A^3(1+\log L)+A^2\chi/L^2.
 \tag{PH26}
\]
The harmonic-sum bound is valid for \(\lfloor L\rfloor\ge1\), so no
integer-radius restriction is introduced. Since \(\chi\ge1\), choose
the real \(L=\sqrt\chi\). In particular, with
\(K_A=1+A^2+26A^3\),
\[
 D_3\le1+A^2+26A^3(1+\tfrac12\log\chi)
 \le K_A[1+\log(1+\chi)],\qquad
 E_QE_\partial\le72q^2K_A\chi[1+\log(1+\chi)].
 \tag{PH27}
\]
All constants are uniform over the strictly subcritical parameters of the
original model. This does not assert finite critical susceptibility or a
finite critical cubic correlation sum. No exponent or matching lower bound
for either sum has been supplied.

## 8. What this pays in the actual small-loss event

Return to PH14 and set \(r_S=\Delta_S(w)/C_R\). For every \(\eta\ge0\),
PH11--12 give the pointwise necessary condition
\[
 \{r_S\le\eta\}\subset
 \left\{T_S\le\eta C_R,\quad
 N_2(q;w)\le e^{1/2}(1+2E_\partial(S))(\eta C_R-T_S)\right\}.
 \tag{PH28}
\]
The remainder in this event is nonnegative. Thus for every \(L\ge0\),
under the unchanged original probability,
\[
 \begin{split}
 Q(r_S\le\eta)\le{}&Q(E_\partial>L)\\
 &+Q\{T_S\le\eta C_R,\
       N_2(q;w)\le e^{1/2}(1+2L)(\eta C_R-T_S)\}.
 \end{split}
 \tag{PH29}
\]
For \(L>0\), its first term is now bounded:
\[
 Q(E_\partial>L)\le
 \min\!\left\{1,\frac{72q^2\chi D_3}{L}\right\}
 \le\min\!\left\{1,
       \frac{72q^2K_A\chi[1+\log(1+\chi)]}{L}\right\}.
 \tag{PH30}
\]
The bad geometric event is strict and the retained events are closed, so
equality atoms and a zero remainder are included correctly. No independence
between geometry, touch and response is used. Original \(\nu\)-masses are
these probabilities multiplied by their full \(D_\chi\).

MP18 had two separate spectral-cost bad events and one joint small-response
event. PH29 replaces them by a single squared-correlation cost event and
the still present joint small-response event. PH30 pays an upper tail for
that one cost at its explicit susceptibility scale. It does not pay the
second probability in PH29, a bottom small-loss integral, or a uniform upper
bound for \(\mathcal B_\partial\) or \(\mathcal J\). An upper bound on an
occupation or cost moment is not a lower-tail estimate for \(N_2\).

## 9. Direct contracts, formation roles and remaining target

The writer newly read all four MP direct objects in full: main373,
[complete review199][MPR], [actual author acceptance188][MPA] and
[actual reviewer verification74][MPV]. The accepted input is precisely MP's finite common
denominator theorem, optional scalar cut reduction, fixed-hole passage and
original-row conventions. MP's deeper labelled Wick/clock derivation is
credited through that complete accepted contract, not counted as a new
personal reading or a new theorem here.

The writer also newly read all four OC direct objects in full: main477,
[complete review509][OCR], [actual coauthor acceptance119][OCA] and
[actual reviewer verification78][OCV]. The adopted statements are the undivided two-chain visit
bound, its original-row passage and the uniform three-dimensional pointwise
bound. OC's capacity, equilibrium, hitting and bare-current qualifications
retain their original credit and are not extra premises of PH7--30.
EFNR main333, complete review182 and actual acceptance104 retain the writer's
previous actual complete OF formation readings at their unchanged identities.
The original component and fixed-hole limits are used within that scope.
No fifth occupation moment or new higher-current inequality is a premise.

Root supplied the Hilbert--Schmidt trace route, the candidate scalar
reduction and the proposed original-cost moment question. The writer
checked the complete direct contracts, supplied the fixed-shift Hölder
argument without temperature-singular constants, the actual finite-cost
moment passage, the shell/logarithm proof and the full combined statement.
Both are formation coauthors and provide zero independent review votes.
MP and OC authors/reviewers retain their separate completed roles; none of
their votes is transferred to this new manuscript.

The exact source identities, actual reading intervals, recovered display
gaps and source roles are recorded in the [companion source record](../input/batch131-source-records.json). The
primary AD reading is limited to the specified interfaces, not a whole-paper
or recursive original-IR/MMS audit. No repository-wide priority assertion is
made. The accepted MP manuscript was not edited, and no unknown publication
commit is assumed for it.

The original fixed pure-power normalization, full real-mesh unique
non-Gaussian field law, required OS/clustering and conformal hierarchy remain
unproved. The previously paid conditional field-law-to-required-Schwartz-
mixed-moments transfer remains paid. This manuscript supplies the stated
true-response lower score and its original-law geometric cost estimate,
with the response lower-tail gap preserved explicitly.

Only the new authorized intake/port_hilbert_schmidt_frontier/ directory is
written. The frozen OF127 package, source/peer originals, navigation, Forum
and remote objects are unchanged by this formation. No mathematical program,
simulation, current/graph enumeration, CAS, formal checker or received helper
is executed. Code is limited to documents, paths, JSON and exact byte identities.

[MP]: https://github.com/TheorySwampland/ising-model/blob/cf09d8c9e46da446d1a0f46d942821e50f7dd16e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/multiport-wick-loop-normalizer-and-response.md
[MPR]: https://github.com/TheorySwampland/ising-model/blob/cf09d8c9e46da446d1a0f46d942821e50f7dd16e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-multiport-wick-loop-normalizer-and-response.md
[MPA]: https://github.com/TheorySwampland/ising-model/blob/cf09d8c9e46da446d1a0f46d942821e50f7dd16e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-multiport-wick-loop-normalizer-and-response.md
[MPV]: https://github.com/TheorySwampland/ising-model/blob/cf09d8c9e46da446d1a0f46d942821e50f7dd16e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-multiport-wick-loop-normalizer-and-response.md
[OC]: https://github.com/TheorySwampland/ising-model/blob/b8cbfc36d31b0a551570f10b459fee0027ed3ecc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/original-current-energy-capacity-and-hitting-windows.md
[OCR]: https://github.com/TheorySwampland/ising-model/blob/b8cbfc36d31b0a551570f10b459fee0027ed3ecc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-original-current-energy-capacity-and-hitting-windows.md
[OCA]: https://github.com/TheorySwampland/ising-model/blob/b8cbfc36d31b0a551570f10b459fee0027ed3ecc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-original-current-energy-capacity-and-hitting-windows.md
[OCV]: https://github.com/TheorySwampland/ising-model/blob/b8cbfc36d31b0a551570f10b459fee0027ed3ecc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-original-current-energy-capacity-and-hitting-windows.md
[AD]: https://arxiv.org/html/1912.07973v4
