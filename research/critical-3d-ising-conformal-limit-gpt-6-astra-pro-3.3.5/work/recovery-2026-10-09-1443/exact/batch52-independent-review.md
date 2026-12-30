# Independent review of development 52: triple-cumulant flow payment

Reviewer: /root/gram_pair_review40. Unit: Ising 3.3.5. Review date: 2026-10-09 UTC.

**PASS for the complete frozen TF1–TF11 package, with the finite-model and residual boundaries below.** I did not participate in the TF author derivation. This is one new complete nonauthor TF mathematical review. It adds no BU, PM, PF, RV or other ancestor vote and is not a publication or natural-batch adoption record. The original three-dimensional non-Gaussian conformal scaling-limit problem remains OPEN.

The substantive result is an all-finite-time payment of one term in the unchanged fourth-energy identity:
\[
 6E_{\rm actual}|\langle U_t,S_t\rangle|
 \le 6c\rho^{3/2}\sqrt{\frac{e^{2\rho t}-1}{2\rho}}\,
       \mathcal E_4(t).
\]
The continuous convention is \(K_0(t)=t\), with the full coefficient zero at \(\rho=0\). This is payment by the current fourth energy. The fifth energy, the source-leg contraction and their residual integral relative to the original \(T_0\) remain unpaid.

## 1. Exact objects, personal reading and roles

I freshly read the entire final main, source and freeze, including their unnumbered arguments and historical statuses. The objects are:

| Object | Bytes / LF / CR | SHA256 | Git blob |
| --- | --- | --- | --- |
| batch52-triple-cumulant-flow-payment.checkpoint.md | 10631 / 155 / 0 | 1e6660fddaabd6da275169a842ae7b095ee18011a98424754af6257806d4221b | a7db06b5e7eedfb20d94a9646af4b50f5e35cef8 |
| batch52-triple-cumulant-flow-payment.source.json | 15323 / 266 / 0 | 651b8f72fa734e333e89a39a3ecb550411553b1f9bb085da1fff71aaa1daad80 | ad4de62ac1cffe4d7a7829dd74683f5a6e53f4ef |
| batch52-triple-cumulant-flow-payment.freeze.json | 9486 / 202 / 0 | 7599ad22f44a9062d35abd92fbc0fa8ee1deaed7fab077b8e5519d6546b2c936 | f726dd441e0544cd4e3c0c084671790efaab4dac |

My actual new full ranges were main 1–155, source 1–145 / 146–266, and freeze 1–110 / 111–202, all untruncated. I freshly read BU main 85–118 and then 67–84; PM 190–284, 495–557 and then 429–494; and PF 45–92. Those are complete bounded displays, not a new full 374-LF BU, 857-LF PM or 251-LF PF read.

I reuse my own complete, just-delivered BU51 main/source/freeze/review/review-source reading at the unchanged exact identities bound in the companion source. That package was fully read as 374 / 371 / 290 / 215 / 305 LF. Its review SHA256 is 4ba10d10cd58c68694094e4bef45a65e919e9d53afe72963f5e452c54b432b11 and review-source SHA256 is da591bd16cfe4d9fc818ebbd282fef21b4ed1d37aebeabdd2f5cd80d5d733bc2. I also reuse my own earlier complete PM reading at its unchanged identity; its actual experiment setup was freshly reread through PM 1–130 in my BU review. The new bounded PM reads here are stated separately.

The old actual-law construction, cumulant flow and parity mechanism are in [posterior-martingale-budget.md](../../posterior-martingale-budget.md), especially PM2–6, PM13–14 and PM25–28. The old covariance cap and fixed-output invariant-diffusion argument are in [posterior-fourth-budget.md](../../posterior-fourth-budget.md), PF4–7. TF supplies its own complete finite-dimensional transition-semigroup argument. I performed no new external primary retrieval or other-unit proof reading for TF, and claim no new validation of the entire DSS lineage or literature priority.

The substantive authors are /root/complex_strip_author, /root and /root/complex_strip_author/same_component_moment_check41. Their checks count as zero independent votes. Their individual full, bounded and metadata-only scopes in the source/freeze are theirs, not mine. In particular the child did not read the author source, and root's later full intake is not retroactively inserted into the earlier author source.

## 2. TF1 and the original experiment

The graph, rates and source are fixed and finite. The whole source \(X=\sum_xw_x\sigma_x\), nonnegative coefficients \(w\), original \(F_i=E_0X\sigma_i\), original \(V\), and the prescribed adaptation \(q_iF_i\le\alpha w_i\) are unchanged. This is the zero-field finite pair ferromagnet used in BU, with arbitrary finite real posterior fields.

For \(I_*=\{q_i>0,F_i>0\}\), \(A=\operatorname{Cov}_0(s)\) is a covariance matrix with nonnegative entries. BU's weighted Schur argument gives \(\rho=\|A\|_{\rm op}\le\alpha\). The arbitrary-field covariance cap uses entrywise domination and absolute test vectors:
\[
 v^{\mathsf T}C_hv
 \le |v|^{\mathsf T}C_h|v|
 \le |v|^{\mathsf T}A|v|
 \le\rho |v|^2.
\]
Together with covariance positivity this proves \(0\preceq C_h\preceq\rho I\). It does not prove \(C_h\preceq A\).

The source-active restriction is necessary. A positive-coupling component with \(F_i=0\) has no nonnegative source in that component and factors from the source-containing components, even after the actual fields are applied. A connected cumulant containing \(X\) and an occurrence from such a component is zero. Zero-rate slots are also zero. These facts permit deleting zero source-tensor slots, while keeping every original physical record. Arbitrarily large rates in source-free components are not inserted into the active \(\rho\) bound. The retained active marginal has the asserted drift and covariance cap; the independent inactive records remain part of the experiment.

All tensor indices are ordered occurrence labels, including collisions with one another or with a source/root site. Differentiating with respect to an existing physical field inserts another occurrence; it does not remove a repeated variable. The definitions of \(\Theta,U,W,T,C,r\) in TF1 and \(\mathcal E_4,\mathcal E_5,T_0\) agree with PM's fixed-source tensors. Where \(V>0\), the normalization \(T_0=6VJ_I\) is the original initial fourth energy, with no new rate, source or normalization.

## 3. TF2: the pure-third matrix operator

BU8 gives
\[
 M_i(b,c)=\frac{\kappa_{3,h}(\sigma_i,s_b,s_c)}{v_i},
 \qquad v_i=\operatorname{Var}_h\sigma_i.
\]
Thus the physical third-tensor column is exactly \(T_i=\sqrt{q_i}v_iM_i\). At finite fields \(0<v_i\le1\). BU11 bounds the operator with columns \(\sqrt{q_i}M_i\) by \(c\rho^{3/2}\); composing it with the diagonal input operator \(\operatorname{diag}(v_i)\) preserves this upper bound.

Apply that operator to the vector \((\Theta_{ai})_i\) for each fixed \(a\), then sum squared row norms. This proves
\[
 \|S\|_{\rm HS}^2
 =\sum_a\left\|\sum_i\Theta_{ai}T_i\right\|_{\rm HS}^2
 \le c^2\rho^3\|\Theta\|_{\rm HS}^2.
\]
There is no cardinality factor, entrywise third-cumulant sign, or PSD assumption on \(M_i\). Every tensor here is evaluated at the same field. The existence of BU11's more general different-field frame does not identify the different-past source tensors in BU28 with this common-field \(\Theta\).

## 4. Unnumbered diffusion proof and TF3

On the active coordinates the original observation is \(z_t=ts+B_t\). Its posterior density relative to the initial spin law is proportional to
\[
 \exp\{z_t\cdot s-t|s|^2/2\}.
\]
Since \(|s|^2=\sum_iq_i\) is independent of the spin configuration, the drift in the original observation filtration is the time-homogeneous \(m(z)=E_{\sqrt q\,z}s\). The innovations process has unit Brownian covariance, so the generator is \(\frac12\Delta+m\cdot\nabla\), not the old PF7 stationary generator.

In this fixed finite system \(m\) is bounded and smooth and \(Dm=C\) has norm at most \(\rho\). Hence the actual process started at zero has the unique globally Lipschitz diffusion law. Arbitrary deterministic starts are used only to define and differentiate its transition semigroup. The random flow derivative satisfies
\[
 \frac{d}{du}J_u=C(z_u)J_u,\qquad
 \frac{d}{du}|J_uv|^2\le2\rho|J_uv|^2.
\]
Therefore \(\|J_u\|_{\rm op}\le e^{\rho u}\). This argument needs no commutation of covariance matrices at different times.

Differentiating \(P_uf(x)=E f(z_u^x)\), then applying Cauchy–Schwarz, gives
\[
 |\nabla P_uf(x)|^2
 \le e^{2\rho u}P_u|\nabla f|^2(x).
\]
For the backward-semigroup martingale \(P_{t-u}f(z_u)\), started at the deterministic point zero, Itô isometry gives coefficient one:
\[
 \operatorname{Var}f(z_t)
 =\int_0^t P_u|\nabla P_{t-u}f|^2(0)\,du
 \le\left(\int_0^t e^{2\rho(t-u)}du\right)P_t|\nabla f|^2(0).
\]
The result is precisely \(K_\rho(t)=(e^{2\rho t}-1)/(2\rho)\), continuously \(K_0(t)=t\). No invariant law, equilibrium variance identity, infinite-time integral, dimension factor or extra factor two enters. Bounded finite cumulants and their fixed-order derivatives satisfy the differentiability and integrability requirements; the stated smooth-cutoff extension is harmless.

Global spin flip sends \((X,s)\) to \((-X,-s)\), makes the actual \(z_t\) law even, and makes each three-cumulant \(\Theta_{ab}(z)\) odd. Thus \(E\Theta_{ab}(z_t)=0\), exactly. Differentiation in \(z_i\) inserts \(s_i\), giving \(\partial_{z_i}\Theta_{ab}=U_{abi}\), including repeated occurrences. Apply the scalar variance inequality to each entry and sum the ordered indices. This proves TF3 for every finite \(t\), without replacing the actual output law by Gaussian noise.

## 5. TF4–TF7: constants, source leg and exact residual

Pointwise TF2 and actual-law Cauchy–Schwarz give
\[
 E|\langle U,S\rangle|
 \le\sqrt{E\|U\|^2}\sqrt{E\|S\|^2}
 \le c\rho^{3/2}\sqrt{K_\rho(t)}\,\mathcal E_4(t).
\]
Multiplying by six proves TF4, including its stronger expectation-of-absolute-value form. No independence between these tensors is used.

I checked TF6 against the complete PM25–28 derivation. Four labelled cumulant arguments have four singleton-versus-triple splits and three pair-versus-pair splits. The factor \(1/2\) in the log-posterior drift cancels each split/complement duplication. Three of the singleton terms act on observation slots through \(C\); the fourth acts on the source through \(r_i\kappa_4(s_i,s,s,s)\). The three pair terms are the three placements of \(\Theta T\). Pairing with symmetric \(U\) makes the three observation-slot contractions equal and the three pair contractions equal. Differentiating \(\|U\|^2\) supplies the second factor two. The quadratic variation is exactly \(E\|W\|^2\).

For each realized field, linearity in the first cumulant argument gives
\[
 \sum_i r_i(h)\kappa_{4,h}(s_i,s,s,s)
 =\kappa_{4,h}(Y_h,s,s,s),\qquad
 Y_h=\sum_iq_i\operatorname{Cov}_h(X,\sigma_i)\sigma_i.
\]
The coefficients on this line are held fixed in that pointwise cumulant. No derivative of a new moving source is taken. FKG and the old covariance bound imply
\(0\le q_i\operatorname{Cov}_h(X,\sigma_i)\le q_iF_i\le\alpha w_i\).
This coefficient order alone supplies no sign for its fourth-tensor inner product with \(U\).

For each fixed pair of remaining slots, \(\langle U,C_1U\rangle\) is a quadratic form in the genuine covariance \(C_h\); hence it is nonnegative. Its coefficient in \(\mathscr R\) is negative. It is retained together with the positive fifth energy and the unsigned source-leg term. The exact balance is consequently
\[
 \mathcal E_4'=\mathscr R-6E\langle U,S\rangle,
 \qquad |\mathcal E_4'-\mathscr R|\le b_\rho\mathcal E_4.
\]
TF5–TF7 have the right signs and constants. At \(t=0\), the odd third and fifth tensors vanish, \(b_\rho(0)=0\), and the same equality has its finite right-derivative interpretation. No positive-time sign is inferred from the initial identity.

## 6. TF8–TF11 and their precise time domain

For \(\rho>0\),
\[
 b_\rho(u)=3\sqrt2\,c\rho\sqrt{e^{2\rho u}-1}.
\]
Set \(v=\sqrt{e^{2\rho u}-1}\). Then \(du=v\,dv/[\rho(1+v^2)]\), so
\[
 \Psi_\rho(t)=3\sqrt2\,c\int_0^{\sqrt{e^{2\rho t}-1}}
                  \frac{v^2}{1+v^2}\,dv
 =3\sqrt2\,c\bigl(v-\arctan v\bigr).
\]
This verifies the full coefficient and all powers of \(\rho\). Since \(v-\arctan v\sim v^3/3\), the small-time value is \(4c(\rho t)^{3/2}\). The calculation is elementary hand integration, not a time expansion of the posterior energy.

The two sides of TF7 yield
\[
 \mathcal E_4'-b_\rho\mathcal E_4\le\mathscr R,\qquad
 \mathcal E_4'+b_\rho\mathcal E_4\ge\mathscr R.
\]
Multiplication by the respective integrating factors proves both TF9 inequalities. Integration from zero proves TF10 with the original \(T_0\). Finite-model cumulants, their drift products and their expectations are bounded and continuous on compact time intervals, so these operations are justified. The displayed residual integral must remain present.

For \(x=\rho t<1\), the stated logarithmic inequality gives
\(e^{2x}\le(1+x)/(1-x)\). Rearranging proves \(K_\rho(t)\le t/(1-\rho t)\). Integrating the resulting bound for \(b_\rho\), with \(x=\rho u\), gives
\[
 6c\int_0^{\rho t}\sqrt{\frac{x}{1-x}}\,dx
 =6c\{\arcsin\sqrt{\rho t}-\sqrt{\rho t(1-\rho t)}\}.
\]
Its endpoint is \(3\pi c\). The pointwise comparison uses \(\rho t<1\); only the integrated comparison extends to \(\rho t=1\) by continuity. TF does not assign a finite endpoint value to the old divergent pointwise constant. The new \(K_\rho(t)\) is itself finite at that endpoint and at every other finite time.

Under \(\alpha=1\), \(\rho\le1\) gives the stated uniform cumulative bound on \(0\le t\le1\). On a larger fixed interval, \(\Psi_\rho(t)\le\Psi_1(t)<\infty\), because the explicit function of \(\rho t\) is increasing. No bound uniform as \(t\to\infty\) is asserted.

## 7. Degeneracies, attribution and what has not been proved

If the effective set is nonempty, \(A_{ii}=q_i>0\) for an active site, so \(\rho>0\). Thus \(\rho=0\) has the empty effective-set interpretation asserted by the manuscript. The fixed-source tensors and contractions are zero. At \(\alpha=0\), adaptation likewise leaves no active site. With finite zero-field spins and nonnegative \(w\), \(V=0\) forces \(w=0\), so there is no need to divide by \(V\). Zero-rate records, source-free components and coincident physical labels have already been accounted for; no conditional tensor was silently changed.

This is a finite positive-time improvement over the old short-time output-Poincare application and a new use of BU11. The actual innovations law, fixed-source cumulant flow, parity mechanism and covariance cap are old inputs. The transition-semigroup method is standard and is proved in the manuscript for this application. PF7's invariant-diffusion proof is explicitly distinguished. I find no unsupported novelty, external-primary-reading or author-independence claim in the frozen package.

The main/source wording that BU51 was still awaiting review is accurate frozen history. My completed BU51 independent review was handed off afterward, before this TF review; its exact two review identities are recorded above and in the companion source. That later event does not rewrite TF's source or freeze and does not add another BU vote. The three older unfrozen TF identities are historical metadata; I neither read their old bodies nor compare their hashes to the current main.

No estimate for \(\int_0^t e^{-\Psi_\rho(u)}\mathscr R(u)\,du\) relative to \(T_0\) follows. In particular the proof does not give \(\mathcal E_4(t)\le e^{\Psi_\rho(t)}T_0\). It does not pay BU28's sum at different actual pasts, a random source inverse depending on future observations, the full PM/RP budget, a countable or complete-observation limit, the original-scale non-Gaussian amplitude, tightness, a pure scaling exponent or the full conformal limit.

## 8. Metadata checks, execution history and final disposition

The author source has 5 current path-and-hash bindings to 5 targets; the freeze has 8 current bindings to 7 targets. All 13 occurrences across 7 targets match their declared bytes, LF, CR, SHA256 and Git blobs. I also parsed and checked all 5 freeze pointers into the actual author-source objects, and rechecked the exact five-piece BU package used for my own prior reading. The companion source records these rows and identities. Content-identity-only historical objects were not treated as current path bindings.

There was no failed tool call, output truncation or repair in my TF review through its mathematical and input-metadata audit. This limited statement does not erase the author's truncated broad routing search, the three true unfrozen revisions, or earlier natural-37 failures. The latter remain historical records, including the later receipt-schema repair reported by root; I have not freshly read that receipt for TF and do not use it as a mathematical premise. No author or root repair is represented as my own action.

I used only text/JSON/byte/hash/path metadata operations under uv-run Python and manual mathematical reasoning. The controlling local AGENTS.md was fully read in the immediately preceding BU review and its unchanged identity was rechecked here. AGENTS2's body, mathematical programs, enumeration, simulation, symbolic or numerical checkers, old tests, other-unit mutations and canonical or remote writes were excluded. Only the two newly authorized TF independent-review scratch files were written.

**Disposition:** no required correction to the frozen TF main/source/freeze. One complete independent TF mathematical PASS, zero additional ancestor votes. The companion batch52-independent-review-source.json records my exact reading and metadata scope. Formal handoff follows only after complete final self-readback of both new files and external final identity checks; no source self hash is embedded.

