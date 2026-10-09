# B17: the endpoint charge margin for an arbitrary two-position source

Unit: **Ising 3.3.6**. Author: **/root/b17_cactus**. Date: **2026-10-09 UTC**. Status: complete author manuscript, to be frozen with its source and execution record before a complete nonauthor review. Earlier mathematical manuscripts remain unchanged.

The coefficient-two retained margin is valid for every nonnegative source supported at at most two positions on an arbitrary finite positive cycle, with every vertex allowed to be observed:
\[
 \boxed{\mathcal E_I+D_0\le 2K.}
 \tag{CM1}
\]
The two complementary arc transmissions need not agree. This removes the positional balance hypothesis in B15 CB36–CB43. The new proof uses the endpoint charges of a geometric-mean potential for the actual overlap covariance. It does not require a sign estimate for the two-arc integral formula.

More generally, the same conclusion holds in any finite free zero-field pair ferromagnet whose full overlap precision is an M-matrix, provided the original source has at most two support positions. On a cactus, the accepted exact source compensation then gives CM1 whenever the **actual effective source on each cycle block** has at most two support positions. The number, arrangement, and length of those cycles are unrestricted. Observers have no port restriction.

The arbitrary-source compensated coefficient remains open. B16's positive physical counterexample has more than two source positions and is consistent with the result here. A retained-margin counterexample must have at least three effective source positions in some cycle block. No three-position counterexample is constructed or asserted.

## 1. Original model and normalization

Let \(H\) be a finite free zero-field Ising model with finite nonnegative pair couplings. Combine parallel pair interactions and delete zero-coupling edges when discussing its blocks. For a nonnegative source, retain
\[
 X=\sum_xw_x\sigma_x,\qquad C=EX^2,\qquad
 F_i=E(X\sigma_i),\qquad p_i=F_i^2,
\]
\[
 G_{ij}=E(\sigma_i\sigma_j),\qquad
 c_{ij}=G_{ij}^2,\qquad Q=c^{-1},
\]
\[
 K=\frac{3C^2-EX^4}{2},\qquad
 D_0=\sum_iw_iF_i^3,\qquad
 \mathcal E=p^TQp,
\]
\[
 \mathcal D=\mathcal E-D_0,\qquad
 \mathcal H=K-D_0.
 \tag{CM2}
\]
For a window \(I\), use \(\mathcal E_I=p_I^Tc_I^{-1}p_I\), with value zero for the empty window. Every \(F_i\), including those at observed sites, uses the complete original source. Finite couplings give full spin and overlap support, so each nonempty overlap covariance is SPD. All raw formulas include the zero source. Normalization is used only when \(C>0\), with \(\delta=K/C^2\).

The structural hypothesis for the matrix part is
\[
 Q_{ij}\le0\quad(i\ne j).
 \tag{CM3}
\]
The complete B13 CQ proof and its complete review establish this for every finite cactus. CM3 is an explicit assumption for a different finite graph; no such sign is claimed for the original critical cubic lattice.

The two source positions in Sections 2–3 are distinct vertices \(a,b\), and
\[
 X=\alpha\sigma_a+\gamma\sigma_b,
 \qquad \alpha,\gamma\ge0,\qquad g=G_{ab}\in[0,1).
 \tag{CM4}
\]
Distinct spins have correlation strictly below one because the original law has full support. If the two vertices lie in the same positive-edge component, \(g>0\). The zero-correlation case is handled below without dividing by \(g\).

## 2. Geometric mean and endpoint charge

Put
\[
 u_i=G_{ia},\qquad v_i=G_{ib},\qquad
 z_i=u_iv_i,\qquad h=Qz,\qquad
 \mathcal V=z^TQz.
 \tag{CM5}
\]
Here \(u^2=c_{\cdot a}\), \(v^2=c_{\cdot b}\), and the squares are componentwise. The letter \(v\) in this section denotes one response column; effective block weights in Section 4 carry a superscript.

The nonnegative charge of this geometric mean is the two-label case of CQ19. The stronger endpoint contribution is also present in CQ4 after polarization. The following argument reconstructs exactly the needed statement from \(Qc=I\).

Write \(A_{ij}=-Q_{ij}\ge0\) for \(j\ne i\). The two relevant columns of \(Qc=I\) give
\[
 \sum_{j\ne i}A_{ij}u_j^2=Q_{ii}u_i^2-\mathbf1_{\{i=a\}},
 \qquad
 \sum_{j\ne i}A_{ij}v_j^2=Q_{ii}v_i^2-\mathbf1_{\{i=b\}}.
 \tag{CM6}
\]
Both right sides are nonnegative. Weighted Cauchy–Schwarz, followed by dropping the nonnegative Kronecker subtractions, proves
\[
 \sum_{j\ne i}A_{ij}u_jv_j
 \le
 \sqrt{(Q_{ii}u_i^2-\mathbf1_{\{i=a\}})
        (Q_{ii}v_i^2-\mathbf1_{\{i=b\}})}
 \le Q_{ii}u_iv_i.
\]
Consequently \(h_i\ge0\) for every \(i\).

At \(i=a\), the same bound keeps its Kronecker term:
\[
 h_a\ge g\bigl[Q_{aa}-\sqrt{Q_{aa}(Q_{aa}-1)}\bigr]\ge\frac g2.
 \tag{CM7}
\]
Indeed CM6 implies \(Q_{aa}\ge1\), and for every finite \(x\ge1\),
\[
 x-\sqrt{x(x-1)}
 =\frac{1}{1+\sqrt{1-1/x}}>\frac12.
\]
The analogous estimate holds at \(b\). Thus
\[
 \boxed{h\ge0,\qquad h_a\ge g/2,\qquad h_b\ge g/2.}
 \tag{CM8}
\]
Both endpoint inequalities are strict if \(g>0\). This uses finite matrix entries, not a uniform lower eigenvalue or a bound on the number of observed vertices.

The pointwise arithmetic–geometric mean cap is
\[
 z_i\le m_i:=\frac{u_i^2+v_i^2}{2},
 \qquad m_i-z_i=\frac{(u_i-v_i)^2}{2}.
\]
Since \(Qc_{\cdot a}=e_a\) and \(Qc_{\cdot b}=e_b\),
\[
 h^Tm=\frac{z_a+z_b}{2}=g.
\]
It follows that the geometric-mean energy has the exact identity
\[
 \boxed{
 \mathcal V=g-\frac12\sum_i h_i(u_i-v_i)^2.}
 \tag{CM9}
\]
The two endpoint differences have squared value \((1-g)^2\). Keeping them and using CM8 gives
\[
 \mathcal V
 \le g-\frac g2(1-g)^2
 =g^2+\frac12g(1-g^2).
 \tag{CM10}
\]
Also \(\mathcal V\ge g^2\): the \(Q\)-norm of \(c_{\cdot a}\) is one and its \(Q\)-inner product with \(z\) is \(z_a=g\), so ordinary Cauchy–Schwarz gives this lower bound.

For an explicit remainder, set
\[
 \begin{aligned}
 B_{ab}:={}&(1-g)^2(h_a+h_b-g)\\
 &+\sum_{i\notin\{a,b\}}h_i(G_{ia}-G_{ib})^2\ge0.
 \end{aligned}
 \tag{CM11}
\]
Then CM9 is precisely
\[
 \boxed{\mathcal V-g^2
   =\frac12g(1-g^2)-\frac12B_{ab}.}
 \tag{CM12}
\]
For \(0<g<1\), CM7 gives \(B_{ab}>0\). If \(g=0\), CM9 and \(h\ge0\) imply \(\mathcal V\le0\); SPD forces \(z=0\), hence \(h=0\), \(B_{ab}=0\). This treats a disconnected source pair and any other zero-correlation case compatible with the stated matrix hypotheses.

The intermediate bound obtained by discarding the whole sum in CM9 is only \(\mathcal V\le g\). Retaining the two endpoint charges is the step that improves the later source coefficient from three to two.

## 3. Exact two-source compensation

Because the original source contains only the two signs in CM4, their actual zero-field law gives
\[
 \begin{aligned}
 K={}&\alpha^4+\gamma^4
  +4g(\alpha^3\gamma+\alpha\gamma^3)
  +6g^2\alpha^2\gamma^2,\\
 D_0={}&\alpha^4+\gamma^4
  +(3g+g^3)(\alpha^3\gamma+\alpha\gamma^3)
  +6g^2\alpha^2\gamma^2.
 \end{aligned}
 \tag{CM13}
\]
For example \(C=\alpha^2+\gamma^2+2g\alpha\gamma\), while \(EX^4=\alpha^4+\gamma^4+4g(\alpha^3\gamma+\alpha\gamma^3)+6\alpha^2\gamma^2\); substitution proves the first line. The second follows by expanding \(\alpha(\alpha+g\gamma)^3+\gamma(g\alpha+\gamma)^3\). No information about an ambient fourth moment with four distinct source positions is substituted.

The complete response square is
\[
 p=\alpha^2c_{\cdot a}+2\alpha\gamma z+\gamma^2c_{\cdot b}.
\]
The column inner products are
\[
 \|c_{\cdot a}\|_Q^2=\|c_{\cdot b}\|_Q^2=1,
 \quad \langle c_{\cdot a},c_{\cdot b}\rangle_Q=g^2,
 \quad \langle c_{\cdot a},z\rangle_Q
       =\langle c_{\cdot b},z\rangle_Q=g.
\]
Thus
\[
 \mathcal E=\alpha^4+\gamma^4
   +4g(\alpha^3\gamma+\alpha\gamma^3)
   +(2g^2+4\mathcal V)\alpha^2\gamma^2.
 \tag{CM14}
\]
In particular,
\[
 \mathcal H=g(1-g^2)(\alpha^3\gamma+\alpha\gamma^3),
 \qquad
 \mathcal D=\mathcal H+4(\mathcal V-g^2)\alpha^2\gamma^2.
 \tag{CM15}
\]
Combining CM12 and CM15 gives the complete retained remainder
\[
 \boxed{
 2K-\mathcal E-D_0
 =g(1-g^2)\alpha\gamma(\alpha-\gamma)^2
       +2B_{ab}\alpha^2\gamma^2\ge0.}
 \tag{CM16}
\]
This is the advertised coefficient two. The inequality is strict when both source weights are positive and \(0<g<1\). If one weight is zero, the full energy, insertion, and deficit are all the fourth power of the remaining weight. If both weights are zero, every raw quantity vanishes. When \(g=0\), CM13–CM15 show that the two residuals vanish. No zero denominator is used in any of these cases.

For every window, its actual precision energy is at most the full energy. To see this, partition \(c\) according to the window and its complement and complete the inverse quadratic form. The omitted term is the nonnegative SPD Schur residual evaluated at the actual omitted response. Therefore
\[
 \boxed{\mathcal E_I+D_0\le2K,\qquad
              \mathcal D\le2\mathcal H.}
 \tag{CM17}
\]
Source sites may be outside the window. In particular the result applies to every finite heterogeneous positive cycle, since CQ proves CM3 for its full physical overlap covariance. The pair need not be antipodal in log length, and the two complementary arc products may be arbitrarily unequal.

The matrix proof itself needs only the stated covariance hypotheses and the actual two-sign source expansions. It does not use a continuum-circle approximation, a replacement variance, a magnetic field, or an enlarged observation law.

## 4. Actual cactus assembly

Let the positive-edge components of the original finite graph be cacti. For a cycle block \(B\), remove its cycle edges. The components attached to its vertices are \(T_i\), with \(i\in B\) and \(i\in T_i\). Define its actual effective source by
\[
 v_i^B=\sum_{x\in T_i}w_xG_H(i,x)\ge0.
 \tag{CM18}
\]
This is exactly CC4, including every exterior source. Each exterior component attaches at one sign; its zero-field partition factor is independent of that sign. Its conditional source mean is its response to that sign times the sign. Consequently the marginal on \(B\) is its isolated free zero-field cycle law, and the source in CM18 has the same response \(F_i\) on every \(i\in B\). Its full source law and variance need not equal those of \(X\).

Assume that
\[
 \boxed{\#\{i\in B:v_i^B>0\}\le2
                   \quad\text{for each cycle block }B.}
 \tag{CM19}
\]
There is no restriction on the observation set. A zero or one-position effective cycle source has zero full residual. A two-position effective source obeys CM16, for the actual correlation between those two positions in that cycle, with no balance condition.

The complete CC proof and complete review establish the exact raw identities
\[
 \mathcal D=\sum_B(\mathcal E_B-D_{0,B}),
 \qquad
 \mathcal H=\sum_B(K_B-D_{0,B}).
 \tag{CM20}
\]
The sum includes bridge edges. For clarity, \(\mathcal E,K,D_0\) each have the same articulation subtraction \(\sum_i(d_i-1)F_i^4\), because the actual block weights obey \(\sum_{B\ni i}v_i^B=w_i+(d_i-1)F_i\). Subtracting \(D_0\) cancels that term in both residuals. No independently chosen block responses or sources are glued here.

Bridge edges obey the accepted CC16 coefficient-two remainder. Thus CM16 and CM20 give
\[
 \boxed{
 \mathcal E_I+D_0\le2K
 \quad\text{on every finite cactus satisfying CM19}.}
 \tag{CM21}
\]
Disconnected components add before normalization. An isolated vertex has \(K=\mathcal E=D_0=w_i^4\), so its residual is zero. A source-free component also contributes zero. These observations include every degeneracy after zero edges are deleted.

For a nonzero original source, divide by its one original \(C^2\). The accepted CQ window charge theorem identifies the energy with the signed linear, nonnegative linear, admissible diagonal, and obstacle optima. Hence
\[
 \boxed{
 \mathcal O(c_I,p_I/C)=\frac{\mathcal E_I}{C^2}
      \le2\delta-\frac{D_0}{C^2}.}
 \tag{CM22}
\]
The equality of optima retains CQ's attribution; the new content is the unbalanced two-position retained margin and its larger valid block class.

For example, take a chain of arbitrarily many long cycles and put the original source on their articulation vertices, with any additional source at at most one outer terminal in each end cycle. For each cycle, exterior sources project to its two attachment or terminal positions, so CM19 holds. All vertices of all cycles can be observed. Couplings and the two arc transmissions can be heterogeneous and unbalanced. The source-plus-observer three-port representation does not cover a long cycle when every vertex is observed; CM21 does cover this class. An arbitrary source throughout a cycle, or three source-bearing attached branches at three different cycle vertices, need not satisfy CM19.

## 5. One fixed physical check

The new exact enumeration uses the seven vertices \(0,1,\ldots,6\) and two four-cycles sharing vertex zero. Their ordered edge tangents are
\[
 (0,1,2,3,0):\quad(1/2,2/3,3/4,1/3),
\]
\[
 (0,4,5,6,0):\quad(2/5,1/2,3/5,4/5).
\]
The complete original source has \(w_0=3,w_1=1,w_5=2\), and all other weights zero. Every finite coupling is \(\operatorname{atanh}t_e>0\). This is a finite diagnostic model, not the original critical cubic graph.

The actual source-pair correlations and effective sources are
\[
 G_{01}=8/13,\qquad G_{05}=85/137,
\]
\[
 v^{\rm left}_0=581/137,\quad v^{\rm left}_1=1,
 \qquad
 v^{\rm right}_0=47/13,\quad v^{\rm right}_5=2.
 \tag{CM23}
\]
The two arc products are \(1/2\) and \(1/6\) for the left pair, and \(1/5\) and \(12/25\) for the right pair. Both pairs are unbalanced. The original articulation source remains positive; the construction does not prescribe incompatible constant block responses.

The [new original-spin checker](../check/batch17-cactus-two-source.py) enumerated all 128 original states and each 16-state block, using exact fractions. It checked the full overlap inverses, the effective responses, all three matching articulation subtractions, residual additivity, and a window \(I=\{1,2,4,6\}\) that omits original source positions zero and five. At its execution time the development had only established the weaker coefficient \(1+2/(1+g)\), so that is the budget tested by that program. Its [unchanged saved output](../check/batch17-cactus-two-source.json) preserves those original assertions and all raw rational values.

After CM16 was proved, a [separate exact certificate](../check/batch17-cactus-margin-certificate.py) read those saved original rational values without rerunning enumeration. It verified CM12's endpoint margin, the exact CM16 remainder on both blocks, their sum, and the full-source window inequality with coefficient two. Its [saved result](../check/batch17-cactus-margin-certificate.json) gives positive exact fractions whose decimal displays are
\[
 2K-\mathcal E-D_0\simeq28.2127197486,
 \qquad
 2K-\mathcal E_I-D_0\simeq224.501460857.
\]
Every sign and equality was decided in rational arithmetic. The separate certificate is a consequence check on one saved model, not an independent proof of the theorem or a second spin enumeration.

## 6. The arbitrary-source boundary

CM21 does not establish a fixed sufficient compensated coefficient on every positive-source cycle. It proves that any violation of the coefficient-two retained inequality must use at least three positive source positions on the offending isolated cycle. On a cactus, CM20 shows that a negative total retained remainder requires a negative cycle-block remainder because bridge-edge remainders are nonnegative. Therefore at least one such block must have at least three positive **effective** source positions. This is a necessary condition, not a construction with exactly three positions.

The fully read B16 CF counterexample remains valid. Its unit source at all 256 vertices lies outside CM19. Its strict negative remainder and necessary coefficient greater than \(2.002\) are not altered by the two-position theorem. The balanced B15 source class and represented CT classes retain their stronger or equivalent earlier statements and their original source and observer hypotheses.

### 6.1 A positive pinned three-source kernel

The following exact finite identity was derived while seeking an arbitrary-source comparison. It provides a positive representation of \(\mathcal H\), but the needed comparison with \(\mathcal D\) has not been obtained.

Fix a cycle vertex \(i\), pin it to \(+1\), and place three formal source occurrences \(a,b,c\) in cyclic order after \(i\). Write \(A,B,C',D\) for the consecutive arc products from \(i\) to \(a\), to \(b\), to \(c\), and back to \(i\), and \(Z=1+ABC'D\). Empty arcs have product one. This convention permits repeated occurrences. The conditional means are
\[
 m_a=\frac{A+BC'D}{Z},\qquad
 m_b=\frac{AB+C'D}{Z},\qquad
 m_c=\frac{ABC'+D}{Z}.
\]
The conditional pair moments equal their zero-field pair moments:
\[
 E^{i+}(\sigma_a\sigma_b)=\frac{B+AC'D}{Z},\quad
 E^{i+}(\sigma_a\sigma_c)=\frac{BC'+AD}{Z},\quad
 E^{i+}(\sigma_b\sigma_c)=\frac{C'+ABD}{Z},
\]
and the conditional triple moment is \((AC'+BD)/Z\). These follow directly from the two-arc high-temperature expansion and zero-field spin flip. Substituting into the definition of the third cumulant gives
\[
 \boxed{
 -\kappa^{i+}_3(\sigma_a,\sigma_b,\sigma_c)
 =\frac{2BC'(AB+C'D)(1-A^2)(1-D^2)}{Z^3}\ge0.}
 \tag{CM24}
\]
An explicit factorization check can be made before the final simplification. Half of the common numerator is
\[
 Z(A^2BD+B(C')^2D+AB^2C'+AC'D^2)
 -(A+BC'D)(AB+C'D)(ABC'+D).
\]
Its expansion is exactly \(BC'(AB+C'D)(1-A^2)(1-D^2)\). If a source occurrence is the pinned vertex, an adjacent empty arc makes the appropriate factor zero, as required for a cumulant containing a constant.

The original spin-flip identities give the full source relation
\[
 \boxed{
 \mathcal H=-\frac12\sum_i w_i\,
                 \kappa^{i+}_3(X,X,X).}
 \tag{CM25}
\]
Indeed \(E^{i+}X=F_i\), \(E^{i+}X^2=C\), and \(E^{i+}X^3=E(X^3\sigma_i)\). Multiplication by \(w_i\), summation, and \(\sum_iw_iF_i=C\) give exactly CM25. Expanding its three remaining source occurrences and applying CM24 gives an explicit nonnegative four-source sum for a cycle. This is a finite cycle calculation; no new general GHS theorem is imported.

### 6.2 Why coefficientwise comparison is insufficient

The positive representation of \(\mathcal H\) cannot simply be compared coefficient by coefficient with \(\mathcal D\). In the two-position expansion CM15, the coefficient of \(\alpha^2\gamma^2\) in \(\mathcal H\) is zero, while its coefficient in \(\mathcal D\) is \(4(\mathcal V-g^2)\). For \(0<g<1\), projection onto the two source coordinates gives
\[
 \mathcal V\ge\frac{2g^2}{1+g^2}>g^2.
\]
Thus even on one fixed positive edge or cycle, a coefficientwise inequality \(\mathcal D\le\lambda\mathcal H\) is impossible for every finite \(\lambda\). The physical polynomial inequality remains possible because the nonnegative source weights allow cross-monomial compensation. CM16 retains precisely that compensation through \(\alpha^2+\gamma^2\ge2\alpha\gamma\). This failure concerns the coefficientwise proof route, not the already proved physical two-source inequality.

## 7. Development and the discarded two-arc sign route

The branch first sought a useful uniform compensated constant for arbitrary cycle sources. The pinned kernel CM24 and the coefficientwise obstruction were derived before a successful source-class extension was found. Applying the arithmetic–geometric mean cap only as \(\mathcal V\le g\) gave
\[
 \mathcal D\le\left(1+\frac{2}{1+g}\right)\mathcal H\le3\mathcal H
\]
for two-position sources. That intermediate result prompted the fixed enumeration described in Section 5. It is retained as development history, not as the final theorem.

The root coordinator then supplied a possible two-arc envelope formula and proposed checking whether the stronger coefficient two could hold without balance. The author had independently derived the same integrals before that message. The two descriptions agreed, but no source-cone sign proof had been found. The root's proposal is acknowledged as an input to the subsequent direction choice; the endpoint-charge argument CM7–CM16 was derived in this branch afterward. Root subsequently checked its central algebra and will not be counted as a nonparticipant reviewer of this manuscript.

For a reproducible record of the abandoned algebra, let the two positive log lengths be \(x,y\), let \(p=e^{-x},r=e^{-y}\), and set
\[
 P=pr,\quad S=1+P,\quad T=1-P,\quad d=p+r,
 \quad Z=(1-p^2)(1-r^2),
\]
\[
 a_0=p(1+r^2),\quad b_0=r(1+p^2),\quad
 W=T S+2P(x+y).
\]
Write \(L=x+y\), \(k=T/S\), \(q=4P/S^2\), and \(g=d/S\). The accepted CB circle kernel gives, on the first arc with coordinate \(0<s<x\),
\[
 z(s)=G(s,a)G(s,b)
 =\frac q2\{\cosh y+\cosh(x-2s)\}.
\]
The second arc exchanges \(x,y\). If \(h_0=G(s,a)G(s,b)-\partial_sG(s,a)\partial_sG(s,b)\), its values on the two open arcs are \(q\cosh y\) and \(q\cosh x\). Direct integration gives
\[
 I:=\int z=\frac{a_0x+b_0y+dT}{S^2},\qquad
 N:=\int h_0z=\frac{2a_0^2x+2b_0^2y+4PTS}{S^4},
\]
\[
 M_0:=k+qL/2=\frac{W}{S^2}.
\]
The product has derivative jump \(-2kg\) at each source position, so
\[
 (-\partial_s^2+4)z=2h_0+2kg(\delta_a+\delta_b).
\]
Insert this identity into the accepted CB37 bilinear form. The Riemann-sum derivation of that form uses only the total length and finite source-free refinement, so it applies to this unbalanced pair as well. Since \(z(a)=z(b)=g\), its complete-observer refinement envelope is
\[
 \mathcal V_\infty=g^2+\frac{N}{2k}
                          -\frac{qI^2}{2kM_0}.
\]
All jump terms are included. Therefore the sign of \(g^2+g(1-g^2)/2-\mathcal V_\infty\) is the sign of the following expression: multiplication of \(kg(1-g^2)-N+qI^2/M_0\) by its positive denominator \(S^4W\) gives
\[
 \begin{aligned}
 \mathfrak R={}&T d Z W
 -(2a_0^2x+2b_0^2y+4PT S)W\\
 &+4P(a_0x+b_0y+dT)^2.
 \end{aligned}
 \tag{CM26}
\]
The [new symbolic script](../check/batch17-cactus-two-arc-algebra.py) expanded this one fixed expression. Its [saved output](../check/batch17-cactus-two-arc-algebra.json) records no pure \(x^2\) or \(y^2\) term and mixed-length coefficient
\[
 -4pr(p-r)^2(1-pr)^2.
\]
The constant coefficient is
\[
 T^2 Z\{(1+pr)(p+r)-4pr\}
 =T^2 Z\{p(1-r)^2+r(1-p)^2\}\ge0.
\]
These algebraic signs alone do not prove the physical inequality: \(x,y,p,r\) cannot be varied independently because \(x=-\log p\), \(y=-\log r\). No scan or optimization of that expression was performed. CM10 applies to every actual finite source-free refinement, keeps the same two-source correlation \(g\), and passes to the displayed CB envelope. It therefore proves \(\mathfrak R\ge0\) for every physical \(x,y>0\) by the finite-matrix mechanism. No further symbolic or numerical sign campaign is required. The scalar circle represents finite source-free refinements and is not a critical continuum limit.

There were three successful new mathematical program executions: the fixed original-spin enumeration, the one symbolic expansion of CM26, and the exact coefficient-two certificate reading the saved original data. The symbolic program first failed at importing SymPy before any symbolic calculation. A subsequent invocation through `uv run --no-project --with sympy python` installed the dependency and executed the unchanged script successfully. The pre-computation failure, commands, complete outputs, and program identities are retained in [the execution record](../input/batch17-cactus-execution-history.json). No author enumeration, old counterexample program, old graph scan, or previous-batch checker was rerun.

## 8. Source and adoption boundary

The complete root AGENTS.md and own ENTRY.md, input/problem.md, and input/README.md were read. AGENTS2.md was not read. The original objective retains the prescribed critical free state, fixed pure-power normalization, all-mesh field law, all Schwartz mixed moments, non-Gaussianity, the full OS package, and full admissible Möbius covariance.

The complete CQ main and complete review, complete CC main and complete review, complete CB main and complete review, and complete CF main and complete review were read. Their actual local byte strings and identities, precise uses, and inherited attribution are retained in [the source index](../input/batch17-cactus-source-index.json). An initially truncated aggregate display was not treated as a complete reading; separate complete displays and the missing CF tail supplied the actual full bodies.

CQ supplies the already proved cactus precision sign, source charge, and window optimum. CC supplies the exact effective source, matching articulation counterterm, and bridge remainder. CB supplies the earlier balanced two-position theorem and finite source-free refinement/envelope for comparison. CF supplies the strict physical failure on the unrestricted source cone. The new theorem is the endpoint energy margin, arbitrary two-position compensation, and its valid unbalanced cactus extension. No original GHS proof or peer CT manuscript is newly imported as a quantitative premise. CT's earlier represented class is discussed only through the fully read local CB/CC proof and review.

A bounded literature search returned GHS and correlation-inequality references. The Lebowitz 1974 PDF text was inspected for routing, with several formulas absent from its OCR; the Ellis–Monroe PDF URL returned an iframe. No quantitative lower bound or new theorem was adopted from either retrieval, and no complete new primary-proof reading is claimed. The new endpoint argument and CM24 are proved directly above.

The author wrote only new `batch17-cactus-` files in the assigned unit and temporary scratch records. No governing file, earlier mathematical proof, other unit, navigation file, or remote publication was changed by this branch. A complete nonauthor review must cover CM1–CM26 and every unnumbered finite and conditional statement before final adoption.

The field-theory meaning is a retained local source insertion in the connected fourth response, now paid uniformly when every effective loop source has at most two positions. It permits arbitrary linear overlap observation geometry within that finite class. It does not prove a positive critical fourth amplitude, a budget on the full many-loop cubic graph, a fixed-power full-mesh limiting field, or conformal covariance. A uniform compensated constant for arbitrary effective cycle sources remains an open bridge question.
