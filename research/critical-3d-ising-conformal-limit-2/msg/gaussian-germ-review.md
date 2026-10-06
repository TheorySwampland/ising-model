# Review of Gaussian slab information

Date: 2026-10-06. This independently reviews [the Gaussian locality note](gaussian-locality-transfer.md), including the completed sigma-field assertion, homogeneous-space construction, fractional-energy comparison, observation limit, and conditional volume application. The root entry and input instructions were read. Older units were consulted read only; no commit or numerical substitute for proof was used.

## Verdict

The Gaussian statements pass review for \(c_0>0\) and \(1<p<2\).

* The completed germ of full open slabs equals the completed plane-trace sigma-field.
* A strictly positive reflected trace residual persists for every sufficiently thin fixed full slab.
* For nonnegative nonzero sources on opposite sides, a stronger positive residual bound holds uniformly over all slabs separated from the sources, bounded patches inside them, and finite strengths of the complete local white-noise record. Exact noiseless patch observations satisfy the same bound.

Three requested corrections are incorporated: the normal Fourier factor in equation (8), an explicit nondegeneracy condition \(c_0>0\), and a squared-error proof of the observation limit (20) without assuming nested records as strength changes.

The full-range volume application passes its dependency check against [bulk Hessian control](bulk-hessian-control.md), equations (8)–(9), for every \(1/2<\Delta<1\), including \(\Delta=3/4\). The detailed new bulk proof has its own [independent review](bulk-hessian-review.md); this review checks its mapping to the slab experiment rather than duplicating that audit. No result here supplies microscopic Ising screening, transfers lattice conditional independence to the limiting field, or proves Gaussian exclusion.

## Homogeneous realization

Put \(\rho=(3-p)/2\in(1/2,1)\). The covariance index space is the completion of \(C_c^\infty(\mathbb R^3)\) in

\[
 \|f\|_{\mathscr H}^2
 =A\int|\widehat f(\xi)|^2|\xi|^{-2\rho}\,d\xi,
 \qquad A>0.
\]

It is the full weighted Fourier \(L^2\) space. Smooth Fourier functions compactly supported away from zero are dense. Their inverse transforms are Schwartz functions, and expanding physical cutoffs converge in the Schwartz topology and hence in this weighted norm because \(2\rho<3\).

Cauchy–Schwarz against the dual weight gives a continuous injective embedding into \(\mathcal S'\). Thus distributional support survives covariance-norm limits. No polynomial quotient or additional distribution concentrated at zero Fourier frequency is present.

The energy space is the canonical homogeneous space \(\dot H^\rho(\mathbb R^3)\subset L^{6/(3-2\rho)}\), with norm

\[
 \mathcal E(u,u)=A^{-1}\int|\xi|^{2\rho}|\widehat u(\xi)|^2\,d\xi.
\]

Its elements are functions; vanishing on an observation region has an almost-everywhere meaning. Restriction to a bounded set is bounded into \(L^2\), and smooth compact sources are bounded energy functionals. All weak source equations in the note are therefore well posed on their indicated closed subspaces.

## Plane support

Every element of the covariance-norm closure of tests in \(|t|<\epsilon\) is supported in the closed slab. The intersection over positive \(\epsilon\) is consequently supported on the plane. This needs no characterization of an individual slab closure.

A tempered distribution supported on the plane has a finite global representation

\[
 u=\sum_{j=0}^m\delta_0^{(j)}\otimes h_j.
\]

Temperedness provides a finite distribution order; a normal Taylor expansion through that order, with a fixed normal cutoff, expresses its action through finitely many normal jets, whose coefficients are tempered tangential distributions.

The Fourier transform is polynomial in the normal frequency. Extracting its coefficients with a smooth dual family supported in normal frequencies \([1,2]\) shows that every coefficient is locally \(L^2\) in tangential frequency: the covariance weight is bounded below on that interval and every compact tangential set, including sets containing zero. For almost every tangential frequency, normal integrability then requires a nonzero degree \(j\) to satisfy

\[
 2j-2\rho<-1.
\]

Only \(j=0\) survives. With unitary Fourier transforms,

\[
 \widehat{\delta_0\otimes h}(\tau,k)
 =(2\pi)^{-1/2}\widehat h(k),
\]

so the corrected exact norm is

\[
 \|\delta_0\otimes h\|_{\mathscr H}^2
 =\frac{A}{2\pi}
 \left(\int_{\mathbb R}(1+s^2)^{-\rho}\,ds\right)
 \int_{\mathbb R^2}|\widehat h(k)|^2|k|^{1-2\rho}\,dk.
\]

The singular normal integral at the single point \(k=0\) creates no extra mode: the Fourier transform is a function and the tangential weight is locally integrable.

Conversely, compact smooth tangential functions are dense in this trace norm by Fourier cutoff, inverse Schwartz transform, and physical cutoff. Normal mollification converges to the delta in the bulk norm by dominated convergence. Its sufficiently narrow members lie in every fixed slab. This proves the claimed first-chaos intersection.

The trace parameter agrees with [Lodhia–Sheffield–Sun–Watson, Theorem 7.1](https://arxiv.org/pdf/1407.5598), checked as an external consistency check. The support and density argument supplies the required germ identification.

## Sigma-field intersection

Widths \(1/n\) form a countable cofinal family. Their decreasing first-chaos projections converge strongly to the trace projection. On the \(m\)-th Gaussian chaos, conditional expectation is the corresponding symmetric tensor power. Strong convergence on finite tensors, density, and the contraction bound give strong convergence on the whole Gaussian \(L^2\) space. Reverse martingale convergence identifies the same limit with conditional expectation onto the intersection of completed slab sigma-fields. Equality of these conditional-expectation projections gives equality of the completed sigma-fields modulo null sets.

For two fixed source indices, the residual is

\[
 r_\epsilon=\langle f,g\rangle_{\mathscr H}
 -\langle P_\epsilon f,P_\epsilon g\rangle_{\mathscr H}.
\]

Strong projection convergence gives \(r_\epsilon\to r_T\) for all widths tending to zero. Thus a positive trace residual stays positive for every sufficiently small width; cross-covariance monotonicity is unnecessary.

The inherited trace strictness was also reconstructed. At a nonzero tangential frequency, the normal covariance is a nondegenerate positive mixture of \(e^{-r|t|}\). After trace conditioning, a reflected product smear leaves the variance, under this mixture, of \(\int\eta(t)e^{-rt}\,dt\). This function is strictly decreasing when \(\eta\ge0\) is nonzero and compactly supported in \((0,\infty)\) at positive distance from zero. Its variance is positive, and integration against \(|\widehat g|^2\) preserves strictness for every nonzero real tangential test. The tangential zero-frequency singularity is integrable.

## Local observation and precision

The isometry \(A(-\Delta)^{-\rho}\) maps the orthogonal complement of observed indices in an open set \(O\) exactly to energy functions vanishing almost everywhere on \(O\). Hence the hard conditional covariance is the variational inverse on that closed subspace, also for an unbounded full slab.

For a bounded nonnegative potential \(V\) with bounded support, the complete local record is

\[
 Y(h)=\Phi(\sqrt Vh)+W(h),\qquad h\in L^2.
\]

The Gaussian prediction error for \(\Phi(f)\) minimizes

\[
 \|f-\sqrt Vh\|_{\mathscr H}^2+\|h\|_2^2.
\]

Its normal equation gives \(h=\sqrt Vu\), with \(u=A(-\Delta)^{-\rho}(f-\sqrt Vh)\). Therefore \(u\) solves the precision equation with form \(\mathcal E+\int Vuv\), and the minimum is \(\int fu\). Polarization gives the conditional cross covariance.

In particular \(V=\alpha\mathbf1_{S_{\epsilon,R}}\) is exactly the stated complete local white-noise experiment. Arbitrary selected probes or correlated noise need not give multiplication by a nonnegative potential and are outside this argument.

## Comparison and strict lower bound

For \(0<\rho<1\), the fractional energy has the positive jump-kernel representation in the note. Positive and negative part contractions preserve the homogeneous space and support constraints. A negative-part test proves nonnegativity of all inverses of nonnegative sources.

Choose separated bounded balls \(D_+,D_-\) in the strictly positive source regions, outside every allowed slab. Let \(u_D\) solve the negative-side source equation with zero exterior on their union. For the noisy inverse \(u_V\), the function \(w=(u_D-u_V)_+\) vanishes outside the balls, and \(Vw=0\). Subtracting the two weak equations gives

\[
 0=\mathcal E(u_D-u_V,w)\ge\mathcal E(w,w).
\]

Thus \(u_V\ge u_D\). The same test works for hard observation on any disjoint open set, including the whole slab. Pairing with the nonnegative opposite source preserves this inequality. This is an order property of the particular fractional form, not generic covariance monotonicity.

On the balls the restricted precision is

\[
 \begin{pmatrix}A_+&-J\\-J^*&A_-\end{pmatrix},
 \qquad
 J(x,y)=\kappa_\rho|x-y|^{-3-2\rho}>0.
\]

Smooth separating cutoffs justify the component restrictions. Writing \(u_D=u_++u_-\), one has \(A_+u_+=Ju_-\). The component \(u_-\) is nonnegative and nonzero: otherwise both components vanish, contradicting the nonzero source functional. With \(v_+=A_+^{-1}(f_+|_{D_+})\ge0\), nonzero, self-adjointness yields

\[
 \int f_+u_D=\langle v_+,Ju_-\rangle>0.
\]

Local \(L^2\), bounded balls, and positive separation give finiteness. Strict positivity follows from the nonzero nonnegative factors and the everywhere positive cross kernel. The same balls supply one lower bound for every allowed width, patch, and strength. At the local GFF endpoint the cross jump block vanishes, consistently with loss of this strict conclusion.

## Volume application and native limitation

The full-range application uses [bulk Hessian control](bulk-hessian-control.md), equations (8)–(9), with its detailed geometric and source-transfer proof delegated to [its independent review](bulk-hessian-review.md). Its hypotheses map to the slab problem as follows.

* The observed patch is a fixed bounded rectangular region, and every lattice observation is native and diagonal, with all hidden spins retained. Its signal coefficient in an \(L^2\)-normalized cell basis is exactly \(\sqrt\alpha\,c a^{3/2-\Delta}\sigma_i\).
* The hypothetical Gaussian pure-power branch supplies the physical covariance envelope \(k_a(x,y)\le C(|x-y|+a)^{-p}\), \(p=2\Delta\in(1,2)\), through the stated native covariance argument. It supplies Gaussian moments of a smooth positive envelope dominating the fixed patch and auxiliary source regions at every fixed order.
* The source supports lie outside the full slab. Fixed bounded auxiliary regions containing them can therefore be chosen disjoint from the observed patch. The auxiliary-record construction retains the exact sources \(c a^{3-\Delta}\sum_x f_\pm(ax)\sigma_x\).
* The theorem gives \(L^2\) convergence of each complete-record conditional mean to its optimal linear predictor at each fixed patch and strength. Native off-diagonal covariance convergence and Schur's diagonal-strip bound \(O(\epsilon^{3-p})\) identify the limiting covariance operator and source cross kernels. Positive resolvent continuity then identifies the linear cross term as \(\alpha\langle u_+,(I+\alpha K_V)^{-1}u_-\rangle\).

These facts give precisely the averaged conditional cross covariance appearing in the Gaussian slab calculation, throughout \(1/2<\Delta<1\). Hilbert–Schmidt covariance convergence is not required, and \(\Delta=3/4\) is included. The conclusion concerns the averaged conditional covariance; no convergence norm for the random conditional covariance is inferred. Every mesh limit is still at a fixed bounded patch and fixed finite strength.

The revised Gaussian iterated limits are valid. At fixed strength, increasing patches yields nested records. At increasing strength, a compact field test is approximated by its record divided by the square root of the strength. Full-slab source predictors are approximable by compact tests; best squared-error prediction therefore gives convergence of the actual posterior means in both stated iterated orders. No bounded covariance operator on the infinite slab, or nested sigma-fields as strength changes, is needed.

Conditional total covariance in a finite free box gives the native cross-error identity because the complete microscopic slab separates the source regions. Reflection need not make the two slab conditional means equal. The missing step is uniform approximation of both microscopic conditional means in the order required after the lattice limit. The Gaussian lower bound makes that missing estimate consequential; it does not prove it.
