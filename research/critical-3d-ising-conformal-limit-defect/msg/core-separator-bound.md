# A separator bound for the stopping-core cloud

Research date: 2026-10-08. The accepted charge-stopping construction gives a conditional vacuum cloud around an adaptive connected core \(A\), under the original four unchanged nonnegative smooth source profiles. A deterministic separator can replace the sum over every exposed vertex. Cube covers give a two-dimensional covering cost, and a dense three-dimensional core consequently pays an area-sized excursion coefficient rather than its volume. No capacity identification or source-scale tightness theorem is claimed.

## Accepted conditional setting

Fix a complete stopping record \(\alpha\) from [charge-stopping-core.md](charge-stopping-core.md). Its notation is retained:
\[
A=\text{the connected exposed active core},\qquad
F=\text{all queried edges},\qquad
U=V(F),\qquad H=G\setminus F.
\]
The graph \(H\) retains every vertex. The proved construction gives
\[
A\subseteq K_{\rm sk}\subseteq K,\qquad
U\subseteq\mathcal N_1(A),\qquad |U|\le7|A|,
\qquad F\subseteq E(U).
\tag{SB1}
\]
All sets in (SB1) are deterministic after conditioning on \(\alpha\).

The accepted conditional representation and localized restoration imply, for every target set \(T\) disjoint from \(U\),
\[
\boxed{
\mathbb P_G(K\cap T\ne\varnothing\mid\alpha)
\le\mathbf P_H^{00}(U\leftrightarrow T)
\le\mathbf P_G^{00}(U\leftrightarrow T).
}
\tag{SB2}
\]
Only the queried edges with both endpoints in \(U\) are restored here. The proof and its credited finite-current monotonicity input are in the linked stopping-core note. No new assertion of monotonicity for arbitrary current events or coupling changes is used below.

Use critical cubic free boxes and a fixed constant \(K_*\ge1\) such that
\[
G_c(x,y)\le\frac{K_*}{1+\|x-y\|_\infty}.
\tag{SB3}
\]
Finite-volume covariances \(G_G(b,z)\) and finite-current connection probabilities are extended by zero if either marked vertex lies outside \(V(G)\). This convention permits separators and covers to be specified in the ambient lattice before the outer box contains them.

The accepted diagonal vacuum-current screen, in a free box containing the required screening cube, is
\[
\mathbf P_G^{00}
\bigl(C_x\not\subseteq B_\infty^\circ(x,d)\bigr)
\le\frac{12K_*}{1+2d},\qquad d\in\mathbb N,\ d\ge1.
\tag{SB4}
\]
These are inputs from the previously audited stopping-core theorem; they are not reproved here.

## A deterministic enclosing set

Let \(D\) be any finite deterministic vertex set containing \(U\), and define its inner vertex boundary in the ambient cubic lattice by
\[
\Gamma=\partial_{\rm in}D
=\{b\in D:\text{some nearest neighbor of }b\text{ lies outside }D\}.
\]
For \(z\notin D\), every occupied path from \(U\) to \(z\) contains a vertex of \(\Gamma\). Therefore (SB2), a union bound, and vacuum switching give
\[
\begin{aligned}
\mathbb P_G(z\in K\mid\alpha)
&\le\sum_{b\in\Gamma}\mathbf P_G^{00}(b\leftrightarrow z)\\
&=\sum_{b\in\Gamma}G_G(b,z)^2
\le\sum_{b\in\Gamma}G_c(b,z)^2.
\end{aligned}
\tag{SB5}
\]
The bound may be truncated at one. In particular,
\[
\boxed{
\mathbb P_G(z\in K\mid\alpha)
\le\min\left\{1,
K_*^2\sum_{b\in\Gamma}\frac1{(1+\|b-z\|_\infty)^2}\right\},
\quad z\notin D.
}
\tag{SB6}
\]

For a nonempty target set \(T\subseteq\mathbb Z^3\setminus D\), let
\[
d_b=\operatorname{dist}_\infty(b,T)\ge1.
\]
Hitting \(T\) from \(b\) requires exit from the open cube of radius \(d_b\) centered at \(b\). Thus, in a sufficiently large free box containing the finitely many required screening cubes,
\[
\boxed{
\mathbb P_G(K\cap T\ne\varnothing\mid\alpha)
\le\min\left\{1,
\sum_{b\in\Gamma}\frac{12K_*}{1+2d_b}\right\}.
}
\tag{SB7}
\]
In finite volume the event uses \(T\cap G\); using the distance to the full target set only weakens the bound. An empty target has zero probability. This proof requires neither independence of the boundary events nor a choice of one distinguished source or attachment vertex.

## Weighted exterior occupation

Let \(q:\mathbb Z^3\to[0,\infty)\) be fixed after the stopping record is given. For finite support, summing (SB5) gives
\[
\boxed{
\mathbb E_G\left[
\sum_{z\notin D}q(z)\mathbf1_{\{z\in K\}}
\,\middle|\,\alpha\right]
\le\sum_{b\in\Gamma}\sum_{z\notin D}q(z)G_c(b,z)^2.
}
\tag{SB8}
\]
The right side is at most
\[
K_*^2\sum_{b\in\Gamma}\sum_{z\notin D}
\frac{q(z)}{(1+\|b-z\|_\infty)^2}.
\]
One can instead sum the pointwise minimum in (SB6) when that is smaller. Nonnegative weights of infinite support follow by monotone convergence, with the usual allowance for an infinite right side. The weights are not selected using the unrevealed flow.

## Cube-cover bound

For an integer \(L\ge4\), define the finite covering cost
\[
\mathcal H_{2,L}(A)
=\min\left\{
\sum_{j=1}^m(r_j+1)^2:
A\subseteq\bigcup_{j=1}^m B_\infty(a_j,r_j),\quad
a_j\in A,\quad
r_j\in\{0,\ldots,\lfloor L/4\rfloor\}
\right\}.
\tag{SB9}
\]
Here \(B_\infty(a,r)=\{v:\|v-a\|_\infty\le r\}\). The minimum exists: only finitely many candidate balls occur, duplicate balls can be discarded, and radius-zero balls cover \(A\).

Fix an admissible cover. Enlarge its balls by one lattice step:
\[
D_j=B_\infty(a_j,r_j+1),\qquad
\Gamma_j=\{v:\|v-a_j\|_\infty=r_j+1\}.
\]
Since \(U\subseteq\mathcal N_1(A)\), their union \(D=\bigcup_jD_j\) contains \(U\). Its inner boundary is contained in \(\bigcup_j\Gamma_j\). Moreover,
\[
|\Gamma_j|=24(r_j+1)^2+2
\le26(r_j+1)^2.
\tag{SB10}
\]

Put \(T_L=\{z:\operatorname{dist}_\infty(z,A)\ge L\}\). For every \(b\in\Gamma_j\) and \(z\in T_L\), the center \(a_j\in A\) gives
\[
\|b-z\|_\infty
\ge L-r_j-1\ge L/2.
\tag{SB11}
\]
The final inequality uses \(r_j\le\lfloor L/4\rfloor\) and \(L\ge4\). In particular \(T_L\) is outside every \(D_j\).

For a point \(z\in T_L\), (SB5), (SB10), and (SB11) give
\[
\mathbb P_G(z\in K\mid\alpha)
\le\frac{104K_*^2}{L^2}\sum_j(r_j+1)^2.
\]
For the event that \(K\) meets \(T_L\), each vertex of \(\Gamma_j\) costs at most \(12K_*/L\) in (SB7). Taking the minimum over covers proves
\[
\boxed{
\begin{aligned}
\sup_{z:\,\operatorname{dist}_\infty(z,A)\ge L}
\mathbb P_G(z\in K\mid\alpha)
&\le\min\left\{1,
\frac{104K_*^2\mathcal H_{2,L}(A)}{L^2}\right\},\\
\mathbb P_G\bigl(d_{\rm H}^{(\infty)}(K,A)\ge L\mid\alpha\bigr)
&\le\min\left\{1,
\frac{312K_*\mathcal H_{2,L}(A)}{L}\right\}.
\end{aligned}
}
\tag{SB12}
\]
The finite-box radius statement requires the screening cubes to fit in the outer box, as in (SB7). No such containment issue remains after the fixed-record critical passage below.

For any nonnegative weight supported on \(T_L\), the same point estimate gives
\[
\mathbb E_G\left[\sum_zq(z)\mathbf1_{\{z\in K\}}\,\middle|\,\alpha\right]
\le\frac{104K_*^2\mathcal H_{2,L}(A)}{L^2}\sum_zq(z).
\tag{SB13}
\]
The boundary-kernel estimate (SB8) is available when the distances within that weight are useful to retain.

## Diameter and fractional moment

Let \(d_A=\operatorname{diam}_\infty A\). Two immediate deterministic bounds on the covering cost are
\[
\boxed{
\mathcal H_{2,L}(A)\le|A|,
\qquad
\mathcal H_{2,L}(A)\le(d_A+1)^2
\quad\text{if }L\ge4d_A.
}
\tag{SB14}
\]
The first uses radius-zero balls. For the second, a ball of radius \(d_A\) centered at any point of \(A\) covers the entire core.

Define
\[
M(A)=\min\{|A|,(d_A+1)^2\}.
\]
Combining (SB12)–(SB14) with the accepted \(84K_*|A|/L\) tail yields the actual critical bound
\[
\boxed{
\mathbb P_{R,\mathrm{crit}}
\bigl(d_{\rm H}^{(\infty)}(K,A)\ge L\mid\alpha\bigr)
\le\min\left\{1,\frac{312K_*M(A)}L\right\},
\qquad L\in\mathbb N,\ L\ge2.
}
\tag{SB15}
\]
To check the small-radius range: if the minimum defining \(M(A)\) selects \(|A|\), use the accepted tail directly. If it selects \((d_A+1)^2\), the covering proof applies for \(L\ge\max\{4,4d_A\}\). Below that threshold, the displayed right side before truncation is at least one, since \(K_*\ge1\) and \(A\ne\varnothing\). Thus the same constant works throughout.

For every fixed \(0<p<1\), integration of (SB15) gives
\[
\boxed{
\mathbb E_{R,\mathrm{crit}}
\left[d_{\rm H}^{(\infty)}(K,A)^p\mid\alpha\right]
\le\frac{(312K_*)^p}{1-p}\,M(A)^p.
}
\tag{SB16}
\]
Indeed, the integer tail implies \(\mathbb P(d_{\rm H}>s\mid\alpha)\le\min\{1,312K_*M(A)/s\}\) for real \(s>0\). Integrate below and above \(312K_*M(A)\).

There is an explicit calibration of the geometric gain. Take the deterministic set \(A=B_\infty(0,r)\), with integer \(r\ge0\), and \(L\ge\max\{4,4r\}\). One centered cube gives the upper bound below. Conversely, project any admissible cover onto a coordinate plane. The projected set has \((2r+1)^2\) sites, while a cover cube contributes at most \((2r_j+1)^2\le4(r_j+1)^2\) projected sites. Hence
\[
\boxed{
\frac{(2r+1)^2}{4}\le\mathcal H_{2,L}(B_\infty(0,r))
\le(r+1)^2,
\qquad |B_\infty(0,r)|=(2r+1)^3.
}
\tag{SB16a}
\]
The proved coefficient therefore has area order instead of volume order for this shape. This is a deterministic comparison of the bound, not a claim that such a stopping core is typical. A thin path can have \(|A|\asymp d_A\), and the minimum in (SB15) retains the original cardinality estimate. No improvement for every core shape is asserted.

## Critical passage and scope

All new steps above use deterministic finite separators or covers after the stopping record is fixed. The accepted [critical record passage](charge-stopping-core.md#critical-record-passage) therefore applies directly. At each fixed source scale \(R\), fix a positive-probability stopping record, the separator or cover, and the integer cutoff. Then exhaust outer free boxes. All needed screening cubes are eventually contained in the box. The probabilities on the left converge through the joint internal-record total-variation theorem; the pointwise covariances converge through local spin moments and are bounded by \(G_c\).

This yields (SB5)–(SB16), as applicable, conditionally on almost every actual critical stopping record. General nonnegative occupation weights follow only after this passage by monotone convergence. No infinite exterior current law, altered source profile, or lower continuum fourth amplitude is assumed.

The covering cost in (SB9) is an explicitly defined geometric functional. It is not identified with an electrical or probabilistic capacity. The result controls the cloud around the actual stopping core and improves its shape dependence; it does not control the core's own diameter, prove a linear-in-diameter excursion coefficient, or establish source-scale tightness. The separate direct response-cost extension is outside this note.

## Verification

The conditional cloud representation, localized edge restoration, diagonal screen, and atomwise critical passage are accepted inputs from the stopping-core theorem. The new proof consists of the deterministic separator, boundary counting, covering optimization, and its pointwise and fractional-moment consequences. The [actual-file review](core-separator-bound-review.md) passed the complete saved derivation, including the constants, weighted occupation, minimum and diameter consequences, projection calibration, and limiting scope. It records the reviewer's contribution of the separator idea and treats the previously accepted proofs as inputs. The finite-volume zero-extension convention was clarified and reread; no correction remains outstanding. No numerical scan, navigation edit, or commit is used.
