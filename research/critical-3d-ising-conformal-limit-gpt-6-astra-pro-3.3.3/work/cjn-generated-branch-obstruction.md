# Reachable local restrictions do not repair CJN's termwise induction

Adopted in Ising 3.3.3, batch 45, after the [complete nonauthor review](review-cjn-generated-branch-obstruction.md). That review clarifies only a source equation number: the first unrestricted split is (50), and the later splits with restrictions are (55). The mathematical body and historical author text below remain unchanged. See [coordinating reconstruction](review-cjn-coefficient-chain.md) and [exact original archive](../input/cjn/frozen-manuscripts.json); the final theorem is not disproved.

Scratch checkpoint, 8 October 2026. This note leaves the frozen full CJN audit unchanged. It tests one concrete proposed repair of arXiv:2207.12247v2 Proposition 2(43): restrict to different-colour conditions generated at vertices other than the two distinguished endpoints, starting from an unrestricted current multigraph. The result is negative for that repair. There is no claimed counterexample to the final Ursell monotonicity theorem, or even to its unrestricted coefficient sign.

## 1. Definitions and exact finite graph

Use the partition convention in the primary §§3.1–3.2: four marked vertices A={0,1,2,3}, distinguished endpoints u=0 and v=4, three edge-colours, p nonempty even source blocks, and disconnection of u and v in colours p and p+1. The weight is (−1)^(p−1)(p−1)!; thus it is +1 for p=1 and −1 for p=2.

The current support has six distinct edges

\[
a=12,\quad b=34,\quad c=31,\quad d=10,\quad e=02,\quad f=23. \tag{CB1}
\]

Its source set is {1,2,3,4}=A symmetric-difference {0,4}. The underlying graph also contains the distinguished edge 04 with current zero. All couplings can consequently be genuine pair couplings on a simple finite graph, and every support edge has current multiplicity one.

Starting with no restrictions, successively choose the different-colour branches for

\[
\{a,c\},\quad\{a,d\},\quad\{a,e\},\quad\{a,f\}. \tag{CB2}
\]

The first two pairs meet at vertex 1, and the last two at vertex 2. Both vertices are distinct from u and v. Each pair is new when it is added. Thus every split is an allowed instance of the paper's formula (55), and this branch is actually reachable from the unrestricted object; there is no arbitrary externally imposed endpoint restriction.

## 2. Unique surviving partition: hand proof

At vertex 1 the three incident edges are a,c,d, and that marked vertex is a source in exactly one colour. The restrictions a different from c and a different from d imply c and d have a common colour Y, while a has a different colour X. Otherwise three colours would have odd degree at vertex 1. At vertex 2 the same argument gives e and f a common colour Z, distinct from X.

Suppose Y and Z differ. At marked vertex 3 the edges are c,f,b. Its unique-source condition forces b to have colour Y or Z; the remaining colour is the one carrying source 3. Since v=4 has only edge b, its colour is the distinguished source colour. If b has colour Y, the path 0--1--3--4 lies entirely in that colour, and if b has colour Z the path 0--2--3--4 does. Both contradict the required u-v disconnection. Therefore Y=Z.

The four edges c,d,e,f now form a monochromatic cycle in colour Y, while a has colour X different from Y. Edge b must lie in the distinguished source colour. If b shared colour Y, its union with the cycle would itself connect u to v; hence b has a different colour from Y too.

If p=1, all marks belong to the distinguished block. Edges a and b must both have colour 1. The cycle cannot have colour 2 either: together with b it connects u to v in colours 1 and 2. Thus the unique possibility is

\[
p=1,\qquad E_1=\{a,b\},\quad E_2=\varnothing,
\quad E_3=\{c,d,e,f\}. \tag{CB3}
\]

If p=2, a's colour is the nondistinguished source colour 1, because its source block is {1,2}. Edge b has distinguished colour 2, with marked block {0,3}. The cycle cannot have colour 1 by CB2, colour 2 because it would connect u to v with b, or colour 3 because the union of colours 2 and 3 would do so. No partition with p=2 exists.

CB3 satisfies all source boundaries and disconnection conditions and has weight +1. Consequently

\[
R(\mathcal G;\{a,c\},\{a,d\},\{a,e\},\{a,f\})=1,
\qquad(-1)^{k-1}R=-1. \tag{CB4}
\]

This is the desired exact counterexample to the proposed reachable-local-restrictions repair.

## 3. Prefixes and where termwise positivity breaks

Independent full enumeration of source-block partitions and all three-colour edge assignments gives the following exact values. These are finite integer sums, not floating-point spin estimates.

| Number of conditions retained from CB2 | Number of legal partitions | R |
|---:|---:|---:|
| 0 | 18 | −12 |
| 1 | 9 | −5 |
| 2 | 3 | −1 |
| 3 | 2 | 0 |
| 4 | 1 | +1 |

Thus the unrestricted graph has the correct sign. At the final split, the same-colour contribution has R=−1 and the different-colour contribution has R=+1; their sum is zero. A proof that insists that every intermediate different-colour term separately has the desired sign cannot follow this legal reduction path. A different selection rule might avoid this path, but that is an additional theorem to prove, not a consequence of the existing arbitrary-pair induction.

There is also no escape merely by finishing one vertex first. After imposing the first two conditions at vertex 1, split on c,d. The different-colour branch is empty by the parity argument above. The same-colour branch smooths c,d to an edge 03 and transfers the condition that a differ from that edge. Processing vertex 2 in the same manner smooths e,f to a second edge 03, also constrained to differ from a. This produces the same R=+1 restricted object after the four constraints, with the restrictions now inherited along trails. Thus keeping the history of a restriction is necessary if another weighted grouping is attempted; locality of its original creation alone does not give its sign.

## 4. Reproducibility and scope

The discovery script `search_generated_restrictions.py` uses a parity-constrained random graph search (seed 902188), but the displayed graph is fully explicit. A separate checker `check_reachable_certificate.py` uses the canonical source-block enumeration from the earlier audit, with fresh local output and no edits to frozen files. It reconstructs every prefix and verifies CB3 exactly. The search output itself is calibration only; Sections 1–2 give a proof.

This note does not assert that an ordered, grouped, or weighted version of the reduction cannot succeed. It rejects the specific rule “every different-colour branch generated at a nondistinguished vertex has the desired sign.” The natural surviving possibilities are to retain cancellations between branches, find a new nonnegative representation for the unrestricted coefficient, or prove the needed JD domain comparison directly. None is completed here.
