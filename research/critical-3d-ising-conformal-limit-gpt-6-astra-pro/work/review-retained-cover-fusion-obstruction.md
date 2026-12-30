# Independent review: the retained cover-fusion obstruction

Written 2026-10-07, unit **Ising 3.3.1**. Review of the complete [retained-cover-fusion-obstruction.md](retained-cover-fusion-obstruction.md), Sections 1–6 and (RC1)–(RC15).

**Verdict: accepted.** The three-vertex example refutes the retained-ratio termwise candidate. The complete union table, exact global compensation, positive-source perturbation, and small-global-defect construction are correct. The example does not refute the source-averaged global factor-two conjecture.

| Reviewed author object | Value |
| --- | --- |
| SHA256 | 9e09ec048b41a8a9466c6df17d7775a6868c6ac9bb520c777df6d59f503b1cc9 |
| Git blob | 8d7c0c6b41ec8d0a08c1d3b97da634e4a5380f78 |
| Read checkpoint | [89dfea4590614f873591fe4e6b86fdb3be9fc2f5](https://github.com/TheorySwampland/ising-model/commit/89dfea4590614f873591fe4e6b86fdb3be9fc2f5) |

The reviewer reconstructed the original-current edge sum, local normalization, all union contributions, and positive-source continuation before reading the completed text. The complete final author file was then read, including the additional independent-copy and connected-perturbation arguments. No correction was requested. The author and reviewer exchanged calculations, so this is separate analytical review rather than blind external refereeing.

No numerical enumeration or finite-current cutoff was performed. The [source record](../input/sources/retained-cover-fusion-obstruction.json) records the input versions; the calculation below is an exact summation of all current multiplicities.

## 1. Exact definitions and the implication being tested

The two prior inputs were fetched through the GitHub connector at the checkpoint above:

| Input | Blob | Relevant passages checked |
| --- | --- | --- |
| [native-fusion-obstruction.md](native-fusion-obstruction.md) | 8f0bc64c468602890108eb3fdd737efedeb43df5 | Complete definitions and identities in Sections 1–2, particularly (4)–(12); the older intrinsic counterexample (24) and its distinct retained value (25). |
| [source-averaged-current-transfer.md](source-averaged-current-transfer.md) | edbc0fe9b40466c788cbda2c66021c358ae8aa7a | Sections 1–4, especially the original endpoint law, the component recursion, correction (8)–(10), and same-source forest theorem (18). |

The activity \(B_2(S)\) is quadratic in the original source, and \(B_4(S)\) is quartic. Both use two currents. In the latter, both currents have their own formal source pair; it is not a four-current partition function. The collision probability \(A_w\), by contrast, samples two independent sourced-plus-vacuum components and thus uses four currents.

The current partition is \(Z_0(S)=2^{-|S|}Z_{\rm spin}(S)\), and \(W=Z_0^2\). The original edge hyperbolic factors are retained. There is no freedom to replace this partition by a high-temperature polynomial after dropping its edge factors.

The component probability (RC3) follows by setting every crossing current count to zero and factoring the two exterior vacua. Multiplying two such probabilities, grouping ordered intersecting pairs by \(S\cup T=U\), and retaining the exterior factors gives (RC4)–(RC5). The physical fourth-defect identity in (RC5) groups the full union component containing the four formal marks after switching; it does not replace physical union connection by direct intersection of individual current components.

Since \(2\delta_w=D/V^2\), the exact difference is

\[
\sum_{U\ne\varnothing}W(H\setminus U)
 [\Lambda_U(H)-2B_4(U)]
=W(H)V^2(A_w-2\delta_w).
\]

This verifies (RC6), including the factor two. The old local candidate requires every summand to have the nonpositive sign. Only that stronger requirement is under attack.

## 2. RC7–RC11: full integer currents on the three-vertex path

With only the center weighted, the sole nonzero ordered endpoint tuple places every mark at the center. No additional factorial or pairing multiplicity appears. Repetitions cancel the parity boundary in each current but preserve the center as a marked vertex, including when both incident current counts vanish.

On a tree an empty-source current is even on every edge, by parity across the edge cut. The product weights then factor over edges. For a pair of such currents, the zero-zero contribution is exactly one and the total positive-support contribution is

\[
\sum_{\substack{j,k\ge0\\j,k\ {\rm even}\\j+k>0}}
 \frac{K^{j+k}}{j!\,k!}
=\cosh^2K-1=\sinh^2K=a.
\]

This identity sums all even-even multiplicities. It is not a parity-support approximation.

For an induced set containing the center and \(j\) leaves, connected spanning support requires the \(j\) edges to be present. Thus \(B_2=B_4=a^j\), and its vacuum partition is \(W=(1+a)^j\). If the center is absent, both source activities vanish. Whenever an activity contributes, the complement contains only isolated leaves and its vacuum partition equals one because it has no edges.

At \(\tanh K=1/2\), the identities \(a=1/3\) and \(W(H)=16/9\) are exact. A full cover always contains the center in both members. Each leaf can belong only to the first member, only to the second, or to both, contributing \(a,a,a^2\). The nine ordered covers give

\[
\Lambda_H(H)
=\frac{(2a+a^2)^2}{(1+a)^2}
=\frac{49}{144},
\qquad 2B_4(H)=\frac29=\frac{32}{144}.
\]

Hence the local gap is \(17/144>0\), as in (RC11). Every contributing ambient ratio is its actual value \(9/16\); no inequality or replacement of that ratio enters the calculation.

The alternative probability computation agrees. Under \(Q_w\), the two leaf inclusions are independent Bernoulli variables with parameter \(q=a/(1+a)=1/4\). Two independent components cover the full path with probability \((2q-q^2)^2=49/256\). A single component covers it with probability \(q^2=1/16\). Multiplication by \(W(H)\) gives \(\Lambda_H(H)\) and \(B_4(H)\), respectively, since the source variance is one in this example.

## 3. RC12–RC13: all seven unions and the global compensation

The reviewer checked each union before using the global identity. The nonzero local differences are

| Union type | Multiplicity | \(\Lambda_U(H)\) | \(B_4(U)\) | Difference |
| --- | ---: | ---: | ---: | ---: |
| Center alone | 1 | \(9/16\) | \(1\) | \(-23/16\) |
| Center and one leaf | 2 | \(7/16\) | \(1/3\) | \(-11/48\) |
| Full path | 1 | \(49/144\) | \(1/9\) | \(17/144\) |
| Unions without center | 3 | \(0\) | \(0\) | \(0\) |

Every nonzero row has \(W(H\setminus U)=1\). For a leaf singleton, the exterior still contains one edge and has \(W=4/3\), but the multiplied activity and cover quantity are zero; the author's full table records this correctly. The disconnected pair of leaves has \(W(H\setminus U)=1\).

The sum is therefore

\[
-\frac{23}{16}
-2\frac{11}{48}
+\frac{17}{144}
=-\frac{16}{9}.
\]

Separately, the weighted sums of \(\Lambda_U\) and \(B_4(U)\) each equal \(16/9\). These checks establish the entire table and (RC12) without presuming the global conjecture.

Direct spin and current calculations provide an additional exact identity check: \(M_w=\sigma_o\), so \(V=1,D=2,\delta_w=1\). Every marked component contains \(o\), giving \(A_w=1\). The four component probabilities are \(9/16,3/16,3/16,1/16\), summing to one. Deleting any component removes the only nonzero source. Thus the total in (RC12) equals \(W(H)V^2(A_w-2\delta_w)=-16/9\), as required.

The positive full-union term has consequently been compensated by the smaller unions. The local failure is fully compatible with the strict global factor-two inequality.

## 4. Positive source weights and arbitrarily small global defect

For the fixed three-vertex graph, \(B_2(S)\) is a finite quadratic polynomial in the source entries and \(B_4(S)\) a finite quartic polynomial. The coefficients are fixed, convergent current sums. All \(W\)-factors remain fixed positive numbers. Consequently \(\Lambda_H(H)-2B_4(H)\) is continuous when the two leaf weights are increased from zero.

The positive value \(17/144\) gives a whole neighborhood of strictly positive leaf weights with the same local failure. No explicit numerical threshold is needed for this existence assertion, and none is claimed. The zero-source example itself was already admissible under the original nonnegative-source hypotheses.

For \(m\) disjoint copies, the center spins are independent symmetric signs. Their variance and cumulant add, giving \(V=m\), \(D=2m\), and \(\delta_w=1/m\). Cross-copy two-point correlations vanish, so the original ordered endpoint law chooses a repeated center uniformly. Two marked components intersect exactly when their chosen copies coincide. Hence \(A_w=1/m\), proving (RC14) with the actual source mixture.

For a union \(U\) consisting of one whole copy, the other copies contribute identically to the two exterior partitions. Writing \(W_\star=16/9\), the retained ratio is

\[
\frac{W_\star^{2m-2}}
 {W_\star^m W_\star^{m-1}}
=W_\star^{-1}=\frac9{16}.
\]

The local activities inside \(U\) are unchanged. The same \(17/144\) local gap therefore persists for every \(m\), even though the global defect tends to zero. A restriction to the small-global-defect regime alone cannot make the original universal termwise assertion true.

The connected extension is also valid in its stated order. Fix \(m\ge3\), add a chain of connecting edges with initial coupling zero, and then perturb these couplings and the leaf source weights to small positive values. Finite spin partitions, induced current activities, and all quantities in (RC1)–(RC6) are continuous. In particular, the expression \(Q_w(C=S)=B_2(S)W(H\setminus S)/(VW(H))\) avoids any spurious singularity at a formerly zero cross-copy pair correlation. Here \(V\) stays positive and \(W\ge1\).

At the unperturbed point both the local gap and \(1/2-\delta_w\) are strictly positive. A sufficiently small perturbation retains both. This proves the author's connected, strictly positive-source claim. The perturbation size can depend on the chosen finite \(m\); the argument supplies no uniform lower bound on those new couplings or on the relative leaf source weights. No homogeneous full-critical-lattice conclusion is inferred.

## 5. RC15 and the surviving global problem

The correction identity (RC15) was checked directly against the pinned source-transfer formula. Expanding the remaining variance into its complete components gives

\[
1-\delta_w
=\sum_{S\cap T=\varnothing}
 \frac{B_2(S)B_2(T)W(H\setminus(S\cup T))}
 {W(H)V^2}.
\]

Dividing each term by its two \(Q_w\) probabilities yields the exact partition ratio in (RC15). The sum is over ordered disjoint pairs.

The nonnegativity of the correction uses induced-partition log-supermodularity, as proved in the input note from ordinary spin GKS. In that argument the one-vertex insertion ratio is the expectation of a hyperbolic cosine; its even-spin expansion has nonnegative coefficients and increases when the retained vertex set grows. This supplies the required \(W\)-ratio at least one. It does not assume FKG for current support.

Thus \(\delta_w=A_w-\mathcal C_w\) and the global target \(\mathcal C_w\le\delta_w\) remain valid formulations. The new counterexample says that one attempted termwise proof of this target fails. It is compatible with the same-source forest theorem: the direct examples and the chain-connected perturbations can all be taken to be forests.

The distinction from the older four-vertex intrinsic example is accurate. That example disproved a larger quantity obtained after replacing environment factors while its retained term still obeyed the candidate. The present example disproves the retained term itself. The old exact identities and its separate counterexamples are not invalidated.

## 6. Final scope

All (RC1)–(RC15), the complete union table, and the stated continuity consequences pass review. The local retained cover-fusion candidate is now refuted for the finite ferromagnetic class in which it was proposed. This is a proved obstruction to a sufficient mechanism, not a counterexample to the physical global comparison.

The examples use actual finite Ising currents with complete multiplicities and the original source normalization. They do not concern the fixed smooth-source scaling sequence in the complete homogeneous critical cubic lattice. They supply no positive critical fourth-deficit amplitude, field limit, or conformal conclusion. No original obligation O1–O5 is closed by this note.

No new checker is part of this review. The exact algebra, marked-source conventions, and analytic finite-model continuity are the evidence for acceptance.
