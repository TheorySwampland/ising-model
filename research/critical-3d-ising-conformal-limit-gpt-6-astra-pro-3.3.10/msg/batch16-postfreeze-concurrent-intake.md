# Post-freeze intake: concurrent actual FK prefix bounds in Ising 3.3.8

Unit Ising 3.3.10, batch 16, 2026-10-12 UTC.  
Reader: `/root/current_route`; the parent requested this intake after the
owned PB manuscript and its independent review were already frozen.  
Concurrent read pin: **`d7713db95404c390b69b6c474307a1be682eceeb`**.

## 1. Finding and formation boundary

**The main variance-gate and compensator content of PB substantially
overlaps independently developed concurrent work in Ising 3.3.8.** Its
PT manuscript already proves the same original-law variance truncation,
the same weighted-certificate truncation, and the same conditional
preservation of a hypothetical positive response. Its RT manuscript
proves the same compensator moment bound and additionally proves stronger
relative truncation after the first variance gate. The published report
and source ledger for this batch must retain this overlap explicitly.
Neither unit has proved the remaining positive response.

The actual order of formation and reading was:

1. This branch read the fixed original main
   `caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c`, including the owned
   HC/SP/HV/MH inputs. The parent suggested controlling the lower source
   variance by the original FK mass martingale; the parent and
   `/root/current_route` developed the PB proof. Their substantive
   contributions are disclosed in PB.
2. PB was frozen at Git blob
   `700c4d5b135412819908e56dc13c9d55cf977700`, 17,471 bytes / 457 LF,
   SHA-256 `b8dc1b266c931c2a9c04c93ebf17f3e378283a29ee9e82426da3aa234edd0a73`.
   `/root/survey_recent` completed the full independent PB review, and
   its author readback was completed. The review identity is
   `702a0d706d59fee59e8d0d0e36b22a4588a8d65e`.
3. During the parent's publication refresh, it discovered the concurrent
   main `d7713db9`, titled “Ising 3.3.8 B17: response-weighted moments and
   relative predictable stopping,” and notified this branch. PT and RT
   had not been read by this branch during PB formation or its review.
4. This reader then read both complete batch reports and both complete
   operative PT and RT manuscripts at that immutable pin. The comparison
   below is based on those proofs, not only on their titles or status
   labels. It is a post-freeze intake; it does not retroactively make PT
   or RT a premise of the independently formed PB proof.

This sequence records independence of formation, not priority or exclusive
novelty. The reports identify PT's published batch 16 commit as
`ca654c912fd184e6dacb18fa0ef2a2eeaf971501`, after the original `caa91ce1`
read baseline. No precise wall-clock formation timestamp beyond the
recorded order above is inferred from a file's date.

## 2. Exact read identities and actual scope

All paths in this table are under
`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/` and
were fetched at `d7713db95404c390b69b6c474307a1be682eceeb`.

| File | Git blob | Actual reading |
|---|---|---|
| `output/batch-16.md` | `524ef86bb9f0556243408ad07a3483f46e0db8ec` | Complete report. It identifies the original probability law, PT conclusions, the separate CM claim, and retained unresolved scope. CM's full manuscript was not read or adopted here. |
| `output/batch-17.md` | `be407087b28b7139b66d19019e172be7f9841a33` | Complete report, including relative versus absolute truncation, seed normalization, response-law projections, and publication/formation scope. |
| `work/prefix-variance-localization-batch-16.md` | `ebd2bd6e8fd74cff5d9c2991fd34e123d0f57072` | Complete PT1--PT26 and all prose, infinite-source passages, fair adaptive scan construction, and source/contribution section. |
| `work/response-weighted-tightness-batch-17.md` | `041e6702be9a20609b6c8041cd173303c37f5da3` | Complete RT1--RT35 and all prose, inclusive conditional-future argument, repeated-index moment proof, response and seed normalization, second stopping construction, and source/contribution section. |

This was a substantive operative-proof check, not a new complete review of
PT/RT's primary ancestry. Their cited independent review files were not
newly read here, and no extra independent-review vote is claimed. The
reader found no mathematical issue in the operative arguments inspected.
Future use of RT should cite it at this exact scope. No file in Ising
3.3.8 was written or modified.

## 3. The same original probability law and the same gate

The following identification is exact; it is not a comparison between
different colored-current or source-biased FK experiments.

| Object | Owned PB notation | Peer PT/RT notation and identity |
|---|---|---|
| Fixed nonnegative summable source and its original variance | \(X=\sum_xw_x\sigma_x\), \(V=\mu X^2\) | Same \(X,V\). Their normalized Gaussian source is one allowed specialization, not a different prefix-dependent normalizer. |
| Complete source-pair/history prior | \(\nu(x,y,h)=w_xw_yG(x,y)\pi_{x\to y}(h)/V\) | Exactly PT2/RT17, including diagonal empty histories and every parity-zero query. |
| Outside observations | An independent original FK sample after fixing \(H\) | Exactly \(\nu\otimes\varphi\); not the quadratic source-completion tilt. |
| Fresh deleted outside law and original clipped marginal | \(\varphi^-\) and \(\psi\) | Same two distinct laws in PT3. |
| Original full FK cluster-square mass | \(S^+\) | \(S\). |
| Lower conditional source variance | \(m_n=E_{\varphi^-}[S^-\mid\mathscr F_n]\) | PT's \(A_n\). |
| Original upper conditional source variance | \(Z_n=E_\varphi[S^+\mid\mathscr F_n]\) | PT/RT's \(B_n\); PT separately writes \(Z_n=B_n/V\). |
| Additional clipped conditional mean | Not needed as a separate named process in PB | \(Q_n=E_\psi[S^-\mid\mathscr F_n]\), so \(0\le A_n\le Q_n\le B_n\). |
| Predictable response | PB query \(j\): \(\mathfrak a_j=(G_j^+-G_j^-)/(1+G_j^-)\,d_j\) | PT/RT stage \(j-1\): \(q_{j-1}\). The difference is indexing, not a different law. |
| Full random response budget | \(\mathfrak A_\infty\) | \(T=\sum_{j\ge0}q_j\). |
| Mean exterior feedback | \(\mathcal R=E_{\nu\otimes\varphi}\mathfrak A_\infty\) | Same \(\mathcal R\). Both keep the separate direct fragmentation term \(\mathcal F\). |
| First high-variance prefix | \(\tau_B=\inf\{n:Z_n>BV\}\) | \(\tau_R=\inf\{n:B_n>RV\}\), with \(R=B\). |
| Retained summands | Queries \(j\le\tau_B\) | Stages \(j<\tau_R\). Both retain the observation creating the first excessive prefix. |

PT proves its identities for fair predictable adaptive scans and an
independent seed, conditioned on that seed first. PB explicitly uses an
outside ordering prescribed by the fixed complete history. Thus PT also
records a broader permitted scan class. This extension is not silently
inserted into the already frozen PB statement.

## 4. Which conclusions overlap, and what remains different

The Wick/coloring moment bound
\[
E(S^+)^n\le(2n-1)!!V^n,
\qquad Ee^{\lambda S^+/V}\le(1-2\lambda)^{-1/2}
\]
is the same in PB5--PB6 and PT5--PT6. It is a use of prior
positive-source pairing and conditional Jensen, not an exclusive
method of either unit.

PT proves the useful inclusive conditional-future identity
\[
E_\psi\left[\sum_{k\ge j}q_k\mid\mathscr F_j\right]
=Q_j-A_j\le B_j.
\]
Finite graphs use the common terminal clipped mass. For the infinite
summable-source model, fair exhaustion and the fixed-\(K\) bounded
equivalent density give both conditional means the same \(L^1\) limit.
It then sums over stopping events, without averaging an exponential
constant in \(|K|\). PB instead proves a compensator moment inequality
and uses uniform-integrability optional stopping to bound the same
discarded positive response. Both preserve the true upper-prefix law.

The following are substantial duplicates, with equivalent indexing:

| Conclusion | PB | Concurrent counterpart |
|---|---|---|
| Correct upper martingale dominates lower/further-deleted source variance | PB2--PB3, PB9--PB10 | PT7--PT9, PT17, PT21 |
| Entire post-gate positive response has uniform exponentially small absolute cost | PB11--PB15 | PT15--PT19, PT25 |
| Weighted short-path/two-cluster certificate truncation | PB17--PB18 | PT20--PT23; thresholded masses follow from the same MH product comparison |
| A hypothetical positive feedback floor survives a sufficiently large fixed first gate | PB19 | PT26 and RT32 |
| \(\|T\|_p\le p\|S\|_p\) and \(ET^2\le12V^2\) | PB7 (integer \(p\ge2\)) | RT5--RT9 (the norm statement is formulated for every real \(p>1\)) |

There is a sharper explicit absolute gate bound in PB. PT19 uses
\[
\eta(B)=\min\{1,\sqrt2(B+4)e^{-B/4}\},
\]
obtained by integrating a maximal tail. PB uses stopped conditional
Jensen for \(x e^{\lambda x/V}\), together with
\(E[S^+e^{\lambda S^+/V}]\le V(1-2\lambda)^{-3/2}\), to give
\[
r(B)=\min\{1,3/B,2\sqrt2e^{-B/4}\}.
\]
It also retains the general power bound
\((2p-1)!!B^{1-p}\) and the general exponential bound
\((1-2\lambda)^{-3/2}e^{-\lambda B}\).
This removes PT's linear prefactor and improves the explicit
constant. It does not change the qualitative positive-response
localization theorem or supply its missing positive premise.

PB20 explicitly reconnects the gate to the owned SP/HC one-sided
Binder inequality without M0:
\[
1-\frac{\mu X^4}{3V^2}
\ge\frac{\mathcal F+\mathcal R^{(B)}}{V}.
\]
This is a useful integration of existing owned sign and completion
results in PB, not a claim that analogous Binder interfaces were
absent from all unread earlier peer work.

## 5. RT's stronger relative second truncation

RT contains more than the common absolute compensator bound.
After the first gate it writes
\(a_j=q_j1_{j<\tau_R}\), \(T_R=\sum_ja_j\), and \(c=RV\).
The inclusive conditional future obeys
\(E[\sum_{k\ge j}a_k\mid\mathscr F_j]\le c\).
Expanding finite-horizon powers by nondecreasing index multisets,
including repeated indices, and conditioning the last index gives
\[
E T_R^n\le n!c^{n-1}\mathcal R_R,
\qquad \mathcal R_R=E T_R.
\]
Keeping that exact first moment is the substantive improvement.
It is not present in PB's displayed compensator bounds.

When \(\mathcal R_R>0\), RT defines the actual marked response law
with weight \(a_j/\mathcal R_R\) relative to
\(\nu(dh)\varphi(d\omega)\) and counting measure in the marked
stage. Its full-sample marginal has density
\(T_R/\mathcal R_R\). The moment bound then implies
\[
E_{\widehat{\mathbb P}_R}e^{\lambda T_R/(RV)}
\le(1-\lambda)^{-2},\qquad
\frac{E[T_R;T_R>uRV]}{\mathcal R_R}\le4e^{-u/2}.
\]
The denominator cancels even if \(\mathcal R_R/V\) is very small.
Zero response is handled before any normalized measure is defined.
Independent scan seeds must be averaged in the unnormalized intensity
and normalized once; RT expressly retains this point.

RT then stops predictably when the already accumulated response
first exceeds \(uRV\), keeping the crossing increment. Its retained
full sample sum is at most \((u+1)RV\), and its expected retained
mass is at least \((1-4e^{-u/2})\mathcal R_R\). Choosing
\(u=2\log(4/\varepsilon)\) loses at most an \(\varepsilon\)
fraction and changes the corresponding marked response probability
by at most \(\varepsilon\) in total variation. This is a genuine
second predictable cutoff, not a selection using the final future sum.

This relative improvement applies to the already first-gated response.
Comparing the first gate with the full response still costs
\(V\eta(R)/\mathcal R\), or the improved \(Vr(R)/\mathcal R\)
if PB's sharper absolute bound is used. There is no amplitude-free
relative first truncation. Nor does the response tilt preserve the
unweighted full-sample FK law. At a fixed complete initial variable,
marked stage and prefix, however, its predictable weight is constant,
so the conditional unseen completion retains the original upper law.
These distinct statements are respected in RT.

## 6. Research consequence

The first variance gate, the absolute compensator moments, and their
relative second-stop refinement should now be treated as available
concurrent upper-control results with precisely identified provenance.
Repeating these estimates would not pay the next research gap. The
remaining positive route must establish actual complete-history mass,
actual two distinct fresh cavity-cluster masses and their connection
weight, or a direct positive original variance loss. An individual
endpoint mean or an augmented FK cluster mass cannot replace those
objects without a separate comparison theorem.

Neither PT, RT, nor PB supplies that lower bound, an unconditional
critical exponent, a common nonzero Ward amplitude, scalar trace/Weyl
control, or the full non-Gaussian conformal field limit. All original
quantifiers remain open. This intake changes the novelty assessment
and available next-step inputs; it does not alter the frozen PB
mathematical body or its completed independent review.
