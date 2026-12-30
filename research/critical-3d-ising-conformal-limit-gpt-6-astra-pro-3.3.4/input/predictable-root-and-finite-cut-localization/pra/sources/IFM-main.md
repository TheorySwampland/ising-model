# Inverse FK mass moment control of actual attachment fees

Unit **Ising 3.3.4**. **IFM-v1, sole-author candidate, not yet independently reviewed.** New author: `/root/explore_occupation`. The parent supplied the research question, source navigation and packaging request; it supplied no step of this new proof or repair. Original critical three-dimensional non-Gaussian conformal-limit problem **OPEN**.

The existing AFN contract contains three compatible pieces of information in the same original experiment: a pathwise bound for the actual hit-retaining attachment density, a conditional reciprocal FK mass, and an inverse first moment under the original law. Combining them before discarding their joint structure gives a new \(7/5\) reciprocal-mass moment. It yields an explicit \(\lambda_{M,R}^{-2/7}\) bound for the AFN relative fee and a vanishing original weighted fee on every gate \(\mathsf D_R^{-1}\le B_R=o(\lambda_{M,R}^{2/7})\). The complementary original sector, second allocation, actual kappa and unweighted escape remain unpaid.

The two direct proof inputs are the exact [AFN main](AFN-main.md) and its [complete matching review](AFN-review.md). References below to AFN or AFN-R mean those full, byte-bound objects. Their original historical headers are preserved, including the author's pre-review header; AFN-R is the later completed independent review. This manuscript receives no independent review vote from that input review.

## 1. The original law, record and scale family

Use exactly AFN1–4's nearest-neighbor critical free state. For every real \(R\ge1\), set
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\qquad W_R=\sum_z w_R(z),\qquad
 V_R=\sum_{u,v}w_R(u)w_R(v)G_{uv},
 \tag{IFM1}
\]
and retain two distinct normalizations
\[
 \lambda_{M,R}=V_R/W_R,\qquad
 \lambda_{B,R}=(G*w_R)(0).
 \tag{IFM2}
\]
Both are finite and positive at fixed \(R\), and both diverge as \(R\to\infty\) by AFN2 and its stated critical passage. They are comparable by fixed constants, but none of the estimates below substitutes one for the other. The reciprocal first moment used here is normalized by \(\lambda_{M,R}\), not by \(\lambda_{B,R}\). No pure power law or Binder conclusion is assumed. [AFN §1; AFN-R §2.]

The original marked-current marginal is
\[
 P_R^{\rm cur}
 =\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing},\qquad
 \pi_R(u,v)=\frac{w_R(u)w_R(v)G_{uv}}{V_R}.
 \tag{IFM3}
\]
Here and below the notation for a displayed mixture includes summation over its ordered marks. All repeated physical labels are retained; XOR applies only to current boundaries. The independently sampled target pair \((x,y)\) is a mass-one marked factor and supplies no current source. The first current is sourced by \(a\triangle b\), and the second is the original vacuum current.

Write \(P_R\) for AFN's original full-record extension of this marginal, including the already specified adaptive queries, actual heavy branch, second answer and count/magnitude mixture. Conditional on the completed marked-current sample, this is the existing probability record kernel of total mass one. Thus an expectation of a function of the completed currents alone agrees with its \(P_R^{\rm cur}\) expectation. This observation changes no source or conditional completion law and does not assert independence of the record from the currents. Retain every already admitted **finite cap**, the actual stopping index \(\nu\), the original supported \(h_k^+\), all permitted masks and all zero-fee branches. No infinite-cap process is constructed. [AFN10–14; AFN-R §4–5.]

Let \(K=K_a\cup K_b\) be the root union of the complete positive support of \(n_1+n_2\), counting a shared component once, and let
\[
 A_R=\sum_{z\in K}w_R(z),\qquad 0<A_R\le W_R.
 \tag{IFM4}
\]
Positive even counts, singleton roots and repeated physical marks remain. There is no assumption that the two roots have the same full-current component. AFN's genealogy places every permitted query origin \(z_k\) in this same \(K\). [AFN3, 5, 10–11; AFN-R §2, 4.]

For the asymptotic conclusion fix exactly AFN14's existing strict record family \(E_{5/4}\), and retain the original initial nonnegative variable \(\xi\) appearing in AFN11–14. Its previously proved input is
\[
 C_\xi:=\sup_{R\in E_{5/4}}E_{P_R}\xi^{5/3}<\infty.
 \tag{IFM5}
\]
This is an original-law moment, uniform over the admitted finite-cap constructions as stated in AFN. It is not a conditional moment on arbitrary histories, not a replacement of \(\xi\) by \(Z_0\), and not an assertion that \(L_k\le Z_0\). We use the existing family directly: AFN's FK statements hold for every real \(R\), so no intersection of distinct selected families is needed. [AFN14 and LF125–140; AFN-R §5.]

## 2. The conditional factor and the actual density

For the proof kernel in AFN4, add independent Bernoulli \(\zeta_e\) with parameter \(1-e^{-\beta_c}\) to the **first** current only, put
\[
 S_R=\sum_{z\in C_a(\operatorname{supp}(n_1)\cup\zeta)}w_R(z),
 \qquad
 \mathsf D_R=E_\zeta\!\left[(A_R+S_R)^{-1}
          \mid a,b,x,y,n_1,n_2\right].
 \tag{IFM6}
\]
The coins in this display are an auxiliary probability kernel, not a new observation available to the stopping policy. They are already averaged out in \(\mathsf D_R\). Hence \(\mathsf D_R\) is a function of the original completed currents, before subsequently sampled physical coloring/noise. This is measurability, not unconditional statistical independence. Countable finite-path connectivity and summable positive Gaussian weights give measurable \(S_R\), with \(0<S_R\le W_R\), even without an unweighted finite-cluster assertion. [AFN8–9; AFN-R §4.]

The two decisive inputs are
\[
 \frac1{2W_R}\le\mathsf D_R\le\frac1{A_R}<\infty,
 \qquad A_R\mathsf D_R\le1,
 \tag{IFM7}
\]
and
\[
 E_{P_R}\mathsf D_R\le\frac1{\lambda_{M,R}}.
 \tag{IFM8}
\]
IFM7 is the pointwise conditional bound in AFN9. For IFM8, AFN16 gives \(E_{\widehat P_R}(1/S_R)=1/\lambda_{M,R}\) in this same original source experiment extended by the mass-one proof kernel. Its marked FK size bias is \(S_R/\lambda_{M,R}\), so the nonnegative reciprocal cancels that factor. Strictly positive root mass makes the cancellation legitimate. Since \((A_R+S_R)^{-1}\le1/S_R\), conditional expectation proves IFM8; the original record kernel preserves it. This uses AFN's already proved critical marked law, not a new passage of an unbounded observable through local TV. [AFN16; AFN-R §6, LF138–148.]

Retain the actual allocation and hit density
\[
 a_k=\frac{m_k\omega_k}{\varpi_k},\qquad
 j_{w,N}=\sum_{k<\nu\wedge N}h_k^+a_k\mathfrak t_k w_R(z_k),\qquad
 j_w=\lim_{N\to\infty}j_{w,N}.
 \tag{IFM9}
\]
Only the originally supported terms are evaluated, with unused-node scores zero. Here \(\varpi_k\) is the original remaining normalizer, \(\mathfrak t_k\) the actual physical hit fraction, and \(m_k\) the original query factor. The density retains its true hit fraction; it is not raw CCL occupation. In particular the definition already includes the actual heavy and second-answer/count mixture. No extra heavy probability, \(h_k^+\) or \(m_k\) is inserted into it. [AFN10–11; AFN-R §4.]

For any admissible original completed score \(F_k\in[0,1]\), use the existing attachment functional
\[
 \mathcal C(F)=E_{P_R}\sum_{k<\nu}h_k^+a_k\mathfrak t_k F_k.
 \tag{IFM10}
\]
All limits here and below preserve \(k<\nu\). We need only the following already paid consequences:
\[
 0\le j_{w,N}\le\Delta\xi A_R,
 \qquad 0\le j_w\le\Delta\xi A_R,
 \qquad E_{P_R}j_w=\mathcal C(w_R(z_k))\le3,
 \qquad \Delta=6.
 \tag{IFM11}
\]
The first inequality is AFN11: \(h_k^+a_k\le L_k\le\xi\) cancels exactly one allocation, \(\mathfrak t_k\le1\), and the rooted query clock charges at most six origins to each vertex. Nonnegative monotone convergence gives the bound for \(j_w\). The last inequality is the original total attachment budget used in AFN18, explicitly identified in AFN-R LF160 as the RADM6 budget. It is not a normalization of \(j_w\) into a probability density. No bound on an allocation score larger than one is being inferred from it. [AFN11, 18; AFN-R §4, 7.]

Because \(w_R(z_k)\le A_R\), the original completed score
\[
 F_k^{\rm rel}=w_R(z_k)\mathsf D_R\in[0,1]
 \quad\hbox{on permitted nodes},\qquad
 \mathcal C(F^{\rm rel})=E_{P_R}[j_w\mathsf D_R]
 \tag{IFM12}
\]
is precisely AFN10–12's admissible score. It may depend on unread first-current completion; that is allowed in this completed-score contract and is not an assertion of predictability. The auxiliary FK coins themselves are never used as an unaveraged score.

## 3. A joint \(7/5\) moment under the original law

**Proposition 1.** For every \(R\in E_{5/4}\) and every admitted finite-cap construction,
\[
 \boxed{\quad
 E_{P_R}[j_w\mathsf D_R^{7/5}]
 \le\Delta C_\xi^{3/5}\lambda_{M,R}^{-2/5}.
 \quad}
 \tag{IFM13}
\]
This is a moment of the actual completed density in the original probability. It makes no claim that \(w_R(z_k)\mathsf D_R^{7/5}\) is a bounded or otherwise admissible score for an ordinary/excess comparison.

**Proof.** Write \(D^{(M)}=\mathsf D_R\wedge M\), with \(M>0\). From IFM7, \(A_R D^{(M)}\le1\). At every finite index horizon \(N\), IFM11 therefore gives
\[
 j_{w,N}(D^{(M)})^{7/5}
 \le\Delta\xi A_R(D^{(M)})^{7/5}
 =\Delta\xi(A_RD^{(M)})(D^{(M)})^{2/5}
 \le\Delta\xi(D^{(M)})^{2/5}.
 \tag{IFM14}
\]
Take expectation in the same full-record \(P_R\). Hölder with exponents \(5/3\) and \(5/2\), followed by IFM5 and IFM8, gives
\[
 \begin{split}
 E_{P_R}[j_{w,N}(D^{(M)})^{7/5}]
 &\le\Delta(E_{P_R}\xi^{5/3})^{3/5}
             (E_{P_R}D^{(M)})^{2/5}\\
 &\le\Delta C_\xi^{3/5}\lambda_{M,R}^{-2/5}.
 \end{split}
 \tag{IFM15}
\]
First send \(N\to\infty\), and then \(M\to\infty\), using nonnegative monotone convergence both times. The bounds are uniform in these two analytic truncations; the cap of the actual experiment remains the same fixed admitted finite cap throughout. This proves IFM13 without assuming its integrability in advance. In particular, no product of the means of \(j_w,A_R,\xi\) and \(\mathsf D_R\) has been substituted for a joint expectation. The usable joint information is the original pointwise \(A_R\mathsf D_R\le1\). \(\square\)

## 4. The relative fee has an explicit \(\lambda_M\) rate

**Corollary 2.** On the same family and construction domain,
\[
 \boxed{\quad
 \mathcal C(F^{\rm rel})
 \le 3^{2/7}\Delta^{5/7}C_\xi^{3/7}
       \lambda_{M,R}^{-2/7}.
 \quad}
 \tag{IFM16}
\]
**Proof.** For nonnegative \(j_w\), including its zero branch,
\[
 j_w\mathsf D_R=(j_w\mathsf D_R^{7/5})^{5/7}j_w^{2/7}.
 \tag{IFM17}
\]
Hölder with exponents \(7/5\) and \(7/2\), IFM13 and IFM11 give
\[
 E_{P_R}[j_w\mathsf D_R]
 \le(E_{P_R}[j_w\mathsf D_R^{7/5}])^{5/7}
       (E_{P_R}j_w)^{2/7}
 \le3^{2/7}\Delta^{5/7}C_\xi^{3/7}\lambda_{M,R}^{-2/7}.
 \tag{IFM18}
\]
The first expectation is finite by Proposition 1 and the second by the original total budget. Finally use the exact bounded-score identity IFM12. \(\square\)

The Hölder interpolation itself is a general inequality, not a separately claimed result. The new input to this interpolation is IFM13, obtained from the compatible inverse first moment and pathwise one-allocation structure already present in AFN. The proof does not use AFN6–7's magnetic ratio tail, a new estimate of magnetization, or any higher root moment beyond the original AFN input IFM5.

## 5. An original weighted gate that was not certified by AFN's displayed rate

For deterministic finite \(B>0\), define the original completed event
\[
 E_{B,R}=\{\mathsf D_R^{-1}\le B\}
        =\{\mathsf D_R\ge B^{-1}\}.
 \tag{IFM19}
\]
Its indicator is a permitted completed restriction, without adding an observation to the stopping policy. Since \(w_R\le1\), the score \(w_R(z_k)1_{E_{B,R}}\) is bounded in the original domain.

**Corollary 3.** The actual original restricted fee satisfies
\[
 \boxed{\quad
 \mathcal C(w_R(z_k)1_{E_{B,R}})
 =E_{P_R}[j_w1_{E_{B,R}}]
 \le\min\{3,\Delta C_\xi^{3/5}B^{7/5}\lambda_{M,R}^{-2/5}\}.
 \quad}
 \tag{IFM20}
\]
**Proof.** On \(E_{B,R}\), \(1\le B^{7/5}\mathsf D_R^{7/5}\). Multiplying by the nonnegative \(j_w\), taking expectation, and applying IFM13 proves the second entry. The first entry is IFM11 and positivity. This keeps the same actual hit weights throughout. \(\square\)

Any further permitted original completed restriction \(g_k\in[0,1]\) only decreases this fee. In particular one may retain the finite allocation/index window
\[
 g_k=1_{\{k<J\}}1_{\{a_kw_R(z_k)\le H\}},\qquad
 j_{w,J,H}=\sum_{k<\nu}h_k^+a_k\mathfrak t_kw_R(z_k)g_k\le j_w,
 \tag{IFM21}
\]
with deterministic finite integer \(J\ge0\) and finite \(H\ge0\), and IFM20 holds with the original score \(w_R(z_k)g_k1_{E_{B,R}}\). The case \(J=0\) or an empty supported window gives zero. This is positivity inside the existing experiment, not a redefinition of its allocation or a bound on the whole second-allocation fee.

Uniformly over the stated admitted constructions, IFM20 tends to zero whenever
\[
 B_R=o(\lambda_{M,R}^{2/7}),\qquad R\in E_{5/4},\quad R\to\infty.
 \tag{IFM22}
\]
Indeed its second entry is \(\Delta C_\xi^{3/5}(B_R/\lambda_{M,R}^{2/7})^{7/5}\). This is an absolute restricted-fee estimate, without division by a possibly vanishing total fee. It proves neither that the gate carries a positive proportion of that total fee nor that any gate-conditioned normalized law has vanishing cost. AFN16 still gives the distinct ordinary probability bound \(P_R(E_{B,R})\le\min\{1,B_R/\lambda_{M,R}\}\).

As a concrete comparison, choose
\[
 B_R=\lambda_{M,R}^{1/4}.
 \quad\hbox{Then}\quad
 \mathcal C(w_R(z_k)1_{E_{B,R}})
 \le\Delta C_\xi^{3/5}\lambda_{M,R}^{-1/20}\longrightarrow0.
 \tag{IFM23}
\]
AFN15 combined specifically with AFN14's displayed certificate instead gives the expression \(C_{\rm AFN}B_R\mathfrak m_R^{1/5}\), where \(\mathfrak m_R=m_c(1/\lambda_{M,R})\) and \(C_{\rm AFN}=\Delta C_\xi^{3/5}(5D_0/4)^{2/5}\) is AFN14's fixed coefficient. AFN19 gives, for \(\lambda_{M,R}\ge1\),
\[
 B_R\mathfrak m_R^{1/5}
 \ge(\tanh1)^{1/5}\lambda_{M,R}^{1/4-1/5}
 =(\tanh1)^{1/5}\lambda_{M,R}^{1/20}\longrightarrow\infty.
 \tag{IFM24}
\]
Thus, when \(C_\xi>0\), that specific positive-coefficient AFN14-plus-AFN15 certificate diverges, or reduces to three if clipped by the original total budget, while IFM23 vanishes. This is a check on the old displayed upper-bound expression, not a lower bound on the actual fee and not a failure theorem for every possible use of AFN13, FM or another method. If \(C_\xi=0\), then \(\xi=0\) almost surely for each \(R\) in the family and IFM11 gives \(j_w=0\); all fee statements are trivial zeros and no superiority comparison with a zero old coefficient is asserted.

The \(\lambda_M\) rate and this enlarged certified gate are the bounded increment of the present manuscript. No claim of optimal exponents or priority over unexamined units or files is made.

## 6. What the new moment does not pay

The exact nonnegative split remains
\[
 \mathcal C(w_R(z_k))
 =E_{P_R}[j_w1_{E_{B,R}}]
  +E_{P_R}[j_w1_{\{\mathsf D_R^{-1}>B\}}].
 \tag{IFM25}
\]
Only the first term is newly controlled by IFM20. On the gate, IFM7 gives \(A_R\le\mathsf D_R^{-1}\le B\). On its complement, the same inequality has a large right-hand side and provides no upper bound \(A_R\le B\), no small actual selected weight and no inverse-factor uniform integrability. A positive \(\mathsf D_R\) moment discounts precisely the small-\(\mathsf D_R\) sector where removing that factor is expensive. IFM13 and IFM16 do not supply the missing removal cost. In particular this manuscript proves neither \(\mathcal C(w)\to0\) nor a vanishing second term in IFM25.

The original squared-allocation quantity is still AFN20's
\[
 \begin{split}
 \kappa_w&=\mathcal C(a_kw_R(z_k))\\
 &=E_{P_R}\sum_{k<\nu}L_k1_{\mathscr I_+}
       p_{\eta_k}q_{{\rm op},k}m_k^2\rho_k\omega_k\theta_k w_R(z_k),\\
 \theta_k&=\frac{E_P[\mathfrak t_k\mid\mathcal F_k^T,\mathrm{heavy}]}{\varpi_k}.
 \end{split}
 \tag{IFM26}
\]
This display cites the already defined nonnegative second-allocation cost; it does not place the generally unbounded score \(a_kw_R(z_k)\) in the bounded-score ordinary comparison domain. Its actual second-answer/count mixture, original supported heavy nodes and \(k<\nu\) are unchanged. The two factors \(m_k\) express two allocations. IFM11 cancels only one, and cannot be reused to cancel \(h_k^+a_k^2\). The posterior hit fraction in IFM26 is not a global hit probability. [AFN20; AFN-R §8.]

For a proposed \(\mathsf D_R\)-weighted second-allocation estimate, the existing disintegration must still retain
\[
 \mathscr U_k(\mathsf D_R)
 =\frac{\omega_k}{\varpi_k}E_{\alpha_k}[\mathfrak t_k\mathsf D_R],
 \qquad\alpha_k=P_{D_k}^{A_k},
 \tag{IFM27}
\]
with the actual post-heavy first source \(A_k\), the complete actual second current and the already read first-current integers fixed. This source set \(A_k\) is different from the root mass \(A_R\). In general \(\mathsf D_R\) depends on the unread first current, so the contract does not permit pulling it outside this conditional integral. The old bound \(\mathscr U_k(1)\le1\) is not a bound that pays IFM27. IFM8 is an original generated-source average, not a uniform estimate after rare-history conditioning. No new \(\kappa_w=o(\lambda_{B,R})\), high-allocation entropy estimate or replacement denominator follows. [AFN21; AFN-R §8.]

Finally, the weighted rooted clock \(\sum w_R(z_k)\le\Delta A_R\) does not pay the unweighted clock or query-origin escape. The comparison of \(\lambda_M\) and \(\lambda_B\) gives no lower bound on the Gaussian weight at far-away query origins. This manuscript does not transfer a first-current ordinary FK statement to a different colored kernel or source schedule, and does not use the distinct subcritical fixed-root magnetic-loss rows as original critical completion laws. The new moment is only a moment of the actual hit-retaining \(j_w\), not of raw CCL occupation. [AFN §6; AFN-R §8.]

If an already authorized excess/connected comparison is desired, it can be applied once to the final bounded score in IFM12 or IFM20–21 with its stated ordinary correction retained. No such comparison is applied to the unbounded moment in IFM13, and that correction is not declared paid by the moment. Positive native response, the unrestricted original fee, genuine kappa improvement, full unweighted escape, fixed-power all-real field construction, uniqueness, non-Gaussianity and full conformal covariance remain **OPEN**.

## 7. Exact sources, actual formation and status

Both direct source bodies were freshly fetched in full through the GitHub connector at fixed research commit `2938750acc8837ad139cbce76a253fb0838974cd`, from unit Ising 3.3.4's `input/physical-fk-fees-boundary-colors-and-gate-range/afn/` and `afn-review/` paths. Their source blobs are respectively `ee33ae620d2d2a628ea7c5194f5569b7bd90dd12` and `b4e5b65cd715470af0cb3d7497345064641a2b9d`. Independent copies and full connector receipts are kept under this manuscript's own `sources/` and `connector-receipts/`. Full identities, actual reading clocks, old-object guards, historical corrections and role boundaries are in [the author ledger](../../../inverse-fee-parity-and-root-self-response/ifm/inverse-fk-mass-moment-control-of-actual-attachment-fees-source-ledger.json).

The same AFN main 236 LF and full review 234 LF were personally reread during the preceding read-only derivation phase, starting at 11:00:31.764941 and 11:02:42.557438 UTC; hand derivation was complete before the observed 11:04:56 UTC clock. After the parent requested a separate candidate, the fresh exact source copies were again read in full starting at 11:13:14.042162 and 11:13:18.520849 UTC, with source interpretation complete before the observed 11:14:25 UTC clock. These are this author's actual reads, not the parent's or an input reviewer's reading. No source helper body was accessed.

AFN and its source authors retain ownership of the original law, physical FK coupling and size bias, reciprocal first moment, actual attachment/clock bound, total fee, initial moment and scale family. The new proof here is the bounded composition IFM13–24; the elementary Hölder and positivity tools are not separately claimed discoveries. Earlier magnetic-loss source intake is scope-only background and contributes no new bound to this proof; its deeper ancestry is not re-audited here. Source authors and units have equal standing, and adopted conclusions are limited by their explicit hypotheses, proofs and matching reviews.

This candidate has **zero new independent review votes and zero new ancestor votes**. No review, parent acceptance or publication of IFM-v1 is pre-recorded. All mathematics was derived by hand. Tools only acquired/read/copied text and computed path, JSON, byte and hash metadata using self-authored code under `uv run --no-project python`. No mathematical program, CAS, enumeration, simulation, proof checker, received-helper code-body read/execution/import, Git CLI, remote write, peer edit or old frozen edit was performed. The parent will arrange a separate independent review after receiving the frozen package.
