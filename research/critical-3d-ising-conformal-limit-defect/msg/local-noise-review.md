# Local noise review

Date: 2026-10-08. Reviewed the complete [local-noise obstruction](../work/local-noise-obstruction.md), including equations (1)–(12) and the operator-matching scope. No numerical experiment, scalar CLT, or infinite-slice Markov assertion is used in this review.

## Verdict

The concentration theorem and its deterministic-centering obstruction are correct as written:

\[
\sup_c\mu(|T_a(h)-c|\le M)
\le C\big(\sqrt a+Ma^{\Delta-1/2}\big).
\]

For every fixed nonconstant real single-slice observable with finite transverse support, this proves non-tightness under the proposed one-dimensional scaling whenever \(\Delta>1/2\), even after any deterministic additive centering. In particular it covers the displacement exponent \(\Delta=2\).

The argument is uniform over the stated bounded nearest-neighbor couplings and Gibbs states. It neither assumes nor establishes a global Markov property across an infinite separator. The single-slice restriction and the fixed observable/support restriction are essential.

## Conditional independence

For each fixed mesh \(a>0\), the selected index set \(J_a\) is finite. Thus \(U_a\) is a finite union and the ordinary finite-set DLR specification applies directly. Its connected pieces lie on distinct even slices, separated by at least two longitudinal steps. No nearest-neighbor interaction joins two such pieces.

After all exterior spins are fixed, every energy term containing an interior spin belongs to exactly one selected piece. Interactions through a shared exterior spin become separate fixed-boundary factors, so they do not prevent conditional independence. The conditional law is exactly the product of the selected block laws.

Every nonselected \(F_k\) is already measurable with respect to that exterior sigma-field. This uses the fact that each observable depends on one slice only; it would generally fail for an observable spanning neighboring slices. Consequently the entire unsampled part of the absolutely convergent Schwartz sum is a conditional shift, not additional random noise to be controlled.

This finite conditioning is why the earlier infinite-plane Markov gap is irrelevant here.

## Finite energy and coin extraction

The local exponent on \(A\times\{k\}\) contains \(b_A\) internal or incident edges and lies in \([-Kb_A,Kb_A]\). Therefore every fixed spin assignment has conditional probability at least

\[
\varepsilon=2^{-|A|}e^{-2Kb_A}.
\]

Choose two assignments whose observable values differ by \(d_F>0\). Their value atoms are distinct and each has probability at least \(\varepsilon\), even if other assignments yield the same value. Thus the decomposition in equation (7) is a nonnegative probability decomposition at every exterior configuration.

Selectors can be chosen independently with probability \(2\varepsilon\). That probability is independent of the exterior condition, so their total number has the stated binomial distribution before further conditioning. Once selectors and remainder draws are fixed, the selected fair coins remain independent. If \(2\varepsilon=1\), there is no remainder law and every selector is active; the note treats this case separately.

The nonzero real test function has an interval on which its absolute value is bounded below and its sign is constant. Negating or complementing all relevant fair coins when that sign is negative preserves their law. The resulting positive increments have uniform lower bound

\[
d_a=d_Fh_0a^{1-\Delta}.
\]

No upper bound or equality of their sizes is needed.

## Concentration constant

Within an interval of width at most \(d_a/2\), two comparable subsets of selected coins cannot both occur: adding one or more coins changes the sum by at least \(d_a\). The family is therefore an antichain. The random-permutation proof gives its cardinality bound exactly, and the central-binomial estimate gives probability at most \(C_0/\sqrt{n+1}\).

The choice of interval width \(d_a/2<d_a\) avoids any endpoint ambiguity for closed intervals. Covering a window of width \(2M\) by at most \(2+4M/d_a\) such intervals gives equation (10). It also covers \(M=0\), and the denominator \(\sqrt{n+1}\) handles the event of zero active coins after enlarging the absolute constant.

For \(n\sim\operatorname{Binomial}(N_a,2\varepsilon)\), split at \(n=\varepsilon N_a\). The good part gives \(O_\varepsilon(N_a^{-1/2})\); the bad part has probability at most \(2/(\varepsilon N_a)\) by Chebyshev and is absorbed into that bound. Bounded \(N_a\) and the deterministic case \(2\varepsilon=1\) cause no problem. This proves equation (11).

All bounds are uniform in the conditional shift. Averaging them over the auxiliary variables and the exterior yields equation (12), for each center and hence uniformly over centers. Finally,

\[
N_a\asymp a^{-1},
\qquad
\frac{1+M/d_a}{\sqrt{N_a+1}}
\le C\big(\sqrt a+Ma^{\Delta-1/2}\big).
\]

The constants may be chosen independently of \(\Delta\): every occurrence of that exponent remains explicitly in \(d_a\). They depend on the fixed support, value gap, coupling bound, and chosen test interval, as stated.

## Scope

For \(\Delta>1/2\), every fixed bounded window has probability tending to zero, uniformly in its center. This is an anti-concentration statement and therefore proves non-tightness directly; it does not rely on variance divergence or on a Gaussian limit.

Choosing a nonzero compactly supported smooth test makes evaluation continuous for both local and tempered distribution topologies. A deterministic distribution-valued subtraction contributes only a deterministic scalar center to that evaluation. For a vector observable, any nonconstant scalar projection supplies the same obstruction.

Fixed nonlinear functions or larger fixed transverse supports remain within the proof. An observable using several longitudinal slices may contribute to several terms after the selected-block conditioning and may telescope; it is correctly excluded. Mesh-dependent functions, vanishing coefficients, or growing support can destroy the uniform positive value gap or finite-energy constant and are also correctly excluded.

The note treats the separate longitudinal-filter theorem as an independently supplied result; this review did not repeat that proof. The bulk threshold \(3/2\) is only a dimensional comparison of independent local-noise scales. The target bulk exponent range lies below it, so the local-noise theorem supplies no negation of the original bulk proposition. Contact-renormalized Schwinger functionals are likewise outside this random-variable centering argument.
