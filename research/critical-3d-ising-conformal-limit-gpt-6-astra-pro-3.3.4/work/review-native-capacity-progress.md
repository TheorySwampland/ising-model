# Independent review: native gate aggregation and the same-SQ Binder floor

2026-10-08 UTC, research batch 13. Reviewer: root, a non-author of the reviewed manuscript. The author developed this branch independently under the batch's native-law research assignment; the reviewer subsequently read the entire 472-line manuscript, reconstructed its displayed arguments, and checked the retained finite-law inputs. This review does not include the author's later, separately written Gaussian gain note.

**Verdict: PASS for native PC1–PC30 in their stated scopes.** Here every `PC` label refers to [native-capacity-progress.md](native-capacity-progress.md), not to the different labels in `full-posterior-cubic-reduction.md`. The complete candidate remains frozen, including its historical “review pending” header. Adoption is recorded by this review and the batch integration record.

Reviewed main: **29,024 bytes / 472 LF**, SHA256 `306072772d18f76b849ea638c6fec377a5c3643139054d2ddc7d38d9afdb86bd`, Git blob `84a716901fed75343f73772d5a6297ea49f769b0`.

The original full non-Gaussian conformal scaling-limit proposition remains open. A lower bound of order \(N^{-1/2}\), a sufficient original-probability gate criterion, and a rare conditional obstruction to a second-moment method do not constitute a positive limiting fourth amplitude.

## 1. The finite source and reserve laws

The original experiment samples two independent ordered pairs with density \(w_aw_bG_H(a,b)/V_H\), then their two independent sourced currents. Marks remain labelled when source parity cancels. The reviewed switching identity makes the meeting probability exactly

\[
\delta_H=-\kappa_{4,H}(M_w)/(2V_H^2).
\tag{RN1}
\]

Conditional on both parity fields, an edge odd in either current is forced into their union. On a double-even edge, each independent even Poisson count is zero with probability \(\operatorname{sech}k_e\); consequently the union occupation probability is \(1-\operatorname{sech}^2 k_e=\tanh^2 k_e\). Distinct edges are conditionally independent. The exact identity \((1-p_e/2)(1-p_e/(2-p_e))=1-p_e\) therefore permits the stated independent base and reserve layers. This is a splitting of the original two-current law; it adds no third current.

All base components are contracted, including unmarked components. For distinct adjacent contracted vertices, all parallel remaining edges form one gate. Different links of a simple contracted path have disjoint edge sets. Their opening events are independent under the unread reserve, so the path's product of gate-opening probabilities is a valid lower bound for the full connection event. Optimizing with a base-measurable rule is harmless on a finite graph. The empty path costs zero when the marked base components already agree.

The original expectation of this conditional lower bound is at most \(\delta_H\). Conditional Jensen is applied to the convex function \(e^{-x}\), with the correct direction:

\[
\delta_H\ge\mathsf P(A)\exp\{-E[\Lambda_B\mid A]\}.
\tag{RN2}
\]

For \(f_j\le\rho<1\), the inequality \(-\log(1-f_j)\le f_j/(1-\rho)\) proves PC8. Nothing requires a bounded number of gates. Nothing in this proof supplies the missing positive original probability and bounded mean cost in actual critical boxes.

## 2. The optimized fine-certificate obstruction is exact

On a chain of \(k\) gates with \(m\) parallel edges per gate, every inclusion-minimal connection certificate chooses one edge at every link. For arbitrary, possibly correlated certificate law \(\nu\), expansion of the intersection kernel gives

\[
\mathcal I(\nu)=\sum_{J\subseteq[k]}t^{|J|}\sum_a\nu_J(a)^2
\ge\sum_{J\subseteq[k]}(t/m)^{|J|},\qquad t=q^{-1}-1.
\]

Every marginal has \(m^{|J|}\) states. Finite Cauchy–Schwarz proves each lower bound, and the uniform product law attains all of them simultaneously. Thus the calculation is the global optimum, not just an upper bound on the infimum:

\[
\operatorname{Cap}_{\rm res}=\left(\frac{mq}{1+(m-1)q}\right)^k,
\qquad h=\left(1-(1-q)^m\right)^k.
\tag{RN3}
\]

After the original first layer, the number of uncrossed original gates is exactly \(K\sim\operatorname{Bin}(n,(1-p_0)^m)\). Full contraction does not change the number of parallel edges at a surviving gate. Averaging RN3 proves both formulas PC12, including \((1-p_0)^m(1-q)^m=(1-p)^m\).

For the even integer \(m_n=2\lceil\log n/(2a)\rceil+8\), \(a=-\log(1-p)\), the inequalities \(\log n/a+8\le m_n<\log n/a+10\) give \(n(1-p)^{m_n}<1\). Hence physical connection is at least \((1-1/n)^n\ge1/4\). In contrast, the mean capacity is bounded by

\[
\exp\{-c_p n^{1-a_0/a}/(1+\log n)\},\qquad a_0=-\log(1-p_0)<a.
\]

The simultaneous conditional statement is also valid. Chebyshev bounds the probability of \(K\notin[\mu/2,2\mu]\) by \(4/\mu\). On its complement the capacity vanishes, while \(\mu(1-q)^{m_n}\le1\) and \(\log(1-v)\ge-2v\) for small \(v\) give \(h\ge e^{-4}\). This disproves a universal reverse comparison of physical connection with the fine-path second-moment capacity, including the stated fiber-averaged version. It does not refute the lower comparison previously established in NB.

## 3. Cubic legality, parity rarity, and finite calibration

The perimeter in PC18 has \(m\) vertices and no induced chord, including its smallest allowed case \(m=8\). Taking its product with the integer interval creates only cycle edges and matching rungs, with maximum degree four. The two prescribed odd graphs have precisely the required two source boundaries and force every cycle, but no rung, into their union.

In the first current, pair layers \((1,2),(3,4),\ldots\) and choose a perfect matching on each cycle. The resulting \((m/2)\lfloor n/2\rfloor\) plaquettes have disjoint edge sets. Each toggle removes two odd cycle edges and adds two formerly even rungs. Arbitrary subsets therefore preserve the source boundary and the total odd-edge count. At uniform coupling the \(2^J\) resulting parity patterns have identical weights proportional to \((\tanh\beta)^{|\zeta|}\). The chosen first-current pattern consequently has conditional probability at most \(2^{-J}\); multiplying by the endpoint and second-parity probabilities cannot increase it.

The use of a positive Gaussian source on every vertex does not remove this rarity. This graph is an induced cubic subgraph, not a full critical free box, and its within-pair separations at \(N=n\) are only logarithmic. The candidate expressly retains all three limitations. It offers a rigorous method obstruction, not a counterexample to the critical-model claim or to positive original-probability gate events.

The reviewer read all 168 lines of [the exact checker](../check/native_capacity_progress.py) and all 46 lines of [its result](../check/native_capacity_progress_result.json). A byte-identical copy was then executed independently with `uv run python` in scratch. Its output exactly matched the frozen result. The three graph fixtures check actual Manhattan adjacency, both parity boundaries, all 4,144 distinct equal-edge-count toggles, and the expected degrees and edge counts. The separate 16-by-16 enumeration checks 256 conditional Bernoulli support cases at one rational parameter. It verifies the uniform optimizer's moment calculation, not global optimality by computation; that optimum is the analytic RN3 proof above. It does not enumerate integer-current counts or estimate a critical probability.

Checker: 5,998 bytes, SHA256 `60b97ab4485a935f817f2e3c2218fea2b81c4a672cfd609c013268dab8feeb4d`, Git blob `609d5c7b140189730b640d3bd1fa268500c58c8b`.

Result and independent rerun: 1,066 bytes, SHA256 `e742204f756b853344403a62cd504b5d6ef233a012afb55b9cfae7cc0a6680bd`, Git blob `851529ba3de83ed148712d472c1590dbfb59a809`.

## 4. The native-to-capacity factor is retained correctly

For the new same-SQ lower bound, the candidate uses a different, credited capacity: the \(G_H\)-energy capacity of one original sourced current's marked odd component \(S\). Its comparison component \(K'\) is an independent source-plus-vacuum component on the same full finite domain. Only \(K'\) receives the augmented one- and two-visit formulas

\[
P(x\in K')=F_x^2/V_H,
\qquad P(x,y\in K')\le2G_H(x,y)F_xF_y/V_H.
\]

The reviewer reconstructed these finite switching identities and the deleted-component comparison from the pinned path paper, including repeated original and switched marks. For a nonnegative test \(v\) on \(S\), the conditional second moment of \(\sum_x(v_x/F_x)1_{x\in K'}\) gives a hit probability at least \((F\cdot v)^2/(2V_H v^TG_Hv)\).

The other factor two comes from the separately proved finite native/augmented comparison. The reviewer also reconstructed its complete-record argument, NA1–NA11: for \(D=H\setminus S\), \(\ell=1-V_D/V_H\), inside-record ratio \(a\), and even crossing factor \(b\), one has \(0<a\le b\le1\),

\[
1-\rho=(1-\ell)E(ab),\qquad 1-h=(1-\ell)E(a^2).
\]

Cauchy–Schwarz therefore yields \(\rho\le h\le2\rho-\rho^2\). Averaging gives \(P(S\cap K'\ne\varnothing)\le2\delta_H-\delta_H^2\le2\delta_H\). The cemetery case \(V_D=0\) has \(\rho=h=1\) and is included. Together these prove exactly

\[
\delta_H\ge\frac1{4V_H}E\mathcal C_H(F;S).
\tag{RN4}
\]

The record factorization includes the source normalizers and hyperbolic edge factors. It never identifies an augmented visit law with the native law. No infinite-current localization statement is needed below.

## 5. Same-source, same-sequence polynomial floor

The retained SQ inputs concern the actual critical free-state \(G\) and the original full Gaussian source: \(W_N\asymp N^3\), \(\lambda_N\asymp\chi_N\), \(V_N\asymp N^3\chi_N\), \(cN^{3/2}\le\chi_N\le CN^2\), and the full-space upper envelope PC21. These are already adopted inputs; this review does not claim a fresh audit of their entire susceptibility/Hardy history.

Shell summation of PC21 gives \(\chi_d\le C\chi_N((d+1)/N)^{3/2}\), including the diagonal. A fixed small \(\varepsilon\) therefore makes \(\chi_{\lfloor\varepsilon N\rfloor}\le\chi_N/2\) for large selected \(N\). The event that the first mark lies in \(\Lambda_N\) and its displacement lies between these two radii has a fixed positive probability under the original source-pair density. Both Gaussian weights are bounded below there, and the normalization is the original \(V_N\). Independently, positive convolution over \(\Lambda_N\) gives \(F_N(x)\ge c\chi_N\) on \(\Lambda_{2N}\).

For each fixed \(N\), source summability and free-box convergence transfer those two inequalities to every sufficiently large genuine outer box. Only finitely many possible marked pairs and query vertices are involved. The outer-box threshold may depend on \(N\), and the proof never requires a joint finite-volume critical lower bound.

On this positive endpoint event, the native odd path contains a first vertex at every radius \(j\le d_N=\lfloor\varepsilon N\rfloor\). These vertices stay in \(\Lambda_{2N}\) and satisfy \(|x_i-x_j|_\infty\ge|i-j|\), even if the rest of the path makes large excursions. Write \(A=\chi_N/N^{3/2}\). For \(j\le d_N\), the constant outer tail in PC21 is still bounded by \(C A(1+j)^{-3/2}\). Combining it with \(G\le1\) and splitting at \((CA)^{2/3}\) gives

\[
1+2\sum_{j=1}^{d_N}\sup_{|z|_\infty\ge j}G(z)
\le C\min\{\log(2+N),1+A^{2/3}\}=:CD_N.
\tag{RN5}
\]

The logarithmic option uses the separate infrared bound. For the indicator test on those shell vertices, energy is at most \(C(d_N+1)D_N\) and squared source potential at least \(c\chi_N^2(d_N+1)^2\). Applying RN4 and averaging just over the positive endpoint event yields

\[
\delta_{N,H}\ge c\frac{\chi_N^2 N}{V_N D_N}.
\]

At fixed \(N\), second and fourth source moments converge as the free box grows. Thus \(\delta_{N,H}\to\delta_N\); no component-event limit is taken. Since \(A\ge c>0\), one has \(D_N\le C\chi_N^{2/3}/N\), and hence

\[
\boxed{\delta_N\ge c\frac{\chi_N}{N^2D_N}
\ge c'\frac{\chi_N^{1/3}}N\ge c''N^{-1/2}.}
\tag{RN6}
\]

This uses exactly the existing SQ sequence, without a regular-variation premise or an intersection with another scale selector. The inference \(N^{-1}\le C\delta_N^2\le C\delta_N^{2/3}\) is consequently legitimate in the existing same-SQ, all-small-strength quintic theorem, proving PC30. It does not give an all-scale lower bound of this order or a positive limiting Binder defect.

## 6. Fixed-source identities and reading scope

All following repository sources are pinned at `3e02da8521761cc4eb9cde1e75f6026c16565fb2` and were matched to its tree. New main and checker identities are given above.

| Source | Bytes; Git blob | Actual review scope |
| --- | --- | --- |
| [3.3.2 native path main](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md) | 27,929; `8dc8f628fd6fa2c43707e0d29645d638d53ac6fd` | Lines 1–380 read; (1.1)–(3.3) and fixed-source outer-box argument reconstructed. Later historical rate and geometry assertions are not fresh adopted premises. |
| [Its complete review](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-path-capacity.md) | 15,286; `ee19883b4bcf95ac623a0651b2147f578c5a5061` | All 227 lines read. Reviewer's historical primary-paper reads remain that reviewer's evidence. |
| [Unit 2 native/augmented comparison](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md) | 17,077; `2054dd3117b45bc616415c53e01df5fb7f92c416` | All 368 lines read; fresh reconstruction limited to finite NA1–NA11. Infinite record limits and later conditional power-law improvements are not used here. |
| [Own BQ](binder-sensitive-full-quintic-response.md) and retained SB/SQ | 38,236; `e924da41d2f4e0a1f485041a6b4169311b9685c2` for BQ | Previously adopted source/sequence and quintic input. Current root and author reread scopes are recorded separately in the batch source index. |

The general path-capacity method and finite native/augmented comparison are credited upstream results. The new native main combines them with saturation by \(G\le1\) and the same-SQ source envelope. This review certifies the combination, the gate criterion, and the exact obstruction, without claiming priority over those mechanisms or certifying unread peer material.
