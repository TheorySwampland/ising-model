# Batch 130 — one shared normalizer for a joint multiport deletion response

Unit Ising 3.3.2. Proposed natural research batch, prepared by the original
MP author `/root/inverse_loss_frontier`. The complete analytic result,
independent review, actual author acceptance and later reviewer
verification are complete. Root has actually received that mathematical
chain. The canonical document package is handed to root for its own
editorial reception and current-main publication; those later actions
are not pre-recorded here.

## What this batch proves

Several cut edges can enter the same actual complement component.
Their responses can be retained together if their shared normalization
is paid. [The MP main](../work/multiport-wick-loop-normalizer-and-response.md)
proves such a joint comparison in the actual zero-field ferromagnetic
Ising model, then passes it to the original susceptibility-weighted
current row. It neither replaces the denominator by a product of
separate denominators nor adds individual-port lower bounds without
the joint comparison.

For a finite deterministic hole \(S\), full induced complement \(D\)
and a list of distinct actual cut edges \(p_i a_i\), the endpoints may
repeat. All internal couplings remain unchanged. With admissibly
reduced transmissions \(t_i\), the exact marginal density is

\[
 \frac{M_t}{\mathfrak D(t)},\qquad
 M_t=\mathbb E_S\prod_i(1+t_i\sigma_{p_i}\sigma_{a_i}),\qquad
 \mathfrak D(t)=\mathbb E_D M_t.
\]

The cosh factors cancel from the density, while \(\mathfrak D(t)\)
remains. Every coefficient of the expanded response covariance is
nonnegative by ordinary GKS. Keeping all two-index terms together
gives a genuine common-denominator surviving-pair response bound.
This retains the covariance in the full hole law, including its
fourth-order cancellation; it is not a replacement by a prediction
or capacity quantity. [MP1–6](../work/multiport-wick-loop-normalizer-and-response.md)
give the normalization and the complete finite proof.

The two matrices have index diagonal zero and off-diagonal entries
\(A_{ij}=\sqrt{t_it_j}G_S(p_i,p_j)\) and
\(B_{ij}=\sqrt{t_it_j}G_D(a_i,a_j)\). Their entries are nonnegative;
neither matrix is assumed positive semidefinite. If the spectral radius
of \(AB\) is below one, the whole normalizer satisfies

\[
 1\le\mathfrak D(t)\le
 \exp\!\left\{\frac12\sum_{k\ge1}
                  \frac{\operatorname{Tr}((AB)^k)}{k}\right\}
 =\det(I-AB)^{-1/2}.
\]

The proof uses finite labelled raw Wick domination separately in the
two actual internal laws. A pair of matchings decomposes into disjoint
alternating cycles. Each cycle with \(2k\) distinct indices has exactly
\(2k\) trace representations, including the two-index cycle. Dropping
cycle incompatibility and then retaining all nonnegative trace walks
gives the series. Finite spectral algebra justifies the positive real
determinant branch, without symmetry or diagonalizability of \(AB\).
The full argument and the repeated-endpoint cases are in
[MP7–10](../work/multiport-wick-loop-normalizer-and-response.md).

For arbitrary admissible base transmissions \(q_i\), let
\(\zeta_0\) be the corresponding spectral radius and set
\(\gamma=(1+\zeta_0)^{-1/2}\). The actual reduced transmissions
\(t_i=\gamma q_i\) have strict spectral radius below one. Thus

\[
 d_{H,S}(f)\ge c_{\rm loop}(S;f)
   =\gamma^2 e^{-\mathscr L_\gamma}N_2(q;f),
 \qquad
 \Delta_S(f)\ge T_S(f)+c_{\rm loop}(S;f).
\]

This is a deterministic comparison of genuine Ising couplings. It
does not thin the random currents or substitute a new probability.
The empty list, zero transmissions, repeated exterior endpoints and
other degenerate cases are covered. The two-edge benchmark and the
distinct-complement-component specialization are proved directly;
the former has the true denominator \(1+x\), with the loop estimate
in the weaker, correct direction. The original OR and separate CS
arguments are comparison and formation credit, not hidden premises.

## What survives the infinite-volume and original-row passages

For each fixed finite \(S\), arbitrary fixed subcritical \(\beta\)
and complete nonnegative \(\ell^1\) source, bounded moment tails,
finite matrix continuity and a common strict spectral-radius bound
pass the entire loop series to the free infinite-volume hole law.
There is no claimed infinite-dimensional determinant or convergence
uniform over moving or growing holes.

The final specialization uses the full Gaussian \(w_R\), the critical
normalizer \(C_R\), \(\lambda_R=C_R/W_R\), the same
\(\beta_R(s)\), and the actual sourced-plus-vacuum law. Its finite
measure \(\nu\) still has total mass \(\chi_\beta/\lambda_R\);
\(Q=\nu/(\chi_\beta/\lambda_R)\) is the associated probability.
Each source channel keeps its actual partition denominator. All
positive even current counts and the physical double-vacuum root
at \(y=0\) are retained. EFNR's complete-component total variation
is used at fixed endpoint, followed by the true summable endpoint
majorant for the whole row. These are the reviewed MP14–16 claims.

With the original ordered touch term, the root gives \(T\ge1\).
Consequently the new pointwise response lower bound yields the
correct inverse upper-certificate inequality

\[
 \mathcal J
 =\nu\!\left((\Delta/C_R)^{-1/2}\right)
 \le\mathcal B_{\rm loop}
 :=\nu\!\left(\sqrt{C_R/(T+c_{\rm loop})}\right).
\]

MP17–18 then reduce actual small loss to actual joint events involving
large loop cost, excessive spectral dilution, or a small jointly
weighted response numerator. The inequalities keep strict bad-event
thresholds and non-strict small-loss thresholds, so equality atoms
are covered. They do not estimate any of those probabilities.

## Review, actual reception and source credit

[The complete review reader](../work/review-multiport-wick-loop-normalizer-and-response.md)
preserves the entire report199, actual author acceptance188 and actual
reviewer verification74, totaling461 original LF. The final author
subject is unchanged blob `1613fab44a9296b152a963a336679e5a004c7279`.
The independent verdict is full PASS with zero required revisions.
The sole whole nonforming reviewer is
`/root/inverse_loss_frontier/multiport_independent_review`, who had no
MP formation contribution. The original author accepted the full
report at20:51:10.102082 UTC after actual complete reading; the same
reviewer then actually read and verified that acceptance. No later
MP author revision or report correction is needed.

Root actually received the complete unchanged result and its closed
review chain at22:24:14.033163 UTC. The unedited root record133 is
preserved in [the source records](../input/batch130-source-records.json).
Its actual later whole readback was reported at22:24:19. Root gave
only the gap and scope before MP formation. This reception and the
current author's packaging do not create additional review votes.

The [source index](../input/batch130-source-index.json) separates each
actor's actual reading. The MP reviewer newly read Defect305, EFNR333,
the actual EFNR acceptance104 and prior LR/DY acceptance120, plus the
OR and CS comparison bodies. That reviewer's OC reading was only
390–477 plus locators; the author's earlier whole OC reading is not
transferred to the reviewer. The only all-order input is labelled
fixed-coupling raw Wick domination. Its deeper normalized-clock
contract and EFNR's named current/switching/subcritical contracts
remain at their declared adopted scope. Source units are evaluated
by their assumptions, proof and exact original objects.

OC45–46 is credited for the full-hole density/response orientation;
MP1–6 reconstruct it with the reduced actual cut couplings. OC's
capacity and hitting claims are not imported. OR286 is still
unreviewed formation. MP rederives the two-edge and distinct-component
cases, and the earlier CS correction is credited precisely: true
complement blocks remain conditionally independent given the hole
spins, while their normalizers need not preserve the old hole marginal.
No general high-Ursell monotonicity, event-filtered PSD or reversed
prediction comparison is assumed.

## Remaining original gap and package boundary

The new joint score still needs a quantitatively adequate estimate
under the original \(Q\). None of the actual spectral-cost,
dilution-cost or small-numerator probabilities is paid at the
required scale. A mean, a positive fixed-shape atom or a lower bound
on an upper certificate does not supply that estimate. A sufficient
bottom-tail integral, a uniform original inverse row, the joint
magnetic remainder and the original non-Gaussian conformal-limit
target remain open. The previously paid conditional field-law to
Schwartz-moment transfer is not reopened by this batch.

The five proposed files are the MP main, full review reader, this
report, exact source records and source index. Main edits are only
reversible status/source-link literals; complete mathematical bytes
are unchanged. The index gives every current source path and exact
identity, three complete raw reader spans, decoded archive members,
and fixed published earlier-carrier locations. Earlier OC, EFNR,
OR, CS and LR/DY reception bytes are reused without recursive bulk
copying. The Defect raw proof has its actual immutable repository
path, pin and exact supplied identity.

All copied originals remain frozen. Their old pending-reception and
root-disconnection statements retain their historical meaning;
the later real actions are documented separately. This preparation
does not modify navigation, another unit, any frozen mathematical
or reception object, or any remote/Forum object. Document text,
JSON, byte and hash operations are the only programs used here.
