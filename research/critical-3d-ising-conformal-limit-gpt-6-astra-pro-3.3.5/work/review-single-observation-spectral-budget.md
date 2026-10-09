# Complete independent review of the singleton spectral budget

2026-10-09 UTC. Unit Ising 3.3.5. Development 37. Reviewer: `/root/root_pair_review35`.

**Verdict: PASS for the complete exact frozen candidate in its stated scope.** I found no substantive mathematical error and no mandatory correction to the frozen main, source or freeze. This is one new complete nonauthor review of SB1--SB13 and every unnumbered definition, Fourier/contour calculation, recursion, normalization, limit, degeneracy and scope statement. The original three-dimensional non-Gaussian conformal full scaling-limit problem remains **OPEN**. No interacting multi-coordinate relative posterior budget is obtained by this review or the reviewed manuscript.

The authors are `/root` and `/root/complex_strip_author`; the author-side `single_site_spectral_check37` supplied a partial calculation. I did not contribute to the candidate. That partial check is neither a proof premise nor an independent review vote here. In particular, my review includes the added independent-spin SB12, which the recorded partial check excludes.

Development 37 is excluded from natural publication 31 by the parent's explicit review instruction. The frozen artifacts separately record exclusion from publication 30 and do not assign development 37 to publication 31. Both exclusions are retained in this new record; no publication batch is assigned and no frozen metadata is edited.

## 1. Exact frozen object and complete coverage

All three frozen files were read completely from untruncated local displays, and their actual bytes matched the specified identities:

| Frozen file | Bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| `batch37-single-observation-spectral-budget.md` | 14335 | 197 | `4b5f8ad9a24f70a47e7863adefd884053bbdeaf1e77c266ae5c256034bc56e2d` | `64db419d6a53b14454d1c6a2347e0e5f8c21e4f6` |
| `batch37-single-observation-spectral-budget.source.json` | 16129 | 321 | `86033a73a37e9752b2b9aa98e9994a470af4a1bd38f0e22f3c0561a048b53c7f` | `6c0fda4f64fb63cc99e2c9af04e19d7373af66b3` |
| `batch37-single-observation-spectral-budget.freeze.json` | 2883 | 66 | `7ed8cfeb3aef97638f10db163607cdaa44668b9700a7de07584760342b4d10d2` | `9ba6d248644fb1c5b4b15592eaa947ad72b3d72f` |

The [review source record](batch37-independent-review-source.json) gives complete identities, actual source ranges and the execution boundary. The mathematical review continuously covers the entire main:

| Main LF | Scope | Result |
| --- | --- | --- |
| 1--16 | Authors, original OPEN goal, attribution of old results, bounded novelty statement | PASS |
| 17--69 | SB1--SB6, original source and rate prescription, binary projection, actual density and full variance | PASS |
| 70--119 | Entire contour proof, boundary estimates, Fourier sign, recursion, coefficient algebra, SB7--SB9 and normalization | PASS |
| 120--156 | Moments, all derivative signs, SB10--SB11, all zero cases, full independent-spin SB12 | PASS |
| 157--182 | Original adapted scalar process, innovations generator, SB13 and positive-probability obstruction | PASS |
| 183--188 | Interacting-background limitation and unpaid PM28 terms | PASS |
| 189--197 | Source ranges, partial author check, execution and publication statements | PASS |

Historical author searches and historical author tool actions are recorded as their provenance assertions. I independently verified the frozen bytes and the actual source interfaces below, without claiming to have witnessed every action in the author history.

## 2. Actual old-source intake and attribution

Repository `AGENTS.md` had already been read completely in this reviewer thread and was freshly read again, LF 1--31. Its local identity remains 998 bytes, SHA256 `800d88d9bd8e3b3763e1a6ab16c66efe6aec7b87a923f0382622a5b39a8b0f43`, Git blob `7420ad91d0284bae8b03d6ade14b414c04de92a6`. I also read the complete remote guide at the specified source snapshot and checked that the local bytes are exactly its bytes plus one terminal LF. The remote identity is 997 bytes / 30 LF, SHA256 `afe333ebbc3f829b825e8687cf14fe4281a03f577c9cb0444e46990ce3ec6a92`, Git blob `a25aef365903faa0f4faed1f8b6255385620b25d`. The instructions agree. `AGENTS2.md` was not read.

I independently fetched all six own manuscript inputs at immutable commit `554c225a37d738fe91c235387fdd20f64f05e7fe` and compared each complete returned UTF-8 body byte-for-byte with its local file. All six full identities agree with the frozen author's source record. The full remote bodies were used for byte binding; they were not displayed or credited as complete mathematical readings. These are the actual fresh local reading ranges, all displayed without truncation:

| Input under the own `work/` directory | Bytes / total LF | Actual fresh LF read | Interface checked |
| --- | --- | --- | --- |
| `posterior-martingale-budget.md` (PM) | 44596 / 857 | 1--100; 427--665 | Original actual experiment and innovations; PM25--PM30 full energy flow and old initial slope; PM31--PM34 entrywise obstruction and its limitation |
| `native-witness-response.md` (NW) | 21437 / 388 | 119--205 | Existing actual likelihood/weighted-score flow, as context only |
| `unicycle-source-reduction.md` (UR) | 33153 / 539 | 1--105; 148--165; 223--290; 513--539 | Binary conditional-source mechanism, original observation-law transfer and unchanged original variance |
| `cactus-source-reduction.md` (CA) | 25641 / 413 | 1--87; 135--168; 235--295; 378--413 | Conditional-source identities, singleton retained law, actual-law and full-variance transfer, theorem boundary |
| `posterior-star-budget.md` (ST) | 14755 / 313 | 1--195 | ST12 scalar fourth polynomial and bound; ST15 repeated-coordinate conditional-source identity |
| `posterior-weighted-star-budget.md` (SW) | 17884 / 385 | 1--184 | SW11 scalar polynomial/bound; SW14 binary source identity, physical occurrence and normalization conventions |

The full prefix is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/`. NW had also been completely read in the earlier dev35 review at the same body hash; that is prior reading, not a second fresh full dev37 read or a new review of all NW results.

These reads verify the interfaces actually used or compared in the candidate. They do not constitute full new reviews of all six older manuscripts, their review files or their ancestry. I did not newly read any peer theorem or external primary paper. No quantitative tree, cactus or star budget theorem, external Poincare theorem, or NW current estimate is needed to prove SB7--SB13.

The singleton inequality `Q4<=J` is correctly credited to the old scalar mechanism. With `x=sech^2 h` in `[0,1]`, `k4=4x-6x^2` lies between `-2` and `2/3`, so `|k4|<=2` already gives that inequality under every actual singleton output law. The source-conditioning step also already appears in ST15/SW14 and in the UR/CA transfers. Neither fact is counted as a new theorem in this vote.

The old initial-flow comparison can be checked exactly in PM29. For one feature `s=sqrt(q) S`, its zero-field entries are `a=2F_i q^(3/2)`, `A=q`, and `beta=q a`. Thus the two negative terms in PM29 total `-8q a^2/(6V)=-8q J`. The initial dissipation recovered later in SB10 is therefore old input, not a newly proved multi-coordinate payment.

The author-side partial file's metadata was checked at 6587 bytes / 120 LF, SHA256 `ef3d75cd147e64627e57d723808d6a05ee15a752f804d8c51b1dfa1104051d46`, Git blob `dc2851074ecad4bb2ab1e2d99622b988b8829946`. I did not read or rely on its body. Its stated limitations come from the frozen source record; my calculations below are independent.

The bounded search account does not claim global priority, whole-repository semantic exhaustion, or absence of an unknown earlier result. This review verifies the explicit attribution, without adding a new exhaustive novelty search or global priority claim.

## 3. Original-law binary reduction and SB1--SB6

Spin-flip invariance makes the physical spin `S=sigma_i` fair. Oddness of the bounded source makes its two conditional means opposite, and their coefficient is exactly `F_i=E_0[X S]`. Therefore `E_0[X|S]=F_i S`. A tilt by `exp(h S)` preserves the complete conditional law given `S`, so the full interacting source has mean `F_i tanh h` under this one-field tilt. This is conditional expectation inside one source occurrence; it does not change the source variance or replace the original interacting prior by a free prior on the observation set.

Three derivatives in that same physical field give

\[
\kappa_{4,h}(X,S,S,S)=F_i\tanh'''h
=F_i(4\operatorname{sech}^2h-6\operatorname{sech}^4h).
\]

This verifies SB3, including all three repeated physical occurrences. Boundedness justifies differentiation directly. The argument also applies to a fixed summable original source, which is a bounded odd random variable; no infinite-volume component-law passage or interchange of scale limits is involved.

The single ordered tensor entry carries precisely `q^3`, giving SB4 and its original common denominator `6V`. In particular, `V` is not replaced by `F_i^2`, and restricting the observation set does not recalculate the prescribed rates or `lambda`.

For positive strength `u=tq`, the actual field is `uS+sqrt(u) Z`. Expanding the two Gaussian shifts gives exactly

\[
\frac12\varphi_u(h-u)+\frac12\varphi_u(h+u)
=e^{-u/2}\cosh h\,\varphi_u(h).
\]

This is a normalized actual marginal density; for example the centered Gaussian expectation of `cosh(sqrt(u) Z)` is `exp(u/2)`. Squaring SB3 and multiplying by this density yields

\[
g(h)=\cosh h\,k_4(h)^2
=16\operatorname{sech}^3h-48\operatorname{sech}^5h+36\operatorname{sech}^7h.
\]

It is nonnegative, `g(0)=4`, and the ratio is `e^(-u/2) E g(sqrt(u) Z)/4`, as in SB6. All signals, noises, fields and source normalizations in this calculation are those of the actual experiment.

## 4. Complete contour, recurrence and spectral proof

For the rectangle in SB7, `|cosh(R+iy)|>=sinh R` and `|exp(i xi (R+iy))|<=exp(pi |xi|)` on a vertical side. Its integral is therefore bounded by `pi exp(pi |xi|)/sinh R`, which vanishes for every fixed real `xi`. The other vertical side has the same bound.

On the top side, `cosh(x+i pi)=-cosh x`; the sign from this equality cancels the reversed orientation. Its contribution is `exp(-pi xi)` times the bottom integral. The only interior pole is `i pi/2`, with residue `exp(-pi xi/2)/i`. The residue theorem consequently gives

\[
(1+e^{-\pi\xi})\int_{\mathbb R}\frac{e^{i\xi h}}{\cosh h}\,dh
=2\pi e^{-\pi\xi/2}.
\]

Solving this equation yields `pi/cosh(pi xi/2)`. Evenness identifies the stated negative Fourier sign convention. The argument works at zero and at negative frequencies as written; no sign-dependent contour choice or transform-table identity is missing.

Directly differentiating `sech^p` gives

\[
(\operatorname{sech}^p)''=p^2\operatorname{sech}^p-p(p+1)\operatorname{sech}^{p+2}.
\]

For the positive integer powers used here, the function and the derivatives in both integrations by parts decrease exponentially. The transform of the second derivative is `-xi^2 I_p`, proving the recurrence with numerator `p^2+xi^2`. The denominators `2`, `24` and `720` in `I_3,I_5,I_7` are correct.

After factoring `(1+xi^2) I_1`, the remaining combination is exactly

\[
8-2(9+\xi^2)+\frac{(9+\xi^2)(25+\xi^2)}{20}
=\frac{\xi^4-6\xi^2+25}{20}
=\frac{(\xi^2-3)^2+16}{20}.
\]

Every factor in SB8 is strictly positive on the real axis. The transform and every polynomial multiple are integrable because the denominator has exponential growth. The original `g` is continuous and integrable. Fourier inversion and Fubini are therefore justified, and the centered Gaussian characteristic function contributes `exp(-u xi^2/2)`.

Including both `1/4` from the energy ratio and `1/(2 pi)` from Fourier inversion gives exactly the SB9 density

\[
\nu(d\xi)=\frac{(1+\xi^2)[(\xi^2-3)^2+16]}{160\cosh(\pi\xi/2)}\,d\xi,
\qquad r(\xi)=\frac{1+\xi^2}{2}.
\]

Inversion at zero gives `int nu=g(0)/4=1`. Thus it is an explicit probability measure, and the actual ratio is exactly its Laplace mixture. At `u=0`, inversion or continuity gives the result directly; no variance-zero Lebesgue Gaussian density is used.

## 5. All derivatives, exponential bounds and degeneracies

All moments needed to differentiate the mixture are finite. In particular `(sech^p)''(0)=-p` gives `g''(0)=-60`; differentiating Fourier inversion gives `int xi^2 nu=15`, hence `int r nu=8`. These are independent hand calculations of the constants.

For every nonnegative integer `k` and every finite `u>=0`, differentiation is dominated by the integrable function `r^k` (and by the next such moment when taking the derivative at the endpoint). Thus

\[
(-1)^k f^{(k)}(u)=\int r^k e^{-ur}\,d\nu>0.
\]

The strict sign holds because `r>=1/2` and `nu` has mass one. This proves complete monotonicity and every asserted right derivative at zero, including `f'(0+)=-8`; it does not assume or imply a convergent Taylor series at zero.

Jensen applied to the strictly convex function `r -> exp(-u r)` gives the lower bound `exp(-8u)`. The support bound `r>=1/2` gives the upper bound `exp(-u/2)`. For positive `u`, the first is strict because the rate is nonconstant; the second is strict because `nu` has no atom at `xi=0`, the only point with rate `1/2`. The upper bound also proves the stated limit zero. Returning to original time multiplies the initial derivative by `q_i`, exactly matching the old PM scalar specialization.

The zero cases are correctly separated. If `F_i=0` or `q_i=0`, both unnormalized singleton tensors vanish, and no normalized zero-over-zero ratio is asserted. If `V=0`, the normalized budgets are undefined. For the specified nonnegative ferromagnetic Ising source, `V>=sum w_x^2`, so this last case is the zero source. The scalar mixture remains a separately defined function, without being assigned to an undefined channel ratio.

## 6. Complete independent check of the added SB12

Under the explicitly separate finite independent fair-spin prior, independent coordinate likelihoods leave a product posterior. Expand the single source occurrence by cumulant multilinearity. Each resulting term has variables from at least two independent coordinate groups unless its source index and all three observed indices coincide. Every such mixed-group cumulant vanishes.

Therefore the complete ordered tensor has exactly the entries stated in SB12:

\[
\mathcal T(h)=\sum_{i\in I}q_i^3w_i^2 k_4(h_i)^2,
\qquad \mathcal T(0)=4D_I,
\qquad D_I=\sum_{i\in I}q_i^3w_i^2.
\]

Each actual marginal `h_i` has the singleton law at strength `tq_i`. Taking the mean term by term gives the stated fixed positive mixture of `f(tq_i)` with weights `q_i^3w_i^2/D_I`. When `D_I>0`, the weights sum to one and every positively weighted coordinate has positive rate, so complete monotonicity in `t` follows directly. There is no hidden independence assumption between terms of a squared sum: the complete tensor was first reduced entrywise using the actual product posterior.

The denominator of each budget remains the full original `V=sum_x w_x^2`, including unobserved source coordinates. It cancels only in the ratio of the two budgets. Zero channels contribute zero; if `D_I=0`, the tensors vanish and no ratio is formed. The earlier `V=0` exclusion remains in force. This verifies SB12 without using the partial author check, and without representing an interacting Ising prior as independent spins.

## 7. Pointwise generator obstruction and its exact limitation

In SB13 the whole physical experiment is one fair spin, `X=w sigma`, `w>0`, with the retained prescription `lambda=w` and `q=1`. It satisfies source adaptation with equality and has `V=w^2`. PM2--PM4 justify the same time-consistent observation process `h_t=t sigma+B_t^0`; the posterior mean drift is `tanh h_t`. Its innovations generator is exactly

\[
\mathcal L=\tanh h\,\partial_h+\tfrac12\partial_h^2.
\]

Writing `m=tanh h`, `v=1-m^2`, differentiation of `K=-2wv(1-3m^2)` gives `K'=8wmv(2-3m^2)`. At `m=1/sqrt(3)`, these are `K=0` and `K'=16w/(3sqrt(3))`. The chain rule for `T=K^2` gives

\[
\mathcal LT=2mKK'+(K')^2+KK'',
\qquad \mathcal LT(h_*)=256w^2/27>0,
\qquad T(h_*)=0.
\]

For any finite real constant `C`, the continuous function `LT-C T` is strictly positive at this point and on an open neighborhood. The actual field density SB5 is strictly positive everywhere at each positive time, so this neighborhood has positive actual probability. This excludes an almost-sure pointwise inequality as well as an everywhere pointwise inequality. A finite deterministic time-dependent constant fails at each fixed positive time by exactly the same argument.

The conclusion is confined to homogeneous closure by the current value of `T(h)`. It does not refute a comparison with `T(0)`, an averaged differential inequality, or the decreasing averaged budget, which is already proved by SB9--SB11 in the same experiment. The observation rate is one in this explicit obstruction, so no generator-rate factor is missing.

## 8. Accepted increment and the remaining original problem

The additional proved statements within this bounded source comparison are the explicit positive spectral mixture, its all-strength complete monotonicity and quantitative bounds, the finite independent-spin mixture, and the complete scalar pointwise-generator obstruction. This review does not count the old singleton `Q<=J`, old binary polynomial/conditional-source mechanism or old PM initial dissipation as new theorems.

SB3 requires that the entire observation set be a singleton. Under an interacting multi-coordinate posterior, a background observation can change the binary bias and the two conditional-source coefficients; the original `F_i tanh h_i` formula cannot be inserted unchanged into each diagonal entry. SB12 avoids that problem only because it explicitly assumes a product prior.

The PM28 interface is correctly stated: its feature-covariance contraction is nonpositive, its fifth-cumulant square is nonnegative, and the source-leg and two-third-cumulant contractions have no asserted positive-time sign. The coupled positive-time payment relative to the original complete zero-field tensor remains unproved here. No dimension-independent Gronwall estimate, complete-observation passage for such an estimate, growing-scale original lattice budget, positive limiting fourth amplitude or conformal-limit closure is accepted or claimed.

Only `batch37-independent-review.md` and `batch37-independent-review-source.json` are new reviewer writes. I did not modify the candidate, its source/freeze, the partial author check, any existing canonical file, another unit or a remote ref. All mathematics was checked by hand. Python was invoked only as `uv run python` for text, JSON, byte equality and hash/LF/control-byte metadata; no mathematical program, enumeration, simulation, numerical or symbolic routine, or old checker was executed. Both completed review artifacts are fully read back before final byte identities are delivered.
