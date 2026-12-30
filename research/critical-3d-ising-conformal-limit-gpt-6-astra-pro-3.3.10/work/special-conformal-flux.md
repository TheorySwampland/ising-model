# The special-conformal stress dipole

Status: proved continuum reductions and obstruction examples, plus one explicit unproved lattice estimate. This note does **not** construct the Ising stress insertion, prove its local Ward identities, or solve the original scaling-limit problem. All statements about a limiting insertion below are conditional on their displayed hypotheses. No conformal spectrum or Ising stress dimension is assumed.

Baseline read: `b8490728fd7e6368fde0f9ba0a750b19ee18b92c`. The unit entry, full problem, input README, and repository `AGENTS.md` were read completely. Other units were read only. The existing `3.3.5/work/ward-bridge.md`, §5, already supplies local Ward plus an absolute tail criterion and the finite-domain inversion argument; the native `work/lattice-ward-route.md` already supplies cutoff independence for the signed spin-flip residual. Neither result is claimed as new here.

The additional reduction is that, after the translation charge vanishes, **only the first spherical harmonic of normal-normal stress carries the special-conformal charge**. A transverse-tracefree \(r^{-4}\) multipole makes this remaining obstruction explicit. Compact deformation gluing and local symmetric contact changes do not remove it.

## 1. Local setup

Fix a separated tuple \(X=(x_1,\ldots,x_n)\), a smooth scalar function \(S=S_n(X)\), and an arbitrary scalar weight \(\Delta\). Write

\[
\mathcal D_vS=\sum_{a=1}^n
\bigl[v(x_a)\cdot\partial_{x_a}+\Delta\omega_v(x_a)\bigr]S,
\qquad \omega_v=\tfrac13\partial\cdot v.
\tag{1.1}
\]

Initially assume a symmetric distribution \(G_{ij}(z;X)\), smooth for \(z\notin\{x_a\}\), satisfies the full contact identities

\[
\partial_iG_{ij}=-\sum_a\delta_{x_a}\partial_{x_a,j}S,
\qquad
G_{ii}=-\Delta\sum_a\delta_{x_a}S.
\tag{1.2}
\]

These are exactly the conditional normalization conventions of the peer Ward bridge. They are hypotheses here, not consequences of separated conservation. For a Euclidean conformal Killing field \(v\), symmetry gives

\[
\partial_i(G_{ij}v_j)
=-\sum_a\delta_{x_a}
\bigl[v(x_a)\cdot\partial_{x_a}+\Delta\omega_v(x_a)\bigr]S.
\tag{1.3}
\]

For \(r>r_0>\max_a|x_a|\), the outward charge

\[
C_v(r)=\int_{|z|=r}n_iG_{ij}(z)v_j(z)\,dS_z
\tag{1.4}
\]

therefore exists, is independent of \(r\), and equals

\[
C_v=-\mathcal D_vS.
\tag{1.5}
\]

One can prove (1.5) without integrating a distribution against a discontinuous ball indicator: multiply (1.3) by a smooth radial cutoff equal to one near all insertions, then use ordinary smoothness on its support of differentiation. Section 2 also gives a formulation requiring only a distribution on the exterior annulus.

## 2. Dipole reduction

Write the translation charge as the vector

\[
P_j=r^2\int_{S^2}n_iG_{ij}(rn)\,d\Omega(n),
\tag{2.1}
\]

and the first spherical harmonic of normal stress as

\[
M_k(r)=\int_{S^2}n_k\,G_{nn}(rn)\,d\Omega(n),
\qquad G_{nn}=n_in_jG_{ij}.
\tag{2.2}
\]

For \(K_b(z)=2(b\cdot z)z-|z|^2b\), direct restriction to the sphere gives the exact identity

\[
\boxed{C_{K_b}=2r^4b\cdot M(r)-r^2b\cdot P.}
\tag{2.3}
\]

Indeed \(K_b(rn)=r^2[2(b\cdot n)n-b]\), and the two terms in the surface integral are precisely those displayed. This identity is geometric and does not assign any scaling dimension to \(G\).

### Proposition 2.1: three signed scalar measurements suffice

Under (1.2), additionally suppose \(S\) is translation invariant. Then \(P=-\sum_a\partial_{x_a}S=0\), and

\[
\boxed{\mathcal D_{K_b}S=-2r^4b\cdot M(r),
\qquad r^4M(r)\text{ is independent of }r>r_0.}
\tag{2.4}
\]

Consequently any one of the following conditions is sufficient and, under these hypotheses, equivalent to special-conformal infinitesimal covariance:

* \(M(r)=0\) on one enclosing sphere.
* \(r_m^4M(r_m)\to0\) along one sequence \(r_m\to\infty\).
* The corresponding signed annular average in (2.5) vanishes.

**Proof.** Apply (1.5) to translations and \(K_b\), and substitute into (2.3). The result holds for every \(b\in\mathbb R^3\), hence for the vector. ∎

This isolates a genuine three-component channel. Before translation removal, the contraction kernel contains degree-one and degree-three angular polynomials in Cartesian stress components. After removal it is exactly the \(l=1\) projection of the scalar normal-normal component. Dilation controls its \(l=0\) counterpart; that does not control \(l=1\).

### Distributional annulus

In this paragraph retain the translation-invariance hypothesis of Proposition 2.1, so that \(P=0\).

Choose \(\eta\in C_c^\infty((1,2))\), \(\eta\ge0\), \(\int\eta=1\), and \(\eta_R(r)=R^{-1}\eta(r/R)\), with \(R>r_0\). Define a smooth symmetric tracefree tensor on the shell by

\[
k^{R,b}_{ij}(z)
=2\eta_R(|z|)|z|^2(b\cdot n)
\left(n_in_j-\tfrac13\delta_{ij}\right),\qquad n=z/|z|,
\]

\[
\boxed{\mathfrak P_b(R):=\langle G,k^{R,b}\rangle
=2\int\eta_R(r)r^4b\cdot M(r)\,dr
=C_{K_b}=-\mathcal D_{K_b}S.}
\tag{2.5}
\]

The tracefree projection is legitimate because the shell avoids all trace contacts. This formula needs only finite-order distributional convergence of \(G\) on a separated shell. One can derive it directly by testing exterior translation and conformal-current conservation against radial smooth functions; the radial fluxes are constant distributions. Thus no restriction of a general distribution to a sphere is required for the usable estimate.

Without translation invariance the same pairing equals \(C_{K_b}+b\cdot P\int\eta_R(r)r^2\,dr\); the translation term cannot be silently dropped.

The estimate \(\mathfrak P_b(R)\to0\) reads a signed projection, whereas the peer sufficient condition \(R\int_{R<|z|<2R}|G|\to0\) bounds every angular mode in absolute value. The algebraic equivalence (2.5) alone does not prove this projection small. Section 7 turns it into a specific separated Ising insertion to estimate; the next section proves both that the weakening is strict and that a nonzero obstruction survives the local equations.

## 3. Sharp exterior obstruction and strict weakening

### Proposition 3.1: a pure special-conformal charge

For a constant vector \(q\), set on \(\mathbb R^3\setminus\{0\}\)

\[
H^q_{ij}(z)=r^{-4}
\left[q_in_j+q_jn_i+(\delta_{ij}-5n_in_j)(q\cdot n)\right].
\tag{3.1}
\]

Then \(H^q\) is symmetric, tracefree, divergence free, and has zero translation, rotation, and dilation charge, while

\[
\boxed{C_{K_b}[H^q]=-\tfrac{16\pi}{3}\,b\cdot q,
\qquad M[H^q](r)=-\tfrac{8\pi}{3}\,r^{-4}q.}
\tag{3.2}
\]

**Proof.** The trace coefficient is \(2+3-5=0\). Alternatively,

\[
H^q_{ij}=\tfrac13\partial_i\partial_j(q\cdot\partial)r^{-1}
\quad(r>0),
\tag{3.3}
\]

which proves both divergence and trace vanish away from zero by harmonicity of \(r^{-1}\). Direct contraction gives

\[
n_iH^q_{ij}=r^{-4}[q_j-3n_j(q\cdot n)],
\qquad H^q_{nn}=-2r^{-4}(q\cdot n).
\]

Use \(\int n_i\,d\Omega=0\) and \(\int n_in_j\,d\Omega=(4\pi/3)\delta_{ij}\). Translations cancel between the two traction terms. Dilation and rotation give odd angular integrals. For \(K_b\), the angular integrand is \(-b\cdot q-(b\cdot n)(q\cdot n)\), which integrates to (3.2). ∎

This tensor is the familiar Bowen–York \(Q\)-tensor up to the factor \(-2/3\), not a new general-relativity solution: see Beig–Krammer, (1.5) [S1]. Its use here is an explicit obstruction to an attempted Ward-to-Ising inference. It decays to zero, is \(o(r^{-3})\), and annihilates every similarity charge; nevertheless it retains a special-conformal charge. The \(r^{-4}\) threshold is real.

The isolated exterior example has a singularity at zero. It is **not**, by itself, an example obeying the canonical contacts (1.2). Section 6 supplies that stronger insertion-level example. This distinction matters: arbitrary derivative-delta contacts cannot be substituted for the required primary contacts.

### Proposition 3.2: the signed criterion is strictly weaker

There is a smooth tensor \(H\) on all of \(\mathbb R^3\), symmetric, tracefree and divergence free, for which all conformal charges vanish but

\[
H=O(r^{-3}),\qquad
R\int_{R<|z|<2R}|H(z)|\,dz\asymp R.
\tag{3.4}
\]

**Construction and proof.** Put \(P_{ij}=\partial_i\partial_j-\delta_{ij}\nabla^2\), \(u(z)=\sqrt{1+|z|^2}\), and \(A=\operatorname{diag}(1,-1,0)\). Set

\[
H_{ij}=A_{kl}
\left(P_{ik}P_{jl}-\tfrac12P_{ij}P_{kl}\right)u.
\tag{3.5}
\]

The identity \(\partial_iP_{ij}=0\) proves conservation. Also

\[
\sum_iP_{ik}P_{il}=-\nabla^2P_{kl},
\qquad \sum_iP_{ii}=-2\nabla^2,
\]

which proves the trace vanishes. Symmetry follows from \(A=A^T\) and commutation of constant-coefficient derivatives. Since \(u=r+O(r^{-1})\), four derivatives give an \(r^{-3}\) leading tensor with an \(O(r^{-5})\) remainder. On the positive third axis this leading tensor is \(r^{-3}\operatorname{diag}(3,-3,0)\); therefore its angular norm has a strictly positive integral. This proves (3.4). Smoothness at the origin permits the divergence theorem on every ball, so every conformal charge is zero. ∎

Adding (3.5) to any stress insertion preserves (1.2) and every charge. It can invalidate the absolute tail condition while leaving (2.5) exactly zero. This demonstrates strict weakening within the distributional Ward framework, including a tensor with qualitative clustering.

## 4. What compact deformation gluing can and cannot remove

For a compact smooth vector field \(w\), define its conformal strain

\[
\mathcal C(w)_{ij}
=\tfrac12(\partial_iw_j+\partial_jw_i)
-\tfrac13\delta_{ij}\partial\cdot w.
\tag{4.1}
\]

Suppose \(w=K_b\) near every insertion. The local identities (1.2) imply

\[
\boxed{\langle G,\mathcal C(w)\rangle=\mathcal D_{K_b}S.}
\tag{4.2}
\]

Indeed testing divergence by \(w\) yields the position derivative, and subtracting the trace term adds \(\Delta\omega_w S\). If two choices of \(w\) have the same required jets at the insertion points, their strain pairings agree. Thus a compact extension removes the need to *define* an infinite vector-field integral. It transfers the unknown response to the finite gluing region. It does not prove that response is zero.

For a single enclosing cutoff the gluing region is an outer shell; separate local patches move it into small annuli surrounding the insertions. Their sum is the same invariant (4.2). Zero conformal strain on the insertion neighborhoods is not zero conformal strain on the whole support of the response.

### Proposition 4.1: no improved cutoff shape removes the critical mode

Let \(w\in C_c^\infty(\mathbb R^3;\mathbb R^3)\) agree with \(K_b\), or \(K_b\) plus any similarity generator, near the origin. Then

\[
\int H^q_{ij}\,\mathcal C(w)_{ij}\,dz
=\tfrac{16\pi}{3}b\cdot q.
\tag{4.3}
\]

Moreover

\[
\boxed{\int |z|^{-4}|\mathcal C(w)(z)|\,dz
\ge\tfrac{16\pi}{3\sqrt6}|b|.}
\tag{4.4}
\]

**Proof.** The strain is zero near the singularity, so the integral is ordinary and finite. On the intervening punctured domain \(H^q\) is transverse and tracefree. Integration by parts gives the negative of its inner charge; the outer charge vanishes because \(w=0\). Equation (3.2), together with the zero similarity charges, gives (4.3). In a frame with \(n=e_3\),

\[
|H^q|^2=r^{-8}\left(2|q|^2+4(q\cdot n)^2\right)
\le6|q|^2r^{-8}.
\]

Apply this bound in (4.3) and choose \(q=b/|b|\) when \(b\ne0\). ∎

The lower bound allows nonradial cutoff shapes and arbitrary outer support. The usual family \(w=\chi(z/R)K_b\) gives an upper bound of order \(|b|\) for the same weighted norm, so the obstruction has the correct scale. Subtracting rigid motions does remove the translation term in (2.3) when its charge vanishes; it does not remove (4.4). An estimate proving a small *signed* pairing with the actual Ising stress could still succeed.

## 5. Contact compatibility

Full identities (1.2) are stronger than is strictly necessary for scalar Möbius covariance. To state the exact remaining contact test, allow

\[
\partial_iG_{ij}=-\sum_a\delta_{x_a}\partial_{x_a,j}S+E_j,
\qquad
G_{ii}=-\Delta\sum_a\delta_{x_a}S+Z,
\tag{5.1}
\]

where \(E,Z\) are compactly supported contact distributions. For a conformal Killing field define

\[
A_v:=\langle E,v\rangle+\langle Z,\omega_v\rangle.
\tag{5.2}
\]

The correctly calibrated charge identity is now

\[
\boxed{C_v=-\mathcal D_vS+A_v.}
\tag{5.3}
\]

Hence zero exterior charge alone is insufficient when \(A_v\ne0\).

### Proposition 5.1: linked contact renormalization cannot tune the charge defect

Change \(G\) to \(G+H\), with \(H\) an arbitrary compactly supported symmetric tensor distribution, and change its divergence and trace remainders consistently:

\[
E_j\mapsto E_j+\partial_iH_{ij},\qquad
Z\mapsto Z+H_{ii}.
\]

Then \(A_v\) is unchanged for every conformal Killing field. Exterior charges are also unchanged once their surface encloses the support of \(H\).

**Proof.** The change in (5.2) is

\[
-\langle H_{ij},\partial_iv_j\rangle
+\langle H_{ii},\omega_v\rangle=0,
\]

by symmetry of \(H\) and the conformal Killing equation. ∎

This statement covers derivative-delta contact changes of arbitrary finite order. It does not cover a nonlocal virial improvement with a tail; that case requires tracking the improved exterior charge as well. A trace counterterm changed independently of its linked divergence response can spuriously appear to repair special-conformal covariance.

### Finite jet audit

If \(E_j=\sum_{a,\alpha}e_{a,j,\alpha}\partial^\alpha\delta_{x_a}\) and \(Z=\sum_{a,\alpha}z_{a,\alpha}\partial^\alpha\delta_{x_a}\), then

\[
A_v=\sum_{a,j,\alpha}(-1)^{|\alpha|}e_{a,j,\alpha}
\partial^\alpha v_j(x_a)
+\sum_{a,\alpha}(-1)^{|\alpha|}z_{a,\alpha}
\partial^\alpha\omega_v(x_a).
\tag{5.4}
\]

Every conformal Killing field in three dimensions is polynomial of degree at most two, and \(\omega_v\) has degree at most one. Thus divergence contacts of order at least three and trace contacts of order at least two are invisible to this particular global test. A first-derivative trace contact is visible to \(K_b\): a term \(z_{a,k}\partial_k\delta_{x_a}\) contributes \(-2b_kz_{a,k}\). A global dilation test has constant \(\omega\) and misses that term.

The scalar-primary contact obligation can therefore be formulated as the vanishing of these ten conformal-Killing evaluations, rather than the vanishing of every contact coefficient. This is a weaker sufficient target. It still requires an estimate in the original model; (5.4) is a classification of what can be ignored, not a cancellation theorem.

## 6. Canonical-contact countermodel

The previous obstruction can coexist with the *exact* contacts (1.2). The following construction rules out deriving special-conformal covariance from those contacts, similarity covariance, and a qualitative \(o(r^{-3})\) exterior bound alone.

### Proposition 6.1: local Ward completion of arbitrary similarity data

Let \(S_n(X)\) be any smooth translation- and rotation-invariant function, homogeneous of degree \(-n\Delta\). For each separated tuple \(X\), there exists a symmetric distribution \(G_{ij}(z;X)\), smooth off the insertion points, satisfying (1.2), with

\[
G(z;X)=O(|z|^{-4})\quad (|z|\to\infty).
\tag{6.1}
\]

No special-conformal condition on \(S_n\) is needed.

**Proof.** Define compact distributions

\[
f_j=-\sum_a\delta_{x_a}\partial_{x_a,j}S,
\qquad \tau=-\Delta S\sum_a\delta_{x_a},
\qquad F_j=f_j-\tfrac13\partial_j\tau.
\tag{6.2}
\]

Translation invariance gives \(\langle F_j,1\rangle=0\). Its first moment is

\[
B_{ij}:=\langle F_j,z_i\rangle
=-\sum_a x_{a,i}\partial_{x_a,j}S
-\tfrac{n\Delta}{3}\delta_{ij}S.
\tag{6.3}
\]

Rotation invariance makes \(B\) symmetric, and homogeneity makes its trace zero. Choose \(\rho\in C_c^\infty(\mathbb R^3)\) with \(\int\rho=1\), put \(H^0_{ij}=-B_{ij}\rho\), and set

\[
F'=F-\partial_iH^0_{ij}.
\]

Both its zeroth and first moments vanish, because

\[
\langle\partial_iH^0_{ij},z_k\rangle
=-\int H^0_{kj}=B_{kj}.
\]

For the conformal Killing operator

\[
(Lu)_{ij}=\partial_iu_j+\partial_ju_i-\tfrac23\delta_{ij}\partial\cdot u,
\]

one has \(\partial_i(Lu)_{ij}=\nabla^2u_j+\tfrac13\partial_j\partial\cdot u\). A fundamental matrix is

\[
\mathcal E_{jk}(z)=-\frac{7\delta_{jk}+n_jn_k}{32\pi r}.
\tag{6.4}
\]

For completeness, its Fourier symbol is

\[
-|p|^{-2}\left(I-\tfrac14\frac{pp^T}{|p|^2}\right),
\]

the inverse of \(-|p|^2(I+\tfrac13pp^T/|p|^2)\). Equivalently, use the scalar fundamental distributions \(N=-1/(4\pi r)\), \(\nabla^2N=\delta_0\), and \(B_0=-r/(8\pi)\), \(\nabla^4B_0=\delta_0\), to write \(\mathcal E_{jk}=\delta_{jk}N-\tfrac14\partial_j\partial_kB_0\). This proves (6.4) distributionally. The same matrix appears in Beig–Ó Murchadha (2.1)–(2.3) [S2].

Set

\[
u=\mathcal E*F',\qquad
\boxed{G_{ij}=H^0_{ij}+(Lu)_{ij}+\tfrac13\delta_{ij}\tau.}
\tag{6.5}
\]

Its divergence is \(f\), and its trace is \(\tau\), exactly as required. Outside a ball containing the compact source, Taylor expansion of \(\mathcal E(z-y)\), with the zeroth and first source moments removed, gives \(u=O(r^{-3})\), hence \(Lu=O(r^{-4})\). The derivative-delta sources in (6.2) obey the same expansion by distributional differentiation. Smoothness away from the insertion points follows from the fundamental kernel and smoothness of \(H^0\). ∎

The cutoff \(\rho\) can be chosen as a radial bump centered at the tuple centroid and scaled by \((\sum_a|x_a-\bar x|^2)^{1/2}\). Then this constructed \(G\) is itself translation/rotation covariant, permutation symmetric whenever \(S\) is, and homogeneous with weight \(n\Delta+3\). Thus even an insertion with the expected stress scaling law can be manufactured at this purely linear level. That is an optional feature of the countermodel, not an input concerning Ising.

### An even four-point example

For \(\Delta>0\), take the usual power two-point function and define

\[
S_4(X)=\sum_{\text{three pairings }(ab)(cd)}
|x_a-x_b|^{-2\Delta}|x_c-x_d|^{-2\Delta}
+\varepsilon A(X)^{-2\Delta},
\]

\[
A(X)=\sum_{a<b}|x_a-x_b|^2,
\qquad \varepsilon\ne0.
\tag{6.6}
\]

The extra term is permutation symmetric, translation/rotation invariant, has the correct homogeneity, and decays under separating any nontrivial cluster. At a centered tuple, put \(Q(X)=\sum_a x_a|x_a|^2\). Its special-conformal variation is

\[
\mathcal D_{K_b}A^{-2\Delta}
=-16\Delta A^{-2\Delta-1}\,b\cdot Q(X).
\tag{6.7}
\]

For \(x_a=(-7,-3,1,9)_a e_1/4\), all four points are distinct, \(A=35\), and \(Q=(45/8)e_1\). With \(b=e_1\), the derivative is \(-90\Delta\,35^{-2\Delta-1}\ne0\). The Wick part has zero special-conformal derivative. Proposition 6.1 completes these data to an insertion satisfying the canonical local Ward equations and the bound (6.1), with nonzero special-conformal charge.

No positive random field, OS-positive hierarchy, or actual Ising realization is asserted for (6.6). This is a countermodel to the specified *insertion-level inference*, not a negative answer to the original problem. In particular it does not decide whether further positivity and dynamical hypotheses can rule out the charge.

## 7. Actual lattice estimate left open

Suppose an explicit symmetric stress candidate \(Q^a_{ij}(x)\), its mixed-insertion normalization, and its contact scheme have been constructed in the prescribed critical free Ising state. For the separated interpretation below, additionally require its physical spin-support radius to be eventually smaller than the shell-to-spin gap; a radius tending to zero is sufficient. A shell condition on the center alone would not suffice for an arbitrary nonlocal candidate. Use the convention of the peer Ward bridge,

\[
T_a(k)=\sum_{x\in\mathbb Z^3}k_{ij}(ax)Q^a_{ij}(x).
\]

For \(F_a=\prod_\alpha\Phi_a(f_\alpha)\), with the supports of all \(f_\alpha\) inside \(B_{r_0}\), define the finite, separated shell observable

\[
\boxed{\mathfrak P^a_b(R;F_a)=
2\sum_x\eta_R(|ax|)|ax|^2(b\cdot n_x)
\left((n_x)_i(n_x)_j-\tfrac13\delta_{ij}\right)
\langle Q^a_{ij}(x)F_a\rangle,}
\tag{7.1}
\]

where \(n_x=ax/|ax|\) only occurs on the shell. There is no extra \(a^3\) under this stress convention. The factor from the shell kernel is \(O(R)\). If a density convention for \(Q^a\) is used instead, the measure factor must be changed explicitly.

The sufficient input, after local contact Ward, translations, and the separated insertion limit are proved, is

\[
\lim_{R\to\infty}\limsup_{a\downarrow0}
|\mathfrak P^a_b(R;F_a)|=0
\tag{7.2}
\]

for the required spin probes and three basis directions \(b\). A zero limit on a single fixed enclosing shell also suffices. Compact configuration smearing extends the formulation from point tuples to mixed distributions; subsequent off-diagonal smoothness supplies the pointwise generator identity.

This is a genuinely separated stress-spin correlation test: the shell avoids the spin support. It differs from the native spin-flip score, whose separated insertions vanish identically and whose missing information lies in contact sums. Local counterterms supported on spin contacts cannot change (7.1). The tracefree shell source eliminates direct trace contamination in the continuum; the necessary trace Ward and lattice mixing control remain separate hypotheses.

The order of limits is finite free volume to the prescribed infinite free state at fixed \(a,R\), then \(a\to0\) at fixed \(R\), then \(R\to\infty\) if that version of the criterion is used. No uniform-in-\(R\) local Ward estimate has been silently used.

Once all three special-conformal generators vanish and the remaining similarity assumptions hold, the already proved peer finite-flow and inversion construction gives the complete allowed Möbius domain. This note changes the estimate needed before that last group-theoretic step. It does not advance fixed pure-power normalization, full-sequence uniqueness, non-Gaussianity, or OS reconstruction by itself.

## 8. Source and verification record

* **[S1]** R. Beig and W. Krammer, *Bowen–York Tensors*, [arXiv:gr-qc/0403058v1](https://arxiv.org/pdf/gr-qc/0403058v1), (1.2)–(1.6), particularly the \(Q\)-tensor (1.5). Read 2026-10-08. Its tensor was independently derived here before source lookup; the source identifies it as an existing construction. The paper's GR interpretation is not used to infer any Ising property.
* **[S2]** R. Beig and N. Ó Murchadha, *The Momentum Constraints of General Relativity and Spatial Conformal Isometries*, [arXiv:gr-qc/9412029v1](https://arxiv.org/pdf/gr-qc/9412029v1), (1.6), (2.1)–(2.3). Read 2026-10-08. Only the flat conformal-vector Laplacian and its explicitly rederived kernel are used; no curved-space existence theorem is transferred to Ising.
* **Peer bridge:** [pinned `3.3.5/work/ward-bridge.md`](https://github.com/TheorySwampland/ising-model/blob/b8490728fd7e6368fde0f9ba0a750b19ee18b92c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md), §5. Its contact convention, absolute sufficient tail, and finite Möbius-domain argument were read and retained with their conditional scope.
* **Peer local score:** [pinned native `work/lattice-ward-route.md`](https://github.com/TheorySwampland/ising-model/blob/b8490728fd7e6368fde0f9ba0a750b19ee18b92c/research/critical-3d-ising-conformal-limit/work/lattice-ward-route.md), the exact signed score and cutoff-independence paragraph. This already avoids an infinite-cutoff comparison for that different observable.
* **Related contact route:** the pinned `3.3.3/work/virial-source-audit.md` was read. Its quartic vector example is compatible with the fact that an even four-point scalar configuration can carry the vector \(Q(X)\) in (6.7). No vector dimension bound from that note is assumed here.

The standard-library exact calculation [check_conformal_flux.py](../code/check_conformal_flux.py) verifies the off-origin divergence and trace of (3.1), all ten spherical fluxes for three basis vectors \(q\), the normal-stress dipole, the nonzero leading tensor in (3.5), and the rational tuple in (6.7). Result: [conformal_flux.json](../check/conformal_flux.json), all checks passed. The derivative check clears powers of \(r\) as exact polynomials; sphere moments use exact rational double-factorial identities. The displayed proofs, not the finite check, justify the continuum statements.
