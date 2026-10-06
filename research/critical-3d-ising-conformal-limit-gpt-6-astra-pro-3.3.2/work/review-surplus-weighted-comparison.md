# Independent review of the weighted surplus-measure comparison

Date: 2026-10-06. Reviewer: peer_audit, Ising 3.3.2. The entire initial supplement TV1–TV19 was read, its constants and limit orders were rederived, and the final TV20 addition was subsequently read and checked. The exact final digest below was recomputed from its bytes. This review is independent of the supplement's one-signed-slot polarization and full-real-axis argument. The reviewer authored the earlier even Taylor surplus identity used as a dependency and first derived the final TV20 corollary during this review; those contributions are identified explicitly rather than described as independent authorship by multiple researchers.

## 1. Frozen scope and result

The reviewed file is batch11-law-surplus-weighted-tv.md, with SHA-256

9660498e8795c0f636326a3d7a0daf0effb9a41b9b72abe5829c8b7684066a5b.

The complete-read initial version had SHA-256 c9a16b9566a0b27fa72e01cc1ceb1649203ab7ef95338954e8ab2e51c47f6e8e and is preserved byte-for-byte as batch11-law-surplus-weighted-tv-pre-drift.md. A direct comparison confirmed that the sole change was insertion of the exact radial-drift derivation and (TV20). No earlier estimate or scope condition changed.

The exact actual-model notation is
\[
f_N=b_Ne^{-|x|^2/(2N^2)},\quad Y_N=f_N\cdot\sigma,\quad
\mathbb EY_N^2=1,\quad B_N=-\kappa_4(Y_N)>0,
\]
\[
\ell_{N,x}=(Gf_N)_x,\quad
\mu_N(x)=f_N(x)\ell_{N,x},\quad
\mathcal A_N(x)=f_N(x)[-\kappa_4(\sigma_x,Y_N,Y_N,Y_N)],
\]
\[
q_N(x)=|x|^2/N^2,\quad \mathsf W_N=1+q_N,\quad
\nu_{N,z}(x)=z^2f_N(x)\ell_{N,x}-zf_N(x)m_{N,x}(z).
\tag{VT1}
\]
The measure \(\nu_{N,z}\) is unnormalized; its mass is
\(\mathscr D_N(z)=z^2-zM_N'(z)/M_N(z)>0\) for real \(z\ne0\).
The normalized measure is \(\nu^\star_{N,z}=\nu_{N,z}/\mathscr D_N(z)\).
Its four-label endpoint is \(\mathcal A_N/B_N=\mu_Na_N/B_N\).

The reviewed assertions are
\[
\left\|\nu_{N,z}-\frac{z^4}{6}\mathcal A_N\right\|_{\mathsf W_N}
\le C|z|^6B_N^{3/2}
\quad(N\ge1,\ z\in\mathbb R),
\tag{VT2}
\]
\[
\left\|\nu^\star_{N,z}-\frac{\mathcal A_N}{B_N}\right\|_{\mathsf W_N}
\le C'z^2\sqrt{B_N}
\quad(0<z^2\sqrt{B_N}\le1).
\tag{VT3}
\]
Here the weighted variation norm is the full sum
\(\sum_x\mathsf W_N(x)|\lambda(x)|\), with no factor one-half.
Its dual is the supremum over real functions \(|h|\le\mathsf W_N\).
All scales are real, and every field is the bounded summable-source tilt of the prescribed infinite-volume free critical state.

Both assertions pass the review. No mathematical correction to the frozen supplement is required.

## 2. The common Gaussian envelope and passage order

Let \(\mathfrak q(v)=[-\kappa_4(v\cdot\sigma)]^{1/4}\) on nonnegative sources.
The retained positive-source fourth-cumulant PSD theorem gives its monotonicity and convexity on the positive cone, its Minkowski inequality, and contraction under a probability mixture of integer translations. The exact discrete Gaussian convolution then gives
\[
\mathfrak q(b_Nw_{\sqrt2N})\le D B_N^{1/4}
\qquad(N\ge1)
\]
for one fixed \(D\ge1\).
This comparison is in the infinite translation-invariant critical state. It need not hold with the same relative \(B_N\) constant inside an arbitrary finite free box.

The supplement chooses
\[
u_N=2b_Nw_{\sqrt2N},\qquad D_w=2D.
\tag{VT4}
\]
For \(s=|x|^2/N^2\),
\[
\frac{\mathsf W_N(x)f_N(x)}{b_Nw_{\sqrt2N}(x)}
=(1+s)e^{-s/4}.
\]
Its derivative has the sign of \(3-s\), so its maximum is
\(4e^{-3/4}<2\). Therefore
\[
f_N\le\mathsf W_N f_N\le u_N,\qquad
|hf_N|\le u_N\quad(|h|\le\mathsf W_N),\qquad
\mathfrak q(u_N)\le D_wB_N^{1/4}.
\tag{VT5}
\]
Every source in (VT5) belongs to \(\ell^1\) at a fixed \(N\), including those with unbounded allowed \(h\).

The source and covariance passages are legitimate in the stated order. With fixed finite sources, a growing free box passes all spin moments and all tilted moments of the bounded source. Then \(\ell^1\) truncation passes the Gaussian, the weighted source, and every signed test \(hf_N\) by deterministic uniform approximation. The tilted exponentials have fixed deterministic bounds at each fixed \(N,z\). Matrix inequalities can be contracted with the finite source first and then passed in this manner. Only after that passage is the translation-invariant bound in (VT5) used. There is no uniform-in-\(N\) assertion about finite-volume mixing or finite-box relative fourth defects.

The countable Gaussian convolution used to prove the envelope is also justified: normalized finite mixtures of lattice translations converge in \(\ell^1\), and the fourth cumulant is continuous in each summable source. The envelope therefore does not invoke a continuous-center probability mixture or an alternate state.

## 3. Global weighted mass: the matrix order is used correctly

Write \(L_f(s)=G-C_{sf_N}\) and \(L_u(s)=G-C_{su_N}\) for \(s\ge0\). Two distinct retained results give
\[
0\preceq L_f(s)\preceq L_u(s),
\qquad (L_f(s))_{xy}\ge0.
\]
The first is positive-field Loewner order; the second is the entrywise maximum-at-zero covariance theorem. The second statement is not a consequence of the first.

For \(X_h=(hf_N)\cdot\sigma\), differentiation of the actual bounded tilt gives
\[
\frac{d}{ds}\mathbb E_{sf_N}X_h
=(hf_N)^{\mathsf T}C_{sf_N}f_N.
\]
The zero-field mean is zero. Integrating and subtracting the linear covariance term therefore gives exactly
\[
\nu_{N,z}(h)
=z\int_0^z(hf_N)^{\mathsf T}L_f(s)f_N\,ds.
\tag{VT6}
\]
In particular \(\nu_{N,z}\ge0\) for \(z\ge0\); spin flip gives its even extension to negative real \(z\).

For \(h=\mathsf W_N\), the necessary estimate is
\[
(\mathsf W_Nf_N)^{\mathsf T}L_f(s)f_N
\le u_N^{\mathsf T}L_f(s)u_N
\le u_N^{\mathsf T}L_u(s)u_N.
\tag{VT7}
\]
The first inequality holds because every matrix entry and both coefficient vectors are nonnegative, and both vectors are bounded above by \(u_N\). The second is now a quadratic-form comparison with the same vector on both sides, so Loewner order applies. The proof never compares two different-vector bilinear forms by Loewner order.

The scalar positive-source canonical product
\[
M_U(t)=e^{g_Ut^2/2}\prod_j(1+\lambda_jt^2)
\]
has \(\mathfrak q(u_N)^4=12\sum_j\lambda_j^2\). Directly differentiating twice gives
\[
u_N^{\mathsf T}L_u(s)u_N
=2s^2\sum_j\lambda_j^2
\frac{3+\lambda_js^2}{(1+\lambda_js^2)^2}
\le\frac{s^2}{2}\mathfrak q(u_N)^4.
\tag{VT8}
\]
The coefficient is \(1/2\): the rational factor is at most \(3\), and
\(6\sum_j\lambda_j^2=\mathfrak q(u_N)^4/2\).
The Gaussian canonical factor cancels. The sums and the real derivatives converge on compact intervals from the retained canonical summability.

Inserting (VT8) in (VT6) and using (VT5) gives
\[
0\le\nu_{N,z}(\mathsf W_N)
\le\frac{D_w^4}{6}z^4B_N
\quad(z\in\mathbb R).
\tag{VT9}
\]
The factor \(1/6\) is \(z\int_0^z s^2/2\,ds=z^4/6\).

The four-label endpoint is also positive. In
\(-\kappa_4((\mathsf W_Nf_N)\cdot\sigma,Y_N,Y_N,Y_N)\), use the two free slots \(Y_N,Y_N\) and the two nonnegative marked sources \(\mathsf W_Nf_N,f_N\) in the PSD theorem. Positive-source fourth-cumulant Hölder then gives
\[
0\le\mathcal A_N(\mathsf W_N)
\le\mathfrak q(\mathsf W_Nf_N)\mathfrak q(f_N)^3
\le D_wB_N.
\tag{VT10}
\]
Its total mass is exactly \(B_N\), by multilinearity. Equations (VT9)–(VT10) also establish finiteness of every weighted variation norm used in the proof.

## 4. Independent factorial calculation with one signed slot

For a positive source \(v\), the scalar Lee–Yang product gives, for \(n=2m\ge4\),
\[
|\kappa_n(v\cdot\sigma)|
=\frac{n!}{m}\sum_j\lambda_j^m
\le\frac{n!}{m}\,12^{-n/4}\mathfrak q(v)^n.
\tag{VT11}
\]
This uses
\(\sum_j\lambda_j^m\le(\sum_j\lambda_j^2)^{m/2}\), which holds for \(m\ge2\).

For \(n\) nonnegative sources \(v_j\le u_N\), the exact polarization formula divides an alternating sum of \(2^n\) diagonal cumulants by \(n!\).
Each subset sum is at most \(nu_N\) pointwise and has fourth-root defect at most \(n\mathfrak q(u_N)\).
Thus (VT11) bounds the polarized cumulant by
\[
\frac{2^n n^n}{m}\,12^{-n/4}
D_w^nB_N^{n/4}.
\]
Using \(n^n\le e^nn!\) produces
\[
\frac{n!}{m}(2e\,12^{-1/4}D_w)^nB_N^{n/4}.
\]
The \(n!\) in the polarization denominator has therefore been accounted for correctly.

Now split the single signed source \(hf_N\) into its positive and negative parts. Both are at most \(u_N\); the other \(n-1\) slots are \(f_N\). There are two terms. With \(\Lambda=2eD_w\),
\[
\boxed{
|\kappa_{2m}(X_h,Y_N,\ldots,Y_N)|
\le(2m)!\Lambda^{2m}B_N^{m/2}.
}
\tag{VT12}
\]
Indeed \((2/m)12^{-m/2}\le1\) for \(m\ge2\). The estimate is uniform in the permitted \(h\), \(m\), and \(N\). No sign of the signed-slot cumulant is asserted. Odd total orders vanish by zero-field spin flip.

## 5. The analytic identity and the sum equal to sixteen

Near zero, a joint generating function for \(X_h,Y_N\) is nonzero by continuity. Its first derivative in the \(X_h\) direction gives the usual cumulant Taylor series of \(\mathbb E_{zf_N}X_h\). In (VT6), its term linear in \(z\) cancels the explicit zero-field covariance. Hence
\[
\nu_{N,z}(h)
=-\sum_{m\ge2}
\frac{\kappa_{2m}(X_h,Y_N,\ldots,Y_N)}{(2m-1)!}z^{2m}.
\tag{VT13}
\]
For \(m=2\), this is \(z^4\mathcal A_N(h)/6\), with a positive sign. No reflection symmetry of the spatial test \(h\) is needed; global spin flip supplies the parity used in this expansion.

The quotient defining the exact left side is analytic wherever \(M_N(z)\ne0\). Since
\(B_N=12\sum_j\lambda_{j,N}^2\), its nearest possible scalar zero is at distance at least
\((12/B_N)^{1/4}\).
The numerator \(\mathbb E[X_he^{zY_N}]\) is entire at each fixed \(N,h\), by summability of its sources.
The bound (VT12) makes (VT13) absolutely convergent on
\(\Lambda^2|z|^2\sqrt{B_N}<1\).
This disk lies inside the scalar zero-free disk, because \(\Lambda=2eD_w>1\).
The analytic identity theorem therefore extends the locally derived series throughout that disk.

Set \(Q=\Lambda^2|z|^2\sqrt{B_N}\le1/2\).
The quotient of factorials in the remainder is
\((2m)!/(2m-1)!=2m\). Thus
\[
\left|\nu_{N,z}(h)-\frac{z^4}{6}\mathcal A_N(h)\right|
\le\Lambda^6|z|^6B_N^{3/2}
\sum_{m\ge3}(2m)Q^{m-3}.
\]
At \(Q=1/2\), putting \(j=m-3\) gives
\[
\sum_{j\ge0}(6+2j)2^{-j}=6\cdot2+2\cdot2=16.
\tag{VT14}
\]
The bound by \(16\) is correct.

For real \(z\), take the supremum over all real \(|h|\le\mathsf W_N\). Every such test has a valid \(\ell^1\) spin source by (VT5), and the estimates are uniform in \(h\). Weighted variation duality is therefore applicable, including the test \(\mathsf W_N\operatorname{sgn}(\nu-z^4\mathcal A/6)\). This proves the local version of (VT2).
The local complex estimate is an analytic bound on each tested expression in the specified disk. It is not used as an unrestricted complex-field covariance comparison.

## 6. Completion for every real tilt

On the complementary real range \(Q>1/2\), both measures are positive. Equations (VT9)–(VT10) give
\[
\left\|\nu_{N,z}-\frac{z^4}{6}\mathcal A_N\right\|_{\mathsf W_N}
\le\frac{D_w^4+D_w}{6}z^4B_N.
\]
The inequality \(Q>1/2\) implies
\[
z^4B_N\le2\Lambda^2|z|^6B_N^{3/2}.
\]
Consequently
\[
\left\|\nu_{N,z}-\frac{z^4}{6}\mathcal A_N\right\|_{\mathsf W_N}
\le\frac{D_w^4+D_w}{3}\Lambda^2|z|^6B_N^{3/2}
\le16\Lambda^6|z|^6B_N^{3/2}.
\tag{VT15}
\]
The final numerical comparison holds since \(D_w\ge1\) and \(\Lambda=2eD_w\).
Thus \(C=16\Lambda^6\) suffices globally, and \(z=0\) is its exact zero value.
The complementary-range proof depends on real-field positivity and is stated only on the real axis, as required.

## 7. Normalization and weighted radial convergence

The mass formula is
\[
\mathscr D_N(z)
=2z^4\sum_j\frac{\lambda_{j,N}^2}{1+\lambda_{j,N}z^2}.
\]
Every \(\lambda_{j,N}\le\sqrt{B_N/12}\), so
\[
\mathscr D_N(z)
\ge\frac{B_Nz^4}{6(1+z^2\sqrt{B_N/12})}.
\tag{VT16}
\]
When \(0<z^2\sqrt{B_N}\le1\), the denominator is at most
\(6(1+1/\sqrt{12})\). Therefore
\(\mathscr D_N(z)\ge c_0B_Nz^4\), with
\[
c_0=[6(1+1/\sqrt{12})]^{-1}.
\]
This lower bound uses the fourth defect's bound on the largest inverse-square zero parameter, and remains uniform when \(z\) is large but \(B_N\) is correspondingly small.

Put \(E=\nu_{N,z}-(z^4/6)\mathcal A_N\). Since
\(\mathscr D_N(z)=(z^4/6)B_N+E(1)\), direct algebra gives
\[
\frac{\nu_{N,z}}{\mathscr D_N(z)}-\frac{\mathcal A_N}{B_N}
=\frac{E}{\mathscr D_N(z)}
-\frac{E(1)\mathcal A_N}{\mathscr D_N(z)B_N}.
\]
Taking weighted variation and using \(\mathsf W_N\ge1\) and (VT10) yields
\[
\left\|\frac{\nu_{N,z}}{\mathscr D_N(z)}-\frac{\mathcal A_N}{B_N}\right\|_{\mathsf W_N}
\le\frac{(1+D_w)\|E\|_{\mathsf W_N}}{\mathscr D_N(z)}
\le\frac{16(1+D_w)\Lambda^6}{c_0}z^2\sqrt{B_N}.
\tag{VT17}
\]
Thus the supplement's \(C'\), condition, and normalization factors are correct.

Testing against \(q_N\le\mathsf W_N\) gives
\[
|\mathfrak q_N(z)-\mathfrak q_N(0)|
\le C'z^2\sqrt{B_N},
\tag{VT18}
\]
where \(\mathfrak q_N(z)=\nu^\star_{N,z}(q_N)\) and
\(\mathfrak q_N(0)=\mathcal A_N(q_N)/B_N\).
This passes the radial second moment of the actual surplus location, not merely weak convergence of its lattice probability.
At every fixed \(N\), the estimate supplies the normalized zero-tilt extension. Its uniformity also applies to bounded fixed real tilts along a sequence with \(B_N\to0\), without any interchange with an infinite scale integral.

## 8. The reviewer-contributed radial-flow consequence (TV20)

During the independent review of (TV1)–(TV19), this reviewer derived the following consequence from the already frozen exact radial identities. The root independently checked it, and the supplement's author incorporated its full calculation as (TV20). The inserted text was then compared against the prior frozen version and read in full. This is the provenance of the corollary.
With \(t=\log N\) and \(k_N=\frac12\partial_t\log V_N\),
\[
\partial_t\log M_N(z)=-\nu_{N,z}(q_N-k_N),
\qquad
\partial_tB_N=4\mathcal A_N(q_N-k_N).
\]
Therefore
\[
\boxed{
\partial_t\left[\log M_N(z)+\frac{z^4}{24}B_N\right]
=-\left(\nu_{N,z}-\frac{z^4}{6}\mathcal A_N\right)(q_N-k_N).
}
\tag{VT19}
\]
The native Gaussian variance calculation gives \(0\le k_N\le3\):
the first inequality follows from its positive source derivative, and the second from the decreasing positive all-index spectral expression for \(V_N/N^6\).
Hence \(|q_N-k_N|\le3(1+q_N)\).
The global real estimate (VT2) gives
\[
\boxed{
\left|\partial_t\left[\log M_N(z)+\frac{z^4}{24}B_N\right]\right|
\le3C|z|^6B_N^{3/2}
\qquad(N\ge1,\ z\in\mathbb R).
}
\tag{VT20}
\]
There is no heat alias error in this identity; both radial formulas are exact at the native lattice center.

This statement locates the higher-order drift remaining after the four-label response is removed. The available bounds do not establish integrability of \(B_N^{3/2}\) over logarithmic scale, nor convergence of the centered four-label drift. The estimate therefore does not close the original full-sequence problem.

## 9. Read record and final decision

The frozen uniform real-tilt cumulant note was read completely at SHA-256
3a2aee108e36b741b4ba1add9114e2c2e893dd099c32fc7ae46c06583b84c9ae.
Its positive-envelope covariance comparison, scalar product differentiation, factorial polarization budget, and scalar zero-free radius were independently recomputed in the forms needed above.

The full two-pin residual note, including its positive-source Hölder inequality and exact discrete Gaussian convolution, had been read completely at SHA-256
5f355f4955e602cdfcbe8b35321d2f2709e0eaead45c182e13920dc3e50cc626.
The fourth-cumulant matrix proof's Sections 1–3 and Section 7 were read for its finite arbitrary-field Hessian argument, absolute-field covariance comparison, and positive-cone Minkowski passage. That retained file's digest is
616be76c80f1fcdb409dd86d67d75ff69b19a467e8d2bd397c8f0fa03b26e93a.
The Lee–Yang coordinate note's complete Sections 1–2 were read at digest
e16abc29915a8f078595955b71f672e14a802ed0c96a767e24777226f3b2dc9c.
The use here is the retained scalar same-source canonical representation and its proved closure, not a fresh audit of every primary article.

The even Taylor surplus proof is frozen at SHA-256
cefcb17213ebd8083e97e9e5b95faa2f900c25fbb083cbbd4021d4314481c1b9.
It supplies the exact current meaning of \(\nu_{N,z}\), its root normalization, and its four-label endpoint. Its separate independent audit by amplitude_flow retained the corrected \(2z^2v_f\) term in its source-order second-moment bound. This weighted-TV proof uses no additional current-event passage.

All displayed constants, signs, weighted-test domains, source limits, local analytic radius, and real-axis completion steps pass at the reviewed digest. The result is an unconditional finite-scale comparison for the prescribed critical state. The centered macroscopic radial integral, fixed pure-power amplitude, non-Gaussian full-field limit, OS axioms, and conformal covariance remain open.
