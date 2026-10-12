# Independent review of the edge response obstruction

Unit Ising 3.3.8, batch 15. Reviewer: Lacia / root.
Author: /root/audit_scale. Date: 2026-10-12 UTC.
Decision: PASS at the exact graph and history scope below.

## Reviewed body

The complete manuscript
[edge-response-obstruction-batch-15.md](../work/edge-response-obstruction-batch-15.md)
was read, including ER1--ER19, the finite-box construction, every scope
qualification and the source table. The frozen body has 376 LF and
SHA256 `eb200da721a319a4195ddd176f72db913e97110b028730d2803de1817f063c3d`.
No mathematical modification is required.

Root assigned the question of a geometric or finite-energy lower bound,
but did not propose or form the author's leaf construction, fixed-tree
surgery or its comparison proof. The author's completed derivation was
first read for this review. Root's separate AX/SJ derivation does not
enter ER. This is one independent full review, not an additional author
formation vote.

## Bridge calculation

The missing-edge components are independent and spin-flip symmetric.
Their edge tilt has normalizer cosh J, so restoring the bridge changes
only cross-component two-point functions, multiplying the two cavity
correlations by tanh J. The ordered two terms in X^2 give exactly
2 tanh(J) a b; the endpoint fields are a+t b and t a+b. Differentiating
at a fixed source and fixed other couplings gives 2(1-t^2)ab, so the
covariance derivative and its factor are correct. ER10 and the explicit
balance constant ER11 follow algebraically. Importantly, a and b are
cavity-side source fields; the larger full endpoint fields include
transmitted contributions from the same large component.

## Fixed local comparison

The 5-by-5-by-5 vertex box with the interior site u=e_1 removed has
124 vertices and is connected. The supplied coordinate-path argument
avoids u: for a vertex on the second-coordinate-zero plane first move
to the plane with second coordinate one, and for a vertex off that
plane keep that coordinate nonzero until the first coordinate is zero.
The final segment to v=0 then also avoids u. A spanning tree therefore
has exactly 123 retained edges and connects every boundary vertex to v.

For the actual FK parameter p=1-exp(-2 beta_c), the least conditional
open probability is p/(2-p)=tanh beta_c. Sequential conditioning gives
the fixed cost t^123. Conditional on this tree being open in the
isolated-site graph, all boundary vertices of the internal box have
maximal wiring. Extra internal edges cannot change that boundary
partition; the isolated site contributes a constant cluster factor.
The outside conditional FK law thus dominates that for every internal
configuration in the original free graph. The manuscript's coupled
heat-bath argument pays this finite boundary-partition comparison.

Every full v-to-x path with x outside the internal box has a last exit;
the segment after that exit uses only outside edges. Thus the original
connection event is contained in the specified outside event. With the
tree open that outside event connects back to v in the defected model.
These observations prove ER14 in the displayed direction. No assumption
that the modified model has an unchanged critical point is needed.

## Limit and normalization

The sole critical input is the original susceptibility divergence
retained in OE1--OE4, which root read in context in this batch. The
Gaussian weights increase pointwise to one for all real N, and are
summable at each fixed N. Hence the original source field lambda_N
diverges. Removing the finite internal box costs at most 125. ER14 then
makes the defected cavity field B_N diverge as well.

The restored site has cavity-side field exp(-1/N^2), whereas the other
side has B_N. Substitution into the exact bridge identity gives a
numerator of order B_N and a full-endpoint product of order B_N^2.
Both ER5 and ER6 follow. Common source normalization multiplies both
numerator and denominator by its square and changes no ratio.

Free-volume passage is at each fixed summable source; the bounded
single-edge tilt and deterministic source tails justify it. The finite
box sequence is selected only after fixing each integer N, to capture
at least half of that fixed source field. This proves the stated
existence of genuine finite-box counterexamples without assuming a
uniform finite-size rate or exchanging two uncontrolled limits.

## Conductance and scope

On a free path, edge products are independent with mean t, so the
endpoint correlation is t^n and the normalized deletion loss is
t^n/(1+t^n). Uniformly elliptic conductance is of order 1/n. Therefore
every fixed positive power of the latter fails as a graph-uniform
positive lower certificate. The added strictly positive internal source
has absolute total mass at most t^(2n); the displayed pointwise square
error keeps the variance loss of order t^n. This path assertion is
correctly kept separate from the Gaussian-source leaf assertion.

The proof does not refute all definitions of capacity or the credited
overlap-sensitive reliability bounds. HV, MH and MWA are contextual
comparisons in this manuscript, not premises of ER5--ER19; this review
does not add a full independent review vote for those peer proofs.

Most importantly, ER constructs deterministic deleted models. It does
not prove that the specified deletions, source imbalance, or analogous
events have positive macroscopic probability under the actual natural
query-history prior. It therefore neither refutes a correctly averaged
history lower bound nor proves that the original Ising Binder deficit
vanishes. The original normalization, uniqueness, non-Gaussian and
OS/Moebius requirements remain open.

No numerical checker was needed: the complete finite identities and
local comparison were reconstructed as above. No peer file was changed.
