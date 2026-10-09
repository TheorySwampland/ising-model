# Independent review of MQ: magnitude-adapted physical information

Reviewer: transport_review. Author: new_unit_intake. Unit Ising 3.3.3. **Verdict: PASS, with zero mandatory corrections**, for MQ1–22 and all accompanying closure, source, original-model and limit statements in the frozen manuscript. This is one complete nonauthor review of MQ. It is not another review vote for GP or any ancestor, and does not establish a complete-posterior estimate or the original conformal-limit objective.

## 1. Object, roles and actual source scope

I contributed no MQ proof step, residual example, amplitude envelope, conditional-space construction or asymptotic calculation before receiving this frozen candidate. Root supplied the question and navigation, as disclosed by the author, and is not counted here as an independent reviewer. My immediately preceding GP review was a separate nonauthor task, not authorship of GP or MQ. The author's ledger is an analytic self-check and is not an independent vote.

The reviewed main is magnitude-adapted-low-degree-physical-information.md: **16196 bytes, 224 LF, 0 CR**, SHA256 **0f41a892a975f4f5d5e5e47da60200333cb4e0e6f8e22f23c5cf356eda2a959a**, Git blob **5b275b2c93b5ea8cb46a543d0e6559b1483ac144**. I read the entire main, the entire 15-LF author ledger and the entire 88-LF source ledger. All nine objects bound by the author freeze were independently recomputed in bytes/LF/CR/SHA256/Git blob and matched. Its freeze is **2837 bytes, 83 LF, 0 CR**, SHA256 **65ee5bb8d51ca12211d507c20ad359dc2f0062f450f433da0452221443bd85ed**, Git blob **07d46a3f54753e1118126770da1ecca4974f6847**. The whole ten-file author packet is preserved unchanged in author-packet/.

The six source bodies are byte-identical to the exact copies used in my preceding GP review. The actual semantic scopes below are mine, not inherited from the author ledger.

| Source | My retained scope from the immediately preceding GP review | Fresh MQ source reading | Git blob |
|---|---|---|---|
| GP | Entire LF 1–211, independently reconstructed and reviewed | No new full reread claimed | d812c92d140002011736b5a371658913ba1a44c7 |
| PAI | Entire LF 1–206 | LF 30–145 and 170–206, 153 LF | 72bbf7de08cab724b94e54a0f10aad18d11edd46 |
| QPI | Entire LF 1–235 | No new full reread claimed | dccb561ef5622979588bc2f255a1ef64f879f926 |
| DL | Entire LF 1–260 | No new full reread claimed | cf9f9bd99ef60932fd6b06c664d91444eefe5314 |
| QT | LF 1–107 only | No new full reread claimed | edeec517af62002f83b4e71ca8fd41cb6abe7e49 |
| PC | LF 1–135 only | No new full reread claimed | 976edf3ed315f4355ad877cbfa6b2fbf8605a3aa |

PAI/QPI/QT/PC are bound in the exact source ledger to commit cc0e236eb3384b932223e6f150f04412ed4da9d5; DL to ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2. GP is the unchanged local frozen dependency. I do not claim a fresh remote check, fresh whole-repository search, full reading of QT's later LF108–374 or PC's later LF136–361, or a new reading of upstream reviews.

MQ accurately preserves the historical statement that GP review was pending when MQ was written. Its dependency has since received my separately frozen PASS review, SHA256 **3a5df3c045d346f4228d53ce0e0b8ce70b0a6cea360e2c48a80be6b875c0b1a7**, Git blob **6071787dd5e83eba2cf20fb79022d650b621ce78**. The GP review freeze SHA256 is **2397fce031dc84fb9b73b68e5cc7d6dbf3b95d9b823b4ebaa5b629e05269042b**, blob **def50e2c5affe69d6246ca14ae3ceb7fd4e40228**. Those review/status files are copied into gp-review-status/; their complete original GP bound archive remains in the independent GP review directory. No pending-at-writing sentence in MQ or GP was rewritten.

This review uses analytic reconstruction. **Zero mathematical programs, zero symbolic checkers, zero numerical scans and zero test replays** were run. The Python operations used for identity checks and exact source copies are metadata operations, not mathematical tests.

## 2. The full magnitude record is ancillary, and its conditional channel is genuine

For one Gaussian observation and either latent sign, the density of \(a=|N+\sqrt r\,\sigma|\) on \(a>0\) is \(\varphi(a-\sqrt r)+\varphi(a+\sqrt r)\). Thus it is independent of the sign. Given both entire latent spin fields, the magnitude density of any finite copied set is the same product, independent of those fields. Consistency of these finite-coordinate laws proves the corresponding independence for the countable whole magnitude record \(\mathcal M\). It also proves independence of its copied coordinate pairs. Repeated physical sites do not alter this: the copied noises are independent even when their latent spins agree.

Given a magnitude and its latent spin, the sign bias is \(\sigma\tanh(\sqrt r\,a)\). Multiplying the two independent replica factors gives exactly MQ5, with \(\theta_i=\tanh(\sqrt{r_i}a_i)\tanh(\sqrt{r_i}a'_i)\). The conditional product kernel depends on the latent pair only through \(q\). Conditioning further from the latent pair to \(q\) therefore leaves the product intact. Because \(\mathcal M\) is independent of the latent fields, the conditional prior of \(q\), and the original source functions \(d_R,m_R\), do not change.

The conditional bit \(U_i=\xi_i\) has mean \(\sqrt{e_i(\mathcal M)}q_{x_i}\), with \(e_i=\theta_i^2\), and second moment one. This is exactly the finite GP moment/independence structure, together with parity. There is no use of the unconditional PAI reliability \(\bar e_i=ET_i^2\) in place of this random conditional reliability. For a finite positive precision, \(0<e_i<1\) almost surely. A zero-rate sign is independent fair noise conditional on \(\mathcal M\) and all other signs; averaging it out cannot worsen a projection bound and preserves the degree ceiling. It can be omitted when applying GP. Conditioning on its magnitude, if retained in \(\mathcal M\), is harmless.

This construction credits PAI correctly: PAI already contains magnitude ancillarity, the conditional BSC and the source-insertion property. MQ is using that actual kernel, not inferring source insertion merely from existence of a conditional distribution of raw physical outputs.

## 3. The larger Hilbert space and the exact residual example

For a fixed finite sign set \(I\), bounded measurable coefficients in the entire \(\mathcal M\) give the finite conditional-Walsh polynomial of MQ6. The span allows a magnitude-only constant term. If a finite polynomial with measurable, almost-surely finite coefficients is square-integrable, cut on the event that all its finitely many coefficients are bounded by \(n\). The truncated polynomial is in the defining span; its difference from the original is the original polynomial times the complementary indicator, so dominated convergence of its squared norm proves the asserted inclusion. Individual coefficients need not separately belong to \(L^2\).

A bounded function of \(k\) complete quotient coordinates has an algebraic Walsh expansion over the \(2^k\) sign patterns. Its coefficients are bounded functions of those coordinates' magnitudes, regardless of the conditional sign distribution. Truncating a general \(L^2\) function establishes the same inclusion by closure. Thus the stated closed linear span of arbitrary few-coordinate continuous functions is genuinely contained in \(\mathcal H_k^{\mathrm{mag}}\). The latter is larger, since coefficients can use all magnitudes. This is different from polynomials with fixed coefficients in the unconditional local posterior variables \(T_i\). Selection of a finite set of signs using magnitudes can also be approximated by restricting the selection to finite initial observer sets; no outcome-independent coefficient bound is required in the limiting space.

For the explicit control variate, write \(H_i=e_i-\bar e_i\). It is a function of an ancillary magnitude pair, independent of the latent spin fields and of all other copied outputs. Therefore \(E[d_RH_iT_j]=0\), \(E[H_iT_j]=0\), and \(E[(H_iT_j)^2]=v_i\bar e_j\). It is not independent of its own \(T_i\). Conditional on magnitudes and \(q\), the product expectation is \(E[T_iT_j\mid\mathcal M,q]=e_ie_jq_{x_i}q_{x_j}\). Consequently

\[
E[T_iH_iT_j]=v_i\bar e_jc_{ij}.
\]

This independently reproduces MQ8–9. With subtraction coefficient \(c_{ij}\), the norm in MQ10 is

\[
E(T_i-c_{ij}H_iT_j)^2
=\bar e_i-v_i\bar e_jc_{ij}^2.
\]

The original source covariance remains \(\bar e_iF_R(x_i)^2/V_R\). Since \(e_i\) is nonconstant at every finite positive precision, \(v_i>0\); thus the reduction is strict if \(c_{ij}>0\) and the other rate is positive. The bound \(v_i\le\bar e_i(1-\bar e_i)\), together with \(\bar e_jc_{ij}^2\le1\), gives the safe lower bound \(\bar e_i^2>0\). This checks strict improvement of the single-coordinate Rayleigh ratio when its source covariance is positive. It does not compare with the optimum over all additive estimators, which the author explicitly does not claim.

Locally \(H_i\) is orthogonal to \(T_i\) by the fair marginal sign, and to source functions by ancillarity. Multiplication by \(T_j\) destroys the cross-orthogonality to \(T_i\). The product \(H_iT_j\) is a conditional-Walsh degree-one function with magnitude-dependent coefficient, but involves a repeated power \(T_i^2T_j\) in the old variables. Hence this example is compatible with PAI's additive result and GP's old square-free convention. It does not refute an original Ising source inequality.

## 4. The countable amplitude event and its broader weight

MQ11 implies \(r_*\le1/(\sqrt{72}L)\), hence every Gaussian shift is at most one. If \(a>1+\sqrt{2(L+x/4)}\), then the absolute centered Gaussian exceeds \(\sqrt{2(L+x/4)}\). The two-sided tail is at most \(2e^{-L-x/4}\). Counting both replicas and all \(M\) copied planes gives the factor \(4M\); summing over the transverse lattice gives \(CMR^2e^{-L}\). The countable union bound is valid and requires no independence between bad events. The growing transverse threshold is essential: a constant threshold would fail on an infinite plane. Zero-rate coordinates and coincident planes remain covered by this upper bound.

For \(z=L+x/4\ge1\), the first scalar inequality follows from
\((1+\sqrt{2z})^2\le6z\); at \(z=1\) there is a positive margin and the difference increases. The second follows from the stated logarithmic derivative of \((1+x/4)^2e^{-x/2}\), which is nonpositive on \(x\ge0\). Thus

\[
e_i=\theta_i^2\le r_i^2a_i^2(a'_i)^2
\le36L^2\alpha_j^2\Lambda_R^{-2}e^{-x/2}.
\]

This proves MQ14 with exactly the displayed constant and the wider weight \(\zeta_R\). MQ11 then ensures every conditional reliability is at most \(1/2\) on the good event. No such assertion is used off that event.

The wider weight requires a new estimate, and MQ supplies it rather than replacing \(\zeta_R\) by \(\zeta_R^2\). Set \(T_2=36L^2S_2\), retaining the original radius, source and \(\Lambda_R\). The first source sum satisfies

\[
A\le C T_2\Lambda_R^{-2}R^2\lambda_R^4/V_R^2
\le C T_2R^{-2}.
\]

For \(B\), the fourth power of QT3 gives a summable in-plane power-six kernel with coefficient \(C\lambda_R^4R^{-6}\), and a constant far term \(C\lambda_R^4R^{-12}\). The doubly weighted sums are \(O(R^2)\) and \(O(R^4)\). After \(\Lambda_R^{-4}\asymp R^4/\lambda_R^4\), the resulting bound is \(CT_2^2(1+R^{-4})\), absorbed into MQ15. These estimates use \(\sum\zeta_R=O(R^2)\) and \(\zeta_R\le1\), so they do not require the narrower profile.

For \(\kappa\), QT's squared kernel has summable in-plane power three. The weighted row is at most \(CT_2\lambda_R^2\Lambda_R^{-2}(R^{-3}+R^{-4})\le CT_2/R\). The positive Schur weight is \(\sqrt{e_i(\mathcal M)}\) on the retained positive-rate coordinates. Arbitrary height differences can be discarded in this upper bound; all copied planes are summed through \(T_2\). The diagonal and physical coincidences are included. These calculations use the same original SQ and PC's complete-Gaussian norm calibration; no newly selected profile norm, radius or subsequence enters.

## 5. Conditional projection, bad-record source cost and closure

On the good event, the finite GP proof applies to the conditional BSC because its proof uses precisely the conditional independence, first and second moments, parity and original spin-source coefficients established above. It does not require the conditional bit to be the deterministic-unconditional physical posterior from PAI. Applying its explicit constants with MQ15 gives MQ16. The independence of \(\mathcal M\) from the full latent pair also means that conditioning does not change the target squared norms.

The bad-event estimates are

\[
E[d_R^2\mid\mathcal M]\le
E[(XX'/V_R)^2]=1,\qquad
E[(m_R-1)^2\mid\mathcal M]\le
EX^4/V_R^2-1\le2.
\]

Replica independence pays the first equality. Conditional expectation contraction and the ordinary ferromagnetic fourth-moment Wick bound pay the second. These are genuine norms in the original law, not boundedness assumptions on individual source realizations. Magnitude independence is what allows these same constants in every fiber; without it, a probability-only exceptional cost would not follow.

For each finite candidate polynomial the conditional covariance estimate is pointwise. Integrating its absolute value and applying one Cauchy–Schwarz gives

\[
|E(hP)|^2
\le E[b(\mathcal M)]\,E[P^2].
\]

Thus the exceptional contribution is at most its probability times 1 or 2, rather than its square root or an unbounded source factor. Since the good bound is deterministic after the envelope, \(Eb\le D_k+\eta\) or \(E_k+2\eta\), even if the written upper bound \(\eta=CMR^2e^{-L}\) exceeds one. No measurable optimizer, Gram inverse or selection theorem is used. Hilbert-space closure extends the estimate to MQ6 and its larger coefficient limits.

Conditional one-replica reversal fixes all magnitudes and flips every \(q\) and \(\xi\). Opposite parities are therefore orthogonal in each fiber, also for magnitude-dependent coefficients. The even target has zero covariance with every magnitude-only term and every degree-one conditional sign term. Its projection onto \(\mathcal H_1^{\mathrm{mag}}\) is exactly zero. Constants and possible control-variate cancellations in higher degrees remain covered by GP's actual triangular norm bound.

## 6. Original schedule, growing degree and limits

For fixed per-copy strength, PAI12 bounds the original NDT plane count by \(M_R=O(\sqrt{\log\log(3+R)})\). Hence \(S_2=\alpha^2M_R\), without conditioning or reweighting the height list. With \(L_R=8\log(3+R)\), the actual bound \(\Lambda_R\ge c\sqrt R\) makes MQ11 eventually true. The tail cost is \(R^{-6+o(1)}\).

The effective strength has

\[
T_2=O_\alpha((\log R)^2\sqrt{\log\log R}),\qquad
\log(1+T_2)\le2\log\log R+o(\log\log R).
\]

At \(k_R=\lfloor\sqrt{\log R/\log\log R}\rfloor\), the logarithm of the GP prefactor is \((1/2+o(1))\log R\). The odd and even strength exponents each equal \(k_R^2/4+O(k_R)\), and therefore cost at most another \((1/2+o(1))\log R\). These two costs give the claimed odd \(R^{-1+o(1)}\) and even \(R^{-2+o(1)}\) bounds after adding the smaller exceptional term. The stronger constant-coefficient GP24 exponents have not been imported unchanged. Choosing the largest matching-parity degree below \(k_R\), and integer rounding, changes only lower-order terms. At little-o of this degree scale both logarithmic costs are \(o(\log R)\), giving the stated \(R^{-2+o(1)}\) and \(R^{-3+o(1)}\) alternatives.

At fixed radius, the same free-state and summable-source passages used in GP retain the original \(G,F,V\) and source functions. The conditional magnitude/sign kernel can be constructed directly on that infinite state. The amplitude event already covers the whole countable observer. Each polynomial uses finitely many signs, even though its coefficients may depend on the whole magnitude record; the conditional proof is uniform for every such polynomial. Its closure is taken at fixed radius and finite selected degree. Only after this does the radius and its chosen degree vary. This justifies the stated order without finite-volume conditional-disintegration convergence, an infinite matrix inverse or an observer-uniform moment-series expansion.

All bounds are uniform for every deterministic ordered height list, including repetitions. Conditioning on independently observed location metadata and then averaging preserves them. No new height prior, source prior or physical covariance normalization is introduced.

## 7. Attribution and disposition

The attribution boundary is accurate. PAI already provides magnitude ancillarity, conditional BSC and source insertion. QPI and GP supply the earlier polynomial proof architecture, with GP's explicit degree constants and compulsory even source-path operator factor used as a genuine dependency. QT/PC/DL retain their original geometric and spin-moment contributions. MQ adds the precise residual control variate, the complete-plane amplitude envelope and its integration into the magnitude-adapted conditional-Walsh class. The few-coordinate continuous-function inclusion follows from the algebraic Walsh expansion, not from identifying continuous functions with the old fixed-coefficient polynomial class.

This is a substantive enlargement of the controlled observation space, but it still supplies no approximation theorem putting every full-posterior estimator at the displayed growing degree. It does not establish the full weak even-source budget, a hard-allocation transfer, a native positive information floor, a positive non-Gaussian amplitude, or the original conformal-limit statement. The old raw physical reconstruction and hard-record lower bounds remain different observations. Historical source and review objects need no retrospective editing.

**PASS, zero mandatory corrections.** The finite/fiber identities, original same-SQ bounds, bad-record cost, observer closure and MQ22 growth exponents have been independently reconstructed above. This counts as one complete nonauthor review of MQ, with zero extra GP/ancestor votes and zero mathematical program executions. All frozen author and prior review objects remain unchanged.
