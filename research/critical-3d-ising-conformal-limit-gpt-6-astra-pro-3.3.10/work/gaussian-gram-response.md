# A quantitative Gaussian comparison for the original pair Gram matrix

**Unit:** Ising 3.3.10. **Batch:** 15, 2026-10-12 UTC.  
**Author:** /root / Lacia.  
**Read baseline:** 130f3e61688ddd472afa8d188106836ecd306800.  
**Status:** complete nonauthor review PASS; author readback completed.

The [complete independent review](gaussian-gram-response-review.md)
by /root/critical_screen covers the full 618-line mathematical freeze
`d906e8b786728b20bac4894ff3d1e52024768598`, the 116-line exact
program and all 192 lines of its saved output. No changes were required.
The author read all 399 review lines before this status update.
Review blob: `819238750bd50d1e11bc43f0002df0391bef51af`.
Sections 0–7 below are unchanged from that reviewed freeze.

## 0. Result and remaining obligation

The original GT matrix is indexed by unordered pairs of distinct
microscopic source sites. On every fixed, physically separated
reflection geometry, this note bounds its Hilbert--Schmidt distance
from the Gaussian quadratic Gram matrix with the **same original
two-point function**. Under the same sampled one-bump variance premise
M0 and MMS, the bound is a constant times the square root of the
fourth deficit of one fixed, everywhere positive Schwartz probe.
The constant is independent of the diverging number of pair indices.

With the additional pointwise power GT10, the converse also holds:
vanishing discrepancy on all fixed separated coordinate-reflection
windows is equivalent to the one-probe deficit tending to zero.
Together with LY, this detects Gaussian approximation of the entire
original field. The converse uses a uniform integrable bound to
exclude concentration on contacts or a reflection plane. It does
not presume a separated-point limiting density.

The comparison is an estimate of the actual matrix, followed by
ordinary spectral perturbation bounds. Its deficit is entrywise
nonnegative but is **not** generally a positive semidefinite matrix.
A six-spin nearest-neighbor example below disproves that tempting
stronger assertion even with the exact unordered-pair convention.

The original retained stress vector and GT27 are still unpaid.
Neither closeness of two Gram matrices nor their eigenvalue counts
controls the stress coupling vector, a moving sharp spectral
projector without a gap, or a vanishing cutoff without a rate.
No normalization, field limit, non-Gaussian amplitude or full Ward
identity is constructed here.

## 1. Original state, physical normalization, and permitted windows

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be precisely the prescribed
zero-field unit-NN Ising state on \(\mathbb Z^3\), and write
\[
 G(u,v)=\mu(\sigma_u\sigma_v),\qquad
 X_a(f)=b_a\sum_u f(au)\sigma_u,\qquad
 s_a=b_a^2a^{-3}>0.
 \tag{GG1}
\]
The symbol \(s_a\) equals GT's \(d_a\); it is renamed here to
avoid confusion with LY's scalar deficit. The real \(b_a\ne0\)
and the original mesh set \(\mathcal A\) are unchanged. Assume
M0 on this mesh set: for a fixed nonnegative Schwartz bump
\(\rho_0\ge1\) on \([-2,2]^3\),
\[
 \sup_{a\in\mathcal A}\mu X_a(\rho_0)^2\le\mathfrak M<\infty.
 \tag{GG2}
\]
M18 permits any initial nonzero nonnegative bump on the sufficiently
small part of the same set. This is a premise, not a proved critical
normalization. Fix also a real Schwartz function \(g>0\) everywhere
and define
\[
 \varepsilon_a(g)=3[\mu(X_a(g)^2)]^2-\mu(X_a(g)^4)
 =b_a^4\sum_{x_1,\ldots,x_4}
       \prod_{i=1}^4g(ax_i)D_4(x_1,x_2,x_3,x_4),
 \tag{GG3}
\]
where \(D_4=\sum_{\rm Wick}G_{ij}G_{kl}-\mu(\sigma_1\sigma_2\sigma_3\sigma_4)\).
All four labels, including coincidences, occur in this sum.
M13 or SP7--SP11 gives \(D_4\ge0\), and M9/M15 gives
\(0\le\varepsilon_a(g)\le2\mathfrak M^2W(g)^4\).
The fixed-mesh sums converge absolutely.

Fix a bounded physical set \(D\), a coordinate direction, and a
physical reflection plane \(x_i=h\), with \(D\) strictly on one
side and at distance at least \(\eta>0\) from the plane. Choose a
legal lattice site or bond reflection \(\theta_a\), whose physical
plane differs by \(O(a)\) from this plane. Its constant in the
\(O(a)\) bound is fixed. Put
\[
 I_a=\{u:au\in D\},\qquad
 \mathcal E_a=\{\{u,v\}\subset I_a:u\ne v\}.
 \tag{GG4}
\]
Subsets of this \(I_a\), with the same geometry, are allowed.
For sufficiently small \(a\), all reflected cross distances exceed
\(c\eta/a\); \(|I_a|\le C_Da^{-3}\). The union of \(aI_a\)
and \(a\theta_a I_a\) lies in one fixed compact set \(D_*\).
Consequently \(\kappa=\min_{D_*}g>0\).

Every original GT cap at every sufficiently large **fixed** radius
is one such window. More general windows will be needed only in
the converse. Different reflection planes always define different
OS spaces. No sum of caps is treated as one OS vector, and no
uniformity as the plane or radius tends to infinity is asserted.

## 2. The exact pair matrix and its Gaussian comparison

For \(e=\{u,v\}\) let \(E_e=\sigma_u\sigma_v-G(u,v)\).
In the original reflection-positive form put
\[
 \mathsf K_a(e,f)=s_a^2\mu[(\theta_aE_e)E_f],\qquad
 \mathsf C_a(u,x)=s_aG(\theta_a u,x).
 \tag{GG5}
\]
Both matrices are positive semidefinite by the actual lattice RP.
For \(f=\{x,y\}\), define
\[
 \begin{split}
 \mathsf K_a^{\rm G}(e,f)
   &=\mathsf C_a(u,x)\mathsf C_a(v,y)
       +\mathsf C_a(u,y)\mathsf C_a(v,x),\\
 \mathsf D_a(e,f)&=\mathsf K_a^{\rm G}(e,f)-\mathsf K_a(e,f)
       =s_a^2D_4(\theta_a u,\theta_a v,x,y).
 \end{split}
 \tag{GG6}
\]
These definitions are invariant under reversing either unordered
pair. They keep GT's diagonal-pair cancellation exactly.
In particular \(\mathsf K_a\) has not been replaced by an
ordered-pair matrix with extra diagonal modes.

The Gaussian comparison has a concrete meaning. The original
finite spin covariance on \(I_a\cup\theta_a I_a\) is positive
semidefinite, hence is the covariance of a finite centered real
Gaussian vector. Its centered quadratic pair reflection matrix,
with normalization \(s_a\), is exactly \(\mathsf K_a^{\rm G}\).
Its positivity also follows from the tensor calculation below.
No assertion about a Gaussian limit of the original field is used
in defining this finite comparison.

For clarity, the covariance lower bound needed below holds for
arbitrary pairs, not only NN pairs. A finite-current proof of the
second Griffiths inequality suffices. For finite even source sets
\(A,B\), fix the labelled combined multigraph \(N\) in the two
current expansions. Its boundary is \(A\mathbin\triangle B\).
The number of two-colourings with first-colour boundary \(S\)
is zero unless each component of \(N\) contains an even number
of vertices of \(S\); otherwise the number is the same for every
such \(S\), since one feasible colouring translates the cycle
space of the labelled multigraph. Taking \(S=A\) can therefore
give no more colourings than \(S=A\mathbin\triangle B\), which
is always feasible. The positive combined-current weights give
\(Z_AZ_B\le Z_{A\triangle B}Z_\varnothing\).
After division, this is \(\operatorname{Cov}(\sigma_A,\sigma_B)\ge0\).
Repeated labels reduce by parity, and the free local limit preserves
the inequality. Together with M13, it yields
\[
 0\le\mathsf D_a(e,f)
 \le\mathsf K_a^{\rm G}(e,f)
 \le2s_a^2\!\left(\sup_{u,x\in I_a}G(\theta_a u,x)\right)^2.
 \tag{GG7}
\]
These are entrywise inequalities only. Section 5 shows why the
corresponding positive-semidefinite order would be false.

### The ordered tensor lift and the exact compression factor

The following larger matrix is used only to analyse the Gaussian
comparison. On \(\ell^2(I_a)\otimes\ell^2(I_a)\), let
\(\mathsf S\) interchange the tensor factors, and set
\[
 \mathsf L_a=(\mathsf C_a\otimes\mathsf C_a)(I+\mathsf S).
 \tag{GG8}
\]
If the eigenvalues of \(\mathsf C_a\) are \(\lambda_1,\ldots,\lambda_n\ge0\),
then \(\mathsf L_a\) has eigenvalues \(2\lambda_i\lambda_j\)
on the symmetric tensors, \(i\le j\), and zero on the
antisymmetric tensors. This follows by applying GG8 to
\(v_i\otimes v_i\) and
\((v_i\otimes v_j\pm v_j\otimes v_i)/\sqrt2\).

Let \(J\delta_{\{u,v\}}=(\delta_u\otimes\delta_v+
\delta_v\otimes\delta_u)/\sqrt2\). Then \(J\) is an isometry
onto the off-diagonal symmetric coordinate subspace, and direct
entry calculation gives
\[
 \boxed{\quad \mathsf K_a^{\rm G}=\tfrac12J^*\mathsf L_aJ.\quad}
 \tag{GG9}
\]
The factor \(1/2\) is essential. The unordered distinct-pair
matrix does not generally have the full list of tensor-product
eigenvalues; it is a compression of that operator. Diagonal
Gaussian quadratic variables cannot be silently reintroduced into
the actual Ising source space, where \(\sigma_u^2-1=0\).

## 3. Uniform Hilbert--Schmidt comparison on the original meshes

The same sampled M0/MMS argument as GT8 gives, with the fixed gap,
\[
 g_{*,a}:=\sup_{u,x\in I_a}G(\theta_a u,x)
       \le C_\eta\mathfrak M a^6/b_a^2.
 \tag{GG10}
\]
Here is the original-mesh detail. Counting pairs inside the M0
platform gives \(\chi(L)\le C\mathfrak M a^3/b_a^2\)
for \(L=\lfloor1/a\rfloor\). For
\(m=\lfloor c_\eta/a\rfloor\le L\), MMS gives
\(G(z)\le G(me_1)\le Cm^{-3}\chi(m)\) whenever
\(\|z\|_\infty\ge m\). Use \(\chi(m)\le\chi(L)\).
If the gap is larger, keep a fixed smaller \(c_\eta\le1/2\).
This proves GG10 for the actual sampled \(a\), with no power
law or interpolation to a nearby unobserved mesh.

It follows that every entry of \(\mathsf C_a\) is at most
\(C_\eta\mathfrak M a^3\), and hence
\[
 \begin{split}
 \operatorname{tr}\mathsf C_a&\le C_{D,\eta}\mathfrak M,\\
 \operatorname{tr}\mathsf K_a
   &\le\operatorname{tr}\mathsf K_a^{\rm G}
    \le\tfrac12\big[(\operatorname{tr}\mathsf C_a)^2
                           +\operatorname{tr}(\mathsf C_a^2)\big]
    \le C_{D,\eta}\mathfrak M^2,\\
 0\le\mathsf D_a(e,f)&\le C_\eta\mathfrak M^2a^6.
 \end{split}
 \tag{GG11}
\]
The first trace comparison uses only the diagonal entries of GG7.
The second follows from GG8--GG9 and positivity. The omitted
diagonal-coordinate tensors could only decrease the trace.

On the other hand, positivity of every summand of GG3 and
\(g\ge\kappa\) on \(D_*\) give
\[
 \sum_{e,f\in\mathcal E_a}\mathsf D_a(e,f)
       \le\kappa^{-4}a^{-6}\varepsilon_a(g).
 \tag{GG12}
\]
Choose one orientation for each unordered pair when comparing
this sum with GG3. It is a sub-sum of the labelled four-source
sum; there is no missing multiplicity or denominator. The ratio
\(s_a^2/b_a^4=a^{-6}\) is exact.

Multiplying GG12 by the largest entry from GG11 now proves
\[
 \boxed{\quad
 \|\mathsf K_a-\mathsf K_a^{\rm G}\|_{\rm op}
 \le\|\mathsf K_a-\mathsf K_a^{\rm G}\|_{\rm HS}
 \le C_{D,\eta,g}\mathfrak M\sqrt{\varepsilon_a(g)}.
 \quad}
 \tag{GG13}
\]
Indeed \(\sum D(e,f)^2\le(\max D)\sum D\).
The factors \(a^6\) and \(a^{-6}\) cancel. This is the
quantitative gain: a single fixed scalar probe controls all
\(O(a^{-12})\) entries in the squared norm of the actual pair
matrix, without a dimension loss. Ordinary entrywise convergence
alone would not give this conclusion.

In particular, a positive fixed-window matrix discrepancy gives
the actual non-Gaussian amplitude certificate
\[
 \varepsilon_a(g)\ge
    C_{D,\eta,g}^{-2}\mathfrak M^{-2}
        \|\mathsf K_a-\mathsf K_a^{\rm G}\|_{\rm HS}^{2}.
 \tag{GG14}
\]
No positive lower bound on this discrepancy is established here.
The constant is for a fixed window. In a distant GT cap,
\(\min_{D_*}g\) may decrease with the shell radius, so GG13
is not a uniform large-radius SCT estimate.

## 4. What the comparison does and does not say about the spectrum

Let \(\delta_a=\|\mathsf K_a-\mathsf K_a^{\rm G}\|_{\rm op}\)
and let \(N_A(t)\) denote the number of eigenvalues of a
positive semidefinite finite matrix \(A\) strictly greater than
\(t\). The variational characterization of its ordered
eigenvalues gives
\( |\lambda_j(\mathsf K_a)-\lambda_j(\mathsf K_a^{\rm G})|\le\delta_a\):
every unit-vector quadratic form changes by at most \(\delta_a\),
and then take the same maxima and minima over subspaces. Thus
\[
 N_{\mathsf K_a}(t+\delta_a)
 \le N_{\mathsf K_a^{\rm G}}(t)
 \le N_{\mathsf K_a}(t-\delta_a),\qquad t>\delta_a.
 \tag{GG15}
\]
Compression and GG9 similarly give, for \(t>\delta_a\),
\[
 N_{\mathsf K_a}(t)
 \le N_{\mathsf K_a^{\rm G}}(t-\delta_a)
 \le\#\{(i,j):i\le j,\ \lambda_i(\mathsf C_a)
                    \lambda_j(\mathsf C_a)>t-\delta_a\}.
 \tag{GG16}
\]
This is a valid one-particle spectral upper comparison for the
original retained dimension. There is no claim that the compressed
Gaussian eigenvectors coincide with simple tensor products, or
that its eigenvalues are all of those products.

At a fixed positive threshold with a specified spectral buffer,
GG13 makes these comparisons useful whenever the one-probe
deficit tends to zero. At the original moving GT threshold
\(\ell_a=a\zeta_a^2\), a sufficient condition just for
\(\delta_a=o(\ell_a)\) at fixed radius is
\[
       \varepsilon_a(g)=o(a^2\zeta_a^4).
 \tag{GG17}
\]
The condition \(\varepsilon_a(g)\to0\) alone supplies no such
rate. Even \(\delta_a=o(\ell_a)\) does not imply stability of
the sharp projector at that same threshold if eigenvalues can
cross it. For example the positive scalar matrices \(t\) and
\(t+\delta\), with the strict-cut convention at \(t\), have
arbitrarily small difference but distinct projectors.

Most importantly, GG15--GG17 do not control GT14's actual signed
stress vector \(t_e=s_a\mu[T_a^0(H)E_e]\). Raw stress norms
can grow with the inverse mesh, and the source/stress projection
problem includes that vector, its source derivatives and the
original cap geometry. The old GT29 rank-one obstruction still
applies to conclusions drawn from a trace or count alone.
No Gaussian comparison is substituted into the physical Ward
identity in this manuscript.

## 5. Exact NN failure of positive-semidefinite domination

This example is a finite free NN graph embedded in \(\mathbb Z^3\),
not the original infinite critical lattice. Its sole role is to
test the proposed universal matrix inequality.

Take the six sites \((x,y,0)\), \(x\in\{0,1\}\),
\(y\in\{0,1,2\}\), and all seven NN edges between them,
with zero field and \(t=\tanh\beta=1/2\). Reflect through
\(x=1/2\). Label the three left sites \(0,1,2\), and use
the actual unordered source pairs \(01,02,12\), with \(s_a=1\).
The high-temperature even-subgraph polynomial is
\(1+2t^4+t^6=73/64\): there are the empty graph, the two
four-edge squares, and their six-edge symmetric difference.
The resulting two-point reflection matrix and internal correlations
are
\[
 \mathsf C=\frac1{146}
 \begin{pmatrix}88&74&52\\74&97&74\\52&74&88\end{pmatrix},
 \qquad (G_{01},G_{02},G_{12})=\frac1{73}(44,28,44).
 \tag{GG18}
\]
The four-spin reflection matrix before centering is
\(73^{-1}\begin{pmatrix}37&26&28\\26&28&26\\28&26&37\end{pmatrix}\).
Subtracting the internal pairing and applying GG6 gives
\[
 \begin{split}
 \mathsf K&=\frac1{5329}
  \begin{pmatrix}765&666&108\\666&1260&666\\108&666&765\end{pmatrix},\\
 \mathsf K^{\rm G}&=\frac1{5329}
  \begin{pmatrix}3503&2590&2630\\2590&2612&2590\\2630&2590&3503\end{pmatrix},\\
 \mathsf D&=\frac1{5329}
  \begin{pmatrix}2738&1924&2522\\1924&1352&1924\\2522&1924&2738\end{pmatrix}.
 \end{split}
 \tag{GG19}
\]
Both Gram matrices are positive semidefinite by the preceding
reflection argument. Every entry of \(\mathsf D\) is positive.
Nevertheless, for \(v=(1,-3,1)\),
\[
                 v^T\mathsf Dv=-400/5329<0.
 \tag{GG20}
\]
Thus \(\mathsf K\preceq\mathsf K^{\rm G}\) is false for
this genuine ferromagnetic NN reflection problem. Signed source
coefficients cannot use GG7 as a positive-semidefinite inequality.

The new reproducible check
[check_gaussian_gram_ladder.py](../code/check_gaussian_gram_ladder.py)
enumerates all 128 high-temperature edge subsets using exact
fractions. Independently it enumerates all 64 spin configurations
with integer weight \(3^{\#\text{agreeing edges}}\), since
\(e^{2\beta}=3\). All 64 parity correlations agree exactly.
The complete output is
[gaussian-gram-ladder-check.json](gaussian-gram-ladder-check.json).
There is no numerical estimate of \(\beta_c\), Monte Carlo,
or rerun of an old checker. The finite example does not refute
a model-specific stronger property of the infinite critical state;
it shows that the general Ising sign and RP statements used in
GG7 cannot supply that property.

An initial four-cycle calculation gave a negative direction only
after adding diagonal ordered-pair variables. That calculation
was insufficient for GT's actual source space and was not used
as the witness. The six-spin example removes that defect by
using only the three original distinct unordered pairs.

## 6. Converse: separated windows detect every surviving deficit

This section adds precisely the pointwise power premise GT10:
\[
 b_a=ca^{3-\Delta},\quad c>0,\quad\tfrac12<\Delta<1,
 \qquad G(z)\le C_G(1+\|z\|_\infty)^{-2\Delta}.
 \tag{GG21}
\]
It may be assumed directly on the original state. Alternatively,
when M0 with this same pure power holds on **all** sufficiently
small real meshes, the owned bubble Theorem 4.1 obtains it from
MMS. Sampled M0 on an arbitrary sparse mesh set is not silently
promoted to that pointwise estimate.

### An integrable density bound, without an assumed field limit

Let \(Q_{a,u}=au+[0,a)^3\). Spread the nonnegative atomic
measure in GG3 uniformly over the product cells
\(\prod_iQ_{a,x_i}\). Its density is
\[
 F_a(\mathbf y)=b_a^4a^{-12}
           \prod_i g(ax_i)D_4(\mathbf x),
      \qquad y_i\in Q_{a,x_i}.
 \tag{GG22}
\]
Its total integral is exactly \(\varepsilon_a(g)\).
The Wick bound and GG21 give a common integrable majorant
\[
 \begin{split}
 0\le F_a(\mathbf y)&\le H(\mathbf y),\\
 H(\mathbf y)&=C_N\prod_{i=1}^4(1+|y_i|)^{-N}
   \sum_{\rm Wick}|y_i-y_j|^{-2\Delta}|y_k-y_l|^{-2\Delta}
                  \in L^1(\mathbb R^{12}),
 \end{split}
 \tag{GG23}
\]
with, for example, \(N>6\); values on the pair diagonals can be
set to infinity. To verify the scale, each covariance is at most
\(C a^{2\Delta}(a+|ax_i-ax_j|)^{-2\Delta}\), while
\(b_a^4a^{-12}=c^4a^{-4\Delta}\). The powers cancel.
For points in the same assigned cells,
\(|y_i-y_j|\le C(a+|ax_i-ax_j|)\), giving the stated upper
bound even on coincident lattice labels. The Schwartz envelope
of \(g(ax_i)\) is uniform for \(a\le1\).
Each Wick summand factors into two two-variable integrals.
Near its diagonal \(2\Delta<3\) gives local integrability;
away from the diagonal the displayed envelopes are integrable.
This proves GG23, including tails.

Fix \(q>0\). From the integrability of \(H\), choose a fixed
large cube \([-R,R]^3\) so that the total mass of tuples
with a sampled point outside it is less than \(q/2\) for all
sufficiently small \(a\). The relevant product cells are
outside a cube smaller by at most one, which can be allowed
when choosing \(R\).
Next choose \(\eta>0\) small so that the mass of tuples with
\[
       |(ax_i)_1-(ax_j)_1|\le8\eta
       \quad\hbox{for some }i<j
 \tag{GG24}
\]
is less than \(q/2\) for all sufficiently small \(a\).
Indeed their product cells lie in the same coordinate-tie
bands enlarged by \(2a\); these bands decrease to a finite
union of Lebesgue-null hyperplanes as \(\eta\downarrow0\).
Absolute continuity of the integral of \(H\) proves this
claim. No rate in \(\eta\), continuum correlator, or interchange
of an unknown field limit is required.

Every remaining sampled tuple has four distinct first coordinates
whose successive gaps exceed \(8\eta\). Between its second
and third ordered first coordinates lies a member \(h\) of a
fixed finite grid \(\mathcal H\subset[-R,R]\) of spacing at
most \(\eta\), with two points to each side and all four at
distance at least \(2\eta\) from the plane \(x_1=h\).
Only the existence of this middle plane is used.

For each \(h\in\mathcal H\), choose fixed nonnegative smooth
compact functions \(f_h^-\) and \(f_h^+\), dominating \(g\)
on respectively the left and right parts of the cube at distance
at least \(2\eta\) from the plane. Their supports lie at
distance at least \(\eta\) on their respective sides.
Such functions follow from smooth cutoffs equal to one on the
specified compact sets. Choose the legal bond plane \(h_a\)
nearest \(h\), so \(|h_a-h|\le a/2\).
One fixed bounded set \(D_h\) on the left, with a fixed gap
at least \(\eta/2\), contains the left support and every
reflection of the right support for all sufficiently small \(a\).
Use exactly GG4--GG6 for this \(D_h,\theta_{a,h}\).

For its unordered pairs set
\[
 \begin{split}
 \alpha_{a,h}(\{u,v\})&=2a^3 f_h^-(au)f_h^-(av),\\
 \beta_{a,h}(\{u,v\})&=2a^3 f_h^+(a\theta_{a,h}u)
                                  f_h^+(a\theta_{a,h}v).
 \end{split}
 \tag{GG25}
\]
Their Euclidean norms are uniformly bounded by fixed constants,
as in GT5, since the supports are bounded and the functions are
uniformly bounded. Reflection of the right test is evaluated on
the actual lattice; its \(O(a)\) displacement is not discarded.
With the orientation of GG6, the nonnegative pairing
\(\beta_{a,h}^T\mathsf D_{a,h}\alpha_{a,h}\) is exactly the
four-source deficit sum with two distinct left labels and two
distinct right labels weighted by these four tests. Both
unordered-pair factors of two are supplied by GG25.

By positivity, this pairing bounds the good tuples separated
by that plane after assigning two fixed labels to each side.
There are six assignments of two of the four labels to the
left; symmetry of \(D_4\) makes their sums equal. Summing over
the finite grid may overcount, which is harmless for an upper
bound. The discarded mass is below \(q\). Therefore, for all
sufficiently small original meshes,
\[
 \boxed{\quad
 \varepsilon_a(g)\le q+
       6\sum_{h\in\mathcal H}
          \beta_{a,h}^T\mathsf D_{a,h}\alpha_{a,h}
 \le q+C_{q,g}\sum_{h\in\mathcal H}
                       \|\mathsf D_{a,h}\|_{\rm op}.
 \quad}
 \tag{GG26}
\]
Internal coincident pairs excluded by GG4 cause no loss in this
step: every good tuple has distinct first coordinates. They
were already included in the discarded mass controlled by
GG23--GG24. No Gaussian diagonal variance is substituted for
their exact Ising cancellation.

### Equivalent criteria and the surviving positive alternative

Under M0 and GG21, for any original mesh set accumulating at
zero, the following are equivalent along that same set:

1. \(\varepsilon_a(g)\to0\) for one fixed everywhere positive
   Schwartz \(g\).
2. For every fixed separated coordinate-reflection window GG4,
   \(\|\mathsf K_a-\mathsf K_a^{\rm G}\|_{\rm HS}\to0\).
3. For every such fixed window,
   \(\|\mathsf K_a-\mathsf K_a^{\rm G}\|_{\rm op}\to0\).

The implication 1 to 2 is GG13; 2 to 3 is immediate; 3 to 1
follows by taking the mesh limit in GG26 for a fixed \(q\),
and then \(q\downarrow0\). The finite windows chosen for
GG26 need not be the six particular distant SCT caps.
Vanishing only in those six caps is not the converse premise.

Combining with the already proved LY criterion gives the same
equivalence with Gaussian approximation of all fixed Schwartz
mixed moments, all finite-source entire generating functions,
and the LY bounded-Lipschitz distance in its specified common
Hilbert realization. The Gaussian field at each mesh retains
the original covariance; no convergence of that covariance is
assumed here. This invocation of LY is a reuse of its theorem,
not a second proof of Lee--Yang or of whole-field tightness.

If instead \(\varepsilon_a(g)\ge\varepsilon_0>0\) along a
sequence, choose \(q=\varepsilon_0/2\) in GG26. A fixed
finite list of actual windows then satisfies
\[
      \max_{h\in\mathcal H}\|\mathsf D_{a,h}\|_{\rm op}
                   \ge c_{g,\varepsilon_0}>0
 \tag{GG27}
\]
on all sufficiently small members of that sequence. At least
one fixed window has that lower bound on a subsequence.
There is no claim that the same single window has a lower
bound on every mesh. This is a necessary spectral certificate
for a non-Gaussian field limit in the target moment class,
not a proof that such a certificate exists.

## 7. Sources, independent derivation, and failure record

The current repository guide was read completely; its blob is
0f0b092d419aeb62b1cccce22a8c66929b38e05a. ENTRY (472 LF),
input/problem.md (18 LF) and input/README.md (23 LF) were read
completely at this batch's baseline. The 298 owned baseline
files were byte-identical to the latest published owned tree.
No shared instruction or another unit was modified.

The operative inherited inputs and their actual read scopes are:

| Source | Scope used in this manuscript | Baseline Git blob |
|---|---|---|
| [GT](gram-stress-response.md) | Full 737-line current manuscript freshly read; unordered physical normalization, sampled MMS trace, actual cutoff/vector and retained-stress limitation | 83a6ad842895e50aa3177008988a791f42a38f09 |
| [M](moment-transfer.md) | Full 250-line manuscript freshly read; exact same-mesh bump transfer, finite labelled-current pairing inequality, fixed-mesh absolute convergence | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e |
| [LY](lee-yang-history-criterion.md) | Full proof authored and complete 598-line nonauthor review read in batch 14, unchanged; lines 1--190 freshly read here; use the positive probe and the already reviewed full-field equivalence | d52eeb0590d7eadca6c9d28e588f1c6ee11d5e0a |
| [SP](source-pair-response.md) | Complete proof and review read in the earlier SP/LY work, unchanged; lines 199--320 freshly read here; all-label sign, including exact coincidence cancellation | eb56daf5ed8006712e83bbf71421c4c724e27535 |
| [Bubble](bubble-from-spin-normalization.md) | Sections 1--4, including the full Theorem 4.1 proof, freshly read; same-mesh susceptibility/MMS versus additional full-mesh power distinction | eb93f67f9ac9c5d2f8b654d1fbc4fe63dc6b042f |
| [DS](deletion-stability-response.md) | Lines 1--190 freshly read to check the stated NN covariance scope; its NN restriction is not silently used for arbitrary pair indices, whose finite-current proof is given in Section 2 | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 |

The fixed primary MMS source was freshly opened:
H. Duminil-Copin and R. Panis, *New lower bounds for the (near)
critical Ising and phi-four models' two-point functions*,
[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
version 10 January 2025. The returned lines 0--158 were read,
including the actual NN/free definition (1.1)--(1.3), the norm
convention and MMS/axis monotonicity in footnote 1. Those are
the only external estimates adopted by this manuscript. Its
new near-critical lower-bound statements were seen as leads,
but their complete proofs were not adopted as new inputs here.
No conclusion about a critical exponent is inferred from them.

An attempted open of arXiv:2112.04248v2 HTML was disabled and
yielded no paper text; no result was adopted from that retrieval.
A mistaken local field-transport filename returned a missing-file
result before the actual paths were located; it supplied no
premise. An aggregate source-read output was clipped; the
affected GT ending, SP passage and Bubble beginning were
retrieved separately before the above read scopes were recorded.

Root independently selected and derived GG1--GG27 after the
three other branches had received their separate tasks. No
concurrent branch supplied a derivation for this manuscript.
Their scalar-stress classification, near-pair frame deletion,
and macroscopic FK restoration work are not mathematical inputs.
The full nonauthor reviewer must be identified separately after
freezing this manuscript. The new six-spin exact computation
is supporting finite algebra, not an independent proof vote
for the general estimates.

The remaining useful alternatives are now concrete: prove a
positive fixed-window spectral discrepancy (hence a one-probe
non-Gaussian amplitude), or prove an actual signed retained-stress
bound with its complete source derivatives. GG13 by itself does
neither. Local matrix signs, a Gaussian tensor-product count,
or fixed-source Gaussian approximation cannot be promoted to
compact Ward, nonzero stress normalization, all-mesh uniqueness,
smooth separated kernels, clustering, or finite-admissible SCT
covariance. The original full problem remains open.
