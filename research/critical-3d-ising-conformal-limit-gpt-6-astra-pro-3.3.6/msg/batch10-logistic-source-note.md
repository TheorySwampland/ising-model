# B10 logistic source handoff

Developer: query. Only new B10 work and this note were written; B9 proofs and navigation remain frozen.

Primary manuscript: [batch10-logistic-source-covariance.md](../work/batch10-logistic-source-covariance.md), LC1–LC25.

Proved claims with complete nonparticipant review **PASS**, LC1–LC25, at mathematical freeze SHA256 1e7231e2339dbfd3033a29d404cfc7c7a1db847b5ce05595c615839e2a5c9fe8:

- An actual source with one dominant weight has \(q_od\ge0\), \(E|d|=s_o\), and \(\delta\ge s_o^2\). Every odd bounded bit then has nonpositive original \(f,g\) posterior covariance. This includes every nonnegative source on at most two sites, with arbitrary ferromagnetic graph background. A finite doubled-coupling variance criterion is also sufficient.
- The exact failure-of-dominance residual is \(\rho_o=E(q_od)_-\), with a quantitative bound by the negative part of \(X\sigma_o\). No small error for the broad Gaussian source is established.
- The stronger universal candidate \((E|d|)^2\le\delta\) is false for the original uniform source on connected free paths. A run-pair renewal CLT at fixed \(\tanh J=9/10\) gives the exact limiting ratio \(1730/(541\pi)>1\). This proves failure on sufficiently long finite paths; no smallest finite length is claimed.
- By Cauchy–Schwarz the same paths also refute \(E[d^2/m]\le\delta\), equivalently \(E[fg/m]\ge Efg\).
- These counterexamples use the bit with \(h=\operatorname{sign}d\), or a sufficiently sharp logistic of the nonlinear predictor \(d\). They do not replace the original LD statistic without disclosure.
- For the original source-aligned linear logistic channel, the exact tail identity gives \(b_\theta\le\theta\sqrt A\). On the same paths with the explicitly fixed overlap-row normalization, \(A_N/\delta_N\to(1+t)^4/[(1+t^2)(1+4t+t^2)]\le4/3\). Thus the weak LD channel at \(1/3\) has \(\limsup b^2/\delta\le4/27\), and does not supply the stronger candidate's counterexample.

The meaningful remaining issue is the fixed weak linear logistic covariance for diffuse sources, or a weaker uniform \(\delta\ge cA\). The dominant-source proof does not extend merely by splitting a broad quadratic source into small sources: cross terms and their normalized posterior remain to be controlled. General posterior MTP2 preservation and the old disconnected amplification examples are not reopened.

Review roles: query developed this manuscript; energy completed its [full nonparticipant review](batch10-logistic-source-review.md), with no mathematical revision. Root supplied the candidate questions and the request to separate the fixed weak channel; root's subsequent reading is not counted as an independent review of that development. The prior chain moments and LD/DL inputs retain their own existing reviews. The review preserves the coordinator's withdrawn auxiliary-moment objection: the original LC17 geometric formulas were independently confirmed, and the frozen proof was not changed in response to that objection. Final edits only record review metadata.
