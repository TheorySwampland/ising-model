# Fixed-source current completeness and a reconstructed full-plane Hilbert theorem

Adopted in Ising 3.3.3, batch 70, with the [complete independent nonauthor review](review-full-plane-hilbert-reconstruction.md). This is a new 648-LF reconstruction, not recovery of the lost old IH author body. The frozen mathematical text is unchanged. Earlier [FE](fixed-source-current-exhaustion.md) and [ID](summable-critical-current-deletion.md) already establish fixed-source and summable marked current laws; those facts carry no new priority claim here. Fixed-profile full-plane completeness is proved; IHR42? and the original goal remain open. [Exact sources, roles and limits](../input/full-plane-hilbert-source-audit.md).

2026-10-08 UTC. Unit **Ising 3.3.3**. **Explicit new reconstruction, author version 1.** New proof reconstruction and writing: current_six_degree_continuation. This manuscript has not yet received its own complete independent nonauthor review.

This is a newly written proof, not a byte recovery of the lost 414-LF manuscript *plane-hilbert-completion-and-escape.md*. The old author's argument is credited to retained_profile_continuation. Its historical Git blob c5b66abe578a65d3a458d19bdd7e93aeff9fc5ab is recorded only as an old identity; that body was not recovered or silently recreated under that identity. The actual recovered inputs are the complete old independent review, its source ledger and freeze, published at recovery commit abf09d168d5298ae104856db224b277600235935. The present author was that old reviewer and is an author of this new reconstruction. The old review is a source, not an independent review of this new text. Root and the former author can provide author-side reconstruction checks; a different reviewer must assess the new frozen body.

The result is an exact theorem for the original nearest-neighbor critical Ising state, one fixed positive summable target and one fixed summable plane precision profile. We prove completeness of the finite-component expansion under every finite actual pin record and under the whole microscopic plane, strong convergence of its Hilbert vector, and the original countable-erasure compensator including both target and likelihood gains. The proof supplies no rate uniform in the geometric scale \(R\); the required \(R\)-first recovery and the non-Gaussian conformal-limit problem remain open.

## 1. Model, physical labels and finite algebra

Let \(\mu\) be the prescribed zero-field nearest-neighbor critical free Ising state on \(\mathbb Z^3\), with coupling \(\beta_c>0\). Write
\[
 Q_N=[-N,N]^3\cap\mathbb Z^3,\qquad
 P=\{x_1=0\},\qquad D=\{x_1>0\},\qquad
 \theta(x_1,x_2,x_3)=(-x_1,x_2,x_3).
 \tag{IHR1}
\]
The free spin law on \(Q_N\) is \(\mu_N\). Initially \(Z=\sum_{x\in D}b_x\sigma_x\) has finite support and \(b_x\ge0\); Section 8 removes this support cutoff for \(\sum_xb_x<\infty\). Zero targets are allowed. All outer limits first keep the target, any named finite source sets, and any named finite pin record fixed.

For finite loop-free graphs we absorb inverse temperature into finite nonnegative pair couplings \(J_e\). In a finite-graph formula, \(Z\) denotes its nonnegative linear target on that graph. We use
\[
 \mathcal Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\!\left(\sum_{e\subset U}J_e\sigma_{e^-}\sigma_{e^+}
                 +\sum_{x\in U}h_x\sigma_x\right),\qquad
 \mathcal Z_\varnothing=1,\qquad
 w_U(n)=\prod_{e\subset U}\frac{J_e^{n_e}}{n_e!}.
 \tag{IHR2}
\]
The boundary \(\partial n\) is the set of vertices with odd incident total count. A current with source set \(A\) has probability proportional to this exact \(w_U(n)\) on \(\partial n=A\); a specified two-current law is the product of its two source laws, whenever their normalizers are positive. The vacuum current partition is exactly \(\mathcal Z_U(0)\). For ordered physical labels \(x,y\), the parity source is \(A_{xy}=\{x\}\triangle\{y\}\). Define \(W_{xy}(C)\) to be the sum of \(w_C(n_1)w_C(n_2)\) over two currents on the induced \(C\), with boundaries \(A_{xy}\) and \(\varnothing\), whose union is connected on all of \(C\), and with both physical labels in \(C\). It is zero if a label is absent. A singleton is connected, and
\[
 W_{xx}(\{x\})=1,\qquad
 W_Z(C)=\sum_{x,y\in C}b_xb_yW_{xy}(C)\ge0.
 \tag{IHR3}
\]
Every current weight on the critical lattice is \(\prod_e\beta_c^{n_e}/n_e!\). Repeated labels retain their root even when their parity cancels. Positivity in IHR3 is entrywise; no positive-semidefinite property of the matrix \(W(C)\) is assumed.

We will use the finite signed-field identity
\[
 \operatorname{Var}_{U,h}Z
 =\sum_{\substack{\varnothing\ne C\subset U\\ C\ {\rm connected}}}
 W_Z(C)\left(\frac{\mathcal Z_{U\setminus C}(h)}
                         {\mathcal Z_U(h)}\right)^2,
 \qquad h\in\mathbb R^U .
 \tag{IHR4}
\]
The numerator restricts the existing field; it adds no field from a deleted vertex. Here is a positive-law derivation, so no signed current is interpreted as a probability. This is the finite HP/D algebra, restated with its constants.

Take two independent actual spins \(\sigma,\tau\) with the same field \(h\). On their disagreement set \(S=\{x:\sigma_x\ne\tau_x\}\), put \(d=(\sigma-\tau)/2\), and on its complement put \(a=(\sigma+\tau)/2\). The doubled energy is
\[
 2\sum_eJ_e(a_{e^-}a_{e^+}+d_{e^-}d_{e^+})+2\sum_xh_xa_x.
\]
Summing the two disjoint spin systems yields
\[
 \mathbb P_h(S)
 =2^{-|U|}\frac{\mathcal Z_S(2J,0)
                   \mathcal Z_{U\setminus S}(2J,2h)}
                  {\mathcal Z_U(J,h)^2}.
 \tag{IHR4a}
\]
Given \(S\), \(d\) is the zero-field spin system at couplings \(2J\). Consequently
\(\operatorname{Var}_hZ=2E_h(\sum_{x\in S}b_xd_x)^2\)
has the following unnormalized positive current expansion: sum, over \(S,x,y,n\) with \(x,y\in S\) and \(\partial n=A_{xy}\), the weight
\[
 2^{1-|U|}b_xb_y w_{2J,S}(n)
 \frac{\mathcal Z_{U\setminus S}(2J,2h)}
      {\mathcal Z_U(J,h)^2}.
 \tag{IHR4b}
\]
For a connected root component \(C\) in a fixed total current, the incidence rank over \(\mathbb F_2\) is \(|C|-1\). If the total occupation is \(m\), there are \(2^{m-|C|+1}\) colorings with the specified first-color boundary. The second boundary is then empty. Binomial allocation of the labelled edge copies gives
\[
 W_{xy}(C)
 =2^{1-|C|}
   \sum_{\substack{\partial n=A_{xy}\\n\ {\rm connected\ on}\ C}}
        w_{2J,C}(n).
 \tag{IHR4c}
\]
The formula also holds for a rooted singleton. Extract \(C\) in IHR4b. Distinct labels lie in the same component by parity, while a repeated label specifies its own component. Crossing occupations vanish. The complementary sum, writing \(T=S\setminus C\), is
\[
 \sum_{T\subset U\setminus C}
 \mathcal Z_T(2J,0)\mathcal Z_{U\setminus(C\cup T)}(2J,2h)
 =2^{|U|-|C|}\mathcal Z_{U\setminus C}(J,h)^2,
\]
by normalization of IHR4a on \(U\setminus C\). The remaining factor is exactly \(2^{1-|C|}\), proving IHR4. All sums converge absolutely on the finite graph. Zero couplings and zero target variance require no division by a vanishing source normalizer.

For every finite set \(C\), whether connected or not, define on the original infinite spin sample
\[
 L_C(\sigma)=
 \exp\!\left(-\beta_c\sum_{e:\ e\cap C\ne\varnothing}
                      \sigma_{e^-}\sigma_{e^+}\right),
 \qquad a_C=E_\mu L_C.
 \tag{IHR5}
\]
Each incident edge is counted once. This is a bounded positive local observable. Its finite counterpart \(L_{C,N}\) includes only edges of \(Q_N\), and, for \(C\subset Q_N\),
\[
 a_{C,N}=E_{\mu_N}L_{C,N}
       =\frac{\mathcal Z_{Q_N\setminus C}}{\mathcal Z_{Q_N}}.
 \tag{IHR5a}
\]
Multiplication cancels all edges incident to \(C\); the isolated spins contribute normalized factor one. For fixed \(C\), \(L_{C,N}=L_C\) once all incident edges are included, so \(a_{C,N}\to a_C\). Infinite quantities here and below are expectations of local observables, not quotients of infinite partition functions.

## 2. No infinite component in the actual fixed-source law

We use two established critical inputs at their precise scope. The nearest-neighbor critical-continuity theorem gives \(m^+_{Q_N}(x)\to0\) for each fixed \(x\). Monotone coupling of plus and minus states then makes them equal, and sandwiches every Gibbs state, identifying the prescribed critical state uniquely. The random-current theorems of Aizenman–Duminil-Copin–Sidoravicius [ADS] give local free/plus vacuum-current limits and at most one infinite component in their **mixed free/plus pair**. We next identify that mixed pair with the needed free/free law and prove absence of percolation. We do not use a current FKG inequality.

For a finite edge set \(F\), ADS (2.11) writes the probability that every count on \(F\) is even as
\[
 E_{\mu^\#}\exp\!\left(-\beta_c\sum_{e\in F}
                      \sigma_{e^-}\sigma_{e^+}\right)
       \prod_{e\in F}\cosh\beta_c,\qquad \#\in\{0,+\}.
 \tag{IHR6}
\]
Critical spin uniqueness makes these probabilities equal. Inclusion-exclusion recovers every finite parity distribution. Given those parities, the edge counts have the same independent parity-conditioned Poisson kernels for either boundary convention; their kernel does not depend on the outer box. Thus the full local current laws agree, not just their support marginals. This also supplies convergence of each finite-edge distribution in total variation: its finitely many parity weights converge and its conditional count kernels are fixed. Denote the common infinite vacuum-current law by \(\mathbb P^0\). The ADS uniqueness theorem now applies to the union of two independent \(\mathbb P^0\) currents.

For distinct fixed \(x,y\), first restrict a connection to paths inside a fixed \(Q_K\). This event depends on finitely many edge occupations. Write \(G_N(x,y)=E_{\mu_N}(\sigma_x\sigma_y)\). In every larger free box, switching gives
\(\mathbb P_N^{0,0}(x\leftrightarrow y)=G_N(x,y)^2\).
Local convergence of the restricted event, and then \(K\uparrow\infty\), give
\[
 \mathbb P^{0,0}(x\leftrightarrow y)\le G(x,y)^2\le G(x,y),
 \qquad G(x,y)=E_\mu(\sigma_x\sigma_y).
 \tag{IHR7}
\]
The diagonal has value one. This argument does not treat an unrestricted connection as a cylinder event.

Moreover \(G(x,y)\to0\) as \(|x-y|\to\infty\): condition on spins outside a growing box about \(x\). Its conditional magnetization at \(x\) lies between the minus and plus magnetizations, so multiplication by an outside \(\sigma_y\) gives the absolute bound by that box's plus magnetization. Let \(p=\mathbb P^{0,0}(0\leftrightarrow\infty)\). Translation invariance, uniqueness of a possible infinite component, and Cauchy–Schwarz, applied to the number of vertices of a finite set \(B\) lying in it, give
\[
 p^2\le\frac1{|B|^2}\sum_{x,y\in B}
        \mathbb P^{0,0}(x\leftrightarrow y)
 \le\frac1{|B|^2}\sum_{x,y\in B}G(x,y).
 \tag{IHR8}
\]
For growing cubes the last average vanishes: bounded-distance pairs have vanishing relative number, and the other correlations are uniformly small by the preceding decay. Hence \(p=0\). Countability of lattice roots proves that every component of this actual vacuum pair is finite almost surely.

We next extend this statement to **every fixed pair of finite even source sets**. Fix one finite even \(A\), choose finite nearest-neighbor paths pairing its points, and let \(F_A\) be their edge symmetric difference, so \(\partial F_A=A\). On these finitely many edges the involution
\[
 (T_A n)_e=n_e+(-1)^{n_e}
\]
interchanges \(0\leftrightarrow1,2\leftrightarrow3,\ldots\); elsewhere it leaves the count unchanged. It changes the source parity by \(A\). For a vacuum current define
\[
 D_A(n)=\frac{w(T_A n)}{w(n)}
 =\prod_{e\in F_A}
 \begin{cases}
 \beta_c/(n_e+1),&n_e\ {\rm even},\\
 n_e/\beta_c,&n_e\ {\rm odd}.
 \end{cases}
 \tag{IHR9}
\]
This is a finite product, not a ratio of infinite weights. In a free box containing the paths, change of variables gives exactly
\[
 E_N^0[D_A f(T_A n)]
     =G_{A,N}E_N^A f,\qquad
 E_N^0D_A=G_{A,N},\qquad
 G_{A,N}=E_{\mu_N}\prod_{x\in A}\sigma_x.
 \tag{IHR10}
\]
The density is evaluated before the pushforward. Empty \(A\) gives \(D_A=1\).

We must justify its infinite passage. There is a constant depending on these fixed paths with
\(D_A\le C_A\prod_{e\in F_A}(1+n_e)\).
Given the finite parity vector on \(F_A\), the count variables there are independent and
\[
 E(e^{t n_e}\mid n_e\ {\rm even})
   =\frac{\cosh(\beta_c e^t)}{\cosh\beta_c},\qquad
 E(e^{t n_e}\mid n_e\ {\rm odd})
   =\frac{\sinh(\beta_c e^t)}{\sinh\beta_c}.
 \tag{IHR11}
\]
Both are finite for every fixed \(t\), uniformly in the outer box. All fixed polynomial moments of \(D_A\), including an \(L^p\) moment for some \(p>1\), are therefore uniformly bounded. Source constraints change the parity probabilities, not these conditional kernels. GKS for a fixed pairing, followed by the positive path lower bounds for its pair correlations, gives \(G_{A,N}\ge c_A>0\). Local spin convergence gives \(G_{A,N}\to G_A>0\).

For a bounded finite-edge test in IHR10, truncate the density, pass the finite-edge limit, and remove the truncation by the proved uniform integrability. The resulting exact law is
\[
 \mathbb P^A=(T_A)_*
       \left(\frac{D_A}{G_A}\,\mathbb P^0\right).
 \tag{IHR12}
\]
The same procedure with \(f=1\) verifies its normalization. Apply this separately to two fixed even source sets. The pre-pushforward pair is absolutely continuous with respect to the vacuum pair, so it has only finite components. Adding or removing finitely many edges can join only finitely many of those finite components; it cannot create an infinite one. Thus every component remains finite in the actual limiting pair of fixed-source currents. All paths, density bounds and lower normalizers depend on the fixed sources. No tightness uniform over \(R\)-dependent source sets is asserted.

## 3. Complete full-box masses and every finite actual pin record

Let \(\mathscr C\) be the countable collection of nonempty finite connected lattice vertex sets. For fixed labels \(x,y\), the event that their root component is exactly \(C\in\mathscr C\) has a finite certificate: the internal union connects \(C\), and every edge crossing \(C\) has count zero in both colors. Its probability therefore passes through the local fixed-source current limit just proved. Factorization in finite boxes and IHR5a identify
\[
 G(x,y)\mathbb P^{A_{xy},0}(C_x=C)
        =W_{xy}(C)a_C^2 .
 \tag{IHR13}
\]
The limiting root component is finite. If the labels are distinct, the local parity constraint forces the second label to lie in that same finite component. If they coincide, the physical root is still retained. Summing the exhaustive finite components, and then the nonnegative target coefficients, yields
\[
 G(x,y)=\sum_{C\in\mathscr C}W_{xy}(C)a_C^2,
 \qquad
 \operatorname{Var}_\mu Z=\sum_{C\in\mathscr C}W_Z(C)a_C^2.
 \tag{IHR14}
\]
Pair source normalizers are positive on this connected positive-coupling lattice. The identities themselves need no division for a zero target.

Define \(w_N(C)=\mathbf1_{\{C\subset Q_N\}}W_Z(C)a_{C,N}^2\) and \(w(C)=W_Z(C)a_C^2\). They converge pointwise, and their total masses converge to \(\operatorname{Var}_\mu Z\). Since
\[
 \sum_C|w_N(C)-w(C)|
 =\sum_Cw_N(C)+\sum_Cw(C)
       -2\sum_C\min\{w_N(C),w(C)\}\longrightarrow0,
\]
by domination of the last summand by \(w(C)\), we obtain the paid outer-box tail
\[
 \lim_{K\to\infty}\limsup_{N\to\infty}
       \sum_{C\not\subset Q_K} w_N(C)=0 .
 \tag{IHR15}
\]
This is a fixed-target statement. In particular it is stronger than merely local convergence of current occupations.

For a finite deterministic pin set \(B\) and \(C\cap B=\varnothing\), put
\[
 r_C^B=E_\mu[L_C\mid\sigma_B].
\]
In finite volume this is the ratio of the two normalized partitions on the actual pin-conditioned graph: after pinning \(B\), delete \(C\) and restrict the pin-induced signed field. Cancellation by \(L_{C,N}\) includes the edges from \(C\) to the fixed spins. No independent deleted-state sample is introduced.

For any actual pin atom \(\sigma_B=\eta\), positivity gives
\[
 p_{B,N}(\eta)\,r_{C,N}^B(\eta)
 =E_{\mu_N}[L_{C,N}\mathbf1_{\{\sigma_B=\eta\}}]
 \le a_{C,N},
 \qquad p_{B,N}(\eta)=\mu_N(\sigma_B=\eta).
 \tag{IHR16}
\]
The finite-energy property and local convergence make the limiting \(p_B(\eta)>0\), so its reciprocal square is bounded along the outer limit for this fixed \(B,\eta\). IHR16 bounds the conditional component tail by this fixed factor times IHR15. Every fixed component term converges by the bounded-local-observable formula and finite joint spin probabilities. Passing the **entire** finite IHR4 sum consequently proves
\[
 \boxed{\ 
 \operatorname{Var}_\mu(Z\mid\sigma_B)
   =\sum_{\substack{C\in\mathscr C\\ C\cap B=\varnothing}}
       W_Z(C)(r_C^B)^2
 \ }\quad\text{at every finite actual pin atom}.
 \tag{IHR17}
\]
A target spin already pinned contributes a constant, so the surviving internal coefficients remain exactly \(W_Z(C)\). The factor \(p_B(\eta)^{-2}\) has not been used uniformly over increasing plane windows. We have also not invoked a current percolation theorem on an infinitely pinned half-space.

## 4. The provisional defect and its exact Hilbert meaning

Fix any deterministic increasing exhaustion \(I_n\uparrow P\) by finite sets. Put \(m_B=E_\mu[Z\mid\sigma_B]\), \(m_P=E_\mu[Z\mid\sigma_P]\), and \(r_C^P=E_\mu[L_C\mid\sigma_P]\). For each fixed \(C\) avoiding \(P\), its conditional-expectation martingale converges in \(L^2\) and almost surely. The conditional first and second moments of the bounded \(Z\) do as well. Fatou applied to IHR17 gives only the provisional inequality
\[
 \kappa_P:=\operatorname{Var}_\mu(Z\mid\sigma_P)
 -\sum_{\substack{C\in\mathscr C\\C\cap P=\varnothing}}
        W_Z(C)(r_C^P)^2\ge0.
 \tag{IHR18}
\]
We do not set this possible loss to zero until the tail argument in Section 6.

Use the single separable Hilbert space
\(\mathscr H=\mathbb R\oplus\ell^2(\mathscr C)\), setting excluded coordinates to zero, and define
\[
 \Psi_n=\left(m_{I_n},
       \big(\sqrt{W_Z(C)}\,r_C^{I_n}
                    \mathbf1_{\{C\cap I_n=\varnothing\}}\big)_C\right),
 \qquad
 \Psi_P=\left(m_P,
       \big(\sqrt{W_Z(C)}\,r_C^P
                    \mathbf1_{\{C\cap P=\varnothing\}}\big)_C\right).
 \tag{IHR19}
\]
IHR17–18 imply pointwise
\[
 \|\Psi_n\|^2=E[Z^2\mid\sigma_{I_n}],\qquad
 \|\Psi_P\|^2=E[Z^2\mid\sigma_P]-\kappa_P.
 \tag{IHR19a}
\]
Thus the vectors really are square summable and measurable, and belong to \(L^2(\mu;\mathscr H)\), before any Hilbert conditional expectation is used.

For finite \(B\subset P\) define the entire remaining-plane hit mass
\[
 H_B=\sum_{\substack{C\in\mathscr C\\ C\cap B=\varnothing\\
                                  C\cap(P\setminus B)\ne\varnothing}}
                  W_Z(C)(r_C^B)^2 .
 \tag{IHR20}
\]
This is a nonnegative component functional of the **actual** conditional spin law. It is not a probability assigned to signed ghost currents. The common local likelihood and the tower property give \(E[r_C^P\mid\sigma_B]=r_C^B\) for \(C\cap P=\varnothing\). Computing the conditional second norm in IHR19a therefore yields exactly
\[
 E\!\left[\|\Psi_P-E[\Psi_P\mid\sigma_B]\|^2\mid\sigma_B\right]
 =H_B-E[\kappa_P\mid\sigma_B].
 \tag{IHR20a}
\]
All coordinate sums here are nonnegative integrable squares, so conditional Tonelli applies.

There is a useful check on the possible escape. Let \(\Pi_n\Psi_P=E[\Psi_P\mid\sigma_{I_n}]\). The vector \(e_n=\Psi_n-\Pi_n\Psi_P\) has zero scalar coordinate and occupies only components meeting \(P\) but avoiding \(I_n\). Those coordinates are orthogonal to \(\Psi_P\) and to every projection \(\Pi_n\Psi_P\). Using IHR19a and the Hilbert projection identity gives
\[
 E\|e_n\|^2=E\kappa_P+E\|\Psi_P-\Pi_n\Psi_P\|^2,
 \qquad
 E\|\Psi_n-\Psi_P\|^2
   =E\kappa_P+2E\|\Psi_P-\Pi_n\Psi_P\|^2.
 \tag{IHR21}
\]
The factor two is essential. Hilbert martingale convergence alone leaves \(E\kappa_P\); it has not proved strong convergence of \(\Psi_n\).

## 5. The actual whole-plane law and each fixed component

We restate the uniform half-space passage from PD, because a finite reflection identity does not by itself justify conditioning on an infinite plane. Let \(D_N=D\cap Q_N\). For any deterministic entire pattern \(\tau\in\{-1,1\}^P\), the field on \(D_N\) from the fixed plane is
\[
 g_i(\tau)=\beta_c\sum_{\substack{p\in P\\p\sim i}}\tau_p,
 \qquad
 h_{N,i}=\beta_c\#\{j\in D\setminus Q_N:j\sim i\}.
\]
Let \(\nu_N^{\tau,b}\) be the finite half-box law with field \(g(\tau)+b\), where \(-h_N\le b\le h_N\). The case \(b=0\) has free outer edges, while retaining all plane interactions. Plane and outer edges are different sets, including at corners.

Common-site, common-uniform heat-bath updates couple the fields \(g-h_N,g+b,g,g+h_N\) with both intermediate configurations between the two extremes. A stationary joint law exists by finite-state Cesàro averaging; no uniform mixing time is required. For any fixed finite \(K\subset D_N\), the disagreement union bound and the finite DSS Theorem 1.1 give
\[
 \begin{aligned}
 \|\nu_N^{\tau,b}|_K-\nu_N^{\tau,0}|_K\|_{\rm TV}
 &\le \frac12\sum_{x\in K}
         \big(m_{g+h_N}(x)-m_{g-h_N}(x)\big)\\
 &\le\sum_{x\in K}m^{D_N}_{h_N}(x)
 \le\sum_{x\in K}m^+_{Q_N}(x)=:d_N(K)\longrightarrow0 .
 \end{aligned}
 \tag{IHR22}
\]
DSS compares an arbitrary signed background \(g\) with zero background. Only after that step are all fields nonnegative. Embed \(D_N\) in \(Q_N\), restore its missing nonnegative couplings and the other plus-boundary fields, and apply GKS to obtain the last inequality. The field \(h_N\) is exactly the restriction of the full-box external-plus field to \(D_N\). The bound is uniform over every \(\tau\) and every admissible \(b\).

Conditioning a larger half-box on the outside of \(D_N\) produces a mixture of these same kernels, so IHR22 makes all fixed finite marginals Cauchy uniformly in \(\tau\). Their compatible limits define a measurable kernel \(\nu^\tau\): each finite kernel uses finitely many plane coordinates. In the original critical state, condition first on \(\sigma_P\) and \(\sigma_{Q_N^c}\) and use finite DLR. The two open half-boxes are independent **at this conditioning**, but their two outer patterns may be correlated. Replace both local kernels by the corresponding \(\nu_N^{\tau,0}\), paying the deterministic errors in IHR22 before averaging the outside patterns. A countable cylinder algebra then gives
\[
 \mu(d\sigma_D,d\sigma_{\theta D}\mid\sigma_P=\tau)
       =\nu^\tau(d\sigma_D)\otimes
                         \theta\nu^\tau(d\sigma_{\theta D}),
 \quad\text{for }\mu_P\text{-a.e. }\tau .
 \tag{IHR23}
\]
The kernels are defined for all plane patterns; this identification with the original conditional law is an almost-sure statement. For the present bounded half-space target,
\[
 E[m_P^2]=E[Z\,\theta Z],\qquad
 E\operatorname{Var}(Z\mid\sigma_P)
       =\operatorname{Var}_\mu Z-\operatorname{Cov}_\mu(Z,\theta Z).
 \tag{IHR23a}
\]
The corresponding statements for \(L^2\) half-space targets follow by cylinder approximation. This is a microscopic lattice conditional product, with no conclusion about a limiting field conditioned on a macroscopic trace.

For a fixed \(C\subset D_N\), let \(P_N=P\cap Q_N\) and
\[
 q_N(\eta)=2^{-|P_N|}
       \exp\!\left(\beta_c\sum_{\substack{e\subset P_N}}
                           \eta_{e^-}\eta_{e^+}\right).
\]
The finite full-plane marginal and its deletion ratio are
\[
 \mu_{N,P_N}(\eta)
  =\frac{q_N(\eta)\mathcal Z_{D_N}(g^\eta)^2}
         {\mathcal Z_{Q_N}},\qquad
 r_{C,N}^{P_N}(\eta)
  =\frac{\mathcal Z_{D_N\setminus C}(g^\eta)}
         {\mathcal Z_{D_N}(g^\eta)}.
\]
Their exact squared identity is
\[
 E_{\mu_N}\big[(r_{C,N}^{P_N})^2\big]
   =\frac{\mathcal Z_{Q_N\setminus(C\cup\theta C)}}
          {\mathcal Z_{Q_N}}
   =a_{C\cup\theta C,N}.
 \tag{IHR24}
\]
Multiplication replaces both reflected half partitions by the deleted half partition, while leaving the actual plane weight intact. There is one full-box partition ratio on the right. Replacing the squared plane weight by a free-plane or one-half marginal would change this identity.

The left side involves varying nonlocal functions and varying marginals, so local spin convergence alone is insufficient. Let \(K_C\subset D\) contain every off-plane spin on which \(L_C\) depends, let \(M_C=\|L_C\|_\infty<\infty\), and define
\(\widetilde r_C(\tau)=\nu^\tau[L_C(\,\cdot\,,\tau)]\).
The plane coordinates needed in this evaluation are finite. IHR22 implies, once \(K_C\subset D_N\),
\[
 \sup_\tau|r_{C,N}^{P_N}(\tau)-\widetilde r_C(\tau)|
                  \le2M_Cd_N(K_C)\longrightarrow0 .
 \tag{IHR25}
\]
IHR23 identifies \(\widetilde r_C=r_C^P\) almost surely in the actual plane law. Approximate \(\widetilde r_C\), and its square, by the ratio from **one fixed large half-box**. That approximant is a bounded plane cylinder. Local convergence applies to that one fixed function; the uniform estimate in IHR25 bounds the errors under both changing laws. The right side of IHR24 converges by IHR5. Therefore
\[
 E_\mu[(r_C^P)^2]=a_{C\cup\theta C},\qquad C\subset D.
 \tag{IHR25a}
\]
There is also a direct check: conditional on the plane, \(L_C\) and \(L_{\theta C}\) have identical means and are independent by IHR23. Since there is no edge between the open halves, their product is \(L_{C\cup\theta C}\), with no doubled edge cancellation.

A contributing connected component avoiding \(P\) and carrying a source in \(D\) lies entirely in \(D\). Using IHR18, IHR23a and IHR25a, at this stage the mean defect is only known to be
\[
 E\kappa_P
   =\operatorname{Var}_\mu Z-\operatorname{Cov}_\mu(Z,\theta Z)
     -\sum_{\substack{C\in\mathscr C\\C\subset D}}
                       W_Z(C)a_{C\cup\theta C}.
 \tag{IHR26}
\]
We now pay the missing tail of this sum.

## 6. The reflected component tail eliminates the defect

The decisive input is the finite reflected-current screen's Eq. (8), whose proof can be retained on a tail of the component expansion. Here it is with the actual normalization. For \(U\subset D_N\) set
\(p_U(\eta)=\mathcal Z_U(g^\eta)/\mathcal Z_U(0)\).
Expanding the edges between \(U\) and \(P_N\) gives the Walsh polynomial
\[
 p_U(\eta)=
 \prod_{e\in E(U,P_N)}\cosh\beta_c
 \sum_{F\subset E(U,P_N)}(\tanh\beta_c)^{|F|}
       \langle\sigma_{\partial_U F}\rangle_{U,0}
       \eta_{\partial_{P_N}F}.
 \tag{IHR27}
\]
Every coefficient is nonnegative by GKS. In \(p_{D_N}\), retain only the edge subsets already available to \(U\). Their correlations are at least those in \(U\) by zero-field GKS domain comparison, and the extra common \(\cosh\beta_c\) factors are at least one. All omitted contributions are nonnegative. Thus both \(p_U\) and \(p_{D_N}-p_U\) have nonnegative Walsh coefficients. Products reduce monomials by parity and preserve coefficient positivity.

Every spin monomial has nonnegative mean in the zero-field ferromagnetic plane weight \(q_N\). It follows that
\(\sum_\eta q_N(\eta)p_U(\eta)[p_{D_N}(\eta)-p_U(\eta)]\ge0\).
Put \(U=D_N\setminus C\), and restore the partition constants. With
\(r_{C,0}^{D_N}=\mathcal Z_{D_N\setminus C}(0)/\mathcal Z_{D_N}(0)\),
this yields
\[
 E_{\mu_N}[(r_{C,N}^{P_N})^2]
 \le r_{C,0}^{D_N}\,E_{\mu_N}r_{C,N}^{P_N}
 =r_{C,0}^{D_N}a_{C,N}.
 \tag{IHR28}
\]
It is an averaged inequality under the full **squared** plane marginal. No pointwise partition-ratio comparison in a signed pin field is asserted.

Define \(u_N(C)=W_Z(C)E_{\mu_N}[(r_{C,N}^{P_N})^2]\) for \(C\subset D_N\), and zero otherwise. For its tail, IHR28 and Cauchy–Schwarz give
\[
 \begin{aligned}
 \sum_{C\not\subset Q_K}u_N(C)
 &\le
 \left(\sum_{C\not\subset Q_K}w_N(C)\right)^{1/2}
 \left(\sum_{\substack{C\in\mathscr C\\C\subset D_N}}
              W_Z(C)(r_{C,0}^{D_N})^2\right)^{1/2}\\
 &=
 \left(\sum_{C\not\subset Q_K}w_N(C)\right)^{1/2}
       \big(\operatorname{Var}^{\rm f}_{D_N}Z\big)^{1/2}\\
 &\le
 \left(\sum_{C\not\subset Q_K}w_N(C)\right)^{1/2}
       \big(\operatorname{Var}_{\mu_N}Z\big)^{1/2}.
 \end{aligned}
 \tag{IHR29}
\]
The first factor was paid in IHR15. The second equality is only the **finite** free half-box identity IHR4. The last inequality uses positive source coefficients and zero-field GKS. For this fixed target the second factor is bounded by \(\|Z\|_\infty\). There is no appeal to an infinite half-space current or to the conditional tail we are trying to prove.

For each fixed \(K\) only finitely many \(C\subset Q_K\) occur, and their \(u_N(C)\) converge by IHR24–25a. IHR29 permits passage of the full sum. Its finite total is
\(\operatorname{Var}_{\mu_N}Z-\operatorname{Cov}_{\mu_N}(Z,\theta Z)\),
by finite reflection and IHR4 after \(P_N\). Both terms converge by finite target support. Comparison with IHR26 proves
\[
 \boxed{\ \kappa_P=0\quad\mu\text{-almost surely},\qquad
 \operatorname{Var}_\mu(Z\mid\sigma_P)
       =\sum_{C\cap P=\varnothing}W_Z(C)(r_C^P)^2.\ }
 \tag{IHR30}
\]
Nonnegativity of the provisional defect is needed to go from its zero mean to this almost-sure statement.

IHR20a–21 now give, for every finite \(B\subset P\) and every deterministic finite exhaustion \(I_n\uparrow P\),
\[
 \boxed{\ 
 H_B=E[\|\Psi_P-E[\Psi_P\mid\sigma_B]\|^2\mid\sigma_B],
 \qquad \Psi_n\longrightarrow\Psi_P
          \ \text{in }L^2(\mu;\mathscr H).
 \ }
 \tag{IHR31}
\]
The auxiliary symmetric outer boxes used to control tails need not coincide with the observation windows \(I_n\). At \(B=\varnothing\), the identities also retain the likelihood contribution:
\[
 \begin{aligned}
 H_\varnothing
 &=\operatorname{Var}_\mu Z
      -\sum_{C\subset D}W_Z(C)a_C^2\\
 &=\operatorname{Cov}_\mu(Z,\theta Z)
      +\sum_{C\subset D}W_Z(C)
                   \big(a_{C\cup\theta C}-a_C^2\big)
   =E\|\Psi_P-E\Psi_P\|^2 .
 \end{aligned}
 \tag{IHR31a}
\]
Each term in the second sum is nonnegative by conditional Jensen and IHR25a.

## 7. Countably many actual erasure clocks and both gain budgets

Let \(q_i\ge0\), \(i\in P\), be deterministic and satisfy \(Q=\sum_{i\in P}q_i<\infty\). In this section unqualified expectations also integrate the independent clocks when present. Take independent uniforms, independent of the original spin sample, and set
\[
 T_i=\frac{U_i}{q_i(1-U_i)},\qquad
 B_\alpha=\{i:T_i\le\alpha\},\qquad
 \mathsf E_\alpha=(\mathbf1_{\{T_i\le\alpha\}},
                   \mathbf1_{\{T_i\le\alpha\}}\sigma_i)_{i\in P}.
 \tag{IHR32}
\]
If \(q_i=0\), set \(T_i=\infty\). The record includes every failure flag. Its exact marginal reveal probability, survival and **unrevealed-site hazard** are
\[
 \pi_i(\alpha)=\frac{\alpha q_i}{1+\alpha q_i},\qquad
 \mathbb P(T_i>\alpha)=\frac1{1+\alpha q_i},\qquad
 \lambda_i^{\rm haz}(\alpha)=\frac{q_i}{1+\alpha q_i}.
 \tag{IHR32a}
\]
The hazard is not \(\pi_i'(\alpha)\), which has a second denominator.

For every finite strength \(A\ge0\), \(E|B_A|=\sum_i\pi_i(A)\le AQ\). Thus there are almost surely finitely many reveals on each bounded strength interval; their times are distinct almost surely. If every \(q_i>0\), every individual \(T_i\) is finite almost surely, and countability makes every plane spin eventually revealed. There need not be a common finite time at which the whole plane has been revealed.

Let \(\mathcal G_\alpha\) be the complete reveal-history filtration through strength \(\alpha\), containing revealed times, all current flags and their observed spin values. Given the finite current mask and values, clock history provides no additional spin information: it was generated independently of the prior spins. Disintegration over the countable family of finite masks consequently gives
\[
 M_\alpha=E[\Psi_P\mid\mathcal G_\alpha]
         =E_\mu[\Psi_P\mid\sigma_{B_\alpha}].
 \tag{IHR33}
\]
The right side means the fixed-mask conditional predictor evaluated at the realized mask, not omission of that mask. A hard comparison adjoins the same independent clocks or flags to \(\sigma_P\); the hard predictor is unchanged. The flags themselves are not functions of \(\sigma_P\).

Assume first \(q_i>0\) for every \(i\in P\). The terminal reveal-history sigma-field contains all plane spins. Since \(\Psi_P\in L^2(\mu;\mathscr H)\) and is plane-measurable, Hilbert martingale convergence, with independent clocks adjoined, gives
\[
 \begin{aligned}
 \mathcal H_q(\alpha)
 &:=E H_{B_\alpha}
   =E\|\Psi_P-M_\alpha\|^2
   =\Delta_Z(\alpha)+\mathcal L_Z(\alpha)\longrightarrow0,\\
 \Delta_Z(\alpha)
 &:=E|m_P-m_{B_\alpha}|^2
   =P_{\sigma_P}(Z)-P_{\mathsf E_\alpha}(Z),\\
 \mathcal L_Z(\alpha)
 &:=\sum_{C\cap P=\varnothing}W_Z(C)
              E|r_C^P-r_C^{B_\alpha}|^2 .
 \end{aligned}
 \tag{IHR34}
\]
Here \(P_\mathcal A(F)=E[E(F\mid\mathcal A)^2]\) is the uncentered energy; constants cancel in a difference. With some \(q_i=0\), the equality \(\mathcal H_q=\Delta_Z+\mathcal L_Z\) and the displayed definitions still hold, but the terminal projection is onto the positive-precision support. A full-plane residual can then remain; the displayed zero limit is asserted only when every plane precision is positive.

We now justify the countable compensator under the actual law. For finite \(B\subset P\), \(i\in P\setminus B\), let \(v_i(B)=\operatorname{Var}_\mu(\sigma_i\mid\sigma_B)\). The full single-site conditional mean has absolute value at most \(\tanh(6\beta_c)\). Conditional averaging over unobserved spins preserves this bound, so
\[
 v_i(B)\ge \nu:=\operatorname{sech}^2(6\beta_c)>0.
 \tag{IHR35}
\]
Binary regression for the first Hilbert coordinate, and the projection identity for the remaining coordinates, give
\[
 \begin{aligned}
 g_i^Z(B)&=\frac{\operatorname{Cov}_\mu(Z,\sigma_i\mid\sigma_B)^2}
                   {v_i(B)},\\
 g_i^L(B)&=\sum_{C\cap P=\varnothing}W_Z(C)
       E[(r_C^{B\cup\{i\}}-r_C^B)^2\mid\sigma_B],\\
 g_i(B)&=g_i^Z(B)+g_i^L(B)
       =H_B-E[H_{B\cup\{i\}}\mid\sigma_B],\\
 0&\le g_i(B)\le H_B\le\operatorname{Var}(Z\mid\sigma_B)
                                      \le\|Z\|_\infty^2 .
 \end{aligned}
 \tag{IHR36}
\]
In the conditional expectation after a new pin, its value has the original conditional spin distribution. Since \(\sigma_i\) is plane-measurable, the covariance with \(m_P\) equals that with \(Z\). The likelihood increments are actual second moments, not an independently sampled comparison ratio. IHR36 is an expected decrement; a realized pin can increase \(H_B\).

Between reveal times the spin posterior is unchanged, because only independent failure information is added. The total conditional jump intensity is at most \(Q\), and \(H_B\) lies in \([0,\|Z\|_\infty^2]\). Thus bounded jump differences and finite expected jump count make the marked-jump compensator integrable on every finite interval. Summing the predictable conditional expected increments gives, for \(0\le a\le b<\infty\),
\[
 \boxed{\ 
 \mathcal H_q(a)-\mathcal H_q(b)
   =\int_a^b E\!\left[
      \sum_{i\notin B_s}\frac{q_i}{1+s q_i}\,g_i(B_s)
                \right]ds .
 \ }
 \tag{IHR37}
\]
One uses \(B_{s-}\) for the predictable version; replacing it by \(B_s\) changes no \(ds\) integral. The same boundedness applies separately to the two coordinate groups. This proves the integral identity directly; it does not differentiate an infinite component sum or exchange a scale limit with a generator.

When all \(q_i>0\), IHR34 makes both terminal residuals zero. Monotone convergence of the integrals of the nonnegative gains therefore yields
\[
 \begin{aligned}
 \Delta_Z(\alpha)
  &=\int_\alpha^\infty E\!\left[
         \sum_{i\notin B_s}\frac{q_i}{1+s q_i}\,g_i^Z(B_s)
                            \right]ds,\\
 \mathcal L_Z(\alpha)
  &=\int_\alpha^\infty E\!\left[
         \sum_{i\notin B_s}\frac{q_i}{1+s q_i}\,g_i^L(B_s)
                            \right]ds .
 \end{aligned}
 \tag{IHR38}
\]
At zero strength their values are respectively
\(\operatorname{Cov}_\mu(Z,\theta Z)\) and the nonnegative likelihood sum in IHR31a. The second gain is part of the Hilbert budget; it is not part of the target's prediction gain and cannot be folded into that gain without an additional inequality.

## 8. Summable targets, real envelopes and the fixed-scale Gaussian consequence

For \(b_x\ge0\) with \(\sum_{x\in D}b_x<\infty\), positive finite truncations \(Z_k\) converge uniformly in spin configurations to the bounded \(Z\). Conditional first and second moments therefore converge uniformly. For each finite \(C\), \(W_{Z_k}(C)\uparrow W_Z(C)\); monotone convergence of nonnegative sums passes the complete identities IHR14, IHR17 and IHR30 to \(Z\). Repeating the norm, projection and clock arguments proves IHR31–38 for this fixed summable target. No estimate uniform over a family of target coefficients is introduced by this cutoff removal.

Let a real \(D\)-measurable observable \(F\) obey the positive-envelope condition that \(Z+F\) and \(Z-F\) are increasing on configurations. This implies boundedness and uniform cylinder approximation: replace every spin outside finite \(K\subset D\) by \(-1\); the change of \(F\) is at most \(2\sum_{x\notin K}b_x\). For cylinder targets, conditional FKG in the actual state given \(\sigma_B\), followed by reflection IHR23, gives
\[
 \begin{aligned}
 0&\le
 \operatorname{Cov}(Z+F,\theta Z-\theta F\mid\sigma_B)
 +\operatorname{Cov}(Z-F,\theta Z+\theta F\mid\sigma_B)\\
 &=2\{\operatorname{Cov}(Z,\theta Z\mid\sigma_B)
          -\operatorname{Cov}(F,\theta F\mid\sigma_B)\}.
 \end{aligned}
\]
The uniform approximation passes this to the stated \(F,Z\). Averaging the actual independent masks and using the conditional product identity gives
\[
 0\le P_{\sigma_P}(F)-P_{\mathsf E_\alpha}(F)
       \le \Delta_Z(\alpha)\le\mathcal H_q(\alpha).
 \tag{IHR39}
\]
This retains the increasing-envelope hypothesis; entrywise current coefficients do not justify an arbitrary signed source substitution.

For completeness the same fixed-\(q\) terminal consequence holds for the **complete original Gaussian plane record**
\(\mathsf G_\alpha=(\sqrt{\alpha q_i}\sigma_i+N_i)_{i\in P}\),
with independent standard Gaussian noises. The finite-energy channel comparison used in PD/CS applies to this exact record. Its short local proof clarifies the scope. In a finite channel hybrid, condition on all other channels and omit the channel at \(i\). For \(X=\sigma_i\), let \(m=E[X\mid\mathcal A]\), \(v=1-m^2\). Because the other channels depend on other spins and independent noises, the same single-site bound gives \(v\ge\nu\). Write the actual conditional regression of \(F\) on this binary \(X\) as \(c+aX\), retaining its random coefficient \(a\).

At precision \(s\), the Gaussian prediction increment is
\(a^2\operatorname{Var}(E[X\mid\sqrt{s}X+N,\mathcal A]\mid\mathcal A)\).
Projection onto the linear trial statistic gives the lower bound
\[
 a^2\frac{s v^2}{1+s v}
       \ge a^2 v\,\frac{\nu s}{1+\nu s}.
\]
The last expression is exactly the conditional increment for an independent rational erasure with success probability \(\nu s/(1+\nu s)\). Applying this in each common hybrid background and telescoping proves the finite-record energy comparison. Increasing finite observation windows gives the countable-record comparison by \(L^2\) martingale convergence; no \(\ell^2\) assertion about the noise vector is needed. Adjoining the hard plane and independent noises gives the genuine hard-record nesting. Consequently
\[
 0\le P_{\sigma_P}(F)-P_{\mathsf G_\alpha}(F)
      \le P_{\sigma_P}(F)-P_{\mathsf E_{\nu\alpha}}(F)
      \le\mathcal H_q(\nu\alpha)\longrightarrow0
 \tag{IHR40}
\]
for a fixed profile positive on the entire plane. No small-site-precision assumption is required for this lower comparison. Zero-precision plane sites retain their unobserved remainder.

## 9. Exact original calibration and the remaining order of limits

For each fixed real \(R>0\), take the actual full Gaussian weight \(w_R(x)=\exp(-|x|^2/(2R^2))\) and the original plane normalizer
\[
 \lambda_R^{\rm pl,G}
 =\left\|
       \big(\sqrt{w_R(i)}\,G(i,j)\sqrt{w_R(j)}\big)_{i,j\in P}
   \right\|_{\ell^2(P)\to\ell^2(P)},\qquad
 q_{R,i}=\frac{w_R(i)}{\lambda_R^{\rm pl,G}} .
 \tag{IHR41}
\]
This is a positive trace-class operator: the map \(e_i\mapsto\sqrt{w_R(i)}\sigma_i\) into \(L^2(\mu)\) is Hilbert–Schmidt with squared norm \(\sum_{i\in P}w_R(i)<\infty\). Its diagonal at the origin is one, so its norm is positive. Thus this **exact** \(q_R\) is positive and summable at every fixed \(R\). It is not replaced by a bulk normalizer, a compact patch, or a different law. The same-SQ comparisons recorded in PD16–18 are compatible with this definition, but no SQ power estimate is needed to prove the fixed-\(R\) results here.

For any original summable positive target \(Z_R\) and its stated real envelope, the theorem first removes the outer box and source/observation cutoffs with \(R\) fixed. It then proves IHR34, IHR38 and IHR40 as strength tends to infinity at that **one** \(R\). The following ingredients remain without a uniform scale estimate: the source-dependent paths and \(G_A^{-1}\) in IHR9–12; the full-box component tail IHR15; the supports and constants \(K_C,M_C,d_N(K_C)\) in IHR25; and the fixed-target, fixed-profile bounds \(\|Z_R\|_\infty\) and \(Q_R\) in IHR37.

The original required order is different. On the declared SQ list or an already fixed sublist, including a hypothetical \(\delta_R\to0\) branch, the desired recovery includes
\[
 \lim_{M\to\infty}\limsup_{\substack{R\to\infty\\R\in\mathcal R}}
    \big[P_{\sigma_P}(F_R)-P_{\mathsf E_{R,M}}(F_R)\big]=0,
 \quad\text{and the corresponding complete Gaussian gap.}
 \tag{IHR42?}
\]
It has **not** been proved here. In particular IHR38 is an exact fixed-\(R\) integral expression, not uniform control of its tail. The additional estimate
\(\lim_{M\to\infty}\limsup_R\mathcal H_{q_R}(M)=0\)
would be sufficient by IHR39–40, but no coercive scale estimate on the target gain, or absorption of the likelihood budget, has been supplied. Taking strength first cannot be exchanged with this \(R\)-first limit.

The theorem does not establish Gaussian domain Markov structure for a limiting field, an original native-current gate, a Binder lower floor, uniqueness of the scaling limit, a fixed pure-power field normalization, or the original non-Gaussian conformal limit.

## 10. Attribution, exact sources and review boundary

This reconstruction uses the following actual texts. Their exact bytes, versions, reading ranges and retrieval results are bound in the new source ledger and freeze. Complete reading means the named text itself was read, not inference from a PASS label.

| Input | Actual scope used here |
| --- | --- |
| [Recovered old IH independent review](https://github.com/TheorySwampland/ising-model/blob/abf09d168d5298ae104856db224b277600235935/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/recovery-2026-10-08/IH-review.md), its ledger and freeze | All 190, 347 and 351 LF freshly read and byte checked; original IH proof structure and historical scope. These are sources for a new text, not new independent certification. |
| [HP](https://github.com/TheorySwampland/ising-model/blob/d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md) | All 474 LF; normalized finite coefficients, repeated labels, signed-field identity and original infinite-component caution. |
| [Reflected-current screen](https://github.com/TheorySwampland/ising-model/blob/d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf/research/critical-3d-ising-conformal-limit/work/reflected-current-screen.md) | All 375 LF; its finite Eq. (8) and full Walsh/GKS proof supply IHR27–29. |
| [Published D](https://github.com/TheorySwampland/ising-model/blob/abf09d168d5298ae104856db224b277600235935/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/conditioned-hit-hilbert-and-disagreement.md) and [complete published review](https://github.com/TheorySwampland/ising-model/blob/abf09d168d5298ae104856db224b277600235935/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-conditioned-hit-hilbert-and-disagreement.md) | All 276 and 264 LF; finite positive disagreement/current algebra, common likelihood martingale, both Hilbert gains and correct clock hazard. Actual published bodies were obtained; they are not called recovery of old raw author/review blobs. |
| [Published PD](https://github.com/TheorySwampland/ising-model/blob/532f6e92a9197a357f37c54af9f87d57356d16a7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/reflection-plane-erasure-deletion-bound.md) and [complete published review](https://github.com/TheorySwampland/ising-model/blob/532f6e92a9197a357f37c54af9f87d57356d16a7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-reflection-plane-erasure-deletion-bound.md) | All 236 and 287 LF; uniform arbitrary-plane-pattern half-space kernels, actual DLR product, full-record channel comparison and exact normalizer. These exact published bytes had been fetched for the preceding DV intake and were reread here. |
| [ADS v3](https://arxiv.org/html/1311.1937v3) | Fresh official HTML reading of setup and nearest-neighbor critical-continuity application, and the complete §§2.2, 2.3, 3.1 including all renderer LF 352–559. Critical continuity and the stated current theorems remain established inputs. Not a complete-paper or Appendix A audit. |
| [DSS v3](https://arxiv.org/html/2107.09243v3) | Fresh official finite setup, Theorem 1.1, its full induction and Lemma 2.1 proof, and both Corollary 1.3 proofs, through renderer LF 286. Only finite arbitrary-signed-background comparison is needed in IHR22. No high-temperature exponential mixing or signed-field-ray monotonicity is adopted. |

The ADS primary initially treats the mixed free/plus pair; IHR6–8 explicitly specialize it to the critical free/free pair. D's prior HJK attribution is retained as attribution through D; no new direct HJK theorem is needed, and no new HJK primary audit is claimed. The DSS renderer's template date is not used as a version date; the pinned version is v3, 2022-03-28. Primary capture hashes identify exact tool-returned records, not whole original HTML or PDF files.

The old IH author's finite-source transfer, tail and Hilbert architecture are acknowledged through the recovered full independent review. The present author has freshly rederived every displayed step and supplied this newly written body. Earlier independent-review roles, subsequent author-side checks and the new independent review must remain distinct. No historical priority claim, all-unit novelty claim, or upgrade of an open recovery estimate follows from reconstruction.

All pre-existing author files, peer files and frozen objects are unchanged. This new manuscript, source ledger, primary capture/scope and new freeze are written as separate exact UTF-8 objects and read back from their new Git blobs. No numerical experiment or finite graph search is used as proof of an infinite event. Repository adoption and a complete independent nonauthor review of this new version remain separate steps.

[ADS]: https://arxiv.org/html/1311.1937v3
