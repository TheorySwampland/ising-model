# Independent review of the complete conditional Gaussian Ward reduction

Unit **Ising 3.3.10**, batch 08. Reviewer: root / Lacia.
Author reviewed: /root/conditional_ward.
Date: 2026-10-09 UTC.
Manuscript: [conditional-gaussian-ward.md](conditional-gaussian-ward.md),
CG1–CG27 and every unnumbered proof and scope paragraph.

**Verdict: PASS, no required mathematical correction.**
The reviewer supplied the initial research question and candidate
zero/first conditional coefficients, then independently checked the
author's full proof. This is a nonauthor derivation review, not a blind
review. The author supplied the one-site real Gaussian transform,
its exact regression proof, the complete remainder bound and the
labeled normal-product expansion.

## 1. Actual object and covariance metric

The manuscript retains the original critical free NN spin marginal,
fixed \(\lambda>6\beta_c\), infinite \(C=B^{-1}\), actual corrected
compressible \(K=M-\kappa D\), and actual same-tensor trace subtraction
\(L_{\rm tf}\). In particular it does not replace \(C\) by an inverse
on the active set. The first Gaussian coefficient is
\(E_\xi\nabla_\phi J\), not \(B E_\xi\nabla_\phi J\).
Integration by parts against \(\xi(u)\) gives the covariance
\(\ell_J^TBu\), exactly as CG8 requires.

The conditional zero term of \(\psi^TK\phi\) includes
\(\operatorname{Tr}K\). For the nonlinear term the covariance is
\(\operatorname{Cov}(\xi_x,(K\xi)_x)=(KB)_{xx}=d_x\).
These identities prove CG6, including cancellation of the constant.
A real displacement of the mean of \(\phi\) changes the mean of
\(\psi\) by \(Ch\); retaining that simultaneous change gives every
term of CG7. The quadratic zero and first terms in CG9 then follow
by direct expansion. Their even/odd spin-reversal parities agree.

The projection is defined after fixing the entire original spin.
An arbitrary bounded original-spin multiplier is therefore harmless.
No posterior identity with an attached spin record has been inserted.

## 2. Local deconvolution is exact

Differentiating CG10 and integrating \(Z\) by parts gives
\[
 \partial_s{\cal T}_s[h]=i{\cal T}_s[h'].
\]
The two contributions \(s{\cal T}_s[h]/\lambda\) cancel.
The stated bounds follow by integrating this identity once or twice
over a real interval. Bounded derivatives of tanh justify the
differentiations, with no continuation across a complex pole.

The regression in CG14 was checked explicitly:
\[
 \operatorname{Var}W_0=q-s_x^2/\lambda,\qquad
 \operatorname{Cov}(L_0,W_0)=b_a(Kf_a)_x-d_xs_x/\lambda .
\]
The residual pair is independent of \(Z=\xi_x\). Its characteristic
average, followed by the \(Z\) integration by parts, produces precisely
CG13; the two terms proportional to \(i d_xs_x/\lambda\) cancel.
The proof also covers a zero residual variance.
The full source variance cancels algebraically before taking absolute
values. This avoids the extra source-volume loss that would invalidate
a naive global Taylor estimate.

## 3. Complete remainder and powers

The nonlinear first-order terms of CG16 have exactly the same
coefficients as CG6–CG7. Its remainder is bounded by
\[
 C b_a^2\{(|n_x|+|d_x|)f_a(x)^2
                        +|(Kf_a)_x f_a(x)|\}.
\]
The quadratic identities of CG18 include both source legs and the
correct negative quadratic phase term.

For the actual finite stencil,
\[
 (MB)_{xx}=\beta(M1)_x,\qquad
 (DB)_{xx}=\lambda\omega_x,
\]
so \(d_x=(3\beta/2-\kappa\lambda)\omega_x=O(1)\).
Only \(n_x=(Km)_x\) needs the rough \(O(a^{-1})\) bound.
Paired smooth shifts give \(Kf_a=O(1)\); there are \(O(a^{-3})\)
active rows. The dominant mass is therefore \(O(a^{-4})\), not
\(O(a^{-5})\) or a global \(q\) times an ordinary score norm.
The two remaining quadratic source terms are at most \(O(a^{-3})\).
Subtracting CG21 identifies the estimated term as **all** of
\(\mathcal R_{\ge2}\), rather than a selected Gaussian projection.

The resulting \(b_a^2a^{-4}=c^2a^{2-2\Delta}\) vanishes for every
fixed \(\Delta<1\), in particular throughout the target interval.
The proof is uniform after conditioning on \(\sigma\) and thus proves
the full bounded-spin-record assertion. No (M) is needed.

CG22 is correctly restricted to \(H=1\): the separately established
CW28 physical Ward bridge does not admit an arbitrary attached spin
record. All four displayed error terms vanish in the target window,
but neither side of the main equality is asserted to vanish.

## 4. Fixed normal products

CG23 uses the actual Gaussian covariance of the sources. Under a real
source, completing the square shifts the auxiliary mean by
\(b_a\sum_jt_j(f_j)_a\), with the simultaneous \(C\)-shift of the
\(\psi\) mean. The degree-zero and degree-one projections remove
exactly the constant and linear terms of the shifted conditional mean.

Leibniz differentiation therefore selects subsets of the **labeled**
external legs as in CG24, with no missing factorial. The differentiated
nonlinear expectation has exactly three types of terms in CG25:
the derivative falling only on \(T\), once on \(Km\), or on \(T'\)
in the covariance correction. The quadratic expectation contributes
only through order two. Bounded derivatives and the same local mass
give CG26.

For fixed \(n\ge2\), Hölder and (M) pay the absolute residual spin
products; fixed \(n=0,1\) instead vanishes exactly. The author did not
differentiate a characteristic error estimate to infer moment bounds.
There is no uniform-in-degree conclusion or summation of a raw stress
power series.

## 5. Boundary of the conclusion

The first Gaussian term \(i b_a\mathcal J_1(f)\) remains and may carry
the leading transport. The local nonlinear spin coefficient
\(\mathcal J_0\) also remains. The Gaussian-parameter constants are for
one fixed \(\lambda\), with no mesh-dependent auxiliary limit.

This reduction is compatible with a large ordinary variance. Its
projection is an analysis operator in a joint coupling, not a physical
improvement of the stress. It proves neither a common nonzero Ward
amplitude nor the signed SCT shell estimate, and none of the remaining
field existence, moment, non-Gaussianity, OS, regularity or Möbius
requirements is silently added.

## 6. Evidence and remaining work

The reviewer read the complete CG manuscript from the shared file,
reconstructed the conditional projection and all Gaussian contractions,
and checked the estimates against the actual CW/GS definitions.
No numerical checker was used or needed. The general cylinder proof
GC is complementary and is undergoing a separate nonauthor review;
it is not used to make the present review circular.

The next concrete object is the original-spin pair
\(\mathcal J_0+i b_a\mathcal J_1(f)\), retaining its signs.
The separate spin-score manuscript may simplify its zero term, but
that prospective combination was not used to validate CG1–CG27.
