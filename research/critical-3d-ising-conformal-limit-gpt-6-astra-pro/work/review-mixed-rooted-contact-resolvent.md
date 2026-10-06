# Self-review: mixed rooted contact resolvent

Date: 2026-10-06. Inspected main: `4917f1ac9dfad68cad8026fd87d8695ad9f17660`. This reviews [the proof](mixed-rooted-contact-resolvent.md). It is not an independent-agent review, external referee report or formal certificate.

## Mathematical audit

**Exact observation space.** Components use only the union edges restricted to D. The H-current outside D remains in its law, but outside excursions are not counted as connections. Common-domain switching on D identifies every component-sign Fourier moment with the product of the two corresponding spin moments. The scalar rooted mass is then an actual nonnegative random variable with mean A, not an auxiliary Gaussian quantity.

**Rooted Gaussian calculation.** Independent centered Gaussians have covariances G_D and the restriction of G_H. One integration by parts and a Gaussian quadratic tilt produce the root factor with order QP in the inverse; the determinant may use PQ. The root is included in each marked Wick product. All physical repeated labels are retained. The comparison is coefficientwise, allowing differentiation of the series, rather than differentiating a pointwise expectation inequality. No covariance inverse is needed to state the result when query weights vanish.

**Mixed operator estimate.** For k>=1, a^T(QP)^k b is bounded by lambda^(k-1/2) sqrt((a^TQa)(b^TPb)); the remaining right vector is controlled with P^(1/2)QP^(1/2). The bound lambda<=tr(PQ)=B follows from positive eigenvalues, not entrywise domination implying Loewner order. Determinant coefficients are compared through their logarithms. At t=1/(2sqrt(B)), both differentiated terms have the common constant (4/3)^(3/2), giving the safe bound by 2(A+L_0).

**Root and tail conventions.** Schur complements subtract the covariance columns of the root, whose variance is one. Their trace against the other positive matrix proves the two energy budgets. A=0 implies Z=0 almost surely. For A>0, the logarithms have strictly positive arguments greater than one; the tail threshold leaves at least half the mean below it. The scaling in h is homogeneous. Neither the exact bound nor its closed form is asserted uniformly stronger than the previously proved full-H bound.

**Counterexample meaning.** Integer spin sums on the six-vertex graph give exactly C-AB=4479910355133/249919960205000>0 and 109/100<C/(AB)<11/10. C is a Gaussian majorant coefficient. Its violation of C<=AB does not violate the prior cubic upper bound, does not by itself refute E Z^3<=9AB, and is not a critical cubic-lattice example. The still-open full-H pointwise triangle comparison is kept separate.

**Conditional contact.** The native record fixes S and its internal odd graph. The remaining mixed currents and independent even crossing counts have the actual conditional law recorded by the second unit. A query weight is fixed from that record before exterior sampling. On a nonempty queried exterior component a deterministically selected crossing edge opens independently with probability p_0. This proves the attachment lower bound with no change of the original native source law. The deleted two-point function in A still requires a genuinely new critical estimate.

## Executed verification

The checker uses only the Python standard library under uv run --offline. Eight finite models check 62 complete component-sign Fourier moments, 24 independent Gaussian Wick/resolvent identities, and odd rooted moments through degree seven. The mixed-current oracle sums all integer multiplicities in 79 accepted parity/support states; it is separate from the spin oracle. The graph with only an outside connecting path guards the restriction to D. Zero query weights, zero couplings, isolated roots and same-domain specializations are included. The six-vertex C<=AB violation is rational and does not depend on floating tolerances.

The analytic series, determinant evaluation, exponential tail argument and all-size contact theorem are proved in the note, not certified by finite tests. No independent agent or proof assistant has verified this batch. The full repository consistency checker is not run because the runtime has only a partial source copy and ordinary Git access still fails in DNS. No inventory fallback, instruction-file change, or update of the read-only units is made.

## Original research decision

The boundary/fragment localization questions already have the specified uniform capture proof. The endpoint batch treats one conditional exponent endpoint only. The present all-order mixed-contact formula is a finite improvement directed at native attachment, but it does not close the random deleted-domain response or produce a positive fourth defect. Further resolvent expansions alone would not resolve that original obstruction. Every O1--O5 remains open.

## Concurrent publication scope

The publication base advanced to `f07f62a288540b765f99ea7da088bd83cee9e577`, with four commits confined to the second unit. Its new native-domain potential derivation was inspected, including its final assumptions and quantile statement. The new note supplies an averaged potential estimate under its power/small-defect hypotheses, so the live gap must not be described as the absence of every averaged deleted-domain bound. Converting that potential into native meeting, or proving the desired pointwise mixed triangle comparison, is still unproved. The new result is acknowledged in the proof and source record but is not a dependency of this finite resolvent theorem. Publication preserves its files.
