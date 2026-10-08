# Vacuum multihit deletion: scope, a restricted comparison, and exact calibration

Research date: 2026-10-08. Unit Ising 3.3.2. Author: branch_energy_audit. This new finite-graph investigation is distinct from CK, CO and VC, which this writer authored. The [complete non-author review](review-vacuum-multihit-deletion.md) and [source index](../input/batch44-source-index.json) record the exact proof, calibration and source scopes. Root directed the multihit question toward actual complete-component exploration; the reviewer supplied the K4 case-scope observation stated below. No general multihit monotonicity theorem is adopted, and the original critical problem remains open.

## 1. The actual finite law

Let H be a finite graph with nonnegative finite Ising couplings J_e and no field. Write Z_H for the sourceless integer-current partition function, with isolated vertices retained. Let P_H^{00} be two independent original sourceless currents, and let C_z be the complete positive-union component of z, retaining singleton components. For g>=0 and deterministic T subset V(H), define
\[
M_H(T)=\sum_z g_z1\{C_z\cap T\ne\varnothing\},\quad
p_H(z,T)=P_H^{00}(C_z\cap T\ne\varnothing),\quad
\mu_H(T)=E_H^{00}M_H(T).
\tag{HM1}
\]
All restrictions of g and T to a smaller graph are explicit. This is the occupied double-vacuum law, not a single-current odd component or a source-collision-conditioned law.

The general question is whether deleting arbitrary edges or vertices can increase p_H(z,T), or its nonnegative observer sum mu_H(T). Since g can be a single-site observer, a universal weighted assertion contains the single-observer question. No proof or counterexample to this full assertion has been obtained here.

## 2. An exact restricted monotonicity statement

For a nonempty C subset V(H), let c_H(C) be the total product-current weight of pairs on the induced graph H[C] whose positive union connects all vertices of C. Then
\[
p_H(x,T)^c:=1-p_H(x,T)
=\sum_{\substack{C\ni x\\C\cap T=\varnothing}}
 c_H(C)\frac{Z_{H\setminus C}^2}{Z_H^2}.
\tag{HM2}
\]
The superscript c here denotes the complementary probability, not a power. Formula HM2 follows by specifying the complete component C_x: every crossing edge has zero current, the interior weight is c_H(C), and both currents on the complement remain free and sourceless. It also includes C={x}.

Fix an edge e with at least one endpoint in T. Every summand in HM2 has e not internal to C. Its connected activity is therefore independent of J_e. When both endpoints of e survive in H\C, differentiation gives
\[
\partial_{J_e}\log\frac{Z_{H\setminus C}^2}{Z_H^2}
=2\bigl(G_{H\setminus C}(e)-G_H(e)\bigr)\le0.
\tag{HM3}
\]
If e crosses C or is absent from H\C, the first correlation in HM3 is replaced by zero and the same conclusion follows. The inequality is ordinary finite ferromagnetic GKS/domain monotonicity of the two-point function, not an association assertion about double-current supports. This proves
\[
p_H(x,T)\text{ is nondecreasing in every }J_e
\text{ for which }e\cap T\ne\varnothing.
\tag{HM4}
\]
Differentiation may first be done for positive couplings; continuity supplies zero couplings. If x belongs to T the probability is identically one.

The root-incident statement needs a different exposure. Let C_T be the union of all complete components meeting T. For C containing T define d_{H,T}(C) as the product-current weight on H[C] of pairs for which every positive-union component of C meets T; singleton components are included. Then
\[
1-p_H(x,T)
=\sum_{\substack{T\subset C\subset V(H)\\x\notin C}}
d_{H,T}(C)\frac{Z_{H\setminus C}^2}{Z_H^2}.
\]
Here subset signs allow equality. This is the decomposition by C_T, not by C_x: T is contained in C, every exposed component meets T, and the crossing currents are zero. For an edge incident to x, the internal activity d_{H,T}(C) is independent of its coupling because x is outside C. The ratio derivative is exactly HM3, again with zero for a deleted endpoint. Thus the hit probability is also nondecreasing in every edge coupling incident to x. One cannot obtain this conclusion by applying the original C_x-activity argument to an edge incident to x. If T is empty the hit probability is zero and the C_T decomposition has C empty; all statements remain valid.

Consequently, deleting any deterministic D subset T and restricting g,T cannot increase mu:
\[
\mu_{H\setminus D}(T\setminus D)\le\mu_H(T),\qquad D\subset T.
\tag{HM5}
\]
To see this without conflating observables, cut every edge incident to D. Each such edge is covered by HM4. The vertices in D are then isolated seeds and contribute exactly sum_{z in D}g_z. The other vertices have the law on H\D. Hence the stronger intermediate bound is
\[
\mu_H(T)\ge\sum_{z\in D}g_z+
              \mu_{H\setminus D}(T\setminus D).
\tag{HM6}
\]
This does not apply to deleting a typical complete seed component: such a component contains vertices not originally in T. Its internal edges can affect the connected activity of another root component that avoids T. HM3 cannot then be applied term by term. No claim of novelty is attached to this partition-ratio adaptation.

## 3. What complete-component exploration really gives without monotonicity

Fix any root z. Reveal its full component and set
\[
R_z=\mu_{H\setminus C_z}(T\setminus C_z),\quad
I_z=1\{C_z\cap T\ne\varnothing\},\quad
X_z=\sum_{w\in C_z}g_w.
\tag{HM7}
\]
The original free law on the complement gives the exact identity
\[
E R_z=\mu_H(T)-E[X_z I_z].
\tag{HM8}
\]
Thus the unweighted mean remaining cloud mass decreases. This is a spatial Markov and tower-property identity; it does not assert R_z<=mu_H(T) for every revealed component, nor a conditional bound after dividing by an avoidance probability.

For the sequential deterministic-seed exploration used in VC, let X_i be the mass of the next newly exposed component, m_i its conditional mean, and R_i the true expected remaining cloud mass after that step. A covered seed gives a zero step. Then
\[
E[R_i\mid{\cal F}_{i-1}]=R_{i-1}-m_i,\qquad
\sum_{j\le i}X_j+R_i=E[M_H(T)\mid{\cal F}_i].
\tag{HM9}
\]
The first process is a nonnegative supermartingale; the second is the Doob martingale of the final cloud mass. Neither statement supplies the pointwise domain comparison under investigation.

The exact second-moment split makes the missing weighting explicit:
\[
E M_H(T)^2
 =\sum_z g_z E[X_z I_z]+\sum_z g_z E[I_zR_z].
\tag{HM10}
\]
The first sum counts ordered observer pairs lying in the same component; the second counts pairs in different components. Write
\[
p_z=E I_z,\qquad q_z=E[X_zI_z],\qquad\mu=\mu_H(T).
\]
Using HM8 gives
\[
\sum_zg_z E[I_zR_z]
 =\mu^2-\sum_zg_zp_zq_z+\sum_zg_z\operatorname{Cov}(I_z,R_z).
\tag{HM11}
\]
Consequently the desired replacement of the different-component contribution by mu squared is equivalent to the actual-law averaged inequality
\[
\sum_zg_z\operatorname{Cov}(I_z,R_z)
 \le\sum_zg_zp_zq_z.
\tag{HM12}
\]
HM12 is not proved here. It is weaker than requiring R_z<=mu for every hit component, and precisely records why HM8 alone is insufficient.

For clarity, the deterministic quantities in CK are
\[
B_g^H(t)=\sum_zg_zG_H(t,z)^2,\quad S_T=\sum_{t\in T}B_g^H(t),\quad
\Lambda=\|\operatorname{diag}(\sqrt g)\,G_H\,
                     \operatorname{diag}(\sqrt g)\|_{\mathrm{op}}.
\]
The credited same-component bound follows by a union bound over t in T, the finite three-visit estimate P(t,z,w in one component)<=2G_tz G_tw G_zw, and the nonnegative covariance-kernel quadratic-form estimate for each t. Repeated labels are included.

In particular, the already proved CK same-component estimate (canonical actual blob e9be3d9d07824de95d8215ad5f3bcfaa3e8f75c6, an earlier manuscript of this unit that I authored) would combine with HM12 to give E M^2<=mu^2+2 Lambda S_T. The present note has not supplied HM12, so this improved bound remains conditional. The actual VC compensator identities and their still-open averaged second-moment budget remain unchanged.

## 4. Primary-source scope

Frederik Ravn Klausen, "On monotonicity and couplings of random currents and the loop-O(1)-model", ALEA 19 (2022), 151-161:
https://alea.math.cnrs.fr/articles/v19/19-07.pdf .
The fresh reading covered extracted lines 0-606, including Question 1.1, Table 1.1 and Question 5.1, but not all 770 extracted lines. The article lists general double-current set-connectivity monotonicity as open at its date. Its counterexamples concern other measures. Failure of Holley's sufficient criterion or the FKG lattice condition is not itself a counterexample to positive association. No claim about the complete 2026 literature is inferred.

Duminil-Copin, Lis and Qian, "Conformal invariance of double random currents II: tightness":
https://www.ihes.fr/~duminil/publi/2021XORII.pdf .
Fresh reading covered the complete statement and proof of Lemma 3.2 and Lemma 3.3, extracted lines 1090-1266; the PDF was not read in full. Lemma 3.2 supplies a separation-restricted coupling comparison. A sampled component's crossing currents being zero does not establish its required deterministic graph separation. This note uses the same elementary partition-ratio mechanism for HM4 and independently displays every step needed here.

The two sources' broad prose on association is not used to certify a general theorem or counterexample. Their precise displayed hypotheses and proofs govern this intake.

The actual repository title inventory was read at main d917c7f9ad1698575b28880421a13c1c9a5b2572, tree f5cc74b191765cff7a451254f9ab8cf0256b9959, 3,698 recursive entries, untruncated. Only candidate paths/blobs were inventoried in that step; it was not a new full audit of other units.

## 5. Exact small-graph calibration, not a proof

Eight rational coupling assignments on K4 were tested. For each, all six one-edge deletions, all four observers, and all seven nonempty target subsets avoiding that observer were compared: 1,344 comparisons in total. No comparison had full-minus-deleted hit probability below zero. The assignments include t=1/2,1/10,9/10 and five explicit inhomogeneous cases retained in the driver. No further parameter or graph search was performed after the coordinating investigator asked to stop enlarging this calibration. The complete reviewer noted that every tested case is already covered by a proved comparison: for a singleton T the hit probability is G(x,t)^2 and ordinary GKS applies; for |T|>=2 the complement of {x} union T has at most one vertex, so every nonloop edge touches x or T and Section 2 applies. Thus this calibration verifies the law/code and these covered cases; it does not test the unknown multiple-target comparison for an edge wholly outside {x} union T. That configuration requires at least five vertices.

Each edge with t=r/s has the exact five states
(closed,0),(open,0),(open,1),(open,2),(open,3)
with integer weights
s^2-r^2,r^2,rs,r^2,rs.
Only residue configurations with zero divergence modulo 4 are retained. After normalizing, these are the original double-vacuum positive-support probabilities, by the finite flow/counting identity underlying CK. A deleted edge has only the absent state of weight one. BigInt sums keep every answer exact. The enumeration uses neither current-count truncation nor Monte Carlo.

As an independent verification of the same 56 graph/coupling cases (8 full graphs and their 48 deletions), a separate high-temperature Ising even-subgraph sum confirmed all 56 exact normalizers. The two-source sums confirmed all 336 singleton pair-connection probabilities as G_xy squared. These checks added no search cases.

For example, at uniform t=1/2 the minimum full-minus-deleted value is 45/784: delete edge {0,1}, observe x=2, take T={0,1,3}; the probabilities are 13/16 and 37/49. This finite result is compatible with both a possible general theorem and an untested counterexample elsewhere.

Complete reproducible JavaScript and complete exact JSON outputs were frozen at the author stage under the identities below, then each was actually preserved unchanged as an immutable Git blob and fully read back. Each driver is a JavaScript function-body string: execute (new Function(driverText))() in a fresh JavaScript/V8 context with BigInt. Serialize its returned object using JSON.stringify(result,null,2) plus one trailing LF. The first driver itself has no trailing LF; it is preserved exactly. No filesystem, process, network or external numerical package is required. The [source index](../input/batch44-source-index.json) records the separate later path publication and readback; loose-object preservation alone does not certify a commit.

| Object | UTF-8 bytes / LF | SHA-256 | Actual preserved Git blob |
|---|---:|---|---|
| HM_driver_v1 | 2822 / 39 | 0f8294d3fd68bf4eb6fd7e1212fc88cc00d9b5f9dfc7ca9dc84e64501ebf754a | 0621099668c9696190eebab52e6f1c993d091ef1 |
| HM_output_v1 | 5626 / 369 | 252e18bd5bceeeee982bf41262a35088e05c268244781c52aaaf846c2e483818 | 0fb81af49b0febe3c3d1a1e036431cf0a6e1fc7d |
| HM_verification_driver | 4051 / 60 | 5313c36538c713f6c29dd807832b5d8ac8db754cd1f12d6ec6dcbb9f601da72e | d614196a72847254b245540e38487de52139d00c |
| HM_verification_output | 305 / 7 | e29306fdab5d17303a5b438022dd30113a634eacbce9b5352aac1659f5a8816a | eb67573efbc0cc00150a884f2b3d70bf94badd98 |

No universal multihit monotonicity, conditional critical quantile, positive Binder amplitude, native energy estimate or conformal-limit conclusion has been obtained.
