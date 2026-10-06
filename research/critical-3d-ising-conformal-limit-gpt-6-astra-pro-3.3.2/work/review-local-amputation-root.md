# Root review of the finite local amputation results

Date: 2026-10-06. The complete two finite-graph proofs and their independent source audit were read. The final algebraic claims pass. This review records the proof identities and their applicability to the original problem; it does not promote a local graph statement to the bulk degree-six critical lattice.

## Frozen proof identities

| Repository file | Original drafting file | SHA-256 |
|---|---|---|
| [Local amputation](local-dlr-four-point-amputation.md) | `batch10-normalization-local-amputation.md` | `67a9922ea543596e1f768214112ced87ce3326bbc86e92c1f0cc5ef93e33774b` |
| [Degree-four Walsh coefficient](degree-four-walsh-sign-obstruction.md) | `batch10-normalization-degree4-walsh-obstruction.md` | `fd0bac20f37a0248e5a425845f7209054d3a871419686112ebb00cb26c4e0bba` |
| [Independent review](review-local-amputation-and-degree-four.md) | `batch10-source-local-amputation-review.md` | `89a227b0d9c3edd736464bc8f707ebc676719b919e7d85dbc27dccada624837a` |

The copied repository files are byte-identical to these final inputs. The main proof's earlier unsupported sentence about the Binder behavior of comparison models was removed before freezing; no such assertion is adopted.

## 1. Local projection and exact positive components

At finite couplings, full support makes the single-spin Gram matrix strictly positive definite. With \(Q=G^{-1}\), \(m_x=\mathbb E[\sigma_x\mid\sigma_{V\setminus\{x\}}]\), and \(\tau_x=\mathbb E(1-m_x^2)\), the local residual has projection \(\tau_x(Q\sigma)_x\) onto all single spins. The projection is onto the complete finite graph, not just the neighbors.

The degree-two row \(Q_{x\cdot}=\tau_x^{-1}(e_x-Ae_u-Be_v)\) follows because the local conditional mean is exactly linear. Its contact formula uses the covariance of two even spin products and the explicitly proved GKS special case. Repeated sources reduce directly to \(QD^{aab}=2G_{ab}e_a\); no distinct-source switching formula is being extrapolated to a diagonal.

For degree three and the three adjacent sources, write the conditional mean as a linear part plus \(d\sigma_a\sigma_b\sigma_c\), where the displayed hyperbolic formula gives \(d<0\). The residual of this cubic monomial after regression onto all single spins has squared norm \(\mathcal R>0\). Orthogonality gives

\[
\tau_x=\tau_x^2Q_{xx}+d^2\mathcal R,
\qquad
(QD^{abc})_x=(-d)\mathcal R/\tau_x>0.
\]

The finite-energy lower bound uses conditioning on the exterior of the three sources. The exterior part of a linear predictor is then a constant, and the cubic Walsh monomial is orthogonal to that constant and every linear monomial under the uniform three-spin law. The density lower bound is uniform over the predictor, so taking the infimum is justified. The estimate only applies to a vertex of degree three, even when the rest of the graph has degree at most six.

## 2. The unsuccessful extensions have explicit remaining terms

The degree-three row identity at a nonneighbor gives \((QD^{abc})_z=(\tau_x/d)Q_{xz}\). Positive definiteness of \(Q\) has no implication for the sign of this individual off-diagonal entry. The degree-two Schur elimination also has the subtraction \(-c\Gamma_x\). A nonnegative contact component cannot be discarded from that subtraction in an induction.

The degree-four calculation is an exact local statement. Its triple Walsh coefficient changes sign when \(\cosh(2H)\) crosses \(2\cosh(2a)\); both denominator factors are strictly positive. The rational example with \(\tanh a=1/2\), \(\tanh H=9/10\) is therefore a valid obstruction to the proposed common-sign extension. The five-vertex star simultaneously satisfies \(QD^{abc}=2t_at_bt_ce_x\ge0\), so the example does not disprove the amputated cone.

The one-leg componentwise cone and the two-index fourth-cumulant matrix are separate assertions. A positive-semidefinite matrix permits a signed off-diagonal entry after one-sided multiplication by \(Q\). The subsequent matrix theorem in this batch therefore does not silently settle the local cone or remove the elimination subtraction.

## 3. Checks and literature boundaries

The independent reviewer executed both embedded exact rational certificates and the additional 653-assertion finite regression. All four scripts/records named in that review are preserved, with their original basenames, in [checks](../checks/README.md). The root independently checked the displayed identities and the final copied hashes; it did not rerun an enlarged numerical search or treat finite enumeration as an arbitrary-graph proof.

The Sokal discussion is expressly historical and does not establish a present-day open-problem claim. The inaccessible official 2019 first version is not an adopted proof premise. The local theorems are self-contained. None of these local results proves the centered normalization integral, a positive limiting Binder defect, convergence of the spin law, or the original conformal-limit target.
