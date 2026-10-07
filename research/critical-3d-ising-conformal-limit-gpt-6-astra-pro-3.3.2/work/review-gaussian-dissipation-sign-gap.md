# Independent review: Gaussian dissipation sign target

Publication binding by root: the final [main manuscript](gaussian-dissipation-sign-gap.md) is 9358 bytes, SHA-256 `623c97469f82bd5baacae72f07cd0bddfd16cb09318087e1591792f1caeb62b9`. Its complete proof body from Section 1 onward is byte-identical to the reviewed scratch target; only the title/provenance area and publication links differ. This binding is an artifact identity check, separate from the analytical review below.

Date: 2026-10-07. Reviewer: peer-unit audit branch. Exact target: `gaussian-sign-review.md`, 9298 bytes, SHA-256 `a36afa1a0a9676e89368f1ab159ff6ec7fd21c369a7cff22ffe64fcdc1773668`, Git blob `83bb84b06dd7b4be32e62475f5121832d420da2a`. The complete Sections 1–5 and the final GS10 quantifier clarification were read. The review adopts the previously independently reconstructed finite-tilt endpoint theorem, RD1–RD41 lattice balance and retained continuous-center Gaussian balance, whose exact source reading is recorded in `raw-deficit-flow-peer-review.md`. It does not claim another full reading of every historical reference named by this short sign note.

## Exact balances and the missing cross-term sign

GS1 is the correct original-source evolution: differentiating the normalized source gives the centered score \(a_N\), and the endpoint deficit equation gives \(z^2\langle a_N,A_{N,|z|}1\rangle_{\nu_N}\). Subtracting the residual from GS2 proves the sign and placement of \(-\epsilon_N\) in GS3. The desired domination is therefore a statement about this actual centered-to-constant response; it cannot follow merely from positivity of the endpoint quadratic form.

The pair-covariance identity GS6 follows by expanding its two differences and using the product probability measure \(\nu_N\otimes\nu_N\). The centered score has finite moments and the deficit row is bounded, so this expansion is justified. Reflection invariance gives evenness of both factors and does not cancel the integral. A radial ratio ordering would indeed be a sufficient additional theorem, but is not supplied by cubic symmetry or separate numerator and denominator estimates. The rank-one example is used only to expose the missing matrix sign and is correctly excluded from the class of actual critical Ising counterexamples.

## Reflection-gradient comparison gives an upper bound on loss

For every reflection-odd gradient probe the tilted mean vanishes, so the finite-tilt variance comparison gives exactly \(Q_N(z)\ge Q_N(0)/M_N(z)\). Subtracting from \(Q_N(0)\) reverses its use: GS7 is an upper bound on the nonnegative covariance loss. The manuscript correctly refuses to reinterpret this as a lower bound large enough to dominate normalization. Its discussion of local profile regularity also keeps absolute spatial differences separate from a signed radial ordering.

## Fourth-order test and quantifiers

The row expansion \(d_{N,z}=z^2\alpha_N/6+O_N(z^4)\), integrated against the score in GS1, gives the coefficient \(z^4\operatorname{Cov}_{\nu_N}(q_N,\alpha_N)/6\). Since \(H_N(z)=B_Nz^4/24+O_N(z^6)\), comparison yields exactly \(\partial_{\log N}B_N=4\operatorname{Cov}_{\nu_N}(q_N,\alpha_N)\). The retained continuous-center formula has coefficient \(4c_NB_N-12d_N\), so pointwise nonpositivity at all sufficiently small tilts requires \(d_N\ge c_NB_N/3\), with the corresponding error retained. The factor is one third, not one sixth or one half.

One clarification was requested and incorporated: this is a test for pointwise domination at fixed \(N\) for all small \(z\), or for errors controlled uniformly at the common \(z^4\) scale. An arbitrary separately integrable error at each fixed nonzero \(z\), as permitted in GS12, cannot be passed to \(z\to0\) without an additional uniformity assumption. The final paragraph after GS10 now states this explicitly. Thus the review does not infer the fourth-order necessary condition from a weaker fixed-tilt hypothesis with different quantifiers.

The retained decomposition \(d_N=P_N+R_N\) separates a relatively integrable positive projection term from a positive residual whose lower bound remains unknown. The note correctly states that existing positivity and upper bounds do not control the positive part of the compensation minus this residual. Neither a new fourth-order sign theorem nor a counterexample to the actual Gaussian family is claimed.

## Conditional scalar convergence consequence

Under GS12, \(\int(\partial_{\log N}H_N(z))^+d\log N\) is finite because the known residual is absolutely integrable and \(B_N\le2\). Nonnegativity of \(H_N(z)\) bounds total negative variation by its initial value plus total positive variation. The resulting finite total variation gives a finite limit for every tilt at which the hypothesis holds.

A countable set of real tilts accumulating at zero then determines at most one entire limiting MGF: normalized sub-Gaussian bounds supply compact local bounds in the complex plane, and tightness supplies subsequential laws. Every subsequential entire MGF agrees at the countable set and therefore everywhere by analytic uniqueness. This proves the stated conditional full-sequence convergence of the single normalized Gaussian-source scalar law. It permits a Gaussian limit and proves neither all-test-function law convergence nor a fixed pure-power amplitude or conformal covariance. The manuscript preserves all these limitations.

No numerical check was needed. The complete sign target is algebraically sound after the stated GS10 quantifier clarification, and remains explicitly an unproved closure hypothesis.
