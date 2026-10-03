# From one positive-source deletion loss to complete operator stability

Research date: 2026-10-03. Read baseline: `a13695f868601bf82583e154f82753e3525d7f54`. The preceding current-collision note correctly does not infer random-deleted-domain convergence from the undeleted covariance tangent alone. This note supplies a conditional transfer: a small deletion loss for one fixed positive source, together with the already stated short-distance envelope, controls the ENTIRE spin and overlap operators on a bounded observation region. The transfer is deterministic and uniform over the deleted set. For the actual source-current law its expectation is controlled by the physical fourth defect. This is not a lower bound on that defect.

## 1. Finite model, scale, and the extra information being used

Let H_N be a finite free zero-field ferromagnetic nearest-neighbor Ising graph contained in Z^3, with the fixed critical coupling on its edges. It contains a selected observation set D_N and the support of the source below. It may be much larger than both. Let G_N(i,j) be its two-point function. Fix positive normalization numbers chi_N and a fixed nonnegative f in C_c^infinity(R^3). Write

\[
 M_N=(N^3\chi_N)^{-1/2}\sum_i f(i/N)\sigma_i,\qquad
 V_N=\mathbb E M_N^2.
 \tag{1}
\]

Assume V_N<=V_* and f(i/N)>=m>0 on D_N, uniformly in N. The selected smooth plateau in `selected-bubble-source-scales.md` has these properties. The compact observation cells are contained in one fixed box E. A cube D_N={-N,...,N-1}^3 is a convenient special case; proper marginals and bounded Jordan regions use their selected cells inside E.

The analytic input is the uniform envelope, for some 3/2<a<2,

\[
 0\le {N^3\over\chi_N}G_N(i,j)
 \le K\left({1+|i-j|_\infty\over N}\right)^{a-3},
 \qquad i,j\in D_N.
 \tag{2}
\]

The preceding selected-scale argument obtains (2) from its explicitly assumed inner susceptibility exponent and outer comparisons, using MMS. Finite free graphs are bounded entrywise by the infinite critical free state. This note does NOT prove the strict growth hypothesis rho>3/2, a pure-power normalization, or a covariance tangent. If an identification of the operator limit is made below, that tangent is a further input.

For ANY deterministic vertex set S of H_N, let G_N^S be the covariance of the free INDUCED graph H_N minus S, padded by zero at removed vertices. The source weights are retained on surviving vertices. Put

\[
 V_N^S=\mathbb E_{H_N\setminus S}M_N^2,\qquad
 \ell_N(S)=1-V_N^S/V_N\quad(V_N>0).
 \tag{3}
\]

GKS domain monotonicity gives 0<=G_N^S(i,j)<=G_N(i,j) entrywise and 0<=ell_N<=1. It does not make G_N-G_N^S positive semidefinite. For an edge with correlation t, deleting its first vertex gives difference [[1,t],[t,0]], of determinant -t^2. No Loewner comparison of this difference is used.

Let J_N map a site vector to N^(3/2) times its value on its cell of volume N^(-3), and act on the cell union inside L2(E). Define

\[
 \mathcal G_N=J_N(G_{N,D}/\chi_N)J_N^*,\qquad
 \mathcal T_N=J_N((G_{N,D}\circ G_{N,D})/m_N)J_N^*,
 \qquad m_N=\chi_N^2/N^3.
 \tag{4}
\]

Define their deleted counterparts by G_N^S. They are positive operators individually. If h_N(x,y)=N^3 G_N(i,j)/chi_N on the corresponding cells, their kernels are h_N and h_N^2, respectively. The square here is POINTWISE, not composition of operators. All diagonal cells are retained. The operators act as zero off the observation cells and on the orthogonal complement of step functions.

## 2. The positive source controls an L1 kernel difference

Set d_N=h_N-h_N^S>=0. Expanding the variance loss on the full source support, all summands are nonnegative. Restrict to D_N and use f>=m:

\[
 \boxed{\quad
 \int_{E^2}d_N(x,y)\,dx\,dy
 ={1\over N^3\chi_N}\sum_{i,j\in D_N}(G_N-G_N^S)_{ij}
 \le {V_N\over m^2}\ell_N(S)
 \le {V_*\over m^2}\ell_N(S).
 \quad}
 \tag{5}
\]

No assumption is made that S is independent of the spins, geometry, or source experiment. The assertion is pointwise in the chosen set, so it can subsequently be averaged under any law on S. The observable in (3) is evaluated in the newly deleted model, not by setting some spins to zero under the old measure.

For x,y in the cells of i,j, |x-y|_infty<=(1+|i-j|_infty)/N. Thus (2), with b=3-a, implies the useful continuum majorant

\[
 0\le h_N^S\le h_N\le K|x-y|_\infty^{-b},\qquad b=3-a\in(1,3/2),\quad x\ne y.
 \tag{6}
\]

The inequality holds uniformly even inside a diagonal cell. Consequently the cutoffs used next can be smaller than the mesh; there is no omitted lattice-diagonal remainder.

## 3. Quantitative deterministic norm theorem

**Theorem 1.** Under (1)--(2) and the positive plateau condition, constants independent of N, S and the outer graph satisfy

\[
 \boxed{\|\mathcal G_N-\mathcal G_N^S\|_{\mathrm{op}}
 \le C\ell_N(S)^{a/(a+3)},}
 \tag{7}
\]

\[
 \boxed{\|\mathcal T_N-\mathcal T_N^S\|_{\mathrm{op}}
 \le C\ell_N(S)^{(2a-3)/(a+3)}.}
 \tag{8}
\]

Both concern the full operators, including signed, set-dependent unit L2 test functions. The dependence of such functions on S is harmless because (7)--(8) hold for each S. Constants depend on the fixed envelope, observation box, plateau lower bound, and V_*, not on how S was selected.

**Proof.** A slightly general estimate handles both cases. Let 0<=k<=h<=K|x-y|^(-b), let d=h-k, and suppose integral d<=A ell with 0<=ell<=1. For p=1 or 2 put d_p=h^p-k^p>=0. If beta_p=3-pb>0, Schur's test on the near-diagonal kernel gives

\[
 \|d_p\mathbf1_{|x-y|<\varepsilon}\|_{\mathrm{op}}
 \le C\varepsilon^{\beta_p}.
 \tag{9}
\]

Here and below a kernel inside a norm denotes its integral operator. Pointwise,

\[
 d_p\le p h^{p-1}d,\qquad
 d_p^2\le p^2h^{2p-1}d.
\]

The far-diagonal Hilbert--Schmidt estimate is therefore

\[
 \|d_p\mathbf1_{|x-y|\ge\varepsilon}\|_{\mathcal S_2}
 \le C\ell^{1/2}\varepsilon^{-(2p-1)b/2}.
 \tag{10}
\]

Since beta_p+(2p-1)b/2=(a+3)/2, choose epsilon=ell^(1/(a+3)) for 0<ell<=1. Combining (9)--(10) proves

\[
 \|d_p\|_{\mathrm{op}}\le C\ell^{\beta_p/(a+3)}.
\]

For ell=0, nonnegativity and integral d=0 make every difference zero almost everywhere. Substituting p=1,2 proves (7)--(8). This is a domination/compactness argument; it is not a comparison of positive-semidefinite differences. QED.

The exponents are the output of this proof and are not claimed sharp. In particular the argument does not assert a Lipschitz estimate in ell. The allowed a<2 may be chosen arbitrarily close to two on the stated Coulomb selector, but a=2 is not inserted without its own uniform envelope.

## 4. Schatten-four transfer and full fourth-cycle stability

If the envelope holds with a>15/8, there is also the deterministic bound

\[
 \boxed{\|\mathcal T_N-\mathcal T_N^S\|_{\mathcal S_4}
 \le C\ell_N(S)^{\eta_a},\qquad
 \eta_a={8a-15\over4a+6}>0.}
 \tag{11}
\]

This does not assert full Hilbert--Schmidt control for the squared kernel. For a Coulomb tangent that stronger norm is ultraviolet divergent.

To prove (11), put p_0=2b=6-2a<9/4. Any symmetric kernel dominated by |x-y|^(-p_0) inside distance epsilon has S_4 norm at most

\[
 C\varepsilon^{(9-4p_0)/4}=C\varepsilon^{(8a-15)/4}.
 \tag{12}
\]

For completeness, square its operator and bound the resulting kernel by the convolution of k_epsilon(z)=|z|^(-p_0)1_(|z|<epsilon) with itself. Its squared L2 norm scales as epsilon^(9-4p_0). Finiteness follows by splitting the convolution near 0, near z and outside these neighborhoods: k*k is at most C|z|^(3-2p_0), square integrable at 0 exactly when 4p_0<9. The cutoff has bounded support. Multiplication by |E| bounds the trace integral. This argument only requires symmetry and an absolute kernel bound, not PSD of the difference. It is the same ultraviolet calculation independently recorded in `overlap-operator-tangent.md`.

The far part is bounded in S_2 by (10) with p=2, hence in S_4. Balancing (12) with C ell^(1/2) epsilon^(-3b/2) gives epsilon=ell^(2/(2a+3)) and (11). All unperturbed and deleted T_N have a common S_4 bound. As both are individually positive, their fourth traces are their S_4 norms to the fourth power, so

\[
 0\le\operatorname{tr}(\mathcal T_N^4)
       -\operatorname{tr}((\mathcal T_N^S)^4)
 \le C\ell_N(S)^{\eta_a}.
 \tag{13}
\]

The first inequality can also be checked directly by expanding the four-cycle into nonnegative kernel products. The second follows from the triangle inequality for S_4 and the bounded difference of fourth powers of its norms.

## 5. Random source-current deletion, and the limiting operators

Let Q_N be the source mixture in `source-cluster-collision.md`: ordered endpoints have weights w_xw_yG_xy/V_N, one sourced and one independent sourceless current are sampled, and their marked endpoint component is C_N^src. Repeated endpoints remain marked. The finite current cluster-factorization identity, equivalently the source-weighted version of Aizenman--Duminil-Copin (A.7), gives

\[
 \mathbb E_{Q_N}\ell_N(C_N^{\rm src})
 =\delta_N:={3V_N^2-\mathbb E M_N^4\over2V_N^2}.
 \tag{14}
\]

This identity is an identified primary/inherited input, not a new current representation. The primary finite switching proof and its exact endpoint normalization were rechecked. Jensen's inequality for the exponents in (7)--(11) gives

\[
 \boxed{\mathbb E_{Q_N}\|\mathcal G_N-\mathcal G_N^{C_N^{\rm src}}\|
 \le C\delta_N^{a/(a+3)},\quad
 \mathbb E_{Q_N}\|\mathcal T_N-\mathcal T_N^{C_N^{\rm src}}\|
 \le C\delta_N^{(2a-3)/(a+3)}.}
 \tag{15}
\]

For a>15/8 the analogous expected S_4 error is at most C delta_N^eta_a, as is the fourth-cycle discrepancy (13).

Now ADD the previously stated undeleted covariance-tangent input. Suppose the selected normalized two-point functions converge locally uniformly away from zero to C(x-y), and outer boxes have been chosen so that their finite-source/observation errors vanish. The prior ultraviolet proof gives deterministic limits G_N->G and T_N->T in operator norm, with kernels C and C^2 on the observation region. If delta_N->0, then

\[
 \boxed{\mathcal G_N^{C_N^{\rm src}}\longrightarrow\mathcal G,\qquad
 \mathcal T_N^{C_N^{\rm src}}\longrightarrow\mathcal T
 \quad\text{in mean operator norm}.}
 \tag{16}
\]

At a>15/8 the second convergence holds also in mean S_4 norm. Fixed-index eigenvalues follow from self-adjoint min--max. The fourth traces and the deleted overlap norm converge to the SAME values as the undeleted ones. No deleted-graph translation invariance, reflection positivity, or independent random-domain regularity is assumed.

This is a genuine random-deleted-operator conclusion that uses delta_N->0, not a claim that undeleted convergence alone suffices. It is still CONDITIONAL on the stated scale envelope, tangent where used, and vanishing normalized fourth defect. No fourth-defect lower bound or full field-law convergence on random domains has been proved.

Finite outer boxes are enlarged at fixed N to approximate the finite list of undeleted spin moments on the source and observation set, then chosen diagonally. The current law and deletion graph remain finite at every step. This procedure neither replaces an infinite-state window by its own finite free box nor assumes an infinite-volume marked-cluster law.

## 6. Scope and checks

The companion `source-cluster-capacity-and-deletion.md` shows that under the same selected-scale input source occupation measures can have positive Newtonian capacity with uniformly positive probability. It also provides an explicit compression example explaining why (16) and positive capacity do not already contradict each other. A boundary-sensitive identification of the deleted model remains necessary.

The standalone checker enumerates every vertex deletion on its finite graphs, recomputes the free induced-model covariance and tests the loss-to-L1 inequality. It independently checks signed operator bounds by rational PSD elimination, with separate near-row and far-Hilbert--Schmidt certificates for powers one and two. It also reconstructs the source-current law and (14) from exact support/parity weights. Universal continuum exponents rest on the written estimates above, not on finite-size extrapolation. There is no independent-agent, proof-assistant, or literature-wide novelty claim.
