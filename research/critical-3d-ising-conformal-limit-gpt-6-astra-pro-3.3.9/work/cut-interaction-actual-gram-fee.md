# A cut-interaction fee for the original actual Gram mass

Unit **Ising 3.3.9**. Mathematical author: **/root/repeated_sector_bounds**. Date: **2026-10-12 UTC**. Candidate **CIG-author-v1**. This is an author-frozen manuscript, with zero independent mathematical review votes at the exact freeze recorded in the companion identity file. Root supplied the goal of improving or calibrating the small-boundary mechanism, but supplied no formula, proof step or proposed repair. Another agent supplied only the old-source reading scope recorded in Section 8.

## 1. Candidate outcome and its exact scope

There are two finite statements.

First, keep the original zero-field ferromagnet, source, observation rates, complete sourced-plus-vacuum current law and initial Gram probability. For a deterministic vertex set \(C\), put a charge at both endpoints of each edge crossing its cut:
\[
 b_C(v)=\sum_{\substack{e\in\delta C\\v\in e}}J_e,\qquad
 K_C=\sum_iq_i\left(\sum_vG_0(i,v)b_C(v)\right)^2.
 \tag{CIG1}
\]
For every \(p\ge1\) and \(t\ge0\), the candidate estimate is
\[
 E_{P_t}R_C^p\le
 \exp\!\left(\frac{p(p-1)}2\,tK_C\right).
 \tag{CIG2}
\]
Consequently, on one and the same original actual output,
\[
 N_{CD}(t)\le e^{3t(K_C+K_D)},\qquad
 \mathcal L(t)\le E_{\Pi_0}e^{3t(K_C+K_D)}.
 \tag{CIG3}
\]
Here the auxiliary cut model is used only to estimate an observation density ratio. No auxiliary current probability, Gram normalization or rate prescription is substituted into CIG3. The new right-hand side is an explicit sufficient fee, not a generally paid quantity.

Second, the earlier CBG sufficient fee involving the square of the number of complementary boundary vertices cannot be uniformly paid even on a concrete three-dimensional finite class. There are nearest-neighbor free cubic boxes, fixed positive coupling, full positive Gaussian source and their exact finite proportional adapted rates for which
\[
 E_{\Pi_0}\exp\!\left[(26\rho t+4\rho^2t^2)
       \{r(C)^2+r(D)^2\}\right]\longrightarrow\infty
 \quad\text{for every fixed }t>0.
 \tag{CIG4}
\]
This is a divergence of a sufficient upper-bound fee, **not a divergence of \(\mathcal L(t)\)**. The finite calibration uses its own explicitly defined original finite \(\lambda_L\). It does not identify that constant with the original infinite critical normalization \(\lambda_R\).

Neither statement pays the general joint Gram mass or moving fourth tensor in the original three-dimensional critical problem. The original all-real-Schwartz, no-subsequence non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 2. Original finite experiment and Gram law

Let \(G=(V,E)\) be a finite loopless graph with finite pair couplings \(J_e\ge0\), at free zero field. Set
\[
 G_0(i,j)=E_0\sigma_i\sigma_j,\quad
 F_k=\sum_xw_xG_0(x,k),\quad
 f_k=\sqrt{q_k}F_k,\quad
 A=\sqrt Q\,G_0\sqrt Q,\quad
 \rho=\|A\|_{\mathrm{op}},\quad Q=\operatorname{diag}(q_i).
 \tag{CIG5}
\]
The full original source \(w\ge0\) and all original fixed rates \(q_i\ge0\) are kept. The adapted class has \(q_iF_i\le w_i\); a spectral cap is stated separately whenever a source-free observed block could occur. The estimates CIG1–3 themselves use the actual finite \(G_0,Q\) and need no adaptation assumption. In the calibration below every source and rate is strictly positive and adaptation implies \(\rho\le1\).

For every induced free domain \(U\), use the same rates to define
\[
 \zeta_U(z)=E_{U,0}\exp\!\left(\sum_{i\in U}\sqrt{q_i}z_i\sigma_i\right),
 \qquad R_C(z)=\frac{\zeta_{V\setminus C}(z)}{\zeta_V(z)},\qquad
 \zeta_\varnothing=1.
\]
The original actual experiment is
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad z(t)=ts+W(t),\qquad
 h_i(t)=\sqrt{q_i}z_i(t)=tq_i\sigma_i+\sqrt{tq_i}Z_i.
 \tag{CIG6}
\]
One original spin sample supplies every signal coordinate, and \(W\) is independent standard Brownian motion. Its endpoint law is \(P_t\). The folded amplitude/sign experiment, if used, is the pushforward of this same output and is not changed here.

For completeness, the original current law is the RP/CBG law. Write
\[
 Z_U(0)=2^{-|U|}\sum_{\sigma_U}\exp\!\left(\sum_{e\subset U}J_e\sigma_e\right),
 \qquad a_C=\frac{Z_{V\setminus C}(0)}{Z_V(0)}.
\]
Let \(W_{xk}(C)\) be the sum of two-current weights on \(C\), with sources
\((\{x\}\triangle\{k\},\varnothing)\), whose positive union is connected on all of \(C\) and contains the marked endpoints. Every current weight is \(\prod_eJ_e^{n_e}/n_e!\). Then
\[
 \widehat Q_{xk}(C)=W_{xk}(C)a_C^2,\qquad
 \sum_C\widehat Q_{xk}(C)=G_0(x,k),\qquad
 Q_k(C)=\frac{\sum_xw_x\widehat Q_{xk}(C)}{F_k}.
 \tag{CIG7}
\]
Only positive \(F_k\) is normalized. When \(x=k\), parity cancels but the marked root is retained. Every supported component contains its root and is connected. This is the original sourced-plus-vacuum component, not a single-current or support-FKG substitute.

Extend complement correlations by zero, and put
\[
 B_C=\sqrt Q\,(G_0-G^{V\setminus C}_0)\sqrt Q,\qquad
 g_k(C,D)=\langle B_C,B_D\rangle_{\mathrm{HS}},
\]
\[
 T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\mathrm{HS}}^2,\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{CIG8}
\]
These are the existing full ordered tensor and initial Gram identity; they are not claimed as new. In particular \(g_k\) occurs to the first power. Domain monotonicity gives entrywise \(0\le B_C\le A\); this is not a claimed Loewner ordering between full and deleted covariances. At an active root \(f_k>0\), both holes contain \(k\), so \(g_k(C,D)\ge q_k^2>0\). Thus \(\Pi_0\) is the original probability whenever there is an active root. A zero raw channel is never normalized.

Define \(N_{CD}(t)=E_{P_t}R_C^2R_D^2\) and \(\mathcal L(t)=E_{\Pi_0}N_{CD}(t)\). If \(p_t\) is the actual density and \(p^0_{C,t}\) has the induced-complement signal and pure noise on the deleted coordinates, then with \(M_C=\sum_{i\in C}q_i\),
\[
 N_{CD}(t)=e^{-t(M_C+M_D)}
   \int\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
 \tag{CIG9}
\]
The third inverse power remains present. It follows directly from
\(p^0_{C,t}/p_t=e^{tM_C/2}R_C\). Nothing below drops this normalizer or replaces the common output by two independent outputs.

## 3. A named cut prior, without changing the target law

Fix an arbitrary deterministic \(C\subseteq V\). It need not be connected or current-supported. Let \(\mu^{\mathrm{cut},C}\) be the zero-field prior on all of \(V\) obtained by setting exactly the crossing couplings \(J_e\), \(e\in\delta C\), to zero. All other physical couplings, all vertices, and every rate remain unchanged. This explicitly named auxiliary prior factorizes as
\(\mu_{C,0}\otimes\mu_{V\setminus C,0}\).

It has the same deterministic signal norm \(\sum_iq_i\) as the full prior. Its observation density \(p^{\mathrm{cut},C}_t\) therefore satisfies the exact identity
\[
 \ell_C(t,z):=\frac{p^{\mathrm{cut},C}_t(z)}{p_t(z)}
   =\frac{\zeta_C(z_C)\zeta_{V\setminus C}(z_{V\setminus C})}
          {\zeta_V(z)}
   =\zeta_C(z_C)R_C(z).
 \tag{CIG10}
\]
Indeed both full-signal densities relative to the same Brownian Gaussian endpoint density contain the factor \(e^{-t\sum_iq_i/2}\), which cancels. This auxiliary density is different from the deleted-noise density in CIG9: all spins in \(C\) are still observed under the cut comparator.

The free zero-field law on \(C\) is invariant under global spin flip, hence its mean is zero. Jensen gives \(\zeta_C(z_C)\ge1\) for every real \(z_C\), including arbitrary mixed signs. Consequently,
\[
 0<R_C(z)\le\ell_C(t,z).
 \tag{CIG11}
\]
No pointwise bound on the ratio of the full and cut spin priors is used.

## 4. A uniform posterior score bound from the actual crossing strengths

Interpolate only the crossing couplings by \(\theta J_e\), \(0\le\theta\le1\), and call the resulting ferromagnet \(\mu_\theta\). Keep arbitrary fixed real observation fields \(h_i=\sqrt{q_i}z_i\). For each crossing edge \(e=uv\), both functions
\[
 \sigma_u+\sigma_v+\sigma_u\sigma_v,\qquad
 \sigma_u+\sigma_v-\sigma_u\sigma_v
\]
are coordinatewise increasing: each nonzero coordinate increment is \(2(1\pm\sigma_{\mathrm{other}})\ge0\). FKG with the increasing spin \(\sigma_i\) therefore gives
\[
 |\operatorname{Cov}_{\theta,h}(\sigma_i,\sigma_u\sigma_v)|
 \le
 \operatorname{Cov}_{\theta,h}(\sigma_i,\sigma_u)
 +\operatorname{Cov}_{\theta,h}(\sigma_i,\sigma_v)
 \le G_0(i,u)+G_0(i,v).
 \tag{CIG12}
\]
The second inequality is the existing Ding–Song–Sun arbitrary-field covariance cap followed by zero-field GKS monotonicity in the couplings. It applies to \(\mu_\theta\), since its couplings are nonnegative and bounded by the original couplings. FKG and the covariance cap include \(i=u\) or \(i=v\); no disjointness assumption has been inserted. This elementary FKG consequence is not claimed as a new general correlation inequality.

Differentiation of the finite posterior partition function yields
\[
 \partial_\theta E_{\theta,h}\sigma_i
  =\sum_{e=uv\in\delta C}
      J_e\operatorname{Cov}_{\theta,h}(\sigma_i,\sigma_u\sigma_v).
\]
Integrating its absolute bound from zero to one and multiplying by the original \(\sqrt{q_i}\) gives
\[
 |E_{\mathrm{cut},h}s_i-E_{\mathrm{full},h}s_i|
 \le \sqrt{q_i}\sum_vG_0(i,v)b_C(v),\qquad
 \|m_{\mathrm{cut}}(z)-m_{\mathrm{full}}(z)\|^2\le K_C.
 \tag{CIG13}
\]
This holds uniformly for every real observation vector and every time. It has no inverse rate and remains valid at zero-rate coordinates. All \(G_0,q_i,b_C\) on the right are those of the original full model and its original cut strengths, not values recomputed under the auxiliary prior.

There are useful deterministic comparisons:
\[
 K_C=b_C^{\mathsf T}G_0QG_0b_C
       \le \rho\, b_C^{\mathsf T}G_0b_C
       \le \rho\left(\sum_vb_C(v)\right)^2
       =4\rho\left(\sum_{e\in\delta C}J_e\right)^2.
 \tag{CIG14}
\]
For the first inequality, \(G_0^{1/2}QG_0^{1/2}\) has the same nonzero eigenvalues as \(A=\sqrt QG_0\sqrt Q\), so it is bounded by \(\rho I\); sandwich it by \(G_0^{1/2}\). The second uses \(b_C\ge0\) and \(0\le G_0(i,j)\le1\). This is a valid deterministic matrix inequality for the zero-field correlation matrix. It does not assert a posterior domain Loewner order.

In particular, for any fixed finite model in which the cut strengths tend to zero and the rates remain fixed, \(K_C\) tends to zero. The exact expression retains both the coupling strengths and their propagation by the original two-point function.

## 5. Actual likelihood moments and the original Gram average

We give the likelihood step in the original actual filtration. For any finite prior on the constant-norm signal \(s\), its likelihood relative to Brownian noise at time \(t\) is
\[
 L_\mu(t,z)=E_\mu\exp(s\cdot z-t\|s\|^2/2).
\]
Its posterior mean is \(m_\mu(t,z)=\nabla_z\log L_\mu(t,z)\). Differentiating this finite mixture and applying Itô gives
\[
 d\log L_\mu=m_\mu\cdot dz-\tfrac12\|m_\mu\|^2dt.
\]
Under the original full output, \(dz=m_{\mathrm{full}}dt+dW^{\mathrm{full}}\), where \(W^{\mathrm{full}}\) is the actual innovation Brownian motion. Subtract the cut and full identities. With
\(\Delta=m_{\mathrm{cut}}-m_{\mathrm{full}}\), the exact likelihood-ratio equation is
\[
 d\log\ell_C=\Delta\cdot dW^{\mathrm{full}}
                      -\tfrac12\|\Delta\|^2dt,\qquad \ell_C(0)=1.
 \tag{CIG15}
\]
This is the standard same-channel likelihood calculation already used in CBG, specialized to two normalized full-signal priors and the actual full comparator. It is not a reference-Gaussian expectation substituted for the original output.

By CIG13, the bracket is at most \(tK_C\). Thus, for \(p\ge1\),
\[
 \ell_C(t)^p
  =\mathcal E\!\left(p\int_0^t\Delta\cdot dW^{\mathrm{full}}\right)
    \exp\!\left(\frac{p(p-1)}2\int_0^t\|\Delta\|^2ds\right).
 \tag{CIG16}
\]
The stochastic exponential has expectation one: the integrand is uniformly bounded in this finite model, so Novikov applies on every finite time interval. Its nonnegativity and the deterministic bracket bound imply
\[
 E_{P_t}\ell_C^p\le
       e^{p(p-1)tK_C/2}.
\]
Combining with CIG11 proves CIG2. At \(p=1\), this only asserts \(E R_C\le1\), consistent with the sharper elementary identity \(E R_C=e^{-tM_C/2}\).

Now use Cauchy–Schwarz **under the same \(P_t\)**:
\[
 E_{P_t}R_C^2R_D^2
 \le(E_{P_t}R_C^4)^{1/2}(E_{P_t}R_D^4)^{1/2}
 \le e^{3t(K_C+K_D)}.
 \tag{CIG17}
\]
Finally average this pointwise-in-components estimate under the unchanged original \(\Pi_0\) in CIG8. This proves CIG3. If all crossing strengths vanish, \(K_C=0\) and \(R_C=1/\zeta_C\le1\), as expected. Empty and full deletion sets are included. When no active root exists, the fixed-set estimates still hold and the raw tensor channel is zero; no normalized \(\Pi_0\) is invented.

For the original Gaussian proportional rate form, the exact candidate fee would be
\[
 q_i=\frac{w_R(i)}{\lambda_R}
 \quad\Longrightarrow\quad
 K_C=\frac1{\lambda_R}\sum_iw_R(i)
          \left(\sum_vG_0(i,v)b_C(v)\right)^2.
 \tag{CIG18}
\]
For uniform nearest-neighbor strength \(J\) in dimension three,
\(b_C(v)=J\,d_{\delta C}(v)\) with \(0\le d_{\delta C}(v)\le6\). This identifies the original quantity to be paid; it proves neither its \(\Pi_0\) exponential moment nor the infinite-volume passage of the required Gram average. No value or conjectural critical exponent is used to fill this gap.

## 6. A three-dimensional calibration of the old squared-boundary fee

Fix any finite \(J>0\). Let \(L\ge4\) be even, let
\[
 V_L=\{-L/2,\ldots,L/2-1\}^3,\qquad n=L^3,
\]
and use all nearest-neighbor edges inside this box, at coupling \(J\), with free boundary. Take the full positive source and its exact finite proportional prescription
\[
 w_x=e^{-|x|^2/(2L^2)},\qquad
 F_i=\sum_xw_xG_0(i,x),\qquad
 \lambda_L=\max_iF_i,\qquad q_i=w_i/\lambda_L.
 \tag{CIG19}
\]
Write \(c=e^{-3/2}\). The rough bound \(c\le w_x\le1\) is uniform and sufficient. In particular \(c\le F_i\le n\), \(c\le\lambda_L\le n\), \(c/n\le q_i\le1/c\), and \(q_iF_i\le w_i\).

The weighted Schur bound proves \(\rho\le1\): for the positive vector \(u_i=w_i/\sqrt{q_i}\),
\((Au)_i=\sqrt{q_i}F_i\le u_i\). A useful lower bound is
\[
 \rho\ge c/\sqrt n.
 \tag{CIG20}
\]
Indeed, if \(\chi_{\max}=\max_i\sum_jG_0(i,j)\), then
\(\lambda_L\le\chi_{\max}\), and entrywise
\(A\ge(c/\lambda_L)G_0\). Monotonicity of the Perron root of nonnegative matrices gives
\(\rho\ge(c/\lambda_L)\|G_0\|_{\mathrm{op}}\).
The largest row of \(G_0\) has Euclidean norm at least \(\chi_{\max}/\sqrt n\); symmetry implies that this norm is at most \(\|G_0\|_{\mathrm{op}}\). This proves CIG20 without any susceptibility or critical-exponent input.

### 6.1 A connected current-supported set with a macroscopic physical boundary

Let
\[
 C_L=
 \{(x,y,z)\in V_L:x\text{ even},\ (y,z)\ne(1,0)\}
 \cup
 \{(x,0,0)\in V_L:x\text{ odd}\}.
 \tag{CIG21}
\]
Every even-\(x\) plane is a square grid with one vertex removed and remains connected for \(L\ge4\). The line \((y,z)=(0,0)\) belongs to \(C_L\) at every \(x\) and joins all these planes. Thus \(C_L\) is connected and has exactly \(n/2\) vertices.

Every vertex in its complement has a neighbor in \(C_L\). In an odd-\(x\) plane, a complement vertex with \((y,z)\ne(1,0)\) sees a neighboring even plane at the same \((y,z)\), unless it was already the included spine vertex. The exceptional \((y,z)=(1,0)\) sees the spine at \((0,0)\) inside its own plane. The missing point of each even plane also sees that spine. At either free \(x\)-boundary there remains an adjacent plane of the opposite parity. Consequently
\[
 r(C_L)=|\{v\notin C_L:v\sim C_L\}|=n/2.
 \tag{CIG22}
\]
Every vertex inside \(C_L\) also has a complement neighbor: nonspine points in even planes see an odd plane; even-plane spine points see their removed point; odd-plane spine points see \((1,0)\). This latter property is recorded for the geometry only and is not needed in the lower bound below.

### 6.2 An explicit original current atom

Fix \(k\in C_L\) and select the repeated endpoint \(x=k\) in the original source mixture. Put current number \(2\) on each edge of a spanning tree of \(C_L\) in the first current, and put zero on all other edges in both currents. Both currents then have empty odd source and their union connects all of \(C_L\), with the marked root retained. With
\[
 \eta_J=\min(1,J^2/2)>0,\qquad
 a_J=|\log\eta_J|,\qquad h_J=a_J+6J,
\]
its weight is at least \(\eta_J^{|C_L|-1}\ge e^{-a_Jn}\).
Also \(Z_{V_L}(0)\le e^{J|E|}\le e^{3Jn}\), while
\(Z_{V_L\setminus C_L}(0)\ge1\) by Jensen under independent fair spins. Therefore the original normalized current law satisfies
\[
 Q_k(C_L)\ge \frac{w_k}{F_k}
     \eta_J^{|C_L|-1}
     \left(\frac{Z_{V_L\setminus C_L}(0)}{Z_{V_L}(0)}\right)^2
 \ge\frac cn e^{-h_Jn}.
 \tag{CIG23}
\]
This is a positive atom in the exact finite two-current law CIG7. No limit of support indicators, finite-energy density shorthand or auxiliary current measure is used.

### 6.3 Its original Gram probability is only exponentially small

At this root,
\[
 f_k^2=q_kF_k^2\ge c^3/n,\qquad
 g_k(C_L,C_L)=\|B_{C_L}\|_{\mathrm{HS}}^2\ge q_k^2\ge c^2/n^2.
\]
For the original normalizer,
\[
 \sum_kf_k^2\le\sum_kw_kF_k\le\left(\sum_kw_k\right)^2\le n^2.
\]
Entrywise \(0\le E_{Q_k}B_C\le A\), while positivity of \(A\) and \(\rho\le1\) give
\[
 \|E_{Q_k}B_C\|_{\mathrm{HS}}^2\le\|A\|_{\mathrm{HS}}^2
 \le \rho\,\operatorname{tr}A\le\sum_iq_i\le n/c.
\]
Hence \(0<T_0\le4n^3/c\), and CIG8 and CIG23 yield
\[
 \Pi_0(k,C_L,C_L)
 \ge c^8n^{-8}e^{-2h_Jn}.
 \tag{CIG24}
\]
The lower bound includes the actual \(4f_k^2g_k/T_0\) factor and both independent original component factors at the same root. In particular it is not an unweighted current probability being presented as a Gram atom.

The CBG right-hand side at this atom is at least
\[
 \begin{split}
 E_{\Pi_0}e^{(26\rho t+4\rho^2t^2)(r(C)^2+r(D)^2)}
 &\ge c^8n^{-8}
       \exp\!\left[13ct\,n^{3/2}-2h_Jn\right]\\
 &\longrightarrow\infty\qquad(t>0\text{ fixed}).
 \end{split}
 \tag{CIG25}
\]
Here \(r(C_L)^2+r(C_L)^2=n^2/2\) and CIG20 supplies the lower bound on \(\rho\); discarding the nonnegative \(t^2\) term is legitimate. This proves CIG4.

The construction works for every fixed positive finite \(J\); one may choose whatever critical pair strength the original lattice model prescribes without using a critical fact in this finite proof. The conclusion still concerns the displayed finite prescription CIG19. It does **not** identify finite and infinite \(\lambda\)'s, prove a lower bound for the actual observation integral, or show that the new \(K_C\) fee is paid or unpayable in the original critical model.

## 7. Candidate mechanism and exact remaining work

Subject to independent review, CIG2–3 provide a coupling-sensitive sufficient fee for the exact original actual average. Its direct rate dependence is the original quadratic quantity CIG1 or CIG18. Compared with a count of boundary vertices, it registers small crossing interactions and keeps the observation weighting after correlation propagation. No claim is made that it uniformly improves the CBG fee for every graph.

CIG25 shows why merely bounding a physical boundary count through its original current probability cannot pay the previously displayed squared-boundary exponential moment uniformly in the stated three-dimensional finite adapted class. Exponentially unlikely components can still dominate that sufficient fee. This conclusion does not require and does not imply that they dominate the actual Gram mass.

The unpaid item for the new mechanism is exactly
\[
 E_{\Pi_0}\exp[3t(K_C+K_D)]
\]
under the original normalization, with the required limits if it is to be used in the original model. A bound for \(E_{Q_k}K_C\), a separate component moment, an auxiliary cut-current probability, or two independent observation outputs would not by itself pay this item. No estimate for the moving \(H\)-dependent fourth tensor is supplied.

## 8. Sources, attribution and actual reading scope at the author freeze

1. **CBG is a closed prior chain and is not rewritten here.** Main: cycle-boundary-actual-gram-payment.md, SHA256 ba2d3fe04566f29ca374e9cb37404d389b65c54330658861a29f5800c4f2f557, Git blob bde1cdc0f940c7e8faa743e17df7ffb720faab12. Its designated full review is 9525d08c3836231271b271d5716adcbde83df9efb9f24a69e08bf5cf9d6cb19b / a8880532d5a7bee1ead7c2db1531342a30af9765; the actual author acceptance is 94d895da6385a48c1da95cc0da2fd7d65a9654748e0eb304896a43b3a640371d / 156a12ba64599da48bd16e50fb6a490df7545eb1. This agent wrote and fully read its main, fully read the final review and then fully read the acceptance. For the current argument, main 1–170 has additionally been reread. CBG1–5 supply the preserved original-law interface; CBG7 and CBG8 supply the stated finite covariance comparison and its earlier interpretation; CBG's actual conditional likelihood calculation is credited as the stochastic predecessor; CBG21 supplies the precise old fee used in CIG4 and CIG25. The root reviewer of CBG did not thereby review this new checkpoint.

2. **Ding–Song–Sun, Corollary 1.3**, official primary [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), is the arbitrary-field covariance input to CIG12. Before the CBG freeze this agent directly opened the rendered model/pin conventions, Theorem 1.1, Corollary 1.3 and adjoining remarks, rendered lines 48–81, and separately verified the author names Jian Ding, Jian Song and Rongfeng Sun. That is a direct reading of the precise cited statements and model conventions, not a complete audit of the paper's proof. The new algebra also uses ordinary finite ferromagnetic FKG and zero-field GKS monotonicity.

3. **RP, GL and the earlier actual likelihood/Gram interface** remain earlier results. Their complete sources and this agent's actual reading scopes are recorded in the unchanged CBG author-freeze ledger. CIG7–9 use the established RP original current and Gram identities; they are not new claims of priority. This checkpoint does not make a new review vote for any of those ancestors.

4. **APM9–11** in actual-pair-mass-obstruction-v3.md have been fully read in their prior chain and freshly reread at lines 115–178 for this followup. They concern a common-deletion observation lower bound and a fixed-pair comparison under a bounded interaction change that leaves both induced exterior laws unchanged. In particular APM11 gives an \(e^{\pm6H}\) fixed-pair density comparison for added couplings of total strength \(H\), with no comparison of the two models' \(Q_k,\Pi_0,T_0\). The present cut likelihood is a separately normalized full-signal comparator used under the original actual output; CIG13–17 use a time-dependent posterior-score cost and do not transport any Gram law between models. The general idea of comparing actual density quotients is not presented as new.

5. **KH and source search.** The older KH main cached as peer_joint_upstream/mass-truncation-kernel-obstruction.md, Git blob 1ef076b7b482cf292b887e88fffdd1e751031a5e, and its complete review were read during the APM source correction and later CBG work. Main lines 175–283 have additionally been reread for this followup, including the exact original repeated-root current support and the old small-Gram-weight qualification. Its weak-link restoration and partition-ratio control provide a nearby perturbation precedent, used there for a fixed-pair lower-bound obstruction rather than the original joint upper bound above. A bounded textual search of the available peer joint, ALB, FC47, two-terminal reference and own unit work files did not locate CIG1–17 verbatim or an asserted equivalent theorem. That search is not a statement that the whole repository or literature contains no such result.

6. **Role boundary.** /root/source_split_review reported only that in its personally read GMR/KH/RP/OGM range it had not seen this same cut-prior/common-output/time-times-coupling-square payment; it identified the old KH perturbation scope. It did not read this argument while it was forming, provide any proof step, or review it. Its current component-moment task remains separate. Root likewise supplied no mathematical formation step for CIG1–25. Any later full review must begin from an exact newly frozen version and record the reviewer's own actual source reading.

The earlier provisional checkpoint is preserved separately. This main and its source identities are frozen in the companion author-freeze record; the author freeze supplies zero independent reviews. No repository, peer file, existing frozen object or remote object is modified by writing these new scratch objects.
