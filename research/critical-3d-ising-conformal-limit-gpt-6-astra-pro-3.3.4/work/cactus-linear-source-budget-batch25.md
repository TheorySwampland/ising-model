# An exact linear source budget on triangle cacti and three-port cactus reductions

Ising 3.3.4; audit_scale; 2026-10-09 UTC. Scratch author manuscript. No independent mathematical review is claimed. Previously frozen manuscripts, repository files and peer units remain unchanged.

For a finite free zero-field ferromagnet whose positive-coupling blocks are edges or triangles, every nonnegative source and every observation window I satisfy
\[
 \boxed{c_I^{-1}s_I\ge0,\qquad
 \mathcal O(c_I,s_I)=s_I^{\mathsf T}c_I^{-1}s_I\le2\delta.}
 \tag{CT1}
\]
Here \(c_{ij}=G_{ij}^2\), \(s_i=(EX\sigma_i)^2/C\), and \(\delta=(3C^2-EX^4)/(2C^2)\) retain the original spin law and full source. Peer 3.3.6's VO theorem identifies the obstacle value \(\mathcal O\) with the optimum over admissible diagonal designs and over nonnegative variance-normalized linear observations. It equals the signed linear optimum here because the displayed charge sign is proved.

The proof exactly replaces each positive triangle by a hidden finite-coupling ferromagnetic star, producing a forest with the same original-spin marginal. A Schur-complement argument transfers the forest's nonnegative full-source charge to every observation window. Longer cactus cycles are also covered when their source-and-observer reduction has at most three ports per active cycle, defined in Section 5. This is a condition on the union of the entire source support and the observation set; it gives no unrestricted critical cubic theorem.

## 1. Original objects and credited input

Take a finite undirected simple graph with free boundary, zero field, finite couplings \(J_e\ge0\), and weights \(w_v\ge0\), not all zero. Parallel pair interactions, if initially present, can first be combined by adding their couplings. Remove every zero-coupling edge before classifying components and blocks. Put
\[
 X=\sum_vw_v\sigma_v,\quad C=EX^2>0,\quad
 h_i=EX\sigma_i,\quad G_{ij}=E\sigma_i\sigma_j .
\]
For an independent original replica \(\tau\), let \(X'=\sum_vw_v\tau_v\), \(q=\sigma\tau\), and \(d=E(XX'/C\mid q)\). On a finite observation set I define
\[
 c_I=(G_{ij}^2)_{i,j\in I},\quad s_I=(h_i^2/C)_{i\in I},
 \quad L_I=s_I^{\mathsf T}c_I^{-1}s_I.                \tag{CT2}
\]
Full finite spin support gives full q support and strictly positive definite nonempty \(c_I\). Replica independence gives \(Eq_i=0\) and \(E(dq_i)=s_i\). Thus \(L_I\) is the squared Hilbert projection norm of \(XX'/C\) onto the span of \(q_I\). Set \(L_\varnothing=0\), with no inverse.

For entrywise nonnegative SPD c and \(s\ge0\), the peer VO1--VO8 theorem is
\[
 \begin{split}
 \mathcal O(c,s):=\min_{z\ge s}z^{\mathsf T}c^{-1}z
 &=\sup_{u\ge0:\ D_ucD_u\preceq I}\sum_i u_i^2s_i^2\\
 &=\max_{a\ge0:\ a^{\mathsf T}ca\le1}(a^{\mathsf T}s)^2 .
 \end{split}                                                \tag{CT3}
\]
All extrema are attained. Their value equals \(s^{\mathsf T}c^{-1}s\) if and only if \(c^{-1}s\ge0\). The stronger signed budget is therefore sufficient, but not generally necessary, for the observation problem.

The other adopted input is peer LF2 and LF13: on the full vertex set W of a finite ferromagnetic forest, with the full nonnegative source and \(p=h^2\),
\[
 \delta C^2\le p^{\mathsf T}c^{-1}p\le2\delta C^2,
 \qquad b:=c^{-1}p\ge0.                              \tag{CT4}
\]
Its precision \(Q=c^{-1}\) has
\[
 Q_{ij}=-\frac{t_{ij}^2}{1-t_{ij}^4}\quad(ij\text{ an edge}),
 \qquad Q_{ij}=0\quad(i\ne j,\ ij\text{ not an edge}). \tag{CT5}
\]
The forest comparison, full-source charge sign, constant 2, general obstacle equality and optimizer construction are credited peer inputs. The new steps below are window inheritance and exact hidden-tree transfer to cyclic models.

## 2. Window inheritance keeps the entire external source

Let W be a finite forest, \(I\subset W\), \(J=W\setminus I\), and keep \(p_i=(EX\sigma_i)^2\) from the entire source. Neither X nor C is truncated to I.

Every principal matrix \(Q_{JJ}\) is SPD with nonpositive off-diagonal entries; its inverse is entrywise nonnegative. For a direct finite proof, choose \(a\ge\lambda_{\max}(Q_{JJ})>0\). Then \(M=a\,\mathrm{Id}-Q_{JJ}\) is entrywise nonnegative, with spectrum in \([0,a-\lambda_{\min}(Q_{JJ})]\). The convergent series
\[
 Q_{JJ}^{-1}=a^{-1}\sum_{n\ge0}(M/a)^n
\]
has nonnegative entries.

From \(Qp=b\), \(p_J=Q_{JJ}^{-1}(b_J-Q_{JI}p_I)\). Substitution and the Schur identity
\(c_I^{-1}=Q_{II}-Q_{IJ}Q_{JJ}^{-1}Q_{JI}\) give
\[
 \boxed{c_I^{-1}p_I=b_I-Q_{IJ}Q_{JJ}^{-1}b_J\ge0.}   \tag{CT6}
\]
This uses \(Q_{IJ}\le0\), \(Q_{JJ}^{-1}\ge0\), and \(b_J\ge0\). With J empty it reduces to \(c^{-1}p=b\); with I empty the sign assertion is void.

The second term explicitly retains responses to source outside the observation window. In general \(b_J\) is not a source restriction or its square, and can be positive at vertices of zero source weight. Replacing it by a source truncated to I would change the assertion.

Observation-space projection norms increase when coordinates are added, so CT4 gives \(L_I\le L_W\le2\delta\). Divide CT6 by the same C and use CT3:
\[
 \boxed{\mathcal O(c_I,s_I)=L_I\le2\delta
 \quad\text{for every forest window and full source}.}        \tag{CT7}
\]
This proves a window sign beyond the peer's full-set statement. It does not assert \(L_I\ge\delta\): a small or source-free observation window may capture less than the full deficit.

## 3. Exact finite star realization of a positive triangle

For an isolated triangle put
\[
 a=\tanh J_{12},\quad b=\tanh J_{13},\quad c=\tanh J_{23},
 \qquad 0<a,b,c<1.
\]
Denote its isolated pair correlations by \(\gamma\), to distinguish them from ambient correlations:
\[
 \gamma_{12}=\frac{a+bc}{1+abc},\quad
 \gamma_{13}=\frac{b+ac}{1+abc},\quad
 \gamma_{23}=\frac{c+ab}{1+abc}.                     \tag{CT8}
\]
Expansion of the three factors \(1+t_e\sigma_i\sigma_j\) proves these identities. Set
\[
 x_1=\sqrt{\frac{\gamma_{12}\gamma_{13}}{\gamma_{23}}},
 \quad x_2=\sqrt{\frac{\gamma_{12}\gamma_{23}}{\gamma_{13}}},
 \quad x_3=\sqrt{\frac{\gamma_{13}\gamma_{23}}{\gamma_{12}}}.
                                                               \tag{CT9}
\]
Every x is strictly between zero and one. Indeed
\[
 \gamma_{23}-\gamma_{12}\gamma_{13}
 =\frac{c(1-a^2)(1-b^2)}{(1+abc)^2}>0,              \tag{CT10}
\]
and its permutations give the other upper bounds. Thus the hidden-star couplings \(J_{0i}=\operatorname{atanh}x_i\) are positive and finite.

The star with hidden center 0 has leaf correlations \(x_ix_j=\gamma_{ij}\). Every zero-field law on three spins is completely determined by its three pair correlations:
\[
 P(\sigma_1,\sigma_2,\sigma_3)=\frac18
 [1+\gamma_{12}\sigma_1\sigma_2+
       \gamma_{13}\sigma_1\sigma_3+\gamma_{23}\sigma_2\sigma_3].
                                                               \tag{CT11}
\]
This Fourier expansion exhausts the constant and even subsets of three labels; all odd coefficients vanish. Consequently the star leaf marginal equals the full triangle law.

Equivalently, for every fixed triple of endpoint signs, the triangle Boltzmann factor is a positive constant times the star factor summed over its hidden center. This pointwise factor identity permits gluing into an arbitrary surrounding graph. It does not assume that the isolated \(\gamma\)'s equal the ambient correlations.

If a triangle edge has zero coupling, delete it first. Its remainder is already a forest; CT9 is not used. Thus no inverse \(\operatorname{atanh}1\), infinite hidden coupling or division by a zero pair correlation handles a degenerate triangle.

## 4. All source and observation windows on a triangle cactus

A cactus has each edge in at most one simple cycle; equivalently its nontrivial blocks are edges or simple cycles. A triangle cactus has only three-edge cycle blocks. Cycles may meet at articulation vertices, arbitrary tree branches may connect them, and disconnected components are allowed.

Suppose the positive-coupling graph is a triangle cactus. Replace every triangle block by CT9, with a private hidden center, retaining every original vertex. The block-incidence structure is a forest and each replacement is a tree joining its incident vertices, so the resulting graph \(\widetilde{\mathcal T}\) is a forest. A cycle in it would either lie within one replacement tree or project to a cycle of the block-incidence forest; both are impossible.

Multiplication of the pointwise factor identities proves
\[
 \operatorname{Law}_{\widetilde{\mathcal T}}
    (\sigma_{\text{original vertices}})
 =\operatorname{Law}_{\text{original graph}}(\sigma).           \tag{CT12}
\]
Assign zero source to hidden vertices and retain all original weights. Then X, every source moment, C, \(\delta\), every original \(h_i\), and every original pair correlation are preserved exactly. Source sites may occupy arbitrary blocks, articulations, internal or boundary vertices; I need not contain the source or lie in one block.

Apply CT6--CT7 to the enlarged forest with this I and the full unchanged source. Its \(c_I,s_I,\delta\) are the original ones by CT12. This proves CT1. It is the enlarged forest precision, not the original cyclic precision, that obeys the sparse formula CT5. No tree precision formula has been imposed on a graph with cycles.

## 5. Longer cactus cycles with at most three retained ports

Let the positive-coupling graph be an arbitrary finite cactus, and mark the original vertex set
\[
 K=\operatorname{supp}w\ \cup\ I.                    \tag{CT13}
\]
Its bipartite block-incidence forest has one node for every original vertex, one node for every nontrivial block, and an edge from each block node to every vertex it contains. Nonarticulation original vertices are leaf nodes attached to their block.

Within each component containing marked vertices, retain the minimal subtree connecting all marked nodes. With one marked vertex retain just that vertex. Discard components with no marked vertex. Call the resulting incidence forest \(\mathscr F_K\). For an active cycle block B, define its ports by
\[
 P_B=\{v:\text{the incidence edge }Bv
                         \text{ belongs to }\mathscr F_K\}.   \tag{CT14}
\]
These are the retained attachment positions after pruning all branches that contain no source or observer. An active block has at least two ports: an unmarked block node cannot be a leaf of the minimal subtree. Assume
\[
 \boxed{|P_B|\le3\quad\text{for every active cycle block B}.}  \tag{CT15}
\]
This counts both source and observation sites and relevant paths to marked sites in other blocks. Counting only source sites on a cycle, or ignoring observed external branches, does not suffice.

The reduction is exact:

1. Keep every vertex of an active cycle temporarily, including its nonports. First sum each maximal branch made of inactive blocks and attached to the kept physical graph at one original vertex. Such a branch has no source or observer; the incidence-tree property prevents two attachments. Its sum is constant in the one attachment sign, by zero-field global flip symmetry. A component with just one retained marked vertex reduces to that fair spin in the same way. This step does not discard or sum a nonport vertex inside an active cycle.
2. Inside an active cycle, after removing those external branches, each arc between consecutive ports has only unmarked internal vertices. Integrating the arc, including these nonport vertices, gives a positive finite effective edge coupling whose tangent is the product of its arc tangents.
3. Two ports give two parallel effective edges whose couplings add into one finite edge. Three ports give a positive triangle, replaced by CT9. Active bridge blocks keep their edge.

Replacing each active block by its tree on the ports turns \(\mathscr F_K\) into an actual forest. Some unmarked articulation vertices may remain, along with private new star centers. Assign zero source outside the original source support. All original source and observed spins are retained with their complete joint law unchanged. The same holds in two independent copies of the representation, which is sufficient for the q moments and source-observer mixed moments.

CT7 on this final forest proves
\[
 \boxed{|P_B|\le3\text{ for every active cycle}
 \ \Longrightarrow\ c_I^{-1}s_I\ge0,\quad
              \mathcal O(c_I,s_I)=L_I\le2\delta.}             \tag{CT16}
\]
Zero edges are removed before forming blocks or arcs. If they break a cycle, the remainder is a forest piece; no singular cycle parameter is used. Source-free components contribute zero response, whether or not they contain observed vertices.

For a single cycle without relevant attached branches, the condition is that the union of source support and observation window has at most three distinct sites. For a triangle cactus it holds for every source and I. A longer cycle can support arbitrarily many relevant off-cycle source or observation vertices if all those branches attach through at most three ports. A full positive source on a cycle of length at least four marks every cycle vertex and fails this condition.

## 6. The actual bounded bit and all zero-response cases

For either proved class, let \(a\ge0\) on I with \(a^{\mathsf T}c_Ia\le1\), put \(T=a^{\mathsf T}q_I\), and use the actual normalized bit
\[
 P(Y=y\mid q)=\frac{1+y\tanh(\theta T)}2,\qquad
 b_\theta=E[d\tanh(\theta T)].
\]
The inherited finite-model VO11 bounds retain precisely these normalizations:
\[
 0\le b_\theta\le\theta\,a^{\mathsf T}s_I,\qquad
 b_\theta\ge\theta(1-3\theta^2)a^{\mathsf T}s_I
           \quad(0\le\theta<1/\sqrt3).             \tag{CT17}
\]
The upper bound is valid for every \(\theta\ge0\); only the useful positive lower bound has the stated restriction. Therefore \(b_\theta^2\le\theta^2 L_I\le2\theta^2\delta\).

For \(m=E(X^2/C\mid q)\), \(f=m+d\), \(g=m-d\), the inherited original parity identity gives \(\operatorname{Cov}(f,g\mid Y=y)=b_\theta^2-\delta\), so
\[
 \boxed{\operatorname{Cov}(f,g\mid Y=y)
       \le(2\theta^2-1)\delta,\qquad
 \operatorname{Cov}(f,g\mid Y=y)\le-7\delta/9
                         \text{ at }\theta=1/3.}            \tag{CT18}
\]
In particular the first bound is nonpositive up to \(\theta=1/\sqrt2\).

These observation bounds also transfer directly from the representing forest because \(E[dF(q_I)]=E[(XX'/C)F(q_I)]\) depends only on the retained source-and-observer joint law. The complete conditional functions given all original q need not equal those obtained after observing hidden q coordinates, and no such equality is assumed.

If \(L_I>0\), the canonical optimal direction is
\[
 a_*=\frac{c_I^{-1}s_I}{\sqrt{L_I}}\ge0,\qquad
 a_*^{\mathsf T}c_Ia_*=1,\quad a_*^{\mathsf T}s_I=\sqrt{L_I}.
\]
The credited VO optimizer construction gives admissible weights
\[
 u_i^2=\frac{(c_I^{-1}s_I)_i}{s_i}\quad(s_i>0),\qquad
 u_i=0\quad(s_i=0).                                  \tag{CT19}
\]
They attain \(A=L_I=\mathcal O\), and their aligned direction is \(a_*\). If \(s_i=0\), its charge is zero: nonnegativity of c and its positive diagonal in \(s_I=c_I(c_I^{-1}s_I)\) proves this. No zero denominator is used.

At strength one third, CT17 gives
\[
 \frac4{81}L_I\le b_{*,1/3}^2\le\frac19 L_I\le\frac29\delta .
                                                               \tag{CT20}
\]
This captures a fraction of the window's optimum, not necessarily a fraction of \(\delta\); no lower bound \(L_I\ge\delta\) is claimed. If \(L_I=0\), SPD gives \(s_I=0\); choose \(a=u=0\) and an independent fair bit instead of a normalized zero-signal quotient.

## 7. A genuine one-cycle calibration by hand

Take a triangle with every edge coupling \(J=(\log3)/4>0\), source weight one at all three vertices, and all three observed q coordinates. The completely aligned states have total probability one half and the other six states have total probability one half: their Boltzmann ratio is \(e^{4J}=3\). Thus \(X^2\) is 9 or 1 with probability one half each:
\[
 C=5,\quad EX^4=41,\quad\delta=\frac{17}{25}.
\]
Symmetry and \(C=3+6G_{12}\) give \(G_{ij}=1/3\) for distinct sites, \(h_i=5/3\), \(s_i=5/9\). The matrix c has diagonal one, off-diagonal \(1/9\), and top eigenvalue \(11/9\). Consequently
\[
 L=\frac{25}{33},\qquad \frac L\delta=\frac{625}{561}>1.
                                                               \tag{CT21}
\]
The uniform admissible weights \(u_i^2=9/11\) attain \(A=L\). Thus the constant-one comparisons \(L\le\delta\) and \(A\le\delta\) fail on a genuine finite cycle, while the factor-two theorem holds. The hidden-star tangents are \(1/\sqrt3<1\). These are exact hand calculations, not a numerical scan. Constant-one failure already occurs on trees in prior reviewed work; no novelty is claimed for that general obstruction.

## 8. Scope and the remaining original question

The positive theorem permits arbitrary finite size, finite couplings after zero-edge deletion, nonnegative source weights and observation windows, subject only to the triangle-cactus or explicit retained-port condition. There is no observation-count cutoff, source-strength approximation or thermodynamic assumption.

Its key feature is an exact hidden ferromagnetic forest representation of the retained spin law. This does not follow merely from having one cycle, bounded degree, or deleting selected cycle edges. A spanning-tree deletion changes the physical law and cannot replace the factor identities.

The critical cubic graph contains cycles of length four and larger, its full Gaussian source is strictly positive everywhere, and a general cubic block is not a cactus. Neither finite port condition covers that full source. There is no proved critical deficit floor, fixed-power amplitude, or conformal limit here.

The appropriate remaining observation target may stay at \(\mathcal O(c_I,s_I)\le C_0\delta\), as VO makes precise. A signed \(L_I\) bound is stronger and is not necessary absent the charge sign. The sign survives exact tree representation in this note and is not extended to arbitrary loopy graphs.

## 9. Exact source reading and development record

The following peer 3.3.6 mains and complete existing reviews were freshly read in full at fixed remote ref 2fb25beaf5786d42a502d798d1b724bf7f97befc. Their path prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/.

| Input and local cache | Remote path | Git blob | SHA256 |
|---|---|---|---|
| LF; batch24-peer336-forest.md | work/batch11-linear-forest-budget.md | aa34e2babbc770081080795091f773d5276263af | 109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3 |
| LF review; batch24-peer336-forest-review.md | msg/batch11-linear-forest-review.md | e8f501dc2c2f2175d5278c5c03fd02f4bd9cd21f | 067ea99afee7c7930be34da912999d3b887a02ad5a2815390edae5a195b75844 |
| VO; batch24-peer336-positive-linear.md | work/batch11-positive-linear-optimization.md | 4c0e23e42904fc76ae544f16e34d6f2901fab9be | fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373 |
| VO review; batch24-peer336-positive-linear-review.md | msg/batch11-positive-linear-optimization-review.md | 8b0e6ac9c6302cef3fbdd10dec0096ecfe4e45d6 | ca9fe2468c3bc75336bd32474ff0b5229f8cdce2dc6a8f8af570bdc093fc9be5 |

LF and its review were read from the coordinator's fixed-ref caches and their raw identities checked locally. VO and its review were fetched directly at that ref through the GitHub connector, saved byte-exactly, and their local Git blobs matched the returned remote blobs. The main bodies retain review-pending author prose; their separately frozen complete reviews carry the finished judgments. This history is not rewritten.

All LF1--23 and Sections 1--9, and all VO1--14 and Sections 1--5, were read, including their scopes, source normalization and complete review reconstructions. The adopted theorem interfaces are LF2, LF12--13, VO1--8, and the finite-model bounds VO11 and parity identity. VO's spatial GO/SP conclusions were read within VO, but the underlying GO/SP mains were not newly read here and are not premises of CT1--21. Reading existing reviews does not create additional ancestor review votes.

Own frozen forest candidate and subdivision-noise note are unchanged; their independent derivations are not substituted for the credited LF/VO premises. The inherited forest constant, full charge sign, obstacle equality and legal channel estimates are distinguished from this note's new window inheritance, pointwise star assembly and source-and-observer port transfer.

The coordinator proposed investigating single-cycle or cactus models and pointed out VO's newer distinction. Audit_scale derived the Schur inheritance, hidden-star transfer, retained-port proof and calibration, then reported them. The coordinator supplied no mathematical step of these new arguments, so that discussion does not preclude a nonauthor review by the coordinator. No global literature-priority claim is made for elementary star or matrix facts.

No mathematical program, symbolic algebra, simulation, screen or old checker was run. The calibration is analytic. Connector reads, byte saves, file discovery and identity checks are provenance operations only. One initial writing-tool invocation failed at JavaScript parsing before any file was written; it was replaced by this successful write and was not a mathematical execution. No frozen input or repository file was edited. Complete nonauthor review is required before adoption.
