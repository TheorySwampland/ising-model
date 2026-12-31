# Faithfulness and the unrecovered bulk part of the natural plane covariance

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Author: root. This is a new companion derivation after the NKO author freeze. It uses the already published base-unit spectral-density argument according to its assumptions and proof, with no hierarchy between units. It requires a separate nonauthor review. No conclusion here is retroactively inserted into NKO's frozen proof. The canonical links the [complete nonauthor review](review-natural-plane-faithfulness-and-bulk-projection.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

The covariance operator constructed in NKO has no nonzero kernel. Its inverse form is consequently densely defined on the actual plane function space. This conclusion concerns the original critical free nearest-neighbor model on the same SQ scales and needs no defect collapse. The same spectral argument identifies the proportion of the original Gaussian bulk source that its complete continuum linear plane observation recovers. The unrecovered proportion is strictly between zero and one. If the additional same-sequence condition \(\delta_R\to0\) holds, it is exactly the probability that NPM/NKO's limiting positive occupation measure is zero. These are continuum statements after the scale limit; no exchange with a prelimit infinite observation strength is asserted.

Earlier work already gives occupation resolvents and zero-atom formulas under specified candidate assumptions: see the plain-pro unit's [source-occupation-resolvent.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-occupation-resolvent.md). Unit 3.3.7's [plane-rank.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/plane-rank.md) evaluates a Riesz point-source decoder and retains its microscopic boundary-sufficiency gap. The increment here is the actual SQ-kernel hypothesis check, the faithful Gaussian-weighted representation, and strict positivity of both parts of the original Gaussian bulk source's continuum projection split. No general novelty or priority claim for Gaussian regression or spectral trace formulas is made.

## 1. The original model and a paid outer bound

Retain NKO1–NKO12 without changing the source, state or selected scales. In particular \(w(x)=e^{-|x|_2^2/2}\), \(a(y)=e^{-|y|_2^2/2}\), \(s(y)=\sqrt{a(y)}\), \(b=\kappa*w\), \(v=\int wb\), and
\[
 K(x,y)=\theta^{-1}s(x)\kappa_P(x-y)s(y),\qquad
 \kappa_P(y)=\kappa((0,y)),\qquad
 h(x)=\frac{s(x)b((0,x))}{\sqrt{\theta v}}.
 \tag{PFI1}
\]
The operator \(K\) is compact positive self-adjoint on \(L^2(\mathbb R^2,dx)\), \(\|K\|=1\), \(\theta>0\), and \(h\otimes h\le K\). NKO alone did not identify its kernel. These are actual covariance and source objects, not several block-observation coordinates.

There is an additional old estimate valid for this model at all integer radii. Put \(\chi_n=\sum_{|z|_\infty\le n}G(z)\). Aizenman–Duminil-Copin, Theorem 5.6, equation (5.24), gives
\[
 \frac{\chi_n}{n^2}\le C\frac{\chi_R}{R^2}
 \quad(n\ge R\ge1).
 \qquad
 q(n)\le C\frac{\chi_n}{(n+1)^3},\qquad
 \chi_R\le e^{3/2}\lambda_R .
 \tag{PFI2}
\]
The fixed factor \(1/\beta_c\) has been absorbed into \(C\). The axial bound follows by summing the MMS lower comparison on a cube of radius \(\lfloor n/3\rfloor\), with the finitely many small radii absorbed in the constant. The last bound is exact Gaussian domination on \(\Lambda_R\). Thus for \(|z|_\infty=n\ge R\), the rescaled \(G(z)\) is bounded by \(CR/(n+1)\). Passing to NKO's same full-space kernel limit and combining its inner bound yields
\[
 0\le\kappa(x)\le C
 \begin{cases}
 |x|_2^{-3/2},&0<|x|_2\le1,\\
 |x|_2^{-1},&|x|_2\ge1,
 \end{cases}
 \qquad
 \int_{\mathbb R^3}\kappa(x)w(x)\,dx=1 .
 \tag{PFI3}
\]
Changing maximum to Euclidean norm changes only constants. The function is locally integrable and continuous off zero, and the last identity makes it nonzero. NKO6 has already excluded a physical contact term. This use of the sliding-scale bound does not select a different sequence or assert a power law.

## 2. The inherited mirror hypotheses and spectral density

For each normal \(e_i\) or \((e_i\pm e_j)/\sqrt2\), the site plane through zero divides the nearest-neighbor graph into two sides with no edge joining the strict sides. In a symmetric finite free box, condition on the plane spins. The two sides are conditionally independent, and reflection fixes the conditioning spins and exchanges their conditional distributions. The product of a real observable and its reflected observable therefore has nonnegative mean, equal to an average of conditional squares. Complex observables follow by polarization. Taking finite-volume limits proves this reflection positivity in the actual critical free state.

Apply it to linear spin sums sampled from a fixed smooth compact test strictly within the open half-space. Reflection preserves the lattice, and its reflected displacement is bounded away from zero. NKO's local uniform kernel convergence and Riemann sums pass this nonnegative form to \(\kappa\). Ordinary positive definiteness follows from the original covariance forms and NKO6's three-dimensional diagonal budget. Signed coordinate permutations also pass to the limit. Thus \(\kappa(x)\,dx\) satisfies every hypothesis of the analytic statement in the base unit's [arbitrary-tangent-covariance.md](../../../../../critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md).

That existing theorem, whose density proof is further explained in [spectral-density-regularity.md](../../../../../critical-3d-ising-conformal-limit/work/spectral-density-regularity.md), supplies a nonnegative, nonzero density \(F\), real analytic on \(\mathbb R^3\setminus\{0\}\), with the Bochner convention
\[
 \kappa(x)=\int_{\mathbb R^3}e^{ik\cdot x}F(k)\,dk
 \quad\hbox{in }\mathcal S',\qquad F\ge0 .
 \tag{PFI4}
\]
No extra spectral atom is present. The existing theorem also proves radiality; faithfulness below only needs the density conclusion and its continuity. The proof is not being inferred from the source's title or review labels: the outward normal shift, bounded Hankel extension, consistent positive resolvent measures, directional comparison and reconstruction of the analytic representative were read and checked in their full written argument. A single global pure-power envelope from the earlier density note is not assumed; the later arbitrary-tangent statement has exactly the weaker inner integrability and outer bound used here.

Because \(F\) is nonzero and continuous off the origin, it is positive at some nonzero point. Shrink an ordinary product box around that point. There are a bounded open interval \(I\subset\mathbb R\), a bounded open plane rectangle \(U\), and \(c_*>0\), such that the closure of the box avoids the origin and
\[
 F(q,p)\ge c_*\quad((q,p)\in I\times U).
 \tag{PFI5}
\]
Here \(q\) is momentum normal to the original plane. The constants in this paragraph may depend on the selected limit kernel. No uniform lower spectral bound over all SQ limits is claimed.

## 3. Passing the actual covariance to its plane trace

The normal-fiber integral in the next display must be justified; it is not a formal restriction of a distribution. Let
\[
 \eta_\varepsilon(t)=(2\pi\varepsilon^2)^{-1/2}
                         e^{-t^2/(2\varepsilon^2)},\qquad
 m(p):=\int_{\mathbb R}F(q,p)\,dq .
 \tag{PFI6}
\]
Initially the second expression is an extended nonnegative measurable function. For \(\varphi\in\mathcal S(\mathbb R^2)\), use the three-dimensional test \(\eta_\varepsilon\otimes\varphi\). With \(\widehat\varphi(p)=\int e^{-ip\cdot x}\varphi(x)\,dx\), its exact spectral covariance is
\[
 \begin{split}
 Q_\varepsilon(\varphi)
 &=\int e^{-\varepsilon^2q^2}|\widehat\varphi(p)|^2
                                           F(q,p)\,dq\,dp,\\
 Q_\varepsilon(\varphi)&\longrightarrow
 Q_P(\varphi):=
 \iint\overline{\varphi(x)}\kappa_P(x-y)\varphi(y)\,dx\,dy,\\
 Q_P(\varphi)&=\int_{\mathbb R^2}|\widehat\varphi(p)|^2m(p)\,dp .
 \end{split}
 \tag{PFI7}
\]
For the physical limit, the normal difference has a Gaussian approximate-identity distribution. At every nonzero plane displacement, continuity of \(\kappa\) gives the desired limit. Uniformly in the normal displacement,
\(\kappa((t,u))\le C\max\{1,|u|_\infty^{-3/2}\}\).
The convolution of \(|\varphi|\) with its reflected copy decays rapidly; this envelope is integrable against it on the plane. Dominated convergence proves the second line, with all coincident contributions handled by the same integrable singularity. Monotone convergence of the first line, along \(\varepsilon\downarrow0\), then proves the last line.

Take a positive Gaussian for \(\varphi\). Its Fourier transform is strictly positive, so finiteness of \(Q_P(\varphi)\) makes \(m\) integrable on every compact plane set and finite almost everywhere. It also follows directly from PFI5 that \(m(p)\ge c_*|I|>0\) on \(U\), outside any irrelevant null set. The plane spectral measure is tempered. For example Fourier Gaussian testing gives
\[
 \int e^{-|p|^2/(2M^2)}m(p)\,dp
 =\frac{M^2}{2\pi}\int_{\mathbb R^2}
                     e^{-M^2|x|^2/2}\kappa_P(x)\,dx
 \le C(M+M^{3/2})\quad(M>0),
 \tag{PFI8}
\]
where PFI3 pays the inner and outer integrals separately. Hence its mass in a ball grows at most polynomially. Polarization of PFI7 identifies \(m(p)\,dp\) as the genuine full plane spectral measure. A hidden plane contact term or lost normal-fiber mass is not supplied as an assumption.

## 4. Gaussian weights make the covariance representation faithful

For \(f\in L^2(\mathbb R^2)\), set \(\varphi=sf\). Cauchy–Schwarz gives \(\varphi\in L^1\cap L^2\). Choose \(f_n\in C_c^\infty\) with \(f_n\to f\) in \(L^2\). Then \(sf_n\to sf\) in \(L^1\), so their Fourier transforms converge uniformly. For the smooth compact approximants PFI7 gives the exact covariance identity. Boundedness of \(K\) makes these transforms Cauchy in \(L^2(m(p)\,dp)\), since the same identity applies to \(f_n-f_l\). Its limit agrees almost everywhere with the uniform limit. Consequently
\[
 \theta\langle f,Kf\rangle
   =\int |\widehat{sf}(p)|^2m(p)\,dp
 \quad(f\in L^2).
 \tag{PFI9}
\]

If \(\langle f,Kf\rangle=0\), PFI5–PFI9 force \(\widehat{sf}=0\) almost everywhere on \(U\), and continuity makes it zero everywhere there. This Fourier transform extends to an entire function on \(\mathbb C^2\). Indeed, for every \(B<\infty\) and integer \(j\ge0\),
\[
 \int |s(x)f(x)|\,e^{B|x|}|x|^j\,dx
 \le \|f\|_2
 \left(\int e^{-|x|^2/2+2B|x|}|x|^{2j}\,dx\right)^{1/2}
 <\infty .
 \tag{PFI10}
\]
Differentiation or power-series expansion is therefore valid on every compact complex set. An entire function vanishing on an open real rectangle is identically zero: first fix the second real coordinate and apply the one-variable identity theorem, then fix the first complex coordinate and apply it in the second variable. Fourier uniqueness for \(L^1\) functions gives \(sf=0\), hence \(f=0\) because \(s>0\). Thus
\[
 \ker K=\{0\},\qquad
 \overline{\operatorname{Ran}K}
 =\overline{\operatorname{Ran}K^{1/2}}=L^2(\mathbb R^2).
 \tag{PFI11}
\]
This is faithfulness of the actual covariance representation. It is not a lower bound \(K\ge cI\). A compact injective operator on this infinite-dimensional space still has eigenvalues tending to zero.

## 5. The original bulk source has a nonzero unrecovered part

The same spectral representation gives an exact expression for NKO's finite energy. Write
\[
 W(q,p)=\widehat w(q,p)=(2\pi)^{3/2}e^{-(q^2+|p|^2)/2},
 \quad
 \ell(p)=\int W(q,p)F(q,p)\,dq,\quad
 e(p)=\int W(q,p)^2F(q,p)\,dq .
 \tag{PFI12}
\]
Then \(v=\int e(p)\,dp\in(0,\infty)\). Cauchy–Schwarz on almost every normal fiber gives \(\ell^2\le me\), with the quotient set to zero when \(m=0\). For a plane Schwartz test the original source pairing is
\[
 \int\overline{\varphi(x)}b((0,x))\,dx
        =\int\overline{\widehat\varphi(p)}\ell(p)\,dp .
 \tag{PFI13}
\]
To verify the normal restriction, first pair the bulk source with \(\eta_\varepsilon\otimes\varphi\). Physical convergence follows from continuity of \(b=\kappa*w\). On the spectral side the additional factor is \(e^{-\varepsilon^2q^2/2}\); Cauchy–Schwarz with the finite energies \(v\) and \(Q_P(\varphi)\) supplies an integrable majorant, so it can be removed by dominated convergence. No inverse covariance is applied to \(h\).

The set of Fourier transforms of compact smooth plane tests is dense in \(L^2(m\,dp)\). One justification is that Schwartz functions are dense for this positive tempered measure; inverse Fourier transformation preserves Schwartz space; and smooth compact cutoffs converge to a Schwartz function in its Schwartz topology, hence in the covariance seminorm defined by the tempered distribution \(\kappa_P\). Every such compact test is \(sf\) for a compact smooth \(f\). The exact variational characterization of \(h\otimes h\le K\), PFI1, PFI9 and PFI13 now gives
\[
 \begin{split}
 \|K^{-1/2}h\|_2^2
 &=\sup_{f\ne0}\frac{|\langle h,f\rangle|^2}{\langle f,Kf\rangle}\\
 &=\frac1v\int\frac{\ell(p)^2}{m(p)}\,dp,\\
 p_0:=1-\|K^{-1/2}h\|_2^2
 &=\frac1v\int\left(e(p)-\frac{\ell(p)^2}{m(p)}\right)\,dp .
 \end{split}
 \tag{PFI14}
\]
The supremum is unchanged on the compact smooth dense test class. The first line can also be verified by finite sums in the compact spectral basis, as in NKO21.

In particular \(p_0<1\): \(W\) is strictly positive, and PFI5 gives \(\ell>0\) on a plane set of positive measure. To prove \(p_0>0\), at almost every \(p\in U\) normalize \(F(q,p)\,dq\) by its finite nonzero mass \(m(p)\). The integrand in the last line of PFI14 is \(m(p)\) times the variance of \(W(q,p)\) for this probability law. Its density is positive throughout the interval \(I\), and \(q\mapsto e^{-q^2/2}\) is not constant on any open interval. That variance is strictly positive. The integrand is integrable and positive on a set of positive measure, so
\[
 0<p_0<1.
 \tag{PFI15}
\]
Equivalently, the strictness can be checked by the double-integral variance formula on two small subintervals of \(I\) where the squared normal momenta differ. The size of this positive gap may depend on \(\kappa\); this manuscript does not claim a uniform numerical gap over all possible kernel subsequences.

This proves an unconditional continuum linear-projection gap for each of the original-model SQ covariance limits. When the extra same-sequence condition \(\delta_R\to0\) is imposed, NKO's actual occupation-law theorem gives
\[
 P\{\mu_\kappa=0\}=p_0\in(0,1).
 \tag{PFI16}
\]
The zero atom is compatible with NPM's nonzero first intensity and its nonatomic positive measures on the event of positive mass. It describes loss of the entire occupation measure with positive probability, not an atom of its spatial intensity at a plane point.

## 6. What faithfulness does not make continuous

NKO's inverse form is now dense on the full physical plane. Its domain is still \(\operatorname{Ran}K^{1/2}\), and \(h\) lies there. This does not put \(h\) in \(\operatorname{Dom}K^{-1}\), give a bounded inverse, identify a local generator, or exchange the scale and infinite-strength limits.

Here is an exact operator comparison illustrating the inverse-energy issue, not a critical Ising construction. On \(\ell^2(\mathbb Z_{\ge0})\), take \(Ke_j=2^{-j}e_j\), choose \(0<c<1\), and choose a vector \(s\) with every coordinate positive and \(\|s\|^2=c\). Put
\[
 \begin{gathered}
 b_n=\sqrt{s_n^2+1-c}-s_n,\qquad
 h_n=K^{1/2}(s+b_ne_n),\qquad h=K^{1/2}s,\\
 h_n\to h,\quad K_n=K\to K\ \hbox{in norm},\quad
 h_n\otimes h_n\le K,\quad \ker K=\{0\},\\
 \|K^{-1/2}h_n\|^2=1,\qquad
 \|K^{-1/2}h\|^2=c .
 \end{gathered}
 \tag{PFI17}
\]
The equality in the last line follows from \(2b_ns_n+b_n^2=1-c\); \(b_n\) is bounded, and \(2^{-n/2}b_n\to0\), proving the strong convergence. All source coordinates are strictly positive. Thus ordinary operator norm convergence, source convergence, positivity and injectivity do not by themselves control inverse energy near zero. No program or numerical approximation is used in this comparison.

Unit 3.3.7's continuum plane-projection result and its explicit boundary-sufficiency gap concern the same ordering issue under a fixed pure Riesz candidate. PFI14 is a full continuous variational identity for the actual selected \(\kappa\); it does not by itself supply the missing upper bound for the prelimit optimal lattice prediction. No nonlinear hard-plane mean-screen theorem follows.

The infinite-dimensional implication from the actual joint Laplace functional to a Markov resolvent is a separate argument. If it is proved with a possible covariance range projection, PFI11 permits setting that projection to the identity for this particular \(K\). The implication itself, any associated process construction, regularity or locality, and any use in a non-Gaussian lower bound are not premises of this manuscript.

## 7. Sources and reading scope

The source identities below are actual immutable objects in TheorySwampland/ising-model, read only. The current-unit root is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. The base unit has root research/critical-3d-ising-conformal-limit/.

| Source | Actual object and read scope |
|---|---|
| NKO author raw, work/natural-plane-continuum-operator-compactness.md | 289a30a9b01987abd15db3f4216cf16065d5cbc7; 34687 B /373 LF; SHA-256 bcb636849fb395d3489efc8fc4e0c82a453946c44a49a322d6b4799a6bb2dfac. Entire body freshly fetched and all 373 lines/27 displays read by root. NKO's later canonical/review events are separate. |
| Base work/arbitrary-tangent-covariance.md | 53757ae206642fb533d3b0ee236620401de78e3e; 26662 B /603 LF; SHA-256 3e6d303f53203e0d7bcb6459ded38eb90615a5cb72b808b7fac0d28f95816eb0. Entire 603-line proof read, including the analytic density part and the later mirror and Ising application; only the density theorem is needed here. |
| Base work/spectral-density-regularity.md | 7c0f9d7f786b927f70c0338e79fa2cc4ddd9623a; 16238 B /325 LF; SHA-256 af5be230f2ff570adcc4d37feb1500229fc6430a137d2d454ebf05fef4d8b7f4. Entire proof read as the directional-comparison and analytic-reconstruction antecedent. Its single-power hypothesis is not silently imposed on the present kernel. |
| Base work/radial-tangent-field.md | 35459244d21faa09be8c8839f2ade8aa8f6ae713; 12933 B /239 LF; SHA-256 ad6d19e6bce9ec8b53adbdc8519aedba1a70d99e74606ee88d5b1c2d19abca51. Entire body read for prior scope and its outer-bound observation. Its different maximization selector is not used here. |
| P333 work/square-root-plane-contacts.md | 77a199ed444beac95363118679e9e1748b455c94; 12087 B /245 LF; SHA-256 9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5. Entire body read; the SQ sequence and its near-origin packet remain NKO's exact inherited input. No new full audit of the Hardy ancestry is claimed. |
| Plain-pro work/source-occupation-resolvent.md | 79563a40dd2a9254b457d831afe2876be95129a6; 18502 B /266 LF; SHA-256 cb2ec075eee99955dbe2db361c53bd60ef6a30432b56942998021af3e1c7783f. Entire body freshly read for the already established occupation/resolvent and zero-atom architecture; its stronger Gaussian candidate and bulk-region assumptions are not adopted here. |
| P337 output/plane-rank.md | 4d54bc88620c9ebbe0c6eba40e25a2620169cbd4; 20427 B /325 LF; SHA-256 48bf05200fb51311067e759b4953869d9a6ee22776731c4eb2e6cb0ad345ec44. Entire manuscript read. Its review 5086ba8f706a4bd0a88da039ca9d9be0dc91bad3 was actually fetched and read at lines 223–373 only. No numerical checker or newly audited external primary theorem is credited to this comparison. |

The primary sliding-scale input was read directly in [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6), including the complete statement, critical-endpoint paragraph and displayed proof, rendered HTML lines 825–872. Section 5.1's exact mirror geometry and Proposition 5.3's positive transverse quadratic-form spectrum were also freshly checked for the NKO task. The all-dimensional auxiliary statements are used with their stated scopes; the paper's four-dimensional main theorem is not imported.

For the shifted bounded Hankel argument in the base spectral theorem, root directly read [Neeb–Olafsson, Reflection Positivity and Conformal Symmetry](https://arxiv.org/pdf/1206.2039), Proposition 3.1, its full proof and Remark 3.2(a,b), rendered PDF lines 1183–1250, pages numbered 17–18. The retrieved PDF itself states arXiv:1206.2039v2 on its first page. Both direct version-suffixed web URLs failed to return a body in this session; the successful primary PDF reading came from the unversioned official URL whose displayed version was verified. The base repository's 1,391,930-byte paper.html object is present as 0adc3e6f7ff768aab0520025f5ff8521b860cc58, but the path API returned an empty content field for that large object. It was not treated as an empty paper, a fresh full reading, or a byte-verified archive. No peer file was changed.

The complete actual source bodies, clocks and the later independent review are recorded separately in the publication source index. There was no simulation, finite enumeration, numerical spectral approximation or mathematical program execution for this proof. Hash calculations only check artifact identities.

This result removes a zero-space technical obstruction and identifies a strictly positive continuum bulk projection residual. It does not provide a fixed non-Gaussian/Binder floor, a unique covariance kernel, one fixed pure-power normalization, all-real-mesh field convergence, full Schwartz moments or complete conformal covariance for the original problem.

Author freeze: 2026-10-08 20:05:02 UTC. The complete author manuscript is frozen in memory only. Its proposed path is work/natural-plane-faithfulness-and-bulk-projection.md, with a separate proposed nonauthor review at work/review-natural-plane-faithfulness-and-bulk-projection.md. No PFI immutable object, path, tree, commit, ref or Forum publication is claimed at this freeze. Any later unique raw preservation, complete independent review, canonical binding and repository publication are separate recorded acts. This author read and source audit do not count as an independent review. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as f6a5303a38dec13fedaa13ddea55e4480bb61629 and fully read back at 2026-10-08 20:05:03 UTC. Its separately actual complete raw-review prefix is d8159ed80f0b5d3d242c44932893262fa8b60c0d, 35691 B /192 literal LF, SHA-256 7b9ec0a6fb33a435228ed6358e8a5ad8830f422ea6585716ce769e58a3d142a3, read back at 2026-10-08 20:15:47 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
