# Predictable root mass and the reciprocal second-allocation cost

Unit **Ising 3.3.4**. **PRA-v1 sole-author candidate; separate complete nonauthor review pending.** New author: `/root/explore_occupation`. Root assigned the unpaid-cost question and subsequently requested packaging; it supplied no new proof step or repair. The original three-dimensional critical non-Gaussian conformal-limit problem remains **OPEN**.

The new bound pays a specific cost left explicit by AFN21 and IFM27. The actual reciprocal second-allocation integral is at most a logarithmic root-clock cost. The mechanism is to replace the completed reciprocal by the inverse mass of the distinct roots and query origins already known when the current query is selected, before applying the existing coarse projection. This gives an original-law bound for the full squared allocation inside every IFM inverse gate, without an allocation-size cutoff. It does not control the inverse-gate complement.

The direct mathematical sources are the exact [AFN main][AFN] and [complete review][AFN-R], [IFM main][IFM] and [complete review][IFM-R], and [RADM main][RAD] and [complete review][RAD-R]. Their historical candidate headers remain unchanged; the later matching reviews carry their accepted scopes. No source review vote transfers to this candidate.

## 1. Original law, finite caps and existing contracts

Use the critical free zero-field nearest-neighbor state on \(\mathbb Z^3\). At every real \(R\ge1\), retain
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 F_R(u)=\sum_vw_R(v)G_{uv},\quad
 V_R=\sum_uw_R(u)F_R(u),\quad
 \lambda_{B,R}=F_R(0),\quad \lambda_{M,R}=V_R/W_R.
 \tag{PRA1}
\]
The exact current marginal is the original ordered-pair mixture
\[
 P_R^{\rm cur}=\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing},
 \qquad \pi_R(u,v)=w_R(u)w_R(v)G_{uv}/V_R.
 \tag{PRA2}
\]
The first current has boundary \(a\triangle b\); the second is vacuum. The independent target pair has total mass one and adds no current source. Repeated physical labels are retained; XOR applies only to boundaries. Write \(P_R\) for the same original full-record probability extension, including the adaptive query record, actual heavy answer, actual second-answer/count mixture and retained masks. Its conditional record kernel has mass one. No current-only marginal, conditional completion source or physical coloring law is changed. [IFM1–5; RAD1–6.]

Every statement is for **each fixed already admitted finite cap** \(\Lambda\), the original stop \(k<\nu\le T\), and the original supported losses \(h_k^+\). An analytic index cutoff \(N\) will be removed; the actual finite cap is never sent to infinity. Keep the original \(Z_0\), \(L_k\), \(\xi\), \(m_k\), \(\omega_k\), \(\varpi_k\) and physical hit fraction \(\mathfrak t_k\). In particular,
\[
 a_k=m_k\omega_k/\varpi_k,\quad 0\le m_k\le1,\quad
 h_k^+a_k\le L_k\le\xi,\quad
 \sum_kh_k^+\le Z_0\le\xi,
 \qquad E_{P_R}\xi\le3.
 \tag{PRA3}
\]
Divisions are evaluated only on the existing supported positive domain and are zero on unused branches. The bound on total lost mass is not an alive-density ceiling \(L_k\le Z_0\). The actual density already contains the heavy and second-answer/magnitude mixtures; none is inserted again. [RAD4–9 and its review §§2–3; AFN11, 14.]

Let \(K=K_a\cup K_b\) be the root union in the full positive support of \(n_1+n_2\), counting a common component once, and set \(A_R=\sum_{z\in K}w_R(z)\). Root singletons and positive even counts remain. For the first-current-only proof FK coins \(\zeta\) of AFN4, define the already averaged factor
\[
 S_R=\sum_{z\in C_a(\operatorname{supp}(n_1)\cup\zeta)}w_R(z),\qquad
 \mathsf D_R=E_\zeta[(A_R+S_R)^{-1}\mid a,b,x,y,n_1,n_2],
 \quad 0<A_R\le W_R,\quad 0<\mathsf D_R\le A_R^{-1}.
 \tag{PRA4}
\]
The coins are not supplied to the stopping rule. \(\mathsf D_R\) is a completed-current function before later physical coloring/noise; it is not generally coarse measurable. This manuscript never identifies \(K\) with the augmented first-current FK cluster, nor assumes \(K_a=K_b\). [AFN3–4, 8–9; IFM4, 6–7.]

The quantitative inputs, all already stated in AFN/IFM, are
\[
 E_{P_R}A_R\le2\lambda_{B,R},\quad
 \vartheta_0:=\inf_{s\ge1}\frac{W_{s/\sqrt2}}{W_s}>0,\quad
 \vartheta_0\lambda_{B,R}\le\lambda_{M,R}\le\lambda_{B,R},\quad
 F_R(u)\le\lambda_{B,R},\quad
 C_\xi:=\sup_{R\in E_{5/4}}E_{P_R}\xi^{5/3}<\infty.
 \tag{PRA5}
\]
Here \(E_{5/4}\) is exactly IFM5/RAD19's existing strict record family, with the same initial moment and admitted constructions. AFN2 and its proof of AFN5, together with AFN-R §2, supply the first moment, Gaussian envelope and \(\vartheta_0\) contract. The Gaussian statements hold for every real scale; hence evaluating them also at \(\sqrt2R\) does not intersect or replace a record family. The two lambdas stay distinct. In particular \(\lambda_{B,R}\ge1\) because \(G_{00}=w_R(0)=1\), and it diverges on this family by the existing AFN contract.

## 2. The original integral and the mass known at query selection

For a nonnegative original completed score \(G_k\), use the explicit nonnegative extension
\[
 \mathcal C(G)=E_{P_R}\sum_{k<\nu}h_k^+a_k\mathfrak t_kG_k,\qquad
 \kappa_{D,R}:=\mathcal C(a_kw_R(z_k)\mathsf D_R).
 \tag{PRA6}
\]
For scores above one this is an extended integral, as in AFN20 and IFM26, obtained by nonnegative truncation and scaling. It is not the bounded-score total-fee estimate \(\mathcal C(G)\le3\), nor an ordinary/connected comparison for an unbounded score. The integrand of \(\kappa_{D,R}\) contains two allocations and its true hit fraction.

At a query that actually exists, let \(z_k\) be its origin after selection and before its answer. Define distinct sets and masses
\[
 V_\circ=\{a,b\},\qquad
 M_\circ=\sum_{z\in V_\circ}w_R(z),\qquad
 V_k=V_\circ\cup\{z_0,\ldots,z_k\},\qquad
 M_k=\sum_{z\in V_k}w_R(z).
 \tag{PRA7}
\]
Only the prefix through the selected origin \(z_k\) is used. In a term with \(k<\nu\), every earlier listed query is also before \(\nu\). Outside existing included nodes assign the score zero, with an arbitrary positive denominator such as \(M_\circ\). The set notation counts \(a=b\), repeated query origins, and a query origin equal to an initial root only once.

The original query policy knows the initial marks, earlier query origins and the currently selected origin before reading its answer. Consequently \(M_k\) is measurable already then, and in particular in RAD8's larger coarse field \(\mathcal G_k^{2,q1}\), which contains the full actual second current and all queried first-current integers including the current edge. Including \(z_k\) in \(M_k\) is essential for the harmonic estimate; it does not require learning its answer. The completed mass \(A_R\) is not made coarse measurable.

RADM10 and its full review §3 give the original root genealogy: every permitted query origin is connected to an original root by the previously known rooted history, including before a double-zero answer. Thus, on the same completed sample and at every included node,
\[
 0<M_\circ\le M_k\le A_R\le W_R,\qquad
 w_R(z_k)\le M_k,\qquad \mathsf D_R\le M_k^{-1}.
 \tag{PRA8}
\]
These facts persist almost surely under the actual conditional completion kernel on supported histories. They do not assert anything on a source-null history. The complete positive second current and restored first-current counts are retained in that genealogy. No auxiliary root or proper-\(Q\) future enters.

## 3. A harmonic bound for the actual reciprocal second allocation

**Proposition 1.** For the original law and each fixed admitted finite cap,
\[
 \boxed{\quad
 \kappa_{D,R}\le
 \mathcal C\!\left(\frac{a_kw_R(z_k)}{M_k}\right)
 \le\Delta E_{P_R}\!\left[\xi\left(1+\log\frac{A_R}{M_\circ}\right)\right],
 \qquad\Delta=6.
 \quad}
 \tag{PRA9}
\]
An extended right side is allowed at this stage; the next section proves its finite logarithmic bound on \(E_{5/4}\).

**Proof, conditional step.** On an actual supported history, RAD8 fixes the actual post-heavy first source \(A_k\) in \(\alpha_k=P_{D_k}^{A_k}\), the full actual second current and all read first-current integers. This source set \(A_k\) is distinct from the scalar root mass \(A_R\). Its existing density inequality is
\[
 \bar d_{C,k}=\frac{\omega_k}{\varpi_k}E_{\alpha_k}\mathfrak t_k\le1.
\]
The new coarse bound PRA8 permits the restricted conditional estimate
\[
 \mathscr U_k(\mathsf D_R)
 :=\frac{\omega_k}{\varpi_k}E_{\alpha_k}[\mathfrak t_k\mathsf D_R]
 \le M_k^{-1}\bar d_{C,k}\le M_k^{-1}.
 \tag{PRA10}
\]
Here \(\mathsf D_R\) stayed inside the integral until bounded by the actual coarse \(M_k^{-1}\). This does not replace \(E_{\alpha_k}\mathsf D_R\) by the global \(\lambda_M^{-1}\), does not normalize by a global hit probability, and does not remove the remaining denominator \(\varpi_k\).

Equivalently, first use PRA8 in the original nonnegative integral, and then apply RAD9 to the coarse score \(a_kw_R(z_k)/M_k\). At finite analytic horizon \(N\), write \(\kappa_{D,R,N}=\mathcal C(1_{\{k<N\}}a_kw_R(z_k)\mathsf D_R)\). This gives
\[
 \begin{split}
 \kappa_{D,R,N}
 &\le\mathcal C\!\left(1_{\{k<N\}}\frac{a_kw_R(z_k)}{M_k}\right)\\
 &=E_{P_R}\sum_{k<\nu\wedge N}
       h_k^+m_k\bar d_{C,k}\frac{a_kw_R(z_k)}{M_k}\\
 &\le E_{P_R}\sum_{k<\nu\wedge N}
       h_k^+a_k\frac{w_R(z_k)}{M_k}
 \le E_{P_R}\left[\xi\sum_{k<\nu\wedge N}
                          \frac{w_R(z_k)}{M_k}\right].
 \end{split}
 \tag{PRA11}
\]
For an unbounded coarse score, start with its finite truncation and use RAD9's nonnegative extension. All resulting sums/integrals are nonnegative. The two \(m_k\) factors are present before projection: the original density supplies one through \(a_k\), and its extra allocation supplies the other. In the middle expression they appear through \(m_ka_k\); only then is \(m_k\bar d_{C,k}\le1\) used. No extra heavy probability, second-answer factor or loss is introduced. Individual coarse fields need not constitute a filtration; RAD9 applies separately at each actual history.

**Proof, deterministic clock step.** Each physical edge is queried at most once, so degree six bounds the number of queries from any vertex. For a finite prefix, list the distinct new origins outside \(V_\circ\) in order of first appearance, with weights \(v_1,\ldots,v_n>0\), and set \(s_0=M_\circ\), \(s_i=M_\circ+\sum_{j=1}^iv_j\). Queries from initial-root sites contribute at most \(\Delta\sum_{z\in V_\circ}w_R(z)/M_\circ=\Delta\). Every query from the \(i\)-th new site has denominator at least \(s_i\), since the current selected origin is included. Hence
\[
 \sum_{k<\nu\wedge N}\frac{w_R(z_k)}{M_k}
 \le\Delta\left(1+\sum_{i=1}^n\frac{v_i}{s_i}\right).
 \tag{PRA12}
\]
For each increment,
\[
 \frac{v_i}{s_i}\le\int_{s_{i-1}}^{s_i}\frac{du}{u},\qquad
 \sum_{i=1}^n\frac{v_i}{s_i}\le\log\frac{s_n}{M_\circ}
 \le\log\frac{A_R}{M_\circ}.
 \tag{PRA13}
\]
The last step uses the same-sample root containment. An empty new-site list has sum zero and \(s_n=M_\circ\). With no query at all the left side is zero. Repeated roots and repeated origins never produce an extra increment. \(M_\circ>0\) ensures that every logarithm and integral is well defined; \(A_R/M_\circ\ge1\). Forced no-loss queries may enter this upper clock, with multiplicity still at most six.

Combining PRA11–13 gives the proposition at every finite \(N\). Increase \(N\) and use nonnegative monotone convergence. The actual cap \(\Lambda\), original \(\nu\), masks and current laws remain fixed. There is no unweighted finite-cluster or finite-mean-lifetime assumption, and no infinite-cap process is constructed. Even if infinitely many distinct origins were possible, their weighted clock is bounded by the finite pointwise logarithm in PRA13. On \(\xi=0\), all losses and costs vanish. \(\square\)

## 4. The logarithmic expectation needs only the existing first root moment

**Proposition 2.** On exactly the existing family \(E_{5/4}\), define
\[
 \mathfrak H_R:=\Delta\left\{
 3(1+\log\lambda_{B,R})+
 C_\xi^{3/5}\left[\frac52\,2^{2/5}
                       +\frac5e\,\vartheta_0^{-4/5}\right]
 \right\}.
 \tag{PRA14}
\]
Then, uniformly over the already admitted finite-cap constructions,
\[
 \boxed{\qquad \kappa_{D,R}\le\mathfrak H_R
                  =O(1+\log\lambda_{B,R}).\qquad}
 \tag{PRA15}
\]
No higher root moment than \(EA_R\le2\lambda_B\) is required for this step. The \(5/3\) initial moment is the existing one in IFM, not an arbitrary conditional-history moment.

**Proof.** Since \(M_\circ\ge w_R(a)\), and \(\lambda_B\ge1\),
\[
 1+\log(A_R/M_\circ)
 \le1+\log\lambda_B+\log(1+A_R/\lambda_B)
                   +\frac{|a|^2}{2R^2}.
 \tag{PRA16}
\]
This bound uses the original generating mark \(a\); it does not require the first actual query to occur at \(a\). For \(x\ge0\), \(\log(1+x)\le(5/2)x^{2/5}\), by integrating \((1+x)^{-1}\le x^{-3/5}\) on \((0,\infty)\). Hölder with \(5/3,5/2\), in the same original law, gives
\[
 E_P[\xi\log(1+A_R/\lambda_B)]
 \le\frac52(E_P\xi^{5/3})^{3/5}(E_PA_R/\lambda_B)^{2/5}
 \le\frac52\,2^{2/5}C_\xi^{3/5}.
 \tag{PRA17}
\]
This is a joint estimate; no product of \(E\xi\) and a root-log mean is substituted.

To control the other term, the mass-one target and record kernels leave the exact generating marginal
\[
 P_R(a=z)=\frac{w_R(z)F_R(z)}{V_R}
          \le\frac{w_R(z)}{\vartheta_0W_R}.
 \tag{PRA18}
\]
For \(t\ge0\), the elementary maximum of \(t^5e^{-t^2/4}\) is \((10/e)^{5/2}\), attained at \(t=\sqrt{10}\). Thus \(t^5e^{-t^2/2}\le(10/e)^{5/2}e^{-t^2/4}\). Moreover AFN2 at the real scale \(s=\sqrt2R\ge1\) gives \(W_{\sqrt2R}/W_R\le\vartheta_0^{-1}\). Therefore, for every real \(R\ge1\),
\[
 \begin{split}
 E_P\left(\frac{|a|^2}{2R^2}\right)^{5/2}
 &\le\frac{2^{-5/2}}{\vartheta_0W_R}
       \sum_z w_R(z)(|z|/R)^5\\
 &\le(5/e)^{5/2}\frac{W_{\sqrt2R}}{\vartheta_0W_R}
 \le(5/e)^{5/2}\vartheta_0^{-2}.
 \end{split}
 \tag{PRA19}
\]
This is an original generating-mark moment, not a moment in the attachment-selected or hit-conditioned law. Applying Hölder only after returning to the joint \(P_R\) integral yields
\[
 E_P\left[\xi\frac{|a|^2}{2R^2}\right]
 \le\frac5e\,\vartheta_0^{-4/5}C_\xi^{3/5}.
 \tag{PRA20}
\]
Finally multiply PRA16 by \(\xi\), use \(E\xi\le3\), PRA17 and PRA20, and insert the result into PRA9. This proves PRA14–15, including finiteness. All Gaussian scale comparisons came from AFN's all-real contract; no new fixed-root/subcritical source schedule or pure-power assumption was introduced. \(\square\)

## 5. The genuine second allocation inside an IFM gate

For any deterministic finite \(B>0\), keep the original completed event and original squared-allocation integral
\[
 E_{B,R}=\{\mathsf D_R^{-1}\le B\},\qquad
 \kappa_{\le B,R}:=\mathcal C(a_kw_R(z_k)1_{E_{B,R}}).
 \tag{PRA21}
\]
There is no conditioning and renormalization. This score may be unbounded because of \(a_k\); it is still the explicit actual cost in PRA6. Since \(1_{E_{B,R}}\le B\mathsf D_R\), positivity gives
\[
 \boxed{\qquad \kappa_{\le B,R}\le B\kappa_{D,R}
                         \le B\mathfrak H_R.\qquad}
 \tag{PRA22}
\]
In particular, on \(E_{5/4}\),
\[
 \frac{B_R(1+\log\lambda_{B,R})}{\lambda_{B,R}}\longrightarrow0
 \quad\Longrightarrow\quad
 \kappa_{\le B_R,R}=o(\lambda_{B,R}).
 \tag{PRA23}
\]
The full original allocation is retained at every included index; no \(a_k\) truncation or finite query-index window is imposed in the final statement. Each underlying construction still has its same fixed admitted finite cap. Any further permitted completed restriction can only decrease these nonnegative costs.

IFM20–22 already give, on the same family and same actual experiment,
\[
 \mathcal C(w_R(z_k)1_{E_{B_R,R}})
 \le\min\{3,\,6C_\xi^{3/5}B_R^{7/5}\lambda_{M,R}^{-2/5}\}
 \longrightarrow0
 \quad\text{if }B_R=o(\lambda_{M,R}^{2/7}).
 \tag{PRA24}
\]
Because \(\lambda_M\le\lambda_B\to\infty\), this last sufficient condition also implies PRA23. Thus every one of these IFM gates now has both its previously paid actual first fee and the new \(o(\lambda_B)\) squared-allocation budget. The first-fee bounds remain IFM20–23 rather than new claims here, and it makes no assertion that such a gate carries a positive proportion of either full cost.

For example, when \(B_R=\lambda_{M,R}^{1/4}\), the simultaneous bounds are
\[
 \mathcal C(w_R(z_k)1_{E_{B_R,R}})
 \le6C_\xi^{3/5}\lambda_{M,R}^{-1/20},\qquad
 \frac{\kappa_{\le B_R,R}}{\lambda_{B,R}}
 =O\!\left(\lambda_{B,R}^{-3/4}(1+\log\lambda_{B,R})\right)
 \longrightarrow0.
 \tag{PRA25}
\]
The first estimate is IFM23 and retains its attribution. The second follows from PRA22 and \(\lambda_M\le\lambda_B\). These are absolute original costs, not statements under a normalized gate-selected probability. The larger gate range in PRA23 is only a second-cost statement; the first-cost vanishing range is still PRA24.

## 6. The inverse complement and original problem remain unpaid

Define \(j_w=\sum_{k<\nu}h_k^+a_k\mathfrak t_kw_R(z_k)\). The same original nonnegative splits remain
\[
 \mathcal C(w)=E_P[j_w1_{E_{B,R}}]+E_P[j_w1_{\{\mathsf D_R^{-1}>B\}}],
 \qquad
 \kappa_w=\kappa_{\le B,R}
       +\mathcal C(a_kw_R(z_k)1_{\{\mathsf D_R^{-1}>B\}}).
 \tag{PRA26}
\]
The new estimate pays neither complementary term. On the complement \(\mathsf D_R<B^{-1}\); multiplying a cost by \(\mathsf D_R\) discounts that sector. Reversing this inequality would be precisely the invalid recovery step. The old deterministic \(\mathsf D_R\ge(2W_R)^{-1}\) would recover at cost \(2W_R\), leaving a growing bound and providing no new whole-\(\kappa\) improvement.

For clarity, the actual second-cost complement still has the existing original-heavy disintegration
\[
 \begin{split}
 \kappa_{>B,R}
 &=E_P\sum_{k<\nu}L_k1_{\mathscr I_+}p_{\eta_k}q_{{\rm op},k}
      m_k^2\rho_k\omega_k\theta_{k,>B}w_R(z_k),\\
 \theta_{k,>B}
 &=\frac{E_P[\mathfrak t_k1_{\{\mathsf D_R^{-1}>B\}}
              \mid\mathcal F_k^T,\mathrm{heavy}]}{\varpi_k},
 \qquad 0\le\theta_{k,>B}\le1 .
 \end{split}
 \tag{PRA27}
\]
This is AFN20/IFM26 with a completed restriction, not a new small estimate. It includes the actual second-answer/count mixture and the actual post-heavy unread first source. The indicator of small completed \(\mathsf D_R\) stays inside that posterior. PRA10 bounds its \(\mathsf D_R\)-weighted version by a history mass; it does not give decay for the unweighted posterior divided by \(\varpi_k\). The actual hit support is retained throughout, and no global hit probability is inserted in place of \(\theta_{k,>B}\).

No arbitrary rare-history moment, raw CCL occupation bound, whole-space unweighted clock or query-origin escape estimate follows. The original Gaussian clock and history mass do not lower-bound Gaussian weights at distant origins. The old ordinary/excess/connected comparison is not applied to either unbounded squared-allocation score here. Any later application to a final bounded first-fee score must retain its original ordinary correction and source/domain conditions.

The new content is the compatible **history-mass lower bound, original coarse projection, and harmonic query budget** in PRA7–15, together with the actual gate second cost PRA21–25. The harmonic integral, Hölder and positivity are general tools and are not separately claimed discoveries. The previously explored JH/EL natural-clock, posterior-hit and entropy obstacles remain in their old scope; this manuscript neither rebrands those identities nor assumes the missing inverse-factor uniform integrability. It proves no unrestricted \(\mathcal C(w)\to0\), no unrestricted \(\kappa_w=o(\lambda_B)\), no positive native response, no fixed pure-power normalization, and no unique full-mesh non-Gaussian conformal field. **Original problem OPEN.**

## 7. Actual formation, exact sources and status

This independent exploration began by personally rereading IFM and AFN complete main bodies at 13:00:24 UTC, their full matching reviews at 13:01:23 UTC, and RADM main/review at 13:04:04 and 13:05:58 UTC on 2026-10-12. The IFM-review batch display omitted a middle fragment; LF44–90 was separately fully redisplayed at 13:01:39, restoring the complete 143-LF reading. JH 147 LF and EL 168 LF were also completely reread as old zero-vote failed-route boundaries, not as independent theorem premises. Source bytes, precise display clocks and the limited metadata-only source-freeze/receipt parsing are recorded in the companion ledger.

Root received the new harmonic/coarse calculation only after it had been formed by this author, then requested a complete candidate and listed scope checks. That reception is not a blind-contact history or a proof contribution. No proof was sent by this author to frontier, activation or any designated prospective reviewer, and no reviewer was selected by this author. Root's earlier receipt is disclosed; no wider-thread zero-exposure claim is made. Root's separate IFM summary correction about analytic \(N\) versus the actual finite cap was reported during source rereading; it neither changes IFM's frozen proof nor forms a step of this candidate. The earlier erroneous summary confirmation is preserved as this author's separate administrative history.

The six direct source copies are byte-identical to their actual original author/reviewer freezes. AFN's exact published 2938750 source paths were also rebound using the existing full GitHub connector receipts, with strict decoding after ASCII transport-whitespace removal. No new remote GET, moving-main certification or inherited ancestor reading is claimed; IFM and RADM are bound here to their exact local author/review freezes, not assigned AFN's earlier commit. Source authors and units retain equal standing and their original contributions.

All mathematics was derived by hand. Only self-written text, JSON, path, transport and byte/hash metadata operations through `uv run --no-project python` were used. There was no mathematical program, CAS, enumeration, simulation, proof checker, received-helper code-body reading/execution/import, Git CLI, remote write, other-unit edit or old-frozen edit. All new writes are in this candidate's new directory. **New independent candidate votes: 0; new ancestor votes: 0.** A separate full nonauthor review, actual author reception and any publication are pending and are not pre-recorded.

[AFN]: sources/AFN-main.md
[AFN-R]: sources/AFN-review.md
[IFM]: sources/IFM-main.md
[IFM-R]: sources/IFM-review.md
[RAD]: sources/RADM-main.md
[RAD-R]: sources/RADM-review.md
