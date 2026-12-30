# Three boundary sites can destroy the positive quadratic source projection

**Ising 3.3.2. Analytic formation note, 2026-10-12 UTC. Author: `/root/inverse_loss_frontier`.** The coordinating author independently recomputed the coefficient during formation and requested preservation of this example. These are formation checks, not an independent whole-manuscript review. This note is an input for the subsequent source-projection/raw-recursion investigation; it does not modify the frozen FS or CR manuscripts.

The conclusion concerns one sufficient method for proving a raw-moment recursion: a conditional probe-pair expectation need not be a constant plus a quadratic polynomial with nonnegative pair coefficients once its complementary component touches three source sites. The counterexample is a finite induced nearest-neighbor tree in the actual cubic lattice, at every finite \(\beta>0\). It is **not** a counterexample to the raw recursion, FS9, CR3, or the scalar hole comparison. The four-source raw inequality in this example is paid by the already available fourth-order comparison.

## 1. Six distinct physical vertices and their actual induced graph

Use the following vertices of \(\mathbb Z^3\):
\[
 b=(0,0,0),\quad c=(1,0,0),\quad a=(2,0,0),\quad
 x=(0,1,0),\quad y=(0,0,1),\quad z=(3,0,0).
 \tag{QP1}
\]
Let \(H\) be their **induced nearest-neighbor graph**, with coupling \(\beta\) on every one of its edges and free boundary. The complete edge set is exactly
\[
 E(H)=\{\{b,c\},\{c,a\},\{b,x\},\{b,y\},\{a,z\}\}.
 \tag{QP2}
\]
Each listed pair has lattice distance one, and every other pair has lattice distance at least two. Thus \(H\) is connected with six vertices and five edges: it is a tree. In particular, \(a\) and \(b\) are **not adjacent**; their distance is two. No deleted direct \(a\)-\(b\) edge or non-nearest-neighbor interaction is part of this model.

Fix any finite \(\beta>0\), and use the normalized zero-field Gibbs weight
\[
 P_H(\sigma)=Z_H^{-1}
       \exp\{\beta(\sigma_b\sigma_c+\sigma_c\sigma_a
                  +\sigma_b\sigma_x+\sigma_b\sigma_y+\sigma_a\sigma_z)\}.
 \tag{QP3}
\]
All \(2^6\) spin configurations have strictly positive probability. The four distinct physical source labels are
\[
 A=\{a,x,y,z\},
 \qquad\hbox{probe pair }\{a,b\}.
 \tag{QP4}
\]
The extra leaf \(z\) makes this the even four-set relevant to the raw recursion. Its edge to \(a\) depends only on already conditioned source spins and will cancel from the conditional probe expectation. The complementary graph \(H\setminus A\) is the edge on \(\{b,c\}\); it touches precisely the three source sites \(a,x,y\), and does not touch \(z\).

## 2. Exact conditional expectation

Condition on a full source configuration \(\sigma_A=\eta\), with all four labels retained. Summing over \(\sigma_c\) gives
\[
 \sum_{\sigma_c=\pm1}
       e^{\beta\sigma_c(\eta_a+\sigma_b)}
       =2\cosh\{\beta(\eta_a+\sigma_b)\}
       =2\sqrt{\cosh(2\beta)}\,e^{h\eta_a\sigma_b},
 \qquad
 h=\tfrac12\log\cosh(2\beta)
   =\operatorname{arctanh}(\tanh^2\beta)>0.
 \tag{QP5}
\]
Both equalities hold for each of the two possible products \(\eta_a\sigma_b\). The remaining factor \(e^{\beta\eta_a\eta_z}\) does not depend on either unconditioned spin. It cancels from the normalized conditional distribution. Therefore, exactly,
\[
 F(\eta):=E_H[\sigma_a\sigma_b\mid\sigma_A=\eta]
   =\eta_a\tanh(h\eta_a+\beta\eta_x+\beta\eta_y).
 \tag{QP6}
\]
The function is independent of \(\eta_z\) and is even under simultaneous sign reversal. Its unique multilinear expansion consequently has the form
\[
 F(\eta)=c_0+c_{ax}\eta_a\eta_x
               +c_{ay}\eta_a\eta_y+c_{xy}\eta_x\eta_y.
 \tag{QP7}
\]
There are no terms involving \(z\). There is also no quartic term, because the function depends on only three spins and is even.

## 3. A strictly negative physical pair coefficient

Set \(\eta_a=+1\) and evaluate QP6 on the four choices of \((\eta_x,\eta_y)\). The values are
\[
 T_+=\tanh(h+2\beta),\qquad
 T_0=\tanh h,\qquad T_0,\qquad
 T_-=\tanh(h-2\beta).
\]
Thus the coefficient of the actual source pair \(\{x,y\}\) is
\[
 c_{xy}=\tfrac14(T_++T_--2T_0).
 \tag{QP8}
\]
This coefficient extraction uses the unique spin-monomial expansion of the conditional function. It does not change or replace the physical Gibbs law. Full support of that law ensures that equality almost surely on \(\sigma_A\) is equality on every one of the sixteen source configurations.

For any real \(u\),
\[
 \tanh(h+u)+\tanh(h-u)
       =\frac{2\sinh(2h)}{\cosh(2h)+\cosh(2u)},\qquad
 \tanh h=\frac{\sinh(2h)}{\cosh(2h)+1}.
\]
Substitution into QP8 gives the exact sign:
\[
 \boxed{\quad
 c_{xy}
 =-\frac{\sinh(2h)\,\sinh^2(2\beta)}
         {[\cosh(2h)+\cosh(4\beta)]
          [\cosh(2h)+1]}
 <0
 \qquad(0<\beta<\infty).
 \quad}
 \tag{QP9}
\]
Every denominator factor is strictly positive, while \(h>0\) and \(\beta>0\) make the numerator strictly positive before the minus sign. At \(\beta=0\) the coefficient is zero, which is why the strict statement fixes \(\beta>0\). No small-coupling approximation or limiting choice of infinite coupling is involved.

It follows that there do not exist a real constant \(d_0\) and nonnegative coefficients \(d_{ij}\ge0\), for all distinct \(i,j\in A\), such that
\[
 E_H[\sigma_a\sigma_b\mid\sigma_A]
       =d_0+\sum_{\{i,j\}\subset A}d_{ij}\sigma_i\sigma_j
       \quad\hbox{almost surely}.
 \tag{QP10}
\]
The monomials \(1\) and \(\sigma_i\sigma_j\) are linearly independent functions on the full source cube. Any representation QP10 must therefore have \(d_{xy}=c_{xy}<0\). Allowing the constant to have arbitrary sign cannot repair this defect.

## 4. Exact scope and the still-valid raw recursion

The example only refutes extension of the **nonnegative quadratic conditional-coefficient condition** from components touching at most two source sites to all components touching three. The negative term arises from the cubic spin coefficient in the conditional single-spin function \(\tanh(h\eta_a+\beta\eta_x+\beta\eta_y)\), multiplied by the already sourced spin \(\eta_a\). It does not assert a negative covariance under the physical ferromagnetic Gibbs state.

In particular, \(A\) has four sites. Write
\[
 K_4(A)=\sum_{\text{three pairings }P\text{ of }A}
                  \prod_{\{i,j\}\in P}G(i,j)-G(A).
\]
The complete, self-contained fourth-order comparison in [SB Section 2](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-mass-vacuum-square-remainder.md), blob `858e202d49151814556553d45359d31920710184`, gives \(\partial_{J_{ab}}K_4(A)\ge0\) after adding the absent pair as a finite auxiliary coupling and taking its right derivative at zero. Differentiating the three products gives
\[
 \operatorname{Cov}_H(\sigma_A,\sigma_a\sigma_b)
 \le \sum_{\{i,j\}\subset A}
       \operatorname{Cov}_H(\sigma_i\sigma_j,\sigma_a\sigma_b)\,
                               G_H(A\setminus\{i,j\}).
 \tag{QP11}
\]
Here the auxiliary derivative is only a way to state the already known covariance inequality in the original graph. It is not a modification of the counterexample's physical measure. QP11 is the finite four-source raw inequality used in FS9. The tree/cactus raw theorem has this graph in its own stated class as well; no assertion against CR3 is made. The SB argument alone suffices for QP11, so this note does not use an unreviewed cactus proof as an input.

The exact conclusion is therefore a separation between a sufficient conditional-polynomial method and the raw inequality it can sometimes prove. A successful method beyond the two-boundary case must allow cancellations or use a different comparison. This six-vertex example gives no counterexample to a scalar full-hole Laplace ratio, no full-lattice small-loss-tail estimate, no upper inverse-moment control, and no conclusion resolving the original non-Gaussian conformal-limit goal.

All calculations above are finite analytic identities. No web search, spin enumeration, numerical scan, current-count cutoff, symbolic checker, or program rerun was used to derive this example. The separate preserved 120-case exploration was about the unproved six-source raw recursion and is not evidence for QP9. Author-side files for this note are confined to `intake/inverse_loss_frontier/`.
