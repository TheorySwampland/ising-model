# Summable third response on a signed critical row

Research date: 2026-10-08. A uniform spatial bound for the third energy cumulant is proved below for arbitrary critically dominated signed backgrounds, including saturated couplings. It is weaker than the unresolved Gaussian triangle bound but is absolutely summable in both additional row positions. The new ingredient is stability of the positive critical row propagator under small finite \(\ell^2\) perturbations, including outward perturbations. A finite-volume complex-parameter estimate then improves the third-response decay.

Consequently the signed row covariance operator is Lipschitz in the sup norm of its coupling profile, and the actual homogeneous softened pressure is \(C^3\) through its one-sided endpoints. Both finite-width and actual finite-segment pressures converge in \(C^3\). Auxiliary couplings outside the critically dominated class are used only in finite volumes; no infinite enhanced-line Gibbs state or uniqueness theorem is assumed.

The later [logarithmic third-response theorem](logarithmic-third-response.md#hölder-modulus-of-the-third-response) sharpens the anchored third-response and pressure third-derivative modulus to \(O(\delta^{1/3}\log(e/\delta)^{2/3})\). It gives uniform \(C^{3,\gamma}\) pressure bounds and convergence of both approximations for every \(0<\gamma<1/3\). The earlier estimates and proofs below remain valid.

## Row theorem

Let \(\beta=\beta_c\), and consider a finite free cubic box with real couplings \(|\kappa_e|\le\beta\). The selected row consists of disjoint transverse bonds

\[
e_i=\{(0,0,i),(1,0,i)\},
\qquad E_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)}.
\tag{1}
\]

Indices in finite-volume sums range over the row bonds present in the box. Put

\[
h(n)=\frac1{1+|n|},
\quad q=\|h\|_{\ell^2}=\sqrt{\frac{\pi^2}{3}-1},
\quad B=\max\{1,2K_{\rm IR}\},
\quad \rho=\frac1{8qB},
\tag{2}
\]

\[
L=\frac{13}{\rho}(8B^2)^{4/5},
\quad
C_{\rm tail}=\frac{4\sqrt5\,L}{1-2^{-1/10}},
\quad
C_{\rm sum}=9L+C_{\rm tail}.
\tag{3}
\]

For
\(T_\kappa(i,j,k)=\operatorname{cum}_\kappa(E_i,E_j,E_k)\),
the following estimates hold uniformly in the box and the signed background:

\[
\boxed{
\left(\sum_k|T_\kappa(i,j,k)|^2\right)^{1/2}
\le Lh(i-j)^{8/5},
}
\tag{4}
\]

\[
\boxed{
\sum_{\max\{|j-i|,|k-i|\}>R}|T_\kappa(i,j,k)|
\le C_{\rm tail}R^{-1/10},
\qquad R\in\mathbb N,\ R\ge1,
}
\tag{5}
\]

\[
\boxed{
\sup_i\sum_{j,k}|T_\kappa(i,j,k)|
\le C_{\rm sum}.
}
\tag{6}
\]

The same estimates hold in every canonical infinite-volume state with \(|\kappa_e|\le\beta_c\). Repeated indices are included. The constants are explicit model constants, not optimized.

## Positive outward comparison

Take a finitely supported real row vector \(v\) with \(\|v\|_2=1\), and write \(a_i=|v_i|\). On the same finite free box, define a positive reference with coupling \(\beta+s a_i\) on the selected row bonds and coupling \(\beta\) on every other edge, where \(s\ge0\). Let \(G_s\) be its spin two-point function.

Every pair of row endpoints \(x_i^\alpha,x_j^\gamma\), with \(\alpha,\gamma\in\{0,1\}\), initially satisfies

\[
G_0(x_i^\alpha,x_j^\gamma)\le Bh(i-j)
\tag{7}
\]

by ferromagnetic comparison to the full critical state and the standing infrared estimate. This includes coincident endpoints.

For any integers \(i,j,l\),

\[
h(i-l)h(j-l)
\le h(i-j)\,[h(i-l)+h(j-l)].
\tag{8}
\]

Indeed, after clearing the positive denominators this is
\(1+|i-j|\le2+|i-l|+|j-l|\).
Cauchy–Schwarz therefore gives

\[
\sum_l a_lh(i-l)h(j-l)
\le2q\|a\|_2h(i-j)=2qh(i-j).
\tag{9}
\]

Define the finite maximum

\[
M(s)=\max_{i,j,\alpha,\gamma}
\frac{G_s(x_i^\alpha,x_j^\gamma)}{h(i-j)}.
\]

The existing coefficient-one energy comparison, applied in this positive finite model, gives

\[
\begin{aligned}
0\le\frac{d}{ds}G_s(x_i^\alpha,x_j^\gamma)
&\le\sum_l a_l
\bigl[
G_s(x_i^\alpha,x_l^0)G_s(x_j^\gamma,x_l^1)\\
&\hspace{38mm}
+G_s(x_i^\alpha,x_l^1)G_s(x_j^\gamma,x_l^0)
\bigr]\\
&\le4qM(s)^2h(i-j).
\end{aligned}
\tag{10}
\]

Integrating each entry and taking the finite maximum yields
\(M(s)\le B+4q\int_0^sM(u)^2du\).
Scalar comparison gives

\[
M(s)\le\frac{B}{1-4qBs}\le2B,
\qquad 0\le s\le\rho.
\tag{11}
\]

This is a scalar maximum argument on a finite graph, not an operator-order inference from an entrywise matrix inequality.

Now let \(\kappa+xv\) denote the original signed field with row increments \(xv_i\), for real \(|x|\le\rho\). These auxiliary real couplings may lie outside \([-\beta,\beta]\), but their magnitudes are bounded by the positive reference at \(s=|x|\). The finite-graph signed energy theorem remains applicable there. From (11),

\[
|\operatorname{Cov}_{\kappa+xv}(E_i,E_j)|
\le a_{ij}:=\min\{1,8B^2h(i-j)^2\}.
\tag{12}
\]

For the finite score \(S_v=\sum_l v_lE_l\), the same comparison and the convolution operator bound imply

\[
\operatorname{Var}_{\kappa+xv}(S_v)
\le8B^2\sum_{l,m}|v_l v_m|h(l-m)^2
\le8B^2q^2=:A_*.
\tag{13}
\]

Every assertion so far concerns finite-volume probability measures. In particular, no critical comparison at an enhanced infinite coupling field is invoked.

## Uniform score moment

The same outward variance estimate has a direct real-parameter consequence. For any finite real row vector \(d\), set

\[
R_d=\|d\|_2,\qquad
X_d=\sum_i d_i(E_i-\langle E_i\rangle_\kappa).
\]

If \(R_d>0\), apply (13) in direction \(v=d/R_d\). The centered logarithmic moment \(\psi(\lambda)=\log\langle e^{\lambda X_d}\rangle_\kappa\) has \(\psi(0)=\psi'(0)=0\) and \(\psi''(\lambda)\le A_*R_d^2\) whenever \(|\lambda|R_d\le\rho\). Thus

\[
\boxed{
\left\langle e^{\lambda X_d}\right\rangle_\kappa
\le\exp\!\left(\frac{A_*}{2}\lambda^2R_d^2\right),
\qquad |\lambda|R_d\le\rho.
}
\tag{13a}
\]

Both signs of \(\lambda\) are allowed; the auxiliary tilted laws in this argument are still finite-volume laws. Since \(A_*\rho^2/2=1/16\), it follows that

\[
\left\langle e^{\rho|X_d|/R_d}\right\rangle_\kappa
\le2e^{1/16},
\qquad
\boxed{
\|X_d\|_p
\le[2e^{1/16}p!]^{1/p}\frac{\|d\|_2}{\rho},
\quad p\in\mathbb N.
}
\tag{13b}
\]

The moment estimate uses \(u^p\le p!e^u\) for \(u\ge0\). For \(d=0\), the score is zero and the moment assertion is immediate.

These estimates are uniform in the signed background, finite volume, and transverse width. At a canonical critically dominated background, first pass each fixed finite score through local convergence. For an infinite \(d\in\ell^2\), (13b) applied to differences of finite truncations makes the centered scores Cauchy in every finite \(L^p\). Their limits agree with the existing \(L^2\) score. Norm convergence passes (13b), and an almost-sure subsequence plus Fatou passes (13a) and its absolute-exponential consequence. This constructs no infinite Gibbs state at an outward coupling profile.

In particular, for \(H=2\beta\sum_{i\in I}E_i\) on any \(n\)-bond finite row block, in its actual signed background,

\[
\boxed{
\left\langle
|H-\langle H\rangle_\kappa|^4
\right\rangle_\kappa
\le
48e^{1/16}\left(\frac{2\beta}{\rho}\right)^4 n^2.
}
\tag{13c}
\]

This is uniform already in finite free boxes and strips. It does not require a homogeneous softened state, allocation association, or a preliminary transverse-volume limit.

For the bounded-\(\ell^2\), vanishing-sup-norm score sequences in the [Gaussian likelihood theorem](line-response-continuity.md#gaussian-likelihood-limit), (13b) supplies uniform integrability of every fixed score moment. Their Gaussian weak limits therefore also hold in every polynomial moment. The same conclusion applies to their log likelihoods, which differ from the scores by convergent deterministic normalizers. Under the admissible alternative laws, center the scores in those laws and use the existing bounded \(\ell^2\) mean shift to obtain the analogous moment conclusion. This argument controls scores and log likelihoods. The subsequent [weighted line-response theorem](weighted-line-response.md) supplies the stronger complete real Laplace and likelihood-power convergence, using a reference estimate sensitive to the spread of the coefficients.

## Complex covariance and differentiation

For complex \(z\), consider the finite-volume normalized covariance

\[
f_{ij,v}(z)=\operatorname{Cov}_{\kappa+zv}(E_i,E_j),
\]

where normalized expectations are defined by their finite partition functions whenever the denominator is nonzero. Write \(z=x+iy\). Relative to the real tilted law at \(x\), the centered partition ratio is

\[
e^{-iy\langle S_v\rangle_{\kappa+xv}}
\frac{Z_{\kappa+(x+iy)v}}{Z_{\kappa+xv}}
=
\left\langle
e^{iy(S_v-\langle S_v\rangle_{\kappa+xv})}
\right\rangle_{\kappa+xv}.
\]

The real part is at least \(1-y^2A_*/2\). Since \(A_*\rho^2=1/8\), this is at least \(15/16\) on \(|z|\le\rho\). Hence this disk is zero-free. A bounded spin observable has complex normalized expectation of absolute value at most \(16/15\), so, safely,

\[
|f_{ij,v}(z)|\le6\quad(|z|\le\rho),
\qquad
|f_{ij,v}(x)|\le a_{ij}\quad(x\in[-\rho,\rho]).
\tag{14}
\]

These bounds are uniform in the support of \(v\), in the box, and in the signed baseline.

Here is the elementary analytic interpolation used to extract a spatial derivative. If \(f\) obeys (14), write \(a=a_{ij}\) and choose
\(\eta=\rho a^{1/5}/8\).
The fourth-order centered difference

\[
\frac{-f(2\eta)+8f(\eta)-8f(-\eta)+f(-2\eta)}{12\eta}
\]

has absolute value at most \(3a/(2\eta)=12a^{4/5}/\rho\). On the real interval \([-2\eta,2\eta]\), Cauchy's estimate on circles of radius \(\rho/2\) gives
\(\sup|f^{(5)}|\le5!\,6(2/\rho)^5\).
Taylor's remainder bounds the difference from \(f'(0)\) by
\(\eta^4\sup|f^{(5)}|/18\le5a^{4/5}/(16\rho)\).
Therefore

\[
|f_{ij,v}'(0)|
\le\frac{13}{\rho}a_{ij}^{4/5}
\le Lh(i-j)^{8/5}.
\tag{15}
\]

Finite normalized differentiation identifies

\[
f_{ij,v}'(0)=\sum_kv_kT_\kappa(i,j,k).
\tag{16}
\]

Taking the supremum over all real unit \(\ell^2\) vectors proves (4). No positivity of \(T_\kappa\), no signed clock derivative comparison, and no Gaussian triangle theorem is used.

## Double summability and critical passage

Fix \(i\). On the dyadic annulus
\(R<\max\{|j-i|,|k-i|\}\le2R\),
symmetry in \(j,k\) lets one bound the sum by twice the part with
\(R<|j-i|\le2R\).
There are \(2R\) such \(j\)'s and at most \(4R+1\le5R\) allowed \(k\)'s. Cauchy–Schwarz and (4) give

\[
\begin{aligned}
\sum_{R<\max\{|j-i|,|k-i|\}\le2R}
|T_\kappa(i,j,k)|
&\le
2(2R)\sqrt{5R}\,L(1+R)^{-8/5}\\
&\le4\sqrt5\,L R^{-1/10}.
\end{aligned}
\tag{17}
\]

Summing the geometric series of dyadic annuli proves (5). The nine terms with both distances at most one contribute at most \(9L\), proving (6).

At an original critically dominated infinite field, each fixed finite collection of spin moments is the limit of its free-box counterparts by [canonical uniqueness](thermodynamic-limit.md). First pass (4)–(6) for finite index sets and then exhaust those sets. This proves the same estimates in the canonical state, including the uniform tail (5).

Only derivatives at the original critically dominated background are passed to infinite volume. The real outward references and complex Gibbs quotients used in the proof remain finite-volume auxiliary objects.

## Lipschitz row response

Let two critically dominated signed backgrounds \(\kappa,\kappa'\) agree away from the selected row. Their row covariance operators satisfy

\[
\boxed{
\|\mathsf C(\kappa')-\mathsf C(\kappa)\|_{\ell^2\to\ell^2}
\le C_{\rm sum}\|\kappa'-\kappa\|_{\ell^\infty(\mathrm{row})}.
}
\tag{18}
\]

For a finite row difference \(d\), differentiation along the admissible segment gives the entry derivative
\(\sum_kd_kT_{\kappa+td}(i,j,k)\).
Its absolute row and column sums are at most
\(C_{\rm sum}\|d\|_\infty\) by (6), so integration and Schur's bound prove (18). For an infinite difference, truncate the row change, use uniqueness for each covariance entry, and pass the common row-sum bound by finite sums and exhaustion. No operator-norm convergence is deduced from local convergence alone.

This replaces the logarithmic modulus in [line-response-continuity.md](line-response-continuity.md) by a Lipschitz modulus. In particular, its centered exponential density and information identities have quadratic approximation errors bounded by constants times
\(\|d\|_2^2\|d\|_\infty\)
for admissible square-summable increments. Those identities are unchanged; this theorem improves their remainder.

## Third derivative of the softened pressure

Use the actual straight softened row and notation of [softened-pressure-regularity.md](softened-pressure-regularity.md). A fixed spatial translation and coordinate permutation identify its rung energies \(X_j\) with (1). Let \(\mu_t\), \(0\le t\le1\), have row coupling \(\beta(2t-1)\), and put

\[
\Theta(t)=
\sum_{j,k\in\mathbb Z}
\operatorname{cum}_{\mu_t}(X_0,X_j,X_k).
\tag{19}
\]

The series is absolutely and uniformly convergent, with tail bounded by (5). It is continuous in \(t\): each finite sum is continuous by canonical uniqueness, and the tail is uniform.

For completeness, differentiating the susceptibility does not assume an infinite-source exponential density. First change \(t\) to \(s\) on a finite row interval. The bounded local tilt gives the difference of any fixed covariance as the integral of a finite sum of third cumulants. Exhaust that interval. Local uniqueness identifies the states along the path, and (5)–(6) justify passing their integrals and sums. Thus

\[
C_t(j)-C_s(j)
=2\beta\int_s^t
\sum_k\operatorname{cum}_{\mu_u}(X_0,X_j,X_k)\,du.
\]

Summing \(j\), again using (5)–(6), gives

\[
\chi(t)-\chi(s)=2\beta\int_s^t\Theta(u)\,du.
\tag{20}
\]

The already established identity \(p''=4\beta^2\chi\) therefore yields

\[
\boxed{
p\in C^3([0,1]),
\qquad
p'''(t)=8\beta^3\Theta(t),
\qquad
\sup_{0\le t\le1}|p'''(t)|
\le8\beta^3 C_{\rm sum}.
}
\tag{21}
\]

Endpoint derivatives are taken from the admissible side. This asserts no differentiability of an infinite enhanced-line pressure outside \([0,1]\).

The two natural approximations improve to

\[
\boxed{
\|p_r-p\|_{C^3([0,1])}\longrightarrow0,
\qquad
\|f_N-p\|_{C^3([0,1])}\longrightarrow0.
}
\tag{22}
\]

For finite transverse width, first remove free longitudinal ends. The same third-cumulant bounds pass uniformly in width. The preceding finite-row interpolation identifies
\(p_r'''=8\beta^3\Theta_r\).
Joint parameter-and-width local convergence, already used for the \(C^2\) theorem, makes every fixed finite sum in \(\Theta_r\) converge uniformly in \(t\). The common double tail proves uniform convergence of the full sums. Together with the existing \(C^2\) convergence, this gives the first assertion in (22).

For the actual finite-segment law \(\mu_{N,t}\), normalized finite differentiation gives

\[
f_N'''(t)
=\frac{8\beta^3}{N}
\sum_{i,j,k=1}^N
\operatorname{cum}_{\mu_{N,t}}(X_i,X_j,X_k).
\tag{23}
\]

Its couplings remain critically dominated, so (5)–(6) hold uniformly in \(N,t\) and in the anchor \(i\). Truncate the offsets \(|j-i|,|k-i|\) at a fixed \(R\), with uniform error at most \(C_{\rm tail}R^{-1/10}\). At anchors whose distance from both segment endpoints tends to infinity, the shifted local laws converge to \(\mu_t\), uniformly in \(t\), by uniqueness and compactness of the parameter interval. For fixed offsets, average this local convergence over the interior anchors; the boundary fraction is controlled by (6). Let \(N\to\infty\), then remove the fixed local and boundary cutoffs. This proves uniform convergence of (23) to (21), and hence the second assertion in (22).

In particular the second-order pressure Taylor remainder is uniformly \(O(|u|^3)\) for admissible increments. Continuity of \(p'''\) also gives the usual uniform third-order Taylor expansion with remainder \(o(|u|^3)\).

## Hölder pressure response

The subsequent [Hölder response derivation](../msg/signed-third-response-holder.md) strengthens this continuity using the existing local clock bound, without differentiating the full third-response sum a fourth time. Put

\[
\alpha=\frac1{11},\qquad
c=\coth\beta,\qquad
K_4=8B^2(c^2+2c+3),
\]

\[
H_*=\max\{51K_4+2C_{\rm tail},\,2C_{\rm sum}\},
\qquad H_p=8\beta^3H_*(2\beta)^\alpha.
\tag{24}
\]

For any critically dominated signed background, symmetry of the fourth energy cumulant permits its farthest pair to be chosen as the two probes in the [all-order clock estimate](clock-response-comparison.md). Its two-insertion constant gives

\[
|\operatorname{cum}_\kappa(E_i,E_j,E_k,E_l)|
\le\frac{K_4}{(1+\operatorname{diam}\{i,j,k,l\})^2}.
\tag{25}
\]

For a fixed triple of diameter \(d\), summing this majorant over \(l\) gives at most \(3K_4/(1+d)\). Consequently two admissible profiles agreeing off the row, with row sup difference \(\delta\), satisfy
\(|T_{\kappa'}(i,j,k)-T_\kappa(i,j,k)|\le3K_4\delta/(1+\operatorname{diam}\{i,j,k\})\).
This follows first by finite-support interpolation, then by local uniqueness for an arbitrary row difference.

For any row index set \(I\), write
\(\Theta_\kappa^I(i)=\sum_{j,k\in I}T_\kappa(i,j,k)\).
Inside the integer cutoff \(\max\{|j-i|,|k-i|\}\le R\), the reciprocal-diameter sum is at most \(8R+1\). Outside it use the two tails in (5). Choosing \(R=\lceil\delta^{-10/11}\rceil\) for \(0<\delta\le1\), and using (6) for \(\delta>1\), proves

\[
\sup_i|\Theta_{\kappa'}^I(i)-\Theta_\kappa^I(i)|
\le H_*\delta^{1/11}.
\tag{26}
\]

This includes clipped index sets and nonstationary segment backgrounds. Apply it to (21), its finite-width counterpart, and (23), whose row coupling change is at most \(2\beta|t-s|\). Uniformly for \(g\in\{p,p_r,f_N\}\),

\[
\boxed{
|g'''(t)-g'''(s)|\le H_p|t-s|^{1/11},
\qquad p\in C^{3,1/11}([0,1]).
}
\tag{27}
\]

All endpoint derivatives remain one-sided. Combined with (22), the common Hölder modulus gives
\(p_r\to p\) and \(f_N\to p\) in \(C^{3,\gamma}([0,1])\) for every \(0<\gamma<1/11\); convergence in the endpoint Hölder norm is not asserted. The third-order Taylor estimate also improves uniformly to

\[
\left|g(t+u)-g(t)-g'(t)u-\frac{g''(t)}2u^2-\frac{g'''(t)}6u^3\right|
\le\frac{H_p|u|^{3+\alpha}}
{(1+\alpha)(2+\alpha)(3+\alpha)},
\quad t,t+u\in[0,1].
\tag{28}
\]

The [independent Hölder review](../msg/signed-third-response-holder-review.md) checks the constants, arbitrary-profile passage, clipped segment identity, Taylor remainder, and weaker Hölder-norm convergence in the full derivation. This addendum proves no fourth pressure derivative or failure of one.

## Scope and review

The Gaussian triangle inequality for arbitrary signed multicyclic graphs remains open. The new result instead supplies a symmetric, uniform tail estimate strong enough for both row sums and for the actual third pressure derivative. It establishes neither a fourth pressure derivative nor analyticity, a positive entire-line fidelity, a displacement Ward identity, or a non-Gaussian bulk limit.

The proof uses the existing finite-graph signed energy comparison, the critical infrared bound, and canonical uniqueness. The positive auxiliary estimate, zero-free disk, centered differentiation, and dyadic sum are recorded in [the analytic source note](../msg/signed-third-spatial-route.md). The independent [complete actual-file review](../msg/signed-spatial-third-response-review.md) passes equations (1)–(23), including the revised uniform source proof. A separate [pressure-interface review](../msg/signed-row-pressure-review.md) checks both \(C^3\) approximation limits. The research lead independently reconstructed the full canonical proof. No numerical scan is used in this proof.
