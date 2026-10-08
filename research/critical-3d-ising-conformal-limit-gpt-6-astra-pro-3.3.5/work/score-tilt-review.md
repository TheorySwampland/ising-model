# Independent review of finite real heat-bath score response

2026-10-08, batch 13. Reviewer: nonlinear_frontier, distinct from root, the author of [score-tilt-response.md](score-tilt-response.md). **PASS for the stated scope, with no mathematical revision requested.** The review covers all ST1–ST40, including the failure mechanisms and conditional conclusions. The original critical non-Gaussian conformal-limit problem remains open.

The final reviewed main is 544 lines / 22,729 bytes, Git blob
57888ae0a9c792e57982d8983eabcd3d5b8451e6,
SHA-256 060af52d3d9a62818fe382d9e99381e4a46a0fa66e5478e2deabdf2945148a19.
The author source record is bound separately in [score-tilt-review-source.json](../input/score-tilt-review-source.json).

The new results concern the actual original spin configuration and an actual local heat-bath score. They establish a quantitative real/complex Laplace response and coarse-observation invariance. They do not establish an unconditional finite tilt of the pure nearest-neighbor trace-free source. The manuscript's residual exponential-tail hypothesis is essential to that latter interface, and is explicitly unproved.

## 1. Reading and inheritance boundary

I read the entire ST manuscript, then reread the final version's input, real-tilt, conditional-tail, slow-degree and infrared sections. In the current batch I also read all 810 lines of [SS](slow-spectrum-response.md), including SS1–SS60, and reread EM lines 75–175, including the complete ordinary-spin Wick argument EM8, its repeated-label extension and the surrounding scope statements. The fixed repository checkpoint is 70e34b605c38eb19655a9b235adc11d8d1caf010. The SS blob is 4d52eee2ad9e8e595c8a98e7dc64acbcfe6a2854; the EM blob is 15b12eeb88d2fcd67d4b3a36eda922ee6b9a7141.

This review freshly reconstructs the deductions ST8–ST40 from the declared inputs. It does not claim a new primary-source audit of every earlier HQ/DR/EL/CL result entering SS. In particular, the original critical covariance normalization, the infinite-volume heat-bath construction, the even local covariance bound and the already reviewed spectral Gram hierarchy retain their earlier audit scope. Reading the complete SS text is not a replacement proof of all its external dependencies.

The author source record contains a new peer-method screen. I do not adopt those peer theorems as new premises here. The three-dimensional infrared matrix calculation ST38–ST39 is self-contained. The cone limitation is consistent with my earlier complete [DC review](review-dominated-contact-response.md), whose source chain is inherited rather than represented as a fresh full reread.

No new numerical simulation was used in this review. The independent-bond calculation ST40 was checked algebraically. A numerical agreement would not establish any of the infinite-volume or all-real-scale claims.

## 2. Fixed-layer inputs and exact finite identities

The conventions are consistent:
\[
 H=-\sum_xr_x\delta_x,\qquad
 \Gamma(A,B)=\frac12\sum_xr_x\delta_xA\,\delta_xB,\qquad
 E[(HA)B]=E\Gamma(A,B).
\]
For a fixed even local Gram-optimal potential \(\psi\),
\(D_N=HU_N\), \(R_N=F_N-D_N\), and
\(\mathfrak b(\psi,q)=\mathfrak g(\psi,\psi)=\tau\).
Consequently the zero mean contact with \(R_N\) is a statement about its expectation. It is not a pointwise identity.

The three inputs used by the new Stein proof have the appropriate strengths:

- \(L^2\) contact errors are \(O(N^{-1})\), with the same first-derivative weighted Schwartz seminorm.
- Flip amplitudes are bounded deterministically by \(C N^{-3/2}w_8(x/N)\).
- Every fixed real exponential moment of the score is uniformly bounded in \(N\); this is already SS17, not a new ST theorem.

The finite-\(N\) sums are uniformly absolutely convergent because the sources are Schwartz and the cylinder functions are bounded. Hence \(D_N,U_N,R_N\) and each fixed magnetic test are bounded random variables at a fixed \(N\), even though their sup norms need not be bounded as \(N\) grows. One can first work with finitely supported sources, then pass to the full sources using the summable flip envelopes and the finite-\(N\) bounded exponentials. This justifies the exact integration-by-parts formula before the scale limit. It does not create uniform exponential moments of the residual.

SS17's explicit score-mgf estimate depends on the common seminorm \(p(h)\). Thus the asserted uniformity over its bounded sets is available; it is not being inferred from separate pointwise bounds in \(h\).

## 3. Odd local covariance and the improved magnetic contact

I independently checked ST8 rather than applying the even local \(r^{-2}\) result to an odd observable.

Expand each fixed odd local function in its finite Walsh basis. Only odd-cardinality monomials occur. For disjoint translated supports, the product of one odd monomial from each group has an even total number of labels. The ordinary ferromagnetic Wick upper bound applies. Every complete pairing has a cross-group edge: an odd group cannot be paired wholly internally. Bound at least one cross covariance by \(C/(1+|z|)\) and every other covariance by one. Summing absolute Walsh coefficients gives
\[
 |E[A\,\tau_zB]|\le C_{A,B}(1+|z|)^{-1}.
\]
The finitely many overlap distances are handled by boundedness. Oddness gives zero means in the original zero-field state. No sign restriction on the Walsh coefficients is needed.

For completeness, the EM8 repeated-label convention is sound. Cancel a repeated pair on the spin side, and on the Wick side retain only pairings joining those two labeled occurrences; their covariance is one. The remaining Wick expression bounds the reduced monomial. The finite current union/switching argument supplies the distinct-label bound, and free-volume limits preserve it. Thus repeated local supports do not create an unaccounted exception.

For an \(N^{-3}\)-weighted sum of finitely many such translated odd cylinders, the variance is at most
\[
 C N^{-6}\sum_{x,y}
 \frac{w_8(x/N)w_8(y/N)}{1+|x-y|}
 \le C N^{-1}.
\]
The raw weighted sum therefore has \(L^2\) size \(O(N^{5/2})\).

Now \(r_x\) and every \(\delta_x\tau_z\psi\) are even under the global spin flip, whereas
\(\delta_x\Phi_N(f)=-2\lambda_N f(x/N)\sigma_x\) is odd.
The mixed contact is a finite family of odd local sums with coefficient size
\(\lambda_NN^{-3/2}\) and the stated envelopes. Multiplying the preceding raw-sum bound yields
\[
 \|\Gamma(U_N(h),\Phi_N(f))\|_2
 \le C p(h)p(f)|\lambda_N|N.
 \tag{STR1}
\]
This recovers exactly ST10. It does not assert a bound on \(\operatorname{Var}\Phi_N(f)\), much less tightness of \(\Phi_N\).

## 4. Decorated complex Stein equation

At fixed \(N\), the boundedness just discussed makes
\(M_A(z)=E[e^{zD}A(Y)]\) entire for every bounded \(A\).
Applying the actual heat-bath integration by parts to
\(e^{zD}A(Y)\) gives ST12 with the factor \(1/2\) unchanged.

Expanding the increment gives the linear terms
\[
 z\,\Gamma(U,D)A+\nabla A\cdot\Gamma(U,Y).
\]
Cauchy–Schwarz, the \(L^2\) contact estimates, and
\(E e^{2T|D|}<C_T\) control these terms on a fixed complex disk.
One never needs \(\Gamma(U,D)\ge0\) pointwise, nor
\(\Gamma(U,R)=0\) pointwise.

The remainder orders can be reconstructed directly from the flip envelopes:
\[
 \sum|\delta U|\,|\delta D|^2=O(N^{-3/2}),
\]
\[
 \sum|\delta U|\,|\delta D|\,|\delta Y|
       =O(N^{-3/2}+|\lambda_N|),
\]
\[
 \sum|\delta U|\,|\delta Y|^2
       =O(N^{-3/2}+\lambda_N^2N^{3/2}).
\]
For example, the term with two magnetic increments is
\(N^{-3/2}\lambda_N^2\sum_xw(x/N)=O(\lambda_N^2N^{3/2})\).
The cross term is absorbed by
\(2|\lambda_N|\le N^{-3/2}+\lambda_N^2N^{3/2}\).
The expansion \(e^{z\delta D}\) has a uniform remainder factor on a fixed disk because
\(\max_x|\delta D|\le C N^{-3/2}\).
The Hessian estimate uses only two bounded derivatives of \(A\).

Thus the independent reconstruction gives ST14 with
\[
 a_N=N^{-1}+|\lambda_N|N,\qquad
 b_N=N^{-3/2}+\lambda_N^2N^{3/2}.
\]
Solve the scalar complex ODE along \(rz\), \(0\le r\le1\), after multiplying by
\(e^{-v_hz^2/2}\). All integrating factors are bounded on the fixed disk, which gives ST15. For \(A=1\), all magnetic terms disappear and the true bound is \(C_TN^{-1}\).

The multi-score version follows by a radial path in the finite complex parameter vector. The covariance exponent uses
\(\sum_{i,j}z_iz_j\langle h_i,h_j\rangle\), a bilinear complex expression. A Hermitian form would be wrong. Residual and magnetic parameters stay purely imaginary in ST16. This limitation is retained.

Cauchy's formula applies on a slightly larger fixed parameter compact set. It gives fixed score derivatives, hence real exponential score weights times any fixed score polynomial. For the logarithm, the Gaussian comparison is bounded away from zero on a fixed complex disk. Uniform approximation therefore gives a zero-free disk for sufficiently large \(N\); a local analytic logarithm can be chosen there. No zero-free assertion for the whole complex plane is required. On the real axis \(E e^{tD}\ge1\), since \(ED=0\), so the quantitative logarithm and first derivative also follow directly. ST17 and its fixed-order extension pass.

## 5. Coarse observations and the exact full-field distinction

The density
\[
 L_{N,t}=e^{tD_N(h)-\psi_N(t)}
\]
defines an actual probability law for every finite \(N\) and real \(t\).
It is generally a finite-range many-spin source, not a nearest-neighbor pair-coupling perturbation. This distinction is mathematical, not terminological.

Dividing the decorated Laplace formula by the scalar one gives ST19. For a bounded 1-Lipschitz test in fixed dimension, convolution at scale \(\eta\) has uniform error \(O(\eta)\), gradient \(O(1)\), and Hessian \(O(\eta^{-1})\). Taking \(\eta=\sqrt{b_N}\) gives
\[
 d_{\rm BL}\le C(a_N+\sqrt{b_N})
\]
when \(b_N\le1\). Neither law needs to be tight for this direct distance estimate. If \(|\lambda_N|N\to0\), both terms vanish. For
\(\lambda_N=cN^{\Delta-3}\), \(1/2\le\Delta\le1\) and bounded \(c\), the powers are
\(a_N=O(N^{-1})\), \(b_N=O(N^{-3/2})\). The stated \(C^2\) and BL rates follow.

For every fixed real \(p\),
\[
 \log E L_{N,t}^{p}=\psi_N(pt)-p\psi_N(t)
 =\frac12p(p-1)t^2v_h+O(N^{-1}).
\]
This also holds for negative \(p\), because only fixed real score parameters are involved. The two relative-entropy identities use respectively \(t\psi_N'(t)-\psi_N(t)\) and \(\psi_N(t)\), with the latter sign fixed by \(ED=0\). They agree with ST23.

The \(p>1\) likelihood bound gives uniform integrability of
\(|L_{N,t}-1|\). Weak convergence of \(D_N(h)\) to \(Z\sim N(0,v_h)\) therefore gives
\[
 \frac12E|L_{N,t}-1|
 \longrightarrow \frac12 E|e^{tZ-t^2v_h/2}-1|
 =2\Phi_{\rm std}(|t|\sqrt{v_h}/2)-1.
 \tag{STR2}
\]
The last integral is computed by splitting at the likelihood crossing \(Z=tv_h/2\), with symmetry for negative \(t\). The formula includes the degenerate \(v_h=0\) case by continuity.

I also checked that full-field decoding is not merely a heuristic about atom locations. For every lattice coordinate there is a deterministic compactly supported smooth bump isolating \(x/N\). Its evaluation divided by nonzero \(\lambda_N\) equals \(\sigma_x\). Countably many continuous evaluations therefore give a measurable decoder into \(\{-1,1\}^{\mathbb Z^3}\); one can define it everywhere by taking the sign of the real part outside the image. The field map itself is measurable. At fixed \(N\), summability of Schwartz tails even makes it continuous from the product-spin topology to the strong distribution topology: on each bounded Schwartz set a common tail bound applies. Applying data processing to the map and its decoder in opposite directions gives exact equality of the two total variation distances.

Thus ST25 is correct. Macroscopic tests with a fixed seminorm bound cannot be used as the microscopic decoder, whose derivatives and localization change with \(N\). Likewise the complete field already determines \(D_N\), so the decorated weak factorization cannot imply Gaussian conditional-law approximation in \(L^1\) given that exact field. The manuscript correctly keeps these two levels of observation separate.

## 6. Truncation and the conditional pure-pair interface

The proposed odd smooth \(\chi_M\) exists by integrating a nonnegative even cutoff that equals one on \([-M,M]\), vanishes outside \([-M-1,M+1]\), and is at most one. In particular
\(|\chi_M(x)|\le|x|\), a property used in the tail transfer.

Since \(ER=0\) and \(ER^2\le C\),
\[
 |E\chi_M(R)|\le E[|R|1_{\{|R|>M\}}]\le C/M.
\]
Jensen yields the stated positive denominator lower bound.
The \(C^2\) norm of \(e^{s\chi_M}\) is at most \(C_Se^{SM}\), uniformly in \(M\ge1\). Applying ST15 therefore gives the additive error \(C N^{-1}e^{SM}\); the denominator lower bounds convert it to the logarithmic ST27 once this error is small. The product test \(e^{s\chi_M(R)}A(Y)\) gives ST28 at the same exponential cost. In normalizing it, the baseline expectation of \(A\) is bounded by \(\|A\|_\infty\), so an additional \(e^{SM}\) factor is not needed. Every \(M_N\to\infty\) with \(M_N=o(\log N)\) is permitted.

The removal of that cutoff uses a genuinely additional premise:
\[
 \sup_N E e^{(S+\eta)|R_N(g)|}<\infty.
 \tag{STR3}
\]
Let \(q=(S+\eta)/(S+\eta/2)\) and \(p=q/(q-1)\).
On the tail event,
\[
 E_{N,t}[e^{S|R|}1_{\{|R|>M\}}]
 \le e^{-\eta M/2}
       \|L_{N,t}\|_p
       \big(Ee^{(S+\eta)|R|}\big)^{1/q}.
\]
This verifies the precise Hölder exponent and ST30. The difference
\(|e^{sR}-e^{s\chi_M(R)}|\) is bounded by
\(2e^{S|R|}1_{\{|R|>M\}}\).
For the raw joint Laplace transform the extra factor
\(E e^{tD}=e^{\psi_N(t)}\) is uniformly bounded on compact \(t\)-sets.

Choosing
\[
 M=\frac{\log N}{S+\eta/2}
\]
balances \(N^{-1}e^{SM}\) with \(e^{-\eta M/2}\), yielding
\(\gamma=\eta/(2S+\eta)\). The baseline denominator is at least one by \(ER=0\). The joint denominator is controlled by its positive Gaussian comparison and the additive error; alternatively the joint variable is centered and has a finite mgf under STR3 and the score bounds. The logarithms in ST31 are therefore legitimate. The same normalization argument proves ST32; BL convergence follows by taking a fixed smooth approximation first and then sending its scale to zero.

For \(g=h\), \(s=t\), the exact identity \(tD+tR=tF\) does give the original nearest-neighbor trace-free pair source. The conclusion beyond the DC weakening cone is therefore correct **conditional on STR3**. The proof neither derives STR3 from a variance bound nor obtains it by letting an arbitrarily chosen cutoff grow. This is the main unclosed step for that route.

## 7. All-real-scale slow local degrees

SS supplies \(D_{N,d}=P_d(H)F_N=HU_{N,d}\), local for every fixed \(d\), and
\(\tau_d\uparrow\tau_\infty=\kappa-q_\infty\). At a fixed layer all new constants are finite. The author is free to enlarge the already selected SS thresholds to include all new bounded-profile, bounded-parameter requirements. Because each fixed-layer error tends to zero on all sufficiently large real \(N\), the inequalities can hold for every real \(N\ge N_d\), not only at integer points.

The cutoff error has the form
\[
 C_d(d)N^{-1}\exp\{d\sqrt{\log(2+N)}\}\longrightarrow0
\]
for each fixed \(d\). It can be included in the same thresholds. Covering all lower layers permits later slowing. Requiring \(N_d\ge e^d\) ensures \(d(N)\le\log N\). The finite initial interval with no attained threshold uses SS51's explicitly declared convention \(d(N)=0\); ST states that it extends that same threshold construction. Thus there is no missing definition for \(N<N_1\), and no asymptotic theorem depends on this initial convention.

This gives locally uniform complex Laplace convergence and Cauchy derivatives for all fixed score parameters. The fixed-layer \(N^{-1}\) rate is lost under the unspecified diagonal, as the text correctly states. Likelihood powers, both entropies and the total variation limit follow by the same uniform-integrability arguments with variance \(\tau_\infty\|h\|_2^2\).

The coarse observation estimates can be placed in the diagonal at the original bounded pure-power normalizations. A general sequence \(\lambda_N\) with \(|\lambda_N|N\to0\) requires selecting the thresholds after that sequence is given; the manuscript preserves this order of quantifiers. It does not assert a common diagonal for every such sequence simultaneously.

The claimed tilted joint limit is conditional on an already existing joint-law subsequence. The decorated characteristic functions establish independence of the Gaussian score from the other coordinates; score exponential uniform integrability then permits the change of measure. The Gaussian score alone receives the Cameron–Martin shift. No magnetic tightness is created by this argument. The strong-topology statements inherit SS's previously proved tightness for its fields and use the assumed joint subsequence for the magnetic coordinate.

For an increasing degree, a further uniform residual exponential-tail hypothesis yields only the qualitative untruncated response by first fixing \(M\), then taking \(N\to\infty\), then \(M\to\infty\). The fixed-layer power \(N^{-\gamma}\) does not automatically survive. The author states this correctly. The \(o(N)\) interaction radius also preserves the earlier fixed-gap OS-null and linear-response identities, but it does not supply nonlinear Ward identities.

## 8. Absolute infrared matrix obstruction

The exact edge coefficient of \(F_N(h)\) is
\[
 b_{N,e}=\frac12N^{-3/2}u_i
   [h(x/N)+h((x+e_i)/N)].
\]
Summing over all translated edges gives
\(\sum_e b_{N,e}=N^{-3/2}(\sum_i u_i)\sum_xh(x/N)=0\).
Absolute values therefore remove precisely the cancellation relevant to the trace-free source.

For the matrix explicitly defined in ST39, the weighted Schur test with weight
\(\sqrt{|b_e|}\) reduces the row estimate to
\[
 \sum_f\frac{|b_f|}{1+|x_e-x_f|}\le C N^{1/2}.
\]
Near distances of order \(N\), the lattice sum of \(r^{-1}\) is \(O(N^2)\), multiplied by \(N^{-3/2}\); the Schwartz tail has the same or smaller bound. This proves the operator-norm upper bound. Summing the squared kernel with both weights gives the Hilbert–Schmidt upper bound \(C N\) for its square.

For the lower bounds choose a direction with \(u_i\ne0\) and a macroscopic ball where nonzero nonnegative \(h\) is bounded below. At sufficiently large real \(N\), it contains \(M\asymp N^3\) such edges with \(|b_e|\asymp N^{-3/2}\). An all-ones test on this block yields a Rayleigh quotient at least \(cN^{1/2}\); the squared-kernel sum is at least \(cN\). End-point multiplicities change only fixed constants. The matrix need not be positive semidefinite for this lower bound: a nonnegative Rayleigh quotient is bounded by its operator norm.

The large-\(N\) qualifier is necessary. A compactly supported \(h\) may vanish at every lattice sample for some small \(N\). The author corrected this qualification before the final binding. All-real asymptotics as \(N\to\infty\) remain valid.

These are two-sided estimates for the chosen infrared **envelope matrix**. An upper bound on actual \(G\) cannot turn the lower envelope estimate into an actual Ising lower bound. The finding rules out obtaining a small operator norm and bounded Hilbert–Schmidt norm from this particular absolute majorization at the stated bulk normalization. It does not rule out a signed cancellation, a better actual-kernel estimate, or another anisotropic method. This is the appropriate failure scope.

## 9. Exact calibration and unclosed implications

For independent bonds with bond spin \(E=\sigma_1\sigma_2\) and mean \(b=\tanh\beta\), each endpoint has rate
\((1-bE)/2\). Flipping either endpoint changes \(E\) by \(-2E\), so
\[
 HE=2(E-b).
\]
This checks the factor in the chosen potential and score. For the standardized sum of \(n\) independent bonds, direct differentiation of the product partition function gives
\[
 \kappa_3=-\frac{2b}{\sqrt{n(1-b^2)}},
\]
and at \(b=0\), \(\kappa_4=-2/n\). These agree with ST40 and show why a finite-size score need not be exactly Gaussian. They are not evidence for a three-dimensional critical scaling claim.

The manuscript appropriately leaves the following open:

- Residual exponential tails needed for an untruncated genuine pair tilt.
- Absence of a zero spectral atom and a nonzero stress amplitude.
- Full nonlinear Ward identities and contact renormalization.
- The original positive non-Gaussian magnetic amplitude, all-real full-field limit, and conformal covariance.

It also explicitly excludes full-field TV convergence and exact-record conditional Gaussianity, using an actual original-model decoder. Those exclusions are consequences of the positive score response, not merely abstract warnings.

## 10. Review disposition and revision history

All ST1–ST40 pass within their stated assumptions and inherited inputs. No mathematical change was requested by this reviewer. The final frozen source retains the original unclosed exponential-tail premise and all observation and quantifier limits.

The author reported three non-substantive changes during review: ST39 was qualified for sufficiently large \(N\); a mistaken SS5 label was changed to ST5; and the header was changed from waiting for review to linking this review. I verified these in the final body and bind the final 57888ae0… object. The older reported 8c985cc2…/22,693-byte preliminary identity is not the reviewed final object. The large-\(N\) qualification is recorded as an author correction, not attributed to this reviewer.

This review was not based on replaying an author enumeration. The proof audit reconstructed the odd cross-pair bound, flip remainders, complex ODE, likelihood and entropy identities, measurable full-field decoder, Hölder cutoff removal, diagonal quantifiers, infrared sums and independent-bond cumulants. Upstream inputs and their reading limits remain explicit in the accompanying source record.

