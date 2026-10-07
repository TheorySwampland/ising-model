# Endpoint Schur corrector review

Date: 2026-10-07. **Verdict: the full proof passes at its stated scope.** The [two-sided Schur estimate](endpoint-schur-corrector.md), equations (1)–(25), was read completely and independently reconstructed, including the final positive-source angle addition. Its static bounds hold for the actual native endpoint law. Its derivative is valid at each fixed positive Gaussian width in the prescribed critical infinite-volume state. Neither conclusion gives a scale-integrable response.

## Input and domain

The imported [endpoint resolvent](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/endpoint-resolvent-interface.md) and [centered endpoint contraction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/centered-endpoint-contraction.md) were also read completely. Their completed-domain and fixed-source DSS slice arguments were checked in the [normalization frontier review](normalization-frontier-review.md). The present argument uses that actual operator inequality, rather than an entrywise sign assumption.

Let \(f\ge0\) be supported on the active vertices, with \(X=M_f\) and \(\mathbb E X^2=1\). In the infinite state assume \(f\in\ell^1\). Write \(\ell=Gf\), \(\nu_u=f_u\ell_u\), and \(\pi_{uv}=f_uf_vG_{uv}\). Then \(\nu\) and \(\pi\) are probabilities. On \(f_u>0\), the denominator \(\ell_u\ge f_u\) is positive.

Reversibility and the spin covariance representation give
\[
0\le K\le I,\qquad K1=1,\qquad
\mathbb E[Y_rY_s]=\langle r,Ks\rangle_\nu.
\]
In particular finite truncations of \(r\in L^2(\nu)\) define \(Y_r=M_{fr}\) in spin \(L^2\), whether or not \(fr\in\ell^1\). Since \(|X|\le\|f\|_1\), multiplication by \(X\) preserves this convergence. Thus the squared-field form
\[
\langle r,Ws\rangle_\nu=\mathbb E[X^2Y_rY_s]
\]
has the stated completed interpretation. The inherited bound \(W\le K+2\Pi\) supplies its uniform operator bound.

The added lower inequality is valid on exactly this domain:
\[
\langle r,Wr\rangle_\nu
=\mathbb E[(XY_r)^2]
\ge(\mathbb E[XY_r])^2
=\langle1,r\rangle_\nu^2.
\]
Consequently \(\Pi\le W\le K+2\Pi\). In particular \(1\le\mathbb E X^4\le3\), so \(0\le\delta\le1\). No extra summability of \(fr\) is needed for this static statement.

## Schur calculation

Use \(\delta=(3-\mathbb E X^4)/2\), \(h=(3-W1)/2-\delta\), and the orthogonal decomposition \(\mathbb R1\oplus L_0^2(\nu)\). Since
\[
W1=(3-2\delta)1-2h,
\]
the two positive blocks are exactly
\[
W-\Pi=
\begin{pmatrix}
2(1-\delta)&-2h^*\\
-2h&W_0
\end{pmatrix},
\qquad
K+2\Pi-W=
\begin{pmatrix}
2\delta&2h^*\\
2h&K_0-W_0
\end{pmatrix}.
\]
For every centered real \(r\), their quadratic discriminants give
\[
2|\langle h,r\rangle_\nu|^2
\le(1-\delta)\langle r,Wr\rangle_\nu,\qquad
2|\langle h,r\rangle_\nu|^2
\le\delta\langle r,(K-W)r\rangle_\nu.
\]
When \(0<\delta<1\), division by the respective scalar factors and addition yield
\[
|\langle h,r\rangle_\nu|^2
\le\frac{\delta(1-\delta)}2\langle r,Kr\rangle_\nu.
\]
Taking \(r=h\), and then using \(K\le I\), proves the claimed norm bound. At either endpoint of the \(\delta\) interval, positivity of the block with zero scalar corner forces \(h=0\). The endpoint argument therefore does not divide by zero.

For the corrector \(v=(I+W_0)^{-1}h\), put
\[
\mathcal E=\langle h,v\rangle_\nu=n+w,\qquad
n=\|v\|_\nu^2,\quad w=\langle v,Wv\rangle_\nu,\quad
k=\langle v,Kv\rangle_\nu\le n.
\]
The same two discriminants with \(r=v\) give
\[
2\mathcal E^2\le(1-\delta)w,\qquad
2\mathcal E^2\le\delta(k-w)\le\delta(\mathcal E-2w).
\]
For positive energy substitute \(w\ge2\mathcal E^2/(1-\delta)\) into the second inequality. This gives
\[
\mathcal E\left(\frac2\delta+\frac4{1-\delta}\right)\le1,
\qquad
\mathcal E\le\frac{\delta(1-\delta)}{2(1+\delta)}.
\]
The zero-energy and endpoint cases follow directly. All constants in (8) and (11) are therefore correct.

If all active source pairs have \(G_{uv}>0\), the partner Dirichlet form is strictly positive on every nonzero centered vector. Taking \(r=h\) makes the norm estimate strict when \(h\ne0\); taking \(r=v\) makes \(k<n\) and hence the energy estimate strict. This pointwise strictness supplies no uniform spectral gap or improved asymptotic constant.

## Variational identity

Set \(A=I+W\). The constant component of \(Av\) is
\[
\langle1,Av\rangle_\nu
=\langle W1,v\rangle_\nu=-2\mathcal E,
\]
while its centered component is \(h\). Hence, with \(\rho=1+2v\),
\[
A\rho=\mathcal T1,\qquad
\mathbb E_\nu\rho=1,\qquad
\mathcal T=4-2\delta-4\mathcal E.
\]
Since \(A\ge I\), this is the unique minimizer of \(\langle r,Ar\rangle_\nu\) subject to \(\mathbb E_\nu r=1\). Writing \(r=\rho+s\), with centered \(s\), leaves exactly \(\mathcal T+\langle s,As\rangle_\nu\). It also proves
\[
\mathcal T=\frac1{\langle1,A^{-1}1\rangle_\nu}.
\]
This is a real constrained minimizer; it is not asserted to be nonnegative or to be a probability density.

For \(Z=Y_\rho\), the completed-domain identity gives \(\mathbb E XZ=\mathbb E_\nu\rho=1\). Therefore
\[
\mathcal T-2
=\bigl(\mathbb E_\nu\rho^2-1\bigr)
 +\bigl(\mathbb E[X^2Z^2]-1\bigr)
=\operatorname{Var}_\nu(\rho)+\operatorname{Var}(XZ).
\]
Substitution of the corrector energy bound gives
\[
\frac4{1+\delta}\le\mathcal T\le4-2\delta,\qquad
\delta\le\widehat\delta=\delta+2\mathcal E
\le\frac{2\delta}{1+\delta}.
\]
Thus \(\widehat\delta\to0\) if and only if \(\delta\to0\) along a chosen sequence. These inequalities do not rule out either limit.

## Positive-source angle

The added path estimate has the correct sign and constant. For a normalized nonnegative source path that is \(C^1\) in \(\ell^1\), differentiation gives
\[
\mathbb E[XX']=0,\qquad
\delta'=-2\mathbb E[X^3X']=4\langle h,r\rangle_\nu,
\qquad f'=rf.
\]
For \(r\in L^2(\nu)\), the covariance-metric Schur bound immediately gives
\[
|\delta'|^2\le8\delta(1-\delta)\mathbb E[(X')^2].
\]
The truncation extension in the final text is sound. At an interior time, \(f'_u=0\) whenever \(f_u=0\). For a finite subset \(\Lambda\) of the positive support, define
\[
B_\Lambda=M_{f'1_\Lambda},\qquad
c_\Lambda=\mathbb E[XB_\Lambda],\qquad
q_\Lambda=(f'/f)1_\Lambda-c_\Lambda.
\]
Then \(q_\Lambda\in L_0^2(\nu)\), and \(Y_{q_\Lambda}=B_\Lambda-c_\Lambda X\) converges to \(X'\) even in spin \(L^\infty\). Also
\[
4\langle h,q_\Lambda\rangle_\nu
=-2\mathbb E[X^3(B_\Lambda-c_\Lambda X)]
\longrightarrow-2\mathbb E[X^3X'].
\]
Thus (23) survives without a square-integrable logarithmic score. The written contraction \(\langle h,r\rangle_\nu\) is absolutely defined: \(\ell_u h_u=((3-2\delta)\ell_u-\mathbb E[\sigma_uX^3])/2\) is bounded in \(u\), and \(f'\in\ell^1\).

For two normalized sources, ferromagnetism and Cauchy–Schwarz give \(c=\mathbb E XY\in[0,1]\). When \(0<\theta=\arccos c\le\pi/2\), the displayed sine interpolation is a positive \(\ell^1\) source path on the unit spin sphere, of constant speed \(\theta\). On every compact subinterval of \(0<t<1\), its logarithmic score is bounded, including when the endpoint source supports differ.

At \(0<\delta<1\), (23) gives
\[
\left|\frac{d}{dt}\arcsin\sqrt{\delta_t}\right|
\le\sqrt2\,\|X_t'\|_2.
\]
For a completely endpoint-safe integration, set
\[
\Phi_\epsilon(d)=
\int_0^d\frac{ds}{2\sqrt{(s+\epsilon)(1-s+\epsilon)}}.
\]
Then \(|(\Phi_\epsilon(\delta_t))'|\le\sqrt2\|X_t'\|_2\), including at \(\delta=0,1\). Taking \(\epsilon\downarrow0\) proves (24); continuity of fourth moments under \(\ell^1\) source convergence handles source-support endpoints. If \(c=1\), equality of the normalized spin variables almost surely gives equality of their defects directly.

Finally, the sine function is Lipschitz with constant one on the relevant interval, so \(\sqrt{\delta_g}\le\sqrt{\delta_f}+\sqrt2\,\theta\). Using
\[
\theta^2\le\frac{\pi^2}{4}(1-\cos\theta),
\qquad 0\le\theta\le\frac\pi2,
\]
and \((a+b)^2\le2a^2+2b^2\) yields exactly \(\delta_g\le2\delta_f+\pi^2(1-c)\). This verifies all three added statements, including their constants and their infinite-source scope. It is a comparison of nearby positive sources; no finite tail length of the actual Gaussian scale path is established.

## Infinite Gaussian differentiation

For the specified critical Gaussian source at \(\tau=\log N\), the actual variance normalization gives \(f'=af\), \(X'=Y_a\), and \(\langle1,a\rangle_\nu=0\). Differentiating \(\ell=Gf\) gives \(\ell'=\ell Ka\), and hence
\[
\nu'=\nu b,\qquad b=a+Ka.
\]
At the level of kernel entries, with fixed endpoint arguments,
\[
W'=W\mathsf M_a-\mathsf M_{Ka}W+2C,\qquad
\langle r,Cs\rangle_\nu=\mathbb E[XX'Y_rY_s].
\]
This identity keeps the varying marginal measure separate from the kernel derivative.

The infinite Gaussian justification in the proof is sufficient. On a compact interval \(0<N_-\le N\le N_+<\infty\), every fixed-order source derivative has Gaussian decay. The path lower bound
\[
\ell_N(u)\ge f_N(0)(\tanh\beta_c)^{|u|_1}
\]
controls all reciprocal \(\ell_N\) factors by exponential growth. The conjugated kernel
\[
\widetilde W_N(u,v)
=\sqrt{\frac{f_N(u)f_N(v)}{\ell_N(u)\ell_N(v)}}
  \mathbb E[\sigma_u\sigma_vX_N^2]
\]
and each fixed-order derivative are consequently bounded by summable Gaussian envelopes times exponential factors. This yields local Hilbert–Schmidt smoothness on fixed counting-measure \(\ell^2\). The vector \(\eta_N=\sqrt{\nu_N}\) is locally smooth there as well.

The resolvent is uniformly bounded by one; also \(W\le3I\) gives \(\langle\eta,(I+\widetilde W)^{-1}\eta\rangle\ge1/4\). Thus the inverse scalar defining \(\mathcal T\) is locally smooth. The identity
\[
U_N\rho_N=\mathcal T_N\eta_N-\widetilde W_NU_N\rho_N
\]
gives Gaussian decay for the transformed corrector and its fixed-order derivatives. Multiplication by \(\sqrt{f_N/\ell_N}\) then proves absolute summability of \(f_N\rho_N\) and its local derivatives. Polynomial Gaussian scores and the exponentially controlled \(K_Na_N\) are admissible in the displayed pair and spin expectations. These estimates depend on the compact width interval; they do not give control on an unbounded interval of \(\log N\).

The constrained envelope calculation can now be performed on the infinite Gaussian source:
\[
\mathcal T'
=\langle\rho,W'\rho\rangle_\nu
 -\mathcal T\langle b,\rho\rangle_\nu.
\]
Indeed, differentiating the constraint gives \(\langle1,\rho'\rangle_\nu=-\langle b,\rho\rangle_\nu\); the normal equation cancels the remaining corrector derivative. Substituting the kernel derivative and \(W\rho=\mathcal T-\rho\) gives
\[
\mathcal T'
=\langle Ka-a,\rho^2\rangle_\nu
 +2\mathbb E[XX'Z^2]-2\mathcal T\langle Ka,\rho\rangle_\nu.
\]
Reversibility supplies the factor and sign
\[
\langle Ka-a,\rho^2\rangle_\nu
=-\frac12\mathbb E_\pi[(a(U)-a(V))(\rho(U)^2-\rho(V)^2)].
\]
Since \(a(U)-a(V)=(|U|^2-|V|^2)/N^2\) and \(\langle Ka,\rho\rangle_\nu=\mathbb E[X'Z]\), this is exactly (22). Both terms remain signed. Differentiating the variance identity reproduces the same formula and does not create a positive dissipation term.

## Scope

The new static input is the elementary lower bound \(W\ge\Pi\); the partner law, DSS upper slice, centered compression, and source normalization are inherited and retained correctly. The finite theorem extends to the prescribed infinite state for nonnegative \(\ell^1\) sources using completed spin \(L^2\). Its positive-source comparison uses \(C^1\) paths in \(\ell^1\). The corrector derivative extension uses the stronger Gaussian decay at each fixed width.

No claim identifies this variational corrector with the actual Gaussian radial velocity. No scale-Cauchy bound, pure-power normalization, positive limiting fourth defect, or full field limit follows from the reviewed result. No material mathematical correction is required. No peer file was modified and no numerical computation was used as proof.
