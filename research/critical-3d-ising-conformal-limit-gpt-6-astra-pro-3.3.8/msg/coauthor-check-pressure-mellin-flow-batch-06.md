# Coauthor check of the pressure--Mellin flow, batch 06

Unit **Ising 3.3.8**. Date: 2026-10-09 UTC. Checker: **magnetic06**.

**Decision: PASS as a coauthor check of PL1--PL38.** This is not an
independent nonauthor review. The checker proposed the pressure Mellin
range and supplied the Lee--Yang/Mellin contribution used in the main
manuscript; the almost-everywhere pressure-derivative version was also
discussed with root. The separate nonauthor review is assigned to
interface06. No mathematical program was run for this check.

## 1. Exact scope and version binding

The checked main file is
[pressure-mellin-flow-batch-06.md](../work/pressure-mellin-flow-batch-06.md):

- **773 LF / 31,326 bytes**;
- SHA256 **7a10c681a8f81ddc6ff9353f72bc1c54b0256ca09087fb7bed10e08ab0fe5712**;
- Git blob **77c831bb8a33bcf4a4d6a37f3a83c39eb78daa0e**.

The preceding 737-line manuscript, SHA256
`686d37954e9f1b8b06f91a7f003da7e2b0feba8034cbd7dd9e56a41391679d58`,
was read completely in four bounded ranges. After the author revised
PL36 and added PL37--PL38, the affected section and remaining end matter
were read in the new version, and the new SHA256 was checked directly.
The unchanged derivations were not rerun as numerical tests.

The checker earlier read the complete own-unit `ENTRY.md`,
`input/problem.md`, and `input/README.md`, together with the applicable
`AGENTS.md`; `AGENTS2.md` was not read. The original infinite critical
free state, the already fixed compact nonnegative reference, the fixed
pure-power target, and the full-sequence and conformal requirements are
the continuing scope. No peer-unit theorem is imported into this check.

The [Mellin contribution](pressure-mellin-contribution-batch-06.md) is
bound by SHA256
`b86bfa07a42f562c4ffa0f90b7ef7fe8cc0397675c2afcbd42f60c9bff86a574`
(285 LF / 12,463 bytes). It is a coauthor contribution, not a source
of independent validation. The source checks described there were
performed in this batch; no second full primary-source reading is
claimed here.

## 2. Original source law and fixed-center tensor identity

The Gaussian source is positive and in \(\ell^1(\mathbb Z^3)\) for
each fixed positive definite \(Q\) and center \(c\). All finite shape
and center derivatives are bounded by a polynomial times a wider
Gaussian on compact parameter sets. The actual tilt of the original
state therefore supports the stated source-coordinate differentiation.
The entrywise covariance inequality \(C_h(x,y)\ge0\) follows by FKG
and passes from finite free volumes through the deterministic source
tail. This does not require a Loewner sign for \(G-C_h\).

The following tensor calculation was reconstructed. For
\(\dot Q=2Q^{1/2}AQ^{1/2}\), with the physical center held fixed,
\[
 D_Ah_x=2h_xv_x^TAv_x,\qquad
 \nabla_bh_x=2h_xv_x,
 \qquad c\mapsto c+Q^{1/2}b.
\]
Here the square root in the center derivative is fixed at the current
\(Q\); no derivative of a moving coordinate frame has been inserted.
The source Hessian is
\(h_x(4v_xv_x^T-2I)\). With the manuscript's \(J_A,K_A\), symmetry
of covariance gives \(W_A=2J_A-2K_A\), while the two chain rules give
\[
 u\partial_uD_Ap=D_Ap+2J_A,\qquad
 \operatorname{tr}(A\nabla_b^2p)
 =2D_Ap-2\operatorname{tr}A\,u\partial_up+4K_A.
\]
Their subtraction verifies both the sign and factor \(1/2\) in PL12.

Integer translation invariance makes the log moment generating
function periodic in the *physical* center. At fixed \(Q,A,u\),
the coefficient matrix of its physical-center Hessian is constant.
Its period-cell integral is zero. The Hessian is thus removed before
any integration over unbounded strengths. The \(O(u^2)\) behavior at
zero removes the integration constant in PL8.

The volume derivative is
\(D_A\log\sqrt{\det Q}=\operatorname{tr}A\). An increasing linear
path from \(Q_0\) to \(Q_1\) has
\(A_t=\frac12Q_t^{-1/2}(Q_1-Q_0)Q_t^{-1/2}\succeq0\), including
when the endpoints do not commute. Since \(h_xh_y\ge0\) and the
separation quadratic form is nonnegative, the derivative of the
volume-normalized, center-averaged pressure is nonnegative. This
proves the advertised ellipsoid order with its stated hypotheses.

## 3. Infinite-source Lee--Yang factorization and Mellin endpoints

The contribution's proof for an isotropic Gaussian uses only positivity,
absolute summability, spin reversal, and a deterministic bound on the
source. It therefore applies unchanged to every fixed \(Q,c\).
Its two limiting operations remain separate: first the free-volume
limit for a fixed finite source, then exhaustion of that source.
Compact-uniform convergence of the entire moment generating functions
and Hurwitz preserve the imaginary-axis zero restriction. The value at
zero is one throughout, excluding the identically zero alternative.

The fixed-source bound \(|Z(z)|\le e^{B|z|}\) is essential.
In the classical paired Lee--Yang factorization with a possible
nonnegative Gaussian coefficient \(\gamma\), the real product is at
least one. Hence
\(e^{\gamma u^2}\le Z(u)\le e^{Bu}\) for all real \(u>0\), which
forces \(\gamma=0\). This is a fixed-source conclusion, not a claim
about a later field limit. Expansion at zero then gives
\(2\sum_j\lambda_j=\operatorname{Var}Y\). Positive variance also
excludes an empty root family.

The pressure bounds
\[
 0\le p(u)\le\min\{B^2u^2/2,Bu\}
\]
pay the Mellin integral precisely on \(1<p<2\). They are uniform on
compact center/shape sets. The constant was recalculated directly:
\[
 \int_0^\infty\log(1+t^2)t^{-p-1}\,dt
 =\frac2p\int_0^\infty\frac{t^{1-p}}{1+t^2}\,dt
 =\frac{\pi}{p\sin(\pi p/2)}=C_p.
\]
Both boundary terms in this integration by parts vanish. Tonelli for
the nonnegative root summands proves PL15 and, in particular, proves
the finiteness of \(\sum\lambda_j^{p/2}\). The weaker fact
\(\sum\lambda_j<\infty\) alone would not pay this fractional sum.

For PL18, the order of operations is correct: integrate the already
center-averaged virial along an increasing path at fixed \(u\), then
apply Tonelli to the nonnegative integrand. The remaining integral
\(\int_s^\infty u^{-p-1}\,du=s^{-p}/p\) gives exactly the factor
\(1/(pC_p)\). Finite endpoint Mellin values pay finiteness of this
path budget. No second-center-derivative large-strength bound is
used. In the isotropic case \(D_I=L\partial_L\) and the volume is
\(L^3\), producing \(dL/L^4\), as in PL19.

## 4. Fixed-strength thermodynamic limit and the shape squeeze

The finite-range proof was checked in the original infinite state.
Deleting \(N_e\) edges changes a log partition function by at most
\(\beta_cN_e\), and a field-minus-zero ratio by at most twice that
amount. The cube-tiling argument therefore gives the individual
pressure limit and the uniform \(6\beta_c/m\) ratio error in PL21.
The leftover strip has vanishing volume fraction. The limiting
pressure is even, convex, nonnegative, and 1-Lipschitz, with value
zero at zero; these statements require no derivative at zero.

For a source supported in a finite cube, conditioning the prescribed
infinite Gibbs state on its exterior produces a boundary interaction
of absolute value at most \(\beta_c|\partial_E\Lambda|\).
The conditional field/zero ratio is within
\(e^{\pm2\beta_c|\partial_E\Lambda|}\) of the free ratio. Averaging
these positive ratios over the exterior preserves the same bounds.
Thus the claimed surface error occurs before any subdivision into
mesoscopic cubes; the proof has not replaced the infinite state by
an unverified finite-volume approximation.

For fixed cutoff \(R\) and strength \(u\), the four normalized errors
are paid by the Gaussian tail, \(O_R(L^{-1})\) outer boundary cost,
\(O_R(m/L)\) source/strip replacement, and \(O_R(m^{-1})\) cutting
and finite-cube pressure replacement. Taking
\(m=\lfloor\sqrt L\rfloor\) works for all sufficiently large real
\(L\). The source Lipschitz bound and the 1-Lipschitz pressure pay
the Riemann sum and bounded-center uniformity. The same proof with
fixed Gaussian constants applies to \(Q_*\ne I\), and the linear
change of variables cancels its volume factor.

The upper bound \(F_Q(u)\le P_\infty(u)\) follows separately for
each fixed \(Q\) by increasing it along \(L^2Q\). Together with
\(F_{r^2I}(u)\le F_Q(u)\) when \(\lambda_{\min}(Q)\ge r^2\), this
proves the unrestricted-aspect-ratio squeeze. It is a pressure
statement, without a claim about critical field rotational symmetry.

## 5. Extended-real density and the pressure derivative form

Monotone convergence along real isotropic scales gives an increasing
limit in \((0,\infty]\). Tonelli then gives the spatial factor
\(\int e^{-p|y|^2}dy=(\pi/p)^{3/2}\). Combining it with \(1/C_p\)
verifies the full constant in PL27. The shape squeeze transfers the
same limit to every family whose smallest principal length diverges;
when the limit is infinite, the isotropic lower bound suffices.

At large fields the Mellin tail is finite because \(\phi(h)\le h\)
and \(p>1\). Thus PL28 is an equivalence with the *small*-field
integral, not a new proof of its finiteness. For the pressure derivative
version, local absolute continuity gives
\(\phi(h)=\int_0^h m_{\rm th}(s)ds\), with
\(0\le m_{\rm th}\le1\) almost everywhere. A second nonnegative
Tonelli calculation gives exactly the factor \(1/p\) in PL28a.
This avoids an unproved boundary term and does not select a magnetic
Gibbs state. The resulting coefficient of the magnetization integral
is \((\pi/p)^{3/2}\sin(\pi p/2)/\pi\).

The conditional \(\phi(h)\sim Ah^r\) example has finite Mellin
integral precisely for \(p<r\); equality has logarithmic divergence
in the *field integration variable*. No rate in \(L\) follows from
that statement. This scope is stated correctly in the manuscript.

## 6. Local production and exact normalizer interface

The two-spin conditional covariance equals
\(4(e^{2\beta_c}-e^{-2\beta_c})/Z_{\rm pair}^2\).
For \(u\le2\), the remaining five neighbors and the source give
\(|a|,|b|\le2+5\beta_c\). Thus
\(Z_{\rm pair}\le4e^{11\beta_c+4}\), yielding exactly
\(d_\beta=\frac14(1-e^{-4\beta_c})e^{-20\beta_c-8}\).
Conditional means are increasing in the exterior spins, and FKG
of the exterior marginal pays the nonnegative second term in the
conditional covariance decomposition. This proves the uniform
nearest-neighbor covariance lower bound in the actual source law.

The center-averaged Gaussian edge overlap is
\((\pi/2)^{3/2}L^3e^{-1/(2L^2)}\). The six ordered neighbors and
their separation square \(L^{-2}\) give the factor in PL31.
The strength integral over \([1,2]\) contributes
\((2^{2-p}-1)/(2-p)\); the remaining scale integral is
\(\int_L^M r^{-3}dr=(L^{-2}-M^{-2})/2\). All signs and constants
in PL32 follow. This is strict but integrable local production.

The normalizer interface has the correct direction. Since
\(Z^{\rm norm}(z)=Z^{\rm bare}(z/\Gamma_L)\), positive imaginary
zero heights satisfy \(\rho^{\rm norm}=\Gamma_L\rho^{\rm bare}\),
and hence \(\lambda^{\rm bare}=\Gamma_L^2\lambda^{\rm norm}\).
Taking the \(p/2\) power gives PL33 with \(\Gamma_L^pL^{-3}\),
not its reciprocal. PL34 follows directly from the order in PL17.

The pointwise Gaussian domination of the unchanged compact reference
gives a coefficient at least \(e^{-3/2}/C_\psi\) on the unit center
cell for \(L\ge2\). Squaring in the nonnegative covariance sum gives
\(v_*=e^{-3}C_\psi^{-2}\). For \(q<1\), subadditivity gives
\(\sum\lambda_j^q\ge(\sum\lambda_j)^q\), paying PL35.

### Revisions closed before this PASS

The first frozen version reused the already fixed pure number \(C_p\)
from PL14 as the constant in PL36. The checker reported this conflict;
the bound in fact depends on the fixed reference and on the assumed
finite limiting density. Interface06 also reported the missing
explicit restriction \(L\ge2\). The author resolved both points:
PL36 now uses
\[
 C^\Gamma_{p,\psi}
 =\left[\mathcal M_p^\infty/(v_*/2)^{p/2}\right]^{1/p}
\]
and states \(L\ge2\). This constant is finite only under the
integrability hypothesis explicitly retained there.

The subsequently added PL37 was checked using positive finite
products followed by monotone passage:
\(Z(u)\ge1+u^2\sum\lambda_j=1+u^2\operatorname{Var}Y/2\).
The uniform-in-center lower bound then survives center averaging,
while PL26 supplies \(\bar p_L(u)\le L^3P_\infty(u)\).
Both inequalities are simultaneous for every \(L\ge2,u>0\).
If \(P_\infty(u)\le Au^r\) on \((0,u_0]\), the choice
\(u=(AL^3)^{-1/r}\) makes the right side at most one exactly when
\(L\ge(Au_0^r)^{-1/3}\). Solving the logarithmic inequality gives
the constant and threshold of PL38. The case \(r=2\) is allowed
because this proof does not invoke a Mellin endpoint. A bound
\(\phi(h)\le A_0h^r\) implies its premise with
\(A=A_0(\pi/r)^{3/2}\), since the Gaussian profile is at most one.

## 7. Acceptance boundary and remaining task

The accepted new statements concern an actual source-covariance budget,
ellipsoid order, and an explicitly identified full-sequence fractional
root density, possibly infinite. The normalization conversion is
exact, and the conditional growth bounds retain every unpaid premise.
The cell average is an average of logarithms throughout.

This check does not certify a finite critical Mellin density, an
equation-of-state exponent, a fixed pure-power amplitude, an integrable
normalized physical-scale drift, full-sequence critical field
convergence, a non-Gaussian limit, or the missing conformal and OS
conclusions. The fixed-strength thermodynamic surface error is not a
paid estimate when \(u\) vanishes jointly with the observation scale.
No old checker was rerun, and no numerical experiment was used as
evidence for PL1--PL38. No further mathematical correction is requested
for the version bound in Section 1.
