# Uniform weighted comparison of the surplus and four-label measures

Date: 2026-10-06. This is a separate supplement to the frozen batch-11 proofs. The model is the prescribed infinite-volume free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\) at \(\beta_c\). All statements hold at every actual real scale \(N\ge1\). No frozen artifact is modified.

## 1. Exact measures and the claimed bounds

Use the native Gaussian source \(f_N=b_Nw_N\), \(w_N(x)=e^{-|x|^2/(2N^2)}\), with \(\mathbb EY_N^2=1\), \(Y_N=f_N\cdot\sigma\), and \(B_N=-\kappa_4(Y_N)>0\). Put

\[
\ell_{N,x}=(Gf_N)_x,\qquad
\mu_N(x)=f_N(x)\ell_{N,x},\qquad
a_N(x)=\frac{-\kappa_4(\sigma_x,Y_N,Y_N,Y_N)}{\ell_{N,x}},
\]

\[
q_N(x)=|x|^2/N^2,\qquad
\mathsf W_N(x)=1+q_N(x),\qquad
\mathcal A_N(x)=\mu_N(x)a_N(x).
\tag{TV1}
\]

The denominators are positive. The retained fourth-cumulant PSD theorem, applied with two positive marked sources, gives \(\mathcal A_N\ge0\), and multilinearity gives \(\sum_x\mathcal A_N(x)=B_N\).

For real \(z\), let \(m_{N,x}(z)=\mathbb E_{zf_N}\sigma_x\). Define the unnormalized measure

\[
\nu_{N,z}(x)
=z^2f_N(x)\ell_{N,x}-zf_N(x)m_{N,x}(z)
=z^2\mu_N(x)(1-\rho_{N,x}(z)),
\tag{TV2}
\]

where \(\rho_{N,x}(z)=m_{N,x}(z)/(z\ell_{N,x})\) for \(z\ne0\), and \(\nu_{N,0}=0\).

This is the even Taylor ensemble's positive surplus-location measure: its mass is

\[
\mathscr D_N(z)=\nu_{N,z}(1)
=z^2-z\frac{M_N'(z)}{M_N(z)}
=zH_N'(z),
\qquad H_N(z)=z^2/2-\log M_N(z).
\tag{TV3}
\]

The ensemble note denotes the probability measure \(\nu_{N,z}/\mathscr D_N(z)\) by \(\nu^\star_{N,z}\). Its zero-tilt four-label endpoint probability is \(\mathcal A_N/B_N\).

For a signed measure on the lattice, use the weighted variation norm

\[
\|\lambda\|_{\mathsf W_N}
=\sum_x\mathsf W_N(x)|\lambda(x)|
=\sup_{|h|\le\mathsf W_N}|\lambda(h)|,
\tag{TV4}
\]

where the supremum is over real functions. There are constants independent of \(N,z\) such that

\[
\boxed{
\left\|\nu_{N,z}-\frac{z^4}{6}\mathcal A_N\right\|_{\mathsf W_N}
\le C|z|^6B_N^{3/2}
\qquad(N\ge1,\ z\in\mathbb R).
}
\tag{TV5}
\]

Consequently,

\[
\boxed{
\left\|\nu^\star_{N,z}-\frac{\mathcal A_N}{B_N}\right\|_{\mathsf W_N}
\le C' z^2\sqrt{B_N}
\qquad(0<z^2\sqrt{B_N}\le1).
}
\tag{TV6}
\]

The normalized statement excludes \(z=0\), where its denominator vanishes; it supplies the weighted-continuous extension there. The constants are uniform in \(N\), so this also controls fixed bounded real tilts along any sequence with \(B_N\to0\).

## 2. A common envelope and global weighted mass bounds

Write

\[
\mathfrak q(v)=\bigl[-\kappa_4(v\cdot\sigma)\bigr]^{1/4},
\qquad v\ge0.
\]

The frozen positive-source Hölder and exact lattice convolution proofs give a constant \(D\ge1\) such that
\(\mathfrak q(b_Nw_{\sqrt2N})\le D B_N^{1/4}\) for every \(N\ge1\).
Set

\[
u_N=2b_Nw_{\sqrt2N},\qquad D_w=2D,\qquad
\mathfrak q(u_N)\le D_wB_N^{1/4}.
\tag{TV7}
\]

This source dominates \(\mathsf W_N f_N\), because

\[
(1+s)e^{-s/4}\le4e^{-3/4}<2\qquad(s\ge0).
\]

In particular \(f_N\le u_N\) and \(|hf_N|\le u_N\) whenever \(|h|\le\mathsf W_N\). These products are in \(\ell^1\), even though \(h\) itself need not be bounded.

Let \(L_f(s)=G-C_{sf_N}\), where covariances retain their field-dependent means. Positive-field Loewner order gives \(0\preceq L_f(s)\preceq L_u(s)=G-C_{su_N}\) for \(s\ge0\). Separately, the scalar Ding--Song--Sun maximum-at-zero theorem gives nonnegative entries of \(L_f(s)\).

Differentiating the magnetization in its real source parameter yields the exact identity

\[
\nu_{N,z}(h)
=z\int_0^z (hf_N)^{\mathsf T}
(G-C_{sf_N})f_N\,ds.
\tag{TV8}
\]

For \(z\ge0\) and \(h\ge0\), the integrand is nonnegative. Thus \(\nu_{N,z}\) is a positive measure; spin flip makes it even in real \(z\).

For the weight \(h=\mathsf W_N\), the comparison of the bilinear expression proceeds in the following order:

\[
(\mathsf W_Nf_N)^{\mathsf T}L_f(s)f_N
\le u_N^{\mathsf T}L_f(s)u_N
\le u_N^{\mathsf T}L_u(s)u_N.
\tag{TV9}
\]

The first inequality uses the nonnegative entries of \(L_f\). Only after both vectors have become \(u_N\) is the Loewner inequality used. A Loewner comparison of bilinear forms with different vectors is not asserted.

The scalar Lee--Yang variance-loss calculation retained in the uniform real-tilt proof gives

\[
u_N^{\mathsf T}L_u(s)u_N
\le\frac{s^2}{2}\mathfrak q(u_N)^4.
\]

Indeed if \(M_U(t)=e^{g t^2/2}\prod_j(1+\lambda_jt^2)\), its variance loss is
\(2s^2\sum_j\lambda_j^2(3+\lambda_js^2)/(1+\lambda_js^2)^2
\le6s^2\sum_j\lambda_j^2=\tfrac12s^2\mathfrak q(u_N)^4\).
Integrating (TV8) gives the global bound

\[
0\le\nu_{N,z}(\mathsf W_N)
\le\frac{D_w^4}{6}z^4B_N
\qquad(z\in\mathbb R).
\tag{TV10}
\]

Positive-source fourth-cumulant Hölder also gives

\[
0\le\mathcal A_N(\mathsf W_N)
=-\kappa_4((\mathsf W_Nf_N)\cdot\sigma,Y_N,Y_N,Y_N)
\le\mathfrak q(\mathsf W_Nf_N)\mathfrak q(f_N)^3
\le D_wB_N.
\tag{TV11}
\]

These estimates show in particular that both measures have finite weighted mass.

The matrix comparisons and (TV8) may first be proved with finite sources in finite free boxes. At fixed \(N,z\), the corresponding spin sums and their exponentials have deterministic bounds; free-state local convergence and \(\ell^1\) truncation pass the scalar expressions. For the weighted identity, \(\mathsf W_Nf_N\in\ell^1\), or alternatively positivity and increasing finite site sets, justify the same passage. The translation-invariant relative envelope bound (TV7) is used after this fixed-\(N\) infinite-state passage. It is not asserted with the same relative \(B_N\) constant in arbitrary finite free boxes.

## 3. One signed-slot polarization and the local Taylor remainder

Fix \(|h|\le\mathsf W_N\) and let \(X_h=(hf_N)\cdot\sigma\). For even \(n=2m\ge4\), the scalar Lee--Yang power sum gives

\[
|\kappa_n(v\cdot\sigma)|
\le\frac{n!}{m}12^{-n/4}\mathfrak q(v)^n
\qquad(v\ge0).
\]

The exact \(n\)-linear polarization formula is

\[
\kappa_n(v_1,\ldots,v_n)
=\frac1{n!}\sum_{S\subseteq[n]}(-1)^{n-|S|}
\kappa_n\left(\sum_{j\in S}v_j\right),
\tag{TV12}
\]

with the sources interpreted as their spin sums. For nonnegative \(v_j\le u_N\), every subset sum has fourth-root defect at most \(n\mathfrak q(u_N)\). Counting the \(2^n\) subsets and using \(n^n\le e^n n!\) bounds the polarized cumulant by
\((n!/m)(2e\,12^{-1/4}D_w)^nB_N^{n/4}\).

Split \(hf_N\) into its positive and negative parts. This costs at most two such positive tuples; the other \(n-1\) slots all equal \(f_N\). Thus, with

\[
\Lambda=2eD_w,
\]

one obtains the bound uniform in \(m,N,h\),

\[
\boxed{
|\kappa_{2m}(X_h,Y_N,\ldots,Y_N)|
\le(2m)!\Lambda^{2m}B_N^{m/2}.
}
\tag{TV13}
\]

Here \(Y_N\) occurs \(2m-1\) times. The absorption is valid since
\((2/m)12^{-m/2}\le1\) for \(m\ge2\). Odd total cumulants vanish by spin flip. No sign of a higher cumulant with the signed \(h\)-slot is used.

Near the origin, cancellation of the linear magnetization term in (TV2) gives

\[
\nu_{N,z}(h)
=-\sum_{m\ge2}
\frac{\kappa_{2m}(X_h,Y_N,\ldots,Y_N)}
{(2m-1)!}\,z^{2m}.
\tag{TV14}
\]

The \(m=2\) term is \(z^4\mathcal A_N(h)/6\).

The scalar zeros of \(M_N\) have modulus at least \((12/B_N)^{1/4}\). The numerator \(\mathbb E[X_he^{zY_N}]\) is entire at fixed \(N,h\). Thus the exact expression for \(\nu_{N,z}(h)\) is analytic in that zero-free disk. Its cumulant Taylor formula follows from the local joint generating function near the origin; it needs no multivariate zero-free theorem. The bound (TV13) makes the series absolutely convergent in the smaller disk \(\Lambda^2|z|^2\sqrt{B_N}<1\), so the identity theorem extends (TV14) throughout that disk.

For \(Q=\Lambda^2|z|^2\sqrt{B_N}\le1/2\), (TV13)--(TV14) imply

\[
\begin{aligned}
\left|\nu_{N,z}(h)-\frac{z^4}{6}\mathcal A_N(h)\right|
&\le\Lambda^6|z|^6B_N^{3/2}
\sum_{m\ge3}(2m)Q^{m-3}\\
&\le16\Lambda^6|z|^6B_N^{3/2}.
\end{aligned}
\tag{TV15}
\]

The sum at \(Q=1/2\) is \(16\). For real \(z\), taking the supremum over all real \(|h|\le\mathsf W_N\) gives the local weighted variation bound. The same analytic estimate holds for each tested function in the displayed complex disk, but no unrestricted complex-measure assertion is needed.

## 4. Completion on the real axis

For real \(z\) with \(Q>1/2\), positivity and the global mass bounds give

\[
\begin{aligned}
\left\|\nu_{N,z}-\frac{z^4}{6}\mathcal A_N\right\|_{\mathsf W_N}
&\le\nu_{N,z}(\mathsf W_N)
+\frac{z^4}{6}\mathcal A_N(\mathsf W_N)\\
&\le\frac{D_w^4+D_w}{6}z^4B_N\\
&\le\frac{D_w^4+D_w}{3}\Lambda^2
|z|^6B_N^{3/2}\\
&\le16\Lambda^6|z|^6B_N^{3/2}.
\end{aligned}
\tag{TV16}
\]

The last inequality holds because \(D_w\ge1\) and \(\Lambda=2eD_w\). Combining (TV15)--(TV16) proves (TV5) on the full real axis, with \(C=16\Lambda^6\). The larger-field step uses real positive-field order and positivity of the measures, so it does not extend the result to arbitrary complex \(z\).

## 5. Normalization and the radial moment

Let \(\lambda_{j,N}\) be the inverse-square canonical zero parameters of \(Y_N\). Since \(B_N=12\sum_j\lambda_{j,N}^2\),

\[
\mathscr D_N(z)
=2z^4\sum_j\frac{\lambda_{j,N}^2}{1+\lambda_{j,N}z^2}
\ge
\frac{B_Nz^4}{6(1+z^2\sqrt{B_N/12})}.
\tag{TV17}
\]

For \(0<z^2\sqrt{B_N}\le1\), this is at least
\(c_0B_Nz^4\), where \(c_0=[6(1+1/\sqrt{12})]^{-1}>0\).

Put \(E_{N,z}=\nu_{N,z}-(z^4/6)\mathcal A_N\).
Since \(\mathcal A_N(1)=B_N\),

\[
\begin{aligned}
\left\|\frac{\nu_{N,z}}{\mathscr D_N(z)}
-\frac{\mathcal A_N}{B_N}\right\|_{\mathsf W_N}
&\le
\frac{\|E_{N,z}\|_{\mathsf W_N}}{\mathscr D_N(z)}
+\frac{|E_{N,z}(1)|}{\mathscr D_N(z)B_N}
\mathcal A_N(\mathsf W_N)\\
&\le
\frac{(1+D_w)\|E_{N,z}\|_{\mathsf W_N}}{\mathscr D_N(z)}.
\end{aligned}
\tag{TV18}
\]

Use (TV5) and (TV17) to prove (TV6), for example with
\(C'=16(1+D_w)\Lambda^6/c_0\).
In particular, testing against \(q_N\le\mathsf W_N\) gives

\[
\left|
\mathbb E_{\nu^\star_{N,z}}q_N
-\sum_xq_N(x)\frac{\mu_N(x)a_N(x)}{B_N}
\right|
\le C'z^2\sqrt{B_N}.
\tag{TV19}
\]

This is a uniform quantitative comparison with the four-label endpoint marginal. It supplies more than a fixed-\(N\) small-tilt limit, but does not center the remaining radial drift against \(k_N\), or make its scale integral converge.

### An exact same-scale drift consequence

Let \(t=\log N\) and \(k_N=\tfrac12\partial_t\log V_N\). The retained native Gaussian identities give
\(\partial_t f_N=(q_N-k_N)f_N\),
\(\mu_N(q_N-k_N)=0\), and \(0\le k_N\le3\).
All these source derivatives are in \(\ell^1\) on compact positive scale intervals, so the following differentiations are legitimate in the prescribed state at each fixed real \(z\).

Differentiating the moment generating function, and then using (TV2), gives

\[
\partial_t\log M_N(z)
=z\mathbb E_{zf_N}\bigl[((q_N-k_N)f_N)\cdot\sigma\bigr]
=-\nu_{N,z}(q_N-k_N).
\]

Multilinearity of the fourth cumulant gives independently

\[
\partial_tB_N=4\mathcal A_N(q_N-k_N).
\]

Thus there is the exact identity

\[
\boxed{
\partial_{\log N}\left[\log M_N(z)+\frac{z^4}{24}B_N\right]
=-\left(\nu_{N,z}-\frac{z^4}{6}\mathcal A_N\right)(q_N-k_N).
}
\]

Since \(|q_N-k_N|\le3\mathsf W_N\), (TV5) implies

\[
\boxed{
\left|
\partial_{\log N}\left[\log M_N(z)+\frac{z^4}{24}B_N\right]
\right|
\le3C|z|^6B_N^{3/2}
\qquad(N\ge1,\ z\in\mathbb R).
}
\tag{TV20}
\]

The amplitude \(z\) is held fixed in the scale derivative. This argument differentiates the actual sources; it introduces no lattice-alias error. The bound does not assert finiteness of \(\int^\infty B_N^{3/2}\,dN/N\), and therefore does not by itself close the required signed scale primitive.

## 6. Proof dependencies and scope

* The even Taylor surplus proof was read in full. Its exact identities (ES7), (ES14), and (ES19) identify the unnormalized \(\nu_{N,z}\), its genuine multi-source-current interpretation, and the four-label marginal \(\mathcal A_N/B_N\). The present estimate uses those identities with their prescribed free-state and source-multiplicity conventions. Its spin-measure proof needs no new current-event convergence theorem.
* The frozen uniform real-tilt proof, SHA256 3a2aee108e36b741b4ba1add9114e2c2e893dd099c32fc7ae46c06583b84c9ae, provides the already audited covariance orders, scalar variance-loss formula, positive polarization method, and scalar zero-free radius. The one-signed-slot factorial calculation and its sum are given explicitly above.
* The positive-source fourth-cumulant Hölder and exact discrete Gaussian convolution comparison come from the fully reviewed companion two-pin residual proof, SHA256 5f355f4955e602cdfcbe8b35321d2f2709e0eaead45c182e13920dc3e50cc626. The relative Gaussian envelope is used in the infinite translation-invariant state after fixed-scale source and volume limits.
* The primary covariance input remains Ding--Song--Sun, arXiv:2107.09243v3, Corollary 1.3, together with the separately proved own-unit matrix consequence. The scalar Lee--Yang canonical and cumulant inputs are the retained Newman-class results used in the own-unit Lee--Yang coordinate proof. No higher signed-slot positivity or multivariate reciprocal-transform claim is introduced.

The weighted total variation result is exact for the given model at every real scale and real tilt in its stated ranges. It does not prove fixed pure-power normalization, full-sequence scalar or field convergence, a positive Binder limit, or conformal covariance.
