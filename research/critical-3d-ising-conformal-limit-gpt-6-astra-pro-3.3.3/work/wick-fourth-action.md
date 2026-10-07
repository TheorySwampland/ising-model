# Wick and fourth-cumulant actions for sparse cubic trials

2026-10-07, Ising 3.3.3. WQ1–WQ54 have passed a [complete non-author review](review-wick-fourth-action.md). The root read the entire author manuscript and review, including the explicit repeated-label high-moment bound.

The result is an annealed Euclidean residual estimate for the Wick and \(G\,U_4\) parts of the actual normal-ordered cubic Gram, acting on fixed smooth finite-rank trial coefficients at their natural scale. All overlaps between the two observed triples are retained. The same mask is used in every tensor factor; no independence between the action errors is assumed. The final continuum identification is conditional on (P), (R) and one already chosen actual joint body/plane law.

## 1. Actual law, mesh, masks and continuum convention

First work in one finite free critical nearest-neighbor Ising box. Every covariance and cumulant in a displayed finite identity belongs to that same law:
\[
 G_N(z,w)=E_N[\sigma_{(0,z)}\sigma_{(0,w)}],
 \qquad U_{4,N}(z_1,z_2,z_3,z_4)
 =\kappa_{4,N}(\sigma_{(0,z_1)},\ldots,\sigma_{(0,z_4)}).
 \tag{WQ1}
\]
The planar observations lie in a fixed physical compact set. For the continuum conclusion assume the global actual-model premises of SL8 and CP §2, explicitly
\[
 0\le \langle\sigma_x\sigma_y\rangle_\infty
 \le C_P(1+|x-y|_\infty)^{-p},
 \qquad x,y\in\mathbb Z^3,\qquad 1<p<\frac32,
 \tag{P}
\]
and along one specified real mesh sequence \(a\downarrow0\),
\[
 c^2a^{-p}\langle\sigma_x\sigma_y\rangle_\infty
 \longrightarrow |ax-ay|_2^{-p}
 \quad\hbox{locally uniformly off the diagonal},\qquad c>0.
 \tag{R}
\]
The infinite state is the prescribed critical free state. Write \(G_\infty(z,w)\) for its planar restriction in what follows. The finite probabilistic estimates need only the planar restriction of (P). GKS gives
\(0\le G_N\le G_\infty\); each fixed-mesh outer free-box limit is taken before any mesh limit.

Fix \(\alpha>0\), a nonzero \(\rho\in C_c^\infty(\mathbb R^2)\) with \(\rho\ge0\), and a rectangle \(K\) whose interior contains its support with a positive margin. Take \(0<a\le1/2\), \(\Lambda_a=\{z:az\in K\}\), and independent Bernoulli variables, independent of the spins:
\[
 \pi_{a,z}=E_B\xi_z=1-e^{-\alpha c^2a^{2-p}\rho(az)},\qquad
 B=\{z:\xi_z=1\},\qquad b_a=\frac{a^{p/2}}c .
 \tag{WQ2}
\]
Zero probabilities are allowed; there is no conditioning on an event of zero probability below. Strength \(\alpha\) is fixed throughout the mesh limit.

On \(H=L^2(\nu)\), \(\nu(dx)=\rho(x)\,dx\), write
\[
 (Cf)(x)=\int |x-y|_2^{-p}f(y)\,\nu(dy),\qquad B_\alpha=I+\alpha C.
 \tag{WQ3}
\]
The row integral is bounded since \(p<2\), so \(C\) is bounded. It is a covariance operator and is positive semidefinite.

Select one actual joint body/plane law \(\mu\) of the fixed-power fields, on a subsequence of the already specified (R) sequence. CP §2, including CP3, identifies these fields as fixed positive multiples of the actual block-normalized tangents. AS §3 and AS16 then give the original cell kernels' locally uniform convergence on every separated configuration, at every fixed order, along this same selected law sequence. This includes coplanar configurations. No new subsequence is selected for an order, a test or a configuration.

Consequently the planar fourth cumulant has a density \(u_4\), and the cell kernels
\[
 g_{a,N}(x,y)=c^2a^{-p}G_N(z,w),\qquad
 u_{4,a,N}(x_1,\ldots,x_4)=c^4a^{-2p}U_{4,N}(z_1,\ldots,z_4),
 \quad x_i\in C_{a,z_i}=a(z_i+[0,1)^2),
 \tag{WQ4}
\]
converge after \(N\to\infty\) locally uniformly away from all diagonals to \(g(x,y)=|x-y|_2^{-p}\) and \(u_4\). The four-cycle majorant of NK23–NK24 yields
\[
 u_{4,a,\infty}\longrightarrow u_4\quad\hbox{strongly in }L^2(K_+^4)
 \tag{WQ5}
\]
on any fixed enlargement \(K_+\). WQ5 uses separated-kernel convergence plus the integrable common majorant. Weak moment convergence alone would not imply WQ5.

The stable noise limit in SL14, for this whole already selected joint law, is
\[
 A_a(f)=b_a\sum_{z\in B}f(az)\sigma_z
 \ \Longrightarrow\
 A(f)=\alpha\,\tau(\rho f)+\sqrt\alpha\,W_\rho(f),\qquad
 \operatorname{Cov}(A)=\alpha B_\alpha .
 \tag{WQ6}
\]
Here \(W_\rho\) is independent of the whole joint body/plane law and has covariance \(\langle\cdot,\cdot\rangle_H\). No Gaussian assumption on \(\tau\) is made.

## 2. Statement and the exact unordered normalization

Let \(h\) be a fixed smooth symmetric finite-rank tensor of degree three. Equivalently it is a finite linear combination of symmetric products of compact smooth one-variable functions. By polarization it is a finite real linear combination of \(f^{\otimes3}\) with fixed real \(f\in C_c^\infty(\mathbb R^2)\).

For an unordered three-element set \(S\subset B\), put
\[
 t_{a,S}=b_a^3h(aS),\qquad
 \zeta_S=\prod_{i\in S}\sigma_i-\sum_{\{i,j\}\subset S}G_N(i,j)\sigma_{S\setminus\{i,j\}} .
 \tag{WQ7}
\]
Each triple occurs once. The features themselves are the unit-spin features; only their trial coefficients carry \(b_a^3\).

Define the exact finite symmetric matrices
\[
 W_{N,B}(S,T)=\sum_{\pi:S\to T\ {\rm bijective}}\prod_{i\in S}G_N(i,\pi(i)),
 \tag{WQ8}
\]
\[
 D_{N,B}(S,T)=\sum_{i\in S,j\in T}G_N(i,j)\,
 U_{4,N}(S\setminus i,T\setminus j).
 \tag{WQ9}
\]
There is no restriction on \(S\cap T\).

Let \({\cal P}_a^{(r)}F\) denote the ordinary average of a locally square-integrable \(F\) over each product of \(r\) cells. It is defined on a fixed slightly enlarged compact set, with any fixed integrable extension outside it. For an output kernel \(F\), put
\[
 ({\cal J}_{3,a}F)_S=b_a^3({\cal P}_a^{(3)}F)(aS).
 \tag{WQ10}
\]
Using cell averages avoids selecting point values of an arbitrary \(L^2\) representative. All output kernels below have bounded representatives on the compact set, and all relevant cell averages are independent of the extension once \(a\) is sufficiently small.

Define the pair integral operator
\[
 ({\cal U}_4\phi)(x,y)=\int u_4(x,y,u,v)\phi(u,v)\,\nu(du)\nu(dv).
 \tag{WQ11}
\]
It is bounded on \(H^{\otimes2}\) by its Hilbert–Schmidt norm, by WQ5 and boundedness of \(\rho\). Write \(\operatorname{Sym}\) for the orthogonal projection onto symmetric degree-three tensors. The claimed continuum actions are
\[
 {\cal W}_\alpha h=B_\alpha^{\otimes3}h,\qquad
 {\cal D}_\alpha h=\frac{3\alpha^2}{2}
       \operatorname{Sym}(B_\alpha\otimes{\cal U}_4)h.
 \tag{WQ12}
\]
Both are bounded on the symmetric coefficient Hilbert space.

**Theorem.** Under the displayed premises and along the chosen actual law sequence, with the outer limit first,
\[
 \boxed{\begin{split}
 E_B\|W_{\infty,B}t_a-{\cal J}_{3,a}{\cal W}_\alpha h\|_2^2&\longrightarrow0,\\
 E_B\|D_{\infty,B}t_a-{\cal J}_{3,a}{\cal D}_\alpha h\|_2^2&\longrightarrow0 .
 \end{split}}
 \tag{WQ13}
\]
The norms are the ordinary Euclidean norms on \(\ell^2(\binom B3)\), with no reciprocal observation weights. Empty spaces contribute zero. Every preliminary probabilistic estimate below is uniform over containing finite free boxes; only the deterministic kernel identification uses the ordered outer and mesh limits.

For \(h=f^{\otimes3}\), put \(m_f={\cal U}_4(f\otimes f)\). Formula WQ12 reads
\[
 ({\cal D}_\alpha f^{\otimes3})(x_1,x_2,x_3)
 =\frac{\alpha^2}{2}\sum_{i=1}^3
       (B_\alpha f)(x_i)m_f(x_1,\ldots,\widehat{x_i},\ldots,x_3).
 \tag{WQ14}
\]
The identity part of \(B_\alpha\) is present. It comes from \(G_N(i,i)=1\) for a distinguished cross pair in WQ9. Deleting every shared label would incorrectly delete this surviving noise contribution.

## 3. Uniform mask moments and products of dependent errors

Write \(g_B=\|G_{N,B}\|_{\rm op}\), \(Q_a=b_a^2|B|\), and
\(\lambda_a=\sum_z\pi_{a,z}\le Ca^{-p}\). The full-plane square sum is finite:
\[
 \sup_{N,z}\sum_wG_N(z,w)^2\le s_2,\qquad
 \sup_{N,z}\sum_{w\in\Lambda_a}G_N(z,w)\le Ca^{p-2}.
 \tag{WQ15}
\]
For each \(0<\theta<2-p\), SR8 gives constants independent of \(a,N,R\):
\[
 P_B(g_B>M_0+R)\le\min\{1,Ca^{\theta R-2}\},\qquad R\ge0.
 \tag{WQ16}
\]
For \(R\ge4/\theta\) and \(a\le1/2\), the right side is bounded by \(C2^{2-\theta R}\). Integrating this tail gives every fixed positive moment of \(g_B\), uniformly in \(a,N\).

Also \(E(|B|)_j\le\lambda_a^j\), where the left side is a falling-factorial moment. Expansion of each integer power of \(|B|\) into falling factorials, using \(b_a^2\lambda_a\le C\), proves
\[
 \sup_{a,N}E_B[g_B^q+Q_a^q]<\infty\quad\hbox{for every fixed }q>0.
 \tag{WQ17}
\]
Mixed polynomial moments follow by Hölder. No independence between \(g_B\) and \(Q_a\) is used.

We will repeatedly use the following elementary fact. If \(X_a,Y_a\ge0\), \(E X_a^2\le r_a\to0\), and all the fixed moments needed on the right are bounded, then
\[
 E[X_a^2Y_a^2]
 \le (E X_a^2)^{1/2}(E X_a^2Y_a^4)^{1/2}
 \le r_a^{1/2}(E X_a^4)^{1/4}(E Y_a^8)^{1/4}
 \longrightarrow0 .
 \tag{WQ18}
\]
This is a dependent-error estimate. Here all \(X_a,Y_a\) will be bounded by fixed polynomials in \(g_B,Q_a^{1/2}\), so WQ17 supplies the moments. This step is needed when several tensor factors share the same mask.

## 4. Single covariance action

Fix \(f\in C_c^\infty\), write \(f_z=f(az)\), and set
\[
 v_z=b_af_z,\qquad
 s_{a,N,f}(az)=f_z+\sum_{w\ne z}\pi_{a,w}G_N(z,w)f_w .
 \tag{WQ19}
\]
Use the cell extension for \(s_{a,N,f}\). WQ15 and WQ2 imply \(\sup|s_{a,N,f}|\le C_f\), uniformly in both parameters.

For each row \(z\), the variables in the off-diagonal sum are independent of \(\xi_z\). Thus
\[
 \begin{split}
 E_B\|G_{N,B}v-(b_as_{a,N,f}(az))_{z\in B}\|_2^2
 &\le b_a^2\sum_z\pi_{a,z}\sum_{w\ne z}
       \pi_{a,w}G_N(z,w)^2 f_w^2\\
 &\le Ca^{2-p}.
 \end{split}
 \tag{WQ20}
\]
The diagonal \(G_N(z,z)=1\) is exact in WQ19. There is no replacement of its probability by a second independent mask variable.

Define step functions
\[
 \rho_a(x)=\frac{\pi_{a,z}}{\alpha c^2a^{2-p}},\qquad
 f_a(x)=f(az),\qquad x\in C_{a,z}.
 \tag{WQ21}
\]
They converge uniformly to \(\rho,f\) on the fixed compact set. The exact mean is
\[
 s_{a,N,f}(az)
 =f_z+\alpha\int_{C_{a,w}\ne C_{a,z}}
                 g_{a,N}(az,y)\rho_a(y)f_a(y)\,dy .
 \tag{WQ22}
\]
The notation in the integral means omission of the one cell of \(z\). After \(N\to\infty\), (R), the bound \(g_{a,\infty}(x,y)\le C|x-y|_\infty^{-p}\), and the integral budget \(C\varepsilon^{2-p}\) near the diagonal give
\[
 s_{a,\infty,f}\longrightarrow B_\alpha f
 \quad\hbox{uniformly on the output compact set}.
 \tag{WQ23}
\]
One first fixes the physical diagonal cutoff, uses (R) outside it, then removes it. Smooth \(f\rho\) convolved with the locally integrable Riesz kernel is smooth, so \(B_\alpha f\) has its usual point values.

Both vectors in WQ20 have norms at most
\[
 C_f g_BQ_a^{1/2},\qquad C_fQ_a^{1/2},
 \tag{WQ24}
\]
respectively. Their difference has all fixed moments uniformly bounded. WQ17–WQ18 therefore permit multiplication of WQ20's error by any fixed tensor polynomial in the other displayed norms.

## 5. Four-point operator and pair collisions

On the full ordered pair space \(\ell^2(B)^{\otimes2}\), define
\[
 ({\cal K}_{4,N,B}\phi)_{xy}
 =\sum_{u,v\in B}U_{4,N}(x,y,u,v)\phi_{uv}.
 \tag{WQ25}
\]
Rows and columns with repeated labels are included.

The finite four-point switching bound for four distinct sites, and the exact repeated-label identity, are
\[
 0\le-U_4(a,b,c,d)
 \le2\min\{G_{ab}G_{cd},G_{ac}G_{bd},G_{ad}G_{bc}\},\qquad
 U_4(x,x,a,b)=-2G_{xa}G_{xb}.
 \tag{WQ26}
\]
The second identity follows by twice differentiating
\(\partial_x^2\log Z=1-(\partial_x\log Z)^2\) at zero field.
It preserves multiplicities if \(a\) or \(b\) is \(x\).

In particular for all formal labels, including repetitions,
\[
 |U_4(x,y,u,v)|\le G_{xu}G_{yv}+G_{xv}G_{yu}.
 \tag{WQ27}
\]
For distinct labels this uses twice a minimum bounded by the sum of the two cross products. If the repeated pair is within one of the two pairs, WQ27 is equality. If it is across the pairs, for example \(u=x\), it follows from
\(G_{yv}\ge G_{yx}G_{xv}\), which is GKS applied to
\(\sigma_y\sigma_x\) and \(\sigma_x\sigma_v\).
This also covers further repetitions. The nonnegative right-hand kernel is
\(G_B^{\otimes2}(I+\mathrm{swap})\), whose operator norm is at most \(2g_B^2\). Pointwise domination followed by its norm bound gives
\[
 \|{\cal K}_{4,N,B}\|_{\rm op}\le2g_B^2 .
 \tag{WQ28}
\]

### 5.1. Input diagonal

For the trial \(\phi_{uv}=b_a^2f_uf_v\), the vector on \(u=v\) has norm squared at most \(Cb_a^4|B|\). Therefore its entire image, with all row labels retained, has
\[
 E_B\|{\cal K}_{4,N,B}(\phi\,\mathbf1_{u=v})\|_2^2
 \le Cb_a^4E_B[g_B^4|B|]\le Ca^p .
 \tag{WQ29}
\]
This is an operator bound on a small input subspace, not a Hilbert–Schmidt claim for every overlap row.

### 5.2. An input pair intersects the output pair

Index now by unordered two-element subsets. Put
\[
 {\cal O}_{N,B}(S,T)
 =\mathbf1_{\{S\cap T\ne\varnothing\}}U_{4,N}(S,T).
\]
For \(x\in B\), define \((R_xd)_y=d_{\{x,y\}}\), \(y\ne x\), and
\((v_x)_y=G_N(x,y)\). The positive-semidefinite, nonnegative-entry matrix
\[
 M_{2,B}=2\sum_{x\in B}R_x^*v_xv_x^TR_x
 \tag{WQ30}
\]
has \(\|M_{2,B}\|\le4s_2\), since
\(\|v_x\|_2^2\le s_2\) and \(\sum_x\|R_xd\|_2^2=2\|d\|_2^2\).
If \(S=\{x,y\}\), \(T=\{x,z\}\) with three distinct sites, its entry is
\(2G_{xy}G_{xz}=|U_4(x,y,x,z)|\). For \(S=T=\{x,y\}\), its entry is \(4G_{xy}^2\), which covers
\(|U_4(x,y,x,y)|=2G_{xy}^2\). Thus
\[
 |{\cal O}_{N,B}|_{\rm entry}\le M_{2,B},\qquad
 \|{\cal O}_{N,B}d\|_2^2
 \le \|M_{2,B}\|\,|d|^TM_{2,B}|d| .
 \tag{WQ31}
\]
The proof is \(|{\cal O}d|\le M_2|d|\) coordinatewise, followed by
\(M_2^2\preceq\|M_2\|M_2\).

For the ordered-pair input sum with distinct input labels, the corresponding unordered coefficient is
\(d_{\{u,v\}}=2b_a^2f_uf_v\).
The distinct-site mask probabilities in WQ30 give
\[
 \begin{split}
 E_B[|d|^TM_{2,B}|d|]
 &\le Cb_a^4\left[
 a^{6-3p}\,|\Lambda_a|
       \left(\sup_x\sum_{y\in\Lambda_a}G_N(x,y)\right)^2
 +a^{4-2p}\,|\Lambda_a|s_2\right]\\
 &\le C(a^p+a^2)\le Ca^p .
 \end{split}
 \tag{WQ32}
\]
The first term has three distinct observed sites; the second has two. Shared sites carry one Bernoulli probability. Ordered output pairs add only a factor of two. WQ31–WQ32 prove an annealed squared overlap-action bound \(Ca^p\).

## 6. Disjoint pair fluctuation and the deterministic kernel mean

Here is the degree-two Bernoulli calculation in full. For arbitrary deterministic \(K_{S,T}\), with unordered pairs \(S,T\) disjoint, and deterministic \(|d_T|\le L\), write
\[
 Q_K=\sum_{S\cap T=\varnothing}\pi_S\pi_T|K_{S,T}|^2,\qquad
 R_S=\sum_{T\cap S=\varnothing}K_{S,T}d_T(\xi_T-\pi_T).
\]
The exact identity
\(\operatorname{Cov}(\xi_T,\xi_{T'})=
\pi_{T\cup T'}(1-\pi_{T\cap T'})\)
vanishes for disjoint input pairs. For intersections of size one or two, it is at most \(\pi_T\pi_{T'\setminus T}\).
Use \(2|K_{S,T}K_{S,T'}|\le|K_{S,T}|^2+|K_{S,T'}|^2\).
For fixed \(T\), the sum of the remaining probabilities is at most
\(2\lambda_a+1\): choose one of its two shared sites and one new site, or \(T'=T\). Independence from the disjoint output pair gives
\[
 E_B\sum_S\xi_S|R_S|^2\le L^2(1+2\lambda_a)Q_K .
 \tag{WQ33}
\]
This proof does not allow the trial coefficients to depend on the mask.

Take \(K_{S,T}=U_{4,N}(S,T)\), \(d_T=2b_a^2f_uf_v\).
The four-cycle volume budget NK24 gives
\[
 Q_K\le Ca^{8-4p}
 \sum_{z_1,\ldots,z_4\in\Lambda_a}|U_{4,N}(z_1,\ldots,z_4)|^2\le C.
 \tag{WQ34}
\]
Consequently WQ33 is \(O(a^{2p}(1+a^{-p}))=O(a^p)\).
The deterministic disjoint mean on an output pair \(S=\{x,y\}\) is
\[
 q_{a,N}(x,y)
 =b_a^2\sum_{\substack{u,v\in\Lambda_a\\x,y,u,v\ {\rm all\ distinct}}}
       \pi_u\pi_vU_{4,N}(x,y,u,v)f_uf_v .
 \tag{WQ35}
\]
The sum is ordered in \(u,v\); this is why it contains no extra factor of two.

For output coordinates in different cells, the exact cell integral is
\[
 \frac{q_{a,N}(x,y)}{b_a^2}
 =\alpha^2\int_{\text{all four cells distinct}}
 u_{4,a,N}(ax,ay,u,v)\rho_a(u)f_a(u)\rho_a(v)f_a(v)\,du\,dv .
 \tag{WQ36}
\]
Define the full integral, retaining the original repeated-label values in the cell kernel:
\[
 m_{a,N,f}(x,y)
 =\int u_{4,a,N}(x,y,u,v)\rho_a(u)f_a(u)\rho_a(v)f_a(v)\,du\,dv .
 \tag{WQ37}
\]
It is a step function in its output coordinates. WQ27 and the bounded row integrals of \(g_{a,N}\) imply \(\sup|m_{a,N,f}|\le C_f\).

For every fixed \(0<\eta_4<2-4p/3\), the squared \(L^2\) mass of \(u_{4,a,N}\) on any repeated-cell stratum is \(O(a^{\eta_4})\), by NK24's small-diagonal estimate. Cauchy–Schwarz over the two input variables, followed by the exact output weight conversion
\[
 b_a^4\sum_{x\ne y}\pi_x\pi_y|F_a(ax,ay)|^2
 =\alpha^2\int_{\text{different output cells}}\rho_a(x)\rho_a(y)|F_a(x,y)|^2\,dx\,dy,
 \tag{WQ38}
\]
bounds the squared difference between WQ35 and \(b_a^2\alpha^2m_{a,N,f}\) by \(Ca^{\eta_4}\).

Combining input-diagonal WQ29, overlap WQ31–WQ32, fluctuation WQ33–WQ34, and the last deterministic mean comparison proves
\[
 \boxed{
 E_B\sum_{\substack{x,y\in B\\x\ne y}}
 \left|({\cal K}_{4,N,B}(b_a^2f\otimes f))_{xy}
           -b_a^2\alpha^2m_{a,N,f}(ax,ay)\right|^2
 \le Ca^{\eta_4}.}
 \tag{WQ39}
\]
Constants are uniform in the free outer box. Output pair diagonals are not needed: every pair used by a distinct output triple has different sites.

The actual pair vector in WQ39 has norm at most \(C g_B^2 Q_a\), by WQ28. The target pair vector has norm at most \(C Q_a\), by the uniform bound on \(m_{a,N,f}\). Thus WQ17–WQ18 apply to this pair error, including when it is multiplied by the single-row action from §4.

## 7. Tensor identities and the finite lattice-mean residuals

Let
\[
 J e_S=6^{-1/2}\sum_{(x_1,x_2,x_3)\ {\rm permutation\ of}\ S}
             e_{x_1}\otimes e_{x_2}\otimes e_{x_3}.
\]
It is an isometry from the unordered-triple coefficient space. Direct permutation counting, with all overlaps allowed, gives
\[
 W_{N,B}=J^*G_B^{\otimes3}J,\qquad
 D_{N,B}=\frac32J^*(G_B\otimes{\cal K}_{4,N,B})J .
 \tag{WQ40}
\]
For the second equality, each distinguished \(i\in S,j\in T\) has two permutations of each remaining pair. Its multiplicity in \(J^*(G\otimes{\cal K}_4)J\) is \(4/6=2/3\), explaining \(3/2\).

It suffices by polarization to take \(h=f^{\otimes3}\). Extend \(Jt_a\) from distinct ordered input triples to all ordered triples by the tensor
\(6^{-1/2}(b_af)^{\otimes3}\). The difference is supported on input triples with a repeated site, at most \(C|B|^2\) entries, and has squared norm at most \(Cb_a^6|B|^2\). WQ28 and WQ40 give for both \(W,D\) the squared annealed filling error
\[
 Cb_a^6E_B[g_B^6|B|^2]\le Ca^p .
 \tag{WQ41}
\]
This filling step concerns the input tensor only. It does not remove any shared label between a distinct output triple and a distinct input triple.

Write
\[
 V=G_B(b_af),\qquad
 U={\cal K}_{4,N,B}(b_a^2f\otimes f).
\]
The filled Wick output at \(S=\{x_1,x_2,x_3\}\) is \(\prod_i V_{x_i}\).
The filled \(D\) output is exactly
\[
 \frac12\sum_{i=1}^3 V_{x_i}U_{x_jx_k},
 \qquad \{i,j,k\}=\{1,2,3\}.
 \tag{WQ42}
\]
The factor \(1/2\) follows from WQ40's \(3/2\), the two \(1/\sqrt6\) factors and the two orderings of the pair left after fixing \(i\).

For a step kernel define \(({\cal I}_{3,a}F)_S=b_a^3F(aS)\).
Set
\[
 w_{a,N,f}=s_{a,N,f}^{\otimes3},\qquad
 d_{a,N,f}(x_1,x_2,x_3)
 =\frac{\alpha^2}{2}\sum_{i=1}^3
      s_{a,N,f}(x_i)m_{a,N,f}(x_j,x_k).
 \tag{WQ43}
\]
Tensor telescoping compares \(\prod_iV_{x_i}\) with
\(b_a^3\prod_i s_{a,N,f}(ax_i)\).
The norm of the difference on distinct unordered triples is bounded by the full tensor norm, hence by
\(\|V-b_as\|(\|V\|+\|b_as\|)^2\), up to a fixed constant.
WQ20, WQ24 and the dependent-error estimate WQ18 yield a squared error \(Ca^{(2-p)/2}\).

For WQ42, first replace \(V\) by \(b_as\), then the off-diagonal part of \(U\) by \(b_a^2\alpha^2m_{a,N,f}\).
The relevant full tensor error norms are bounded by
\(\|V-b_as\|\|U\|\) and
\(\|b_as\|\|U-b_a^2\alpha^2m\|_{\{x\ne y\}}\).
WQ18, WQ20 and WQ39 give squared errors
\(Ca^{(2-p)/2}\) and \(Ca^{\eta_4/2}\).
Every norm multiplying an error has the deterministic polynomial growth in \(g_B,Q_a^{1/2}\) specified in §§4 and 6. This explicitly handles their common-mask dependence.

Including WQ41,
\[
 \boxed{\begin{split}
 E_B\|W_{N,B}t_a-{\cal I}_{3,a}w_{a,N,f}\|_2^2
   &\le C\bigl(a^p+a^{(2-p)/2}\bigr),\\
 E_B\|D_{N,B}t_a-{\cal I}_{3,a}d_{a,N,f}\|_2^2
   &\le C\bigl(a^p+a^{(2-p)/2}+a^{\eta_4/2}\bigr).
 \end{split}}
 \tag{WQ44}
\]
These are finite-volume statements with deterministic lattice-kernel means. They require (P) and the stated probabilities, but not (R), a field law, Gaussianity or a separated-kernel limit.

## 8. From lattice means to the same-law continuum actions

For each fixed mesh there are only finitely many spin coordinates and masks. Finite spin-moment convergence passes WQ19–WQ44 to the infinite critical free state. Fixed smooth trial coefficients do not depend on \(N\); there is no exchange with an inverse or a mask optimizer.

After that outer limit, WQ23 gives \(s_{a,\infty,f}\to B_\alpha f\) uniformly.
WQ5, the uniform convergence of \(\rho_a,f_a\), and Cauchy–Schwarz over the compact input pair give
\[
 m_{a,\infty,f}\longrightarrow m_f={\cal U}_4(f\otimes f)
                  \quad\hbox{strongly in }L^2(K_+^2).
 \tag{WQ45}
\]
The row-integral bound following WQ37 gives a common \(L^\infty\) bound as well; \(m_f\) has a bounded representative. Thus
\[
 w_{a,\infty,f}\to{\cal W}_\alpha f^{\otimes3},\qquad
 d_{a,\infty,f}\to{\cal D}_\alpha f^{\otimes3}
                   \quad\hbox{strongly in }L^2(K_+^3).
 \tag{WQ46}
\]
Ordinary cell averaging is an \(L^2\) contraction and converges strongly to the identity as every real \(a\downarrow0\). This follows first for continuous functions by uniform continuity, then by \(L^2\) density. Therefore each convergence in WQ46 also holds with its continuum target replaced by its cell average.

The exact unordered output conversion for any symmetric step \(F_a\) is
\[
 E_B\|{\cal I}_{3,a}F_a\|_2^2
 =\frac{\alpha^3}{6}
   \int_{\text{three output cells distinct}}
          \rho_a(x_1)\rho_a(x_2)\rho_a(x_3)|F_a(\mathbf x)|^2\,d\mathbf x .
 \tag{WQ47}
\]
Boundedness of \(\rho_a\) passes WQ46 to the squared Euclidean coefficient norm. Combining with WQ44 proves WQ13 for pure cubes. Finite polarization and the triangle inequality prove it for every fixed symmetric smooth finite-rank \(h\).

WQ47 also gives the natural limiting coefficient metric
\[
 \alpha\,\|f\|_H^2\quad\hbox{in degree one},\qquad
 \frac{\alpha^3}{6}\,\|h\|_{H^{\otimes3}}^2\quad\hbox{in unordered degree three}.
 \tag{WQ48}
\]
The factor \(1/6\) is part of this metric; it is not an extra multiplier of the Wick action \({\cal W}_\alpha\).

## 9. Normal ordering includes the observation noise

This section verifies the trial's field meaning; it is independent of an optimized predictor.

For a fixed realized mask put
\[
 V_{a,B}(f,g)=
 \left\langle(b_af(az))_{z\in B},
 G_{N,B}(b_ag(az))_{z\in B}\right\rangle_{\ell^2(B)} .
\]
WQ20–WQ24, WQ17–WQ18, and scalar Bernoulli quadrature give, after the ordered limits,
\[
 V_{a,B}(f,g)\longrightarrow
 \alpha\langle f,B_\alpha g\rangle_H
 \quad\hbox{in every fixed finite }L^q(P_B).
 \tag{WQ49}
\]
For the last quadrature the variance is bounded by
\(Cb_a^4\lambda_a\le Ca^p\).
All needed higher moments follow from \(g_BQ_a\).
This is the full covariance of \(A\), including its diagonal noise term.

For all ordered formal indices define
\(\zeta_{ijk}=\sigma_i\sigma_j\sigma_k-G_{ij}\sigma_k-G_{ik}\sigma_j-G_{jk}\sigma_i\).
Then
\[
 A_a(f)^3-3V_{a,B}(f,f)A_a(f)
 =b_a^3\sum_{i,j,k\in B}f_if_jf_k\zeta_{ijk}.
 \tag{WQ50}
\]
The exact repeated terms satisfy
\[
 \zeta_{iij}=-2G_{ij}\sigma_i,\qquad \zeta_{iii}=-2\sigma_i.
\]
The sum of all repeated-index terms in WQ50 is the linear variable
\[
 R_a(f)=b_a^3\sum_{i\in B}
       \left[-6f_i^2(G_Bf)_i+4f_i^3\right]\sigma_i .
 \tag{WQ51}
\]
There are three placements of the singleton when exactly two labels coincide. This gives the coefficient \(-6\); the all-equal correction then gives \(+4\).

Its coefficient norm and \(G_B\)'s norm imply
\[
 E_BE_N|R_a(f)|^2
 \le Cb_a^6E_B[g_B(1+g_B)^2|B|]\le Ca^{2p}.
 \tag{WQ52}
\]
Absolute-coefficient Wick bounds give all higher fixed moment bounds as well.
Consequently
\[
 \sum_{S\in\binom B3}b_a^3\left(\prod_{i\in S}f(ai)\right)\zeta_S
 =\frac16\{A_a(f)^3-3V_{a,B}(f,f)A_a(f)-R_a(f)\}
 \ \Longrightarrow\ \frac16:\!A(f)^3\!:_{\operatorname{Cov}A}.
 \tag{WQ53}
\]
The convergence holds jointly with the chosen body/plane law, and in the sense of all fixed mixed moments, by SL14, WQ49, WQ52 and the common moment bounds. Polarization gives the corresponding interpretation
\(\frac16:\!A^{\otimes3}\!:_{\alpha B_\alpha}(h)\).

For a consistency check, the covariance of these continuum normal-ordered cubic trials has six Wick pairings and nine terms with one covariance times a fourth cumulant. Since
\(\operatorname{Cov}A=\alpha B_\alpha\) and \(\kappa_4(A)=\alpha^4u_4\), their bilinear contributions are exactly
\[
 \frac{\alpha^3}{6}\langle h,{\cal W}_\alpha k\rangle
 \quad\hbox{and}\quad
 \frac{\alpha^3}{6}\langle h,{\cal D}_\alpha k\rangle .
 \tag{WQ54}
\]
Indeed \(9\alpha^5/36=\alpha^5/4\), while
\((\alpha^3/6)(3\alpha^2/2)=\alpha^5/4\).
This checks the unordered factor, the \(3/2\), and the noise identity term simultaneously.

## 10. Fixed sources, reading scope and remaining work

| Source object | Exact byte identity | Scope used here |
| --- | --- | --- |
| Own published cubic-boundary-extension.md at 074b34ab1cebc3184cfd507df86851f0e2837c99 | SHA256 e89224c39a582d2e88160604b25efddcf5535b6d6d3e9e80b73e1e723e98d411; blob 910a56868c377a7b703ca44ea9fa8c5c299e6457 | §2 directly reread, especially CP3, all-real-mesh block-to-power scalar, one law sequence and absence of body/plane covariance contacts. |
| Own published analytic-four-point-shape.md at 3a82d7c8b77aa04006ef700a4a708bc7219d0a7c | SHA256 10b95972f27d16601bd30eb6979bf45e7ea31ad06c600a574643f0c0fb172d39; blob 07d7f877d516caddc64304a0c5ff2853f8e9c58a | Own previously frozen mathematical text; §3 reread. AS16 supplies every separated point kernel along the same actual law, including coplanar configurations. The original analytic/rotation mechanisms remain attributed there to the fixed peer sources; they are not new claims of this note. |
| SL, sparse-plane-linear-observation.md | SHA256 5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19; blob 7fc53abfeee95250f5fd8c4670724ccffe7121cc | SL8–SL15 directly reread: exact reveal probabilities, actual joint law sequence and stable noise independent of the whole law. |
| SR scratch, sparse-row-norm.md | 7,422 bytes; SHA256 9d0953e2f6fe03123191a96d50dba31d52eaf14329c60e244cd9ebae3237df67; blob 62edd493f4c00dc80d825b5365f7bf39086c29e1 | Entire SR1–SR14 read, including a fresh read in this task. SR1–SR8 tail and all-moment consequence rederived. Tensor W/D source identities are additionally counted in WQ40. |
| NK scratch, normal-ordered-kernel-notes.md | 21,197 bytes; SHA256 772ae11f613ce91a855d49d1270bfa41aed8278474df0a5c53b322752753aa51; blob 93dc5cace74b63ef73d407937f148d9cff052f6f | Entire file read; the present proof uses NK23–NK24's four-cycle \(L^2\) budget and small-diagonal estimate, explicitly reread and reconstructed here. It does not claim a fresh full audit of the separate six-cycle proof. |
| BF scratch, disjoint-triple-fluctuation.md | 13,936 bytes; SHA256 768d94b5c2ebd0f3d1cabb51e2f2d708cfc30cbdd37dfe3bd56826972a28ec36; blob 3aa7e880c9148fdfe112f9d7b8dc88e742b7a7e8 | §1 BF1–BF7 directly read; WQ33 is a separately written degree-two proof of that finite covariance-counting mechanism. The sixth-cumulant application is outside this manuscript's proof. |
| Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.1–3.2, (3.6)–(3.7), (3.11) | [Primary source](https://arxiv.org/html/1912.07973v4#S3) | The finite switching normalization and four-point identity were directly opened and read during the preceding overlap proof. WQ26 imports only this finite, dimension-independent identity. Repeated labels for WQ27 are justified algebraically here. |

The pair overlap majorant and its mask count, the complete finite W/D lattice-mean residuals, and their continuum action normalization are the deductions supplied here. The degree-two fluctuation calculation shares the already frozen BF covariance mechanism; the Gaussian noise construction, separated kernel convergence and four-cycle bound retain their stated provenance.

WQ13 is a fixed-trial action result. It does not assert that all mask-adaptive optimal coefficients satisfy a pointwise bound or that their random normal equations already converge. The sixth-cumulant action, source blocks, inverse stability and continuum variational closure are separate required pieces for a complete cubic projection theorem. No original exponent premise, all-mesh fixed-power field limit, nonzero fourth amplitude, complete nonlinear boundary sufficiency or conformal Ward identity is proved by WQ13.


## Publication note

The preceding mathematical text is the reviewed frozen author object with only its opening status changed. Historical scratch paths and hashes identify the inputs used during derivation. The same-batch [continuous Gram](continuous-noisy-cubic-gram.md), [both cross actions](linear-cubic-cross-quadrature.md), [Wick/fourth actions](wick-fourth-action.md) and [trial-score passage](sparse-trial-score-stability.md) retain separate hypotheses and complete reviews. The full microscopic variational synthesis remains a separate result. No original fixed-power existence, strict non-Gaussian amplitude or conformal covariance is asserted here.
