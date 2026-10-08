# Independent review of the trajectory-information/source gap

2026-10-08 UTC. Ising 3.3.5, batch 18. Reviewer: peer_survey_a. This is a complete nonauthor, nonblind review of [trajectory-information-source-gap.md](trajectory-information-source-gap.md). I did not contribute to its entropy, Fisher, filtering, or finite-model derivations. Root assigned the review, and the author supplied a short scope summary with the frozen object before I read the complete manuscript.

**Verdict: PASS for TI1–TI19 with the stated original-law and finite-benchmark qualifications. No mandatory mathematical repair was found.** The positive full-trajectory entropy trace is an actual original-native statement. The source-direction covariance integral is a different quantity. The original edgeless example proves the claimed obstruction to a graph-uniform inference, and does not serve as a critical cubic counterexample.

## 1. Frozen objects and actual reading

The complete author object, its entire 178-LF script and its entire 227-LF captured output were read. I recomputed their byte identities, and independently reconstructed the proofs; I did not merely inspect the summary or the saved PASS label.

| Object | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| Author TI manuscript | 16850 / 256 | `1aad7c6c22bd7e43002181ee8cf00ea44dd5d0e00bd77b54af6e8db2ad0b3875` | `69ead5d5c282a4921c32fe321ce575aa2533852d` |
| Exact finite script | 7235 / 178 | `f0f2dae83ef3d1b87b6bb1cf1cd108803b240f8b5a6d960e329ac7622ae1f642` | `d7ae81865771d20dfc406b7fc6a9eead22717598` |
| Executed author JSON | 6007 / 227 | `b2e7a2ed17aa3241c27392c8a7182806b3cf6200c864f38358db19b358dde639` | `9a9b87752e57535f41e1e573f3d38bb3c2c94824` |

The source checkpoint is `48a729d15f7fff5f7a7746963349c7dfac334e9e`. I retain my complete batch-17 nonauthor review of NPG and its full FNC mathematical source reading. In this review I directly rechecked the FNC covariance-tower, two-filtration, positive-source comparison and fixed-scale passage locations, and NPG's full-half-axis covariance-integral interface. I do not reclassify those selected rereads as a second fresh full reading of all ancestors.

The checked NPG source is 17228 bytes / 332 LF, SHA256 `2b718604b84607be7f15e42f4ffb07e0c3cd3128b43cb69ba18406a1b8cc8b59`, blob `f48833843e8214fbd0ee6ada910561519654b737`. The checked FNC source is 37544 bytes / 442 LF, SHA256 `fc6e2c32cc7e95217ec24e6023d09255a1604f1df6ddd2f57fc3c3f5c55618ff`, blob `96f28d21accfb9f80c24ec058c0ff93ef988c4ec`. Their source law, finite-energy and critical-current construction assumptions remain the explicitly retained inputs, not new theorems of TI or this review.

## 2. The entropy integrand and its factor two

Condition first on the independently drawn native metadata \(U\). With a finite hard pattern \(H=\sigma_S\), let \(p_h=P(H=h\mid\mathcal G_t)\). The innovation coefficient of \(p_h\) is
\[
 p_h\sqrt{q_i}\{E[\sigma_i\mid\mathcal G_t,H=h]-m_i\}.
\]
The second derivative of \(-p\log p\) is \(-1/p\). Itô's quadratic variation therefore has expected drift
\[
 -\frac12 E\sum_{h,i}p_hq_i
 \{E[\sigma_i\mid\mathcal G_t,H=h]-m_i\}^2
 =-\frac12 E\sum_iq_i d_i^2.
 \tag{RTI1}
\]
This verifies TI4 and TI6, including the orientation of mutual information and the coefficient \(1/2\). Bounded spins give the pointwise integrand bound \(\sum_iq_i d_i^2\le4\sum_iq_i\). The author correctly localizes positive finite-mixture probabilities, so no unbounded logarithmic derivative is taken without an integrable drift. The conditional proof can be integrated over \(U\); it does not require finite entropy of the metadata itself.

Independence gives \(I(U;Y_{[0,T]})=0\), and the conditional mutual information chain rule gives
\(I((U,\sigma_S);Y)=I(\sigma_S;Y\mid U)\). This does not identify the spins' information with information about geometry. It also does not resample geometry after an output has been observed.

At fixed \(R\), every original Gaussian rate is strictly positive. Brownian strong law gives recovery of each coordinate through \(Y_i(t)/(t\sqrt{q_i})\). There are only countably many coordinates, so a single probability-one event gives all those recoveries simultaneously. Thus each finite hard pattern is measurable from the full trajectory. Increasing its cutoff gives
\[
 \int_0^\infty E\sum_iq_i d_i(t)^2\,dt
 =2H(\sigma_S\mid U).
 \tag{RTI2}
\]
The equality is in \([0,\infty]\), avoiding any subtraction of two infinite entropies. For every nonempty native set, choose a measurable first site in a fixed enumeration. Conditional on \(U\), that fresh spin is unbiased by the original zero-field spin-flip symmetry and the stipulated independence. Its entropy is \(\log2\), which verifies the lower bound in TI5. No uniform expected native size, mixing rate, or positive macroscopic source response has been inferred.

## 3. Countable observations and the complete hard record

The order of the author's completion is sufficient. For a fixed hard cutoff \(S\cap K_m\), the pattern has a finite alphabet conditional on the known metadata, including a fixed filler convention for sites absent from \(S\). Conditional entropy is bounded by \(|K_m|\log2\). Increasing finite observer sigma-fields gives conditional-expectation convergence for every bounded coordinate and finite hard-pattern probability. The summable bound \(4\sum_iq_i\) at fixed \(R\) permits the coordinate and finite-time integral passage.

Next enlarge the hard cutoff, with the Gaussian record fixed. For each coordinate,
\[
 E\left|E[\sigma_i\mid\mathcal G_t,U,\sigma_{S\cap K_m}]
             -E[\sigma_i\mid\mathcal G_t]\right|^2
\]
is an increasing conditional-projection energy, not an asserted pointwise monotonicity of the posterior difference. It converges to \(Ed_i^2\). Mutual information of the increasing hard sigma-fields increases to the complete-record value. Tonelli/monotone convergence therefore gives the full fixed-time-window identity. Letting time increase and using the finite-cutoff recovery proves RTI2, also if the final entropy is infinite.

These arguments use the already constructed original geometry law. They do not require complete-record total-variation convergence as \(R\) grows, and do not hide a scale limit inside the information identity. At fixed \(R\), the Gaussian source and rates have exactly the summability needed in this proof.

## 4. Fixed-geometry source tilting and the two distinct integrals

For the bounded spin target \(F\), tilting only the spin law by \(e^{sF}/Ee^{sF}\) gives the observed score
\(E[F\mid\mathcal A]-EF\). Orthogonal projection for the nested sigma-fields then yields
\[
 \operatorname{Var}(E[F\mid\mathcal K_t])
 -\operatorname{Var}(E[F\mid\mathcal G_t])
 =E|Z_F(t)|^2.
 \tag{RTI3}
\]
Thus TI9 is the difference of the two observed Fisher informations for one specified parametric experiment. Keeping the geometry law fixed is essential: tilting the original current-source mechanism as well would add a score absent from RTI3. The author explicitly retains this distinction.

In their own filtrations, the two posterior means have martingale integrands \(\sqrt q\,a^F\) and \(\sqrt q\,c^F\). Their limiting values are the same \(F\), whereas the enlarged filtration has the extra initial projection. The isometry gives exactly
\[
 \|c^F\|^2_{L^2(dt\,dP\,q)}=\operatorname{Var}F,
 \qquad
 \|a^F\|^2_{L^2(dt\,dP\,q)}
 =\operatorname{Var}F-J_F(0).
 \tag{RTI4}
\]
This checks TI10. The difference of the two squared norms is \(J_F(0)\). Their squared difference, which is TI7's \(\int\mathcal B_F\), also contains a cross term and is not equal to \(J_F(0)\).

When both processes are instead written in the larger filtration, the smaller innovation gains drift \(\sqrt{q_i}d_i\). Thus
\[
 dZ_F=\sum_i\sqrt{q_i}(a_i^F-c_i^F)d\widetilde B_i
      -\sum_iq_ic_i^Fd_i\,dt.
\]
The sign is minus. Itô gives TI11. To verify that the all-time integration is legitimate for general bounded \(F\), condition on \(U,\mathcal G_t\):
\[
 E[Z_Fd_i\mid U,\mathcal G_t]
   =c_i^F-E[a_i^F\mid U,\mathcal G_t].
 \tag{RTI5}
\]
The metadata independence was needed here to retain the same \(c_i^F\). Cauchy–Schwarz and RTI4 show
\[
 \int_0^\infty|E[Z_F\beta_F]|\,dt
 \le \operatorname{Var}F+
   \sqrt{\operatorname{Var}F(\operatorname{Var}F-J_F(0))}<\infty.
\]
Also \(\int\mathcal B_F\le2\|a^F\|^2+2\|c^F\|^2\le4\operatorname{Var}F\). Since both posterior means converge to \(F\) in \(L^2\), \(J_F(t)\to0\). Integrating TI11 thus gives TI12 with the terminal subtraction **\(-J_F(0)\)**, exactly as written.

For the normalized positive source, the inherited conditional FKG pin-covariance matrix has nonnegative entries. The DSS covariance bound and \(q_iF_i\le w_i\) give \(0\le E[Z_F\beta_F]\le J_F\). This is an averaged comparison, not the generally unjustified pathwise inequality \(|\beta_F|\le|Z_F|\). I checked that the author invokes it only at the stated positive-source scope.

Finally the reverse triangle inequality in the single common Hilbert space of RTI4 gives
\[
 \|a^F-c^F\|^2\ge
 (\sqrt{\operatorname{Var}F}
  -\sqrt{\operatorname{Var}F-J_F(0)})^2.
\]
This is TI13 with the correct direction. Its right side can vanish, and it supplies no conversion of RTI2's microscopic entropy into a positive source-direction floor.

## 5. The finite example is the original current law

For \(n\) independent fair spins and uniform source, direct moments give
\(V=n\), \(F_i=\lambda=1\), \(q_i=1\), and \(\kappa_4(X)=-2n\), hence \(\delta=1/n\). All distinct-endpoint channels have zero original probability because \(G(i,j)=0\) for \(i\ne j\). The original ordered endpoint law is exactly \(P(a=b=i)=1/n\). Its current is empty but keeps the repeated physical root, so the native set is the singleton \(\{i\}\). No external mask law has been substituted.

The scalar channel posterior is \(m=\tanh Y\), \(v=1-m^2\). At a known independent original root \(I\), hard revelation changes only that coordinate. Therefore, pathwise,
\[
 Z_F=(\sigma_I-m_I)/\sqrt n,\qquad
 a_i^F-c_i^F=-\mathbf1_{\{i=I\}}v_i/\sqrt n.
\]
Averaging its actual conditional pin pattern gives TI16:
\(J_F=Ev/n\), \(\mathcal B_F=Ev^2/n\), \(\mathcal T=Ev\), and the pathwise bound \(|Z_F|^2\le4/n\). The factor \(n\) occurs only in the normalized source quantities, not in the microscopic trace.

From \(dm=v\,dW\), the generator applied to \(v=1-m^2\) is \(-v^2\). Recovery supplies the endpoint values 1 and 0, hence \(\int Ev^2dt=1\). The binary entropy has second derivative \(-1/v\), so its generator is \(-v/2\), and its endpoints are \(\log2\) and 0. Thus \(\int Evdt=2\log2\). These prove the exact values in TI18–19 without numerical integration:
\[
 \int\mathcal B_Fdt=1/n,\qquad
 \int\mathcal Tdt=2\log2,\qquad
 \int J_Fdt=2\log2/n.
\]
The entire posterior trajectory also has \(E\sup_t|Z_F|^2\le4/n\). This is enough to refute the claimed graph-uniform inference. Its lack of critical cubic geometry and its constant augmented mass are explicitly disclosed. In particular its \(\delta\to0\) cannot be inserted into the SQ-dependent spectral mass theorem: the original mass is identically one, while its spectral reference is exponential.

## 6. What the finite script establishes

The script independently enumerates product-spin laws at twelve rational posterior-mean fixtures in four dimensions \(n=1,2,4,6\), then conditions on every possible original root and both pin signs. Its coefficient arithmetic stays in `Fraction`; normalizing squared source quantities after the unnormalized rational calculations avoids introducing a floating approximation to \(\sqrt n\). Original moments and the diagonal endpoint weights are calculated from the zero-field spin law before the posterior fixtures are used.

I checked the posterior covariance differences, root averaging, squared drift, two-filtration identity, and the scalar generator formulas in the complete code against TI14–19. The captured 1410-equality PASS is consistent with those assertions. It is correctly described as finite posterior algebra: the fixtures are not samples from a time-integrated Gaussian law, and the script does not claim to numerically establish the infinite-time integrals.

**Reviewer mathematical checker executions: zero.** The author reports one actual saved execution; this review did not rerun that already sufficient calibration. Byte/hash computation is not counted as a mathematical checker. The analytic entropy endpoints and the nonlocal fixed-scale passage were independently reviewed above.

The accepted contribution is a precise original-native positive entropy budget and an exact obstruction to misusing it as macroscopic source information. A further model-specific source-alignment or spatial mechanism remains necessary. No positive critical Binder amplitude, spectral-mixture violation, arbitrary bad-scale extraction, non-Gaussian scaling limit, or full conformal covariance is concluded.
