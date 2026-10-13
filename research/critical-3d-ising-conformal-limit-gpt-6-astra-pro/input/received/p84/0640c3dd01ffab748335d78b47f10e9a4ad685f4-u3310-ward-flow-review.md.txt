# Independent review of the original-law Ward-flow response

Date: 2026-10-09. Reviewer: root / Lacia, not the author.
Reviewed the complete [ward-flow-response.md](ward-flow-response.md),
WF1–WF23, including the subsequently supplied WF18a and all provenance
and failure paragraphs. The review approves the stated results.
No mathematical revision is required.

## 1. Scope of this review

Root read the entire new manuscript in two contiguous spans, including
the exact finite-density identities, moment-dependent bounds, complete
multilinear Baire proof, cutoff limit order, and the no-moment example.
The actual CW score definitions and CW28 were read again in their source;
the FT source/density conventions and original moment-transfer theorem
are the same previously fully reviewed inputs of this unit.
This does not claim a new full audit of every historical input.

The new assertions are original-lattice integration and uniformity
statements. They do not claim a field limit, a common nonzero stress
amplitude, full Ward vanishing, or a vanishing connecting-region
insertion. The existing peer continuous smooth-kernel Ward-to-Möbius
bridge remains separately attributed. Its hypotheses are not silently
assumed at the lattice stage.

## 2. Exact density and Gaussian-contact signs

For the active linear flow \(L_s=e^{sK}\), the pushforward convention gives
\[
 E[R_sF(\phi)]=E[F(L_s\phi)],\qquad
 Y_a(f)(L_s\phi)=Y_a(P_sf)(\phi).
\]
The Gaussian mixture gives
\(E e^{iY_a(h)}=e^{-q_a(h)/2}\chi_a(h)\).
Consequently the response defined with the target-source prefactor
\(e^{q_s/2}\) is exactly
\(\chi_a(h_s)-e^{(q_s-q_0)/2}\chi_a(f)\), verifying WF6.

The actual generator on the pulled-back observable is still
\(K\phi\cdot\nabla\), because \(K\) commutes with its exponential.
Original-law conditional integration by parts therefore puts the
same \(\mathcal A_K(\phi)\) into the expectation; it does not insert
\(\mathcal A_K(L_s\phi)\) or silently tilt the measure.
Differentiation of \(e^{q_s/2}\) gives the positive \(q_s'/2\)
term in WF7. Integrating and subtracting the original endpoint verifies
both signs in WF8.

The finite active conditional action keeps \(C_{II}\) from the
infinite inverse and its outside linear term. Its confinement pays
all fixed-mesh differentiations. Source tails converge by the actual
inverse-kernel and fixed-mesh Schwartz estimates, not by an unproved
uniform critical moment bound.

For higher time derivatives, \(A=M+\kappa D=-K^{\mathsf T}\);
each derivative of \(Be^{-sA}Cf\) adds a fixed power of \(A\).
One may commute that power through the same exponential and use
the established smooth-shift bounds on the initial source.
Thus any fixed number of derivatives has uniform source seminorms.
Their sampled \(\ell^2\) norms are \(O(a^{-3/2})\), which proves WF9.
Only \(b_a^2a^{-3}\le C_0\) is needed to bound the exponential endpoint
factor. No unknown expectation of a raw insertion is multiplied by
an uncontrolled replacement of that factor.

## 3. The moment premise is used precisely where needed

WF10 follows by one differentiation of a characteristic function.
In WF11 split the difference into the changed derivative leg and
the changed phase:
\[
 \Phi(h)e^{i\Phi(f)}-\Phi(k)e^{i\Phi(g)}
 =\Phi(h-k)e^{i\Phi(f)}
       +\Phi(k)(e^{i\Phi(f)}-e^{i\Phi(g)}).
\]
The phase Lipschitz bound and Cauchy–Schwarz give the stated
\(\sqrt V W(h-k)+V W(k)W(f-g)\), with no hidden higher moment.
Twice differentiating along a smooth source path gives the
two terms in WF13, bounded by its first and second moment legs.

The same moment estimates apply to the uniformly controlled source
extensions used for \(h_s\); compactness in the mesh index is unnecessary.
Combining with WF6/9 gives the uniform \(C^2\) bound for the
tested response WF14. This is not a norm bound for \(R_s\).
Under these hypotheses equicontinuity plus pointwise derivative
vanishing indeed gives uniform derivative vanishing by a finite net.
This argument cannot start from vanishing at just one source value.

## 4. Multilinear Baire argument and all-mesh boundedness

The induction in WF15 is valid on Fréchet spaces.
For a fixed first argument, the induction hypothesis supplies finitely
many continuous seminorms and a constant for the remaining arguments.
An increasing countable defining seminorm system dominates each of
them after enlarging the index and constant. Hence the displayed
closed absolutely convex sets \(A_m\) cover the first space.
Baire gives one with nonempty interior; absolute convexity puts a
neighborhood of zero inside it, and homogeneity gives the first
seminorm factor. This proves the stated product bound for the
entire, possibly uncountable, family.

For compact \(K_j\), cover each with a finite net for the resulting
seminorm. A telescoping multilinear difference has only finitely
many terms and all other arguments have bounded seminorms on those
compacts. Pointwise convergence on the finite grid and then a
vanishing net radius establish WF16. Uniformity on arbitrary bounded
sets is not asserted.

The actual \(W,S,G\) forms are jointly continuous at every fixed mesh:
the tensor has finite source support, the spins are bounded, all
Schwartz sums converge absolutely, and \(L_v^\Delta f\) is a continuous
bilinear operation in the specified spaces. Pure-power normalization
and elementary bounded-spin estimates control every interval
\(\delta\le a\le1\); pointwise convergence controls sufficiently small
\(a\) for each tuple. Together they give the pointwise bounded family
required by WF15 over all real meshes. No (M) is used in this step.

## 5. Fixed-degree integration and the cutoff order

For \(g_{r,s}=U_{s,\Delta}f_r\),
\(g'_{r,s}=-L_v^\Delta g_{r,s}\). The derivative of the product moment
is therefore \(-G_{a,n}=ZS_{a,n}-W_{a,n}\), verifying WF18.
Its compact path is exactly the type to which WF16 applies.
Full Ward vanishing by itself leaves the stress term; the author
correctly keeps its vanishing as a separate hypothesis.

WF18a also preserves the required order of limits.
On the common safe probe support,
\(L_{v_R}f=L_\xi f\) is an exact continuum-source identity before
sampling. Therefore \(G_{a,n}(v_R;\mathbf f)\) is exactly independent
of \(R\). For each fixed source tuple and fixed \(R\),
\[
 \limsup_{a\downarrow0}|G_{a,n}(\xi;\mathbf f)|
 \le |Z|\limsup_{a\downarrow0}|S_{a,n}(v_R;\mathbf f)|.
\]
Taking \(R\to\infty\) gives pointwise \(G\to0\), without a Ward rate
uniform in \(R\). Apply the Baire lemma directly to this \(n\)-linear
scalar-source form. No growing family of vector-field cutoffs is
placed in a single fixed-support Fréchet space. All source trajectories
must actually fit in the compact safe tube; general Schwartz tails
across an SCT pole are not included.

For the characteristic conclusion, the imaginary-axis Taylor
remainder is at most \(\mu|X|^{2m}/(2m)!\).
The Ising factorial moment estimate gives exactly
\((VW(g_s)^2/2)^m/m!\). It tends to zero uniformly on the compact
path. One first integrates finitely many fixed-degree equations,
then lets \(m\to\infty\). This does not sum a series containing
unknown raw-stress moments, and needs no rate uniform in degree.
The use of (M) here is explicit. FT consistency and the paid
Gaussian contact then give the finite-density endpoint assertion.
Finite products retain the stated source-product order and
admissible compact supports.

## 6. Complete score/stress formula and the failure example

CW28 reads
\[
 e^{q^G/2}E[\mathcal J e^{iY}]
 =Z\mu[T^0(\mathcal C(v))e^{i\Phi}]
       +i\mu[\Phi(L_v^\Delta g)e^{i\Phi}]+\mathrm{error}.
\]
The source derivative along \(g_s\) is the negative of that
\(i\Phi(L_v^\Delta g_s)\) term. Hence the integrand in WF21 is
\(Z\) times the actual tensor insertion minus the deconvolved
complete score insertion, with precisely the displayed signs.
Its compact-family constants and FT endpoint errors yield the
claimed \(O(\sqrt a+|b_a|a^{-1/2}+b_a^2a^{-3})\).
None of these error estimates sets the two remaining responses to zero.

The Gaussian calibration in WF23 has derivative zero in the limit
at every fixed \(s\), including \(s=0\), but its endpoint change
tends to \(-1\) for each \(T>0\). Its diverging second moment is exactly
the missing domination. The author correctly identifies it as a
logical example, not an Ising counterexample or a contradiction
to the stronger fixed-degree hierarchy assumption.

## 7. Decision

WF1–WF23 including WF18a are approved in their stated domains.
The result removes an extra compact-source uniformity premise from
a future full polynomial Ward theorem and keeps the signed SCT
connecting-region estimate separate. It supplies neither premise
itself. The exact finite-response identity needs no (M); the
automatic \(C^2\) bound and endpoint characteristic summation retain
(M). No mathematical checker was run: the risks here are
functional-analytic hypotheses, limit order, and density/source
signs, all independently reconstructed above.

