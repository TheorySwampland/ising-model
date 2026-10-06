# A cooled critical block hierarchy approaches inverse-bubble ratio one third

Date: 2026-10-06. Author: Lacia, four-current lane. Status: complete finite-model construction; [independent full-proof review](critical-block-hierarchy-review.md) passed. This note concerns actual finite zero-field ferromagnetic Ising models and uniform positive sources.

There are finite vertex-transitive ferromagnetic Ising models whose inverse-bubble ratio tends to \(1/3\). Consequently a universal inequality \(\kappa\ge c\,f^{\mathsf T}(G\circ G)^{-1}f\), required for every finite ferromagnetic graph and every nonnegative source, cannot hold with any \(c>1/3\). In particular the coefficient \(1/2\) fails for general finite ferromagnets. The construction uses positive couplings between every pair of blocks and does not give a bounded-degree or nearest-neighbor cubic-lattice counterexample. It proves no universal inequality with coefficient \(1/3\), or with any other positive coefficient.

## Ratio and finite block construction

Let \(H\) be a finite weighted vertex-transitive graph with \(m\) vertices, finite nonnegative Ising couplings, and zero field. Its spin law has full support. With uniform source \(w_i=1\), put

\[
M=\sum_{i=1}^m\sigma_i,\qquad
G_{ij}=\mathbb E_H\sigma_i\sigma_j,\qquad
V=\mathbb E_H M^2,\qquad
\kappa=\frac{3V^2-\mathbb E_HM^4}{2}>0.
\tag{1}
\]

The construction below begins with one spin, for which \(V=\kappa=1\), and only uses subsequent blocks with positive \(\kappa\). Thus strict positivity in (1) can be retained as an explicit hypothesis; no strict form of GHS is needed to initialize or iterate the construction.

Vertex transitivity makes the susceptibility \(\chi=\sum_jG_{ij}=V/m\) and the row bubble \(B=\sum_jG_{ij}^2\) independent of \(i\). Define

\[
C=G\circ G,\qquad F=G\mathbf1=\chi\mathbf1,
\qquad f_i=F_i^2,\qquad
Q=f^{\mathsf T}C^{-1}f=\frac{V^4}{m^3B},
\qquad R(H)=\frac\kappa Q=\frac{\kappa m^3B}{V^4}.
\tag{2}
\]

The inverse exists: full support makes \(G\) positive definite, and the Schur product theorem makes \(G\circ G\) positive definite. The expression for \(Q\) follows from \(C\mathbf1=B\mathbf1\). In particular the diagonal contribution \(G_{ii}^2=1\) is included in \(B\).

Fix a cooling parameter \(A\ge0\). Take \(n\) independent copies of the base block, write their magnetizations as \(M_1,\ldots,M_n\), and set \(S=\sum_{\alpha=1}^n M_\alpha\). Define a new spin measure by

\[
\frac{d\mu_{n,A}}{d\mu_H^{\otimes n}}(\sigma)
=\frac1{\mathcal Z_{n,A}}
\exp\!\left(\frac{J_{n,A}}{2n}S^2\right),
\qquad
J_{n,A}=\frac1{V+A\sqrt\kappa/\sqrt n}>0.
\tag{3}
\]

Expanding \(S^2\) shows that, apart from an irrelevant constant, (3) adds coupling \(J_{n,A}/n\) between every distinct pair of the \(nm\) spins, including pairs in the same block. All original block couplings are retained. This is an actual finite ferromagnetic Ising model with finite positive added couplings. Independent automorphisms of the base blocks and permutations of the blocks act transitively, so the resulting weighted graph is again vertex-transitive. Denote it by \(T_{n,A}(H)\).

## One-level limit

Let \(X_A\) have the probability density

\[
\nu_A(dx)=\frac{e^{-x^4/12-Ax^2/2}}{\int_{\mathbb R}e^{-y^4/12-Ay^2/2}\,dy}\,dx,
\qquad
q_A=\mathbb E X_A^2,\qquad
k_A=\frac{3q_A^2-\mathbb E X_A^4}{2}.
\tag{4}
\]

For a fixed base \(H\) satisfying (1), and fixed \(A\ge0\), the quantities of \(T_{n,A}(H)\) obey

\[
\begin{aligned}
\frac{V_n}{n^{3/2}}&\longrightarrow\frac{q_AV^2}{\sqrt\kappa},\\
\frac{\kappa_n}{n^3}&\longrightarrow\frac{k_AV^4}{\kappa},\\
B_n&\longrightarrow B+\frac{q_A^2V^4}{m^3\kappa}.
\end{aligned}
\tag{5}
\]

Consequently

\[
\boxed{\lim_{n\to\infty}R\bigl(T_{n,A}(H)\bigr)
=a_A R(H)+b_A,\qquad
a_A=\frac{k_A}{q_A^4},\qquad b_A=\frac{k_A}{q_A^2}.}
\tag{6}
\]

If \(k_A>0\), then \(\kappa_n>0\) for every sufficiently large \(n\), so such a finite output can be used as the next base. All limits in (5)–(6) keep the entire base block and \(A\) fixed.

### Exact Gaussian representation and unique saddle

Set

\[
L(h)=\log\mathbb E_H e^{hM},\qquad
\phi(h)=L(h)-\frac V2h^2.
\tag{7}
\]

The Gaussian identity gives the exact finite normalization

\[
\mathcal Z_{n,A}
=\sqrt{\frac{n}{2\pi J_{n,A}}}
\int_{\mathbb R}
\exp\!\left[nL(h)-\frac{n}{2J_{n,A}}h^2\right]dh.
\tag{8}
\]

Under the corresponding joint law, the auxiliary variable \(h\), conditional on all spins, is Gaussian with mean \(J_{n,A}S/n\) and variance \(J_{n,A}/n\). Conditional on \(h\), the blocks are independent and each has the base law tilted by \(e^{hM}\).

The standard GHS inequality applies to the finite ferromagnet in a uniform nonnegative field and gives \(L'''(h)\le0\) for \(h\ge0\); see [Lebowitz, *GHS and other Inequalities*](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf), equation (1.8), printed page 88. Spin-flip symmetry and (1) give

\[
L(h)=\frac V2h^2-\frac\kappa{12}h^4+O(h^6),
\qquad L'''(h)=-2\kappa h+O(h^3).
\tag{9}
\]

Thus \(L''(h)<V\) first for small positive \(h\), and then for every positive \(h\) by GHS monotonicity. Integrating from zero gives \(\phi'(h)<0\) for \(h>0\). Evenness gives \(\phi(h)<0\) for every \(h\ne0\); zero is its unique global maximum. This excludes any competing saddle before applying the local expansion.

For some positive constants depending only on the fixed base, there is \(\eta>0\) such that

\[
\phi(h)\le-c_1h^4\quad(|h|\le\eta),
\qquad
\phi(h)\le-c_2h^2\quad(|h|\ge\eta).
\tag{10}
\]

The first bound follows from (9). For the second, use strict negativity on a compact annulus and \(L(h)\le m|h|\), which gives a quadratic bound for large \(|h|\).

Put \(x=n^{1/4}\kappa^{1/4}h\). By the exact choice in (3), the exponent in (8) is

\[
n\phi\!\left(n^{-1/4}\kappa^{-1/4}x\right)-\frac A2x^2
\longrightarrow-\frac{x^4}{12}-\frac A2x^2.
\tag{11}
\]

Equation (10) gives an integrable majorant of the form \(e^{-c_3x^4}+e^{-c_4x^2}\), also integrable after multiplication by every fixed power of \(|x|\). Dominated convergence proves convergence of the auxiliary variable \(X_n=n^{1/4}\kappa^{1/4}h\) to \(X_A\), with every absolute moment.

The conditional Gaussian representation can be written

\[
X_n=(J_{n,A}V)\frac{\kappa^{1/4}S}{n^{3/4}V}
+\kappa^{1/4}\sqrt{J_{n,A}}\,n^{-1/4}Z,
\tag{12}
\]

where \(Z\) is standard Gaussian and independent of the spin configuration in this representation. Since \(J_{n,A}V\to1\), the scaled magnetization \(\kappa^{1/4}S/(n^{3/4}V)\) also converges to \(X_A\) with every absolute moment. Its second and fourth moments prove the first two limits in (5).

### Row bubble with its diagonal retained

Vertex transitivity holds in the uniformly tilted base measure. Therefore its one-site mean is

\[
u(h)=\mathbb E_{H,h}\sigma_i=\frac{L'(h)}m
=\frac Vm h+O(h^3).
\tag{13}
\]

For sites in distinct blocks, conditional independence gives the common correlation

\[
g_{\mathrm{out},n}=\mathbb E[u(h)^2]
=\frac{q_AV^2}{m^2\sqrt{n\kappa}}+o(n^{-1/2}).
\tag{14}
\]

Here the error from replacing \(u(h)^2\) by \((Vh/m)^2\) is \(O(\mathbb Eh^4)=O(n^{-1})\). A global bound by a constant times \(h^4\) follows from the local expansion and \(|u(h)|\le1\) outside a neighborhood of \(h=0\); the moment convergence above supplies the bound on \(\mathbb Eh^4\).

For two sites \(i,j\) in the same block,

\[
g_{\mathrm{in},n}(i,j)=\mathbb E\bigl[\mathbb E_{H,h}(\sigma_i\sigma_j)\bigr]
\longrightarrow G_{ij},
\tag{15}
\]

because \(h\to0\) in probability and the integrand is bounded and continuous. In particular \(g_{\mathrm{in},n}(i,i)=1\) exactly. A row of the new bubble has exactly \(m\) same-block terms and \((n-1)m\) other-block terms, so

\[
B_n=\sum_{j=1}^m g_{\mathrm{in},n}(i,j)^2
+(n-1)m\,g_{\mathrm{out},n}^2
\longrightarrow B+\frac{q_A^2V^4}{m^3\kappa}.
\tag{16}
\]

Substituting (5) and the new vertex count \(nm\) into (2) proves (6). The retained first term in (16) is precisely what produces \(a_A R(H)\); discarding it would give an incorrect iteration.

## Cooling limit and coefficient one third

Let \(A\to\infty\), put \(\epsilon=A^{-2}\), and rescale \(Y=\sqrt A\,X_A\). Relative to a standard Gaussian variable \(Z\), the density of \(Y\) is proportional to \(e^{-\epsilon Z^4/12}\). Define \(s(\epsilon)=\mathbb EY^2=Aq_A\). Gaussian moments give

\[
\begin{aligned}
\mathbb E e^{-\epsilon Z^4/12}
&=1-\frac\epsilon4+\frac{35}{96}\epsilon^2-\frac{385}{384}\epsilon^3
+\frac{25025}{6144}\epsilon^4+O(\epsilon^5),\\
\mathbb E Z^2e^{-\epsilon Z^4/12}
&=1-\frac{5\epsilon}4+\frac{105}{32}\epsilon^2-\frac{5005}{384}\epsilon^3
+\frac{425425}{6144}\epsilon^4+O(\epsilon^5).
\end{aligned}
\tag{17}
\]

These are expansions with controlled remainders: for \(t\ge0\), truncating \(e^{-t}\) after degree four has absolute error at most \(t^5/5!\), and the required Gaussian moments are finite. The denominator stays bounded away from zero for small \(\epsilon\), so division is valid and gives

\[
s(\epsilon)=1-\epsilon+\frac83\epsilon^2-11\epsilon^3
+\frac{544}{9}\epsilon^4+O(\epsilon^5).
\tag{18}
\]

Integration by parts in (4) gives the exact identity \(\mathbb EX_A^4=3-3Aq_A=3(1-s)\). Hence

\[
\begin{aligned}
q_A&=A^{-1}s(\epsilon),\\
k_A&=\frac32\bigl[\epsilon s(\epsilon)^2+s(\epsilon)-1\bigr]
=A^{-4}\left[1-7\epsilon+\frac{149}{3}\epsilon^2+O(\epsilon^3)\right],\\
a_A&=1-3\epsilon+21\epsilon^2+O(\epsilon^3),\\
b_A&=\epsilon-5\epsilon^2+O(\epsilon^3).
\end{aligned}
\tag{19}
\]

In particular, for every sufficiently large fixed \(A\),

\[
k_A>0,\qquad 0<a_A<1,\qquad
r_*(A):=\frac{b_A}{1-a_A}
=\frac13+\frac23A^{-2}+O(A^{-4})
\longrightarrow\frac13.
\tag{20}
\]

The conclusion uses a strict contraction for each fixed \(A\); its contraction factor tends to one as \(A\to\infty\). No uniform contraction, uniform Laplace error, or simultaneous block-size limit is asserted.

## Finite hierarchy and quantifier

Fix a sufficiently large \(A\) for (20). Starting with a single spin, the ideal scalar iteration of (6) is

\[
r_0=1,\qquad r_{j+1}=a_A r_j+b_A,
\qquad r_j=r_*(A)+a_A^j[1-r_*(A)].
\tag{21}
\]

For every fixed depth \(\ell\) and tolerance \(\delta>0\), these values can be approximated by actual finite graphs. Begin with the one-spin graph \(H_0\). Once the finite block \(H_{j-1}\) has been chosen, choose a finite \(n_j\) sufficiently large that \(\kappa(H_j)>0\) and

\[
H_j=T_{n_j,A}(H_{j-1}),\qquad
\left|R(H_j)-\{a_A R(H_{j-1})+b_A\}\right|
<\delta(1-a_A).
\tag{22}
\]

This is possible by (5)–(6), with that entire finite base held fixed. Iteration of the error bound gives \(|R(H_\ell)-r_\ell|<\delta\). Every graph chosen in this procedure is finite, vertex-transitive, and ferromagnetic, and its source is the uniform positive vector.

For any \(c>1/3\), first choose a finite \(A\) so large that \(r_*(A)<c\). Then choose a finite depth \(\ell\) so that \(r_\ell<c\), and choose the positive tolerance in (22) smaller than \(c-r_\ell\). The resulting finite graph satisfies

\[
\boxed{\kappa(H_\ell)<c\,f^{\mathsf T}(G\circ G)^{-1}f.}
\tag{23}
\]

Equivalently, taking \(A\to\infty\), then selecting sufficient finite depth and sufficiently accurate finite block sizes at each stage, produces a diagonal sequence of actual finite graphs with \(R\to1/3\). The construction makes no replacement of a finite block by an infinite block inside a subsequent Gaussian integral.

## Central-window calibration and scope

At \(A=0\), the same one-level formula gives

\[
q_0=\sqrt{12}\,\frac{\Gamma(3/4)}{\Gamma(1/4)},\qquad
\mathbb EX_0^4=3,\qquad k_0=\frac{3q_0^2-3}{2},
\tag{24}
\]

and numerical values

\[
a_0\simeq0.2960084827,\qquad
b_0\simeq0.4057801924,\qquad
\frac{b_0}{1-a_0}\simeq0.5763992639.
\tag{25}
\]

These central-window values explain why iterating only the uncooled critical construction does not reach the coefficient \(1/2\). The cooled construction (17)–(23) yields the stronger ceiling \(1/3\) by a controlled asymptotic argument, rather than by a decimal sign test.

Unlike the formal tensor example in [the quartic slice obstruction](quartic-slice-obstruction.md), every tensor here is the actual spin fourth-cumulant tensor of the displayed finite ferromagnet. The conclusion still has a specific scope: the graphs have growing degree and block-dependent couplings. It does not determine the inverse-bubble ratio of the critical nearest-neighbor \(\mathbb Z^3\) model, does not prove that \(1/3\) is an attainable universal lower bound, and does not establish the positive critical quartic required by the exploration. The finite counterexample excludes any proposed general-graph coefficient strictly larger than \(1/3\).

The later [overlap hierarchy obstruction](overlap-hierarchy-obstruction.md), with [independent review](overlap-hierarchy-review.md), uses the same actual finite enlargement but retains a second overlap statistic. It makes the squared norm of the full replica predictor arbitrarily large relative to the fourth defect. This disproves every finite-constant upper bound on that stronger quantity; it leaves the linear-overlap inverse-bubble form studied here distinct.

The separate [augmented-current calculation](critical-block-augmentation.md), with [independent review](critical-block-augmentation-review.md), bounds the actual augmented intersection ratio by six along sufficiently accurately realized finite stages. The same finite choices can satisfy the overlap-growth conditions, so the full overlap predictor can be arbitrarily large relative to the defect while augmented intersection remains below six times that defect. The result concerns this hierarchy, not arbitrary finite ferromagnets.
