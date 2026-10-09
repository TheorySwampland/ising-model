# Nonauthor review of strict magnetic elasticity and the separation budget

Unit **Ising 3.3.8**, batch 06. Reviewer: interface06.
Date: 2026-10-09 UTC.

**Verdict: PASS.** The complete frozen
[magnetic-dissipation-batch-06.md](../work/magnetic-dissipation-batch-06.md)
was read in bounded ranges covering all 510 LF lines, including MD1--MD33,
the source record and the matrix-attempt boundary. Its exact object is
20,698 bytes, SHA256
6288218b8ab8195aafd87e2b52d85ca0d0858368af94e8d0d31bb3251a54b7e2.
No mathematical change is requested. The PASS applies to this exact
version and its stated original-model scope.

The reviewer did not participate in the sixth-to-fourth root ratio,
strict elasticity derivation, or the subtraction of finite- and zero-field
scale responses. The parallel interface06 work on actual grid prediction
is not a premise of MD. Root's earlier suggestion of the physical-drift
problem and the single-field matrix candidate is recorded by the author;
it is not represented here as a separate independent proof.

## 1. Input read and the scope of this review

The repository AGENTS.md, ENTRY.md, input/problem.md and input/README.md
were read completely; AGENTS2.md was not read. The full original problem
retains the exact critical free state, one fixed power and constant,
all-real-mesh strong S' law and Schwartz mixed moments, non-Gaussianity,
all OS/clustering requirements, smooth separated kernels, and full
Möbius/SCT covariance. MD does not claim that target is closed.

The direct antecedents were read to the extent actually adopted:

| Antecedent | Reading and use |
| --- | --- |
| physical-source-drift-batch-05.md | Complete Sections 1--2, through PF14: original source convention, scalar paired product, Fisher/pressure/entropy identities and uniform finite-strength comparisons |
| magnetic-center-virial-batch-05.md | Complete Section 2.3 and Sections 3--6, through MC35: exact theta-four center remainders, physical virial, reference sign, relative error, and ordered fourth-mark coefficient |
| review-physical-source-drift-batch-05.md | Complete 178-LF, 15,091-byte review, SHA256 047f61c09bdae1232bc450d12bad9f0596d3e87a9176e07e539586b4b332bbe1 |
| review-magnetic-center-virial-batch-05.md | Complete 366-LF, 16,086-byte review, SHA256 34559187088ea9283ded3eea4c9d6d5092ef44b30649c74d3a17ee3b3fb78e28 |

The old cell-pressure transfer and complex-center construction were not
rerun as new mathematics. Their existing full reviews were read, and the
precise identities and remainders actually used by MD were checked in the
frozen originals. The new derivation below is independently reconstructed,
not inferred from the older PASS labels.

## 2. The scalar roots and the sixth cumulant

The positive summable Gaussian probe is bounded at every fixed L. The
adopted fixed-source product has no extra Gaussian quadratic factor:

\[
 M_L(z)=\prod_j(1+\lambda_jz^2),\quad
 v_L=2\sum_j\lambda_j,\quad
 \delta_L=12\sum_j\lambda_j^2.
\]

Reading the sixth Taylor coefficient of its logarithm gives

\[
 \kappa_6(X_L)=6!\left(\frac13\sum_j\lambda_j^3\right)
 =240\sum_j\lambda_j^3,
\]

so xi=kappa_6/(20 delta) in MD7 has the correct factor. The series are
absolutely summable since every lambda is at most v_L/2. Cauchy--Schwarz
applied to lambda^{3/2} and lambda^{1/2} gives

\[
 \xi_L\ge\frac{\sum_j\lambda_j^2}{\sum_j\lambda_j}
 =\frac{\delta_L}{6v_L}.
\]

The same ratio is a lambda^2-weighted average of lambda, at most
max lambda<=sqrt(delta/12). Thus MD8 and
kappa_6>=(10/3)delta^2/v are correct. The strict positivity here is at
each finite scale; it does not imply a uniform critical fourth-defect
floor.

## 3. Both strict elasticity constants

For q=lambda theta^2, the pressure root contribution is
r(q)=q-log(1+q). The entropy contribution follows directly from
E=theta R_theta-R:

\[
 e(q)=2qr'(q)-r(q)=\frac{2q^2}{1+q}-q+\log(1+q).
\]

The derivatives used by the author are

\[
 r'=q/(1+q),\quad e'=q(3+q)/(1+q)^2,
 \quad e''=(3-q)/(1+q)^3.
\]

The possible sign change of e'' at q=3 causes no difficulty: the proof
does not assume e is convex at all strengths. On 0<=q<=Q_A, integrating
r' and e' gives exactly MD11. In particular
(3+q)/(1+q)^2 is decreasing and remains between
3/(1+Q_A)^2 and 3.

For d_f=4f-2qf', independent differentiation gives

\[
 d_r'=2q^2/(1+q)^2,\qquad
 d_e'=2q^2(5+q)/(1+q)^3.
\]

Both vanish on integration at q=0 and are positive for q>0. Their lower
integral constants are respectively 2/[3(1+Q_A)^2] and
10/[3(1+Q_A)^3], multiplying q^3; the upper constants are 2/3 and 10/3.
Dividing the summed lower numerators by the summed upper denominators,
and conversely, produces

\[
 \frac{4\theta^2\xi_L}{3(1+Q_A)^2}
 \le\mathfrak g_R\le
 \frac{4(1+Q_A)\theta^2\xi_L}{3},
\]
\[
 \frac{20\theta^2\xi_L}{9(1+Q_A)^3}
 \le\mathfrak g_E\le
 \frac{20(1+Q_A)^2\theta^2\xi_L}{9}.
\]

Thus the entropy coefficient differs from the pressure coefficient as
stated; neither has been copied from the other. MD16 follows with
constants depending only on the fixed A and the inherited v^*. The
division by F uses theta nonzero. The extension of g_F to zero is zero,
which agrees with its theta^2 bounds. No tensor sign for a general
signed source is inferred from this positive scalar root calculation.

## 4. The positive production in the physical-scale equation

The exact MC remainder equations are

\[
 (\partial_t+k_L\theta\partial_\theta-3)R=I+\mathcal B,
\]
\[
 (\partial_t+k_L\theta\partial_\theta-3)E
 =W-I+\mathcal A/2-\mathcal B.
\]

The displayed A and B are concrete center expressions, each
O_A(theta^4 exp(-c_A L)). Their fourth Taylor coefficient gives
delta_t+(4k-3)delta=3T_4+O_A(exp(-c_A L)), using the same ordered pair
and repeated-label convention as MD5. In particular q_4=3T_4/delta is
correct, not T_4/delta or another pair-count factor.

Dividing the first two equations by their respective F and adding
4k-3 yields exactly

\[
 \partial_t\log(\Gamma_L^4L^{-3}F)
 =q_F+k_L(4-\theta F_\theta/F)+\varepsilon_F.
\]

The sign of the magnetic term is positive. The original psi was already
fixed nonnegative and radially nonincreasing, so k_L>=0; no new favorable
normalizer is selected for this step. The entrywise GHS consequence
0<=I<=W/2 gives both q_R and q_E nonnegative. A PSD property of H is not
required.

The denominator F>=c_A delta theta^4 cancels the theta^4 in its exact
center remainder. The already proved delta>=cL^{-12} then absorbs the
remaining polynomial into a weaker exponential. The fourth-coefficient
error is handled in the same way. This checks MD20 uniformly as nonzero
theta approaches zero. No value-only O-bound has been differentiated.

Integrating and retaining the strict lower elasticity bound gives MD21
with the positive exponent
c_A theta^2 integral_L^M k_u xi_u du/u. The factors
(M/L)^3 and (Gamma_L/Gamma_M)^4 have the correct direction. Since the
integrable error is bounded by C_A exp(-c_A L) independently of M, there
is no hidden fixed-scale-ratio restriction. MD22 is the exact same
equation with its accumulated error bounded. Its endpoint logarithm
can grow, so this is not a finite dissipation integral over the full
half-line.

## 5. Subtracting zero field and the endpoint sign

From the single-root pressure and entropy bounds,

\[
 (1+Q_A)^{-1}\le B_R\le1,\qquad
 (1+Q_A)^{-2}\le B_E\le1.
\]

These estimates are independent of L and remain true even when delta
is small. The constants 24 and 8 in their definitions are the correct
fourth Taylor normalizations. Subtracting the delta equation cancels
both Gamma^4 and L^{-3}, giving

\[
 D\log B_F=q_F-q_4+k\mathfrak g_F+\varepsilon_F-\varepsilon_4.
\]

Rearrangement and integration therefore give

\[
 \int_L^M(q_4-q_F)\,d\log u
 =\int_L^M k\mathfrak g_F\,d\log u
  +\log(B_{F,L}/B_{F,M})
  +\int_L^M(\varepsilon_F-\varepsilon_4)\,d\log u.
\]

This independently checks the endpoint sign in MD26. The interval for
log B_F has diameter j_F log(1+Q_A), with j_R=1 and j_E=2. Its two
endpoint values therefore differ by at most that diameter, not twice
that amount. This proves the stated scale-ratio-independent MD27 bound.
It bounds a signed accumulated quantity, not the integral of its absolute
value or convergence of B_F itself.

MD28 follows by retaining the lower strict elasticity term and allowing
the adverse endpoint and exponential error signs. In MD29, the condition
delta_u>=delta_0 is needed at **every real u in the full interval**. Under
that condition xi_u>=delta_0/(6v^*) and k_u>=0, so
integral k xi>=delta_0 log(Gamma_M/Gamma_L)/(6v^*). A positive-defect
subsequence cannot be substituted for this interval hypothesis.

The same one-sided estimate implies MD30 after replacing q_4-q_F by its
positive part. On a tail with a positive defect floor, log Gamma diverges
because Gamma_L^2>=sum_x psi(x/L)^2>=cL^3. Consequently positive-part
integrability would contradict a persistent positive-defect branch.
The author correctly states that this integrability is unproved. The
fixed-strength derivative MD31 still contains the opposite-signed
normalizer term -k theta^2 S; the additive balance does not pay it.

The hypothetical stationary-regime calculation is algebraically
consistent: q_4=4kappa-3 and q_F=kappa(theta F_theta/F)-3, giving
q_4-q_F=kappa g_F. It is not offered as an independently constructed
scale-invariant Ising field.

## 6. The matrix attempt and its actual verification status

The exact one-field identity MD32 follows from spin flip and
e^{h sigma_z}=cosh(h)+sigma_z sinh(h). Even two-spin moments are unchanged
by this tilt, and its mean vector is tanh(h)G_{.z}; hence the covariance
loss is the stated PSD rank-one matrix. It supplies no step for increasing
a field on an already inhomogeneous positive background.

The two-spin signed-field example MD33 was reconstructed without a
program. With t=tanh J=1/2 and field parameters (u_1,u_2)=(1/2,-1/2),
the normalized four-state expansion gives

\[
 E\sigma_1=2/7,\quad E\sigma_2=-2/7,\quad
 E\sigma_1\sigma_2=2/7.
\]

Thus C has diagonal 45/49 and off-diagonal 18/49, and G-C has diagonal
8/98 and off-diagonal 13/98. Its value on (1,-1) is -5/49. This defeats
the arbitrary-signed-field Loewner assertion while saying nothing by
itself about the positive-field candidate.

The entire exploratory program and saved record were read, without
execution:

| File | Bytes / LF | SHA256 |
| --- | --- | --- |
| magnetic_matrix_exploration.py | 7,737 / 193 | 92fa59f60de0fd6a923cea82682bacc19df95331982dae107cf3100154aaad87 |
| magnetic-matrix-exploration-result.json | 3,290 / 64 | a6c68d6f3f576e77e81b47830100d57ee22ed0c50e2f887868fe60e6b88a43e8 |

The recorded 2,736 exact deficit matrices and 10,368 exact third-cumulant
matrices agree with the displayed graph/field parameter counts. The
centering and Fraction Schur elimination have the stated meaning. The
2,000 floating configurations lead to 14,000 matrix eigenvalue calls;
their -1e-9 threshold is a screen, without interval certification. The
source explicitly says the consolidated program was saved after its
three inline explorations and not rerun. No new execution is inferred
from its existence, and none of these counts is certification of MD's
positive theorems or of a universal matrix claim.

The source boundary was independently checked at the accessible primary
pages:

- [Sylvester, 1983 publisher abstract](https://link.springer.com/article/10.1007/BF01009750): the accessible abstract presents joint magnetization concavity as a conjecture with partial results and a numerical survey; the subscription full text was not read.
- [Lynn--Lee, 2018 original PDF](https://cdn.aaai.org/ojs/11333/11333-13-14861-1-2-20201228.pdf): model (1), Conjecture 2 and the explicitly conditional Theorem 3 were read directly. The conjecture requires nonnegative couplings and nonnegative biases. No TAP or optimization result is adopted.
- [Monroe, 1980 publisher abstract](https://link.springer.com/article/10.1007/BF01011371): the accessible statement does not identify the full counterexample hypotheses. It was not used to certify a positive-field counterexample.

These checks support the author's version-specific and logical account,
not an exhaustive assertion about the theorem's status in 2026. The fresh
peer raw-even-posterior-and-source-hessian.md is explicitly a scope-only
author intake. This reviewer did not read its deeper dependency chain,
because no theorem from it is a premise of MD.

## 7. Final scope and no-revision record

The supported new results are the actual sixth/fourth ratio bounds,
uniform strict magnetic elasticity, the positive correction to the
all-real-scale comparison, and the bounded-endpoint additive separation
constraint. Every finite-strength statement keeps the original Gamma_L
and fixed theta; the positive-defect interval statement declares its
additional hypothesis.

The review found no change needed in the frozen manuscript. No new
mathematical program or old checker was run for this review. The parallel
interface checker belongs to its separate author branch and is not part
of this PASS. No source file, previous proof, or exploratory result was
modified. The incomplete pure-power, non-Gaussian full-sequence conformal
target remains clearly separated from the results reviewed here.
