# Adjacent row and column response of a rational ribbon

Research date: 2026-10-08. This note derives an actual mixed length-width finite difference from the normalized signed energy product theorem. It retains the missing corner cell and uses a multiplicative interpolation that realizes two overlapping sign masks without ever exceeding the critical coupling magnitude.

The result is an \(O(1+\log(1+\min\{N,M\}))\) bound on the mixed finite difference. It is a joint signed response estimate, not a sum of separately bounded patch free energies. Alone it does not improve the established \(O(\log^2M)\) strip-tension upper bound.

## Geometry and statement

Use the fixed-word ribbon of [growing-ribbon-response.md](../work/growing-ribbon-response.md). Thus \(P,Q\) are fixed nearest-neighbor words with linearly independent displacements \(v,w\), and \(B\) is a finite dual plaquette chain with

\[
\partial B=P\oplus(Q+v)\oplus(P+w)\oplus Q.
\]

Put

\[
\Sigma_{N,M}
=\bigoplus_{i=0}^{N-1}\bigoplus_{j=0}^{M-1}(B+iv+jw),
\qquad F_{N,M}=F(\partial\Sigma_{N,M}).
\tag{1}
\]

All chains are over \(\mathbb F_2\). For a finite sheet \(S\), abbreviate \(\mathcal F(S)=F(\partial S)\). This quantity is the actual signed-to-ferromagnetic partition free-energy difference, independent of finite gauge changes of the sheet.

Starting from \(\Sigma_{N,M}\), define the top row, right column, and northeast cell by

\[
A_{N,M}=\bigoplus_{i=0}^{N-1}(B+iv+Mw),
\]

\[
C_{N,M}=\bigoplus_{j=0}^{M-1}(B+Nv+jw),
\qquad T_{N,M}=B+Nv+Mw.
\tag{2}
\]

The exact four sheets obtained by flipping the row and column independently are

\[
\Sigma_{N,M},\quad
\Sigma_{N,M+1},\quad
\Sigma_{N+1,M},\quad
\Sigma_{N+1,M+1}\oplus T_{N,M}.
\tag{3}
\]

The fourth sheet is missing the corner cell. Omitting it would give the wrong physical mixed finite difference.

Define its exact correction

\[
\chi_{N,M}
=\mathcal F(\Sigma_{N+1,M+1})
-\mathcal F(\Sigma_{N+1,M+1}\oplus T_{N,M}).
\tag{4}
\]

Let \(\mathcal A,\mathcal C\) be the reduced primal bond masks crossing \(A_{N,M},C_{N,M}\), respectively. Write \(b=|B|\), and let \(D\) be the \(\ell^\infty\) diameter of the endpoint set of the primal bonds crossing \(B\). For nonempty \(B\), set

\[
c=\min_{|s|+|t|=1}\|sv+tw\|_\infty>0,
\qquad H_B=\frac{D+K_{\rm IR}}c,
\qquad d_B=\left\lceil D/c\right\rceil,
\qquad I_B=b\,d_B^2.
\tag{5}
\]

The theorem is

\[
\boxed{\begin{aligned}
\big|\Delta_N\Delta_MF_{N,M}-\chi_{N,M}\big|
\le{}&4\beta_c|\mathcal A\cap\mathcal C|\\
&+8\beta_c^2b^2H_B^2
\log\left(1+\frac{NM}{N+M+1}\right),
\end{aligned}}
\tag{6}
\]

where

\[
\Delta_N\Delta_MF_{N,M}
=F_{N+1,M+1}-F_{N+1,M}-F_{N,M+1}+F_{N,M}.
\]

Moreover,

\[
|\chi_{N,M}|\le2\beta_cb,
\qquad |\mathcal A\cap\mathcal C|\le I_B.
\tag{7}
\]

Consequently

\[
\boxed{\quad
|\Delta_N\Delta_MF_{N,M}|
\le2\beta_cb+4\beta_c I_B
+8\beta_c^2b^2H_B^2
\log\left(1+\frac{NM}{N+M+1}\right).
\quad}
\tag{8}
\]

The right side is \(O_B(1+\log(1+\min\{N,M\}))\). The formulas allow \(N=0\) or \(M=0\), with the covariance sum empty; an empty \(B\) is entirely trivial.

## Safe interpolation for overlapping masks

First work in a common finite free box containing all fixed sheets and a collar. Let \(\kappa_e\in\{\pm\beta_c\}\) be the coupling field of \(\Sigma_{N,M}\), and write \(O_e=\sigma_x\sigma_y\) for \(e=xy\).

For arbitrary finite masks \(\mathcal A,\mathcal C\), including overlapping ones, put

\[
\kappa_e(s,t)
=\kappa_e(1-2s)^{\mathbf1_{\mathcal A}(e)}
(1-2t)^{\mathbf1_{\mathcal C}(e)},
\qquad (s,t)\in[0,1]^2.
\tag{9}
\]

An exponent zero means that the corresponding factor is identically one. Every interpolating coupling has magnitude at most \(\beta_c\). The four endpoints are precisely no flip, either flip, and the symmetric-difference flip. In particular an edge in both masks returns to its original coupling at \((1,1)\).

Define

\[
U_s=\sum_e\partial_s\kappa_e(s,t)O_e,
\qquad U_t=\sum_e\partial_t\kappa_e(s,t)O_e.
\]

The derivatives satisfy

\[
|\partial_s\kappa_e|\le2\beta_c\mathbf1_{\mathcal A}(e),
\qquad
|\partial_t\kappa_e|\le2\beta_c\mathbf1_{\mathcal C}(e),
\]

\[
\partial_s\partial_t\kappa_e
=4\kappa_e\mathbf1_{\mathcal A\cap\mathcal C}(e).
\tag{10}
\]

Differentiating the finite partition function gives the exact identity

\[
\partial_s\partial_t\log Z_{s,t}
=\operatorname{Cov}_{s,t}(U_s,U_t)
+4\sum_{e\in\mathcal A\cap\mathcal C}
\kappa_e\langle O_e\rangle_{s,t}.
\tag{11}
\]

The second term is the overlap contact term. An additive two-source interpolation would generally exceed \(\beta_c\) on a doubly flipped bond and is not used.

The [signed energy product theorem](../work/signed-energy-product.md) applies uniformly to (9), including zero couplings and coincident endpoints. Thus, for \(e=xy,f=uv\),

\[
|\operatorname{Cov}_{s,t}(O_e,O_f)|
\le G_c(x-u)G_c(y-v)+G_c(x-v)G_c(y-u).
\tag{12}
\]

It follows that the mixed logarithm of the four actual corners obeys

\[
\begin{aligned}
&|\log Z_{1,1}+\log Z_{0,0}-\log Z_{1,0}-\log Z_{0,1}|\\
&\quad\le4\beta_c|\mathcal A\cap\mathcal C|
+4\beta_c^2\sum_{\substack{e=xy\in\mathcal A\\f=uv\in\mathcal C}}
\left[G_c(x-u)G_c(y-v)+G_c(x-v)G_c(y-u)\right].
\end{aligned}
\tag{13}
\]

This inequality is valid for arbitrary finite flip masks, not only the ribbon geometry. No covariance sign is asserted.

## Transverse row-column sum

Index a row cell by \(i\in\{0,\ldots,N-1\}\), a column cell by \(j\in\{0,\ldots,M-1\}\), and put

\[
a=N-i\ge1,\qquad d=M-j\ge1.
\]

Their translation difference is \(av-dw\). Every corresponding pair of bond endpoints is therefore at distance at least

\[
c(a+d)-D.
\tag{14}
\]

Combining \(G_c\le1\) with \(G_c(x)\le K_{\rm IR}/\|x\|_\infty\) for \(x\ne0\) gives the useful bound

\[
G_c(\text{endpoint difference})\le\frac{H_B}{a+d}.
\tag{15}
\]

For completeness, put \(u=c(a+d)\). If \(u\le D+K_{\rm IR}\), the right side of (15) is at least one. If \(u>D+K_{\rm IR}\), then

\[
\frac{K_{\rm IR}}{u-D}\le\frac{D+K_{\rm IR}}u,
\]

which proves the other case. The lower bound (14) is used only where its right side is positive.

Each cell contributes at most \(b\) bonds. Cancellations within a row or column only remove terms from the positive comparison sum, so (12) and (15) bound its covariance part by

\[
8\beta_c^2b^2H_B^2
\sum_{a=1}^{N}\sum_{d=1}^{M}\frac1{(a+d)^2}.
\tag{16}
\]

The double sum has the precise convenient upper bound

\[
\begin{aligned}
\sum_{a=1}^{N}\sum_{d=1}^{M}\frac1{(a+d)^2}
&\le\int_{1/2}^{N+1/2}\int_{1/2}^{M+1/2}
\frac{dx\,dy}{(x+y)^2}\\
&=\log\frac{(N+1)(M+1)}{N+M+1}\\
&=\log\left(1+\frac{NM}{N+M+1}\right).
\end{aligned}
\tag{17}
\]

The first inequality is Jensen's inequality on each unit rectangle centered at \((a,d)\), applied to the convex function \((x+y)^{-2}\). This estimate retains the bounded-aspect-ratio and very unequal side-length regimes without changing constants.

If a physical bond belongs to both row and column masks, two cell translates of an endpoint coincide. Consequently \(c(a+d)\le D\). Both indices are therefore at most \(d_B\), and each cell-pair intersection contains at most \(b\) bonds. This proves

\[
|\mathcal A\cap\mathcal C|\le b\,d_B^2=I_B.
\tag{18}
\]

The overlap support is confined to a fixed neighborhood of the northeast corner. No assumption of microscopically disjoint cell translates is needed.

## Corner identity and limit

Write

\[
I_{N,M}
=\int_0^1\!\int_0^1
\partial_s\partial_t\log Z_{s,t}\,ds\,dt.
\]

The four sheets in (3), and the convention \(\mathcal F=-\log(Z/Z_+)\), give the exact sign relation

\[
\boxed{\quad
\Delta_N\Delta_MF_{N,M}=\chi_{N,M}-I_{N,M}.
\quad}
\tag{19}
\]

The local insertion changing \(\Sigma_{N+1,M+1}\oplus T_{N,M}\) to \(\Sigma_{N+1,M+1}\) flips at most \(b\) bonds. Its exponent lies between \(-2\beta_cb\) and \(2\beta_cb\), independently of the signed background. Hence \(|\chi_{N,M}|\le2\beta_cb\).

Combining (11), (16), (17), and (19) proves (6)–(8) in finite free boxes. For fixed \(N,M\), every insertion and every interpolating change is finite. Local convergence and bounded convergence pass the identity and its uniform comparison bound to the prescribed critical free-state insertion ratios.

If desired, absorb the overlap contact expectation into an exact corner quantity

\[
\xi_{N,M}
=\chi_{N,M}
-4\int_0^1\!\int_0^1
\sum_{e\in\mathcal A\cap\mathcal C}
\kappa_e\langle O_e\rangle_{s,t}\,ds\,dt.
\tag{20}
\]

Then

\[
\Delta_N\Delta_MF_{N,M}
=\xi_{N,M}
-\int_0^1\!\int_0^1
\operatorname{Cov}_{s,t}(U_s,U_t)\,ds\,dt,
\tag{21}
\]

with

\[
|\xi_{N,M}|\le2\beta_cb+4\beta_c I_B.
\tag{22}
\]

This distinguishes the missing physical cell from the overlap contact introduced by the chosen admissible interpolation. Both terms are retained exactly before taking an absolute bound.

There is also a qualitative corner limit. Translate the northeast corner to the origin and send \(N,M\to\infty\). The finite coupling fields in (9) stabilize locally to a fixed quarter-plane background with two softened boundary rays, while the corner mask and the bounded overlap support stabilize. The already established uniqueness and local convergence for dominated signed coupling fields therefore imply convergence of \(\chi_{N,M}\) and, for each \((s,t)\), of every contact expectation. Finite energy and bounded convergence imply

\[
\xi_{N,M}\longrightarrow\xi_{\rm corner}.
\tag{23}
\]

No rate is obtained this way. Equation (23) does not imply convergence of the unbounded row-column covariance integral in (21).

## Scope

This is a secondary shape Hessian bound for the actual rational ribbon. The top-row and right-column changes have adjacent supports, so their inverse-square energy interaction is summed over a two-dimensional corner and gives a logarithm. This differs from the established opposite-row curvature estimate, which has a positive transverse separation and a one-dimensional summation after longitudinal pairing.

The result is uniform in both growing side lengths and applies to generic displacements such as \((1,2,3)\). It does not assume a lattice reflection preserving that direction, concavity of the ribbon free energy, or a continuum shape derivative. In particular, neither (8) nor the qualitative local corner limit proves \(\tau_M=O(\log M)\), a summable width force, or isotropy of a renormalized line tension.

The new reusable point is the exact overlap-safe full-strength response identity (11)–(13), together with the physical corner correction (19). Any stronger conclusion must retain additional information about the signed covariance integral or compare an isolated-line pressure; replacing that integral by the absolute crossing-product sum gives precisely (17).
