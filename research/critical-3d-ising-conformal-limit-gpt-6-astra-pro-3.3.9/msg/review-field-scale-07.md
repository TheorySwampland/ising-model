# Independent review: local magnetic spectra and bridge certificates

Ising 3.3.9, batch 07. Reviewer: root. Author: zero_pressure. Root did not author this manuscript. The subject is the complete [field-scale-07.md](../work/field-scale-07.md), FS1–FS33, including the proofs, finite examples, free-state passage and original-scale limitation.

## Disposition and exact subject

**PASS after one wording correction.** The initial full read was 23,013 bytes, 370 LF, SHA256 ae5d6b3122cd5a5a7f7947a0c5208a0959a9dce416519ee760c83083a91a5487, Git blob 0ca7b929406c14aaa4956d81e7c494ececdd0a5b. Root requested that the zero-source convention say “all other quantities” vanish after explicitly setting the generating function to one. The author applied that correction; root reread the modified convention.

The canonical reviewed manuscript is 23,019 bytes, 370 LF, SHA256 1d6c58554cbe6f9f57c5ebe0928b05f3cbfcd65f90dd16d53d280a9aad047879, Git blob d930388cc8d84776a8191e8303da838497c12a49. No mathematical change was needed.

## 1. Primary source and inherited input boundaries

Root independently opened Barry Simon's primary PDF at https://arxiv.org/pdf/2111.00650. The returned header is arXiv:2111.00650v1, November 2021. The observed 18-page extraction contains 1014 lines; root read the introduction, the complete Lemma 2.4 and Theorem 2.5 statements and proofs, and the Herglotz disk formula (2.19). The retrieval reference is turn225view0. This is not a claim to have read the whole paper, its later convergence applications or Newman's original paper.

The versioned HTML and versioned PDF attempts returned DisabledError; neither is proof evidence. The successful canonical PDF is the adopted source. The author's additional Caltech record and BCS main-body intake are not represented as independent root full reads. BCS supplies no mathematical premise of FS1–FS33.

The finite bounded positive-source Lee–Yang product and its zero sums are previously adopted own-unit inputs. Root checked their use and normalization here, without rerunning their ancestry or old finite checkers. No general first-zero coupling order is used.

## 2. FS5–FS11: local positive spectral measure

The one-spin fractional-linear argument is valid with all other complex fields having strictly negative real part. In particular, the coefficient of exp(-h_x) is nonzero: after pinning the minus spin the remaining fields become h_y-J_xy and remain strictly in the same half-plane. This closes the possible B=0 gap in a bare punctured-disk argument. A nonzero opposite coefficient gives modulus |B/A| at least one; the actual exp(2h_x) then gives a strict disk contraction. The resulting spin mean has negative real part, with the printed sign of its Herglotz rotation.

Adding epsilon to every weight and applying Hurwitz on each half-plane handles zero source coordinates and disconnected graphs. The limiting partition function is not identically zero since its value at zero is one. Local uniform convergence of its nonvanishing ratios is therefore legitimate.

Root reconstructed the half-plane representation rather than only using a formal partial fraction expansion. The local response is meromorphic on the plane, real through every real interval not containing a partition zero, and Herglotz above the real axis. Its representing measure has no mass on those intervals. Oddness pairs the atoms at plus and minus rho and removes the constant compensator. Analyticity at zero excludes an atom there. A local pole is simple even when its denominator has a multiple zero; a removable local pole simply has zero atom.

On z=iy the rotated response is i times the actual real-field spin mean. Its absolute real-field mean is at most one, so the nonnegative linear coefficient is zero. The remaining paired series converges locally uniformly: at large rho its absolute size on a compact set is controlled by a constant times c_rho/rho^2. The positive moment sums at zero give exactly F=2 sum c/rho^2 and D_x=12 sum c/rho^4.

The sign in FS11 is correct: d log L(iz)/dz is minus the source-weighted rotated response. Equating residues therefore yields sum_x w_x c_x,rho=n_rho, with no missing multiplicity or factor two.

## 3. FS12–FS14 and fixed-source exhaustion

Below the first total zero, every paired denominator rho^2-s^2 is positive. Its value and derivative bound the response below by sF and F. For real h, the denominator rho^2+h^2 gives both response brackets. The sum rule 1/r_G^2 <= V_G/2 produces the exact normalized lower bracket.

Complete monotonicity in h^2 follows from the same positive kernels. If F=0 all atoms vanish, so the response is identically zero. No assertion about a nonzero endpoint is hidden in the bridge proofs.

At a fixed finite source and fixed marked spin, the observables are bounded local functions. Free-volume exhaustion gives locally uniform convergence of the numerator and denominator by their uniform exponential bounds, and the same Herglotz proof applies after passing the limit. The outer-volume limit is taken before changing source scale. There is no free interchange with growing-source limits.

## 4. FS15–FS23: exact bridge and pressure identities

For two initially independent zero-field graphs the bridge partition normalization is exactly cosh J, because both endpoint means vanish. Expanding the bridge factor therefore gives FS15 with no extra denominator. On the imaginary axis the sign of the cross term in FS16 is negative.

Before the earlier child zero, both characteristic functions are positive and the local spectral responses are nonnegative. At the earlier zero their entire marked numerators have finite nonnegative limits. The joined characteristic function is consequently nonpositive there, whether or not either marked ratio has a pole. This justifies the minimum cutoff in FS17 and resolves both removable poles and multiple child zeros.

On that open interval the local product is increasing, strictly when its two F values are positive. Raising the bridge parameter lowers the first threshold, while an endpoint zero cannot move outward. The reciprocal-square-root two-point certificate follows at the explicit trial value s=(t F_A F_B)^(-1/2). These statements require a genuine bridge between previously disconnected pieces. They give no order for a bond added inside a connected graph, and no monotonicity after separately normalizing variances.

For the real-pressure calculation, the variance increase is 2t F_A F_B. The exact additional logarithm is log(1+t m_A m_B), and each local real response is at most hF. This proves the lower Gaussian-pressure deficit gain x-log(1+x) with the stated sign.

Root separately expanded the exact logarithm to fourth order. The mixed local quartic terms acquire coefficient 4t, and the square of the quadratic product acquires coefficient 12t^2 in -kappa_4. Thus FS21 and its 3(Delta V)^2 consequence are correct. Local D_x is nonnegative by the positive spectrum. In FS23 every insertion joins disconnected unions; the variance increments telescope, and Cauchy–Schwarz contributes the denominator m-1.

## 5. FS24–FS30: star phase and finite calibrations

Conditioning on the center spin gives FS24 exactly. At imaginary field the two summands are conjugate; the amplitude and phase in FS25 follow from their polar form before the earliest child zero. The monotone phase has no cancellation among its nonnegative terms.

The endpoint split is exhaustive. A phase limit above pi/2 yields an earlier crossing; equality yields a zero because the entire-factor amplitudes remain bounded. If the limit is below pi/2, all coupled marked ratios remain bounded, so a vanishing child characteristic function forces the corresponding amplitude to zero. A zero bridge is covered separately by its zero marked term. With no child source, the possible nonzero center source has its elementary cosine zero.

The grouped arctangent bound is valid: if a group sum already reaches pi/2 there is nothing to prove; otherwise tangent addition and nonnegative products give its lower bound by arctan of the summed arguments. At s=(B_I B_J)^(-1/2), the two grouped angles add to pi/2. The resulting fourth bound uses the raw variance correctly. Conditional independence given the actual center makes the two-group covariance exactly B_I B_J, including a center-source term assigned to one group.

The dimer's full quartic polynomial reproduces all coefficients. The disconnected marked-pole example retains its first zero pi/4 for every finite bridge strength, refuting unjustified strict motion. For the high-degree leaf star, the exact phase zero and variance have the stated limits. Conditional independence gives the L2 convergence; the uniform normalized support bound gives fourth-moment convergence. This is a true finite-family mechanism with growing degree, not a cubic-lattice conclusion.

## 6. FS31–FS33: the scale obstruction is correctly one-sided

The finite retained blocks use only original bonds and restricted original positive weights. Domain monotonicity bounds an endpoint row by the original row. Fixed-window displacement summation and the already reviewed fixed-ratio susceptibility estimate give F_i<=C_f chi_ceil(N). Original cubic degree bounds the number of one-spin branches by six, and a bounded center weight can be absorbed using chi>=1.

Dividing the explicit quartic bridge or star score by the original V_N^2 gives a constant times (chi/N^3)^2, and chi<=C N^2 gives O(N^-2) for all sufficiently large real N. This is an upper bound on the particular lower certificate being offered. It does not upper-bound the retained model's true fourth cumulant, the original fourth cumulant, an independent child-zero input, or a many-terminal mechanism.

The statement about fourth-order transfer is an available interface whose separate proof and review are recorded in FT. It is not needed to establish FS's finite identities.

## Final scope

This is an analytic nonauthor full-manuscript review. No new numerical experiment or old checker rerun was needed: the exact small examples resolve the new normalization and endpoint risks. The local positivity input is attributed to its verified primary source, and the bridge/star deductions retain their precise graph hypotheses.

There is still no positive limiting fourth amplitude or bounded normalized first zero for the growing original three-dimensional free boxes. The full original fixed-normalization, all-real-mesh field/moment, OS/clustering and Möbius target remains open.
