# A deterministic window modulus for pair augmentation

Written 2026-10-06. This note continues the frozen [exact singleton-product transport proof](exact-singleton-product-transport.md). It proves that the augmentation gain \(\alpha\) in that proof tends uniformly to zero when a fixed odd number of ports escape from two fixed roots in the actual critical nearest-neighbor model on \(\mathbb Z^3\). The bound uses the already proved nonroot window estimate and an actual finite-domain two-point truncation difference. No pure-power asymptotic, doubling property, or new ratio-mixing hypothesis is imposed.

A mixed-domain switching identity also gives an exterior minorization for a current with a fixed local source pair versus a vacuum current. It controls a local parity score in the vacuum color, uniformly after adjoining any independent current. The analogous sourced-color score in the odd-root translation problem retains a different normalization and is not controlled by this result.

## 1. Finite objects and the truncation difference

Begin on a finite connected zero-field ferromagnetic graph \(G\), with positive finite couplings. Use the complete current weights, partition functions, and normalized laws from the exact transport note:

\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\quad
Z_A=\sum_{\partial n=A}w(n),\quad
g_A=Z_A/Z_0,\quad
\mu_A=w/Z_A,\quad Q^{A,B}=\mu_A\otimes\mu_B.
\tag{1}
\]

Let \(u,w\) be distinct roots, and let \(P\) be an odd set of \(k\) distinct ports disjoint from them. Put

\[
A_x=\{x\}\cup P,\quad f_x=g_{A_x},\quad
Q_x=Q^{0,A_x},\quad
K_x=|P\cap C_x|,\quad
\Omega_x=E_{Q_x}K_x,\quad g=G_{uw}.
\]

All components are components of the positive support of the actual integer total current. Set

\[
\widetilde Q_w=Q^{A_w,\{u,w\}},\qquad
\alpha_u=E_{\widetilde Q_w}K_w-\Omega_w.
\tag{2}
\]

The exact transport note proves

\[
\alpha_u=E_{Q_w}M_u+\sum_{p\in P}\Gamma_p\geq0,
\qquad
M_u=|P\cap C_u|\mathbf1_{\{w\notin C_u\}},
\tag{3}
\]

where

\[
\Gamma_p=
\sum_{\substack{S\ni p\\S\cap\{u,w\}=\varnothing}}
Q_w(C_p=S)
\left[1-\frac{G_{uw}(G\setminus S)}{G_{uw}(G)}\right]
\geq0.
\tag{4}
\]

The source law in (4) is \(Q_w\); after exchanging colors its fixed first source set is \(A_w\). On a deleted record \(C_p=S\), this current may have nonempty inside sources \(A_w\cap S\). Their full constrained inside weight and full first-current outside partition cancel between the two compared laws. The deletion is required to avoid the newly added pair \(\{u,w\}\), not to avoid \(A_w\).

Let \(W\) contain \(u,w\), avoid \(P\), and induce a subgraph in which \(G_{uw}(W)>0\). Define

\[
b_W(G)=1-\frac{G_{uw}(W)}{G_{uw}(G)}\in[0,1].
\tag{5}
\]

The correlation \(G_{uw}(W)\) uses free boundary on the induced graph \(G[W]\). If it vanishes, all bounds below still hold with \(b_W=1\); identities involving a current sourced at \(u,w\) on \(W\) are then replaced by their trivial zero-coefficient case.

Define the nonroot window multiplicity by counting ports, rather than components:

\[
M_W=\sum_{p\in P}
\mathbf1_{\{w\notin C_p,\ C_p\cap W\ne\varnothing\}}.
\tag{6}
\]

The explicitly wired exterior count is

\[
\widehat K_W=\sum_{p\in P}\mathbf1_{\{p\leftrightarrow W\}}
=K_w+M_W.
\tag{7}
\]

In (7), the hitting event may be read in the full total current or in the graph retaining only edges outside \(E(W)\), with \(W\) wired: a path reaches \(W\) for the first time along edges with at least one endpoint outside \(W\). Crossing edges are retained. Hence \(\widehat K_W\) is measurable with respect to the total-current exterior \(E(G)\setminus E(W)\).

## 2. The window decomposition, including its compensation

Define the part of (4) coming from components entirely outside the window:

\[
\mathcal V_W=
\sum_{p\in P}\sum_{\substack{S\ni p\\S\cap W=\varnothing}}
Q_w(C_p=S)
\left[1-\frac{G_{uw}(G\setminus S)}{g}\right].
\tag{8}
\]

Every such deleted graph still contains \(G[W]\). GKS domain monotonicity therefore gives

\[
0\leq 1-\frac{G_{uw}(G\setminus S)}{g}\leq b_W(G).
\]

Summing the corresponding port probabilities yields

\[
\boxed{
0\leq\mathcal V_W
\leq (k-E_{Q_w}\widehat K_W)b_W(G)
\leq(k-1)b_W(G).
}
\tag{9}
\]

The last step uses \(K_w\geq1\) and \(\widehat K_W\geq K_w\).

The remaining components in (4) meet \(W\) but avoid both roots. Their unweighted port count is exactly \(M_W-M_u\), configuration by configuration. Indeed, \(M_W\) counts every nonroot port component that meets \(W\); since \(u\in W\), the components that must be removed because they contain \(u\) contribute exactly \(M_u\). Each port is counted once, including when its component hits several boundary vertices.

The loss factor in brackets in (4) lies in \([0,1]\). Combining this pointwise count with (3) proves the sharper window bound

\[
\boxed{
0\leq\alpha_u-\mathcal V_W\leq E_{Q_w}M_W,
\qquad
0\leq\alpha_u\leq
E_{Q_w}M_W+(k-E_{Q_w}\widehat K_W)b_W(G).
}
\tag{10}
\]

Thus the \(E M_u\) term has been absorbed without paying for it a second time. In particular,

\[
\alpha_u\leq E_{Q_w}M_W+(k-1)b_W(G).
\tag{11}
\]

This proof does not assume that the pair augmentation is supported within \(W\). Currents in \(\widetilde Q_w\) are still drawn on the entire graph. The deterministic subgraph \(W\) is used only for the lower bound on the surviving two-point correlation after a remote component is deleted.

## 3. Passage to the actual critical state and a uniform modulus

Fix \(u,w\in\Lambda_{R_0}\subset\mathbb Z^3\), where \(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\). The roots, then a finite port set \(P\), are fixed before taking free-box exhaustion. Let

\[
g=G_{uw}(\mathbb Z^3,\beta_c)>0,\qquad
b_R=1-\frac{G_{uw}(\Lambda_R,\beta_c,\mathrm{free})}{g}.
\tag{12}
\]

GKS monotonicity and the definition of the critical free state give \(b_R\downarrow0\) as \(R\to\infty\). This uses convergence of a fixed pair correlation, with no rate assumed.

For a finite set \(S\) avoiding the roots, define the deleted-domain correlation precisely by

\[
G_{uw}(\mathbb Z^3\setminus S)
=\lim_{L\to\infty}G_{uw}(\Lambda_L\setminus S,\beta_c,\mathrm{free}).
\tag{13}
\]

The limit exists by GKS and boundedness. It may be zero if the deletion disconnects the marked vertices. If \(S\cap\Lambda_R=\varnothing\), it is at least the free correlation in \(\Lambda_R\), which is the comparison required in (9).

The fixed-source free-current convergence and almost sure finiteness of the marked components of \(Q_x=\mu_0\otimes\mu_{A_x}\) are the inputs already audited in [annealed-domain-mixing.md, Section 3](annealed-domain-mixing.md) and [source-multiplicity-response.md](source-multiplicity-response.md). For each fixed finite \(S\), the record \(C_p=S\) is determined by finitely many inside and crossing-edge support conditions. Its probability and its finite deleted correlation therefore pass to their critical limits. Almost sure finiteness of the marked component permits the resulting nonnegative record sum over all finite \(S\).

No separate finiteness assertion for an arbitrary augmented union is needed. The switching identity in the exact transport note identifies its total law as

\[
\mathcal L_{\widetilde Q_w}(N)
=\mathcal L_{Q_u}(N\mid u\leftrightarrow w),
\qquad
q_u:=Q_u(u\leftrightarrow w)=g\,\frac{f_w}{f_u}>0.
\tag{14}
\]

Equivalently, one may define the augmented total law in (14) through that conditional law. The bounded port counts then converge through fixed-component records. This justifies (3)–(11) in the prescribed critical state. It does not use finiteness of a general three-current union.

For every \(0<\kappa<1/3\), the previously proved nonroot window estimate gives

\[
\mathcal B_{\kappa,k}(R,m)
:=C_\kappa\binom{k}{2}R^2(m-R)^{-\kappa}
\quad\text{with}\quad
E_{Q_w}M_{\Lambda_R}\leq\mathcal B_{\kappa,k}(R,m),
\tag{15}
\]

whenever \(R_0\leq R<m\) and \(P\subset\mathbb Z^3\setminus\Lambda_m\). The proof sums the root-excluding pair bound over the inner boundary of \(\Lambda_R\). Every boundary vertex is at distance at least \(m-R\) from every port, and the number of boundary vertices is \(O(R^2)\). The constants are independent of the ports' mutual directions and separations.

Consequently, for every fixed odd \(k\),

\[
\boxed{
\sup_{\substack{|P|=k\\P\cap\Lambda_m=\varnothing}}
\alpha_u(P)
\leq
\mathcal B_{\kappa,k}(R,m)+(k-1)b_R
\qquad(R_0\leq R<m).
}
\tag{16}
\]

This is a deterministic two-scale modulus. In particular, the right side can be minimized over the indicated integer radii. Taking

\[
R(m)=\left\lfloor m^{\kappa/4}\right\rfloor
\]

for sufficiently large \(m\) gives

\[
\boxed{
\sup_P\alpha_u(P)
\leq C_{\kappa,k}m^{-\kappa/2}
+(k-1)b_{\lfloor m^{\kappa/4}\rfloor}
\longrightarrow0.
}
\tag{17}
\]

Since \(0\leq\sum_p\Gamma_p\leq\alpha_u\), the same uniform \(o(1)\) conclusion holds for the total component-deletion gain. At \(k=1\), \(M_W\), \(\alpha_u\), and every \(\Gamma_p\) vanish.

If a separate estimate \(b_R\leq C R^{-\zeta}\), with \(\zeta>0\), becomes available, choosing \(R\) of order \(m^{\kappa/(2+\zeta)}\) in (16) would give

\[
\alpha_u=O\!\left(m^{-\kappa\zeta/(2+\zeta)}\right).
\tag{18}
\]

Equation (18) is only a conditional consequence. No such polynomial truncation estimate for the present three-dimensional pair is asserted here.

## 4. What DSS and the DLR equations give for \(b_R\)

There is a valid boundary-magnetization upper bound, but it does not automatically produce a three-dimensional rate. Let \(W\) be finite, and let \(\eta\) be the exterior spins in a Gibbs state of the nearest-neighbor zero-field model. Its conditional law inside \(W\) is the finite Ising model on \(G[W]\) with fields

\[
h_x^\eta=\beta_c\sum_{\substack{y\notin W\\y\sim x}}\eta_y.
\tag{19}
\]

These fields may have either sign. Write \(h_x^+=\beta_c|\{y\notin W:y\sim x\}|\), and \(m_W^+(x)=\langle\sigma_x\rangle_{W,h^+}\). Field monotonicity and spin-flip symmetry imply

\[
-m_W^+(x)\leq\langle\sigma_x\rangle_{W,h^\eta}
\leq m_W^+(x)
\qquad\text{for every }\eta.
\tag{20}
\]

Ding–Song–Sun, [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3), applies to arbitrary signed finite fields and gives

\[
\operatorname{Cov}_{W,h^\eta}(\sigma_u,\sigma_w)
\leq G_{uw}(W,\mathrm{free}).
\tag{21}
\]

Thus every exterior condition satisfies

\[
\begin{aligned}
\langle\sigma_u\sigma_w\rangle_{W,h^\eta}
&=\operatorname{Cov}_{W,h^\eta}(\sigma_u,\sigma_w)
+\langle\sigma_u\rangle_{W,h^\eta}
\langle\sigma_w\rangle_{W,h^\eta}\\
&\leq G_{uw}(W,\mathrm{free})+m_W^+(u)m_W^+(w).
\end{aligned}
\]

Average over \(\eta\) using the DLR equation. For the specified free bulk state, GKS supplies the other inequality, so

\[
\boxed{
0\leq g-G_{uw}(W,\mathrm{free})
\leq m_W^+(u)m_W^+(w),\qquad
b_W\leq\frac{m_W^+(u)m_W^+(w)}{g}.
}
\tag{22}
\]

Using GHS only for nonnegative fields in (21) would not justify this conditioning step: the exterior fields in (19) are signed. DSS supplies precisely that missing hypothesis.

The general boundary-magnetization-square mechanism is already present in the literature. In [van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), dated 16 December 2025, Section 3.3, Lemma 3.3 bounds a local wired/free FK edge difference by a squared plus-boundary magnetization, using the corresponding spin covariance comparison. The current paragraph after Theorem 1.12 explicitly records that a polynomial upper bound for the three-dimensional wired or infinite-volume one-arm probability is still unresolved there. Its high-dimensional upper bounds cannot be substituted into (22) in dimension three. These specific statements were checked in that primary version; no general literature survey is claimed.

In particular, the existing bulk two-point decay estimate is not a proved plus-boundary one-arm estimate. The lower bounds for magnetization also have the wrong direction for (22). Formula (22) is a complete available comparison, while \(b_R\downarrow0\) in (12) already suffices for the unconditional modulus (17). This argument neither proves that a polynomial rate for \(b_R\) is impossible nor obtains one through the boundary-magnetization route.

## 5. A mixed-domain exterior minorization

The following current comparison is independent of the remote port geometry. Let \(G\) be finite, \(W\subset G\) contain \(u,w\), and assume \(g=G_{uw}(G)>0\) and \(g_W=G_{uw}(W)>0\). Draw independent

\[
n\sim\mu_{\{u,w\},G},\qquad m\sim\mu_{0,W}.
\]

Let \(E_W\) be the event that \(u,w\) are connected in the restriction of \(n+m\) to \(E(W)\). For any bounded function \(F\) of the large current \(n\) on \(E(G)\setminus E(W)\), switch a \(u,w\) path lying entirely in \(W\). This changes the source sectors to \((0,G)\) and \((\{u,w\},W)\), preserves every exterior count of the large current, and makes \(E_W\) certain on the switched side. The complete weight identity is

\[
\begin{aligned}
&Z_{\{u,w\}}(G)Z_0(W)\,
E_{\mu_{\{u,w\},G}\otimes\mu_{0,W}}[F\mathbf1_{E_W}]\\
&\hspace{2em}=
Z_0(G)Z_{\{u,w\}}(W)\,
E_{\mu_{0,G}\otimes\mu_{\{u,w\},W}}F.
\end{aligned}
\tag{23}
\]

The function \(F\) may include crossing edges, since they also lie outside \(E(W)\). No path outside \(W\) is used. Dividing by the displayed normalizers gives

\[
E_{\mu_{\{u,w\},G}\otimes\mu_{0,W}}[F\mathbf1_{E_W}]
=\frac{g_W}{g}\,E_{\mu_{0,G}}F.
\tag{24}
\]

For nonnegative exterior \(F\), the left side is at most \(E_{\mu_{\{u,w\},G}}F\). Hence the exterior marginal has the exact measure minorization

\[
\boxed{
\mu_{\{u,w\},G}\big|_{\mathrm{ext}(W)}
\geq(1-b_W(G))\,
\mu_{0,G}\big|_{\mathrm{ext}(W)},
\qquad
\left\|\mu_{\{u,w\},G}\big|_{\mathrm{ext}(W)}
-\mu_{0,G}\big|_{\mathrm{ext}(W)}\right\|_{\rm TV}
\leq b_W(G).
}
\tag{25}
\]

Here total variation means the supremum over events. The measure difference in the minorization has mass \(b_W\); after normalization it gives a probability measure, which proves the total-variation bound without an extra factor two.

Keeping an independent current \(\mu_T\) with any admissible even sources \(T\) preserves this minorization on the joint colored exterior. Mapping to the total-current exterior cannot increase total variation. In particular the exterior total laws of \(Q_w\) and \(\widetilde Q_w\) differ by at most \(b_W\).

The same statement holds for an arbitrary fixed even set \(B\subset W\), with \(g_B(W)/g_B(G)\) in place of \(g_W/g\), provided \(g_B(G)>0\). Replace \(E_W\) by the event that the total current inside \(W\) supports a subcurrent with boundary \(B\), and switch that inside subcurrent. The small current with sources \(B\) makes the event certain on the other side. If \(g_B(W)=0\), only the trivial zero-coefficient minorization is claimed.

These identities pass to a specified free-exhaustion current law by first testing a bounded exterior cylinder function. The inside event uses finitely many edges, and the required fixed-source current laws and spin normalizers converge. The cylinder inequalities extend to the exterior sigma algebra as a measure minorization. This passage uses no assertion about whole-component finiteness. For fixed local \(B\) and an exhaustion of \(W\), its coefficient tends to one whenever the limiting \(g_B\) is positive.

For comparison, performing the same inside switch for an odd-root move changes \(\mu_{A_u,G}\) to \(\mu_{A_w,G}\). Its coefficient is

\[
\frac{Z_{A_w}(G)Z_{\{u,w\}}(W)}
{Z_{A_u}(G)Z_0(W)}
=G_{uw}(W)\frac{f_w}{f_u}.
\tag{26}
\]

Even if the remote-source ratio tends to one, this coefficient tends to the fixed \(g<1\), rather than to one. Thus (25) is not an exterior coupling estimate for translating the nearby source in the odd-source law.

## 6. Vacuum-color local scores and the exterior count

Now assume \(e=\{u,w\}\) is an edge and \(W\) contains both endpoints. Let \(t=\tanh J_e\) and, under \(Q_w=\mu_0\otimes\mu_{A_w}\), define the fixed local score in the vacuum color

\[
\Psi_e^0=t^{\,1-2(n_0(e)\bmod2)},\qquad
t\leq\Psi_e^0\leq t^{-1},\qquad E_{Q_w}\Psi_e^0=g.
\tag{27}
\]

Tilt by \(\Psi_e^0/g\), keep all other counts, and resample the vacuum count on \(e\) from the opposite-parity Poisson-weight law. The edge normalizer changes from \(\cosh J_e\) to \(\sinh J_e\), or conversely, giving exactly \(\mu_{\{u,w\}}\) for that color. The other current retains its independent law \(\mu_{A_w}\). After exchanging colors this is \(\widetilde Q_w\).

For every bounded function \(F\) of the total-current exterior, both the local resampling and the subsequent color exchange leave \(F\) unchanged. Therefore (25) gives

\[
\boxed{
\operatorname{Cov}_{Q_w}(\Psi_e^0,F)
=g\,[E_{\widetilde Q_w}F-E_{Q_w}F],
\qquad
|\operatorname{Cov}_{Q_w}(\Psi_e^0,F)|
\leq g\,b_W\,\operatorname{osc}(F).
}
\tag{28}
\]

This estimate for total-current exterior functions holds after retaining any independent source current, not only the current used in this note. For an exterior observable that distinguishes the colors, the direct tilted output law is \(Q^{\{u,w\},A_w}\); replacing it by \(\widetilde Q_w=Q^{A_w,\{u,w\}}\) requires exchanging the observable's color arguments as well.

For \(F=\widehat K_W\), there is also a sign and a sharper counting factor. Apply the component-ratio proof from the exact transport note with the enlarged target \(W\), which contains the added sources \(\{u,w\}\). Its miss records are precisely \(C_p=S\) with \(S\cap W=\varnothing\). Thus

\[
\boxed{
\frac{\operatorname{Cov}_{Q_w}(\Psi_e^0,\widehat K_W)}{g}
=\sum_{p\in P}[\widetilde Q_w(p\leftrightarrow W)-Q_w(p\leftrightarrow W)]
=\mathcal V_W
\in[0,(k-E_{Q_w}\widehat K_W)b_W].
}
\tag{29}
\]

The sign in (29) comes from this separate pair-in-target component argument. It is not inferred from \(\alpha_u\geq0\).

The score \(\Psi_e^0\) is fixed and local, whereas \(\widehat K_W\) changes with the chosen window. To obtain a statement about the root multiplicity \(K_w\) itself, use (7) and the elementary bound

\[
|\operatorname{Cov}(\Psi_e^0,M_W)|
\leq(t^{-1}-t)E M_W.
\]

Equations (15) and (29) imply

\[
\boxed{
|\operatorname{Cov}_{Q_w}(\Psi_e^0,K_w)|
\leq g(k-1)b_R
+(t^{-1}-t)\mathcal B_{\kappa,k}(R,m)
=o(1)
}
\tag{30}
\]

uniformly in the escaping port geometry, using the radius in (17). If a fixed window \(W_0\) containing \(e\) is desired instead, \(\widehat K_{W_0}=K_w+M_{W_0}\) adds only the already controlled fixed-window term. This also gives uniform \(o(1)\) for \(\operatorname{Cov}_{Q_w}(\Psi_e^0,\widehat K_{W_0})\).

No version of (28)–(30) for the score in the sourced color has been proved here. Exchanging current colors changes which sector carries an insertion; it does not turn a sourced-color insertion into a vacuum-color insertion while keeping the same law.

## 7. The two rooted covariances still leave a signed difference

Under \(Q_u\), set

\[
I_u=\mathbf1_{\{u\leftrightarrow w\}},\qquad
q_u=g\,\frac{f_w}{f_u},\qquad
\delta_u=\operatorname{Cov}_{Q_u}(K_u-1,I_u).
\]

The exact switching identity gives

\[
\frac{\delta_u}{q_u}
=E_{Q_u}[K_u\mid u\leftrightarrow w]-\Omega_u
=\Omega_w-\Omega_u+\alpha_u.
\tag{31}
\]

The normalized connection probability satisfies \(g^2\leq q_u\leq1\): GKS gives \(f_w\geq gf_u\), and \(q_u\) is a probability by (14). Thus no vanishing remote-source normalization is being suppressed in (31).

The new modulus controls \(\alpha_u\), but not the first term on the left. Interchanging the roots gives

\[
\boxed{
\frac{\delta_u}{q_u}+\frac{\delta_w}{q_w}
=\alpha_u+\alpha_w=o(1).
}
\tag{32}
\]

This is a definite uniform cancellation statement for the sum of two normalized covariances under different source laws. It is not a bound on either covariance separately. In particular,

\[
\Omega_w-\Omega_u=\frac{\delta_u}{q_u}+o(1)
\]

does not yield a rate for the difference without a further estimate of \(\delta_u\). The connection event in \(I_u\) is a total-current event; nearby marked endpoints do not make it a function of their single connecting edge.

The bounded local-score formula in [source-multiplicity-response.md, Theorem 5](source-multiplicity-response.md) instead involves \(\Psi_e^{A_u}\), the parity score in the sourced current. Equations (28)–(30) concern \(\Psi_e^0\) in the vacuum current. The normalization obstruction in (26) explains why one cannot transfer the new exterior minorization between these two insertions.

The preceding three-port qualitative projection result may still be combined with (31) to conclude qualitative smallness of each rooted covariance in that already covered geometry. It supplies no new quantitative source-translation modulus. For a fixed general odd number of mutually escaping ports, the statement newly proved here is the augmentation modulus (16)–(17), its vacuum-score consequences, and the sum cancellation (32).

## 8. Scope and review

This note uses the proved finite source-exact transport decomposition, the existing critical nonroot window bound, fixed-pair free exhaustion, and the explicitly stated DSS field comparison. The mixed-domain minorization has its own complete normalization proof and needs no marked-component finiteness for its exterior-measure passage. The component-record formulas use only the previously audited fixed-source double-current marked-component passage.

No finite graph enumeration or new executable was needed for these deductions. The earlier frozen proof, checkers, and reports are unchanged. The root and peer-capacity agents independently checked the window split, the signed-field DLR comparison, the vacuum-score argument, and the mixed-domain switching normalizers while this note was prepared; the final text is to receive a separate review.

The result does not prove a polynomial three-dimensional pair truncation rate, a quantitative odd-source translation estimate, a general mirror inequality with multiple matching cross-bonds, or the original non-Gaussian conformal scaling-limit assertion.
