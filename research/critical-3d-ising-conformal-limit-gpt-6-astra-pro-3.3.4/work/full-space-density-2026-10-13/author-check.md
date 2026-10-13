# Author check and rejected extension

Ising 3.3.4, FSD-v1, 2026-10-13. Checker and proof author: the same current Lacia session. **This is not a nonauthor review. Independent review count: zero.** Source reviews retain their own historical status and do not review FSD.

## Contract check

The main uses the original P60/AGO/RADM attachment density, not a newly normalized law. In particular, the single-allocation identity `h_k a_k <= xi` is different from the squared-allocation cost `kappa_f`. The proof uses the former and never sets the latter to a constant.

The bound for the total ordinary query count is QH20 in the unweighted generating-pair/current law. It is not QH16's extinction-weighted selected-prefix statement. Both the original weights and susceptibility agree with the current unit: QH's `Theta_R` is `lambda_R`. The extra target pair is independent and absent from the ordinary nominal rule. This match is essential both for the lifetime premise and for the compact-radius extension.

The compact-radius extension has been checked directly: `w_R <= w_R0`, `V_R >= 1`, and the same conditional current kernel give a density bound `V_R0/V_R` for the generating marginal. There is only one prior in that comparison because the target pair is first integrated out. The extension does not compare a target-dependent final observable between radii.

## Quadratic calculation

For a finite horizon and bounded initial likelihood, weighted Cauchy yields one factor `Z_0` and two allocation factors. The hit fraction remains present. The permitted coarse score is exactly `1_{xi<=s} 1_{k<n} Z_0 a_k`. Coarse projection removes one allocation together with its physical hit normalization; the remaining `h_k a_k` is at most `xi` on the restored sample. The result is `E U_{s,n}^2 <= s^2 E min(tau,n)`, not a conditional root-moment assertion.

The current supported heavy-answer probability, true second current, queried magnitudes and original scalar mask are already in the restored P60 density. No additional factor of them is inserted or canceled. Unsupported and zero-normalizer branches are zero before division. A future mask is discarded before the coarse projection; the initial indicator and deterministic index cutoff are measurable there.

The late part uses `k>=n`, which is known before the answer. Only after projection is its sum bounded by `xi 1_{tau>n}`. With zero-based queries, `tau=n` has no late term, so the strict inequality in the lifetime event is correct.

## Tail calculation

The elementary inequality `(u+v) 1_{u+v>B} <= 2v+2u^2/B` was checked in the two cases `u<=B/2` and `u>B/2`. It does not require independence. For `B>=s`, `n=ceil(B/s)` gives `B/s<=n<=2B/s`, and the constants in FSD8 follow. For `B<s`, the mass-three bound is sufficient; no zero query horizon or division by zero is used.

For the H-family optimization, let `L=log(ev)`, `s=v^(1/5)L^(2/5)`, `v>=1`. The inequalities `1<=s<=v` and `log(es)<=L` follow from `1+log v<=v` and `log(1+log v)<=log v`. Both error terms have the common order `v^(-1/5)L^(3/5)`. The physical cap is not being changed: `s` and `n` are analytical cuts of the existing density.

The moment integral is `E j^q = (q-1) int_0^infty B^(q-2) E[j 1_{j>B}] dB`. Its high part has exponent `q-11/5`; convergence requires `q<6/5`. At `q=6/5` the integral behaves as `int v^(-1) (log v)^(3/5) dv` and diverges. No strong endpoint can be read off from FSD10.

## Alternate route for the strong moment

The author separately stopped RAD13–17 at the actual clock rather than at the final root-mass envelope. With no spatial envelope and `F^q<=1`, that gives `E j^q <= E[xi^q tau^(q-1)]` for `1<q<=2`. Choosing `a>q/(3-2q)`, `a<2`, and `r=(q-1)/(1-q/a)<1/2` reproduces the range `q<6/5` by ordinary Holder under the same P. For `q=7/6`, the explicit choices `a=15/8`, `r=15/34` give `28/45+17/45=1`.

This is a separate derivation by the same author of the strong-moment conclusion. It checks the exponent but is not another independent vote, and it does not supply the sharp logarithmic tail by itself. Root or pool moments from a separate record family have not been substituted.

## Completed event and lifetime check

The event split `E[j 1_A] <= B P(A)+E[j 1_{j>B}]` occurs after proving the actual completed-density tail. It is therefore legitimate for events depending on the entire future; such events are not passed through the coarse kernel.

For the full H-family event bound, `v=d^(-5/6) log(e/d)^(1/2)` balances the two terms for `0<d=lambda P(A)<=1`. The resulting function is not assumed monotone on all of `(0,1]`. In the future-lifetime application the proof uses the deterministic probability upper bound directly in the cutoff, and pays the remaining compact range using the mass bound.

At `tau>v lambda^3`, the unweighted probability is at most `C/(lambda sqrt(v))`. This cancels the susceptibility factor in the completed-event estimate, giving clipped exponent `1/6` and full same-H exponent `1/12` with logarithmic power `1/2`. Tail moments have strict endpoints. This does not give the natural `lambda`-scale full future, and does not identify selected-prefix and full-future laws.

## Terminal check and nonclosure

FSD15 uses an actual event transfer for `j_s` and the integral of `P(D>t)^(1/3)`. FSD16 uses conjugate exponents `7/6` and `7`, with `E D^7 <= C epsilon log(e/epsilon)^6`. Both are unnormalized in actual selected mass. At zero mean the clearing variable is zero almost surely before any logarithm is evaluated.

The susceptibility factor remains. The previously established same-H `lambda q_*>=k_H` and `q_*<=8 delta` imply `lambda delta>=k_H/8`. Accordingly, neither displayed sufficient vanishing condition closes the original terminal-clearing problem at mean `delta`. This observation is not a lower bound on the actual clearing error. The new result is a full-space density interface and a larger-scale future bound, not positive macroresponse or a solution of the original problem.

## Abstract endpoint check

In both examples each finite truncation has a genuine probability measure, a finite cap, `sum h=xi`, `h a=xi`, and exact conditional projection `E[a t|initial record]=1`. The hidden Bernoulli variable is not in any permitted coarse field. Empty records contain no divided expression.

For the initially clipped example, `E j^(3/2)=M` is an exact sum. For the joint example, `sum_{m>=1} m4^(-m)=4/9` and `sum_{m>=1} m2^(-m)=2`, so the declared probabilities fit into one and `E xi<=3/2`. The lifetime values increase geometrically, their tail is `O(t^(-1/2))`, and the initial weighted likelihood tail is `O(log(es)/s)`. At `B_m=j_m/2`, the lower tail is of order `m2^(-m)`, equal in order to `B_m^(-1/5)log(eB_m)^(3/5)`. The `6/5` moment is bounded below by `(1/4)sum m^(3/5)`.

These examples satisfy only the contracted input inequalities. They do not construct the physical four-mark Ising law, a critical current geometry or a same-H Ising counterexample. Stronger Ising-specific estimates remain possible.

## Rejected shortcut

Directly projecting `j_F 1_{tau>n}` or `j_F 1_{j_F>B}` is invalid because these are completed future events. Directly assuming `E tau<infinity` is also invalid. Replacing `tau` by unweighted complete-component size needlessly restores the old infinite-moment obstruction. The successful argument keeps a deterministic pre-answer index cut until after the physical projection, and only then uses the ordinary lifetime.

No mathematical program, simulation, numerical parameter scan, symbolic algebra or received helper was executed. File generation, hashing and patch validation are metadata/text operations. This record does not invent an independent reviewer or certify remote publication.
