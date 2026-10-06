# Original-total fibers and a capped interaction for the actual selected-surplus law

Date: 2026-10-06 UTC. Unit 3.3.2, interaction branch, batch 15. All new work is in scratch; repository inputs are read-only and fixed at checkpoint 6a427f00b537682e2eef2cadf3c0a1dd7f38467f.

## 1. Outcome and model scope

This note proves three normalization-preserving statements.

First, the partition-ratio correction to the independent marked-component contact probability is exactly a **capped logarithmic interaction**, integrated against the original two-component submeasure. Its second moment need not be bounded. On each actual nearest-neighbor cubic box, its logarithm is bounded by a squared two-point interaction summed over the two complete components.

Second, the complete integer total of the actual surplus-selected two-current law has an explicit finite-graph density. Given that total, its color split is a uniform even coloring of the labeled strands. Surplus selection, the selected index, and all source occurrences do not change this conditional kernel. A local color observable can therefore be averaged exactly while preserving an arbitrary test of the original exterior total. For a one-edge sourced-current parity score, this averaging reduces the observable to whether that edge is a bridge in the original total support, with a precise detour error for localization.

Third, a common-submeasure comparison with the **same actual exterior marginal** controls the bounded joint expectation. Complete source-order and cloud truncations have logarithmically integrable tails after multiplication by the native surplus coefficient. The formulas leave a concrete critical estimate open: control of the original-total joint law or the biased detour probability at growing scales. They do not produce that decay.

The critical application is the prescribed infinite-volume free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\), with the exact Gaussian source variance. Finite identities are first proved on finite free boxes. No temperature change, alternate infinite Gibbs law, or independent recoloring of the exterior is introduced. The original fixed-power, full all-mesh, non-Gaussian conformal-field proposition remains open.

## 2. Exact capped interaction under the component submeasure

Use the peer partition-ratio notation, independently audited in the companion file batch15-interaction-audit.md. On a finite graph \(\Omega\), let \(Z_0(U)\) be the vacuum-current partition function in the induced vertex set \(U\), and write
\[
\mathcal W(U)=Z_0(U)^2.
\]
For a nonnegative source \(w\), put \(V=\langle(w\cdot\sigma)^2\rangle\). Let \(Q\) be the law of the marked component of a pair of currents with sources \(ab\) and \(0\), after averaging the ordered pair \(a,b\) with weight \(w_aw_bG_{ab}/V\). If \(B(S)\) is its raw connected component weight, the exact finite decomposition gives
\[
Q(S)=\frac{B(S)\mathcal W(\Omega\setminus S)}
{\mathcal W(\Omega)V}.
\]
For disjoint nonempty \(S,T\), define
\[
\mathfrak R(S,T)=
\frac{\mathcal W(\Omega)\mathcal W(\Omega\setminus(S\cup T))}
{\mathcal W(\Omega\setminus S)\mathcal W(\Omega\setminus T)}
\ge1,
\qquad L(S,T)=\log\mathfrak R(S,T).
\]
The finite GKS proof of the inequality, the connected decomposition, and every normalization were reconstructed in the companion audit. Define the positive submeasure
\[
d\nu(S,T)=1_{\{S\cap T=\varnothing\}}\,
\mathfrak R(S,T)\,dQ(S)dQ(T).
\]
Its mass is \(1-\delta\), where
\[
\delta=\frac{3V^2-\langle(w\cdot\sigma)^4\rangle}{2V^2}.
\]
Let \(\Theta=Q^{\otimes2}(S\cap T\ne\varnothing)\). Then the audited exact identity is
\[
\Theta-\delta
=\int(1-e^{-L})\,d\nu.
\tag{TF1}
\]
Here \(\nu\) is not normalized to probability.

Layer-cake integration and the elementary scalar inequality
\((1-e^{-1})\min(x,1)\le1-e^{-x}\le\min(x,1)\), \(x\ge0\), give
\[
\boxed{\quad
\Theta-\delta
=\int_0^\infty e^{-t}\nu(L>t)\,dt,\qquad
(1-e^{-1})\int\min(L,1)d\nu
\le\Theta-\delta\le\int\min(L,1)d\nu .
\quad}
\tag{TF2}
\]
For any \(\tau>0\), splitting at \(\tau\) gives the useful tail form
\[
\Theta\le\delta+(1-e^{-\tau})(1-\delta)
+e^{-\tau}\nu(L>\tau).
\tag{TF3}
\]
Along any family, \(\Theta-\delta\to0\) if and only if
\(\nu(L>\tau)\to0\) for every fixed \(\tau>0\). One direction follows by bounding each tail with TF1; the other follows from TF3 and then letting \(\tau\downarrow0\).

The second-moment quantity in the peer proof is
\[
H_2=\int e^L\,d\nu.
\]
Thus neither TF1 nor TF2 assumes a bound on \(H_2\). The peer connected clique-chain family has \(\delta,\Theta\to0\) and \(H_2\to\infty\); TF2 is fully compatible with it. An estimate on \(\int L\,d\nu\) would suffice, but is stronger than the capped integral and is not required. This identifies the exact truncated quantity, not an \(L^2\) surrogate.

## 3. A genuine cubic-lattice upper bound for the interaction

Let \(\Omega\) now be any finite free nearest-neighbor box in \(\mathbb Z^3\), at a fixed \(\beta>0\). Write \(G_\Omega(x,y)\) for its zero-field two-point function and \(t=\tanh\beta\). For disjoint \(S,T\), the following bound holds with a constant depending only on \(\beta\):
\[
\boxed{\qquad
0\le L(S,T)
\le C_\beta
\sum_{x\in S}\sum_{y\in T}G_\Omega(x,y)^2,
\qquad
C_\beta=\frac{2\beta+144\beta^2}{t^2}.
\qquad}
\tag{TF4}
\]
In particular it holds at the actual critical \(\beta_c\), with no degree parameter growing with the box.

Here is the complete proof. Put \(C=\Omega\setminus(S\cup T)\). Divide the edges outside the induced graph on \(C\) into: \(E_S\), edges incident to \(S\) and not to \(T\); \(E_T\), edges incident to \(T\) and not to \(S\); and \(E_{ST}\), edges joining \(S\) to \(T\). On the same vertex set \(\Omega\), set
\[
X=\beta\sum_{e\in E_S}\sigma_e,\qquad
Y=\beta\sum_{e\in E_T}\sigma_e,\qquad
Z=\beta\sum_{e\in E_{ST}}\sigma_e ,
\]
where \(\sigma_{\{a,b\}}=\sigma_a\sigma_b\). Let
\[
F(s,r)=
\log\!\left[2^{-|\Omega|}
\sum_\sigma
\exp\{H_C(\sigma)+sX+rY+srZ\}\right],
\quad 0\le s,r\le1.
\]
Isolated vertices contribute one in this current-partition convention. Therefore its four corner values give
\[
L=2[F(1,1)+F(0,0)-F(1,0)-F(0,1)].
\]
Differentiation of this finite sum gives exactly
\[
L=
2\int_0^1\!\!\int_0^1
\left\{\langle Z\rangle_{s,r}
+\operatorname{Cov}_{s,r}(X+rZ,Y+sZ)\right\}\,ds\,dr.
\tag{TF5}
\]
GKS makes both terms nonnegative. The zero-field four-point inequality, including coincident labels, gives
\[
0\le\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)
\le G(a,c)G(b,d)+G(a,d)G(b,c).
\tag{TF6}
\]
It follows directly by writing the covariance as the truncated four-point function plus the two cross pairings and using its nonpositivity. These are the standard current/GKS inputs specified in §10.

Every interpolated two-point function is at most the full \(G_\Omega\). Assign each edge in \(X+rZ\) to one of its endpoints \(x\in S\), and each edge in \(Y+sZ\) to an endpoint \(y\in T\). Each vertex owns at most six edges. If the two owned edges are \(\{x,a\}\) and \(\{y,b\}\), GKS and the nearest-neighbor lower bound \(G_\Omega(x,a),G_\Omega(y,b)\ge t\) imply
\[
G_\Omega(a,b)\le t^{-2}G_\Omega(x,y),\quad
G_\Omega(x,b)\le t^{-1}G_\Omega(x,y),\quad
G_\Omega(a,y)\le t^{-1}G_\Omega(x,y).
\]
For example, \(G_\Omega(x,y)\ge
G_\Omega(x,a)G_\Omega(a,b)G_\Omega(b,y)\), by two applications of GKS. Consequently TF6 for these edges is at most
\(2t^{-2}G_\Omega(x,y)^2\). Their coefficients are bounded by \(\beta^2\), including edges in \(E_{ST}\). Hence
\[
\operatorname{Cov}_{s,r}(X+rZ,Y+sZ)
\le72\beta^2t^{-2}\sum_{x\in S,y\in T}G_\Omega(x,y)^2.
\]
Also
\[
\langle Z\rangle_{s,r}\le\beta|E_{ST}|
\le\beta t^{-2}\sum_{x\in S,y\in T}G_\Omega(x,y)^2.
\]
Insert both inequalities in TF5. The factor two in TF5 gives TF4.

Combining TF2 and TF4 yields the cubic-box estimate
\[
\Theta-\delta\le
\int\min\!\left\{1,\,
C_{\beta_c}\sum_{x\in S,y\in T}G_\Omega(x,y)^2\right\}d\nu(S,T).
\tag{TF7}
\]
This is a concrete geometric sufficient criterion. It is not known here to vanish or be logarithmically integrable. It sums over **all vertices of the current components**, not merely their source labels. The native source-label Coulomb estimates therefore do not bound this expression automatically. Finite degree removes the growing-degree obstruction from the constant; it does not control the random component sizes or their long-range overlap.

## 4. The actual selected-surplus law and its exact total density

Work on a finite connected graph with positive edge couplings \(K_e\). Set
\[
w_K(n)=\prod_e\frac{K_e^{n_e}}{n_e!},\qquad
Z_A=\sum_{\partial n=A}w_K(n),\qquad
g_A=Z_A/Z_0 .
\]
Let \(f\ge0\), \(f\ne0\), and \(z>0\). Define
\[
Y_f=\sum_xf_x\sigma_x,\quad
v_f=\langle Y_f^2\rangle,\quad
M_f(z)=\langle e^{zY_f}\rangle,\quad
D_f=z^2v_f-zM'_f/M_f,\quad W_f=M_fD_f.
\tag{TF8}
\]
Take an even ordered occurrence list \(P=(p_1,\ldots,p_m)\), retain every index, and put \(A(P)=\triangle_i\{p_i\}\). Sample currents with boundaries \(0,A(P)\). Let \(\mathsf T=n_0+n_1\), and let \(c_I(\mathsf T)\) count every occurrence of \(P\) in the total component of \(p_I\). Every such count is even. The actual selected-surplus probability has raw weight
\[
d\mathscr R_{f,z}(P,I,n_0,n_1)
=\frac{z^m\prod_jf_{p_j}}{m!\,W_f Z_0^2}\,
w_K(n_0)w_K(n_1)\,[c_I(\mathsf T)-2]
\tag{TF9}
\]
on \(\partial n_0=0,\partial n_1=A(P)\), with counting measure over \(1\le I\le m\).

For clarity, its normalization can be proved without an assumption on \(D_f\). Ordered-pair switching gives
\[
g_{A(P)}P_{0,A(P)}(p_i\leftrightarrow p_j)
=G_{p_ip_j}g_{A(P)\triangle\{p_i\}\triangle\{p_j\}}
\quad(i\ne j).
\]
This also holds when the two positions coincide: the connection is then automatic and the two source toggles cancel. Since
\[
\sum_I(c_I-2)=
\sum_{i\ne j}1_{\{p_i\leftrightarrow p_j\}}-m,
\]
the complete Taylor sum has raw mass
\[
z^2v_fM_f-zM'_f=W_f.
\]
All its terms are nonnegative, and the \(m=4\) list with four copies of any site of positive source gives strictly positive mass. Thus \(W_f,D_f>0\). This reconstructs the native normalization rather than replacing the selected index by an independent mark.

For a fixed integer total \(\mathsf T\), let \(M_{\mathsf T}=\sum_e\mathsf T_e\), let \(v=|\Omega|\), and let \(k(\mathsf T)\) count components of its positive support, including isolated vertices. Replace an edge with \(\mathsf T_e\) distinguishable parallel strands. Its even-subgraph space over \(\mathbb F_2\) has dimension \(M_{\mathsf T}-v+k(\mathsf T)\). This rank formula follows from the vertex-edge incidence matrix, whose rank is \(v-k(\mathsf T)\).

For a vacuum color \(h=n_0\le\mathsf T\), the number of strand colorings producing its counts is \(\prod_e\binom{\mathsf T_e}{h_e}\). Therefore
\[
\sum_{\substack{0\le h\le\mathsf T\\\partial h=0}}
\prod_e\binom{\mathsf T_e}{h_e}
=2^{M_{\mathsf T}-v+k(\mathsf T)}.
\]
Using \(w_K(h)w_K(\mathsf T-h)=
w_K(\mathsf T)\prod_e\binom{\mathsf T_e}{h_e}\), TF9 gives the exact total density
\[
\boxed{
\mathscr R^{\rm tot}_{f,z}(P,I,\mathsf T)=
\frac{z^m\prod_jf_{p_j}}{m!\,W_f Z_0^2}\,
[c_I(\mathsf T)-2]\,
w_{2K}(\mathsf T)\,2^{k(\mathsf T)-v}
\,1_{\{\partial\mathsf T=A(P)\}} .
}
\tag{TF10}
\]
The notation \(w_{2K}\) is only the algebraic factor \(2^{M_{\mathsf T}}w_K\) in this counting identity. The factor \(2^{k-v}\), the source constraint, and the original normalizer remain present. TF10 is not a replacement of the model by an Ising law at twice its coupling.

Conditional on \(P,I,\mathsf T\) of positive selected mass, the color kernel is
\[
\boxed{
\Pr(n_0=h\mid P,I,\mathsf T)
=
2^{-M_{\mathsf T}+v-k(\mathsf T)}
\prod_e\binom{\mathsf T_e}{h_e}\,
1_{\{0\le h\le\mathsf T,\ \partial h=0\}} .
}
\tag{TF11}
\]
In particular it does not depend further on the selected index, the order or multiplicity of the list, the source coefficients, or the surplus factor. Those quantities change the law of the total, not the conditional color kernel.

## 5. Exact local boundary fibers, including general color sources

It is useful to state the slightly more general counting fact. Suppose the first color has a fixed even source set \(A\), the second has \(B\), and the total satisfies \(\partial\mathsf T=A\triangle B\). A split is feasible exactly when each component of \(\mathsf T\) contains an even number of vertices of \(A\). In that case its labeled first-color solutions form an affine translate of the same cycle space and have the same cardinality as in TF11.

Let \(E_{\rm in}\) be a finite set of edges and fix first-color counts \(h\) on it. Write
\[
M_{\rm in}=\sum_{e\in E_{\rm in}}\mathsf T_e,\qquad
k_{\rm out}=k(\mathsf T|_{E_{\rm in}^c}),
\]
where the outside support graph retains every vertex. Completing the first color on the outside requires boundary \(A\triangle\partial h\). This is feasible if and only if every outside support component \(C\) satisfies
\[
|C\cap(A\triangle\partial h)|\equiv0\pmod2.
\]
When feasible, the number of exterior labeled completions is
\(2^{M_{\mathsf T}-M_{\rm in}-v+k_{\rm out}}\), independently of \(h\). Division by the full number of feasible colorings proves
\[
\boxed{
K^A_{\mathsf T,E_{\rm in}}(h)=
2^{k_{\rm out}-k(\mathsf T)-M_{\rm in}}
\prod_{e\in E_{\rm in}}\binom{\mathsf T_e}{h_e}
\,1_{\{\forall C,\ |C\cap(A\triangle\partial h)|\ {\rm even}\}} .
}
\tag{TF12}
\]
Only \(0\le h_e\le\mathsf T_e\) are included. This is a probability kernel.

For \(A=0\), the exterior influence on this local coloring kernel is exactly the connectivity partition induced by the outside total support on the endpoints of \(E_{\rm in}\). The difference \(k_{\rm out}-k(\mathsf T)\) is the number of component mergers caused by reinserting the positive inner edges and is determined by this same partition. Exterior multiplicities beyond positivity do not affect this kernel. For general \(A\), the outside components' \(A\)-parities must also be retained.

This is a statement about conditional averaging given the total. It does not say that the separator's discarded color information determines a physical contact event sample by sample. The peer separator counterexample contains two colorings with identical total and different augmented contact; both can simply occur in the same nontrivial conditional kernel.

Let \(F\) be a bounded function of the two colors on \(E_{\rm in}\), and define
\[
\overline F(\mathsf T)=
\sum_hK^0_{\mathsf T,E_{\rm in}}(h)
F(h,\mathsf T|_{E_{\rm in}}-h).
\]
Under the actual selected law, for every bounded measurable \(J(P,I,\mathsf T)\),
\[
\boxed{
E_{\mathscr R}[FJ]=E_{\mathscr R^{\rm tot}}[\overline F\,J],
\qquad
\operatorname{Cov}_{\mathscr R}(F,J)
=\operatorname{Cov}_{\mathscr R^{\rm tot}}(\overline F,J).
}
\tag{TF13}
\]
The window and local test may depend on the retained mark \(p_I\); condition on that record first. In particular \(J\) may read the complete original total outside a larger window and every original source occurrence. No independent exterior replacement appears.

For the pair Palm law in the companion radial manuscript, the first-color source is \(\{u\}\triangle\{v\}\), so TF12 uses that \(A\), not \(A=0\). On a fixed original list and selected index, summing feasible pair partners \(J\ne I\) gives
\(\sum_{J\ne I}1_{\{p_I\leftrightarrow p_J\}}=c_I-1\).
Together with the identical strand count and the coefficient \(z^m/(m!M_f)\), this provides a direct counting check of the occurrence switching in RP6 and RP13a. It also explains why those identities preserve the total but cannot identify arbitrary color tests.

## 6. A one-edge score becomes a bridge observable

For the actual cubic model, put \(t=\tanh\beta\), and let the local sourced-current parity score on an edge \(e\) be
\[
q_e(n_1)=
\begin{cases}
t,&n_1(e)\ {\rm even},\\
t^{-1},&n_1(e)\ {\rm odd}.
\end{cases}
\]
This section makes no assertion about a chosen IIC centering constant; any such centering would be an additional input.

Conditional on \(\mathsf T\), the parity of the vacuum color is uniform on the cycle space of the **simple positive support graph**. Indeed, for each positive physical edge with count \(n\), the sum of \(\binom nk\) over either parity is \(2^{n-1}\). Thus all feasible physical-edge parity vectors have equal weight. A coordinate of this cycle space is identically zero precisely when the edge is a bridge; otherwise it is a nonzero linear functional and is fair.

Consequently the exact conditional mean of \(q_e\) is
\[
\psi_e(\mathsf T)=
\begin{cases}
t,&\mathsf T_e=0,\\
t^{\,1-2(\mathsf T_e\bmod2)},&
e\text{ is a bridge of the positive support},\\
(t+t^{-1})/2,&e\text{ is not a bridge}.
\end{cases}
\tag{TF14}
\]
Bridges here are physical edges of the simple support, not individual parallel strands. Formula TF13 gives
\[
E_{\mathscr R}[(q_e-c)J]
=E_{\mathscr R^{\rm tot}}[(\psi_e-c)J]
\tag{TF15}
\]
for every constant \(c\) and every bounded original-total test \(J\).

Let a finite window \(U_R\) contain \(e\), and compute \(\psi_{e,R}\) by the same rule from the restricted total support in that window, keeping the original \(\mathsf T_e\). Define the detour event
\[
\mathsf B_{e,R}=
\{\mathsf T_e>0,\ \text{the endpoints of }e
\text{ are connected in the full support without }e,
\text{ but not in the restricted support without }e\}.
\]
An edge nonbridging in the window is also nonbridging in the full support. The only discrepancy is therefore \(\mathsf B_{e,R}\), and pointwise
\[
|\psi_e-\psi_{e,R}|
=\frac{t^{-1}-t}{2}\,1_{\mathsf B_{e,R}}.
\tag{TF16}
\]
For \(|J|\le b\), this yields
\[
\left|
E_{\mathscr R}[(q_e-c)J]
-E_{\mathscr R^{\rm tot}}[(\psi_{e,R}-c)J]
\right|
\le\frac{b(t^{-1}-t)}2\,
\mathscr R^{\rm tot}(\mathsf B_{e,R}),
\tag{TF17}
\]
and, with each covariance centered under its actual law,
\[
\left|
\operatorname{Cov}_{\mathscr R}(q_e,J)
-\operatorname{Cov}_{\mathscr R^{\rm tot}}(\psi_{e,R},J)
\right|
\le b(t^{-1}-t)\,
\mathscr R^{\rm tot}(\mathsf B_{e,R}).
\tag{TF18}
\]
The factor two difference comes from centering \(J\).

Multiplying TF17 or TF18 by \(D_f\) preserves the native coefficient and changes the raw denominator \(W_f\) to \(M_f\). No inverse Binder factor is introduced. The remaining terms are the actual biased detour probability and a covariance between a local function of the original total and its exterior record.

For each fixed probability law and fixed edge, \(\mathsf B_{e,R}\downarrow\varnothing\) as the windows exhaust the lattice: an existing alternative connection always has a finite path. This elementary fact supplies no uniform rate when the source scale \(N\), the selected edge, and the selected law change with \(R\). In particular it gives no logarithmically integrable estimate along \(R=R_N\). No one-endedness assertion in three dimensions has been used.

## 7. Complete source and cloud truncation before any comparison

The exact normalization also gives simple positive tail bounds. Since
\[
0\le\sum_I(c_I-2)\le m(m-2)
\quad\text{at even order }m,
\]
and \(\langle Y_f^{2n}\rangle\le(2n-1)!!\,v_f^n\), summing the complete series gives
\[
0<W_f(z)\le
\sum_{n\ge0}\frac{z^{2n}}{(2n)!}
(2n)(2n-2)(2n-1)!!\,v_f^n
=z^4v_f^2e^{z^2v_f/2}.
\tag{TF19}
\]
The zero and two-label terms vanish. In the displayed sum their products are interpreted as zero.

Now use the final exact Gaussian source
\[
f_N(x)=V_N^{-1/2}e^{-|x|^2/(2N^2)},\qquad
v_{f_N}=1,\qquad
Q_N(P)=\sum_{j=1}^m|p_j|^2/N^2.
\]
The fixed-factor variance and density bounds needed below have a direct proof. Let \(G\) be the stationary covariance of the prescribed state. Its positive spectral measure on the torus gives
\(V_N=\int|\widehat w_N(k)|^2\,d\rho_G(k)\). Poisson summation gives the exact positive series
\[
\widehat w_N(k)=(\sqrt{2\pi}N)^3
\sum_{j\in\mathbb Z^3}
e^{-N^2|k+2\pi j|^2/2}.
\]
For every \(\lambda\ge1\), termwise comparison gives
\(\widehat w_{\lambda N}\le\lambda^3\widehat w_N\), hence
\[
V_{\lambda N}\le\lambda^6V_N.
\tag{TF19a}
\]
Termwise differentiation also gives
\(\partial_{\log N}\widehat w_N\le3\widehat w_N\), and therefore
\(\partial_{\log N}V_N\le6V_N\). Its derivative is nonnegative in the original real-space sum because \(G\ge0\). Thus \(0\le k_N\le3\) follows directly, for every real \(N\); no Fourier alias is discarded.

For \(L\ge1\) and any displacement \(r\),
\[
\sum_yw_L(y)w_L(y+r)
=e^{-|r|^2/(4L^2)}
\sum_y e^{-|y+r/2|^2/L^2}
\ge cL^3e^{-|r|^2/(4L^2)}.
\]
The last lower bound is uniform in the half-lattice shift: count lattice points within distance \(L\) in each coordinate. Since
\(w_L(x)w_L(x+r)\le e^{-|r|^2/(4L^2)}\), positivity of \(G\) implies
\[
w_L(x)(Gw_L)(x)\le C L^{-3}V_L.
\tag{TF19b}
\]
For \(g_N=V_N^{-1/2}w_{\sqrt2N}\), TF19a–TF19b yield
\[
v_{g_N}\le8,\qquad
\|\mu_{g_N}\|_\infty\le CN^{-3},
\quad
\mu_g(x)=g_x(Gg)_x,\quad \sum_x\mu_g(x)=v_g.
\tag{TF19c}
\]
These facts use only the exact Gaussian source, stationary positive-definite covariance, and \(G\ge0\).

For any fixed \(\theta\ge0\), set
\[
\tau=e^\theta z,\qquad
g_N(x)=e^{|x|^2/(4N^2)}f_N(x)
=V_N^{-1/2}w_{\sqrt2N}(x).
\]
Multiplying the original raw selected record by
\(e^{\theta m+Q_N/4}\) changes exactly its source and tilt to \(g_N,\tau\), while its denominator stays \(W_{f_N}(z)\). Therefore
\[
W_{f_N}(z)E_{\mathscr R_{N,z}}e^{\theta m+Q_N/4}
=W_{g_N}(\tau),
\]
and hence
\[
\boxed{
D_{f_N}(z)E_{\mathscr R_{N,z}}e^{\theta m+Q_N/4}
=\frac{W_{g_N}(e^\theta z)}{M_{f_N}(z)}
\le C_{Z,\theta}z^4,\qquad 0<z\le Z .
}
\tag{TF20}
\]
The last bound uses only TF19, \(M_{f_N}\ge1\), and TF19c. The widened source is not renormalized to variance one.

For \(a_N(p_I)=|p_I|^2/N^2-k_N\), the native \(0\le k_N\le3\) gives
\(|a_N|\le Q_N+3\). Since \(Q+4\le C e^{Q/8}\), TF20 implies, for \(m_0,q_0\ge0\) and fixed \(\theta>0\),
\[
\boxed{
D_{f_N}E_{\mathscr R_{N,z}}\!
\left[(1+|a_N|)
1_{\{m>m_0\ {\rm or}\ Q_N>q_0\}}\right]
\le C_{Z,\theta}z^4
\left(e^{-\theta m_0}+e^{-q_0/8}\right).
}
\tag{TF21}
\]
For example \(m_0=A\log\log N\), \(q_0=B\log\log N\), for large \(N\), give absolutely logarithmically integrable tails if \(\theta A>1\) and \(B>8\).

For completeness, the native selected-neighbor bound used below also follows directly from the same raw measure. Let \(S_u\) be its unnormalized selected intensity at \(u\), before division by \(W_f\). The marked version of the switching computation in §4 is
\[
S_u=z^2f_u(Gf)_uM_f-zf_uH_{f,u},
\qquad H_{f,u}=\langle\sigma_u e^{zY_f}\rangle .
\]
Apply \(f_v\partial_{f_v}\), subtract \(1_{\{u=v\}}S_u\), and retain the original occurrence indices. This marks exactly one further index \(J\ne I\) at \(v\), even if \(u=v\). Its raw density is
\[
\begin{aligned}
S_{u,v}^{(2)}
&=f_v\partial_{f_v}S_u-1_{\{u=v\}}S_u\\
&=z^2f_uf_vM_f
\left[G_{uv}-\langle\sigma_u\sigma_v\rangle_{zf}
+z(Gf)_u\,m_v(z;f)\right].
\end{aligned}
\tag{TF21a}
\]
Nonnegativity of \(S_v\) implies \(m_v(z;f)\le z(Gf)_v\), with zero source values handled by continuity. Field GKS gives
\(\langle\sigma_u\sigma_v\rangle_{zf}\ge G_{uv}\): represent the nonnegative field by ferromagnetic edges to a ghost spin and increase those edges from zero. Thus, including coincident \(u,v\),
\[
0\le S_{u,v}^{(2)}
\le z^4M_f f_uf_v(Gf)_u(Gf)_v.
\tag{TF21b}
\]
For every nonnegative pair kernel \(b\), summing and using \(D_f/W_f=1/M_f\) proves
\[
D_fE_{\mathscr R_{f,z}}\sum_{J\ne I}b(p_I,p_J)
\le z^4 C_b(f),\qquad
C_b(f)=\sum_{u,v}b(u,v)\mu_f(u)\mu_f(v).
\tag{TF21c}
\]
Writing \(L_b=\sum_{J\ne I}b(p_I,p_J)\) and \(\tau=e^\theta z\), the same coefficientwise source enlargement gives exactly
\[
D_{f_N}E_{\mathscr R_{N,z}}[e^{\theta m+Q_N/4}L_b]
=\frac{W_{g_N}(\tau)}{M_{f_N}(z)}
 E_{\mathscr R_{g_N,\tau}}L_b
\le\tau^4\frac{M_{g_N}(\tau)}{M_{f_N}(z)}C_b(g_N).
\tag{TF21d}
\]
Pairing bounds the MGF ratio on bounded tilt intervals. For the near-pair indicator, TF19c gives
\(C_b(g_N)\le C(1+d)^3/N^3\). Also \(|a_N|\le C e^{Q_N/4}\), and the indicator of a near partner is bounded by the number of near partners. Consequently
\[
D_{f_N}E_{\mathscr R_{N,z}}
[|a_N|;\ \exists j\ne I:\|p_j-p_I\|_\infty\le d]
\le C_Zz^4(1+d)^3/N^3.
\tag{TF22}
\]
This reconstructs the raw marked-source convolution estimate ML40–ML42 from the original measure. For \(d_N=N^\alpha\), \(\alpha<1\), it is integrable in \(dN/N\). These are subprobability restrictions under the original selected law. They do not claim that the corresponding unweighted bad-event probabilities vanish, and they are not divided by the good-event probability.

## 8. A common submeasure with the actual exterior record

The following precise comparison can be used after the above truncations. It is stated as a criterion; no critical overlap estimate is asserted.

Let \(\eta\) be any fixed finite local parity record of one or both colors around \(p_I\). Let
\[
\mathcal E=(m,P,I,\mathsf T_{\rm out})
\]
be the original ordered occurrence record and original total exterior counts. Let \(\mathsf G\) be a good event measurable from this record, for example the source-order, cloud, and far-list restrictions above. Write
\[
q(\eta,d\mathcal E)=
\mathscr R_{N,z}(\eta,d\mathcal E;\mathsf G),
\qquad p=q(1)\le1,
\]
and let \(q_{\mathcal E}\) be its actual exterior marginal. Choose a stated reference kernel \(\pi_u\) for the local record, \(u=p_I\), and define
\[
q_0(\eta,d\mathcal E)=\pi_u(\eta)\,q_{\mathcal E}(d\mathcal E).
\]
Thus both measures have exactly the same exterior marginal and mass \(p\). No artificial source or selected-location marginal is inserted. There is no division by \(p\).

With respect to any common dominating measure, define their maximal common submeasure by the minimum of their densities:
\[
\lambda=q\wedge q_0,\qquad
\Delta=p-\lambda(1)=\tfrac12\|q-q_0\|_1.
\]
For \(|F(u,\eta)|\le a\), \(\sum_\eta\pi_u(\eta)F(u,\eta)=0\), and any \(\mathcal E\)-measurable \(|J|\le b\),
\[
\boxed{
\left|E_{\mathscr R_{N,z}}[FJ;\mathsf G]\right|
\le2ab\,\Delta.
}
\tag{TF23}
\]
Indeed the \(q_0\) integral is zero, the common part cancels, and the two residual positive measures each have mass \(\Delta\). Absolute continuity is unnecessary.

For an actual covariance with bounded \(J\), replace \(J\) by \(J-E_{\mathscr R}J\), retaining its bound \(2b\). Any nonconstant reference mean depending on \(u\) must be kept as an additional source-position term; it cannot be suppressed by calling the local test centered.

Multiplying the measures by \(D_{f_N}\) gives
\[
D_{f_N}\lambda=(D_{f_N}q)\wedge(D_{f_N}q_0).
\]
Each of \(Dq,Dq_0\) is built linearly from the original raw selected record with denominator \(M_{f_N}\). Thus TF23 after multiplication by \(D\) is a normalization-preserving common-measure estimate. A small \(D\) is not inverted. The actual kernels in TF10–TF12 make its positive numerator explicit in terms of total counts and the outside connectivity partition.

One may equivalently use a finite entropy. Let \(\bar q=(q+q_0)/2\) and
\[
\mathsf{JS}(q,q_0)=\tfrac12\int\log(dq/d\bar q)\,dq
+\tfrac12\int\log(dq_0/d\bar q)\,dq_0.
\]
If \(p=0\), all terms are zero. Otherwise the usual two-point convexity proof of Pinsker, applied to the normalized equal-mass measures, gives
\[
0\le\mathsf{JS}\le p\log2,\qquad
\Delta^2\le2p\,\mathsf{JS}.
\tag{TF24}
\]
For clarity, the second inequality follows by applying Pinsker to \(q/p,\bar q/p\) and \(q_0/p,\bar q/p\), whose total variation distances both equal \(\Delta/(2p)\), and averaging. This entropy remains finite without an \(L^2\) density bound. Its smallness is still a substantive hypothesis, not a consequence of its boundedness.

TF21–TF22 can make all discarded raw tails integrable. What remains is a rate for \(D\Delta\), or an appropriate centered signed version of it, on the retained record. If a truncated radial factor is included in \(J\), its bound grows as \(q_0+3\); that factor must be retained in TF23. A local marginal comparison alone gives no such joint estimate because \(q_{\mathcal E}\) carries the biased total and all the source information.

## 9. What pair interior/exterior mixing does control

There is a useful exact refinement for a **fixed branch law**. Let
\(\gamma=\mu_{\{u,z\}}\otimes\mu_B\), with independent currents at these fixed source sets. Suppose \(F\) is a bounded test of the first current in a small edge window, and \(J\) is a bounded test of the original two-current total outside a larger window. Integrate only the second current. The resulting
\[
\widetilde J(n_{\rm pair,out})=
E_{\mu_B}J(n_{\rm pair,out}+n_{B,\rm out})
\]
is a bounded exterior function of the first current, with the same bound as \(J\). Therefore
\[
\operatorname{Cov}_{\gamma}(F,J)
=\operatorname{Cov}_{\mu_{\{u,z\}}}(F,\widetilde J).
\]
If \(\alpha_{\rm pair}\) is the supremum of event covariances between those two first-current sigma fields, layer-cake integration gives
\[
|\operatorname{Cov}_{\gamma}(F,J)|
\le4\|F\|_\infty\|J\|_\infty\alpha_{\rm pair}.
\tag{TF25}
\]
No mixing estimate for the arbitrary even-source spectator is needed for this statement. It follows from integrating an independent color, not from declaring a total-reading \(J\) independent of the first color. If \(F\) also reads the spectator, this proof no longer applies.

The published qualitative pair-current mixing theorem in Panis, Theorem 2.4(2.8), concerns a fixed inner window, then a sufficiently remote outer window and endpoint. A one-edge collar reconciles a convention that exterior edges have both endpoints outside a box with the convention that only wholly internal edges are deleted. The theorem supplies no three-dimensional logarithmically integrable rate used here. TF25 itself is an unconditional finite-probability identity and bound in terms of \(\alpha_{\rm pair}\).

There is also an unavoidable mixture term. If the source record is random under a law \(\Pi\), then
\[
\operatorname{Cov}_\Pi(F,J)
=E_\Pi[\operatorname{Cov}(F,J\mid\text{sources})]
+\operatorname{Cov}_\Pi
(E[F\mid\text{sources}],E[J\mid\text{sources}]).
\tag{TF26}
\]
TF25 addresses the first term in its stated local setting. It does not estimate the second.

In particular, the new radial manuscript proves an exact native flow
\[
\partial_{\log N}\log M_N(z)
=-z^2\operatorname{Cov}_{\Pi_{N,z}}
\left(a_N(u),(1-\widehat K_{u,s}^{-1})1_{\mathsf F_{u,d}}\right)
+\varepsilon_N,
\]
with an integrable error for the stated \(s,d\). Its first covariance factor is the **macroscopic source position**, rather than a fixed local first-current observable. Moving \(u\) changes the translated window, the pair source, and the relative spectator positions. Neither TF25 nor the exact color kernel supplies a bound for this covariance. Independence of the pair and spectator at fixed sources does not remove this position dependence.

## 10. Passage to the prescribed state and dependency ledger

All current-count formulas TF8–TF18 hold first on finite graphs, with their original finite normalizers. For the prescribed state, fix \(N,z\), a finite source cutoff retaining \(V_N^{-1/2}\), and each finite occurrence list. Take the free-box limit first. The native fixed-source critical passage gives finite marked components for the two-current union and convergence of their records. For TF12–TF18 also record the finitely many total components containing endpoints of the local edge window. Restricting to a finite family of such finite component records makes the outside connectivity partition and bridge tests cylinder-measurable.

TF13 is first passed for bounded cylinder tests of the original total. Equality of the limiting finite measures then extends to every bounded original-total test by the monotone-class theorem. No arbitrary nonlocal finite-volume test convergence is presumed. Although the finite-volume factors \(M_{\mathsf T}\), \(v\), and \(k(\mathsf T)\) are infinite on the full lattice, TF10 is never written as an infinite product density. TF12 has the equivalent finite boundary-partition interpretation: only the number of component mergers through the finitely many inner edges occurs in \(k_{\rm out}-k(\mathsf T)\). This interpretation and the cylinder argument define the limiting local kernel.

Remove the finite source cutoff only at this fixed \(N,z\), with its original coefficients. Positive coefficient convergence and the complete Gaussian pairing majorants give finite source-order moments and tails; TF19–TF21 give direct surplus-weighted majorants. The number of source occurrences is finite almost surely under the complete law. This order does not require a no-infinite-component theorem uniform in growing source cardinality. Only after these laws and identities exist are \(N\) and the comparison radii varied.

The adopted repository identities have the following exact sources and read scopes:

| Input | Fixed blob and scope |
|---|---|
| Peer work/partition-ratio-second-moment.md | 93a1a215c56a39cb3b3ad189341e85f56cd30c97. Complete author proof and complete review read and independently audited. |
| Peer work/review-partition-ratio-second-moment.md | 46be9a588b658f4244ba81d35291e94003f3510b. Complete read; review labels are not proof premises. |
| Peer work/separator-contact-signature.md | 25b5677d963723aff06e4861f7a4785f4a2ab92a. Complete read and independent parity, gluing, and counterexample reconstruction. |
| Peer work/review-separator-contact-signature.md | 21568c937feb96674f0c472f774e9b98629244d1. Complete read. |
| Peer work/source-averaged-current-transfer.md | edbc0fe9b40466c788cbda2c66021c358ae8aa7a. Complete read; only the finite component normalization in §§1–2 is adopted. |
| Own work/marked-source-local-comparison.md | ebc87fe90cb5138ab45c9da8ae18ecc71472cfb9. Complete 457-line proof read. Its original denominator, ML26 Gaussian bounds, and ML39–ML43 are the inputs used here. |
| Own work/even-taylor-surplus-radial-flow.md | 28b161dd43477f536cfc5578db0b4604735b5a46. Complete §§1–5 and §7 read; the actual selected normalization is rederived in §4 above. |
| Own work/review-concurrent-odd-source-deficit.md | 20260d5334b83c438235f3477fc87ceefb206cfc. §§1–2.1 and §§6–7 read, including AD41–AD42. The middle annular proof is not certified or used here. |
| Own work/full-taylor-ghost-annulus.md | d02d5b5abec6b9375b5cccd32f6aedd81e8acf3b. Final scope/limitation sections read; no full ghost-annulus proof is adopted. |
| Concurrent radial pair Palm proof | Core blob 911cc59ae34301203cd4ed34d19d7468aba3aab6 and final precision blob 201495cc415022cb4c2ef8d9d768270151648749. Complete core and final precision independently reviewed in batch15-interaction-review-radial-pair-palm.md. |

The primary finite-current, GKS, and four-point inputs were reopened in Aizenman–Duminil-Copin,
[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §3.1–3.2, the full statements and current derivations surrounding (3.11)–(3.14), and Appendix A, including Lemma A.1 and A.10–A.16. The native critical source passage is the fixed-source free-state passage used in the stated original sources; no independent new proof of critical nonpercolation is claimed.

For the optional qualitative interpretation after TF25, Panis,
[arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorem 2.4, was read together with its whole §5 proof. The regular-scale auxiliary input Aizenman–Duminil-Copin Proposition 6.6 was read through its proof; the deeper backbone theorem is retained as a published input, not independently reproved here. These qualitative inputs are not needed for TF1–TF24 or the finite TF25 inequality. Their available scope supplies no quantitative three-dimensional rate.

The native marked-source manuscript gives the Gaussian and selected-neighbor bounds used in earlier work. To avoid leaving their proof implicit, TF19a–TF19c and TF21a–TF21c reconstruct exactly the bounds needed for TF20–TF22 here. The standard spectral representation of a stationary positive-definite covariance and exact Gaussian Poisson summation are used with every lattice alias retained. The stronger susceptibility profile bounds used in the separate radial RP review keep their own stated native source attribution.

## 11. The remaining critical obstruction

The peer's unbounded \(H_2\) family rules out a uniform unrestricted second-moment proof. TF1–TF7 identify a weaker exact interaction criterion and a cubic-lattice upper functional. TF10–TF18 identify the actual biased total and the exact boundary information needed for a local color/original-total joint expectation. TF20–TF24 remove source-order and cloud tails without dividing by the surplus mass.

No derived inequality makes the retained original-total overlap close to a product, bounds the selected detour event at growing scales, or controls the macroscopic pair-position covariance. In the actual scale equation, sufficient new information would be a logarithmically integrable bound for the appropriate retained centered total covariance, or a signed Cauchy estimate for its scale primitive. A local color marginal theorem, a source-label interaction bound, or qualitative fixed-window mixing does not supply this information by itself.

This manuscript contains new finite identities and a genuine cubic-lattice estimate, together with a precise missing critical estimate. It does not claim a scaling exponent, a pure-power amplitude, an all-mesh law, persistent non-Gaussianity, or conformal covariance. All mathematical derivations were analytical. No mathematical executable, graph enumeration, count truncation test, or numerical extrapolation was run; byte/hash calculations are metadata only.
