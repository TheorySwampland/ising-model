# An exponential tail for the complete surplus source list

Research date: 2026-10-06. Ising 3.3.2, batch 13, radial branch. This is a separate supplement to the frozen `batch13-radial-surplus-center-ward.md`; that manuscript is unchanged. The model is the prescribed critical, free, zero-field nearest-neighbor Ising state on \(\mathbb Z^3\), and all Gaussian widths are real.

The result controls **all source occurrences** under the surplus-weighted current ensemble, with its actual surplus normalizer. The proof changes the entire positive source in the unnormalized list numerator. It needs neither an inverse Binder loss nor an estimate conditioned on a fixed source order.

## 1. Statement

Write

\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad V_N=E(w_N\cdot\sigma)^2,\quad
b_N=V_N^{-1/2},\quad f_N=b_Nw_N,\quad B_N=3-E(f_N\cdot\sigma)^4.
\tag{ST1}
\]

Let \(\mathcal R_{N,z}\) be the actual surplus-weighted complete even Taylor current law, including a selected index, as in ES13 and SW2. Its ordered list is \(P=(p_1,\ldots,p_m)\), with repeated occurrences retained. Define the full list radius

\[
Q_N(P)=\sum_{j=1}^m\frac{|p_j|^2}{N^2}.
\tag{ST2}
\]

For every fixed \(Z<\infty\), there is a finite constant \(C_Z\), independent of \(N,z,B_N\), such that

\[
\boxed{
\sup_{N\ge1,\ 0<z\le Z}
E_{\mathcal R_{N,z}}\exp\!\left[\frac14Q_N(P)\right]\le C_Z.
}
\tag{ST3}
\]

In particular,

\[
P_{\mathcal R_{N,z}}\{\max_{j\le m}|p_j|>RN\}
\le C_Ze^{-R^2/4}\qquad(R\ge0).
\tag{ST4}
\]

Every fixed moment of the scaled complete-list radius, its diameter, and its centered relative radius is therefore bounded uniformly in the same range. This is a spatial tail statement for the marked source list. It does not exclude near collisions or prove convergence of its shape law.

## 2. The general-source numerator and its variance factor

For any nonzero nonnegative summable source \(f\), put

\[
Y_f=f\cdot\sigma,\qquad v_f=E Y_f^2,\qquad
M_f(z)=Ee^{zY_f},\qquad B_f=-\kappa_4(Y_f).
\]

Use the same even list law and currents as in the retained ES construction. Its list probability is

\[
\frac{z^m\prod_jf(p_j)\,g_{A(P)}}{m!M_f(z)},
\qquad (n_0,n_1)\mid P\sim\mu_0\otimes\mu_{A(P)},
\]

Here \(g_A=E\sigma_A\), \(\mu_A\) is the retained current law with boundary \(A\), and \(\mu_0=\mu_\varnothing\). Set \(A(P)=\triangle_{j=1}^m\{p_j\}\): every boundary set is reduced modulo two while the list itself is not. The number \(c_i\) counts all list occurrences in the component of \(p_i\) in the positive support of \(n_0+n_1\). Component parity makes \(c_i\) even and at least two, including repeated occurrences at a single vertex. If \(S=\sum_i(c_i-2)\), the full switching identity is

\[
D_f(z):=ES=z^2v_f-zM_f'(z)/M_f(z).
\tag{ST5}
\]

The coefficient is \(z^2v_f\), including for the wider source below. Define

\[
W_f(z):=M_f(z)D_f(z)=z^2v_fM_f(z)-zM_f'(z).
\tag{ST6}
\]

Integrate out the currents by setting

\[
K_{m,i}(P)=g_{A(P)}E_{\mu_0\otimes\mu_{A(P)}}(c_i-2)\ge0.
\]

Then the exact unnormalized list/index numerator is

\[
\boxed{
W_f(z)=\sum_{\substack{m\ge4\\m\ \text{even}}}\frac{z^m}{m!}
\sum_{P\in(\mathbb Z^3)^m}\left(\prod_j f(p_j)\right)
\sum_{i=1}^mK_{m,i}(P).
}
\tag{ST7}
\]

Every term is nonnegative; the zero-label and two-label sectors have zero surplus. The coefficient contains the original source partition and the current connectedness factor. It is independent of the chosen positive weights \(f\). It has not been replaced by a product of independent current-component probabilities.

For the source \(f_N\), multiplying the entire product of source coefficients by \(\exp[Q_N(P)/4]\) gives exactly

\[
\prod_j f_N(p_j)e^{|p_j|^2/(4N^2)}
=\prod_j g_N(p_j),\qquad g_N=b_Nw_{\sqrt2N}.
\]

The same \(b_N\) is used in \(g_N\), so \(v_{g_N}\) need not equal one. Equation ST7 now proves

\[
\boxed{
E_{\mathcal R_{N,z}}e^{Q_N(P)/4}
=\frac{W_{g_N}(z)}{W_{f_N}(z)}.
}
\tag{ST8}
\]

Both the MGF and the surplus mass in the denominator are retained. Replacing \(W_{g_N}\) by a quantity centered at variance one would break this identity.

## 3. One Gaussian convolution controls both required source norms

Let

\[
S_N=\sum_yw_N(y),\qquad p_N(y)=w_N(y)/S_N.
\]

Completing the square gives the exact lattice convolution formula

\[
(p_N*w_N)(x)
=w_{\sqrt2N}(x)\,
\frac{\sum_y e^{-|y-x/2|^2/N^2}}{S_N}.
\tag{ST9}
\]

For all real \(N\ge1\), the denominator is at most \(C N^3\), while the numerator is at least \(cN^3\), uniformly in the center \(x/2\). These bounds follow either from the complete theta formula or elementary Gaussian lattice sums with the center reduced to one cell. Hence one fixed \(D\ge1\) gives

\[
\boxed{g_N\le D\,p_N*f_N\quad\text{pointwise}.}
\tag{ST10}
\]

Because \(G(x-y)\ge0\), the covariance norm is monotone on the positive source cone. The \(L^2\) triangle inequality and exact integer stationarity then give

\[
\sqrt{v_{g_N}}\le D\|(p_N*f_N)\cdot\sigma\|_2
\le D\sum_y p_N(y)\|(T_yf_N)\cdot\sigma\|_2=D.
\tag{ST11}
\]

For the fourth defect, put

\[
\mathfrak q(f)=[-\kappa_4(f\cdot\sigma)]^{1/4},\qquad f\ge0.
\]

The retained marked-pair theorem states that
\(\mathcal T(r,r,a,b):=-\kappa_4(r\cdot\sigma,r\cdot\sigma,a\cdot\sigma,b\cdot\sigma)\ge0\)
for signed \(r\) and nonnegative \(a,b\). Here is the precise positive-cone consequence used below. For \(F(f)=\mathcal T(f,f,f,f)\),
\(D^2F(f)[r,r]=12\mathcal T(r,r,f,f)\ge0\), so \(F\) is convex on the nonnegative cone. Its nonnegative fourth root is one-homogeneous. If \(A=\mathfrak q(f)>0\) and \(B=\mathfrak q(g)>0\), convexity gives
\(F((f+g)/(A+B))\le1\), by writing this argument as the convex combination of \(f/A\) and \(g/B\) with coefficients \(A/(A+B)\), \(B/(A+B)\). Thus
\(\mathfrak q(f+g)\le\mathfrak q(f)+\mathfrak q(g)\); zero-source cases follow directly. Positivity for a nonzero positive source follows from the retained diagonal lower bound \(F(f)\ge2\sum_x f_x^4\).
For \(h=f+tg\ge0\), the derivative
\(\frac d{dt}F(f+tg)=4\mathcal T(h,h,h,g)\ge0\) uses the same marked-pair theorem. It proves pointwise monotonicity on the positive cone. No norm assertion on signed sources is needed.

Applying these two consequences to the same convolution proves

\[
\mathfrak q(g_N)\le D\mathfrak q(p_N*f_N)
\le D\sum_y p_N(y)\mathfrak q(T_yf_N)
=D\mathfrak q(f_N).
\]

Consequently

\[
\boxed{v_{g_N}\le D^2,\qquad B_{g_N}\le D^4 B_N.}
\tag{ST12}
\]

The countable convolution is justified by finite probability mixtures followed by \(\ell^1\) convergence; covariance moments and fourth cumulants are continuous under that convergence at each fixed \(N\). Translation invariance is used after passing to the actual infinite-volume state. No uniform translation symmetry of finite free boxes is presumed.

This proof of the fixed-width variance comparison only uses the same Gaussian convolution and the positive covariance norm. It does not require a critical exponent, regular variation, or the all-ratio infrared theorem.

## 4. Scalar bounds and cancellation of the Binder factor

For any positive source \(u\) with variance \(v_u\), the scalar Lee–Yang product, applied with its own variance, gives

\[
0\le D_u(z)\le\frac{z^4B_u}{6},\qquad
1\le M_u(z)\le e^{z^2v_u/2}\quad(z\ge0).
\tag{ST13}
\]

To check the first inequality without a normalization convention, if \((p_j)\) are the variance-one canonical parameters of \(Y_u/\sqrt{v_u}\), then

\[
D_u(z)=\frac{z^4v_u^2}{2}\sum_j\frac{p_j^2}{1+v_up_jz^2/2},\qquad
B_u=3v_u^2\sum_jp_j^2.
\]

For the actual variance-one source \(f_N\), the same product also gives

\[
W_{f_N}(z)=M_{f_N}(z)D_{f_N}(z)
\ge\frac{z^4B_N}{6(1+z^2/2)}.
\tag{ST14}
\]

By ST12–ST13,

\[
W_{g_N}(z)\le e^{D^2z^2/2}\frac{z^4D^4B_N}{6}.
\]

Divide this by ST14 and use ST8. A possible explicit constant is

\[
\boxed{
E_{\mathcal R_{N,z}}e^{Q_N(P)/4}
\le D^4(1+Z^2/2)e^{D^2Z^2/2}\qquad(0<z\le Z).
}
\tag{ST15}
\]

The \(z^4B_N\) factor cancels exactly. No lower rate for \(B_N\) is needed. This proves ST3 uniformly also as \(z\downarrow0\).

## 5. Fixed-width source passage and geometric consequence

At each fixed \(N,z\), both \(f_N\) and \(g_N\) belong to \(\ell^1\), with the same fixed coefficient \(b_N\). Start with finite spatial truncations using this coefficient. The general-source identity ST5 is valid without renormalizing their variances. Pass the outer free boxes for each fixed list using the already retained current construction. Then sum the full Taylor list with its nonnegative coefficients, as in the retained even-surplus proof.

More directly for ST8, after the infinite-state fixed-list coefficients \(K_{m,i}\) are defined, increase the source cutoff. The unnormalized sums ST7 increase termwise for both sources. Their scalar limits are finite because their spin sums and MGFs converge under \(\ell^1\) truncation and their moments converge. The denominator tends to \(W_{f_N}(z)>0\). Tonelli and monotone convergence therefore give the exact full-list exponential expectation, including its finiteness. A priori uniform integrability of that unbounded list observable is not assumed; the identity and ST15 prove it in the required form.

For the geometric conclusions, \(\max_j|p_j|^2/N^2\le Q_N(P)\), so Markov's inequality gives ST4. If \(\bar p=m^{-1}\sum_jp_j\), then

\[
\sum_j|p_j-\bar p|^2/N^2\le Q_N(P),\qquad
\max_{i,j}|p_i-p_j|^2/N^2\le2Q_N(P).
\tag{ST16}
\]

The second inequality is simply \(|a-b|^2\le2(|a|^2+|b|^2)\). Thus the centered full radius has the same exponential parameter \(1/4\), and the squared scaled diameter has exponential parameter \(1/8\). Every fixed polynomial moment follows. Neither estimate controls a lower bound on pair distances or selects a unique subsequential shape.

There is also a joint source-order version, useful for truncating the full marked list. For every fixed \(\theta\ge0\), the exact Taylor numerator gives

\[
\boxed{
E_{\mathcal R_{N,z}}e^{\theta m+Q_N(P)/4}
=\frac{W_{g_N}(e^\theta z)}{W_{f_N}(z)}
\le D^4e^{4\theta}(1+Z^2/2)
\exp\!\left[\frac{D^2e^{2\theta}Z^2}{2}\right].
}
\tag{ST17}
\]

The inequality repeats ST13–ST14 with \(e^\theta z\) in the numerator. In particular, full-list polynomial spatial moments restricted to \(m>K\) have uniform exponentially decaying tails, by reducing the radius exponential parameter slightly and using \(e^{\theta m}\). This is a joint positive-list identity, with no conditional independence of order and geometry.

## 6. Source record

The general-source surplus identity ST5 and its fixed-list/source passage are ES1–ES9 of the completely read and reviewed `work/even-taylor-surplus-radial-flow.md`. The coefficient \(K_{m,i}\), its source-normalizer cancellation, and the actual surplus probability are also recorded in the frozen SW manuscript. ST8 is a new exact change of the complete positive source numerator.

The scalar canonical bounds are the retained Lee–Yang product, freshly rechecked in `work/lee-yang-coordinates.md`, Sections 1–2, and in ES24. Their normalization for a source of variance \(v_u\) is explicitly restored in Section 4 above. The positive fourth-root Hölder and Gaussian convolution statements were read in the complete `work/surplus-four-point-weighted-comparison.md`; the needed convolution is additionally derived in ST9.

For the exact positive-cone assumptions and proof, a fresh section reading covered `work/gaussian-pinning-residual.md`, lines 515–635, containing AT2–AT8 and their proofs; this is a section reading, not a fresh full reading of that manuscript. A fresh complete reading also covered `work/fourth-cumulant-matrix-and-field-comparison.md`: its Section 1 derives the marked-pair positive-semidefinite form from arbitrary-field scalar covariance domination, and Section 7 proves convexity, strict positive-source nondegeneracy, Minkowski, and countable translation-mixture contraction. The short cone proof in Section 3 above repeats exactly the consequence needed here. This supplement does not claim a new primary-paper rereading of the external covariance-domination theorem. No higher signed cumulant sign or factorization of physical current components is used.

The new proof requires no numerical checker, simulation, new current limit theorem, or Gaussian variance regular-variation hypothesis. All existing files and other units remain read-only.
