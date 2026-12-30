**Publication record, batch123:** The unchanged author manuscript below passed the [complete nonauthor review](../../../../mce/review-preparation/received-mpc/prior-selected/sources/work/review-natural-fk-input-and-original-prefix-kernel.md): zero mandatory corrections and zero unresolved objections. TGT is the sole new author; root is the first complete nonauthor reviewer. The author accepted the actual frozen review without objection.

**Post-freeze source scope:** The [separate B38 intake card](../../../../../natural-fk-original-prefix-kernel/postfreeze-b38-source-scope.md) and the [batch122 terminal-source record](../../../../../complete-proper-q-critical-records/postfreeze-terminal-source-scope.md) retain already paid completion and fresh-spin results. They do not change the frozen proof or expand its specified-input, original-mark scope.

# Natural FK inputs and the original proper NS prefix kernel

Unit **Ising 3.3.3**. NFK-v1. Sole author: **/root/tgt_independent_review**. Status: **author-frozen research obstruction; no independent review yet**. Original fixed-power non-Gaussian conformal-limit problem: **OPEN**.

## 1. Result and exact boundary

The existing current–colored-FK–spin construction is a genuine positive construction. It gives normalized colored-FK outputs and positive densities on the original two-replica spin space. It does not supply a common kernel returning the original proper NS prefix.

This note proves a precise obstruction for its natural fixed-source inputs. For a supported physical tuple \(U=(a,b,a,b)\), the original first current has source \(A=a\triangle b\), whereas proper four-source \(Q\), conditional on the same tuple, has vacuum first source. The standard colored-FK inputs for these two laws are \(\mathcal B_A\) and \(\mathcal B\). There is **no common Markov kernel** from these inputs to their original \(T\)-stopped nominal NS prefix laws for a tuple and a finite prefix explicitly constructed below. This is stronger than saying that the particular Bayes reverse of the known coupling differs: every common kernel for this input pair fails. It also holds for the positive original-spin input densities obtained by the same common component-color projection.

The construction works inside the actual infinite critical cubic model at every fixed full Gaussian width, using one finite plaquette and finitely many original queries. A finite free plaquette gives a separate finite specialization. No current itself is chosen as the latent input.

The theorem is about the proper observation \(T\), stopped before an actual graph-separating answer. It is not a claim of impossibility for every positive spin experiment, every smaller CR observation \(\nu\), or the selected completed submeasure. Section 6 keeps those distinctions and the exact original completion weights. P44, P45, UC, CK and B90 are incorporated at their actual, newly read scopes; none supplies the missing selected-spin identification.

## 2. Original laws and all source factors

Fix the actual zero-field nearest-neighbor critical free Ising state on \(G=\mathbb Z^3\), with retained-edge coupling \(\beta_c\). For the original nonnegative full Gaussian \(w=w_R\) at a fixed real \(R>0\), set
\[
 X(\sigma)=\sum_z w_z\sigma_z,\qquad
 V=E X(\sigma)^2,\qquad
 \pi(a,b)=w_aw_bG(a,b)/V,\qquad
 c_4=E X(\sigma)^4/V^2 .
 \tag{NF1}
\]
No truncation, new normalization or scale limit is introduced. The second independent replica is denoted \(\tau\), and the original target observable remains
\(T_{\rm spin}=X(\sigma)X(\tau)/V\).

Under \(P\), the four physical marks have prior \(P_U=\pi\otimes\pi\). Given \(U=(a,b,x,y)\), the actual independent currents have sources \((a\triangle b,\varnothing)\). Under proper \(Q\), the prior is
\[
 Q_U(a,b,x,y)=
 \frac{w_aw_bw_xw_y\,g_G(a\triangle b\triangle x\triangle y)}
      {c_4 V^2},
 \tag{NF2}
\]
and the actual currents have sources
\((a\triangle b\triangle x\triangle y,\varnothing)\).
Both experiments run the same nominal NS rule initialized with
\((a\triangle b,\varnothing)\): query both colors on the first unread edge at the first charged vertex; update the nominal sources by the observed parities. \(T\) is ordinary nominal completion or the instant before the next deletion would separate \(x,y\) in the actual remaining graph.

These are IH1–8 and P44's original laws. Write \(K^U\) and \(\widehat K^U\) for their conditional proper-prefix laws. On their common supported prefix,
\[
 r_k=\frac{g_{H_k}(S_{1,k}\triangle x\triangle y)}
                 {g_{H_k}(S_{1,k})},
 \qquad
 \frac{d\widehat K^U|_{\mathcal F_k}}{dK^U|_{\mathcal F_k}}
       =\frac{r_{k\wedge T}}{r_0}.
 \tag{NF3}
\]
The unnormalized global density is \(R_k=r_k/G(x,y)\), with
\(\xi=R_0=g_G(a\triangle b\triangle x\triangle y)/
[G(a,b)G(x,y)]\). Thus \(dQ_U/dP_U=\xi/c_4\), and the conditional-prefix density in NF3 is \(R_k/\xi\), not \(R_k\).

For \(U=(a,b,a,b)\), with \(a\ne b\), put \(g=G(a,b)\). Then the proper first source is empty,
\(r_0=1/g\), \(\xi=1/g^2\), and \(Q_U/P_U=1/(c_4g^2)\).
The four physical slots have not been discarded when their parity source cancels. Every such tuple has strictly positive mass under both original full Gaussian priors.

## 3. The already proved positive inputs

Use the base law \(\mathcal B\) of CFK, CCS and FG. Draw the original independent spins \(\sigma,\tau\), put \(q=\sigma\tau\), and open an edge of \(\Omega\) with probability \(1-e^{-4\beta_c}\) when both spin replicas agree across that edge, using independent edge coins. All other edges are closed. Equivalently, conditional on \(q\), this is free FK with cluster weight two and coupling \(2\beta_c\) on the agreement graph \(H(q)\), at the actual almost-everywhere critical conditional scope proved in FG16–19.

The current construction starts with two independent currents of sources \((A,\varnothing)\), colors every complete union component fairly to obtain \(q\), and performs the reviewed Bernoulli augmentation on \(H(q)\). For \(A=a\triangle b\), its exact output identity is
\[
 \mathcal B_A(dq,d\Omega)
   =\frac{\mathbf1_{\{a\leftrightarrow b\text{ in }\Omega\}}}{g}
       \,\mathcal B(dq,d\Omega),
 \qquad
 \mathcal B(a\leftrightarrow b)=g.
 \tag{NF4}
\]
For two vacuum currents the output is \(\mathcal B\). The normalizer here is **one** \(g\); the \(g^2\) in the original four-mark prior is a different factor. NF4 is the existing CFK fixed-pair identity, not a newly claimed coupling.

Given \((q,\Omega)\) in the base spin/coin joint law, the first-replica signs on the \(\Omega\)-components are independent fair signs, and \(\tau=q\sigma\). Appending this same color kernel to NF4 gives a positive density on the **original** two-spin space \(\eta=\mu_G\otimes\mu_G\):
\[
 h_A(\sigma,\tau)=
 \frac{\mathbb P_{\mathcal B}(a\leftrightarrow b\text{ in }\Omega
                              \mid\sigma,\tau)}{g},
 \qquad
 0\le h_A\le g^{-1},\qquad E_\eta h_A=1 .
 \tag{NF5}
\]
The vacuum spin input is \(\eta\); the sourced spin input is \(h_A\eta\). This is a real positive input density. It is not a signed insertion \(\sigma_A/g\), and it contains no integer-current latent variable.

For orientation, the other already proved, unmarked original-source lifts are
\(h_0=(X(\sigma)^2+X(\tau)^2)/(2V)\) and
\(h_\pm=(X(\sigma)\pm X(\tau))^2/(2V)\).
They produce CCS's \(m,f,g\) output densities, and CFK's
\(\rho,\rho_\pm\) after the appropriate output construction and mark summation. FG6 also already proves
\[
 E_\eta[T_{\rm spin}\mid q,\Omega]
       =\sum_D q_D W_D^2/V,\qquad W_D=\sum_{z\in D}w_z .
 \tag{NF6}
\]
These are genuine connections to the original spin observable. They are not identifications of proper four-mark NS output laws. This note does not rename NF4–6 as new results.

## 4. An actual finite original prefix

Use the fixed vertex and incident-edge orders in the original “first charged / first unread” rule. Choose any lattice plaquette, and let \(a\) be its first vertex in the charged-vertex order. Of its two plaquette edges incident to \(a\), let \(e=\{a,b\}\) be the earlier one in the incident-edge order; denote the other by \(f\). The physical tuple is \(U=(a,b,a,b)\).

Let \(F_0\) be precisely the incident edges at \(a\) preceding \(e\) in the original order. It is finite; neither \(e\) nor \(f\) belongs to it. Consider the following prefix event \(E_*\):

* each query in \(F_0\), in its actual original order, has parity pair \((0,0)\);
* the next query, \(e\), has parity pair \((1,0)\).

No ordering or answer is supplied to a modified sampler. This describes an event of the original sampler. Until \(e\), the two nominal sources remain \((a\triangle b,\varnothing)\), so \(a\) remains the first charged vertex and the queried edge list is exactly as stated. On the last answer both nominal source sets become empty. Thus ordinary completion occurs after \(|F_0|+1\) queries.

Before deleting \(e\), that edge itself connects the two targets. After deleting it, the other three plaquette edges still connect \(a,b\): \(f\) is later than \(e\), and the other two edges are not incident to \(a\). Therefore none of these queries is target separating. On \(E_*\),
\[
 T=\tau=|F_0|+1,\qquad
 H_* = G\setminus(F_0\cup\{e\}),\qquad
 S_{1,T}=S_{2,T}=\varnothing .
 \tag{NF7}
\]
Separation is checked in \(H_k\), never in a sampled FK support. In particular the last answer is legally retained by the original proper stop.

Every prescribed branch is feasible under both proper laws. Before \(e\), its surviving direct edge keeps \(a,b\) connected. On the last original odd branch the original residual source is empty; on the last changed-law odd branch the residual source is \(a\triangle b\), feasible on the surviving three-edge path. Empty second-color sectors remain feasible throughout. Positive coupling and the actual parity-cylinder formulas therefore give
\(K^U(E_*)>0\) and \(\widehat K^U(E_*)>0\).
This uses only finitely many edges and fixed supported source sectors, so IH's fixed-deletion critical construction applies directly. Ancillary integer magnitudes may be integrated out; their conditional parity kernels agree under the two laws.

Put \(\gamma=g_{H_*}(a\triangle b)\). The surviving path and GKS give
\(\gamma\ge(\tanh\beta_c)^3>0\). Also \(\gamma<1\): condition at \(a\) on all other spins in the free \(H_*\)-state; its local field has magnitude at most \(6\beta_c\), so disagreement with the fixed spin at \(b\) has positive conditional probability. UC supplies this free graph state on every mask, and its DLR/finite-energy argument applies here. No moving-window rate or IIC premise is used.

NF3 now gives the exact probability ratio
\[
 \boxed{\quad
 \widehat K^U(E_*)=g\,\gamma\,K^U(E_*),
 \qquad 0<\gamma<1 .
 \quad}
 \tag{NF8}
\]
Indeed \(r_T=\gamma\), whereas \(r_0=1/g\). The likelihood is constant on this parity prefix and terminal flag. Its initial \(g\), the remaining-graph \(\gamma\), and the unchanged second-current cancellation are all retained.

On a finite free plaquette with any common \(J>0\), take its first vertex and earlier incident edge. Then \(F_0\) is empty within that finite graph, the same event is one legal query, and \(\gamma=(\tanh J)^3\). This is a finite specialization, not a substitute for the actual-critical construction above.

## 5. No common kernel for the natural FK or spin inputs

A basic positive-measure fact is all that is needed: if \(\beta\ge c\alpha\) as measures, then
\(\beta\mathcal K\ge c\alpha\mathcal K\) for every Markov kernel \(\mathcal K\). For an output event \(E\), integrate the nonnegative function \(\mathcal K(\cdot,E)\). The same fact underlies the different previously retained MPK marked-spin obstruction; no new data-processing principle is claimed here.

NF4 gives
\(\mathcal B\ge g\mathcal B_A\).
Suppose one common kernel, at the fixed physical tuple, had
\[
 \mathcal B_A\mathcal K=K^U,\qquad
 \mathcal B\mathcal K=\widehat K^U .
 \tag{NF9}
\]
It would force
\(\widehat K^U(E_*)\ge gK^U(E_*)\), contradicting NF8 and the strict positivity of \(K^U(E_*)\).

Thus NF9 is impossible even if no prescribed Bayes reverse or original current/FK joint coupling is required of \(\mathcal K\). The contradiction uses an output event, not a comparison of two versions on a null input fiber.

The same conclusion holds after **any common randomization or forgetting** of the two input measures. In particular NF5 gives
\(\eta\ge g(h_A\eta)\), so there is no common kernel with sourced input \(h_A\eta\), vacuum input \(\eta\), and these same two original proper-prefix outputs. Keeping \(q,\Omega\), appending their common physical component signs, or retaining the original \(T_{\rm spin}\) does not remove the measure domination.

For the whole four-mark law this rejects a mark-preserving common kernel using these natural conditional inputs: disintegrating such a kernel at the positive-mass tuple would give the impossible NF9. The actual priors remain NF1–2, with their separate factor \(1/(c_4g^2)\). The statement does not condition the research experiment onto a new mark prior, hide the four marks, or rule out a different construction that generates the original marks by a separately proved common procedure.

This is a route-specific obstruction. It does not show that every possible pair of nonnegative densities on the original spin space fails. In particular it does not relabel the unmarked \(h_0,h_\pm\) laws as the fixed-tuple inputs in NF9.

## 6. Original CR flags and completed weights remain separate

The preceding proof uses the actual \(T\)-observation. It makes no assertion that the witness belongs to the original retained FD region or its initial event \(A\). It also does not assume that the original CR guard permits all of this prefix.

For this particular finite prefix, all intermediate target covariances decrease to \(\gamma\). Before the last answer the direct edge \(e\) is retained, so \(g_{H_k}(a,b)\ge t=\tanh\beta_c\) and
\(R_k=1/[g\,g_{H_k}(a,b)]\le1/(gt)\).
Consequently the same witness also passes the original CR observation if its already chosen parameters satisfy
\(\rho<\gamma/g\) and \(\Lambda\ge1/(gt)\); then there is no guard or crossing before its ordinary completion. This is a sufficient conditional scope statement, not a new choice of \(\rho,\Lambda,A\), or a claim that a retained collapse family satisfies it. If the actual guard stops earlier, the NF9 obstruction at \(T\) alone does not settle a kernel only for that smaller \(\nu\).

Nor does an unweighted-prefix obstruction, by itself, settle a channel required only for a selected completed submeasure that may give \(E_*\) zero weight. The original completion must still be proved directly. For any genuine nonnegative terminal weight \(W\), its next-answer law, when the denominator is positive, is
\[
 p_W(z\mid\mathcal F_k)=
 p_k(z)\,
 \frac{E_P[W\mid\mathcal F_k,z]}{E_P[W\mid\mathcal F_k]} .
 \tag{NF10}
\]
The conditional future factor cannot be dropped. For the actual OC/FD completion the answered weight is
\(h_k=\mathbf1_{\{k<\nu\}}\mathbf1_{\mathcal E_k}(L_k-L_{k+1})\);
only predictable scores can be replaced by the compensator \(L_kv_k\). Neither its original-heavy answer nor its original continuation is reweighted away here. NF10 and that completion restriction are previously read interfaces, not new claims of this note.

The attempted source-switching alternative also remains at its already proved boundary. PSC preserves total-current source-feasibility indicators and their normalizers. RI's reinsertion on the actual original experiment yields independent matching only with the correction
\(W_k^{\rm match}=\prod_{j<k}1/\max(p_{j,\eta_j},q_{j,\eta_j})\ge1\).
Its extra upward-variation term has mean
\(E_P\sum L_k\,2\min(p_{k,0}q_{k,1},p_{k,1}q_{k,0})\).
RI's uniform-integrability argument reconstructs the old net common loss; it does not pay this nonnegative additional cost. Using the current as a hidden variable would merely restate that known experiment.

## 7. What P44, P45, UC, CK and B90 actually change

P44 has already supplied a substantive positive result in the original experiment. With its original
\[
 \mathsf Q_k=R_k-\kappa_k
 =\frac{g_{H_k}(S_{1,k}\triangle X)
           -g_{H_k}(S_{1,k})g_{H_k}(X)}
        {G(x,y)g_{H_k}(S_{1,k})},
 \qquad f_k=\frac{\mathsf Q_k}{1+\mathsf Q_k},
\]
PQ23 gives
\(\liminf\mathcal H_{\mathcal E_R}(f)\ge
n_0-\log(1+n_0)>0\)
on precisely its already stipulated H/IP-H small-deficit family and unchanged positive \(n_A\) premise. FP14 separately proves
\(\mathcal H_{\mathcal E}(R^{p-1})\le B_p^p/(2-p)\), for the same fixed \(1<p<2\). These are original completed means, not unselected spin averages. No existence of that family is asserted.

The remaining upper target can therefore be stated as the disappearance of **that same bounded completed response**, with its original source denominator and target-dependent selection. P43's paid source-square means do not cancel their source square. P44's finite fractional moment does not identify an ordinary spin prediction or remove the current-source normalizer.

P45 further identifies the same bounded response with a normalized test-current event. At each actual prefix, write \(S=S_{1,k}\), \(S_2=S_{2,k}\), \(X=x\triangle y\), \(s=g_{H_k}(S)\) and \(s'=g_{H_k}(S\triangle X)\). Its auxiliary law is \(P_{H_k}^{S\triangle X,\varnothing}\), with
\(\chi_k=P_{H_k}^{S\triangle X,\varnothing}(x\not\leftrightarrow y)=\mathsf Q_k/R_k\).
CE6 and CE9a prove
\[
 \rho\chi_k\le f_k\le\chi_k,\qquad
 0\le\mathcal H_{\mathcal E}(\chi)-\mathcal H_{\mathcal E}(f)
 \le b(\ell_R),\qquad
 b(u)=u[1+\log(3/u)],\quad b(0)=0 .
\]
This error payment needs no IP-H. CE14 also pays the ordinary injection into its exact \(L\chi\) account, but leaves the generally order-one initial source excess. The test pair is neither the actual original \((S,S_2)\) pair nor the actual proper remaining \((S\triangle X,S_2)\) pair. CE17 retains the original prefix factor \(s_2/s'\), or \(s_2 C/(s')^2\) after expanding \(\chi\); complete target-component exposure leaves the exterior source \((S\setminus K,\varnothing)\) in CE19. Thus P45 sharpens the unresolved upper target to the same original event mean \(\mathcal I_R=\mathcal H_{\mathcal E_R}(\chi)\). It does not produce a common physical-spin observation kernel or a source-free deletion payment.

B90 separately proves a genuine one-sided completion comparison \(e^{-L_T(K)}\ge q_T(K)\), where \(q_T(K)\) is a neighborhood-set nonconnection probability for two independent full-domain vacuum currents. Its internal-endpoint-set coupling monotonicity is a probability comparison; the original full-domain/induced-complement pair is not identified with the comparison pair. The average uses hard-box root mass \(W_R/\chi_R\), not this full Gaussian four-mark experiment. Its fixed-ratio mean \(Q_{R,cR}\), or both root-confinement and full-vacuum annular nonconnection hypotheses VCB24, remains unpaid. It supplies no original NS common kernel. This progress is recorded without transferring its averaging law or promoting its two-dimensional primary context to a three-dimensional estimate.

UC supplies the unique free spin kernel on every retained critical graph and uniform fixed-local mask continuity. CK supplies canonical current kernels on their positive-source-denominator domains and, in CK17, the actual two-vacuum exterior disintegration conditional on the IIC's complete root-component vertex set. Those are genuine paid existence and conditional-law steps. CK17 does not condition on arbitrary further NS history or identify a pre-existing selected spin replica. They are not substitutes for NF9.

The older MC/FT construction gives fresh spin marginals after an arbitrary sampled deletion; its upper field is independent of that sampled geometry by construction. It does not identify the already sampled current-selected replica. Its shared review explicitly is a self-review, and FT's field conclusions retain their stated additional envelope/topology hypotheses. This note adopts none of those continuum hypotheses.

A different prospective spin channel must, at a minimum, produce the two exact original conditional prefix laws from nonnegative input densities \(h_{P,U},h_{Q,U}\) and **one** observation kernel on the original physical spin space (with any genuine common auxiliary randomness explicitly specified). If \(\eta_U\) is the common reference input, its supported output ratios must satisfy
\[
 \frac{R_{k\wedge\nu}}{\xi}
 =
 \frac{E_{\eta_U\mathcal K_U}
               [h_{Q,U}\mid\mathcal F_k]}
      {E_{\eta_U\mathcal K_U}
               [h_{P,U}\mid\mathcal F_k]} .
 \tag{NF11}
\]
This statement keeps both positive input densities; it does not assume their mutual absolute continuity. It then still needs the actual completed weighting NF10 and a proved relation to the original \(T_{\rm spin}\) or the bounded P44 score. Equality of colored-FK marginals, finite graph-kernel existence, or a fresh deleted field does not imply NF11. For the natural inputs NF4–5, Section 5 proves a concrete failure at the proper \(T\)-level.

## 8. Provenance, reading and stopping boundary

The new work here is the explicit original-prefix test NF7–8 and its application to the actual positive input pair NF4–5. It is a bounded source-specific obstruction, not a new switching lemma, a general channel-impossibility theorem, or a literature-priority claim. The elementary preservation of measure domination is credited as such; MPK previously applied it to a different marked quadratic/fourth spin-lift pair. Its old marked-prior obstruction is not being counted again.

Directly used coupling sources are [CFK](https://github.com/TheorySwampland/ising-model/blob/9b07d1c10d95e4a0024e4e2dcdd3ea360a0b965c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md), [CCS](https://github.com/TheorySwampland/ising-model/blob/9b07d1c10d95e4a0024e4e2dcdd3ea360a0b965c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md), and [FG](https://github.com/TheorySwampland/ising-model/blob/9b07d1c10d95e4a0024e4e2dcdd3ea360a0b965c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-fourth-geometry.md), each personally read with its complete review. [IH](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-predictable-prefix-information.md) was personally selected-read through LF145, including the entire source law and proper-prefix proofs used here; the complete newly read P44 review independently checks that same inherited interface. UC/UC-review, CK/CK-review, both P44 mains/their complete review, P45/its complete review and B90/its complete review were personally read in full. The last four objects were bound to the actual fresh main d1ee0054e22ef613217c1a03efa3a935720de973, actual tree 4620ea8d6651d97d722fe70cd1af58f9b81f6b2d with 12611 complete entries, and completely read by 2026-10-09 10:43:17 UTC, before this author freeze. RI and its complete P41 review were also read in full for the failed alternative. Full source identities, reading ranges, current-tree bindings and the distinct roles of all other inspected sources are in the companion metadata.

All proof operations were analytic. No mathematical program, simulation, enumeration, symbolic checker, proof assistant, received helper, shell or filesystem operation was used. Self-written exact UTF8/hash/string and Git-tree bookkeeping only identifies immutable objects. Existing source mentions of checkers were read as provenance and never executed.

Root supplied the research task, source priorities and navigation; it has not received this new proof before its complete author freeze. The source-reconnaissance child supplied existing-source scope and paths only and has not read this new proof. Neither is counted as an independent reviewer or coauthor of NF7–9. The present author is not an independent reviewer of this candidate. Prior SUP, CHAN and other research stop cards are not used as positive premises.

This closes the attempted use of the **specified natural positive inputs** for the proper full NS prefix. It leaves the actual selected positive free-deletion surplus bridge, the bounded-response upper payment, and the original fixed-power, all-real-mesh, Schwartz-moment, non-Gaussian, Möbius/SCT target open. No source law, original response, observation policy, discarded event or terminal completion has been silently changed.
