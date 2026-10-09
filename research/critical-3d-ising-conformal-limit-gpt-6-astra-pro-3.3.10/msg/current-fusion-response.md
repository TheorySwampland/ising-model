# CF handoff — batch 10

Date: 2026-10-09. Author: /root/fusion_current. Unit: Ising 3.3.10.

The final main is [current-fusion-response.md](../work/current-fusion-response.md),
768 lines, Git blob **bd902462ce68d91e63f4829f3084a753d159d99c**.
Status: complete nonauthor review PASS, author readback complete;
critical Ward and SCT estimates remain open.
The [review](../work/review-current-fusion-response.md) is
**b421c952d8f89459aee5700bb73cb7c94d49c08f** (460 lines).
It covers the original draft
**06da7ab7a1aa498aaa8625c0aec8a932894e20ba** and separately the
supplemented proof **8cb1c9a2799844a8ea762208a072e321bb967d4e**.
No mathematical correction was needed; the final change after
supplemental approval is status and provenance text only.

## Useful exact results

* **CF6–CF13:** all connected fusion directions use one original
  current law $(\varnothing,\{y,z\}_{\rm parity})$.
  Subtracting one strand on an actual two-edge path gives the
  unnormalized factorial factor $n_en_f/\beta^2$. The exact bracket
  is $\beta^{-2}\{\mathbb E[n_en_fH_{\rm anchor}]
  -\mathbb P(D_\gamma)\}$; the joint cut $D_\gamma$ is supported
  where both total counts equal one. The off-diagonal paths share
  edge $\{x,x+e_i\}$ and anchor $x$; diagonal paths share anchor
  $x$. The actual tensor centers, off-diagonal factor two and
  source ordering are retained.
* **CF16–CF18:** conditioning current counts on their parity gives
  a bounded exact tensor for every even spin monomial. The
  plaquette shear is
  $\kappa_\beta(1_{\partial\eta_\square=\{1,2\}}
  -1_{\partial\eta_\square=\{0,3\}})$,
  $\kappa_\beta=\beta(\coth\beta-\tanh\beta)^2/4$.
  Exterior attachments at corners include any physical sources;
  a collided source is not silently counted as an ordinary port.
  The exterior parity and physical corner-source XOR determine
  the shear variable completely; internal plaquette-cycle
  resampling leaves its value unchanged. That direct consequence
  was added and independently reviewed after the original draft.
* **CF20–CF24:** $D e^{tH_\square}=D$ is a pointwise identity for
  actual shear and the four equal plaquette bonds, so any $D F$
  response changes only by its exact local partition-function
  ratio upon that finite deletion/restoration. Diagonal
  $D_{ij}$ instead mixes with the genuine local companion
  $R_{ij}=D_{ij}H_{ij}/2$ through the displayed hyperbolic matrix.
  This distinction cannot be used as a macroscopic scalar
  renormalization of all tensor components.
* **CF25–CF28:** under exactly WM2, the full connected channel in
  which an external index equals one of its stress pair endpoints
  has raw angular bound $C(\mathfrak M a^2+b_a^2a^{-1})$.
  The double-counted endpoint terms are restored explicitly by
  inclusion-exclusion. This does not include arbitrary $y=z$
  collisions or a nearby neighborhood.

## Scope and next estimate

Finite graph switching is rederived with all repeated labels.
Infinite current connectivity is used only through the finite-box
limit of the **complete** spin-identified bracket, not through
unproved separate event convergence. Local parity cylinder laws
and finitely deleted Gibbs laws have direct bounded-RN limits.
All source sums are truncated before the box limit and restored
at fixed mesh by absolute convergence.

CF29 pays only prior Wick and the newly explicit endpoint terms.
CF30 still requires one common finite nonzero $Z_T$ matching the
signed current angular response to the actual source derivative.
The crude current bound has the same insufficient raw power
$a^{2\Delta-3}$. Section 7 retains a positive-probability
finite-current sector showing that the occupation term is present
even while both marked joint cuts vanish; it is an obstruction to
dropping that term, not a counterexample to a globally integrated
alternative representation.

Full AGENTS, ENTRY, input/problem, input/README, WM and moment-transfer
were read. The author PDF of Aizenman–Duminil-Copin dated 18 June
2020 was opened, and §§2.1–2.2 read completely. Only classical
finite-current provenance is used; no four-dimensional estimate
or infinite-volume connectivity theorem is adopted. Other units
and navigation files were not edited. No numerical claim is made.
