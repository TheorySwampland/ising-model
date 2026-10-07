# Fixed f374 response/allocation intake and continuation boundary

Read-only source audit, Ising 3.3.3, 2026-10-07. Fixed upstream commit:
`f374f14f1588dfbe447269fb54a6a61a99896505`. The actual source unit is
`research/critical-3d-ising-conformal-limit-defect/`. Every file in
the following table was read in full in this continuation. Their
proofs were checked against the claimed applications, independently
of the final paragraphs announcing earlier reviews. This intake is
not an independent re-audit of every unread upstream theorem.

Exact bytes and hashes are recorded in
`refresh-f374/source-metadata.json`. The first seven-source fetch
cache of `collective-route-audit.md` has one extra terminal newline;
it remains unchanged. The separately verified `-exact.md` copy has
the precise remote bytes and is the source identity used below.

| Source relative to defect unit | Lines | Exact Git blob |
|---|---:|---|
| work/collective-response-transfer.md | 273 | f6de60cf919603ecba5d9536c538a88cbf82f4fc |
| msg/collective-route-audit.md | 273 | 0eb2e1f6bbcadf72f2684dada547b680290fa3f1 |
| work/packet-amplification-budget.md | 391 | 26ec1d30f2ff4909b7597374ba3ad48a12b0ace0 |
| msg/thermal-response-budget.md | 326 | 598b137ddc1a00e985b20a1a8b5b84adab17cd7f |
| work/allocation-row-budget.md | 207 | 15cd15dc270f2827bc3f274d70307d407eebeab6 |
| work/allocation-dense-model.md | 310 | f89eb1bd74e53c4f78d57738061fde2b0c41ebfa |
| work/finite-segment-amplitude.md | 321 | 96ab849cacf6c328c743b242e0f5af486471f8e0 |

## 1. Scope correction required by the concurrent publication

CA1 of `collective-route-audit.md` already proves independent
nonuniform edge dilution, variable weakening amplitudes, and the
stronger maximum of the two endpoint products. It includes WD3 as
the full-amplitude, averaged-endpoint special case. CA2 also records
deterministic coordinate rounding of the multi-affine certificate.
Accordingly WD3 is independent reconstruction and reuse of an
already published current interface, not a newly uncovered general
nonuniform-dilution theorem.

The explicit separable symmetric-row certificate WD4–WD8 is absent
from this complete CA text: nonnegative off-diagonal entries permit
the majorant p^T s p<=sum r_e p_e^2, and the clipped quadratic
maximum Psi(a_e,r_e) is a directly computable further lower bound.
WD10–WD11's exact native two-current avoidance mixture is likewise
not stated in these source texts. This comparison makes no priority
claim against files outside the complete reading listed above.

The DC planar ceiling concerns the full actual-response coefficients
and every finite planar window under (P), at the unchanged pure-power
source normalization and with the separate positive variance premise
for normalized conclusions. It is not implied by the packet theorem,
which is unconditional but upper-bounds only a specified seed class.
Both limitations must be retained; neither is an upper bound on the
actual Binder defect.

## 2. An actual positive response seed, and its proved limitation

The finite FK star proof in the collective note was reconstructed.
After conditioning outside a degree-d star, the actual exterior
marginal is weighted by product_C cosh(beta m_C). Its logarithmic
score sum_C m_C tanh(beta m_C) increases under exterior cluster
merging. The conditional connection to an endpoint cluster is
tanh(beta m_y). FK association therefore permits dropping the
nonnegative score covariance. Its explicit logarithmic derivative
is at least 2d/sinh(2d beta). This verifies

    sum_(e incident to x) partial_(K_e) G(x,y)
          >=[2d/sinh(2d beta)]G(x,y).

Summing separately over the fixed positive source labels yields
the original source-window response bound (10)–(11), with no edge
multiplicity loss. The lower critical correlation bound is applied
only after the fixed-mesh outer free-box limit. The dimensions in
(2)–(3) check: A_source>=c b_a^4 a^-6, A_selected-plane>=c b_a^4 a^-5;
the respective error upper bounds are C b_a^4 a^-12 and
C b_a^4 a^-10 log(2/a). These lower bounds are positive but vanish
at the stated target normalization. The source-star cumulant seed
is stronger than the displayed dilution consequence.

The packet note counts the original four-label source mass at most
once. Its local covariance estimate uses positivity, stationarity,
covariance Cauchy–Schwarz, and the infrared susceptibility upper
bound to obtain ||F_i||_infinity^2<=C a V_i. The star contraction
is therefore at most C a sqrt(product_i V_i). For an arbitrary hub,
two of the four separated source sites are far from it. MMS bounds
each far factor by C chi_R/R^3, while GKS contracts the two other
legs. The positive-plateau variance lower bound then gives the same
standardized ceiling C chi_R/R^3<=C/R. These spatial and normalization
steps were checked in full.

The arbitrary-hub lower inequality itself is credited upstream
four-replica input. Its separate complete primary/replica proof was
not re-audited here, so this intake does not independently certify
that source chain. The upper envelope estimate remains a direct
calculation from its displayed definition. The reduction of the
proved response seed to the source-star budget in (18)–(20) is
exact: 12 beta_c/sinh(12 beta_c)<1. Thus improving only the error
term cannot amplify this particular response seed into a nonzero
standardized witness. This leaves the actual larger response open.

## 3. Thermal paths and native pivotality

The thermal note's literal mass is Z_J^2 C_12(J)C_34(J), and its
joining probability is D(J)/(2C_12(J)C_34(J)); the normalization was
checked without replacing either mixed covariance by a variance.
The source-star seed retains C_34 and cancels it before estimating,
giving joining probability at least cR^-3 and rarity cost at most
3 log R+C.

For its prescribed source-window weakening, |W_R| is of order R^3.
The exact exponential-family entropy is integral_0^1 t Var_t(T)dt.
Conditional parity-Poisson variances give a uniform lower floor
cR^3 s^2. The stronger parity-only proof also checks: each disjoint
two-plaquette domino has four affine cycle configurations, two with
occupation counts differing by at least two, and conditional
probability at least tau_min^7/4 each. Its count variance is at least
tau_min^14/4, uniformly in the positive mixed source labels. The
many disjoint fibers therefore give the same entropy floor.

Differentiating the exact Holder bound in its exponent shows its
infimum is one whenever this endpoint entropy exceeds the rarity
cost. Thus this transport method becomes uninformative when
R^3 s^2/log R tends to infinity. The star-driven lower loss inside
the potentially informative window is at most
O(R^-3/2 sqrt(log R)); that is an upper bound on the explicit
guaranteed loss formula, not on the true thermal loss.

The intermediate-star identity correctly replaces endpoint contact
by actual FK vertex pivotality. The two conditional tanh factors
contribute a factor two; summing stars costs at most two incident
counts per edge. No growing conditional pivotal-count lower bound
is supplied by that argument. In particular many visits or crossed
shells cannot be substituted for many pivotal vertices.

## 4. Allocation and physical-slice results do not fill component entropy

The allocation-row note's finite variational identity was checked:
the weighted diagonal-minus-C quadratic form is a nonnegative
weighted Laplacian, and approximation of the nonnegative optimizer
by strictly positive vectors attains its stated supremum. The
pendant-spin construction leaves the original marginal exactly
unchanged, its floor-rounded row cap is strictly below delta, and
its fourth source-to-pivot sum has the stated limit. This verifies
the reduction between any universal positive local-row theorem and
the universal positive-charge inverse-bubble lower bound. It proves
neither. The additional coefficient ceiling relies on a separate
hierarchy manuscript not re-read in this intake and is not newly
certified here.

The dense finite star calculation and the four-vertex example were
recomputed algebraically. The odd conditional projection norm is
valid without sparsity, but the even conditional correction cannot
be discarded. In the solvable star the correction vanishes and the
posterior overlap channel saturates at sum_i t_i^4 of order one;
none of this establishes the needed correction control in the
critical cubic model.

The finite-segment note was read and its convex-order differentiation,
conditional exponential remainder, forward/reverse entropy bounds,
and stated shrinking-amplitude rates were checked. Its transferred
line-moment and Fisher estimates remain credited source inputs not
re-audited here. Every compared marginal is a complete physical-spin
plane law. This is not a bound on either full current components or
their plane-contact count likelihood, even though its spin-plane
entropy is small at the stated scale.

## 5. Remaining continuation target

Nothing in these seven proofs supplies the high-branch contact-count
entropy required by the fixed HE/CC route. Nor does the finite
source-star response provide the missing scale-uniform native
fused-terminal avoidance budget in WD11. The two natural attempts
already inspected—positive source packet refinement and homogeneous
source-window thermal transport—have explicit budgets that expire
before yielding that amplitude. They should not be repeated without
an input outside their proved method classes.

A useful next input would have to be an averaged estimate for the
actual high-branch support/count likelihood, or an actual native
response bound using more than the endpoint-star seed. A positive
conditional/augmented contact moment, a physical-spin marginal
entropy bound, and BC's defect-normalized separated mass are not
such estimates by themselves. This is a precise unresolved interface,
not a counterexample to the original model or an assertion that the
original non-Gaussian conformal limit is impossible.
