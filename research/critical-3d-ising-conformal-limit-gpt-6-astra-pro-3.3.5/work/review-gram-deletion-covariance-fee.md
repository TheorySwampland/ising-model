# Complete independent review of development 43

2026-10-09 UTC. Unit Ising 3.3.5. Reviewer: /root/gram_pair_review40. The reviewer did not participate in development 43's author-side derivation or partial coefficient check. Root is the author; complex_strip_author's communicated-formula check is author-side and is not a complete independent review.

**Verdict: PASS for this exact complete frozen main/source pair, including every unnumbered argument, under DC1 and the explicitly reused GM/HM/RP and CJN k=2 premises.** The retained deletion-covariance fee and its three stated bounds are proved. No substantive correction of a frozen author file is required. This supplies one complete development-43 nonauthor review vote. The earlier development-40 and development-41 reviews are reused as verified inputs and receive no new votes.

Development 43 is excluded from natural publication 33. This review assigns no later publication batch and publishes nothing. The original three-dimensional critical non-Gaussian conformal full scaling-limit goal remains **OPEN**.

## 1. Exact package and reading boundaries

The reviewer freshly read the entire development-43 main, LF 1--153; source, LF 1--224; and freeze, LF 1--40, without truncated output. The reading and handcheck cover DC1--DC7, the full unnumbered traced expansion, every definition and denominator, source attribution, and all exclusions.

| Frozen file | Bytes / LF | SHA256 | Git blob SHA1 |
| --- | ---: | --- | --- |
| batch43-gram-deletion-covariance-fee.md | 9801 / 153 | e11771d63b5d502a4e991028a33268e1ad06250091d52770a6f098c48e4891fb | bc23af8ab7624d2dcd305065830ca404554a6f73 |
| batch43-gram-deletion-covariance-fee.source.json | 13822 / 224 | ef4be28b940c0870b8ca0ddda396b4a0aa59c973723d72529155a2809544fc41 | cb14b6021cceebbd34faa436e1066f6e2834c019 |
| batch43-gram-deletion-covariance-fee.freeze.json | 1687 / 40 | 249af0b9b63c191a3df2cc19e674dcd6acabfb3ad6275264087cb1c761b94130 | fabdb2573eaca2ed4ef7e4ce7fcf1ae677388f6e |

Both author JSON files parse as metadata, all three files have zero CR bytes, and their identities agree with the supplied task and applicable freeze/source bindings.

All twelve entries of the author's direct-and-provenance-input list were remeasured and matched exactly. This is a twelve-object identity check, not twelve fresh full mathematical readings. The reviewer previously fully read and reviewed each GM40 and HM41 main/source/freeze package and fully read the resulting review/source files. Their unchanged bytes are reused here. The previous full 266-LF reading of [RP](root-pair-posterior-budget.md), including its personally fetched immutable raw equality at commit 601aac3804579cd5739063b1ae66197deb2ac26f, is also reused after the exact identity recheck. No new full predecessor reread or remote RP fetch is claimed.

The remaining input, batch33-root-primary-reading.json, was freshly read in full, LF 1--57. It is a root-authored provenance record, not a substitute for this reviewer's primary reading. Its CJN adoption matches the reviewer's own earlier official v2 reading; its later failed-search leads are expressly excluded. No development-42 body or later search lead was read or adopted for this proof.

The complete input identities, roles, prior reading evidence, and current fresh scopes are in the plain companion batch43-independent-review-source.json. No unknown natural-batch source link is created.

## 2. DC1--DC3: fixed model and reused premises

The original finite zero-field pair ferromagnet, full nonnegative \(X\), full \(V\), and rates \(qF\le w\) are unchanged. The source-active block is a matrix convention. Positive-coupling component factorization makes one-source cumulants and deletion-difference rows vanish on source-free components under every real-field tilt. Original root components cannot enter them. Zero-rate weighted rows vanish as well. Thus \(M_C=q(C)=\operatorname{tr}B_C\) and the other weighted matrix expressions equal their full original versions, even if unrelated source-free rates are large.

The old Schur argument with \(f_i=\sqrt{q_i}F_i>0\) proves \(Af\le f\) and \(\rho\le1\) on precisely that block. It does not bound an unreduced covariance operator including unrelated source-free coordinates.

The component law remains the complete source-plus-vacuum union with its original partition normalization and its retained repeated root. The root diagonal gives \(g_k(C,D)\ge q_k^2>0\), and \(\mathfrak a_{kkk}=2q_k^{3/2}F_k>0\) gives \(T_0,V>0\) whenever there is an active root. The original \(\Pi_0\) is normalized with the squared norm of a component mean. No invalid law or normalized ratio is formed in the no-active-root case.

The weighted \(B_C\) is symmetric and entrywise nonnegative. Consequently
\[
 \tau_C=\operatorname{tr}(B_C^2)
       =\sum_{i,j}(B_C)_{ij}^2=\|B_C\|_{\rm HS}^2.
\]
This identity uses symmetry, not positive-semidefinite deletion order. The same is true of all later matrix-power contractions.

DC3 correctly reuses the complete HM12 estimate
\[
 \|\Gamma\|_{\rm HS}\le(4+8\rho+16\rho^2)\|\mathfrak a\|_{\rm HS}.
\]
The fixed \(f_k,Q_k,q\) are not differentiated in the HM4/RP8 field identity. The sources \(qF\) and \(qG(qF)\) remain dominated by \(w\); no additional source fee is silently assumed.

The fourth deletion sign is exactly HM6's [CJN Theorem 1 at k=2](https://arxiv.org/html/2207.12247v2) premise. The reviewer personally checked that version's finite zero-field model, cumulant definition and repeated-pin theorem in development 41, and read the repeated-argument portion of Section 4. That completed reading is reused; no new official-paper fetch or whole combinatorial-proof reconstruction is claimed.

If every pin survives, coupling deletion gives the induced-complement comparison with the original weights fixed. If a pin is deleted, the zero-extended complement cumulant vanishes and the old full fourth sign supplies the result. Four copies of a deleted weighted spin give \(2q_i^2\) for the deletion difference. The Remark 1 independent-spin vanishing sentence is not used for this repeated-spin case. No higher-order, positive-field or broader-spin premise is added.

## 3. DC4: exact traced derivative and every coefficient

Use the previously verified HM7 notation \(H=R_C^2\), \(L=M-\|d_C\|^2\), \(B=B_C\), \(D=D_C\), and \(E=B^2\), with all derivatives at zero. Spin flip makes \(H,L\) even. The nonzero fourth-product terms have the three types \(H^{(4)}L\), \(HL^{(4)}\), and the six \(H''L''\) assignments.

The first type, summed over the repeated final label \(\ell\), is
\[
 M\sum_\ell[2D_{ij\ell\ell}
       +4B_{ij}B_{\ell\ell}+8B_{i\ell}B_{j\ell}]
 =2MD^{\rm tr}_{ij}+4M^2B_{ij}+8M(B^2)_{ij}.
\]
Here symmetry gives \(\sum_\ell B_{i\ell}B_{j\ell}=(B^2)_{ij}\), and the original mass identity gives \(\sum_\ell B_{\ell\ell}=M\).

The second type is
\[
 2\sum_{u,\ell}
 [B_{ui}D_{uj\ell\ell}+B_{uj}D_{ui\ell\ell}
       +2B_{u\ell}D_{uij\ell}]
 =2(BD^{\rm tr}+D^{\rm tr}B)_{ij}+4W^D_{ij}.
\]
Both matrix orderings are required. The argument does not assume that \(B\) commutes with \(D^{\rm tr}\).

The six mixed assignments, still before tracing, are
\[
 4[B_{ij}E_{\ell\ell}+B_{\ell\ell}E_{ij}
       +2B_{i\ell}E_{j\ell}+2B_{j\ell}E_{i\ell}].
\]
Their trace is \(4\tau B+4MB^2+16B^3\). The last two contractions each give \(8B^3\): \(E=B^2\) is symmetric and commutes with \(B\). This use of powers of one matrix does not impose a commutation relation on the deletion-fourth tensor.

Combining the three groups proves exactly
\[
 \partial_i\partial_j\Delta_z(HL)(0)
 =4[(M^2+\tau)B+3MB^2+4B^3]_{ij}
   +2MD^{\rm tr}_{ij}
   +2(BD^{\rm tr}+D^{\rm tr}B)_{ij}
   +4W^D_{ij}.
\]
The pure-\(B\) coefficients are therefore \(4\), \(12\), and \(16\), with both \(M^2B\) and \(\tau B\) carrying coefficient \(4\). There is no omitted product-rule term.

Every dropped entry is nonnegative: \(M\ge0\), \(B,D\ge0\) entrywise, and the displayed traces and contractions are sums of products of those entries. Likewise \(B^2,B^3\) are entrywise nonnegative even without a positive-semidefinite assertion about \(B\). Counting derivative occurrences proves the same identity with any collisions of \(i,j,\ell\); it introduces no distinct-pin restriction or extra factorial.

As an independent one-coordinate hand check, \(B=q\), \(M=q\), \(\tau=q^2\), and \(D=2q^2\) give a pure-matrix term \(36q^3\) and a \(D\) remainder \(20q^3\). Their total \(56q^3\) equals the fourth \(z\) derivative at zero of \(HL=q\,\operatorname{sech}^4(\sqrt q\,z)\). This is a direct analytic collision check, not a mathematical program or enumeration. The general proof is the labelled expansion above.

## 4. DC5: original Gram pairing and factor two

For active roots \(g>0\). Both \(K_2(C,D)\) and \(K_3(C,D)\) are nonnegative because their numerators are entrywise nonnegative inner products. The definition of \(U_C^{\rm ret}\) includes exactly the complete pure-matrix bracket in DC4. Differentiating the unchanged field identity and dropping only its nonnegative \(D\) remainder gives
\[
 \Gamma_k\ge4f_kE_{Q_k}U_C^{\rm ret}
            =2\mathfrak c_{{\rm ret},k}
\]
entrywise. Finite component sums justify the derivative exchange.

Multiplication of the proposed fee by the original \(\Pi_0\) density gives
\[
 \frac4{T_0}\sum_k f_k^2
 E_{Q_k\otimes Q_k}
 \left\langle
 (M_C^2+\tau_C)B_C+3M_CB_C^2+4B_C^3,\ B_D
 \right\rangle .
\]
The Gram denominator in \(K_2,K_3\) has canceled exactly; the scalar terms multiply the original \(g\). Independence before the Gram weighting turns this into the inner product of the two original component means. With
\(\mathfrak a_k=2f_kE_{Q_k}B_C\) and
\(\mathfrak c_{{\rm ret},k}=2f_kE_{Q_k}U_C^{\rm ret}\),
the coefficient \(4f_k^2\) is precisely accounted for, giving
\[
 E_{\Pi_0}[M_C^2+\tau_C+3M_CK_2(C,D)+4K_3(C,D)]
 =\frac{\langle\mathfrak a,\mathfrak c_{\rm ret}\rangle}{T_0}.
\]
Nonnegativity gives \(\|\mathfrak c_{\rm ret}\|\le\|\Gamma\|/2\), and Cauchy--Schwarz plus DC3 yields
\[
 \frac{\langle\mathfrak a,\mathfrak c_{\rm ret}\rangle}{T_0}
 \le\frac{\|\Gamma\|}{2\|\mathfrak a\|}
 \le2+4\rho+8\rho^2\le14.
\]
This verifies DC5, including the factor two. The contraction is over the full original root sum. It gives no rootwise conditional estimate and never replaces the square of a component mean by a mean square.

## 5. DC6--DC7: deletion fee and the joint bound

All four terms in DC5 are nonnegative. Dropping the other three gives
\(E_{\Pi_0}\tau_C\le2+4\rho+8\rho^2\).
Symmetry of the original \(\Pi_0\) under \(C,D\) exchange then proves
\[
 E_{\Pi_0}(\tau_C+\tau_D)
 \le4+8\rho+16\rho^2\le28.
\]
No exchangeability of a posterior component law is used.

For DC7, add both orientations of the full retained DC5 fee, not separate mass and deletion bounds. The resulting common budget controls \(M_C^2+M_D^2+\tau_C+\tau_D\), together with nonnegative extra contractions, by \(2(2+4\rho+8\rho^2)\). Adding twice the already proved HM5 cross-mass bound gives
\[
 E_{\Pi_0}[(M_C+M_D)^2+\tau_C+\tau_D]
 \le2(2+4\rho+8\rho^2)+2(\rho+1)^2
 =6+12\rho+18\rho^2\le36.
\]
Thus the deletion fee is paid within the same joint budget. The old mass-only HM14 bound is not counted as a new conclusion.

## 6. Attribution, remaining gap, and execution

The retained \(\tau_C\) includes every weighted off-diagonal deletion-covariance square and its diagonal. The proof controls its initial \(\Pi_0\) expectation with the original inverse-Gram normalization correctly canceled inside the initial pairing. It supplies neither a componentwise positive-time estimate nor an exponential or higher-order \(\tau\) moment.

The actual RP5/HM15 expression still has one shared output integral, the joint quotient \((p_C^0)^2(p_D^0)^2/p^3\), the original inverse Gram factor, and the signed posterior Hessian/score inner product. Initial expectation bounds on \(M,\tau\) do not bound this kernel, integrate an exponential envelope, or justify any infinite-volume, observation-set, or scaling-limit exchange. There is no new positive-strength theorem.

The original full \(X,V,q\) and actual spin/noise law are retained throughout. Development 42 and later unsuccessful literature-search leads are excluded inputs. The author-side partial coefficient check has zero complete independent votes; it did not read the final main/source pair. Prior GM/HM/RP results are used only in their stated, precisely bound scopes, with no priority assumption about other units.

The root primary-reading record's later unsuccessful official openings remain excluded reported history. Earlier review-side metadata/display issues remain in their unchanged predecessor source records; this review does not erase or recount them as new execution. This task encountered no failed read or truncated proof output before preparing these files.

The root AGENTS.md whole reading is reused after exact identity verification; AGENTS2.md was not read. Any Python execution is uv run python for text, JSON, bytes, LF/CR counts and hashes only. No mathematical program, simulation, enumeration, quadrature, symbolic/numerical checker, or old test is run. Only the two new batch43 independent-review files are written. No frozen author package, predecessor review, canonical file, other unit or remote is changed.

The companion source binds this final review. Both new files must be fully read back before the final identity handoff. This is not a concurrent-writer audit and makes no claim that an old backend stopped or unpublished work was recovered. The original non-Gaussian conformal full scaling-limit problem remains OPEN.
