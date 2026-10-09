# Response at shared cores, a cubic cross-edge certificate, and source-port cost

Unit: Ising 3.3.9. Batch 10. Author: cycle_scale.

## Status

Three finite results are proved below.

1. An all-even-source edge coefficient inequality on a core lifts to arbitrary ferromagnetic source blocks attached at single core vertices. In particular, any core, with arbitrary size and genuine crossing interactions, has the complete coefficient and actual-field comparison when its physical source enters through at most five such ports.
2. A specific nearest-neighbor subgraph of the unit cube has an exact all-even-source certificate with a genuine cross-edge between the two former channels. The certificate is valid for a two-parameter family, includes every nontrivial six-source placement, and then transfers to arbitrary strength of the response edge. It is a finite polynomial proof, not a report that random samples failed to find a counterexample.
3. In the actual original-lattice source normalization, arbitrary changes of a core have a variance and fourth-deficit budget in terms of the transmitted source mass at its ports. A bounded number of active ports cannot give a macroscopic coupling-response increment, even if the core and its attached blocks have arbitrarily many internal cycles.

These results do not provide a positive original critical fourth amplitude. The scale budget is included so that the new finite cross-edge certificate is not mistaken for that missing mechanism. The general EF13 inequality and the complete three-dimensional conformal-limit problem remain open here.

The batch began by rereading AGENTS.md and the complete ENTRY.md, input/problem.md and input/README.md. AGENTS2.md was not read. Previous manuscripts remain frozen. The read-only peer frontier is 1b13e762a9e22e6ad3301324844fcd07a5fa73c1; no new theorem from another unit is used.

## 1. Finite notation and adopted interfaces

All graphs in the finite arguments have free boundary, zero background field, finite nonnegative pair interactions, and no multi-spin interactions. For an even set \(A\) of distinct physical vertices, write
\[
G_A=\langle\sigma_A\rangle,\qquad
C_e(A)=\operatorname{Cov}(\sigma_u\sigma_v,\sigma_A)
=G_{A\triangle\{u,v\}}-G_{uv}G_A,\qquad e=uv.
\tag{CR1}
\]
The derivative with respect to a prospective coefficient \(J_e=0\) has this same covariance formula. GKS gives \(G_A,C_e(A)\ge0\).

For a specified source region \(Q\), the coefficient property at \(e\) is
\[
C_e(A)\le
\sum_{\{i,j\}\subset A} C_e(ij)G_{A\setminus\{i,j\}},
\qquad A\subset Q,\quad |A|\text{ even}.
\tag{CR2}
\]
It need not hold for source sets outside \(Q\).

The reviewed finite interface from work/fourth-order-transfer.md proves (CR2) for \(|A|\le4\) on every finite pair ferromagnet, including overlap with edge endpoints. Its provenance remains the finite four-state clock proof attributed there to Defect. Also, on every such graph, when \(u,v\in A\), the single pair \(\{u,v\}\) suffices: with \(B=A\setminus\{u,v\}\) and \(g=G_{uv}\),
\[
C_e(uv)G_B-C_e(A)
=g(G_A-gG_B)\ge0.
\tag{CR3}
\]
No general six-point or higher-cumulant coupling sign is assumed.

The common edge-removal identity from SR4--SR6 of work/six-source-response.md is
\[
C_{e,t}(A)=\frac{1-t^2}{(1+tG^0_{uv})^2}C_{e,0}(A),
\qquad t=\tanh J_e.
\tag{CR4}
\]
Every remaining even correlation increases with \(J_e\). Hence a coefficient inequality proved at \(J_e=0\) transfers to every finite \(J_e\ge0\). This identity was independently communicated by patch_response and reconstructed in the preceding batch; its attribution is retained.

For a fixed nonnegative linear source \(M_w\), let
\[
V_H=E_H M_w^2,\qquad
D_H=-\kappa_{4,H}(M_w)=3V_H^2-E_H M_w^4.
\]
The adopted finite four-order comparison is
\[
0\le D_+-D_-\le3(V_+^2-V_-^2)
\tag{CR5}
\]
under coordinatewise ordered nonnegative pair couplings with the source held fixed.

## 2. General lifting from a core to actual source blocks

Let \(\Gamma\) be any finite core graph. For each \(s\in V(\Gamma)\), let \(B_s\) be a finite ferromagnetic graph containing \(s\) and no other core vertex. The sets \(V(B_s)\) are disjoint. Between distinct blocks, the only interactions are the core edges between their roots. A block can consist of just its root. Equivalently, each root can carry any number of one-vertex attachments, combined into a single \(B_s\). Internal block cycles are unrestricted.

Let \(H\) be the union graph and \(Q\) the allowed physical source region. Put
\[
P=\{s\in V(\Gamma):Q\cap V(B_s)\ne\varnothing\}.
\]
Each root source is counted in its own block exactly once.
The finite coefficient statement uses this region-based set \(P\). The weighted active-root count \(m_{\Gamma,N}\) in Section 5 is defined separately from the actual source and can be smaller.

For \(D\subset V(B_s)\), define
\[
q_s(D)=
\begin{cases}
G_{B_s}(D),&|D|\text{ even},\\
G_{B_s}(D\triangle\{s\}),&|D|\text{ odd}.
\end{cases}
\]
Spin reversal gives, exactly,
\[
E_{B_s}[\sigma_D\mid\sigma_s=\varepsilon]
=q_s(D)\varepsilon^{|D|\bmod2},\qquad \varepsilon=\pm1,
\qquad q_s(D)\ge0.
\tag{CR6}
\]
The block partition function at a fixed root spin does not depend on its sign. Consequently the marginal on the core is its actual free zero-field Ising law, and the block interiors are conditionally independent given all core spins.

For an even \(A\subset Q\), write
\[
A_s=A\cap V(B_s),\qquad
S=\{s:|A_s|\text{ odd}\}\subset P.
\]
Then \(|S|\) is even, and for every core edge \(e\),
\[
G_H(A)=\Big(\prod_s q_s(A_s)\Big)G_\Gamma(S),\qquad
C_{e,H}(A)=\Big(\prod_s q_s(A_s)\Big)C_{e,\Gamma}(S).
\tag{CR7}
\]

The only source-allocation input needed is the ordinary zero-field pairing bound: for odd \(D\subset B_s\),
\[
q_s(D)\le
\sum_{i\in D}G_{B_s}(si)\,G_{B_s}(D\setminus\{i\}).
\tag{CR8}
\]
If \(s\in D\), its \(i=s\) term is already the left side. Otherwise, in currents with boundaries \(D\cup\{s\},\varnothing\), the component of \(s\) contains another mark \(i\in D\). A union bound and ordinary source switching give
\[
G_{B_s}(D\cup\{s\})
\mathbb P^{D\cup\{s\},\varnothing}(s\leftrightarrow i)
=G_{B_s}(si)G_{B_s}(D\setminus\{i\}).
\]
If the source partition sum is zero, the left side of (CR8) is zero and GKS handles it directly. Thus no vanishing source moment is divided out.

**Theorem CR-A (core lifting).** Suppose that (CR2) holds in the actual core law for every even \(S\subset P\), at a fixed core edge \(e\). Then it holds in \(H\) for every even \(A\subset Q\).

**Proof.** For each pair \(\{s,t\}\subset S\), use all actual pairs \(i\in A_s,j\in A_t\). Their total right-hand contribution is exactly
\[
\begin{split}
&\sum_{i\in A_s,j\in A_t}C_{e,H}(ij)G_H(A\setminus\{i,j\})\\
&\quad=C_{e,\Gamma}(st)G_\Gamma(S\setminus\{s,t\})
\prod_{r\ne s,t}q_r(A_r)\\
&\qquad\quad\times
\left[\sum_{i\in A_s}G_{B_s}(si)G_{B_s}(A_s\setminus\{i\})\right]
\left[\sum_{j\in A_t}G_{B_t}(tj)G_{B_t}(A_t\setminus\{j\})\right].
\end{split}
\tag{CR9}
\]
By (CR8), this is at least
\[
\Big(\prod_rq_r(A_r)\Big)
C_{e,\Gamma}(st)G_\Gamma(S\setminus\{s,t\}).
\]
Sum over the core pairs and use the assumed core inequality and (CR7). Different core pairs allocate disjoint actual pairs, because each physical source belongs to exactly one block. All unallocated actual pair terms are nonnegative. If \(S=\varnothing\), the left side is zero; zero block amplitudes are handled by the same undivided products. \(\square\)

This theorem places no topology restriction on the core. The condition is an explicitly stated coefficient property on its projected source sets. It does not assert that every core has that property.

### Arbitrary core with at most five source ports

If \(|P|\le5\), each even \(S\subset P\) has cardinality at most four. The adopted general four-source theorem therefore supplies the core hypothesis for every edge of an arbitrarily large core, at every nonnegative choice of its couplings.

**Corollary CR-B.** In a graph of the form above, with physical source region entering through at most five core ports, (CR2) holds for all even physical sources and every core edge. The core can contain shared vertices, a Wheatstone cross-edge, arbitrary larger crossing interactions, and arbitrarily many cycles. There is no bound on the total number of physical source sites in its attached blocks.

This is a source-port condition, not a bound on the number of core vertices. For example the four-vertex core with edges \(u a,a v,u b,b v,a b,u v\) has a genuine interaction \(a b\) between the former two channels. All even-source response coefficients after arbitrary one-vertex source attachments are covered by the corollary. The original-lattice cost of using only a few source ports is addressed in Section 5.

## 3. A genuine cubic cross-edge with eight active ports

The preceding corollary does not by itself handle arbitrary source placements on eight distinct core vertices. We now give an exact certificate in that scope for one specified cubic family.

### 3.1 Model and closed high-temperature formula

Label the unit-cube vertices in the following Hamiltonian-cycle order:

| Label | Coordinate |
|---:|---|
| 0 | \((0,0,0)\) |
| 1 | \((0,0,1)\) |
| 2 | \((0,1,1)\) |
| 3 | \((0,1,0)\) |
| 4 | \((1,1,0)\) |
| 5 | \((1,1,1)\) |
| 6 | \((1,0,1)\) |
| 7 | \((1,0,0)\) |

All eight cycle edges have a common transmission \(t\in[0,1)\). Add the genuine cross-edge \(f=\{1,6\}\) with transmission \(s\in[0,1)\). The response edge is \(e=\{0,3\}\), first at coefficient zero. Every listed edge is a nearest-neighbor unit-cube edge. With \(s=0\), the two \(0\)--\(3\) channels have lengths three and five, and are within the preceding TP theorem. With \(s>0\), the cross-edge destroys their conditional independence. The other two cube edges \(\{2,5\},\{4,7\}\) are absent.

For an even set \(A=\{a_1<\cdots<a_{2k}\}\subset\{0,\ldots,7\}\), define
\[
\ell(A)=\sum_{j=1}^{k}(a_{2j}-a_{2j-1}),\qquad
\ell(\varnothing)=0.
\]
Let \(\mathcal Z_A\) be its high-temperature source sum in the graph with \(J_e=0\). Then
\[
\boxed{\quad
\mathcal Z_A
=t^{\ell(A)}+t^{8-\ell(A)}
+s\left(t^{\ell(A\triangle f)}+t^{8-\ell(A\triangle f)}\right).
\quad}
\tag{CR10}
\]
To prove this, first exclude the cross-edge. The parity solution on the path \(0,1,\ldots,7\) has \(\ell(A)\) edges, and the two solutions on the whole cycle are it and its complement. When the cross-edge is present, its boundary flips the source set to \(A\triangle f\), giving the other two solutions. These four terms are the complete source sum; possible equal exponents retain their multiplicities.

In particular,
\[
Z:=\mathcal Z_\varnothing=1+s(t^3+t^5)+t^8\ge1,\qquad
Z_e:=\mathcal Z_{\{0,3\}}=t^3+2st^4+t^5.
\tag{CR11}
\]
The common \(2^8\prod_b\cosh J_b\) factor cancels, so \(G_A=\mathcal Z_A/Z\).

For any even \(A\), put
\[
N_e(A)=\mathcal Z_{A\triangle e}Z-\mathcal Z_A Z_e .
\]
Thus \(C_e(A)=N_e(A)/Z^2\), and the exact coefficient gap is
\[
\begin{split}
\Delta_A
&=Z^3\left[
\sum_{\{i,j\}\subset A}C_e(ij)G_{A\setminus\{i,j\}}-C_e(A)\right]\\
&=\sum_{\{i,j\}\subset A}N_e(ij)\mathcal Z_{A\setminus\{i,j\}}
-N_e(A)Z.
\end{split}
\tag{CR12}
\]
All quantities in this formula are explicit integer polynomials from (CR10).

### 3.2 Complete six-source sign certificate

There are 28 six-element source sets. The 15 containing both response endpoints are already covered by (CR3). For each remaining set, record its omitted pair \(O=\{0,\ldots,7\}\setminus A\). Substitution in (CR12) gives
\[
\boxed{\quad
\Delta_A=c_O\,t^{m_O}(1-t^2)^2
\left[P_{0,O}(t)+sP_{1,O}(t)+s^2P_{2,O}(t)+s^3P_{3,O}(t)
      +s(1-s^2)D_O(t)\right].
\quad}
\tag{CR13}
\]
Every polynomial on the right has nonnegative integer coefficients. The complete coefficients follow; they allow the certificate to be checked from (CR10)--(CR12) without running the accompanying script.

For even \(d\), use the nonnegative polynomial basis
\[
E_{d,k}(t)=
\begin{cases}
t^k+t^{d-k},&0\le k<d/2,\\
t^{d/2},&k=d/2.
\end{cases}
\]
A vector \([b_0,\ldots,b_{d/2}]\) in the table means \(\sum_k b_kE_{d,k}\). The value of \(d=d_O\) is given in each row.

| Omitted pair \(O\) | \(c_O\) | \(m_O\) | \(d_O\) | \(P_{0,O}\) vector | \(P_{1,O}\) vector | \(P_{2,O}\) vector |
|---|---:|---:|---:|---|---|---|
| \(\{3,7\}\) | 2 | 4 | 12 | [0,4,0,16,0,28,0] | [3,0,14,0,39,0,48] | [0,4,0,11,0,17,0] |
| \(\{3,6\}\) | 2 | 4 | 12 | [1,0,10,0,23,0,32] | [0,6,0,29,0,53,0] | [0,0,6,0,20,0,24] |
| \(\{3,5\}\) | 4 | 4 | 12 | [0,2,0,8,0,14,0] | [1,0,9,0,19,0,22] | [0,2,0,7,0,7,0] |
| \(\{3,4\}\) | 2 | 4 | 12 | [1,0,8,0,21,0,28] | [0,8,0,24,0,32,0] | [1,0,8,0,9,0,4] |
| \(\{2,3\}\) | 2 | 4 | 12 | [1,0,8,0,21,0,28] | [0,8,0,25,0,39,0] | [2,0,6,0,12,0,16] |
| \(\{1,3\}\) | 2 | 4 | 12 | [0,3,0,15,0,28,0] | [1,0,16,0,43,0,56] | [0,3,0,14,0,25,0] |
| \(\{0,7\}\) | 2 | 3 | 14 | [0,1,0,8,0,21,0,28] | [1,0,11,0,30,0,46,0] | [0,4,0,11,0,18,0,22] |
| \(\{0,6\}\) | 4 | 4 | 12 | [0,2,0,8,0,14,0] | [1,0,9,0,23,0,30] | [0,2,0,8,0,14,0] |
| \(\{0,5\}\) | 2 | 3 | 14 | [0,1,0,10,0,23,0,32] | [1,0,11,0,31,0,53,0] | [0,3,0,11,0,21,0,22] |
| \(\{0,4\}\) | 2 | 4 | 12 | [0,4,0,16,0,28,0] | [3,0,18,0,41,0,52] | [0,6,0,13,0,21,0] |
| \(\{0,3\}\) | 2 | 4 | 12 | [0,0,6,0,22,0,32] | [0,6,0,23,0,43,0] | [1,0,8,0,13,0,12] |
| \(\{0,2\}\) | 2 | 3 | 14 | [0,0,3,0,15,0,28,0] | [0,3,0,18,0,41,0,50] | [1,0,6,0,13,0,22,0] |
| \(\{0,1\}\) | 2 | 4 | 12 | [1,0,8,0,21,0,28] | [0,8,0,31,0,53,0] | [1,0,10,0,25,0,32] |

In the next table, \(E_k\) means \(E_{d_O,k}\) with the same row's degree.

| Omitted pair \(O\) | \(P_{3,O}\) | \(D_O\) |
|---|---|---|
| \(\{3,7\}\) | 0 | \(4E_4+8E_6\) |
| \(\{3,6\}\) | 0 | \(6E_5\) |
| \(\{3,5\}\) | 0 | \(2E_4+4E_6\) |
| \(\{3,4\}\) | 0 | \(3E_3+9E_5\) |
| \(\{2,3\}\) | 0 | \(2E_3+6E_5\) |
| \(\{1,3\}\) | 0 | \(E_4+2E_6\) |
| \(\{0,7\}\) | 0 | 0 |
| \(\{0,6\}\) | 0 | 0 |
| \(\{0,5\}\) | 0 | \(E_4+E_6\) |
| \(\{0,4\}\) | 0 | \(2E_4+4E_6\) |
| \(\{0,3\}\) | 0 | \(3E_3+5E_5\) |
| \(\{0,2\}\) | \(E_3\) | \(E_5+4E_7\) |
| \(\{0,1\}\) | \(E_3+3E_5\) | 0 |

For example the disjoint-endpoint source set, with omitted pair \(\{0,3\}\), has \(c=2,m=4,d=12\), and its reduced polynomial is
\[
\begin{split}
&6E_2+22E_4+32E_6
+s(6E_1+23E_3+43E_5)\\
&\qquad+s^2(E_0+8E_2+13E_4+12E_6)
+s(1-s^2)(3E_3+5E_5).
\end{split}
\tag{CR14}
\]
The other 12 rows cover exactly-one-endpoint source sets. Formula (CR13) is manifestly nonnegative for \(0\le t,s<1\), including zero transmissions, and \(Z\ge1\). This proves the required six-source inequality throughout the entire parameter rectangle.

**Theorem CR-C (crossed-cube core).** In the specified cube family, (CR2) holds for every even source set at the edge \(e=\{0,3\}\), for arbitrary finite \(J_e\ge0\).

**Proof.** At \(J_e=0\), cardinalities zero and two are identities, four is the adopted general four-source theorem, six is (CR3) plus the 13 exact certificates, and eight contains both endpoints and is covered by (CR3). There are no other even cardinalities on this core. Apply (CR4) and GKS growth of each residual even moment to pass to arbitrary \(J_e\ge0\). \(\square\)

The cycle reflection \(i\mapsto1-i\pmod8\) preserves its uniform edge transmissions and exchanges \(e=\{0,3\}\) with \(f=\{1,6\}\). Thus the same theorem holds for response at \(f\), with the other chord at any finite nonnegative strength. Both chord coefficients may therefore be increased in any order while the uniform cycle transmission stays fixed.

By Theorem CR-A, arbitrary single-vertex source blocks may be attached at all eight cube vertices, and the resulting actual physical sources still satisfy the coefficient theorem at either chord. All eight roots can be active; the five-port corollary was not used to infer this.

### 3.3 Exact computation record and limitations

The retained files are tools/core-response-crosslink.py and output/core-response-crosslink.json. The script enumerates the \(2^9=512\) edge subsets in the nine-edge graph with response coefficient zero, records their exact parity boundaries, and obtains the integer high-temperature source polynomials independently of the closed path formula (CR10). It forms (CR12) with dictionary polynomial arithmetic and verifies its elementary factor reconstruction exactly.

The first sign certificate computed was a nonnegative bivariate Bernstein expansion of each reduced polynomial. Inspection then gave the simpler certificate (CR13): every negative coefficient was in \(s^3\), and the coefficient of \(s\) at the same \(t\)-degree paid it. The output retains both exact certificates and their complete integer coefficient lists. The printed tables contain the simpler complete certificate; no floating-point sign decision, unknown critical numerical value, or finite grid of parameter samples is used.

An initial SymPy-dependent version stopped at import before computing anything because that module was unavailable. The successful script uses only standard-library integer and Fraction arithmetic. A preliminary abstract choice of two length-four channels was rejected before calculation because adding the response edge would create odd cycles; the actual length-three and length-five geometry above is a nearest-neighbor cubic subgraph.

Uniform transmission of the eight cycle edges is a stated hypothesis. The certificate is not extended to eight independently varying cycle couplings. Nor is the full cube obtained by silently restoring its other two missing edges. At original strength \(t=\tanh\beta_c\), both chord strengths in \([0,\beta_c]\) are included without needing a numerical value of \(\beta_c\).

## 4. Actual positive fields and core-coupling pressure comparison

Suppose that the coefficient theorem (CR2) holds for the physical source region \(Q\) and a core edge \(e\). For nonnegative fields \(h_i\) on \(Q\), put \(r_i=\tanh h_i\), \(r_A=\prod_{i\in A}r_i\) and
\[
Z_Q^*=\sum_{A\subset Q,\ |A|\ {\rm even}}r_A G_A.
\]
The exact actual-field identity is
\[
\langle\sigma_u\sigma_v\rangle_{\boldsymbol h}-G_{uv}
=\frac{\sum_{A\subset Q,\ |A|\ {\rm even}}r_A C_e(A)}{Z_Q^*}.
\]
Using (CR2), regrouping by \(\{i,j\}\), and keeping the full denominator gives
\[
0\le\langle\sigma_u\sigma_v\rangle_{\boldsymbol h}-G_{uv}
\le\sum_{\{i,j\}\subset Q}\tanh h_i\,\tanh h_j\,C_e(ij).
\tag{CR15}
\]
The residual even-source sum on \(Q\setminus\{i,j\}\) is at most \(Z_Q^*\) by nonnegativity. This proves (CR15) for every real positive field, without a Taylor truncation.

For \(M_w=\sum_{i\in Q}w_i\sigma_i\), \(w_i\ge0\), integrate the legitimate core-edge inequality along a coordinatewise ordered coupling path while the blocks and source remain fixed. Whenever each changing edge has the required coefficient property at every point of the path,
\[
\boxed{\quad
0\le p_+(h)-p_-(h)\le\tfrac12h^2(V_+-V_-),
\qquad p_\pm(h)=\log E_\pm e^{hM_w},\quad h\in\mathbb R .
\quad}
\tag{CR16}
\]
Negative \(h\) follows by global spin reversal. With \(|P|\le5\), arbitrary core couplings may change, because the core theorem holds for every edge on every such law. In the crossed-cube family with arbitrary source blocks, the two chord couplings may change while the eight common cycle couplings stay fixed.

These are actual coupling comparisons on arbitrary physical source support. The source blocks were not replaced by a new linear source law: their full coefficient contributions and the field denominator were retained. No magnetic-response derivative is obtained by differentiating (CR16).

## 5. The original source-port budget, for an arbitrary core

This section does not assume EF13. It applies to an arbitrary core in the one-root-per-block decomposition of Section 2.

### 5.1 Exact finite variance identities

Let the nonnegative physical source in block \(B_s\), including its root source once, be \(M_s=\sum_{x\in B_s}w_x\sigma_x\). Define
\[
a_s=E_{B_s}(\sigma_sM_s)\ge0,\qquad
c_s=E_{B_s}M_s^2-a_s^2\ge0.
\tag{CR17}
\]
Spin reversal implies
\[
E(M_s\mid\sigma_s)=a_s\sigma_s,\qquad
\operatorname{Var}(M_s\mid\sigma_s)=c_s.
\]
The conditional variance is independent of the sign of the root. Conditional independence of the blocks then gives
\[
E(M_w\mid\sigma_\Gamma)=\sum_s a_s\sigma_s,\qquad
V_H=V_\Gamma(a)+\sum_s c_s.
\tag{CR18}
\]
If only core couplings change, every \(a_s,c_s\) is fixed. Write
\[
F_\pm(s)=E_{H_\pm}(\sigma_sM_w)
=E_{\Gamma_\pm}\!\left(\sigma_s\sum_ta_t\sigma_t\right).
\]
Consequently
\[
\boxed{\quad
\Delta V:=V_+-V_-=
\sum_s a_s\bigl(F_+(s)-F_-(s)\bigr),\qquad
F_+(s)-F_-(s)\ge0.
\quad}
\tag{CR19}
\]
The equality is exact, not an approximation by the conditional means. It follows because the same conditional variance term cancels.

### 5.2 Original model and all real scales

Use the prescribed infinite critical free state on \(\mathbb Z^3\). Fix a nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\), and for all sufficiently large real \(N\), put
\[
n=\lceil N\rceil,\qquad
W_N(x)=f(x/N),\qquad
V_N=E_{\mu_{\beta_c}^{\mathrm f}}
\left(\sum_xW_N(x)\sigma_x\right)^2.
\]
The adopted original inputs, with their proofs and provenance in the preceding source-scale manuscripts and MT30, are
\[
V_N\asymp_f N^3\chi_n,\qquad
\chi_n\longrightarrow\infty,\qquad
\chi_n\le Cn^2,\qquad
\sup_{s\in\mathbb Z^3}\sum_xW_N(x)G_c(s-x)\le C_f\chi_n.
\tag{CR20}
\]
The last estimate is an all-space source-potential bound, not a bound only inside the source support. MT30 proves it by dominating a source box indicator by its convolution square and applying covariance Cauchy--Schwarz to two translated block magnetizations, followed by the reviewed fixed-scale susceptibility comparison.

Let \(H_-\le H_+\) be arbitrary finite nearest-neighbor subgraphs of the original lattice, all retained coefficients in \([0,\beta_c]\), with free boundary and physical source
\[
0\le w_N(x)\le W_N(x)
\]
extended by zero outside their vertex set. Keep one core/block decomposition fixed, with block couplings fixed, and change only core couplings. The core size, all internal cycles, attachment positions and finite outer depth may depend on \(N\). No fictitious copies of the physical source are allowed.

Define the actual transmitted source mass and the number of its active roots by
\[
A_{\Gamma,N}=\sum_s a_s,\qquad
m_{\Gamma,N}=\#\{s:a_s>0\}.
\tag{CR21}
\]
Core spins without source transmission do not count. By nonnegative correlations and the exact last identity in (CR19),
\[
0\le a_s\le F_+(s)
\le\sum_xW_N(x)G_c(s-x)\le C_f\chi_n.
\tag{CR22}
\]
The first bound also follows directly because the diagonal term in
\(F_+(s)=\sum_ta_tG_{\Gamma_+}(s,t)\) is \(a_s\) and all other terms are nonnegative.
Also
\[
A_{\Gamma,N}
=\sum_s\sum_{x\in B_s}w_N(x)G_{B_s}(s,x)
\le\sum_xw_N(x)\le C_fN^3.
\tag{CR23}
\]
Each physical source occurs in exactly one summand of the middle expression.

Combining (CR19), (CR20), and (CR22) proves the weighted response budget
\[
\boxed{\quad
0\le\delta_N:=\frac{\Delta V}{V_N}
\le\min\!\left\{
1,\ \frac{C_fA_{\Gamma,N}}{N^3},\
\frac{C_fm_{\Gamma,N}\chi_n}{N^3}
\right\}.
\quad}
\tag{CR24}
\]
The initial bound by one uses \(V_+\le V_N\), from GKS and free exhaustion with the fixed source. All constants are independent of core size, block cycle ranks, placement and outer depth.

The weighted mass \(A_{\Gamma,N}\) is the sharper statement. Adding arbitrarily many remote roots with zero or tiny transmitted source cannot counterfeit a macroscopic value of this quantity. The count bound is only its consequence through (CR22), and is not a sufficiency claim.

By (CR5) and \(0\le V_-\le V_+\le V_N\),
\[
\boxed{\quad
0\le\frac{D_+-D_-}{V_N^2}
\le 6\delta_N.
\quad}
\tag{CR25}
\]
This is a budget for the entire fourth-deficit change caused by the core interpolation. It does not assume a cumulant sign in the pinned block laws, and it is not an upper bound on the full original fourth deficit.

### 5.3 Consequences for the new finite structures

If the number of active source ports is uniformly bounded, then
\[
\delta_N\le C_f\frac{\chi_n}{N^3}\le\frac{C_f}{N}\longrightarrow0,\qquad
\frac{D_+-D_-}{V_N^2}\longrightarrow0.
\tag{CR26}
\]
This remains true for an arbitrarily large core, not only a bounded graph. It applies in particular to the at-most-five-port theorem and to the crossed-cube primitive with arbitrary attached source blocks.

The statement concerns the coupling-response increment. A large unchanged attached block can still carry variance or fourth deficit, and (CR26) does not claim that the entire graph loses that contribution.

Conversely, a variance gain \(\Delta V\ge\varepsilon V_N\), for fixed \(\varepsilon>0\), requires
\[
A_{\Gamma,N}\ge c_f\varepsilon N^3,\qquad
m_{\Gamma,N}\ge c_f\varepsilon\frac{N^3}{\chi_n}.
\tag{CR27}
\]
A fixed positive lower bound on \((D_+-D_-)/V_N^2\) has the same necessary order, by (CR25). Thus the response requires a quantitatively distributed transmitted source, not merely a core containing many cycles.

For the legal EF13 families of Section 4, retain the original variance in the actual field normalization,
\[
\widehat p_{\pm,N}(z)=\log E_{H_\pm}
\exp\!\left\{zM_{w_N}/\sqrt{V_N}\right\}.
\]
Then (CR16) gives, for every real \(z\),
\[
0\le\widehat p_{+,N}(z)-\widehat p_{-,N}(z)
\le\tfrac12z^2\delta_N.
\tag{CR28}
\]
Hence on any windows \(|z|\le T_N\) with
\[
T_N^2\,m_{\Gamma,N}\chi_n/N^3\longrightarrow0,
\]
the two actual pressures agree uniformly. For a bounded number of active ports, every \(T_N=o(\sqrt N)\) is permitted by the available upper bound in (CR20). This is a coupling comparison in the stated structures, not a derivative claim or an assertion of universal comparison for all ordered graphs.

The simultaneous one-port branch-curvature work by multi_terminal, work/pinned-curvature.md, concerns the correction between the full fourth response and the core's effective-source fourth response. No conclusion from that concurrent manuscript is needed for (CR24)--(CR28); the present total-increment budget follows from the exact variance allocation and the previously reviewed finite fourth-order interface.

## 6. Failure record and continuation

The original two-port multiplication proof needs conditional independence of its channel interiors. The genuine cross-edge in Section 3 removes that premise. It was therefore not treated as an automatic extension of TP. The exact polynomials supply a new proof in a specified family.

The attempted route of looking for an immediate negative interval between the already proved \(s=0\) geometry and the \(s=1\) source-identification limit failed in this model: every six-source gap is nonnegative on the entire parameter rectangle, and all source placements are accounted for. This is informative positive algebra, but it neither proves the same statement for eight independent cycle transmissions nor closes the general switching problem.

The arbitrary-core lifting theorem exposes another boundary. Increasing the complexity of a core while keeping only a few actual source ports does extend the finite response theorem, but (CR24)--(CR27) prove that its original-normalized variance and fourth increments vanish. The finite positive coefficient cannot be promoted to a uniform positive amplitude by ignoring that port cost.

A route toward the original amplitude must therefore control a core with both genuinely interacting cycles and transmitted source mass of order \(N^3\), or use a different mechanism not based on this fixed one-port decomposition. The inequality \(m_{\Gamma,N}\gtrsim N^3/\chi_n\) is only necessary. No lower bound on such a core's actual nonlinear response is obtained here.

Pure multi-channel parallel composition was not expanded in this batch. More parallel paths in a bounded interacting block can still fall within the existing bounded-block-rank scale obstruction; that algebra alone would not pay the original amplitude. The present work instead records a real cubic cross-edge certificate and a topology-independent source-port budget.

The complete original task retains all its unproved parts: a fixed pure-power normalization with exponent in \((1/2,1)\), the full real-mesh law and all real Schwartz mixed moments, non-Gaussianity at original scale, OS completion including clustering, separated smooth kernels with exact two-point normalization, and full Möbius covariance.
