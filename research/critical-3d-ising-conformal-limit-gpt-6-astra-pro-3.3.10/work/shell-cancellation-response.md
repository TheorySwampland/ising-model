# Connected-block reduction of the actual SCT shell

Ising 3.3.10, batch 09. Date: 2026-10-09 UTC.  
Author: `/root/shell_cancellation`. Read baseline:
`96ba7624f113684ccb593facf70e3261f019304d`.
Status: SC1–SC31 and the complete text passed
[nonauthor review](review-shell-cancellation-response.md), including
the separate Section 9 application review. The author read the
original review in full and the supplemental review in full.
The original displayed SC1–SC30 proofs required no correction; the
supplement's sufficiently-small-mesh clarification is recorded in
Section 9. This manuscript is frozen. No full Ward or signed-shell
vanishing conclusion is asserted.

The tensor throughout is the original bilinear \(Q^0\), on its actual
vertex and plaquette-center grids. A single normalized positive-bump
second-moment bound, already an explicit open premise in this unit,
pays **every fixed-degree contribution in which the two stress spins
belong to different cumulant blocks**. The bound is
\(O(a^5/b_a^2)\) for a fixed compact smooth tensor profile. It applies
on the original mesh set, even a sparse sequence. At the target powers
it is \(O(a^{2\Delta-1})\to0\).

Consequently the actual signed SCT shell is reduced to connected
blocks containing **both** nearby stress spins and at least two scalar
external legs. The other external fields keep their true Ising moments.
This is a reduction of original-spin correlations, distinct from the
conditional auxiliary Gaussian decomposition of batch 08. The
remaining connected blocks are not estimated here.

The original MMS proof in Section 2 is preserved as the independent
discovery route. Section 9, adopted after cross-review of the Ward
branch, removes MMS from the core SC9–SC27 estimate: original
two-point positivity, exact lattice translations and the existing
Ising pairing bound suffice with M0. The optional stronger radius
estimate SC28–SC29 still uses MMS and a full-mesh premise.

## 1. Original model, explicit premise, and tensor

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\), \(\beta=\beta_c\), and
\[
G(x)=\mu[\sigma_0\sigma_x],\qquad
\Phi_a(f)=b_a\sum_x\sigma_x f(ax).
\tag{SC1}
\]
For the main reduction, the mesh set \(\mathcal A\subset(0,1]\) may be
arbitrary and accumulate at zero; every \(b_a\) is real and nonzero.
Assume only the existing positive-bump premise:
\[
\text{(M0)}\qquad
f_0\in C_c^\infty,\quad f_0\ge0,\quad f_0\not\equiv0,
\qquad \sup_{a\in\mathcal A}\mu[\Phi_a(f_0)^2]<\infty.
\tag{SC2}
\]
This premise is not proved by this note. The unit's
[moment transfer](moment-transfer.md), including its arbitrary-bump
extension, then supplies all fixed Schwartz moments on the sufficiently
small part of this same \(\mathcal A\), with continuous source
seminorms. No nonzero variance
limit, field limit, exponent selection, or mesh interpolation is used.

Write
\[
\mathcal W(f)=\sum_{z\in\mathbb Z^3}
\sup_{y\in z+[0,1)^3}|f(y)|,
\qquad
\mathcal W_m(f)=\sum_{|\alpha|\le m}\mathcal W(\partial^\alpha f).
\tag{SC3}
\]
Constants can absorb the fixed change of cube size from \(f_0\).
For every real translation \(h\),
\(\mathcal W(f(\cdot+h))\le8\mathcal W(f)\): reduce \(h\) modulo
integer translations, and note that each translated unit cube meets
at most eight original cubes and each original cube is counted at
most eight times in the resulting sum. Thus these seminorms provide
translation-uniform bounds, without assigning Euclidean translation
invariance to an unconstructed limit.

The actual tensor is
\[
\begin{split}
Q^0_{ii}(x)&=\frac\beta2(1-\sigma_{x-e_i}\sigma_{x+e_i}),\\
Q^0_{ij}(x+s_{ij})&=\frac\beta2
(\sigma_{x+e_i}\sigma_{x+e_j}
-\sigma_x\sigma_{x+e_i+e_j}),\quad
s_{ij}=\frac{e_i+e_j}{2},\quad i<j.
\end{split}
\tag{SC4}
\]
For a finite symmetric coefficient array \(F\), sampled at its own
component centers, set
\[
T_a^0(F)=\sum_{x,i}F_{ii}(ax)Q^0_{ii}(x)
+2\sum_{x,i<j}F_{ij}(a(x+s_{ij}))Q^0_{ij}(x+s_{ij}).
\tag{SC5}
\]
Assume \(\sum_iF_{ii}(ax)=0\) at **every vertex**. There is no \(a^3\)
in this convention. Cubic symmetry and translation invariance imply
\(\mu[T_a^0(F)]=0\), even when \(F\) is complex or changes sign.
The scalar trace sector is excluded.

## 2. Uniform propagation from one local spin

The model input used in this section is the nearest-neighbor MMS
comparison and axis monotonicity:
\[
G(|x|_1e_1)\le G(x)\le G(|x|_\infty e_1),
\qquad n\mapsto G(ne_1)\text{ is nonincreasing}.
\tag{SC6}
\]
The exact free-state model and these statements were checked in the
primary source listed in Section 8. Only SC6 and ferromagnetic
positivity are used here; no strict critical power is assumed.

Let \(\chi(L)=\sum_{|x|_\infty\le L}G(x)\). The existing
[bump-to-susceptibility proof](bubble-from-spin-normalization.md),
Sections 2–3, gives from M0, at every sufficiently small
\(a\in\mathcal A\),
\[
\chi(K/a)\le C_K\frac{a^3}{b_a^2}
\quad\text{for every fixed }K>0.
\tag{SC7}
\]
For clarity, its only radius step is
\(G(Le_1)\le CL^{-3}\chi(L)\), obtained by summing the MMS lower
comparison over \(|y|_\infty\le L/3\); this also gives
\(\chi(cL)\le C_c\chi(L)\). No nearby mesh is needed in SC7.

Here is the uniform translate needed below. For any integer center
\(q\),
\[
\sum_{y\in q+[-L,L]^3}G(y)\le C\chi(3L),\qquad L\ge1.
\tag{SC8}
\]
If \(|q|_\infty\le2L\), the cube lies in the cube of radius \(3L\).
Otherwise each point is at distance at least \(L\), so SC6 bounds its
correlation by \(G(Le_1)\); its \(O(L^3)\) points are paid by the
preceding axis-average inequality. Floors and bounded small radii
change only the constant.

For a real or complex Schwartz source, define
\[
u_{a,f}(x)=\mu[\sigma_x\Phi_a(f)].
\]
Partition the source into physical unit cubes, apply SC8 to each cube
with \(L\asymp a^{-1}\), then use SC7. This gives
\[
\boxed{\quad
\sup_x|u_{a,f}(x)|\le C\frac{a^3}{|b_a|}\mathcal W(f).
\quad}
\tag{SC9}
\]
The absolute source \(|f|\) is legitimate in this argument even if it
is not smooth: it has the same finite cube-supremum sum, all fixed
mesh spin sums converge absolutely, and \(G\ge0\).

More generally, for an odd nonempty labeled set \(I\), let
\[
\tau_{a,I}(z)=
\operatorname{cum}_\mu
\bigl(\sigma_0,\,\Phi_a(f_i(\cdot+z)):i\in I\bigr),
\qquad z\in\mathbb R^3.
\tag{SC10}
\]
At a lattice point this is exactly
\[
\tau_{a,I}(ax)=
\operatorname{cum}_\mu(\sigma_x,\Phi_a(f_i):i\in I),
\tag{SC11}
\]
by an integer translation of all spins. SC10 is a **continuous source
interpolation**, not a spin at a nonlattice position. All derivatives
in \(z\) act on actual Schwartz sources.

### Proposition SC-A: all fixed one-spin connected blocks are smooth and small

For every fixed odd \(|I|\), every fixed \(m\ge0\), and all
sufficiently small \(a\in\mathcal A\),
\[
\boxed{\quad
\sup_z\max_{|\alpha|\le m}|\partial_z^\alpha\tau_{a,I}(z)|
\le C_{I,m,M0}\frac{a^3}{|b_a|}
\prod_{i\in I}\mathcal W_m(f_i).
\quad}
\tag{SC12}
\]
In particular, each unit lattice difference of SC11 gains a factor
\(a\); any fixed collection of \(m\) unit differences gains \(a^m\).

**Proof.** First consider a moment with one local spin and \(2k-1\)
field variables. The finite-graph Ising pairing upper bound, proved in
[moment-transfer.md](moment-transfer.md), Section 3, and passed to
the specified free state there, pairs the distinguished spin with one
field leg. Summing all other endpoints gives
\[
\begin{split}
\left|\mu\left[\sigma_x\prod_{j=1}^{2k-1}\Phi_a(g_j)\right]\right|
&\le \sum_{r=1}^{2k-1}
 |b_a|\sum_yG(x-y)|g_r(ay)|\\
&\quad\times
\sum_{\pi\text{ pairing }[2k-1]\setminus\{r\}}
\prod_{\{j,l\}\in\pi}
\mu[\Phi_a(|g_j|)\Phi_a(|g_l|)] .
\end{split}
\tag{SC13}
\]
Each first factor is paid by SC9, and each remaining field pair by
M0 and moment transfer. Hence the left side is at most
\(C_k(a^3/|b_a|)\prod_j\mathcal W(g_j)\). The statement includes
repeated labels and overlapping sources; the original finite pairing
proof already includes repeated spin sites.

Expand a joint cumulant by its finite partition formula
\[
\operatorname{cum}(Z_1,\ldots,Z_N)
=\sum_\pi (|\pi|-1)!(-1)^{|\pi|-1}
\prod_{B\in\pi}\mu\prod_{j\in B}Z_j.
\tag{SC14}
\]
Every nonzero term has all blocks of even size by global spin
symmetry. Exactly one block contains the distinguished spin, so
SC13 contributes one factor \(a^3/|b_a|\). All other blocks are fixed
field moments already bounded by M0. This proves SC12 for \(m=0\),
uniformly for simultaneous source translations, using SC3.

At fixed \(a\), Schwartz summability permits differentiating SC10
under every finite moment expression in SC14. Multilinearity and
the ordinary product rule distribute a derivative among the finitely
many source slots. The same bound applies to each such term, with
the appropriate derivatives of \(f_i\). This proves SC12. Integrating
continuous derivatives along the actual unit physical displacement
\(ae_i\) gives the final lattice-difference assertion. \(\square\)

This argument does not bound a general local even observable by
\(a^3/|b_a|\). It is specifically a connected block containing one
local spin and a fixed odd number of normalized scalar fields.

## 3. The actual tensor kills the first two interpolation orders

For continuous complex functions \(U,V\), let
\(\mathcal B_a(F;U,V)\) denote the polarization of the homogeneous
quadratic form obtained from SC5 by substituting \(\sigma_x=U(ax)\).
The constant diagonal term has already vanished by vertex trace.
Thus every bilinear spin term \(c\sigma_y\sigma_z\) contributes
\(c[U(ay)V(az)+V(ay)U(az)]\).

Suppose \(U,V\) and their physical derivatives through order two have
uniform absolute bounds \(A_U,A_V\) on the complete coefficient
support with its radius-\(2a\) neighborhood. Set
\[
\|F\|_{1,a}=\sum_{x,i}|F_{ii}(ax)|
+2\sum_{x,i<j}|F_{ij}(a(x+s_{ij}))|.
\]
Then
\[
\boxed{\quad
|\mathcal B_a(F;U,V)|
\le C_\beta a^2A_UA_V\|F\|_{1,a}.
\quad}
\tag{SC15}
\]

**Proof on the actual grids.** At a vertex \(z=ax\), the diagonal
polarization contains
\[
U(z-ae_i)V(z+ae_i)+V(z-ae_i)U(z+ae_i).
\]
Its value and linear Taylor term are respectively \(2U(z)V(z)\)
and zero. Subtracting \(2UV\) at the common vertex costs zero after
the three diagonal coefficients are summed, by the pointwise trace
condition. The remainder is bounded by \(Ca^2A_UA_V\).
For an entirely discrete verification, write \(d_\pm U=U(z\pm ae_i)-U(z)\).
The remainder is
\[
U(d_+V+d_-V)+V(d_+U+d_-U)
+d_-U\,d_+V+d_-V\,d_+U,
\tag{SC16}
\]
which has exactly that bound.

For a plaquette based at \(z=ax\), write
\(\delta_iU=U(z+ae_i)-U(z)\). Its polarized difference is exactly
\[
\begin{split}
&U(z+ae_i)V(z+ae_j)+V(z+ae_i)U(z+ae_j)\\
&\quad-U(z)V(z+ae_i+ae_j)-V(z)U(z+ae_i+ae_j)\\
&=\delta_iU\,\delta_jV+\delta_jU\,\delta_iV
-U\,\delta_i\delta_jV-V\,\delta_i\delta_jU.
\end{split}
\tag{SC17}
\]
This is \(O(a^2A_UA_V)\). Its coefficient is still sampled at
\(a(x+s_{ij})\), and the factor two in SC5 is retained. Summing the
absolute remainders proves SC15. No lattice derivative of \(F\),
stress covariance bound, stress OS norm, or continuum rotation is
used in this cancellation. \(\square\)

## 4. Exact partition: both stress spins must enter the same connected block

Fix \(n\) real or complex Schwartz sources, put
\(X_i=\Phi_a(f_i)\), and for a label set \(J\subset[n]\) write
\(M_a(J)=\mu\prod_{i\in J}X_i\), with \(M_a(\varnothing)=1\).
For an even nonempty \(K\subset[n]\), define the actual fused
cumulant tensor
\[
\begin{split}
\mathcal K^{K}_{ii}(x)
&=-\frac\beta2\operatorname{cum}
(\sigma_{x-e_i},\sigma_{x+e_i},X_k:k\in K),\\
\mathcal K^{K}_{ij}(x+s_{ij})
&=\frac\beta2\bigl[
\operatorname{cum}(\sigma_{x+e_i},\sigma_{x+e_j},X_k:k\in K)\\
&\hspace{42mm}-\operatorname{cum}
(\sigma_x,\sigma_{x+e_i+e_j},X_k:k\in K)\bigr],\quad i<j,\\
C_{a,K}(F)&=\sum_{x,i}F_{ii}(ax)\mathcal K^{K}_{ii}(x)
+2\sum_{x,i<j}F_{ij}(a(x+s_{ij}))\mathcal K^{K}_{ij}(x+s_{ij}).
\end{split}
\tag{SC18}
\]
All cumulants are in the **original** critical Ising state. In
particular \(|K|=2\) means a four-variable cumulant, and \(|K|=4\)
means a six-variable cumulant. The number refers to labeled variables,
so repeated or overlapping sources pose no ambiguity.

Let \(\mathfrak D_n\) consist of unordered pairs \(\{I,J\}\) of
disjoint nonempty odd-cardinality subsets of \([n]\). Then at every
fixed mesh one has the exact identity
\[
\begin{split}
\mu\left[T_a^0(F)\prod_{i=1}^nX_i\right]
={}&\sum_{\substack{K\subset[n]\\ |K|\ge2\text{ even}}}
C_{a,K}(F)\,M_a([n]\setminus K)\\
&+\sum_{\{I,J\}\in\mathfrak D_n}
\mathcal B_a(F;\tau_{a,I},\tau_{a,J})
\,M_a([n]\setminus(I\cup J)).
\end{split}
\tag{SC19}
\]

**Proof and counting.** Expand the moment for a single tensor spin
pair \(\sigma_y\sigma_z\) using the moment–cumulant partition formula.
If the two distinguished stress labels lie in one block, that block
contains an even subset \(K\) of external labels. Summing all
partitions of the remaining external labels gives exactly their true
moment \(M_a([n]\setminus K)\). The empty \(K\) term is
\(G(y-z)M_a([n])\); after tensor contraction it vanishes exactly,
because \(\mu[T_a^0(F)]=0\). Nonempty odd \(K\) has an odd block and
vanishes by spin symmetry.

If the stress labels lie in different blocks, their external label
sets \(I,J\) are disjoint, nonempty and odd. Their factors are
\(\tau_{a,I}(ay)\tau_{a,J}(az)\). Summing the two assignments of
the unordered pair \(\{I,J\}\) to the two distinguished stress
labels gives precisely the polarization \(\mathcal B_a\). There
is no extra factor of two: each original moment partition occurs
once, and the two assignments are the two terms in the definition
of \(\mathcal B_a\). All remaining blocks again sum to the true
external moment. This proves SC19 before any limit or estimate.
\(\square\)

### Theorem SC-B: the different-block contribution is paid

Under M0, for every fixed \(n\),
\[
\boxed{\quad
\left|\mu\left[T_a^0(F)\prod_{i=1}^nX_i\right]
-\sum_{\substack{K\subset[n]\\|K|\ge2\text{ even}}}
C_{a,K}(F)M_a([n]\setminus K)\right|
\le C_{n,\mathbf f,M0}\frac{a^8}{b_a^2}\|F\|_{1,a}.
\quad}
\tag{SC20}
\]
For any fixed compact smooth tracefree profile, including its actual
staggered sampling, \(\|F\|_{1,a}\le C_Fa^{-3}\). Therefore the error
is \(O(a^5/b_a^2)\), and vanishes whenever
\[
\frac{a^5}{b_a^2}\longrightarrow0
\quad(a\downarrow0,\ a\in\mathcal A).
\tag{SC21}
\]
The target powers \(b_a=ca^{3-\Delta}\), \(\Delta>1/2\), satisfy
SC21. Neither \(\Delta<1\) nor the upper normalization window is
needed for this particular fixed-degree removal.

**Proof.** SC12 gives \(A_U,A_V=O(a^3/|b_a|)\) for every summand
of the second line of SC19. SC15 gives
\(Ca^8b_a^{-2}\|F\|_{1,a}\). M0 pays the remaining fixed moment;
there are finitely many disjoint labeled subset pairs at fixed \(n\).
This proves SC20, uniformly on source families bounded in the
displayed finite collection of seminorms. \(\square\)

For \(n=2\), SC19 reads
\[
\mu[T_a^0(F)X_1X_2]
=C_{a,\{1,2\}}(F)
+\mathcal B_a(F;\tau_{a,\{1\}},\tau_{a,\{2\}}).
\tag{SC22}
\]
Here the singleton \(\tau\)'s are the continuous interpolations of
the two \(u_{a,f_i}\)'s in SC9, with the exact lattice values SC11.
For \(n=4\), the full surviving term is
\[
C_{a,[4]}(F)
+\sum_{|K|=2}C_{a,K}(F)M_a([4]\setminus K).
\tag{SC23}
\]
The removed term is exactly
\[
\sum_{r<s}\mathcal B_a(F;\tau_{\{r\}},\tau_{\{s\}})
M_a([4]\setminus\{r,s\})
+\sum_{r=1}^4\mathcal B_a(F;\tau_{\{r\}},\tau_{[4]\setminus\{r\}}).
\tag{SC24}
\]
Thus terms with a four-variable cumulant containing only one stress
spin are removed too. A generic four-external-leg insertion cannot
be replaced by one fused four-variable cumulant: SC23 contains both
the fused six-variable term and the six choices of fused four-variable
term times an actual external two-point moment.

## 5. Explicit SCT budget and natural limit order

Use exactly the radial cutoff and corrected strain in
[conformal-shell-phase.md](conformal-shell-phase.md), SH6–SH10:
\[
K_p(z)=2(p\cdot z)z-|z|^2p,\quad
v_R(z)=\chi(|z|/R)K_p(z),\quad
F_R=\mathcal C(v_R),\quad F_R^a=e^a(v_R)-\delta\omega_a(v_R).
\tag{SC25}
\]
The correction is
\(u_{a,i}=v_{R,i}-a^2\partial_i^2v_{R,i}/24\), followed by the
centered half-step differences at the actual component centers.
For \(R\ge1\), \(a\le R/100\), both choices obey
\[
\|F_R\|_{1,a}+\|F_R^a\|_{1,a}
\le C|p|a^{-3}R^4.
\tag{SC26}
\]
This follows by their \(O(|p|R)\) coefficient size and
\(O((R/a)^3)\) annular support count, including the corrected
half-step enlargement. In particular SC20 gives, for either choice,
\[
\boxed{\quad
|\text{different-block contribution to the SCT shell}|
\le C_{n,\mathbf f,M0}|p|\frac{a^5}{b_a^2}R^4.
\quad}
\tag{SC27}
\]
This statement allows Schwartz sources because it does not use
strict support separation. It is a statement about this removed
contribution; it provides no tail estimate for the remaining fused
cumulants with Schwartz sources crossing the shell.

If M0 holds at **all sufficiently small meshes** and
\(b_a=ca^{3-\Delta}\), the already proved MMS argument in
[bubble-from-spin-normalization.md](bubble-from-spin-normalization.md),
Theorem 4.1, gives \(G(x)\le C(1+|x|_\infty)^{-2\Delta}\).
When all sources lie in one fixed ball \(B_{r_0}\), this improves SC12
on the distant annulus and its radius-\(2a\) neighborhood to
\[
|\partial^\alpha\tau_{a,I}(z)|
\le C_{I,\alpha,\mathbf f,M0}a^\Delta R^{-2\Delta},
\quad |\alpha|\le2,\quad R\ge R_0(r_0).
\tag{SC28}
\]
Indeed in SC13 the distinguished spin-to-source factor is bounded
by \(|b_a|O(a^{-3})(a/R)^{2\Delta}\). The differentiated sources
remain in the same fixed ball; all other moments remain uniformly
bounded. This proves SC28 without differentiating the unsmeared
two-point function or assuming its smooth scaling limit.
Combining with SC15 and SC26 gives the sharper uniform budget
\[
|\text{different-block SCT contribution}|
\le C|p|a^{2\Delta-1}R^{4-4\Delta}.
\tag{SC29}
\]
The pointwise all-radius power used in SC28 is not inferred from a
sparse mesh set. SC27 is the version requiring only the original
mesh set.

For either version, at **every fixed enclosing \(R\)** the removed
contribution tends to zero under SC21. Thus the natural iterated
signed-shell condition can use the first line of SC19 in place of
the full physical polynomial insertion. No separate limit of each
fused block is needed for this equivalence: subtract the finite
sum at the fixed mesh, use SC20, then take the inner limit.
The first-line sum itself is still unestimated. SC27 and SC29 grow
with \(R\); neither proves that sum vanishes in the outer limit.

The older six-cap OS result pays replacement of the original phase
or fields by the retained ones on a strictly separated surrounding
shell. The present argument instead uses the original-spin cumulant
partition and pays a different contribution. It neither improves
the raw OS norm of the full shell nor derives its signed smallness
from the six-cap absolute bound. The same fixed bounded stress
normalization \(Z_T\) can multiply SC20; its existence and nonzero
value are not established here.

## 6. Exact inversion cancellation, including the corrected stencil

For a center \(c\) satisfying \(2c/a=m\in\mathbb Z^3\), let
\(I_c(z)=2c-z\) and center SC25 and its correction at \(c\).
The corresponding actual shell random variable is denoted
\(S_{a,R,c,p}\). Both the uncorrected and corrected versions satisfy
\[
S_{a,R,c,p}(I_c\sigma)=-S_{a,R,c,p}(\sigma),\qquad
\mu[S_{a,R,c,p}A]
=\frac12\mu[S_{a,R,c,p}(A-A\circ I_c)].
\tag{SC30}
\]
This is an exact identity at each mesh, with no M0 premise.

**Proof on the actual lattice.** The map \(x\mapsto m-x\) is an
integer graph automorphism preserving the specified free state.
The diagonal unordered pair at \(x\) maps to the same diagonal
component at \(m-x\). For the plaquette, set
\(x'=m-x-e_i-e_j\). The two positive endpoints map to
\(x'+e_j,x'+e_i\), and the negative endpoints to
\(x'+e_i+e_j,x'\). Thus the same \(Q^0_{ij}\) occurs at the reflected
center \(a(x'+s_{ij})=2c-a(x+s_{ij})\), with no residual anchor
shift or extra component sign.

The vector field \(v_{R,c,p}(c+w)\) is even in \(w\), since \(K_p\)
is quadratic. Each \(\partial_i^2v_i\) is still even; hence the
corrected \(u_{a,i}\) is even, including its constant
\(-a^2p_i/12\) in the SCT interior. Its centered half-step
differences are odd about \(c\), so \(e^a,\omega_a,F_R^a\) are
odd at their own centers. The continuous \(F_R\) is odd for the
same reason. Reindexing SC5 therefore gives the first identity in
SC30. Invariance of \(\mu\) gives the second. \(\square\)

Consequences have to retain the observable's actual symmetry:

* If \(A\circ I_c=A\), the signed shell expectation is exactly zero.
  For fields, \(\Phi_a(f)\circ I_c=\Phi_a(f\circ I_c)\). A fixed
  product whose source list is taken to itself with total sign \(+1\)
  is one example. An arbitrary central record need not have that
  symmetry.
* For any two lattice spins \(\sigma_y\sigma_z\), centering the shell
  at \(c=a(y+z)/2\) gives
  \(\mu[S_{a,R,c,p}\sigma_y\sigma_z]=0\) exactly, because inversion
  exchanges the two labels. The shell center here depends on the
  pair. It does not prove the required shell with one fixed center
  vanishes after summing a general two-source product.
* The shell is even under global spin reversal, so every odd-degree
  scalar-field insertion is zero independently of spatial inversion.
* The original-spin statement allows all half-lattice centers above.
  If it is reformulated on one retained checkerboard sublattice,
  \(x\mapsto m-x\) preserves that sublattice only when
  \(\sum_i m_i\) is even. A parity-changing midpoint is not silently
  used as a symmetry of the retained field \(\Xi\).

Generic four-point configurations are not invariant under any fixed
center inversion, so SC30 leaves an allowed spatially odd channel.
The existing continuum construction in
[special-conformal-flux.md](special-conformal-flux.md), Sections 3–6,
exhibits precisely such an \(r^{-4}\) special-conformal channel even
with canonical local contacts and similarity covariance. That is an
insertion-level obstruction example, not a positive Ising
countermodel. The present exact lattice symmetry does not exclude it.

## 7. Remaining estimate and failure record

The next actual kernel is now explicit: for every even
\(|K|\ge2\), the two stress spins lie in the same cumulant in SC18;
its original-lattice tracefree and plaquette differences are tested
against the SCT annulus, and the finite sum in SC19 keeps its true
remaining field moments. It is sufficient to estimate this finite
signed sum directly. Independent convergence of all its summands
would be stronger than needed and has not been assumed.

Several tempting inferences are unavailable:

1. **A connected block with two local spins has no SC12 bound.**
   The pairing proof for one local spin forces one long external
   two-point attachment. With two nearby local spins, the pairing
   inequality permits those spins to pair together. Removing that
   product algebraically does not bound the remaining signed
   connected moment by the difference of the two upper bounds.
   Thus SC13 cannot be recycled to pay SC18.
2. **Connected negativity does not pay a tensor difference.**
   Even in the four-variable case, the tracefree coefficient array
   and the plaquette difference change signs. A sign bound on an
   individual Ising fourth cumulant cannot provide the missing
   two local lattice differences or the signed angular decay.
3. **Fixed-degree reduction does not sum unknown stress moments.**
   All constants here may depend on the fixed degree. No termwise
   passage from the unknown fused hierarchy to an arbitrary
   characteristic source is asserted. The existing WF moment-flow
   route can use a future fixed-degree proof before performing its
   endpoint moment summation; that separate argument keeps its
   original hypotheses.
4. **This is not a proof of a non-Gaussian limiting field.**
   A surviving fused cumulant has two microscopic, mutually nearby
   stress spins. It is not the cumulant of four or more fixed
   Schwartz fields. Conversely, disappearance of the different-block
   part does not prove that a fused part survives, that its sign is
   fixed, or that the physical stress has a common nonzero amplitude.
5. **The normalization premise remains open.** M0 is used throughout
   SC7–SC29. The exact algebra SC15, SC19 and SC30 needs no M0, but
   their useful limiting estimates do. The theorem does not produce
   the existential \(c,\Delta\), a full-mesh limit, clustering, OS
   reconstruction, or complete Möbius covariance.

The new evidence supports targeting the fused four-variable kernel
first, followed by its higher connected counterparts. It does not
support spending further effort on eliminating the already paid
separate blocks, ordinary contact positivity, or a different cutoff
shape without new information on those fused kernels.

## 8. Source and collaboration record

The author read the unit ENTRY.md, input/problem.md and input/README.md
completely, and read root AGENTS.md without opening AGENTS2.md.
The read baseline and exclusive write scope are stated at the top.

| Source | Actual reading and use |
|---|---|
| conformal-shell-phase.md and review-conformal-shell-phase.md | Both read completely. Actual tensor, grids, corrected SCT support and coefficient bounds; no use of the unknown signed-shell conclusion. |
| bubble-from-spin-normalization.md | Read completely. Sections 2–3 supply SC7 on the same mesh set; Theorem 4.1 supplies the optional full-mesh all-radius pointwise bound. No subsequence interpolation is assumed. |
| moment-transfer.md | Read completely, including its finite switching proof, complex/absolute source handling and arbitrary-bump extension. Used for the Ising pairing upper bound and all fixed external moments. |
| diagonal-os-response.md | Read Sections 1–3 and 7–8. The actual full tensor and scope of the coordinate OS bound were checked; no new spectral statement is used as an input to SC20. |
| diagonal-shear-variance.md | Read Section 4, D8–D11, to check actual tensor contraction and vertex trace. Its variance estimate is not needed for the new different-block bound. |
| ward-flow-response.md | Read Section 5 in full, WF17–WF20 including WF18a. Only the fixed-degree/iterated-cutoff interface is used for the scope discussion. |
| special-conformal-flux.md | Read completely. The signed dipole, exact inversion-compatible obstruction and canonical-contact example remain conditional continuum statements; no positive Ising realization is inferred. |

Primary source checked independently in this batch: H. Duminil-Copin
and R. Panis, *New lower bounds for the (near) critical Ising and
\(\varphi^4\) models' two-point functions*,
[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), dated
2025-01-10. The opening model definition (1.1)–(1.3), the norm
convention preceding (1.6), and footnote 1 giving exactly SC6 were
read. Equation (1.6) and the nearby discussion were visible but the
IR bound is not needed for SC20. No theorem about four-dimensional
triviality, inferred three-dimensional exponent, or new gradient
estimate is imported. The original MMS article was not reread.

Discovery record: this branch independently obtained the two-external-
leg estimate \(O(a^5/b_a^2)\) and sent its mechanism to root before
receiving another branch's proof. Root then reported that the Ward
branch had independently obtained the same two-leg conclusion.
No derivation was exchanged at that point. Root asked this branch
to develop the full partition and SCT/symmetry scope. The extension
from two two-point attachments to all separate connected blocks,
SC12 and SC19–SC24, was derived in this branch and then shared with
root. A later nonauthor review should record this collaboration;
it should not be described as blind.

No numerical experiment or old checker was run. The new issues are
the finite labeled partition count, interpolation of the actual
one-spin connected functions, and actual lattice endpoint symmetry;
their proofs are given above. No other unit was modified, and no
commit or navigation change was made by this branch.

## 9. Adopted simplification after the original cross-review

After the original SC proof was frozen at
`0e171fd23bf64741ee7dc4053ddf4f09e6ccec1d`, the author reviewed the
concurrent [Ward manuscript](ward-matching-response.md) in full.
Its WM3–WM7 argument was independently reconstructed and accepted in
[the WM review](review-ward-matching-response.md). It proves the
uniform translated covariance mass used in SC9 without MMS. This
section explicitly adopts that later simplification, while preserving
the valid independent MMS proof and the original discovery record.

Choose \(a_1>0\) sufficiently small for the arbitrary-bump
moment-transfer theorem M18, with \(a_1\le1/4\), and restrict only
to \(\mathcal A_1=\mathcal A\cap(0,a_1]\). In particular \(a_1\)
does not exceed the fixed plateau scale of the original bump. From
M0, that theorem controls the second moment of any fixed smooth
nonnegative \(\rho\) with \(\rho\ge1\) on \([-2,2]^3\), at the same
normalization and on \(\mathcal A_1\). Write
\(\mathfrak M_\rho=\sup_{a\in\mathcal A_1}
\mu[\Phi_a(\rho)^2]<\infty\).
This is a restriction to the sufficiently small original meshes;
it neither changes a mesh value nor rescales the normalization.
No bound at a coarse mesh missed by the original small bump is
inferred.

For \(a\in\mathcal A_1\), put \(N=\lfloor1/a\rfloor\) and
\(I=[-N,N]^3\cap\mathbb Z^3\). Two exact integer translates of the
normalized box sum have second moments at most \(\mathfrak M_\rho\).
Covariance Cauchy–Schwarz and \(G\ge0\) therefore give, for every
integer \(w\),
\[
0\le b_a^2\sum_{x\in I,\ y\in w+I}G(y-x)
\le\mathfrak M_\rho.
\]
The multiplicity of a displacement \(u\) satisfying
\(|u-w|_\infty\le N\) is
\(\prod_j(2N+1-|u_j-w_j|)\ge(N+1)^3\ge a^{-3}\).
Retaining just these nonnegative summands proves
\[
\boxed{\quad
\sup_{w\in\mathbb Z^3}
\sum_{|u-w|_\infty\le N}G(u)
\le\mathfrak M_\rho\frac{a^3}{b_a^2}.
\quad}
\tag{SC31}
\]
Every physical unit cube pulls back to a lattice cube of side
\(1/a\). Choosing an integer nearest its center gives enclosing
radius at most \(1/(2a)+1/2\le N\) for \(a\le1/4\). Thus SC31
can be used directly in the source-cube sum proving SC9. Covering a
fixed physical cube by finitely many such cubes also recovers SC7,
without SC6 or SC8.

The subsequent one-spin moment and cumulant proof SC10–SC14 uses
only SC9, moment transfer, the finite Ising pairing bound and exact
translations. The tensor and partition algebra SC15–SC20 then use
no additional critical information. Consequently the core fixed-degree
removal, including the \(R^4\) budget SC27, requires no MMS or
pointwise spin decay input. The normalization requirement
\(a^5/b_a^2\to0\) and the unproved M0 premise remain unchanged.

The improved \(R^{4-4\Delta}\) bound SC29 is different: the uniform
all-radius pointwise estimate used in SC28 still follows from the
old MMS theorem with the full-mesh pure-power premise. That optional
dependency has not been removed. Nor does SC31 add a positive lower
amplitude, a field limit, or a bound for a block containing both
nearby stress spins.

The supplemental review identified one range clarification: the
arbitrary-bump transfer controls the auxiliary unit-plateau bump
only on sufficiently small original meshes. A coarse mesh can miss
the original small bump, so a supremum over all of \(\mathcal A\)
would have been unjustified. The \(\mathcal A_1\) restriction above
and the matching wording in Section 1 record this correction. The
asymptotic theorem and its powers are unchanged.
