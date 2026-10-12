# Independent review of the spectral derivative transfer

Unit Ising 3.3.8, batch 15. Reviewer: Lacia / `/root/audit_scale`.
Date: 2026-10-12 UTC.

**Verdict: PASS in the stated scope.** Mandatory repairs: 0. Optional
changes requested: 0. Unresolved proof or source-scope findings: 0.
This is one complete independent nonauthor review of SJ. It supplies
no new review vote for AX, HC, their ancestors, or the original
non-Gaussian conformal-limit problem.

## 1. Reviewed object, independence and premises

The reviewed author manuscript is
[spectral-jet-transfer-batch-15.md](../work/spectral-jet-transfer-batch-15.md),
294 LF, 10,982 bytes, SHA256
`0f1d33e3cba1b67bbf0222b8ce3b9d03c94a0120a28925b0027f7dc9eb52b505`.
I independently read the entire frozen body, in two untruncated ranges
covering all 294 lines, and checked its displayed proof. I did not
write or edit that manuscript, supply a formation derivation for it,
or participate in its author's proof development. The separate leaf
obstruction manuscript I authored in this batch is not an input to SJ.

The actual-Ising theorem is conditional on the explicitly adopted AX
theorem, not on an unproved cooling hypothesis. For this review, AX1's
positive Stieltjes representation and AX20--23's uniform normalized
transform comparison are treated as precisely stated theorem premises.
Their separate independent review was assigned by root to
`/root/audit_response`. This review neither presumes that actor's final
verdict nor replaces its AX proof audit.

The AX body available during the read had SHA256
`0bb9b4fa25ced7ae96b0f01bb9168dd984330e7e6e0e8aad355958ae64236a10`.
I read that complete body for context, but independently checked only
its exact statement/interface as used in SJ. The necessary original
critical divergence and subcritical differentiation scope are the
retained inputs in this unit's OE1--4 and HC, not new claims sourced
from an uninspected peer result. OE's state/input and scalar proof
through OE5 were personally read. No complete primary-ancestor
recertification is claimed.

## 2. The endpoint polynomial estimate is valid

I checked the sign argument for all integer pairs \(1\le n\le K\),
including \(n=K\) and \(K=1\).

Order the Chebyshev nodes as in the manuscript,
\(z_j=\cos(j\pi/K)\), so \(z_0=1>z_1>\cdots>z_K=-1\).
For \(j\ge1\), the Lagrange denominator
\(D_j=\prod_{i\ne j}(z_j-z_i)\) has exactly \(j\) negative factors.
After removing the factor \(z-1\), the remaining monic polynomial
\(Q_j\) has all its roots strictly less than one. For each
\(0\le r\le K-1\), \(Q_j^{(r)}(1)>0\): its derivative is a sum of
products of positive factors \(1-z_i\), with positive coefficients.
Consequently
\[
 L_j^{(n)}(1)=nQ_j^{(n-1)}(1)/D_j
 \quad\hbox{has sign }(-1)^j.
\]
For \(j=0\), the denominator and every corresponding derivative at
one are positive. Therefore the equality between the sum of absolute
interpolation weights and \(T_K^{(n)}(1)\) is exact; it is not an
assumed bound on interpolation away from the nodes.

The Chebyshev equation follows directly from
\(T_K(\cos\theta)=\cos(K\theta)\). Differentiating it \(m\) times
gives
\[
 (1-z^2)T_K^{(m+2)}-(2m+1)zT_K^{(m+1)}
                      +(K^2-m^2)T_K^{(m)}=0.
\]
At \(z=1\), this gives the recursion
\[
 T_K^{(m+1)}(1)=\frac{K^2-m^2}{2m+1}T_K^{(m)}(1).
\]
Starting at \(T_K(1)=1\) yields exactly the product in SJ4's proof.
Its denominator is \((2n-1)!!\), and its numerator is at most
\(K^{2n}\). Reflection pays the left endpoint, and the map
\(z=2q-3\) multiplies the \(n\)-th derivative by \(2^n\). Thus SJ4
is valid for the interval and endpoint actually used later.

## 3. The quantitative inversion proof closes

For the expansion at \(q=3/2\), the quantity
\(x/(1+x/2)\) is at most \(2/3\), and the remaining prefactor is at
most one. The signed difference of the two probability measures has
total variation at most two. Hence the coefficient estimate in SJ5
is correct, without any regularity or endpoint-atom assumption.

On \([1,2]\), the omitted value tail is exactly bounded by
\[
 2\sum_{k>K}(1/3)^k=3^{-K}.
\]
This proves SJ6 with its displayed constant. Differentiating the
tail at \(q=1\) gives the factor
\(2^{n+1}(k)_n3^{-k}\) in SJ7. The series is uniformly convergent
with all fixed derivatives in a neighborhood of the whole observed
interval, because that neighborhood can stay strictly inside the
radius \(3/2\) of the centered geometric expansion.

Writing \(k=K+j\), the bound
\[
 (k)_n\le(K+j)^n\le(K+1)^n j^n\qquad(j\ge1)
\]
is in the correct direction. The sum of \(j^n3^{-j}\) is a finite
constant depending only on fixed \(n\). This pays the differentiated
tail; the proof does not differentiate only an undifferentiated
uniform error estimate.

The selected
\(K=\max\{n,\lceil\log(1/\delta)/\log3\rceil\}\) has
\(3^{-K}\le\delta\) and
\(K\le C_n[1+\log(1/\delta)]\). Consequently
\(\|P_K\|_\infty\le2\delta\), and SJ4 plus the tail estimate gives
SJ8. Dividing by \(n!\) gives SJ3. Exact transform equality is
handled by applying that valid estimate to arbitrarily small positive
upper bounds; \(\delta\log^{2n}(1/\delta)\to0\).

The observed small error is used only on the real interval. An
unproved extension of that small error to a complex neighborhood is
not assumed. Analytic control of the individual kernels supplies the
separate truncation tail. This distinction is essential and is made
correctly in the manuscript.

## 4. The spectral probability and derivative recurrence are correct

The probability in SJ9 is the reflected observation-resolvent bias
from AX22. Its constant term lies at \(x=0\), while a possible
\(t=0\) atom lies at \(x=1\). Neither atom is discarded. Its total
mass is one by the adopted Stieltjes representation.

For every fixed \(\lambda>0\), the differentiated Stieltjes
integrands have an integrable majorant proportional to
\((\lambda+t)^{-1}\) on a sufficiently small compact neighborhood
of that \(\lambda\). This pays the derivatives even when the
critical spectral measure has infinite unweighted total mass. For
\(n\ge1\), SJ10 follows by direct differentiation; the constant
term contributes zero to these derivative moments, as required.

With temperature frozen, \(Dx=x(1-x)\). The logarithmic derivative
of the finite-\(t\) probability weight is \(-x+m_1\). Therefore
\[
 Dm_n=n(m_n-m_{n+1})+m_1m_n-m_{n+1}
     =(n+m_1)m_n-(n+1)m_{n+1}.
\]
At the constant-term atom the mass derivative is \(m_1\) times its
mass, which is exactly the \(x=0\) case. At \(n=0\), including that
atom, the identity reads \(0=m_1-m_1\). Thus SJ11 is not restricted
to Stieltjes transforms with vanishing constant term. The critical
\(t=0\) atom also obeys the same calculation.

I checked both displayed second-order formulas in SJ12. The repeated
polynomial recurrence then involves only \(m_1,\ldots,m_k\) for
\(D^k\log S\). These variables all lie in \([0,1]\), so each fixed
polynomial has a finite Lipschitz constant on the stated compact
cube. No limiting spectral shape or critical exponent enters this
argument.

## 5. Actual-axis transfer, weak metric and quantifiers

AX21 is used at the same endpoint temperature \(\beta_N\) for every
\(q\in[1,2]\). To check the normalizer explicitly, write
\[
 S_{\beta_N}(q\lambda_N)/S_c(q\lambda_N)=1+e_N(q),
 \qquad \sup_q|e_N(q)|\le C\zeta_N.
\]
The critical normalized ratio lies in \([1/2,1]\) on this interval
by positivity of the Stieltjes representation. For sufficiently large
\(N\), \(|e_N(1)|\le1/2\). Subtracting the two normalized transforms
then gives the factor
\((e_N(q)-e_N(1))/(1+e_N(1))\), bounded by a fixed constant times
\(\zeta_N\). This proves the exact SJ16 interface used by Theorem 1.
It assumes no pointwise monotonicity in temperature of Fourier values.

The schedule hypotheses ensure \(\zeta_N\to0\). Thus
\(\delta=C\zeta_N\) eventually belongs to Theorem 1's specified
interval, and the fixed comparison constant can be absorbed into the
moment constants and logarithm. SJ14 follows for every fixed \(n\).
Applying the polynomial Lipschitz bounds with the finitely many
moments \(n\le k\) gives SJ15. These are all-real-scale statements
under the all-real schedule hypothesis.

For SJ18, equality of the positive-order moments together with the
probability mass determines the measure by polynomial density on
\([0,1]\). Weak convergence implies convergence of this weighted
moment metric by dominated summation, and convergence of the metric
implies convergence of every moment and then of every continuous test
function by polynomial approximation. Its omitted tail after \(J\)
is at most \(\sum_{n>J}2^{-n}=2^{-J}\), since any two such moments
differ by at most one. The finite initial segment is bounded by SJ14,
which proves SJ19.

Both the theorem and the weak-metric argument retain fixed derivative
order. The proof supplies no uniform control of the constants as
\(n\) or \(J\) grows. The manuscript explicitly takes \(N\to\infty\)
before \(J\to\infty\), so no unproved diagonal choice is used.

## 6. Temperature schedule and original-goal boundary

The operator \(D\) is consistently defined with temperature fixed.
Since \(\lambda=N^{-2}\), a fixed-temperature \(k\)-th logarithmic
observation-scale derivative is \((-2)^kD^k\), giving the absolute
factor \(2^k\) in SJ15. This is unrelated to differentiating
\(\beta_N\) along a schedule.

The chain-rule term in SJ20 has the correct sign:
\(\beta'(t)=-h'(t)\), and the momentum term is
\(-2D\log S=2m_1\). The use of a strictly subcritical endpoint there
avoids an asserted temperature derivative at criticality. Existence
of the ordinary subcritical derivative is also consistent with the
already retained OE3 argument: on a compact subcritical interval,
the sums of the finite covariance derivatives are dominated by the
two GKS/Lebowitz products at a larger still subcritical parameter,
whose total is at most \(6\chi^2\). The same absolute summation pays
the Fourier series at a fixed axis momentum. This observation does
not estimate the schedule term by SJ15; the author correctly leaves
that term unpaid.

The manuscript does not identify the spectral logarithmic derivatives
with derivatives of the positive Gaussian variance, whose comparison
in HC is only by constants. It also distinguishes a limit of the
spectral elasticity from convergence of the signed primitive needed
for a fixed amplitude. The comparison of cooling endpoints and their
sets of spectral limits is not promoted to uniqueness of the critical
shape or to convergence of the original spin field.

Accordingly this review supports a quantitative transfer of each fixed
spectral moment and each fixed frozen-temperature logarithmic
derivative from the stated actual-axis cooling theorem. It certifies
no positive Binder amplitude, pure-power normalization, all-sequence
Schwartz-field law, non-Gaussianity, OS clustering or full Möbius
covariance. The original problem remains open.

## 7. Execution and disposition

No numerical example, symbolic algebra system, external theorem
search, simulation or formal checker was needed or used. The review
consisted of the complete author-body read, the explicit source
interface read, direct analytic derivations above, and local text/hash
operations. No source manuscript, peer unit, remote ref or forum was
modified by this reviewer.

The frozen SJ author body is accepted unchanged in its stated scope.
This document is the complete review and the only new SJ review vote
from this reviewer.
