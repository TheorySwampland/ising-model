# Normalization frontier review

Date: 2026-10-07. **Verdict: the selected proofs pass at their stated scope.** They supply stronger actual-current comparisons and a uniform endpoint compression bound. They do not establish the original fixed-power, full-sequence non-Gaussian conformal limit.

## Scope and provenance

The inspected checkout was clean at `ba4389f4a6f4f85a30cb3032da7c597db3e0a01c`. The selected source texts were read completely, with bounded independent audits of the Taylor, current-mixing, susceptibility, and scale-observation branches. Used finite switching, source normalizers, approximation orders, and primary theorem hypotheses were reconstructed. Existing review labels and checker totals were not treated as proof.

| Pin | Selected proof |
|---|---|
| `a51072f9186b5c07e65c036238689976ca273c83` | [Centered endpoint contraction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/centered-endpoint-contraction.md), [endpoint resolvent](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/endpoint-resolvent-interface.md), [deterministic scale interface](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/deterministic-scale-interface.md), [scale observation](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/sequence-scale-germ.md), and [native dipole obstruction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-dipole-translation.md). |
| `b4652859f56093cb4059b90b97d005c819f54763` | [Complete Taylor local limit](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/full-taylor-ghost-annulus.md), its [polynomial-density dependency](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/full-taylor-polynomial-density.md), and the [susceptibility refinement](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-concurrent-odd-source-deficit.md). |
| `4aee7e7c22c3f93252381de6cf5e0e8a3b7bca15` | [Full-count current mixing](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/quantitative-current-mixing.md), [exterior response and odd deficit](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/quantitative-annular-deficit.md), and [normalization interface](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/mixing-normalization-interface.md). |
| `43f00ecacb78af31265d95c5d6829f8fce308e19` | The 3.3.3 unit's [cross-adoption interface](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/concurrent-refresh-b465-source-normalization.md). This is an audit and deduction from the preceding peer results, rather than another 3.3.2 theorem commit. |

These selected files agree with their pinned versions. The [complete pair-Palm flow](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/pair-palm-signed-flow.md) was also read to check the exact remaining observable. No blanket adoption of the surrounding batch is made; in particular, the proposed higher-insertion estimate HI43 remains unproved.

## Endpoint compression

Let \(X=M_f\), \(f\ge0\), \(E X^2=1\), with \(f\in\ell^1\) in the infinite state. The actual ordered-pair probability is \(\pi(a,b)=f_af_bG_{ab}\), its root marginal is \(\nu\), and \(Jr(a,b)=r(a)+r(b)\). On the closed space \(\mathcal H=J L_0^2(\nu)\), the orthogonal compression \(T=QP|_{\mathcal H}\) of the original two-pair-current contact operator obeys
\[
0\le T\le\tfrac12 I,\qquad \|(I-T)^{-1}\|\le2.
\]
For \(Y=M_{fr}\), \(A=E_\nu r^2\), \(B=E Y^2\), and \(E_\nu r=0\), the decisive exact identity is
\[
\tfrac12\|Jr\|_\pi^2-\langle Jr,PJr\rangle_\pi
=(A-B)+2E[X^2Y^2]\ge0.
\]
Here \(A-B\) is the actual pair Dirichlet form. The lower inequality follows by taking the zero-field Hessian of the scalar arbitrary-field covariance bound in [Ding–Song–Sun, Corollary 1.3](https://arxiv.org/html/2107.09243v3#S1). This uses a fixed fourth-cumulant slice; it does not assume positivity on the whole pair space.

The finite-to-infinite passage and completed \(L^2(\nu)\) domain are sound. Truncations define \(Y\) in spin \(L^2\); boundedness of \(X\) at each fixed source passes \(E[X^2Y^2]\). Centering is under \(\nu\), and the orthogonal projection \(Q\) is essential.

The resolvent has the exact endpoint representation
\[
J^{-1}(I-T)^{-1}J=(I+W_0)^{-1}(I+K_0),
\]
where \(K\) is the true partner transition and
\(\langle r,Ws\rangle_\nu=E[X^2Y_rY_s]\). The factor order, changing metric, and compression of \(W\) are retained. The actual forcing is the centered cubic response
\[
h(u)=m(u)-\delta,\qquad
m(u)=-\frac{E[\sigma_u(X^3-3X)]}{2(Gf)_u},
\qquad \delta=\tfrac12(-\kappa_4(X)).
\]
The corrector \(v=(I+W_0)^{-1}h\) has energy at most \(\delta(1-\delta)\). It is not identified with the Gaussian radial velocity. The later [two-sided Schur supplement](endpoint-schur-corrector.md) improves this energy bound to \(\delta(1-\delta)/(2(1+\delta))\), proves a source-shape comparison, and retains the signed terms in the derivative of its compensated scalar.

For the actual Gaussian scale path, with \(D\) denoting the negative fourth-cumulant form, ER31 correctly gives
\[
\delta''+2\delta'
=6D(f,f,af,af)-4\delta\,E[(X')^2]
 +4\operatorname{Cov}_\nu(m,a^2).
\]
The last covariance remains signed. The polarized-operator bound ER33 is uniform and static; it provides no logarithmic-scale integral estimate. The native three-dipole witness separately verifies that the full pair operator has a centered negative direction even with the original Gaussian pair weights. Its witness is outside the protected additive space and gives no negative estimate for the actual radial score.

## Complete source law

The complete Taylor theorem GA1 is valid for all sufficiently large real \(N\), uniformly over \(\|x\|_\infty\le AN\), \(0<z\le Z\), and \(1\le n\le N^\delta\), for every fixed \(0<\delta<1/3\):
\[
\operatorname{TV}\!\left(
\mathsf Q^z_{N,x}|_{E(x+\Lambda_n)},\,
\mu_{x\infty}|_{E(x+\Lambda_n)}
\right)\le C(\log N)^{-1/2}.
\]
Every ordinary integer count is observed. The exact source-list mass remains
\[
\frac{z^m\prod_i f_N(p_i)\,
g_{\{x\}\triangle P(\boldsymbol p)}}
{m!\,H_{N,x}(z)},\qquad m\ \text{odd}.
\]
Only the source set reduces modulo two; repeated occurrence labels and their factorial remain.

The proof's two switches pass. The Eulerian ghost-field removal preserves both inner colors and retains its partition ratio. Its rejection includes both ordinary boundary entry and direct ghost entry. In the annular two-hit calculation,
\[
\frac{\chi_N/N^3}{g_R}\le C\,R/N
\]
uses the actual susceptibility denominator and the all-ratio sliding bound. The strengthened regular-annulus supply with \(\gamma>3/2\) makes the parameter choice feasible precisely throughout the displayed open range. Volume exhaustion precedes removal of the source cutoff at each fixed \(N\); the parity-conditioned \(\cosh/\sinh\) kernel then passes complete local counts without an unbounded-count truncation.

On logarithmic windows \(R\le(\log N)^\zeta\), \(0<\zeta<1/70\), the far-conditioned and explicitly IIC-repaired laws have likelihoods between \(cR^{-35}\) and \(CR^{35}\). Combined with GA1, this proves both chi-square and both entropy orientations vanish. The actual unconditioned law has a finite-\(N\) singular part relative to the IIC: the one-label occurrence at the root has even ordinary root parity. Its conclusion is TV convergence.

The susceptibility refinement retains
\[
\limsup_\Gamma\operatorname{Var}U^\Gamma
\le\mathcal D_P+\frac{Ck}{L}
+C_\kappa k\binom{k}{2}
  \frac{M^3D^{-\kappa}}{\chi_M L^2}.
\]
Summing the same-annulus terms before estimating gives the stated \(Ck\) cost. The all-ratio bound gives \(g_j^{-1}\le C R_jM^2/\chi_M\), yielding the displayed correction after geometric summation. Complete Taylor averaging absorbs the polynomial cardinality cost, while preserving the positive part of each source-specific reciprocal deficit and the original far-event subprobability.

## Quantitative exterior comparison

PM3 proves actual joint TV, rather than only rectangular-event mixing. For fixed \(s\ge1\), take \(1\le t\le s\) original independent pair-sourced colors with \(x_i\in\Lambda_n\), \(y_i\notin\Lambda_N\), and \(s-t\) ordinary vacua. Cross-color source coincidences are allowed. For \(N\ge N_s\) and \(1\le n\le N^{1/600}\), its bound is \(C_s/\sqrt{\log N}\). The local record observes all internal edge counts; the exterior observes every edge with both endpoints outside \(\Lambda_N\), with crossing edges included after reducing the comparison radius by one. Far-endpoint local stability and the stated IIC passages have the same bound. An arbitrary-joint-test strand switch supplies the common positive submeasure.

The sourced-component reflection estimate retains its two-point denominator and gives \(\rho_H(S)\le CH^3/S\). The quadratic exterior comparison retains a further \(g_*(H)^{-1}\), giving \(CH^5/S\). Thus QA14 proves, for every fixed \(0\le\nu<1/10\),
\[
\sup_{\substack{x,x'\in\Lambda_h\\p\notin\Lambda_S}}
\operatorname{TV}\!\left(
\mu_{xp}|_{\mathbb E\setminus E(\Lambda_S)},\,
\mu_{x'p}|_{\mathbb E\setminus E(\Lambda_S)}
\right)
\le\frac{C_\nu}{\log S},
\qquad 1\le h\le S^\nu.
\]
The exterior includes crossing edges. The finite-source partitions, separate reflection-symmetric exhaustions, and cylinder-to-full-exterior passage are correctly ordered. These estimates are unconditional at criticality; the older plain unit's quantitative theorem assumed a two-sided power envelope.

QA18–QA21 now supply the previously missing sparse-scale exterior premise of the three-port annular interface, and bound the full odd far-event deficit by \(O_Z((\log D)^{-1})\) at compatible polynomially separated radii. This changes the earlier status recorded in the 43f00ec interface. The displayed upper bound is not integrable in \(dD/D\); this says nothing about divergence of the true signed response. An individually selected rare history still retains its own probability denominator, as NI8–NI9 state.

## Observation in logarithmic scale

The all-ratio same-spin overlap \(E[Y_NY_M]\le C(N/M)^{1/2}\) passes. Square completion and \(V_N\asymp N^3H_N\) reduce it to the native sliding susceptibility inequality. Its [ADC Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.SS3) input applies in dimension three; the retained small-Fourier-domain repair and critical free-state passage were independently checked.

The dyadic Schwartz envelope, coordinate-oscillation inequality, and exact integral \(4T-8(1-e^{-T/2})\) prove a centered sub-Gaussian bound with proxy \(C_F/T\) for logarithmic empirical cylinder averages. The centering is the deterministic average of the moving laws, whose convergence remains unproved.

The exact Gaussian record on any open interval of arbitrarily large real widths determines all radial shell sums, including \(\sigma_0\); a countable dense set of widths suffices. Compact coefficient-space injectivity gives measurable recovery, and the weighted-\(\ell^1\) argument even gives finite signed approximations. Consequently whole-record TV independence fails, with joint-versus-product distance \(1/2\). The necessary sensitivity grows with the width. This is compatible with the proved independence from each fixed bounded microscopic observable of each fixed bounded Lipschitz field cylinder.

## Consequence for the original goal

The materially changed input is quantitative control of the full local Taylor mixture and sparse exterior source transport, together with a coercive static endpoint formulation. Repeating local-IIC replacement alone no longer addresses the decisive normalization gap.

The exact remaining scalar flow is the covariance of the centered macroscopic root score with the bounded unwired component statistic, under the original pair law and complete even spectator law. The pair-Palm proof retains every occurrence and its \(M_N(z)\) denominator; its localized error can already be made logarithmically integrable. Local current mixing does not estimate this source-position covariance.

The strongest useful next estimate is a tail-Cauchy bound for that actual signed primitive, followed by the corresponding determining family of unmixed field expectations. Separately, one must prove an exponent \(\kappa=3-\Delta_\sigma\) and
\[
\lim_{T\to\infty}\sup_{v\ge u\ge T}
\left|\int_u^v(k_t-\kappa)\,dt\right|=0,
\qquad k_t=\tfrac12\partial_t\log V_{e^t}.
\]
A bounded primitive, a uniform local modulus, and an invertible operator at each scale do not provide either Cauchy estimate. Persistent non-Gaussianity also needs its own lower bound, such as a positive native collision or fourth-defect witness. The complete Taylor score estimates give no little-\(o(N^{-1})\) first-order response, so they do not settle the signed conformal Ward distribution. The final OS conjunction and full Möbius covariance remain separate obligations of the original problem.

No material mathematical error was found in the selected scope. Other units were read-only; no historical checker was replayed and no commit was made.
