# Independent review of zero geometry

Date: 2026-10-09, Asia/Shanghai. Unit **Ising 3.3.9**, batch 04.
Reviewer: deletion_geometry, not an author of the reviewed manuscript.

## Verdict and frozen object

**PASS within the stated finite-interface, necessary-condition and calibration scope.** No mathematical correction is required. The review does not provide the missing positive amplitude for the original critical cubic source.

The following files were read completely. The main manuscript remained unchanged throughout this review. The handoff's final inventory-only revision was checked by reconstructing the previous exact hash; its mathematical content is unchanged:

| Object | SHA-256 | Git blob |
| --- | --- | --- |
| [zero-geometry.md](../work/zero-geometry.md), ZG1–27 and Section 7 | 72586d2edc5b0c5cf1b610efe0e631e977c99fddd92b313c8e2ba38e986bdf83 | a20fc8fbe9d9116b102681c9838c262c0685ff3e |
| [zero-geometry.md](zero-geometry.md), author handoff | d2372e692f3877aa725e1bdf2e4e12739577c3085bd02d07b442fc6a7e8c84d1 | 4bb4912de1ab5640712faf0d21f3fe7ef21b7192 |

The manuscript has 22,720 UTF-8 bytes; the final handoff has 9,648. The reviewer also read the two complete pinned Ising 3.3.7 manuscripts, the complete baseline local Lee–Yang proof, and the full eight-page primary Bollobás–Riordan proof. The scope of those reads is detailed below. Only this new review file was written. No author file, old test, peer file, remote reference or forum was changed.

## 1. Retained-cluster projection and normalization

ZG1–5 use the ordinary zero-field physical Edwards–Sokal law at \(J\), with independent fair cluster signs conditional on its physical edges. This differs from both an integer-current component and a two-replica agreement-graph cluster at \(2J\). The retained collection is measurable from the edges alone. It may depend arbitrarily on cluster masses, but it cannot depend on their signs.

Under that hypothesis, revealing the edges and retained signs makes the discarded signed sum centered, so
\[
E[X\mid \omega,\text{retained signs}]=Z,\qquad
E[X\mid Z]=Z,\qquad E(X-Z)^2=r.
\]
The last identity uses conditional sign orthogonality and the original variance normalization. Both \(X\) and \(Z\) are symmetric. If the retained set is empty, \(r=1\) is allowed.

For ZG6, expand the exponential of \(X-Z\) to first order after conditioning on the revealed sigma-field. The linear term vanishes, while the pointwise complex Taylor remainder is bounded by \(t^2(X-Z)^2/2\). This gives precisely \(t^2r/2\), with no missing factor from the retained cosine product.

For ZG7, conditional Jensen gives the real exponential envelope for \(Z\). Cauchy–Schwarz and Hölder applied to the interpolation between \(X\) and \(Z\) bound
\[
\left(Ee^{2u[(1-v)Z+vX]}\right)^{1/2}
\le e^{u^2}.
\]
Thus the displayed \(|z|\sqrt r\,e^{u^2}\) is valid. No Lee–Yang property of \(Z\) is needed or asserted.

The stop-loss application ZG8 is also valid. The proof from the earlier batch uses only a symmetric convex-order pair, the Gaussian exponential envelope for \(X\), and second-moment difference \(r\). Here
\[
c(x)=E(X-x)_+-E(Z-x)_+\ge0,\qquad
c(-x)=c(x),\qquad \int_{\mathbb R}c(x)\,dx=r/2.
\]
For \(x>0\), \(c(x)\le x^{-1}e^{-x^2/2}\). Therefore
\[
EX^4-EZ^4
=12\int x^2c(x)\,dx
\le6B^2r+24e^{-B^2/2}.
\]
Taking \(B^2=2\log(2/r)\) gives exactly \(\Psi(r)\). The case \(r=1\) remains valid; at \(r=0\), \(X=Z\) almost surely. This is a direct fourth-moment bound, not an unjustified derivative of ordered MGFs.

In ZG9–10, the cluster masses and \(Z_{N,R}\) are normalized by the variance \(v_{N,R}\) of the same actual finite free cube. The original source uses \(V_N\). The already proved boundary comparison pays the resulting difference through \(t^2\delta_{N,R}\) or \(\Psi(\delta_{N,R})\). The retained-cluster estimates are applied before composing with this boundary comparison. Hence the two costs are added in the correct coordinates; neither \(V_N\) nor \(v_{N,R}\) is silently substituted for the other.

The strict negative characteristic value in ZG9 gives an actual original zero below \(t\). The original Lee–Yang fourth sum rule then gives \(K_N\ge12/t^4\). ZG10 follows from \(EX^4\le EZ^4+\Psi(r)\), the finite-to-original fourth bound, and \(K_N\ge0\). Its positive part is justified. These are sufficient interfaces, not verified original-model inputs.

## 2. Necessary mass and sufficient phase band

The derivative calculation for \(c_\alpha\) is correct. It proves the lower Gaussian envelope for each cosine on \([-\alpha,\alpha]\), with the required inequality direction.

Writing \(E=\{|t|A\le\alpha\}\), the full cosine product is at least \(e^{-c_\alpha t^2Q}\) on \(E\), and at least \(-1\) on its complement. Since the positive exponential is at most one and \(EQ=1\),
\[
\varphi_X(t)\ge E e^{-c_\alpha t^2Q}-2P(E^c)
\ge e^{-c_\alpha t^2}-2P(E^c).
\]
The factor two in ZG12 is necessary for this argument and correctly retained. If a zero occurs at \(0<t\le T\), then \(\{A>\alpha/t\}\subseteq\{A>\alpha/T\}\), and \(e^{-c_\alpha t^2}\ge e^{-c_\alpha T^2}\). This proves the necessary condition ZG14 with the stated threshold and sign. It has not been reversed into a sufficient condition.

On ZG15's event \(G\), the exceptional large phase lies where its cosine is at most \(-\sin\varepsilon\), while every other cosine is positive. Their product is at least \(e^{-c_\alpha t^2q}\). Multiplication by the negative large cosine therefore gives the claimed **upper** bound \(-\sin\varepsilon e^{-c_\alpha t^2q}\). The uniqueness of that cluster follows from \(\alpha<\pi/2\).

On \(S\), all factors are nonnegative. The full product is bounded above both by \(e^{-t^2q_0/2}\) and by \(\cos b_0\). The sets \(G\) and \(S\) are disjoint, and the complement contributes at most \(p_B\). Thus ZG17 is a valid phase-payment criterion, including its boundary cases \(b_0=0,\pi/2\). No probability estimate making that upper bound negative is claimed.

## 3. Gaussian entire limit in the adopted finite family

For \(J_{ij}=\beta_n/n\), the actual spin weight is \(\exp[\beta_n(M_n^2-n)/(2n)]\); the omitted diagonal term is constant. Thus the Hubbard integral represents the exact model in ZG18, rather than the nearby model with \(\tanh J_{ij}=\beta_n/n\).

After the change \(v=\sqrt{\epsilon_n}u\), the quadratic exponent is
\[
-v^2/2+z\sqrt{\beta_n}\,v+z^2\epsilon_n/2.
\]
The remainder from \(n\log\cosh\) is \(O_{v,z}((n\epsilon_n^2)^{-1})\) on each fixed compact set. The stated integrable envelope follows from \(|\cosh(x+iy)|\le\cosh x\) and \(\log\cosh x\le x^2/2\). This envelope is uniform on each complex compact; convergence of the local integrand is also uniform there. Splitting the integral into a bounded interval and its dominated tail proves the locally uniform entire convergence claimed in ZG20.

Cauchy's formula gives the convergence of every fixed derivative, including \(V_n/s_n^2\to1\). Replacing \(s_n\) by \(\sqrt{V_n}\) is therefore a convergent deterministic rescaling of an already locally uniform family. Every fixed disk has a positive minimum modulus of the limiting \(e^{z^2/2}\), so all normalized zeros eventually leave that disk. The complex conclusion is obtained directly and does not assume \(K_n\to0\) as an input.

Only \(n\epsilon_n^2\to\infty\) is needed for this Gaussian step. The additional condition \(n\epsilon_n^3\to0\) is used at the next, physical FK step. Their distinct roles are correctly retained.

## 4. ER theorem, conditional uniformity and moment transfer

The reviewer read all 397 extracted lines of Bollobás–Riordan, *A simple branching process approach to the phase transition in \(G_{n,p}\)*, [arXiv:1207.6209v1](https://arxiv.org/pdf/1207.6209), including Theorem 1, Lemmas 2–5, the large-component second-moment bound and the final sprinkling argument. The retrieved version is dated 26 July 2012; retrieval reference is turn171view0. The theorem assumes \(\eta\to0\) and \(N\eta^3\to\infty\), and concludes the giant-size estimate used by ZG21–22. It does not require the extra \(o(N^{-1/4})\) restriction of the different young-giant theorem in the peer proof.

Conditional on a spin configuration, agreeing edges are independent with the exact parameter \(p_n=1-e^{-2\beta_n/n}\). Conditional only on \(M_n=m\), random labels do not affect either sign class's component-size law. On every fixed magnetization band \(a\le |m|/\sqrt{V_n}\le b\),
\[
\eta=Np_n-1\sim |m|/n,\qquad
N\eta^3\asymp(n\epsilon_n^3)^{-1/2}\to\infty,\qquad
2\eta N\sim |m|.
\]
The expansion and constants in ZG21 are correct. In particular \(\epsilon_n/(|m|/n)\to0\) follows from \(n\epsilon_n^3\to0\), and \(\eta\to0\) follows from \(n\epsilon_n\to\infty\).

The author's deterministic-sequence contradiction establishes the required uniformity over feasible magnetizations in the band. A sequence violating uniformity would itself satisfy the theorem's deterministic parameter hypotheses. The later limits \(a\downarrow0\), \(b\uparrow\infty\) are taken after the Gaussian limit, so no unproved uniform estimate at \(m=0\) or in the far tail is needed.

The giant-size theorem is only a probability statement. The manuscript separately supplies its moment upgrade:
\[
Y_n=L_n^+/\sqrt{V_n},\qquad Y_n^2\le Q_n,\qquad
EQ_n^k\le EX_n^{2k}\le(2k-1)!!.
\]
Consequently \(Y_n-|X_n|\to0\) in every fixed \(L^r\). The nonnegative remainder \(R_n=Q_n-Y_n^2\) has expectation tending to zero and uniformly bounded higher moments, hence also tends to zero in every fixed \(L^r\). The inequalities
\[
0\le A_n^2-Y_n^2\le R_n,\qquad
0\le\sum_Ca_C^4-Y_n^4\le R_n^2
\]
justify ZG23–24. This step pays for every other cluster without a minority-class theorem. The joint quantities are evaluated under the actual Edwards–Sokal coupling.

It follows that the largest physical cluster has the absolute Gaussian limit, while the characteristic function tends to the positive Gaussian function and all zeros escape. This is a correct obstruction to graph-uniform mass-only criteria. Growing degree and varying couplings remain explicit, so it is not a counterexample to the prescribed three-dimensional critical source.

## 5. Connected path constant

For the endpoint source on a path, bond variables are independent and \(c=(\tanh J)^\ell\). Hence \(P(|M|=2)=(1+c)/2\), \(V=2(1+c)\), and
\[
\varphi(t)=(1+c)\cos^2(t/\sqrt V)-c.
\]
This yields, directly,
\[
y_1=\sqrt V\,\arctan(c^{-1/2}),\quad
K_4=3-\frac{2}{1+c}=\frac{1+3c}{1+c},\quad
\inf_t\varphi(t)=-c.
\]
Every zero is simple for \(0<c<1\). Differentiation and the complementary positive root give
\[
|\varphi'(y_1)|=2\sqrt c/\sqrt V
=\sqrt{\frac{2c}{1+c}},\qquad
y_2-y_1=2\sqrt V\,\arctan\sqrt c.
\]
Thus all constants in ZG25–27 are correct.

Adding weight \(\ell^{-2}\) on every interior site perturbs the raw source uniformly by at most \(\ell^{-1}\). The source remains uniformly bounded, its variance tends to two, and its normalized entire functions have the same compact limit. Rouché near the limiting double zero, zero-free smaller disks and the ordinary positive-source Lee–Yang property justify the first-zero limit. The stated vanishing negative depth for this perturbed source is restricted to fixed real compact intervals, as required; it is not a claim about its global infimum.

The path can use \(J=\beta_c\), but its graph and source still differ from the original free cubic source. This limitation is visible in both manuscript and handoff.

## 6. Peer and inherited source boundary

The following peer texts were read completely at checkpoint 3a3508a4335e81173eb42b3517cce6b2e4fddad2, and their retrieved Git blobs match the manuscript:

| Source | Blob | Adopted scope checked here |
| --- | --- | --- |
| Ising 3.3.7 work/mean-field-cancellation.md | e31e8b8ca5eae064d11e44ce64a80f9ff09e2184 | Exact complete-graph coupling, Gaussian window and variance normalization; the overlap is real and correctly credited. The manuscript's Hubbard proof independently supplies its needed Gaussian/entire statement. |
| Ising 3.3.7 work/cluster-stein.md | 7719d98be73535d7c7c001197adbba883947cdf3 | C17–C26 finite FK compensation and the uniform-integrability argument. Its separate Palm endpoint, heat-bath S42 and infinite-volume completion are not premises of the reviewed note. |
| Baseline work/local-lee-yang-response.md | bc0b49c9bae37464bab9ce40a2b45bfe0979f885 | Complete finite-support proof read. The reviewer independently checked the multiaffine Rayleigh sign, hyperbolic edge insertion, singular-value amplitude transfer, phase erasure and source-dependent simplicity/spacing constants used for the comparison. |

The baseline source was read from the existing local snapshot and its Git blob was independently calculated. The complete peer cluster text was read, but this is not a fresh audit of every external ancestor of its nonadopted endpoint and infinite-volume claims. The deeper Ding–Kim–Lubetzky–Peres contiguity theorem is not needed for the reconstructed BR route, and was not independently reread for this review.

The earlier scalar boundary and stop-loss results are inherited from the already reviewed own-unit batch. Their precise hypotheses and the composition constants used in ZG8–10 were independently checked above. This review does not rerun their earlier numerical or finite-current checks.

The bounded retrieval failures and literature exclusions in Section 7 are author-recorded source work. The reviewer checked the displayed susceptibility-to-zero inequality algebraically: its variance-normalized consequence grows as \(\sqrt{|\Lambda|}\) and supplies no uniform zero bound. The unadopted higher-Ursell monotonicity claim, inaccessible Nishimori–Griffiths proof and possible erratum are not accepted inputs of this review.

The handoff's final inventory change adds the supplementary zero-boundary-transfer.md and correctly identifies its root-derived result and collaborator check. That supplementary manuscript was not part of this independent review; no independent-review status is inferred for it from the present verdict.

## 7. Verification boundary

No executable mathematical test was run. The proofs are analytic; no remaining uncertainty called for repeating the old finite checks. File hashes identify the reviewed objects and do not count as mathematical validation.

The accepted result is a concrete same-box geometric interface, a one-way necessary FK mass condition, an explicit phase-band sufficient condition, and two rigorously scoped finite-model calibrations. A positive retained cosine margin or strict fourth gap in actual growing critical cubic boxes remains unproved. No part of this review upgrades these interfaces to fixed-power normalization, full-scale uniqueness, positive non-Gaussian amplitude or conformal covariance.
