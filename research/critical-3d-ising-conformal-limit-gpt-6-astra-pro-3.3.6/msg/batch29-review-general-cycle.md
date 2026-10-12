# Complete independent review of the general-cycle coefficient reduction

Reviewer: **/root/conformal_os_bridge**, Ising 3.3.6. Date: **2026-10-12 UTC**. Authors/development: **/root/peer_survey_recent and /root**. This review concerns the exact first frozen GC1–GC32 manuscript, every proof and unnumbered assertion, the source and formation records, and the declared finite-model boundaries.

## RGC1. Verdict, exact object and independence

**PASS within the stated scope. Mandatory corrections: 0. Blocking objections: 0. Unresolved review objections: 0. Reviewer proof repairs: 0.** The manuscript proves the root-difference coefficient family GC-R, the exact tight sixteen-endpoint equivalence GC-E, the quantitative finite realization GC23, and the all-upper endpoint sign GC-U. It does not prove the unrestricted cycle coefficient property or an arbitrary-exterior comparison for general cycles. The remaining fifteen endpoint signs jointly and the original non-Gaussian conformal scaling-limit target remain **OPEN**.

The exact author objects independently checked and then read completely are:

| File in general-cycle-coefficient-investigation/ | LF / bytes | SHA256 |
|---|---:|---|
| general-cycle-coefficient-reduction.md | 504 / 29869 | dfa5eb57dec7aeec49fe36c55574faa1cb4eb5d10e4806e281af46421a71d0fa |
| source-ledger.md | 68 / 15262 | 7e8d307d0250893a190ffa6217a8e5b358b0788fba8258887feddbbdf3a61ae9 |
| source-manifest.json | 332 / 15741 | 09dc23e02c492fd555de79abe6e9c3f2554c43bc33ac2418a8ed201a06fbdf02 |
| author-freeze.json | 227 / 9215 | b2e9fdb268ef5c6d7531350b3b87aecb2130fd5e25e0c7619ba7bde1dfda4332 |

The main's Git blob is **b96831fec114fca8f87fddf6f0f1248185eccf6a**. The main was read in untruncated inclusive ranges 1–170, 171–340 and 341–504. All three metadata files were also read in full without truncation. All four have zero CR bytes. No author object was edited.

I had no GC development role, received no candidate formula before its first freeze, and supplied no author-proof repair. Root and recent are development authors, including root's tighter grouping/realization direction and all-upper proof. My earlier SQ independent review and PN/OS22/PV and other authorship are separate roles. The previous SQ vote is not a second GC vote. PN's author reception was completed before this GC review began.

## RGC2. Exact source coverage and classical input

All thirteen retained source objects were checked against the manifest. All twelve declared local original/copy pairs are byte-identical; the remaining file is an expressly identified received development message. Their total is **1858 LF / 139872 bytes**. Computed Git blobs for these local artifacts are content identities, not newly performed remote canonical lookups.

| Source ID | Actual personal reading in this review | Role retained |
|---|---|---|
| S1: root RC checkpoint, 140 LF | Fresh complete read | Root development; RC1–7's operative identities independently rederived in GC; RC8–12 read as context only |
| S2: first GC checkpoint, 227 LF | Fresh complete read | Earlier author derivation, not retroactively independently reviewed |
| S3: SQ main, 313 LF | My own prior complete same-version SQ review reading, reused after exact identity check | Accepted uniform-square context; not a proof of the new GC statements |
| S4: SQ source ledger, 40 LF | Fresh complete read | Original source depth and role boundaries |
| S5: original SQ review, 254 LF | My own prior complete write/readback, reused after exact identity and transformation check | Original review with both historical CR bytes retained |
| S6: SQ publication review, 254 LF | My own prior complete write/readback, reused after exact identity check | Same mathematical SQ review, separately accepted typography identity |
| S7: original SQ receipt, 323 LF | My own prior complete write/readback, reused after exact identity check | Original bindings and scope, not a new GC vote |
| S8–S9: SQ typography records, 15 and 82 LF | My own prior complete write/readback, reused after exact identity checks | Only the two-CR publication transformation |
| S10: SQ author acceptance, 19 LF | Fresh complete read | Original author reception and preserved two-version identities |
| S11: earlier primary-reading ledger, 73 LF | Fresh complete read | Recent's source-reading history; it is not inherited as my primary reading |
| S12: root endpoint task, 8 LF | Fresh complete read | Literal development intake with declared header, not a paper or review |
| S13: root all-upper derivation, 110 LF | Fresh complete read | Author UE1–UE6 proof; independently reconstructed here |

Thus seven source bodies, **617 LF / 52646 bytes**, were freshly read completely; six, **1241 LF / 87226 bytes**, use this reviewer's own exact-version complete prior readings. The full thirteen-source inventory is covered without attributing another actor's reading to myself. These counts include both retained typography identities of the same SQ mathematical review, not two independent votes.

I freshly opened [Lebowitz, GHS and other Inequalities, CMP 35 (1974), 87–92](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf), renderer **turn131view0**, and read all LF0–201. The prose specifies finite ferromagnetic pair interactions and the GKS nonnegative-field scope, which includes zero field. Formula (1.5) and other indices are damaged or absent in the renderer. The page-zero screenshot attempt **turn132view0** returned only a text marker, no image payload; no visual or PDF-byte audit is claimed.

To check the missing displayed classical statement directly, I additionally read [Duminil-Copin's 2017 PIMS notes](https://www.ihes.fr/~duminil/publi/2017_PIMS.pdf), the complete operative LF3433–3830: finite high-temperature expansion, first Griffiths inequality, switching lemma, second Griffiths inequality and the full switching proof. References are **turn135view0/turn136view0**. The initial LF0–390 opening and scattered find excerpts were navigation/context; no whole-notes reading is claimed. The notes write a common coupling and then explicitly pose the general-coupling extension. For that domain check I retained the edgewise weights \(\prod_e J_e^{n_e}/n_e!\): the splitting identity is \(\prod_e J_e^{m_e}/m_e!\) times \(\prod_e{m_e\choose n_e}\), so its parity-counting argument is unchanged. Positive finite strengths give both classical inequalities on a finite graph; zero strengths follow by finite continuity. This checks the manuscript's declared old GKS input, not a missing GC author-proof step or a new theorem.

Only this classical finite original GKS is needed for GC30–32. The source's stronger duplicate/set-association conclusions, infinite conditional states, blue marginal FKG, source-current laws and positive-field limits are not GC premises. Specifically cited frozen RC/UE source copies were read as assigned GC inputs; no other unassigned live candidate was read.

## RGC3. Original law, native coupling and bond characters — GC1–4

For finite original strengths, \(u_e=\tanh J_e\in[0,1)\), and native doubling gives exactly \(t_e=2u_e/(1+u_e^2)\). The native parameter cannot be chosen independently. All original cycle products and denominators are built from those same parameters.

Conditioning the two independent original replicas on \(\eta=\sigma\sigma'\) gives the pair weight
\[
 \exp\!\left\{\sum_{e=xy}J_e\sigma_x\sigma_y(1+\eta_x\eta_y)\right\}.
\]
The cross-sector edges contribute zero energy and equal-sector edges retain doubled original strengths. The two sectors therefore have independent finite free zero-field laws. An opposite-sector pair has zero expectation by an independent sector flip, proving the displayed projection \(E(\sigma_i\sigma_j\mid\eta)=K_{ij}\). This is a direct finite law, with no uniqueness or infinite-volume premise at doubled coupling.

The spin-to-bond map is two-to-one onto \(\{\tau_E=1\}\). The Ising bond energy gives independent biased edge signs before conditioning; the remaining global spin is fair and independent. Each replica retains its own cycle parity constraint. On a connected cycle, every even vertex set is the boundary of exactly two edge subsets, differing by the entire cycle. The character equality \(\sigma_A=\tau_T\) follows by counting incident powers of each spin. Complements do not change the character after the parity constraint.

The original correlation is \(g=(p+q)/(1+pq)\). Repeating the same bond calculation at doubled strengths gives \(\gamma=(a+b)/(1+ab)\). The original and native denominators are distinct and both retained. GC4's complementary products obey \(x_F\bar x_F=y_F\bar y_F=u_F\) and \(c_Pa=p,c_Qb=q\), including zeros and empty products.

## RGC4. Both parity constraints and the negative kernel correction — GC5–7

On an edge constrained to have \(\tau=\tau'\), equal total exponent parity gives \((1+u^2)/2\), and odd parity gives \(u\). Expanding the two parity indicators has four terms. The product of the two conditioning probabilities is \((1+pq)^2/4\); the indicator expansion contributes the cancelling factor \(1/4\). Thus the denominator is exactly \(D_0=(1+pq)^2\).

On the constrained P arc, equal parity-flip choices preserve the xor \(R=T\triangle U\), while unequal choices complement it. The two equal choices on the unconstrained Q arc give \(x_Qy_Q+\bar x_Q\bar y_Q=\alpha_Q\); the two unequal choices give \(\beta_Q\). This gives the first GC5 line. Exchanging arcs gives the second. Constraining the entire cycle leaves two equal and two unequal choices, hence the final factor **two**, \(2c_Pc_Q(t_R+t_{E\setminus R})\).

If just P is monochromatic, the unique retained root path contributes \(a\); any other free path pieces attached to it do not change that correlation. The analogous Q case contributes \(b\). If both arcs are monochromatic, the full native cycle contributes \(\gamma\). Therefore
\[
 K_{ij}=aI_P+bI_Q-ab\gamma I_E,
 \qquad a+b-ab\gamma=\gamma.
\]
The negative full-cycle correction is necessary and has the correct coefficient. If neither arc connects, the native root correlation is zero.

The two original character expectations multiply to \(N/D_0\). Combining the three GC5 formulas with the kernel uses \(ac_P=p\), \(bc_Q=q\), \(abc_Pc_Q=pq\), \(t_R=rv\), \(t_{E\setminus R}=sw\), \(a=rs\) and \(b=vw\). This gives exactly
\[
 D_0\operatorname{Cov}(K,Y)
 =p(r\alpha_Q+s\beta_Q)+q(v\alpha_P+w\beta_P)
   -2pq\,\frac{(rs+vw)(rv+sw)}{1+rsvw}-gN.
\]
Neither replica nor an original moment is lost. Complementing T or U merely permutes the complementary factors, as the represented random variable requires.

For the constant test, \(r=v=1,s=a,w=b\) and \(H=a+b\). The first three terms then equal \((p+q)(1+pq)=gN\), giving zero covariance. The formula also retains the diagonal-character projection check recorded later; it is not calibrated only on one nonconstant test.

## RGC5. Product bounds and separate concavity — GC8–9

The two-variable inequality underlying GC8 is exactly
\[
 2(1+x^2y^2)-(1+x^2)(1+y^2)
 =(1-x^2)(1-y^2)\ge0.
\]
Induction yields \(c_F\le(1+u_F^2)/2\). Since \(c_F>0\), \(t_F=u_F/c_F\ge\phi(u_F)\); the upper bound one and the empty-set equality are immediate. A zero original edge gives zero native product. No zero division occurs here.

For an independent check of GC9, write, at fixed \(s,v,w\),
\[
 H(r)=\frac{Ar^2+Br+C}{1+kr},
 \quad A=sv,\quad B=w(s^2+v^2),\quad C=svw^2,\quad k=svw.
\]
Then
\[
 H''(r)=\frac{2(A-kB+k^2C)}{(1+kr)^3}
 =\frac{2sv(1-s^2w^2)(1-v^2w^2)}{(1+rsvw)^3}\ge0.
\]
The three displayed double transpositions preserve the product of the two numerator factors and the denominator, and act transitively on the four coordinates. Every coordinate therefore has the same convexity. Since \(p,q\ge0\), the coefficient \(-2pq\) gives separate concavity of \(\mathcal F\); the other native-coordinate terms are affine.

This proves sufficiency of endpoint checks on the stated rectangles, including degenerate intervals. It does not imply physical attainability of the earlier coarse rectangle's endpoints with both original characters fixed. GC's later two-bit grouping addresses exactly that issue.

## RGC6. The root-difference family — GC10–14

When \(A\triangle B=\{i,j\}\), \(\partial(T\triangle U)\) is the root pair, so its two representatives are the root arcs. Complementing a representative allows \(R=P\). On P the two characters complement one another; on Q they coincide. Hence \(s=v=1,r=a,w=b,\alpha_P=2p,\beta_Q=2q\).

The resulting \(L=\alpha_Q\), \(M=\beta_P\) are sums of complementary squares. The lower bounds \(L\ge2q,M\ge2p\) are squares, and the upper bounds follow from \((1-x_F^2)(1-\bar x_F^2)\ge0\). Direct multiplication gives \(N=pL+qM\). The exact residual therefore becomes GC12; the native correction remains \(-2pq(a+b)^2/(1+ab)\).

The second derivative of \((a+b)^2/(1+ab)\) in a is \(2(1-b^2)^2/(1+ab)^3\), and the b formula is symmetric. Thus separate concavity reduces the proof to four corners of \([a_*,1]\times[b_*,1]\), with \(a_*=\phi(p)\), \(b_*=\phi(q)\).

At positive finite strengths, arc relabeling and representative complementation allow \(p\ge q>0\). The two differences in GC13 have numerators \((p-q)(1-q^2)\) and \((p-q)(1-p^2)\) over positive denominators. Therefore \(b_*\le g\le a_*<1\).

At \(b=1\), both linear coefficients are nonnegative and the final bracket is \(1-a\ge0\). At \(b=b_*\), the coefficient of L is nonnegative and that of M is nonpositive. Using the correct respective lower and upper bounds on L and M gives exactly GC14 after division by \(2pq>0\).

For \(a=1\), replacing g by its upper bound \(a_*\) decreases the expression and leaves \((1-a_*)(1+b_*/a_*)\). For \(a=a_*\), it leaves
\[
 1+\frac{b_*}{a_*}-\frac{(a_*+b_*)^2}{1+a_*b_*}
 =\frac{(1-a_*^2)(1+b_*/a_*)}{1+a_*b_*}.
\]
Both are nonnegative. Concavity proves the entire allowed rectangle, hence the actual coefficient. On each fixed finite cycle the original spin law and native correlations are continuous in all strengths. Letting positive strengths approach zeros proves GC-R there without retaining a singular division. The theorem covers arbitrary remaining marks, inhomogeneous strengths and nonadjacent roots, but only the stated root-difference family.

## RGC7. Tight eight-data reduction and sufficiency — GC15–18

The four types on each arc are disjoint and cover it. The eight products determine all original character factors exactly:
\[
 x_F=z_{F,10}z_{F,11},\quad \bar x_F=z_{F,00}z_{F,01},
 \quad y_F=z_{F,01}z_{F,11},\quad \bar y_F=z_{F,00}z_{F,10}.
\]
The xor group contains 01 and 10, and its complement contains 00 and 11. Applying GC8 to each type separately therefore gives precisely the four lower endpoints in GC16. This retains information that was discarded by taking only the xor product.

Every actual native coordinate belongs to its resulting interval. With the original data fixed, iterative one-coordinate concavity gives the minimum-of-sixteen bound GC18. A unit lower endpoint makes the interval a point and requires no interpolation division.

The functions \(\Phi_\varepsilon\) are explicit finite expressions: \(\phi\), the original products and GC7. The denominators \(1+z^2\), \(1+pq\), \(1+rsvw\) and \(D_0\) are positive on the entire closed domain. Their continuous extension to \([0,1]^8\) is therefore immediate. If all sixteen are nonnegative on that cube, every actual finite cycle coefficient is nonnegative after division by \(D_0>0\). This proves only the sufficiency direction at this point.

## RGC8. Actual finite realization and necessity — GC19–21

For an interior eight-tuple, every \(\lambda=-\log z\) is finite positive. A type compressed to one edge has the original product z and the native product \(\phi(z)\), exactly. For a type assigned to an upper group, n edges with \(u_e=z^{1/n}\in(0,1)\) have finite positive original \(J_e=\operatorname{arctanh}(u_e)\). Native doubling gives
\[
 \phi(e^{-\lambda/n})=\operatorname{sech}(\lambda/n),
 \qquad \prod_{\text{type}}t_e=\operatorname{sech}(\lambda/n)^n\longrightarrow1.
\]
The original type product stays **exactly z at every n**.

Concatenating the four bit-types on each arc, with distinct internal vertices, creates a genuine simple cycle. Each arc has at least four edges. Define T and U by the assigned bits and their test sets by boundaries; the resulting vertex sets are even by the parity of the sum of degrees. No further constraint obstructs their realization. The edge order does not change the products in the exact parity formulas.

Each native coordinate combines two disjoint types. All four coordinate groups can thus be compressed or subdivided independently. This realizes every one of the sixteen prescribed endpoints as a limit while holding the eight original data, \(\alpha,\beta,N,g\) and both parity normalizers fixed. All objects at each n are actual finite original-J/native-2J experiments.

The estimate \(\log\cosh x\le x^2/2\), obtained by integrating \(\tanh x\le x\), bounds the logarithm of each upper group. The inequality \(1-e^{-t}\le t\) then gives GC20, with the sum of its two squared logarithms divided by \(2n\). Every lower group is exact.

Substitution into the already verified finite covariance formula gives GC21 by continuity in its four native coordinates. It is convergence of finite scalar expressions on different finite cycles, not an assertion of a common infinite Gibbs-state or graph limit.

If the unrestricted property holds on every finite cycle, these actual coefficients are nonnegative and so are their endpoint limits for every interior tuple. Continuity extends the signs to the closed cube. This proves necessity and hence GC-E. It proves equivalence, not either equivalent unrestricted assertion.

The order at zero or unit products is essential and is correctly preserved. A fixed zero product cannot be subdivided into a positive native product. A unit original product cannot be realized by a nonempty finite-strength type. Boundary signs are reached only after the interior finite realizations and the continuity argument; empty actual types have their ordinary product-one convention.

## RGC9. First derivative, error and finite edge count — GC22–23

The quadratic-over-linear form from RGC5 gives
\[
 H'(r)=
 \frac{2rsv+w(s^2+v^2)+r^2s^2v^2w-s^2v^2w^3}
      {(1+rsvw)^2}.
\]
Its numerator is nonnegative: combine the potentially negative term with \(w(s^2+v^2)\), and use \(s^2+v^2-s^2v^2w^2\ge0\). For the upper bound, quotient differentiation subtracts a nonnegative term from \(P'(r)/(1+kr)\), where \(P=Ar^2+Br+C\). Thus
\[
 0\le H'(r)\le\frac{2rsv+w(s^2+v^2)}{1+rsvw}\le4.
\]
The same bounds hold for every coordinate by the established symmetries.

Each nonnegative affine coefficient of \(\mathcal F\) is at most two; its subtractive derivative term \(2pq\,\partial_dH\) lies in \([0,8]\). Their difference lies in \([-8,2]\), so the absolute bound is **8**, rather than requiring the looser sum ten.

Moving along the coordinate segments of the rectangle and using GC20 gives
\[
 \left|D_0\operatorname{Cov}_{\mathbb P_n}(K^{(n)},Y_n)
              -\Phi_\varepsilon(\boldsymbol z)\right|
 \le 8\sum_{d\ \mathrm{upper}}(1-t_d(n))
 \le\frac{4\Lambda_\varepsilon(\boldsymbol z)}{n}.
\]
This is a bound for the coefficient **numerator**; the original \(D_0\in[1,4]\) is fixed. It is not a bound obtained by silently normalizing each constructed law differently.

If the endpoint value is \(-m<0\), positive integer \(n>4\Lambda_\varepsilon/m\) gives error strictly below m, hence a genuinely negative actual finite coefficient because \(D_0>0\). Each of eight types uses either one or n edges, so the total is at most \(8n\). On the interior, \(\Lambda=0\) means no upper groups; all-lower realization already uses eight edges exactly.

A strictly negative boundary endpoint first gives a negative interior point by continuity, after which this quantitative construction applies. No negative endpoint is exhibited by the manuscript, and none was sought by a scan during this review.

## RGC10. All-upper logarithmic reduction — GC24–27

For positive type products, write \(L=-\log z\ge0\). Direct multiplication gives
\[
 x_Py_P=p\,e^{L_{P,00}-L_{P,11}},\qquad
 \bar x_P\bar y_P=p\,e^{-(L_{P,00}-L_{P,11})},
\]
and the corresponding cross products give \(p e^{\pm y}\). Thus \(\alpha_P=2p\cosh x,\beta_P=2p\cosh y\), and likewise on Q.

Each factor of N is twice \(\sqrt{pq}\) times the stated half-sum cosh. The identity \(2\cosh a\cosh b=\cosh(a+b)+\cosh(a-b)\) therefore gives exactly \(N=2pq[\cosh(x+x')+\cosh(y+y')]\). Since \(H(1,1,1,1)=2\), division by \(2pq>0\) gives GC25 with its constant term **minus two**.

The sum of nonnegative logarithms on P dominates \(|x|+|y|\), and similarly on Q. Since g is separately nondecreasing, replacing p and q by their upper bounds gives GC26. Both subsequent replacements have the correct lower-bound direction: enlarge the nonnegative g and the positive cosh sums that are being subtracted.

Putting \(|x|=A_0+d\), \(|y|=A_0-d\) and the corresponding primed quantities gives the rectangle \(|d|\le A_0,|e|\le B_0\). The negative cosh sum is \(2\cosh(A_0+B_0)\cosh(d+e)\), cancelling GC26's denominator. This yields exactly \(F_\uparrow\ge2Q\), with Q as in GC27.

## RGC11. The full rectangle inequality and zero products — GC28

Q is symmetric under interchanging \((A_0,d)\) with \((B_0,e)\), allowing \(A_0\ge B_0\). Replacing d,e by their absolute values keeps their individual coshes fixed and increases \(\cosh(d+e)\); hence it decreases Q. Proving the resulting smaller value nonnegative suffices.

For \(C_0=A_0-B_0\), \(0\le e\le B_0\) implies
\[
 L=\cosh A_0-\cosh C_0\cosh e
 \ge\sinh C_0\sinh B_0\ge0,
 \quad M=\cosh C_0\sinh e\ge0,
 \quad N_0=\cosh B_0\cosh e-1\ge0.
\]
The expansion \(Q=L\cosh d-M\sinh d+N_0\) is exact.

If \(L\ge M\), the first two terms are \((L-M)\cosh d+Me^{-d}\ge0\). If \(L<M\), their derivative is negative for all \(d\ge0\), so the minimum on the allowed d interval is at \(A_0\). There
\[
 Q(A_0)=\sinh A_0[\sinh A_0-\sinh(C_0+e)]\ge0,
\]
because \(C_0+e\le A_0\). The identity follows from \(\cosh B_0-\cosh C_0\cosh A_0=-\sinh C_0\sinh A_0\); every factor and sign agrees. The equality cases, including \(A_0=B_0=0\), fit the first branch or the displayed nonnegative boundary expression.

This proves GC-U for positive type products, including products equal to one. At a zero product the logarithmic quotient is not used: the already defined continuous rational \(\Phi_{1111}\) is approached from positive tuples. This avoids dividing by vanishing pq or manipulating divergent hyperbolic quantities. It proves exactly one endpoint function's sign on the full closed cube.

## RGC12. Known finite checks and the exterior interface — GC29–32

The finite native projection GC29 was checked directly in RGC3 and holds on any finite free zero-field core. It does not assert that conditional expectation preserves arbitrary signed covariance signs.

For \(A=B\), the test is \(\eta_A\), which is overlap measurable. Projection and replica independence give
\[
 \operatorname{Cov}(K_{ij},\eta_A)
 =G(A)G(A\triangle\{i,j\})-G(i,j)G(A)^2.
\]
Finite original GKS gives its nonnegativity. With one empty test and the other the root pair, conditioning that test on overlap instead gives \(\operatorname{Var}K_{ij}\). Neither identity is a new unrestricted-cycle argument.

For adjacent roots, the other arc spans every vertex, so \(I_Q=I_E\). Substituting into GC6 leaves \(aI_{\{i,j\}}+b(1-a^2)I_E/(1+ab)\), with both coefficients nonnegative. The all-equal indicator expansion for a nonempty vertex set W is the finite character identity \(2^{1-|W|}\sum_{C\subseteq W,\ |C|\ \mathrm{even}}\eta_C\). Original replica independence gives GC32 exactly. GKS bounds each of its two first moment factors below by \(G(A)G(C)\) and \(G(B)G(C)\); these quantities are nonnegative, so multiplication is valid. This pays every adjacent-root even-even test.

The original SQ source remains its accepted **uniform** four-cycle theorem, not an inhomogeneous-square theorem borrowed without proof. Its general exterior representation is correctly used only for the final conditional sufficiency statement. Integrating a finite zero-field ferromagnetic exterior yields a positive multiplier \(\psi=\sum_{A\ \mathrm{even}}c_A\sigma_A\), \(c_A\ge0\), by the ordinary high-temperature expansion. Exterior-spin summation enforces even boundary parity. The two original replica densities have denominator \((E_\mu\psi)^2>0\).

For each root kernel, its tilted-minus-free expectation is therefore
\[
 \frac{\sum_{A,B\ \mathrm{even}}c_Ac_B\,
               \operatorname{Cov}_{\mu^{\otimes2}}
                   (K_{ij},\sigma_A\sigma'_B)}
      {(E_\mu\psi)^2}.
\]
The two native sectors are interchanged by a global flip of the second replica, which preserves an even multiplier. Thus the disagreement-sector source difference is one half of the sum of these symmetrized differences with weights \(w_iw_j\). With nonnegative source weights, the complete coefficient property would suffice; diagonal root terms are constant and have zero covariance. GC-R alone supplies only part of this sum.

A single negative coefficient would not determine that full weighted sum for any realizable positive exterior multiplier. GC-E's negative-margin construction therefore produces a finite coefficient counterexample only, conditional on a negative endpoint being proved. Neither direction orders two arbitrary nontrivial exteriors, creates a critical retained variance fraction, or pays a Binder or field-level conclusion.

## RGC13. Integrity, scope and final disposition

The original SQ review has its two CR bytes at offsets 8808 and 11242. The entire publication copy equals the original with precisely those two bytes replaced by literal backslash-plus-r. All other bytes and the LF count agree. This transformation was independently recomputed; neither identity was altered. The old SQ receipt and both typography acceptance records retain their exact historical hashes.

The 227-LF GC checkpoint, the root RC/UE records, all local source originals and copies, and the source-only historical ledger remain unchanged. The literal root task is explicitly developmental evidence. No source is relabeled as newly fetched at a later publication commit. Full source and file identities, actual fresh/carried reading ranges, the marker-only screenshot and the supplementary bounded primary reading are recorded in the receipt.

The independent check covers all GC1–32, the unnumbered finite calculations, zero strengths, repeated or empty test sets, complementary representatives, arbitrary distinct roots, degenerate native intervals, zero/unit type products, strict negative margins, positive integer n, the exact \(4\Lambda/n\) numerator cost and at-most-\(8n\) graph size, and both branches of GC-U. No missing endpoint is assumed to have a favorable sign.

All checking was analytic. No mathematical program, symbolic checker, finite-configuration enumeration, parameter scan, fit, simulation or received helper was run. Python was invoked solely through uv run for exact text/JSON, byte identities and hashes. Only general-cycle-coefficient-review/ contains new reviewer work. No author proof, source original/copy, old review, repository, Forum or other unit was edited; AGENTS2 and Actions were not read or used.

**Final disposition: PASS within the exact finite stated scope; 0 mandatory corrections, 0 blockers, 0 unresolved review objections and 0 proof repairs.** No change to the author freeze is requested. This is one complete new nonauthor GC review, not additional votes from root, the coauthor, this reviewer's earlier SQ work or the accepted source records. The remaining fifteen endpoint signs jointly, unrestricted finite-cycle coefficient property, general actual-exterior comparison, positive original-model amplitude and complete non-Gaussian conformal scaling limit remain **OPEN**.
