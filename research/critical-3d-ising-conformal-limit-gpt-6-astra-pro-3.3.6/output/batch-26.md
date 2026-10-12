# Batch 26: an explicit ordinary-blue radius and a stronger reveal error

Unit **Ising 3.3.6**, 2026-10-12 UTC. This continues [verified B25](../msg/publication-batch25.json) in the same prescribed critical nearest-neighbor free state. The original non-Gaussian conformal scaling-limit proposition remains **OPEN**. The new quantitative conclusion concerns a finite observation radius and its error; it does not supply a positive macroscopic fourth-deficit amount.

## 1. The actual blue law now has an explicit tail

The [complete BT proof](../work/batch26-ordinary-blue-logarithmic-tail.md) uses two independent ordinary zero-field critical replicas and the original disagreement-blue coins of parameter \(1-e^{-4\beta_c}\). It integrates the hidden variables before invoking the credited marginal finite-energy bound. It does not replace this law by a source-current mixture or by ordinary single-replica FK.

Write \(B_r=[-r,r]^3\cap\mathbb Z^3\), \(\partial B_r=B_r\setminus B_{r-1}\), and
\[
 \theta_R=\mathsf P(0\leftrightarrow\partial B_R).
\]
The only probabilistic inputs to BT's geometry are stationarity, the full-outside finite-energy inequality with its fixed constant \(\epsilon>0\), and the distinct-vertex comparison
\[
 \mathsf P(x\leftrightarrow y)
 \le \frac{G_c(x-y)}2
 \le \frac{C_{\mathrm{IR}}}{2(1+\lVert x-y\rVert_\infty)}.
\]
The ordinary diagonal is one. Neither ergodicity nor strong FKG of blue edges is assumed. The [source ledger](../input/batch26-blue-tail-ledger.md) credits the original Defect marginal construction and fixes the exact noncircular connection comparison.

BT first proves a deterministic surface bound on vertices whose removal leaves three **globally distinct** components reaching distance \(r\). One finite tree spanning all shell terminals simultaneously contains every such branching vertex. Stationarity gives the encounter probability at most \(98/r\). Long marked roots in \(B_s\) either occupy at least three global clusters or satisfy a second-moment bound using the displayed infrared input.

For each fixed triple of exiting gates, a deterministic tree has at most \(9s+1\) vertices. Prescribing its open tree and three gates and closing every other incident edge costs at most \(\epsilon^{60s}\). The outside event is measurable away from that fixed edge set and retains globally distinct tails; no uncharged random surgery or rejoining outside the box is used. This proves BT10:
\[
 \boxed{\quad
 \theta_R\le \frac{A_*}{\sqrt s}
       +\frac{K_*s^6\epsilon^{-60s}}{R-2s},
 \quad 1\le s\le R/4,\quad
 A_*=\sqrt{1+38C_{\mathrm{IR}}},\quad K_*=98\cdot54^3.
 \quad}
\]
Choosing \(s\) proportional to \(\log R\) yields
\[
 \theta_R\le \frac{C_\beta}{\sqrt{\log(2+R)}}.
\]
For the exact GS blue-boundary event, put
\(a_{m,L}=\mathsf P(B_m\leftrightarrow\partial B_L)\) and \(b_m=24m^2+2\). A first-hit surface union gives
\[
 a_{m,L}\le b_m\theta_{L-m}.
\]
Every desired \(0<\eta<1\) therefore has the following explicit radius from BT13:
\[
 s=\max\{1,\lceil4A_*^2b_m^2/\eta^2\rceil\},\qquad
 \mathscr R(m,\eta)=
 \left\lceil\max\left\{4s,\,
 2s+\frac{2K_*b_m}{\eta}s^6\epsilon^{-60s}\right\}\right\rceil.
\]
Then \(L\ge m+\mathscr R(m,\eta)\) implies \(a_{m,L}\le\eta\). These are fixed model constants and explicit integer operations. The radius can be extremely large; no polynomial outer radius or power-law arm tail is claimed.

## 2. Entropy improves the source-normalized observation error

The [complete EG proof](../work/batch26-entropy-spatial-reveal.md) starts from the already accepted [GS](../work/batch25-gaussian-domain-reveal.md), with its original full Gaussian source, zero-field variance \(C\), source field \(h=u/\sqrt C\), domain \(D\), and actual finite membership observation \(D\cap B_L\). EG does not use BT as a premise.

Let \(F\) be the full conditional disagreement-source variance, \(F_{m,L}\) its free induced-domain truncation, \(T_h\) the actual complementary source mean, and
\[
 A=-\operatorname{Cov}(F,T_h),\qquad
 A_L=-\operatorname{Cov}\bigl(E(F\mid D\cap B_L),
                            E(T_h\mid D\cap B_L)\bigr).
\]
The complete GS reveal gives \(0\le A_L\le A\). Define
\[
 \Theta(a,u)=\exp\!\left[-\bigl(\sqrt{\log(1/a)}-u\bigr)_+^2\right],
 \qquad \Theta(0,u)=0,
\]
and the monotone error functions
\[
 \begin{split}
 \omega(p)&=\min\left\{\frac12,\frac{\sqrt3}{2}\sqrt p,
                      2p[1+\log(1/p)]\right\},\quad \omega(0)=0,\\
 \gamma&=\frac{C-C_m}{2C},\qquad
 b=\min\{\gamma+\omega(\Theta(a_{m,L},u)),\tfrac12\},\\
 g(b)&=b\sqrt{\log\frac{3}{4b^2}},\qquad g(0)=0.
 \end{split}
\]
Here \(C_m\) is the original infinite-state variance of the source restricted to \(B_m\); it is not the variance in an isolated free cube. EG5 proves, uniformly for the source parameters \(0\le v\le u\),
\[
 \boxed{\qquad \frac{4(A-A_L)}{C^{3/2}}\le8g(b).\qquad}
\]
One may take the minimum with the old GS bound. The improvement is in the small-error order, not an assertion that EG's displayed expression is smaller at every parameter.

Two facts pay this estimate. First, all even source moments imply an exponential moment for the conditional actual cluster mass square. On a blue escape event of probability \(p\), its weighted contribution is at most \(2Cp[1+\log(1/p)]\). Second, the centered complementary reveal residual \(Y\) satisfies the **unconditional** bound \(E e^{sY}\le e^{Cs^2}\) for every real \(s\). For \(H=F-F_{m,L}\ge0\), the density \(H/EH\) has relative entropy at most \(\log[3/(4(EH/C)^2)]\). The entropy inequality then bounds the exact residual covariance \(-EHY\). Conditional sub-Gaussianity and a replacement probability law are not assumed.

With \(m_R(u)=M_R(u/\sqrt C)/\sqrt C\), let \(E(u)=u-m_R(u)\), and let \(E_L\) be the corresponding triangular integral of \(4A_L/C^{3/2}\). The old reciprocal certificate is
\[
 \mathcal C_L(u)=\frac{3E_L(u)}{u^2(u-E_L(u))}
 \le \mathcal F_C(u)\le\delta_R.
\]
EG21–23 retain the actual denominator and prove
\[
 E-E_L\le4u^2g(b),\qquad
 0\le\mathcal F_C-\mathcal C_L
 \le\frac{12(1+\delta_Ru^2/3)^2}{u}g(b)
 \le\frac{12(1+u^2/3)^2}{u}g(b),\quad u>0.
\]
The [EG source ledger](../input/batch26-entropy-reveal-ledger.md) and [full independent review](../msg/batch26-review-entropy-reveal.md) bind all moment, entropy, monotonicity and endpoint steps.

## 3. Combining the two accepted estimates

This section is direct substitution of BT13 into EG25–27, with no added premise. Let \(q=q_R=C_R/W_R^2\), and let \(u_j=2^{j/2}q^{1/8}\) be the complete prior FC grid, with \(U=\max_j u_j\le\sqrt2q^{-1/4}\). For sufficiently small \(q\), choose
\[
 m\ge\max\left\{1,\left\lceil2R\sqrt{\log\frac{4\sqrt2}{q^2}}\right\rceil\right\},
 \qquad
 \eta=\exp\left[-\left(U+\sqrt{3\log(1/q)}\right)^2\right],
 \qquad L\ge m+\mathscr R(m,\eta).
\]
The accepted all-frequency Gaussian source comparison gives \(\gamma\le q^2/2\). BT gives \(a_{m,L}\le\eta\), so the original-variance event transfer gives \(\Theta(a_{m,L},U)\le q^3\). Hence
\[
 b\le \frac{q^2}{2}+2q^3[1+3\log(1/q)]\le q^2
\]
eventually. EG27 now gives
\[
 0\le\max_j\mathcal F_C(u_j)-\max_j\mathcal C_L(u_j)
 \le Kq^{5/4}\sqrt{\log(1/q)}=o(q).
\]
The previously proved original-model \(\delta_R/q_R\to\infty\) and FC grid recovery imply relative recovery of the actual deficit by these finite observations. This closes the previously unspecified choice of a sufficiently large observation radius through an explicit formula. It does not produce a positive lower value for the observation covariance or a positive limit inferior for \(\delta_R\).

The values defining \(A_L\) remain conditional expectations under the actual infinite state. This observation construction alone is therefore not a completed computation in a finite free Ising box. The next investigation first rechecks the stronger existing BC/MR ordinary finite-free variance and deficit interfaces; an initially proposed very large moment-approximation radius may be weaker than those old bounds. Any new finite-volume distribution comparison must address an uncovered conclusion. No prospective result from that investigation is adopted here.

## 4. A finite free-path obstruction to a strong-FKG shortcut

The [SF manuscript](../work/batch26-blue-fkg-boundary.md) checks the exact ordinary blue law on the induced four-vertex free cubic path, at every finite \(\beta>0\). Let \(A,B,C\) be its three consecutive blue indicators and \(t=\tanh\beta\). Independent spin increments and the original blue coins give
\[
 P(A=1)=t/2,\quad P(A=B=1)=t^2/2,\quad
 P(A=B=C=1)=t^3/2,\quad P(A=C=1)=t^2(1+t^2)/4.
\]
All conditioned patterns have positive probability. In particular,
\[
 \boxed{\operatorname{Cov}(A,C\mid B=0)
       =-\frac{t^3(1-t)^2}{2(2-t)^2}<0.}
\]
More directly, the all-other-edge conditional probability satisfies
\[
 P(A=1\mid B=0,C=0)-P(A=1\mid B=0,C=1)
 =\frac{t^2(1-t)}{2(t^2-2t+2)}>0.
\]
This reverses the exact strong-FKG monotonicity required in Duminil-Copin–Ioffe–Velenik (1.2). It rules out that property as a universal statement for ordinary blue marginals on finite free induced cubic graphs. It does not decide the property for the actual infinite critical blue marginal.

SF7 explicitly retains the spin weight left when a boundary blue edge is closed. That weight still depends on the endpoint spins, so closing exterior blue edges cannot simply turn the infinite model into the finite free path. Domain-membership FKG, blue-marginal finite energy and blue-edge strong FKG are distinct assertions. BT is unchanged and never needed the latter assertion. See the [SF source ledger](../input/batch26-blue-fkg-boundary-ledger.md) for the exact primary and source scopes.

## 5. Review, execution and remaining work

All three complete nonauthor reviews are **PASS, with zero mandatory corrections**. Root and the respective authors read and accepted the complete applicable reviews and receipts, retaining the unchanged frozen bodies. The final [formation record](../input/batch26-intake.md) and [exact review records](../input/batch26-review-and-formation.json) bind these identities and role boundaries. No mathematical program, finite enumeration, scan, fit, simulation or old-check rerun supports this batch. Only document copying, hashing and complete remote-tree verification use Python through `uv run`.

All changes are confined to this unit. Existing mathematical bodies, thirteen peer units and shared files are preserved. B25's actual publication and single read-back Forum comment are retained in [its receipt](../msg/publication-batch25.json); this batch's own receipt is produced only after actual publication verification.

The actual positive nonlinear amount, the fixed pure-power normalization and full-mesh random-distribution law, every Schwartz mixed moment, non-Gaussianity, the full specified OS/clustering package, smooth separated kernels with exact Riesz normalization, and full admissible Möbius covariance remain unproved. The program continues by locating the uncovered finite-volume distribution interface and pursuing the original lower-amount and conformal closure questions. An explicit but enormous geometric error radius does not settle those obligations.
