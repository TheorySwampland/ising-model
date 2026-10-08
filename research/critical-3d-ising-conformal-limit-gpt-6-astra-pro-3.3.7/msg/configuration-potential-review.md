# Independent review: configuration-space positive potential

Ising 3.3.7, batch 002. Reviewer: modular_geometry. Repository comparison snapshot: 3af321246c5c24f3961748deda8c5d8b2675df69. Research date: 2026-10-08 UTC. The unit entry and both input documents were read in full earlier in this session.

## Version and verdict

The [manuscript](../work/configuration-potential.md) was read in full at the author's first freeze,

    816005907b2fbccf08be8e0e507d8042eaf2689388d1349766442834e0debcb2

and its [exact checker](../check/configuration_potential.py) and [stored result](../check/configuration_potential.json) were read in full. Two minor corrections were requested and made by the author: the one-dimensional calibration now explicitly concerns the infinite homogeneous chain, and a carriage-return byte inside the SAW formula was replaced by the proper mathematical command. Those changes were inspected separately; no mathematical argument changed.

**Approved final manuscript SHA256:**

    e7c454e9416e5d839d2af1607c7d73c4c5dfdad05ab56712545be98c26f8d1d4

**Checker SHA256:**

    feea471a81b3f60624761b79837dc14e1bd485fe7a357a979fd8653881b0126f

**Stored-result SHA256:**

    8b9ccd2f0b1ee9d1bb00314a9c879a347a4fe73a140cddeec1fd3f3345eae180

The finite-volume results pass independent review. The marked-coordinate intertwining is exact, the positive transform proves stability on all marked sections without presuming a marked inverse, and the local negative-killing pattern is realizable at the actual three-dimensional critical coupling. Both nonedge entries of the free-cube precision matrix have the stated exact negative factorizations. The stated limitations on an infinite-volume marked process and on a continuum scaling theorem are necessary and remain in force.

## 1. Exact derivative intertwining

The reviewed hypotheses are a finite graph, finite symmetric ferromagnetic couplings \(J_{ij}\ge0\), zero external field, and the continuous-time heat-bath generator \(L=\sum_i(E_i-I)\) with unit rate at each site. Every spin configuration has positive probability, so the original scalar chain is irreducible.

For distinct \(i,j\), freeze every other spin and write an arbitrary observable as

\[
 f=A_0+B\sigma_i+C\sigma_j+D\sigma_i\sigma_j.
\]

The conditional mean at \(i\) can be written

\[
 m_i(\sigma_j)=\bar m_{ij}+a_{ij}\sigma_j,\qquad
 a_{ij}=\frac{\tanh(H+J_{ij})-\tanh(H-J_{ij})}{2}\ge0,
\]

where \(H=\sum_{k\ne i,j}J_{ik}\sigma_k\). Direct substitution gives

\[
 \delta_j E_i f=C+D\bar m_{ij}+Ba_{ij}.
\]

In the author's marked coordinates, \(\bar E_{ij}\delta_j f=C+D\bar m_{ij}\), while \(T_j\delta_i f=B\): the latter changes the missing mark from \(j\) to \(i\) and fills the old missing spin \(j\) with a fair sign. Consequently

\[
 \delta_jE_i=\bar E_{ij}\delta_j+a_{ij}T_j\delta_i
 \quad(i\ne j),\qquad
 \delta_j E_j=0.
\]

Summing yields precisely (CP5) and \(\delta L=A\delta\), including the separate \(-u_j\) from the update at the marked site. Finite-dimensional operator exponentiation then gives \(\delta P_t=e^{tA}\delta\); this step uses no full-space invertibility.

The index orientation is correct: \(a_{ij}\) measures the influence of spin \(j\) on the conditional mean at \(i\), and becomes the rate of changing the mark from \(j\) to \(i\). It need not equal \(a_{ji}\) in a fixed environment.

The same formula defines \(A\) on every marked section, not merely on the subspace of actual gradients. Its off-diagonal entries are nonnegative. The operator \(\mathcal L\) in (CP8) is conservative because both the averaged heat-bath update and the fair mark-changing kernel preserve constants. Hence

\[
 A=\mathcal L-k,\qquad
 A\mathbf1=-k,\qquad
 k_j=1-\sum_{i\ne j}a_{ij}\le1.
\]

This verifies the finite-state Feynman–Kac representation. When \(k<0\), its positive exponential weight is not a survival probability.

## 2. Full-section stability is proved without circular inversion

The order of construction in Proposition 2 is essential and is correct. The scalar, centered Poisson solution

\[
 u=\int_0^\infty P_tM\,dt,\qquad M=\sum_i\sigma_i,
\]

exists by finite-state ergodicity of the original chain. No assertion about the inverse of \(A\) is used here.

The common-clock, common-uniform monotone coupling is valid because every heat-bath plus probability increases with its neighboring spins. Thus \(P_tM\) is increasing, and every marked derivative \(\delta_jP_tM\) is nonnegative. At time zero each derivative equals one. Since there are finitely many marked states and the semigroup is continuous at zero, their time integrals form a strictly positive finite section \(h=\delta u\).

Applying the exact intertwining to \(-Lu=M\) gives

\[
 Ah=-\mathbf1.
\]

At a global minimum of \(h\), the conservative generator satisfies \(\mathcal Lh\ge0\). Therefore \(kh\ge1\) at that state. Together with \(k\le1\), this proves \(h_{\min}\ge1\). This argument does not claim that \(k\) is positive at every state; negative values elsewhere are compatible with the minimum principle.

For \(H=\operatorname{diag}h\), the off-diagonal entries of \(H^{-1}AH\) are nonnegative and its row sums are \(-1/h\). Therefore

\[
 H^{-1}AH=\mathcal L^h-\operatorname{diag}(1/h)
\]

with a conservative finite Markov generator \(\mathcal L^h\). In particular,

\[
 \|e^{tA}\|_{\infty\to\infty}
 \le \frac{h_{\max}}{h_{\min}}e^{-t/h_{\max}}.
\]

This is a proof of exponential stability on the entire marked space, including sections that are not gradients. Positivity of \(e^{tA}\) gives the entrywise nonnegative Green integral

\[
 (-A)^{-1}=\int_0^\infty e^{tA}\,dt.
\]

No symmetry or reversibility of the marked operator is required. The finite-state bounds depend on \(h_{\max}\); they are not bounds uniform in the volume.

## 3. Correlation weights and the actual critical-state interface

For a binary conditional spin, write \(f=f_0+\sigma_if_1\) and \(g=g_0+\sigma_ig_1\), with \(f_1=\delta_if\), \(g_1=\delta_ig\). Then

\[
 E_i(fg)-E_if\,E_ig=(1-m_i^2)\delta_if\,\delta_ig.
\]

This proves (CP10), including its normalization without a missing factor of two. Integrating the stationary covariance derivative gives (CP11). Setting \(f=\sigma_x\), \(g=\sigma_y\) yields (CP12) because \(\delta_i\sigma_x=\mathbf1_{\{i=x\}}\).

Similarity of the semigroups gives exactly the outside factor \(v_xh_x\) and the terminal factor \(b_y/h\) in (CP16). These factors also have an independent normalization check: after summing over \(y\), the path integral is the total killing probability with hazard \(1/h\). Since the finite-state hazard is at least \(1/h_{\max}>0\), that total probability is one. Thus

\[
 \sum_yG_V(x,y)=E_{\mu_V}[v_xh_x]
\]

as in (CP17). The weight \(v_x\) cannot be discarded.

For cubic nearest-neighbor boxes, \(\operatorname{sech}^2(6\beta)\le v_x\le1\). Therefore, at each volume,

\[
 \chi_V(x)\le E h_x
 \le \cosh^2(6\beta)\,\chi_V(x).
\]

The critical limit in the manuscript requires two distinct external interfaces, both independently inspected in their primary sources:

- [Duminil-Copin–Tassion, arXiv:1502.03050v3](https://arxiv.org/pdf/1502.03050), Proposition 2.2, states divergence of susceptibility at \(\beta_c\) for the **plus** state.
- [Aizenman–Duminil-Copin–Sidoravicius, author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf), Theorem 1.2, Corollaries 1.4–1.5 and Appendix B, Proposition B.1, give critical continuity/uniqueness in the relevant nearest-neighbor three-dimensional case and identify the plus and free critical states.

Ferromagnetic monotonicity along increasing free boxes then gives \(\chi_V(0)\uparrow\infty\). Thus \(E h_0\to\infty\), \(h_{\max}\to\infty\), and the infimum of the transformed killing \(1/h_{\max}\) tends to zero. This deduction neither gives pointwise or in-probability divergence of \(h_0\), nor controls \(E[1/h_0]\).

The finite construction uses \(M=\sum_{i\in V}\sigma_i\). It does not directly define an infinite-volume marked process or a finite infinite-volume Poisson potential at criticality. Passing to such an object, controlling the transformed rates, and obtaining a continuum limit are additional problems.

## 4. The critical negative-killing pattern is realizable

The six directions form the cyclic list

\[
 (e_1,e_2,e_3,-e_1,-e_2,-e_3).
\]

The six prescribed negative shell sites \(v_r+v_{r+1}\) are distinct. For any fixed neighboring direction \(i\), exactly two of the four off-axis sites neighboring \(i\) occur in this list. Its axial site \(2i\) is positive. Hence the five neighbors of \(i\) other than the missing origin contain three plus signs and two minus signs. Their sum is one simultaneously for all six directions.

No incompatible cavity assignments have been made: the construction is one actual assignment to the 18 sites at lattice distance two. The spins at distance one and outside this shell are irrelevant to these influence coefficients. Consequently,

\[
 a_{i0}=\frac12\tanh(2\beta),\qquad
 k_0=1-3\tanh(2\beta).
\]

The use of the actual critical coupling is justified without a numerical estimate. With \(t=\tanh\beta\), the elementary high-temperature path bound and the count \(6\cdot5^{n-1}\) of possible length-\(n\) self-avoiding paths give exponential decay whenever \(5t<1\). More explicitly, for a graph ball \(S_R\), the finite-set boundary functional in Duminil-Copin–Tassion's proof of Theorem 2.1 is bounded by a constant times

\[
 t\sum_{n\ge R}6\cdot5^{n-1}t^n\longrightarrow0.
\]

The finite-set criterion therefore implies \(\beta<\beta_c\), and thus \(\tanh\beta_c\ge1/5\). The elementary double-angle formula now gives

\[
 \tanh(2\beta_c)\ge\frac5{13},\qquad
 k_0\le-\frac2{13}.
\]

Every specified sign has conditional probability at least \((1+e^{12\beta_c})^{-1}\). Sequential conditioning therefore gives probability at least

\[
 (1+e^{12\beta_c})^{-18}>0
\]

for the entire shell pattern, uniformly in containing free boxes. The same finite-energy bound applies in the infinite-volume Gibbs state. Thus the environment is an actual positive-probability critical Ising event, not a freely chosen list of mutually inconsistent conditional fields.

Finally, \(A\mathbf1=-k\) implies \(e^{tA}\mathbf1(s)>1\) for sufficiently small positive \(t\) at these marked states. This excludes nonnegative ordinary killing for the **same operator in the original marked coordinates**. It does not exclude the explicitly weighted transform already constructed, another enlargement of the state space, or a random-environment representation with different coordinates.

## 5. Independent exact check of cube precision

An additional reviewer calculation, run entirely in memory without writing any files, enumerated the 4096 edge subsets of the induced graph \(\{0,1\}^3\). Selecting parity boundaries \(\varnothing\), \(\{000,001\}\), \(\{000,011\}\), and \(\{000,111\}\) independently reproduced all four polynomials \(Z,P_1,P_2,P_3\) in (CP20).

The cube is the group \((\mathbb Z/2)^3\), and its covariance is a convolution kernel. Its Walsh characters give the four eigenvalue numerators \(N_0,N_1,N_2,N_3\) in (CP21), with multiplicities \(1,3,3,1\). Every numerator is positive for \(0<t<1\) because full support makes the spin covariance strictly positive definite.

For a displacement of Hamming weight two, the character sums grouped by character weight are \((1,-1,-1,1)\). For weight three they are \((1,-3,3,-1)\). The reviewer multiplied the corresponding products of the three other \(N\)'s and checked the following complete polynomial identities with exact integer arithmetic:

\[
 \sum_{s=0}^3(1,-1,-1,1)_s\prod_{r\ne s}N_r
 =-64t^8(1-t^2)^6(1+3t^2+7t^4+5t^6),
\]

\[
 \sum_{s=0}^3(1,-3,3,-1)_s\prod_{r\ne s}N_r
 =-64t^9(1-t^2)^6(1+t^2+3t^4+11t^6).
\]

Multiplication by \(Z/(8N_0N_1N_2N_3)\) gives both entries in (CP22), including the constants, powers and strict signs. This verifies the formulas for every \(0<t<1\), rather than only at one sampled temperature.

The conclusion is appropriately limited: the inverse covariance of this finite free cube has nonzero entries at both nonedge distances. It cannot itself be a nearest-neighbor matrix. Both entries are negative, so the example does not refute an M-matrix sign property. Averaging inverses of local operators, or eliminating auxiliary coordinates, can produce nonlocal precision and remains possible.

## 6. Calibration, provenance and remaining scope

The one-dimensional environment-independent coefficient \(a=\tfrac12\tanh(2\beta)\) is correct for the **infinite** homogeneous chain. A finite free endpoint instead has coefficient \(\tanh\beta\); the author's clarification prevents applying the calibration formula to that different geometry. The one-dimensional calculation is a consistency check, not a transfer theorem to three dimensions.

The proof of full-section stability reviewed here is self-contained finite Markov-chain algebra. The peer comparison with positive-potential transforms and the discussion of the Andres–Taylor random-walk theorem are not additional assumptions in that proof. No uniform ellipticity, spatial locality of the transformed potential, or homogenization hypothesis is verified by this review.

The resulting research contribution is an exact finite-Ising marked-state Green representation together with its noncircular positive transformation, an actual critical local obstruction to ordinary killing in the original coordinates, and an exact finite-cube obstruction to a literal nearest-neighbor precision. It does not establish non-Gaussianity, a pure-power normalization, convergence of the original spin field, or full Möbius covariance. The manuscript's explicit missing infinite-volume and scaling estimates are therefore retained.
