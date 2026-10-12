# Local second-difference improvements cannot repair the retained Gram stress

**Unit:** Ising 3.3.10. **Batch:** 14, 2026-10-12 UTC.  
**Author:** /root/gram_response.  
**Read baseline:** 63a39a234d604e289221b6c7de66893e6e23f8b2.  
**Owned baseline tree:** c50aca2ecf75e2e09581dd04b7b5e7e41f1f1e60.  
**Status:** **PASS after one complete independent nonauthor review**
of the corrected mathematical freeze 1b887dcc98f542b0f9b0fd4e0d09ce39cb944a88.
The [full review](retained-gram-response-review.md) records the initial
cap-definition request, its correction and every proof/source boundary.
The author read all 494 review lines before this status/provenance update.

## 0. Result and the exact remaining problem

GT27 asks for a bound on the actual raw stress projected onto the
retained spectral space of the original reflected four-spin Gram
matrix. Trace and rank estimates do not pay it. A different possible
strategy would change the stress by a local scalar improvement or
microscopic smoothing and hope to remove the offending modes.

This note proves an obstruction to that strategy in the original
critical NN Ising state. Let the correction be a fixed finite sum of
bounded spin-even local records acted on by finite translation stencils
whose zeroth and first moments vanish. For every actual separated SCT
cap, its **full OS norm** obeys
\[
\begin{array}{c|c}
\text{Premise}&
 \|\theta_\gamma I_a(H^\gamma)\|_{\theta_\gamma}\\ \hline
\text{Actual three-dimensional critical IR}&C A_R\\
\text{Original sampled M0 and MMS}&
 C\mathfrak M\, (a^5/b_a^2)\,R A_R\\
\text{GT10 pointwise power and }b_a=ca^{3-\Delta}&
 C a^{2\Delta-1}R^{1-2\Delta}A_R .
\end{array}
\tag{RG1}
\]
Here the coefficient and its first two spatial derivatives have sizes
\(A_R,A_R/R,A_R/R^2\), respectively, on an annulus of scale \(R\).
All records, stencils, source envelopes and their support radii are
fixed. The third row uses \(1/2<\Delta<1\) as an extra premise;
the first row uses no field normalization premise.

The full six-cap, four-source-derivative version has the same bounds.
Consequently the GT27 seminorms of \(T_a^0\) and \(T_a^0+I_a\) have
identical mesh-first inner limsups under sampled M0 with
\(a^5/b_a^2\to0\), or separately under GT10. This includes infinite
limsups and the properly ordered compact-source-family version.
The actual Gram matrix, eigenvectors and thresholds stay unchanged.

The proof transfers both stencil differences to the **complete**
smooth coefficient, then uses two genuine crossing connections in
the covariance of the remaining even local records. Their vacuum
means are removed exactly. No locality, Dirichlet estimate or
positivity is assigned to a spectrally projected spin polynomial.

Thus GT27 is not established. A broad class of actual finite local
changes cannot change that problem. The norms concern separated
reflection geometry; ordinary coincident-point contact data may
still change. Zeroth-order mixing, an unbounded renormalization
coefficient, a divided derivative \(a^{-2}\Delta_{\rm lat}\),
a growing record support and a nonlocal improvement are not covered
by the vanishing claim. No scalar trace theorem, conservation law
or Ward amplitude is inferred.

## 1. Original state, finite record and actual component grid

Throughout,
\[
\mu=\mu_{\beta_c}^{\mathrm f},\qquad \beta=\beta_c,\qquad
G(x,y)=\mu(\sigma_x\sigma_y),\qquad
\Phi_a(f)=b_a\sum_xf(ax)\sigma_x,\quad b_a\ne0 .
\tag{RG2}
\]
This is the prescribed zero-field, unit-coupling, nearest-neighbor
model on \(\mathbb Z^3\), with the free-box infinite-volume
prescription. All finite spin identities below pass to this same
local free limit before any mesh limit.

Write the original component centers as
\(\Gamma_s^a=a(\mathbb Z^3+\delta_s)\), where \(s=(i,j)\),
\(\delta_{ii}=0\), and
\(\delta_{ij}=(e_i+e_j)/2\) for \(i<j\). The original tensor is
the GT2/AN2 one, including its tracefree diagonal projection:
\[
T_a^0(H)=\sum_s\nu_s\sum_{x\in\mathbb Z^3}
 H_s(a(x+\delta_s))\widetilde Q_s(x),\qquad
\nu_{ii}=1,\quad \nu_{ij}=2\quad(i<j).
\tag{RG3}
\]
There is no extra \(a^3\). Its mean is zero by cubic symmetry
and pointwise tracefreeness.

Choose finitely many local functions \(B_\ell\), each depending
on spins in a fixed finite set \(S_\ell\subset\mathbb Z^3\).
Require spin-evenness \(B_\ell(-\sigma)=B_\ell(\sigma)\).
Complex functions are allowed; real functions give real corrections.
Write \(B_{\ell,x}\) for the integer translate of the same record.
No current history, altered Gibbs law or continuum field is used.
The supports and functions do not grow as \(a\to0\).

For each component and seed choose finite coefficients
\(c_{s\ell}(z)\), \(z\in\mathbb Z^3\), satisfying
\[
\sum_z c_{s\ell}(z)=0,\qquad
\sum_z z_kc_{s\ell}(z)=0\quad(k=1,2,3).
\tag{RG4}
\]
They may belong to a bounded family on one fixed finite support;
this is the coefficient variation allowed uniformly below.
Define the actual local correction and its raw contraction:
\[
\begin{split}
 I_{s,a}(a(x+\delta_s))
  &=\sum_{\ell,z}c_{s\ell}(z)B_{\ell,x+z},\\
 I_a(H)&=\sum_s\nu_s\sum_x
       H_s(a(x+\delta_s)) I_{s,a}(a(x+\delta_s)).
\end{split}
\tag{RG5}
\]
The subscript \(a\) records the physical grid, not a divided
derivative. For every component, \(\mu I_{s,a}=0\) by RG4
and translation invariance. Thus every coefficient cap has
zero mean.

The theorem permits more than covariant tensor improvements.
To use \(T^0+I\) as a physical tensor, its component symmetries
must also be checked. Section 6 gives a scalar Hessian example
on these grids. The estimate does not presume such a symmetry
or infer a Ward identity from it.

## 2. Two crossing connections for any fixed even local record

For two even labeled spin lists of lengths \(m,n\ge2\),
the finite current allocation and pairing proof of AN5--AN6 gives
\[
0\le
\operatorname{Cov}(\sigma_{\boldsymbol x},\sigma_{\boldsymbol y})
\le mn(m+n-3)!!\,g_*^2,
\qquad
g_*=\max_{i,j}G(x_i,y_j).
\tag{RG6}
\]
Indeed AN5 selects a first cross-list pair, contributing one
\(G(x_i,y_j)\). Both residual lists have odd length, so every
residual pairing contains a second cross-list pair. Bound that
pair by \(g_*\), and every remaining two-point function by one.
There are \((m+n-3)!!\) residual pairings for each first choice.
Collisions within a list are allowed by the original parity
convention; the separated lists used below have no cross
collision. Pass first through the finite local free limit.

Every record has its exact finite Walsh expansion
\[
\begin{split}
B_\ell&=\sum_{A\subset S_\ell}b_{\ell,A}\sigma_A,
\qquad b_{\ell,A}=0\quad\text{for odd }|A|,\\
B_\ell^\circ&=B_\ell-\mu B_\ell
=\sum_{\substack{A\ne\varnothing\\ |A|\ {\rm even}}}
 b_{\ell,A}(\sigma_A-\mu\sigma_A).
\end{split}
\tag{RG7}
\]
The empty coefficient drops exactly. Expanding the covariance
and using RG6 yields a finite constant \(C_B\), depending only
on the chosen records, such that
\[
\left|
 \operatorname{Cov}_\mu(\theta\overline{B_{\ell,x}},B_{m,y})
\right|\le C_B\,g_*^2
\tag{RG8}
\]
whenever all distances between the two complete supports are
covered by \(g_*\). Reflection can produce another finite
polynomial, with the same Walsh-coefficient bound. The seed
need not be scalar under the reflection. No entrywise sign
is assigned to a covariance of signed records.

Take finite complex coefficients \(h_{\ell,x}\) with all
complete record supports in one strict half-space, and put
\(V=\sum_{\ell,x}h_{\ell,x}B_{\ell,x}^\circ\).
Original RP and RG8 imply
\[
0\le\|V\|_\theta^2
 =\mu[(\theta\overline V)V]
 \le C_Bg_*^2\Big(\sum_{\ell,x}|h_{\ell,x}|\Big)^2,
\qquad
\|V\|_\theta\le C_B^{1/2}g_*
                          \sum_{\ell,x}|h_{\ell,x}|.
\tag{RG9}
\]
Centering is essential: the uncentered product of record means
has no two-crossing bound. RG9 is an estimate for the actual
OS form after exact scalar-mean subtraction, not ordinary
variance or a positive covariance remainder.

## 3. Complete cap, finite collar and two summations by parts

Use the six coefficient caps and coordinate site planes of
SK Section 3. Original stress coefficients lie in
\(R/2\le|u-c|\le3R\), the common source envelope lies in
\(B(c,r_*)\), and the plane for cap \(\gamma=(j,\varepsilon)\)
is within \(a/2\) of
\(\varepsilon u_j=\varepsilon c_j+R/12\).
On that cap, \(\varepsilon(u_j-c_j)\ge R/6\).

Let \(L_*\) bound every seed radius, stencil radius and
component offset. For \(R\ge R_0(r_*)\) and sufficiently small
\(a\le cR/(1+L_*)\), all records in RG5, including those exposed
by the reindexing below, lie at distance at least \(c_0R\)
beyond the same plane. Their reflected records are on the
other side. All cross-record endpoint distances are at least
\(c_0R/a\) lattice units, after decreasing a fixed \(c_0>0\)
once. Central sources remain on their original side.
A midpoint never substitutes for an endpoint; the plane is
not moved through a growing record.

On the same translated component grid, exact finite reindexing
gives
\[
\begin{split}
h_{s\ell}(a(x+\delta_s))
 &=\sum_zc_{s\ell}(z)
       H_s(a(x+\delta_s)-az),\\
I_a(H)&=\sum_{s,\ell,x}\nu_s
       h_{s\ell}(a(x+\delta_s))B_{\ell,x}
       =\sum_{s,\ell,x}\nu_s
       h_{s\ell}(a(x+\delta_s))B_{\ell,x}^\circ .
\end{split}
\tag{RG10}
\]
Each sum \(\sum_xh_{s\ell}(a(x+\delta_s))\) equals
\((\sum_zc_{s\ell}(z))\sum_xH_s(a(x+\delta_s))=0\),
which proves the second equality, even after the cap is cut.

Both conditions in RG4 and Taylor's integral formula yield
\[
h_{s\ell}(u)
=a^2\sum_zc_{s\ell}(z)
 \int_0^1(1-t)\,
       z^{\mathsf T}D_u^2H_s(u-taz)z\,dt .
\tag{RG11}
\]
There is no remainder beyond this exact integral.
For coefficient support volume \(O(R^3)\) and
\(\|D_u^kH\|_\infty\le C A_RR^{-k}\), \(k=0,1,2\),
the fixed collar contains \(O(a^{-3}R^3)\) grid points.
Hence
\[
\sum_{s,\ell,x}\nu_s
 |h_{s\ell}(a(x+\delta_s))|
\le C_{B,c}\,a^{-1}RA_R .
\tag{RG12}
\]
The constant includes the fixed second moments
\(\sum_z|c_{s\ell}(z)||z|^2\), component factors, and seed
count. No absolute external-source-pair sum has appeared.

This calculation acts on the **already cut** coefficient
\(H^\gamma=w_\gamma H\). For the adjoint stencil \(L^*\)
in RG10 its commutator is exactly
\[
L^*(wH)-wL^*H
=\sum_zc(z)[w(u-az)-w(u)][H(u-az)-H(u)]
+H(u)L^*w(u).
\tag{RG13}
\]
The first product is \(O(a^2A_R/R^2)\). The last term has
the same order using both stencil moments. Deleting this
commutator would be wrong; retaining it costs no lower
derivative order. Extend the angular cutoff smoothly from
the annulus to its fixed collar if needed; no value near
the origin enters. All diagonal components use the same
cap at their vertex, and off-diagonal factor two is retained.

## 4. Original OS norm under three independent premises

Apply RG9 to the centered form RG10. The geometric gap gives
\[
\|\theta_\gamma I_a(H^\gamma)\|_{\theta_\gamma}
\le C\,g_{a,R}\,a^{-1}RA_R,\qquad
g_{a,R}=\sup_{\|z\|_\infty\ge c_0R/a}G(0,z).
\tag{RG14}
\]
As in GT14, an outside stress is reflected into the source-side
OS space. Component reflection signs and complex conjugates
remain in the reflected spin function.

**Actual IR only.** The three-dimensional critical IR bound
gives \(g_{a,R}\le Ca/R\), hence
\[
\|\theta_\gamma I_a(H^\gamma)\|_{\theta_\gamma}
\le C A_R.
\tag{RG15}
\]
This improves the old \(a^{-1/2}R^{1/2}A_R\) budget for this
particular class of actual corrections, without M0 or a
normalization premise. It is not a nonzero limiting amplitude.

**Original sampled M0 and MMS.** At the single original radius
\(L=\lfloor1/a\rfloor\), the bump and GT8 give
\[
\sup_{\|z\|_\infty\ge L}G(0,z)
\le C\mathfrak M a^6/b_a^2.
\]
Enlarge the fixed starting radius so \(c_0R/a\ge L\). No
unsampled mesh or full-mesh interpolation is used. Therefore
\[
\|\theta_\gamma I_a(H^\gamma)\|_{\theta_\gamma}
\le C\mathfrak M\,\frac{a^5}{b_a^2}RA_R.
\tag{RG16}
\]
Its full OS norm vanishes at each large fixed \(R\) if
\(a^5/b_a^2\to0\) on these same meshes. M0 without this
additional window proves the bound, not its vanishing.

**GT10 pointwise power.** Separately assume
\[
b_a=ca^{3-\Delta},\quad \tfrac12<\Delta<1,\qquad
G(0,z)\le C_G(1+\|z\|_\infty)^{-2\Delta}.
\tag{RG17}
\]
Then
\[
\|\theta_\gamma I_a(H^\gamma)\|_{\theta_\gamma}
\le C a^{2\Delta-1}R^{1-2\Delta}A_R.
\tag{RG18}
\]
This norm estimate uses the pointwise bound, not a separate M0.
Full-small-mesh M0 with this fixed power is one previously
proved sufficient route to RG17; sparse M0 is not upgraded
to it. The threshold \(\Delta>1/2\) makes the mesh factor
vanish. At \(\Delta=1/2\) it is merely bounded; this is not
an actual-Ising sharpness assertion. None of these bounds
is transferred to a sourced posterior or random deleted graph.

## 5. Full source Sobolev norm and invariance of GT27

Fix the source cube, envelope \(\rho\), original matrix
\(\mathsf K=(b_a^2a^{-3})^2\mathsf G\), threshold and
cap projector \(P_+^\gamma\) of GT3, GT12 and GT18.
Changing the stress changes none of them. For a kernel
\(\mathbb H(u;Y)\), \(Y=(y,z)\), impose the complete bounds
\[
\max_{\substack{|\alpha|\le4\\0\le k\le2}}
 R^k\|D_u^k\partial_Y^\alpha\mathbb H\|_\infty
\le C A_R
\tag{RG19}
\]
on the original compact source cube and stress annulus.
Define the genuine Hilbert-valued norm
\[
\mathcal B_{a,4}^\gamma(\mathbb H)^2
=\sum_{|\alpha|\le4}\int_{Q^2}
 \|\theta_\gamma I_a(\partial_Y^\alpha
               \mathbb H^\gamma(\cdot;Y))\|_{\theta_\gamma}^2\,dY.
\tag{RG20}
\]
The finite derivative count/source volume shows that RG15,
RG16 and RG18 hold for \(\mathcal B_{a,4}^\gamma\) with
the same mesh/radius powers. Both derivatives of the cap
product have already been retained.

In this note the notation \(\mathcal N_{a,4,+}^{\gamma,T}
(\mathbb H)\) includes the coefficient cap: it is GT18
evaluated at \(\mathbb H^\gamma=w_\gamma\mathbb H\), with
raw insertion \(T_a\). Explicitly,
\[
\mathcal N_{a,4,+}^{\gamma,T}(\mathbb H)^2
=\sum_{|\alpha|\le4}\int_{Q^2}
 \|P_+^\gamma\theta_\gamma
     T_a(\partial_Y^\alpha\mathbb H^\gamma(\cdot;Y))
   \|_{\theta_\gamma}^2\,dY.
\]
The cap, plane, source set, Gram matrix, threshold and projector
are fixed while differentiating \(Y\). This same convention
applies to every occurrence below, including RG24--RG26.
Minkowski in the finite direct sum of
\(L^2(Q^2;\mathcal H_\theta)\), then projection contraction,
gives
\[
\left|
\mathcal N_{a,4,+}^{\gamma,T^0+I}(\mathbb H)
-\mathcal N_{a,4,+}^{\gamma,T^0}(\mathbb H)
\right|
\le\mathcal B_{a,4}^\gamma(\mathbb H).
\tag{RG21}
\]
This controls the actual projected-stress norm without an
inverse-threshold cost. Bounding absolute response entries
and dividing by \(\sqrt\ell\) would lose information
preserved by RG21. The full AN quadratic projection and
any orthogonal subprojection satisfy the same statement.

### Required derivatives of the complete SCT kernel

Retain SK22 with its complete remainder:
\[
\mathbb H_{\rm rec}^\epsilon
=f(y)g(z)\frac{F_R^\epsilon(w+d)-F_R^\epsilon(w-d)}2,
\quad
w=u-(y+z)/2,\quad d=(y+z)/2-c,\quad \epsilon\in\{0,a\}.
\tag{RG22}
\]
For every fixed \(q\),
\(\|D^qF_R^\epsilon\|_\infty\le C_q|p|R^{1-q}\).
To check this directly from SR9, derivatives of \(\chi_RK_p\)
have size \(C|p|R^{2-q}\); the centered first difference is
an integral of a first derivative; and the explicit
\(a^2\partial_i^2/24\) correction is bounded by
\(C(a/R)^2\) times the same scale. This is uniform for
\(a\le R/100\).

Use the exact integral of a first directional derivative
for RG22. A source derivative hits \(f,g\), the bounded
linear vector \(d\), or an affine translated argument.
An argument derivative adds a derivative of \(F_R^\epsilon\);
differentiating \(d\) does not remove one already present.
The same argument applies inside the complete SK23 integral.
It proves RG19 with
\[
\begin{array}{c|c}
\text{complete profile}&A_R\\ \hline
\mathbb H_{\rm rec}^\epsilon&C_{f,g}|p|\\
\mathbb H_k^\epsilon&C_{k,f,g}|p|R^{-2k}\\
\mathbb H_{{\rm rem},N}^\epsilon&C_{N,f,g}|p|R^{-2N}.
\end{array}
\tag{RG23}
\]
This supplies the second spatial derivative in addition
to SK25. All four source derivatives, both SK30 pieces,
the half-step correction, midpoint cosets and exact
remainder remain. No finite Taylor truncation is used.

Sum RG21 over the six distinct caps. Under sampled M0,
\[
\begin{split}
&\left|\sum_\gamma\mathcal N_{a,4,+}^{\gamma,T^0+I}
       (\mathbb H_{\rm rec}^\epsilon)
-\sum_\gamma\mathcal N_{a,4,+}^{\gamma,T^0}
       (\mathbb H_{\rm rec}^\epsilon)\right|
 \le C\mathfrak M|p|\,\frac{a^5}{b_a^2}R .
\end{split}
\tag{RG24}
\]
Under RG17 its right side is instead
\(C|p|a^{2\Delta-1}R^{1-2\Delta}\).
Thus in either vanishing regime, at every large fixed \(R\),
\[
\boxed{\quad
\limsup_{a\downarrow0}\sum_\gamma
 \mathcal N_{a,4,+}^{\gamma,T^0+I}
                  (\mathbb H_{\rm rec}^\epsilon)
=
\limsup_{a\downarrow0}\sum_\gamma
 \mathcal N_{a,4,+}^{\gamma,T^0}
                  (\mathbb H_{\rm rec}^\epsilon).
\quad}
\tag{RG25}
\]
Both sides may be infinite. For sampled M0, the mesh limit
is restricted to the original set. GT27 for the two stresses
is equivalent, with the same admissible large-radius bound.
A divergence or failure of that radius condition cannot be
removed by such a correction. No assertion that the original
GT27 actually diverges has been made.

For a compact smooth source family \(\mathcal K\), choose
one envelope/cube and the same original projection at each
\((a,R,\gamma)\). If RG19/RG23 is uniform and the fixed
records/stencils stay in the specified bounded class, RG24
is uniform. RG25 then holds with
\[
\limsup_a\ \sup_{(f,g)\in\mathcal K}\sum_\gamma
 \mathcal N_{a,4,+}^{\gamma,T}
       (\mathbb H_{{\rm rec},f,g}^\epsilon)
\tag{RG26}
\]
on each side. The supremum and limsup were not interchanged.
This is invariance of the correct quantified criterion,
not a proof of the criterion.

### Actual signed physical response

Every correction cap has mean zero. Its exact finite source
Fourier expansion can center the physical source product.
AN8 bounds each such source uniformly in both frequencies.
Six-dimensional Fourier Cauchy--Schwarz and Hilbert-valued
Parseval, with four source derivatives, give
\[
|\mathfrak R_{a,I}^{\rm M}(\mathbb H)|
\le C\sum_\gamma
 C_{a,\theta_\gamma}(\rho)\,
                   \mathcal B_{a,4}^\gamma(\mathbb H).
\tag{RG27}
\]
The filtered response obeys the same bound by projection
contraction. Source summation precedes the estimate, with
no \(b_a^2a^{-6}\) loss. For the complete recentered kernel,
sampled M0 yields
\(C_{f,g}|p|\mathfrak M^2(a^5/b_a^2)R\).
Under RG17 and AN11 the sharper estimate is
\[
|\mathfrak R_{a,I}^{\rm M}(\mathbb H_{\rm rec}^\epsilon)|
\le C_{f,g}|p|a^{2\Delta-1}R^{1-4\Delta}.
\tag{RG28}
\]
Each fixed center term and the complete remainder have
their additional \(R^{-2k}\) or \(R^{-2N}\) factor.

An arbitrary even-record correction need not have the
pair-midpoint tensor inversion character. Accordingly RG28
first concerns the complete displayed recentered kernel.
The literal common-center shell with \(F_R^\epsilon(u-c)\)
can always be estimated directly by the same proof with
\(A_R=C|p|R\): it has one extra \(R\), and still vanishes
at every fixed radius in either regime. For a correction
with the actual even rank-two inversion character on its
component grids, such as Section 6's example, SK24's
recentring applies and RG28 is the sharper literal-shell
bound. No absent symmetry is assigned to a general seed.

All comparisons retain
\(\lim_{R\to\infty}\limsup_{a\to0}\).
There is no simultaneous \(R(a)\) argument.

## 6. A scalar improvement using only original NN bonds

Take the actual cubic scalar local energy
\[
B_x=\frac16\sum_{k=1}^3
 \bigl(\sigma_x\sigma_{x+e_k}
               +\sigma_{x-e_k}\sigma_x\bigr).
\tag{RG29}
\]
It is bounded, spin-even and supported on a fixed local
star, and transforms as a scalar under signed permutations.
On the actual diagonal and plaquette grids set
\[
\begin{split}
I_{ii,a}(ax)
 &=B_{x+e_i}-2B_x+B_{x-e_i}
 -\frac13\sum_k(B_{x+e_k}-2B_x+B_{x-e_k}),\\
I_{ij,a}(a(x+(e_i+e_j)/2))
 &=B_{x+e_i+e_j}-B_{x+e_i}-B_{x+e_j}+B_x,
 \qquad i<j .
\end{split}
\tag{RG30}
\]
The diagonal trace vanishes at each vertex, and all stencils
satisfy RG4. Reversing one coordinate permutes plaquette
corners and gives the appropriate off-diagonal sign.
Full inversion about a legal pair midpoint preserves the
rank-two sign; coordinate permutations exchange components.
This is the tracefree scalar Hessian improvement on the
original grids. Its divergence/trace completion has not
been identified with a canonical conserved improvement;
RG24--RG28 needs no such identification.

For real compact \(H\), RG10 gives \(I_a(H)=\sum_xh_xB_x\)
with \(\sum_xh_x=0\). Regroup the original NN bonds:
\[
I_a(H)=\sum_{e=\{x,x+e_k\}}k_e\tau_e,\qquad
k_{\{x,x+e_k\}}=\frac{h_x+h_{x+e_k}}6,\qquad
\sum_e k_e=0 .
\tag{RG31}
\]
No new bond is introduced. At fixed mesh the coefficients
have finite support,
\(\max_e|k_e|\le Ca^2A_R/R^2\), and
\(\sum_e|k_e|\le Ca^{-1}RA_R\).
For real \(s\) with
\(|s|\max_e|k_e|\le\beta/2\),
\(K_e(s)=\beta+sk_e\) is ferromagnetic. Its free state
is the bounded finite RN perturbation of BW2. Since
\(\mu I_a(H)=0\),
\[
\left.\frac{d}{ds}\mu_{K(s)}(F)\right|_{s=0}
=\operatorname{Cov}_\mu(I_a(H),F)=\mu[I_a(H)F].
\tag{RG32}
\]
This is an exact NN metric interpretation of the example.
Complex coefficients follow algebraically by linearity;
no complex positive Gibbs law is claimed. RG32 does not
assert a uniform critical bound along a finite metric path.

Fixed microscopic smoothing of the actual tensor gives
another explicit application. Let \(A(z)\) have fixed
finite support, \(\sum_zA(z)=1\), \(\sum_zzA(z)=0\),
and use the same averaging stencil for all components.
Then on their own actual grids,
\[
\widetilde Q_s^{\,A}(x)=\sum_zA(z)\widetilde Q_s(x+z),
\qquad
\widetilde Q_s^{\,A}-\widetilde Q_s
=\sum_z[A(z)-{\bf1}_{\{z=0\}}]\widetilde Q_s(x+z).
\tag{RG33}
\]
This is precisely in the proved class. In particular the
symmetric average \(A(\pm e_k)=1/6\) changes GT27 by zero
in its mesh-first inner limsup under either vanishing
regime. Cubic-symmetric \(A\) preserves tensor symmetries.
Fixed microscopic smoothing cannot itself repair GT27.

## 7. Failure boundary and remaining estimate

The theorem concerns actual local observables and original
OS pairings. Its exact boundaries are:

* A bounded fixed local second-difference improvement may
  alter ordinary contact data while its separated full OS
  norm vanishes under the stated target-compatible premise.
  It therefore cannot cancel a retained GT27 contribution.
* Both RG4 conditions are necessary for the displayed
  proof. Keeping only the zeroth moment gives a coefficient
  budget \(Ca^{-2}R^2A_R\) and sampled-M0 bound
  \(C\mathfrak M(a^4/b_a^2)R^2A_R\).
  Its target mesh factor \(a^{2\Delta-2}\) does not vanish.
  No first-difference theorem has been inferred.
* Multiplication by \(Z_a\) multiplies RG16 by \(|Z_a|\).
  The comparison still vanishes when
  \(|Z_a|a^5/b_a^2\to0\); otherwise this estimate decides
  nothing. The target reciprocal threshold is
  \(b_a^2/a^5=c^2a^{1-2\Delta}\).
  This is the boundary of the proved budget, not a
  necessary rate for a successful actual renormalization.
  A divided derivative \(a^{-2}\Delta_{\rm lat}\) is
  not a bounded raw stencil.
* Growing supports, unbounded Walsh constants, adaptive
  stencils, random deleted graphs and nonlocal virial
  tails are not covered. The fixed collar and constant
  in RG8 are indispensable.
* Zeroth-order mixing with another tensor, the common
  finite nonzero Ward amplitude and scalar trace/Weyl
  response remain open. A new signed bound on the actual
  response vector GT14/GT28 is still needed.

Three alternative lines were inspected before selecting
this proof. Further coefficient compression cannot remove
the collective-mode gap illustrated by GT29. A positive
normal gap with the old cubic-tail/Dirichlet estimate still
has the half mesh loss; AN Section 7 records that interface
obstruction. BW's antisymmetric NN directions and CF's
signed occupation/joint-cut identity describe the same
response without controlling its collective cancellation.
None was counted as new progress or rechecked numerically.

The original joint target remains open: fixed existential
\(c,\Delta\), all real meshes without extraction, every
Schwartz mixed moment, nonzero non-Gaussianity, the complete
scalar OS/clustering statement, smooth separated kernels,
normalized two-point function and all finite-admissible
Möbius transformations, including SCT.

## 8. Source, actual read and collaboration record

The guide, current ENTRY, input/problem.md and input/README.md
were read completely at the fixed baseline. The first
combined output clipped part of ENTRY's ninth-batch record;
LF200--239 was completely read to recover it, with
LF240--310 also separately displayed. No AGENTS2 or other
unit's file was read or modified.

The following are actual fresh scopes. A partial operative
read does not represent a new complete historical audit.

| Input | Exact baseline blob | Fresh scope and use |
|---|---|---|
| ENTRY.md | e7e8437f98526f76880c5cb1d008f9e3f08bbb8f | All 429 LF, including recovered display; complete target and authority |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | All 18 LF; exact model and joint quantifiers |
| input/README.md | 900acd4fa53f3bb5ce4c5524a1c43387a612e159 | All 23 LF; provenance and read-only peer status |
| Repository guide | 0f0b092d419aeb62b1cccce22a8c66929b38e05a | Complete root-supplied batch14-remote-repository-guide.md |
| gram-stress-response.md | 83a6ad842895e50aa3177008988a791f42a38f09 | All 737 LF through continuous LF1--255, 256--510, 511--end; actual matrix, sampled MMS, complete kernel and GT27 |
| gram-stress-response-review.md | aaac12113c6867fe16cc714a7ad9d6b58502aa68 | All 325 LF; reuse the complete review at its exact mathematical freeze, no new independent vote |
| sct-annulus-response.md | ae92dbb0c8db014ba6f5d4a268658d9a80ed0b7a | LF1--690 continuously; AN5--9 crossing proof, actual Gram/source norm, full natural/family criterion; only beginning of the historical gap example |
| sct-kernel-response.md | ab6a66483a2f77c5729476148818ce14c04bb6f7 | LF302--380 and 454--595; all cap endpoints, full profile/remainder and derivative proof |
| sct-center-response.md | 1f62e80942d1aa390be51797cbea3ba7d2fedac7 | LF85--310 continuously; actual grids, inversion, corrected stencil, all-order profile bounds and complete remainder |
| bond-ward-response.md | cab446978ca44a1c0847ac9bed13b1a425efb013 | LF1--235; actual NN RN law and Hessian context; BW2 used in RG32 |
| diagonal-os-response.md | fc15d04a61a85a048f4346d6f7bac748339fa43f | LF230--end; DO24/25 and contact/OS distinction, context only |
| current-fusion-response.md | bd902462ce68d91e63f4829f3084a753d159d99c | LF1--265; occupation/joint-cut boundary, no new current estimate adopted |
| shear-spectral-boundary.md | dc840b8bb5332418f015b2573583691568e6ebe9 | LF1--220; cubic-tail/OS context only, no new spectral fact adopted |

The fresh external source is H. Duminil-Copin and R. Panis,
*New lower bounds for the (near) critical Ising and phi-four
models' two-point functions*,
[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
10 January 2025. The web display covered HTML LF0--157
and the beginning of LF158. Adopted scope is only LF33--65:
model/free prescription (1.1)--(1.3), infinity norm,
MMS axis monotonicity/comparisons in footnote 1, and
critical IR (1.6). The later gradient and lower-bound
theorems were not imported. No full-paper read or fresh
read of the original MMS/IR paper is claimed.
GT8's sampled-radius proof is reused with all its premises.

Root assigned GT27 without a derivation. This branch
independently proposed the two-difference OS estimate,
reported it, and received a scope request to finish the
fixed-local result with all caps/source quantifiers.
Root supplied no proof step. Reviewer /root/variance_loss read the
entire initial 694-line freeze 8e8dec274ad3db5bcb334eafc00994bab2abda55,
then checked the sole exact correction against the entire revised object.
The initial freeze required a cap-argument notation correction in Section 5:
GT18's norm must explicitly be evaluated at the already capped kernel.
The corrected 707-line freeze 1b887dcc98f542b0f9b0fd4e0d09ce39cb944a88
supplied its full squared norm and fixed-parameter convention. It received
PASS in the complete nonauthor review, blob
22520625bf8344f3e05656e9d580ba55764b7386, 23,444 bytes /494 LF /0 CR.
The initial request is not retrospectively labeled an unqualified PASS.
The author read every review line in LF1--250 and 251--494 before this
status/provenance update. Sections 0--7 are unchanged from the corrected
mathematical freeze; both prior freeze files remain available.
The author readback is not another independent review.

One navigation command used a nonexistent third-normal
filename glob; subsequent discovery used actual shear
filenames. The initial add-file patch was rejected because
one added line lacked the patch prefix; no file was written,
and the complete patch was safely resubmitted. Neither
failure supplied mathematical evidence. No simulation,
enumeration, old checker, peer change, navigation update,
commit or forum action was performed by this branch.
