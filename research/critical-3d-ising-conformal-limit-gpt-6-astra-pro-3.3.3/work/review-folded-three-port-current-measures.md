# Root review of the native three-port reflected-current measures

Date: 2026-10-06. **Verdict: accepted as stated.** The complete author manuscript, Sections 1–9 and equations (1)–(24), was read and checked. The source change of measure, the four-term reflected defect decomposition, the two interpretations of its partition ratio, and the full-box exponential lower bound are correct under the stated finite-graph hypotheses. The manuscript does not prove the remaining reflected inequality.

The reviewed artifact is [folded-three-port-current-measures.md](folded-three-port-current-measures.md).

| Property | Frozen value |
| --- | --- |
| Bytes | 26771 |
| SHA256 | a2d07e0cb5702012ca43755b3d53234286cad5f4ade8b14b3bc8b9f969183c8d |
| Git blob | b887a63cf43dd1becfe02c83a7d8136a2440692f |

Root had supplied separate checks of the component normalizers and central-domain recoloring during the author's derivation. This participation is disclosed: the present review is not an additional external certification of those same contributions. It records a complete check of the final text, including the later source decomposition, the central spin formula, the exact subdivision constants, and the full-box interpolation. No current enumeration, numerical test, or checker replay was performed. The frozen author text was not modified.

## 1. The graph and current conventions are sufficient

The setup is finite, zero field, ferromagnetic, and reflection invariant. The fixed separator is \(H\), and no edge joins the two strict halves. Thus a positive-half record \(C\) and its reflection are disjoint, with no edge directly between them. Their complement \(D_C\) contains the separator. These properties justify both the source factorization and the two-domain recoloring later in the note.

Current partitions use normalized spin counting measure:

\[
Z_0(F)=2^{-|V(F)|}\sum_{\sigma_{V(F)}}
\exp\!\left(\sum_{e\in E(F)}J_e\sigma_{e_-}\sigma_{e_+}\right).
\]

Consequently, an isolated spin contributes one. This convention is retained when comparing \(G\), \(E_C=G\setminus C\), \(\theta E_C=G\setminus\theta C\), and \(D_C\). No volume-dependent factor of two is lost.

Normalized source laws are only used when their source partitions are positive. A connected positive-coupling record supports every even source set: take paths pairing the sources and add twice a spanning tree to obtain a current with the required boundary and connected support. This observation also justifies the connected-record denominators used in the three-port law. For zero source partitions on a deleted exterior, the author retains the unnormalized factorization instead of conditioning on an impossible event.

## 2. The exact change of measure includes the correct exterior factors

For even \(A\subset C\), the folded single-current record has inside restrictions with sources \(A,0\), connected union on \(C\), and one vacuum current on \(D_C\). Its probability is

\[
\frac{\mathcal B_C(A)Z_0(D_C)}{Z_A(G)}.
\tag{R1}
\]

For the ordinary root component under
\(\mathbf Q_A^G=\mu_A^G\otimes\mu_0^G\), all crossings of \(C\) vanish in both currents. Each remaining exterior current is vacuum, now on \(E_C\). The probability of that same vertex record is

\[
\frac{\mathcal B_C(A)Z_0(E_C)^2}{Z_A(G)Z_0(G)}.
\tag{R2}
\]

The ratio of (R1) to (R2) is precisely

\[
\Xi_C=\frac{Z_0(G)Z_0(D_C)}{Z_0(E_C)^2}.
\tag{R3}
\]

Reflection invariance identifies the two one-sided vacuum partitions; it does not identify the single folded current with two independent currents. Equation (R3) is the factor needed to relate their component records.

If the source set is \(uabc\), but the record contains only one port \(p\), the remaining pair \(q,r\) stays outside. The ordinary two-current record then contains
\(Z_{qr}(E_C)Z_0(E_C)\), whereas the folded record contains \(Z_{qr}(D_C)\). Their ratio is

\[
\Xi_C\frac{g_{qr}^{D_C}}{g_{qr}^{E_C}},
\]

when the denominator is positive. If \(Z_{qr}(E_C)=0\), then \(Z_{qr}(D_C)=0\) by domain monotonicity or direct absence of a connecting path. Both full-source record weights vanish. This does not make the corresponding pair-source positive contribution vanish, and the manuscript correctly keeps that contribution without dividing by the zero exterior moment.

## 3. All four terms of the reflected defect are retained

The previously checked folded switch gives

\[
G_{up}-G_{u'p}=G_{up}\mu_{up}^G(\mathcal N),
\qquad
f_u-f_{u'}=f_u\mu_{uabc}^G(\mathcal N).
\]

For the pair-source law the root component necessarily contains \(p\). Splitting its positive-half records by the total number of ports in them gives exactly three cases.

* On a one-port record, the four-source subtraction has the same inside factor \(\mathcal B_C(up)\). The remaining positive difference is \(h_p-g_{qr}^{D_C}\), yielding \(L_1\).
* On a two-port record, the proposed four-source inside boundary has odd cardinality and its current weight is zero. The entire pair term survives as \(L_2\).
* On a three-port record, the three pair-source terms give \(M\), and the full-source term gives \(T\).

These are precisely the author's definitions, and hence

\[
\mathcal W=L_1+L_2+M-T.
\tag{R4}
\]

The spectator \(h_p=G_{qr}^G\) stays in the original unconditioned graph. The positivity of \(L_1\) follows from \(G_{qr}^G\ge g_{qr}^{D_C}\). The other three quantities are nonnegative by their definitions. In particular, the two-port budget has not been removed.

Equation (R1) also proves

\[
T=f_u\mu_{uabc}^G(\mathcal N,\ P\subset\widehat C)
\le f_u\mu_{uabc}^G(\mathcal N)
=f_u-f_{u'}.
\tag{R5}
\]

This is a bound on a full-source weighted mass. It does not identify \(T\) with a vacuum probability.

## 4. The routing-failure kernel and the all-three-port normalization

Fix a record \(C\) and an exterior pair \(q,r\). Under
\(\mu_{qr}^G\otimes\mu_0^{D_C}\), restrict the total to \(E(D_C)\). The event that it supports a \(qr\)-subcurrent is, for a pair, connection inside that restricted graph.

At fixed exterior counts and fixed labeled total inside \(D_C\), switch a supported \(qr\) subcurrent between the two colors. The output source sectors are \(0\) on \(G\) and \(qr\) on \(D_C\), where the event is automatic. The unnormalized identity therefore has masses

\[
Z_{qr}(G)Z_0(D_C)\,\mathsf r_{qr}(C)
=Z_0(G)Z_{qr}(D_C).
\tag{R6}
\]

It follows that \(\mathsf r_{qr}(C)=g_{qr}^{D_C}/G_{qr}^G\). When the central source partition is zero, (R6) says the event has probability zero without introducing a normalized central source law. When either endpoint is absent from \(D_C\), declaring the event false matches the required two-port and three-port cases.

Thus all the positive terms in (R4) combine into the stated conditional routing-failure expectation. The auxiliary currents are drawn after \(C\) is fixed, so their law is a finite probability kernel depending on that record. No simultaneous current realization on all random deleted domains is assumed.

For \(T>0\), the law \(\pi_3\) is the folded \(uabc\)-source record conditioned on \(\mathcal N\) and on all ports belonging to the root component. The ratio of a pair contribution to the corresponding full-source contribution is

\[
r_p(C)=\frac{\mathcal B_C(up)}{\mathcal B_C(uabc)}.
\]

This proves the author's equivalent formula

\[
\mathcal W=L_1+L_2+
T\left(E_{\pi_3}\sum_p h_pr_p(C)-1\right).
\tag{R7}
\]

If a connected positive-weight pair record contains all three ports, the spanning-tree argument in Section 1 also supplies a positive full-source connected record on the same \(C\). Consequently \(T=0\) forces \(M=0\), as used in the manuscript.

On the event that the two inside currents connect all vertices of \(C\), a \(qr\)-path is supported. Switching along it leaves that complete-connectivity event unchanged and gives

\[
\mathcal B_C(uabc,0)=\mathcal B_C(up,qr).
\]

Expanding these two masses into normalized source laws yields

\[
r_p(C)=
\frac{1}{g_{qr}^{G[C]}}
\frac{(\mu_{up}^{G[C]}\otimes\mu_0^{G[C]})(\mathcal K_C)}
{(\mu_{up}^{G[C]}\otimes\mu_{qr}^{G[C]})(\mathcal K_C)}.
\tag{R8}
\]

All the normalizers cancel in the displayed direction. For a three-arm tree of arm length \(m\), the numerator event in (R8) has probability \(t^{4m}\), the denominator event has probability one, and \(g_{qr}^{G[C]}=t^{2m}\). This gives \(r_p=t^{2m}\), agreeing with the earlier exact connected-current weights.

The manuscript correctly distinguishes this internal switch from a switch using an additional full-graph spectator. The latter can change which vertices lie in the old root component. Its old domain and \(\Xi_C\) then cannot simply be kept fixed.

## 5. The central spin formula uses GKS in its applicable form

Summing the spins on \(C\), with normalized counting measure, gives the function \(\Phi_C\) of the remaining \(D_C\) spins. Because there are no \(C\)-to-\(\theta C\) edges, the full partition has the exact form

\[
Z_0(G)=Z_0(D_C)\langle\Phi_C\Phi_{\theta C}\rangle_{D_C}.
\]

The two one-sided partitions have the respective single factors. Division therefore gives

\[
\Xi_C=
1+\frac{\operatorname{Cov}_{D_C}(\Phi_C,\Phi_{\theta C})}
{\langle\Phi_C\rangle_{D_C}\langle\Phi_{\theta C}\rangle_{D_C}}.
\tag{R9}
\]

For each incident or internal edge, expand its Boltzmann factor as
\(\cosh J_e(1+\tanh J_e\,\sigma_x\sigma_y)\). Summing over the spins of \(C\) retains precisely the terms of even degree at each vertex of \(C\). Their remaining monomials on \(D_C\) have even total cardinality and nonnegative coefficients. Thus both \(\Phi\)'s are nonnegative linear combinations of even spin monomials.

Applying GKS to each pair of those monomials proves that the numerator covariance in (R9) is nonnegative. This proves \(\Xi_C\ge1\). The argument does not use coordinatewise monotonicity of \(\Phi_C\); that monotonicity would generally be false for an even spin polynomial.

## 6. The parity-compatibility identity has a reversible labeled switch

For fixed \(C\), take \(n\sim\mu_0^G\) and \(m\sim\mu_0^{D_C}\), independently. All counts outside \(D_C\) belong to \(n\). The set \(T_C\) is the set of central vertices receiving odd current from \(C\), and is determined by the total multigraph outside the central domain.

Summing the zero source parity over \(C\) shows that \(|T_C|\) is even. The event \(\mathscr E_C\) asks that each central total-support component contain an even number of \(T_C\) vertices. Isolated central vertices must be included; the manuscript does include them. Pairing marks within each support component proves equivalence with the existence of a supported \(T_C\)-subcurrent.

At fixed labeled total, move every strand incident to \(C\) into the second color. Its new boundary on \(D_C\) is \(T_C\) in both colors. Switching an internal \(T_C\)-subcurrent cancels both boundaries, producing vacuum currents on \(E_C\) and \(\theta E_C\). The first color has no strands at \(C\), and the second has no strands at \(\theta C\).

Conversely, for such a pair of output vacuum currents, the second current restricted to \(D_C\) has boundary \(T_C\). It witnesses the same compatibility event. A selected internal subcurrent depending only on the fixed labeled total reverses the transformation.

Inside the common domain, the factorial weights are counted by equal-weight labeled colorings. Outside it, every strand has a forced color before and after the transformation. Hence the unnormalized sum over compatible inputs is \(Z_0(E_C)Z_0(\theta E_C)\). Division gives

\[
(\mu_0^G\otimes\mu_0^{D_C})(\mathscr E_C)=\Xi_C^{-1}.
\tag{R10}
\]

Plane edges are ordinary common-domain edges in this experiment with two independent currents. They have no doubled-count constraint inherited from the separate folded-single-current construction.

If compatibility fails, a central support component receives odd flux from \(C\). Its total boundary parity forces odd flux from \(\theta C\) as well, yielding a connection through that component. A connection with only positive even crossing flux need not violate compatibility. Therefore replacing \(\mathscr E_C\) by an event of no ordinary crossing would be incorrect. The manuscript retains the precise parity event and its probability in the denominator.

## 7. The full-box exponential lower bound retains the subdivision constants

Take \(C\) to be the entire positive half of an original bond-reflected graph \(\Lambda\), then subdivide every matching cross edge. The central domain consists of the independent midpoint spins.

For an original cross coupling \(J_e\), its subdivision parameter satisfies \(\tanh^2L_e=\tanh J_e\). Summing the midpoint in the full graph produces the multiplicative factor \(e^{J_e}\). In the two one-sided graphs, summing its pendant occurrence produces a combined factor

\[
\cosh^2L_e=e^{J_e}\cosh J_e.
\]

The ratio is therefore \(1/\cosh J_e\), and all midpoint constants give exactly

\[
\Xi_C=
\frac{Z_0(\Lambda)}
{Z_0(\Lambda_+)Z_0(\Lambda_-)\prod_{e\in\mathcal I}\cosh J_e}.
\tag{R11}
\]

There is also a direct check of (R11): requiring every original matching-edge count to be even leaves vacuum currents separately in the two halves and contributes the product of their even-count sums. Thus its vacuum probability is the reciprocal of (R11).

In the specified full box, each interface row contains \(2L+1\) vertices and therefore \(L\) disjoint nearest-neighbor pairs. There are \(2L+1\) rows, giving \(N_L=L(2L+1)\) disjoint crossing plaquettes. With only their two internal-half edges retained, and with every matching coupling kept at \(J\), the other components are single matching bridges or isolated vertices.

For one plaquette,

\[
Z_0(\square)=\cosh^4J+\sinh^4J.
\]

The denominator in (R11) contributes \(\cosh^4J\), so the plaquette contributes \(1+\tanh^4J\). Bridges and isolated vertices contribute one. This proves the exact sparse-interpolation value \((1+\tanh^4J)^{N_L}\).

Next increase each missing internal-half edge and its reflected partner together. Reflection invariance and differentiation of (R11) give

\[
\frac{d}{dJ_e}\log\Xi_C
=2\left(G_e^\Lambda-G_e^{\Lambda_+}\right)\ge0.
\tag{R12}
\]

The last inequality is GKS domain monotonicity. It holds throughout the interpolation, with continuity at zero couplings. The cross-edge cosine factors remain fixed. Restoring every internal coupling consequently proves

\[
\Xi_{C_L}\ge
(1+\tanh^4J)^{L(2L+1)}
\tag{R13}
\]

in the final complete uniform box.

The positive half is connected at that final coupling assignment. A count-two spanning tree on \(C_L\), with zero counts elsewhere, realizes it as a positive-probability folded vacuum record. Adding paths pairing four marked sources inside \(C_L\) gives a positive source record as well. The fact that the intermediate sparse positive half was disconnected does not invalidate the interpolation: only the partition ratio was used there.

Thus (R13) is an obstruction inside full three-dimensional boxes, including \(J=\beta_c\), and not merely in a thin embedded graph. It proves unboundedness of the pointwise factor on admissible records. It does not give a lower bound on their weighted contribution after averaging, nor disprove uniform integrability.

## 8. Primary reading and the remaining finite-to-infinite boundary

The complete frozen folded-domain input had already been read against Aizenman's Part III, [arXiv:2509.02850v3](https://arxiv.org/html/2509.02850v3), Appendix D–F. For this review, the root additionally opened and read [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 3.1, Definitions 3.1–3.2, Lemma 3.3, and its different-domain paragraph; and [Duminil-Copin–Lis–Qian, 2021XORII.pdf](https://www.unige.ch/~duminil/publi/2021XORII.pdf), Section 2.1, especially the labeled switching principle in Lemma 2.2. Those passages supply the source and subcurrent conventions. The domain normalizers and the actual bijections needed here are proved directly above. No two-dimensional conformal or four-dimensional triviality result is imported.

GKS and its edge derivative are applied to finite spin laws with nonnegative pair couplings. Their statement and domain comparison were also checked in [van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), Section 2.1. No one-arm exponent enters (R13).

The manuscript correctly distinguishes two possible passages. A proved uniform finite-box spin inequality \(\mathcal W\ge0\) would pass through fixed-mark free-state limits of bounded spin moments. The weighted current identities require more: almost sure finiteness of a limiting ordinary source component alone does not dominate the volume-dependent weights \(\Xi_C\). Even their finite normalized mass bound is only an \(L^1\) bound, which does not by itself imply uniform integrability.

The remaining target is the source-weighted comparison in author equation (13), equivalently (R4) or (R7). The proof now specifies all graph domains, source laws, positive budgets, and the parity factor that a further argument must control. No amendment of the reviewed manuscript is required, and the full matching-reflection and original conformal-limit objectives remain unresolved.
