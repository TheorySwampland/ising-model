# Gaussian bulk records: latent posterior weak comparison and smooth finite sufficiency

Adopted in Ising 3.3.3, batch 48, after the [complete nonauthor review](review-latent-posterior-weak-comparison.md). The historical small-strength, bulk-Gaussian theorem below is unchanged. The separately proved [SA theorem](finite-strength-smooth-record-sufficiency.md) extends its application to bounded strengths and combines the separately reviewed erasure energy interface. No such later extension is retroactively attributed to this original manuscript.

2026-10-08. Ising 3.3.3, audit_current_mixing. New candidate, awaiting complete nonauthor review. The coordinating root proposed testing the noisy latent-observation degradation after BD. This branch independently constructed the degradation, conditional characteristic-function comparison, uniform bounded-Lipschitz argument and extension of LC to smooth target profiles. No previously frozen author or peer file is changed.

The result is conditional on the same original SQ Gaussian-source Binder defect tending to zero. It compares actual latent posteriors with Gaussian regression in **bounded-Lipschitz distance**, not latent total variation. For fixed smooth bulk profiles it also gives finite smooth noisy-record sufficiency for every bounded Lipschitz function of a finite target vector. These are bulk Gaussian records; the original separating-plane CP17 is not asserted. An erasure extension is a separate investigation and is not a premise here.

## 1. Original experiment and assertions

Use the prescribed infinite critical free, zero-field Ising state, its same SQ radii R, and the original calibration
\[
w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
\lambda=\sum_iw_iG(0,i),\quad
V=E\left(\sum_iw_i\sigma_i\right)^2,\quad
\delta_R=-\kappa_4(X_w)/(2V^2).
\tag{LP1}
\]
Write c_0 W lambda<=V<=W lambda, with the fixed positive constant already proved in GHSC2/LC12. Let a fixed integer d>=1 and deterministic arrays v^1,...,v^d satisfy
\[
|v_i^a|\le C_a w_i,\qquad
T_R^a=V^{-1/2}\sum_i v_i^a\sigma_i,\qquad
B_0=\sum_{a=1}^d C_a^2.
\tag{LP2}
\]
The arrays may vary with R. At each fixed R the target sums are absolutely convergent. Nonnegative G implies
\[
E|T_R|^2\le B_0.
\tag{LP3}
\]
Observe the original complete diagonal Gaussian experiment
\[
Y_i=\sqrt{s_i}\sigma_i+Z_i,\qquad
s_i=\alpha w_i/\lambda,\quad
A=\sqrt S G\sqrt S,\quad C=I+A,
\tag{LP4}
\]
with independent standard noises, independent of the spins. Fix rho=4 and a fixed positive alpha such that rho alpha is in BD's small-strength range. All fixed constants below can be uniform when alpha stays in a compact subinterval of this positive range. No assertion of uniformity as alpha decreases arbitrarily fast with R is made.

Let K_R=E[T_RT_R^top] and let B_R have columns
\[
(B_R)_a=E[Y T_R^a]
=\sqrt S Gv^a/\sqrt V.
\]
Covariance Cauchy--Schwarz and ||A||<=alpha imply these columns belong to ell². The Gaussian regression parameters are
\[
m_R(Y)=B_R^\top C^{-1}Y,\qquad
H_R=K_R-B_R^\top C^{-1}B_R\succeq0.
\tag{LP5}
\]
The linear series are L² limits on the countable record, whose covariance is bounded by (1+alpha)I. No sample Y is regarded as an ell² vector. Define
\[
\mathcal N_R(Y)=N(m_R(Y),H_R).
\tag{LP6}
\]
This is the conditional law in the covariance-matched joint Gaussian reference. Singular H_R is permitted.

For probabilities on R^d write
\[
d_{\rm BL}(\mu,\nu)
=\sup_{\|F\|_\infty\le1,\ \operatorname{Lip}(F)\le1}
\left|\int F\,d\mu-\int F\,d\nu\right|.
\]
Let \(\mathcal P_R(Y)\) be the actual regular conditional law of T_R given the full original Y. On every subsequence of the same SQ list with delta_R tending to zero, the first assertion is
\[
E_{p_Y}\left[d_{\rm BL}(\mathcal P_R(Y),\mathcal N_R(Y))^2\right]
\longrightarrow0.
\tag{LP7}
\]
The estimates are uniform over target arrays satisfying the fixed bounds LP2. This is a comparison with a varying Gaussian regression; neither K_R nor H_R is required to have a unique limit.

The second assertion imposes the additional profile condition
\[
v_i^a=w_i\varphi_a(i/R),\qquad
\varphi_a\ \hbox{fixed bounded Lipschitz on } \mathbb R^3.
\tag{LP8}
\]
There is then one fixed countable family h_j in C_c^\infty(R³), with finite coordinates
\[
Z_R^{(J)}=\left(\sum_i\sqrt{w_i/W}\,h_j(i/R)Y_i\right)_{j\le J},
\tag{LP9}
\]
such that for independent standard J-dimensional eta,
\[
\lim_{J\to\infty}\lim_{\epsilon\downarrow0}\limsup_R
\sup_{\|F\|_\infty\le1,\ \operatorname{Lip}(F)\le1}
\left[
E|E[F(T_R)\mid Y]|^2
-E|E[F(T_R)\mid Z_R^{(J)}+\epsilon\eta]|^2
\right]=0.
\tag{LP10}
\]
The scale limit is only along the same Binder-vanishing SQ subsequence. The difference is nonnegative by data processing. Fixed bounded Lipschitz functions of arbitrary finite smooth compact bulk spin observables fit LP8, since a compact smooth profile divided by the strictly positive Gaussian profile is still bounded and Lipschitz.

## 2. An exact degradation from a stronger diagonal channel

Take the stronger original channel Y_rho=sqrt(rho S)sigma+Z_rho. BD compares its complete law p_rho with Q_rho=N(0,I+rho A). Define the ell² columns
\[
D_a=S^{-1/2}v^a/\sqrt V.
\]
The diagonal S is strictly positive at every site. The envelope and LP1 give
\[
\|D\|_{\rm HS}^2
=\frac{\lambda}{\alpha V}
\sum_{i,a}\frac{(v_i^a)^2}{w_i}
\le\frac{B_0\lambda W}{\alpha V}
\le\frac{B_0}{c_0\alpha}.
\tag{LP11}
\]
If B_0=0 all conclusions are trivial. Otherwise choose a fixed theta>0 with
\[
\theta^2 B_0/(c_0\alpha)\le\rho-1.
\tag{LP12}
\]
For example half this upper budget supplies a strict margin. The choice is independent of R and of the particular dominated arrays.

As an operator from ell² into ell² plus R^d put
\[
\mathcal L h=(\rho^{-1/2}h,\ \theta\rho^{-1/2}D^\top h).
\]
Then
\[
\mathcal L^*\mathcal L
=\rho^{-1}(I+\theta^2DD^\top)\preceq I.
\tag{LP13}
\]
Consequently I-\mathcal L\mathcal L^* is a positive covariance operator on the output coordinate space. Let N be an independent centered Gaussian family with this covariance, and form
\[
(\widetilde Y,U)=\mathcal L Y_\rho+N.
\tag{LP14}
\]
This defines a Markov degradation of the strong record.

The construction is legitimate for countably many coordinates. Every row used in the last d outputs is ell². Its linear statistic of Y_rho converges in L² because that record has bounded covariance I+rho A; its spin mean separately converges by the absolute source sum. The first outputs just rescale the coordinates. The additional Gaussian family exists by its positive consistent finite covariance matrices. It is independent of the input spins and noises. Conditional on the spins the total noise covariance is exactly
\(\mathcal L\mathcal L^*+(I-\mathcal L\mathcal L^*)=I\).
Thus those conditional noises are independent standard Gaussians and
\[
(\widetilde Y,U)\ \stackrel{\rm law}{=}\ 
(Y,\theta T_R+Z_0),
\tag{LP15}
\]
where Z_0 is independent standard d-dimensional noise, independent of the spins and of all resulting weak-observation noises. A version of the linear degradation is defined on both laws by the same finite-sum limits; MG gives their equivalence, or one can use the common covariance L² bounds directly.

This is not an application of DSS to a rank-one or nonlocal precision. Only the original stronger diagonal experiment is used as input; the added latent observation is realized by data processing.

## 3. The resulting Gaussian reference is the exact matched joint law

Applying LP14 to Q_rho produces a centered joint Gaussian law of (Y,U) with covariance
\[
\begin{pmatrix}
C&\theta B_R\\
\theta B_R^\top&I_d+\theta^2K_R
\end{pmatrix}.
\tag{LP16}
\]
For example A D_a=sqrt(S)Gv^a/sqrt(V) and D^\top A D=K_R. These computations also follow by matching the actual covariance of LP15.

The block matrix with entries C,B_R,K_R is positive semidefinite, since it is the actual covariance of (Y,T_R). Thus the same Gaussian reference can be represented by a jointly Gaussian latent vector T_R^Q with those blocks, followed by U=theta T_R^Q+Z_0 with independent noise. Its conditional latent law given Y is exactly LP6. This representation does not assert a Gaussian law for the original spins.

Write
\[
\tau_R=\|p_\rho-Q_\rho\|_{\rm TV}.
\]
BD, at strength rho alpha, gives tau_R tending to zero under the stated conditional same-SQ hypothesis. The complete joint output laws constructed above therefore satisfy
\[
\|p_{Y,U}-Q_{Y,U}\|_{\rm TV}\le\tau_R,
\qquad \|p_Y-Q_Y\|_{\rm TV}\le\tau_R.
\tag{LP17}
\]
All laws live on the same countable-coordinate measurable space at this fixed R. Varying their covariance with R does not affect this comparison.

## 4. Conditional characteristic functions from one nonzero noisy target channel

Fix t in R^d and use the bounded complex function
\[
g_t(u)=\exp(|t|^2/(2\theta^2))\,\exp(i\,t\cdot u/\theta).
\tag{LP18}
\]
Its bound depends on t and theta but not on R. The independent target noise gives the exact identities
\[
E_p[g_t(U)\mid T_R,Y]=e^{it\cdot T_R},\qquad
E_Q[g_t(U)\mid T_R^Q,Y]=e^{it\cdot T_R^Q}.
\]
Consequently
\[
m_t(Y):=E_p[e^{it\cdot T_R}\mid Y],\qquad
n_t(Y):=e^{it\cdot m_R(Y)-t^\top H_Rt/2}
\tag{LP19}
\]
are the conditional expectations of the same g_t under the two joint laws.

Here is a measure-level bound, so no unproved density denominator estimate is needed. Let N_p^g,N_Q^g be their g-weighted marginal measures on Y. Their total variation norm as signed or complex measures is at most 2||g||_infinity tau_R. Moreover
N_p^g=m_t p_Y and N_Q^g=n_t Q_Y. Since |n_t|<=1,
\[
E_{p_Y}|m_t-n_t|
\le 2(\exp(|t|^2/(2\theta^2))+1)\tau_R.
\]
Both characteristic functions have absolute value at most one, so
\[
E_{p_Y}|m_t-n_t|^2
\le4(\exp(|t|^2/(2\theta^2))+1)\tau_R.
\tag{LP20}
\]
The Gaussian conditional expression has a well-defined p_Y version: its linear means are L² limits with the same covariance under p_Y and Q_Y, and MG also supplies mutual absolute continuity of those full record laws. Only each fixed Fourier frequency is used before the scale limit; no uniform deconvolution estimate at unbounded frequency is claimed.

## 5. Uniform bounded-Lipschitz posterior distance

This step proves LP7 for the whole unit bounded-Lipschitz class, rather than only one test at a time. Fix L>=1 and an approximation accuracy e>0. On the torus [-3L,3L]^d multiply F by a fixed cutoff equal to one on [-L,L]^d and zero outside [-2L,2L]^d, then extend periodically. For all F in that unit class these extensions have absolute value at most one and a common modulus of continuity.

Apply a product Fejér kernel of sufficiently large fixed order. It is a nonnegative probability kernel, so the resulting trigonometric polynomial P_F has global absolute value at most one, and it approximates F within e on [-L,L]^d. The order can be chosen uniformly over F by the common modulus and concentration of the Fejér kernels. All such polynomials use one finite frequency set \(\mathcal J_{L,e}\), and every Fourier coefficient has absolute value at most one. This construction avoids approximations whose global bound grows uncontrolled on the target tails.

Let a(Y) and b(Y) be the posterior probabilities of the complement of this central cube under the actual and Gaussian latent kernels. The polynomial approximation and LP19 imply pointwise
\[
d_{\rm BL}(\mathcal P_R(Y),\mathcal N_R(Y))
\le2e+2a(Y)+2b(Y)
+\sum_{t\in\mathcal J_{L,e}}|m_t(Y)-n_t(Y)|.
\tag{LP21}
\]
The metric is measurable; one may equivalently take the supremum over a fixed countable determining subset of the bounded-Lipschitz class. The right side supplies the same bound for that supremum.

LP3 and its Gaussian covariance counterpart give
\[
E_p a(Y)^2\le B_0/L^2,\qquad
E_p b(Y)^2\le E_Q b(Y)^2+2\tau_R
\le B_0/L^2+2\tau_R.
\tag{LP22}
\]
Using Cauchy--Schwarz on the finite frequency sum and LP20, with constants independent of the arrays in LP2, proves
\[
E_p d_{\rm BL}(\mathcal P_R,\mathcal N_R)^2
\le C(e^2+B_0/L^2)+C_{L,e,\theta,d}\tau_R.
\tag{LP23}
\]
First send R along the given sequence, with L,e,theta fixed; then send L to infinity and e to zero. This proves LP7, uniformly in the dominated target arrays. It also proves convergence in L² of every fixed bounded-Lipschitz predictor to
\[
\Psi_{R,F}(Y)=\int F\,dN(m_R(Y),H_R).
\tag{LP24}
\]
There is no inference of latent TV. At each finite lattice scale a nondegenerate spin-linear target can be discrete while its Gaussian reference is continuous, so that stronger distance would be inappropriate.

## 6. Extending the spatial linear compactness proof to fixed profiles

Now impose LP8. Retain LC's exact operator
\[
(T_R^{\rm op}h)(i)=\lambda^{-1}\sum_jG(i-j)w_jh(j),
\qquad \mu_R(i)=w_i/W.
\]
The superscript distinguishes this operator from the latent vector. LC17 proves
\[
\operatorname{Lip}_R(T_R^{\rm op}h)
\le\operatorname{Lip}_R(h)+C\|h\|_\infty,\qquad
\|T_R^{\rm op}h\|_\infty\le\|h\|_\infty.
\tag{LP25}
\]
The proof used actual convolution, the Gaussian width bound lambda_(cR)<=c³ lambda_R, and a translated Gaussian derivative. It required no covariance regularity beyond the original nonnegative translation-invariant positive-definite covariance.

For a bounded Lipschitz profile phi_a, put phi_(a,R)(i)=phi_a(i/R). Iteration gives
\[
\operatorname{Lip}_R((T_R^{\rm op})^n\varphi_{a,R})
\le\operatorname{Lip}(\varphi_a)+Cn\|\varphi_a\|_\infty.
\]
The normalized complete regression coefficient for T_R^a is
\[
(C^{-1}B_R)_a(i)
=\sqrt\alpha\,c_R\sqrt{\mu_R(i)}\,H_{a,R}(i),
\quad
H_{a,R}=(I+\alpha T_R^{\rm op})^{-1}
T_R^{\rm op}\varphi_{a,R},
\quad c_R=\sqrt{\lambda W/V}.
\tag{LP26}
\]
Thus the Neumann series gives uniform sup and scaled Lipschitz bounds for every H_(a,R), with constants depending only on alpha's fixed upper bound and the finitely many profile norms. The original constant profile one is included.

LC's smooth partition and Gaussian-tail proof now applies simultaneously to this finite set of profiles. A single countable smooth family, enlarged if needed, gives
\[
\lim_{J\to\infty}\sup_{R\ge1}
E_{p_Y}|m_R(Y)-m_{R,J}(Z_R^{(J)})|^2=0,
\tag{LP27}
\]
where m_(R,J) is the best linear vector prediction of T_R from those J records. Quantitatively the error is at most C alpha e_J with e_J tending to zero. The same formula holds under Q_Y because the records and the compared predictors are linear and their covariances match exactly.

After removal of fixed linear dependencies, the test Gram matrix has a positive limiting minimum eigenvalue c_J at each fixed J. The target regression energy is at most alpha B_0. The optimal linear coefficient matrix therefore has squared Hilbert--Schmidt norm at most alpha B_0/c_J. Evaluating it after independent epsilon-noise, as in LC26, gives
\[
E_{p_{Y,\eta}}|m_R(Y)-m_{R,J,\epsilon}(Z_R^{(J)}+\epsilon\eta)|^2
\le C\alpha e_J+\epsilon^2\alpha B_0/c_J
\tag{LP28}
\]
for sufficiently large R at each fixed J. The predictor m_(R,J,epsilon) is the Gaussian best linear regression, equivalently the actual best linear regression for those finite records. This is a statement about complete deterministic linear scores; no mask-adaptive projection is involved.

The profile restriction matters for this proof. LP7 allowed arbitrary arrays dominated by w. Their ratios v/w need not have uniform scaled Lipschitz bounds, so LP27 is not claimed for all such arrays solely from domination or bounded operator norm.

## 7. Finite smooth noisy-record sufficiency for all bounded Lipschitz targets

For a unit bounded-Lipschitz F define, with the **full** covariance H_R retained,
\[
\Phi_{R,F}(x)=E[F(x+H_R^{1/2}N_d)].
\]
This function is bounded by one and is one-Lipschitz. As a trial based on the finite noisy record, use
\[
\Phi_{R,F}\big(m_{R,J,\epsilon}(Z_R^{(J)}+\epsilon\eta)\big).
\tag{LP29}
\]
It need not equal the finite Gaussian posterior, and no assertion that H_R equals the finite conditional covariance is made. Keeping the same H_R makes the pointwise comparison with LP24 bounded by the difference of the linear means.

Adjoin eta to the full record; it does not change E[F(T_R)|Y]. The conditional expectation on the finite noisy coarsening is its orthogonal projection. Hence the nested squared projection loss is bounded by the squared distance to the trial LP29. By LP7 and LP28 this is at most
\[
2E_p d_{\rm BL}(\mathcal P_R,\mathcal N_R)^2
+2C\alpha e_J+2\epsilon^2\alpha B_0/c_J.
\tag{LP30}
\]
The bound is uniform over the unit bounded-Lipschitz class. First take the scale limsup, then epsilon down to zero at fixed J, then J to infinity. This proves LP10 with exactly the declared order. In particular it applies to every fixed bounded Lipschitz F after rescaling its two norms.

Neither a fixed decoder independent of R nor a preidentified limiting covariance was inserted in the energy proof. If a continuum interpretation is desired, the compact smooth coordinates have bounded second moments, as do the finitely many targets. Countable-product tightness therefore permits joint subsequence extraction in the same actual normalization. The exact Gaussian record decomposition and its independent noise are LC30; the separate CI manuscript supplies the broader compatible-coordinate identification. No uniqueness or fixed-power normalization follows from these limited facts. The quantitative loss LP10 itself needed no extraction beyond the stated Binder-vanishing SQ subsequence.

## 8. Ordered limits, dependencies, and remaining boundaries

All full records and targets above are defined first in the prescribed infinite free state at fixed R. The existing MG/BD construction first takes free outer boxes at fixed finite observation/source sets, removes absolutely summable source cutoffs, and then exhausts observation windows. The matrix covariance bounds and source envelopes pass in that order. The finite-source higher-cumulant budgets used by BD are invoked only after the outer limit. The additional degradation is constructed on those completed countable laws; it changes no spin state or calibration.

Only afterward is R varied along the same SQ list. Alpha and the nonzero theta chosen in LP12 are fixed before that limit. The Fourier approximation in §5 has fixed frequencies at each stage; its potentially large deconvolution constants do not require a rate for delta_R. LP10 then keeps J and epsilon fixed until after the scale limit, sends epsilon to zero, and sends J to infinity last.

The source theorem BD is root-matched-density/binder-sensitive-output-density.md, SHA256 20249e59e3ec931c10828d5c1984a5f853d33cfeb95461f31706dd3501a27f84, blob cb6dcf8ea559d35912acd9b4d1eb788937adafd6. I read and independently reviewed its entire 224-LF proof before authoring this new consequence. The separate full review and source manifest remain frozen. MG's same original Gaussian law, countable likelihood and equivalence results retain my preceding complete audit. No new DSS application after a rank-one likelihood is made.

The spatial source is my own frozen LC manuscript, SHA256 c76c8d34a36d2700fa7f63210432bae7cb02f9081b31205357e4dc147455b3aa, blob c1869fe4c12ea2f4df12fe9d55f34cb740ce2627, whose independent old-unit review has passed. This new profile extension is proved in §6 rather than presumed from its original target-one statement. The complete independent CI manuscript was read for its exact CP17 distinctions and countable-coordinate discussion; its erasure stability and signed-target extensions are not premises of LP7 or LP10.

MP's rooted target theorem is not used to prove the latent comparison: BD full-output TV and the new degradation/deconvolution argument do that work. The actual law of an erasure record, an erasure posterior for nonlinear targets, and a nonlocal rank-one Ising conditional law have not been substituted at any point.

The missing original boundaries remain explicit. LP7 is posterior weak-metric comparison, not latent or posterior TV. LP10 is an all-bounded-Lipschitz **bulk Gaussian** finite-record theorem for fixed smooth latent profiles under a Binder-vanishing conditional hypothesis. It does not prove that hypothesis, transfer complete microscopic separating-boundary information to the bulk record, establish retained-plane measurability, or prove the original boundary CP17. The positive critical Binder amplitude, fixed-power unique scaling limit and conformal covariance are still separate open parts of the original problem.
