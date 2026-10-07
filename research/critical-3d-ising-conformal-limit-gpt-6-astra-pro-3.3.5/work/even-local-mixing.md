# Fixed even cylinders and the local contact rate

Date: 2026-10-07, batch 10. Author: root. Status: EL1–EL10 passed [independent review](review-even-local-mixing.md); a second nonauthor branch also checked EL1–EL9 directly against the complete finite-graph source proof. These are actual critical-free-state bounds. The even-set graphical inequality used here is credited to Ott–Velenik; the present application is to the finite local conditional contacts in the metric-response calculation.

## 1. The finite graphical input and its critical scope

Write \(G_A=E\sigma_A\). For disjoint finite nonempty even sets A,B, the finite-graph switching argument in [Ott–Velenik, *Asymptotics of even-even correlations in the Ising model*, Lemma 2.3, equation (7)](https://www.unige.ch/~velenik/papers/OV18.pdf) implies
\[
 0\le\operatorname{Cov}(\sigma_A,\sigma_B)
 \le\sum_{\substack{A_1\subset A,\ B_1\subset B\\|A_1|,|B_1|\ {
 odd}}}
 G_{A_1\cup B_1}\,G_{(A\setminus A_1)\cup(B\setminus B_1)}.
 \tag{EL1}
\]
Only that finite algebra is used. The paper's \(\beta<\beta_c\) Ornstein–Zernike asymptotics are not applied at criticality.

Here is the finite scope check. With unnormalized current weights \(Z(A)\), switching writes the covariance as
\[
 Z(\varnothing)^{-2}\!
 \sum_{\partial n=A\cup B,\,\partial m=\varnothing}
 w(n)w(m)\mathbf1_{\mathcal E_A^c},
 \tag{EL2}
\]
where \(\mathcal E_U\) means every union component meets U evenly. A component violating \(\mathcal E_A\) contains odd subsets \(A_1\subset A\), \(B_1\subset B\). The union separates \(A_1\cup B_1\) from its complement among the marked vertices. Sum over all such odd choices, switch those two even source sets into separate currents, and discard the separation indicator. This gives EL1 for every finite zero-field ferromagnetic graph at every finite temperature. Free exhaustion preserves all terms because the sets are fixed and the sum is finite. Thus EL1 holds in the specified critical state, without any thermodynamic current-event interchange or subcritical estimate.

The primary source was read at its finite-current definitions, switching lemma and complete Lemma 2.3 proof. Its later path coupling, non-intersection asymptotics, and lower-bound results are outside this use.

## 2. An explicit even-cylinder covariance bound

For arbitrary bounded real cylinder functions f,g, the four FKG comparisons with
\(L_f\pm f\), \(L_g\pm g\), where
\(L_f=\sum_x\operatorname{osc}_x(f)\sigma_x/2\), give
\[
 |\operatorname{Cov}(f,g)|
 \le\frac14\sum_{x,y}\operatorname{osc}_x(f)
                         \operatorname{osc}_y(g)G(x-y).
 \tag{EL3}
\]
This is independently expanded in [nonlinear-contact-response.md, NC7](nonlinear-contact-response.md). The only association input is [FKG (1971), Proposition 1](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf).

Since A and B are even, both complements in EL1 have odd cardinality. Every factor on its right is an odd–odd covariance, whose one-factor means vanish by spin flip. Applying EL3 twice gives the explicit bound
\[
\begin{split}
 \operatorname{Cov}(\sigma_A,\sigma_B)
 \le \sum_{\substack{A_1\subset A,\ B_1\subset B\\|A_1|,|B_1|\ {
 odd}}}
 &\left(\sum_{a\in A_1,b\in B_1}G(a-b)\right)\\[-2pt]
 &\times\left(\sum_{a'\in A\setminus A_1,b'\in B\setminus B_1}G(a'-b')\right).
\end{split}
 \tag{EL4}
\]
The constants depend only on the finite set cardinalities. In particular, with the actual infrared bound \(G(x)\le C(1+|x|)^{-1}\), fixed separated translated sets obey
\[
 \operatorname{Cov}(\sigma_A,\sigma_{B+x})
 \le C_{A,B}(1+|x|)^{-2}.
 \tag{EL5}
\]
Finitely many small translations, including intersections, are absorbed by boundedness.

Now let f,g be fixed bounded local functions satisfying \(f(-\sigma)=f(\sigma)\) and \(g(-\sigma)=g(\sigma)\). Their finite Walsh expansions have only even sets:
\[
 f=\sum_{A\subset\operatorname{supp}f,\ |A|\ {
 even}}\widehat f_A\sigma_A,
 \qquad
 g=\sum_{B\subset\operatorname{supp}g,\ |B|\ {
 even}}\widehat g_B\sigma_B.
\]
The empty-set terms disappear in a covariance. Expanding and using EL5 proves
\[
 \boxed{|\operatorname{Cov}(f,g\circ\tau_x)|
        \le C_{f,g}(1+|x|)^{-2}.}
 \tag{EL6}
\]
No monotonicity of f,g or association of bond variables is asserted. The bound is for **fixed** cylinders; its proof does not give a constant uniform over growing supports. In particular it cannot be applied unchanged to a whole macroscopic residual M or to a general quasilocal observable with an unspecified support approximation.

## 3. Weighted averages and the actual conditional covariance

Let \(T_1,\ldots,T_q\) be a fixed finite family of bounded even cylinders. On any fixed-period lattice translates, with any finite subset of indices, coefficients satisfying
\[
 |a_{N,z,i}|\le C N^{-3}(1+|b_{z,i}|/N)^{-8}
\]
obey
\[
 \boxed{\operatorname{Var}\sum_{z,i}a_{N,z,i}T_i\circ\tau_{b_{z,i}}
        \le C_T N^{-2}.}
 \tag{EL7}
\]
Indeed the total profile mass is \(O(N^3)\), while convolution with \((1+|x|)^{-2}\) has weighted row sum \(O(N)\): within radius N sum the kernel, and beyond N bound it by \(N^{-2}\). The double sum is \(O(N^4)\), multiplied by \(N^{-6}\). This works for all real \(N\ge1\), signed coefficients and all the translated directional sublattices.

For the actual two-site block \(E_i=\{0,e_i\}\), let \(A_{i,j}\) be its touching-edge sum in direction j and
\[
 T_{i,j\ell}(\sigma_{E_i^c})
 =\operatorname{Cov}(A_{i,j},A_{i,\ell}\mid\sigma_{E_i^c}).
 \tag{EL8}
\]
This is a function of ten exterior neighbor spins. It is **even**: flip those exterior spins and change variables by flipping both interior spins in the two-site conditional Gibbs sum. The conditional energy and each touching spin product are unchanged. Thus EL7 applies entry by entry to the precise CL22 expansion of unit 3.3.4, retained as NC3–NC6 in the companion note.

Keeping its deterministic coefficient-Taylor error and its Riemann-sum error, both \(O(N^{-1})\), gives the strengthened actual bound
\[
 \boxed{
 \|V_N(h,g)-\tau\langle Ph,Pg\rangle_{L^2}\|_2
 \le C_{h,g}N^{-1}.
 }
 \tag{EL9}
\]
The coefficient \(\tau\) and the source convention are exactly those of the existing periodic projection. This does not change its attribution or identify the residual law. It improves the rate at which that same conditional covariance self-averages.

Consequently NC24's second- and third-response differences have the sharper bound
\[
 |R_X^{(2)}-R_M^{(2)}|+|R_X^{(3)}-R_M^{(3)}|
 \le C_h\|F_N\|_\infty N^{-1}.
 \tag{EL10}
\]
The conditional third contact is still \(O(N^{-3/2})\), smaller than the new leading error. Under the additional fourth-moment premise in NC27 the fourth-response bound similarly becomes \(O(N^{-1})\). Square UI alone still gives only the stated qualitative convergence.

## 4. What this does not close

The source of the improvement is the even parity of a **fixed local contact coefficient**, combined with a finite graphical inequality. No Gaussian approximation of that coefficient is used. The raw anisotropic source's full higher moments, the residual square UI, uniform estimates under finite real tilts, and the same-source bounded stress norm remain open. The finite-tilt effective action in NC16 must still retain its random quadratic term: reference-law convergence at the sharper rate does not control an exponentially reweighted rare event.

The original nonzero fixed-power full spin-field law, strict non-Gaussian amplitude and higher special-conformal covariance remain the simultaneous missing inputs. EL6 is a reusable local estimate; it is not an additional scaling-limit assumption.
