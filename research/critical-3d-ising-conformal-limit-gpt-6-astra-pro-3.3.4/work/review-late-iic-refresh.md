# Independent review of the growing-source fixed-target IIC interface

Date: 2026-10-07, batch 8. Reviewer: reflection_gap, independently of the author of [late-iic-refresh.md](late-iic-refresh.md).

**Verdict: I4–I6 pass after one explicit scale-quantifier correction.** The corrected manuscript preserves the actual positive source mixture, adds exactly one independent vacuum current in the stated experiment, and controls a fixed finite list of global target memberships. It does not change the two unaugmented currents in the heat-response interface.

The reviewed final manuscript has 9,099 bytes, SHA256

    dd38b99f9e0245895019af592bf0c19233ef714b5ae80288861fc847b2c1e5b5

and Git blob

    0a79aa250a6881749deccdad656476231f60dbe4

These identify the text after the correction described in §5 below; they are not proof evidence.

## 1. Read depth and imported inputs

The entire root manuscript, §§1–4 and I1–I6, was read. The following two peer files were fetched through the GitHub plugin both by blob and by their complete paths at fixed commit db4d44703309c9d88a38273b44e4dd55c9b21060. The two retrievals agreed exactly for each file.

| Source | Blob | Review depth here |
| --- | --- | --- |
| [Fixed-target localization](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/iic-fixed-target-localization.md) | 10affdedc74ddf3e680fca4ba5daa7f7bd809f10 | Complete §§1–8 and IF1–IF17, including the local source-event switch and order of limits |
| [Peer independent review](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-iic-fixed-target-localization.md) | 2c39a508a32d96a183a3a12bdb2e6c288d1ed8ad | Complete review, including its optional-rate dependency and dimensional warnings |

The relevant source laws and bounds in [even-port-transfer.md](even-port-transfer.md), §§1–2, 4–6 and 8, were also read, together with its complete [non-author review](review-even-port-transfer.md). In particular, this review uses its displayed \(k=1\) integer-current TV theorem and its positive-plateau estimate as already established inputs. It does not claim a fresh reconstruction of the four older source-cardinality/regular-guard manuscripts or their historical current lemmas.

The peer's short-source localization theorem is a stated input to the new root deduction. Its specialization was checked directly: the event passed through switching is a finite total-current connection; the sufficient local witness belongs to the short sourced current; its escape tail is independent of the remote partner. Current/FK coupling, critical FK nonpercolation, the all-manner local current IIC theorem, and existence of remote regular annuli remain the peer's credited Panis inputs. This reviewer did not reopen the complete Panis paper or reprove those external theorems in this bounded review.

The optional reflected-current inequality underlying IF14 is likewise retained as an existing theorem. Its six-face cylinder passage and infrared deduction were read and checked, but the complete older finite reflected-current proof was not newly audited here. The finite checker was not rerun: none of the new mixture and endpoint arguments requires a numerical test.

## 2. Actual laws, near-mark mass, and moving roots

Write \(w_a=g(a/N)^2\), \(F_x=\sum_aw_aG(a,x)\), and

\[
\pi_x(a)=\frac{w_aG(a,x)}{F_x},\qquad
\mathcal B_{N,x}=\sum_a\pi_x(a)\mu_{ax}.
\tag{R1}
\]

Every \(G(a,x)\) is strictly positive for finite lattice vertices, by a fixed-path lower bound. At the sufficiently large scales under discussion the nonzero compact source therefore has \(F_x>0\), and \(\pi_x\) is an actual probability weight. Coincident labels are interpreted by parity: \(\mu_{xx}=\mu_\varnothing\), while the marked root \(x\) remains part of the connection event.

For roots in the fixed cutoff inside a positive plateau, some fixed \(r>0\) satisfies \(w_a\ge c>0\) for all \(|a-x|_\infty\le rN\), uniformly over those roots. Thus

\[
F_x\ge c\chi_{rN}\ge c_{g,\chi}\chi_N.
\tag{R2}
\]

The second comparison is the finite-cover susceptibility comparison recorded in even-port-transfer §5.1. The source is bounded, so the original near-mark mass satisfies

\[
q_D(x):=\sum_{|a-x|_\infty\le D}\pi_x(a)
\le C_{g,\chi}\frac{\chi_{\lceil D\rceil}}{\chi_N}.
\tag{R3}
\]

There is no conditioning-dependent \(F_x\) in (R2) or (R3). Translation invariance makes the peer tail for target \(x+z\), using a box centered at \(x\), exactly \(e_{0z}(R)\). Therefore moving \(x=x_N\) does not introduce a new tail or a hidden position-dependent constant.

## 3. Full finite-vector TV proof of I4

Fix \(Z\subset\mathbb Z^3\setminus\{0\}\), finite. Let \(B_Z\) be the global connection-indicator vector in one current drawn from \(\mathcal B_{N,x}\), plus one independent vacuum. Let \(B_{Z,R}\) be its within-\(\Lambda_R(x)\) version. The comparison vector is under the translated law \(\mu_{x\infty}\otimes\mu_\varnothing\), with the same definitions of global and local connections.

For a good mark \(a\notin\Lambda_D(x)\), every fixed target is distinct from \(a,x\), once \(D>R\) and \(\Lambda_R\) contains \(Z\). The peer IF3 gives

\[
Q^{ax,0}(B_Z\ne B_{Z,R})
\le\sum_{z\in Z}e_{0z}(R).
\tag{R4}
\]

The event on the left is evaluated by the natural coupling using the same currents for the two vectors. A coordinate can differ only when a global connection has no within-box alternative. The sharper coefficient in IF3 is at most one by GKS; this is what makes (R4) uniform in all good marks.

For the IIC comparison, IF4 gives

\[
Q^{x\infty,0}(B_Z^\infty\ne B_{Z,R}^\infty)
\le\sum_{z\in Z}G(0,z)e_{0z}(R).
\tag{R5}
\]

These are bounds for the joint finite vector, not merely convergence of its individual marginals.

For the local vectors, translate the current-TV theorem in even-port-transfer (1.1) to root \(x\), set \(k=1\), and use \(R\le D^d\). It bounds the full integer-count law of \(\mu_{ax}\) versus \(\mu_{x\infty}\) on \(E(\Lambda_R(x))\) by \(e_d(D)\), uniformly over the good marks. Taking the product with the same restricted independent vacuum law cannot increase TV. Neither can applying the measurable within-box membership map. Consequently

\[
\operatorname{TV}
 \bigl(\mathcal L_{Q^{ax,0}}(B_{Z,R}),
       \mathcal L_{Q^{x\infty,0}}(B_{Z,R}^\infty)\bigr)
\le e_d(D).
\tag{R6}
\]

Only the sourced current is compared with an IIC current. The vacuum is added equally on both sides; no theorem comparing two augmented currents is invoked.

Now split the original mixture law as

\[
P=q_D(x)P_{\rm bad}+(1-q_D(x))P_{\rm good}.
\tag{R7}
\]

For any comparison probability law \(T\),
\(\operatorname{TV}(P,T)\le q_D(x)+(1-q_D(x))\operatorname{TV}(P_{\rm good},T)\).
Convexity bounds the good-mixture TV by the uniform good-partner bound. If \(q_D(x)=1\), the desired bound is already trivial, so no conditional good law need be defined. Combining (R3)–(R6) proves exactly

\[
\operatorname{TV}(\mathcal L(B_Z),\mathcal L(B_Z^\infty))
\le e_d(D)+C_{g,\chi}\frac{\chi_{\lceil D\rceil}}{\chi_N}
 +\sum_{z\in Z}(1+G(0,z))e_{0z}(R).
\tag{R8}
\]

The bad mass occurs once, not once per target. Normalizing a good conditional mixture in the proof is only a convex-decomposition device. Its multiplier \(1-q_D(x)\) remains in (R7), and the resulting theorem concerns the original \(\pi_x\) and \(F_x\). This checks I4 without a source replacement.

## 4. Exact one-visit identity, including coincident marks

For \(x\ne y\) and \(a\notin\{x,y\}\), peer IF3 directly supplies

\[
Q^{ax,0}(x\leftrightarrow y)
=\frac{G(x,y)G(a,y)}{G(a,x)}.
\tag{R9}
\]

Two endpoint cases require explicit attention rather than omission from the positive mixture.

If \(a=y\), the sourced current is the fixed short \(xy\) current. Its component is finite almost surely by the peer's short-source argument; the finite-box parity and local escape bounds force an \(x\)-to-\(y\) connection in its infinite-volume law. Equivalently, its within-box connection probability is at least \(1-e_{xy}(R)\), which tends to one. The right side of (R9) is also one.

If \(a=x\), the law is a product of two vacuum currents. On any sufficiently large finite free box, switching on the local total-current event \(A_R^{xy}\) gives

\[
Q_L^{0,0}(A_R^{xy})
=G_L(x,y)^2\,Q_L^{xy,xy}(A_R^{xy}).
\tag{R10}
\]

The source partitions have ratio \((Z_L^{xy}/Z_L^0)^2\); there is no extra multiplicity. The first short current on the right is already a sufficient witness whenever it does not escape \(\Lambda_R\). Therefore

\[
G_L(x,y)^2(1-e_{L,xy}(R))
\le Q_L^{0,0}(A_R^{xy})\le G_L(x,y)^2.
\tag{R11}
\]

Pass the fixed cylinder to the actual state, then increase \(R\). This gives \(Q^{0,0}(x\leftrightarrow y)=G(x,y)^2\), exactly the value of (R9) when \(a=x\). This argument does not pass a global connection directly through local weak convergence.

Finally, \(x=y\) makes the marked connection event constant one for every current law, and the desired expression is \(G(x,x)F_x/F_x=1\).

Thus every mark has its correct contribution. Multiplication of (R9), with its verified endpoint extensions, by the original weight in (R1) cancels exactly one two-point factor:

\[
\begin{aligned}
(\mathcal B_{N,x}\otimes\mu_\varnothing)(x\leftrightarrow y)
&=\sum_a\frac{w_aG(a,x)}{F_x}
       \frac{G(x,y)G(a,y)}{G(a,x)}\\
&=G(x,y)\frac{\sum_aw_aG(a,y)}{F_x}
=G(x,y)\frac{F_y}{F_x}.
\end{aligned}
\tag{R12}
\]

The compact source makes this a finite sum at each scale. The identity itself does not require \(x\) to be a plateau root; that restriction is used for the uniform comparison I4.

For fixed \(z\ne0\), I4 makes the singleton connection probability tend uniformly to \(G(0,z)\). Since this is a fixed strictly positive constant, division in (R12) gives \(F_{N,x+z}/F_{N,x}\to1\) uniformly over the allowed moving roots. This consequence concerns fixed lattice displacements, not target separations of order \(N\).

## 5. Actual review correction and the optional rate I5

The original alternative scale sentence listed \(D\to\infty\), \(R\le D^d\), and \(\chi_D/\chi_N\to0\), but omitted \(R\to\infty\) when interpreted as joint choices. Those three conditions alone leave the fixed-radius tail term in I4 uncontrolled.

This was reported to the author before completing the review. The reviewed final text now explicitly requires

\[
D\to\infty,\qquad R\to\infty,\qquad
R\le D^d,\qquad \chi_D/\chi_N\to0.
\tag{R13}
\]

With these conditions all three terms in I4 vanish, since \(Z\) is fixed. The preceding ordered-limit argument was already correct: first fix \(R\), take \(D=N^b\), \(0<b<2/3\), and let \(N\to\infty\); then increase \(R\). The credited bounds \(\chi_D\le CD^2\) and \(\chi_N\ge cN^{4/3}\) give the endpoint loss \(O(N^{2b-4/3})\), without a critical pure-power assumption. Harmless integer rounding of auxiliary box radii changes only constants.

For I5, the optional peer estimate \(G(0,z)e_{0z}(R)\le C/R\) implies

\[
\sum_{z\in Z}(1+G(0,z))e_{0z}(R)
\le \frac C R
      \sum_{z\in Z}\frac{1+G(0,z)}{G(0,z)}
\le C_Z/R
\tag{R14}
\]

once \(R\) exceeds the fixed target-size threshold. All denominators are positive, but the constant is not uniform in a growing target set. For \(D=N^b\), \(R=\lfloor D^d\rfloor\), (R14) contributes \(O(N^{-bd})\); the local TV error contributes \(O((\log N)^{-1/2}+N^{-bc_d})\). Together with the preceding endpoint loss, these are exactly the four terms of I5.

## 6. Approval boundary

The completed review approves I4, its corrected ordered or joint limiting statements, optional I5 with its credited reflected-current input, and exact I6 including all coincident-mark cases.

The experiment throughout is one original sourced-current mixture plus one independent vacuum. Its global membership-vector theorem does not change the pair-current law in even-port-transfer (2.4), whose two independent members remain unaugmented. No comparison transfers this result to intersections of independently augmented components or to the required unaugmented heat witness.

The target list stays finite and fixed in lattice coordinates relative to the moving root. Neither a growing list nor target/root separation of physical order \(N\) is controlled here. The new result supplies no fixed-physical-time heat lower bound, no scale-uniform fourth-defect amplitude, and no assertion of a conformal scaling limit.

No other manuscript, navigation file, peer file, commit, or forum item was changed by this review.
