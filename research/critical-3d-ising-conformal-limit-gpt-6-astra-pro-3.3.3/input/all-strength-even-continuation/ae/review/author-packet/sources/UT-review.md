# Independent review of uniform Gaussian-enveloped target prediction

Adopted in Ising 3.3.3, batch 80, as the one complete independent nonauthor review of [UT1–UT25](../../../../../../work/gaussian-enveloped-target-prediction.md). The frozen 354-LF review is unchanged. Root and retained_profile_continuation are authors. The reviewer's prior DO/NG/TV/LT authorship and UE/AS review roles remain historical, with no additional ancestor review votes. [Frozen correspondence](../../../../../uniform-target-prediction-intake/frozen-manuscripts.json); [sources and roles](../../../../../uniform-target-prediction-source-audit.md).

2026-10-08 UTC. Ising 3.3.3. Reviewer: /root/review_native_initial_cost. Reviewed authors: root and retained_profile_continuation. Logical review directory: review-uniform-target-prediction.

**Decision: UT1–UT25 and the accompanying ordered-limit and scope statements are mathematically acceptable as written. No mandatory mathematical correction was found.** The conclusion remains conditional on the specified original SQ branch with original Binder defect tending to zero. The review does not establish existence of that branch, a positive native prediction floor, hard-plane recovery, or the original non-Gaussian conformal scaling-limit theorem.

## 1. Exact object, independence, and reading boundary

The reviewed author v1 froze at 2026-10-08 15:13:51 UTC. Its authors reported complete remote readback at 15:14:40 UTC. I began retrieving its new proof only after the independent-review assignment. I did not propose its finite-positive-measure extension, direct post-FP data processing, moving-target continuation, signed-target argument, high-strength estimator, draft, or prefreeze repairs.

| Author object | UTF-8 bytes | LF | SHA-256 | Git blob |
| --- | ---: | ---: | --- | --- |
| gaussian-enveloped-target-prediction.md | 26,926 | 294 | bf117ccfcd5939750f6f9d1bd257ce53ed71cb886134977600f96cce1056ebd9 | ba46da7e608cf3c84ae4cd3f6315710298193073 |
| source-identities.json | 33,285 | 649 | 9875332eec45bf569ba3253d45f903ce3107a254b9a17867c4ee6e38686b0bc2 | bcbc9e305a74ba8935f5bdf0bf6a2a0e114f72ab |
| identity-protocol.json | 8,704 | 127 | 2128dc19effcad6630b7d98f8be976dd5edb77fd9333d284e29b1c6d7652133a | a835452abb9e833f0104305d9d98577c9420588c |
| frozen-v1.json | 6,338 | 168 | 9afad7ad67b18a21dac3a37ceeb96e529846431c6a0845b19c195fa8fe137a9f | c5e860719dff40c87d99d3a7efed7cbc41e6962d |

All four full plugin-returned strings were read and independently checked for bytes, LF, SHA-256 and Git-object identity. All 18 author-declared source objects were freshly fetched in full and independently hashed. Retrieval is not presented as semantic reading: 16 published objects exactly equal the copies already read, with the scopes recorded in my preceding AS review; this UT review reopened the necessary portions listed in its own ledger. The AS author object also exactly equals the 371-LF manuscript I previously reviewed in full. FP was fetched and hashed only for its declared historical identity; I did not read its proof or use it.

The direct mathematical sources are [DX] with its complete existing review, [SHF] with its complete existing review, [ID] with its complete existing review, and [NW] with its complete existing review. I had read all eight of those exact complete canonical bodies during the preceding AS review. Here I independently reconstructed the new UT composition and reopened the precise input formulas, assumptions and limit passages. This is not a claim of another fresh full read of every ancestor.

My earlier authorship of DO and NG, authorship of related TV/LT continuations, and independent reviews of UE and AS remain their actual historical roles. None supplies an extra independent-review vote for an ancestor or for UT. Root and retained_profile_continuation are both UT authors. The OR companion is explicitly a self-review. Neither author self-checks nor my old AS review are counted as additional UT reviews.

No new external primary-paper theorem is invoked by UT. This review introduces no new paper-level proof claim. The primary-read boundaries inherited by DX/SHF/ID/NW remain their recorded boundaries; I have not silently converted a repository citation, previous excerpt or author-reported reading into a fresh complete primary-paper review.

## 2. UT1–UT5: one normalization and the exact theorem classes

The state is the original zero-field critical free Ising state. At each fixed prescribed SQ radius,
\[
 w_i=e^{-|i|^2/(2R^2)},\qquad
 q_i=w_i/\lambda,\qquad
 \lambda=(G*w)_0,\qquad V_w=E X_w^2.
\]
The input \(G*w\le\lambda\) and \(c_0\lambda W\le V_w\le\lambda W\), \(W=\sum w_i\), are the original ones. All constants and the sequence with \(\delta_R\to0\) retain those hypotheses. No covariance limit or new scale selector is assumed.

For deterministic \(|b_i|\le Bw_i\), absolute summability gives a bounded actual target \(X_b\). Zero-field symmetry gives mean zero. Positivity of covariance entries and the absolute-vector comparison give
\[
 0\le V_b=b^{\mathsf T}Gb
 \le |b|^{\mathsf T}G|b|
 \le B^2V_w.
\]
No lower bound for \(V_b/V_w\) is used. The case \(B=0\) is trivial.

For a deterministic bounded nonnegative diagonal \(D\), the outputs are physical product-coordinate observations
\[
 Y_{D,i}=\sqrt{q_i d_i}\,\sigma_i+Z_i.
\]
Their complete sigma-field and closed deterministic linear span refer to the same original spin/noise sample. The linear span is a subspace of the full observation \(L^2\) space, so the excess \(\Delta_b(D)\) is nonnegative. A zero-rate coordinate is independent pure noise. The target and precision array may vary deterministically with \(R\) and with each other; neither may be selected from the realized output or current geometry.

The theorem normalizes every energy by \(V_w\), including when \(b\) is very small or signed. Its likelihood excess is defined only for \(b\ge0\). UT4 concerns each fixed multiplier ceiling \(M\), including arbitrary zero sets; UT5's unbounded strength supremum concerns only \(D=tI\), with every individual \(t\) finite. These distinctions are maintained throughout the proof.

## 3. UT6–UT7: finite positive source measures on the actual marked law

In [ID], the original pair-plus-vacuum record retains ordered physical endpoints \(a,a'\), their complete marked positive-union component, and the two colors' integer counts in that component. The endpoint weights are \(w_aw_{a'}G(a,a')/V_w\). Repeated endpoints still carry their physical mark even when the parity source cancels. This is a countable complete marked-record space, not the law of all currents on the whole infinite lattice.

For \(0\le b\le Bw\), multiplication by
\[
 \Theta_b(a,a')=\frac{b_ab_{a'}}{w_aw_{a'}}
\]
is legitimate because every \(w_i>0\), and \(0\le\Theta_b\le B^2\). Summing over the ordered endpoints proves
\[
 \mathfrak Q_b(1)
 =\frac{1}{V_w}\sum_{a,a'}b_ab_{a'}G(a,a')
 =\frac{V_b}{V_w}.
\]
Thus \(\mathfrak Q_b\le B^2\mathcal Q_w\). The internal current kernel is unchanged; target dependence is confined to the endpoint density. Upon forgetting marks, domination survives, but the displayed endpoint density is not asserted to be a function of \(C\) alone.

The finite-box factor is essential. With the original infinite-state \(V_w\) retained,
\[
 d\mathfrak Q_{b,H}
 =\frac{V_{w,H}}{V_w}\Theta_b\,d\mathcal Q_{w,H}.
\]
The endpoint density then is exactly \(b_ab_{a'}G_H(a,a')/V_w\), and the mass is \(V_{b,H}/V_w\). Omitting \(V_{w,H}/V_w\) would have changed the finite formula; the author does not omit it.

At fixed \(R\), [ID], ID10/ID13, supplies complete marked-record TV convergence. Summable \(w\) gives \(V_{w,H}\to V_w\). Multiplication by the same bounded \(\Theta_b\) therefore passes the finite measures in TV. Alternatively one applies ID10 directly to the summable tuple weights \(b_ab_{a'}/V_w\). This argument is valid for zero source without normalization and for all repeated physical marks. It does not require a scale-uniform outer approximation or divide by \(V_b\).

## 4. UT8–UT10: two actual joint experiments and an exact common kernel

[DX], DX20, supplies, at one fixed \(t_*>0\),
\[
 \chi^2(\mathsf P_{1,tI}\Vert\mathsf P_{0,tI}),
 \ \chi^2(\mathsf P_{0,tI}\Vert\mathsf P_{1,tI})
 \le t^2\varepsilon_R,\qquad 0<t\le t_*,
\]
on the same SQ branch, with \(\varepsilon_R\to0\). Both joint measures use the same original \(\mathcal Q_w\). The first output is the original model; the other is fresh free Ising on the genuine complement with deleted signals set to zero. A deleted spin is not replaced by an independently sampled fair spin.

DX is stated after retaining \(C\). Adjoining the rest of the original marked record leaves the density \(p_C/p_0\) unchanged: conditional on the full record, the alternative depends only on \(C\), and the original output remains independent of that record. Integrating the extra marks therefore preserves both divergences exactly.

For \(0\le D\le tI\), the physical kernel
\[
 Y_D=\sqrt{D/t}\,Y_{tI}+\sqrt{I-D/t}\,Z'
\]
works on both sides. Conditional on the original or surviving spins, its signal is exactly \(\sqrt{qD}\,\zeta\), and its independent coordinate noise has variance one. This includes the endpoints \(d_i=0\) and \(d_i=t\). The product kernel is defined on a countable product, not by pretending that a Gaussian product sample lies in \(\ell^2\).

Write \(L_t=d\mathsf P_{1,tI}/d\mathsf P_{0,tI}\) on the extended strong experiment. Testing bounded functions of the retained pair \((\omega,Y_D)\) proves
\[
 \frac{d\mathsf P_{1,D}}{d\mathsf P_{0,D}}
 =E_{\mathsf P_{0,tI}}[L_t\mid\omega,Y_D].
\]
Conditional Jensen gives forward chi-square contraction. For the reverse direction one uses the reverse strong density and conditional expectation under the alternative measure, rather than taking a reciprocal under the wrong base measure. This proves both parts of UT10.

This argument derives the small anisotropic likelihood estimate directly from published DX. It makes no monotonicity claim for nonlinear-minus-linear prediction, no anisotropic matched-reference assertion, and no use of FP.

## 5. UT11–UT12: full likelihoods at every fixed bounded precision

The small-strength theorem is not needed to construct the full output at a larger fixed ceiling. At fixed \(R\),
\[
 Q_R^{\rm tot}=\sum_iq_i=W/\lambda<\infty.
\]
For any finite observer and original or genuine deleted zero-field prior, the signal \(\eta\) has \(E\eta=0\) and \(|\eta|^2\le M Q_R^{\rm tot}\). From
\[
 p(y)/\varphi_I(y)=E e^{y\cdot\eta-|\eta|^2/2}
\]
Jensen gives \(p\ge\varphi_I e^{-M Q_R^{\rm tot}/2}\). For independent signal copies,
\[
 \int p^2/\varphi_I=Ee^{\eta\cdot\eta'}
 \le e^{M Q_R^{\rm tot}}.
\]
Combining the two inequalities gives \(\int p_1^2/p_0\le e^{3M Q_R^{\rm tot}/2}\), and the same bound in reverse. The exponent \(3/2\) and both base measures are correct.

For a fixed finite observer, the additional bound
\[
 p_k(y)\le\varphi_I(y)e^{\sqrt{M Q_I}|y|},
 \qquad Q_I=\sum_{i\in I}q_i
\]
gives the common integrable quotient majorant
\[
 \varphi_I(y)\exp\{2\sqrt{M Q_I}|y|+M Q_I/2\}.
\]
It is uniform over finite outer domains and possible marked components at these fixed parameters. Fixed-component free spin-marginal convergence passes each quotient integral. TV on the countable marked space passes the averages: the difference splits into the TV error times a common bound and a bounded pointwise-convergent function under the limiting measure. Components not yet contained in a box can be extended by any bounded placeholder; every fixed finite component is eventually contained.

Now retain all of \(\omega\) and increase finite output windows. The finite forward likelihoods form a mean-one martingale under the actual original joint law. UT11 bounds it in \(L^2\), uniformly in the window at this fixed \(R,M\). Its \(L^2\) limit has mean one and agrees with the actual alternative on all marked-record events and finite output cylinders, which generate the full sigma-field. The reverse martingale identifies the reverse actual law and gives mutual absolute continuity. Disintegration yields the intended \(\Xi_C(D)\), with \(\Xi_C(D)\ge1\).

The growing constant \(e^{3M Q_R^{\rm tot}/2}\) is used solely for existence and fixed-\(R\) passage. No scale estimate multiplies by it. In the small range, actual data processing supplies the separate bound \(t^2\varepsilon_R\).

Finally \(e^{-M_D}(\Xi_C(D)-1)\ge0\) and \(\Theta_b\le B^2\), so
\[
 0\le\mathcal E_b(D)\le B^2\mathcal E_w(D)
 \le B^2 t^2\varepsilon_R.
\]
The last inequality uses the undamped forward joint chi-square and \(e^{-M_D}\le1\). The true denominator and original geometry have remained unchanged.

## 6. UT13–UT15: exact posterior identity with both partition factors

For a finite free graph, [NW], NW3, applies the signed-field switching identity to a positive target. The internal weights \(W_b(C)\) are nonnegative because the physical pair couplings and coefficients \(b\) are nonnegative. Signed external fields are handled by the absolutely convergent algebraic ghost expansion; they do not define a signed-current probability.

With normalized spin partitions,
\[
 a_C=\frac{Z_{H\setminus C}(0)}{Z_H(0)},\qquad
 r_C(h)=\frac{Z_{H\setminus C}(h)}{Z_H(h)},\qquad
 \mathfrak Q_{b,H}(C)=W_b(C)a_C^2/V_w,
\]
and \(h_i=\sqrt{q_id_i}\,Y_i\), direct Gaussian mixture division gives
\[
 D_C(Y)=\frac{p_C(Y)}{p_0(Y)}
       =e^{M_{D|I}(C)/2}\frac{r_C(h)}{a_C}.
\]
All coefficients and the normalized \(2^{-|H|}\) convention agree with NW. Zero rates cause no difficulty. The repeated source case retains \(W_{aa}(\{a\})=1\).

Multiplying rather than dropping either partition factor gives, term by term,
\[
 \mathfrak Q_{b,H}(C)e^{-M_{D|I}(C)}E D_C^2
 =\frac{W_b(C)}{V_w}E r_C(h)^2.
\]
Summing the finite signed-field variance formula proves UT14 exactly. It is not merely an upper bound obtained by discarding a conditional-variance term.

For the fixed-observer outer limit, UT7 and the quotient majorant pass the right side. On the left, first truncate the target to a finite set. Its actual finite-mixture prediction energy is continuous under spin-marginal convergence: if \(n(y)=p(y)E[X\mid y]\), then \(n(y)^2/p(y)\le\|X\|_\infty^2p(y)\), with an integrable finite-signal Gaussian envelope. Restore the target using
\[
 \|X_b-X_{b|J}\|_\infty
 \le B\sum_{i\notin J}w_i
\]
and \(L^2\) contraction of the conditional expectation. This also passes \(V_{b,H}\).

At fixed \(R,b,D\), increase the observer windows on the consistent actual experiment. Predictor convergence is in \(L^2\); forward likelihood squares converge in joint \(L^1\); the damping converges boundedly. Multiplication by the bounded endpoint density preserves convergence. These facts establish the exact full-record equality
\[
 {\rm MMSE}_{G}(D;X_b)/V_w=L_b(D)+\mathcal E_b(D).
\]
No infinite partition ratio has been introduced, and the full likelihood identity is not inferred from a one-sided Fatou bound.

## 7. UT16–UT18: the actual linear predictor and small excess

Let \(K=\sqrt qG\sqrt q\) on \(\ell^2\). Positivity of \(G\) as a covariance gives \(K\succeq0\). The Schur vector \(\sqrt w\) obeys
\[
 \sum_j K_{ij}\sqrt{w_j}
 =\frac{\sqrt{w_i}}{\lambda}(G*w)_i
 \le\sqrt{w_i},
\]
so \(K\preceq I\). For \(u_b=b/\sqrt q\),
\[
 \|u_b\|^2\le B^2\lambda W,\qquad
 \|K^{1/2}u_b\|^2=V_b.
\]
The identities extend from finite truncations by the bounded covariance operator and the summable spin target.

The map \(a\mapsto a\cdot Y_D\) is a well-defined \(L^2\) limit with squared norm \(\langle a,C_Da\rangle\), where
\[
 C_D=I+\sqrt D K\sqrt D,\qquad I\preceq C_D\preceq(1+M)I.
\]
Coercivity makes its range closed, and that range is exactly the closed finite-coordinate linear span. The output-target covariance is \(\sqrt D K u_b\). Minimizing the actual quadratic error and putting \(v_b=K^{1/2}u_b\), \(A=\sqrt D K^{1/2}\), gives
\[
 {\rm MMSE}_{\rm lin}(D;X_b)
 =\langle v_b,[I-A^*(I+AA^*)^{-1}A]v_b\rangle
 =\langle v_b,(I+K^{1/2}DK^{1/2})^{-1}v_b\rangle.
\]
This is valid with zero rates and singular \(K\). It uses neither \(K^{-1}\) nor \(DK=KD\), and there is no infinite-dimensional whitening operation.

Subtracting the nonlinear and linear prediction energies gives
\[
 H_b-L_b=\Delta_b+\mathcal E_b\ge0
\]
for positive \(b\). In particular both nonnegative errors are bounded by \(H_b-L_b\), and \(0\le H_b,L_b\le m_b\). This sign is what makes the later scalar continuation useful.

The precise [SHF], SHF22–SHF25, input is the actual energy inequality
\[
 P_G(X_b)-P_{\rm lin}(X_b)
 \le \mathfrak C_\beta t^3e_R\sum_i b_i^2/q_i
 \quad(0\le D\le tI,\ 0<t\le\beta/4).
\]
It permits signed coefficients, unobserved target sites, zero precisions, genuine free outer limits and complete countable observers. Its proof handles zero rates by auxiliary channels and passes scalar energies, not singular scores. The bounded original-\(w\) error \(e_R\to0\) is independent of \(b,D\). This exact source was checked again in its declared small-strength range.

Dividing by \(V_w\) and using \(\lambda W/V_w\le c_0^{-1}\) gives UT18 after one fixed enlargement of \(C_\beta\). The manuscript explicitly records that enlargement at LF191; its repeated constant notation is harmless. Decrease \(t_*\) once to the intersection of the DX and SHF ranges. No threshold depends on \(V_b\), and no target Binder defect appears.

## 8. UT19: one visit, including physical repetitions and diagonal factors

For a nonzero positive finite target, NW21 at \(i=j\) reads
\[
 \mathcal Q_b(i\in C)+E_{\mathcal Q_b}B_C(i,i)^2
 =2(G_Hb)_i^2/V_{b,H}.
\]
Because \(B_C(i,i)=1_{\{i\in C\}}\), the left side is twice the visit probability. Multiplication by \(V_{b,H}/V_w\) therefore gives
\[
 \int 1_{\{i\in C\}}\,d\mathfrak Q_{b,H}
 =(G_Hb)_i^2/V_w.
\]
An independent diagonal check uses NW3 directly: \(\kappa_4(X_b,X_b,\sigma_i,\sigma_i)=-2(E X_b\sigma_i)^2\), while the second field derivative of \(r_C^2\) at zero is \(-2a_C^2 1_{\{i\in C\}}\). This checks the factor two without removing any repeated endpoint. If \(i\) is absent from the graph both sides are zero. Zero target gives the undivided zero identity.

For \(0\le F\le I\), summing against \(q_if_i\) and passing the true outer boxes gives
\[
 \int M_F\,d\mathfrak Q_b
 =\frac{\sum_iq_if_i(Gb)_i^2}{V_w}.
\]
At fixed \(R\), \(M_F\le Q_R^{\rm tot}\) permits TV passage, while \((G_Hb)_i\le B\lambda\) and summable \(q_i\) dominate the spin sum. This is a fixed-\(R\) passage, not an assertion of uniform integrability in \(R\) from TV alone.

The spectral identity is exact:
\[
 \sum_iq_if_i(Gb)_i^2
 =\langle v_b,K^{1/2}FK^{1/2}v_b\rangle
 \le \|v_b\|^2=V_b.
\]
Thus the finite occupation measures have a common first-moment bound \(B^2\), including zero-mass cases. No second-visit estimate, collision conditioning, or auxiliary vacuum law is required.

## 9. UT20–UT22: finite-measure Laplace rigidity with varying targets

Let \(\mu_{b,F}\) be the mass-law pushforward of \(\mathfrak Q_b\), and let \(\nu_{b,F}\) be the spectral measure of \(B_F=K^{1/2}FK^{1/2}\) at \(v_b\), divided by \(V_w\). Their masses are both \(m_b\le B^2\). The spectral support is \([0,1]\). Applying the probability kernel \(\kappa\mapsto\kappa E_0\), \(E_0\sim{\rm Exp}(1)\), gives the finite measure \(\rho_{b,F}\). In particular \(\kappa=0\) gives an atom at zero rather than a singular normalization.

The exact transforms are
\[
 L_b(sF)=\int e^{-sx}\,d\mu_{b,F},\qquad
 H_b(sF)=\int(1+s\kappa)^{-1}\,d\nu_{b,F}
        =\int e^{-sx}\,d\rho_{b,F}.
\]
Both \(\mu_{b,F}\) and \(\rho_{b,F}\) have first moment at most \(B^2\).

Take any sequence of allowed radii and any deterministic moving \(b_R,F_R\). The occupation measures are tight, since \(\mu_R([A,\infty))\le B^2/A\); their masses are bounded. The spectral measures lie in a bounded-mass family on compact \([0,1]\). Hence both admit joint weak finite-measure subsequential limits. If desired, adjoining an isolated cemetery point after division by \(B^2\) reduces this to probability tightness; \(B=0\) was already separated. Matching masses pass under weak convergence. No normalization by the possibly vanishing \(m_b\) is needed.

For bounded continuous \(\phi\), the function \(\kappa\mapsto E\phi(\kappa E_0)\) is bounded continuous, also at zero, by dominated convergence. Thus the exponential-kernel images converge to the image of the limiting spectral measure.

At each fixed \(0<s<t_*\), UT12 and UT18 force the limiting difference of Laplace transforms to be zero. The same extracted subsequence works: the uniform bound can be applied separately at every such fixed \(s\), or first at rational \(s\) and then by continuity. There is no new scale subsequence selected to make a covariance kernel converge.

For completeness, a finite positive measure has a real-analytic Laplace transform on \(s>0\). Around \(a>0\), the absolute sum of the power series is bounded by \(e^{-(a-|h|)x}\le1\) for \(|h|<a\). Finite mass therefore justifies integration of the series. Equality on a positive interval extends throughout \((0,\infty)\). Pushforward by \(x\mapsto e^{-x}\) now gives measures on \([0,1]\) with equal integer moments and total mass. Bernstein polynomial approximation gives equality of the pushforwards and hence of the original finite measures. The zero-total-mass limit is included.

Every bad sequence for uniform bounded-Lipschitz convergence would have this same identified pair of subsequential limits, a contradiction. Moreover, the first-moment bounds imply
\[
 |L_b(sF)-L_b(s'F)|,\ |H_b(sF)-H_b(s'F)|
 \le B^2|s-s'|.
\]
For a bad sequence of strengths in \([0,T]\), extract \(s_R\to s\) and use this equicontinuity together with equality of the weak limits. This proves UT22 uniformly over all moving positive targets and profiles.

For \(M>0\), every \(0\le D\le MI\) is \(sF\) with \(s=M\), \(F=D/M\). The nonnegative split UT17 then proves both positive-target conclusions of UT4. At \(M=0\), both errors vanish. The argument yields the conclusion along the full specified branch, not only along the compactness subsequences used to disprove bad sequences.

## 10. UT23: signed targets and small-norm homogeneous control

Let \(P_D\) be the orthogonal projection onto the full observation \(L^2\) space and \(Q_D\) the projection onto the closed deterministic linear span. Because the second range is contained in the first, \(P_DQ_D=Q_DP_D=Q_D\), so \(P_D-Q_D\) is an orthogonal projection. Consequently
\[
 \Delta_b(D)=\|(P_D-Q_D)X_b\|_2^2/V_w.
\]
For \(b=b^+-b^-\), both positive parts lie in the same envelope and the same actual experiment is used. The elementary squared norm inequality gives exactly
\[
 \Delta_b(D)\le2\Delta_{b^+}(D)+2\Delta_{b^-}(D).
\]
This proves uniform signed UT4 without constructing a signed current probability or treating the positive and negative targets as independent.

The additional fixed-ceiling homogeneous corollaries are also valid. Set \(t=\|D\|\). For \(0<t\le t_*\), use UT18 divided by \(t^3\), or UT12 divided by \(t^2\). For \(t_*\le t\le M\), use UT4 and divide by the fixed positive lower power of \(t_*\). If the latter interval is empty there is nothing to prove. No positive lower bound on the individual rates is needed, and the norm supremum need not be attained at a coordinate.

## 11. UT24–UT25: the full-bulk tail and all four suprema

For the full bulk experiment and every fixed finite \(t>0\), \(u_b=b/\sqrt q\in\ell^2\) gives the actual linear statistic
\[
 \widehat X_b(t)=t^{-1/2}\sum_i u_{b,i}Y_{tI,i}
 =X_b+t^{-1/2}\sum_i u_{b,i}Z_i.
\]
Finite partial sums converge in \(L^2\): the spin term has an absolutely summable envelope and the noise term has summable squared coefficients. The statistic therefore belongs to the stated closed linear span. Its independent noise error is exactly \(t^{-1}\|u_b\|^2\).

The optimal linear predictor can only improve this error, so for all signed targets
\[
 0\le\Delta_b(tI)\le H_b(tI)
 \le B^2/(c_0t).
\]
For positive targets the same tail bounds \(\mathcal E_b(tI)\), by UT17 and \(L_b\ge0\). These are original-model inequalities requiring no Binder-vanishing hypothesis. They are not likelihood-moment bounds.

Given a fixed \(T\), UT4 handles \(0\le t\le T\); the preceding inequality handles \(t>T\). First let \(R\) tend along the given branch, then \(T\to\infty\). This proves the two unweighted suprema in UT5.

For the homogeneous suprema, split into \(0<t\le t_*\), \(t_*\le t\le T\), and \(t>T\). The first region is bounded by \(C_\beta B^2e_R\) or \(B^2\varepsilon_R\). The second is controlled by the compact-ceiling error divided by \(t_*^3\) or \(t_*^2\). The tails are bounded by \(B^2/(c_0T^4)\) and \(B^2/(c_0T^3)\), respectively. These sequential choices prove both remaining assertions without any rate for \(e_R,\varepsilon_R\) and without exchanging an infinite-strength observation with the scale limit.

If the profile has zeros, this estimator generally cannot reconstruct target coefficients there. Accordingly the proof does not claim the all-strength result for such profiles or for an exterior target seen only through a strip.

## 12. Sources, novelty, and precise unresolved interfaces

The direct small-strength estimates are credited to the adopted DX/SHF theorems. The complete marked-current law is an ID input, and the exact posterior and one-visit identities are NW inputs. UT's new finite-positive-measure and varying-target argument is written out and was checked above; AS and FP are not hidden premises.

[MP] already proves the fixed-small-positive-strength original-positive-source posterior consequence, with its strength-dependent degree tail. [SHF] already covers signed targets and bounded nonnegative multipliers in its small range. [UE] concerns finite smooth-record energy sufficiency, with an observable-support condition for its all-strength extension; it does not identify the full-versus-linear excess for every moving target. The use of an explicit high-strength estimator is an elementary existing principle, not a new priority claim.

[OR] and its explicit self-review already contain an occupation-resolvent perspective under stronger fixed-kernel Gaussian-candidate hypotheses. UT neither imports those hypotheses nor claims the corresponding full occupation-measure theorem. The prior self-review remains a self-review.

[QT], QT29–QT30, and its review give \(\lambda_R^{\rm pl}\asymp_\zeta\lambda_R/R\) for the specified fixed compact nonnegative plane profile on the original SQ. Thus its natural physical precision corresponds to a bulk multiplier with supremum of order \(\alpha R\), because \(w\) is bounded below on that compact support and the profile has a positive patch. For fixed natural \(\alpha>0\), this is outside every fixed ceiling in UT4. The all-strength full-bulk estimator does not change that fact.

No random adaptive observation, erasure extension, arbitrary nonlinear-target Gaussian-versus-linear result, large-strength unweighted \(\Xi\) convergence, microscopic hard-plane recovery, or native positive lower bound is established. UT also does not construct a Binder-vanishing branch or a unique full real-scale conformal field. Those exclusions match the proof rather than qualifying a broader hidden theorem.

## 13. Complete disposition and preservation

| Author part | Independently reconstructed content | Disposition |
| --- | --- | --- |
| UT1–UT5 | Original source calibration; all deterministic target/profile quantifiers; fixed ceiling versus full-bulk all finite strengths | Accept |
| UT6–UT7 | Endpoint domination on complete marked law; finite \(V_{w,H}/V_w\) factor; source coincidences, zero mass and TV passage | Accept |
| UT8–UT10 | Original/deleted actual joint laws; both base measures; countable common degradation and two-way chi-square contraction | Accept |
| UT11–UT12 | Fixed-\(R,M\) quotient majorant and full \(L^2\) likelihood construction; positive dominated excess | Accept |
| UT13–UT15 | Normalized signed-field partition identity; exact source-dependent posterior split and both ordered passages | Accept |
| UT16–UT18 | Coercive physical linear span; noncommuting resolvent identity; precise SHF target norm and constant | Accept |
| UT19 | One-visit diagonal factor, all physical repetitions, fixed-\(R\) moment passage and uniform first-moment bound | Accept |
| UT20–UT22 | Finite measures including zero masses; moving spectral laws; Laplace uniqueness, tightness and whole-branch uniformity | Accept |
| UT23 and following corollary | Common residual projection for signed targets; norm-homogeneous fixed-ceiling bounds | Accept |
| UT24–UT25 and UT5 proof | Actual full-bulk estimator; unconditional \(1/t\) tail; both homogeneous exponents and all four suprema | Accept |
| Sections 7–8 | Accurate source credit, author roles and limits of the conclusion | Accept |

No author revision is requested. The four author v1 objects, their 18 declared source objects, old author/reviewer freezes, repository paths, refs, and other units remained unchanged. Verification was analytic reconstruction plus exact metadata checks, not numerical Ising evidence. The companion source ledger separates every current display from retained earlier reading, and the protocol identifies the independent metadata implementation.

[DX]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/actual-original-current-output-chi-square.md
[SHF]: https://github.com/TheorySwampland/ising-model/blob/a90af0420fb0806ecde26ca486c8c398ee2bb63a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/strength-homogeneous-fisher-and-subset-prediction.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[MP]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-complete-posterior.md
[UE]: https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-strength-smooth-record-energy.md
[OR]: https://github.com/TheorySwampland/ising-model/blob/a90af0420fb0806ecde26ca486c8c398ee2bb63a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-occupation-resolvent.md
[QT]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md
