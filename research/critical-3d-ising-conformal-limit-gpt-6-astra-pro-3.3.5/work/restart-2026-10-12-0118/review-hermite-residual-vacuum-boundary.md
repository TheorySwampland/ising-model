# Complete nonauthor review of the Hermite residual and vacuum-denominator boundary

**Unit:** Ising 3.3.5. **Development reviewed:** 61. **Date:** 2026-10-12 UTC.
**Reviewer:** /root/remote_delta_oct12. **Verdict:** **PASS**, within the finite scopes specified below. **Mandatory revisions:** 0. **Blocking proof gaps found:** 0. This record issues **one complete nonauthor review vote** for this exact author package.

The reviewer had not read an unfrozen version and did not participate in the author's derivation, root's author-side discussion, or any pre-freeze revision. The reviewer's preceding authorship of Development 60 does not supply an input to Development 61, and the earlier review of Development 59 is not transferred as a vote here. Author self-checks and root's separate author intake remain author-side checks.

The original non-Gaussian conformal scaling-limit problem remains **OPEN**. The verdict certifies the new finite Hermite/current identities and the exact scope of the finite counterexample. It does not certify RF39, RP5, a uniform actual-law higher-energy payment, or an infinite-volume Hermite passage.

## 1. Exact text and actual review scope

The frozen author package is:

| File in this directory | UTF8 bytes | LF | CR | Git blob |
|---|---:|---:|---:|---|
| [hermite-residual-vacuum-boundary.md](hermite-residual-vacuum-boundary.md) | 26714 | 437 | 0 | 5428bfe495f9e05bf663654bfd8f2c0efc33c55f |
| [hermite-residual-vacuum-boundary-source.json](hermite-residual-vacuum-boundary-source.json) | 11055 | 188 | 0 | e35d0d9f0d1db4a6622192d9c6308926a3cb9a8e |

Both have a final LF. The main SHA256 is 136fbcb5ce09bab0b42296bf0416d0f064cf4bf3face8058cac69ea85d74fc86. The author-source SHA256 is b332f34db4253caf7a31e18b03ae453afd9da13ce756e24a31674b1638733fe9. These match the author freeze reported as 2026-10-12 02:24:55 UTC.

The reviewer read main LF 1–220 and 221–437 completely. The initial combined tool response had a global output truncation in the second part; LF 221–437 was then read separately in full, repairing that gap before any verdict. Author-source LF 1–188 was read completely and reread separately; its persisted JSON parsed. Every identity listed in its main/direct-input/context ledger was compared with the actual file bytes and matched. Such a byte check is not a body read or a mathematical proof check.

For the original interfaces, the reviewer additionally read [PM](../posterior-martingale-budget.md) LF 1–190 and 290–380, and [RP](../root-pair-posterior-budget.md) LF 1–170. These are bounded reads of 857- and 266-line manuscripts. The reviewer had read [RF](relative-sixth-flow.md) LF 378–545 during the immediately preceding continuation, with the same unchanged identity; this supplies only its RF39 target and boundary. No complete independent review of PM, RP or RF is asserted here. No body read of RM is claimed for this review; its identity was checked only to verify the author-source metadata. No external primary-paper body was newly read or adopted.

All 31 displayed HV formulas, the accompanying convergence and switching arguments, the source-free/null cases, the repeated-label treatment and the finite counterexample were checked by hand. The review did not use an all-order truncated-cumulant sign theorem.

## 2. The finite experiment, original terminal source and endpoint

HV1–4 reproduce the fixed-time experiment in PM1–3 and PM7–10 with the correct standardized record. For \(T>0\), PM's \(H_T/\sqrt T\) has the law of \(Y_T=\sqrt T\,s+G\). Its linear predictor is \(\sqrt T\,b_T\cdot Y_T=b_T\cdot H_T\), with
\[
 b_T=(I+TA)^{-1}f.
\]
The covariance calculation is \(E[XY_T]=\sqrt T\,f\) and \(\operatorname{Cov}(Y_T)=I+TA\). Orthogonality to the linear span makes the squared residual equal to PM's absolute response \(P_G-P_{\rm lin}\), without a variance factor. At \(T=0\) the posterior mean is its zero prior mean and both predictors vanish.

The source in the coefficient formula is exactly
\[
 Z_T=X-Tb_T\cdot s=X_{T,0},
 \qquad E[Z_Ts]=f-TAb_T=b_T.
\]
It is not \(X_{T,T}\). No intermediate-time response with a changed variance is substituted for \(N_X(T)\).

The source-active block reduction is valid. A positive-coupling path from \(i\) to a source vertex gives a strictly positive two-point current term; conversely disconnected positive-coupling components are independent. Since all \(w_x\) and \(G_{ix}\) are nonnegative, \(F_i=0\) means precisely that the component containing \(i\) has no source coefficient. The full covariance is block diagonal between these components and the source-active components. Its resolvent applied to \(f\) is zero on every source-free block, even if that block has operator norm above one. Those observations stay in the actual experiment.

On \(I_*\), the entrywise inequality \(Af\le f\) uses every original unobserved source coefficient on the right. The positive vector \(f_*\) and the symmetric nonnegative Schur test give \(\|A_*\|\le1\). The grouped series for \(T<1\) equals \((I+TA_*)^{-1}f_*\), has nonnegative terms, and implies \(b_T\ge0\). The resolvent identity then gives \(b_T\le f\). Finite continuity at \(T=1\) is sufficient because \(A_*\) is a covariance and \(I+TA_*\) remains invertible.

It follows that the physical coefficients of \(Z_T\) obey \((1-T)w_x\le z_{T,x}\le w_x\) for \(0\le T\le1\), with \(z_{T,x}=w_x\) off the observation set. This is the same PM17 source-cube statement at \(u=0\), and it does not compare mixed-field posterior fourth cumulants. Empty \(I_*\), zero rates and zero source require no division by a source mass or variance.

## 3. The actual density remains in the response

The constant \(|s(\sigma)|^2=Q=\sum_iq_i\) gives the normalized likelihood
\[
 p_T(y)=\varphi(y)E e^{\sqrt T\,y\cdot s-TQ/2}
       =\varphi(y)d_T(y).
\]
Gaussian completion proves \(\int\varphi d_T=1\), and the finite positive mixture gives \(d_T>0\). Bayes' rule therefore gives the exact identity
\[
 N_X(T)=\int\varphi(y)\frac{r_T(y)^2}{d_T(y)}\,dy,
 \qquad
 r_T=n_T-\sqrt T\,(b_T\cdot y)d_T.
\]
The actual integral is finite: its posterior mean is bounded and its linear predictor has a finite actual second moment. The review found no omitted power of \(d_T\), no replaced Gaussian clock, and no extra independent output sample.

HV7 and HV15 refer to different norms. The latter expands \(\int\varphi r_T^2\); it does not identify that norm with the actual response. The subsequent counterexample depends on keeping this distinction exact.

## 4. Hermite normalization and the unbounded multiplication step

HV8–9 use full ordered symmetric tensors. Differentiating the two generating functions produces \(k!\) bijections between the two labelled slot sets, hence
\[
 E_G[(B_k:H_k)(C_l:H_l)]
  ={\bf1}_{k=l}\,k!\langle B_k,C_k\rangle_{\rm HS}.
\]
Physical coincidences do not remove any of these occurrence positions.

For a bounded spin observable \(U\),
\[
 \|E[U s^{\otimes k}]\|_{\rm HS}
 \le\|U\|_\infty Q^{k/2}.
\]
The norm of its degree-\(k\) series term is consequently at most
\(\|U\|_\infty\sqrt{(TQ)^k/k!}\). The scalar ratio tends to zero. This proves absolute \(L^2(\varphi)\) convergence at every fixed finite \(T,Q\). The finite-atom generating identity gives the pointwise limit; an \(L^2\)-convergent subsequence identifies the same limit almost everywhere. No unproved Hermite completeness or uniform graph-size bound enters.

Multiplication by \(b\cdot y\) is not justified merely by ordinary \(L^2\) convergence. HV11–12 explicitly pay it. The creation tensor is \(\operatorname{Sym}(b\otimes M)\), whose norm is at most \(\|b\|\|M\|\); the contraction tensor has the same bound, before its factor \(k\). Their squared norm contributions, including the displayed \(T^{k/2}/k!\), are at most
\[
 (k+1)\|b\|^2\|M\|^2\frac{T^k}{k!},
 \qquad
 k\|b\|^2\|M\|^2\frac{T^k}{k!}.
\]
They have different degrees. Thus even their sum gives a sufficient bound with \(2k+1\); the author's larger \(2(2k+1)\) bound is valid. Its square roots remain summable with the moment bound. The \(k=0\) annihilation term is absent. This supplies the needed multiplied-series convergence and legitimate reindexing without treating \(y\) as a bounded multiplier.

## 5. Residual coefficients, parity and the first payment

At degree \(k\), the creation contribution after multiplication by \(\sqrt T\) has exactly the tensor
\[
 \sum_{a=1}^k(b_T)_{i_a}M_{k-1}(i_1,\ldots,\widehat{i_a},\ldots,i_k),
\]
in the common normalization \(T^{k/2}/k!\). The degree-\(k+1\) annihilation contribution in that normalization is
\[
 T\sum_j(b_T)_jM_{k+1}(j,i_1,\ldots,i_k).
\]
The first count is \(k/k!=1/(k-1)!\); the second is \((k+1)/(k+1)!=1/k!\). The second contribution combines with \(M_k(X)\) to give \(M_k(Z_T)\), while HV4 identifies the first-leg coefficient with \(E[Z_Ts_i]\). This proves the stated raw-moment defect \({\cal S}_k(Z_T)\) with no factorial loss.

Global spin flip removes even degrees, and HV4 removes degree one exactly. Degree zero is zero. Orthogonality and the established convergence then give HV14–15. The coefficients depend on terminal \(T\) through \(Z_T\), so this is a Hermite-degree expansion at fixed \(T\), not an actual-response Taylor series.

At degree three, zero prior means make \({\cal S}_3\) exactly \(\kappa_4(Z_T,s^{\otimes3})\). For higher odd \(k\), the raw defect is not a single truncated cumulant: already a repeated unit spin has \({\cal S}_5(\sigma)=1-5=-4\), whereas its sixth cumulant is \(16\). This hand check confirms why HV19 is not being used as an all-order cumulant-sign theorem.

The direct current sign below, multilinearity and \(0\le z_T\le w\) give the exact entrywise comparison in HV21, with mass \(T^3{\cal T}_0/6\). It controls only the degree-three term of the unweighted Hermite norm. The review found no step summing that payment over higher degrees or applying it to the actual denominator.

## 6. Fixed-total-current switching, repeated roots and the defect sign

The normalized spin expansion gives \(m(L)=Z(\partial L)/Z_0\) with \(Z_0>0\). At fixed total current \(N\), a coloring of all labelled edge copies has weight \(\prod_eJ_e^{N_e}/N_e!\). The number of colorings with a fixed red/blue split gives the required product \(w_J(n_1)w_J(n_2)\). There is no extra factorial or vertex-normalization factor.

For each occurrence \(a\), the path selected on \(\{x\leftrightarrow i_a\}\) depends only on the total \(N\), not on colors. Flipping its copies changes the red boundary from \(\partial(x,L)\) to \(\partial(L\setminus a)\) and the blue boundary from empty to \(\{x\}\triangle\{i_a\}\). It is weight preserving and involutive. The target blue two-source current necessarily connects its distinct source vertices, so the target has no unpaid connectivity indicator.

If \(x=i_a\) physically, the empty path is correct: the two parity toggles cancel, the event is automatic, and the product is \(G_{xx}m(L\setminus a)=m(L\setminus a)\). Other coincidences are handled by parity while the sum still has all \(k\) occurrence positions. Positive-weight terms on zero-coupling edges have zero current, so no undefined \(0^0\) or artificial path is required beyond the usual zero-current weight one.

These facts prove HV18. The pair sum without an indicator is \(m(x,L)\), and summing the \(k\) switched equalities gives the exact HV19 factor \(K_x-1\). Every union component contains an even number of n1 boundary vertices. Reducing all labelled multiplicities mod two shows that it also contains an even total number of \((x,L)\) occurrence labels. The marked root component contains \(1+K_x\), so \(K_x\) is odd and at least one. Its singleton component remains present when the root carries no positive current. This proves the nonnegative sign pointwise in every positive-weight pair summand.

For \(k=1\), \(K_x=1\) and the defect vanishes. For \(k=3\), the only alternatives are \(K_x=1\) and \(K_x=3\), with factor zero or two. The latter means that all four marked occurrences lie in the complete union root component, including repeated-label cases. Summing nonnegative physical source coefficients and all rate factors proves HV20.

Only \(Z_0^2\) is divided out. There is no division by \(G_{xi}\), \(F_i\), \(Z(\partial(x,L))\) or an auxiliary zero-mass current channel. This full-\((k+1)\)-source current plus vacuum pair is also explicitly different from RP's original root-pair law \(Q_k\) and its Gram-biased \(\Pi_0\). The identity supplies no comparison of those laws.

## 7. The independent-spin family rejects the stated norm replacement

For HV22, every site is observed and every source coefficient is positive. Independence gives \(F_i=w_i\), so \(q_iF_i=w_i^2\le w_i\), including \(N=1\). The covariance is diagonal with maximum entry one. Thus these are members of the stated finite adapted class, with no source-free component available to remove.

A one-source fourth cumulant in independent spins vanishes unless all four physical occurrences are at one site. The complete ordered tensor therefore has energy
\[
 {\cal T}_{0,N}=4\sum_iw_i^2q_i^3
              =4(1+N^{-2/3}),
\]
which tends to four. The variance \(1+N^{1/3}\) is not used in its place.

For one binary coordinate, Gaussian completion gives \(\int\varphi_1d_a^{\rm bin}=1\) and
\[
 \|d_a^{\rm bin}\|_2^2
 =e^{-a}(1+e^{2a})/2=\cosh a.
\]
The derivative of \(r_a^{\rm bin}\) at zero is
\(e^{-a/2}\sqrt a\,a/(1+a)>0\) for \(a>0\). Hence \(c_T>0\) for each fixed \(T>0\); its Gaussian \(L^2\) finiteness follows directly from the displayed exponential-linear formula.

HV26 includes the original optimal linear subtraction because \(A\) is diagonal: each physical weight \(w_i\) contributes \(w_i r_{Tq_i}^{\rm bin}\) times the other coordinates' densities. Distinct summands are odd in different coordinates and even in the rest, so their Gaussian inner products vanish. Their squared norms therefore add exactly as in HV27.

With \(a=T\varepsilon\), the root term alone gives
\[
 \|r_{T,N}\|_2^2
 \ge c_T\cosh(T\varepsilon)^N
 \ge c_T\bigl(1+(T^2/2)N^{1/3}\bigr).
\]
Both inequalities are hand consequences of \(\cosh u\ge1+u^2/2\) and \((1+x)^N\ge1+Nx\). Dividing by the original bounded \({\cal T}_{0,N}\) proves divergence for every fixed \(0<T\le1\). No asymptotic expansion at a growing dimension is needed.

The rejected statement is precisely a graph-independent finite \(C(T)\) with \(\int\varphi r_T^2\le C(T){\cal T}_0\) throughout the finite HV1 class. The family has independent spins and the explicitly chosen weights \(1,\varepsilon,\ldots,\varepsilon\), so it establishes no counterexample to the prescribed critical lattice state or its Gaussian \(w_R,q_R\).

## 8. The actual cancellation and the numerical constants are complete

Dividing HV26 by its original product density leaves the sum of the single-coordinate actual residuals. The actual output law is a product of even densities, and each summand is odd with zero actual mean. Hence
\[
 N_{X_N}(T)=n_{\rm bin}(T)
               +N\varepsilon^2 n_{\rm bin}(T\varepsilon)
\]
holds exactly. In the root contribution to HV7, every background density is now integrated once and contributes one, instead of \(\cosh a\). Cross terms vanish under that same actual law; no independent copy of the whole output has been introduced.

For \(|\tanh h-h|\le |h|^3/3\), the integrand \(\tanh^2v\) is bounded by \(v^2\). Writing
\(\tanh h-h/(1+a)=(\tanh h-h)+ah/(1+a)\)
and squaring gives the author's \(2|h|^6/9+2a^2|h|^2\) bound. With \(h=a\sigma+\sqrt a G\),
\[
 Eh^2=a+a^2,\qquad
 Eh^6=15a^3+45a^4+15a^5+a^6.
\]
The coefficients follow by the binomial formula and \(EG^2=1,EG^4=3,EG^6=15\); these one-dimensional moments follow by Gaussian integration by parts. For \(0\le a\le1\), the two bounds are \(2a\) and \(76a^3\). Thus
\[
 n_{\rm bin}(a)\le(152/9+4)a^3=(188/9)a^3.
\]
Substituting \(a=T\) and \(a=T\varepsilon\) gives
\[
 N_{X_N}(T)\le (188/9)T^3(1+N\varepsilon^5)
            =(47/9)T^3{\cal T}_{0,N}.
\]
All factors and powers in HV29–31 match. No sharpness claim is needed. The background contribution tends to zero, while the unweighted numerator norm diverges, so the manuscript isolates a failure of the proposed intermediate norm without asserting failure of the actual response bound.

## 9. Unpaid interfaces and final review disposition

The current identity does not justify selecting three extra root pins and factoring the rest into an independent pairing law. A remaining-source current after a switching step can still contribute to root connectivity. The manuscript correctly retains this as an unpaid step.

Even a later estimate of higher raw-moment defects must address the actual \(d_T\) denominator or perform a justified connected cancellation first. HV28 rules out the particular whole-unweighted-numerator shortcut on the specified finite class. It leaves open a connected expansion, a different useful norm, a direct actual-law estimate, and a paid same-original-\(\Pi_0\) argument.

The source record accurately separates those claims from the following unresolved statements:

- RF39's original positive-time eighth-energy fee, with its lower limit outside the weighted time integral.
- RP5's same-output, Gram-biased posterior Hessian/score payment.
- Any uniform observation-dimension, fixed-real-\(R\), infinite-current or full-observation passage of the Hermite expansion.
- The complete original non-Gaussian conformal scaling-limit conjunction, including its fixed amplitude and scaling dimension, pure-power normalization, all-real-mesh uniqueness, full scalar OS and regularity requirements, and special-conformal covariance.

**Final disposition: PASS, no mandatory revision.** This is one complete independent review of the exact frozen Development 61 author pair and its finite scope. The author package itself remains historically at zero review votes at its own freeze; this later record supplies the new vote without rewriting that history.

Only the two newly authorized review files are written by this reviewer. No author file, earlier review, other unit, guide, human status file or Git reference is modified. The proof checks above were manual. Code was restricted to file retrieval, text, UTF8/line endings, paths, JSON parsing and cryptographic/Git-blob identities. No mathematical program, enumeration, numerical experiment, symbolic calculation or formal prover was used. Root controls publication. Old-session backend termination and complete unpublished-work recovery remain UNKNOWN.

