# A positive-root scalar Wick budget from the multivariate Lee–Yang theorem

Adopted in Ising 3.3.3, batch 44, after the [complete nonauthor review](review-positive-root-herglotz-budget.md). That review also proves the stronger scalar actual-spectator bound RHR9, independently reconstructed in the [coordinating audit](review-fixed-odd-and-positive-root-chain.md); it remains a reviewer contribution, not an assertion that this frozen author originally stated that sharpening. [Exact originals and source scopes](../input/fixed-odd/frozen-manuscripts.json) are preserved. All nonroot arguments use the same nonnegative H; no labelled tensor bound follows here.

Research candidate, Ising 3.3.3, 2026-10-08. This note proves a finite scalar-source estimate with a separate nonnegative root source. It does **not** prove the corresponding labelled tensor estimate. In particular, no coefficientwise multivariate polarization is made. The Gaussian-Hermite full-posterior application remains conditional on a stronger input or on a new way to use this scalar result.

The argument below is an independent reconstruction from the multivariate Lee–Yang theorem and the Herglotz representation theorem. No novelty claim relative to the historical Lee–Yang literature is made. It does not use the withdrawn higher-moment estimate with actual Ising spectators, an all-order pointwise cumulant-sign theorem, or a signed-source Lee–Yang theorem.

## 1. Statement and normalizations

Let the underlying law be any finite zero-field Ising model with finite ferromagnetic pair couplings. Let

\[
 X=\sum_x a_x\sigma_x,\qquad H=\sum_x w_x\sigma_x,
 \qquad a_x,w_x\ge0.
 \tag{RH1}
\]

The two sources can overlap. Write

\[
 V=\langle H^2\rangle,\quad c=\langle XH\rangle,\quad
 d=3cV-\langle XH^3\rangle=-\kappa_4(X,H,H,H).
 \tag{RH2}
\]

For every integer \(m\ge2\), define the rooted pairing defect

\[
 J_m(X;H)
 =(2m-1)c\langle H^{2m-2}\rangle
       -\langle XH^{2m-1}\rangle.
 \tag{RH3}
\]

Then

\[
 \boxed{
 0\le J_m(X;H)
 \le {2m-1\choose3}\,d\,(2m-5)!!\,V^{m-2}.}
 \tag{RH4}
\]

Here \((-1)!!=1\), so the assertion at \(m=2\) is the identity \(J_2=d\). If \(H=0\) or \(X=0\), all relevant defects are zero and this is interpreted directly. The factor \((2m-5)!!V^{m-2}\) is the moment of a scalar centered Gaussian of variance \(V\); it is not the actual Ising moment of \(H\).

The sharper coefficient statement behind (RH4) is

\[
 0\le [z^{2k+3}]
 \left(cz\langle e^{zH}\rangle-\langle Xe^{zH}\rangle\right)
 \le {d\over6}\,{(V/2)^k\over k!},\qquad k\ge0.
 \tag{RH5}
\]

These are statements along one fixed nonnegative direction \(H\). They do not assert that the polynomial obtained by subtracting the left side of (RH4) from its right side has nonnegative coefficients in the individual \(w_x\).

## 2. The multivariate zero-free input and a separate root spin

The only Ising-specific analytic input is the multivariate Lee–Yang theorem: the finite ferromagnetic partition function is nonzero whenever all site fields have strictly positive real parts. A primary statement directly read for this candidate is Fröhlich–Rodriguez, *Some Applications of the Lee–Yang Theorem*, arXiv:1205.6643v1, Theorem 1, equations (2.1)–(2.4). The statement covers arbitrary finite ferromagnetic pair couplings; the embedding of a finite graph into a finite index set does not require nearest-neighbor couplings. The Ising single-site measure \((\delta_{-1}+\delta_1)/2\) satisfies its hypotheses.

Initially assume all \(w_x>0\). Set

\[
 M(z)=\langle e^{zH}\rangle,
 \qquad m_x(z)={\langle\sigma_xe^{zH}\rangle\over M(z)},
 \qquad \operatorname{Re}z>0.
 \tag{RH6}
\]

For an additional field \(u\) on site \(x\), decompose the normalized partition function as

\[
 M_x(z,u)=\langle e^{zH+u\sigma_x}\rangle
       =A_x(z)e^u+B_x(z)e^{-u}.
 \tag{RH7}
\]

It is nonzero for \(\operatorname{Re}z>0\) and \(\operatorname{Re}u>0\). The coefficient \(A_x(z)\) is itself nonzero throughout the right half-plane: for positive real \(u\to\infty\), the nonvanishing analytic functions \(e^{-u}M_x(z,u)\) converge locally uniformly to \(A_x(z)\). Hurwitz gives either no zeros or an identically zero limit, and \(A_x(z)>0\) for positive real \(z\) excludes the latter case.

If \(|B_x(z)/A_x(z)|>1\), some solution of \(e^{2u}=-B_x(z)/A_x(z)\) has positive real part, contradicting (RH7). Thus

\[
 \left|{B_x(z)\over A_x(z)}\right|\le1,
 \qquad
 m_x(z)={A_x(z)-B_x(z)\over A_x(z)+B_x(z)},
 \qquad \operatorname{Re}m_x(z)\ge0.
 \tag{RH8}
\]

The denominator is \(M(z)\), which is nonzero in this half-plane. The possibility \(A_x(z)=0\) was explicitly excluded before using the quotient.

For nonnegative weights \(a_x\),

\[
 m_X(z)=\sum_xa_xm_x(z)
       ={\langle Xe^{zH}\rangle\over M(z)}
 \tag{RH9}
\]

also has nonnegative real part. Spin-flip symmetry and reality of all coefficients give

\[
 m_X(-z)=-m_X(z),\qquad
 m_X(\overline z)=\overline{m_X(z)}.
 \tag{RH10}
\]

It extends meromorphically to the whole plane, with poles only at zeros of \(M\). All such zeros are on the imaginary axis. The conclusion (RH8) does not require that the root site appear in the source with any specified size of coefficient; the temporary strictly positive assumption will be removed in Section 5.

## 3. The positive pole representation

We spell out the analytic representation being used. If an odd meromorphic function \(m\), real on the real line and analytic at zero, has nonnegative real part on the right half-plane, has poles only in a discrete subset of the imaginary axis, and has purely imaginary boundary values between those poles, then

\[
 m(z)=b z+\sum_{t>0}\rho_t{z\over z^2+t^2},
 \qquad b\ge0,\quad \rho_t\ge0,
 \qquad \sum_{t>0}{\rho_t\over1+t^2}<\infty.
 \tag{RH11}
\]

The positive \(t\)'s are the pole locations, with at most one term at each location. This is the standard Herglotz representation, applied to \(F(\zeta)=i m(-i\zeta)\), whose imaginary part is nonnegative in the upper half-plane. In the usual representation

\[
 F(\zeta)=a+b\zeta+
 \int_{\mathbb R}\left({1\over s-\zeta}-{s\over1+s^2}\right)d\mu(s),
 \qquad b\ge0,\quad\mu\ge0,
 \tag{RH12}
\]

the odd/reflection symmetry makes \(a=0\) and \(\mu\) even. Analytic continuation across every real interval outside the pole set, with zero imaginary boundary values, makes \(\mu\) vanish on those intervals by the Stieltjes inversion formula. Thus \(\mu\) is supported on the discrete pole set. There is no atom at zero because \(m\) is analytic there. Pairing the atoms at \(t\) and \(-t\) yields (RH11), with \(\rho_t=2\mu(\{t\})\). In particular every nonremovable pole is simple with a nonnegative coefficient. This explains why a multiple zero of \(M\) can produce at most a simple pole of \(m_X\); the numerator then cancels all but at most one copy of that zero.

For \(m=m_X\), the hypotheses follow from (RH6)–(RH10). Its real-axis bound \(|m_X(r)|\le\sum_xa_x\), \(r>0\), actually forces \(b=0\), although retaining \(b\ge0\) would not change the argument below. Indeed every summand in (RH11) is nonnegative on \(r>0\), so \(m_X(r)\ge br\).

The origin is separated from the first possible pole by a positive distance, since \(M(0)=1\). The measure integrability in (RH11) therefore permits termwise Taylor expansion in a sufficiently small disk around zero. Comparison with the elementary moment expansion of (RH9) gives

\[
 c=b+\sum_t{\rho_t\over t^2},\qquad
 {d\over6}=\sum_t{\rho_t\over t^4}.
 \tag{RH13}
\]

In particular \(d\ge0\). Subtracting the linear coefficient leaves the exact local analytic identity

\[
 cz-m_X(z)
 =z^3\sum_t {\rho_t/t^4\over1+z^2/t^2}.
 \tag{RH14}
\]

No sign claim for fully polarized higher cumulants was used. An immediate consequence, if desired, is the alternating sign of the partial diagonal cumulants \(\kappa_{2r}(X,H,\ldots,H)\); this consequence concerns the same single nonnegative \(H\).

## 4. Cancel a zero factor before taking coefficients

The finite bounded random variable \(H\) has an even moment-generating function of exponential type. The Lee–Yang theorem and Hadamard factorization give

\[
 M(z)=\prod_{\ell}\left(1+{z^2\over y_\ell^2}\right),
 \qquad y_\ell>0,
 \qquad \sum_\ell y_\ell^{-2}={V\over2}.
 \tag{RH15}
\]

Zeros are listed with multiplicity. Convergence is locally uniform. There is no quadratic exponential factor for a finite bounded spin sum: the entire function has order at most one. One can also start from the usual Lee–Yang factorization \(e^{b_0z^2}\prod(1+z^2/y_\ell^2)\); boundedness of \(H\) on the real axis and \(b_0\ge0\) force \(b_0=0\). The identity for the reciprocal-square sum is the second derivative at zero. Newman's *Inequalities for Ising Models and Field Theories Which Obey the Lee–Yang Theorem*, CMP 41 (1975), Proposition 2 and Theorem 5, give precisely the factorization and the positive-coefficient comparison; those statements were directly reread for this candidate.

Every \(t\) occurring in (RH11) is one of the \(y_\ell\). Consequently

\[
 M_t(z):={M(z)\over1+z^2/t^2}
 \tag{RH16}
\]

is the product in (RH15) with **one** factor removed, even when the zero has larger multiplicity. Its coefficients are nonnegative and satisfy

\[
 0\le[z^{2k}]M_t(z)
 \le {\left(\sum_\ell y_\ell^{-2}\right)^k\over k!}
 ={(V/2)^k\over k!}.
 \tag{RH17}
\]

Multiply (RH14) by \(M\) before estimating:

\[
 czM(z)-\langle Xe^{zH}\rangle
 =z^3\sum_t{\rho_t\over t^4}\,M_t(z).
 \tag{RH18}
\]

This is locally normally convergent. For example, in a disk smaller than half the distance to the nearest zero, the denominator in (RH16) is uniformly bounded away from zero, while \(\sum_t\rho_t/t^4=d/6<\infty\). Positivity of the coefficients also permits coefficient extraction by monotone finite partial sums. Applying (RH13) and (RH17) to (RH18) proves (RH5).

Finally, the coefficient on the left of (RH5), with \(k=m-2\), is exactly \(J_m/(2m-1)!\). Since

\[
 {(2m-1)!\over6\,2^{m-2}(m-2)!}
 ={2m-1\choose3}(2m-5)!!,
 \tag{RH19}
\]

(RH4) follows.

## 5. Zero source weights and legitimate passages

For a fixed finite graph, replace \(w_x\) by \(w_x+\varepsilon\), \(\varepsilon>0\), prove (RH4), and let \(\varepsilon\downarrow0\). Every fixed moment and every displayed defect is a finite polynomial in the source weights, so passage to the limit is immediate. This covers disconnected graphs, roots disconnected from \(H\), and source weights that vanish at some or all sites. No normalized current law with a zero source partition is invoked. Arbitrary finite nonnegative \(a_x\) were already permitted by the sum in (RH9).

For the free infinite-volume Ising state, each fixed finite collection of source spins has convergent moments under increasing finite free boxes. Hence (RH4) passes first for fixed finite-support nonnegative \(X,H\). Nonnegative absolutely summable sources may then be approximated in deterministic uniform norm, since \(|\sigma_x|=1\); all fixed moments converge. A scaling passage additionally requires convergence/uniform integrability of the moments involved. No such passage is asserted merely from the finite theorem, and no exchange of a growing \(m\) with a scaling limit is made.

## 6. The still-missing labelled assertion

For formal labels \(A=(x_0,\ldots,x_{2m-1})\), set

\[
 J_A=\sum_{j=1}^{2m-1}G_{x_0x_j}S_{A\setminus\{0,j\}}-S_A,
 \quad u_4(Q)=W_Q-S_Q=-\kappa_4(Q)\ge0.
 \tag{RH20}
\]

The requested stronger statement would be

\[
 J_A\le C\sum_{1\le j<k<l\le2m-1}
 u_4(x_0,x_j,x_k,x_l)\,
 W_{A\setminus\{0,j,k,l\}},
 \tag{RH21?}
\]

preferably with \(C\) uniform in \(m\). Here \(W\) is the full sum over perfect matchings of the remaining formal occurrences. Repeated physical labels remain distinct occurrences in every sum.

(RH4) proves the corresponding inequality after every nonroot label is integrated against **the same** nonnegative source \(w\), and the root against a nonnegative source \(a\), with coefficient one. It does not prove (RH21?). A polynomial inequality on the nonnegative orthant is not a coefficientwise inequality, even when both polynomials separately have nonnegative coefficients. In particular one may not use signed Gaussian field directions, complex polarization, or differentiation of this scalar inequality at an arbitrary positive background to fill that gap.

The numerical files in this directory only calibrate finite examples; none is an input to the analytic proof. The independent conditional Hermite argument being investigated by another agent requires the stronger labelled form, or an appropriate tensor norm substitute. This scalar result does not yet supply that substitute and does not establish complete posterior sufficiency, a positive critical Binder amplitude, full-mesh scaling convergence, or special conformal covariance.

## 7. Source and reading scope

- Fröhlich–Rodriguez, arXiv:1205.6643v1, dated 30 May 2012: directly read Section 2 through Theorems 1–3, in particular the complete finite-field statement (2.1)–(2.4) and the Hurwitz discussion. URL: https://arxiv.org/html/1205.6643v1 . Only the multivariate zero-free statement is imported; no thermodynamic-limit theorem from later sections is used.
- Newman, CMP 41 (1975), 1–9, *Inequalities for Ising Models and Field Theories Which Obey the Lee–Yang Theorem*: directly reread Proposition 2, Theorems 3–9, and their printed arguments in Sections 2–3. URL: https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf . The imported factorization and coefficient comparison are explicitly scalar. The paper's discussion of polarized cumulant conjectures is not used as a theorem.
- The classical Herglotz representation and Stieltjes inversion are stated in (RH12); all additional deductions needed here—rotation, symmetry, support, discreteness, zero-factor cancellation, and coefficient summation—are provided above.
- Aizenman–Duminil-Copin arXiv:1912.07973v4, Section 6.3, (6.44)–(6.47), was consulted only to identify the previously withdrawn actual-spectator route. It is not a premise.
- No peer repository file was modified, and no primary-source abstract or numerical calibration was used as a substitute for a proof.
