# Quantitative pair-source IIC convergence on growing inner windows

Written 2026-10-06. In the actual critical free nearest-neighbor Ising model on \(\mathbb Z^3\), the current with one near source and one distant source approaches the root-current IIC on complete internal integer counts at an explicit rate. For every fixed \(0<\delta<1/12\),

\[
\sup_{\substack{1\le n\le\lfloor N^\delta\rfloor\\
x\in\Lambda_n,\ p\notin\Lambda_N}}
\operatorname{TV}\!\left(
\mu_{xp}|_{E(\Lambda_n)},\,
\mu_{x\infty}|_{E(\Lambda_n)}
\right)
\le C_\delta(\log N)^{-1/2}
\tag{1}
\]

for all sufficiently large \(N\). The IIC is the existing full-space current IIC. No new infinite-volume process is assumed.

The proof uses an exterior source switch that preserves both colors on the inner window, followed by an annular second-moment calculation. For this purely internal observation, it suffices that the distant source component of the switched second color avoid the inner window. The proof does not require all vacuum components to avoid the window, or the near-source current to avoid a remote exterior. Those stronger requirements in simultaneous inner/outer mixing are the source of a separate qualitative tail.

Combining (1) with the proved polynomial local density gives a further consequence for one distant port and root \(0\): on windows of radius \(n=\lfloor(\log N)^\zeta\rfloor\), \(0<\zeta<1/74\), the complete internal law also converges in \(\chi^2\), at rate \(C(\log N)^{37\zeta-1/2}\). These are local distributional estimates. They do not prove a first-order spatial derivative, a general odd-port rate, or a conformal-limit statement.

## 1. Model, notation, and the proved two-point input

All spin expectations refer to the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\), at \(J=\beta_c\), with zero field. Write

\[
G_{ab}=\langle\sigma_a\sigma_b\rangle,\qquad
\Lambda_n=[-n,n]^3\cap\mathbb Z^3.
\]

For a finite vertex set \(S\), \(E(S)\) denotes edges with both endpoints in \(S\). Currents always retain all nonnegative integer counts. The finite free laws are

\[
w_\Gamma(n)=\prod_{e\in E(\Gamma)}\frac{J_e^{n_e}}{n_e!},
\qquad
Z_A(\Gamma)=\sum_{\partial n=A}w_\Gamma(n),
\qquad
\mu_A^\Gamma(n)=\frac{w_\Gamma(n)\mathbf1_{\{\partial n=A\}}}{Z_A(\Gamma)}.
\tag{2}
\]

The graph used for finite arguments is connected and contains all specified sources and observed edges. All displayed source partitions are positive. The infinite laws \(\mu_{xp}\), \(\mu_0\), and \(\mu_{x\infty}\) are the already constructed full-space free-current laws and IIC. Total variation means \(\sup_{0\le F\le1}|\mu(F)-\nu(F)|\).

For every fixed \(0<\kappa<1/3\), [adaptive-spectral-regularity.md](../../../../../../../work/adaptive-spectral-regularity.md), equations (10)–(11), proves in this exact model

\[
\left|\frac{G(v\pm e_i)}{G(v)}-1\right|
\le C_\kappa\|v\|_\infty^{-\kappa},
\tag{3}
\]

\[
|\log G(v+h)-\log G(v)|
\le C_\kappa\|h\|_1\|v\|_\infty^{-\kappa},
\qquad \|h\|_1\le\|v\|_\infty/2.
\tag{4}
\]

Here \(v\ne0\); all applications below are at large separation.

The proof uses the positive axial spectrum for finite one-site and two-site transverse tests, MMS, and the established full-space envelopes \(c(1+|v|)^{-2}\le G(v)\le C(1+|v|)^{-1}\). It does not assume a pure power law or an anomalous exponent. In particular (3) is an already proved uniform relative estimate, not a consequence inferred from qualitative exterior mixing.

Choose scales with

\[
r\ge6n,\qquad M\ge2r,\qquad N\ge C_0M,
\qquad \epsilon=C_\kappa M N^{-\kappa}\le\epsilon_0,
\tag{5}
\]

where the fixed geometric constant \(C_0\) is large and \(\epsilon_0>0\) is small. Enlarging constants covers integer rounding. For \(p\notin\Lambda_N\) and \(v,w\in\Lambda_M\), summing (3) along a coordinate path inside \(\Lambda_M\) gives

\[
\left|\log\frac{G_{vp}}{G_{wp}}\right|
\le C_\kappa M N^{-\kappa}.
\tag{6}
\]

Every displacement from \(p\) along that path has norm at least \(N-M\), and the path has at most \(6M\) steps. Equivalently one may apply (4) after increasing \(C_0\). Thus all far-leg ratios occurring below are \(e^{O(\epsilon)}\), uniformly in the direction and distance of \(p\). No regular-scale assumption is placed on \(p\).

## 2. A finite source switch preserving the complete inner colors

Fix a finite graph \(\Gamma\), an inner set \(S\), and distinct vertices \(x,z,p\) with \(x\in S\) and \(z,p\notin S\). Put

\[
Q=\mu_{xp}^\Gamma\otimes\mu_0^\Gamma,\qquad
\gamma_z=\mu_{xz}^\Gamma\otimes\mu_{zp}^\Gamma,\qquad
a_z=\frac{Z_{xz}Z_{zp}}{Z_{xp}Z_0}
=\frac{G_{xz}^\Gamma G_{zp}^\Gamma}{G_{xp}^\Gamma}.
\tag{7}
\]

The first color is the one observed throughout. For the total \(\mathsf N=n_1+n_2\), define

\[
\mathcal E_z^S(\mathsf N)=
\left\{\exists k\le\mathsf N:
\operatorname{supp}k\subset E(\Gamma)\setminus E(S),\
\partial k=\{z,p\}\right\}.
\tag{8}
\]

Let \(Y_S\) retain both colors' complete counts on \(E(S)\), together with every total count \(\mathsf N_e\). It retains no individual exterior color. For every bounded function \(F(Y_S)\), the exact raw identity is

\[
Z_{xp}Z_0\,E_Q[\mathbf1_{\mathcal E_z^S}F(Y_S)]
=Z_{xz}Z_{zp}\,E_{\gamma_z}[\mathbf1_{\mathcal E_z^S}F(Y_S)].
\tag{9}
\]

To prove it, fix a finite total multigraph with its strands labeled. On \(\mathcal E_z^S\), choose a feasible strand subset from the labeled total alone and exchange its colors. The boundary \(\{z,p\}\) changes the color sources from \((xp,0)\) to \((xz,zp)\). Every exchanged strand is outside \(E(S)\), so each individual color count on \(E(S)\) stays unchanged. The total stays unchanged everywhere. The same chosen subset gives the inverse map.

For fixed total counts, each labeled coloring has the common weight \(\prod_e J_e^{\mathsf N_e}/\mathsf N_e!\). Counting color assignments recovers \(w_\Gamma(n_1)w_\Gamma(n_2)\), including all factorials. This proves (9). In particular the identity preserves arbitrary bounded observables of the complete first color inside \(S\), not just parity or support observables.

Under either law in (7), the total has source set \(xp\). If (8) holds, \(\mathsf N-k\) has source set \(xz\), so it contains an \(x\)-to-\(z\) path. Consequently

\[
\mathcal E_z^S\subset I_z:=\{x\leftrightarrow z\text{ in }\mathsf N\}.
\tag{10}
\]

Ordinary switching without a restriction gives

\[
Q(I_z)=a_z.
\tag{11}
\]

Under \(\gamma_z\), the second color has exactly the sources \(z,p\). If its source component avoids \(S\), the part of that color on this component supplies a subcurrent in (8). Other components of either color may intersect \(S\). Hence

\[
\gamma_z((\mathcal E_z^S)^c)
\le\mu_{zp}^\Gamma(C_z\cap S\ne\varnothing).
\tag{12}
\]

Only the distinguished source component is involved in this sufficient condition. No vacuum-component crossing event is introduced.

## 3. A common submeasure for an annular insertion

Take finite, pairwise disjoint marker sets \(\mathcal A_1,\ldots,\mathcal A_L\) outside \(S\cup\{p\}\). For this entire section use one and the same law \(Q=\mu_{xp}^\Gamma\otimes\mu_0^\Gamma\), and set

\[
A_k=\sum_{z\in\mathcal A_k}a_z,\qquad
U_k=\frac1{A_k}\sum_{z\in\mathcal A_k}\mathbf1_{I_z},
\qquad
U=\frac1L\sum_{k=1}^L U_k.
\tag{13}
\]

Equation (11) gives \(E_QU_k=E_QU=1\). Define the probability measure \(Q_U=UQ\) on the observation \(Y_S\), and the mixture

\[
\lambda=\sum_{k=1}^L\sum_{z\in\mathcal A_k}
w_z\,\mathcal L_{\gamma_z}(Y_S),
\qquad
w_z=\frac{a_z}{LA_k}.
\tag{14}
\]

Each \(z\) has a unique marker-set index. The \(w_z\)'s sum to one. By (9)–(10), the two probability measures have the common submeasure

\[
\begin{aligned}
\zeta(dY_S)
&=\sum_{k,z\in\mathcal A_k}
\frac{Q(\mathbf1_{\mathcal E_z^S}\,dY_S)}{LA_k}\\
&=\sum_{k,z\in\mathcal A_k}
w_z\,\gamma_z(\mathbf1_{\mathcal E_z^S}\,dY_S).
\end{aligned}
\tag{15}
\]

The missing mass is the same on both sides:

\[
1-\zeta(1)=
\rho:=\sum_{k,z\in\mathcal A_k}
w_z\gamma_z((\mathcal E_z^S)^c).
\tag{16}
\]

Thus \(\operatorname{TV}(Q_U|_{Y_S},\lambda)\le\rho\). For \(0\le F\le1\) depending only on the first color inside \(S\), independence of the colors under each \(\gamma_z\) gives

\[
\lambda(F)=\sum_{k,z\in\mathcal A_k}w_z\,\mu_{xz}^\Gamma(F).
\tag{17}
\]

Moreover,

\[
|E_Q[UF]-E_QF|
=|\operatorname{Cov}_Q(U,F)|
\le\tfrac12\sqrt{\operatorname{Var}_Q U}.
\]

Combining these facts proves the finite full-count inequality

\[
\boxed{
\operatorname{TV}\!\left(
\mu_{xp}^\Gamma|_{E(S)},\
\sum_{k,z\in\mathcal A_k}w_z\mu_{xz}^\Gamma|_{E(S)}
\right)
\le\tfrac12\sqrt{\operatorname{Var}_Q U}+\rho.
}
\tag{18}
\]

No comparison of differently colored observables has been made: the observed color is first on both sides of every inner switch. The variable \(U\) and all of its moments in (18) belong to the single law \(Q\) in (7).

### 3.1 A pure-spin upper bound on the missing mass

Let \(S=\Lambda_n\), with all markers at distance at least \(r\) from the origin. A path from a marker \(z\) into \(S\) first hits \(B_n=\partial\Lambda_n\). Adding an independent vacuum current and then applying ordinary switching gives, at finite volume,

\[
\begin{aligned}
\mu_{zp}^\Gamma(C_z\cap\Lambda_n\ne\varnothing)
&\le\sum_{y\in B_n}Q_\Gamma^{zp,0}(z\leftrightarrow y)\\
&=\sum_{y\in B_n}
\frac{G_{zy}^\Gamma G_{yp}^\Gamma}{G_{zp}^\Gamma}.
\end{aligned}
\tag{19}
\]

All terms on the final line are spin correlations with positive full-graph denominators. In the critical full-space coefficients, (6) bounds \(G_{yp}/G_{zp}\) by a fixed constant. The infrared bound gives \(G_{zy}\le C/(r-n)\), and \(|B_n|=24n^2+2\). Since the weights in (16) sum to one, the limiting spin upper bound for that missing mass is

\[
\rho\le C\frac{n^2}{r-n}\le C'\frac{n^2}{r}.
\tag{20}
\]

The last notation records the bound used after exhaustion, as made explicit in §6. No limit of the global component event in (19) is needed. The far denominator \(G_{zp}\) is controlled through its relative ratio, and no factor \(g_*(M)^{-1}\) appears.

## 4. The finite two-hit inequality used for the second moment

For distinct \(x,p,z,z'\) in a finite ferromagnetic zero-field graph,

\[
\boxed{
Q_\Gamma^{xp,0}(I_zI_{z'})
\le
\frac{
G_{xz}G_{zz'}G_{z'p}
+G_{xz'}G_{z'z}G_{zp}}
{G_{xp}}.
}
\tag{21}
\]

This is [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition A.3, equation (A.11). Its finite-graph mechanism is recalled here to specify the exact source normalization and the needed scope.

Switching \(x\leftrightarrow z\) first gives

\[
Q^{xp,0}(I_zI_{z'})
=\frac{G_{xz}G_{zp}}{G_{xp}}\,
Q^{xz,zp}(z\leftrightarrow z').
\tag{22}
\]

The following elementary pair-source gain bound suffices:

\[
Q^{xz,zp}(z\leftrightarrow z')
\le Q^{xz,0}(z\leftrightarrow z')
   +Q^{0,zp}(z\leftrightarrow z')
   -Q^{0,0}(z\leftrightarrow z').
\tag{23}
\]

For completeness, compare the component \(C_{z'}=T\) while it avoids \(z\). Replacing the first vacuum color in \(Q^{0,zp}\) by a first \(xz\)-current multiplies the probability of each such closed component record by \(G_{xz}^{\Gamma\setminus T}/G_{xz}^{\Gamma}\). If \(x\in T\), the new probability is zero and the ratio is defined to be zero. The inside currents on every compatible record are vacuum, and all crossing counts are zero, so this factor follows from the exterior raw partitions.

The corresponding increase in \(z\)-hit probability is therefore

\[
\sum_{\substack{T\ni z'\\z\notin T}}
Q^{0,zp}(C_{z'}=T)
\left(1-\frac{G_{xz}^{\Gamma\setminus T}}{G_{xz}^{\Gamma}}\right).
\tag{24}
\]

Every summand is nonnegative by GKS domain monotonicity. The ratio of the first record probability in (24) to its \(Q^{0,0}\) counterpart is \(G_{zp}^{\Gamma\setminus T}/G_{zp}^{\Gamma}\le1\), with the same zero convention if a source is deleted. Replacing that ratio by one bounds (24) by

\[
Q^{xz,0}(z\leftrightarrow z')
-Q^{0,0}(z\leftrightarrow z'),
\]

which proves (23). This component calculation includes records containing \(x\); their contribution in (24) has factor one. It requires no FKG property of current occupations.

Apply ordinary switching to the first two terms on the right of (23), drop the nonnegative subtracted term, and multiply by the prefactor in (22). The result is exactly (21). If \(z=z'\), the one-hit identity gives \(Q(I_z^2)=a_z\), whereas the displayed right side of (21), interpreted with \(G_{zz}=1\), is \(2a_z\). Thus the same upper bound is valid for the repeated-marker terms used below.

## 5. Full regular annuli and the modified concentration estimate

Fix \(\gamma>2\). Use the regular scales of [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Definition 5.2 and Theorem 5.3. Its numbering is used here: P1 is comparability on the regular annulus, P2 is its relative gradient estimate, P3 is susceptibility growth, and P4 gives a factor-two decrease across sufficiently separated radii.

Choose \(L\) regular dyadic radii

\[
r\le R_1<\cdots<R_L\le M/2,
\qquad R_{k+1}\ge C_{\mathrm{sep}}R_k,
\tag{25}
\]

with a fixed sufficiently large \(C_{\mathrm{sep}}\). Set

\[
\mathcal A_k=\operatorname{Ann}(R_k,2R_k),\qquad
g_k=G(0,R_ke_1).
\tag{26}
\]

These are the full annuli, common to every \(p\). They are not being identified with Panis's far-endpoint-dependent admissible sets. The weaker far-leg estimate (6), with its retained error \(\epsilon\), is used instead.

For the critical infinite-volume coefficients,

\[
a_z=\frac{G_{xz}G_{zp}}{G_{xp}}
=G_{xz}e^{O(\epsilon)},
\qquad
A_k\asymp R_k^3g_k.
\tag{27}
\]

The constants are uniform over \(x\in\Lambda_n\). P1 applies to \(z-x\) because \(r\ge6n\).

For precise bookkeeping, let \(B(z,z')\) be the right side of (21), including the repeated-marker interpretation, evaluated in these critical spin coefficients, and put

\[
b_{kl}=\frac1{A_kA_l}
\sum_{\substack{z\in\mathcal A_k\\z'\in\mathcal A_l}}B(z,z').
\tag{27a}
\]

The finite-graph versions satisfy \(E_{Q^\Gamma}[U_k^\Gamma U_l^\Gamma]\le b_{kl}^\Gamma\), with all normalizers taken in that same graph. Each \(b_{kl}^\Gamma\) converges to (27a). Thus only pure-spin bounds are needed in this section; no regularity of finite boxes or convergence of global connectivity events is presumed.

### 5.1 Ordered distinct scales

For \(k<l\), \(z\in\mathcal A_k\), and \(z'\in\mathcal A_l\), divide (21) by \(a_za_{z'}\). Its two terms are exactly

\[
\frac{G_{xp}}{G_{zp}}\frac{G_{zz'}}{G_{xz'}}
\quad\text{and}\quad
\frac{G_{xp}}{G_{z'p}}\frac{G_{zz'}}{G_{xz}}.
\tag{28}
\]

The first far ratio is \(e^{O(\epsilon)}\), and P2 on the outer regular annulus gives \(G_{zz'}/G_{xz'}\le1+CR_k/R_l\). The other far ratio is also \(e^{O(\epsilon)}\), while P1 gives \(G_{zz'}/G_{xz}\le Cg_l/g_k\). Therefore

\[
b_{kl}
\le 1+C\left(\epsilon+\frac{R_k}{R_l}+\frac{g_l}{g_k}\right).
\tag{29}
\]

P4 must be applied in the retained order of the regular scales. With \(C_{\mathrm{sep}}\) fixed as above,

\[
g_{k+1}\le\tfrac12g_k,\qquad
\sum_{k<l}\frac{g_l}{g_k}\le L,\qquad
\sum_{k<l}\frac{R_k}{R_l}\le CL.
\tag{30}
\]

These are sums in the selected scale indices, not in consecutive unfiltered dyadic indices.

### 5.2 The same-scale terms

For \(z,z'\in\mathcal A_k\), (21), P1, and the uniformly bounded far-leg ratios yield

\[
B(z,z')\le C G_{zz'}a_{z'}.
\tag{31}
\]

The repeated-marker case is included as explained after (24). Also,

\[
\sum_{z\in\mathcal A_k}G_{zz'}\le\chi_{4R_k}
\le C R_k^3g_k\le C'A_k.
\tag{32}
\]

To verify the middle inequality, P3 bounds \(\chi_{R_k}\) by a constant times \(\chi_{2R_k}-\chi_{R_k}\). P1 bounds this annular sum by \(CR_k^3g_k\), and likewise bounds the added annulus between \(R_k\) and \(4R_k\). Both are covered by the regularity interval \(\operatorname{Ann}(R_k/2,8R_k)\). Summing (31) and using (32) proves

\[
b_{kk}\le C.
\tag{33}
\]

### 5.3 One-law concentration and the common local mixture

Since \(E_{Q^\Gamma}U^\Gamma=1\) in every finite graph, convergence of the spin coefficients, the ordered-scale bounds (29)–(30), and the diagonal bound (33) give

\[
\boxed{
\limsup_{\Gamma\uparrow\mathbb Z^3}
\operatorname{Var}_{Q^\Gamma}U^\Gamma
\le C\left(\frac1L+\epsilon\right).
}
\tag{34}
\]

Indeed, the constant one in (29) contributes \(L(L-1)/L^2\); the diagonal and the two geometric sums cost \(C/L\), and the far-leg error costs \(C\epsilon\). No independence of marker hits or fourth moment is used.

Let

\[
\mathcal M_x^{r,M}
=\frac1L\sum_{k=1}^L
\sum_{z\in\mathcal A_k}
\frac{G_{xz}}{\sum_{v\in\mathcal A_k}G_{xv}}\,
\mu_{xz}|_{E(\Lambda_n)}.
\tag{35}
\]

This is a probability measure on the complete internal count configurations, and it is independent of \(p\). The actual mixture weights in (14) can be written

\[
w_z
=\frac{G_{xz}G_{zp}}
       {L\sum_{v\in\mathcal A_k}G_{xv}G_{vp}}.
\tag{36}
\]

The common \(G_{xp}\) has canceled exactly. Equations (6) and (36) show that these weights differ from those in (35) by relative \(O(\epsilon)\), hence their total variation is at most \(C\epsilon\). Keeping this error and combining (18), (20), and (34) gives, after the justified exhaustion,

\[
\operatorname{TV}\!\left(
\mu_{xp}|_{E(\Lambda_n)},\,\mathcal M_x^{r,M}
\right)
\le
C\left[
L^{-1/2}+\epsilon^{1/2}+\frac{n^2}{r}+\epsilon
\right].
\tag{37}
\]

Because \(\epsilon\le\epsilon_0\le1\), the last term can be absorbed into \(\epsilon^{1/2}\).

## 6. Finite-volume passage and the IIC comparison

Here is the order of limits needed for (37). First fix \(n,r,M,N,x,p\) and all marker sets using the critical infinite-volume regular scales. Exhaust \(\mathbb Z^3\) by finite free boxes \(\Gamma\). In each box define \(a_z^\Gamma,A_k^\Gamma,U^\Gamma\), and \(w_z^\Gamma\) with that box's own spin correlations. Then \(E_{Q^\Gamma}U^\Gamma=1\) exactly, and (18) is a finite probability inequality.

Every weight and its positive denominator converges. Bound each finite two-hit moment by (21) with finite spin coefficients. Their finite collection converges to the coefficients in §5, which prove

\[
\limsup_{\Gamma\uparrow\mathbb Z^3}
\operatorname{Var}_{Q^\Gamma}U^\Gamma
\le C(L^{-1}+\epsilon).
\tag{38}
\]

Likewise, use the final pure-spin expression of (19) in each finite graph before taking the limit. It proves

\[
\limsup_{\Gamma\uparrow\mathbb Z^3}\rho^\Gamma
\le Cn^2/r.
\tag{39}
\]

This reasoning asserts no convergence of an unrestricted global two-color connectivity event or of a source-component record. Finite component records were used only to prove finite identities and inequalities.

The passage retains complete integer counts. On any fixed edge set \(D\), condition on a parity vector \(\eta\) with positive mass. The exterior source constraint depends only on \(\partial\eta\), so the conditional distribution of the counts on \(D\) is the product kernel

\[
\prod_{e\in D}
\frac{J_e^{n_e}/n_e!}{s_{\eta_e}(J_e)}
\mathbf1_{\{n_e\bmod2=\eta_e\}},
\qquad
s_0(J)=\cosh J,\quad s_1(J)=\sinh J.
\tag{39a}
\]

This kernel is independent of the source set and finite volume. Its parity supports are disjoint. Thus local full-count TV equals the TV of the finite parity vectors, whose probabilities converge under the existing local current limits. The marker mixture is finite. Equations (18), (38), and (39) therefore pass to the complete local laws and prove (37). There is no truncation of integer counts.

Next keep \(n,r,M,x\), and the selected annuli fixed, and let a second far endpoint \(q\) tend to infinity. Equation (6) then has error tending to zero. The established local IIC limit is \(\mu_{xq}\to\mu_{x\infty}\), independently of the direction of \(q\). Applying (37) to this endpoint and taking its limit yields

\[
\operatorname{TV}\!\left(
\mu_{x\infty}|_{E(\Lambda_n)},\,\mathcal M_x^{r,M}
\right)
\le C\left[L^{-1/2}+\frac{n^2}{r}\right].
\tag{40}
\]

One can take the limit event by event and then take the supremum; the bound is independent of the local event. The common mixture (35) is fixed during this passage.

Finally, use the triangle inequality with (37) and (40). We obtain the quantitative intermediate-scale statement

\[
\boxed{
\sup_{\substack{x\in\Lambda_n\\p\notin\Lambda_N}}
\operatorname{TV}\!\left(
\mu_{xp}|_{E(\Lambda_n)},\,
\mu_{x\infty}|_{E(\Lambda_n)}
\right)
\le C_{\kappa,\gamma}
\left[
L^{-1/2}+(M N^{-\kappa})^{1/2}+\frac{n^2}{r}
\right].
}
\tag{41}
\]

All constants are independent of the sites and scales satisfying the stated conditions. The intermediate parameters and marker sets can be chosen anew for each \(N\); they were held fixed only during each finite-box exhaustion and the auxiliary \(q\to\infty\) limit.

## 7. Choosing growing observation windows

Panis Theorem 5.3 states that for every fixed \(\gamma>2\), at criticality there are at least \(c_\gamma\log(M/r)\) regular scales between \(r\) and \(M/2\), provided

\[
r^\gamma\le M/2.
\tag{42}
\]

Passing to a subset with the fixed separation in (25) loses only a constant fraction of that number, by grouping dyadic indices into bounded-length blocks. Thus for sufficiently large scale ratio,

\[
L\ge c'_\gamma\log(M/r).
\tag{43}
\]

The theorem is uniform in the starting radius \(r\); it does not require that \(r\) stay fixed while \(M\) grows. Its constants and regularity parameters may depend on the fixed choice of \(\gamma\).

Let \(0<\delta<1/12\). Choose fixed parameters

\[
0<\kappa<1/3,\qquad \gamma>2,\qquad
2\delta<\alpha,\qquad
\gamma\alpha<\beta<\kappa.
\tag{44}
\]

Such parameters exist: choose \(4\delta<\kappa<1/3\), then \(2<\gamma<\kappa/(2\delta)\), then \(2\delta<\alpha<\kappa/\gamma\), and finally \(\gamma\alpha<\beta<\kappa\). Set

\[
1\le n\le\lfloor N^\delta\rfloor,\qquad
r=\lceil N^\alpha\rceil,\qquad
M=\lfloor N^\beta\rfloor.
\tag{45}
\]

For large \(N\), all geometric conditions (5), the regular-scale condition (42), and the small-error condition hold. The three terms in (41) are bounded by

\[
C(\log N)^{-1/2},\qquad
C N^{-(\kappa-\beta)/2},\qquad
C N^{2\delta-\alpha},
\tag{46}
\]

respectively. The latter two decay polynomially, so (1) follows. The restriction \(\delta<1/12\) comes from \(\delta<\kappa/(2\gamma)\), with \(\kappa<1/3\) and \(\gamma>2\). The endpoint is not asserted.

This rate controls the full single source-color distribution in a growing window. It is different from the earlier comparison of a remote even-source current to vacuum, and from moving the near root while observing the full exterior.

## 8. A one-port \(\chi^2\) consequence on logarithmic windows

For this section fix the root \(x=0\). The proved polynomial density in [finite-cube-reflection-polynomial-density.md](../../../../../../../work/finite-cube-reflection-polynomial-density.md), equations (26)–(29), gives

\[
0\le
\frac{d(\mu_{0p}|_{E(\Lambda_n)})}
     {d(\mu_{0\infty}|_{E(\Lambda_n)})}
\le Cn^{37},
\qquad p\notin\Lambda_n.
\tag{47}
\]

The density is exactly a boundary-parity function, and both TV and \(\chi^2\) equal those of the boundary-parity laws. For any probability density \(0\le L\le K\) with \(EL=1\), writing \(X=L-1\) gives \(EX_+=EX_-=\operatorname{TV}\) and \(X^2\le(K-1)X_++X_-\). Hence

\[
\chi^2\le K\operatorname{TV}.
\tag{48}
\]

Choose

\[
n=\max\{1,\lfloor(\log N)^\zeta\rfloor\},
\qquad 0<\zeta<1/74.
\tag{49}
\]

For any fixed \(\delta\in(0,1/12)\), this window is eventually contained in \(\Lambda_{\lfloor N^\delta\rfloor}\). The uniform estimate (1), or restriction of its larger-window comparison, and (47)–(48) therefore prove

\[
\boxed{
\sup_{p\notin\Lambda_N}
\chi^2\!\left(
\mu_{0p}|_{E(\Lambda_n)}
\ \Vert\
\mu_{0\infty}|_{E(\Lambda_n)}
\right)
\le C_\zeta(\log N)^{37\zeta-1/2}
\longrightarrow0.
}
\tag{50}
\]

Only the \(k=1\) specialization of the polynomial density is used. The \(\chi^2\) direction in (50) is the finite-source law relative to the IIC. The statement concerns the complete internal counts; the full infinite laws have different source parities and are not compared by a global density.

## 9. The remaining odd-source and signed-response gaps

The proof observes only the inner color. For a simultaneous inner event and an arbitrary remote exterior event, preserving the latter would impose additional switching constraints. Equations (8)–(20) do not estimate that enlarged failure event. In particular this note gives no quantitative replacement for the joint inner/outer modulus \(\mathfrak c_n(R)\) in the existing odd-source argument.

For a fixed odd number \(k\) of distant ports, that argument retains the bound, for \(n+1\le R<N\),

\[
\begin{aligned}
\eta_k(n,N)
\le{}&
C_\kappa R^2\binom{k}{2}(N-R)^{-\kappa}
+C_\kappa k n^2\binom{k-1}{2}(N-n)^{-\kappa}\\
&+k\mathfrak c_n(R)+\eta_1(n,N).
\end{aligned}
\tag{51}
\]

Here \(\eta_1(n,N)\) is the pair-local IIC modulus now controlled by (41), while \(\mathfrak c_n(R)\) is still separate. Its presence is required to decouple a local first-color event from the inverse exterior multiplicity used to recover the odd-source law. Replacing that joint modulus by (1) would be unjustified. Thus neither (1) nor (50) is being stated for arbitrary fixed odd \(k\).

The existing exterior-root annular comparison also keeps its return term \(\rho_M(R)/g_*(M)\). Its reduction to a vacuum two-current tail costs \(g_*(M)^{-3}\) in total, as recorded in source-normalized-return-flux (17). Nothing in this purely internal switch supplies a new rate for that return probability.

Finally, applying the boundary-parity signed response identity would still require a sufficiently strong product of the IIC exterior score variance and the growing-window density fluctuation after division by the mesh squared. A logarithmic local distributional rate proves no such mesh-first-order estimate. No derivative of a limiting field, conservation law, trace cancellation, or conformal covariance is inferred here.

## 10. Sources, exact dependency objects, and collaboration

The primary finite two-hit inequality was read in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Appendix A.2, Proposition A.3 and its complete proof (A.10)–(A.16). The second-moment calculation was also checked against Proposition 6.6, (6.24)–(6.30). It is the two-hit statement that is used; the source explicitly does not prove the analogous general higher-hit inequality.

[Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Definition 5.2 and Theorem 5.3, were reopened to verify the regularity properties and the uniform condition \(r^\gamma\le M/2\) for fixed \(\gamma>2\). Theorem 3.1 supplies the existing local IIC limit; this note uses only that limit after obtaining the finite, quantitative comparison. Panis's simultaneous inner/outer conclusion remains a different input. The dimension-four quantitative crossing estimates in ADC are not used.

The relative-gradient dependency is the actual three-dimensional theorem in adaptive-spectral-regularity (10)–(11), with its complete independent review. The current source normalization and exterior-restricted color exchanges are also the finite mechanisms already audited in the local odd-channel and quadratic-annular notes. Here the restriction is imposed only at the inner window, and the marker sets are full regular annuli, with the far-leg error explicitly retained.

| Dependency | SHA256 | Git blob |
| --- | --- | --- |
| adaptive-spectral-regularity.md | 3c101f452617fae515af5e563d0fab9644ecd86e3ce06bf9c389274329fee60d | 7680484a096691cdb42b0691ca1bca5cd16af385 |
| review-adaptive-spectral-regularity.md | 7d17fd237d888bced6d67286d87bcf00bf3a57791e3de0b8d28ae0471a4923d6 | 8c5943e9d6280db9946f2c7075d22d9741fc00b3 |
| quadratic-annular-source-comparison.md | 1d583e82a901b530d883d7ed09029d4cf89e26f8415f766051d39569541a6f0c | 69250e88477e475c0659aa22615b92fb5910a8e0 |
| local-odd-cluster-source-channel.md | d471cd3cdd87995d01569e0925fd86a5050f2f981064b744377c7fbdf4aa187c | 41eafa7271c43aad16f3ea91eda8871e404ea3f0 |
| finite-cube-reflection-polynomial-density.md | c48a86760f64fcbbb3665d8a6b24c196fdd825c22cd2726ccdac0f853a106f03 | 08c2cbf173a99bbccb694732d1fc05f3263b3185 |

The last dependency is published at commit 9996b6f663059cc14f1e9d1d6adf0dee2839449c; its complete author proof and separate review were already accepted. I read the precise density and divergence statements used in §8 without presenting a third complete audit of its reflection proof.

The root investigator independently reconstructed the local restricted switch, common submeasure, second-moment calculation, scale selection, and finite-volume passage before this draft. The source-multiplicity investigator independently checked the inner color preservation, the missing-mass bound, the full-annulus two-hit estimate, and the parameter range, and is assigned the subsequent complete review. These targeted collaborative checks are disclosed; the present file is the author proof and is not external certification. No mathematical code, numerical sampling, or finite-graph enumeration was run. All previous frozen proof and review files remain unchanged.
