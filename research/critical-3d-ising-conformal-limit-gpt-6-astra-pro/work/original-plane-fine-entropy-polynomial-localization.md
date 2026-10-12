# A polynomial spatial record cutoff pays its error in the original plane fine-count KL

Ising 3.3.1. Author: /root/peer_audit_a. 2026-10-12 UTC.
This is a new author candidate, pending complete independent noncontributor review.
The author also wrote RL and IC. Their earlier independent reviews concern those adopted inputs and are not votes on this successor. Root assigned the original challenger and received the author's progress description; it supplied no new formula, proof or repair for this text.

**Result.** On the original selected radii, the original dense fine-count KL differs by \(O_L(R^{-1})\) from its numerator restricted to complete components in a deterministic box of radius comparable to \(R^4\). The observation patch multiplier L stays fixed. Combining this with the already paid IC integer cap gives the same conclusion for finitely many complete capped numerator records, still evaluated in the original infinite state against the full unconditioned plane reference. This pays the spatial truncation allowance left qualitative in RL and IC. It supplies no estimate of the source-activity variation inside the retained count bins, and closes no O1–O5 obligation.

The complete-component screen, the every-count reference floor, the mixture identity and the integer-cap estimate are adopted results, explicitly credited below. The bounded new deduction is their quantitative same-reference spatial error and the resulting deterministic polynomial cutoff. It is not a new reflection theorem or a renamed source-change identity.

## 1. The original target and all measures

Use the original critical free nearest-neighbor Ising state on \(\mathbb Z^3\), with its finite positive coupling \(\beta=\beta_c\). The bulk profiles \(u,v\) are fixed, nonzero and nonnegative, with the opposite supports used in HE1–2 and IC1. At a sufficiently large original square-root-contact selected radius R, so that the sampled bulk sources are nonzero, put \(u_R(x)=u(x/R)\), \(v_R(x)=v(x/R)\), and

\[
 C_{uv}=\mathbb E M_{u_R}M_{v_R}>0,\qquad
 a_R=(R+1)/\chi_R,\qquad
 \Pi=\{0\}\times[-LR,LR]^2,\quad p=1_\Pi,\quad
 V_p=\mathbb E M_p^2,\quad K_\Pi=|\Pi|.
 \tag{PS1}
\]

Here and throughout, L is the original fixed integer at least 8. Lattice intersections use the same convention as HE and PVC. Under \(Q_{uv}\), the ordered endpoint pair \((a,b)\) has probability \(u_R(a)v_R(b)G(a,b)/C_{uv}\), followed by independent full currents with boundaries \((\{a,b\},\varnothing)\). The component \(\mathcal C\) is its entire positive-total-current component, including every attached vacuum path and its full zero-count edge boundary. \(Q_p\) is the original ordered \(p,p\) source-pair law with normalizer \(V_p\), including all repeated marks and their sourceless marked-root sector. No graph is deleted to define either law.

Keep the original induced-graph dense condition \(\mathsf D\) of RL1/IC1, the count \(M=|\mathcal C\cap\Pi|\), and

\[
 q_k=Q_p(M=k),\qquad
 \mu_k=Q_{uv}(M=k,\mathsf D),\quad 1\le k\le K_\Pi,\qquad
 m=\sum_k\mu_k\le1 .
 \tag{PS2}
\]

Thus q is an unconditioned probability, while \(\mu\) is an unnormalized positive-contact submeasure. The bulk zero-contact mass is not inserted into q or normalized into \(\mu\). Let \(\mathcal B_R\) be exactly CB's compact bins in \(a_RM\), together with its entire overflow bin, viewed as a partition of this finite count alphabet. The proof below works for every partition, so it does not discard any integer count or overflow tail. For any submeasure \(\alpha\), set

\[
 \mathcal R(\alpha)=
 \sum_{\substack{B\in\mathcal B_R\\\alpha_B>0}}
 \sum_{\substack{k\in B\\\alpha_k>0}}
 \alpha_k\log\frac{\alpha_k/\alpha_B}{q_k/q_B},
 \qquad q_B=\sum_{k\in B}q_k,\quad \alpha_B=\sum_{k\in B}\alpha_k .
 \tag{PS3}
\]

RL5 ensures every \(q_k>0\). Every zero-mass summand means zero. This is the weighted conditional KL of CB17–21, not the KL of a renormalized dense law. Along the stipulated collapse branch, the original remaining sufficient target is \(\mathcal R(\mu)=o(J_R)\), \(J_R=\log(1/\delta_R)\to\infty\), at each fixed L.

For integer N, use IC3's events and submeasures in the same bulk experiment:

\[
 \begin{split}
 F_N&=\{\mathcal C\subset\Lambda_N\},\\
 T_N&=\{n_i(e)\le N:\ i=1,2,\ e\in E(\mathcal C)\},\\
 \mu_N^{\mathrm{sp}}(k)&=Q_{uv}(M=k,\mathsf D,F_N),\\
 \mu_N^{[N]}(k)&=Q_{uv}(M=k,\mathsf D,F_N,T_N).
 \end{split}
 \tag{PS4}
\]

Here \(E(\mathcal C)\) contains all induced internal edges. All edges leaving the complete component still have both counts zero. In particular \(F_N\) does not replace \(\mathcal C\) by its intersection with the box, alter the dense test, or restart either current in a free box.

## 2. Quantitative spatial localization

Let \(C_{\mathrm{scr}}\) be the uniform constant in the first assertion of PVC (35), for the actual opposite-block sourced-plus-vacuum component. Define

\[
 \eta_T=\min\{1,C_{\mathrm{scr}}/T\},\qquad
 c_{\mathrm{ref}}=12\beta+\log_+(2/\beta^2),\qquad
 A_{R,L}=c_{\mathrm{ref}}K_\Pi+\log V_p .
 \tag{PS5}
\]

**Spatial error.** For every such original selected R, integer \(T\ge8\), and integer \(N\ge\lceil RT\rceil\), whenever \(\eta_T\le1/2\),

\[
 \boxed{\quad
 \mathcal R(\mu_N^{\mathrm{sp}})-h(\eta_T)
 \le \mathcal R(\mu)
 \le \mathcal R(\mu_N^{\mathrm{sp}})+A_{R,L}\eta_T ,
 \quad}
 \tag{PS6}
\]

where \(h(t)=-t\log t-(1-t)\log(1-t)\), continuously extended at 0 and 1. The normalizers and the full q in PS6 are those in PS1–3.

In particular, choose the explicit deterministic record scales

\[
 T_R=\left\lceil\max\{8,R^3\}\right\rceil,\qquad
 N_R=\lceil RT_R\rceil\asymp R^4.
 \tag{PS7}
\]

For all sufficiently large selected R, at each fixed L,

\[
 \boxed{\quad
 |\mathcal R(\mu)-\mathcal R(\mu_{N_R}^{\mathrm{sp}})|
 \le C_L/R,\qquad
 |\mathcal R(\mu)-\mathcal R(\mu_{N_R}^{[N_R]})|
 \le C_L/R+C_LR^2e^{-R\log R/4}=O_L(R^{-1}) .
 \quad}
 \tag{PS8}
\]

Only the record box grows at this rate. The observing plane remains \(\Pi_{LR}\), with its original source p, normalizer, rate, q and bins.

## 3. The original full-component tail, with its source weights

The precise adopted spatial input is the first inequality in PVC (35):

\[
 P^{ab,0}(\mathcal C\not\subset\Lambda_{TR})
 \le \eta_T
 \quad
 (a\in A_R^+,\ b\in A_R^-,\ T\in\mathbb N,\ T\ge8).
 \tag{PS9}
\]

Its constant is uniform in the selected R, both endpoints, and T. The smooth bulk profiles have support in those blocks. PVC (32) applies a six-face reflected screen to the complete component; PVC (34) combines the sliding infrared bound, MMS and the selected-scale \(\chi_R\asymp(R+1)^3h_R\) estimate to control each reflected covariance by \(C h_R/T\). The cross-source denominator is bounded below by \(h_R\). Those are the source's proved inputs; neither an all-scale critical exponent nor a Gaussian-moment assumption is introduced here. In particular PS9 is stronger than merely a total-variation comparison of two plane counts.

To display the normalizers before passage, in a genuine finite free outer box H the screen is

\[
 G_H(a,b)P_H^{ab,0}(\mathcal C\not\subset\Lambda_{TR})
 \le 2\sum_{i=1}^3\sum_{\epsilon=\pm1}
 G(a-\theta_{i,\epsilon}b),
 \qquad
 (\theta_{i,\epsilon}b)_i=2\epsilon(TR+1)-b_i .
 \tag{PS10}
\]

This is exactly PVC (32) in its original lattice conventions; the other coordinates of the image are unchanged, and the covariances on the right are in the original infinite state. Multiplication by the actual endpoint weight \(u_R(a)v_R(b)G_H(a,b)/C_{uv,H}\) cancels the single displayed \(G_H(a,b)\) only after solving PS10 for the probability. Summing gives the upper bound
\[
 \frac{2}{C_{uv,H}}\sum_{a,b}u_R(a)v_R(b)
       \sum_{i,\epsilon}G(a-\theta_{i,\epsilon}b)
\]
for the original mixed escape probability. Neither \(C_{uv,H}\) nor a current partition denominator is replaced by \(V_{p,H}\).

First fix R and T and pass H to the prescribed critical state. PVC (33) proves finite-current-coordinate convergence and tightness with the actual source denominators; escape is the finite-cylinder event of first reaching the external boundary. The finite endpoint set and \(C_{uv,H}\to C_{uv}>0\) allow the displayed original endpoint mixture to pass. Equivalently, one can average PS9 directly with its exact limiting weights. This gives

\[
 Q_{uv}(F_N^c)
 \le Q_{uv}(\mathcal C\not\subset\Lambda_{TR})
 =\sum_{a,b}\frac{u_R(a)v_R(b)G(a,b)}{C_{uv}}\,
       P^{ab,0}(\mathcal C\not\subset\Lambda_{TR})
 \le\eta_T
 \tag{PS11}
\]

whenever \(N\ge\lceil RT\rceil\). This average is over the original bulk source law. No selected support law, auxiliary marks, conditional plane source, or fresh outside rule appears. Restricting further to positive contact and \(\mathsf D\) only decreases its mass.

## 4. Pay the same-reference KL allowance

The original reference floor of RL3–6, also retained as IC13, is

\[
 q_k\ge V_p^{-1}e^{-c_{\mathrm{ref}}k},\qquad
 K_\Pi\le V_p\le K_\Pi^2,\qquad
 0\le\log(q_B/q_k)\le A_{R,L}=O_L(R^2).
 \tag{PS12}
\]

It comes from a diagonal marked plane tree, with count two in one current and zero in the other, the complete zero edge boundary, and its exact exterior factor \(Z_{H\setminus S}^2/Z_H^2\). The finite partition bound uses the at most \(6|S|\) edges touching S. At fixed R,L,k this closed record is passed to the original state with its own \(V_{p,H}\). Thin plane records are legitimate here because q is not dense-conditioned. We adopt this old exponential floor, not a new count local limit theorem.

Put \(\nu_N=\mu-\mu_N^{\mathrm{sp}}\) and \(\varepsilon_N=\sum_k\nu_N(k)\). The actual failure mass satisfies \(0\le\varepsilon_N\le\min(m,\eta_T)\) by PS11. It need not satisfy \(\varepsilon_N\le m\eta_T\); this is the absolute spatial tail, unlike IC's conditional cap bound.

The exact mixture identity is RL11–15, with its same original q and every bin retained:

\[
 \mathcal R(\mu)
 =\mathcal R(\mu_N^{\mathrm{sp}})+\mathcal R(\nu_N)-\mathcal I_N,
 \qquad
 0\le\mathcal I_N\le m h(\varepsilon_N/m),\qquad
 0\le\mathcal R(\nu_N)
 \le \sum_{B,k\in B}\nu_N(k)\log(q_B/q_k)
 \le A_{R,L}\varepsilon_N .
 \tag{PS13}
\]

For completeness, \(\mathcal I_N\) is the sum of the successful and failed bin masses times their conditional count KL to the mixed bin law. Expanding the two logarithms proves the identity. Under the normalized mass-m interpretation it is m times the conditional mutual information of the actual success flag and count given the bin. That interpretation proves the entropy upper bound without changing any submeasure in PS13. For \(\mathcal R(\nu_N)\), the remaining term \(\sum_{B,k}\nu_N(k)\log(\nu_N(k)/\nu_N(B))\) is nonpositive. These are the old RL facts, not new assertions of monotonicity under restriction.

The absolute failure mass still suffices to make the mixing cost vanish. For \(0<\varepsilon<m\le1\), the function
\[
 f_\varepsilon(m)=m h(\varepsilon/m)
 =m\log m-(m-\varepsilon)\log(m-\varepsilon)-\varepsilon\log\varepsilon
\]
has derivative \(\log(m/(m-\varepsilon))\ge0\). Continuity at \(m=\varepsilon\), and the zero convention at \(\varepsilon=0\), therefore give
\[
 m h(\varepsilon/m)\le h(\varepsilon).
 \tag{PS14}
\]

When \(m=0\), all three submeasures and entropies are zero. When \(\varepsilon=m>0\), the left side of PS14 is zero and the same conclusion holds. If \(\eta_T\le1/2\), monotonicity of h on \([0,1/2]\) and PS11 give \(\mathcal I_N\le h(\eta_T)\). Inserting this and PS12 into PS13 proves both sides of PS6, without a relative-density bound for the spatial-success event.

For PS7, \(\eta_{T_R}\le C_{\mathrm{scr}}R^{-3}\) eventually, while \(A_{R,L}\le C_LR^2\). Thus \(A_{R,L}\eta_{T_R}\le C_L/R\). The elementary inequality \(h(t)\le t\log(1/t)+t\) gives \(h(\eta_{T_R})=O((\log R)/R^3)\), using monotonicity and the upper bound \(C_{\mathrm{scr}}R^{-3}<1/2\). This proves the first part of PS8. Since \(N_R\ge\max(2,\lceil R\rceil)\) for all sufficiently large R, the second part follows by the already proved, uniformly-in-N IC6 estimate and the triangle inequality. No integer-tail proof or cap prior is replaced.

## 5. What remains inside the polynomial box

The actual component density still has all the original source activities. In a finite free H containing the sources and full collar of a fixed support S,

\[
 Q_{uv,H}(\mathcal C=S)
 =\frac{A_{uv}(S)}{C_{uv,H}}\frac{Z_{H\setminus S}^2}{Z_H^2},
 \qquad
 Q_{p,H}(\mathcal C=S)
 =\frac{A_p(S)}{V_{p,H}}\frac{Z_{H\setminus S}^2}{Z_H^2}.
 \tag{PS15}
\]

This is RL9 and IC11's exact convention. For S inside \(\Lambda_N\), there are finitely many supports, and their internal current sums are convergent. The prescribed fixed-support passage is taken first, with both normalizers; no infinite partition functions are divided. The capped numerator merely replaces \(A_{uv}\) by its actual two-current capped activity. As in IC12, \(A_p(S)>0\) on connected plane-contact supports by the diagonal even-tree contribution; zero bulk activities contribute zero.

Consequently the unresolved term at our explicit cutoff is still exactly

\[
 \begin{split}
 \ell_N^{\mathrm{sp}}(k)
 &=\mathbb E_{Q_p}\left[
     1_{\mathsf D(S)}1_{\{S\subset\Lambda_N\}}
     \frac{V_p}{C_{uv}}\frac{A_{uv}(S)}{A_p(S)}
       \,\middle|\,M=k\right],\\
 \ell_N^{\mathrm{sp}}(B)&=\mu_N^{\mathrm{sp}}(B)/q_B,\\
 \mathcal N_{R,L,N}^{\mathrm{sp}}
 &=\sum_{\substack{B,k\in B\\\mu_N^{\mathrm{sp}}(k)>0}}
       \mu_N^{\mathrm{sp}}(k)
       \log\frac{\ell_N^{\mathrm{sp}}(k)}
                    {\ell_N^{\mathrm{sp}}(B)}
   =\mathcal R(\mu_N^{\mathrm{sp}}).
 \end{split}
 \tag{PS16}
\]

Zero bin masses are omitted as in PS3. These conditional expectations display a density under the unchanged q; they do not define a conditioned replacement reference. The finite set of capped numerator records retains full zero boundaries and actual ordered endpoints, while all exterior factors are those of the original critical state. Thus PS8 is not a replacement of the KL by that of a fresh finite-volume model, nor an algorithm for evaluating the remaining probabilities from a free box of radius \(N_R\).

At each fixed L, PS8 gives, on the stipulated branch \(J_R\to\infty\),
\[
 \mathcal R(\mu)=o(J_R)
 \quad\Longleftrightarrow\quad
 \mathcal N_{R,L,N_R}^{\mathrm{sp}}=o(J_R)
 \quad\Longleftrightarrow\quad
 \mathcal R(\mu_{N_R}^{[N_R]})=o(J_R).
 \tag{PS17}
\]

The deduction is stronger than a relative \(o(J_R)\) truncation error: its absolute error tends to zero at the displayed rate. Neither term in PS17 has been bounded by \(o(J_R)\). In particular PS16 retains the full within-bin variation of \(A_{uv}/A_p\), including the whole overflow bin. That is the precise still unpaid comparison.

All outer-volume limits are taken at fixed R,L,T,N, and, for capped records, fixed cap. Only in that constructed original state are the deterministic choices in PS7 applied and R sent along the original selected sequence at fixed L. L is sent to infinity last. No all-real-radius statement, uniform outer-volume threshold in R, growing observing patch, or exchange of entropy with a growing outer-volume limit is asserted.

## 6. Bounded de-duplication, sources and role record

The accompanying author-source-ledger.json gives all fixed refs, exact source identities and actual reading ranges. The complete adopted PVC spatial supplement (31)–(36), its adjoining original-law context, and its complete corresponding review section were read; the other later supplements in those long files are not claimed fully read in this batch. HE's original source and order-of-limits section was read. C, CB, SM, RG, RL and IC were read in full. CC and PL were read in the exact operative ranges recorded in the ledger for scope comparison.

PVC already paid PS9 for the original augmented component, with uniform T. RL already paid the original count floor and the mixture identity, but RL16 explicitly left the size of its sufficient record box uncontrolled. IC paid the actual bulk integer-cap kernel uniformly in the spatial cutoff, leaving its spatial allowance qualitative in IC18. The new statement is PS6–8 and its explicit-cutoff consequence PS17. This is a bounded dependency comparison, not a global priority claim.

SM's local source movement is restricted to a common support-hit family and does not give PS16. RG's finite closed-record obstruction concerns count-filtered half-record gluing; it is not a lower bound on the original endpoint-averaged entropy. CC concerns the original physical-spin plane conditional covariance and its even monomials, not these sourced-current count bins. PL treats fixed microscopic-range plane-spin polynomial response, with its stated variance and same-mesh M0 contract; it does not identify the global current-connectivity logarithm in PS16 with such an observable. None of these distinct statements is imported as an entropy payment.

The earlier fd30 incremental intake is unchanged background navigation, and its h-dependent outside-law comparisons are not premises here. No unfinished boundary-integration or geometry candidate was read or repaired. Root's task and the author's progress message do not constitute coauthorship or an independent review. No numerical program, current enumeration, simulation, CAS, mathematical checker or received mathematical script was run. Python was used only through uv run --offline for text, source-byte and identity bookkeeping. All new files are confined to this new author scratch directory; canonical unit files, peers, IC's seven objects, the frozen intake, earlier freezes and Forum were not modified.
