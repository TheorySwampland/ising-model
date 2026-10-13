# PVU: positive Volterra undamping of the original Gram process

**Unit:** Ising 3.3.5. **Natural-batch candidate:** 70.
**Mathematical coauthors:** `/root` and `/root/batch59_adoption_resume`.
**Writing author:** `/root/batch59_adoption_resume`.
**Status:** completed author manuscript; **0 independent mathematical votes**.
CPD and CEA have actual author acceptance, bound in the accompanying source.
A fresh nonauthor review and actual author acceptance of this manuscript are pending.
The original three-dimensional critical non-Gaussian conformal scaling-limit
problem remains **OPEN**.

The continuous damping of CPD admits an exact positive Volterra expansion back
to the original undamped quantity. Its coefficients retain the original
once-Gram structure on one common observation path. A range of damped generating
functions has uniform supermartingale and insertion bounds. CEA then proves
that a uniform contraction for every individual supported record cannot close
this expansion, even with its spectral, mass and adaptation caps. No divergence
of the original once-Gram average is inferred.

## 1. Fixed original experiment, records and notation

Use exactly CP1–8: a fixed finite loopless ferromagnetic graph, finite couplings,
zero field and free boundary; full original source \(w\ge0\), all finite rates
\(q_i\ge0\), and \(qF\le w\), where \(F=Gw\). Every observed coordinate is
retained. The actual output and its innovation satisfy
\[
O_t=t s+B_t^{\rm raw},\quad s_i=\sqrt{q_i}\sigma_i,
\qquad dO_t=\mu(O_t)dt+dW_t,
\qquad \mathscr L=\tfrac12\Delta+\mu\cdot\nabla .                 \tag{VU1}
\]
The raw Brownian noise and the observation innovation \(W\) are not identified.
The posterior \(\mu(z)\), deleted posterior \(\mu_C(z)\),
\(d_C=\mu-\mu_C\), normalized ratio \(R_C\), mass \(M_C\), and fixed
zero-field deletion matrix \(B_C^0\) are exactly CP2–3.

Keep the original complete integer-current law \(Q_k\), active weights
\(f_k=\sqrt{q_k}F_k\), and single-Gram probability \(\Pi_0\) of CP4:
\[
\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g(C,D),\qquad
g(C,D)=\langle B_C^0,B_D^0\rangle_{HS}.                         \tag{VU2}
\]
Only physical component subsets are needed, so the supported record space is
finite. On its support, \(C,D\ni k\), \(q_k>0\), \(g(C,D)\ge q_k^2>0\),
and \(m=M_C+M_D\ge2q_k>0\). If there is no active root, no normalized
\(T_0\)-process is formed and the corresponding raw tensor is zero.
No individual integer-current label is reweighted or resampled here.

Fix a deterministic real \(p>1\). Throughout this manuscript its value remains
fixed. For a supported record \(U=(k,C,D)\), write
\[
\begin{gathered}
a=4p-1>3,\qquad \gamma=\frac{a-3}{a}=\frac{4(p-1)}{4p-1},\\
y_C(z)=|d_C(z)|^2,\quad b_C(z)=(a y_C(z)-M_C)_+,\quad
D_C(t)=\int_0^t b_C(O_v)\,dv,\\
B(z)=b_C(z)+b_D(z),\quad A_t=D_C(t)+D_D(t)=\int_0^t B(O_v)\,dv,\\
K(z)=R_C(z)^2R_D(z)^2,\quad K_t=K(O_t),\quad Z_t=K_t e^{-A_t},\\
Y=y_C+y_D,\quad h=d_C\cdot d_D,\quad m=M_C+M_D.
\end{gathered}                                                  \tag{VU3}
\]
Here \(B\) is a scalar rate, distinct from the matrix \(B_C^0\) and raw noise.
All records use the same original output. Unless a restart state is specified,
\(O_0=0\) and \(K_0=1\). Expectations conditional on U leave the actual
spin/output experiment unchanged because the original record is selected
independently before observation.

## 2. Exact conjugate semigroups and the paid killed representation

CP8 and Ito give, under the original observation law,
\[
\frac{dK_t}{K_t}=V(O_t)dt+\nu(O_t)\cdot dW_t,\qquad
V=-m+Y+4h,\quad \nu=-2(d_C+d_D)=\nabla\log K.                 \tag{VU4}
\]
In particular \(\mathscr L K/K=V\). This identity is pointwise in every finite
state z: it also follows by differentiating the finite normalized partition
functions and using their fixed signal squared norms. It is not an assertion
that K is an output density or a mean-one likelihood.

Let \(E_z\) mean the Markov observation diffusion VU1 started at any fixed
finite state z. This is the original posterior-state Markov continuation;
the selected component record and source remain fixed. For bounded measurable f,
define
\[
S_t f(z)=E_z\!\left[\frac{K(O_t)}{K(z)}f(O_t)\right],\qquad
T_t f(z)=E_z\!\left[\frac{K(O_t)}{K(z)}e^{-A_t}f(O_t)\right].   \tag{VU5}
\]
The accumulated integral in this restart begins at its own time zero. On an
actual continuation from time s it means the increment \(A_{s+t}-A_s\), not
erasure of a previously accumulated damping factor.

All coefficients used below are bounded for a fixed finite model. Indeed the
finite spin signals imply bounded means and covariances, hence globally
Lipschitz \(\mu,\mu_C,\nu\). Also \(y_C\le4q_\Sigma\), so B and V are bounded;
B is globally Lipschitz as a positive part of a smooth bounded function with
bounded derivative. These model-dependent bounds establish finite-time
legality only; none is asserted to be uniform across models.

For completeness, VU4 implies
\[
\frac{K(O_t)}{K(z)}
=\mathcal E\!\left(\int_0^t\nu(O_v)\cdot dW_v\right)
  \exp\!\left(\int_0^t V(O_v)\,dv\right).                     \tag{VU6}
\]
The stochastic exponential is a true martingale on every fixed finite horizon:
bounded \(\nu\) gives the finite exponential-square-integrability criterion.
Finite-horizon Girsanov therefore represents S and T by the diffusion with drift
\[
\widehat\mu=\mu+\nu=2\mu_C+2\mu_D-3\mu,
\qquad
\mathscr A=\tfrac12\Delta+\widehat\mu\cdot\nabla+V,
\qquad T:\ \mathscr A-B=\tfrac12\Delta+\widehat\mu\cdot\nabla-\kappa,
\quad\kappa=B-V.                                               \tag{VU7}
\]
The bounded globally Lipschitz drift defines a nonexplosive Markov diffusion.
Thus the weighted expectations in VU5 are genuine semigroups, and their
Feynman–Kac descriptions follow directly from VU6. The tilted diffusion is
only a representation of these exact original weighted expectations. It does
not replace the actual output law in any original Gram or current average.

The same elementary inequality as CP10 gives
\[
B+m\ge aY,\qquad 4h\le2Y,\qquad
\kappa=B+m-Y-4h\ge B+m-3Y\ge\gamma(m+B).                     \tag{VU8}
\]
Hence T is positive and sub-Markov, and, for every z and t,
\[
0\le T_t1(z)\le e^{-\gamma mt},\qquad
S_t1(z)\le e^{\|V_+\|_\infty t}.                              \tag{VU9}
\]
To see the total insertion bound without a hidden time cutoff, use the tilted
diffusion and the pathwise identity
\(\int_0^t e^{-\int_0^s\kappa} \kappa(O_s)ds=1-e^{-\int_0^t\kappa}\).
Tonelli and VU8 give
\[
\gamma\int_0^t T_s(m+B)(z)ds\le1-T_t1(z)\le1,
\qquad \int_0^\infty T_s(m+B)(z)ds\le\gamma^{-1}.              \tag{VU10}
\]
The last step is monotone convergence, and the bound is uniform in z, the
supported record and the finite model. No uniform q-sum fee enters VU10.

## 3. A positive Volterra expansion with a genuine remainder bound

Put \(u(t,z)=S_t1(z)\), \(v(t,z)=T_t1(z)\), and for nonnegative functions F set
\[
(\mathcal R F)(t,z)=\int_0^t T_s[B\,F(t-s,\cdot)](z)ds.
\tag{VU11}
\]
The original-path identity \(1=e^{-A_t}+\int_0^t e^{-A_s}B(O_s)ds\),
multiplied by \(K(O_t)/K(z)\), and the Markov property at s prove exactly
\[
u=v+\mathcal R u.                                              \tag{VU12}
\]
This is the bounded-potential Duhamel identity proved on the original law,
with the future ratio retained. It does not bound that ratio by one.

Define \(q_0=v\) and \(q_n=\mathcal R q_{n-1}\) for n>=1. If
\(B_* =\|B\|_\infty\), sub-Markovness yields, for 0<=t<=T,
\[
0\le q_n(t,z)\le\frac{(B_*t)^n}{n!},\qquad
0\le u(t,z)-\sum_{n=0}^N q_n(t,z)
\le e^{\|V_+\|_\infty T}\frac{(B_*T)^{N+1}}{(N+1)!}.          \tag{VU13}
\]
For the second inequality, iterate VU12 to leave \(\mathcal R^{N+1}u\),
use VU9, and integrate the ordered time simplex. In each fixed finite model
the remainder tends to zero uniformly for t<=T and all z. The factorial bound
uses the finite B-star and is not a model-uniform undamped estimate.

More precisely, repeated Markov conditioning and the same time simplex give
\[
q_n(t,z)=E_z\!\left[\frac{K(O_t)}{K(z)}e^{-A_t}\frac{A_t^n}{n!}\right],
\qquad u(t,z)=\sum_{n=0}^\infty q_n(t,z).                       \tag{VU14}
\]
For a fixed path, its n insertions multiply to B at n ordered times. Their
integral is \((\int_0^tB)^n/n!\), including repeated times only on a
Lebesgue-null boundary. This also proves VU14 directly by the positive
exponential series; no independent output copy appears.

## 4. Every coefficient retains the original common-path Gram structure

In sections 4–5, z is a scalar generating parameter. It is distinct from the
vector restart-state argument z of sections 2–3 (used again in VU26).

At the original initial state zero define the random coefficients and their
ordinary observation expectations separately:
\[
g_n(t)=E_{\Pi_0}\!\left[K_t e^{-A_t}\frac{A_t^n}{n!}\right],
\qquad \Theta_n(t)=E g_n(t)=E_{\Pi_0}q_n(t,0).                 \tag{VU15}
\]
For every finite t, all coefficients are nonnegative. Tonelli and the finite
record space yield the two distinct identities
\[
\mathcal U(t):=E_{\Pi_0}K_t=\sum_{n=0}^\infty g_n(t)
\quad\hbox{pathwise},\qquad
E\mathcal U(t)=\sum_{n=0}^\infty\Theta_n(t),
\quad E[\mathcal U(t)-\mathcal G_p(t)]=\sum_{n\ge1}\Theta_n(t).  \tag{VU16}
\]
Here g0 is CPD's random regularized Gram scalar, whereas Theta0 is its
observation expectation. An annealed sum is not identified with a random path.

For integers l>=0 put
\[
V_{k,l}(t)=E_{Q_k}\!\left[
R_C(O_t)^2 e^{-D_C(t)}\frac{D_C(t)^l}{l!}\,B_C^0\right].
\]
The binomial convolution for \(A_t=D_C(t)+D_D(t)\) gives exactly
\[
g_n(t)=\frac4{T_0}\sum_k f_k^2\sum_{l=0}^n
 \langle V_{k,l}(t),V_{k,n-l}(t)\rangle_{HS}.                  \tag{VU17}
\]
Each inner product is nonnegative: expand the two finite Qk sums and use
the nonnegative factors and the original same-root \(g(C,D)>0\) on support.
No positive-semidefiniteness of \(B_C^0\) is needed. The single original Gram
factor is exactly the one in VU2, not a new probability weight.

For 0<=z<=1, the pathwise generating function is
\[
\begin{split}
\mathcal G_p(z,t)&:=\sum_{n=0}^\infty z^n g_n(t)
=E_{\Pi_0}[K_t e^{-(1-z)A_t}]\\
&=\frac4{T_0}\sum_k f_k^2
\left\|E_{Q_k}[R_C(O_t)^2 e^{-(1-z)D_C(t)} B_C^0]\right\|_{HS}^2.
\end{split}                                                   \tag{VU18}
\]
All pathwise series converge because the physical record set is finite and
each DC is finite. Thus \(\mathcal G_p(0,t)=\mathcal G_p(t)\) of CPD and
\(\mathcal G_p(1,t)=\mathcal U(t)\), with unchanged source, q, Qk and T0.

## 5. A controlled interval of generating functions

Fix now \(0\le z\le\gamma\), set \(\lambda=1-z\) and
\(r_z=(1+a\lambda)/4=p-az/4\). Then \(1\le r_z\le p\).
For a pair let \(X_z(t)=K_t e^{-\lambda A_t}\). Its exact power drift is CP9
with bC+bD replaced by lambda B:
\[
\frac{\operatorname{drift}(dX_z^r)}{rX_z^r}
=-m+(2r-1)Y+4r h-\lambda B
\le-m+(4r-1)Y-\lambda B.                                    \tag{VU19}
\]
For every M,y>=0 the defining choice of rz gives
\[
M-a(1-z)y+(1-z)(ay-M)_+\ge zM.                               \tag{VU20}
\]
When ay<=M the left side is minimized at ay=M; when ay>=M it equals zM.
Apply this separately to C and D in VU19. The nonnegative local
supermartingale \(e^{r_z zmt}X_z(t)^{r_z}\) is therefore a true
supermartingale by localization and conditional Fatou. In particular,
\[
E[X_z(t)^{r_z}\mid\mathscr F_s]
\le e^{-r_z zm(t-s)}X_z(s)^{r_z}\quad(0\le s\le t<\infty).
\tag{VU21}
\]
Conditional Minkowski on the original finite deterministic Pi0 weights then
gives \(E[\mathcal G_p(z,t)^{r_z}\mid\mathscr F_s]^{1/r_z}
\le\mathcal G_p(z,s)\). Thus \(\mathcal G_p(z,t)^{r_z}\) is a genuine
continuous nonnegative supermartingale, including the endpoint rz=1.
The usual conditional bounded-stopping-time inequality follows by optional
sampling. This step uses a conditional norm inequality, not a reversed Jensen
inequality or output-dependent record weights.

For the first power there is a stronger useful scalar bound, throughout the
same z interval:
\[
M-3y+(1-z)(ay-M)_+
\ge\gamma M+(\gamma-z)(ay-M)_+.                              \tag{VU22}
\]
Indeed subtract the right side: the result is
\((3/a)[M+(ay-M)_+]-3y\ge0\).
Write \(\mathcal H_1(z,t)=E_{\Pi_0}[m X_z(t)]\) and
\(\mathcal B_0(z,t)=E_{\Pi_0}[B(O_t)X_z(t)]\).
The drift bound and a finite pair sum show that
\[
\mathcal G_p(z,t)+\int_0^t
[\gamma\mathcal H_1(z,v)+(\gamma-z)\mathcal B_0(z,v)]dv
\quad\hbox{is a true nonnegative supermartingale}.             \tag{VU23}
\]
Both summands are nonnegative; localization and conditional Fatou again
justify true supermartingality. Its initial value is one. Consequently at every
finite T its expected terminal value plus these expected integrals is at most
one, with the corresponding conditional inequality between bounded stopping
times. At z=gamma the damping-rate coefficient is zero, not positive.

In particular Tonelli at this endpoint proves the uniform weighted-series bound
\[
\sum_{n=0}^\infty\gamma^n\Theta_n(t)=E\mathcal G_p(\gamma,t)\le1.
\tag{VU24}
\]
Since gamma<1, this does not bound the unweighted sum in VU16. Although gamma
tends to one as p increases, bC, DC, every gn and every Thetan also depend on p.
Taking p to infinity in VU24 while freezing its coefficients would change the
identity and is not licensed by this argument.

## 6. Conditional amplification defeats a uniform per-record closure

CEA's accepted finite theorem supplies the following precise input. For every
previously fixed t>0 and L>=0 there is a finite connected tree with all edge
couplings and all observation rates strictly positive, original source w=1,
qF<=w, complete covariance norm rho<=3/4, and a supported original diagonal
pair U=(k,C,C) with 0<m<=1/3, for which \(E[K_t\mid U]>L+1\).
Its root rate is 1/12, and a positive original ordered two-port label exists.
Only this deterministic-time likelihood amplification is needed here; no
stopping-time density or new two-port estimate is used.

Apply any one fixed p>1 damping VU3 to that same experiment and record.
VU9 gives \(E[Z_t\mid U]\le1\), and the original-path identity yields
\[
E\!\left[\int_0^t Z_v B(O_v)\frac{K_t}{K_v}\,dv\,\middle|\,U\right]
=E[K_t-Z_t\mid U]>L,
\qquad
E\!\left[\int_0^\infty Z_v B(O_v)\,dv\,\middle|\,U\right]
\le\gamma^{-1}.                                               \tag{VU25}
\]
The first equality holds pathwise before expectation: the integrand is
\(K_t e^{-A_v}B(O_v)\). Its integral is \(K_t(1-e^{-A_t})\).
All quantities are nonnegative, so Tonelli is valid, and K is strictly positive.
At p=2 the paid fee is at most 7/4, while the insertion with its genuine future
ratio can exceed every prescribed L. This holds at every previously fixed
positive time, however small; the finite model may depend on that time and L.

There is also an exact functional-analytic obstruction to one common proposed
closing step. On bounded measurable functions of (t,z) in [0,T] times the
finite-dimensional state space, give R the uniform norm. Positivity implies
\[
\|\mathcal R\|_{\infty\to\infty}
=\sup_{t\le T,z}\int_0^tT_sB(z)ds\le\gamma^{-1}.               \tag{VU26}
\]
If this norm were at most some eta<1 uniformly over all supported records in
the CEA-capped finite class, VU12, VU9 and the finiteness of each model's
\(\|u\|_\infty\) on [0,T] would imply
\(\|u\|_\infty\le1+\eta\|u\|_\infty\), hence
\(u(T,0)\le(1-\eta)^{-1}\) in that entire class. This contradicts CEA.
Equivalently, for every fixed T>0 and p>1 the supremum of the operator norms
over that class is at least one and at most gamma-inverse. No assertion that
every individual model's norm exceeds one is made.

## 7. What the new interface leaves open

The original average keeps the genuine probabilities Pi0. A supported record
used by CEA can be extremely rare; the construction supplies no lower bound
on its original weight. Therefore VU25–26 rule out the specified universal
per-record closure, not a bound using the record rarity or the full average.
They do not show that \(E\mathcal U(t)\), its higher moments or a critical
three-dimensional lattice quantity diverges.

VU16–18 provide a concrete remaining target: control the unweighted positive
series after the original Pi0 average. For example, a bound
\(\Theta_n(t)\le C\eta^n\) with eta<1, uniform over the intended original
scales and times, would sum it. Such a bound is a sufficient target, not a
theorem here. The paid radius-gamma estimate VU24 and finite-model factorial
convergence VU13 do not provide it. The original undamped defect, positive-time
moving-Hessian and nonlinear costs, and full non-Gaussian conformal scaling
limit remain unpaid and OPEN.

Root proposed the positive Volterra representation, the conditional CEA
obstruction, and the common-path Gram coefficient/generating-function route.
The writing coauthor reconstructed the finite-horizon measure-change proof,
time-simplex formula and remainder, separated random coefficients from their
expectations, checked both scalar inequalities and conditional Minkowski,
and formulated the uniform operator-norm obstruction. Both are mathematical
authors and contribute zero independent votes. Old CPD/CEA votes remain with
their own manuscripts and do not count as a review of this one.

All mathematical arguments were made by hand. uv Python is reserved for
administrative text, JSON, paths, bytes and hashes. No mathematical program,
enumeration, simulation, CAS, old checker, AGENTS2 read or other-unit edit is
part of this formation. Actual dependency acceptance and reading depths are
recorded in the accompanying source, without pre-signing pending events.
