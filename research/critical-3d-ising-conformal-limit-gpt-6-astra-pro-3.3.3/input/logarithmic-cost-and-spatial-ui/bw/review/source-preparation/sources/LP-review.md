# Independent review: the complete microscopic linear plane projection

Date: 2026-10-07. Unit: Ising 3.3.3. Reviewer: the independent old-unit/proof-audit investigator. This formal report records a full independent reading and reconstruction of LP1–LP39 in [linear-plane-projection.md](../../../../../../work/linear-plane-projection.md), frozen as follows:

- SHA256: c75fb71f4946c257384f6c3c776b93c54cacfc96fe99f94472f9b983a989af40.
- Git blob: 30228b0357c27b2d89bfae101f172be9f104b99b.
- Size: 35,906 bytes / 689 lines.

I first read all 689 lines of the frozen scratch candidate, SHA256 30e06b21512dc0aa4c95423437c9462e8a626c99a948daae17a3ec3bbd70a3ea, Git blob 1c95c78ffbe90526d0a6d85a8752a9e34eca0ee8. I then read the complete archival diff and verified that only the opening attribution and source-record paragraph changed; LP1–LP39 and their proofs are identical. The complete independent scratch audit is retained at /workspace/scratch/321656ef29d0/audit-old/linear-plane-projection-candidate-audit.md, SHA256 40cb73fd7287fac422aa7555ebd576b8fa6dc2e02e6368b5409010583f36bfaa. Its mathematical review is included below.

The earlier skeleton and its independent audit were also retained. The latter is /workspace/scratch/321656ef29d0/audit-old/linear-plane-spectral-audit.md, SHA256 dbf527cd713b2e952442e1186dd0fce1518832e5d7a092ab6896f8671d08e537. The final manuscript adopts the one-step reflection, direct Fourier majorant and graph-core triangle argument checked there, and supplies the complete finite-box consequences, including LP36–LP39. This report checks those final statements themselves, rather than treating the earlier discussion as a proof.

**Verdict.** No blocking mathematical error or mandatory correction was found. LP6–LP8 hold under the explicit global upper bound (P) and the locally uniform same-subsequence Riesz asymptotics (R). The first limit is the outer finite free box, then the specified mesh subsequence, and only then the complexity of fixed smooth plane tests. The entire microscopic linear predictor is covered, with arbitrary signed regression coefficients depending on the mesh and box. The proof does not establish either additional two-point premise. It does not control approximation of the nonlinear conditional mean by macroscopic nonlinear observations.

## 1. Premises, finite energy and one-step monotonicity

The actual model is the zero-field homogeneous nearest-neighbor critical Ising free state in dimension three. The upper bound is global in the lattice displacement and uses \(p=2\Delta\in(1,2)\). The Riesz asymptotics are uniform on each fixed compact subset away from the continuum origin, along one specified sequence \(\mathcal A\). Both inputs concern the same actual two-point function. They do not assume a Gaussian law, higher-moment convergence, continuum trace construction or uniqueness.

The fixed bulk source lies at a positive physical distance from the plane. It and each fixed smooth plane test have finite lattice support at each mesh. The normal layer count is \(O(a^{-1})\); the plane count is \(O(a^{-2})\). All outer boxes in a fixed comparison eventually contain those supports. These conditions are used rather than silently imposing a relation \(N=N(a)\).

For the one-coordinate inequality LP9, I previously read and reconstructed the primary reflection comparison in Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), §5.1, equation (5.2). It allows a coordinate mid-edge mirror. Keeping the source at zero and reflecting the other source across the coordinate plane at \(n+1/2\) gives
\[
G(m,n,z_2)\ge G(m,n+1,z_2)\qquad(n\ge0).
\tag{LR1}
\]
The other coordinates are fixed. Coordinate evenness follows from the actual reflection symmetry. This is a one-step statement; the step-two substitute would introduce extra sine-denominator zeros and would not justify the proof as written. The final manuscript uses the required one-step input.

For every finite plane coefficient vector v, condition outside the even checkerboard sites in its support. The remaining spins are conditionally independent because those sites form an independent set. Their conditional fields are bounded in absolute value by \(6\beta_c\), so
\[
\operatorname{Var}\Big(\sum_zv_z\sigma_{(0,z)}\Big)
\ge s_\beta\sum_{\mathrm{even}\ z}v_z^2,\qquad
s_\beta=\operatorname{sech}^2(6\beta_c).
\]
Conditioning outside the odd sites yields the complementary inequality. Their sum proves LP10 with \(c_\beta=s_\beta/2\). In the infinite state only finitely many sites remain unconditioned, so this is an ordinary finite-set DLR calculation. Real and imaginary parts give the complex-coefficient version. The constant is independent of the outer box and number or signs of coefficients.

## 2. Fourier densities and the nonabsolute sums

Set \(g_m(z)=G(m,z)\). The global bound gives
\[
\sum_{z\in\mathbb Z^2}|g_m(z)|^2
\le C\sum_z(1+|z|_\infty)^{-2p}<\infty,
\tag{LR2}
\]
uniformly in the normal integer m, using \(p>1\). Thus each Fourier transform \(\gamma_m\) is an \(L^2\) function. The two-layer covariance has the matrix density with diagonal \(\gamma_0\) and off-diagonal \(\gamma_m,\overline{\gamma_m}\). Its quadratic form on two trigonometric polynomials is exactly the covariance of the two associated finite spin sums. Nonnegativity of all these forms implies positive semidefiniteness of the matrix density almost everywhere. The finite-energy form similarly gives \(\gamma_0\ge c_\beta\) almost everywhere. Hence
\[
|\gamma_m|\le\gamma_0,\qquad \gamma_0\ge c_\beta.
\tag{LR3}
\]
No positive sign for the scalar cross density \(\gamma_m\) is needed.

The choice of representative matters because the original double Fourier series need not be absolutely summable. At \(k_1\ne0\), use the monotone one-dimensional sequence from LR1. Abel summation and the bounded geometric partial sums prove, for \(R\ge1\),
\[
\left|\sum_{z_1>R}g_m(z_1,z_2)e^{-ik_1z_1}\right|
\le \frac{C g_m(R,z_2)}{|\sin(k_1/2)|},\qquad
\left|\sum_{|z_1|\le R}g_m(z_1,z_2)e^{-ik_1z_1}\right|
\le \frac{C g_m(0,z_2)}{|\sin(k_1/2)|}.
\tag{LR4}
\]
The negative tail is controlled by evenness. After doing this inner oscillatory sum, the resulting absolute bound is summable over \(z_2\), since \(p>1\). Thus the iterated representative is defined.

Subtracting the finite square splits the difference into the two \(z_1\) tails over all \(z_2\), plus the central \(z_1\) interval over \(|z_2|>R\). Their absolute bounds are respectively
\[
\frac{C}{|\sin(k_1/2)|}
\sum_{z_2}(1+\max\{R,|z_2|\})^{-p},
\qquad
\frac{C}{|\sin(k_1/2)|}
\sum_{|z_2|>R}(1+|z_2|)^{-p}.
\]
Each is at most \(C(R+1)^{1-p}/|\sin(k_1/2)|\). This verifies LP13 uniformly in m. It does not reorder the full double series arbitrarily. Square partial sums also converge in \(L^2\), so this representative agrees almost everywhere with the density. Uniform convergence on compact sets where \(k_1\ne0\) gives continuity there. Repeating in coordinate 2 supplies continuity on the complement of the origin; the two continuous representatives agree on their overlap. Therefore LR3 extends to every nonzero frequency. This also removes any ambiguity when evaluating the densities at particular scaled frequencies \(aq\).

For \(r=|k|\le1\), choose \(|k_j|\ge r/\sqrt2\) and \(R=\lceil1/r\rceil\). On the Brillouin square, \(|\sin(k_j/2)|\ge |k_j|/\pi\). The central sum has absolute bound \(C(R+1)^{2-p}\), and the tail has bound \(C(R+1)^{1-p}/r\). Both are at most \(Cr^{p-2}\). For \(r>1\), use \(R=1\); the finite torus diameter absorbs the constant. This proves the direct global estimate
\[
|\gamma_m(k)|\le C|k|^{p-2}\qquad(k\ne0),
\tag{LR5}
\]
uniformly in m. It is a consequence of (P) and actual coordinate monotonicity, independent of (R).

## 3. Uniform scaled densities, including zero height

For a compact frequency set \(K\subset\mathbb R^2\setminus\{0\}\) and finite \(T\), the claimed convergence is uniform in \(q\in K\) and all integer heights \(m\ge0\) with \(am\le T\). This includes heights tending to zero and m equal to zero.

Fix a transverse physical square of radius L and remove a transverse ball of radius \(\rho\). On the remaining compact region, (R) applies uniformly to all \((am,az)\), and the continuum kernel is uniformly continuous, so the scaled sums converge uniformly to the corresponding integrals. The discarded lattice ball satisfies
\[
c^2a^{2-p}\sum_{|az|_\infty\le\rho}G(m,z)
\le C(a+\rho)^{2-p}.
\tag{LR6}
\]
It includes the single coincident spin. The continuum ball has bound \(C\rho^{2-p}\). These follow by dropping the normal height and using \(p<2\).

Taking \(R=\lfloor L/a\rfloor\) in LP13 gives the scaled tail
\[
c^2a^{2-p}\frac{C(R+1)^{1-p}}{|\sin(aq_j/2)|}
\le C|q_j|^{-1}L^{1-p}.
\tag{LR7}
\]
At least one coordinate of each \(q\in K\) is bounded away from zero, with a uniform lower bound obtainable by a two-set cover. One integration by parts in that continuum coordinate and absolute integration in the other gives the same tail for the continuum kernel. The square cutoffs converge as tempered distributions as well, so their continuous off-origin limit is the tempered Fourier transform. Taking first a to zero, then \(\rho\) to zero, then L to infinity proves LP15. No absolute integrability of the original two-dimensional kernel at infinity has been used.

The heat representation is
\[
Q(q,t)=\frac{\pi}{\Gamma(p/2)}
\int_0^\infty u^{p/2-2}e^{-ut^2-|q|^2/(4u)}\,du,
\]
and at zero height the substitution \(v=|q|^2/(4u)\) gives
\[
Q(q,0)=\frac{2^{2-p}\pi\Gamma(1-p/2)}{\Gamma(p/2)}|q|^{p-2}>0.
\tag{LR8}
\]
Thus \(0<Q(q,t)\le Q(q,0)\). The denominator is bounded below on every fixed compact frequency annulus. This suffices for convergence of ratios there. A uniform lower bound on the rescaled density at all frequencies is neither available from this step nor needed later.

## 4. The complete finite-box inverse and graph core

Fix a before changing the outer box. The covariance vector
\[
b_N(z)=E_N[X_a\sigma_{(0,z)}]\,\mathbf1_{B_N}(z)
\]
is bounded in absolute value by a fixed finite sum of translates of the \(\ell^2\) kernels \(g_m\), with absolute values on the signed bulk coefficients. Local free-volume convergence therefore gives \(b_N\to b\) strongly in \(\ell^2\). No uniform estimate in a is needed at this stage.

Extend the finite plane covariance \(C_N\) by \(c_\beta I\) outside \(B_N\), with zero off-block entries. In Fourier variables define \(C_\infty\) to be multiplication by \(\gamma_0\), with its maximal operator domain. Both satisfy the lower bound \(c_\beta I\). \(C_\infty\) can be unbounded; the proof does not treat convolution by the nonsummable covariance as a bounded \(\ell^2\) operator.

For a finite coefficient vector v, local moment convergence and the \(\ell^2\) majorant \(\sum_y|v_y|G(0,z-y)\) prove \(C_Nv\to C_\infty v\) in \(\ell^2\). Once its support lies in the box, \(C_Nv=0\) outside the box, so that extension causes no additional term. Finite vectors lie in the domain of \(C_\infty\), since their Fourier transforms are bounded and \(\gamma_0\in L^2\).

The graph norm of \(C_\infty\) is the norm in
\[
L^2\left((1+\gamma_0^2)\frac{dk}{(2\pi)^2}\right).
\]
The measure is finite. Continuous functions are dense in its \(L^2\) space, and trigonometric polynomials approximate them uniformly. Finite vectors are consequently a graph core.

Now \(g=C_\infty^{-1}b\) belongs to the domain, because the inverse is bounded and \(C_\infty g=b\). Choose finite graph-core approximants \(g_j\) with \(g_j\to g\) and \(C_\infty g_j\to b\). The essential inequality is
\[
\|C_N^{-1}b_N-g\|_2
\le c_\beta^{-1}\|b_N-C_Ng_j\|_2+\|g_j-g\|_2.
\tag{LR9}
\]
At fixed j the first norm has the required limit as N tends to infinity. Then j tends to infinity. This proves strong deterministic coefficient convergence and
\[
Q_{a,N}=\langle b_N,C_N^{-1}b_N\rangle
\longrightarrow \langle b,C_\infty^{-1}b\rangle.
\tag{LR10}
\]
This argument covers coefficients using the complete finite plane, including signed coefficients with growing support. It does not assert random-variable \(L^2\) convergence across different finite-volume Gibbs spaces, and it does not exchange outer volume with the mesh limit.

## 5. Identification of the spectral projection and every power of a

The closed infinite-plane spin span is isometric to the completion of trigonometric polynomials in \(L^2(\gamma_0\,dk/(2\pi)^2)\). That finite measure has the required polynomial density. The bulk covariance transform is
\[
\widehat b(k)=\sum_m\widehat w_{a,m}(k)\gamma_m(k),
\qquad w_{a,m}(z)=ca^{3-\Delta}f(am,az).
\]
The spectral coefficient \(\lambda_a=\widehat b/\gamma_0\) has finite weighted norm, since \(\gamma_0\ge c_\beta\) and \(\widehat b\in L^2\). Its inner product with every finite plane test equals the bulk-test covariance, so it is the genuine projection onto the closed spin span. Its norm equals LR10.

Poisson summation yields
\[
\widehat w_{a,m}(k)=ca^{1-\Delta}
\sum_{\ell\in\mathbb Z^2}
\widehat f_{am}((k+2\pi\ell)/a).
\tag{LR11}
\]
The nonzero aliases have \(|k+2\pi\ell|\ge c|\ell|\) on the chosen Brillouin square. A Schwartz estimate of order \(B>J+2\) bounds their sum by \(C_Ba^B\). The zero alias has the usual \((1+|k|/a)^{-J}\) bound. Summing the \(O(a^{-1})\) normal layers gives
\[
\sum_m|\widehat w_{a,m}(k)|
\le C_{f,J}a^{-\Delta}(1+|k|/a)^{-J}.
\tag{LR12}
\]
The bound is uniform over the fixed smooth family of transverse slices; the positivity of f is not required.

Define \(H_a(q)=a^\Delta\lambda_a(aq)/c\), extended by zero outside the expanding Brillouin square, and
\[
D_a(q)=c^2a^{2-p}\gamma_0(aq)\mathbf1_{K_a}(q).
\]
LR3, LR5 and LR12 give
\[
|H_a(q)|\le C_J(1+|q|)^{-J},\qquad
0\le D_a(q)\le C|q|^{p-2}.
\tag{LR13}
\]
On each compact set away from zero, the uniform density limit and its positive limiting denominator show
\[
H_a(q)
=a\sum_m\sum_\ell\widehat f_{am}(q+2\pi\ell/a)
\frac{\gamma_m(aq)}{\gamma_0(aq)}
\longrightarrow
\int_0^\infty\widehat f_t(q)\frac{Q(q,t)}{Q(q,0)}\,dt=H_f(q).
\tag{LR14}
\]
The aliases vanish uniformly there, and the remaining normal sum is a Riemann sum. Also \(D_a\to Q(q,0)\).

The change of variables \(k=aq\) in the exact spectral norm has the factor
\[
|\lambda_a(aq)|^2a^2\gamma_0(aq)
=|H_a(q)|^2\,c^2a^{2-2\Delta}\gamma_0(aq)
=|H_a(q)|^2D_a(q).
\tag{LR15}
\]
Thus no normalization power is lost. For \(2J>p\), its majorant
\[
C|q|^{p-2}(1+|q|)^{-2J}
\]
is integrable in dimension two, both at zero and infinity. This gives the first LP6 limit by dominated convergence. In particular the proof controls low frequencies, high frequencies and aliases together. It never divides a small-frequency error by a globally small rescaled density.

## 6. Smooth tests and the fixed dense family

The corresponding rescaled plane-test coefficient is
\[
H_{a,h}(q)=\sum_{\ell\in\mathbb Z^2}\widehat h(q+2\pi\ell/a).
\]
It converges to \(\widehat h(q)\) and has the same rapid bound as \(H_a\). In a sufficiently large finite box,
\[
E_N|L_{a,N}-T_a(h)|^2
=Q_{a,N}-2E_N[X_aT_a(h)]+E_N[T_a(h)^2].
\tag{LR16}
\]
The last two terms have direct fixed-a outer-volume limits; LR10 supplies the first. Their sum is the infinite-state spectral distance. LR13 then gives the same dominated-convergence proof for the second LP6 assertion.

To check the density assertion, first truncate an arbitrary element of the weighted continuum space away from zero and infinity in frequency. On the remaining annulus the weight is bounded above and below, so approximate by smooth compactly supported frequency functions. Their inverse Fourier transforms are Schwartz. Multiplying them by spatial smooth cutoffs tending to one gives convergence in the Schwartz topology and hence, after Fourier transformation, in the weighted norm. The resulting spatial tests are compactly supported and smooth. Conjugate symmetrization preserves the real sector. Separability allows a fixed countable linearly independent family with dense span.

Its finite Gram matrices are positive definite because \(Q(q,0)>0\) almost everywhere and Fourier transformation is injective. The coefficients of the continuum projection of \(H_f\) onto the first J tests therefore exist and are deterministic; they depend on J and f, but not on a or N. Applying LP6 at each fixed J and then taking J to infinity proves LP7. No uniform bound on these coefficients in J and no diagonal choice \(J=J(a)\) is required.

## 7. Actual nonlinear energy and strictness

The finite complete plane separates the two half-box nearest-neighbor graphs. Conditional independence and reflection give
\[
E_N[M_{a,N}^2]=E_N[X_aX_a^-].
\]
The residual \(X_a-M_{a,N}\) is orthogonal to every plane observable. The linear projection of \(M_{a,N}\) is therefore \(L_{a,N}\), and
\[
E_N|M_{a,N}-L_{a,N}|^2
=E_N[X_aX_a^-]-Q_{a,N}.
\tag{LR17}
\]
This is an identity in each actual finite free Ising box. At fixed a its first term has a direct local outer-volume limit; its mesh limit is \(V_f\) by (R), since the reflected bulk supports remain separated. LR10 and LP6 handle the second term. This proves LP8 and also LP33 by adding the orthogonal linear distance. No continuum conditional independence or convergence of an infinite-plane conditional expectation has been assumed.

The strictness calculation is correctly imported as an existing Riesz regression mechanism and reproduced in the manuscript. With \(\alpha=(3-p)/2\in(1/2,1)\), the three-dimensional Fourier transform is \(A_p(|q|^2+k^2)^{-\alpha}\), where
\[
A_p=\frac{2^{3-p}\pi^{3/2}\Gamma((3-p)/2)}{\Gamma(p/2)}.
\]
Use the Stieltjes formula for \(x^{-\alpha}\), then the normal inverse transform of \((k^2+\lambda^2)^{-1}\). The substitution \(s=\lambda^2-|q|^2\), with \(ds=2\lambda\,d\lambda\), cancels the inverse-transform factor \(1/(2\lambda)\). This gives exactly
\[
Q(q,t)=A_p\frac{\sin(\pi\alpha)}{\pi}
\int_{|q|}^\infty(\lambda^2-|q|^2)^{-\alpha}e^{-\lambda|t|}\,d\lambda.
\tag{LR18}
\]
For \(q\ne0\) the integral at t equal to zero is finite: \(\alpha<1\) controls the lower endpoint and \(2\alpha>1\) controls infinity. It defines a nondegenerate normalized probability law \(\pi_q\).

For \(f(t,z)=\rho(t)\psi(z)\) with the stated nonzero \(\rho\ge0\), its Laplace transform \(r_\rho(\lambda)\) is strictly decreasing, since \(\rho\) is supported at positive times. Fourier transforming the tangential convolution for \(V_f\) gives its integrand \(|\widehat\psi|^2Q(q,0)E_{\pi_q}r_\rho^2\), while the regression norm has the same prefactor times \((E_{\pi_q}r_\rho)^2\). Hence
\[
d_f=\int |\widehat\psi(q)|^2Q(q,0)
\operatorname{Var}_{\pi_q}(r_\rho)\frac{dq}{(2\pi)^2}>0.
\tag{LR19}
\]
The variance is strictly positive at every nonzero q, and the Fourier transform of a nonzero \(\psi\) is nonzero on a set of positive measure. Integrability follows from the same Schwartz and Riesz weight bounds. This proves positivity using covariance geometry, without a Gaussian-law assumption.

## 8. New complete-integral consequence LP36–LP39

For every fixed finite a and N, the optimal linear coefficients are deterministic, even though they depend on both scales. The normal equations give
\[
E_NR_{a,N}=0,\qquad
\operatorname{Cov}_{N,0}(R_{a,N},\sigma_{(0,z)})=0
\quad(z\in B_N),\qquad R_{a,N}=X_a-L_{a,N}.
\tag{LR20}
\]
No coefficient sign restriction is needed.

The independently checked GF5 finite observation identity applies to any fixed finite real observable, so it applies to \(R_{a,N}\) separately in each box. The posterior of the planted experiment \(Y_z(s)=s\sigma_z+W_z(s)\) is the same Ising graph with plane fields \(Y(s)\), because the likelihood's quadratic term is constant on the spin cube. The bounded conditional-mean martingale has stochastic integrands equal to the full signed covariances with the plane spins. Its terminal conditional mean is
\[
E_N[R_{a,N}\mid\sigma_{B_N}]=M_{a,N}-L_{a,N}.
\]
Its initial mean vanishes by LR20. The finite \(L^2\) isometry therefore gives exactly LP37. The growing support and coefficients do not invalidate a finite-box identity.

Now use LR17–LR19 after this finite identity has been established. The complete response integral has the outer-volume limit and then the same mesh limit \(d_f>0\). There is no exchange of either limit with the time integral, and no use of the fixed-coefficient logarithmic time cutoff. The proof does not locate the positive energy in a common bounded time interval.

For every sufficiently fine mesh in the specified sequence, and all sufficiently large boxes depending on that mesh, the complete integral is positive. Since its integrand is nonnegative, it is positive on a set of times of positive Lebesgue measure. The proposed envelope LP39 would instead make it zero almost everywhere, because all zero-field signed responses in LR20 vanish and its multiplier is finite almost everywhere. This is a contradiction even if that finite multiplier depends on the particular residual. Thus the stated class of zero-field signed-response-only comparisons is excluded for these actual finite boxes, conditional on LP1. This does not exclude an estimate containing further nonzero information from the random-field or nonlinear response.

## 9. Source verification, attribution and remaining gap

The principal new step is convergence of the complete finite-box linear optimization, followed by the identification of its actual nonlinear remainder. The continuum Riesz regression and strict positive deficit are existing source results; rewriting their parameter as \(p=2\Delta\) does not make them new. The primary coordinate reflection inequality is also an existing input. The direct Fourier majorant, graph-core implementation and their use in the full finite-box regression are established in the proof above.

For source verification, the exact peer files were retrieved read-only at commit 9f0089967dab0e1733ec51a17cf1e34c670af859. Their blobs agree with the manuscript's pinned f245ef4 source blobs:

| Source | Verified content | Scope used here |
|---|---|---|
| Peer 3.3.5, work/plane-trace.md | Blob 85c4847484ba2473271f08ded4e16c8fd7ce9fbd; SHA256 cff4c8e976e90f1eae5aaf528b5c28fd5fd96b1879c9ca985756b81221f148b3 | Full file read in the preceding source audit. The present theorem does not need its trace-existence or higher-moment claims as an assumption. |
| Peer 3.3.5, work/boundary-prediction.md | Blob 83648130cb290d07c22ba90cded99f082abe0875; SHA256 5b2ce586f0c9d37708a05cecb52177939596cb85f6a632c58c6e2d8a685bc7de | Full file read; finite reflection projection, Riesz spectral regression and strict deficit independently reconstructed at the steps used. |
| Own work/markov-gaussian-observation.md | SHA256 81dc0bd2d0de9897042d439872321694ed51c01cd61bf9cac62fa47a8ea7c090; blob be79080b5aa80c42cdb35a0bc9a92ea74087428b | The finite Bayes, innovations, terminal conditional mean and mean-square identity were independently rederived, including for arbitrary finite observables. No tail estimate for a fixed smooth coefficient family is used for LP36–LP39. |
| Aizenman–Duminil-Copin, arXiv:1912.07973v4 | Primary §5.1, equation (5.2), directly read | Coordinate vertex and mid-edge reflection geometry, yielding LR1. No subcritical-only Fourier statement is imported. |

The exact peer files are available in /workspace/scratch/321656ef29d0/audit-old/9f-linear-peer/. The copied files initially used by the author differ from those exact remote bytes only by an additional final blank line; the proofs agree. The present review does not newly certify every unused external high-moment dependency of those papers or peer notes.

The actual remaining conditional mean has positive energy orthogonal to every microscopic linear plane spin. LP7 removes a linear high-frequency escape in the specified ordered limits, but says nothing that makes this nonlinear part vanish. A macroscopic nonlinear approximation must capture that part. Under a hypothetical jointly Gaussian continuum law, polynomial prediction of a jointly Gaussian bulk variable from a Gaussian trace supplies no gain over linear regression; a contradiction would still require an actual strong nonlinear approximation theorem connecting the lattice conditional mean to those trace observations. That missing theorem is not provided by LP1–LP39, by plane-contact counts, or by the positivity of the observation integral.

The author manuscript was not edited. At the end of this audit its formal frozen SHA256 remained c75fb71f4946c257384f6c3c776b93c54cacfc96fe99f94472f9b983a989af40. No separate observation-time cutoff addendum is an input to this review.
