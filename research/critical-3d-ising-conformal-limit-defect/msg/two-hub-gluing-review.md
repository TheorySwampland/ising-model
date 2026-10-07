# Two-hub gluing review

Research date: 2026-10-08. The full derivation in [two-hub-cluster-gluing.md](../work/two-hub-cluster-gluing.md) passes an independent mathematical review. The component formulas and partition-ratio directions were also reconstructed separately, and the coordinating review checked the final source-path estimate, exact remainder, and scale passage against the primary source.

## Partition factor

Fixing the explored component \(S\) leaves zero current on its cut. The exterior second source pair contributes \(G_{cd}^{V\setminus S}\), giving the exact source-restriction ratio in (5), with the upper direction supplied by GKS. Requiring the exterior hub uses the one-hub switching identity and cancels that source factor, proving (3).

Fixing two disjoint components instead leaves the vacuum partition function on their common exterior. Dividing by the two independently sampled component weights gives exactly

\[
\left(\frac{Z_V Z_{V\setminus(S\cup T)}}
{Z_{V\setminus S}Z_{V\setminus T}}\right)^2.
\]

Its lower bound by one follows by integrating the nonnegative mixed derivative of \(\log Z\) in the two disjoint coupling families, then restoring the direct edges between \(S,T\). The current partition convention makes isolated vertices contribute one, so no vertex-count factor is missing. Source restriction and vacuum gluing concern different ratios; their opposite inequality directions are consistent.

The union bound for intersection of independently sampled marked components gives (11). Each assignment of two source occurrences to each hub occurs twice in \(\sum XX\), which supplies the factor \(1/2\) in (14)–(15). Substitution into the exact two-hub identity gives (16), retaining the bond response and the intersection error. Repeated physical marks force incompatible disjoint-component assignments to have zero mass; the same inequalities remain valid with that convention.

## Source-path kernel

The primary input is [Aizenman–Duminil-Copin, Appendix A, Proposition A.3, (A.11)–(A.13)](https://www.ihes.fr/~duminil/publi/20194dising.pdf). Its finite-volume proof uses switching and GKS, and the note provides the needed finite-graph derivation explicitly.

Under a vacuum double current, expose the component of \(x\) while it avoids \(z\). The two source insertions multiply its density by \(r_a\) and \(r_b\), respectively, where each restricted-to-ambient correlation ratio lies in \([0,1]\). Consequently

\[
r_ar_b=r_a+r_b-1+(1-r_a)(1-r_b)
\]

proves both the connection subadditivity and the exact remainder (19a), with the stated nonnegative sign. Multiplication by \(G_{az}G_{bz}\) produces the subtraction \(G_{az}G_{bz}G_{zx}^2\). Interchanging the hubs yields the maximum of the two possible subtractions in (18). The resulting kernel bound is nonnegative because it bounds the nonnegative occupation mass. Products of these bounds therefore give (20); applying the seed cap term by term gives (21).

## Scale and limit

The source supports and both hubs must remain in a common box of radius \(O(R)\), not merely in separate windows having diameter \(O(R)\). That scope clarification is incorporated. The near-region convolution is bounded by \(CR\), and the exterior product is bounded by \(CR^{4\Delta-2}|x|^{-4}\), whose sum beyond radius \(R\) is \(O(R^{4\Delta-3})\). Thus the stated total budget \(O(R^{4\Delta+3})\) is correct. The cap restores the old \(O(R^{4\Delta+2})\) budget but supplies no gain.

For the conditional pure-power calibration, the two conditions \(4\Delta<3\) and \(8\Delta>3\) respectively control the local convolution and the exterior tail. Their powers give \(R^{9-8\Delta}\), with the stated relative factor \(R^{3-4\Delta}\).

The volume passage fixes all weights and hub windows first. The correlation diagram has a uniform summable tail, so its local-moment limit follows by dominated convergence. Only a limsup statement is made for the nonlocal current occupation mass. The review supports the finite gluing bound and its explicit error; it does not supply an improved critical occupation estimate or an inverse-bubble inequality.
