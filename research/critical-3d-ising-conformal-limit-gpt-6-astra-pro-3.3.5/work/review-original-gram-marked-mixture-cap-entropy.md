# MM77 v2: complete independent mathematical review

Unit **Ising 3.3.5**. Reviewer: **`/root/resume_cdf_reception`**.
Date: 2026-10-13 UTC. This is a nonauthor, nonblind review.

**Verdict: PASS for the complete corrected frozen v2 scope: W1–24 and
all unnumbered finite statements.** There are zero remaining mathematical,
source or scope fixes. One required scope correction was found in v1 and
has been closed by a separate, fully read v2. The entire continuing review
earns **one** new complete nonauthor MM77 vote. V1 is not retrospectively
made PASS and receives no separate vote. Authors root and SLP have zero
independent votes; no old vote is transferred.

## 1. Qualification, inputs and the actual correction

The authors are `/root/resume_slp_reception` and `/root`. I did not
participate in the formation, new proof or author checks of MM77, and
kept its forming files unread until the frozen package was assigned.
I am a mathematical author of its adopted BSR76 premise, CPD69 and other
earlier finite results, a reviewer of PVU70 and other related work, and
an author of the contemporaneous DTH78 hierarchy. Those roles make this
review nonblind; none supplies a new MM77 vote or a new independent review
of an already adopted premise. My separate moving-HS exploration was not
incorporated into MM77. Finding and requesting removal of an unsupported
scope claim during review does not constitute a new MM77 proof contribution.

I actually read the original v1 main424, source465, freeze95 and
formation gate106 in full. After W9 it asserted that the fixed actual
`B_C^0(i,j)` mark could invalidate global zero-field domination. No proof
or appropriate direct source was supplied. The existing TMC acceptance
explicitly distinguishes its more general all-cycle mark and local
curvature failure from fixed B/g marks and global domination.

I reported one required scope correction, saved the immutable v1 review
observation, and did not issue PASS. The authors acknowledged that both
initial author checks had missed the unsupported inference. All v1 files
and the earlier author control remain unchanged. V2 changes only that
paragraph: it now leaves the genuine fixed-B global comparison unresolved
and states why a general-mark local counterexample does not settle it.
I have read the entire final v2 main427, not only its diff, and verified the
exact literal v1-to-v2 difference. The correction is complete; W5, W7 and
W24 and their proof bytes did not change.

The final v2 three are:

| Object | Bytes / LF | SHA256 |
|---|---:|---|
| Main | 16520 / 427 | `e9069367ca02c2692863878e5f2b016ee3bb57a9506a65636cb7f3fca7c79714` |
| Source | 23294 / 472 | `29f153a265217bd8cd9675bfd4d342c30cc2d82cabe9fd0d717d60e9c10b3151` |
| Author freeze | 4986 / 122 | `04e0670c3d3c3de52aaf19242443a4f61e5423b1c812e666a7d65f5a26476520` |

I also read the final source472, freeze122, formation gate142, v2 root
control58 and diff16 in full. Exact read ranges and output chunks are in
the review evidence. These mathematical conclusions do not come from
identity checks or the authors' reported decisions.

## 2. Original model and the one-Gram expansion: W1–5

I checked the adopted finite setting: free zero-field pair-Ising on a
finite graph, finite nonnegative couplings, the entire original source
`X=sum w_x sigma_x`, original nonnegative q with `qF<=w`, and complete
source-plus-vacuum integer-current component laws. Observations are the
same original shared output; source coefficients or rates are not changed
after selecting a model. Unobserved latent vertices are retained.

The zero-field deletion entries B are nonnegative but need not be PSD.
Their entrywise products are precisely what expands the single Gram factor:

\[
 \sum_{ij}a_{(k,i,j),C}a_{(k,i,j),D}
 =4f_k^2Q_k(C)Q_k(D)\langle B_C^0,B_D^0\rangle_{HS}.
\]

Dividing this sum by the original T0 proves W4 without a second Gram or
individual inverse-Gram factor. At a fixed positive label and endpoint,
the C and D sums separately normalize by Xi, so they factor into
`pi_(ell,z) tensor pi_(ell,z)`. This assertion is only conditional on
that expanded label and endpoint. It does not assert that the original
unexpanded Pi0 components are independent.

Inserting the genuine endpoint density p_t gives the first identity in
W5. Exchanging the two equally weighted component sums gives exactly
the factor2 in the second identity. No Jensen step moves an original
component mean outside its square. The actual full normalization in p_t,
the current weights, g/T0 and both R-squared factors remain present.

If a_ell=0, all its nonnegative summands vanish, so no conditional law or
logarithm is taken. For a positive label every R is positive at every
finite real field and Xi>0. A zero-rate row is a zero channel. With no
active root the raw tensor is zero and no Pi0 normalization is formed.
For t>0 the finite Gaussian mixture has its stated density; time zero is
handled separately, without calling a point mass a Lebesgue density.
Finite-spin exponential bounds justify the integrals for every finite t.

## 3. Exact curvature and variance: W6–7

Differentiating log of a finite positive sum gives the mean of each
log-Hessian plus the covariance of each log-gradient. Here those two
objects are `-2 Delta_C` and `-2 d_C`. Therefore

\[
 \nabla^2\log\Xi_\ell=-2E_\pi\Delta_C+4\operatorname{Cov}_\pi(d_C).
\]

Solving this identity for the mean Delta and applying the Hilbert-space
variance identity gives W7 exactly. In particular V_ell is nonnegative
and cannot be discarded to bound the average squared norm from above.
No fieldwise entrywise sign or Loewner ordering of Delta is needed.
At zero, spin flip gives d_C=0, hence S_ell=0; the conditional variance
of B_C^0 generally remains. The old initial HS fee pays the sum of both
terms, not only the curvature of the marked mean.

## 4. The old cap, its correct constant and its boundary: W8–10

The adopted covariance/current identity is
`r_k=f_k E_Q R_C^2`. DSS bounds each source-spin covariance by its
zero-field value, so r_k/f_k<=1. Combined with `0<=B_ij<=A_ij`, this
proves Xi<=2f_k A_ij=c_ell. For a positive label this cap is positive.

For a supported root component, each log-summand Hessian satisfies
`2 C_C-2 C >= -2 rho_* I`, since the complement covariance is PSD and
the full relevant covariance has the separate DSS/operator cap. Taking
log of a positive sum only adds a PSD gradient covariance. Source-free
observations factor and cancel exactly as in BSR21a–c: their arbitrarily
large rates are not being assigned an unsupported complete spectral cap.

For b=grad log Xi and positive rho, the semiconvex Taylor inequality at
displacement b/(2rho) gives

\[
 \log\Xi(z+b/(2\rho))\ge\log\Xi(z)+|b|^2/(4\rho).
\]

The cap then proves W9 with coefficient4rho. The active model has
rho>0; the raw zero case was already excluded before a logarithm or
division. This is the old RM/NH capped-log-curvature estimate, reproved
self-containedly, and receives no new priority here.

At zero, summing W4 over C,D gives exactly a_ell^2/T0. Thus W10 is an
average under the actual expanded initial label marginal, not a record
supremum or a bare-Q average. V2 correctly makes no proof or counterexample
claim for Xi(z)<=Xi(0) with this specific fixed B mark.

## 5. The adapted Curie–Weiss law and first correction: W11–18

For N>=4 the couplings beta/N are finite and positive. Permutation
symmetry gives F_x=chi, so choosing q_x=1/chi gives exact qF=w with
the complete positive source. A has nonnegative entries and row sum1;
covariance PSD and the row-sum bound give operator norm exactly1.

The Gaussian identity for exp(beta S_N^2/(2N)) gives the stated auxiliary
x density, with conditionally independent spins of mean tanh x. This is
an integration formula for the same finite prior, not a changed current
law or actual observation. With a=beta/(N epsilon), its quadratic part
after x=sqrt(a)y is exactly -y^2/2. The remaining r satisfies

\[
 -uy^4/12\le r\le0,\qquad
 |r+uy^4/12|\le CNa^3|y|^6,
 \quad u=Na^2.
\]

I checked the global inequalities by differentiating tanh z-z+z^3/3
and using |tanh z|<=|z|. Bounded sixth derivatives give the global
Taylor remainder. Since `0<=exp(r)-1-r<=r^2/2` for r<=0, multiplying
by any fixed Gaussian polynomial and integrating leaves an error
`O_j(u^2+Na^3)`. Thus W14 has a genuine global integrable remainder.
There is no uncontrolled replacement of large-|y| tails.

Writing the denominator as `1-u/4+O(u^2+Na^3)`, Gaussian moments15
and105 give the normalized corrections

\[
 E_N y^2=1-u+O(u^2+Na^3),\qquad
 E_N y^4=3-8u+O(u^2+Na^3).
\]

Consequently the fourth cumulant of y is `-2u+O(u^2+Na^3)`.
The normalizer is bounded away from zero, and the same estimates bound
every fixed polynomial moment required below. A qualitative Gaussian
limit alone would not establish this first small cumulant coefficient.

Global Taylor bounds for tanh squared and fourth power now give

\[
 c_{4,N}=-2a^2u+O(a^2u^2+Na^5+a^3).
\]

The three relative errors are u, Na^3/u and a/u, of orders respectively
N^(-1/3), N^(-2/3), N^(-1/3). Since beta=1-N^(-1/3), W18 follows with
the stated leading constants. This derivation uses four distinct pins
directly, not subtraction of large extensive cumulant sums.

## 6. Source coincidences and the true tensor energy: W19–24

At zero, differentiating the adopted identity r_k=f_k E_Q R_C^2 twice
gives `partial_i partial_j r_k=-2f_k E_Q B_C(i,j)=-P_kij`.
The left side is the corresponding fourth cumulant with the original
source and all three weighted field slots. In this family each slot
contributes sqrt(q)=chi^(-1/2). This verifies the normalization used in
W21 rather than assuming a different source tensor.

For k,i,j distinct, a source at any of these three sites gives
`kappa4(sigma_k,sigma_k,sigma_i,sigma_j)=-2g^2`; the other N-3 sites
give c4. This proves `(N-3)c4-6g^2`. Direct use of sigma_i squared=1
gives `kappa4(S,sigma_k,sigma_i,sigma_i)=-2chi g` for k!=i and
`kappa4(S,sigma_i,sigma_i,sigma_i)=-2chi`. There is no extra factor3
inside the first of these identities.

All three ordered multiplicities are retained: N, 3N(N-1),
N(N-1)(N-2). After multiplying the cumulants by -chi^(-3/2), their
energy contributions are respectively

\[
 4N^{2/3}(1+O(N^{-1/3})),\quad O(N^{1/3}),\quad
 4N^{2/3}(1+O(N^{-1/3})).
\]

This proves the actual T0=8N^(2/3)(1+O(N^(-1/3))). For all-distinct
labels the cap is `2g/sqrt(chi)~2N^(-5/6)` while the tensor entry is
`2N^(-7/6)(1+O(N^(-1/3)))`. The log ratio is therefore
`(log N)/3+O(N^(-1/3))`, on asymptotically half the true label energy.

All-equal and the two root-repeated classes have cap ratio1. Only the
observer-repeated class has ratio1/g; its normalized energy is
O(N^(-1/3)), so its logarithmic contribution is O(N^(-1/3) log N).
Adding every class proves W24 with coefficient1/6. No current record
supremum, component deletion or removal of a Gram factor enters.

## 7. Source replay, reading depth and final scope

My own administrative replay checked24 direct objects and18 original
JSON nodes, source25/freezer2/formation3/v2-root2 descriptors, and the
source24/freezer26/formation27 protection manifests. The literal v1-to-v2
diff, immutable v1 package and observation, accepted BSR fields, seven
original/published/receipt identities,22 stored Git-tree hashes and three
canonical-plus-one-LF relations all match. No fresh remote retrieval is
claimed. With the actual formation gate and the TMC boundary reference,
the review protects29 input paths; details are in its evidence.

Necessary BSR proof passages were reopened; my earlier genuine full
BSR formation reading is preserved as history, not recounted as an
independent BSR review. NH175–310 was read for the exact old cap priority.
BSR author acceptance and gate were actually read. Other administrative
carrier identities and selected fields were parsed as such; they were
not represented as complete semantic rereads of every old review or
ancestor. External DSS is adopted in the precise accepted BSR finite
scope; no new whole-paper audit is claimed. PG all-order results are not
used in the Curie–Weiss argument.

The accepted obstruction concerns the particular initial cost W10 on
the stated finite adapted family. It neither contradicts the paid initial
HS fee nor proves failure of the desired actual positive-time H/U bound.
It is not a counterexample for the fixed Gaussian spatial source/rate
schedule or the critical three-dimensional prior. Both W7 contributions
remain unpaid at positive time. Fixed-model continuity gives no uniform
time window; original undamping and nonlinear budgets remain unpaid.

**The original full non-Gaussian conformal scaling-limit problem remains
OPEN.** This review is complete for the corrected finite package and
earns one new MM77 vote only. Author reception and publication have not
been pre-signed. My saved review and evidence will receive actual final
FULL readbacks and a fresh input-identity check recorded by an external
reviewer handoff. No mathematical program, simulation, enumeration,
received checker, AGENTS2 read, frozen edit, other-unit edit or remote
write was used.
