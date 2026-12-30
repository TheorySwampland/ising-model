# Even local contact under dominated couplings and finite weakening tilts

Date: 2026-10-08, batch 12. Author: root. This author manuscript is awaiting the separately recorded nonauthor review. The original fixed-model non-Gaussian conformal-limit target remains open.

There are two results. First, the fixed-even-local moment theorem EM extends uniformly to finite signed coupling fields dominated in absolute value by the critical positive reference, and to their free-volume local limits. The proof uses the defect unit's normalized four-state clock comparison and a new explicit Fourier majorant for every even Walsh difference. It reproduces the same positive Gaussian polynomial at every moment; it does not assert a signed Ising FKG theorem.

Second, the exact conditional contact action concentrates under the *actual tilted law* whenever the physical coupling path remains in that domination region. For the original critical state this gives, throughout the finite weakening cone, exterior relative entropy of order \(N^{-2}\) in both directions and total variation of order \(N^{-1}\) between the physical tilt and the pure conditional-mean tilt. The contact channel also has a shifted conditional Gaussian approximation with all fixed mixed moments. A nonzero pure trace-free source cannot enter this cone from the homogeneous critical point. No unrestricted tensor-tilt, stress, or spin-field conclusion is inferred.

## 1. Fixed source and scope

The peer input is defect [signed-energy-product.md](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md), blob 4b31d0e121b4678328a042b8ca4518afc62bb4b0, with its [full review](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect/msg/signed-energy-product-review.md), blob ea7d2b39e8d9b95ac7eef359b0dc595babf773ef, and [clock review](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect/msg/clock-comparison-review.md), blob cf6744266139ccba8e8817be3c98dc5d2c19c6a8. All three were read in full. The finite group and normalized comparison were independently reconstructed below. Their attribution is retained; no historical novelty is claimed for the comparison.

The Gaussian two-chaos summation is the already proved [EM theorem](even-moment-response.md), blob 15b12eeb88d2fcd67d4b3a36eda922ee6b9a7141 at the same ref; its finite ordinary Wick bound, EM33–EM38 and source passages are the inherited parts. The exact two-site block geometry and conditional generating function originate in [NC](nonlinear-contact-response.md), blob d4138bc32479214632f4f02bba952ba580b17fae, using the explicitly credited unit 3.3.4 conditional projection. The extension to general bond coefficients needed here is derived directly in §5; NC2's trace-free \(L^2\) bound is not used for that extension.

For the original positive critical free state, write \(G_c(x,y)=\langle\sigma_x\sigma_y\rangle_{\beta_c}^{\mathrm f}\). The only spatial input in this note is
\[
0\le G_c(x,y)\le C(1+|x-y|_\infty)^{-1}.
\tag{DC1}
\]
This is the infrared/MMS upper bound, stated in [Duminil-Copin–Panis, (1.6)](https://arxiv.org/html/2404.05700v2). Its free-state definition and (1.6) were read directly. No critical exponent is assumed. The publisher page for [Ginibre (1970)](https://link.springer.com/article/10.1007/BF01646537) exposes bibliographic data and the abstract; it was read for attribution only. The finite-group proof below is the actual input, with no claim to have inspected an inaccessible example in that paper.

## 2. The finite normalized character comparison

Let \(\Lambda\) be a finite graph, with zero field, free boundary and finite real edge couplings \(\kappa\). Let \(J_e\ge|\kappa_e|\). For two independent Ising replicas at one coupling field, set
\[
z_x=e^{i\theta_x}
=\frac{\sigma_x+\tau_x}{2}
 +i\frac{\tau_x-\sigma_x}{2},
\qquad
\theta_x\in\{0,\pi/2,\pi,3\pi/2\}.
\tag{DC2}
\]
This is a bijection of the four spin pairs, and
\[
\sigma_x\sigma_y+\tau_x\tau_y
=2\cos(\theta_x-\theta_y).
\tag{DC3}
\]
Thus the product Ising law is precisely the clock law with exponent
\(2\sum_e\kappa_e\cos(\theta_x-\theta_y)\).

For an integer charge vector \(q\), put \(f_q(\theta)=\cos(q\cdot\theta)\). The finite clock comparison is
\[
\left|\langle f_q\rangle_\kappa^{\rm clk}\right|
\le\langle f_q\rangle_J^{\rm clk}.
\tag{DC4}
\]
Here and below both normalizers are retained.

For a self-contained check, sample \(a,b\in(\mathbb Z/8\mathbb Z)^\Lambda\) uniformly with matching parity at each coordinate and set
\(\theta=\pi(a+b)/4,\ \phi=\pi(a-b)/4\).
There are 32 allowed pairs per coordinate and exactly two preimages of each pair of four-state angles. This gives independent uniform \(\theta,\phi\). For \(m\) cosine sums/differences, \(r\) of them differences, the addition formulas yield
\[
E_0\prod_{j=1}^m[f_{q_j}(\theta)+\varepsilon_jf_{q_j}(\phi)]
=\frac{2^m(-1)^r}{32^{|\Lambda|}}
\sum_{p\in\{0,1\}^\Lambda}
\left(\sum_{a\equiv p\ (2)}F(a)\right)^2.
\tag{DC5}
\]
\(F\) is the product of the corresponding half-angle cosines and sines. Inversion preserves each parity class and makes its inner sum zero if \(r\) is odd. The expression is nonnegative if \(r\) is even.

In the numerator of
\(\mathcal Z_J\mathcal Z_\kappa
(\langle f_q\rangle_J^{\rm clk}\pm\langle f_q\rangle_\kappa^{\rm clk})\),
expand the exponent as
\[
\sum_e(J_e+\kappa_e)(g_e(\theta)+g_e(\phi))
+\sum_e(J_e-\kappa_e)(g_e(\theta)-g_e(\phi)),
\quad g_e=\cos(\theta_x-\theta_y).
\tag{DC6}
\]
All scalar coefficients are nonnegative and each integrated term is nonnegative by DC5. Absolute convergence follows from the finite graph and bounded characters. Division by the positive mixed product proves DC4. In particular every reference character mean is nonnegative. Inversion symmetry also gives
\(\langle e^{iq\cdot\theta}\rangle_L^{\rm clk}
=\langle f_q\rangle_L^{\rm clk}\)
for every real \(L\). These facts allow formal Fourier coefficient majorization.

## 3. A majorant for every even Walsh difference

Let \(A\) be a nonempty set of distinct vertices with \(|A|=2r\). Set
\(D_A=\sigma_A-\tau_A\).
Using \(\sigma=\cos\theta-\sin\theta\) and
\(\tau=\cos\theta+\sin\theta\), its formal Fourier coefficient at
\((\varepsilon_x)_{x\in A}\in\{\pm1\}^{A}\) is
\[
2^{-r}\left(
e^{i\pi\sum_x\varepsilon_x/4}
-e^{-i\pi\sum_x\varepsilon_x/4}\right).
\tag{DC7}
\]
Its absolute value is \(2^{1-r}\) if
\(\sum_x\varepsilon_x\equiv2\pmod4\), and zero otherwise. Therefore the polynomial obtained by replacing the formal coefficients by their absolute values is
\[
\begin{split}
D_A^+(\theta)
&=2^{1-r}
\sum_{\varepsilon:\,\sum\varepsilon\equiv2\ (4)}
e^{i\sum_{x\in A}\varepsilon_x\theta_x}\\
&=2^{1-r}
\sum_{\substack{B\subset A\\|B|\ {\rm odd}}}
\sigma_B\tau_{A\setminus B}.
\end{split}
\tag{DC8}
\]
To check the second identity, the odd-subset sum equals
\(2^{2r-1}(\prod_{x\in A}\cos\theta_x-\prod_{x\in A}\sin\theta_x)\).
Its Fourier coefficient is
\(\tfrac12[1-(-1)^r\prod_x\varepsilon_x]\), exactly the displayed indicator.
Formal charges can coincide modulo four after products are taken. Combining such terms can only decrease the absolute Fourier coefficient; keeping them separate is legitimate and retains all repeated physical labels.

Consider any finite even spin polynomial
\(Y=\sum_{A\ne\varnothing,\ |A|\ {\rm even}}b_A\sigma_A\),
plus an arbitrary constant. Let \(\Phi,\Psi\) be independent centered Gaussian vectors with covariance \(G_J\), and define the *one fixed comparison polynomial*
\[
\mathscr P_Y(\Phi,\Psi)
=\sum_A |b_A|\,2^{1-|A|/2}
\sum_{\substack{B\subset A\\|B|\ {\rm odd}}}
\Phi_B\Psi_{A\setminus B}.
\tag{DC9}
\]
For every integer \(m\ge1\),
\[
\boxed{
E_\kappa|Y-E_\kappa Y|^{2m}
\le E_J^{\otimes2}
\left(\sum_A|b_A|D_A^+\right)^{2m}
\le E\,\mathscr P_Y^{\,2m}.
}
\tag{DC10}
\]

Indeed Jensen with an independent replica bounds the centered moment by
\(E_\kappa^{\otimes2}(Y(\sigma)-Y(\tau))^{2m}\).
The formal absolute coefficients of this power are bounded by those of
\((\sum_A|b_A|D_A^+)^{2m}\). Apply DC4 charge by charge, with its nonnegative reference character means. DC8 identifies the reference expression as a polynomial with nonnegative coefficients in two *independent positive Ising replicas*. Its monomial means are nonnegative. The ordinary finite ferromagnetic Wick upper bound applies separately to both replicas, including repeated spin labels, and yields the second inequality.

This is not a pointwise inequality \(D_A^2\le(D_A^+)^2\), and it is not a bound by a centered moment in the positive Ising measure. DC10 is an expectation comparison through the clock Fourier cone. The Gaussian vector and its covariance do not depend on \(m\).

## 4. Uniform critical local moment

Fix finitely many even cylinders \(T_\alpha\), with fixed finite support offsets and maximum nonconstant Walsh degree \(d\ge2\). Fix any decay exponent \(q>3\), and allow any finite sampling subset and coefficients
\[
|a_{N,z,\alpha}|
\le L N^{-3}(1+|z|_\infty/N)^{-q},
\qquad
Y_N=\sum_{z,\alpha}a_{N,z,\alpha}T_\alpha(\tau_z\sigma).
\tag{DC11}
\]
On any finite free cubic domain let \(|\kappa_e|\le\beta_c\); use \(J_e=\beta_c\) on its edges. Ferromagnetic domain monotonicity bounds \(G_J\) by \(G_c\). Nonnegative coefficients in the Gaussian Wick formula allow the finite covariance to be replaced by the restrictions of this single full \(G_c\).

Each local polynomial in DC9 is odd in \(\Phi\) and separately odd in \(\Psi\). Its homogeneous Gaussian chaos components have even total degree
\(k=2,4,\ldots,d\), and both color degrees remain odd after any internal contractions. There is no degree-zero component. Wick renormalization leaves only \(k\) cross contractions in the covariance of two degree-\(k\) local components, whence DC1 gives
\[
|\operatorname{Cov}(\mathscr P_{\alpha,z}^{[k]},
                    \mathscr P_{\gamma,w}^{[k]})|
\le C(1+|z-w|_\infty)^{-k}.
\tag{DC12}
\]
All local coefficients and contraction factors are bounded uniformly.

The weighted double sum of the \(k=2\) kernel is \(O(L^2N^{-2})\): for fixed \(z\), split \(|z-w|\le N\) and its complement to bound the inner weighted sum by \(CN\), then sum the remaining weight of order \(N^3\). For \(k\ge4\) the kernel is summable, and the double sum is \(O(L^2N^{-3})\). Thus
\[
\|\mathscr P_N^{[2]}\|_2\le CLN^{-1},
\qquad
\|\mathscr P_N^{[k]}\|_2\le CLN^{-3/2}\quad(k\ge4).
\tag{DC13}
\]
Gaussian hypercontractivity, used only on these Gaussian chaos components, gives
\(\|\mathscr P_N^{[k]}\|_p\le(p-1)^{k/2}\|\mathscr P_N^{[k]}\|_2\).
DC10 and the next larger even integer for a general real \(p\ge2\) prove
\[
\boxed{
\|Y_N-E_\kappa Y_N\|_{L^p(\mu_\kappa)}
\le C_TL\left(\frac pN+\frac{p^{d/2}}{N^{3/2}}\right).
}
\tag{DC14}
\]
The constant may depend on the fixed \(q>3\), and is independent of \(p\), every real \(N\ge1\), the finite volume, the signed field and the sampling subset. The convolution estimate above uses only boundedness and total mass \(O_q(N^3)\) of this weight; it therefore covers both \(q=8\) for contact potentials and \(q=4\) for the raw sources below. A varying local function is allowed if its finite support and Walsh degree are fixed and its Walsh coefficients obey the same envelope. This follows by expanding it in the fixed finite family of Walsh monomials.

At fixed finite source support, bounded-cylinder local convergence passes DC14 to any signed free-volume subsequential limit dominated by the critical reference. Absolute Schwartz sums then follow by source cutoff: the tail has a deterministic bound tending to zero at fixed \(N\), and the Gaussian polynomial tail is Cauchy in every fixed \(L^p\). No uniqueness assertion about a general signed Gibbs field is needed. No infinite-volume partition function is differentiated.

The usual Markov optimization also retains the EM two-scale stretched-exponential tail. The proof does not remove absolute coefficient values, so it still gives only \(O(p\sqrt N)\) for a raw bond sum with coefficients of order \(N^{-3/2}\).

## 5. The physical weakening domain and exact block action

Now the reference law \(\mu_0\) is exactly the prescribed homogeneous critical infinite free state. Fix \(m\) real bond sources
\[
S_{N,j}=\sum_{e=xy}b_{N,j}(e)\sigma_x\sigma_y,
\quad X_{N,j}=S_{N,j}-E_0S_{N,j},
\quad
|b_{N,j}(e)|\le C_hN^{-3/2}(1+|x|_\infty/N)^{-4}.
\tag{DC15}
\]
Each unoriented nearest-neighbor edge occurs once, with a fixed choice of its positive anchor \(x\). The sources may be physical symmetrized tensor coefficients as in NC3, or general bond profiles. The coefficient envelope is sufficient below.

For a fixed \(T<\infty\), define the exact admissible parameter set
\[
\mathcal D_N(T)=
\left\{t\in\mathbb R^m:|t|\le T,\ 
\left|\beta_c+\sum_jt_jb_{N,j}(e)\right|\le\beta_c
\text{ for every }e\right\}.
\tag{DC16}
\]
It is convex and contains zero. In particular every segment \(st,\ 0\le s\le1\), remains admissible. For large \(N\) and bounded \(T\) all these couplings are still positive. The estimate also permits signed endpoint couplings when they occur in the finite-\(N\) set.

At fixed \(N,t\), the actual law
\[
d\mu_{N,t}=\frac{e^{t\cdot X_N}}{Z_X(N,t)}\,d\mu_0,
\qquad Z_X(N,t)=E_0e^{t\cdot X_N},
\tag{DC17}
\]
is well defined because the full source is absolutely summable and bounded. It is the free-volume limit of the finite perturbed couplings in DC16. For this passage one first fixes \(N,t\), takes the outer free volume, and removes finite source cutoffs using their deterministic \(\ell^1\) tails. All source coordinates use the same edge cutoff, so every retained edge keeps its full admissible combination and every other edge keeps \(\beta_c\). None of these fixed-\(N\) Radon–Nikodym bounds is asserted uniform in \(N\).

Use the actual NC blocks at anchors \(12z+4i e_0,\ i=0,1,2\), with the two sites joined in direction \(i\), restricted by \(|12z|_\infty\le N^2\). Let \(\mathcal F_N\) record all spins outside their union. No interaction or observable edge joins two block interiors. DLR gives
\[
X_N=M_N+\sum_B\xi_{N,B},
\qquad
M_N=E_0[X_N\mid\mathcal F_N],
\qquad
E_0[\xi_{N,B}\mid\mathcal F_N]=0.
\tag{DC18}
\]
The block vectors are conditionally independent. Every edge touching a block is assigned once to that block; the remaining edges form the exterior term. This proves DC18 for the general sources DC15 without using isotropy or NC2.

For \(t\) in the fixed ball,
\[
|t\cdot\xi_{N,B}|\le
C_TN^{-3/2}(1+|b_B|/N)^{-4}=:d_{N,B},
\qquad
\sum_Bd_{N,B}^{\,r}\le C_{r,T}N^{3-3r/2}.
\tag{DC19}
\]
The conditional distribution depends on the ten exterior nearest neighbors of the two-site block. Simultaneous reversal of those neighbors and the integrated spins preserves every bond observable.

Define the exact real conditional log action
\[
K_N(t)=\sum_B\ell_{N,B}(t),\qquad
\ell_{N,B}(t)=
\log E_0[e^{t\cdot\xi_{N,B}}\mid\mathcal F_N].
\tag{DC20}
\]
Jensen and the bounded centered exponential estimate give
\[
0\le\ell_{N,B}(t)\le C_TN^{-3}(1+|b_B|/N)^{-8},
\qquad
0\le K_N(t)\le C_T.
\tag{DC21}
\]
Each \(\ell_{N,B}\) is an even function of ten fixed-offset exterior spins, hence has Walsh degree at most ten. Its Walsh coefficients are bounded by its supremum. Applying DC14 under the *actual law* \(\mu_{N,t}\), for \(t\in\mathcal D_N(T)\), therefore proves
\[
\boxed{
\|K_N(t)-E_{N,t}K_N(t)\|_p
\le C_{T,h}\left(\frac pN+\frac{p^5}{N^{3/2}}\right),
\quad
\operatorname{Var}_{N,t}K_N(t)\le C_{T,h}N^{-2}.
}
\tag{DC22}
\]
The record \(\mathcal F_N\) and the conditional kernel in K are still the original \(\mu_0\) ones. Only the law in the norm changes. This is the extra tilted-law input absent from the generic reference-moment calibration in FC.

## 6. Exterior entropy and pressure

Let \(P_{N,t}\) be the exterior marginal of \(\mu_{N,t}\), and let
\[
dQ_{N,t}
=\frac{e^{t\cdot M_N}}{Z_M(N,t)}\,d\mu_0^{\rm out},
\qquad Z_M(N,t)=E_0e^{t\cdot M_N}.
\tag{DC23}
\]
This is a probability on the same complete exterior record. Any deterministic quadratic contact added to its exponent cancels from its normalization.

The finite conditional product gives exactly
\[
E_0[e^{t\cdot X_N}\mid\mathcal F_N]
=e^{t\cdot M_N+K_N(t)},
\qquad
\frac{dQ_{N,t}}{dP_{N,t}}
=\frac{e^{-K_N(t)}}{E_{P_{N,t}}e^{-K_N(t)}}.
\tag{DC24}
\]
Put \(A=K_N(t)-E_{P_{N,t}}K_N(t)\). By DC21, \(A\) is uniformly bounded and centered under P. Taylor's inequality for \(e^{-A}\) gives
\[
0\le D(P_{N,t}\Vert Q_{N,t})
=\log E_Pe^{-A}
\le C_T E_PA^2.
\tag{DC25}
\]
For the reverse entropy,
\[
D(Q_{N,t}\Vert P_{N,t})
=-\frac{E_P[Ae^{-A}]}{E_Pe^{-A}}
-\log E_Pe^{-A}
\le C_TE_PA^2.
\tag{DC26}
\]
Here \(E_PA=0\), \(E_Pe^{-A}\ge1\), and
\(|A(e^{-A}-1)|\le C_TA^2\); no uncontrolled likelihood-ratio moment enters.
DC22 proves, uniformly on the entire admissible set,
\[
\boxed{
D(P_{N,t}\Vert Q_{N,t})+
D(Q_{N,t}\Vert P_{N,t})
\le C_{T,h}N^{-2},
\qquad
\|P_{N,t}-Q_{N,t}\|_{\rm TV}\le C_{T,h}N^{-1}.
}
\tag{DC27}
\]
The TV convention is \(\sup_A|P(A)-Q(A)|\). Boundedness of K also gives, for all real \(p\ge2\),
\[
\left\|\frac{dQ_{N,t}}{dP_{N,t}}-1\right\|_{L^p(P_{N,t})}
\le C_{T,h}\left(\frac pN+\frac{p^5}{N^{3/2}}\right).
\tag{DC28}
\]
The reverse likelihood ratio obeys the analogous estimate. Indeed both likelihood ratios are uniformly bounded, and the centered exponential map is uniformly Lipschitz on the bounded range of K.

The pressure identity is exact:
\[
\boxed{
\log Z_X(N,t)-\log Z_M(N,t)
=E_{N,t}K_N(t)-D(P_{N,t}\Vert Q_{N,t}).
}
\tag{DC29}
\]
In particular the difference from \(E_{N,t}K_N(t)\) is nonpositive and \(O(N^{-2})\).
Let
\[
V_N=\sum_B\operatorname{Cov}_0(\xi_{N,B},\xi_{N,B}\mid\mathcal F_N),
\qquad v_{N,t}=E_{N,t}V_N.
\tag{DC30}
\]
The bounded-block expansion, proved as in NC11 or by bounded real tilted cumulants, gives
\[
K_N(t)=\tfrac12t^{\mathsf T}V_Nt+O_{T,h}(N^{-3/2})
\quad\text{uniformly over the exterior}.
\tag{DC31}
\]
Consequently
\[
\log Z_X-\log Z_M
=\tfrac12t^{\mathsf T}v_{N,t}t+O_{T,h}(N^{-3/2}).
\tag{DC32}
\]
If the cubic conditional contact is retained, its expectation under the actual tilt can be included explicitly, with total remainder \(O(N^{-2})\); the entropy fluctuation is then the dominant guaranteed error.

For comparison with the unperturbed deterministic contact, each entry of \(V_N\) obeys DC14 with degree at most ten and coefficients of order \(N^{-3}\). The raw source DC15, centered under any admissible intermediate law, obeys its degree-two version with \(L=O(N^{3/2})\). Hence
\[
\|V_N-E_{N,st}V_N\|_2\le C_hN^{-1},
\qquad
\|X_{N,j}-E_{N,st}X_{N,j}\|_2\le C_hN^{1/2}.
\tag{DC33}
\]
Differentiate at fixed \(N\) along the bounded actual tilt, then integrate the covariance estimate:
\[
\boxed{\|v_{N,t}-v_{N,0}\|\le C_{T,h}N^{-1/2}.}
\tag{DC34}
\]
Thus replacement by \(v_{N,0}\) in the *pressure* DC32 has the weaker guaranteed error \(O(N^{-1/2})\). This does not degrade DC27: all deterministic contacts cancel in the normalized exterior law.

## 7. The finite-strength conditional Gaussian channel

Write \(I_N=X_N-M_N=\sum_B\xi_{N,B}\), with the original conditional mean still used. Under the actual tilt \(\mu_{N,t}\), the blocks remain conditionally independent and
\[
E_{N,t}[e^{iu\cdot I_N}\mid\mathcal F_N]
=\exp\{K_N(t+iu)-K_N(t)\}.
\tag{DC35}
\]
For fixed bounded real \(t,u\) and sufficiently large \(N\), every block moment-generating function on the needed complex polydisc lies near one. The normalized analytic logarithm, its cubic remainder and DC19 give
\[
K_N(t+iu)-K_N(t)
=iu^{\mathsf T}V_Nt-\tfrac12u^{\mathsf T}V_Nu
+O_{T,u,h}(N^{-3/2}).
\tag{DC36}
\]
DC14 controls the entries of \(V_N-v_{N,t}\) under the actual tilted law by \(O(N^{-1})\). Both exact and Gaussian characteristic exponents have nonpositive real part. Therefore
\[
\boxed{
\left\|
E_{N,t}[e^{iu\cdot I_N}\mid\mathcal F_N]
-\exp\{iu^{\mathsf T}v_{N,t}t-\tfrac12u^{\mathsf T}v_{N,t}u\}
\right\|_1
\le C_{T,u,h}N^{-1}.
}
\tag{DC37}
\]
The same statement holds after multiplication by any exterior random variable bounded by one, including N-dependent records. This is a stable conditional approximation and does not require tightness of \(M_N\).

For every fixed list of coordinate labels, the corresponding conditional moment of \(I_N\) differs in \(L^1(\mu_{N,t})\) by \(O(N^{-1})\) from the moment of
\[
\mathcal N(v_{N,t}t,v_{N,t}).
\tag{DC38}
\]
To check this without differentiating DC37, differentiate the finite block generating function itself. At real t its first cumulant is \(V_Nt+O(N^{-3/2})\), its second is \(V_N+O(N^{-3/2})\), and every fixed cumulant of order at least three is \(O(N^{3-3r/2})\). All these estimates follow from bounded tilted block variables and DC19. The moment-partition formula involves finitely many factors, each uniformly bounded. The Gaussian target moments are polynomials in the entries of \(V_N\); fixed-p DC14 controls their replacement by \(v_{N,t}\). This proves DC38, including repeated coordinate labels. It supplies no high moment of the raw source or of its exterior conditional mean.

For fixed smooth profiles with
\[
b_{N,j}(x,x+e_i)
=N^{-3/2}f_{j,i}(x/N)
+O(N^{-5/2}(1+|x|/N)^{-4}),
\tag{DC39}
\]
where the finitely many \(f_j\) and needed derivatives decay rapidly, the deterministic \(v_{N,0}\) has a Riemann-sum limit. Let \(B^i=\{0,e_i\}\), and let \(E^i_k\) be the sum of the direction-k bonds touching this block. Put
\[
\Gamma^i_{kl}
=E_0\operatorname{Cov}_0(E^i_k,E^i_l\mid\sigma_{(B^i)^c}),
\qquad
v_{rs}=12^{-3}\sum_{i=0}^2\int_{\mathbb R^3}
f_r(u)^{\mathsf T}\Gamma^i f_s(u)\,du.
\tag{DC40}
\]
Each edge touching \(B^i\) is counted once. Translation invariance of the original state, the fixed block offsets, DC39 and the coefficient tails give
\(v_{N,0}=v+O(N^{-1})\); the cutoff \(|12z|_\infty\le N^2\) has a smaller Schwartz tail. Equation DC34 then gives \(v_{N,t}=v+O(N^{-1/2})\), uniformly on admissible bounded t. DC37–DC38 consequently yield the fixed limiting conditional channel \(\mathcal N(vt,v)\), with error \(O(N^{-1/2})\) when expressed using v. At fixed t for which the domination condition holds eventually, this is a full all-real-scale conclusion.

## 8. Boundary of the conclusion and failed extensions

For a pure trace-free physical source NC3, absolute summability permits shifting the sums and gives exactly
\[
\sum_{x,i}b_{N,t,i}(x)
=N^{-3/2}\sum_x\mathbf1^{\mathsf T}(Ph_t)(x/N)=0.
\tag{DC41}
\]
At the homogeneous critical starting point, admissibility in DC16 forces every \(b_{N,t,i}(x)\le0\). A summable nonpositive sequence with total zero vanishes identically. Therefore
\[
\boxed{\text{a nonzero pure trace-free physical tilt is not in }\mathcal D_N(T).}
\tag{DC42}
\]
Adding a thermal weakening component changes that deformation. DC27 is useful on its stated weakening domain; it is not a solution of the original unrestricted tensor finite-tilt problem.

The signed moment theorem also does not hold by a simple comparison with *centered positive Ising moments*. On a triangle with all \(\tanh J_e=1/2\), a positive-reference edge has mean \(2/3\) and variance \(5/9\). Flip the sign of that one edge. Its signed mean is \(-2/7\) and its variance is \(45/49>5/9\). The clock majorant and the Gaussian comparison, rather than a centered reference-moment inequality, are essential. This finite graph calibration is not an example in the homogeneous infinite critical cubic model.

The reference-law rare-event examples in [FC](fourth-contact-response.md) remain valid: they assume no actual tilted-law domination such as DC16/DC22. The present proof adds exactly that model input. It does not infer finite-tilt equivalence from zero-tilt polynomial moments alone.

The exterior measures P and Q differ by a contact action that is bounded uniformly, but Q has effective many-spin interactions and is not asserted to be an ordinary pair Ising law. All applications of the clock theorem are to the actual physical P law, before using its exact likelihood ratio to compare with Q.

Finally, a real TV or entropy estimate on this one-sided domain is not differentiated to claim arbitrary-order response comparison at the critical point. No uniform complex unconditional partition-function control, stress-scale bound, zero spectral atom, fixed-power spin-field law, positive original Binder amplitude, or Möbius covariance is supplied here.

## 9. Review target

The finite author calibration is preserved as [the exact script](../check/dominated_contact_check.py) and [its output](../check/dominated_contact_check.json). It verifies DC8 for all 84 formal charges on sets of size 2, 4 and 6; 48 centered/replica/clock/Gaussian moment chains for all 16 sign patterns of a four-cycle at orders 2, 4 and 6; and the triangle shortcut failure above. All calculations use exact rational arithmetic, with one 10-monomial Gaussian polynomial throughout. These are finite algebra and normalization checks, not a proof of a critical estimate or a substitute for independent review.

The main new algebra to verify is the general even-set factor \(2^{1-r}\) in DC8, formal Fourier majorization with repeated charges, and use of one Gaussian polynomial in DC10. The model passage to DC22 must keep the physical tilted coupling inside DC16; it must not apply domination directly to the effective Q law. The entropy identities DC25–DC29 and the exact pure trace-free obstruction DC41–DC42 should be checked independently. The Gaussian channel uses actual conditional cumulants and does not differentiate a TV statement.
