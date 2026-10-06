# Independent review of the local odd-cluster source channel

Written 2026-10-06 by the reflected-multipoint branch. This is a complete mathematical review of [local-odd-cluster-source-channel.md](local-odd-cluster-source-channel.md), Sections 1–10, including the finite colored comparison, the critical infinite-volume passage, the local IIC theorem, all three consequences in Section 8, and the six-neighbor constraint. The author file was read in full and was not changed.

## 1. Reviewed snapshot and decision

| Object | Recorded value |
| --- | --- |
| Author file | local-odd-cluster-source-channel.md |
| Length | 31,843 bytes; 672 lines |
| SHA-256 | d471cd3cdd87995d01569e0925fd86a5050f2f981064b744377c7fbdf4aa187c |
| Git blob | 41eafa7271c43aad16f3ea91eda8871e404ea3f0 |
| Previously published dependency snapshot | 24a0185f8b342206a27ef52c0f932224f965604f |

**Decision: accepted.** I found no mathematical correction required in the frozen author text. The additional finite statement preserves both local colors. It strengthens the previously proved comparison of total currents in the exact way needed here. The final application uses Panis only for one independent pair-source current; it does not insert the remote even-source current into an unsupported source pattern.

The conclusion is local total-variation convergence of the actual source current with one fixed near source and any fixed odd number of remote sources. Its consequences concern normalized lattice correlations of fixed local odd observables. The quantitative bound retains two qualitative pair-current moduli. It supplies no first-order spatial response, stress conservation, trace cancellation, scaling dimension, or conformal field construction.

No graph enumeration, mathematical executable, or numerical extrapolation was used in this review. File-size and hash commands only checked the identity of the frozen object. All other notes were read-only.

## 2. Sources and the extent of the independent reading

The following dependencies were checked rather than inferred from the author's assurance:

- [multiple-remote-source-records.md](multiple-remote-source-records.md), complete text: weighted source-hit estimate, its factor one half, the source-cluster exchange, and the boundary-size budget.
- [source-multiplicity-response.md](source-multiplicity-response.md), complete text: root exclusion, the first-entry identity for the exterior port count, the fixed-source critical passage, and the distinction between a sourced local score and an auxiliary vacuum.
- [odd-source-total-current-mixing.md](odd-source-total-current-mixing.md), already completely reviewed at the dependency snapshot; the present argument uses its total-current density and positive-tilt inequality.
- [annealed-domain-mixing.md](annealed-domain-mixing.md), Sections 1–3, for the fixed-source component-record passage and its primary locator.
- [fixed-odd-derivative-matching.md](fixed-odd-derivative-matching.md), the setup and equation (3), solely to verify the stated earlier provenance of the one-remote-source response coefficient.

The primary source [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1#S2.SS1) was reopened at Theorem 2.4, equations (2.8)–(2.10), and Theorem 3.1 with its proof. The complete Section 5 proof had also been read for the preceding independent review. The finite-source component input was independently checked at [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 3.2, footnote 3 and equations (3.10)–(3.11).

For the last application I independently read [Perk, arXiv:1209.0731v4](https://arxiv.org/html/1209.0731v4#S2.SS2), Section 2.2, Lemmas 3–4 and equations (9)–(14), including their proofs. The original Suzuki paper, DOI [10.1016/0031-9163(65)90978-9](https://doi.org/10.1016/0031-9163(65)90978-9), was not obtained in this session. The review does not claim to have read it.

The argument below is an independent normalization and event audit of the new manuscript. The cited qualitative mixing theorem and the previously proved critical bridge estimate remain inputs; this review does not replace them with a claimed new proof of all their supporting results.

## 3. Restricted switching preserves exactly the claimed observation

Use the author's color order

\[
Q_x=\mu_{xP}\otimes\mu_0,\qquad
\gamma_p=\mu_{xp}\otimes\mu_{B_p},
\qquad B_p=P\setminus\{p\}.
\]

The observation is

\[
Y_S=(n_1|_{E(S)},n_2|_{E(S)},N),\qquad N=n_1+n_2.
\]

Outside the internal edge set \(E(S)\), this observation contains only the total current. That restriction is essential: the full colored source sectors are different and are not being compared in total variation.

For fixed total counts \(N\), the complete product weight at a colored split is

\[
w(n_1)w(n_2)
=w(N)\prod_e\binom{N(e)}{n_1(e)}.
\tag{R1}
\]

Label the \(N(e)\) strands on each edge. Every labeling into the two colors has the common factor \(w(N)\); the binomial coefficient counts the labelings yielding a particular integer split. On the event \(\mathcal E_p^S\), choose, using only the fixed total and its labels, a finite set of exterior strands with boundary \(B_p\).

Toggling their colors sends

\[
(xp,B_p)\longleftrightarrow(xP,0).
\]

It leaves every strand on \(E(S)\) untouched, so it preserves the two local integer count vectors separately. It also preserves \(N\), the event, and the chosen strand set. This gives an involution of labeled fibers, not just a comparison of parities.

Before normalization the identity is

\[
\sum_{\partial n_1=xp,\,\partial n_2=B_p}
w(n_1)w(n_2)U(Y_S)\mathbf1_{\mathcal E_p^S}
=
\sum_{\partial n_1=xP,\,\partial n_2=0}
w(n_1)w(n_2)U(Y_S)\mathbf1_{\mathcal E_p^S}.
\]

Dividing by \(Z_0^2\) gives

\[
G_{xp}g_{B_p}E_{\gamma_p}
[U(Y_S)\mathbf1_{\mathcal E_p^S}]
=
g_{xP}E_{Q_x}
[U(Y_S)\mathbf1_{\mathcal E_p^S}],
\tag{R2}
\]

which is exactly author equation (8). The remote correlation is present on both sides before this normalization. No factor involving a small remote source partition has been bounded by one or omitted.

The feasibility indicator is a function of \(N\), not of which color happens to supply the chosen strands. This is what permits a common submeasure after summing over the ports.

## 4. Feasibility, root multiplicity, and common mass

Let \(C\) be a component of a finite total current with sources \(xP\). Its number of \(xP\)-sources is even. If it supports the restriction of a \(B_p\)-subcurrent, its number of \(B_p\)-sources is also even. Therefore its number of sources from

\[
(xP)\mathbin{\triangle}B_p=\{x,p\}
\]

is even. This rules out a component containing exactly one of \(x,p\), and proves

\[
\mathcal E_p^S\subseteq\{x\leftrightarrow p\},
\qquad
L_S=\sum_p\mathbf1_{\mathcal E_p^S}\le K_x.
\tag{R3}
\]

It does not prove the reverse inclusion. The removed internal edges can be needed to realize the even boundary \(B_p\).

Write \(\nu_S=\mathcal L_{Q_x}(Y_S)\). With

\[
S_x=\sum_pG_{xp}g_{B_p}=f_x\Omega_x,
\qquad
a_p=\frac{G_{xp}g_{B_p}}{S_x},
\]

equation (R2) gives, as finite measures on the single space \(Y_S\),

\[
\sum_pa_p\mathcal L_{\gamma_p}(Y_S;\mathcal E_p^S)
=\frac{L_S}{\Omega_x}\nu_S.
\tag{R4}
\]

The left side is dominated by \(\lambda_S\). By (R3), the right side is dominated by

\[
\overline Q_{x,S}=\frac{K_x}{\Omega_x}\nu_S.
\]

Both larger measures have mass one. Hence the two residual measures have the same mass

\[
\rho_S
=1-\frac{E_{Q_x}L_S}{\Omega_x}
=\frac{E_{Q_x}(K_x-L_S)}{\Omega_x}
=\sum_pa_p\gamma_p((\mathcal E_p^S)^c).
\tag{R5}
\]

Subtracting the common positive submeasure proves the stated TV bound, with constant one under the author's convention \(\mathrm{TV}=\sup_E|\mu(E)-\nu(E)|\). This checks all normalizers in author equations (10)–(12).

## 5. The rejection estimate uses only a legitimate spectator comparison

Under \(\gamma_p\), the second current has exactly the sources \(B_p\). If every component of that single current bearing a source avoids \(S\), restrict it to the union of those components. The resulting subcurrent has boundary \(B_p\), retains its actual counts, and uses no edge of \(E(S)\). It certifies \(\mathcal E_p^S\).

At the finite-volume stage these components are finite. In the critical fixed-source stage they are contained in finite marked two-current components, as discussed below. Thus the finite-support requirement in the author's definition is met.

Adding an independent vacuum for the sole purpose of bounding this hit event enlarges the source-bearing union. This yields

\[
\gamma_p((\mathcal E_p^S)^c)
\le
\mathbb P^{B_p,0}(C_{B_p}\cap S\ne\varnothing).
\tag{R6}
\]

The auxiliary current is absent from \(Y_S\), \(K_x\), and \(\widehat K_W\). In particular no extra current is allowed to connect target components across the zero edges used elsewhere.

The weighted source-hit bound has the right factor:

\[
\mathbb P^{B,0}(z\in C_B)
\le
\frac12\sum_{s\in B}\mathbb P^{B,0}(z\leftrightarrow s)
\le
\sum_{\{s,t\}\subset B}
\frac{G_{st}g_{B\setminus\{s,t\}}}{g_B}
\frac{G_{zs}G_{zt}}{G_{st}}.
\tag{R7}
\]

The first inequality uses the even number of sources in a hit component. The second is the ordinary switching formula followed by pairing rooted at \(z\). The factor \(1/2\) removes the two orientations of each pair; it is not lost in passing to the unordered sum.

First entrance into \(S=\Lambda_n\) costs its inner boundary, of size \(O(n^2)\). Since both endpoints in every pair belong to \(B_p\subset P\), all their distances from that boundary are at least \(m-n\). The established bridge bound therefore gives

\[
\rho_{\Lambda_n}
\le C_\kappa n^2\binom{k-1}{2}(m-n)^{-\kappa}.
\tag{R8}
\]

Averaging with the \(a_p\)'s adds no further factor \(k\). Neither this proof nor the bridge input requires the different ports to separate from each other.

For \(k=1\), \(B_p\) is empty, the zero subcurrent certifies feasibility, and the rejection is exactly zero. This verifies the degenerate case without interpreting a nonexistent source component.

## 6. The inverse exterior tilt restores the original source law

The first-entry argument counts a port in \(\widehat K_W\) precisely when its full-current component meets \(W\). Separating the root component from all the other source-bearing components gives

\[
\widehat K_W=K_x+M_W^x.
\tag{R9}
\]

Ports, rather than components or boundary visits, are counted. A component visiting several boundary vertices still contributes each of its ports only once.

All laws under discussion have the same total source set \(xP\). With the marked components finite, \(K_x\ge1\), and therefore

\[
1\le\widehat K_W\le k.
\]

The definition \(h_W=1/\max(1,\widehat K_W)\) also gives a bounded measurable function off this full-measure support. It reads only the total counts outside \(E(W)\), including crossing edges.

Because \(K_x\) and \(h_W\) are measurable on \(Y_S\),

\[
h_W\overline Q_{x,S}
=\frac{K_x}{\Omega_x\widehat K_W}\nu_S
=\frac{1-M_W^x/\widehat K_W}{\Omega_x}\nu_S.
\tag{R10}
\]

Its mass is \((1-e_x(W))/\Omega_x\), where \(e_x(W)=E_{Q_x}(M_W^x/\widehat K_W)\). Thus

\[
\nu_S=(1-e_x(W))T_{h_W}\overline Q_{x,S}
+\frac{M_W^x}{\widehat K_W}\nu_S.
\tag{R11}
\]

The last term is a positive measure of mass \(e_x(W)\). This proves the first error in the author's restoration step without any sign estimate on a covariance.

The common positive tilt is \(k\)-Lipschitz in TV. One direct verification writes two probability measures as a common part of mass \(1-\delta\) plus residuals of mass \(\delta\). After multiplying by \(h\), the overlap of the normalized measures has complement at most

\[
\frac{\delta\,\sup h}
{(1-\delta)\inf h+\delta\sup h}
\le \frac{\sup h}{\inf h}\delta.
\]

Together with (R5) and (R11), this gives

\[
\mathrm{TV}(\nu_S,T_{h_W}\lambda_S)
\le e_x(W)+k\rho_S.
\tag{R12}
\]

There is also an exact normalization equality worth retaining. Ordinary switching equates the total-current marginal of \(\lambda_S\) and \(\overline Q_{x,S}\). Since \(h_W\) reads only that total,

\[
\lambda_S(h_W)=\overline Q_{x,S}(h_W)
=\frac{1-e_x(W)}{\Omega_x}\ge\frac1k.
\tag{R13}
\]

The approximation in (R12) does not require replacing this denominator by an approximate one. Equations (18)–(21) of the author file are correct.

## 7. Fixed-source infinite-volume passage

The order of limits is essential and is respected:

\[
\text{finite graph identities}
\quad\longrightarrow\quad
\text{critical free law with fixed }x,P,S,W
\quad\longrightarrow\quad
\text{escape of }P.
\]

For the first passage, let \(C\) be the union of all total-current components meeting the finite source set \(xP\). Under \(Q_x\), these marked components are almost surely finite. Ordinary infinite switching gives

\[
\mathcal L_{\gamma_p}(N)
=\mathcal L_{Q_x}(N\mid x\leftrightarrow p),
\]

with strictly positive conditioning probability. Thus the same finiteness holds under every branch. This uses the established two-current input, not a new assertion concerning arbitrary three-current unions.

For a fixed finite candidate \(C_0\) containing \(xP\), the event \(C=C_0\) specifies zero total counts across its finite boundary and that every internal support component meets the source set. It is a finite-coordinate event. On that record, \(K_x\), the relevant port connections, and \(\mathcal E_p^S\) are decided by the finite total inside \(C_0\). Any extraneous source-free portion of an admissible subcurrent outside \(C_0\) can be discarded.

Consequently a bounded cylinder of \(Y_S\), multiplied by the record and its feasibility indicator, is still a bounded cylinder. The normalized finite identity (R2) passes to the limit on each such record. To sum records, first choose finitely many of them carrying all but an arbitrarily small amount of limiting mass under each law; finite-box convergence of this finite collection controls the discarded mass in sufficiently large boxes. This is enough to justify the sum without presupposing a volume-uniform source-component tail.

Cylinder identities then extend to finite measures on the observation space. This validates the author's infinite versions of (8) and (12), after which the bounded tilts and TV inequalities are ordinary measure statements.

The finite-support clause in \(\mathcal E_p^S\) prevents any proposed switching at infinity. The IIC enters only later as a local limit. The proof never asks its infinite component to have one end or to obey the finite-component parity argument.

## 8. Conditioning the spectator before applying Panis

For a fixed observation scale \(n\), the author defines the actual pair-current mixing coefficient \(\mathfrak c_n(R)\) and the local IIC TV error \(\eta_n(m)\) in equations (23)–(24). Panis's inner/outer mixing and far-endpoint stability give their qualitative convergence to zero.

The edge convention is correct. If Panis supplies an outer scale \(N_0\), choose \(R\ge N_0+1\). A nearest-neighbor edge not wholly inside \(\Lambda_R\) then has both endpoints outside \(\Lambda_{N_0}\). The allowed exterior includes all crossing edges used by \(\widehat K_W\); no unobserved layer has been silently discarded.

In each branch \(\gamma_p\), fix the entire second current. Independence leaves the first current with exactly the law \(\mu_{xp}\). The function

\[
h_{n_2}(n_1)=h_W(n_1+n_2)
\]

is an exterior function of this first current and has values in \([1/k,1]\). Its level sets are therefore legitimate outer events in the one-current version of Panis's theorem. For a local first-color event \(E\), layer-cake integration gives

\[
\left|
E_{\mu_{xp}}[\mathbf1_Eh_{n_2}]
-\mu_{xp}(E)E_{\mu_{xp}}h_{n_2}
\right|
\le \mathfrak c_n(R).
\tag{R14}
\]

This is uniform in the fixed second configuration, so it can be integrated against its actual multi-source law. No source condition is being placed on the spectator by the mixing theorem.

Let \(d_W=\sum_pa_pE_{\gamma_p}h_W\). Subtract the IIC marginal after summing (R14):

\[
\begin{aligned}
&\left|
\frac{\sum_pa_pE_{\gamma_p}[\mathbf1_Eh_W]}{d_W}
-\mu_{x\infty}(E)
\right|\\
&\qquad\le
\frac{\mathfrak c_n(R)}{d_W}
+\frac{\sum_pa_pE_{\gamma_p}h_W\,
|\mu_{xp}(E)-\mu_{x\infty}(E)|}{d_W}\\
&\qquad\le k\mathfrak c_n(R)+\eta_n(m).
\end{aligned}
\tag{R15}
\]

The second term uses normalized positive weights. It therefore does not acquire another factor \(k\). This confirms the constants in equations (26)–(28).

The uniform estimate ranges over all events of the full integer count vector on finitely many edges. The local current IIC is a probability measure on that countable coordinate space, and the uniform endpoint-stability estimate can be passed to it event by event with the same error. Thus the conclusion is local TV convergence, not just convergence of a selected set of parity observables.

Combining (R8), (R12), and (R15) gives the author bound exactly:

\[
\begin{aligned}
\mathrm{TV}\bigl(\mu_{xP}|_{E(\Lambda_n)},\mu_{x\infty}|_{E(\Lambda_n)}\bigr)
\le{}&
C_\kappa R^2\binom{k}{2}(m-R)^{-\kappa}\\
&+C_\kappa k n^2\binom{k-1}{2}(m-n)^{-\kappa}
+k\mathfrak c_n(R)+\eta_n(m).
\end{aligned}
\tag{R16}
\]

For fixed \(n,k\), choosing \(R=\lfloor m^{\kappa/4}\rfloor\) eventually gives \(n+1\le R<m\). Its first error is \(O(m^{-\kappa/2})\), the second is \(O(m^{-\kappa})\), and both qualitative moduli tend to zero. The choice yields no polynomial rate for the complete right side.

### Boundary of the primary audit

The prior [independent mixing review](review-odd-source-total-current-mixing.md) records the checks on Panis v1's Section 5: the complement required on the left of (5.10), the current-to-FK inequality after sprinkling in (5.25), and the order in which scales are chosen. The present application uses the qualitative theorem with those checks retained. It does not import the quantitative \(d\ge4\) step from Aizenman–Duminil-Copin. Their regular-scale concentration input was read at Proposition 6.6; no independent reproving of every regular-scale lemma is claimed here.

## 9. Bounded local source toggles and their limits

For a fixed finite edge set \(H\) with \(\partial H=A\triangle\{x\}\), the parity expansion is

\[
Z_T=\left(\prod_e\cosh J_e\right)
\sum_{\partial\eta=T}\prod_e(\tanh J_e)^{\eta(e)}.
\]

The map \(\eta\mapsto\eta\triangle H\) is a bijection of the constrained parity fibers, with weight ratio

\[
\Psi_H(\eta)=\prod_{e\in H}(\tanh J_e)^{1-2\eta(e)}.
\]

Hence

\[
E_{\mu_T}\Psi_H=\frac{Z_{T\triangle\partial H}}{Z_T}.
\tag{R17}
\]

This proof includes all integer counts through the cosh/sinh sums. It does not toggle the value of an integer count by one with an incorrect factorial weight.

The fixed positive bound

\[
\tau_H\le\Psi_H\le\tau_H^{-1},
\qquad \tau_H=\prod_{e\in H}\tanh J_e>0,
\]

makes (R17) a bounded-cylinder identity in the critical infinite-volume limit. With \(T=xP\), the new source set is \(A\cup P\), including when \(x\in A\). The local TV theorem therefore gives

\[
\frac{g_{A\cup P}}{g_{xP}}
\longrightarrow E_{\mu_{x\infty}}\Psi_H.
\tag{R18}
\]

The error is the score oscillation times (R16). The local source partition may become very small as \(P\) escapes; this causes no loss because it was handled exactly before the bounded score was used.

Different finite joins with the same boundary have identical finite-source expectations for every \(P\), so their IIC expectations agree. Fixed-root transport proves anchor independence. The coefficient is the earlier one-remote-source coefficient, now with uniformity for arbitrary fixed odd port cardinality and unrestricted remote geometry.

## 10. Spin bounds, symmetry, and separated clusters

The two bounds in author equation (35a) are correctly normalized. For a fixed \(z\) and a remote singleton \(p\), GKS gives

\[
g_{A\cup\{p\}}\ge g_{A\triangle\{z\}}G_{zp}.
\]

Pairing rooted at \(p\) gives

\[
g_{A\cup\{p\}}\le\sum_{a\in A}G_{ap}g_{A\setminus\{a\}}.
\]

Divide by \(G_{xp}\), then use the fixed-root pair ratios. Every fixed even correlation in the lower bound is positive in the specified finite-temperature connected lattice. Thus

\[
0<g_{A\triangle\{z\}}
\le\ell(A)\le\sum_{a\in A}g_{A\setminus\{a\}}\le |A|.
\tag{R19}
\]

The Walsh expansion makes \(\ell\) a well-defined real linear functional on fixed local odd spin functions. Translation and cubic invariance follow by applying the corresponding lattice symmetry to numerator, denominator, and escaping port set, then using anchor independence. This argument asserts no continuous rotational symmetry.

The occurrence-list extension is valid: modulo-two reduction of an odd list leaves a nonempty odd set, and a bounded list length gives finitely many possible surviving cardinalities. It does not replace integer-current counts by spin multiplicities.

For equation (37a), start with monomial clusters. Their translated supports and all the selected center spins are disjoint from the other clusters for sufficiently large separation. At each replacement, the other clusters contribute an odd remote source set of bounded cardinality. The uniform theorem gives a positive local quotient tending to \(\ell(A_j)\). Their product telescopes against the common center-spin denominator.

For general odd functions, expand all clusters first. There are finitely many monomial products, each with the same final denominator and a finite limiting product of local coefficients. The uniform bounds on these local quotients justify taking the finite signed sum. This also proves the statement when some \(\ell(F_j)\) is zero: no error estimate is divided by that value.

The result concerns fixed microscopic cluster shapes separated from one another. Allowing their sizes to grow would require new control of the parity-score constants and of the dependence on the observation window.

## 11. The response functional is not a bounded spin measure

The short norm argument is valid independently of the current representation once the fixed local response limits are available.

For \(W=\Lambda_R\), define the finite boundary function

\[
B_R(\tau)=\langle\sigma_0\rangle_W^\tau.
\]

It is an odd function of finitely many boundary spins. When \(P\) is beyond that boundary, the DLR specification gives

\[
g_{0P}=\langle B_R(\sigma_{\partial_{\mathrm{out}}W})\sigma_P\rangle.
\]

At fixed \(R\), pass to the odd-source response limit to obtain \(\ell(B_R)=1\). Boundary monotonicity and spin flip give

\[
\|B_R\|_\infty\le m_W^+(0).
\]

Therefore

\[
\|\ell\|_{\mathrm{odd}(\partial_{\mathrm{out}}W),\,\infty\to\mathbb R}
\ge \frac{1}{m_W^+(0)}\longrightarrow\infty
\tag{R20}
\]

by critical continuity. The order of limits is again fixed support first. Every fixed-support space is finite-dimensional, so this is consistent with boundedness on each such space.

Integration against a finite signed measure would be bounded by its total variation uniformly over all bounded local functions. Equation (R20) excludes that extension. It does not conflict with the probability interpretation of the local current IIC, because the map from an odd spin observable to its current score is not a positive bounded identification of the full spin algebra.

## 12. Six-neighbor coefficients and the contact restriction

For the six neighboring spins, permutation symmetry and spin-flip oddness leave the three Walsh sums \(E_1,E_3,E_5\). Let \(T_j=\tanh(j\beta)\). The three neighbor configurations with positive sums \(6,4,2\) yield

\[
\begin{pmatrix}
6&20&6\\
4&0&-4\\
2&-4&2
\end{pmatrix}
\begin{pmatrix}a_1\\a_3\\a_5\end{pmatrix}
=
\begin{pmatrix}T_6\\T_4\\T_2\end{pmatrix}.
\]

The matrix is nonsingular. Solving gives

\[
a_1=\frac{T_6+5T_2+4T_4}{32},\quad
a_3=\frac{T_6-3T_2}{32},\quad
a_5=\frac{T_6+5T_2-4T_4}{32}.
\tag{R21}
\]

With \(s=\tanh(2\beta)\), the addition formulas reduce these to author equation (38), including \(a_3<0<a_1,a_5\) for \(\beta>0\). The zero-sum case and sign reversal complete the identity without an enumeration. This is the known conditional expansion verified in the cited Perk lemmas; it is not a new critical closure.

The residual \(r_0=\sigma_0-m_0\) is orthogonal to every function not involving \(\sigma_0\), so its remote odd-source response vanishes exactly. Applying the local response functional and the cubic orbits gives the stated counts:

- eight triples choose one neighbor from each axis;
- twelve triples choose one opposite pair and one perpendicular neighbor;
- all six five-neighbor sets lie in one cubic orbit.

Thus author equation (39), with coefficients \(8,12,6\), follows from \(\ell(\sigma_z)=1\) and \(\ell(r_0)=0\).

Writing \(\Delta_{\mathrm{lat}}\sigma_0=\sum_{|e|=1}\sigma_e-6\sigma_0\), the displayed identity

\[
\mathcal N_0=(1-6a_1)\sigma_0-a_3E_3-a_5E_5
=a_1\Delta_{\mathrm{lat}}\sigma_0+r_0
\tag{R22}
\]

has the correct signs. Its consequence \(\ell(\mathcal N_0)=0\) removes a leading remote response coefficient. It is not a bound on a derivative-scaled remainder.

The final contact warning is also exact:

\[
E[\sigma_0r_0]
=E[1-m_0^2]
\ge\operatorname{sech}^2(6\beta_c)>0.
\tag{R23}
\]

For completeness, if \(F=F_0+\sigma_0F_1\) with \(F_0,F_1\) independent of \(\sigma_0\), then

\[
E[r_0F\mid\sigma_{\ne0}]=(1-m_0^2)F_1.
\]

This shows precisely why a separated conditional identity cannot be multiplied by an overlapping spin and then used without its contact term. The author's scope statement is consistent with the previously proved Boolean Ward and contact-score obstructions.

## 13. Final assessment

The additional information comes from preserving local colors in the restricted switching fiber. The probability of losing that fiber is controlled using the remote even-source current itself, with a vacuum only in an auxiliary upper bound. The inverse exterior multiplicity then recovers the target law, and conditioning the spectator makes the one-current mixing theorem applicable.

All of those steps retain complete counts, source sets, positivity, normalizers, and the required window geometry. The critical application has a justified fixed-source passage, followed by uniform port escape. The spin consequences use bounded local scores and finite Walsh algebra, so no unbounded likelihood or hidden rare-event division remains.

The accepted result extends the actual local odd response to arbitrary fixed odd remote source sets and supplies a source-colored local IIC theorem. Its scalar coefficients and local DLR relation do not determine the rate of the next response channel. The new manuscript correctly leaves that first-order and conformal question open.
