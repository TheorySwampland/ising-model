# Actual fixed-count queries preserve Lee–Yang structure and separate their Gaussian root mass

Unit: **Ising 3.3.8**. Batch 09. Author: **root / Lacia**.
Date: 2026-10-09 UTC. Status: complete author proof, awaiting nonauthor review.

The observation is the fixed-count importance sampler of RQ08, on the original
critical free zero-field nearest-neighbor Ising configuration. Locations are
independent of that configuration; repeated locations return the same spin.
No auxiliary Ising interaction is introduced.

The new interface is exact Lee–Yang preservation at every finite query count,
and a quantitative estimate for the complete variance-weighted zero measure.
At the inverse-correlation sampling budget, the explicitly known sampling
variance contributes mass at normalized zero. This mass can be separated
from the unknown original zero measure. The estimate is uniform at each
physical scale; it does not prove that the original measure converges as
that scale grows. A separate exact calculation shows that Poissonizing the
query count destroys the global Lee–Yang property.

The polynomial mechanism is classical Jensen–Pólya–Schur theory. In
particular, O'Sullivan, *Zeros of Jensen polynomials and asymptotics for the
Riemann xi function*, Section 3.1, Theorem 3.1 and its proof, gives the
differential-operator argument used below:
[author PDF](https://fsw01.bcc.cuny.edu/cormac.osullivan/Research/xi-revised.pdf).
Dimitrov, *Lee–Yang measures and wave functions*,
[arXiv:1311.0596v1](https://arxiv.org/pdf/1311.0596), Section 3.1, Lemma 1,
and the moment formulas in Section 3.3 give the direct Lee–Yang/Jensen
antecedent. Neither this classical mechanism nor the RQ sampling order is
claimed as new. The orthogonal-polynomial assertions of Dimitrov are not
used: their infinite-support moment hypotheses would require separate
checking for a finitely supported law.

## 1. Original normalized source and the actual record

Write \(\mu_0=\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\), and let
\(a_x\ge0\) be nonzero, summable, with
\[
 X=\sum_xa_x\sigma_x,\qquad E_0X^2=1,\qquad
 B=\sum_xa_x\ge1,\qquad F(z)=E_0e^{zX}.
 \tag{QZ1}
\]
The normalization in QZ1 is a scalar research normalization, not a proposed
replacement of the fixed pure power required by the original problem.
The already reviewed bounded-source Lee–Yang product MR2 and the
zero-field Gaussian domination give
\[
 F(z)=\prod_{j\ge1}(1+\lambda_jz^2),\qquad
 \lambda_j>0,\quad \sum_j\lambda_j=\tfrac12,\qquad
 E_0e^{uX}\le e^{u^2/2}\quad(u\in\mathbb R).
 \tag{QZ2}
\]
All roots are counted with multiplicity. There is no Gaussian exponential
at this fixed bounded source. An atom at zero in a limit of weighted root
measures remains allowed.

Choose independent locations \(J_1,\ldots,J_N\) with
\(\pi_x=a_x/B\), independent of the original configuration, where
\(N\ge1\) is a deterministic integer. Sites with \(a_x=0\) are absent
from this probability. Define
\[
 U_N=((J_\ell,\sigma_{J_\ell}))_{\ell=1}^N,\qquad
 Z_N=\frac BN\sum_{\ell=1}^N\sigma_{J_\ell},\qquad v_N=\frac{B^2}{N}.
 \tag{QZ3}
\]
The count refers to draws; caching repeated locations uses at most \(N\)
distinct original spin queries. Conditional on the complete configuration,
the queried signs are independent with mean \(X/B\). This independence
comes from the locations and does not assert independence of fixed Ising
spins. In particular the exact formulas are
\[
 \begin{split}
 E_J(Z_N\mid\sigma)&=X,\\
 E_{0,J}Z_N^2&=1+v_N-\frac1N,\\
 F_N(z):=E_{0,J}e^{zZ_N}
 &=E_0\!\left[\cosh(Bz/N)+(X/B)\sinh(Bz/N)\right]^N .
 \end{split}\tag{QZ4}
\]
The conditional Hoeffding estimate of RQ6 gives
\[
 E_{0,J}e^{uZ_N}\le \exp\{(1+v_N)u^2/2\}.
 \tag{QZ5}
\]
These statements are on the prescribed infinite state. Summability makes
\(X\) a bounded variable and all conditional formulas literal; no growing
volume/source/query limit has been interchanged.

## 2. Finite-count Lee–Yang preservation

For an entire \(F\), set
\[
 \mathcal J_N(F;t)=\sum_{k=0}^N{N\choose k}F^{(k)}(0)t^k
                 =E_0(1+tX)^N.
 \tag{QZ6}
\]
The second equality uses the bounded original variable in QZ1. Odd
coefficients vanish.

### Theorem QZ1

For every source QZ1 and every integer \(N\ge1\), the entire function
\(F_N\) has only imaginary zeros. It has the product
\[
 F_N(z)=\prod_{j\ge1}(1+\lambda_{N,j}z^2),\qquad
 \sum_j\lambda_{N,j}=\frac{1+v_N-1/N}{2}.
 \tag{QZ7}
\]

**Proof.** First recall the relevant elementary part of Jensen's theorem.
If a real polynomial \(P\) has real roots, then \(P'-rP\) has real roots
for every real \(r\). For simple roots \(y_i\), use
\(P'/P=\sum_i(x-y_i)^{-1}\): on every gap this is strictly decreasing
from \(+\infty\) to \(-\infty\), and for \(r\ne0\) the remaining solution
lies in the appropriate outer interval. For \(r=0\) use Rolle's theorem.
Approximation handles repeated roots. Factoring a real-rooted polynomial
\(H\) therefore shows that \(H(D)x^N\) is real-rooted or zero.

For \(H_M(z)=\prod_{j\le M}(1-\lambda_jz^2)\), QZ2 gives
\(H_M\to F(i\,\cdot)\) locally uniformly. Their derivatives of every fixed
order converge. Moreover
\[
 H_M(D)x^N=x^N\mathcal J_N(H_M;1/x).
\]
The leading coefficient is one, so these polynomials are not zero.
Taking coefficients to the limit and then reversing the polynomial shows
that \(\mathcal J_N(F;i t)\) has only real zeros. Its constant term is one;
degree loss causes no finite nonreal zeros. Thus
\(\mathcal J_N(F;t)\) has only imaginary zeros. This is precisely the
classical Jensen argument cited above, including the odd-\(N\) case.

QZ4 now gives the exact identity
\[
 F_N(z)=\cosh(Bz/N)^N\,
        \mathcal J_N\!\left(F;\frac{\tanh(Bz/N)}B\right).
 \tag{QZ8}
\]
For \(\operatorname{Re}z\ne0\), the first factor is nonzero and
\(\operatorname{Re}\tanh(Bz/N)\ne0\); indeed its real part has the sign
of \(\operatorname{Re}z\). Hence the polynomial factor is nonzero too.
The apparent singularities on the imaginary axis in QZ8 are removable
by the original polynomial expression QZ4. Nothing about their
multiplicities is needed.

Finally \(Z_N\) is symmetric and bounded by \(B\). Its generating function
is even, equals one at zero, and has exponential type at most \(B\).
The paired Hadamard product for an even entire function of order at most
one gives QZ7, exactly as in the reviewed bounded-law argument underlying
MR2: pair the roots \(i\alpha,-i\alpha\), whose reciprocal squares are
summable; evenness removes the remaining linear exponential. No quadratic
exponential is allowed by exponential type. Differentiation at zero
identifies the sum using QZ4. \(\square\)

The theorem concerns the zero-source law of the actual statistic \(Z_N\).
It does not identify a tilt by \(Z_N\) with the actual Ising tilt by \(X\).
RQ10's comparison between those experiments remains a separate estimate.

## 3. Uniform complex error at the inverse-correlation budget

### Theorem QZ2

Fix \(c_0>0\). For every \(A<\infty\) there is \(C_{A,c_0}<\infty\),
independent of the source, \(B\) and \(N\), such that, whenever
\(N\ge c_0B^2\),
\[
 \boxed{\ \sup_{|z|\le A}
 \left|F_N(z)-e^{v_Nz^2/2}F(z)\right|
 \le \frac{C_{A,c_0}}{N}.\ }
 \tag{QZ9}
\]
The known \(v_N\) is used at its actual finite value; no limiting ratio
or subsequence is required.

**Proof.** Put \(w=Bz/N\) and \(m=X/B\). For \(N\) above a constant
depending only on \(A,c_0\), \(|w|\le A/\sqrt{c_0N}\) is small.
The logarithms defined near one then give
\[
 \begin{split}
 N\log(\cosh w+m\sinh w)
 &=N\log\cosh w+N\log(1+m\tanh w)\\
 &=zX+\frac{v_Nz^2}{2}+R_N(X,z).
 \end{split}\tag{QZ10}
\]
Taylor's inequalities on one fixed small complex disk imply
\[
 \begin{split}
 |N\log\cosh w-Nw^2/2|&\le C N|w|^4,\\
 |N\log(1+m\tanh w)-Nmw|
 &\le C N\bigl(|m||w|^3+m^2|w|^2\bigr).
 \end{split}
\]
Since \(v_N\le c_0^{-1}\), these estimates give
\[
 |R_N(X,z)|
 \le \frac{C_{A,c_0}}N(1+|X|+X^2).
 \tag{QZ11}
\]
The same bound and \(|X|\le B,\ B^2/N\le c_0^{-1}\) give a uniform
constant upper bound for \(|R_N|\). Consequently
\[
 |e^{R_N}-1|\le \frac{C_{A,c_0}}N(1+|X|+X^2).
\]
Multiplication by \(\exp(zX+v_Nz^2/2)\) and averaging proves QZ9:
QZ2 bounds \(E e^{A|X|}(1+|X|+X^2)\) by a constant depending only on
\(A\). For example apply Cauchy–Schwarz and the sub-Gaussian fourth
moment bound. When \(N\) is below the constant used for the expansion,
QZ2 and QZ5 bound both generating functions on the disk uniformly,
and enlarging \(C_{A,c_0}\) covers these finitely bounded integers.
\(\square\)

This improves the qualitative critical-budget Gaussian-noise limit in
RQ08 to an all-source compact-complex estimate. It does not assert
uniformity on a disk whose radius grows with the physical scale.

## 4. The complete root measure and the explicit atom at zero

Write
\[
 \mu_X=\sum_j\lambda_j\delta_{\lambda_j},\qquad
 \mu_N=\sum_j\lambda_{N,j}\delta_{\lambda_{N,j}},\qquad
 \nu_N=\mu_X+\frac{v_N}{2}\delta_0.
 \tag{QZ12}
\]
These are finite positive measures on
\([0,K]\), where \(K=(1+c_0^{-1})/2\). Their total masses are respectively
\[
 \frac12,\qquad s_N=\frac{1+v_N-1/N}{2},\qquad
 t_N=\frac{1+v_N}{2}.
 \tag{QZ13}
\]
In particular \(s_N\ge1/2\), since \(B\ge1\). The explicit atom in
\(\nu_N\) is a comparison measure, not an actual zero of \(F_N\).

### Theorem QZ3

Under the hypotheses of QZ2, for every bounded Lipschitz function \(h\)
on \([0,K]\),
\[
 \boxed{\left|\int h\,d(\mu_N-\nu_N)\right|
 \le \frac{C_{c_0}\operatorname{Lip}(h)}{\log(e+N)}
        +\frac{C_{c_0}\|h\|_\infty}{N}.}
 \tag{QZ14}
\]
For the probability measures \(\Pi_X=2\mu_X\) and
\(\Pi_N=\mu_N/s_N\), this gives
\[
 \boxed{W_1\!\left(\Pi_N,
       \frac{\Pi_X+v_N\delta_0}{1+v_N}\right)
       \le \frac{C_{c_0}}{\log(e+N)}.}
 \tag{QZ15}
\]
The measures include the entire root sequence, with multiplicity.

**Proof.** Put \(r=(4K)^{-1/2}\). On \(|z|\le r\), the logarithm
of each factorized generating function, and that of
\(e^{v_Nz^2/2}F(z)\), has absolute value at most \(1/3\).
All the generating functions are therefore in the disk
\(|w-1|\le e^{1/3}-1<2/5\), where the logarithm is Lipschitz.
QZ9 implies
\[
 \sup_{|z|\le r}
 |p_N(z)-p_X(z)-v_Nz^2/2|\le C_{c_0}/N.
 \tag{QZ16}
\]
Let \(S_m(X)=\sum_j\lambda_j^m\), and similarly \(S_m(N)\).
Cauchy's coefficient estimate, with constants independent of \(m\), gives
\[
 \left|S_m(N)-S_m(X)-\mathbf1_{\{m=1\}}\frac{v_N}{2}\right|
 \le \frac{C_{c_0}}N\,m(4K)^m,\qquad m\ge1.
 \tag{QZ17}
\]
At \(m=1\) the difference is exactly \(-1/(2N)\), by QZ13.

For completeness, the approximation cost needed to use growing \(m\)
is the elementary lemma proved in ZT24–27. On \([0,1]\), every
one-Lipschitz function with value zero at zero admits polynomials
\(P_d\), of degree \(d\le2(n-1)\), with uniform error \(C/n\) and
sum of absolute monomial coefficients at most \(C7^d\).
Its proof uses the positive normalized circle kernel
\((\sin(nt/2)/\sin(t/2))^4\), whose first absolute moment is \(O(1/n)\);
the shifted Chebyshev recurrence bounds its coefficient cost by \(7^d\).
This lemma and its full proof, including the normalizing kernel bound,
were independently reviewed in ZT08.

Rescale \(\lambda\) by \(K\). By QZ17, QZ13, and the positive lower
bounds for the masses, the difference of the degree-\(j\) moments of
\(\mu_N/s_N\) and \(\nu_N/t_N\), on \([0,1]\), is at most
\[
 \frac{C_{c_0}}N(j+1)4^{j+1},\qquad j\ge0.
 \tag{QZ18}
\]
The degree-zero difference is exactly zero. The polynomial integral
difference is thus at most \(C_{c_0}(d+1)28^{d+1}/N\).
Choose \(n\) a sufficiently small fixed multiple of \(\log(e+N)\),
rounded down. Approximation then costs \(C_{c_0}/\log(e+N)\), and
the coefficient term is smaller. Bounded \(N\) is covered by enlarging
the constant. Taking the supremum over one-Lipschitz test functions
with value zero at zero proves QZ15 by the compact-interval
Kantorovich dual formula. Finally multiply by \(s_N\) and pay
\(|s_N-t_N|=1/(2N)\) explicitly to obtain QZ14. \(\square\)

Two useful consequences retain the scope of this estimate.

* For two actual counts \(N,M\ge c_0B^2\), their signed corrected
  measures \(\mu_N-v_N\delta_0/2\) and
  \(\mu_M-v_M\delta_0/2\) are within
  \(C_{c_0}(\log(e+N)^{-1}+\log(e+M)^{-1})\) in bounded-Lipschitz
  distance. Each is close to the same original \(\mu_X\).
  These finite corrected measures need not themselves be positive.
* For any fixed \(a>0\), ordered roots of \(F_N\) and \(F\) whose
  values are both at least \(a\) differ by at most
  \(C_{a,c_0}/\log(e+N)\). To see this without a simplicity assumption,
  if two ordered roots differ by \(\delta\), use a ramp rising from
  zero to one between them and divide it by \(\lambda\), extending
  it as zero near zero. Its integrals against the weighted measures
  are smoothed root counts, which differ by at least one; its
  Lipschitz constant is at most \(C/(a\delta)\).
  QZ14 contradicts that integer gap when
  \(\delta>C_{a,c_0}/\log(e+N)\).
  The comparison atom at zero contributes nothing. This does not
  prove that any root stays in such a fixed positive window.

No relative estimate for a first normalized root allowed to approach zero
follows from QZ14. In particular the known MR finite-scale lower bound
\(\lambda_{\max}\ge1/(4B^2)\) does not justify dividing this logarithmic
error by \(\lambda_{\max}\).

## 5. Consequence at actual critical spatial scales

Use the unit's already fixed nonnegative compact smooth reference
\(\psi\), chosen with \(\psi\ge1\) on a unit cube as in the
[established amplitude setup](amplitude-mechanism.md), and put
\[
 A_L^2=E_0S(\psi(\cdot/L))^2,\qquad
 a_{L,x}=\psi(x/L)/A_L,\qquad L\ge2.
 \tag{QZ19}
\]
The same construction applies to a Gaussian centered at any fixed real
\(c\), using its own scalar variance \(A_{L,c}^2\). The already reviewed
original comparisons give, uniformly at all real scales and centers,
\[
 B_L^2=\frac{(\sum_x\psi(x/L))^2}{A_L^2}
 \asymp\frac{L^3}{\chi_{\lfloor L\rfloor}}=:n_*(L),
 \qquad cL\le n_*(L)\le CL^{5/3}.
 \tag{QZ20}
\]
For the Gaussian, replace the numerator and variance in this formula by
their Gaussian counterparts. The center is not averaged, and a scalar
variance normalization here is explicitly distinguished from the unit's
fixed reference \(\Gamma_L\).

Let \(N_L\) be deterministic integers with \(N_L/B_L^2\to q\in(0,\infty)\).
They cost order \(n_*(L)\), hence at most \(CL^{5/3}\) and \(o(L^3)\).
QZ9 and QZ15 hold for every sufficiently large real \(L\), with
\[
 \sup_{|z|\le A}
 |F_{N_L,L}(z)-e^{(B_L^2/N_L)z^2/2}F_L(z)|
 \le C_A/N_L,\qquad
 W_1\!\left(\Pi_{N_L,L},
 \frac{\Pi_L+(B_L^2/N_L)\delta_0}{1+B_L^2/N_L}\right)
 \le C/\log L .
 \tag{QZ21}
\]
Thus along any sequence on which the original root probability
\(\Pi_L\) converges to \(\Pi\), the query root probability converges to
\[
 \frac{q}{q+1}\Pi+\frac1{q+1}\delta_0.
 \tag{QZ22}
\]
Conversely that affine map is injective, so it introduces no extra
subsequential ambiguity in the original scalar root measure when \(q\)
is fixed. This is an actual quantitative sampling comparison.
It supplies no convergence of \(\Pi_L\) itself.

The same correspondence can be expressed with finite measures:
the query limit is the original variance measure plus
\((2q)^{-1}\delta_0\). In the logarithmic generating function, this is
the additional quadratic term \(z^2/(2q)\), agreeing with RQ08's
independent Gaussian sampling error. A possible atom already present
at zero in \(\Pi\) is not ruled out or reinterpreted as sampling noise.
Original non-Gaussianity still requires original mass away from zero.

Only scalar positive-source Lee–Yang structure is asserted. The
RQ08 strong-\(\mathcal S'\) reconstruction uses a different common
importance distribution for all signed Schwartz observables; no
multivariate Lee–Yang theorem for that entire random field is claimed.

## 6. An exact failure of Poissonizing the actual count

Keep the same original source and location law. Instead let
\(M\) be independent Poisson with mean \(N>0\), and use the actual
random-count statistic
\[
 Z_{\rm P}=\frac BN\sum_{\ell=1}^M\sigma_{J_\ell}.
\]
It makes finitely many original spin queries almost surely. Conditional
on the original configuration, the elementary Poisson generating
identity gives
\[
 F_{\rm P}(z)=
 \exp\{N(\cosh(Bz/N)-1)\}\,
 F\!\left(\frac NB\sinh(Bz/N)\right).
 \tag{QZ23}
\]
The equality defines an entire function: the exponential moment of
\(BM/N\) is finite at every fixed real argument.

The original \(F\) has unbounded imaginary zero heights. Indeed QZ2
cannot have finitely many factors, since it would then be a polynomial,
whereas every even moment \(E X^{2k}\) is positive for nonzero \(X\).
The product has no finite accumulation of zeros. Choose any zero
\(i\alpha\) with \(\alpha>N/B\), and write
\[
 z_\alpha=\frac NB\left[
       \operatorname{arcosh}(\alpha B/N)+i\pi/2\right].
 \tag{QZ24}
\]
Then \(\operatorname{Re}z_\alpha>0\) and
\((N/B)\sinh(Bz_\alpha/N)=i\alpha\), so QZ23 vanishes there.
Thus **every finite Poisson mean loses the global Lee–Yang property
for this nonzero original positive source**.

This failure concerns the observation channel, not the Lee–Yang
theorem for the original Ising model. Poissonization can still be
useful for real moments or asymptotic Gaussian error, but QZ1 cannot
be transferred to it. Fixed count is an essential hypothesis of the
finite-query complex-zero result.

## 7. Remaining physical obligation and dependency

The root measure estimate pays the change caused by the query budget
at every original spatial scale. It does not control the signed
physical-scale primitive needed for \(A_L/L^\kappa\to A_\infty>0\);
does not bound original mass away from normalized zero; and does not
select the full critical field law or its mixed moments. Neither
reflection positivity, full OS clustering, Euclidean covariance nor
special conformal covariance is proved by the scalar sampling theorem.

Used in full scope: RQ08's original conditional sampler, its all-real
source comparison and critical-budget noise calculation; MR2's
fixed bounded-source product and MR13's scale comparison; ZT24–31's
elementary root-moment approximation and unequal-mass bookkeeping.
Their formal reviews are retained unchanged. The new polynomial
lemma has been given explicitly and checked against the cited
primary Jensen sources. No CJN auxiliary-graph argument,
unretrieved Shlosman cumulant-sign result, or other unit's unverified
assertion is a premise.

The original problem in ENTRY.md, input/problem.md and input/README.md
was fully read for this batch. The research goal remains unproved
and unrefuted. No simulation or numerical root plot is offered as
evidence for these claims.

