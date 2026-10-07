# Independent check of the boundary refresh deductions

Date: 2026-10-07, batch 8. Reviewer: root, independently of the
packet-transfer author. **The new exact weighted-norm and overlap
deductions in §§4–5 pass.** The complete local refresh was read.
The root also read the complete pinned markov-boundary-gluing and
square-root-plane-contacts main manuscripts. Their peer-review reading
and historical dependency limits are those explicitly recorded by the
author in §1; this is not a second full audit of every source in the
contact theorem's history.

## 1. The boundary measure and its remaining weight

In the finite \(D\cup B\cup O\) geometry, with no direct \(D\)--\(O\)
edge, integrate the two induced interior free laws. Their positive
partition factors multiply:
\[
 d\mu_B=\frac{V_DV_O}{Z_{DO}}d\mu_B^0,\qquad
 Z_{DO}=E_B^0[V_DV_O].
\]
For an observable in \(D\), the conditional mean is \(U_X/V_D\).
Direct substitution into the squared prediction error gives
\[
 E|m_X-P|^2
 =Z_{DO}^{-1}E_B^0[(U_X-PV_D)^2V_O/V_D].
\]
All internal boundary interactions remain in \(\mu_B^0\).
Thus the factor \(V_O/V_D\) is mandatory in general and equals one
in the genuine reflected geometry. Removing common cut-bond
\(\cosh\beta\) factors from both \(U\) and \(V\) does not change the
identity. No comparison of random signed boundary fields is invoked.

The measure \(\omega=(V_O/V_D)\mu_B^0\) is a positive finite measure,
but positivity alone does not make it an Ising ferromagnetic measure
or make its Walsh Gram entries nonnegative. The stated caution is
therefore justified; no actual inequality is inferred from an
unproved GKS property of this weight.

## 2. Quadratic comparison and the reflected fourth defect

For the definitions in §4.2,
\[
 r_i=\|U_i\|_\omega^2/Z_{DO},\quad
 R=\langle U_1,U_2\rangle_\omega/Z_{DO},\quad
 Q=\|U_{12}-CV_D\|_\omega^2/Z_{DO}.
\]
The last identity uses \(C=E[M_1M_2]\), so the centered residual has
zero actual mean. Multiplying \(Q\le r_1r_2+R^2\) by \(Z_{DO}^2\)
proves the exact equivalence (4.5), including its single
\(Z_{DO}\) on the residual-norm side.

In the reflected box, conditional independence gives
\[
 Q=E[M_1M_2\theta M_1\theta M_2]-C^2.
\]
The other two Wick products are \(r_1r_2\) and \(R^2\).
Consequently
\[
 -\kappa_4(M_1,M_2,\theta M_1,\theta M_2)=r_1r_2+R^2-Q.
\]
Substituting the norm identities yields precisely (4.6).
It is a signed Gram difference, not positivity of the fourth-defect
kernel on arbitrary signed test combinations. Its nonnegativity
for these positive sources follows from the established actual
Lebowitz inequality; a uniform strict gap has not been proved.

The stronger comparison involving
\(\operatorname{Var}(m_1m_2)\) contains \(U_1U_2/V_D\) in the same
weighted norm. The denominator therefore returns at that nonlinear
step. Nothing here closes the older arbitrary-region inequality.

## 3. What the positive expansion does not approximate

The pinned gluing main gives a finite full-current parity mixture
for \(\|U_X\|_0^2\). Its disjoint-cycle orbit weights have a
uniform positive toggle probability, and exponential Markov
correctly bounds low normal-parity cardinality. This controls the
positive coefficient truncations \(U_X^{\le K}\) and \(V^{\le K}\)
in their own norms.

A predictor \(PV\) retains the entire \(V\). Its coefficients are
an XOR convolution, and \(U_X-PV\) has signed cancellations.
The low-order positive truncation estimate is therefore not an
estimate from below on the best predictor residual.
The normalization \(\|U_X\|_0^2\) also differs from the plane
partition normalization \(Z=\|V\|_0^2\). These distinctions are
explicit in the refresh and remain necessary.

Fixed mesh and a fixed finite regression space have convergent
finite Gram matrices with strictly positive definite limits, by
finite energy on the fixed spin support. This justifies the
outer-volume passage only. It does not justify a uniform inverse
as the mesh or polynomial space changes, or interchange the
subsequent limits.

## 4. Selected plane contacts and the two-component overlap scale

The root checked the complete selected-envelope calculation in the
pinned square-root main: a logarithmic bubble forces positive
limsup of \((r+1)^{3/2}q(r)\); bounded and unbounded cases give the
required uniform past envelope by different choices of scales.
The plane sum has order \(R^2h_j\); the endpoint legs and the
source denominator are each comparable to \(h_j\).
The one/two-hit formulas then give the stated second-moment
ratio and \(\sqrt R\) contact threshold. As in the refresh,
the native bubble premise and critical fixed-source total-component
finiteness retain their separately identified imported status.

For two independent experiments under that theorem's actual
source-plus-vacuum law, the occupation marginals satisfy
\(c h_j\le p_i(z)\le C h_j\) uniformly on the plane patch.
Independence **between the two experiments** gives
\[
 E|D_1\cap D_2|=\sum_zp_1(z)p_2(z)\asymp R^2h_j^2.
\]
No independence of visits within one component is assumed.
Independent deterministic endpoint mixing preserves the same
constants. Thus the lower input \(h_j\ge cR^{-3/2}\) supplies only
a lower bound of order \(R^{-1}\) for this first moment.
If \(Rh_j\to0\) on a sequence, the upper half of the same estimate
and Markov do imply vanishing intersection probability there.
The manuscript correctly does not assert that this alternative
actually occurs in the critical Ising model.

The finite-subset example is only a counting calibration. Neither
it nor the older augmentation chain is called a counterexample
to the cubic critical model. The selected contact theorem is
macroscopic and therefore is not itself covered by the small-root
heat-sector obstruction. The missing step is its comparison with
the correct two-unaugmented-current heat experiment.

## 5. Final boundary

The exact formulas (4.2)–(4.6) and the conditional overlap
calculation (5.1) are approved. The refresh correctly preserves
selected-scale versus all-scale quantifiers, fixed positive
probability versus high probability, one augmented versus two
unaugmented current laws, and the distinction between vertex
contacts and conditional parity source sets.

No new actual fourth-defect lower bound or strong microscopic-plane
prediction theorem follows. The next signed boundary residual and
correct-current intersection problems are now more explicit.
