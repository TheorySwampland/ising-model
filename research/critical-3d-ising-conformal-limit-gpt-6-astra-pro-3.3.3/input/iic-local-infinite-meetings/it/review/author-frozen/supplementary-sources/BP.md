# Boundary parity, projected source likelihood, and a spatial reverse martingale

Written 2026-10-06. A deterministic window turns the adjacent-root source score into an explicit ratio of two finite current partitions. This ratio depends only on the crossing-edge parity, is bounded independently of the window size, and is the conditional expectation of every factorial Palm weight of an internal walk joining the two roots. Under the actual critical source-current IIC, its centered version is a spatial reverse martingale and converges to zero in \(L^2\). The proof uses the established current exterior mixing theorem, without a tail-triviality or one-endedness assumption.

The general idea of projecting an occupation score onto an exterior sigma field is already present in [port-buffer-occupation-response.md](../../../../../../work/port-buffer-occupation-response.md), equations (5)–(6). The finite exterior atom factorization is also already used, for an even source insertion against vacuum, in [review-deterministic-window-augmentation-modulus.md](../../../../../../work/review-deterministic-window-augmentation-modulus.md), equations (R4)–(R6). The arbitrary-walk factorial identity comes from [current-endpoint-response.md](../../../../../../work/current-endpoint-response.md), equations (5)–(6), and is developed further in [root-source-palm-and-spatial-obstruction.md](../../../../../../work/root-source-palm-and-spatial-obstruction.md). The additions here are the explicit odd-boundary likelihood, its common bounded projection for all internal walks, the resulting exact IIC exterior TV and square-function identities, and a finite-boundary absolute-continuity budget. This is a comparison with the unit's existing results, not a claim of literature priority.

The last budget locates a remaining spatial input. It does not prove a first-order source derivative, an effective mixing rate, or any part of the full conformal-limit assertion. The surface-tree construction giving the area exponent in §7 was supplied by the root investigator and independently checked here.

## 1. Full-count laws and the adjacent-root score

Let \(G=(V,E)\) be a finite connected graph with finite positive couplings \(J_f\), no external field, and current laws

\[
w_G(n)=\prod_{f\in E}\frac{J_f^{n_f}}{n_f!},
\qquad
Z_B(G)=\sum_{\partial n=B}w_G(n),
\qquad
\mu_B^G(n)=\frac{w_G(n)\mathbf1_{\{\partial n=B\}}}{Z_B(G)}.
\tag{1}
\]

The source set \(B\) is even, and \(g_B=Z_B/Z_\varnothing\). Every sum in this note includes all nonnegative integer edge counts. Connectedness and positive couplings imply \(Z_B>0\) for every even \(B\): choose a finite binary \(B\)-join in a spanning tree, which already contributes positive weight.

Fix distinct adjacent roots \(u,w\), the edge \(e=\{u,w\}\), and

\[
t=\tanh J_e\in(0,1).
\]

Let \(P\) be an odd finite source set disjoint from the window to be chosen below. Set

\[
A_u=P\mathbin\triangle\{u\},\qquad
A_w=P\mathbin\triangle\{w\},\qquad
f_x=g_{A_x},\qquad
r_P=\frac{f_w}{f_u}>0.
\tag{2}
\]

The symmetric differences will also be used for internal source sets, where source collisions do occur. Define

\[
\Psi_e(n)=t^{\,1-2(n_e\bmod2)},
\qquad
\xi_e(n)=\Psi_e(n)-1.
\tag{3}
\]

For clarity, the underlying one-edge calculation is recalled. Conditional on all counts off \(e\), the required parity \(q\) of \(n_e\) is fixed, and the missing count has law

\[
\rho_q(j)=\frac{J_e^j}{j!\,s_q}\mathbf1_{\{j\bmod2=q\}},
\qquad s_0=\cosh J_e,\quad s_1=\sinh J_e.
\tag{4}
\]

Moving the root changes \(q\) to \(1-q\). Summing these complete parity sectors gives

\[
E_{\mu_{A_u}}\Psi_e=r_P,
\qquad
E_{\mu_{A_u}}\xi_e=r_P-1,
\qquad
t\le r_P\le t^{-1}.
\tag{5}
\]

The score \(\xi_e\) is centered under the IIC later in the note; it is not centered under a general finite-source law. The full laws \(\mu_{A_u}\) and \(\mu_{A_w}\) have disjoint source-parity supports. Formula (5) is a source-partition identity, not a density between those full laws. The one-edge density applies to the law that forgets \(e\), followed, if a full root move is wanted, by the opposite-parity resampling (4).

## 2. The deterministic-window conditional law

Let \(W\subset V\) be a finite vertex set containing \(u,w\), and assume its induced positive-coupling graph is connected. Put

\[
E_W=\{f\in E:\text{both endpoints of }f\text{ lie in }W\},
\qquad
E_W^{\mathrm{out}}=E\setminus E_W,
\qquad
\mathcal F_W^{\mathrm{out}}=\sigma(n_f:f\in E_W^{\mathrm{out}}).
\tag{6}
\]

In particular \(e\in E_W\). The exterior in (6) includes every crossing edge, not just edges with both endpoints outside \(W\). For an exterior current \(m\), define its parity on the inside endpoints by

\[
T_W(m)=\partial m\cap W.
\tag{7}
\]

This is a subset of the inner vertex boundary of \(W\). For any exterior record that occurs under \(\mu_{A_u}\),

\[
\partial(n|_{E_W})=\{u\}\mathbin\triangle T_W(m),
\qquad |T_W(m)|\text{ is odd}.
\tag{8}
\]

Indeed the full current has its only source in \(W\) at \(u\), and an internal current has an even number of sources. The record \(T_W\) is allowed to contain \(u\) or \(w\); (8) remains the formula in those cases.

Write \(Z_B^W=Z_B(W)\). For every feasible exterior record \(m\), direct factorization of (1) gives

\[
\begin{aligned}
\mu_{A_u}^G(n_{\mathrm{out}}=m)
&=\frac{w_{\mathrm{out}}(m)\,Z_{\{u\}\triangle T_W(m)}^W}{Z_{A_u}(G)},\\
\mathcal L_{\mu_{A_u}^G}(n|_{E_W}\mid n_{\mathrm{out}}=m)
&=\mu_{\{u\}\triangle T_W(m)}^W.
\end{aligned}
\tag{9}
\]

The exterior source constraints at vertices outside \(W\) are the same for \(A_u\) and \(A_w\). Both internal source sets are even, so connectedness and positivity of \(W\) make their partitions positive. Thus the two finite laws have exactly the same feasible exterior records.

For every odd \(T\subset W\), define

\[
R_W(T)=\frac{Z_{\{w\}\triangle T}^W}{Z_{\{u\}\triangle T}^W},
\qquad
H_W(T)=R_W(T)-1.
\tag{10}
\]

These are deterministic finite-graph functions, independent of \(P\) and of the graph beyond \(W\). Apply (5) inside \(W\), with initial sources \(\{u\}\triangle T\). Since toggling \(e\) changes these to \(\{w\}\triangle T\), (9) yields

\[
\boxed{
E_{\mu_{A_u}^G}[\Psi_e\mid\mathcal F_W^{\mathrm{out}}]
=R_W(T_W),
\qquad
E_{\mu_{A_u}^G}[\xi_e\mid\mathcal F_W^{\mathrm{out}}]
=H_W(T_W).
}
\tag{11}
\]

The same calculation gives bounds that do not deteriorate with the size of the window:

\[
t\le R_W(T)\le t^{-1},
\qquad
t-1\le H_W(T)\le t^{-1}-1.
\tag{12}
\]

In particular the signed source response has the exact spatial transfer

\[
\boxed{
r_P-1=E_{\mu_{A_u}^G}H_W(T_W).
}
\tag{13}
\]

Taking the ratio of the exterior masses in (9) proves the actual exterior likelihood formula

\[
\boxed{
\frac{d(\mu_{A_w}^G|_{\mathcal F_W^{\mathrm{out}}})}
     {d(\mu_{A_u}^G|_{\mathcal F_W^{\mathrm{out}}})}
=\frac{R_W(T_W)}{r_P}.
}
\tag{14}
\]

For a finite-source centered score one must retain the denominator. For example, each of

\[
X_e^{\mathrm{par}}=\frac{\Psi_e}{r_P}-1,
\qquad
X_e^{\mathrm{Palm}}=\frac{n_e}{J_e r_P}-1
\]

has conditional expectation

\[
E[X_e^{\mathrm{par}}\mid\mathcal F_W^{\mathrm{out}}]
=E[X_e^{\mathrm{Palm}}\mid\mathcal F_W^{\mathrm{out}}]
=\frac{R_W(T_W)}{r_P}-1
=\frac{H_W(T_W)-(r_P-1)}{r_P}.
\tag{15}
\]

The Palm identity used here is proved in §3. With \(\operatorname{TV}(\nu,\mu)=\sup_B|\nu(B)-\mu(B)|\), (14) also gives

\[
\begin{aligned}
\operatorname{TV}(\mu_{A_w}^{\mathrm{out}},\mu_{A_u}^{\mathrm{out}})
&=\frac1{2r_P}E_{\mu_{A_u}}|H_W-(r_P-1)|,\\
\chi^2(\mu_{A_w}^{\mathrm{out}}\Vert\mu_{A_u}^{\mathrm{out}})
&=\frac1{r_P^2}E_{\mu_{A_u}}\bigl(H_W-(r_P-1)\bigr)^2.
\end{aligned}
\tag{16}
\]

These are comparisons of two roots with the same remote sources, after deleting the internal window. They are not comparisons of finite-source and IIC exterior laws.

## 3. All internal walks have the same bounded projection

For a finite nonnegative integer edge vector \(k\), write

\[
(j)_a=j(j-1)\cdots(j-a+1),\qquad (j)_0=1,
\qquad
W_k(n)=\prod_f\frac{(n_f)_{k_f}}{J_f^{k_f}}.
\tag{17}
\]

The falling factorial is zero if \(j<a\). Suppose \(k\) is supported on \(E_W\) and \(\partial k=\{u,w\}\). In particular, \(k\) may count the traversals of any finite walk from \(u\) to \(w\) contained in \(W\), including repeated edges.

For any even \(B\subset W\), the substitution \(m=n-k\) on configurations \(n\ge k\) gives the complete finite identity

\[
\begin{aligned}
E_{\mu_B^W}W_k
&=\frac1{Z_B^W}
\sum_{\substack{n\ge k\\\partial n=B}}
\prod_{f\in E_W}\frac{J_f^{n_f-k_f}}{(n_f-k_f)!}\\
&=\frac{Z_{B\triangle\partial k}^W}{Z_B^W}.
\end{aligned}
\tag{18}
\]

No truncation or path simplicity is used. Combining (18) with the conditional law (9) proves

\[
\boxed{
E_{\mu_{A_u}^G}[W_k\mid\mathcal F_W^{\mathrm{out}}]
=R_W(T_W)=1+H_W(T_W).
}
\tag{19}
\]

Thus the normalized Palm weight \(W_k/r_P\), after forgetting the internal window, has exactly the same density as (14). For \(k=\mathbf1_e\), this proves the second identity in (15).

Raw deterministic Palm paths can have exponentially large second moments; the exact expansion and the earlier obstruction are recorded in [root-source-palm-and-spatial-obstruction.md](../../../../../../work/root-source-palm-and-spatial-obstruction.md), §5. In contrast, their common conditional expectation in (19) always lies in \([t,t^{-1}]\). Conditional averaging removes that specific dependence on path length:

\[
E\left[\bigl(E[W_k\mid\mathcal F_W^{\mathrm{out}}]\bigr)^2\right]
=E R_W(T_W)^2\le t^{-2}.
\tag{20}
\]

This does not compare the full Palm-tilted law with the original law. It compares their projections after all internal path information has been integrated out.

There is also no path-selection cost for a countable exterior-measurable mixture. If \(a_k\ge0\) are \(\mathcal F_W^{\mathrm{out}}\)-measurable, \(\sum_k a_k=1\), and every \(k\) in the mixture has the support and boundary just specified, conditional Tonelli gives

\[
E\left[\sum_k a_kW_k\mid\mathcal F_W^{\mathrm{out}}\right]=R_W(T_W).
\tag{21}
\]

The mixture is integrable because its conditional mean is bounded. Equation (21) does not allow the coefficients to inspect the internal current before selecting a favorable path.

## 4. Conditional laws and likelihoods in the actual critical IIC

From here on, take the critical free nearest-neighbor model on \(\mathbb Z^3\), with \(J_f=\beta_c=J\) and \(t=\tanh J\). For fixed finite sources, \(\mu_A\) denotes the prescribed free-exhaustion law. Let \(\mu_{x\infty}\) be the current IIC of [Panis, arXiv:2406.15243v1, Theorem 3.1](https://arxiv.org/html/2406.15243v1#S3). The input established in local-odd-cluster-source-channel.md, equations (6), (28), and (35a), is that, for every fixed finite edge set \(D\) and odd \(k\),

\[
\sup_{\substack{|P|=k\\P\cap\Lambda_m=\varnothing}}
\operatorname{TV}(\mu_{\{u\}\cup P}|_D,\mu_{u\infty}|_D)
\longrightarrow0,
\qquad
\sup_{\substack{|P|=k\\P\cap\Lambda_m=\varnothing}}|r_P-1|
\longrightarrow0.
\tag{22}
\]

The ports need no mutual separation or bounded diameter. Only this established qualitative result is used; no rate is added.

Here is a conditional-law passage that retains the full exterior sigma field. Fix \(W\), a bounded function \(U\) of its complete internal counts, and a bounded exterior cylinder function \(V\). In sufficiently large finite free boxes, (9) says

\[
E[U(n|_{E_W})V(n_{\mathrm{out}})]
=E[K_u^W(T_W;U)V(n_{\mathrm{out}})],
\quad
K_u^W(T;U):=E_{\mu_{\{u\}\triangle T}^W}U.
\tag{23}
\]

The kernel \(K_u^W(T;U)\) is bounded by \(\|U\|_\infty\) and depends on the outside only through the finitely many crossing-edge parities. Both sides of (23) are therefore bounded functions of finitely many complete counts. First take free exhaustion with \(P\) fixed and then use (22), or use its singleton-port case to construct the IIC. Finite-coordinate TV passes (23) to each fixed-source law and to \(\mu_{u\infty}\). A monotone-class argument in the exterior test \(V\) then proves the conditional law for the full \(\mathcal F_W^{\mathrm{out}}\). Conditional laws are not being inferred from weak convergence without this argument.

The same reasoning passes the bounded score formulas (11)–(14). For the IIC, \(r_P\to1\), so

\[
\boxed{
E_{\mu_{u\infty}}[\xi_e\mid\mathcal F_W^{\mathrm{out}}]=H_W(T_W),
\qquad
E_{\mu_{u\infty}}H_W=0,
\qquad
\frac{d\mu_{w\infty}^{\mathrm{out},W}}
     {d\mu_{u\infty}^{\mathrm{out},W}}
=1+H_W(T_W).
}
\tag{24}
\]

For the likelihood statement, first test (14) against a bounded exterior cylinder. Its density is bounded and depends on finitely many crossing edges, so (22) passes both expectations. Equality of the resulting finite measures on the cylinder algebra extends it to the full exterior sigma algebra.

The unbounded Palm weights cause no missing passage. The conditional law in (23), already established for bounded \(U\), extends to nonnegative \(U\) by monotone convergence; its finite internal expectation (18) proves (19) under the IIC as well. Alternatively, the uniform-integrability argument for direct finite-volume Palm passage is

\[
\begin{aligned}
E_{\mu_A}e^{\lambda n_f}
&\le M_f(\lambda):=
\max\left\{
\frac{\cosh(J_fe^\lambda)}{\cosh J_f},
\frac{\sinh(J_fe^\lambda)}{\sinh J_f}
\right\},\\
E_{\mu_A}\exp\left(\lambda\sum_{f\in D}n_f\right)
&\le\prod_{f\in D}M_f(|D|\lambda)^{1/|D|},
\qquad \lambda\ge0.
\end{aligned}
\tag{25}
\]

The first line follows from the two complete parity laws (4), and the second is Hölder's inequality. These bounds are uniform in the source set and volume for every fixed finite \(D\). Every fixed \(W_k\) is consequently uniformly integrable; no limit with an increasing walk is taken in this argument. The IIC version of (21) follows from conditional Tonelli exactly as before.

The parity at each fixed vertex depends on finitely many counts, so \(\partial n=\{u\}\) at all finite vertices, \(\mu_{u\infty}\)-almost surely. This ensures the odd parity in (8) in the limiting law. The argument uses neither finiteness of IIC components nor one-endedness.

## 5. Exact exterior TV and \(L^2\) decay

Define

\[
d(W)=\operatorname{TV}
\left(\mu_{w\infty}^{\mathrm{out},W},
      \mu_{u\infty}^{\mathrm{out},W}\right).
\]

Equation (24) immediately identifies two standard divergences:

\[
\boxed{
E_{\mu_{u\infty}}|H_W|=2d(W),
\qquad
E_{\mu_{u\infty}}H_W^2
=\chi^2\left(\mu_{w\infty}^{\mathrm{out},W}
             \Vert\mu_{u\infty}^{\mathrm{out},W}\right).
}
\tag{26}
\]

The event attaining the TV in (26) is \(\{H_W(T_W)>0\}\). It depends only on finitely many crossing-edge parities. In fact both divergences in (26) equal the corresponding divergences between the two laws of \(T_W\): the full exterior density in (24) already depends only on that finite record.

The IIC mean is zero. If \(a=t^{-1}-1\) and \(b=1-t\), then \(H_W\in[-b,a]\), and

\[
EH_W^+=EH_W^-=d(W),\qquad
H_W^2\le aH_W^++bH_W^-.
\]

Therefore

\[
\boxed{
E_{\mu_{u\infty}}H_W^2\le(t^{-1}-t)d(W).
}
\tag{27}
\]

The constant in (27) uses centering; replacing it by a generic supnorm bound loses this sharper form.

The needed qualitative exterior estimate comes from [Panis, Theorem 2.4, equation (2.10)](https://arxiv.org/html/2406.15243v1#S2.SS1). For fixed nearby roots \(u,w\) and sufficiently distant \(p\), it compares the two pair currents on all edges whose endpoints are outside a sufficiently large cube. To fit exactly our convention, use \(W=\Lambda_{N+1}\): every edge outside \(E(W)\), including a crossing edge, has both endpoints outside \(\Lambda_N\).

Apply that uniform comparison to the particular exterior cylinder event \(\{H_W(T_W)>0\}\), and pass \(p\to\infty\) using the local IIC convergence. By (26) this single event attains the IIC exterior TV. Thus no interchange of an exterior supremum with a local limit is needed, and

\[
d(\Lambda_R)\longrightarrow0
\quad\text{and hence}\quad
\|H_{\Lambda_R}\|_{L^2(\mu_{u\infty})}\longrightarrow0.
\tag{28}
\]

This proof does not require the IIC tail sigma field to be trivial. It proves that the particular bounded source likelihood has zero tail projection. The three-dimensional mixing input supplies no explicit rate in \(R\) here.

## 6. The spatial reverse martingale and its annular increments

Let \(W_0\subset W_1\subset\cdots\) be connected finite windows containing \(e\), exhausting \(\mathbb Z^3\). Write

\[
\mathcal F_j=\mathcal F_{W_j}^{\mathrm{out}},
\qquad H_j=H_{W_j}(T_{W_j}).
\]

These sigma fields decrease. The conditional identities (24) and the tower property give the exact reverse-martingale relation

\[
\boxed{E_{\mu_{u\infty}}[H_j\mid\mathcal F_{j+1}]=H_{j+1}.}
\tag{29}
\]

Since the exhaustion eventually contains every cube, monotonicity of TV under restriction and (28) imply \(H_j\to0\) in \(L^2\). Define the annular differences

\[
D_j=H_j-H_{j+1}.
\tag{30}
\]

Each \(D_j\) depends only on the two finite sets of crossing-edge parities, and \(E[D_j\mid\mathcal F_{j+1}]=0\). If \(i<j\), then \(D_j\) is \(\mathcal F_{i+1}\)-measurable, so

\[
E D_iD_j=E[D_jE(D_i\mid\mathcal F_{i+1})]=0.
\]

The terminal \(H_L\) is also orthogonal to every \(D_j\), \(j<L\). Therefore

\[
\begin{aligned}
H_0&=\sum_{j=0}^{L-1}D_j+H_L,\\
\sum_{j=0}^{L-1}E D_j^2
&=E H_0^2-E H_L^2,\\
\boxed{\sum_{j\ge0}E D_j^2=E H_0^2.}
\end{aligned}
\tag{31}
\]

If \(W_0=\{u,w\}\) in the nearest-neighbor lattice, its only internal edge is \(e\), so \(H_0=\xi_e\). The one-edge IIC law from [root-source-palm-and-spatial-obstruction.md](../../../../../../work/root-source-palm-and-spatial-obstruction.md), §3, is \(\operatorname{Poisson}(J)\). Its odd-parity probability is \(t/(1+t)\), giving

\[
E_{\mu_{u\infty}}\xi_e^2
=\frac1{1+t}(t-1)^2+
\frac{t}{1+t}(t^{-1}-1)^2
=\frac{(1-t)^2}{t}.
\]

In this case the square-function budget is exactly

\[
\boxed{\sum_{j\ge0}E_{\mu_{u\infty}}D_j^2=\frac{(1-t)^2}{t}.}
\tag{32}
\]

The cancellation also has a precise finite-source version. For a fixed \(P\), as long as \(P\cap W_{j+1}=\varnothing\), (11) gives

\[
E_{\mu_{A_u}}[H_j\mid\mathcal F_{j+1}]=H_{j+1},
\qquad
E_{\mu_{A_u}}D_j=0,
\qquad
E_{\mu_{A_u}}H_j=r_P-1.
\tag{33}
\]

These are identities for the same deterministic functions \(H_j\), not newly chosen functions depending on \(P\). All pre-source annular increments have zero expectation. The signed finite-source response remains in the terminal boundary expectation; summing more zero-mean increments does not reduce it.

## 7. Every odd cube-boundary parity has positive mass

For this section let \(W=\Lambda_R\), \(R\ge1\), centered at \(u=0\), and choose coordinates so that \(w\) is a nearest neighbor. Put

\[
B_R=\{x\in\mathbb Z^3:\|x\|_\infty=R\},
\qquad
|B_R|=24R^2+2.
\]

The state space for \(T_W\) is the finite set \(\mathcal O_R\) of odd subsets of \(B_R\), of size \(2^{|B_R|-1}\). This section proves full support of that entire set, rather than assuming absolute continuity of a boundary law.

Fix \(T,T_0\in\mathcal O_R\), and let \(S=T\triangle T_0\), which is even. The induced nearest-neighbor graphs on the two cube surfaces \(B_R\) and \(B_{R+1}\) are connected. Choose spanning trees on them. The inner tree contains a binary \(S\)-join \(I\), of at most \(|B_R|-1\) edges.

For every \(x\in S\), choose one coordinate with absolute value \(R\), and let \(x^+\) be the vertex obtained by increasing that coordinate one unit outward. The crossing edge is \(\{x,x^+\}\). Its outer endpoint has exactly one coordinate with absolute value \(R+1\), while all other coordinates have absolute value at most \(R\). Consequently different \(x\)'s have different \(x^+\)'s, regardless of the fixed outward-choice rule. Let \(S^+=\{x^+:x\in S\}\). The outer tree contains a binary \(S^+\)-join \(O\), of at most \(|B_{R+1}|-1\) edges.

The three edge classes in

\[
D=I\cup\{\{x,x^+\}:x\in S\}\cup O
\]

are disjoint. Their boundaries cancel, so \(\partial D=\varnothing\). Only the crossing edges change the parity record on \(W\), and their contribution is exactly \(S\). Moreover

\[
|D|\le2|B_R|+|B_{R+1}|-2
=72R^2+48R+28
\le148R^2.
\tag{34}
\]

The source-preserving parity change can be checked using the complete current sums. On any finite box containing \(\Lambda_{R+1}\), let \(\eta_f=n_f\bmod2\). Summing all counts of a fixed parity gives the parity mass proportional to

\[
\prod_f t^{\eta_f}\mathbf1_{\{\partial\eta=A\}},
\tag{35}
\]

with the common factor \(\prod_f\cosh J\) canceled. The involution \(\eta\mapsto\eta\triangle D\) preserves every source set, and the ratio of its new and old weights is

\[
\Psi_D(\eta)=\prod_{f\in D}t^{1-2\eta_f}
\in[t^{|D|},t^{-|D|}].
\tag{36}
\]

Thus, for the parity law of any admissible finite-source current,

\[
\Pr(T_W=T)
=E[\Psi_D\,\mathbf1_{\{T_W=T_0\}}]
\ge t^{148R^2}\Pr(T_W=T_0).
\tag{37}
\]

This is a bijection of parity configurations after summing complete count sectors. It is not an integer-count addition or subtraction rule. The identity uses only a bounded function of finitely many parities. It therefore passes first through free exhaustion and then to the IIC. The same bound is valid when a remote source lies on the outer surface: the change \(D\) is closed and preserves it.

Since the probabilities of all odd \(T_0\) sum to one, summing (37) over \(T_0\) gives, both under \(\mu_{A_u}\) with \(P\cap W=\varnothing\) and under \(\mu_{u\infty}\),

\[
\boxed{
\Pr(T_W=T)\ge
\frac{t^{148R^2}}{2^{|B_R|-1}}
\ge \exp(-C_tR^2)>0
\qquad(T\in\mathcal O_R).
}
\tag{38}
\]

One may take \(C_t=148|\log t|+25\log2\). The area estimate in (38) is a finite boundary-sector budget. It asserts no comparable likelihood bound on the full infinite exterior.

## 8. A finite-boundary \(\chi^2\) identity and the spatial input still needed

For \(W=\Lambda_R\), let

\[
q_W^P(T)=\mu_{A_u}(T_W=T),
\qquad
\pi_W(T)=\mu_{u\infty}(T_W=T),
\qquad
L_W^P(T)=\frac{q_W^P(T)}{\pi_W(T)}.
\tag{39}
\]

All denominators are positive by (38). These are probability masses and a density on the finite odd-parity space only. From (13) and the zero IIC mean in (24),

\[
\boxed{
r_P-1
=\sum_{T\in\mathcal O_R}H_W(T)\bigl(q_W^P(T)-\pi_W(T)\bigr)
=\langle H_W,L_W^P-1\rangle_{L^2(\pi_W)}.
}
\tag{40}
\]

Consequently

\[
\boxed{
|r_P-1|^2
\le E_{\mu_{u\infty}}H_W^2\,
       \chi^2(q_W^P\Vert\pi_W)
\le(t^{-1}-t)d(W)\,
       \chi^2(q_W^P\Vert\pi_W).
}
\tag{41}
\]

The first factor in (41) has the exact interpretation (26) as a divergence between two IIC root exteriors. The second is a divergence between two finite boundary-parity distributions. Neither factor is a density of the complete finite-source exterior law relative to the IIC exterior law.

For each fixed \(R\), (22) gives \(q_W^P\to\pi_W\) uniformly over a fixed odd number of escaping ports. Since \(\mathcal O_R\) is finite and all \(\pi_W(T)>0\), it also gives

\[
\chi^2(q_W^P\Vert\pi_W)\longrightarrow0
\quad\text{for each fixed }R.
\tag{42}
\]

Uniformly over all such \(P\) outside \(W\), the coarse bound supplied by (38) is

\[
\chi^2(q_W^P\Vert\pi_W)
=\sum_T\frac{q_W^P(T)^2}{\pi_W(T)}-1
\le\frac1{\min_T\pi_W(T)}-1
\le e^{C_tR^2}-1.
\tag{43}
\]

Thus absolute continuity itself is settled on this finite space. What is not supplied is a sufficiently small density fluctuation as \(R\) grows with the source distance.

To state the remaining scale issue precisely, suppose \(P=P_a\) has macroscopic distance from the roots, so its lattice distance is of order \(a^{-1}\), and choose a cube \(W_a\) still avoiding \(P_a\). The exact boundary representation and its proved estimate are

\[
\frac1a\left(\frac{f_w}{f_u}-1\right)
=\frac1a\langle H_{W_a},L_{W_a}^{P_a}-1\rangle_{L^2(\pi_{W_a})},
\tag{44}
\]

\[
\left|\frac1a\left(\frac{f_w}{f_u}-1\right)\right|^2
\le \frac{t^{-1}-t}{a^2}\,
d(W_a)\,\chi^2(q_{W_a}^{P_a}\Vert\pi_{W_a}).
\tag{45}
\]

The qualitative limit \(d(\Lambda_R)\to0\), the fixed-\(R\) convergence (42), and the area-exponential bound (43) do not give a rate for the right side of (45). They cannot be multiplied with an unspecified choice \(R=R(a)\) and declared \(o(1)\) after division by \(a^2\). Nor do the orthogonal increments in §6 determine the signed terminal inner product in (44).

There is a basic reason to keep the observation space explicit. For any fixed \(p\in P\) far enough that all its incident edges belong to \(E_W^{\mathrm{out}}\), the finite-source exterior law has odd parity at \(p\), whereas \(\mu_{u\infty}\) has even parity there. Those complete exterior laws are mutually singular. The finite record \(T_W\) forgets these remote source constraints, which is why (39) is legitimate without a nonexistent full-exterior density.

The established gain is therefore a bounded spatial representation of the score and of all internal Palm transports, together with exact annular cancellation under each source law and an IIC \(L^2\) budget. The next missing input is quantitative control of the signed boundary pairing in (44), or of a sufficient transfer factor in (45), on windows that grow toward the remote sources. This note provides no time-process substitute for that spatial estimate and makes no conformal-limit claim.
