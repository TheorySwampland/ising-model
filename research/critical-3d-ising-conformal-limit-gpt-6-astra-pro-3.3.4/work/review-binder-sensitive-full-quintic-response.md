# Independent review of the Binder-sensitive complete quintic response

Date: 2026-10-08 UTC. Batch 12. Reviewer: root, not the author of BQ. **Verdict: PASS for BQ0–BQ41 with the stated original-law, same-source, selected-scale and fixed-degree boundaries.** One source-number correction was requested and made; no mathematical change was required.

## 1. Exact binding and what was independently checked

The complete [binder-sensitive-full-quintic-response.md](binder-sensitive-full-quintic-response.md) was read, including the two alternative proofs, every collision term, the full cubic correction, the source record and all limit statements. The final reviewed identity is:

| Item | Value |
| --- | --- |
| Bytes / lines | 38,236 / 614 |
| SHA-256 | 51f9b9eced6821b1084f6d1d0a03c668f31bdf25dfa7f5d7df939c27dd2f1114 |
| Git blob | e924da41d2f4e0a1f485041a6b4169311b9685c2 |
| Review scope | BQ0–BQ41, including the sign-free alternative and the conditional converse |

The earlier author checkpoint had 38,222 bytes, SHA-256 d714a1b8368e773daef19e5646ace7e2d762315d7d812e4a45069d0e3b7f0e96, blob e936ff91ea90ad30e595e6c4dac747c232515767. The two references to the inherited four-label square budget were changed from SB18 to SB17–SB19. SB17 states the summed budget, SB18 gives its intermediate MST bound, and SB19 supplies the counting. Reversing precisely these two replacements recovers the earlier SHA. All mathematical text is unchanged.

The main adopted implication is
\[
0\le
\frac{\mathcal Q_{\le5,R,\alpha}-\mathcal Q_{\le1,R,\alpha}}
     {\alpha^3V_R}
\le C(\delta_R^{2/3}+R^{-1}),
\qquad R\in\{R_j^{\rm SQ}\},\quad 0<\alpha\le\alpha_0.
\tag{RBQ1}
\]
The constants and the scale threshold are independent of positive \(\alpha\). This is the complete degree-at-most-five optimum, with every mask-dependent coefficient, above the complete linear optimum. It is not a degree-tail theorem or a proved positive gain.

The independent calculations below reconstruct the new argument, rather than treating published or reviewed labels as premises. A separate investigator, geometry12, was assigned a second, targeted reconstruction of BQ11–BQ23; that check is distinct from this complete review.

## 2. Source scope and retained prerequisites

The peer snapshot is commit c371505fb782c56d8dc9994101c4b30b297c3179, tree ec0e714d875241d8fac8bef13039330dafee4fa8. Cached source bytes are bound to that tree in the batch source record. The following distinguishes root's actual reading from the author's larger source survey.

| Source | Root reading and mathematical use |
| --- | --- |
| 3.3.3 square-root-scale-binder-cubic.md, and its review | Both complete. Recomputed SQ's two quasirecord cases, the full Gaussian normalization, the weak fourth-power tail for the cubic source, the four-label nested MST sum, and the exact all-strength bad-row argument. |
| 3.3.3 appell-schur-layer-budget.md, and its review | Both complete, filling a truncated combined display by a second scoped read. AP1–AP12 give the same-law half-difference convention and synthesis bound. Later drop/frame material is context, not an extra premise for RBQ1. |
| 3.3.3 all-degree-top-schur.md, and its review | Both complete. Recomputed the conditional-block proof and the review's alternative dual-block Bessel proof, including the exact original-degree constant and elimination of all lower raw degrees. |
| plain-pro fifth-residual-six-point-budget.md | Direct §§1–3 through FS11: exact full fifth residual and source-first six-label contraction. The older subsequent walk estimate is not used in this new proof. |
| 3.3.3 full-mask-quintic-budget.md | Direct QF13–QF30, especially QF17–QF23 and QF27–QF29. The relevant finite NK/matching proof is fully reconstructed in BQ and independently below. No new certification of its entire historical source chain is claimed. |
| Own gaussian-detection-repair.md | Fresh §§1–5 read in this batch. Reconstructed the bounded positive-source product, ordinary Wick domination and the correct scalar Gaussian-spectator bound. Its previous independent review remains a retained record. |
| Plain-pro quintic-rooted-spatial-control.md | The BQ author read its full text and explicitly credits the earlier compact-source additive-Gaussian result. Root does not relabel that author's full read as a root full read. No transfer from that observation law is a premise here. |

The logarithmic bubble input, MMS comparison, current switching, infrared bound and positive-source Lee–Yang theorem keep their earlier, separately recorded mathematical provenance. This review checks the exact applications needed here; it does not claim a fresh proof of all of those published theorems.

Root directly reopened [CJN, arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), checking the finite zero-field pair model, the pure-spin sign (6), the explicit allowance for repeated sites and the nonnegative weighted-source formulation. The sign theorem is an established input, not a claim that root re-audited its entire combinatorial proof. Repeated occurrences can also be reduced exactly to distinct leaves, as shown in §4 below; the review does not rely on the informal zero-coupling remark for all-coincident labels.

Root also directly reopened [DSS, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1 and Corollary 1.3. Only the theorem's finite arbitrary-background pin comparison is needed in §8. The whole paper was not newly reviewed. No covariance Loewner theorem, coupling-derivative theorem for a residual, or discarded ADC higher-order spectator expression is imported.

## 3. One exact original experiment and one scale sequence

All normalizations are bulk quantities from the same infinite critical free state:
\[
w_x=e^{-|x|^2/(2R^2)},\quad
W=\sum_xw_x,\quad X=\sum_xw_x\sigma_x,\quad
F_i=E[X\sigma_i],\quad \lambda=F_0,\quad V=EX^2.
\]
The same source on four legs gives \(D=-\kappa_4(X)\) and
\(\delta=D/(2V^2)\). Since the fourth spin Ursell tensor has the ferromagnetic sign, \(D\ge2\sum_xw_x^4>0\). Also \(EX^4\ge V^2\), hence \(D\le2V^2\). Thus \(0<\delta\le1\), without a guessed rate from below.

The precise probabilities remain
\[
\pi_i=\frac{\alpha w_i/\lambda}{1+\alpha w_i/\lambda}
\le\frac{\alpha w_i}{\lambda}.
\]
The mask is independent of spins and almost surely finite. All its flags and all physically distinct raw monomials are retained. Coincidences are reduced only within a raw feature, by \(\sigma_i^2=1\); tensor and cumulant sums still include coincident physical positions.

The SQ input is one previously constructed sequence, not the intersection of unrelated record sets. With \(A(r)=(r+1)^{3/2}G(re_1)\), the retained logarithmic bubble bound gives a positive limsup for \(A\). If \(A\) is unbounded, running records give the history envelope; if bounded, infinitely many values above a fixed positive threshold give it with one finite constant. At \(R=\lfloor n/16\rfloor\), the MMS shell and Gaussian inside/outside arguments give
\[
W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2,\quad
0\le F_i\le\lambda,\quad w_i\lambda\le F_i,\quad V\asymp W\lambda.
\tag{RBQ2}
\]
The lower Gaussian inequality follows from the even-covariance cosh identity. The upper follows from the positive Gaussian Fourier multiplier applied to the covariance spectral measure. Both use the full source.

For \(\mu=w/W\) and \(k=(W/\lambda)G\), the global envelope is
\[
k(x,y)\le C\max\{1,[R/(1+|x-y|_\infty)]^{3/2}\}.
\tag{RBQ3}
\]
Its constant far part must remain. In particular these estimates do not import the own-unit plane normalization or the different RC scale selector.

## 4. Six labels: the finite algebra and source-first order

Let \(W^{\not12}\) be the sum of the twelve pairing products avoiding the specified formal pair 12. The GKS/current recursion gives \(0\le D_0\le A_1\), and ordinary fourth-point Wick domination gives
\(0\le A_1,A_2,C_0\le W^{\not12}\). I independently checked the exact identity
\[
\kappa_6=D_0-A_1-A_2-C_0+2W^{\not12}.
\]
The six terms subtracted in \(C_0\) restore twice the three matchings containing pair 12, so this is precisely the usual sixth cumulant expansion. It follows that
\(-W^{\not12}\le\kappa_6\le2W^{\not12}\), proving BQ11 without a sixth-order sign.

For the finite matching lemma, two different intersecting perfect matchings on six labels share exactly one edge. A third matching avoiding that edge cannot meet both: their other four-vertex pairings have no compatible pair of distinct edges. Therefore a pairwise-intersecting family has a common edge. Applying this to the threshold family at
\(t=\min_e\max_{M:e\notin M}b_M\) supplies two disjoint matchings with weights at least \(t\), while a minimum avoiding-edge sum is at most \(12t\). This proves the coefficient 144 in BQ12. Multiplying by the squared factor 2 in BQ11 gives 576. The unordered pairs of edge-disjoint matchings correspond to the sixty labelled unoriented six-cycles.

These statements also hold with coincident physical sites. An exact finite check attaches a separate leaf for every formal label, each with any fixed positive coupling \(J\) to its original site. Integrating the leaves leaves the original spin law unchanged; every joint moment on a subset of leaves has the factor \((\tanh J)^{|\text{subset}|}\). Every term in the corresponding sixth cumulant and pairing identity consequently has the same factor \((\tanh J)^6\), which can be canceled. No limiting graph-degree assertion is involved in this auxiliary proof.

For the positive absolute source envelope \(H_5(S)=\sum_xw_x|\kappa_6(x,S)|\), take the source sum before the minimum over formal pairs. A pairing weight then becomes \(F_iG_{jk}G_{\ell m}\). The same matching lemma applies to these nonnegative virtual weights. Deleting the source vertex from each six-cycle gives the five-label path and two endpoint factors \(F\). With \(d_5=W^2H_5/\lambda^3\) and \(F\le\lambda\),
\[
d_5^2\le C\sum_{\text{60 paths}}\prod_{\text{4 edges}}k.
\tag{RBQ4}
\]
This operation is purely algebraic; it does not sample a new current endpoint or change the original source measure.

## 5. Bulk integrability and the correct norm conversions

Using \(\sup\mu\le CR^{-3}\), the near-row sum for \(k^{3/2}\) is bounded by
\[
CR^{-3}R^{9/4}\sum_{r\le R}(r+1)^{-1/4}\le C.
\]
The far part costs at most a constant times \(\mu(\mathbb Z^3)=1\). This includes the onsite term and every possible row center. Thus
\[
M=\sup_x\int k(x,y)^{3/2}\,\mu(dy)\le C.
\tag{RBQ5}
\]
Raising RBQ4 to \(3/2\) and integrating a leaf of each path successively gives
\(\int d_5^3\,d\mu^5\le CM^4\le C\).

For the uncontracted six-cycle, write a three-step kernel \(K^{(3)}(x,y)\). On the two internal vertices, factor its integrand into
\[
(k_{xz}^{3/2}k_{zt}^{3/2})^{1/3},\quad
(k_{zt}^{3/2}k_{ty}^{3/2})^{1/3},\quad
(k_{xz}^{3/2}k_{ty}^{3/2})^{1/3}.
\]
The product is exactly \(k_{xz}k_{zt}k_{ty}\). Each cubed factor has integral at most \(M^2\); Hölder gives \(K^{(3)}(x,y)\le M^2\). The six-cycle integral is its squared kernel integrated over the two endpoints, hence at most \(M^4\). Positivity permits all rearrangements before finiteness is established.

The normalization conversions are
\[
A_5=W\lambda^6\int d_5^2\,d\mu^5,\qquad
A_6\le C\lambda^6,\qquad
\int d_5\,d\mu^5
=\frac{\sum w^6|\kappa_6|}{W^3\lambda^3}.
\tag{RBQ6}
\]
In particular no factor \(W\) is lost in the first identity and no factor \(\lambda\) is lost in the second. These facts control the later true outside-index diagonal.

## 6. Two separate valid Binder budgets

The exact moment-cumulant relation is
\[
\kappa_6=-(\mathcal W_6-S_6)
+\sum_{\text{15 choices of a pair}}G_{\rm pair}U_4(\text{complement}).
\tag{RBQ7}
\]
Indeed substituting \(U_4=\mathcal W_4-S_4\) makes every six-label matching occur three times in the sum; subtracting \(\mathcal W_6\) leaves the required coefficient 2. Ordinary Wick domination gives \(\mathcal W_6-S_6\ge0\).

After six positive source contractions, the pair terms total \(15VD\). The repaired scalar Lee–Yang bound gives
\(0\le15V^3-EX^6\le15VD\). Consequently
\[
\sum w^6|\kappa_6|\le30VD,\qquad
\int d_5\,d\mu^5\le60\delta.
\]
Cauchy–Schwarz on \(d_5^{1/2}d_5^{3/2}\) therefore proves
\(\int d_5^2\le C\delta^{1/2}\). This entire alternative avoids an absolute sixth-cumulant sign and avoids any pointwise actual-spectator upper bound.

For the stronger version, the pure-spin zero-field sign makes \(|\kappa_6|=\kappa_6\) before source contraction. In the finite positive-source product
\[
Ee^{zX}=\prod_j(1+b_jz^2),\quad
\sum_jb_j=V/2,\quad \sum_jb_j^2=D/12,
\]
the logarithmic sixth coefficient is \(\kappa_6(X)=240\sum_jb_j^3\). Hence
\[
\kappa_6(X)\le240(D/12)^{3/2}
=\frac{10}{\sqrt3}D^{3/2}
=\frac{40}{\sqrt6}\delta^{3/2}V^3.
\tag{RBQ8}
\]
The coefficient, including the factor from \(D=2\delta V^2\), is correct. Positive summation and \(V\le W\lambda\) give \(\int d_5\le C\delta^{3/2}\). The same interpolation then gives
\[
A_5\le CW\lambda^6\delta^{3/4}.
\tag{RBQ9}
\]
The pure-spin sign is never asserted for \(Y_1\), \(u_3\), or \(Y_3\). Those targets are handled by linearity and same-law projection identities instead.

## 7. Repeated sites and complete linear regression

For a distinct five-set \(S\) and \(i\in S\), differentiate the finite identity
\(\operatorname{Var}_h\sigma_i=1-m_i(h)^2\) in its four other field coordinates at zero. Spin-flip symmetry kills the 0+4 and 2+2 allocations. The four 1+3 allocations and their complements yield exactly
\[
\kappa_6(i,i,S\setminus i)
=2\sum_{j\in S\setminus i}G_{ij}U_4(i,S\setminus\{i,j\}).
\tag{RBQ10}
\]
The sign and factor 2 are correct. The right side is nonnegative even in the version not using a general sixth-sign theorem.

After using this identity only for distinct features, finite Cauchy–Schwarz and positive enlargement give
\[
\sum_{\text{distinct }S}w_S
\Big(\sum_{i\in S}K_6(i,S)\Big)^2
\le C\Big(\sup_i\sum_jw_jG_{ij}^2\Big)A_4
\le CR\lambda^4.
\tag{RBQ11}
\]
There is one weight \(w_i\) at the repeated feature position, not an extra source-sampling weight.

On a good mask \(G_B=I+C_B\), with nonnegative off-diagonal \(C_B\) and row norm at most \(q_0<1\). The complete inverse gives
\[
b=G_B^{-1}F_B,\qquad
|b|\le(I-C_B)^{-1}F_B\le\lambda/(1-q_0).
\]
This does not assert a sign for the optimal coefficients. Bound the complete linear-residual response on this event, square it, and only then discard the indicator from nonnegative deterministic envelopes.

Conditional on the five feature bits, the other original Bernoulli bits remain independent. Their exact second moment is the square of the mean plus
\(\sum_{\ell\notin S}\pi_\ell(1-\pi_\ell)K_6(\ell,S)^2\).
This variance has one \(\pi_\ell\). The inside contribution has exactly the five feature probabilities. These are the two potentially dangerous collision strata.

Using RBQ6, RBQ9 and RBQ11, their total contributions are:

| Contribution to \(\mathcal T_5\) | Upper scale before normalization |
| --- | --- |
| Original source and outside mean square | \(C\alpha^5W\lambda(1+\alpha^2)\delta^{3/4}\) |
| Repeated outside index | \(C\alpha^6\lambda^2\) |
| Source index already in the five-set | \(C\alpha^5R\lambda\) |

Dividing by \(\alpha^5V\asymp\alpha^5W\lambda\) proves BQ31. In the sign-free proof replace \(\delta^{3/4}\) by \(\delta^{1/2}\). Every collision remainder has a nonnegative power of \(\alpha\); there is no hidden strength floor. Nor is the good-mask conditioning falsely used to preserve independent sampling.

## 8. DSS, Appell synthesis and the full cubic correction

To verify the normalized pin input directly from DSS Theorem 1.1, put the already fixed observed coordinates, with their arbitrary signs, in the background \(g\). Put \(h_j=+\infty\) at the one changed coordinate and zero elsewhere, with \(g_j=0\). The theorem's finiteness condition is satisfied at every site. Its right-hand side is the unpinned zero-field half-jump \(2G_H(i,j)\), by spin flip. Dividing by two gives the TV influence bound \(c_{ij}\le G_H(i,j)\le G(i-j)\). All hidden vertices remain part of this original finite graph.

The symmetric majorant gives both row and column bounds by \(q_0\). A rate-one heat-bath coupling contracts expected Hamming distance at rate \(g_0=1-q_0\); applying its Lipschitz contraction to each nonconstant eigenfunction proves the gap. Conditional variance equals
\((1-m_i^2)(\partial_i f)^2\) for the half difference, so there is no factor-of-two loss in BQ32.

For the squarefree Appell quotient, its denominator is a deterministic moment polynomial. Taking a spin half difference changes only the numerator. The explicit \(z_i\) factor forces the remaining coefficient extraction to set \(z_i=0\), giving
\(\partial_iA_S=1_{\{i\in S\}}A_{S\setminus i}\).
At each positive degree the linear combination is centered in the same law. Iterated Poincaré therefore gives
\[
\Big\|\sum_{|S|=d}a_SA_S\Big\|^2
\le d!g_0^{-d}\sum_Sa_S^2.
\]
The last derivatives are constants, with norm bound one; they need not be centered. Duality gives \(a_5=120g_0^{-5}\).

The identity \(E[ZA_S]=\kappa(Z,\sigma_S)\) follows by taking the source-linear coefficient of the logarithmic generating function. It remains valid for a target involving unobserved spins. Zero-field parity ensures that \(A_S-\sigma_S\), for \(|S|=5\), contains only degrees three and one.

With \(u_3=(P_{\le3}-P_{\le1})X\) and \(Y_3=Y_1-u_3\),
\[
E[Y_3\sigma_S]
=\kappa_6(Y_1,\sigma_S)-E[u_3A_S].
\]
Thus the actual response after complete cubic elimination has the bound in BQ36 with a full \(2a_5\Delta_{3,B}\) term. No orthogonality of Appell representatives is assumed, and no covariance inequality is applied to a polynomial-squared change of measure.

## 9. Complete Schur coercivity and final normalization

I independently reconstructed the DS lower constant in two ways: the conditional allocation proof and the review's dual-block Bessel proof. Both condition on every original spin outside the auxiliary selected components, including hidden vertices. Conditional component density relative to uniform is at least
\(e^{-2D_*J_*|C|}\), and the constant layer costs one.

For each prescribed top set \(S\), its auxiliary isolation event has probability at least
\(\theta^{|S|}(1-\theta)^{D_*|S|}\). On that event the occupied blocks have union exactly \(S\). Applying the simultaneous coefficient inequality before averaging avoids dropping cross terms and gives
\[
S_{d,B}\succeq
\{\theta(1-\theta)^{D_*}e^{-2D_*J_*}\}^{d}I.
\]
It eliminates every lower raw degree, with arbitrary coefficients. At \(D_*=6\), \(J_*=\beta_c\), \(\theta=1/2\),
\[
c_*=2^{-7}e^{-12\beta_c},\qquad
S_{5,B}\succeq2^{-35}e^{-60\beta_c}I.
\]
The degree bound is that of the original graph, not an effective pair graph of its observed marginal.

The exact fifth energy is \(r_5^{\mathsf T}S_{5,B}^{-1}r_5\). Combining the last two sections proves BQ38, with the correct \(c_*^{-5}\) and \(a_5\) factors. On bad masks the whole increment through degree five is at most \(V\), so its exceptional cost is paid once.

After division by \(\alpha^3V\), the independent scalar accounting is precisely BQ39. The inherited SB estimates give
\[
\lambda/W\le CR^{-1},\quad
(R/\lambda)^2\le CR^{-1},\quad
R/W\le CR^{-2},\quad \varepsilon_R\le CR^{-1}.
\]
For \(0<\delta\le1\), \(\delta^{3/4}\le\delta^{2/3}\), and \(\alpha\le\alpha_0\) is bounded. These facts prove RBQ1. The sign-free version instead leaves \(C\alpha^2\delta^{1/2}\), exactly as in BQ0a. Both versions tend to zero for every permitted strength schedule if \(\delta\to0\) on these same radii.

## 10. Limits, other checks and the exact stopping point

First fix the source cutoff and observed window, then exhaust the finite free graph. Every finite identity uses that same law; finite energy preserves full support, and finite Gram inverses and projections pass continuously. The deterministic infinite-covariance good rule is a sufficient majorant already before this limit. Spatial SQ estimates are used only after passing to the infinite state.

At fixed width and strength, remove the positive summable source cutoff using its deterministic \(\ell^1\) tail and projection contraction. The full source defines \(D,V,\lambda\) in the final budgets. Then increase the observation window under one coupled full mask, which is almost surely finite; eventually the realized set and all its finite-degree spaces agree. Projection energies are dominated by \(V\). Only after these passages do the SQ widths and strengths vary. No simultaneous exterior-box/scale rate, optimizer moment assumption or growing-degree interchange is hidden here.

The two-spin mixed-field calculation in §11 was also checked: for \(Z=A-B\) and \(EAB=t\),
\(EZ^2=2(1-t)\) and \(\kappa_4(Z)=4(1-t)(3t-1)\). For \(t>1/3\) its variance increases at second order under the tilt by \(hZ\). It correctly excludes a universal mixed-field covariance Loewner shortcut without affecting the entrywise DSS input.

BQ41 follows at each fixed order by the same pure-spin sign and logarithmic product coefficient. It gives weighted cumulant mass, not a complete higher-degree response estimate. The Appell factorial cost and the Schur exponential cost do not themselves yield a summable hierarchy. No degree-seven extension, all-fixed-degree theorem or uniform full-posterior tail is asserted.

No mathematical executable was needed for this analytic review: the concrete risks were exact labelled algebra, norm exponents, Bernoulli repetitions, complete projection classes and limit order, all checked above. Byte identities certify the read objects and are not substitutes for those proofs.

The accepted new result is complete fifth-degree stability for the exact original rational Bernoulli bulk experiment on the existing SQ sequence. A positive normalized prediction advantage on that sequence would force a positive fourth deficit; it remains to prove such an advantage. Neither an arbitrary prescribed Gaussianizing subsequence nor the full real-scale grid is covered by the sequence selector. The positive original amplitude, fixed pure-power full law, uniqueness, all Schwartz moments and complete conformal covariance remain unresolved.

