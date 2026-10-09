# The complete conditional Gaussian remainder of the actual Ward insertion

Unit **Ising 3.3.10**, batch 08. Author: /root/conditional_ward.
Read-only checkpoint: 6f6cab3242b246bdbd5736f7a11e0d06b87800ae.
Date: 2026-10-09. Status: CG1–CG27 and all unnumbered arguments passed
the complete [nonauthor review](review-conditional-gaussian-ward.md) by
root / Lacia. The author read the review in full; no mathematical
correction was required.
The full three-dimensional Ising scaling-limit problem remains open.

## 0. Result and the remaining physical response

In the same exact original-Ising auxiliary coupling, the complete
geometric Ward candidate has a conditional Gaussian decomposition
\[
 \mathcal J=\mathcal J_0(\sigma)+\ell_J(\sigma)^{\mathsf T}\xi
                              +\mathcal R_{\ge2}.
 \tag{CG1}
\]
Here conditioning is on the entire original spin configuration,
\(\xi\sim N(0,B)\) is independent of that configuration, and
\(\mathcal R_{\ge2}\) comprises **all** Gaussian chaoses of degree at
least two in this conditioning. Explicit finite-spin formulas for
\(\mathcal J_0\) and \(\ell_J\) are given below. For every bounded
original-spin record \(H\), \(|H|\le1\), fixed smooth compact vector
field \(v\), fixed real Schwartz source \(f\), fixed
\(\lambda>6\beta_c\), and deterministic real \(|Z_a|\le Z_0\),
\[
\boxed{\begin{split}
 &\left|e^{q_a(f)/2}E[H\mathcal R_{\ge2}e^{iY_a(f)}]\right|
                                      \le C |b_a|^2a^{-4},\\
 &e^{q_a(f)/2}E[H\mathcal J e^{iY_a(f)}]\\
 &\qquad=\mu\!\left[H\left\{
       \mathcal J_0+i b_a\mathcal J_1(f)\right\}e^{i\Phi_a(f)}\right]
                                      +O(|b_a|^2a^{-4}),\\
 &\mathcal J_1(f)=\ell_J^{\mathsf T}f_a .
\end{split}}
\tag{CG2}
\]
For \(b_a=c a^{3-\Delta}\), \(1/2<\Delta<1\), the error is
\(O(a^{2-2\Delta})\to0\), at every real mesh, without the unproved
physical moment premise (M). Constants are uniform on bounded smooth
source families and bounded \(Z_a\).

The first Gaussian chaos is retained. Its smooth-source contraction
can carry the leading transport response. Neither
\(\mu[H\mathcal J_0e^{i\Phi}]\) nor the full right-hand side of CG2 has
been proved small. The projections are analysis operators on the joint
spin–Gaussian coupling, not proposed physical stress counterterms.

The proof removes the complete conditional nonlinear Gaussian remainder,
where the preceding [GS26](geometric-score-fluctuation.md) paid one
specific mixed-site projection in an enlarged independent-noise
conditioning. Those are different decompositions; no identification
between their individual projections is asserted.

## 1. The actual matrices and the conditional first chaos

Retain exactly [CW1–CW16 and CW24–CW28](trace-conformal-response.md):
\[
\begin{gathered}
 B=\lambda I+\beta N,\quad C=B^{-1},\quad
 \alpha=\lambda+6\beta,\quad \beta=\beta_c,\\
 m=B\sigma,\quad \phi=m+\xi,\quad
 \xi\sim N(0,B)\text{ independent of }\sigma,\quad
 \psi=C\phi=\sigma+C\xi,\\
 Y_a(f)=b_a f_a^{\mathsf T}\psi=\Phi_a(f)+W_a(f),\qquad
 q_a(f)=E_\xi W_a(f)^2=b_a^2 f_a^{\mathsf T}Cf_a .
\end{gathered}
\tag{CG3}
\]
The spin marginal \(\mu\) is precisely the prescribed critical free NN
state. The exact lift and its origin are those already checked in CW,
AC and GS. Here \(f_a(x)=f(ax)\), and \(|m_x|\le\alpha\) for every spin
configuration. The convergent Neumann series for \(C\) gives
\(\|C\|_{\ell^1\to\ell^1},\|C\|_{\ell^\infty\to\ell^\infty}
\le(\lambda-6\beta)^{-1}\).
Thus the fixed-mesh Schwartz sums and all finite Gaussian moments used
below are legitimate. Truncating their deterministic sources also
proves the displayed infinite-volume Gaussian identities by passage
from finite-dimensional Gaussian distributions.

For the fixed compact vector field \(v\), use the corrected finite NN
matrix, without a row-sum-zero assumption:
\[
\begin{split}
 u_{a,i}(z)&=v_i(z)-a^2\partial_i^2v_i(z)/24,\\
 M_{x,x+e_i}&=u_{a,i}(a(x+e_i/2))/(2a),\quad M^{\mathsf T}=-M,\\
 \omega_x&=\tfrac23(M\mathbf1)_x,\quad
 D=\operatorname{diag}\omega,\quad
 \kappa=\tfrac32-\Delta,\quad K=M-\kappa D,\\
 L&=L_{\rm tf}=[M,B]-H_\omega,\qquad
 S_{\rm tf}=\tfrac12\sigma^{\mathsf T}L\sigma=T_a^0(E^a[v]),\\
 \mathcal Q_{\rm tf}&=\tfrac12\{\psi^{\mathsf T}L\psi-
                                      \operatorname{Tr}(CL)\},\\
 \mathcal A_K&=(\psi-\tanh\phi)^{\mathsf T}K\phi-\operatorname{Tr}K,
 \qquad \mathcal J=Z_a\mathcal Q_{\rm tf}-\mathcal A_K .
\end{split}
\tag{CG4}
\]
\(H_\omega\) is the actual squared-distance-two-difference trace matrix
CW14, including its diagonal spin-square terms. In this construction
\(\operatorname{Tr}K=0\); retaining the trace in the algebra prevents a
false constant for general finite matrices.

Define the real Gaussian smoothing
\[
 T(m)=E_{Z\sim N(0,\lambda)}\tanh(m+Z),\qquad
 d_x=(KB)_{xx},\quad n_x=(Km)_x.
 \tag{CG5}
\]
All derivatives \(T^{(r)}\) are the Gaussian averages of the corresponding
bounded derivatives of tanh. In particular this definition has no
complex-evaluation convention. Gaussian integration by parts yields
\[
\boxed{\quad
 A_0(\sigma):=E_\xi[\mathcal A_K\mid\sigma]
   =\sum_x\{(\sigma_x-T(m_x))n_x-d_xT'(m_x)\}.
\quad}
\tag{CG6}
\]
Indeed
\[
 E_\xi[\psi_x(K\phi)_x]=\sigma_xn_x+K_{xx},\qquad
 E_\xi[\tanh\phi_x(K\phi)_x]=T(m_x)n_x+d_xT'(m_x).
\]
The sum of \(K_{xx}\) cancels \(-\operatorname{Tr}K\) exactly.
This is not the unconditional posterior replacement
\(E[\sigma_x\mid\phi]=\tanh\phi_x\): that replacement is invalid with a
general spin record attached. CG6 instead conditions on the original
spin and integrates only the independent Gaussian.

The conditional first Gaussian projection is
\[
\begin{split}
 \mathcal A_{[1]}&=\ell_A^{\mathsf T}\xi,\\
 \ell_A&=C K m+K^{\mathsf T}(\sigma-T(m))
                   -T'(m)\odot Km-d\odot T''(m),\\
 A_1(f):=\ell_A^{\mathsf T}f_a
   &=\sum_x\big\{((Cf_a)_x-f_a(x)T'(m_x))n_x\\
   &\hspace{32mm}+(\sigma_x-T(m_x))(Kf_a)_x
                               -d_x f_a(x)T''(m_x)\big\}.
\end{split}
\tag{CG7}
\]
Here \(\odot\) is pointwise multiplication. The only possibly infinite
tail in \(\ell_A\) is \(CKm\), which is in \(\ell^2\).
To verify the projection, differentiate the conditional Gaussian mean
under a real mean displacement \(m\mapsto m+\varepsilon h\).
The corresponding mean of \(\psi\) is
\(\sigma+\varepsilon Ch\). Differentiation of CG6 with this simultaneous
change gives \(\ell_A^{\mathsf T}h\).
Equivalently Gaussian integration by parts, against any
\(\xi(u)\), gives
\[
 E_\xi[\mathcal A_K\,\xi(u)\mid\sigma]
       =\ell_A^{\mathsf T}Bu
       =E_\xi[(\ell_A^{\mathsf T}\xi)\xi(u)].
 \tag{CG8}
\]
This checks the covariance metric of the first chaos; replacing
\(\ell_A\) by \(B\ell_A\) would be incorrect.

The quadratic term is even simpler:
\[
\begin{split}
 Q_0&=S_{\rm tf},\qquad
 \mathcal Q_{[1]}=\sigma^{\mathsf T}LC\xi,\qquad
 Q_1(f)=\sigma^{\mathsf T}LCf_a,\\
 \mathcal J_0&=Z_aS_{\rm tf}-A_0,\qquad
 \ell_J=Z_aCL\sigma-\ell_A,\qquad
 \mathcal J_1(f)=Z_aQ_1(f)-A_1(f).
\end{split}
\tag{CG9}
\]
The remainder defined by CG1 is orthogonal, conditionally on \(\sigma\),
to constants and every linear Gaussian variable. Thus it really is the
sum of all degree-at-least-two conditional Gaussian chaoses. All
quantities are square integrable at each fixed mesh, so these closed
orthogonal projections are well-defined.

The spin coefficients in \(A_0\) read at most a fixed finite collar of
each active site: \(m\) has radius one and \(Km\) has radius two.
The \(\lambda\)-dependent local scalar functions in CG6 are not asserted
to have a known continuum scaling dimension. \(A_0\) and
\(\mathcal J_0\) are even under global spin reversal; \(A_1(f)\) and
\(\mathcal J_1(f)\) are odd, as the response formulas require.

## 2. A one-site exact deconvolution, with no global variance loss

For real \(s,m\) and a bounded smooth \(h\), set
\[
 {\cal T}_s[h](m)=
 e^{s^2/(2\lambda)}
 E_{Z\sim N(0,\lambda)}[h(m+Z)e^{isZ/\lambda}].
 \tag{CG10}
\]
Gaussian integration by parts gives, on every bounded real \(s\)-interval,
\[
 \partial_s{\cal T}_s[h]=i{\cal T}_s[h'],\qquad
 |{\cal T}_s[h]|\le e^{s^2/(2\lambda)}\|h\|_\infty .
 \tag{CG11}
\]
For example differentiating the prefactor gives \(s{\cal T}_s/\lambda\);
the derivative of the phase and Gaussian integration by parts give its
negative plus \(i{\cal T}_s[h']\). Dominated convergence and the Gaussian
moments justify this differentiation. Hence
\[
\begin{split}
 |{\cal T}_s[h]-{\cal T}_0[h]|&
 \le |s|e^{s^2/(2\lambda)}\|h'\|_\infty,\\
 |{\cal T}_s[h]-{\cal T}_0[h]-is{\cal T}_0[h']|&
 \le \tfrac12s^2e^{s^2/(2\lambda)}\|h''\|_\infty .
\end{split}
\tag{CG12}
\]
No tanh is evaluated at a complex argument or moved through its poles.
This real Gaussian transform is the entire calculation needed.

Write \(W=W_a(f)\), \(s_x=b_a f_a(x)\), and \(k_x=(Kf_a)_x\).
Then the **exact**, conditional identity is
\[
\boxed{\quad
 e^{q_a(f)/2}E_\xi[\tanh\phi_x(K\phi)_x e^{iW}\mid\sigma]
 = (n_x+i b_a k_x){\cal T}_{s_x}[\tanh](m_x)
                +d_x{\cal T}_{s_x}[\operatorname{sech}^2](m_x).
\quad}
\tag{CG13}
\]
For a direct proof, let \(Z=\xi_x\) and
\(L_x=(K\xi)_x\). Their Gaussian covariances with the source are
\[
 E[ZW]=s_x,\quad E[ZL_x]=d_x,\quad E[L_xW]=b_a k_x.
\]
Decompose
\(W=s_xZ/\lambda+W_0\) and
\(L_x=d_xZ/\lambda+L_0\).
The pair \((W_0,L_0)\) is independent of \(Z\),
\[
 EW_0^2=q_a(f)-s_x^2/\lambda,\qquad
 E[L_0W_0]=b_a k_x-d_xs_x/\lambda .
 \tag{CG14}
\]
Integrating this pair leaves the prefactor \(e^{s_x^2/(2\lambda)}\)
and the one-dimensional average
\[
 E_Z\!\left[\tanh(m_x+Z)e^{is_xZ/\lambda}
  \{n_x+d_xZ/\lambda+i(b_a k_x-d_xs_x/\lambda)\}\right].
 \tag{CG15}
\]
The \(d_xZ/\lambda\) term integrates by parts into
\(d_x\operatorname{sech}^2(m_x+Z)\) plus
\(i d_xs_x\tanh(m_x+Z)/\lambda\). Its latter contribution cancels the
last term in CG15, proving CG13. Degenerate \(W_0\) causes no issue:
its covariance with \(L_0\) is then zero.

The full variance \(q_a(f)\), which sums over the whole source, has
canceled before any estimate. Only the one-site variance
\(s_x^2/\lambda\) appears in CG12. This is the reason the bound below
does not lose an additional source volume.

## 3. Complete remainder estimate

Taylor-expand the two real Gaussian transforms in CG13 to first order.
With \(T_x^{(r)}=T^{(r)}(m_x)\), the first two terms are exactly
\[
 n_xT_x+d_xT_x'
 +i b_a\{n_x f_a(x)T_x'+k_xT_x+d_x f_a(x)T_x''\}.
 \tag{CG16}
\]
For \(|b_a|\le1\), their remainder has absolute value at most
\[
 C_{\lambda,f}b_a^2
 \big[(|n_x|+|d_x|)|f_a(x)|^2+|k_xf_a(x)|\big].
 \tag{CG17}
\]
The cross term uses the first inequality in CG12; using its second
inequality there would add an unnecessary cubic term. The estimate is
uniform over all original spin configurations.

The other pieces are exact quadratic Gaussian identities:
\[
\begin{split}
 e^{q/2}E_\xi[(\psi^{\mathsf T}K\phi-\operatorname{Tr}K)e^{iW}\mid\sigma]
  ={}&\sigma^{\mathsf T}Km\\
  &+i b_a\{(Cf_a)^{\mathsf T}Km+\sigma^{\mathsf T}Kf_a\}
             -b_a^2(Cf_a)^{\mathsf T}Kf_a,\\
 e^{q/2}E_\xi[\mathcal Q_{\rm tf}e^{iW}\mid\sigma]
  ={}&S_{\rm tf}+i b_a\sigma^{\mathsf T}LCf_a
                    -\tfrac12b_a^2 f_a^{\mathsf T}CLC f_a .
\end{split}
\tag{CG18}
\]
The second line is precisely the conditional form behind CW16. The
first retains the cross covariance \(\operatorname{Tr}K\) until it is
canceled. Both identities remain true after multiplication by an
arbitrary bounded spin record.

Here are all mesh estimates used. A fixed compact collar contains
\(O_v(a^{-3})\) active sites. The NN entries of \(M\) are \(O_v(a^{-1})\);
\(\omega\), \(D\), and the finite-range entries of \(L\) are \(O_v(1)\).
Moreover
\[
\begin{gathered}
 |n_x|\le C_v a^{-1},\qquad
 d_x=(KB)_{xx}=(\tfrac32\beta-\kappa\lambda)\omega_x,\qquad
 |d_x|\le C_v,\\
 \|Kf_a\|_\infty\le C_{v,f},\qquad
 \|Cf_a\|_\infty\le C_{\lambda,\beta}\|f\|_\infty .
\end{gathered}
\tag{CG19}
\]
The \(Kf_a\) bound uses the paired shifts of CW8, and the \(d_x\)
identity uses \(M_{xx}=0\) and
\((MB)_{xx}=\beta(M\mathbf1)_x\). It is not a generic bound for
arbitrary order-\(a^{-1}\) matrices.
Consequently
\[
\begin{split}
 \sum_x[(|n_x|+|d_x|)f_a(x)^2+|k_xf_a(x)|]&\le C_{v,f}a^{-4},\\
 |(Cf_a)^{\mathsf T}Kf_a|&\le C_{v,f}a^{-3},\\
 |f_a^{\mathsf T}CLC f_a|&\le C_{v,f}a^{-3}.
\end{split}
\tag{CG20}
\]
The last line also has the stronger \(O(a^{-1})\) bound from the
already paid slow-source identity CW15, but no such strengthening is
needed here. Combining CG16–CG20 proves CG2 for the whole \(\mathcal J\).

To identify the result with the stated orthogonal remainder, conditional
Gaussian differentiation gives exactly
\[
\begin{split}
 e^{q/2}E_\xi[\mathcal J_0e^{iW}\mid\sigma]&=\mathcal J_0,\\
 e^{q/2}E_\xi[(\ell_J^{\mathsf T}\xi)e^{iW}\mid\sigma]
                                         &=i b_a\ell_J^{\mathsf T}f_a.
\end{split}
\tag{CG21}
\]
Subtracting these equalities from the conditional version of CG2 proves
the first line of CG2 uniformly in \(\sigma\), before averaging.

In particular no spin mixing, scaling-limit existence, moment bound,
reflection positivity, conditional law after a deformation, or
unconditional replacement of tanh by a spin was used to prove CG2.
For \(H\equiv1\) it can be combined with CW28 to obtain the precise
physical reduction
\[
\begin{split}
 &\mu[\{\mathcal J_0+i b_a\mathcal J_1(f)\}e^{i\Phi_a(f)}]\\
 &\quad=\mu[\{Z_aT_a^0(\mathcal C(v))
                       +i\Phi_a(L_v^\Delta f)\}e^{i\Phi_a(f)}]\\
 &\qquad\quad+O\!\left(\sqrt a+|b_a|a^{-1/2}
                          +b_a^2a^{-3}+b_a^2a^{-4}\right).
\end{split}
\tag{CG22}
\]
CW28 cannot be supplemented with an arbitrary spin record, so CG22 is
asserted only without that record. The more general CG2 itself does
allow the record.

## 4. All fixed Gaussian-normal-product tests

This section explicitly retains (M): all fixed physical Schwartz
mixed moments are uniformly bounded by appropriate continuous
seminorms. Define the same Gaussian normal product as in CW29:
\[
 {\cal H}_a(f_1,\ldots,f_n)
 =\left.\partial_{t_1}\cdots\partial_{t_n}
 \exp\left\{\sum_jt_jY_a(f_j)
       -\tfrac12 b_a^2\sum_{j,k}t_jt_k(f_j)_a^{\mathsf T}C(f_k)_a
        \right\}\right|_{t=0}.
 \tag{CG23}
\]
Let \(\mathcal J_r(f_1,\ldots,f_r)\) be the \(r\)-th real directional
derivative, in directions \((f_j)_a\), of the conditional Gaussian
mean of \(\mathcal J\) under mean displacement of \(\phi\).
It includes the accompanying displacement of the mean of \(\psi\).
For \(r=0,1\) these are CG9. Real completion of the square proves
the exact identity
\[
\begin{split}
 &E[H\mathcal R_{\ge2}{\cal H}_a(f_1,\ldots,f_n)]\\
 &\quad=\sum_{\substack{I\subset\{1,\ldots,n\}\\ |I|\ge2}}
 b_a^{|I|}
 \mu\!\left[H\mathcal J_{|I|}((f_j)_{j\in I})
                              \prod_{j\notin I}\Phi_a(f_j)\right].
\end{split}
\tag{CG24}
\]
For clarity, under real source \(\sum_jt_jW_a(f_j)\) the Gaussian
mean shifts by \(b_a\sum_jt_j(f_j)_a\). Multiplying by the Gaussian
normalizing factor in CG23 cancels its variance exactly. The remaining
mean is multiplied by
\(\exp\{\sum_jt_j\Phi_a(f_j)\}\). The mean of the degree-zero and
degree-one Gaussian projections consists only of its constant and
linear terms. Differentiating this product yields CG24, with one term
for each subset of labeled external legs. This argument only uses
real shifts; all finite-mesh exponential moments exist.

One can bound every coefficient directly. For example, the \(r\)-th
derivative of \(E_\xi[\sum_x\tanh\phi_x(K\phi)_x]\) is
\[
\begin{split}
 V_r(\mathbf f)=\sum_x\bigg\{&
 n_xT^{(r)}(m_x)\prod_{j=1}^r(f_j)_a(x)\\
 &+\sum_{j=1}^r(K(f_j)_a)_xT^{(r-1)}(m_x)
                         \prod_{k\ne j}(f_k)_a(x)\\
 &+d_xT^{(r+1)}(m_x)\prod_{j=1}^r(f_j)_a(x)\bigg\}.
\end{split}
\tag{CG25}
\]
The quadratic part has derivatives only up to degree two. CG19 and
bounded tanh derivatives therefore give, for every fixed \(r\ge2\),
\[
 \sup_\sigma|\mathcal J_r(\mathbf f)|\le C_{r,v,\mathbf f,Z_0}a^{-4}.
 \tag{CG26}
\]
Under (M), the expectations of the remaining absolute physical
products in CG24 are bounded by Hölder. Thus for fixed \(n\), \(|b_a|\le1\),
\[
 \boxed{\quad
 |E[H\mathcal R_{\ge2}{\cal H}_a(\mathbf f)]|
                           \le C_{n,v,\mathbf f,Z_0,M}b_a^2a^{-4}.
 \quad}
 \tag{CG27}
\]
For \(n=0,1\) the expression vanishes exactly without (M). For \(n\ge2\)
the displayed bound uses (M); it is not obtained by differentiating a
characteristic error bound without derivative control.

## 5. Scope, failure record and provenance

1. **Global deconvolution loses the estimate.** Bounding a Taylor
   remainder by the total \(q_a(f)\) times the ordinary size of
   \(\mathcal J\) would mix a whole source volume into every local
   score term. CG13 cancels that variance before bounding anything.
2. **The first Gaussian chaos cannot be discarded.** Its exact
   contraction is \(i b_a\mathcal J_1(f)\). CG7 gives no reason for its
   physical expectation to vanish. Dropping it would also remove
   genuine geometric source transport.
3. **The original-spin zero mode is not solved.** CG6 produces a
   definite finite-spin observable, rather than a theorem about its
   long-distance cancellation. A common finite nonzero \(Z_T\) for
   the complete response is still missing.
4. **Conditioning matters.** Arbitrary bounded spin records are
   legitimate in CG2 because the estimate is uniform after fixing
   the spin. The posterior substitution tanh \(\phi\mapsto\sigma\)
   in CW25 has a different scope and is not used with such a record.
5. **Large ordinary noise remains compatible with CG2.** The old
   GS lower bound is not contradicted. Conditional zero/first Gaussian
   projections are not physical field improvements, and weak
   invisibility of their complement says nothing about convergence in
   ordinary norm. The scalar trace sector, SCT signed shell and the
   full scaling law are not proved here.
6. **No auxiliary-parameter limit is taken.** \(\lambda>6\beta\) is
   fixed throughout. Constants need not be uniform as \(\lambda\)
   varies with the mesh.

The root repository guide, full owned ENTRY, full input/problem and
input/README, and current open-estimate §13 were read completely.
CW1–CW33 and GS1–GS26 were read completely at their local actual text.
AC §§0–4 (through AC22 and the complete conditional-action
disintegration) were read; no use is made of the unread later
finite-flow estimates. Their attribution to the earlier exact lift is
retained; no other-unit result was newly adopted.

The new projection coefficients, local source regression and all
remainder estimates are derived above. No numerical checker is needed
for this Gaussian calculation. Independent review should reconstruct
the covariance metric in CG7–CG8, the cancellation in CG15, the
\(d_x\) coefficient and mesh power in CG19, and the all-labeled-leg
formula CG24. A general bounded-cylinder response can use the
complementary Gaussian interpolation method in
[gaussian-cylinder-response.md](gaussian-cylinder-response.md);
this manuscript's characteristic estimate instead keeps its exact
deconvolution and explicit physical first jet.
