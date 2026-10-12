# Batch 026 — smooth random measures with the exact marked intensities

**Ising 3.3.7 / 2026-10-12 UTC. Original problem: OPEN.**

This batch constructs explicit random probability measures whose sample densities are smooth and whose first and ordinary second intensity measures agree exactly with the prescribed reflected Riesz marked-source intensities. The construction also preserves the precise quadratic source-change rule of the actual complete-component marking. It shows that these data, even with that source consistency, do not force the expected-energy threshold to be a sample-energy threshold or a support-dimension upper bound.

The complete [MISR manuscript](../work/marked-intensity-smooth-realization.md), ten sections and MISR1–43, has one new complete [noncontributor review](../work/review-marked-intensity-smooth-realization.md) from audit_response. The author actually read and accepted that review in [handoff §10](../msg/marked-intensity-smooth-realization.md). There were no required corrections. This scientific report records that reviewed result; it is not a publication receipt.

## 1. What the result says, and why the distinction matters

[MSIL022](../work/marked-source-limit-intensity.md) and [MCI024](../work/marked-continuum-intersection.md) identify exact averaged measures and corresponding expected Riesz-energy thresholds under their stated hypotheses. They give valid lower bounds on dimensions; they do not claim that an infinite mean energy is infinite almost surely, or that those thresholds upper-bound the support dimension. The new construction makes this distinction explicit while keeping the entire ordinary first and second measures, rather than merely their scaling exponents.

For a nonzero nonnegative smooth source \(f\) supported strictly inside the upper half-space, the new laws have the following properties. All supports in the table equal \(K=\operatorname{supp}f\), which contains a ball.

| Constructed object | Parameter range used | Energy of every sample | Mean energy | Support dimension |
| --- | --- | --- | --- | --- |
| Either source probability \(\nu^-\) or \(\nu^+\) | \(1/2<\Delta<1\) | Finite for \(0<s<3\); infinite for \(s\ge3\) | Finite for \(0<s<3-2\Delta\); infinite at and above \(3-2\Delta\) | Exactly 3 |
| Independent intersection \(\tau\), before mass normalization | \(1/2<\Delta<3/4\) | Finite for \(0<s<3\); infinite for \(s\ge3\) | Finite for \(0<s<3-4\Delta\); infinite at and above \(3-4\Delta\) | Exactly 3 |
| Probability \(\widehat\tau=\tau/\tau(K)\) | \(1/2<\Delta<3/4\) | Same sample-energy profile as \(\tau\) | Not identified by this result | Exactly 3 |

Thus \(s=2\) is a single-source example with finite energy in every sample and infinite expectation throughout \(1/2<\Delta<1\). For the intersection, \(s=1\) has that property throughout the smaller range. The logarithmic endpoints are included. This is an explicit comparison law, not a claim that actual Ising/FK cluster measures are smooth.

## 2. Source, reflection and original normalization

Let \(H=\{u_1>0\}\), let \(\theta(u_1,u_2,u_3)=(-u_1,u_2,u_3)\), and fix \(0\ne f\ge0\) in \(C_c^\infty(H)\). Write \(K=\operatorname{supp}f\Subset H\), \(d_0=\inf_K u_1>0\) and \(D_K=\operatorname{diam}K>0\). For \(\sigma\in\{-,+\}\), define
\[
R_\pm(u,v)=|u-v|^{-2\Delta}\pm|u-\theta v|^{-2\Delta},
\qquad
z_\pm=\frac12\iint f(u)f(v)R_\pm(u,v)\,du\,dv,
\]
\[
k_\pm(u,v)=\frac{f(u)f(v)}{2z_\pm}R_\pm(u,v),
\qquad m_\pm(u)=\int k_\pm(u,v)\,dv.
\]
The density formulas are used off the diagonal; their Borel measure and nonnegative integral meanings include all diagonal conventions. The identity \(|u-\theta v|^2-|u-v|^2=4u_1v_1>0\), positivity on a source ball and \(2\Delta<3\) prove \(0<z_-<z_+<\infty\). Each \(k_\pm\) integrates to one.

The actual-model comparison retains PK's conditional H2 hypothesis for the original critical zero-field unit-nearest-neighbor free state:
\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_x f(ax)\sigma_x,
\qquad
E_\mu[\Phi_a(f)\Phi_a(g)]\longrightarrow
\iint f(u)g(v)|u-v|^{-2\Delta}\,du\,dv.
\]
Here \(c>0\) and \(\Delta\) are fixed along all real meshes; they are not retuned by source or subsequence. The factor \(1/2\) in \(z_\pm\) comes from \(q=(\sigma-\sigma_\theta)/2\) and \(r=(\sigma+\sigma_\theta)/2\). There is no additional \(c^2\) in the normalized limiting densities.

The analytic construction below needs no H2, envelope, Gaussian branch or critical rate. H2 is used only when comparing these formulas to the already identified actual marked intensities and in the later fixed-source subsequence passage. The broader analytic plus construction does not enlarge the quoted actual two-sector source-limit theorem beyond its stated range.

## 3. An explicit probability law on heat-kernel parameters

Put \(\alpha=(3-2\Delta)/2>0\) and
\[
p_t(x)=(4\pi t)^{-3/2}e^{-|x|^2/(4t)},\qquad
p_t^\pm(u,\xi)=p_t(u-\xi)\pm p_t(u-\theta\xi),
\qquad
C_\alpha=\frac{4^\alpha\pi^{3/2}}{\Gamma(\Delta)}.
\]
Both half-space kernels are strictly positive for \(u,\xi\in H\). MISR6–10 prove the full-space Gaussian convolution by completing the square, then use reflection symmetry to obtain
\[
\int_H p_{t/2}^\pm(u,\xi)p_{t/2}^\pm(v,\xi)\,d\xi
=p_t^\pm(u,v).
\]
The same-sign product is even in \(\xi\); its half-space integral is half the full-space integral. Expanding the four terms produces the displayed identity with no extra factor of two.

For \(r>0\), the substitution \(y=r^2/(4t)\) gives the exact Gamma integral
\[
\int_0^\infty t^{\alpha-1}p_t(r)\,dt
=\frac{\Gamma(\Delta)}{4^\alpha\pi^{3/2}}r^{-2\Delta}.
\]
This computation supplies the normalization constant directly. The singular diagonal is handled by nonnegative integral identities; no subtraction of divergent time integrals is used.

On the Borel parameter space \(\mathcal T=(0,\infty)\times H\), set
\[
W_\pm(t,\xi)=\int_H f(u)p_{t/2}^\pm(u,\xi)\,du,\qquad
\Lambda_\pm(dt\,d\xi)
=\frac{C_\alpha}{2z_\pm}t^{\alpha-1}W_\pm(t,\xi)^2\,dt\,d\xi.
\]
At every parameter point, \(0<W_\pm\le2p_{t/2}(0)\|f\|_1<\infty\). The law is normalized on the entire parameter space:
\[
\int_{\mathcal T}\Lambda_\pm
=\frac{C_\alpha}{2z_\pm}
\iint f(u)f(v)\int_0^\infty t^{\alpha-1}p_t^\pm(u,v)\,dt\,du\,dv
=1.
\]
Every interchange in this calculation is Tonelli on a nonnegative integrand. The full time and space tails are thereby paid; no hidden parameter cutoff remains.

Sample \((t,\xi)\) with law \(\Lambda_\pm\), and define
\[
g_\pm^{t,\xi}(u)=\frac{f(u)p_{t/2}^\pm(u,\xi)}{W_\pm(t,\xi)},
\qquad \nu_\pm^{t,\xi}(du)=g_\pm^{t,\xi}(u)\,du.
\]
Every sample is a smooth compactly supported probability density. Its positive set is exactly \(\{f>0\}\), and its support is exactly \(K\). A fixed positive source ball has a positive lower bound for each sample; that bound may depend on the sample. The density's finite upper bound also need not be uniform or integrable over \(\Lambda_\pm\). Weak continuity of the measure-valued map follows by evaluating continuous tests as ratios of continuous integrals with strictly positive denominators, so sampling is Borel measurable.

## 4. Exact complete intensity measures

For every nonnegative Borel \(F\) on \(K^2\), two sample-density denominators cancel the \(W_\pm^2\) in the parameter law. Tonelli, the half-space semigroup and the Gamma integral then give
\[
E\iint F(u,v)\,\nu^\pm(du)\nu^\pm(dv)
=\iint F(u,v)k_\pm(u,v)\,du\,dv.
\]
The equality is valid as an extended nonnegative integral, not only for separated or smooth tests. Taking a marginal gives
\[
E[\nu^\pm\otimes\nu^\pm]=k_\pm\,du\,dv,\qquad
E\nu^\pm=m_\pm\,du.
\]
These are ordinary moment measures. No factorial convention removes repeated marks. Each sample is atomless; the expected pair measure has zero diagonal mass. Possible infinite pointwise moments of a density on the diagonal do not create a singular diagonal measure.

This proves exact agreement with the full marked intensity data, not merely a comparison inequality. Multiplying the source by a positive constant multiplies \(W\) by that constant and \(z\) by its square, leaving the constructed probability law and normalized intensities unchanged. This source homogeneity does not change the original field normalization.

## 5. Why every sample can be smooth while the mean energy diverges

For a finite measure \(\eta\), write \(I_s(\eta)=\iint |u-v|^{-s}\eta(du)\eta(dv)\), allowing infinity. Bounded continuous truncations of the kernel make this a measurable random variable. For any bounded nonnegative density \(h\) supported on \(K\),
\[
I_s(h\,du)\le
\|h\|_\infty\left(\int h\right)\frac{4\pi D_K^{3-s}}{3-s},
\qquad 0<s<3.
\]
If \(h\) is positive on a ball with a positive lower bound, integrating over a smaller ball and an annulus yields a positive constant times \(\int_\delta^\epsilon r^{2-s}\,dr\). Letting \(\delta\downarrow0\) proves divergence at \(s\ge3\), including logarithmic divergence at 3. These deterministic statements apply to every parameter point simultaneously for all real orders; no uncountable intersection of probability-one events is needed. A ball inside \(K\), together with elementary volume and grid coverings, gives \(\dim_H K=3\).

On the other hand, the exact pair intensity gives
\[
EI_s(\nu^\pm)
=\frac1{2z_\pm}\iint f(u)f(v)|u-v|^{-s}R_\pm(u,v)\,du\,dv.
\]
The upper bounds \(R_-\le |u-v|^{-2\Delta}\) and \(R_+\le2|u-v|^{-2\Delta}\) give finite radial integrals for \(s<3-2\Delta\). On a positive source ball, restricting to
\[
|u-v|\le\epsilon\le 2d_0\,2^{-1/(2\Delta)}
\]
gives \(R_\pm(u,v)\ge\frac12|u-v|^{-2\Delta}\). The resulting annulus integral is a positive multiple of \(\int_\delta^\epsilon r^{2-s-2\Delta}\,dr\), which diverges exactly at and above \(3-2\Delta\). The main retains the full upper and lower constants.

The density bounds are sample dependent and cannot be averaged as a finite common bound in the interval between the two thresholds. Infinite expectation therefore provides no samplewise divergence conclusion. The explicit construction establishes that limitation without any numerical or asymptotic approximation.

## 6. The independent intersection and the exact MCI version

Now restrict to \(1/2<\Delta<3/4\), and explicitly draw two independent parameter points with law \(\Lambda_-\otimes\Lambda_+\). This choice is part of the comparison experiment. It is not inferred for the two sectors of an actual folded Ising sample.

Because \(4\Delta<3\), the two intensity kernels belong to \(L^2(K^2)\). Thus the general compact-support construction of MCI11–23 applies. In this special model its random measure has the explicit version
\[
\tau(du)=g_-(u)g_+(u)\,du,\qquad 0<L:=\tau(K)<\infty
\]
at every parameter pair. To identify it with MCI rather than merely give a plausible formula, fix an admissible mollifier \(\varphi\). Smoothness gives the samplewise estimate
\[
\int|g_-(\varphi_\epsilon*g_+)-g_-g_+|
\le\epsilon\|\nabla g_+\|_\infty\int|y|\varphi(y)\,dy\longrightarrow0.
\]
This uses \(\int g_-=1\). It needs no expectation of the gradient. Uniqueness of the general MCI weak limit in probability, using its common countable dense tests and finite mass, identifies the explicit product measure almost surely. The displayed density supplies an everywhere-defined Borel version.

Its first and ordinary second measures are
\[
E\tau(du)=m_-(u)m_+(u)\,du,\qquad
E[\tau\otimes\tau](du\,dv)=k_-(u,v)k_+(u,v)\,du\,dv,
\]
\[
k_-k_+
=\frac{f(u)^2f(v)^2}{4z_-z_+}
\left[|u-v|^{-4\Delta}-|u-\theta v|^{-4\Delta}\right].
\]
Independence and Tonelli prove the full Borel identities; \(L^2\) integrability gives \(EL^2<\infty\). The common positive source ball gives \(L>0\) at every parameter pair.

Each product density is smooth, bounded and positive on a ball. It therefore has the sample-energy threshold 3 and support dimension 3. Its expected energy instead integrates \(|u-v|^{-s}k_-k_+\), with radial exponent \(2-s-4\Delta\). The same positive-annulus proof gives the exact expectation threshold \(3-4\Delta\), including logarithmic divergence at equality. This assertion concerns the unnormalized \(\tau\).

The probability \(\widehat\tau=\tau/L\) is well defined at every parameter pair and satisfies \(I_s(\widehat\tau)=I_s(\tau)/L^2\) samplewise. No inverse-mass moment is assumed or obtained. The result does not copy the mean intensity or mean-energy threshold of \(\tau\) to \(\widehat\tau\). At \(\Delta=3/4\), the required \(L^2\) input fails; that endpoint is not included in the MCI application.

## 7. Exact quadratic consistency when the source changes

The family also keeps a nontrivial constraint of the actual square-weighted marking. Fix smooth \(h\ge0\) with \(fh\not\equiv0\); \(h\) is bounded on \(K\). For a probability \(\nu\), put \(T_h\nu=h\nu/\nu(h)\) only on \(\{\nu(h)>0\}\).

For the heat family, direct insertion of \(h\) gives, at every parameter point,
\[
W_{\sigma,fh}=W_{\sigma,f}\nu_{\sigma,f}(h),\qquad
\nu_{\sigma,fh}=T_h\nu_{\sigma,f},\qquad
\frac{d\Lambda_{\sigma,fh}}{d\Lambda_{\sigma,f}}
=\frac{z_{\sigma,f}}{z_{\sigma,fh}}\nu_{\sigma,f}(h)^2.
\]
Consequently its probability laws on \(\mathcal P(K)\) obey, for every bounded Borel \(F\),
\[
\mathscr P_{\sigma,fh}(F)
=\frac{z_{\sigma,f}}{z_{\sigma,fh}}
E_{\mathscr P_{\sigma,f}}\!\left[\nu(h)^2F(T_h\nu)\right],
\qquad
E_{\mathscr P_{\sigma,f}}\nu(h)^2=\frac{z_{\sigma,fh}}{z_{\sigma,f}}.
\]
This is a normalized square-weighted change of law followed by \(T_h\), not an unweighted pushforward. It yields no uniformly positive density ratio.

MISR41 independently verifies the same identity for the actual finite-mesh complete-component source law from MIO. Under its same original physical geometry law \(\mathbb B\), the weight of a complete component is \(W_{a,f,C}^2\mathbb B(E_C^\sigma)/z_{a,\sigma,f}\). On positive old weight,
\[
W_{a,fh,C}=W_{a,f,C}\nu_{a,C}^{\sigma,f}(h).
\]
If the old weight is zero, the new weight is zero; if only the new one vanishes, its new square-weighted contribution vanishes. Summing the countable complete-component weights gives the exact identity with unchanged physical prior, ordinary repeated activity and global normalizers. The weighted expression at \(\nu(h)=0\) is defined to be zero, without dividing by zero.

For bounded continuous \(F\), the map
\[
\Psi_{h,F}(\nu)=
\begin{cases}\nu(h)^2F(T_h\nu),&\nu(h)>0,\\0,&\nu(h)=0,\end{cases}
\]
is bounded and continuous on all of \(\mathcal P(K)\). On the positive-mass set this follows from continuous test ratios; at zero mass it follows from \(|\Psi_{h,F}|\le\|F\|_\infty\nu(h)^2\). The unweighted map \(T_h\) itself need not extend continuously.

In the quoted common actual two-sector range \(1/2<\Delta<3/4\), H2 gives the two positive limiting normalizers. Given one base-source subsequence \(\mathscr P_{a_n,\sigma,f}\Rightarrow\mathscr P^\sigma\), this weighted continuity passes the finite-mesh rule to the \(fh\) law on the same subsequence, without a further extraction. The transformed pair intensity is exactly
\[
\frac{z_{\sigma,f}}{z_{\sigma,fh}}h(u)h(v)k_{\sigma,f}(u,v)
=k_{\sigma,fh}(u,v).
\]
Thus the smooth comparison law preserves this particular law-level source consistency as well as the full first two intensity measures. It still need not satisfy additional actual spatial Markov, geometric or higher-moment constraints. No base-law uniqueness or actual heat-law identification follows.

## 8. Proof sources, new review and actual acceptance

The analytic Gaussian, reflection, Gamma, probability-mass, Borel and energy proofs are given in the new main. The old inputs are precisely [MSIL's marked intensity](../work/marked-source-limit-intensity.md), [MIO's complete-component source law](../work/marked-independent-overlap.md), [MCI's general compact-support intersection lemma](../work/marked-continuum-intersection.md) and [PK's H2 normalization](../work/positive-kernel.md). The main and handoff retain their exact source blobs and actual read ranges. None of the new arguments uses an envelope or Gaussian branch, and none requires an external mathematical program.

Root / Lacia supplied the construction and calibration questions and the prefreeze source-coherence extension. Peer032 checked the constants and limits, wrote the complete arguments and handoff, and performed the author readbacks. Both are mathematical contributors. Audit_response did not contribute to this new manuscript before freeze and supplied the new complete noncontributor review; its older MCI/FCS authorship, FSC review and source-reading roles are disclosed in that review. Those old roles do not add votes.

| Current complete object | Exact identity |
| --- | --- |
| Main, ten sections / MISR1–43 | **41,993 B / 487 LF**; blob **b21abdbb7d4c9d5d2a195948ec70b415f767122e**; SHA256 **0174a2378778bdee4ce5d6b22404fb09911daab3718ce05650e958686ec0530d** |
| New full review, twelve sections | **29,122 B / 185 LF**; blob **15ed5e7e9fb038122ccfbf5d346cd24d9a182535**; SHA256 **378e80985fc1a38e798d364b55245df3f372395da304bdef215aec5d48b37c86** |
| Handoff with actual author acceptance, ten sections | **19,723 B / 197 LF**; blob **2d73d82ac7c4ca1e62de69aedd016b08de475cc9**; SHA256 **ea53dda48ccfd78fda3e44b45335d2d1197027b48e519553dfcc845c4f6d037e** |

The reviewer actually read all 487 main lines and all 179 prereview handoff lines, then wrote and fully read back the 185-line review. The review grants PASS with no required mathematical or scope correction. Peer032 subsequently read all twelve review sections at 1–65, 66–130 and 131–185; the separate clock after that read returned **2026-10-12 18:50:46 UTC**. The author then accepted the entire scope without reservation.

Only handoff §10, LF 180–197, was appended. The final handoff was actually read in full at 1–100, 101–179 and 180–197. Its first **16,270 B / 179 LF** remain exactly the prereview blob **a7b9a8856bccb9766c1abc68ef041f2fa4d9d7cc**, SHA256 **03d21e6753f84dafb72fda3339c0e2dd17f45222d893ecd73a74bbc464cb7193**. Recomputed main and review identities were unchanged before the separate clock **18:51:44 UTC**. Author acceptance and contributor readbacks do not increase the count of one complete independent review.

## 9. The original problem and the remaining mathematical obligation

The construction does not identify any actual Ising/FK cluster subsequential law with a smooth density. It does not prove such a law unique, show that the actual folded sectors are independent, impose all higher marked moments, or recover the original spatial structure. H2 remains an unproved hypothesis for the prescribed original pure-power scaling.

It does not contradict a Gaussian field limit or prove a non-Gaussian one. The independent intersection's positive mass belongs to the designed comparison prior. It is not the original plane lost-connection probability, nor the FCS source-average deletion loss minus actual reflection-rung compensation. No positive normalized physical response, Binder gap or cumulant floor is obtained.

The new conclusion is exact and narrower: the identified intensity measures, their expected-energy thresholds and the specified quadratic source-change rule are all compatible with smooth full-dimensional samples and finite sample energies strictly above the mean threshold. Any stronger conclusion about actual sample geometry must therefore use additional original-law information. The fixed exponent and normalization, full real-mesh limit, all required mixed moments, OS/clustering properties and full conformal covariance remain part of the original **OPEN** target.
