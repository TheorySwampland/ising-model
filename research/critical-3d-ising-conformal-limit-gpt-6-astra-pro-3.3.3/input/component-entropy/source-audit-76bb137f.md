# Independent intake audit: horizon entropy and low-moment component budgets

Read-only scratch audit by the current-mixing investigator of Ising 3.3.3,
2026-10-07. Remote source pin:
`76bb137fbaa4b37527ad948e6eb10d8d02e0b08a`.
Neither peer files nor any own-unit research/index file was modified.

**Finding:** no mandatory mathematical correction was found in HE1–HE24
or LM1–LM18, within their stated selected-scale, fixed-shape and ordered
limit scopes. The entropy premise HE5 remains an unproved actual-model
input. The low-moment result is a budget for the entire specified
straight-support family, not for all supports. This audit does not use
either companion review's pass label as a proof. In particular, the HE
review's disclosed involvement in preceding derivations was retained
as provenance, not treated as independent research evidence.

## 1. Frozen sources and actual reading scope

All four target texts below were read completely. Their exact downloaded
bytes were checked by Git blob hashing; an extra terminal LF introduced
by scratch materialization was removed only from our scratch copies
when doing so reproduced the supplied immutable blob. Metadata including
all SHA-256 values is in `sources/verified-source-metadata.json`.

| Target in unit 3.3.1 | Git blob | Bytes / lines |
|---|---|---|
| horizon-entropy-clearing-criterion.md | `fdd4af53822352f0f48a36c21ba772cb2671ea10` | 22,490 / 496 |
| review-horizon-entropy-clearing-criterion.md | `6f1877d37a2a7672d452ce4cf033cd403da5bd8c` | 13,297 / 239 |
| component-likelihood-low-moment-budget.md | `3d4e3dcbf6a0bd1e507e9678f8302e38a5b86555` | 12,944 / 292 |
| review-component-likelihood-low-moment-budget.md | `c550680d3faf8a1e74b17a7d049ee5f605e4648b` | 9,696 / 228 |

Additional authors were fetched or read directly, at these exact blobs:

| Input | Git blob | Direct reading used in this intake |
|---|---|---|
| unit 2 plane-vacuum-clearing.md | `f858933975587f6cb144c791107958c9fa82beb7` | Fixed-source query obstruction and finite defect lower bound (17)–(22); complete localization and exhaustion (31)–(36); complete support-density and high-moment appendix (53)–(61) |
| unit 2 plane-clearing-covariance-flow.md | `b3a403900caa68a4424fabf44e63fd845711e4ca` | Finite rooted loss/profile identities and selected bracket derivation; full actual-posterior comparison and ordered passage; finite growing-horizon estimates, full backward-ridge innovation calculation; plane-source tail, mixed-source tail and all-radius patch constants through (79) |
| unit 2 visited-deletion-loss.md | `5643076271f091a8193151ca2ae1a05f827703af` | Complete text, including actual Q law, one-visit and loss identities and arbitrary fixed-box compact-response proof |
| unit 2 endpoint-schur-corrector.md | `12f95767dd4b2a8f2e3b6719808085492b148764` | Complete text, including positive covariance-metric angle, endpoint behavior and retained limitations |
| unit 3.3.1 defect-norm-spatial-converse.md | `89bc6c8a1a0dd6f2861d02f077dff9ab9f1bd7bf` | Complete text; the proof dependencies used here are the positive fourth-root norm, translation cover and additive gradient, not its unrelated conditional strong conclusion |
| unit 3.3.3 square-root-plane-contacts.md | `77a199ed444beac95363118679e9e1748b455c94` | Earlier complete author/review work, with SQ1–SQ16 directly re-read for this intake: bounded/unbounded selector split, genuine cutoff, normalization and endpoint ranges |
| plain unit current-hit-prediction.md | `3c3876178ed92e47961d7ee0aaa6c2ab057ca9da` | Directly re-read finite conventions and the full signed-field, posterior-remainder and clearing proofs (1)–(15c) |

The free-graph reflection screen, critical infrared/sliding bound, MMS,
and original logarithmic Hardy bubble lower bound remain explicitly
inherited results at their source pins. This intake does not claim to
newly re-prove every earlier primary theorem. It does reconstruct the
uses of those inputs in HE and LM, including every new normalization
and limiting step. No bare unpublished preceding-session result is
inserted as a premise.

## 2. The two actual component laws and entropy transfer

The fundamental finite identity is the complete-component factorization

    Q_uv(C=S)=A_uv(S) Z_(H\S)^2/(C_uv Z_H^2),
    Q_p(C=S)=A_p(S) Z_(H\S)^2/(V_p Z_H^2).

It follows by retaining zero occupations across the entire boundary
of S and summing two exterior vacuum currents. The endpoint mixture
cancels its G(a,b) against the sourced-current normalizer. The diagonal
plane pair is a genuine rooted double-vacuum sector, and is essential.
The common exterior factor cancels in L=(V_p/C_uv)A_uv/A_p, but not
in either atom probability. Bulk zero-contact is a separate singular
sector. Thus E_Qp L<=1, not necessarily one; HE uses this submeasure
without silently renormalizing it.

The independent original-plane clocks give exact avoidance weight
exp(-t a_R M). Plane-source clearing yields

    E_Qp exp(-t a_R M)<=c/(c+t),
    c=|Pi_(LR)|/(a_R V_p)<=32L.

For completeness, the final bound uses the elementary all-radius cube
variance comparison V_plane(S)>=((S+1)^3/(2S+1)^2)chi_S, followed by
chi_S>=chi_R. It does not replace the original rate a_R by a_(LR).
The original cross-component screen gives the separate zero-contact
probability at most C/L on selected radii.

For B>1 the exact cutoff is

    E_Quv exp(-t a_R M)
      <=C/L + E_Qp[L log_+L]/log B + B c/(c+t).

Setting B=sqrt(1+t/(32L)) gives precisely HE4 and its factor two.
An infinite entropy makes only a trivial extended inequality. The
entropy is defined directly on the countable original-state support
law. No finite-volume entropy convergence or infinite adaptive clock
construction is used. At T_R=delta_R^(-1/336), fixed L gives a denominator
asymptotic to log(1/delta_R)/336, so HE5 implies HE6 in the stated order.

Neither uniform integrability nor its failure is silently inferred:
UI can coexist with infinite positive entropy, and entropy that is
small relative to a supplied growing log horizon need not yield UI.
The theorem concerns this proved time window.

## 3. Independent reconstruction of the enlarged-patch budget

The SQ selector genuinely controls q(r) only for r<=n, with
16R<=n<16(R+1). For n<r<=B_L R, axial monotonicity q(r)<=q(n)=h
extends the required upper envelope at a fixed L-dependent cost.
MMS and the native additive-gradient estimate then give, only over
the required finite displacement range,

    G(x)<=C_L h R^(3/2)(1+|x|)^(-3/2),
    |grad G(x)|<=C_L h R^(3/2)(1+|x|)^(-5/2).

The onsite terms are absorbed by h R^(3/2)>=c. Two-dimensional shell
sums yield hR^2 rho^(1/2) near the diagonal and
h^(3/2)R^2 rho^(-1/4) for the far G^(3/2) sum. These are not global
power-law assertions.

The lower bulk covariance uses only endpoint l1 distances <=12R<n.
The enlarged plane variance lower bound retains the old Pi_R rather
than requiring a new lower correlation estimate at LR. Original-state
translation averaging and positive fourth-root covers give response
denominators R^3 for the bulk source and R^2 for the plane source.
They compare to the original D_R and D_p, with constants allowed to
depend on fixed L. No translation invariance or cumulant monotonicity
is assigned to a punctured remainder.

The finite lower bound delta_f>=V_f/(sum f)^2 was checked against its
actual proof: one-visit gives F_x^2/V<=m_x, while
delta=sum_x f_x F_x m_x/V; weighted Holder gives the claimed inequality.
Thus delta_R>=c h and delta_p>=c_L h only at these scales. This is
not a scale-independent positive fourth amplitude.

The profile bracket is bounded by

    (a_R^2 T/V_R) sum_yz G(y,z) D(w,w,e_y,e_z).

Near the diagonal D<=2F_w(y)F_w(z); far away the fixed-positive-pair
quadratic form gives D^2<=2U_w(z)F_w(y)G(y,z). In both bulk and plane
normalizations the R,h factors cancel to leave
T[rho^(1/2)+sqrt(delta)rho^(-1/4)]. The cutoff
rho=max(R^(-1),delta^(2/3)) is admissible: delta>=c R^(-3/2) absorbs
the microscopic alternative. This proves both HE16 estimates with
constants independent of T.

The exact slab average has L2 error <=C_L epsilon^(1/4), coefficient
height <=C/(epsilon R sqrt(V_p)), and coefficient mass
<=C_L R^2/sqrt(V_p). Retaining the fourth tensor slot as a sum gives
the cubic height cost delta_R epsilon^(-3), not a fourth power.
The positive-source angle then gives
delta_p<=C_L[delta_R epsilon^(-3)+epsilon^(1/2)] and hence exponent
1/7 at epsilon=delta_R^(2/7). The argument also covers epsilon R<1
by the exact one-plane average and its valid upper coefficient bound.

For K=a_R G_A on the plane, the kernel bound has l^(5/4) norm
O_L(R^(-2/5)). Five-fold Young gives max_z(K^5)_zz=O_L(R^(-2));
PSD calculus, rather than fractional entrywise positivity, supplies
the l2-to-linfinity estimate for K^(5/2). The source covariance block
then gives ||K^(1/2)(K+eta I)^(-1)f||<=1, even for singular K. The
three-step resolvent expansion gives the complete eta dependence.

In the finite backward-ridge identity eta(t)=1/(T-t), drift cancels
exactly and the inverse is evaluated after each query. Its norm is
at most T-t. A signed predictable coefficient can be controlled by
the entrywise nonpositive covariance decrement and the positive
plane-source jump; no Loewner order of this decrement is needed.
The resulting budget is

    C_L[T^2 delta_R^(1/3)+T^4(1+T)^4 delta_R^(1/21)].

At T_R the exponents are 55/168 and 1/42. The supremum is outside
expectation. At fixed R,L,T_R, finite moments, complete-record
exhaustion and finite spin posterior sums pass before R changes.
An eventual containing-box threshold may depend on R,L,T_R. No
L(R) choice or uniform growing-volume rate is asserted.

## 4. Reflected Schur conclusion: the sign and projection checks

Let g be the ordinary complete-plane linear projection of M_u.
Reflection fixes the plane, so M_v has the same projection; reflection
positivity through finite linear approximants gives
N=C_uv-||g||^2>=0. This does not assume a limit conditional Gibbs law.

For the actual mask-and-spin record, the two reflected conditional
means agree. Thus P_ww-Q_ww=4(P_uv-Q_uv)>=0 for the fixed-coefficient
masked-linear predictor. Its cross projection is bounded by ||g||^2:
average any masked-linear statistic over the independent mask and
obtain an ordinary finite plane-linear statistic. The full orthogonal
residual is orthogonal to it.

The exact current-hit correction S=H-P is entrywise nonnegative by
the partition-ratio variance formula read directly in current-hit-
prediction. It is not claimed PSD. Positive sources yield
2S_uv<=S_ww. Consequently

    N/V_R <= E C_after(u,v)/V_R
                              +(E ell_t-q_(R,L)(t))/2.

Here the deterministic masked-linear score is at least q(t), because
its exact strength is (exp(a_R t)-1)/a_R>=t. This reconstructs HE24
with the correct coefficient, source normalization and retained slack.
Together with HE5 and the window it gives the conditional HE7 only.

## 5. LM: exact finite obstructions and actual low-moment family

On a finite path of ell edges, the opposite sourced current forces
all edges present, whereas under a rooted double vacuum the whole
path probability is t^(2ell). Thus L=t^(-2ell) on that event and the
entropy is 2ell log(1/t). The full-current and total-current source
laws are parity singular, so their infinite relative entropy supplies
no finite data-processing bound on this support likelihood. This is
a finite-graph obstruction to a generic channel argument, not an
actual three-dimensional macroscopic entropy counterexample.

For trees W_ab=W_0 exp(d_tree(a,b)). The tree four-point metric proves
LM6 after summing every ordered pair, including repeated plane marks.
The path example proves sharpness of factor two. A single articulation
does retain its exact factorization even when other branches contain
cycles. None of this proves a multiple-port cyclic comparison.

The actual straight-family calculation retains all exterior mass.
There are O_K(R^4) axis-normal induced paths, each of length between
cR and C_K R. The geometric source sums cost a constant times r^ell,
without an extra R^2. A full lattice collar has 4ell+6 crossing edges.
The even-crossing-current subseries gives an exterior factor at most
cosh(beta_c)^(-2(5ell+6)). Combining with C_uv>=c R^(9/2) gives the
base t(1-t^2)^4 for the bulk atom. The q-moment base becomes
t^(2-q)(1-t^2)^4. It is at most one up to the displayed q_lo>2.
After summing the family the polynomial prefactor is
R^(3/2-2q), so even at q=q_lo it vanishes. The entropy budget retains
only an extra O(R), still exponentially dominated. This neither
counts nor bounds general bent, branched or cyclic supports.

## 6. What finite energy, source mass and CR do and do not supply

Finite energy yields bounds on actual spin pin probabilities and on
finite support atom probabilities. It does not make the two current
parity laws mutually absolutely continuous. After projecting to
supports, the exact remaining issue is the internal coefficient ratio
A_uv/A_p, including its sum over all cyclic and branched records.
The connected-multigraph parity count in the companion scratch
candidate makes this issue explicit rather than replacing it by an
induced-graph covariance.

A coarse path-flip comparison inside each occupied connected graph
has a cost exponential in its chemical path length; bounding that
length by |S|-1 leaves an exponential-volume bound. The listed screen
controls extrinsic radius, not this entropy cost. No usable logarithmic
average bound follows from this calculation. One should not claim
its absence as a proof that all possible finite-energy arguments fail.

The just-reviewed CR theorem concerns full spin-posterior differences
under an independent sparse mask, controlled by original covariance
rows and a rank-one covariance norm. It retains the original spin law.
It supplies no identity changing that record into Q_uv or Q_p and no
bound on E_Qp L log_+L. The same warning applies to related annealed
spin-posterior estimates: a small posterior difference and the support
likelihood entropy are distinct objects until a proved coupling or
density estimate links them. A hypothetical Gaussian branch or a
linear Schur defect cannot be used as such a link by declaration.

## 7. New exact follow-up obtained from this intake

The companion `separating-cycle-port-obstruction.md` derives a new
recordwise obstruction with the exact same support laws. A long
uniform-coupling plane cycle, with plus and minus normal stems attached
at one cycle vertex, is a true separating-set example. If n is its
cycle length, its connected endpoint row ratio R_n is uniformly
bounded, while

    A_uv A_p/(A_up A_vp)=n/R_n ->infinity.

The cancellation holds for the whole source sums, not just selected
endpoints. An induced actual Z^3 realization uses fixed smooth
macroscopic u/v and a cycle of length 4 floor(R^(1/4)). It even has
T_R a_R M=O(R^(-55/224)) on the original selected radii. Thus a generic
recordwise tree-port extension cannot close HE5, even with a genuine
separator and a restriction to horizon-small contact records.

Its original-law entropy atom is nevertheless at most
C_L R^(-7/2)[t(1-t^2)^4]^(8R+n), and its specified low moments vanish.
The construction therefore does not decide HE5. It isolates the need
for an averaged error budget, or a topology-dependent comparison with
a proved original-law sum. The full candidate proof is independently
reviewable; it is not an amendment to either accepted peer theorem.
