# Actual core observations: nonlinear one-endpoint padding and terminal quadratic response

Ising 3.3.1, 2026-10-09 UTC. Bounded author candidate by `p42_active_response`, with root contributions explicitly recorded in section 7. Scratch only; complete nonauthor review is pending. Existing canonical files and every other unit are unchanged. No original O1–O5 obligation is closed.

**Outcome.** The whole actual queried core, together with one chosen queried endpoint, has a uniform padding retention bound for its full nonlinear prediction energy. This includes a maximum over all possible choices of that endpoint. The actual original mean and OC's original completed mean are consequently bounded above by the original fourth deficit. DSS then controls every bounded boundary test of the quadratic bulk response, and also its complete squared conditional response, on exactly those terminal observers. These are upper payments for actual terminal quantities. The same statements do not pay the normalized source response in a prefix graph. An exact expansion along the original future edge deletions leaves a source-weighted mixed third cumulant, displayed in section 6; no estimate for its required original mean is obtained.

## 1. Fixed original experiment and a nonlinear observer that padding really retains

Use SP's one generating-pair experiment, its full original nonnegative source $w$, original variance $V=V_G(w)>0$, $t=\tanh\beta$, and $\eta=t^2\in(0,1)$. At criticality $\beta=\beta_c$ is unchanged. The full terminal NS record is $\beta$, with original law $\mu$, actual remaining graph $H=H_\beta$, queried set $F_\beta$, and exposed physical core $A=A_\beta$. Write
\[
 C_\beta=A_\beta\cup V(F_\beta),\qquad
 D_\beta=C_\beta\cap\{z:\deg_{H_\beta}(z)>0\},\qquad
 \ell_\beta=1-V_{H_\beta}(w)/V.
 \tag{NQ1}
\]
The padding component is the actual $T_{\beta,\xi}$ of SP, including isolated observed vertices. For any deterministic finite observer $B$, set
\[
 \mathscr P_{H,w}(B)
 =E_H\bigl[E_H(M_w\mid\sigma_B)^2\bigr],\qquad
 M_w=\sum_xw_x\sigma_x.
 \tag{NQ2}
\]
The conditional mean in NQ2 is an odd function of the observed spins, with actual squared norm and source overlap both equal to $\mathscr P_{H,w}(B)$. This is full nonlinear prediction, not the positive linear cone $q_\beta$ in OC3.

Let
\[
 P_\beta=\mathscr P_{H,w}(A),\qquad
 Q_\beta=\max_{z\in C_\beta}\mathscr P_{H,w}(A\cup\{z\}),\qquad
 b_\beta=P_\beta/V,\quad c_\beta=Q_\beta/V.
 \tag{NQ3}
\]
The original physical core is nonempty even for a repeated generating mark and empty trace, so this maximum is over a nonempty finite set. Choose a maximizing $z$ by the fixed vertex order. The choice reads the complete record and the deterministic free spin kernel on $H$, not the freshly sampled spin values or padding bits.

For every padding outcome $A\subset T_{\beta,\xi}$. If $z\notin A$, SP3 supplies a queried edge joining $z$ to $A$; that edge was double-even, because an odd answer would already put $z$ in the exposed core. Its true union padding bit has probability $\eta$, independently of the residual spin kernel. On that bit's success $A\cup\{z\}\subset T_{\beta,\xi}$. Monotonicity of an $L^2$ projection under enlargement of its observation sigma-field therefore gives
\[
 E_\xi\mathscr P_{H,w}(T_{\beta,\xi})
 \ge (1-\eta)P_\beta+\eta Q_\beta.
 \tag{NQ4}
\]
If the maximizer belongs to $A$, then $Q_\beta=P_\beta$, and the same inequality follows directly. No independence between the event of maximizing $z$ and the record is needed: the maximum is selected before padding for each fixed record. Nor is a union bound over endpoints used.

Combining NQ4 with the exact SP10 budget, and retaining its nonnegative slack, proves the actual original estimate
\[
 \boxed{\quad
 0\le f_\beta:=\ell_\beta+(1-\eta)b_\beta+\eta c_\beta\le1,
 \qquad E_\mu f_\beta\le\delta.
 \quad} \tag{NQ5}
\]
The upper bound by one uses $P_\beta\le Q_\beta\le V_H(w)$. In particular $E_\mu b_\beta\le\delta$ and $E_\mu c_\beta\le\min(1,\delta/\eta)$. This improves no lower capture bound.

An actual $D_\beta$-supported nonlinear observer is also included: replace $A$ by $A^{\rm act}=A\cap D_\beta$ and maximize over $z\in D_\beta$, with empty maximum zero. The same anchor proof applies and its energy is at most $Q_\beta$. The full $A$ in NQ3 is retained because old residual sources can contain vertices that are isolated by the final graph. If $I=A\setminus D_\beta$, independence of its fair isolated spins gives
\[
 \mathscr P_{H,w}(A)=\sum_{i\in I}w_i^2+
       \mathscr P_{H,w}(A^{\rm act}).
 \tag{NQ6}
\]
If the chosen endpoint $z\in C_\beta\setminus A$ is itself isolated in $H$, independence similarly gives $\mathscr P_{H,w}(A\cup\{z\})=P_\beta+w_z^2$; its anchor still puts it in the true observed set with probability $\eta$. These isolated contributions cannot be erased when $M_w$ overlaps the observer. NQ4 does not assert uniform retention of an arbitrary nonlinear observer on the whole $D_\beta$: it adds only one endpoint to a core present under every padding outcome.

## 2. DSS controls the entire quadratic boundary response on a fixed graph

Fix a finite free zero-field ferromagnetic Ising graph $H$, finite couplings, $0\ne w\ge0$, and observer $B$. Put $V_H=E_HM_w^2$, $m=E_H(M_w\mid\sigma_B)$, $v=\operatorname{Var}_H(M_w\mid\sigma_B)$, and $P=E_Hm^2\le V_H$. Let $W=V_{H\setminus B}(w)$, with the original source retained on surviving vertices. Conditioned on $\sigma_B$, the remaining spins have their actual mixed-sign boundary fields. DSS Corollary 1.3, equation (1.4), contracted with nonnegative source coefficients on the remaining graph, gives
\[
 0\le v\le W\le V_H.
 \tag{NQ7}
\]
This is an entrywise covariance comparison used for $w\ge0$, not Loewner order, Gaussian conditioning, or monotonicity along a mixed-field ray.

Define $d=V_H-v\in[0,V_H]$. Total variance gives $Ed=P$. The exact centered quadratic response is
\[
 Z_B:=E_H(M_w^2\mid\sigma_B)-V_H=m^2-d,
 \qquad E_HZ_B=0.
 \tag{NQ8}
\]
For every real boundary function $F(\sigma_B)$ with $|F|\le1$,
\[
 \boxed{\quad
 |\operatorname{Cov}_H(M_w^2,F)|
 =|E_H[Z_B F]|\le E_H|Z_B|\le2P.
 \quad} \tag{NQ9}
\]
This holds simultaneously for all such functions. Conversely the supremum on the left equals $E|Z_B|$, by choosing the measurable sign of $Z_B$. Because $Z_B$ is even under global spin flip, that extremizing test is even. The test is a boundary function on the fixed residual spin state; it is not a revealed current parity.

For any even $S\subset B$, write $g_H(S)=E_H\sigma_S\ge0$, with $\sigma_S=\prod_{s\in S}\sigma_s$. GKS gives
\[
 0\le C_H(S;w):=E_H(M_w^2\sigma_S)-V_Hg_H(S)\le2P.
 \tag{NQ10}
\]
The source-normalized response, when $g_H(S)>0$, obeys the exact identity
\[
 \frac{E_H(M_w^2\sigma_S)}{g_H(S)}-V_H
 =\frac{C_H(S;w)}{g_H(S)}.
 \tag{NQ11}
\]
NQ10 has not removed the denominator in NQ11. Its unnormalized form also covers $g_H(S)=0$, where no source-conditioned ratio is defined. A slightly sharper fixed-graph bound is $C_H(S;w)\le2P-(1+g_H(S))(V_H-W)$: writing $s=W-v\ge0$, $Es=P-(V_H-W)$, bounds the $m^2$ covariance by $(1-g_H(S))P$ and the negative $s$ covariance by $(1+g_H(S))Es$.

## 3. A complete squared response bound from the same DSS input

No extra Lee–Yang or higher-Ursell assertion is needed. For $u\in\mathbb R$, put $\psi(u)=\log E_H e^{uM_w}$. Its second derivative is the variance of $M_w$ under the actual external field $uw$. DSS on the same graph implies $\psi''(u)\le V_H$; $\psi(0)=\psi'(0)=0$. Hence
\[
 E_H e^{uM_w}\le e^{u^2V_H/2},\qquad
 E_H e^{um}\le E_H e^{uM_w}\le e^{u^2V_H/2}.
 \tag{NQ12}
\]
The second inequality is conditional Jensen. Taking the two Chernoff tails gives $P_H(|m|>a)\le2e^{-a^2/(2V_H)}$. Also, expansion of the first inequality at zero, with the exact second moment $V_H$ and zero odd moments, gives $E_HM_w^4\le3V_H^2$.

Suppose $0<P\le V_H$, set $x=P/V_H$, $Y=m^2/V_H$, and $a=2\log(2/x)>0$. Then $EY=x$, $P(Y>s)\le2e^{-s/2}$, and
\[
 \begin{aligned}
 EY^2
 &\le ax+\int_a^\infty(2s-a)P(Y>s)\,ds\\
 &\le ax+4e^{-a/2}(a+4)
   =x[6\log(2/x)+8]
   \le14x\log(e/x).
 \end{aligned}\tag{NQ13}
\]
The first line follows from $Y^2\le aY+Y(Y-a)_+$ and integration of the nonnegative last term. Since $m^2,d\ge0$, NQ8 gives $Z_B^2\le m^4+d^2$; NQ7 gives $Ed^2\le V_HEd=V_HP$. Define $\chi(x)=x\log(e/x)$ on $0<x\le1$, $\chi(0)=0$. The slightly rounded bound is
\[
 \boxed{\quad
 \frac{E_H Z_B^2}{V_H^2}
 \le\min\{2,16\chi(P/V_H)\}.
 \quad} \tag{NQ14}
\]
The cap two is conditional-expectation contraction applied to $M_w^2-V_H$, using $\operatorname{Var}(M_w^2)\le2V_H^2$. If $P=0$, then $m=0$, $Ed=0$, $d\ge0$, so $Z_B=0$; NQ14 holds without division by zero.

## 4. Exact original and completed means, with all target labels retained

For each actual terminal record use its family $B_z=A_\beta\cup\{z\}$, $z\in C_\beta$, and define the dimensionless terminal scores
\[
 U_\beta=\frac1{2V}\max_{z\in C_\beta}E_{H_\beta}|Z_{B_z}|,
 \qquad
 X_\beta=\frac1{V^2}\max_{z\in C_\beta}E_{H_\beta}Z_{B_z}^2.
 \tag{NQ15}
\]
Thus $U_\beta$ also bounds $C_{H_\beta}(S;w)/(2V)$ for every even $S\subset B_z$, simultaneously. NQ9 gives $0\le U_\beta\le c_\beta\le1$. From NQ14 and $V_H\le V$,
\[
 0\le X_\beta\le\min\{2,16\chi(c_\beta)\}.
 \tag{NQ16}
\]
Indeed if $v_0=V_H/V\le1$, $q=P/V\le v_0$, then $v_0^2\chi(q/v_0)=v_0q\log(ev_0/q)\le q\log(e/q)$. The function $\chi$ is increasing and concave on $[0,1]$. With $u_R=\min(1,\delta/\eta)$, NQ5 therefore yields
\[
 E_\mu U_\beta\le u_R,
 \qquad E_\mu X_\beta\le\min\{2,16\chi(u_R)\}.
 \tag{NQ17}
\]

Now retain OC's complete original measure, including exactly the same initial event $A_0$, CR stop $\nu$, target pair prior $\pi_R(x,y)$, predictable restriction $E_k$, actual answered losses, and old retained mass:
\[
 h_\beta(x,y,k)=\mathbf1_{\{k<\nu\}}\mathbf1_{E_k}(L_k-L_{k+1}),
 \qquad j_\beta=\sum_{x,y}\pi_R(x,y)\sum_kh_\beta(x,y,k).
 \tag{NQ18}
\]
The record marginal is $j_\beta\mu(d\beta)$. On exactly OC's original IP-H family, let $1<p<2$, $r=1-1/p$, and $\|\xi\|_{L^p(P_U)}\le B_p$. For every terminal score $0\le Y_\beta\le1$, OC13–14 give $\int j_\beta Y_\beta d\mu\le B_p(E_\mu Y_\beta)^r$. Applying this to $f_\beta,b_\beta,c_\beta,U_\beta,X_\beta/2$ proves
\[
 \boxed{\begin{aligned}
 \int j_\beta f_\beta\,d\mu&\le B_p\delta^r,&
 \int j_\beta b_\beta\,d\mu&\le B_p\delta^r,\\
 \int j_\beta c_\beta\,d\mu&\le B_pu_R^r,&
 \int j_\beta U_\beta\,d\mu&\le B_pu_R^r,\\
 \int j_\beta X_\beta\,d\mu
 &\le2B_p\bigl[\min\{1,8\chi(u_R)\}\bigr]^r.
 \end{aligned}}\tag{NQ19}
\]
These are original completed means; their mass is not normalized to one. There is no substitution of $L_kv_k$ for the actual answered loss in NQ18, no replacement of the conditional label law by the prior, no maximum moved outside a spin expectation except the stated finite observer maximum, and no threshold moved through a weak limit. In particular all these actual terminal responses vanish on the same explicitly assumed $\delta_R\to0$ family. The old $n_{A_0}$ is not changed and no positive lower bound is inferred.

## 5. Which old source sets give legal odd observations

For every prefix of a complete original record,
\[
 S_{1,k}=\{a\}\triangle\{b\}\triangle\partial O_{1,k},\qquad
 S_{2,k}=\partial O_{2,k}.
 \tag{NQ20}
\]
All endpoints of queried odd edges and both physical marks belong to the final exposed core by SP3 and its one-core construction. Thus $S_{i,k}\subset A_\beta$. The root $u_k$ of a queried edge $e_k=\{u_k,v_k\}$ is charged in at least one original color, so $u_k\in A_\beta$; consequently both possible first post-source sets $S_{1,k}$ and $S_{1,k}\triangle\{u_k,v_k\}$ lie in $A_\beta\cup\{v_k\}$. This remains true if some such vertices are isolated in the final graph. It does not say they are all in $D_\beta$.

If $S\subset B$ is even and $a_z\ge0$ is supported on the same $B$, a genuine odd spin probe is $O_{S,a}=\sigma_S\sum_{z\in B}a_z\sigma_z$. Its exact energy and overlap in the free terminal state are
\[
 E_HO_{S,a}^2=V_H(a),\qquad
 E_H(M_wO_{S,a})=\sum_{x,z}w_xa_z g_H(S\triangle\{x,z\})\ge0.
 \tag{NQ21}
\]
For a nonzero probe, its squared normalized overlap $(E_HM_wO_{S,a})^2/[V E_HO_{S,a}^2]$ is at most $\mathscr P_{H,w}(B)/V$, because this probe is measurable on $B$; the zero probe is assigned score zero. It is supported in the actual $D_\beta$ only when all its spin arguments are there; otherwise NQ6's isolated contribution must be retained. NQ21 produces no lower bound on its original completed overlap. The corresponding even ratio in NQ11, and the external source/current marks, are not values of an odd observed spin.

## 6. Exact remaining expression on the original future deleted graphs

Fix a complete original record and a prefix $k$, and freeze $S=S_{1,k}$. Write $H_r=G\setminus F_r$ for its actual graph before query $r$, so $H_\tau=H_\beta$. For $r\ge k$, let $e_r$ be its actual queried edge, $\epsilon_r=\sigma_{u_r}\sigma_{v_r}$, $\gamma_r=E_{H_{r+1}}\epsilon_r$, and $a_r=t/(1+t\gamma_r)$. For random variables $B,T,E$, write $\kappa_H(B,T,E)=E_H[(B-E_HB)(T-E_HT)(E-E_HE)]$. Directly reinsert this one edge using the density $(1+t\epsilon_r)/(1+t\gamma_r)$. The exact covariance difference is
\[
 \begin{aligned}
 C_{H_r}(S;w)-C_{H_{r+1}}(S;w)
 ={}&a_r\kappa_{H_{r+1}}(M_w^2,\sigma_S,\epsilon_r)\\
 &-a_r^2\operatorname{Cov}_{H_{r+1}}(M_w^2,\epsilon_r)
                  \operatorname{Cov}_{H_{r+1}}(\sigma_S,\epsilon_r).
 \end{aligned}\tag{NQ22}
\]
To verify NQ22 for arbitrary bounded $B,T$ and the edge variable $E=\sigma_u\sigma_v$, let $R=(1+tE)/(1+tE_HE)$. Expand $E_H[BTR]-E_H[BR]E_H[TR]$, subtract $\operatorname{Cov}_H(B,T)$, and use $R-1=a_r(E-E_HE)$. The result is $a_r\kappa_H(B,T,E)-a_r^2\operatorname{Cov}_H(B,E)\operatorname{Cov}_H(T,E)$. Here $B=M_w^2,T=\sigma_S$.

Both covariances in the product in NQ22 are nonnegative by GKS. The ordinary actual source-variance loss is exactly
\[
 a_r\operatorname{Cov}_{H_{r+1}}(M_w^2,\epsilon_r)
 =V_{H_r}(w)-V_{H_{r+1}}(w),\qquad
 \sum_{r=k}^{\tau-1}\frac{V_{H_r}(w)-V_{H_{r+1}}(w)}V
 \le\ell_\beta.
 \tag{NQ23}
\]
But the mixed third cumulant in NQ22 is a different quantity. The normalizer remains that of the actual prefix source, which is feasible at $k$:
\[
 \boxed{\quad
 \frac{C_{H_k}(S;w)}{g_{H_k}(S)}
 =\frac{C_{H_\beta}(S;w)}{g_{H_k}(S)}
 +\frac1{g_{H_k}(S)}\sum_{r=k}^{\tau-1}
 \left[a_r\kappa_{H_{r+1}}(M_w^2,\sigma_S,\epsilon_r)
 -a_r^2\operatorname{Cov}_{H_{r+1}}(M_w^2,\epsilon_r)
          \operatorname{Cov}_{H_{r+1}}(\sigma_S,\epsilon_r)\right].
 \quad}\tag{NQ24}
\]
No replacement of $g_{H_k}(S)$ by a final-source correlation is made; the latter may be zero while $C_{H_\beta}(S;w)$ is nonzero. These are the true original future queried edges, unlike FT's auxiliary first-arrival edges, but NQ23 has not bounded the mixed term in NQ24. DSS bounds conditional covariances for a fixed observer and graph; no control of this third cumulant by the ordinary variance loss has been derived here. A source-specific scalar variance transport by itself also supplies no preservation of the boundary product $\sigma_S$ under the change of spin law.

There is a further target-law restriction at precisely the same attempted transfer. For fixed $S,H$, smearing $g_H(S\triangle\{x,y\})$ with the full $w_xw_y$ gives $E_H(M_w^2\sigma_S)$. In the actual NQ18 mean, however, $h_\beta(x,y,k)$, its selector and the retained query-index range depend on the target labels and their CR stopping flags. The source $S_{1,k}$ at a fixed original record and fixed $k$ is unchanged; the selected index and target weight are not independent of each other. That weighted sum cannot be replaced by the unrestricted bulk contraction. NQ22 has a per-target version obtained by replacing $M_w^2$ with $\sigma_x\sigma_y$; its same source normalizer and actual $h$ weights must remain. Neither its weighted mixed-cumulant sum nor the remaining $g_{H_k}(S)^{-1}$-weighted terminal term is paid by NQ19.

This is the unclosed expression in the attempted source-to-odd-observation transfer. The bounds above control actual terminal nonlinear and quadratic response means, but provide no positive mean for FT's $s_\beta^2/[V(s_\beta+r_\beta)]$, no total original prefix-information upper bound, and no removal of RI's inverse source weight. No new sufficient-condition menu or separate research route is added.

## 7. Limits, source scope and contribution boundary

At a fixed actual critical record, all queried sets and observers above are finite. SP's adopted genuine free-box fixed-record passage gives its conditional padding identity and exact budget. Finite-set conditional expectations pass with their actual boundary-pattern probabilities, using the zero-probability extension; finite couplings in fact give positive local spin-pattern probabilities. DSS NQ7 passes first for finite target support on each fixed deleted graph. At fixed real Gaussian scale $R$, $w_R\in\ell^1$, so $M_w$ is bounded and its truncated smearings converge uniformly over spin configurations. Conditional expectation is a contraction; conditional first and second moments and their squared integrals then converge uniformly for each fixed record. The same truncation passes the tilted finite-support log-mgf bound in NQ12, since its Radon–Nikodym weights converge uniformly. No external-field infinite-volume limit is silently changed.

The maximum in NQ3 or NQ15 is finite for each record. NQ5 and NQ16 supply bounded normalized scores, so the original mean bounds and OC domination apply directly in the final law. No expectation of the query lifetime, no uniform growing-record spin inverse, and no new scale selection is required. NQ22–24 are finite sums on each complete record, with $S$ frozen at its specified prefix. They do not assert absolute integrability of their separately expanded weighted mixed-cumulant sums. All $R\to\infty$ statements retain only the explicitly stated original IP-H collapse family.

Fresh own proof readings: ENTRY in full (216 LF), FT in full (247 LF), OC in full (245 LF), SP in full (278 LF), and boundary-prediction-and-screening in full (208 LF). The terminal-information-obstruction note was read only at LF1–49 and LF193–266 for its original-law and hidden-information-lift obstruction; its other sections were not newly fully read. Boundary-screening's source JSON and explicitly labelled self-review were fully read, without reclassifying that self-review as independent. Filename and keyword searches were bounded route screening, not proof reading. No peer proof was adopted; root's report about peer 3.3.4 batch34 is navigation communicated by root, not this author's personal proof reading.

The external input is Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), finite-model conventions, Theorem1.1 and its complete section2 induction/Lemma2.1 proof, and Corollary1.3 including both section3 proofs. These passages were newly read in official HTML. No literal whole-paper or journal-publication verification is asserted. In the displayed explanation after (2.2), the HTML has `cos(2h)` inside a maximum. That intermediate printed comparison is false, e.g. at $g=0,h>0$; the required derivative sign on the preceding line follows immediately from $|g-h|\le g+h$ and monotonicity of cosh on $[0,\infty)$. The finite theorem and the corollary used here need only that elementary valid comparison. The old GKS/FKG inputs keep their established ancestry; no general higher-Ursell, Gaussian Markov, inverse-M or all-real conformal theorem is imported.

The author derived the one-endpoint maximum padding bound, the fixed-graph DSS covariance estimate, NQ18–24's actual-law bookkeeping and the remaining graph/source/target obstruction. Root independently proposed the full bounded-boundary-test interpretation, the sharper parity bound and a squared-response extension using subGaussian tails. The author checked these and supplied NQ12–19, using the same DSS input and explicit constants; both author and root identified the DSS route to the log-mgf. Root's guidance and checks are author contributions, not nonauthor review. Another collaborator was separately testing possible direct graph-transfer bounds; no result from that test is a premise here.

No simulation, symbolic enumeration, mathematical checker or remote/canonical mutation was performed. These written candidates and their source ledger must undergo complete independent nonauthor review before any adoption. The requested positive original capture and original O1–O5 remain open.
