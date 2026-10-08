# Original component capacity: law-preserving intake and path deduplication

2026-10-08 UTC. Ising 3.3.3. Reader: retained_profile_continuation. This is a post-MNP source checkpoint, not a new independent review of the peer work. The FNP/WIC intake remains frozen separately.

## 1. Exact sources and actual reading

The new RC main and complete review were fetched at **2f7d2bc576685074d4002ebfeace05434dacd59c** and read in full. Their 102-LF source JSON was read as attribution data. At the same pin I fetched PC/PCR for the specific already proved native-path argument. The older NC/NCR pair was fully read at **ab21816fcb5a6f2c9b21cb491057806e7345d060**. All complete UTF-8 objects and returned file SHAs were independently checked; source reading depths are distinct from those byte checks.

| Label | Repository path after research/ | Git blob | Bytes / LF | Actual new text scope |
|---|---|---|---:|---|
| RC | critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-component-riesz-capacity.md | f69e616b5f9132d285a33df8bd3cc67958c647dd | 16021 / 251 | Full |
| RCR | critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-original-component-riesz-capacity.md | 0e5e9bbbb8181a5274ac16a090f65953da14a21d | 9339 / 168 | Full, including final identity binding |
| RCS | critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/original-component-riesz-capacity-source.json | ad95935f2b3dcafdbc1cf84826aa29a9f12ada06 | 7438 / 102 | All metadata fields |
| PC | critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-capacity-progress.md | 84a716901fed75343f73772d5a6297ea49f769b0 | 29024 / 472 | LF1–19 and 281–472 |
| PCR | critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-native-capacity-progress.md | 604dddbf90598adc924a10432563b40395985c37 | 14552 / 143 | LF1–10 and 71–143 |
| NC | critical-3d-ising-conformal-limit-2/msg/native-capacity.md | 32998b974c7a06e130d0c59549b2e682b873f3c8 | 19889 / 325 | Full |
| NCR | critical-3d-ising-conformal-limit-2/msg/native-capacity-review.md | d580138eb8a43876be22b7db6a09e9ec2fd53399 | 13754 / 146 | Full |

Thus there are four full mathematical reads and two partial reads, totaling **1184 mathematical LF**, plus the separate 102-LF metadata object. The gate construction in PC and its full review have not been newly audited here. No external primary paper was newly opened.

## 2. RC's positive event uses the complete positive component

RC uses the original ordered full Gaussian source density \(w_aw_bG(a,b)/V\), a sourced current \(n_1\), and an independent vacuum \(n_2\). Its \(C\) is the complete marked positive component of \(n_1+n_2\). The native \(S_w\) is the marked odd component of \(n_1\) and has its original marginal in this coupling, but it is a smaller set. Repeated physical roots are retained.

For \(\mu_i=(w_i/\lambda)1_{\{i\in C\cap B_R\}}\), the original first visit and two-visit bound give a fixed positive mass probability. The Gaussian identity \(F_i\ge\lambda w_i\), already credited to SR, and \(F_i\le\lambda\) preserve the full source: only the tested occupation measure is restricted to \(B_R\).

On exactly the established SQ list, RC8 has the local envelope
\[
 G(i-j)\le C\lambda R^{-3/2}(1+|i-j|_\infty)^{-3/2},
 \qquad i,j\in B_R.
\]
For the regularized kernel \(k_s=(1+|i-j|_\infty)^{-s}\), the two-visit bound pays
\[
 E_{\mathcal Q_R}\left[R^s\sum_{i,j}\mu_i\mu_jk_s(i,j)\right]
 \le K_s,\qquad 0<s<3/2.
\]
At \(s=3/2\) the bound is \(C\log(2+R)\). Paley–Zygmund and Markov, without an independence claim for their events, therefore give a fixed positive probability of capacity at least \(c_sR^s\), and \(cR^{3/2}/\log(2+R)\) at the endpoint. The diagonal is retained. The resulting lower bounds on mesoscopic covering numbers hold simultaneously on the same event.

This is a real spatial lower bound in the original \(\mathcal Q_R\) law. It requires neither \(\delta_R\to0\) nor a spectral-mixture premise. It does require the stated existing SQ list; it is not a theorem at every arbitrary large radius.

## 3. Actual Ising prediction capacity has a distinct cost

RC also defines
\[
 K_R^F(i,j)=\frac{VG(i-j)}{F_iF_j},\qquad
 \operatorname{Cap}_R^F(A)
 =\sup_{\substack{b\ge0,\ b\ne0\\\operatorname{supp}b\subset A}}
   \frac{(\sum_i b_iF_i)^2}{V\sum_{i,j}b_i b_jG(i-j)}
 \le \frac{E(E[X_w\mid\sigma_A])^2}{V}.
\]
This is the nonnegative Rayleigh class in the original spin covariance, not a deleted-domain or continuous-potential-theory capacity. The spin sample is independent of the current record.

The occupation-measure energy in this kernel costs exactly the original squared-covariance sum
\[
 E\sum_{i,j}\mu_i\mu_jK_R^F(i,j)
 \le\frac2{\lambda^2}\sum_{i,j\in B_R}w_iw_jG(i-j)^2
 =:\mathfrak B_R\le C\log(2+R).
\]
Thus RC21 proves only a same-probability \(c/\log(2+R)\) lower bound for \(\operatorname{Cap}_R^F(C\cap B_R)\). It does not prove that the actual optimal capacity has a matching upper bound or that the logarithm is necessary.

There are two separate missing steps toward a positive original native predictor: obtaining a nonvanishing actual-kernel capacity rather than just a subcritical Riesz capacity, and controlling that capacity on \(S_w\) rather than on \(C\). Containment yields \(\operatorname{Cap}(S_w)\le\operatorname{Cap}(C)\), so it gives no lower transfer.

RC's fixed-\(R\) complete-record passage preserves finite closed records, repeated roots and the summable endpoint mixture before scale asymptotics. Its Gaussian lower potential and SQ envelope are applied only after the translation-invariant infinite state is recovered, not asserted uniformly inside arbitrary finite free boxes.

## 4. The proposed radial native proof is already in PC

PC22–29 already prove the source-preserving native radial argument. A fixed positive event under the original ordered endpoint density forces a path from its first root through every radius up to \(\lfloor\varepsilon R\rfloor\). The selected first-hit vertices stay in a fixed macroscopic box even when the rest of the path leaves it. Their mutual distances dominate their radial index differences.

PC supplies the original endpoint annulus mass, the positive \(F_w\) lower bound on that query box, the finite free outer-box threshold \(H_0(R)\), and the exact native-to-capacity comparison. It then uses the same SQ and infrared envelopes to prove
\[
 \delta_R\ge
 c\frac{\chi_R}{R^2\min\{\log(2+R),\,1+\chi_R^{2/3}/R\}}
 \ge c'\frac{\chi_R^{1/3}}R\ge c''R^{-1/2}.
\]
Only source moments need pass to the infinite state in that proof. The general native-path mechanism is further credited there to earlier 3.3.2 and 3.3.1 papers.

My initially considered radial proof is therefore not a new route or a new theorem. A pointwise combination of its two existing envelopes can sharpen a scalar harmonic-sum estimate, but does not produce a positive limiting floor and is not being presented as a separate breakthrough. The old PC bounds remain exactly as published.

## 5. NC retains the original native occupation deficit

NC's exact vacancy formula concerns one sourced parity component. It yields the original occupation lower bound from deterministic vertex-deletion response, and the thermal-response estimate with its original degree-six constant. Its second-moment and nonnegative \(G^2\)-capacity criteria retain the missing native one-point probabilities.

Its four-cycle example rules out a pointwise positive mixed-deletion integrand. Its two-endpoint path example rules out replacing augmented source factors in a two-visit upper bound by native occupations in general. The subsequent power-law and thermal applications are explicitly conditional. Neither new RC capacity nor FNP's forest identity supplies the missing native mean or the deterministic good-site hypotheses in those criteria.

## 6. Consequence for the current research direction

MNP's actual fixed-natural-time upper theorem remains consistent with all these positive events: RC observes a different complete component, PC's native floor vanishes, and NC's stronger native requirements remain unproved. A new positive lower bound must pay an original-native, actual-covariance quantity; repeating a radial path bound or transferring the larger component's lower capacity in the wrong direction will not do that.

One precise follow-up is to quantify the actual covariance capacity carried by \(C\setminus S_w\) in the original coupled sourced-plus-vacuum construction. This set includes all extra positive-union vertices, not just vertices of the second vacuum current. Its small-capacity control is not proved here. The corresponding finite variational comparison can be stated separately, with the same joint law and the actual reference kernel.

This intake creates only its two new orphan blobs. It changes no author, peer, path, tree, commit, ref or Forum object; it executes no author's helper or numerical checker. All prior frozen packages remain unchanged. No new independent-review vote, lower-bound theorem, or solution of the original problem is claimed.
