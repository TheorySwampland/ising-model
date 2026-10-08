# Complete nonauthor review of strength-homogeneous Fisher and subset prediction

Adopted in Ising 3.3.3, batch 75, as one complete independent nonauthor review of [SHF1–SHF25](strength-homogeneous-fisher-and-subset-prediction.md). The frozen 362-LF report is unchanged. The reviewer's earlier DO review and ID/IHR/CT author roles remain disclosed; this does not add another review of those earlier results. [Exact source and postfreeze scopes](../input/strength-homogeneous-source-audit.md).

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **current_six_degree_continuation**.
**PASS for SHF1–SHF25 and all ten sections, with no mandatory mathematical or scope correction.**
The complete frozen 327-LF author manuscript was independently reconstructed after its freeze. This report preserves the genuine free-domain law, original normalization, exact strength range, target class and order of limits.

## 1. Exact object, participation and conclusion

The reviewed manuscript is strength-homogeneous-fisher/strength-homogeneous-fisher-and-subset-prediction.md:
**25,735 UTF-8 bytes / 327 LF**, SHA256 **a902c7341afe13498aae6f6f06975b363515b95d97850266f7437a918cd09b8a**, Git blob **dadd060e01836d17562e7033f2c3703b092e2c98**.
Its complete author ledger, identity protocol and freeze were also fetched, hashed and read. Their exact identities are in this review's ledger. No author artifact was edited.

Root and retained_profile_continuation are the authors of SHF. I did not read or contribute to the SHF derivation, proposed target extension, matrix cancellation, draft, or repairs before its 13:13:45 UTC author freeze. I was deliberately kept outside that work. My previous complete nonauthor review of DO is an input review, not a second independent vote for DO here. My earlier ID, IHR and CT author roles and other earlier reviews are retained; none is represented as independent certification of those same works. In particular the current SHF conclusion uses only the finite DO10/DO14 input and Gaussian analysis, not DO's current-law average.

The accepted conclusion is the finite-scale inequality
\[
 0\le P_{H,I,\boldsymbol d}(X_b)-P^{\rm lin}_{H,I,\boldsymbol d}(X_b)
 \le {\mathfrak C}_\beta t^3 e_R
       \sum_i\frac{b_i^2}{q_i},
 \qquad 0<t\le\beta/4,\quad 0\le d_i\le t,
\]
with \(0<\beta\le\alpha_0\le1/64\) fixed.
Here \(H\) has its actual zero-field induced free law, deleted coordinates are zero signals, \(I\) is the actual deterministic observed subset, the physical precision at \(i\) is \(d_iq_i\), and the target may be supported outside \(I\).
The source quantities \(q_i=w_i/\lambda\), \(V\), and \(\delta_R\) are always those of the original full critical state.
The general target class is \(\sum_i b_i^2/q_i<\infty\), including every finite target.
For \(|b_i|\le B w_i/\sqrt V\), the weighted coefficient norm is at most a fixed constant times \(B^2\). Thus SHF25 is uniform over the stated deterministic arrays, domains, subsets and arbitrarily small positive strength schedules.

The assertion is an upper bound on excess over the optimal deterministic linear predictor. It becomes small on a specified branch of the same SQ list with original \(\delta_R\to0\). It does not establish the existence of that branch, a native lower bound, a hard-spin background theorem, a plane-screen mean estimate, or the original conformal limit.

## 2. Direct inputs and exact reading boundary

All four author objects and all fourteen listed mathematical/context source objects were independently fetched as exact UTF-8 blobs and checked in all four identity fields.
Ten sources at the common immutable 0eb10c152860aa4cde9131324bb10ef709541679 checkpoint were also checked against the previously fetched complete, untruncated 4,483-entry tree.
QT and QTR were freshly fetched at their distinct d7ce0b949db860c7a5d6458c148b97fc6431edb0 paths and their full returned strings equal the separately fetched blobs.
The two raw DO objects are bound directly by their frozen Git identities.

| Source group | Actual reading in this review | Use |
|---|---|---|
| DO | Fresh complete 489 LF, with DO1–DO14 and Section 5 independently rechecked as the direct input | Genuine-domain strong-channel density error, inverse moment and original parameters |
| DO independent review | My unchanged complete 275-LF review from the immediately preceding DO task, re-fetched and identity-verified here; its complete original reading is retained | One historical input review, not another review vote |
| HC extraction | Fresh complete 40 LF; entropy, log-Sobolev and hypercontractive proof reconstructed | Sole additional analytic source |
| MP and MPR | Fresh complete 346 and 255 LF | Fixed-positive-strength overlap and correct strong-to-weak residual history |
| WF, WFR and coordinating strength audit | Fresh complete 288, 278 and 105 LF | All-finite-strength Fisher and growth-window distinction; participation |
| UE and UER | Fresh complete 221 and 256 LF | All-strength energy and target-support distinction |
| QT and QTR | Fresh LF238–290 and LF201–232, respectively; my earlier complete CT-source reads retain their own history | Only compact-plane normalization and its profile height |
| CG and CGR | Fresh LF1–55 plus LF241–276, and LF1–33 plus LF114–150, respectively | Bounded overlap-only check of the independent-vacancy law, conclusions and final canonical binding |

This amounts to nine newly complete source texts, four explicitly partial context texts, and one retained complete source review. Three unchanged DO-review provenance objects were also reverified from their previously frozen exact strings.
A combined UER display elided a word; its entire final portion was reread untruncated before recording completeness.
The author ledger's initial combined display also truncated; its complete tail was reread.
The source ledger records all exact intervals, rather than converting fetch/hash equality or an earlier author's full reading into this reviewer's new reading.

No new primary-paper retrieval was required for the new finite Gaussian argument.
HC contains the complete elementary proof used below.
DO's CLK/FO/MG/BD ancestry and its primary DSS/transport scopes retain the exact preceding DO review records; they are not advertised as freshly audited again.
DO's transport and original-current components are not SHF premises.
The source's excluded unproved labelled Hermite inequality is not used.

## 3. Original covariance bound and the strong matched input

For a finite observation set \(L\), put \(\xi_i=\sqrt{q_i}\zeta_i^H\), where \(\zeta_i^H\) is the spin on \(H\) and is zero otherwise.
The matrix \(K=E_H\xi\xi^{\mathsf T}\) is positive semidefinite. Its nonnegative entries obey the original covariance majorant.
For the Schur vector \(v_i=\sqrt{w_i}>0\),
\[
 (Kv)_i=\frac{\sqrt{w_i}}{\lambda}
          \sum_{j\in L}G_H(i,j)w_j
 \le\sqrt{w_i}.
\]
The symmetric weighted Schur test gives \(\|K\|\le1\), including deleted rows. Equivalently one bounds an arbitrary signed quadratic form by the corresponding absolute-vector form. This does not assert \(G_H\preceq G\).

DO10 at the one fixed strength \(\beta\) supplies \(E_{\gamma_L}\nu_\beta^{-2}\le L_\beta^2\).
Its moment requirement \(2\beta<1\) is comfortably satisfied.
DO14 supplies
\[
 \|\nu_\beta-1\|_2^2\le\beta^3e_R
\]
uniformly in the finite genuine \(H,L\), using original \(q,V,\delta_R\).
The input is stronger than a finite Hermite truncation: it is the full matched \(L^2\) density bound.
The bounded \(e_R\) is the original infimum over fixed-degree estimates. Its vanishing is obtained with degree fixed before the scale limit and then degree increasing. No growth bound for those constants and no rate for \(\delta_R\) is used in SHF.

DO's fourth comparison and absolute cumulant argument were retained with all repeated physical labels. No general higher-cumulant sign or coupling monotonicity is added by this review.
The whitening of \(N(0,I+\beta K)\) preserves the inverse-moment expectation, so the reference in SHF3 is the correct standard Gaussian reference.

## 4. Non-symmetric degradation and the conditional direction

Let \(S=\operatorname{diag}(d_i)\), \(0\le S\le tI\), and \(D=\sqrt{S/\beta}\).
The actual coupling
\[
 Y_S=DY_\beta+\sqrt{I-D^2}\,N'
\]
has conditional signal \(\sqrt S\,\xi\) and independent standard Gaussian noise. Its noise covariance is exactly \(D^2+I-D^2=I\).
Since \(D C_\beta D+I-D^2=C_S\), the same transition sends the strong matched Gaussian reference to the weak matched reference.

Whitening gives the forward matrix
\[
 M=C_S^{-1/2}D C_\beta^{1/2}.
\]
The centered joint Gaussian reference has cross covariance \(E[z_S z_\beta^{\mathsf T}]=M\).
Therefore the conditional mean of the input \(z_\beta\) given output \(z_S=z\) is \(M^{\mathsf T}z\), with conditional covariance \(I-M^{\mathsf T}M\).
This proves exactly the author's \(T_M\) convention and \(\nu_S=T_M\nu_\beta\).
No reversal replacing \(M^{\mathsf T}\) by \(M\) is made.

Since \(C_S\succeq I\), \(C_\beta\preceq(1+\beta)I\),
\[
 r^2:=\|M\|^2\le t(1+\beta)/\beta
 \le(1+\beta)/4\le65/256<1/3 .
\]
The bound is sufficient without simultaneous diagonalization of \(S\) and \(K\).
Zero multipliers remain legitimate because both Gaussian conditional covariance matrices are nonnegative, in fact uniformly positive in the complementary noise direction.

For the inverse moment, positivity of the actual finite mixture gives \(\nu_\beta>0\) and \(\nu_S>0\).
Conditional Jensen for \(x\mapsto x^{-2}\) gives
\[
 E_\gamma(T_M\nu_\beta)^{-2}
 \le E_\gamma T_M(\nu_\beta^{-2})
 =E_\gamma\nu_\beta^{-2}.
\]
The last equality uses the two standard Gaussian reference marginals.
This verifies SHF9 with no anisotropic posterior Hessian assumption and no change to the actual prior.

## 5. Degree-four cancellation and both complete derivative sums

The actual whitened strong output has mean zero and covariance identity.
Consequently its first- and second-degree matched Hermite coefficients vanish exactly.
Spin flip gives evenness of its density, so every odd degree vanishes.
Its entire \(L^2\) chaos decomposition is therefore \(1+\sum_{n\ge4}f_n\), with squared norms summing to \(\epsilon_\beta\).

Singular-value decomposition of \(M\), followed by orthogonal coordinate changes, identifies \(T_M\) on degree \(n\) with the symmetric tensor action of its singular values. Hence
\(\|T_M f_n\|_2\le r^n\|f_n\|_2\).
The Gaussian number-operator identity gives
\(\|\nabla T_M f_n\|_2^2=n\|T_M f_n\|_2^2\).
For a deterministic input direction \(a\),
\(\|\partial_a f_n\|_2^2\le n|a|^2\|f_n\|_2^2\).
These are full ordinary Hermite-space identities and include repeated coordinate indices.

For completeness, HC derives Gaussian log-Sobolev by differentiating entropy under the OU semigroup:
\[
 \operatorname{Ent}_\gamma g
 =\int_0^\infty E\frac{|\nabla P_sg|^2}{P_sg}\,ds
 \le\frac12 E\frac{|\nabla g|^2}{g}.
\]
Apply this to \(g=f^2\), with positive regularization, to get
\(\operatorname{Ent}f^2\le2E|\nabla f|^2\).
Differentiating \(\log\|P_s f\|_{1+e^{2s}}\) gives a nonpositive derivative; truncation covers signed \(L^2\) input.
Thus the \(L^2\)-to-\(L^4\) contraction occurs at \(e^{2s}=3\).
For Hilbert-valued \(F\), the positive kernel gives
\(|P_sF|\le P_s|F|\); applying the scalar inequality proves the same contraction.
A homogeneous vector polynomial of degree \(m\) consequently has \(L^4\) norm at most \(3^{m/2}\) times its \(L^2\) norm, with no dimension factor.

Applying this to each degree-\((n-1)\) gradient, then using Minkowski and Cauchy–Schwarz in \(n\), yields
\[
 \|\nabla\nu_S\|_4^2
 \le\epsilon_\beta\sum_{n\ge4}n3^{n-1}r^{2n}.
\]
For a physical direction \(p\), write \(v=C_S^{-1/2}p\), \(a=M^{\mathsf T}v\).
Differentiation of the actual conditional-reference kernel gives
\(\partial_vT_M f_n=T_M(\partial_a f_n)\).
The input derivative has degree \(n-1\), so the corresponding bound is
\[
 \|\partial_v\nu_S\|_4^2
 \le\epsilon_\beta |a|^2
       \sum_{n\ge4}n(3r^2)^{n-1}.
\]
Putting \(x=3r^2\) and differentiating the geometric tail \(\sum_{n\ge4}x^n=x^4/(1-x)\) independently verifies the two exact sums:
\[
 \sum_{n\ge4}n3^{n-1}r^{2n}
 =\frac{27r^8(4-9r^2)}{(1-3r^2)^2},\qquad
 \sum_{n\ge4}n(3r^2)^{n-1}
 =\frac{27r^6(4-9r^2)}{(1-3r^2)^2}.
\]
In particular the directional sum has two fewer powers of \(r\).

The same estimates on any high-degree tail tend to zero by the finite \(\epsilon_\beta\) sum and \(3r^2<1\).
The derivative series thus converges in \(L^4\).
Its distributional derivative agrees with that of the \(L^2\) density, and the finite Gaussian-mixture density is smooth.
This identifies the full derivatives, rather than silently differentiating an uncontrolled infinite expansion.
No sign assumption for the Hermite coefficients appears.

## 6. Fisher bound and all strength factors

Hölder under the standard reference gives
\[
 \int\frac{|\nabla\nu_S|^2}{\nu_S}\,d\gamma
 \le\|\nabla\nu_S\|_4^2
        (E_\gamma\nu_S^{-2})^{1/2}.
\]
The inverse moment is precisely the one just transferred by Jensen.
Since \(4-9r^2\le4\) and \(r^2\le t(1+\beta)/\beta\), SHF13 and \(\epsilon_\beta\le\beta^3e_R\) give
\[
 I_\gamma(\nu_S)
 \le L_\beta\frac{108}{(1-3\bar\rho)^2}
       \frac{(1+\beta)^4}{\beta}\,t^4e_R,
 \qquad \bar\rho=65/256.
\]
This confirms SHF15 and its factor \(1/\beta\).
The reference strength \(\beta\) is fixed, so no bound uniform as \(\beta\downarrow0\) is claimed.
The physical Fisher is no larger, because its gradient is multiplied by \(C_S^{-1/2}\), whose norm is at most one.
The separate \(\chi^2\) bound follows directly by orthogonal chaos summation starting at degree four.
Neither bound is asserted as an infinite-dimensional Fisher convergence theorem.

## 7. Actual target score and cancellation of small precisions

For the moment take \(S>0\) and \(X=u^{\mathsf T}\xi\).
The target/output covariance is \(u^{\mathsf T}K\sqrt S\), and \(E Y_SY_S^{\mathsf T}=C_S\succeq I\).
Thus the optimal deterministic linear predictor is exactly
\(\ell_S=u^{\mathsf T}K\sqrt S C_S^{-1}Y\).

Direct differentiation of the physical Gaussian-mixture density gives
\[
 R_S(Y)=\sqrt S\,E[\xi\mid Y]-(C_S-I)C_S^{-1}Y.
\]
Its cross covariance with \(Y\) is zero.
Taking \(p=S^{-1/2}u\) gives \(p^{\mathsf T}R_S=m_S-\ell_S\).
The projection identity then proves
\[
 E m_S^2-E\ell_S^2
 =E(m_S-\ell_S)^2
 =\int\frac{|\partial_{C_S^{-1/2}p}\nu_S|^2}{\nu_S}\,d\gamma.
\]
Every expectation is for the actual prior and actual output. A Gaussian-prior posterior formula has not replaced the spin posterior.

The vector \(p\) is not uniformly bounded as a precision tends to zero.
It is correct to leave it unestimated.
Instead the derivative smoothing uses
\[
 a=M^{\mathsf T}C_S^{-1/2}p
 =\beta^{-1/2}C_\beta^{1/2}
       \sqrt S C_S^{-1}S^{-1/2}u
 =\beta^{-1/2}C_\beta^{1/2}(I+SK)^{-1}u.
\]
The middle cancellation has the order \(SK\), not \(KS\).
Both push-through identities in SHF19 follow by multiplying the finite matrices.
In particular
\[
 (I+SK)^{-1}=I-\sqrt S C_S^{-1}\sqrt S K
\]
is a valid inverse, also when a later limit makes \(S\) singular.
It gives \(\|(I+SK)^{-1}\|\le1+t\), despite possible nonnormality.
Consequently
\[
 |a|^2\le(1+\beta)(1+t)^2|u|^2/\beta.
\]

Combining this with the directional derivative sum and Hölder proves
\[
 \Delta_{H,S}(u)
 \le \frac{L_\beta A_0(1+\beta)^4(1+\beta/4)^2}{\beta}
       t^3e_R |u|^2,\qquad
 A_0=108/(1-3\bar\rho)^2.
\]
This is the stated permissible common constant for SHF15 and SHF21.
The result uses neither \(K^{-1}\), a lower covariance eigenvalue, a lower precision, nor entrywise positivity of a resolvent.
Signed \(u\) and deleted target coordinates cause no difficulty.

## 8. Zero auxiliary rates and unobserved targets

For finite observed \(I\) and finite target support \(J\), take \(L=I\cup J\).
Since every original \(q_i>0\), the target coefficients correspond to the finite vector \(u_i=b_i/\sqrt{q_i}\).
Give each zero-rate coordinate in \(L\) an independent auxiliary rate \(\varepsilon\le t\), leaving the other rates fixed.
The positive-rate estimate applies with the same upper bound and without a factor depending on \(\varepsilon^{-1}\).

At fixed finite \(H,L,R,t,u\), the actual mixture has finitely many bounded signal vectors.
Its density \(p_\varepsilon\) and target numerator \(n_\varepsilon\) converge pointwise as \(\varepsilon\downarrow0\).
Moreover
\[
 n_\varepsilon(y)^2/p_\varepsilon(y)
 \le\|X\|_\infty^2p_\varepsilon(y).
\]
The signal shifts stay in one bounded set, giving a common integrable Gaussian envelope \(C e^{-|y|^2/4}\).
Dominated convergence therefore proves convergence of the nonlinear prediction energy itself.
The linear energy converges by the covariance formula and \(C_S\succeq I\).
This proves continuity of the two scalar energies; no singular score limit is needed.

At rate zero, the coordinate is pure independent Gaussian noise, independent of the target and the remaining record.
Discarding it changes neither prediction energy.
The limit is exactly the desired observation-only experiment, even when \(J\cap I=\varnothing\).
This verifies SHF22, including empty records, arbitrary zero subsets and a target outside the observed support.
The argument does not claim that a score defined on \(I\) alone directly contains the posterior of an unobserved spin.

## 9. Genuine free domains, complete records and full targets

The ordered passages in Section 7 are sufficient.

First fix finite target and observation sets.
For an arbitrary induced \(H\), its stipulated free state is the limit of increasing finite free induced subsets.
Even spin moments converge by GKS and odd moments vanish, determining each finite marginal.
The finite-mixture argument just used passes both prediction energies.
The constants remain those of the original full model by DO's uniform input.
This constructs the declared free state, without asserting uniqueness of every boundary state on \(H\).

Next keep the finite target and exhaust a countable observed \(I\) with its fixed deterministic rates.
On one actual countable spin/noise experiment, conditional expectations converge in \(L^2\) along the increasing sigma-fields.
The finite deterministic linear spaces increase as well, and their projections converge to the projection onto their closed union.
Passing the two scalar energies preserves their difference and SHF22.

The covariance description of that closed linear span is also correct.
On \(\ell^2(I)\),
\[
 C_I=I+\sqrt S K_{II}\sqrt S,\qquad I\preceq C_I\preceq(1+t)I.
\]
The map \(a\mapsto\sum_i a_iY_i\), defined by finite partial sums in \(L^2\), has squared norm \(\langle a,C_Ia\rangle\).
It has closed range by coercivity, and that range is the closure of the finite-coordinate linear span.
For \(f_I=\sqrt S K_{I,\mathbb Z^3}u\in\ell^2(I)\), minimization gives \(a=C_I^{-1}f_I\) and energy \(\langle f_I,C_I^{-1}f_I\rangle\), exactly SHF23.
No Gaussian product sample is assumed to lie in \(\ell^2\), and no compatible family of finite whitenings is required.

Finally \(u\in\ell^2(\mathbb Z^3)\) implies absolute summability of \(b_i=\sqrt{q_i}u_i\) at fixed \(R\):
\(\sum|b_i|\le(\sum q_i)^{1/2}\|u\|_2\).
The target is therefore a bounded actual observable.
Its truncation satisfies
\(E|X-X_J|^2\le\|u-u\mathbf1_J\|_2^2\) by \(K\preceq I\).
Since the deterministic linear subspace is contained in the full observation space, the difference of their orthogonal projections is itself an orthogonal projection, of norm at most one.
This passes the excess bound to the full target.

These are successive fixed-\(R,t\) operations: auxiliary rates to zero; genuine outer exhaustion with finite target/record; record exhaustion; target exhaustion.
Only after the resulting inequality is established for every allowed deterministic choice may \(R\), \(t\), the array, domain or target vary.
Uniformity of the bound does not require a uniform outer-box approximation.
It does not license a choice of rates or domain depending on the same observed data.

## 10. Original envelope, overlap and plane restriction

For \(|b_i|\le B w_i/\sqrt V\),
\[
 \sum_i b_i^2/q_i
 \le B^2\lambda W/V\le C B^2.
\]
The original \(V\asymp W\lambda\) is used once; no deleted-domain or restricted-target variance replaces \(V\).
Absorbing this fixed comparison constant gives exactly SHF24–SHF25.
For a deterministic bounded profile \(r_i\le L_0\), the substitution \(d_i=\alpha r_i\), \(t=\alpha L_0\), is valid in \(0<\alpha L_0\le\beta/4\).
The theorem requires no smoothness or target-in-profile-support condition.
It concerns signed spin-linear targets, not every nonlinear bounded-Lipschitz function of a target field.

The claimed limited overlap is accurate.
MP's complete original posterior bound contains a tail \(\alpha^{-2}(2/3)^{2m}\) after cubic normalization, with the fixed-\(\alpha\) quantifier explicitly retained.
WF's all-finite-precision Fisher bound and growing-strength output-TV window do not supply this vanishing quartic small-strength Fisher factor.
UE's all-strength smooth-record energy theorem is unnormalized, and its high-strength extension uses the target-support condition.
DO supplies the stronger full matched-density input used here; it is fully credited.
CG concerns a sampled independent vacancy set followed by fresh free spins and Gaussianized Schwartz moments, rather than the posterior/Fisher statement used in SHF.

QT29–QT30 and QR11 give \(\lambda_{\rm pl}\asymp_\zeta\lambda/R\) for the fixed compact nonnegative plane profile on their stated SQ.
Writing the natural plane precision as \(d_iq_i\) gives
\(d_i=\alpha\lambda\zeta(i/R)/(\lambda_{\rm pl}w_i)\).
On the compact support \(w_i\) is bounded below, while a positive patch of \(\zeta\) gives a matching lower bound for its supremum.
Thus \(\sup_i d_i\asymp_\zeta\alpha R\), with only a fixed lattice-rounding threshold.
At fixed natural \(\alpha>0\) this is outside SHF's bounded height.
Neither vanishing plane strength nor a change of calibration proves the required scale-first high-strength recovery.

## 11. Disposition and preserved gaps

Every displayed step SHF1–SHF25, its complete derivative tail, the scalar zero-rate limit and all fixed-scale passages has been reconstructed.
There is no mandatory author correction.
The new result is a genuine uniform small-strength posterior excess theorem for the specified zero-field free-domain experiments.

An informative native or hard-spin background changes the conditional prior and generally introduces signed fields.
The domain-uniform zero-field DO input has not been established for that posterior.
Replacing it by freshly sampled free spins in the same surviving set changes the experiment.
Accordingly neither a positive order-\(tV\) native gain, actual deletion-output likelihood second moment, unbounded-profile theorem, erasure extension, high-strength hard recovery, nor a positive original Binder floor follows from this report.
The fixed-power all-mesh non-Gaussian field law, all Schwartz mixed moments and full conformal covariance remain open.

No numerical model test, matrix sampling, symbolic search or finite-current enumeration was used.
All source and author bodies remain unchanged.
The only new writes are this review's separately identified orphan blobs; root handles any subsequent adoption.
Exact identities, full/partial/retained reading boundaries and the final readback are part of the accompanying frozen review record.
