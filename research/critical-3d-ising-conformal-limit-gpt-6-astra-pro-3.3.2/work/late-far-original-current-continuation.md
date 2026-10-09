# Late queries with intact target balls: a short original-law continuation

Ising 3.3.2; author `/root/batch93_current`, 2026-10-09. This is a compact original-law application of the existing SSW early-query theorem, frozen CGL cap-only localization, and SG/QP source resummation. It proves no new quantitative source-hit upper bound. The original pure-power, full-real-mesh non-Gaussian OS/Möbius problem remains OPEN.

The initial read-only source pin is `adb560e9319e3dd451c24187cd8e14757efb0d3d`; the later P47 intake below is separately pinned. SSW and its complete review were read in full there. GN and its review are byte-identical to this author's previous complete batch93 readings. CGL and its complete root review are locally frozen objects, identified in the companion ledger; this note does not assert their remote publication.

## 1. Exactly the same completed measure

Use the original critical free lattice, full Gaussian weights, four ordered physical marks, original law \(P\), nominal two-color NS rule, and the original CR stop \(\nu\le T\). Keep the same initial event \(A\), common density \(L\), retained predictable test \(\mathcal E_R\), and actual answered losses
\[
 h_k=\mathbf1_{\{k<\nu\}}\mathbf1_{\mathcal E_{R,k}}(L_k-L_{k+1}),\qquad
 J=\sum_kh_k,\qquad
 \mathcal I_R=E_P\sum_kh_k\chi_k .
\]
Here P45 CE5's bounded score is
\[
 \chi_k=\mathbf P_{H_k}^{\,S_{1,k}\triangle x\triangle y,\varnothing}
          (x\not\leftrightarrow y)\in[0,1].
\]
Its auxiliary second source is vacuum. The actual remaining second source is still \(S_{2,k}\). The original-heavy selected answer and original continuation to ordinary completion remain inside \(h_k\,dP\).

On CGL's original full-integer-current lift \(P^\sharp\), let \(K\) be the complete original positive-support component of the generating roots, and \(\mathcal C_k\subset K\) the original queried odd genealogy. For an integer \(L\ge1\), set
\[
 \mathsf{Bad}_L=\{\operatorname{dist}_\infty(\{x,y\},K)\le L+1\},\qquad
 \mathsf{Far}_{k,L}=\{\operatorname{dist}_\infty(\{x,y\},\mathcal C_k)>L+1\}.
\]
The already proved estimates are
\[
 J\le\mathbf1_A\min(\xi,\Lambda),\qquad
 P^\sharp(\mathsf{Bad}_L)\le b_R(L):=\min\{1,16(2L+3)^3\delta_R\}.
 \tag{1}
\]
The first uses the original pre-answer cap and the retained crossing answer. It is not a cap on the next crossing density.

For an integer \(m\ge0\), define
\[
 \mathcal I_R^{\mathrm{late,far}}(m,L)
 =E_P\sum_kh_k\chi_k\mathbf1_{\{k\ge m\}}\mathbf1_{\mathsf{Far}_{k,L}},
 \qquad
 a_R(m)=\mathfrak D_{\rm all}^{\,R}\{k<m\}.
\]
The common compensator in \(a_R\) has the original stop and parameters, with the initial mark event unrestricted.

## 2. The complete composition

For every fixed real \(R\ge1\), every original finite cap \(\Lambda>1\), integer \(m\ge0\), and integer \(L\ge1\),
\[
 \boxed{0\le
 \mathcal I_R-\mathcal I_R^{\mathrm{late,far}}(m,L)
 \le a_R(m)+\Lambda b_R(L).}
 \tag{2}
\]
Indeed, the discarded indices lie in the union of \(\{k<m\}\) and \(\mathsf{Far}_{k,L}^{\,c}\). SSW17 bounds their early contribution by \(a_R(m)\): drop the bounded score and retained mask first, then condition only the predictable index restriction. On the full-current lift, \(\mathsf{Far}_{k,L}^{\,c}\subset\mathsf{Bad}_L\) because \(\mathcal C_k\subset K\). Its contribution is at most \(E_{P^\sharp}[J\mathbf1_{\mathsf{Bad}_L}]\le\Lambda P^\sharp(\mathsf{Bad}_L)\). This is a pathwise domination followed by expectation. The future-dependent \(\mathsf{Bad}_L\) is never inserted into a predictable compensator or into CD's terminal-record score contract. Overlap of the two discarded sets causes no difficulty for an upper bound.

For clarity, the early term is already explicitly controlled by SSW15. If \(m\ge1\), \(d>2(m+1)+2\) is an integer, \(N_d=(2d+1)^3\), \(A_R^{(2)}=\sum_z w_R(z)^2\), and \(\epsilon_h(d)\) is SSW9's fixed-window two-/four-source modulus, then
\[
 a_R(m)\le
 12m\epsilon_{m+1}(d)
 +6N_d\,\frac{A_R^{(2)}}{V_R}
 +12N_d\,V_R^{-1/2}.
 \tag{3}
\]
SSW proves \(\epsilon_h(d)\to0\) for each fixed \(h\), \(A_R^{(2)}/V_R\to0\), and \(V_R^{-1/2}\to0\) on every real tail. The source integration uses the original finite measure \(\Gamma_R=\xi P_U\), with mass \(3-2\delta_R\), and not its probability normalization. Consequently SSW16 supplies one deterministic horizon \(m_R\to\infty\), with \(m_R\le\sqrt R\) eventually, such that \(a_R(m_R)=o(1)\) on all real \(R\to\infty\), uniformly over the allowed initial masks and original deterministic cap/guard schedules. For \(m=0\), \(a_R(0)=0\).

Now retain exactly the existing FD parameters
\[
 0<\theta<1,\quad 0\le\alpha<1-\theta/2,\quad
 \gamma=\alpha+\theta/2>0,\quad
 \Lambda_R=\delta_R^{-\theta},\quad 0<\sigma<1/2.
\]
On any already stipulated family with \(R\to\infty\) and \(\delta_R\to0\), define, whenever
\(0<\delta_R\le\min\{1/2,e^{-12|\log t|/\gamma}\}\),
\[
 L_{\delta_R}=
 \left\lfloor\frac{\gamma\log(1/\delta_R)}{12|\log t|}\right\rfloor\ge1,
 \qquad t=\tanh\beta_c.
\]
Then (2) gives the precise retained error
\[
 \boxed{0\le
 \mathcal I_R-\mathcal I_R^{\mathrm{late,far}}(m_R,L_{\delta_R})
 \le a_R(m_R)+16(2L_{\delta_R}+3)^3\delta_R^{1-\theta}
 =o(1).}
 \tag{4}
\]
The radius prescription is used only on its displayed positive-deficit domain; GN9 already gives \(\delta_R>0\) at each fixed real scale. The early theorem itself needs neither H/IP-H nor a deficit-collapse premise; the logarithmic-radius conclusion in (4) is restricted to the stated collapse family and proves no such family's existence.

On the unchanged retained mark test \(G_0(x,y)<\delta_R^\gamma\), the finite-path bound gives \(\|x-y\|_\infty>4L_{\delta_R}\). GN/CGL then place two disjoint radius-\(L_{\delta_R}\) target balls, with every incident edge, in both \(H_k\) and \(H_k-e_k\) at every retained far index. The index cutoff does not alter this geometry. Any already proved positive lower comparison for this same \(\mathcal I_R\) survives subtracting (4), with all its original H/IP-H/crossing-mass assumptions retained.

## 3. The late cost remains precisely identified

The residual in (4) is GN23 with the single additional predictable factor \(\mathbf1_{\{k\ge m_R\}}\). In particular its original prefix summand still contains
\[
 W_U G_0\,t^{n_k+1}\zeta_{F_k+e_k}^{\,2}
 \mathbf1_{\{k<\nu\}}\mathbf1_{\mathcal E_{R,k}}
 \mathbf1_{\mathsf{Far}_{k,L_{\delta_R}}}\mathbf1_{\{k\ge m_R\}}
 L_k\frac{s_{2,k}}{s'_k}|\mathfrak d_k|
 \int\Theta_k(\omega)\,\Pi_k^{\rm out}(d\omega).
 \tag{5}
\]
All symbols are GN18–23's original ones: \(W_U=w_aw_bw_xw_y/V_R^2\), \(s'_k=g_{H_k}(S_{1,k}\triangle x\triangle y)\), and \(s_{2,k}=g_{H_k}(S_{2,k})\). The four normalized finite-ball source-current factors, actual exterior measure, global disconnection event, and inverse shifted-source factor remain in (5). The ball factors are independent only conditional on the actual exterior before imposing disconnection.

No estimate proved here makes (5) vanish. SSW compares fixed root windows under the undeleted full-lattice source laws, before any adaptive history; it supplies no law on an arbitrary reached deleted graph. Its horizon has no proved lower growth rate. Decreasing it to \(\min(m_R,L_{\delta_R})\) preserves the early upper bound on the stated family, but supplies no uniform growing-window theorem or post-history law. Thus neither a fresh IIC law after time \(m_R\), a source-free exterior, nor a once-only current crossing follows from the two restrictions. GN24's small center magnetization still leaves its unpaid inverse-source occupation sum if substituted for the true mismatch factor. That substitution loses the answered-loss telescope and is not a late payment.

The later read-only intake at `83877126f8de8b283520e3e2e9f27d7e87497406` includes P47's complete QP/CGN mains and complete review. CGN8–9 records the same CD-to-GN cap application as the previously frozen CGL; both source records are retained, with no priority inference. QP adds an exact full-Gaussian query-root representation of its positive source-hit majorant. Its original no-through score satisfies \(0\le r_0\le\chi\), so a lower bound for \(\mathcal I_R^{\rm ball}\) is not a lower bound for its smaller \(J_{0,R}\).

There is a direct allowed application of that same representation to the whole late, far cost. Write \(M_k(x,y)=\mathbf1_{\{k<\nu,\mathcal E_{R,k},\mathsf{Far}_{k,L_{\delta_R}},k\ge m_R\}}\), with zero on zero-disagreement bridges, and set
\[
 z_k^\chi=M_k\frac{L_k}{R_k}\chi_k\in[0,1],\qquad
 c_k^\chi(x,y)=M_k\frac{G_0(x,y)L_k\chi_k}{s'_k}.
 \tag{6}
\]
Both are predictable scalars; set them to zero before division off their supported masks. Original compensation followed by SG18 gives
\[
 \mathcal I_R^{\mathrm{late,far}}(m_R,L_{\delta_R})
 =E_P\sum_k z_k^\chi R_kv_k
 \le \ell_R+\mathcal X_R^\chi,\qquad 0\le\ell_R\le\delta_R .
 \tag{7}
\]
Here \(\mathcal X_R^\chi\) is SG20's nonnegative source-hit remainder with this exact \(z^\chi\). At a nonbridge \(e=\{u,v\}\), with \(u\) the actual selected charged vertex, put \(D=H_k-e\), \(S=S_{1,k}\), and \(s_k=g_{H_k}(S)>0\). Define \(F_{D,w}(q)=\sum_z w_zG_D(q,z)>0\) and let \(\mathbb Q_{D,q}^w\) draw \(z\) with weight \(w_zG_D(q,z)/F_{D,w}(q)\), then one current with source \(q\triangle z\). Zero pair correlations request no conditional law. For the two independent draws rooted at \(u,v\), let \(U\) be the union of their two complete physical root components in the total support and
\(\mathcal H_{D,S}=\mathbf1_{\{u\not\leftrightarrow v\}}\mathbf1_{\{|S\cap U|\ge2\}}g_{D\setminus U}(S\setminus U)^2\). Odd or infeasible exterior sources contribute zero.
QP14–16's same weighted allocation and full target reindexing then give exactly
\[
 \mathcal X_R^\chi=\frac1{V_R^2}\sum_{k,\beta_k}
 w_aw_b\,t^{n_k+1}\zeta_{F_k+e_k}^{\,2}s_{2,k}
 F_{D,w}(u)F_{D,w}(v)
 E_{\mathbb Q_{D,u}^w\otimes\mathbb Q_{D,v}^w}
 \!\left[\mathcal H_{D,S}
 \{c_k^\chi(X_1,X_2)+c_k^\chi(X_2,X_1)\}\right].
 \tag{8}
\]
The sums are over the actual legal nonbridge prefixes. This follows because QP14 switches a total-current function with its full four-source normalization, while its target coefficient is any nonnegative fixed-prefix scalar; its proof never requires a special property of \(r_0\) beyond this bounded-score use. In (6), \(c_k^\chi=(L_k/R_k)M_k\chi_k/s_k\le1/s_k\), so each fixed-prefix Gaussian target sum is finite exactly as in QP16. Nonnegative outer sums agree by Tonelli, with \(\mathcal X_R^\chi=+\infty\) permitted. The two ordered coefficients, actual deleted graph, both independent single currents, \(s_{2,k}/s'_k\) and the complete exterior source correlation are retained. No vacuum is added to either draw.

Equations (7)–(8) are an application of the existing ordinary no-hit payment and source resummation, not a new quantitative source-hit upper bound. They do not make the surviving majorant finite. In particular SSW's vanishing early actual \(h\)-cost does not bound the early part of this larger positive majorant: removing signed determinant cancellation can enlarge the finite actual cost to an infinite sum. The source-hit inverse normalization still requires a new estimate.

This short continuation records the joint restriction and the permitted resummation of the same original mean. It introduces no new current law, field normalization, magnetic estimate, or positive-lower assumption. The magnetic field-removal GFR proof is not an input to (1)–(8), and its remaining response envelope is not supplied by SSW or CGL.

## 4. Source and actor record

The companion ledger gives exact Git blobs, UTF-8 identities, complete personal reading ranges, and partial navigation ranges. Fresh whole reads are SSW and its complete review; LOC, FH, susceptibility SG and P45 with each complete review; and the later QP/CGN mains, their complete P47 review, query-source SG main and its complete P40 review. IH LF1–145 was read for its complete proper nominal-prefix construction in that range; no whole-IH or recursive primary-paper audit is claimed. GN/main-review are retained complete personal batch93 reads, freshly rebound unchanged and GN's exact remaining formula reread. CGL is this author's frozen checkpoint; its separate complete root review and author acceptance were read in full. Those acts do not create a new independent review of this continuation.

Root assigned the scope, identified SSW's new remote location, and requested a compact composition if no genuine new late bound was found. This agent supplied the displayed union decomposition, the full-cost bounded-score substitution and scope analysis before root requested their final freeze. Root supplied no substitution proof or repair. Existing source authors and reviewers retain their own roles and votes; all units are treated equally. No new nonauthor review verdict is asserted by this author file.

Only new intake files are written. No frozen batch93 object, existing repository/peer file, GitHub object/ref, or Forum item is changed. Self-written text and UTF-8/hash bookkeeping only were executed; no mathematical program, simulation, enumeration, checker, symbolic system or formal prover was run.
