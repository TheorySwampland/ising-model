# Complete independent review: actual response moments and response-weighted truncation

Unit **Ising 3.3.8**, batch **17**, 2026-10-12 UTC.
Reviewer: **/root/audit_response**.
Mathematical author: **Lacia / /root/audit_scale**.
Decision: **PASS** for the complete RT1–RT35 deduction at the final
freeze identified below, including its explicit seed convention and
its conditional positive-amplitude interface. No further change to
the author manuscript is requested by this review.

## 1. Object, complete reading, revision, and independence

The final reviewed object is
[response-weighted-tightness-batch-17.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/response-weighted-tightness-batch-17.md):

- **24,794 UTF-8 bytes; 618 LF**;
- SHA256 **dfcb8f91cc7256f49278dc768179271b1a2ff846cd72c2d42dbbcd9ec2251552**.

I first read the complete initial freeze: all nine sections,
RT1–RT35, all proofs, the marked-law formulas, both stopping rules,
the countable limits, and the source and remaining-gap statements.
That initial object had 23,723 UTF-8 bytes, 599 LF, and SHA256
`7faeeb3ca52180b0e74fffaca37d9acbdccfd6262e203f61c435c5806a693651`.
I preserved its exact bytes for comparison before the author changed
the file.

After submitting that first freeze, the **author independently
identified a seed-normalization clarification** and informed root.
Root relayed it before I supplied a review vote or formation feedback.
I withheld a decision pending the new freeze. I then read the whole
new paragraph and its surrounding Section 4, and compared the two
files: exactly 19 lines were inserted after old LF259; all other
bytes were unchanged. Thus the complete final object, including the
only revised text, has been read and checked. The final hash and
size were independently verified. This review records the seed
change as an author self-correction after submission, not as my
formation contribution or a correction originating in this review.

I did not help form the moment inequalities, response-law argument,
or second stopping construction. Root instructed me to avoid such
formation feedback while the author worked; I did so. Reviewing the
preceding PT manuscript does not make me a coauthor of this new RT
deduction. Root's selection of the continuation supplies no part of
this independent review vote.

## 2. Fixed source and the exact adopted input

The direct source is published B16 at immutable remote main
**ca654c912fd184e6dacb18fa0ef2a2eeaf971501**. I fetched the PT main
through the GitHub plugin at that pin and read it completely again.
Its returned Git blob agrees with the previously reviewed frozen
bytes. I also verified the published identity of my preceding PT
review.

| Source | Actual reading and use | Exact identity |
| --- | --- | --- |
| [Published PT main][PT] | Complete 512-LF main; in particular the original laws, PT7–PT15 inclusive conditional future, PT5–PT6 original FK moments, PT19 cutoff, and PT24–PT25 genuine source and history passage. | Git blob `ebd2bd6e8fd74cff5d9c2991fd34e123d0f57072`; SHA256 `a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621`. |
| [Published PT review][PT-review] | My complete preceding 380-LF review, already written and read in B16; publication identity newly verified. It documents the adopted-input and unpaid-positive-response scope. This is not an additional ancestor review vote. | Git blob `57cc7c34f1e96e3abbd315398d183d1a215fc2f5`; SHA256 `07a21139a824291c7b8d38bf38dfbe4c8adeb40bbbb8228f2645cfad15587f0c`. |

The MH/NI and primary inputs behind PT retain the reading and source
limits in that prior review and in
[mh-interface-reading-batch-16.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/mh-interface-reading-batch-16.md).
No new complete review of those ancestors or their primary papers is
claimed here. The new RT arguments need no additional geometric or
external theorem input beyond the explicitly adopted PT conclusions.

For fixed K and fixed scan seed, every expectation in RT1–RT16 is
under the original unweighted upper FK law. For outside variables
this is exactly its outside marginal. The lower deleted conditional
model occurs inside q; it is not the sampling law of the prefixes.
The source and original V remain fixed.

RT3 includes the current term q at stage j. Since q is nonnegative
and measurable at that stage, this gives

\[
q_j\le E\!\left[\sum_{k\ge j}q_k\mid\mathscr F_j\right]
 =C_j\le B_j.
\]

The inclusion of the current index and its measurability are both
essential later. Also ET=R_K at most V, so T is finite almost surely.
It is the random sum of predictable nonnegative drifts, not the
signed realized variance increment and not its mean R_K.

## 3. RT5–RT10: the complete response in Lp

For real p greater than one, the function x to the power p minus one
is increasing on the nonnegative axis. Thus the defined D terms are
nonnegative even when p is between one and two. Each D at index i is
measurable in the current field: its cumulative sum includes q_i,
which is already known before the next edge observation.

Integrating p times x to the power p minus one on each cumulative
increment and using its right endpoint gives the inequality in RT6.
The following equality is exact:

\[
\sum_{j<m}q_jP_{j+1}^{p-1}
 =\sum_{i<m}\bigl(P_{i+1}^{p-1}-P_i^{p-1}\bigr)
                    \sum_{j=i}^{m-1}q_j.
\]

Both sums are finite. The diagonal term q_i in the inner sum is
present; removing it would invalidate the equality and would not
match the inclusive conditional future.

The finite-horizon conditional tail is bounded above by C_i and
then B_i. Multiplication by the measurable nonnegative D_i and
conditioning therefore has the direction used in RT7. Also
E[D_i B_i]=E[D_i S]. Summing the D terms telescopes to
T_m to the power p minus one. Holder's inequality gives

\[
E T_m^p\le pE[S T_m^{p-1}]
 \le p\|S\|_p\|T_m\|_p^{p-1}.
\]

This use of Holder is not circular. For each finite m, q_i at most
B_i and conditional Jensen give B_i in Lp, hence T_m in Lp. Also
D_i is at most T_m to the power p minus one, so all intermediate
products are integrable. Division is used only when the finite norm
is positive. Monotone convergence of T_m to T then proves RT5 with
constant p for every finite real p greater than one. The p=1
statement is separately supplied by the exact first moment.

Inserting PT's original FK moments gives RT8. At n=2 its constant is
4 times 3, namely 12. On the event T greater than MV, T is at most
T squared divided by MV, which verifies the uniform-integrability
estimate in RT9.

For RT10, the displayed moment bound gives
P(T greater than uV) at most (2n squared divided by u) to the power n.
If u is at least eight and n is the stated floor, the ratio is at
most one fourth and

\[
4^{-n}\le4\exp\{-\log(2)\sqrt{u/2}\}.
\]

For u below eight this last upper expression is at least one, so
the trivial probability bound supplies the stated minimum. The
constants, the endpoint u=8, and the exponent in RT10 are correct.
These are original-law bounds normalized by the original V.

## 4. RT11–RT16: stopped moments with the first moment retained

The first stopping time is precisely PT's strict variance crossing.
At stage j, the event j less than tau is measurable. On it the
current q is at most B and B is at most c=RV. Off it all future a
terms vanish. Therefore the stopped conditional future satisfies

\[
E\!\left[\sum_{k\ge j}a_k\mid\mathscr F_j\right]
 \le\mathbf1_{\{j<\tau_R\}}C_j\le c.
\]

This is generally an inequality, as the manuscript states; it is
not an identification of that future with C after another cutoff.
The current a_j is included in this bound.

The expansion of the nth power of a finite sum gives one term for
each ordered list. Grouping by its nondecreasing multiset leaves
coefficient n! divided by the factorials of its multiplicities,
which is at most n!. This proves the comparison with W in RT14,
including repeated indices.

For the recursion in RT15, its exact grouping is

\[
W_{n,m}
 =\sum_{0\le i_1\le\cdots\le i_{n-1}<m}
 a_{i_1}\cdots a_{i_{n-1}}
 \sum_{k=i_{n-1}}^{m-1}a_k.
\]

The preceding product is measurable in the field at its final
index, including repetitions of that index. The conditional tail
starts at that same index. Applying RT12 thus gives E W_n at most
c E W_(n−1), with no missing diagonal or reversed inequality.
The base is exactly E W_1=E T_(R,m), not an upper bound V.
Finite-horizon products are integrable since each a is at most c.

Iteration and the power comparison give
E T_(R,m) to the nth power at most n! c to the power n−1 times
E T_(R,m). Both sides pass monotonically as m increases; the limiting
first moment is finite and remains the same E T_R. This proves
RT13 including n=1. Positive series then give RT16 for lambda in
[0,1). No exponential integrability is presumed before this sum,
and the source-response mean has not been discarded or replaced by V.

## 5. RT17–RT22: original history, seed, and marked probabilities

The original ordered-pair/history prior is unchanged: its pair factor
is w_x w_y G(x,y) divided by V, and its conditional complete parity
history factor is pi. The diagonal has the empty history, and every
zero query remains in K. The fresh FK sample is independent of that
history. The conditional source is never renormalized after either
draw.

For each fixed history and seed, the bounds have the same V and c.
Their constants do not depend on K or scan choice. Averaging the
unnormalized inequalities therefore preserves them, in particular

\[
E_{\mathbb P}T_R^n\le n!c^{n-1}\mathcal R_R.
\]

The exact first moment on the right becomes the averaged first
moment; there is no mean history-length requirement or integration
of the fixed-K density bound. The stopped history intensity may
depend on the chosen scan, as explicitly retained in ell_R.

### The author's seed clarification

With an independent seed, the initial variable is the pair (history,
seed), and the base measure is nu times rho times phi. The new
paragraph correctly requires averaging **unnormalized** response
mass under this product and dividing once by the resulting global
response mean. Thus the seed marginal has density

\[
\frac{r_R(\theta)}{\mathcal R_R}\,\rho(d\theta),\qquad
r_R(\theta)=E_{\nu\otimes\varphi}T_R(\mathbf h,\theta,\omega).
\]

Its integral is one when the global denominator is positive. A
zero-response seed contributes zero mass; no seedwise zero
denominator is introduced. Projecting to history averages the
unnormalized conditional T_R over rho and gives exactly the revised
ell_R formula. Since stopping may change response means differently
for different seeds, mixing already normalized seedwise laws with
the original seed weights would give a different measure. The final
text expressly excludes that operation. Later uses of the initial
variable and marked prefix follow this augmented convention; the
seed can subsequently be forgotten by a measurable projection.

### Normalization and the actual prefix product

For positive global response mean, Tonelli shows that the mass in
RT20 is one. Summing over marks gives sample density T_R divided
by that mean; integrating the sample gives history density ell_R
divided by the same mean. Ell_R is at most R_K and hence at most V.
If the global mean is zero, nonnegativity makes all response mass
zero almost surely, and the normalized law is correctly left
undefined. The unnormalized moment and mass bounds still hold.

Given a fixed history and seed, an admissible length-j prefix has
exactly the product of the successive original upper conditional
open or closed probabilities in RT22. These are the s factors, not
the lower r factors and not independent bare Bernoulli probabilities.
Predictable selection of edge labels adds no hidden event.
Nonadmissible label sequences have probability zero.

Both q_j and the indicator that B_0 through B_j are at most RV are
constant on this prefix. Multiplication by these quantities and by
the complete original prior proves the marked-prefix formula. The
indicator is exactly j less than tau, including the current stage;
the empty product at j=0 is one. With a random seed its unnormalized
prefix weights are integrated against rho and only then normalized
globally, as required by the correction above.

The resulting law is an explicitly defined response tilt. Its own
transitions need not be the original upper FK transitions. The proof
uses the latter to calculate its weights, not to assert that the
tilt leaves the process unchanged. No source-biased FK completion
is substituted for either probability experiment.

## 6. RT23–RT24: intensity under its response weight

Summing the marks in RT20 makes the exponential moment under the
response law equal to E[T_R exp(lambda T_R/c)] divided by the
same actual mean. For its nth series coefficient, RT19 with n+1
gives (n+1)! c to the power n times that mean. The mean therefore
cancels coefficient by coefficient, and

\[
\sum_{n\ge0}(n+1)\lambda^n=(1-\lambda)^{-2}.
\]

Every series interchange is nonnegative. This proves RT23 for every
positive response mean, however small, including the global seed
mixture. It is a Gamma(2)-type moment bound, not an assertion that
the intensity has that law or is stochastically dominated by it.

At lambda one half, exponential Markov gives the constant four and
exponent minus u divided by two in RT24. The equality in that formula
is exactly the fraction of unnormalized response mass carried by
the indicated excessive-intensity samples. The exponential tail
also implies uniform integrability of T_R/(RV) under these response
laws. It supplies no amplitude-free control of their densities on
arbitrary rare events under the original unweighted measure.

## 7. RT25–RT30: the second stopping rule and total variation

The accumulated sum P_j^R contains only a_i with i less than j.
It is measurable from the current prefix, together with the fixed
initial variables. The strict crossing in sigma is therefore a
stopping time, and multiplying by j less than sigma preserves
predictability. A stage retained by both cutoffs satisfies
j less than tau and j less than sigma.

If sigma is finite, it is at least one because the initial past sum
is zero and u is nonnegative. The last retained term is at stage
sigma minus one. Before it the accumulated sum was at most uc;
the term is at most c. The retained total is therefore at most
(u+1)c. If sigma is infinite, every finite past sum is at most uc,
and the full increasing sum is at most uc. This proves RT26 also
for u=0, a strict-threshold equality, and a crossing caused by the
last nonzero term of a finite scan.

The first variance crossing likewise retains its creating query;
both arguments concern the pre-query stage. Thus neither cutoff
loses the required bound at a boundary index. On the stages retained
by both rules, B_j is at most RV and P_j^R is at most uRV.

If T_R is at most uc, no finite partial sum exceeds uc and the
second cutoff removes nothing. Otherwise the removed nonnegative
sum is at most T_R. RT24 then proves RT27 with the **relative**
factor multiplying the same already-stopped mean. In the zero-mean
branch it follows directly from nonnegativity, without a normalized
law. For positive mean, u_epsilon=2 log(4/epsilon) gives exactly
the loss fraction epsilon. Because epsilon is strictly less than
one, the twice-stopped mean is positive.

In the marked space let A be the event J less than sigma. The
unnormalized marked weights restricted to A are exactly b_j times
the base measure, and

\[
\widehat{\mathbb P}_R(A)
 =\mathcal R_{R,u}/\mathcal R_R.
\]

Consequently RT29 is the exact conditional probability identity,
not just an inequality. Under the stated supremum-over-events TV
convention, conditioning a probability on an event of positive mass
p changes it by exactly 1−p: the density computation gives L1
distance 2(1−p), and the event itself attains the TV difference.
This proves RT30 with epsilon, rather than twice epsilon.

The event A is determined by the marked prefix and its initial
variables, including the seed when one is present: its cumulative
response is already known there. The additional selection does not
inspect unseen FK bits. Any full-sample, prefix, history, or
seed-forgetting projection contracts TV, so all stated marginal
comparisons follow. They compare the two specified response laws;
they do not assert closeness to the original FK or history law.

## 8. RT31–RT33: what the relative estimate does and does not pay

The first variance cutoff keeps PT's absolute loss bound V eta(R).
Given the separate assumption of a full outside-response floor
delta V on a specified scale family, one fixed R with eta(R) at
most delta/2 retains at least delta V/2. Applying the second cutoff
with epsilon one half retains at least delta V/4 and bounds the
whole retained sample sum by (1+2 log 8)RV. This verifies RT32 and
its converse by positivity. The existence of delta is not supplied
by this deduction.

The second cutoff's relative bound remains valid when the already
retained mean tends to zero. It does not remove V eta(R) divided by
the full mean when the first cutoff is compared relatively to the
full response. This distinction is correctly maintained.

For any event in the original joint probability space, Holder and
RT5 give precisely RT33. These norms can be taken after the original
history and seed average: the fixed-parameter estimates have uniform
constants and S has its unchanged original FK distribution. At p=2
the coefficient is at most square root twelve times V divided by
the full response mean. The proof gives no cancellation of that
denominator for arbitrary events. Likewise ell_R divided by the
stopped mean can concentrate on rare histories as the latter mean
vanishes. The manuscript's limitation is substantive and correct.

## 9. RT34–RT35: infinite source, all real scales, and final scope

RT uses PT's constructed original critical probability spaces. It
does not attempt a simultaneous new source, box, and scan limit.
At each fixed real N at least four, the original Gaussian source is
nonnegative and summable, its original variance normalizer is
positive and finite, and V_N equals one exactly. It is selected
before the history, seed, or FK observations.

The adopted PT passage fixes scale, finite K, finite prefix, and
finite source support before the critical free-box construction;
it restores the summable source before completing the countable
scan. That supplies RT3 in the actual infinite law. For the new
Lp proof, S and each finite-prefix B are bounded by the fixed-scale
W squared, so every finite-horizon expression is integrable. The
uniform final moment bounds use PT's original moments rather than
a uniform bound on W. Monotone convergence then proves the complete
random-response moments.

For the first-stopped sum, each a is at most RV. The finite ordered
sums pass monotonically, keeping the limiting first moment. Positive
power series give the exponential conclusions only afterward.
Both stopping times are defined inside the constructed infinite
space, and the marked measures are countable nonnegative sums of
their finite-stage weights. No entire moving stopping event is
treated as a finite-box cylinder observable.

Only after each fixed finite K and fixed seed is treated are the
unnormalized expressions averaged over the proper original history
and, if used, the independent seed. All constants survive this
average. No moment of a history or scan length, no exponential
moment in the size of K, and no lower bound on a particular prefix
probability is assumed uniformly across scales.

These facts justify RT35 and the response-weighted statements for
every real N in the stipulated range, with uniform constants and
only the explicit positivity requirement on the relevant normalized
law. They neither imply convergence nor a positive lower bound for
the response means. The estimates control response intensity and
two specified truncations; they do not prove spatial compactness
of histories, a positive outside-feedback amplitude, or the missing
geometric certificate. Fragmentation remains a separate component
of total history loss.

The original fixed power normalization, constant amplitude,
full-sequence field law, non-Gaussianity, OS clustering, and Möbius
covariance remain unproved by RT, exactly as stated in the main.

**Final decision: PASS for the complete final RT1–RT35 manuscript at
SHA256 dfcb8f91cc7256f49278dc768179271b1a2ff846cd72c2d42dbbcd9ec2251552.**
The author's post-submission seed clarification has been checked and
correctly resolves its normalization issue. No further amendment is
requested. Verification consisted of complete text reading, exact
analytic arguments, and document identity/difference checks. No
numerical or symbolic mathematical program, simulation, formal
prover, commit, forum post, author-file edit, or peer-unit edit was
performed for this review.

[PT]: https://github.com/TheorySwampland/ising-model/blob/ca654c912fd184e6dacb18fa0ef2a2eeaf971501/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/prefix-variance-localization-batch-16.md
[PT-review]: https://github.com/TheorySwampland/ising-model/blob/ca654c912fd184e6dacb18fa0ef2a2eeaf971501/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-prefix-variance-localization-batch-16.md
