# Growing degree and a small overlap operator for the physical allocation quotient

Unit Ising 3.3.3. Author: `new_unit_intake`. Status: author candidate, not independently reviewed. Root proposed the question of extracting degree constants from QPI and checking the original plane's squared-correlation operator; root supplied source navigation but no inequality or proof step below. This successor does not modify the reviewed QPI or its source-intake packet.

The observation is the **same original physical quotient** as PAI/QPI, including its original Gaussian source factors and all repeated physical locations. Two refinements are proved. QPI's dimension-free degree constants can be made explicit, which permits growing degree. Separately, retaining the operator norm of the overlap matrix in its source-ended Wick path improves the even-source estimate. On the original SQ planes this norm is at most \(CS_2/R\), giving an extra factor \(R^{-1}\) in the even projection energy. Neither result estimates the complete posterior.

## 1. Exact law and explicit finite theorem

Let \(\sigma,\tau\) be independent original zero-field ferromagnetic Ising replicas on a finite free graph. Set \(X=\sum_xw_x\sigma_x\), \(X'=\sum_xw_x\tau_x\), with \(w\ge0\), \(V=EX^2>0\), and retain
\[
q=\sigma\tau,\quad d=E(XX'/V\mid q),\quad m=E(X^2/V\mid q),\quad
G_{xy}=E\sigma_x\sigma_y,\quad F_x=E(X\sigma_x),\quad s_x=F_x^2/V.
\tag{GP1}
\]
These are the original source laws, not a field tilt or a current-deleted allocation law. The argument also applies after the critical and fixed-summable-source passages specified in §5.

For a finite set \(I\) of **copied observation coordinates**, keep QPI's actual variables \(U_i\), their reliabilities \(0<e_i\le1/2\), and physical locations \(x_i\). Distinct coordinates may have identical physical locations. Conditional on the whole original allocation, coordinates are independent and
\[
E(U_i\mid q)=\sqrt{e_i}q_{x_i},\qquad E(U_i^2\mid q)=1.
\tag{GP2}
\]
PAI proves these identities for the magnitude-retaining quotient of two original physical Gaussian outputs, where \(U_i=T_i/\sqrt{e_i}\) and \(T_i\) is the local allocation posterior. They also hold for its original sign-product subrecord, where \(U_i\) is a bit. Zero-reliability coordinates are omitted. The joint law has the parity symmetry used in QPI. Coefficients of polynomials may depend on independent location metadata but cannot depend on observed outputs.

Let \(\mathcal P_{k,I}\) be the span of square-free monomials \(U_S=\prod_{i\in S}U_i\), \(S\subset I\), \(|S|\le k\), including constants. Define
\[
K=D_{\sqrt e}(G(x_i,x_j)^2)_{ij}D_{\sqrt e},\quad
\kappa=\|K\|_{\mathrm{op}},\quad B=\operatorname{Tr}K^2,\quad
A=\sum_i e_i s_{x_i}^2,\quad C_k=(8k)^{(k+2)^2}\quad(k\ge1).
\tag{GP3}
\]
The matrix is positive semidefinite by the Schur product theorem and covariance positivity, including copied sites. In particular \(\kappa^2\le B\).

**Finite theorem.** For every \(p\ge0\), with \(k=2p+1\),
\[
\|\operatorname{Proj}_{\mathcal P_{2p+1,I}}d\|_2^2
\le C_{2p+1}A(1+B)^{p(p+2)/2}.
\tag{GP4}
\]
For every \(p\ge1\), with \(k=2p\),
\[
\boxed{\quad
\|\operatorname{Proj}_{\mathcal P_{2p,I}}(m-1)\|_2^2
\le C_{2p}A\kappa(1+B)^{[p(p+1)-2]/2}.
\quad}\tag{GP5}
\]
The constants are explicit and independent of graph, weights, strengths, observer size and copied representation. The odd estimate is QPI4 with an extracted constant, not a new pairing mechanism. The even estimate strengthens QPI5 by retaining a source-path operator factor. No assumption \(\kappa<1\) is required in GP4–5. If \(B=0\), then \(\sum_i e_i^2\le B\) forces no retained positive-rate coordinates; both energies are zero. If \(A=0\), the coefficient proof below also gives both energies zero without division by \(A\).

## 2. Degree constants in the actual Gram and source coefficients

For \(P=\sum_{|S|\le j}a_SU_S\), the conditional centered noises \(\varepsilon_i=U_i-\sqrt{e_i}q_{x_i}\) are independent given \(q\), with variances \(1-e_i\ge1/2\). At top support \(S\), \(|S|=j\), the coefficient of \(\prod_{i\in S}\varepsilon_i\) is exactly \(a_S\). Conditional orthogonality therefore gives the inherited QPI6 estimate
\[
\sum_{|S|=j}a_S^2\le2^j\|P\|_2^2.
\tag{GP6}
\]

For the homogeneous \(P_j=\sum_{|S|=j}a_SU_S\), an explicit version of QPI7 is
\[
\|P_j\|_2\le(4j)^j(1+B)^{j/4}\|a^{(j)}\|_{\ell^2}\qquad(j\ge1).
\tag{GP7}
\]
Here are the combinatorial constants. Put \(N_j=(2j-1)!!\). The exact Gram entry equals \(\sqrt{e_{S\triangle T}}G_{x_{S\triangle T}}^2\). DL's first-root recursion with repeated formal labels gives \(G_{2h}^2\le(2h-1)!!\sum_{\text{pairings}}\prod G_{ab}^2\). A centered Gaussian vector with covariance \(I+K\) contains those terms: pair every shared copied coordinate across the two monomials and then pair the remaining labels. Thus the actual nonnegative Gram entry is at most \(N_j\) times the Gaussian Gram entry. Taking absolute values of the polynomial coefficients only increases this upper comparison.

Represent the absolute coefficients by the symmetric tensor \(t_{i_1\ldots i_j}=|a_{\{i_1,\ldots,i_j\}}|/j!\) on distinct copied tuples, and zero on repeated tuples. Then \(\|t\|_2^2=\sum_Sa_S^2/j!\). There are \(N_j\) Gaussian Wick patterns. In a pattern with \(h\) internal pairs in either tensor, internal identity contractions vanish because its tuple indices are distinct. Internal \(K\) contractions cost at most \(B^h\|t\|_2^2\) after the two tensor norms are multiplied. The remaining cross contractions cost at most \((1+\kappa)^{j-2h}\). Hence
\[
\|P_j\|_2^2\le\frac{N_j^2}{j!}
\max_{0\le h\le j/2}\{B^h(1+\kappa)^{j-2h}\}\,\|a^{(j)}\|_2^2
\le\frac{N_j^2}{j!}2^{j/2}(1+B)^{j/2}\|a^{(j)}\|_2^2.
\tag{GP8}
\]
The last inequality uses \(\kappa\le\sqrt B\) and \(1+\sqrt B\le\sqrt{2(1+B)}\). Since \(N_j\le(2j)^j\), its prefactor is at most \((4j)^{2j}\), proving GP7. Physical coincidence does not identify distinct copied tensor indices.

The original source coefficients are controlled using DL7–10, with their original \(G,F,V\). For odd \(j=2q+1\), QPI's exact identity is
\[
b_j(S):=E(dU_S)=\sqrt{e_S}[E(X\sigma_{x_S})]^2/V,
\qquad
\|b_j\|_{\ell^2}\le H_j\sqrt A B^{(j-1)/4},\quad H_j=j^{j+1}.
\tag{GP9}
\]
To track the constant, the first-root source bound is \(E(X\sigma_{x_S})/\sqrt V\le\sum_{i\in S}\sqrt{s_{x_i}}G_{x_{S\setminus i}}\). Its fourth power costs \(j^3\); the fourth power of the Wick sum on the remaining \(j-1\) labels costs \([(j-2)!!]^3\). There are \(j(j-2)!!\) choices of source position and matching. For each choice, extending the sorted-set sum to all ordered copied indices gives \(AB^q\). The square norm is therefore at most \(j^4[(j-2)!!]^4AB^q\). Its square root is at most \(j^{j+1}\sqrt A B^{q/2}\), including \(j=1\), with \((-1)!!=1\).

For even \(j=2q\ge2\), let \(b_j^m(S)=E[(m-1)U_S]\). The strengthened bound is
\[
\boxed{\quad
\|b_j^m\|_{\ell^2}\le H_j\sqrt{A\kappa}\,B^{(j-2)/4}.
\quad}\tag{GP10}
\]
Indeed, the exact centered two-replica identity and DL8 imply
\[
0\le E[(m-1)q_{x_S}]
\le2G_{x_S}\sum_{a<b\in S}\sqrt{s_{x_a}s_{x_b}}\,
G_{x_{S\setminus\{a,b\}}}.
\tag{GP11}
\]
Square this expression. With \(n=\binom j2\), the finite sum costs \(4n\). Squaring each of the two correlations by the Wick bound costs \((j-1)!!(j-3)!!\). There are \(n(j-1)!!(j-3)!!\) choices of positions and the two matchings. For each choice their union is a path between the two source positions together with even cycles, including length-two cycles. Let the path have length \(l\ge1\), the cycles have lengths \(h_1,\ldots,h_c\ge2\), and \(l+\sum h_a=j-1\). Extending to unrestricted copied indices gives exactly
\[
(v^TK^lv)\prod_{a=1}^c\operatorname{Tr}K^{h_a},\qquad
v_i=\sqrt{e_i}s_{x_i},\quad \|v\|_2^2=A.
\tag{GP12}
\]
This equality is the nonnegative unrestricted contraction; the original distinct-index sum is bounded above by it. Positivity and the spectral theorem give \(v^TK^lv\le A\kappa^l\) and \(\operatorname{Tr}K^{h_a}\le B\kappa^{h_a-2}\). As \(c\le q-1\) and \(\kappa^2\le B\),
\[
(v^TK^lv)\prod_a\operatorname{Tr}K^{h_a}
\le AB^c\kappa^{2q-1-2c}\le A\kappa B^{q-1}.
\tag{GP13}
\]
The single compulsory source path is responsible for the remaining \(\kappa\). Thus the square norm is at most \(4[n(j-1)!!(j-3)!!]^2A\kappa B^{q-1}\). Its square-root prefactor \(2n(j-1)!!(j-3)!!\le j^{j+1}=H_j\) proves GP10. Repeated physical labels cause no difficulty: the graphs use formal positions and the extended sum includes all physical coincidences. For \(j=2\) the contraction is simply \(v^TKv\); no negative power of \(B\) occurs.

## 3. Explicitly paying all lower-degree cancellations

Parity splits odd and even polynomials orthogonally under the actual joint law. It suffices to work in the target's parity sector. At a top degree \(j\), GP6–7 give
\[
\|P_{\le j-2}\|_2\le
\{1+2^{j/2}(4j)^j(1+B)^{j/4}\}\|P_{\le j}\|_2
\le(8j)^j(1+B)^{j/4}\|P_{\le j}\|_2.
\tag{GP14}
\]
The last numerical inequality follows from \(1+(4\sqrt2j)^j\le(8j)^j\) for \(j\ge1\); for example the difference is at least \(8(1-2^{-1/2})>1\). Iterate down the matching parity. For every retained degree \(j\le k\),
\[
\|a^{(j)}\|_2\le
2^{j/2}\prod_{\substack{j<l\le k\\l\equiv k\ (2)}}(8l)^l\,
(1+B)^{\frac14\sum_{l>j,\ l\equiv k(2)}l}\|P\|_2.
\tag{GP15}
\]
This uses an actual triangle inequality; distinct raw degrees have not been declared orthogonal. The even polynomial may have any constant control variate. Its constant has zero covariance with \(m-1\).

For odd \(k=2p+1,j=2q+1\), GP9 and GP15 give exponent
\[
\frac14\sum_{r=q+1}^p(2r+1)+\frac q2
=\frac{p(p+2)-q^2}{4}\le\frac{p(p+2)}4.
\tag{GP16}
\]
For even \(k=2p,j=2q\ge2\), GP10 gives instead
\[
\frac14\sum_{r=q+1}^p2r+\frac{q-1}2
=\frac{p(p+1)-q^2+q-2}{4}\le\frac{p(p+1)-2}{4}.
\tag{GP17}
\]
Every replacement of \(B\) by \(1+B\) has a nonnegative exponent. The square root of \(A\kappa\) stays outside the even sum.

There are at most \(k\) nonconstant terms. To check the universal prefactor without hiding its growth, use \(H_j\le(8k)^{j+1}\), \(2^{j/2}\le(8k)^{j/2}\), and \(\sum_{l>j}l\le k(k+1)/2\). Each term's scalar prefactor is at most \((8k)^{(k^2+4k+2)/2}\). Summing at most \(k\le8k\) terms bounds the covariance prefactor by \((8k)^{(k+2)^2/2}\). Squaring and taking the variational characterization of the projection proves GP4–5 with exactly \(C_k\). This deliberately generous constant is analytic; it is not a fitted numerical estimate.

## 4. A vanishing plane overlap operator on the original SQ

Now use the actual three-dimensional nearest-neighbor critical free state, original complete Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\), \(V_R\), and original SQ. For a finite copied list of parallel planes at arbitrary integer heights \(s_j\), retain
\[
r_{j,u}=\alpha_j\zeta_R(u)/\Lambda_R,\quad
\zeta_R(u)=e^{-|u|^2/(2R^2)},\quad S_2=\sum_j\alpha_j^2,
\qquad \max_j\alpha_j/\Lambda_R\le1/\sqrt2.
\tag{GP18}
\]
Here \(\Lambda_R\) is the norm of the original plane covariance with the complete Gaussian weight. PC6/9, not only the compact-profile calibration, gives \(\Lambda_R\asymp\lambda_R/R\), and QT2 gives \(V_R\asymp R^3\lambda_R\), \(F_R(x)\le\lambda_R\), \(\lambda_R\ge cR^{3/2}\). PAI's actual reliabilities obey \(e_{j,u}\le r_{j,u}^2\le1/2\). All statements are uniform in heights, including coincident planes.

QPI11–12 already give \(A\le CS_2/R^2\) and \(B\le CS_2^2\). For clarity, the new operator estimate is
\[
\boxed{\quad \kappa\le CS_2/R.\quad}\tag{GP19}
\]
Square the all-space QT3 envelope and drop only the normal separation. For every \(u,v\in\mathbb Z^2\),
\[
G((s_j-s_l,u-v))^2
\le C\lambda_R^2\{R^{-3}(1+|u-v|_\infty)^{-3}+R^{-6}\}.
\tag{GP20}
\]
The power-three kernel is summable in two dimensions. Since \(\zeta_R^2\le1\) and \(\sum_v\zeta_R(v)^2\le CR^2\),
\[
\sup_{(j,u)}\sum_{(l,v)}e_{l,v}G((s_j-s_l,u-v))^2
\le C\frac{\lambda_R^2 S_2}{\Lambda_R^2}(R^{-3}+R^{-4})
\le CS_2/R.
\tag{GP21}
\]
Apply the weighted Schur test on each finite observer with the strictly positive weight \(h_i=\sqrt{e_i}\). Indeed \(h_i^{-1}\sum_jK_{ij}h_j=\sum_je_jG_{ij}^2\); symmetry supplies the corresponding second Schur bound. This proves GP19 independently of observer size. Zero-rate coordinates were already removed. Full-plane compression limits are legitimate since QPI's \(B<\infty\) defines a Hilbert–Schmidt operator, and the finite-compression norms have the same bound.

Fix one constant \(C_0\ge1\) large enough for all three bounds \(A\le C_0S_2R^{-2}\), \(B\le C_0S_2^2\), \(\kappa\le C_0S_2R^{-1}\), on the same SQ tail. Applying GP4–5 yields, for \(k=2p+1\) in the first line and \(k=2p\) in the second,
\[
\begin{aligned}
\|\operatorname{Proj}_{\mathcal P_{2p+1}}d_R\|_2^2
&\le (8C_0k)^{(k+3)^2}R^{-2}(1+S_2)^{(p+1)^2},\\
\|\operatorname{Proj}_{\mathcal P_{2p}}(m_R-1)\|_2^2
&\le (8C_0k)^{(k+3)^2}R^{-3}(1+S_2)^{p(p+1)}.
\end{aligned}\tag{GP22}
\]
To verify the powers, the odd geometric factor is \(C_0^{1+p(p+2)/2}S_2(1+S_2)^{p(p+2)}\). The even one is \(C_0^{[p(p+1)+2]/2}S_2^2(1+S_2)^{p(p+1)-2}\). Each is bounded by the corresponding right side after the displayed prefactor enlargement. In particular degree two has even energy \(O(S_2^2R^{-3})\), improving the former \(O(S_2^2R^{-2})\) calibration. This is an estimate for the original \(m_R\) under the original noisy physical quotient.

## 5. Growing degrees, complete records and limits

For each fixed radius, first pass the finite graph/source inequalities to the actual critical free state and the complete summable source. DL7–10 are finite spin-moment inequalities and pass through the free-box limit at fixed labels and finite source support. Then \(X_R\) converges uniformly under finite source cutoffs, with a positive limiting variance; conditional expectation is a contraction, giving the original \(d_R,m_R\). Strengths and physical locations are held fixed during these passages. GP6–17 depend only on the conditional noise moments and these actual spin coefficients.

At that fixed radius and chosen finite degree, increase finite copied-coordinate observers. Their closed polynomial spans increase to QPI's \(\mathcal P_k\), and the projection energies converge monotonically. Nonnegative \(A,B\) sums and GP21 bound all finite observers uniformly. No infinite inverse or uniform conditioning of a full polynomial Gram matrix is assumed. Each radius can now choose a different finite degree because GP22 states its constants explicitly; this is not an interchange of an unquantified fixed-degree assertion with a scale limit.

For any integer sequence \(k_R\to\infty\) satisfying the weak-strength condition in GP18 and
\[
k_R^2\log(2+k_R+S_{2,R})=o(\log R),
\tag{GP23}
\]
use the largest odd or even integer at most \(k_R\), respectively. Parity ensures that this bounds the corresponding projection onto the whole \(\mathcal P_{k_R}\). The right sides of GP22 are then \(R^{-2+o(1)}\) for \(d_R\) and \(R^{-3+o(1)}\) for \(m_R-1\).

For the actual NDT schedule with fixed per-copy strength \(\alpha\), PAI12 already pays \(M_R=O(\sqrt{\log\log(3+R)})\), hence \(S_{2,R}=O_\alpha(\sqrt{\log\log R})\). The weak-strength condition is eventually automatic since \(\Lambda_R\ge c\sqrt R\). One may take \(k_R=\lfloor(\log R)^{1/3}\rfloor\) in GP23. A larger explicit choice, for sufficiently large \(R\), is
\[
k_R=\left\lfloor\sqrt{\frac{\log R}{\log\log R}}\right\rfloor.
\tag{GP24}
\]
For GP24, \((k_R+3)^2\log(8C_0k_R)=(1/2+o(1))\log R\), while \(k_R^2\log(1+S_{2,R})=o(\log R)\). GP22 therefore gives respectively \(R^{-3/2+o(1)}\) and \(R^{-5/2+o(1)}\). The estimate is uniform in every ordered plane-height list, so coefficients may depend on that independently observed metadata and averaging over NDT's original iid height law preserves these bounds. No use is made of transporting unbounded source losses through output TV.

For the sign-product record this controls all degree-\(k_R\) Walsh polynomials, including sums of arbitrary functions of at most \(k_R\) copied bits. For the continuous magnitude-retaining quotient it still controls only the explicitly defined square-free local-posterior polynomials. Output-adaptive magnitude coefficients and arbitrary functions of even a few continuous coordinates remain outside that space.

## 6. Provenance and unpassed obligations

The physical kernel, its source-insertion property, additive calculation and NDT schedule comparison belong to PAI. QPI owns the highest-noise argument, Gaussian Gram comparison, source-ended path/cycle contraction and triangular stripping architecture. DL owns the repeated-label first-root and two-source coefficient inequalities used here. QT supplies the same-SQ all-space envelope and actual source bounds; PC supplies complete-Gaussian plane calibration. Our added conclusions are the explicit degree budget, the retained \(\kappa\) in the even contraction, its original-plane row estimate, and the resulting growing-degree corollaries. This is a bounded comparison against those actual sources, not a whole-repository priority claim.

Small \(\kappa\) alone has not removed the internal Wick contractions controlled by \(B\), or the factorial and triangular degree costs. The finite Gaussian comparison includes all mean terms and is an upper Gram bound; it does not give a dimension-uniform inverse for the entire observable space. Thus even GP24 does not allow an unbounded-degree supremum, does not bound the complete posterior, and does not show that every estimator of the hard allocation becomes uninformative. The hard-record MP lower bounds and the stronger WS/WA/QB branch retain their distinct observations and hypotheses. The original raw physical recovery can coexist with these quotient bounds.

No positive macroscopic fourth-cumulant amplitude, all-scale pure-power normalization, uniqueness, or conformal covariance has been proved here. All old manuscripts and intake freezes are unchanged. No mathematical program, scan, numerical fit or symbolic checker was run for this proof. Byte identities and source-copy checks are metadata operations, not mathematical tests. A complete nonauthor review remains required before adopting this candidate.
