# Author verification of SAD-v1

Ising 3.3.4, 2026-10-13. Proof author and checker: Lacia in the same single-agent continuation. **Independent review count: zero.** This record is an adversarial author check, not a second vote. The previous FSD candidate is preserved and is not an adopted premise.

## Probability and projection domain

The full original law is P^0(omega) pi(x,y); omega contains the generating marks, complete original currents and the same target-blind ordinary run. Conditional on omega the target pair still has exactly its original prior. This is why E[xi|omega]=r_ab, even when the actual selector and proper stop depend on the targets. It does not imply E[j|omega]<=r_ab.

SAD6 is used only with initial/coarse scores: allocation indicators, a_k times an initial factor, or deterministic query indices. The actual h, a, t and all source/answer/count factors remain until the unread-first projection. In particular the original future F is dropped before projection. The complete tau appears only afterwards. The root-count bound is not substituted for ordinary QH's actual tau tail.

The compact-radius extension requires the same ordinary policy across R. It uses one generating prior, w_R<=w_R0 and V_R>=1; the target prior has already been integrated out. The factor is V_R0/V_R, not its square. This step cannot compare target-dependent current events between radii.

## Pair likelihood and weighted Gaussian tail

The remaining source denominator is G_ab. Multiplying pi_ab by d_ab gives exactly mu_a mu_b. Wick's three-pairing upper bound gives pi r<=pi+2mu tensor mu. The marginals of both probability measures on the right are mu, so no independence of the coordinates of pi is required for the Gaussian tail.

The pointwise insertion from SPL13 gives, without omitting a lambda or R,

d <= C [lambda^2/R^3 (1+n/R)^3 + lambda^(3/2)/R^2 (n/R)(1+n/R)^(3/2)].

The first coefficient is bounded by a fixed multiple of the second because sqrt(lambda)/R<=C. Both polynomial factors are bounded by C(1+U)^3, U=(|a|+|b|)/R. This proves r<=CD(1+U)^3 including the diagonal and all small R.

The Gaussian-integrability calculation is in the finite measure pi r, not pi alone. For small b, the inequality exp(2b(A+B))<=0.5[exp(4bA)+exp(4bB)] uses its two marginals, rather than fictitious pair independence. Thus E_pi[r exp(c(r/D)^(2/3))]<=C has exactly one r factor. No assertion of an xi tail is hidden here.

For the bounded-score modulus set d=D E Z. Splitting r at s=D[c^-1 log(C0/d)]^(3/2) gives sp and a weighted r tail. The logarithm depends on d, not merely E Z; this is what avoids an extra log D in the allocation scale. The chosen function d log(e^2/d)^(3/2) is increasing on (0,1], so deterministic upper bounds for E Z are legal in that interval. Outside it the separate total-mass bound is used.

## Actual allocation and truncation

After permitted projection, the same-sample sum of losses over a>A is simultaneously <=xi and <=xi tau/A. This yields xi min(1,tau/A), now target-blind except for the single initial xi. Target averaging is legal at precisely this point. QH's original unweighted tail produces the scale Theta=lambda D^2, not lambda D and not the density scale Upsilon.

The allocation tail has exponent 1/2 and logarithmic power 3/2. Its fractional moment integral has exponent alpha-3/2 and is finite for alpha<1/2. Its first moment integral to infinity is not paid. At a finite A, integrating the tail gives sqrt(Theta A) log(e+A/Theta)^(3/2). Setting A=M Theta epsilon^-2 log(e/epsilon)^3 balances the removed first-power fee and the retained genuine square. Constants are uniform in both original bounded masks F and G.

The square-cost weight must be bounded. G=1 controls a deterministic unit weight on the retained set. G=F^2 is the actual quadratic weight of the retained F mask. These statements do not upper-bound a preassigned unbounded f merely because F^2<=f. The analytic threshold A is not the physical cap Lambda.

The relative-density statement keeps its xi denominator: the low-allocation contribution to j/xi is at most A. Its moment E[j^(1+alpha)/xi^alpha] is not E[j^(1+alpha)]. The source-affinity interpretation remains a finite-measure identity and does not prove a new proper-current law.

## Target-forgotten quadratic estimate

For finite U_n, the two Cauchy steps are distinct:

(E_target U_n)^2 <= (E_target xi) E_target(U_n^2/xi) = r E_target(U_n^2/xi),

U_n^2/xi <= sum_{k<nu wedge n} h_k a_k^2 t_k F_k^2.

Only now is F^2 dropped and the permitted score 1_{r<=s} r a_k inserted into the coarse projection. Restored single-allocation cancellation gives r xi min(tau,n). Exact target averaging then yields r^2 min(tau,n), and r<=s bounds this by s^2 min(tau,n). A factor r has neither disappeared nor been replaced by an independent copy.

The late sum uses the deterministic index k>=n. Its restored upper bound is xi 1_{tau>n}, so the target sum gives r 1_{tau>n}. The strict inequality is correct at tau=n. The initial r-tail of bar j is paid separately with the legal initial score, not by asserting bar j<=r.

The elementary split of bar j, the choice n=ceil(B/s), and the case B<s are valid just as scalar inequalities on P^0 after these inputs. With s=D[M log(ev)]^(3/2) and B=v lambda D^3, the surviving term is exactly v^-1/2 log(ev)^(9/4); the initial weighted r tail is O(v^-2). This checks the density scale Upsilon=lambda D^3 and the strict q<3/2 moment range.

## A deliberately simple countercheck of the information boundary

Conditional expectation generally loses the large density carried only by a forgotten variable. For a target event of probability p, j=p^-1 times its indicator has target-forgotten density bar j=1, whereas E j^q=p^(1-q). This is only an example about conditional expectation, not an Ising/current construction satisfying all source contracts. It rules out interpreting a norm for bar j as the same norm for the full j without further input.

For any target-blind appended kernel, marginal equality E[j Q]=E[bar j Q] is exact before or after normalization by the same positive mass. If targets are included in the observer's conditioning, that assertion is no longer the equality of its full observed law. SAD only uses the explicit pool sign/tanh statistic, which has no target coordinates in its formula. Its coefficient and error remain those of the original BSC hidden-density construction.

## Mixed cost, source overlap and nonclosure

At q=4/3, the projected-density norm is O(Upsilon^(1/4)). The conjugate exponent 4 matches the already paid unselected exp(Y/4) bound when the new exponent is Y/16. Finite-measure interpolation with h=1+log Upsilon retains the actual mass m<=3 and yields an exponential at scale h. It does not divide by an unknown selected mass. The mixed power is 2u+v, so the BSC error has h^5 and its scalar upper budget h^3. A positive scalar is still a separate estimate.

The coarse log(eR) corollary cannot be claimed first here: AFC15 at alpha=1/3,v=3/4 gives E j^(4/3)<=C K^(13/12)lambda^(1/3). Its norm is C K^(13/16)lambda^(1/4). Combined with SPL19 and BSC12, that already gives the same coarse logarithmic observation cost. The exact new target-forgotten norm and cap-independent allocation truncation have a smaller displayed intrinsic scale and a different proof; the attribution statement does not certify exhaustive priority.

The domain of the AFC overlap statement is its printed R>=R_0, sufficient for an all-real R-to-infinity conclusion; it is not silently extended to R=1. Bounded target-dependent restrictions can still be bounded by positivity. What target forgetting does not preserve is their full marginal identity or a target-informed posterior. CWE at a fixed small cap may be numerically stronger; no uniform dominance over its cap-dependent budget is claimed. These author-side wording clarifications were completed before the final candidate freeze.

No estimate here removes all susceptibility losses from the actual terminal-clearing integral, proves a positive original remaining fee or response, or completes the fixed-power/unique-full-mesh/non-Gaussian/OS/Mobius conjunction. The original square cost remains unbounded by the tail integral, and a retained-square upper bound cannot establish positivity.

All mathematics was checked analytically. Executed code handles new text, archive recovery, hashes, line/tag/link checks and patch validation only. No simulation, formal proof assistant or independent mathematical checker was run. No remote mutation and no independent review is claimed.
