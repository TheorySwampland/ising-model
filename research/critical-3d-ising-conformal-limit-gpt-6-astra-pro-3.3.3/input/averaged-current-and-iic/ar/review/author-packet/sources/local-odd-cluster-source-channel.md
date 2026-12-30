# A common local source channel for every fixed odd remote port set

Written 2026-10-06. In the specified critical free nearest-neighbor Ising state on \(\mathbb Z^3\), a current with one fixed near source and any fixed odd number of remote sources converges locally, in its source color, to the same current IIC as a current with one remote source. Consequently every fixed local spin-odd observable has a normalized response to those remote sources with a limit independent of their directions and mutual geometry.

The proof adds a restricted exterior switching identity to [odd-source-total-current-mixing.md](odd-source-total-current-mixing.md). That identity preserves both local colors, rather than inferring their laws from a total-current comparison. The remote even source current remains in every mixture branch. A common inverse multiplicity tilt is then retained while Panis’s simultaneous inner/outer mixing is applied only to the independent near-to-far pair current. No IIC one-endedness, polynomial mixing rate, or scaling-limit assumption is used.

## 1. Finite laws, colors, and the assertion to be proved

On a finite connected ferromagnetic graph with positive finite couplings, use

\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},
\qquad
Z_T=\sum_{\partial n=T}w(n),
\qquad
g_T=\frac{Z_T}{Z_0},
\qquad
\mu_T(n)=\frac{w(n)\mathbf1_{\{\partial n=T\}}}{Z_T}.
\tag{1}
\]

Fix a root \(x\) and a set \(P\) of \(k\) distinct ports, where \(k\ge1\) is odd and \(x\notin P\). Write \(A_x=\{x\}\cup P\) and \(f_x=g_{A_x}\). In this note the source current is always the first color:

\[
Q_x=\mu_{A_x}\otimes\mu_0.
\tag{2}
\]

This order is intentional. It differs from one convention in the preceding total-current notes, which was harmless there but matters for the local colored statements below. Set \(N=n_1+n_2\), \(K_x=|P\cap C_x(N)|\), and \(\Omega_x=E_{Q_x}K_x\). Finite source parity gives \(K_x\in\{1,3,\ldots,k\}\).

For each \(p\in P\), put

\[
B_p=P\setminus\{p\},\qquad
h_p=g_{B_p},\qquad
S_x=\sum_{p\in P}G_{xp}h_p,\qquad
a_p=\frac{G_{xp}h_p}{S_x},
\]

\[
\gamma_p=\mu_{\{x,p\}}\otimes\mu_{B_p}.
\tag{3}
\]

Both currents in each branch are independent and keep these exact sources. In particular the second current is not declared vacuum when \(B_p\ne\varnothing\).

The ordinary total-current switching identity from the preceding note is

\[
G_{xp}h_p\,E_{\gamma_p}H(N)
=f_xE_{Q_x}[H(N)\mathbf1_{\{x\leftrightarrow p\}}],
\tag{4}
\]

for every bounded total-current function \(H\). Thus

\[
S_x=f_x\Omega_x,
\qquad
\mathcal L_{\sum_pa_p\gamma_p}(N)
=\frac{K_x}{\Omega_x}\mathcal L_{Q_x}(N).
\tag{5}
\]

Equation (5) alone is not a local colored identity. The next section gives the additional comparison that will be used.

The final actual-model statement is the following. Let \(\mu_{x\infty}\) be the current IIC from Panis’s Theorem 3.1. For every fixed integer \(n\ge1\), every \(x\in\Lambda_n\), and every fixed odd \(k\),

\[
\sup_{\substack{|P|=k\\P\cap\Lambda_m=\varnothing}}
\operatorname{TV}\!\left(
\mu_{\{x\}\cup P}\big|_{E(\Lambda_n)},
\mu_{x\infty}\big|_{E(\Lambda_n)}
\right)
\longrightarrow0.
\tag{6}
\]

Here and below \(\operatorname{TV}\) is the supremum over events. The restriction in (6) keeps complete integer counts of the single source current on the indicated edges. No pairwise separation of the ports is required.

## 2. Switching the remote even sources outside the observation window

Let \(S\subset W\) be finite vertex windows containing \(x\), with \(W\cap P=\varnothing\). The local observation uses the internal edges \(E(S)\). Its exterior keeps every edge outside \(E(S)\), including crossing edges.

For a total current \(N\), define

\[
\mathcal E_p^S=
\left\{
\begin{array}{l}
\text{there is a finite-support subcurrent }b\le N\text{ with }\partial b=B_p,\\
b(e)=0\text{ for every }e\in E(S)
\end{array}
\right\},
\qquad
L_S(N)=\sum_{p\in P}\mathbf1_{\mathcal E_p^S}.
\tag{7}
\]

For \(B_p=\varnothing\), the zero subcurrent is admissible and \(\mathcal E_p^S\) is certain.

### Lemma 1. Restricted colored switching

For every bounded function \(U\) of

\[
Y_S=\bigl(n_1|_{E(S)},\,n_2|_{E(S)},\,N\bigr),
\]

one has

\[
\boxed{
G_{xp}h_p\,E_{\gamma_p}
[U(Y_S)\mathbf1_{\mathcal E_p^S}]
=f_xE_{Q_x}
[U(Y_S)\mathbf1_{\mathcal E_p^S}].
}
\tag{8}
\]

**Proof.** Fix a labeled total current: each of the \(N(e)\) units on an edge has a separate label. On \(\mathcal E_p^S\), choose a set of strands with boundary \(B_p\), using only edges outside \(E(S)\), by a rule depending only on this labeled total. Toggle the color of every chosen strand. This changes the two source sets from \((\{x,p\},B_p)\) to \((A_x,\varnothing)\) and conversely.

The total current is unchanged, and no internal strand of \(S\) is recolored. Hence both local integer count vectors in \(Y_S\) are preserved separately. The chosen strand set is the same after the toggle, so this is an involution. For fixed total counts, the binomial multiplicities of color assignments are exactly the multiplicities obtained by summing the complete weights (1). Summing the labeled identity and dividing by \(Z_0^2\) gives (8). There is no parity-only replacement of positive support or of integer counts. \(\square\)

The event in (7) implies \(x\leftrightarrow p\) in the full total current. Indeed, every component of \(N\) contains an even number of \(A_x\)-sources. Supporting a \(B_p\)-subcurrent makes its number of \(B_p\)-sources even as well. A component containing exactly one of \(x,p\) would violate these two parity conditions. Thus

\[
0\le L_S\le K_x.
\tag{9}
\]

This implication is not an equality in general. Distinct port paths may need the removed internal edges to support the even source set.

### Proposition 2. A local colored comparison with an exact common submeasure

Let \(\lambda_S\) be the law of \(Y_S\) under \(\sum_pa_p\gamma_p\), and let \(\overline Q_{x,S}\) be the law of \(Y_S\) under the full-law tilt \((K_x/\Omega_x)Q_x\). Define

\[
\rho_S=\sum_pa_p\gamma_p((\mathcal E_p^S)^c).
\tag{10}
\]

Then

\[
\boxed{
\operatorname{TV}(\lambda_S,\overline Q_{x,S})\le\rho_S,
\qquad
\rho_S=\frac{E_{Q_x}(K_x-L_S)}{\Omega_x}.
}
\tag{11}
\]

**Proof.** Sum (8), with coefficient \(1/S_x\), over \(p\). On the common observation space \(Y_S\), the submeasure

\[
\sum_pa_p\mathcal L_{\gamma_p}
(Y_S;\mathcal E_p^S)
=\frac{L_S}{\Omega_x}\mathcal L_{Q_x}(Y_S)
\tag{12}
\]

is dominated by \(\lambda_S\). By (9), it is also dominated by \(\overline Q_{x,S}\). Its mass is \(1-\rho_S\), while both larger measures have mass one. Their residual positive measures therefore each have mass \(\rho_S\), proving the TV bound. Taking masses in (12), and using \(E K_x=\Omega_x\), gives the exact formula for \(\rho_S\). \(\square\)

This is the missing colored step. Equation (11) holds on a space containing both local colors and the entire total current. Outside \(E(S)\), the observation \(Y_S\) retains only the total counts. It has not been deduced merely by forgetting colors in a stronger-looking global statement.

## 3. Bounding the rejected switching mass

Under \(\gamma_p\), consider the second current alone. If all of its source-bearing components avoid \(S\), their union, with their actual counts, is a subcurrent supported outside \(S\) and with boundary \(B_p\). Therefore it is admissible in (7). Consequently

\[
\gamma_p((\mathcal E_p^S)^c)
\le
\mu_{B_p}\{\text{a source-bearing component meets }S\}.
\tag{13}
\]

For a bound on the right, one may adjoin an independent vacuum current only within this auxiliary estimate. Its total source-bearing union contains every source-bearing component of the original \(B_p\)-current. The [multiple-remote-source record theorem](../../../../../../work/multiple-remote-source-records.md), Sections 2–4, gives, for \(B\) even and disjoint from \(S\),

\[
\mathbb P^{B,0}(C_B\cap S\ne\varnothing)
\le
\sum_{z\in\partial_{\rm in}S}
\sum_{\{s,t\}\subset B}
\omega_{st}(B)\,q_z^{st},
\]

\[
\omega_{st}(B)=\frac{G_{st}g_{B\setminus\{s,t\}}}{g_B}\le1,
\qquad
q_z^{st}=\frac{G_{zs}G_{zt}}{G_{st}}.
\tag{14}
\]

First entrance into \(S\) supplies the inner-boundary union bound. The auxiliary vacuum in (14) never enters the total current \(N\), its connectivity, or the observable used in the mixture.

In the actual critical lattice, the already proved bridge estimate gives \(q_z^{st}\le C_\kappa\min(\|z-s\|_\infty,\|z-t\|_\infty)^{-\kappa}\) for every fixed \(0<\kappa<1/3\). With \(S=\Lambda_n\), \(P\cap\Lambda_m=\varnothing\), and \(m>n\), equations (10), (13), and (14) imply

\[
\boxed{
\rho_{\Lambda_n}
\le C_\kappa n^2\binom{k-1}{2}(m-n)^{-\kappa}.
}
\tag{15}
\]

The constants are uniform over the mutual geometry of \(B_p\), and averaging over \(p\) costs no factor \(k\), since the \(a_p\)'s sum to one. At \(k=1\), the rejection mass is exactly zero.

## 4. Restoring the unweighted colored law

Use the larger window \(W\). For the actual total current, let

\[
M_W^x=
\sum_{p\in P}
\mathbf1_{\{x\notin C_p,\ C_p\cap W\ne\varnothing\}},
\qquad
\widehat K_W=
\#\{p\in P:p\leftrightarrow W\text{ using }E\setminus E(W)\}.
\]

The deterministic first-entry identity from the previous notes is

\[
\widehat K_W=K_x+M_W^x.
\tag{16}
\]

The same exterior function applies under every branch because its definition uses only \(P,W\), and the exterior total counts. Put

\[
h_W=\frac1{\max(1,\widehat K_W)},
\qquad
e_x(W)=E_{Q_x}\frac{M_W^x}{\widehat K_W}.
\tag{17}
\]

One has \(1/k\le h_W\le1\), and \(\widehat K_W\ge1\) almost surely in every law under consideration. For a probability measure \(\zeta\), write \(T_h\zeta=h\zeta/\zeta(h)\).

The inverse tilt of \(\overline Q_{x,S}\) has density, relative to the \(Q_x\)-law of \(Y_S\),

\[
\frac{d\,T_{h_W}\overline Q_{x,S}}
{d\,\mathcal L_{Q_x}(Y_S)}
=\frac{K_x/\widehat K_W}{1-e_x(W)}
=\frac{1-M_W^x/\widehat K_W}{1-e_x(W)}.
\tag{18}
\]

Thus the \(Q_x\)-law is the mixture of this tilted law with a positive remainder of mass \(e_x(W)\), and its TV distance from the tilted law is at most \(e_x(W)\).

The common positive-tilt inequality from [odd-source-total-current-mixing.md](odd-source-total-current-mixing.md), Lemma 3, is

\[
\operatorname{TV}(T_h\zeta,T_h\zeta')
\le\frac{\sup h}{\inf h}\operatorname{TV}(\zeta,\zeta').
\tag{19}
\]

Applying it to (11), then using (18), proves

\[
\boxed{
\operatorname{TV}\!\left(
\mathcal L_{Q_x}(Y_S),T_{h_W}\lambda_S
\right)
\le e_x(W)+k\rho_S.
}
\tag{20}
\]

All local colored counts remain part of the comparison. In particular (20) applies to every event of the first current inside \(S\). The normalizing denominator in the tilted mixture is at least \(1/k\). More precisely, (5) gives

\[
\lambda_S(h_W)
=\overline Q_{x,S}(h_W)
=\frac{1-e_x(W)}{\Omega_x}.
\tag{21}
\]

The remote source correlation \(f_x\) has not been discarded; it was included in (8) and canceled only through the exact identity \(S_x=f_x\Omega_x\).

For \(W=\Lambda_R\), \(n<R<m\), the critical nonroot estimate from [source-multiplicity-response.md](../../../../../../work/source-multiplicity-response.md) gives

\[
e_x(\Lambda_R)
\le Q_x(M_{\Lambda_R}^x>0)
\le C_\kappa R^2\binom{k}{2}(m-R)^{-\kappa}.
\tag{22}
\]

This is the second error to be sent to zero. It concerns the root-excluded port count in the target total current, and is distinct from the spectator-source rejection mass \(\rho_{\Lambda_n}\).

## 5. Critical infinite-volume passage and the precise mixing inputs

All finite identities above are first passed to the specified infinite critical free-current laws with \(x,P,S,W\) fixed. The finite-source current convergence and finiteness of the marked total-current components are the inputs already audited in [annealed-domain-mixing.md](../../../../../../work/annealed-domain-mixing.md) and [odd-source-total-current-mixing.md](odd-source-total-current-mixing.md), Section 5.

For detail, let \(C\) be the union of all total-current components meeting \(A_x\). In the \(Q_x\) law it is almost surely finite. In a branch \(\gamma_p\), its total law is exactly the \(Q_x\) total law conditioned on \(x\leftrightarrow p\), by (4); hence the same finiteness holds. This uses no general finiteness claim for a union of three currents.

For any fixed finite candidate \(C\), the record that it is this union is determined by connectivity inside \(C\) and zero crossing counts. On that record, \(K_x\) and \(\mathcal E_p^S\) can be decided from finitely many edges in \(C\): all \(B_p\)-sources lie there, and no supporting path can leave it. Multiplying a bounded cylinder function of \(Y_S\) by this record and by \(\mathbf1_{\mathcal E_p^S}\) is therefore a finite-coordinate operation. Equation (8), with its normalized spin coefficients, passes through free-box exhaustion for each record. Summing the records uses their total limiting mass one. A monotone-class argument then yields (8) and (12) as equalities of finite measures on the full observation space.

Equivalently, \(\mathcal E_p^S\) is a countable union of events that a specified finite subcurrent outside \(E(S)\) is supported. The component-record argument supplies the uniform finite approximation needed when passing its probability from finite boxes. The order is fixed sources, then box exhaustion, then escape of the ports.

After this passage, (9)–(22) follow as bounded measure identities and estimates. The current IIC is used only in the following local input, after the fixed-source infinite laws have been constructed. No assertion about the ends of an IIC component occurs anywhere in the argument.

For the primary input, [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1#S2.SS1), Theorem 2.4, gives inner/outer event mixing (2.8) and local stability when the far endpoint changes (2.9). Theorem 3.1 constructs \(\mu_{x\infty}\) in every \(d\ge3\). We use these at \(\beta_c\), with one sourced current. Their three-dimensional conclusion is qualitative; no four-dimensional quantitative rate or one-endedness theorem is imported.

To state the inputs with the needed edge convention, write \(\mathbb E\) for the lattice edge set and \(\mathbf n\) for the single current, and define

\[
\begin{aligned}
\mathfrak c_n(R)
=\sup_{\substack{x\in\Lambda_n\\p\notin\Lambda_R}}
\sup_{\substack{\mathcal A\in\sigma(\mathbf n|_{E(\Lambda_n)})\\
\mathcal F\in\sigma(\mathbf n|_{\mathbb E\setminus E(\Lambda_R)})}}
\left|\mu_{xp}(\mathcal A\cap\mathcal F)-\mu_{xp}(\mathcal A)\mu_{xp}(\mathcal F)\right|,
\end{aligned}
\tag{23}
\]

\[
\eta_n(m)=
\sup_{\substack{x\in\Lambda_n\\p\notin\Lambda_m}}
\operatorname{TV}\!\left(
\mu_{xp}|_{E(\Lambda_n)},\,
\mu_{x\infty}|_{E(\Lambda_n)}
\right).
\tag{24}
\]

The cited inputs give

\[
\mathfrak c_n(R)\longrightarrow0,
\qquad
\eta_n(m)\longrightarrow0
\quad\text{for fixed }n.
\tag{25}
\]

Indeed, if the outer scale supplied by Theorem 2.4 is \(N_0\), choose \(R\ge N_0+1\). Every nearest-neighbor edge outside \(E(\Lambda_R)\), including a crossing edge of \(\Lambda_R\), then has both endpoints outside \(\Lambda_{N_0}\). Thus its entire exterior sigma algebra is allowed in that theorem. The uniform event estimate (2.9), followed by Theorem 3.1, gives (24)–(25). The finite set of possible \(x\)'s causes no loss of uniformity. No finite-box-uniform version of Panis’s mixing is used.

## 6. Local convergence of the single source current

Let \(S=\Lambda_n\), \(W=\Lambda_R\), and \(P\cap\Lambda_m=\varnothing\), with \(n+1\le R<m\). Fix an arbitrary event \(E\) of the first current on \(E(\Lambda_n)\).

In a mixture branch, condition on the entire independent second current \(n_2\sim\mu_{B_p}\). The function

\[
n_1\longmapsto h_W(n_1+n_2)
\]

depends only on the exterior counts of \(n_1\), since \(h_W\) reads only exterior total counts. It is bounded between \(1/k\) and one. Applying (23) to its level sets and integrating gives

\[
\left|
E_{\gamma_p}[\mathbf1_E(n_1)h_W(N)]
-\mu_{xp}(E)E_{\gamma_p}h_W(N)
\right|
\le\mathfrak c_n(R).
\tag{26}
\]

The estimate is uniform in the conditioned second-current configuration. It therefore survives averaging over that current without changing its law or its sources. This is exactly where simultaneous inner/outer mixing is used. Local convergence of \(\mu_{xp}\) alone would not control the correlation with the inverse exterior multiplicity.

Let \(d_W=\lambda_S(h_W)\ge1/k\). Sum (26) with weights \(a_p\). The local IIC error is averaged with weights \(a_pE_{\gamma_p}h_W\), whose sum is \(d_W\). Hence

\[
\begin{aligned}
\left|
\frac{\sum_pa_pE_{\gamma_p}[\mathbf1_E(n_1)h_W]}
{d_W}
-\mu_{x\infty}(E)
\right|
&\le\frac{\mathfrak c_n(R)}{d_W}+\eta_n(m)\\
&\le k\mathfrak c_n(R)+\eta_n(m).
\end{aligned}
\tag{27}
\]

The factor \(k\) is needed only for the mixing error. The IIC marginal error does not receive another factor \(k\), because its weights were normalized exactly.

Combining (20) and (27) and taking the supremum over \(E\) proves the following theorem.

### Theorem 3. A fixed odd remote source set has the local pair-current IIC limit

For every fixed \(n\), odd \(k\), and \(0<\kappa<1/3\), uniformly over \(x\in\Lambda_n\) and \(k\)-port sets outside \(\Lambda_m\),

\[
\boxed{
\begin{aligned}
&\operatorname{TV}\!\left(
\mu_{\{x\}\cup P}|_{E(\Lambda_n)},\,
\mu_{x\infty}|_{E(\Lambda_n)}
\right)\\
&\quad\le
C_\kappa R^2\binom{k}{2}(m-R)^{-\kappa}
+C_\kappa k n^2\binom{k-1}{2}(m-n)^{-\kappa}\\
&\qquad\quad
+k\mathfrak c_n(R)+\eta_n(m).
\end{aligned}
}
\tag{28}
\]

For \(k=1\), the two source-rejection errors vanish, \(h_W=1\), and the argument reduces directly to the defining local IIC convergence.

For general fixed odd \(k\), choose \(R=\lfloor m^{\kappa/4}\rfloor\) once it contains \(\Lambda_{n+1}\). Then (28) is bounded by

\[
C_{\kappa,k,n}m^{-\kappa/2}
+k\mathfrak c_n(\lfloor m^{\kappa/4}\rfloor)
+\eta_n(m)
\longrightarrow0.
\tag{29}
\]

This proves (6). It is convergence of the actual single source-color law on complete local integer counts. The argument has not used deconvolution of a total-current law, comparison of colored laws after a color exchange, or a mixing assertion for the remote even-source spectator.

## 7. Local odd clusters through bounded parity toggles

Fix a finite odd set \(A\) of local vertices and an anchor \(x\). Choose a finite set of edges \(H\) such that

\[
\partial H=A\mathbin{\triangle}\{x\}.
\tag{30}
\]

Such an \(H\) is obtained by pairing the even set on the right and taking the symmetric difference of finite lattice paths. Enlarge a fixed \(\Lambda_n\) so that \(A\cup\{x\}\subset\Lambda_n\) and \(H\subset E(\Lambda_n)\). Put \(t_e=\tanh J_e\), \(\tau_H=\prod_{e\in H}t_e>0\), and define the local score

\[
\Psi_H(n)=
\prod_{e\in H}t_e^{\,1-2(n(e)\bmod2)}.
\tag{31}
\]

It satisfies \(\tau_H\le\Psi_H\le\tau_H^{-1}\). The empty join gives the constant score one.

For completeness, the exact source-toggle identity follows by summing integer counts at fixed parity. On a finite graph,

\[
Z_T=
\left(\prod_e\cosh J_e\right)
\sum_{\substack{\eta\in\{0,1\}^E\\\partial\eta=T}}
\prod_e t_e^{\eta(e)}.
\]

The bijection \(\eta\mapsto\eta\mathbin{\triangle}H\) changes \(T\) to \(T\mathbin{\triangle}\partial H\). Its weight ratio is precisely (31). Thus

\[
\frac{Z_{T\mathbin{\triangle}\partial H}}{Z_T}
=E_{\mu_T}\Psi_H.
\tag{32}
\]

This calculation sums zero and positive even counts into cosh, and odd counts into sinh. It is not an unweighted single-unit color flip.

Identity (32) passes to the critical free state with the finite source set fixed, since \(\Psi_H\) is a bounded cylinder function. With \(T=\{x\}\cup P\) and \(P\cap\Lambda_n=\varnothing\), its new source set is \(A\cup P\), whether or not \(x\in A\). Therefore

\[
\boxed{
\frac{g_{A\cup P}}{g_{\{x\}\cup P}}
=E_{\mu_{\{x\}\cup P}}\Psi_H.
}
\tag{33}
\]

The denominator is positive for every fixed finite \(P\), and the score has bounds independent of \(P\).

### Theorem 4. Uniform odd-cluster response

For every fixed local odd set \(A\), fixed anchor \(x\), and fixed odd \(k\),

\[
\boxed{
\sup_{\substack{|P|=k\\P\cap\Lambda_m=\varnothing}}
\left|
\frac{g_{A\cup P}}{g_{\{x\}\cup P}}
-\ell_x(A)
\right|
\longrightarrow0,
\qquad
\ell_x(A)=E_{\mu_{x\infty}}\Psi_H>0.
}
\tag{34}
\]

The error is bounded by \((\tau_H^{-1}-\tau_H)\) times the right side of (28), for a fixed window containing \(H\). The limit is independent of the port directions, their mutual distances, and the particular \(H\) in (30).

**Proof.** Apply Theorem 3 to the bounded local observable (31) in (33). For two probability measures, the difference of expectations of a bounded real function is at most its oscillation times their TV distance. Positivity follows from \(\Psi_H\ge\tau_H>0\). If \(H'\) has the same boundary, both finite scores have exactly the same expectation in (33) for every \(P\); their IIC expectations are equal by the just-proved convergence. \(\square\)

The coefficient does not depend on the fixed anchor. For two anchors \(x,z\), the already proved odd-root transport theorem gives

\[
\frac{g_{\{z\}\cup P}}{g_{\{x\}\cup P}}\longrightarrow1.
\]

Dividing the two versions of (34) shows \(\ell_z(A)=\ell_x(A)\). We therefore write \(\ell(A)\). In particular

\[
\ell(\{z\})=1
\quad\text{for every fixed }z.
\tag{35}
\]

For one remote port, (34) is the previously used local odd response coefficient in [fixed-odd-derivative-matching.md](../../../../../../work/fixed-odd-derivative-matching.md), equation (3). The coefficient itself is not a new object. What is added here is uniformity for every fixed odd number of remote ports, together with the source-colored local law behind it.

There are also intrinsic spin bounds sharper than the join-dependent bounds. For every fixed vertex \(z\), GKS applied to \(A\mathbin{\triangle}\{z\}\) and \(\{z,p\}\), with one remote port \(p\), gives \(g_{A\cup\{p\}}\ge g_{A\mathbin{\triangle}\{z\}}G_{zp}\). Conversely the finite pairing inequality, rooted at \(p\), gives \(g_{A\cup\{p\}}\le\sum_{a\in A}G_{ap}g_{A\setminus\{a\}}\). Divide by \(G_{xp}\) and use the fixed-root two-point ratios. Thus

\[
\boxed{
0<g_{A\mathbin{\triangle}\{z\}}
\le\ell(A)
\le\sum_{a\in A}g_{A\setminus\{a\}}
\le |A|.
}
\tag{35a}
\]

Empty even source sets have correlation one. The other fixed even correlations in the lower bound are strictly positive by finite-path lower bounds and GKS.

## 8. Every fixed local spin-odd observable

Let \(F\) be real valued, depend on finitely many spins, and satisfy \(F(-\sigma)=-F(\sigma)\). Its finite Walsh expansion is

\[
F=\sum_{\substack{A\subset D\\|A|\text{ odd}}}c_A\sigma_A.
\]

Define

\[
\ell(F)=
\sum_{\substack{A\subset D\\|A|\text{ odd}}}c_A\ell(A).
\tag{36}
\]

For a common fixed anchor \(x\) and every fixed odd \(k\), Theorem 4 gives

\[
\boxed{
\sup_{\substack{|P|=k\\P\cap\Lambda_m=\varnothing}}
\left|
\frac{\langle F\sigma_P\rangle_{\beta_c}^{\rm f}}
{\langle\sigma_x\sigma_P\rangle_{\beta_c}^{\rm f}}
-\ell(F)
\right|
\longrightarrow0.
}
\tag{37}
\]

The finitely many coefficients \(c_A\) cost only the corresponding finite sum of score oscillations in the bound. Thus (37) is an unconditional statement about the actual critical lattice, with no assumed field limit or pure-power normalization.

The functional \(\ell\) is real linear on fixed local odd observables, satisfies \(\ell(\sigma_z)=1\), and is translation invariant and invariant under the cubic lattice symmetries. Translation and cubic invariance follow by translating or applying the symmetry to both the finite correlation ratio and the escaping port set, then using anchor independence. These are discrete lattice symmetries only.

The functional is a normalized remote-source response, not a probability state. Its value on an odd linear combination may be positive, negative, or zero. The monomial positivity in (34) does not turn it into a positive functional on a full observable algebra.

Repeated spin insertions in a local observable are already reduced by \(\sigma_z^2=1\) in its Walsh expansion. For an odd remote occurrence list of bounded length, reduce its multiplicities modulo two first. The surviving set is nonempty and odd, and its cardinality is at most the original bound. Taking the maximum of the finitely many bounds in (28) extends (37) to those lists. The current source sets always use the surviving set.

### Separated fixed odd clusters

Let \(F_1,\ldots,F_{2s}\) be fixed local odd observables, and let their translations be centered at \(z_1,\ldots,z_{2s}\). If every distance \(\|z_i-z_j\|_\infty\) tends to infinity, then

\[
\boxed{
\frac{\left\langle\prod_{j=1}^{2s}\tau_{z_j}F_j\right\rangle}
{g_{\{z_1,\ldots,z_{2s}\}}}
\longrightarrow
\prod_{j=1}^{2s}\ell(F_j),
}
\tag{37a}
\]

uniformly over that separated geometry.

For monomials \(F_j=\sigma_{A_j}\), replace one translated cluster at a time by its center spin. At each replacement the remaining insertions form a remote odd source set of fixed cardinality: each of the other \(2s-1\) clusters, whether already replaced or not, has odd degree. Theorem 4 applies after translation, and the quotient at that step tends to \(\ell(A_j)>0\). The product of the finitely many quotients proves (37a). All intermediate spin denominators are positive. For general \(F_j\), expand the finitely many Walsh monomials before taking the ratio by the common center-spin denominator. The resulting finite sum has limit \(\prod_j\ell(F_j)\), including when some factor is zero. No division by \(\ell(F_j)\) is made.

### Growth of the norm of the local response functional

The failure of a probability-state interpretation can be made quantitative without a decay rate. Fix \(W=\Lambda_R\) containing \(0\), and let

\[
M_R^{\rm bdry}(\tau)
=\langle\sigma_0\rangle_{W}^{\tau},
\qquad \tau\in\{\pm1\}^{\partial_{\rm out}W}.
\]

This is a finite local odd function of the boundary spins. For ports beyond that boundary, DLR gives \(g_{\{0\}\cup P}=\langle M_R^{\rm bdry}\sigma_P\rangle\), so (37), with \(R\) fixed first, gives \(\ell(M_R^{\rm bdry})=1\). Boundary monotonicity and spin-flip symmetry give \(\|M_R^{\rm bdry}\|_\infty\le m_W^+(0)\). Consequently

\[
\boxed{
\|\ell\|_{\mathrm{odd}(\partial_{\rm out}\Lambda_R),\,\infty\to\mathbb R}
\ge\frac1{m_{\Lambda_R}^+(0)}
\longrightarrow\infty.
}
\tag{37b}
\]

The last limit is critical continuity of the plus magnetization, the same actual-model input underlying Panis’s Theorem 5.1 and the three-dimensional mixing theorem. Each fixed-support functional is finite, but there is no bound uniform over all supports in the spin sup norm. Thus \(\ell\) cannot extend as integration against a finite signed measure on full spin configurations, in particular not as a probability state. Equation (37b) asserts no power rate.

## 9. A local DLR constraint on the response functional

The reflected-multipoint branch supplied the following explicit application. It is a local conditional-spin identity and a consequence for \(\ell\), not a new continuum Ward identity.

Let \(N(0)=\{\pm e_1,\pm e_2,\pm e_3\}\), and write

\[
E_j=\sum_{\substack{A\subset N(0)\\|A|=j}}\sigma_A,
\qquad
m_0=E[\sigma_0\mid\sigma_{z},z\ne0]
=\tanh\!\left(\beta_c\sum_{z\in N(0)}\sigma_z\right).
\]

Set \(s=\tanh(2\beta_c)\) and \(D=(1+s^2)(1+3s^2)\). The exact odd Walsh expansion is

\[
m_0=a_1E_1+a_3E_3+a_5E_5,
\]

\[
a_1=\frac{s(1+3s^2+s^4)}{2D},
\qquad
a_3=-\frac{s^3}{4(1+3s^2)},
\qquad
a_5=\frac{s^5}{2D}.
\tag{38}
\]

To verify it without enumerating configurations, permutation symmetry and spin-flip oddness leave only those three coefficients. If the number of positive neighbors is six, five, or four, then \((E_1,E_3,E_5)\) equals \((6,20,6)\), \((4,0,-4)\), or \((2,-4,2)\). These give three nonsingular linear equations with right sides \(\tanh(6\beta_c)\), \(\tanh(4\beta_c)\), and \(\tanh(2\beta_c)\). The zero-sum case vanishes and the negative-sum cases follow by oddness. Solving those equations and using the elementary addition formulas for tanh gives (38). In particular \(a_1,a_5>0>a_3\).

This conditional identity and the six-neighbor expansion are classical. They are explicitly derived in [Perk, arXiv:1209.0731v4, Section 2.2, Lemmas 3–4, equations (9)–(14)](https://arxiv.org/html/1209.0731v4#S2.SS2), which was independently opened for this note. That source writes its rational coefficients in \(\tanh\beta\); (38) uses \(\tanh(2\beta_c)\). Only the exact conditional identity is used, not a high-temperature analyticity conclusion.

Put \(r_0=\sigma_0-m_0\). For any remote port set avoiding \(0\), the DLR equation gives \(\langle r_0\sigma_P\rangle=0\) exactly. Equation (37) therefore implies \(\ell(r_0)=0\). Cubic symmetry splits the twenty three-neighbor monomials into eight with one neighbor on each axis and twelve with an opposite pair and one perpendicular neighbor. The six five-neighbor monomials form one orbit. Hence

\[
\boxed{
\begin{aligned}
1={}&6a_1
+a_3\left[
8\ell(\sigma_{e_1}\sigma_{e_2}\sigma_{e_3})
+12\ell(\sigma_{e_1}\sigma_{-e_1}\sigma_{e_2})
\right]\\
&+6a_5\ell\!\left(
\prod_{z\in N(0)\setminus\{e_1\}}\sigma_z
\right).
\end{aligned}
}
\tag{39}
\]

Equivalently,

\[
\mathcal N_0=(1-6a_1)\sigma_0-a_3E_3-a_5E_5
=a_1\Delta_{\rm lat}\sigma_0+r_0
\]

has \(\ell(\mathcal N_0)=0\). This says that its normalized remote odd-source response vanishes. It supplies no rate that remains valid after multiplication by a first- or second-derivative scaling factor.

The contact residual is not identically zero: \(E[\sigma_0r_0]=E[1-m_0^2]\ge\operatorname{sech}^2(6\beta_c)>0\). Thus the conditional identity cannot be multiplied by an overlapping spin insertion and used after dropping its contact term.

## 10. Scope, provenance, and verification

The new finite mechanism is (8)–(12): restricted exterior switching gives a common positive submeasure on the full local colored observation space. Its rejection is bounded by an already established remote even-source hit estimate. The common inverse multiplicity recovery (18)–(21) and the pair-current mixture are from the preceding odd-source total-current note. The additional use of Panis is the simultaneous inner/outer estimate, applied after fixing the independent spectator current.

The primary mixing statement and the local IIC construction were read in Panis’s stated version, including their source geometry. The earlier finite-source critical passage, remote-source record bounds, and root-excluded window estimate are reused with their existing hypotheses. The coefficient for one remote source is the previously established native odd response coefficient. The six-neighbor application was supplied and independently checked by the reflected branch; its explicit derivation is included above.

The root and reflected branches independently checked the restricted colored switch, common-submeasure normalizers, inverse tilt, and conditional use of Panis before this note was finalized. The root supplied the short intrinsic bounds and separated-cluster consequence; the reflected branch supplied the boundary-functional norm consequence. A separate complete-file review is to be fixed against the final text. No graph enumeration or new mathematical executable was needed. Previously frozen files were not modified.

The conclusions are (6), (34), (37), and the stated fixed-cluster consequences for the actual critical nearest-neighbor free state. The estimate retains the qualitative moduli \(\mathfrak c_n\) and \(\eta_n\). It proves neither a polynomial rate for them, nor a first-order source derivative, nor the pure-power full-sequence non-Gaussian conformal scaling limit. For example, the convergence of an adjacent source score to its IIC mean does not control \(a^{-1}(E_{\mu_{\{x\}\cup P_a}}\Psi_e-1)\). Describing \(\ell\) as a common odd response channel records the displayed lattice correlation limit; it does not assert the construction of a CFT primary operator.
