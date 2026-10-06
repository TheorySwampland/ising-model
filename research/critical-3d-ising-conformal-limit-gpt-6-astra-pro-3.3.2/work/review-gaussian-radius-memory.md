# Independent review of Gaussian radius memory

Date: 2026-10-06. Reviewer: law_batch12. Reviewed file: /workspace/scratch/721cd34a7607/batch12-amplitude-gaussian-radius-memory.md, complete GM1--GM46 and Sections 8--9. The reviewed author file was not modified.

## 1. Decision and scope

**Pass.** The unconditional recurrence theorem GM4 follows from the displayed assumptions for the actual critical three-dimensional nearest-neighbor Ising covariance. The change of width, memory differential inequality, density coefficient approaching 1/4, accumulated drift bound, and the regular-variation inverse moment are correct.

The main source dependency GM16 has the right hypotheses at the prescribed critical free state. This review also supplies a short, fully legitimate derivation of the off-axis gradient estimate used in Duminil-Copin--Panis's proof. It uses a positive quadratic smear, avoiding any need to assert positivity of a spectral measure for a single off-axis matrix entry. That dependency clarification should be retained with the source record.

The result does not prove all-tail variance growth without its additional regular-variation hypothesis. It does not show convergence of a slowly varying amplitude, identify a non-Gaussian law, or establish a full field limit.

## 2. Exact Gaussian identities and the derivative bound

In this section H, I, and K denote the author's calligraphic quantities.

Square completion is exact:

\[
|x|^2+|x-z|^2=2|x-z/2|^2+|z|^2/2.
\]

The Fourier coefficients of the lattice Gaussian centered at z/2 are

\[
\pi^{3/2}N^3e^{-\pi^2N^2|m|^2}e^{-\pi i m\cdot z}
=\pi^{3/2}N^3e^{-\pi^2N^2|m|^2}(-1)^{m\cdot z}.
\]

This checks GM9--GM11, including the sign and all powers of N. It also checks that the actual pair displacement law differs from pi_N by a uniform relative error, not merely a weak comparison. Since N/sqrt(1+|z|^2) is at most N, the absolute inverse-radius error is indeed O(N exp(-cN^2)).

For s=N^2 the positive covariance spectral measure gives

\[
H_{\sqrt s}=(4\pi)^{3/2}s^{3/2}
\int_{\mathbb T^3}\sum_{m\in\mathbb Z^3}
e^{-s|p+2\pi m|^2}\rho_G(dp).
\]

The prefactor in GM12 is correct. The measure obtained by pushing forward rho_G times counting measure under |p+2pi m|^2 is locally finite: every bounded energy window permits only finitely many lattice indices, uniformly in the torus point. Its Laplace transform and every derivative are finite at positive s, because a smaller positive exponential parameter absorbs each energy power.

Thus the logarithmic derivative of H is at most 3. The real-space positive sum makes that derivative nonnegative. Direct differentiation gives

\[
h_N=\mathbb E_{\pi_N}|x|^2/(2N^2),\qquad 0\le h_N\le3.
\]

There is no spectral density assumption and no omitted Poisson term in this deduction.

For the error e_N=pi_N(delta_N), its derivative is the sum of pi_N(dot delta_N) and Cov_pi(delta_N,|x|^2/(2N^2)). The covariance has absolute value at most 2 sup|delta_N| h_N, hence at most 6 sup|delta_N|. This verifies the differentiated exponentially small error and GM15.

## 3. The native critical inequality and radial comparisons

The primary theorem used is Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.3, equation (1.13). Its d=3, beta=beta_c specialization is exactly GM16 after fixed constants are absorbed. The paper's model is the limit of free finite volumes, and its sharp length is infinite at criticality. Consequently the constant-factor enlargement of widths in this application stays inside the theorem's range.

The reviewer reread the full Ising proof in Sections 2.1--2.2, together with Theorem 1.3 and its derivation from Theorem 1.2. The reflected-path switch preserves the folded total multigraph and toggles the two reflected sources. The random-domain calculation retains both source and vacuum partition functions before their cancellation; only afterwards is the remaining domain enlarged by GKS. These features are essential. A probability-level replacement of the random domain before cancellation is not used here.

The elementary comparison from GM16 to GM5 checks as follows.

* On the cube of radius floor(n/3), MMS gives G(x) at least q(n); the Gaussian has a fixed positive lower bound. This yields q(n) at most C H_N/N^3 for n=floor(N).
* On the cube of radius 4n, the Gaussian again has a fixed positive lower bound, so chi_(4n) is at most C H_N.
* For the block j=3r,3r+1,3r+2, monotonicity gives a contribution to J at most C(r+1)q(3r). The infinity-norm shell of radius r contains 24r^2+2 sites. Its G values are at least q(3r), and its inverse-radius weight is at least a fixed multiple of 1/(r+1). For the needed r at most 4n/3+1 the Gaussian factor is bounded below. These shells control J_(4n) by C K_N. The r=0 block is bounded by 9 and is covered by the x=0 term of K_N.

Therefore

\[
1\le C\frac{H_N}{N^3}(H_N+NK_N)
=C\frac{H_N^2}{N^3}(1+I_N).
\]

This is GM5, with no pointwise power law assumption.

Jensen's lower bound I_N at least 1/sqrt(7) is correct because u to (1+u)^(-1/2) is convex and pi_N(|x|^2) is at most 6N^2. The elementary upper bound I_N at most N then yields H_N at least cN. The concentration assertion in GM20 is precisely for the inverse-radius reweighting vartheta_N. No concentration of pi_N itself follows from that argument.

### 3.1 A source-level clarification for the off-axis gradient estimate

Duminil-Copin--Panis's footnote 4 describes a positive spectral measure directly for G((k,x_perp)). The positive spectral representation in Aizenman--Duminil-Copin, Proposition 5.3, is a representation of quadratic transverse smears. It is unnecessary to interpret the off-axis entry itself as a positive Laplace mixture.

Here is a complete replacement for the step actually needed. Fix a transverse displacement a and let

\[
u_k=G((k,0)),\qquad v_k=G((k,a)),\qquad w_k=u_k+v_k.
\]

The transverse observable A=sigma_0+sigma_a has

\[
\frac12\mathbb E[A_0A_k]=w_k.
\]

Consequently there is a finite positive measure mu on [0,1] with

\[
w_k=\int_0^1\lambda^k\,\mu(d\lambda).
\tag{R1}
\]

For clarity, this needed statement has a direct finite-Ising proof. Take a finite transverse box with free boundary. The axial transfer matrix has the form D B D, where D is a positive diagonal matrix and B is the tensor product, over transverse sites, of the two by two matrices

\[
\begin{pmatrix}e^\beta&e^{-\beta}\\ e^{-\beta}&e^\beta\end{pmatrix}.
\]

Their eigenvalues are 2cosh(beta) and 2sinh(beta), both positive for beta>0. The transfer matrix is therefore positive definite; its entries are strictly positive, so its largest eigenvalue lambda_max is simple with a positive eigenvector psi. Taking the two axial ends to infinity gives

\[
\frac12\langle A\psi,(T/\lambda_{\max})^k A\psi\rangle.
\]

Its spectral measure is positive on [0,1] and has mass at most 2, since |A| is at most 2. Enlarge the transverse free box. The relevant two-point functions increase to the prescribed free-volume correlations; finite subsets are exhausted by the rectangular boxes. A subsequential weak limit of the positive measures on [0,1] represents their limiting moments. Translation and reflection symmetry turn the limiting half quadratic form into w_k. This proves (R1) directly in the same state.

This argument uses the actual mass w_0=1+G((0,a)), rather than the stronger printed mass estimate (A.21) in that appendix. Only positivity and finiteness are needed.

For every integer k at least 1 and every lambda in [0,1],

\[
k\lambda^k(1-\lambda)\le 2\lambda^{\lfloor k/2\rfloor}.
\]

Indeed, after factoring out lambda^floor(k/2), the remaining power is at least k/2, and the maximum of lambda^m(1-lambda) is at most 1/(m+1). Hence

\[
w_k-w_{k+1}\le \frac2k w_{\lfloor k/2\rfloor}.
\]

MMS gives u_k-u_(k+1) at least zero and v_j at most u_j. It follows that

\[
v_k-v_{k+1}
\le w_k-w_{k+1}
\le\frac4k q(\lfloor k/2\rfloor).
\tag{R2}
\]

If x_1 exceeds floor(n/2), sum (R2) from k=x_1 to 2n-x_1-1. Every denominator is at least a fixed multiple of n, and every q factor is at most q(floor(n/4)). The result is

\[
G(x)-G(\mathcal R_nx)
\le C\frac{|x-\mathcal R_nx|}{n}q(\lfloor n/4\rfloor),
\]

which is exactly the bound needed for Duminil-Copin--Panis (1.17). Theorem 1.3 and GM16 therefore have a valid proof path with the quadratic positivity input. This clarification does not assert failure of the theorem.

## 4. Exact memory and its differential inequality

In the gamma integral for K_N set

\[
R=(N^{-2}+4s)^{-1/2},\qquad
u=R/N,\qquad s=(u^{-2}-1)/(4N^2).
\]

The Jacobian is

\[
s^{-1/2}|ds|=\frac1N\frac{du}{u^2\sqrt{1-u^2}}.
\]

Multiplication by N/H_N gives precisely GM22. In the R variable,

\[
s^{-1/2}|ds|=
\frac{dR}{R^2\sqrt{1-R^2/N^2}},
\]

checking GM25. The factor exp(-1/(4R^2)) controls the fixed head R<1; H_R at most H_1 and N at least 2 make that estimate uniform.

For R=e^(t-s), the factor H_R dR/R^2 divided by e^(t/2) becomes

\[
e^{-s/2}y(t-s)\,ds.
\]

This verifies the memory kernel in GM26. On 0<s<1, the bound on the logarithmic derivative of y gives y(t-s) at most e^(3s/2)y(t), and the remaining singularity is integrable. On s at least 1 the square-root denominator is uniformly bounded away from zero. Thus GM27 follows with fixed constants.

The exact relation between the critical inequality and the memory is

\[
\frac{H_N^2}{N^3}(1+I_N)
=y(t)^2+y(t)\frac{K_N}{N^{1/2}}.
\]

The upper bound on K_N/N^(1/2) then gives y(y+Z) at least a fixed c_0. The direction of this insertion is correct: a lower bound on a quantity and an upper bound on that same quantity imply the stated lower bound for y(y+Z). No memory term can be dropped from this conclusion.

## 5. Density coefficient and barriers

The memory satisfies Z'=y-Z/2 exactly. The head z_0 at least y(0)/2 ensures R=2Z-y initially nonnegative, while

\[
R'=2y-Z-y'\ge y/2-Z=-R/2.
\]

Hence Z is at least y/2 and (log Z)' is at most 3/2 at every nonnegative t.

If Z is at most sqrt(c_0)/2 on the tail where y(y+Z) is at least c_0, then y is at least sqrt(c_0)/2. Thus Z' is at least sqrt(c_0)/4. This gives a finite-time entrance above the fixed barrier and prevents a later downward crossing. The lower bound on log Z used in the occupation argument is therefore uniform in the final time.

On y<eta, one has

\[
yZ\ge c_0-\eta^2,\qquad
(\log Z)'=\frac{y}{Z}-\frac12
\le\frac{\eta^2}{c_0-\eta^2}-\frac12=-b_\eta.
\]

The required condition eta^2<c_0/3 is exactly equivalent to b_eta>0. Integration yields

\[
\liminf_{T\to\infty}
\frac{|\{t\in[t_1,T]:y(t)\ge\eta\}|}{T-t_1}
\ge\frac{b_\eta}{3/2+b_\eta}.
\]

This ratio tends to 1/4 as eta tends to zero. At eta^2=c_0/9 it equals 1/5. Thus the coefficient and example in GM36 are both correct. The quantifiers in GM4 are also correct: a different fixed threshold may be chosen for every rho<1/4. The proof does not supply a single positive threshold with density at least 1/4.

## 6. Accumulated exponent deficit

The supremum D_delta is finite, attained, and at least 1 because its domain is the compact interval [1,N]. On uN at least 1, its defining bound makes the inverse-radius integrand at most

\[
D_\delta(N)\frac{u^{\delta-1}}{\sqrt{1-u^2}},
\]

which is integrable exactly for delta>0. The fixed smaller-width head is O(N/H_N), and the established lower bound H_N at least cN absorbs it. Therefore I_N at most C_delta D_delta(N) is justified.

Because D_delta is at least 1, the additive 1 in GM5 can also be absorbed into C_delta D_delta. This gives GM39 without a missing subtractive constant.

The identity

\[
\log D_\delta(N)=
\sup_{1\le R\le N}
\int_{\log R}^{\log N}(1+\delta-h_{e^u})\,du
\]

is exact. Substitution h=2k-3+exponentially small error and division by 2 yield the coefficient 2+delta/2-k in GM41. The integrated error is uniformly bounded for all lower endpoints R at least 1.

The limiting consequence GM42 follows by contraposition. If liminf k is greater than 2, then h is at least 1+delta on a tail for some delta>0. This controls all ratios between widths in that tail and makes the fixed earlier-width head vanish. The inverse-radius moment is uniformly bounded, so GM5 gives the all-tail N^(3/2) lower bound for H. This excludes a sequence with H/N^(3/2) tending to zero.

Neither GM41 nor GM42 implies convergence or monotonicity of k.

## 7. Regular variation and the singular moment

The positive radius variable

\[
X_N=|x|^2/(4N^2)\quad\hbox{under }\pi_N
\]

has mean h_N/2 at most 3/2. It is therefore tight. Regular variation identifies each subsequential Laplace transform with (1+s)^(-alpha/2), the unit-rate gamma law of shape alpha/2. The uniqueness argument by the map X to exp(-X) and polynomial approximation on [0,1] is valid, including the total mass.

For every fixed r>0, the bounded test function exp(X) times the indicator of X at most r^2/4 has a single discontinuity, which has zero gamma probability. Consequently

\[
\frac{M(rN)}{H_N}
\longrightarrow\frac{r^\alpha}{2^\alpha\Gamma(1+\alpha/2)}.
\]

This is a statement about cumulative Euclidean radial mass. It gives no angular or pointwise asymptotic.

Weak convergence alone would not justify the inverse-radius moment. The author instead proves the required uniform small-width estimate directly. Choose epsilon between 0 and alpha-1. The dyadic inequality for H_R/H_(2R), iterated only at widths at least R_0, gives

\[
H_{uN}/H_N\le C_\epsilon u^{\alpha-\epsilon}
\quad (R_0\le uN\le N).
\]

The last dyadic comparison costs only one fixed factor. Since alpha-epsilon>1, the resulting majorant u^(alpha-epsilon-2)/sqrt(1-u^2) is integrable. The fixed head uN<R_0 is O(N/H_N) and tends to zero. Dominated convergence in the exact memory formula is therefore valid. The beta integral is

\[
\frac1{\sqrt\pi}\int_0^1
\frac{u^{\alpha-2}}{\sqrt{1-u^2}}\,du
=\frac{\Gamma((\alpha-1)/2)}{2\Gamma(\alpha/2)}.
\]

The condition alpha>1 is needed for precisely this integrability. The additive 1 inside sqrt(1+|x|^2) has not been silently removed.

The uniformly bounded inverse moment forces H_N at least cN^(3/2) on the entire tail. Regular variation then excludes alpha<3/2, allows alpha=3/2 with a slowly varying factor bounded away from zero, and gives H_N/N^(3/2) tending to infinity for alpha>3/2. All these statements follow by the same elementary dyadic comparison. The endpoint does not imply convergence or an upper bound for the slowly varying factor.

## 8. Reading record and final boundary

Read completely in this review:

* the author draft, GM1--GM46 and its source/limitation sections;
* the own-unit Gaussian variance spectral coercivity proof;
* Duminil-Copin--Panis, arXiv:2404.05700v2, the state prescription, critical sharp-length statement, Theorems 1.2, 1.3, and 1.5 with their displayed derivations, and the complete Ising proof in Sections 2.1--2.2;
* Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 5.1, Proposition 5.3 with its discussion, the proof of Proposition 5.9, and the complete transfer-matrix derivation in Appendix A.3.

Primary URLs:

https://arxiv.org/html/2404.05700v2

https://arxiv.org/html/1912.07973v4

No simulation or test field is needed for this review. The finite transfer calculation above verifies an input in the actual free Ising state and is not an alternate-model argument.

The recurrence conclusion is a substantive unconditional variance restriction. The additional conditional restriction alpha at least 3/2, or Delta at most 3/4, agrees with the already known Duminil-Copin--Panis axial-exponent bound while replacing an axial exponent hypothesis by Gaussian variance regular variation. It must not be advertised as a new numerical critical-exponent estimate.

The fixed pure-power amplitude and full-sequence law obligations remain open. The review approves the author's separation of those obligations from the claims proved here.
