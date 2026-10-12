# Independent review of the actual FK prefix variance gate

**Unit:** Ising 3.3.10. **Batch:** 16, 2026-10-12 UTC.  
**Reviewer:** Lacia / `/root/survey_recent`.  
**Verdict:** **PASS** for PB1--PB20 and the complete frozen manuscript,
within its expressly stated original-model and fixed-source scope.
No mathematical correction or unresolved textual qualification is requested.

## 1. Reviewed identity and independence

The reviewed file is [prefix-budget-response.md](../work/prefix-budget-response.md),
all **457 lines / 17,471 bytes**, including its source/contribution section:

* Git blob: `700c4d5b135412819908e56dc13c9d55cf977700`.
* SHA-256: `b8dc1b266c931c2a9c04c93ebf17f3e378283a29ee9e82426da3aa234edd0a73`.
* Source baseline: `caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c`.

Both identities and the byte/line counts were independently checked before
the full frozen read. This reviewer did not derive, suggest, or edit the PB
argument. `/root` and `/root/current_route` are its substantive contributors.
The reviewer's separate plane-pair manuscript has different mathematics and
does not constitute a contribution to PB. Receiving an author outline before
the frozen read was treated as orientation, not evidence of correctness.
No manuscript was edited during this review.

The review below checks the argument, its original laws, its limiting order,
and its use of earlier results. It does not certify a positive macroscopic
response or the original conformal-limit problem.

## 2. Exact source coverage

The following files were read at the stated baseline. The local MH and M
identities were independently computed; HV, SP and HC were fetched at the
exact baseline through the GitHub plugin and their returned Git identities
were retained. A combined fetch initially produced a clipped display; every
operative range below was subsequently displayed separately and read.

| Input | Exact Git blob | Actual reading and use |
|---|---|---|
| [MH](../work/macroscopic-history-loss.md) | `b6c3f672efa74661a22e5d0118b1b03fe135aea2` | Lines 1--840, including the complete mathematical Sections 0--9. The source table was orientation; no new full audit of its remaining source/review appendices is claimed. Checked MH4--MH23 for laws, quotient graphs, drift and infinite completion, and MH24--MH28 for history averages and mass certificates. |
| [M](../work/moment-transfer.md) | `7bb8d3ce97680dc8e090ef863e077c9bf85d811e` | All 250 lines. Operative input is Sections 3--4, the finite-current proof M10--M15 and fixed-mesh absolute source summability. M0 is not imported into PB. |
| [HV](../work/history-variance-loss.md) | `51bce2bea74aff7f97f0d4ef39ef51636bcf4d54` | Lines 1--335 and 459--546, including complete Sections 1--3 and 5. Checked the original independent experiment, HV7/HV9, the restoration formula and its fixed-mesh infinite passage. The full biased-completion Section 4 was not needed or newly audited. |
| [SP](../work/source-pair-response.md) | `eb56daf5ed8006712e83bbf71421c4c724e27535` | Lines 1--515, including complete Sections 0--5. Checked the finite first-pair partition cancellation, its fixed-source infinite passage, SP9, the separate repeated-label argument SP11, and the source summation through SP21. The later small-query obstruction is not an input. |
| [HC](../work/source-completion-response.md) | `de235532c1b5d48235e7fd14d65fe9a983cb76ff` | Lines 1--462, complete Sections 0--5. Checked the finite FK/parity couplings, boundary comparison, bounded source toggle, finite-cluster implication, finite almost-sure complete query count, and normalized terminal law. Differentiated history tails are not an input. |

The primary analytic theorem HC11, zero spontaneous magnetization at the
original three-dimensional NN critical point, is retained as the precisely
stated prior input of HC. This review does not claim a new complete read or
reproof of the Aizenman--Duminil-Copin--Sidoravicius primary paper. The finite
couplings and consequences used here were checked in the above source
bodies; their previous PASS labels were not substituted for these checks.
The proof requires no theorem from another research unit.

## 3. The two prefix laws and the upper comparison

PB2 uses two different conditional expectations on the same realized outside
prefix: the fresh deleted law for `m_n`, and the original full FK law for
`Z_n`. This distinction is essential and is maintained throughout.

For a fixed finite prefix, observed closed FK edges remove their couplings;
observed open edges identify their endpoints. In the Edwards--Sokal joint
weight, conditioning an edge to be closed makes its two possible spin
weights equal, while conditioning it open enforces equal endpoint spins.
Thus the stated quotient construction really is a zero-field Ising graph.
It adds the original nonnegative weights within each identified class and
retains every other edge copy. A spin loop is constant and its FK bit has
no effect on cluster mass. No external field or parity-conditioned spin
posterior is introduced.

The upper quotient retains K and the lower quotient deletes K. With their
common observed identifications, FK monotonicity gives

\[
0\le m_n\le Z_n.
\]

This proves PB3; it does not compare either quantity with V statewise.
The original upper law also gives `Z_0=V` and the closed martingale
`Z_n=E[S^+|F_n]`. Evaluating the lower conditional expectation under the
upper outside law gives precisely MH12:

\[
E_\psi[\Delta m_j\mid\mathscr F_{j-1}]
=\frac{G_j^+-G_j^-}{1+G_j^-}\,d_j.
\]

The denominator follows from the actual edge-opening probabilities
`p(1+G_j^\pm)/2`. Its sign, the sign of `d_j`, and the original upper
prefix probability all survive. PB4 is therefore an actual submartingale
compensator, not a positivity claim for each realized increment.

Nonnegative source weights are used substantively in this comparison and
in the mass certificates. PB does not assert the same theorem for an
arbitrary signed source replacing the controlling source X. Its separate
pointwise-dominated probe conclusion is legitimate, as checked below.

## 4. Mass moments and compensator moments

Conditional independent FK cluster coloring gives
`E[X^2|omega]=S^+`. Jensen first gives
`E(S^+)^p <= E X^(2p)`. M's finite-current proof then bounds the latter
by `(2p-1)!! V^p`, including repeated labels. Every pairing after expanding
nonnegative source weights has precisely the factor `V^p`. This proves
PB5 without M0, a critical exponent, or Gaussianity of X.

The two generating functions in PB6 have the correct coefficients:

\[
\sum_{p\ge0}\frac{(2p-1)!!}{p!}\lambda^p
=(1-2\lambda)^{-1/2},\qquad
\sum_{p\ge0}\frac{(2p+1)!!}{p!}\lambda^p
=(1-2\lambda)^{-3/2}.
\]

Monotone convergence for the nonnegative series is sufficient for every
`0 <= lambda < 1/2`; no unexplained analytic interchange is present.

For PB7, the slightly delicate predictable index is correct:
`A_j=a_1+...+a_j` is already `F_(j-1)`-measurable. Thus it can multiply
`Delta m_j` when the conditional drift is substituted in expectation.
Discrete summation by parts gives exactly

\[
\sum_{j\le N}\mathfrak A_j^{p-1}\Delta m_j
=\mathfrak A_N^{p-1}m_N
-\mathfrak A_1^{p-1}m_0
-\sum_{j<N}m_j(\mathfrak A_{j+1}^{p-1}-\mathfrak A_j^{p-1}).
\]

All subtracted terms are nonnegative. The subsequent Holder estimate and
`m_N <= Z_N`, followed by conditional Jensen, prove

\[
\|\mathfrak A_N\|_p\le p\|S^+\|_p.
\]

At a fixed finite graph or fixed summable-source mesh every finite-N term
is integrable before applying this inequality. Monotone convergence in N
then proves PB7 and `E A_infinity^2 <= 12 V^2`. In particular `A_infinity`
is finite almost surely. The compensated martingale is uniformly bounded
in any fixed Lp with p>1, so the asserted uniform integrability follows.
The argument does not use a deterministic bound on the number of outside
observations or a mean query-count bound.

## 5. Stopping convention and the full discarded response

PB9 retains the query that first crosses the variance level. This is the
correct convention for its claimed predictable gate:

\[
\{j\le\tau_B\}
=\{Z_k\le BV\text{ for all }0\le k\le j-1\}
\in\mathscr F_{j-1}.
\]

Since B>=1 and `Z_0=V`, the initial prefix is retained. Every retained
summand uses the pre-query prefix and has
`d_j <= m_(j-1) <= Z_(j-1) <= BV`. The post-crossing value `Z_tau`
need not obey that bound, and the manuscript does not use it as if it did.
The lower graph with the current edge removed is a further downward
modification, so its variance obeys the same bound. Pairing applies on
each actual zero-field quotient. If another source has coefficient
absolute values at most c times the controlling weights, summing within
identified classes preserves that domination. Positive even spin moments
and M13--M15 give its stated `c^(2p)` moment factor.

The decisive discarded-response calculation is PB12. The uniformly
integrable compensated martingale may be stopped at `tau_B`, with its
terminal value on the infinite stopping event. On `{tau_B=infinity}` the
discarded response is exactly zero. On the finite crossing event, the
nonnegativity of `m_tau` and terminal domination give

\[
E(\mathfrak A_\infty-\mathfrak A_{\tau_B})
=E[(m_\infty-m_{\tau_B});\tau_B<\infty]
\le E[S^+;\tau_B<\infty].
\]

Here `m_infinity=S^-`, and the intermediate conditional terminal variable
is `Z_infinity=E[S^+|F_infinity]`; it is not falsely identified with `S^+`
as an outside-measurable variable. The final equality in PB12 is valid
because the crossing event is outside-measurable under the unchanged
original full FK law.

The stopped closed-martingale identity
`E[S^+|F_tau]=Z_tau` is valid with the same infinite-time convention.
Conditional Jensen for powers yields PB13. Conditional Jensen for the
convex nonnegative function `x exp(lambda x/V)` gives PB14; on a finite
crossing its conditional lower bound is `exp(lambda B) Z_tau`.
Taking `lambda=1/4` yields exactly `2 sqrt(2) exp(-B/4)`. The p=2 bound
is `3/B`, and `R_K <= V` gives the remaining bound one. Thus PB11 controls
the complete positive response discarded after the stop, with the claimed
uniform constants. Multiplying a small event probability by an unbounded
number of future observations is never used.

## 6. Infinite state and the actual history average

For fixed mesh, the summable source has total deterministic mass W<infinity,
so `S^+` and `S^-` are bounded by W squared. W need not be uniform in the
mesh. MH Section 6 justifies each fixed conditional graph from finite free
boxes: every fixed prefix has positive probability; cluster relations can
be localized with HC10--HC12; and the source tail has deterministic error
bounded by `2 W W_tail`. This also transports the finite pairing and
conditional-variance facts used by PB.

For each fixed finite K, MH7's outside density is bounded above and below
by positive finite K-dependent constants. MH23 can therefore transfer the
lower-law conditional-expectation limit to the original outside law.
It supplies `m_n -> S^-`; PB's Lp bound then supplies the stronger uniform
integrability needed for the compensator and stopping argument. The
K-dependent density constant is not averaged over histories or used as
the proposed uniform estimate. All infinite outside sums are completed
inside the specified state after these fixed-prefix facts have been
established. There is no exchange with a moving mesh limit.

HC17 and HC19 supply a proper countable terminal source history, including
every zero query. Its ordered-pair normalizer is exactly
`w_x w_y G(x,y)/V`, with the empty history for diagonal pairs. Sampling
that H and an independent original FK configuration leaves the distribution
of `S^+` unchanged conditional on H. The filtration may contain H from
time zero and use its prescribed outside-edge enumeration; it still has
`Z_0=V`. The constants proved for fixed K are uniform and consequently
give PB15 by conditional expectation and Tonelli. No moment of `|K_H|`
is needed. The gate changes which independent outside observations are
retained, while leaving the full history and both fresh conditional FK
laws as originally defined.

PB16 is a finite positive response-weighted measure with mass at most one;
it divides by V, whose positivity is a standing assumption, and never by
an unknown positive response. If `Z_(j-1)>BV`, crossing has already occurred,
so that set is contained in `{j>tau_B}`. Its claimed tail control follows.

## 7. Positive certificates and the Binder coefficient

The pointwise coefficient in PB17 is correct. MH18 contributes
`2t/(1+t)`, the MH12 denominator costs at most two, and the short queried
path gives `t^ell`. Their product is
`c_ell=t^(ell+1)/(1+t)`. The distinct-cluster product bound
`alpha_j >= s^2 V theta_(j,s)` uses the original variance in the threshold.
The two conditional experiments are the original upper outside law for
`chi` and the fresh further-deleted lower law for `alpha` or `theta`.
The gate is measurable from the preceding prefix, so it does not change
these conditional laws at a retained term.

Multiplying PB17 by the discarded-time indicator and summing gives exactly
PB18. The first certificate has units of V and the second is dimensionless;
the displayed factors respect this. Choosing B sufficiently large to make
r(B) smaller than a given positive margin proves PB19 in both directions.
The numerical choice `B >= 4 log(4 sqrt(2)/r_0)` indeed loses at most
`r_0 V/2`. These statements preserve a positive lower bound if one is
proved; they do not create one.

For PB20, SP9 proves `D_4 >= L_4` for distinct source labels; SP11 separately
proves the same inequality for all coincident-label patterns. Summing four
copies of the fixed nonnegative source therefore gives

\[
3V^2-\mu X^4
\ge 3V\,E_\nu[V-\mu^{K_H}X^2].
\]

There are three labelled pairings. Each leaves precisely one unnormalized
source-pair factor V and the same normalized history average, accounting
for the full factor `3V`. Dividing by `3V^2` and applying HV9 gives
`Binder >= (F+R)/V`; replacing R by its smaller retained value and then
using PB17 proves both inequalities in PB20. The separate diagonal-pair
empty history convention is included. SP's quantitative upper remainder
and its M0 assumption are not required for this one-sided argument.

## 8. Accepted conclusion and remaining problem

The manuscript establishes actual-model compensator moments and exponential
uniform truncation of the full positive exterior response to prefixes with
bounded pre-query variance for the unchanged controlling source. It also
preserves the existing source-mass certificates with explicit error.
These are stronger than the previous finite expectation budget and respect
the rare-wiring obstruction in MH30--MH33.

No positive lower limit for the response or either mass certificate is
proved. The gate gives no deterministic finite prefix count uniform in the
mesh, no unconditional M0 estimate, no arbitrary translated-source bound on
each quotient, and no control of the full signed physical stress. It does
not select a pure exponent, construct the full field, prove a nonzero Ward
amplitude, or prove full conformal covariance. The manuscript states these
limits accurately. The full original target remains open.

No numerical test was needed: the reviewed claims are exact conditional-law,
positive-moment, stopping, and source-summation arguments. There is no
outstanding request for an additional check or edit before committing this
mathematical freeze with its review record.

## 9. Final status-only identity acceptance

After author readback, the final PB file was independently compared with
the preserved 17,471-byte freeze whose Git blob is recorded in Section 1.
The complete diff changes only the single status sentence on line 6:
it links this accepted review and the central batch scope. Every other
byte, including the mathematical statements, proofs, scope and source
section, is unchanged. The final file has 457 lines / 17,752 bytes,
Git blob `7109aafb13a1a7cd09a6082941c5a92d40faa15c`, and SHA-256
`a5a70366be7ef2ec8ec5e2d0369b1801b1a8ee02294d43f4648278f55d180d08`.
The PASS above applies to this final identity. This is a narrow identity
check, not a claim of a second independent mathematical review.
