# Non-author review: shared-core response and the crossed-cube certificate

Unit: Ising 3.3.9. Batch 10. Reviewer: multi_terminal. Author reviewed: cycle_scale.

**Decision: PASS for the frozen manuscript, its stated finite families, and its original-scale coupling-increment bounds. No mathematical or textual revision is required.** This is the designated independent full proof review, including one new exact verification of the polynomial certificate. It is not merely a batch-summary scope check.

## 1. Frozen objects, reading scope, and independence

The following four author artifacts were held unchanged throughout the review.

| Artifact | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| [Main manuscript](../work/core-response.md) | 28,301 / 493 | fda0ad7328c485a1cf83a5da4e3b390032f27a3126ad953741fee6b03919262e | 813296a116fce7d68d949466156f074b23bd8854 |
| [Author handoff](core-response.md) | 7,704 / 131 | 357e9ab6c3a8e1b7e07e1bf97313b682d5a19ca685e5ab758337bdb4d74720e0 | 684474d7278b7f119eeafb683f48b63cfc1f18ac |
| [Author exact tool](../tools/core-response-crosslink.py) | 10,237 / 273 | b92404019a717f89cee35321bee6a8934f3599f4444378f9afce817d2c90218a | 732edf13c59cf214a6953dc97c739f1a2ea55d9f |
| [Author exact output](../output/core-response-crosslink.json) | 139,919 / 8,881 | 9468a57e0147482fc91219a55bb96eb8e7f757118a4fdee778dd3da693e797a3 | 36fd8af47d223ad29cebf9b9a9eb4e0fdb471ba7 |

I read the complete main manuscript, its complete handoff, and the complete author program. I reconstructed CR1--CR28 and the intervening unnumbered arguments. The structured output was checked by its numeric coefficient lists, factor metadata, positive-power coefficients, half-vectors, and complete rational Bernstein matrices. I do not describe the 8,881-line output as a separate line-by-line human proof reading; its redundant expression strings were read selectively and are not the basis of the certificate decision.

The new reviewer artifacts, retained at root's request, are:

| Artifact | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| [Independent exact reviewer](../tools/review-core-response-crosslink.py) | 15,056 / 374 | 3bd47c3e541eb7a0ee0a531b4210f39f1174207a7c522093596a9d0c08091a7a | 6187429c3ef4128c0e3c05cf79fc534be2098a60 |
| [Independent exact result](../output/review-core-response-crosslink.json) | 10,526 / 470 | 01244bb352fd83ae5bf1361805b48da1336035f057e434102db881917e1ad5d9 | b295c41cb640f4bf3c80c6f8499bfde6752f4a33 |

I am the author of the earlier CCR source-scale manuscript and of this batch's separate pinned-curvature manuscript. That authorship is disclosed rather than counted as a second review of those works. Neither the new core-lifting proof nor the new crossed-cube polynomial proof was developed by this reviewer. CR24--CR28 do not depend on the concurrent pinned-curvature result: I checked their independent variance-allocation proof below. Earlier reviewed FT, SR and original source-potential interfaces are adopted within their verified scope; this review does not manufacture a new primary-source or old-proof review vote for them.

The reviewed finite setting is a finite free zero-field Ising model with finite nonnegative pair couplings. Original-scale conclusions additionally require actual nearest-neighbor subgraphs of the prescribed critical cubic model, retained coefficients in \([0,\beta_c]\), and the single fixed nonnegative physical source allocation stated in Section 5 of the main manuscript.

## 2. CR1--CR5: coefficients, endpoint overlap, and the common response factor

For a distinct even physical source set \(A\), differentiation of a finite expectation gives
\[
\partial_{J_e}G_A=C_e(A)
=G_{A\triangle\{u,v\}}-G_{uv}G_A,\qquad e=uv.
\]
GKS supplies the nonnegative correlations and covariances used here, including zero coefficients and overlaps with \(u,v\). Products with coincident spin marks reduce by \(\sigma_x^2=1\); there is no exclusion of endpoint overlap hidden in this notation.

For four distinct source marks, write
\[
U_4(A)=G_A-G_{12}G_{34}-G_{13}G_{24}-G_{14}G_{23}.
\]
The adopted FT coupling monotonicity of \(-U_4\) gives
\[
0\le-\partial_{J_e}U_4(A)
=\sum_{\{i,j\}\subset A}C_e(ij)G_{A\setminus\{i,j\}}-C_e(A).
\]
There are exactly six pair terms, since each of the three pairing products contributes two derivatives. Cardinalities zero and two are identities. This correctly uses only the reviewed finite four-source theorem; it does not assume a six-source coupling sign.

When \(u,v\in A\), let \(B=A\setminus\{u,v\}\) and \(g=G_{uv}\). Then
\[
C_e(uv)=1-g^2,\qquad C_e(A)=G_B-gG_A,
\]
and therefore
\[
C_e(uv)G_B-C_e(A)=g(G_A-gG_B)\ge0.
\]
GKS applies to the two products \(\sigma_u\sigma_v\) and \(\sigma_B\). Thus one actual source pair pays this entire coefficient when both response endpoints are among the source marks, at every even cardinality. This establishes exactly CR3, with no sign assumption on a higher cumulant.

I reconstructed the deletion identity directly. In the graph with \(J_e=0\), put \(G=G_A^0\), \(H=G_{A\triangle e}^0\), \(g=G_{uv}^0\), and \(\tau=\tanh J_e\). The actual added-edge law has weight
\[
\frac{1+\tau\sigma_u\sigma_v}{1+\tau g}.
\]
Its three needed moments are
\[
G_A^\tau=\frac{G+\tau H}{1+\tau g},\qquad
G_{A\triangle e}^\tau=\frac{H+\tau G}{1+\tau g},\qquad
G_{uv}^\tau=\frac{g+\tau}{1+\tau g}.
\]
Subtracting the product yields
\[
C_{e,\tau}(A)
=\frac{(1-\tau^2)(H-gG)}{(1+\tau g)^2}.
\]
The factor is the same for every source set and every pair, including endpoint overlaps. The normalizer is squared. Since residual even moments increase when \(J_e\) increases, the coefficient inequality at zero response strength implies it at every finite positive response strength. No independent-channel premise occurs in this step.

For the nonnegative fixed linear source, CR5 is the already reviewed finite FT interface:
\[
0\le\Delta D\le3(V_+^2-V_-^2).
\]
The upper inequality can also be read directly from \(D=3V^2-E M^4\) and GKS monotonicity of \(E M^4\); the lower inequality uses the FT fourth-deficit monotonicity. Expanding \(M^4\) includes repeated marks and positive coefficients, within that reviewed interface.

## 3. CR6--CR9: actual block law and source allocation

The geometry is essential: \(B_s\) contains exactly one core vertex \(s\), the vertex sets of distinct \(B_s\) are disjoint, and cross-block interactions are only the designated core edges between roots. Several one-point branches at a root may be combined into one such block. The argument permits every internal pair interaction and internal cycle. It does not replace a two-port attachment by a one-port block.

For any \(D\subset B_s\), spin reversal shows
\[
E(\sigma_D\mid \sigma_s=\varepsilon)
=q_s(D)\varepsilon^{|D|\bmod2}.
\]
For even \(|D|\), the two conditional expectations are equal and are \(G_{B_s}(D)\). For odd \(|D|\), multiplying by \(\sigma_s\) and averaging gives
\[
q_s(D)=G_{B_s}(D\triangle\{s\}).
\]
Both are even zero-field correlations and hence nonnegative. The fixed-root partition sum is the same for either root sign. Integrating every block therefore leaves the actual free zero-field law on \(\Gamma\), with conditionally independent block interiors. This proves CR6 and the two exact products in CR7, rather than merely inequalities under a surrogate core measure.

For odd \(D\), I checked the allocation inequality in both cases. If \(s\in D\), the \(i=s\) term in
\[
\sum_{i\in D}G_{B_s}(si)G_{B_s}(D\setminus\{i\})
\]
equals \(G_{B_s}(D\setminus\{s\})=q_s(D)\), since \(G_{B_s}(ss)=1\). If \(s\notin D\), use currents with source sets \(D\cup\{s\}\) and \(\varnothing\). The combined-current component containing \(s\) must contain another source \(i\in D\). After source switching, the second current has source set \(\{s,i\}\), so its connectivity between these two vertices is automatic. The exact identity is
\[
G_{B_s}(D\cup\{s\})\,
\mathbb P^{D\cup\{s\},\varnothing}(s\leftrightarrow i)
=G_{B_s}(si)G_{B_s}(D\setminus\{i\}).
\]
A union bound proves CR8. If the source partition sum vanishes, its desired left side is zero and positivity handles the claim without defining a conditional current probability by division by zero.

For an even physical \(A\), the odd-occupation root set \(S\) is even. Fix a core pair \(\{s,t\}\subset S\). For every \(i\in A_s,j\in A_t\), removing these marks changes the root parity set from \(S\) to \(S\setminus\{s,t\}\). Applying CR7 to both the pair covariance and the residual moment gives exactly CR9: a common core factor multiplied by the two bracketed block pairing sums. CR8 pays those brackets by \(q_s(A_s)q_t(A_t)\). The other factors are nonnegative.

Different core pairs cannot use the same physical pair: every physical vertex has exactly one block. This disjoint allocation, followed by the assumed core coefficient inequality, proves Theorem CR-A. Terms from physical pairs not used by the allocation remain nonnegative. The argument does not divide by \(q_s\), so zero amplitudes remain legitimate; if \(S=\varnothing\), the covariance on the left is zero.

For Corollary CR-B, the source-region port set is
\[
P=\{s:Q\cap B_s\ne\varnothing\}.
\]
If \(|P|\le5\), every even \(S\subset P\) has size at most four. The adopted four-source theorem then provides CR-A's hypothesis for every core edge at every finite nonnegative set of core couplings. There is no restriction on total core size, core cycle rank, or the number of physical source sites in its blocks. This does not prove EF13 for arbitrary sets of six or more core ports. The weighted active count later in CR21 is a different quantity and can be smaller than \(|P|\).

## 4. CR10--CR14: real cube geometry and complete source coverage

I checked the coordinate table against all ten retained edges. Each edge has lattice \(\ell^1\)-length one; coordinate parity is a bipartition. The two missing cube edges are precisely \(\{2,5\}\) and \(\{4,7\}\). The response is \(e=\{0,3\}\) and the other chord is \(f=\{1,6\}\). At \(s=0\), the two response channels have lengths three and five. At \(s>0\), the chord joins their interiors, so conditional independence of the two old channels is unavailable. The proof does not invoke that independence after inserting the chord.

The abstract four-vertex example in Section 2 is an example for the general finite theorem. Its cubic embedding is not assumed. The cubic primitive is the separate eight-vertex construction, and its bipartite geometry is valid. The uniform transmission \(t\) of its eight cycle edges is used in the polynomial proof and in the reflection exchanging its two chords. Restoring the two missing edges or varying the eight cycle couplings independently is outside this proof.

For an even \(A=\{a_1<\cdots<a_{2k}\}\), the alternating intervals on the path \(0,1,\ldots,7\) give a parity solution with
\[
\ell(A)=\sum_j(a_{2j}-a_{2j-1})
\]
edges. On the full cycle, its complement is the only other solution. If the extra chord \(f\) is present, it flips the required cycle boundary to \(A\triangle f\), giving exactly two further solutions. Hence the complete source polynomial is
\[
\mathcal Z_A=t^{\ell(A)}+t^{8-\ell(A)}
+s\bigl(t^{\ell(A\triangle f)}+t^{8-\ell(A\triangle f)}\bigr).
\]
Coincident powers retain multiplicity, including \(\ell(A)=4\). This is an analytic count of all four parity solutions. It is independent of the author's subsequent 512-edge-subset enumeration.

In particular,
\[
Z=\mathcal Z_\varnothing=1+s(t^3+t^5)+t^8,\qquad
Z_e=t^3+2st^4+t^5.
\]
The common spin-sum and hyperbolic-cosine factors cancel in \(G_A=\mathcal Z_A/Z\). Direct covariance subtraction gives
\[
N_e(A)=\mathcal Z_{A\triangle e}Z-\mathcal Z_A Z_e,\qquad
C_e(A)=N_e(A)/Z^2.
\]
Multiplication by a residual moment introduces the third \(Z\) in the denominator. Thus the polynomial to certify is exactly
\[
\Delta_A
=\sum_{\{i,j\}\subset A}N_e(ij)\mathcal Z_{A\setminus\{i,j\}}
-N_e(A)Z
=Z^3\bigl(\text{EF13 right side}-\text{left side}\bigr).
\]
There is no missing or extra power of \(Z\).

The complete even-source coverage on the eight-vertex core is as follows.

| Cardinality | Number of sets | Reason |
|---:|---:|---|
| 0 | 1 | Zero covariance identity |
| 2 | 28 | The one pair gives equality |
| 4 | 70 | Adopted general finite four-source theorem |
| 6, containing both response endpoints | 15 | CR3 single-pair bound |
| 6, containing exactly one response endpoint | 12 | Twelve rows of CR13 |
| 6, containing neither response endpoint | 1 | Omitted pair \(\{0,3\}\), CR13 and CR14 |
| 8 | 1 | CR3 single-pair bound |

The 13 omitted pairs in the printed tables are exactly the pairs meeting \(\{0,3\}\); the independent verifier checks this set equality, not just the number of records. The resulting theorem includes every even core source set. The common response-edge factor from Section 2 then gives arbitrary finite \(J_e\ge0\). The reflection \(i\mapsto1-i\pmod8\) exchanges \(e\) with \(f\), preserves every uniformly weighted cycle edge, and proves the same conclusion for response at the other chord. This permits a monotone path changing either or both chords with the uniform cycle strength fixed.

Theorem CR-A then lifts this eight-port result to actual sources in arbitrary single-vertex attached blocks. It does not use the five-port corollary to cover eight ports.

## 5. One independent exact certificate execution

The new reviewer program was written and run once successfully using:

    uv run tools/review-core-response-crosslink.py

The working directory was this unit. The program imports only the Python standard library. It does not import or execute the author's tool, enumerate edge subsets, enumerate spin configurations, sample physical parameters, or use floating-point arithmetic. No old 1,600-case or 3,500-case probe was rerun.

The representation is deliberately different from the author's sparse bivariate edge-subset calculation:

1. The actual two coefficient tables are parsed directly from the frozen manuscript. In the palindromic basis \(E_{d,k}\), the midpoint monomial is counted once. All printed \(P_0,P_1,P_2,P_3,D\) coefficients must be nonnegative integers.
2. The four-term formula CR10 constructs each needed source polynomial. The variable \(t\) remains formal, represented by a dense coefficient array with exact integer or rational entries. CR12 is then evaluated by dense convolution.
3. Each \(\mathcal Z_A\) has \(s\)-degree at most one. Therefore \(\Delta_A\) has \(s\)-degree at most three. The printed certificate, author raw and reduced coefficient lists, and Bernstein representations all have degree at most three in \(s\); the verifier checks the reported degrees and exponents.
4. At \(s=-1,0,1,2\), it compares the complete formal polynomials in \(t\), coefficient by coefficient. A polynomial in \(\mathbb Q[t][s]\) of \(s\)-degree at most three that vanishes at four distinct rational values of \(s\) is identically zero. These checks therefore prove the full bivariate polynomial identities. They are not a finite grid used to infer a sign between samples. The values outside the physical parameter rectangle are only algebraic substitutions, with no division and no probabilistic interpretation.
5. The second certificate is checked by reconstructing the complete rational Bernstein expansion in the formal variable \(t\), at the same four \(s\) values. Every coefficient is an exact nonnegative Fraction and the declared minimum is checked. The power certificate is separately reconstructed as \(P+s(1-s^2)D\). The three saved specializations \(s=0,1,t\) are also checked by exact factor reconstruction against the independently validated raw polynomial.

For the Bernstein step, the reconstruction used is explicitly
\[
\sum_{i=0}^{n_t}\sum_{j=0}^{n_s}
b_{ij}\binom{n_t}{i}t^i(1-t)^{n_t-i}
\binom{n_s}{j}s^j(1-s)^{n_s-j}.
\]
Thus positivity of a listed matrix alone is not mistaken for its being the correct polynomial.

The execution passed all of the following.

| Exact check | Count / outcome |
|---|---:|
| Complete nontrivial six-source configurations | 13 |
| Printed CR13 formal-\(t\) identities at the four algebraic nodes | 52 |
| Author raw JSON polynomial identities | 52 |
| Author reduced JSON polynomial identities | 52 |
| Saved common-factor reconstructions | 52 |
| Positive-power JSON polynomial identities | 52 |
| Full rational Bernstein identities | 52 |
| Saved specialization-factor identities | 39 |
| Printed nonnegative integer coefficient conditions | All passed |
| Complete Bernstein nonnegative rational coefficient conditions | All passed |
| Actual nearest-neighbor geometry, missing edges and chord reflection | Passed |
| Frozen input hashes | All four matched |

For clarity, the 13 checked table rows and prefactors are:

| Omitted pair \(O\) | \(c_O\) | \(m_O\) | \(d_O\) | Decision |
|---|---:|---:|---:|---|
| \(\{3,7\}\) | 2 | 4 | 12 | PASS |
| \(\{3,6\}\) | 2 | 4 | 12 | PASS |
| \(\{3,5\}\) | 4 | 4 | 12 | PASS |
| \(\{3,4\}\) | 2 | 4 | 12 | PASS |
| \(\{2,3\}\) | 2 | 4 | 12 | PASS |
| \(\{1,3\}\) | 2 | 4 | 12 | PASS |
| \(\{0,7\}\) | 2 | 3 | 14 | PASS |
| \(\{0,6\}\) | 4 | 4 | 12 | PASS |
| \(\{0,5\}\) | 2 | 3 | 14 | PASS |
| \(\{0,4\}\) | 2 | 4 | 12 | PASS |
| \(\{0,3\}\) | 2 | 4 | 12 | PASS |
| \(\{0,2\}\) | 2 | 3 | 14 | PASS |
| \(\{0,1\}\) | 2 | 4 | 12 | PASS |

It follows from these identities that
\[
\Delta_A=c_Ot^{m_O}(1-t^2)^2
\bigl(P_0+sP_1+s^2P_2+s^3P_3+s(1-s^2)D\bigr)\ge0
\]
for every \(0\le t,s<1\). All coefficients of the five displayed polynomials are nonnegative, and \(s(1-s^2)\ge0\) on this rectangle. Zero transmissions cause no singularity, since \(Z\ge1\). The mathematical statement concerns finite couplings; no infinite-coupling model is needed to infer it.

The main's CR14 example is the omitted-pair \(\{0,3\}\) row of the first and second tables. Its \(E_6\) midpoint and its \(s(1-s^2)(3E_3+5E_5)\) correction agree with those tables. The verified table identity thus also supports that displayed example.

The author program's failed initial SymPy import and rejected non-bipartite abstract geometry are retained as author-reported research history, not replayed as additional computations. This review had one successful independent mathematical execution and no failed mathematical execution. The independent program's output records its own SHA256 and the four frozen author inputs. Redundant human-readable expression strings in the author JSON are not machine-evaluated; all coefficient lists and numeric certificate structures used in the proof are checked.

## 6. CR15--CR16: full actual positive tilt

At nonnegative physical fields \(h_i\), the identity
\[
e^{h_i\sigma_i}=\cosh(h_i)(1+\sigma_i\tanh h_i)
\]
and zero-field spin symmetry give the full even-source normalizer
\[
Z_Q^*=\sum_{\substack{A\subset Q\\ |A|\ {\rm even}}}r_A G_A,\qquad
r_i=\tanh h_i.
\]
It includes the empty term one. Expanding both numerator and denominator of the actual tilted edge expectation, then subtracting its untilted value, gives
\[
\langle\sigma_u\sigma_v\rangle_{\boldsymbol h}-G_{uv}
=\frac{\sum_{A\ {\rm even}}r_A C_e(A)}{Z_Q^*}.
\]
The lower sign follows from GKS. Applying the proved coefficient inequality and collecting a fixed actual pair \(\{i,j\}\) leaves
\[
r_i r_j C_e(ij)
\frac{\sum_{B\subset Q\setminus\{i,j\},\,|B|\ {\rm even}}r_B G_B}{Z_Q^*}.
\]
The restricted numerator is at most the full denominator by termwise positivity. This proves CR15 for all finite nonnegative fields, while keeping the actual physical tilt and its normalization. The blocks are not replaced by a linear effective source law under a magnetic tilt.

For \(h_i=h w_i\), \(h\ge0\), \(w_i\ge0\),
\[
\sum_{i<j}\tanh(hw_i)\tanh(hw_j)C_e(ij)
\le h^2\sum_{i<j}w_iw_jC_e(ij)
=\frac{h^2}{2}\partial_{J_e}V.
\]
The diagonal terms in \(V\) are constant in the coupling; this is the factor \(1/2\) in CR16. Also
\[
\partial_{J_e}\log E e^{hM_w}
=\langle\sigma_u\sigma_v\rangle_{h w}-G_{uv}.
\]
Integration along a coordinatewise ordered eligible path proves CR16; global spin reversal gives negative scalar \(h\). The blocks and the physical source are held fixed throughout.

Eligibility is correctly stated for every changing edge and every intermediate law. CR-B allows arbitrary changing core couplings with at most five source-region ports. CR-C allows the two chord couplings to change with the uniform cycle coupling fixed, after arbitrary one-point source-block attachments. The proof does not authorize changing the cube's cycle couplings through a family lacking its stated symmetry. It also does not yield a magnetization or susceptibility inequality by differentiating an ordered pressure inequality in \(h\).

## 7. CR17--CR19: the exact finite variance allocation

Each physical source occurs once in \(M_w=\sum_s M_s\), including a root's own source in its own block. Under the actual block law,
\[
a_s=E_{B_s}\sigma_sM_s,\qquad
c_s=E_{B_s}M_s^2-a_s^2.
\]
The first is nonnegative. Spin reversal makes \(E(M_s\mid\sigma_s)=a_s\sigma_s\) and the conditional second moment independent of the root sign, so \(c_s\) is its actual conditional variance and is nonnegative. Conditional independence gives
\[
E(M_w\mid\sigma_\Gamma)=\sum_s a_s\sigma_s,\qquad
\operatorname{Var}(M_w\mid\sigma_\Gamma)=\sum_s c_s.
\]
The law of total variance proves
\[
V_H=V_\Gamma(a)+\sum_s c_s.
\]
Disconnected zero-transmission source components in a block remain legitimate: they contribute to the conditional variance and need not have positive \(a_s\).

When only core coefficients change, all \(a_s,c_s\) remain fixed. In the same actual full-graph law,
\[
F_\pm(s)=E_{H_\pm}\sigma_sM_w
=\sum_ta_tG_{\Gamma_\pm}(s,t).
\]
Therefore
\[
\Delta V
=a^{\mathsf T}(G_{\Gamma_+}-G_{\Gamma_-})a
=\sum_s a_s\Delta F(s).
\]
There is no missing factor two: the displayed sum already contains both ordered off-diagonal terms. GKS gives \(\Delta F(s)\ge0\). This proof concerns the quadratic observable and a fixed decomposition; it does not approximate nonlinear tilted block partition functions by their means.

## 8. CR20--CR28: actual original-scale budget

The reference source is \(W_N(x)=f(x/N)\) for fixed nonzero \(f\ge0\), \(f\in C_c^\infty(\mathbb R^3)\), and the reference variance \(V_N\) is that of the prescribed infinite critical free state. The adopted source facts in CR20 are
\[
V_N\asymp_f N^3\chi_{\lceil N\rceil},\qquad
\chi_n\to\infty,\qquad
\chi_n\le Cn^2,\qquad
\sup_s\Phi_N(s)\le C_f\chi_n,
\]
where \(\Phi_N(s)=\sum_xW_N(x)G_c(s-x)\).
The all-space qualifier in the last estimate matters because roots can be remote. Its actual proof is the reviewed MT30 translated-block covariance Cauchy--Schwarz argument with a convolution-square domination and fixed-scale susceptibility comparison. A bound known only at roots inside the source support would not justify CR22.

For the actual finite graphs in Section 5, free exhaustion and GKS compare their correlations with those of the reference state, because every retained interaction is an original nearest-neighbor interaction of strength at most \(\beta_c\). The fixed source satisfies \(0\le w_N\le W_N\). Thus
\[
0\le F_+(s)\le\Phi_N(s)\le C_f\chi_n,\qquad V_+\le V_N.
\]
In the exact core expression \(F_+(s)=\sum_ta_tG_{\Gamma_+}(s,t)\), the diagonal term is \(a_s\) and the other terms are nonnegative. Hence \(a_s\le F_+(s)\). Separately, the one-copy allocation gives
\[
A_{\Gamma,N}=\sum_s a_s
=\sum_s\sum_{x\in B_s}w_N(x)G_{B_s}(s,x)
\le\sum_xw_N(x)\le C_fN^3.
\]
These bounds hold for arbitrary core size, internal cycles, attachment positions and finite outer depth. They do not assume source transmission is concentrated in a bounded region of the core.

Using the exact identity from Section 7,
\[
\Delta V
\le\sum_s a_sF_+(s)
\le C_f\chi_n A_{\Gamma,N}
\le C_fm_{\Gamma,N}\chi_n^2.
\]
Division by \(V_N\ge c_fN^3\chi_n\), and also \(\Delta V\le V_+\le V_N\), proves precisely
\[
0\le\delta_N=\frac{\Delta V}{V_N}
\le\min\left\{1,\frac{C_fA_{\Gamma,N}}{N^3},
\frac{C_fm_{\Gamma,N}\chi_n}{N^3}\right\}.
\]
The count \(m_{\Gamma,N}=\#\{s:a_s>0\}\) excludes roots without actual transmitted source. The mass bound is stronger than a bare count condition and prevents tiny or absent transmissions from being treated as an independent macroscopic input.

The fourth-deficit comparison is
\[
0\le\frac{\Delta D}{V_N^2}
\le\frac{3\Delta V(V_++V_-)}{V_N^2}
\le6\delta_N.
\]
It follows solely from CR5 and the variance allocation. It does not require a pinned third-cumulant sign, a lower fourth-amplitude input, or the concurrent PC theorem.

For all sufficiently large real \(N\), \(n=\lceil N\rceil\le2N\). Therefore bounded \(m_{\Gamma,N}\) gives
\[
\delta_N\le C_f\chi_n/N^3\le C_f/N\longrightarrow0,\qquad
\Delta D/V_N^2\longrightarrow0.
\]
No integer-subsequence restriction is introduced. The lower variance comparison and all-space potential constants are independent of outer depth, so this statement is also uniform in finite exhaustion depth.

A lower bound \(\Delta V\ge\varepsilon V_N\) forces
\[
A_{\Gamma,N}\ge c_f\varepsilon N^3,\qquad
m_{\Gamma,N}\ge c_f\varepsilon N^3/\chi_n.
\]
A positive lower bound on \(\Delta D/V_N^2\) has the same necessary order, by the factor-six bound. These are necessary transmission costs. They neither produce such a core nor prove that paying its mass cost suffices for nonlinear response.

For legal EF13 families, substitute \(h=z/\sqrt{V_N}\) in CR16:
\[
0\le\widehat p_{+,N}(z)-\widehat p_{-,N}(z)
\le z^2\delta_N/2,\qquad z\in\mathbb R.
\]
This is the original reference variance, not a different variance on each side. The stated condition
\[
T_N^2m_{\Gamma,N}\chi_n/N^3\to0
\]
then gives uniform agreement on \(|z|\le T_N\). For bounded active port count, \(T_N=o(\sqrt N)\) is sufficient using the available infrared upper bound. This remains an actual real-pressure coupling comparison on the stated graph families.

## 9. Scope decision, sources and remaining problem

The review accepts the following three new statements as proved within their hypotheses:

1. Any core coefficient property lifts through actual single-vertex source blocks; at most five source-region ports provide the property for an arbitrary finite core.
2. The specified ten-edge cubic family, with its eight equal cycle transmissions and two freely variable finite nonnegative chord strengths, has the all-even-source coefficient property at either chord, including all eight active roots and arbitrary one-point source attachments.
3. In actual original-lattice normalization, an arbitrary fixed one-port core decomposition has the complete variance and fourth-deficit coupling-increment budget in terms of its transmitted source mass. Bounded active source-port count has vanishing normalized increment, even with an arbitrarily large core.

The first two statements use the earlier reviewed FT four-source interface, GKS, source switching and the exact response-edge identity within their finite hypotheses. The response-edge identity's earlier communication by patch_response, and the FT finite clock proof's attribution to Defect, are retained. The original-scale estimates use their previously verified source-potential and susceptibility inputs. No new peer-unit theorem at the read-only frontier is silently adopted, and this audit is not presented as a new primary literature check.

The finite polynomial proof gives an informative example with a true interaction between the former two channels. It does not prove the unrestricted six-source inequality, independently weighted cube cycle edges, the full twelve-edge cube, or unrestricted composition of many such cores. The original-scale bound concerns the change caused by the core interpolation; unchanged blocks may already carry substantial variance and fourth deficit. It is not an upper bound on the full original \(K_N\), and it supplies no original positive fourth amplitude.

All required unresolved parts of the complete problem remain unresolved here: the prescribed pure-power normalization with exponent in \((1/2,1)\), a full real-mesh limiting law and all real Schwartz mixed moments, non-Gaussianity at original scale, the required OS completion and clustering, separated smooth kernels with exact two-point normalization, and full Möbius covariance. The manuscript's final continuation and failure record respect these distinctions.

**Final review outcome: PASS on the four frozen author objects above.** No author file was changed by this reviewer. The retained new exact checker and its output solve the concrete coefficient-identity risk only; no additional broad probe or old verification was repeated.
