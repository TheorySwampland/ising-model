# Dual gauge defect and annular topology

Ising 3.3.7, batch 002. Research date: 2026-10-08 UTC / 2026-10-09 Asia/Shanghai. Starting repository snapshot: `3af321246c5c24f3961748deda8c5d8b2675df69`. This route began independently with the proposed connection to topological defects, gauge constraints, and binary codes. The unit entry and both input documents were read in full earlier in this research session. Other units remain read only.

## Result and disposition

An exact finite free-boundary dictionary is established below between the original Ising model and a specified dual gauge ensemble. It keeps the boundary incidence matrix and any homology-sector sum explicit. The original spin insertion maps to a **monopole defect partition ratio**, whereas the Wilson character specified below maps to Ising bond frustration. At a finite boundary its geometry is a relative dual cycle, with a closed-loop interpretation only after the stated boundary completion. These are distinct observables.

Two exact obstructions limit the initially proposed topological mechanism.

1. The multiplicity of flat gauge sectors cancels from every monopole ratio. On a three-dimensional spherical annulus, the additional second-homology bit therefore gives no spin-correlation estimate merely by counting states. A filled box and the same cell complex with its central open cube removed illustrate the cancellation while leaving the Ising graph and dual gauge action identical.
2. The dual curvature measure fails positive association already on the induced eight-vertex cube, at every positive homogeneous Ising coupling. Two increasing curvature events have covariance
   \[
   -2\left[
   \frac{u^4(1+u^2)(1+3u^2)}{1+6u^4+16u^6+9u^8}
   \right]^2<0,
   \qquad u=\tanh\beta.
   \tag{D1}
   \]
   Thus original spin association cannot be transferred into a general FKG principle for dual flux occupation.

Neither obstruction disproves the original critical scaling-limit problem. They reject specific shortcuts. The surviving quantitative task is a monopole-fusion estimate equivalent to a nonvanishing normalized connected four-point function. No such macroscopic bound is proved here.

## Primary source and peer comparison

The primary duality source inspected is Franz J. Wegner, [*Duality in generalized Ising models*, arXiv:1411.5815v1](https://arxiv.org/pdf/1411.5815), especially Section 3, Section 4.2 equations (20)–(38), and Section 7.1 equations (66)–(69). It explicitly separates the closure condition from the completeness condition and relates coupling-sign defects to dual observables. The same author's [2022 retrospective](https://www.thphys.uni-heidelberg.de/~wegner/Ising_gauge22n.pdf), slides 9–16 and 19–21, was inspected for the cubic geometry and boundary-rank warning. The original paper is [J. Math. Phys. 12 (1971), 2259–2272, DOI 10.1063/1.1665530](https://doi.org/10.1063/1.1665530). Its full publisher PDF was not available in this run, so the checked mathematical source is the author's explicit later derivation.

The source's three-dimensional duality relates different interaction types; it is not a self-duality of the nearest-neighbor spin model. No critical coupling value, critical gauge-state uniqueness, or continuum CFT statement is imported from that source.

After the independent candidate was formed, the coordinator's pinned tree inventory found no dual/gauge/topology/homology/surface-named work. Searches are not evidence of literature-wide or repository-wide priority. The closest identified peer, [cycle-syndrome-information-comparison.md](https://github.com/TheorySwampland/ising-model/blob/3af321246c5c24f3961748deda8c5d8b2675df69/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cycle-syndrome-information-comparison.md), was read at its complete finite theorem and proof scope. It conditions independent bond signs on cycle syndromes to obtain an information comparison; it does not assert curvature association or the gauge-defect dictionary used here. The coordinator also identified overlapping-cycle and separating-cycle current obstructions. Those concern different auxiliary probability laws and are not used as premises here.

The remaining proofs in this note are elementary finite expansions and linear algebra over \(\mathbb F_2\). Their validity does not depend on an external topological or quantum-code theorem.

## Exact finite boundary convention

Let \(X\) be a finite connected cubical complex. Initially take the filled rectangular box, and later allow cavities. Its vertices, edges, faces and cubes are \(V,E,F,C\). Write

\[
 C_3(X;\mathbb F_2)\xrightarrow{\partial_3}
 C_2(X;\mathbb F_2)\xrightarrow{\partial_2}
 C_1(X;\mathbb F_2)\xrightarrow{\partial_1}
 C_0(X;\mathbb F_2).
 \tag{D2}
\]

The matrix entries record incidence without orientation signs. Every codimension-two face occurs twice in a cell boundary, so \(\partial_1\partial_2=\partial_2\partial_3=0\). The Ising graph is exactly the one-skeleton \((V,E)\), with free boundary and

\[
 Z_I(\beta)=\sum_{\sigma\in\{\pm1\}^V}
   \exp\!\left(\sum_{e=xy}\beta_e\sigma_x\sigma_y\right),
 \qquad \beta_e>0.
 \tag{D3}
\]

The target model has \(\beta_e=\beta_c\), and the boxes are induced nearest-neighbor subgraphs of \(\mathbb Z^3\).

Put

\[
 u_e=\tanh\beta_e=e^{-2K_e},\qquad
 K_e=-\tfrac12\log\tanh\beta_e>0.
 \tag{D4}
\]

This is equivalent to \(\sinh(2\beta_e)\sinh(2K_e)=1\). The dual variable \(\eta_f\in\mathbb F_2\), or \(\tau_f=(-1)^{\eta_f}\), is attached to each primal face, which is a dual edge. Define curvature variables indexed by primal edges, or dual plaquettes, by

\[
 q_e=(\partial_2\eta)_e,
 \qquad U_e=(-1)^{q_e}
       =\prod_{f:\,e\subset\partial f}\tau_f.
 \tag{D5}
\]

The gauge partition function in a background \(b\in C_1\) is

\[
 Z_G[b]=\sum_{\eta\in C_2}
    \exp\!\left(\sum_eK_e(-1)^{b_e+(\partial_2\eta)_e}\right).
 \tag{D6}
\]

Equation (D6), rather than an unspecified name such as free gauge boundary, **defines the boundary prescription**. In the interior each interaction contains four dual-edge variables. At the boundary its product has only the faces actually incident in \(X\). These truncated products are necessary for the exact free-Ising identity. They are not silently replaced by a periodic or independently chosen gauge boundary condition.

Adding \(\partial_3 c\) to \(\eta\) is a local gauge transformation. Its invariance follows from \(\partial_2\partial_3=0\). More generally every element of \(\ker\partial_2\) leaves all curvatures unchanged. Set

\[
 g=\dim\ker\partial_2.
 \tag{D7}
\]

Every curvature in \(\operatorname{im}\partial_2\) has exactly \(2^g\) preimages. This constant fiber multiplicity is the entire gauge-counting input below.

## Partition and source dictionary

For an even vertex set \(A\), represented as a zero-chain, define its high-temperature source sum

\[
 W_A(u)=\sum_{q:\,\partial_1q=A}\prod_e u_e^{q_e}.
 \tag{D8}
\]

Expanding \(e^{\beta_e\sigma_x\sigma_y}=\cosh\beta_e(1+u_e\sigma_x\sigma_y)\) and summing the vertex spins proves

\[
 Z_I=2^{|V|}\prod_e\cosh\beta_e\,W_0,
 \qquad
 \langle\sigma_A\rangle_I=W_A/W_0.
 \tag{D9}
\]

Odd \(A\) have zero correlation by the global spin flip. Connectedness makes every even \(A\) a boundary of some edge chain \(\gamma\).

First suppose \(H_1(X;\mathbb F_2)=0\), so
\(\ker\partial_1=\operatorname{im}\partial_2\). For \(\partial_1\gamma=A\), every source configuration is \(q=\gamma+\partial_2\eta\), counted \(2^g\) times. Therefore

\[
 Z_G[\gamma]
   =2^g e^{\sum_eK_e}W_A,
 \qquad
 Z_I=2^{|V|-g}\prod_e(\cosh\beta_e\,e^{-K_e})Z_G[0],
 \tag{D10}
\]

and exactly

\[
 \boxed{\langle\sigma_A\rangle_I=\frac{Z_G[\gamma]}{Z_G[0]}.}
 \tag{D11}
\]

For a filled box, \(g=|F|-|E|+|V|-1=|C|\), by its exact chain complex. No unspecified topological-sector factor remains.

If \(H_1(X;\mathbb F_2)\ne0\), choose cycle representatives \(\mathcal H\) for \(\ker\partial_1/\operatorname{im}\partial_2\). The correct free-Ising identity is instead

\[
 \boxed{
 \langle\sigma_A\rangle_I
 =\frac{\sum_{h\in\mathcal H}Z_G[h+\gamma]}
        {\sum_{h\in\mathcal H}Z_G[h]}.
 }
 \tag{D12}
\]

Every source edge chain belongs to precisely one translated homology coset, so this follows by the same counting. The partition identity (D10) likewise uses \(\sum_hZ_G[h]\). Keeping only one homology sector generally changes the finite free model. Altering \(\gamma\) with fixed endpoints merely reindexes the sectors, and has no effect on (D12).

## Monopole and Wilson observable

For \(H_1=0\), define the positive defect operator in the unmodified gauge ensemble by

\[
 D_\gamma(\eta)
  =\exp\!\left(-2\sum_{e:\gamma_e=1}K_eU_e(\eta)\right).
 \tag{D13}
\]

Then (D11) states \(\langle D_\gamma\rangle_G=\langle\sigma_A\rangle_I\). Its modified field strength
\(\widetilde U_e=(-1)^{\gamma_e}U_e\) obeys

\[
 \prod_{e:\,v\in\partial e}\widetilde U_e
   =(-1)^{A_v}.
 \tag{D14}
\]

Thus the insertion violates the cube Bianchi identity exactly at the dual cubes centered on \(A\). For two spin insertions these are a pair of magnetic monopole defects. The path \(\gamma\) is a Dirac-string representative: if \(\gamma'=\gamma+\partial_2\alpha\), relabeling \(\eta\mapsto\eta+\alpha\) proves equality of the partition ratios. Path independence holds at fixed endpoints; it gives no relation between different endpoint positions or distances.

For comparison, let \(J\in C_1\) specify Ising bonds whose signs are reversed, and let \(Z_I^J\) be that frustrated Ising partition function. First suppose \(H_1=0\). High-temperature expansion and (D5) give

\[
 \frac{Z_I^J}{Z_I}
 =\frac{\sum_{q\in\ker\partial_1}(-1)^{\langle J,q\rangle}
            \prod_eu_e^{q_e}}{W_0}
 =\left\langle\prod_e U_e^{J_e}\right\rangle_G
 =\left\langle\prod_f\tau_f^{(\partial_2^{\mathsf T}J)_f}\right\rangle_G.
 \tag{D15}
\]

Write \(w=\partial_2^{\mathsf T}J\). The exact geometric condition is
\(\partial_3^{\mathsf T}w=0\): the dual-edge chain has even incidence at each included primal three-cell. Under the truncated boundary convention (D6), dual edges can end on the boundary, so \(w\) is a **relative dual 1-cycle**, not necessarily a closed loop in the uncompleted dual graph. For a filled cubical box or shell, complete the dual graph by adjoining one exterior vertex per connected boundary component and attaching the corresponding boundary dual edges to that vertex. Each boundary component is a closed primal 2-chain \(z_B\), and
\(\langle w,z_B\rangle=\langle J,\partial_2z_B\rangle=0\).
Thus the completed dual chain has even degree also at every exterior vertex and is a union of closed walks. It is in this completed sense that the character in (D15) is a Wilson-loop observable. No exterior interaction is silently added to (D6).

For nontrivial \(H_1\), define the joint, sector-summed measure by giving \((h,\eta)\), \(h\in\mathcal H\), weight proportional to
\(\exp[\sum_eK_e(-1)^{h_e+(\partial_2\eta)_e}]\), and denote its expectation by \(\widehat{\mathbb E}_G\). The correct extension is

\[
 \frac{Z_I^J}{Z_I}
 =\widehat{\mathbb E}_G\!\left[
   (-1)^{\langle J,h\rangle}
   \prod_f\tau_f^{(\partial_2^{\mathsf T}J)_f}
  \right]
 =\frac{\displaystyle\sum_{h\in\mathcal H}
    Z_G[h](-1)^{\langle J,h\rangle}
    \mathbb E_{G,h}\!\left[\prod_f\tau_f^{w_f}\right]}
   {\displaystyle\sum_{h\in\mathcal H}Z_G[h]}.
 \tag{D15a}
\]

Here \(\mathbb E_{G,h}\) uses the normalized action \(Z_G[h]\). The factor \((-1)^{\langle J,h\rangle}\) is required because the physical curvature is \(h+\partial_2\eta\). It is not absorbed by a bare \(\tau\)-character. For example, take the one-dimensional cell complex consisting of the four edges of a square, with no included face, and reverse one bond. Its two sectors are \(0\) and the four-edge cycle; (D15a) gives \((1-u^4)/(1+u^4)\), whereas the bare character is identically one. At \(u=1/5\) the correct ratio is \(312/313\).

Changing \(J\) by a primal spin cut \(\partial_1^{\mathsf T}s\) changes neither \(w\) nor the sector sign, since \(\partial_1h=0\), and leaves the ratio unchanged. An Ising spin relabeling proves the same equality. Changing the chosen representative \(h\) by \(\partial_2\alpha\) is compensated by \(\eta\mapsto\eta+\alpha\), so the combined observable in (D15a) is well defined independently of representatives.

The useful dictionary is therefore:

| Original free Ising object | Specified dual gauge object |
| --- | --- |
| Positive bond \(\beta_e\) | Plaquette coupling \(K_e=-\frac12\log\tanh\beta_e\) |
| Even spin source \(\sigma_A\) | Bianchi defects at the dual cubes in \(A\), inserted through \(Z_G[\gamma]/Z_G[0]\) or (D12) |
| Bond-sign frustration on \(J\) | Relative-cycle Wilson character \(\partial_2^{\mathsf T}J\), with the sector factor \((-1)^{\langle J,h\rangle}\) in (D15a); closed dual walks after boundary completion |
| Choice of Dirac string at fixed endpoints | Gauge-variable relabeling, with sector reindexing if required |
| Free-boundary box | Exactly the incidence action (D6), including its truncated boundary interactions |
| Nontrivial first homology | Sum over the gauge backgrounds in (D12) |

In particular a perimeter/area statement for a Wilson loop cannot simply be substituted for the spin two-point function. They correspond to different original observables.

## Annular sector cancellation

The elementary quotient

\[
 H_2(X;\mathbb F_2)=\ker\partial_2/\operatorname{im}\partial_3
\]

gives

\[
 g=\operatorname{rank}\partial_3+b_2.
 \tag{D16}
\]

Thus local gauge transformations and nontrivial flat shifts contribute only their total multiplicity \(2^g\) to every sum in (D10)–(D12). Every defect action depends on \(\eta\) through \(\partial_2\eta\); both numerator and denominator are constant on exactly the same fibers. Therefore the entire multiplicity, including a factor \(2^{b_2}\), cancels from every spin correlation.

A spherical three-dimensional shell has \(H_1=0\), \(b_2=1\); unlike a two-dimensional annulus, it has no nontrivial first-homology cycle class. Its additional flat bit is not a quantitative constraint on monopole weights. This statement does not say all observables ignore the bit: a more general character \(\prod_f\tau_f^{w_f}\) with \(\langle w,\alpha\rangle=1\) for some flat shift \(\alpha\in\ker\partial_2\) has zero expectation when those shifts are all summed, and restricting the flat sector can change that expectation. Such a character is outside \(\operatorname{im}\partial_2^{\mathsf T}\); if also \(\partial_3^{\mathsf T}w=0\), it is locally gauge invariant but can detect the nontrivial flat class. In contrast, every surface-boundary character appearing in (D15) annihilates \(\ker\partial_2\) and cannot detect that class. The specific monopole ratios representing the original spins are likewise insensitive to the flat multiplicity.

Here is a finite illustration which avoids relying on topology alone. Let \(X\) be the full \([0,3]^3\) cubical box and \(X'\) the same complex with the open central three-cell \((1,2)^3\) removed, retaining all its boundary faces. Their cell counts and binary boundary ranks are

| Quantity | Filled box \(X\) | One-cell cavity \(X'\) |
| --- | ---: | ---: |
| \((|V|,|E|,|F|,|C|)\) | \((64,144,108,27)\) | \((64,144,108,26)\) |
| \((\operatorname{rank}\partial_1,\operatorname{rank}\partial_2,\operatorname{rank}\partial_3)\) | \((63,81,27)\) | \((63,81,26)\) |
| \(b_1\) | 0 | 0 |
| \(b_2\) | 0 | 1 |
| \(g=\dim\ker\partial_2\) | 27 | 27 |

The one-skeleton and \(\partial_2\) are literally identical. Thus the original Ising measures, the gauge actions, and all their source ratios are identical for all couplings. What was a local cube-boundary transformation in \(X\) is classified as the extra homology shift in \(X'\). A change in this classification cannot by itself change a spin cumulant. The accompanying checker computes all ranks directly over \(\mathbb F_2\).

## Induced cube obstruction to curvature association

Take the actual induced nearest-neighbor cube graph \(V=\{0,1\}^3\), all twelve couplings equal to an arbitrary \(\beta>0\). Its free state is a finite instance of the original lattice interaction. The dual boundary action is the one already fixed in (D6); no omitted or added primal edges are involved.

Under the unmodified gauge measure, the curvature occupation \(q\) has the exact law

\[
 \mathbb P(q)=\frac{u^{|q|}}{W(u)}\mathbf1_{\partial_1q=0},
 \qquad u=\tanh\beta\in(0,1),
 \tag{D17}
\]

because every allowed \(q\) has two gauge preimages. The cycle polynomial is

\[
 W(u)=1+6u^4+16u^6+9u^8.
 \tag{D18}
\]

For a hand-check of its coefficients, a nonempty even subgraph of this degree-three graph is a disjoint union of cycles and contains at most eight edges. There are six square faces. A six-cycle omits two vertices: each of the twelve adjacent omitted pairs leaves one six-cycle, as does each of the four antipodal pairs; an omitted pair at graph distance two leaves a degree-one vertex and cannot give a six-cycle. The binary cycle space has dimension \(12-8+1=5\), hence 32 elements, leaving nine configurations of size eight. These counts give (D18), including possible disjoint opposite square faces.

At a fixed corner let \(q_1,q_2,q_3\) be its three incident occupations. The Bianchi constraint is

\[
 q_1+q_2+q_3=0\pmod2.
 \tag{D19}
\]

Consequently the two coordinatewise increasing functions

\[
 F(q)=q_1q_2,\qquad G(q)=q_3
 \tag{D20}
\]

satisfy \(FG=0\) identically. Each has strictly positive expectation: a face using edges 1 and 2 realizes \(F=1\), and another face using edge 3 realizes \(G=1\).

For the explicit constant, edge symmetry and the logarithmic derivative of (D18) give

\[
 p:=\mathbb E q_3=\frac{uW'(u)}{12W(u)}.
\]

Every occupied corner has exactly two incident occupied edges, and its three incident pairs are equivalent. If \(a=\mathbb E(q_1q_2)\), then \(3p=2(3a)\), so

\[
 a=\frac{u^4+4u^6+3u^8}{W(u)},\qquad p=2a.
 \tag{D21}
\]

It follows that

\[
 \boxed{\operatorname{Cov}(F,G)=-2a^2<0.}
 \tag{D22}
\]

This proves failure of positive association, and hence excludes an FKG measure on the curvature occupations. The same failure holds after writing the plaquette signs \(U_e=1-2q_e\): change both test functions' signs to convert their decreasing transforms into increasing functions, preserving the negative covariance.

Checking only individual edge pairs misses the obstruction. On these same three incident edges,

\[
 \operatorname{Cov}(q_1,q_2)=a(1-4a)>0,
 \qquad
 W(u)-4(u^4+4u^6+3u^8)=(1-u^4)(1+3u^4)>0.
 \tag{D23}
\]

The negative correlation is between one nonlinear increasing event and another edge. Original spin association concerns different random coordinates and does not contradict (D22).

Because (D22) holds for every positive \(\beta\), it also holds for the free cube with its homogeneous coupling set to the original \(\beta_c\). It is a finite-volume obstruction to a proposed general dual-ensemble inequality, not a counterexample to an inequality restricted to an infinite critical gauge state. It also does not rule out inequalities valid for a specially chosen family of monopole operators; those require their own proof.

## Original state and quantitative gap

For the original critical prescription, use a nested sequence of filled boxes \(X_L\), set every \(\beta_e=\beta_c\), and put \(K_*=-\frac12\log\tanh\beta_c\). For each fixed finite even \(A\), a fixed connecting chain \(\gamma\) eventually lies in the interior. Equations (D10)–(D13) hold in every such box and

\[
 \lim_{L\to\infty}\frac{Z_{G,L}[\gamma]}{Z_{G,L}[0]}
   =\mu_{\beta_c}^{\mathrm f}(\sigma_A)
 \tag{D24}
\]

by the stated definition of the original free state. This defines the required dual defect expectation with the correct finite boundary history. If a local weak gauge subsequence is taken, the fixed operator \(D_\gamma\) is local and bounded at fixed \(\gamma\), so its expectation has this same limit. No selection of another gauge state or assertion of gauge-state uniqueness is needed for (D24).

This passage contains no estimate uniform in long strings. In fact

\[
 e^{-2K_*|\gamma|}\le D_\gamma\le e^{2K_*|\gamma|},
 \tag{D25}
\]

whereas macroscopic separated spin insertions require strings of order \(a^{-1}\) in lattice length. The fixed-observable gauge limit alone does not control their renormalized moments.

To expose the actual non-Gaussian requirement, write \(\mathcal Z_A=Z_G[\gamma_A]\) in a box with \(H_1=0\), \(\partial\gamma_A=A\), and \(\mathcal Z_0=Z_G[0]\). For four distinct original spin sites,

\[
 -\kappa_4(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4})
 =\frac{
   \mathcal Z_{12}\mathcal Z_{34}
  +\mathcal Z_{13}\mathcal Z_{24}
  +\mathcal Z_{14}\mathcal Z_{23}
  -\mathcal Z_{1234}\mathcal Z_0}{\mathcal Z_0^2}.
 \tag{D26}
\]

This is an exact identity obtained by substituting (D11) into the cumulant definition. If two pair strings have disjoint edge supports, their positive defect operators multiply to the four-source operator. Their covariance subtracts only **one** pairing; the connected fourth cumulant subtracts all three. These are not interchangeable notions of defect interaction.

A useful new dual estimate would give a positive lower bound for the properly normalized numerator of (D26), at specified macroscopic configurations or after the fixed source summation defining \(\Phi_a(f)\). The algebraic path independence and (D16) supply no such bound. General curvature association is unavailable by (D22). Replacing the needed estimate by critical Wilson-loop scaling would use the wrong observable. A full conformal argument would additionally need to relate moved endpoints and their normalization, whereas Dirac-string deformations leave the endpoints fixed.

The binary-code formulation makes the same limitation explicit: \(\ker\partial_1\) is the cycle code, \(A\) is its syndrome, and \(W_A\) is a weighted coset enumerator. Topological ranks determine multiplicities and allowed classes. Critical exponents and connected cumulants depend on their weighted enumerators. No claim is made that topological information alone determines those weights.

## Exact check and continuation

The dependency-free [checker](../check/dual_surface.py), run as `uv run python check/dual_surface.py`, separately performs the following finite checks:

- Enumerates all 4096 cube edge subsets and all 64 gauge-face configurations, confirming all 128 source cosets and the exact curvature multiplicity two.
- Confirms (D18), (D21), and the identically zero joint-event polynomial; at the exact parameter \(u=1/5\), (D22) is \(-49/7204808\).
- Independently enumerates the 256 vertex-spin configurations at \(u=1/5\) and verifies every spin-source moment against its coset ratio.
- Computes the filled-box and one-cell-cavity boundary ranks and homology counts directly over \(\mathbb F_2\), including every boundary-of-boundary identity.

Its [stored result](../check/dual_surface.json) passed without numerical approximation. The enumeration corroborates the finite proofs; it supplies no scaling extrapolation.

Independent review by the `zero_spectrum` collaborator found and prompted the explicit sector factor and finite-boundary relative-cycle clarification in (D15)–(D15a). The four-edge square calculation records why omitting that factor is incorrect; the annular paragraph now also distinguishes general flat-sensitive characters from the flat-insensitive surface-boundary character. These repairs concern the extended Wilson dictionary, not the source identities (D10)–(D12), the cancellation (D16), or the cube counterexample.

This route is retained as an exact observable dictionary and a scoped obstruction record. Further work should begin only with a concrete new estimate on monopole fusion weights, a controlled defect-renormalization mechanism, or another way to use the original nearest-neighbor Gibbs measure beyond the identities already proved. No claim of non-Gaussianity, pure-power normalization, a full-grid scaling limit, or Möbius covariance is made.
