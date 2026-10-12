# Integrated temperature response from the actual source Gram energy

Unit **Ising 3.3.10**. Author: `/root/native_response_continuation`, 2026-10-12 UTC. **One complete independent noncontributor PASS, personally received and accepted by the author after reading the entire report.** The reviewed mathematical freeze is 20,535 UTF-8 bytes / 290 LF, Git blob e1448a6006978be591865fbd9ecf8d724c61d8a8, SHA256 57a3e4ed752e63ff067ced85044bdd8b1e05c9ca55226f92e3d163104a9ddc93. The sole reviewer is `/root/batch24_integration`; the [complete report](../msg/batch26-native-temperature-review.md) is 25,809 bytes / 298 LF, Git blob 21cd1312cfa04866cc505339f80a0f1bbfa26e52, SHA256 c3e3e26130e66a7ada23ebefefeb1a2fd7705df333efccc09cf1aa96d06e3d57. Author reception and root integration are not additional independent votes. The coordinating root requested continuation of the actual retained-source response route and this separate manuscript. The positive-source Gram construction and the original-domain heat-kernel estimate are credited to `/root/native_route`'s NH and GE scratches, with their exact identities below. The new result here integrates that spatial estimate along the actual translation-invariant temperature family. It does not identify cooling with the correlated obstacle experiment.

## 1. Result and its relation to the original problem

At inverse temperature \(\beta\in[0,\beta_c]\), let \(\mu_\beta^{\mathrm f}\) be the zero-field infinite free nearest-neighbor Ising state on \(\mathbb Z^3\), with each present nearest-neighbor edge carrying the dimensionless interaction \(\beta\). Fix a **real** \(R\ge1\) and retain the same full source at every temperature:
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 U_R=\sum_xw_R(x)\sigma_x.
 \tag{IT1}
\]
This is a bounded spin observable at each fixed \(R\). Put
\[
 \begin{split}
 G_\beta(x)&=\langle\sigma_0\sigma_x\rangle_\beta^{\mathrm f},
 &F_\beta(x)&=\langle U_R\sigma_x\rangle_\beta^{\mathrm f},
 &\lambda_\beta&=F_\beta(0),\\
 V_\beta&=\langle U_R^2\rangle_\beta^{\mathrm f},
 &D_\beta&=-\kappa_{4,\beta}(U_R,U_R,U_R,U_R),
 &\varepsilon_\beta&=D_\beta/V_\beta^2.
 \end{split}
 \tag{IT2}
\]
The suppressed \(R\) argument in these functions is fixed until explicitly varied. No scale-dependent source renormalization is introduced at an intermediate temperature.

There are numerical constants \(c,C,\varepsilon_0>0\), independent of \(R\) and of \(0<\beta_*\le\beta_c\), for which the following statement holds. Write \(V_*=V_{\beta_*}\), \(D_*=D_{\beta_*}\), \(\varepsilon_*=D_*/V_*^2\). For every \(h\in[0,\beta_*]\),
\[
 \boxed{
 \frac{V_{\beta_*-h}}{V_*}
 \le \max\left\{
       \sqrt{\frac{\varepsilon_*}{\varepsilon_0}},\quad
       \left[1+
          \frac{c\,hV_*}{R^5\varepsilon_*^{2/3}}
       \right]^{-3/7}
       \right\}.
 }
 \tag{IT3}
\]
When \(\varepsilon_*\ge\varepsilon_0\), the first term makes this a harmless consequence of monotonicity. The informative range is small positive \(\varepsilon_*\); positivity is proved below, so the displayed denominator is defined.

For any fixed \(0<\theta<1\), there is a constant \(C_\theta\) such that, if
\[
 \varepsilon_*\le\theta^2\varepsilon_0,\qquad
 h\ge C_\theta\frac{R^5\varepsilon_*^{2/3}}{V_*},
 \qquad 0\le h\le\beta_*,
 \tag{IT4}
\]
then \(V_{\beta_*-h}\le\theta V_*\). Existence of an allowed \(h\) in IT4 is part of that displayed condition, not automatic. Source comparability gives
\[
 \frac{R^5\varepsilon_*^{2/3}}{V_*}
 \asymp\frac{R^2}{\lambda_{\beta_*}}\varepsilon_*^{2/3}.
 \tag{IT5}
\]
In particular, on the **additional unpaid Coulomb-amplitude branch**
\(\lambda_{\beta_c}\ge aR^2\), a critical source with \(\varepsilon_{\beta_c}\to0\) loses a fixed fraction of its variance after a homogeneous cooling of size at most \(C_{\theta,a}\varepsilon_{\beta_c}^{2/3}\), for all sufficiently large real \(R\). This assertion refers to the permitted choice in IT4; it proves neither the amplitude premise nor the small-deficit premise.

The original task requires fixed pure-power normalization, a full all-real-mesh field limit, non-Gaussianity, the complete OS conditions, and Möbius covariance. Those conclusions remain **OPEN**. In particular IT3 is not the variance of the original model after deleting the walk-obstacle set, and supplies no inequality comparing those two operations.

## 2. The finite source Gram construction, with all signs retained

The only external correlation input for the Gram construction is Ding--Song--Sun, Corollary 1.3 of [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3). In any finite zero-field ferromagnetic pair-interaction graph, its connected spin covariance at an arbitrary real, possibly signed external field is at most the zero-field covariance. Summing with the nonnegative coefficients of a fixed source \(U=\sum_i u_i\sigma_i\) shows that
\(h\mapsto\operatorname{Cov}_h(U,U)\) has a maximum at the zero field. Finite partition functions are analytic on real fields. Its Hessian at zero consequently gives
\[
 K_U(i,j):=-\kappa_4(U,U,\sigma_i,\sigma_j)\succeq0.
 \tag{IT6}
\]
The tested direction in this Hessian may be signed. Only the fixed source \(U\) has nonnegative coefficients. This is ordinary kernel positivity, not positivity of the four-tensor when indexed by arbitrary pairs.

For completeness, each individual entry of IT6 is nonnegative as well: apply the same DSS argument with fixed positive point sources \(\sigma_i,\sigma_j\) and test the field direction \(U\). At zero field every odd moment vanishes, and the repeated-label calculation gives, with \(F_i=\langle U\sigma_i\rangle\),
\[
 K_U(i,i)=2F_i^2.
 \tag{IT7}
\]
Choose Gram vectors for IT6 and normalize them to unit vectors \(n_i\) whenever \(F_i>0\). Then
\[
 K_U(i,j)=2F_iF_j\,n_i\!\cdot n_j,
 \qquad 0\le n_i\!\cdot n_j\le1.
 \tag{IT8}
\]
Zero-\(F_i\) entries have zero Gram vector and can be omitted. Expanding the fourth cumulant gives the exact physical response
\[
 \operatorname{Cov}(U^2,\sigma_i\sigma_j)
 =2F_iF_j-K_U(i,j)
 =F_iF_j\|n_i-n_j\|^2.
 \tag{IT9}
\]
All label coincidences, including \(i=j\), are included. If \(V=\langle U^2\rangle>0\), set \(q_i=u_iF_i/V\). Then \(q_i\ge0\), \(\sum_iq_i=1\), and direct summation of IT8 gives
\[
 \left\|\sum_iq_i n_i\right\|^2=\frac{-\kappa_4(U,U,U,U)}{2V^2}.
 \tag{IT10}
\]
These are NH12--NH16 from the credited prior scratch; their proof is included because only this source-fixed kernel is used below. The four-source Hölder bound from the same scratch is not an additional premise of this paper.

At each fixed \(R\) and \(\beta\), finite free-volume moments converge to their actual infinite free-state values. Truncations of \(U_R\) converge uniformly as bounded observables because \(w_R\) is summable. This passes every moment of order at most four, every fixed kernel entry in IT6, and every finite quadratic test. The resulting countable PSD kernel admits a Gram representation by the quotient completion of finitely supported coefficient vectors. Since \(\sum_iq_i=1\), the Hilbert sum in IT10 converges absolutely and its double sum does also. Every \(F_\beta(i)>0\), since its nonnegative covariance sum includes \(w_R(i)G_\beta(0)=w_R(i)\). Thus no zero site is discarded in the application to IT1.

## 3. The full Gaussian source platform

The translation-invariant covariance \(G_\beta\) is even, nonnegative and positive definite. Its positive spectral measure on the torus has total mass \(G_\beta(0)=1\). Poisson summation gives \(\widehat w_R(\xi)>0\). Therefore the convolution \(F_\beta=G_\beta*w_R\) satisfies
\[
 0<F_\beta(x)\le F_\beta(0)=\lambda_\beta.
 \tag{IT11}
\]
No absolute summability of \(G_\beta\) or density of its spectral measure is assumed. Interchange with that finite measure is allowed because \(w_R\) is summable.

Pairing \(y\) and \(-y\) in the convolution gives
\[
 \begin{split}
 F_\beta(x)
 &=w_R(x)\sum_yG_\beta(y)w_R(y)
                       \cosh(x\!\cdot y/R^2)\\
 &\ge w_R(x)\lambda_\beta.
 \end{split}
 \tag{IT12}
\]
The shifted Gaussian sums are absolutely convergent, so this manipulation does not require decay of the spin covariance. Put
\(Q_R=[-\lfloor R\rfloor,\lfloor R\rfloor]^3\cap\mathbb Z^3\), and let \(E_R\) be its unordered internal nearest-neighbor edges. Gaussian summation and IT11--IT12 give numerical constants
\[
 cR^3\lambda_\beta\le V_\beta\le CR^3\lambda_\beta,
 \qquad q_i\ge cR^{-3}\quad(i\in Q_R).
 \tag{IT13}
\]
The first lower bound uses \(w_R(i)\ge e^{-3/2}\) on \(Q_R\). The upper bound uses \(\sum_iw_R(i)\le CR^3\). Every statement holds for all real \(R\ge1\), uniformly in \(\beta\).

By nonnegative Gram entries and IT10--IT13,
\[
 S_R:=\sum_{i,j\in Q_R}n_i\!\cdot n_j
       \le C\varepsilon_\beta R^6.
 \tag{IT14}
\]
Also \(S_R\ge |Q_R|\), because its diagonal consists of ones. Thus \(D_\beta>0\) and \(\varepsilon_\beta>0\) at each fixed scale, including at \(\beta=0\). This is only the elementary diagonal check needed to make the formulas well-defined; no new optimal Binder rate is claimed.

## 4. The credited original-domain spatial estimate

This section reproduces the GE heat-kernel argument with \(\beta\) displayed. It depends on no critical exponent or Coulomb-amplitude assumption.

Let \(A_Q\) be the positive graph Laplacian on \(Q_R\), suppressing edges to the exterior. It is the negative generator of the reflecting rate-one-per-edge walk. On the path with \(m\) vertices its eigenvalues and normalized nonconstant eigenvectors are
\[
 a_k=2[1-\cos(k\pi/m)]\ge c k^2/m^2,
 \qquad \phi_k(j)=\sqrt{2/m}\cos[k\pi(j+1/2)/m],
 \tag{IT15}
\]
for \(1\le k\le m-1\), together with the constant vector \(m^{-1/2}\). Direct substitution at the two endpoints uses diagonal one there; no killed exterior diagonal is inserted. Spectral summation, the bound \(|\phi_k(i)\phi_k(j)|\le2/m\), and the Gaussian integral bound on \(\sum_{k\ge1}e^{-ctk^2/m^2}\) show
\[
 0\le p_t^{\rm path}(i,j)
       \le C[m^{-1}+(1+t)^{-1/2}].
 \tag{IT16}
\]
For \(t<1\), use the Markov bound \(p_t\le1\); this includes every time and \(m=1\). The product of the three coordinate kernels, \(m=2\lfloor R\rfloor+1\asymp R\), and \((a+b)^3\le4(a^3+b^3)\) give
\[
 0\le p_t^Q(i,j)\le C[(1+t)^{-3/2}+R^{-3}].
 \tag{IT17}
\]
For the Hilbert-valued vector \(n=(n_i)_{i\in Q_R}\), define
\[
 \mathcal E_R=\langle n,A_Qn\rangle
             =\sum_{\{i,j\}\in E_R}\|n_i-n_j\|^2.
 \tag{IT18}
\]
The unordered-edge convention has no missing factor two. The finite spatial spectral decomposition and \(1-e^{-ta}\le ta\) give
\[
 |Q_R|-\langle n,e^{-tA_Q}n\rangle\le t\mathcal E_R.
 \tag{IT19}
\]
Nonnegative Gram entries, IT14 and IT17 imply
\[
 \langle n,e^{-tA_Q}n\rangle
 \le C\varepsilon_\beta
       [R^6(1+t)^{-3/2}+R^3].
 \tag{IT20}
\]
Choose first a sufficiently large fixed \(M\), then a sufficiently small fixed \(\varepsilon_0>0\), and set
\(t=M\varepsilon_\beta^{2/3}R^2\). If \(0<\varepsilon_\beta\le\varepsilon_0\), the two terms in IT20 are each at most \(|Q_R|/4\). Indeed \((1+t)^{-3/2}\le t^{-3/2}\), and \(|Q_R|\ge R^3\). IT19 yields
\[
 \mathcal E_R\ge cR\varepsilon_\beta^{-2/3}.
 \tag{IT21}
\]
No auxiliary time restriction, finite Gram rank, or independence of Gram entries is required.

The actual local coupling-response sum is
\[
 T_\beta:=\sum_{\{i,j\}\in E_R}
      \operatorname{Cov}_\beta^{\mathrm f}(U_R^2,\sigma_i\sigma_j).
 \tag{IT22}
\]
Both endpoints lie on the platform in IT12. Hence IT9, IT13 and IT21 prove
\[
 \boxed{
 T_\beta\ge c\lambda_\beta^2R\varepsilon_\beta^{-2/3}
       \ge \frac{cV_\beta^{10/3}}{R^5D_\beta^{2/3}}
 \quad\text{if }0<\varepsilon_\beta\le\varepsilon_0.
 }
 \tag{IT23}
\]
The second inequality uses \(V_\beta\le CR^3\lambda_\beta\) and \(\varepsilon_\beta=D_\beta/V_\beta^2\). This is GE3 at each member of the homogeneous temperature family, with the same constants. Reproduction of its proof is not a claim of independent discovery or a second review of GE.

## 5. Actual temperature integration without an infinite-volume derivative

The additional named external input is Camia--Jiang--Newman, Theorem 1 of [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2). For every finite ferromagnetic pair-interaction graph, \(-\kappa_4\) of four spin labels, **including repeated labels**, is nondecreasing in every interaction. Summing against the nonnegative coefficients of the unchanged source and then taking the fixed-source free-volume limit gives
\[
 0<D_\beta\le D_{\beta_*}=D_*
 \qquad(0\le\beta\le\beta_*).
 \tag{IT24}
\]
This statement is about the unnormalized fourth deficit. It makes no assertion that \(D_\beta/V_\beta^2\) is monotone. The finite-graph theorem is used as a published input; the long CJN combinatorial proof is not claimed freshly independently audited here.

GKS gives monotonicity of \(V_\beta\). More quantitatively, for every \(0\le a<b\le\beta_*\),
\[
 V_b-V_a\ge\int_a^b T_s\,ds.
 \tag{IT25}
\]
To prove this carefully, exhaust by finite free boxes \(\Lambda\) containing \(Q_R\), always using the restriction of the same full source. Finite Gibbs differentiation gives
\[
 \frac{d}{ds}V_s^\Lambda
   =\sum_{\{i,j\}\in E(\Lambda)}
      \operatorname{Cov}_{\Lambda,s}(U_{R,\Lambda}^2,\sigma_i\sigma_j)
   \ge T_s^\Lambda.
 \tag{IT26}
\]
Every summand is nonnegative by GKS after expanding the positive source square. Integrate the finite identity first. The endpoints \(V_a^\Lambda,V_b^\Lambda\) converge. The restricted sum \(T_s^\Lambda\) has only \(|E_R|\) insertions and is bounded at fixed \(R\), uniformly in \(s\) and \(\Lambda\), by a constant times \(|E_R|\|w_R\|_1^2\). Pointwise finite-moment convergence and bounded convergence therefore pass its integral, proving IT25. Measurability follows from the pointwise limit of finite analytic functions. No differentiability or absolute continuity of the infinite-volume temperature function is asserted or needed.

Let \(L_*=(D_*/\varepsilon_0)^{1/2}\). If \(V_a>L_*\), monotonicity of \(V_s\) and IT24 give \(\varepsilon_s\le\varepsilon_0\) for \(s\in[a,\beta_*]\). Consequently IT23--IT25 imply, for every subinterval \([u,v]\) of that interval,
\[
 V_v-V_u\ge k_*\int_u^v V_s^{10/3}\,ds,
 \qquad k_*:=\frac{c}{R^5D_*^{2/3}}.
 \tag{IT27}
\]
Here all quantities are in the actual homogeneous family, not a finite-region tilt substituted into its source platform.

## 6. The elementary nonlinear integration step

The following argument allows monotone functions with jumps or singular variation. Suppose a positive bounded nondecreasing \(v(s)\) on \([a,b]\) satisfies IT27 with exponent \(q>1\) and a constant \(k>0\). For a partition \(a=t_0<\cdots<t_n=b\),
\[
 \begin{split}
 v(t_j)^{1-q}-v(t_{j+1})^{1-q}
 &=(q-1)\int_{v(t_j)}^{v(t_{j+1})} y^{-q}\,dy\\
 &\ge (q-1)v(t_{j+1})^{-q}
                   [v(t_{j+1})-v(t_j)]\\
 &\ge (q-1)k\int_{t_j}^{t_{j+1}}
             \left[\frac{v(s)}{v(t_{j+1})}\right]^qds.
 \end{split}
 \tag{IT28}
\]
Take partitions with mesh tending to zero. A bounded monotone function is continuous almost everywhere. At every such interior point the ratio in the last integrand tends to one; it lies in \([0,1]\) everywhere. Dominated convergence and summation of IT28 give
\[
 v(a)^{1-q}\ge v(b)^{1-q}+(q-1)k(b-a).
 \tag{IT29}
\]
This proof neither differentiates \(v\) nor drops a possible singular part of its variation.

Apply IT29 to \(v(s)=V_s\), \(q=10/3\), \(k=k_*\), and \(b=\beta_*\). When \(V_a>L_*\), it yields
\[
 \frac{V_a}{V_*}
 \le\left[1+
       \frac{c(\beta_*-a)V_*^{7/3}}{R^5D_*^{2/3}}
       \right]^{-3/7}
 =\left[1+
       \frac{c(\beta_*-a)V_*}{R^5\varepsilon_*^{2/3}}
       \right]^{-3/7}.
 \tag{IT30}
\]
If \(V_a\le L_*\), the first term in IT3 gives the result directly. These two cases prove IT3 with \(a=\beta_*-h\), including equality at the threshold, \(a=0\), and \(h=0\). Choose
\(C_\theta\ge(\theta^{-7/3}-1)/c\) in IT4 to make both terms of IT3 at most \(\theta\). IT13 proves IT5.

All limits in this argument have been taken with \(R\), the source, and the temperature interval fixed. Only afterwards may \(R\) range over all real scales. No outer-volume threshold uniform in growing \(R\) is needed.

## 7. What this resolves, and the obstacle comparison still missing

The old original-domain estimate was a large response at one temperature. IT25--IT30 integrate it into an actual finite cooling conclusion, while the global fourth deficit is paid once through its monotonicity. This avoids assigning \(\sqrt{D_*}\) separately to every local insertion, the source of the coarse obstacle-error certificate in NH21--NH27.

The route nevertheless uses translation invariance at every intervening temperature, exactly where IT11--IT13 are applied. A successively punctured graph generally lacks that platform and has its own source-fixed Gram vectors. The exact fixed-\(\beta_c\) star-deletion response from the RS/NH scratches concerns pairs of surviving neighbors of a removed vertex, evaluated in the graph after that removal. Those pairs and that law differ from IT22's original nearest-neighbor coupling insertions. Thus IT3 cannot be multiplied by a one-site obstacle probability or inserted as the response of a typical punctured domain.

Nor does the previously available compact thermal stability window identify homogeneous cooling with correlated random deletion. A proof of such a comparison would need the actual joint obstacle geometry and the actual remaining-domain source response, with its normalizer retained. That estimate is still unpaid. This paper supplies no positive fixed native-capacity level, no improved claimed Binder exponent, and no proof of non-Gaussianity, full-field convergence, or conformal covariance.

## 8. Exact direct sources, reading scope, and roles

The current author personally read all three task-mandated scratches before deriving IT3, and then the complete NH development scratch. The exact local objects are:

| Direct source | Exact Git blob | Complete scope read |
| --- | --- | --- |
| `native-retained-star-response-scratch.md` | `c6f75b6b6f1a12c83e7e667f203e00929bdee069` | All 117 LF, RS1--RS9, normalizers, telescoping, endpoint distinction and limitations. |
| `nonnegative-fourth-holder-scratch.md` | `fa0d9805078d1422a4f4bc8eb8bddf18ee4ab430` | All 270 LF, including NH1--NH27, source and role restrictions. Only NH4 and NH12--NH16 enter the proof above; their necessary arguments are reproduced. |
| `native-gram-energy-scratch.md` | `4665767a69aab53f421ffbcb037d47b3e9571f9e` | All 141 LF, GE1--GE15 and the explicit obstacle gap. The entire spatial proof is reproduced with the temperature parameter displayed. |
| `native-gram-energy-scratch-review.md` | `bc736894cef49d1187873fa1e8cdfdd8d2cec09c` | All 206 LF, every section 1--8. It is a review of the earlier exact GE freeze, not a review of IT3 or of this paper. |

These scratch names are provenance identifiers, not assertions that they already have remote repository paths. This manuscript contains every local mathematical step needed for IT3. Earlier contributor and reviewer roles remain those recorded in the scratches. In particular `/root/native_route` contributed the NH/GE construction; the present author is a new contributor integrating it and is not an independent GE reviewer. The sole assigned noncontributor has now reviewed this entire mathematical freeze, with PASS and no requested mathematical revision. The author has personally read all 298 LF, Sections 1--14 of that report, and accepts every model, fixed-source, repeated-label, limit-order, source-depth and application restriction, including the unpaid correlated-obstacle comparison. Only review-status prose changed after the freeze; the entire mathematical text is unchanged. The original problem remains OPEN. This author reception is not another review vote.

For the two named primary inputs, this author freshly read DSS's actual finite setup, Theorem 1.1 and Corollary 1.3 with the signed-field and free-boundary qualifications (arXiv v3, 28 March 2022; returned HTML through its initial Section 2), and CJN's finite pair-interaction setup and Theorem 1, including repeated labels (arXiv v2, 7 March 2023; returned introduction and initial current section). These are bounded **statement-and-applicability** adoptions. Neither complete primary proof nor its ancestors is claimed newly audited here. The earlier NH/GE author and reviewer recorded their deeper DSS reading separately; their account is not substituted for this author's own reading depth. GKS, Herglotz representation, Poisson summation, finite spectral calculus and monotone-function almost-everywhere continuity are the standard background facts used in the displayed self-contained deductions.

The bounded overlap check freshly fetched unit-2 `msg/native-thermal-stability.md`, blob `061dd86b6e29d1aa0fbcb857847657b730da735a`, and peer 3.3.2 `work/native-thermal-response-and-even-remainder.md`, blob `4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241`, at commit `70b71b85b207307ffb5df0e468de5aba52c4839e`. The displayed attenuation/window sections and the latter's complete finite NT1--NT15 derivations were read for comparison. Neither is a mathematical premise of IT3. The own `work/native-spatial-response.md` was freshly read through LF233, including NSR1--NSR18; its native-law mass upper bound is likewise not a premise here. No new complete recursive review of their ancestors or exhaustive priority search is claimed. No numerical experiment, finite graph enumeration, model substitution, peer-file modification, remote commit or Forum post was performed by this author while preparing this manuscript.
