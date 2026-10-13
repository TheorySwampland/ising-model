# Independent review of UTH71: unbalanced two-hub root transfer and cubic six

**Unit:** Ising 3.3.5. **Natural batch:** 71. **Reviewer:** `/root/resume_slp_reception`.
**Verdict:** PASS for the complete frozen finite scope UT1–UT26 and every
unnumbered mathematical and boundary statement. Required mathematical fixes: **0**.
Required source or scope fixes: **0**. This review supplies **one new complete
nonauthor mathematical vote**, conditional only on completion of the actual
final readback and external handoff described below. The original 3D goal is **OPEN**.

## 1. Independence, actual scope, and exact manuscript

The mathematical authors are `/root/resume_cdf_reception` and `/root`.
I did not propose, derive, edit, or read UTH during its formation. I began this
review after its author freeze and after handing off batch 69 publication
preparation. This is an independent mathematical check by a nonauthor within the
same collaborating team, with known authors; it is not blind or institutionally
independent review. No author's check supplies an independent vote.

I previously reviewed RSC2, CKG67 and CPD69 and coauthored MCS63 and STPL64.
Those relationships are disclosed, and none of those votes is transferred here.
I was not a BTH68 author or reviewer. BTH's accepted status and existing vote
are attributed to their actual actors. My present vote concerns this new proof.

The frozen UTH main has 14,047 bytes and 392 LF, SHA-256
`9f89b7fefab47de2dbbc6b2801f1c739b0a3a2b40955e9e2a544b0453a642c6f`.
Its Git blob is `bada71d09d2fcfd9fa98f0173c5953b8b71d730b`.
The frozen source has 16,793 bytes / 220 LF and SHA-256
`901c94374eee51019ba4c86ed2961a525a21b5f46a0e34249faf7c15494dbddc`.
The author freeze has 3,921 bytes / 115 LF and SHA-256
`81aceef2f652515c9925762e844e6cc7204836d2c742a29cc773e974f84a8154`.
All three were actually read in full; the adjacent evidence identifies ranges
and untruncated outputs. I also read the actual formation gate and root's
author-reading control in full, without signing those actors' records myself.

The mathematical review is manual. Administrative byte and JSON checks are
separate. No numerical examples, mathematical program, simulation, enumeration,
CAS, or received helper were executed. AGENTS2 was not read.

## 2. Original current law and exact scope: UT1–UT5

The law remains the original complete source-plus-vacuum integer-current law.
The two physical source marks remain present when their parity sources cancel.
Positive even current counts remain in the support. Raw zero channels are
interpreted before normalization. The ordered triple sum includes every
coincidence and both hub and leaf rates. Covariance-matrix PSD alone supplies
no off-diagonal entrywise sign; the proof never uses it as such.

The new full graph theorem is exactly finite zero-field, free-boundary
`K_{2,n}`, `n >= 2`, with all `A_i,B_i` strictly positive and finite and with
no additional edges. The two couplings at a leaf and the couplings across
leaves can all differ. The entrywise sign holds for every original finite
nonnegative rate vector. Adaptation `qF <= w` is used only for the final
fixed-root bound with the complete original source `w >= 0` and `F=Gw`.
The local transfer lemma has a broader arbitrary-core scope, but the global
hub sign is not extended to that broader class.

## 3. Local root transfer on an arbitrary core: UT6–UT12

For a root adjacent only to the two hubs, the fixed-hub-spin conditional
mean is exactly `a_v sigma_h1 + b_v sigma_h2`, with
`a_v=(s_v+d_v)/2`, `b_v=(s_v-d_v)/2`. Strictly positive couplings give
`s_v>|d_v|` and thus positive coefficients. When both hubs and the root are
retained, this is the stated same-induced-graph correlation identity for
a column different from the root. It does not require deletion-matrix PSD.

The delicate part is the branch with exactly one deleted hub. I independently
checked the original current weights. On the branch `h2 in D, h1 not in D`,
a retained non-source root contributes `cosh(A_v)^2`: the crossing edge to
the deleted hub has zero count and the remaining edge is even in both
currents. A root in `D` contributes `sinh(B_v)^2`: both counts on its edge
to `h2` are even, with at least one positive. Both choices preserve the
core parity and connectivity conditions. Their ratio gives precisely the
retention probability in UT8.

The product identity
`cosh(A+B)cosh(A-B)=cosh(A)^2+sinh(B)^2`
and the difference-of-tanh formula show that retention probability times
`tanh(A)` equals `a_v`. The opposite branch gives `b_v`.
Two distinct such roots are separate pendants on this branch, so their
conditional local weights multiply. Integrating a retained zero-field
pendant multiplies the core partition by a constant and does not change
the core hub-to-column correlation. The restriction `c != r,s` is essential
and is expressly retained.

If neither hub is deleted, a non-source root with no other neighbors cannot
belong to `D`; the transfer is pointwise. If both hubs are deleted, a
retained root is isolated and its off-root column correlation is zero.
These cases justify both moment identities UT9 under the same original
`Q_ab`. Subtracting the first-moment product proves UT10 for distinct roots.
A hub root uses the corresponding coordinate vector. Equal roots are
explicitly excluded from that identity and are handled as variances, which
avoids losing the extra conditional retention variance.

The comparison with `q'` is a proof device on the same original graph.
Every removed source occurrence makes a root variable identically zero.
For a root appearing only as the column, the covariance is
`P(k in D) E[T_xk] >= 0`, since the other variable vanishes on deletion
of that column. Thus the removed terms are nonnegative. The remaining
ordered terms meet the transfer restrictions and give UT12 by linearity.
Diagonal hub entries are sums of variances, so a nonnegative hub cross
entry for every rate vector implies all root entries. Original rates are
restored in the comparison; no observation law or source is replaced.

## 4. Unbalanced partition and distinct-slot defect: UT13–UT17

The four fixed hub-spin assignments give the normalized partition
`Z=(P_++P_-)/2`. The two conditional leaf means are `s_i` and `d_i`,
giving the exact hub-leaf and distinct-leaf correlations in UT14.
Here `0<b<pi<1` and `0<x_i<theta_i` follow from positive finite couplings.
The three different uses of the letter b are disambiguated in the manuscript.

For distinct leaf sources, the one-hub branch has an odd-times-even source
edge weight `sinh(A_i)cosh(A_i)` and, at every other leaf, the sum of
included and retained weights `sinh(A_l)^2+cosh(B_l)^2=z_l^+ z_l^-`.
These are full integer-current sums. They yield the two raw branch masses
`pi b (s_i+d_i)(s_j+d_j)` and `pi b (s_i-d_i)(s_j-d_j)`.
The manuscript correctly divides by `g_ij` only when interpreting them
as probabilities; UT17 uses the raw masses and hence cancels the two
normalizing factors exactly.

Two distinct source leaves must have a hub in their connecting component.
The two hub-to-third-leaf variables therefore live on mutually exclusive
one-hub branches. Their joint moment is zero. The conditional root transfer
means and `a_l b_l=x_l/4` give exactly `-c x_i x_j x_l` after multiplication
by `g_ij^2`. This coefficient is symmetric in the three labels even though
the couplings are not. No BTH termwise sign table is silently applied to
the unbalanced graph; the all-root result instead uses the new transfer.

## 5. Directed repeated-source coefficient: UT18–UT21

For the marked vacuum-pair root `i`, both hubs survive exactly when
`D={i}`. Its probability is `Z_{V minus i}^2/Z_V^2`, with the physical
root retained as a mark despite source parity cancellation. Every other
branch makes the product of the two hub-column variables zero.
Applying the partition formulas on this induced graph gives UT18, including
the term with a minus sign involving `d_j^2`. No induced hub correlation
is used as a denominator.

The RSC2 mean formula is `E_Qii T_kj=G_kj-G_ij G_ki`. Substitution gives
UT19. I expanded the product and checked the cancellation in UT20:
for `u=s_i s_j`, `v=d_i d_j`, `g=pi u+bv`, the intermediate expression
`-pi^2 u^2+b^2 v^2+2g(pi^2 u-b^2 v)` equals `(pi-b)g^2` using
`pi+b=1`. The remaining term produces
`R_ij=g_ij^2[pi^2(1-s_i^2)-b^2(1-d_i^2)]`.

The ratio of squared hyperbolic cosines then gives UT21. The omitted
factor is the source index i, so the coefficient is genuinely directed;
one cannot replace it by `R_ji`. Every denominator is positive for each
stated finite model. At `A_i=B_i`, all `d_i=0` and `theta_i=1`, and
the exact formula agrees with the previously accepted BTH coefficient.
This is an algebraic specialization, not a newly assumed limit theorem.

## 6. Six-term compensation and complete rates: UT22–UT25

The correlation lower bound remains valid when the `d_i` have different
signs. Since `b<=pi`, it is bounded below by
`pi(s_i s_j-|d_i d_j|)`. This positive difference is at least
`pi sqrt(x_i x_j)` because the difference of squares is
`(s_i|d_j|-s_j|d_i|)^2`. This verifies the otherwise potentially sensitive
sign step in UT22 without a common sign assumption on the imbalance.

Expanding the finite product in UT21 keeps only nonnegative terms. Its
linear terms, followed by dropping the j term, give UT23 with the ratio
`theta_i/theta_l` intact. This ratio cannot be deleted term by term.
For a fixed unordered triple, the six directed terms have common factor
`x_i x_j x_l`; each theta occurs twice in the numerator and twice in
the denominator. The product of the six rate-and-ratio monomials is
exactly `(q_i q_j q_l)^6`. AM–GM therefore supplies the required factor
six and works for zero rates as well. This proves UT24 with coefficient
`4c`, while the negative complete distinct sector has coefficient `c`.

I also checked the exhaustive ordered-slot bookkeeping for the hub cross
entry. A hub in a source slot deletes the corresponding root. If a hub
is the column and the sources are two distinct leaves, at least one hub
is deleted and the cross product variables give a zero covariance.
The all-distinct leaf sector is exactly `-c S`. Among repeated leaf slots,
only `(i,i,j)` survives; it has coefficient `q_i^2 q_j`, with no factor
three, because the other two placements delete the column. The remaining
repeated slots involving hubs are nonnegative by general-graph RSC2.
All original hub rates stay in this remainder. Thus UT25 is an exact
decomposition followed by a valid lower bound.

For `n=2` the distinct sum is empty. For at least three positive leaf
rates it is strictly positive, so the negative distinct-sector statement
is also correct. This does not contradict PSD of that sector or positivity
of the completed entry. Combining UT25 with UT11–UT12 proves the stated
all-root, all-original-rate result.

## 7. Full-source retained cubic, degeneracies, and unpaid scope

I checked CDF's original CF8–CF21 interface, including its repeated-mark
and raw-zero conventions, disjoint-component identity and the matrix
equality CF21. Contracting that equality with the complete original w
gives UT26. RSC2's full main was also reread, including its actual
repeated-source square proof, conditioning identity, and ordered-slot
coefficients. These direct proofs support the interfaces used here;
the source's existing votes are not substitutes for this review.

Entrywise `K>=0` and `w>=0` make the defect subtraction favorable.
The original adaptation implies `GD_q F=G(qF)<=Gw=F`, and nonnegative
matrix iteration gives its third iterate. Division is only by `F_k>0`,
so zero root rates are included. The retained fees are nonnegative:
in particular `tr(AB_D^2)` is a sum of products of nonnegative entries,
without asserting that `B_D` is PSD. This proves both retained and bare
upper bounds at each original fixed root.

All-zero q makes the fees zero. An absent positive F root has no normalized
root law. On the connected strict graph, nonzero w makes all F entries
positive. The proof needs finite-model positive denominators, not a uniform
gap over the graph family. Zero coupling limits, extra edges, arbitrary-core
hub signs, general-graph entrywise signs, and optimal bare constants are
not claimed. The already established forest treatment of `n<=1` is only
an attribution, not a new result of this manuscript.

There is no payment of the original common-output positive-time weighted
exit, moving Hessian, or nonlinear remainder. None of the full 3D all-real-
mesh, pure-power normalization, full Schwartz-test, unique non-Gaussian,
Schwinger/OS/clustering or conformal conclusions is declared solved.

## 8. Direct source checks and finalization

I independently replayed the 13 actual direct descriptors and 12 necessary
original JSON-node routes. The actual original carrier nodes were resolved
and matched to current target bytes; the check was not merely a hash of the
author's prepared route list. Source 14, freeze 2, formation-gate 4 and root
reading 1 current descriptor occurrences all match. The actual BTH acceptance
fields match their carrier, and its seven identities remain unchanged.

The source's 13-object protection and the formation gate's 16-object
protection were reconstructed. Adding that actual formation gate yields
17 protected input objects, manifest SHA-256
`4c770733b0ab955075a2ae5edc46b1f3aaf90200c4f777787d78d3247289bcc4`.
The original 12-route digest is
`0988a4d43c8e2f1f16f61f2284b95398232ff45e302465edc079372fc58eef11`.
No unrelated recursive ancestor table was replayed or claimed read in full.
Instruction identities refer to their actual local cache bytes; they are
not represented as byte-identical to remote canonical copies with one less LF.

The evidence separately records actual semantic reads and administrative
verification. BTH main and source, RSC2 main, and the BTH author gate were
read in full. CDF was read at necessary lines 1–420, not claimed newly read
in full at 934 lines. Author-attributed history remains attributed to authors.

At the moment this review and its evidence are saved, their own final FULL
readback is still pending. Only after the actual untruncated reads will a
separate reviewer external gate bind their final bytes, record those reads,
repeat the direct checks and extend protection to the new review pair.
That actual later handoff closes this save-time statement without rewriting
the frozen review. No author acceptance or publication is pre-signed here.

**Final mathematical decision: PASS at the stated finite scope; 0 required
fixes; one new nonauthor vote after the real final handoff; original goal OPEN.**
