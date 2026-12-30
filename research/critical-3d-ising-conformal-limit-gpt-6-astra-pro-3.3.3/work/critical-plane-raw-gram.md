# Raw linear–cubic Gram degeneration in the actual critical three-dimensional model

2026-10-07, Ising 3.3.3, root investigator. RG1–RG16 have passed a [complete non-author review](review-critical-plane-raw-gram.md). This actual-model supplement accompanies the [TC finite top-degree theorem](top-degree-coercivity.md). It uses the prescribed nearest-neighbor critical free state, its finite free boxes and the actual independent sparse-plane experiment. It does not change TC's proof or reinterpret its path example as a three-dimensional marginal.

The result is an actual-model counterexample to a stronger intermediate estimate: the full raw Gram of all observed linear and distinct-label cubic monomials has no size-independent lower eigenvalue. It degenerates already on deterministic planar sets, and with probability tending to one for the sparse masks used in SL/SM. The sparse statement needs only the actual infrared upper bound; the exponent in its sampling rate is a chosen parameter. A further (P) bound improves the rate. The top-degree Schur lower bound in TC remains valid.

## 1. Model and the precise intermediate statement

Let \(\mu_N\) be the zero-field nearest-neighbor Ising law at the actual \(\beta_c\) in a finite free box \(\Lambda_N\subset\mathbb Z^3\). Its two-point function is \(G_N(x,y)\). Let \(\mu_\infty\) be the prescribed infinite-volume free critical state. The standard actual infrared and free-volume comparison inputs give
\[
0\le G_N(x,y)\le G_\infty(x-y)
\le \frac{C_{\rm IR}}{1+|x-y|_\infty}.
\tag{RG1}
\]
The inequality includes bounded separations after increasing the fixed constant. The already reviewed ES/GP source chain retains this actual bound; the direct primary locations are Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), (5.36)–(5.37), with the critical passage at (5.26). No fixed power law, field limit or anomalous exponent is assumed.

For any finite observed set \(B\), define the real feature vector
\[
\mathcal V_B=(\,\sigma_x:x\in B;\
 \sigma_x\sigma_y\sigma_z:\{x,y,z\}\subset B,\ |\{x,y,z\}|=3\,).
\]
Each cubic subset occurs once. These are centered features in the zero-field law. Write
\(\mathsf G^{\rm raw}_{N,B}=E_N[\mathcal V_B\mathcal V_B^{\mathsf T}]\).
The finite law has full support, so the canonical monomials are linearly independent and this finite matrix is strictly positive. The claim rejected below is a lower bound
\(\mathsf G^{\rm raw}_{N,B}\succeq cI\)
with \(c>0\) independent of growing \(N,B\), in these raw coordinates.

There is no conflict with TC:
\[
\inf_{\ell\ {\rm linear}}E_N\Big|\ell+
      \sum_{|S|=3}b_S\sigma_S\Big|^2
\ge c_3\sum_{|S|=3}|b_S|^2.
\tag{RG2}
\]
RG2 controls only the highest coefficients after all linear adjustments.

## 2. Two elementary actual bond estimates

For an internal nearest-neighbor edge \(e=\{x,y\}\), put \(\tau_e=\sigma_x\sigma_y\). The one-edge free model has expectation \(\tanh\beta_c\). Increasing all other ferromagnetic couplings from zero to their actual values, GKS gives
\[
E_N\tau_e\ge \tanh\beta_c=:t_*>0.
\tag{RG3}
\]
The bound holds uniformly over every containing free box and over the edge location. It also holds in the infinite state.

For two edges \(e=\{x,y\}\), \(f=\{u,v\}\), the finite Lebowitz inequality and GKS give
\[
0\le\operatorname{Cov}_N(\tau_e,\tau_f)
\le G_N(x,u)G_N(y,v)+G_N(x,v)G_N(y,u).
\tag{RG4}
\]
Repeated endpoints are allowed, with \(G_N(x,x)=1\). For distinct fixed-length edges whose anchors have distance \(r\), RG1 bounds the right side by \(C(1+r)^{-2}\). At small \(r\), boundedness of the spins supplies the same bound after changing \(C\).

Thus for any subset of distinct, parallel edges anchored in a planar box of diameter \(L\),
\[
\sup_e\sum_f
\big|\operatorname{Cov}_N(\tau_e,\tau_f)\big|
\le C\log(e+L).
\tag{RG5}
\]
Indeed the two-dimensional shell count has order \(r+1\), and
\(\sum_{r\le CL}(r+1)(1+r)^{-2}\le C\log(e+L)\).
The sum can be enlarged to all lattice anchors, so the bound holds for arbitrary subsets of the planar edges. It is uniform in the outer box.

If the separate actual upper bound
\[
G_\infty(x)\le C_P(1+|x|_\infty)^{-p},
\qquad p>1,
\tag{P}
\]
is available, the same proof uses \((1+r)^{-2p}\), summable on the plane. Then the right side of RG5 is a constant independent of \(L\). This strengthening does not require (R) or any continuum law.

## 3. Deterministic planar counterexample in actual free boxes

Use the plane \(x_0=0\) and the observed root \(o=0\). For integers \(R\ge2\), choose the \(m=R^2\) distinct edges
\[
e_{r,s}=\{(0,3r,3s),(0,3r+1,3s)\},
\qquad 1\le r,s\le R.
\]
They are disjoint and avoid the root. Let \(B_R\) contain the root and all their endpoints. Every free box with \(N\ge3R+1\) contains the source. Define
\[
Y_{N,R}=\frac1m\sum_e\tau_e,\qquad
g_{N,R}=E_NY_{N,R},\qquad
P_{N,R}=\sigma_o(Y_{N,R}-g_{N,R}).
\tag{RG6}
\]
This is a canonical odd polynomial. Its only linear coefficient is \(-g_{N,R}\) at the root, and its \(m\) distinct cubic coefficients are \(1/m\). No cubic collapses to a linear monomial because the root is outside all edges. No two cubics have the same three-element label set.

The exact identity \(\sigma_o^2=1\) gives, with no independence requirement,
\[
E_N P_{N,R}^2
=\operatorname{Var}_N(Y_{N,R})
\le \frac{C\log(e+R)}m.
\tag{RG7}
\]
The last step is RG5. Meanwhile RG3 gives
\[
\|{\rm coeff}(P_{N,R})\|_2^2
=g_{N,R}^2+\frac1m\ge t_*^2.
\]
The Rayleigh principle therefore yields
\[
\boxed{\quad
\lambda_{\min}(\mathsf G^{\rm raw}_{N,B_R})
\le C\,\frac{\log(e+R)}{R^2}
\longrightarrow0,
\quad N\ge3R+1.
\quad}
\tag{RG8}
\]
The same polynomial belongs to the feature space of any larger observed set, by setting its other coefficients to zero. The estimate is uniform over the actual free outer boxes; it is not obtained by replacing the three-dimensional model with a path.

At each fixed \(R\), finite spin-moment convergence passes the construction to the infinite critical free state, with \(g_{\infty,R}=E_\infty Y_R\). RG8 holds there as well. Under (P), the logarithm in RG7–RG8 is removed. In either version the right side of TC's RG2 is \(c_3/m\), entirely compatible with this example.

## 4. The actual sparse mask contains many observed edges

Fix a nonzero smooth nonnegative compact planar profile \(\rho\), constants \(\alpha,c>0\), and a sampling exponent
\[
s\in(1,2).
\]
The symbol \(s\) here is only the exponent chosen in the observation rate. No two-point estimate with exponent \(s\) is assumed. Independently of all spins, observe each planar lattice vertex with probability
\[
\pi_{a,z}=1-\exp[-\alpha c^2 a^{2-s}\rho(az)],
\qquad a>0.
\tag{RG9}
\]
When the SL/SM assumptions are in force, set \(s=p=2\Delta\) to recover their exact mask.

Because \(\rho\) is continuous and positive somewhere, choose two fixed planar rectangles \(U_0,U_1\) with disjoint closures, positive separation, and both closures contained in a region where \(\rho\ge\rho_*>0\). For all sufficiently small real \(a\), each rectangle contains at least \(c_0a^{-2}\) lattice sites. Inside \(U_1\), choose a deterministic family \(\mathcal E_a\) of parallel disjoint nearest-neighbor edges with anchors on a three-spaced lattice and both endpoints in \(a^{-1}U_1\). Its cardinality is between fixed positive multiples of \(a^{-2}\).

Uniformly at these sites,
\[
c_1a^{2-s}\le\pi_{a,z}\le c_2a^{2-s}.
\tag{RG10}
\]
The lower inequality follows from \(1-e^{-u}\ge u/2\) for sufficiently small \(u\); the upper inequality follows from \(1-e^{-u}\le u\).

Let \(M_a\) count the edges of \(\mathcal E_a\) whose two endpoints are both observed. The events for different edges are independent because the edges are vertex-disjoint. Hence
\[
E_B M_a\asymp a^{2-2s}\longrightarrow\infty,
\qquad
P_B\{M_a<c_3a^{2-2s}\}
\le \exp[-c_4a^{2-2s}]
\tag{RG11}
\]
after fixing suitable constants. This is the usual elementary multiplicative Chernoff inequality for independent, not necessarily identically distributed Bernoulli variables. It follows directly by applying the exponential Markov inequality to their product moment generating function.

Likewise the probability of no observed root in \(a^{-1}U_0\) is at most
\[
\prod_{z\in a^{-1}U_0}(1-\pi_{a,z})
\le \exp[-c_5a^{-s}].
\tag{RG12}
\]
Both estimates hold for all sufficiently small real meshes. They concern only the independent mask and are uniform in every outer spin box containing the fixed physical observation region.

## 5. High-probability degeneration for the exact sparse experiment

On the good mask event from RG11–RG12, select the lexicographically first observed vertex \(o_a\) in \(a^{-1}U_0\). Retain every fully observed edge in \(\mathcal E_a\), of which there are \(m=M_a\). The root is outside all those edges. Define, in each containing finite free box,
\[
Y_{a,N,B}=\frac1m\sum_{e\ {\rm retained}}\tau_e,\qquad
g_{a,N,B}=E_NY_{a,N,B},\qquad
P_{a,N,B}=\sigma_{o_a}(Y_{a,N,B}-g_{a,N,B}).
\tag{RG13}
\]
All choices and coefficients depend on the mask, the known Gibbs law and the outer box. They do not depend on the observed spin values. This is an allowed vector in the complete mask-adaptive raw linear–cubic feature space.

The planar diameter is \(O(a^{-1})\), so RG3 and RG5 give
\[
g_{a,N,B}\ge t_*,
\qquad
E_NP_{a,N,B}^2
=\operatorname{Var}_NY_{a,N,B}
\le C\frac{\log(e+a^{-1})}{M_a}.
\]
Consequently, on one event depending only on the mask, for every containing free outer box,
\[
\boxed{\quad
\lambda_{\min}(\mathsf G^{\rm raw}_{N,B_a})
\le C a^{2s-2}\log(e+a^{-1}),
\quad}
\tag{RG14}
\]
where that event has probability at least
\[
1-\exp[-c_4a^{2-2s}]-\exp[-c_5a^{-s}]
\longrightarrow1.
\]
Thus the inverse norm of the complete raw feature Gram is not bounded in probability as the mesh vanishes. More precisely, on the displayed event it is at least a fixed multiple of
\(a^{-(2s-2)}/\log(e+a^{-1})\),
which diverges. Strict finite-matrix positivity is retained.

Under (P) with any exponent \(p>1\), replace the planar row budget by a constant. The sharper upper bound in RG14 is \(Ca^{2s-2}\). In the specific SL/SM regime \(s=p\), it is \(Ca^{2p-2}\). The unconditional version with the logarithm already establishes degeneration; it does not depend on (P).

At each fixed mesh the observed set is finite. Passing all its moments to the prescribed infinite free state gives the same assertion there, with the infinite-state means in RG13. There is no exchange between the growing-mask limit and finite-set DLR. In fact the finite-box version is already uniform in all containing outer boxes.

## 6. Why this does not contradict a normal-ordered inverse bound

For each retained edge \(\{x,y\}\), normal ordering uses the actual same-box two-point function:
\[
\zeta_{o_a,x,y}
=\sigma_{o_a}\sigma_x\sigma_y
-G_N(x,y)\sigma_{o_a}
-G_N(o_a,x)\sigma_y-G_N(o_a,y)\sigma_x.
\]
Since \(g_{a,N,B}=m^{-1}\sum_eG_N(x,y)\), the exact same polynomial has the different coordinate expression
\[
P_{a,N,B}
=\frac1m\sum_e\zeta_{o_a,x,y}
+\frac1m\sum_e
  [G_N(o_a,x)\sigma_y+G_N(o_a,y)\sigma_x].
\tag{RG15}
\]
The order-one raw coefficient at the root has been absorbed by the internal-pair subtraction. The positive physical gap between \(U_0\) and \(U_1\), together with RG1, bounds every remaining linear coefficient by \(Ca/m\). The edges are disjoint. Therefore the squared coefficient norm in these normal-ordered coordinates is at most
\[
\frac1m+\frac{Ca^2}{m}\longrightarrow0.
\tag{RG16}
\]
For the deterministic construction, the analogous coefficient norm is also \(O(1/m)\), since all correlations are at most one and the endpoints are distinct.

Thus the raw Rayleigh quotient is not invariant under this growing linear shear. The construction is consistent both with TC's uniformly positive highest-degree Schur complement and with a possible probabilistic inverse bound in normal-ordered coordinates. Neither of those is a uniform inverse bound for the raw matrix disproved by RG14.

## 7. Sources, proof ownership and remaining target

The root proposed and derived this actual-plane supplement after the TC author supplied a fixed-coupling path example. The current-mixing investigator first checked the deterministic construction, then independently read and reconstructed the complete frozen RG1–RG16 manuscript. The accompanying review records its identity, fixed source checks and full scope; adoption changes only status and the direct infrared citation.

The finite inputs are the one-edge computation plus GKS, finite Lebowitz, the actual infrared comparison RG1, planar shell counting and the independent Bernoulli mask. The first three actual-model inequalities are retained in the already fully reviewed ES/GP chain; a convenient fixed own reference is [ES at 89b55e30](https://github.com/TheorySwampland/ising-model/blob/89b55e30ba15f2bfe8c9728406b2910727fd9037/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/even-sector-spectral-certificate.md), §§0 and 5. The finite Lebowitz four-spin form is also the one in Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), (3.11), with its finite switching setup. The exact sparse mask is [SM at b1255c0b](https://github.com/TheorySwampland/ising-model/blob/b1255c0b5899795ac4e9cc8f6cfd91ea4954462f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sparse-mask-complete-linear.md); its continuum limit theorem is not a proof input here.

No numerical test or estimate of \(\beta_c\) is needed. The positivity \(t_*=\tanh\beta_c>0\), the exact \(\sigma_o^2=1\) identity and the covariance row sum prove the assertions at the original critical coupling.

This is a strict negative result about one intermediate raw coefficient estimate in the exact model. It is not a negative solution of the original non-Gaussian conformal-limit problem. It neither proves an actual positive fourth amplitude nor identifies the complete cubic predictor, the full posterior, hidden boundary sufficiency, F or SCT.
