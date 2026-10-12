# Gaussian source domain response and a spatial reveal error

Unit **Ising 3.3.6**. Batch **25 candidate**, 2026-10-12 UTC. Development: /root/peer_survey_recent and /root. The original non-Gaussian conformal-limit problem remains open.

## 1. Result and retained source

Keep the prescribed critical free state \(\mu_0\) on \(\mathbb Z^3\), at the original nearest-neighbor coupling \(\beta_c\). At each fixed real \(R\ge1\), retain
\[
 w(x)=e^{-|x|_2^2/(2R^2)},\quad X=\sum_xw(x)\sigma_x,\quad
 W=\sum_xw(x),\quad C=E_0X^2,\quad q_R=C/W^2,
\]
\[
 Z(h)=E_0e^{hX},\quad d\mu_h=Z(h)^{-1}e^{hX}d\mu_0,\quad
 M(h)=E_hX,\quad C(h)=\operatorname{Var}_{\mu_h}X,\quad
 \delta=\frac{3C^2-E_0X^4}{2C^2}.
 \tag{GS1}
\]
Every source sum retains the Gaussian tail. In particular \(|X|\le W<\infty\), \(C>0\), and every derivative below is an ordinary derivative of this bounded-source transform. The physical site field is \(hw(x)\). There is no homogeneous positive lower bound on these fields and no assumption that the critical susceptibility is finite.

For two independent actual \(\mu_h\) replicas define the disagreement domain \(D\) as in Section 2. Its law is \(\rho_h\). Let \(F(D)\) be the free zero-field \(2\beta_c\) source variance on \(D\), and let \(T_h(D)\) be the actual conditional mean of the complementary source. The familiar duplicate-variable argument gives
\[
 C(h)=2E_{\rho_h}F,\qquad
 -C'(h)=4A(h),\qquad
 A(h):=-\operatorname{Cov}_{\rho_h}(F,T_h)\ge0.
 \tag{GS2}
\]
The scalar sign and finite domain mechanism are classical. The new quantitative statement here controls the part of this covariance missed by revealing only \(D\cap B_L\), in the original Gaussian normalization.

Write \(B_L=[-L,L]^3\cap\mathbb Z^3\) for integer \(L\). For integers \(1\le m<L\), let \(a_{m,L}\) be the probability, in the original **zero-field ordinary two-replica colored-FK law**, that a disagreement-blue cluster from \(B_m\) reaches the inner vertex boundary of \(B_L\). The coin parameter is \(1-e^{-4\beta_c}\). No source-current tilt enters this probability. Put
\[
 \Theta(a,u)=
 \exp\!\left[-\bigl(\sqrt{\log(1/a)}-u\bigr)_+^2\right],
 \quad 0<a\le1;\qquad \Theta(0,u)=0,
\]
\[
 C_m=E_0\left(\sum_{x\in B_m}w(x)\sigma_x\right)^2,\qquad
 e_{m,L}(u)=\frac{C-C_m}{2C}
              +\frac{\sqrt3}{2}\Theta(a_{m,L},u)^{1/2}.
 \tag{GS3}
\]
Here \(C_m\) uses the original full-lattice zero-field state, not a free isolated cube.

Let \(\mathscr D_L=\sigma(D\cap B_L)\), and define
\[
 A_L(h)=
 -\operatorname{Cov}_{\rho_h}
       \bigl(E_{\rho_h}(F\mid\mathscr D_L),
             E_{\rho_h}(T_h\mid\mathscr D_L)\bigr).
 \tag{GS4}
\]
Then, for every fixed \(R\), \(u\ge0\), and \(0\le v\le u\),
\[
 \boxed{\quad
 0\le \frac{4[A(v/\sqrt C)-A_L(v/\sqrt C)]}{C^{3/2}}
 \le2\sqrt2\left(\frac{15e_{m,L}(u)}8\right)^{1/4}.
 \quad}
 \tag{GS5}
\]
There is no inverse power of \(q_R\) in GS5. Moreover,
\[
 \frac{C-C_m}{2C}\le
 2\sqrt2\,e^{-m^2/(4R^2)}.
 \tag{GS6}
\]
Thus a specified original zero-field blue-cluster boundary probability pays an explicit spatial reveal error at bounded normalized fields. The proved qualitative nonpercolation gives \(a_{m,L}\to0\) for each fixed \(m\). It gives no rate when \(m\) grows with \(R\), and no useful estimate of the required ratio \(L/R\). That moving-scale geometry remains an input to be obtained.

## 2. Actual domain law and its conditional sectors

Write
\[
 q_x=\frac{\sigma_x-\sigma'_x}{2},\quad
 t_x=\frac{\sigma_x+\sigma'_x}{2},\quad
 D=\{x:q_x\ne0\},\quad
 Q=\sum_xw(x)q_x,\quad T=\sum_xw(x)t_x .
 \tag{GS7}
\]
The symbol \(q_x\) is a rotated spin, distinct from the scalar \(q_R\). Denote the ordinary product \(\mu_h\otimes\mu_h\) by \(P_h\), retaining the same notation after the local blue coins are appended. There is no root conditioning or hidden endpoint weighting.

On a finite graph \(H\), use normalized spin partitions
\(Z_H(J,\mathbf h)=2^{-|H|}\sum_\sigma
e^{\sum_eJ_e\sigma_e+\sum_xh_x\sigma_x}\).
The exact finite domain probability is
\[
 \rho_{H,h}(D)=
 \frac{2^{-|H|}Z_D(2J,0)
                  Z_{H\setminus D}(2J,2hw)}
      {Z_H(J,hw)^2}.
 \tag{GS8}
\]
It follows by substituting the four possible pairs \((q_x,t_x)\). Each internal edge contributes \(2J_e(q_xq_y+t_xt_y)\), and each site field contributes \(2hw(x)t_x\). Conditional on \(D\), the two finite sectors are independent. Raw, unnormalized spin partitions would omit the displayed factor \(2^{-|H|}\).

The normalized domain partition satisfies the log-supermodular set inequality at nonnegative fields. This is the classical Lebowitz domain lemma, with the explicit set proof retained in P337 CC8–9 and DR4: expand the interactions and fields of each exclusive set into polynomials with nonnegative monomial coefficients on the intersection; use GKS there; then restore the nonnegative edges between the exclusive sets. Powers of two cancel by cardinality additivity. Apply the inequality to both factors in GS8. The domain law and every fixed membership-pinned law are FKG. These inequalities pass to arbitrary finite cylinder tests under the actual critical bounded-source limit.

The infinite conditional law requires a separate argument. At zero field, the already paid original colored-FK theorem gives no infinite cluster of either type. For an arbitrary finite monomial \(\prod_xq_x^{n_x}\), let \(S\) be its used vertices and \(O\subseteq S\) the vertices of odd multiplicity. Its finite conditional expectation is zero if any used vertex is missing from \(D\); otherwise it is the free \(2\beta_c\) spin moment with parity set \(O\). An odd \(|O|\) has zero expectation. Empty \(O\) gives exactly the membership indicator, including all positive even powers. For even nonempty \(O\), the expectation is the FK event that every cluster intersects \(O\) evenly.

Use the existing query-bridge finite boundary coupling on a larger induced \(D\): explore all upper FK clusters meeting an inner boundary, couple the inner free law monotonically below, and use identical remaining draws behind the closed explored cut. A marked partition can differ only if a used root reaches that boundary in the upper graph. Average this finite comparison against the actual zero-field domain law. At fixed inner box the root-to-boundary event is local; first take the outer free-box limit. The error then tends to zero as the inner box grows, by the already proved zero-field typed-blue nonpercolation. Each bounded \(D,t\) cylinder may be inserted in the same comparison, with its supremum norm multiplying the error.

Free zero-field moments on every deterministic induced \(D\) have consistent exhaustion limits by GKS for even moments and spin symmetry for odd moments. The preceding monomial argument therefore identifies the complete conditional \(q\) law given \((D,t)\) with this free \(2\beta_c\) state. Monomials span all functions of finitely many coordinates in \(\{-1,0,1\}\), so this identifies the full countable conditional law. At zero field, flipping the second original replica interchanges \(q\) and \(t\); the same proof identifies the complementary sector and their conditional independence. No uniqueness of the \(2\beta_c\) Ising model on a deterministic or random domain has been assumed.

Now keep \(R,h\) fixed. The actual two-replica density against the zero-field pair is
\[
 \mathcal L_h=\frac{e^{2hT}}{Z(h)^2}.
 \tag{GS9}
\]
It is bounded, strictly positive, and depends only on \(t\). Consequently the conditional \(q\) law just proved is unchanged. The actual complementary sector is the bounded source tilt, by \(e^{2h\sum_{D^c}wt}\), of its identified free zero-field state. This transform also is the limit of the corresponding finite induced free-domain source transforms: fix the summable source first, approximate its deterministic tail uniformly, and then exhaust the free domain. In particular,
\[
 F(D)=\left\langle\left(\sum_{x\in D}w(x)s_x\right)^2
                    \right\rangle_{D,2\beta_c,0}^{\mathrm f},
 \quad
 T_h(D)=
 \frac{\left\langle
       (\sum_{x\in D^c}w(x)s_x)e^{2h\sum_{x\in D^c}w(x)s_x}
       \right\rangle_{D^c,2\beta_c,0}^{\mathrm f}}
      {\left\langle e^{2h\sum_{x\in D^c}w(x)s_x}
       \right\rangle_{D^c,2\beta_c,0}^{\mathrm f}} .
 \tag{GS10}
\]
Empty sectors have value zero. These are bounded-source transforms in specified states; no infinite partition-function quotient is defined.

The bounds \(0\le F\le W^2\) and \(0\le T_h\le W\) hold. GKS and the nonnegative weights make \(F\) increasing and \(T_h\) decreasing in \(D\). The latter follows by free-domain enlargement of the complementary positive-field mean, including the additional nonnegative weighted means at inserted vertices. Finite membership pins preserve the domain association needed for all subsequent conditional signs.

If \(Z_{D^c,w}(2h)\) denotes the bounded-source transform in GS10, then \(d\rho_h/d\rho_0=Z_{D^c,w}(2h)/Z(h)^2\). Its logarithmic derivative is \(2[T_h(D)-M(h)]\). For \(h_2\ge h_1\ge0\), the density of \(\rho_{h_2}\) against \(\rho_{h_1}\) is proportional to
\(\exp(2\int_{h_1}^{h_2}T_s(D)\,ds)\), a decreasing function of \(D\). FKG proves that \(\rho_h\) decreases stochastically as \(h\) increases.

For every integer \(k\ge1\), the free-domain function
\(\langle(\sum_Dws)^{2k}\rangle^{\mathrm f}_{D,2\beta_c,0}\)
is increasing in \(D\): expand its nonnegative weights and use GKS, retaining repeated and missing labels. At zero field, flipping the second replica makes \(Q\) a nonnegative smearing on the two disjoint original replica graphs, with variance \(C/2\). The credited repeated-label Wick domination therefore gives
\[
 E_hQ^{2k}\le E_0Q^{2k}
 \le(2k-1)!!(C/2)^k,\qquad
 E_{\rho_h}F^k\le(2k-1)!!(C/2)^k .
 \tag{GS11}
\]
Conditional Jensen gives the second inequality. These bounds keep the original \(C\), uniformly for all \(h\ge0\); no Gaussian source law is substituted.

## 3. A source-normalized field transfer for blue events

Append the usual local blue coins to the two actual replicas: on an edge with equal nonzero \(q\) signs open with probability \(1-e^{-4\beta_c}\), independently conditional on the spins, and otherwise close it. The conditional coin kernel is independent of \(h\), so GS9 remains the density on this extended probability space. Its absolute continuity preserves the zero-field no-infinite-blue-cluster conclusion for every fixed \(R,h\). This passage uses no homogeneous positive-field covariance kernel.

Put \(\psi(h)=\log Z(h)\). Classical GHS and source boundedness give
\(0\le\psi''(h)=C(h)\le C\) for \(h\ge0\), by finite-source and finite-free-volume passage. For \(p\ge1\),
\[
 \begin{split}
 \log\|\mathcal L_h\|_{L^p(P_0)}
 &=\frac2p[\psi(ph)-p\psi(h)]\\
 &\le(p-1)Ch^2=(p-1)u^2,
 \qquad u=h\sqrt C .
 \end{split}
 \tag{GS12}
\]
Indeed
\(\psi(ph)-p\psi(h)
=(p-1)[h\psi'(h)-\psi(h)]
+\int_h^{ph}(ph-s)\psi''(s)\,ds\);
both kernels are nonnegative, \(h\psi'(h)-\psi(h)=\int_0^hs\psi''(s)\,ds\), and their total constant-\(C\) integral is \(p(p-1)Ch^2/2\).

For any measurable event \(E\), Hölder and optimization over \(p\ge1\) now give
\[
 \boxed{\quad P_h(E)\le\Theta(P_0(E),u).\quad}
 \tag{GS13}
\]
When \(0<P_0(E)<1\), write \(\ell=\log(1/P_0(E))\). The minimized exponent is
\(\inf_{p\ge1}[(p-1)u^2-(1-1/p)\ell]
=-(\sqrt\ell-u)_+^2\).
The zero-probability case follows from absolute continuity; at \(u=0\) the formula gives the original probability. In particular \(P_h(E)\le e^{u^2}P_0(E)^{1/2}\). The two relative entropies of the full pair laws also satisfy
\[
 D(P_h\Vert P_0)=2\int_0^h sC(s)\,ds\le u^2,\qquad
 D(P_0\Vert P_h)=2\psi(h)\le u^2 .
 \tag{GS14}
\]
The same upper bounds apply after projecting to \(D\), by contraction. These are classical GHS applications in the actual source normalization. The bound \(hW=u/\sqrt{q_R}\) from the supremum of the density is unnecessary. For growing \(u\), GS13 still requires sufficient smallness of the original event probability; it is not a uniform geometric decay theorem.

## 4. Complete and finite domain observation

Independence of the two physical replicas gives \(E_hQ^2=C(h)/2\), \(E_hT=M(h)\), and \(\operatorname{Var}_{P_h}T=C(h)/2\). Differentiate the bounded tilted expectation of \(Q^2\), whose pair score is \(2T\). Conditional independence from Section 2 then gives GS2 exactly.

Reveal any enumeration \(v_1,v_2,\ldots\) of the lattice and write \(\mathscr D_k=\sigma(D\cap\{v_1,\ldots,v_k\})\). At fixed \(h\) set \(p_k=P_{\rho_h}(v_k\in D\mid\mathscr D_{k-1})\). Let \(\Delta a_k\) be child-1 minus child-0 for the conditional mean of \(F\), and \(\Delta b_k\) child-0 minus child-1 for the conditional mean of \(T_h\). Conditional FKG gives both jumps nonnegative. Every finite pattern has positive probability by physical finite energy. Bounded martingale convergence identifies the two terminal values as \(F\) and \(T_h\). Orthogonality of distinct-time martingale increments yields
\[
 \boxed{\quad
 A(h)=\sum_{k\ge1}E_{\rho_h}
        [p_k(1-p_k)\Delta a_k\Delta b_k].
 \quad}
 \tag{GS15}
\]
For a finite spatial reveal of \(B_L\), its sum equals \(A_L(h)\) in GS4, irrespective of the chosen order inside that set. Conditional FKG on the unrevealed bits gives
\[
 A(h)-A_L(h)
 =-E_{\rho_h}\operatorname{Cov}(F,T_h\mid\mathscr D_L)\ge0.
 \tag{GS16}
\]
There is no terminal conditional-sector covariance: it was paid in Section 2. This is an unconditioned ordinary domain law; DR's root-conditioned law and TF22's current component law have different distributions and normalizers.

## 5. Weighted spatial approximation and the proof of GS5

For \(m<L\), define
\[
 F_m(D)=
 \left\langle\left(\sum_{x\in D\cap B_m}w(x)s_x\right)^2
       \right\rangle_{D,2\beta_c,0}^{\mathrm f},
 \quad
 F_{m,L}(D)=
 \left\langle\left(\sum_{x\in D\cap B_m}w(x)s_x\right)^2
       \right\rangle_{D\cap B_L,2\beta_c,0}^{\mathrm f}.
 \tag{GS17}
\]
The latter is \(\mathscr D_L\)-measurable and \(0\le F_{m,L}\le F_m\le F\). These are approximation observables, not replacements of the full source in GS1–GS2.

First, the conditional \(q\) identity and independence of the actual replicas give \(E_{\rho_h}F_m=\operatorname{Var}_{\mu_h}X_m/2\), with the field still \(hw\) on the entire lattice. The pair covariances satisfy \(0\le\Gamma_h(x,y)\le G_0(x,y)\), by FKG and GHS. Summing the omitted nonnegative weighted pairs proves
\[
 0\le E_{\rho_h}(F-F_m)\le(C-C_m)/2 .
 \tag{GS18}
\]

Conditional on \(D\), let \(\Omega\) be the full free disagreement FK graph and put
\(S_{2,m}(\Omega)=\sum_K(\sum_{x\in K\cap B_m}w(x))^2\).
The sum runs over its typed components, so absent roots contribute nothing. In the finite boundary coupling recalled in Section 2, the lower inner graph is a subgraph of the upper full graph, and all marked partitions away from upper boundary clusters agree. Hence, pointwise in that coupling, the difference of the two weighted pair-connection sums is at most
\(S_{2,m}(\Omega)\mathbf1_{E_{m,L}}\), where \(E_{m,L}\) is the boundary-hit event defining \(a_{m,L}\). This improves the crude bound \(W^2\mathbf1_E\) by retaining the actual cluster source mass.

The finite inequality passes to any deterministic infinite \(D\) by increasing free-domain FK coupling and monotone convergence of its pair connections and the finite-boundary event. In the actual law its \(q\) conditional state is the one already identified. Averaging therefore gives
\[
 0\le E_{\rho_h}(F_m-F_{m,L})
 \le E_{P_h}[S_{2,m}\mathbf1_{E_{m,L}}]
 \le\frac{\sqrt3}{2}C\,P_h(E_{m,L})^{1/2}.
 \tag{GS19}
\]
For the last inequality, \(S_{2,m}\le S_2\) with the full source. Fair independent signs on the actual finite \(q\)-blue components give \(S_2=E(Q^2\mid D,\Omega)\); its full-source version follows by the deterministic summable tail. Conditional Jensen and GS11 give \(E S_2^2\le E_hQ^4\le3C^2/4\). Thus Cauchy–Schwarz has no \(W^2/C\) loss.

Combining GS18, GS19 and GS13 proves
\[
 E_{\rho_{v/\sqrt C}}(F-F_{m,L})
 \le C e_{m,L}(u),\qquad 0\le v\le u.
 \tag{GS20}
\]
Let \(H=F-F_{m,L}\ge0\). By GS11,
\(E H^3\le E F^3\le15C^3/8\).
Cauchy–Schwarz gives \(EH^2\le(EH)^{1/2}(EH^3)^{1/2}\), hence
\[
 \|H\|_2\le C(15e_{m,L}(u)/8)^{1/4}.
 \tag{GS21}
\]
Since \(F_{m,L}\) is already revealed, GS16 equals
\(-E[H(T_h-E(T_h\mid\mathscr D_L))]\).
The second factor's \(L^2\) norm is at most
\(\sqrt{\operatorname{Var}_{\rho_h}T_h}
\le\sqrt{\operatorname{Var}_{P_h}T}
=\sqrt{C(h)/2}\le\sqrt{C/2}\).
Multiplying this bound by GS21 and by \(4/C^{3/2}\) proves GS5. This uses only bounded observables and their indicated moments; no square-integrable infinite magnetization score or random susceptibility is introduced.

For completeness GS6 has a source-only proof. The original translation-invariant zero-field covariance kernel is positive definite, so its nonnegative spectral measure on the torus gives \(C_R=\int|\widehat w_R|^2\,d\nu\). With \(k\in[-\pi,\pi]^3\), Poisson summation for the exact Gaussian convention in GS1 gives
\[
 \widehat w_R(k)=(\sqrt{2\pi}R)^3
        \sum_{n\in\mathbb Z^3}e^{-R^2|k+2\pi n|^2/2},
 \qquad
 0\le\widehat w_{\sqrt2R}(k)\le2\sqrt2\,\widehat w_R(k).
 \tag{GS22}
\]
The inequality is termwise at every frequency, not merely at the origin. Consequently \(C_{\sqrt2R}\le8C_R\). Pointwise
\(w_R\mathbf1_{B_m^c}\le e^{-m^2/(4R^2)}w_{\sqrt2R}\).
Nonnegative original correlations imply
\(\operatorname{Var}_0X_{\rm tail}\le
e^{-m^2/(2R^2)}C_{\sqrt2R}\).
Finally
\(C-C_m=2\operatorname{Cov}_0(X,X_{\rm tail})
-\operatorname{Var}_0X_{\rm tail}
\le2\sqrt{C\operatorname{Var}_0X_{\rm tail}}\).
This proves GS6 with the displayed constant. The spectral and Poisson identities are standard; the comparison is derived here rather than invoking a new susceptibility or full-row estimate.

## 6. The original finite-field fourth-deficit target

Keep the physical field \(h=u/\sqrt C\), and define
\[
 m_R(u)=M(u/\sqrt C)/\sqrt C,\quad
 B_R(u)=4A(u/\sqrt C)/C^{3/2},\quad
 B_{R,L}(u)=4A_L(u/\sqrt C)/C^{3/2}.
 \tag{GS23}
\]
These \(B\)'s are response functions, not boxes or the affine local slopes used in previous batches. Source boundedness gives smooth functions, with \(m_R(0)=0\), \(m_R'(0)=1\), and \(-m_R''=B_R\ge0\). Set
\[
 E_R(u)=u-m_R(u)=\int_0^u(u-v)B_R(v)\,dv,\qquad
 E_{R,L}(u)=\int_0^u(u-v)B_{R,L}(v)\,dv .
 \tag{GS24}
\]
Then \(0\le E_{R,L}(u)\le E_R(u)<u\) for \(u>0\), and GS5 gives
\[
 0\le E_R(u)-E_{R,L}(u)
 \le\sqrt2\,u^2(15e_{m,L}(u)/8)^{1/4}.
 \tag{GS25}
\]
The associated first-integral error for the normalized variance drop is at most
\(2\sqrt2\,u(15e_{m,L}(u)/8)^{1/4}\).

The already proved FC reciprocal-response certificate, retaining its original normalization, yields the concrete finite-reveal lower value
\[
 \boxed{\quad
 0\le \mathcal C_{R,L}(u)
 :=\frac{3E_{R,L}(u)}
          {u^2[u-E_{R,L}(u)]}
 \le \mathcal F_C(M;u/\sqrt C)\le\delta .
 \quad}
 \tag{GS26}
\]
Its exact loss from the full response and a bound with no unknown deficit are
\[
 \begin{split}
 \mathcal F_C(M;u/\sqrt C)-\mathcal C_{R,L}(u)
 &=\frac{3[E_R(u)-E_{R,L}(u)]}
         {u\,m_R(u)[u-E_{R,L}(u)]}\\
 &\le\frac{3\sqrt2(1+u^2/3)^2}{u}
          (15e_{m,L}(u)/8)^{1/4}.
 \end{split}
 \tag{GS27}
\]
Here FC's Jensen lower response gives
\(m_R(u)\ge u/(1+\delta u^2/3)\ge u/(1+u^2/3)\), using \(0<\delta\le1\). All denominators are positive. In particular, at a fixed nonzero normalized amplitude, GS27 converts a specified original blue tail directly into an additive error for a fourth-deficit certificate.

The finite reveal means in GS4 still are expectations in the actual infinite source-field state. GS26 is a finite-observation target, not a claim that these numbers have a scale-controlled finite computation or already have a positive lower bound.

## 7. Relation to the existing finite grid and the zero-field query

The old FC grid is
\(u_j=2^{j/2}q_R^{1/8}\),
\(0\le j\le\lceil(3/4)\log_2(1/q_R)\rceil\).
Its largest value \(U_R\) is at most \(\sqrt2 q_R^{-1/4}\). For sufficiently small \(q_R\), choose an integer \(m_R\) large enough that the first term of \(e_{m_R,L}\) is at most \(q_R^7/2\), using GS6; then choose an integer \(L_R>m_R\) with
\[
 a_{m_R,L_R}\le
 \exp\!\left[-\left(
 U_R+\sqrt{\,2\log(\sqrt3/q_R^7)\,}
                    \right)^2\right].
 \tag{GS28}
\]
Qualitative original zero-field blue nonpercolation makes this possible at each fixed \(R\). GS28 and GS3 give \(e_{m_R,L_R}(U_R)\le q_R^7\). Over the entire FC grid, the coefficient in GS27 is at most a fixed constant times \(q_R^{-3/4}\). Therefore
\[
 0\le
 \max_j\mathcal F_C(M;u_j/\sqrt C)
       -\max_j\mathcal C_{R,L_R}(u_j)
 \le K q_R.
 \tag{GS29}
\]
The already proved MR all-real-scale result \(\delta_R/q_R\to\infty\) and FC's exact-source grid recovery imply
\[
 \frac{\max_j\mathcal C_{R,L_R}(u_j)}{\delta_R}\longrightarrow1.
 \tag{GS30}
\]
This is a detectability corollary. Its original zero-field tail target in GS28 can be extremely small, and no controlled growth of \(L_R/R\) has been proved. It is not claimed to improve the finite exterior-compression method in FC, and it is not another proof of a positive Binder floor. No large-field limit was exchanged with a critical thermodynamic limit: all identities were first proved at fixed \(R,h\).

At the other endpoint, let
\(V(D^c)=\langle(\sum_{D^c}ws)^2\rangle^{\mathrm f}_{D^c,2\beta_c,0}\).
At fixed \(R\), the bounded-source Taylor expansion gives \(T_h/(2h)\to V(D^c)\) uniformly in \(D\), and \(\rho_h\to\rho_0\) in total variation. Thus
\[
 -\operatorname{Cov}_{\rho_0}(F,V(D^c))
       =\delta_R C^2/4,\qquad
 \frac{B_R(u)}{2u}\longrightarrow\delta_R
 \quad(u\downarrow0).
 \tag{GS31}
\]
This is exactly the existing query-bridge fourth-deficit covariance, with its two original normalizers. Its complete Doob equality was already established at zero field. Taking an infinitesimal field in GS15 therefore does not create a new physical lower input.

The paid addition is the source-normalized spatial residual GS5 and its explicit original-law tail condition, including the full Gaussian tail and bounded-field uniformity. The unproved step is to establish useful moving-scale blue geometry or a positive lower amount of the finite reveal covariance at a suitable normalized field. GFR's homogeneous-to-Gaussian subtraction, the older affine boundary bounds, and this domain observation identity impose different still-unpaid response requirements. None may supply the other's missing estimate merely by changing its name or its probability law.

## Sources, development and verification boundary

The accompanying [source ledger](../input/batch25-gaussian-source-ledger.md) records exact read scopes and canonical source identities. Classical Lebowitz duplication, GKS/GHS, domain FKG, Wick domination, zero-field typed-blue nonpercolation, the query-bridge boundary coupling and complete zero-field query, the fixed summable-source completion, and the FC/MR response facts are credited inputs. The P332 GFR, P339 real-response and own FI manuscripts were read completely for deduplication; their additional magnetic hypotheses or source-current distributions are not imported.

The root contributor proposed the actual Gaussian field route and independently supplied the GHS \(L^p\)/entropy refinement. This author developed the all-monomial bounded-source conditional passage, the optimized event transfer, weighted FK boundary error, covariance residual estimate, source-tail comparison and response conversion. Root's development checks are not an independent review vote. A separate nonauthor whole-manuscript review must bind this final body before adoption.

No new mathematical program, finite enumeration, simulation, empirical fit or old checker rerun was used. Only assigned scratch files were written. A fixed power normalization, full-mesh field-law convergence and uniqueness, a positive non-Gaussian continuum amplitude, OS/clustering and complete conformal covariance remain unproved.
