# The exact averaged loss on the negative-partition example

Research batch 33, **Ising 3.3.2**, 2026-10-08. This contribution is by branch_energy_audit, with a [complete non-author review](review-weighted-partition-average-calibration.md) by occupied_proof_review. The [source index](../input/batch33-source-index.json) binds the complete raw author text, reversible canonical edits, actual source-reading scopes, exact driver/output and separate review. This note preserves the frozen SM, SB and PO manuscripts. It computes the original double-vacuum average on exactly the ten-vertex graph from PO; it does not condition on the negative partition found there.

The fully weighted partition integrand in PO can be negative, while its actual mean on that graph is strictly positive. The mean is evaluated below by a connected-activity recursion and independently by complete parity/support enumeration. The same finite calculation verifies a positive weighted Gamma difference between the full graph and every proper induced subgraph for this one source and coupling choice. No general domain-monotonicity theorem or critical-cubic remainder estimate follows from this calibration.

## 1. Original law and the quantity being averaged

Let H be a finite free zero-field ferromagnetic graph with finite nonnegative pair couplings and no self-loop interactions. Fix nonnegative source coefficients f and retain them on every induced graph A. Define
\[
 V_A=\left\langle\left(\sum_{a\in A}f_a\sigma_a\right)^2\right\rangle_A,\qquad
 W_A=\sum_{a\in A}f_a,\qquad V_\varnothing=0.
\]
In two independent original sourceless integer currents on A, let C_z^A be the full positive-union component of the physical root z, including an isolated root. Put
\[
 \Gamma_z(A)=E_A^{00}(V_A-V_{A\setminus C_z^A})^2,\qquad
 \Psi_A=\sum_{z\in A}f_z\Gamma_z(A),\qquad \Psi_\varnothing=0,
\]
\[
 \mathfrak B_f(H)=
 \sum_{w\in H}f_w\{\Psi_H-E_H^{00}\Psi_{H\setminus C_w^H}\}.
 \tag{PA1}
\]
Psi is the weighted Gamma_f in PO4 and SM15's interface. In the second term, Psi on the remaining graph uses fresh double-vacuum currents in that actual induced graph. The source coefficients do not change. Neither law is conditioned on a four-source collision, a prescribed parity graph or the negative partition. The relation of B_f to the separately defined collision-conditioned second moment is the already proved SM/SB interface; this calculation concerns its original double-vacuum expectation.

## 2. Exact connected-activity recursion

Write t_e=tanh J_e and let Z_0(A) be the sourceless current partition function, with Z_0(empty)=1. Define the even-subgraph polynomial
\[
 \ell_A=\sum_{\substack{P\subseteq E(A)\\\partial P=\varnothing}}
                       \prod_{e\in P}t_e .
\]
Expanding each integer current count by its parity gives
\[
 Z_0(A)=\left(\prod_{e\in E(A)}\cosh J_e\right)\ell_A,\qquad
 {\cal Z}(A):=Z_0(A)^2
       =\ell_A^2\prod_{e\in E(A)}(1-t_e^2)^{-1}.
 \tag{PA2}
\]
All finite nonnegative couplings have 0 <= t_e < 1. Thus rational tangents make the squared partition function rational even though the J_e themselves need not be rational. There is no truncation of current counts in PA2.

For every nonempty S subset H, let c(S) be the unnormalized weight of two sourceless currents on the induced graph S whose positive union connects all vertices of S. It is nonnegative; a singleton has weight one. Fix any anchor a in S. Complete-component factorization gives
\[
 {\cal Z}(S)=
 \sum_{\substack{T\subseteq S\\a\in T}}
      c(T){\cal Z}(S\setminus T),
\qquad
 c(S)={\cal Z}(S)-
 \sum_{\substack{T\subsetneq S\\a\in T}}
      c(T){\cal Z}(S\setminus T).
 \tag{PA3}
\]
Indeed the component of a is a unique nonempty T. Every crossing current count is zero. The internal connected pair has weight c(T), and the independent exterior pair contributes Z_0(S minus T)^2. Summing all exact integer records proves the identity. This also proves that the recursively computed c(S) is the intrinsic connected activity, rather than a signed numerical surrogate. The chosen anchor only specifies an evaluation order.

For z in A and z in S subset A, the actual original rooted-component probability is therefore
\[
 p_A(S):=\frac{c(S){\cal Z}(A\setminus S)}{{\cal Z}(A)}
       =P_A^{00}(C_z^A=S).
 \tag{PA4}
\]
For a fixed S, this number is the same for each possible root z in S. It is also the probability that S occurs as one component of the full partition. The unanchored list of all p_A(S) does not generally sum to one. The precise normalizations are
\[
 \sum_{\substack{S\subseteq A\\z\in S}}p_A(S)=1,\qquad
 \sum_{\varnothing\ne S\subseteq A}m_Sp_A(S)=W_A,\qquad
 m_S=\sum_{z\in S}f_z.
 \tag{PA5}
\]
The second identity follows by summing the first with the original root weights f_z. No division by W_A is needed, including when A has no surviving source.

Equations PA4--PA5 give the exact finite formulas
\[
 \Gamma_z(A)=
 \sum_{\substack{S\subseteq A\\z\in S}}
       p_A(S)(V_A-V_{A\setminus S})^2,\qquad
 \Psi_A=
 \sum_{\varnothing\ne S\subseteq A}
       m_Sp_A(S)(V_A-V_{A\setminus S})^2,
 \tag{PA6}
\]
\[
 \boxed{\quad
 \mathfrak B_f(H)=W_H\Psi_H-
       \sum_{\varnothing\ne S\subseteq H}m_Sp_H(S)\Psi_{H\setminus S}.
 \quad}
 \tag{PA7}
\]
PA7 is PA1 with the rooted expectation expanded and roots in the same S grouped. It retains the sum_S m_S p_H(S)=W_H density. Replacing that density by a probability without its W_H factor would change the quantity.

The same formulas are valid on every finite induced domain. They require no positive association of current events, no fourth-Ursell monotonicity and no sign of a mixed variance-deletion difference.

## 3. The unchanged PO graph and exact result

Use the ordered vertices
(a,b,z,w,z1,z2,z3,w1,w2,w3), numbered 0 through 9.
The eleven edges are ab,az,zb,aw,wb,zz1,zz2,zz3,ww1,ww2,ww3, with
\[
 t_{ab}=\frac1{10},\qquad
 t_{az}=t_{zb}=t_{aw}=t_{wb}=\frac{99}{100},\qquad
 t_{zz_i}=t_{ww_i}=\frac1{10000}.
\]
The source is exactly
\[
 f_a=f_b=f_{z_i}=f_{w_i}=1,\qquad f_z=f_w=0,\qquad W_H=8.
 \tag{PA8}
\]
All couplings are strictly positive and finite. These are PO5--PO6 with no retuning. The graph contains triangles and is not a subgraph of the nearest-neighbor cubic lattice with these interactions; its couplings are also inhomogeneous.

The accompanying [exact driver](../checks/partition-average-exact-check.js) computes all 1,024 induced-domain variances and partition squares, evaluates PA3--PA7 using BigInt fractions, and obtains
\[
 \boxed{\quad
 \mathfrak B_f(H)=\frac{482591267640580253311407427813142518909416555310279462252710103}{6883428213934717514540511341256250000000000000000000000000000}>0.
 \quad}
 \tag{PA9}
\]
Its weighted squared loss is
\[
 \Psi_H=\frac{95372331280803734156649910868291152408046008791269}{2507601283753232671666200250000000000000000000000}.
 \tag{PA10}
\]
These are exact rational values, not signs inferred from decimal approximations.

For this same graph, source and couplings, the complete list of proper induced domains also gives
\[
 \min_{A\subsetneq H}(\Psi_H-\Psi_A)
 =\frac{6512212241404652454043004711075480520139649131178090730661999869}{6639071799363577601752151756917604117100500000000000000000000000}>0.
 \tag{PA11}
\]
There are exactly two minimizers, H minus {w} and H minus {z}. With the displayed vertex ordering and bit-mask convention they are 1015 and 1019. Both are retained; reporting only the first encountered argmin would omit the symmetry tie. PA11 is a finite, source-weighted comparison on these 1,023 proper domains. It does not claim a general inequality for Psi, or a separate pointwise comparison of every Gamma_z.

## 4. Independent checks of variances and the actual current average

The first variance computation integrates each retained leaf. A leaf whose parent remains contributes its conditional mean epsilon times that parent and independent conditional variance 1-epsilon^2. A retained leaf with deleted parent is an isolated spin of variance one. The remaining spin law is the unchanged induced four-vertex core. Its finitely many correlations and partition functions are summed exactly. Each retained parent-leaf edge multiplies the current partition square by (1-epsilon^2)^(-1).

The independent check then directly sums every spin configuration on every one of the 1,024 induced domains, without using that conditional leaf formula. There are 3^10=59,049 domain/configuration pairs. Its spin weight is the exact high-temperature product
\[
 \prod_{e=xy\in E(A)}(1+t_e\sigma_x\sigma_y).
\]
The product differs from the Gibbs weight only by a common positive factor. Dividing the weighted X_f^2 sum by the weight sum gives V_A; dividing the weight sum by 2^{|A|} gives ell_A and then PA2 gives Z_0(A)^2. Every variance and partition square agrees exactly with the leaf/core computation, including empty and disconnected domains.

The current-averaging cross-check does not use the recursion PA3. A single original sourceless current has even parity graph P with probability
\[
 \frac{\prod_{e\in P}t_e}{\ell_H},
 \qquad \partial P=\varnothing.
 \tag{PA12}
\]
Given two independently sampled parity graphs P,Q, every edge in their union is occupied. On each remaining edge both counts are even. The probability that both are zero is cosh(J_e)^(-2), and the different edges are independent conditional on the two parities. Hence the union-occupation probability on such an edge is
\[
 1-\operatorname{sech}^2J_e=t_e^2.
 \tag{PA13}
\]
This sums the full even-count distributions exactly. The conditioning is used only inside this finite exact expansion; the final average sums all parities and supports with their original weights.

The core has four even parity graphs; every leaf edge has even parity. The driver enumerates 4,352 ordered-parity-pair/support cases and merges them into 832 distinct full vertex partitions. These counts refer to different objects. All partition weights are positive, and their sum is exactly one.

For a partition Pi, define L_S=V_H-V_{H minus S} and
J_ST=V_H-V_{H minus S}-V_{H minus T}+V_{H minus (S union T)}.
The independently evaluated integrand is
\[
 I_f(\Pi)=\sum_{S\in\Pi}m_S^2L_S^2+
 \sum_{\substack{S,T\in\Pi\\S\ne T}}^{\rm ordered}
       m_Sm_TJ_{ST}L_{S\cup T}.
 \tag{PA14}
\]
To recall why this has expectation B_f, reveal the complete record of T=C_w first. The unrevealed currents on its complement are fresh double-vacuum currents there. For S different from T their new variance loss is L_S-J_ST. The difference defining B_f is therefore the expectation of the diagonal m_S^2L_S^2 and the ordered off-diagonal m_Sm_T[2L_SJ_ST-J_ST^2]. Interchanging S,T in that ordered sum gives PA14 because L_{S union T}=L_S+L_T-J_ST. This is the common-partition identity already proved in SM14--SM15 and restated in PO; the short derivation identifies precisely the law averaged here.

Summing PA14 over the 832 atoms gives exactly the fraction PA9. The same direct partition list also reproduces Psi_H from sum_S m_S L_S^2 and reproduces PO11's negative value at the partition with masks (3,116,904). Thus the independent current expansion checks both the averaged result and the original negative-record calibration.

There are exactly 17 partitions with I_f(Pi)<0. Their full original-law probability is
\[
 P_H^{00}(I_f(\Pi)<0)
 =\frac{13973011094603183543790962797}{4650992614588320100000000000000000000000000000000000000000000000000}>0.
 \tag{PA15}
\]
The [complete output](../checks/partition-average-exact-output.json) also records E[I_f^-] and E[I_f^+] as exact fractions and verifies E[I_f^+]-E[I_f^-]=B_f. Their positive mean does not remove the non-null negative event; conversely that negative event does not determine the mean.

In addition to the two averaging routes and the direct spin checks, the driver verifies 5,120 rooted normalizations in PA5, one for each pair (A,z in A), and 1,023 weighted-density identities, one for each nonempty A. The empty-domain identity is immediate. It finds 265 positive connected activities; the remaining nonempty subsets have zero activity. These are finite verification counts, not probabilistic samples.

## 5. Scope, sources and remaining question

PA2--PA7 are general finite connected-activity formulas. PA9--PA11 and PA15 are exact results for the single specified PO instance. They show concretely that its negative complete-partition integrand coexists with a strictly positive actual average. They neither prove B_f >= 0 for every finite graph nor provide a negative-average counterexample. In particular, no uniform susceptibility-normalized control of B_f^- on the homogeneous critical cubic lattice has been established. The SB critical criterion and the original non-Gaussian conformal-limit target remain open.

The positivity in PA11 is a checked weighted-domain comparison for one graph. It is not assumed while computing PA9, and it is not extrapolated to arbitrary couplings, sources or domains. Exploratory floating-point searches motivated checking the actual average but do not enter any asserted result above. No numerical sign tolerance, random sampling or current-count cutoff is used by the frozen exact driver.

The directly used sources and actual reading are:

- The complete PO raw author manuscript, Git blob 1de5689ae20d407d49a2f45d86d90949a40176bc, 10,308 bytes / 150 LF, SHA-256 b1ee2b9aab27fa4d5b5aa413bcfddca15625d8216548315b8482c9c7e6216609, was freshly read in full. The complete same-batch canonical candidate [weighted-partition-sign-obstruction.md](weighted-partition-sign-obstruction.md), blob eff303c02740e20581d41f709509928d14899302, 11,900 bytes / 150 LF, SHA-256 662305eac106b16e6b8c8a1b69b18cea4a388963deca16e620893d877f99db21, was also freshly read in full. At this preparation stage its publication receipt was not yet available.
- The SM canonical proof at published commit 511bb633b9fea4a6377ec56cbca23174b99c7188, work/collision-mass-signed-remainder.md, is blob c979d46cbec1fa60fd524d72a55d55d31984e2a8, 22,621 bytes / 349 LF, SHA-256 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07. Its complete text was freshly read during the immediately preceding SB work. Its common-partition interface is retained here and independently restated above. This is not an additional non-author review of SM.
- The published SM exact driver at the same commit, checks/collision-remainder-exact.js, blob 14c4eb489c99f4f248e95da52340fb412cf55507, 6,209 bytes / 93 LF, SHA-256 2212dbc7d4457275379903e52a60d8607aed517d365ff1919615ffa70be89fbb, was freshly fetched and read completely in this task. Only its rational class and arithmetic helpers are reused. Its seven-fixture output, blob db7a9d9698d2004bf41be7d2157827505b6ff8a4, was fetched for bounded calibration comparison; no fresh full review of that old output is claimed.
- The earlier SB finite clock input is not needed for PA2--PA15. The author contributed SB and earlier OL/WB work; this new contribution is not presented as an independent review of those results. A different agent is assigned the complete non-author review of PA.

The new recurrence implementation, all-domain spin check, direct full-graph parity/support average and the full exact output accompany this note. They were executed in pure JavaScript while the shell backend was offline. Root completely read and reconstructed the new note, read the full driver/output, and replayed that same frozen code; the separate non-author review records its own independent proof and execution scope. After freeze, the author received a limited three-object assignment to store exactly the immutable raw PA manuscript, driver and output, followed by a separate one-object assignment for the unchanged raw source ledger. Those storage assignments authorized no tree, commit, ref, Forum or other-unit mutation. The raw ledger's historical memory-only and pending-review wording remains preserved in the source index. Root alone assembles canonical files and publication. No frozen SM, SB or PO file, remote reference or Forum entry was changed while preparing this contribution. Historical novelty beyond the stated calculation is not asserted.
