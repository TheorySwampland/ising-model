# Coordinate erasure comparison for the actual weak observation

Ising 3.3.3. Exploratory successor note, 2026-10-08 UTC. Developer: transport_review. This is an analytic reduction, not a proof of WA0, not an independent review, and not a publication-ready new-result claim. No mathematical program or numerical experiment was run.

The starting point is the actual source and observation in peer 3.3.6 WA/GA at fixed commit `ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2`. WA, GA1–29, DL, WS and all four associated reviews were read completely from the captured immutable-source packet. The two block manuscripts LB/AB and their two complete reviews were then fetched directly at that same immutable commit and read in full for deduplication. All twelve exact bodies are retained in `sources/`; the adjacent identity record distinguishes reused fixed-commit copies from four fresh network reads. No reading of all 24 changed leaves is claimed. The earlier eight-source note and ledger remain unchanged in `pre-deduplication-v1/`.

## 1. One-coordinate comparison, with the posterior normalizer

Let Q be a binary variable, H an arbitrary existing observation, and F square integrable. A new channel uses independent noise and depends on the latent variables only through Q. Condition on H, and write x=E(Q|H), v=1-x² and b=Cov(F,Q|H). If v=0, the new channel gives no additional information about F. If v>0, binary regression gives

\[
 E(F\mid H,Q)=E(F\mid H)+\frac b v(Q-x).
\tag{ER1}
\]

For a BSC with squared reliability r in [0,1), output y=±1 has conditional probability (1+sqrt(r)yx)/2. Bayes gives

\[
 E(F\mid H,y)-E(F\mid H)
 =\frac{\sqrt r\,y b}{1+\sqrt r\,y x}.
\]

Thus its conditional explained variance is exactly

\[
 \frac{r b^2}{1-rx^2}\le \frac{r b^2}{1-x^2}.
\tag{ER2}
\]

The right side is the explained variance of a channel which, independently with probability r, reveals Q exactly, and otherwise reports an erasure. The factor 1-rx² was evaluated under the actual output probabilities; it was not discarded from a uniform-sign integral. At r=1 the comparison holds by direct complete revelation, including deterministic Q.

For a scalar Gaussian channel of SNR s, put O(a)=aQ+B(a), 0≤a≤s, retaining the same conditioned prior. If R_a=Var(Q|H,O[0,a]), then the scalar filtering identity gives

\[
 g(a):=E(R_a\mid H),\qquad
 g'(a)=-E(R_a^2\mid H)\ge -g(a),\qquad g(0)=v,
\tag{ER3}
\]

because 0≤R_a≤1. Consequently g(s)≥v e^{-s}. Using (ER1), the explained variance of F is at most

\[
 \frac{b^2}{v^2}[v-g(s)]
 \le (1-e^{-s})\frac{b^2}{v}.
\tag{ER4}
\]

This is exactly the explained variance of revelation with probability 1-e^{-s}. The derivative in (ER3) follows directly by applying the scalar form of GA6 to Q: dE(Q|O)=R_a dW_a. Total variance and differentiation give g'=-E R_a². Finite binary support makes these derivatives bounded; this proof needs no assertion about pathwise posterior covariance domination across multiple coordinates.

These are variance comparisons for all conditioned priors and F. They do not assert that the low-probability erasure experiment can simulate the noisy output by a channel independent of the prior.

## 2. Tensorization with dependent original allocation bits

Let q=(q_i)_{i∈I} have its original joint allocation law; its coordinates need not be independent. Keep a common square-integrable original latent observable F. The noises at the different coordinates are conditionally independent given q. Replace the coordinate channels one at a time. At replacement i, take H to be all other outputs, including any already replaced erasure outputs. Given H, (ER2) or (ER4) applies to the actual conditional joint law of (F,q_i). H has the same marginal law before and after this single replacement. Total variance therefore increases under replacement. Iteration gives

\[
 \operatorname{Var}E(F\mid\hbox{BSC outputs})
 \le E_J\operatorname{Var}E(F\mid q_J),
 \qquad P(i\in J)=r_i,
\tag{ER5}
\]

and

\[
 \operatorname{Var}E(F\mid\hbox{Gaussian outputs})
 \le E_J\operatorname{Var}E(F\mid q_J),
 \qquad P(i\in J)=1-e^{-s_i}.
\tag{ER6}
\]

Here J is independent of the complete original latent experiment and has independent membership indicators. The expectation on the right is an average over J of the variance in the unchanged original q law. Its equality with the final erasure experiment follows because E(F|J)=EF. Increasing the revelation probabilities can only increase this quantity, by coupling nested independent reveal indicators and using the tower property.

For the actual WA/GA source take F=m. With r_i=t u_i² in WA, s_i=t u_i² in GA, and 0≤t≤1, both experiments are bounded by the *same* quantity

\[
 \mathcal E_m(t,u):=
 E_{J:\,P(i\in J)=t u_i^2}
 \operatorname{Var}E(m\mid q_J).
\tag{ER7}
\]

No source reweighting, independent replacement of source-generating marks, change of the common experiment, or omission of the posterior normalizer occurred. (ER7) is a sufficient interface: a uniform bound \(\mathcal E_m(t,u)\le Kt^2A\) would imply both requested weak-observation bounds. It is a stronger target, not an equivalence. Failure of this erasure bound would not by itself disprove either weak bound.

All these assertions apply directly to a fixed finite observation set in the actual infinite free state, since they concern ordinary conditional expectations on that already specified measure. At the prescribed full summable source, m is bounded at fixed source: conditional expectation of X²/C is at most (Σw)²/C. Uniform source truncation, with a fixed positive variance lower bound, passes the same formulas. Nothing here gives a rate uniform as the physical source and observation window grow.

## 3. The erasure reduction has its own unproved second-order budget

Global allocation flip makes m even, while each q_i is centered. Thus E(m|q_i)=1, and the variance for an empty set or one revealed coordinate is zero. For a pair i≠j, put

\[
 c_{ij}=E(q_iq_j)=G_{ij}^2,\qquad
 \ell_{ij}=E[(m-1)q_iq_j].
\]

When c_{ij}<1, every even function of (q_i,q_j) is an affine function of their product. Its exact conditional mean and variance are

\[
 E(m\mid q_i,q_j)
 =1+\frac{\ell_{ij}}{1-c_{ij}^2}(q_iq_j-c_{ij}),
 \qquad
 V_{ij}=\frac{\ell_{ij}^2}{1-c_{ij}^2}.
\tag{ER8}
\]

If c_{ij}=1, the product is deterministic and evenness makes this conditional mean one, so V_{ij}=0. This is not an undefined 0/0 convention for the actual conditional variance.

At any fixed finite I, the right side of (ER7) is the explicit polynomial

\[
 \mathcal E_m(t,u)=
 \sum_{J\subseteq I}
 \Big(\prod_{i\in J}tu_i^2\Big)
 \Big(\prod_{i\notin J}(1-tu_i^2)\Big)
 \operatorname{Var}E(m\mid q_J).
\tag{ER9}
\]

Hence its quadratic coefficient is

\[
 L_{\rm er}=\sum_{i<j}u_i^2u_j^2
 \frac{\ell_{ij}^2}{1-c_{ij}^2},
\tag{ER10}
\]

with the deterministic pairs interpreted as above. The already proved WA14 bound concerns Σu_i²u_j²ell_ij², without this pair denominator. It does not by itself prove a uniform L_er≤CA. No claim that such a bound is false for physical pair-Ising sources follows from this observation.

For a rough finite-window remainder, the original identity gives Var(m)=Ed²−δ≤1: indeed d=E(XX'/C|q), independent original replicas give E(XX'/C)²=1, and δ≥0. Every conditional variance in (ER9) is therefore at most one. Writing T=Σ_i u_i², the pair terms and the event |J|≥3 give the actual inequality

\[
 0\le\mathcal E_m(t,u)
 \le t^2 L_{\rm er}+P(|J|\ge3)
 \le t^2 L_{\rm er}+\frac{t^3T^3}{6}.
\tag{ER11}
\]

The last step uses P(|J|≥3)≤E binom(|J|,3) and independent membership. The operator normalization D_u c D_u≤I does not bound T. Thus this legitimate remainder is again insufficient for WA0. This explicitly prevents the erasure comparison from disguising the same missing dimension-uniform input.

There is a model-specific improvement to the second-order budget, supplied by foundation_audit after reading this note. On the prescribed nearest-neighbor cubic model at the fixed finite coupling β_c, let g_* = tanh(6β_c)<1. For distinct sites i,j, the single-site conditional mean satisfies

\[
 \left|E(\sigma_i\mid(\sigma_k)_{k\ne i})\right|
 =\left|\tanh\left(\beta_c\sum_{k:k\sim i}\sigma_k\right)\right|
 \le g_*.
\]

Multiplying by the measurable σ_j and averaging gives 0≤G_ij≤g_*. The same bound holds in each finite free box, with at most six neighbors, and passes to the actual critical two-point function. Consequently

\[
 L_{\rm er}\le\frac1{1-g_*^4}
 \sum_{i<j}u_i^2u_j^2\ell_{ij}^2
 \le\frac{2}{1-\tanh^4(6\beta_c)}A.
\tag{ER11a}
\]

This pays the additional pair denominator in the actual fixed cubic model, including the full original source, without a numerical value for β_c. It does not extend uniformly over arbitrary degrees and unbounded couplings, and it does not remove the high-order remainder in (ER11). The bare WA14 alone did not pay this denominator; the fixed-model finite-energy input does.

## 4. Parallel calibration and actual contributions

transport_review developed (ER1)–(ER11) in this successor exploration, after fully reading the fixed peer input. root requested study of the unresolved mean, but supplied none of these derivations. No other agent developed the coordinate replacement argument before it was sent to them. These elementary channel calculations are not claimed as a first-in-literature theorem; the Gaussian step directly reuses the filtering mechanism proved in GA.

foundation_audit, asked for a narrow author-side parallel check, reconstructed matching-graph formulas retaining 1/Z, then supplied the fixed-model finite-energy argument (ER11a). The BSC matching mechanism and exact denominators below are already present in the peer LB/AB calibrations and are assigned to those earlier results. If a component is one edge e=(i,j), g_e=tanh J_e, its contribution satisfies

\[
 m-1=\sum_e h_e(q_iq_j-g_e^2),\qquad
 h_e=\frac{2w_iw_jg_e}{C(1+g_e^2)},\qquad
 \ell_e=h_e(1-g_e^4).
\]

The components are independent under the original experiment. Its actual BSC variance is

\[
 t^2\sum_e\frac{u_i^2u_j^2\ell_e^2}
 {1-g_e^4t^2u_i^2u_j^2}
 \le\frac{2}{1-t_0^2}t^2A\quad(0\le t\le t_0<1).
\tag{ER12}
\]

For Gaussian observations let s_i=t u_i², H_i=sqrt(s_i)Y_i with independent standard Gaussian reference coordinates, and a_i=tanh H_i. The component output density against that reference is exp[−(s_i+s_j)/2] cosh H_i cosh H_j(1+g_e²a_ia_j). Sign averaging therefore leaves its variance as

\[
 \ell_e^2e^{-(s_i+s_j)/2}
 E\frac{\cosh H_i\cosh H_j\,a_i^2a_j^2}
 {1-g_e^4a_i^2a_j^2}.
\]

Using 1−g_e⁴a_i²a_j²≥(1−a_i²)(1−a_j²) and the exact integral exp(−s/2)E[cosh(H)sinh²(H)]=(e^{4s}−1)/4 gives

\[
 \operatorname{Var}(m_t)
 \le\sum_e\frac{\ell_e^2}{16}
 (e^{4s_i}-1)(e^{4s_j}-1)
 \le2e^{8t_0}t^2A\quad(0\le t\le t_0).
\tag{ER13}
\]

transport_review checked the normalizers, the integral and constants, but did not originate this matching calculation. It does not extend to a general forest by additivity: on a forest the source density has nonlocal path terms.

**Completed duplication check:** `weak-observation-linked-blocks.md`, LB8–LB11, already proves the exact pointwise cancellation and BSC variance for a source on one edge, with arbitrarily many irrelevant independent edge blocks. `weak-observation-active-blocks.md`, AB3–AB4 and AB7–AB9, already proves the conditional cross-block cancellation, the average source density for positive source at every vertex, the exact BSC variance and the same t²A scale. Its AB10–AB12 also records the nonzero unweighted numerator cross terms, which disappear only in the correct normalized integral. Both complete reviews were read. Those manuscripts use equal edge couplings, equal within-block weights and specified uniform/adapted strengths. Formula (ER12) merely writes the same blockwise calculation with arbitrary nonnegative weights, couplings and admissible coordinate strengths; this is not treated as a new conceptual result or a separate research advance. The four read LB/AB objects contain no Gaussian block analogue of (ER13), but that elementary calibration is likewise not promoted to a primary new-result claim. The present successor work is the coordinate variance reduction (ER1)–(ER11), with the separately attributed actual-cubic pair budget (ER11a); no priority claim beyond the exact sources read is made.

No finite physical counterexample to WA0 was obtained. SF's hard complete allocation counterexample does not give one: subdivision changes the covariance normalization and does not prove that the fixed weak channel reconstructs the hard observation. GA's K64 example remains only a pathwise covariance-ceiling obstruction. The full connected posterior expansion and the required actual averaged source-weighted budget remain unresolved.
