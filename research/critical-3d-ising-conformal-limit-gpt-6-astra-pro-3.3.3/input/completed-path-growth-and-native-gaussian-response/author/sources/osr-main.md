# Actual magnetic source-component escape and its Palm law

**Unit Ising 3.3.9. Batch 13. Author: odd_response. Date: 2026-10-11 UTC.** Mathematical intake: 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa. This is an author manuscript awaiting one designated complete nonauthor review. The complete original problem remains **OPEN**.

The main result is an independent spatial estimate for the **actual one-source physical current at the original variance field**. It includes the root's magnetization denominator. If the critical source susceptibility is \(\chi_N\), then its component leaves a lattice ball of radius tending to infinity, with probability tending to one, throughout any field interval \(0<t\le T_N\) with \(T_N^2=o(\chi_N)\). The result holds for the actual response-weighted root law and uniformly for every root in a fixed positive interior patch of the original nonnegative Schwartz source. A genuine fixed-ratio critical core pays the finite-graph row lower bound. Arbitrary deletions do not satisfy that lower bound.

The new estimate keeps the full physical current, rather than only its odd-source marginal. A companion total-variation comparison identifies the actual response root with the correctly incidence-biased odd root at cost \(O_f((1+T_N^2)/\chi_N)\). The field and both normalizers remain unchanged. A separate near-pair estimate describes spatial dilution of the true source points; that estimate has its own, generally smaller, large-count window.

Neither long components nor dilute source points force several odd sources into the same component. The original non-Poisson positive margin and the non-Gaussian amplitude are still missing. The exact component aggregation bounds already obtained by Ising 3.3.2 are credited and are not reproved here as new results.

## 1. Finite actual law and its source denominator

Let \(H=(V,E)\) be a finite simple free Ising graph, with finite coefficients \(J_e\ge0\), each unordered edge counted once. For a deterministic nonnegative vector \(w\), choose a denominator \(s>0\) and put
\[
 X=s^{-1}\sum_{z\in V}w_z\sigma_z,\quad
 v=E_{H,0}X^2,\quad b_z=t w_z/s,\quad
 L(t)=E_{H,0}e^{tX},\quad p(t)=\log L(t),\quad t>0.
 \tag{OSR1}
\]
Fields are coefficients in the Gibbs exponent, with no extra factor of \(\beta\). Write \(m_x=E_{H,b}\sigma_x\), \(G_b(x,y)=E_{H,b}\sigma_x\sigma_y\), and \(G_0=G_{H,0}\). Set
\[
 F_H(x)=\sum_yw_yG_0(x,y),\qquad
 q=\sum_z b_z^2,\qquad u_z=\tanh b_z.
 \tag{OSR2}
\]
The old, reviewed local Lee--Yang spectral bound FS13--FS14, with the present denominator retained, is
\[
 \frac{tF_H(x)}{s(1+vt^2/2)}\le m_x\le\frac{tF_H(x)}s.
 \tag{OSR3}
\]
For the lower bound, the nonnegative local spectral weights \(2c_{x,\rho}/\rho^2\) in FS5--FS6 sum to \(F_H(x)\), and every inverse-squared zero is at most \(v s^2/2\) for the unnormalized source. Substituting the field \(t/s\) gives OSR3. For the upper bound one may instead integrate GHS. In the same nonnegative field law,
\[
 0\le\Gamma_b(x,y):=G_b(x,y)-m_xm_y\le G_0(x,y).
 \tag{OSR4}
\]
These are inequalities for the indicated graph and source. In particular \(F_H\) is not silently replaced below by an infinite-lattice row.

Add a ghost \(g\) and exactly one edge \(zg\) of coefficient \(b_z\) at each physical site. A source \(B\subset V\) has augmented boundary \(B\) if \(|B|\) is even and \(B\cup\{g\}\) if it is odd. For a physical integer current \(n\), write \(A(n)=\partial_E n\), and put
\[
 Q_B(b)=\sum_n w_J(n)\prod_{z\in A(n)\triangle B}u_z,\qquad
 \mathbb R_b^B(n)=\frac{w_J(n)\prod_{z\in A(n)\triangle B}u_z}{Q_B(b)}.
 \tag{OSR5}
\]
This law is used only if its normalizer is positive. Summing all ghost numbers at their prescribed parity proves OSR5, as in the earlier SFR8 and the peer ROH18. Its exact source ratio is
\[
 \frac{Q_B(b)}{Q_\varnothing(b)}=E_{H,b}\sigma_B.
 \tag{OSR6}
\]
For \(B=\{x\}\), the remaining odd ghost set is \(A_x(n)=A(n)\triangle\{x\}\). All positive physical current numbers, including positive even numbers, belong to its physical support. Let \(C_x(n)\) be the complete physical component of \(x\), always retaining the root. This is the actual one-source law \(\mathbb R_b^{\{x\}}\), not a vacuum or independently paired replacement.

## 2. A source-conditioned odd intensity and a local escape inequality

Assume \(m_x>0\), and let \(I_y=1_{\{y\in A_x\}}\) under \(\mathbb R_b^{\{x\}}\). Directly summing the odd ghost series at \(y\) gives
\[
 E_{\mathbb R_b^{\{x\}}}I_y
 =\frac{\sinh b_y\cosh b_y}{m_x}G_b(x,y)-\sinh^2 b_y.
 \tag{OSR7}
\]
To see the normalizer explicitly, the spin numerator is
\(E_0[\sigma_x\sigma_y\sinh b_y\exp(\sum_{z\ne y}b_z\sigma_z)]\).
After division by \(L(t)m_x\), use
\(\sigma_y\sinh b_y e^{-b_y\sigma_y}
 =\sinh b_y\cosh b_y\sigma_y-\sinh^2 b_y\).
This includes \(y=x\), where \(G_b(x,x)=1\), and zero field sites. OSR7 is the \(B=\{x\}\) instance of the peer ROH10 identity; its derivation here records exactly the source denominator used by the escape proof.

In a finite physical component, the number of its vertices in \(A(n)\) is even. Toggling the root makes \(|A_x\cap C_x|\) odd and positive. Consequently, for any deterministic set \(D\ni x\),
\[
 \{C_x\subseteq D\}\subseteq\{|A_x\cap D|\ge1\}.
 \tag{OSR8}
\]
For later infinite currents, OSR8 remains valid whenever \(D\) is finite: on the event on its left the component is finite, so its parity can be summed. No parity assertion for an infinite component is needed.

Put \(\alpha_y=\sinh b_y\cosh b_y\), and define
\[
 K(B)=\sup_{0\le z\le B}\frac{\sinh z\cosh z}{z},\qquad
 K(0)=1,\qquad B=\|b\|_\infty.
 \tag{OSR9}
\]
The ratio is extended continuously at zero. It is increasing, for example from its nonnegative power series, so \(K(B)=\sinh(2B)/(2B)\) for \(B>0\). In particular it is bounded by the fixed constant \(K(1)\) whenever \(B\le1\).

Use OSR7--OSR8, discard the nonpositive last term in OSR7, and then split OSR4 before any source averaging. This proves the finite estimate
\[
 \boxed{\quad
 \mathbb R_b^{\{x\}}(C_x\subseteq D)
 \le K(B)\left[
 \frac{t}{s m_x}\sum_{y\in D}w_yG_0(x,y)
       +\sum_{y\in D}b_y m_y\right]
 \le K(B)\left[
 (1+vt^2/2)\frac{\sum_{y\in D}w_yG_0(x,y)}{F_H(x)}
       +\sum_{y\in D}b_y m_y\right].
 \quad} \tag{OSR10}
\]
The last version requires \(F_H(x)>0\); OSR3 then guarantees \(m_x>0\). The numerator is a genuinely local zero-field row on the same graph. This is an upper bound on confinement, hence a lower bound on actual component escape. A large constant on its right is merely an uninformative bound, not a failed probability normalization.

There is a useful aggregate version. Let
\[
 M_1:=\sum_xb_xm_x=tp'(t),\qquad
 \mathsf Q_b^{\rm resp}(dn,x)
   =\frac{b_xm_x}{M_1}\,\mathbb R_b^{\{x\}}(dn),
 \tag{OSR11}
\]
assuming \(v>0\). Sites with zero \(b_xm_x\) have no root mass. This is exactly the actual magnetic-response root prior. For a symmetric family \(D_x\ni x\), summing the first inequality in OSR10 *after* splitting \(G_b=\Gamma_b+mm\) gives
\[
 \mathsf Q_b^{\rm resp}(C_x\subseteq D_x)
 \le K(B)\left[
 \frac{t^2}{s^2M_1}
     \sum_x\sum_{y\in D_x}w_xw_yG_0(x,y)
 +\sup_x\sum_{y\in D_x}b_y m_y\right],\qquad
 M_1\ge\frac{vt^2}{1+vt^2/2}.
 \tag{OSR12}
\]
The final inequality follows by multiplying OSR3 by \(b_x\) and summing. The second term of OSR12 has no extra factor \(1+vt^2/2\): its factor \(m_x\) has already canceled the root denominator. Losing this cancellation would destroy the field interval obtained below.

## 3. The full physical response Palm law and the odd-incidence law

In the actual vacuum augmented current let \(k_z\) be the ghost number, \(J=\sum_z k_z\), and \(A=\{z:k_z\text{ odd}\}=\partial_E n\). Its physical marginal is \(\mathbb R_b^\varnothing\). The factorial weight immediately gives
\[
 E J=M_1,\qquad E(k_z)_2=b_z^2,\qquad
 0\le M_1-\mu\le q,\qquad
 \mu:=E_{\mathbb R_b^\varnothing}|A|.
 \tag{OSR13}
\]
Indeed \(k_z-1_{\{k_z\text{ odd}\}}\le(k_z)_2\). This is the OSG5--OSG6 quadratic budget, with its actual denominator retained.

Mark one occurrence of the ghost current and remove that occurrence from its ghost edge, leaving the physical current untouched. The factorial identity \(k_z/k_z!=1/(k_z-1)!\) changes the augmented source to \(\{z,g\}\). Thus the resulting physical-current/root marginal is precisely OSR11. This is the full Campbell construction behind the response weighting; a uniform root drawn from a current conditioned only to be nonempty would give a different law.

Conditionally on the physical current, the expected ghost number at a site is
\[
 E(k_z\mid n)=r_z1_{\{z\in A\}}+s_z1_{\{z\notin A\}},\qquad
 r_z=b_z\coth b_z\ge1,\qquad s_z=b_z\tanh b_z\ge0.
 \tag{OSR14}
\]
Zero field sites have count zero and are omitted from the odd case. Assume \(\mu>0\), and define the actual odd-incidence law
\[
 \mathsf P_b^{\rm odd}(dn,x)
       =\frac{1_{\{x\in A(n)\}}}{\mu}\,
                 \mathbb R_b^\varnothing(dn).
 \tag{OSR15}
\]
Its current marginal is biased by \(|A|\); conditional on it, the root is uniform on its odd set. The unnormalized density in OSR14 dominates \(1_{\{x\in A\}}\) pointwise. Hence OSR11 contains OSR15 with mixture mass \(\mu/M_1\). In particular
\[
 \boxed{\quad
 d_{\rm TV}(\mathsf Q_b^{\rm resp},\mathsf P_b^{\rm odd})
 \le1-\frac\mu{M_1}
 \le\frac q{M_1}
 \le\frac{\sum_z w_z^2}{s^2v}(1+vt^2/2).
 \quad} \tag{OSR16}
\]
This compares the **entire physical integer current and the root**, on the same graph. It therefore also compares any measurable record of that current, including its complete component and the transformed odd set \(A(n)\triangle\{x\}\). It does not compare all unprojected ghost numbers or replace the physical current by independent pair currents. The definition of total variation is one half of the density \(L^1\) difference, or the supremum over events.

There is a pointwise version, requiring \(b_x>0\). Write \(p_x=\mathbb R_b^\varnothing(x\in A)\). Changing just the source at \(x\) in OSR5 gives the already credited OIA9 identity
\[
 m_x\,\mathbb R_b^{\{x\}}(dn)
 =\left[u_x1_{\{x\notin A\}}+u_x^{-1}1_{\{x\in A\}}\right]
                       \mathbb R_b^\varnothing(dn).
 \tag{OSR17}
\]
If \(p_x>0\), the disjoint two parity classes give the exact mixture and distance
\[
 \begin{split}
 \mathbb R_b^{\{x\}}
 &=(1-\varepsilon_x)\,
          \mathbb R_b^\varnothing(\,\cdot\mid x\in A)
   +\varepsilon_x\,
          \mathbb R_b^\varnothing(\,\cdot\mid x\notin A),\\
 \varepsilon_x&=\frac{u_x(1-p_x)}{m_x},\qquad
 d_{\rm TV}\bigl(\mathbb R_b^{\{x\}},
              \mathbb R_b^\varnothing(\,\cdot\mid x\in A)\bigr)
 =\varepsilon_x
 \le(1+vt^2/2)\frac{w_x}{F_H(x)}.
 \end{split} \tag{OSR18}
\]
A zero-weight class is omitted. The last inequality uses \(u_x\le b_x\) and OSR3. If its upper bound is strictly smaller than one, OSR17 itself implies \(p_x>0\), so the odd conditioning is genuinely defined. The new original-scale use of these source identities is quantitative; the identities themselves retain their OSG/ROH/OIA ancestry.

For comparison with the old two-source prior, under a fixed-root augmented law with sources \(\{x,g\}\), the event of exactly one ghost occurrence has probability
\[
 \frac{tF_H(x)}{s L(t)m_x}\ge L(t)^{-1}\ge e^{-vt^2/2}.
 \tag{OSR19}
\]
Conditionally on it the remaining label has probability \(w_yG_0(x,y)/F_H(x)\), and the unchanged physical current is the original zero-field current with boundary \(\{x\}\triangle\{y\}\). This follows from the same factorial expansion, including the diagonal \(y=x\). It is the fixed-root refinement of OSG27--OSG28; no physical-current independence is added. Its positive activity is uniform for bounded \(t\), not for an unbounded \(T_N\). The escape proof OSR10--OSR12 does not use this one-occurrence sector to claim a uniform growing-field activity floor.

## 4. Original Schwartz source and a captured finite critical core

Return to the prescribed infinite critical free state on \(\mathbb Z^3\). Fix one nonzero real nonnegative \(f\in\mathcal S(\mathbb R^3)\), for **every sufficiently large real** \(N\), and set
\[
 w_N(x)=f(x/N),\quad
 V_N=E_{\mu_{\beta_c}^{\rm f}}\left(\sum_xw_N(x)\sigma_x\right)^2,
 \quad n_N=\lceil N\rceil,\quad
 \chi_n=\sum_{|z|_\infty\le n}G(z).
 \tag{OSR20}
\]
The retained, reviewed BS16 and critical susceptibility inputs give
\[
 \chi_n\longrightarrow\infty,\qquad
 \chi_m/m^2\le C\chi_n/n^2\ (m\ge n\ge1),\qquad
 \chi_n\le Cn^2.
 \tag{OSR21}
\]
The last bound is the preceding inequality with smaller index one. The constant absorbs the fixed finite \(\chi_1\).

For completeness, the required full-Schwartz estimates follow from the old CS21 whole-space row argument and OSR21:
\[
 \begin{split}
 &c_fN^3\chi_{n_N}\le V_N\le C_fN^3\chi_{n_N},\\
 &\sum_xw_N(x)+\sum_xw_N(x)^2\le C_fN^3,\\
 &\sup_z F_N(z):=\sup_z\sum_yw_N(y)G(z-y)
       \le C_f\chi_{n_N}.
 \end{split} \tag{OSR22}
\]
Here is the tail argument needed beyond a compact source. A Schwartz bound gives, with any fixed \(M>3\), an envelope
\(w_N\le C_f\sum_{j\ge0}2^{-Mj}1_{\Lambda_{\lceil2^jN\rceil}}\).
CS21 bounds each translated cube row by \(8\chi_{2\lceil2^jN\rceil}\); OSR21 bounds this by \(C4^j\chi_{n_N}\). The convergent sum proves the last line. Lattice point counting proves both volume bounds, and \(V_N\le(\sum w_N)\sup F_N\) gives the upper variance. A fixed smooth compact nonzero bump bounded by \(f\), or the direct positive-plateau proof in BS18, gives the lower variance. These are the already available SFR23 source estimates, with their row extension and tail argument explicit here.

Choose \(z_0\in\mathbb R^3\), \(\delta>0\), and \(a_0>0\) such that
\(f\ge a_0\) on \(z_0+[-3\delta,3\delta]^3\). Use the fixed inner patch
\(U=z_0+[-\delta,\delta]^3\). For all sufficiently large real \(N\) and \(x/N\in U\), the cube of radius \(\lfloor\delta N\rfloor\) around \(x\) is contained in that positive plateau. Thus
\[
 F_N(x)\ge a_0\chi_{\lfloor\delta N\rfloor}
                  \ge c_f\chi_{n_N}.
 \tag{OSR23}
\]
The second direction is important: if \(\delta<1\), OSR21 with its larger index \(n_N\) gives the required lower bound on the smaller-radius susceptibility.

The same lower row can be paid on actual finite graphs by a **fixed-ratio core**, rather than by assuming uniform infinite-volume convergence. Let \(H\) contain the full cube \(\Lambda_{\lceil LN\rceil}\), retain every nearest-neighbor coupling \(\beta_c\) internal to that cube, and have arbitrary other nearest-neighbor coefficients in \([0,\beta_c]\). Put \(w=w_N1_H\), with the **same** denominator \(s=\sqrt{V_N}\). There are constants \(L_f<\infty\), \(\eta_f>0\), and \(c_f>0\), such that for every \(L\ge L_f\), every such finite graph and every sufficiently large real \(N\),
\[
 \boxed{\quad
 F_H(x)\ge c_f\chi_{n_N}\quad(x/N\in U),\qquad
 \eta_f\le v_H:=V_{H,0}(w)/V_N\le1.
 \quad} \tag{OSR24}
\]
To prove the finite lower bound, keep only source sites in the small cube about \(x\) used for OSR23, and compare with the free core cube. The reviewed reflected-image estimate BS11 and its tail bound BS17 give, for both endpoints in this fixed \(O_f(N)\) plateau and core radius \(R=\lceil LN\rceil\),
\[
 0\le G(x-y)-G_{\Lambda_R,0}^{\rm f}(x,y)
             \le C_f\frac{\chi_{n_N}}{n_N^2R}.
 \tag{OSR25}
\]
Indeed all six reflected separations are at least a fixed fraction of \(R\) and at least \(6n_N\) once \(L_f\) is enlarged. There are at most \(C_fN^3\) retained sites, so the lost row is at most \(C_f\chi_{n_N}/L\). Choose \(L_f\) so this is less than half the positive row in OSR23. Adding the remaining actual couplings and nonnegative source terms only increases the zero-field row by GKS. This proves the first part of OSR24. Summing \(w_N(x)F_H(x)\) over \(x/N\in U\), where the source and lattice density are bounded below, gives the variance lower bound using OSR22. The upper bound is genuine zero-field domain comparison with the original state.

No large-radius rate of ordinary free-volume convergence was used. The finite graph may have arbitrary outer depth and shape, but it must contain the intact critical core. A graph with internal deletions, a source truncated before the positive plateau, or a different boundary field is not covered by OSR24. All general finite formulas of Sections 1--3 still retain their own \(F_H,v_H\) on such a graph.

## 5. Independent escape on the original growing field interval

For the finite graph in OSR24 use the actual field
\(b_{N,t}(x)=t w_N(x)1_H/\sqrt{V_N}\).
Let \(B_r(x)=\{y\in H:|y-x|_\infty\le r\}\), for integer \(1\le r\le N\). Equations OSR22 and zero-field domain comparison imply, uniformly over the allowed finite outer graph,
\[
 \begin{split}
 &\sum_{y\in B_r(x)}w_N(y)G_{H,0}(x,y)
                          \le\|f\|_\infty\chi_r,\\
 &\sup_x\sum_{y\in B_r(x)}b_y m_y
       \le C_f t^2\frac{(r+1)^3}{N^3},\\
 &\frac1{V_N}\sum_x\sum_{y\in B_r(x)}
        w_N(x)w_N(y)G_{H,0}(x,y)
                          \le C_f\frac{\chi_r}{\chi_{n_N}}.
 \end{split} \tag{OSR26}
\]
For the middle bound, first use \(b_y m_y\le t^2 w_N(y)F_H(y)/V_N\le C_f t^2w_N(y)/N^3\); a ball has at most \((2r+1)^3\) sites. These are bounds on the actual positive-field intensity, using its unchanged critical source denominator.

Whenever \(\|b_{N,t}\|_\infty\le1\), OSR10, OSR12 and OSR24--OSR26 give the main theorem:
\[
 \boxed{\quad
 \begin{aligned}
 \sup_{x/N\in U}
 \mathbb R_{b_{N,t}}^{\{x\}}(C_x\subseteq B_r(x))
 &\le C_f\left[(1+t^2)\frac{\chi_r}{\chi_{n_N}}
                   +t^2\frac{(r+1)^3}{N^3}\right],\\
 \mathsf Q_{b_{N,t}}^{\rm resp}(C_x\subseteq B_r(x))
 &\le C_f\left[(1+t^2)\frac{\chi_r}{\chi_{n_N}}
                   +t^2\frac{(r+1)^3}{N^3}\right].
 \end{aligned}
 \quad} \tag{OSR27}
\]
The second line averages all actual roots, including roots outside \(U\); it uses the aggregate normalization in OSR12 and the captured variance fraction \(v_H\ge\eta_f\). Its proof does not require a pointwise lower row outside \(U\). The constants include this fixed \(\eta_f\). Neither line assumes any fourth-defect lower bound or collapse.

Now choose any deterministic finite \(T_N\ge0\) satisfying
\[
 \kappa_N:=\frac{1+T_N^2}{\chi_{n_N}}\longrightarrow0,
 \qquad
 r_N=\left\lfloor\kappa_N^{-1/4}\right\rfloor.
 \tag{OSR28}
\]
Eventually \(r_N\ge1\), \(r_N\le N\), and \(r_N\to\infty\). Also
\(\sup_{t\le T_N}\|b_{N,t}\|_\infty^2
 \le C_fT_N^2/(N^3\chi_{n_N})\to0\).
By OSR21,
\[
 (1+T_N^2)\frac{\chi_{r_N}}{\chi_{n_N}}
                   \le C\kappa_N^{1/2},\qquad
 T_N^2\frac{(r_N+1)^3}{N^3}
                   \le C\kappa_N^{3/4}.
 \tag{OSR29}
\]
For the second inequality, \(r_N+1\le2\kappa_N^{-1/4}\) eventually, \(\chi_{n_N}^{3/2}/N^3\le C\), and
\(T_N^2/(1+T_N^2)^{3/2}\le1\).
Thus both probabilities in OSR27 tend to zero, at most \(C_f\kappa_N^{1/2}\), **uniformly for every \(0<t\le T_N\)** and every allowed outer graph. Empty intervals when \(T_N=0\) impose no conditional law. An escaping component has a physical path of at least \(r_N+1\) edges from its root, so in particular its diameter and size diverge on this event.

The corresponding Palm comparisons have the same original interval. OSR13, OSR16, OSR18, OSR22 and OSR24 show that \(\mu>0\) and all required \(p_x>0\) on one deterministic tail, uniformly for \(0<t\le T_N\), and
\[
 \boxed{\quad
 \begin{split}
 d_{\rm TV}(\mathsf Q_{b_{N,t}}^{\rm resp},
                         \mathsf P_{b_{N,t}}^{\rm odd})
     &\le C_f\kappa_N,\\
 \sup_{x/N\in U}
 d_{\rm TV}\bigl(\mathbb R_{b_{N,t}}^{\{x\}},
       \mathbb R_{b_{N,t}}^\varnothing(\,\cdot\mid x\in A)\bigr)
     &\le C_f\kappa_N.
 \end{split}
 \quad} \tag{OSR30}
\]
For the first positivity statement, \(q/M_1\le C_f\kappa_N<1\) implies \(\mu\ge M_1-q>0\). For the second use OSR18. These divisions are uniform as \(t\downarrow0\): both the quadratic repeat budget and the raw incidence normalization carry \(t^2\), and each local field and local magnetic denominator carry \(t\). No \(q/t\) or unproved lower magnetization at a deleted graph is used.

In particular, OSR27--OSR30 give the same escape conclusion for the true odd-incidence root law, and for a vacuum physical current conditioned to have an odd site at any root in \(U\). Their root/current biases remain exactly those in OSR15 and OSR18. A component in a finite graph carrying that odd root has another odd site; the estimate does not assert that it has three more.

At a fixed bounded field interval one can take any \(r_N\to\infty\) with \(r_N^2/\chi_{n_N}\to0\). For example \(r_N=\lfloor\sqrt{\chi_{n_N}}/\log(2+\chi_{n_N})\rfloor\) works, once it is at least one. At the integer scale \(r=\lfloor c_T\sqrt{\chi_{n_N}}\rfloor\), choosing a sufficiently small constant \(c_T>0\) in OSR27 ensures \(r\le N\) and gives escape probability at least \(1/2\). These are current-component scale statements; they do not identify a spin correlation-length exponent.

## 6. Actual near-source pairs, and why this alone is Gaussian-compatible

Let \(\eta=\sum_zk_z\delta_z\) be the complete ghost record in the actual vacuum current. For integer \(r\ge0\), define its ordered near-occurrence count by
\[
 \mathcal N_r(\eta)=
  \sum_{|x-y|_\infty\le r}
       \bigl(k_xk_y-1_{\{x=y\}}k_x\bigr).
 \tag{OSR31}
\]
The diagonal counts different occurrences at the same site. Differentiating the actual spin normalizer at those two coordinates gives exactly
\[
 E\mathcal N_r(\eta)
 =\sum_{|x-y|_\infty\le r}b_xb_yG_b(x,y)
 \le \sum_{|x-y|_\infty\le r}b_xb_yG_0(x,y)
      +\sum_{|x-y|_\infty\le r}(b_xm_x)(b_ym_y).
 \tag{OSR32}
\]
The equality includes \(x=y\), where its factorial derivative is \(b_x^2\). For the original source, OSR22 and the intensity estimate in OSR26 therefore give
\[
 \boxed{\quad
 E\mathcal N_r(\eta)
 \le C_f\left[t^2\frac{\chi_{\max(1,r)}}{\chi_{n_N}}
       +t^4\min\left\{\frac{(r+1)^3}{N^3},1\right\}\right].
 \quad} \tag{OSR33}
\]
This holds even in arbitrary finite nearest-neighbor subgraphs with coefficients at most \(\beta_c\), keeping the original \(\sqrt{V_N}\): it is an upper bound and needs no retained-variance floor. A nonempty near-pair event contributes at least two ordered pairs, so its probability is at most half the right side. The same bound holds for the simple odd set by the actual parity coupling, since distinct odd points are also distinct occurrences in \(\eta\).

For fixed bounded \(t\), all near pairs disappear when \(r_N\to\infty\) and \(r_N^2/\chi_{n_N}\to0\). At growing \(T_N\), the correct sufficient conditions for this **whole point-record** assertion are
\(T_N^2\chi_{r_N}/\chi_{n_N}\to0\) and
\(T_N^4(r_N+1)^3/N^3\to0\).
They are not automatically the OSR28 response-component window. The response proof retained the cancellation in OSR12 and does not bound its root event by this stronger all-pairs event.

The same calculation holds for the OSG18 Poisson-pair reference \(\eta^{\rm G}\) made from the unchanged zero-field two-point function. Its point intensity is \(\mu_x^{\rm G}=b_x\sum_yb_yG_0(x,y)\), and direct Poisson expansion gives
\[
 E\mathcal N_r(\eta^{\rm G})
 =\sum_{|x-y|_\infty\le r}b_xb_yG_0(x,y)
       +\sum_{|x-y|_\infty\le r}\mu_x^{\rm G}\mu_y^{\rm G}.
 \tag{OSR34}
\]
The within-pair term includes loops and their two ordered endpoints. Consequently the reference satisfies OSR33 as well. Near-source dilution is an independent spatial control, but it supplies no positive total-variation distance from that Gaussian-compatible reference. No physical current paths have been assigned to the reference in this calculation.

## 7. Actual fixed-source infinite physical currents and limit order

The finite theorems above already supply complete physical-current statements uniformly over captured outer graphs. Their extension to the original localized field can also be constructed explicitly, rather than inferred from convergence of the odd marginal alone.

Fix a real \(N\) and \(t>0\) first, so \(b=t w_N/\sqrt{V_N}\) is a fixed nonnegative \(\ell^1\) vector. Exhaust by genuine critical free cubes and truncate the source to the cube. Its spin law tends locally to the bounded localized tilt
\[
 \mu_b(d\sigma)=
   \frac{\exp(\sum_zb_z\sigma_z)}
        {E_{\mu_{\beta_c}^{\rm f}}\exp(\sum_zb_z\sigma_z)}
                         \mu_{\beta_c}^{\rm f}(d\sigma).
 \tag{OSR35}
\]
The deterministic \(\ell^1\) tail controls every omitted field factor. The same argument gives convergence of fixed source moments, \(m_x\), \(F_H(x)\), \(v_H\), and the first two scalar count moments. At fixed \(N\) it is uniform on any compact real \(t\) interval for these spin expectations. This is the localized tilt, not the homogeneous positive-field infinite state.

Here is the needed current construction. For finitely many physical edges \(D\) and \(0\le z_e\le1\), the exact vacuum-current generating function is
\[
 E_{\mathbb R_{H,b}^\varnothing}\prod_{e\in D}z_e^{n_e}
 =E_{H,b}\exp\left[\sum_{e=\{v,w\}\in D}
                 J_e(z_e-1)\sigma_v\sigma_w\right],\qquad
 E n_e=J_eG_{H,b}(v,w)\le J_e.
 \tag{OSR36}
\]
The right side converges as a bounded fixed-cylinder spin observable. The mean bound gives tightness on each finite edge set, and its limiting probability generating function uniquely determines the finite count law. Consistency constructs one full physical count process, and the whole exhaustion converges locally to it. This is the same generating-function method explicitly read in the peer ZCC13 and OIA19; no priority or new infinite-current uniqueness theorem is claimed.

For one source \(x\) with \(m_x>0\), insert \(\sigma_x\) in the numerator of OSR36 and divide by \(m_{H,b}(x)\). For sufficiently large boxes that denominator is bounded below by a fixed positive number at this fixed \(N,t,x\); the one-edge mean is bounded by \(J_e/m_{H,b}(x)\). The same tightness and generating-function argument therefore constructs the actual \(\mathbb R_b^{\{x\}}\) as the local limit. Its positive lower denominator is not asserted uniform before OSR24 and OSR3 pay the original scale.

One may include finitely many ghost edges in the same generating function, by adding their bounded local spin perturbations \(b_z(z-1)\sigma_z\). This constructs their joint law with the physical current. In the vacuum, \(E k_z=b_zm_z\le b_z\); in the fixed one-source law, \(E k_z=b_zG_b(x,z)/m_x\le b_z/m_x\). The summable bounds make the total ghost count finite almost surely and control every omitted ghost tail at this fixed source. Thus local physical parity and the full finite ghost parity record pass to the limit. In particular the vacuum odd set is almost surely finite and even. This does not assign even parity to its intersection with a possibly infinite component.

The fixed-site density OSR17 is bounded on the two parity classes whenever \(b_x>0\), and follows for the limiting physical laws by cylinder convergence. For a full response-root mixture, tails of \(b_xm_x\) are bounded by the summable field tail. The identities for \(M_1\) and \(\mu\) pass by the same domination. Consequently OSR16--OSR18 are genuine comparisons of the resulting infinite physical-current laws and their specified root priors; no total-variation convergence of all physical edges in the outer-box exhaustion is claimed.

Finally \(\{C_x\subseteq B_r(x)\}\) is a finite-coordinate event on the lattice: inspect all edges inside the ball and all edges crossing its boundary to determine the root's component there and whether it exits. Its probability therefore passes at fixed \(N,t,x,r\). Alternatively OSR8 applies directly to a confined finite limiting component, followed by the limiting intensity OSR7. For the response-root law, first restrict roots to a fixed finite set, pass the cylinder probabilities, and then use its summable tail. This proves OSR27--OSR30 in the actual infinite localized-field current laws, with the same constants. The entire proof is completed at each fixed \(N,t\) before the all-real \(N\) and field intervals are considered. Their pointwise inequalities already hold for every \(t>0\), so no moving-parameter thermodynamic interchange is needed.

## 8. Contribution, stopped upgrades and direct source scope

The independent input supplied here is OSR27--OSR30: the actual source-conditioned response component leaves a growing ball on the original magnetic interval, with a captured original row, and the full response Palm law is close to its genuine odd-incidence law on that interval. The elementary parity intensity, source switching and the old local Lee--Yang response are credited ingredients. OSR24--OSR25 pay the finite row capture; OSR33 pays a separate actual point-pair spatial error.

Three failures matter for subsequent use.

1. **Deleting the core removes the lower row.** On an isolated retained vertex the physical component is always the singleton, even if its source coefficient is divided by a huge original infinite-volume variance. Its actual magnetization is \(\tanh b_x\), the vacuum odd set is empty, and \(F_H(x)=w_x\). This is an exact counterexample to extending OSR24 or the escape theorem to arbitrary deleted finite graphs. It is not a counterexample to the original critical model.
2. **Growing diameter does not pay a many-source encounter.** The finite one-source component has an odd positive number of ghost-odd sites. Escape gives no lower bound on the probability of at least three such sites, or on the four-odd-site vacuum aggregation already isolated by the peer OIA. Nor does it give the \(N^3\)-scale component volume that would make a bare odd-intensity exponent order one. Physical attachment from remote points remains unestimated.
3. **Source dilution is not a non-Poisson margin.** OSR34 gives the same paid dilution for the Poisson-pair reference. The remaining non-Gaussian task still requires an actual interaction event or pressure response with a uniform positive margin. The present proof contains no assumption or conclusion about the sign limit of the Binder defect.

The author fully read the current AGENTS, ENTRY, problem and input README before formation; AGENTS2 was not read. The complete OSG and SFR main manuscripts were read. FS was read through its complete Sections 1--2 and the following displayed bridge range through line 210; only FS1--FS14 is used. Its corresponding review was read through line 55, including the complete spectral and real-response verification. BS was read through lines 140--290, including the complete reflected-image proof and its scale passage; its review was read through line 55. CS was read through lines 145--345, including the complete whole-space row argument, and its complete review was read. These are retained adopted source contracts, not claims to have freshly reread every primary ancestor. SFR23's full-Schwartz source scale is rederived in OSR22 at the needed level.

At the pinned new peer snapshot, the complete ROH, OIA and ZCC main manuscripts were read for source geometry and overlap. Their source law, regional intensity, source-toggle formula and generating-function construction are explicitly credited in OSR5, OSR7, OSR17 and OSR36. No peer review was counted as personally read; the elementary pieces actually used above were reconstructed directly. ROH's regional zero theorem, OIA's aggregation-to-fourth-defect bound, and ZCC's exact exterior-normalizer theorem are not premises of OSR27. No unread Gaussian-width or magnetic-threshold result is adopted from README navigation.

No new mathematical program, simulation, enumeration or symbolic checker was used. Tool operations were read-only source retrieval, text handling and exact identities; Python, where used, ran through uv. The companion handoff keeps exact source identities, reading boundaries, the initial truncated navigation display and its recovered ROH range. No earlier frozen file or other unit was changed.

The original fixed pure-power normalization, all-real-mesh field law and all real Schwartz mixed moments, a non-Gaussian witness, the full OS/clustering package, smooth separated kernels and complete finite-image Möbius covariance remain unproved. The signed test class in that target has not been narrowed by this manuscript's nonnegative magnetic source.

## Direct reference

- Own OSG: odd-source-gas.md, adopted batch 12, original commit d90ad0b5e398312870dc36ba1bd21c15818af628.
- Own SFR: spatial-field-response.md, same original commit.
- Own local spectral response: field-scale-07.md, FS1--FS14; [review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-field-scale-07.md).
- Own finite capture and all-ratio covariance input: boundary-scale.md, BS11--BS19; [review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-boundary-scale.md). Its previously adopted infrared repair is credited through that review, not newly claimed as a full read here.
- Own whole-space row: cycle-scale.md, CS20--CS22; [review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-cycle-scale.md).
- Peer ROH: [regional-odd-source-count-and-single-color-hit.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/regional-odd-source-count-and-single-color-hit.md), Git blob 22937b26a5cd86427a268a179be2b043718b4bf8.
- Peer OIA: [odd-incidence-aggregation-and-radial-response.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/odd-incidence-aggregation-and-radial-response.md), Git blob 47806305e40f29f686af01624c92b196f93a735b.
- Peer ZCC: [zero-field-complete-component-response.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/zero-field-complete-component-response.md), Git blob 8eb785064936b2f29383ca6025a00cf3a0e805c0.
