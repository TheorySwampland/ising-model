# Root review of local pinning and the remaining flux operator

Reviewed 2026-10-06. **Verdict: accepted as stated.** The complete [local-pin-flux-remainder.md](local-pin-flux-remainder.md), all 462 lines and equations (1)–(22), was read and independently reconstructed. The reviewed author file has 18,316 bytes, SHA256 `0c66f6bc1506e855cfd3e4eab9bd84f8e37cef680382ce459254c25f1037bc55`, and Git blob `8dec6bbbc3677a11da512cef8155d14069e6958c`.

The root investigator proposed the ghost, detour, interpolation, and initial Perron comparison before this manuscript was written. The author checked that proposal and added the matrix remainder and the absorption of the additive spectral constant. Those refinements were discussed before freezing. This is a complete subsequent proof audit within that collaboration; the review label does not imply blind review or external certification. No mathematical program, graph enumeration, or numerical experiment was used.

## 1. The occurrence-list transport gives the stated matrix subtraction

Fix a finite free nearest-neighbor cube \(S=\Lambda_R\subset\mathbb Z^3\), \(R\ge1\), with coupling \(\beta>0\). Write \(C_{ab}=\langle\sigma_a\sigma_b\rangle\), let \(A\) count both orientations of each internal edge, and put \(t=\tanh\beta\). The author keeps the three pairings in \(U_4(a,u,x,y)\) even when physical vertices coincide.

For the occurrence list \([u,x,y]\), the previously proved transport inequality is

\[
D(a;[u,x,y])\ge C_{ax}D(x;[u,x,y]).
\tag{R1}
\]

The right defect simplifies by \(\sigma_x^2=1\): its three pairing terms are \(C_{xu}C_{xy}\), \(C_{uy}\), and \(C_{xy}C_{ux}\), while its four-occurrence moment is \(C_{uy}\). Thus

\[
D(x;[u,x,y])=2C_{ux}C_{xy},\qquad
D(a;[u,x,y])=-U_4(a,u,x,y).
\tag{R2}
\]

The repeated-port and root-port cases in the inherited transport theorem are essential here. They were established there using finite pendant clones before taking any critical limit. Equations (R1)–(R2) give \(-U_4\ge2C_{ax}C_{ux}C_{xy}\); transporting instead to \(y\) gives its partner. Their average is

\[
-U_4(a,u,x,y)\ge C_{xy}(C_{ax}C_{ux}+C_{ay}C_{uy}).
\tag{R3}
\]

Let \(s_v=\sum_{z\sim_S v}C_{vz}\) and \(D_s=\operatorname{diag}(s_v)\). Upon summing (R3) over undirected edges once, the coefficient of \(C_{av}C_{vu}\) is exactly \(s_v\). Therefore

\[
\mathcal R_{au}:=-\sum_{\{x,y\}\in E(S)}U_4(a,u,x,y),\qquad
\mathcal R^{\rm rem}:=\mathcal R-CD_sC\ge0
\tag{R4}
\]

entrywise. The average, rather than the sum of the two separate lower bounds, is necessary to obtain the coefficient in (R4).

The finite derivative has two oriented product terms for each undirected edge, hence \(C'=CAC-\mathcal R\). For \(d_v=|\{z\notin S:z\sim v\}|\), \(\varphi=tCd\), and \(\widetilde T=C(A-D_s)\), substitution gives the exact equations

\[
\boxed{C'=\widetilde TC-\mathcal R^{\rm rem},\qquad
\varphi'=\frac{t'}t\varphi+\widetilde T\varphi-t\mathcal R^{\rm rem}d.}
\tag{R5}
\]

Every coefficient in author (6)–(8) is accounted for. The remaining subtraction is retained, and all its uses require only its entrywise nonnegativity. No positive-semidefinite order is inferred.

## 2. Each column has its own pinned-spin interpretation

Fix a vertex \(y\). Conditional on \(\sigma_y=+1\), the remaining graph is \(S_y=S\setminus\{y\}\), with its original couplings and fields \(h_z=\beta\mathbf1_{z\sim_S y}\). Their total is at most \(6\beta\). Spin-flip symmetry in the unconditioned zero-field law gives, for \(a,x\ne y\),

\[
E[\sigma_a\mid\sigma_y=+1]=C_{ay},\qquad
E[\sigma_a\sigma_x\mid\sigma_y=+1]=C_{ax}.
\tag{R6}
\]

The second identity includes \(a=x\). Consequently

\[
\widetilde T_{ay}=\sum_{x\sim_S y}(C_{ax}-C_{ay}C_{xy})
=\sum_{x\sim_S y}\operatorname{Cov}_{\sigma_y=+1}(\sigma_a,\sigma_x)
\quad(a\ne y).
\tag{R7}
\]

GKS gives nonnegative covariances in each of these finite nonnegative-field models. At \(a=y\), the entry is \(s_y-C_{yy}s_y=0\). This proves positivity of the matrix product despite the negative diagonal of \(A-D_s\). The conditional measure in (R7) changes with its column; a single common pinned measure is not needed. When \(a\sim y\), the term \(x=a\) is a conditional variance and must be retained.

## 3. The ghost restriction proves the field comparison, including a repeated mark

The author's field lemma applies to an arbitrary finite zero-field ferromagnetic graph \(F\). Add a ghost \(g\) with couplings \(h_z\ge0\), and denote the enlarged graph by \(\widehat F\). With complete current weights and \(Z_0\) the raw vacuum partition, the covariance is

\[
\operatorname{Cov}_h(\sigma_a,\sigma_b)
=\frac{1}{Z_0(\widehat F)^2}
\sum_{\substack{\partial n_1=\{a\}\triangle\{b\}\\\partial n_2=\varnothing}}
w(n_1)w(n_2)\mathbf1_{\{a\nleftrightarrow g\}}.
\tag{R8}
\]

For distinct \(a,b\), source-pair parity connects \(a\) and \(b\) in the first current. Switching the part of the sum with \(a\leftrightarrow g\) gives \(Z_{ag}Z_{bg}\), while the unrestricted sum is \(Z_{ab}Z_0\). Dividing their difference by \(Z_0^2\) gives the field covariance through the ghost conditioning identities.

For \(a=b\), both currents on the right of (R8) have empty source sets. Vacuum switching gives \(Q^{0,0}(a\leftrightarrow g)=G_{ag}^2\), so the expression equals \(1-\langle\sigma_a\rangle_h^2\). This verifies the variance branch directly, including the normalization of its two vacuum currents.

Restrict the nonnegative sum in (R8) by setting every ghost-edge count in both colors to zero. The avoidance event then holds automatically, and the raw sum is \(Z_{\{a\}\triangle\{b\}}(F)Z_0(F)\). An isolated ghost contributes current partition one. Meanwhile normalized spin summation gives

\[
\frac{Z_0(\widehat F)}{Z_0(F)}
=\left\langle\cosh\Big(\sum_z h_z\sigma_z\Big)\right\rangle_F
\le e^{\sum_z h_z}.
\tag{R9}
\]

The optional equality with the exponential expectation follows from zero-field spin-flip symmetry. Both versions give the same bound. Hence

\[
\boxed{\operatorname{Cov}_h(\sigma_a,\sigma_b)
\ge e^{-2\sum_z h_z}G^F_{ab},}
\tag{R10}
\]

for all \(a,b\in F\). The estimate also holds when the zero-field correlation is zero. It follows from a restriction of an unnormalized positive sum, and imposes no monotonicity claim on the normalized covariance's Taylor coefficients.

For \(F=S_y\), (R10) gives the factor \(e^{-12\beta}\) in author (14). There is no missing spin-entropy factor and no additional inverse two-point function.

## 4. A bounded detour controls deletion of one vertex uniformly in the cube size

Any two different cube neighbors \(n,z\) of \(y\) can be connected within \(S_y\) in at most four steps. For perpendicular directions, change both coordinates to use the opposite corner of the unit square. For opposite directions, choose an allowed perpendicular step \(f\) from \(y\); the sequence \(n,n+f,y+f,z+f,z\) remains in the cube. Such a perpendicular direction exists even at a face, edge, or corner because every coordinate interval has length at least three. Every intermediate vertex differs from \(y\).

Replacing passages through \(y\) in an ordinary cube path proves that \(S_y\) is connected. Restricting to these short paths gives

\[
G^{S_y}_{nz}\ge t^4\quad(n,z\in N_S(y)),
\tag{R11}
\]

where a repeated neighbor has correlation one.

Keep all couplings of \(S_y\) equal to \(\beta\), and restore incident couplings \(K_z\in[0,\beta]\). At \(K=0\), the unpinned two-point function between vertices of \(S_y\) is its deleted-graph value. Simon–Lieb with separating set \(S_y\), source \(a\in S_y\), and target \(y\) gives

\[
C^K_{ay}\le\sum_{n\sim_S y}\tanh K_n\,G^{S_y}_{an}
\le\sum_{n\sim_S y}C^K_{an}.
\tag{R12}
\]

Its exterior last factor is exactly \(C^K_{yy}=1\). At zero incident couplings the same spin inequality follows by continuity of the finite spin sum, so no normalized zero-source-partition current is required.

Lebowitz and GKS give

\[
0\le\partial_{K_z}C^K_{ab}
\le C^K_{ay}C^K_{bz}+C^K_{az}C^K_{by}.
\tag{R13}
\]

For each summand introduced by (R12), the shared-spin GKS product and (R11) imply

\[
C^K_{ab}\ge C^K_{an}C^K_{nz}C^K_{zb}
\ge t^4 C^K_{an}C^K_{zb}.
\tag{R14}
\]

There are at most six neighbors in (R12). Each of the two terms in (R13) is therefore at most \(6t^{-4}C^K_{ab}\). Positivity follows from connectedness of \(S_y\); the diagonal case has value one throughout. Division by this same interpolating correlation yields

\[
\partial_{K_z}\log C^K_{ab}\le12t^{-4}.
\tag{R15}
\]

Increasing at most six couplings by at most \(\beta\) gives

\[
\boxed{G^{S_y}_{ab}\ge e^{-72\beta t^{-4}}C_{ab}.}
\tag{R16}
\]

This checks both numerical coefficients and the direction of the comparison. The derivative upper bound concerns the full interpolating correlation, while the short detours lie in the fixed deleted graph at every interpolation parameter. Their positive lower bound is independent of \(R\).

## 5. The spectral comparison holds for every positive temperature parameter and radius

Combine (R7), (R10), and (R16). With

\[
\gamma_\beta=e^{-12\beta-72\beta t^{-4}},\qquad
B=CA-\operatorname{diag}(CA),
\]

the entrywise comparisons are

\[
\gamma_\beta B\le\widetilde T\le CA,\qquad CA\le B+6I.
\tag{R17}
\]

The diagonal of \(CA\) is \(s_y\le6\); \(B\) and \(\widetilde T\) have zero diagonal and nonnegative off-diagonal entries. Perron monotonicity gives \(\rho(CA)\le\rho(B)+6\). The equality \(\rho(B+6I)=\rho(B)+6\) follows because the nonnegative matrix's Perron eigenvalue attains the maximum after this positive scalar shift.

For each adjacent \(a,y\), the entry \((CA)_{ay}\) contains \(C_{aa}=1\), so \(B\ge A\). The cube's minimum internal degree is three. Thus \(\rho(B)\ge\rho(A)\ge3\), and the additive constant can be absorbed as \(\rho(CA)\le3\rho(B)\). Finally,

\[
\boxed{\frac{\gamma_\beta}{3}\rho(CA)
\le\rho(\widetilde T)\le\rho(CA).}
\tag{R18}
\]

The matrices need not be symmetric. They are irreducible because their positive entries include the connected cube adjacency through (R17). Consequently positive Perron vectors also realize the usual infimum of weighted maximum-row bounds. The constants depend on \(\beta\), and stay uniform in \(R\); no uniform claim as \(\beta\downarrow0\) is needed.

At \(\beta_c\), the preceding [operator proof](free-boundary-flux-differential-operator.md) and [complete review](review-free-boundary-flux-differential-operator.md) supply \(cR\le\rho(CA)\le CR^2\). The upper bound uses bulk infrared domination, and the lower bound sums disjoint critical finite cuts around a positive fraction of inner roots before applying a Rayleigh quotient to \(C\). Those inputs give the same interval for \(\rho(\widetilde T)\); equation (R18) additionally compares the two actual eigenvalues directly.

## 6. Accepted contribution and remaining research question

The inherited [singleton transport](exact-singleton-product-transport.md), [source-normalized Simon–Lieb consequence](source-normalized-return-flux.md), and finite derivative conventions are used with their published hypotheses. Their repeated-label and zero-coupling extensions cover the applications above. The new manuscript supplies complete proofs of the ghost restriction, deletion comparison, and resulting operator comparison, so it introduces no additional unexamined external input.

The accepted limitation concerns the global positive comparison after subtracting the displayed local star part. Optimizing its fixed positive weight cannot improve the power of \(R\), because the two optimal norms are bounded above and below by constant multiples of one another. This statement applies to those global norms at a fixed \(\beta\). It gives no lower bound for a specific component of the exact flux evolution and does not remove the remaining term \(\mathcal R^{\rm rem}\) from (R5).

Quantitative use of that remaining subtraction, or an estimate tailored to a particular root and boundary vector, continues to be a legitimate open direction. The argument does not prove a sharp Perron exponent, sublinear critical flux, a one-arm decay rate, or a first-order conformal cancellation. The original fixed-power, all-mesh, non-Gaussian conformal-limit problem remains unresolved.
