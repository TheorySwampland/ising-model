# Independent review of the connected-support separator obstruction

Research date: 2026-10-08. Unit: Ising 3.3.1.

**Verdict: pass at the stated scope.** The connected-support activity
comparison with factor two fails on the displayed uniform ten-cycle
with one leaf, throughout \(0<\tanh\beta\le1/3\). The separately
audited bound \(\beta_c<13/50\) includes the actual cubic critical
coupling. The two roots are fixed reflected point sources. The result
does not refute a macroscopic smooth-source averaged entropy bound,
the global augmented-meeting candidate, or any original O1–O5 claim.

This review binds the complete [author proof](connected-support-separator-obstruction.md),
CS1–CS20, 16,394 bytes, SHA256
`b9305d39c3816a4b7a40c32e1f603388ca0202f8f8de2c209f9d89f414e12d89`,
Git blob `e2218f4c065c20de88f7dc87c649df3b79135197`.

Publication typography check: the two coefficient-extraction notations
in CS15 were changed to an explicit LaTeX coefficient operator so that
they are not interpreted as Markdown links. Reversing exactly those
two substitutions reproduces the previously reviewed 16,348 bytes,
SHA256 `3e9d6ccbeab87ac0fbcbba8c7fe64536cf817a0295d509fc83624ab46b259b37`
and Git blob `23b30f3ac97fc756cbd061e91c3d72701cb566ff` exactly.
There is no mathematical change. The existing algebra review and
checker result remain applicable; the 324-entry checker was not rerun.

The [source record](../input/sources/connected-support-separator-obstruction.json)
records its external and repository inputs. The reviewer read the
complete final proof and complete [checker](../checks/check_connected_support_separator.py),
and independently recomputed the algebra specified below. The reviewer
did not author this cyclic proof. Earlier tree and likelihood work
involved this reviewer; that involvement is distinct from the present
independent cyclic-support calculation.

## 1. Activities, parity, and the color count

CS3–CS4 use internal unnormalized activities, with ordered plane
endpoint pairs and every diagonal term retained. Equal endpoints
cancel as parity sources but remain marked roots. For a fixed
connected total-current multigraph with \(M\) distinguishable edge
units, its incidence matrix has rank \(|S|-1\) over
\(\mathbb F_2\). There are exactly \(2^{M-|S|+1}\) first-color
allocations with the prescribed even source vector. The second color
is sourceless because the total source vector is the same prescribed
one. The binomial current weights therefore give the factor
\(2^{1-|S|}\) and the edge activities at doubled coupling in CS5.
There is no missing partition function. The one-vertex case has factor
one and also satisfies the formula.

Summing the total edge current over zero, positive even, and odd values
gives precisely \(1,\cosh(2J_e)-1,\sinh(2J_e)\). Thus the edge-class
enumeration sums all integer multiplicities exactly. It is not a
bounded-current approximation. This derivation does not assume that a
support-conditioned endpoint matrix is positive semidefinite and does
not apply current FKG or a support-preserving switching assertion.

## 2. Cycle, leaf, and the uniform witness

For a connected spanning cycle support, at most one edge can be absent.
For diagonal sources the odd set is empty or the full cycle. For two
distinct roots it is one of the two arcs between them. In the latter
case an absent edge can only lie on the even arc. These alternatives
give exactly CS7–CS8, including every possible absent edge once.

On attaching a leaf, its edge must be present. It is odd exactly when
one endpoint mark is at the leaf. The change in the color factor is
\(1/2\), which gives all three identities in CS9, including the
leaf diagonal. Both the even and odd leaf factors cancel in CS13 and
CS18. No extra mark convention is required for that cancellation.

The coordinates in CS10 induce exactly ten cycle edges and one leaf
edge. The rectangle has no nearest-neighbor chord. Its four plane
vertices are the stated ports; the two point roots are one lattice
spacing on opposite sides and are reflections of one another. The
support need not itself be reflection invariant for it to be a
permitted record of the reflection-invariant ambient model.

The common positive normalization in CS12 was checked directly from
CS7–CS8: divide by \(2^{-9}E^{10}q^{-10}\), then multiply by
\(2q^2\). It gives the same \(h_d\) for every distance used in
CS13. Ordered plane pairs have multiplicities \(4,6,4,2\) at
distances \(0,1,2,3\). The two mixed activity sums have distances
\(1,2,3,4\) and \(0,1,2,3\). This recovers CS13 without dropping
diagonal terms or replacing total positive support by an odd backbone.

An independent exact-rational calculation, written separately from the
published checker and run with `uv run --offline python`, formed the
five \(h_d\) polynomials and multiplied the numerator and denominator
of CS13. It reproduced all 22 coefficients of CS14. Discarding positive
terms except the constant and evaluating each negative term at
\(q=1/3\) gives exactly

\[
 \frac{148175762}{1162261467}>0.
\]

The direction of this bound is correct for every \(0<q\le1/3\).
The denominator remains positive because it is a sum of positive
activities. Substituting \(q=9/41=\tanh(\log(5/4))\) separately
reproduced CS16. The interval argument, not the isolated rational
example, proves the critical-coupling consequence.

## 3. Nonuniform examples and the scope of unbounded ratios

CS17 was independently checked by summing the two allowed odd arcs and
all allowed absent even edges. All 16 entries agree with its displayed
matrix. Substitution of \(e^\epsilon=101/100\) and \(e^J=3/2\)
reproduces both exact ratios in Section 4. The first two-port example
does not separate the roots. The attached-leaf example does, and its
ratio is precisely CS18.

For fixed \(J>0\), with the common factor \(1/8\) already included,
the leading terms as \(\epsilon\downarrow0\) are

\[
\begin{aligned}
d&=\tfrac12\epsilon^2(E^2+O^2)+o(\epsilon^2),&
a&=\tfrac14\epsilon(E^2+O^2)+o(\epsilon),\\
b&=\tfrac12\epsilon EO+o(\epsilon),&
c&=\tfrac12\epsilon^2O(2E+1)+o(\epsilon^2).
\end{aligned}
\]

Consequently CS18 tends to \(a/b=(E^2+O^2)/(2EO)=\coth(2J)\).
Taking \(J\) small first and then a sufficiently small positive
\(\epsilon\) yields a finite counterexample to any proposed finite
universal replacement constant. No zero or infinite coupling is needed
in the resulting finite counterexample. This assertion allows
nonuniform couplings; it is not an unbounded-ratio assertion for the
uniform critical model.

The induced eight-cycle with a leaf in the checker also verifies the
nonuniform plane geometry. Its four added strongly coupled edges can
be contracted onto the original off-plane cycle root while leaving all
three plane ports unchanged. In CS7–CS8 the strong-edge factors have
\(O_e/E_e\to1\) and \(E_e^{-1}\to0\); their common positive product
and color factors cancel in the activity ratio. This justifies the
stated subdivision limit. Neither this limit nor the nonuniform
examples are needed for the uniform ten-cycle interval proof.

## 4. Positive ambient mass and the infinite-volume passage

For the ten-cycle plus leaf, there are 11 vertices, 11 internal edges,
and \(6\cdot11-2\cdot11=44\) crossing edges in the full cubic
lattice. Thus exactly 55 edges are incident to the support. In any
finite free box containing its complete collar, integration of the
support spins against their normalized uniform reference measure
bounds the conditional incident Boltzmann factor by \(e^{55\beta}\).
This proves CS20. There is no additional \(2^{11}\) factor: the
current partition function equals the normalized-spin partition
function used in this ratio.

The closed-record event only specifies finitely many internal and
crossing edges. Once all crossing currents are zero, the two exterior
currents contribute the common factor
\(Z_{H\setminus S}^2/Z_H^2\). CS20 gives its uniform positive lower
bound. The internal source activities are strictly positive and the
fixed-root covariance and fixed finite-patch plane variance converge
to positive finite limits under free exhaustion. The exact component
formula therefore retains strictly positive mass for this record in
both infinite-volume source laws. Enlarging the queried plane patch
does not add any ports inside this particular support after all four
ports have been included.

This is a fixed-record, fixed-root conclusion. The bound supplies no
lower bound uniform in a macroscopic source scale, no positive
macroscopic deletion jump, and no positive original quartic amplitude.

## 5. Inputs and reproducibility boundary

The activity convention is the one in
[component-likelihood-low-moment-budget.md](component-likelihood-low-moment-budget.md),
LM1–LM7, blob `3d4e3dcbf6a0bd1e507e9678f8302e38a5b86555`,
which pins the component formula to unit-2
`msg/plane-vacuum-clearing.md`, blob
`f858933975587f6cb144c791107958c9fa82beb7`. The present review
checks the activity formula and its exterior factor; it does not claim
a fresh complete audit of that entire peer paper.

For the actual-critical coupling, the input is
[induced-path-likelihood-budget.md](induced-path-likelihood-budget.md),
IP11–IP15, blob `67f769c0e42446e0d7588eb2cda35a109cc77cef`,
SHA256 `af43b5735ddc17dd31dc24946c71ff91ca708e9f82f2e3c48b21c2e0e98847ac`.
This reviewer previously audited that input in
[its independent review](review-induced-path-likelihood-budget.md):
the primary FSS text, with each unordered nearest-neighbor edge counted
once, gives \(\beta_c\le W/6\); the independently recomputed exact
1024-term walk sum and Gaussian tail give
\(W<698471/448000<39/25\). Hence
\(\tanh\beta_c<\beta_c<13/50<1/3\). That audit is reused here;
no new execution of its long walk calculation or new primary-page
inspection is claimed for this cyclic review.

The complete cyclic checker was read, with SHA256
`b58f98f110875ab4a5be6b6c272e19ff1ec44d20b366f176d3c5655d19623f4c`.
Its [recorded output](../output/connected-support-separator-checks.json)
has SHA256
`08fc2f40117cfbef3440a509b5cea5ff22fd7c1af3468b8b6bdfaf5d5ccc3fc3`.
It compares the full edge-class current sum with the closed cycle/leaf
formula on 324 entries across five fixtures. It also checks induced
geometry, separator status, ordered activity ratios, and the symbolic
interval certificate. This reviewer inspected that report but did not
rerun the entire 324-entry enumeration. The separate rational checks
in Sections 2–3 above were run and passed. The proof of CS5–CS20 is
analytic; the report is a finite reproducibility check, not a proof of
any scaling-limit statement.

The failed comparison is pointwise in a connected-support record.
Compensation after averaging records, a source-specific macroscopic
estimate, or another likelihood bound remains possible. None is
established by this review. The original non-Gaussian conformal-limit
objectives O1–O5 remain open. Only this new review file was written;
all peer units and the author proof were left unchanged.
