# Binder-sensitive convergence of the complete Gaussian output density

Adopted in Ising 3.3.3, batch 47, after the [complete nonparticipating review](review-binder-sensitive-output-density.md). Mathematical text is unchanged. The separately attributed direct consequence RD14 in that review gives uniform chi-square divided by alpha cubed tending to zero under the same hypothesis. This remains a full original Gaussian-output theorem at the stated small strengths. [Exact scope and sources](../input/density-and-record-source-audit.md).

2026-10-08 UTC. Ising 3.3.3. New root/coordinator manuscript, awaiting complete nonparticipating review. This is a consequence on the prescribed SQ radii, conditional on the actual Gaussian-source Binder defect tending to zero. It concerns the complete original diagonal Gaussian experiment relative to the Gaussian law with its actual covariance. It does not assert that this defect tends to zero or that the original critical conformal-limit problem is solved.

## BD1. Statement, same scale and same law

Use the original infinite critical free zero-field Ising state and exactly the SQ list. Write
\[
w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
\lambda=\sum_xw_xG(0,x),\quad X_w=\sum_xw_x\sigma_x,
\quad V=EX_w^2,\quad \delta=-\kappa_4(X_w)/(2V^2).
\tag{BD1}
\]
Thus \(0\le\delta\le1\), \(V\asymp W\lambda\). Set \(s_x=\alpha w_x/\lambda\). Let \(p_{R,\alpha}\) be the full countable law of \(Y_x=\sqrt{s_x}\sigma_x+Z_x\), with original interacting spins and independent standard Gaussian noises. Set
\[
A=\sqrt S G\sqrt S,\qquad
Q_{R,\alpha}=N(0,I+A),\qquad
\nu_{R,\alpha}=\frac{dp_{R,\alpha}}{dQ_{R,\alpha}}.
\tag{BD2}
\]
The Gaussian reference is defined on the same countable coordinate space; no Gaussian prior is substituted. Its finite marginals match the mean and covariance of the actual output. Existence and positivity of the full density follow from the matched-reference moment theorem MG, with \(\|A\|\le\alpha\) and \(\operatorname{Tr}A^3\le C\alpha^3\).

Take a fixed \(\alpha_0\le1/64\), also below the fixed earlier SQ range. The claim is: for every fixed integer \(m\ge2\), every radius in the SQ tail and every \(0<\alpha\le\alpha_0\),
\[
\boxed{\quad
\chi^2(p_{R,\alpha}\Vert Q_{R,\alpha})
:=E_Q|\nu-1|^2
\le C_m\alpha^4\delta^{1/(m+1)}
+C\alpha^3\,3^{-(2m+1)}.
\quad}\tag{BD3}
\]
Here C does not depend on m, R, or alpha. Hence on every subsequence of the same SQ list on which \(\delta_R\to0\),
\[
\sup_{0<\alpha\le\alpha_0}
\chi^2(p_{R,\alpha}\Vert Q_{R,\alpha})\longrightarrow0.
\tag{BD4}
\]
The reference in this statement varies with R and alpha. The assertion is stronger than convergence of finitely many output coordinates. It is not a statement about the unsmoothed spin law, the erasure law in total variation, or a boundary-plane experiment with another precision.

## BD2. The unrooted fixed-order Hilbert–Schmidt bound also has a Binder factor

For each fixed \(r\ge2\), define the nonnegative function on \(2r\) physical labels
\[
F_{r,R}(x_1,\ldots,x_{2r})
=\left(\frac W\lambda\right)^r
|\kappa_{2r}(\sigma_{x_1},\ldots,\sigma_{x_{2r}})|,
\qquad \mu_x=w_x/W.
\tag{BD5}
\]
Published FO20, applied to the full positive Gaussian source, gives
\[
\sum_{x_1,\ldots,x_{2r}}\prod_jw_{x_j}
|\kappa_{2r}(\sigma_{x_1},\ldots,\sigma_{x_{2r}})|
\le C_r V^{r-2}[-\kappa_4(X_w)]
=2C_rV^r\delta.
\]
Consequently \(V\asymp W\lambda\) implies
\[
\int F_{r,R}\,d\mu^{2r}\le C_r\delta.
\tag{BD6}
\]
No alternating sign of the higher Ursell functions is required: FO20 is an absolute cumulant mass estimate, proved by scalar positive-source Lee–Yang moment deficit, ordinary pointwise Wick domination and induction over proper even partitions.

The published geometric argument FO10–FO16 proves more than the unrooted square bound printed in FO18:
\[
\int F_{r,R}^{\,2+1/r}\,d\mu^{2r}\le C_r.
\tag{BD7}
\]
To verify precisely that this is an allowed reuse, FO10 bounds the square cumulant by a finite sum of fractional matching graphs. Each vertex has weighted degree two, and every edge weight is at most \(2-2/(r+1)\). Raising this square majorant to \(1+1/(2r)\) costs only a finite-family constant. A pair then has weight at most \(2-1/(r+1)<2\). A cluster of a at least three vertices has weight at most \(a(1+1/(2r))\), and
\[
3(a-1)-\frac32a(1+1/(2r))>0\qquad(r\ge2,\ a\ge3).
\]
Thus the complete discrete minimum-spanning-tree proof FO14–FO16 applies with strict margins. The normalization in BD5 cancels its covariance prefactor \((\lambda/W)^r\). This argument includes every ordered physical coincidence and the full Gaussian spatial tail. It is the unrooted version of the higher-integrability step already used for the absolute source fold; no new graph restriction is inserted.

For \(p=2+1/r\), Hölder interpolation gives
\[
\int F^2
\le\left(\int F\right)^{(p-2)/(p-1)}
   \left(\int F^p\right)^{1/(p-1)}
\le C_r\delta^{1/(r+1)}.
\tag{BD8}
\]
Indeed write \(2=a+pb\), \(a+b=1\), with
\(a=(p-2)/(p-1)\), \(b=1/(p-1)\), and apply Hölder to \(F^a(F^p)^b\). This also handles delta zero directly.

For a finite observation window I let \(u_i=\sqrt{s_i}\sigma_i\). Multilinearity and positivity of the summation weights now yield the strengthening
\[
\boxed{\quad
\|\kappa(u^{\otimes 2r})\|_{\rm HS}^2
=\left(\frac\alpha\lambda\right)^{2r}
\sum_{\mathbf x\in I^{2r}}\prod_jw_{x_j}
|\kappa_{2r}(\boldsymbol\sigma_{\mathbf x})|^2
\le C_r\alpha^{2r}\delta^{1/(r+1)}.
\quad}\tag{BD9}
\]
The sum is over all ordered indices, not just distinct sites. All radii and the defect are those of BD1. Covariance order r=1 is excluded; its endpoint logarithm is not asserted to obey this improvement.

## BD3. Fixed matched density coefficients have no covariance pair blocks

For the finite window write \(C=I+A\), \(H=C^{-1/2}\), \(z=HY\), and regard the matched likelihood \(\nu_I\) as a function on standard Gaussian reference \(\gamma\). Its Gaussian Fock transform is exactly
\[
E_\gamma\!\left[\nu_I(z)e^{t^\top z-|t|^2/2}\right]
=e^{-t^\top HAHt/2}\,E e^{t^\top Hu}.
\tag{BD10}
\]
Conditionally on spins, z has mean Hu and covariance \(H^2\). The identity \(I-H^2=HAH\) proves the displayed factor.

Expanding only as a Taylor identity near zero,
\[
{\cal F}_\gamma\nu_I(t)
=\exp\left\{\sum_{r\ge2}
\frac{\kappa((t^\top Hu)^{2r})}{(2r)!}\right\}.
\tag{BD11}
\]
The order-two cumulant cancels the Gaussian factor exactly; spin flip removes all odd orders. Every fixed nonconstant coefficient is therefore a finite sum over even partitions whose blocks all have size at least four. Neither a uniform complex zero-free radius nor an infinite cumulant series identity away from zero is used.

In the Hermite convention
\(\nu_I=1+\sum_{n\ge1}D_n:H_n/n!\), \(\|H\|\le1\) contracts every Hilbert–Schmidt tensor. For a fixed partition of n labels into blocks of sizes \(2r_j\ge4\), BD9 gives its tensor-product squared norm at most
\[
C_n\alpha^n\delta^{\sum_j1/(r_j+1)}.
\]
Symmetrization is an orthogonal contraction. A finite sum of such terms changes only the fixed-degree constant. For \(n\le2m\), every \(r_j\le m\), n at least four, alpha at most one and delta at most one. Consequently
\[
\sum_{1\le n\le2m}\frac{\|D_n\|_{\rm HS}^2}{n!}
\le C_m\alpha^4\delta^{1/(m+1)}.
\tag{BD12}
\]
The degree-one, two, and three coefficients vanish. This is a density coefficient estimate, distinct from MP's rooted target-residual estimate.

## BD4. A full density tail from a stronger original diagonal experiment

At the same finite window take \(\rho=4\), retaining the same spin prior. Set \(Y_\rho=\sqrt\rho\,u+Z_\rho\), \(C_\rho=I+\rho A\), and \(z_\rho=C_\rho^{-1/2}Y_\rho\). Degrade by
\[
Y_1=\rho^{-1/2}Y_\rho+\sqrt{1-\rho^{-1}}Z',
\]
with independent Z'. In whitened coordinates this is
\[
z_1=Mz_\rho+\zeta,\quad
M=\rho^{-1/2}(I+A)^{-1/2}(I+\rho A)^{1/2},\quad
\operatorname{Cov}\zeta=I-M^2.
\tag{BD13}
\]
The factors commute, so M is symmetric. This same Gaussian Markov kernel sends standard Gaussian reference to standard Gaussian reference; its conditional-expectation operator is
\(\Gamma_M f(z)=E f(Mz+\sqrt{I-M^2}Z)\). Hence
\[
\nu_1=\Gamma_M\nu_\rho.
\tag{BD14}
\]
This is the simple likelihood identity. It needs no target-residual gradient correction; that correction in MP concerns a different object.

The matched moment theorem MG for the stronger precision, with \(\rho\|A\|\le1/16\), gives
\[
\|\nu_\rho-1\|_{L^2(\gamma)}^2
=E_\gamma\nu_\rho^2-1
\le e^{C\operatorname{Tr}(\rho A)^3}-1
\le C\alpha^3.
\tag{BD15}
\]
The last constant is uniform in R, window, and \(0<\alpha\le\alpha_0\), because the same-SQ triangle trace is at most \(C\rho^3\alpha^3\). The mean-one subtraction is retained; an arbitrary dimension-dependent likelihood norm is not used.

For the chosen range,
\[
\|M\|^2\le\frac{1+4\alpha_0}{4(1+\alpha_0)}
\le\frac{17}{65},\qquad 3\|M\|^2<1.
\]
The n-th Hermite tensor in BD14 is \(M^{\otimes n}\) times the strong tensor. Exact orthogonality therefore gives
\[
\sum_{n\ge1}3^n\frac{\|D_n\|_{\rm HS}^2}{n!}
\le\|\nu_\rho-1\|_2^2\le C\alpha^3.
\tag{BD16}
\]
In particular,
\[
\sum_{n>2m}\frac{\|D_n\|_{\rm HS}^2}{n!}
\le C\alpha^3\,3^{-(2m+1)}.
\tag{BD17}
\]
This is a complete tail, and requires no all-degree constant from FO or labelled rooted-spectator estimate. BD12 and BD17, added by Hermite orthogonality, prove BD3 at finite window.

## BD5. Full records and uniform strength quantifiers

The matched finite likelihood identities, moment bounds, and stronger-channel coupling first follow in containing finite free boxes from the original DSS theorem. At fixed window, free outer exhaustion gives the actual prescribed infinite-state marginal. Its finite output is an explicit finite mixture; all covariance matrices have eigenvalues bounded below by one before whitening. The matched moment bounds pass as in MG. The higher-cumulant estimates BD6–BD9 are invoked only after this outer limit, in the actual infinite state. No monotonicity of those higher cumulants in the outer box is assumed.

At a fixed R and alpha, increase I in the actual countable record. The full matched Gaussian law Q has these finite principal covariance marginals. The unwhitened likelihood ratios \(\nu_I=dp_I/dQ_I\) form the same Q-martingale used in MG. MG supplies a uniform moment of order greater than two, for example order three at the present strengths; hence \(\nu_I\to\nu\) in L2. Equivalently uniform integrability of \(\nu_I^2\), together with the L1 martingale convergence, gives convergence of their second moments. Thus the uniform finite-window BD3 passes to the full likelihood. This does not commute window-dependent whitenings with a martingale, and no Gaussian sample is asserted to be an ell2 vector.

For every fixed m, BD3 implies
\[
\sup_{0<\alpha\le\alpha_0}E_Q|\nu_{R,\alpha}-1|^2
\le C_m\alpha_0^4\delta_R^{1/(m+1)}
+C\alpha_0^3\,3^{-(2m+1)}.
\]
Along any specified Binder-vanishing subsequence of the same SQ list, first let R tend to infinity for that fixed m and then send m to infinity. This proves BD4. There is no normalization by a negative power of alpha in this statement, so the supremum over strengths creates no analogue of MP's \(\alpha^{-2}\) tail loss. No rate for delta or growth bound for C_m is needed.

## BD6. Total variation and entropy consequences, with limits of the result

With the convention \(\|p-Q\|_{\rm TV}=\frac12E_Q|\nu-1|\),
\[
\|p-Q\|_{\rm TV}\le\tfrac12\sqrt{\chi^2(p\Vert Q)},
\qquad D(p\Vert Q)\le\chi^2(p\Vert Q).
\tag{BD18}
\]
The entropy inequality follows from \(\log x\le x-1\) and \(E_Q\nu=1\). The matched inverse second moment is uniformly bounded by MG. Since
\[
|\log x|\le |x-1|(1+x^{-1})\qquad(x>0),
\]
Cauchy–Schwarz also gives
\[
D(Q\Vert p)\le E_Q|\log\nu|
\le C\sqrt{\chi^2(p\Vert Q)}.
\tag{BD19}
\]
Both relative entropies and total variation thus vanish uniformly over the same strength interval under the same conditional scale hypothesis.

This conclusion is about a scale-dependent full Gaussian output law and its actual covariance-matched Gaussian reference. It does not identify a unique continuum covariance, claim full spin-law total variation convergence, or apply total variation directly to the discrete erasure record. A measurable Gaussian degradation of this output inherits its total variation bound by the elementary contraction of total variation under Markov kernels, but identifying any other requested experiment as such a degradation requires a separate proof with its exact noise and covariance.

In particular, an unsmoothed latent target has not been added to the observed vector here. Joint conditional predictions of arbitrary bounded Lipschitz functions of that target, finite macroscopic compression, and separating-boundary sufficiency require further arguments. The original CP17 has different record and target quantifiers. Positive original critical Binder amplitude, full-real-mesh fixed-power convergence, and full conformal covariance remain open.

## BD7. Exact sources and participation

FO is the adopted work/fixed-odd-degree-binder-budget.md at commit 0521c6ce300193d6b20476b7a6943584afec9411, 27,308 bytes / 370 LF, SHA256 62e15d5c89d40906138edc6dde384d68bd8e0428c2895c3309a79917cafde9e7, blob 86757448b5cd6219ddf1c062a62f7247c12813b3. Root previously read the complete author and review and freshly re-read FO8–FO23, including the entire fractional-integrability and absolute-mass steps, before deriving BD5–BD9. This is a new application of those proved steps; FO18's printed bound did not state the Binder factor now proved.

MG is the separately frozen matched-reference-moment-budget.md, 17,495 bytes / 356 LF, SHA256 9edc27196bb871537425f35247475dd4f8b08f702ee7e7295fb85b9806b67dde, blob 07c3e6f2085bc0dad4bbc566dd7fe5249176dff4, with the complete nonauthor review 18,225 bytes / 244 LF, SHA256 499d6b7b0cd8acda27d3f85f7cf4667e86b41d31fbd0a41f3591bb0551cd6a8a. Root fully read both actual files and independently reconstructed the finite Fisher, tilt, and triangle proof. Their exact matched-likelihood theorem, not an acceptance label alone, supplies BD15 and the full-record density.

Root authored this new unrooted Binder interpolation and its density application. The stronger-channel construction was independently supplied in root's already completely reviewed MP, but it is rederived here for the different likelihood object. No conclusion about target regression from MP is a premise of BD3. The new manuscript awaits its own nonparticipating full review. Neither the unproved labelled RH10 nor CJN's problematic restricted-coefficient induction is used.
