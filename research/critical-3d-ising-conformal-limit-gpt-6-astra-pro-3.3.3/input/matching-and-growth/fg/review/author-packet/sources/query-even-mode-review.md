# Independent review of the actual tree even-mode calculation

Date: 2026-10-09. Reviewer: endpoint-bridge lane. Reviewed complete manuscript: [query even mode](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-even-mode.md), equations (T1)–(T36), together with both dedicated check programs and their recorded outputs. The reviewer did not participate in the tree manuscript's development or supply its recursion or asymptotic argument to the authors.

**Verdict: PASS.** The final main-file SHA-256 is `b53c13c5ef8c38bc7babecf1c2a82a2261b38303ee24207b2f4574c37fa9fa74`. The mathematical review used `c2768a22346c6d868d0efcc00bd3b09a282ad0e7a3b61e6ea3d0bea7a57abb03`; the final version changes only the review-status header and its link. No mathematical correction was requested.

The path identities, generic and centered recurrences, exact depth-six counterexample, fixed-parameter limit, and bound uniform in depth near the moment threshold all hold in their stated scope. They use the actual free-tree Ising law and its original same-source normalization. They do not prove or disprove the existence of a finite universal comparison constant, and do not give a result for the full critical cubic lattice.

## Actual allocation and source law

On a finite tree, the map from spins to a root sign and edge products is bijective. Under the free zero-field Ising weight, the root is fair and independent of the edge signs, and the latter are independent with means \(t_e\). Applying the same construction to the independent replica proves the actual overlap law in (T3)–(T4): \(q_o\) is fair and independent of the mutually independent \(\kappa_e\), whose plus probabilities are \(p_e=(1+t_e^2)/2\).

Fixing the complete overlap field determines every \(\kappa_e\). The remaining first-replica edge weight is \(\exp[J_e(1+\kappa_e)\theta_e]\). Thus the conditional edge coupling is \(2J_e\) on a constant-color edge and zero on the other edges. This gives \(a_e=t_e/p_e\), \(z_e=a_eI_e\), and exactly

\[
\mathbb Ez_e=t_e,\qquad \mathbb Ez_e^2=t_e^2/p_e.
\]

No tilted or substituted law is used for these variables. The complete root overlap sign remains part of the allocation observation, even though the even observable below does not depend on it.

The reviewer reconstructed (T10) by summing the two conditional color variances and their difference. An ordered pair contributes its product of \(a_e\)'s only if every path edge has constant color; its color is then determined by \(q_i\). This gives the two formulas for \(Cm\) and \(Cd\), with all ordered pairs and diagonal weights included. The original correlation sum is \(C=\sum_{i,j}w_iw_jT(P_{ij})\), and it is positive because the nonzero source has a positive diagonal contribution. Zero couplings create no division problem: every \(p_e\ge1/2\), and zero-correlation source pairs simply have zero mass in \(\pi\).

The relation between \(\delta\), \(f\), \(m\), and \(d\) is the already reviewed finite physical source identity in [query-bridge.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md). It is applied here with precisely the same two replicas, smearing, and second-moment normalizer. Color interchange reverses \(d\) and leaves \(m\) unchanged, proving their centered orthogonality.

## Two path formulas and their endpoint measure

The endpoint law \(\pi(i,j)=w_iw_jT(P_{ij})/C\) is normalized by the original two-point sum. Its product with itself is a device for summing \(C^2\), with two independent ordered endpoint samples. It does not assert independence of source-conditioned allocation configurations.

For two fixed paths, each shared edge appears twice in \(Z(P)Z(Q)\) and contributes \(t_e^2/p_e\), whereas two separate means would contribute \(t_e^2\). All other edges contribute their ordinary mean. Hence

\[
\mathbb E[Z(P)Z(Q)]=T(P)T(Q)B(P,Q).
\]

For the odd product, every edge in the path union is constrained to have \(\kappa_e=+1\) wherever the product has nonzero weight. On a tree, the part of the path from \(i\) to \(k\) outside that union is exactly the connector between the two source paths. Its independent overlap-edge means are \(t_e^2\), yielding the additional factor \(H(P,Q)\). If the paths meet, that connector is empty, including the cases of a single shared vertex or a repeated endpoint.

If the paths share an edge, \(H=1\). If they have no shared edge, \(B=1\). Thus \((B-1)(H-1)=0\), and subtraction gives

\[
\mathbb Ed^2-\operatorname{Var}(m)
=\mathbb E_{\pi\otimes\pi}[BH-B+1]
=\mathbb E_{\pi\otimes\pi}H.
\]

This proves all three statements in (T14), with their exact constants. The homogeneous version and the empty-product convention are correct even at \(t=0\). Plain vertex intersection is only one contribution to the connector expectation; disjoint paths generally retain a positive connector term. The manuscript correctly keeps that physical fourth-deficit contribution.

The pointwise common-edge exponential can be arbitrarily large while the connector factor is one. This by itself does not contradict an averaged comparison, because the original endpoint probabilities must also be included. The subsequent finite counterexample does include them through the exact source moments.

## Generic subtree recursion

For two subtrees joined at their roots by a new independent edge, the root-relative one-leg variable satisfies \(R'=R_A+zR_B\). Splitting the ordered pair sum into its two internal parts and the two orientations of the cross part gives

\[
M'=M_A+M_B+2zR_AR_B.
\]

Expanding these products independently reproduces each term in (T18). In particular,

\[
\mathbb E(M'R')
=U_{M,A}+tC_Ar_B+C_Br_A+tU_{M,B}
+2tH_Ar_B+2vr_AH_B.
\]

The last term requires the second joining-edge moment \(v\), not its squared first moment. The fourth cross term in \(\mathbb E(M'^2)\) likewise requires \(4vH_AH_B\). The manuscript has both factors correctly.

The independent physical-spin recursion in (T19) also follows from the original tree edge signs. Conditional on the root being plus, the combined spin sum is \(Z_A+\theta Z_B\); the edge contributes one to an even power and \(t\) to an odd power. Free-root symmetrization preserves its even moments. It is therefore legitimate to use the auxiliary nonzero conditional first and third moments in the recursion while identifying \(z_2,z_4\) with the original free-spin second and fourth moments. The consistency \(z_2=C\) and the normalizations in (T20) follow.

Zero-weight internal vertices or intermediate zero-source subtrees cause no problem in the merge: the raw moments remain defined, and normalization is only needed for the nonzero final source. The mathematical recursion permits nonuniform edges and arbitrary nonnegative weights. The finite regular-tree program specializes it to the advertised homogeneous examples.

## All seven centered moments

For the regular leaf source, the child variables \(B_i=z_iR_h^{(i)}\) are independent, have mean \(tr\) and variance \(D=vH-t^2r^2\), and satisfy \(\operatorname{Cov}(M_i,B_i)=tL\). The reviewer expanded the covariance of

\[
M'=\sum_iM_i+2\sum_{i<j}B_iB_j
\]

with \(R'=\sum_iB_i\), obtaining \(btL+2b(b-1)trD\).

For the variance, the internal terms contribute \(bV\). The covariance between an internal term and the cross-pair sum contributes \(4b(b-1)t^2rL\). In the cross-pair variance, disjoint pairs are independent, equal pairs contribute \(D^2+2D(tr)^2\), and two pairs sharing one child contribute \(D(tr)^2\). Counting these cases gives

\[
\operatorname{Var}\Bigl(\sum_{i<j}B_iB_j\Bigr)
=\frac{b(b-1)}2D^2+b(b-1)^2t^2r^2D.
\]

This proves the two centered allocation recurrences and their coefficients in (T23).

Separately expanding the third and fourth powers of the independent physical branch sums gives the centered spin recurrences. The third-power subtraction has residual coefficient \(2b(b^2-1)t^3r^3\). In the fourth power, the five index-multiplicity types listed in the manuscript leave

\[
K'=bK+4b(b-1)t^2rU+2b(b-1)(b^2+b-3)t^4r^4.
\]

The coefficient \(b^2+b-3\) is correct. All seven initial moments agree with a single leaf of weight one, including \(U_0=K_0=2\). The nonnegative recurrences give \(K_h>0\), so the ratio in (T24) is well defined at every finite depth. The factor \(1+4V/K\) retains the original normalization \(\delta=K/(2C^2)\).

## Independent rational depth-six certificate

The reviewer did not rerun the development enumeration, generic-recursion comparison, or exploratory scan. To check the displayed large integers independently, the binary recurrences at \(t=3/5\) were first solved for the simpler quantities and then evaluated through finite convolution sums. The resulting exact formulas are

\[
\begin{aligned}
r_h&=(6/5)^h,\\
D_h&=\frac{16}{25}(36/25)^h-\frac8{17}(18/17)^h,\\
U_h&=\frac{54}{11}(216/125)^h-\frac{32}{11}(6/5)^h,\\
L_h&=2r_h\sum_{j=0}^{h-1}D_j.
\end{aligned}
\]

The remaining two quantities are the finite sums

\[
K_h=2^{h+1}+\sum_{j=0}^{h-1}2^{h-1-j}
\left(8t^2r_jU_j+12t^4r_j^4\right),
\]

\[
V_h=\sum_{j=0}^{h-1}2^{h-1-j}
\left(8t^2r_jL_j+8t^2r_j^2D_j+4D_j^2\right).
\]

One exact rational evaluation of these formulas, without importing either author program, reproduced all four displayed fractions: \(K_6\), \(V_6\), \(3V_6-K_6\), and the ratio (T1). In particular,

\[
3V_6-K_6
=\frac{473794856449160295915577417762816}
{34726991488323271274566650390625}>0.
\]

The same finite computation gives a negative sign for \(3V_h-K_h\) at each depth zero through five. Thus the claimed first crossing is correct within this single fixed binary family; no graph-minimality claim is inferred.

The two equivalent failed comparisons following (T26) have the correct factors. Indeed \(\operatorname{Var}(f)\le(7/3)\delta\) is equivalent to \(3V\le K\). The conditional plus-color fourth deficit has mean \(C^2\delta+(3/2)C^2\operatorname{Var}(m)\), so bounding that mean by the original \(K=2C^2\delta\) is the same inequality. Conditioning changes the within-color coupling to \(2J\), and the manuscript correctly declines to infer this false comparison from source deletion at coupling \(J\).

## Fixed-parameter limit and threshold scope

The reviewer separately solved the normalized recurrences. The exact formula for \(C_h/b^h\) has forcing ratio \(\alpha=bt^2\), so its limit in (T28) requires \(\alpha<1\). The normalized \(H\) recurrence has factor \(1/(bp)\); its fixed point is \(p(b-1)/(bp-1)\). Substitution gives \(d_*=bt^2(1-p)/(bp-1)\). The normalized \(U,L\) equations have factor \(1/\lambda^2\), yielding the two constants in (T30).

Under \(\gamma=b^3t^4>1\), the normalized \(K,V\) recurrences have factor \(1/\gamma<1\). Their limiting forcings are exactly \(N_K,N_V\). This gives (T31)–(T33). The extra condition \(\alpha<1\) is used to conclude

\[
\delta_h\sim\frac{k_*}{2c^2}\alpha^{2h}\to0;
\]

it is not needed for the ratio limit when the other stated contractions hold. The source scale is tree depth at fixed coupling throughout this calculation.

At \(b=2,t=3/5\), direct rational substitution gives \(d_*=16/25\), \(u_*=54/11\), \(\ell_*=32/11\), \(N_K=107892/6875\), and \(N_V=81536/6875\). Hence the limit is exactly \(108509/26973\). The binary simplification (T34) also follows by putting \(s=t^2\); its denominator remains nonzero as \(t\) approaches \(2^{-3/4}\) from above. That fixed-parameter formula alone would not justify a coupled-depth limit, and the manuscript expressly distinguishes it from the following uniform bound.

For (T35)–(T36), assume \(bt>1\). The normalized \(H\) recurrence starts below its fixed point, with difference \((1-p)/(bp-1)>0\); the normalized \(U\) recurrence starts at two below \(u_*\), with the displayed positive difference \(2(1-t^2)/(b^2t^2-1)\). The nonnegative \(L\) recurrence is driven by a quantity bounded by \(d_*\). These facts prove all three finite-depth inequalities in (T35), including the lower bound on \(U_h/r_h^3\).

The \(V\) forcing is then at most \(N_Vr_h^4\), while the \(K\) forcing is at least \(\underline N_Kr_h^4\). Their homogeneous multiplier is the same \(b\), and \(V_0=0,K_0=2\), so induction proves \(V_h\le(N_V/\underline N_K)K_h\) at every depth. The coefficient is continuous for fixed \(b\) on \(1/b<t<1\). Since \(b^{-3/4}\) is strictly inside that interval, the claimed local bound for every sequence \(t_h\to b^{-3/4}\) is valid without interchanging limits. It is a coarse uniform bound, not a sharp threshold or global optimization theorem.

## Computation, provenance, and scope

The two author programs were read in full. The generic program derives its five allocation moments and original spin moments by the merge formulas and checks three small actual two-replica models through the already frozen original-spin enumerator. The exact program compares all seven centered moments against that generic computation using rational arithmetic. Its depth-six certificate and exact limiting fraction agree with the independent calculation above. The recorded large-depth Decimal evaluations are correctly described as illustrative evaluations, not interval certificates. The count of 294 earlier exploratory rows follows from the stated parameter, profile, branching, and depth choices.

The reviewed check hashes are:

| File | SHA-256 |
| --- | --- |
| `check/tree-even-mode-probe.py` | `9572dd6b5a85816a4dfe2e00d2a0a1c5e3eed3a522c48ee41a6d867cc6f3340d` |
| `check/tree-even-mode-probe.json` | `ba09c730b759b40d4e22d18e94645eac40d73f24fbc939a4194419cdf3a2653d` |
| `check/tree-even-mode-exact.py` | `c376676bd1a5dacd60ade9d0162567ea4972213dce6c4af89722209ae3b4279d` |
| `check/tree-even-mode-exact.json` | `ad30608917c79c70a7e04c5e751ec137dddccfdf208c7b01423d3135d03f4721` |

The finite counterexample has 127 vertices, 64 distinct leaf source vertices, nonnegative weights, and the physical coupling \(J=\log2\), for which \(\tanh J=3/5\). The growing family is an abstract binary tree. Its bounded degree does not supply an embedding into the cubic lattice with every edge of unit length: an injective such embedding would put exponentially many vertices into a lattice ball of radius equal to the depth. The manuscript accurately states this obstruction and does not claim that its one finite member alone is ruled out by that asymptotic volume argument.

The new lower requirement on a universal constant concerns all finite free ferromagnets and all their couplings and nonnegative sources. It goes beyond the path family's necessary value \(7/3\), while proving neither that any proposed larger constant suffices nor that every finite constant fails. The boundary-leaf source, branching geometry, and coupling here leave the full critical cubic smooth-source problem unresolved. No conclusion about the different current-component quantity in another unit is adopted.
