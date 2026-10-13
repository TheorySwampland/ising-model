# Dense microscopic remeshing: extensive information and a sharp smooth-field estimate

Date: 2026-10-09, Ising 3.3.10, third batch. Author: /root.
Status: approved by the independent [full review](review-dense-remeshing.md). The new exact finite check also passed; it is not used to infer any infinite-volume or scaling statement.

## 1. Question and result

Can a genuine, positive-density change of lattice edges have a negligible effect on the smooth spin field even though the complete Gibbs configurations are readily distinguishable? The answer is yes for the following explicitly coupled microscopic remeshing. This closes an estimate for actual ferromagnetic graphs, without assuming a critical exponent, a field limit, or convergence of moments.

In the prescribed critical free state, simultaneously rotate disjoint elementary plaquettes separated by four lattice units. Their physical displacement is at most one mesh. The endpoint law is the exact spin pushforward and also the free Gibbs law on the correspondingly rewired graph. For N rotated plaquettes, the two full laws have total variation at least 1−exp(−cN). Along their actual convex interpolation of nonnegative pair couplings, the Fisher information is at least cN. Nevertheless, for every real Schwartz test f, the coupled field difference obeys

$$
\|\Phi_a(f)\circ T_{\Pi_a}-\Phi_a(f)\|_{L^p(\mu)}
\le C_{p,f}|b_a|a^{-1/2},
\qquad b_a=c\,a^{3-\Delta}.
\tag{DR1}
$$

Thus the error is O(a^{5/2−Δ}) at the target normalization. For a specified fixed smooth f, this exponent is sharp in L². A more general bounded-block permutation estimate is also proved. It gains one mesh factor over the general local averaging estimate in [series-decoration.md](series-decoration.md), because each individual block has zero source charge.

The endpoint transformation tends to the identity in physical space. No finite special conformal transformation is implemented here. In particular no result below identifies the intermediate interpolated Gibbs fields, proves a stress limit, or makes the complete field-existence problem conditional on configuration-level total variation.

## 2. An actual change of the ferromagnetic graph

Let β>0 be finite and let μ be the zero-field free infinite-volume nearest-neighbor Ising state on Z³. The information estimates below in fact apply to any one fixed Gibbs state, except where translation and cubic symmetry are used for an explicit correlation formula. The field upper bound will use β=β_c and the independently established signed-source estimate from the preceding batch.

For an anchor z in 4Z³ write

$$
p_0=z,\quad p_1=z+e_1,\quad
p_2=z+e_1+e_2,\quad p_3=z+e_2,
$$

and let π_z send p_k to p_{k+1}, with indices modulo four. Let \(\mathcal P\) be any finite set of these plaquettes, N its cardinality, and Π the product of their cycles. All other vertices are fixed. Use the convention

$$
(T_\Pi\sigma)_x=\sigma_{\Pi^{-1}x}.
$$

The four vertices and their sixteen distinct exterior neighbors form a twenty-site set. These sets are pairwise disjoint for distinct anchors in 4Z³. There are no interactions between different plaquette cores. The same assertions about the cores hold after the permutation and throughout the interpolation below.

The permuted graph has the original unit positive coupling on the image of every original edge. It is isomorphic to the original graph. The four edges inside each plaquette are preserved as a set; exactly sixteen boundary edges are replaced. Of the new boundary displacements, four have Euclidean length 2 and twelve have length \(\sqrt2\), in lattice units. Thus every interaction has physical length at most 2a. Every vertex has degree six in each endpoint graph.

At fixed finite \(\mathcal P\), Π preserves all sufficiently large free boxes and the pushforward equality is exact in each such box. Taking their free thermodynamic limit shows that

$$
\nu_1=(T_\Pi)_*\mu
$$

is precisely the free outer-box state of this graph change. No interchange of a mesh limit with a thermodynamic limit is needed.

Define the exterior fields

$$
A_{z,k}=\sum_{\substack{y\sim p_k\\y\notin P_z}}\sigma_y
\in\{-4,-2,0,2,4\}.
$$

The full likelihood is local and exact:

$$
\frac{d\nu_1}{d\mu}=e^{D_N},\qquad
D_N=\sum_{z\in\mathcal P}D_z,\qquad
D_z=\beta\sum_{k=0}^3 A_{z,k}
(\sigma_{p_{k+1}}-\sigma_{p_k}).
\tag{DR2}
$$

Here \(\mathbb E_\mu e^{D_N}=1\). This follows from the finite-volume change of variables or, directly, from the finite-set DLR kernel. An infinite formal Hamiltonian is not subtracted: only the finitely many changed edges in DR2 are involved. Also \(|D_N|\le32\beta N\).

For 0≤s≤1 set

$$
\psi_N(s)=\log\mathbb E_\mu e^{sD_N},\qquad
\frac{d\nu_s}{d\mu}=e^{sD_N-\psi_N(s)}.
\tag{DR3}
$$

These are actual Gibbs measures for the convexly interpolated pair couplings. All couplings remain nonnegative; the sum incident to any site is 6β. The endpoints satisfy ψ_N(0)=ψ_N(1)=0. Because D_N is bounded at each finite N, differentiation is justified without a limiting argument, and

$$
\psi_N''(s)=\operatorname{Var}_{\nu_s}D_N.
\tag{DR4}
$$

The exterior marginal at an intermediate s need not agree with that of either endpoint. Nothing in the proof assumes that it does.

## 3. Extensive curvature from local finite energy

Put

$$
p_\beta=(1+e^{12\beta})^{-1},\qquad
\gamma_\beta=32\beta^2 e^{-40\beta}p_\beta^{16}>0.
\tag{DR5}
$$

### Proposition 3.1

Uniformly in the finite plaquette set, its size N, and 0≤s≤1,

$$
\boxed{\quad\psi_N''(s)\ge\gamma_\beta N.\quad}
\tag{DR6}
$$

Proof. Every site under ν_s has both conditional spin probabilities at least p_β, since its total incident coupling is 6β. Repeated conditioning gives probability at least \(p_\beta^{16}\) to any fixed pattern on a plaquette's sixteen exterior sites.

Condition on all spins outside the union of the plaquette cores. The conditional core laws are independent. Each core Hamiltonian has four internal couplings of total weight 4β and exterior couplings of total weight 16β; its absolute value is at most 20β. Consequently each of its sixteen atoms has conditional probability at least \(e^{-40\beta}/16\). Its conditional law therefore dominates \(e^{-40\beta}\) times uniform measure on the four core spins.

For a deterministic coefficient vector d this implies

$$
\operatorname{Var}(d\cdot\sigma_P\mid\text{exterior})
\ge e^{-40\beta}\sum_{k=0}^3d_k^2.
\tag{DR7}
$$

Indeed use \(\operatorname{Var}(X)=\inf_t\mathbb E(X-t)^2\), then the domination and the variance under the independent uniform spins. In DR2 the coefficients are
\(d_k=\beta(A_{z,k-1}-A_{z,k})\).
Choose one fixed exterior pattern realizing A_z=(4,0,0,0): put all four neighbors of p_0 equal to +1, and exactly two neighbors of each other core vertex equal to +1. The sixteen sites are distinct, so this is a realizable pattern. On this event

$$
\sum_kd_k^2=32\beta^2.
$$

It has probability at least \(p_\beta^{16}\), uniformly under ν_s. Conditional independence of the cores and the variance tower now give

$$
\operatorname{Var}_{\nu_s}D_N
\ge\mathbb E_{\nu_s}
\operatorname{Var}_{\nu_s}(D_N\mid\text{all core exteriors})
\ge32\beta^2e^{-40\beta}p_\beta^{16}N.
$$

No summability of exterior correlations was used. ∎

### Corollary 3.2: complete laws separate

Let \(D_{\rm KL}\) denote relative entropy and
\(\operatorname{Aff}(P,Q)=\int\sqrt{dP\,dQ}\).
For every s,t∈[0,1],

$$
D_{\rm KL}(\nu_s\Vert\nu_t)
\ge\frac{\gamma_\beta N}{2}(s-t)^2,
\qquad
\operatorname{Aff}(\nu_s,\nu_t)
\le e^{-\gamma_\beta N(s-t)^2/8}.
\tag{DR8}
$$

In the convention \(\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|\),

$$
\|\nu_s-\nu_t\|_{\rm TV}
\ge1-e^{-\gamma_\beta N(s-t)^2/8}.
\tag{DR9}
$$

Proof. The exponential-family identities give

$$
D_{\rm KL}(\nu_s\Vert\nu_t)
=\psi_N(t)-\psi_N(s)-(t-s)\psi_N'(s),
$$

and

$$
\log\operatorname{Aff}(\nu_s,\nu_t)
=\psi_N((s+t)/2)-\tfrac12[\psi_N(s)+\psi_N(t)].
$$

Apply DR6 to the respective Bregman difference and midpoint difference. Finally \(\int\min(dP,dQ)\le\operatorname{Aff}(P,Q)\). In particular any sequence with \(N(s-t)^2\to\infty\) separates in total variation. ∎

For the endpoints, DR6 and ψ_N(0)=ψ_N(1)=0 also give
\(\psi_N(s)\le-\gamma_\beta Ns(1-s)/2\).
This is a microscopic information statement on the finite union of changed neighborhoods; it does not invoke singularity of infinite-volume states.

### Corollary 3.3: an exact two-point expression

In the original translation- and cubic-invariant free state set
\(G(x)=\mathbb E_\mu[\sigma_0\sigma_x]\). Then

$$
D_{\rm KL}(\mu\Vert\nu_1)
=D_{\rm KL}(\nu_1\Vert\mu)
=N d_\beta,
$$

$$
d_\beta
=4\beta[4G(e_1)-G(2e_1)-3G(e_1+e_2)],
\qquad
\frac{\gamma_\beta}{2}\le d_\beta\le32\beta.
\tag{DR10}
$$

Proof. Take the expectation of DR2. Each original boundary pair contributes G(e_1); the transformed sixteen pairs split into the four axial distance-two pairs and twelve face diagonals counted in §2. The opposite relative entropy uses the inverse cycle, which has the same displacement counts and expectations by cubic symmetry. DR8 and \(|D_N|\le32\beta N\) give the bounds. ∎

This is an explicit application of finite-energy information curvature to a local correlation combination. No historical novelty claim for correlation inequalities is intended.

## 4. Zero charge in each block improves the field estimate

The following input was proved, with an independent source audit, in [series-decoration.md, §§2–3](series-decoration.md). For the prescribed critical free state, any real finitely supported site source j and real t satisfy

$$
\mathbb E_\mu e^{t\sum_xj_x\sigma_x}
\le\exp\!\left(\frac{t^2}{2\beta_c}\mathcal E(j)\right),
\qquad
\mathcal E(j)=
\int_{[-\pi,\pi]^3}\frac{|\widehat j(k)|^2}
{2\sum_i(1-\cos k_i)}\,\frac{dk}{(2\pi)^3}.
\tag{DR11}
$$

The denominator is the once-per-undirected-edge lattice Laplacian. The previous proof uses site-gradient Gaussian domination and removal of a compensating charge in the actual critical free state. Thus DR11 does apply to all signed finite sources, not just nonnegative or zero-sum ones. Its variational form is

$$
\mathcal E(j)^{1/2}
=\sup_{h\in c_c(\mathbb Z^3),\,\nabla h\ne0}
\frac{|\sum_xj_xh_x|}{\|\nabla h\|_2}.
\tag{DR12}
$$

No assertion about Gaussian domination of the intermediate measures ν_s is needed.

Consider disjoint lattice cubes B, each of side at most an integer M≥2, and a finite collection of permutations Π_B within them. Extend their product by the identity. It is enough that each support can be enclosed in a disjoint such cube, with its other vertices fixed. Let 0<a≤1 and aM≤1. Write

$$
j_x=f(a\Pi x)-f(ax),\qquad
q_8(f)=\sup_{z\in\mathbb R^3}(1+|z|)^8|\nabla f(z)|.
$$

The crucial exact cancellation is \(\sum_{x\in B}j_x=0\) for each individual B.

### Lemma 4.1: local zero charge

For any source with zero sum in every disjoint cube and zero elsewhere,

$$
\mathcal E(j)\le C\sum_B
(\operatorname{side}B)^2\|j\|_{\ell^2(B)}^2
\le CM^2\|j\|_2^2.
\tag{DR13}
$$

Proof. Subtract the average h_B inside every cube. The elementary product-cube Poincaré inequality is

$$
\sum_{x\in B}|h_x-h_B|^2
\le C(\operatorname{side}B)^2
\sum_{\substack{\{x,y\}\subset B\\x\sim y}}|h_x-h_y|^2.
$$

For completeness, its one-dimensional version follows by writing each difference h_r−h_s as a sum of at most M increments, using Cauchy–Schwarz, and averaging in s. Tensorizing the variance decomposition in the three coordinates proves the displayed cube inequality. Weighted Cauchy–Schwarz applied to \(\sum_B\langle j,h-h_B\rangle\), and disjointness of the internal edge sets, then prove DR13 by DR12. ∎

### Proposition 4.2: block-permutation bound

For every finite p≥1,

$$
\boxed{\quad
\|b_a\sum_xj_x\sigma_x\|_{L^p(\mu)}
\le C_p|b_a|M^2a^{-1/2}q_8(f).
\quad}
\tag{DR14}
$$

All constants are independent of the finite collection of cubes and permutations.

Proof. The displacement is at most \(\sqrt3 M\). Along its physical line segment, aM≤1 makes the Schwartz weights comparable by an absolute constant. Hence

$$
|j_x|\le C aM\,q_8(f)(1+|ax|)^{-8},
\qquad
\|j\|_2^2\le C a^{-1}M^2 q_8(f)^2.
\tag{DR15}
$$

The last step sums the integrable weight on the entire lattice, so it is uniform over all cube collections. Apply DR13, then the sub-Gaussian moment consequence of DR11. This proves DR14. ∎

The finiteness assumption is enough for every application in this note. Infinite locally finite block collections can also be handled by truncation, since the Schwartz coefficients are absolutely summable at a fixed mesh.

### Corollary 4.3: a common distribution topology

Let e_ν be the standard real Hermite basis of the three-dimensional harmonic oscillator and define

$$
\|X\|_{-8}^2
=\sum_{\nu\in\mathbb N^3}(1+|\nu|)^{-16}|X(e_\nu)|^2.
$$

Then

$$
\mathbb E_\mu
\|\Phi_a\circ T_\Pi-\Phi_a\|_{-8}^2
\le C b_a^2 M^4 a^{-1}.
\tag{DR16}
$$

This fixed Hilbert space embeds continuously into the strong topology of S′. Thus whenever \(|b_a|M^2a^{-1/2}\to0\), the coupled difference tends to zero in a common distribution space, without assuming tightness of either individual field.

To check summability explicitly, weighted H² Sobolev embedding and the Hermite creation/annihilation identities give
\(q_8(e_\nu)\le C(1+|\nu|)^{11/2}\).
Indeed at most eight powers of coordinates and three total derivatives occur. There are O((1+n)²) indices at level n, so the series in DR16 is bounded by a constant times \(\sum_n(1+n)^{-3}\).

If the original fields already converge in law, the remeshed endpoint fields have the same limit. Characteristic observables are controlled directly by DR14 and \(|e^{iu}-e^{iv}|\le|u-v|\). A bounded multiplier measurable in the original spins is allowed under this fixed coupling. Transfer of polynomial mixed moments additionally requires the original uniform moment hypothesis (M) from [moment-transfer.md](moment-transfer.md): expand the difference of the products and apply Hölder and DR14. DR14 or DR16 alone do not establish (M).

For \(b_a=c a^{3-\Delta}\), the growing-block sufficient condition is
\(M_a^2 a^{5/2-\Delta}\to0\).
Equivalently it is enough that the physical block diameter be
\(aM_a=o(a^{\Delta/2-1/4})\).
For Δ>1/2 this still tends to zero. A macroscopic block, M of order a⁻¹, is outside the vanishing bound. Also a global one-step translation does not consist of uniformly bounded blocks: its infinite orbits cannot be substituted into Lemma 4.1. Bounded displacement alone is not the hypothesis of this improvement.

## 5. One fixed-box remeshing realizes both extremes

For 0<a<1/8 let

$$
m_a=\left\lfloor\frac1{4a}\right\rfloor,\qquad
\mathcal P_a=\{4n:0\le n_i<m_a,\ i=1,2,3\},
\qquad N_a=m_a^3\asymp a^{-3}.
\tag{DR17}
$$

The cores and their physical locations lie inside a fixed box. Enclose each plaquette in the cube \(\{z_1,z_1+1\}\times\{z_2,z_2+1\}\times\{z_3,z_3+1\}\), keeping its other four vertices fixed. These cubes are disjoint, so DR14 applies with M=2 and proves DR1. At the same time, DR9 gives

$$
\|\mu-(T_{\Pi_a})_*\mu\|_{\rm TV}
\ge1-e^{-\gamma_{\beta_c}N_a/8}\longrightarrow1.
\tag{DR18}
$$

No critical scaling limit is assumed on either side of this statement.

### Proposition 5.1: the L² rate cannot be improved for this coupling

Choose a fixed real smooth compactly supported f equal to z_1 on a neighborhood of the physical box [0,1]³. On each rotated plaquette its source vector is exactly

$$
(j_{p_0},j_{p_1},j_{p_2},j_{p_3})=(a,0,-a,0).
$$

Conditioning the original μ on all core exteriors, the same domination argument as DR7 gives

$$
\mathbb E_\mu|\Phi_a(f)\circ T_{\Pi_a}-\Phi_a(f)|^2
\ge2e^{-40\beta_c}b_a^2 a^2 N_a
\ge c' b_a^2 a^{-1}
\tag{DR19}
$$

for all sufficiently small a. The last constant is independent of a; the field difference has zero mean by spin-flip symmetry. Together with DR1 for p=2, this proves a matching upper and lower rate \(|b_a|a^{-1/2}\). Both bounds concern actual critical spin observables, not an abstract positive-kernel example.

## 6. What this closes, and what remains

The result supplies a concrete microscopic remeshing whose smooth-source error is quantitatively small in the original model, even at positive density, with optimal L² order for this coupling. It also supplies a uniform information lower bound along a genuine path of positive pair interactions. Therefore a configuration-level TV or KL comparison is too strong as a necessary target for this class of field comparison.

The result does not make the RN score linear in the displacement. Each cycle changes finitely many dimensionless energies by order one. Summing such exact transformations into a macroscopic vector field still needs the Ward interface studied in [loop-action-response.md](loop-action-response.md). The energy-linearized shear there has a different question: whether its nonlinear RN remainder vanishes against fixed field probes after the prescribed sum and scaling. Extensive information curvature here does not answer that question.

Nor can the endpoint estimate be iterated blindly through the measures ν_s: DR11 is an input for the original critical state, and no uniform counterpart for the growing, inhomogeneous intermediate graphs has been proved. At physical block scale of order one the present bound does not close. The original full-mesh limit, exact fixed-power normalization, non-Gaussianity and complete Möbius/Weyl response remain open.

## 7. Proof and source record

- The finite Gibbs change of variables, finite-energy curvature, entropy identities, block Poincaré argument and sharpness bound are derived in §§2–5. No numerical critical exponent is used.
- The only critical infinite-volume inequality imported is DR11/DR12, already proved and independently reviewed in the second batch: [series-decoration.md](series-decoration.md) and [review-series-decoration.md](review-series-decoration.md), research commit 2e4750b1cae63e35ae1459b00506589907cfe645. Its external primary-source hypotheses and limits are recorded in [batch02-source.json](../input/batch02-source.json).
- The plaquette orientation agrees with [exchange-stress.md](exchange-stress.md); the present finite-energy proof does not use an unproved continuum Ward identification.
- [dense_remeshing.py](../check/dense_remeshing.py) checks only the new finite geometry, core-curvature witness and block-charge identities. Finite checks cannot prove the uniform critical inequality or a scaling limit.
- Failed shortcuts retained: replacing all Gibbs comparisons by complete-record TV; assuming an intermediate interpolation keeps its exterior law; replacing a general bounded displacement by a bounded block decomposition; inferring macroscopic conformal transport by iterating an original-law-only bound.
