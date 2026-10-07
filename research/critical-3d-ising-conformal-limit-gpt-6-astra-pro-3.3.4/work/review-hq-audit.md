# Independent review of the Hessian-orthogonal deductions in hq-audit §§8–9

Date: 2026-10-07, batch 8. Reviewer: the critical-deficit branch, independently of the reflection-gap author of [hq-audit.md](hq-audit.md). **Verdict: the new deductions in §§8–9 pass.** This review checks (H21)–(H26), their source geometry, the compact diagonal-transverse obstruction, and the independent-spin plus Hessian-GFF comparison. The definitions and actual HQ-to-Dirichlet interface in §§1–7 were read to fix the inputs. This is not a second independent certification of that earlier section's full spectral-fiber, alias or axial-supplement proof. The actual-model statements below use its stated (H2)–(H3) and positive contact coefficient as inputs.

## 1. Exact lattice cancellation

Use the convention already fixed in [bond-reflection.md, §3](bond-reflection.md):
\[
 \Delta_i\phi(x)=\phi(x+e_i)+\phi(x-e_i)-2\phi(x),
 \qquad \mathcal L_i=-\Delta_i.
\]
The translations commute, hence for the finite coefficient array in (H21),
\[
 \sum_i h_{N,i}=0,
\]
\[
 N^{-2}\sum_i\mathcal L_i h_{N,i}
 =\mathcal L_0\mathcal L_1-\mathcal L_0\mathcal L_2
  +\mathcal L_1\mathcal L_2-\mathcal L_1\mathcal L_0
  +\mathcal L_2\mathcal L_0-\mathcal L_2\mathcal L_1
 =0,
\]
where the displayed operator acts on \(q_N\). Self-adjointness of each lattice second difference and finite support then give
\[
 \sum_{x,i}h_{N,i}(x)\Delta_i\phi(x)
 =-\sum_x\phi(x)\sum_i\mathcal L_i h_{N,i}(x)=0.
 \tag{R1}
\]
No limit, distributional interpretation of a point field, or probabilistic property of \(\phi\) is needed. It is an exact finite linear combination of its point values. Also \(Ph_N=h_N\); applying the trace projection to the Hessian does not change (R1).

The source remains legitimate for the actual reflection inequality. Its difference stencils enlarge the support of \(q_N\) by a bounded number of lattice steps, as do the symmetric bond observables. Since \(q\) has a fixed positive physical time gap, all primitive spin endpoints lie strictly in the positive half-space for sufficiently large \(N\). Cancellation is exact for every \(N\); this large-scale restriction concerns only the positive-half support assertion.

## 2. The Dirichlet budget and its strictly positive leading term

For real \(q\in C_c^\infty\), uniform Taylor expansion gives
\[
 h_N(x)=\mathcal Hq(x/N)+O_q(N^{-2}),
 \qquad
 h_N(x+e_r)-h_N(x)
 =N^{-1}\partial_r\mathcal Hq(x/N)+O_q(N^{-2}).
 \tag{R2}
\]
The estimates hold on a fixed compact physical box containing all supports. Here \(\mathcal Hq\) has exactly the component signs in (H24), because \(\mathcal L_i q_N=-N^{-2}\partial_i^2q+O(N^{-4})\). Riemann sums and (R2) prove
\[
 N^{-3}\sum_x|h_N(x)|^2\longrightarrow\int|\mathcal Hq|^2,
 \qquad
 N^{-1}\mathcal D(h_N)\longrightarrow\int|\nabla\mathcal Hq|^2.
 \tag{R3}
\]
The error terms vanish after the displayed normalizations; no assertion about a growing derivative order is used.

Both limits are strictly positive when \(q\ne0\). If \(\mathcal Hq=0\), Fourier transformation makes \(\widehat q(k)\) vanish wherever the three numbers \(k_0^2,k_1^2,k_2^2\) are not all equal. This is a dense open set, so continuity of \(\widehat q\) forces \(q=0\). If \(\nabla\mathcal Hq=0\), then \(\mathcal Hq\) is constant, and compact support makes it zero, reducing to the first case.

Consequently \(\mathcal D(h_N)\) is genuinely of order \(N\) for these nonzero profiles. Applying the actual HQ bilinear bound with \(Ph_N=h_N\) gives
\[
 \operatorname{Var}Q(h_N)
 =\kappa\sum_x|h_N(x)|^2+O(\mathcal D(h_N))
 \sim\kappa N^3\int|\mathcal Hq|^2.
\]
The strict support gap removes the contact from the reflected pairing, yielding only
\(0\le\|Q(h_N)\|_\theta^2\le C_qN\).
The word “budget” refers to this proved upper estimate. Positivity of the Dirichlet asymptotic is not a lower bound on the actual reflected norm and does not establish its divergence. The manuscript keeps this distinction.

## 3. Double divergence is not full transversality

For \(H_{ij}=\delta_{ij}(\mathcal Hq)_i\), direct commutation of continuum derivatives proves
\[
 \sum_iH_{ii}=0,\qquad
 \sum_{i,j}\partial_i\partial_jH_{ij}
 =\sum_i\partial_i^2(\mathcal Hq)_i=0.
\]
Full transversality would instead require, separately for each \(i\),
\(\sum_j\partial_jH_{ij}=\partial_iH_{ii}=0\).
Each diagonal entry would then be constant along its own full coordinate line. Compact support forces that constant to be zero on every line. Thus every compact smooth **diagonal** divergence-free tensor is zero, even without imposing its trace condition. The nonzero cyclic source therefore cannot be called a compact full TT probe. A use of a TT Ward identity would need additional off-diagonal components and their own lattice realization.

## 4. The comparison covariance and HQ constant

Let \(\eta_x\) be independent fair spins and \(\phi\) an independent centered massless nearest-neighbor GFF on \(\mathbb Z^3\), with the normalization in bond-reflection §3. For the symmetric independent-spin bonds,
\[
 \operatorname{Cov}(K_i^\eta(x),K_j^\eta(y))=0\quad(i\ne j),
\]
\[
 \operatorname{Cov}(K_i^\eta(x),K_i^\eta(y))
 =\tfrac12\mathbf1_{x=y}
  +\tfrac14\mathbf1_{y=x+e_i}
  +\tfrac14\mathbf1_{y=x-e_i}.
 \tag{R4}
\]
Distinct unoriented edges are uncorrelated even if they share one endpoint: the remaining two independent centered spins make the expectation zero. Identical edges have variance one. This verifies all factors in (R4).

With \(\lambda_i=2(1-\cos k_i)\) and \(\Lambda=\sum_i\lambda_i\), projection and independence give exactly
\[
 \mathsf F_{\rm cmp}
 =P\operatorname{diag}(1-\lambda_i/4)P
  +c^2\frac{(P\lambda)(P\lambda)^{\mathsf T}}{\Lambda}.
 \tag{R5}
\]
The second term is assigned zero at \(k=0\). Both terms are positive semidefinite. Since
\(\|P\operatorname{diag}(\lambda)P\|\le\Lambda\) and
\(|P\lambda|^2\le|\lambda|^2\le\Lambda^2\),
\[
 \|\mathsf F_{\rm cmp}-P\|
 \le(\tfrac14+c^2)\Lambda
 =(\tfrac12+2c^2)w(k).
 \tag{R6}
\]
Thus HQ holds globally and the uniform zero-momentum contact coefficient is exactly \(\kappa=1\). The independent-spin term is finite range. Each Hessian covariance symbol is a linear combination of \(\lambda_i\lambda_j/\Lambda\); the dyadic Fourier estimate explicitly proved in bond-reflection §3 gives its \((1+|x|)^{-5}\) tail. This is compatible with (R6) and needs no Ising spin-product relation for the added Gaussian part.

For the cyclic source, (R1) removes the Gaussian part identically. In fact its remaining ordinary variance has the useful exact expression
\[
 \operatorname{Var}\mathcal Q(h_N)
 =\sum_x|h_N(x)|^2
   -\tfrac14\sum_{x,i}|h_{N,i}(x+e_i)-h_{N,i}(x)|^2.
 \tag{R7}
\]
This follows from (R5) and \(Ph_N=h_N\). Equations (R3) and (R7) independently verify the asserted nonzero order-\(N^3\) ordinary variance in the comparison.

## 5. Native cylinder RP, directional labels, and the zero reflected vector

The RP assertion has its physical support convention: a derived observable is admitted when **all primitive sites in its symmetric-bond and second-difference stencils** are in the permitted half-space. Merely placing the anchors there would not suffice at a microscopic boundary. This is the same convention used in hq-audit (H3), and the cyclic source has the required gap for large \(N\).

The independent-spin law is RP at coordinate site and link planes and at the native diagonal site planes. Conditioning on fixed-plane spins proves the site-plane assertion; disjoint reflected halves are independent in the link case. For the GFF, start with a positive mass in a finite reflection-symmetric free box. Site or native diagonal planes separate the nearest-neighbor Gaussian action after their plane variables are fixed. Coordinate link-plane crossing interactions give positive kernels \(e^{a\phi_-\phi_+}\), \(a\ge0\), by their nonnegative power expansion. Infinite-volume and then zero-mass limits preserve the cylinder polynomial forms; the covariance at each fixed set of sites is finite in dimension three. Density extends these forms to the usual square-integrable cylinder algebra. This supplies the native RP of the selected massless field rather than assuming it from covariance decay.

Independent products preserve RP: for finite sums of products of cylinder observables, the reflection Gram matrix is the entrywise product of the two positive Gram matrices; positivity and density finish the argument. The symmetric bond and symmetric second-difference stencils each transform under signed coordinate permutations by permuting the directional labels, without a sign-dependent anchor shift. The projection \(P\) commutes with these permutations. Thus the comparison retains the full claimed labeled transformation law and native RP with the support convention just stated.

After (R1), \(\mathcal Q(h_N)\) depends only on the independent spins in a finite positive-gap region. Its reflected copy depends on a disjoint set of independent spins. Each observable has mean zero, since each independent-spin bond does. Therefore
\[
 \mathbb E[(\theta\mathcal Q(h_N))\mathcal Q(h_N)]=0.
\]
Reflection Cauchy–Schwarz in the same positive-half space makes every defined OS pairing with this vector zero. This is an exact null reflection vector with positive ordinary variance, not a limiting small error.

Declaring the independent Gaussian factor unchanged under the global flip of the \(\eta\) spins makes the comparison observable even. It does not restore a bond identity with the magnetic spins, a random-current representation, or the specified critical Ising law. The manuscript explicitly disclaims those missing properties. Its conclusion is therefore valid in its stated scope: HQ, positive ordinary contact and native labeled RP alone do not force a nonzero reflected vector on this source subspace. The example supplies no obstruction to a stronger universal upper bound and no counterexample to an actual Ising mixed-response theorem using additional spin-product information.
