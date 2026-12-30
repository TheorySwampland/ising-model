# Independent review of connected plane kernels and sparse cubic Gram stability

Date: 2026-10-07. Reviewer: audit_old_unit, unit Ising 3.3.3. The author of the target is the current-mixing investigator. This is a full non-author review of the frozen NK candidate. The reviewer previously checked the root-proposed six-matching lemma separately; that discussion was not a substitute for reading the complete present manuscript and its remaining dependencies.

**Verdict: the mathematics of NK1–NK33 passes within its stated finite, conditional-power, and probabilistic scope.** No required mathematical repair was found. The distinct-index four-point Hilbert–Schmidt estimate and the repeated-index operator estimate are correctly separated. The conclusion is tightness of the inverse in the specified normal-ordered coefficient coordinates, not convergence of the complete cubic projection.

Two source/scope points are made explicit below. The printed ADC equation (3.11) uses infinite-volume notation after the surrounding extension discussion; the finite counterpart needed here follows directly from its finite switching lemma and is reconstructed in §2. The illustrative lower bound NK31 uses the actual SL12 mask with fixed \(\alpha>0\) and a nonzero smooth profile, or at least a uniform positive lower bound on a smaller patch. It is not asserted for arbitrary masks satisfying only the upper bound NK26. The referenced SL12 setting supplies this condition.

## 1. Exact frozen target and reading record

The target read completely is:

\[
\texttt{/workspace/scratch/321656ef29d0/audit-mixing/sparse-cubic-probe/normal-ordered-kernel-notes.md}.
\]

| Item | Value |
| --- | --- |
| Bytes / lines | 21,197 / 524 |
| SHA256 | 772ae11f613ce91a855d49d1270bfa41aed8278474df0a5c53b322752753aa51 |
| Git blob | 93dc5cace74b63ef73d407937f148d9cff052f6f |
| Scope read | All text, NK1–NK33, source table and limitations |
| Source status | Same-session frozen scratch; no claim that these bytes were already published |

The following necessary sources were directly read and checked rather than adopted from a review label.

| Source | Fixed object | Reading and use |
| --- | --- | --- |
| Peer 3.3.4 [contact-removal.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/contact-removal.md) | Commit f245ef496b4de1c8fba44871c6b1f1f2afa9163c; 19,340 bytes / 260 lines; blob e3a32559d05ae9c9627b264246d94293fdd4fef3; SHA256 5c0d781a2bfdabbbe9b792d1dfb6c28a55618fbfacc4acd1148634fa982faad4 | §1 in full, finite recursion and distinct-leaf repetition argument. The local fetched copy reproduces the exact blob. Its later contact/OS theorem stack is not a dependency of NK. |
| Author's top-degree-coercivity.md | 14,703 bytes / 371 lines; SHA256 946460d967d38fef26a5f2d2a1cb8bf0a7c2caf9bc9761a77ec48b1109dddf8e; blob 0d4faac4f9abaabb042ddbfd07ad4f5507d2b107 | Complete TC1–TC19, including the conditional block proof, tensor quotient, random cover, Schur algebra, raw-Gram counterexample and normal ordering. |
| Own [linear-plane-projection.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/linear-plane-projection.md) | SHA256 c75fb71f4946c257384f6c3c776b93c54cacfc96fe99f94472f9b983a989af40; blob 30228b0357c27b2d89bfae101f172be9f104b99b | LP10's whole finite-energy proof reopened. No graph-core/infinite-plane inverse theorem is needed for NK33. |
| Own [sparse-plane-linear-observation.md](https://github.com/TheorySwampland/ising-model/blob/4ed9ab75e9af1c18a3b1684746be01d52e81bcf6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sparse-plane-linear-observation.md) | SHA256 5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19; blob 7fc53abfeee95250f5fd8c4670724ccffe7121cc | The exact fixed smooth profile, positive strength and probabilities in SL12 reopened. Its continuum record theorem is not used for finite inverse tightness. |
| Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4#S3) | Primary HTML version v4 | Finite current setup, Lemma 3.3, (3.6)–(3.7), and (3.11) read directly; finite specialization derived below. No infinite-current geometry or four-dimensional scaling result is imported. |
| Reviewer's prior six-cycle-envelope-audit.md | 20,075 bytes / 410 lines; SHA256 7b2bdd4bff0f535dc8270e6d01b32fabd4403fae40762ccbc7b1912ced7d5c15; blob 0b9f0d0a99bc26c581e2642ce921d0bd70180e14 | Separate completed proof of the matching lemma, pointwise three-plus-three Young bound, real-mesh extension and \(\delta+a\) diagonal estimate. NK's actual constants and use were read again. |

The TC source's independent review status was not used to replace its proof. No new numerical or implementation test is required for the finite identities and norm estimates checked here. Only this scratch review is created; the author candidate, prior six-cycle audit and repository files remain unchanged.

## 2. Finite current inputs, repeated marks and source conventions

Let \(x_1,\ldots,x_n\) initially be distinct vertices in a connected finite graph with positive couplings. A current with even source set \(A=\{x_1,\ldots,x_n\}\) has an even number of sources in each connected component. Thus the component of \(x_1\), also after adding a sourceless current, contains some other source. Finite switching gives
\[
 S_A\,P^{A,\varnothing}(x_1\leftrightarrow x_j)
 =G_{1j}S_{\widehat{1j}}.
 \tag{RN1}
\]
Each probability is at most one, yielding \(S_A\ge G_{12}S_{\widehat{12}}\). Their sum over \(j=2,\ldots,n\) is at least one, yielding the full pairing recursion. Subtract the distinguished \(j=2\) term:
\[
 0\le S_A-G_{12}S_{\widehat{12}}
 \le\sum_{j=3}^nG_{1j}S_{\widehat{1j}}.
 \tag{RN2}
\]
If source weights vanish on a disconnected or zero-coupling graph, the probability notation may be undefined; the displayed polynomial moment inequalities pass by continuity from positive connected finite systems. No division is needed in the final statement.

The four-point inequality can likewise be derived wholly finitely. In the \(A=\{1,2,3,4\}\), sourceless union, let \(E_*\) denote all four sources being in one component. The sum of the three indicators \(1\leftrightarrow j\), \(j=2,3,4\), equals \(1+2\mathbf1_{E_*}\). RN1 therefore gives
\[
 U_4=S_4-\sum_{\rm pairings}G_{ij}G_{kl}
       =-2S_4P^{1234,\varnothing}(E_*).
\]
For any pairing \(ij,kl\), switching with the all-four-connected indicator gives
\[
 S_4P^{1234,\varnothing}(E_*)
 =G_{ij}G_{kl}P^{ij,kl}(E_*).
\]
Hence
\[
 -2G_{ij}G_{kl}\le U_4\le0
\]
for every pairing, which is NK3. This is the finite counterpart of the printed ADC (3.11). Although that displayed equation follows the paper's infinite-volume discussion and omits a finite-volume subscript, the proof just given uses only (3.6)–(3.7). No assertion about infinite current paths is needed.

For repetitions, attach a distinct leaf \(y_i\) to every formal label's parent \(x_i\), with the same positive finite coupling \(K\), and set \(\tau=\tanh K\). Summing all leaves preserves the original graph marginal exactly. Conditional on the parent spins, the leaves are independent and have means \(\tau\sigma_{x_i}\). Thus, for every subset of distinct formal labels \(A\),
\[
 E\prod_{i\in A}\sigma_{y_i}
   =\tau^{|A|}E\prod_{i\in A}\sigma_{x_i}.
 \tag{RN3}
\]
This holds even when several parents coincide. Every term of RN2 carries the same factor \(\tau^n\), and every term in the four-point cumulant and its pairing bound carries \(\tau^4\). Therefore the inequalities transfer to repeated parents already by division at finite \(K>0\); the source's \(K\to\infty\) proof is also valid. The auxiliary leaves do not change the target law. The finite inequalities do not impose the degree or coupling cap used later for TC/LP, so no such hypothesis is lost during this device.

Cumulants throughout are cumulants of labelled random variables, not source sets with multiplicities silently erased. This is sufficient for every use of repetitions in NK5, NK12, NK23 and NK28.

## 3. Exact six-point cancellation: NK4–NK9

For \(B=\{3,4,5,6\}\), set \(W=W^{\neg12}\). The centered six-variable cumulant expansion is exactly
\[
 U_6=S_{123456}
   -\sum_{\{i,j\}\subset[6]}G_{ij}S_{\widehat{ij}}
   +2\sum_{M\in\mathcal M_6}w_M.
 \tag{RN4}
\]
Global spin flip eliminates odd blocks; the surviving nontrivial partitions are one pair and one four-block, with coefficient \(-1\), and three pairs, with coefficient \(+2\). This remains an algebraic identity with repeated variables.

Write the target's \(D,A_1,A_2,C\). RN2 gives \(0\le D\le A_1\). The four-variable recursion implies the ordinary Wick bound on each four-spin moment, so
\[
 0\le A_1\le W,\qquad 0\le A_2\le W.
\]
For \(C\), RN2 at four labels gives
\[
 0\le S_{12kl}-G_{12}G_{kl}
 \le G_{1k}G_{2l}+G_{1l}G_{2k}.
\]
Each matching avoiding \(12\) has exactly one edge entirely inside \(B\). This edge indexes one summand of \(C\); the other two matching edges specify exactly one term of the upper bound above. Thus \(0\le C\le W\), with multiplicity one. Similarly each matching is counted once in \(A_1\) by the edge incident to 1, and once in \(A_2\) by the edge incident to 2.

The six \(B\)-pair terms removed from \(C\) produce
\[
 \sum_{\{i,j\}\subset B}G_{ij}G_{12}G_{kl}
 =2G_{12}\sum_{M_B\in\mathcal M_4}\prod_{e\in M_B}G_e.
\]
There is a factor two because either edge of a four-label matching can be the selected \(ij\). This cancels exactly the part of \(2\sum_{\mathcal M_6}w_M\) that contains \(12\). No term remains with an erroneous factor one. Substitution into RN4 gives
\[
 U_6=D-A_1-A_2-C+2W.
 \tag{RN5}
\]
Its lower bound is \(-W\), since \(D\ge0\) and the other three quantities are at most \(W\). Its upper bound is \(2W\), since \(D-A_1\le0\) and \(A_2,C\ge0\). Relabel the distinguished edge:
\[
 -W^{\neg e}\le U_6\le2W^{\neg e},
 \qquad |U_6|\le2\min_eW^{\neg e}.
 \tag{RN6}
\]
This is a genuine finite Ising inequality, with no sign assumption on \(U_6\), and with repetitions justified by §2.

## 4. Matching, six-cycle and real-mesh bounds: NK10–NK22

For arbitrary nonnegative matching weights, \(F\le12t\). The threshold family of weights at least \(t\) has no common edge. A pairwise-intersecting matching family on six labels must have a common edge: two distinct members share exactly one edge; after writing their remaining four-label matchings as \(34,56\) and \(35,46\), an avoiding third matching cannot meet both without reusing a vertex. Therefore the threshold family contains a disjoint pair with product at least \(t^2\).

It follows that
\[
 F^2\le144\sum_{\{M,N\}:M\cap N=\varnothing}w_Mw_N.
\]
The sum is unordered. Each union is a simple alternating six-cycle, and the converse decomposition is unique as an unordered pair. There are sixty such cycles. Combining with RN6 yields precisely
\[
 |U_6|^2\le576\sum_{C\in\mathcal C_6}\prod_{ij\in E(C)}G_{ij}.
 \tag{RN7}
\]
The factor \(576\) in NK12 is correct.

For the truncated planar power kernel \(k(x)=|x|_\infty^{-p}\mathbf1_{\{|x|\le L\}}\), the three-plus-three form of Young gives
\[
 \|k*k\|_{3/2}\le\|k\|_{6/5}^2,\qquad
 \|k^{*3}\|_2\le\|k\|_{6/5}^3.
\]
It is finite for \(0<p<5/3\). Fixing a cycle anchor and applying Tonelli to the two three-edge paths yields the exact integral
\(\int k^{*3}(u)k^{*3}(-u)\,du\), bounded by \(\|k\|_{6/5}^6\). Thus NK15 has no exceptional-point problem at the origin of an essentially bounded convolution.

Raising a cycle product to power \(q>1\) is the same integrability calculation with exponent \(pq\). For \(pq<5/3\), the continuous cycle sum lies in \(L^q(K^6)\). The union of the fifteen pairwise \(\varepsilon\)-diagonals has volume \(O_K(\varepsilon^2)\). Hölder gives NK16 for every
\[
 0<\eta_6<2-\frac{6p}{5}.
\]
Choosing \(2(1-1/q)\ge\eta_6\) is sufficient for \(0<\varepsilon\le1\), as stated.

For the exact infinity-norm floor cells,
\[
 |x-y|_\infty\le a(1+|z-w|_\infty).
\]
Together with the finite-box domination by NK1-P, this gives
\[
 c^2a^{-p}G_N(z,w)\le c^2C_P|x-y|_\infty^{-p}.
\]
It includes \(z=w\); the continuous coordinates then lie in a cell of diameter \(a\) in this norm. Homogeneity gives the single majorant NK20 for every real mesh and all finite free outer boxes containing the marks.

There are six independent plane cells, with volume \(a^{12}\), while the squared cumulant normalization is \(c^{12}a^{-6p}\). This yields NK21's power \(a^{12-6p}\). A lattice \(\varepsilon\)-diagonal extends into a continuous \((\varepsilon+a)\)-diagonal. This proves NK22 with the stated \(\varepsilon+a\) term and uniform outer-box constants. Its repeated-site contribution is \(O(a^{\eta_6})\) in this volume normalization.

NK correctly keeps the order
\(\lim_{\varepsilon\downarrow0}\limsup_{a\downarrow0}\). It does not claim a fixed coarse mesh's repeated-site contribution vanishes as only \(\varepsilon\to0\).

The final convergence qualification is also correct. An independently established almost-everywhere or locally uniform off-diagonal kernel limit, plus the common square majorant, gives strong \(L^2\) convergence. Weak moment convergence alone does not. Uniform \(L^2\) bounds provide weakly convergent subsequences, and any weak limit retains the appropriate bound; this is a compactness statement, not identification of the law or its density.

## 5. Four-point cycles and the strict \(p<3/2\) range

Let \(v_1,v_2,v_3\) be the three four-label pairing products. NK3 gives
\[
 U_4^2\le4\min_jv_j^2\le4v_iv_j
 \quad(i\ne j).
\]
Two different four-label pairings form one of the three four-cycles. Summing their positive bounds gives NK23; its constant is intentionally non-sharp and valid.

The four-cycle integral splits into two two-edge paths. The relevant estimate is
\[
 k\in L^{4/3},\qquad \|k*k\|_2\le\|k\|_{4/3}^2,
\]
which is finite precisely under the stated sufficient condition \(p<3/2\). Raising the product to a power \(q>1\) requires \(pq<3/2\). The same floor-cell calculation therefore gives
\[
 a^{8-4p}\sum U_{4,N}^2\le C
\]
and the rate \(C(\varepsilon+a)^{\eta_4}\) for
\(0<\eta_4<2-4p/3\). The four-cell factor is \(a^8\), and the squared rescaled cumulant factor is \(c^8a^{-4p}\). All powers in NK24 are correct.

At \(p=3/2\), the positive four-cycle majorant has no integrability furnished by this argument. NK explicitly withholds the uniform four-point \(L^2\) bound and hence the sparse off-overlap estimate at that endpoint. It would be incorrect to extend the inverse-tightness theorem to \(p=3/2\) from the displayed calculations alone.

The restriction \(p>1\) in the sparse application has a different use: it makes the original, unrescaled lattice plane sum \(s_2=\sum G_\infty^2\) finite. Thus the working interval \(1<p<3/2\) simultaneously handles microscopic overlaps and continuum four-point volume sums. It is an explicit conditional interval, not an exponent theorem for the actual model.

## 6. Conditional continuum normal-ordering operator: NK25

For two labelled triples in the present centered spin-flip law, expanding the two normal-ordered cubics cancels all within-triple two-point contractions. Odd joint cumulants vanish by spin flip. The six fully cross-paired Gaussian terms remain. In the fourth-cumulant-times-second part, the six internal choices cancel, leaving nine cross choices. The connected sixth cumulant remains. This yields exactly
\[
 \mathcal H_3(\mathbf x,\mathbf y)
 =\sum_{\pi\in S_3}\prod_{i=1}^3g(x_i,y_{\pi(i)})
 +\sum_{i,j=1}^3g(x_i,y_j)
      u_4(\mathbf x_{\widehat i},\mathbf y_{\widehat j})
 +u_6(\mathbf x,\mathbf y).
 \tag{RN8}
\]
The TC19 identity holds also when the triples overlap, because it is an identity of labelled cumulants, not a claim about distinct source sets. The continuum passage in NK25 is expressly conditioned on an actual same-law trace, densities and the needed lattice-limit identification.

On \(\mathcal H=L^2(K,\rho dx)\), with \(K\) bounded and \(\rho\) bounded nonnegative, the nonnegative kernel \(g\le C|x-y|^{-p}\) has uniformly bounded absolute row integrals for \(p<2\). Its symmetric covariance operator \(C\) is therefore bounded. Tensor permutations are unitary in the product measure.

Each of the six Gaussian terms is a permuted \(C^{\otimes3}\), with norm \(\|C\|^3\). For a mixed term, choose one of the two *cross* pairings in the four-point minimum NK3. Its absolute kernel is then bounded by
\[
 2g(x_i,y_j)g(x_{i'},y_{j'})g(x_{i''},y_{j''}),
\]
a fully cross-paired product. For an arbitrary real or complex coefficient function \(h\), apply that positive integral operator to \(|h|\):
\[
 |K_{\rm mixed}h|\le2A|h|,\qquad
 \|K_{\rm mixed}h\|_2\le2\|C\|^3\|h\|_2.
 \tag{RN9}
\]
This is a valid signed-input operator argument. It is not the generally false inference that entrywise domination implies a quadratic-form order.

The last term \(u_6\) is Hilbert–Schmidt by NK20 when \(p<5/3\); the bounded density \(\rho\) only supplies a fixed factor in the six-variable integral. One explicit sufficient total norm bound is
\[
 \|\mathcal H_3\|_{\rm op}
 \le24\|C\|^3+\|u_6\|_{{\rm HS},\,\rho^{\otimes6}}.
 \tag{RN10}
\]
The nine mixed terms need not individually be Hilbert–Schmidt. In particular this operator conclusion permits \(3/2\le p<5/3\) under its stated density/law premises, even though the separate sparse cross-Gram argument in §§7–8 does not.

Positivity follows where RN8 is identified with the actual cubic covariance on a dense test space and then extended by the bounded operator. Merely choosing arbitrary densities satisfying upper bounds would not supply that positivity or a trace law. NK retains this conditional premise and makes no noisy-posterior or optimized-predictor identification here.

## 7. The two different cross-Gram estimates: NK26–NK31

The feature \(\zeta_{ijk}\) uses three distinct observed vertices, and columns are indexed by unordered three-element subsets. For a row \(i\), finite cumulant algebra gives
\[
 E[\sigma_i\zeta_{jkl}]=U_4(i,j,k,l).
\]
When \(i\) belongs to the triple, \(\sigma_i^2=1\) gives directly
\[
 U_4(i,i,j,k)
 =G_{jk}-[G_{ii}G_{jk}+G_{ij}G_{ik}+G_{ik}G_{ij}]
 =-2G_{ij}G_{ik}.
 \tag{RN11}
\]

For a signed vector \(b\) on unordered triples,
\[
 (\mathsf K_B^{\rm ov}b)_i
 =-2\sum_{\{j,k\}\subset B\setminus\{i\}}
                   G_{ij}G_{ik}\,b_{\{i,j,k\}}.
\]
Cauchy–Schwarz gives a coefficient-square factor
\[
 4\sum_{\{j,k\}}G_{ij}^2G_{ik}^2
 \le2\left(\sum_{j\ne i}G_{ij}^2\right)^2
 \le2s_2^2.
\]
Here \(s_2\) uses the actual infinite lattice function and finite-box GKS domination. Summing rows counts every triple exactly three times:
\[
 \|\mathsf K_B^{\rm ov}b\|_2^2
 \le6s_2^2\|b\|_2^2.
 \tag{RN12}
\]
This verifies NK29's coefficient \(6\), including all close triples and all masks, deterministically. No positivity of \(b\) is used.

For the off-overlap matrix, the row and its triple comprise four distinct sites. Mask independence therefore gives exactly one factor of the observation probability per site:
\[
 E_B\|\mathsf K_B^{\rm off}\|_{\rm HS}^2
 =\sum_{i\notin S}\pi_i\prod_{j\in S}\pi_j\,U_4(i,S)^2.
\]
Using \(\pi_i\le C_\pi a^{2-p}\), then enlarging the unordered-index sum to all ordered quadruples, yields
\[
 E_B\|\mathsf K_B^{\rm off}\|_{\rm HS}^2
 \le C a^{8-4p}\sum_{\Lambda_a^4}U_4^2\le C.
 \tag{RN13}
\]
The enlargement only changes a harmless finite multiplicity. It introduces no hidden repeated-mask independence assumption because the actual equality was first restricted to four distinct sites.

Thus
\[
 \|\mathsf K_B\|_{\rm op}
 \le\sqrt6\,s_2+\|\mathsf K_B^{\rm off}\|_{\rm HS},
\]
and for \(M>\sqrt6s_2\),
\[
 P_B(\|\mathsf K_B\|_{\rm op}>M)
 \le\frac{C}{(M-\sqrt6s_2)^2}.
 \tag{RN14}
\]
The constants are uniform in real meshes and admissible finite free outer boxes. This is probabilistic tightness for the varying finite coefficient spaces, not convergence to a single limiting operator.

### The exact scope of the full-HS lower example

Take fixed distinct nonzero lattice offsets \(e,f\) in the plane, so the three sites \(i,i+e,i+f\) are distinct. In the infinite critical state,
\[
 |U_4(i,i,i+e,i+f)|^2=4G(e)^2G(f)^2>0
\]
is independent of \(i\).

For the actual SL12 mask, fix \(\alpha>0\) and nonzero nonnegative smooth \(\rho\). A smaller patch exists on which \(\rho\ge\rho_0>0\); choose \(i\)'s in an interior subpatch so their two fixed lattice offsets also lie there for small \(a\). There are \(\asymp a^{-2}\) such \(i\)'s, and
\[
 \pi_i\pi_{i+e}\pi_{i+f}\asymp a^{6-3p}.
\]
Each gives a different row/column matrix entry. Therefore
\[
 E_B\|\mathsf K_B\|_{\rm HS}^2\ge c a^{4-3p},
 \tag{RN15}
\]
which diverges for \(p>4/3\). No factor of \(\pi_i^2\) is inserted for the repeated occurrence of \(i\). This is precisely NK31's power.

RN15 requires the actual positive profile, or an equivalent uniform lower probability bound on the selected patch. It is not implied by NK26's upper bound alone, which includes the empty mask. Pointwise positivity of an arbitrary bounded measurable function, without the smoothness inherited from SL12 or a uniform lower patch, is not a substitute. Read with the specified actual SL mask, no source condition is missing.

The lower estimate itself needs only fixed local positive correlations and this chosen mask scaling. It does not establish that the actual critical model satisfies NK1-P for an exponent in \((4/3,3/2)\). Its purpose is to explain why the complete-HS conclusion cannot be inferred from the off-overlap calculation, and it is compatible with the operator estimate RN12. At fixed mesh all relevant sums are finite, so the same comparison can be reached by taking the free outer-volume limit first.

## 8. Independent check of the TC Schur input

The full finite TC proof was read because NK33 genuinely depends on it.

Fix an observed subset \(I\) with induced connected components of size at most three, and condition on all spins outside \(I\). Different components are then conditionally independent. On a component of size \(s\le3\), the absolute conditional Hamiltonian is at most \(sDJ_*\). Its density relative to the uniform spin law is at least
\[
 e^{-2sDJ_*}\ge\gamma:=e^{-6DJ_*}.
\]
The fields arising from the exterior have bounded magnitude; their signs do not require a correlation comparison.

For the quotient of degree-\(r\) Walsh monomials by degrees below \(r\), taking the infimum over the lower coefficients commutes with the lower density inequality in the needed direction. Uniform-law Walsh orthogonality therefore gives a quotient Gram at least \(\gamma I\).

Tensor products of these conditional quotient spaces, with degree allocations summing to three, are mutually orthogonal. A monomial using any exterior vertex has conditional degree less than three inside \(I\), so it is killed. For a surviving triple contained in \(I\), only its matching degree allocation survives. The tensor quotient Gram has at most three occupied factors and is at least \(\gamma^3 I\). It follows conditionally, and hence after averaging, that
\[
 EP^2\ge\gamma^3\sum_{\substack{S\subset I\\|S|=3}}b_S^2.
\]

Now independently select vertices of the observed set with probability \(\theta\), and retain only selected components of size at most three. A given triple \(S\) lies in the retained set whenever its three vertices are selected and every observed neighbor outside \(S\) is unselected. This event has probability at least
\(\theta^3(1-\theta)^{3D}\), whether or not the triple itself is connected. Averaging gives TC3:
\[
 EP^2\ge c_3\sum_{|S|=3}b_S^2,\qquad
 c_3=\gamma^3\theta^3(1-\theta)^{3D}.
 \tag{RN16}
\]
For \(D=6,J_*=\beta_c,\theta=1/2\), the source's
\(c_3=2^{-21}e^{-108\beta_c}\) is correct.

The coefficient of every surviving triple remains its original deterministic \(b_S\); arbitrary lower-degree terms cannot cancel its degree-three quotient. For a random mask the entire argument is applied conditionally on the mask, not on the observed spin values.

Taking the infimum over all linear coefficients yields
\[
 H_B^{\rm raw}-(K_B^{\rm raw})^TG_B^{-1}K_B^{\rm raw}
 \succeq c_3 I.
 \tag{RN17}
\]
Replacing raw cubics by \(\zeta=T-Q^T\sigma_B\) only changes the linear part of each cubic column. The set over which the linear infimum is taken is unchanged. Hence the same Schur complement and bound hold in NK32.

The source's raw-Gram counterexample also checks: on a free path with fixed coupling, independent bond variables give
\[
 P_m=\sigma_0\left(m^{-1}\sum_{j=1}^m\tau_{2j}-\tanh K\right),
 \quad EP_m^2=(1-\tanh^2K)/m,
\]
while the squared linear coefficient is \(\tanh^2K\). It rules out uniform coercivity of the full raw coefficient vector. It does not contradict the top-degree quotient bound or the later probabilistic normal-ordered inverse bound.

## 9. Linear finite energy, the exact inverse formula, and bad masks

LP10 applies to every finite observed subset \(B\), not only a complete plane. Condition outside one checkerboard parity in its support: the remaining spins are independent, with conditional variances at least \(\operatorname{sech}^2(6\beta_c)\). Repeat for the other parity. The two bounds give
\[
 G_B\succeq\eta I,\qquad
 \eta=\tfrac12\operatorname{sech}^2(6\beta_c).
 \tag{RN18}
\]
It is uniform in the finite box and in the choice of mask.

With \(K=\mathsf K_B\), \(S=\mathsf S_B\succeq c_3I\), the usual block elimination is an exact finite identity:
\[
 r^T\Gamma_B^{-1}r
 =r_1^TG_B^{-1}r_1+
   (r_3-K^TG_B^{-1}r_1)^TS^{-1}
                       (r_3-K^TG_B^{-1}r_1).
 \tag{RN19}
\]
For example, using \(\|G_B^{-1}\|\le\eta^{-1}\),
\[
 r^T\Gamma_B^{-1}r
 \le[\eta^{-1}+2c_3^{-1}\eta^{-2}\|K\|^2]\|r_1\|^2
                      +2c_3^{-1}\|r_3\|^2.
 \tag{RN20}
\]
This proves NK33 with a constant depending only on \(\eta,c_3\). Empty linear or cubic spaces can be omitted; the declared zero-dimensional convention is consistent.

Combine RN14 with RN20 to obtain tightness of
\(\|\Gamma_B^{-1}\|_{\rm op}\). The coefficient norm is explicitly the Euclidean norm in the normal-ordered linear/cubic coordinates. No deterministic uniform lower bound for the full raw Gram has been smuggled in through the change of basis.

For a fixed target \(X\) whose spin law is independent of the mask, the squared norm of its orthogonal projection on any mask's degree-three feature space is at most \(EX^2\). Hence its expected contribution on a bad-mask event is at most \(EX^2\) times that event's probability. For the usual normalized fixed target, an available uniform second-moment bound makes this useful uniformly in the mesh.

A trial score need not be nonnegative or bounded by \(EX^2\) on each bad mask. Its contribution requires its own uniform integrability or another explicit bound. NK states this distinction correctly. Tight inverse norms alone also do not justify multiplying by a poorly controlled random residual and passing expectations to a limit.

All arguments in this section are finite. At fixed mesh the observation window contains finitely many sites and hence finitely many possible masks, so free-box exhaustion can subsequently pass any separately needed finite Gram entries/inverses using the displayed lower bounds. The NK theorem does not require construction of an infinite-dimensional inverse, and it does not exchange such an inverse with a mesh limit.

## 10. Accepted input and remaining proof obligations

The accepted statements are:

1. A finite labelled Ising six-cumulant inequality \(-W^{\neg e}\le U_6\le2W^{\neg e}\), valid with repetitions and zero couplings.
2. Uniform six-variable volume \(L^2\) control for \(p<5/3\), with the same pointwise cycle majorant for every real mesh and free outer box.
3. Uniform four-variable volume \(L^2\) control for \(p<3/2\), with its strict endpoint and exact lattice normalization.
4. A conditional bounded normal-ordered continuum cubic covariance operator, using positive fully cross-paired domination for signed inputs and the six-cumulant Hilbert–Schmidt part.
5. For \(1<p<3/2\), a deterministic bound on the overlap cross-Gram operator, a uniform expected squared Hilbert–Schmidt bound on its off-overlap part, and therefore probabilistic tightness of the full cross operator.
6. With the independently checked TC and LP finite coercivity inputs, tightness of the full normal-ordered linear/cubic Gram inverse in its specified coefficient coordinates.

The assumption NK1-P remains an explicit additional upper bound. None of the arguments proves the required critical exponent range, a Riesz asymptotic, an actual nonzero fourth/sixth cumulant, or non-Gaussianity.

A pair of observed triples sharing a site has only one observation-probability factor for that site. Its contribution is not an independently volume-weighted six-label sum. The next complete-cubic projection argument must still handle all such coincidence patterns, the full normal-equation residuals for a dense continuum trial class, the needed moment/uniform-integrability limits and the prescribed outer-volume/mesh order. NK22 alone cannot dispose of those terms.

The present review therefore approves the source as a finite kernel and probabilistic inverse-stability interface. It does not approve a completed sparse cubic projection limit or convergence of the full nonlinear posterior.

## 11. Adoption record

The root read all 524 lines of the frozen NK author manuscript, all 405 lines of this review and the complete 410-line SE proof. The [adopted NK text](normal-ordered-kernel-notes.md) preserves NK1–NK33 and all proofs; only the opening status and closing proof-ownership/source-location paragraph were updated. This review's preceding text remains the exact frozen review. The table identifies the pre-adoption author bytes.

TC's mathematical proof has now been published unchanged at [a6e044821338edaaf3219505998759d73d82ac6e](https://github.com/TheorySwampland/ising-model/blob/a6e044821338edaaf3219505998759d73d82ac6e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/top-degree-coercivity.md). The same batch's independently reviewed [RG](critical-plane-raw-gram.md) separately extends raw Gram degeneration to the actual critical three-dimensional model. It reinforces the need to retain the coordinate distinction already present in NK; it does not change this review's source or proof scope.
