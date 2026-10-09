# Independent review of the frozen original root-pair candidate

2026-10-09 UTC. Ising 3.3.5, development 35. Reviewer: `/root/root_pair_review35`.

**Verdict: PASS for the complete frozen finite candidate, in its stated scope.** I found no substantive mathematical error and require no correction to the frozen main, source record or freeze record. This is one complete independent nonauthor review of RP1--RP10 and every unnumbered definition, derivation, normalization, range and exclusion in that candidate. It is not a proof of a scale-uniform posterior budget. The original three-dimensional non-Gaussian conformal full scaling-limit problem remains **OPEN**.

The authors are `/root` and `/root/complex_strip_author`. I did not propose or write their candidate. The author-side `strip_smalltime_audit` check of the star family is not used as an independent review vote or as a substitute for any part of this review. No late Brownian-flow proposal is within this frozen object or this vote.

## 1. Exact frozen object and complete coverage

The following identities were independently checked from the actual local bytes before review. The associated [source record](batch35-independent-review-source.json) binds the same complete objects and gives the actual input-reading boundary.

| Frozen object | Bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| `batch35-root-pair-budget-exploration.md` | 15923 | 266 | `58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf` | `016dbf0d0bddadbda6910aa0f24852657732f497` |
| `batch35-root-pair-budget-exploration.source.json` | 15593 | 242 | `f81d63a0d39c69575230a0ad60a4642086948057a0eb02c34dde4e598d355a0a` | `652722f13c8698403f64d4c0ecd9b20c8e3114a0` |
| `batch35-root-pair-budget-exploration.freeze.json` | 2567 | 46 | `bb0bb6f486743538b3cf0726dd170857d3bf063e0d085843d8d88193654b599c` | `269586de434cdf4e02b9e87eb2ab902f3cf3f281` |

All three complete local files were displayed without truncation and read, including the full source and freeze records. The main was reviewed continuously, not as a collection of displayed equations:

| Main range | Reviewed content | Result |
| --- | --- | --- |
| LF 1--28 | Finite model, original source, normalized partitions, complete root component, original rates and scope | PASS |
| LF 29--75 | All-real-field derivatives, RP1--RP2, repeated labels, fixed root law and zero channels | PASS |
| LF 76--155 | RP3--RP5, positivity and exact initial normalization, actual/deleted densities, one output expectation, integrability and unpaid kernel | PASS |
| LF 156--207 | Both source polarizations, RP6--RP8, source-dependent normalizers, adapted moments and weighted score cancellation | PASS |
| LF 208--257 | Entire hand star construction, root sampling, exact ordered counts, RP9--RP10 and counterexample scope | PASS |
| LF 258--266 | Intake, author roles, partial-audit boundary, execution policy and unchanged original status | PASS |

The source record's historical author-read and author-action statements are treated as its provenance assertions. I independently checked the actual frozen bytes and the specific source bytes described below; I do not claim to have witnessed every historical tool action recorded there.

## 2. Actual source intake and adopted mathematical scope

I first read repository `AGENTS.md` completely, LF 1--31. Its identity is 998 bytes, SHA256 `800d88d9bd8e3b3763e1a6ab16c66efe6aec7b87a923f0382622a5b39a8b0f43`, Git blob `7420ad91d0284bae8b03d6ade14b414c04de92a6`. `AGENTS2.md` was not read.

I then read the complete local NW and NL mains without truncated output:

| Input | Complete local reading | Bytes | SHA256 | Git blob |
| --- | --- | ---: | --- | --- |
| `work/native-witness-response.md` (NW) | LF 1--388 | 21437 | `70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3` | `97a40fe3eafd90e7bdf95ca4692b9f19eacfc132` |
| `work/three-pin-native-link.md` (NL) | LF 1--180 | 11954 | `335edab7cf70d6dd43dba1846b8e5da41d0c36dd74acb59371967a9834aebe25` | `5c07fe8004b99dbb89351b958242180832f8e191` |

The full prefix is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/`. I independently fetched both exact raw files at immutable commit `0e618aac9bc9d9567b46f627d9ea60d309b55c55` and established full remote/local byte equality, including both hashes and LF counts. The combined remote-result display was truncated; that display is not counted as a second complete mathematical reading. The untruncated complete local readings, tied to the remote contents by exact byte equality, are the actual full reads.

The adopted and checked input chain is NW's normalized finite source-plus-vacuum identity and ratio bounds (NW1--NW5, NW9), the finite compensation calculations needed for NW15 and NW20--NW21, and NL's root normalization, zero channels, mixed covariance identity, repeated-label identities and square-of-mean normalization (NL1--NL7). In particular, I checked the finite source and rate polarizations used below; an old review verdict is not their proof premise.

The rest of those two mains was read to check the boundaries and identify what is not adopted. This does not constitute a new complete independent review of every older NW or NL theorem. I did not newly read their source/review files, the full CL/NPR/NI/PC ancestor chain, or the TE main. NW's old computational history was read as text, not executed and not counted as verification.

I also read `batch32-peer-window-comparison.md` completely, LF 1--134, at 15284 bytes, SHA256 `e1448fe1ddd790b99801030f19ab8cf084530d12d4cc9c8b702eb4b899e24388`, Git blob `d727176921daa2e0f5aa6c8af18247f61420f1cf`. It is background comparison only. I did not read or adopt its underlying peer manuscripts or external papers for this review and do not issue any new peer-theorem vote.

## 3. Original component law, repeated roots and real-field Hessian

The normalized convention `Z_U=2^(-|U|) sum exp(...)` makes the zero-field current partition exactly the source-empty partition with weights `product J_e^(n_e)/n_e!`; no residual vertex-count factor is present. Decomposing the two full currents by the complete union component of the marked root gives an internal `W_xk(C)` and two independent vacuum partitions outside. Crossing currents are zero. This is NL1 and gives

\[
\sum_C M_{X,k}(C)a_C^2=F_k.
\]

Repeated endpoints cancel only the parity source. The marked root remains in every admissible component, and the singleton repeated-root channel has weight one. Thus the author's `Q_k` is the original zero-field root law, not a law of marked odd edges or a posterior law. A root with `w_k=0<F_k` is still valid under the direct NL2 law; no conditioning on a zero-probability endpoint event is required.

For all finite real signed fields, the adopted finite NW identity polarizes to

\[
\operatorname{Cov}_h(X,\sigma_k)=\sum_C M_{X,k}(C)r_C(h)^2
=F_kE_{Q_k}R_C(h)^2.
\]

The signed-field switching argument in NW is a finite absolutely convergent coefficient identity. It does not use signed current weights as probabilities. The real finite partitions are positive, so all derivatives used here are legitimate.

Writing `delta=m-tilde m`, with complement means and covariances extended by zero, gives

\[
\partial_i\log R_C=-\delta_i^C,
\qquad \partial_j\delta_i^C=B_{C,h}(i,j),
\qquad
\partial_j\partial_i R_C^2=-2R_C^2(B_{C,h}(i,j)-2\delta_i^C\delta_j^C).
\]

The second derivative of the mixed covariance is the fourth cumulant, also when any physical labels coincide. This verifies RP1 and both factors of two. At zero field, spin-flip symmetry gives `delta=0` and `R_C=1`. Squaring only after taking the original component expectation, and then summing ordered `i,j,k`, gives exactly RP2. No Jensen step is hidden in that identity.

If `F_k=0`, nonnegative `M_{X,k}(C)` and strictly positive `a_C` force every unnormalized root weight to vanish. The all-field covariance and its differentiated cumulants are then identically zero. Roots with `q_k=0` contribute zero to the tensor. Thus the active-root restriction is correct for arbitrary finite nonnegative rates, without requiring adaptation.

## 4. Positive initial pair measure and the actual-output integral

Zero-field domain comparison is entrywise: `B_C(i,j)>=0`. It is sufficient for positivity of the Hilbert--Schmidt entrywise product; no positive-semidefinite order of deletion matrices is needed. For every active root, both components contain `k`, so

\[
B_C(k,k)=B_D(k,k)=1,
\qquad
g_k(C,D)=\sum_{i,j}q_iq_jB_C(i,j)B_D(i,j)\ge q_k^2>0.
\]

Taking two independent `Q_k` components before reweighting gives

\[
E_{Q_k\otimes Q_k}g_k(C,D)=\|E_{Q_k}\mathsf B_C\|_{\rm HS}^2.
\]

Consequently the mass of the numerator in RP3 is exactly `T_0`, including the factor four. An active root also yields `T_0>=4q_k^3F_k^2>0` and, by Cauchy--Schwarz, `V>=F_k^2>0`. The probability `Pi_0` is therefore legitimate on its stated support. After its explicit weighting the components need not remain independent. The manuscript correctly reserves independence for `Q_k tensor Q_k` before that weighting.

For the actual single record, Gaussian completion gives the stated Lebesgue density on the common space `R^I`. For the deletion likelihood, the removed signal is zero and the remaining signal is the induced-complement Ising law. Its Gaussian quadratic penalty omits exactly `t q(C)/2`. Therefore

\[
\frac{p_{C,t}^0}{p_t}=e^{tq(C)/2}\frac{r_C}{a_C},
\qquad R_C=e^{-tq(C)/2}\frac{p_{C,t}^0}{p_t}.
\]

The same normalized partitions appear in numerator and denominator; there is no omitted power of two. Both densities integrate to one, are positive on the same space, and refer to one actual output law plus explicitly auxiliary likelihoods.

Expanding the square in RP2 at a fixed output and then taking its one `P_t` expectation yields

\[
E_{P_t}[R_C^2R_D^2L_{C,D}]
=e^{-t(q(C)+q(D))}
\int\frac{(p_{C,t}^0)^2(p_{D,t}^0)^2}{p_t^3}L_{C,D}\,dy.
\]

There are four quotient denominator factors and one actual density factor. Their cancellation leaves the stated third power, not a product of independent output expectations. Reweighting this exact expansion by RP3 verifies RP4--RP5. The ratio is `E T_q(h)/T_0` with the original common `6V` normalization retained. Under `q=w/lambda`, NL7 gives the same zero-field normalization algebraically.

For integrability, finite spin means have magnitude at most one, each covariance has magnitude at most one, and the complement extension is bounded. Thus each unweighted Hessian entry `B_{C,h}-2 delta^C(delta^C)^T` has magnitude at most ten. The normalized-partition Jensen argument on the deleted spins, valid on a loopless graph at arbitrary real fields, gives `0<r_C<=1`. Hence `R_C<=1/a_C`; at fixed finite time even the likelihood ratios and their products have finite moments. These bounds justify all finite sums, Hilbert--Schmidt contractions, density integrals and expectation interchanges used in RP4--RP5.

At `t=0`, both densities equal the standard Gaussian density, `R=1`, and the Hessian contraction equals `g`; therefore every supported kernel has `Psi(0)=1`. Zero-rate coordinates add only independent pure noise and integrate out. If the effective observation set or the active-root set is empty, the tensor is zero and the manuscript does not form `Pi_0` or a normalized ratio. This also handles the zero source without dividing by `V=0`.

The later Hessian contraction and kernel must be retained as signed quantities; positivity is used only for the initial Gram weights. The candidate does not discard sign-dependent cancellations. Its precise unresolved object is the `Pi_0` average of the common-density kernel with its Hessian/score contraction and divisor `g`. An original-law component-mass bound alone is not substituted for that estimate.

## 5. Source-pinned moment and score polarizations

For RP6, the correct starting point is NW21 multiplied by its source-dependent `V`:

\[
\sum_C W_X(C)a_C^2[\mathbf1_{\{i,j\in C\}}+B_C(i,j)^2]
=2F_iG_{ij}F_j.
\]

Upon replacing `X` by `X+epsilon sigma_k`, the current weight has linear coefficient `2M_{X,k}`, while `F_i` and `F_j` have coefficients `G_ik` and `G_jk`. Both sides carry the same factor two. Comparing coefficients before dividing by the original fixed `F_k` gives exactly RP6. At `i=j`, its left side is twice the hitting probability, and its right side is `2F_iG_ik/F_k`, reproducing NL6. Coincidences with `k` also retain their correct deterministic root entries.

Under the additional and explicitly stated condition `D_q F<=w`, summing NL6 gives

\[
E_{Q_k}q(C)=F_k^{-1}\sum_iq_iF_iG_{ik}\le1.
\]

Summing RP6 with ordered `q_iq_j` gives the exact first equality in RP7. The final estimate uses only the following entrywise nonnegative chain:

\[
F^TD_qGD_qG_{\cdot k}
\le w^TGD_qG_{\cdot k}
=F^TD_qG_{\cdot k}
\le w^TG_{\cdot k}=F_k.
\]

This verifies the per-root bound `E[q(C)^2+Gamma_C]<=2` with no root averaging, spectral assumption or matrix-order assumption.

For RP8, the NW15 identity is already unnormalized. The field and rates stay fixed during observable-source polarization, and `d_i^2=delta_i^2`. Comparing its linear coefficients gives

\[
\sum_C M_{X,k}r_C^2[(\delta_i^C)^2-\mathbf1_{\{i\in C\}}]
=-\operatorname{Cov}_h(X,\sigma_i)\operatorname{Cov}_h(\sigma_k,\sigma_i).
\]

Using `M r_C^2=F_k Q_k R_C^2`, summing with `q_i`, and reversing the sign gives RP8. The nonnegative right side follows from ferromagnetic association at arbitrary real fields, or from the same positive mixed-covariance component representation. No all-positive-field hypothesis is inserted. This pays a score square only after the original component average with its actual `R_C^2` weight; the manuscript neither asserts a componentwise inequality nor replaces that weight by its zero-field expectation.

The source chain for these steps is also consistent: NW's finite generator gives the pointwise NW15 balance; at zero field `delta=0` and `partial_j delta_i=B_C(i,j)`, its next averaged derivative gives `q(C)^2+Gamma_C`. The posterior covariance diffusion has zero initial third cumulant, giving NW20; comparison of the nonnegative-rate polynomial yields NW21 with the stated diagonal and off-diagonal factors. These are hand verifications of the adopted finite identities, not executions of the old checkers.

## 6. Complete hand review of the star obstruction

For the star, tree correlations are `G_0i=theta`, `G_ij=theta^2` for distinct leaves, and `G_ii=1`. With `theta=N^(-2)`, `w_0=theta`, and leaf weights one, the source covariances are exactly

\[
F_i=1+N\theta^2=\lambda\quad(i\ne0),
\qquad F_0=(N+1)\theta.
\]

The difference `lambda-F_0=(1-theta)(1-N theta)` is nonnegative for every integer `N>=2`. Thus the proposed rates satisfy adaptation at every site, with equality at each leaf. Couplings are finite and positive and the source is positive on all vertices.

Each endpoint weight `w_xG_x0` equals `theta`, including the repeated center endpoint. Consequently the original `Q_{X,0}` endpoint is uniform over all `N+1` vertices. On a tree, every unforced edge has an even current in each replica. Its two currents are both zero with probability `sech^2 J=1-theta^2`; hence its union occupancy probability is `theta^2`, independently across unforced edges. A selected leaf forces its own odd-source edge. This gives the displayed marginal

\[
p=\frac{1+N\theta^2}{N+1}=\frac{\lambda}{N+1}.
\]

The center is always deleted. Surviving leaves are therefore independent zero-field spins, so only the leaf diagonal deletion entries are random. In the weighted square, their expected contribution is `Np/lambda^2`. The center diagonal contributes `theta^2/lambda^2`, the two ordered center-leaf directions contribute `2N theta^3/lambda^2`, and the ordered distinct-leaf pairs contribute `N(N-1)theta^4/lambda^2`. Replacing each random diagonal by its mean before squaring gives `Np^2/lambda^2`. These are exactly both RP9 formulas.

For the displayed constants, `lambda<=9/8` and `N/(N+1)>=2/3` already give `E Gamma>=16/27>=1/3`. The common off-diagonal/center numerator obeys

\[
\theta^2+2N\theta^3+N(N-1)\theta^4
\le N^{-4}(1+1/N)^2.
\]

Together with `N/(N+1)^2<=1/N`, `lambda>=1` and `N>=2`, this is more than sufficient for `overline Gamma<=3/N`. The quotient is therefore at least `N/9`. All counts are ordered and the center diagonal is retained.

For RP10, sample independent Bernoulli `theta^2` indicators on all `N` edges, independently of the chosen endpoint. Keep those occupied edges and force at most the selected leaf edge. If `B` is their binomial count, this realizes the component occupancy law and gives

\[
q(C)\le(\theta+1+B)/\lambda\le5/4+B.
\]

For each fixed `s>=0`, the binomial generating function is

\[
E e^{sB}=[1+\theta^2(e^s-1)]^N
\le\exp[N\theta^2(e^s-1)]
\le\exp[(e^s-1)/8].
\]

This verifies RP10 uniformly in `N`. There is no claim of a constant uniform over varying `s`, and no unexamined assertion about other root laws is required.

The family disproves a uniform pinned Jensen payment from these common component-mass moment upper bounds on the general finite adapted class. It does not address an arbitrary functional of the full exact moment sequence. The potentially dominant contributions from other roots to the summed tensor are not analyzed or discarded; accordingly this is not a counterexample to the actual summed `Q_4/J`, to a different signed argument, or to the original cubic-lattice Gaussian-source problem. The manuscript states those boundaries correctly.

## 7. Acceptance boundary, artifacts and publication mapping

This vote accepts the exact finite representation RP1--RP5, the two polarized payments RP6--RP8, and the specified hand obstruction RP9--RP10, with all preceding definitions and exclusions. It does not supply an infinite nonlocal current-law passage, a scale-uniform estimate of RP5, or an original-problem closure. No field law, spin/noise experiment, prescribed original lattice rate or full-source normalization is replaced.

Development 35 remains excluded from natural publication 30, and no later natural publication batch is assigned by this review. If the parent later adopts the reviewed object, the suggested mappings are the candidate to `work/root-pair-posterior-budget.md` and this review to `work/review-root-pair-posterior-budget.md`. These are mappings only; I did not write either canonical target.

Only the two new scratch review files were created. No frozen main/source/freeze, existing canonical file, other research unit or remote ref was modified. All mathematical checks were analytic. Python was used only through `uv run python` for text, JSON and byte/hash metadata; no mathematical program, enumeration, simulation, numerical or symbolic checker, legacy test or old proof script was executed. The final two review artifacts are completely read back before their final metadata are reported.
