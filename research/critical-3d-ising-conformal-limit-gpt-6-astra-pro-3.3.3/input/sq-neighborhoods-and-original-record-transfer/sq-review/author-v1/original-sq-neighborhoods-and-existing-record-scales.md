# Original SQ neighborhoods and the existing susceptibility records

Ising 3.3.3. SQE-v1, 2026-10-09 UTC. Author: transport_review. Root posed the scale-quantifier question and supplied old-source navigation, but no proof step. This is an author candidate, not an independent review. The original non-Gaussian conformal scaling-limit problem remains OPEN.

The result is a fixed-factor relation between two already fixed scale sets in the actual critical model. Every sufficiently large scale in a fixed multiplicative neighborhood of the original SQ list has a preceding scale of the existing SD/SIE set \(\mathcal E_{1/2}\) within a uniformly bounded ratio. Therefore a defect-collapse family already on that SQ list or its fixed neighborhood has a rigorously derived collapsed image in the selected set. Neither scale set is redefined, no original family is discarded, and positive logarithmic density is not used in the proof. This does **not** place an arbitrary real-scale collapse family near SQ. The record experiment at the image scale is also not the original record at the input scale.

## 1. Exact model, scales, and previously paid inputs

Keep the prescribed infinite-volume critical free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\). For every real \(R\ge1\), let
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad
 V_R=E\Big(\sum_xw_R(x)\sigma_x\Big)^2,\quad
 \delta_R={3V_R^2-E(\sum_xw_R(x)\sigma_x)^4\over2V_R^2},
 \qquad\Xi(R)=\lambda_{\sqrt2R}.
 \tag{SQE1}
\]
All sources here are complete Gaussians. The original SQ list \(\mathcal S\) is exactly SMC1's adopted list: choose its existing record/quasirecord integers \(n\), with \((n+1)^{3/2}G(ne_1)\ge\eta_0>0\) and its fixed constant \(C_{\rm rec}\) bounding all preceding amplitudes by the selected amplitude times \(C_{\rm rec}\), and put \(R=\lfloor n/16\rfloor\). Keep the same retained list, including its choices of \(\eta_0,C_{\rm rec}\); no new favorable subsequence is selected here. Constants below may depend on those fixed choices. For one fixed \(\Lambda\ge1\), use the previously defined corridor
\[
 \mathcal U_\Lambda=\bigcup_{R\in\mathcal S}[\max\{1,R/\Lambda\},\Lambda R].
 \tag{SQE2}
\]
The lower bounds on \(R\) in the proof merely remove a bounded initial part of this set. They do not remove infinitely many original anchors.

The adopted SMC6–7 and the MMS statement read in SIE/SUI give, at each sufficiently large original \(R\in\mathcal S\),
\[
 a_R=\lambda_R/R^{3/2},\qquad
 G(z)\le C_*a_R(1+|z|_\infty)^{-3/2}\quad(|z|_\infty\le4R),
 \qquad G(z)\le q(|z|_\infty),\quad q(m)=G(me_1)\text{ nonincreasing}.
 \tag{SQE3}
\]
These are old actual-model statements, not new covariance assumptions. GW4 supplies, for every \(b\ge1,r>0\), \(\Xi(r)\le\Xi(br)\le b^3\Xi(r)\). The identity \(\Xi=\lambda_{\sqrt2\cdot}\) retains precisely SD's Gaussian width.

The existing selector, fully read in SD9–20 and restated in SIE24, is
\[
 h_j=\log_2\Xi(2^j)-j/2,\quad M_j=\max_{0\le i\le j}h_i,
 \quad\mathcal H=\{j\ge1:h_j>M_{j-1}\},\quad
 \mathcal E_{1/2}=\bigcup_{j\in\mathcal H}[2^j,2^{j+1}).
 \tag{SQE4}
\]
Its strictness, initial index zero, and half-open intervals are unchanged. Its positive lower logarithmic density and its original heat-bath consequences remain SD's results; neither is needed to prove proximity below. The original current experiments in SNC are not identified with SD's heat-bath joint law.

## 2. Full Gaussian past control at each old SQ anchor

There is a fixed \(C_0\ge1\), depending only on the already fixed model and SQ constants, such that
\[
 \boxed{\quad {\Xi(t)\over\Xi(R)}\le C_0(t/R)^{3/2}
 \quad(R\in\mathcal S\text{ sufficiently large},\ 1\le t\le R).\quad}
 \tag{SQE5}
\]
Here the left side includes **all** lattice positions. To prove it, put \(r=|z|_\infty\). For \(r>4R\), set \(m=\lfloor4R\rfloor\). Then \(3R\le m\le4R\) for \(R\ge1\), and MMS plus SQE3 give
\[
 G(z)\le q(r)\le q(m)\le C_*a_R(1+m)^{-3/2}\le C a_RR^{-3/2}.
\]
Consequently, both the inner and the outer parts obey the globally valid bound
\[
 G(z)\le C{\lambda_R\over R^3}
 \left[1+\left({R\over1+|z|_\infty}\right)^{3/2}\right].
 \tag{SQE6}
\]
This is the familiar H-type pointwise envelope obtained from the **old** local SQ input; no new pointwise-covariance mechanism or likelihood moment theorem is claimed. Importantly, the outer Gaussian tail has not been dropped or replaced by a compact source.

The shell count \(\#\{|z|_\infty=r\}\le26(r+1)^2\), together with \(|z|_2\ge r\), implies for every \(t\ge1\)
\[
 \sum_z e^{-|z|_2^2/(4t^2)}\le C_1t^3,\qquad
 \sum_z{e^{-|z|_2^2/(4t^2)}\over(1+|z|_\infty)^{3/2}}\le C_2t^{3/2}.
\]
For example, the shells \(r\le t\) give the indicated powers directly; each annulus \(2^kt<r\le2^{k+1}t\) costs those powers times respectively \(C2^{3(k+1)}e^{-4^k/4}\) and \(C2^{3(k+1)/2}e^{-4^k/4}\). Both fixed series converge. Thus SQE6 yields \(\Xi(t)\le C\lambda_R[(t/R)^3+(t/R)^{3/2}]\). Since \(t\le R\) and \(\Xi(R)\ge\lambda_R\), this proves SQE5. The diagonal \(z=0\) is included in the shell estimate.

The same envelope extends to the entire fixed corridor without changing its anchor list:
\[
 \boxed{\quad {\Xi(t)\over\Xi(u)}\le C_\Lambda(t/u)^{3/2},\qquad
 u\in\mathcal U_\Lambda\text{ sufficiently large},\quad1\le t\le u,
 \qquad C_\Lambda=C_0\Lambda^{3/2}.\quad}
 \tag{SQE7}
\]
Indeed choose any original anchor \(R\) with \(R/\Lambda\le u\le\Lambda R\). If \(u\le R\), GW4 gives \(\Xi(R)/\Xi(u)\le(R/u)^3\), and SQE5 gives the result with factor \(C_0(R/u)^{3/2}\). If \(u\ge R\) and \(t\le R\), use \(\Xi(u)\ge\Xi(R)\), costing \(C_0(u/R)^{3/2}\). If \(R\le t\le u\), the ratio is at most one, while \(t/u\ge1/\Lambda\). These three cases prove SQE7 with the displayed constant. For large \(u\), every possible such anchor is at least \(u/\Lambda\), so the anchor threshold is uniform.

## 3. A strict record within a fixed preceding factor

Put
\[
 B_\Lambda=2^{3/2}C_\Lambda,\qquad
 L_\Lambda=1+\lceil\log_2 B_\Lambda\rceil,\qquad A_\Lambda=2^{L_\Lambda}.
 \tag{SQE8}
\]
These constants are finite, independent of the input scale and of \(\delta\); \(B_\Lambda\ge1\). For every sufficiently large \(u\in\mathcal U_\Lambda\), let \(k=\lfloor\log_2u\rfloor\), and define \(j(u)\) to be the **first** index attaining \(M_k=\max_{0\le i\le k}h_i\). Then
\[
 \boxed{\quad j(u)\in\mathcal H,\qquad
 k-L_\Lambda<j(u)\le k,\qquad
 s(u):=2^{j(u)}\in\mathcal E_{1/2},\qquad
 u/A_\Lambda<s(u)\le u.\quad}
 \tag{SQE9}
\]
This specifies a deterministic image scale, rather than invoking existence from density. For every \(0\le i\le k\), SQE7 and the exact GW4 comparison between \(2^k\) and \(u\) give
\[
 {\Xi(2^i)\over\Xi(2^k)}
 \le C_\Lambda(2^i/u)^{3/2}(u/2^k)^3
 \le B_\Lambda 2^{-3(k-i)/2},\qquad
 h_i-h_k\le\log_2 B_\Lambda-(k-i).
\]
Since \(2^{L_\Lambda}>B_\Lambda\), every \(i\le k-L_\Lambda\) satisfies \(h_i<h_k\). The maximum therefore cannot first occur at any such index. For \(k\ge L_\Lambda\) this also excludes index zero. By the first-attainment convention all earlier \(h_i\) are strictly below \(h_{j(u)}\), even if the maximum is attained repeatedly later; hence \(j(u)\in\mathcal H\). Finally \(u<2^{k+1}\) and \(j(u)\ge k-L_\Lambda+1\) imply \(u/s(u)<2^{L_\Lambda}\). Equality of two adjacent values or a dyadic input scale creates no exception. This proves SQE9.

In set language the proved inclusion is only \(\mathcal U_\Lambda\cap[u_0,\infty)\subset\mathcal E_{1/2}\,[1,A_\Lambda]\). It is not equality of the two sets, membership of every original radius in \(\mathcal E_{1/2}\), a bounded-gap theorem for that set on all scales, or an estimate locating an arbitrary radius near \(\mathcal S\).

## 4. What scalar defect collapse can be transported

The already paid GHSC9 and PRF7–9 give, for every real \(v\ge1\),
\[
 |\partial_{\log v}\log\delta_v|\le L_0,
 \qquad L_0=4\log81+8\log9.
 \tag{SQE10}
\]
Here \(\delta_v>0\) at each finite scale, so integration is legitimate. GW14 additionally gives \(\delta_r\le C_7(v/r)^7\delta_v\) for \(v\ge r\ge R_0\). Combining these old estimates with SQE9 gives
\[
 A_\Lambda^{-L_0}\delta_u\le\delta_{s(u)}
 \le\min\{A_\Lambda^{L_0},C_7A_\Lambda^7\}\delta_u
 \quad(u\in\mathcal U_\Lambda\text{ sufficiently large}).
 \tag{SQE11}
\]
Thus **every given** sequence \(u_n\to\infty\) in this unchanged fixed corridor with \(\delta_{u_n}\to0\) has the explicit image \(s(u_n)\to\infty\) in the existing selector, with \(\delta_{s(u_n)}\to0\). No subfamily of the input sequence is selected to make this true. Repeated image radii are harmless and cannot stay bounded. Conversely collapse of these images implies collapse at the input radii by SQE11. These are scalar moment comparisons, not comparisons of random records.

For example, at the image radii the already proved SNC17 now applies with their **own** complete Gaussian source, ordered \(\pi_{s(u_n)}^{\otimes2}\), actual proper completion and original all-real horizon. For fixed \(0<\rho<1\), fixed \(1<p<6/5\), and the old allowed caps \(K_n\to\infty\), it gives
\[
 \mathcal H_{{\rm all},s(u_n)}^{\rm late}(f)
 \ge\psi(c_{s(u_n)}-1)
 -B_p[3/K_n+C_\rho\delta_{s(u_n)}]^{1-1/p}-e_{s(u_n)},
 \quad\liminf_n\mathcal H_{{\rm all},s(u_n)}^{\rm late}(f)\ge2-\log3,
 \tag{SQE12}
\]
where \(\psi(x)=x-\log(1+x)\), \(c_s=3-2\delta_s\), and \(e_s\to0\) is SNC's inherited all-real early bound. Formula SQE12 is explicitly an application of SNC/SUI, not a new potential, original-likelihood moment estimate, or native capture bound. In particular it does **not** assert the same lower bound for \(\mathcal H_{{\rm all},u_n}^{\rm late}\) by changing the displayed subscript. Scalar SQE11 supplies no coupling of those two history laws. The older H-based initial-likelihood mechanism also retains its existing attribution; this note does not claim that proximity is the only route to a conditional statement on an SQ list.

## 5. Remaining quantifier and scope boundary

For an arbitrary divergent real-scale family with \(\delta_{u_n}\to0\), the missing statement is still an actual-model bound placing appropriate selected scales within a defect-controlled distance. Fixed-corridor membership is a hypothesis above, not a consequence of collapse. GW15–19 already give asymmetric sufficient distances to any fixed selected set; GHSC/PRF's old bound SQE10 also supplies the symmetric sufficient condition \(L_0|\log(s_n/u_n)|-\log(1/\delta_{u_n})\to-\infty\). Merely restating these sufficient conditions would not pay a gap estimate, and none is claimed here. Positive logarithmic density does not imply intersection with the collapse family or these shrinking defect-dependent distance requirements.

The GW21–30 artificial example is credited at its precise scalar scope. It is not an actual Ising covariance, does not realize the original SQ definition, and was not advertised as satisfying every stronger GHSC source-norm constraint. It cannot serve here as a physical counterexample to a possible all-scale transfer. This note produces neither such a counterexample nor a proof of general transfer. It also does not upgrade SMC/PRF's vanishing SQ floor to a positive uniform floor, or turn SNC's completed positive hit cost into a positive legal residual-spin trial. The unsigned/signed native bounds and the original deficit remain distinct.

All lattice estimates were used after their prescribed critical free limit. At each fixed radius, the full Gaussian sums converge absolutely or by nonnegative summation; SQE5 is proved before any family limit. No finite-box translation-invariance assertion, deleted-graph MMS envelope, continuum approximation, changing source width in the target experiment, or interchange of the scale limit and outer-volume limit is made. The two Gaussian widths in \(\Xi(R)=\lambda_{\sqrt2R}\) are kept exact throughout.

## 6. Attribution and actual work

SMC supplies the exact original SQ definition and its near-field bound; MMS's global axial domination is adopted through the actually read SIE/SUI bodies, without relabeling their primary ancestors as newly read. SD supplies the selector, its strict-record convention, and Gaussian doubling. GW supplies all-real dilations, old gap criteria and the carefully delimited artificial example. GHSC/PRF supply the uniform logarithmic defect comparison. SIE/SUI/SNC supply the separate selected-prior and actual completed-record conclusions. Their full reviews are bound at the precise read scopes in the old preparation. The new analytic deduction claimed here is SQE5–9's full-source, fixed-corridor proximity to **that exact** already fixed selector, and its scalar application SQE11. No repository-wide priority statement is made.

The original author source-preparation was frozen before this candidate was written. After the preliminary proximity derivation was reported to root, SD and its complete review were fetched at the known fixed old ref, fully read, and separately frozen; the preparation was not retrospectively changed. Root's navigation and scope questions supplied no proof step. SRP and all unhanded new candidates remained unread. This author previously wrote PRF and reviewed SNC; those old roles are disclosed and create no independent review of this note or new ancestor votes. No mathematical program, numerical scan, or received helper was used. Exact local identity/copy operations and the two readonly SD file requests are recorded separately.
