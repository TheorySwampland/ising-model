# A scale bound for the actual plane flip influences

Ising **3.3.7**, batch **011**. Author: **surface_influence011**. Research date: **2026-10-11 UTC**. Repository source snapshot: **10ca00b79a25321da9d5e850f9a72963e11e7dde**; local source files are independently identified in the handoff. The complete original problem remains **OPEN**.

**Main result, conditional on H2.** For every fixed real smooth compact bulk source supported a strictly positive distance above the coordinate plane, let \(M_a(f)\) be its conditional mean given the *entire actual microscopic plane*. Under the unproved bulk two-point hypothesis H2 from [boundary-screening](boundary-screening.md),
\[
 \boxed{\quad
 E_\pi\sum_{z\in\mathbb Z^2}|D_zM_a(f)|^2
       \le C_f a^{2\Delta-1}\longrightarrow0 .
 \quad}                                                   \tag{SI1}
\]
Here \(D_z\) is the full difference between fixing plane spin \(z\) to plus and to minus, with every other plane spin retained, and \(\pi\) is the original critical plane marginal. The estimate covers the whole plane, including its tangential tail. It requires neither a surface critical exponent nor a Gaussian bulk law.

The first comparison below holds for **every** deterministic mixed-sign boundary pattern. The gain in SI1 is an **average under \(\pi\)**, not a uniform estimate over all such patterns. Its new ingredient is the exact mirror difference for the *average conditional covariance*, followed by a discrete normal difference on the smooth source. This also proves a two-sided, up-to-constants scale estimate for the average single-site influence. It does not identify the full boundary information with the smooth trace, or prove bulk non-Gaussianity.

## 1. Model, differences, and the hypotheses actually used

Keep exactly the original three-dimensional nearest-neighbor, unit-coupling, zero-field critical free state:
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\qquad
 G(x)=E_\mu[\sigma_0\sigma_x],\qquad
 P=\{0\}\times\mathbb Z^2,\qquad H=\{1,2,\ldots\}\times\mathbb Z^2.
                                                               \tag{SI2}
\]
Write \(\theta(n,w)=(-n,w)\), \(\mathcal B=\sigma(\sigma_P)\), and let \(\pi\) be the law of \(\tau=\sigma_P\). The normalization and source class are
\[
 U_a(f)=ca^{3-\Delta}\sum_{x\in H}f(ax)\sigma_x,\qquad
 f\in C_c^\infty((0,\infty)\times\mathbb R^2;\mathbb R),
 \quad c>0,\quad\tfrac12<\Delta<1,\quad a>0.                    \tag{SI3}
\]
For every fixed \(a\), this is a bounded observable depending on finitely many spins. Constants may depend on \(f,c,\Delta,\beta_c\), including the positive distance of its fixed support from the plane. No uniformity for sources approaching the plane with \(a\) is claimed.

The inherited H2 hypothesis is convergence, for **all real meshes** \(a\downarrow0\) and every pair of real compact smooth bulk tests, to the normalized Riesz covariance:
\[
 E_\mu[U_a(f)U_a(g)]\longrightarrow
 \iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy .                       \tag{H2}
\]
The sum defining a general bulk test in H2 runs over all of \(\mathbb Z^3\). This hypothesis is a still-unproved part of the original problem. The estimate SI1 uses only its already proved consequence [BS16](boundary-screening.md),
\[
              0\le G(x)\le C(1+|x|)^{-2\Delta}.                \tag{SI4}
\]
The more precise mean-response limit in Section 8 also uses BS7--BS8, the locally uniform off-diagonal lattice kernel limit. Their complete proof and complete independent review were read. Thus SI1 also holds if SI4 is given directly with this normalization and exponent range; H2 is one specified sufficient hypothesis.

The original infinite-plane product from [information-flow, IF1--IF3](information-flow.md) supplies a canonical half-space kernel \(\nu^\tau\), for all plane patterns, such that the conditional upper and lower half-space laws under \(\mu\) are \(\nu^\tau\) and its reflection, independently, for \(\pi\)-almost every \(\tau\). Its full local proof and the complete LS independent review, which reconstructs its infinite-volume passage in Section 9, were read. Section 2 below records the needed extension to one locally removed field.

Use these canonical versions to set
\[
 M_a(f)(\tau)=\nu^\tau(U_a(f)),\qquad
 D_zM_a(f)(\tau)
   =M_a(f)(\tau^{z,+})-M_a(f)(\tau^{z,-}),
 \quad v_z=(1,z).                                               \tag{SI5}
\]
The difference is independent of the original value of \(\tau_z\). In particular it is not the half-difference convention used in some other notes. If \(F\ge0\), then \(D_zM_a(F)\ge0\), by ferromagnetic monotonicity for arbitrary external fields.

## 2. Arbitrary signed kernels and a one-site change of field

For clarity, the kernels used here are not obtained by formally conditioning a weak limit on an infinite null event. Let \(b=(b_z)_{z\in\mathbb Z^2}\in[-\beta_c,\beta_c]^{\mathbb Z^2}\) and put the field \(b_z\) on \(v_z\), with zero field on the other sites of \(H\). Ordinary plane boundary data correspond to \(b_z=\beta_c\tau_z\); setting one \(b_z=0\) is also allowed.

Take \(H_N=H\cap[-N,N]^3\), keep this fixed bottom field, and initially give the other faces free boundary. For a fixed finite target \(K\subset H\), the difference between this kernel and one with an arbitrary outer spin pattern is bounded in total variation by
\[
 \frac12\sum_{x\in K}
  \big(\langle\sigma_x\rangle_{b+h_N}
             -\langle\sigma_x\rangle_{b-h_N}\big)
 \le \sum_{x\in K}\langle\sigma_x\rangle_{H_N,h_N}
 \le \sum_{x\in K}\langle\sigma_x\rangle_{[-N,N]^3}^{+}
       \longrightarrow0 .                                      \tag{SI6}
\]
Here \(h_N\ge0\) is the outer-face field from plus spins; it is separate from the bottom field. The first step is a monotone coupling and union bound. The middle step is the finite Ding--Song--Sun theorem for an **arbitrary signed common field** \(b\). After removing \(b\), all remaining fields are nonnegative, so GKS justifies the last comparison after adding the missing vertices and couplings. The terminal limit is the original nearest-neighbor three-dimensional critical continuity theorem of Aizenman--Duminil-Copin--Sidoravicius.

The bound is independent of \(b\) and of the outer pattern. Comparing larger half-boxes through their outer spin configurations makes every fixed local marginal uniformly Cauchy. The resulting measurable kernel, denoted \(\nu^b\), is the unique Gibbs measure on \(H\) with these prescribed finite fields. Any other Gibbs measure can be conditioned outside \(H_N\) and compared by the same estimate. This is the same fixed-target argument as IF; it adds no critical mixing rate.

If \(b,b'\) differ only at \(z\), then the bounded local tilt
\[
 \frac{d\widetilde\nu}{d\nu^b}
       =\frac{e^{(b'_z-b_z)\sigma_{v_z}}}
                    {\nu^b(e^{(b'_z-b_z)\sigma_{v_z}})}          \tag{SI7}
\]
satisfies the DLR equations with field \(b'\). The uniqueness just proved identifies it with \(\nu^{b'}\). Equivalently one can take the uniform local limit of the corresponding exact finite-volume tilt. Thus the finite local algebra in Section 4 identifies the intended infinite half-space kernels.

Finally, to obtain the original conditional product, condition \(\mu\) first on the whole plane and on the exterior of the finite box. Finite DLR factorizes the two open half-boxes. Replace each outer kernel by its free-outer version using SI6, average the possibly correlated exterior spins, and then let \(N\to\infty\) on a countable cylinder algebra. This proves the product and its reflection property. Every use below takes \(N\to\infty\) at **fixed \(a\)** before considering \(a\downarrow0\).

## 3. The deterministic boundary-flip upper bound

Let \(G_H^{\mathrm f}(x,v)\) be the zero-field free-half-space two-point function. Write \(t_\beta=\tanh\beta_c\). For each \(x\in H\), \(z\in\mathbb Z^2\), and **every** plane pattern \(\tau\), the finite DSS theorem with increment \(\beta_c\delta_{v_z}\), followed by the just justified limit, gives
\[
 \begin{split}
 0\le D_z\nu^\tau(\sigma_x)
  &\le \langle\sigma_x\rangle_{H,\beta_c\delta_{v_z}}
       -\langle\sigma_x\rangle_{H,-\beta_c\delta_{v_z}}\\
  &=2t_\beta G_H^{\mathrm f}(x,v_z)
   \le2t_\beta G(x-v_z).
 \end{split}                                                     \tag{SI8}
\]
The middle equality follows by a one-site tilt of the spin-flip-symmetric free-half-space measure: the normalizing factor is \(\cosh\beta_c\). The last comparison is zero-field GKS under addition of the missing lattice couplings. No GHS assertion at a mixed-sign field is used.

For \(F\ge0\), set \(A_a=U_a(F)\) and \(d_{a,z}=D_zM_a(F)\). Then
\[
 0\le d_{a,z}(\tau)\le
  2t_\beta ca^{3-\Delta}\sum_{x\in H}F(ax)G(x-v_z).              \tag{SI9}
\]
This bound is uniform in \(\tau\). A general fixed signed \(f\) admits a fixed \(F\in C_c^\infty((0,\infty)\times\mathbb R^2)\) with \(F\ge |f|\) and support still at positive distance from the plane: take a nonnegative bump equal to one on \(\operatorname{supp}f\), times a sufficiently large constant. Positivity of each point-spin difference in SI8 gives
\[
                       |D_zM_a(f)|\le D_zM_a(F)=d_{a,z}.         \tag{SI10}
\]
The absolute value \(|f|\), which need not be smooth, is not used as the differentiated test in Section 6.

## 4. Exact comparison with the endpoint conditional covariance

Fix \(z\) and the other plane spins. Let \(\nu_0\) be the half-space kernel with the field at \(v=v_z\) set to zero, and \(\nu_s\) the kernel with that field set to \(s\beta_c\), for \(s\in\{-1,+1\}\). All other fields are unchanged and may have arbitrary signs. For a bounded increasing cylinder observable \(A\), write
\[
 m=\nu_0(\sigma_v),\qquad
 u=\nu_0(A),\qquad
 C_0=\operatorname{Cov}_{\nu_0}(A,\sigma_v)\ge0.
\]
The one-site tilt SI7, using \(\sigma_v^2=1\), gives
\[
 \nu_s(A)=u+\frac{s t_\beta C_0}{1+s t_\beta m},\qquad
 \nu_s(\sigma_v)=\frac{m+s t_\beta}{1+s t_\beta m},             \tag{SI11}
\]
and direct subtraction gives
\[
 \begin{split}
 d(A)&:=\nu_+(A)-\nu_-(A)
       =\frac{2t_\beta C_0}{1-t_\beta^2m^2},\\
 C_s&:=\operatorname{Cov}_{\nu_s}(A,\sigma_v)
       =\frac{(1-t_\beta^2)C_0}{(1+s t_\beta m)^2}.
 \end{split}                                                     \tag{SI12}
\]
All denominators stay strictly positive even if \(|m|=1\), since \(t_\beta<1\). In particular no division by \(C_0\) is needed in the zero-covariance case. Since
\[
 e^{-2\beta_c}\le\frac{1+s t_\beta m}{1-s t_\beta m}
                          \le e^{2\beta_c},
\]
define the strictly positive constants
\[
 k_-:=e^{-2\beta_c}\sinh(2\beta_c)
       =\frac{1-e^{-4\beta_c}}2,\qquad
 k_+:=e^{2\beta_c}\sinh(2\beta_c)
       =\frac{e^{4\beta_c}-1}2.
\]
For either endpoint \(s\),
\[
                         k_- C_s\le d(A)\le k_+ C_s.           \tag{SI13}
\]
This is a genuine mixed-sign-background comparison. It is elementary local-field algebra after SI7; it is not an assumption that covariance decreases monotonically along a signed field ray. The latter monotonicity is explicitly false in DSS's Remark 1.4 and Appendix A.

Apply SI13 to \(A=A_a=U_a(F)\). It holds for the actual endpoint \(s=\tau_z\), for every \(\tau\).

## 5. Averaging gives an exact mirror difference

The original conditional product pays an identity unavailable for a fixed deterministic boundary pattern:
\[
 \begin{split}
 J_a(F,z)
 &:=E_\pi\operatorname{Cov}_{\nu^\tau}(U_a(F),\sigma_{v_z})\\
 &=E_\mu[U_a(F)\sigma_{v_z}]
        -E_\pi[M_a(F)\nu^\tau(\sigma_{v_z})]\\
 &=E_\mu[U_a(F)(\sigma_{v_z}-\sigma_{\theta v_z})]\\
 &=ca^{3-\Delta}\sum_{x\in H}F(ax)
       [G(x-v_z)-G(x-\theta v_z)]\ \ge0 .
 \end{split}                                                     \tag{SI14}
\]
For the third line, \(U_a(F)\) lies in the upper half-space, \(\sigma_{\theta v_z}\) lies in the lower one, and the conditional lower mean is the reflected upper mean. This is the reason the same \(\pi\) as the original full-space state is essential. The last sign also follows directly from positive conditional covariances.

Averaging the two pointwise inequalities in SI13 gives the exact two-sided comparison
\[
              k_-J_a(F,z)\le E_\pi d_{a,z}\le k_+J_a(F,z).      \tag{SI15}
\]
Notice the distinction from a free surface. The kernel in SI14 is the *average of covariances in mixed-sign conditional half-spaces*. It is not \(G_H^{\mathrm f}\). Indeed DSS instead gives
\[
 E_\pi\operatorname{Cov}_{\nu^\tau}(\sigma_x,\sigma_y)
       =G(x-y)-G(x-\theta y)\le G_H^{\mathrm f}(x,y),
       \qquad x,y\in H.                                         \tag{SI16}
\]
The proof will keep the left side and its cancellation, rather than replacing it by the larger free-surface covariance.

## 6. The smooth-source difference supplies one factor of the mesh

Here is the elementary lattice bound used twice. If a uniformly bounded family \(h_a\) has support in one fixed compact set \(K\Subset(0,\infty)\times\mathbb R^2\), then for all sufficiently small real \(a\), every \(z\in\mathbb Z^2\), and \(\ell\in\{-1,0,1\}\),
\[
 ca^{3-\Delta}\sum_{x=(n,w)}|h_a(ax)|G(n-\ell,w-z)
       \le C_K a^\Delta(1+|az|)^{-2\Delta}.                     \tag{SI17}
\]
To prove it, choose \(\delta>0\) and \(R<\infty\) such that \(K\subset\{\delta\le t\le R,\ |w|\le R\}\). For \(a\le\delta/2\), every contributing site satisfies
\[
 |(an-a\ell,aw-az)|\ge c_K(1+|az|).
\]
For \(|az|\le2R+1\), the normal distance gives this inequality after changing the constant; for larger \(|az|\), the tangential distance gives it. SI4 therefore bounds each \(G\)-term by \(Ca^{2\Delta}(1+|az|)^{-2\Delta}\). There are at most \(C_Ka^{-3}\) contributing sites, which proves SI17. No derivative bound on \(G\) has entered.

In particular, SI9 and SI17 imply
\[
        \sup_\tau d_{a,z}(\tau)
             \le C_F a^\Delta(1+|az|)^{-2\Delta}.               \tag{SI18}
\]
For the average, extend \(F\) by zero outside its already positive compact support, so it is a smooth compact function on all of \(\mathbb R^3\). Reindex the two finite source sums in SI14 on the full lattice:
\[
 \begin{split}
 J_a(F,z)=ca^{3-\Delta}\sum_{(n,w)\in\mathbb Z^3}
   &[F(a(n+1),aw)-F(a(n-1),aw)]\\[-2mm]
   &\hspace{23mm}\cdot G(n,w-z).
 \end{split}                                                     \tag{SI19}
\]
This equality retains both normal shifts and has no omitted surface term. Set
\[
 F^{[1]}_a(t,w)
       =\frac{F(t+a,w)-F(t-a,w)}a
       =\int_{-1}^{1}\partial_tF(t+sa,w)\,ds.                  \tag{SI20}
\]
For \(a\) below a fixed fraction of the source-plane separation, the \(F^{[1]}_a\) are uniformly bounded and supported in a common compact set strictly above the plane. Applying SI17 to this family and using SI19 gives
\[
   0\le J_a(F,z)\le C_Fa^{\Delta+1}(1+|az|)^{-2\Delta},
   \qquad
   E_\pi d_{a,z}\le C_Fa^{\Delta+1}(1+|az|)^{-2\Delta}.        \tag{SI21}
\]
The extra \(a\) came from the *source* difference. It does not require differentiating the unknown lattice asymptotic, nor assuming that an \(o(1)\) error in a two-point limit has an \(o(a)\) difference.

## 7. Proof of the full-plane influence bound

Since \(d_{a,z}\ge0\), its second moment is bounded by its maximum times its mean. SI18 and SI21 give
\[
 E_\pi|D_zM_a(f)|^2
    \le E_\pi d_{a,z}^2
    \le(\sup_\tau d_{a,z})E_\pi d_{a,z}
    \le C_fa^{2\Delta+1}(1+|az|)^{-4\Delta}.                   \tag{SI22}
\]
For \(4\Delta>2\), ordinary two-dimensional lattice annuli give
\[
 \sum_{z\in\mathbb Z^2}(1+|az|)^{-4\Delta}\le C_\Delta a^{-2},
                          \qquad 0<a\le1.                     \tag{SI23}
\]
The same annulus argument gives, for \(R\ge1\),
\[
 \sum_{|az|>R}(1+|az|)^{-4\Delta}
       \le C_\Delta a^{-2}(1+R)^{2-4\Delta}.                   \tag{SI24}
\]
Thus Tonelli, SI22 and SI23 prove SI1, for every sufficiently small real mesh. They also prove the explicit tail estimate
\[
 E_\pi\sum_{|az|>R}|D_zM_a(f)|^2
       \le C_fa^{2\Delta-1}(1+R)^{2-4\Delta},\qquad R\ge1.     \tag{SI25}
\]
The exponent \(2\Delta-1>0\) and the tail summability condition are both paid by the stipulated interval. This is a direct uniform bound, not just a subsequential limit or a fixed finite window statement.

One immediate form-level corollary has a useful physical interpretation. For the actual plane marginal define
\[
 \mathcal E_P(A,A)
      :=\sum_{z\in\mathbb Z^2}
          E_\pi\operatorname{Var}_\pi(A\mid\tau_{\ne z}).
                                                               \tag{SI26}
\]
Here \(\tau_{\ne z}\) means all the plane spins except \(\tau_z\). If \(p_z=\pi(\tau_z=1\mid\tau_{\ne z})\), the binary conditional variance is exactly \(p_z(1-p_z)|D_zA|^2\). Consequently
\[
              \mathcal E_P(M_a(f),M_a(f))
                      \le\tfrac14 C_fa^{2\Delta-1}.             \tag{SI27}
\]
This is the heat-bath quadratic form with one conditional resampling clock of rate one at each plane site. No product-measure assumption is used. The existence and spectral consequences of a closed infinite-site form, and its relation to the LS nonlinear residual, are developed separately by **nonlinear_channel011**; they are not premises of SI1. Small energy by itself supplies no scale-uniform Poincare inequality.

The same maximum-times-mean proof also gives, for every fixed \(p>1/\Delta\),
\[
              E_\pi\sum_z|D_zM_a(f)|^p\le C_{f,p}a^{p\Delta-1}.
                                                               \tag{SI28}
\]
Indeed \(p>1\), the one-site integrand is bounded by \(C a^{p\Delta+1}(1+|az|)^{-2p\Delta}\), and \(2p\Delta>2\) is precisely the required tangential summability. SI1 is its \(p=2\) case.

## 8. The scale of the average single-site response

For this refinement use the full H2 consequence BS7--BS8, not merely SI4. Let \(F\ge0\) be nonzero and as above. For any sequence of plane sites \(z_a\) with \(az_a\to r\in\mathbb R^2\), SI19--SI20 give
\[
 \begin{split}
 a^{-\Delta-1}J_a(F,z_a)
  &=c\,a^3\sum_{(n,w)}F^{[1]}_a(an,aw)
                      a^{-2\Delta}G(n,w-z_a)\\
  &\longrightarrow \frac2c\int
         \partial_tF(t,w)(t^2+|w-r|^2)^{-\Delta}\,dt\,dw\\
  &=\frac{4\Delta}{c}\int
       \frac{tF(t,w)}{(t^2+|w-r|^2)^{\Delta+1}}\,dt\,dw
       =:\mathcal J_F(r)>0 .
 \end{split}                                                     \tag{SI29}
\]
The source support stays separated from the limiting kernel singularity, \(F^{[1]}_a\to2\partial_tF\) uniformly on a common compact set, and the rescaled lattice covariance converges there uniformly. These facts justify the Riemann limit even for moving \(z_a\). Compact support removes all boundary terms in the integration by parts. The sign is strict because \(t>0\) and \(F\) is nonzero and nonnegative.

It follows from SI15 that
\[
 k_-\mathcal J_F(r)
 \le\liminf_{a\downarrow0}a^{-\Delta-1}E_\pi d_{a,z_a}
 \le\limsup_{a\downarrow0}a^{-\Delta-1}E_\pi d_{a,z_a}
 \le k_+\mathcal J_F(r).                                         \tag{SI30}
\]
These are two-sided bounds, not a claimed exact coefficient for the finite boundary flip. The exact coefficient \(\mathcal J_F\) belongs to the **averaged conditional covariance**. The field-response factor in SI12 still depends on the surrounding random boundary.

Thus a typical first moment of the influence has one more mesh power than the deterministic bound SI18. This is the concrete cancellation exploited in the second moment. No ordinary-surface scaling dimension is inserted at any step.

## 9. Failed shortcuts and the limit of the conclusion

**A. Using only the free-surface comparison loses the gain.** Replacing \(G_H^{\mathrm f}\) by the bulk envelope in SI8 gives SI18. Squaring that deterministic bound and summing the plane yields only \(O(a^{2\Delta-2})\), which does not tend to zero in the target interval. The SI1 proof needs the actual \(\pi\)-average and SI14. It has not proved a vanishing \(\sup_\tau\sum_z|D_zM_a(f)(\tau)|^2\).

**B. A free half-space is not the mirror-difference covariance.** The tempting identity, or the upper bound with coefficient one,
\[
       G_H^{\mathrm f}(x,y)\ \le\ G(x-y)-G(x-\theta y),          \tag{SI31}
\]
is false already in the original model at \(x=y=v_0\): its left side is \(1\), while its right side is \(1-G(2e_1)<1\). In fact \(G(2e_1)\ge(\tanh\beta_c)^2>0\), by retaining the two-edge path and using GKS. The valid comparison is the reverse direction SI16. This exact diagonal counterexample does not rule out a separately proved off-diagonal estimate with a larger constant; no such estimate is assumed here. In particular neither Gaussian Dirichlet closure nor an Ising method-of-images formula is imported.

**C. No ordinary-surface susceptibility estimate was obtained or assumed.** Targeted searches for a three-dimensional critical free-surface susceptibility theorem and half-space correlation bounds did not provide an original theorem suitable for this proof. The search results also included mean-field, series and numerical surface calculations, and high-dimensional percolation results; none was adopted as an Ising premise. This is a record of the actual unsuccessful search, not a claim to have proved a literature-wide absence. The successful route uses the original conditional half-space, whose random bottom field is prescribed by the full-space plane marginal.

**D. Small local influence does not establish smooth-trace sufficiency.** SI1 controls local flips averaged in the actual boundary state. It is neither a tangential Fourier multiplier estimate for every deterministic boundary perturbation nor a uniform approximation by finitely many coarse trace coordinates. Conditional boundary dynamics can have collective modes with small eigenvalues; turning SI27 into an approximation theorem requires further control of those modes. The already proved LS39--LS44 strict nonlinear prediction energy is therefore compatible with SI1. There is no non-Gaussianity proof here and no fourth-cumulant lower bound.

## 10. Sources, formation, and execution record

The independent initial candidate was the DSS bound through the genuine free-half-space response kernel. It exposed the nonvanishing \(O(a^{2\Delta-2})\) cost. The mirror-average identity and source difference SI14--SI22 were then formed in this branch before receiving another branch's spectral conclusion. They were communicated to root and **nonlinear_channel011** as a new candidate; root supplied no proof step and is eligible for the requested independent review. The other branch's later Dirichlet/spectral construction is separately attributed and is not used above.

The complete local readings relevant to adoption were: the current repository guide supplied at /tmp/ising337-batch011-current-AGENTS.md; this unit's ENTRY and both input files; work/linear-screening.md and its complete work/review-linear-screening.md; work/boundary-screening.md and its complete work/review-boundary-screening.md; work/information-flow.md; and the complete old msg/plane-projection-review.md. The latter expressly does not certify the infinite-plane theorem; its needed old review is LS review Section 9. No extra ancestor audit is claimed. The IF handoff and the LS review handoff were also read in full for provenance. AGENTS2.md was not opened, and no other unit was modified.

**DSS primary source.** Jian Ding, Jian Song and Rongfeng Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3, original PDF](https://arxiv.org/pdf/2107.09243), version 2022-03-28. Fresh reading covered the finite graph/field definitions, Theorem 1.1 and Corollary 1.3; the entire Section 2 induction and Lemma 2.1 through its algebraic conclusion; and the Corollary 1.3 proof in Section 3. The explicit mixed-sign monotonicity cautions in Remarks 1.2/1.4 and Appendix A were also read. The relevant theorem permits signed common fields. The half-space passage, local finite-field identities and scaling estimate are proved here rather than attributed to that paper.

**ADS primary source.** Michael Aizenman, Hugo Duminil-Copin and Vladas Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, [original author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf). Fresh reading covered the opening model/boundary definitions and C1--C4, Theorem 1.2, and Section 1.4 through Corollaries 1.4--1.5 and their nearest-neighbor \(d=3\) applicability. Only the established critical plus-magnetization limit in SI6 is used. The entire 33-page random-current proof was not newly audited.

The H2-to-envelope and H2-to-off-diagonal-limit proofs are adopted from the fully read BS manuscript and its complete independent review. Their classical MMS provenance is preserved there; the original historical MMS proof is not represented as a fresh reading in this batch.

**Failed source accesses.** The first attempt at https://arxiv.org/html/2107.09243v3 returned DisabledError; the original DSS PDF was then successfully read. Exploratory opens of https://arxiv.org/html/2609.10528v1 and https://arxiv.org/html/2609.08980v1 returned Internal Error. Neither unavailable text was used. Search snippets and abstract records for those newer items do not constitute original-proof reading.

**Mathematical program executions: 0. Old checker reruns: 0. Simulations: 0.** No numerical surface exponent or finite-graph experiment supports SI1; its proof is analytic. Only read-only metadata calculations use uv run with the runtime specified by CODEX_PRIMARY_RUNTIME_PYTHON. Old bytecode is retained. Actual bytes, line endings and hashes of the frozen source/deliverable files are recorded separately to avoid a self-referential manuscript hash.

The author manuscript is a candidate until its separate noncontributor review is complete. Even a positive review certifies only SI1--SI30 under the stated inputs; the original full-mesh non-Gaussian conformal-limit problem stays open.
