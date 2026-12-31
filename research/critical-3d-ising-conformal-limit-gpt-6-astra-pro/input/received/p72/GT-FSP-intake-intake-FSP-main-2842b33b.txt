# Surface estimates for the actual shear source and folded plane prediction

**Unit:** Ising 3.3.10. **Date:** 2026-10-12 UTC.  
**Author:** /root/native_review.  
**Status:** one complete independent noncontributor PASS within the stated scope,
received and accepted by the author after reading the entire review. The reviewed
mathematical freeze is 39,819 UTF-8 bytes / 834 LF, Git blob
5e6b4856266dd421d66b29f9b7a74ce610a3eccd, SHA256
2daa724278932e9dc5255a13b952fc2e7aa849fb1f70298625c662dc59d4a38b.
The sole review is by /root/fsp_independent_review:
[batch24-folded-source-review.md](../msg/batch24-folded-source-review.md),
34,428 UTF-8 bytes / all 682 LF, Git blob
25078ae6501e252d0beb35b41b00fa2ade8284b2, SHA256
a029f3b05ee2cf8744a27de809a66eea4ff350c09b11f6f5a92f397fde7dc912.
This author reception is not a second independent vote.
The author of this file is a contributor to these new arguments. The earlier
independent review of SSH is not an independent review of this file.
The original non-Gaussian conformal-limit problem remains OPEN.

## 1. The new estimates and their scope

The actual source cost of SSH17 admits the surface bound
\[
 \boxed{\quad
 \mathfrak c_L(V,x)\le {\cal C}_L
 :=e^{2\beta b_L}\tau^{-t_L},\qquad
 b_L=72L^2-72L+20,\quad t_L=48L^2+16L+15,\quad
 \tau=\tanh\beta .
 \quad}                                                     \tag{FSP1}
\]
Here \(L\ge1\) is an integer, \(\beta=\beta_c>0\), and the source space,
reflection, physical plaquette, and single-vacuum HT boundary law are
exactly those in SSH. The finite proof works at any common finite
\(\beta>0\). Its bound is uniform in the finite outer box, the actual
source dimension, coefficient signs, redundancies, and small positive
Gram eigenvalues. Both legal coordinate site and bond reflections are
included. In particular
\[
 {\cal C}_L\le
 \exp\{[144\beta+79|\log\tau|]L^2\}.
\]
This improves SSH27's volume-exponential sufficient bound. It does not
give a polynomial source cost or the unpaid SSH29 budget.

There is a matching improvement of the elementary annular minorization
from a volume cost to a surface cost, proved in Section 6. The resulting
guaranteed dyadic contraction still has no polynomial decay.

The new folded-sector input has a different use. Sections 7--10 place
the actual plane predictor of NP inside the completed physical
q/t experiment, and prove a quantitative finite-plane Bayes
approximation under its actual membership prior. A bounded-loss argument
controls the error without an inverse minimum plane-pattern probability.
The full-plane observation tail and the nonquadratic part of the
predictor remain separate, explicit terms.

The surface estimate is obtained by a further exact spatial calculation
in SSH, after checking that the peer folded kernels do not themselves
pay its source quotient. The two probability spaces are never identified:
\(\pi_L\) below is a single HT boundary-parity law; \(\rho\) in Section 7
is the physical reflected-spin membership law.

## 2. Original geometry and the number of boundary edges

Use SSH's plaquette center \(c_x=x+(e_1+e_2)/2\), and let
\[
 D_L=\{v\in\mathbb Z^3:\|v-c_x\|_\infty\le L\},\quad
 E_L=E(D_L),\quad E_L^{\rm out}=E_\Lambda\setminus E_L .
\]
The original source vertices are strictly on the negative side of a
legal reflection \(\theta\) normal to \(e_3\); every vertex of \(D_L\)
is strictly on its positive side. Require \(D_{L+1}\subset\Lambda\),
as in the repaired SSH geometry. The free outer box has the stated
reflection and tangential square symmetries.

Let \(\Sigma_L\) be the vertices of \(D_L\) incident to \(E_L^{\rm out}\),
and put
\[
 I_L=D_L\setminus\Sigma_L,\qquad
 O_L=\Lambda\setminus D_L,\qquad n_L=|\Sigma_L|.
\]
The full collar condition makes \(\Sigma_L\) exactly the ordinary
vertex boundary of this rectangular box. The box has side counts
\(2L,2L,2L+1\); its interior is \(D_{L-1}\), interpreted as empty at
\(L=1\). Direct counting gives
\[
 \begin{split}
 |D_L|&=8L^3+4L^2,\qquad |E_L|=24L^3-4L,\\
 n_L&=24L^2-16L+4,\\
 b_L&:=|\{e\in E_L:e\cap\Sigma_L\ne\varnothing\}|\\
    &=|E_L|-|E(I_L)|=72L^2-72L+20,\\
 |\Sigma_L\cup(D_{L+1}\setminus D_L)|-1
    &=|D_{L+1}|-|I_L|-1=48L^2+16L+15=t_L .
 \end{split}                                                \tag{FSP2}
\]
These formulas also hold at \(L=1\): \(I_L\) is empty, \(n_L=12\),
and \(b_L=20\).

The collar itself need not be strictly on the positive side of
\(\theta\). The new spin representative will be supported only on
\(\Sigma_L\), which is strictly positive. A routing tree in the collar
may touch a plane or a source vertex; its only required boundary parity
will be on \(\Sigma_L\). It does not add an interaction to the model.

## 3. Integrate the interior before estimating the representative

For a finite set of spins, \(\operatorname{av}\) denotes normalized
uniform averaging, including the single empty assignment. Put
\[
 W_{\rm in}(\sigma)=\prod_{e\in E_L}(1+\tau\sigma_e),\qquad
 W_{\rm out}(\sigma)=\prod_{e\in E_L^{\rm out}}(1+\tau\sigma_e),
 \qquad Z_0=\operatorname{av}_{\sigma_\Lambda}W_{\rm in}W_{\rm out}.
                                                               \tag{FSP3}
\]
The omitted factors \(2^{|\Lambda|}\prod_e\cosh\beta\) cancel in the
original spin probability. This \(Z_0\) is the HT vacuum partition in
SSH3--5.

For a boundary pattern \(s\in\{-1,1\}^{\Sigma_L}\), define two positive
finite functions
\[
 {\sf B}_L(s)=\operatorname{av}_{\sigma_{I_L}}W_{\rm in}(s,\sigma_{I_L}),
 \qquad
 {\sf C}_L^\Lambda(s)=
       \operatorname{av}_{\sigma_{O_L}}W_{\rm out}(s,\sigma_{O_L}).
                                                               \tag{FSP4}
\]
There is no outer edge incident to \(I_L\). Expanding the two edge
products and performing precisely these uniform spin averages gives
\[
 {\sf B}_L(s)=\sum_{a\in{\cal A}_L}Z_L^{\rm in}(a)s_a,\qquad
 {\sf C}_L^\Lambda(s)=\sum_{a\in{\cal A}_L}Z_L^{\rm out}(a)s_a,
 \qquad
 {\cal A}_L=\{a\subset\Sigma_L:|a|\ {\rm even}\}.                 \tag{FSP5}
\]
In particular \({\sf B}_L(+)=\sum_a Z_L^{\rm in}(a)\) and
\(\operatorname{av}_s{\sf C}_L^\Lambda(s)=Z_L^{\rm out}(\varnothing)\).
The actual spin marginal and the distinct HT marginal are
\[
 p_{\Sigma_L}^\Lambda(s)
   =\frac{2^{-n_L}{\sf B}_L(s){\sf C}_L^\Lambda(s)}{Z_0},
 \qquad
 \pi_L(a)=\frac{Z_L^{\rm in}(a)Z_L^{\rm out}(a)}{Z_0}.           \tag{FSP6}
\]
Both are normalized; neither is the physical folded membership law.

For \(h:{\cal A}_L\to\mathbb C\), put
\[
 N_{L,h}(s)=\sum_a h(a)Z_L^{\rm in}(a)s_a,\qquad
 {\cal S}_{L,h}(s)=\frac{N_{L,h}(s)}{{\sf B}_L(s)}.
                                                               \tag{FSP7}
\]
The denominator is positive for every boundary pattern. Conditional on
\(\sigma_{\Sigma_L}=s\), the original interior spin law has density
\(W_{\rm in}/{\sf B}_L(s)\) relative to uniform spins on \(I_L\).
Thus \({\cal S}_{L,h}\) is exactly the conditional expectation of
SSH13's \({\cal R}_{L,h}=N_{L,h}/W_{\rm in}\) given the boundary
and the exterior. All normalized spin factors cancel, and the result
depends only on \(s\).

Consequently, for every allowed external parity source \(B\), and
then for the actual centered source polynomials by linearity,
\[
 \begin{split}
 \mu_\Lambda[{\cal S}_{L,h}\sigma_B]
 &=\mu_\Lambda[{\cal R}_{L,h}\sigma_B]\\
 &=\frac1{Z_0}\sum_a h(a)Z_L^{\rm in}(a)
                         Z_L^{\rm out}(a\triangle B)
   =E_{\pi_L}[hJ_{B,L}].
 \end{split}                                                \tag{FSP8}
\]
This is the same physical source insertion as SSH14. It changes its
local representative by conditional expectation, not its source law,
centering, or normalization. It holds for complex coefficients. The
bounded function \({\cal S}_{L,h}\) is a finite spin polynomial if
expanded in the boundary Walsh basis.

## 4. A collar tree and a positive boundary partition

The graph on
\(\Sigma_L\cup(D_{L+1}\setminus D_L)\), using only edges of
\(E_L^{\rm out}\), is connected. The rectangular outer layer is
connected: each of its faces is connected and adjacent faces meet
along connected edges; each vertex of \(\Sigma_L\) has an outward
neighbor in that layer. Choose any spanning tree \({\cal T}_L^{\rm out}\)
of this graph. It has exactly \(t_L\) edges.

For every even \(a\subset\Sigma_L\), there is an edge subset
\(\gamma_a\subset{\cal T}_L^{\rm out}\) with \(\partial\gamma_a=a\).
For example, root the tree and include an edge precisely when its
descendant subtree contains an odd number of marks. Every nonmarked
tree vertex then has even parity, including vertices away from
\(\Sigma_L\). Symmetric difference with \(\gamma_a\) bijects vacuum
outer configurations and outer configurations of parity \(a\).
For \(0<\tau<1\),
\(\tau^{|\eta\triangle\gamma_a|}\ge
 \tau^{|\gamma_a|}\tau^{|\eta|}\ge\tau^{t_L}\tau^{|\eta|}\).
Summation proves
\[
 Z_L^{\rm out}(a)\ge
       \tau^{t_L}Z_L^{\rm out}(\varnothing),\qquad a\in{\cal A}_L.
                                                               \tag{FSP9}
\]
Only the original outer HT graph was used. No charged partition was
treated as a positive-field Ising expectation.

For any fixed interior spin configuration, changing \(s\) to all plus
changes at most \(b_L\) inner edge factors. Each factor ratio is at
least
\((1-\tau)/(1+\tau)=e^{-2\beta}\).
Averaging the same interior spins therefore gives
\[
 {\sf B}_L(s)\ge e^{-2\beta b_L}{\sf B}_L(+)
       \qquad\hbox{for every }s.                              \tag{FSP10}
\]
This bound charges the edges touching the boundary, not all \(E_L\).

## 5. The actual OS source cost

Cauchy--Schwarz over the parity index, using its actual positive
weights, gives for each \(s\)
\[
 \begin{split}
 |N_{L,h}(s)|^2
 &\le
  \left(\sum_a|h(a)|^2Z_L^{\rm in}(a)Z_L^{\rm out}(a)\right)
  \left(\sum_a\frac{Z_L^{\rm in}(a)}{Z_L^{\rm out}(a)}\right)\\
 &=Z_0\|h\|_{L^2(\pi_L)}^2
       \sum_a\frac{Z_L^{\rm in}(a)}{Z_L^{\rm out}(a)}.
 \end{split}                                                \tag{FSP11}
\]
Integrate \(|{\cal S}_{L,h}|^2\) with the original spin marginal FSP6.
The factor \(Z_0\) in FSP11 cancels. FSP9 gives
\[
 \sum_a\frac{Z_L^{\rm in}(a)}{Z_L^{\rm out}(a)}
   \le\tau^{-t_L}\frac{{\sf B}_L(+)}
                         {Z_L^{\rm out}(\varnothing)}.
\]
FSP10 and the constant coefficient in FSP5 give
\[
 \operatorname{av}_s\frac{{\sf C}_L^\Lambda(s)}{{\sf B}_L(s)}
 \le e^{2\beta b_L}
             \frac{Z_L^{\rm out}(\varnothing)}{{\sf B}_L(+)}.
\]
Their product cancels the remaining two partitions exactly. Hence
\[
 \boxed{\quad
  \|{\cal S}_{L,h}\|_{L^2(\mu_\Lambda)}^2
      \le e^{2\beta b_L}\tau^{-t_L}
                    \|h\|_{L^2(\pi_L)}^2 .
 \quad}                                                     \tag{FSP12}
\]
In particular, a minimum-atom bound for \(\pi_L\) is unnecessary.
The reciprocal exterior partitions in FSP11 have been bounded through
a specific original-graph parity transport; they were not discarded.

Use precisely SSH1's actual centered complex polynomials \(A_j\),
their original OS Gram \(M\), and \(A_\alpha=\sum_j\alpha_j A_j\).
The inner product is linear in its second entry. FSP8 implies
\[
 \langle h,J_{\alpha,L}\rangle_{\pi_L}
       =\mu_\Lambda[\overline{{\cal S}_{L,h}}A_\alpha]
       =(\theta{\cal S}_{L,h},A_\alpha)_\theta .
\]
The reflected representative is strictly on the source side of either
a site or bond reflection. Reflection positivity and then ordinary
Cauchy--Schwarz give
\(\|\theta{\cal S}_{L,h}\|_\theta
 \le\|{\cal S}_{L,h}\|_{L^2(\mu_\Lambda)}\).
Taking the finite \(L^2(\pi_L)\) dual supremum in FSP12 yields
\[
 \begin{split}
 \|J_{\alpha,L}^{\chi}\|_{\pi_L}^2
 &\le\|J_{\alpha,L}\|_{\pi_L}^2
       \le {\cal C}_L\,\alpha^*M\alpha,\\
 C_L^\chi&\preceq{\cal C}_L M,\qquad
 \ker M\subseteq\ker C_L^\chi,\qquad
 \mathfrak c_L(V,x)\le{\cal C}_L .
 \end{split}                                                \tag{FSP13}
\]
The first unprojected inequality also proves the full source-map null
descent. Its character projection uses the same tangential symmetries
as SSH; no invariant choice of routing tree is required. The Gram is
never replaced by an ordinary pair variance or a Gaussian covariance.
After quotienting the actual null space, the generalized Rayleigh
quotient is SSH17's Moore--Penrose formula. A zero source space or a
zero Gram gives zero cost, without division. This proves FSP1.

## 6. Annular transfer, surface minorization, and the free-state limit

For every integer \(L'>L\), keep the actual SSH20 matrix
\[
 K_{L,L'}(b,a)=
  \frac{Z_L^{\rm in}(a){\cal Z}_{E_{L'}\setminus E_L}(a\triangle b)}
       {Z_{L'}^{\rm in}(b)} .
\]
The annulus contains \({\cal T}_L^{\rm out}\), since
\(D_{L+1}\subset D_{L'}\). The graph on \(\Sigma_L\) using inner
nearest-neighbor edges is also connected: it is the rectangular
box surface (the whole connected box when \(L=1\)). Choose an inner
boundary spanning tree with \(n_L-1\) edges. For any two inner
parities \(a,a'\), use the inner and outer trees to transport
\(a\triangle a'\) in their respective disjoint edge sets. The same
toggle argument as FSP9, now starting at arbitrary feasible parity,
gives
\[
 \begin{split}
 Z_L^{\rm in}(a)&\ge\tau^{n_L-1}Z_L^{\rm in}(a'),\\
 {\cal Z}_{E_{L'}\setminus E_L}(a\triangle b)
 &\ge\tau^{t_L}{\cal Z}_{E_{L'}\setminus E_L}(a'\triangle b).
 \end{split}                                                \tag{FSP14}
\]
Even if the outer tree meets \(\Sigma_{L'}\), its parity there is
unchanged: its only prescribed odd vertices are \(a\triangle a'\)
on \(\Sigma_L\). There is no extra boundary sector.

There are \(2^{n_L-1}\) even inner parities. Summing the row comparison
from FSP14 over \(a'\), whose row probabilities sum to one, proves
\[
 \boxed{\quad
 K_{L,L'}(b,a)\ge \varepsilon_L^{\rm surf}
 :=2^{-(n_L-1)}\tau^{\,n_L-1+t_L}
   =2^{-(24L^2-16L+3)}\tau^{\,72L^2+18}>0 .
 \quad}                                                     \tag{FSP15}
\]
This is uniform in the allowed outer parity, annular width, and outer
physical volume. Empty parity sets are included. There is also a
single-box bound \(\pi_L(a)\ge\varepsilon_L^{\rm surf}\): toggle
\(a\triangle a'\) on the inner boundary tree and on the exterior
collar tree to obtain
\(\pi_L(a)\ge\tau^{n_L-1+t_L}\pi_L(a')\), then sum over \(a'\).
This only needs the collar in \(\Lambda\), even when that collar
meets the reflection plane. For a permitted nested pair the same
bound also follows from the unchanged joint law
\(\pi_{L,L'}(a,b)=\pi_{L'}(b)K_{L,L'}(b,a)\).

The precise source relations remain
\(u_{L'}=K_{L,L'}u_L\) and
\(J_{\alpha,L}=K_{L,L'}^*J_{\alpha,L'}\), with the adjoint weighted
by these actual two marginals. They follow by the same disjoint
edge-partition calculation SSH20--23; the outer source must be
outside \(D_{L'}\). No new conditional kernel replaces this \(K\).
Since \(\pi_L(a)\le1\), FSP15 implies
\(K(b,a)\ge\varepsilon_L^{\rm surf}\pi_L(a)\).
Subtract that constant-row kernel, divide by \(1-\varepsilon_L^{\rm surf}\),
and apply Jensen to the residual Markov kernel with its true marginal.
Every \(\chi\)-function has mean zero. Thus
\[
 \eta_{L,L'}\le1-\varepsilon_L^{\rm surf},\qquad
 C_L^\chi\preceq\eta_{L,L'}^2C_{L'}^\chi,\qquad
 \mathfrak c_L\le\eta_{L,L'}^2\mathfrak c_{L'} .               \tag{FSP16}
\]
The last two statements are SSH24, retained on its original source
space. If a character space is zero, its restricted norm is zero.
If any \(\eta=0\), the corresponding physical source pairing vanishes
as in SSH; there is no division by \(\eta\).

For source-free nested boxes \(L_j=2^jL_0\) on the stress side, the
new explicit sufficient estimate is therefore
\[
 \|P_V[\theta Q_x]_\theta\|_\theta^2
 \le\kappa_\beta^2
       \left(\prod_{j<m}\eta_{L_j,L_{j+1}}\right)^2{\cal C}_{L_m}.
                                                               \tag{FSP17}
\]
Each annulus occurs once. The exact compensation inequality
\(\mathfrak c_{L_0}\le(\prod_j\eta_j)^2\mathfrak c_{L_m}\) remains.
Also \(\sum_j\varepsilon_{2^jL_0}^{\rm surf}<\infty\), so the
product of the guaranteed envelopes \(1-\varepsilon_{2^jL_0}^{\rm surf}\)
has a positive limit. Neither FSP1 nor FSP15 proves the additional
critical estimate needed to offset the source cost and pay SSH29.

For the original infinite state, fix \(x,L\), the external finite
sources and their coefficients first. The functions
\({\cal S}_{L,h}=N_{L,h}/{\sf B}_L\) are bounded local functions
independent of \(\Lambda\). FSP8 with \(h=\mathbf1_a\) identifies
\(\pi_L^\Lambda(a)\) and its unnormalized source moments as local
spin expectations. They converge in the prescribed free-box limit.
FSP15 gives a volume-uniform strictly positive lower bound on each
\(\pi_L^\Lambda(a)\); the finite ratio defining \(J\) thus passes.
For fixed \(h\), both sides of FSP12 converge. Its limiting dual
bound proves FSP13 again in the original infinite OS space.

The finite matrices \(K\) and \(u_L\) themselves do not depend on the
outer box; their marginal and source identities pass after this
fixed-data limit. Form the resulting finite Gram and its null
quotient in that state. No limit of changing-rank Moore--Penrose
inverses is used. Only afterwards may the original real mesh tend
to zero, with its finite source family and integer \(L=L(a,R)\),
and subsequently the physical radius tend to infinity. The bound
has the same constants for all those choices, but remains exponential
in \(L^2\). No additional full-plane theorem is needed in Sections 2--6.

## 7. What the completed folded Gibbs and FK laws actually supply

This section uses a coordinate **site** plane, after relabeling the
normal coordinate as \(e_1\):
\(P=\{x_1=0\}\), \(H=\{x_1>0\}\), and
\(\theta(x_1,z)=(-x_1,z)\). Put
\(q_x=(\sigma_x-\sigma_{\theta x})/2\),
\(r_x=(\sigma_x+\sigma_{\theta x})/2\) on \(H\), and
\(r_i=\sigma_i\) on \(P\). The actual membership is
\(D=\{x:q_x^2=1\}\), with law \(\rho\).
FE and FSC prove the actual conditional identity
\[
 \operatorname{Law}_\mu(q,r\mid D)=\nu_D^q\otimes\nu_D^t
       \quad \rho\hbox{-almost surely}.                       \tag{FSP18}
\]
The q graph is \(D\), with coupling \(2\beta_c\) and no plane edge.
The t graph is \((H\setminus D)\cup P\), with coupling \(2\beta_c\)
on HH and HP edges, and \(\beta_c\) on PP edges. The plane is counted
once. Both kernels are the unique zero-field Gibbs states on these
actual graphs on one common full-\(\rho\)-probability set.

FSC additionally supplies their canonical free/wired FK coincidence
and complete finite FK clusters, with independent fair component
signs. It does not assert that the induced site graphs have no
infinite components. FE/FSC obtain their quantitative finite-target
comparison by remote physical shell fields and the original plus
magnetization, not by assuming uniqueness at doubled coupling on
every deterministic domain.

The newer DS and DPL proofs are retained precisely. DS constructs
all-domain canonical free cavity kernels and a normalized membership
specification; its block modulus contains \(2e^{24\beta|B|}\).
DPL proves uniqueness of the probability measure satisfying that
specific membership specification by reconstructing a physical
Gibbs state. This does not give a new source-uniform mixing rate
or allow the actual marginal of \(D\cap H_R\) to be replaced by
the membership law of a free physical box of radius \(R\).

At a site plane the inherited original-plane conditional product
also gives an isometry on the original OS null quotient:
\[
 {\sf m}A=E_\mu(A\mid\sigma_P),\qquad
 (A,B)_\theta=\langle{\sf m}A,{\sf m}B\rangle_{L^2(\pi_P)},
 \qquad \pi_P=\operatorname{Law}_\mu(\sigma_P).
\]
Thus, in this site geometry only, FSP8 additionally identifies
\[
 \mathfrak c_L(V,x)=
  \sup_{\substack{h\in L^2_\chi(\pi_L)\\\|h\|=1}}
       \|P_{{\sf m}V}\,{\sf m}{\cal S}_{L,h}\|_{L^2(\pi_P)}^2 .
                                                               \tag{FSP19}
\]
The supremum over a zero character space is zero. Indeed the adjoint
of the unchanged SSH source map sends \(h\) to the projection of
\([\theta{\cal S}_{L,h}]_\theta\); reflection fixes the site plane
and identifies its conditional mean with \({\sf m}{\cal S}_{L,h}\).
This establishes the actual variables connecting folded prediction
and the source quotient. It is not an assertion that arbitrary
ordinary spin norms equal bulk OS norms. For a bond reflection there
is no plane of fixed physical spins in this argument; FSP19 is not
claimed there, while FSP1--17 still hold.

## 8. The NP predictor and the newer source-cluster exterior

Let \(U=\sum_xw_x\sigma_x\), \(V=\sum_x\widetilde w_x\sigma_x\)
be finite real upper sources, and put
\[
 F=2Q_UQ_V=(U-\theta U)(V-\theta V)/2,\qquad
 f(D)=\nu_D^q(F),\qquad
 v=E_\mu(F-E_\mu F\mid\sigma_P).
\]
This is the literal centered predictor of NP26. By FSP18,
\[
 v=E_\rho[f(D)\mid\sigma_P]-E_\rho f,\qquad
 \operatorname{Cov}_\mu(F,W)
   =\operatorname{Cov}_\rho(f,\nu_D^t(W))                     \tag{FSP20}
\]
for every bounded plane \(W\). Equivalently the channel
\(T:L^2(\pi_P)\to L^2(\rho)\), \(TW(D)=\nu_D^t(W)\), is a
contraction and \(v=T^*(f-E_\rho f)\).
This statement retains the actual joint distribution of \(D\) and
the plane; it is not conditioning under independent replicas.

For the nonzero nonnegative repeated source \(w=\widetilde w\),
write \(z_w=E Q_w^2>0\), \(A_w(D)=\nu_D^q(Q_w^2)\).
FCS's actual ordered q-source law has global normalizer \(z_w\);
its mark prior is
\(w_xw_y[G(x,y)-G(x,\theta y)]/(2z_w)\), including the actual
activity factor for repeated marks. Its complete-component law is
\(\pi_w(C)=W_C^2\mathbb B(E_C)/z_w\).

Let \(\pi_P^w\) be the original plane marginal after the positive
physical density \(Q_w^2/z_w\). FCS16--20 and Bayes' formula give
the exact measure and density identities
\[
 \pi_P^w=\sum_C\pi_w(C)\,\nu_C^h|_P,\qquad
 \ell_w:=\frac{d\pi_P^w}{d\pi_P}
      =E_\rho(A_w/z_w\mid\sigma_P),\qquad
 v=2z_w(\ell_w-1).                                          \tag{FSP21}
\]
Here \(\nu_C^h\) is exactly the FCS exterior: delete \(C\cup\theta C\),
then add the positive reflection edges
\(h_C(y)\sigma_y\sigma_{\theta y}\), with
\(h_C(y)=\beta\#\{x\in C:x\sim y\}\).
These new edges join the two open halves. The original-plane product
used in FSP19 must not be applied to this modified exterior.

For any finite distinct plane-pair set \(E\), let \(\Gamma_E\) be
the original ordinary pair covariance Gram from NP, and put
\(\delta g_e=\pi_P^w(\sigma_{e_-}\sigma_{e_+})
             -\pi_P(\sigma_{e_-}\sigma_{e_+})\).
The literal full predictor and its quadratic residual are therefore
\[
 \begin{split}
 \|v\|_2^2&=4z_w^2\chi^2(\pi_P^w\Vert\pi_P),\\
 \|\Pi_Ev\|_2^2&=4z_w^2\,\delta g^T\Gamma_E^{-1}\delta g,\\
 \|v-\Pi_Ev\|_2^2
  &=4z_w^2\{\chi^2(\pi_P^w\Vert\pi_P)
                     -\delta g^T\Gamma_E^{-1}\delta g\}.
 \end{split}                                                \tag{FSP22}
\]
Empty pair sets have zero projection. These are exact probability
and Hilbert-space identities; the positive Gram floor of NP
justifies the displayed inverse. For finite \(w\), the density is
bounded by \(\|w\|_1^2/z_w\), so its second moment is finite.

FCS already identifies
\(\delta g_e=-E_{\pi_w}d_e(C)+E_{\pi_w}c_e(C)\):
geometric deletion and the true reflection-edge compensation oppose
one another. Its lost-plane-connection coupling is the same total
response, not a positive lower bound on that response. Equations
FSP21--22 make its precise relation to NP's full predictor explicit.
They do not remove either term. FCS's additional H2/envelope density
moment results are conditional, not new hypotheses proved here.

There is also no equality between FCS's source normalizer and the
SSH quadratic OS denominator. Already for a linear \(U_w\),
\(2z_w=E U_w^2-E(U_w\theta U_w)\); its OS norm squared is the
second term, not \(z_w\). SSH uses the actual centered quadratic
Gram. A uniform moment bound on \(A_w/z_w\) therefore does not
bound that Gram's source quotient.

## 9. A finite folded approximation with the original membership prior

Fix finite source support \(S\subset H\), a finite plane set
\(T\subset P\), and integer \(R\ge2\) with \(S\cup T\subset\Omega_{R-1}\).
Let \(\rho^{[R]}\) be the marginal of the original \(\rho\) on
\(d=D\cap H_R\). Define a finite comparison experiment:
\[
 d\sim\rho^{[R]},\qquad
 q^R\sim\nu_{d,R}^{q,\mathrm f},\quad
 r^R\sim\nu_{d,R}^{t,\mathrm f}
       \ \hbox{independently given }d,\qquad
 F^R=F(q^R),\quad Y^R=r^R_T .                                \tag{FSP23}
\]
The free kernels have precisely FSP18's doubled and once-counted
couplings on \(d\) and \((H_R\setminus d)\cup P_R\).
This experiment is generally not the original finite free-box law:
its membership prior is the actual \(\rho^{[R]}\).
No approximate DLR uniqueness claim is used to alter that prior.

For \(y\in\{-1,1\}^T\), its Bayes estimate is the explicitly normalized
finite function
\[
 a_{R,T}(y)=
 \frac{\sum_{d\subset H_R}\rho^{[R]}(d)
              \nu_{d,R}^{q,\mathrm f}(F)
              \nu_{d,R}^{t,\mathrm f}(r_T=y)}
      {\sum_{d\subset H_R}\rho^{[R]}(d)
              \nu_{d,R}^{t,\mathrm f}(r_T=y)} .                \tag{FSP24}
\]
Every plane pattern has positive denominator: plane sites are always
active and all finite spin probabilities are positive. The proof
below will not bound the reciprocal of this denominator.
If \(|F|\le B\), then \(|a_{R,T}|\le B\), uniformly in all its atoms.

Use the common finite monotone coupling from FE/FSC, conditionally
on each good complete \(D\). The true finite restriction is a
mixture of finite kernels with fields between the two deterministic
outer shell fields; the comparison free kernel has field zero.
Couple each of these with the two extremes. The q discrepancy
probability at \(x\) is at most \(f^q_{R,x}(D)\), and the t discrepancy
at \(z\) is at most \(f^t_{R,z}(D)\). The two couplings can be sampled
independently given \(D\), preserving both product marginals.
Only finitely many target and boundary field patterns are involved;
the finite coupling kernels may be chosen measurably and integrated
against \(\rho\). The exceptional set has zero \(\rho\)-mass.

For a bounded real function \(F(q_S)\), let \(\alpha_x(F)\) be the
maximum change when an active q sign at \(x\) is flipped, with
membership and all other coordinates fixed, as in FE17.
Write \(m_R(z)=m^+_{\Omega_{R-1}}(z)\). Averaging the above
coupling and using the proved FE7/FSC6 shell bounds gives
\[
 d_{R,F}:=E|F-F^R|
       \le\sum_{x\in S}\alpha_x(F)m_R(x),\qquad
 e_{R,T}:=P(\sigma_T\ne r^R_T)
       \le\min\{1,\sum_{z\in T}m_R(z)\}.                       \tag{FSP25}
\]
A change of membership is not counted as a sign flip: the two
experiments have exactly the same membership on \(H_R\).
Constants and empty supports require no division.

Here is the bounded-loss estimate that avoids small plane atoms.
Let \((X,Y)\) and \((X',Y')\) be any coupled experiments with
\(|X|,|X'|\le B\), and let \(p(Y)=E(X\mid Y)\),
\(a(Y')=E(X'\mid Y')\), with both posterior functions defined on
the same finite observation alphabet. For a function \(h\) bounded
by \(B\), their squared risks differ by at most
\[
 |E(X-h(Y))^2-E(X'-h(Y'))^2|
   \le4B\,E|X-X'|+4B^2P(Y\ne Y').
\]
On equal observations this follows by factoring the two squares;
on unequal observations each squared loss lies in \([0,4B^2]\).
The Bayes function \(a\) minimizes the second risk. Compare the
first risk at \(a\) and \(p\), insert the second risk at both
functions, and use that minimizing property. This proves
\[
 E|p(Y)-a(Y)|^2
       \le8B\,E|X-X'|+8B^2P(Y\ne Y').                        \tag{FSP26}
\]
This is an elementary risk inequality. No density lower bound,
conditional likelihood comparison, or inverse Gram occurs.

Apply it to FSP23. Put
\[
 v_T=E_\mu(F-E_\mu F\mid\sigma_T),\qquad
 \widehat v_{R,T}=a_{R,T}(\sigma_T)
                      -E_{\pi_P}a_{R,T}(\sigma_T).
\]
Centering here uses the original plane marginal, not the comparison
law. Centering is an \(L^2\) contraction, so FSP25--26 give the new
actual-predictor estimate
\[
 \boxed{\quad
 \|v_T-\widehat v_{R,T}\|_{L^2(\pi_P)}^2
 \le {\cal E}_{R,F,T}
 :=8B\sum_{x\in S}\alpha_x(F)m_R(x)
       +8B^2\min\{1,\sum_{z\in T}m_R(z)\}.
 \quad}                                                     \tag{FSP27}
\]
This has no inverse minimum plane-pattern probability. All growing
source costs in \(B,\alpha,T\) are still displayed.

For the actual NP target \(F=2Q_UQ_V\), arbitrary real coefficients
are allowed. Set \(W=\|w\|_1\), \(\widetilde W=\|\widetilde w\|_1\),
and \(B=2W\widetilde W\). Its diagonal \(q_x^2\) terms do not
change under a sign flip; therefore
\[
 \alpha_x(F)\le
  4|w_x|\sum_{y\ne x}|\widetilde w_y|
  +4|\widetilde w_x|\sum_{y\ne x}|w_y|,\qquad
 \sum_x\alpha_x(F)\le8W\widetilde W=4B .                       \tag{FSP28}
\]
If \(B=0\), all targets and predictors are zero. If the physical
source coefficients are \(ca^{3-\Delta}f(ax)\) and
\(ca^{3-\Delta}g(ax)\), with fixed compact smooth sources and
\(\Delta\in(1/2,1)\), then \(B\le C a^{-2\Delta}\) by coefficient
counting alone. For a finite plane patch with \(|T_a|\le C a^{-2}\),
and with \(z+\Omega_r\subset\Omega_{R-1}\) for each source and
observation root \(z\),
domain monotonicity bounds all displayed \(m_R(z)\) by
\(M(r)=m^+_{\Omega_r}(0)\). Hence, for \(0<a\le1\),
\[
 \|v_{T_a}-\widehat v_{R,T_a}\|_2^2
     \le C a^{-(4\Delta+2)}M(r).                              \tag{FSP29}
\]
No M0, H2, moment scaling limit, or quantitative critical exponent
has been used. FE4 gives \(M(r)\downarrow0\). One may consequently
choose an integer \(r(a)\) with
\(M(r(a))\le\epsilon(a)a^{4\Delta+2}\), for any prescribed
\(\epsilon(a)\downarrow0\), and then a sufficiently large integer
\(R(a)\) containing all the required centered cubes. This is valid
for every sufficiently small real \(a\), but is only a
nonquantitative choice. It does not prove that \(R(a)=O(a^{-1})\)
or any specified polynomial radius suffices.

## 10. What the approximation pays in the exact NP metric

Take a finite pair set \(E\) with endpoints in \(T\). Define its
actual response vector \(r_e=\operatorname{Cov}_\mu(F,\sigma_e)\)
and the approximating vector
\(\widehat r_e=\operatorname{Cov}_{\pi_P}
                        (\widehat v_{R,T},\sigma_e)\).
By the exact ordinary projection identity NP20, contraction of
orthogonal projection, and FSP27,
\[
 \begin{split}
 (r-\widehat r)^T\Gamma_E^{-1}(r-\widehat r)
   &=\|\Pi_E(v_T-\widehat v_{R,T})\|_2^2
     \le{\cal E}_{R,F,T},\\
 \left|\sqrt{r^T\Gamma_E^{-1}r}
              -\sqrt{\widehat r^T\Gamma_E^{-1}\widehat r}\right|
   &\le\sqrt{{\cal E}_{R,F,T}} .
 \end{split}                                                \tag{FSP30}
\]
This is a bound in the true signed inverse pair Gram, not an
entrywise bound passed through an inverse. It does not assert a
bound in the stronger \(H_E^{-1}\) certificate of NP22.

Let \(\delta_T^2=\|v-v_T\|_2^2\) be the true full-plane observation
tail. Since \(v-v_T\) is orthogonal to every function of \(\sigma_T\),
\[
 \begin{split}
 \|v-\widehat v_{R,T}\|_2^2
   &=\delta_T^2+\|v_T-\widehat v_{R,T}\|_2^2
     \le\delta_T^2+{\cal E}_{R,F,T},\\
 \|v-\Pi_Ev\|_2^2
   &\le\delta_T^2+
       \left(\sqrt{{\cal E}_{R,F,T}}
            +\|(I-\Pi_E)\widehat v_{R,T}\|_2\right)^2 .
 \end{split}                                                \tag{FSP31}
\]
The comparison posterior is a finite plane function, generally
with even spin degrees higher than two. Its last displayed
nonquadratic norm has not been bounded. At a fixed finite source,
\(\delta_T\to0\) under an increasing exhaustive sequence of plane
sets by conditional-expectation martingale convergence. That old
fact has no uniform fixed-physical-patch rate as the source grows.
Thus FSP27 does pay a finite folded-kernel approximation, but does
not pay either of the two remaining approximation terms in NP26.

The newer FCS source-density input can be used without changing its
scope. If, for a stated source family and some \(p>1\), the actual
density \(L_w=A_w/z_w\) obeys \(\|L_w\|_{L^p(\rho)}\le D_p\), then
every measurable \(0\le X(D)\le1\) satisfies
\[
 E_{\rho_w}X
    \le D_p(E_\rho X)^{\,1-1/p}.                             \tag{FSP32}
\]
This is Holder with \(X^{p/(p-1)}\le X\). For example it applies to
each bounded shell-discrepancy probability or DS cylinder diameter.
FCS33 provides such density moments only under its stated additional
scale premises; none is assumed as a consequence of criticality
alone here. Even when available, FSP32 supplies neither a decay
rate for the original magnetization nor a lower bound for FSP22's
chi-square contrast. It also is not an OS source-quotient estimate.

## 11. Relation to the original critical target

The surface bound and the surface minorization are unconditional
finite-geometry improvements at the actual coupling. The Bayes
estimate uses the proved original-model shell comparisons and the
actual completed q/t kernels. It is stronger than an unnormalized
kernel comparison followed by inverse minimum-atom bounds, but its
source and observation costs remain explicit.

For SSH's actual scale \(L_m\asymp R/a\), the sufficient condition
still needed is its original
\[
 \sup_{x\ {\rm in\ the\ actual\ cap}}
  \left(\prod_{j<m}\eta_{L_j,L_{j+1}}\right)^2
       \mathfrak c_{L_m}(V,x)\le C L_m^{-6}.                 \tag{FSP33}
\]
The condition includes the actual retained source spaces and any
asserted compact source family. FSP1 bounds its source fee by a
surface exponential; FSP15 supplies no rate capable of compensating
that bound. The \(L^{-6}\) squared budget is still not proved.
The raw cap has \(O(L_m^3)\) terms and the physical off-diagonal
factor two; none of these powers or factors changes.

In the plane route, FSP21 identifies the entire predictor with the
actual plane likelihood contrast of the FCS source-cluster exterior.
FSP31 identifies the exact remaining observation and nonlinear
approximation costs. DPL membership uniqueness, fixed-root FK
finiteness, and FCS macroscopic-diameter statements do not control
those costs or the signed compensation. No new nonzero Ward
amplitude, full SF16/CS33 stress estimate, fixed pure-power field
normalization, non-Gaussian amplitude, or full-real-mesh OS/Mobius
limit is claimed.

## 12. Actual reading, fixed sources, and contribution

The task first observed remote main
00814c60580fdac332a0b2c98de19b45b03b2a58. The following files were
actually fetched and read in their entirety at that fixed commit.
Their hashes were returned by the read-only GitHub file connector;
the byte and LF counts were checked on its complete UTF-8 content.

| Source | Git blob | Actual reading |
|---|---|---|
| [SSH](stress-source-halforder.md) | baa39de25f3744345264b9d2fd27a209966f128d | 33,309 bytes / all 765 LF; actual source/HT/OS identities, constants, annuli, limit order and unpaid target |
| [NP](plane-nonlocal-response.md) | 64bcc43bd398df5147c082b02137f5be4c543b68 | 24,301 bytes / all 608 LF; real ordinary Gram and full-plane predictor distinction |
| Peer 3.3.7 [CC](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/conditional-cumulant.md) | 0f31bc91afb452a16bf23c863f7caef3dbb7d0ac | 32,822 bytes / all 475 LF; complete single-physical-copy fold, domain FKG and response normalization |
| Peer 3.3.7 [FE](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/folded-boundary-exhaustion.md) | 472d046e9bea742c81ca75decdf775766e6328f4 | 29,642 bytes / all 381 LF; actual shell bound, sign-only oscillations, uniqueness, and retained growing-source costs |
| Peer 3.3.7 [FSC](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/folded-sector-completion.md) | c5144a3e973a41a3ca59ea42ceac1e444940565d | 22,279 bytes / all 232 LF; agreement completion, both actual Gibbs/FK laws and both infinite passages |
| Peer 3.3.7 [DS](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/disagreement-specification.md) | 2248ab50f5dc6272e899f28c9f6c147c04c82a23 | 34,393 bytes / all 451 LF; actual membership specification and its exponential block cost, for comparison |
| Peer 3.3.7 [IF](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md) | aa38b75deb4bfb22ef40f08631ab311bac009acb | 12,473 bytes / all 159 LF; inherited original-plane conditional product, its direct proof and limited fixed-target rate |

The peer work directory was subsequently read at the newer actual main
8897389c4e1ba1f33a049bcbfcd231d00ff4c590. The above peer main blobs
were unchanged there. Both new batch019 main proofs were then fetched
and completely read before this file was written:

| New source | Git blob | Actual reading |
|---|---|---|
| Peer 3.3.7 [DPL](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/disagreement-physical-lift.md) | ec4e19d5d2bbce898edb353439e39aeea252e146 | 23,951 bytes / all 267 LF; all-domain insertion, tilted exterior sign marginal, physical DLR and membership uniqueness; used for precise scope comparison |
| Peer 3.3.7 [FCS](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/folded-cluster-source-law.md) | b27882ccca618b9bbcddd89154c21323a71d9fd4 | 37,217 bytes / all 422 LF; source normalization, ordered/repeated marks, complete q component, reflection-edge exterior, compensation and conditional density/diameter scope |

Fixed versions can be read by replacing the branch in the GitHub paths
with the listed commit. The immutable source roots are
[00814c60](https://github.com/TheorySwampland/ising-model/tree/00814c60580fdac332a0b2c98de19b45b03b2a58/research)
and [8897389c](https://github.com/TheorySwampland/ising-model/tree/8897389c4e1ba1f33a049bcbfcd231d00ff4c590/research).
Peer batch017 and batch018 reports were also read completely, 119
and 147 LF respectively, only to verify the adoption boundaries.
Their PASS labels and their separate review files were not used
as proof evidence. More distant FCS H2/WC/PK/BS ancestors are not
represented as a new complete audit; FSP32 explicitly states the
density premise actually needed.

The original external inputs used through FE/IF were checked in the
primary papers:
Michael Aizenman, Hugo Duminil-Copin and Vladas Sidoravicius,
[arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3),
Theorem 1.2 and Corollaries 1.4--1.5, for vanishing critical plus
magnetization in the three-dimensional nearest-neighbor model;
and Jian Ding, Jian Song and Rongfeng Sun,
[arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3),
Theorem 1.1 on printed page 2, for the finite arbitrary-signed
background comparison in IF. The actual returned primary text read
was ADS LF0--459, through printed page 9, and DSS LF0--406, through
the opening portion of printed page 6. This is a direct statement
and applicability check, not a new full review of either paper's
complete proof. No critical decay rate is imported.

The classical partial spin summation, HT parity toggle, OS
Cauchy--Schwarz, finite monotone coupling, and Bayes risk minimization
are not claimed as new general methods. The contribution relative
to the read SSH/NP interfaces is the original boundary representative
FSP7, the cancellation in FSP11--12 and surface cost FSP13, the
surface routing minorization FSP15, and the actual-prior posterior
estimate FSP27 with its exact NP metric and residual accounting.
The FCS source law, exterior, and lost-connection representation
remain peer results; FSP21--22 merely spell out their relation to
the particular full predictor requested here.

The parent requested this source comparison and identified the newer
remote commit during the work. The author formed the new boundary
integration, routing estimates, bounded-loss proof and their
connections above. The author has now read the review's complete 682 LF,
Sections 1--14, and accepts every proof-scope and source-reading restriction
recorded there. No mathematical change was requested or made. FSP32 retains
its explicit density premise; FSP33 and both remaining NP approximation terms
stay unpaid. The original problem remains OPEN. This actual author reception
is not an additional independent review.

The repository guide, current task/permission and continuation sections
of this unit's ENTRY, and the full original problem were read.
AGENTS2.md was not read. Only this assigned candidate was written.
No mathematical numerical computation, simulation, enumeration,
external publication, forum message or old checker was run. All
formulas were derived analytically; file identity checks are not
mathematical tests. Earlier SSH and peer manuscripts remain unchanged.

