# Source occupation capacity alongside vanishing deletion-operator loss

Research date: 2026-10-03. Baseline: `a13695f868601bf82583e154f82753e3525d7f54`. This continues the source-cluster collision result and the companion `random-deletion-operator-stability.md`. It replaces vertex counting by a potential-theoretic observable. The single- and two-visit current estimates imply tight occupation measures with finite Riesz energy and a nonzero chance of positive Newtonian capacity. On a vanishing-defect candidate branch these coexist with convergence of the random-deleted covariance operators to their undeleted limits. An explicit non-Ising kernel example prevents treating that coexistence as a contradiction.

The predecessor's `current-source-occupation.md` already controls source occupation and Green potentials under its assumptions. No first claim to occupation tightness or potential-theoretic control is made here. The contribution is the joint formulation with quantitative DELETED-operator stability, its explicit energy-topology limitation, and a finite probability bound requiring only the two-visit estimate.

## 1. Assumptions, actual finite current laws, and occupation densities

Use the finite graphs, normalization chi_N and fixed positive source of the companion note. Its analytic requirements are a uniform exponent 3/2<a<2, normalized spin-kernel envelope h_N(x,y)<=K|x-y|^(a-3), bounded source variance, and a positive plateau on D_N. For this note also require 0<v_-<=V_N<=v_+ and a nondegenerate source potential on D_N. These are supplied by the selected plateau construction, or by the stated positive Coulomb tangent and fixed smooth source. They are not established unconditionally at every critical scale.

Write Q_N for the marked sourced-plus-sourceless current law, C_N^src for its complete marked component, and

\[
 F_{N,i}=\mathbb E[M_N\sigma_i]
 =\sqrt{\chi_N/N^3}\,u_N(i/N),\qquad
 u_N(i/N)={1\over\chi_N}\sum_jG_N(i,j)f(j/N).
 \tag{1}
\]

Under the selected-scale source assumptions, u_N is bounded uniformly on D_N, and its squared spatial integral has a positive lower bound. When a covariance tangent C is additionally assumed, u_N converges uniformly to u_f=C*f, and V_N tends to v_f=integral f u_f>0.

Let E_N be the observation-cell union. Use SMEARED cell occupation rather than an atomic measure:

\[
 \mu_N(dx)={N^3\over\chi_N}
 \mathbf1_{\{\lfloor Nx\rfloor\in C_N^{\rm src}\cap D_N\}}\,dx.
 \tag{2}
\]

Thus mu_N(E)=|C_N^src intersection D_N|/chi_N and every measure is supported on the compact union of closed occupied cells in a fixed box E. Smearing is essential for continuum energy: atomic measures have infinite Newtonian self-energy, and those diagonal masses are not simply discarded.

The checked primary finite two-visit result, Aizenman--Duminil-Copin Proposition A.3, gives after source smearing

\[
 Q_N(i\in C_N^{\rm src})=F_{N,i}^2/V_N,\qquad
 Q_N(i,j\in C_N^{\rm src})\le2G_N(i,j)F_{N,i}F_{N,j}/V_N.
 \tag{3}
\]

These hold also on the diagonal and with hidden source vertices. The diagonal factor two is an upper bound, not an equality claim.

Let rho_N be the density in (2). Its first moment and second-moment density satisfy the EXACT normalization identities/inequality

\[
 \boxed{\mathbb E\rho_N(x)=u_N(x)^2/V_N,\qquad
 \mathbb E[\rho_N(x)\rho_N(y)]
 \le {2\over V_N}u_N(x)h_N(x,y)u_N(y),}
 \tag{4}
\]

on observation cells, and are zero outside. The right side is bounded by C|x-y|^(a-3) for x!=y. This holds even for two points in one cell. It includes the diagonal probability of the marked component and justifies the ultraviolet estimates below without an atom-removal convention.

## 2. Uniform energy, a quantitative positive-capacity event, and weak limits

For 0<s<a define Riesz energy with the Euclidean norm by

\[
 I_s(\mu)=\iint |x-y|_2^{-s}\,d\mu(x)d\mu(y).
 \tag{5}
\]

Changing between the Euclidean and maximum norm only changes fixed constants. Integrating (4) gives constants m_->0, m_2<infinity and e_s<infinity with

\[
 \boxed{\mathbb E\mu_N(E)\ge m_-,\qquad
 \mathbb E\mu_N(E)^2\le m_2,\qquad
 \mathbb E I_s(\mu_N)\le e_s.}
 \tag{6}
\]

Indeed the last local radial integral is proportional to integral_0^R r^(a-s-1)dr, finite exactly for s<a. No uniform bound on an arbitrary fixed source-endpoint pair is used; it is the actual nonnegative source mixture.

For a compact set K define capacity by its energy variational formula

\[
 \operatorname{Cap}_s(K)=\sup_{\nu\ne0,\ \nu\ge0,\ \operatorname{supp}\nu\subset K}
 {\nu(K)^2\over I_s(\nu)}.
 \tag{7}
\]

For s=1 this is Newtonian capacity in the convention with kernel 1/|x-y| (no 4pi factor). The trial measure mu_N provides a lower bound, so no existence theorem for an equilibrium measure is required.

A quantitative consequence of (6) is useful. Let p_0=m_-^2/(4m_2). The second-moment inequality gives P(mu_N(E)>=m_-/2)>=p_0. Markov's inequality gives P(I_s(mu_N)>2e_s/p_0)<=p_0/2. Hence

\[
 \boxed{P\left(\operatorname{Cap}_s(\operatorname{supp}\mu_N)
             \ge c_s\right)\ge p_0/2,\qquad
 c_s={m_-^2p_0\over8e_s}>0.}
 \tag{8}
\]

The event can, more specifically, require both mass at least m_-/2 and energy at most 2e_s/p_0. With ell_N the loss of the WHOLE marked component and delta_N=E ell_N, the same union bound gives

\[
 \boxed{P\left(\mu_N(E)\ge m_-/2,\ I_s(\mu_N)\le2e_s/p_0,
                     \ell_N(C_N^{\rm src})\le\varepsilon\right)
 \ge p_0/2-\delta_N/\varepsilon.}
 \tag{9}
\]

This strengthens a vertex-count description to an energy-controlled random charge. It does not identify capacity with the physical deletion loss.

There is also a joint limiting formulation. The laws of finite measures mu_N on the fixed compact E are tight by their first-moment bound and compactness of bounded-mass measure sets. Along a subsequence they converge in law weakly as measures. The second mass moment in (6) makes the total mass uniformly integrable. If the undeleted tangent and source potential limits are assumed, any limiting random measure mu obeys

\[
 \mathbb E\mu(dx)={u_f(x)^2\over v_f}\mathbf1_D(x)\,dx,
 \tag{10}
\]

and its second-moment measure is bounded above by

\[
 {2\over v_f}u_f(x)C(x-y)u_f(y)
                    \mathbf1_D(x)\mathbf1_D(y)\,dx\,dy.
 \tag{11}
\]

For (10), test against bounded continuous functions and use mass uniform integrability. For (11), apply the nonnegative Portmanteau inequality to continuous bounded kernels on E^2, then use (4), convergence away from the diagonal and the uniform integrable envelope to pass the deterministic upper bound. This does not assume uniform integrability of the square of total mass. Finite-energy lower semicontinuity, obtained by first truncating the kernel in (5), gives E I_s(mu)<=e_s. Countably many s in (0,a) can be retained on one subsequence.

In particular, the limiting measure is nonzero with positive probability, and on that event it has finite Newtonian energy and positive-capacity support. This is a subsequential law of RESTRICTED occupation measures. It does not assert convergence of the complete random current, of the whole marked cluster, or of any infinite-volume current configuration.

## 3. What a vanishing-defect Coulomb branch would now imply

In addition to the selected-scale envelope, suppose that the undeleted covariance tangent is C(x)=c/|x| and that the normalized source fourth defect delta_N tends to zero. The latter would follow from Gaussian fourth-moment convergence for the chosen smooth source, but neither premise is established here for the actual full critical sequence.

The companion theorem gives mean-operator convergence of BOTH random-deleted kernels to C and C^2 on D; at a>15/8 the squared kernel also converges in mean Schatten-four norm. Choose epsilon_N=sqrt(delta_N)+1/N in (9). With probability bounded away from zero, a positive-capacity occupation measure is therefore carried by cells in a cluster whose source deletion loss tends to zero; the entire normalized deleted covariance operators converge to the same limits as before deletion.

The fixed smooth source from the earlier Coulomb ball calculation can be used: choose a mollifier positive near the origin. Its convolution with the unit-ball indicator is positive on the closed ball; compactness supplies the strictly positive plateau lower bound needed in (5) of the companion note. Its smoothing radius is fixed before N tends to infinity, and its source ratio still exceeds one half. No moving singular probe is introduced.

All statements can be realized in finite outer free boxes chosen diagonally after fixing each observation/source scale. Domination by the infinite critical covariance retains the uniform envelopes. Only finitely many undeleted spin moments and matrix entries need approximation at each step. No assumption of convergence on arbitrary random-deleted domains is made: the new loss-to-operator theorem is what supplies that specific conclusion.

## 4. Why this is not a contradiction: singular probes and a precise compression guard

The occupation measures are not uniformly bounded L2 test functions. Their densities satisfy the elementary exact identity

\[
 \boxed{\|\rho_N\|_{L^2(E)}^2={N^3\over\chi_N}\mu_N(E).}
 \tag{12}
\]

Under the critical infrared upper bound chi_N<=C N^2, the right side diverges at least linearly in N on any event with mass bounded below. Thus operator-norm convergence on L2 does not allow substitution of rho_N with an N-independent bound. Finite Newtonian energy is a weaker, distributional regularity, not an L2 norm bound. In particular one cannot deduce boundary values of a limiting kernel by testing (16) of the companion note against these charges without an additional energy-topology estimate.

There is an explicit analytic guard, independent of Ising. Let E=(-2,2)^3 and let G and T have kernels |x-y|^(-1) and |x-y|^(-2), respectively. Their positivity follows, for example, by integrating the positive Gaussian kernels exp(-t|x-y|^2) with weight t^(s/2-1)/Gamma(s/2) to obtain |x-y|^(-s), for s=1,2. They are compact by a near-diagonal Schur cutoff and a far-diagonal Hilbert--Schmidt approximation. G is Hilbert--Schmidt, and T belongs to Schatten-four by the same convolution calculation as in the operator-tangent note. Let

\[
 S_\varepsilon=[-1/2,1/2]^2\times[-\varepsilon,\varepsilon],\qquad
 P_\varepsilon f=\mathbf1_{E\setminus S_\varepsilon}f.
\]

The sets have volume 2epsilon but uniformly positive Newtonian capacity: the unit-area measure on the central square is supported in every S_epsilon. Its energy is at most 8, since for each point the planar row integral is bounded by integral_[-1,1]^2 1/max(|x_1|,|x_2|)dx=8. Hence Cap_1(S_epsilon)>=1/8.

Nevertheless

\[
 \boxed{P_\varepsilon G P_\varepsilon\to G\ \text{in }\mathcal S_2,
 \qquad P_\varepsilon T P_\varepsilon\to T\ \text{in }\mathcal S_4.}
 \tag{13}
\]

For G, the squared difference kernel is supported where x or y belongs to S_epsilon and its row integral is uniformly bounded, so its S_2 norm squared is O(epsilon). For T, P_epsilon tends strongly to the identity and has norm at most one. Approximate the S_4 operator T by finite-rank operators; multiplication by P_epsilon converges on each finite-rank term and preserves a uniform bound on the S_4 error. This proves the second limit. Bounded positive sources have a covariance loss O(epsilon), since the Coulomb row integral is finite.

The compressed kernels have zero rows on the removed slabs, are individually PSD, and obey the same entrywise domination as the Ising deletion kernels. Their squared kernels are exactly the compressed overlap kernels in (13). Thus those properties, positive capacity and the proved operator convergence DO NOT logically force a contradiction. These are masked fields retaining every surviving original correlation, not free Ising models on a deleted graph and not a Dirichlet Gaussian free field.

Even on one Ising edge with t=1/2, deletion and Gaussian conditioning differ: the surviving spin variance after deleting the other site is 1, whereas the covariance Schur complement is 1-t^2=3/4. A Gaussian Dirichlet/conditioning rule for the random-deleted scaling limit is therefore an additional substantive claim, not a finite-lattice identity.

## 5. The next actual mathematical obligation

A useful missing statement would show that, in the specified critical lattice and under its actual source-current law, a positive-capacity occupied set has a nonvanishing chance of causing a definite source/covariance loss. Equivalently one could prove a boundary-sensitive convergence result in an energy topology that identifies deletion with a genuine absorbing/Dirichlet effect. The compression guard shows why the already proved L2 operator convergence alone is insufficient.

No such capacity-to-loss estimate is proved here. The new result is the quantitative direction FROM small source loss TO complete random-deleted-operator stability, coupled to a positive-capacity occupation law. It neither supplies the reverse direction nor proves a non-Gaussian critical limit. Pure-power normalization, unique full field-law convergence and special conformal covariance remain separate obligations.

## Evidence

The standalone checker separately enumerates original Ising configurations in each deleted induced graph and the marked current support/parity law. It tests exact deletion expectations, the first/second occupation moments, nonnegative regularized energy bounds, and the probability algebra behind (8)--(9). Its finite energy kernel is explicitly labeled a regularized grid kernel; the continuum singular-energy estimates rely on (4)--(6), not on approximating a diagonal integral by a point value. The analytic slab counterexample and compact-operator convergence are fully proved above. No independent-agent, proof-assistant or literature-wide novelty claim is made.
