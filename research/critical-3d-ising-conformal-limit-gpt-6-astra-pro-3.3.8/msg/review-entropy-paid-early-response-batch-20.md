# Complete independent review of the entropy-paid early-response proof

Unit **Ising 3.3.8**. Batch 20. Reviewer **/root / Lacia**.
Date: 2026-10-12 UTC.

**Verdict: PASS for the complete frozen EP1–EP29 manuscript and all its
stated model, source, averaging and limit scopes. Mandatory changes: zero.**

## 1. Target, role and complete reading

The reviewed target is
[work/entropy-paid-early-response-batch-20.md](../work/entropy-paid-early-response-batch-20.md):

- 519 LF / 23,504 bytes;
- SHA256 af0c39901bc15684b2a4c3fb1aac3f6cd8f3e720efa0a6d97a09fd96b8404428;
- Git blob 934932fc5455aa6f951dc22812f95426f55f35b1;
- mathematical author: **/root/linear_response**.

I read the entire frozen text, every EP1–EP29 formula, all unnumbered
arguments, Section 6's bounded-stop extension, and Section 7's source and
diagnostic disclosures. A combined tool display clipped the ending;
a separate continuous LF430–519 read supplied the entire missing tail.
A fresh byte/hash check matched the frozen identity above.

The author supplied the concrete entropy argument before I requested
its full written form. I assigned the missing early-response question,
but did not form or repair the lower-martingale, exponential-moment,
entropy-transfer, fixed-K density or stopped-cost deductions.
This is one complete nonauthor review of EP, not another vote on PB,
SL, PT, CR, their primary sources, or the finite posterior counterexample.
No target file was changed during this review.

## 2. EP1–EP9: exact two-law experiment and telescope

All quantities retain the original nonnegative source on the original
vertices. Deleting K retains vertices and weights. Thus GKS comparison
gives 0<=F_K<=F and V_K<=V; it does not replace the lower starting
variance by V. The bound b counts incident nonloop couplings only.
Loops have constant Ising weight and remain harmless in the FK law.

For fixed K and a fixed independent selection seed, the same rule
takes its next edge label from its prior actual labels and bits.
Consequently both prefix laws have exactly the same feasible transcripts.
Before exhaustion their conditional probabilities lie in [t_e,p_e],
where t_e=p_e/(2-p_e). Halted stages are padded deterministically.
There is no additional factor from labels or an unseen future decision.

A_j^- is a function formed with the lower conditional law, even when
its argument is sampled from the upper outside law. At an actual
prefix its lower averaging identity is
A_j^-=r_j U_{j,1}+(1-r_j)U_{j,0}.
Averaging the next value with s_j instead gives exactly
(s_j-r_j)(U_{j,1}-U_{j,0}).
FK comparison gives both factors nonnegative for the nonnegative source.
Hence the conditional drift and the sum telescoped in EP8 are correct:
the terminal expectation is under P_m and the initial value is V_K.

This checks the complete response being estimated. It is neither a
pathwise increasing increment claim nor a replacement of the initial
law by a source-biased or response-weighted FK law.

## 3. EP10–EP13: the auxiliary experiment really is lower

In the lower experiment the joint law is mu^K times independent
uniforms. Conditional on lower spins the outside FK bit has parameter
p_e on equal spins and is zero on unequal spins, exactly as required
by the Edwards–Sokal joint law. Its FK marginal is therefore phi^K.

Putting every uniform in the auxiliary information field from the
start does not give spin information: this family is independent of
the complete lower spin configuration. Given this family and a
particular feasible enhanced branch, the queried labels and bits are
determined by the finitely many revealed spins. Induction through the
adaptive decisions shows that its remaining spin law is just the
lower Ising law with those actual spins pinned. Closed edges also
cause their endpoints to be read. Cached endpoints give no new pin.

I checked the adopted mixed-sign covariance input against the already
fully read SL proof and its complete review. In addition I read the
external DSS statement and its corollary deductions afresh, as scoped
below. Conditioning actual mixed signs induces signed fields; the
theorem bounds each remaining covariance by its zero-field value.
Summing with nonnegative source weights gives Var(X|H)<=V_K and
Cov(X,sigma_z|H)<=F_K(z). Pinned terms have zero conditional covariance.
The single-site DLR mean has magnitude at most tanh b, so its conditional
variance is at least sech²b=s. Deletion cannot increase b.

A binary variable spans its centered one-dimensional L² space.
Therefore the coefficient in EP13 is precisely covariance divided by
conditional variance. Its interval length is 2c_z, with
0<=c_z<=F_K(z)/s. There is no claim of matrix Loewner domination for
arbitrary signed source weights and no use of positive-field GHS to
handle mixed pins.

## 4. EP14–EP16: deterministic sub-Gaussian proxy and its projection

For a centered interval variable of length 2c, the tilted variance is
at most c². Integrating the second derivative of its log moment
generating function from zero proves the stated conditional
Hoeffding bound for every real lambda. It does not use a numerical
fit or a normal approximation.

Each actual edge queries at most two fresh spins, with their labels
known before their values are read. The conditional inequalities
therefore iterate at at most 2m spin substages. The initial mean is
zero by zero-field symmetry and uniform independence. Bounding each
squared coefficient by F_*²/s² gives exactly
v_m=2m F_*²/s², with log mgf at most lambda² v_m/2.
This is a deterministic bound. The proof does not exchange an
exponential moment of a random budget for the exponential of its mean.

The lower Edwards–Sokal identity gives A_m^-=E_lower[X²|F_m].
Conditional variance decomposition in H_m^- then gives
A_m^-<=V_K+E_lower[(M_m^-)²|F_m]=V_K+Y_m.
It is a lower-prefix function, valid at each feasible transcript.
This is the point at which the proof avoids the invalid C=1
cross-law posterior-norm comparison.

For 0<t<1/(2v_m), the auxiliary scalar Gaussian integral of
exp(sqrt(2t) Z M_m^-) is nonnegative, so Tonelli applies.
The calculated bound (1-2v_m t)^(-1/2) has the correct factor two.
Conditional Jensen yields the same exponential bound for Y_m
under Q_m, not under the upper prefix law.

## 5. EP17–EP20: change measure and keep the entropy

All feasible finite transcripts have positive probability under both
laws. Jensen applied to exp(tY_m)/Lambda_m under P_m yields
t E_P Y_m-H(P_m|Q_m)<=log E_Q exp(tY_m).
No posterior under one spin law is evaluated as though it were a
posterior under the other; the entire change of prefix law is paid.

Combining this inequality with the exact telescope gives the
infimum expression in EP18. At t=1/(4v_m), the logarithmic term is
(1/2)log2=c_0, and the coefficient is 4v_m=8mF_*²/s².
The announced EP3 constant is therefore correct.

When m=0 the deterministic empty record and response both vanish;
the proof does not divide by v_0. When H=0, P_m=Q_m and the original
telescope separately gives zero response. The displayed positive
c_0 bound is explicitly not claimed sharp at this endpoint.

The likelihood product EP19 includes all actual upper and lower
conditional bit factors. Taking its upper expectation proves the
Bernoulli chain rule EP4. For an open bit s_j/r_j<=2-p_e<=2;
for a closed bit (1-s_j)/(1-r_j)<=1. The conditional KL is thus at
most s_j log(s_j/r_j)<=log2. Its nonnegativity gives EP20.

For a nonloop query J_e<=b, so the closed ratio is at least
1-p_e=e^(-2J_e)>=e^(-2b), and the open ratio is at least one.
For loops r_j=s_j=p_e, with ratio identically one even if their
coupling is not counted in b. This justifies the two-sided bound
on log Lambda_m in the infinite-prefix discussion.
The optional Bernoulli chi-square upper bound follows directly by
log u<=u-1 and retains its actual denominator and upper average.

## 6. EP21: restored finite couplings and the actual density

For fixed K, divide the restored spin factors by cosh J_e.
Under the lower FK coloring, the conditional expectation of a spin
monomial is zero or one according to the parity of its marks in
each cluster. Expanding the finite product therefore gives a constant
one plus nonnegative terms. This proves
1<=D_K<=product_{e in K}(1+t_e).

Multiplication by these factors changes the spin law from the
K-deleted model to the original model. The outside edge conditional
kernel given the spins has not changed. Marginalizing that joint law
proves dpsi/dphi^K=D_K/E D_K. This is the marginal density of the
unobserved K-edge experiment, not a density for observed K bits.

Its conditional expectation under the lower prefix law is Lambda_m.
Since E D_K>=1, log Lambda_m<=sum_K log(1+t_e), and taking its upper
expectation proves the claimed fixed-K entropy bound. Loops merely
supply canceling constant factors; the displayed bound may overcharge
them but remains valid. No expectation of this K-dependent bound
is used without its cost. The result alone does not bound the entropy
of the original random-history experiment uniformly.

## 7. EP22–EP27: original average and every real scale

The ordered pair/history prior has denominator V and includes its
true conditional history law. Diagonal pairs use their empty history;
zero-weight pairs require no artificial conditional probability.
The original independent seed law is retained. Every zero query and
the actual upper prefix factor remain in the response average.

For each fixed history and seed the prefix argument above applies.
The initial joint marginal is the same nu times rho under both
experiments; consequently the joint prefix KL is precisely the
average conditional KL. Tonelli and H_m<=m log2 justify this
average without a moment of |K_H|. Since v_m is deterministic and
common to histories, averaging EP3 gives EP24 with its displayed
entropy average; there is no multiplication of separate random means.

The PB quadratic bound and nonnegativity of the completed response
give the other two terms in the minimum. Fairness is used only to
identify the completed response R_K; a finite early segment needs
no fairness assumption. The retained response weights are explicitly
nu(dh) rho(dtheta) psi_h(pi_j|theta) q_j(pi_j).

For the genuine infinite model, the proof first fixes a summable
source, finite K, finite pins/prefix and seed. Conditional free-box
limits have positive pin probabilities by finite energy. Deterministic
source tails and |X|<=sum w control all quadratic quantities.
At fixed m the spin proof reads at most 2m actual sites, so the same
finite martingale calculation applies directly on the constructed
infinite lower experiment. Log-likelihood bounds preserve the KL
identities. Fixed-K density constants are never averaged away.

The Gaussian normalization is exactly PB's g_N=exp(-|x|²/N²),
w_N=g_N/A_N, V_N=1, Gamma_N=sum g_N G_c.
The fully read PB proof gives F_*=Gamma_N/A_N and
n_eff=A_N²/Gamma_N²>=cN³/Gamma_N>=c'N at every real N>=4.
No reverse comparison, spatial power law or exponent is introduced.
Substitution gives EP5 and the sufficient criterion EP27.

A bounded averaged entropy would permit m=o(n_eff), in particular
m=o(N); this remains an additional hypothesis. The automatic entropy
bound only supplies a quadratic-scale criterion. A separate positive
outside amplitude is needed for the late-response consequence, and
fragmentation is not silently converted into outside response.

## 8. EP28–EP29: bounded stops and an actual deterministic cap

The stopping rule is the same function of the actual FK record under
both laws, with tau<=m. In the enhanced spin record, stopping after
the chosen edge is a bounded spin-substage stopping rule. Fresh
endpoint costs are predictable before exposing those spins.
The exponential supermartingale with compensator
lambda² sum_{T_tau}F_K(z)²/(2s²) therefore has expectation at most one.

The hypothesis is a deterministic bound a on that sum for every
compatible stopped prefix. It gives an mgf proxy a/s².
Defining Y_tau using the lower stopped conditional mean and applying
the same conditional variance, Gaussian integral and Jensen steps
proves the stopped prefix exponential bound.

The stopped likelihood product ends exactly at j<tau. Boundedness
allows the entropy chain rule and the telescope with the predictable
indicators 1_{j<tau}. The same parameter choice now gives
4a(H(P_tau|Q_tau)+c_0)/s², which is EP29.

Refusing a proposed edge before it would violate the cap is a valid
way to ensure the hypothesis. The cost of the proposed fresh
endpoints is known before reading the bit. An expected cap is not
substituted for this deterministic one. History-dependent caps keep
their products with their own entropies inside the average.
No source-mass, spatial-diameter or positive-history-mass assertion
follows from this response-square cap.

## 9. Sources and exact personal read scope

The complete PB 746-LF main and its complete 477-LF review, the
complete SL 707-LF main and its complete 532-LF review, the final
235-LF handoff, and the 131-LF finite counterexample review were read
by this reviewer during the current continuation. Their frozen
identities are the ones bound in B18/B19 and quoted by EP.
The complete PT source was already read in the prior PT/RT work;
no new complete MH or HC/native-momentum ancestor audit is claimed
in this EP review. The Gaussian proof is used through fully read PB.

The additional primary check is
[Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243).
The retrieved header states 28 March 2022. I read the model and
boundary-field interpretation, Theorem 1.1, Corollary 1.3, Remark 1.4,
and both Section 3 deductions of Corollary 1.3 in extracted PDF text.
The complete induction remains cited theorem input. I did not inspect
screenshots, adopt high-temperature mixing at criticality, or infer
monotonicity along arbitrary signed-field rays.

The author's OSSS lookup is accurately disclosed as route selection.
I did not newly read that paper; no OSSS theorem enters this proof.
The entropy and Gaussian steps are explicitly proved elementary
arguments, not assertions inferred from source titles.

## 10. Diagnostics, execution and final boundary

I read the whole 54-LF diagnostic script and 18-LF JSON disclosure
and checked their identities, but did not execute the program.
The author records two executions of the same seeded 500-model
finite experiment, with a display correction for roundoff ratios.
This is one diagnostic program, two runs, not 1,000 independent
models and not a proof of an adaptive or graph-uniform assertion.
No output is used in EP1–EP29.

Reviewer mathematical programs, simulations, symbolic checks, old
checker reruns and formal prover executions: **zero**.
Only analytic checking, read-only text/primary retrieval and
uv-run metadata identity calculations were used.
There were no reviewer repairs to the proof and no remote writes
as part of the review itself.

The original fixed-power, full-real-mesh, non-Gaussian, full-OS and
Möbius/SCT conjunction is still OPEN. EP isolates a genuine entropy
cost; it does not prove that the actual random history pays it or
supply a counterexample to a universal linear early-response bound.

**Final verdict: complete PASS for the exact 519-LF EP manuscript
identified in Section 1; zero mandatory changes, one new EP review.**
