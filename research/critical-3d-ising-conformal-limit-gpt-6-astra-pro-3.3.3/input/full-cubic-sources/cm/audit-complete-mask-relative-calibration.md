# Independent intake of the full-strength relative cubic calibration

2026-10-07. Ising 3.3.3. Scratch-only read-only peer audit. Fixed remote commit: 1a3d3e4fae42f2d101a6b576231a76204ea5b7a9 in TheorySwampland/ising-model. No peer or own-unit manuscript/index was changed.

**Conclusion:** the new CM1–CM28 leading-variance argument and the resulting relative calibration are correct at their stated scopes. No mandatory mathematical correction was found. This is a calibration of one scalar cubic addition above the complete original mask-linear projection. Its upper bound is not an upper bound on the complete cubic optimum or complete posterior. Its relative gain statement retains the earlier original Binder lower rate as a genuine input.

## 1. Frozen files and exact reading scope

All files below were fetched at the same fixed commit and their actual UTF-8 bytes were verified by Git blob hashing. Full metadata, including every SHA256, is in source-metadata.json.

| Peer 3.3.2 work file | Git blob | Direct reading in this audit |
|---|---|---|
| complete-mask-relative-calibration.md | 5d294317a0bbc247aebcc3e14108e584c2c64622 | Entire 16,153-byte / 353-line author text, CM1–28 and limiting paragraphs |
| review-complete-mask-relative-calibration.md | 26c5b8b485227400b2f7607ecc891777c56d5586 | Entire 12,735-byte / 165-line review |
| complete-mask-cubic-gain.md | 928d5da185b7ce6eddb3fa32dbb8e68ee253c194 | Entire §§1–5/CG1–25, plus §8/CG34 and the full limiting-order and scope paragraphs |
| bulk-gaussian-reveal-calibration.md | eb575b39fb8f9db4639bf9d0ea74ca6b9e3471cb | BG6–11, including the complete weighted-bubble proof |
| rare-three-site-selfsource-calibration.md | dd00307533bbee8818ddef0743aa6a9aa72fa120 | RT17–27, including the full three-site residual/absent-site calculation |

The accepted CM author has SHA256 c44c03083b21087cbb738d42844ded00d8d49df949ffed6a9e741e17c6e4184f. Its review's disclosed authorship of the earlier CG input is retained as provenance, not treated as evidence for CM correctness. All CM calculations below were independently reconstructed.

This audit does not claim a fresh full audit of every earlier Binder-rate, infrared, susceptibility or random-current primary proof. Their precise retained consequences are stated next. The original-unit susceptibility-growth proof had already been directly reconstructed in this branch's earlier all-scale intake. The full CG/RT authors and reviews are also being independently reviewed by another investigator, separate from this CM intake.

## 2. One actual model and its retained inputs

Let \(w_x=e^{-|x|^2/(2N^2)}\), \(W=\sum w_x\), \(\lambda=(G*w)(0)\), \(V=\sum w_xw_yG(x-y)\), \(a=w/\sqrt V\), \(X=M_a\), \(B=-\kappa_4(X)>0\), \(\gamma=\lambda/W\), and \(r=V/(\lambda W)\). The original full-space mask is independent with
\(t_x=\alpha w_x/\lambda\), \(\pi_x=t_x/(1+t_x)\). In each realized finite mask, \(P_{\mathscr B}\) is projection onto all its spins in the actual original spin law.

The retained estimates are

\[
 c\le r\le1,\quad W\asymp N^3,\quad
 cN^{4/3}\le\lambda\le CN^2,\quad
 \gamma\le CN^{-1},\quad G_I\succeq\eta I.
\tag{MC1}
\]

The finite-energy constant can be \(\eta=\frac12\operatorname{sech}^2(6\beta_c)\). To check this use, split any finite linear combination into the two checkerboard parities and retain the one with at least half its coefficient square mass. Conditional on the complementary parity, its spins are independent and have conditional variance at least \(\operatorname{sech}^2(6\beta_c)\). Total variance proves the lower covariance bound in each finite free box and then on fixed sites. Thus every distinct two-site correlation is at most \(1-\eta\).

The weighted bubble is directly proved from \(G(x)\le C/(1+|x|_\infty)\):
inside an \(N\)-ball about arbitrary \(y\), sum the square over three-dimensional shells with \(w\le1\); outside, bound it by \(CN^{-2}\) and sum \(w\). Consequently

\[
 \sup_y\sum_xw_xG(x-y)^2\le CN,\qquad
 \sum_{x,y}w_xw_yG(x-y)^2\le CNW.
\tag{MC2}
\]

The source potential is maximal at zero, so \(F_w\le\lambda\). Positive-source even-moment pairing bounds give \(EX^4\le3\) and \(EX^6\le15\). These are actual Ising inputs, not an assumed Gaussian law.

The relative signal additionally retains
\(B^{-1}\le N^{3/4}\log(2+N)\)
on one full real-scale tail. CM25, the leading variance result, does not need this Binder bound. CM26 does.

## 3. Uniform conditional good event and inherited signal

CG uses the full-mask event
\(\mathsf G=\{\max_{z\in\mathscr B}\sum_{x\in\mathscr B\setminus z}G(z-x)\le q_0\}\),
\(q_0=1-\eta/2\), without deleting spins. The covariance inverse on it need not have a sign; its absolute row norm is bounded by \(2/\eta\).

The direct CG proof of the three-forced-site estimate is uniform down to arbitrarily small \(\alpha>0\). With \(R=\lceil N^{1/12}\rceil\), a selected root with two selected neighbors within \(R\) is controlled by an ordered local triple. If at most three forced sites are pairwise farther than \(4R\), such a local triple contains at most one of them. The total count is bounded by
\(C(m+3)(\alpha R^3/\lambda)^2\), \(m\le\alpha W/\lambda\).
For a fixed selected root, the random far row has mean at most \(\alpha\), summands at most \(C/R\), and an exponential bound \(e^{-cR}\). Forced far sites contribute at most \(3C/R\). One permitted close neighbor costs at most \(1-\eta\), leaving a fixed margin to the threshold. Sum over unforced roots with their inclusion probabilities, not over the infinite number of possible roots.

Hence the conditional failure probability is

\[
 p_{N,\alpha}\le C(m+3)
 [(\alpha R^3/\lambda)^2+e^{-cR}]
 \le CN^{-1/2}
\tag{MC3}
\]

on one common tail for \(0<\alpha\le\alpha_0\). The non-exponential terms are bounded by
\(C[\alpha^3N^3R^6/\lambda^3+\alpha^2R^6/\lambda^2]\).
No inverse power of \(\alpha\) occurs in this proof.

For the ordered distinct cubic with inverse-probability coefficients, positive fourth-tensor mass outside mutual \(4R\)-separation costs at most \(CR^3/N^3\). The conditional probability bound retains the distant positive tensor mass. Its compensating linear leg outside the triple costs at most \((2\alpha/\eta)B\), because the remaining mask probability converts the absolute inverse bound to a positive source coefficient. When that leg repeats a triple site, the exact identity
\(K_4(i,i,j,k)=2G(i-j)G(i-k)\)
gives total cost \(C\gamma\). Thus the directly read CG18–24 prove

\[
 |b+B|\le(p_{N,\alpha}+2\alpha/\eta)B+C\gamma+CR^3/N^3.
\tag{MC4}
\]

Dividing only at this stage by the inherited Binder lower rate yields CM6,
\(|b/B+1|\le C(\alpha+N^{-1/4}\log(2+N))\).
All thresholds are independent of \(\alpha\). There is no dropped mask-dependent signed inverse.

## 4. Independent-mask expansion fixes the leading constant

Put \(\zeta_i=\xi_i/\pi_i-1\) and
\(\theta_i=a_i^2E\zeta_i^2=\lambda w_i/(\alpha V)\).
Their sum is \(\beta=1/(\alpha r)\), where this auxiliary \(\beta\) is not the physical coupling.

Condition on the spins. Different sets of centered mask variables are orthogonal. In the ordered distinct cubic, the coefficient multiplicities for one, two, three mask-noise indices are \(3,6,6\). After squaring, the spin factors at the corresponding indices cancel. Expanding the remaining positive-source sums and enlarging their index ranges is valid because all resulting even spin moments are nonnegative. The four contributions, including the zero-noise sector, are therefore bounded by

\[
 15,\qquad27\beta,\qquad18\beta^2,\qquad6\beta^3.
\tag{MC5}
\]

Projection contracts inside each mask, and discarding the good indicator increases the bound. Thus \(S\le6\beta^3+18\beta^2+27\beta+15\), or
\(S/(6\beta^3)\le1+C\alpha\).
In particular, the leading constant is six for ordered triples. No condition \(\alpha\gtrsim\gamma\) is used here.

For a lower bound before projection, all cross terms in the square have nonnegative spin expectations. Keep matching unordered triples only. Their coefficient is \(36\), while their observation probability removes one of the two inverse factors at each selected site. For mutual separations greater than \(4R\), (MC3) applies to the original full-mask good event. The omitted Gaussian weight is at most \(CR^3W^2\). Hence

\[
 E[1_{\mathsf G}(U^0)^2]\ge
 6\beta^3(1-p_{N,\alpha})(1-CR^3/W).
\tag{MC6}
\]

This is before projection; its positivity alone would not lower-bound the projected residual. CM correctly subtracts the full projection cost next.

## 5. Exact projection cost and the two strength ranges

Write \(T=\sum_{i\ne j}\xi_i\xi_jc_ic_jG_{ij}\) and
\(h_z=E_\sigma[\sigma_zU^0]\). The ordinary fourth-moment pairing bound, including coincident marks, gives \(0\le h_z\le3F_c(z)T\). On the good event, \(F_c(z)\le2\sup c_i\le C\sqrt\gamma/\alpha\) for every selected \(z\). The covariance lower bound therefore yields

\[
 D=E[1_{\mathsf G}h^TG_{\mathscr B}^{-1}h]
 \le C\gamma\alpha^{-2}E[JT^2].
\tag{MC7}
\]

Classify the two ordered edges in \(T^2\) by the number of distinct endpoints. Four endpoints cost at most \((\sum a_i a_jG_{ij})^2=1\). Three endpoints cost at most \(4\sum_i(a_i^2/\pi_i)F_i^2\le C\gamma/\alpha\), since \(\sum_iw_iF_i^2\le\lambda\). Two endpoints cost at most \(CN^{-2}\alpha^{-2}\) by (MC2). Thus
\(ET^2\le C(1+\gamma/\alpha+N^{-2}\alpha^{-2})\).

For every nonnegative mask monomial \(\xi_A\) appearing here, \(|A|\le4\) and
\(E[J\xi_A]=(|A|+\sum_{x\notin A}\pi_x)E\xi_A\le(m+4)E\xi_A\).
It follows without a retained-event independence assumption that

\[
 \frac D{6\beta^3}
 \le C(\alpha^2+\alpha\gamma)
 (1+\gamma/\alpha+N^{-2}\alpha^{-2})
 \le C[(\alpha+\gamma)^2+N^{-2}(1+\gamma/\alpha)].
\tag{MC8}
\]

For \(\alpha\ge\gamma/N\), this is at most \(C(\alpha^2+N^{-1})\). The identity
\(S=E[1_{\mathsf G}(U^0)^2]-D\),
not an inequality for an arbitrary signed Gram truncation, combines with (MC5–6) to give CM19.

For \(0<\alpha\le\gamma/N\), \(m\le N^{-1}\). Retain exactly the three-site masks. Their residual variance is
\(v_I=1-z_I^TG_I^{-1}z_I\), with \(z_I=(G_{jk},G_{ik},G_{ij})\).
On good triples, its loss is at most \(\eta^{-1}\sum_{\rm pairs}G^2\); on bad triples, one row has two entries summing above \(q_0\), so the same sum is at least \(q_0^2/2\). Hence
\(1-1_{\mathsf G_I}v_I\le C_\eta\sum_{\rm pairs}G^2\).

There is exactly one absent-site product, bounded below by \(1-m\). The selected-site factors \(1+t_i\) are at least one. The weighted residual/good-event loss is at most \(CNW^2\); the difference between \(W^3/6\) and the distinct unordered weight is \(O(W^2)\). Consequently
\(S/(6\beta^3)\ge1-C(N^{-2}+m)\ge1-CN^{-1}\).
Only the variance uses this rare-sector lower bound. The target signal remains the exact full-mask quantity (MC4).

The two intervals meet at \(\gamma/N\) and cover every positive small strength with a common scale threshold. This proves CM25:

\[
 \left|\frac{S}{6r^{-3}\alpha^{-3}}-1\right|
 \le C(\alpha+N^{-1/2}).
\tag{MC9}
\]

## 6. Relative gain, schedules, and limiting order

The mask-conditioned projection makes the exact gain of the stated scalar trial \(b^2/S\). Combining (MC4) and (MC9), after choosing one fixed \(\alpha_0\) and one common \(N_0\) making the variance ratio bounded away from zero, gives

\[
 \left|\frac{6r^{-3}\alpha^{-3}(b^2/S)}{B^2}-1\right|
 \le C(\alpha+N^{-1/4}\log(2+N)).
\tag{MC10}
\]

At fixed small strength the bound retains \(O(\alpha)\), not a vanishing error in \(N\) alone. Every deterministic \(\alpha_N\to0\) has a vanishing error by the simultaneous quantifier. At \(\alpha_N=N^{-1/4}\), the rate is integrable against \(dN/N\), the mean observed count lies between constants times \(N^{3/4}\) and \(N^{17/12}\), and \(\sup c_i\le CN^{-1/4}\). None of these facts identifies a Gaussian observation law.

At each fixed \(N,\alpha\), \(\sum\pi_i<\infty\), the mask is almost surely finite, and its count has all exponential moments. The source is in \(\ell^1\), and \(\sup c_i<\infty\). Thus the raw cubic is dominated by \(C_{N,\alpha}J^3\), and projection contraction gives the required sixth-count domination.

In expanding coupled observation windows, the realized full mask and its good indicator eventually agree exactly with the window versions. Dominated convergence passes the scores and projected norms. The recomputed good indicators or absent-site products are not asserted monotone. Tonelli is used afterward for nonnegative countable sums in the already fixed full-mask law.

The finite-free-box realization first fixes \(N,\alpha\) and an observation window, keeps the original \(V,\lambda,\pi\), passes finite moments and inverses, and removes any target \(\ell^1\) cutoff. The good rule uses the original infinite covariance, so no threshold-continuity assertion is needed. The observation window then grows, before any scale or varying-strength conclusion.

## 7. Relation to FR and TCF, and the remaining gap

FR's frozen scratch bound is a Euclidean squared-response upper bound for every normal-ordered triple, plus a complete-cubic upper bound on covariance-clipped retained masks. It is not a calibration of the CM scalar self-source trial. CM does not subsume that upper bound, while FR does not reproduce CM's relative leading constant or its signal comparison.

The old investigator's TCF scratch concerns the exact first nonzero third-order coefficient of the complete nonlinear mask expansion in a fixed finite observation window. CM instead uses an exactly-three-site sector only to lower-bound its trial variance when the full mask is rare. Its signal is never approximated by that sector. Neither statement controls the high-cardinality remainder of a full posterior expansion uniformly in scale.

CM and CG leave the complete cubic upper bound explicitly open. Their complete linear baseline is important: the lower trial gain transfers to the larger complete cubic and full posterior classes, but its upper bound does not. Neither a small full-posterior deletion cost nor the finite good-event probability alone makes the retained polynomial optimum equal to the original one.

There is a concrete next combination to examine separately: on the CG good event, FR's signed-source Neumann bound can estimate the full original complete cubic residual by \(\|(G_{\mathscr B}-I)F_{\mathscr B}\|^2\). Its Bernoulli expectation has a true repeated-index term. The direct bound is \(\kappa^3\operatorname{Var}X+\beta_{\rm row}\kappa\operatorname{Var}X\), with \(\beta_{\rm row}=\sup_i\sum_{j\ne i}\pi_jG_{ij}^2\), not just the first term. Treating the bad masks by their actual probability may supply an upper bound on a restricted strength interval. This is not a claim proved by CM or a promotion of the present intake to a new theorem.

The original non-Gaussian amplitude, fixed-power normalization, full-law uniqueness and special conformal covariance remain unresolved. The audit found no defect in the new CM calculation and no justification for removing those qualifications.
