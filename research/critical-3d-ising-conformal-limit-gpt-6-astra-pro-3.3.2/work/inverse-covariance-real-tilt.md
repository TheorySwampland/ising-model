# An inverse-covariance response and quantitative real Gaussian tilt

Date: 2026-10-06. The first part is a finite-graph consequence of the already proved absolute-field Loewner comparison. The final part passes it to the specified critical free Ising state on \(\mathbb Z^3\), at every actual real Gaussian observation scale. The result quantifies the real-tilt gradient-energy loss, with all field-dependent means retained.

## 1. Finite graph and differential statement

Let a finite Ising ferromagnet have finite nonnegative pair couplings and external field \(h\ge0\). Write

\[
m_a(h)=\mathbb E_h\sigma_a,\qquad
C_h=\operatorname{Cov}_h(\sigma),\qquad Q_h=C_h^{-1}.
\tag{AI1}
\]

Every configuration has positive probability, so \(C_h\) is positive definite: a nonconstant linear spin function cannot have zero variance under a measure with full support. Thus \(Q_h\) exists.

The new inverse response is

\[
\boxed{
\partial_{h_a}Q_h
\succeq
\frac{2m_a(h)}{1-m_a(h)^2}\,e_ae_a^{\mathsf T}
}
\qquad(h\ge0).
\tag{AI2}
\]

Its proof uses only the existing absolute-field covariance theorem

\[
C_u\succeq C_v\qquad(v\ge|u|),
\tag{AI3}
\]

and the exact law of total covariance.

Fix \(a\), and condition on \(\sigma_a=\pm1\). Let \(C^\pm\) be the conditional covariance matrices, extended by zero in row and column \(a\); let \(\mu^\pm\) be the full conditional mean vectors, \(d=\mu^+-\mu^-\), and \(p=(1+m_a)/2\). These conditional objects do not depend on \(h_a\). The induced fields on the remaining graph are \(h_x\pm J_{xa}\). Since

\[
h_x+J_{xa}\ge|h_x-J_{xa}|,
\]

(AI3) gives \(C^-\succeq C^+\).

The covariance decomposition is

\[
C_h=pC^++(1-p)C^-+p(1-p)dd^{\mathsf T}.
\tag{AI4}
\]

The exact derivative identities are

\[
\partial_{h_a}p=(1-m_a^2)/2,\qquad
c_a:=C_he_a=(1-m_a^2)d/2.
\tag{AI5}
\]

Differentiate (AI4), retaining the derivative of \(p(1-p)\), to obtain

\[
\boxed{
-\partial_{h_a}C_h
=\frac{1-m_a^2}{2}(C^--C^+)
+\frac{2m_a}{1-m_a^2}\,c_ac_a^{\mathsf T}.
}
\tag{AI6}
\]

Both terms are positive semidefinite, because \(m_a\ge0\) at nonnegative field. Finally,

\[
\partial_{h_a}Q_h=-Q_h(\partial_{h_a}C_h)Q_h,
\qquad Q_hc_a=e_a,
\]

and congruence of (AI6) proves (AI2). More precisely, the remainder after the displayed rank-one term is

\[
\frac{1-m_a^2}{2}Q_h(C^--C^+)Q_h\succeq0.
\tag{AI7}
\]

The inverse response is not a claim about the entrywise signs of \(Q_h\), and does not establish an inverse-covariance M-matrix property.

## 2. Integrated diagonal potential

Integrate (AI2) on the path \(t\mapsto th\), \(0\le t\le1\). Then

\[
\boxed{
Q_h\succeq Q_0+\operatorname{diag}\bigl(p_a(h)\bigr),
\quad
p_a(h)=\int_0^1
\frac{2h_am_a(th)}{1-m_a(th)^2}\,dt.
}
\tag{AI8}
\]

This formula retains the actual magnetization at every intermediate field.

Two elementary lower bounds are

\[
p_a(h)\ge\sinh^2 h_a,\qquad
p_a(h)\ge h_am_a(h).
\tag{AI9}
\]

For the first, keep only the field at \(a\). Spin-flip symmetry of the zero-field model makes its magnetization exactly \(\tanh(th_a)\). Increasing the other fields to their nonnegative values increases that magnetization by finite-graph FKG. Hence \(m_a(th)\ge\tanh(th_a)\). The function \(m/(1-m^2)\) increases on \([0,1)\), and

\[
\int_0^1
\frac{2h_a\tanh(th_a)}{1-\tanh^2(th_a)}\,dt
=\sinh^2h_a.
\]

For the second, (AI6) also gives matrix GHS in a signed test direction:

\[
\kappa_{3,h}(Z,Z,\sigma_a)\le0
\qquad(h\ge0)
\tag{AI10}
\]

for every linear spin function \(Z\). Taking \(Z=h\cdot\sigma\) shows that \(t\mapsto m_a(th)\) is concave, since its second derivative is \(\kappa_{3,th}(\sigma_a,h\cdot\sigma,h\cdot\sigma)\). It vanishes at \(t=0\), so \(m_a(th)\ge t m_a(h)\). Insert this in (AI8) and use \(1/(1-m_a^2)\ge1\) to obtain the second bound.

The two inequalities in (AI9) are separate lower bounds on the same potential. Their sum is not asserted to be a lower bound.

There is an exact one-site check. If \(h\) is supported only at \(a\), then

\[
C_h=G-\tanh^2(h_a)G_{\cdot a}G_{\cdot a}^{\mathsf T},
\qquad
Q_h=G^{-1}+\sinh^2(h_a)e_ae_a^{\mathsf T},
\tag{AI11}
\]

where \(G=C_0\). The first identity follows by tilting the zero-field measure by \(e^{h_a\sigma_a}\); even moments do not change and the means are \(\tanh(h_a)G_{\cdot a}\). The second is the rank-one inverse identity, using \(G_{aa}=1\). Thus the coefficient in (AI2) is exact in this case.

## 3. Positive source and a resolvent estimate

Let \(f\ge0\), \(f\ne0\), put

\[
Y=f\cdot\sigma,\qquad
v=\mathbb EY^2=f^{\mathsf T}Gf>0,\qquad
M_f(s)=\mathbb Ee^{sY},\qquad
D_f=\operatorname{diag}\bigl(f_a(Gf)_a\bigr).
\tag{AI12}
\]

For \(s\ge0\), the positive-field comparison gives \(C_{sf}\preceq G\). Since \((\log M_f)''(s)=f^{\mathsf T}C_{sf}f\le v\), while \(\log M_f(0)=(\log M_f)'(0)=0\),

\[
M_f(s)\le e^{vs^2/2}.
\tag{AI13}
\]

No Lee--Yang factorization is needed for this step.

Every zero-field spin-product expectation is nonnegative. On a finite graph this follows directly by expanding each edge factor as

\[
e^{J_{ij}\sigma_i\sigma_j}
=\cosh(J_{ij})(1+\tanh(J_{ij})\sigma_i\sigma_j).
\]

The numerator for a spin product is a sum of nonnegative graph weights with its prescribed parity boundary, and the denominator is a positive sum of even-boundary weights. Repeated spin indices are reduced by their parity.

Thus every coefficient in \(\mathbb E[\sigma_a\sinh(sY)]\) is nonnegative when \(f\ge0\). Keeping its linear coefficient gives

\[
\boxed{
m_a(sf)=\frac{\mathbb E[\sigma_a\sinh(sY)]}{M_f(s)}
\ge\frac{s(Gf)_a}{M_f(s)}
\ge s e^{-vs^2/2}(Gf)_a.
}
\tag{AI14}
\]

For the field \(zf\), change variables in (AI8) from \(t\) to \(s=tz\), and discard only the factor \(1/(1-m_a^2)\ge1\). Equations (AI13)--(AI14) imply

\[
p_a(zf)\ge\alpha_f(z)f_a(Gf)_a
\ge\alpha_v(z)f_a(Gf)_a,
\tag{AI15}
\]

\[
\alpha_f(z)=2\int_0^{|z|}\frac{s}{M_f(s)}\,ds,
\qquad
\alpha_v(z)=\frac{2}{v}\left(1-e^{-vz^2/2}\right).
\tag{AI16}
\]

For \(z<0\), spin flip identifies \(C_{zf}\) with \(C_{|z|f}\). It follows that

\[
\boxed{
C_{zf}\preceq (G^{-1}+\alpha_v(z)D_f)^{-1}.
}
\tag{AI17}
\]

The stronger coefficient \(\alpha_f(z)\) is also valid.

To extract an explicit scalar estimate, note that

\[
\operatorname{Tr}(D_f^{1/2}GD_f^{1/2})
=\sum_a f_a(Gf)_aG_{aa}=v.
\tag{AI18}
\]

The matrix in this trace is positive semidefinite, so its operator norm is at most \(v\). The exact resolvent identity gives

\[
G-(G^{-1}+\alpha D_f)^{-1}
=\alpha G D_f^{1/2}
(I+\alpha D_f^{1/2}GD_f^{1/2})^{-1}
D_f^{1/2}G.
\tag{AI19}
\]

Since the central inverse is at least \((1+\alpha v)^{-1}I\), (AI17)--(AI19) yield

\[
\boxed{
G-C_{zf}\succeq
\frac{\alpha_v(z)}{1+v\alpha_v(z)}\,G D_f G.
}
\tag{AI20}
\]

In particular, for every signed source \(Z=r\cdot\sigma\),

\[
\boxed{
\operatorname{Var}_0Z-\operatorname{Var}_{zf}Z
\ge
\frac{\alpha_v(z)}{1+v\alpha_v(z)}
\sum_a f_a(Gf)_a\operatorname{Cov}_0(Z,\sigma_a)^2.
}
\tag{AI21}
\]

The variance on the left uses its actual tilted mean. No reflection assumption is required for (AI21).

Expanding at \(z=0\), \(\alpha_v(z)=z^2+O(z^4)\). The left side is

\[
-\tfrac12 z^2\kappa_4(Z,Z,Y,Y)+O(z^4),
\]

because all zero-field odd cumulants vanish. Thus (AI21) recovers the previously proved quantitative fourth-cumulant projection bound. The finite-field statement retains that bound over the entire real field ray.

## 4. Passage to the actual critical Gaussian source

Use \(f_N,Y_N,r_{i,N},Z_{i,N},K_N\) from the companion two-pin residual note. The infinite-volume normalization is \(\mathbb EY_N^2=1\). All sources belong to \(\ell^1\) at each fixed \(N\).

Work first in reflected finite free boxes, truncate the source coefficients, and retain the fixed infinite-volume normalizing constant \(b_N\). The finite source variances tend to one. Their moments, tilted moments, and tilted means converge by local free-state convergence and deterministic \(\ell^1\) tail bounds. At fixed real \(z,N\), the exponentials have deterministic bounds, so this passage requires no uniform mixing estimate.

For the nonnegative sum on the right of (AI21), first keep finitely many sites, pass to the free-state limit, and then increase that finite set. Monotone convergence gives the full series. This argument passes the scalar covariance inequality without defining an inverse of the infinite-volume critical covariance operator.

Set

\[
Q_N(z)=\frac{\mathbb E[K_Ne^{zY_N}]}{\mathbb Ee^{zY_N}},
\qquad
S_N=\sum_{i,a}f_N(a)(Gf_N)_a
\operatorname{Cov}(Z_{i,N},\sigma_a)^2.
\tag{AI22}
\]

The even Gaussian source and odd gradient coefficients retain coordinate reflection under the real field \(zf_N\). Hence \(\mathbb E_{zf_N}Z_{i,N}=0\), and \(Q_N(z)=\sum_i\operatorname{Var}_{zf_N}Z_{i,N}\).

Apply (AI21) to the three gradients, with \(v=1\). The resulting explicit all-real-field estimate is

\[
\boxed{
Q_N(0)-Q_N(z)\ge\zeta(z)S_N,\qquad
\zeta(z)=
\frac{2(1-e^{-z^2/2})}{3-2e^{-z^2/2}}.
}
\tag{AI23}
\]

This holds for every \(N>0\) and every real \(z\). In particular \(\zeta(z)\ge c\min\{z^2,1\}\).

The companion native estimate proves \(S_N\asymp\chi_{\lfloor N\rfloor}/N^3\) at all sufficiently large real \(N\). Consequently

\[
\boxed{
Q_N(0)-Q_N(z)
\ge
c\min\{z^2,1\}\frac{\chi_{\lfloor N\rfloor}}{N^3}
\qquad(z\in\mathbb R).
}
\tag{AI24}
\]

Equivalently,

\[
-\operatorname{Cov}(K_N,e^{zY_N})
\ge c\,M_N(z)\min\{z^2,1\}
\frac{\chi_{\lfloor N\rfloor}}{N^3}.
\tag{AI25}
\]

Unlike the previous argument using strict curvature only in a scale-dependent neighborhood of zero, (AI23) gives an explicit factor valid on the entire real axis. No assertion is made for imaginary or general complex \(z\).

## 5. What this controls in the normalization problem

The term quantified in (AI21) and (AI23) is \(S_N\), the diagonal part of the two-mark Gram projection. The full fourth curvature is

\[
d_N=-\operatorname{Cov}(K_N,Y_N^2)\ge2S_N.
\tag{AI26}
\]

The estimate here does not replace \(S_N\) by a fixed multiple of \(d_N\), nor by a fixed multiple of \(B_N\). In fact the companion two-pin decomposition proves

\[
\int^\infty\frac{S_N}{B_N}\,\frac{dN}{N}<\infty,
\]

whereas \(d_N/B_N\) has a strictly positive long-time mean. The conditional covariance remainder in (AI7), and equivalently the two-pin residual in that companion note, is therefore essential at critical scales.

The inverse-covariance comparison supplies an exact finite-field response inequality and a uniform real-tilt lower bound. It does not decide the sign of \(k_N-\kappa\), make its centered logarithmic-scale integral converge, or prove full-sequence field convergence.

## 6. Source and verification record

* The complete own-unit proof work/fourth-cumulant-matrix-and-field-comparison.md was read. Its established theorem (AI3) follows from Ding--Song--Sun, arXiv:2107.09243v3, Corollary 1.3, through the arbitrary-signed-field Hessian and exact two-pin Schur complement: https://arxiv.org/pdf/2107.09243v3 . The current proof derives (AI2), (AI6), and the integrated inverse comparison explicitly from (AI3). It does not infer a matrix ordering from an entrywise ordering.
* The full Gaussian spectral, heat, and signed-energy proofs were read. Their native moment bounds, reflection symmetry, and fixed-scale infinite-volume passages are preserved.
* The complete Lee--Yang coordinate note was also read, but no factorization theorem is needed for the sub-Gaussian estimate (AI13); it follows here directly from the already established Loewner theorem.
* Finite-graph FKG is used only for the optional first bound in (AI9). Its use is to increase nonnegative site fields after the exactly evaluated one-site tilt. All zero-field spin-product signs in (AI14) are supplied by the explicit finite high-temperature expansion.
* The one-site formula (AI11) checks the rank-one coefficient and the distinction between covariance and raw second moment. The resolvent estimate retains the exact trace \(v\). No floating-point exploration is used as proof.

All requested continuum and fixed-power conclusions remain open.
