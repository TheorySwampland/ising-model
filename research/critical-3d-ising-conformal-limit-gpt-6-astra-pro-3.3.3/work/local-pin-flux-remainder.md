# Local pinning and the remaining flux operator

Written 2026-10-06. The exact singleton-product transport inequality gives a positive local part of the fourth-cumulant remainder in [free-boundary-flux-differential-operator.md](free-boundary-flux-differential-operator.md). Subtracting this part leaves an entrywise nonnegative operator whose columns are sums of covariances with one spin fixed to \(+1\). This note proves that, on a free nearest-neighbor cube, its Perron eigenvalue is comparable to that of the original propagation operator.

More precisely, fix any \(\beta>0\), put \(t=\tanh\beta\), and let \(S=\Lambda_R\subset\mathbb Z^3\), with integer \(R\ge1\). Write \(C_{ab}=\langle\sigma_a\sigma_b\rangle_{S,\beta}^{\mathrm{free}}\), let \(A\) be the adjacency matrix of the induced cube, and set

\[
s_y=\sum_{x\sim_S y}C_{xy},
\qquad D_s=\operatorname{diag}(s_y),
\qquad \widetilde T=C(A-D_s).
\tag{1}
\]

Then

\[
\boxed{
\frac{\gamma_\beta}{3}\rho(CA)
\le \rho(\widetilde T)\le\rho(CA),
\qquad
\gamma_\beta
=\exp\!\left[-12\beta-72\beta(\tanh\beta)^{-4}\right]>0.
}
\tag{2}
\]

The constants do not depend on the radius. The estimate holds before any infinite-volume or critical limit. At \(\beta=\beta_c\), the already established interval \(cR\le\rho(CA)\le CR^2\) therefore applies also to \(\rho(\widetilde T)\), up to constants. This does not identify either eigenvalue with the Coulomb majorant's \(R^2\) scale.

All matrix inequalities in the proof below are entrywise unless explicitly stated otherwise. No positive-semidefinite order for the new remainder and no \(M\)-matrix property are used.

## 1. The exact derivative and the local star contribution

Keep the four marked occurrences in the zero-field cumulant

\[
U_4(a,u,x,y)
=\langle\sigma_a\sigma_u\sigma_x\sigma_y\rangle
-C_{au}C_{xy}-C_{ax}C_{uy}-C_{ay}C_{ux}.
\tag{3}
\]

The three subtractions remain present when labels coincide. In particular \(C_{aa}=1\). Define

\[
\mathcal R_{au}
=-\sum_{\{x,y\}\in E(S)}U_4(a,u,x,y),
\tag{4}
\]

where each undirected edge occurs once. Differentiating all internal couplings \(J_{xy}=\beta\) gives

\[
\frac{d}{d\beta}C_{au}
=\sum_{\{x,y\}\in E(S)}
\left[C_{ax}C_{uy}+C_{ay}C_{ux}+U_4(a,u,x,y)\right].
\]

Since the adjacency matrix contains both orientations of an undirected edge, the two product terms sum to \(CAC\), with no further factor two:

\[
C'=CAC-\mathcal R.
\tag{5}
\]

For an odd list of occurrences \(P\), recall the pairing defect

\[
D(a;P)
=\sum_{p\in P} C_{ap}
\left\langle\sigma_{P\setminus p}\right\rangle
-\left\langle\sigma_a\sigma_P\right\rangle.
\]

Theorem 1 of [exact-singleton-product-transport.md](exact-singleton-product-transport.md) proves \(D(a;P)\ge C_{ab}D(b;P)\) for every finite ferromagnetic zero-field graph, including repeated port occurrences and roots that are themselves ports.

Apply this theorem to the three-occurrence list \(P=(u,x,y)\), with transported root \(b=x\). Direct cancellation of the occurrence \(x\) gives

\[
\begin{aligned}
D(x;[u,x,y])
&=C_{xu}C_{xy}+C_{xx}C_{uy}
  +C_{xy}C_{ux}
  -\langle\sigma_x\sigma_u\sigma_x\sigma_y\rangle\\
&=2C_{ux}C_{xy}.
\end{aligned}
\]

Using \(D(a;[u,x,y])=-U_4(a,u,x,y)\), we obtain, including all coincidences of \(a,u\) with the edge endpoints,

\[
-U_4(a,u,x,y)\ge2C_{ax}C_{ux}C_{xy}.
\]

Transport to \(y\) gives the analogous lower bound with \(x\) and \(y\) interchanged. Averaging the two valid lower bounds yields

\[
\boxed{
-U_4(a,u,x,y)
\ge C_{xy}\left(C_{ax}C_{ux}+C_{ay}C_{uy}\right).
}
\tag{6}
\]

Sum over undirected edges. The term attached to a vertex \(v\) receives exactly the coefficient \(s_v=\sum_{z\sim_S v}C_{vz}\). Consequently

\[
\boxed{
\mathcal R\ge CD_sC,\qquad
\mathcal R^{\mathrm{rem}}:=\mathcal R-CD_sC\ge0.
}
\tag{7}
\]

This is an entrywise matrix inequality, not merely an inequality after testing against a nonnegative boundary profile. It uses the repeated-occurrence extension of transport at the step where \(x\) or \(y\) is both a root and a marked port.

Let \(d_z\) be the number of nearest neighbors of \(z\in S\) outside \(S\), and let the flux vector be

\[
\varphi=tCd.
\]

Since \(d\) is fixed as \(\beta\) varies, (5)–(7) give the two exact identities

\[
\boxed{
C'=\widetilde T C-\mathcal R^{\mathrm{rem}},
\qquad
\varphi'
=\frac{t'}t\varphi+\widetilde T\varphi
-t\mathcal R^{\mathrm{rem}}d.
}
\tag{8}
\]

In particular the final vector subtracted in (8) is entrywise nonnegative. It has not been discarded from the exact equation.

## 2. The corrected operator consists of conditional covariances

For a fixed \(y\in S\), conditioning the original zero-field law on \(\sigma_y=+1\) gives an Ising model on

\[
S_y=S\setminus\{y\}
\]

with its original internal couplings \(\beta\) and nonnegative fields

\[
h_z=\beta\,\mathbf1_{\{z\sim_S y\}},
\qquad \sum_{z\in S_y}h_z\le6\beta.
\tag{9}
\]

Global spin-flip symmetry in the original model gives, for \(a,x\ne y\),

\[
\langle\sigma_a\rangle_{\sigma_y=+}=C_{ay},
\qquad
\langle\sigma_a\sigma_x\rangle_{\sigma_y=+}=C_{ax}.
\]

Therefore

\[
\boxed{
\widetilde T_{ay}
=\sum_{x\sim_S y}\left(C_{ax}-C_{ay}C_{xy}\right)
=\sum_{x\sim_S y}
\operatorname{Cov}_{\sigma_y=+}(\sigma_a,\sigma_x),
\quad a\ne y.
}
\tag{10}
\]

These covariances are nonnegative by GKS, and

\[
\widetilde T_{yy}
=s_y-C_{yy}s_y=0.
\tag{11}
\]

Thus \(\widetilde T\ge0\), even though the factor \(A-D_s\) in (1) has negative diagonal entries. The conditional law in (10) depends on the column \(y\); no single common pinned law is being assigned to every column. The case \(a=x\), which occurs in (10) when \(a\) is a neighbor of \(y\), is a conditional variance and is included.

## 3. A finite-field covariance lower bound with both current normalizers

We need a uniform quantitative version of the positivity in (10). Let \(F\) be any finite ferromagnetic zero-field graph and add finite fields \(h_z\ge0\). Denote by \(G^F_{ab}\) its zero-field two-point function before the fields are added.

Introduce one new ghost vertex \(g\), with edges of coupling \(h_z\) to \(z\in F\), and write \(\widehat F\) for the enlarged zero-field graph. Use complete integer-current weights and partitions

\[
w_K(n)=\prod_{e\in E(K)}\frac{J_e^{n_e}}{n_e!},
\qquad
Z_A(K)=\sum_{\partial n=A}w_K(n).
\]

Conditioning the ghost spin to \(+1\) realizes the physical field model. Even moments on \(F\) agree with the corresponding zero-field moments on \(\widehat F\), and \(\langle\sigma_a\rangle_h=G^{\widehat F}_{ag}\). Ordinary switching consequently gives the exact identity

\[
\boxed{
\operatorname{Cov}_h(\sigma_a,\sigma_b)
=\frac{1}{Z_\varnothing(\widehat F)^2}
\sum_{\substack{\partial n_1=\{a\}\triangle\{b\}\\
                 \partial n_2=\varnothing}}
w_{\widehat F}(n_1)w_{\widehat F}(n_2)
\mathbf1_{\{a\nleftrightarrow g\text{ in }n_1+n_2\}}.
}
\tag{12}
\]

For distinct \(a,b\), the unrestricted sum is \(Z_{\{a,b\}}(\widehat F)Z_\varnothing(\widehat F)\). Its part on \(a\leftrightarrow g\) is \(Z_{\{a,g\}}(\widehat F)Z_{\{b,g\}}(\widehat F)\), by switching; the source pair \(a,b\) ensures that connecting \(a\) or \(b\) to the ghost is the same event in this sum. Their difference is precisely the covariance numerator.

If \(a=b\), the first current in (12) is also sourceless. The standard vacuum switching identity gives

\[
Z_\varnothing(\widehat F)^2
Q_{\widehat F}^{0,0}(a\leftrightarrow g)
=Z_{\{a,g\}}(\widehat F)^2,
\]

so (12) equals \(1-\langle\sigma_a\rangle_h^2\), as required. Here \(Q^{0,0}\) is the law of two independent normalized vacuum currents. Thus the variance case is not obtained by applying a distinct-source statement without adjustment.

Restrict the nonnegative sum in (12) to configurations in which every ghost edge has count zero in both colors. On this restriction the avoidance event is automatic. The remaining raw sum is exactly

\[
Z_{\{a\}\triangle\{b\}}(F)\,Z_\varnothing(F)
=G^F_{ab}Z_\varnothing(F)^2.
\]

An isolated ghost has current partition one, so this restriction introduces no factor two. On the other hand, the normalized spin representation and global spin-flip symmetry on \(F\) give

\[
\frac{Z_\varnothing(\widehat F)}{Z_\varnothing(F)}
=
\left\langle\cosh\!\left(\sum_z h_z\sigma_z\right)\right\rangle_F
=
\left\langle\exp\!\left(\sum_z h_z\sigma_z\right)\right\rangle_F
\le \exp\!\left(\sum_z h_z\right).
\]

We have proved

\[
\boxed{
\operatorname{Cov}_h(\sigma_a,\sigma_b)
\ge e^{-2\sum_z h_z}\,G^F_{ab},
\qquad a,b\in F,
}
\tag{13}
\]

including \(a=b\). The positive restriction is in the unnormalized double-current numerator. It is not a claim that the normalized covariance has a positive Taylor series in the fields.

Apply (13) to \(F=S_y\) and (9):

\[
\operatorname{Cov}_{\sigma_y=+}(\sigma_a,\sigma_x)
\ge e^{-12\beta}G^{S_y}_{ax},
\qquad a,x\ne y.
\tag{14}
\]

## 4. Removing one cube vertex costs a radius-independent factor

The next estimate compares the zero-field correlation on \(S_y\) with that on \(S\):

\[
\boxed{
G^{S_y}_{ab}
\ge e^{-72\beta t^{-4}}C_{ab},
\qquad a,b\in S_y,\qquad t=\tanh\beta.
}
\tag{15}
\]

### 4.1 Every pair of neighbors has a detour of length at most four

Let \(n,z\in N_S(y)\), the neighbors of \(y\) within the cube. If they are distinct and their directions from \(y\) are perpendicular, the path

\[
y+v,\quad y+v+w,\quad y+w
\]

joins them in two steps, where \(n=y+v\) and \(z=y+w\). Each coordinate remains within the cube because the two changes concern different coordinates.

If the directions are opposite, write \(n=y+v\), \(z=y-v\). Choose a signed coordinate unit vector \(f\) perpendicular to \(v\) such that \(y+f\in S\). Such a choice exists for every cube vertex when \(R\ge1\). Then

\[
y+v,\quad y+v+f,\quad y+f,\quad
y-v+f,\quad y-v
\]

is a four-step path in \(S_y\). The independent coordinate constraints ensure that it stays in the cube, including when \(y\) lies on a face or edge. The path avoids \(y\).

Replacing any passage through \(y\) in a cube path by one of these detours also shows that \(S_y\) is connected. Restriction to a simple path and ferromagnetic domain monotonicity give

\[
G^{S_y}_{nz}\ge t^4,\qquad n,z\in N_S(y),
\tag{16}
\]

where the case \(n=z\) has value one and obeys the same lower bound.

### 4.2 Restoring the incident couplings

Keep every edge of \(S_y\) at coupling \(\beta\), and let the couplings \(K_z\) on the edges \(yz\), \(z\in N_S(y)\), vary independently over \([0,\beta]\). Write \(C^K\) for the zero-field two-point function on this interpolating graph. At \(K=0\), \(y\) is isolated and \(C^0_{ab}=G^{S_y}_{ab}\) for \(a,b\ne y\).

The finite two-point Simon–Lieb inequality, with source root \(a\), separator \(S_y\), and exterior target \(y\), gives

\[
\boxed{
C^K_{ay}
\le
\sum_{n\in N_S(y)}
\tanh K_n\,G^{S_y}_{an}
\le
\sum_{n\in N_S(y)}C^K_{an}.
}
\tag{17}
\]

The exterior two-point factor is \(C^K_{yy}=1\); no pair denominator or partition ratio remains in (17). This is the exact arbitrary-coupling specialization of the normalized source-flux result in [source-normalized-return-flux.md](source-normalized-return-flux.md), (11). Zero incident couplings are permitted.

For \(a,b\in S_y\), Lebowitz with repeated labels allowed gives

\[
0\le
\frac{\partial C^K_{ab}}{\partial K_z}
\le
C^K_{ay}C^K_{bz}
+C^K_{az}C^K_{by}.
\tag{18}
\]

The first term in this upper bound is controlled by (17) and GKS:

\[
C^K_{ay}C^K_{bz}
\le
\sum_{n\in N_S(y)}C^K_{an}C^K_{zb}
\le 6t^{-4}C^K_{ab}.
\]

Indeed the detour (16) is contained in \(S_y\), so \(C^K_{nz}\ge G^{S_y}_{nz}\ge t^4\) throughout the interpolation. The shared-spin GKS product

\[
C^K_{ab}
\ge C^K_{an}C^K_{nz}C^K_{zb}
\]

then controls each summand. The second term in (18) is bounded by the same argument with \(a,b\) exchanged. Since \(S_y\) is connected, \(C^K_{ab}>0\) for all \(a,b\in S_y\), and hence

\[
\frac{\partial}{\partial K_z}\log C^K_{ab}
\le12t^{-4}.
\tag{19}
\]

For \(a=b\), the correlation is one and the derivative is zero, so this case is included. Integrating (19) while increasing at most six couplings from zero to \(\beta\) proves (15).

The coefficient \(72\beta t^{-4}\) is coarse. The material point is that the detours and the total amount of interpolation are bounded independently of \(R\), and that the denominator throughout (19) is the same full interpolating correlation \(C^K_{ab}\).

## 5. Entrywise and Perron comparisons

For \(a\ne y\), combine (10), (14), and (15):

\[
\widetilde T_{ay}
\ge
e^{-12\beta-72\beta t^{-4}}
\sum_{x\sim_S y}C_{ax}
=\gamma_\beta(CA)_{ay}.
\]

Together with the exact zero diagonal and the evident upper bound from (1), this gives

\[
\boxed{
\gamma_\beta B\le\widetilde T\le CA,
\qquad
B:=CA-\operatorname{diag}(CA)\ge0.
}
\tag{20}
\]

Here \(\operatorname{diag}(CA)\) means the diagonal matrix with the same diagonal as \(CA\). Since \((CA)_{yy}=s_y\le6\),

\[
CA\le B+6I.
\]

Perron monotonicity for entrywise nonnegative matrices therefore gives

\[
\rho(CA)\le\rho(B+6I)=\rho(B)+6.
\tag{21}
\]

For a cube, the additive constant can be absorbed uniformly. If \(a\sim_S y\), the sum \((CA)_{ay}\) contains the term \(C_{aa}=1\). Thus \(B\ge A\). Every cube vertex has at least three neighbors for \(R\ge1\), so

\[
\rho(B)\ge\rho(A)\ge3.
\]

Consequently \(\rho(CA)\le3\rho(B)\), and (20) implies exactly (2):

\[
\frac{\gamma_\beta}{3}\rho(CA)
\le\gamma_\beta\rho(B)
\le\rho(\widetilde T)
\le\rho(CA).
\]

Neither \(CA\) nor \(\widetilde T\) needs to be symmetric for this argument. The proof uses only their entrywise positivity and Perron monotonicity.

## 6. Critical scale and the precise limitation

At the actual critical point, the earlier operator note proves

\[
cR\le\rho(CA)\le CR^2.
\tag{22}
\]

Its two ingredients can be recalled briefly. Write \(\chi_L=\sum_{z\in\Lambda_L}G_{\beta_c}^{\mathbb Z^3}(0,z)\). The upper bound follows from the full-space infrared bound and domain monotonicity:

\[
\max_a\sum_y(CA)_{ay}
\le6\max_a\sum_x C_{ax}
\le6\chi_{2R}\le CR^2.
\]

For the lower bound, put nested free cubes around each root in the middle half of \(S\). The critical finite-size criterion \(\varphi_a(a+\Lambda_r)\ge1\), and at most six outward edges at each boundary vertex, give at least a positive constant of correlation mass on every such nested boundary. Domain monotonicity and summation over disjoint boundaries give \(\sum_u C_{au}\ge cR\) for a positive fraction of the roots. The constant-vector Rayleigh quotient of the symmetric correlation matrix then gives \(\rho(C)\ge cR\). Finally GKS and the one-edge lower bound imply \(CA\ge3tC\), proving the lower inequality in (22). Finitely many small radii are absorbed into the constants.

Combining (2) and (22) gives

\[
c'R\le\rho(\widetilde T)\le C'R^2,
\]

and, more strongly, the ratio \(\rho(\widetilde T)/\rho(CA)\) stays between two positive constants as the radius grows. This comparison does not determine the unknown scale inside the interval (22).

In particular, optimizing a fixed positive weight for the global operator norm cannot obtain a smaller power of \(R\) merely by replacing \(CA\) with \(\widetilde T\). The Collatz–Wielandt infimum of that weighted maximum-row bound is the corresponding Perron eigenvalue, and (2) compares the two infima. A weight that varies with \(\beta\) still has the additional weight-derivative term already identified in the earlier operator note.

This conclusion has a specific scope. The complete entrywise nonnegative matrix \(\mathcal R^{\mathrm{rem}}\) remains in the exact equation (8), and could provide information beyond this local star contribution. Root-dependent observables, a particular boundary profile or initial vector, and signed estimates retaining the full remainder are not ruled out by a global Perron comparison. No lower bound for a missing actual flux decay, no new critical exponent, and no one-arm upper rate is inferred.

## 7. Inputs and review provenance

The mathematical inputs are the already fully audited results within this unit: the repeated-occurrence transport theorem in [exact-singleton-product-transport.md](exact-singleton-product-transport.md), the arbitrary-coupling two-point consequence (11) of [source-normalized-return-flux.md](source-normalized-return-flux.md), and the finite derivative, weighted-norm conventions, and critical Perron interval in [free-boundary-flux-differential-operator.md](free-boundary-flux-differential-operator.md). Their relevant statements and conventions were reread for this calculation. The ghost restriction (12)–(13), the cube detours, and the interpolation are written out here; no new unexamined external theorem is added.

The inspected input versions have the following exact content pins:

| Input | SHA256 | Git blob |
|---|---|---|
| Exact singleton-product transport | 68d7a5360dfd3ad085ca25357e84b8ae8053f08420800307e96eb1b4ecdc1482 | d1e49d2446f7d18e567958f4dfdfcd2ccf9e0337 |
| Source-normalized return flux | b0ee67e80a59355e88e45967faa373f678f315f2b318b93e3bfacb62227fc93c | 9b34dd1fa00137e1210e3dd0ef1dc438a76767c7 |
| Free-boundary flux differential operator | 09c40fef3c3c3513871e0d6e322c3dc55e842fcf4a6486bd710fbaaef6919025 | 5468eba6e3e891968c39c3e03ba18eac1efd4ca0 |

A targeted search of the existing unit notes found earlier ghost constructions and local finite-energy constants, but no earlier statement of the particular remainder (7) or the spectral comparison (2). This is a local provenance check and makes no literature-priority claim.

The parent investigator proposed testing whether local pinning changes the propagation scale and supplied the candidate ghost, detour, derivative, and additive Perron comparisons. This author independently verified the current normalizers and variance case, the boundary detours, the Simon–Lieb specialization, and the logarithmic interpolation, then retained the matrix remainder and absorbed the additive constant using \(B\ge A\). The parent independently checked those two refinements before this draft was completed and will provide a separate full-document review. This prior collaboration is disclosed.

Only analytical proofs and read-only inspection of the frozen inputs were used. No mathematical checker, finite-graph enumeration, current truncation, or changes to earlier notes or indices were made.
