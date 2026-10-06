# Independent review: odd-source annular insertion and deficit

Reviewed 2026-10-06 by the source-multiplicity investigator. This is a complete review of [odd-source-annular-deficit.md](odd-source-annular-deficit.md), authored by the peer-capacity-refresh investigator. It reconstructs the finite identities, the source-bearing component correction, and the actual critical annular budget. The targeted pre-freeze collaboration is disclosed in §12.

## 1. Fixed author object and verdict

| Field | Final reviewed object |
| --- | --- |
| File | work/odd-source-annular-deficit.md |
| Bytes / lines | 35,165 / 738 |
| SHA256 | de51edc43e285131f0ef17a3171bae990b265d39d3459fee8855685f9b530aa1 |
| Git blob | 562a9d97f36b97b6d8753088c266562f00927f38 |

**Verdict: accepted as an unconditional deficit budget and a corrected finite two-hit theorem.** Smallness of the deficit is not proved. Consequently the manuscript does not establish a new quantitative local-IIC rate for arbitrary odd remote source sets.

Let \(P\) be a fixed odd set of \(k\) distinct ports outside \(\Lambda_N\), \(u\in\Lambda_n\), and \(f_x=\langle\sigma_x\sigma_P\rangle\). For the selected full regular annuli \(\mathcal A_j=\Lambda_{2R_j}\setminus\Lambda_{R_j}\), set

\[
a_z=\frac{G_{uz}f_z}{f_u},\qquad
A_j=\sum_{z\in\mathcal A_j}a_z,\qquad
V_j=\sum_{z\in\mathcal A_j}G_{uz},\qquad
d_j=\frac{V_j}{A_j},
\]

\[
\mathcal D_P=\frac{2}{L^2}
\sum_{j=1}^{L-1}(L-j)(d_j-1)_+.
\tag{R1}
\]

In the prescribed critical free nearest-neighbor model on \(\mathbb Z^3\), the verified final budget is

\[
\begin{aligned}
&\operatorname{TV}\bigl(
\mu_{\{u\}\cup P}|_{E(\Lambda_n)},
\mu_{u\infty}|_{E(\Lambda_n)}
\bigr)\\
&\quad\le C_{k,\kappa}\left[
L^{-1/2}+\sqrt{\mathcal D_P}
+\frac{M^{5/6}N^{-\kappa/2}}{L}
+\frac{n^2}{r}+n^2N^{-\kappa}
\right]
+\eta_1(n,\lfloor r/2\rfloor).
\end{aligned}
\tag{R2}
\]

Here \(0<\kappa<1/3\), \(r\ge6n\), \(M\ge2r\), \(N\ge C_0M\), and \(C_\kappa MN^{-\kappa}\) is sufficiently small. The radii obey \(r\le R_1<\cdots<R_L\le M/2\) and a fixed sufficiently large multiplicative separation. Constants may depend on those fixed regularity parameters and on \(k,\kappa\). The estimate is uniform in port directions, mutual distances, and spatial diameter.

The \(5/6\) power in (R2) uses the older susceptibility lower bound only at the selected regular scales. It does not use an improved regular-scale count. Its provenance and the strengthened \(M^{5/3}\) variance error are checked in §§7–8.

## 2. Finite source conventions and normalization

All finite arguments use a connected zero-field ferromagnetic graph with positive finite couplings and the complete weights

\[
w(n)=\prod_e J_e^{n_e}/n_e!,\qquad
Z_B=\sum_{\partial n=B}w(n),\qquad
g_B=Z_B/Z_0.
\]

Put \(A=\{u\}\cup P\), \(T_z=\{z\}\cup P\), and \(Q_A=\mu_A\otimes\mu_0\). Markers are outside \(\{u\}\cup P\); repeated markers \(z=v\) are handled separately below. The first color of \(Q_A\) is the sourced current.

For \(I_z=\{u\leftrightarrow z\text{ in }n_1+n_2\}\), ordinary finite switching gives

\[
Q_A(I_zH)
=\frac{Z_{uz}Z_{T_z}}{Z_AZ_0}\,
Q^{uz,T_z}(H)
=a_zQ^{uz,T_z}(H)
\tag{R3}
\]

for bounded functions \(H\) of the total current. The indicator is identically one on the target side because its first color connects \(u,z\). The source set of the total remains \(A\), since \(uz\triangle T_z=A\).

The exact finite identity

\[
S_x:=\sum_{p\in P}G_{xp}g_{P\setminus p}
=f_x\Omega_x,\qquad 1\le\Omega_x\le k,
\tag{R4}
\]

is valid because the component of \(x\) contains an odd, nonzero number of ports. In subsequent bulk estimates, \(\Omega_x=S_x/f_x\) and its inherited bounds suffice; a new infinite-volume connection identity is not needed.

Every normalizer in (R3) belongs to the same finite graph. Deleted graphs may be disconnected; their zero source partitions are retained as zero rather than divided out.

## 3. Restricted switching preserves the full inner colors

Let \(S\) contain \(u\) and avoid \(P\), with all markers outside \(S\). Define

\[
\mathcal E_z^S=
\{\exists b\le\mathsf N:\ \partial b=T_z,\ b|_{E(S)}=0\},
\quad
\gamma_z=\mu_{uz}\otimes\mu_{T_z},
\quad
Y_S=(n_1|_{E(S)},n_2|_{E(S)},\mathsf N),
\]

where \(\mathsf N=n_1+n_2\). Crossing edges belong to the available exterior. \(Y_S\) retains both internal color count vectors separately, and only total counts outside.

Fix the full finite labeled total. On \(\mathcal E_z^S\), choose a feasible strand subset using a rule that depends only on this total and exchange its colors. The boundary \(T_z\) changes the sectors \((A,0)\) and \((uz,T_z)\) into one another. No internal strand is exchanged, so both local count vectors are unchanged. The same selected subset gives the inverse map.

Each coloring of a fixed labeled total has weight \(\prod_eJ_e^{\mathsf N_e}/\mathsf N_e!\). The number of colorings with given integer counts is \(\prod_e\binom{\mathsf N_e}{n_{1,e}}\), which restores \(w(n_1)w(n_2)\). Therefore

\[
E_{Q_A}[\mathbf1_{\mathcal E_z^S}F(Y_S)]
=a_zE_{\gamma_z}[\mathbf1_{\mathcal E_z^S}F(Y_S)]
\tag{R5}
\]

for every bounded \(F\). The complement \(\mathsf N-b\) has boundary \(uz\), so \(\mathcal E_z^S\subset I_z\). Under \(\gamma_z\), all source-bearing components of the second current supply \(b\) if they avoid \(S\). Unmarked vacuum components are unrestricted.

With \(U_j=A_j^{-1}\sum_{z\in\mathcal A_j}\mathbf1_{I_z}\), \(U=L^{-1}\sum_jU_j\), and \(w_z=a_z/(LA_j)\), one has \(E_{Q_A}U=1\) and \(\sum_z w_z=1\). On the pushforward space \(Y_S\), the probabilities \(UQ_A\) and \(\lambda=\sum_z w_z\gamma_z\) share the submeasure

\[
\zeta(dY_S)=
\sum_{j,z\in\mathcal A_j}
\frac{Q_A(\mathbf1_{\mathcal E_z^S}\,dY_S)}{LA_j}
=
\sum_z w_z\gamma_z(\mathbf1_{\mathcal E_z^S}\,dY_S).
\tag{R6}
\]

Both residual masses equal
\(\rho=1-\zeta(1)=\sum_z w_z\gamma_z((\mathcal E_z^S)^c)\).
For a first-color local observable \(0\le F\le1\), \(\lambda(F)=\sum_z w_z\mu_{uz}(F)\) and
\(|\operatorname{Cov}_{Q_A}(U,F)|\le\frac12\sqrt{\operatorname{Var}_{Q_A}U}\).
Thus the exact finite comparison is

\[
\operatorname{TV}\left(
\mu_A|_{E(S)},\sum_z w_z\mu_{uz}|_{E(S)}
\right)
\le\tfrac12\sqrt{\operatorname{Var}_{Q_A}U}+\rho.
\tag{R7}
\]

All moments use one \(Q_A\), and the observed current is first on both sides. There is no comparison of full colored exterior laws, and no inference of a colored law from a total-current comparison alone.

## 4. The nonroot source error has the claimed factors

For \(T_z=\{z\}\cup P\) and \(v\notin T_z\), define

\[
e_z(v)=Q^{T_z,0}(v\leftrightarrow P,\ v\nleftrightarrow z),
\quad
\mathscr E_z(v)=
\sum_{\{s,t\}\subset P}
\frac{G_{vs}G_{vt}g_{T_z\setminus\{s,t\}}}{f_z}.
\tag{R8}
\]

I independently reconstructed the finite proof of \(e_z(v)\le\mathscr E_z(v)\) from [source-multiplicity-response.md](source-multiplicity-response.md), Theorem 1 and equations (8)–(10). Fix \(s\in P\) and let \(E_s=(T_z\setminus s)\cup\{v\}\). With the present color order, switching \(v,s\) gives

\[
Q^{T_z,0}(v\leftrightarrow s,\ v\nleftrightarrow z)
=\frac{G_{vs}g_{E_s}}{f_z}
Q^{E_s,vs}(v\nleftrightarrow z).
\tag{R9}
\]

The residual first current has sources \(z,v,P\setminus s\). On the no-\(z\) event its \(v\)-component avoids \(z\), but must contain another source. Thus it contains some \(t\in P\setminus s\). Bound this single-current event by a union bound, add a fresh independent vacuum only to each such single-current connection, and switch. This gives

\[
Q^{T_z,0}(v\leftrightarrow s,\ v\nleftrightarrow z)
\le
\sum_{t\in P\setminus s}
\frac{G_{vs}G_{vt}g_{T_z\setminus\{s,t\}}}{f_z}.
\tag{R10}
\]

Summing over \(s\) bounds the expected number of ports in the nonroot \(v\)-component. That number is even and, when nonzero, at least two. Dividing by two converts the ordered sum into (R8), with no extra factor. The proof does not delete the other source current from a union-connection event.

The same calculation without root exclusion gives, for any even source set \(T\) and \(y\notin T\),

\[
Q^{T,0}(y\leftrightarrow T)
\le\sum_{\{s,t\}\subset T}
\omega_{st}(T)q_y^{st},
\quad
\omega_{st}(T)=\frac{G_{st}g_{T\setminus\{s,t\}}}{g_T}\le1,
\quad
q_y^{st}=\frac{G_{ys}G_{yt}}{G_{st}}.
\tag{R11}
\]

All source denominators remain explicit. For \(v=z\), the author defines \(e_z(z)=\mathscr E_z(z)=0\) separately, rather than applying the off-source assertion (R8) at a source. For \(k=1\), every port–port error in (R8) is an empty sum.

The first author snapshot called the residual current in (R9) the “new second current.” From \(Q^{T_z,0}\), it is first. The final manuscript correctly uses the color-independent phrase “residual sourced current after switching.” This was a wording correction to a valid scalar-event proof; the local colored comparison (R5)–(R7) always retained the correct order.

## 5. Source-bearing component records repair the two-hit bound

Compare \(Q^{T,0}\) and \(Q^{T,uz}\), where \(T=T_z\). For \(C_v=S\) avoiding \(z\), let \(\mathcal I_D(S)\) be the complete inside raw weight with first source set \(D\), second source set empty, and connected total support on \(S\). All crossing counts are zero. Put \(O=\Gamma\setminus S\). The exact base record weight is

\[
Q^{T,0}(C_v=S)
=
\frac{\mathcal I_{T\cap S}(S)\,Z_{T\setminus S}(O)Z_0(O)}
{Z_T(\Gamma)Z_0(\Gamma)}.
\tag{R12}
\]

If \(u\notin S\), the augmented record replaces \(Z_0(O)\) and \(Z_0(\Gamma)\) by \(Z_{uz}(O)\) and \(Z_{uz}(\Gamma)\). Therefore

\[
Q^{T,uz}(C_v=S)
=Q^{T,0}(C_v=S)\,r_{uz}(S),
\quad
r_{uz}(S)=\frac{G_{uz}^{O}}{G_{uz}^{\Gamma}}.
\tag{R13}
\]

If \(u\in S\), the added pair cannot be confined while \(z\notin S\), so its record has probability zero; define \(r_{uz}(S)=0\). Domain monotonicity gives \(0\le r_{uz}\le1\). The formulas are multiplicative and remain valid when an inside or outside source partition is zero.

Crucially, \(T\cap S\) may be nonempty in (R12)–(R13). Its inside weight and the entire first-color outside source partition are identical in the base and augmented laws. They cancel in the ratio, rather than being replaced by vacuum weights. Subtracting no-hit probabilities yields the exact nonnegative gain

\[
\Delta_z(v)=
Q^{T,uz}(z\leftrightarrow v)-Q^{T,0}(z\leftrightarrow v)
=
\sum_{S\ni v,\ z\notin S}
Q^{T,0}(C_v=S)\,[1-r_{uz}(S)].
\tag{R14}
\]

Only now split records according to their internal sources. If \(S\cap P=\varnothing\), then \(T\cap S=\varnothing\), and comparison with two vacuum currents gives

\[
Q^{T,0}(C_v=S)
=
Q^{0,0}(C_v=S)\frac{g_T^O}{g_T^\Gamma}
\le Q^{0,0}(C_v=S).
\tag{R15}
\]

All remaining records contain a nonempty even subset of \(P\). Their total base probability is exactly \(e_z(v)\). Since the bracket in (R14) is in \([0,1]\), replace only the source-free records using (R15), and bound the others by their total probability. The vacuum record sum may then be extended to every \(S\) avoiding \(z\), including \(u\in S\). This proves

\[
0\le\Delta_z(v)
\le
Q^{uz,0}(z\leftrightarrow v)-Q^{0,0}(z\leftrightarrow v)
+e_z(v).
\tag{R16}
\]

The two-hit calculation uses only a total-current event, so \(\gamma_z=(uz,T_z)\) may be exchanged in color order to the augmented law \((T_z,uz)\) here. This exchange is not performed in the local-observable comparison.

Use (R3), (R16), and the three one-hit identities
\(Q^{T_z,0}(z\leftrightarrow v)=G_{zv}f_v/f_z\),
\(Q^{uz,0}(z\leftrightarrow v)=G_{uv}G_{zv}/G_{uz}\), and
\(Q^{0,0}(z\leftrightarrow v)=G_{zv}^2\).
The result is

\[
Q_A(I_zI_v)
\le B(z,v)-a_zG_{zv}^2+a_ze_z(v),
\quad
B(z,v)=\frac{G_{uz}G_{zv}f_v+G_{uv}G_{zv}f_z}{f_u}.
\tag{R17}
\]

Interchanging \(z,v\) gives another bound with the same \(B\). Dropping the negative term in each, applying (R8), and then taking the smaller bound gives the all-spin majorant

\[
Q_A(I_zI_v)\le
B(z,v)+
\min\{a_z\mathscr E_z(v),a_v\mathscr E_v(z)\}.
\tag{R18}
\]

This order of operations is valid; it does not take an unjustified minimum between unrelated signed terms. For \(z=v\), \(B(z,z)=2a_z\), while (R17) is exactly \(a_z\), since the vacuum subtraction is \(a_z\) and \(e_z(z)=0\). Both the point diagonal and the same-annulus sums are therefore covered.

## 6. The three-arm counterexample is exact and admissible

On a three-arm tree centered at \(u\), give all edges the same \(t=\tanh J\in(0,1)\). Let the three ports \(a,b,c\) be at distance \(\ell\) from \(u\), and let \(z,v\) be on the \(a,b\) arms at distance \(r<\ell\). Tree source parity uniquely fixes the odd-edge set. For sources \(uabc\), all three arms are odd, so the sourced current alone forces \(I_zI_v=1\).

The complete current sums, or equivalently the tree spin correlations, give

\[
f_u=t^{3\ell},\quad f_z=f_v=t^{3\ell-r},\quad
G_{uz}=G_{uv}=t^r,\quad G_{zv}=t^{2r},\quad
a_z=a_v=1.
\tag{R19}
\]

The uncorrected candidate gives \(B(z,v)=2t^{2r}\), which is less than one for sufficiently large \(r\). It therefore fails even for homogeneous positive couplings on a finite tree.

Under \(Q^{zabc,0}\), the segment \(u\)-to-\(z\) is even in both colors. Conditioned parity is deterministic on a tree, and the complete edge counts are independent. Both counts on an edge vanish with probability \(\operatorname{sech}^2J\), so its union-open probability is \(t^2\). The \(v\)-component already contains the \(b,c\) arms. Hence

\[
e_z(v)=1-t^{2r}.
\tag{R20}
\]

This is an exact complete-law computation. It does not truncate integer currents or use a finite sample. The counterexample identifies precisely the source-bearing records omitted by the bare pair-source argument. The manuscript correctly limits its consequence to the finite-graph extension; it does not assert a counterexample to the full infinite critical lattice or to (R17).

## 7. Bulk coefficient bounds and the older susceptibility input

For near points in \(\Lambda_M\) and ports outside \(\Lambda_N\), the proved relative two-point estimate gives \(G_{xp}/G_{yp}=e^{O(\epsilon)}\), \(\epsilon=C_\kappa MN^{-\kappa}\). The nonnegative spectator factors in \(S_x\) are common to every near root. Therefore (R4) gives

\[
S_x/S_u=e^{O(\epsilon)},\qquad
f_x/f_u=(S_x/S_u)(\Omega_u/\Omega_x),\qquad
k^{-1}e^{-C\epsilon}\le f_x/f_u\le ke^{C\epsilon}.
\tag{R21}
\]

The inequalities are constant-factor control, not an odd-source relative convergence rate. They imply \(a_z\asymp_kG_{uz}\). Since every pair weight \(\omega_{st}(T_z)\le1\), the existing critical bridge estimate and (R8) imply

\[
\mathscr E_z(v)\le C_{k,\kappa}(N-M)^{-\kappa}
\le C'_{k,\kappa}N^{-\kappa}
\tag{R22}
\]

for distinct markers. This is a pure-spin bound, uniform in mutual port geometry.

The additional susceptibility input is the older full-space theorem adopted in [susceptibility-tangent-budget.md](susceptibility-tangent-budget.md), §1. I read that adoption and its proof mechanism in full. It concerns
\(\chi_R=\sum_{\Lambda_R}G\) in the same prescribed infinite critical state and gives \(\chi_R\ge cR^{4/3}\); the stronger divergence \(\chi_R/R^{4/3}\to\infty\) is unnecessary here. No tangent-existence assumption from later sections of that note enters this use.

For a selected regular radius \(R_j\), P3 and P1 give

\[
\chi_{R_j}\le C(\chi_{2R_j}-\chi_{R_j})
\le CR_j^3g_j.
\]

Combining these two statements gives, specifically at those regular radii,

\[
g_j\ge cR_j^{-5/3},\qquad
a_z\asymp_k g_j,\quad A_j\asymp_kR_j^3g_j
\quad(z\in\mathcal A_j).
\tag{R23}
\]

This improves the old \(R_j^{-2}\) lower bound used in the first draft. It is not a new all-scale pointwise envelope for \(G\). The regular-scale count remains the already adopted one; no smaller regularity exponent is presumed. The source of the susceptibility theorem remains the original unit's susceptibility-bound and susceptibility-growth-refinement proofs, explicitly adopted in the pinned note.

## 8. Both orientations and all diagonal terms give the stated variance error

For \(j<l\), divide \(B(z,v)\) by \(a_za_v\). The exact terms are

\[
\frac{G_{zv}}{G_{uv}}\frac{f_u}{f_z},
\qquad
\frac{G_{zv}}{G_{uz}}\frac{f_u}{f_v}.
\tag{R24}
\]

P2 on the outer regular annulus gives \(G_{zv}/G_{uv}=1+O(R_j/R_l)\). The weighted average of the first expression without its geometric error is exactly

\[
\sum_{z\in\mathcal A_j}\frac{a_z}{A_j}\frac{f_u}{f_z}
=V_j/A_j=d_j.
\]

Its error is \(O_k(R_j/R_l)\) by (R21). P1 and (R21) bound the second expression by \(C_kg_l/g_j\). No replacement of \(f_u/f_z\) by one has occurred.

For the correction in (R18), choose the orientation \(a_v\mathscr E_v(z)\) when \(z\) is on the inner annulus. Its normalized sum is

\[
\begin{aligned}
\frac1{A_jA_l}
\sum_{z\in\mathcal A_j,v\in\mathcal A_l}
a_v\mathscr E_v(z)
&\le C_{k,\kappa}N^{-\kappa}\frac{|\mathcal A_j|}{A_j}\\
&\le C_{k,\kappa}\frac{N^{-\kappa}}{g_j}
\le C_{k,\kappa}N^{-\kappa}R_j^{5/3}.
\end{aligned}
\tag{R25}
\]

The inner radius is essential. Using only the opposite orientation would unnecessarily charge the larger radius.

For the same annulus, a direct division gives
\(B(z,v)/a_v=G_{zv}(G_{uz}/G_{uv}+f_z/f_v)\le C_kG_{zv}\).
P3 and P1 imply \(\sum_{z\in\mathcal A_j}G_{zv}\le\chi_{4R_j}\le CR_j^3g_j\le C_kA_j\). Thus the main same-annulus term is \(O_k(1)\), and its correction is bounded by \(C_{k,\kappa}N^{-\kappa}R_j^{5/3}\) as in (R25). The repeated-marker terms have zero correction and are included in this estimate.

P4 in the retained order gives \(g_{j+1}\le g_j/2\). Therefore
\(\sum_{j<l}g_l/g_j\le L\) and \(\sum_{j<l}R_j/R_l\le CL\).
Furthermore, separation gives

\[
\sum_jR_j^{5/3}+\sum_{j<l}R_j^{5/3}
=\sum_j(1+L-j)R_j^{5/3}
\le R_L^{5/3}
\sum_{h\ge0}(1+h)C_{\rm sep}^{-5h/3}
\le CM^{5/3}.
\tag{R26}
\]

This includes the same-scale contribution and every ordered pair of different scales. In particular the sum introduces no extra factor \(L\).

In each finite box, use that box's own \(a_z^\Gamma,A_j^\Gamma,U^\Gamma\), so \(E_{Q_A^\Gamma}U^\Gamma=1\) exactly. The finite second moments are bounded by the all-spin majorants (R18), whose finite collections converge. Subtracting the exact mean squared and using the above bulk estimates yields the signed upper bound

\[
\limsup_{\Gamma\uparrow\mathbb Z^3}
\operatorname{Var}_{Q_A^\Gamma}U^\Gamma
\le
\frac2{L^2}\sum_{j=1}^{L-1}(L-j)(d_j-1)
+\frac{C_k}{L}
+C_{k,\kappa}\frac{M^{5/3}N^{-\kappa}}{L^2}.
\tag{R27}
\]

The off-diagonal baseline ones contribute \(L(L-1)/L^2\). The \(O_k(1)\) same-annulus terms and the geometric ratios contribute \(O_k(L^{-1})\). Taking positive parts only in the first term of (R27) gives the claimed bound by \(\mathcal D_P+C_k/L+C_{k,\kappa}M^{5/3}N^{-\kappa}/L^2\). Its square root supplies the \(M^{5/6}N^{-\kappa/2}/L\) term in (R2).

All moments in this reasoning are under one \(Q_A^\Gamma\). There is no independence assumption about marker hits, and no global current-event continuity is used to define an infinite second moment.

## 9. Missing mass and the full-count finite-volume passage

For \(S=\Lambda_n\), first entrance of a source-bearing component into \(S\) hits \(B_n=\partial_{\rm in}\Lambda_n\). Use an independent vacuum solely to majorize the second single-current event in \(\rho\), and then use (R11). This gives the finite pure-spin upper bound

\[
\rho^\Gamma\le
\sum_z w_z^\Gamma
\sum_{y\in B_n}\sum_{\{s,t\}\subset T_z}
\frac{G_{ys}^\Gamma G_{yt}^\Gamma
g_{T_z\setminus\{s,t\}}^\Gamma}{f_z^\Gamma}.
\tag{R28}
\]

The fresh current is not part of the total in the restricted insertion. For the limiting coefficients, separate \(\{z,p\}\) pairs from pairs contained in \(P\). The former have total coefficient
\(\sum_{p\in P}G_{zp}g_{P\setminus p}/f_z=\Omega_z\le k\)
and bridge factor
\(G_{yz}G_{yp}/G_{zp}\le C/r\),
by the far two-point ratio and the infrared bound. The latter have coefficient at most one and bridge factor at most \(C_\kappa(N-n)^{-\kappa}\). Since \(|B_n|=24n^2+2\) and the weights sum to one,

\[
\limsup_\Gamma\rho^\Gamma
\le C_\kappa k\,n^2/r
+C_\kappa\binom{k}{2}n^2N^{-\kappa}.
\tag{R29}
\]

Thus the nearby second-color source \(z\) is retained explicitly. There is no illicit treatment of that entire current as a remote even-source current.

Fix \(n,r,M,N,u,P\) and all markers before exhausting by free boxes. Apply all finite identities and all-spin majorants first, then take their finitely many spin coefficient limits. This proves (R27) and (R29). It does not require a limiting probability for any unrestricted component record, source escape event, or annular total-current connection.

Complete count laws pass as follows. Conditional on a parity vector \(\eta\) on any fixed finite edge set \(D\), the count law is the common kernel

\[
K_\eta(n_D)=\prod_{e\in D}
\frac{J_e^{n_e}/n_e!}{s_{\eta_e}(J_e)}
\mathbf1_{\{n_e\bmod2=\eta_e\}},
\quad
s_0(J)=\cosh J,\quad s_1(J)=\sinh J.
\tag{R30}
\]

The outside source partition is constant for a fixed parity vector and cancels. Different parities have disjoint supports, so TV of full-count mixtures equals TV of their finite parity laws. The existing local limits therefore give full-count TV convergence with no truncation or unproved uniform-integrability step. This argument also covers the finite marker mixture, whose weights converge.

Combining (R7), (R27), and (R29) proves the comparison to the bulk mixture with exact weights

\[
w_z=\frac{G_{uz}f_z}
{L\sum_{v\in\mathcal A_j}G_{uv}f_v}.
\tag{R31}
\]

These weights genuinely retain their dependence on \(P\). They need not be replaced by source-independent weights: every branch is \(\mu_{uz}\) with the same root \(u\), and every \(z\) lies outside \(\Lambda_r\). Convexity of TV gives distance at most \(\eta_1(n,\lfloor r/2\rfloor)\) from the mixture to \(\mu_{u\infty}\). The conservative factor two is harmless under the fixed annulus convention. This proves (R2).

## 10. The remaining deficit and the precise local scope

The deficit has the exact expression

\[
d_j^{-1}=
\sum_{z\in\mathcal A_j}\frac{G_{uz}}{V_j}
\frac{S_z}{S_u}\frac{\Omega_u}{\Omega_z}.
\tag{R32}
\]

Two-point relative flatness controls \(S_z/S_u\). The independent bounds \(1\le\Omega_x\le k\) only give constant-factor control of the remaining ratio, and hence of \(d_j\). They do not show \((d_j-1)_+\to0\) on growing annuli.

An annular weighted lower bound on \(f_z\) is enough to control \(\mathcal D_P\); uniform pointwise relative matching would be stronger. Neither input is established here. The exact negative vacuum subtraction in (R17) has a useful sign, but this proof has not shown it cancels the unknown positive deficit.

The new proof removes the old joint modulus from this particular local-marginal budget by keeping the sectors \((uP,0)\) and \((uz,zP)\) throughout. It does not prove joint mixing. For a total-dependent exterior test, the branch expectation still depends on both independent colors, so it cannot be replaced by an expectation under \(\mu_{uz}\) alone.

The manuscript's target-augmented port statistic is also correctly specified: after deleting \(E(W)\) and wiring \(W\), the partition of \(P\cup\{W^*\}\) determines \(\widehat K_W\) from the target block. Dropping the target label does not in general determine the inverse multiplicity. The restricted switch preserves the original two-color total. A switch after adding an auxiliary current need only preserve the enlarged total, which does not automatically preserve that original statistic.

The only quantitative IIC theorem used is the published pair-local estimate for \(n\le R^{\delta_0}\), \(0<\delta_0<1/12\). No later proposed improvement of the regular-scale count or the pair exponent is an input. Even after that pair term and the explicit errors are small, \(\mathcal D_P\) remains. The conclusion is therefore the unconditional inequality (R2), not an established arbitrary-odd-port rate or a first-order conformal response.

## 11. Primary sources and dependency objects

The current switching convention was checked against [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), §2.1, Lemma 2.3, and its finite-source local-limit discussion. Panis's Definition 5.2 supplies the regularity properties used here; Theorem 3.1 supplies the current IIC in \(d\ge3\). One-endedness is not needed.

The pair-source precedent was read with its finite proof in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition A.3, (A.10)–(A.16). This review does not extrapolate that two-source theorem. Equations (R12)–(R18) instead prove the corrected statement with its actual additional source records.

| Dependency | SHA256 | Role |
| --- | --- | --- |
| source-multiplicity-response.md | 83cfc2665a842569385795222eadc4c953f85aefef10040ec3e039db519be5b3 | Finite nonroot source-hit inequality |
| adaptive-spectral-regularity.md | 3c101f452617fae515af5e563d0fab9644ecd86e3ce06bf9c389274329fee60d | Critical envelopes, bridge estimate, and relative transport |
| local-odd-cluster-source-channel.md | d471cd3cdd87995d01569e0925fd86a5050f2f981064b744377c7fbdf4aa187c | Source multiplicity and previously established local odd-source limit |
| growing-window-pair-source-iic.md | ff8fcd45dc523acdc4581e2adb498ae5eb9e6d551aece1de61c13374e69c0a3c | Published pair-local theorem and full-count passage |
| susceptibility-tangent-budget.md | f402206c5d69162d104eb40242e3f39ac7826f40f72243b542ed34699ea21858 | Adoption of the older all-scale full-space susceptibility lower bound |

The susceptibility adoption has Git blob 6aad6cd5c57294c671387475d03064ef6e244fff. It preserves attribution to the original unit's susceptibility-bound.md and susceptibility-growth-refinement.md at commit 21bffd256553e5c1d07b0ba5a71c80418b238a84, blobs 4e52753101323f8d104c95965d2e9829aebdff97 and 291f4e8547cb2201c2b0be9a8de993ea032d4d8b. This manuscript's use of \(\chi_R\ge cR^{4/3}\) is a substitution into the regular-annulus estimate, not a new susceptibility theorem.

## 12. Review history and final verification

The first complete author object read for this review had 32,908 bytes, 724 lines, SHA256 999dbbe201a2d075bf1b91a2135d24083e9d8830971ceaf8d76b2cb231fc344b, and blob 1079e5262fa89ed1f5542ef128d292b2e1a5ec62. The complete finite chain and its initial \(M^2N^{-\kappa}/L^2\) variance budget passed reconstruction. The sole color-order wording issue in §4 was reported to the author and parent and corrected as described in §4 above.

Before this batch was published, the parent identified the applicable older susceptibility input. I independently read its exact full-space scope and checked the \(g_j\ge cR_j^{-5/3}\) consequence, both diagonal sums, and the strengthened powers in (R2), (R25)–(R27). The author incorporated that strengthening into the final object pinned in §1. All affected final sections and their normalizers were read again before this review was frozen.

The reviewer had already supplied targeted independent checks of the component gain and of the two-orientation annular sum before receiving the first frozen manuscript. The full review subsequently checked the entire author file. These collaborative contributions are disclosed; neither author self-review labels nor parent acceptance substitute for the finite calculations above.

No mathematical checker, finite-graph enumeration, sampling, or integer-current truncation was run. Metadata reads were used to identify the exact objects. Only this separate review file was created. All previously published author files, reviews, checkers, reports, and indices were left unchanged.
