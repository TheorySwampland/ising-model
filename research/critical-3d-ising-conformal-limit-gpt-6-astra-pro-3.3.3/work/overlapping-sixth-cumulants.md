# Overlapping sixth cumulants in the actual sparse plane experiment

2026-10-07, Ising 3.3.3. CO1–CO34 have passed a [complete non-author review](review-overlapping-sixth-cumulants.md). The root read the entire author manuscript, that review and the full SR dependency before adoption; only status/source-location text changed.

The result concerns the sixth-cumulant part of the normal-ordered cubic Gram matrix, with its two triples sharing at least one actual lattice site. It supplies a positive-semidefinite, entrywise nonnegative majorant on the original unordered-triple coefficient space. Under the displayed planar upper bound and sparse mask, it also proves an annealed squared-residual estimate for cubic trial coefficients bounded at their natural scale. It does not identify the complete optimized cubic predictor.

## 1. Same-law variables, source records and statement

Work first in a finite free nearest-neighbor critical Ising box containing the observation window. All expectations, covariances and cumulants in one formula belong to this same measure. Write \(\sigma_z=\sigma_{(0,z)}\) and
\[
G(z,w)=E[\sigma_z\sigma_w],\qquad
U_k(z_1,\ldots,z_k)=\kappa_k(\sigma_{z_1},\ldots,\sigma_{z_k}).
\tag{CO1}
\]
Zero field makes every spin centered and every odd cumulant vanish. The spins retain their original unit magnitude; no individual feature is multiplied by a power of the mesh.

For a realized finite mask \(B\), let
\(\mathcal T_B=\binom B3\), with each triple an unordered three-element set. Its normal-ordered feature is
\[
\zeta_{\{x,y,z\}}
=\sigma_x\sigma_y\sigma_z-G(x,y)\sigma_z
-G(x,z)\sigma_y-G(y,z)\sigma_x.
\]
Define real symmetric matrices on \(\ell^2(\mathcal T_B)\) by
\[
\mathsf U^{(r)}(S,T)
=\mathbf1_{\{|S\cap T|=r\}}U_6(S,T),\quad r=1,2,3,
\qquad
\mathsf U_{\mathrm{ov}}=\sum_{r=1}^3\mathsf U^{(r)}.
\tag{CO2}
\]
The six labels in a cumulant are formal labelled positions. A repeated lattice location is not deleted from the cumulant list.

Set
\[
s_2(B)=\max_{x\in B}\sum_{y\in B\setminus\{x\}}G(x,y)^2,
\qquad g_B=\|G_B\|_{\mathrm{op}},
\tag{CO3}
\]
with both quantities zero for an empty mask. The finite-model theorem proved below is that there is a real symmetric matrix \(\mathsf M_B\) with
\[
\boxed{
\mathsf M_B\succeq0,\qquad
0\le_{\mathrm{entry}}\mathsf U_{\mathrm{ov}}
\le_{\mathrm{entry}}\mathsf M_B,\qquad
\|\mathsf M_B\|_{\mathrm{op}}\le24s_2(B)g_B.
}
\tag{CO4}
\]
In particular,
\[
\|\mathsf U_{\mathrm{ov}}\|_{\mathrm{op}}\le24s_2(B)g_B.
\tag{CO5}
\]
Entrywise order in CO4 is not asserted to be positive-semidefinite order.

For the scaling consequence assume, explicitly,
\[
0\le G_\infty(z,w)\le C_P(1+|z-w|_\infty)^{-p},
\qquad 1<p<2,
\tag{P}
\]
and independent Bernoulli masks, independent of the spins, in
\(\Lambda_a=\{z:az\in K\}\), where \(K\subset\mathbb R^2\) is fixed and bounded:
\[
0<a\le\tfrac12,\qquad
\pi_{a,z}\le C_\pi a^{2-p}.
\tag{CO6}
\]
This includes the stated fixed-strength probabilities
\(1-\exp[-\alpha c^2a^{2-p}\rho(az)]\).
The hypothesis (P) is not proved for the original critical model in this note.

For every possibly mask-dependent trial vector satisfying the deterministic bound
\[
|t_{a,B,S}|\le C_t a^{3p/2},\qquad S\in\mathcal T_B,
\tag{CO7}
\]
we prove, uniformly in every sufficiently large finite outer box,
\[
\boxed{
E_B\|\mathsf U_{\mathrm{ov}}t_{a,B}\|_{\ell^2(\mathcal T_B)}^2
\le C a^p.
}
\tag{CO8}
\]
The coefficients may depend on the complete mask, but not additionally on the observed spin values. In particular a fixed bounded smooth cubic kernel sampled with the natural factor \(a^{3\Delta}=a^{3p/2}\) satisfies CO7, up to fixed normalization constants. CO7 is not known for the complete mask optimizer.

### Fixed sources and reading scope

| Source | Exact identity | Role and actual reading |
| --- | --- | --- |
| Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.1–3.2, (3.6)–(3.7), (3.11) | [Primary text](https://arxiv.org/html/1912.07973v4#S3), version dated 17 June 2021 | Directly opened and read the finite switching statement, its probability normalization and the four-point identity. Only this dimension-independent finite algebra is used, not the paper's four-dimensional limit theorem. |
| Current-mixing scratch sparse-row-norm.md | 7,422 bytes / 201 lines; SHA256 9d0953e2f6fe03123191a96d50dba31d52eaf14329c60e244cd9ebae3237df67; blob 62edd493f4c00dc80d825b5365f7bf39086c29e1 | Entire SR1–SR14 read; SR1–SR8 exponential tilt and union bound directly rederived. Their actual sparse covariance norm tail is used in §6. |
| Current-mixing scratch top-degree-coercivity.md | 14,703 bytes / 371 lines; SHA256 946460d967d38fef26a5f2d2a1cb8bf0a7c2caf9bc9761a77ec48b1109dddf8e; blob 0d4faac4f9abaabb042ddbfd07ad4f5507d2b107 | Entire TC1–TC19 independently reviewed in the separate frozen review. TC17–TC19 fixes the normal-ordering and unordered-triple convention; the new proof does not need to import its coercivity bound. |

The repeated-coordinate recursion and the two exact special cases in §2 were proposed by the root investigator and independently derived here. The common-point majorant, collision sums and CO8 were derived in this branch. The current-mixing investigator subsequently completed a full non-author review of the frozen manuscript, including every collision count and its SR interface. The source table records the frozen mathematical inputs; [SR](sparse-row-norm.md) and its [independent review](review-sparse-row-norm.md) are adopted in the same batch.

## 2. Exact cumulant recursions, including formal repeated labels

Introduce dimensionless local fields and
\[
F(h)=\log E\exp\left(\sum_z h_z\sigma_z\right).
\]
In the finite system this is smooth near zero. The binary identity
\(\sigma_x^2=1\) gives
\[
\partial_x^2F=1-(\partial_xF)^2.
\tag{CO9}
\]
Differentiating twice more and evaluating at zero yields, even with repeated labels,
\[
U_4(x,x,a,b)=-2G(x,a)G(x,b).
\tag{CO10}
\]

For four formal positions \(a_1,a_2,a_3,a_4\), differentiate CO9 in all four of them. In the labelled Leibniz rule the derivatives of the two factors \(\partial_xF\) have orders \(1+|I|\) and \(1+4-|I|\). At zero field both are nonzero only when \(|I|=1\) or \(3\). Each singleton and its complement contribute the same term. Thus
\[
\boxed{
U_6(x,x,a_1,a_2,a_3,a_4)
=-2\sum_{j=1}^4G(x,a_j)
 U_4(x,a_1,\ldots,\widehat{a_j},\ldots,a_4).
}
\tag{CO11}
\]
This sum is over four labelled positions, not over the set of their distinct spatial values. In particular equal entries still occur with their multiplicity.

For two triples sharing exactly \(x,y\), with \(x,y,z,w\) distinct, CO11 with the list \(y,y,z,w\), followed by CO10, gives
\[
\boxed{
U_6(x,y,z,x,y,w)
=-4G_{xy}U_4(x,y,z,w)
+4G_{xy}(G_{xz}G_{yw}+G_{xw}G_{yz}).
}
\tag{CO12}
\]
Here and below \(G_{xy}=G(x,y)\).
For identical triples with \(x,y,z\) distinct, use the list \(y,y,z,z\):
\[
\boxed{U_6(x,y,z,x,y,z)=16G_{xy}G_{xz}G_{yz}.}
\tag{CO13}
\]
All coefficients, including the two occurrences of each repeated position, follow from CO11. No distinct-leaf limiting argument is needed for these exact binary-spin identities.

## 3. The only correlation inequality required

The finite switching identity gives, for four distinct sites and each choice of pairing,
\[
-U_4(a,b,c,d)
=2G_{ab}G_{cd}\,
 P^{ab,cd}(a\text{ and }c\text{ belong to the same total-current cluster}).
\]
The probability lies in \([0,1]\). Repeating the choice of pairing therefore gives
\[
0\le-U_4(a,b,c,d)
\le2\min\{G_{ab}G_{cd},G_{ac}G_{bd},G_{ad}G_{bc}\}.
\tag{CO14}
\]
The finite version follows directly from the primary source's finite current weights and switching formula; its displayed infinite-volume four-point identity has the same algebra. All four-point arguments to which CO14 is applied below are distinct. Repeated four-point arguments were already computed exactly in CO10.

The current weights here are the actual finite Ising weights. There is no sixth-order spectator comparison and no entrywise-to-PSD inference.

If \(S=\{x,a,b\}\) and \(T=\{x,c,d\}\) have exactly one common point, CO11 and CO14 show first that \(U_6(S,T)\ge0\). Put \(P=\{a,b\}\) and \(Q=\{c,d\}\). For a fixed \(i\in P\), use the two pairings of the remaining four variables which join \(x\) to one element \(j\in Q\). Since twice a minimum is at most the sum, summing the resulting bounds and then the analogous terms indexed by \(Q\) gives
\[
\boxed{
0\le U_6(S,T)
\le4\sum_{i\in P,\ j\in Q}
 G_{xi}G_{xj}G_{P\setminus i,\ Q\setminus j}.
}
\tag{CO15}
\]
The last two arguments are singleton sets and denote the associated two-point function. Both sides of the recursion contribute a factor two to the same four monomials.

For two common points, CO12 and CO14 similarly imply
\[
0\le U_6(\{x,y,z\},\{x,y,w\})
\le8G_{xy}(G_{xz}G_{yw}+G_{xw}G_{yz}).
\tag{CO16}
\]
Three common points are handled by the nonnegative identity CO13.

## 4. A single common-point positive-semidefinite majorant

Fix a realized mask. For each \(x\in B\), let
\[
R_x:\ell^2(\mathcal T_B)\longrightarrow
       \ell^2\!\left(\binom{B\setminus\{x\}}2\right),
\qquad (R_xt)_{\{a,b\}}=t_{\{x,a,b\}}.
\]
Then
\[
\sum_{x\in B}\|R_xt\|^2=3\|t\|^2.
\tag{CO17}
\]
On the pair space define
\[
(L_xu)_b
=\sum_{a\in B\setminus\{x,b\}}G_{xa}\,u_{\{a,b\}},
\qquad b\in B\setminus\{x\}.
\tag{CO18}
\]
Cauchy–Schwarz for each \(b\), followed by summation over \(b\), gives
\[
\|L_xu\|^2
\le s_2(B)\sum_b\sum_{a\ne x,b}|u_{\{a,b\}}|^2
=2s_2(B)\|u\|^2.
\tag{CO19}
\]
The factor two comes from the two endpoints of each unordered pair.

Use the same-law principal covariance matrix \(G_{B\setminus\{x\}}\) to define
\[
\boxed{
\mathsf M_B
=4\sum_{x\in B}
 R_x^*L_x^*G_{B\setminus\{x\}}L_xR_x.
}
\tag{CO20}
\]
Every summand is positive-semidefinite because \(G\) is an actual spin covariance matrix. Every matrix entry is nonnegative because every \(G_{ij}\ge0\). From CO17–CO19,
\[
t^*\mathsf M_Bt
\le8s_2(B)g_B\sum_x\|R_xt\|^2
=24s_2(B)g_B\|t\|^2.
\tag{CO21}
\]

It remains to check the entrywise domination for each overlap, rather than assuming it from this positivity.

**Exactly one common point.** Its entry in CO20 is exactly the right side of CO15. No other \(x\)-fiber contributes.

**Exactly two common points.** For \(S=\{x,y,z\},T=\{x,y,w\}\), the sum of the \(x\)- and \(y\)-fiber entries is exactly
\[
\begin{aligned}
\mathsf M_B(S,T)
={}&8G_{xy}^2G_{zw}\\
&+8G_{xy}(G_{xz}G_{yw}+G_{xw}G_{yz})\\
&+4(G_{xz}G_{xw}+G_{yz}G_{yw}).
\end{aligned}
\tag{CO22}
\]
The middle line already dominates CO16, and the other terms are nonnegative.

**Three common points.** If \(S=T=\{x,y,z\}\), then
\[
\mathsf M_B(S,S)
=8(G_{xy}^2+G_{xz}^2+G_{yz}^2)
 +24G_{xy}G_{xz}G_{yz}
\ge U_6(S,S).
\tag{CO23}
\]
Disjoint triples have zero entries in both the overlap matrix and CO20. This proves the entrywise part of CO4, including every diagonal.

For a complex coefficient vector \(t\), entrywise domination yields
\[
|t^*\mathsf U_{\mathrm{ov}}t|
\le |t|^T\mathsf M_B|t|
\le\|\mathsf M_B\|\|t\|^2.
\]
Since \(\mathsf U_{\mathrm{ov}}\) is self-adjoint, this proves CO5. Also, coordinatewise,
\[
|\mathsf U_{\mathrm{ov}}t|\le\mathsf M_B|t|,
\]
and hence, using the positive-semidefiniteness of the majorant,
\[
\boxed{
\|\mathsf U_{\mathrm{ov}}t\|^2
\le\|\mathsf M_B|t|\|^2
\le\|\mathsf M_B\|\,D_B(t),
\qquad D_B(t):=|t|^T\mathsf M_B|t|\ge0.
}
\tag{CO24}
\]
No positivity of \(\mathsf U_{\mathrm{ov}}\) as a quadratic form is needed or claimed.

For reference, separate estimates follow from the same proof:
\[
\|\mathsf U^{(1)}\|\le24s_2(B)g_B,\qquad
\|\mathsf U^{(2)}\|\le48s_2(B),\qquad
\|\mathsf U^{(3)}\|\le16.
\tag{CO25}
\]
For the second, group by the common unordered pair \(\{x,y\}\), extend the nonnegative bound CO16 also to \(z=w\), and apply Cauchy–Schwarz to the two vectors \(G_{xz},G_{yz}\). Each triple belongs to three pair-fibers, giving \(16s_2(B)\times3\). The third is the diagonal bound in CO13. The unified estimate CO5 is stronger for the present purpose and avoids separate treatment of the three matrices.

## 5. Complete collision counting for the majorant

Under (P), free-volume monotonicity gives \(0\le G_N\le G_\infty\). All estimates below are uniform in the finite outer box. Define
\[
n_a=|\Lambda_a|\le C a^{-2},\qquad
R_1(a)=\sup_{x\in\Lambda_a}\sum_{y\in\Lambda_a}G_N(x,y)
       \le C a^{p-2},
\]
\[
S_2=\sup_{N,x}\sum_{y\text{ in the plane}}G_N(x,y)^2<\infty.
\tag{CO26}
\]
The diagonal is included in \(S_2\), so \(s_2(B)\le S_2\). The first row estimate uses \(p<2\), and the square sum uses \(p>1\). Finite-volume covariances are extended by zero outside their box when necessary.

For CO7, an entry of \(D_B(t)\) contributes at most
\(C_t^2a^{3p}\mathsf M_B(S,T)\). The entry \(\mathsf M_B(S,T)\) depends only on correlations among \(S\cup T\), not on extra selected sites. If \(|S\cup T|=m\), independence of the mask therefore supplies the factor
\[
P_B(S\cup T\subset B)
=\prod_{z\in S\cup T}\pi_{a,z}
\le C_\pi^m a^{m(2-p)}.
\tag{CO27}
\]
This remains a valid upper bound for arbitrary complete-mask dependence of \(t\) under CO7.

Take this factor with the correct number of distinct sites first. Only afterwards enlarge the deterministic correlation sums by dropping distinctness restrictions. Thus no coincidence is silently assigned the wrong Bernoulli power.

Here are all the required sums; constants absorb the finite permutations of labelled roles.

| Distinct sites in \(S\cup T\) | Representative monomial in \(\mathsf M_B(S,T)\) | Deterministic sum bound | After multiplying \(a^{3p}a^{m(2-p)}\) |
| --- | --- | --- | --- |
| 5 | \(G_{xa}G_{xc}G_{bd}\) | \(n_a^2R_1(a)^3\) | \(C a^p\) |
| 4 | \(G_{xy}^2G_{zw}\) | \(n_a^2 S_2R_1(a)\) | \(C a^2\) |
| 4 | \(G_{xy}G_{xz}G_{yw}\) | \(n_a R_1(a)^3\) | \(C a^{2p}\) |
| 4 | \(G_{xz}G_{xw}\), with \(y\) free | \(n_a^2R_1(a)^2\) | \(C a^p\) |
| 3 | \(G_{xy}^2\), with \(z\) free | \(n_a^2S_2\) | \(C a^2\) |
| 3 | \(G_{xy}G_{xz}G_{yz}\) | \(n_a S_2R_1(a)\) | \(C a^{2+p}\) |

For the three-edge forest in the first row, sum the two leaves attached to \(x\), then the separate edge, obtaining
\((n_aR_1^2)(n_aR_1)\).
The four-site tree sums by removing its three leaves successively. The squared-edge terms use the square sum. For the triangle, one convenient bound is
\[
G_{xy}G_{xz}G_{yz}
\le\tfrac12G_{yz}(G_{xy}^2+G_{xz}^2),
\]
after which the sum is at most \(n_a S_2R_1(a)\).
These estimates include the extra two- and three-overlap terms introduced by the single majorant; counting only the five-site entries would not suffice.

Since \(1<p<2\), all powers in the last column are at least \(p\). Consequently
\[
\boxed{\quad E_B D_B(t_{a,B})\le C a^p.\quad}
\tag{CO28}
\]
This is a bound for the full positive majorant, not only the original sixth-cumulant quadratic form.

Using the smaller actual entries CO15–CO16 and CO13 also gives the separate quadratic-form bounds
\[
E_B|t^*\mathsf U^{(1)}t|\le C a^p,\qquad
E_B|t^*\mathsf U^{(2)}t|\le C a^{2p},\qquad
E_B|t^*\mathsf U^{(3)}t|\le C a^{2+p}.
\tag{CO29}
\]
Their role is optional bookkeeping; CO28 is the stronger useful positive-form input to the squared-residual estimate.

## 6. From the actual sparse row tail to an annealed squared residual

Use SR8 at the exact same fixed \((P),K,C_\pi,p\) and finite law. For each fixed \(0<\vartheta<2-p\) there are \(M_0,C\), independent of the outer box, such that
\[
P_B(g_B>M_0+R)
\le\min\{1,Ca^{\vartheta R-2}\},\qquad R\ge0.
\tag{CO30}
\]
The SR proof is the finite Bernoulli exponential tilt with
\(t=\vartheta\log(1/a)\); it keeps the planar square sum in the exponential remainder before the union over at most \(Ca^{-2}\) candidate rows. Thus it bounds the genuinely selected covariance matrix, without replacing it by an averaged covariance.

Two elementary consequences of this already proved tail suffice here.

First, because \(a\le1/2\), for sufficiently large \(R\) the right side of CO30 is bounded uniformly by \(C2^{-\vartheta R+2}\). Integrating this tail gives
\[
\sup_{a,N}E_B g_B^q<\infty
\quad\text{for every fixed }0<q<\infty.
\tag{CO31}
\]
Second, \(E_B|B|\le C a^{-p}\), and Bernoulli factorial moments obey
\[
E_B(|B|)_k\le(E_B|B|)^k.
\]
Writing ordinary moments as finite positive combinations of factorial moments shows
\[
\sup_a E_B(a^p|B|)^q<\infty
\quad\text{for every fixed }0<q<\infty.
\tag{CO32}
\]
No independence between \(g_B\), \(t\), and \(|B|\) is required for later uses of Hölder.

Under CO7,
\[
\|t\|^2\le C a^{3p}|B|^3
=C(a^p|B|)^3,
\qquad
D_B(t)\le\|\mathsf M_B\|\|t\|^2.
\]
By CO21 and CO31–CO32 this yields, for
\(Y_B=\|\mathsf M_B\|D_B(t)\),
\[
\sup_{a,N}E_BY_B^2<\infty.
\tag{CO33}
\]
For example,
\(Y_B\le C g_B^2(a^p|B|)^3\), and the eighth moment of \(g_B\) and twelfth moment of \(a^p|B|\) suffice by Cauchy–Schwarz.

Choose a fixed \(R_*\) large enough that
\(\vartheta R_*-2\ge2p\).
On the good event \(g_B\le M_0+R_*\), the majorant norm is at most a fixed constant. On its complement use CO33 and Cauchy–Schwarz. Equations CO24 and CO28–CO30 give
\[
\begin{aligned}
E_B\|\mathsf U_{\mathrm{ov}}t\|^2
&\le E_BY_B\\
&\le C E_BD_B(t)
  +(E_BY_B^2)^{1/2}
       P_B(g_B>M_0+R_*)^{1/2}\\
&\le C a^p.
\end{aligned}
\tag{CO34}
\]
This proves CO8 with the stated exponent, rather than only convergence in probability. The threshold \(R_*\) is fixed once the displayed premises and \(p\) are fixed; no mask-dependent source or cutoff is chosen by looking at the spins.

The same argument makes \(\|\mathsf U_{\mathrm{ov}}\|\) uniformly bounded in every fixed mask moment, by CO5 and CO31. This is compatible with possibly divergent global Hilbert–Schmidt sums: a Hilbert–Schmidt estimate was never used for the repeated-label strata.

## 7. Volume order and remaining scope

The finite inequalities are uniform in the outer box. At each fixed mesh the candidate observation window is finite. Every matrix entry is a polynomial in finitely many spin moments, and there are finitely many masks. Free-box exhaustion therefore passes CO4–CO8 and CO24–CO34 to the prescribed infinite-state matrix at that mesh. Only then is the mesh allowed to go to zero. The arguments and powers apply to all real meshes satisfying the premises; no integer-scale subsequence is silently substituted.

This note does not need a normalized spin-field law, a Riesz two-point limit, Gaussianity, rotation reconstruction, a fixed-power convergence theorem F, or an OPE. The only scaling premise is the actual-model upper bound (P) and the fixed-strength sparse mask. In particular the result does not prove (P) or any positive non-Gaussian amplitude.

The bounded coefficient premise CO7 includes natural sampled bounded cubic trial kernels. It has not been shown for the full coefficient vector obtained by optimizing separately over every mask. CO8 therefore supplies a vanishing collision contribution to such trial residual equations; it is not a convergence theorem for the optimized predictor.

The disjoint-triple sixth cumulant is outside the present proof. Combining CO5 with a separately justified estimate for that disjoint matrix and the SR10–SR14 cross-pairing bounds may control the complete normal-ordered Gram operator. No assertion here constitutes an independent full review of the other branch's six-distinct-label cycle estimates. Complete random quadrature, its entire linear Schur correction, and the continuum normal equation remain separate requirements. Neither the entire cubic prediction limit nor SG4b or the original non-Gaussian conformal-limit problem is closed by this collision lemma.
