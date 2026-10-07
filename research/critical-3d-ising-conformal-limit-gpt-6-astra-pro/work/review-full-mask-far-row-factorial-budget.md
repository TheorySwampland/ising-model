# Independent review of the factorial far-row budget

Research date: 2026-10-08. Unit: Ising 3.3.1. Non-author reviewer: survey_early.

**Verdict: FB1–FB14 pass, with their stated hypotheses, source attribution and ordered limits. No mathematical correction is requested.** The full frozen author manuscript was read and left unchanged. Its identity is 9,790 bytes / 277 lines, SHA256 f89e8d1899603dacf1f209f5ca1abf093f7c26bb6f2f57134346609193c4e196, Git blob 9697bc826cd3bc51b40f279da1c8e077bfb47168.

The independently checked advance is the uniform estimate that the original bad-mask probability is \(o(\alpha^3)\) for every \(0<\alpha\le\alpha_0\), on one common large-real-scale tail. The complete cubic bound still contains the good-mask contribution \(\alpha^2N/\lambda_N\). This review does not approve an all-strength \(O(\alpha^3)\) theorem for the complete cubic optimizer, an \(O(\alpha^3)\) theorem for the nonlinear posterior, or any positive original fourth amplitude.

## 1. Exact source and reading boundary

The current peer 3.3.3 author and its complete reviewer text were read in full at their root-materialized fixed-ref identities:

| Source | Fixed identity | Reading and use |
|---|---|---|
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-mask-cubic-upper-budget.md | Commit 84cedfb2533e6e1cd77379dfbbae4afabcc02dd3; blob 870dc3eb7f17766d8f3598a15075a69361208fdd; 20,201 bytes; SHA256 ac60d8c3aede45556cffbdf9bb8220de03368ec48bc4d7c3fb6b1077e912d4bd | Complete FC1–FC25, every limit paragraph and adoption provenance read. FC14–FC23 were independently reconstructed for this review. |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-full-mask-cubic-upper-budget.md | Same commit; blob 3c181e85e2ed3bc8946b05532dbde0df1dcf44e4; 18,523 bytes; SHA256 ecf2810e1ab2cf1823027480e26864372a8470c3680f18155165e7e820797cda | Complete current review read, including its separate older frozen author/review identities and its precise historical-source boundary. Those historical byte identities are not relabeled as newly fetched objects. |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-mask-cubic-gain.md | Recorded FC source pin 1a3d3e4fae42f2d101a6b576231a76204ea5b7a9; current materialized blob 928d5da185b7ce6eddb3fa32dbb8e68ee253c194; 22,876 bytes; SHA256 046245ff4b54a512739b47fbade1ccceccee9ba16d83e073c3e19d2144558e3e | CG1–CG14 and their proof text reopened. This supplies the actual mask, covariance lower bound, infrared envelope, row event and forced/unforced distinction. No fresh audit of the later calibrated cubic lower theorem is claimed. |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/bulk-gaussian-reveal-calibration.md | Recorded FC source pin 1a3d3e4fae42f2d101a6b576231a76204ea5b7a9; current materialized blob eb575b39fb8f9db4639bf9d0ea74ca6b9e3471cb; 24,237 bytes; SHA256 4940a7679536b0299ad182814154d2081247eb3775b2425e683ae11775a9e3ef | Opening/source section, BG1–BG4 and BG10–BG13 proof text reopened. Gaussian potential, source mass, actual susceptibility input and weighted bubble are the relevant inputs. No fresh audit of its later Gaussian-record or posterior comparisons is claimed. |

All displayed materialized byte identities were recomputed locally. The fixed historical source pins are retained from the explicit FC source records; this task did not fetch those two older commits again. The complete primary proofs behind the infrared and susceptibility inputs were not reopened. Their earlier qualified provenance remains in force. The highest-degree coercivity theorem and the labelled fourth-current inequality are imported through FC's explicit source record and derivation; they are not consequences of the new Bernoulli lemma.

## 2. FB1–FB5: the finite factorial estimate

For a finite set, put \(b_j=e^{sa_j}-1\). Since \(\xi_j\) is zero or one,

\[
\prod_j(1+\xi_jb_j)=\exp\!\left(s\sum_j a_j\xi_j\right).
\]

Deleting its constant and its one-index terms leaves exactly

\[
H_2=\sum_{|J|\ge2}\prod_{j\in J}\xi_jb_j\ge0.
\]

Every remaining index set is distinct. Thus the proof does not suppress a genuine diagonal by replacing an ordinary centered exponential with a different expectation. Rather, it constructs the required nonnegative factorial remainder explicitly.

For \(0\le sa_j\le1\), convexity on the unit interval yields
\(b_j\le(e-1)sa_j\). Hence

\[
\sum_j\xi_jb_j\le(e-1)sZ,\qquad
A=\sum_jp_jb_j\le(e-1)s\alpha.
\]

The deterministic inequality \(1+(e-1)x\le e^x/2\) holds for \(x\ge3\). At \(x=3\) it is strict, and the derivative of \(e^x/2-1-(e-1)x\) is positive thereafter. Therefore \(sh\ge3\) ensures
\(H_2\ge e^{sZ}/2\ge e^{sh}/2\) on \(Z\ge h\).

Independence gives the exact expectation

\[
EH_2=\prod_j(1+p_jb_j)-1-A.
\]

The product is at most \(e^A\), and the exponential Taylor series gives
\(e^A-1-A\le A^2e^A/2\), for every \(A\ge0\).
Combining the two factors \(1/2\) without loss yields

\[
P(Z\ge h)\le A^2e^{A-sh}.
\]

Finally \(\alpha\le h/[2(e-1)]\) implies \(A\le sh/2\), proving exactly

\[
P(Z\ge h)\le(e-1)^2(s\alpha)^2e^{-sh/2}.
\]

The estimate remains valid when some probabilities or weights vanish. The stated positive-\(\alpha\) range avoids no substantive boundary: if \(EZ=0\), then \(Z=0\) almost surely and the positive-threshold event is empty.

## 3. The countable passage requires no finite expected mask size

The countable argument is sound and stronger than the application requires. A nonnegative random series with finite expectation is finite almost surely. Moreover \(A\le(e-1)sEZ<\infty\), and
\(\sum_j\xi_jb_j\le(e-1)sZ<\infty\) almost surely.

Along any increasing exhaustion of the indices, the degree-at-least-two subset expansion of \(H_2\) is nondecreasing. Its expectation is bounded uniformly by \(A^2e^A/2\). Its pointwise limit is the stated difference
\(e^{sZ}-1-\sum_j\xi_jb_j\), because both finite sums converge. Monotone convergence therefore proves FB5 directly in the countable setting. The threshold event is then handled by the same pointwise inequality on the limiting \(Z\); no problematic replacement of \(Z\ge h\) by a union of finite strict-threshold events is needed.

Neither \(\sum_jp_j<\infty\) nor a finite number of selected indices is assumed in this lemma. The later Ising mask separately has finite expected size at each fixed \(N,\alpha\).

## 4. FB6–FB12: actual mask, root selection and the scale exponents

The mask probabilities are exactly the original rational probabilities
\(\pi_x=(\alpha w_x/\lambda_N)/(1+\alpha w_x/\lambda_N)\). No Poisson replacement or altered normalization occurs. Using \(\pi_x\le\alpha w_x/\lambda_N\) and the original Gaussian potential bound gives
\(EZ_z\le\alpha\), uniformly in the root. On the far range,
\(G(z-x)\le K/(1+\|x-z\|_\infty)\le C_0/L=1/s\) for \(C_0\ge K\) and \(s=L/C_0\).

The condition \(sh\ge3\), with \(h=\eta/4\), holds beyond one \(N\)-threshold independent of \(\alpha\). The chosen
\(\alpha_0\le\eta/[16(e-1)]\) is stricter than the lemma's requirement
\(\alpha_0\le h/[2(e-1)]=\eta/[8(e-1)]\).
Thus FB9 holds for every positive strength down to arbitrarily small values, even at fixed sufficiently large \(N\). The difference between \(>\!h\) in FB9 and \(\ge h\) in the lemma only weakens the event.

The root's bit never occurs in \(Z_z\). Conditioning on \(\xi_z=1\) therefore leaves every far variable with its original independent law. The union over selected roots is bounded by

\[
\sum_z \pi_z P(Z_z>h)
\le C\,m\,\alpha^2L^2e^{-cL},
\quad m\le\alpha W_N/\lambda_N.
\]

This is where the third power of \(\alpha\) enters the global far-row contribution. A sum over all potential roots without the inclusion factor would be invalid; the author retains that factor correctly.

For the near event, if a selected root has two other selected neighbors within \(L\), count the corresponding ordered distinct root-neighbor-neighbor triples. Independence gives at most

\[
\sum_z\pi_z
\left(\sum_{\substack{x\ne z\\\|x-z\|_\infty\le L}}\pi_x\right)^2
\le C m(\alpha L^3/\lambda_N)^2.
\]

Adding the possibly repeated neighbor terms only enlarges this nonnegative upper sum. On the complement there is at most one near neighbor, contributing at most \(1-\eta\). A far row at most \(\eta/4\) then gives a complete row at most \(1-3\eta/4<1-\eta/2\). This proves the required event inclusion and FB11.

All root sums are legitimate: the application has \(m<\infty\), and the full mask is almost surely finite. Each finite observation restriction satisfies the same uniform bounds. The new estimate does not require any forced sites or any claim about a forced-root law.

Finally, \(W_N\le CN^3\), \(\lambda_N\ge cN^{4/3}\) and \(L\asymp N^{1/12}\) give

\[
\frac{W_NL^6}{\lambda_N^3}\le CN^{-1/2},
\qquad
\frac{W_NL^2}{\lambda_N}e^{-cL}
\le CN^{11/6}e^{-cN^{1/12}}.
\]

Thus \(\varepsilon_N\to0\) independently of the positive strength. In particular
\(\sup_{0<\alpha\le\alpha_0}P(\mathsf G_{q_0}^c)/\alpha^3\to0\).
This precise uniform assertion is justified, not merely a bound for a fixed strength or for one chosen sequence.

## 5. FB13–FB14: what the improvement does and does not remove

For every deterministic mask, nested orthogonal projection gives
\(0\le\Delta_B(X)\le V_X\). Multiplying by the bad-event indicator and using FB11 proves FB13 without any cubic coercivity input.

For the complete-class corollary, FC15 gives

\[
E\Delta_B(X)
\le V_X\{A_{q_0}(\kappa^3+\beta_{\rm row}\kappa)
             +P(\mathsf G_{q_0}^c)\}.
\]

Here the actual spectral estimates are \(\kappa\le\alpha\) and
\(\beta_{\rm row}\le C\alpha N/\lambda_N\). Substitution gives precisely FB14,
\(CV_X[\alpha^3(1+\varepsilon_N)+\alpha^2N/\lambda_N]\).
The constants are uniform in the nonnegative summable target coefficients; no inverse-covariance sign or optimizer coefficient bound is assumed.

I independently checked the origin of the remaining term. With \(C_{kk}=0\), the exact finite Bernoulli average is

\[
E\|C_BF_B\|^2
=\sum_k\pi_k\left(\sum_i\pi_iC_{ki}F_i\right)^2
 +\sum_{k,i}\pi_k\pi_i(1-\pi_i)C_{ki}^2F_i^2.
\]

The second term is genuine. It arose after the valid upper enlargement of a sum over distinct cubic labels, not from the bad-mask probability. Bounding it by \(\beta_{\rm row}S_F\) and then \(S_F\le\kappa V_X\) gives the term displayed in FB14. The present factorial argument provides no cancellation or improved bound for it.

Consequently FB14 recovers the already published \(C\alpha^3V_X\) theorem on \(N/\lambda_N\le\alpha\le\alpha_0\), but does not extend that full theorem to the entire positive-strength interval. The author's limitation is necessary for this argument. The separate lower scalar trial \(c\alpha^3B_N^2\) still leaves the positive amplitude open.

## 6. Ordered limits and final scope

The good event and mask probabilities are fixed from the original infinite-state covariance. In each genuine free box, entrywise covariance domination makes this original good rule sufficient for the finite Schur estimate. Hence no threshold continuity for a changing good event is assumed.

At fixed \(N,\alpha\), finite source and observation supports precede the free outer limit. Fixed moments converge and the limiting finite Gram matrices are nonsingular, so projections converge. A nonnegative summable source is then recovered through its deterministic coefficient tail and projection contraction, uniformly over masks. Finally, under a single full independent mask, its realized selected set is finite almost surely and eventually lies in the increasing observation window. The projection energies are dominated by \(V_X\), so this last passage is valid for the complete mask-dependent polynomial class.

Only after those fixed-scale constructions may \(N\) and \(\alpha\) vary. No uniform free-box rate is imported. The probability lemma itself is box independent, and its threshold is strength independent.

The attribution distinguishes the new factorial remainder and bad-row prefactor from the peer's geometry, highest-degree coercivity, response contraction and complete-predictor interpretation. The needed original infrared/susceptibility inputs retain their historical primary audits. No numerical checker was run or needed for this exact proof.

The manuscript proves a useful narrower improvement of a known probability budget. It does not establish a positive limiting fourth defect, a complete nonlinear posterior estimate of cubic order, or any of O1–O5. Subject to these explicit boundaries, the complete frozen manuscript is accepted unchanged.
