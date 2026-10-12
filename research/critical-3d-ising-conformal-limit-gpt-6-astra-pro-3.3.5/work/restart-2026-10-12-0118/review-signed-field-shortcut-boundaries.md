# Independent review of the two signed-field shortcut boundaries

**Unit:** Ising 3.3.5. **Development reviewed:** 63. **Date:** 2026-10-12 UTC.
**Reviewer:** /root/fixed_time_oct12. **Verdict:** **PASS within the finite-graph scope stated below.**

I did not derive, propose, edit, or read an unfrozen candidate of Development 63. The complete author pair was supplied after its reported 2026-10-12 03:06:17 UTC freeze. I independently read both final files and checked the mathematics by hand. I am the author of the earlier RF58 interface; that disclosed input authorship does not make this a review of my own Development 63 derivation. No old review vote is inherited. This package supplies one complete nonauthor review of the exact Development 63 pair only after the package's own final readback and freeze receipt.

The author proves an actual-law obstruction to comparison with an identical initial eighth entry, an exact signed-ghost normalization identity with divergent positive moments on an adapted finite chain family, and a positive complete-eighth-energy payment by the original fourth Gram on that same family. These conclusions are compatible. Neither the general finite-graph estimate SB5 nor the original cumulative fee RF39 is settled. The original three-dimensional critical non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Exact reviewed files, reading domains, and review scope

The two reviewed author files are in work/restart-2026-10-12-0118/:

| Author file | Actual identity |
| --- | --- |
| signed-field-shortcut-boundaries.md | 22506 B; 386 LF; CR 0; final LF; SHA256 bbd3b497b60c29651080c1ea4b15bb38bd76ef989ccfb6de0fc4af283570afe9; blob 2fb6acd84a0b4c66cf6380b8affef25719691b88 |
| signed-field-shortcut-boundaries-source.json | 16047 B; 257 LF; CR 0; final LF; SHA256 09e02827ea66ef7012a01f805f7c1d36a5115e44b29fddffbd9ce5f48e161ff1; blob 0348ff62c4b3b36dc0558392a8295f610c238e86 |

Actual complete displayed/read domains were main LF 1–205 and 206–386, and source LF 1–150 and 151–257, with no truncation. The JSON parsed from actual bytes. Its three bindings, namely its main and its two direct local inputs, all matched actual bytes, LF/CR counts, terminal newline, SHA256 and Git-blob content hashes.

For this review I also read RF58 main LF 1–180 and 378–557 and PM main LF 553–663. These are partial current readings of their 557- and 857-line files. RF supplies the experiment and sufficient-fee interface; PM supplies the claimed prior-art boundary. I do not claim a new full review of RF, PM, their source records, their old review records, or the contextual external covariance paper. The precise old-input identities and these current reading domains are bound in the accompanying reviewer source record.

The verdict covers SB1–38, including repeated physical occurrences, actual signal-plus-noise averaging, original source/rates and fourth Gram, finite rather than infinite couplings, every fixed positive moment in SB32, and the all-real-field/all-time scope of SB38. It also covers the manuscript's stated limitations and its source record's mathematical dependency boundary.

## 2. Experiment and relative target: SB1–5

At any fixed time, write the observed variable as
\[
 z=t s+\sqrt t\,G,\qquad s_i=\sqrt{q_i}\sigma_i,\qquad h_i=\sqrt{q_i}z_i.
 \tag{RS1}
\]
For \(t>0\), its Gaussian likelihood at a candidate spin configuration is proportional to
\[
 \exp\{z\cdot s-\tfrac t2|s|^2\}.
\]
The second term is independent of that candidate configuration because \(|s|^2=\sum_iq_i\). Thus Bayes' formula gives exactly the unchanged-coupling Ising posterior at physical field \(h_i=tq_i\sigma_i+\sqrt{tq_i}G_i\). At \(t=0\) the posterior is the prior. No Lebesgue density is assigned to a degenerate zero-time record, and no pure-Gaussian law replaces the actual law.

The source cube consists of deterministic physical coefficients \(0\le b\le w\). The rates are fixed within each experiment, even when \(h\) or \(b\) changes. On the active block the positive Schur vector is
\[
 f_i=\sqrt{q_i}F_i,\qquad
 (Af)_i=\sqrt{q_i}\sum_{j\in I_*}G_{ij}q_jF_j
       \le\sqrt{q_i}\sum_jG_{ij}w_j=f_i.
 \tag{RS2}
\]
Here the nonnegative zero-field two-point matrix and the original adaptation are used. This gives the stated cap; both concrete examples also verify it directly. Source-free components contribute zero source cumulants, and rate-zero tensor slots vanish. No example relies on deleting a nonzero component of the actual tensor.

SB2 and SB4 use complete ordered tuples of three and seven observed occurrences. In particular repeated sites are present. The maximum in
\(\mathfrak F_8(t)=\max_{0\le b\le w}E_{\rm actual}\|\kappa_8(X_b,s^{\otimes7})\|_{\rm HS}^2\)
remains outside expectation.

I checked the distinction between SB5 and RF39 against RF31–41. A uniform finite-graph bound by \(C_\tau T_0\) would pay the stronger RF36 hypothesis and could be passed through the already stated fixed-scale/free-box interface. RF39 retains the specified time weight and observation-window lower limit; it is not asserted equivalent to SB5. Nothing in this review supplies either general payment.

## 3. The actual eighth-entry obstruction: SB6–18

### 3.1 Couplings, source, rate factors, and exact initial entry

For the two-spin zero-field law, \(r=\tanh J\) gives
\[
 e^{J\sigma_1\sigma_2}=\cosh J(1+r\sigma_1\sigma_2),\qquad
 P_r(\sigma_1,\sigma_2)=\tfrac14(1+r\sigma_1\sigma_2).
\]
With \(w=(1,1)\), \(F_1=F_2=1+r\) and \(q=(1+r)^{-1}\), the adaptation is equality. The eigenvalues of \(A=q\left(\begin{smallmatrix}1&r\\r&1\end{smallmatrix}\right)\) are \(q(1+r)=1\) and \(q(1-r)\ge0\). The source \(b=(1,0)\) is one deterministic member of the same cube.

There are two physical occurrences at vertex 1 and six at vertex 2 in SB8: the source itself contributes one of the first two. Only seven occurrences carry observation factors, so the factor is \(q^{7/2}\). Direct spin summation gives
\[
 Z_J(h)=4\cosh J\,\cosh h_1\cosh h_2
                  (1+r\tanh h_1\tanh h_2).
\]
The independent \(\log\cosh\) terms disappear under \(\partial_1^2\partial_2^6\). If \(v=\tanh h_2\), direct differentiation gives
\[
 \left.\partial_1^2\log(1+r\,v\,\tanh h_1)\right|_{h_1=0}=-r^2v^2.
 \tag{RS3}
\]
This identity is exact in \(r\), not a leading-order statement.

Solving \(y'=1-y^2,\ y(0)=0\) coefficient by coefficient gives
\[
 y=z-\tfrac13z^3+\tfrac2{15}z^5-\tfrac{17}{315}z^7+O(z^9).
\]
Squaring the first three displayed terms gives the \(z^6\) coefficient
\(1/9+4/15=17/45\) in \(y^2\). Hence
\[
 (y^2)^{(6)}(0)=720\,\tfrac{17}{45}=272,\qquad y^{(7)}(0)=-272.
 \tag{RS4}
\]
These coefficients were checked by hand. Therefore
\[
 K_r(0)=-272q^{7/2}r^2,\qquad |K_r(0)|^2=272^2q^7r^4,
\]
as claimed. No missing source weight or repeated-coordinate multiplicity occurs.

### 3.2 Uniform remainder and actual limiting law

For \(u=\tanh h_1\tanh h_2\), Taylor's integral identity in the coupling parameter is
\[
 \log(1+ru)=ru-r^2u^2\int_0^1\frac{1-\theta}{(1+\theta ru)^2}\,d\theta.
 \tag{RS5}
\]
The sign, coefficient and parameter scaling are correct: the integral is the second-derivative remainder after the linear term. For every real field and \(0<r\le1/2\), the denominator is at least \(1/2\). A fixed derivative of \(\tanh\) is a polynomial in \(\tanh\), hence bounded on the real line. Taking the specified eight field derivatives of the integrand creates only finitely many products of bounded derivatives, bounded powers of \(r,\theta\), and reciprocal powers of this same positive denominator. The resulting integrands have a common finite bound. Differentiation under the finite integral is legitimate, and the differentiated remainder is uniformly bounded over all fields and the full indicated \(r\)-interval.

Thus SB12 has a genuine \(r^2R_r(h)\) remainder after differentiation. It does not require the realized fields to be small. Since \(q\le1\), \(K_r(h)/r\) is bounded by one deterministic constant independent of \(r,h\).

The author's common probability-space construction also checks out. Conditional on the fair \(S_1\), the event \(U\le(1+r)/2\) gives \(S_2(r)=S_1\), and its complement gives the opposite sign. This is exactly \(P_r\). Except on the null event \(U=1/2\), \(S_2(r)\to S_2(0)\). At \(r=0\), conditional probabilities of either sign for \(S_2(0)\) are \(1/2\) regardless of \(S_1\), so the two limiting spins are independent. With independent Gaussian noises and \(q\to1\), the actual fields converge almost surely to
\[
 H_i=tS_i(0)+\sqrt t\,G_i .
\]
For fixed \(t>0\), the \(H_i\) are independent and each is a two-component Gaussian mixture with everywhere positive density.

Continuity of the bounded derivatives and the uniform remainder therefore give the claimed \(L^2\) convergence
\[
 r^{-1}K_r(h^{(r)}(t))
       \longrightarrow \tanh''H_1\,\tanh^{(6)}H_2.
 \tag{RS6}
\]
The two factors are nonzero analytic functions; RS4 gives one explicit nonzero derivative for the second. Their squared expectations against full-density laws are strictly positive. Independence gives precisely the product \(D_t\) in SB15, not a spurious product under a correlated limiting signal law. Consequently
\[
 E_{\rm actual}|K_r(h(t))|^2=r^2D_t+o(r^2),\qquad
 \frac{E_{\rm actual}|K_r(h(t))|^2}{|K_r(0)|^2}
          \sim\frac{D_t}{272^2r^2}.
 \tag{RS7}
\]
The harmless \(q^7\to1\) in the denominator has been accounted for. The limit fixes \(t>0\) first; no uniform asymptotic down to \(t=0\) is claimed or needed. Choosing any one \(t\in(0,\tau]\) disproves a universal constant for SB17. A uniform pointwise comparison of the same squared entry would imply that averaged comparison and also fails.

### 3.3 Independent recomputation of the original complete \(T_0\)

For physical spins at zero field,
\[
 \kappa_4(\sigma_1^4)=-2,\qquad
 \kappa_4(\sigma_1^3,\sigma_2)=-2r,\qquad
 \kappa_4(\sigma_1^2,\sigma_2^2)=-2r^2,
\]
with superscripts denoting occurrences. Applying source linearity to the original \(X_w=\sigma_1+\sigma_2\), then applying the three factors \(\sqrt q\), gives:

| Ordered observed triples | Number | Value of \(-\kappa_{4,0}(X_w,s_i,s_j,s_k)\) |
| --- | ---: | --- |
| \(111,222\) | 2 | \(2/\sqrt{1+r}\) |
| Two occurrences at one vertex and one at the other | 6 | \(2r/\sqrt{1+r}\) |

Thus the full sum is
\[
 T_0=\frac8{1+r}+\frac{24r^2}{1+r}
       =\frac{8(1+3r^2)}{1+r}\longrightarrow8.
 \tag{RS8}
\]
The divergent ratio in RS7 has an individual initial eighth entry in its denominator, not this original Gram. The manuscript correctly refuses to infer failure of full-energy comparison from it.

The PM passage actually read uses \(w=(1,r)\), different rates and a fourth entry. Its existence and narrower prior-art scope agree with the author's attribution. The new calculation is not presented as the first entrywise obstruction in the unit.

## 4. Exact ghost normalization: SB19–22

With the two nonnegative ghost-edge sets, the four orientations give:

| \((\gamma_+,\gamma_-)\) | Physical field | Restricted partition function |
| --- | --- | --- |
| \((+,+)\) | \(\lvert h\rvert\) | \(Z_J(\lvert h\rvert)\) |
| \((-,-)\) | \(-\lvert h\rvert\) | \(Z_J(\lvert h\rvert)\) |
| \((+,-)\) | \(h\) | \(Z_J(h)\) |
| \((-,+)\) | \(-h\) | \(Z_J(h)\) |

The equalities in the final column use the physical global flip with unchanged pair couplings. No ghost-to-ghost term is present. Therefore
\[
 Z_{\rm aug}=2Z_J(|h|)+2Z_J(h),\qquad
 P(+,-)=\frac1{2(1+R_J(h))},\qquad
 P(\gamma_+\ne\gamma_-)=\frac1{1+R_J(h)}.
 \tag{RS9}
\]
Conditioning on the oriented event gives exactly the desired \(h\) law. Conditioning only on the unoriented event gives an equally weighted mixture of the \(h\) and \(-h\) laws. The factor 2 and the distinction between those physical laws are correctly retained.

For the signed single ghost fixed to \(+1\), expand every physical and ghost exponential. Summation over each physical spin annihilates odd physical degrees and contributes a factor 2 for an even degree. If all physical degrees are even, the ghost degree is even as well: the sum of all degrees equals twice the sum of current occupancies. Thus the surviving currents have empty boundary including the ghost, despite its fixed spin.

The finite graph and finite edge parameters justify absolute convergence before rearrangement. Replacing each coefficient by its absolute value replaces the signed \(h_i\) by \(|h_i|\), leaving all nonnegative \(J_{ij}\) unchanged. This proves both identities in SB22. The signed vacuum coefficients normalized by \(Z_J(h)/2^{|\Lambda|}\) have total mass 1 and total variation
\[
 \frac{2^{|\Lambda|}}{Z_J(h)}
           \sum_{\partial n=\varnothing}|w_{J,h}(n)|
       =R_J(h)\ge1.
 \tag{RS10}
\]
These coefficients are not asserted to define a nonnegative current probability measure. Both the exact conditional identities and any possible compensation in a numerator remain available; the argument excludes only dropping their normalization cost without payment.

## 5. Finite-chain moment obstruction: SB23–32

### 5.1 Finite model and alignment estimate

Every member has the finite free path, \(J_N=N^2<\infty\), \(w_i=1\), and \(q_i=1/N\). The two-point entries lie in \([0,1]\), with diagonal 1, so
\[
 1\le F_i\le N,\qquad q_iF_i\le1,\qquad
 A=G^{(N)}/N,\qquad \|A\|_{\rm op}\le1
 \tag{RS11}
\]
by the symmetric nonnegative row-sum bound. All vertices are active.

The spin-to-bond map is bijective on a free path. Its weight factors into a fair \(\sigma_1\) and independent bonds with negative-bond probability \((1+e^{2N^2})^{-1}\). The union bound gives
\[
 \delta_N\le(N-1)e^{-2N^2}
       \le\frac{N-1}{2N^4}\le\frac1{2N^3}\le\frac1{16},
 \qquad N\ge2 .
 \tag{RS12}
\]
The exponential estimate follows by retaining the quadratic positive term in its series. Alignment leaves a fair common spin, since the event depends only on the bonds. The proof has not replaced these finite models by a hard alignment constraint.

### 5.2 Noise event and uniform control over the signal

The elementary Gaussian integral gives
\(E|G|=\sqrt{2/\pi}=\mu\), and \(E|G|^2=1\), hence \(v=1-2/\pi\). Independence of the noises yields \(\operatorname{Var}M_N=v/N\); their normalized sum \(L_N\) is standard Gaussian. Applying Chebyshev separately to the two deviations of \(M_N\) and to \(L_N\) gives
\[
 P(M_N<\mu/2)\le\frac{4v}{N\mu^2},\quad
 P(M_N>2)\le\frac{v}{N(2-\mu)^2},\quad
 P(|L_N|>2)\le\frac14.
 \tag{RS13}
\]
The stated \(C_G\) and \(N_G=\max\{2,\lceil4C_G\rceil\}\) therefore imply \(P(\mathcal E_N)\ge1/2\). This calculation requires no independence between the two statistics \(M_N,L_N\), and the event's probability is exactly its Gaussian probability under the actual experiment.

For every possible realized signal spin vector, the triangle inequality gives
\[
 \sqrt{tN}M_N-t\le\sum_i|h_i(t)|
       \le\sqrt{tN}M_N+t,\qquad
 \left|\sum_i h_i(t)\right|\le t+\sqrt t\,|L_N|.
 \tag{RS14}
\]
On the event, these are exactly SB28 with
\(a_t=\mu\sqrt t/2\) and \(m_t=t+2\sqrt t\). In particular the actual signal need not be aligned. This point prevents a mistaken change of the actual probability law.

### 5.3 Partition split and constants

The spin in \(m_N(h)=E_0e^{h\cdot\sigma}\) is a dummy prior spin. For each deterministic \(h\), splitting that prior into aligned and nonaligned configurations gives
\[
 m_N(h)\le p_N\cosh H_N(h)+\delta_Ne^{A_N(h)},\qquad
 m_N(|h|)\ge p_N\cosh A_N(h)\ge\tfrac12p_Ne^{A_N(h)}.
 \tag{RS15}
\]
These deterministic inequalities can subsequently be evaluated at the actual random field. No conditional independence between that field and the dummy prior is asserted or required.

For \(N\ge2\), squaring the nonnegative sides proves
\(\sqrt N\le N-\tfrac12\), and \(2N\le N^2\). Hence \(2\sqrt N+1\le N^2\). For \(0<t\le1\), this gives
\[
 \delta_Ne^{2\sqrt{tN}+t}
 \le(N-1)e^{-2N^2+2\sqrt N+1}
 \le(N-1)e^{-N^2}\le1.
 \tag{RS16}
\]
The last inequality follows from \(e^{N^2}\ge1+N^2\). This checks both the time range and the uniform-in-\(N\) upper bound used for the nonaligned contribution.

Using \(p_N\ge1/2\), RS14–16 imply, on \(\mathcal E_N\),
\[
 R_N(h(t))
 \ge\frac{p_Ne^{a_t\sqrt N-t}/2}{\cosh m_t+1}
 \ge \frac{e^{-t}}{4(\cosh m_t+1)}e^{a_t\sqrt N}
 =c_t e^{a_t\sqrt N}.
 \tag{RS17}
\]
Every factor in the denominator and the constant 4 has been retained. For any fixed \(p>0\), raising this inequality to the power \(p\) preserves it, including when \(p<1\). The event probability gives
\[
 E_{\rm actual}R_N(h(t))^p
       \ge\tfrac12 c_t^p e^{p a_t\sqrt N}\longrightarrow\infty.
 \tag{RS18}
\]
The limit fixes a positive \(t\le1\) and \(p>0\). Since \(a_t>0\), the growth is genuine. It holds on events of probability at least one half and does not rest on an isolated deterministic signed field.

Each finite-\(N\) moment nevertheless exists. Global spin flip gives
\(m_N(h)=E_0\cosh(h\cdot\sigma)\ge1\), while \(m_N(|h|)\le e^{A_N(h)}\). Thus \(R_N(h)\le e^{A_N(h)}\), and
\[
 A_N(h(t))\le t+\sqrt{t/N}\sum_i|G_i|
\]
has every fixed exponential moment in finite dimension. This also checks the manuscript's distinction between moment divergence across the family and an infinite moment in one graph.

The inverse oriented conditioning probability is \(2(1+R_N)\), and the inverse opposite-only probability is \(1+R_N\). Their positive moments therefore diverge as well. The conclusion concerns the general adapted finite class; these \(J_N,w,q\) are not the original critical three-dimensional Gaussian-source experiments.

## 6. Positive complete payment in the same family: SB33–38

For any probability law, including any of the finite real-field posteriors, the moment-partition formula and boundedness give
\[
 |\kappa_8(Y_1,\ldots,Y_8)|
 \le \left(\sum_{\pi\in\mathcal P_8}(|\pi|-1)!\right)
                    \prod_{\ell=1}^8\|Y_\ell\|_\infty
 =B_8\prod_{\ell=1}^8\|Y_\ell\|_\infty.
 \tag{RS19}
\]
Each occurrence appears exactly once in the product of moments for a partition; taking their absolute values explains this product bound. It does not use a sign of an eighth cumulant in a signed field. The finite constant \(B_8\) need not be numerically evaluated or enumerated.

Here \(\|X_b\|_\infty\le N\) for every \(0\le b_i\le1\), and \(\|s_i\|_\infty=N^{-1/2}\). There is one source and seven observation factors, so each entry is bounded by \(B_8N^{-5/2}\). There are \(N^7\) ordered observed tuples, including all repeats. Squaring and summing gives exactly
\[
 \sup_h\max_{0\le b\le1}
       \|\kappa_{8,h}(X_b,s^{\otimes7})\|_{\rm HS}^2
          \le B_8^2N^2.
 \tag{RS20}
\]

It remains essential to pay \(N^2\) by the original \(T_0\), rather than stop at an absolute size bound. Every pair product is 1 on alignment and at least \(-1\) otherwise, so every prior pair moment is at least \(1-2\delta_N\ge0\). Every fourth product is at most 1. Zero means and the three-pair fourth-cumulant formula therefore give, for every four labelled physical occurrences,
\[
 \kappa_{4,0}(\sigma_x,\sigma_i,\sigma_j,\sigma_k)
 \le1-3(1-2\delta_N)^2
 =-2+12\delta_N-12\delta_N^2\le-1.
 \tag{RS21}
\]
The final inequality follows already from \(\delta_N\le1/12\), while RS12 supplies the stronger \(1/16\). Products of the pair lower bounds are legitimate because those lower bounds are nonnegative. Repeated positions cause no exception: the same even-product identity on alignment and the same fourth-cumulant formula apply to labelled occurrences.

Summing the original source occurrence \(x\) over all \(N\) sites gives a lower bound \(N\) for the negative source cumulant before observation weights. The three original weights multiply by \(N^{-3/2}\), so
\[
 -\kappa_{4,0}(X_w,s_i,s_j,s_k)\ge N^{-1/2}
 \quad\text{for every ordered triple},\qquad
 T_0\ge N^3N^{-1}=N^2.
 \tag{RS22}
\]
This is a direct estimate of the exact Gram in SB2. No variance denominator or alternative source is substituted.

Combining RS20–22 proves
\[
 \mathfrak F_8(t)
 \le\sup_h\max_{0\le b\le1}
       \|\kappa_{8,h}(X_b,s^{\otimes7})\|_{\rm HS}^2
 \le B_8^2T_0,\qquad t\ge0.
 \tag{RS23}
\]
The uniform pointwise bound is proved before taking any actual expectation or deterministic maximum. It neither moves that maximum inside expectation as an identity nor asserts that \(w\) is a maximizing source at each field. Because the bound holds at every real field, it holds at every observation time; the earlier \(t\le1\) restriction was needed only for the explicit moment-divergence event estimate.

## 7. Dependencies, limitations, and final verdict

The source record accurately separates the following uses:

| Item | Verified use in Development 63 | Review boundary |
| --- | --- | --- |
| RF58, current reads 1–180 and 378–557 | Original experiment, source maximum, original \(T_0\), sufficient SB5 versus weighted RF39 | No new full review of the intervening drift proof or earlier input chain |
| PM, current read 553–663 | Earlier actual fourth-entry obstruction with different \(w,q,b\) | Prior-art check only; not a new complete PM review |
| SB6–38 direct derivations | Two-spin eighth calculation, ghosts, finite-chain event and full payment | Independently checked above |
| Contextual covariance paper | No new theorem from it is used in SB6–38 | I did not consult or audit that external paper for this review |

I verified the mathematical dependency claims, actual file bindings and declared scope. Author-reported historical browsing and process statements remain attributed to the author; reading the source record is not an independent reconstruction of those earlier actions. No unverified external theorem is needed for the finite calculations audited here.

The source record correctly retains the original source/rate pair throughout each experiment, the complete ordered tensors, deterministic maxima outside expectations, positive finite couplings in the chain, and the distinction between the broad adapted class and the critical lattice source. Its author-freeze count of zero nonauthor votes remains a historical author statement; this review does not edit it.

The counterexamples do not rule out a comparison allowing transfer between different zero-field entries, a bound of the complete eighth tensor by the original fourth Gram, a normalized ghost argument with a compensating numerator, or the original weighted RF39 fee. In fact SB38 proves the complete payment in the same chain that defeats the unaccompanied ghost normalization moment bound. No original \(\Pi_0\) Hessian estimate, non-Gaussian amplitude, pure-power normalization, law uniqueness, or conformal covariance result follows here.

**Final verdict: PASS for the exact author pair identified in Section 1, within SB1–38 and these explicit limitations. No mathematical correction to either author file is requested.** This is one independently derived Development 63 review; votes on other developments are neither counted nor transferred.

Only the two new reviewer paths authorized by root are written. I independently confirmed their local absence immediately before adding them; root separately reported a complete remote-own-tree/local absence check at 03:07:25 UTC. I did not inspect or mutate remote references for this review. All formulas, derivatives, coefficients, bounds, probability arguments and tuple counts above were checked by hand. Code was limited to text, UTF-8, JSON, paths, byte/line endings and content hashes. No mathematical program or enumeration was run. No author file, older file, other unit, root guide, human STATUS, AGENTS2 body or Git object/reference was modified or read outside the stated boundaries. Root alone controls eventual publication.

