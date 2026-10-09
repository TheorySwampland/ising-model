# The actual magnetic experiment after retaining a grid statistic

Unit **Ising 3.3.8**, batch 07. Date: 2026-10-09 UTC.
Author: **retained07**, with **root** as contributor to Section 10's
linear-statistic concentration argument. This draft requires a complete
nonauthor review; the contributor's check is not that review.

**Status.** The following estimates concern genuine magnetic tilts of the
prescribed infinite-volume critical free Ising state. They preserve the
relative entropy between two source experiments, their Fisher information,
and their physical source derivative after observing the actual grid. A
second theorem compresses that grid to its nonlinear conditional source
means. Both the observation and the reconstruction kernel are independent
of the unknown magnetic parameter. The error vanishes in the previously
proved critical range for the cell radius, and the two-endpoint error
retains the square of the physical source increment.

No independence of the retained record, contraction in physical scale,
non-Gaussian defect floor, pure-power amplitude, or unique conformal field
limit is obtained. The physical source parameter and the grid radius
remain different variables throughout.

## 1. Original state and the conditional Hessian budget

Let \(\mu_0=\mu_{\beta_c}^{\mathrm f}\) be exactly the state in the
problem, and let \(\Omega=\{-1,1\}^{\mathbb Z^3}\). For real
\(h\in\ell^1(\mathbb Z^3)\), put
\[
 S_h=\sum_x h_x\sigma_x,\qquad
 p(h)=\log E_0 e^{S_h},\qquad
 d\mu_h=e^{S_h-p(h)}d\mu_0.
 \tag{RE1}
\]
These are bounded sources at each fixed lattice scale. All the displayed
relative entropies are therefore finite. No uniform nonzero field is
introduced by RE1.

For an integer \(r\ge2\), retain the original spins on
\[
 \Sigma_r=\{x:\text{some }x_i\in r\mathbb Z\},\qquad
 \mathcal F_r=\sigma(\sigma_x:x\in\Sigma_r),\qquad
 P_r=E_0[\,\cdot\mid\mathcal F_r].
\]
Its complementary cells are \(C_{r,z}=rz+\{1,\ldots,r-1\}^3\).
For the hierarchy convention, \(\Sigma_1=\mathbb Z^3\), \(P_1=I\),
and \(B_1=0\).
Conditional on the complete actual grid, the cells have independent
original-temperature Ising laws. Every original edge from an interior
site to the grid contributes its boundary field
\(\beta_c\sum_{y\sim x,y\in\Sigma_r}\sigma_y\); it is retained.
After a source tilt \(h\), add \(h_x\) to that field. It can have
mixed signs, even when \(h\ge0\).

Write
\[
 G(z)=E_0[\sigma_0\sigma_z],\qquad
 \chi_r=\sum_{|z|_\infty\le r}G(z),\qquad
 B_r(v)=\chi_r\sum_{x\notin\Sigma_r}v_x^2.
 \tag{RE2}
\]
The quadratic form \(B_r\), unlike a conditional covariance, is
deterministic. The finite-volume Ding--Song--Sun inequality, its
arbitrary-real-field scope, finite FKG, and free-domain monotonicity give
for every actual boundary and every additional real source \(h\),
\[
 0\le C^{\tau,h}_{C}(x,y)
 \le \langle\sigma_x\sigma_y\rangle^{\mathrm f}_{C,0}
 \le G(x-y).
 \tag{RE3}
\]
Applying \(2|v_xv_y|\le v_x^2+v_y^2\) inside each cell proves
\[
 \boxed{\operatorname{Var}_{\mu_h}(S_v\mid\mathcal F_r)
        \le B_r(v).}
 \tag{RE4}
\]
The conditional covariance is zero between distinct cells and at any
observed site. In particular, for all real \(v,w\),
\[
 |\operatorname{Cov}_{\mu_h}(S_v,S_w\mid\mathcal F_r)|
 \le\sqrt{B_r(v)B_r(w)}.
 \tag{RE5}
\]
This last assertion is covariance Cauchy--Schwarz after RE4; no Loewner
order is inferred from an entrywise inequality.

For completeness, first use a finite number of cells and finitely
supported sources. Their DLR law is an explicit product, and all source
derivatives are ordinary finite derivatives. For fixed \(h,v\in\ell^1\),
the source and every derivative used below are uniform limits of those
truncations. The sum in RE2 converges. Thus the conditional pressure
\[
 K_r(h)=\log E_0[e^{S_h}\mid\mathcal F_r]
\]
and its first two directional derivatives converge uniformly over the
boundary. The same proof as the original cell concentration lemma gives
versions for all parameters in each finite-dimensional source space;
continuity extends an initial countable dense parameter set. The lower
and upper Taylor bounds are
\[
 \boxed{0\le R_r(h):=K_r(h)-P_rS_h\le\tfrac12 B_r(h).}
 \tag{RE6}
\]
They hold for either sign of every coefficient. They do not assert that
the covariance decreases as a mixed-sign field is increased.

## 2. Two source experiments on the same actual grid

Let \(\pi_h^r\) be the actual marginal of \(\mu_h\) on
\(\mathcal F_r\). Its density with respect to \(\pi_0^r\) is
\(e^{K_r(h)-p(h)}\). For probability measures \(\nu\ll\lambda\),
use \(D(\nu\Vert\lambda)=E_\nu\log(d\nu/d\lambda)\).

For \(h,k\in\ell^1\), put \(d=h-k\). Conditional on a grid record,
the two conditional measures form the same exponential family with
conditional log partition function \(K_r\). Hence
\[
 \begin{split}
 D(\mu_h(\cdot\mid\mathcal F_r)
      \Vert\mu_k(\cdot\mid\mathcal F_r))
 &=K_r(k)-K_r(h)+\partial_d K_r(h)\\
 &=\int_0^1 t\,
     \operatorname{Var}_{\mu_{k+td}}(S_d\mid\mathcal F_r)\,dt.
 \end{split}
 \tag{RE7}
\]
The weight is \(t\) for this orientation of relative entropy. Its
reverse has the corresponding reversed path and the same upper bound.
The chain rule for the joint spin measure and its observed marginal now
gives the exact identity and native estimate
\[
 \boxed{\begin{split}
 0&\le D(\mu_h\Vert\mu_k)-D(\pi_h^r\Vert\pi_k^r)\\
 &=E_{\pi_h^r}D(\mu_h(\cdot\mid\mathcal F_r)
                       \Vert\mu_k(\cdot\mid\mathcal F_r))
 \le\tfrac12 B_r(h-k).
 \end{split}}
 \tag{RE8}
\]
The averaging law in the middle line is \(\pi_h^r\), while the
conditional covariance in RE7 belongs to the intermediate source
\(k+t(h-k)\). RE4 is uniform over both, so no exchange of those laws
is needed. RE8 also holds after interchanging \(h,k\).

This is a comparison between two genuine magnetic experiments. Its
error depends on their source difference, rather than on separate errors
at the endpoints. In particular it vanishes quadratically when two
smooth physical sources approach one another.

### 2.1 Fisher information of a real source family

For a finite family \(w_1,\ldots,w_m\in\ell^1\), set
\[
 X_i=S_{w_i},\qquad h_\theta=\sum_i\theta_iw_i,
 \qquad
 A_{ij}=\chi_r\sum_{x\notin\Sigma_r}w_i(x)w_j(x).
 \tag{RE9}
\]
The matrix \(A\) is positive semidefinite; no inverse is required.
The full score is \(X-E_{\mu_{h_\theta}}X\), and the grid score is
its actual conditional mean under \(\mu_{h_\theta}\). Therefore
\[
 \boxed{
 I^{\mathrm{full}}(\theta)-I^r(\theta)
 =E_{\pi_{h_\theta}^r}
       \operatorname{Cov}_{\mu_{h_\theta}}(X\mid\mathcal F_r),
 \qquad 0\preceq I^{\mathrm{full}}-I^r\preceq A.
 }
 \tag{RE10}
\]
The information retained by the grid uses the tilted conditional mean,
not \(P_rX\) and not its zero-field conditional covariance.

## 3. Compression to the nonlinear conditional source mean

The whole grid is not necessary as an observation for a prescribed
finite source family. Define the parameter-independent statistic
\[
 T=P_rX\in\mathbb R^m,\qquad \mathcal T=\sigma(T)\subset\mathcal F_r.
 \tag{RE11}
\]
The functions in \(T\) are explicit finite-cell conditional means
summed with the source coefficients. They are generally nonlinear in
the observed spins. They retain the true dependence of those spins.

Let \(\pi_\theta^T\) be the actual law of \(T\) under
\(\mu_{h_\theta}\). The following bound is pathwise in \(T\), for
every real \(\theta\):
\[
 \boxed{
 \operatorname{Cov}_{\mu_{h_\theta}}(X\mid T)
 \preceq (1+\theta^{\mathsf T}A\theta)A.
 }
 \tag{RE12}
\]

**Proof.** Conditional on the full grid, write
\(m_\theta=E_{\mu_{h_\theta}}[X\mid\mathcal F_r]\) and
\(C_\theta=\operatorname{Cov}_{\mu_{h_\theta}}(X\mid\mathcal F_r)\).
RE4 gives \(0\preceq C_\theta\preceq A\). Integration of the
conditional first derivative gives
\[
 m_\theta=T+b_\theta,\qquad
 b_\theta=\int_0^1C_{t\theta}\theta\,dt,
 \qquad
 |v^{\mathsf T}b_\theta|
 \le\sqrt{v^{\mathsf T}Av}\sqrt{\theta^{\mathsf T}A\theta}.
 \tag{RE13}
\]
The last inequality follows by covariance Cauchy--Schwarz for
\(C_{t\theta}\), followed by its quadratic upper bound. Conditional
total variance under the genuine tilted state gives
\[
 \operatorname{Cov}_{\mu_{h_\theta}}(X\mid T)
 =E_{\mu_{h_\theta}}[C_\theta\mid T]
   +\operatorname{Cov}_{\mu_{h_\theta}}(m_\theta\mid T).
\]
Its first term is at most \(A\). In the second term, \(T\) is fixed.
For each real direction \(v\), use
\(\operatorname{Var}(v^{\mathsf T}b_\theta\mid T)
\le E[(v^{\mathsf T}b_\theta)^2\mid T]\)
and RE13. This proves RE12 without independence, an averaged Hessian
substitution, or a sign condition on the conditioned boundary. \(\square\)

The additional term in RE12 pays for the random conditional means
created by tilting different grid records with the same \(T\). It
cannot simply be omitted on the basis of the cell DSS inequality.

Apply the conditional relative-entropy formula RE7 now conditional on
\(T\). The intermediate squared norm is bounded by the larger endpoint
squared norm, since a positive quadratic form is convex. With
\(d=\theta-\eta\), this proves
\[
 \boxed{\begin{split}
 0&\le D(\mu_{h_\theta}\Vert\mu_{h_\eta})
          -D(\pi_\theta^T\Vert\pi_\eta^T)\\
 &\le\tfrac12 d^{\mathsf T}Ad\,
       \bigl[1+\max\{\theta^{\mathsf T}A\theta,
                       \eta^{\mathsf T}A\eta\}\bigr],\\
 0&\preceq I^{\mathrm{full}}(\theta)-I^T(\theta)
       \preceq(1+\theta^{\mathsf T}A\theta)A.
 \end{split}}
 \tag{RE14}
\]
The same pairwise bound holds with the endpoints interchanged. This
holds for all finite real parameter vectors, rather than just near zero.

The construction extends verbatim to a source space \(\mathcal W\)
and a subrecord \(\mathcal T\subset\mathcal F_r\) for which every
\(P_rS_w\), \(w\in\mathcal W\), is \(\mathcal T\)-measurable.
The scalar directional form is
\[
 \operatorname{Var}_{\mu_h}(S_v\mid\mathcal T)
       \le(1+B_r(h))B_r(v),\qquad h,v\in\mathcal W.
 \tag{RE15}
\]
For any particular statement only a finite-dimensional span of its
source and direction is used; a measurable path record is specified in
Section 6. An unrestricted conditioning sigma-field is not silently
assigned a regular conditional kernel.

## 4. A parameter-independent reconstruction of the spin experiment

The spin space, each grid record, and each finite-dimensional statistic
are standard Borel spaces. Let
\[
 R_0^r(\tau,d\sigma)=\mu_0(d\sigma\mid\mathcal F_r=\tau),
 \qquad
 R_0^T(t,d\sigma)=\mu_0(d\sigma\mid T=t).
 \tag{RE16}
\]
These kernels use the same original zero-field state. Neither depends
on the unknown source parameter. The first kernel retains the actual
grid and samples the cells with their actual boundary fields. The
second can first sample the actual grid conditionally on \(T\), then
use the first kernel. It is not a product of independent free blocks.

For any observation \(U\) here, denote its actual tilted law by
\(\pi_h^U\) and the reconstructed law by
\(\widetilde\mu_h^U=R_0^U\pi_h^U\). It has exactly the same
\(U\)-marginal as \(\mu_h\), and original zero-field conditional
law given \(U\). Consequently
\[
 D(\mu_h\Vert\widetilde\mu_h^U)
 =D(\mu_h\Vert\mu_0)-D(\pi_h^U\Vert\pi_0^U).
 \tag{RE17}
\]
For the full grid, RE8 bounds this by \(B_r(h)/2\), and the reverse
conditional relative entropy has the same bound.

There is a sharper zero-anchor estimate for the compressed statistic.
Put \(b=B_r(h)\), with \(h\in\mathcal W\). Since \(P_rS_h\)
is observed by \(T\), conditioning the full grid further on \(T\)
makes its remaining likelihood potential exactly \(R_r(h)\) from RE6,
whose range is contained in \([0,b/2]\).

We use the elementary bounded-potential inequality
\[
 D\left(\frac{e^V\nu}{\nu(e^V)}\Big\Vert\nu\right)
 \le\frac{(\sup V-\inf V)^2}{8}.
 \tag{RE18}
\]
Indeed interpolate \(\nu_t\propto e^{tV}\nu\). The left side is
\(\int_0^1t\operatorname{Var}_{\nu_t}(V)\,dt\), and a variable in
an interval of length \(d\) has variance at most \(d^2/4\).
This also proves the reverse version. The bound holds for essential
supremum and infimum and needs no density regularity.

Apply the entropy chain rule to the full spin, full grid, and \(T\)
records in that order. The first loss is at most \(b/2\); the
additional full-grid-to-\(T\) loss is at most \(b^2/32\), by RE18.
For the reverse reconstruction, write
\(K_T(h)=\log E_0[e^{S_h}\mid T]\).
The tower property and RE6 give
\(0\le K_T(h)-P_rS_h\le b/2\). Since
\(E_0[S_h\mid T]=P_rS_h\), the reverse entropy is its expectation
under \(\pi_h^T\). Thus
\[
 \boxed{\begin{split}
 D(\mu_h\Vert\widetilde\mu_h^T)&\le\tfrac12 b+\tfrac1{32}b^2,\\
 D(\widetilde\mu_h^T\Vert\mu_h)&\le\tfrac12 b,\\
 \|\widetilde\mu_h^T-\mu_h\|_{\mathrm{TV}}
       &\le\tfrac12\sqrt b.
 \end{split}}
 \tag{RE19}
\]
Here total variation means the supremum over measurable events; the
last line is Pinsker applied to the reverse entropy. The same total
variation bound holds for the full-grid reconstruction.

The forward deterministic observation of \(T\) is exact, and RE19
gives one reverse kernel uniformly for every source in a prescribed
set with bounded \(B_r(h)\). Thus the entire statistical experiment
is approximated: every bounded test of the full spin configuration is
covered. This assertion is stronger than convergence of a fixed number
of zero-field moments. It still leaves the actual law of \(T\) unknown.

### 4.1 A useful canonical comparison, kept separate from the true law

Define a canonical source law by tilting only the predictor,
\[
 d\widehat\mu_h=e^{P_rS_h-\widehat p(h)}d\mu_0,
 \qquad \widehat p(h)=\log E_0e^{P_rS_h}.
\]
It is the reconstruction of the canonical \(T\)-tilt, and need not
equal the reconstruction of the actual \(T\)-marginal. RE6 gives
\[
 0\le p(h)-\widehat p(h)\le b/2,\qquad
 D(\widehat\mu_h\Vert\mu_h)=p(h)-\widehat p(h),
 \qquad
 D(\mu_h\Vert\widehat\mu_h)\le b/2+b^2/32.
 \tag{RE20}
\]
For the last inequality, first disintegrate over the full grid. The
conditional entropy is at most \(b/2\); its grid-marginal discrepancy
is a bounded-potential tilt by \(R_r(h)\), so RE18 applies. This
canonical family is a proved approximation with the displayed cost;
it is not silently substituted into RE8 or RE14.

## 5. The critical normalized magnetic window retains nonzero information

Keep the same fixed compact reference \(\psi\) and normalizer
\[
 \Gamma_L^2=E_0\left(\sum_x\psi(x/L)\sigma_x\right)^2,
 \qquad
 X_L(f)=\Gamma_L^{-1}\sum_x f(x/L)\sigma_x.
 \tag{RE21}
\]
The previously proved original-model comparisons, for all large real
\(L\), are
\[
 \Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor},\qquad
 c n^{4/3}\le\chi_n\le C(n+1)^2.
 \tag{RE22}
\]
For finitely many fixed real Schwartz probes, RE9 therefore gives
\[
 A\preceq C_{\psi,f}\,q_{L,r} I,
 \qquad q_{L,r}=\frac{\chi_r}{\chi_{\lfloor L\rfloor}},
 \qquad 2\le r\le\lfloor L\rfloor.
 \tag{RE23}
\]
This follows from the sampled \(\ell^2\) bound, not a regular-variation
assumption. RE14 and RE19 yield genuine magnetic-experiment errors
\(O_A(q_{L,r})\) in relative entropy and \(O_A(\sqrt{q_{L,r}})\)
in total variation for every bounded real parameter set. They hold
for every integer choice of \(r=r(L)\), without a subsequence.
In particular every \(r=o(L^{2/3})\) works using only RE22, and
\(r\le L^{2/3-\delta}\) gives the explicit entropy rate
\(O_A(L^{-2\delta})\). No strict susceptibility refinement is used.

This observation does not become magnetically trivial. For the
nonnegative Gaussian probe \(g(y)=e^{-|y|^2}\), let
\(X=X_L(g)\), \(v=E_0X^2\), and \(b=B_r(\Gamma_L^{-1}g(\cdot/L))\).
The existing tile comparison gives \(0<v_*\le v\le v^*<\infty\).
The full zero-field moment generating function satisfies
\(F(\theta)=E_0e^{\theta X}\le e^{v\theta^2/2}\): integrate the
finite free covariance bound in the nonnegative source direction,
then pass the fixed summable source. If \(X'\) is an independent
zero-field copy, spin flip gives
\[
 \begin{split}
 p''(\theta)
 &=\frac{E_0[(X-X')^2e^{\theta(X+X')}]}{2F(\theta)^2}\\
 &=\frac{E_0[(X-X')^2\cosh(\theta(X+X'))]}{2F(\theta)^2}
 \ge v e^{-v\theta^2}.
 \end{split}
 \tag{RE24}
\]
Integrating \(D(\mu_{\theta X}\Vert\mu_0)'=\theta p''(\theta)\)
and using evenness proves
\[
 D(\mu_{\theta X}\Vert\mu_0)
       \ge\tfrac12(1-e^{-v\theta^2}).
\]
Consequently the actual compressed statistic \(T=P_rX\) satisfies
\[
 \boxed{\begin{split}
 D(\pi_\theta^T\Vert\pi_0^T)
 &\ge\tfrac12(1-e^{-v\theta^2})
            -\tfrac12\theta^2b-\tfrac1{32}\theta^4b^2,\\
 I^T(\theta)&\ge v e^{-v\theta^2}-b(1+\theta^2b).
 \end{split}}
 \tag{RE25}
\]
On each fixed \(|\theta|\le A\), both retain uniform positive
information: for all sufficiently large \(L\) with \(q_{L,r}\to0\),
the first is at least \(c_A\theta^2\), and the second at least
\(c_A>0\). These lower bounds are compatible with a Gaussian source
limit and do not imply non-Gaussianity.

The source here is exactly \(h_x=\theta g(x/L)/\Gamma_L\), the
critical window excluded from the independent-free-block local-pressure
approximation in FW24--FW31. Preserving the actual grid record has a
different outcome because its original intercell dependence is kept.

## 6. Physical source motion with one fixed observation

Fix \(b_0>1\), an anchor \(R\ge2\), a cell radius
\(2\le r\le\lfloor R\rfloor\), and finitely many real Schwartz
functions \(f_1,\ldots,f_m\). Put
\[
 L_t=Re^t,\quad 0\le t\le\log b_0,\qquad
 w_{i,t}(x)=\Gamma_{L_t}^{-1}f_i(x/L_t),\qquad
 h_{t,\theta}=\sum_i\theta_iw_{i,t}.
 \tag{RE26}
\]
The grid is fixed throughout this interval. The full-grid statistic is
one permitted observation. A smaller, still parameter-independent
observation is the continuous predictor path
\[
 T_{R,r}=\bigl(t\mapsto(P_rX_{L_t}(f_i))_{i=1}^m\bigr).
 \tag{RE27}
\]
It is a random element of the separable space
\(C([0,\log b_0],\mathbb R^m)\). Each path is continuously
differentiable: at fixed \(R\), the sampled sources and their source
derivatives converge in \(\ell^1\), uniformly on the compact interval,
and \(P_r\) is a contraction for bounded variables. Evaluations on a
countable dense set generate this path record. Its derivative is an
observed limit of difference quotients. The observation and its
zero-field reconstruction kernel do not change with \(t\) or \(\theta\).

Let \(\mathcal Df(y)=-y\cdot\nabla f(y)\) and
\(k_L=\partial_{\log L}\log\Gamma_L\). The actual derivative is
\[
 \partial_t w_{i,t}(x)=\Gamma_{L_t}^{-1}
          [\mathcal D f_i(x/L_t)-k_{L_t}f_i(x/L_t)].
 \tag{RE28}
\]
Here \(|k_L|\le C_\psi\) follows directly by differentiating the
reference variance, then using covariance Cauchy--Schwarz and the
original signed-source variance envelope for \(\mathcal D\psi\).
Together with RE22 and the sampled square sums, this proves
\[
 \sup_{t,i}\bigl(\|w_{i,t}\|_2+\|\partial_t w_{i,t}\|_2\bigr)
       \le C_{b_0,f,\psi}\chi_{\lfloor R\rfloor}^{-1/2}.
 \tag{RE29}
\]
In particular, with \(q=\chi_r/\chi_{\lfloor R\rfloor}\),
\[
 \begin{split}
 B_r(h_{t,\theta})&\le Cq|\theta|^2,\\
 B_r(h_{t,\theta}-h_{s,\eta})
 &\le Cq\bigl[|\theta-\eta|
                   +\min\{|\theta|,|\eta|\}|t-s|\bigr]^2.
 \end{split}
 \tag{RE30}
\]
For the minimum, use the two decompositions of the difference and
integrate RE29 along the interval. All constants are independent of
the real anchor \(R\), of the integer \(r\), and of the endpoints.

Apply RE8 to the full grid, or RE14--RE15 to the fixed path record.
Writing \(\pi_{t,\theta}^T\) for the latter's actual law gives
\[
 \boxed{\begin{split}
 0&\le D(\mu_{h_{t,\theta}}\Vert\mu_{h_{s,\eta}})
        -D(\pi_{t,\theta}^T\Vert\pi_{s,\eta}^T)\\
 &\le Cq(1+CqA^2)
        \bigl[|\theta-\eta|
                   +\min\{|\theta|,|\eta|\}|t-s|\bigr]^2,
 \qquad |\theta|,|\eta|\le A.
 \end{split}}
 \tag{RE31}
\]
For the full grid the factor \(1+CqA^2\) can be omitted. In particular,
at fixed \(\theta\) the lost relative entropy is
\(O_A(q|\theta|^2|t-s|^2)\), even for arbitrarily close physical
scales. There is no separate endpoint error hiding this square.

The full Fisher matrix of the parameter \((t,\theta)\) is computed
from the centered score with source direction
\(v=\sum_i[\dot\theta_iw_{i,t}
             +\theta_i\partial_tw_{i,t}\dot t]\).
Conditional total variance and RE15 prove the directional bound
\[
 \boxed{
 0\le (I^{\mathrm{full}}-I^T)[(\dot t,\dot\theta)]
 \le Cq(1+Cq|\theta|^2)
                   (|\dot\theta|+|\theta||\dot t|)^2.
 }
 \tag{RE32}
\]
This includes mixed physical and magnetic scores. It is a preservation
of the actual information metric, not a claim that this metric tends
to zero. Even a scale-invariant field can assign a nonzero variance
to the difference of two dilated probes on the same probability space.

## 7. The true entropy derivative also transfers

Let \(h=h(t)\) be a continuously differentiable \(\ell^1\) source
path and keep one observation \(U\) fixed. Suppose that \(U\) is
either the full grid or a source-predictor record containing
\(P_rS_{h(t)}\) and \(P_rS_{\dot h(t)}\). Set
\[
 H(t)=D(\mu_{h(t)}\Vert\mu_0),\qquad
 H_U(t)=D(\pi_{h(t)}^U\Vert\pi_0^U),\qquad
 K_U(h)=\log E_0[e^{S_h}\mid U].
\]
All derivatives below are physical derivatives of these fixed
observations. Direct differentiation gives
\[
 H'=\operatorname{Cov}_{\mu_h}(S_h,S_{\dot h}),\qquad
 H_U'=\operatorname{Cov}_{\pi_h^U}
       (K_U(h),E_{\mu_h}[S_{\dot h}\mid U]).
 \tag{RE33}
\]
Define the true conditional source entropy
\[
 J_U(h)=E_{\mu_h}[S_h\mid U]-K_U(h)
       =D(\mu_h(\cdot\mid U)\Vert\mu_0(\cdot\mid U))\ge0.
\]
The conditional covariance decomposition yields the exact difference
\[
 \boxed{\begin{split}
 (H-H_U)'={}&E_{\pi_h^U}
       \operatorname{Cov}_{\mu_h}(S_h,S_{\dot h}\mid U)\\
 &+\operatorname{Cov}_{\pi_h^U}
       (J_U(h),E_{\mu_h}[S_{\dot h}\mid U]).
 \end{split}}
 \tag{RE34}
\]
The second covariance is indispensable; a conditional variance bound
alone does not identify the physical entropy derivative.

Write \(a=B_r(h)\), \(d=B_r(\dot h)\), and
\(V=\operatorname{Var}_{\mu_h}(S_{\dot h})\).
For the full grid, RE7 gives \(0\le J_r(h)\le a/2\).
For a predictor record, RE15 integrated along \(sh\) gives the
pointwise bound
\[
 0\le J_U(h)\le\int_0^1s\,a(1+s^2a)\,ds
       =a/2+a^2/4.
\]
Use conditional covariance Cauchy--Schwarz in the first term of RE34.
In the second use that a variable in \([0,M]\) has standard deviation
at most \(M/2\), and that conditional expectation does not increase
variance. This proves
\[
 \boxed{\begin{array}{ll}
 U=\mathcal F_r:
 &|(H-H_U)'|\le\sqrt{ad}+(a/4)\sqrt V,\\[2mm]
 U\text{ a predictor record}:
 &|(H-H_U)'|\le(1+a)\sqrt{ad}
                  +(a/4+a^2/8)\sqrt V.
 \end{array}}
 \tag{RE35}
\]
For RE26 at a fixed \(\theta\), RE29--RE30 give
\(a,d\le Cq|\theta|^2\). The original signed-source covariance
envelope, valid also at every real source tilt by RE3's full-volume
passage, gives \(V\le C|\theta|^2\). Thus
\[
 \boxed{
 \sup_{0\le t\le\log b_0}
       |\partial_t(H-H_{T_{R,r}})(t)|
       \le C_A q|\theta|^2,\qquad |\theta|\le A.
 }
 \tag{RE36}
\]
The comparison is directly with the true tilted predictor-record law.
Neither a conditional Gaussian replacement nor a nonnegative-field GHS
assertion for a random boundary appears in its proof.

For example, cover the logarithmic scale axis by fixed-ratio intervals
with \(R_j=b_0^jR_0\), and choose
\(r_j\le R_j^{2/3-\delta}\). The record is fixed separately on each
interval. RE36 has an absolutely summable integrated error, since
\(q_j\le C R_j^{-2\delta}\). At a common interval endpoint the two
retained entropies differ by at most \(C_A(q_j+q_{j+1})|\theta|^2\),
using RE17--RE19. Those jumps are summable too. No derivative of the
integer-valued schedule \(r_j\) is taken. This transfers an eventual
absolute-integrability estimate for the retained physical entropy drift
to the full experiment, but does not prove that retained estimate.

## 8. Nested information budget and actual intergrid transport

If \(r\mid s\), then \(\mathcal F_s\subset\mathcal F_r\). For an
arbitrarily long finite nested sequence
\(1=r_0\mid r_1\mid\cdots\mid r_J\), put
\(\pi_h^{r_0}=\mu_h\). The entropy chain rule gives
\[
 \boxed{\begin{split}
 \sum_{j=1}^J\bigl[
   D(\pi_h^{r_{j-1}}\Vert\pi_k^{r_{j-1}})
       -D(\pi_h^{r_j}\Vert\pi_k^{r_j})\bigr]
 &=D(\mu_h\Vert\mu_k)-D(\pi_h^{r_J}\Vert\pi_k^{r_J})\\
 &\le\tfrac12B_{r_J}(h-k).
 \end{split}}
 \tag{RE37}
\]
Every summand is nonnegative. The Fisher information losses likewise
sum to the single positive semidefinite difference in RE10 at radius
\(r_J\). No independence between innovations and no factor \(J\)
are used.

For two arbitrary grid radii \(r,s\), let
\(K_{r\to s}^0\) be the original zero-field conditional law of the
\(s\)-grid given the \(r\)-grid. This is one fixed Markov kernel.
By restricting the full-grid reconstruction in RE16 to the \(s\)-grid
and applying relative-entropy data processing in both directions,
\[
 \boxed{
 D(\pi_h^s\Vert K_{r\to s}^0\pi_h^r),\quad
 D(K_{r\to s}^0\pi_h^r\Vert\pi_h^s)
       \le\tfrac12 B_r(h).
 }
 \tag{RE38}
\]
Thus actual magnetic grid laws at unrelated radii have a
parameter-independent approximate transport. The input is the actual
source at one physical scale. RE38 does not replace that source by its
dilation at another physical scale. For unrelated multi-step transports
only ordinary accumulated bounds follow; the no-loss-per-level statement
RE37 concerns the specified nested observations.

## 9. A native obstruction to exact predictor sufficiency

The word "approximate" is necessary even for a scalar nonlinear
predictor. Take two widely separated sites \(x,z\in(2\mathbb Z+1)^3\)
whose six-neighbor sets are disjoint, and use the actual spacing-two
grid. Set
\[
 m_1=\tanh(2\beta_c),\qquad m_2=\tanh(4\beta_c),\qquad
 X=m_2\sigma_x+m_1\sigma_z,
 \qquad T=P_2X.
\]
Choose grid patterns making the two neighbor sums respectively
\((2,-4)\), or \((-2,4)\). Each event has strictly positive
probability by the original finite-energy bound. On both events \(T=0\).
The two hidden spins are conditionally independent. In the first event
their means are \((m_1,-m_2)\), so their conditional source has third
cumulant
\[
 -2m_1m_2(m_2^2-m_1^2)\ne0.
 \tag{RE39}
\]
In the second event the source distribution is its reflection. The
conditional source generating functions consequently differ for all
sufficiently small nonzero real source strengths. Their values depend
only on the displayed local boundary sums, so these are two positive
parts of the same atom \(T=0\).

The true magnetic likelihood of the full grid is therefore not a
function of \(T\) alone in this original-model example. The source is
finite, at the prescribed \(\beta_c\), with unchanged nearest-neighbor
edges. This is not a comparison law or a non-Ising counterexample.
It explains why the conditional mixture term in RE12 and the finite
error in RE19 cannot be dropped. Scaling the source down scales that
error; it does not make exact finite-scale sufficiency true.

## 10. A linear statistic from a joint Laplace residual bound

This section records root's contribution, independently checked by
retained07, with its proof included. The originating
[contribution](../msg/root-linear-experiment-contribution-batch-07.md)
keeps the derivation and contributor roles separately traceable.
It gives an alternative to the nonlinear conditional mean when a
deterministic linear grid approximation has a joint Laplace bound.

### 10.1 General concentration transfer

On a standard Borel probability space let \(X,Z\in\mathbb R^m\)
be centered and let the observation \(U\), taking values in a standard
Borel record space, make \(Z\) measurable.
The observation can be \(Z\) itself or a larger fixed record. Suppose
the actual joint bounds are
\[
 E_0e^{v\cdot X}\le e^{v^{\mathsf T}Vv/2},\qquad
 E_0e^{v\cdot(X-Z)}\le e^{v^{\mathsf T}Ev/2},
 \qquad v\in\mathbb R^m,
 \tag{RE40}
\]
where \(V,E\) are finite positive semidefinite matrices. Define
\(\mu_\theta\propto e^{\theta\cdot X}\mu_0\), and let
\(\pi_\theta^U\) be its actual \(U\)-marginal. No conditional
subgaussian bound or independence is assumed in RE40.

Write \(M=E_0[X\mid U]\), \(R=X-Z\), and
\(\rho=X-M=R-E_0[R\mid U]\). Jensen bounds the Laplace transform of
\(M\) by the first bound in RE40. Cauchy--Schwarz and conditional
Jensen give the global bound
\[
 E_0e^{v\cdot\rho}
 \le\{E_0e^{2v\cdot R}E_0e^{-2v\cdot E_0[R\mid U]}\}^{1/2}
 \le e^{2v^{\mathsf T}Ev}.
 \tag{RE41}
\]
For \(s\in\mathbb R^m\), conditional centering makes
\(a_s(U)=E_0[e^{s\cdot\rho}\mid U]\ge1\). The conditional law
under \(\mu_s\) is tilted by \(e^{s\cdot\rho}/a_s\). Thus
\[
 \operatorname{Var}_{\mu_s}(v\cdot X\mid U)
 \le E_0[(v\cdot\rho)^2e^{s\cdot\rho}\mid U].
\]
The density of \(\pi_\theta^U\) has numerator
\(e^{\theta\cdot M}a_\theta\) and denominator at least one.
Hölder with three equal exponents, then conditional Jensen, proves
\[
 \begin{split}
 E_{\pi_\theta^U}\operatorname{Var}_{\mu_s}(v\cdot X\mid U)
 \le{}&(E_0e^{3\theta\cdot M})^{1/3}
        (E_0e^{3\theta\cdot\rho})^{1/3}\\
 &\times(E_0(v\cdot\rho)^6e^{3s\cdot\rho})^{1/3}.
 \end{split}
 \tag{RE42}
\]
For a centered subgaussian scalar \(W\) with variance proxy \(b\),
the Chernoff tail gives
\(E|W|^{12}\le2(2b)^6\Gamma(7)=92160b^6\).
Apply Cauchy--Schwarz to the last expectation in RE42, and use the
proxy \(4E\) in RE41. With \(C_0=4(92160)^{1/6}\), the result is
\[
 \boxed{
 E_{\pi_\theta^U}\operatorname{Cov}_{\mu_s}(X\mid U)
 \preceq C_0
 e^{\frac32\theta^{\mathsf T}V\theta
       +6\theta^{\mathsf T}E\theta+12s^{\mathsf T}Es}\,E.
 }
 \tag{RE43}
\]
For example, the last factor in RE42 is bounded by
\(4(92160)^{1/6}(v^{\mathsf T}Ev)e^{12s^{\mathsf T}Es}\);
the first two factors supply the remaining exponents. A zero quadratic
direction of \(E\) makes \(v\cdot\rho=0\), so singular matrices
cause no exception.

The outer marginal parameter \(\theta\) and the inner conditional
parameter \(s\) are distinct in RE43. This distinction pays for the
conditional entropy interpolation; replacing one by the other would
not prove the result. At each compact real parameter set, RE40--RE41
also justify differentiation and conditional exponential integrability.
One can first choose countably many parameter boxes and dominate by
\(e^{C\sum_i|X_i|}\); conditional dominated convergence then gives
the required derivatives on a common full-measure set.

The exact Fisher decomposition and conditional entropy Taylor formula
used earlier now imply
\[
 \boxed{\begin{split}
 0\preceq I^{\mathrm{full}}(\theta)-I^U(\theta)
 &\preceq C_0e^{\frac32\theta^{\mathsf T}V\theta
                         +18\theta^{\mathsf T}E\theta}E,\\
 0\le D(\mu_\theta\Vert\mu_\eta)
      -D(\pi_\theta^U\Vert\pi_\eta^U)
 &\le\frac{C_0}{2}
 e^{\frac32\theta^{\mathsf T}V\theta+6\theta^{\mathsf T}E\theta
       +12\max\{\theta^{\mathsf T}E\theta,\eta^{\mathsf T}E\eta\}}
       (\theta-\eta)^{\mathsf T}E(\theta-\eta).
 \end{split}}
 \tag{RE44}
\]
All conditional Hessians in the interpolation are averaged against
\(\pi_\theta^U\), and RE43 covers exactly those averages. Positivity
permits the expectation and interpolation integral to be exchanged.

Finally, use the one kernel \(K_0(U,d\omega)=\mu_0(d\omega\mid U)\)
and put \(\widehat\mu_\theta=K_0\pi_\theta^U\). The forward
divergence is \(E_{\pi_\theta^U}D(K_\theta\Vert K_0)\); the reverse
is \(E_{\pi_\theta^U}D(K_0\Vert K_\theta)\). The external marginal
is \(\pi_\theta^U\) in both expressions. Their two Taylor integrals
and RE43 give
\[
 \boxed{
 D(\mu_\theta\Vert\widehat\mu_\theta),\quad
 D(\widehat\mu_\theta\Vert\mu_\theta)
 \le\frac{C_0}{2}
   e^{\frac32\theta^{\mathsf T}V\theta+18\theta^{\mathsf T}E\theta}
   \theta^{\mathsf T}E\theta.
 }
 \tag{RE45}
\]
This proves reconstruction from a linear statistic whenever RE40 is
available. The argument does not identify that statistic with the
conditional mean in RE11.

### 10.2 Interface with the original harmonic-grid construction

The companion [harmonic-grid proof](harmonic-grid-response-batch-07.md)
supplies an original operator \(\mathcal R_r\) mapping source coefficients to coefficients
supported on the retained grid. With
\(X_i=S_{a_i}\) and \(Z_i=S_{\mathcal R_ra_i}\), its required input
to RE40 is the exact Dirichlet energy matrix
\[
 E_{ij}=\beta_c^{-1}
    \langle (a_i)_{\Sigma_r^c},
          \mathscr L_r^{-1}(a_j)_{\Sigma_r^c}\rangle,
 \qquad \mathscr L=6I-\mathrm{Adj}.
 \tag{RE46}
\]
Here \(\mathscr L_r\) is the direct sum of the principal Dirichlet
matrices on the cells, with diagonal six also at their inner boundary.
The companion's Gaussian domination inequality HG4 is applied to
\(u=\mathscr L_r^{-1}a_I\), extended by zero to the grid. Its
residual is exactly \(S_{a-\mathcal R_ra}=S_{\mathscr Lu}\), with
all boundary flux terms retained. Applying that scalar inequality to
every real linear combination of the \(a_i\) gives RE46 as a full
joint bound, without any independence of the errors.

**Dependency checkpoint.** The complete companion proof was read at
744 LF / 28790 bytes, SHA256
`7e13f9de9d5c812839d3dd5d00f2bb674391c76193a29b2e370cddbd619085e8`.
This covers its finite Gaussian domination argument, critical uniqueness
passage from even tori to the specified free state, Dirichlet convention,
and \(\ell^1\) extension. The successor 757 LF / 29574 bytes, SHA256
`59300521032efda1724b86deb014a53e0814d13968abc3a29ba15ed34766bb61`,
corrects HG28's proof reference to HG12 and makes HG33's logarithmic
cocycle and two-endpoint small-error hypotheses explicit. Those revised
passages were read directly; none changes RE46's adopted premise.
Its complete nonauthor review is a separate publication gate and was
pending at this proof's initial freeze.
RE40--RE45 are proved independently of that predecessor. The final
publication record must identify both full reviews; the application
cannot be certified by the present algebra alone.

Once that stated input is paid, the Dirichlet Poincaré bound gives
\(\|E\|\le C_f r^2/\chi_{\lfloor L\rfloor}\) for normalized
Schwartz probes, and the original signed-source Laplace envelope gives
\(V\preceq C_fI\). RE44--RE45 then prove that a finite-dimensional
**linear** statistic of the original grid preserves the whole bounded
magnetic experiment whenever \(r^2/\chi_{\lfloor L\rfloor}\to0\).
The nonlinear theorem RE14 instead has the possibly sharper
\(\chi_r/\chi_{\lfloor L\rfloor}\) budget and an all-real polynomial
parameter bound.

For two physical scales in RE26's fixed-ratio interval, linearity of
\(\mathcal R_r\), the same Dirichlet bound applied to the difference
of the two source arrays, and RE29 preserve the square
\(|t-s|^2\) in RE44. One may observe the entire linear source path
on that fixed grid; the more general observation \(U\) in RE40--RE45
then contains both endpoints and the required source derivatives.
No unbounded scale-ratio or new fixed-amplitude conclusion follows.

## 11. Source scope and remaining estimate

The root AGENTS.md, this unit's ENTRY.md, input/problem.md, and
input/README.md were read completely. AGENTS2.md was not read.
Only this unit's new manuscript is modified by this branch. No old
mathematical checker was rerun, and no mathematical program is needed
for the displayed analytic identities.

Directly read predecessor material:

- [amplitude-mechanism.md](amplitude-mechanism.md), complete proof:
  the actual grid DLR factorization, signed-source Schur bound,
  conditional subgaussian inequality, real-scale normalizer comparison,
  source envelope, and the distinction between grid and physical scales.
  RE8--RE20 upgrade this input to the complete magnetic experiment.
- [physical-source-drift-batch-05.md](physical-source-drift-batch-05.md),
  complete proof: the genuine and Gaussian-comparison grid laws,
  the annealed magnetic derivative transfer, and the exact physical
  entropy derivative. RE33--RE36 use the true marginal of a fixed
  record; they do not identify it with that earlier Gaussian comparison.
- [field-weighted-cut-batch-06.md](field-weighted-cut-batch-06.md),
  complete proof: the independent-free-block obstruction in the
  critical source window, and its inherited covariance bounds.
  No deleted-edge comparison is used to prove RE4 or RE12.
- [interface-gain-batch-06.md](interface-gain-batch-06.md), complete
  proof: nonlinear prediction versus full linear boundary projection,
  the actual spacing-two response, and the finite-energy convention.
  The new example RE39 uses its same local DLR formula but needs no
  cubic Gram or interface-energy conclusion.

The primary source for RE3 is Ding--Song--Sun,
[arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), model (1.1),
Corollary 1.3, and Remark 1.4. Its official PDF was directly read at
these statements and boundary conventions. The HTML request timed out;
the successful PDF extraction explicitly identifies version 3. Only the
finite covariance inequality is adopted; the full induction behind it
is a cited theorem, not newly independently re-proved here. Its
high-temperature mixing corollary is not used at criticality.

The harmonic-grid proof cited in Section 10 was read completely.
Only its HG4, HG6--HG12, and the normalized source budget are additional
premises of the linear-statistic application. The classical Gaussian
domination and critical-uniqueness sources were inspected by that proof's
authors and are assigned their separate review; this branch does not
claim a fresh full audit of those primary proofs.

The native susceptibility and source-envelope assertions in RE22 are
the already reviewed inputs of the preceding unit proofs. This branch
does not re-audit their entire ancestor chain or adopt the stronger
strict susceptibility refinement. The derivative bound in RE28--RE29
is derived here from the needed zero-field covariance envelope and the
fixed reference; it assumes no scaling exponent.

The information-theoretic chain rule, bounded-potential inequality,
Fisher decomposition, and reconstruction formulas are proved above
for this source family. No external statistical asymptotic theorem is
an additional premise. Search also returned the abstract of
arXiv:2609.08980 on even ferromagnets; that paper was not read or
adopted. No claim of literature novelty or exhaustive absence is made.

The following attempted upgrades remain unsupported:

1. The compressed predictor is not exactly sufficient: RE39 is an
   original-model obstruction. Replacing the tilted conditional mean
   by its zero-field value loses the mixture term in RE12.
2. Positive KL losses and the nested budget do not orient physical
   scale drift. They compare observations of the same experiment.
3. A bound on \(H-H_U\) alone cannot be differentiated; RE34--RE35
   separately pay the conditional entropy covariance.
4. A small conditional error does not show that the actual retained
   grid marginal is close to independent free cells. RE25 and the
   previously proved FW pressure loss concern precisely the surviving
   intercell information.
5. The fixed-ratio source-jet estimate has constants depending on that
   ratio. No unbounded-ratio comparison or hidden cancellation of the
   true \(\Gamma_L\) is asserted.

The remaining task is an actual estimate on the physical evolution of
the retained nonlinear source law, or on its signed pressure/entropy
response, that is integrable or otherwise selects a unique limit.
RE31--RE36 transfer such an estimate with controlled native errors;
they do not supply it. The complete pure-power, all-Schwartz-moment,
non-Gaussian, OS, and full finite-image Möbius problem remains open.
