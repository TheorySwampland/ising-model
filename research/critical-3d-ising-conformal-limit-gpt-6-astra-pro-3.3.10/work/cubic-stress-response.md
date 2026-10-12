# Cubic scalar counterterms and removal of contact pairs from the retained stress

**Unit:** Ising 3.3.10. **Batch:** 15, 2026-10-12 UTC.  
**Author:** /root/gram_response.  
**Read baseline:** 130f3e61688ddd472afa8d188106836ecd306800.  
**Owned baseline tree:** 693ed8d0d70b38c687e1b3cd7775e3e4810446ca.  
**Status:** CS1--CS33 and the complete manuscript passed the
[full nonauthor review](cubic-stress-response-review.md) by
/root/variance_loss, with no mathematical or textual change requested.
The reviewed mathematical freeze is
059c585c7561ab3977224f53bf2d05675a130135, 38,339 B / 887 LF.
The author read all 712 LF of that review before this status update.
Only the status and appended review provenance changed after freeze;
the original mathematical, source and failure body is unchanged.
Author readback is not an additional independent review.

## 0. New information about the actual retained stress

This note has two results in the original critical free NN Ising state.

First, a tracefree rank-two tensor obtained as a finite linear combination
of translates of actual cubic scalar local records has an equivalent
coefficient template with vanishing zeroth and first moments.
The scalar records must individually transform on their specified
cubic-invariant center cosets. The proof constructs that template by
finite group averaging; it never assumes that a representation by
several local records is unique. Thus the complete fixed bounded class
is covered by the already proved RG improvement theorem.
The original tracefree tensor \(\widetilde Q^0\) has a nonzero
translation coinvariant and
cannot itself have such a finite scalar-record representation.
That last nonzero statement is algebraic, not an OS or Ward lower bound.

Second, the original normalized quadratic Gram frame carried by source
pairs of physical separation at most \(\delta\) has operator norm at most
\(C(\delta+a)^3\), under sampled M0 plus MMS, or separately after the
GT10 radius normalization. This is a bound for a positive frame
suboperator, not for the orthogonal projection onto its span.
A spectral perturbation argument pays its effect on the actual raw
retained stress. At a preselected hard threshold there is a rigorous
buffered comparison. Selecting a threshold inside the original
factor-two band gives an actual spectral gap and a same-threshold
comparison.

One explicit all-real-mesh choice is
\[
 \zeta_a=(\log(2/a))^{-1/2},\qquad
 \delta_a=a^{11/12},\qquad
 a\zeta_a^2w_R^2\le\ell_{a,R}\le2a\zeta_a^2w_R^2 .
\tag{CS1}
\]
For that choice, the full four-source-derivative retained stress norms
before and after removing these pairs differ by at most
\[
 C A_RR^{1/2}a^{1/4}[\log(2/a)]^2.
\tag{CS2}
\]
The original stress, spin law, complete coefficient caps and physical
component centers stay in this estimate. The two retained norms have
identical mesh-first inner limsups for the selected threshold, including
infinite values and the correctly ordered uniform source-family version.
The complete signed two-field SCT response can also be reconstructed
from the remaining retained pairs, with an independently paid error.

No bound on the remaining retained stress is proved. In particular,
the algebraic scalar classification, contact-pair deletion and a
spectral gap chosen for an auxiliary cutoff do not establish GT27.
The full fixed-normalization, all-real-mesh, non-Gaussian conformal
scaling-limit problem remains open.

## 1. Original object, complete profiles and paid input

Throughout,
\[
 \mu=\mu_{\beta_c}^{\rm f},\quad \beta=\beta_c,\quad
 G(x,y)=\mu(\sigma_x\sigma_y),\quad
 \Phi_a(f)=b_a\sum_xf(ax)\sigma_x,\quad b_a\ne0.
\tag{CS3}
\]
This is the prescribed zero-field, unit-coupling nearest-neighbor model.
Finite local spin expressions are evaluated in its free-box infinite
limit before any spectral selection or mesh limit.

For \(s=(i,j)\), \(i\le j\), set
\(\delta_{ii}=0\), \(\delta_{ij}=(e_i+e_j)/2\) for \(i<j\),
and \(\nu_{ii}=1,\ \nu_{ij}=2\). The actual tensor is
\[
\begin{split}
 Q^0_{ii}(x)&=\frac{\beta}{2}(1-\sigma_{x-e_i}\sigma_{x+e_i}),\\
 Q^0_{ij}(x+\delta_{ij})
 &=\frac{\beta}{2}
   (\sigma_{x+e_i}\sigma_{x+e_j}-\sigma_x\sigma_{x+e_i+e_j}),\\
 T_a^0(H)&=\sum_s\nu_s\sum_{x\in\mathbb Z^3}
 H_s(a(x+\delta_s))\widetilde Q_s^0(x).
\end{split}
\tag{CS4}
\]
The diagonal tilde is the original pointwise tracefree projection.
There is no extra \(a^3\) in the raw contraction.
All coefficients below are pointwise tracefree on the common
diagonal vertex grid. Cubic symmetry therefore gives \(\mu T_a^0(H)=0\).

Use the original six SK coefficient caps, common compact source
cube \(Q^2\), cutoff \(\rho\), and legal planes \(\theta_\gamma\).
For sufficiently large fixed \(R\), all source endpoints and all
stress endpoints are strictly separated by their cap's plane, with
physical gap at least \(c_0R\). The cap multiplier \(w_\gamma(u)\)
is fixed independently of the six source coordinates \(Y=(y,z)\).
Write \(\mathbb H^\gamma=w_\gamma\mathbb H\).

We use the complete smooth coefficient hypothesis
\[
 \max_{\substack{|\alpha|\le4\\0\le j\le2}}
 R^j\|D_u^j\partial_Y^\alpha\mathbb H\|_\infty\le C A_R.
\tag{CS5}
\]
The exact recentered kernel SK22 is
\[
 \mathbb H_{\rm rec}^\epsilon(u;y,z)
 =\frac{f(y)g(z)}2\bigl[
 F_R^\epsilon(u-c)-F_R^\epsilon(u-y-z+c)\bigr],\qquad
 \epsilon\in\{0,a\}.
\]
Its corrected and continuous versions, both SK30 pieces,
every fixed center term and the entire Taylor
remainder are retained. The reviewed RG23 supplies respectively
\(A_R=C_{f,g}|p|\), \(C_{k,f,g}|p|R^{-2k}\), and
\(C_{N,f,g}|p|R^{-2N}\), with the actual midpoint cosets.

The already paid full tensor coordinate OS estimate, including its
two-normal and diagonal inputs, gives
\[
\begin{split}
 \mathcal U_{a,4}^\gamma(\mathbb H)^2
 &=\sum_{|\alpha|\le4}\int_{Q^2}
  \|\theta_\gamma T_a^0(
          \partial_Y^\alpha\mathbb H^\gamma(\cdot;Y))\|_{\theta_\gamma}^2\,dY,\\
 \mathcal U_{a,4}^\gamma(\mathbb H)
 &\le C a^{-1/2}R^{1/2}A_R .
\end{split}
\tag{CS6}
\]
This is GT20 with DO24 and the complete SK source Sobolev count.
The frame argument below applies CS6 only to the original local tensor.
It does not assign a local Dirichlet form to a projected spin polynomial.
The stronger second spatial derivative in CS5 is used only when applying RG.

## 2. Scalar records, genuine centers and a constructive classification

### 2.1 The center and covariance hypotheses

Let \(\mathcal O\) be the 48 signed permutation matrices of \(\mathbb Z^3\).
For \(A\in\mathcal O\), write
\(Ae_i=\epsilon_i e_{\pi(i)}\). If \(s=(i,j)\), let \(As\) denote
the corresponding unordered component and
\(\chi_A(s)=\epsilon_i\epsilon_j\), with \(\chi_A(ii)=1\).
The actual component anchor shift is
\[
 n_A(s)=A\delta_s-\delta_{As}\in\mathbb Z^3.
\tag{CS7}
\]
In particular, a sign reversal on a plaquette component changes
its integer anchor. That shift is part of the tensor transformation.

Choose finitely many bounded spin-even local records \(B_{\ell,x}\),
each an integer translate of one fixed record. It is an actual scalar
with a specified center \(x+\eta_\ell\) if
\[
 A\eta_\ell-\eta_\ell\in\mathbb Z^3,\qquad
 \mathscr U_A B_{\ell,x}
 =B_{\ell,Ax+A\eta_\ell-\eta_\ell}
 \quad(A\in\mathcal O).
\tag{CS8}
\]
Here \(\mathscr U_A\) acts on the original spins by
\(\mathscr U_A\sigma_x=\sigma_{Ax}\).
The scalar label \(\ell\) is unchanged.
Modulo an integer shift, the possible individual invariant cosets
are the vertex coset and the cube-center coset:
coordinate sign changes force \(2\eta_{\ell,i}\in\mathbb Z\);
coordinate permutations make all three fractional parts equal.
Keeping \(\eta_\ell\) explicitly also covers the cube-center anchor shifts.

A collection of bond- or face-orientation records whose labels are
permuted by the group is not assumed to satisfy CS8.
Such a nontrivial multiplet is outside the scalar hypothesis here.

Take finite coefficient templates, possibly nonunique,
\[
 I_s(a(x+\delta_s))
   =\sum_{\ell,z}c_{s\ell}(z)B_{\ell,x+z}.
\tag{CS9}
\]
Its raw contraction uses exactly
\(I_a(H)=\sum_s\nu_s\sum_xH_s(a(x+\delta_s))
 I_s(a(x+\delta_s))\), with no volume factor.
Assume that the resulting actual local spin functions are tracefree
at each vertex and satisfy
\[
 \mathscr U_A I_s(a(x+\delta_s))
   =\chi_A(s)\,
 I_{As}\bigl(a(Ax+n_A(s)+\delta_{As})\bigr).
\tag{CS10}
\]
One may impose these as polynomial identities or as \(\mu\)-almost-sure
identities. The latter imply the former for finite local functions:
the single-site DLR conditional probability of either spin value is
at least \(p_*=(1+e^{12\beta})^{-1}>0\).
Successive conditioning gives positive probability for every pattern
on every finite spin set. A finite Walsh polynomial vanishing almost
surely therefore has every coefficient zero.

### 2.2 Constructing an equivariant template without uniqueness

For each component and seed introduce the physical relative offset
\[
 v=z+\eta_\ell-\delta_s,\qquad
 C_{s\ell}(v)=c_{s\ell}(z),\quad
 v\in\mathbb Z^3+\eta_\ell-\delta_s.
\]
The finite template action is
\[
 (\mathcal R_A C)_{As,\ell}(Av)
   =\chi_A(s)C_{s\ell}(v).
\tag{CS11}
\]
The coset conditions in CS7--CS8 ensure that this is a legal template
on the same actual grids. Direct substitution of CS8 proves that
the map from templates to local spin functions intertwines this
action with the tensor transformation in CS10.
Explicitly, if \(\mathcal L\) denotes that map and
\(u\in a(\mathbb Z^3+\delta_s)\),
\[
 \mathcal L(\mathcal R_A C)_{As}(Au)
 =\chi_A(s)\mathscr U_A\mathcal L(C)_s(u)
 =\mathcal L(C)_{As}(Au).
\]
Consequently CS10 says that every \(\mathcal R_A C\) represents
the same tensor \(I\), even when the representation has a kernel.

Average the templates and then project the diagonal trace:
\[
 \overline C=\frac1{48}\sum_{A\in\mathcal O}\mathcal R_A C,
 \qquad
 C^\sharp_{ii,\ell}(v)
 =\overline C_{ii,\ell}(v)
       -\frac13\sum_j\overline C_{jj,\ell}(v),
 \qquad
 C^\sharp_{ij,\ell}=\overline C_{ij,\ell}\quad(i<j).
\tag{CS12}
\]
The diagonal grids have the same \(\delta_{ii}=0\), so this
trace projection is defined at each identical relative offset.
It commutes with the group action. Since the original tensor
is tracefree, it changes no resulting spin function.
Thus \(C^\sharp\) represents exactly \(I\), is coefficientwise
equivariant, and has a coefficientwise zero diagonal trace.

All supports remain finite: they lie in a finite union of rotated
original relative supports, followed by the fixed anchor offsets.
The total coefficient variation is bounded by a fixed numerical
multiple of the original one. For a bounded family on one fixed
support, this construction stays in one fixed bounded family.
It does not create a support growing with the mesh.

Let \(M_{s\ell}=\sum_v C^\sharp_{s\ell}(v)\).
A reversal of one of the two off-diagonal coordinates gives
\(M_{ij,\ell}=-M_{ij,\ell}\), so all off-diagonal moments vanish.
Coordinate permutations make the three diagonal moments equal,
and their trace is zero. Hence every \(M_{s\ell}=0\).

Full inversion has \(\chi_{-I}(s)=1\) and gives
\(C^\sharp_{s\ell}(-v)=C^\sharp_{s\ell}(v)\).
Its first relative moment vanishes. Returning to the integer
translation coefficients therefore gives
\[
 \boxed{\qquad
 \sum_z c^\sharp_{s\ell}(z)=0,\qquad
 \sum_z z_k c^\sharp_{s\ell}(z)=0
       \quad(k=1,2,3).
 \qquad}
\tag{CS13}
\]
Indeed \(z=v-\eta_\ell+\delta_s\); the offset multiplies the
already vanishing zeroth moment. This is the exact RG4 condition.

It follows from the complete reviewed RG theorem that every tensor
in CS9--CS10, for fixed bounded data, has the same improvement bounds:
\[
\begin{array}{c|c}
\text{premise}&
 \|\theta_\gamma I_a(H^\gamma)\|_{\theta_\gamma}\\ \hline
\text{original critical IR}&C A_R\\
\text{same-sampled M0 and MMS}&
 C\mathfrak M(a^5/b_a^2)RA_R\\
\text{GT10 pointwise power}&
 C a^{2\Delta-1}R^{1-2\Delta}A_R .
\end{array}
\tag{CS14}
\]
All six caps, their commutators, full record collars and the
four-source-derivative version remain as in RG.
The second row vanishes only when \(a^5/b_a^2\to0\) on those
same meshes. The third row vanishes for \(\Delta>1/2\), with
GT10's exact assumptions stated in Section 4 below.
The group argument supplies none of those analytic premises.

### 2.3 Why the original template cannot simply be declared unique

There is an actual finite local witness. Let \(B_{1,x}\) be the
six-bond scalar energy RG29, let
\(A(\pm e_j)=1/6\), and set \(B_{2,x}=\sum_zA(z)B_{1,x+z}\).
Both records satisfy CS8 with vertex centers.
Use the identity \(B_2-A*B_1=0\) as component 11, its negative
as component 22, and zero in all other components.
The resulting tensor is identically zero and hence covariant and
tracefree. Its original separate coefficient zeroth moments include
\(-1\) and \(1\), so they do not satisfy CS13.

The averaging construction produces an equivalent admissible
template. It never identifies the original coefficients with it.
This example also explains why scalar-record relations must be
handled in the actual spin algebra, including \(\sigma_x^2=1\).

## 3. The original stress has a nonzero translation coinvariant

Let \(\mathscr P_{\rm even}\) be the space of finite spin-even Walsh
polynomials, modulo constants. For a nonempty even finite spin set
\(S\), write \([S]\) for its orbit under integer translations.
These orbits form a formal basis. For the unique finite Walsh
expansion \(F=\sum_S f_S\sigma_S\), define
\[
 \Pi_{\rm tr}F
 =\sum_{[S]\ne[\varnothing]}
       \left(\sum_{S'\in[S]} f_{S'}\right)e_{[S]}.
 \qquad
 \Pi_{\rm tr}(\tau_zF)=\Pi_{\rm tr}F.
\tag{CS15}
\]
Every displayed sum is finite. A finite nonempty set has no
nonzero translation period, and distinct Walsh sets remain
distinct functions on the finite spin cube. The DLR observation
above ensures that a local almost-sure identity is a formal identity,
so this map is well-defined on the actual local functions.
The quotient map itself need not be injective.

Any representation satisfying the zeroth part of CS13 has
\(\Pi_{\rm tr} I_s=0\), separately for every component:
translation removes \(z\), leaving its coefficient sum.
For two-spin sets let \(e_r=e_{\{0,r\}}\), with \(e_r=e_{-r}\).
Different displacement directions modulo this sign are different
translation classes. Directly from CS4,
\[
\begin{split}
 \Pi_{\rm tr}\widetilde Q^0_{ii}
   &=-\frac{\beta}{2}
       \left(e_{2e_i}-\frac13\sum_k e_{2e_k}\right)\ne0,\\
 \Pi_{\rm tr} Q^0_{ij}
   &=\frac{\beta}{2}(e_{e_i-e_j}-e_{e_i+e_j})\ne0
       \qquad(i<j).
\end{split}
\tag{CS16}
\]
Thus no tensor identity representing this \(\widetilde Q^0\) by the finite
scalar-record class of Section 2 exists.
This excludes more than one chosen Hessian formula.

The quotient identifies translations, not rotations.
It is not a Hilbert space of reflected states.
A nonzero class need not have a nonzero OS limit or a Ward amplitude.
Also a prescribed global contraction can have cancelling coefficient
sums even when each local tensor component has a nonzero class.
No claim about such a contraction follows from CS16 alone.
Its role is to identify a genuine local angular tensor component
that the scalar classification cannot eliminate.

## 4. Actual quadratic frame and its close-pair suboperator

Fix a mesh and one original cap plane.
Let \(I_a=\{u:\rho(au)\ne0\}\), with \(|I_a|\le C_\rho a^{-3}\),
and let \(\mathcal E_a\) be its unordered distinct pairs.
In this cap's original OS space put
\[
 E_e=\sigma_u\sigma_v-G(u,v),\quad
 d_a=b_a^2a^{-3},\quad B_e=d_a[E_e]_\theta,
 \quad
 J\alpha=\sum_e\alpha_eB_e,
 \quad
 \mathsf F=JJ^*=\sum_e |B_e\rangle\langle B_e|.
\tag{CS17}
\]
The notation \(|B\rangle\langle B|\) denotes
\(V\mapsto B(B,V)_\theta\), with the inner product linear in
its second slot. In every ordinary spin expectation, the specified
representative of \(B_e\) is \(d_aE_e\).
The finite matrix \(J^*J\) is exactly GT3's
\(\mathsf K=d_a^2\mathsf G\).
If \(v\) is a unit eigenvector with
\(\mathsf K v=\lambda v\), \(\lambda>0\), then
\(Jv/\sqrt\lambda\) is a unit eigenvector of \(\mathsf F\)
with eigenvalue \(\lambda\). Conversely all positive frame
eigenvalues arise this way. Thus \(1_{(\ell,\infty)}(\mathsf F)\)
is exactly the actual retained OS projection in GT.
No matrix with different spin moments is introduced.

For \(0<\delta\le1\), remove the index set
\[
 \mathcal D_{a,\delta}
   =\{\{u,v\}\in\mathcal E_a:
                         a\|u-v\|_\infty\le\delta\},
 \qquad
 \mathsf E_\delta=\sum_{e\in\mathcal D_{a,\delta}}
                        |B_e\rangle\langle B_e|,
 \qquad
 \mathsf F_\delta=\mathsf F-\mathsf E_\delta\succeq0.
\tag{CS18}
\]
This removes source-pair columns from \(J\), giving the principal
submatrix on the remaining pairs as its Gram matrix.
It removes no Ising spin, bond, coupling or current history.
The operator inequality in CS18 is exact.

Let
\[
 g_{a,R}=\sup_{u,v\in I_a}G(\theta_\gamma u,v),\qquad
 \eta_{a,\delta}=\delta+a,\qquad
 \mathfrak b_{a,R}=b_a^2a^{-6}g_{a,R}.
\]
GT6's original four-label inequality gives
\[
 \|B_e\|_\theta^2\le2d_a^2g_{a,R}^2,\qquad
 |\mathcal D_{a,\delta}|
 \le C_\rho a^{-3}(1+\delta/a)^3
 \le C_\rho a^{-6}\eta_{a,\delta}^3.
\]
Consequently,
\[
 \boxed{\quad
 \operatorname{tr}\mathsf F\le C_\rho\mathfrak b_{a,R}^2,\qquad
 0\le\|\mathsf E_\delta\|
 \le\operatorname{tr}\mathsf E_\delta
 \le C_\rho\mathfrak b_{a,R}^2\eta_{a,\delta}^3.
 \quad}
\tag{CS19}
\]
This calculation keeps the original centered diagonal cancellation:
pairs with \(u=v\) were zero vectors and were never counted.

Here are the distinct actual input regimes:
\[
\begin{array}{c|c|c}
\text{premise}&w_R&
       \mathfrak b_{a,R}/w_R\ \text{upper bound}\\ \hline
\text{critical IR only}&R^{-1}&C b_a^2a^{-5}\\
\text{same-sampled M0 and MMS}&1&C\mathfrak M\\
\text{GT10 normalization and pointwise power}&R^{-2\Delta}&C .
\end{array}
\tag{CS20}
\]
For M0 use the single original radius \(\lfloor1/a\rfloor\)
in GT8 and choose \(R_0\) so the geometric gap exceeds that radius.
No interpolation to unsampled meshes is used.
The pointwise row separately assumes
\(b_a=ca^{3-\Delta}\), \(1/2<\Delta<1\), and
\(G(z)\le C(1+\|z\|_\infty)^{-2\Delta}\).
The IR row alone does not give the uniform frame budget used below.

In either of the last two rows, define separately in each cap
\[
 \mathsf A^\gamma=w_R^{-2}\mathsf F^\gamma,\qquad
 \mathsf A_\delta^\gamma=w_R^{-2}\mathsf F_\delta^\gamma,\qquad
 \mathsf D_\delta^\gamma=w_R^{-2}\mathsf E_\delta^\gamma.
\]
There are constants \(L_0,L_1\), independent of \(a,R,\gamma\),
such that
\[
 \sum_{\gamma=1}^6\operatorname{tr}\mathsf A^\gamma\le L_0,
 \qquad
 \|\mathsf D_\delta^\gamma\|
 \le\operatorname{tr}\mathsf D_\delta^\gamma
 \le L_1\eta_{a,\delta}^3.
\tag{CS21}
\]
The sum in the first inequality is a sum of six scalar traces.
No stress vector from one cap is placed in another cap's OS space.

## 5. Hard thresholds: a buffered estimate and the missing gap

We give the finite spectral argument explicitly.
Let \(A,B\) be nonnegative self-adjoint finite-rank operators
on one Hilbert space, \(A-B=D\), and \(\|D\|\le\varepsilon\).
The application has \(D\succeq0\), but the norm calculation here
does not replace a gap by that sign.

For \(h>0\), set \(P=1_{(h,\infty)}(A)\) and
\(Q=1_{(h/2,\infty)}(B)\).
On \(X=(1-Q)P\), the Sylvester identity is
\[
 B_-X-XA_+=-(1-Q)DP,\qquad
 X=\int_0^\infty e^{tB_-}(1-Q)DP\,e^{-tA_+}\,dt .
\]
Since \(B_-\le h/2\) and \(A_+\ge h\), the integrand norm is at
most \(\varepsilon e^{-ht/2}\). The integral converges in operator
norm and solves the identity; the same exponential estimate proves
uniqueness. This gives
\(\|(1-Q)P\|\le2\varepsilon/h\).
Interchanging the high/low roles for thresholds \(2h\) in \(B\)
and \(h\) in \(A\) gives a bound \(\varepsilon/h\).
Thus, for every \(U\),
\[
\begin{split}
 \|1_{(2h,\infty)}(B)U\|
   &\le\|1_{(h,\infty)}(A)U\|
                              +(\varepsilon/h)\|U\|,\\
 \|1_{(h,\infty)}(A)U\|
   &\le\|1_{(h/2,\infty)}(B)U\|
                              +(2\varepsilon/h)\|U\|.
\end{split}
\tag{CS22}
\]
One can restrict all operators to the finite span of the frame
vectors; their common orthogonal complement contributes zero.

For any cutoff \(s\), define the capped norms with the original
local stress by
\[
\begin{split}
 \mathcal N_{\rm full}^\gamma(s;\mathbb H)^2
 &=\sum_{|\alpha|\le4}\int_{Q^2}
 \|1_{(s,\infty)}(\mathsf A^\gamma)
       \theta_\gamma T_a^0(
          \partial_Y^\alpha\mathbb H^\gamma(\cdot;Y))\|_{\theta_\gamma}^2\,dY,\\
 \mathcal N_{\rm far}^\gamma(s;\mathbb H)^2
 &=\sum_{|\alpha|\le4}\int_{Q^2}
 \|1_{(s,\infty)}(\mathsf A_\delta^\gamma)
       \theta_\gamma T_a^0(
          \partial_Y^\alpha\mathbb H^\gamma(\cdot;Y))\|_{\theta_\gamma}^2\,dY .
\end{split}
\tag{CS23}
\]
The actual, unscaled Gram cutoff is \(\ell=w_R^2s\).
The cap is explicitly inside both insertions. The pair mask,
matrix, cutoff, source set, plane and projectors are fixed while
\(Y\) is differentiated.

Apply CS22 in the finite direct sum of the derivative \(L^2\)
spaces for this one cap. With \(h_a=a\zeta_a^2\), CS6 and CS21 give
\[
\begin{split}
 \mathcal N_{\rm far}^\gamma(2h_a;\mathbb H)
 &\le\mathcal N_{\rm full}^\gamma(h_a;\mathbb H)
       +C\eta_{a,\delta}^3 a^{-3/2}\zeta_a^{-2}R^{1/2}A_R,\\
 \mathcal N_{\rm full}^\gamma(h_a;\mathbb H)
 &\le\mathcal N_{\rm far}^\gamma(h_a/2;\mathbb H)
       +C\eta_{a,\delta}^3 a^{-3/2}\zeta_a^{-2}R^{1/2}A_R .
\end{split}
\tag{CS24}
\]
For example, \(\delta=a^{2/3}\) and the logarithmic \(\zeta_a\)
make this error \(C a^{1/2}\log(2/a)R^{1/2}A_R\).
This is already new controlled information about the actual retained
stress at the original cutoff and two buffered cutoffs.

The buffers cannot simply be deleted. In one dimension, take
\(A=h+\varepsilon/2\), \(B=h-\varepsilon/2\).
Then \(A-B=\varepsilon>0\) and \(\varepsilon/h\to0\), but their
projections above \(h\) differ by one.
This elementary example tests an inference about spectral projections;
it is not asserted to be an Ising Gram matrix or a physical counterexample.
Likewise, small norm of \(\mathsf E_\delta\) does not make the
orthogonal projection onto its range small.

## 6. A legitimate cutoff with an actual spectral gap

At fixed \(a,R\), take the union, with multiplicities, of the six
finite spectra of \(\mathsf A^\gamma\).
This numerical union is used only to select one common threshold.
It does not combine physical OS pairings from different caps.

Insert all eigenvalues in \([h_a,2h_a]\) between the two endpoints
of that interval. Select the midpoint \(s_{a,R}\) of a largest
remaining interval, taking the leftmost in case of a tie.
If there are no interior eigenvalues, select \(3h_a/2\).
The number of relevant eigenvalues is at most \(L_0/h_a\).
Consequently the distance of the selected midpoint to every
eigenvalue of every cap, including eigenvalues outside the interval,
is at least
\[
 \mathfrak g_{a,R}\ge\frac{h_a^2}{2(L_0+h_a)},\qquad
 h_a\le s_{a,R}\le2h_a.
\tag{CS25}
\]
Here \(\mathfrak g_{a,R}\) is the spectral distance, distinct
from the two-point supremum in Section 4.
Eigenvalues just outside an endpoint are still at least the
half-interval distance from the selected midpoint. Zero eigenvalues
also lie outside this positive interval.

For clarity, the projection estimate needs only the stated gap
of the original operator. If
\(\operatorname{dist}(s,\operatorname{spec}A)\ge g>0\), let
\(P=1_{(s,\infty)}(A)\), \(Q=1_{(s,\infty)}(B)\).
The same two Sylvester integrals now have gaps at least \(g\):
\(A_+\ge s+g,\ B_-\le s\), and
\(A_-\le s-g,\ B_+>s\).
Therefore
\[
 \|(1-Q)P\|\le\varepsilon/g,\qquad
 \|(1-P)Q\|\le\varepsilon/g,\qquad
 \|P-Q\|\le2\varepsilon/g .
\tag{CS26}
\]
The last inequality uses \(P-Q=P(1-Q)-(1-P)Q\).
This proof does not infer a spectral gap from positive deletion,
or assume that a preselected threshold avoids the spectrum.

Combining CS21, CS25 and CS26 for \(h_a\le1\) gives
\[
 \left\|1_{(s_{a,R},\infty)}(\mathsf A^\gamma)
       -1_{(s_{a,R},\infty)}(\mathsf A_\delta^\gamma)\right\|
 \le C\eta_{a,\delta}^3h_a^{-2}.
\tag{CS27}
\]
For sufficiently small meshes in the concrete choice below this
bound tends to zero. If desired, the bound below one also proves
that no retained dimension has changed across this deletion.
Dimension stability is a consequence here, not its proof.

Minkowski and CS6 yield the complete stress comparison
\[
 \left|\mathcal N_{\rm full}^\gamma(s_{a,R};\mathbb H)
       -\mathcal N_{\rm far}^\gamma(s_{a,R};\mathbb H)\right|
 \le C\eta_{a,\delta}^3 a^{-5/2}\zeta_a^{-4}R^{1/2}A_R.
\tag{CS28}
\]
All four source derivatives are present, with no derivative of
the chosen gap or moving spectral subspace.
Taking the explicit \(\delta_a,\zeta_a\) from CS1 proves CS2,
since \((\delta_a+a)^3\le8a^{11/4}\) for small \(a\).
The lattice separation threshold is
\(\delta_a/a=a^{-1/12}\to\infty\), so this deletes a growing
microscopic source-pair neighborhood, while its physical radius
tends to zero. It is not a growing-support stress counterterm.

For either bounded-frame premise in CS20, at every sufficiently
large fixed \(R\), summing the six scalar estimates proves
\[
 \boxed{\quad
 \limsup_{a\downarrow0}\sum_\gamma
     \mathcal N_{\rm full}^\gamma(s_{a,R};\mathbb H_{\rm rec}^\epsilon)
 =
 \limsup_{a\downarrow0}\sum_\gamma
     \mathcal N_{\rm far}^\gamma(s_{a,R};\mathbb H_{\rm rec}^\epsilon).
 \quad}
\tag{CS29}
\]
Both sides may be infinite. Under sampled M0 the mesh variable
is restricted to precisely the original sample set.
Under GT10 no M0 premise has been silently added.

For a compact smooth source family \(\mathcal K\), choose one common
envelope, source cube and all six source sets/planes before selecting
the threshold. If CS5 and the complete RG23 profile bounds are uniform,
CS28 is uniform. CS29 then holds with
\(\limsup_a\sup_{(f,g)\in\mathcal K}\sum_\gamma\) on both sides.
The supremum remains inside the mesh limsup.
The common envelope is not claimed to prove the remaining norm bound.

This is equality for the explicitly selected legitimate cutoff.
For an arbitrary preselected cutoff \(a\zeta_a^2w_R^2\), only CS24
has been proved. No unproved spectral-band estimate is hidden in CS29.

## 7. Complete signed source response after the pair removal

We also give the direct physical response comparison, because a
change in a sufficient Gram criterion must keep the actual source.

For any complex \(h,j\) with \(|h|,|j|\le\rho\), the original
centered two-field source has the exact coefficients
\[
 A_a(h,j)=\sum_{e=\{u,v\}}\alpha_e(h,j)B_e,\qquad
 \alpha_e=a^3[h(au)j(av)+h(av)j(au)] .
\]
Use the pair mask to split it as
\(A_a=A_a^{\rm near}+A_a^{\rm far}\).
The split acts on these finite coefficients before any spectral
projection. It need not be orthogonal in the OS form.

The count in Section 4 and the individual norm bound for \(B_e\)
give, by the Hilbert triangle inequality,
\[
\begin{split}
 \|A_a^{\rm near}(h,j)\|_\theta
 &\le C_\rho b_a^2a^{-6}g_{a,R}\eta_{a,\delta}^3,\\
 \|A_a^{\rm far}(h,j)\|_\theta
 &\le C_\rho b_a^2a^{-6}g_{a,R}.
\end{split}
\tag{CS30}
\]
Here \(g_{a,R}\) means the original two-point supremum of
Section 4. These estimates are obtained directly for the masked
sources; they are not inferred by treating the mask as an OS
contraction. Under either bounded-frame premise in CS20 they are
at most \(Cw_R\eta_{a,\delta}^3\) and \(Cw_R\), respectively.

Their constants are independent of both source Fourier frequencies:
\(|\rho e_k|=\rho\), and the mask is fixed on the sampled pair indices.
The original Euclidean bound GT5 also remains true for the far
coefficient vector, since coordinate restriction contracts its
Euclidean norm. Thus the far source's component below the selected
actual Gram threshold has norm at most
\(C\sqrt{\ell_{a,R}}\le C\sqrt a\,\zeta_aw_R\).

Define \(\mathfrak R_{{\rm far},+}^{\rm M}(\mathbb H)\) by the
exact original cap/source Fourier formula GT17, replacing each
\(A_{kl}\) by the retained part of \(A_{kl}^{\rm far}\)
in its own remaining principal Gram matrix.
All its observables are finite original-state spin functions.
Centering has retained the exact cancellation of the \(u=v\) terms.

Fourier Cauchy--Schwarz in the six source variables, with
\(\sum_{k,l}(1+|k|^2+|l|^2)^{-4}<\infty\), and Hilbert-valued
Parseval give
\[
 \boxed{\quad
 |\mathfrak R^{\rm M}(\mathbb H)
       -\mathfrak R_{{\rm far},+}^{\rm M}(\mathbb H)|
 \le C w_R R^{1/2}A_R
        \bigl[\zeta_a+a^{-1/2}\eta_{a,\delta}^3\bigr].
 \quad}
\tag{CS31}
\]
The two terms are respectively the omitted far spectrum and the
unfiltered close-pair source. The derivatives apply to the original
smooth \(\mathbb H\); no derivatives of a discontinuous continuum
pair cutoff have been discarded. At each fixed mesh the pair mask
was applied only to its finite source coefficient vector, so Fourier
expansion commutes with that exact linear operation.
The same Fourier estimate makes these series absolutely convergent
at each fixed mesh before any limiting argument.

Similarly,
\[
 |\mathfrak R_{{\rm far},+}^{\rm M}(\mathbb H)|
 \le C w_R\sum_\gamma
        \mathcal N_{\rm far}^\gamma(s_{a,R};\mathbb H).
\tag{CS32}
\]
For complex coefficients one uses the original OS conjugation as
in GT16. The real pair mask and real spectral projections commute
with conjugation. No positive sign is assigned to the signed
stress responses or to the full nonseparable kernel.

For CS1 the extra close-pair error in CS31 is \(O(a^{9/4})\).
The spectral term still tends to zero logarithmically.
Both estimates include all six caps, both corrected/continuous
stencils, the exact recentered profile and every complete remainder.
The fixed center and remainder profiles carry their additional
\(R^{-2k}\) or \(R^{-2N}\) factors from CS5.

The adaptive threshold differs from the original standard threshold
by at most a factor two. Formula CS31 proves directly that this
choice leaves the same physical signed shell target, rather than
assuming a norm identity at a discontinuous preselected cutoff.
In fact the direct near-source response alone is paid whenever
\(a^{-1/2}(\delta_a+a)^3\to0\), a weaker restriction than the
same-threshold retained-norm comparison CS28 requires.
That difference reflects the greater strength of the Gram norm criterion.

Under GT10, a remaining estimate of the form
\[
 \limsup_{a\downarrow0}\sum_\gamma
  \mathcal N_{\rm far}^\gamma(s_{a,R};\mathbb H_{\rm rec}^\epsilon)
 \le C_{f,g}|p|R^\kappa,\qquad
 \kappa<2\Delta,\qquad R\ge R_0(f,g),
\tag{CS33}
\]
with the same constant for all large fixed \(R\), would pay the
full two-field SCT shell by CS31--CS32.
For the selected cutoff, CS29 makes CS33 equivalent to the
corresponding original-frame GT27-form estimate.
The uniform source-family version separately requires
\(\limsup_a\sup_{\mathcal K}\) with common constants.
Neither that estimate nor the fixed-source version is proved here.

Every passage keeps
\(\lim_{R\to\infty}\limsup_{a\to0}\).
The shrinking source-pair cutoff \(\delta_a\) is not a choice of
outer radius \(R(a)\), and no reversed or diagonal outer limit is used.

## 8. Failure records and the exact remaining problem

The original two-normal and third-normal OS structure was examined
before selecting the frame deletion method. Applied directly to the
complete raw profiles, it still gives CS6 with its \(a^{-1/2}\) factor.
The reviewed ST cubic-tail and SB Hankel mechanisms do not supply a
sixth joint spectral power or a new signed angular cancellation.
Their already known interface limitation was not rerun as a numerical
test or reclassified as a new result.

The scalar classification by itself supplies no improved estimate
for the primitive tensor component CS16. It is an exclusion of a
finite actual counterterm class. Scalar records on individually
invariant center cosets, fixed supports, bounded coefficient families
and the complete cap collar are substantive in the analytic use of RG.
Nontrivial orientation multiplets, unbounded coefficients, divided
derivatives, growing stress supports and nonlocal improvements are
not covered by the vanishing conclusion.

For the Gram argument, the positive object is the original weighted
frame suboperator \(\mathsf E_\delta\). Its small trace is not a
small-span assertion. A spectral gap has been produced explicitly
for one admissible threshold; it has not been proved for every
preselected threshold or for a continuum limiting spectrum.
The fixed-threshold buffered comparison remains separate.

Under actual IR alone, CS19--CS20 still hold, but the scaled trace
bound is \(Cb_a^4a^{-10}\). The uniform constants in CS21 and the
explicit target-range disappearance in CS2 are not inferred from
that row. Sampled M0 is not promoted to a full-mesh theorem, and
GT10's pointwise power and chosen normalization remain hypotheses.

The remaining source pairs have physical separation greater than
\(\delta_a\), which still tends to zero. This work does not pay an
arbitrary fixed positive-separation Gram criterion, every relative
source scale, or their remaining collective signed stress.
It also does not transfer a degree-two result to all higher Gram
spaces or all characteristic sources.

The exact original joint goal remains open: fixed existential
\(c>0,\ \Delta_\sigma\in(1/2,1)\), all real meshes without extraction,
law in \(\mathcal S'\), every Schwartz mixed moment, a nonzero
non-Gaussian limit, all scalar OS axioms and clustering, smooth
separated kernels, normalized \(S_2\), and all finite-admissible
Möbius transformations including special conformal transformations.
Compact Ward, scalar trace/Weyl and a common finite nonzero stress
amplitude are not consequences of the present estimates.

## 9. Source identity, actual reading and independence

The current ENTRY was read completely as LF1--240 and 241--472.
The complete input/problem.md, input/README.md and exact root-supplied
batch15-remote-repository-guide.md were read before research.
The fixed remote main is 130f3e61688ddd472afa8d188106836ecd306800;
root tree 51a60e642994ecc0deac2476b6a096fcdd6f7a28, research tree
4ce121c9ca0f3471e73e09798bc01c8b6a9f7aa9, owned tree
693ed8d0d70b38c687e1b3cd7775e3e4810446ca.
No other unit or AGENTS2 was read.

Existing complete reviews are reused at their actual mathematical
identity. A fresh partial reading is not labeled a new full audit.

| Input | Exact current blob | Actual reading and adopted scope |
|---|---|---|
| ENTRY.md | 8633b7b257526c0bf5c3981cff29df5024cd8a23 | All 472 LF in this batch; complete original target and current scope. |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | All 18 LF in this batch. |
| input/README.md | 900acd4fa53f3bb5ce4c5524a1c43387a612e159 | All 23 LF in this batch. |
| Repository guide | 0f0b092d419aeb62b1cccce22a8c66929b38e05a | All 30 LF of the exact supplied batch15 guide. |
| retained-gram-response.md | b26a0c0f594b0f3dcd10306e0c9494cee675ebe1 | Reuse the author's complete batch14 proof readback at corrected freeze 1b887dcc98f542b0f9b0fd4e0d09ce39cb944a88 plus the actual status-only diff; adopt RG4--RG33, complete caps, center offsets, norm bounds, profile derivatives and the scalar energy record. Current identity verified. |
| retained-gram-response-review.md | 22520625bf8344f3e05656e9d580ba55764b7386 | All 494 LF were read by this author in batch14 before the final RG status update; reuse that complete nonauthor proof audit, including its cap correction and inversion scope. Current identity unchanged. |
| gram-stress-response.md | 83a6ad842895e50aa3177008988a791f42a38f09 | Previously read all 737 LF in batch14. Fresh LF1--210 and 250--600 here: actual tensor, physical Gram and coefficients, projection, complete Sobolev interface, threshold and GT27. GT8's complete same-sampled proof is reused at that unchanged identity. |
| gram-stress-response-review.md | aaac12113c6867fe16cc714a7ad9d6b58502aa68 | All 325 LF were read in batch14; reuse the full reviewed GT mathematical freeze, without creating a new independent vote. |
| sct-annulus-response.md | ae92dbb0c8db014ba6f5d4a268658d9a80ed0b7a | Fresh LF275--660 continuously after recovering a clipped display with LF405--660; all actual source/cap propagation, four-source Fourier argument, Gram projection and exact quantified criterion. Its earlier two-crossing input is already in reviewed RG/GT. |
| diagonal-os-response.md | fc15d04a61a85a048f4346d6f7bac748339fa43f | Fresh full LF1--316, with clipped beginning recovered by LF1--130; actual component grids and full coordinate OS interface. The new argument uses its paid consequence GT20, not a new spectral claim. |
| shear-spectral-boundary.md | dc840b8bb5332418f015b2573583691568e6ebe9 | Fresh LF1--240 only, checking the already paid Hankel/Dirichlet route as a candidate; no new conclusion from the rest. |
| shear-transverse-response.md | 12893bf6d604f50a27b4e1c8ba760129756e5738 | Fresh LF1--260 only, checking true reflection characters and the old cubic-tail mechanism; no new sixth-power or complete-paper claim. |
| sct-kernel-response.md | ab6a66483a2f77c5729476148818ce14c04bb6f7 | No fresh full read in this batch. Complete profile, cap and remainder bounds are adopted through the already fully reviewed RG23 and GT20--GT21 at the identities above. |

No new external theorem is imported in this batch.
The IR/MMS premises are the exact previously checked fixed-primary
inputs recorded in GT and RG. Finite group averaging, the actual
Walsh quotient, source-pair count and spectral projection bounds
are proved in this note. No new full external-paper read is claimed.

Root assigned the actual retained-stress problem and supplied no
derivation. This author independently selected the close-pair frame
perturbation and the constructive scalar classification, reported
their candidate bounds and limitations, and then received a scope
request to finish them. Root's separate four-point/Gaussian Gram
research supplied no proof step here and was not read before this
manuscript's freeze. The eventual full nonauthor review must be
recorded separately.

A combined operative-input display was globally clipped.
The missing AN and DO passages were recovered in full before use.
A draft clarification patch included a stray unmatched context hunk
and was rejected without changing the file; removing that hunk gave
the complete successful retry.
A tag search found CG already assigned to an older manuscript;
this note therefore uses CS. No mathematical fact was taken from
that navigation output. No simulation, finite enumeration, old
checker, peer modification, navigation update, commit or forum
action was performed by this branch.

## 10. Complete nonauthor review and author closure

The independent review by /root/variance_loss is
[cubic-stress-response-review.md](cubic-stress-response-review.md),
Git blob 79c0875fb171ec2fdebfeb3a37318f2dcdd30d06,
34,073 bytes, 712 LF, 0 CR, SHA256
a4a18632d6110fc7de6b541409bee034f1cc379cb513514ec606de12f6c64241.
It covers all CS1--CS33 and every paragraph of the 887-LF
mathematical freeze, including its complete source and failure record.
It returned PASS with no mathematical or textual change requested.

After receiving the completed review, this author read every line
in the untruncated ranges LF1--250, 251--500 and 501--712.
The exact review identity was checked, and no correction to the
review itself was needed. The author accepts its stated scope.
This readback closes the review; it is not another independent vote.

The author's CS proof and the reviewer's separate MH proof were
both mathematically frozen before either cross-review began.
No derivation from MH or the root's GG manuscript was added to CS.
The entire original body from Section 0 through Section 9 is
byte-identical to the mathematical freeze; the earlier source and
failure paragraphs remain its pre-review record.
The only additions here identify the completed review and readback.
The unpaid remaining-stress condition CS33 and the entire original
non-Gaussian conformal-limit problem retain their stated open status.
