# Review of the all-space induced-path likelihood budget

Research date: 2026-10-08. Unit: Ising 3.3.1.

**Verdict: PASS for (IP1)–(IP16) and their stated family of finite
induced path supports.** The complete final
[main proof](induced-path-likelihood-budget.md) was read after the
finite-volume normalization clarification. The reviewed bytes are:

- SHA256 `af43b5735ddc17dd31dc24946c71ff91ca708e9f82f2e3c48b21c2e0e98847ac`;
- Git blob `67f769c0e42446e0d7588eb2cda35a109cc77cef`;
- 12,248 bytes.

This audit independently checks the source sum, collar partition
bound, all-space path count, tail summation, primary infrared
normalization, analytic random-walk tail and exact arithmetic. It
does not infer a theorem from the earlier straight-family review or
from a numerical simulation.

## 1. Original source law and induced support

The source and normalization inputs were checked in
[component-likelihood-low-moment-budget.md](component-likelihood-low-moment-budget.md),
LM1–2, LM4 and LM8, with its stated author SHA256
`6a658e8b6f2cfc53ad39d115ee8dbe072f2d6bcbbb7eefa1921a2b4aac388b54`
and Git blob `3d4e3dcbf6a0bd1e507e9678f8302e38a5b86555`.
Their underlying peer support law and selected-scale inputs had
previously been read directly; this review imports only those
specified identities and normalizers, not an unproved general
support comparison.

The final finite probabilities correctly use Q_(uv,H), Q_(p,H),
C_(uv,H) and V_(p,H) on the same original finite graph. The
infinite-state constants enter only after fixed-source free
exhaustion. The ratio on positive contact is an unrenormalized
bulk submeasure density. Both probabilities retain the exterior
factor Z_(H\S)^2/Z_H^2; it cancels only in their ratio. Ordered
diagonal plane pairs remain available even when their source
boundary is empty.

The family P_R contains supports whose INDUCED nearest-neighbor
graph is a path. It is not the event that a more complicated
component merely contains a path. Requiring both nonzero source
supports and positive queried-patch contact is correct: supports
outside those sectors contribute zero to the likelihood under Q_p.
Paths may turn, revisit the separating plane and leave every fixed
macroscopic box. Distinct vertex supports still have no chords or
branches. Source separation gives ell>=4R regardless of this geometry.

## 2. Atom estimate and all-space count: (IP4)–(IP10)

On a tree, the source parity forces odd/even edge weights on the
marked path and occupied even/even weights elsewhere. This gives
W_S(x_i,x_j)=sinh(beta_c)^(2ell) r^|i-j|, including equal marks.
For i<=j, the two geometric sums have product at most
r^ell/(1-r^(-1))^2. The opposite triangle gives the same bound;
double-counting a diagonal only enlarges it. This proves (IP4)
without any assumption that the two source sets occur in a single
ordered block along the path. In particular there is no unwanted
ell^2 factor. One plane diagonal root is enough for A_p>=W_0.

For an induced path of ell edges the ambient crossing-edge count is
6(ell+1)-2ell=4ell+6. The distinction between crossing and all
incident edges is retained. Once the entire collar is inside the
finite outer box, arbitrary even occupation on each crossing edge
preserves empty boundary at both endpoints. Combining it with
independent sourceless currents on the two induced sides gives an
injective subclass of the original vacuum partition sum. Therefore
the factor cosh(beta_c)^(4ell+6) in (IP6) is justified without a
current FKG or coupling-monotonicity assertion. The path's internal
vacuum partition is cosh(beta_c)^ell.

I checked the resulting powers separately. Since
C_uv>=cR^(9/2), multiplying the source coefficient by the squared
partition-ratio bound gives

    Q_uv(C=S)<=C R^(-9/2)[t(1-t^2)^4]^ell.

Multiplication by the (q-1)-st power of the likelihood bound adds
R^(-2q+2)t^(-(q-1)ell), giving exactly (IP7). The extra collar
constant (1-t^2)^6 is harmless and has not been mistaken for a
length-dependent factor.

For the all-space count, any support has at least one vertex in
the O(R^3) nonzero u-source sites. The anchor, its index among the
ell+1 oriented path positions, and a nonbacktracking increment list
determine the initial vertex and then the whole support. Counting
all 6*5^(ell-1) such lists only overcounts: non-self-avoiding and
non-induced lists add extraneous records. This proves (IP8) even
with no upper length or spatial cutoff.

After multiplication by this count, the moment prefactor is
R^(1/2-2q). The geometric tail of (ell+1) starting at 4R contributes
one additional factor R, yielding (IP9). For entropy the logarithm
is at most C_L+ell log r, so the tail has an additional ell and
gives the stated R^(1/2) prefactor in (IP10). Both arguments require
a strict gap below one in the indicated lambda. They say nothing
at equality.

The order of limits is sound. Each fixed support is first given
its full collar in genuine finite free boxes. Its own probability
bound passes at fixed R. Only afterward are the nonnegative atom
bounds summed in the original law over the countable all-space
family. No boundary-touching finite path is assigned a nonexistent
collar, and no uniform-integrability interchange of an unbounded
family with outer exhaustion is used.

## 3. Primary infrared normalization: (IP11)

The reviewer directly opened the primary
[Fröhlich–Simon–Spencer paper](https://math.caltech.edu/SimonPapers/65.pdf),
DOI [10.1007/BF01608557](https://doi.org/10.1007/BF01608557),
and checked Section 2's Hamiltonian convention, Theorem 3.1
(3.1)–(3.3), and the subsequent Ising/nonzero-field discussion
on printed pages 81 and 85–86. The available primary text was
checked; no claim of a separate successful image inspection is
needed here.

Its Hamiltonian counts each unordered nearest-neighbor edge once,
and its J is the inverse-temperature coupling in the unit-length
spin model. The infrared mass estimate has the factor N/(2J)
multiplying the integral of [sum_j(1-cos k_j)]^(-1). For N=1,
the nonzero-field argument followed by the zero-field limit bounds
the Ising spontaneous-magnetization critical coupling by I(3)/2.
Since 1-phi=(1/3)sum_j(1-cos k_j), W=3I(3), so (IP11) has the
correct factor W/6. This does not identify a periodic limiting
state with the prescribed critical free state.

No decimal Watson value or simulated critical temperature from
the primary discussion is used in the subsequent certificate.

## 4. Return expansion, analytic tail and exact certificate

The map shifting all three Fourier coordinates by pi modulo 2pi
preserves measure and sends phi to -phi. Averaging the resolvents
gives (1-phi^2)^(-1); its nonnegative power series permits Tonelli
even before finiteness is known. This proves (IP12).

On phi>=0, log phi<=-(1-phi). The symmetry doubles the integral
over that half of the torus. With 1-cos k>=2k^2/pi^2, its integrand
is bounded by exp(-4n|k|^2/(3pi^2)). Extending this positive
Gaussian to R^3 gives exactly

    2/(2pi)^3 * [3pi^3/(4n)]^(3/2)
       =(3pi)^(3/2)/(32 n^(3/2)).

The integral estimate for sum_(n>N)n^(-3/2) supplies the extra
factor two in the tail. Thus (IP13), including both constants,
is an analytic bound independent of the finite computation.

A return walk of length 2n has i positive and i negative steps
in the first coordinate, and similarly j,k with i+j+k=n.
Its count is (2n)!/(i!^2 j!^2 k!^2). Grouping two coordinates
and applying Vandermonde gives (IP14), including the denominator
6^(2n)=36^n. The computation does not rely on a guessed recurrence.

The complete final
[checker](../checks/check_induced_path_ir_constants.py) was read,
at SHA256
`adb3ae1bbdf39ef2039a67c5912ea8a0311ca05f2b874ad76bfcfa6259ae0ec8`.
Its binomial updates are exact integer identities. Its Horner
accumulation numerator after step n has common denominator 36^n;
the n=0 term is included. All claimed final comparisons use exact
integers or Fraction, not floating point.

In addition, the reviewer ran a separate read-only calculation
using Python math.comb directly for every binomial in the full
sum through n=1024, under `uv run --offline python`. It verified
the strict bound by cross multiplication and reproduced the raw
numerator SHA256
`29407a21218806b60eeaffa840aa2f9b42f444e17b298ba4dfcae950b963ef31`.
The rational tail and q=101/100 comparison also passed. This
independent calculation wrote no repository output.

The published deterministic
[report](../output/induced-path-ir-constants.json) was read at
SHA256 `bf00762de9caad9e7778d27513690a027f3ec47ce9c0626d914706183e94a144`.
The certified finite sum is below 751/500; the analytic tail is
at most 1023/17920 using pi<22/7 and sqrt(3pi)<31/10.
Their sum is 698471/448000<39/25. This proves the strict upper
bound beta_c<13/50 in (IP15).

The certificate verifies finite arithmetic only. Current
factorization, counting, infrared normalization and the infinite
return tail are supplied by the analytic proof, not by the report.

## 5. Strict contraction and scope

For lambda_q(t)=5t^(2-q)(1-t^2)^4 the derivative in t has sign
(2-q)-(10-q)t^2. Over the stated rectangle this is at least
95569/250000>0. The derivative in q is positive because t<1.
Raising lambda_(101/100)(13/50) to the positive integer power
100 gives the exact rational expression in (IP16), independently
checked to be strictly below one. Together with tanh(beta_c)<beta_c,
this proves a uniform strict contraction for 1<=q<=101/100.

The resulting theorem controls the total likelihood q-moment
contribution from every finite induced path support, for this
explicit interval above one, and its entropy contribution. It
covers arbitrary turns, lengths, excursions and multiple patch
contacts. It does not cover a branched or cyclic induced support
merely because that support contains a long path.

The existing large-q straight-support obstruction is compatible
with this result. The new sum uses a small q interval and pays an
exponential path-count factor; it does not claim all moments or
global support-density UI. No positive original fourth-defect
amplitude, full field limit, OS completion or conformal limit is
proved. The original O1–O5 target remains open. Only this review
file was newly written by the reviewer; no peer file was modified.
