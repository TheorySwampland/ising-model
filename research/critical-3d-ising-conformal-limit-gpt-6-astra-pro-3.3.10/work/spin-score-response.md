# The original-spin score: exact flip divergence, a cubic source jet, and a positive local response

**Unit:** Ising 3.3.10.  
**Batch:** 08, 2026-10-09.  
**Author:** spin_score; independent review is recorded separately.  
**Read baseline:** 6f6cab3242b246bdbd5736f7a11e0d06b87800ae.

## 0. Result and boundary

The zero-Gaussian component of the actual CW geometric score has an
explicit original-spin representation. Every summand is centered
conditional on all the other original spins. This gives an exact
spin-flip divergence, a characteristic source expansion whose error is
cubic rather than quadratic, and a genuine positive finite-support
spin-flip dynamics with that initial density score. Its field martingale
noise tends to zero at every fixed time in the entire target interval
\(1/2<\Delta<1\), without (M).

The remaining drift is not proved to implement the prescribed geometric
source flow. The zero-Gaussian component is not the complete auxiliary
score, and neither this positive dynamics nor its small noise proves
stress matching, a common nonzero Ward amplitude, or SCT covariance.
The first-Gaussian source term must still be included. Section 5 explains
its exact local contact cancellation, without replacing the outstanding
physical Ward estimate.

## 1. The same lift and a local original-spin score

Let \(\mu\) be exactly the critical free NN state in the full problem.
Write \(\beta=\beta_c\), fix \(\lambda>6\beta\), and retain the established
joint representation
\[
 B=\lambda I+\beta N,\quad C=B^{-1},\qquad
 \phi=B\sigma+\xi,\quad \xi\sim N(0,B)\ \hbox{independent of }\sigma,
 \quad \psi=C\phi.
 \tag{SS1}
\]
The conditional spin means given the entire auxiliary field are
\(\tanh\phi_x\). This is the original-state lift from CW/AC, not a new
continuous Gibbs state. Use the actual corrected finite NN matrix
\[
\begin{split}
 u_{a,i}(z)&=v_i(z)-\frac{a^2}{24}\partial_i^2v_i(z),\\
 M_{x,x+e_i}&=\frac{u_{a,i}(a(x+e_i/2))}{2a},\qquad M^{\mathsf T}=-M,\\
 \omega_{a,x}&=\frac23(M\mathbf1)_x,\quad
 D=\operatorname{diag}\omega_a,\quad
 \kappa=\frac32-\Delta,\qquad K=M-\kappa D ,
\end{split}
\tag{SS2}
\]
for a fixed real \(v\in C_c^\infty(\mathbb R^3;\mathbb R^3)\).
All active rows and columns are finite at fixed \(a\). There is no
zero-row-sum assumption.

Put
\[
\begin{split}
 m_x&=(B\sigma)_x,\qquad n_x=(Km)_x,\qquad d_x=(KB)_{xx},\\
 T_\lambda(s)&=E_{Z\sim N(0,\lambda)}\tanh(s+Z),\\
 a_x&=(\sigma_x-T_\lambda(m_x))n_x-d_xT_\lambda'(m_x),
 \qquad A_0=\sum_x a_x .
\end{split}
\tag{SS3}
\]
Then
\[
 \boxed{\quad
 A_0=E[\mathcal A_K\mid\sigma],\qquad
 \mathcal A_K=(C\phi-\tanh\phi)^{\mathsf T}K\phi-\operatorname{Tr}K .
 \quad}
 \tag{SS4}
\]

For the proof, conditional Gaussian covariance gives
\[
 E[\psi_x(K\phi)_x\mid\sigma]=\sigma_x n_x+K_{xx}.
 \tag{SS5}
\]
The covariance of \(\xi_x\) and \((K\xi)_x\) is \(d_x\), so Gaussian
integration by parts also gives
\[
 E[\tanh\phi_x(K\phi)_x\mid\sigma]
   =T_\lambda(m_x)n_x+d_xT_\lambda'(m_x).
 \tag{SS6}
\]
The \(K_{xx}\) terms cancel the trace exactly, proving SS4. This
calculation works also when the finite matrix has a nonzero trace;
the present CW stencil has zero trace.

The function \(a_x\) depends only on spins in the lattice \(\ell^1\)
ball of radius two about \(x\). In particular, no nonlocal \(C\)-kernel
survives in this original-spin representative. For SS2,
\[
 d_x=\left(\frac{3\beta}{2}-\kappa\lambda\right)\omega_{a,x}.
 \tag{SS7}
\]
Thus \(d_x=O(1)\) on the actual smooth family, although individual
off-diagonal entries of \(M\) are \(O(a^{-1})\).

## 2. A scalar Gaussian channel factors the exact flip divergence

Condition on all spins other than \(\sigma_x\), and define
\[
 h_x=\beta\sum_{y\sim x}\sigma_y,\quad t_x=\tanh h_x,\quad
 u_x=\sum_{z\ne x}(KB)_{xz}\sigma_z,\qquad n_x=d_x\sigma_x+u_x .
 \tag{SS8}
\]
The quantities \(h_x,t_x,u_x,d_x\) do not depend on \(\sigma_x\).
The DLR prior of \(s=\sigma_x\) is
\(p_h(s)=e^{hs}/(2\cosh h)\), and the marginal channel at this site is
\[
 X=h+\lambda s+Z,\qquad Z\sim N(0,\lambda).
 \tag{SS9}
\]
Bayes' formula gives \(E[s\mid X]=\tanh X\): the Gaussian likelihood
ratio is \(e^{2(X-h)}\), and the prior ratio supplies \(e^{2h}\).
This statement conditions on the other spins and uses only the
one-site marginal Gaussian noise; correlations with other auxiliary
coordinates are irrelevant.

Define
\[
 \eta_\lambda(h)
 =1-\frac{T_\lambda(h+\lambda)-T_\lambda(h-\lambda)}2 .
 \tag{SS10}
\]
The posterior identity implies \(E_{p_h}T_\lambda(h+\lambda s)=\tanh h\).
Consequently, for both \(s=\pm1\),
\[
 s-T_\lambda(h+\lambda s)
       =\eta_\lambda(h)(s-\tanh h).
 \tag{SS11}
\]
Differentiating this finite, smooth identity in \(h\) gives
\[
 T_\lambda'(h+\lambda s)
   =-\eta_\lambda'(h)(s-\tanh h)
                       +\eta_\lambda(h)(1-\tanh^2h).
 \tag{SS12}
\]
Substitute SS11–SS12 into SS3 and use
\(s(s-t)-(1-t^2)=-t(s-t)\). The exact factorization is
\[
\boxed{
\begin{split}
 a_x&=q_x(\sigma_x-t_x),\\
 q_x&=\eta_\lambda(h_x)u_x+
       d_x\{\eta_\lambda'(h_x)-\eta_\lambda(h_x)t_x\}.
\end{split}}
\tag{SS13}
\]
In particular \(q_x\) is independent of \(\sigma_x\), and
\[
 E_\mu[a_x\mid\sigma_{\ne x}]=0 .
 \tag{SS14}
\]

There is a useful positivity check on the scalar channel coefficient:
\[
 \eta_\lambda(h)(1-\tanh^2h)
   =E_{p_h,Z}\operatorname{sech}^2(h+\lambda s+Z)>0.
 \tag{SS15}
\]
Indeed the left side is \(E[s(s-T_\lambda)]\); the posterior relation
turns \(E[sT_\lambda]\) into \(E[\tanh^2X]\).
Strict monotonicity of \(T_\lambda\) also gives \(\eta_\lambda(h)<1\).
Thus, for fixed \(\lambda,\beta\), \(\eta_\lambda\) is smooth and even,
and it has a strictly positive minimum on \([-6\beta,6\beta]\).
Its fixed-order derivatives are bounded there. This is a positivity
statement about the scalar channel coefficient, not about \(q_x\).

Write \(F^x(\sigma)=F(\sigma^x)\), where \(\sigma^x\) flips only \(x\).
SS14 gives, for every integrable cylinder \(F\),
\[
 \boxed{\quad
 \mu[A_0F]
   =\frac12\sum_x\mu[a_x(F-F^x)] .
 \quad}
 \tag{SS16}
\]
To check the factor, write the conditional mean as
\(p_+a_+F_++p_-a_-F_-\), and use \(p_+a_+=-p_-a_-\).
All sums in SS16 are finite. The \(a_x\) are signed divergences, and
SS16 itself does not provide nonnegative transition rates.

## 3. An exact unpunctured source identity and its cubic error

Let \(f\) be real Schwartz,
\[
 f_x=f(ax),\qquad
 \Phi_a(f)=b_a\sum_x\sigma_xf_x,\qquad \theta_x=b_af_x .
 \tag{SS17}
\]
For \(\sup_x|\theta_x|\le\theta_0<\pi/2\), conditional centering gives
the exact identity
\[
 \boxed{\quad
 \mu[A_0e^{i\Phi_a(f)}]
   =i\sum_x\tan(\theta_x)
                    \mu[\sigma_xa_xe^{i\Phi_a(f)}] .
 \quad}
 \tag{SS18}
\]
There is no deleted spin in either phase in this formula.

For the proof, after factoring the phase of all other spins,
\[
\begin{split}
 E_x[a_xe^{i\theta_x\sigma_x}]
        &=i\sin\theta_x\,E_x[\sigma_xa_x],\\
 E_x[\sigma_xa_xe^{i\theta_x\sigma_x}]
        &=\cos\theta_x\,E_x[\sigma_xa_x].
\end{split}
\]
SS18 follows by division by the fixed nonzero cosine.
Equivalently, without a small-phase restriction, there is the exact
punctured formula
\[
 \mu[A_0e^{i\Phi_a(f)}]
 =i\sum_x\sin\theta_x\,
      \mu[q_x(1-t_x^2)e^{i(\Phi_a(f)-\theta_x\sigma_x)}].
 \tag{SS19}
\]

Set
\[
 \mathscr P_K(f)=\sum_xf_x\sigma_xa_x .
 \tag{SS20}
\]
For \(0<a\le1\), the actual stencil has a common compact active collar,
\[
 \sum_{x,y}|K_{xy}|\le C_v a^{-4},\qquad
 \|a_x\|_\infty+\|q_x\|_\infty
                 \le C_{\lambda,\beta}\sum_y|K_{xy}|.
 \tag{SS21}
\]
The bounds follow directly from \(|m_x|\le\lambda+6\beta\), bounded
derivatives of \(T_\lambda\), and SS3/SS13. Expanding \(\tan\theta\),
rather than the one-sided exponential of a flip, therefore yields
\[
 \boxed{\quad
 \left|\mu[A_0e^{i\Phi_a(f)}]
       -i b_a\mu[\mathscr P_K(f)e^{i\Phi_a(f)}]\right|
       \le C_{v,f,\lambda,\beta}|b_a|^3a^{-4}.
 \quad}
 \tag{SS22}
\]
For the target \(b_a=c a^{3-\Delta}\), this is
\(O(a^{5-3\Delta})\to0\). It needs neither (M) nor a separated support.
The \(-\kappa D\) part by itself contributes only
\(O(|b_a|^3a^{-3})\). The vanishing error does not bound the first-jet
response \(\mu[\mathscr P_K(f)e^{i\Phi_a(f)}]\).

The multiplier boundary can be stated exactly. For any bounded spin
record \(H\),
\[
\begin{split}
 \mu[a_xH e^{i\Phi_a(f)}]
 ={}&i\tan\theta_x\,\mu[\sigma_xa_xH e^{i\Phi_a(f)}]\\
 &+\frac1{2\cos\theta_x}
     \mu[a_x(H-H^x)e^{i(\Phi_a(f)-\theta_x\sigma_x)}].
\end{split}
\tag{SS23}
\]
This follows from
\(e^{i\theta s}(1-is\tan\theta)=1/\cos\theta\), followed by SS16
at that site. SS18–SS22 allow \(H\) without further error only if it is
flip invariant at every active site. An arbitrary retained or original
spin record must pay the explicitly displayed variation.

The conditional centering also gives a contact-range ordinary
covariance statement:
\[
 \mu[a_xa_y]=0\quad\hbox{if }|x-y|_1>2,\qquad
 \|A_0\|_2^2\le C\sum_x\left(\sum_y|K_{xy}|\right)^2
                         \le C_v a^{-5}.
 \tag{SS24}
\]
For the first statement \(a_y\) does not depend on \(\sigma_x\), so
condition on \(\sigma_{\ne x}\). For the second, sum only the bounded
number of remaining neighbors and use \(2|uv|\le|u|^2+|v|^2\).
The actual NN row has bounded degree. No lower bound for \(A_0\) is
claimed. This contact-range score covariance is not the covariance of
the physical traceless stress.

## 4. A positive original-spin dynamics with this initial score

The following construction turns SS16 into an actual local probability
deformation. Define rates
\[
 c_x(\sigma)
 =\frac{|q_x|-\sigma_xq_x}{2}(1-\sigma_xt_x)
 =(-\sigma_xq_x)_+(1-\sigma_xt_x)\ge0 ,
 \qquad
 (\mathscr L F)(\sigma)
     =\sum_xc_x(\sigma)(F^x-F).
 \tag{SS25}
\]
They vanish outside the finite set of active rows of \(K\), depend on
a radius-two spin neighborhood, and are uniformly bounded at each
fixed mesh. Conditional on the exterior spins, this is a finite
continuous-time Markov chain. Mixing those chains with the original
exterior law defines a genuine probability evolution
\(\mu_s(F)=\mu(P_sF)\) for \(s\ge0\).

The DLR flip density ratio is
\[
 \rho_x(\sigma)=e^{-2\sigma_xh_x}
              =\frac{1-\sigma_xt_x}{1+\sigma_xt_x}.
 \tag{SS26}
\]
The quantities \(q_x,t_x\) do not change under the \(x\)-flip.
Consequently
\[
 \rho_x c_x(\sigma^x)-c_x(\sigma)
 =\sigma_xq_x(1-\sigma_xt_x)
 =q_x(\sigma_x-t_x)=a_x .
 \tag{SS27}
\]
Thus
\[
 \boxed{\quad
 \mathscr L_\mu^*\mathbf1=A_0,\qquad
 \left.\frac{d}{ds}\mu_s(F)\right|_{s=0}
                      =\mu[A_0F].
 \quad}
 \tag{SS28}
\]
At fixed mesh the derivative is valid for every bounded spin observable
by the bounded finite-rate generator. Each conditional finite-volume
spin law has strictly positive weights, so the evolved law is absolutely
continuous with respect to the original law; its initial density
derivative is SS28.

The positivity in SS25 was obtained by an explicit reversible addition:
\[
 c_x=-\tfrac12a_x+
                   \tfrac12|q_x|(1-\sigma_xt_x).
 \tag{SS29}
\]
The second rate is reversible with respect to \(\mu\) and has zero
initial density divergence. The signed first term alone is not a
Markov rate. This extra reversible dynamics does not make \(P_s\) the
finite auxiliary geometric flow or a lattice realization of a
prescribed conformal map. Negating \(K\) gives a separate positive
dynamics with initial score \(-A_0\), not an inverse group for \(P_s\).

There is nevertheless a quantitative finite-time field statement.
For a trajectory \(\sigma(s)\), let
\[
 \mathcal M_s(f)
 =\Phi_a(f;\sigma(s))-\Phi_a(f;\sigma(0))
               -\int_0^s(\mathscr L\Phi_a(f))(\sigma(r))\,dr .
 \tag{SS30}
\]
Only finitely many spins can move, so this identity is legitimate even
though the fixed-mesh Schwartz field itself uses all sites. A jump at
\(x\) has size \(-2b_af_x\sigma_x\), hence
\[
\begin{split}
 \langle\mathcal M(f)\rangle_T
 &=4b_a^2\int_0^T\sum_xc_x(\sigma(r))f_x^2\,dr
                          \le C_{v,f,\lambda,\beta}T b_a^2a^{-4},\\
 E\sup_{0\le s\le T}|\mathcal M_s(f)|^2
 &\le C_{v,f,\lambda,\beta}T b_a^2a^{-4}\longrightarrow0 .
\end{split}
\tag{SS31}
\]
The first estimate is pathwise, from SS21 and \(c_x\le2|q_x|\).
The second is the elementary \(L^2\) martingale maximal bound, valid
for any initial law. The target rate is \(a^{2-2\Delta}\); finite
families of probes satisfy the same conclusion by summing the bounds.
No moment assumption and no control of the changed Gibbs law is used.

The drift that remains in SS30 is explicit:
\[
 \mathscr L\Phi_a(f)
 =b_a\mathscr P_K(f)
          -b_a\sum_xf_x|q_x|(\sigma_x-t_x).
 \tag{SS32}
\]
It is not bounded by SS31. Initially the second summand is another
conditional contact; at positive times \(\mu_s\) need not have the
original DLR conditionals. Small jump noise therefore does not imply
a small field displacement, a deterministic geometric limit, or a
uniform comparison along the changed law.

There is also an operator form of the paid noise budget. For a fixed
finite family of real Schwartz probes \(f_1,\ldots,f_r\), write
\(\boldsymbol\Phi=(\Phi_a(f_1),\ldots,\Phi_a(f_r))\) and
\(\mathscr D_p=\mathscr L\Phi_a(f_p)\). The exact product-rule defect is
\[
\begin{split}
 \Gamma_a(f_p,f_q)
 &:=
 \mathscr L(\Phi_a(f_p)\Phi_a(f_q))
       -\Phi_a(f_p)\mathscr D_q-\Phi_a(f_q)\mathscr D_p\\
 &=4b_a^2\sum_xc_x(\sigma)(f_p)_x(f_q)_x,\\
 |\Gamma_a(f_p,f_q)|
 &\le C_v b_a^2a^{-4}\|f_p\|_\infty\|f_q\|_\infty .
\end{split}
\tag{SS32a}
\]
For every \(F\in C_b^2(\mathbb R^r)\), there is a corresponding
pointwise cylinder chain rule:
\[
\begin{split}
 \left|\mathscr L F(\boldsymbol\Phi)
             -\sum_p(\partial_pF)(\boldsymbol\Phi)\mathscr D_p\right|
 \le C_v b_a^2a^{-4}
          \sum_{p,q}\|\partial_p\partial_qF\|_\infty
                               \|f_p\|_\infty\|f_q\|_\infty .
\end{split}
\tag{SS32b}
\]
Indeed an \(x\)-jump changes coordinate \(p\) by
\(-2b_a\sigma_x(f_p)_x\). Multiplying two such increments gives SS32a.
The second-order Taylor remainder for that same vector increment is
bounded by
\(2b_a^2\sum_{p,q}\|\partial_p\partial_qF\|_\infty
|(f_p)_x(f_q)_x|\). Summing against the nonnegative rates and using
\(\sum_xc_x\le C_va^{-4}\) proves SS32b. Constants here also depend
on the fixed \(\lambda,\beta,\Delta\).

Both defects tend uniformly to zero in the required \(\Delta\) interval.
They may also be integrated over any fixed time interval with the
additional factor \(T\), under any initial law. Thus this concrete
original-spin generator has an asymptotically first-order action on
fixed smooth field cylinders. The first-order coefficients
\(\mathscr D_p\) remain the unestimated drifts in SS32; the chain rule
does not establish their convergence or a geometric Ward derivation.

## 5. The first Gaussian source term is indispensable

For comparison with the concurrent complete conditional-Gaussian
analysis, its first source coefficient for \(\mathcal A_K\) is the
following finite original-spin expression:
\[
 \mathcal A_1(f)
 =\sum_x\{[(Cf)_x-f_xT_\lambda'(m_x)]n_x
       +[\sigma_x-T_\lambda(m_x)](Kf)_x
                         -d_xf_xT_\lambda''(m_x)\}.
 \tag{SS33}
\]
It can also be derived here directly: translate the conditional
Gaussian variable by a deterministic \(\varepsilon f\) in
\(\mathcal A_K\), differentiate at zero, and then use SS5–SS6 and
Gaussian integration by parts once more. The derivative of \(\psi\)
is \(Cf\), while that of \(K\phi\) is \(Kf\).

Let \(T_x=T_\lambda(m_x)\), with primes evaluated at the same point,
and write
\[
\begin{split}
 \varepsilon_x&=\sigma_x-T_x,\\
 g_x&=1-\sigma_xT_x-T_x',\\
 r_x&=\sigma_x-T_x-2\sigma_xT_x'-T_x'',\\
 \gamma_x&=u_xg_x+d_xr_x .
\end{split}
\tag{SS34}
\]
All three of \(\varepsilon_x,g_x,r_x\), and hence \(\gamma_x\),
are centered conditional on \(\sigma_{\ne x}\). For
\(\varepsilon_x\) this is SS11. In the scalar channel SS9,
\[
 E[\sigma_xT_x]=E[\tanh^2X],\qquad E[T_x']=E[\operatorname{sech}^2X],
\]
which proves the claim for \(g_x\). Further,
\[
 E[2\sigma_xT_x'+T_x'']
 =E[2\tanh X\,\operatorname{sech}^2X
                       +(\operatorname{sech}^2)'(X)]=0,
\]
which proves it for \(r_x\). These identities are conditional on
the other spins throughout.

Direct substitution now gives the exact decomposition
\[
 \boxed{\quad
 \mathcal A_1(f)+\mathscr P_K(f)
 =(Cf)^{\mathsf T}KB\sigma+
           \sum_x\{\varepsilon_x(Kf)_x+f_x\gamma_x\}.
 \quad}
 \tag{SS35}
\]
The last sum consists entirely of original one-site-centered contacts.
Pairing with a physical characteristic phase and using
\(|\sin(b_af_x)|\le|b_af_x|\) gives
\[
 \left|\mu\!\left[
   \{\mathcal A_1(f)+\mathscr P_K(f)-(Cf)^{\mathsf T}KB\sigma\}
                                             e^{i\Phi_a(f)}\right]\right|
                   \le C_{v,f,\lambda,\beta}|b_a|a^{-4}.
 \tag{SS36}
\]
Here \(\|\gamma_x\|_\infty\le C\sum_y|K_{xy}|\), whereas
\(Kf=O(1)\) on the smooth compact family by CW8 and SS2. The
\(\varepsilon(Kf)\) part alone costs \(O(|b_a|a^{-3})\).
When SS36 occurs in the first source jet, its extra \(b_a\) gives
\(O(b_a^2a^{-4})\to0\).

Thus the nonlinear original-spin part of the first two conditional
Gaussian sectors reduces to the correct linear transport plus paid
single-site contacts. With \(K^{\mathsf T}=-M-\kappa D\),
\[
 (Cf)^{\mathsf T}KB\sigma
       =\sigma^{\mathsf T}BK^{\mathsf T}Cf.
 \tag{SS37}
\]
CW's previously proved smooth-source estimates identify the latter
source as \(-L_v^\Delta f+O_{\mathcal S}(a^2)\).
This recovers the established transport sign and weight through an
explicit original-spin mechanism. The transport formula itself is
not claimed anew; the complete Gaussian remainder is treated in
[conditional-gaussian-ward.md](conditional-gaussian-ward.md).

## 6. Consequence, failure record, and provenance

The exact field-theoretic target remains
\[
 \mu[(Z_TT_a^0(\mathcal C(v))
                 +i\Phi_a(L_v^\Delta f))e^{i\Phi_a(f)}]\longrightarrow0
 \tag{SS38}
\]
for one finite nonzero \(Z_T\) and all probes and vector fields.
SS22 supplies a sharper original-spin source jet; SS35–SS36 explain
the original-spin cancellation between that jet and the first auxiliary
Gaussian sector. They do not establish SS38. In particular:

- The positive scalar \(\eta_\lambda\) is an auxiliary-channel
  coefficient, not the physical stress normalization.
- \(A_0\) has an exact contact divergence. It is not the physical
  traceless stress, and its ordinary contact covariance cannot supply
  a nonzero Ward amplitude.
- The positive rates SS25 realize the initial projected score only.
  No finite-time equality to the auxiliary linear flow or the Hall
  transport, and no geometric drift identification, has been proved.
- The vanishing martingale part leaves the full drift in SS32.
  Its convergence and the changed-law response are separate estimates.
- Arbitrary spin records require SS23; conditioning on the original
  spins in a Gaussian estimate does not remove this flip obligation.
- The signed SCT connecting-region estimate, (M), the fixed pure-power
  normalization and all-mesh non-Gaussian limit remain open.

The full ENTRY.md, input/problem.md, input/README.md and current
open-estimate.md §13 were read before this branch. The proof uses the
following already-reviewed interfaces at the stated read baseline:

- CW1–CW8, CW12 and CW24–CW28 in
  [trace-conformal-response.md](trace-conformal-response.md):
  the actual tensor, corrected matrix, original lift, score and source
  convention; CW12–CW29 were read with their displayed proofs.
- AC5–AC16 in [auxiliary-chain-response.md](auxiliary-chain-response.md):
  the exact lift and the pre-existing original-spin contact formula.
  The present factorized score is a different insertion from AC15.
- GS1–GS3, GS9–GS13 and GS21–GS26 in
  [geometric-score-fluctuation.md](geometric-score-fluctuation.md):
  the unchanged full score and the scope of the already-paid mixed
  auxiliary-noise projection. No GS projection is identified with
  \(A_0\) or the positive rates here.

The exact HS lift originates in the earlier, credited peer 3.3.5
construction through these checked own-unit interfaces. This branch
adopts no new peer theorem or external critical estimate. The SS18
unpunctured tangent identity was suggested independently by root and
then checked here by the displayed conditional calculation. Root also
suggested the SS32a–SS32b cylinder interface; its exact jump product and
Taylor remainder are proved above. The
SS34–SS36 contact decomposition was exchanged with conditional_ward;
the proof above was independently rederived before inclusion. All
critical-limit claims continue to have precisely the status specified
in the full problem and current open-estimate ledger.
