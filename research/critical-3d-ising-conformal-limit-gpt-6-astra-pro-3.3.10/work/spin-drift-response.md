# The reversible drift: a path estimate and the information required under a changed law

**Unit:** Ising 3.3.10.  
**Batch:** 09, 2026-10-09 UTC.  
**Author:** /root/spin_drift.  
**Read baseline:** 96ba7624f113684ccb593facf70e3261f019304d,
as fixed and checked against the 190 owned files by root.  
**Status:** the complete SD1–SD37 chain passed the
[nonauthor review](review-spin-drift-response.md) by root / Lacia.
The author read that review in full and applied its deterministic/rational
time-version clarification at SD17; no estimate or proof factor changed.

## 0. Result and boundary

The original-spin positive process of SS25 contains a signed score
operator and an explicitly reversible compensation. This paper gives
three new controls of that compensation.

1. Every positive single-site rate with the same **sitewise** initial
   density score has a precise form. Its reversible drift is invisible
   against fixed smooth field cylinders in the original law, with error
   \(O(b_a^2a^{-4})\).
2. Run the reversible compensation by itself from the original critical
   law. Its entire slow-field path has mean-square maximal displacement
   \(O(Tb_a^2a^{-4})\), even for deterministic time-dependent reversible
   rates. This needs neither a critical moment bound nor a spectral gap.
3. Under a changed law, its time-integrated weak cylinder contribution
   is controlled by a weighted deviation of one-site conditional means
   from the original DLR means. This information is equivalent to the
   reversible Dirichlet form of the square-root density. The sufficient
   information estimate remains unproved for the full positive process.

There is also an actual-model obstruction to a simple transfer argument:
for fixed \(\lambda\) and nonzero fixed \(v\), the relative entropy
between the full minimal process and the pure reversible process is
already at least \(c_va^{-3}\) on an interval of length \(\theta a\).
This is microscopic path information. It does not prove that their
normalized field paths differ.

Only the initial projected score \(A_0=E[\mathcal A_K\mid\sigma]\)
is involved. None of the statements identifies \(A_0\) with the full
auxiliary score, proves a geometric drift, or establishes the remaining
stress Ward estimate.

## 1. The unchanged original-spin setting

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be the exact state in the full
problem. Fix
\[
 \beta=\beta_c>0,\qquad \lambda>6\beta,\qquad
 \frac12<\Delta<1,\qquad b_a=c\,a^{3-\Delta},\quad c>0.
 \tag{SD1}
\]
All parameters in SD1 are fixed in the claims with explicit \(a\)-powers.
In particular, Section 5 does not assert lower-bound constants uniform
as \(\lambda\to\infty\).

For fixed real \(v\in C_c^\infty(\mathbb R^3;\mathbb R^3)\), use the
same SS2 corrected matrix:
\[
\begin{split}
 B&=\lambda I+\beta N,\\
 u_{a,i}(z)&=v_i(z)-\frac{a^2}{24}\partial_i^2v_i(z),\\
 M_{x,x+e_i}&=\frac{u_{a,i}(a(x+e_i/2))}{2a},\quad M^{\mathsf T}=-M,\\
 \omega_x&=\frac23(M\mathbf1)_x,\qquad
 K=M-\left(\frac32-\Delta\right)\operatorname{diag}\omega .
\end{split}
\tag{SD2}
\]
Its finite active row set is \(I_a\); its rows and radius-two spin
collars lie in a common compact physical region.

Retain the SS13 original-spin representative
\[
\begin{split}
 h_x&=\beta\sum_{y\sim x}\sigma_y,\qquad t_x=\tanh h_x,\\
 d_x&=(KB)_{xx},\qquad
 u_x=\sum_{z\ne x}(KB)_{xz}\sigma_z,\\
 q_x&=\eta_\lambda(h_x)u_x+
          d_x\{\eta_\lambda'(h_x)-\eta_\lambda(h_x)t_x\},\\
 a_x&=q_x(\sigma_x-t_x),\qquad A_0=\sum_xa_x ,
\end{split}
\tag{SD3}
\]
where
\[
 \eta_\lambda(h)
 =1-\frac{T_\lambda(h+\lambda)-T_\lambda(h-\lambda)}2,\qquad
 T_\lambda(s)=E_{Z\sim N(0,\lambda)}\tanh(s+Z).
 \tag{SD4}
\]
Both \(q_x,t_x\) are invariant under the \(x\)-flip; \(q_x\) depends
only on the radius-two lattice \(\ell^1\) ball around \(x\).
The proved SS13–SS21 give
\[
\begin{gathered}
 E_\mu[a_x\mid\sigma_{\ne x}]=0,\qquad
 \min_{|h|\le6\beta}\eta_\lambda(h)>0,\\
 \sup_\sigma|q_x|\le C_va^{-1},\qquad
 \sum_x\|q_x\|_\infty\le C_va^{-4}\quad(0<a\le1).
\end{gathered}
\tag{SD5}
\]
All constants may depend on SD1. These upper bounds also allow \(v=0\).
Write \(F^x(\sigma)=F(\sigma^x)\). For real Schwartz \(f\), the
fixed-mesh field \(\Phi_a(f)=b_a\sum_x\sigma_xf(ax)\) is absolutely
convergent. Only finitely many spins move in the processes below.

## 2. All sitewise score-preserving rates and the initial weak drift

The original DLR flip ratio is
\[
 \rho_x(\sigma)
 =\frac{d\mu\circ(\sigma\mapsto\sigma^x)}{d\mu}(\sigma)
 =\frac{1-\sigma_xt_x}{1+\sigma_xt_x}.
 \tag{SD6}
\]
A nonnegative rate has the specified sitewise density divergence
\(\rho_xc_x^x-c_x=a_x\) if and only if
\[
\boxed{
 c_x^{(k)}
 =\frac{1-\sigma_xt_x}{2}(k_x-\sigma_xq_x),\qquad
 k_x^x=k_x,\quad k_x\ge|q_x|.
 }
\tag{SD7}
\]
To prove this, condition on the other spins and put
\(z_s=c_x(s)/(1-st_x)\). The divergence equation says
\(z_{-s}-z_s=sq_x\). Thus \(k_x=z_++z_-\) is flip invariant,
\(z_s=(k_x-sq_x)/2\), and positivity is exactly \(k_x\ge|q_x|\).
This classifies the prescribed divergence at each site; it does not
classify generators with different divergences that cancel across sites.

Define
\[
\begin{split}
 r_x^{(k)}&=\frac{k_x}{2}(1-\sigma_xt_x),\\
 \mathscr R_kF&=\sum_xr_x^{(k)}(F^x-F),\\
 \mathscr S_KF&=-\frac12\sum_xa_x(F^x-F),\qquad
 \mathscr L_k=\mathscr S_K+\mathscr R_k .
\end{split}
\tag{SD8}
\]
\(\mathscr S_K\) is signed and is not a Markov generator.
Since \(\rho_x(r_x^{(k)})^x=r_x^{(k)}\), \(\mathscr R_k\) is
self-adjoint in \(L^2(\mu)\), \(\mu\mathscr R_k=0\), and
\(\mathscr L_k^*1=A_0\). The minimal SS25 choice is \(k_x=|q_x|\).

Assume finite spin dependence, a finite active set, and the rate budget
\[
 \mathcal K_a:=\sum_x\|k_x\|_\infty\le C_va^{-4}.
 \tag{SD9}
\]
The minimal choice and every uniformly bounded multiple obey SD9.
The field drift is
\[
 \mathscr S_K\Phi_a(f)=b_a\mathscr P_K(f),\qquad
 \mathscr R_k\Phi_a(f)
       =-b_a\sum_xf(ax)k_x(\sigma_x-t_x),\qquad
 \mathscr P_K(f)=\sum_xf(ax)\sigma_xa_x .
 \tag{SD10}
\]
For fixed real Schwartz \(f,f_1,\ldots,f_r\) and
\(G\in C_b^1(\mathbb R^r)\), conditional centering gives
\[
\begin{split}
 \left|\mu[
   G(\boldsymbol\Phi)\mathscr R_k\Phi_a(f)]\right|
 &\le C b_a^2\sum_x\|k_x\|_\infty |f(ax)|
              \sum_p\|\partial_pG\|_\infty |f_p(ax)|\\
 &\le C_{f,\mathbf f,G,v}b_a^2a^{-4},
 \qquad \boldsymbol\Phi=(\Phi_a(f_1),\ldots,\Phi_a(f_r)).
\end{split}
\tag{SD11}
\]
Indeed
\(\mu[k_x(\sigma_x-t_x)G]
=\frac12\mu[k_x(\sigma_x-t_x)(G-G^x)]\).
A flip changes the field vector by \(-2b_a\sigma_x\mathbf f_x\);
the mean-value bound proves SD11 without (M) or support separation.
Thus every SD7–SD9 rate has the same initial weak drift
\(b_a\mathscr P_K\) up to the paid error. Taking \(G=\partial_pF\)
also gives the first-order action on \(C_b^2\) cylinders. Although
stationarity already gives \(\mu[\mathscr R_kF]=0\), its first-order
drift term need not vanish pointwise.

An arbitrary bounded spin record \(H\) is not free: applying the same
identity to \(HG\) gives the additional term
\[
 -\frac{b_a}{2}\sum_xf(ax)
   \mu[k_x(\sigma_x-t_x)(H-H^x)G(\boldsymbol\Phi)] .
 \tag{SD12}
\]
The term differentiating \(G\) is bounded by SD11 times
\(\|H\|_\infty\). Boundedness alone does not make SD12 small.

## 3. A reversible compensation has a small entire field path

This section runs \(\mathscr R\) alone. Let \(k_{a,s,x}\ge0\) be
deterministic time-dependent, flip-invariant coefficients with a common
finite active set and finite halo at each fixed mesh. A bounded
measurable protocol suffices; the finite time-inhomogeneous chain can
equivalently be constructed by thinning dominating clocks. Put
\[
 r_{a,s,x}=\tfrac12k_{a,s,x}(1-\sigma_xt_x),\qquad
 \mathscr R_{a,s}F=\sum_xr_{a,s,x}(F^x-F).
 \tag{SD13}
\]
Here \(k\ge|q|\) is unnecessary. Define the deterministic bracket budget
\[
 V_a(f,T)
 :=4b_a^2\int_0^T\sum_x\|k_{a,s,x}\|_\infty f(ax)^2\,ds .
 \tag{SD14}
\]
Starting the process \(X_s\) from \(\mu\), one has
\[
\boxed{
 E_\mu\sup_{0\le s\le T}
 |\Phi_a(f;X_s)-\Phi_a(f;X_0)|^2
 \le10\,V_a(f,T).
 }
\tag{SD15}
\]
If the total rate budget is \(C_va^{-4}\), uniformly for \(s\le T\),
this is \(O(Tb_a^2a^{-4})=O(Ta^{2-2\Delta})\to0\).
Summing the bounds gives the same statement for any fixed finite family
of probes.

Here is a finite-chain proof including the time reversal. Condition
on all spins outside the common active set. The original conditional
Gibbs measure is strictly positive on a finite state space. Every
\(\mathscr R_{a,s}\) satisfies detailed balance with this same measure,
so it is stationary at all times. Integrating over the unchanged
exterior gives stationarity under the original infinite-volume \(\mu\).

On a fixed horizon \(T\), the reversed chain
\(\widehat X_u=X_{T-u}\), with the usual left-limit convention at
jumps, has generator \(\mathscr R_{a,T-u}\). Bayes' formula for a
short reversed transition gives off-diagonal rate
\(\rho_x(\sigma)r_{a,T-u,x}(\sigma^x)=r_{a,T-u,x}(\sigma)\).
This computation holds for almost every time for a measurable protocol.
No spectral gap, irreducibility or mixing estimate is used.

Set \(U(\sigma)=\Phi_a(f;\sigma)\). The two martingales are
\[
\begin{split}
 M_s&=U(X_s)-U(X_0)-\int_0^s\mathscr R_{a,r}U(X_r)\,dr,\\
 \widehat M_u
 &=U(X_{T-u})-U(X_T)
        -\int_0^u\mathscr R_{a,T-r}U(X_{T-r})\,dr .
\end{split}
\tag{SD16}
\]
Their predictable brackets are bounded pathwise by SD14: the jump is
\(-2b_af(ax)\sigma_x\), and \(r_{a,s,x}\le k_{a,s,x}\).
Subtracting the reversed increment on \([T-s,T]\) from the forward
increment cancels the integrated drift exactly:
\[
 U(X_s)-U(X_0)
   =\frac12\{M_s-(\widehat M_T-\widehat M_{T-s})\}.
 \tag{SD17}
\]
The elementary \(L^2\) martingale maximal inequality used in SS31
bounds each mean-square maximum by \(4V_a(f,T)\). Since
\[
 \sup_s|U(X_s)-U(X_0)|^2
 \le\tfrac12\sup_s|M_s|^2+2\sup_u|\widehat M_u|^2,
 \tag{SD18}
\]
SD15 follows. Jump left limits do not change the supremum over the
path values. More precisely, SD17 holds almost surely at each fixed
deterministic \(s\), and therefore simultaneously at all rational \(s\);
right continuity then gives the path supremum by rational approximation.
No assertion of that same forward/backward version identity at every
random jump time is required. At fixed mesh \(U\) is bounded by an
absolutely convergent deterministic Schwartz sum; no unproved field
moment is used.

There is an initial-law extension. If this same reversible process
starts from \(\nu_a=g_a\mu\), its path density relative to the
\(\mu\)-started process is \(g_a(X_0)\). Hölder and SD15 give, for
every \(p>1\) and \(\varepsilon>0\),
\[
 \mathbb P_{\nu_a}\!\left(
   \sup_{s\le T}|\Phi_a(f;X_s)-\Phi_a(f;X_0)|>\varepsilon\right)
 \le\|g_a\|_{L^p(\mu)}
       \left(\frac{10V_a(f,T)}{\varepsilon^2}\right)^{1-1/p}.
 \tag{SD19}
\]
A uniform initial \(L^p\) density therefore suffices for convergence
in probability under a pure reversible block. At \(p=\infty\),
the mean-square bound itself is multiplied by \(\|g_a\|_\infty\).

SD15 covers arbitrarily many deterministic reversible rate changes
through a single time-dependent process. It does not allow arbitrary
nonreversible operations to be interspersed without control of the
resulting initial density or stationary law.

## 4. The exact changed-law information and its time criterion

For any probability \(\nu=g\mu\), define
\[
 u_x^\nu=E_\nu[\sigma_x\mid\sigma_{\ne x}],\qquad
 \delta_x^\nu=u_x^\nu-t_x,\qquad
 \mathcal I_k(\nu\mid\mu)
   =\sum_xE_\nu[k_x(\delta_x^\nu)^2].
 \tag{SD20}
\]
Both the weight and deviation are off-site measurable. Values on
conditional fibers of zero \(\nu\)-mass are immaterial. This information
measures exactly the failure of the changed one-site DLR means, with
the compensation weight \(k_x\).

For bounded \(F\), let \(F_x^\pm\) set only \(\sigma_x\) to \(\pm1\).
The exact weak generator identity is
\[
\boxed{
 \nu[\mathscr R_kF]
 =-\frac12\sum_xE_\nu[
       k_x\delta_x^\nu(F_x^+-F_x^-)] .
 }
\tag{SD21}
\]
Conditionally under \(\nu\), the two probabilities are
\((1\pm u_x^\nu)/2\). The coefficient of \(F_x^+-F_x^-\) is
\[
 \frac{k_x}{4}\{(1-u_x^\nu)(1+t_x)
                    -(1+u_x^\nu)(1-t_x)\}
 =-\frac{k_x}{2}\delta_x^\nu,
\]
which proves SD21. For a linear field it becomes
\(\nu[\mathscr R_k\Phi_a(f)]
=-b_a\sum_xf(ax)E_\nu[k_x\delta_x^\nu]\), without a remainder.

For a \(C_b^1\) cylinder, set
\(\ell_x(F)=\sum_p\|\partial_pF\|_\infty|f_p(ax)|\). Mean value
and Cauchy–Schwarz give
\[
 |\nu[\mathscr R_kF(\boldsymbol\Phi)]|
 \le |b_a|
       \left(\sum_x\|k_x\|_\infty\ell_x(F)^2\right)^{1/2}
            \mathcal I_k(\nu\mid\mu)^{1/2}.
 \tag{SD22}
\]
For deterministic time-dependent rates, laws \(\nu_{a,s}\), and
deterministic cylinders \(F_s\), the exact time estimate is
\[
\begin{split}
 \left|\int_0^T
   \nu_{a,s}[\mathscr R_{a,s}F_s(\boldsymbol\Phi_s)]\,ds\right|
 &\le\left(
 b_a^2\int_0^T\sum_x\|k_{a,s,x}\|_\infty
                           \ell_{s,x}(F_s)^2\,ds\right)^{1/2}\\
 &\hspace{6mm}\cdot
 \left(\int_0^T
     \mathcal I_{k_{a,s}}(\nu_{a,s}\mid\mu)\,ds\right)^{1/2}.
\end{split}
\tag{SD23}
\]
The probes can be fixed or run through a bounded Schwartz family;
the cylinder derivatives must have common bounds. Only the displayed
sup norms enter the estimate.

Under a uniform SD9 budget, a sufficient condition for every fixed
\(T<\infty\) is
\[
\boxed{
 b_a^2a^{-4}\int_0^T
       \mathcal I_{k_{a,s}}(\nu_{a,s}\mid\mu)\,ds\longrightarrow0 .
 }
\tag{SD24}
\]
At the target normalization the information integral must be
\(o(a^{-2+2\Delta})\). The condition concerns the actual changed laws
for all small real meshes and each fixed horizon. It supplies the
time-integrated **weak cylinder contribution**. It does not control
the random additive functional \(\int\mathscr R\Phi\,ds\) under a
nonreversible path law or arbitrary past-dependent records; those need
information on the corresponding weighted or conditional law.

The square-root-density interpretation is also exact. Define
\[
 \mathcal D_k(\sqrt g)
 :=\frac12\sum_x\mu[
     r_x^{(k)}(\sqrt{g^x}-\sqrt g)^2].
 \tag{SD25}
\]
Writing \(t_*=\tanh(6\beta)<1\), one has
\[
\boxed{
 \frac14\mathcal I_k(\nu\mid\mu)
 \le\mathcal D_k(\sqrt g)
 \le\frac1{2(1-t_*)}\mathcal I_k(\nu\mid\mu).
 }
\tag{SD26}
\]
For the proof, fix all other spins and put
\(\bar g=E_\mu[g\mid\sigma_{\ne x}]\), \(u=u_x^\nu,t=t_x\).
Where \(\bar g>0\),
\(g_\pm=\bar g(1\pm u)/(1\pm t)\). The \(x\)-term in SD25 is
therefore
\[
 E_{\nu,\ne x}\!\left[
 \frac{k_x}{4}
 \left\{\sqrt{(1+u)(1-t)}
           -\sqrt{(1-u)(1+t)}\right\}^{\!2}\right].
 \tag{SD27}
\]
The difference of the squared radicals is \(2(u-t)\). Their sum
squared is at most \(4\), by Cauchy–Schwarz, and at least
\(2(1-ut)\ge2(1-t_*)\). Rationalization proves SD26, including
\(u=\pm1\); zero-\(\bar g\) fibers contribute zero. Thus SD24 is
equivalent up to fixed \(\beta\)-constants to the same condition
with \(\mathcal D_k(\sqrt{g_{a,s}})\).

The actual \(\mathscr L_k\) process starting from \(\mu\) has a
density at every fixed mesh and time by its finite conditional chain.
This alone only supplies
\[
 \mathcal I_k(\nu_{a,s}\mid\mu)
       \le4\sum_x\|k_x\|_\infty\le C_va^{-4}.
 \tag{SD28}
\]
In SD23 that gives the non-small bound \(CT|b_a|a^{-4}\).
Neither SS31 nor absolute continuity improves it. This is the missing
changed-law estimate; original Gibbs conditionals are not presumed.

## 5. Actual microscopic path entropy is large at fixed auxiliary variance

Take the actual minimal choice \(k_x=|q_x|\). On a horizon \([0,T]\),
let \(\mathbf P_a^c\) be the complete path law of
\(\mathscr L_{|q|}\) and \(\mathbf P_a^r\) that of
\(\mathscr R_{|q|}\), both started from the same original \(\mu\).
For fixed nonzero \(v\) and fixed \(\lambda\), positive constants
independent of sufficiently small \(a\) satisfy
\[
\boxed{
 c_va^{-3}(1-e^{-C_vT/a})
 \le H(\mathbf P_a^c\mid\mathbf P_a^r)
 \le C_vTa^{-4}.
 }
\tag{SD29}
\]
In particular the entropy is at least \(c_{v,\theta}a^{-3}\)
on \([0,\theta a]\) for every fixed \(\theta>0\), and hence on
every fixed positive horizon for small \(a\).

Condition on the common exterior of \(I_a\). Both are finite chains
with the same strictly positive initial Gibbs distribution. Pointwise
\(c_x\le2r_x\); zero \(q_x\) makes both rates zero. Every transition
allowed by \(c\) is therefore allowed by \(r\), so
\(\mathbf P_a^c\ll\mathbf P_a^r\). The finite path likelihood is the
product of rate ratios at jumps times the exponential of the integrated
total-rate difference. Its expected logarithm is
\[
 H(\mathbf P_a^c\mid\mathbf P_a^r)
 =E_{\mathbf P_a^c}\int_0^T\sum_x
       \{c_x\log(c_x/r_x)-c_x+r_x\}(X_s)\,ds .
 \tag{SD30}
\]
The conditional identity integrates over the common exterior law to
give the complete original infinite-volume path identity. Use
\(0\log0=0\), with zero contribution when both rates vanish.

Where \(r_x>0\), \(c_x/r_x=1-\sigma_x\operatorname{sgn}q_x\)
equals \(0\) or \(2\). For \(h(z)=z\log z-z+1\),
\(h(0)=1\) and \(h(2)=2\log2-1=:m_*>0\). Thus
\[
 m_*E_{\mathbf P_a^c}\int_0^T\sum_xr_x(X_s)\,ds
 \le H(\mathbf P_a^c\mid\mathbf P_a^r)
 \le E_{\mathbf P_a^c}\int_0^T\sum_xr_x(X_s)\,ds .
 \tag{SD31}
\]
SD5 already proves the upper bound in SD29.

For the initial lower activity, choose \(i\) with \(v_i\) nonzero
on a ball. The unique straight two-step coefficient is
\[
 (KB)_{x,x+2e_i}=\beta M_{x,x+e_i}.
 \tag{SD32}
\]
No other intermediate nearest neighbor contributes. The quantities
\(h_x,d_x\) and every other term of \(q_x\) are independent of the
particular spin \(\sigma_z\), \(z=x+2e_i\). Conditional on all
other spins, \(q_x\) is affine in \(\sigma_z\), with coefficient
\(\eta_\lambda(h_x)\beta M_{x,x+e_i}\).

Original finite energy bounds both conditional probabilities at \(z\)
below by \(p_*=(1+e^{12\beta})^{-1}\). For real \(A,B\),
\(p_+|A+B|+p_-|A-B|\ge2p_*|B|\). It follows that
\[
 \mu[|q_x|]\ge
 2p_*\beta\min_{|h|\le6\beta}\eta_\lambda(h)
                         |M_{x,x+e_i}|.
 \tag{SD33}
\]
Conditioning separately at \(x\) gives
\[
 \mu[r_x]=\frac12\mu[|q_x|(1-t_x^2)]
           \ge\frac{1-t_*^2}{2}\mu[|q_x|].
 \tag{SD34}
\]
On a smaller ball where \(|v_i|\) is bounded away from zero,
\(|M_{x,x+e_i}|\ge c_v/a\) for all small \(a\). Every sufficiently
small real mesh has at least \(c_va^{-3}\) such midpoints. Summing,
and using SD5 for the upper bound, gives
\[
 c_va^{-4}\le\mu\sum_xr_x\le C_va^{-4}.
 \tag{SD35}
\]
This uses the actual stencil, finite energy and fixed-\(\lambda\)
channel positivity, not a critical correlation estimate.

Each actual \(c_y\) is bounded by \(C_v/a\). Construct its finite
chain with independent dominating Poisson clocks of that rate at
active sites, thinning each attempt with its current acceptance
probability. The observable \(r_x\) depends only on the radius-two
\(\ell^1\) spin ball about \(x\). If no dominating clock rings in
that ball during \([0,s]\), its value remains \(r_x(X_0)\), even
when exterior spins of the ball change. The ball contains at most
25 sites; inactive sites are frozen. This event has probability at
least \(e^{-C_vs/a}\), independently of the initial configuration.
Nonnegativity, with the actual initial \(\mu\) weighting, yields
\[
 E_{\mathbf P_a^c}[r_x(X_s)]
       \ge e^{-C_vs/a}\mu[r_x].
 \tag{SD36}
\]
Sum, integrate, and use SD31 and SD35 to obtain SD29, after changing
positive constants.

A transfer requiring small microscopic path KL from
\(\mathbf P_a^c\) to \(\mathbf P_a^r\) cannot apply here at fixed
\(\lambda\). Large path entropy does not imply distinct normalized
field paths and does not disprove the weaker SD24 criterion. The
lower-bound constants are not uniform in a mesh-dependent \(\lambda\);
that separate direction requires its own estimates.

## 6. Equal initial score does not determine the finite flow

A two-state conditional fiber gives an exact witness. Freeze the
neighboring data at \(t\in(-1,1)\), take \(q\ne0\), and start
\(s=\pm1\) with mean \(t\). Each constant \(k\ge|q|\) gives
the rate \(c^{(k)}(s)=(1-st)(k-sq)/2\) and the same initial
density score \(q(s-t)\). But its mean obeys
\[
 m_k'(\tau)=q+kt-(k+qt)m_k(\tau),\qquad m_k(0)=t,
\]
so
\[
 m_k(\tau)
 =t+\frac{q(1-t^2)}{k+qt}
                     \{1-e^{-(k+qt)\tau}\}.
 \tag{SD37}
\]
The denominator is positive. Different \(k\)'s have the same first
derivative \(q(1-t^2)\) and different second derivatives
\(-q(1-t^2)(k+qt)\). This is a finite conditional-fiber example;
the complete critical process is not asserted to reduce to one spin.
It disproves the abstract inference from equal initial score to equal
finite response.

## 7. Research consequence, failure record, and provenance

The fixed-\(\lambda\) compensation is weakly invisible initially by
SD11 and dynamically invisible as a standalone original-law process
by SD15. In the actual changed law its weak contribution is controlled
by the unproved SD24 information condition. The signed drift
\(b_a\mathscr P_K(f)\) remains to be identified in the required
geometric response; none of these estimates identifies it.

The failed shortcuts are now explicit:

- The SS31 small martingale leaves the full drift. SD15 works because
  reversal of a stationary reversible process cancels the integrated
  drift; that reversal is unavailable for the full nonstationary chain.
- Original one-site centering cannot be used at positive time without
  its deviation \(\delta_x^{\nu_s}\). SD21 displays the missing term,
  and SD28 shows why absolute continuity does not pay it.
- An equal initial score does not identify finite evolution; SD37 is
  a direct finite calculation.
- Small microscopic path relative entropy cannot transfer the pure
  reversible estimate to the full minimal process at fixed \(\lambda\):
  SD29 is an actual entropy lower bound on the first \(O(a)\) interval.
  This is not a field-level lower bound.
- Arbitrary spin or past-dependent records, the original moment premise
  (M), a common finite nonzero \(Z_T\), and the signed SCT shell are
  not supplied.

The complete target still includes one fixed pure power and normalization,
all real meshes, all Schwartz mixed moments, a nonzero non-Gaussian law,
full scalar OS, smooth separated kernels with normalized two-point
function, and every finite-admissible Möbius transformation including SCT.

Actual source use at the fixed baseline was:

| Source | Actual read and use |
|---|---|
| ENTRY.md, input/problem.md, input/README.md | Read completely before this branch; used for the exact model, target and scope. |
| repository AGENTS.md | Read completely; other units and shared files remain read-only. AGENTS2.md was not read. |
| [spin-score-response.md](spin-score-response.md) | Read all SS1–SS38, SS32a–SS32b and every proof/provenance paragraph; adopted the actual \(K,q,A_0\), centering, finite support and fixed-parameter bounds. |
| [review-spin-score-response.md](review-spin-score-response.md) | Read the entire non-author review, including the inherited rate and multiplier scopes. |

No new peer theorem or external critical estimate is adopted. The
classification, reversed finite-chain calculation, information identity,
Dirichlet comparison and path entropy bound are proved above. No
numerical experiment or old checker was rerun. Root suggested the
signed/reversible split and a quantitative changed-law criterion in the
assignment. This branch independently derived and communicated the
precise path estimate, information weight and entropy obstruction before
drafting. Root owns the concurrent mesh-dependent auxiliary-parameter
direction; no candidate from it is an input here.
