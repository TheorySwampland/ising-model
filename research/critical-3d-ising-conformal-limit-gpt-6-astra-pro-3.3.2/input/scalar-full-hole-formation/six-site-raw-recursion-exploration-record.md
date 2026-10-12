# Exact finite-spin exploration of the unproved six-site recursion

**Unit:** Ising 3.3.2. **Formation author:** `/root/inverse_loss_frontier`. **Date:** 2026-10-12 UTC. This record preserves a completed bounded exploration. It proves no universal raw-moment recursion, scalar full-Gaussian deletion estimate, or critical-lattice statement. The five-site theorem was already analytically proved and frozen before this program was written and run.

## 1. The exact mathematical quantity

Take a finite zero-field Ising ferromagnet on vertices \(0,\ldots,n-1\), with one distinguished absent unordered edge \(e=\{a,b\}\). Every present edge has finite positive coupling specified by
\[
 \tanh J_{ij}=p_{ij}/q_{ij},\qquad 0<p_{ij}<q_{ij}.
\]
For the physical six-set \(S=\{0,1,2,3,4,5\}\), the unproved general-graph inequality under exploration is
\[
 \partial_{J_e}G(S)
 \le\sum_{\{i,j\}\subset S}
        \partial_{J_e}G(\{i,j\})\,G(S\setminus\{i,j\}),
 \qquad J_e=0.
 \tag{FX1}
\]
This is the exact raw remaining four-point moment. Replacing it by a Wick sum would change the proposed inequality.

There is an elementary exact-integer representation for every reported residue. Discarding spin-independent factors, the Gibbs weight is
\[
 w(\sigma)=\prod_{\{i,j\}\in E}
                (q_{ij}+p_{ij}\sigma_i\sigma_j)>0,\qquad
 T_A=\sum_\sigma w(\sigma)\prod_{i\in A}\sigma_i,\quad Z=T_\varnothing.
 \tag{FX2}
\]
Indeed \(e^{J_{ij}\sigma_i\sigma_j}=\cosh J_{ij}\,(q_{ij}+p_{ij}\sigma_i\sigma_j)/q_{ij}\), and the discarded factors cancel from normalized moments. Thus \(G(A)=T_A/Z\), and at the absent edge,
\[
 \partial_{J_e}G(A)
 =\frac{T_{A\triangle e}Z-T_AT_e}{Z^2}.
 \tag{FX3}
\]
The left side minus the right side of FX1 consequently has exact numerator
\[
 \begin{split}
 N={}&(T_{S\triangle e}Z-T_ST_e)Z\\
 &-\sum_{\{i,j\}\subset S}
       (T_{\{i,j\}\triangle e}Z-T_{\{i,j\}}T_e)
                          T_{S\setminus\{i,j\}},
 \qquad \text{residue}=N/Z^3 .
 \end{split}
 \tag{FX4}
\]
All symmetric differences retain physical coincidences with the edge endpoints. A positive residue would be a candidate counterexample requiring independent exact verification. A nonpositive residue for finitely many assignments cannot prove the universal claim.

## 2. The fixed budget and saved result

The script fixes seed 332612 and exactly 120 cases, twenty assignments in each of six graph families. The six families are: the complete six-vertex graph with the distinguished edge absent; the six-vertex complete bipartite graph with the distinguished edge absent; the complete seven-vertex graph with one edge absent; a seven-cycle with specified chords and one edge absent; the cube with three specified chords and a distinguished absent edge; and the complete eight-vertex graph with one edge absent. All details are in the input records, so these names are not substitutes for the exact edge lists.

The source set is always the six physical sites above. Forty cases place both distinguished endpoints in that set, sixty place exactly one endpoint outside it, and twenty place both endpoints outside it. The first five assignments in each family use one common value per graph from
\[
 \{1/12,\,1/4,\,1/2,\,3/4,\,11/12\}.
\]
The remaining fifteen assignments per family use those same possible values selected by the fixed seed. This determines all 30 uniform and 90 nonuniform assignments before their signs are examined.

The saved run completed all **120** cases and reports **120 strictly negative residues, zero zero residues, and zero positive residues**. Its largest reported residue occurs at case 29:
\[
 -\frac{1429588324896282984700682132667135824}
 {7104831305389616864280416605742483781387830993259}.
\]
No counterexample record was produced. Neither the absence of a positive residue nor the magnitude of this fraction is adopted as proof evidence for FX1, FS3, FS13, or any infinite-volume result. The program was not expanded or rerun after this bounded result.

Every raw line includes the exact graph inputs, the partition integer, the covariance-derivative numerators, the remaining raw-moment numerators, the integer residue over \(Z^3\), and the reduced rational residue. The full 120-record output was machine-read to check its record count, summary, and byte identity. This is not a claim that every large integer in all 306,912 bytes received a separate human analytic proof audit. The complete 138-LF script and complete 15-LF summary were actually read by the author.

## 3. Preserved objects and temporal scope

All paths below are relative to `intake/inverse_loss_frontier/`; these objects remain unchanged.

| Preserved object | Exact identity |
|---|---|
| `five-site-scalar-deletion-laplace-bound-formation.md` | 15,096 bytes /255 LF; blob `6e5816e6d8ab9abccb745b7c61ecdaa82720d025`; SHA-256 `2c85f93247307b9f199051a8445c08911fd8676eb94a4ace31577bd63851ab87`. |
| `six-site-raw-recursion-exact-probe.py` | 5,737 bytes /138 LF; blob `9de13175d7cfdacfbc8124ec546a7f399e4f2966`; SHA-256 `aad8fad5315ca7c402753fecafd222e973985f71601690228bfd2feedd206a8e`. |
| `six-site-raw-recursion-exact-output.jsonl` | 306,912 bytes /120 LF; blob `180aa5c487380785ff044ebb007b88ec131c2288`; SHA-256 `07e88fc3de2c08d44932acdea1ec2a41f9d241de3f2a5dd265577aa5acfad9f9`. |
| `six-site-raw-recursion-exact-summary.json` | 489 bytes /15 LF; blob `d42619a538b3bc699e156e054a09611dcff11b31`; SHA-256 `131cdd8ce01983fd9198182f7494924b87de2e1de4a7d2f1d6117810d98d3e4a`. |

The actual sequence in this session was: derive the five-site normalized activity proof; save, completely read, freeze, and send its 255-LF formation body to root; subsequently write and execute this one bounded six-site program; preserve its full output and summary; then prepare the separate formal five-site successor with an analytic fixed-finite-source free-state passage and a complete primary GHS reading. No precise execution clock time is invented here. The ordering, rather than a file timestamp presented as an execution time, is the recorded historical claim.

The sentence in the frozen 255-LF body that no mathematical program had been executed was true of its then-completed formation stage. It is preserved historically and is not repeated as a statement about the later six-site exploration. Conversely, this later computation does not become part of that earlier proof. It concerns the first unproved source cardinality and was a bounded attempt to locate a counterexample before committing more effort to a general extension.

The finite five-site theorem and its free infinite-volume continuation have their own complete analytic arguments. The fixed source-support restriction is unchanged. The six-site raw recursion, its all-even version, and the scalar full-Gaussian hole estimate remain unpaid.
