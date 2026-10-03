# Self-review: boundary prediction and screening

This is a self-review, not independent-agent or proof-assistant certification.

* A deleted graph is sampled freshly; conditional boundary spins come instead from the original full graph. These are distinct probability measures. The screening average retains the actual original boundary-pattern weights.
* DSS applies on the surviving graph with the induced magnetic fields, not to an overlap model. Its conclusion is entrywise; the proof contracts only nonnegative source coefficients. An exact mixed-boundary path gives a negative signed quadratic form for the suppression matrix.
* The source-current geometry is sampled first, independently of the fresh original spin experiment used to define prediction. Conditioning the original current-generating replicas is not silently substituted.
* Linear prediction Q, full prediction P and nonlinear residual N are distinct. The star residual is nonzero. Covariance inversion in Q uses a strictly positive finite spin law; the random trial proof uses only nonnegative coefficients and includes all repeated/diagonal visitation contributions.
* The denominator H_r=2 r^T C_D r-J_r is positive because it bounds V E b from above, with E b>=A/V>0. Its diagonal subtraction is A, giving 2B-1 rather than 2B. No inverse of the overlap matrix is used to optimize a positive-cone trial.
* Prediction on C intersection D is bounded by prediction on the whole deleted component. Both are retained when D is a proper marginal. The zero-visible-source case gives a zero bound, not division by zero.
* The current mean deletion loss equals V delta; delta is D_4/(2V^2). The averaging and prediction-bias formulas retain this normalization. A deterministic one-edge guard does not refute a source-current-averaged inequality.
* The conditional Coulomb constants require the previously constructed source ratio greater than one half and vanishing fourth defect. They are implications, not an identification of the actual critical branch or a non-Gaussianity proof.

The checker uses original spin tables and independently rebuilt boundary-field tables, together with exact current support sums. The cubic cell is tested for every deterministic boundary, not for its current law. Finite counts do not certify a critical screening gap. Other earlier executable suites are not claimed rerun.
