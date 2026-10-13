# CPD: component-predictable damping of the original Gram process

**Unit:** Ising 3.3.5. **Natural-batch candidate:** 69.
**Mathematical coauthors:** `/root` and `/root/resume_cdf_reception`.
**Writing author:** `/root/resume_cdf_reception`.
**Status:** new author manuscript; **0 independent mathematical votes**.
A fresh full nonauthor review and actual author acceptance are pending.
The original three-dimensional critical non-Gaussian conformal scaling-limit
problem remains **OPEN**.

An explicit continuous component damping preserves the exact original Gram
square on every finite observation path. Its p-th power is a true supermartingale,
so it has conditional restart and full-horizon maximal bounds. The same damping
pays a uniform total original component-mass and damping-rate fee. These are statements about
the displayed regularized process. Its nonnegative difference from the original
undamped process is kept exactly and remains unpaid.

## 1. Original finite experiment and fixed once-Gram weights

Use MCS's finite loopless ferromagnetic graph, finite couplings, free boundary
and zero-field spin prior. Preserve the original full source and all finite
rates, including all observed coordinates in source-free blocks:
\[
w\ge0,\quad G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad
q_i\ge0,\quad q_iF_i\le w_i,\quad s_i=\sqrt{q_i}\sigma_i.
\tag{CP1}
\]
Work in the usual completed right-continuous observation filtration \(\mathscr F_t\).
The one actual output, posterior means and innovation are
\[
O_t=t s+B_t^{\rm raw},\quad
\mu(z)=E_zs,\quad \mu_C(z)=\widetilde E_{z,V\setminus C}s,\quad
d_C(z)=\mu(z)-\mu_C(z),\quad
dO_t=\mu(O_t)dt+dW_t.
\tag{CP2}
\]
Here W is the actual innovation Brownian motion. It is not identified with the
raw noise. All components use this same output path and the original induced
complement prior, extended by zero on the deleted component.

For a component C set
\[
R_C(z)=\frac{\zeta_{V\setminus C}(z)}{\zeta_V(z)},\qquad
M_C=\sum_{i\in C}q_i,\qquad
B_C^0=\operatorname{Cov}_0(s)
      -\widetilde{\operatorname{Cov}}_{0,V\setminus C}(s).
\tag{CP3}
\]
The normalized partition ratios are strictly positive and R_C(0)=1. The matrix
in CP3 is the fixed original zero-field deletion matrix; it is not replaced
by a moving covariance and is not assumed positive semidefinite.

For each active root \(q_k>0,F_k>0\), retain the exact original complete current law
\[
Q_k(C)=\frac{\alpha_C^2}{F_k}\sum_xw_xW_{xk}(C),\qquad
\alpha_C=Z_{V\setminus C}(0)/Z_V(0),\qquad f_k=\sqrt{q_k}F_k.
\]
The two integer currents have source sets \((x\triangle k,\varnothing)\).
The full positive support, both physical marks, positive even counts and the
coincident physical root are retained. Raw zero channels are not normalized.
Define
\[
\begin{split}
g(C,D)&=\langle B_C^0,B_D^0\rangle_{HS},\\
T_0&=4\sum_{k:f_k>0}f_k^2\|E_{Q_k}B_C^0\|_{HS}^2,\\
\Pi_0(k,C,D)&=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g(C,D).
\end{split}
\tag{CP4}
\]
On every supported active pair, both components contain k, so
\(g(C,D)\ge q_k^2>0\), \(T_0>0\), and
\(m_{CD}:=M_C+M_D\ge2q_k>0\). MCS establishes that Pi0 is the original
probability law, with one Gram factor and all ordered indices and diagonals.
Its weights are deterministic and selected before any observation.

The possible triples (k,C,D) form a finite set: only physical component subsets
are needed, not an expansion into individual unbounded integer counts. We use
this finite record space throughout. If there is no active root, T0's normalized
law is not formed; the corresponding raw source tensor is zero. No normalized
process is claimed in that degenerate case.

## 2. A continuous component damping and an exact Gram square

Fix a deterministic real \(p>1\) and put \(a=4p-1\). For every component C set
\[
\begin{split}
y_C(t)&=\|d_C(O_t)\|^2,\\
b_C(t)&=(a y_C(t)-M_C)_+,\\
D_C(t)&=\int_0^t b_C(v)\,dv,\\
A_C(t)&=R_C(O_t)^2e^{-D_C(t)}.
\end{split}
\tag{CP5}
\]
The same component has the same damping in every pair and root in which it
occurs. The rate bC is continuous and adapted, hence predictable, and DC is
nonnegative absolutely continuous finite variation. For a fixed finite model,
\(|d_{C,i}|\le2\sqrt{q_i}\), so
\(y_C\le4q_\Sigma\), \(b_C\le4a q_\Sigma\), and DC is finite on every finite
interval. These bounds justify the finite process; their dimension-dependent
values are not the final uniform fee. No derivative of the positive part is
taken, and no local-time term is introduced.

For a supported pair define
\[
K_{CD}(t)=R_C(O_t)^2R_D(O_t)^2,\qquad
Z_{CD}(t)=K_{CD}(t)e^{-D_C(t)-D_D(t)}=A_C(t)A_D(t).
\tag{CP6}
\]
There is no killing indicator or path exit in these definitions. Define the
regularized original once-Gram scalar
\[
\begin{split}
\mathcal G_p(t)
&=E_{\Pi_0}Z_{CD}(t)\\
&=\frac4{T_0}\sum_k f_k^2
      \left\|E_{Q_k}[A_C(t)B_C^0]\right\|_{HS}^2.
\end{split}
\tag{CP7}
\]
This identity holds pathwise: insert the single original g in CP4, expand its
Hilbert–Schmidt inner product, and factor the two finite Qk sums. Component-only
damping is what permits this factorization. No independence under Pi0 or
between the two actual outputs is assumed; there is only one output.

On every finite path and finite t, all A and Z factors are strictly positive,
so \(\mathcal G_p(t)>0\). It is continuous and adapted, with
\(\mathcal G_p(0)=1\). This supplies no uniform lower bound or positive limit
as t tends to infinity. Original source, q, Qk, B0, T0 and the once-Gram weights
have not been changed.

## 3. Exact pair-power drift and scalar damping inequality

The only stochastic input is MCS7–10. In the actual output filtration,
\[
\frac{dR_C(O_t)}{R_C(O_t)}=-\frac{M_C}{2}dt-d_C(O_t)\cdot dW_t.
\tag{CP8}
\]
Fix a pair, write \(m=M_C+M_D\), \(Y=y_C+y_D\), and
\(h=d_C\cdot d_D\). For every real \(1\le r\le p\), the exact positive-power
Ito equation, with the finite-variation factor from CP6, is
\[
\frac{dZ_{CD}^r}{Z_{CD}^r}
=r[-m+(2r-1)Y+4r h-b_C-b_D]dt
       -2r(d_C+d_D)\cdot dW_t.
\tag{CP9}
\]
The cross term is retained on the common output; we only use \(2h\le Y\).

For every \(M\ge0,y\ge0\) and \(1\le r\le p\),
\[
M-(4r-1)y+(a y-M)_+
\ge\frac{4(p-r)}a [M+(a y-M)_+]
\ge\frac{4(p-r)}a M.
\tag{CP10}
\]
Indeed \(M+(ay-M)_+=\max(M,ay)\ge ay\). Subtracting \((4r-1)y\)
from this maximum is therefore at least
\([1-(4r-1)/a]\max(M,ay)\), which is the first right-hand side.
Equality in that first inequality holds throughout ay>=M. In particular the
mass-only inequality is sharp at y=M/a; at r=p the large-y branch is zero.

Applying CP10 separately to C and D gives the drift upper bound
\[
\frac{\operatorname{drift}(dZ_{CD}^r)}{Z_{CD}^r}
\le-\alpha_r(m+b_C+b_D)\,dt\le-\alpha_r m\,dt,\qquad
\alpha_r=\frac{4r(p-r)}{4p-1}\ge0.
\tag{CP11}
\]
Thus both \(e^{\alpha_r[mt+D_C(t)+D_D(t)]}Z_{CD}(t)^r\) and
\(e^{\alpha_r m t}Z_{CD}(t)^r\) are nonnegative continuous local
supermartingales and therefore true supermartingales. This implication follows
by localization and conditional Fatou; no uniform Novikov fee is charged.
In particular, for deterministic \(0\le s\le t<\infty\),
\[
E[Z_{CD}(t)^r\mid\mathscr F_s]
\le e^{-\alpha_r m(t-s)}Z_{CD}(s)^r.
\tag{CP12}
\]
Retaining the full compensator, nonnegative-supermartingale optional sampling
also gives, for bounded stopping times S<=T,
\[
E[e^{\alpha_r[m(T-S)+D_C(T)-D_C(S)+D_D(T)-D_D(S)]}
       Z_{CD}(T)^r\mid\mathscr F_S]
\le Z_{CD}(S)^r.
\tag{CP13}
\]
This is a conditional estimate on the existing path with its accumulated
damping. It does not reset DC, change the posterior or resample the current pair.

## 4. The p-th power of the whole original Gram scalar

At r=p, alpha_p=0. Conditional Minkowski on the finite, deterministic Pi0
weights and CP12 give
\[
\begin{split}
E[\mathcal G_p(t)^p\mid\mathscr F_s]^{1/p}
&\le\sum_{k,C,D}\Pi_0(k,C,D)
        E[Z_{CD}(t)^p\mid\mathscr F_s]^{1/p}\\
&\le\sum_{k,C,D}\Pi_0(k,C,D)Z_{CD}(s)
=\mathcal G_p(s).
\end{split}
\tag{CP14}
\]
The conditional triangle inequality follows, for example, from conditional
Holder applied to the finite sum; all terms have finite conditional p moment
by CP12. This is stronger than replacing the right side by
\(E_{\Pi_0}Z_{CD}(s)^p\). In particular,
\[
\mathcal G_p(t)^p\text{ is a true continuous nonnegative supermartingale},
\quad E\mathcal G_p(t)^p\le1,
\quad
E[\mathcal G_p(T)^p\mid\mathscr F_S]\le\mathcal G_p(S)^p
\tag{CP15}
\]
for bounded stopping times S<=T. Pi0 has not been turned into a posterior
weight depending on the output, and no matrix PSD assumption was used.

## 5. Conditional full-horizon maximum bounds

Let S be any bounded stopping time and u>0. The nonnegative supermartingale
CP15 and bounded optional sampling at the first subsequent level hit, followed
by increasing finite time horizons, give
\[
P\left(\sup_{t\ge S}\mathcal G_p(t)\ge u\,\middle|\,\mathscr F_S\right)
\le\min\left\{1,\frac{\mathcal G_p(S)^p}{u^p}\right\}.
\tag{CP16}
\]
For a precise boundary argument, first bound the event of a hit before S+N;
S+N is bounded. Continuity identifies a finite hit on any path that exceeds
the level. Let N increase to infinity. The non-strict supremum event is obtained
using lower positive levels increasing to u, so a level approached only at
infinite time causes no gap. The same proof works for positive
\(\mathscr F_S\)-measurable levels by conditional approximation.

For every real \(0<r<p\), integrate CP16 with the trivial bound one below
\(\mathcal G_p(S)\). Conditional layer-cake integration gives
\[
E\left[\left(\sup_{t\ge S}\mathcal G_p(t)\right)^r
          \middle|\mathscr F_S\right]
\le\frac{p}{p-r}\mathcal G_p(S)^r.
\tag{CP17}
\]
At S=0 this is the uniform full-horizon bound p/(p−r). The range in CP17
includes r below one; it is a consequence of the tail integral, separate from
the pair-power drift's range 1<=r<=p. Neither an r=p maximal moment nor an
original undamped-process maximal bound is asserted.

## 6. Paid total mass, damping-rate and score-energy fees

Put
\[
\gamma=\alpha_1=\frac{4(p-1)}{4p-1}>0,\qquad
\mathcal H_j(t)=E_{\Pi_0}[m_{CD}^{\,j}Z_{CD}(t)]
\quad(j=0,1,2,\ldots).
\qquad
\mathcal B_j(t)=E_{\Pi_0}[m_{CD}^{\,j}(b_C(t)+b_D(t))Z_{CD}(t)].
\tag{CP18}
\]
In particular H0=Gp. For each fixed finite model every Hj(0) is finite. No
model-uniform initial higher-mass moment is claimed here. CP11 at r=1 and
the finite deterministic pair sum show that
\[
\mathcal H_j(t)+\gamma\int_0^t
   [\mathcal H_{j+1}(v)+\mathcal B_j(v)]\,dv
\quad\text{is a nonnegative continuous local supermartingale,
hence a true supermartingale}.
\tag{CP19}
\]
Indeed its drift is nonpositive, its martingale part is the corresponding
finite sum, and both displayed summands are nonnegative. Therefore for bounded
stopping times S<=T,
\[
E\left[\mathcal H_j(T)+\gamma\int_S^T
   [\mathcal H_{j+1}(v)+\mathcal B_j(v)]\,dv
      \middle|\mathscr F_S\right]\le\mathcal H_j(S).
\tag{CP20}
\]
At j=0 and deterministic T, the exact initial value is one. In particular,
\[
E\mathcal G_p(T)+\gamma E\int_0^T
E_{\Pi_0}[(m_{CD}+b_C(t)+b_D(t))K_{CD}(t)e^{-D_C(t)-D_D(t)}]dt\le1,
\]
\[
\boxed{E\int_0^\infty E_{\Pi_0}
[(m_{CD}+b_C(t)+b_D(t))K_{CD}(t)e^{-D_C(t)-D_D(t)}]dt
\le\frac{4p-1}{4(p-1)}.}
\tag{CP21}
\]
The infinite-horizon statement follows by monotone convergence of the
nonnegative time integrals, not by asserting a uniform deterministic stopping
window. The mass-only and damping-rate-only fees follow by dropping the other
nonnegative term, but their sum already satisfies the one displayed fee.
Moreover \(m+b_C+b_D\ge a(y_C+y_D)\), so
\[
E\int_0^\infty E_{\Pi_0}[(y_C(t)+y_D(t))Z_{CD}(t)]dt
\le\frac1{4(p-1)}.
\]
At p=2 the combined mass-plus-damping-rate fee is **7/4**, and the score-energy
fee is **1/4**. The same choice gives
\(E\sup_{t\ge0}\mathcal G_2(t)\le2\) by CP17.
No independent component draws under the Gram law, new source weights,
second Gram factor, spectral cap or total-observation-mass fee was introduced.

## 7. The precise pointwise minimality of the chosen rate

For the restricted criterion of a nonnegative instantaneous component damping
rate, bC is minimal pointwise in (MC,yC). To see the exact criterion, take the
diagonal supported pair D=C and replace bC temporarily by a nonnegative rate
deltaC. The exact CP9 drift at exponent p divided by p times the process is
\[
2[(4p-1)y_C-M_C-\delta_C].
\tag{CP22}
\]
Thus demanding this instantaneous drift be nonpositive requires
\(\delta_C\ge(ay_C-M_C)_+\), and CP5 attains that minimum. This is a pointwise
diagonal drift criterion, not optimality among all path regularizers, nonlocal
compensations or averaged arguments. It does not assert a new sharp original
budget constant. The threshold depends on the original component mass and
actual score energy; it is not a fixed ball around the zero-field output.

## 8. The exact unpaid correction and retained original problem

The original undamped once-Gram scalar on the same path is
\(\mathcal U(t)=E_{\Pi_0}K_{CD}(t)\). Its difference from the new process is
exactly nonnegative:
\[
\Delta(t)=\mathcal U(t)-\mathcal G_p(t)
=E_{\Pi_0}[K_{CD}(t)(1-e^{-D_C(t)-D_D(t)})]\ge0.
\tag{CP23}
\]
The pathwise finite-variation identity gives the more explicit formula
\[
\begin{split}
\Delta(t)
&=E_{\Pi_0}\left[K_{CD}(t)\int_0^t
e^{-D_C(v)-D_D(v)}(b_C(v)+b_D(v))\,dv\right]\\
&=\int_0^t E_{\Pi_0}\left[
Z_{CD}(v)\frac{K_{CD}(t)}{K_{CD}(v)}(b_C(v)+b_D(v))\right]dv.
\end{split}
\tag{CP24}
\]
Every factor is well-defined because K is strictly positive at finite times.
The finite Pi0 sum and the nonnegative time integrand justify the exchange.
The multiplier in the first line is K at the final time t, not K at v. The
second line displays the remaining future likelihood ratio explicitly.
CP21 pays the time integral of the regularized damping-rate insertion
\(E_{\Pi_0}[Z_{CD}(v)(b_C(v)+b_D(v))]\). It does not control the additional
future ratio in CP24. Dropping that ratio is not a valid consequence of CP21.
Thus the proved fee does not pay Delta, an original undamped exit, or the original
positive-time moving-Hessian/nonlinear remainder.

The result gives a positive full-path regularized Gram square with rigorous
conditional and global estimates. It does not prove that the original
undamped Gram scalar or its p-th power is a supermartingale. It gives no
uniform lower comparison between regularized and original processes and no
complete original three-dimensional scaling-limit conclusion.

## 9. Direct dependency and actual author roles

MCS supplies the unchanged original complete-current and once-Gram laws,
actual-output filtering identity and exact likelihood/power drift. Their
finite assumptions are exactly those in section 1. This proof does not use
a component-killing manuscript, STPL potentials, a new covariance comparison,
or any unproved original exit estimate.

Root proposed the component positive-part damping, the pair-power decay,
conditional Minkowski mechanism, mass integral and exact unpaid correction.
The writing coauthor reconstructed the full stochastic and scalar argument,
bounded-stop and infinite-horizon boundaries, strengthened the scalar inequality
to pay mass plus damping rate and score energy, added the precise diagonal
minimality criterion, and wrote the proof. Both are mathematical authors and
provide zero independent votes. Old MCS or other review votes do not transfer.

All mathematical derivations are by hand. uv Python is used only for
administrative text/JSON/path/byte/hash operations. No mathematical program,
simulation, enumeration, CAS or old checker was run. Frozen predecessors,
other units and repository navigation are unchanged. AGENTS2 was not read.
