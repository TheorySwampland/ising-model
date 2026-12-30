# A square-loss upper bound in the original susceptibility probability row

Unit Ising 3.3.2. Formation author: /root/inverse_loss_frontier, with root's author-side route and original-row contraction, 2026-10-12 UTC. Root identified the coupling derivative in the freshly read peer-3.3.5 Z manuscript, supplied the fourth-order monotonicity and DSS contraction route, and proposed the original-row bound. The present author rederived it, supplied the all-width Gaussian comparison including its subcritical variance factor, and wrote this complete manuscript. Neither author's work is an independent review. This complete manuscript is adopted after its own full independent review and actual full-report author acceptance, preserved in the [complete review record](review-original-susceptibility-row-sixth-cumulant-bound.md); the already published DL body is unchanged.

The new estimate acts in the actual susceptibility endpoint probability. It combines a coupling derivative of the fourth spin cumulant with the established fourth-cumulant matrix inequality. It bounds the original complete-component squared loss directly, with its true source law, temperature and critical normalization. No endpoint density is suppressed. The estimate controls the large-loss tail; it does not supply the small-loss upper bound needed by the original inverse-loss route.

## 1. Actual finite model and positive-source quantities

Let H be a finite free zero-field Ising graph with finite nonnegative pair couplings. Fix a nonnegative nonzero source f, and write

\[
 X=\sum_x f_x\sigma_x,\qquad
 G(a,b)=E(\sigma_a\sigma_b),\qquad
 V=EX^2,\qquad
 K=-\kappa_4(X,X,X,X)>0,
\]
\[
 F_a=E(\sigma_a X),\qquad
 q_a=-\kappa_4(\sigma_a,X,X,X)\ge0.
 \tag{SX1}
\]

All spin and source sums are ordered and retain coincidences. The source is held fixed throughout any auxiliary coupling variation. Positivity of q and K follows from the finite fourth-order comparison in SB; comparison with isolated spins gives K at least twice the sum of f_x to the fourth power. No general higher-order coupling-monotonicity theorem is assumed.

Define the fourth-cumulant matrix

\[
 H^f(i,j)=-\kappa_4(\sigma_i,\sigma_j,X,X).
 \tag{SX2}
\]

The older complete fourth-matrix manuscript proves that, for every fixed pair u,v, the matrix K_4(i,j,u,v) is positive semidefinite. Its proof differentiates DSS's scalar arbitrary-real-field covariance domination at the zero-field maximum. Contracting u,v with f_u f_v therefore proves H^f is positive semidefinite. This is the exact fourth-order input; no sixth matrix positivity is required.

## 2. The coupling derivative and the fixed-pair sixth bound

For distinct physical marks a,b, add or increment the coupling theta on their unordered pair, leaving every original coupling fixed. A pair absent from H is allowed: use its right derivative at theta = 0. The established finite fourth-order comparison in SB applies on this enlarged finite graph and gives

\[
 \left.\partial_\theta\kappa_{4,H+\theta ab}(X,X,X,X)
          \right|_{\theta=0^+}\le0 .
 \tag{SX3}
\]

This auxiliary derivative is used only to prove an inequality between spin moments of the original model at theta = 0. It changes none of the currents or holes appearing later.

The precise finite derivative identity is

\[
 \boxed{\quad
 \left.\partial_\theta\kappa_{4,H+\theta ab}(X,X,X,X)
          \right|_{\theta=0}
 =\kappa_6(\sigma_a,\sigma_b,X,X,X,X)
                  -4(F_aq_b+F_bq_a).
 \quad}
 \tag{SX4}
\]

This is the specialization of peer-3.3.5 Z8 to four copies of X. Here is a direct derivation, retaining all coefficients. The coupling derivative of log Z is E sigma_a sigma_b. Taking four field derivatives along tf gives the left side of SX4. At this finite source,

\[
 E_{tf}(\sigma_a\sigma_b)
  =\operatorname{Cov}_{tf}(\sigma_a,\sigma_b)
                       +m_a(tf)m_b(tf),
\]
\[
 m_a(tf)=F_at-\frac{q_a}{6}t^3+O(t^5),\qquad
 m_b(tf)=F_bt-\frac{q_b}{6}t^3+O(t^5).
 \tag{SX5}
\]

The covariance's fourth field derivative is the sixth joint cumulant. The product of means has fourth coefficient -(F_a q_b + F_b q_a)/6, whose fourth derivative is -4(F_a q_b + F_b q_a). This proves SX4 by finite analyticity. If a=b, the auxiliary interaction is the constant sigma_a squared, so its derivative of kappa_4 is zero. SX4 is then the exact repeated-mark identity kappa_6(a,a,X^4)=8F_a q_a, already credited in DL37/SB. It need not be justified by a self-edge comparison.

The established fourth-matrix theorem gives a useful positive-source contraction. Repeated-label spin algebra and SX1--2 imply

\[
 H^f(a,a)=2F_a^2,\qquad
 (H^f f)_a=q_a,\qquad
 f^{\mathsf T}H^f f=K.
 \tag{SX6}
\]

Cauchy--Schwarz in this positive semidefinite quadratic form gives

\[
 \boxed{\qquad 0\le q_a\le F_a\sqrt{2K}.\qquad}
 \tag{SX7}
\]

Equivalently, use nonnegativity of (e_a+t f) transposed times H^f times (e_a+t f) for every real t and take its discriminant. No estimate on a deterministic hole matrix enters.

Combining SX3--7 with the mixed sixth sign already proved by DL5 yields

\[
 \boxed{\quad
 0\le\kappa_6(\sigma_a,\sigma_b,X,X,X,X)
 \le4(F_aq_b+F_bq_a)
 \le8\sqrt{2K}\,F_aF_b .
 \quad}
 \tag{SX8}
\]

The coefficient eight counts both original terms. Zero-correlation or source-free sectors cause no division: their mixed cumulants vanish where the spin law factors, while the displayed upper bounds remain valid. Together with DL13, one may retain the pointwise minimum of the new upper bound and 16 G(a,b) V squared.

## 3. Fixed-source lattice passage and the literal susceptibility sum

Fix 0 < beta < beta_c in the prescribed free nearest-neighbor model on the full lattice Z cubed, and fix a nonzero nonnegative source f in ell one. In this section W = sum f, and all moments are at this same beta. Put

\[
 F_y=\sum_x f_xG_\beta(y,x),\qquad
 V=E_\beta X_f^2,\qquad
 K=-\kappa_{4,\beta}(X_f),\qquad
 q_y=-\kappa_{4,\beta}(\sigma_y,X_f,X_f,X_f).
 \tag{SX9}
\]

Every linear spin sum is bounded by W. At each fixed collection of marks, finite free cubes with the source restricted from this complete fixed f give convergent moments through degree six. The ordered expansions have summable majorant given by the product of the source coefficients; alternatively the deterministic source-tail bound of DL24 applies. Finite cumulants consequently converge as polynomials in these moments. Thus SX7--8 pass at each fixed y. No infinite coupling derivative, partition-function quotient or added-edge current limit is defined.

Translation invariance, nonnegative summands and finite susceptibility imply exactly

\[
 \sum_yF_y=\chi(\beta)W,\qquad
 0\le\sum_yq_y\le\sqrt{2K}\,\chi(\beta)W<\infty.
 \tag{SX10}
\]

For the first identity, sum G_beta(y,x) over y at each fixed x before summing f_x. The second follows from SX7. Therefore the new sixth row is absolutely summable and satisfies the two bounds

\[
 \begin{split}
 0\le \sum_y\kappa_{6,\beta}(\sigma_0,\sigma_y,X_f^4)
 &\le4F_0\sum_yq_y+4q_0\chi(\beta)W\\
 &\le8\sqrt{2K}\,F_0\chi(\beta)W .
 \end{split}
 \tag{SX11}
\]

The middle expression retains the actual root response and summed fourth source response, should a sharper estimate later be available. The notation X_f^4 in cumulant slots means four copies of X_f, not one random variable X_f to the fourth power.

For a direct finite-cube-to-row passage, the already proved DL13 bound 16 V squared G_beta(0,y) dominates the extended finite rows at this fixed beta. Pass a fixed y by the source-moment argument above and then use dominated summation. Thus SX11 is an inequality for the actual infinite row, not a formal exchange of a field derivative and a homogeneous infinite source.

SX7--8 separately hold at the critical fixed source by the same bounded spin-moment passage. SX10--11 use finite susceptibility and are asserted only strictly below criticality. No finite critical susceptibility row is substituted.

## 4. The exact original magnetic normalization

Use exactly the original full Gaussian quantities

\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad X_R=\sum_xw_R(x)\sigma_x,
 \qquad W_R=\sum_xw_R(x),
\]
\[
 C_R=E_cX_R^2,\qquad
 \lambda_R=C_R/W_R,\qquad
 \beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c),
 \quad R\ge1,\quad s>0.
 \tag{SX12}
\]

At this same subcritical beta define

\[
 V=E_\beta X_R^2,\quad K=-\kappa_{4,\beta}(X_R),\quad
 \rho=\frac V{C_R},\quad
 \epsilon=\frac K{2C_R^2},\quad
 D=\frac{\chi(\beta)}{\lambda_R},\quad
 a_R(s)=\frac{F_0}{\lambda_R},
\]
\[
 F_0=\sum_xw_R(x)G_\beta(0,x).
 \tag{SX13}
\]

In particular 0 < rho <= 1 and 0 < epsilon <= rho squared. Raw fourth-order coupling comparison, followed by the fixed-source free-box limit, also gives epsilon <= delta_R, where delta_R is the critical deficit K_c/(2 C_R squared). This compares the unstandardized K at two couplings; it is not monotonicity of standardized deficits.

Under the actual independent currents of sources {0} triangle {y} and empty, let C be the complete positive-union component of the physical root. Its induced complement carries the original surviving couplings and w_R. Define the full variance loss Delta and full fourth-deficit loss script K as in DL3, and set

\[
 r(C)=\frac{\Delta_{\beta,C}(w_R)}{C_R},\qquad
 k(C)=\frac{\mathscr K_{\beta,C}(w_R)}{2C_R^2}.
 \tag{SX14}
\]

All positive even counts, the complete component cut, both repeated source occurrences when y=0, and the full source on the original and hole graphs are retained. Use the unchanged finite measure and its explicitly normalized probability

\[
 \nu(F)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
               E_\beta^{0y,\varnothing}F(C),\qquad
 \nu(1)=D,\qquad P_\chi(F)=\frac{\nu(F)}D.
 \tag{SX15}
\]

Thus P_chi samples the original endpoint y with probability G_beta(0,y)/chi(beta), followed by the same genuine conditional currents. It is not the pair prior weighted by w_R(0)w_R(y). In particular the row mass D is displayed rather than silently set to one.

Let S_6 be exactly DL28:

\[
 \mathcal S_6=\frac1{\lambda_R C_R^2}
       \sum_y\kappa_{6,\beta}(\sigma_0,\sigma_y,X_R^4)
       =12\nu(r^2)+4\nu(k).
 \tag{SX16}
\]

The equality is the independently reviewed DL29, with the same original law and normalizers. Substitute sqrt(2K) = 2 C_R sqrt(epsilon) and W_R = C_R/lambda_R into SX11. This gives the new actual-row estimate

\[
 \boxed{\quad
 \mathcal S_6\le16a_R(s)D\sqrt\epsilon .
 \quad}
 \tag{SX17}
\]

In particular,

\[
 \boxed{\quad
 E_{P_\chi}\left[r^2+\frac k3\right]
       \le\frac43 a_R(s)\sqrt\epsilon .
 \quad}
 \tag{SX18}
\]

This conclusion was proved inside the original susceptibility row. It does not apply the same-profile DL19 after discarding DL35's endpoint density. No comparison of those two probabilities is needed for SX18.

## 5. Gaussian convolution pays the geometric factor at every width

The factor a_R(s) has a uniform full-Gaussian bound, including the useful subcritical variance ratio. Define

\[
 c_R=\frac{W_R}{W_{R/\sqrt2}}.
 \tag{SX19}
\]

For every d in Z cubed, exact Gaussian multiplication and the symmetry a to -a give

\[
 \begin{split}
 (w_R*w_R)(d)
 &=w_R(d)\sum_a w_R(a)^2 e^{a\cdot d/R^2}\\
 &=w_R(d)\sum_a w_R(a)^2\cosh(a\cdot d/R^2)\\
 &\ge w_R(d) W_{R/\sqrt2}.
 \end{split}
 \tag{SX20}
\]

All sums converge absolutely, and the inequality holds at each displacement, including d=0. Multiply by G_beta(0,d), which is nonnegative, and sum. Translation invariance yields

\[
 V=\sum_dG_\beta(0,d)(w_R*w_R)(d)
       \ge W_{R/\sqrt2} F_0.
 \tag{SX21}
\]

Therefore, using the unchanged critical lambda_R,

\[
 \boxed{\quad
 a_R(s)=F_0/\lambda_R\le c_R\rho.
 \quad}
 \tag{SX22}
\]

It remains to bound c_R. Let theta(r)=sum over n in Z of exp[-n squared/(2r squared)]. The Gaussian Fourier integral, or the Fourier series of its periodization, gives

\[
 \theta(r)=\sqrt{2\pi}\,r\sum_{m\in\mathbb Z}
                                  e^{-2\pi^2r^2m^2}.
 \tag{SX23}
\]

For completeness, the periodized Gaussian has Fourier coefficient at integer m equal to the Gaussian integral sqrt(2 pi) r exp[-2 pi squared r squared m squared]. Both the spatial and Fourier sums converge absolutely, so evaluating its Fourier series at zero proves SX23. The last sum is nonincreasing in r term by term. Consequently

\[
 \frac{\theta(R)}{\theta(R/\sqrt2)}\le\sqrt2,\qquad
 1\le c_R\le2^{3/2}.
 \tag{SX24}
\]

The first bound in the second inequality uses the original spatial sum's increase with r; the second uses W_R = theta(R) cubed. These statements hold for every real R > 0. No selected-scale list, large-R asymptotic, infrared estimate or profile truncation is used.

Combining SX18, SX22 and SX24 gives

\[
 \boxed{\quad
 E_{P_\chi}\left[r^2+\frac k3\right]
 \le\frac43 c_R\rho\sqrt\epsilon
 \le\frac{8\sqrt2}{3}\rho\sqrt\epsilon
 \le\frac{8\sqrt2}{3}\sqrt{\delta_R}.
 \quad}
 \tag{SX25}
\]

Both r and k retain the critical C_R normalization at beta_R(s). The row probability still uses the original susceptibility endpoint. The stronger exact factor a_R(s) in SX18 can be retained instead of any Gaussian upper bound.

## 6. Actual probability consequence and the unresolved direction

For any eta > 0, Markov's inequality now gives a quantitative statement in the original probability,

\[
 P_\chi(r\ge\eta)
 \le\min\left\{1,\frac{4a_R(s)}{3\eta^2}\sqrt\epsilon\right\}
 \le\min\left\{1,\frac{8\sqrt2}{3\eta^2}
                                      \rho\sqrt\epsilon\right\}.
 \tag{SX26}
\]

In the original finite measure the same inequality has its right side multiplied by D. Thus, if an admissible sequence has delta_R tending to zero, the actual loss r tends to zero in second mean, and hence in probability, under its own susceptibility probability P_chi. Such a vanishing-deficit sequence is not assumed to exist. The conditional statement needs no uniform rate for component exhaustion, because every member's identity and bound are first established at its fixed parameters.

This is an upper estimate on the second moment and the large-loss tail. It gives no small upper estimate on P_chi(r <= eta), no concentration around a positive uniform mean, and no upper bound on J = nu(r to the power minus one half). In fact Jensen applied to r squared gives the compatible lower requirement

\[
 \frac{\mathcal J}{D}
 =E_{P_\chi}r^{-1/2}
 \ge\left(E_{P_\chi}r^2\right)^{-1/4}
 \ge\left[\frac43a_R(s)\sqrt\epsilon\right]^{-1/4}.
 \tag{SX27}
\]

The inverse moment is finite at every fixed admissible pair because the retained root gives r >= 1/C_R. SX27 is a consequence explaining the direction of the new estimate; it is not a substitute for the required inverse upper bound. One can also retain the elementary r <= rho bound or DL30 when those bounds are smaller.

In DL31--34's relative-variance criterion, the new estimate bounds the uncentered second moment. It does not supply the requisite relation to the actual mean or pay the costs D and sqrt(C_R). No sign for BA's separate double-vacuum deletion generator, positive Binder floor, fixed scaling exponent, full-law uniqueness or conformal covariance follows.

## 7. Direct sources, bounded comparison and roles

The complete following mathematical bodies were read, with their distinct roles retained. This is a bounded direct-source comparison, not a new audit of every external ancestor or a literature-wide novelty claim.

| Direct source | Exact identity and adopted scope |
| --- | --- |
| [Peer Ising 3.3.5, Z](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/zero-field-sixth-and-energy-curvature.md) | Actual blob 9723df8ef9c29c3045dd9116aa576f0a7bccaaa0; 14,434 B /348 LF; SHA-256 20c5131eaf411649f2493b7d18cba01866eadbe2361fac8391fa58f6844c7f08. Complete body read. Z8's finite derivative identity and selected-pair method are credited. The original observation tensors, Z3/Z4/Z15/Z18 norm and curvature bounds are different observables and are not transferred to the susceptibility row. |
| [Own fourth-matrix manuscript](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md) | Actual blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7; 18,060 B /307 LF; SHA-256 616be76c80f1fcdb409dd86d67d75ff69b19a467e8d2bd397c8f0fa03b26e93a. Complete body read. Its Section 1 supplies the finite fixed-pair fourth matrix theorem from the stated DSS primary result. SX7 is its elementary Cauchy--Schwarz contraction, not a new DSS theorem. Its full-field Loewner result is not needed for SX3 or SX17. |
| [SB, Clock monotonicity and the remaining variance-loss budget](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-mass-vacuum-square-remainder.md) | Actual blob 858e202d49151814556553d45359d31920710184. Complete body read. Section 2's self-contained normalized four-state proof supplies the fourth-order coupling comparison, including zero couplings and repeated labels, used in SX3. |
| [Published DL](https://github.com/TheorySwampland/ising-model/blob/09c566f084176504afbe206c912168f7fc8f3d99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/sixth-cumulant-complete-deletion-loss-budget.md) | Actual canonical main blob 77b0a145a133f2b2e9c3c5d2c8269356c4e2b13e; 27,024 B /440 LF; SHA-256 b4a20af2e1ee43ee497a6ab079219308ab35942d8bae5e81093649be530d20c1. The complete published body was freshly retrieved and read; its difference from accepted author-v3 is confined to status and source-link history, with every formula unchanged. DL5, DL13, DL24 and DL25--29 supply the mixed sixth sign, original-current interpretation, fixed-parameter passage and exact row budget. This author previously received and read the complete raw independent report, actual blob 131990b940c16b06cfddf5aa42f86e35c474baba, and accepted the unchanged mathematical body. Prior authorship and reception are not independent review of this successor. |
| [LNR](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md) | Complete published body read, actual blob cb700ef91476b08e23c8a2c00dae50aa509c39f6. Original Gaussian normalization and inverse-row target, without replacing lambda_R by a rooted clock. |
| [Own signed-cumulant response](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/signed-cumulant-current-response.md) | Complete actual blob fafd932a14bc0fdf3802e24edbad2d1cff3b8357 read during DL's bounded comparison. Its Section 5 already uses Gaussian periodization and Fourier coefficients. The all-width convolution comparison SX20--24 is fully derived above; no new Gaussian Fourier theorem is claimed. |

The peer Z manuscript states a fourth-order CJN coupling premise and a sixth sign received through its stated primary reading. This successor instead obtains exactly the required coupling sign from the self-contained SB fourth-order proof and the sixth sign from DL. Its use of Z8's algebra does not adopt an unqualified all-order CJN statement, the peer's external proof status, or its observation-channel normalization.

The two-site positive-source sixth-matrix formation checkpoint is not a premise. General sixth matrix positivity, including for a full Gaussian source, has not been proved here and is not needed. All component observables arise from the independently reviewed original law in DL; no arbitrary event-weighted kernel is declared positive semidefinite.

No mathematical program, finite-graph search, simulation or current truncation was executed for this deduction. File operations preserve and identify the actual source and manuscript bytes. The original three-dimensional non-Gaussian conformal-limit problem remains OPEN. The complete independent review and actual author reception are preserved in the linked review record; neither enlarges the result to the unresolved inverse-loss upper estimate.
