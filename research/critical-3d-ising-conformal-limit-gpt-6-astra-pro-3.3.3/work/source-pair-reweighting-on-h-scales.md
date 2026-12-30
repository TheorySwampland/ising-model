# Two-sided original-pair reweighting on the same H/SQ scales

Ising 3.3.3, 2026-10-08 UTC. Author: the current coordinating root. This is an author candidate for a complete nonauthor review. The forward whole-record use of the P25 density was also identified by foundation_audit during its original-law attachment attempt; that contribution is credited below. The reverse moment estimate and its applications here are root's derivation. No previously frozen manuscript is changed.

The theorem concerns the prescribed actual critical free Ising state, its full Gaussian source, and precisely the H-envelope scale families already admitted by peer 3.3.1 P25. It permits replacement of the original correlated endpoint prior by two independent original endpoint marginals, with quantitative bounds in both directions, provided the conditional current experiment is kept identical. It does not compare two different source-pairing kernels, turn a response-selected record into an original one, or prove an averaged capacity or non-Gaussian lower bound.

## 1. Exact original quantities and credited P25 input

On the full critical nearest-neighbor cubic lattice let
\[
w_R(a)=e^{-|a|_2^2/(2R^2)},\quad F_R=Gw_R,\quad
\lambda_R=F_R(0),\quad V_R=\sum_a w_R(a)F_R(a),
\quad R\ge1.
\tag{PR1}
\]
All quantities use the original covariance G. The source is never truncated or conditioned on an endpoint separation. Write
\[
\pi_R(a,b)=\frac{w_R(a)w_R(b)G(a-b)}{V_R},\qquad
\rho_R(a)=\frac{w_R(a)F_R(a)}{V_R},\qquad
\nu_R=\rho_R\otimes\rho_R.
\tag{PR2}
\]
Thus \(\pi_R\) is the original ordered physical source law, \(\rho_R\) its actual marginal, and \(\nu_R\) an explicitly auxiliary independent prior. Every ordered pair and every repeated physical label is retained. The original-lattice path GKS bound makes \(G(a-b)>0\); hence all these pair atoms are strictly positive.

Use a family \(\mathcal H\subset[1,\infty)\) satisfying P25's fixed envelope
\[
G(z)\le
\begin{cases}
A\lambda_RR^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
A\lambda_RR^{-3},&|z|_\infty>R,
\end{cases}
\qquad R\in\mathcal H,
\tag{PR-H}
\]
with one fixed A. P25 verifies this on its inherited H/SQ families and on this unit's already chosen CIC SQ list, each with the original normalizer. No new sequence is selected or intersected. No all-real uniform statement outside this antecedent is made.

P25 IM4, IM7, IM9 and IM13–21 provide
\[
\lambda_Rw_R(a)\le F_R(a)\le\lambda_R,\qquad
c\lambda_RR^3\le V_R\le C\lambda_RR^3,
\tag{PR3}
\]
\[
cR^{-3}e^{-|a|_2^2/R^2}\le\rho_R(a)
\le CR^{-3}e^{-|a|_2^2/(2R^2)},
\tag{PR4}
\]
\[
G(z)\ge c\lambda_RR^{-3}e^{-C|z|_1/R}
\quad(R\in\mathcal H),
\tag{PR5}
\]
and, for the exact density
\[
t_R(a,b)=\frac{F_R(a)F_R(b)}{V_RG(a-b)}
=\frac{d\nu_R}{d\pi_R}(a,b),
\quad
\sup_{R\in\mathcal H}E_{\pi_R}t_R^p<\infty
\quad(1\le p<\infty).
\tag{PR6}
\]
PR3–4 hold on every real \(R\ge1\); PR5–6 use PR-H. The axial transfer, Gaussian convolution and annulus proof of PR5 is credited to P25, not re-presented as a new result. Its lower envelope applies to the original lattice only, not to a random deleted graph.

The question here is the reverse density \(r_R=1/t_R=d\pi_R/d\nu_R\), together with the exact consequences of both densities for a complete conditional experiment.

## 2. A global lower envelope for the Gaussian row

P25's covariance lower bound also implies
\[
\boxed{\quad F_R(a)\ge c_1\lambda_Re^{-C_1|a|_1/R}
\quad(a\in\mathbb Z^3,\ R\in\mathcal H).\quad}
\tag{PR7}
\]
Indeed, keep only \(b\in Q_R=[-R,R]^3\cap\mathbb Z^3\) in \(F_R(a)=\sum_b w_R(b)G(a-b)\). On that set \(w_R(b)\ge e^{-3/2}\), \(|a-b|_1\le |a|_1+3R\), and \(|Q_R|\ge cR^3\) for \(R\ge1\). Substitution of PR5 proves PR7 with constants independent of a and R. Only this lower-bound sum has been restricted; the source and all definitions in PR1–2 remain full.

Combining PR-H, PR3 and PR7 gives the pointwise bound
\[
r_R(a,b)\le C
\exp\!\left(C\frac{|a|_1+|b|_1}{R}\right)
\left[1+\left(\frac{R}{1+|a-b|_\infty}\right)^{3/2}\right].
\tag{PR8}
\]
For \(|a-b|_\infty\le R\), use the first branch of PR-H; outside it, use the second branch and the term 1. The normalizing factor is \(V_R/(F_R(a)F_R(b))\le CR^3\lambda_R^{-1}\exp(C(|a|_1+|b|_1)/R)\). This accounts for every factor in PR8. The repeated-pair value is finite and is included by \(1+|a-b|_\infty\).

## 3. Reverse moments below the three-dimensional endpoint

**Theorem PR-A.** For every fixed \(1\le q<2\),
\[
\boxed{\qquad
\sup_{R\in\mathcal H} E_{\nu_R} r_R^q<\infty.
\qquad}
\tag{PR9}
\]
At the endpoint the same argument gives the upper estimate
\[
E_{\nu_R}r_R^2\le C[1+\log(2+R)].
\tag{PR10}
\]
The latter is an upper estimate from the available envelope. Neither actual divergence nor optimality of the range \(q<2\) is asserted.

**Proof.** The case \(q=1\) is the exact normalization \(E_\nu r=1\). For \(1<q\le2\), PR4 and PR8, with \((1+s)^q\le2^{q-1}(1+s^q)\), give
\[
E_{\nu_R}r_R^q\le C_qR^{-6}\!
\sum_{a,b}
e^{-(|a|_2^2+|b|_2^2)/(2R^2)
 +Cq(|a|_1+|b|_1)/R}
\left[1+\left(\frac R{1+|a-b|_\infty}\right)^{3q/2}\right].
\tag{PR11}
\]
Young's inequality absorbs the linear exponent separately in a and b:
\[
Cq\,|a|_1/R\le |a|_2^2/(4R^2)+3C^2q^2.
\]
The remaining Gaussian is \(e^{-(|a|_2^2+|b|_2^2)/(4R^2)}\), up to a constant depending on q. Put \(d=a-b\). The exact Euclidean identity
\[
|a|_2^2+|a-d|_2^2
=2|a-d/2|_2^2+|d|_2^2/2
\]
and the uniform shifted-lattice Gaussian bound
\(\sup_{v\in\mathbb R^3}\sum_a e^{-|a-v|_2^2/(2R^2)}\le CR^3\)
reduce PR11 to
\[
C_qR^{-3}\sum_{d\in\mathbb Z^3}
e^{-|d|_2^2/(8R^2)}
\left[1+\left(\frac R{1+|d|_\infty}\right)^\alpha\right],
\qquad \alpha=3q/2.
\tag{PR12}
\]
For completeness, the shifted Gaussian estimate follows coordinatewise by grouping integers with distance to the shift in \([k,k+1)\): each such group has at most two integers, and \(1+\sum_{k\ge0}e^{-k^2/(2R^2)}\le CR\). It therefore holds at every real \(R\ge1\), uniformly in the possible half-integer shift.

The term 1 in PR12 is bounded uniformly. For \(|d|_\infty>R\), the other factor is at most one, so the same Gaussian bound applies. Inside \(Q_R\), the shell \(|d|_\infty=k\) has at most \(C(k+1)^2\) sites. If \(\alpha<3\),
\[
R^{\alpha-3}\sum_{k=0}^{\lfloor R\rfloor}
(k+1)^{2-\alpha}\le C_\alpha.
\tag{PR13}
\]
This includes the diagonal shell \(k=0\). If \(\alpha=3\), the same expression is bounded by \(C[1+\log(2+R)]\). These prove PR9–10. All sums are nonnegative, so rearrangement is legitimate before proving finiteness. \(\square\)

In particular both directions of the initial relative entropy are uniformly bounded on \(\mathcal H\). For example, for any fixed \(q\in(1,2)\), Jensen under \(\pi_R\) gives
\[
D(\pi_R\Vert\nu_R)
\le\frac1{q-1}\log E_{\nu_R}r_R^q;
\tag{PR14}
\]
the reverse entropy follows from the already proved PR6 in the same way. This is information about the endpoint priors. It is not information about a later response-biased completion.

## 4. Exact lifting while the conditional experiment is unchanged

Let \(K_R(a,b;d\omega)\) be any probability kernel for a complete experiment given the physical ordered pair. It may contain the original sourced current, independent vacuum currents, additional sampling coins, a fixed admissible query rule and all of its revealed history. Its conditional law for each fixed \((a,b)\) must be the same in the two experiments. Define the marked joint laws
\[
\mathbb P_R(d a,d b,d\omega)=\pi_R(a,b)K_R(a,b;d\omega),
\quad
\widetilde{\mathbb P}_R(d a,d b,d\omega)
=\nu_R(a,b)K_R(a,b;d\omega).
\tag{PR15}
\]
Because the mark space is countable and all atoms are positive, the exact densities on these **marked** complete records are
\[
\frac{d\widetilde{\mathbb P}_R}{d\mathbb P_R}
=t_R(a,b),\qquad
\frac{d\mathbb P_R}{d\widetilde{\mathbb P}_R}
=r_R(a,b).
\tag{PR16}
\]
This identity contains no estimate about the current kernel. It follows by integrating a nonnegative test against PR15.

Consequently, for every record event E, every fixed \(p>1\), and every fixed \(1<q<2\),
\[
\boxed{
\begin{aligned}
\widetilde{\mathbb P}_R(E)&\le C_p\,
\mathbb P_R(E)^{\,1-1/p},\\
\mathbb P_R(E)&\le C_q\,
\widetilde{\mathbb P}_R(E)^{\,1-1/q}.
\end{aligned}}
\tag{PR17}
\]
Hölder proves both bounds using PR6 and PR9. Unlike P25's response estimate on an initial event, E here may depend on the whole realized current record or on a later query history. The **change of measure itself** still depends only on the initial marks. No factor \(z_k\), killed-source response, or cumulative extinction density has been inserted.

If marks or other latent variables are forgotten, PR16 must be replaced by the appropriate conditional expectation of its density given the retained observation. Conditional Jensen contracts every used \(L^p\) or \(L^q\) norm, so PR17 and the same moment/entropy ceilings remain valid on every common measurable pushforward. The numerical density on a hidden-mark record is not claimed still to equal the unobserved function \(t_R(a,b)\).

For every fixed finite number m of source pairs, replace the priors by \(\pi_R^{\otimes m}\) and \(\nu_R^{\otimes m}\), and allow any **common** conditional kernel given all \(2m\) marks. The marked density is the product of the m corresponding factors. Independence under the prior factors its moment; therefore PR17 holds with constants depending on m as well as p or q. The conditional experiments themselves need not be independent once all marks are given. No claim uniform in a growing m is made.

The actual critical current kernels needed here already exist by the adopted fixed-source construction. At each fixed R their full Gaussian original mixtures are the ones restored in CP/PT/ZA. This proof operates directly on that constructed probability law: no source-uniform total-variation exhaustion, no infinite partition function, and no interchange of growing R with the fixed-source outer-volume limit is required.

## 5. Bounded original observables and the remaining pairing map

The same Hölder calculation gives, for every common measurable \(0\le U_R\le1\),
\[
\widetilde E_R U_R\le C_p(E_RU_R)^{\,1-1/p},
\qquad
E_R U_R\le C_q(\widetilde E_RU_R)^{\,1-1/q}.
\tag{PR18}
\]
Indeed \(U_R^{p/(p-1)}\le U_R\) and \(U_R^{q/(q-1)}\le U_R\). This applies to indicators, clipped original avoidance budgets and actual positive capacities normalized by the same original \(G,F_R,V_R\). It leaves those deterministic source-dependent quantities unchanged while changing the explicit sampling prior.

Along every sequence inside the stated \(\mathcal H\), the two expectations in PR18 vanish together. A uniformly positive lower bound for either expectation gives one for the other, with the displayed power and a changed fixed constant. Thus the two complete-record ensembles are mutually contiguous in this precise sense. This does not show that either expectation is positive in the first place, and it does not preserve a proposed linear \(O(\delta_R)\) rate.

For several pairs the auxiliary prior consists of \(2m\) independent \(\rho_R\) marks. Its distribution is invariant under re-pairing those marks. However the kernel of currents sourced at \((a,b),(c,d)\) differs from the kernel sourced at \((a,c),(b,d)\). PR15–18 compare each such kernel only to itself under two priors. They do not compare the two kernels to one another, identify their positive components, or bound multiplicities of a switching map. That missing comparison is exactly what the original augmented-to-native capacity or collision problem still requires.

Likewise, a source-response-selected record has an additional history-dependent density. Its whole-record moment or entropy is not controlled by PR6 or PR9 merely because the endpoint priors are now controlled. P25's initial-versus-late distinction and the existing fixed-total/cover obstructions remain in force.

## 6. Attribution and evidence boundary

The adopted upstream proof is P25 [initial-gaussian-source-response.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/initial-gaussian-source-response.md), Git blob dcce50b03e3d44554820b73cd6cbe53f2b8e82dd, with its [complete nonauthor review](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p25-source-localization.md), blob d3f1919d789ad76d3a226295dcee45b41470dcda. Both were read in full; the other two P25 proofs were also read in full for the contemporaneous intake. The precise inherited H/SQ scope and the published proof identities were checked. No new whole-paper audit of ADC or other primary ancestors is claimed.

PR6 and its all-finite-p bound belong to P25. Foundation_audit independently observed during the subsequent retained-avoidance attempt that the same initial density lifts to a common conditional current kernel and hence can control bounded complete-record events in the forward direction. That is an author-side input here. The new reverse estimate PR7–13 supplies the second direction; PR14–18 are its elementary joint-law consequences, with the stated credit for the forward observation. None is a claim of repository-wide or literature priority.

No mathematical numerical or symbolic test program has been run for this proof. Its evidence is the written analytic argument, exact identities and cited adopted inputs. Byte and source verification are separate identity operations. The manuscript is pending a complete nonauthor mathematical review; no review vote is supplied by its author or by the forward-lifting contributor.

The original fixed-power, all-real full field limit, all mixed Schwartz moments, non-Gaussian OS and complete Möbius covariance target remains open.
