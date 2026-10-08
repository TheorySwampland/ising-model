# Independent review of GP: growing degree and a small overlap operator

Reviewer: `transport_review`. Author: `new_unit_intake`. Unit Ising 3.3.3. This is a complete nonauthor mathematical review of the frozen GP manuscript, not an additional review of QPI or any peer unit. **Verdict: PASS, with zero mandatory corrections.** The result is a finite polynomial-projection estimate and its stated original-plane consequences. It does not settle the complete-posterior problem or the original three-dimensional non-Gaussian conformal-limit objective.

## 1. Independence, exact object and scope

I did not contribute GP's constants, the retained source-path operator factor, its plane Schur estimate, or its growing-degree argument before this review. Root assigned the problem and supplied source navigation to the author; the author's disclosed role record says root supplied no inequality or derivation. My prior authorship of a separate F6 proof, discussion of an earlier FSR constant, and earlier source reviews do not constitute participation in this GP proof. No author-side self-check is counted as an independent review. The QPI source review is a historical source, not another vote for GP.

The reviewed manuscript is `author-packet/growing-degree-and-small-operator-physical-quotient.md`: **18226 bytes, 211 LF, 0 CR**, SHA256 `1a982a3340d7e5bd03aa117582e13787cf26ab5d60caec2508b494d2ff5684a4`, Git blob `d812c92d140002011736b5a371658913ba1a44c7`. I read all 211 lines, including GP1–24, all limit passages and all exclusions. The author freeze is **3180 bytes, 94 LF, 0 CR**, SHA256 `0f79264c224c1a66eba8e81615a93e3abad2134860be5f484a8c9d748a47c47c`, Git blob `7e71949d3b18b21d550245f1c8bc5bd78c2ccc1d`. All ten objects bound by that freeze were independently rehashed and matched in bytes, LF, CR, SHA256 and Git blob; all eleven files, including the freeze, were copied byte for byte into `author-packet/`. The original packet was not edited.

The following table records actual semantic source reading in this review. Whole-file retention and hash verification do not enlarge the stated reading range.

| Source | Semantic reading | Git blob | Use |
|---|---|---|---|
| QPI, `fixed-degree-physical-allocation-information.md` | Full, LF 1–235 | `dccb561ef5622979588bc2f255a1ef64f879f926` | Actual quotient, highest-noise estimate, Gram comparison, source graphs, triangular degree stripping and original-plane calibration |
| QPI historical review | Full, LF 1–127 | `c9535f628dd5a0417cfb7d3f9ddaa2af8a018681` | Existing proof scope and limitations; not a GP review vote |
| PAI, `physical-plane-allocation-coarsening.md` | Full, LF 1–206 | `72bbf7de08cab724b94e54a0f10aad18d11edd46` | Exact physical quotient kernel and source insertion; original NDT schedule |
| DL, `allocation-directional-laplace.md` | Full, LF 1–260 | `cf9f9bd99ef60932fd6b06c664d91444eefe5314` | DL7–10, first-root/Wick bounds with repeated labels and centered two-source coefficient |
| QT, `sq-plane-trace-and-profile-height.md` | LF 1–107 only | `edeec517af62002f83b4e71ca8fd41cb6abe7e49` | QT1–3 same-SQ source bounds and all-space envelope; later LF 108–374 not freshly read |
| PC, `plane-channel-trace-recovery-batch15.md` | LF 1–135 only | `976edf3ed315f4355ad877cbfa6b2fbf8605a3aa` | PC6/9 full-Gaussian plane calibration and its proof; later LF 136–361 not freshly read |

These ranges total **1070 source LF**. QPI, its review, PAI, QT and PC are bound by the author's ledger to commit `cc0e236eb3384b932223e6f150f04412ed4da9d5`; DL is bound to `ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2`. All source SHA256/byte identities and repository paths remain in the exact copied `sources-and-scope.json`; independent identities are also in `review-evidence.json`. I parsed the archived QT/PC tree-binding JSON and verified its research-to-unit-to-work edges, its two leaf blobs and the three nontruncation flags. I did not make a fresh remote API check of its root-tree or commit labels. I did not read unspecified upstream reviews or claim a whole-repository priority search.

I fully read the author's 18-LF analytic ledger and 124-LF source ledger. The disclosed pre-freeze text-serialization repair is preserved as author history, not reconstructed here and not counted as a mathematical execution. No mathematical program, symbolic checker, numerical scan or test replay was run by me for GP. The independent mathematical verification below is analytic. The executed Python operations only parsed metadata, computed file identities and made exact archival copies.

## 2. Original law, copied coordinates and conditional noise

GP1 retains the original nonnegative source, variance \(V>0\), two independent original replicas and their allocation \(q=\sigma\tau\). The exact source targets are \(d=E(XX'/V\mid q)\) and \(m=E(X^2/V\mid q)\). This is not a change of the source prior, a field-tilted spin law or a current-deleted allocation law. PAI supplies GP2 for the specified physical quotient, and also for its sign-product subrecord. Conditional independence is given the whole allocation; unconditional independence is not asserted.

The distinction between a copied index and its physical location is maintained. Even if two locations coincide, the copied observation noises remain separate, and a square-free copied-coordinate monomial can contain both indices. GP2 gives conditional centered noises \(\varepsilon_i=U_i-\sqrt{e_i}q_{x_i}\) with variance \(1-e_i\ge1/2\). For a degree-at-most-\(j\) polynomial, the coefficient of the conditional noise product on a support of size \(j\) is exactly the corresponding top-degree coefficient. Distinct supports are conditionally orthogonal, proving GP6 with \(2^j\), even when lower-degree terms cancel other conditional components.

Global replica flip gives the joint parity used to split the polynomial space; \(d\) is odd and \(m-1\) is even. A constant is allowed in the even polynomial space and can function as a control variate. Its covariance with \(m-1\) is zero, but its possible norm cancellation must still be paid. The later triangular argument does pay it. Zero-reliability copied coordinates are omitted from the space being studied. The theorem is not an assertion about arbitrary extra variables whose only property is zero posterior mean.

The Schur square \(c_{ij}=G(x_i,x_j)^2\) is positive semidefinite, and \(K=D_{\sqrt e}cD_{\sqrt e}\) is both positive semidefinite and entrywise nonnegative. Hence \(\kappa^2\le B=\operatorname{Tr}K^2\). Since \(c_{ii}=1\), \(B\ge\sum_i e_i^2\); \(B=0\) indeed leaves no positive-rate coordinate. The proof of both coefficient bounds also handles \(A=0\) without division. No small-\(\kappa\) premise is needed for GP4–5.

## 3. Equal-degree Gram bound and explicit combinatorics

The actual equal-degree Gram entry is

\[
E(U_SU_T)=\sqrt{e_{S\triangle T}}\,G_{x_{S\triangle T}}^2.
\]

Shared copied indices contribute conditional second moment one. Applying DL's repeated-label first-root bound and then the finite-sum square inequality on the remaining \(2h\le2j\) labels gives the factor \((2h-1)!!\le N_j=(2j-1)!!\). In a Gaussian vector of covariance \(I+K\), pair each shared copied index across the two monomials, and pair the remaining labels by the chosen matching. These terms dominate the actual Wick majorant; all Gaussian terms are nonnegative. Taking absolute values of coefficients before this entrywise comparison is legitimate and does not change their Euclidean norm.

The author's symmetric tensor normalization is correct: \(t_{i_1\ldots i_j}=|a_{\{i_1,\ldots,i_j\}}|/j!\) on distinct tuples, so \(\|t\|_2^2=\sum_Sa_S^2/j!\). This is the place where an incorrect factorial could have changed the degree budget; none is missing. In a Wick pattern there are equally many internal pairs in both tensors. Each internal identity contraction vanishes because the tensor is zero on repeated copied indices. Contracting \(h\) internal \(K\)'s has operator norm at most \(\|K\|_{\mathrm{HS}}^h=B^{h/2}\) on each tensor, and the product of the two resulting norms costs \(B^h\|t\|_2^2\). Each remaining cross contraction costs \(1+\kappa\). There are exactly \(N_j\) Gaussian Wick patterns, in addition to the earlier comparison factor \(N_j\).

Thus GP8's bound \(N_j^2/j!\) times the maximum of \(B^h(1+\kappa)^{j-2h}\) follows. The estimate

\[
B^h(1+\sqrt B)^{j-2h}\le2^{j/2}(1+B)^{j/2}
\]

holds for every allowed \(h\), including \(h=0\). Together with \(N_j\le(2j)^j\), it gives the deliberately larger prefactor \((4j)^{2j}\). This verifies GP7 without any trace of the identity matrix, observer-dimension factor, assumed invertibility of the full Gram, or illicit orthogonality of different raw degrees.

## 4. Odd and even source coefficients, especially the compulsory path

For odd \(j=2q+1\), the exact two-replica source insertion gives GP9 before applying any majorant. The first-root source sum has \(j\) terms. Its fourth power contributes \(j^3\); the remaining matching sum has \((j-2)!!\) terms and its fourth power contributes \([(j-2)!!]^3\). Including the choices of the source position and the matching gives the square-norm prefactor \(j^4[(j-2)!!]^4\). Extending a distinct-index sum to all ordered copied indices is an upper bound because all terms are nonnegative; for each fixed pattern the unrestricted contraction is \(AB^q\). The square-root prefactor \(j^2[(j-2)!!]^2\le j^{j+1}=H_j\) is valid. At \(j=1\), the stated convention \((-1)!!=1\) recovers the exact singleton coefficient and no negative exponent of \(B\).

For even \(j=2q\ge2\), GP11 applies DL's bound to the centered two-source expression itself. It does not subtract two separately majorized moments. Its nonnegativity and its normalization by the original \(V\) agree with DL8/10. Squaring the finite sum costs \(4\binom j2\); squaring each of the two Ising correlations uses one Wick-square factor, respectively \((j-1)!!\) and \((j-3)!!\). Including pattern choices gives exactly the stated upper prefactor \(4[\binom j2(j-1)!!(j-3)!!]^2\).

The union of the full matching and the matching on the nonsource positions has degree one at each of the two source positions and degree two elsewhere. Consequently there is exactly one source-ended alternating path, of **positive length** \(l\ge1\), together with alternating even cycles; length-two cycles are retained. Formal positions, not physical-site values, determine this graph, so repeated sites do not erase the path. The unrestricted contraction is precisely

\[
(v^TK^lv)\prod_a\operatorname{Tr}K^{h_a},\qquad
v_i=\sqrt{e_i}s_{x_i},\quad \|v\|^2=A,
\]

as in GP12. There are \(j-1=2q-1\) edges and at most \(q-1\) cycles. Positive semidefiniteness gives \(v^TK^lv\le A\kappa^l\) and \(\operatorname{Tr}K^{h_a}\le B\kappa^{h_a-2}\). The remaining exponent of \(\kappa\) is \(2q-1-2c\ge1\). Applying \(\kappa^2\le B\) to its even part leaves \(A\kappa B^{q-1}\), exactly GP13. This is the valid improvement over a bound that spends all operator powers inside a generic \(B\) expression. At \(j=2\), it is simply \(v^TKv\le A\kappa\). The factorial bound \(2\binom j2(j-1)!!(j-3)!!\le j^{j+1}\) gives GP10. The argument never divides by \(B\) or \(\kappa\), so the zero cases are preserved.

## 5. Lower-degree cancellation and the stated \(C_k\)

GP14 is an actual triangle inequality, applied after GP6 and GP7. The numerical step is valid for all integer \(j\ge1\): the difference between \((8j)^j\) and \((4\sqrt2j)^j\) is at least \(8(1-2^{-1/2})>1\). Successive stripping in the fixed parity sector yields GP15. This does not use an orthogonal decomposition into raw monomial degrees.

For odd \(k=2p+1,j=2q+1\), the exponent before squaring is

\[
\frac14\sum_{r=q+1}^p(2r+1)+\frac q2
=\frac{p(p+2)-q^2}{4}.
\]

For even \(k=2p,j=2q\ge2\), it is

\[
\frac14\sum_{r=q+1}^p2r+\frac{q-1}{2}
=\frac{p(p+1)-q^2+q-2}{4}.
\]

The maxima are attained at the smallest allowed \(q\), respectively 0 and 1. All powers replaced from \(B\) to \(1+B\) are nonnegative, and the factor \(\sqrt{A\kappa}\) stays outside the even sum.

For the scalar constant, \(H_j\le(8k)^{j+1}\), \(2^{j/2}\le(8k)^{j/2}\) and \(\sum_{l>j}l\le k(k+1)/2\) give the per-term exponent at most \((k^2+4k+2)/2\). Summing at most \(k\le8k\) terms adds at most one to this exponent, producing \((k+2)^2/2\). Squaring the variational covariance bound therefore gives exactly the advertised \(C_k=(8k)^{(k+2)^2}\). It is intentionally loose but genuinely explicit and sufficient for the growing-degree argument. GP4 and GP5 follow for the actual polynomial projections, including constants and coincident physical sites.

## 6. Original SQ plane operator and normalization

The geometric application uses the actual critical free state, the original complete Gaussian source and the same SQ as its ancestors. PC6/9 is needed here: a compact-profile norm by itself would not justify the complete-Gaussian \(\Lambda_R\asymp\lambda_R/R\). In the read PC proof this calibration is explicitly paid. QT1–3 supplies \(V_R\asymp R^3\lambda_R\), \(F_R\le\lambda_R\), \(\lambda_R\ge cR^{3/2}\) and the all-space two-point envelope. QPI's inherited \(A\le CS_2R^{-2}\) and \(B\le CS_2^2\) retain these original source and covariance normalizations.

Squaring QT's power-\(3/2\) near envelope and dropping only the normal displacement gives the in-plane power-three kernel of GP20, with its constant far term still present. The power-three kernel is summable on the two-dimensional lattice, whereas the Gaussian sum in the far term is \(O(R^2)\). Since \(e_{l,v}\le\alpha_l^2\zeta_R(v)^2/\Lambda_R^2\), the weighted row sum is at most

\[
C\frac{\lambda_R^2 S_2}{\Lambda_R^2}(R^{-3}+R^{-4})
\le CS_2/R.
\]

There is no omitted diagonal and no missing plane-count factor: all copies are counted in \(S_2=\sum_l\alpha_l^2\), including identical heights. The inequality remains uniform over every ordered height list. On each finite observer the positive Schur weight \(h_i=\sqrt{e_i}\) converts the symmetric kernel row sum exactly into \(\sum_je_jG_{ij}^2\). This verifies GP19, including copies at the same physical site. The full observer limit is legitimate because finite-compression bounds are uniform and \(B<\infty\) supplies a Hilbert–Schmidt operator.

For GP22, the odd geometric factor is \(C_0^{1+p(p+2)/2}S_2(1+S_2)^{p(p+2)}\), bounded by the displayed odd prefactor times \((1+S_2)^{(p+1)^2}\). The even factor is \(C_0^{[p(p+1)+2]/2}S_2^2(1+S_2)^{p(p+1)-2}\), bounded by its displayed factor times \((1+S_2)^{p(p+1)}\). The enlarged \((8C_0k)^{(k+3)^2}\) more than pays the powers of \(C_0\ge1\). At degree two, using the preceding finite theorem directly retains the sharper explicit \(O(S_2^2R^{-3})\) claim. This is a bound on the original \(m_R-1\) under this physical quotient; it is not a statement about another allocation law.

## 7. Limits, growing degree and exact scope of the conclusion

The limit order in §5 is sufficient. At fixed finite source support and finitely many spin labels, the moment inequalities pass from free finite boxes to the actual critical free state. At fixed radius, the complete Gaussian source is summable, so its finite-support approximants converge uniformly; the limiting variance is positive. Conditional expectation on the same limiting allocation space is a contraction. One need not assume convergence of finite-volume conditional disintegrations: the finite-label coefficient inequalities pass as spin moments, after which the exact physical observation construction gives the conditional-noise and Gram identities in the limiting state.

For each fixed radius and each chosen finite degree, increasing finite observers gives increasing closed polynomial spaces and monotone convergence of their projection energies. The positive sums \(A,B\) and the row bound stay uniform. A subsequent radius-dependent finite degree is justified by the explicit constants, not by treating an unspecified fixed-degree constant as uniform. No infinite inverse or full-observer Gram condition number is used.

Under GP23, all logarithmic costs in GP22 are \(o(\log R)\), yielding the stated odd \(R^{-2+o(1)}\) and even \(R^{-3+o(1)}\) energies. Parity allows use of the largest matching-parity degree below \(k_R\). For the original NDT schedule, the inherited PAI12 diagonal lower bound on the deficit supplies \(M_R=O(\sqrt{\log\log(3+R)})\), and fixed per-copy strength gives the same order for \(S_{2,R}\). The weak-strength condition follows eventually from \(\Lambda_R\ge c\sqrt R\).

There are two distinct valid degree choices. The first, \(\lfloor(\log R)^{1/3}\rfloor\), satisfies GP23. The larger GP24, \(\lfloor\sqrt{\log R/\log\log R}\rfloor\), need not satisfy that little-o condition; the manuscript correctly treats it by direct substitution into GP22. Its prefactor contributes \((1/2+o(1))\log R\), while the strength exponent contributes \(o(\log R)\), because \(\log(1+S_{2,R})=O(\log\log\log R)\). Therefore the resulting \(R^{-3/2+o(1)}\) and \(R^{-5/2+o(1)}\) exponents are correct. Rounding and selection of matching parity change only lower-order terms.

Uniformity before averaging permits coefficients measurable in the independent height metadata. They cannot depend on observed outputs. For sign-product bits, every function of at most \(k_R\) copied bits is a Walsh polynomial of degree at most \(k_R\), so the stated inclusion and arbitrary sums of such functions are valid. For the continuous quotient, square-free polynomials in the specified local posterior variables are a smaller space; arbitrary functions of a few continuous observations or coefficients adapted to their magnitudes are not included. The manuscript states this restriction explicitly.

The finite theorem neither gives a dimension-uniform inverse for the full polynomial Gram nor bounds the union over all degrees at fixed radius. In particular, the growing-degree result cannot be turned into a complete-posterior estimate by taking an unbounded-degree supremum. It also does not transfer a hard-allocation estimator, prove the stronger WA/WS averaged budget, establish a positive macroscopic Ising deficit or settle any uniqueness, power-law normalization or conformal-covariance obligation.

## 8. Provenance and final decision

The bounded novelty attribution is accurate: PAI supplies the actual quotient and schedule; QPI supplies the conditional-noise, Gaussian-Gram, source-graph and triangular-stripping architecture; DL supplies the repeated-label and centered source inequalities; QT and PC supply the original-SQ geometric inputs. GP extracts an explicit degree constant, retains the compulsory even source-path factor \(\kappa\), proves its original-plane \(CS_2/R\) bound and derives the stated growing-degree consequences. The source identities and actual reading ranges above support that attribution without claiming first priority throughout the repository.

I found no mandatory mathematical, normalization, asymptotic, role or scope correction. **PASS for GP1–24 under the stated original-law and same-SQ hypotheses.** This is one complete independent nonauthor review of GP. There were **zero mathematical program runs, zero symbolic-checker runs, zero numerical scans and zero test replays**; metadata identity checks are not mathematical tests. All author objects and all previously frozen manuscripts and reviews remain unchanged.
