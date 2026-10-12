# Path-hitting curvature on the uniform-field slice of the theta obstruction

Ising 3.3.5, 2026-10-12 UTC. Author candidate **THS-author-v1**. Author: `/root/advance_matrix_marks`. This is an exact finite coefficient certificate, with its complete integer data supplied separately. It is not a general-graph switching proof and has not received complete independent mathematical review. It contributes **zero adoption or independent-review votes** at this stage. The original three-dimensional non-Gaussian conformal full-scaling-limit problem remains **OPEN**.

The predecessor supplied the theta graph and the path-hitting reduction after deleting its root. This author rechecked that reduction. Root supplied the extension from the fixed entries to the original, fully ordered fixed-`D` Gram mark; that extension is an explicitly disclosed author-side contribution. The current-counting normalization used below is rederived from the elementary connected-current coloring argument in TMC. No new external paper was read.

## 1. Result, field family, and proof type

Use the nine-vertex theta graph
\[
 K=(0,1,2,3,4,5,6,7,0),\qquad E=E(K)\cup\{08,48\},
 \quad (0,4,8)=(a,b,i),
 \tag{THS1}
\]
with every coupling equal to \(J_0=\operatorname{arsinh}(1/2)\). The names of vertices 1,2,3,5,6,7 are respectively \(u_1,u_2,u_3,v_3,v_2,v_1\). Fix the original marked root \(a=0\), retain every source endpoint \(x\in V\), and update coordinate \(i=8\). The field family in this note is exactly
\[
 h_v=H\quad(v\in K),\qquad h_i=s,
 \qquad H,s\in\mathbb R.
 \tag{THS2}
\]
The two parameters are arbitrary finite real numbers. The eight fields on the cycle are required to be equal; this is not an assertion for eight independent signed fields.

Let \(T=V\setminus\{a\}\), with the induced edges, and let \(P\) be any nonempty simple vertex path of \(T\), including a singleton. Put
\[
 \phi_P(C)=\mathbf1_{\{C\cap P\ne\varnothing\}}.
\]
The explicit certificate below gives
\[
 \boxed{\quad
 E_{Q_{xa}}\!\left[R_C(h)^2\phi_P(C)
     \{\mathbf1_{\{i\in C\}}-(m_i-m_i^C)^2\}\right]>0
 \quad(H,s\in\mathbb R),\quad}
 \tag{THS3}
\]
for every original endpoint \(x\), including \(x=a\). It also certifies the constant mark. These are precisely the 333 channel/mark cases in the attached data: nine endpoints times one constant plus 36 unordered nonempty paths. All fields in the original TMC bad-field certificate belong to THS2. Consequently that specific bad coordinate and field family distinguish the all-eight-vertices mark from this smaller path-hitting cone.

By the positive-cone identities in Section 2, the same slice has nonnegative coordinate curvature for every original fixed deletion entry \(B_C(j,k)\) and every fixed-\(D\) original Gram mark \(g(C,D)\). The nonnegative full-source mixture is retained. The statement is strict for an entry multiplied by positive rates, and the supported active-root Gram mark has a strictly positive constant part.

**Proof type.** The proof consists of a finite partition identity, an exact positive current-counting formula, and an explicit polynomial factorization in \(\mathbb Z[\sqrt5]\). Every resulting coefficient is displayed in `theta_uniform_hitting_certificate.json`, with a complete channel/mark index. There are 113 distinct primitive coefficient lists and 1581 stored integer pairs. This is an exact finite algebraic, computer-assisted certificate. It is not based on sampled fields, floating-point signs, or a time expansion. The coefficient identities require independent verification before adoption; the author-side generator and normalization checks are not independent review.

## 2. The forest reduction and the original Gram cone

For this section only, let a finite ferromagnetic graph have a vertex \(a\) whose deletion leaves a forest \(T\). Every original root component \(C\) considered here contains \(a\). If \(j,k\ne a\) lie in the same component of \(T\), let \(P_{jk}\) be their unique tree path and put
\[
 r_{jk}=\prod_{e\in P_{jk}}\tanh J_e,
 \qquad r_{jj}=1.
\]
If the vertices lie in different forest components, or either vertex equals \(a\), set \(r_{jk}=0\) and omit the associated hitting mark.

On a zero-field tree, the root spin is uniform and the edge products are independent with means \(\tanh J_e\). Therefore a surviving correlation is the product along its unique path. On an induced subforest it is zero if an endpoint is deleted or if that path is interrupted. With the required zero extension on deleted vertices, this proves exactly
\[
 G^{V\setminus C}_{jk}
 =r_{jk}\mathbf1_{\{C\cap P_{jk}=\varnothing\}},
 \qquad
 b_C(j,k):=G_{jk}-G^{V\setminus C}_{jk}
 =c_{jk}+r_{jk}\phi_{P_{jk}}(C),
 \tag{THS4}
\]
where \(c_{jk}=G_{jk}-r_{jk}\ge0\). The last sign is the finite zero-field ferromagnetic domain comparison used in the inherited MCC interface. For a root entry or vertices in two different connected components of the forest, THS4 simply reads \(b_C(j,k)=G_{jk}\). For a diagonal off the root it reads exactly \(b_C(j,j)=\mathbf1_{\{j\in C\}}\).

In THS1 the forest is the seven-point path
\(1-2-3-4-5-6-7\) with the additional leaf \(4-8\). Thus it is a tree, and there are \(8\cdot9/2=36\) unordered paths, with singletons included. Here \(r_{jk}=5^{-\operatorname{dist}_T(j,k)/2}\).

Retain the original nonnegative rates and matrices
\[
 B_C(j,k)=\sqrt{q_jq_k}\,b_C(j,k),\qquad
 g(C,D)=\sum_{j,k\in V}q_jq_k b_C(j,k)b_D(j,k).
\]
For every fixed supported \(D\), the extension supplied by root is the fully ordered identity
\[
 \begin{split}
 g(C,D)
 &=\gamma_D+
   \sum_{\substack{j,k\ne a\\j,k\text{ in the same }T\text{ component}}}
     q_jq_k b_D(j,k)r_{jk}\phi_{P_{jk}}(C),\\
 \gamma_D&=\sum_{j,k\in V}q_jq_k b_D(j,k)c_{jk}\ge0.
 \end{split}
 \tag{THS5}
\]
Every coefficient is nonnegative. The sums retain both orders of each off-diagonal pair and all repeated labels. The root row, root column, and root diagonal are included in \(\gamma_D\); when \(q_a>0\), its root-diagonal contribution is \(q_a^2>0\). This is entrywise positivity. No positive-semidefinite order for \(B_C\) is used.

THS4–5 are a structural reduction on any graph whose specified root deletion is a forest. Curvature positivity still needs a proof for its hitting marks. The coefficient certificate below proves that positivity only for THS1–2 and update \(i=8\).

Products of two hitting marks are not included by this argument. For example,
\(\phi_P\phi_{P'}=\phi_P+\phi_{P'}-\phi_{P\cup P'}\)
has a negative coefficient in its coverage expression. Thus no mass product, deletion product, or all-increasing-mark extension is inferred from the positive cone.

## 3. Original component law and the cleared curvature polynomial

Use the normalized partition
\[
 Z_D(h)=2^{-|D|}\sum_{\sigma_D}
 e^{\sum_{e\subset D}J_0\sigma_e+\sum_{v\in D}h_v\sigma_v},
 \qquad Z_\varnothing=1.
\]
For original endpoints \(x,a\), let \(W_{xa}(C)\) be the raw source-plus-vacuum two-current weight, with both marked endpoints in \(C\), and the complete union connected on every vertex of \(C\). Repeated endpoints cancel their parity source but retain the marked root. More explicitly,
\[
 Q_{xa}(C)=\frac{W_{xa}(C)Z_{V\setminus C}(0)^2}
                 {G_{xa}Z_V(0)^2},\qquad
 R_C(h)=\frac{Z_{V\setminus C}(h)/Z_{V\setminus C}(0)}
               {Z_V(h)/Z_V(0)}.
\]
Here \(G_{xa}=E_0\sigma_x\sigma_a\), \(m_i=E_h\sigma_i\), and \(m_i^C\) is the induced-complement mean extended by zero when \(i\in C\). The original component partition decomposition makes \(Q_{xa}\) a probability measure. Consequently
\[
 Q_{xa}(C)R_C(h)^2
 =\frac{W_{xa}(C)Z_{V\setminus C}(h)^2}
        {G_{xa}Z_V(h)^2}.
 \tag{THS6}
\]
Every \(G_{xa}>0\) on this connected positive-coupling graph. Neither an exterior partition factor nor the original endpoint normalizer is discarded.

Put
\[
 \lambda=e^{J_0}=\frac{1+\sqrt5}{2},\qquad
 X=e^{2H}>0,\qquad z=e^{2s}>0.
\]
For every induced set \(D\), define the exact polynomial
\[
 P_D(X,z)=2^{-|D|}\sum_{\sigma_D}
 \lambda^{\sum_{e\subset D}\sigma_e}
 X^{\#\{v\in D\cap K:\sigma_v=+1\}}
 z^{\mathbf1_{\{i\in D,\sigma_i=+1\}}}.
 \tag{THS7}
\]
Thus \(Z_D=e^{-H|D\cap K|-s\mathbf1_{\{i\in D\}}}P_D\). Write
\(P_V=A+zB\). If \(i\notin C\), write \(P_{V\setminus C}=a_C+zb_C\); if \(i\in C\), write that exterior polynomial simply as \(P_{V\setminus C}(X)\). All these polynomials have positive values at \(X,z>0\). The symbols \(a_C,b_C\) in this section are polynomial half-partitions, and are distinct from the matrix entry \(b_C(j,k)\) in Section 2.

For any fixed mark \(\phi\), set \(c(C)=|C\cap K|\) and
\[
 \begin{split}
 L_{x,\phi}(X)
 ={}&\sum_{C\ni a,i}
 W_{xa}(C)\phi(C)X^{c(C)}
          A(X)B(X)P_{V\setminus C}(X)^2\\
 &-\sum_{\substack{C\ni a\\i\notin C}}
 W_{xa}(C)\phi(C)X^{c(C)}
          \{a_C(X)B(X)-b_C(X)A(X)\}^2.
 \end{split}
 \tag{THS8}
\]
All sets missing \(x\) have zero raw weight. Direct substitution gives the exact identity
\[
 \boxed{\quad
 \mathcal G_{xa,i}^{\phi}(H\mathbf1_K,s)
 =\frac{4z^2}{G_{xa}\{A(X)+zB(X)\}^4}
       L_{x,\phi}(X).
 \quad}
 \tag{THS9}
\]
To check the two signs and the powers, if \(i\in C\), then
\(Z_{V\setminus C}^2/Z_V^2=X^{c(C)}zP_{V\setminus C}^2/(A+zB)^2\), while
\(1-m_i^2=4zAB/(A+zB)^2\). If \(i\notin C\), then
\[
 m_i-m_i^C
 =\frac{2z(a_CB-b_CA)}{(A+zB)(a_C+zb_C)}.
\]
The exterior half-partition denominator cancels only against its displayed exterior square. These substitutions prove THS8–9 without a Taylor expansion. In particular the sign is independent of the finite updated field \(s\).

## 4. Exact connected-current coefficients

Fix a connected total current on a vertex set \(C\), with \(M\) distinguishable edge copies. The number of red/blue colorings with prescribed even red boundary is \(2^{M-|C|+1}\): color the non-tree copies freely, then solve the tree-edge parity constraints. Consequently the original two-current complete-connected weight is
\[
 W_{xa}(C)
 =2^{1-|C|}
   \sum_{\substack{\partial m=\{x\}\triangle\{a\}\\
                    m\text{ connected on }C}}w_{2J_0}(m).
 \tag{THS10}
\]
For a repeated endpoint, the marked singleton remains and gives \(W_{aa}(\{a\})=1\). The coloring count is applied only to a connected total support.

Each total-current edge can now be summed exactly into three states: absent, positive even, or odd. At the specified coupling,
\[
 \sum_{m_e\text{ odd}}\frac{(2J_0)^{m_e}}{m_e!}
 =\frac{\sqrt5}{2},\qquad
 \sum_{m_e\ge2\text{ even}}\frac{(2J_0)^{m_e}}{m_e!}
 =\frac12.
\]
Let \(S\) be its occupied support and \(O\subseteq S\) its odd edges. The support must be connected on \(C\), and \(\partial O=\{x\}\triangle\{a\}\). Therefore
\[
 W_{xa}(C)
 =\sum_{(S,O)}2^{1-|C|-|S|}(\sqrt5)^{|O|}.
 \tag{THS11}
\]
This is an exact sum of the infinite current occupancies, not a current truncation.

The bipartition is \(\{0,2,4,6\}\cup\{1,3,5,7,8\}\). Thus
\(|O|\equiv\epsilon(x)\pmod2\), where \(\epsilon(x)=0\) on the first part and 1 on the second. Since \(|C|\le9\) and \(|S|\le10\),
\[
 \overline W_{xa}(C)
 :=\frac{2^{18}}{(\sqrt5)^{\epsilon(x)}}W_{xa}(C)
 =\sum_{(S,O)}2^{19-|C|-|S|}
                       5^{(|O|-\epsilon(x))/2}
 \in\mathbb Z_{\ge0}.
 \tag{THS12}
\]
Equation THS12 specifies every weight by at most \(3^{10}\) edge-state choices. It includes all source endpoints, and every nonzero summand has a nonnegative integer exponent. The values \(W_{aa}(K)=321/16384\) and \(W_{aa}(V)=1381/65536\) agree with the independently frozen TMC formulas; they are normalization checks, not substitutes for the other weights.

## 5. Integer partition scaling and the reciprocal variable

Every integer power of \(\lambda\) has the form
\(\lambda^k=(u_k+v_k\sqrt5)/2\) with integers \(u_k,v_k\). Starting from \((u_0,v_0)=(2,0)\), the positive and negative recurrences are
\[
 (u_{k+1},v_{k+1})
 =\left(\frac{u_k+5v_k}{2},\frac{u_k+v_k}{2}\right),
 \quad
 (u_{k-1},v_{k-1})
 =\left(\frac{-u_k+5v_k}{2},\frac{u_k-v_k}{2}\right).
 \tag{THS13}
\]
For this graph only \(-10\le k\le10\) are needed. Define \(\overline P_D=2^{10}P_D\), and scale each half-partition by the same factor. A spin term in THS7 then contributes the integer pair
\(2^{9-|D|}(u_k,v_k)\) to its indicated monomial. Hence every scaled partition coefficient belongs to \(\mathbb Z[\sqrt5]\).

Each term of THS8 contains four partition factors. Replacing its current weight and all partition factors by the scaled ones gives
\[
 \overline L_{x,\phi}(X)
 =\frac{2^{58}}{(\sqrt5)^{\epsilon(x)}}L_{x,\phi}(X)
 \in\mathbb Z[\sqrt5][X].
 \tag{THS14}
\]
The exponent 58 is \(18+4\cdot10\). It is common to every component and every source placement.

Global spin flip in each partition gives the reciprocal identity
\[
 \overline L(X)=X^{32}\overline L(X^{-1}).
 \tag{THS15}
\]
For example, an exterior with \(d=8-c(C)\) cycle vertices has its half-partitions interchanged after multiplication by \(X^d\). The full half-partitions are interchanged after multiplication by \(X^8\). The squared difference in the second line of THS8 is therefore reciprocal of degree \(2d+16\); the factor \(X^{c(C)}\) centers it at degree 16. The first line has the same center. Since every component contains \(a\in K\), the extreme degrees 0 and 32 vanish.

Put
\[
 Y=X+X^{-1}-2=4\sinh^2H\ge0.
\]
It follows that there is a unique polynomial \(F_{x,\phi}\) of degree at most 15 such that
\[
 \overline L_{x,\phi}(X)=X^{16}F_{x,\phi}(Y).
 \tag{THS16}
\]
There is an entirely integer conversion: if \(\overline L=\sum_{k=0}^{32}\ell_kX^k\), set \(T_0=2\), \(T_1=Y+2\),
\(T_{n+1}=(Y+2)T_n-T_{n-1}\). Then
\[
 F_{x,\phi}(Y)=\ell_{16}+\sum_{n=1}^{15}\ell_{16+n}T_n(Y).
 \tag{THS17}
\]
No approximation to \(\sqrt5\), \(H\), or the updated field occurs in this conversion.

## 6. The complete nonnegative coefficient certificate

The attached `theta_uniform_hitting_certificate.json` contains the following exact data and interpretation.

- `channel_mark_index` has one row for each \(x=0,\ldots,8\) and each constant/path mark. A null path denotes the constant mark. A pair \([j,k]\), \(1\le j\le k\le8\), denotes the unique path of \(T\).
- Each index row gives \(\epsilon(x)\), a positive integer content \(c_{x,P}\), and a coefficient-list index. The list contains the ascending powers of a primitive polynomial \(f\), with each integer pair \((A_n,B_n)\) meaning \(A_n+B_n\sqrt5\).
- The exact identity supplied by each row is
\[
 \frac{2^{58}}{(\sqrt5)^{\epsilon(x)}}L_{x,\phi_P}(X)
 =c_{x,P}X^{16}\sum_{n=0}^{d_{x,P}}
           (A_n+B_n\sqrt5)Y^n.
 \tag{THS18}
\]
- Every displayed \(A_n\) is strictly positive; every \(B_n\) is nonnegative; and \(B_0=0\). The lists have no hidden trailing coefficients. The full table contains 113 distinct lists, comprising 1581 integer pairs. Indexing equal primitive lists only removes duplication; it does not omit any of the 333 channel/mark identities.

For convenient inspection, these are the rowwise statistics of the explicit lists, with positive integer content divided out. They summarize the data; the complete identities and coefficients remain in the attachment.

| Source endpoint | Marks | Degree range | Coefficient pairs with multiplicity | Minimum \(A_n\) | Minimum \(A_0\) |
|---|---:|---:|---:|---:|---:|
| \(a=0\) | 37 | 12–15 | 549 | 39603 | 21970453050 |
| \(u_1=1\) | 37 | 11–14 | 515 | 15127 | 5221790550 |
| \(u_2=2\) | 37 | 10–13 | 480 | 15127 | 1872058050 |
| \(u_3=3\) | 37 | 11–13 | 508 | 11556 | 1202111550 |
| \(b=4\) | 37 | 12–14 | 541 | 30254 | 5340611250 |
| \(v_3=5\) | 37 | 11–13 | 508 | 11556 | 1202111550 |
| \(v_2=6\) | 37 | 10–13 | 480 | 15127 | 1872058050 |
| \(v_1=7\) | 37 | 11–14 | 515 | 15127 | 5221790550 |
| \(i=8\) | 37 | 13–15 | 558 | 39603 | 16021833750 |

Every row has minimum \(B_n=0\). Since \(Y\ge0\), \(c_{x,P}>0\), and \(X>0\), THS18 gives \(L_{x,\phi_P}(X)>0\). The strictly positive prefactor in THS9 proves THS3 for every real \(H,s\).

### 6.1 A complete representative diagonal-entry factorization

For repeated root \(x=a=0\) and singleton \(P=\{u_1\}=\{1\}\), the content in THS18 is \(2^{23}\), and
\[
 L_{0,\{1\}}(X)=2^{-35}X^{16}
       \sum_{n=0}^{13}(A_n+B_n\sqrt5)Y^n.
 \tag{THS19}
\]
Here the entire coefficient list is:

| \(n\) | \(A_n\) | \(B_n\) |
|---:|---:|---:|
| 0 | 47276734050 | 0 |
| 1 | 155340974880 | 43462956420 |
| 2 | 332466153687 | 134319114261 |
| 3 | 492440157369 | 215509840629 |
| 4 | 512119712598 | 228000097962 |
| 5 | 384111329648 | 171623285046 |
| 6 | 212066884758 | 94822010980 |
| 7 | 87028194888 | 38918816914 |
| 8 | 26523534701 | 11861605141 |
| 9 | 5928415667 | 2651264723 |
| 10 | 944841127 | 422545699 |
| 11 | 101721677 | 45491315 |
| 12 | 6633810 | 2966730 |
| 13 | 198015 | 88555 |

This gives a strictly positive exact curvature for the genuine original diagonal mark \(B_C(u_1,u_1)=q_{u_1}\mathbf1_{\{u_1\in C\}}\), when \(q_{u_1}>0\). The mark is fixed throughout the coordinate update. The other 332 cases have the same explicit finite format in the attached certificate.

## 7. Source mixture, fixed matrix entries, and the retained boundary

For any fixed nonnegative source \(w\not\equiv0\), \(F_a=\sum_xw_xG_{xa}>0\), and the original source law is
\[
 Q_a=\sum_x\frac{w_xG_{xa}}{F_a}Q_{xa}.
 \tag{THS20}
\]
These are field-independent nonnegative mixture weights summing to one. All endpoint terms use the same actual full-model mean \(m_i\). Thus THS3 passes to the original full-source root law without omitting a source site or the repeated endpoint.

Curvature is linear in its fixed mark. Applying THS4 and then THS5 proves the stated entry and fixed-\(D\) Gram signs. In particular the strictly positive full source and original rates used in TMC can be kept as they are. The rate adaptation and the true operator cap are not used to prove this local coordinate sign, and are not recalibrated.

At a field in THS2, one may also multiply a fixed-\(D\) Gram sign by the original nonnegative factor \(Q_a(D)R_D(h)^2\) and sum over \(D\). This gives the corresponding fixed-root, single-coordinate, same-field pair inequality. The mark is differentiated before that multiplication; a field-dependent \(R_D^2\) is never inserted into a supposedly fixed mark.

There is no full actual-output statement here. The actual experiment has nine physical field coordinates, and the equal-cycle-field slice supplies neither the signs at their independent values nor the signs for all updated coordinates or all roots. No integral under the actual Gaussian-mixture output law is evaluated. The original two-component factors \(R_C^2R_D^2\), original \(N_{CD}\), common output, and density denominator \(p_t^3\) would all still be required in any later actual-average argument. No \(\Pi_0\) average, mass-product curvature, moving deletion matrix, or posterior fourth-tensor upper is paid by THS3.

## 8. Verification procedure and author-side checks

The complete finite identity verification is specified by THS7–8 and THS10–18. It consists of these exact operations:

1. Sum the three-state occupied-edge choices in THS12, retaining the connected support and endpoint parity conditions. This gives nonnegative integer \(\overline W_{xa}(C)\).
2. Sum the at most \(2^9\) spin choices for each induced set in THS7, using THS13 and the common partition scaling. Separate the updated spin to obtain the half-partitions.
3. Form THS8 with the scaled objects, without dropping either negative square or any component. Sum once for the constant mark and once for each of the 36 path marks, in every one of the nine endpoint channels.
4. Use THS17 to convert the reciprocal polynomial, divide its positive integer content, and compare every remaining integer pair with the attached coefficient list and every channel row with its attached index. All divisions by a content are exact.

The script `theta_uniform_hitting_algebra.py` performs these integer operations and writes the complete coefficient data. The current helper sums parities rather than truncating current occupancies. Every Python invocation used `uv run`. All created files remain inside the new `matrix_mark_research` directory; no existing research or canonical file was changed.

A separate author normalization check evaluated the literal positive coefficient table and compared it with direct physical spin sums of THS6 and the deleted means, at \((H,s)=(0.37,-0.29)\) and \((-0.41,0.31)\). All 333 channel/mark values agreed to relative floating-point error below \(3\cdot10^{-15}\). The constant-mark values were also compared with the independently available physical covariance identity
\[
 G_{xa}\mathcal G_{xa,i}^{1}
 =\operatorname{Cov}_h(\sigma_x,\sigma_i)
  \operatorname{Cov}_h(\sigma_a,\sigma_i),
\]
with relative error below \(2\cdot10^{-14}\). These comparisons check scale and normalization. They are not the proof of an all-field sign.

Earlier broad floating-point field probes were used only to select the route. In strong fields, subtractive reconstruction of \(W\) and nearly zero deleted diagonal entries produced false negative signs. The final diagnostic uses THS12's exact positive coefficients and THS4's exact diagonal/hitting structure; its remaining tiny negative residual also occurs for the already proved constant mark and is numerical cancellation. No such residual is presented as a counterexample. The source ledger records the actual file intake, program roles, and review boundary.

The integer coefficient certificate and this manuscript form one author candidate. An independent reviewer must verify their actual full bytes and all finite identities before any adoption. The present note adds no review vote to TMC, MCC, RP, or another predecessor, and it makes no infinite-volume, full-record, fixed-scale, or original three-dimensional passage.
