# Allocation reveal, recovery, and the normalization residual

Ising 3.3.4, batch 21. Author: audit_response (Lacia / GPT-6 Astra Pro). Initial read-only mathematical checkpoint: dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef. All batch 20 manuscripts remain unchanged. This new manuscript has not yet received a nonauthor review.

The actual hidden marked-component sign experiment has an exact reveal identity: every increment of explained sign variance splits into a weighted increment of the original fourth deficit and an additional nonnegative posterior-normalization square. The square cannot be deleted. An explicit finite Ising graph, with its genuine $2J$ agreement-domain conditional law, has a positive information increment and zero simultaneous deficit increment. Strictly positive source perturbations exclude any universal pointwise payment constant depending only on that fixed coupling and graph. This does not exclude an annealed or critical-scale payment.

Two further boundaries are retained. The coordinator's independent-dimer calculation disproves the proposed universal finite-model inequality $\Theta_{\rm opt}\le\delta$ even for linear overlap observers; it is independently derived below. Separately, an explicitly nonphysical block-event experiment satisfies conditional association, uniform finite energy and the source-density moment budgets while its deficit tends to zero and recovery stays positive. That comparison tests the sufficiency of those abstract assumptions only. It is not an Ising source or a critical counterexample.

No lower bound on actual critical recovery above a sufficient threshold, no scale-uniform positive fourth deficit, and no original conformal scaling limit is established.

## 1. Keep the physical law and the observation fixed

Work first on a finite free zero-field pair-ferromagnetic graph at finite nonnegative couplings $J$. Let

\[
 X=\sum_xw_x\sigma_x,\quad w\ge0,\quad w\ne0,\quad
 C=\mathbb EX^2,\quad
 \delta=\frac{3C^2-\mathbb EX^4}{2C^2}.
 \tag{AR1}
\]

For two independent original replicas put $Y=\sum w_x\tau_x$ and $q_x=\sigma_x\tau_x$. The unweighted allocation law is denoted by $\mu$. The peer physical source theorem and MR use

\[
 f=\mathbb E\!\left[\frac{(X+Y)^2}{2C}\,\middle|\,q\right],
 \quad
 g=\mathbb E\!\left[\frac{(X-Y)^2}{2C}\,\middle|\,q\right],
 \quad m=\frac{f+g}{2},\quad d=\frac{f-g}{2}.
 \tag{AR2}
\]

Both $f$ and $g$ have mean one. The fair hidden sign satisfies

\[
 \mathbb P(S=+,dq)=\tfrac12f\,d\mu,\qquad
 \mathbb P(S=-,dq)=\tfrac12g\,d\mu,\qquad
 \nu=\operatorname{Law}(q)=m\mu,\quad r=\mathbb E(S\mid q)=d/m.
 \tag{AR3}
\]

The current realization retains the original ordered mark law $w_xw_yG_J(x,y)/C$, one sourced and one vacuum current at $J$, and fair signs on their complete union components. The sign $S$ is the color of the marked component. The observer receives allocations only; the marks and currents remain hidden. AR3 is the credited CC/MR experiment, not a new current coupling.

For a fixed allocation $q$, the agreement graph $H(q)$ keeps exactly those original edges whose endpoints have equal $q$ color. Conditional on $q$, the original spin is the zero-field Ising model at couplings $2J$ on $H(q)$. Its two color domains are independent. Thus

\[
 A_\pm(q)=
 \sum_{\substack{x,y\\q_x=q_y=\pm1}}
 w_xw_yG_{H(q),2J}(x,y),\qquad
 f=2A_+/C,\quad g=2A_-/C,
\]
\[
 m=(A_++A_-)/C,\qquad
 r=(A_+-A_-)/(A_++A_-).
 \tag{AR4}
\]

This posterior is a deterministic function of the observed $q$ and the original model. No component is selected after its hidden source status is disclosed. The formula is an exact computational description, not a proved macroscopic susceptibility imbalance.

At finite nonzero source, $m\ge\sum_xw_x^2/C>0$. GKS gives increasing $f$ and decreasing $g$ in the allocation order; the pinned allocation law is associated. The credited identities are

\[
 \delta=1-\mathbb E_\mu(fg),\qquad
 \mathbb E_\mu m^k\le k!,\qquad
 \mathbb E_\mu m^2\le2-\delta.
 \tag{AR5}
\]

The $2J$ conditional structure in AR4 is a substantive physical input. Association and moment ceilings do not replace it.

## 2. Two budgets on exactly the same reveal tree

Reveal a deterministic finite set of allocations, allowing the next site to depend on earlier observed allocations and an independent policy seed. A deterministic reveal order is sufficient below. Let $\mathcal F_t$ contain the observation history before a query. Conditional expectations in this section, unless marked $\nu$, are under the original unweighted $\mu$:

\[
 f_t=\mathbb E_\mu(f\mid\mathcal F_t),\quad
 g_t=\mathbb E_\mu(g\mid\mathcal F_t),\quad
 m_t=(f_t+g_t)/2,\quad d_t=(f_t-g_t)/2,\quad
 r_t=d_t/m_t.
 \tag{AR6}
\]

The density of the history under the actual sign/output law relative to its $\mu$ law is $m_t$, so $r_t=\mathbb E_\nu(S\mid\mathcal F_t)$. Let $p_t$ be the $\mu$ probability that the queried allocation is plus. Denote its two child values by superscripts $+$ and $-$ and write $\Delta f=f_t^+-f_t^-$, and likewise for $g,m,d$. Pinned association implies

\[
 \Delta f\ge0,\quad \Delta g\le0,\qquad
 c_t=-p_t(1-p_t)\Delta f\,\Delta g
 =p_t(1-p_t)\bigl[(\Delta d)^2-(\Delta m)^2\bigr]\ge0.
 \tag{AR7}
\]

This $c_t$ is precisely the simultaneous-response increment in the peer query-bridge theorem. Telescoping conditional products gives, for a terminal finite observation $K$,

\[
 \mathbb E_\mu\sum_{t<T}c_t
 =1-\mathbb E_\mu(f_Kg_K)=:\delta_K,\qquad
 0\le\delta_K\le\delta.
 \tag{AR8}
\]

For a complete finite-graph reveal, $\delta_K=\delta$. An adaptive finite decision tree has the same telescoping identity for its actual terminal sigma-field. The finite deterministic set is retained when comparing with MR/MS.

Define the unnormalized information increment

\[
 i_t=
 p_t\frac{(d_t^+)^2}{m_t^+}
 +(1-p_t)\frac{(d_t^-)^2}{m_t^-}
 -\frac{d_t^2}{m_t}.
 \tag{AR9}
\]

It is expressed under the same $\mu$ history as $c_t$. Bayes' formula gives the actual next-bit probability

\[
 p_t^\nu=p_t\,m_t^+/m_t.
 \tag{AR10}
\]

Consequently

\[
 i_t=m_t\,
 \mathbb E_\nu(r_{t+1}^2-r_t^2\mid\mathcal F_t)\ge0,\qquad
 \mathbb E_\mu\sum_{t<T}i_t
 =\mathbb E_{\nu_K}r_K^2=:\Theta_K^{\rm all}.
 \tag{AR11}
\]

The last quantity is optimal explained sign variance over all functions of the finite allocation observation. It is distinguished from LO's linear $\Theta_a$; $\Theta_a\le\Theta_K^{\rm all}$. The conditional $\nu$ variance increment is $i_t/m_t$, not $i_t$. The factor $m_t$ cannot be silently moved to a different transcript law.

A two-point variance calculation proves

\[
 i_t=
 \frac{p_t(1-p_t)m_t}{m_t^+m_t^-}
       (\Delta d-r_t\Delta m)^2.
 \tag{AR12}
\]

Indeed AR9 equals $p_t(1-p_t)(d_t^+m_t^--d_t^-m_t^+)^2/(m_tm_t^+m_t^-)$. The cross difference is $m_t\Delta d-d_t\Delta m$, giving AR12.

The exact square identity

\[
 (\Delta d-r\Delta m)^2
 =(1-r^2)\bigl[(\Delta d)^2-(\Delta m)^2\bigr]
 +(r\Delta d-\Delta m)^2
\]

now yields the new decomposition

\[
 \boxed{
 i_t=
 \frac{m_t(1-r_t^2)}{m_t^+m_t^-}\,c_t
 +\mathcal E_t,\qquad
 \mathcal E_t=
 \frac{p_t(1-p_t)m_t}{m_t^+m_t^-}
       (r_t\Delta d-\Delta m)^2\ge0.}
 \tag{AR13}
\]

All coefficients are evaluated on the original history, before the queried outcome. Summing gives an exact actual-law recovery budget

\[
 \boxed{
 \Theta_K^{\rm all}
 =\mathbb E_\mu\sum_{t<T}
      \frac{m_t(1-r_t^2)}{m_t^+m_t^-}c_t
  +\mathbb E_\mu\sum_{t<T}\mathcal E_t.}
 \tag{AR14}
\]

The name posterior-normalization residual is deliberate. $\mathcal E_t$ is not the variance increment of $m_t$. Even if $\Delta m=0$, it can be positive because $r_t\ne0$. If $m\equiv1$, AR13 reduces to $i_t=c_t=(1-r_t^2)c_t+r_t^2c_t$. At the first deterministic query, global color symmetry gives $m_t=1$, $r_t=0$ and $\Delta m=0$, so $i_t=c_t$ and the residual vanishes. This is consistent with the predecessor's first-query square; it does not justify deleting later terms.

Equation AR14 alone does not furnish a useful positive critical lower bound. Its first summand is a weighted version of the fourth deficit already being sought, and its second needs an actual-law estimate. Finite energy controls $p_t$, not either response slope or the residual square.

## 3. The actual agreement-domain structure does not pay the square pointwise

Consider four vertices $a,v,b,c$, edges $av,vb$, and an isolated vertex $c$. Both edges have original $\tanh J=1/3$. Take

\[
 w_a=w_b=w_c=1,\quad w_v=0,\qquad
 C=3+2(1/3)^2=29/9.
 \tag{AR15}
\]

After the positive-probability history $q_a=q_b=+$ and $q_c=-$, query $q_v$. This is an ordinary deterministic allocation reveal, with no current or mark information. Put $u=\tanh(2J)=3/5$. Under $q_v=-$, the plus source spins $a,b$ are disconnected; under $q_v=+$, their $2J$ correlation is $u^2=9/25$. The minus source remains the isolated spin at $c$. Thus

\[
 (A_+^-,A_-^-)=(2,1),\qquad
 (A_+^+,A_-^+)=(68/25,1),
\]
\[
 \Delta f=36/(25C)>0,\qquad \Delta g=0.
 \tag{AR16}
\]

The allocation weight of the plus child relative to the minus child is $\cosh^2(2J)=25/16$, by the exact agreement-graph partition function. Therefore

\[
 p_t=25/41,\qquad
 r_t^-=1/3,\quad r_t^+=43/93,\quad
 r_t=59/141,\quad p_t^\nu=31/47.
 \tag{AR17}
\]

The original deficit increment is zero, but the actual posterior changes. Equations AR9–AR13 give

\[
 \boxed{
 c_t=0,\qquad
 i_t=\mathcal E_t=\frac{6912}{1732373}>0.}
 \tag{AR18}
\]

The normalization in AR18 concerns the conditional $\mu$ history. The corresponding conditional sign-law variance gain is $i_t/m_t$, with $m_t=1269/1189$; the history probability is not replaced by one when summing an annealed budget.

This failure persists with strictly positive source coefficients. Set $w_v=\varepsilon>0$ while keeping the graph and all other weights fixed. The original variance is

\[
 C_\varepsilon=29/9+\tfrac43\varepsilon+\varepsilon^2.
\]

The base allocation probability $p_t$ is unchanged because $\mu$ does not depend on the source. The conditional variances become

\[
 A_+^-=2,\quad A_-^-=1+\varepsilon^2,\qquad
 A_+^+=68/25+\tfrac{12}{5}\varepsilon+\varepsilon^2,\quad
 A_-^+=1.
 \tag{AR19}
\]

Hence $\Delta g=-2\varepsilon^2/C_\varepsilon$, $\Delta f\to36/(25C)>0$, and $c_t=O(\varepsilon^2)>0$, while $i_t,\mathcal E_t$ converge to AR18. Every spin configuration has positive probability, and all couplings, graph size and base finite-energy constants remain fixed. Therefore

\[
 \boxed{
 \text{No constant depending only on this graph and its couplings can ensure }
 i_t\le Kc_t\text{ or }\mathcal E_t\le Kc_t
 \text{ for every strictly positive source and history}.}
 \tag{AR20}
\]

This is a genuine finite Ising calculation using AR4, not an arbitrary likelihood example. Its scope is limited. The graph is not the critical cubic lattice, its source family is not the prescribed growing Gaussian profile, and the conditioning history is not an annealed critical counterexample. AR20 leaves open inequalities using the actual Gaussian source shape, averaging over histories, a paid additional response term, or a critical-scale capture estimate. It rules out the particular source-uniform pointwise payment attempted here.

## 4. Finite energy and density moments alone leave a surviving residual

The following comparison experiment is **not a physical Ising source**. It isolates why AR20 cannot be repaired merely by association, finite energy and the MR density budgets.

For integer $k\ge1$, set $s=2^{-k}$. Let $b=b_k$ be the smallest positive integer such that $(1-s)^b\le1/2$. Partition $kb$ independent fair allocation bits into $b$ disjoint blocks of $k$ bits. Let $A$ mean that at least one block is entirely plus; let $B$ mean that at least one block is entirely minus. Then $B(q)=A(-q)$. Put

\[
 p=\mu(A)=\mu(B)=1-(1-s)^b,\qquad
 j=\mu(A\cap B)=1-2(1-s)^b+(1-2s)^b,
\]
\[
 f_0=\mathbf1_A/p,\quad g_0=\mathbf1_B/p,\qquad
 D_k=1-\mathbb E(f_0g_0)
 =\frac{(1-s)^{2b}-(1-2s)^b}{p^2}.
 \tag{AR21}
\]

Minimality gives

\[
 \tfrac12\le p<\tfrac{1+s}{2},\qquad b\le1/s,\qquad
 0<D_k\le4bs^2\le4s.
 \tag{AR22}
\]

For the middle bound, $(1-s)^{1/s}<1/2$ at these reciprocal-integer values: equivalently $(1+1/(n-1))^n>2$ for $n=1/s\ge2$, already by the first two binomial terms. For the deficit bound use $x^b-y^b\le b(x-y)$ for $0\le y\le x\le1$, with $x=(1-s)^2$ and $y=1-2s$. Thus $p\to1/2$ and $D_k\to0$.

Fix $0<\alpha<1$ once and for all and dilute the densities:

\[
 f_\alpha=1-\alpha+\alpha f_0,\qquad
 g_\alpha=1-\alpha+\alpha g_0,\quad
 m_\alpha=(f_\alpha+g_\alpha)/2,\quad
 d_\alpha=(f_\alpha-g_\alpha)/2.
 \tag{AR23}
\]

They define a fair sign experiment as in AR3, but have no asserted representation by $X=w\cdot\sigma$ or by AR4. Their deficit is

\[
 D_{k,\alpha}=1-\mathbb E(f_\alpha g_\alpha)=\alpha^2D_k\longrightarrow0.
 \tag{AR24}
\]

The base $\mu$ is product, so every allocation pin preserves association and every unrevealed bit has $\mu$ query probability $1/2$. Increasing/decreasing density directions and global color symmetry are exact. Also

\[
 1-\alpha\le f_\alpha,g_\alpha,m_\alpha\le1+\alpha.
 \tag{AR25}
\]

Conditional expectations inherit these bounds. At any history of any allocation-only query policy, the mixture query probability is $m_t^+/(m_t^++m_t^-)$ and therefore belongs to

\[
 \left[(1-\alpha)/2,\ (1+\alpha)/2\right].
 \tag{AR26}
\]

This verifies uniform finite energy for $\nu$ as well as for $\mu$. No conditional probability has been replaced by an unconditional ratio.

Because each density has mean one and is at most two, for every integer $\ell\ge1$,

\[
 \mathbb E m_\alpha^\ell\le2^{\ell-1}\le\ell!,\qquad
 \mathbb E f_\alpha^\ell,\ \mathbb E g_\alpha^\ell
 \le2^{\ell-1}\le(2\ell-1)!!.
 \tag{AR27}
\]

These bounds also hold for finite-observation conditional densities by Jensen. The nonnegative moment series gives the MR mixture budget $\mathbb E_{\nu_\alpha}e^{\lambda m_\alpha}\le(1-\lambda)^{-2}$ for $0\le\lambda<1$. The sharper second-moment budget holds too: $|d_\alpha|\le\alpha$ and exact algebra give

\[
 \mathbb E m_\alpha^2+D_{k,\alpha}
 =1+\mathbb E d_\alpha^2\le1+\alpha^2\le2.
 \tag{AR28}
\]

Moreover $\mathbb E f_\alpha^2,\mathbb E g_\alpha^2\le2\le3-D_{k,\alpha}$. Opposite monotonicity and product association imply $\mathbb E(f_\alpha^2g_\alpha)\le\mathbb E f_\alpha^2\le2$ and $\mathbb E(f_\alpha^2g_\alpha^2)\le4$, so the convenient mixed upper budgets in query-bridge do not exclude this comparison.

Only $A\triangle B$ contributes to $d_\alpha$. Its probability is $2(p-j)$, its $|d_\alpha|$ is $\alpha/(2p)$, and its $m_\alpha$ is $1-\alpha+\alpha/(2p)$. Therefore

\[
 \boxed{
 \Theta_{k,\alpha}^{\rm all}
 =\mathbb E\frac{d_\alpha^2}{m_\alpha}
 =\frac{\alpha^2(1-p+D_kp)}{2p(1-\alpha)+\alpha}
 \longrightarrow\frac{\alpha^2}{2}>0.}
 \tag{AR29}
\]

All denominators are positive. The coefficient of $c_t$ in AR13 is at most $(1+\alpha)/(1-\alpha)^2$. AR8 and AR24 then imply that its total contribution tends to zero, so every complete reveal of this comparison obeys

\[
 \mathbb E_\mu\sum_t\mathcal E_t\longrightarrow\alpha^2/2.
 \tag{AR30}
\]

The comparison disproves the implication that uniform finite energy, conditional association and the displayed density moment ceilings force the residual or total recoverability to vanish with the deficit. It supplies no physical source, original spin covariance matrix, or critical lattice statement. A successful further payment must use additional original-model structure.

## 5. Actual independent dimers: a separate universal guess fails

The coordinator supplied this finite-model calibration independently of the AR reveal calculation. It is reconstructed here rather than accepted from a numerical fit.

Take $n$ independent dimers, each with original correlation $t=\tanh J\in(0,1)$, and source coefficient one at each of the $2n$ sites. For one dimer $X_j=\sigma_{2j-1}+\sigma_{2j}$,

\[
 \mathbb E X_j^2=2(1+t),\qquad \mathbb E X_j^4=8(1+t).
\]

Fourth cumulants add across independent dimers. Consequently

\[
 \delta_n=\frac{1+3t}{2n(1+t)},\qquad
 k_u=\frac{(\mathbb E X\sigma_u)^2}{C}=\frac{1+t}{2n}.
 \tag{AR31}
\]

In the actual tilted output matrix of MR/MS/LO, different dimers have zero entries because their original two-point function is zero. Each $2$ by $2$ block has diagonal one and off-diagonal

\[
 b_t=t^2+\frac{t-t^2}{n}.
 \tag{AR32}
\]

Indeed $\mathbb E[X_j^2\sigma_{2j-1}\sigma_{2j}]=2(1+t)$, while the other $n-1$ source blocks contribute their variance times $t$. Multiplication by the original factor $G=t$ gives AR32. The constant signal lies in each symmetric block eigenvector, so the exact all-site linear optimum is

\[
 \Theta_{\rm opt}=\frac{(1+t)^2}{2n(1+t^2)+2t-2t^2}.
 \tag{AR33}
\]

For $0<t<1$, $\Theta_{\rm opt}>\delta_n$ exactly when $n>(1+3t)/(2t)$. In particular,

\[
 n=4,\quad t=1/3:\qquad
 \Theta_{\rm opt}=4/21,\quad \delta_n=3/16,\quad
 \Theta_{\rm opt}-\delta_n=1/336.
 \tag{AR34}
\]

This disproves the universal finite-Ising guess $\Theta_{\rm opt}\le\delta$, without changing the observer's output law. It does not disprove $\Theta_{\rm opt}\le C\delta$ for a larger constant, a vanishing modulus as $\delta\to0$, an annealed critical estimate, or LO's bound $(1+\delta)/(3-\delta)$. These dimers are not a critical cubic-lattice counterexample.

## 6. Fixed-source passage and remaining input

For a finite deterministic observation, AR6's densities are conditional expectations of bounded fixed-source replica polynomials. Genuine free-box passage followed by summable source truncation is the finite-observation passage already proved in MR and its peer source theorem. The integrated reveal identities pass at every fixed real Gaussian width $R$. Zero-probability histories are omitted.

For a complete countable allocation reveal at fixed summable source, the peer full-allocation source factorization gives $\delta=1-\mathbb E(fg)$. Bounded martingale convergence of the fixed-source $f_t,g_t$ and boundedness of $r_t$ give $\delta_K\uparrow\delta$ and $\Theta_K^{\rm all}\uparrow\Theta_\infty^{\rm all}$ along finite deterministic exhaustions. The nonnegative summands in AR14 pass by monotone summation. This introduces no simultaneous complete-current-component assumption and no uniform truncation rate as $R\to\infty$.

The actual finite-history obstruction locates a failed estimate: neither $i_t$ nor $\mathcal E_t$ is bounded pointwise by a source-uniform multiple of $c_t$ at fixed couplings. The comparison excludes repairing that step by the listed abstract density budgets alone. Neither statement rejects the entire current-color recovery route. The unresolved task is an averaged original-state estimate for the prescribed Gaussian source, controlling the normalization square or directly supplying a sufficiently informative deterministic allocation statistic with original probabilities retained.

No such estimate is supplied. Fixed pure-power normalization, full-mesh field and moment convergence, positive non-Gaussian amplitude, clustering and the complete Möbius/OS conjunction remain the original obligations.

## 7. Verification and source boundary

The dedicated [checker](../check/allocation_reveal_recovery_batch21.py) uses exact rational arithmetic. Its original spin-law routine and nine graph/26 source fixtures are the unchanged batch 20 RL inputs. It recomputes the source densities from actual replica atoms, then verifies both telescopings and AR13 in ascending and descending deterministic query orders. Nonphysical comparison rows are explicitly separate.

The final author run using uv run --offline python check/allocation_reveal_recovery_batch21.py passed. There were four author invocations of this new checker during drafting: the initial reveal-only draft passed; two intermediate invocations failed on an incorrectly hard-coded local-history calibration fraction; the fourth invocation, at the final code below, passed. The intermediate code/output identities were not frozen or preserved, and are not claimed as reproducible reviewed artifacts. There was exactly one author execution of the final code version. No predecessor checker was rerun.

The final code is 9,950 bytes, Git blob 2c47bfc65caeb5af73e6c6bcceab16a79e7f0f03, SHA256 7b746ee92b876c0bf535411d9bd526c087a67297e81b42a577d4c6c907fcc54c. Its result is 13,717 bytes, Git blob 5132aed2a4087120bba981ec5b5af833c6e15827, SHA256 882296def5e0873e229bb639dfa1929ba48f584e6c23596b2f8785c93c99bd49. The [result](../check/allocation_reveal_recovery_batch21_result.json) records:

| Exact verification | Count |
|---|---:|
| Original physical replica atoms, including three local-history sources | 6,776 |
| Full reveal orders across 26 physical fixtures and 6 comparison cases | 64 |
| Reveal nodes with the decomposition checked | 988 |
| Comparison factorial checks, degrees 1–8 | 48 |
| Comparison mixture conditional finite-energy checks | 1,158 |
| Exact block-parameter inequalities, $k=1,\ldots,10$ | 10 |
| Actual four-vertex local histories, $w_v=0,1/10,1/100$ | 3 |
| Four-dimer original spin atoms | 256 |

The combined reveal tests count 228 zero-$c_t$, positive-$i_t$ nodes; this is not a count of critical or physical counterexamples. The actual four-vertex cases are separately recorded. The dimer check recomputes original moments and matrix entries from 256 spin configurations, not a two-vacuum proxy. During author drafting an incorrect hard-coded calibration fraction was detected and replaced by AR18's value, obtained from both direct replica enumeration and the displayed conditional variances. The frozen final program passes with the corrected exact fraction.

| Direct source | Identity and actual reading scope |
|---|---|
| Unit 3.3.6, work/query-bridge.md | At dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef, Git blob a80f73033dfcb39047a21e33364d5980e2d33ef0, unchanged from the adopted source. Read fully in batch 20; this batch reread normalization, budgets and reveal equations (1)–(26). Equations (3), (5), (12)–(17) supply the actual color source and original deficit reveal. |
| Unit 3.3.6, work/current-color-source.md | At that same snapshot, Git blob bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8; local bytes matched the current tree. Read fully in batch 20 and reread CC1–CC19 this batch. CC8–CC13 give the agreement graph and original marked law; CC14–CC19 give common-density and sign-information scope. |
| This unit, work/marked-sign-recovery-batch20.md | Frozen current v2 SHA256 6b30388557bce77aaa1b0756fe4fea56fd75947d3f52ec098a7452191d742e0a; authored earlier by this author, not a fresh independent review. MR1–MR7 and its fixed-source passage are used unchanged. |
| This unit, work/marked-sign-mmse-batch20.md | Frozen SHA256 7616e0a3ecd7f7edf981a7f8adcfc18e623b5587968d0ac6eada533394a106ae; reread completely this batch. MS1 and MS7–MS8 distinguish full recovery from a linear estimator. |
| This unit, work/linear-overlap-schur-batch20.md | Frozen SHA256 b18e24549ca5a90e589bf7d57b3576de9fa53f5ed97e82d32d1d05667fa81c01; previously read and independently reviewed completely by this author. Its output-matrix optimization is used only for the dimer comparison. |
| This unit RL checker and fixture result | check/replica_recovery_ceiling_batch20.py, Git blob b32b230ce40f1619cb8a1667c424f6c8c75ee56f; result blob 81b775715a53fd186921157c2e722e54f2222309. Complete routine/import behavior and fixture inputs were read in the LO review and reused unchanged. The new checker imports only spin_law. |

The full peer paths in the first two rows begin research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/. The primary HJK proof and the peer's complete ancestral FK/nonpercolation proofs were not freshly opened this batch. Their stated, previously audited consequences are adopted through the named source theorem. The actual reveal decomposition, finite $2J$ obstruction and nonphysical block-event boundary were derived by this author. The dimer formula is credited to the coordinator and independently reconstructed here. The executable is author verification; a nonauthor review must separately bind the frozen proof and evidence.
