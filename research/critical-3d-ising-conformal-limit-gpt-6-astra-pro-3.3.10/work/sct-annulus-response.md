# The source side of the SCT annulus: two crossing connections and the stress visible to physical probes

Ising 3.3.10, batch 12, 2026-10-11 UTC.  
Author: `/root/sct_annulus`. Read baseline:
`36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`; owned tree:
`de848278a1a98f5dda24da0a2584a984185d0542`.  
Status: AN1--AN31 passed the complete
[independent full review](sct-annulus-response-review.md) by
`/root/frontier_transfer`. The author read the full review;
that author readback is not a second independent review.

This note makes a new use of the positive physical gap between each
actual SCT cap and the external fields. The previous SK estimate
bounded the source product by its ordinary fourth moment. The actual
stress has zero mean, so the product's vacuum component can first be
removed exactly. In the source side's original OS space, every
remaining even response must make **two connections across the
reflection plane**. This gives a bound by a reflected *two-point*
field pairing, with the same frequency-independent constant needed
by the SK source-coordinate Fourier construction.

Consequently, when the full-small-mesh pure-power M0 premise supplies
the already proved pointwise spin bound, the complete physical SK22
response improves from

\[
C|p|a^{-1/2}R^{1/2}
\quad\hbox{to}\quad
C|p|a^{-1/2}R^{1/2-2\Delta}.
\]

The radius power is now strictly negative throughout the target
interval. The negative mesh power remains. No simultaneous choice
of radius is used to turn this estimate into an iterated-limit claim.

The same two-connection mechanism works for every fixed even field
polynomial and for an even characteristic source summed *before*
pairing with the unknown stress. It closes a conditional interface:
a mesh-first, linear-in-radius OS bound for the actual SCT stress
implies its signed shell condition at rate \(R^{1-2\Delta}\).
For a two-field insertion, only the projection of that stress onto
the finite space of actual central quadratic probes needs this
bound. This projection has an exact expression using an original
four-spin reflected Gram matrix and its Moore--Penrose inverse.
The projected-stress bound itself is not proved here.

## 1. Exact objects and the two distinct scales

The law is exactly the prescribed critical free NN Ising state
\(\mu=\mu_{\beta_c}^{\mathrm f}\). Put \(\beta=\beta_c\),
\(G(x,y)=\mu(\sigma_x\sigma_y)\), and retain

\[
\Phi_a(h)=b_a\sum_x h(ax)\sigma_x,
\qquad b_a\in\mathbb R\setminus\{0\}.
\tag{AN1}
\]

Until a pointwise decay premise is expressly introduced, the mesh
set \(\mathcal A\) is arbitrary and may be sparse. M0 is the
single nonnegative nonzero bump second-moment premise of SK2--SK3,
not a conclusion of this note. The arbitrary-bump transfer M18
is used only on sufficiently small original meshes.

All tensors and grids are exactly SK4--SK5. Thus

\[
T_a^0(H)=\sum_{i\le j}\nu_{ij}
 \sum_{u\in\Gamma_{ij}^a}H_{ij}(u)\widetilde Q_{ij}(u),
\qquad \nu_{ii}=1,\quad\nu_{ij}=2\ (i<j),
\qquad \mu T_a^0(H)=0.
\tag{AN2}
\]

Here \(H\) is symmetric and pointwise tracefree. Its diagonal
trace is taken at one vertex; its off-diagonal entries remain at
their own actual plaquette centers. There is no factor \(a^3\).
The last equality follows from original cubic symmetry and holds
also for complex coefficients. No scalar trace theorem is used.

For a legal coordinate site or bond reflection \(\theta\), choose
one strict half-space as the source side. Its original OS norm is

\[
 (A,B)_\theta=\mu[(\theta\overline A)B],\qquad
 \|A\|_\theta^2=(A,A)_\theta.
\tag{AN3}
\]

Its completion and the quotient by null vectors are understood.
All source spin endpoints lie in the strict source side. If a
stress lies in the opposite side, its complete reflected observable
\(U=\theta T_a^0(H)\) belongs to this source-side OS space;
\((U,A)_\theta=\mu[\overline{T_a^0(H)}A]\).
Conjugating the coefficient where necessary gives the same absolute
response estimate for complex profiles. Actual tensor component
signs are included in \(\theta T\).

Fix a nonnegative compact smooth envelope \(\rho\), supported on
the source side, and define two different original-state numbers:

\[
\begin{split}
V_a(\rho)&=b_a^2\sum_{x,y}\rho(ax)\rho(ay)G(x,y),\\
C_{a,\theta}(\rho)&=b_a^2\sum_{x,y}
             \rho(ax)\rho(ay)G(\theta x,y).
\end{split}
\qquad 0\le C_{a,\theta}(\rho)\le V_a(\rho).
\tag{AN4}
\]

The last inequality is ordinary covariance Cauchy--Schwarz and
reflection invariance. M0 bounds \(V_a(\rho)\) on the same small
meshes. It does not by itself, on an arbitrary sparse mesh set,
give a radius decay rate for \(C_{a,\theta}\).

## 2. Finite allocation forces two cross-plane connections

We spell out the covariance input, including collisions. In a
finite zero-field Ising graph with nonnegative couplings, for two
even labeled lists \(\mathbf x=(x_1,\ldots,x_m)\) and
\(\mathbf y=(y_1,\ldots,y_n)\), the finite MI17 allocation formula
and its failure event give

\[
\begin{split}
0\le\operatorname{Cov}(\sigma_{\mathbf x},\sigma_{\mathbf y})
\le \sum_{i=1}^m\sum_{j=1}^n G(x_i,y_j)
 \mu\left[\prod_{k\ne i}\sigma_{x_k}
          \prod_{l\ne j}\sigma_{y_l}\right].
\end{split}
\tag{AN5}
\]

To reconstruct this use, let \(A,B\) be the two parity sets and
write the covariance as the nonnegative sum over two currents
with sources \((A\triangle B,\varnothing)\), restricted to
failure of the condition that each total-current component meet
\(B\) evenly. Such a failed component meets both \(A\) and
\(B\) oddly. It therefore contains a connection between one
label of each list. Union bound that connection, then switch
its two endpoints as in M11. This gives AN5 first over the parity
sets and then over the full lists. A coincident endpoint uses the
length-zero connection and \(G(x,x)=1\). Removing one occurrence
from a list toggles precisely that endpoint's parity. Thus repeated
labels do not change the argument; no partition function with
nonempty sources is divided out.

After this first crossing, each residual labeled list has odd
length. Every pairing of all its remaining labels must therefore
contain at least one more cross-list pair. Apply the finite pairing
inequality M13 and choose one such second pair in a deterministic
order. This is the second crossing. It does not require an estimate
on a high connected cumulant.

For two families of field sources with absolute values bounded by
\(\rho\), smear the first list on the reflected side and the
second on the source side. Each selected cross pair costs
\(C_{a,\theta}(\rho)\). Every remaining pair costs at most
\(V_a(\rho)\): internal pairs use reflection invariance and
cross pairs use AN4. The number of residual pairings after the
first selected pair is \((m+n-3)!!\). Consequently

\[
\left|\operatorname{Cov}\left(
 \prod_{i=1}^m\Phi_a(h_i)\circ\theta,
 \prod_{j=1}^n\Phi_a(k_j)\right)\right|
\le mn(m+n-3)!!\,C_{a,\theta}(\rho)^2
 V_a(\rho)^{(m+n-4)/2}
\tag{AN6}
\]

for even \(m,n\ge2\). Conjugates of the reflected sources are
allowed. The proof takes absolute source coefficients only after
the exact covariance has been formed; it does not subtract two
upper bounds on moments. Each residual pairing chooses a second
crossing but is counted once in this upper estimate. The constant
is intentionally nonoptimal.

The finite graph argument passes first to the specified free
infinite-volume state for finite spin lists. At each fixed mesh the
compact source sums are finite. This does not require convergence
of an infinite random-current event. In particular AN6 implies,
for even \(n\ge2\), \(A=\prod_{i=1}^n\Phi_a(h_i)\),

\[
\boxed{
 \|A-\mu A\|_\theta
 \le n\sqrt{(2n-3)!!}\,
 C_{a,\theta}(\rho)V_a(\rho)^{(n-2)/2},
 \qquad |h_i|\le\rho .}
\tag{AN7}
\]

For two fields a sharper constant is available. M13 with four
labels, after subtracting the exact internal pairing, and the
nonnegative covariance above give the ordinary two-cross-pair
bound SU8. It yields

\[
\boxed{
 \|\Phi_a(h)\Phi_a(j)-\mu[\Phi_a(h)\Phi_a(j)]\|_\theta
 \le\sqrt2\,C_{a,\theta}(\rho),
 \qquad |h|,|j|\le\rho .}
\tag{AN8}
\]

These estimates concern centered physical products. They are not
Wick ordering under a Gaussian law, and make no Gaussian claim.
In particular the vacuum term \(|\mu A|^2\) in the uncentered
OS norm has been removed exactly, rather than bounded as a
long-distance connected contribution.

### An even characteristic source can be summed on the source side

For real \(f\) with \(|f|\le\rho\), and fixed real \(t\), AN7
can be summed in the original OS space before inserting any stress:

\[
\boxed{
 \|\cos(t\Phi_a(f))-\mu\cos(t\Phi_a(f))\|_\theta
 \le 2t^2 e^{t^2V_a(\rho)}C_{a,\theta}(\rho).}
\tag{AN9}
\]

Indeed the \(2m\)-th term of the centered cosine series has norm
at most
\[
\frac{|t|^{2m}}{(2m)!}\,
 2m\sqrt{(4m-3)!!}\,C_{a,\theta}(\rho)V_a(\rho)^{m-1}.
\]
The elementary inequality
\(\sqrt{(4m-1)!!}\le2^m(2m-1)!!\) follows by induction:
the ratio of consecutive squares of the left-to-right double
factorial ratio is
\((4m+3)(4m+1)/(2m+1)^2<4\).
Thus the series is at most
\(2C_{a,\theta}t^2e^{t^2V_a}\), since
\((2m)!=2^m m!(2m-1)!!\).
At fixed mesh the spin sum is bounded on every configuration, so
its Taylor series also converges uniformly to the actual cosine.
The OS limit equals that function, using
\(\|B\|_\theta\le\|B\|_2\). This identifies, rather than merely
formally sums, the displayed source vector. The formula includes
\(V_a=0\) by AN4.

A joint characteristic source is handled by putting
\(f=\sum_jt_jf_j\) and choosing one common envelope on each
compact parameter set. Since \(T_a^0(H)\) is spin-even,
\(\mu[T_a^0(H)\sin\Phi_a(f)]=0\) exactly. Hence AN9 controls
the entire characteristic response after its vacuum part is
removed. No series of unknown stress moments is being summed.

## 3. What the actual reflected source propagator pays at distance R

The optional decay hypothesis used from this section onward is

\[
G(x,y)\le C_G(1+\|x-y\|_\infty)^{-2\Delta},
\qquad b_a=c_\Phi a^{3-\Delta},\qquad \tfrac12<\Delta<1.
\tag{AN10}
\]

It can be assumed as a separate original-model premise on a
specified mesh set. Alternatively, the already proved Theorem 4.1
of `bubble-from-spin-normalization.md` supplies AN10 when M0 and
the displayed pure power hold on **every sufficiently small real
mesh**: positivity gives a susceptibility bound at radius \(1/a\),
the availability of every small mesh gives that bound at every
large radius, and MMS converts it to the pointwise estimate.
That proof was read in full through Theorem 4.1 here. The primary
MMS and real-space IR scope was checked anew as recorded below.
No sparse-mesh interpolation is inserted.

Let \(\rho\) be supported in \(B(c,r_*)\), \(r_*\ge1\). Use
exactly the six coefficient caps and the planes from SK Section 3,
with \(R\ge64r_*\), \(a\le\min(1/2,R/100)\). Each plane
is a legal site plane within \(a/2\) of signed coordinate
\(c_j+R/12\). Every source lies on its inner side, and every
complete cap stress endpoint lies on its outer side. In particular,
for \(x,y\) in the source support,
\(a\|\theta_\gamma x-y\|_\infty\ge c_0R\), with a fixed
positive \(c_0\) independent of \(a,R,c\).

There are \(O(a^{-3})\) source sites. AN10 therefore gives

\[
\boxed{
 C_{a,\theta_\gamma}(\rho)
 \le C_{\rho,G,c_\Phi}R^{-2\Delta}
 \quad\hbox{for each of the six actual planes}.}
\tag{AN11}
\]

The powers cancel explicitly as
\(b_a^2a^{-6}(a/R)^{2\Delta}=c_\Phi^2R^{-2\Delta}\).
There is no differentiation of a microscopic spin correlation,
nor any assumption about a continuum two-point function.

For any actual tracefree stress \(S_a=T_a^0(H)\) separated from
these central sources by one of the planes, AN2, OS
Cauchy--Schwarz and AN7--AN9 imply

\[
\begin{split}
|\mu[S_a\prod_{i=1}^n\Phi_a(h_i)]|
 &\le c_n C_{a,\theta}(\rho)V_a(\rho)^{(n-2)/2}
                         \|\theta S_a\|_\theta,
 \quad n\ge2\text{ even},\\
|\mu[S_a e^{it\Phi_a(f)}]|
 &\le2t^2e^{t^2V_a(\rho)}C_{a,\theta}(\rho)
                         \|\theta S_a\|_\theta.
\end{split}
\tag{AN12}
\]

Here \(c_n=n\sqrt{(2n-3)!!}\), with \(c_2=\sqrt2\) allowed.
Each odd polynomial response is exactly zero. M0 pays \(V_a\);
AN11 supplies \(R^{-2\Delta}\) under its separate assumptions.
Apply this in each cap's own OS space and sum six scalar bounds.
Using the existing DO24 stress bound on the original SCT cap,
\(\|\theta S_a^\gamma\|_\theta\le C|p|a^{-1/2}R^{3/2}\),
gives the new common-profile estimate

\[
|\mu[T_a^0(F_R^\epsilon(\cdot-c))\mathcal P(\Phi_a)]|
\le C_{\mathcal P,\rho,M0}|p|a^{-1/2}R^{3/2-2\Delta},
\qquad \epsilon=0\text{ or }a,
\tag{AN13}
\]

for every fixed even field monomial and every fixed characteristic
source. This bound does not use the two-external-spin inversion,
so it applies at any fixed degree. Its mesh factor still diverges.

## 4. The complete nonseparable SK response gains the same propagator

Use exactly the source cube, smooth cutoff \(\rho\), Fourier modes
\(e_k\), and source-dependent tensor \(\mathbb H(u;y,z)\) of SK
Sections 2--3. We may choose \(0\le\rho\le1\), equal to one
on both source projections. The exact finite-mesh identity is

\[
\mathfrak R_a^{\rm M}(\mathbb H)
 =\sum_{k,l}\mu[T_a^0(\mathbb H_{kl})
                   \Phi_a(\rho e_k)\Phi_a(\rho e_l)].
\tag{AN14}
\]

Every Fourier coefficient remains pointwise tracefree. Therefore
each summand may subtract its exact scalar product mean, and AN8
gives uniformly in both frequencies

\[
\left|\mu[T_a^0(\mathbb H_{kl})
                   \Phi_a(\rho e_k)\Phi_a(\rho e_l)]\right|
\le\sqrt2\,C_{a,\theta}(\rho)
                  \|\theta T_a^0(\mathbb H_{kl})\|_\theta.
\tag{AN15}
\]

The equality \(|\rho e_k|=\rho\) is essential. No derivative
frequency cost is placed in this source-side norm, and no
absolute sum over microscopic external spin pairs is taken.
Fourier Cauchy--Schwarz in six dimensions, with source Sobolev
order four as in SK13--SK14, then gives

\[
\boxed{
|\mathfrak R_a^{\rm M}(\mathbb H)|
\le C\sum_\gamma
 C_{a,\theta_\gamma}(\rho)
                   \mathcal J_{a,4}(\mathbb H^\gamma).}
\tag{AN16}
\]

Here \(\mathbb H^\gamma\) is the coefficient cap on each actual
component grid. All its diagonal entries use the same cap at the
same vertex. Each application of DO24 has the complete spin
endpoints in the correct strict half-space; no sum of vectors
from different OS spaces has been formed.

If source derivatives through order four have coefficient size
\(A_R\) and spatial gradient size \(A_R/R\), SK17's elementary
Dirichlet count and AN11 give

\[
|\mathfrak R_a^{\rm M}(\mathbb H)|
\le C a^{-1/2}R^{1/2-2\Delta}A_R.
\tag{AN17}
\]

Insert the **complete** actual profiles of SK22, with their
proved coefficient bounds SK25. This proves

\[
\boxed{\begin{split}
|\mathfrak R_a^{\rm M}(\mathbb H_{\rm rec}^\epsilon)|
 &\le C|p|a^{-1/2}R^{1/2-2\Delta},\\
|\mathfrak R_a^{\rm M}(\mathbb H_k^\epsilon)|
 &\le C_k|p|a^{-1/2}R^{1/2-2k-2\Delta},\\
|\mathfrak R_a^{\rm M}(\mathbb H_{{\rm rem},N}^\epsilon)|
 &\le C_N|p|a^{-1/2}R^{1/2-2N-2\Delta}.
\end{split}}
\tag{AN18}
\]

These are bounds for the whole normalized physical responses.
SK24 identifies the first one with the literal common-center SCT
two-field shell. The midpoint parity classes, ordered source
pairs, and complete Taylor remainder remain unchanged.

In the first kernel, the two profiles SK30 are still both present:
the cutoff similarity strain and the cutoff-displacement strain
\(\mathcal E^\epsilon(((d\cdot\nabla)\chi_R)K_p)\).
Each separately satisfies

\[
|\mathfrak R_a^{\rm M}(\mathbb H_{\rm sim}^\epsilon)|
+|\mathfrak R_a^{\rm M}(\mathbb H_{\rm shift}^\epsilon)|
\le C|p|a^{-1/2}R^{1/2-2\Delta}.
\tag{AN19}
\]

The exact translation identity SK31 and its source derivatives
have not been altered. AN18--AN19 do not declare either annular
piece to be algebraically zero. The already paid SK27--SK29
Wick and corrected-stencil interfaces are not re-proved here.
Under \(a^5/b_a^2\to0\), their fixed-radius comparisons still
allow the respective connected channel to be used; this note's
new estimate is obtained for the physical response first.

## 5. A finite four-point Gram formula for the stress seen by two fields

Fix one cap, its plane, and the source set
\(I_a=\{x:\rho(ax)\ne0\}\). It is finite. For unordered
distinct pairs \(e=\{u,v\}\subset I_a\), put

\[
E_e=\sigma_u\sigma_v-G(u,v),\qquad
\mathsf G_{ef}=(E_e,E_f)_\theta
 =\operatorname{Cov}_\mu(\sigma_{\theta u}\sigma_{\theta v},
                          \sigma_{u'}\sigma_{v'}).
\tag{AN20}
\]

Here \(f=\{u',v'\}\); \(\mathsf G\) is a real positive
semidefinite matrix by original RP. It is not an independent-spin
Gram matrix and is not replaced by its diagonal. Diagonal pairs
\(u=v\) contribute the zero centered observable and are omitted.
Let \(\mathcal V_{a,\theta}^{(2)}\) be the finite-dimensional span
of the classes \([E_e]\), and \(P_{a,\theta}^{(2)}\) its OS
orthogonal projection. Every centered two-field product with
sources bounded by \(\rho\) belongs to this subspace.

For an actual opposite-side stress \(S=T_a^0(H)\), let
\(U=\theta S\), and define

\[
r_e=(E_e,U)_\theta=\mu[S E_e]=\mu[S\sigma_u\sigma_v],
\qquad
\boxed{\quad
\|P_{a,\theta}^{(2)}U\|_\theta^2
 =r^*\mathsf G^+r
 =\lim_{\eta\downarrow0}r^*(\mathsf G+\eta I)^{-1}r.
\quad}
\tag{AN21}
\]

The formula remains valid when \(\mathsf G\) is singular or the
source set has fewer than two vertices, with the empty expression
zero. To prove it, if \(z\in\ker\mathsf G\), then
\(\sum_ez_eE_e\) is an OS null vector. Cauchy--Schwarz forces
\(z^*r=0\), so \(r\in\operatorname{Ran}\mathsf G\).
The coordinates of the projection may be taken to be
\(\mathsf G^+r\), giving the first equality by substitution.
The last equality follows in the finite spectral decomposition
of \(\mathsf G\); there is no inverse on its null space.

Equivalently the squared norm in AN21 is the least \(B\ge0\)
for which

\[
\begin{pmatrix}\mathsf G&r\\r^*&B\end{pmatrix}\succeq0,
\qquad
\|P_{a,\theta}^{(2)}U\|_\theta
 =\sup_{z^*\mathsf Gz\le1}|z^*r|.
\tag{AN22}
\]

These are statements about actual original two- and four-spin
moments and the actual stress response vector. In particular they
make a quantitative target concrete without positing a continuum
stress state. Since the source is in this subspace, AN8 improves
the stress side of AN15 to

\[
\boxed{
|\mu[S\Phi_a(h)\Phi_a(j)]|
 \le\sqrt2 C_{a,\theta}(\rho)
             \|P_{a,\theta}^{(2)}\theta S\|_\theta.}
\tag{AN23}
\]

Only the projected stress appears. Its norm is at most the full
stress OS norm; there is no reverse bound in general. No claim
that the inequality is strict for this actual Ising stress is
needed. The point is that fluctuations orthogonal to the central
quadratic space play no role in any two-field response.

For a nonseparable source profile in one cap, define the completely
explicit vector-valued source Sobolev quantity

\[
\mathcal N_{a,4}^{(2),\gamma}(\mathbb H)^2
 =\sum_{|\alpha|\le4}\int_{Q^2}
 \left\|P_{a,\theta_\gamma}^{(2)}
       \theta_\gamma T_a^0(\partial_Y^\alpha\mathbb H(\cdot;Y))
 \right\|_{\theta_\gamma}^2\,dY.
\tag{AN24}
\]

The projection, source set and plane are fixed while \(Y=(y,z)\)
is differentiated. At each mesh only finitely many stress
coordinates occur; thus this is a finite-dimensional smooth
OS-vector-valued function. Parseval and the same six-dimensional
Fourier Cauchy--Schwarz as SK14 give

\[
\begin{split}
|\mathfrak R_a^{\rm M}(\mathbb H)|
 &\le C\sum_\gamma C_{a,\theta_\gamma}(\rho)
                 \mathcal N_{a,4}^{(2),\gamma}(\mathbb H^\gamma),\\
\mathcal N_{a,4}^{(2),\gamma}(\mathbb H^\gamma)
 &\le C_\beta\mathcal J_{a,4}(\mathbb H^\gamma).
\end{split}
\tag{AN25}
\]

The second line is only the existing DO24 upper bound plus
projection contraction. The first line does not require that
upper bound: an independent estimate of the finite Gram expression
AN21 can be inserted directly. Coefficientwise absolute source-pair
counts such as SR27 do not occur.

## 6. Natural-order sufficient conditions and exactly what they buy

The following conditions are **unproved additional estimates** on
the original stress. The conclusions follow from the estimates
already proved above, with the original mesh-first order.

First take the literal SCT cap
\(S_{a,R}^\gamma=T_a^0((F_R^\epsilon(\cdot-c))^\gamma)\),
with the exact corrected or continuous profile. Suppose

\[
\limsup_{\substack{a\downarrow0\\a\in\mathcal A}}
 \sum_\gamma\|\theta_\gamma S_{a,R}^\gamma\|_{\theta_\gamma}
 \le C|p|R
\quad\hbox{for every sufficiently large fixed }R.
\tag{AN26}
\]

Assume also the M0 and AN10 premises used for AN11. For every
fixed field monomial and every fixed characteristic source in the
common central ball, AN12 now proves

\[
\limsup_{a\downarrow0}
 |\mu[T_a^0(F_R^\epsilon(\cdot-c))\mathcal P(\Phi_a)]|
 \le C_{\mathcal P}|p|R^{1-2\Delta}
 \longrightarrow0\qquad(R\to\infty).
\tag{AN27}
\]

Odd monomials are identically zero; the characteristic statement
uses its exact spin-even cosine part. The right side tends to zero
throughout \(\Delta>1/2\). No convergence of an individual
fusion block, Taylor coefficient, or intermediate stress law is
required. A common finite multiplier \(Z_T\) would merely
multiply the estimate; no nonzero value or existence of that
multiplier is being supplied.

For fixed polynomial degree this condition may be weakened further.
Let \(P_{a,\theta}^{(\le n,\mathrm{even})}\) project onto the
span of centered, spin-even monomials on \(I_a\) of degree at
most \(n\). If instead of AN26 one has, separately at each fixed
even \(n\),

\[
\limsup_{a\downarrow0}\sum_\gamma
 \|P_{a,\theta_\gamma}^{(\le n,\mathrm{even})}
        \theta_\gamma S_{a,R}^\gamma\|_{\theta_\gamma}
 \le C_n|p|R,
\tag{AN28}
\]

then AN27 holds for all field monomials of degree at most \(n\).
These projections are finite dimensional at every mesh. For
\(n=2\) they are exactly the four-point Gram construction above.
A bound for degree two alone is not a bound for a generic
four-field source. The characteristic conclusion follows from
AN26; no unproved uniform-in-degree version of AN28 is inferred.

There is also a direct condition on the complete source-dependent
recentered SK22 tensor, with its six coefficient caps. If for some
\(\kappa<2\Delta\),

\[
\limsup_{a\downarrow0}\sum_\gamma
 \mathcal N_{a,4}^{(2),\gamma}
       ((\mathbb H_{\rm rec}^\epsilon)^\gamma)
 \le C_{f,g}|p|R^\kappa,
\tag{AN29}
\]

then AN25 and SK24 give the actual two-field signed SCT shell
condition directly, with upper bound
\(C_{f,g}|p|R^{\kappa-2\Delta}\). In particular **linear radius
growth**, \(\kappa=1\), suffices in the entire target interval.
This condition keeps the complete recentered profile, so it has
no separately unpaid fixed-order Taylor tail. Both the similarity
and the cutoff-shift contribution remain inside it.

The consequences of AN26, and of AN28 at fixed \(n\), are uniform
on compact smooth source families with one fixed support ball and
bounded coefficients, provided the source-independent stress bound
uses that common ball and, for AN28, the same finite central
monomial spaces. Choose one common \(\rho\) and use M18 for its
variance. AN29 as stated is instead a fixed-\((f,g)\) assumption.
To obtain its source-family version for a compact family
\(\mathcal K\), one must separately assume the uniform bound

\[
\limsup_{a\downarrow0}\sup_{(f,g)\in\mathcal K}
 \sum_\gamma\mathcal N_{a,4}^{(2),\gamma}
       ((\mathbb H_{{\rm rec},f,g}^\epsilon)^\gamma)
 \le C_{\mathcal K}|p|R^\kappa,
 \qquad \kappa<2\Delta,
\]

with the same constant, exponent and lower radius threshold for
the whole family. This order of the supremum and mesh limsup is
part of the extra assumption. It then gives the uniform signed
shell bound \(C_{\mathcal K}|p|R^{\kappa-2\Delta}\). A fixed safe
finite SCT source tube can be used as such a family when this
uniform hypothesis has been proved; a common source envelope or
M18 alone does not prove the projected stress hypothesis. These
implications pay only the shell part of a future Ward argument.
The compact Ward identity, trace/source matching, common nonzero
amplitude, and full original scaling limit remain separate
obligations.

## 7. Why the new radius decay does not secretly pay the mesh gap

Combining AN11 with only DO24 gives AN18, whose factor at fixed
\(R\) is still \(a^{-1/2}\). The following exact positive-kernel
calculation shows why a positive normal gap and the already known
cubic normal-tail input alone cannot yield a better mesh power.
It is an interface example, not an Ising countermodel.

Set

\[
c_j=(j+1)^{-3}
 =\frac12\int_0^1\lambda^j(-\log\lambda)^2\,d\lambda,
\quad j\ge0,
\qquad
C(z)=\mathbf1_{\{z_1=z_2=0\}}c_{|z_3|}.
\tag{AN30}
\]

The integral is obtained by the substitution \(s=-\log\lambda\)
and two integrations by parts. Each \(\lambda^{|j|}\) is a
positive-definite sequence, and its Poisson kernel is nonnegative;
mixing gives a bounded nonnegative ordinary Fourier multiplier
\(F(p,t)=\kappa(t)\), since \(\sum_jc_{|j|}<\infty\).
Thus the transverse multiplier error is exactly zero. The third
normal Hankel kernel \(c_{n+m}\) is positive from the same
integral. Its safe-lag-four measure is
\(\lambda^4(-\log\lambda)^2d\lambda/2\), whose mass near one
is comparable to \(\varepsilon^3\). These are precisely the
positive-tail and transverse-interface properties relevant to
the proposed gap-only improvement.

Choose nonnegative nonzero
\(v\in C_c^\infty(\mathbb R^2)\) and
\(u\in C_c^\infty((1,2))\), and put
\(h_L(x_\perp,n)=v(x_\perp/L)u(n/L)\). The complete support
is at normal distance at least \(L\) from the plane. Yet its
reflected quadratic form obeys

\[
\begin{split}
\sum_{x_\perp}\sum_{n,m\ge1}
 h_L(x_\perp,n)h_L(x_\perp,m)c_{n+m}
 &=\left(\sum_{x_\perp}v(x_\perp/L)^2\right)
   \left(\sum_{n,m}u(n/L)u(m/L)(n+m+1)^{-3}\right)\\
 &\asymp L^2\,L^{-1}=L.
\end{split}
\tag{AN31}
\]

The two-sided comparison follows by restricting to fixed smaller
rectangles on which both bumps are bounded below, and bounding
the entire support above. It is an elementary lattice count, not
a numerical experiment. Also \(D(h_L)\asymp L\). With
\(L=R/a\), the OS norm in this example is therefore
\(\asymp a^{-1/2}R^{1/2}\), despite the macroscopic positive
gap. This example is not claimed to realize the complete Ising
tensor or the physical scalar field. It shows that the already
used cubic-tail/Dirichlet interface, by itself, permits the mesh
power one is trying to remove.

The new source estimate supplies an independent
\(R^{-2\Delta}\) factor; it does not upgrade this positive tail
to joint low-energy mass of order six, nor establish the
full or projected stress estimates AN26, AN28 or AN29. Projection can remove
stress fluctuations invisible to the probes, but its contraction
inequality alone only reproduces the old bound. An actual new
estimate on the response vector relative to its reflected Gram
matrix is still needed.

## 8. Scope, source record and continuation

Newly proved here are AN5--AN9 (centered even source norms and
their characteristic summation), AN11--AN19 (the physical
far-source improvement, with its stated extra pointwise premise),
AN21--AN25 (the finite Gram/projection interface), the conditional
implications AN26--AN29, and the exact gap-only failure example
AN30--AN31. No new bound on the unknown projected stress is claimed.

General Schwartz sources may intersect the annulus. All estimates
using AN3 and AN11 retain common compact source support and strict
separation. Fixed-mesh Schwartz identities or pointwise decay do
not by themselves justify discarding such tails after the inner
limsup. An arbitrary bounded source-side record also need not obey
the two-connection centered-field estimate; only the displayed
field polynomials and the explicitly summed even characteristic
source have been treated.

The actual new research target is the finite, signed Gram
comparison AN22/AN29, or its higher-degree counterpart, rather
than an absolute sum over external source pairs. A full-stress body
OS bound uniform over the corresponding rescaled cap-profile family
would suffice as well and would, through AN27, pay all fixed-degree
SCT shells at once. An O(1) mesh bound with an uncontrolled,
profile-dependent radius constant would not suffice. Neither option is
presently supplied by the normal gap, the source decay, or the
known diagonal contact coefficient.

Actual read scope in this branch:

| Source | Scope read and mathematical use |
|---|---|
| `batch12-remote-repository-guide.md` | Complete accurate current rule snapshot, blob `0f0b092d419aeb62b1cccce22a8c66929b38e05a`. AGENTS2 was not read. The old shared local rule file was not edited. |
| Owned `ENTRY.md`, `input/problem.md`, `input/README.md` | Complete current baseline contents; the fixed model and full target are unchanged. |
| `sct-kernel-response.md` | Complete SK1--SK33 and all prose. Actual source Fourier construction, exact SK22 profiles, six caps, physical support, nonseparable moment and stencil interfaces, and retained source derivatives. |
| `sct-center-response.md` | Complete SR1--SR34 and all prose. Exact pair midpoint cosets, recentering identity and the full cutoff-shift term. No stronger SR27 absolute-pair norm is adopted. |
| `diagonal-os-response.md` | Complete DO1--DO28 and all prose. The actual full pointwise-tracefree coordinate OS theorem DO24, its positive-tail and contact distinction, and complete endpoint conditions. |
| `conformal-shell-phase.md` | Sections 1--5 completely, SH1--SH21; Section 6 through SH24 and its displayed/prose limit-order discussion were read in the initial source retrieval. Use the actual correction and six-cap geometry, not its unknown shell conclusion. |
| `moment-transfer.md` | Complete M1--M18 and all prose. Finite current switching/pairing including repeated labels, complex envelopes and small-original-mesh moment transfer. |
| `microscopic-insertion-response.md` | Sections 4--6 completely, MI17--MI27. Reconstructed the finite allocation covariance and two-crossing argument; the new smearing on both sides, source OS norm, and full source-side cosine summation are derived here. |
| `sparse-upward-response.md` | Sections 1--3, SU1--SU21, and Section 7, SU32--SU37, completely; source/collaboration discussion also read. Use the actual four-label covariance inequality and distinguish full-mesh pointwise power from the original-mesh IR statement. No upward resolvent is needed in the new proof. |
| `bubble-from-spin-normalization.md` | Sections 1--4 completely, including the full proof of Theorem 4.1. Later material through Section 6 was visible but not needed for AN10. |
| `shear-spectral-boundary.md` | Sections 1--5 completely, SB1--SB23. The positive gap/Hardy interface and its exact cubic-tail scope were checked for the new analytic failure example. |
| `shear-contact-spectrum.md` | Sections 1--5 completely, C1--C20. Canonical positive normal spectrum, safe lag, transverse comparison and the five-versus-six joint-order distinction. The later heat-bath discussion was not adopted. |
| `shell-cancellation-response.md` | Sections 1--2 and 5--9 read; the combined retrieval truncated part of Sections 3--4, which were not counted as a fresh complete read. Existing Wick scope is taken from the fully read SK proof, not from that truncated text. |

Primary reference checked in this batch: H. Duminil-Copin and
R. Panis, *New lower bounds for the (near) critical Ising and
\(\varphi^4\) models' two-point functions*,
[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), version
10 January 2025. The actual nearest-neighbor model and free limit
definitions (1.1)--(1.3), the infinity norm convention, footnote 1
with the MMS comparisons and axis monotonicity, and the
\(\beta\le\beta_c\) scope of the real-space upper bound (1.6)
were read. The original MMS/infrared articles were not freshly
read. No later exponent theorem or pointwise derivative claim
from that paper is used here.

Discovery and collaboration: root assigned the exact SK22
source-dependent annulus bottleneck and asked to preserve its
physical source sums, cap spaces, natural limit order and cutoff
shift. This branch independently selected vacuum subtraction on
the source side, derived the two-crossing OS estimate and Gram
projection, and reported them before receiving a derivation from
another branch. MI's earlier allocation lemma is an explicitly
adopted input, with its proof reconstructed above. A later
independent review discloses this source reuse and is not
described as blind.

The independent review checked the complete proof freeze
`531a122ca6e158d61d0bcc0d696369681e0dc29f` (32,915 bytes,
796 lines) after correcting the Section 6 source-family
quantifier and the Section 7 mass-order/projection terminology.
Its complete review is frozen at Git blob
`de5615f99c89094f4966c21aec4ddf953add8182` (24,575 bytes,
462 lines). The author read all 462 lines, including the
independent derivations, exact source scopes, correction and
conditional limitations. The present changes to this proof
freeze are review status and provenance only; the reviewed
mathematical text is unchanged.

No numerical experiment or old checker was run. Only this
manuscript and its designated handoff are authored by this branch;
navigation, source ledger, publication and forum communication
remain with root. The original fixed pure power, all real meshes,
nonzero non-Gaussian law, all Schwartz mixed moments, complete
scalar OS, common Ward amplitude and all finite-admissible Möbius
covariances remain unproved as a joint conclusion.
