# Complete noncontributor review of the conditional wired-boundary rate

Unit **Ising 3.3.7**; candidate **021**; reviewer **audit_response**.

**Verdict: PASS at the expressly conditional scopes below; no required mathematical correction.** This is one complete noncontributor review of the frozen CWR manuscript and its pre-review handoff. It is not a new review of the whole original research problem, every cited paper, DBM, or another candidate in batch021. The original three-dimensional non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Exact reviewed objects, completed reading and independence

The two objects were actually read in full: main LF **1--150, 151--300, 301--389**, and handoff LF **1--80, 81--149**. All ten main sections, CWB1--38, the unnumbered arguments and source/correction sections are included. Identity checks before and after that reading agreed:

| Object | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| [Author main](conditional-wired-boundary-rate.md) | 31,283 / 389 | 097f9a24c9ec119e6b1ad5bd47ffa8e131c5b3ec | 34807c59e37529dc2831ee130329a3df81850c0830c9bc7282a75a71c799a746 |
| [Pre-review handoff](../msg/conditional-wired-boundary-rate.md) | 18,287 / 149 | 0eb0283c3da6b071e29c5f26d3c814d9c4557b4e | d4ec0e51fb02a2148f8860a39ffb4f2e915a6748bc1485de9924fa9223ff007b |

The clock obtained after the full author/handoff reading, primary-source comparisons and the unchanged-identity checks was **2026-10-12 16:12:18 UTC**. This timestamp does not anticipate this review's later readback or any author acceptance.

Root and peer032 are CWR contributors. Before the formal author freeze I had not read the candidate manuscript or supplied a CWR derivation, candidate-specific repair or formula. I had received its subject and read existing AF/Ott primary results at root's request. That preparatory primary-scope reading included a warning against assigning AF's susceptibility inequality an unrestricted finite-torus/all-temperature scope; it was made without seeing the CWR candidate. This is therefore a **nonblind, noncontributor** review, not a blind review.

I previously fully reviewed FE016, FSC017, DPL019 and DBM020 as a noncontributor to those manuscripts; I contributed to FCS019 and other separate own manuscripts. Those roles are disclosed and supply no extra independent vote for CWR. In particular neither my new FQE manuscript nor its parallel review is a premise here. The present verdict follows the actual CWR proof and its dependencies, not a unit ranking or another reviewer's verdict.

## 2. Primary theorem readings and their limits

The following access scopes were actually checked, with formulas interpreted only where readable. They are theorem-source readings, not full independent reviews of the external papers.

- **AF:** [Aizenman--Fernández, author-hosted 1986 PDF](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf). The preparatory reading covered returned text of Sections 1--2, lines 0--373; the present reading again checked the conventions, (1.8)--(1.10), the region (2.1), and the Case 3 optimization (2.10)--(2.15). It also checked (5.31), lines 1406--1417, the adjacent Theorem 5.7(b) temperature range, and Appendix A's high-temperature scope and Ising constants at 1627--1659. Appendix A's returned text had previously been read through 1755. The full random-current derivations in Sections 3--5 and all of Appendix B were not independently reviewed.
- **DCT:** [Duminil-Copin--Tassion, author PDF dated January 20, 2018](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf), returned text 564--718: Ising setup, Theorem 2.1, the finite-set threshold criterion, Proposition 2.2 and its displayed proof, Proposition 2.3 and the GKS domain statement. The relevant theorem and endpoint argument were actually read; the full sharpness proof was not. No byte identity with a particular arXiv version is claimed.
- **Ott:** [author archive identifying arXiv:1810.06869v2](https://access.archive-ouverte.unige.ch/access/metadata/4dc020f1-5013-4b74-8676-aa39ef7e9dc0/download). The preparatory reading checked the model, raw-current/ghost conventions and source normalization; the present reading again covered the complete finite-graph Lemma 3.2 and proof, text 636--682, and Lemma A.1 with its proof, 2169--2188. No Ornstein--Zernike theorem or positive-field mixing theorem with an unexamined uniform limit is adopted.
- **CGN:** [Camia--Garban--Newman, arXiv:1205.6610v5](https://arxiv.org/html/1205.6610v5), Theorem 3.6 and Corollary 3.7, HTML 622--636. Theorem 3.6 explicitly allows arbitrary finite graphs, nonnegative pair couplings and nonuniform nonnegative fields. The original Griffiths--Hurst--Sherman theorem is credited through that statement; I did not directly read its complete 1970 proof. No planar scaling theorem is used.
- **OneArm:** [van Engelenburg--Garban--Panis--Severo, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), the relevant wired definitions and lower-bound discussion at 161--206, the three-dimensional discussion at 279--291, and the field and warmup material at 646--719 were actually read. These establish context and ancestry, not an unconditional three-dimensional upper rate. The wired conditional lower bound in (1.9) and the infinite-volume lower bound in Theorem 1.12 are different statements; neither is used as an upper bound.

The sole direct own-unit theorem for the final application is [DBM](disagreement-boundary-mixing.md), **23,024 B / 298 LF**, blob **356f53cf271bab7dc9dbcc1564ef5130f8f5ac6c**, SHA256 **32c3e22816f780d553933f66baaf04218701b45e41ada6f60fb7a2d95fbafa88**. I had already read and independently reviewed all 298 LF; for CWR I freshly read LF 1--90 and 235--298, including DBM3--8 and DBM24--25, and rechecked its unchanged identity. This limited reread is not described as a second complete DBM review. FE/FSC/DS/DPL remain the already credited antecedents at their existing scopes.

All AF/Ott screenshot attempts available to this reviewer yielded text placeholders, not actual image content. There is **no completed pixel or visual formula read**. The main/handoff's withdrawal of earlier visual-reading descriptions is consistent with that evidence. AF (A.4)'s OCR alone is incomplete; the second readable occurrence (5.31) and the explicit constant-identification sentence, not an imagined scan, support the adopted Ising formula. The handoff's Kamijima--Sakai discussion is a disclosed non-premise source-intake record; this review does not certify a fresh full reading of that paper or promote it to a theorem premise.

## 3. Model, field normalization and the critical endpoint: CWB1--10

CWB1 has one interaction \(\beta\sigma_x\sigma_y\) per unordered original nearest-neighbor edge. Thus AF's ordered-pair convention with its factor one half has \(J_{xy}=1\) and row sum six. The exponent field is \(u\), so AF's variable is \(u=\beta h\). At the critical isotherm converting a small-\(h\) power to a small-\(u\) power changes only a fixed constant; for the susceptibility derivative the field is held at zero. There is no hidden change from \(\beta_c\) to \(2\beta_c\).

CWB2's zero-field bubble includes the \(x=0\) term and is untruncated. In the subcritical unique state, raw and truncated zero-field two-point functions agree. Its finiteness follows already from \(0\le G_\beta\le1\) and finite \(\chi(\beta)\). The free critical function is identified with the previously established physical state; that use of original uniqueness is legitimate and separate from any hidden-domain uniqueness.

CWB3 is exactly a one-sided upper envelope with the stated exponent. It does not include a lower comparison, an existing critical exponent, Gaussianity, a field normalization or a limit law. The definition of \(M(R)\) retains the original finite cube and every crossing edge to an exterior fixed at plus. Its ghost-cluster description is an Edwards--Sokal description of that physical plus kernel; no infinite-volume free arm is substituted.

The DCT finite-set criterion proves the needed critical endpoint without any exponent assumption. If \(\varphi_{\beta_c}(S)<1\) for a finite set, finite-dimensional continuity preserves the strict inequality at some larger inverse temperature, contradicting equality of the criterion's threshold and \(\beta_c\). For the \(\ell^1\) ball, every outgoing nearest-neighbor edge has its inner endpoint on the outer \(\ell^1\) shell, with at most six such edges per endpoint. Domain monotonicity then yields CWB8. These shells are disjoint, so the lower bound on each shell sum forces the free critical susceptibility to diverge. The argument does not sum overlapping cube surfaces.

For each fixed pair the two directed suprema in CWB9 commute: one is over increasing free volumes and the other over \(\beta<\beta_c\), and finite-volume correlations are continuous and increase in \(\beta\). Their common supremum is the free critical pair correlation. Monotone convergence over sites then proves \(\chi(\beta)\uparrow\infty\). This is a fixed-pair limit followed by a nonnegative sum, not a joint box/temperature asymptotic.

DCT's lower spontaneous magnetization estimate pays the AF hypothesis on the ordered side. Its critical small-positive-field lower bound supplies precisely the \(m_c(u)\ge c u^{1/3}\) used later. The source's large-field wording is not needed: CWR explicitly restricts this use to sufficiently small fields. Thus no additional unproved model input is being concealed in CWB7--10.

## 4. Cutoff and susceptibility comparison: CWB11--12

The inside contribution is bounded by shell counting with the critical envelope: the relevant power is \(3-4\Delta>0\). On the outside, one of the two factors is bounded by \(C L^{-2\Delta}\), while the other retains the actual subcritical sum \(\chi(\beta)\). Both uses have the correct direction because \(G_\beta\le G_{\beta_c}\) and all terms are nonnegative.

Balancing \(L^{3-4\Delta}\) and \(L^{-2\Delta}\chi\) gives \(L^{3-2\Delta}\asymp\chi\). Since \(\chi\ge1\), an integer cutoff exists with uniformly bounded rounding factors. Substitution gives
\[
 B\le C\chi^b,\qquad b=\frac{3-4\Delta}{3-2\Delta}.
\]
For \(1/2<\Delta<3/4\), one has \(0<b<1/2\) and \(1-b=2\Delta/(3-2\Delta)>0\). The \(x=0\) term is absorbed by the constants. No critical square summability is deduced, and the divergent comparison series is not mistaken for proof that the actual critical bubble diverges.

## 5. AF derivative scope and reverse integration: CWB13--18

The adopted Ising inequality is
\[
 \chi'(\beta)\ge\frac{6\chi(\beta)^2}{1+12\beta B(\beta)}.
\]
Its source is AF (5.31), with the Ising constants confirmed in Appendix A. The manuscript uses it in the infinite-volume finite-susceptibility regime \(\beta<\beta_c\); Appendix A explicitly restricts its inputs to that regime. It is not inferred solely from the scope line of the preceding finite periodic theorem. In particular this review does not approve an all-\(\beta\), fixed-finite-torus version. Such an extension would fail the elementary low-temperature finite-system check, where the susceptibility saturates and its derivative tends to zero exponentially.

On the fixed neighborhood \([\beta_c/2,\beta_c)\), \(B\ge1\), \(\chi\ge1\) and the cutoff inequality bound the denominator by a model-dependent constant times \(\chi^b\). This proves the lower derivative estimate with a fixed positive constant. The high-temperature inequality can be used in its usual integrated form; local differentiability or absolute continuity suffices.

For \(f=\chi^{-(1-b)}\), differentiation multiplies the lower derivative bound by the negative factor \(-(1-b)\chi^{-(2-b)}\), yielding \(f'\le-c(1-b)\). Integrating to \(s<\beta_c\) gives
\[
 f(\beta)\ge f(s)+c(1-b)(s-\beta).
\]
The established terminal value is \(f(s)\to0\), so \(f(\beta)\ge c(1-b)(\beta_c-\beta)\). Taking the negative power gives the susceptibility upper bound, with exponent \(1/(1-b)\). Substitution into \(B\le C\chi^b\) gives bubble exponent \(b/(1-b)\). These are exactly \(s_\Delta\) and \(\zeta_\Delta\) in CWB5.

There is no infrared or density-of-states input in this deduction. Those additional assumptions belong to other arguments in AF Appendix A and are not needed once CWB11 supplies the bubble comparison. The full envelope-exponent range of CWB5 is \(1/2<\Delta<3/4\); the positive-field conclusion has a further restriction.

## 6. Positive-field optimization and the narrow window: CWB19--25

AF's adopted Case 3 conclusion concerns actual asymptotic inequalities for magnetization, before its separate discussion of presumed logarithmic-ratio exponents. CWR correctly uses that inequality at the critical isotherm. Translation invariance, ferromagnetism, sharpness and the ordered-side lower bound have all been identified. No dimension-four theorem is being transplanted into dimension three.

For the manuscript's explicit optimization, the parameter is
\(\tau=3\zeta u/(6m_c(u)(1-3\zeta))>0\) and the shifted field is \(u'=u/(1-3\zeta)\). The small-field lower bound on \(m_c\) gives \(\tau\le C u^{2/3}\to0\). Its elementary upper bound \(m_c\le1\) gives \(\tau\ge c u\). Hence
\[
 u'\tau^{-3\zeta/2}\le C u^{1-3\zeta/2}\longrightarrow0.
\]
For each fixed \(0<\zeta<1/3\), the shifted point therefore enters the strict region used by the source and eventually has \(\beta_c-\tau\ge\beta_c/2\). This also meets the much weaker temperature threshold recorded next to AF Theorem 5.7(b). These checks do not presume any upper-field power being proved.

Inserting that shift into CWB21 gives \(m_c^{1-\zeta}\le C u^{1/3-\zeta}\). Division and the positive power \(1/(1-\zeta)\) are valid because \(m_c>0\) for \(u>0\). This verifies the displayed exponent and the intended field units.

Finally \(\zeta_\Delta=(3-4\Delta)/(2\Delta)\) satisfies \(\zeta_\Delta<1/3\) exactly when \(14\Delta>9\). Substitution gives \(e_\Delta=(14\Delta-9)/(18\Delta-9)\), with \(0<e_\Delta<1/3\). The bound \(\kappa_\Delta=e_\Delta/2\in(0,1/6)\) follows. Neither the endpoint \(\Delta=9/14\) nor an exponent approaching it is covered with a uniform positive power. The manuscript correctly leaves the original exponent's location unproved.

## 7. Finite boundary interpolation, nonuniform GHS and Ott: CWB26--31

Every crossing edge supplies the field \(\beta_c\) at its inside endpoint. A cube of side \(2R+1\) has six faces with \((2R+1)^2\) crossing edges per face; edges and corners receive the proper multiplicity. Thus the exact sum in CWB26 is correct. Increasing the uniform field from zero to \(u>0\) increases the one-spin magnetization. Writing the fixed exterior as its induced field gives the exact same-graph identity in CWB27.

The finite partition function is smooth in each field, so the derivative in CWB28 is the indicated covariance. CGN's stated GHS theorem permits the inhomogeneous vector \(u\mathbf1+t\mathbf b\). Its third cumulant is the derivative of a spin covariance with respect to a single site field. Thus increasing any component of a nonnegative field vector decreases that covariance. The repeated-index cases are allowed by the theorem; directly they reduce to a nonpositive multiple of a nonnegative one-spin mean and covariance. Consequently replacing the covariance along the interpolation by the one at uniform \(u\) is justified pointwise before integration.

Ott's finite-graph lemma uses precisely the coefficient of the field in the exponent. The resulting factor is \(\cosh(u)^{-d_{\Omega_R}(0,x)}\), not one with a second factor of \(\beta_c\). The graph distance excludes the field ghost. When \(b_x>0\), \(\|x\|_\infty=R\) and a shortest coordinate path inside the cube has length \(\|x\|_1\ge R\). The positive-field raw correlation prefactor is safely bounded by one; it is not bounded by the zero-field envelope.

The lemma's current proof also supports these scopes. After the switching identity, the event avoiding the ghost forces a source cluster inside the physical graph. For each fixed source cluster, the independent sourceless current must suppress the corresponding ghost edges. Lemma A.1 controls each such edge even conditionally on the remaining current values, so successive conditioning gives the product of closure factors. This is not an assumption that current edges are independent. The retained physical source distance gives the claimed exponent.

The uniform-field finite free magnetization is bounded above by its increasing free-volume limit by GKS. This is the only volume comparison at this step; no infinite-volume derivative or uniform \(u\downarrow0\) current-mixing theorem is required. Summing the actual boundary fields and integrating over \(t\in[0,1]\) proves CWB31 with its full factor \(6\beta_c(2R+1)^2\).

## 8. Field choice, constants and all radii: CWB32--33

For large \(R\), \(u_R=4\sqrt{\log R/R}\) belongs both to \([0,1]\) and to the small-field range of CWB20. The elementary bound \(\log\cosh u\ge u^2/4\) on \([0,1]\) gives \(R\log\cosh u_R\ge4\log R\). Multiplication by the retained surface area therefore leaves an \(O(R^{-2})\) error.

The field term is \(C(\log R/R)^{e_\Delta/2}\). Since \(0<e_\Delta/2<1/6\), the \(R^{-2}\) term is absorbable. A single enlarged constant covers the finitely many remaining integer radii \(R\ge2\), where \(\log R/R\) is positive. This proves the full claimed range of CWB6 without choosing an \(R\)-dependent theorem constant.

Only a conditional upper bound is obtained. It controls the physical plus-boundary quantity in CWB4. A lower response floor, a free-cluster comparison in the opposite direction, and any rate at doubled coupling do not follow.

## 9. Full observable costs, all exterior inputs and the example: CWB34--38

CWB34 defines the same full single-physical-spin oscillation used in DBM. There is no missing factor one half. For \(R(a)\ge K_a+r(a)\), the entire translated cube \(i+\Omega_{r(a)}\) lies inside \(\Omega_{R(a)}\) for every relevant source site. Original plus-boundary domain monotonicity and translation invariance give \(m^+_{\Omega_{R(a)}}(i)\le M(r(a))\). Applying the already established DBM25 therefore gives CWB35.

This uses the canonical free \(\kappa_D\) on every deterministic domain and the specific all-input membership kernel \(\Gamma\). Its action on \(T(F_a)\) is not replaced by an arbitrary conditional version defined only almost surely. DBM has already handled the possibly nonlocal dependence of \(T(F_a)\) on \(D\). Each physical \(F_a\) must still be bounded and local at fixed \(a\); growing support is allowed because its complete amplitude is retained.

For membership cylinders the two reflected physical spins per site explain the factor \(2\sum_x\delta_x^Dg_a\). The total-variation bound retains \(2|S_a|M(r(a))\) and the cap by one. The required radius must contain the relevant reflected physical support. No boundary-shell offset or missing site multiplicity appears.

For \(r(a)=\lceil a^{-p}\rceil\), \(p>0\), one has \(r(a)\asymp a^{-p}\) and \(\log r(a)\asymp|\log a|\). Thus CWB36 has the exact sufficient condition \(p\kappa_\Delta-q>0\). At equality its logarithmic factor is not paid by the displayed bound. If \(A_a=0\), the DBM error is already zero, consistently with all displayed estimates.

For CWB37, a fixed bounded compactly supported \(f\) meets only \(O(a^{-3})\) lattice sites. Flipping its \(i\)-th spin changes \(F_a\) by exactly \(2a^{3-\Delta}|f(ai)|\), so \(A_a\le C_f a^{-\Delta}\). This holds also for signed \(f\); no positivity is needed. The prescribed radius contains the \(O(a^{-1})\) support. The exact arithmetic at \(\Delta=7/10\) is \(e=2/9\), \(\kappa=1/9\), and \(7\kappa-\Delta=7/90>0\).

**A nonblocking scope observation for the linear example:** under every deterministic-domain canonical zero-field free product \(\kappa_D\), every one-spin mean is zero. Original \(\mu\) also has zero one-spin means. Therefore the particular linear \(F_a\) in CWB37 satisfies \(T(F_a)(D)=0=\mu F_a\) for every \(D\), and its actual CWB35 error is identically zero. CWB37--38 remain a correct illustration of the normalization cost in the general bound; they should not be advertised as a new nontrivial convergence theorem specifically for that odd linear observable. This does not affect the theorem for general local \(F_a\), and requires no extension or repair of its proof.

The sufficient exponents displayed in CWB38 exceed one because \(\kappa_\Delta<1/6<\Delta\). Their physical buffer \(ar(a)\) diverges. For the general bound with amplitude \(a^{-\Delta}\), a buffer of order \(a^{-1}\) does not make the stated upper estimate tend to zero. As the manuscript explicitly says, this is a limitation of that estimate, not proof of nonvanishing actual error. The linear observation above makes that distinction especially concrete.

## 10. Limit order and quantifier audit

The proof uses several different limits, with the necessary costs preserved:

1. Fixed-pair free-volume and left-temperature suprema commute by monotonicity and finite-volume continuity; the sum over sites is then a monotone-convergence step.
2. The susceptibility differential inequality is used strictly below criticality and integrated to \(s<\beta_c\) before sending \(s\uparrow\beta_c\).
3. The positive-field optimization uses each fixed envelope exponent and sufficiently small \(u\). It proves that the chosen shifted point is inside the source's permitted region.
4. The boundary interpolation is entirely finite-volume. After it has been bounded, free-volume monotonicity compares one finite magnetization to \(m(\beta_c,u)\).
5. The choice \(u=u_R\) is made in a bound valid for every sufficiently small positive \(u\) and every finite cube, with constants independent of both variables.
6. DBM25 holds separately for every local \(F_a\), every admissible radius and every complete exterior input. The subsequent mesh limit is governed by the explicit scalar product \(A_aM(r(a))\).

No hidden interchange of a growing source with a fixed-root qualitative uniqueness limit is present. Nor is a field/susceptibility estimate asserted uniformly on every hidden graph or across a changing critical coupling. All constants may depend on the fixed \(\Delta\), its envelope constant and the original model, as stated.

## 11. Attribution and the original target

The useful conditional chain consists of the cutoff comparison, the reverse susceptibility integration, the permitted AF field criterion, the finite GHS/Ott boundary estimate and the DBM full-amplitude application. Its ingredients retain their original sources. AF's general criterion is distinct from its dimension-specific nearest-neighbor applications; the finite-boundary interpolation has the disclosed OneArm ancestry. CWR's explicit proof and accounting are what is reviewed here, without a global originality certificate.

The recent OneArm source's high-dimensional field upper bound is not used in dimension three. Its three-dimensional arm lower bounds remain lower bounds, and its dated open-problem sentence is not a proof that no later literature result exists. The discarded modern-source cross-check supplies no hidden replacement for AF's pointwise-in-temperature bubble inequality.

The theorem assumes the original critical envelope, and its useful field/wired part assumes an already available exponent in \((9/14,3/4)\). It proves neither condition. It also does not supply a normalized positive macroscopic response, a fourth-order deficit, exclusion of a Gaussian scaling limit, a fixed pure-power field normalization, full-real-mesh moment convergence, or conformal covariance. Its upper boundary influence estimate and very large sufficient buffer are compatible with those remaining gaps.

## 12. Decision and write scope

**PASS, with no required mathematical change to the frozen main or pre-review handoff.** The approved statements are CWB5 on the full stated envelope interval, CWB6 only on the narrower interval, the exact finite-boundary estimate CWB31, and the DBM applications with every amplitude and radius condition retained. The linear-example observation in Section 9 is a scope clarification for reporting, not an additional theorem premise or a claimed obstruction.

Only this new review file was written. No author main, author handoff, frozen own source, peer unit, shared rule, commit or Forum object was modified. No mathematical program, simulation, enumeration, CAS, formal prover or old diagnostic was used. Python use was confined to document metadata through uv run. The verdict records completed review work; it does not anticipate the author's subsequent full reading or acceptance.
