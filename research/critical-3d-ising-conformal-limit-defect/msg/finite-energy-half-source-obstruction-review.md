# Review of the reflected-source entropy obstruction

Review date: 2026-10-08. **PASS.** The `tilted_slab_gluing` reviewer read the complete actual [source note](finite-energy-half-source-obstruction.md), equations (1)–(20), and independently reconstructed the finite probability model, finite-energy assertion, mixed-partition estimates, and entropy lower bound. No mathematical or editorial correction was needed. The construction is correctly scoped as an abstract reflected bounded-source model, not a cubic nearest-neighbor Ising counterexample.

## Actual source and conditional spin bounds

The active hidden states have strictly positive Bernoulli product weights with \(0<\varepsilon<1\); the extra star state and both observed component laws also have positive weight. Summing the active half-source exponential gives
\((1-\varepsilon+\varepsilon e^{a\theta})^N=A_\theta\), so (9) exactly reconstructs \(U_\theta\). The product of the two half-weights gives the baseline with conditionally independent hidden halves and exact exchange symmetry. Tilting by the fixed bounded sources therefore produces precisely the observed laws in (7).

Conditional on both hidden half-states, the observed law is proportional to \(q_0\), \(q_1\), or \(\sqrt{q_0q_1}\). A one-site conditional under the product-mixture \(q_1\) is a convex mixture of probabilities \(1/4\) and \(3/4\), so its odds lie in \([1/3,3]\). The geometric component has the square root of those odds and remains within the same interval. Source tilting only multiplies hidden-state weights. Thus all stated conditional observed-spin probabilities stay in \([1/4,3/4]\), including after partial conditioning. Each component is invariant under global observed spin reversal.

The hidden source bound \(aN\) is finite for each model but is not claimed uniform in \(k,d\), and the source makes no bounded local-field or nearest-neighbor claim for its hidden labels.

## Mixed covariance, Fisher, and outgoing Rényi bound

The affinity \(\kappa\) is strictly between zero and one because \(q_0\) and \(q_1\) are positive and distinct for the stated \(k\). Expanding \(Z\) gives exactly (10), with \(c=w(1-\kappa^2)>0\). Differentiating its logarithm gives
\(F_{st}=cA_s'A_t'/Z(s,t)^2\).
Using \(c\le w\) and \(Z(s,t)\ge A_sA_t\) proves the upper bound in (11).

For \(z\ge0\), \(z/(1+z)\le\log(1+z)\) and \(\varepsilon/(1+z)\le\varepsilon\). With \(N\varepsilon=1/k\), this yields \(f'\le a(f+1/k)\). The inequality \((u+1)e^{-u}\le1\), together with \(wa^2=1\), then proves \(0\le F_{st}\le1\) uniformly over the entire parameter square.

On the diagonal, \(F_{st}\) is the variance of \(\partial_\theta\log U_\theta\) in \(P_\theta\); its observed score is twice the centered version of that function. Thus the Fisher constant four is exact in normalization. The square-root density identity gives (13), and integrating the mixed derivative over the square yields \(-\log\mathcal A\le d^2/2\). Squaring the actual mixed density and dividing by either endpoint cancels the corresponding \(U\)-factor, giving exactly (14). Both outgoing order-two bounds in (3) follow.

## Entropy lower bound

For the fair product law, the event \(E\) requires a deviation of \(k/8\), so the two-tail bound is \(2e^{-k/32}\). Under either biased product law, the complement of \(E\) lies in a single tail of that same deviation size. This proves both parts of (15), including their constants.

At amplitude zero, the normalizer is at most four. Its event numerator includes the nonnegative term \(wq_1(E)\); since \(k\ge64\) makes \(q_1(E)\ge1/2\), (16) follows. At amplitude \(d\), \(e^{ad}=k^2\). Applying \(\log(1+x)\ge x-x^2/2\) to \(x=k^{-1}-k^{-3}\) gives \(f(d)\ge k-k^{-1}-1/2\ge k/2\), as stated.

The expanded event probability at \(d\) is bounded by \(2e^{-k/32}+e^{-k}+2e^{-k/2}\le5e^{-k/32}\), validating (18). Binary data processing gives \(D(P_0\Vert P_d)\ge P_0(E)\log(1/P_d(E))-\log2\). The logarithmic lower bound is positive for \(k\ge64\), so inserting the lower bound on \(P_0(E)\) is legitimate. Since \(w=d^2/(4\log^2k)\), (19) yields exactly (4).

At \(d=k^{-1/4}\), the lower bound diverges like a positive multiple of \(\sqrt k/\log^2k\), while the proposed \(d^2\log(k+1)\) scale tends to zero. Affinity still tends to one, and both outgoing mixed-state order-two divergences tend to zero. Finally, the exact Hellinger-midpoint identity gives (20), so the corresponding reverse mixed-state entropy also diverges.

## Scope verdict

All twenty equations and the simultaneous assertions pass. The example rules out deduction of the claimed endpoint entropy bound from the listed abstract joint inputs alone. It does not satisfy or refute the additional critically dominated spatial signed-covariance structure of the actual cubic model, and it does not claim that the physical endpoint entropy target is false. Only this independent review note was written; no canonical file, navigation file, numerical scan, or commit was changed.
