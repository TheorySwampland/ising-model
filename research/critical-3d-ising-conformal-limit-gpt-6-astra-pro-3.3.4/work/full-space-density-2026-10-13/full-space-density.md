# Full-space attachment density from the original query horizon

Ising 3.3.4. FSD-v1, 2026-10-13. Author: Lacia, in the current single-agent continuation. **Complete candidate proof with author checking; no independent review has occurred in this turn. Not an adopted replacement for a previously reviewed theorem.** The original non-Gaussian conformal full-limit problem remains OPEN. The remote source pin is `63e473c0de70dd01910a8a31c77e25139cd1fc46`.

## 1. Result and its relation to the previous gap

The argument retains the original P60 completed attachment density and allows every original completed precolor mask \(0\le F_k\le1\), including \(F_k=1\) and the exact bounded P60.28 remainder. It imposes **no Gaussian envelope, spatial cutoff, or decay of \(F_k\) with the query origin**.

For the part with initial likelihood at most a fixed \(s\ge1\), the candidate proves a weak \(L^{3/2}\) density estimate at every real radius. On the same stipulated H family used in RA/AE/EL, it proves, for the full unclipped density,
\[
 E_P[j_F1_{\{j_F>v\lambda_R\}}]
 \le C_{\mathcal H}v^{-1/5}[\log(ev)]^{3/5},\qquad v\ge1,
 \tag{FSD-A}
\]
and hence \(E_Pj_F^q\le C_{\mathcal H,q}\lambda_R^{q-1}\) for every separately fixed \(1<q<6/5\). This is not a strong endpoint \(L^{6/5}\) theorem. The H assumption is not needed for the initially clipped estimate, and is not removed from FSD-A.

The source-relative new step is to stop RADM's density calculation **before** replacing the actual query count by an unweighted complete-component size. The ordinary QH lifetime estimate then supplies the missing full-space clock input. Deterministic query-index truncation also gives the endpoint tail without putting a future event through the unread-first-current projection.

QH owns the ordinary lifetime tail, RADM/AGO/P60 own the exact cancellation and coarse projection, and RA/AE/EL own the initial-likelihood tail. These are adopted inputs, not newly discovered here. No repository-wide or literature-wide priority claim is made; a concurrently prepared, unpublished attachment manuscript in another unit has not been read.

## 2. Original probability and the exact input contract

At fixed real \(R\ge1\), use the prescribed infinite-volume free critical nearest-neighbor zero-field Ising state on \(\mathbb Z^3\). Put
\[
\begin{gathered}
 w_R(z)=e^{-|z|_2^2/(2R^2)},\qquad
 \lambda_R=\sum_z w_R(z)G(z)\ge1,\qquad
 V_R=\sum_{z,u}w_R(z)w_R(u)G(z-u),\\
 \pi_R(a,b)=w_R(a)w_R(b)G(a-b)/V_R,\\
 P_R=\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing},\qquad
 \xi_R=\frac{g(a\triangle b\triangle x\triangle y)}{G(a-b)G(x-y)},\qquad
 1\le\xi_R,\quad E_P\xi_R\le3.
\end{gathered}\tag{FSD1}
\]
Both ordered pair priors, all physical coincidences, the actual initially vacuum second current, every positive even integer count, and the ordinary completion remain. Only source boundaries use symmetric difference. The ordinary nominal NS rule is the unchanged target-blind rule used by QH/SP/FPM/GPC; the observation \(\nu\le\tau\) and masks may depend on the independent target pair but do not change that ordinary rule. Here \(\tau\) is the original total number of physical edge queries, not a changed-current killing time or an extinction-weighted selected index.

Suppress \(R\) in intermediate formulas. Write \(h_k=h_k^+\) for the original supported heavy answered loss, extended by zero at excluded indices. With the existing admitted finite cap \(\Lambda\), retain
\[
\begin{gathered}
 Z_0=1_{\mathcal A}\min(\xi,\Lambda),\qquad
 \sum_k h_k\le Z_0\le\xi,\\
 \mathfrak a_k=m_k\omega_k/\varpi_k,\qquad
 0\le\mathfrak t_k\le1,\qquad
 j_F=\sum_{k<\nu}h_k\mathfrak a_k\mathfrak t_kF_k,\qquad
 0\le F_k\le1,\quad E_Pj_F\le3,\\
 h_k\mathfrak a_k\le\xi\quad\text{on the actual completed sample}.
\end{gathered}\tag{FSD2}
\]
The last line is RAD7/AGO8's **single-allocation cancellation**, not \(\mathfrak a_k\le1\). The original scalar mask \(m_k\) occurs once inside \(\mathfrak a_k\). The auxiliary test current defining \(\mathfrak t_k\) is not the actual second current. The original source normalizers, exterior source square, heavy-answer mixture and factorial magnitude kernels are unchanged. Unsupported and zero-denominator terms are zero before division. No assertion \(L_0=Z_0\) is used.

The operative coarse projection, RAD8–9, is
\[
 E_P\sum_k h_k\mathfrak a_k\mathfrak t_k\psi_k
 \le E_P\sum_k h_k\psi_k,
 \tag{FSD3}
\]
for nonnegative scores measurable in the original permitted coarse field at index \(k\). That field keeps the actual second current and queried first-current counts, and excludes unread first-current counts. In particular \(Z_0,\xi,\mathfrak a_k\) and deterministic index indicators are allowed. A bounded future \(F\) must first be discarded before applying this formula. At each supported history, the formula integrates \(\omega\mathfrak t/\varpi\) with the unread first current, whose conditional integral is at most one, and then restores the complete original coefficient. It does not assert pointwise domination of the completed carrier. Unbounded nonnegative scores are treated by truncation, with finite horizons first, exactly as in RADM.

These statements are [RADM RAD2–9 and RAD13–17](../original-p-root-clock-and-attachment-density-moments.md). The original initial-tail transport is [RA9](../retained-window-2026-10-13/original-attachment-allocation-concentration.md):
\[
 E_P[j_F1_{\{\xi>s\}}]\le T_R(s),\qquad
 T_R(s):=E_P[\xi1_{\{\xi>s\}}],\quad s\ge1.
 \tag{FSD4}
\]
Indeed discard \(F\le1\), retain only the initial indicator in FSD3, and then use \(\sum h_k\le\xi\). This proof preserves arbitrary future dependence of the original \(F\).

## 3. The original lifetime, including the compact-radius extension

[QH20](https://github.com/TheorySwampland/ising-model/blob/63e473c0de70dd01910a8a31c77e25139cd1fc46/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-extinction-query-horizon.md) gives a fixed model threshold \(R_0\ge2\) and
\(P_R(\tau>t)\le\min(1,C_\tau\sqrt{\lambda_R/t})\) for \(R\ge R_0\), \(t>0\). It is a theorem in the ordinary unweighted law. It has a separate proof from the source's extinction-weighted statement. Adjoining the independent target pair leaves its probability unchanged.

Here is an explicit extension to \(1\le R\le R_0\), rather than an assumed extension of QH's printed range. For the generating-pair/current marginal only,
\[
 \pi_R(a,b)\le\frac{V_{R_0}}{V_R}\pi_{R_0}(a,b)
 \le V_{R_0}\pi_{R_0}(a,b),
\]
because \(w_R\le w_{R_0}\) and \(V_R\ge1\). The conditional sourced-plus-vacuum current kernel and ordinary policy are the same. The target pair can be summed out, since \(\tau\) is target-blind. Thus
\(P_R(\tau>t)\le V_{R_0}C_\tau\sqrt{\lambda_{R_0}/t}\).
Using \(\lambda_R\ge1\) and enlarging a fixed model constant gives, for **every real \(R\ge1\)**,
\[
 P_R(\tau>t)\le\min\{1,C\sqrt{\lambda_R/t}\},\qquad
 E_P\min(\tau,n)\le2C\sqrt{\lambda_R n}\quad(n\ge1).
 \tag{FSD5}
\]
Take \(C\ge1\). The second inequality is \(E\min(\tau,n)=\int_0^nP(\tau>t)dt\) and the integrable upper bound \(C\sqrt{\lambda_R/t}\). It does not assert \(E\tau<\infty\). Also, for \(0<r<1/2\),
\(E(\tau/\lambda_R)^r\le1+rC/(1/2-r)\).

This compact-radius comparison uses one generating prior, not the square of its density. It does not compare a target-dependent completed observable between radii. The constants are independent of the admitted cap and bounded mask. The empty trace for \(a=b\) is retained.

## 4. Finite-horizon quadratic estimate and actual late mass

For \(s\ge1\) and integer \(n\ge1\), define
\[
 j_s=1_{\{\xi\le s\}}j_F,\quad
 U_{s,n}=1_{\{\xi\le s\}}\sum_{k<\nu\wedge n}h_k\mathfrak a_k\mathfrak t_kF_k,
 \quad V_{s,n}=j_s-U_{s,n}\ge0.
\]
The candidate's central estimate is
\[
 E U_{s,n}^2\le s^2E\min(\tau,n),\qquad
 E V_{s,n}\le sP(\tau>n).
 \tag{FSD6}
\]

For the first inequality use weighted Cauchy on the finite list with weights \(h_k\mathfrak t_k\):
\[
 U_{s,n}^2
 \le1_{\{\xi\le s\}}Z_0
       \sum_{k<\nu\wedge n}h_k\mathfrak a_k^2\mathfrak t_kF_k^2
 \le1_{\{\xi\le s\}}Z_0
       \sum_{k<\nu\wedge n}h_k\mathfrak a_k^2\mathfrak t_k.
\]
The last expectation is FSD3 with the permitted score
\(\psi_k=1_{\{\xi\le s\}}1_{\{k<n\}}Z_0\mathfrak a_k\).
The physical hit factor is still present when this projection is performed. Hence the expectation is at most
\[
 E[1_{\{\xi\le s\}}Z_0\sum_{k<\nu\wedge n}h_k\mathfrak a_k]
 \le E[1_{\{\xi\le s\}}Z_0\xi\min(\tau,n)]
 \le s^2E\min(\tau,n).
\]
All-zero lists contribute zero. The score is truncated before the coarse integral if necessary; monotone convergence restores it.

For the second inequality discard \(F\), and project with the pre-answer score \(1_{\{\xi\le s\}}1_{\{k\ge n\}}\), first at a finite upper horizon. Only **after** restoration use
\(\sum_{n\le k<\nu}h_k\le\xi1_{\{\tau>n\}}\).
This proves the second part of FSD6 after increasing the upper horizon. In particular, the proof never holds \(\{\tau>n\}\), \(\{j_F>B\}\), or the future mask fixed in unread-first integration.

## 5. Complete-density tail and the initially clipped endpoint

For any two nonnegative variables \(u,v\) and \(B>0\),
\[
 (u+v)1_{\{u+v>B\}}\le2v+2u^2/B.
\]
If \(u\le B/2\) on the left-hand event, then \(v>B/2\ge u\); otherwise \(u\le2u^2/B\). This proves the inequality in both branches.

Apply it first with \(u=U_{s,n}\), \(v=j_F-U_{s,n}\), and then use FSD4–6. The exact all-real finite-scale conclusion is
\[
 E[j_F1_{\{j_F>B\}}]
 \le 2T_R(s)+2sP(\tau>n)
       +\frac{2s^2}{B}E\min(\tau,n).
 \tag{FSD7}
\]
Apply the same argument to \(j_s\), for which the initial high part is absent. If \(B\ge s\), choose \(n=\lceil B/s\rceil\), so
\(B/s\le n\le2B/s\). FSD5 gives
\[
 E[j_s1_{\{j_s>B\}}]
 \le K s^{3/2}\sqrt{\lambda_R/B},\qquad
 K=(2+4\sqrt2)C.
\]
For \(B<s\), the right side is at least \(K\), and the mass bound \(Ej_s\le3\) applies. Thus for every \(B>0\), every real \(R\ge1\),
\[
 \boxed{E[j_s1_{\{j_s>B\}}]
 \le\min\{3,Ks^{3/2}(\lambda_R/B)^{1/2}\}.}
 \tag{FSD8}
\]
Consequently \(P(j_s>B)\le Ks^{3/2}\lambda_R^{1/2}B^{-3/2}\), a weak \(L^{3/2}\) statement. No H family and no spatial envelope are used.

The same choice in FSD7, and the mass bound for \(B<s\), yield
\[
 E[j_F1_{\{j_F>B\}}]
 \le\min\left\{3,\inf_{s\ge1}
 [2T_R(s)+Ks^{3/2}(\lambda_R/B)^{1/2}]\right\}.
 \tag{FSD9}
\]
This is an all-real statement for the **unclipped** completed density, with its actual initial tail left explicit. It is not a uniform tail theorem for that initial likelihood.

## 6. Same-H unclipped endpoint and full-space moments

Now additionally assume exactly the fixed H family on which RA11/AE/EL proves
\(T_R(s)\le A_{\mathcal H}\log(es)/s\) for every \(s\ge1\), with one common constant. The family is stipulated; this proof neither constructs it nor intersects it with RADM's separate record family. No deficit-to-zero assumption is needed for the present estimates on that family.

For \(v\ge1\), put \(L_v=\log(ev)\) and choose the analytical initial cutoff
\(s=v^{1/5}L_v^{2/5}\). It is at least one and at most \(v\), because \(L_v\le v\). Also \(\log(es)\le L_v\). With \(B=v\lambda_R\), FSD9 gives
\[
 \boxed{E[j_F1_{\{j_F>v\lambda_R\}}]
 \le\min\{3,C_{\mathcal H}v^{-1/5}L_v^{3/5}\}.}
 \tag{FSD10}
\]
The two terms balance: \(L_v/s=v^{-1/5}L_v^{3/5}\) and
\(s^{3/2}v^{-1/2}=v^{-1/5}L_v^{3/5}\).

For \(q>1\), nonnegative integration gives
\(Ej^q=(q-1)\int_0^\infty B^{q-2}E[j1_{\{j>B\}}]dB\).
The part below \(\lambda_R\) is at most \(3\lambda_R^{q-1}\). Above it, FSD10 gives an integral proportional to
\(\lambda_R^{q-1}\int_1^\infty v^{q-11/5}[\log(ev)]^{3/5}dv\),
which is finite exactly for the asserted strict range. Hence
\[
 \boxed{E_Pj_F^q\le C_{\mathcal H,q}\lambda_R^{q-1},\qquad
 \|j_F\|_q\le C_{\mathcal H,q}\lambda_R^{1-1/q},\quad1<q<6/5.}
 \tag{FSD11}
\]
The constants may depend on the fixed order and H constants, but not on \(R\), the admitted finite cap, or \(F\). No strong endpoint is asserted. FSD8 similarly gives each fixed \(1<q<3/2\) for \(j_s\), with constants depending on \(s\).

An alternative author derivation checks the exponent independently of the tail optimization, but is **not an independent review**. RAD13–17 with \(F^q\le1\), stopped before the root-mass replacement, gives
\(Ej_F^q\le E[\xi^q\tau^{q-1}]\) for \(1<q\le2\).
If \(1<q<6/5\), choose
\(q/(3-2q)<a<2\), and \(r=(q-1)/(1-q/a)<1/2\).
Hölder with \(q/a+(q-1)/r=1\), the same-H \(a\)-moment of \(\xi\), and QH's \(r\)-moment of \(\tau/\lambda_R\) reproduce FSD11. For example \(q=7/6,a=15/8,r=15/34\) gives \(28/45+17/45=1\). This route does not establish the endpoint logarithmic power in FSD10; the deterministic-horizon argument does.

## 7. Transfer to actual completed events and full future lifetime

Let \(A\) be **any event of the original completed sample**, with \(p_A=P_R(A)\). The density tail, now proved on that completed sample, allows the ordinary split
\(E[j1_A]\le Bp_A+E[j1_{\{j>B\}}]\).
There is no further coarse projection. Optimizing FSD8, and separately FSD10, gives
\[
\begin{aligned}
 E[j_s1_A]&\le\min\{3,Cs(\lambda_Rp_A)^{1/3}\},\\
 E[j_F1_A]&\le\min\{3,C_{\mathcal H}d^{1/6}[\log(e/d)]^{1/2}\}
 \quad(0<d:=\lambda_Rp_A\le1).
\end{aligned}\tag{FSD12}
\]
The second line uses \(B=\lambda_Rv\),
\(v=d^{-5/6}[\log(e/d)]^{1/2}\), and
\(\log(ev)\le(4/3)\log(e/d)\). At \(p_A=0\) the costs vanish. If \(d>1\), only the mass bound is asserted. The displayed function need not be treated as monotone on the entire interval; the cutoff proof supplies the inequality directly.

In particular, for RA's actual support event \(\mathsf B_R\), with probability \(\beta_R\), FSD12 bounds the entire actual fee \(m_F\). On the same H family, \(\lambda_R\beta_R\to0\) is a sufficient full-fee disappearance condition without a numerical cap factor or a supplied \(\kappa_f\) estimate. This condition is **not proved**. It does not follow merely from \(\beta_R\to0\), nor does the coarse bound \(\beta_R\le c_Lq_*\) establish it.

There is also a genuine full-future statement, at a larger time scale. For \(v\ge1\), QH/FSD5 gives
\(P_R(\tau>v\lambda_R^3)\le C/(\lambda_R\sqrt v)\).
Use this probability only in the already proved completed-event inequality FSD12. For the same-H bound first take \(v\ge\max(1,C^2)\) and use the deterministic upper \(d_0=C/\sqrt v\) in the cutoff proof; the compact interval of smaller \(v\) is absorbed using mass three. Thus
\[
\begin{aligned}
 E[j_s1_{\{\tau>v\lambda_R^3\}}]&\le\min\{3,Cs v^{-1/6}\},\\
 E[j_F1_{\{\tau>v\lambda_R^3\}}]&\le
 \min\{3,C_{\mathcal H}v^{-1/12}[\log(ev)]^{1/2}\}.
\end{aligned}\tag{FSD13}
\]
The first line holds at all real radii with no H assumption; the second retains H. Tail integration proves
\[
 E[j_s(\tau/\lambda_R^3)^r]\le C_{s,r}\ (0<r<1/6),\qquad
 E[j_F(\tau/\lambda_R^3)^r]\le C_{\mathcal H,r}\ (0<r<1/12).
 \tag{FSD14}
\]
These concern the **whole ordinary future lifetime** under the actual attachment measure, not just the selected prefix. The cost is the explicitly worse \(\lambda_R^3\) scale. They do not claim full-future control on the natural \(\lambda_R\) scale, or any endpoint moment. They do not transfer to a raw occupation measure with the physical \(\mathfrak t\) factor removed. At positive selected mass the normalized bounds divide by that actual mass; zero mass creates no probability.

## 8. Terminal-clearing application without a squared-allocation input

Suppose \(D\ge0\) is any original completed variable with
\(ED\le\varepsilon\le1\), \(Ee^{D/2}\le2\), as for the actual \(D_T,D_E\) in [TE5–6](../terminal-endpoint-2026-10-13/endpoint-terminal-clearing-and-cost-concentration.md). At \(\varepsilon=0\), \(D=0\) almost surely and all costs below vanish.

For \(0<\varepsilon\le1\),
\(P(D>t)\le\min(1,\varepsilon/t,2e^{-t/2})\).
FSD12's first line and layer cake show
\[
 \boxed{E[j_sD]\le Cs(\lambda_R\varepsilon)^{1/3}
                       [\log(e/\varepsilon)]^{2/3}.}
 \tag{FSD15}
\]
For detail, split \(\int_0^\infty P(D>t)^{1/3}dt\) at
\(\varepsilon\) and \(12\log(e/\varepsilon)\). The low part is at most \(\varepsilon\); the middle part is at most a constant times
\(\varepsilon^{1/3}[\log(e/\varepsilon)]^{2/3}\); the remaining exponential integral is at most a constant times \(\varepsilon^2\).

For the full unclipped density on H, FSD11 at \(q=7/6\) gives \(\|j_F\|_{7/6}\le C_{\mathcal H}\lambda_R^{1/7}\). The same small-mean/exponential-tail hypotheses give
\(ED^7\le C\varepsilon[\log(e/\varepsilon)]^6\): integrate the Markov bound up to \(16\log(e/\varepsilon)\), and use the exponential bound above it. Hölder therefore proves
\[
 \boxed{E[j_FD]\le C_{\mathcal H}(\lambda_R\varepsilon)^{1/7}
                           [\log(e/\varepsilon)]^{6/7}.}
 \tag{FSD16}
\]
This is an actual completed-density bound, not a \(j_F\le\xi\) assertion and not an estimate obtained by setting \(\kappa_f\) to a constant. It keeps a susceptibility loss. In particular it does **not** prove the actual terminal error small for \(\varepsilon_T=\delta_R\) or \(\varepsilon_E=\min(1,\delta_R/p_D)\). Previously proved AE's same-H lower bound \(\lambda_Rq_*\ge k_{\mathcal H}>0\), together with \(q_*\le8\delta_R\), even gives \(\lambda_R\delta_R\ge k_{\mathcal H}/8\). Thus the sufficient vanishing products printed by FSD15–16 do not close the original positive-mass same-H collapse problem. This is a limitation of those upper estimates, not a lower bound on the actual clearing integral.

## 9. Endpoint calibration in an abstract contract, not in Ising

These examples concern only FSD2–5's reduced cancellation/projection/tail input. They are **not current configurations or counterexamples to stronger estimates in the original critical Ising model**.

Let an initial record specify an integer \(N\) and \(\xi\). An additional hidden Bernoulli variable \(H\), not in any pre-answer/coarse field, has conditional success probability \(1/N\). For \(k<N\) put
\[
 h_k=\xi/N,\qquad \mathfrak a_k=N,\qquad
 \mathfrak t_k=H,\qquad F_k=1.
 \tag{FSD17}
\]
Then \(\sum h=\xi\), \(h\mathfrak a=\xi\), and
\(E[\mathfrak a\mathfrak t\mid N,\xi]=1\); the coarse projection is exact. The full density is \(j=\xi NH\), and \(Ej=E\xi\) on the nonempty records. Empty baseline records have \(N=0\), no divided expression, and density zero. Truncate the examples at any finite level \(M\), putting omitted mass on that baseline; every cap can be chosen finite and larger than the largest \(\xi\). All tail constants below are uniform in \(M\).

First let \(\xi=1\), \(P(N=4^m)=2^{-m}\), \(1\le m\le M\), with the remaining probability on the empty record. With \(\lambda=1\), the ordinary lifetime has the required \(t^{-1/2}\) tail, while
\[
 Ej^{3/2}=\sum_{m=1}^M 2^{-m}(4^m)^{1/2}=M.
 \tag{FSD18}
\]
Also \(E[j1_{\{j>4^m/2\}}]\ge2^{-m}\). Hence the clipped weak \(3/2\) endpoint cannot be upgraded to a uniform strong endpoint from these reduced inputs alone, even with a fixed cap greater than one.

For the joint endpoint let
\(P(m)=\tfrac14m4^{-m}\), \(1\le m\le M\),
\(\xi_m=2^m\), and \(N_m=\lceil16^m/m^2\rceil\); put the remaining mass on an empty record with \(\xi=1\). Then \(E\xi\le3/2\). Direct geometric sums give
\(P(\xi>s)\le C\log(es)/s^2\),
\(E[\xi1_{\{\xi>s\}}]\le C\log(es)/s\), and
\(P(N>t)\le C/\sqrt t\), uniformly in \(M\). To check the last bound, \(N_m\asymp16^m/m^2\) increases geometrically, while \(\sum_{l\ge m}P(l)\asymp m4^{-m}\).

On the hidden successful record m, \(j_m=2^mN_m\asymp32^m/m^2\). At \(B_m=j_m/2\),
\[
 E[j1_{\{j>B_m\}}]\ge\tfrac14m2^{-m}
 \asymp B_m^{-1/5}[\log(eB_m)]^{3/5},\qquad
 Ej^{6/5}\ge\tfrac14\sum_{m=1}^M m^{3/5}\longrightarrow\infty.
 \tag{FSD19}
\]
Thus neither a larger decay power than \(1/5\), nor the same power with a smaller logarithmic exponent than \(3/5\), follows uniformly from this reduced contract. The example calibrates the new endpoint arithmetic, not the true optimal Ising density tail.

## 10. Limit, status and remaining obligation

Every new calculation is performed after the original fixed-radius infinite current law and completed kernel have been constructed. Finite query-index sums are treated first; nonnegative monotone convergence then gives the infinite sum. The compact-radius comparison only changes Gaussian generating weights in already constructed ordinary laws with the same policy. It introduces no joint outer-box/radius limit or source cutoff. The ordinary half-moment endpoint, strong density endpoints and normalized mass floors are never assumed.

The full-space weak density moment is a successor to RADM's Gaussian-envelope theorem, not a claim that its stronger moment on that narrower class was wrong. GPC still supplies the more natural Gaussian selected-prefix scale; FSD13 pays a different complete-future quantity at the larger \(\lambda_R^3\) scale. No physical observer is changed and no \(\mathfrak t\) factor is discarded before the legal projection.

Still unpaid are a scale-effective bound on the original remaining fee, a positive original macroresponse, and the joint high-allocation/clearing or restoration mechanism at the scales needed by the original proof. Fixed anomalous exponent and amplitude, full-real-mesh uniqueness and every Schwartz moment, non-Gaussianity of that same limit, OS/clustering and full Möbius/SCT remain unproved by this candidate.

The complete proof and calibration were written and checked by the same author. The alternate strong-moment derivation is an author cross-check, not a nonauthor vote. A complete nonforming review of the source match, FSD1–19, every unnumbered argument and the endpoint examples remains required before adoption. No independent reviewer, author reception of such a review, remote commit or publication is claimed.
