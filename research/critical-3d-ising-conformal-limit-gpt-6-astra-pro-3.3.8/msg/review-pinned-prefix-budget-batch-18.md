# Complete independent review: positive pins and actual FK prefix budgets

Unit **Ising 3.3.8**, batch **18**, 2026-10-12 UTC.
Reviewer: **/root/audit_response**.
Mathematical authors of the main: **root / Lacia and /root/audit_scale**.
Decision: **PASS** for the complete PB1–PB34 manuscript at the
frozen identity below. No amendment to the mathematical main is
required by this review.

## 1. Exact object, complete reading, and independence

I read the whole frozen
[pinned-prefix-budget-batch-18.md](../work/pinned-prefix-budget-batch-18.md),
including Sections 0–9, PB1–PB34, every proof, all limiting steps,
the source/deduplication table, and the stated unpaid requirements.
The reviewed object is:

- **32,492 UTF-8 bytes; 746 LF**;
- SHA256 **715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406**.

I checked the complete argument, not just a list of proposed review
focuses. I did not form the positive-pin comparison, the fully wired
domination, the early-response telescope, or the Gaussian effective
scale. Both people who supplied those deductions are correctly
identified as mathematical authors. Their formation and readbacks
do not supply this nonauthor vote. My earlier reviews of PT and RT
do not make me a coauthor of PB. No additional assistant supplied a
mathematical result used in this review.

The frozen hash and size were checked again after the reading.
I did not modify the main or any peer-unit file.

## 2. Actual sources and limits of the source review

The four own-unit antecedents below were fetched through the GitHub
plugin at immutable main
**ca654c912fd184e6dacb18fa0ef2a2eeaf971501**. Their returned Git blobs
match the local source texts used for identity checks. All four
SHA256 values also match the main's source ledger.

| Source | Personal reading for this review | Exact Git blob |
| --- | --- | --- |
| [FW06](../work/field-weighted-cut-batch-06.md) | LF1–190 and LF565–620: the finite field convention, FW2, its reconstructed GKS argument, and its primary-source scope. The rest of FW is not newly reviewed. | `78c54e22d6933fdb96debead6b51bf054227355e` |
| [CR08](../work/capacity-record-batch-08.md) | LF1–250: the actual spin-pin model, covariance input, adaptive observer, and its entropy/Fisher budget. This is a scope comparison, not a new adoption of its signed-field DSS theorem into PB. | `eac5731fcb202449c40567d92f5c63c61cf6dfb1` |
| [GD11](../work/geometric-defect-batch-11.md) | LF175–230: GD9–GD11 and the nonnegative Fourier transform/positive-definite Gaussian convolution argument. | `59aac59a2229f6d503a004f106ddf272f9dda265` |
| [HC13](../work/homogeneous-cooling-window-batch-13.md) | LF19–106: the actual state, full covariance representation HC1, the infrared upper part of HC3, and Gaussian convention HC4. HC was also completely read in my preceding AX review; no new full HC review is claimed here. | `8cf9282c5ad138cafa45fd72715d50a5c1ff3723` |

The full PT source and its 380-LF review were previously read and
checked by me in B16/B17; the published PT identity at the same pin
is Git blob `ebd2bd6e8fd74cff5d9c2991fd34e123d0f57072`, SHA256
`a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621`.
Its precise actual-law, fixed-K, and infinite-source scopes are
recorded in
[review-prefix-variance-localization-batch-16.md](review-prefix-variance-localization-batch-16.md).
The complete MH source reading behind that use is separately recorded
in [mh-interface-reading-batch-16.md](mh-interface-reading-batch-16.md).
No ancestor vote is duplicated here.

For the classical inequality, I independently opened the primary
[Camia–Garban–Newman PDF][CGN]. Its first page identifies
arXiv:1205.6610v5, 6 March 2015. I read the extracted statement of
Theorem 3.6 on printed page 27, including its field/coupling hypotheses
and its full three-spin cumulant formula; the adjacent positive-pin
corollary was also visible. The stated GHS theorem concerns general
finite graphs, nonnegative pair couplings, nonnegative fields that
may vary by vertex, and arbitrary vertex triples. This is exactly
the dimension-independent theorem used in PB6. No planar exponent
or planar scaling-limit theorem is adopted. I do not claim a new
read of the original GHS proof or of that complete paper.

HC supplies the full actual critical covariance density, including
the absence of an omitted zero-momentum atom, at its explicitly
recorded antecedent scope. I have not newly recertified the complete
native-momentum ancestry. The proof below uses precisely this stated
input; it does not replace it by an almost-everywhere bound on just
part of the covariance measure. QZ, ER, and CM are not premises of
PB's positive estimates and are not newly recertified by this vote.
RT's relative-normalization boundary was completely checked in my
preceding review and is used here only as a scope comparison.

## 3. PB1 and PB5–PB10: covariance and mean under positive pins

On the finite original free graph the mean of X is zero. Nonnegative
couplings and a nonzero nonnegative source give V positive and
F_max positive. Cauchy–Schwarz gives F(u) squared at most V, hence
n_eff at least one. For applying GHS, parallel edge copies can be
combined into their finite nonnegative pair coupling and loops have
constant spin energy. The FK calculations later retain the actual
copies.

PB6 differentiates the covariance in a nonnegative field coordinate.
Integrating along lambda times the specified finite field vector
preserves that sign. Together with GKS it gives the entrywise bounds
in PB7. These bounds are not a Loewner comparison for signed source
vectors. Nonnegative w_x w_y are essential to the stated variance
bound.

Sending the fields on a finite set P to positive infinity produces
exactly the conditional all-plus spin law. Its event has positive
probability. All finite-spin expectations and covariances converge,
so PB8 follows, including zero covariances with pinned coordinates.

For a fresh pin z, the binary identity is

\[
E[Y\mid\sigma_z=+1]-EY
 =\frac{E[Y\sigma_z]-EY\,E\sigma_z}{1+E\sigma_z}
\]

under the previous positive pins. The denominator is at least one
because the preceding pin fields are nonnegative. For Y=X, the
numerator is between zero and
\(\sum_xw_xG(x,z)=F(z)\), by PB8. Thus each added distinct pin
increases the mean by at most its original F(z). Telescoping from
the original zero mean gives m_P(X) at most the sum of F over P.

Finally the second moment under positive pins is its variance plus
the square of that mean, yielding PB10. In particular the proof
does not confuse a centered covariance bound with a second-moment
bound after pinning. It also does not integrate a fixed covariance
upper bound over an infinite field interval. The empty pin set
recovers the original state and zero mean.

## 4. PB11–PB15: actual prefixes, one wired class, and even observables

Fixing the initial data and seed makes a compatible adaptive
transcript exactly its displayed finite list of edge bits. Every
selected label was already a function of the earlier transcript,
so no unseen-edge event is added by the adaptive order. The observed
open edges impose their endpoint identifications; observed closed
FK bits delete their couplings rather than imposing opposite spins.
The remaining zero-field quotient is therefore the actual
conditional model.

Restoring the observed closed edges is an increasing FK change.
Replacing the separate components of opened edges by the single
class containing all their original endpoints is a further increase
of the wired partition. The heat-bath probabilities on the common
remaining edge copies are ordered: they are p_e/(2−p_e) when the
endpoints are disconnected and p_e when connected. This gives
domination of the cluster partition.

The comparison need not dominate every original edge bit considered
as a separate variable. In particular a formerly observed open copy
can be restored as an ordinary loop after its endpoints are already
wired, and its bit can then close without splitting the wired class.
The manuscript explicitly treats these copies as redundant loops;
the cluster-partition comparison, which is what S and the connection
indicators need, remains valid. Parallel copies and restored closed
loops introduce no missing factors.

For nonempty P, original spin configurations on the fully wired
quotient are in weight-preserving correspondence with configurations
whose spins in P are all equal. Global spin flip gives equal weights
to their all-plus and all-minus alternatives. This proves PB13 and
its consequence for even observables.

The FK cluster factor can also be checked directly. If k_P(omega)
original clusters intersect P, identifying P gives

\[
k(\omega^P)=k(\omega)-k_P(\omega)+1.
\]

The free wired cluster weight is therefore twice the weight obtained
by giving its unique fused cluster the fixed plus color. This factor
two is independent of the edge configuration and cancels in the
normalization. Under positive pins the source mass of all clusters
touching P contributes the square of their combined mass, since
their color is the same. This is precisely the mass-square of the
fused wired cluster. It is not the sum of their separate squares.
Thus the fully wired expectation of S is indeed
\(\mu_P^+X^2\), with its mean-square term included.

Since nonnegative source mass squares increase under merging,
PB10 now bounds the actual conditional B by
\(V+(\sum_{z\in P_j}F(z))^2\). The same domination for a
connection indicator bounds the actual two-point function by

\[
G_j^+(u,x)
 \le\operatorname{Cov}_{\mu_{P_j}^+}(\sigma_u,\sigma_x)
            +m_{P_j}(u)m_{P_j}(x)
 \le G(u,x)+m_{P_j}(x).
\]

Here the last inequality uses nonnegative means and m_P(u) at most
one, also for pinned vertices. Summing against w gives F(u) plus
m_P(X), then the original pin-response sum. No source weight at an
identified vertex is lost. With at most 2j distinct opened endpoints,
these statements give both constants in PB15 and hence PB2. A
closed-only prefix has the stronger empty-P comparison. No uniform
lower bound on the probability of a long prefix is required.

## 5. PB16–PB21: the genuine lower law and the early-drift telescope

The lower law is freshly sampled on the K-deleted graph. The upper
outside law is the original sample clipped to that edge set. Their
conditional models on the same observed prefix differ, and their
probabilities have not been equated. All source weights are retained.
Zero-field ferromagnetic comparison gives V_K at most V and the
entrywise endpoint-field comparison F_K(u) at most F(u).

Apply the positive-pin/wiring argument with the deleted graph as
the unconditioned base. The only restored closed edges are outside
K; no deleted K edge is reintroduced. This proves PB17 with V_K,
which is essential for the later subtraction, and with the true
deleted-base fields. A further unobserved edge can likewise be
deleted before applying the same argument. Its unconditioned fields
and variance decrease. The displayed lower endpoint upper bound
follows as stated; it asserts no lower product comparison.

For the selected edge, the original upper and lower open probabilities
are respectively s and r. Their order, and the order of the two
lower conditional source means U one and U zero, follow from the
same finite FK comparison. Both laws have the selected edge at its
actual original coupling. Therefore

\[
\frac{s_j-r_j}{r_j}
 =\frac{G_j^+-G_j^-}{1+G_j^-}
\]

holds also for an inhomogeneous edge: its p_e cancels. Finite positive
couplings make r positive. Loops have equal U means and zero response.
Taking the next lower conditional mean under the upper probability
gives PB19 exactly. These are predictable nonnegative mean drifts,
not nonnegative realized increments.

For deterministic finite m, telescope that identity before estimating
anything. The initial lower mean is V_K, so

\[
E_\psi\sum_{j<m}q_j=E_\psi A_m^- -V_K
 \le E_\psi\left(\sum_{z\in P_m}F_K(z)\right)^2
 \le4m^2F_{\max}^2.
\]

The cancellation of V_K is exact. No sum of separate per-stage
quadratic bounds is substituted, so the final cost is m squared.
This proves PB20 and PB3 in the true upper sampling law. It also
covers m=0 and a finite scan padded by zero contributions after
completion. Its query count is the number of outside observations,
not the preceding parity-history length or the size of K.

The completed finite telescope, or the fixed-K infinite completion
checked below, gives PB21. Positivity then permits the minimum with
R_K. The endpoint bound itself does not yield a positive two-cluster
or cavity certificate.

## 6. PB22–PB24: original prior, seed, and prefix probabilities

The ordered-pair factor sums to V, and the actual terminal history
law is proper on each pair of positive prior mass. Thus PB22 uses
the correct normalization. Zero-correlation pairs contribute zero
and require no conditional terminal law; the diagonal has its single
empty history. Every queried parity edge remains in K, including
queries of zero parity.

Conditional on the original history and independent seed, the fresh
FK sample still has its original unweighted law. The joint base is
exactly nu times rho times phi. It is not the source-biased completion
law. For an admissible prefix, successive conditioning gives the
product of the actual upper s_i probabilities in PB23; selection of
labels contributes no extra likelihood. The lower conditional model
occurs inside q and is not substituted into this probability product.

The unnormalized response weight retains the original source-pair
factor, entire parity-history probability, seed measure, and every
upper prefix factor. PB20 is uniform for each fixed history and seed
with the same original F_max. Its unnormalized average therefore
gives PB24. No normalization by a history-dependent variance or
seedwise response mean is performed. In particular this averaging
does not have the seedwise Palm-law ambiguity corrected in RT.
No moment of a history, deleted set, or completed scan length enters
the estimate.

## 7. PB25–PB31: Gaussian maximum and the effective scale

At every fixed real N at least four, g_N is summable, A_N is positive
and finite, and X_N has exactly unit original variance. Gamma_N is
positive, for example from its term at zero, and finite. The scalar
normalizer is not asserted to be the original problem's pure power.

The full actual density statement PB26 is exactly the indicated
part of HC. In particular the covariance is represented by this
density, rather than by this density plus an unmentioned atom.
That distinction is necessary for the Gaussian upper bound.

Poisson summation with g_N(x)=exp(−|x| squared/N squared) gives the
factor pi to the power 3/2 times N cubed and exponent denominator
four in PB27. Its Fourier transform is nonnegative. Multiplication
by the nonnegative covariance density therefore produces a positive
spectral measure for the convolution. Its absolute value at any
point is at most its value at zero. The convolution's real-space
summands are also nonnegative. This proves the exact center maximum
and the identities for F_max,N and n_eff,N in PB28. No spatial
pointwise decay estimate for G is inferred from the Fourier bound.

Completing the square in the two Gaussian exponents proves the
convolution identity in PB29. In the displaced box of side N, each
coordinate interval contains at least N−1 lattice points, and on
that box the summand is at least exp(−3/2). This holds for half-lattice
centers as well as integer ones. For every real N at least four,
N−1 is at least 3N/4. The outer Gaussian is at least g_N(z), so
the displayed c_0 is valid uniformly in N and z. Summing with
nonnegative G gives PB30 by Tonelli. No comparison at the scale
square root two times N, or unproved reverse inequality, is used.

I also checked the alias bound over the entire Brillouin cube.
Coordinatewise, for integer ell and k in the cube, a lattice shift
cannot decrease the distance from zero, and
\(|k_i+2\pi\ell_i|\ge\pi|\ell_i|\). Thus

\[
|k+2\pi\ell|^2
 \ge\max\{|k|^2,\pi^2|\ell|^2\}
 \ge\tfrac12(|k|^2+\pi^2|\ell|^2).
\]

The remaining Gaussian sum in ell is uniformly bounded for N at
least four, including at faces of the cube. This proves the stated
upper bound on the complete Fourier transform with exponent
denominator eight; no nearest-period alias is omitted.

The elementary sine bound gives E(k) at least
\((4/\pi^2)|k|^2\). The density upper bound and normalized torus
measure therefore give

\[
\Gamma_N\le C N^3\int_{[-\pi,\pi]^3}
             e^{-N^2|k|^2/8}|k|^{-2}\,dk\le C'N^2.
\]

The singularity is integrable in dimension three: its radial measure
cancels the inverse square and leaves an integral of order N to the
power minus one. Combining this with A_N squared at least
c_0 N cubed Gamma_N proves both inequalities in PB4. The constants
are uniform at all real N at least four. No susceptibility exponent,
susceptibility limit, or positive spectral residue is needed for
this particular estimate.

## 8. Infinite volume, source, finite prefixes, and almost-sure fairness

The proof first fixes scale, finite K, finite prefix, and seed.
All specified edges can be placed in a free box, and the prescribed
finite bit event has positive probability bounded below by its
fixed finite-energy product. The corresponding lower deleted event
also does. This lower bound is not claimed uniformly over growing
prefix length, history, or scale.

For finite source support, the adopted MH/PT critical finite-cluster
passage identifies the finite-box conditional cluster observables
with the actual infinite free-state ones. For the auxiliary pin
description, FKG and spin flip give an all-plus probability at least
2 to the power minus |P| in every free box, and the same for all
minus and for the deleted base. Consequently the finite spin ratios
defining those pins and the equality constraint have positive
limiting denominators. The original covariance limits and the pin
bounds therefore pass to the same conditional models.

This passage can use PB14 and PB17 with their finite sums of original
fields at the specified pin vertices. It requires no interchange of
a moving spatial supremum with a box limit. Once those pointwise
infinite-source comparisons hold, they are bounded by the defined
infinite F_max.

At the fixed scale, discarding source mass epsilon changes a spin
square or cluster-mass square by at most 2W_N epsilon, uniformly over
every configuration and quotient partition. An endpoint source field
changes by at most epsilon. The same bounds apply under the fixed
positive-pin law. They restore the full source with the original
A_N, without using W_N uniformly across scales.

For deterministic finite m, A_j^- is bounded by W_N squared and
the conditional kernels are those of the constructed infinite laws.
Their finite telescope is therefore integrable. Each realized finite
adaptive prefix has the already proved comparison. Integrating these
identities inside the infinite probability space proves PB20 there;
no growing-source or whole-scan limit is inserted into a cylinder
convergence assertion.

PB Section 7 permits fairness almost surely under the upper law for
each history and almost every seed. This is weaker than PT's initial
formulation requiring fairness on every answer sequence, so I checked
the extension rather than invoking that wording without a proof.
For fixed finite K, the two outside laws are equivalent: PT's density
is bounded above and strictly bounded below by positive constants
depending on this K. Upper almost-sure fairness therefore also holds
under the lower law. Every outside bit is measurable in the completed
limiting transcript field modulo a null set. Hence the lower
martingale A_j^- converges to S minus in lower L1. The bounded
fixed-K density transfers that convergence to upper L1, and the
finite telescope plus nonnegative drift sums yields PB21.
This is sufficient for the slightly broader almost-sure fairness
scope stated here. Fairness is not needed for the finite-m estimate
itself; it is needed to identify the completed response.

Only afterward are the unnormalized terms averaged over the proper
countable original history law and independent seed. The final
constants have no K factor. The density bound used in the fixed-K
identification is never averaged. Countably many stages can be
intersected to retain the statewise inequalities almost surely, and
the same statements hold at every real N separately. There is no
claim of a simultaneous probability coupling over an uncountable
set of N values.

## 9. PB32–PB34, scope, and decision

At a strict variance crossing, PB15 gives
\(R<1+4\tau_R^2/n_{\mathrm{eff}}\). For R greater than one this
implies the strict lower bound on tau in PB32, including its correct
integer-boundary interpretation. A prefix whose integer length is
at most the displayed threshold cannot cross. No nontrivial R=1
version is claimed. This deterministic depth restriction is compatible
with PT's separate bound on the probability of ever crossing.

After the original Gaussian history average, PB24 and PB4 give
PB33. Any integer schedule small compared with the square root of
n_eff captures vanishing expected outside response. The simpler
schedule small compared with square root N is sufficient because
n_eff is at least a fixed multiple of N. These conclusions use
uniform all-real-scale inequalities and do not select a subsequence.

Under the separate outside-response premise in PB34, the chosen
floor m_N has square at most delta n_eff,N divided by eight.
The early response is therefore at most delta/2. Subtracting it
from the completed response gives the claimed future mass at least
delta/2. This also handles the case where the floor is zero.
The assumption is a positive outside-law response, not merely a
positive total deletion loss that fragmentation could supply.

The depth estimates are absolute in the original variance
normalization. Dividing by a small full response mean to construct
a response-weighted law introduces its reciprocal, as the main
states. RT's different relative cutoff after the first variance
cutoff does not eliminate that denominator here. A lower bound on
necessary depth is not an upper bound on depth, spatial diameter,
or a positive cavity-response probability.

The inspected FW/CR statements concern field or spin-pin covariance
and spin observations; GD supplies the Gaussian convolution mechanism;
MH/PT supply the actual FK drift and future budget. The manuscript
properly credits these inputs. This review verifies their use in
the new wiring-cost and telescope combination; it does not establish
repository-wide or literature-wide priority. No original-model
positive response floor, fixed power normalizer, constant amplitude,
full-sequence field uniqueness, non-Gaussian limit, or conformal
covariance follows from the new bounds, and none is asserted.

**Final decision: PASS for the entire frozen PB1–PB34 main at SHA256
715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406.**
No required mathematical correction was found. This is one complete
independent nonauthor review, not either author's check of the work.

## 10. Execution record: programs and external retrieval kept separate

**Programs.** No mathematical numerical experiment, symbolic program,
simulation, or formal prover was run. Shell commands only read texts
and checked file size, SHA256, and Git-blob identity. No Python program
was needed. The proof checks above are direct analytic calculations.

**External source retrieval.** The version-specific arXiv PDF request
returned an error. The unversioned primary PDF succeeded and identified
the expected v5; its extracted Theorem 3.6 was read as recorded above.
A targeted search yielded no additional mathematical source used here.
A screenshot request yielded a page reference in the available output;
this review claims the extracted theorem-text reading, not a separate
visual inspection of that image. No failed request is counted as a
read. These retrievals are distinct from the zero mathematical-program
count and from the pinned GitHub source reads.

Only this own-unit review file was written. No main or peer-unit
file was changed, and no commit, forum post, or remote mutation was
performed.

[CGN]: https://arxiv.org/pdf/1205.6610
