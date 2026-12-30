**Publication record, batch121:** MDS-v1 has passed the [complete nonauthor review](../../../../work/review-microscopic-record-defects-and-stress-boundary.md), with zero mandatory corrections. The original author freeze below is preserved unchanged; its pending status records the time of that freeze.

# Microscopic records under downward defects: a joint transport budget and the stress boundary

**Unit:** Ising 3.3.3. **Author:** /root/review_native_initial_cost (NI).
**Date:** 2026-10-09 UTC. **Status:** new author candidate, pending complete nonauthor review.
Root supplied the research direction and requested preservation of actual local records, normalizers and the raw stress sum; root supplied no step of the proof below. Existing DS/BW/CF/AS and their reviews are credited as prior inputs, not new independent votes.

The positive result is an explicit joint coupling of the actual field and finitely many physical spins, including its indispensable cross-deficit. It yields an inserted-moment estimate for the original plaquette D_x and star companion R_ij when the defect is spatially separated. The absolute raw stress sum is kept and remains unpaid. Two exact original-lattice tests show why ordinary marginal stability alone cannot remove that cost. No continuum stress, Ward identity or conformal scaling limit is asserted.

## 1. Reference laws and finite joint record

On a finite free graph let J_e>=K_e>=0 be finite zero-field ferromagnetic couplings. Write mu_J, mu_K for the normalized spin laws, G_J(u,v)=mu_J(sigma_u sigma_v), and
\[
 \mathcal D(p,q)
 =\sum_{u,v}p_u q_v\{G_J(u,v)-G_K(u,v)\}.
 \tag{MD1}
\]
Every coefficient in braces is nonnegative. The form is symmetric but need not be positive semidefinite on signed vectors.

Let v_x lie in a real Hilbert space E, and let w_x>=||v_x|| be deterministic. Fix a finite physical set S with no duplicated coordinates, and theta>0. Repetition of a physical label in any later observable means repetition of the same spin, not another independent copy. Put
\[
 Y(\sigma)=\sum_xv_x\sigma_x,\qquad Z_S=\sum_{z\in S}\sigma_z,\qquad
 A=\mathcal D(w,w),\ B=\mathcal D(w,1_S),\ C=\mathcal D(1_S,1_S).
 \tag{MD2}
\]
There is a coupling of the two complete spin configurations, with precisely their free marginals, such that
\[
 E\|Y^J-Y^K\|_E^2+
 \theta^2 E\sum_{z\in S}(\sigma_z^J-\sigma_z^K)^2
 \le A+2\theta B+\theta^2C.
 \tag{MD3}
\]
The coupling can depend on v,w,S,theta; no simultaneously optimal coupling for all these choices is claimed.

Proof. Use the finite ordered FK coupling and coefficient-one coloring construction proved in DS10–18. Its applicability to arbitrary Hilbert vectors is already explicit in DS; the application to physical records here does not claim a new FK theorem. Apply it to
\[
 \widetilde v_x=(v_x,\theta(1_{\{x=z\}})_{z\in S})
       \in E\oplus\mathbb R^S,\qquad
 \widetilde w_x=w_x+\theta1_S(x)\ge\|\widetilde v_x\|.
 \tag{MD4}
\]
For completeness, within a coarse FK cluster give the fine clusters independent uniform signs and choose anchor i with probability W_i/sum_j W_j, independently of those signs, where W_i is the sum of tilde w over fine cluster i. The coarse sign is the selected sign. Both marginal colorings are correct. Conditional on anchor i, the quadratic vector difference is at most (W-W_i)^2+sum_{j!=i}W_j^2; its average is W^2-sum_i W_i^2. Different coarse clusters have mean-zero differences. The expected cost is thus the difference of the two tilde-w envelope variances, exactly MD3. Zero-weight clusters contribute zero and receive a fresh sign. This proves the stated coupling without a change of measure on either marginal.

## 2. Actual edge-response budget for all three deficits

Now take J to be the original homogeneous beta>0 NN cubic reference, and K a deterministic finite downward modification. Set
\[
 d_e=\beta-K_e,\quad D=\sum_ed_e,\quad
 F_w(u)=\sum_yw_yG(u,y),\quad h_S(u)=\sum_{z\in S}G(u,z),
 \qquad G=G_\beta.
 \tag{MD5}
\]
The notation is first finite-volume. Bounds with the original infinite-volume G also hold because finite free correlations are at most their free infinite-volume limits.

The BW/DS pair covariance inequality, including all coincidences, is
\[
 0\le\operatorname{Cov}_{J'}(\sigma_u\sigma_v,\sigma_y\sigma_z)
 \le G_{J'}(u,y)G_{J'}(v,z)+G_{J'}(u,z)G_{J'}(v,y).
 \tag{MD6}
\]
The upper bound is the four-label pairing bound minus its directly paired term; the lower bound is the finite-current switching comparison. At zero couplings use finite-graph continuity. Along K+s(beta-K), G_{J'}<=G. Expanding nonnegative p,q and integrating the actual edge derivative gives
\[
 \mathcal D(p,q)\le
 \sum_{e=\{u,v\}}d_e
 \{F_p(u)F_q(v)+F_p(v)F_q(u)\}.
 \tag{MD7}
\]
There is no missing beta: d_e is variation of the dimensionless coupling itself. Consequently the same actual coupling in MD3 obeys
\[
 E\|Y^J-Y^K\|^2+\theta^2E\sum_S(\sigma^J-\sigma^K)^2
 \le
 2\sum_{e=\{u,v\}}d_e
   [F_w(u)+\theta h_S(u)][F_w(v)+\theta h_S(v)].
 \tag{MD8}
\]
The source-to-record cross term has not been deleted or replaced by a signed covariance Cauchy–Schwarz inequality.

## 3. Original M0 normalization and completion

Return to mu=mu^f_{beta_c} on Z^3, and use exactly WM2/DS1 on an original mesh set A:
\[
 \Phi_a(f)=b_a\sum_x f(ax)\sigma_x,\quad b_a\ne0,\qquad
 \sup_{a\in\mathcal A}\mu[\Phi_a(\rho)^2]\le\mathfrak M,\quad
 \rho\in\mathcal S,\quad \rho\ge0,\quad \rho\ge1\text{ on }[-2,2]^3.
 \tag{MD9}
\]
The arbitrary nonnegative nonzero bump extension is only the sufficiently small part of the same meshes, as in M17–18. This premise is not established here. We retain the envelope convention \(\mathcal W(h)=\sum_{k\in\mathbb Z^3}\sup_{z\in k+[0,1)^3}|h(z)|\), and restrict to \(a\in\mathcal A\subset(0,1/4]\) as in WM2.

For a fixed finite vector of real Schwartz tests choose E=R^m,
v_x=b_a(f_1(ax),...,f_m(ax)), and w_x=|b_a|sum_j|f_j(ax)|. WM7 then supplies the uniform bound
\[
 F_w(u)\le L_a,\qquad
 L_a=\mathfrak M\,a^3|b_a|^{-1}\,
          \mathcal W\!\left(\sum_j|f_j|\right).
 \tag{MD10}
\]
For a single whole-field coupling instead use DS24–26: E=H*, v_x=b_a delta_{ax}, w_x=|b_a|rho_H(ax). Here H is the completion of smooth compactly supported tests in \(\|f\|_H^2=\sum_{|\alpha|\le2}\int(1+|z|^2)^{m_0}|\partial^\alpha f(z)|^2\,dz\), with fixed integer m0>3, and \(\rho_H(z)=C_{m_0}(1+|z|^2)^{-m_0/2}\) dominates \(\|\delta_z\|_{H^*}\). The same formula uses W(rho_H), which is finite. Thus for either choice define
\[
 Q_{a,S,\theta}
 =2\sum_{e=\{u,v\}}d_{a,e}
       [L_a+\theta h_S(u)][L_a+\theta h_S(v)].
 \tag{MD11}
\]
The joint field/local-spin quadratic cost is at most Q. Its constants depend on the displayed fixed source envelope or fixed H, M0 and beta_c; they do not depend on the size or location of the changed graph. There is no inverse minimum remaining coupling. Genuine deleted edges are allowed.

At fixed a, K_a differs on a finite edge set and S is finite, though both may depend on a. Construct the finite-free-box couplings first. Compactness of pairs of complete spin configurations gives a subsequential joint outer limit with marginals mu and the actual normalized finite-density perturbation mu_{K_a}. The finitely many marker spins are cylinder functions. Fixed-a sums against Schwartz tests, or |b_a|rho_H, have uniformly absolutely summable tails over configurations; the same is true in the H* norm. Truncate those sources, pass the outer limit, then remove the tails. This proves MD3/8/11 on the original infinite free state. This coupling subsequence is at fixed a and does not select a scaling-limit subsequence.

No conditional law of a graph chosen by currents or observed spins has been replaced by mu_K. External mixtures of deterministic K may be integrated only with their actual independently supplied mixture weights; arbitrary posterior-selected defects are outside this statement.

## 4. Retaining D_x and R_ij in mixed moments

Let O be any bounded real function of the physical spins in S. Let F_a=prod_{j=1}^n Phi_a(f_j), for a fixed n and fixed real Schwartz tests. Put M_O=||O||infty and osc(O)=max O-min O. For spins s,t on S,
\[
 |O(s)-O(t)|^2
 \le\frac{\operatorname{osc}(O)^2}{4}
               \sum_{z\in S}(s_z-t_z)^2.
 \tag{MD12}
\]
Both marginals have every fixed field moment bounded by the same original envelope, by the finite Ising pairing bound and G_K<=G. Under the MD3 coupling, telescope the n field factors while keeping O^K in those terms, and then change O. Cauchy–Schwarz pays the one changed field in L2; Holder pays the remaining fixed number of field factors using their true marginal moments. The last term uses MD12 and the L2 norm of F_a. Therefore
\[
 |\mu_K(O F_a)-\mu(O F_a)|
 \le C_{n,\mathbf f,\mathfrak M}
 \left(M_O+\frac{\operatorname{osc}(O)}{2\theta}\right)
 \sqrt{Q_{a,S,\theta}}.
 \tag{MD13}
\]
For n=0 take an empty field vector, w=0 and L_a=0; the field-telescope term is absent and the marker term remains. Odd/even identities may make a particular response zero, but are not needed for this bound. The right side retains the actual same-law uncentered observable, with no replacement by a field posterior.

In the original plaquette labels (0,1,2,3) from CF, take D_x=sigma_1 sigma_2-sigma_0 sigma_3. In the original star take D_ij=p_i-p_j and R_ij=D_ij H_ij/2, with p_i=sigma_{x-e_i}sigma_{x+e_i}, H_ij=sigma_x(sigma_{x-e_i}+sigma_{x+e_i}+sigma_{x-e_j}+sigma_{x+e_j}). All these observables have sup norm at most 2; for R_ij this follows because D_ij!=0 forces H_ij=+/-2. Thus MD13 applies to each, with at most five marker spins and all overlaps left intact. The physical tensor coefficient beta_c/2 is included when passing to Q^0.

This does not alter CF's exact restoration identities. For four deleted plaquette edges, with nu_0 their true free deletion law, H_square their edge sum and Z_square=nu_0 exp(beta_c H_square),
\[
 \mu[D_xF]=Z_\square^{-1}\nu_0[D_xF].
 \tag{MD14}
\]
For the two-axis star the corresponding exact normalized two-vector is
\[
 \binom{\mu(D_{ij}F)}{\mu(R_{ij}F)}
 =Z_{ij}^{-1}
  \begin{pmatrix}\cosh(2\beta_c)&\sinh(2\beta_c)\\
                  \sinh(2\beta_c)&\cosh(2\beta_c)\end{pmatrix}
  \binom{\nu_0^{ij}(D_{ij}F)}{\nu_0^{ij}(R_{ij}F)}.
 \tag{MD15}
\]
These are cited from CF21/24 and follow from D_x H_square=0 and D_ij H_ij^2=4D_ij pointwise. MD13 estimates changes of a retained record; it does not discard either the actual normalizer or the companion R_ij.

## 5. Spatially separated defects and the unaltered raw stress sum

Define the actual reference modulus g(ell)=sup_{||x||infty>=ell}G(x). If every endpoint of every changed edge has lattice distance at least ell from S and |S|<=k, then h_S<=k g(ell) there. Taking theta=1 in MD11 gives
\[
 Q_{a,S,1}\le 2D_a[L_a+k g(\ell)]^2.
 \tag{MD16}
\]
This is a proved spatially resolved local estimate; it retains the original G and actual dose. It does not replace a remaining-domain propagator by an equality.

The classical real-space critical infrared bound, stated for this precise free NN model in Duminil-Copin–Panis 2404.05700v2, Eq.(1.6), gives g(ell)<=C/(1+ell) in dimension three. Only that recorded statement and model scope are used, not their new lower-bound theorem or a presumed critical power law. Hence when ell>=r0/a for a fixed r0>0, and b_a=c a^{3-Delta},
\[
 |\mu_K(O F_a)-\mu(O F_a)|
 \le C\sqrt{D_a}\,(a^\Delta+a/r_0),\qquad 1/2<\Delta<1.
 \tag{MD17}
\]
For a curve-sized dose D_a=O(a^{-1}), this tends to zero for a fixed local record. Without a fixed pure power, replace a^Delta by a^3/|b_a|. This is a finite-record conclusion under M0, not a uniform statement for all microscopic records at once.

For a finite family of the actual local tensor records O_x, whose sup norms and oscillations are uniformly bounded, with physical coefficients c_x and the same fixed tests F_a, linearity and the separate legitimate local estimates imply
\[
 |\mu_K((\sum_xc_xO_x)F_a)-\mu((\sum_xc_xO_x)F_a)|
 \le C\sum_x|c_x|\sqrt{Q_{a,S_x,1}} .
 \tag{MD18}
\]
The separate couplings here are used only to bound individual differences of expectations; a common optimized coupling for all x is not claimed. The actual diagonal trace and off-diagonal factor two can be included in c_x; there is no a^3 inserted into the raw sum.
For uniformly bounded coefficients on a fixed physical support, sum|c_x|=O(a^{-3}). Even if the same separation applies to every record, MD17/18 only yield
\[
 C a^{-3}\sqrt{D_a}\,(a^\Delta+a/r_0).
 \tag{MD19}
\]
This upper bound does not vanish even for a fixed nonzero dose, and it does not pay the signed Ward/SCT sum. A failure of this absolute upper certificate is not a lower bound on the actual response. The source-dependent angular cancellation from WM16/CF29 remains necessary to that route.

## 6. The cross-deficit cannot be omitted: an actual cubic test

The matrix G_J-G_K has zero diagonal; it is generally not positive semidefinite. In particular MD3 cannot be replaced by A+theta^2 C using a supposed B^2<=AC.

Choose neighboring vertices u,v in the original cubic graph, let Y=sigma_u and S={v}, and remove only their edge. Then A=C=0, because both one-spin variances are exactly one under both zero-field laws. Nevertheless
\[
 B=G_\beta(u,v)-G_K(u,v)
  =\int_0^\beta
       \operatorname{Var}_{\mu_{K+t1_{\{u,v\}}}}
                           (\sigma_u\sigma_v)\,dt>0.
 \tag{MD20}
\]
This holds already in any finite free cubic box containing the pair. It survives the prescribed free limit. With
epsilon_beta=(1+exp(12beta))^{-1}, single-site finite energy gives both conditional choices at probability at least epsilon_beta for all intermediate couplings in [0,beta]. Therefore Var(sigma_u sigma_v)>=4epsilon_beta(1-epsilon_beta) and B>=4beta epsilon_beta(1-epsilon_beta).
The two separate one-spin laws are identical across the deletion, but their joint law is not. A coupling making both spins equal almost surely would preserve their joint correlation and contradict MD20. Thus the cross term is a real original-model cost, not an artifact of a general latent-variable example.

## 7. Local stress tilts are outside the downward free-mixture class

This is a narrow method obstruction, not a nonconformality result. Use either a plaquette pair A=sigma_1sigma_2, B=sigma_0sigma_3, or the two opposite-neighbor star pairs A=p_i, B=p_j. In the original homogeneous free state, the actual cubic symmetry gives mu A=mu B=:g. Let D=A-B and p=mu(D!=0)>0. Finite energy ensures positivity, uniformly in free boxes having the appropriate local reflection symmetry and then in their cofinal free limit. For example p>=2epsilon_beta^4 by prescribing the four distinct neighbor/plaquette spins in the two exchanged configurations.

For the true local tilt mu_theta=exp(theta D)mu/Z_theta,
\[
 Z_\theta=1+p(\cosh2\theta-1),\qquad
 \mu_\theta A=\frac{g+p\sinh2\theta}{Z_\theta},\qquad
 \mu_\theta B=\frac{g-p\sinh2\theta}{Z_\theta}.
 \tag{MD21}
\]
Indeed D takes 0,+2,-2 and symmetry gives probability p/2 to each nonzero value. On D=0, A=B, and its contribution to mu A is g; the other two contributions cancel at theta=0. This proves every numerator and its actual denominator.
For theta>0,
\[
 \mu_\theta A-g
 =\frac{p[\sinh2\theta-g(\cosh2\theta-1)]}{Z_\theta}
 \ge \frac{p(1-e^{-2\theta})}{Z_\theta}>0 .
 \tag{MD22}
\]
For theta<0 the same assertion holds with B and |theta|. In contrast, every zero-field free mu_K with K<=beta satisfies mu_K A<=g and mu_K B<=g by the actual two-point coupling monotonicity. The same inequalities survive any positive probability mixture of those normalized free laws. Thus no nonzero tilt in MD21 equals such a mixture. The physical single shear or tracefree diagonal stress tilt is one of these tilts after its exact +/-beta/2 coefficient is included.
This excludes only representation by downward free-law mixtures. It does not contradict AS's positive annealed NN construction, which permits upward couplings and keeps the partition-function-biased mixing law. It does not exclude a signed representation, an actual conditional record law, or a separately proved continuum coordinate comparison.

## 8. Even one deleted plaquette forbids naive record matching

Let nu_0 delete the four plaquette edges and let D=D_x. The same pointwise identity used in MD14 gives D^2 exp(beta H_square)=D^2, so
\[
 \mu D^2=Z_\square^{-1}\nu_0D^2,\qquad
 \cosh^4\beta\le Z_\square\le e^{4\beta},\qquad
 \nu_0D^2\ge8\epsilon_\beta^4.
 \tag{MD23}
\]
For the lower normalizer bound expand the four added edges as cosh beta times (1+tanh beta sigma_e); every resulting even-spin monomial has nonnegative expectation under the actual ferromagnetic deletion law, including repeats. The constant term alone proves it. The upper bound is pointwise H_square<=4. The final bound prescribes the two D=+/-2 configurations as above, now under couplings still at most beta.

For any probabilistic coupling of those two free spin laws, the reverse triangle inequality in L2 therefore gives
\[
 E(D^\mu-D^{\nu_0})^2
 \ge 8\epsilon_\beta^4(1-\cosh^{-2}\beta)^2>0.
 \tag{MD24}
\]
Even comparing D^mu with Z_square^{-1}D^nu does not give vanishing L2 cost: the same argument gives at least 8epsilon_beta^4 e^{-4beta}(1-cosh^{-2}beta)^2. These bounds concern random-variable coupling, not signed-measure equality. MD14 remains an exact equality for every F on the common spin configuration space; this is not a contradiction and does not disprove a signed-response route. The test explains why plain-field W2->0 for a fixed plaquette deletion does not imply matching its microscopic stress record, with or without simply scaling that record by the local normalizer.

## 9. Scope, credit and remaining work

MD3 is a marked application of the existing DS Hilbert coloring lemma, with the cross term retained rather than a new FK representation. MD7/8 use the existing BW/DS pair covariance and original WM source envelope. MD14/15 are precisely CF's prior identities. The derived joint-record budget, its inserted-moment application and the concrete distinctions MD20–24 are the additions of this note. None establishes a new critical exponent, M0, source-dependent Ward amplitude, or signed SCT cancellation.

The independent bounded exploration also considered replacing a stress insertion by an ordinary field transport, applying a scalar plaquette identity to diagonal R_ij, and suppressing the cross term by covariance Cauchy–Schwarz. MD15, MD20 and MD23–24 identify why those operations are not legitimate. The separated-record estimate MD17 is positive but its raw sum MD19 is explicitly insufficient. No failure of the original Ising conformal target is inferred.

All finite/critical/source passages and old roles are detailed in the source ledger. There was no prefreeze proof feedback from root or another agent, no code enumeration, and no modification of another unit, prior frozen object, repository path, tree, ref or Forum. A full independent nonauthor review is still required before adoption.
