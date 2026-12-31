# B12 external adoption: the fixed-matching initial thermal budget

Unit: Ising 3.3.6. Date: 2026-10-09 UTC. Reader and reconstruction: thermal contributor. This document adopts and independently reconstructs a proved external result of Ising 3.3.3. It is not a new theorem or a priority claim by this unit. B11 and all preceding mathematical files remain unchanged.

## 1. Exact read object and adoption decision

Both complete immutable peer files are preserved, with their original contents, URLs, Git blobs, UTF-8 byte counts and SHA256 hashes, in [the fixed intake archive](../input/batch12-thermal-peer-fixed-matching.json). The repository is TheorySwampland/ising-model, fixed ref b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9.

| Peer file in the Ising 3.3.3 work directory | Bytes | SHA256 |
|---|---:|---|
| fixed-matching-sixth-ursell-and-initial-fourth-budget.md | 24049 | 7b97e16a1bf3b76d537179850143491c6752a769ad8fb7785d3388e09b740d1e |
| review-fixed-matching-sixth-ursell-and-initial-fourth-budget.md | 21225 | 7b5d829d5f274d106eaec048a18c3bccb1dfb5933de0b2d8da296126c5ba8857 |

The full main, F1–F25, and the full separate nonauthor review, RG1–RG10, were read. The author is the peer's transport_review contributor; its reviewer is that peer's coordinator, with the development/exposure boundary stated in the review. The review accepts all F1–F25. Reading that review here does not add a new review vote.

**Local adoption decision for the charged-replica route F1–F22: PASS.** Its complete additional charge identity, averaging argument, source contraction and physical scope were independently checked below. The root coordinator also independently checked the essential charged identity and contraction. This is an external adoption audit, not two new theorem claims.

For every finite zero-field pair ferromagnet and fixed perfect matching \(M_0\) of six formal positions, the adopted estimate is

\[
0\le U_6(x_1,\ldots,x_6)
\le\frac94\sum_{M\cap M_0=\varnothing}
\prod_{ab\in M}G_{x_ax_b}.
\tag{TA1}
\]

There are eight matchings in this sum. Physical positions may coincide. Finite nonnegative couplings, missing edges, disconnected graphs and zero correlations are included. The proof does not assume fourth-Ursell monotonicity.

F23–F25 use an additional defect-unit clock comparison. This document does not adopt that clock premise merely from the peer's summary or review. The coordinator is auditing its exact source separately. The peer's stronger constant 2 and its report of the already published 3.3.1 P26 initial constants must remain distinguished from the independently reconstructed 9/4 route.

## 2. Local charge trace and normalization

Take three independent copies of the original finite zero-field spin model and set \(\zeta=e^{i\pi/3}\),

\[
t_x^\alpha=\sum_{r=0}^2\zeta^{\alpha r}\sigma_x^{(r)},
\qquad \alpha\in\{1,3,5\}.
\]

The orthogonality sum over these three odd charges gives

\[
\sum_{r=0}^2\sigma_x^{(r)}\sigma_y^{(r)}
=\frac13(t_x^1t_y^5+t_x^3t_y^3+t_x^5t_y^1).
\tag{TA2}
\]

This is the classical Sylvester representation already reconstructed in this unit's [SI intake](../msg/shlosman-ursell-sign-intake.md). The peer credits that mechanism explicitly.

The uniform local three-spin trace can be checked directly. Two local states give \(t^1=t^5=0,\ t^3=\pm3\). The other six give

\[
(t^1,t^3,t^5)=(2\zeta^k,(-1)^{k+1},2\zeta^{-k}),
\qquad 0\le k\le5.
\]

For nonnegative p,q,r with \(p+r>0\), the sixth-root sum is therefore

\[
E_0[(t^1)^p(t^3)^q(t^5)^r]
=(-1)^q\frac34\,2^{p+r}
1_{\{p-r+3q\equiv0\pmod6\}}.
\tag{TA3}
\]

When \(p=r=0\), the trace is zero for odd q and \((3+3^q)/4\) for even q. In particular the empty product is one. Every nonzero trace has sign \((-1)^q\).

For a three-element subset B of the six formal positions, insert charge 3 on B and charge 1 on its complement. In the expansion using (TA2), the source contributes three charge-3 factors and every interaction of type \(t^3t^3\) adds two more. A nonzero product of local traces consequently has negative sign. The coefficients from the nonnegative pair couplings are nonnegative. Finiteness and bounded local modes give absolute convergence. Division by the actual positive three-copy Gibbs partition function does not change the sign, so

\[
I_B=-\frac13E\left[
\prod_{a\in B}t_{x_a}^3\prod_{a\notin B}t_{x_a}^1
\right]\ge0.
\tag{TA4}
\]

The argument remains valid when formal positions collide, because their local exponents add without changing the total charge-3 parity. No correlation is divided out.

For completeness, the signed replica rotation
\((\sigma^0,\sigma^1,\sigma^2)\mapsto(-\sigma^2,\sigma^0,\sigma^1)\)
preserves the joint zero-field law and multiplies \(t^1\) by \(\zeta\). Every proper subproduct of fewer than six charge-1 factors has zero expectation. Cumulant multilinearity and replica independence then give \(E\prod_{a=1}^6t_{x_a}^1=3U_6\). The same local-trace expansion now has even charge-3 parity, proving the retained nonnegative sixth sign. This reconstruction uses no disputed general-order auxiliary inequality.

## 3. The full charge polynomial and transversal cancellation

Write \(Q=G_{123456}\), \(B_e=G_eG_{e^c}\), and \(C_M=\prod_{e\in M}G_e\), all on formal positions. The usual zero-field cumulant identity is

\[
U_6=Q-\sum_eB_e+2\sum_MC_M.
\]

The charge polynomial in (TA4) has only replica partitions of sizes 6, 4+2 and 2+2+2. The coefficients before multiplication by \(-1/3\) are:

* All positions in one replica: 3.
* A specified pair and its complement: 6 if both pair positions lie in B, and \(-3\) otherwise.
* Three specified pairs: 6 if every pair crosses \(B|B^c\), and \(-3\) otherwise.

For the pair calculation, the pair charge is 6, 4 or 2. The coefficient is \(\left|\sum_{r=0}^2\zeta^{r\alpha_e}\right|^2-3\), giving the stated values. For three pairs, the crossing case has three charges 4. The other case has charges 6,2,4 and its six assignments sum to \(-3\). Thus, with \(\mathcal C(B)\) the crossing matchings,

\[
I_B=-Q+\sum_eB_e-3\sum_{e\subset B}B_e
+\sum_MC_M-3\sum_{M\in\mathcal C(B)}C_M.
\tag{TA5}
\]

Relative to \(M_0\), split the fifteen perfect matchings into the reference matching itself, six others sharing exactly one reference edge, and eight sharing none. Denote their weight sums by \(C_0,C_b,D\).

Average (TA5) over the eight choices of B containing exactly one endpoint of each reference edge. A reference edge is never contained in B, while another edge is contained with probability \(1/4\). The crossing probabilities of the three matching classes are \(1,1/2,1/4\): the unions with \(M_0\) have three, two or one alternating cycles, each with two allowable colorings. Common edges are doubled two-cycles and are included in that count. Therefore

\[
0\le\overline I
=-Q+\sum_{e\in M_0}B_e
+\frac14\sum_{e\notin M_0}B_e
-2C_0-\frac12C_b+\frac14D.
\tag{TA6}
\]

For each nonreference e, the untouched reference pair and the pair of remaining positions in the other two reference blocks form a unique matching in the six-element class. GKS gives \(B_e\) at least that matching weight. Each such matching has two nonreference edges, so

\[
\sum_{e\notin M_0}B_e\ge2C_b.
\]

Combining the last inequality, (TA6) and the cumulant identity leaves

\[
U_6\le
-\frac34\sum_{e\notin M_0}B_e
+\frac32C_b+\frac94D
\le\frac94D.
\]

This proves the adopted estimate (TA1) with every multiplicity retained. It is a closed physical-model inequality, not a conjectured inequality for each fixed total-current coefficient.

## 4. Original source contraction and trace-free budget

Retain this unit's original source \(X=\sum_xw_x\sigma_x\), with nonnegative nonzero weights, \(C=EX^2\), \(F_i=EX\sigma_i\), \(s_i=F_i^2/C\). The finite observation matrix is \(M=D_u(G\circ G)D_u\), with nonnegative u and \(0\preceq M\preceq I\); \(A=\sum_i u_i^2s_i^2\).

For observations \((i,j,k,l)\), choose the reference matching \(\{ab,ij,kl\}\) before smearing the two source positions a,b. Each avoiding matching joins the three reference blocks in a triangle. There are four choices of observation endpoints and two assignments of the source labels. Hence

\[
0\le U_6(X,X,\sigma_i,\sigma_j,\sigma_k,\sigma_l)
\le\frac92
\sum_{\substack{p\in\{i,j\}\\q\in\{k,l\}}}
F_pF_qG_{p'q'}.
\tag{TA7}
\]

Crucially this contraction has two source responses F and no surviving source-source factor C.

The accepted [thermal decomposition](source-cumulant-thermal-decomposition.md) gives

\[
D_XU_4(J)
=U_6(X,X,\sigma_J)
+2\sum_{a\in J}F_aU_4(X,\sigma_{J\setminus a}),
\qquad
R_J=\frac{u_JG_J}{C}D_XU_4(J).
\]

The second term is nonpositive. Apply the Wick bound to the nonnegative \(G_J\), and apply (TA7) separately for each of its three pairings. Their four endpoint choices give twelve unoriented paths through the four formal observations. With the existing 24-orientation chain sum

\[
S_J=\sum_{\pi\in\mathfrak S_4}
u_J\sqrt{s_{J_{\pi(1)}}s_{J_{\pi(4)}}}
G_{J_{\pi(1)}J_{\pi(2)}}
G_{J_{\pi(2)}J_{\pi(3)}}
G_{J_{\pi(3)}J_{\pi(4)}},
\]

the result is \(R_+\le(9/4)S\). For one oriented chain, setting \(x_i=u_is_i\) gives its squared Hilbert–Schmidt norm exactly as \(x^TM^3x\le A\). Consequently \(\|S\|_{\rm HS}\le24\sqrt A\), including repeated observation indices.

Together with the accepted \(L=P+R\), \(0\le P\le S\), and \(-R\le2S\), this pays

\[
\boxed{
\|R_+\|_{\rm HS}^2\le2916A,\qquad
|L|\le\frac{13}{4}S,\qquad
\|L\|_{\rm HS}^2\le6084A.}
\tag{TA8}
\]

When R is negative, \(|P+R|\le2S\); when R is nonnegative, \(P+R\le13S/4\). The accepted [CH initial derivative formula](connected-observation-hierarchy.md) therefore gives \(V_m''''(0)\le6084A+192A=6276A\).

These are exactly the credited peer F19–F22 consequences. They settle the previously unpaid trace-free initial positive-response budget. The bound is for the actual R, not for the failed source-first or all-root auxiliary tensors. The [B11 six-root obstruction](batch11-thermal-rooted-upper-attempt.md) remains valid: its different upper loses cancellation even where the true R vanishes. It cannot contradict the new charged inequality. No old obstruction needs to be rerun.

## 5. Actual critical and complete-source scope

Fix finite source support, a finite observation set and strengths admissible for the limiting critical covariance. In the enclosing free boxes, \(0\le G_\Lambda\le G\) entrywise. Thus \(M_\Lambda\) is entrywise at most M, and

\[
v^TM_\Lambda v\le |v|^TM|v|\le\|v\|^2.
\]

Each \(M_\Lambda\) is itself a covariance matrix, giving its nonnegative lower bound. This proves admissibility without a Loewner assertion about \(M-M_\Lambda\). All fixed moment polynomials, source contractions and their positive variance denominators then pass to the prescribed critical free state.

Next, at that state, restore any fixed nonnegative summable source by support truncation. The spin sums converge uniformly with error bounded by the omitted weight sum. Retaining one positive weight bounds C away from zero. The source moments, the finitely many F values and all displayed initial tensors converge. The final strengths stay fixed because M is source independent.

The complete Gaussian source is therefore included at every fixed real R, before R or the finite observation window varies. There is no asserted uniform source-tail rate, infinite-window experiment or differentiation of an infinite changed Hamiltonian. The original bounded source makes the finite-window initial Gaussian derivatives legitimate.

## 6. Attribution and next boundary

The allocation source, TD decomposition and chain norm are inherited from this unit's already reviewed work; CH supplies the derivative conversion. Sylvester supplies the replica sign mechanism, represented in the SI intake. The additional three-three charge polynomial, its eight-transversal use and this particular 9/4 application belong to the independently reviewed Ising 3.3.3 manuscript. The peer also credits prior stronger initial constants to Ising 3.3.1 through the defect-unit clock theorem. Those attribution statements are retained rather than treating a frozen older unit summary as the current frontier.

The clock source named by the peer is the defect unit's work/signed-energy-product.md at ref ddff1bddfbc1babea7fd687e0bc785e5f88a8f9a, especially equations (2)–(16). It has not been reread by this thermal contributor in the present intake. Its audit is a separate coordinator task; neither that audit nor its stronger consequences are smuggled into (TA1)–(TA8).

At positive Gaussian observation time, the actual normalized allocation posterior is not the original zero-field pair-ferromagnetic allocation law. A few bounded initial derivatives do not supply an interval, an absolute fourth-derivative bound or a uniform Taylor remainder. The next thermal task is that actual positive-time passage, rather than more initial forest or bridge cases. No positive critical fourth amplitude, pure-power normalization, full-mesh field limit or conformal covariance follows from the adopted initial budget alone.

No mathematical program or numerical scan was run. The only program operations were immutable-file retrieval, JSON preservation and content hashing.
