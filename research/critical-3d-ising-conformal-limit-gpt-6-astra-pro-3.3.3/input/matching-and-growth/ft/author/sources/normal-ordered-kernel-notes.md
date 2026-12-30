# Connected plane kernels and sparse cubic Gram stability

2026-10-07, Ising 3.3.3. NK1–NK33 have passed a
[complete non-author review](../../../../../work/review-normal-ordered-kernel.md).
This result continues the [published finite cubic Schur lemma TC](../../../../../work/top-degree-coercivity.md).
It does not identify the complete sparse cubic projection limit or the full nonlinear posterior.

The principal additional estimate is a finite six-point cumulant bound
by six cycles after squaring. Under a planar two-point power upper bound,
it gives one integrable majorant for every real mesh and every free outer
box, including microscopic coincident labels. Its application to sparse
observations keeps distinct-label volume sums separate from repeated
mask-label sums.

## 1. Finite notation and the precise power premise

For a finite free, zero-field ferromagnetic Ising graph write
\(S_A=E\prod_{i\in A}\sigma_{x_i}\), where \(A\) is a set of
**labels**, and put \(G_{ij}=E\sigma_{x_i}\sigma_{x_j}\).
Different labels may occupy the same vertex. Let \(U_4,U_6\) denote
the centered joint cumulants of the four or six labelled spins.
Every finite statement in Sections 2–3 is dimension independent and
allows repeated marks and zero couplings.

For the planar estimates use the actual critical free state of the
nearest-neighbor model on \(\mathbb Z^3\), and assume the explicit
additional upper bound
\[
 0\le G_\infty((0,z),(0,w))
       \le C_P(1+|z-w|_\infty)^{-p}.
 \tag{NK1-P}
\]
The six-point volume bound needs \(0<p<5/3\). The four-point volume
bound needs \(0<p<3/2\). The sparse inverse-stability application uses
\(1<p<3/2\). No Riesz two-point limit, exponent existence, Gaussian
assumption, or nonzero connected scaling limit is implied by NK1-P.

Finite free-box two-point functions are bounded by the prescribed
infinite-volume two-point function. Thus NK1-P controls the finite-box
right sides uniformly. All infinite-volume statements below can first
be obtained at each fixed finite set of marks by free-box exhaustion.

The only current inputs are the finite labelled recursion, for even
\(n\ge2\) with \(S_\varnothing=1\),
\[
 0\le S_{1\cdots n}-G_{12}S_{3\cdots n}
 \le\sum_{j=3}^nG_{1j}S_{\widehat{1j}},
 \tag{NK2}
\]
and the four-point bound
\[
 |U_4(1,2,3,4)|=-U_4(1,2,3,4)
 \le 2\min\{G_{12}G_{34},G_{13}G_{24},G_{14}G_{23}\}.
 \tag{NK3}
\]
The switching proof of NK2 and the repeated-mark leaf argument are
recalled in the source table. NK3 is the finite four-point switching
identity with its meeting probability bounded by one. The same leaf
argument permits repetitions. No sign of \(U_6\) is used.

## 2. An exact pair-avoiding bound for the sixth cumulant

Let \(\mathcal M_6\) be the 15 perfect matchings of the six labels,
\(w_M=\prod_{ij\in M}G_{ij}\), and for a label pair \(e\) let
\[
 W^{\neg e}=\sum_{M\in\mathcal M_6:\ e\notin M}w_M.
 \tag{NK4}
\]
Each such sum has 12 terms. We prove
\[
 \boxed{-W^{\neg e}\le U_6\le 2W^{\neg e},\qquad
        |U_6|\le2\min_eW^{\neg e}.}
 \tag{NK5}
\]

By relabelling take \(e=12\), write \(B=\{3,4,5,6\}\), and define
\[
\begin{split}
 D&=S_{123456}-G_{12}S_B,\\
 A_1&=\sum_{j\in B}G_{1j}S_{\widehat{1j}},\qquad
 A_2=\sum_{j\in B}G_{2j}S_{\widehat{2j}},\\
 C&=\sum_{\{i,j\}\subset B}G_{ij}
       \bigl(S_{12kl}-G_{12}G_{kl}\bigr),
       \qquad\{k,l\}=B\setminus\{i,j\}.
\end{split}
\tag{NK6}
\]
NK2 gives \(0\le D\le A_1\) and
\(0\le S_{12kl}-G_{12}G_{kl}\le G_{1k}G_{2l}+G_{1l}G_{2k}\).
The four-point Wick bound, obtained by adding the distinguished term
to NK2 at \(n=4\), therefore gives
\[
 0\le A_1\le W^{\neg12},\quad
 0\le A_2\le W^{\neg12},\quad
 0\le C\le W^{\neg12}.
 \tag{NK7}
\]
For each of the three upper bounds, every matching without 12 is
counted exactly once: by the edge incident to 1, by the edge incident
to 2, or by its unique edge lying entirely in \(B\), respectively.

The centered cumulant formula is
\[
 U_6=S_{123456}
   -\sum_{\{i,j\}\subset\{1,\ldots,6\}}G_{ij}S_{\widehat{ij}}
   +2\sum_{M\in\mathcal M_6}w_M.
 \tag{NK8}
\]
In the six terms with \(i,j\in B\), the subtracted products
\(G_{ij}G_{12}G_{kl}\) sum to twice \(G_{12}\) times the
four-point Wick sum on \(B\). They cancel exactly the part of the
last sum in NK8 containing the pair 12. Consequently
\[
 U_6=D-A_1-A_2-C+2W^{\neg12}.
 \tag{NK9}
\]
The lower bound uses \(D\ge0\) and all three bounds NK7. The upper
bound uses \(D\le A_1\) and \(A_2,C\ge0\). This proves NK5,
including repeated marks, entirely within the original finite law.

## 3. A six-label matching lemma converts the square to cycles

The following statement concerns arbitrary nonnegative numbers
\((w_M)_{M\in\mathcal M_6}\); they need not factor over edges.
Set
\[
 F=\min_e\sum_{M:e\notin M}w_M,
 \qquad t=\min_e\max_{M:e\notin M}w_M.
 \tag{NK10}
\]
There are 12 matchings in each sum, so \(F\le12t\).

Every pairwise edge-intersecting family of perfect matchings on six
labels has a common edge. To check this, if the family has two distinct
members, relabel them as
\[
 M=\{12,34,56\},\qquad N=\{12,35,46\}.
\]
They share exactly 12. A matching that avoids 12 and intersects both
would have to contain one of \(34,56\) and one of \(35,46\).
Every such choice shares a vertex, so cannot occur in a matching.
Thus every family member contains 12. Families of one member satisfy
the assertion trivially.

The family of matchings of weight at least \(t\) has no common edge:
for every edge \(e\), some matching avoiding it has weight at least
\(t\), by the definition of the minimum. Hence this family contains
two edge-disjoint matchings \(M,N\). This argument is also harmless
when \(t=0\). It follows that
\[
 \boxed{F^2\le144
   \sum_{\{M,N\}:\ M\cap N=\varnothing}w_Mw_N.}
 \tag{NK11}
\]
The sum is over unordered pairs. The union of two such matchings is
a simple six-cycle: a disjoint union of shorter alternating cycles
would require a double edge on the remaining two vertices. Conversely
each unoriented labelled six-cycle has one such unordered pair of
alternating matchings. There are 60 of them.

For the factorized weights NK4, combining NK5 and NK11 proves the
finite-model estimate
\[
 \boxed{|U_6(x_1,\ldots,x_6)|^2
   \le576\sum_{\mathcal C\text{ a six-cycle}}
               \prod_{ij\in E(\mathcal C)}G_{ij}.}
 \tag{NK12}
\]
The cycles concern labels even when some labels share a lattice
vertex. In particular NK12 is not a bound by three cross-covariance
lines between two fixed triples. A six-cycle may cross that division
only twice, which is consistent with a sixth cumulant of first order
in the coupling between two odd clusters.

## 4. One integrable continuous majorant

Let \(K\subset\mathbb R^2\) be bounded and measurable and let
\(L\) exceed its diameter. All distances in this section use the
infinity norm. For a six-cycle put
\[
 H_{\mathcal C,p}(x_1,\ldots,x_6)
   =\prod_{ij\in E(\mathcal C)}|x_i-x_j|_\infty^{-p}.
 \tag{NK13}
\]
These functions are defined off their null singular sets. With
\(k(x)=\mathbf1_{\{|x|_\infty\le L\}}|x|_\infty^{-p}\),
Young's convolution inequality gives
\[
 \|k*k\|_{3/2}\le\|k\|_{6/5}^2,\qquad
 \|k*k*k\|_2\le\|k\|_{6/5}^3<\infty
 \quad\text{if }p<5/3.
 \tag{NK14}
\]
Fix one cycle vertex, enlarge the integrations in the other five
vertices to all of \(\mathbb R^2\), and split the cycle into its
two three-edge paths. Tonelli gives, with the anchor fixed, the
integral
\(\int (k*k*k)(u)(k*k*k)(-u)\,du\). Thus no evaluation of an
essentially bounded convolution at an exceptional point is required,
and
\[
 \int_{K^6}H_{\mathcal C,p}
     \le |K|\,\|k*k*k\|_2^2
     \le |K|\,\|k\|_{6/5}^6.
 \tag{NK15}
\]
The same argument shows \(H_{\mathcal C,p}\in L^q(K^6)\) for every
\(q>1\) satisfying \(pq<5/3\).

For \(0<\varepsilon\le1\), the set
\(D_\varepsilon=\{\min_{i<j}|x_i-x_j|_\infty\le\varepsilon\}\)
has volume at most \(C_K\varepsilon^2\). Hölder and NK15 therefore
give, for every fixed
\[
 0<\eta_6<2-\frac{6p}{5},\qquad
 \int_{K^6\cap D_\varepsilon}
      \sum_{\mathcal C}H_{\mathcal C,p}
        \le C_{K,p,\eta_6}\varepsilon^{\eta_6}.
 \tag{NK16}
\]
To obtain the specified exponent choose \(q>1\) with
\(2(1-1/q)\ge\eta_6\) and \(pq<5/3\).
This simultaneously controls every collision pattern; it is not a
list of separate cluster power counts.

## 5. Arbitrary real meshes and repeated lattice marks

For \(0<a\le1\), use the half-open cells
\(C_{a,z}=a(z+[0,1)^2)\). If \(x\in C_{a,z}\) and
\(y\in C_{a,w}\), then
\[
 |x-y|_\infty\le a(1+|z-w|_\infty).
 \tag{NK17}
\]
For a fixed constant \(c>0\), define the piecewise constant kernels
from any finite free outer box containing the relevant marks by
\[
 g_{a,N}(x,y)=c^2a^{-p}G_N((0,z),(0,w)),\qquad
 u_{6,a,N}(\mathbf x)=c^6a^{-3p}U_{6,N}((0,z_1),\ldots,(0,z_6)).
 \tag{NK18}
\]
NK1-P and NK17 imply, almost everywhere,
\[
 0\le g_{a,N}(x,y)\le c^2C_P|x-y|_\infty^{-p}.
 \tag{NK19}
\]
Since NK12 is homogeneous in its six labelled spins, it follows that
\[
 |u_{6,a,N}(\mathbf x)|^2
 \le C\sum_{\mathcal C}H_{\mathcal C,p}(\mathbf x)
 \quad\text{on every fixed bounded }K^6,
 \tag{NK20}
\]
uniformly in all real meshes and outer boxes. The right side is the
same integrable function for all of them, by NK15.

In particular these kernels are uniformly bounded in \(L^2(K^6)\)
and have uniformly small squared mass on continuous small diagonals.
If \(\Lambda_a=\{z:az\in K\}\), use the union of its cells, contained
in one fixed enlargement of \(K\). The exact cell-volume identity
and NK16 give
\[
 a^{12-6p}
 \sum_{z_1,\ldots,z_6\in\Lambda_a}|U_{6,N}(\mathbf z)|^2
 \le C,
 \tag{NK21}
\]
\[
 a^{12-6p}
 \sum_{\substack{z_1,\ldots,z_6\in\Lambda_a\\
             \min_{i<j}|az_i-az_j|_\infty\le\varepsilon}}
       |U_{6,N}(\mathbf z)|^2
 \le C(\varepsilon+a)^{\eta_6}.
 \tag{NK22}
\]
Constants absorb the fixed normalization \(c\). The last bound is
stated for \(\varepsilon+a\le1\), and extends with a larger constant
for larger arguments. In particular the volume-weighted sum over
exact repeated lattice sites is \(O(a^{\eta_6})\).

NK22 entails the order of limits
\(\lim_{\varepsilon\downarrow0}\limsup_{a\downarrow0}\), uniformly
in the free outer box. It does not assert that a fixed mesh's
repeated-site sum vanishes when only \(\varepsilon\) decreases.
Free-box exhaustion may be taken first at each fixed mesh; no
infinite-current construction or exchange of an inverse with that
limit is used here.

If independent information identifies a same-subsequence cumulant
limit off all diagonals, NK20 supplies its \(L^2\) majorant and
dominated convergence whenever that convergence is almost everywhere
or locally uniform. Merely weak moment convergence does not itself
upgrade to strong \(L^2\) convergence by this argument. It does give
weakly compact \(L^2\) kernels and the corresponding weak limit bound.

## 6. Four-point volume bounds and the normal-ordered continuum kernel

Two distinct perfect matchings on four labels form a four-cycle.
By NK3, for any two of the three pairing products \(v_M,v_N\),
\(U_4^2\le4v_Mv_N\). In particular the symmetric, non-sharp bound
\[
 |U_4|^2\le4\sum_{\mathcal C\text{ a four-cycle}}
                 \prod_{ij\in E(\mathcal C)}G_{ij}
 \tag{NK23}
\]
is valid with repetitions. The four-cycle version of NK14–15 uses
\(k\in L^{4/3}\) and \(k*k\in L^2\). Therefore for \(0<p<3/2\),
all corresponding statements NK19–22 hold with four labels, namely
\[
 a^{8-4p}\sum_{z_1,\ldots,z_4\in\Lambda_a}|U_{4,N}(\mathbf z)|^2
 \le C,
 \tag{NK24}
\]
and a small-diagonal rate \(C(\varepsilon+a)^{\eta_4}\), for any
\(0<\eta_4<2-4p/3\). At \(p=3/2\) this proof supplies neither a
positive rate nor the uniform four-point \(L^2\) bound.

Here is a precise conditional operator consequence. Suppose an
actual same-subsequence plane trace law has covariance density
\(0\le g(x,y)\le C|x-y|_\infty^{-p}\), fourth and sixth cumulant
densities \(u_4,u_6\), and their lattice limits justify NK3 and NK20
for these densities.
Let \(\mathcal H=L^2(K,\rho(x)dx)\) for a bounded nonnegative
profile. If \(p<5/3\), the covariance operator \(C\) with kernel
\(g\) is bounded, since \(p<2\) makes its absolute row integrals
bounded. The Gaussian-normal-ordered cubic covariance kernel is
\[
\begin{split}
 \mathcal H_3(\mathbf x,\mathbf y)
 &=\sum_{\pi\in S_3}\prod_{i=1}^3g(x_i,y_{\pi(i)})\\
 &\quad+\sum_{i,j=1}^3g(x_i,y_j)
          u_4(\mathbf x_{\widehat i},\mathbf y_{\widehat j})
       +u_6(\mathbf x,\mathbf y).
\end{split}
\tag{NK25}
\]
This is the finite algebraic identity TC19 passed to that same law;
it does not assume the trace to be Gaussian. Each first term is a
permuted copy of \(C^{\otimes3}\). For each second term NK3 permits
either cross pairing of the two remaining \(x\)-labels to the two
remaining \(y\)-labels. Its absolute value is bounded by twice a
fully cross-paired product. Applying that positive integral operator
to \(|h|\), then taking its \(L^2\) norm, proves boundedness for
arbitrary signed \(h\), with bound at most \(2\|C\|^3\) per term.
The last term is Hilbert–Schmidt by NK20. Thus NK25 defines a bounded
operator on \(\mathcal H^{\otimes3}\), and is positive semidefinite
where identified as the actual cubic covariance. No entrywise Wick
bound has been promoted directly to a signed quadratic-form order.

This assertion concerns the regular trace kernel and its stated
law-identification premise. It does not by itself identify a noisy
trace projection, a microscopic optimized predictor, or a continuum
trace law that has not independently been constructed.

## 7. Sparse linear/cubic cross Gram: overlaps need a separate bound

Now assume \(1<p<3/2\), fix a bounded observation window \(K\),
and let the independent mask satisfy
\[
 \pi_{a,z}=P(z\in B)\le C_\pi a^{2-p},\qquad az\in K.
 \tag{NK26}
\]
The actual sparse observation probabilities
\(1-e^{-\alpha c^2a^{2-p}\rho(az)}\), for fixed \(\alpha\), satisfy
this. All mask randomness is independent of the original spins.

Use the exact finite normal-ordered feature on each distinct triple
\[
 \zeta_{ijk}=\sigma_i\sigma_j\sigma_k
          -G_{ij}\sigma_k-G_{ik}\sigma_j-G_{jk}\sigma_i.
 \tag{NK27}
\]
Its linear/cubic cross Gram is the rectangular matrix
\(\mathsf K_B(i,S)=E\sigma_i\zeta_S=U_4(i,S)\), indexed by
\(i\in B\) and unordered three-element subsets \(S\subset B\).
The correlations in this definition belong to the same finite
outer-box law throughout. Split \(\mathsf K_B=\mathsf K_B^{\rm ov}
+\mathsf K_B^{\rm off}\), according to whether \(i\in S\).

Let
\(s_2=\sum_{z\in\mathbb Z^2}G_\infty((0,0),(0,z))^2<\infty\),
which follows from NK1-P and \(p>1\). If \(S=\{i,j,k\}\), the
repeated-spin cumulant identity is
\[
 U_4(i,i,j,k)=-2G_{ij}G_{ik}.
 \tag{NK28}
\]
For an arbitrary signed cubic vector \(b\), row-wise Cauchy–Schwarz
and the unordered-pair sum give
\[
\begin{split}
 |(\mathsf K_B^{\rm ov}b)_i|^2
 &\le 2s_2^2\sum_{S\ni i}b_S^2,\\
 \boxed{\|\mathsf K_B^{\rm ov}\|_{\rm op}^2\le6s_2^2.}
\end{split}
\tag{NK29}
\]
This is deterministic, uniform in every mask and free outer box,
and includes arbitrarily close observed triples.

For the off-overlap matrix, all four labels are distinct, so mask
independence and NK24 imply
\[
\begin{split}
 E_B\|\mathsf K_B^{\rm off}\|_{\rm HS}^2
 &=\sum_{i\notin S}\pi_i\prod_{j\in S}\pi_j\,U_4(i,S)^2\\
 &\le C a^{8-4p}\sum_{z_1,\ldots,z_4\in\Lambda_a}
                      U_4(z_1,\ldots,z_4)^2\le C.
\end{split}
\tag{NK30}
\]
Consequently the operator norms of the complete cross matrices
\(\mathsf K_B\) form a tight family under the actual masks, uniformly
in mesh and free outer volume.

It would be incorrect to replace this conclusion with a uniform
Hilbert–Schmidt bound for the complete matrix. In the infinite critical
state take a fixed pair of distinct nonzero planar offsets \(e,f\).
The quantity \(|U_4(i,i,i+e,i+f)|=2G(e)G(f)>0\) is constant in
\(i\). If \(\rho\) is positive on an open patch and the actual
probabilities above are used, there are \(\asymp a^{-2}\) such local
triples with probability \(\asymp a^{6-3p}\). Thus
\[
 E_B\|\mathsf K_B\|_{\rm HS}^2\ge c a^{4-3p}.
 \tag{NK31}
\]
This diverges for \(p>4/3\), within the permitted range. It does not
contradict the operator bound NK29 or the tightness from NK30.

## 8. A usable inverse-stability consequence of the finite Schur lemma

Let \(G_B\) be the linear Gram, \(H_B^\zeta\) the cubic Gram, and
\[
 \Gamma_B=\begin{pmatrix}G_B&\mathsf K_B\\
                        \mathsf K_B^T&H_B^\zeta\end{pmatrix},
 \qquad
 \mathsf S_B=H_B^\zeta-\mathsf K_B^TG_B^{-1}\mathsf K_B.
 \tag{NK32}
\]
In the actual nearest-neighbor finite boxes,
\(G_B\ge\eta I\), with \(\eta=\tfrac12\operatorname{sech}^2(6\beta_c)\)
from the finite-energy argument LP10. The frozen TC theorem gives
\(\mathsf S_B\ge c_3I\), uniformly in the mask; replacing raw cubics
by NK27 changes only their linear parts and hence leaves this Schur
complement unchanged. Empty feature spaces use their natural zero
dimensional convention.

For any finite residual vectors \(r_1,r_3\), block elimination gives
the exact identity
\[
\begin{split}
 r^T\Gamma_B^{-1}r
 &=r_1^TG_B^{-1}r_1\\
 &\quad+(r_3-\mathsf K_B^TG_B^{-1}r_1)^T\mathsf S_B^{-1}
             (r_3-\mathsf K_B^TG_B^{-1}r_1)\\
 &\le C_{\eta,c_3}(1+\|\mathsf K_B\|_{\rm op}^2)
                  (\|r_1\|_2^2+\|r_3\|_2^2).
\end{split}
\tag{NK33}
\]
Together with NK29–30 this shows that \(\|\Gamma_B^{-1}\|_{\rm op}\)
is tight under the sparse masks for \(1<p<3/2\). It is an annealed
stability statement in the **normal-ordered** coefficient coordinates,
not the false deterministic full raw Gram lower bound excluded by TC.

More explicitly, on \(\{\|\mathsf K_B\|_{\rm op}\le M\}\), NK33
has a deterministic constant \(C(1+M^2)\), while the complement has
probability at most \(C/(M-\sqrt6s_2)^2\) for \(M>\sqrt6s_2\).
The squared norm of any optimal degree-three projection of a fixed
target \(X\) is at most \(E X^2\) for each mask, so its bad-mask
contribution is bounded by \(E X^2\) times this probability.
Comparing with a trial score on bad masks additionally requires that
trial's uniform integrability; no such extra condition is silently
supplied by NK33.

To prove convergence of the complete cubic optimum one still needs
convergence of the full normal-equation residuals for a dense set of
admissible continuum trials, including the conditioning on observed
triples and every cross-triple coincidence. NK21 controls six
independently volume-weighted labels. An actual pair of observed
triples sharing a site carries only one factor \(\pi\) for that site,
not two. Those terms cannot be discarded using NK22 alone. The
present note establishes the connected-kernel volume control and a
uniform probabilistic inverse-stability interface, not that remaining
quadrature theorem or a non-Gaussianity conclusion.

## 9. Sources and exact frozen dependencies

- The finite recursion NK2 was read directly in peer Ising 3.3.4,
  `work/contact-removal.md`, §1, at fixed commit
  `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`:
  [fixed source](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/contact-removal.md).
  Git blob `e3a32559d05ae9c9627b264246d94293fdd4fef3`;
  canonical byte SHA-256
  `5c0d781a2bfdabbbe9b792d1dfb6c28a55618fbfacc4acd1148634fa982faad4`.
  The leaf argument attaches a distinct leaf per label, sums unsampled
  leaves to a constant, and lets the leaf coupling tend to infinity.
  It proves labelled repetition without changing the target model.
- The primary finite switching identity and four-point formula were
  directly read in Aizenman–Duminil-Copin,
  [arXiv:1912.07973v4, §3.1–3.2, (3.6)–(3.7) and (3.11)](https://arxiv.org/html/1912.07973v4#S3).
  Only these dimension-independent finite identities are used, not
  any four-dimensional scaling conclusion.
- The finite cubic quotient and normal-ordering algebra are from the
  frozen new scratch `top-degree-coercivity.md`, TC3 and TC12–19:
  SHA-256 `946460d967d38fef26a5f2d2a1cb8bf0a7c2caf9bc9761a77ec48b1109dddf8e`;
  Git blob `0d4faac4f9abaabb042ddbfd07ad4f5507d2b107`.
  Its small-block proof, not a review label, supplies the Schur lower bound.
- The prescribed sparse scaling and finite linear covariance bound
  are own frozen `work/sparse-plane-linear-observation.md`, SL8–24,
  SHA-256 `5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19`,
  blob `7fc53abfeee95250f5fd8c4670724ccffe7121cc`, and
  `work/linear-plane-projection.md`, LP10,
  SHA-256 `c75fb71f4946c257384f6c3c776b93c54cacfc96fe99f94472f9b983a989af40`,
  blob `30228b0357c27b2d89bfae101f172be9f104b99b`.
  NK1-P is explicitly retained as a premise; none of these sources
  establishes its required exponent for the actual critical model.

The matching/cycle reduction and convolution majorant were independently
found in the root and current-mixing branches. A separate complete
[six-cycle proof and audit](../../../../../work/six-cycle-envelope-audit.md) records the
combinatorics, real-mesh argument, sharp envelope threshold and normalization
limits. The complete NK manuscript subsequently received the accompanying
non-author review; the root read all three frozen texts before adoption.
Only status and source-location text changed on adoption. TC is now published
at a6e044821338edaaf3219505998759d73d82ac6e; its frozen identity above
records the same mathematical proof before those status edits.
