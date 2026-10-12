# Projection onto the actual second current and payment of union-support splits

Ising 3.3.1; new P57 author candidate, 2026-10-11 UTC. Mathematical authors: root, p42_signed_bridge and p57_physical_projection_author. **Pending a new complete independent nonauthor review.** This is a newly written manuscript at the exact sources in its companion ledger. It changes no previous frozen text, physical experiment, source law, radius or stop.

**Result.** For the three existing P55 physical carriers, conditioning at a fixed actual heavy answer and integrating only the remaining first current gives a bounded density on the data consisting of the complete actual second current and every already queried first-current count, including the current edge. Consequently, contact visible in those data is paid over all original query indices by the existing cap and original-component neighbourhood bound. Separately, a two-sided target hit in the remaining **actual union of both currents** is paid by the target-boundary partition count. Together with P56's first-current split payment, these estimates remove further specified parts of the original middle fee. A full-source, hidden-first-current complement remains unpaid.

## 1. Exact inherited coefficient and physical reference

Work in the original infinite-volume free, zero-field, nearest-neighbour critical Ising law on \(\mathbb Z^3\), at a fixed real Gaussian scale \(R\ge1\). Put
\(t=\tanh\beta_c\in(0,1)\), \(w_z=e^{-|z|_2^2/(2R^2)}\),
\(V=E(\sum_z w_z\sigma_z)^2\), \(G_0(x,y)=E(\sigma_x\sigma_y)\), and
\(\delta_R=(3V^2-E(\sum_z w_z\sigma_z)^4)/(2V^2)\).
For a fixed finite feasible source set \(B\) on a fixed finite-deletion graph \(J\), write \(g_J(B)=\langle\sigma_B\rangle_J\) and let \(P_J^B\) be its normalized critical integer-current law; \(g_J(\varnothing)=1\).
The original full law \(P^{\rm full}\) samples ordered generating marks \(a,b\) with prior \(w_aw_bG_0(a,b)/V\), independent currents of sources \((a\triangle b,\varnothing)\), and an independent ordered target pair with its true joint prior
\(\pi(x,y)=w_xw_yG_0(x,y)/V\).
The target coordinates are not assumed independent. Ordered repetitions remain; only source boundaries use symmetric difference.

Keep the original nominal NS policy, ordinary completion \(\tau\), pre-separation stop \(T\), CR observation \(\nu\le T\), cap \(\Lambda>1\), common density \(L_k\), initial event \(\mathcal A\), and actual answered decrement
\(h_k=\mathbf1_{\{k<\nu\}}(L_k-L_{k+1})\).
Keep P55's predictable mask
\(m_\lambda=\mathbf1_{\mathcal E_{R,k}}\mathbf1_{\mathsf{Far}_{k,L}}r_{0,k}(x,y)\),
where \(r_0\) is the original no-through probability and \(L\) is the inherited nonnegative integer target radius. Write \(Q_L(z)=\{v:|v-z|_\infty\le L\}\).
Here \(\mathcal C_k\) is the union of components of the queried odd-union graph rooted at \(a,b\), including singleton roots, and
\(\mathsf{Far}_{k,L}=\{\operatorname{dist}_\infty(\{x,y\},\mathcal C_k)>L+1\}\).
The original likelihood is \(R_k=g_H(S_{1,k}\triangle x\triangle y)/(G_0g_H(S_{1,k}))\), with \(\xi=R_0\) and \(L_0=\mathbf1_{\mathcal A}\xi\). In particular
\[
 L_k\le R_k\le\Lambda\quad(k<\nu),\qquad
 \sum_k h_k\le\mathbf1_{\mathcal A}\min\{\xi,\Lambda\}\le\Lambda.
 \tag{PJP1}
\]
The second inequality is the existing CD/CGN completed-density cap pulled back to the original full-current space, not a bound for a predictable \(L_kv_k\) compensator.

At \(\lambda=(k,\beta_k,x,y)\), with the generating marks included in the legal parity history, put
\[
 \begin{gathered}
 H=G\setminus F_k,\quad e=\{u,v\},\quad D=H\setminus e,\quad
 E=\{u,v\},\quad X=x\triangle y,\quad S=S_{1,k},\quad S_2=S_{2,k},\\
 a_i=g_D(S\triangle iE),\quad b_i=g_D(S\triangle X\triangle iE),\\
 d_0=1+t g_D(E),\quad N=a_0+ta_1=d_0s,\quad
 N'=b_0+tb_1=d_0s',\\
 s=g_H(S),\quad s'=g_H(S\triangle X),\quad s_2=g_H(S_2),\\
 p_i=t^ia_i/N,\quad q_i=t^ib_i/N',\quad
 \mathfrak d=a_0b_1-a_1b_0,\quad \eta=\mathbf1_{\{\mathfrak d<0\}},\\
 A=S\triangle\eta E,\quad C=S\triangle X\triangle(1-\eta)E,\quad
 \mathsf P=g_D(A)g_D(C),\quad
 \mathsf Q=g_D(A\triangle E)g_D(C\triangle E),\quad r=\mathsf Q/\mathsf P.
 \end{gathered}
 \tag{PJP2}
\]
As in BSP1--5, divided formulas are used only on \(\mathscr I_+\): a live nonbridge query, \(m_\lambda L_k>0\), and \(|\mathfrak d|>0\). There \(0<r<1\), \(|\mathfrak d|=\mathsf P-\mathsf Q\), and \(\eta\) is the actual original-heavy first parity. All other fee terms are assigned zero before division.

For \(n_k=|O_{1,k}|+|O_{2,k}|\) and the actual finite vacuum all-even parity-cylinder probability \(\zeta_F\), preserve
\[
 \begin{gathered}
 \mu_k(\beta_k)=\frac{w_aw_b}{V}t^{n_k}\zeta_F^2ss_2,\qquad
 \zeta_F=d_0\zeta_{F+e},\\
 \boxed{\mathcal W_\lambda=
 \frac{w_aw_bw_xw_y}{V^2}t^{n_k+1}\zeta_{F+e}^{\,2}
 \frac{s_2}{s'}G_0(x,y)L_km_\lambda},\\
 \mathcal W_\lambda|\mathfrak d|
   =\mu_k\pi p_\eta m_\lambda h_\lambda,\qquad
 h_\lambda=L_kq_{1-\eta}(1-r).
 \end{gathered}
 \tag{PJP3}
\]
The actual \(h_k\) equals \(h_\lambda\) on the sampled heavy answer and is zero on the opposite first answer. Every target-dependent factor remains in the ordered Gaussian sums.

Let \(\epsilon\) be the **actual second** answer. The exact physical completion, from FJA9/BSP6, is
\[
 \begin{gathered}
 T_\epsilon=S_2\triangle\epsilon E,\qquad
 p^{(2)}_\epsilon=\frac{t^\epsilon g_D(T_\epsilon)}{d_0s_2},\qquad
 \alpha_\lambda=P_D^A,\\
 \Pi_\lambda^{\rm orig}
 =\sum_{\epsilon=0}^1p^{(2)}_\epsilon\,
   \mathcal Q_{\lambda,\eta,\epsilon}\otimes
   P_D^A(dn_1)\otimes P_D^{T_\epsilon}(dn_2),\\
 \Pr(N_f^{(i)}=j\mid N_f^{(i)}\bmod2=\varepsilon_f)
 =\frac{\mathbf1_{\{j\equiv\varepsilon_f\ (2)\}}\beta_c^j}
        {j!\phi_{\varepsilon_f}(\beta_c)},\qquad
 \phi_0=\cosh,\quad\phi_1=\sinh .
 \end{gathered}
 \tag{PJP4}
\]
Here \(\mathcal Q\) is the product over both colours on **all** edges in \(F_k\cup\{e\}\). Gluing to \(n_1,n_2\) on \(D\) gives the two complete original currents \(N_1,N_2\), their boundaries \((a\triangle b,\varnothing)\), all old answers, the actual heavy answer and every even positive count. The later original record is read from these same currents. Adaptivity gives no extra density at a fixed legal parity history: all queried edges have already been determined by that history. In particular the remaining first factor is the same \(\alpha_\lambda\) for both values of \(\epsilon\). The auxiliary source \(C\) in PJP2 is never substituted for \(T_\epsilon\).

For clarity retain the existing test current \(\beta_\lambda=P_D^C\), independent of the physical first current only for the test. In the total support of \(P_D^{A,C}\), let \(U\) be the union of the complete components rooted at \(u,v\), and let
\[
 \begin{gathered}
 \mathcal B^+=\{u\nleftrightarrow v,\ A\cap U\ne\varnothing\},\quad
 \varpi=P_D^{A,C}(\mathcal B^+),\quad c=P_D^{A,C}(u\leftrightarrow v),\\
 \mathfrak t_\lambda(n_1)
  =\beta_\lambda(\mathcal B^+\cap T_L\mid n_1),\qquad
 E_{\alpha_\lambda}\mathfrak t_\lambda=\varpi f_\lambda,\quad 0\le f_\lambda\le1 .
 \end{gathered}
 \tag{PJP5}
\]
The coloured \(T_L\) requires a path using only this same first current, inside \(U\), from \(A\cap U\) to \(B_L=Q_L(x)\cup Q_L(y)\). The allocation includes its unchanged exterior factor \(g_{D\setminus U}(A\setminus U)^2\).

Use BSP7's \(z=M^0/|\mathfrak d|\ge0\), \(\omega=(1-z)_+\), where
\(M^0=\mathsf P P_D^{A,C}(u\nleftrightarrow v,A\cap U=\varnothing)\).
The existing source table gives
\(\varpi=1-c-(1-r)z\) and \(c=r(1-\varpi_-)\le r\), where
\(\varpi_-=P_D^{A\triangle E,C\triangle E}(u\nleftrightarrow v)\).
On \(z\le1\), these give \(\varpi=(1-r)\omega+r\varpi_-\).
Consequently the allocation fraction
\(\widehat\rho=(1-r)\omega/\varpi\) lies in \([0,1]\) when \(\omega>0\), and is set to zero otherwise. The original three densities are
\[
 \begin{gathered}
 d_C=\omega\mathfrak t_\lambda/\varpi,\qquad
 d_K=c\mathfrak t_\lambda/\varpi,\qquad
 d_E=\mathbf1_{\{c>1/2\}}(\omega d_K-1)_+,\\
 \bar d_C=E_\alpha d_C=\omega f,\qquad
 \bar d_K=E_\alpha d_K=cf,\qquad
 \bar d_E=E_\alpha d_E\le\omega cf\le1,\\
 0\le\bar d_C,\bar d_K\le1,\qquad
 d_E\le d_C,\qquad
 h_\lambda d_C=L_kq_{1-\eta}\widehat\rho\,\mathfrak t_\lambda .
 \end{gathered}
 \tag{PJP6}
\]
At \(\varpi=0\) every displayed divided density and \(f\) is zero; \(\mathfrak t_\lambda=0\) \(\alpha_\lambda\)-almost surely. At \(\omega=0,\varpi>0\), \(d_K\) need not vanish.

For an original predictable \(0\le b_\lambda\le1\) and any measurable complete-current \(0\le F_\lambda\le1\), write
\[
 \mathcal X_*(bF)=\sum_{\lambda\in\mathscr I_+}
   \mathcal W_\lambda|\mathfrak d|\,b_\lambda
   E_{\Pi_\lambda^{\rm orig}}[d_{X_*}F_\lambda],
 \qquad X_*\in\{C,K,E\}.
 \tag{PJP7}
\]
These denote respectively \(\mathcal C_{\rm attach},\mathcal K_{\rm conn},\mathcal R^\omega\), with the inserted restriction. Each is finite and at most \(J_{0,R}=\sum\mathcal W_\lambda|\mathfrak d|\le3\). Finiteness follows from PJP6 before any signed comparison.

## 2. An exact projection onto physical second-current and queried-first data

Fix \(\lambda\) and its heavy first parity \(\eta\). Let
\[
 \mathcal G_\lambda^{\,2,q1}
 =\sigma\!\left(N_2,\ (N_f^{(1)})_{f\in F_k\cup\{e\}}\right)
 \quad\hbox{under }\Pi_\lambda^{\rm orig}.
 \tag{PJP8}
\]
The first argument is the **complete actual** second current, including its remaining part and all queried second counts. The second argument includes the current first count and all earlier queried first counts. It excludes the first current on \(D\) and any future first-query information depending on that current.

After reordering PJP4, \(\Pi_\lambda^{\rm orig}=\alpha_\lambda\otimes\Upsilon_\lambda\), where \(\Upsilon_\lambda\) is the actual mixture of \(\mathcal Q_{\lambda,\eta,\epsilon}\) and \(P_D^{T_\epsilon}\). Thus \(\mathcal G_\lambda^{\,2,q1}\) is measurable in the second factor and
\[
 E_{\Pi_\lambda^{\rm orig}}[d_{X_*}\mid
       \mathcal G_\lambda^{\,2,q1}]=\bar d_{X_*,\lambda}\le1,\qquad
 E_{\Pi_\lambda^{\rm orig}}[d_{X_*}F_\lambda]
       =\bar d_{X_*,\lambda}E_{\Pi_\lambda^{\rm orig}}F_\lambda
 \tag{PJP9}
\]
whenever \(F_\lambda\) is measurable in PJP8. This is conditional independence **at this fixed history**, not unconditional independence of the second current from the original adaptive record.

Using PJP3 and restoring the disjoint actual histories and answers therefore gives the exact identity
\[
 \boxed{\mathcal X_*(bF)
 =E_{P^{\rm full}}\sum_k h_km_{\lambda_k}b_{\lambda_k}
          \bar d_{X_*,\lambda_k}F_{\lambda_k}.}
 \tag{PJP10}
\]
Here all variables, including the data used by \(F_{\lambda_k}\), are evaluated on the same original full sample. Scores are zero on excluded indices; the actual \(h_k\) already selects the heavy branch. No \(L_kv_k\) compensation is used. The physical density \(d_{X_*}\) itself is not asserted to be at most one, and PJP9 does not give domination on arbitrary first-current-dependent events.

Define on that sample
\[
 \begin{gathered}
 J_k^{\,2,q1}=\operatorname{supp}_+(N_2)
       \ \cup\ \operatorname{supp}_+(N_1|_{F_k\cup\{e_k\}}),\\
 \mathsf V_k=\{a\text{ or }b\longleftrightarrow B_L
                          \text{ in }J_k^{\,2,q1}\}.
 \end{gathered}
 \tag{PJP11}
\]
The notation \(J_k^{\,2,q1}\) is a physical graph, not the query horizon used below. The event \(\mathsf V_k\) is measurable in PJP8. By SG43/GN10 every vertex of the queried odd genealogy \(\mathcal C_k\) is connected to one of the original roots by old queried odd edges. First-colour such edges are in \(F_k\), and second-colour such edges are in \(N_2\); all are in \(J_k^{\,2,q1}\). Both original roots belong to \(\mathcal C_k\). Hence \(\mathsf V_k\) equivalently tests a connection from \(\mathcal C_k\) to \(B_L\) in this graph.

Let \(K\) be the original complete generating union component, and put
\(\mathsf{Bad}_L=\{\operatorname{dist}_\infty(\{x,y\},K)\le L+1\}\).
Since \(J_k^{\,2,q1}\) is a subgraph of the original total positive support,
\[
 \mathsf V_k\subset\{K\cap B_L\ne\varnothing\}
      \subset\mathsf{Bad}_L,\qquad
 P^{\rm full}(\mathsf{Bad}_L)\le b_R(L)
     :=\min\{1,16(2L+3)^3\delta_R\}.
 \tag{PJP12}
\]
These are the existing GN/CGN neighbourhood event and bound. Equations PJP1, PJP6 and PJP10 give, simultaneously for all three carriers and every such \(b\),
\[
 \boxed{\mathcal X_*(b\,\mathbf1_{\mathsf V})
       \le E_{P^{\rm full}}\!\left[\Big(\sum_k h_k\Big)
                                     \mathbf1_{\mathsf{Bad}_L}\right]
       \le\Lambda b_R(L).}
 \tag{PJP13}
\]
This covers all query indices and requires no initial \(L^p\) hypothesis or query-count moment. The already proved complete-sample cap is the mechanism used after projection; it is not a new general cap theorem. The current first magnitude may appear in \(\mathsf V\) because PJP9 integrates \(n_1\) on \(D\), rather than that magnitude.

## 3. Two-sided hits in the remaining actual union

Let \(C_u^\Sigma,C_v^\Sigma\) be the endpoint components of the physical positive support of \(n_1+n_2\) on \(D\), with \(n_2\) drawn from the true \(P_D^{T_\epsilon}\). Define
\[
 \begin{gathered}
 \mathsf T_{\Sigma,k}
   =\{u\nleftrightarrow v\text{ in }n_1+n_2,\quad
       C_u^\Sigma\cap B_L\ne\varnothing,\quad
       C_v^\Sigma\cap B_L\ne\varnothing\},\\
 \mathsf{DS}_{\Sigma,k}
   =\mathsf T_{\Sigma,k}\cap\{N_{e_k}^{(1)}+N_{e_k}^{(2)}>0\}.
 \end{gathered}
 \tag{PJP14}
\]
The two distinct components may meet the same target ball. These events use the actual pair, not the test pair \((A,C)\).

First condition on \(\lambda,\eta,\epsilon\). Both \(d_{X_*}\) and \(\mathsf T_\Sigma\) are independent of the current two magnitudes under PJP4. The probability that the two current query counts have positive sum is
\[
 a_{\eta,\epsilon}=
 \begin{cases}
  1-\operatorname{sech}^2\beta_c=t^2,&\eta=\epsilon=0,\\
  1,&\eta+\epsilon\ge1.
 \end{cases}
\]
Integrating only these two magnitude factors, and then the other normalized queried-count factors, yields
\[
 \begin{aligned}
 \mathcal X_*(b\,\mathbf1_{\mathsf{DS}_\Sigma})
 &=\sum_\lambda\mathcal W_\lambda|\mathfrak d|b_\lambda
    \sum_{\epsilon=0}^1p^{(2)}_\epsilon a_{\eta,\epsilon}
    E_{P_D^{A,T_\epsilon}}[d_{X_*}\mathbf1_{\mathsf T_\Sigma}]\\
 &\ge t^2\mathcal X_*(b\,\mathbf1_{\mathsf T_\Sigma}).
 \end{aligned}
 \tag{PJP15}
\]
The actual \(p^{(2)}_\epsilon\), \(T_\epsilon\) and outer coefficient remain. An arbitrary restriction depending on either current query magnitude is not admitted in this thinning step. In particular we do not thin \(\mathsf V\), the final union of events, or a random set involving \(K\).

For \(C\), PJP3 and PJP6 give the exact positive-count mean
\[
 \mathcal C(b\,\mathbf1_{\mathsf{DS}_\Sigma})
 =\sum_\lambda\mu_k\pi p_\eta m_\lambda b_\lambda
   E_{\Pi_\lambda^{\rm orig}}
    [L_kq_{1-\eta}\widehat\rho\,\mathfrak t_\lambda
                                      \mathbf1_{\mathsf{DS}_\Sigma}].
 \tag{PJP16}
\]
Restore the actual histories using PJP3--4 **before** using a pathwise count. This restoration does not apply PJP9 to the first-current-dependent event \(\mathsf{DS}_\Sigma\). Now fix that full sample and the ordered targets. For \(L\ge1\), with \(\partial_{\rm in}Q_L(z)=\{v:|v-z|_\infty=L\}\), put
\[
 Z_L=\partial_{\rm in}Q_L(x)\cup\partial_{\rm in}Q_L(y),\qquad
 Z_L^K=Z_L\cap K,
\]
and for \(L=0\) put \(Z_0=\{x,y\}\), \(Z_0^K=Z_0\cap K\). This random finite set is fixed throughout this one run.

Let \(\mathcal N_k^\Sigma(Z)\) count equivalence classes of the finite vertex set \(Z\) under connectivity in the remaining actual union support on \(H_k\); retain isolated sites and set \(\mathcal N_k^\Sigma(\varnothing)=0\). Deleting one physical edge removes all its copies in both colours. Its count increases by one precisely when that edge is positive, is a bridge of the remaining union support, and both new sides meet \(Z\). Otherwise the count is unchanged. This elementary finite-set partition statement does not require finite ambient support components.

On \(\mathsf{Far}_{k,L}\cap\mathsf{DS}_{\Sigma,k}\), the positive actual edge touches \(\mathcal C_k\subset K\). Both endpoints and both of their remaining union components therefore belong to \(K\). Far puts both endpoints outside both target cubes. Each component's path into a cube meets its inner boundary, so both new sides meet \(Z_L^K\). The same argument uses the target point itself when \(L=0\). Consequently every finite horizon \(n\) satisfies
\[
 \sum_{k<\nu\wedge n}\mathbf1_{\mathsf{Far}_{k,L}}
                         \mathbf1_{\mathsf{DS}_{\Sigma,k}}
 \le\mathcal N_{\nu\wedge n}^\Sigma(Z_L^K)-\mathcal N_0^\Sigma(Z_L^K)
 \le(|Z_L^K|-1)_+ .
 \tag{PJP17}
\]
Other edge deletions only refine this partition. The inequality covers empty or singleton \(Z_L^K\), zero-count queries and the retained crossing answer. Increasing \(n\) gives the full sum with no lifetime moment. As in BSP16, \(Z_L^K\) is a counting device on a fixed full sample, not a predictable set or an invariant of magnitude resampling.

Since \(m\le\mathbf1_{\mathsf{Far}}\), \(b,q_{1-\eta},\widehat\rho,\mathfrak t\le1\) and \(L_k\le\Lambda\), the restored mean PJP16 is at most \(\Lambda E|Z_L^K|\). The existing GN6--9 one-visit law gives
\[
 \mu(z\in K)=F_z^2/V\le q_*=\lambda_R^2/V\le8\delta_R,\qquad
 F_z=\sum_aw_aG_0(a,z),\quad \lambda_R=F_0 .
\]
The joint target pair is independent of \(K\). Averaging over that original prior, and using a union bound rather than independence between its coordinates, gives
\[
 E|Z_L^K|\le s_Lq_*,\qquad
 s_L=\begin{cases}48L^2+4,&L\ge1,\\2,&L=0.\end{cases}
 \tag{PJP18}
\]
Indeed an integer-radius inner boundary has \((2L+1)^3-(2L-1)^3=24L^2+2\) vertices. Overlap of the translated boundaries can only decrease the left side. The Gaussian calibration is the actual infinite critical full-Gaussian theorem, not an assertion for arbitrary finite free boxes.

Combining PJP15--18 and \(d_E\le d_C\) proves the all-index union-support payment
\[
 \boxed{\mathcal C(b\,\mathbf1_{\mathsf T_\Sigma}),
        \ \mathcal R^\omega(b\,\mathbf1_{\mathsf T_\Sigma})
        \le t^{-2}\Lambda s_Lq_* .}
 \tag{PJP19}
\]

## 4. The three-event union and one ordinary-loss payment

Let \(\mathsf T_{1,k}\) be P56's event that the two distinct components of \(u,v\) in the remaining **first** current on \(D\) both meet \(B_L\). BSP19 gives, with \(a_\beta=1-\operatorname{sech}\beta_c>0\),
\[
 \mathcal C(b\,\mathbf1_{\mathsf T_1}),
 \ \mathcal R^\omega(b\,\mathbf1_{\mathsf T_1})
 \le a_\beta^{-1}\Lambda s_Lq_* .
\]
This is the inherited first-support split result, not an additional new P57 count. No nesting between \(\mathsf T_1\) and \(\mathsf T_\Sigma\) is needed. If the actual remaining second-current endpoint components alone both meet \(B_L\), an endpoint in \(\mathcal C_k\) already connects to \(B_L\) via \(N_2\); that event is contained in \(\mathsf V_k\) and receives no separate fee.

Put
\[
 \mathsf I_k=\mathsf V_k\cup\mathsf T_{1,k}\cup\mathsf T_{\Sigma,k},
 \qquad
 \varepsilon_R(L)=\Lambda b_R(L)
       +(a_\beta^{-1}+t^{-2})\Lambda s_Lq_* .
 \tag{PJP20}
\]
Nonnegative union domination, PJP13, PJP19 and BSP19 give
\(\mathcal C(b\mathbf1_{\mathsf I}),
 \mathcal R^\omega(b\mathbf1_{\mathsf I})\le\varepsilon_R(L)\).

For the connected carrier use BSP18 once on the **entire** selected event. For any complete-current \(0\le F_\lambda\le1\),
\[
 (c-\omega)_+\le z,\qquad
 E_{\Pi_\lambda^{\rm orig}}
       [(\mathfrak t_\lambda/\varpi)F_\lambda]\le f_\lambda\le1,\qquad
 \mathcal K(bF)\le\mathcal C(bF)+t^{-2}\ell_R .
 \tag{PJP21}
\]
At \(\varpi=0\) the divided conditional integrand is zero by convention; the scalar inequality needs no division. The last inequality follows by integrating the nonnegative difference bound before subtracting the finite measures, and using the unchanged full-coefficient input
\(\sum_\lambda\mathcal W_\lambda M^0\le t^{-2}\ell_R\), \(\ell_R\le\delta_R\), from FJA19/BSP18. It retains \(s_2/s'\); neither thinning constant multiplies this ordinary budget. Taking \(F=\mathbf1_{\mathsf I}\) gives
\[
 \boxed{\begin{aligned}
 \mathcal C(b\mathbf1_{\mathsf I}),
 \ \mathcal R^\omega(b\mathbf1_{\mathsf I})
    &\le\min\{J_{0,R},\varepsilon_R(L)\},\\
 \mathcal K(b\mathbf1_{\mathsf I})
    &\le\min\{J_{0,R},\varepsilon_R(L)+t^{-2}\ell_R\}.
 \end{aligned}}
 \tag{PJP22}
\]
The restrictions overlap; the proof never treats their individual ordinary-loss upper bounds as disjoint budgets.

At the unchanged radius and cap
\[
 L=L_\delta=\left\lfloor
  \frac{\gamma\log(1/\delta_R)}{12|\log t|}\right\rfloor,\qquad
 \Lambda=\delta_R^{-\theta},\qquad
 \gamma=\alpha+\theta/2\in(0,1),\quad0<\theta<1,
\]
the first term of \(\varepsilon_R\) is
\(O(\delta_R^{1-\theta}\log^3(1/\delta_R))\);
its two split terms are \(O(\delta_R^{1-\theta}\log^2(1/\delta_R))\).
Thus PJP22 tends to zero on any specified positive-deficit collapse family of the original model. No such family is constructed. This changes no physical radius rule, retained mark test or stop, and supplies no initial-moment or positive-mass hypothesis for a lower theorem.

## 5. One paid region after the existing early and late estimates

For an integer \(J\ge0\) and \(B_{\rm clk}>0\), retain P55's original pre-answer Gaussian clock
\(\mathcal A_k=\sum_{j<k,j<T}w_R(z_j)\), its actual nominal origins \(z_j\), and scale \(\lambda_R=\sum_z w_R(z)G_0(0,z)\). Define
\[
 \begin{gathered}
 \mathsf M_k=\{k\ge J,\ \mathcal A_k\le B_{\rm clk}\lambda_R\},\\
 \mathsf{Paid}_k
 =\{k<J\}\cup\{k\ge J,\ \mathcal A_k>B_{\rm clk}\lambda_R\}
       \cup(\mathsf M_k\cap\mathsf I_k),\\
 \mathsf{Paid}_k^c=\mathsf M_k\cap\mathsf I_k^c .
 \end{gathered}
 \tag{PJP23}
\]
These are restrictions of the same fee. Neither clock boundary nor query horizon is an additional experimental stop.

Use only the already adopted FJA16 and FJA24 for \(C\): its early part is at most \(J\Lambda b_R(L)\), and its late-clock part is at most \(\min\{c_R,2160/B_{\rm clk}^2\}\), where \(c_R=3-2\delta_R\). The latter is FJA's imported all-real LC theorem with the correctly averaged bounded original score. Its proper-\(Q\) and root-mass ancestry is retained; no new ancestor review is asserted here. PJP22 with the predictable middle mask bounds \(C(\mathsf M\cap\mathsf I)\) by \(\varepsilon_R(L)\). Hence
\[
 \mathcal C(\mathbf1_{\mathsf{Paid}}),
 \ \mathcal R^\omega(\mathbf1_{\mathsf{Paid}})
 \le J\Lambda b_R(L)+\min\{c_R,2160/B_{\rm clk}^2\}
                         +\varepsilon_R(L).
\]
Now apply PJP21 a single time to \(\mathbf1_{\mathsf{Paid}}\), instead of adding separate connected-carrier estimates. With
\(\mathcal K_{\rm rem}:=\mathcal K(\mathbf1_{\mathsf M\cap\mathsf I^c})\),
the exact partition and its consequence are
\[
 \boxed{\begin{aligned}
 \mathcal K&=\mathcal K(\mathbf1_{\mathsf{Paid}})+\mathcal K_{\rm rem},\\
 \mathcal K&\le\mathcal K_{\rm rem}
      +J\Lambda b_R(L)+\min\{c_R,2160/B_{\rm clk}^2\}
      +\varepsilon_R(L)+t^{-2}\ell_R .
 \end{aligned}}
 \tag{PJP24}
\]
Thus there is still exactly one ordinary loss even after the existing early/late payments are included. The analogous \(C,E\) partitions use their own complementary fees and omit that ordinary term. At P55's prescribed \(J=\lfloor\delta_R^{-a}\rfloor\), \(0<a<1-\theta\), and any deterministic \(B_{\rm clk}\to\infty\), all displayed errors vanish along the specified collapse family. This says nothing about the size of the exact complementary fee.

## 6. The retained full-source complement

Because \(\mathsf I^c\) depends on both actual currents and queried magnitudes, its conditional mean must retain the entire kernel:
\[
 \begin{aligned}
 f_{{\rm rem},\lambda}
 &=\frac1{\varpi_\lambda}
 E_{\Pi_\lambda^{\rm orig}}
     [\mathfrak t_\lambda(n_1)\mathbf1_{\mathsf I_\lambda^c}]\\
 &=\frac1{\varpi_\lambda}\sum_{\epsilon=0}^1p^{(2)}_\epsilon
 \int\mathcal Q_{\lambda,\eta,\epsilon}(d\mathbf j)
 \int P_D^A(dn_1)P_D^{T_\epsilon}(dn_2)\,
       \mathfrak t_\lambda(n_1)
       \mathbf1_{\mathsf I_\lambda^c}(\mathbf j,n_1,n_2),
 \qquad 0\le f_{{\rm rem},\lambda}\le f_\lambda\le1 .
 \end{aligned}
 \tag{PJP25}
\]
Set it to zero at \(\varpi=0\). The exact remaining connected fee is
\[
 \boxed{\mathcal K_{\rm rem}
 =\sum_{\substack{\lambda\in\mathscr I_+\\
          k\ge J,\ \mathcal A_k\le B_{\rm clk}\lambda_R}}
 \frac{w_aw_bw_xw_y}{V^2}t^{n_k+1}\zeta_{F+e}^{\,2}
 \frac{s_2}{s'}G_0(x,y)L_km_\lambda|\mathfrak d|\,
             c_\lambda f_{{\rm rem},\lambda}.}
 \tag{PJP26}
\]
The original heavy coefficient, all four Gaussian weights, \(s_2/s'\), true second source, auxiliary allocation and its exterior square remain. The physical inverse \(\varpi^{-1}\) remains inside PJP25. It is not legitimate to replace that joint conditional integral by only an \(\alpha_\lambda\) average of a first-current event.

BSP11--14 imply that on any positive carrier density the remaining first current separates \(u,v\) and has a path from an old \(S_{1,k}\)-source to \(B_L\); the pre- and post-answer source-to-ball indicators both equal one. Since \(S_{1,k}\subset\mathcal C_k\), joining that source to an original root through old queried odd edges gives an original full-sample root-to-target path. On \(\mathsf V^c\), every such path needs some as yet unqueried first-current positive edge on \(D\); the data graph PJP11 alone supplies none.

On \(\mathsf T_1^c\) at most one first-current query-root component meets \(B_L\), while the coloured witness may lie in another first-current component inside the auxiliary \(U\). On \(\mathsf T_\Sigma^c\), either the remaining actual union connects \(u,v\), or it separates them and at most one endpoint union component meets \(B_L\). In the connected alternative, the connection necessarily uses some actual second-current support because the first current alone separates the endpoints. The boundary partition count does not pay these remaining cases. The Boolean attachment persistence is a structural fact, not a prohibition on all other possible potentials.

All statements are evaluated directly on the already constructed critical current laws. The local magnitude factorization and finite-set partition proof are valid first on finite free graphs; the new argument uses their exact critical kernels and the same original full samples, rather than passing nonlocal bridge indicators through bare cylinder convergence. The source-parity statement inherits BSP's fixed-source finite-component justification through KS. Countably many finite histories and ordered marks permit a common null set. Nonnegative conditional integrals and the finite common mass justify the complete history and full four-Gaussian sums at fixed \(R\), without a mean lifetime or an unproved score-free \(\sum\mathcal W\mathsf P\) bound.

Ties, common forced bridges and excluded zero-cost indices are assigned zero before division. Empty \(A\) gives no coloured attachment; BSP's finite-component parity also makes the carriers vanish when \(S=\varnothing\). Empty \(C\) is the prescribed auxiliary source, and empty actual second sources are retained as such without resetting other cases. Generating diagonals have no nominal queries; target diagonals have zero mismatch. Other repeated physical labels are included. The crossing answer is included only for \(k<\nu\), with its live pre-answer cap.

No small upper bound for PJP26, positive mass for any of its sectors, or identification of these densities with the native source-response \(\chi_k\), its bounded response \(f_{{\rm resp},k}\), or an odd residual spin is proved. Nonattachment carriers and the whole original source-cost problem remain. All original O1--O5 obligations remain open.

## 7. Attribution and bounded duplication

PAK/PRJ own the all-count conditional completion and physical first-current densities; FJA reconstructs the precise coefficient, bounded averages, finite-query estimate and ordinary-loss payment used here. BSP supplies the prior first-support split payment and source persistence. CD/CGN and the equal-status CGL composition already supply the general completed-sample cap for a future original-\(K\) event. GN/TH supply the original-\(K\) neighbourhood and one-visit inputs. These are not new P57 mechanisms.

The narrow additions are the PJP8--13 projection onto the specified actual-second/queried-first data and its concrete contact event, and the PJP14--19 count for the remaining **actual union**, with exact double-magnitude factor \(t^2\). PJP20--26 combine these with the inherited first-support split and early/late estimates while spending the ordinary loss once and retaining the exact complement.

The author personally read the complete immutable FJA, BSP main and ledger, BSP's renewed report/audit/identity receipt, CGN, GN, SG, CGL and CGL review. The ledger gives exact identities and ranges. Bounded CC/FIR/STC and IRM deduplication results supplied by the concurrent intake agent remain attributed reports, not this author's whole-file readings or new proof premises. The original corridor/retained-mark proposal is already covered by IRM and is excluded from this manuscript. No whole-repository priority claim is made.

Root supplied the original-law formulations and scope, and checked the combined one-ordinary-loss region. The earlier specific projection and actual-union derivations are credited to root and p42_signed_bridge as reported in the task handoff; no lost raw manuscript is reconstructed. The present author reconstructed the proof from the fetched source bodies, checked the measurability and full-sample order, and wrote this new main and ledger. All are author contributions and contribute zero independent votes. No mathematical program, simulation, enumeration or formal checker was used; exact UTF-8/SHA bookkeeping is not proof verification. This P57 pair requires its own complete nonauthor review before adoption.
