# Independent verification: six-matching avoidance and the six-cycle envelope

Date: 2026-10-07. Unit: Ising 3.3.3. Reviewer: audit_old_unit. This scratch note independently checks the root-proposed six-label min–max argument and its continuum/grid integrability interface. The current-mixing investigator is separately deriving a labelled sixth-order Ising kernel bound and its mask-operator applications. Those further claims are not assumed or certified by this note.

**Verdict.** The proposed combinatorial inequality is correct:
\[
 \left(\min_e\sum_{M:\,e\notin M}w_M\right)^2
 \le144\!\!\sum_{\{M,N\}:\,M\cap N=\varnothing}w_Mw_N .
 \tag{SE1}
\]
The sum in SE1 is over unordered pairs. For ordered pairs the constant \(72\) suffices, so \(144\) is safe under either convention. The min–max proof applies to arbitrary nonnegative matching weights, not only weights factored over edges.

When \(w_M=\prod_{\{i,j\}\in M}g_{ij}\), every product on the right is a simple six-cycle product. For \(g_{ij}=(a+|x_i-x_j|_\infty)^{-p}\), the right side has an integrable bound on a fixed compact plane region, independent of \(a>0\), provided \(0<p<5/3\). The same bound applies to the standard cellwise-constant lattice extension. It gives quantitative small-diagonal uniform integrability, including vanishing full-volume mass of tuples with repeated lattice sites as \(a\downarrow0\).

This is a statement about six-variable volume kernels. It does not by itself give a bound for a mask Gram operator, a restriction to a collision stratum with another normalization, or a labelled Ising cumulant with repetitions. Such applications require their own identities and coefficient accounting.

## 1. Objects and counting conventions

Let the formal label set be \([6]=\{1,\ldots,6\}\), with complete graph edge set \(\mathcal E\). A perfect matching \(M\) is a set of three disjoint unordered edges covering every label. Let \(\mathcal M\) be all perfect matchings.

There are
\[
 |\mathcal M|=5\cdot3\cdot1=15
\]
matchings. A fixed edge belongs to exactly three matchings, because the other four labels have three perfect matchings. Thus twelve matchings avoid any given edge.

Initially assign an arbitrary finite weight \(w_M\ge0\) to every \(M\in\mathcal M\). Define
\[
 F(w)=\min_{e\in\mathcal E}
                 \sum_{M:\,e\notin M}w_M,\qquad
 t(w)=\min_{e\in\mathcal E}
                 \max_{M:\,e\notin M}w_M .
 \tag{SE2}
\]
Every maximum ranges over exactly twelve elements, so it is well defined. The weights need not arise from a common edge array for the combinatorial argument.

Let
\[
 D_{\rm un}(w)
 =\sum_{\substack{\{M,N\}\subset\mathcal M\\M\cap N=\varnothing}}w_Mw_N,
 \qquad
 D_{\rm ord}(w)
 =\sum_{\substack{(M,N)\in\mathcal M^2\\M\cap N=\varnothing}}w_Mw_N .
 \tag{SE3}
\]
A matching does not qualify as disjoint from itself; consequently
\(D_{\rm ord}=2D_{\rm un}\).

The word “edge” here refers to formal labels. It does not require that six later spatial locations are distinct.

## 2. Intersecting matching families on six labels

**Lemma.** Every nonempty family \(\mathcal A\subset\mathcal M\) whose members pairwise share an edge has a common edge.

For a one-element family this is immediate. Otherwise take distinct \(M,N\in\mathcal A\). They share exactly one edge: if they shared two edges, the last two labels would force the same third edge and they would be identical.

Relabel the common edge as \(\{1,2\}\). After relabelling the remaining four vertices,
\[
 M=\{12,34,56\},\qquad N=\{12,35,46\}.
\]
Suppose a third perfect matching \(P\) avoids \(12\). To intersect both \(M\) and \(N\), it must contain an edge from each of
\[
 \{34,56\},\qquad\{35,46\}.
\]
Every edge in the first set meets every edge in the second set at a vertex. Thus no perfect matching can contain such a pair. This contradicts the assumed pairwise intersection. Every \(P\in\mathcal A\) therefore contains \(12\), proving the lemma.

The assertion is specific to the six-label matching geometry used here. It is not inferred from a general assertion that arbitrary pairwise-intersecting set systems have a common element.

**Contrapositive.** A nonempty matching family with no edge common to all its members contains two matchings with no common edge.

## 3. The threshold argument and the constant

Choose \(e_*\) attaining the outer minimum in the definition of \(t\). The twelve matching weights avoiding \(e_*\) are all at most \(t\). Therefore
\[
 F(w)\le \sum_{M:\,e_*\notin M}w_M\le12t.
 \tag{SE4}
\]

Consider the threshold family
\[
 \mathcal A_t=\{M\in\mathcal M:\ w_M\ge t\}.
\]
For every edge \(e\), the maximum over matchings avoiding \(e\) is at least \(t\). Since the family is finite, some such matching attains a weight at least \(t\). Therefore no edge belongs to every member of \(\mathcal A_t\). This family is nonempty, including when \(t=0\).

By the preceding contrapositive there exist \(M,N\in\mathcal A_t\) with \(M\cap N=\varnothing\). Hence
\[
 D_{\rm un}(w)\ge w_Mw_N\ge t^2.
\]
Together with SE4,
\[
 \boxed{\;
 F(w)^2\le144\,D_{\rm un}(w)
          =72\,D_{\rm ord}(w).\;}
 \tag{SE5}
\]
This also handles \(t=0\): SE4 already gives \(F=0\). No division by a possibly zero matching weight is used. The constants here are sufficient; optimality of \(144\) is not claimed.

Thus the proposed constant \(144\) is correct with the unordered interpretation. It is conservative if the sum is ordered.

## 4. Factorization into exactly sixty simple six-cycles

Now let \(g_{ij}=g_{ji}\ge0\), \(i\ne j\), be finite edge weights, and set
\[
 w_M=\prod_{\{i,j\}\in M}g_{ij}.
\]

For \(M\cap N=\varnothing\), the simple graph \(M\cup N\) has degree two at every vertex. Its edges alternate between \(M\) and \(N\) around each component, so each component is an even cycle. There are no two-cycles, since that would require a common matching edge or parallel copies. A disjoint union of two cycles of length at least four cannot fit into six vertices. Therefore \(M\cup N\) is one simple six-cycle.

Conversely, any simple six-cycle on the six labelled vertices has a unique unordered decomposition into its two alternating perfect matchings. The number of unoriented labelled six-cycles is
\[
 \frac{(6-1)!}{2}=60.
\]
As another count, each fixed matching has eight disjoint partners: six of its fourteen distinct alternatives share exactly one edge with it, two alternatives for each of its three edges. Thus \(15\cdot8/2=60\).

Let \(\mathcal C_6\) be this set of sixty unoriented cycles. The identity is exact:
\[
 D_{\rm un}(w)=\sum_{C\in\mathcal C_6}
                 \prod_{\{i,j\}\in E(C)}g_{ij}.
\]
Consequently
\[
 \boxed{\;
 F(g)^2
 \le144\sum_{C\in\mathcal C_6}
                   \prod_{\{i,j\}\in E(C)}g_{ij}.\;}
 \tag{SE6}
\]
Each right-hand term has six distinct formal edges, each to the first power. That absence of a doubled matching edge is what improves the square-integrability test.

## 5. A pointwise justified six-fold Young estimate

Let \(K\subset\mathbb R^2\) be bounded and measurable. Use the infinity norm for an exact later grid comparison; Euclidean norms give the same exponents with fixed comparison constants. Fix \(D>\operatorname{diam}_\infty K\), and write
\[
 k_{p,D}(u)=|u|_\infty^{-p}\,
                     \mathbf1_{\{0<|u|_\infty\le D\}}.
\]
Its value at zero can be assigned arbitrarily; all integrations are with respect to Lebesgue measure. For \(0<p<5/3\),
\[
 k_{p,D}\in L^{6/5}(\mathbb R^2),\qquad
 \|k_{p,D}\|_{6/5}^{6/5}
 =8\int_0^D r^{1-6p/5}\,dr<\infty.
 \tag{SE7}
\]
The constant \(8r\) is the derivative of the infinity-norm ball area \(4r^2\).

For one six-cycle, relabel it as \(1,2,3,4,5,6,1\). Positivity permits fixing \(x_1\in K\) and extending the other five integrations from \(K\) to all of \(\mathbb R^2\). The cycle integral is at most
\[
 |K|\,J,\qquad
 J=\int_{(\mathbb R^2)^5}
  k(x_2)k(x_3-x_2)k(x_4-x_3)
  k(x_5-x_4)k(x_6-x_5)k(-x_6)
  \,dx_2\cdots dx_6 .
 \tag{SE8}
\]
The translation by \(x_1\) has been made in this formula.

One should not merely invoke an essential \(L^\infty\) bound and then evaluate an undefined representative of \(k^{*6}\) at zero. A direct three-plus-three argument removes that issue. Young's inequality gives
\[
 \|k*k\|_{3/2}\le\|k\|_{6/5}^2,\qquad
 \|k^{*3}\|_2\le\|k\|_{6/5}^3.
\]
Tonelli's theorem groups the two three-edge paths in SE8:
\[
 J=\int_{\mathbb R^2}k^{*3}(u)k^{*3}(-u)\,du
 \le\|k^{*3}\|_2^2
 \le\|k\|_{6/5}^6 .
 \tag{SE9}
\]
Since \(k\) is even, the middle expression is exactly
\(\|k^{*3}\|_2^2\). The \(L^2\) convolution also supplies a bounded continuous representative for the six-fold convolution, but SE9 already proves the needed pointwise integral is finite.

We have established, for every \(C\in\mathcal C_6\),
\[
 \int_{K^6}
       \prod_{\{i,j\}\in E(C)}|x_i-x_j|_\infty^{-p}
       \,d\mathbf x
 \le |K|\,\|k_{p,D}\|_{6/5}^6<\infty.
 \tag{SE10}
\]
All multiple integrals above are nonnegative, so no interchange relies on unproved absolute integrability.

## 6. Uniform \(L^2\), stronger \(L^{2q}\), and small diagonals

For \(a>0\), define
\[
 g^a_{ij}(\mathbf x)
       =(a+|x_i-x_j|_\infty)^{-p},\qquad
 F_a(\mathbf x)=F(g^a(\mathbf x)).
\]
For almost every \(\mathbf x\in K^6\), all labels are at distinct spatial locations. Each regularized edge is then at most its unregularized counterpart. SE6 gives the independent majorant
\[
 F_a(\mathbf x)^2\le H_p(\mathbf x),\qquad
 H_p(\mathbf x)
 =144\sum_{C\in\mathcal C_6}
           \prod_{\{i,j\}\in E(C)}|x_i-x_j|_\infty^{-p}.
 \tag{SE11}
\]
By SE10, \(H_p\in L^1(K^6)\). This proves both a uniform \(L^2\) bound on \(F_a\) and uniform integrability of \(F_a^2\). The latter follows from domination, not merely from boundedness in \(L^1\).

There is also a useful quantitative strengthening. If
\[
 q>1,\qquad pq<5/3,
 \tag{SE12}
\]
then
\[
 H_p^q
 \le144^q60^{q-1}
       \sum_{C\in\mathcal C_6}
              \prod_{\{i,j\}\in E(C)}|x_i-x_j|_\infty^{-pq}.
\]
Apply SE10 with exponent \(pq\) to obtain
\[
 \|H_p\|_{L^q(K^6)}<\infty,\qquad
 \sup_{a>0}\|F_a\|_{L^{2q}(K^6)}<\infty.
 \tag{SE13}
\]

Let the union of all pairwise small diagonals be
\[
 \mathcal D_\delta
 =\{\mathbf x\in K^6:
             \min_{i<j}|x_i-x_j|_\infty\le\delta\}.
\]
For any fixed pair, integrate one point over \(K\), the second over its infinity-norm \(\delta\)-ball, and the other four freely. The union bound gives
\[
 |\mathcal D_\delta|\le60\,|K|^5\delta^2.
\]
Hölder and SE13 imply
\[
 \sup_{a>0}\int_{\mathcal D_\delta}F_a(\mathbf x)^2\,d\mathbf x
 \le C_{K,p,q}\delta^{\,2(1-1/q)}.
 \tag{SE14}
\]
Thus for every
\[
 0<\eta<2-\frac{6p}{5}
\]
one can choose \(q>1\) satisfying SE12 and \(2(1-1/q)=\eta\), and write the right side as \(C_{K,p,\eta}\delta^\eta\). This exponent is only a convenient bound, not claimed sharp for the pairwise diagonal.

If \(F_a\) or another kernel controlled by SE11 has a pointwise off-diagonal limit, the common integrable square majorant gives strong \(L^2(K^6)\) convergence by dominated convergence, provided that pointwise limit is separately established. The combinatorial lemma alone does not establish such a limit for an Ising kernel.

## 7. Exact cellwise extension for a real lattice spacing

Let \(0<a\le1\), and use the half-open cells
\[
 Q_{a,z}=az+[0,a)^2,\qquad z\in\mathbb Z^2,
\]
with the coordinatewise floor map
\[
 \pi_a(x)=a\lfloor x/a\rfloor.
\]
For every \(x,y\in\mathbb R^2\),
\[
 |x-y|_\infty
 \le|\pi_a(x)-\pi_a(y)|_\infty+a.
 \tag{SE15}
\]
Indeed, in each coordinate the difference of the two fractional parts has magnitude less than one. Therefore, for \(x\ne y\),
\[
 (a+|\pi_a(x)-\pi_a(y)|_\infty)^{-p}
 \le|x-y|_\infty^{-p}.
 \tag{SE16}
\]
There is no extra norm constant in this infinity-norm/floor-cell convention. For another norm or uniformly bounded-diameter cells, the analogous inequality holds with a fixed constant independent of \(a\).

Define the cellwise extension
\[
 \widetilde F_a(x_1,\ldots,x_6)
 =F\!\left(
      (a+|\pi_a(x_i)-\pi_a(x_j)|_\infty)^{-p}
       \right).
\]
SE6 and SE16 give
\[
 \widetilde F_a^2\le H_p
 \quad\hbox{almost everywhere on every fixed compact region}.
 \tag{SE17}
\]
The statement includes cells whose different formal labels map to the same lattice site. Their regularized edge weight is \(a^{-p}\), while their continuum coordinates satisfy \(|x_i-x_j|_\infty<a\), which is consistent with SE16.

For a bounded lattice selection \(K\), put
\[
 K_a=\bigcup_{\{z:\,az\in K\}}Q_{a,z}.
\]
For \(0<a\le1\), all these sets lie in a fixed bounded enlargement \(K^+\). The following quadrature identity is exact:
\[
 a^{12}
 \sum_{\substack{z_1,\ldots,z_6\in\mathbb Z^2\\az_i\in K}}
 F\!\left((a+|az_i-az_j|_\infty)^{-p}\right)^2
 =
 \int_{K_a^6}\widetilde F_a(\mathbf x)^2\,d\mathbf x.
 \tag{SE18}
\]
The factor is \(a^{12}\), since there are six independent plane cells of area \(a^2\). The same reasoning gives bounded \(L^{2q}\) quadrature norms whenever SE12 holds.

For the lattice near-diagonal selection
\[
 \min_{i<j}|az_i-az_j|_\infty\le\delta,
\]
the union of the selected six-cell products lies inside the continuum set
\(\mathcal D_{\delta+a}\) of \(K^+\), by SE15. Thus
\[
 \boxed{\;
 a^{12}
 \sum_{\substack{az_i\in K\\
          \min_{i<j}|az_i-az_j|_\infty\le\delta}}
 F\!\left((a+|az_i-az_j|_\infty)^{-p}\right)^2
 \le C_{K,p,\eta}(\delta+a)^\eta,\quad
 0<\eta<2-\frac{6p}{5}.\;}
 \tag{SE19}
\]
The correct lattice small-diagonal limit is
\[
 \lim_{\delta\downarrow0}\limsup_{a\downarrow0}
 a^{12}\sum_{\text{lattice near diagonal at }\delta}F_a^2=0.
 \tag{SE20}
\]
For \(a\le\delta\), SE19 is also at most \(C'\delta^\eta\). At exact repeated-site tuples, take \(\delta=0\); their full-volume quadrature contribution is \(O(a^\eta)\to0\).

It would be incorrect to replace SE19 by a uniform \(C\delta^\eta\) for all \(a>0\). At a fixed coarse mesh, the tuples with repeated lattice sites have positive quadrature mass even when \(\delta=0\). This is why both the mesh and the physical small-diagonal scale must remain visible.

## 8. Applying a lattice two-point upper bound, with no hidden label restriction

Suppose the actual lattice two-point function satisfies
\[
 G(z)\le C_G(1+|z|_\infty)^{-p}.
\]
For a fixed \(c>0\), define the rescaled labelled edge array
\[
 G^a_{ij}(\mathbf z)
       =c^2a^{-p}G(z_i-z_j).
\]
Then
\[
 G^a_{ij}(\mathbf z)
 \le c^2C_G(a+|az_i-az_j|_\infty)^{-p}.
 \tag{SE21}
\]
This also holds when \(z_i=z_j\), since \(G(0)=1\) and the constant can include the diagonal.

Every matching product has three factors, so the degree-three homogeneous function \(F\) is monotone in all its edge inputs and obeys the same envelope up to \((c^2C_G)^3\). Its square has a factor \((c^2C_G)^6\). Thus SE17–SE20 apply to \(F(G^a)\), with that fixed constant.

As a separate conditional interface, if a finite labelled sixth-order kernel \(U_6\) has already been proved to satisfy
\[
 |U_6(z_1,\ldots,z_6)|
 \le2\min_e\sum_{M:e\notin M}
                 \prod_{\{i,j\}\in M}G(z_i-z_j),
 \tag{SE22}
\]
including any label repetitions needed by the application, then
\[
 u_{6,a}=c^6a^{-3p}U_6,\qquad
 |u_{6,a}|^2
 \le576\sum_{C\in\mathcal C_6}
                 \prod_{\{i,j\}\in E(C)}G^a_{ij}.
 \tag{SE23}
\]
The constant \(576\) is \(4\cdot144\) with the unordered/six-cycle convention. All volume-kernel conclusions then follow. The proof of SE22 is a separate actual Ising input; this note does not replace it by an appeal to formal distinct-source switching at coincident sites.

Formal label repetition and physical point coincidence are different matters. The combinatorial graph always has six vertices labelled \(1,\ldots,6\); its matchings and cycles remain exactly those counted above. If two labels happen to represent one spin site, an Ising cumulant or current-source identity must still be justified in that labelled convention before SE22 can be invoked. Once such an inequality holds, the regularized edge array and cell extension already cover the coincidence.

## 9. Why a volume Hilbert–Schmidt estimate is not a mask Gram theorem

A six-variable \(L^2\) kernel on \(K^3\times K^3\) defines a bounded Hilbert–Schmidt operator from ordinary volume \(L^2(K^3)\) to itself. This conclusion is immediate from its volume norm and is the continuous function-space use supported by SE17–SE23.

A random sparse record Gram matrix can contain other pieces: coincident indices, lower-dimensional diagonal measures, probabilities of repeated mask indices, inverse probability factors, and coefficient spaces with a different normalization. None of these is determined by a six-variable volume \(L^2\) bound alone. SE19 controls a particular full-volume quadrature with factor \(a^{12}\). Any different factor must be included explicitly before taking a limit.

For a simple demonstration, on a bounded plane box consider
\[
 h_a(x,y)=
 \mathbf1_{\{\pi_a(x)=\pi_a(y)\}}.
\]
Its volume \(L^2(K^2)\) norm tends to zero: its squared norm is of order \(a^2\). Nevertheless the diagonal lattice quadrature
\[
 a^2\sum_{\{z:\,az\in K\}}h_a(az,az)
\]
tends to \(|K|\), for a fixed box \(K\). The diagonal has its own measure and normalization. Multiplying by harmless functions of four further variables gives the same distinction in a six-variable setting.

This example is only a logical obstruction to inferring diagonal or Gram convergence from volume convergence. It is not an Ising counterexample, and it does not refute a separately proved deterministic operator bound for the actual sparse-record Gram. The current-mixing investigator's overlap/operator analysis must be assessed on its own assumptions and estimates.

## 10. The endpoint \(p=5/3\) for the general envelope

The strict exponent condition is real for this particular general envelope; it is not solely an artifact of applying Young's inequality.

Assume \(K\) contains a plane box of positive side length. Restrict \(x_1\) to a smaller central box and let \(r\) be small. Among the other five points, select the annular region
\[
 r\le\max_{2\le i\le6}|x_i-x_1|_\infty<2r.
\]
Its relative volume is a positive constant times \(r^{10}\), and all six points lie in \(K\). Every pair distance is at most \(4r\). For \(a\le r\), every edge weight satisfies \(g^a_{ij}\ge(5r)^{-p}\), every matching weight is at least \((5r)^{-3p}\), and consequently
\[
 F_a\ge12(5r)^{-3p}.
\]
The contribution to \(\int F_a^2\) from this annular region is therefore at least
\[
 c_{K,p}r^{10-6p}.
 \tag{SE24}
\]
Take disjoint dyadic annuli with radii between a fixed small number and \(a\). At \(p=5/3\), each contributes a fixed positive amount, giving at least logarithmic divergence as \(a\downarrow0\). At \(p>5/3\), the smallest radii already give power divergence.

Thus one cannot strengthen the asserted uniform \(L^2\) theorem for all kernels \((a+|x-y|)^{-p}\) to \(p\ge5/3\). A special connected Ising kernel might have cancellations beyond the positive envelope; SE24 makes no assertion about that possibility or about the truth of the original critical conjecture.

## 11. Conclusion and scope of this verification

The root-proposed combinatorial step, its constant \(144\), and the reduction to sixty six-cycles all pass. Three-plus-three convolution makes the Young bound fully pointwise at the needed origin. The cellwise extension gives a common continuum majorant and a quantitative small-diagonal bound with the necessary \(\delta+a\) term.

The proof requires no numerical enumeration, implementation test, new critical exponent, or field-limit assumption. The only analytic condition for the generic plane envelope is \(0<p<5/3\); the intended Ising application retains its own two-point hypothesis and its separate labelled sixth-order inequality.

No peer or own-unit manuscript, frozen file, index, or forum item was changed. This note supplies the independent combinatorial and integrability interface only; it does not assert a random-mask Gram limit, a nonzero critical signal, or a solution of the original conformal-limit problem.


## 12. Publication context

This independent SE proof is archived in Ising 3.3.3 together with [NK](normal-ordered-kernel-notes.md) and its [complete non-author review](review-normal-ordered-kernel.md). The preceding 410-line text is the frozen audit, SHA256 7b2bdd4bff0f535dc8270e6d01b32fabd4403fae40762ccbc7b1912ced7d5c15, Git blob 0b9f0d0a99bc26c581e2642ce921d0bd70180e14. The root read it completely before adoption. Its conditional separation from the finite Ising cumulant bound and from mask collision normalization is retained. The complete NK review separately reconstructs those finite current and Schur inputs.
