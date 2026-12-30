# Sparse masks: convergence of the complete microscopic linear predictor

2026-10-07，Ising 3.3.3。SM1–SM31 已通过[完整非作者复核](../../../../../../work/review-sparse-mask-complete-linear.md)，接续 [SL 稀疏记录](../../../../../../work/sparse-plane-linear-observation.md)和 [WN 三测试立方证书](../../../../../../work/weak-noise-cubic-certificate.md)。根代理已全文读取冻结候选及独立审查，重算全部新接口后采用；数学正文未改。WN 及其审查已实际发布于 `6dc00a231a919c0e14409be40a81942f2d7755f3`，下文来源表中的相同 local blob 对应这些已发布对象。

The main theorem uses the actual two-point hypotheses (P), (R), and \(1<p<2\). It does not require a Gaussian spin law, four-point information, reflection reconstruction, or a non-Gaussianity premise. The final cubic corollary additionally imports WN's explicitly conditional actual-law setting.

## 1. Actual experiment and the statement

Let \(\mu_N\) be the nearest-neighbor zero-field ferromagnetic Ising measure at the finite critical coupling \(\beta_c\), with free boundary in the lattice cube \(\Lambda_N\subset\mathbb Z^3\). Let \(\mu\) be its prescribed infinite-volume free-state limit, and write
\[
G(x)=E_\mu[\sigma_0\sigma_x].
\]
Assume
\[
G(x)\le C(1+|x|)^{-p},\qquad 1<p=2\Delta<2,
\tag{SM1-P}
\]
and, on a specified real-mesh sequence \(a\downarrow0\),
\[
c^2a^{-p}G(x)\longrightarrow |ax|^{-p}
\quad\hbox{locally uniformly for }ax\ne0,\qquad c>0.
\tag{SM1-R}
\]
All mesh limits below use this sequence. These are SL8's conditional two-point hypotheses; a full power-law scaling theorem for the original critical model is not being assumed proved.

Fix nonzero nonnegative \(f\in C_c^\infty((0,\infty)\times\mathbb R^2)\), at positive distance from the plane, and nonzero nonnegative \(\rho\in C_c^\infty(\mathbb R^2)\). Put
\[
X_a=ca^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,\qquad
F_{a,N,z}=E_N[X_a\sigma_{(0,z)}].
\tag{SM2}
\]
For each \(a\), the outer box is first large enough to contain both fixed rescaled supports. At a fixed strength \(\alpha>0\), take independent Bernoulli masks, independent of all spins, with
\[
\pi_{a,z}=1-\exp\{-\alpha c^2a^{2-p}\rho(az)\},\qquad
B_a=\{z:B_{a,z}=1\}.
\tag{SM3}
\]
Only finitely many sites have nonzero reveal probability at any fixed \(a\). The complete record is \((B_a,\sigma_{B_a})\). For a fixed smooth plane test \(g\), define
\[
Z_{a,N}(g)=\frac{a^\Delta}{\alpha c}
\sum_{z\in B_a}g(az)\sigma_{(0,z)}.
\tag{SM4}
\]
The infinite-state versions are denoted by \(F_{a,z}\) and \(Z_a(g)\).

For each mask \(B\), let \(G_{N,B}\) be the matrix with entries
\(E_N[\sigma_{(0,z)}\sigma_{(0,w)}]\), \(z,w\in B\), and let \(F_{a,N,B}\) be the corresponding column vector. Define
\[
L_{a,N,B}=F_{a,N,B}^{\,T}G_{N,B}^{-1}\sigma_B,\qquad
\mathcal Q_{a,N}(\alpha)=E_B\!\left[
F_{a,N,B}^{\,T}G_{N,B}^{-1}F_{a,N,B}\right].
\tag{SM5}
\]
For the empty mask all these expressions are zero. The inverse exists with a uniform bound proved below. Expectations involving \(L\) include both spins and the mask.

This is the actual best linear predictor separately for **each realized mask**. Every coefficient may be an arbitrary function of the full mask, but cannot depend additionally on the revealed spin values. No averaged covariance matrix is inverted in SM5. An affine term depending only on the mask cannot help: zero-field spin-flip symmetry and mask independence give \(E_N[X_a\mid B]=E_N[\sigma_z\mid B]=0\), so adding that term reduces the prediction score by its squared norm.

Use the continuum Hilbert space and operator
\[
H=L^2(\rho(z)\,dz),\qquad
(Cg)(z)=\int |z-y|^{-p}\rho(y)g(y)\,dy,
\tag{SM6}
\]
\[
v(z)=\int f(t,y)(t^2+|y-z|^2)^{-p/2}\,dt\,dy,\qquad
g_\alpha=(I+\alpha C)^{-1}v.
\tag{SM7}
\]
The operator \(C\) is bounded, positive and self-adjoint on \(H\): the compact-support Schur bound uses \(p<2\), and positivity follows from the Riesz covariance in SL10. The function \(v\) is smooth. The vector \(g_\alpha\) is initially only an \(H\) equivalence class. It will never be evaluated on the lattice.

**Complete microscopic linear prediction theorem.** For every fixed \(\alpha>0\),
\[
\boxed{\ \lim_{a\downarrow0}\lim_{N\to\infty}
\mathcal Q_{a,N}(\alpha)
=Q_\alpha:=\alpha\langle v,(I+\alpha C)^{-1}v\rangle_H.\ }
\tag{SM8}
\]
There is no restriction to mask-independent coefficients in the left side.

More precisely, choose any fixed smooth sequence \(g_j\in C_c^\infty(\mathbb R^2)\) converging to \(g_\alpha\) in \(H\). Then
\[
\boxed{\ \lim_{j\to\infty}\lim_{a\downarrow0}\lim_{N\to\infty}
E_N\left|L_{a,N,B_a}-\alpha Z_{a,N}(g_j)\right|^2=0.\ }
\tag{SM9}
\]
Thus, for every already fixed joint actual body/plane law \((\Phi,\tau)\) in SL14, the joint linear-record limit also identifies \(L\) as
\[
\ell_\alpha=Z_\alpha(\alpha g_\alpha),\qquad
Z_\alpha(g)=\tau(\rho g)+\alpha^{-1/2}W_\rho(g).
\tag{SM10}
\]
Here \(W_\rho\) is independent of the entire selected body/plane law, as in SL. This is an annealed statement about the optimizers from all masks. It is not a uniform or almost-sure estimate for every individual mask.

## 2. Uniform covariance positivity and the finite projection identity

Set
\[
\eta=\frac12\operatorname{sech}^2(6\beta_c)>0.
\]
For every finite free box, every finite subset \(B\) of plane sites in that box, and every real coefficient vector \(u\),
\[
u^T G_{N,B}u\ge \eta\sum_{z\in B}u_z^2.
\tag{SM11}
\]

Here is the complete finite-energy proof of the LP10 input. Divide \(B\) by the lattice checkerboard parity. Condition on all spins except those in its even class. There are no nearest-neighbor edges within that unconditioned class, so its conditional spins are independent. Each conditional field has absolute value at most \(6\beta_c\), including boundary sites with fewer neighbors. The conditional variance of each remaining spin is at least \(\operatorname{sech}^2(6\beta_c)\). The odd contribution to \(\sum_Bu_z\sigma_z\) is constant under this conditioning. The variance decomposition therefore gives
\[
\operatorname{Var}_N\!\left(\sum_Bu_z\sigma_z\right)
\ge \operatorname{sech}^2(6\beta_c)\sum_{B\ {\rm even}}u_z^2.
\]
Conditioning outside the odd class gives the corresponding odd bound. Adding these two inequalities proves SM11. All single-spin means vanish in the original zero-field measure, so its variance matrix is exactly \(G_{N,B}\). The constant is independent of \(N,B\), their sizes, and the signs of the coefficients. Passing a fixed finite matrix to its infinite-state limit gives the same bound there.

For a square-integrable record predictor \(P\), write its score
\[
\mathcal J_{a,N}(P)=2E_N[X_aP]-E_N[P^2].
\]
For each fixed mask \(B\), elementary positive-matrix projection shows that SM5 is the maximizing linear predictor and its score equals its second moment. If \(u_B\) is any trial vector and
\[
r_B=F_{a,N,B}-G_{N,B}u_B,
\]
then the **exact** conditional gap is
\[
F_{a,N,B}^{\,T}G_{N,B}^{-1}F_{a,N,B}
-\left(2F_{a,N,B}^{\,T}u_B-u_B^TG_{N,B}u_B\right)
=r_B^TG_{N,B}^{-1}r_B.
\]
After averaging over \(B\), SM11 gives
\[
\boxed{\quad
\mathcal Q_{a,N}-\mathcal J_{a,N}\!\left(\sum_{z\in B}u_{B,z}\sigma_z\right)
=E_N\left|L_{a,N,B}-\sum_{z\in B}u_{B,z}\sigma_z\right|^2
=E_B[r_B^TG_{N,B}^{-1}r_B]
\le\eta^{-1}E_B\|r_B\|_{\ell^2(B)}^2.
\quad}
\tag{SM12}
\]
This controls the inverse of each actual observed covariance matrix before averaging. There is no Gaussian regression assumption: a covariance matrix always defines the best linear projection, even when the full conditional mean is nonlinear.

### The outer-volume limit is taken at fixed mesh

At a fixed \(a\), both the source support and the set of possible reveals are finite. There are consequently finitely many possible masks. Every entry of \(F_{a,N,B}\) and \(G_{N,B}\) converges to the corresponding infinite-free-state entry as \(N\to\infty\). The inverse map is continuous on matrices bounded below by \(\eta I\). The finite sum over all masks therefore gives
\[
\lim_{N\to\infty}\mathcal Q_{a,N}
=\mathcal Q_a:=E_B[F_{a,B}^{\,T}G_B^{-1}F_{a,B}].
\tag{SM13}
\]
The score, the residual identity SM12, and the joint law of every fixed finite spin collection with \(L_{a,N,B}\) have the same fixed-\(a\) limit. The number of masks is allowed to grow later as \(a\downarrow0\); no bound uniform in that number is needed to pass this first limit.

Write \(L_{a,B}=F_{a,B}^{\,T}G_B^{-1}\sigma_B\) for the corresponding infinite-state predictor.

Thus the rest of the main proof takes place in the translation-invariant infinite free state. All final statements restore the order \(N\to\infty\) first. No infinite-plane inverse, graph-core limit, or interchange of \(N\) and \(a\) is being used.

## 3. An exact residual formula for a fixed smooth trial

Fix one \(g\in C_c^\infty(\mathbb R^2)\), independently of the mesh. For each mask use the coefficients
\[
u_{a,z}=\frac{a^\Delta}{c}g(az)\quad(z\in B_a).
\]
The resulting predictor is exactly \(\alpha Z_a(g)\). Define
\[
v_{a,z}=ca^{-\Delta}F_{a,z},\qquad
D_{a,z}(g)=\sum_{w\ne z}\pi_{a,w}G(0,z-w)g(aw).
\tag{SM14}
\]
Separated Riemann sums from SM1-P/R imply
\[
\sup_{az\in K}|v_{a,z}-v(az)|\longrightarrow0
\tag{SM15}
\]
for every fixed compact plane set \(K\), in particular for the observation support. Indeed \(v_{a,z}=c^2a^{3-p}\sum_xf(ax)G(x-(0,z))\); the body/plane separation keeps every contributing rescaled displacement away from zero, so the convergence is uniform in \(az\in K\). The source sum is over a fixed compact rescaled set.

Since \(G(0)=1\), the residual at an observed site is
\[
r_{a,z}=\frac{a^\Delta}{c}
\left[
v_{a,z}-g(az)
-\sum_{w\ne z}B_{a,w}G(0,z-w)g(aw)
\right],\qquad B_{a,z}=1.
\tag{SM16}
\]
The diagonal term \(g(az)\) must be retained: that deterministic diagonal is exactly the \(I\) in the continuum resolvent. The off-diagonal random sum has, conditionally on \(B_{a,z}=1\), mean \(D_{a,z}(g)\) and variance
\[
V_{a,z}(g)=
\sum_{w\ne z}\pi_{a,w}(1-\pi_{a,w})G(0,z-w)^2g(aw)^2.
\tag{SM17}
\]
These formulas concern only the independent mask variables. The residual is a deterministic function of the mask and of the original two-point functions, so no conditional spin-covariance estimate is needed.

Conditioning on each \(B_{a,z}=1\) now gives the exact square identity
\[
\boxed{\quad
E_B\|r_{a,B}\|_{\ell^2(B)}^2
=\frac{a^p}{c^2}\sum_z\pi_{a,z}
\left[
\bigl(v_{a,z}-g(az)-D_{a,z}(g)\bigr)^2
+V_{a,z}(g)
\right].
\quad}
\tag{SM18}
\]
Terms with \(\pi_{a,z}=0\) simply vanish. Signed values of \(g\) cause no change: independent centered Bernoulli cross terms are zero and the variance contains \(g^2\).

## 4. Uniform mean quadrature and vanishing mask fluctuation

The following two estimates hold for every fixed smooth \(g\):
\[
\sup_{az\in\operatorname{supp}\rho}
|D_{a,z}(g)-\alpha(Cg)(az)|\longrightarrow0,
\tag{SM19}
\]
\[
\sup_z V_{a,z}(g)\le C_{\alpha,c,\rho,g}\,a^{2-p}
\sum_{r\in\mathbb Z^2}G(0,r)^2
\longrightarrow0.
\tag{SM20}
\]

We give all parts of these estimates. In two plane dimensions, SM1-P implies
\[
\sum_{|r|\le R}G(0,r)\le C(1+R)^{2-p},\qquad
S_2:=\sum_{r\in\mathbb Z^2}G(0,r)^2<\infty.
\tag{SM21}
\]
For the second statement, the shell of radius \(m\) contains \(O(m+1)\) sites and its contribution is \(O((m+1)^{1-2p})\); this is summable precisely when \(p>1\). It is the square sum of the **original lattice-plane** covariance. There is no assertion that the square of the continuum Riesz kernel is locally integrable on the plane.

Put \(t_a=\alpha c^2a^{2-p}\). The elementary inequality
\(0\le t_a\rho-(1-e^{-t_a\rho})\le t_a^2\rho^2/2\)
gives, uniformly for \(az\) in the observation support,
\[
\left|D_{a,z}(g)-
\alpha c^2a^{2-p}\sum_{w\ne z}G(0,z-w)\rho(aw)g(aw)\right|
\le C a^{4-2p}\sum_{|r|\le C/a}G(0,r)
\le C a^{2-p}.
\]
Only fixed compact rescaled supports are involved. For the remaining sum, write its kernel as \(c^2a^{-p}G(0,z-w)\), with a Riemann-sum factor \(\alpha a^2\).

To treat the singularity uniformly, insert a smooth displacement cutoff which is zero for \(|a(z-w)|\le\varepsilon\) and one for \(|a(z-w)|\ge2\varepsilon\). The omitted lattice part is bounded by
\[
C a^{2-p}\sum_{0<|r|\le2\varepsilon/a}G(0,r)
\le C\varepsilon^{2-p}
\]
for all sufficiently small \(a\) at each fixed \(\varepsilon>0\). The corresponding continuum integral over \(|z-y|\le2\varepsilon\) has the same bound. Away from that neighborhood, SM1-R permits uniform replacement by \(|az-aw|^{-p}\). The resulting compact, continuously cut-off Riemann sums converge uniformly in the external parameter \(az\). One may see the uniformity directly from the uniform continuity of the cutoff integrand on the compact set of pairs \((az,aw)\). First send \(a\) to zero, then \(\varepsilon\) to zero. This proves SM19 and also shows that \(Cg\) is continuous on the observation support. The omitted expected diagonal term is at most \(C a^{2-p}\); it does not replace the full observed diagonal in SM16.

Finally, \(\pi_{a,w}\le C_{\alpha,c,\rho}a^{2-p}\) and \(\|g\|_\infty<\infty\). Substitution into the exact variance SM17 gives SM20 using SM21. This is the source of the new simplification: each local off-diagonal fluctuation is multiplied by the sparse reveal probability, whereas the unthinned lattice square sum is finite.

The coefficient measure in SM18 satisfies
\[
\frac{a^p}{c^2}\sum_z\pi_{a,z}\delta_{az}
\ \Longrightarrow\ \alpha\rho(z)\,dz,
\qquad
\sup_{a\le1}\frac{a^p}{c^2}\sum_z\pi_{a,z}<\infty.
\tag{SM22}
\]
Its proof is the same first-order expansion of \(\pi\) and a compact Riemann sum. The probability-linearization error is \(O(a^{2-p})\) against a bounded fixed continuous test; the remaining Riemann-sum error tends to zero, with no rate needed. Inserting SM15, SM19, SM20 into SM18 therefore proves the decisive identity
\[
\boxed{\quad
\lim_{a\downarrow0}E_B\|r_{a,B}\|_{\ell^2(B)}^2
=\alpha\|v-(I+\alpha C)g\|_H^2.
\quad}
\tag{SM23}
\]
The fluctuation contribution tends to zero at rate \(O(a^{2-p})\); no rate is asserted for the mean error in SM19 because SM1-R supplies none. All constants in this proof may depend on the fixed test \(g\) and the fixed strength \(\alpha\).

## 5. Smooth approximation closes the full mask-adaptive optimum

For a fixed smooth \(g\), either SL14 and its second-moment bounds, or direct expansion of the two exact mask moments, gives
\[
\lim_{a\downarrow0}\mathcal J_a(\alpha Z_a(g))
=j_\alpha(g)
:=2\alpha\langle v,g\rangle_H
-\alpha\|g\|_H^2-\alpha^2\langle g,Cg\rangle_H.
\tag{SM24}
\]
For completeness, the cross moment is
\[
E[X_a\,\alpha Z_a(g)]
=\frac{a^p}{c^2}\sum_z\pi_{a,z}v_{a,z}g(az)
\longrightarrow\alpha\langle v,g\rangle_H.
\]
The trial second moment has a diagonal contribution
\((a^p/c^2)\sum_z\pi_{a,z}g(az)^2\to\alpha\|g\|_H^2\).
Its off-diagonal contribution is
\[
\frac{a^p}{c^2}\sum_z\pi_{a,z}g(az)D_{a,z}(g)
\longrightarrow\alpha^2\langle g,Cg\rangle_H
\]
by SM19 and SM22. These calculations allow arbitrary signs of \(g\) and use no DSS bound for a signed source.

Combining SM12, SM23 and SM24, for **every fixed smooth \(g\)**,
\[
j_\alpha(g)\le\liminf_a\mathcal Q_a
\le\limsup_a\mathcal Q_a
\le j_\alpha(g)+\eta^{-1}\alpha\|v-(I+\alpha C)g\|_H^2.
\tag{SM25}
\]
The two sides use different allowable choices of \(g\) if desired.

Smooth compact tests are dense in \(H\). Choose \(g_j\to g_\alpha\) in \(H\), where the resolvent vector is the equivalence class in SM7. Since \(C\) is bounded,
\[
\|v-(I+\alpha C)g_j\|_H\longrightarrow0,
\qquad
j_\alpha(g_j)\longrightarrow Q_\alpha.
\]
Take the mesh limit for each fixed \(j\) in SM25 and only then send \(j\) to infinity. This proves SM8. At no step is a nonsmooth inverse vector sampled on the lattice, and there is no exchange of a supremum over microscopic coefficients with a mesh limit.

There is also an exact limiting form of the approximation error. Once SM8 is known, the equality in SM12 and SM24 gives, for any fixed smooth \(g\),
\[
\begin{split}
\lim_{a\downarrow0}\lim_{N\to\infty}
E_N|L_{a,N,B_a}-\alpha Z_{a,N}(g)|^2
&=Q_\alpha-j_\alpha(g)\\
&=\alpha\langle g-g_\alpha,(I+\alpha C)(g-g_\alpha)\rangle_H.
\end{split}
\tag{SM26}
\]
The last equality is completion of the square using
\((I+\alpha C)g_\alpha=v\). Taking \(g=g_j\) proves SM9.

### Joint law, without a common finite-volume probability space

Select any actual joint body/plane law \((\Phi,\tau)\) on the same mesh sequence, as in SL. For each fixed \(j\), SL14 identifies the joint limit of the body, plane and record fields together with \(\alpha Z_a(g_j)\). In the limit,
\[
E|\alpha Z_\alpha(g_j)-\ell_\alpha|^2
=\alpha\langle g_j-g_\alpha,(I+\alpha C)(g_j-g_\alpha)\rangle_H
\longrightarrow0.
\]
SM26 supplies the matching annealed approximation before taking the limit. Hence
\[
(\Phi_a,\tau_a,Z_a,L_{a,B_a})
\ \Rightarrow\ 
(\Phi,\tau,Z_\alpha,\ell_\alpha)
\tag{SM27}
\]
after the fixed-\(a\) outer-volume limit.

One explicit identification argument uses bounded cylinder functions of the three fields and \(e^{itL}\). Replacing \(L_{a,B_a}\) by \(\alpha Z_a(g_j)\) changes the corresponding expectation by at most the cylinder bound times \(|t|\,(E|L_{a,B_a}-\alpha Z_a(g_j)|^2)^{1/2}\). First take the mesh limit, then send \(j\to\infty\). This identifies every finite collection of field tests jointly with \(L\). The fields have the strong-Schwartz-dual tightness already proved in SL; the scalar \(L\) is tight because \(E L^2=\mathcal Q_a\le E X_a^2\), whose covariance bound is uniform. Their product is therefore tight, and the same countable separating tests and compact Hilbert realizations used in SL identify the joint law in the product of the strong duals and \(\mathbb R\).

This proof asserts convergence in law and convergence of the displayed second moments. It does not claim literal \(L^2\) convergence of random variables on different finite Gibbs spaces, nor bounds for every higher moment of the optimal, growing regression vector.

## 6. Consequence for the fixed cubic certificate

This section uses the additional actual-law hypotheses and the reviewed conclusions of WN1–WN24. Keep its same fixed positive \(f,\rho,h\), the same selected analytic body/trace law, and the same fixed strength \(\alpha\). Write
\[
Y=\tau(\rho h),\qquad n=\int\rho h^2>0,\qquad
A=-\kappa_4(\Phi(f),Y,Y,Y).
\]
WN6 proves \(A>0\) for every such fixed positive probe if that actual law is non-Gaussian; it does not prove that the law is non-Gaussian.

Let \(P_\alpha\) be WN17's polynomial in its three fixed smooth record tests \(h_0,h_1,h\). Let \(P_{a,N,\alpha}\) be the identical polynomial applied to the actual record SM4, with the fixed limiting coefficients used in WN22–WN24. WN23 supplies all fixed polynomial moments needed for its score, in the order \(N\to\infty\), then \(a\downarrow0\). The new theorem identifies the complete mask-adaptive linear baseline in that same order. Therefore
\[
\boxed{\quad
\lim_{a\downarrow0}\lim_{N\to\infty}
\left[\mathcal J_{a,N}(P_{a,N,\alpha})-\mathcal Q_{a,N}(\alpha)\right]
=\mathcal J_\alpha(P_\alpha)-Q_\alpha.
\quad}
\tag{SM28}
\]
In contrast to the earlier scope of WN24, the left side now compares with **all linear coefficient choices depending on the full microscopic mask**.

For the true finite posterior
\(M_{a,N}=E_N[X_a\mid B_a,\sigma_{B_a}]\), the exact finite identity is
\[
\boxed{\quad
E_N|M_{a,N}-L_{a,N,B_a}|^2
-E_N|M_{a,N}-P_{a,N,\alpha}|^2
=\mathcal J_{a,N}(P_{a,N,\alpha})-\mathcal Q_{a,N}(\alpha).
\quad}
\tag{SM29}
\]
Indeed every record-measurable predictor \(P\) has score
\(E_N M_{a,N}^2-E_N|M_{a,N}-P|^2\), and the conditional linear optimizer has score \(\mathcal Q_{a,N}\). Thus SM28–SM29 require no convergence of \(M_{a,N}\), its complete likelihood, or its second moment.

Using the exact WN18 cost identity and WN19 then gives
\[
\boxed{\quad
\lim_{\alpha\downarrow0}\alpha^{-3}
\lim_{a\downarrow0}\lim_{N\to\infty}
\left[
E_N|M_{a,N}-L_{a,N,B_a}|^2
-E_N|M_{a,N}-P_{a,N,\alpha}|^2
\right]
=\frac{A^2}{6n^3}.
\quad}
\tag{SM30}
\]
Strength is fixed throughout both inner limits. The tests are fixed independently of all three limits. If \(A>0\), the ordered inner limit is positive for every sufficiently small fixed \(\alpha>0\): WN's three-test cubic then improves the actual complete mask-adaptive microscopic linear predictor, in annealed squared prediction error.

In particular, since the second squared error in SM29 is nonnegative,
\[
\liminf_{\alpha\downarrow0}\alpha^{-3}
\liminf_{a\downarrow0}\liminf_{N\to\infty}
E_N|M_{a,N}-L_{a,N,B_a}|^2
\ge \frac{A^2}{6n^3}.
\tag{SM31}
\]
This is a conditional lower bound for the actual nonlinear residual; it is not a formula for its entire limit.

The distinctions remain necessary. The positivity of an arbitrary microscopic residual by itself is not proved equivalent to non-Gaussianity of the body law: information not seen by the limiting record could still contribute. Even on a Gaussian body/trace branch, SM8 does not prove convergence of the complete microscopic nonlinear posterior or disappearance of all its hidden energy. What is now identified is the complete microscopic **linear** energy and the comparison of WN's fixed macroscopic cubic score against it.

## 7. Provenance, new input and limits

The source records below bind the exact versions used. SL and the WN mathematical text were read in full for this candidate; LP10 was reread and its complete finite-energy proof was given in §2. The previous independent reviews retain their own historical source-reading scopes.

| Source | Fixed version | Interface used |
|---|---|---|
| Own \(\mathrm{SL}\), `work/sparse-plane-linear-observation.md` | Published at `4ed9ab75e9af1c18a3b1684746be01d52e81bcf6`; blob `7fc53abfeee95250f5fd8c4670724ccffe7121cc`; SHA-256 `5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19` | SL8–SL16 actual normalization, stable same-law record and separated covariance limit; SL23–SL24 continuous linear resolvent. The main proof also recomputes its necessary second moments directly. |
| Own \(\mathrm{LP}\), `work/linear-plane-projection.md` | Directly re-fetched at the same fixed commit; blob `30228b0357c27b2d89bfae101f172be9f104b99b`; SHA-256 `c75fb71f4946c257384f6c3c776b93c54cacfc96fe99f94472f9b983a989af40` | LP10 uniform positivity of every finite plane covariance matrix, re-proved in SM11. No LP infinite-plane Fourier or graph-core conclusion is required for this finite-mask outer limit. |
| Own \(\mathrm{WN}\), `work/weak-noise-cubic-certificate.md` | Adopted local version: blob `4779a0518310cbf068a56e9203aa40bf1f074f86`; SHA-256 `bf6801ab259fd8540b5ee59e518261a0481eee1d8bdfe64bcd5bc8b0fe8caf20` | WN17–WN24 fixed cubic, exact gain, all fixed polynomial moments; WN6 only for the explicitly conditional analytic-law interpretation. Its frozen candidate `c8f0c249df8ff46adfd0b1757b4a302f3a485ca2e731d28ebbab47f5a7b45e3e` has identical mathematical text. |
| Own complete non-author WN review, `work/review-weak-noise-cubic-certificate.md` | Adopted local version: blob `e64a7ac5bb6593780138f38ecab02b46d8a2f440`; SHA-256 `54adbb54668405ab26896fda155aee4cecf770b22132b295ea9a45ba39b3bc80` | Approved WN1–WN24, conditional actual-law scope and the ordered finite-score passage. It did not claim the new complete microscopic linear convergence proved here. |

The new ingredient is the residual calculation SM18–SM23. It combines uniform finite Ising covariance positivity with \(\sum_{\mathbb Z^2}G^2<\infty\) and the vanishing reveal probability \(a^{2-p}\). This gives a dense family of deterministic macroscopic trials with arbitrarily small gap to the inverse of every random observed covariance matrix, after averaging. It neither requires an operator-norm approximation to the random covariance matrix nor treats the inverse vector as a pointwise smooth function.

The two exponent restrictions play separate roles: \(p>1\) makes the original plane square sum finite, while \(p<2\) makes the continuum plane kernel integrable at its diagonal and the reveal probabilities tend to zero. This proof makes no endpoint assertion at \(p=1\) or \(p=2\), and no simultaneous \(\alpha=\alpha(a)\) assertion.

No positive lower bound on the actual critical amplitude \(A\), no resolution of the full-plane nonlinear approximation gap, no unique non-Gaussian all-real-mesh scaling law, and no special conformal covariance is established. The new theorem closes the linear identification that WN deliberately left open; the new cubic consequence retains every condition on the actual nonlinear signal.
