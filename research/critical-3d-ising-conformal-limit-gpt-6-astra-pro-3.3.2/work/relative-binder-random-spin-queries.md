# Relative Binder deficit under actual random spin queries

Unit: **Ising 3.3.2**. Batch 85. Authors: root and batch85_energy_bridge. The canonical links the [complete nonauthor review](review-relative-binder-random-spin-queries.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

**Status.** Complete author manuscript frozen for a separate full nonauthor review. The original critical three-dimensional non-Gaussian conformal-limit problem remains open. The result concerns population fourth moments of a precisely specified original-spin sampler, with an explicit variance calibration. It is separate from the complete overlap-posterior budget proved in the companion RS manuscript.

## 1. Original experiment and the result

Let \(\mu\) be a spin-flip-symmetric Ising law, let \(w_x\ge0\) be a nonzero summable source, and retain its actual variance:
\[
 M=\sum_xw_x\sigma_x,\qquad
 W=\sum_xw_x,\qquad C=EM^2>0,\qquad
 X=M/\sqrt C,\qquad B=W/\sqrt C,\qquad b=B^2=W^2/C.
 \tag{SRT1}
\]
Then \(EX=0\), \(EX^2=1\), \(|X|\le B\), and \(b\ge1\). In the original ferromagnetic setting put
\[
 \delta=\frac{3-EX^4}{2}\in[0,1].
 \tag{SRT2}
\]
The upper bound one is Jensen's inequality; the nonnegative bound is the original ferromagnetic fourth-moment inequality. Positive deficits will be assumed in the relative statements.

Draw independent positions \(J_1,\ldots,J_N\) from the prescribed probability
\[
 \pi_x=w_x/W,
\]
independently of the original spins. Query the original signs at those positions and define
\[
 {\cal R}_N=((J_i,\sigma_{J_i}))_{i=1}^N,\qquad
 Z_N=\frac{B}{N}\sum_{i=1}^N\sigma_{J_i},\qquad
 V_N=EZ_N^2=1+\frac{b-1}{N}.
 \tag{SRT3}
\]
A repeated position returns the same physical spin. No resampling of that spin or replacement by an auxiliary Ising law occurs. Query count includes repeated requests; the number of distinct queried sites is at most \(N\).

Let
\[
 \alpha_N=\frac{(N)_4}{N^4},\qquad
 P_N(b)=\frac{12}{N}+\frac{8b-30}{N^2}
                  +\frac{2b^2-8b+18}{N^3},
 \tag{SRT4}
\]
where \((N)_4=N(N-1)(N-2)(N-3)\), so \(\alpha_N=0\) for \(N=1,2,3\). The normalized diagnostic of the sampled variable is
\[
 \delta(Z_N)=\frac{3V_N^2-EZ_N^4}{2V_N^2}.
\]
The exact identity is
\[
 \boxed{\quad
 V_N^2\delta(Z_N)=\alpha_N\delta+\frac12P_N(b).
 \quad}
 \tag{SRT5}
\]

**Relative threshold theorem.** Along any family with
\[
 b\longrightarrow\infty,\qquad 0<\delta\le1,\qquad \delta b\longrightarrow\infty,
 \qquad T=\left(\frac{b^2}{\delta}\right)^{1/3},
 \tag{SRT6}
\]
the uncorrected, variance-calibrated fourth deficit is relatively preserved exactly at the scale
\[
 \boxed{\qquad
 \frac{V_N^2\delta(Z_N)}{\delta}\longrightarrow1
 \quad\Longleftrightarrow\quad
 \frac{N}{T}\longrightarrow\infty.
 \qquad}
 \tag{SRT7}
\]
Here \(T\to\infty\) and \(T/b=(\delta b)^{-1/3}\to0\). At a finite threshold ratio \(N/T\to\lambda\in(0,\infty)\),
\[
 \frac{V_N^2\delta(Z_N)}{\delta}\longrightarrow1+\lambda^{-3};
 \qquad
 \frac{N}{T}\longrightarrow0
 \ \Longrightarrow\
 \frac{V_N^2\delta(Z_N)}{\delta}\longrightarrow\infty.
 \tag{SRT8}
\]
Thus the threshold is sharp for this specific uncorrected relative moment assertion. It is not a reconstruction threshold or a statistical estimation lower bound.

P338 RQ already constructs the actual sampler, computes its conditional risk and its exact fourth moment, and gives an additive Binder error at \(N\asymp b\). Exact bias subtraction is already algebraically available there. The new step combines that original moment identity with the original magnetic-response lower bound of P336 MR/LC, and isolates the necessary and sufficient relative sample scale even when the physical deficit tends to zero.

## 2. Conditional sampler law and exact fourth moment

Write \(S_i=\sigma_{J_i}\). Conditional on the entire spin configuration, the \(S_i\) are independent signs with mean \(M/W=X/B\). Repeated physical sites do not invalidate this statement: the independent objects are the sampled positions conditional on a fixed configuration. The conditional law of the sign vector depends on the configuration only through \(X\); hence conditional on \(X\) it is the product sign law with this mean. The joint record including positions contains more information, but \(Z_N\) is a measurable statistic of that actual record.

Conditional first and second moments give
\[
 E(Z_N\mid X)=X,\qquad
 E(Z_N^2\mid X)=\frac bN+\frac{N-1}{N}X^2,
\]
\[
 E(Z_N-X)^2=\frac{b-1}{N}.
 \tag{SRT9}
\]
These statements hold for a finite source or any nonnegative summable source directly, since \(\pi\) is a countable probability and every sampled sign is bounded.

To obtain the fourth moment, expand the fourth power of the sum of the \(N\) signs and group terms by equal sample indices. Four distinct indices contribute \((N)_4(X/B)^4\). The multiplicity patterns \(2+1+1\) and \(3+1\) contribute respectively \(6(N)_3(X/B)^2\) and \(4(N)_2(X/B)^2\). The patterns \(2+2\) and \(4\) contribute \(3(N)_2\) and \(N\). Multiplication by \(B^4/N^4\) and averaging \(EX^2=1\) yield
\[
 EZ_N^4
 =\alpha_N EX^4+
   \frac{b\{6(N)_3+4(N)_2\}}{N^4}
   +\frac{b^2(3N^2-2N)}{N^4}.
 \tag{SRT10}
\]
This is the exact RQ30 identity, now written in the variance-one convention and with \(b=B^2\).

Since
\[
 \alpha_N=1-\frac6N+\frac{11}{N^2}-\frac6{N^3},
\]
substituting \(EX^4=3-2\delta\) and \(V_N=1+(b-1)/N\) into SRT10 gives
\[
 3V_N^2-EZ_N^4
 =2\alpha_N\delta+
   \frac{12}{N}+\frac{8b-30}{N^2}
       +\frac{2b^2-8b+18}{N^3}.
 \tag{SRT11}
\]
This proves SRT5 without a central limit theorem or an exchange of a limit with a fourth moment.

The sampling bias \(P_N(b)\) is strictly positive for every \(b\ge1\) and integer \(N\ge1\). Indeed
\[
 \partial_bP_N(b)=\frac{8N+4b-8}{N^3}>0,\qquad
 P_N(1)=\frac{2(6N^2-11N+6)}{N^3}>0,
 \tag{SRT12}
\]
the last quadratic having negative discriminant and positive leading coefficient. As a direct boundary check, \(N=1\) gives \(V_1=b\), \(\alpha_1=0\), \(P_1(b)=2b^2\), and \(\delta(Z_1)=1\), independently of the original deficit.

For \(N\ge4\), SRT5 can be inverted exactly:
\[
 \delta=\frac{V_N^2\delta(Z_N)-P_N(b)/2}{\alpha_N}.
 \tag{SRT13}
\]
This population identity is not claimed as a new inversion theorem. The issue in SRT7 is when relative transfer is valid without subtracting that explicit positive bias.

## 3. Sharp relative scale

Under SRT6 put \(h=T/N\). For all sufficiently large \(b\), all three displayed coefficients of \(P_N(b)\) are positive, and
\[
 2b^2-8b+18\ge b^2,\qquad
 \frac{P_N(b)}{\delta}\ge\frac{b^2}{\delta N^3}=h^3.
 \tag{SRT14}
\]
For an upper bound drop the negative terms in SRT4:
\[
 \frac{P_N(b)}{\delta}
 \le
 \frac{12h}{(\delta b)^{2/3}}
 +\frac{8h^2}{(\delta b)^{1/3}}
 +\left(2+\frac{18}{b^2}\right)h^3.
 \tag{SRT15}
\]
Therefore
\[
 P_N(b)=o(\delta)
 \quad\Longleftrightarrow\quad N/T\longrightarrow\infty.
 \tag{SRT16}
\]
The forward implication follows from SRT14; the reverse follows from SRT15 and \(\delta b\to\infty\).

If \(N/T\to\infty\), then \(N\to\infty\), \(\alpha_N\to1\), and SRT5 gives the forward implication in SRT7. For the converse, suppose the left side of SRT7 tends to one. Since \(0\le\alpha_N\le1\), positivity in SRT5 implies that \(P_N(b)/\delta\) is bounded. SRT14 then bounds \(T/N\). Since \(T\to\infty\), this already forces \(N\to\infty\); it is not assumed separately. Thus \(\alpha_N\to1\), and SRT5 forces \(P_N(b)/\delta\to0\). SRT16 proves the reverse implication.

If \(N/T\to\lambda\in(0,\infty)\), the first two contributions in SRT15 vanish, while the exact cubic coefficient in SRT4 gives
\[
 \frac{P_N(b)}{2\delta}\longrightarrow\lambda^{-3}.
\]
Here \(N\to\infty\), so \(\alpha_N\to1\). This proves the finite-window assertion SRT8. If \(N/T\to0\), SRT14 and positivity in SRT5 prove divergence. These conclusions account for every term in the exact bias.

In particular, at \(N/b\to\rho\in(0,\infty)\),
\[
 \frac{\delta(Z_N)}{\delta}
 \longrightarrow\left(\frac{\rho}{1+\rho}\right)^2.
 \tag{SRT17}
\]
The factor arises from the actual variance \(V_N\to1+1/\rho\). Replacing the normalized diagnostic by the unnormalized numerator would lose this factor.

## 4. Application to the original critical Gaussian source

Fix the specified infinite-volume critical free state of the nearest-neighbor cubic Ising model, and every real scale \(R\ge1\). Use exactly
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 M_R=\sum_xw_R(x)\sigma_x,\quad
 C_R=EM_R^2,\quad W_R=\sum_xw_R(x),
\]
\[
 X_R=M_R/\sqrt{C_R},\quad b_R=W_R^2/C_R,\quad
 \delta_R=\frac{3C_R^2-EM_R^4}{2C_R^2},\quad
 m_R=m_c(W_R/C_R).
 \tag{SRT18}
\]
The homogeneous critical magnetization \(m_c(h)\) uses a dimensionless nonnegative field. P336 MR/LC give the following actual original-model input, for all sufficiently large real \(R\):
\[
 b_R\longrightarrow\infty,\qquad
 m_R\longrightarrow0,\qquad
 \delta_R b_R\ge\frac3{4m_R^2}.
 \tag{SRT19}
\]
No assumed power exponent occurs. The all-real-scale infrared upper bound \(C_R=O(R^5)\) and \(W_R\asymp R^3\) imply \(b_R\to\infty\). Divergent critical susceptibility gives \(W_R/C_R\to0\), and published critical magnetic continuity then gives \(m_R\to0\). The quantitative inequality is LC11, based on MR's positive-real-source Lee--Yang response and homogeneous-field domination.

The immediate MR/LC proofs were read completely. In their proof, finite free boxes and finite positive real source weights are handled first; the complete summable Gaussian source is restored at each fixed real \(R\), and only then is \(R\) sent to infinity. We retain that state, source and order. The scalar sampling calculation itself applies directly to the full countable \(\pi_R=w_R/W_R\).

SRT19 proves the required \(\delta_Rb_R\to\infty\), even if \(\delta_R\to0\), so SRT7 applies to the original model. It also bounds its relative threshold by
\[
 T_R=\left(\frac{b_R^2}{\delta_R}\right)^{1/3}
 \le \left(\frac43\right)^{1/3}b_Rm_R^{2/3}
 =o(b_R).
 \tag{SRT20}
\]
This is an upper bound on the threshold; it is not an identification of a magnetization exponent.

When \(N_R/b_R\) stays in a fixed compact subset of \((0,\infty)\), the exact bias satisfies
\[
 \frac{P_{N_R}(b_R)}{\delta_R}
 =O\!\left(\frac1{\delta_Rb_R}\right)=O(m_R^2).
\]
Consequently the finite variance and distinct-index factor remain explicit:
\[
 \frac{\delta(Z_{N_R})}{\delta_R}
 =
 \frac{\alpha_{N_R}}{[1+(b_R-1)/N_R]^2}
 \,[1+O(m_R^2)].
 \tag{SRT21}
\]
If \(N_R/b_R\to\rho>0\), this proves SRT17 in the original critical model. No convergence rate for \(N_R/b_R\to\rho\) or for the magnetic modulus is inserted. P338 RQ31 gives an additive error at this scale; SRT19 is what makes this an original relative statement.

## 5. Fewer-than-\(b_R\) queries and the reconstruction distinction

Choose any fixed \(0<\gamma<2/3\) and the deterministic theoretical budget
\[
 N_R=\left\lceil b_Rm_R^\gamma\right\rceil.
 \tag{SRT22}
\]
This depends on deterministic original-model quantities, not on observed spin values or an unknown external magnetic parameter. The source and record remain those of SRT3.

Both \(N_R=o(b_R)\) and \(N_R\to\infty\) hold. To see the latter without an unstated rate, SRT19 and \(\delta_R\le1\) give
\[
 m_R^2\ge\frac3{4b_R},\qquad
 b_Rm_R^\gamma\ge
 \left(\frac34\right)^{\gamma/2}b_R^{1-\gamma/2}
 \longrightarrow\infty.
\]
Combining SRT20 and SRT22 also gives \(N_R/T_R\to\infty\).

More quantitatively, SRT4, \(N_R\ge b_Rm_R^\gamma\), and SRT19 give
\[
 0\le\frac{P_{N_R}(b_R)}{2\delta_R}
 \le
 O(m_R^{2-\gamma})+
 O(m_R^{2-2\gamma})+
 O(m_R^{2-3\gamma})
 =O(m_R^{2-3\gamma}).
\]
Also \(1-\alpha_{N_R}\le6/N_R=O(m_R^{2-\gamma})\) for large \(R\). Thus
\[
 \boxed{\quad
 \frac{V_{N_R}^2\delta(Z_{N_R})}{\delta_R}
 =1+O(m_R^{2-3\gamma}),
 \qquad N_R=o(b_R).
 \quad}
 \tag{SRT23}
\]
All these are population moments under the same original spins and actual independent sampling marks.

The corresponding normalized diagnostic and reconstruction error behave differently:
\[
 V_{N_R}\sim m_R^{-\gamma},\qquad
 \frac{\delta(Z_{N_R})}{\delta_R}\sim m_R^{2\gamma}\longrightarrow0,
 \qquad
 E(Z_{N_R}-X_R)^2=\frac{b_R-1}{N_R}
                 \sim m_R^{-\gamma}\longrightarrow\infty.
 \tag{SRT24}
\]
The first two assertions use SRT23 and \(N_R/(b_Rm_R^\gamma)\to1\); the last is the exact SRT9 risk. Thus calibration of this fourth-cumulant numerator below the reconstruction count does not reconstruct the normalized original field. It is consistent with the original small-query obstruction in P338 CR and the \(N\gg b\) reconstruction theorem in RQ.

Nor does SRT23 provide a uniform sample complexity for estimating a small fourth-cumulant numerator from independent runs. That would require control of the estimation noise of a difference of moments. No such statistical assertion is made here.

## 6. The same original finite-domain laws

The statement also respects the finite domains already present in P336 MR/LC. Fix \(0<\eta<1\). At each real \(R\), let \(S\) be a nonempty finite free induced domain and define its own
\[
 W_S=\sum_{x\in S}w_R(x),\quad
 C_S=E_S\left(\sum_{x\in S}w_R(x)\sigma_x\right)^2,\quad
 b_S=W_S^2/C_S,\quad
 r_S=C_S/C_R,
\]
with its own variance-normalized \(X_S\) and deficit \(\delta_S\). All expectations \(E_S\) use the ordinary free Ising law on this actual domain. Condition on the domain before sampling \(\pi_{S,x}=w_R(x)/W_S\).

Write \(\lambda_R=E(M_R\sigma_0)\) and \(a_R=C_R/(\lambda_RW_R)\). The Gaussian envelope in LC12 gives
\[
 F_R(x)\le\lambda_R,\qquad \vartheta_0\le a_R\le1.
\]
Ordinary ferromagnetic comparison gives \(C_S\le\lambda_RW_S\), hence \(W_S/W_R\ge r_Sa_R\). Together with \(W_S\le W_R\),
\[
 r_Sa_R^2b_R\le b_S\le b_R/r_S.
 \tag{SRT25}
\]
LC10 also gives, for all sufficiently large real \(R\), uniformly over these domains,
\[
 \delta_S\ge\frac{3C_S}{4m_R^2W_R^2},
 \qquad
 \delta_Sb_S\ge\frac3{4m_R^2}
                    \left(\frac{W_S}{W_R}\right)^2
             \ge\frac{3r_S^2a_R^2}{4m_R^2}.
 \tag{SRT26}
\]
Thus the hypotheses \(b_S\to\infty\) and \(\delta_Sb_S\to\infty\) hold uniformly over \(r_S\ge\eta\) for this fixed \(0<\eta<1\).

The exact moment identity SRT5 applies with \(b_S,\delta_S,V_{S,N}\). Here \(\delta_S(Z_N)\) uses the joint law of that domain's free spins and its independent sampling marks, and \(V_{S,N}\) is its own second moment. Its sharp threshold is \(T_S=(b_S^2/\delta_S)^{1/3}\). The choice
\[
 N_S=\lceil b_Sm_R^\gamma\rceil,\qquad 0<\gamma<2/3,
\]
is uniformly \(o(b_S)\), tends to infinity uniformly on \(r_S\ge\eta\), and gives
\[
 \frac{V_{S,N_S}^2\delta_S(Z_{N_S})}{\delta_S}
 =1+O_\eta(m_R^{2-3\gamma}).
 \tag{SRT27}
\]
The proof is exactly the three-term bound in Section 5, now using
\(1/(\delta_Sb_S)\le4m_R^2/(3\eta^2\vartheta_0^2)\).
No original variance is substituted for \(C_S\), and \(W_S\) is not replaced by \(W_R\).

For the actual one-vacuum-current six-face domain \(S_n\) of MR2--MR4, its adopted probability of nonretention is
\[
 {\bf P}^{\varnothing}(r_{S_n}<\eta)
 \le\frac{KR}{(1-\eta)n},\qquad n\ge8R.
 \tag{SRT28}
\]
Conditional on every retaining domain, SRT27 is a statement about that domain's free-spin population moments. If \(n(R)/R\to\infty\), the probability of failing this conditional conclusion tends to zero. This does not identify the free-spin sampler with an NS source-current transcript, and it is not the Binder diagnostic of a mixture over domains. The dependence of \(N_S\) and \(\pi_S\) on an independent domain is conditioned on before spin sampling.

## 7. Unpaid implications and source record

The positive sampling bias is explicit. A positive diagnostic of \(Z_N\) alone does not prove a positive diagnostic of \(X\): SRT5 has \(P_N(b)>0\), and the one-query boundary has diagnostic one regardless of the original fourth moment. Exact inversion, where available, is an algebraic population identity. The original positive Binder floor remains unpaid.

The new sharp threshold concerns uncorrected relative preservation of the variance-calibrated fourth deficit. It does not imply convergence of the sampled field, efficient recovery of individual original configurations, a positive posterior-energy certificate, or a transfer from a current likelihood score. The separate RS theorem uses two independent original replicas and q-only records; this manuscript uses one original replica and independently sampled raw spins. Their records and source normalizations are not interchanged.

The original target still requires a non-Gaussian scaling law with a fixed exponent and amplitude along the full real mesh, the appropriate mixed moments, and the full OS/Möbius conclusions. None follows solely from \(\delta_Rb_R\to\infty\) or SRT23.

All repository reads below are at actual main 2b63a3ed6ada2947a7ee7d42574695effad34a52. Each immediate main proof was read completely. Whole-body identity is evidence of source identity, not an additional independent mathematical review.

| Source | Actual blob | UTF-8 bytes / LF | Adopted or comparison scope |
|---|---|---:|---|
| P338 [RQ](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/random-query-reconstruction-batch-08.md) | 121f51176169b4e4bd2b71b1672325723e89450c | 24,846 / 559 | Complete; exact original sampler, conditional law, fourth moment RQ30 and additive RQ31 |
| P336 [MR](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-spatial-magnetic-response.md) | 656b67288e43c8fc86d6941276f735e669c8e25b | 24,531 / 398 | Complete; original Gaussian magnetic modulus, all-real-scale free-box passage and actual domain law |
| P336 [LC](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-relative-deficit-capture.md) | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 | 24,714 / 398 | Complete; explicit \(\delta b\) bound and domain-uniform Gaussian envelope |
| P338 [CR](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/capacity-record-batch-08.md) | eac5731fcb202449c40567d92f5c63c61cf6dfb1 | 29,349 / 688 | Complete; original query-count obstruction, comparison only |
| P336 [LC review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch15-relative-deficit-capture-review.md) | 7e994e300933639d36f3e24ab14146bbbbc5c3b8 | 35,023 / 362 | Complete; immediate source and quantifier boundaries |

RQ's profile-level critical-count presentation uses its stated compact source. The conditional sampler and moment derivation require only the nonnegative summable source, its full mass and its variance normalization, as proved directly in Sections 1--2 here. Thus the application to MR/LC's Gaussian source is explicit rather than a silent profile substitution. RQ already credits earlier sparse-reconstruction work of Galicza--Pete; neither the basic inverse-correlation sampler nor its exact moment inversion is claimed as a new literature result.

The primary critical-continuity source was also opened: the [Aizenman--Duminil-Copin--Sidoravicius author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf), dated 20 February 2014. Actual read scope was its introduction, field convention and decreasing-field limit, Theorem 1.2 and nearest-neighbor reflection-positive applications in Corollaries 1.4--1.5, displayed lines 0--450, not its complete 33-page proof. The external field in that convention is multiplied by \(\beta\); it corresponds to the present dimensionless field divided by \(\beta_c\). No quantitative critical magnetic modulus is extracted from that theorem.

The branch reconstructed the exact polynomial from RQ's fourth-moment partitions and combined it with LC's original quantitative modulus. Root independently checked the combinatorics and supplied the sharp \(N/T\) equivalence and threshold-window sharpening; the branch checked its necessity and the explicit fewer-than-\(b_R\) schedule. Root and branch are both authors, not independent reviewers. No mathematical program, enumeration, symbolic test or simulation was run. Code was used only for actual source retrieval and complete text identity. The entire frozen manuscript requires separate full nonauthor review before it is a batch premise. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 1a5779f3449b3c62a553c126f244b083e70fc0db and fully read back at 2026-10-09 08:11:04 UTC. Its separately actual complete raw-review prefix is 247e9e050a581f670991b5640481ad1a94a196bc, 21731 B /206 literal LF, SHA-256 96bc3df389b716c93ec2736970a1f06b495e5314615c23962fcee600a43d9c40, read back at 2026-10-09 08:23:46 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
