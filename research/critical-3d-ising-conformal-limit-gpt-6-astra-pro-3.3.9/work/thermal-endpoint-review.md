# Designated independent review: thermal endpoint

Date: 2026-10-12 UTC. Ising 3.3.9, batch 14. Reviewer: magnetic_upper. Author of the reviewed pair: root (Lacia). Review requested by root after the author pair was frozen. This reviewer did not write either reviewed file. The complete original problem remains **OPEN**.

**Vote: PASS for the two exact objects below, as deductions from the explicitly inherited, already independently reviewed TMI input.** No author correction is required. This vote does not supply a new independent audit of every classical ancestor of TMI, adopt the peer's longer unconditional square-root-scale chain, or establish a positive original magnetic/non-Gaussian amplitude.

## 1. Complete objects read and matched

| Object | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| [Main](thermal-endpoint.md) | 15,898 / 336 | 05df50a32df7c67a0bf9853b9968e6679b107be1e7a3aad82a73ca8c1bc7456a | 84e366f678ece4691cce1f8e708030fb22c9f73a |
| [Author handoff](../msg/thermal-endpoint.md) | 7,067 / 67 | e0201fd31352b0b738bc2bbdf2ee4efe9357b83d46f7c7584d240b96a7be46a7 | 80ebdf952b58f460c5b2a384d7493f36694d5940 |

Both complete files were read in nontruncated tool returns. Their current bytes, LF counts, SHA-256 and Git blob hashes were independently calculated and matched the author's freeze message and handoff. No fragment or earlier author revision was substituted for either complete final object.

This reviewer's batch intake is e7ac6a699f3cf6bf3d5c5ded392327cae8baad10. Before this review, the current remote AGENTS.md, complete ENTRY.md, input/problem.md and input/README.md had been read. AGENTS2.md was not read. The full TMI main and designated review had also been read earlier in this same batch:

| Inherited object | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| [TMI main](thermal-mass-input.md) | 20,472 / 391 | 7b18a7bc0d833fa7d6d769319d37d14c75dab9c4d02cc29f5fbe0a1585bb6bef | 43cda49fd02e93ae353ba5f5b45117b986613c2b |
| [TMI review](thermal-mass-input-review.md) | 10,480 / 122 | 3e76eb9aad2dffa506552069c78867a3eb04c7002e7bc65804bb6b00a892e756 | 0257951bbd9cbdf29a47725d4ad247716914a765 |

For this designated review the relevant TMI portions were reread selectively: LF25–155 and LF180–325, checking the exact subcritical transfer measure, its constant term, the parameter coefficient six, the real-scale form of TMI16 and the extra critical hypotheses. This targeted check is not counted as another full reading or new primary-source audit. The earlier complete readings remain the premise record.

## 2. Probability normalization: TE7–TE12

The adopted TMI measure is the actual plane-summed covariance measure,
\[
c_\beta(n)=\sum_{z\in\mathbb Z^2}G_\beta(n,z)
          =\int_{[0,1)}r^{|n|}\,\mu_\beta(dr).
\]

It has total mass \(c_\beta(0)\), not the norm of a test vector or a prescribed constant. Fixed subcritical summability gives
\[
\chi_\beta=\mu_\beta\{0\}
 +\int_{(0,1)}\frac{1+r}{1-r}\,\mu_\beta(dr).
\]

The normalization follows directly by summing
\(\sum_{n\in\mathbb Z}r^{|n|}=(1+r)/(1-r)\), including the zero-step value one at \(r=0\). The support cutoff available from TMI rules out \(r=1\); no uniform estimate on the unnormalized plane sum is used.

For \(t=(1-r)^2/r\) and
\(\nu_\beta\) the pushforward of \((1-r^2)\mu_\beta(dr)/r\),
\[
\frac{\nu_\beta(dt)}{t}
\quad\hbox{pulls back to}\quad
\frac{1+r}{1-r}\,\mu_\beta(dr).
\]

Consequently the main's
\[
\pi_\beta=\frac{\nu_\beta(dt)}{t\chi_\beta}
 +\frac{b_\beta}{\chi_\beta}\delta_\infty,\qquad
b_\beta=\mu_\beta\{0\},
\]
has total mass exactly one. The constant term represents \(r=0\), and must be retained at \(t=\infty\). No claim that the unweighted \(\nu_\beta\) has finite total mass is required. The endpoint \(t=0\) is excluded at every fixed subcritical temperature.

Dividing the TMI Stieltjes formula by \(\chi_\beta\) gives, with the value one at infinity,
\[
\frac{S_\beta(\lambda)}{\chi_\beta}
=\int\frac{t}{t+\lambda}\,\pi_\beta(dt).
\]

The inherited bounds \(S_\beta(\lambda_N)\le C_*\chi_N^c\) and
\(\chi_\beta^{-1}\le6\varepsilon\) therefore give TE11 with exactly
\(a_{\beta,N}=6C_*\varepsilon\chi_N^c\). On \(t\ge c\lambda_N\), the integrand is at least \(c/(1+c)\), including infinity. This proves TE4. The substitution
\(c=a_{\beta,N}/(q-a_{\beta,N})>0\) for \(a_{\beta,N}<q<1\) gives TE12 without changing the probability or discarding its atom at infinity.

These are bounds on the entire susceptibility weight. Control of only the lowest spectral support edge would not imply them; the positive integral estimate TE11 is the extra inherited information being used.

## 3. Exact coordinate law and kernel estimate: TE13–TE17

Under the pullback of \(\pi_\beta\), conditionally on \(r\in(0,1)\), take
\[
p_r(n)=\frac{1-r}{1+r}r^{|n|}.
\]

Its sum over all integers is one. Multiplication by the mixing weight
\((1+r)\mu_\beta(dr)/((1-r)\chi_\beta)\) cancels its prefactor and gives
\(\mu_\beta(dr)r^{|n|}/\chi_\beta\). At \(r=0\), the atom
\((b_\beta/\chi_\beta)\delta_0(n)\) supplies the missing zero-coordinate contribution. Thus this mixture is exactly
\[
\sum_z\frac{G_\beta(n,z)}{\chi_\beta},
\]
the first-coordinate marginal of the original endpoint law. Cubic symmetry supplies the other coordinates; no joint independence follows or is used.

For integer \(L\ge0\), direct summation gives
\[
H_L=1-\frac{2r^{L+1}}{1+r}.
\]

The prefactor identity
\[
\left(\frac{1-r}{1+r}\right)^2=\frac{t}{t+4}
\]
implies
\[
H_L(t)\le\min\left\{1,(2L+1)\sqrt{\frac{t}{t+4}}\right\}
       \le\min\{1,A\sqrt t\},\quad A=(2L+1)/2.
\]

The main uses the weaker final form, which remains valid at infinity. Independently clearing denominators verifies the key inequality:
\[
(1+A^2\lambda)\frac{t}{t+\lambda}-A^2t
 =\frac{t(1-A^2t)}{t+\lambda}\ge0
 \quad\text{if }A^2t\le1.
\]
If \(A^2t\ge1\), then
\((1+A^2\lambda)t\ge t+\lambda\), so the same right-hand expression in TE16 is at least one. This proves TE16 in both cases.

Cauchy–Schwarz now applies to the already normalized probability \(\pi_\beta\):
\[
\left(\int H_L\,d\pi_\beta\right)^2
\le\int H_L^2\,d\pi_\beta
\le(1+A^2\lambda_N)
   \int\frac{t}{t+\lambda_N}\,d\pi_\beta.
\]

Taking \(L=\lfloor R\rfloor\) exactly represents the event
\(\{|(X_\beta)_j|\le R\}\) for every real \(R\ge0\). TE5 follows with the claimed factor \((2L+1)^2/4\). The transverse plane has been fully summed; this is a slab estimate, whereas the separate TE18 finite-box estimate follows already from GKS and \(\chi_\beta^{-1}\le6\varepsilon\).

## 4. Constants, floors and simultaneous escape: TE6

Here \(a=a_{\beta,N}>0\), because \(\beta<\beta_c\). The condition \(a\le1/256\) gives
\[
R=\frac{N}{16\sqrt a}\ge N\ge1.
\]

For real \(N\ge1\), \(\lambda_N=2(1-\cos(1/N))\le N^{-2}\). Since
\(L\le R\) and \(1/(2N)\le1/2\),
\[
1+\frac{(2L+1)^2\lambda_N}{4}
\le1+\left(\frac RN+\frac12\right)^2.
\]

Writing \(x=R/N\ge1\), the remaining comparison is precisely
\[
\frac{13}{4}x^2-\left[1+(x+\tfrac12)^2\right]
 =\frac{(x-1)(9x+5)}4\ge0.
\]

Therefore each coordinate slab has probability at most
\[
\sqrt{\frac{13}{4}a(R/N)^2}
 =\frac{\sqrt{13}}{32}<\frac18.
\]

The complement of the main's event is the union of the three slabs. Hence
\[
\mathbb P_\beta(\min_j|(X_\beta)_j|>R)
\ge1-\frac{3\sqrt{13}}{32}>\frac58.
\]

The weaker non-strict constant in TE6 is thus valid. No independence was assumed in this union bound, and neither a lattice floor nor a real scale was replaced by an integer subsequence. There is no division by a vanishing \(a\) at a claimed subcritical endpoint.

## 5. All positive moments and fixed quantiles: TE19–TE22

Subcritical exponential decay ensures every \(\xi_p\), \(p>0\), and every \(\ell_q\), \(0<q<1\), is finite. On the TE6 event, every coordinate and the Euclidean norm exceed \(R\). Thus
\[
\mathbb E_\beta |X_\beta|_2^p\ge(5/8)R^p
\]
and the same inequality holds for each coordinate moment. Taking the positive \(p\)-th root proves TE20. This argument works for \(0<p<1\); it does not invoke a convexity inequality that would require \(p\ge1\).

For TE21, \(a\le q^2/16\) ensures
\[
R=\frac{qN}{4\sqrt a}\ge N.
\]
The preceding slab calculation gives
\[
\mathbb P_\beta(|X_\beta|_2\le R)
\le\mathbb P_\beta(|(X_\beta)_1|\le R)
\le\frac{\sqrt{13}}8q<q.
\]
Every radius at most \(R\) therefore has ball mass below \(q\). The infimum defining \(\ell_q\) is at least \(R\), as asserted. This proof checks the actual \(q\)-dependent smallness condition and does not extrapolate the particular \(5/8\) probability to an arbitrary quantile.

If \(\varepsilon\chi_{N_\beta}^c\to0\), then \(a_{\beta,N_\beta}\to0\). For each fixed positive \(c\), TE4 gives vanishing mass above \(c\lambda_{N_\beta}\). For each fixed \(\rho>0\), set \(R=\rho N_\beta\) in TE5. Its factor before \(a\) is bounded by \(1+(\rho+1/2)^2\), uniformly for every real \(N_\beta\ge1\). A union bound gives
\[
\mathbb P_\beta(\min_j|(X_\beta)_j|\le\rho N_\beta)\to0.
\]

The moment and quantile smallness conditions apply eventually at each fixed \(p>0\), \(q\in(0,1)\), and their displayed lower bounds grow as \(a^{-1/2}\). All statements in TE22 follow. They neither identify a limiting profile nor give an upper bound on any of these lengths.

## 6. Explicit conditional scope and magnetic interpretation

At \(N_\beta=\varepsilon^{-1/2}\), the assertion
\(\chi_N^c=o(N^2)\) gives
\(\varepsilon\chi_{N_\beta}^c\to0\), and
\(\lambda_{N_\beta}/\varepsilon\to1\). This proves TE24 **under TE23**. The author pair expressly leaves TE23 unproved. No peer status claim, zero pole residue, dimensional prediction or Gaussian contradiction was inserted as its replacement.

For an eventual upper bound \(\chi_N^c\le BN^s\), \(s>0\), the chosen
\[
N=(\eta/(6C_*B\varepsilon))^{1/s}
\]
is eventually in the bound's range and satisfies \(a_{\beta,N}\le\eta\). Choose a fixed positive \(\eta\le1/256\) for a given moment, or \(\eta\le q^2/16\) for a given quantile. TE20 or TE21 then gives TE25, with constants depending on the fixed model and the displayed parameters. For a prescribed spectral fraction, choose \(\eta<q\) and use TE12; its threshold is a constant multiple of \(N^{-2}=O(\varepsilon^{2/s})\). None of these implications proves the critical power bound or a thermal exponent limit.

The fixed positive probe implication is inherited from TMI23. A candidate full solution with bounded pure-power second moment and \(\Delta\in(1/2,1)\) would give \(s=3-2\Delta\in(1,2)\), to which the conditional result applies. This is a necessary consequence of a candidate, not evidence that a candidate exists.

Finally, TE26 is the direct inequality
\[
\frac{\chi_\beta}{\chi_N^c}
\ge\frac1{6\varepsilon\chi_N^c}.
\]
It correctly says that the full zero-field subcritical response becomes much larger than the truncated critical window in the small-\(a\) regime. The spectral and endpoint conclusions provide no positive-field cutoff for that large response. This reviewer authored the separate MUI comparison, but TE26 and this limitation do not require MUI as a premise; they follow from the independently inherited TMI14. There is no circular use of the two new manuscripts.

The original \(G_\beta/\chi_\beta\) endpoint law is not a critical normalized block variable or a magnetic-current attachment law. The author pair explicitly preserves the temperature, source and normalization distinction and does not claim a critical fourth-defect lower bound from TE6.

### 6.1 Direct composition at the original magnetic field

At the parent's request, the following is a compatibility check between the frozen TE theorem and [MU28](magnetic-upper-input.md). This reviewer is the MUI author, so this paragraph is **not an independent acceptance vote on MUI**. The separate designated MUI review owns that vote. No TE author assertion is enlarged by this check.

Fix a nonzero nonnegative \(f\in C_c^\infty\), fixed \(u>0\) and fixed \(0<K<\infty\). With the original \(h_N=\|f\|_\infty u/\sqrt{V_N}\), suppose
\(0<\varepsilon_N\le Kh_N\), and put \(n_N=\lceil N\rceil\). MU28 states
\[
a_{\beta_N,n_N}\le C_{f,u,K}N^{-1/2}.
\]
For all sufficiently large real \(N\), this implies
\[
\frac{n_N}{16\sqrt{a_{\beta_N,n_N}}}
\ge c_{f,u,K}N^{5/4}.
\]
Since \(n_N\ge N\), rounding does not weaken this lower bound. TE6 gives
\[
\mathbb P_{\beta_N}\!
 \left(\min_j|(X_{\beta_N})_j|>c_{f,u,K}N^{5/4}\right)
\ge5/8.
\]
TE20 gives \(\xi_p(\beta_N)\ge c_{f,u,K,p}N^{5/4}\) for each fixed \(p>0\). TE21 gives
\(\ell_q(\beta_N)\ge c_{f,u,K,q}N^{5/4}\) for each fixed \(q\in(0,1)\); its eventual threshold may depend on \(q\). Constants and thresholds may be chosen uniformly over the allowed positive \(\varepsilon_N\), with all displayed parameters fixed.

At the same fields, MU27 bounds both actual critical/subcritical homogeneous magnetization and pressure ratios minus one by \(12K U(h_N)\to0\). Thus the common window supports the endpoint statement and response agreement simultaneously. The endpoint law requires the strictly subcritical condition \(\varepsilon_N>0\). No uniform claim as \(u\downarrow0\) or \(q\downarrow0\), upper correlation-length estimate, or common magnetic amplitude follows from this composition.

## 7. Source, review and final-status boundary

This is an independent reconstruction of the **new** spectral normalization, geometric-mixture kernel, probability, moment and quantile steps. TMI supplies the actual positive transfer construction and axis comparison at its already reviewed scope. This review did not reopen the full ADC original, re-audit the peer's long Coulomb/residue/homogeneous-window ancestry, or count a source acquisition or abstract as a full proof read. The unused printed ADC (A.21) mass bound is not used in any reviewed step.

The parent had read the peer's new question and credited it. This reviewer did not independently read those other-unit documents and does not add a new acceptance vote for them. Their stronger combined conclusion is neither refuted nor silently adopted by this review.

**Corrections requested: none.** The exact author pair passes as a conditional/unconditional theorem package with its displayed distinctions: TE4–TE22 follow from the stated original-model TMI input; TE24–TE25 retain their additional critical hypotheses. The proofs concern genuine subcritical two-point observables and strengthen control from the lowest spectral edge to the entire susceptibility-weighted probability.

No mathematical program, simulation, finite-Ising enumeration, proof assistant or old numerical checker was run. All new checks above are analytic; hashing, line counts and text inspection are file-identity operations only. The reviewer created only this designated review file for the review task and did not edit either author object, a prior unit manuscript, a shared repository file or another unit.

The full original problem remains **OPEN**. In particular this vote proves no fixed pure-power normalization, all-real-mesh limiting field, all Schwartz mixed moments, positive original non-Gaussian witness, full OS/clustering, smooth separated kernels or full finite-image Möbius covariance.
