# Complete surrounding-shell phase transfer for the actual traceless tensor

日期：2026-10-09 UTC。Ising 3.3.10，第八批。作者：/root/shell_phase。  
固定阅读基线：6f6cab3242b246bdbd5736f7a11e0d06b87800ae。
状态：SH1–SH24 及全部未编号段落已由不同作者 root / Lacia
[全文独立复核通过](review-conformal-shell-phase.md)，无数学修订。
作者已全文读回独审；本稿冻结。

本稿把 [DO26](diagonal-os-response.md) 的一张坐标面分离条件，扩展到
**包围全部紧支探针的完整 SCT 连接壳**。方法是对实际应力系数作六个
平滑坐标帽的准确分解，各帽分别在自己的原态坐标 OS 空间估计，
最后相加标量误差。没有把不同反射空间认成同一 Hilbert 空间。

新增的实际估计同时包括条件均值相位 \(\Psi_a\to\Xi_a\)，以及更直接的
原场相位 \(\Phi_a\to\Xi_a\)。后一式允许分离壳绕开一般重叠响应中的
Bernoulli prefactor；它不能用于删除一般 full Ward 恒等式里的因子。
对标准 SCT 截断半径 \(R\)，相位误差为
\(O(|p|\,|b_a|a^{-2}R^{3/2})\)。每个固定 \(R\) 下，该误差在目标
\(b_a=ca^{3-\Delta}\)、\(1/2<\Delta<1\) 中消失。
实际有符号壳响应本身仍待证明消失。

## 1. Original law, tensor, and the inputs being used

The law is exactly the prescribed critical free NN Ising state
\(\mu=\mu_{\beta_c}^{\mathrm f}\), with \(\beta=\beta_c\). Write \(O,E\)
for the original odd and even sublattices, \(\nu=\mu|_O\), and
\(\Pi=\mathbb E_\mu[\cdot\mid O]\). For real test functions,
\[
\begin{split}
\Phi_a(f)&=b_a\sum_x\sigma_x f(ax),\\
\Psi_a(f)&=b_a\sum_{x\in O}\sigma_xf(ax)
          +b_a\sum_{x\in E}m_xf(ax),\\
\Xi_a(f)&=2b_a\sum_{x\in O}\sigma_xf(ax),\qquad
m_x=\tanh\!\left(\beta\sum_{y\sim x}\sigma_y\right).
\end{split}
\tag{SH1}
\]
The factor two in \(\Xi\) is the original sublattice-density correction.
The normalization \(b_a\), its pure-power exponent and the existence of a
nonzero scaling limit are not being selected or proved here.

The same actual tensor as CW1 is used throughout:
\[
\begin{split}
Q^0_{ii}(x)&=\frac{\beta}{2}
       (1-\sigma_{x-e_i}\sigma_{x+e_i}),\\
Q^0_{ij}(x+s_{ij})&=\frac{\beta}{2}
       (\sigma_{x+e_i}\sigma_{x+e_j}
                    -\sigma_x\sigma_{x+e_i+e_j}),\qquad
s_{ij}=\frac{e_i+e_j}{2},\quad i<j.
\end{split}
\tag{SH2}
\]
Set \(s_{ii}=0\). For arrays on these actual component grids,
\[
T_a^0(F)=\sum_{x,i}F_{ii}(ax)Q^0_{ii}(x)
       +2\sum_{x,i<j}F_{ij}(a(x+s_{ij}))Q^0_{ij}(x+s_{ij}).
\tag{SH3}
\]
There is no extra \(a^3\). A component's complete spin support lies
within physical distance \(a\) of its center. Diagonal tracefree always
means \(\sum_iF_{ii}(ax)=0\) at each individual vertex.

Two previously proved original-state estimates are the substantive
inputs. They retain their existing source and review chains:

1. [DO24–DO25](diagonal-os-response.md), with its
   [full independent review](review-diagonal-os-response.md): for any
   finite pointwise-traceless complex tensor profile with its complete
   endpoints strictly on one side of a coordinate site/bond plane,
   \[
   \|T_a^0(F)\|_\theta^2
      \le C\,\mathscr D(F),\qquad
   \mathscr D(F)=\sum_iD(F_{ii})+2\sum_{i<j}D(F_{ij}),
   \tag{SH4}
   \]
   where \(D(h)=\sum_{x,k}|h(x+e_k)-h(x)|^2\) on the appropriate
   translated component grid. All arrays are zero-extended on that
   grid. The constant is independent of the plane position, support
   size and profile. This is an OS bound in the original \(\mu\).
2. [RT12–RT13](retained-transport-response.md), whose proof was read here:
   for every fixed \(1\le q<\infty\),
   \[
   \|\Psi_a(f)-\Xi_a(f)\|_q+
   \|\Phi_a(f)-\Xi_a(f)\|_q
          \le C_{q,f}|b_a|a^{-3/2}.
   \tag{SH5}
   \]
   Constants are controlled by finitely many source seminorms.
   The rough odd mask is already paid in RT12; it is not being treated
   as a smooth sampled function. No moment premise (M) is used in SH5.

For the polynomial statements only, assume **(M)** on the same mesh
set: the original normalized spin field has the all-fixed-order
uniform moment bounds supplied by the single-bump premise, as stated
in [WF4](ward-flow-response.md). In particular
\(\|\Phi_a(f)\|_q\le C_{q,f,M}\) for every fixed \(q\). Conditional
Jensen gives the same for \(\Psi\), and SH5 gives it for \(\Xi\) when
\(|b_a|a^{-3/2}\) is bounded. That last boundedness holds at the target
powers. No statement here proves (M).

## 2. The exact corrected SCT shell and its uniform coefficient bounds

Use \(p\in\mathbb R^3\) for the SCT parameter, to distinguish it from
\(b_a\). Fix a real \(\chi\in C^\infty([0,\infty))\), equal to one on
\([0,1]\) and zero on \([2,\infty)\). Put
\[
K_p(z)=2(p\cdot z)z-|z|^2p,\qquad
v_R(z)=\chi(|z|/R)K_p(z),\qquad
F_R=\mathcal C(v_R).
\tag{SH6}
\]
The conformal strain is
\(\mathcal C(v)_{ij}=(\partial_i v_j+\partial_jv_i)/2
-\delta_{ij}\operatorname{div}v/3\).
Since \(\mathcal C(K_p)=0\),
\[
(F_R)_{ij}(z)=\frac{\chi'(r/R)}R
 \left\{\frac{n_iK_{p,j}(z)+n_jK_{p,i}(z)}2
               -\frac{\delta_{ij}}3\,n\cdot K_p(z)\right\},
\quad r=|z|,\quad n=z/r.
\tag{SH7}
\]
It is a smooth tracefree shell supported in \(R\le r\le2R\), with
\(\|\partial^\alpha F_R\|_\infty\le C_\alpha|p|R^{1-|\alpha|}\).

Also use **exactly** the corrected CW2–CW5 stencil:
\[
\begin{split}
u_{a,i}(z)&=v_{R,i}(z)-\frac{a^2}{24}\partial_i^2v_{R,i}(z),\\
D_{a,i}u(z)&=\frac{u(z+ae_i/2)-u(z-ae_i/2)}a,\\
e^a_{ii}(z)&=D_{a,i}u_{a,i}(z),\\
e^a_{ij}(z)&=\tfrac12(D_{a,i}u_{a,j}(z)+D_{a,j}u_{a,i}(z)),\quad i<j,\\
\omega_a(z)&=\tfrac13\sum_i e^a_{ii}(z),\qquad
F_R^a(z)=e^a(z)-\delta\omega_a(z).
\end{split}
\tag{SH8}
\]
These smooth extensions reproduce the actual staggered arrays at their
own centers; in particular they do not relocate a plaquette coefficient
to a vertex. For the associated skew matrix
\(M_{x,x+e_i}=u_{a,i}(a(x+e_i/2))/(2a)\), its commutator tangent remains
\[
\tfrac12\sigma^{\mathsf T}[M,B]\sigma=T_a^0(e^a),\qquad
\omega_a=\tfrac23 M1.
\tag{SH9}
\]
Here \(B=\lambda I+\beta N\), with the original NN adjacency \(N\);
\(\lambda I\) cancels from the commutator. The scalar subtraction in
\(F_R^a\) is the actual CW subtraction. It has not been replaced by
the continuum divergence before its error is estimated.

For \(0<a\le R/100\),
\[
\begin{split}
\operatorname{supp}F_R^a
   &\subset\{R-a/2\le |z|\le2R+a/2\},\\
\|\partial^\alpha F_R^a\|_\infty
   &\le C_\alpha|p|R^{1-|\alpha|},\\
\|\partial^\alpha(F_R^a-F_R)\|_\infty
   &\le C_\alpha|p|a^2R^{-1-|\alpha|}.
\end{split}
\tag{SH10}
\]
**Proof.** The uniformly scaled field \(v_R\) obeys
\(\|\partial^\gamma v_R\|_\infty\le C_\gamma|p|R^{2-|\gamma|}\).
Writing each centered difference as an average of a first derivative
gives the middle estimate, including every fixed further derivative.
If every half-step point lies in \(|z|<R\), then \(v_R=K_p\) there,
\(\partial_i^2K_{p,i}=2p_i\), and the correction in SH8 is the constant
vector \(-a^2p/12\). Hence \(e^a=2(p\cdot z)\delta\) and
\(F_R^a=0\) exactly. Outside \(|z|>2R+a/2\) every half-step input is zero.
This proves the support statement using the full stencil. Centered
Taylor expansion and the displayed derivative bounds give the last
estimate; for a diagonal entry the \(a^2\partial_i^3v_i/24\) term is
cancelled by the explicit correction. In particular,
\[
\|\omega_a-\tfrac13\operatorname{div}v_R\|_\infty
       \le C|p|a^4R^{-3}.
\tag{SH11}
\]
The last difference is also supported in the same enlarged shell.
All constants in SH10–SH11 are independent of \(a,R,p\).

For later comparison, the existing ordinary tracefree variance bound
[D9–D11](diagonal-shear-variance.md), applied to the actual sampled arrays,
gives
\[
\|T_a^0(F_R^a)-T_a^0(F_R)\|_{L^2(\mu)}
       \le C|p|\sqrt{aR}.
\tag{SH12}
\]
Indeed there are \(O((R/a)^3)\) coefficient sites and each difference
has size \(O(|p|a^2/R)\). Their squared sum is \(O(|p|^2aR)\), and both
diagonal traces are zero at the same vertices. If the full strain
comparison is needed, SH11 and bounded local scalar trace give
\[
\left|T_a^0\!\left(\delta[
\omega_a-\tfrac13\operatorname{div}v_R]\right)\right|
       \le C|p|a,\qquad
\|T_a^0(e^a)-T_a^0(e(v_R))\|_2
       \le C|p|(\sqrt{aR}+a).
\tag{SH13}
\]
The scalar term is paid deterministically. No OS estimate for an
arbitrary scalar-trace source has been inferred.

## 3. Six caps, pointwise trace, and strict full-endpoint separation

Choose \(\rho\in C^\infty(\mathbb R;[0,\infty))\) such that
\(\rho(t)=0\) for \(t\le1/3\) and \(\rho(t)>0\) for \(t>1/3\).
For \(n\in S^2\) and \(\alpha=(i,\varepsilon)\), \(i=1,2,3\),
\(\varepsilon=\pm1\), define
\[
w_\alpha(n)=
\frac{\rho(\varepsilon n_i)}
     {\sum_{j=1}^3[\rho(n_j)+\rho(-n_j)]}.
\tag{SH14}
\]
The denominator is uniformly positive because
\(\max_i|n_i|\ge1/\sqrt3\). These are six smooth nonnegative functions
summing to one, and their supports satisfy
\(\varepsilon n_i\ge1/3\). Extend \(w_\alpha(z)=w_\alpha(z/|z|)\)
for \(z\ne0\). On an annulus of radius \(R\), its \(m\)-th derivatives
are \(O(R^{-m})\).

Let \(\mathcal F\) be either \(F_R\) or \(F_R^a\), and define the cap
array by multiplying each component at its **own** center:
\[
\mathcal F^\alpha_{ii}(ax)=w_\alpha(ax)\mathcal F_{ii}(ax),\qquad
\mathcal F^\alpha_{ij}(a(x+s_{ij}))
 =w_\alpha(a(x+s_{ij}))\mathcal F_{ij}(a(x+s_{ij})).
\tag{SH15}
\]
The product is extended by zero near the origin, where \(\mathcal F=0\).
The same \(w_\alpha(ax)\) multiplies all three diagonal entries at each
vertex, so each cap is pointwise tracefree. Moreover
\[
T_a^0(\mathcal F)=\sum_\alpha T_a^0(\mathcal F^\alpha)
\quad\hbox{exactly},\qquad
\mathscr D(\mathcal F^\alpha)\le C|p|^2a^{-1}R^3.
\tag{SH16}
\]
For the second claim the smooth zero extension has derivative
\(O(|p|)\), since \(w_\alpha\nabla\mathcal F\) and
\(\mathcal F\nabla w_\alpha\) have that bound. A unit lattice difference
therefore costs \(C|p|a\). Only \(O((R/a)^3)\) differences can be nonzero,
including the one-step enlargement of the support. Their squares
sum to the right side. Hard angular indicators, which would create
boundary jumps, are not being used.

Fix all scalar probes and a record \(H_a\) inside the physical ball
\(B_{r_0}\). Set
\[
R_0=12(r_0+1),\qquad
R\ge R_0,\qquad
0<a\le a_0:=\min(1,R_0/100).
\tag{SH17}
\]
For cap \(\alpha=(i,\varepsilon)\), choose an integer site plane
\(\varepsilon z_i=a n_\alpha\) with
\(|a n_\alpha-R/4|\le a/2\). Every complete spin endpoint of the cap
stress then has
\[
\varepsilon z_i\ge (R-a/2)/3-a=R/3-7a/6.
\]
Its distance beyond the chosen plane is at least
\(R/12-5a/3\ge R/15\). Every spin used by \(\Phi,\Xi,H_a\) lies in
\(B_{r_0}\); the odd neighbors used by \(\Psi\) lie in \(B_{r_0+a}\).
They are on the other side, at distance at least
\(R/4-a/2-(r_0+a)\ge R/6-a/2>R/15\).
Thus every one of the six pairings is a legitimate original-state OS
pairing with strict full supports. Site reflections preserve the
checkerboard parity, although the proof below does not require a
separate RP theorem for \(\nu\).

This partitions the tensor coefficients, **not** the deformation
vector field before differentiation. Replacing SH15 by
\(\mathcal C(w_\alpha v_R)\) would introduce additional angular
derivative terms and is not the decomposition used here.

## 4. An actual surrounding-shell OS inequality

Let \(A_a\) be any square-integrable original-spin observable supported
inside \(B_{r_0+a}\). With SH17 and either choice of \(\mathcal F\),
\[
\boxed{\quad
|\mu[T_a^0(\mathcal F)A_a]|
       \le C|p|a^{-1/2}R^{3/2}\|A_a\|_{L^2(\mu)} .
\quad}
\tag{SH18}
\]
**Proof.** For each cap use its own site reflection from Section 3.
Reflecting the stress into the probe half-space, the original OS
Cauchy–Schwarz inequality and SH4 give
\[
|\mu[T_a^0(\mathcal F^\alpha)A_a]|
 \le C\,\mathscr D(\mathcal F^\alpha)^{1/2}\|A_a\|_{\theta_\alpha}.
\]
The OS norm of \(A_a\) is at most its ordinary \(L^2\) norm, by ordinary
Cauchy–Schwarz and reflection invariance of \(\mu\).
The actual reflected tensor has the correct component signs and
permutations; the vertex trace and lattice Dirichlet sum are preserved.
SH16 pays its norm. Sum these six scalar inequalities and use the
exact first identity in SH16. No cross term between different
\(\theta_\alpha\) is introduced or estimated.

The raw bound SH18 with a bounded external phase is still
\(O(|p|a^{-1/2}R^{3/2})\); it does not tend to zero at fixed \(R\).
The useful extra power below comes from the **difference** of actual
source fields in SH5.

## 5. Both retained and original phases can be transferred

Let \(f\in C_c^\infty(B_{r_0};\mathbb R)\) and let \(|H_a|\le1\) depend
only on original odd spins in \(B_{r_0}\). Write
\(S_{a,R}=T_a^0(\mathcal F)\) and \(\widehat S_{a,R}=\Pi S_{a,R}\).
Then, without (M),
\[
\boxed{
\left|\nu[\widehat S_{a,R}H_a
               (e^{i\Psi_a(f)}-e^{i\Xi_a(f)})]\right|
\le C_f|p|\,|b_a|a^{-2}R^{3/2}.
}
\tag{SH19}
\]
Indeed the left side equals the original-law pairing of \(S_{a,R}\)
with \(A_a=H_a(e^{i\Psi_a(f)}-e^{i\Xi_a(f)})\).
This equality uses ordinary conditional expectation. Its support has
already been checked, and
\(\|A_a\|_2\le\|\Psi_a(f)-\Xi_a(f)\|_2\).
Apply SH18 and SH5. No contraction of \(\Pi\) in an OS norm is assumed.

There is also the direct, factor-free separated comparison
\[
\boxed{
\left|\mu[S_{a,R}H_a e^{i\Phi_a(f)}]
             -\nu[\widehat S_{a,R}H_a e^{i\Xi_a(f)}]\right|
\le C_f|p|\,|b_a|a^{-2}R^{3/2}.
}
\tag{SH20}
\]
The second expectation equals \(\mu[S_{a,R}H_ae^{i\Xi_a(f)}]\)
exactly. Use SH18 with the central original-spin observable
\(H_a(e^{i\Phi_a(f)}-e^{i\Xi_a(f)})\), and then the second difference
in SH5. This proof does not require \(\Phi_a\) to be odd-measurable.
For the unprojected version of SH20, \(H_a\) may be any bounded
original-spin record in the central ball; odd measurability is needed
only to identify the last term with the displayed \(\nu\) expectation.

The same argument handles a finite joint characteristic source
\(f=\sum_jt_jf_j\), uniformly for \(t\) in a compact set. More generally,
it handles a uniformly Lipschitz function of finitely many such field
coordinates, because its \(L^2\) difference is bounded by the sum of
the SH5 differences. This additional generality does not provide an
estimate for an arbitrary unbounded raw-stress multiplier.

Under (M), for each fixed \(n\) and \(f_1,\ldots,f_n\) in the same ball,
\[
\begin{split}
&\left|\nu[\widehat S_{a,R}H_a
   (\prod_j\Psi_a(f_j)-\prod_j\Xi_a(f_j))]\right|\\
&\quad+
\left|\mu[S_{a,R}H_a\prod_j\Phi_a(f_j)]
            -\nu[\widehat S_{a,R}H_a\prod_j\Xi_a(f_j)]\right|
\le C_{\mathbf f,n,M}|p|\,|b_a|a^{-2}R^{3/2}.
\end{split}
\tag{SH21}
\]
For completeness, telescope either product difference. Hölder with
exponent \(2n\), SH5 for its one difference factor, and the uniform
\(2n\)-norms of all remaining factors give
\(\|\prod X_j-\prod\Xi_j\|_2\le
C_{\mathbf f,n,M}|b_a|a^{-3/2}\), with \(X=\Phi\) or \(X=\Psi\).
SH18 completes the proof. This explains exactly where (M) enters;
it is not hidden in the characteristic statement.

## 6. The unchanged signed shell obligation and the order of limits

Define, for either characteristic or fixed polynomial probes,
\[
\begin{split}
\mathcal S^\Phi_{a,R}
 &=\mu[T_a^0(F_R)H_a\,\mathcal P(\Phi_a)],\\
\mathcal S^\Xi_{a,R}
 &=\nu[(\Pi T_a^0(F_R^a))H_a\,\mathcal P(\Xi_a)] .
\end{split}
\]
Here \(\mathcal P=e^{i(\cdot)(f)}\), or a fixed product as in SH21;
the product case retains (M). Combining SH12 with SH20 or SH21 yields
\[
\boxed{\quad
|\mathcal S^\Phi_{a,R}-\mathcal S^\Xi_{a,R}|
 \le C_{\mathcal P,H,M}|p|
          \left(|b_a|a^{-2}R^{3/2}+\sqrt{aR}\right).
\quad}
\tag{SH22}
\]
For the characteristic case the constant has no dependence on (M).
The same comparison holds with a fixed bounded \(Z\) multiplying the
stress; it does not establish the existence or nonzero value of a
common Ward normalization \(Z_T\).

At the target powers, every fixed \(R\ge R_0\) has
\[
\lim_{a\downarrow0}
|\mathcal S^\Phi_{a,R}-\mathcal S^\Xi_{a,R}|=0.
\tag{SH23}
\]
Consequently the natural signed condition
\[
\lim_{R\to\infty}\limsup_{a\downarrow0}|\mathcal S^\Phi_{a,R}|=0
\]
is equivalent to the same condition on \(\mathcal S^\Xi\), whenever
the corresponding probe hypotheses above hold. The comparison error
has inner limit zero for **every** fixed \(R\); no uniform-in-\(R\)
vanishing of the unknown physical shell has been inserted.
In particular the shell part of WF18a can now be stated using the
linear original odd field and the exactly projected actual corrected
stress. The full fixed-\(R\) Ward hypothesis in WF18a remains separate.

The explicit constants also give a limited simultaneous-mesh window.
For \(R=R(a)\to\infty\), the comparison in SH22 still vanishes if
\[
|b_a|a^{-2}R(a)^{3/2}\to0,\qquad aR(a)\to0.
\]
For \(b_a=ca^{3-\Delta}\), one sufficient choice is
\[
R(a)=a^{-\kappa},\qquad
0<\kappa<\frac{2(1-\Delta)}3 .
\tag{SH24}
\]
The second condition follows automatically in this window because its
upper endpoint is below \(1/3\). This is a joint window for the **proved
comparison error only**. It supplies no uniform-\(R\) full Ward estimate,
no signed-shell smallness, and no licensed exchange of the two limits
in an unproved physical response.

All constants above are uniform for a compact smooth source family in
one central ball. Hence along a fixed safe finite SCT source tube, the
same comparisons can be integrated in time with that fixed ball and
fixed \(R\). The source tube's existence and weighted transport remain
the previously proved FT/WF construction, with their original
finite-admissible domain restrictions.

The first-batch dipole kernel
\[
k^{R,p}_{ij}(z)=2R^{-1}\eta(|z|/R)|z|^2(p\cdot n)
                         (n_in_j-\delta_{ij}/3)
\]
has the same smooth tracefree annular size and derivative bounds as
\(F_R\). Thus SH14–SH21 apply to its **actual staggered sampling** as
well. This covers CW33's three signed dipole tests without moving any
off-diagonal entry to a common vertex. The finite-lattice dipole
kernel and \(\mathcal C(v_R)\) are not identified: the earlier
continuum Ward/translation hypotheses are still needed for their
charge interpretation.

## 7. Failure boundaries, novelty, and provenance

The previous DO26 did not cover a shell surrounding all probes because
one coordinate plane cannot separate those two sets. A finite smooth
partition repairs that particular geometric obstruction. It does not
require a new spectral exponent, new RP state or new stress operator.
In addition, using the second actual difference in RT13 proves the
direct original-phase comparison SH20, which had not been part of the
single-plane retained-phase statement.

The following restrictions are essential to the proved result:

* **Only local probes.** The probes and record have common compact
  support. A general Schwartz function is nonzero across the shell;
  the strict support argument cannot simply be used for that function.
  The safe compact source tube needed by finite-admissible SCT is
  covered. A separate global Schwartz tail argument has not been given.
* **Only pointwise tracefree tensors.** Multiplying the three diagonal
  entries by different angular masks would spoil SH4. A merely
  integrated trace cancellation is insufficient. Scalar trace,
  canonical divergence and the full nonzero Ward matching remain
  outside the new estimate.
* **Records remain central.** A bounded odd record using shell-side
  spins is not an allowed \(H_a\). Its bound in ordinary \(L^\infty\)
  alone does not restore the required OS support.
* **The cap partition preserves the original signed insertion.**
  Absolute values are used only to bound its comparison error.
  SH18 applied to the entire phase itself leaves a divergent
  \(a^{-1/2}\) bound. The old \(r^{-4}\) special-conformal charge
  obstruction and the independent signed-shell obligation are intact.
* **No prefactor deletion for overlap.** SH20 is proved anew by the
  original-state separated cross pairing. It is not obtained by
  dropping the Bernoulli or Gaussian factors against an uncontrolled
  raw term in CW30/WF21.

Actual reading for this note:

| Source | Scope read and used |
|---|---|
| Owned ENTRY.md, input/problem.md, input/README.md; root AGENTS.md | Read fully; unchanged model, normalization quantifiers and full Möbius target; no AGENTS2 |
| open-estimate.md §13 | Read fully; selected the stated signed partition / summable separated error route |
| diagonal-os-response.md and review-diagonal-os-response.md | Both read fully; SH4 uses the actual all-coordinate pointwise-traceless OS theorem and its complete-endpoint requirements |
| retained-transport-response.md | Read fully; SH1 and SH5 use RT1, RT12–RT13 with their rough-mask and no-(M) scope; the unrelated circulation estimates are not new premises |
| diagonal-shear-variance.md D9–D12 | Read these exact actual-profile contraction and ordinary-variance proofs; use D11 for SH12, with zero trace at every vertex |
| trace-conformal-response.md §§0–2 and §§6–8 | Read the displayed interfaces and proofs; SH8–SH13 retain CW's corrected stencil, scalar subtraction, exact SCT interior and actual component grids |
| ward-flow-response.md §1 and §§5–6 | Read fully in these sections; use the explicit (M) scope and WF18a's iterated cutoff implication, without assuming either of its unproved vanishing hypotheses |
| special-conformal-flux.md | Read fully; compare the earlier signed dipole, gluing and critical-charge obstruction; no new continuum Ward conclusion is inferred |

No additional peer theorem or external paper is used as a new input.
All new risks are analytic support, profile and limit-order issues;
they are proved above without rerunning old finite checkers or adding
a finite numerical test that cannot establish the shell estimate.
The target full pure-power scaling limit, non-Gaussianity, complete OS,
and complete conformal covariance are still unproved.
