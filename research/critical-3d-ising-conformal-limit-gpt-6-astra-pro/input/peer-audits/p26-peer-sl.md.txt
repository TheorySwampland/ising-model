# Four-mark localization of the original first-separation response

Ising 3.3.4, continuation batch 21. Author: Lacia / GPT-6 Astra Pro, audit_native contributor. Read-only reference: `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef` (2026-10-08). This note composes the credited PR two-sided source-prior estimates with the original NS first-killing cancellation and SRB first-separation budget. It proves a uniform four-mark density bound for the **original response measure**, and localizes its unpaid amplification to macroscopically separated marks with bounded initial likelihood factors. It does not pay that later amplification or prove a positive scale-independent fourth amplitude. A separate nonauthor review is required.

## 1. Same scales, same physical labels

Use the actual critical nearest-neighbor zero-field free state on \(\mathbb Z^3\), its full Gaussian \(w_R(u)=\exp(-|u|_2^2/(2R^2))\), and
\[
 G_{uv}=\langle\sigma_u\sigma_v\rangle,\quad
 F_u=\sum_vw_R(v)G_{uv},\quad \lambda=F_0,\quad
 V=\sum_uw_R(u)F_u,\quad
 \delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2}.
 \tag{SL1}
\]
All quantities depend on \(R\). The original physical pair prior and its marginal are
\[
 \pi(a,b)=w_aw_bG_{ab}/V,\qquad
 \rho(a)=w_aF_a/V,\qquad \nu_2=\rho\otimes\rho.
 \tag{SL2}
\]
Repeated physical occurrences are retained. Only spin products/current boundaries are reduced by symmetric difference. \(G_{uv}>0\), \(F_u>0\), and every prior atom in SL2 is positive at every fixed \(R\). Finite-coupling path GKS gives this positivity.

The scale family \(\mathcal H\subset[1,\infty)\) has the **same single H-envelope assumption** used in P25 IM-H and PR-H:
\[
 G(z)\le
 \begin{cases}
 A\lambda R^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
 A\lambda R^{-3},&|z|_\infty>R.
 \end{cases}
 \tag{SL-H}
\]
The constants below may depend on this fixed \(A\), the model, and displayed fixed exponents. No new scale selection or intersection with a hypothetical Gaussianizing sequence is made. Existing admitted H/SQ lists satisfy this assumption in the precise sense stated by P25/PR.

Write
\[
 t_{uv}=\frac{F_uF_v}{VG_{uv}}=\frac{d\nu_2}{d\pi}(u,v),
 \qquad r_{uv}=t_{uv}^{-1}.
\]
The adopted P25/PR estimates are
\[
 \sup_{\mathcal H}E_\pi t^p<\infty\quad(1\le p<\infty),\qquad
 \sup_{\mathcal H}E_{\nu_2}r^q<\infty\quad(1\le q<2),
 \tag{SL3}
\]
together with
\[
 \lambda w_u\le F_u\le\lambda,\quad V\asymp\lambda R^3,\quad
 \rho(u)\le CR^{-3}e^{-|u|_2^2/(2R^2)},\quad
 G(u-v)\ge c\lambda R^{-3}e^{-C|u-v|_1/R}.
 \tag{SL4}
\]
The covariance lower bound is on the original lattice, not an adaptively deleted graph. SL3's reverse estimate at \(q=2\) is only \(O(1+\log(2+R))\). We do not strengthen that endpoint.

## 2. Four-source prior and its exact density

For four ordered physical labels \(\mathbf u=(a,b,x,y)\), put
\[
 g_4(\mathbf u)=\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle,\quad
 p_1=G_{ab}G_{xy},\quad p_2=G_{ax}G_{by},\quad p_3=G_{ay}G_{bx}.
\]
Define the finite measure
\[
 \chi_4(\mathbf u)=\frac{w_aw_bw_xw_y\,g_4(\mathbf u)}{V^2},
 \quad c:=\chi_4(1)=3-2\delta\in[1,3],\quad
 \nu_4=\rho^{\otimes4}.
 \tag{SL5}
\]
Its normalized probability is \(\bar\chi_4=\chi_4/c\). The mass-one lower bound for \(c\) is Cauchy--Schwarz applied to \(M_w^2\); its upper bound is Lebowitz. GKS and Lebowitz, including repeated labels, give
\[
 p_i\le g_4\le p_1+p_2+p_3.
\]
Consequently the exact density is
\[
 D_4:=\frac{d\chi_4}{d\nu_4}
       =\frac{V^2g_4}{F_aF_bF_xF_y},
 \qquad
 r_{ab}r_{xy}\le D_4
 \le r_{ab}r_{xy}+r_{ax}r_{by}+r_{ay}r_{bx}.
 \tag{SL6}
\]
The lower bound holds with any of the three pairings. \(\chi_4\) is the initial four-mark finite measure of HR3, not an independent-pair current law.

**Theorem SL-A (four-mark prior comparison).** On the same \(\mathcal H\), for every fixed \(1<q<2\) and every fixed \(p>1\),
\[
 E_{\nu_4}(D_4/c)^q\le C_q,\qquad
 E_{\bar\chi_4}(c/D_4)^p\le C_p.
 \tag{SL7}
\]
Both directions hold on the full Gaussian space with every coincidence retained.

**Proof.** Raise the upper bound in SL6 to the \(q\)-th power and use \((u+v+z)^q\le3^{q-1}(u^q+v^q+z^q)\). Under \(\nu_4\), the two pairs in each individual pairing are independent. Each product thus has \(q\)-moment \((E_{\nu_2}r^q)^2\), bounded by SL3. Summing three terms and using \(c\ge1\) proves the first claim.

For the reciprocal density use the lower bound in SL6:
\[
 E_{\bar\chi_4}(c/D_4)^p
 =c^{p-1}E_{\nu_4}D_4^{1-p}
 \le c^{p-1}\big(E_{\nu_2}t^{p-1}\big)^2
 =c^{p-1}\big(E_\pi t^p\big)^2.
 \tag{SL8}
\]
The last equality is P25's exact initial RN identity, not an independence assumption on actual current records. This proves the second claim. At \(p=1\) or \(q=1\) the appropriate density has mean one. The same upper calculation gives only \(E_{\nu_4}D_4^2\le C(1+\log(2+R))^2\) at the reverse endpoint; no sharpness is claimed. QED.

Any **one identical conditional probability kernel given all four marks** can be appended to these priors. The complete marked RN densities remain those in SL7; hiding marks gives their respective conditional expectations. Hölder and conditional Jensen then give the corresponding bounded-observable and stopped-observation comparisons. This is the elementary common-kernel principle already used by PR. It does not identify the different kernels arising from different source pairings, or two differently initialized NS algorithms.

## 3. The actual NS response projection

Retain the original synchronous NS rule, actual sourced-plus-vacuum currents, physical pair prior \(\pi\), and original stopping time \(\tau\) from SE/KS. Call its completed law \(\mu\). At its actual remaining graph \(H_k\), the original first-color residual source \(S_{1,k}\) is feasible. For target labels \(x,y\), let \(s(x,y)<\tau\) be their first separation by deletion of the next queried edge, if it occurs. Define
\[
 r_s^{xy}=\frac{g_{H_s}(S_{1,s}\triangle x\triangle y)}
                    {g_{H_s}(S_{1,s})},\quad
 g_s^{xy}=G_{H_s}(x,y)>0,\quad b^{xy}=G_G(x,y)>0.
\]
The symbol \(r_s^{xy}\) is a later source ratio, different from the initial reciprocal prior \(r_{uv}\) in SL3.

The original unnormalized response measure is exactly SRB17:
\[
 \mathcal K(f)=\frac1V E_\mu
 \sum_{x,y:s<\infty}w_xw_y r_s^{xy}
 f(a,b,x,y,\beta,s).
 \tag{SL9}
\]
It has total mass
\[
 m=\mathcal K(1)=2-2\delta+l,\qquad
 l=E_\mu(1-V_{H_\tau}(w)/V)\in[0,\delta].
 \tag{SL10}
\]
When \(m>0\), write \(\widehat{\mathcal K}=\mathcal K/m\). The response is still an expectation over original completed records. Neither \(\nu_4\) nor \(\chi_4\) is substituted for the generating pair law in SL9.

For each fixed four-tuple, let \(K_{\rm kill}(\mathbf u)\) be the probability of first killing in the HR/KS changed-current experiment with actual boundaries \((a\triangle b\triangle x\triangle y,\varnothing)\), but the unchanged **nominal** initial boundaries \((a\triangle b,\varnothing)\). Its value is in \([0,1]\). The inherited target-by-target predictable prefix cancellation gives the exact mark marginal
\[
 \boxed{\quad
 \mathcal K_{\rm marks}(\mathbf u)
   =\chi_4(\mathbf u)K_{\rm kill}(\mathbf u)
   \le\chi_4(\mathbf u).
 \quad}
 \tag{SL11}
\]
For clarity, the cancellation multiplies the original prefix probability by its forbidden shifted-source numerator. The original source denominator cancels. With the factor \(w_xw_y/V\), its remaining weight is precisely the four-source cylinder weight times \(w_aw_bw_xw_y/V^2\). Summing disjoint first-killing cylinders gives SL11. At an original graph bridge those are exactly the first-separated target terms in FB23--24/SRB13. No multiplicity is introduced. A repeated original pair \(a=b\) stops at time zero and has \(K_{\rm kill}=0\); a diagonal target \(x=y\) is never separated. Other repetitions remain in the equality.

This uses the changed-current law only to prove the initial-mark marginal identity. It does not replace the completed original residual graph by a post-kill changed-current graph. Initial-mark tests are predictable before every possible killing query, so the post-kill support issue identified by BI does not enter.

**Theorem SL-B (response four-mark localization).** For \(1<q<2\),
\[
 \left\|\frac{d\widehat{\mathcal K}_{\rm marks}}{d\nu_4}\right\|_{L^q(\nu_4)}
 \le\frac{\|D_4\|_{L^q(\nu_4)}}m\le\frac{C_q}m.
 \tag{SL12}
\]
In particular, for every four-mark event \(E\), including events depending on \(R\),
\[
 \widehat{\mathcal K}_{\rm marks}(E)
 \le \frac{C_q}m\,\nu_4(E)^{1-1/q}.
 \tag{SL13}
\]
For \(\delta\le1/2\), \(m\ge1\), so the bound is uniform. There is no reverse density bound for the response submeasure: its killing factor can vanish. SL12 is a bound on initial marks after response selection, not on the likelihood of an entire selected history.

## 4. Macroscopically separated marks with bounded initial factors

For \(M\ge2\), \(0<\epsilon\le1\), define the deterministic initial sector
\[
 \Omega_{M,\epsilon,R}
 =\{\mathbf u:\ u_i\in Q_{MR}\text{ for all }i,\quad
                 |u_i-u_j|_\infty\ge\epsilon R\text{ for all }i<j\},
 \qquad Q_s=[-s,s]^3\cap\mathbb Z^3.
 \tag{SL14}
\]
By the Gaussian upper bound on \(\rho\), its tail outside \(Q_{MR}\) is at most \(Ce^{-cM^2}\). For two independent \(\rho\)-marks, their probability of distance less than \(\epsilon R\) is at most
\[
 \sup_u\sum_{|v-u|_\infty<\epsilon R}\rho(v)
 \le C(\epsilon+R^{-1})^3.
\]
A union bound over four tails and six pairs, followed by SL13, proves
\[
 \boxed{\quad
 \widehat{\mathcal K}(\Omega_{M,\epsilon,R}^{\,c})
 \le\frac{C_q}m
       \big[e^{-cM^2}+(\epsilon+R^{-1})^3\big]^{1-1/q}.
 \quad}
 \tag{SL15}
\]
The independent marks in this calculation belong only to the dominating reference prior \(\nu_4\). The left side uses the actual physical and inserted labels in SL9. It is not an independent-probe replacement of a generating mark.

On \(\Omega_{M,\epsilon,R}\), for \(\epsilon R\ge1\), SL-H and the original-lattice lower bound in SL4 give, for all six pairs,
\[
 c_M\lambda R^{-3}\le G_{u_iu_j}
      \le C_\epsilon\lambda R^{-3},\qquad
 c_M\lambda\le F_{u_i}\le\lambda.
 \tag{SL16}
\]
Indeed the largest \(\ell^1\) displacement is \(6MR\); the lower bound follows from SL4. For distances between \(\epsilon R\) and \(R\), the inner envelope is at most \(A\epsilon^{-3/2}\lambda R^{-3}\); outside \(R\), use its outer branch. The potential lower bound follows from \(w_{u_i}\ge e^{-3M^2/2}\).

It follows that every \(t_{u_iu_j}\) and its reciprocal lie between positive constants depending only on \(M,\epsilon\) and the fixed envelope; the same is true of \(D_4\) and \(D_4/c\). Thus arbitrarily much normalized response can be kept in a sector where **all the initial two-mark and four-mark likelihood factors are uniformly bounded in both directions**. The constants are fixed after \(M,\epsilon\), before \(R\to\infty\).

## 5. Intersection with the unpaid amplification region

SRB20 already proves, on the original response measure,
\[
 \mathcal K(r_s^{xy}/b^{xy}\le A)\le A\delta,\qquad
 \mathcal K(g_s^{xy}b^{xy}\ge\eta)\le\delta/\eta
 \quad(A>0,\ 0<\eta\le1).
 \tag{SL17}
\]
Combining these existing budgets with the new SL15 gives
\[
 \boxed{
 \begin{aligned}
 \widehat{\mathcal K}\big(
  \Omega_{M,\epsilon,R},\
  r_s^{xy}/b^{xy}>A,\
  g_s^{xy}b^{xy}<\eta\big)
 \ \ge\ 1
 &-\frac{C_q}{m}
 [e^{-cM^2}+(\epsilon+R^{-1})^3]^{1-1/q}\\
 &-\frac{A\delta}{m}-\frac{\delta}{\eta m}.
 \end{aligned}}
 \tag{SL18}
\]
A negative right side is simply a weak lower bound. The three discarded sets need not be independent, and their budgets are not separate sources of energy.

For a hypothetical \(R_n\to\infty\) in this same \(\mathcal H\) with \(0<\delta_{R_n}\to0\), choose \(A_n=\delta_{R_n}^{-1/2}\), \(\eta_n=\delta_{R_n}^{1/2}\). The last two losses total \(2\sqrt{\delta_{R_n}}/m_n\to0\). For any prescribed loss \(\zeta>0\), first fix \(M\) sufficiently large and then \(\epsilon>0\) sufficiently small so that the first loss is eventually below \(\zeta\). Thus at least \(1-\zeta-o(1)\) of the selected original response has four macroscopically separated marks in that fixed window, bounded initial likelihoods, and divergent later amplification \(r_s^{xy}/G_G(x,y)\).

This is an actual original-law localization of the remaining region. It does not show that the region is impossible or has positive **ordinary** record probability. The selected response measure and the ordinary NS law are different. The reciprocal remaining correlation can still be large, and neither SL12 nor SL18 gives a positive native capture, a retained-boundary energy lower bound, or a uniform later response moment.

The P25 six-query cubic straddling construction has two adjacent alternative source pairs, so it does not itself meet SL14 as \(R\to\infty\) for fixed \(\epsilon\). That fact does not establish a replacement containment theorem. A complete component may still straddle earlier queried cuts; no whole-component inclusion or source-mass bound is inferred from SL14.

## 6. Why even a common initial prior does not permit source re-pairing

The following exact calculation makes the remaining kernel distinction quantitative. It is ancillary to SL18 and uses no selected NS history.

First fix a finite connected free graph with finite positive couplings and four retained physical occurrences. For \(i=1,2,3\), let \(K_i\) be the law of the **total integer current** \(n_1+n_2\) obtained from two independent sourced currents with the \(i\)-th pairing of those same marks. Let \(E_i\) be compatibility of that pairing with the total positive components. Let \(\mathcal A\) mean that all four physical marks are in one positive component, and set
\[
 d(\mathbf u)=\frac{p_1+p_2+p_3-g_4}{2}
             =-\frac{\kappa_4(\sigma_a,\sigma_b,\sigma_x,\sigma_y)}2\ge0.
 \tag{SL19}
\]
Switching gives a common positive raw measure \(\xi\) on total currents such that
\[
 p_iK_i(dm)=\mathbf1_{E_i}(m)\xi(dm).
 \tag{SL20}
\]
One can take \(\xi=g_4\operatorname{Law}^{abxy,0}(n_1+n_2)\). Each marked component has an even number of physical occurrences, so the marked component partition is either one block of four or two blocks of two. Hence \(E_i\cap E_j=\mathcal A\) for \(i\ne j\), and \(\sum_i1_{E_i}=1+2\,1_{\mathcal A}\). Summing SL20 proves \(\xi(\mathcal A)=d\). This is the fixed-tuple version of ES4--6; no switching is applied to a color-sensitive NS event.

In the convention \(d_{\rm TV}(P,Q)=\sup_E|P(E)-Q(E)|\), SL20 implies
\[
 \boxed{\quad
 1-d_{\rm TV}(K_i,K_j)
   =\frac{d}{\max(p_i,p_j)},\qquad
 \int\sqrt{dK_i\,dK_j}=\frac{d}{\sqrt{p_ip_j}}
 \quad(i\ne j).
 \quad}
 \tag{SL21}
\]
Both laws vanish on their incompatible sector, and their densities on the only common sector \(\mathcal A\) are \(1/p_i\) and \(1/p_j\) relative to \(\xi\). This proves both identities. Repetitions do not create exceptions: if the labels force \(\mathcal A\), the compatible probabilities adjust through the same \(p_i,d\).

Now use the actual critical fixed-source kernels and the **same independent prior** \(\nu_4\) for all \(K_i\). Put \(\widetilde P_i(d\mathbf u,dm)=\nu_4(d\mathbf u)K_i(dm)\). For comparison, \(P_i\) has its original two independent physical-pair prior \(\pi\otimes\pi\) in the \(i\)-th pairing, and the same \(K_i\). Its original collision probability is \(\delta\). Its exact change to \(\widetilde P_i\) is the product of the two initial \(t\)'s. PR's forward moments and Hölder therefore give, for each fixed \(p>1\),
\[
 \widetilde P_i(\mathcal A)
 \le\big(E_{\pi\otimes\pi}(t_{i,1}t_{i,2})^p\big)^{1/p}
         \delta^{1-1/p}
 \le C_p\delta^{1-1/p}.
 \tag{SL22}
\]
The total-variation overlap in SL21 is at most the collision probability for either kernel. Because the mark prior is identical,
\[
 1-d_{\rm TV}(\widetilde P_i,\widetilde P_j)
 =E_{\nu_4}\frac{d}{\max(p_i,p_j)}
 \le C_p\delta^{1-1/p}.
 \tag{SL23}
\]
Thus, on a hypothetical small-deficit H branch, the conditional re-pairing kernels become almost mutually singular even after their initial priors have been made identical. This is an annealed estimate for the actual model's sourced-current kernels. It is not a rare-record counterexample and not a conclusion that the conditional kernel may be exchanged for free.

There is an equivalent finite-label information statement. Sample \(\mathbf u\sim\nu_4\), independently choose \(I\) uniformly from the three pairings, then sample the total current using \(K_I\). Outside \(\mathcal A\), its two marked components determine \(I\) uniquely. On \(\mathcal A\), the posterior probabilities are proportional to \(1/p_i(\mathbf u)\). If \(O=(\mathbf u,n_1+n_2)\), then with natural logarithms
\[
 H(I\mid O)\le P(\mathcal A)\log3
 \le C_p\delta^{1-1/p}\log3,\qquad
 \operatorname{I}(I;O)\ge
 \log3-C_p\delta^{1-1/p}\log3.
 \tag{SL24}
\]
This observation reveals marks and the total integer current. It is not the q-only physical sign observation of MR/LO. Data processing gives upper bounds on information after hiding part of \(O\); it gives no q-only recovery lower bound from SL24. Nor is \(I\) the marked component sign in that other experiment.

For reference, before equalizing priors the three original joint total-record laws \(P_i\) have identical raw weights \(w_aw_bw_xw_y\xi/V^2\) on their common sector and disjoint noncollision sectors. Their overlap is exactly \(\delta\), so \(d_{\rm TV}(P_i,P_j)=1-\delta\). This elementary consequence is already implicit in ES4--6. The use here is the fixed-tuple formula and its common-prior PR composition, not a claim to rediscover ES's sector decomposition.

## 7. Fixed-source passage and verification scope

The prior statements use only absolutely convergent sums of actual infinite-state correlations at each fixed \(R\). Their finite-source versions follow from the same algebra. For SL11, the inherited KS/HR construction first fixes a finite tuple and takes genuine free-box exhaustion; actual complete marked components and finite queried prefixes localize, and the killed-tail identity ensures no expected response disappears. Only then are the full Gaussian sums restored by nonnegative summation and fixed-scale source tails. This is the same passage used by FB/SRB. No finite expected query count, uniform outer-box/window ratio, or exchange of \(R\to\infty\) with source exhaustion is introduced.

For SL20--24, use the inherited fixed-tuple complete-current switching and marked-component passage of ES/HR. The marks' complete positive components are finite in that credited critical construction, so compatibility events localize. The bounded probability identities then pass before the full fixed-\(R\) source mixing. SL21 is a measure identity determined by those supports and raw weights, not a claim that arbitrary whole-current total variation follows from local weak convergence.

This manuscript has no new numerical, symbolic or enumeration checker. The proofs are analytic; the older frozen checks were not rerun. Source hashes and source copying, if performed for the publication packet, are identity checks and not mathematical tests. No external primary paper has been freshly reopened for this note. Critical current existence/localization and the covariance inputs are inherited through the precisely identified repository sources.

## 8. Exact reading and attribution

All pins in this table are at the single read-only reference `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`. A unit-relative path expands under `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro`, adding the indicated unit suffix (`-3.3.3`, `-3.3.4`, or `-3.3.5`); 3.3.1 has no suffix.

| Unit and exact relative path | Git blob | Actual read and use |
|---|---|---|
| 3.3.3/work/source-pair-reweighting-on-h-scales.md | `b3467f8c0cd1e6358ab90ff813c07cbc6deb561c` | Complete PR; direct two-sided pair-prior input |
| 3.3.3/work/review-source-pair-reweighting-on-h-scales.md | `bb58815e273133822d55ab751e7d8711dfa902ed` | Complete existing review; not a new review vote |
| 3.3.1/work/initial-gaussian-source-response.md | `dcce50b03e3d44554820b73cd6cbe53f2b8e82dd` | Complete P25 IM; actual H envelope, covariance/potential bounds, initial moments and initial/late distinction |
| 3.3.1/work/ns-extinction-component-clock.md | `5d28d74fb425c7f056fcde63767651c15899e00b` | Complete HR; exact four-source finite measure, predictable killing cancellation and credited passage |
| 3.3.5/work/source-extinction-pairing-separation.md | `4a1be4ba84f75a622f75e97221bc2bc19768674a` | Complete ES; switching/sector reconstruction and source-amplification boundary |
| 3.3.4/work/source-ratio-budget-batch20.md | `be0db6d13c9b29e838c6ff83a3b2705187bcb5b6` | Complete own frozen SRB; actual first-separation measure and ordinary full-G cut budget |
| 3.3.3/work/retained-avoidance-fee-attempt.md | `9f7d48e064227f582b61de44df8fac58baf126c3` | Complete FA; scope check, not an input to SL7--24 |
| 3.3.3/work/review-retained-avoidance-fee-attempt.md | `9005f301cfe50006effb7bb33007509dd52cfa63` | Complete existing review; independent-probe and upper-proxy warning |
| 3.3.3/output/continuation-record-laws-2026-10-08.md | `889ac22eab30ebec414dd7574c3fce9365381701` | Complete report only; AC summary is not an AC proof audit |
| 3.3.1/work/ns-terminal-information-obstruction.md | `de338be1aa1d19192a825378e0b218f2b631e655` | Complete BI; path information obstruction and exact cubic straddling construction, including their limitations |

The author previously read SE/KS/SP/FB completely during batch20; the present direct use of their first-separation and critical-passage conclusions is through frozen SRB and complete HR. Their previous full reads do not constitute fresh audits of all external ancestors. The PR/P25 lower envelope is not rederived as a new contribution.

The author derived SL6--18 and the conditional/common-prior formulation SL21--24 after root requested an original-law SRB continuation using the newest PR/FA work. Root's assignment and intermediate coordination are not independent review. Source attribution is explicit: P25 and PR pay initial prior moments; HR/KS/FB supply the original predictable cancellation; SRB supplies the cut-energy inequalities; ES supplies the pairing sectors and switching measure. The new contribution is their exact four-mark response localization and common-prior kernel separation. No whole-repository or external-literature priority claim is made.

The remaining research obligation is a quantitative original-law estimate on the high later-amplification region retained by SL18, or another route to positive native capture/positive fourth amplitude. The original fixed pure power, nonzero normalization, full real-mesh scaling law, all Schwartz moments, non-Gaussianity and complete conformal covariance remain unresolved.

