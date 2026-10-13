# Independent review of PLC72: original pendant-leaf cubic closure

**Unit:** Ising 3.3.5. **Reviewer:** `/root/resume_cdf_reception`.
**Decision:** **PASS for all frozen PL1–18 and unnumbered finite statements.**
Required mathematical changes **0**, required source/scope changes **0**.
This is **one new complete nonauthor mathematical vote** for PLC72.
Authors contribute zero independent votes; earlier votes transfer zero.
The original critical 3D non-Gaussian conformal scaling limit remains **OPEN**.

## 1. Qualification, frozen object and actual reading

PLC's authors are `/root` and `/root/batch59_adoption_resume`. I did not
participate in PLC formation or read its forming files. The actual first
opening was its final formation gate after completing HET73 formation,
followed by the frozen PLC main at 04:55:11 UTC. This is a nonblind same-team
review, not a claim of institutional independence.

I am an author of RSC2, UTH and HET and formerly assisted actual CDF reception
without adding a mathematical vote. RSC2 is therefore an accepted predecessor
whose authorship I disclose, not a newly independently certified result here.
After PLC had already been frozen, and before opening it, I separately
proposed a low-degree-root reduction to root in another research direction.
That proposal was not a contribution to the frozen PLC text, its pendant
rate-elimination formula or its attached-tree proof. Neither that proposal
nor any predecessor author's/reviewer's vote is counted in this review.

The exact main is 14,940 bytes/328 LF, SHA-256
`b490b9dc92a82aa95a613d696f7cc34833e0a0cd4e8ac5798f4d6d942c544e82`.
The source is 22,599 bytes/326 LF, SHA-256
`e49654c5d1adcf62305cd0d12de025da23ed5623a6cfe78a26df249af38ebd80`.
The freeze is 4,715 bytes/120 LF, SHA-256
`fb146d51f492c88cfd4d099c5ee73d8bfd3a14b1c50b65ca0b9e8042d22f615a`.
I actually read all three in full, the formation gate FULL171 and root's
reading record FULL42. Necessary CDF lines 1–170 and 300–410 and RSC2 lines
1–250 were freshly read, including the repeated-source square proof and all
physical coincidences required by PL4. I also read the actual CDF/RSC2
acceptance texts FULL59/FULL141 and gates FULL131/FULL199. No fresh FULL
claim is made for all historical ancestor sources or review evidence.

## 2. PL1–4: the original law and the correct closure premise

CDF CF8–9 gives the normalized spin/current partition convention, the
component factorization and the full-source mixture. In each finite graph,
nonnegative current sums converge absolutely, so decomposing the component
and summing the remaining two currents yields exactly PL1. A coincident
source retains its physical mark; Q_vv has mass one. A zero-correlation
channel remains the zero raw measure.

PL2 preserves all ordered source/column slots and the original rates. It is
a sum of covariance matrices and therefore PSD, but that alone gives no
off-diagonal sign. The closure premise must be entrywise sign for every
finite nonnegative rate vector. The auxiliary q-prime need not satisfy an
adaptation bound. The manuscript keeps these two facts distinct.

RSC2 RS3–4 gives the mean defect and nonnegative same-column covariance
under Q_vv for c distinct from v. Its proof retains the nonnegative raw
avoid-square and divides only by 1-G_vc squared, which is positive for
distinct finite-support spins. If c=v the column is zero under Q_vv and
the mean formula also vanishes since G_vv=1. All row coincidences and raw
zero cases used in PL4 are therefore covered. No general association of
arbitrary component functions is imported.

## 3. PL8–11: all three marked-endpoint cases

Zero-field integration of the new leaf multiplies the normalized partition
by cosh J and leaves all core correlations unchanged. Its correlation to a
core spin is t times that of v, proving PL8. For a pair of original currents,
the normalization is Z-plus squared times the displayed full-graph channel
correlation. Removing a fixed marked component leaves two unrestricted
vacuum currents on the complement. This recovers precisely the original
component law, rather than a percolation substitution.

With both physical endpoints in H, the degree-one parity constraint makes
both edge counts even. Their sums are cosh J each, independent of the
core currents and their parity constraints. Both counts zero has probability
cosh(J) to power minus two, so their union is positive with probability
t squared. If v is in the core marked component, exactly that positive
event adds r; if v is outside, r cannot join the marked component. The core
component retains law Q_ab, including a=b. Core deletion correlations do
not change: a retained leaf is either a zero-field pendant or isolated.
The two cross-correlation identities PL10 hold also when v is deleted and
r survives isolated, since both corresponding off-root entries are zero.

With exactly one endpoint r, its source edge count is odd and positive;
the vacuum count is even. Removing the edge transfers the core source to
v, yielding Q_vb. At b=v the parity cancels but the physical root v remains
marked. Both r and v are deleted. The multiplier is exactly t G_vb,
including raw zero-channel handling.

With both physical endpoints r, both edge counts are even and both core
currents are vacuum. The zero union leaves the marked component {r}; the
positive union adds the original vacuum-pair component of v. Consequently
the core deletion matrix is the deterministic G with probability 1-t squared,
and the Q_vv deletion matrix with probability t squared. The independence
used here is exactly the current edge/core factorization. The complete
positive-even branch is retained, proving the mixture PL11.

## 4. PL5–6 and PL12–13: exact core correction and ordered rates

For the mixture in PL11, the law of total covariance gives
\[
t^2\operatorname{Cov}(X,Y)
+t^2(1-t^2)(G_{kc}-EX)(G_{xc}-EY).
\]
PL4 turns the last product into G_kv G_xv G_vc squared, including c=v.
This is PL12. As a matrix in k,x it is a covariance plus a rank-one
matrix with the stated nonnegative coefficients.

I separately expanded the three ordered source cases. For a,b in H, column
r contributes t squared times column v, so these terms shift only the column
rate. Exactly one source r contributes t squared q_r in place of that source
rate at v, once for each of the two ordered placements. Its v column is
deleted, making any additional column-rate shift there zero. With both
sources r, PL12 is multiplied by q_r squared and the original core q_c.
The double-source term already present in K_H(q-prime) has coefficient
t to power four times q_r squared times the old Q_vv covariance. Its
additional column-v contribution vanishes as well. Subtracting it leaves
exactly
\[
q_r^2t^2(1-t^2)\sum_{c\in H}q_c
\{\operatorname{Cov}_{Q_{vv}}(T_{kc},T_{xc})
  +G_{kv}G_{xv}G_{vc}^2\},
\]
which proves PL6 with no missing factor two or three.

The correction uses original q_c. At c=v the covariance is zero but the
rank-one term is G_kv G_xv; changing q_c to q-prime_c creates a false cubic
leaf-rate term. For a singleton core, K_H is zero and the surviving core
indicator under Q_rr is Bernoulli with parameter 1-t squared. Its variance
gives q_r squared q_v t squared times (1-t squared), verifying PL13 directly.
When q_v=0 it is zero, while the proposed erroneous replacement would be
positive. This is a hand check of the exact coefficient, not numerical
evidence substituting for the general expansion.

Every correction entry is nonnegative by PL4 and ferromagnetic correlations.
The correction is also PSD because it is a nonnegative sum of covariance
and rank-one matrices. These two sign statements are separately justified;
neither is inferred solely from the other.

## 5. PL7 and PL14: the new physical root

A source occurrence of r deletes its entire row, so only a,b in H remain.
For each core column the first variable is exactly t times the v-row
variable, giving t K_H(v,x;q restricted to H), with no rate shift.
For the r column, the first variable is its retention indicator and the
second vanishes on deletion. Thus their covariance equals deletion
probability times the second mean. The former is t squared times the core
hit probability at v; the latter is t times the core mean T_xv. This proves
the t cubed factor in PL14. Multiplying by G_ab squared converts the two
normalized expectations to the two raw expectations in PL7.

There is no claim of independence of the two core functions in that
product. It comes from the indicator covariance identity itself. Every
factor is nonnegative, and a zero raw channel gives zero directly. Together
with the variance diagonal and symmetry, PL6 at q-prime and PL7 at the
unshifted rates prove P(H-plus) from the all-rate premise P(H).

## 6. PL15–18: attached trees, matrix comparison and full source

Successive removal of terminal noncore leaves applies the same linear
rate transfer, now including rates already accumulated from descendants.
Each original rate therefore reaches its unique attachment vertex with
the product of tanh-squared edge factors along its unique path. Finite
tree induction proves PL15 and its independence of the removal order.
Separate attached trees may share their single attachment vertex; they
have no additional inter-tree or core edges. No multiple-attachment block
operation is asserted.

At every elimination, the exact core-block difference is entrywise
nonnegative and PSD without assuming the sign of the remaining K itself.
Restriction to the original core takes a principal submatrix, preserving
PSD and entrywise nonnegativity. Telescoping the finite sequence therefore
proves both claims in PL16. To cover new roots as well, reverse the
construction and invoke the whole-graph one-leaf closure at each addition.
The all-unadapted-rate core hypothesis persists at each step. No adaptation
condition is required for q-prime or q-effective.

Only for PL18 is the original full source on the final graph chosen and
adapted. CDF CF21 contracts with that entire w to give the exact retained
identity. The proven full-graph entrywise sign makes the defect subtraction
favorable. The original qF<=w and nonnegative G give GD_qF<=F, and its
third iteration proves the fixed-root bound. Division is only by F_k>0;
zero root rates and all source-free observed blocks remain covered. The
F_k=0 case keeps only the raw identity. The scalar retained trace fees
are nonnegative by entry products, without a PSD claim for deletion B_C.

The one-vertex core recovers finite trees. An arbitrary cyclic core still
needs its separate all-rate sign theorem. No new sharpness, positive-time
covariance order, original Gram exit fee, nonlinear budget or 3D scaling
limit follows from this graph transformation alone.

## 7. Source replay, attribution and finalization

My separate administrative replay opened all 19 actual direct objects and
resolved the 15 original carrier nodes. It explicitly checked RSC2's older
ends_lf and git_blob field names against final_lf and git_blob_sha1; it did
not silently skip those fields. Both actual dependency acceptance field
maps and the complete embedded root reading record match their carriers.
The source19, freeze21 and formation-gate22 protection manifests reproduce.
There are 24 source, 5 freeze, 7 formation-gate and 1 root-reading descriptor
occurrences, including duplicates. Adding the formation gate gives 23
protected inputs. These checks protect identities; they are not proof votes.
No unrelated recursive ancestor replay or unperformed FULL reading is claimed.

Root's historical reading is FULL prior328 plus its actual corrected header,
not a fabricated fresh root FULL of the final bytes. Earlier candidate and
pending labels are save-time history closed by actual later gates. CDF's
old reviewer self-handoff is not invented. Formation-era paths identify
actual scratch carriers and do not promise automatic resolution after a
future publication copy. Publication mapping is a separate parent workflow.

The new mathematical content passes in precisely the frozen scope. CDF and
RSC2 retain their prior results and actors. Full 3D non-Gaussian conformal
scaling, arbitrary cyclic-core sign and the original positive-time budgets
remain **OPEN**. No author acceptance or publication is signed by this reviewer.

All mathematics was checked by hand. uv Python was used only for administrative
text, JSON, paths, bytes, hashes and timestamps. No mathematical program,
simulation, enumeration, CAS, received helper, old checker, AGENTS2 read,
input edit, other-unit modification or remote action was used. This review
and its evidence await actual saved FULL readback; the later external handoff
will record that completion and the fresh final byte gate without rewriting
the saved historical pending statement.
