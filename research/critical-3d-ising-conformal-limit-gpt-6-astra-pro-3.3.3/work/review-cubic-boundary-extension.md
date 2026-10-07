# Independent audit: macro cubic prediction and the same-law fourth extension defect

Date: 2026-10-07. Reviewer: current-mixing investigator, unit Ising 3.3.3. This is the root-assigned independent, nonauthor review of the complete scratch candidate by the old-unit investigator. Only this scratch review was created. The candidate, frozen manuscripts, repository indices and peer units were not edited.

## 1. Frozen object and verdict

Reviewed object: /workspace/scratch/321656ef29d0/audit-old/cubic-prediction/cubic-boundary-extension-candidate.md.

- Full scope: §§1–9, CP1–CP28, including the optional observation interpretation.
- Size: 28,688 bytes, 411 lines.
- SHA256: b96713be0e45da589c5d38b2f51200ea038cb0973ddab1131c8a654447c8e0b0.
- The hash was checked before and after the mathematical reading.

**Verdict: accepted within the stated conditional class; no mandatory mathematical correction found.** In particular, the implication from a non-Gaussian actual body-field law to a strictly improving fixed macroscopic odd cubic predictor passes independent reconstruction. The proof is not merely a fourth-moment sufficient test. Its necessary direction uses actual Euclidean invariance, separated analyticity, the three-pairing current bound, same-law trace identification, and a bounded fractional-harmonic uniqueness argument.

The exact quantifiers matter. Assume LP's global (P), locally uniform same-sequence (R), and \(p=2\Delta\in(1,2)\). Choose one actual field-law subsequence. All trace, bulk and moment statements use that same law and subsequence. Finite free volume tends to infinity before the spacing tends to zero. Once the law is selected, the tests, the regression cutoff, and every coefficient of the successful polynomial are fixed. The theorem does not supply a non-Gaussian actual law, establish (P) or (R), prove the hidden-boundary-energy term vanishes, or prove the original conformal-limit problem.

The review below makes one standard implicit functional-analytic step completely explicit: the bounded-function fractional Laplacian in CP27 defines a tempered distribution, so its vanishing on compact tests extends to Schwartz tests before division by the nonzero-frequency multiplier. This follows from an elementary \(L^1\) bound and needs no new hypothesis or change to the author's conclusion.

## 2. Sources actually read and precise adoption boundary

The whole candidate was read. The directly necessary source proofs and interfaces were read, not inferred from review labels.

| Source | Exact object or reading boundary | Role |
| --- | --- | --- |
| Own LP, work/linear-plane-projection.md | SHA256 c75fb71f4946c257384f6c3c776b93c54cacfc96fe99f94472f9b983a989af40; blob 30228b0357c27b2d89bfae101f172be9f104b99b | Its complete proof was previously written and checked in this investigation. This audit directly reread LP1–LP8, LP18–LP21 and the fixed-test, residual and source scope. These are two-point results with the finite-box-first order. |
| Own AS, work/analytic-four-point-shape.md | SHA256 10b95972f27d16601bd30eb6979bf45e7ea31ad06c600a574643f0c0fb172d39; blob 07d7f877d516caddc64304a0c5ff2853f8e9c58a | Whole main note read. It supplies the already adopted same-tangent Euclidean, analytic and original point-kernel interfaces and the fixed-power/block normalization identity. No historical rotation chain is newly certified here. |
| Peer 3.3.5, plane-trace.md, at f245ef496b4de1c8fba44871c6b1f1f2afa9163c | Whole 225-line note read; blob 85c4847484ba2473271f08ded4e16c8fd7ce9fbd; SHA256 cff4c8e976e90f1eae5aaf528b5c28fd5fd96b1879c9ca985756b81221f148b3 | The actual plane trace is a mean-square limit of body thin layers on every already selected body-law sequence; fixed joint moments also converge. This is conditional on (P), and is not conditional independence. |
| Peer 3.3.4, gaussian-detection-repair.md, at the same pin | Whole exact 174-line, 12,247-byte object read; blob c8033128742b87b2667aa6690c7bfe916492bdbe; SHA256 d8119733217ec92d8f1391115229e0d54c41573e9e4f56e5b676f3b22fbb250d | Positive-source Lee–Yang coefficient inequality (3.2), ordinary Wick bounds, signed absolute envelopes, and fourth-defect-zero implies Gaussian. The withdrawn actual-spectator high-order claim is not used. |
| Peer 3.3.4, contact-removal.md | The necessary §§1–4 were read; local scratch SHA256 1b60e1c9cc7d01620f69b0b3ef5fcd0237ac36e392c3a0cdf354dd5e438c935a | No hidden connected contact. Here the simpler direct (P) and pairing-majorant proof is enough, so acceptance does not require its later RP discussion. |
| Aizenman–Duminil-Copin, arXiv:1912.07973v4 | [Primary HTML](https://arxiv.org/html/1912.07973v4), §3.2, (3.11), directly reopened and read | The dimension-independent two-current four-point identity, with probability bounded by one, gives CP22 for each pairing. No four-dimensional asymptotic or augmented-current comparison is imported. |
| Caffarelli–Silvestre, arXiv:math/0608640v2 | [Primary PDF](https://arxiv.org/pdf/math/0608640), §2.4 (2.3), §3.1 (3.1)–(3.6), directly reopened and read | Existing positive fractional Poisson formula and boundary operator. The present normalization, bounded punctured regularity, and point-source removal are also reconstructed below. Initial alternate PDF endpoints failed; the exact primary PDF was subsequently read successfully. |
| Own PO and LCF | PO SHA256 78a3463f49e9e9fc6755404ec6ab10d721dac91b1d6bb4b67482fed24b98568e; LCF SHA256 83cd9ba0dbc6f4afe37523b0e38fb528b33b05a6e7a6729decff6e78dfb0cf16 | Previously independently checked finite-observation formulas and late-time bounds, used only for optional §8. They are not an input to the cubic completeness proof. |

The peer trace and Lee–Yang files were checked against the exact sizes and hashes above. In particular, the exact Lee–Yang copy adjacent to the candidate was used rather than an earlier scratch copy with an extra final newline. The main draft correctly attributes these existing mechanisms and retains their assumptions.

## 3. Actual normalization, same-law trace and contact passage

The conditional setting is coherent. For \(\Gamma_L^2=\sum_{x,y\in\{0,\ldots,L-1\}^3}G(x-y)\) and \(L=\lfloor a^{-1}\rfloor\),

\[
[c a^{3-\Delta}\Gamma_L]^2
=a^6\sum_{x,y\in\{0,\ldots,L-1\}^3}
c^2a^{-p}G(x-y).
\tag{RCP1}
\]

For a displacement at physical distance at most \(\epsilon\), (P) bounds this sum by \(C(a+\epsilon)^{3-p}\). Away from that diagonal, (R) gives the Riemann limit. The physical side length \(aL\) tends to one for every real spacing sequence, not just integer reciprocal spacings. Thus CP3's finite positive limit is exact. The fixed-power field is an asymptotically fixed positive multiple of the already treated block-normalized actual field. AS's Euclidean invariance, analytic separated kernels and same-law point-kernel convergence therefore transfer to this selected law.

This conversion does not prove a pure power normalization without (R). It uses (P) to remove the diagonal and (R) to identify the off-diagonal limit. The Riesz covariance is nonzero away from zero, so the white-noise branch of the general block-normalized theory is absent in this conditional class.

The peer trace theorem uses the real Ising two-point difference estimate and (P) to give

\[
\limsup_{a\downarrow0}
E\left|T_a(h)-\Phi_a(\rho_\epsilon\otimes h)\right|^2
\le C_h\epsilon^{2-p}.
\tag{RCP2}
\]

Consequently, on the chosen body-field sequence, \(T(h)\) is a mean-square limit of linear body tests and does not require another subsequence. Positive absolute envelopes give uniform higher moments, so the same trace identification holds jointly at every fixed polynomial order. In particular, a Gaussian body law would have a jointly Gaussian trace.

The direct plane diagonal budget is \(O((a+\epsilon)^{2-p})\); it tends to zero because \(p<2\). At fourth order, the ordinary Wick majorant is a sum of products of two covariance kernels with disjoint labels. Each product is locally integrable, including plane variables. Its own paired diagonals have the preceding vanishing budget, and a diagonal identifying labels in different pairs has zero measure under that locally integrable product. This proves the trace fourth-kernel identification used later, not merely the two-point trace formula. Body/plane mixed tests have a positive normal gap where required. There is no additional connected contact left invisible to the separated kernels.

## 4. Regression kernel and fixed compact cutoffs

Set \(s=1-p/2\in(0,1/2)\). Direct polar integration gives

\[
\int_{\mathbb R^2}
\frac{s}{\pi}\frac{\tau^{2s}}{(\tau^2+|z|^2)^{1+s}}\,dz=1.
\]

The Gamma integral and Gaussian Fourier transform yield

\[
\widehat{\mathsf P_\tau}(q)
=\frac{\tau^{2s}}{\Gamma(s)}
\int_0^\infty u^{s-1}e^{-u\tau^2-|q|^2/(4u)}\,du.
\tag{RCP3}
\]

LP's covariance transform is

\[
Q(q,\tau)=\frac{\pi}{\Gamma(1-s)}
\int_0^\infty u^{-1-s}e^{-u\tau^2-|q|^2/(4u)}\,du,
\quad
Q(q,0)=\frac{\pi\Gamma(s)}{\Gamma(1-s)}
(|q|^2/4)^{-s}.
\]

In the ratio, substitute \(u=|q|^2/(4\tau^2v)\). The prefactor and power become exactly RCP3, so CP5 has the correct normalization, not just proportionality. Unit mass determines the zero-frequency value by continuity.

For fixed \(f\) supported a positive normal distance from the plane, \(h_f=\int f(\tau,z)\mathsf P_\tau(z-\cdot)\,dz\,d\tau\) is smooth and has

\[
|h_f(w)|\le C_f(1+|w|)^{-\alpha},
\qquad \alpha=4-p>2.
\tag{RCP4}
\]

It lies in \(L^1\cap L^\infty\), is nonnegative when \(f\) is nonnegative, and its Fourier transform is the exact Riesz regression coefficient \(H_f\). Hence its mean-square trace limit is the complete continuum linear projection \(L_f\), with squared norm \(\mathcal Q_f\).

The cutoff estimate CP9 is also correct:

\[
\epsilon_{f,R}^2
\le C\iint_{|z|,|w|\ge R}
|z|^{-\alpha}|w|^{-\alpha}|z-w|^{-p}\,dz\,dw
\le C_f R^{p-4}.
\tag{RCP5}
\]

After rescaling, the remaining integral is finite. The diagonal is locally integrable because \(p<2\). On noncomparable radii, use the larger radius for \(|z-w|^{-p}\) and the integrable smaller-radius weight. On comparable radii, integration of \(|z-w|^{-p}\) up to the common radius yields a factor of order \(r^{2-p}\). These estimates prove integrability and the stated homogeneous exponent. Neither a mesh-dependent cutoff nor a higher moment bound for the complete microscopic regression is being smuggled into this step.

## 5. Exact cubic cost and its converse

For \(Y=T(h)\), \(v=EY^2\), and \(C=Y^3-3vY\), centered linear \(Z\) satisfies \(E[ZC]=\kappa_4(Z,Y,Y,Y)\). This is a cumulant identity. It does not assert that \(C\) is orthogonal to the true linear trace space; indeed \(E[YC]=\kappa_4(Y)\).

Let \(L_R=T(h_{f,R})\), \(b_R=E[(X-L_R)C]\), \(b=E[(X-L_f)C]\), and \(S=EC^2\). The mean-square cutoff gives

\[
|b_R-b|\le\epsilon_R\sqrt S.
\tag{RCP6}
\]

In each actual finite box, plane measurability and reflection give

\[
E|M-P|^2=E[XX^-]-2E[XP]+E[P^2].
\tag{RCP7}
\]

For any fixed polynomial \(P\), take outer volume first and then the selected law sequence. All the terms on the right are fixed joint moments, so CP14 follows without taking a continuum limit of conditional expectations.

Since \(X-L_f\) is orthogonal to all linear trace variables,

\[
\begin{split}
\mathcal D(L_R+\lambda C)
&=d_f+\|L_f-L_R\|_2^2
-2\lambda E[(X-L_R)C]+\lambda^2 EC^2\\
&=d_f+\epsilon_R^2-2\lambda b_R+\lambda^2S.
\end{split}
\tag{RCP8}
\]

This independently verifies CP15, including the sign and exact coefficient of the cross term. The subtraction uses the limiting \(v\), fixed before varying \(a,N\); at a finite spacing the literal cumulant cancellation is not asserted. Finite-mesh identity RCP7 is exact regardless.

Minimization over the displayed scalar coefficient gives \(\lambda=b_R/S\) and

\[
\mathcal I_R=b_R^2/S-\epsilon_R^2.
\tag{RCP9}
\]

If \(b=0\), RCP6 forces \(\mathcal I_R\le0\) for every cutoff. If \(b\ne0\), choose one finite \(R\) with \(\epsilon_R\sqrt S\le |b|/4\). Then

\[
\mathcal I_R\ge
\frac{(3|b|/4)^2-(|b|/4)^2}{S}
=\frac{b^2}{2S}>0.
\tag{RCP10}
\]

Thus the if-and-only-if in CP17 is exact for this predictor family. It is stronger than asserting that an arbitrary nonzero fourth coefficient at an arbitrary cutoff is sufficient. It retains the complete microscopic linear baseline, rather than comparing with one poorly chosen smooth linear test.

## 6. Positive cubic denominator: independent check of CP19

For nonzero \(h\ge0\), Riesz positive definiteness gives \(v>0\). Set \(m_j=EY^j\) and \(q=3v^2-m_4\ge0\). The adopted positive-source Lee–Yang repair, specialized to the sixth moment, gives

\[
m_6\ge15v^3-15vq.
\tag{RCP11}
\]

The coefficient is \(15\), as follows from its (3.2) at degree six. This inequality passes from each finite positive lattice source to the plane trace by the already identified fixed moments. It is not an actual-spectator inequality.

Ordinary Wick gives \(m_6\le15v^3\), and Cauchy gives \(m_4\ge v^2\), so

\[
S=m_6-6vm_4+9v^3\le18v^3.
\]

RCP11 yields \(S\ge6v^3-9vq\). A separate Cauchy inequality \(m_6\ge m_4^2/v\) yields \(S\ge q^2/v\). If \(q\le v^2/2\), the first lower bound is at least \(3v^3/2\). Otherwise the second is at least \(v^3/4\). Therefore

\[
v^3/4\le S\le18v^3.
\tag{RCP12}
\]

All powers and constants in CP19 pass. Positivity of the probe is essential for the chosen Lee–Yang input, and the theorem explicitly uses that class. A signed bulk packet or cutoff does not invalidate these bounds, because only the positive \(Y\) enters this one-variable estimate.

## 7. The complete microscopic residual and the order of limits

The outer-volume limit in CP20 is a substantive point. It follows from LP's graph-core theorem, not from coefficientwise convergence of a fixed covariance matrix.

At fixed \(a\), write \(L_{a,N}=g_{a,N}\cdot\sigma\), extending coefficients by zero off the plane box. LP proves strong convergence \(g_{a,N}\to g_a\) in the fixed deterministic space \(\ell^2(\mathbb Z^2)\). For \(C_{h,a}=T_a(h)^3-3vT_a(h)\), define \(d_N(z)=E_N[\sigma_zC_{h,a}]\), also extended by zero. At this stage its source support is finite, and ordinary four-spin Wick, including repeated labels, gives

\[
|d_N(z)|\le C_{a,h}\sum_{y\in K_{a,h}}G(0,z-y).
\tag{RCP13}
\]

Every translate on the right belongs to \(\ell^2(\mathbb Z^2)\), because \(p>1\). Its square is a summable, \(N\)-independent majorant after using the finite number of terms. Local free-volume moment convergence therefore gives \(d_N\to d_\infty\) in \(\ell^2\), and \(\langle g_{a,N},d_N\rangle\) converges. This proves the required scalar expectation limit while keeping distinct Gibbs spaces distinct.

For the spacing limit, compare \(L_{a,N}\) with the fixed \(T_a(h_{f,R})\). LP6 and Cauchy bound the discrepancy after the first two limits by \(\epsilon_R\sqrt S\). The remaining fixed polynomial has the already identified same-law moment limit \(b_R\). Taking \(R\to\infty\) only now proves CP20.

No sixth-moment bound on \(L_{a,N}\), and no uniform control of its coefficients as \(a\to0\), is needed. Plane measurability lets \(X\) be replaced by \(M\) in this covariance. Finite-box Cauchy, CP2 and CP20 give \(|b|^2\le d_f S\), with no hidden sign or lower-bound claim.

## 8. Bounded three-source plane kernel from the actual current identity

The primary ADC identity (3.11) expresses \(U_4\) as minus twice a paired covariance product times a probability. Permuting the four labels gives all three versions. Their scaling limits in the same actual law, with unit Riesz covariance, yield

\[
-2\min_{\{ij\}\{kl\}}
|x_i-x_j|^{-p}|x_k-x_l|^{-p}
\le U_4(x_1,x_2,x_3,x_4)\le0.
\tag{RCP14}
\]

Only an upper bound of one for each probability is used. This is valid for the actual finite/free current framework before the scaling limit, and does not assume any intersection lower bound.

Fix three distinct plane points \(y_1,y_2,y_3\) and let \(u(z)=U_4((0,z),(0,y_1),(0,y_2),(0,y_3))\) off those points. The use of the minimum is decisive. Near \(y_1\), select the pairing \(z\) with \(y_2\) and \(y_1\) with \(y_3\); both distances are bounded below. The analogous choices work near the other two sources. Thus \(u\) is globally bounded, even though a single fixed pairing would exhibit an artificial divergent upper bound near its own partner.

The separated analytic kernel is smooth elsewhere. At infinity, every pairing has one factor \(O(|z|^{-p})\) and one fixed finite factor, so \(u(z)=O(|z|^{-p})\). On a compact set of source triples with a positive mutual separation, these boundedness and tail constants can be chosen uniformly. Arbitrarily assigning values at the three points changes no distribution. No pointwise trace random variable is asserted.

The locally integrable pairing-majorant argument in §3 identifies the corresponding integrals with trace cumulants. This includes plane variables whose test supports overlap, after first removing and then restoring all pair diagonals. In the Poisson step only separated triple supports are needed, making the uniform bound above immediately available.

## 9. Universal cubic invisibility implies the exact extension equation

Assume \(b_{f,h}=0\) for every nonnegative separated product bulk test and nonzero nonnegative plane test. For \(h=\sum_{i=1}^3t_i h_i\), with all \(t_i>0\), the expression is a cubic polynomial in \(t\). Its vanishing on the open positive coefficient cone makes every coefficient vanish. The coefficient of \(t_1t_2t_3\) is six times

\[
E[(X-L_f)
(Y_1Y_2Y_3-C_{12}Y_3-C_{13}Y_2-C_{23}Y_1)].
\tag{RCP15}
\]

The factor six in CP23 is correct. The linear subtraction terms can also be removed using orthogonality of \(X-L_f\), but retaining them displays the cumulant identity exactly.

Linearity and density of products allow arbitrary smooth bulk tests supported a positive distance from the plane. Equivalently, localization by nonnegative normal and tangential products already detects any nonzero continuous bulk dependence.

Insert \(h_f(w)=\int f(\tau,z)\mathsf P_\tau(z-w)\,dz\,d\tau\) in the cumulant term containing \(L_f\). For separated \(h_i\), the source-triple bound from §8 gives a common \(L^\infty\) bound on \(u(w)\). Hence the \(w\)-integral against the \(L^1\) function \(h_f\) is absolutely convergent. Compact cutoffs converge in mean square for the trace cumulant and by dominated convergence for this integral. Thus the noncompact regression kernel is used legitimately.

The resulting tensor-test identity is exactly CP24:

\[
U_4((\tau,z),(0,y_1),(0,y_2),(0,y_3))
=\int_{\mathbb R^2}\mathsf P_\tau(z-w)u(w)\,dw
\quad(\tau>0).
\tag{RCP16}
\]

This first holds distributionally in the separated triple and positive-height variables. The uniform triple bound, pointwise continuity off finitely many null points, and integrable Poisson tail give continuity of the right side in all those variables by dominated convergence. The left side is analytic. Therefore the identity holds at every separated configuration, with no fresh subsequence and no undefined plane point field.

## 10. Normal analyticity forces fractional harmonicity

Fix \(z\) away from the three sources. Analyticity of the actual four-point kernel in the first normal coordinate gives

\[
U_4((\tau,z),(0,y_1),(0,y_2),(0,y_3))-u(z)=O(\tau).
\]

The even reflection symmetry would improve this to \(O(\tau^2)\), but it is not needed. Since \(2s=2-p<1\), division by \(\tau^{2s}\) tends to zero.

Using the exact unit mass and formula for \(\mathsf P_\tau\), the same quotient equals

\[
\frac{s}{\pi}\int
\frac{u(w)-u(z)}{(\tau^2+|w-z|^2)^{1+s}}\,dw.
\tag{RCP17}
\]

Near \(w=z\), local \(C^1\) regularity gives a dominating integrand of size \(C|w-z|^{-1-2s}\), whose planar radial integral is \(\int_0^1r^{-2s}\,dr<\infty\). Away from \(z\), global boundedness gives an integrable tail. The isolated source points do not spoil either bound. Dominated convergence proves \((-\Delta)^s u(z)=0\) there. This checks CP25–CP26 directly in exactly the stated regularity class. No lattice normal derivative or mesh/derivative interchange is involved.

The primary fractional-extension formula has the same kernel powers with \(n=2\) and \(1-a=2s\). The draft's computation supplies the constant and the punctured bounded case actually used, rather than importing a stronger regularity theorem without verifying its hypotheses.

## 11. Point-source removal and the tempered-distribution step

Here is the full distributional verification of CP27 and the subsequent Fourier argument.

For \(0<2s<1\) and \(\varphi\in\mathcal S(\mathbb R^2)\), the translation-difference formula gives

\[
\begin{split}
\|(-\Delta)^s\varphi\|_1
&\le C_s\int_{\mathbb R^2}
\frac{\|\varphi(\cdot+h)-\varphi(\cdot)\|_1}
{|h|^{2+2s}}\,dh\\
&\le C_s'\bigl(\|\nabla\varphi\|_1+\|\varphi\|_1\bigr).
\end{split}
\tag{RCP18}
\]

Use \(|h|\|\nabla\varphi\|_1\) for \(|h|\le1\) and \(2\|\varphi\|_1\) for \(|h|>1\). Both radial integrals converge precisely in the required range. Therefore \(\langle F,\varphi\rangle=\langle u,(-\Delta)^s\varphi\rangle\) is continuous in the Schwartz topology for bounded \(u\). It defines a tempered distribution. It is also well defined on compact tests by the same calculation.

For tests supported away from the three sources, the absolute translation-difference integral and the local \(C^1\) property justify Fubini. The distribution agrees there with the pointwise integral in §10, so its support is contained in the three points.

For \(\varphi_\epsilon(z)=\varphi((z-y_j)/\epsilon)\) whose support excludes the other two points, the exact scaling law gives

\[
|\langle F,\varphi_\epsilon\rangle|
\le \|u\|_\infty\epsilon^{2-2s}
\|(-\Delta)^s\varphi\|_1
\longrightarrow0.
\tag{RCP19}
\]

A distribution supported at one point is a finite sum of Dirac derivatives. Its action on \(\varphi_\epsilon\) is a finite sum of constants times \(\epsilon^{-|\alpha|}\partial^\alpha\varphi(0)\). A smooth compact test can have any prescribed finite Taylor jet at zero. Isolating each derivative coefficient in turn, RCP19 excludes every one, including the ordinary Dirac mass. Repeating at the three points proves \(F=0\) on compact tests.

By RCP18 and density of compact smooth tests in Schwartz space, \(F=0\) also on all Schwartz tests. For a Schwartz \(\varphi\) with Fourier support separated from zero, division of \(\widehat\varphi\) by the smooth nonvanishing multiplier \(|q|^{2s}\) yields another Schwartz transform. Testing \(F=0\) against its inverse transform proves \(\langle u,\varphi\rangle=0\). Thus \(\widehat u\) has support at zero.

The point-support structure theorem now says that \(u\) is a polynomial distribution. Since \(u\) has a bounded function representative it is constant, and its \(O(|z|^{-p})\) decay makes the constant zero.

This establishes the complete logical chain. The fractional operator was applied only to test functions before the frequency support conclusion; no product of an arbitrary distribution with \(|q|^{2s}\) at the origin was used. RCP18 simply makes explicit the standard test-space transition already implicit in the candidate. It adds no assumption and is not a reason to reject the draft.

## 12. Cubic completeness and Gaussian detection

The vanishing of \(u\), followed by RCP16, gives \(U_4=0\) for three separated plane points and a fourth point off the plane. Every nondegenerate tetrahedron can be moved into this form by a Euclidean isometry, choosing the half-space orientation as necessary. The remaining separated configurations are limits of such tetrahedra, so continuity gives zero there as well.

The contact budget in §3 then makes the entire fourth cumulant distribution zero, not just its pointwise kernel. The exact positive-source Lee–Yang repair applies to the actual field laws under the fixed positive normalization and common moment bounds. It forces the complete law to be Gaussian.

This proves the contrapositive:

\[
\bigl[b_{f,h}=0\text{ for every stated positive product }f
\text{ and positive }h\bigr]
\ \Longrightarrow\ \mu\text{ Gaussian}.
\tag{RCP20}
\]

Conversely, for a Gaussian body law, the same-law trace and \(L_f\) are mean-square linear Gaussian variables. All the cumulants defining \(b\) vanish. Together with RCP9–RCP12, this proves all three equivalences in the candidate.

The positive-test extraction also checks out. Failure of the universal extension identity is detected by localized nonnegative bulk product tests and three separated nonnegative plane tests. The resulting cubic coefficient polynomial is nonzero, so it is nonzero for some point in the positive coefficient cone. This gives one positive \(h\), after which RCP5 and RCP10 choose a finite cutoff and RCP9 chooses a fixed coefficient. This is a qualitative existence statement. Analyticity alone supplies no numerical lower bound for the actual Ising fourth amplitude.

## 13. Hidden energy and optional observation interval

Let \(\mathcal T\) be generated by a fixed countable dense set of smooth plane trace tests. Uniform positive-envelope moments give exponential integrability for every finite trace vector. If an \(L^2\) random variable is orthogonal to all its polynomials, Cauchy shows that its signed-measure Laplace transform is analytic; all derivatives vanish. Fourier uniqueness then makes the corresponding conditional expectation zero. Increasing the number of coordinates proves density of fixed trace polynomials in \(L^2(\mathcal T)\). Spin-flip symmetry permits odd polynomials for the odd bulk variable.

Nonnegativity of RCP7's limit for scalar multiples of every fixed polynomial implies

\[
|E[XP]|^2\le V_f E[P^2].
\]

By the preceding density, \(m_f=E[X\mid\mathcal T]\) satisfies \(\|m_f\|_2^2\le V_f\). Its linear projection is \(L_f\), so

\[
d_f=\|m_f-L_f\|_2^2+
\bigl(V_f-\|m_f\|_2^2\bigr),
\qquad\text{both terms nonnegative}.
\tag{RCP21}
\]

This is CP28. More explicitly, \(\mathcal D(P)=V_f-\|m_f\|_2^2+\|m_f-P\|_2^2\); therefore a positive finite cubic improvement is a lower certificate for the first term, not for extinction of the second. For a Gaussian law, \(m_f=L_f\), and the positive two-point deficit can reside entirely in the unresolved second term. There is no contradiction with a hypothetical Gaussian actual tangent.

For optional §8, PO's degree-three logarithmic observation cutoff is \(8(2+p+\epsilon)\log(1/a)\) for the fixed polynomial. On the same longer interval, the LCF residual tail satisfies

\[
a^{p-2}e^{-T_a/8}=a^{2p+\epsilon},
\]

with its additional \(O(1/\log(1/a))\) term. The complete finite response identities and the uniform tails therefore put the retained polynomial and complete-linear residual energies in the stated outer-volume liminf/limsup enclosures, with limits \(d_f-\mathcal I_R\) and \(d_f\). Their difference tends to the certified improvement. No sign of the difference of time integrands, finite common limiting time, infinite observation posterior, or exchange of a mesh limit and an integral is required. The normal, spatial-heat and observation parameters remain distinct.

## 14. Scope decisions and final acceptance

The following stronger claims would not follow and are not present in the accepted draft:

- Positivity of \(d_f\) proves non-Gaussianity.
- A nonzero fourth cumulant at a poorly controlled cutoff automatically beats complete linear prediction.
- Gaussian normal ordering makes the actual cubic orthogonal to the actual trace linear space.
- A plane point kernel is a pointwise trace random variable.
- A vanishing fractional operator outside finitely many points alone rules out point-supported source distributions without the boundedness argument.
- A result for fixed polynomials permits growing coefficients or a mesh-dependent regression cutoff without additional estimates.
- Same-law trace convergence is limiting conditional independence.
- The cubic certificate makes all hidden microscopic boundary energy macroscopically predictable.

None of these overstatements is needed. The actual accepted gain is a rigorously finite four-/six-moment certificate, plus completeness of that cubic detection within the stated actual analytic Riesz class. Its proof uses equal-standing source results with their displayed hypotheses. No critical non-Gaussian amplitude or original fixed-power conformal limit has been established by this audit or by the candidate.

No mandatory revision is requested. The author manuscript remains frozen at the hash in §1.
