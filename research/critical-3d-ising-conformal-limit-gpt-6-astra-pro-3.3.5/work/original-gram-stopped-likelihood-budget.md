# Original-output stopped likelihood with an initial Gram mass/trace budget

**Unit:** Ising 3.3.5. **Date:** 2026-10-12 UTC.
**Candidate:** SLP-author-v1, completed before its first freeze by SLP-R.
**Mathematical authors:** /root, /root/review_current_occupation (RCO),
and /root/stopped_likelihood_resume (SLP-R).
**Original writing author:** /root/review_current_occupation.
**Continuation writing author:** /root/stopped_likelihood_resume.
**Status:** finite author application; **zero independent review votes**.
The original critical non-Gaussian conformal full scaling-limit problem
remains **OPEN**.

This note pays a stopped likelihood statistic on the original observation
path. Its new application is an explicit random initial mass/trace budget
under the unchanged Gram law \(\Pi_0\), using PT25 and PT27.
The likelihood ratio, quotient generator and their path forms retain
RP/MC/AC priority. The constant-budget stochastic-exponential estimate is
a standard consequence, not a new likelihood theorem.
The stopping time depends on the initial component pair; no stopped
output density or common component-mean-square representation is asserted.

## 1. Original finite experiment and initial Gram draw

Let \(\Lambda\) be a finite loopless graph, with finite pair couplings
\(J_e\ge0\), free boundary and zero external field. Keep the full source
and all original rates:
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\qquad
 q_i\ge0,\quad q_iF_i\le w_i.                                  \tag{SLP1}
\]
Use the full observation set \(I=\{i:q_i>0\}\), with
\(s_i=\sqrt{q_i}\sigma_i\), \(q_\Sigma=\sum_{i\in I}q_i\),
\(A=\operatorname{Cov}_0(s)\).
All source weights and rates are finite. No spectral cap on unrelated
source-free observed blocks is added.

For a vertex set \(U\), use the normalized finite partition
\(Z_U(h)=2^{-|U|}\sum_{\sigma_U}\exp(\sum_{e\subset U}J_e\sigma_e+
\sum_{i\in U}h_i\sigma_i)\), with \(Z_\varnothing=1\).
Put \(h_i(z)=\sqrt{q_i}z_i\), extending by zero outside \(I\), and
\[
 \zeta_U(z)=Z_U(h(z))/Z_U(0),\qquad
 R_C(z)=\zeta_{\Lambda\setminus C}(z)/\zeta_\Lambda(z).
\]
For \(F_k>0\), the original complete two-current law is
\[
 Q_k(C)=\frac{\alpha_C^2}{F_k}\sum_xw_xW_{xk}(C),\qquad
 \alpha_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)} .
\]
Here \(W_{xk}(C)\) sums the original integer-current weights with sources
\((\{x\}\triangle\{k\},\varnothing)\), complete union connected on \(C\),
and both physical marks retained. All positive even occupations remain;
in particular \(W_{kk}(\{k\})=1\). Zero-correlation channels have zero
unnormalized weight, with no division by \(G_{xk}\). [RP, §1]

Extend complement means and covariances by zero on \(C\), and write
\[
 \begin{gathered}
 m(z)=E_{h(z)}s,\quad m_C(z)=\widetilde E_{\Lambda\setminus C,h(z)}s,
 \quad d_C(z)=m(z)-m_C(z),\\
 \mathsf C(z)=\operatorname{Cov}_{h(z)}(s),\quad
 \mathsf C_C(z)=\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h(z)}(s),
 \quad B_C=A-\mathsf C_C(0),\\
 M_C=\operatorname{tr}B_C=\sum_{i\in C}q_i,\qquad
 \tau_C=\operatorname{tr}(B_C^2)=\|B_C\|_{\rm HS}^2 .
 \end{gathered}                                                \tag{SLP2}
\]
In particular, \(d_C\) is already weighted by \(\sqrt q\).
The initial \(B_C\) is symmetric and entrywise nonnegative; it is not
assumed positive semidefinite.

For active roots \(k\in I\) with \(F_k>0\), put \(f_k=\sqrt{q_k}F_k\).
All tensor labels below are ordered, including repeated physical labels:
\[
 P_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)
       =2f_kE_{Q_k}(B_C)_{ij},\qquad T_0=\|P\|_{\rm HS}^2,
\]
\[
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D),\qquad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}\ge q_k^2>0.            \tag{SLP3}
\]
Thus \(\Pi_0\) is exactly RP3/PT's initial Gram probability when an
active root exists. If none exists, the source tensor is zero and no
normalized \(\Pi_0\) or ratio is formed. An unweighted root with
\(F_k>0,q_k=0\) still has its original \(Q_k\); its weighted tensor
contribution is zero.

A positive-coupling component with \(F_i=0\) contains no positive source
weight. Such independent source-free blocks cancel from \(R_C\) and
\(d_C\), and have zero \(B_C\) rows for every supported Gram component.
Zero-rate rows vanish after weighting. Hence SLP2–3 agree exactly with
PT's source-active definitions, while the observation experiment on the
full \(I\) remains intact. The source-active spectral payment in PT
follows from SLP1; no full-\(I\) version is presumed. [PT, §1]

Sample \(\mathsf U=(k,C,D)\sim\Pi_0\) independently at time zero of
the original spin and its raw Brownian noise. On this enlarged space let
\[
 O_t=t s+B_t^{\rm raw},\qquad
 \mathcal F_t=\sigma(\mathsf U)\vee\mathcal F_t^O,\qquad t\ge0.
                                                                  \tag{SLP4}
\]
The usual right-continuous completion is understood. Both component factors use this
same original path. Independence is between \(\mathsf U\) and the
experiment, not between \(C\) and \(D\) under \(\Pi_0\).

## 2. Original innovation and the direction of the likelihood

For each fixed \(C\), let \(P^0_C\) be the auxiliary output law with the
induced-complement Ising prior and zero signal on \(C\), retaining noise
on the whole \(I\). For deterministic \(t>0\), the two endpoint densities
with respect to the same Lebesgue measure are
\[
 p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_\Lambda(z),\qquad
 p^0_{C,t}(z)=\varphi_t(z)e^{-t(q_\Sigma-M_C)/2}
                        \zeta_{\Lambda\setminus C}(z).           \tag{SLP5}
\]
Here \(\varphi_t\) is the centered Gaussian density with covariance
\(tI\) on the full observation space.
The original density is the denominator:
\[
 \Lambda_C(t):=e^{tM_C/2}R_C(O_t)
       =\frac{p^0_{C,t}(O_t)}{p_t(O_t)}.
\]
This is the likelihood of the deleted output relative to the original
output, not the inverse ratio. [RP, §3; MC, §1]

The same assertion holds on the deterministic-time observation
filtration. Indeed the Wiener likelihood of a fixed constant signal
\(s\) is \(\exp(s\cdot O_t-t\|s\|^2/2)\). Mixing the finite spin atoms
gives the two factors multiplying \(\varphi_t\) in SLP5.
Their likelihoods depend only on \(O_t\); their quotient is the path
Radon–Nikodym derivative on \(\mathcal F_t^O\).
In particular \(\Lambda_C(0)=1\) and \(\Lambda_C\) is a true
nonnegative martingale under the original output law.

The same finite Bayes calculation gives
\(E[s\mid\mathcal F_t^O]=m(O_t)\).
The independent initial draw preserves this conditional expectation, so
\[
 W_t=O_t-\int_0^t m(O_u)\,du
\]
is Brownian motion in the enlarged \(\mathcal F_t\).
To verify this directly, conditional expectations of its increments
vanish by the tower property, and its quadratic covariation is \(tI\);
the continuous-martingale characterization of Brownian motion applies.
The raw noise is not identified with this innovation.
These are the observation path forms already used by MC and MCC40.

## 3. Exact pair drift on that same path

The finite partition identities
\(\Delta\zeta_\Lambda=q_\Sigma\zeta_\Lambda\) and
\(\Delta\zeta_{\Lambda\setminus C}=(q_\Sigma-M_C)
\zeta_{\Lambda\setminus C}\) imply, by differentiating the quotient,
\[
 \mathscr L R_C=-\tfrac12M_CR_C,\qquad
 \mathscr L=\tfrac12\Delta+m\cdot\nabla,\qquad
 \nabla\log R_C=-d_C.
\]
Itô's formula therefore gives the old MC2 path form
\[
 \frac{dR_C(O_t)}{R_C(O_t)}
       =-\tfrac12M_C\,dt-d_C(O_t)\cdot dW_t,\qquad
 \frac{d\Lambda_C(t)}{\Lambda_C(t)}=-d_C(O_t)\cdot dW_t.
                                                                  \tag{SLP6}
\]
Set \(K_{C,D}(t)=R_C(O_t)^2R_D(O_t)^2\), so \(K_{C,D}(0)=1\).
The shared innovation contributes the cross variation, yielding
\[
 \frac{dK_{C,D}(t)}{K_{C,D}(t)}
 =a_{C,D}(t)\,dt-2(d_C+d_D)(O_t)\cdot dW_t,
\]
\[
 a_{C,D}(t)=-M_C-M_D+\|d_C(O_t)\|^2+\|d_D(O_t)\|^2
                         +4d_C(O_t)\cdot d_D(O_t).                \tag{SLP7}
\]
This is the component-pair version of MC2–3's actual mass balance.
The factor \(4\) would be lost by using independent output noises.

For clarity about integrability, \(|(d_C)_i|\le2\sqrt{q_i}\).
Thus \(\|d_C\|^2+\|d_D\|^2\le8q_\Sigma\) and
\(\|-2(d_C+d_D)\|^2\le64q_\Sigma\).
These finite model-dependent bounds ensure the exponential martingales
below are true martingales on each finite time interval, even after
conditioning on \(\mathsf U\). They impose no dimension-independent
bound on \(q_\Sigma\), and \(q_\Sigma\) is not a final budget fee.

## 4. Standard stopping estimate for a finite initial budget

Let \(b=b(\mathsf U)\ge0\) be finite and measurable at time zero. Define
\[
 J_{C,D}(t)=\int_0^t(\|d_C(O_u)\|^2+\|d_D(O_u)\|^2)\,du,\qquad
 \sigma_b=\inf\{t\ge0:J_{C,D}(t)\ge b(\mathsf U)\},\quad
 \theta_t=t\wedge\sigma_b .                                    \tag{SLP8}
\]
Take \(\inf\varnothing=\infty\). If \(b=0\), this definition gives
\(\sigma_b=0\). Continuity and monotonicity give \(J(\theta_t)\le b\)
in every case.

Since \(4a\cdot c\le2(\|a\|^2+\|c\|^2)\), SLP7 has
\[
 a_{C,D}(u)\le-M_C-M_D+3(\|d_C\|^2+\|d_D\|^2)(O_u)
            \le3(\|d_C\|^2+\|d_D\|^2)(O_u).
\]
Let
\[
 \mathcal E_t=\exp\left\{-2\int_0^t(d_C+d_D)(O_u)\cdot dW_u
                  -2\int_0^t\|(d_C+d_D)(O_u)\|^2\,du\right\}.
\]
The exact solution is \(K_{C,D}(t)=\mathcal E_t
\exp(\int_0^t a_{C,D}(u)\,du)\).
The coefficient bound in §3 makes Novikov's expectation at most
\(\exp(32q_\Sigma t)<\infty\), conditional on every initial draw.
Optional stopping at the bounded time \(\theta_t\) gives
\(E_{\rm actual}[\mathcal E_{\theta_t}\mid\mathsf U]=1\).
Consequently, for every finite \(t\ge0\),
\[
 \boxed{\quad
 E_{\rm actual}[K_{C,D}(\theta_t)\mid\mathsf U]\le e^{3b(\mathsf U)},
 \qquad
 \mathcal S_b(t):=E_{\Pi_0,{\rm actual}}K_{C,D}(\theta_t)
                   \le E_{\Pi_0}e^{3b}.
 \quad}                                                        \tag{SLP9}
\]
For \(b=0\), the stopped factor is exactly \(1\).
The constant-budget version of SLP9 is a standard stochastic-exponential
inequality. The next section uses PT to pay a nonconstant initial budget.

## 5. Explicit PT payments for the stopped original-path statistic

Retain PT24–27's definitions and their nonnegative parameter domain:
\[
 \eta_*=(\pi^4/12)^{1/3},\qquad
 a_r(\eta)=\frac{3\eta^3}{4r^4},\qquad
 B_r(\eta)=1+2\sec^4(r)\frac{a_r(\eta)}{1-a_r(\eta)},
 \quad 0<r<\pi/2,\quad\eta\ge0,\quad a_r(\eta)<1.
                                                                  \tag{SLP10}
\]
Every \(0\le\eta<\eta_*\) admits such an \(r\). These are the initial
Gram trace fees; their factorization does not assert component independence.

**Trace budget.** For \(b_0\ge0\), separately admissible
\((r,\eta)\) and \((s,\zeta)\), set
\(b=b_0+(\eta\tau_C^{1/3}+\zeta\tau_D^{1/3})/3\).
PT25 applied to the last member of SLP9 gives
\[
 \boxed{\quad
 \mathcal S_b(t)\le25e^{3b_0}B_r(\eta)B_s(\zeta),
 \qquad 0\le\eta,\zeta<\eta_* .
 \quad}                                                        \tag{SLP11}
\]
Here \(\tau_C^{1/3}=\|B_C\|_{\rm HS}^{2/3}\).
The fee is uniform over SLP1's finite models and all finite \(t\).

**Mixed mass/trace budget.** Let
\[
 b=b_0+u_C\sqrt{M_C}+u_D\sqrt{M_D}
                +v_C\tau_C^{1/3}+v_D\tau_D^{1/3},
\]
\[
 0\le u_C,u_D<\frac{\pi}{6\sqrt2},\qquad
 0\le v_C,v_D<\frac{\eta_*}{6},\qquad b_0\ge0 .
\]
Choose \(r,s\in(0,\pi/2)\) with
\(a_r(6v_C)<1,\ a_s(6v_D)<1\).
Substituting \((\alpha,\beta,\eta,\zeta)
=(3u_C,3u_D,3v_C,3v_D)\) into PT27 gives exactly
\[
 \boxed{\quad
 \mathcal S_b(t)\le
 10e^{3b_0}\sec^2(3\sqrt2\,u_C)\sec^2(3\sqrt2\,u_D)
             \sqrt{B_r(6v_C)B_s(6v_D)} .
 \quad}                                                        \tag{SLP12}
\]
All four lower bounds are part of the domain. The radius conditions
are separate for the two components. The trace-only range in SLP11
is wider than the mixed range obtained through PT27's Cauchy–Schwarz
step; the constants \(25\) and \(10\) are not optimality claims.
If all coefficients and \(b_0\) vanish, \(\mathcal S_b(t)=1\)
exactly, although these displayed general fees remain loose.
Only square-root mass and one-third-power trace enter these budgets;
no positive linear exponential of \(M\) or \(\tau\) is asserted.

## 6. What is still unpaid at fixed time

For deterministic \(t>0\), the original common-output identity remains
\[
 p_t(z)R_C(z)^2R_D(z)^2
 =e^{-t(M_C+M_D)}
       \frac{(p^0_{C,t}(z))^2(p^0_{D,t}(z))^2}{p_t(z)^3}.
\]
Its original frozen-matrix mean-square representation is
\[
 \mathcal L(t)=E_{\Pi_0,{\rm actual}}K_{C,D}(t)
 =\frac4{T_0}\sum_k f_k^2 E_{\rm actual}
       \left\|E_{Q_k}[R_C(O_t)^2B_C]\right\|_{\rm HS}^2 .
                                                                  \tag{SLP13}
\]
Both are old RP/MC1 identities. SLP9–12 concern the original path at
a pair-dependent random time. One cannot substitute \(\sigma_b\)
into SLP5 and call \(p_{\sigma_b}\) a stopped-output Lebesgue density.
Different pairs can stop at different times, so no single common
\(O_t\) supplies the component-mean-square representation in SLP13
for \(\mathcal S_b\).

The exact remaining exit cost can already be displayed:
\[
 \mathcal L(t)\le\mathcal S_b(t)
       +E_{\Pi_0,{\rm actual}}
          [K_{C,D}(t)\mathbf1_{\{\sigma_b\le t\}}].                \tag{SLP14}
\]
The second term is not paid here. An initial tail estimate alone does
not bound it, and no dimension-independent bound on \(J(t)\), weighted
exit contribution, or permissible removal of stopping is supplied.

### 6.1. Exact score energy and its fixed finite small-time meaning

Write \(B_{C,h}(z)=\mathsf C(z)-\mathsf C_C(z)\), so
\(B_{C,h}(0)=B_C\). The elementary quotient/score calculation gives
\[
 dd_C(O_t)=B_{C,h}(O_t)\,dW_t
                 -\mathsf C_C(O_t)d_C(O_t)\,dt .                 \tag{SLP15}
\]
For verification, each coordinate numerator of \(m\) satisfies the
same constant-eigenvalue partition equation as \(\zeta_\Lambda\),
so \(\mathscr Lm=0\). The complement's own generator
\(\mathscr L_C=\tfrac12\Delta+m_C\cdot\nabla\) annihilates
\(m_C\) by the same finite quotient argument. Since
\(\mathscr L-\mathscr L_C=d_C\cdot\nabla\) and
\(\nabla m_C=\mathsf C_C\), we get
\(\mathscr Ld_C=-\mathsf C_Cd_C\), while
\(\nabla d_C=B_{C,h}\). This is a standard path lift of the
Bayes/quotient method used in AC22, whose priority is retained.

The complement covariance \(\mathsf C_C\) is positive semidefinite;
this does not require a positive-semidefinite deletion difference.
Finite signals give \(\|\mathsf C\|_{\rm HS},
\|\mathsf C_C\|_{\rm HS}\le q_\Sigma\), hence
\(\|B_{C,h}\|_{\rm HS}\le2q_\Sigma\). Together with §3's score
bound, these model-dependent bounds make the stochastic integral in
Itô's formula for \(\|d_C\|^2\) square integrable on every finite
interval. Zero field gives \(d_C(0)=0\), so its expectation is exactly
\[
 \boxed{\quad
 E_{\rm actual}\|d_C(O_t)\|^2
 +2E_{\rm actual}\int_0^t
       d_C(O_u)^T\mathsf C_C(O_u)d_C(O_u)\,du
 =E_{\rm actual}\int_0^t\|B_{C,h}(O_u)\|_{\rm HS}^2\,du .
 \quad}                                                        \tag{SLP16}
\]
For a fixed finite model and fixed component, all integrands are
bounded and continuous, \(O_u\to0\) almost surely, and the energy
integrand on the right tends to \(\tau_C\), while the dissipative
integrand tends to zero. Dominated convergence, followed by integration,
therefore gives
\[
 E_{\rm actual}\|d_C(O_t)\|^2
       =t\tau_C+o_C(t),\qquad t\downarrow0.                     \tag{SLP17}
\]
Adding the two fixed-component formulas and integrating once more gives
\[
 E_{\rm actual}[J_{C,D}(t)\mid\mathsf U]
       =\tfrac12t^2(\tau_C+\tau_D)+o_{C,D}(t^2).                \tag{SLP18}
\]
The little-oh terms keep the finite graph, source and rates fixed.
They are not uniform over changing models. PT's initial trace moments
do not control the moving \(\|B_{C,h}(O_u)\|_{\rm HS}^2\), a
uniform Taylor remainder, or the weighted exit term in SLP14. Thus
SLP16–18 explain the initial trace choice without removing the stop.

### 6.2. The moving fourth tensor remains unpaid

Finally, with
\(H_C(z)=\mathsf C(z)-\mathsf C_C(z)-2d_C(z)d_C(z)^T\), the original
fourth-tensor target is still
\[
 \frac{E_{\rm actual}\|\kappa_{4,h(O_t)}(X,s,s,s)\|_{\rm HS}^2}{T_0}
 =E_{\Pi_0,{\rm actual}}\!\left[
 K_{C,D}(t)\frac{\langle H_C(O_t),H_D(O_t)\rangle_{\rm HS}}
                         {g_k(C,D)}\right].
\]
The moving signed \(H/g\) factor remains unpaid even at a stopped time.
No positive-semidefinite order for \(B_C\), pointwise domination of a
moving Hessian by its initial value, static cut-entropy exponential fee,
or unproved mass–curl sign is used. AC23's actual Bochner residual
and MC9's mass–curl condition remain open in their recorded scopes.
No synchronous-clock upper bound or infinite-volume passage follows.

## 7. Priority, roles and source boundary

The exact local paths, immutable identities and actual reading ranges
are in the [source ledger](original-gram-stopped-likelihood-budget-source.json).

- **RP:** original complete current/root law, all-field component
  identity, initial \(\Pi_0\), correct deleted/original likelihood
  direction and common \(p^{-3}\) factor; see RP1–5 and §§1–3.
- **MC:** quotient generator, component square drift and actual
  common-output mass balance; see MC1–3 and MC8. MC9 is an additional
  unproved condition and is not a premise here.
- **AC-v2:** quotient score generator and actual-output Bochner
  interface, AC21–23. Its covariance-resolvent bounds and full-\(I\)
  spectral assumption are not used to prove SLP6–9.
- **MCC:** the explicit original innovation path form already appears
  in MCC40. Its triangle-block curvature/payment theorems are not
  extended to general graphs by this note.
- **PT:** the paid unchanged-\(\Pi_0\) joint trace exponential PT25
  and mixed exponential PT27 supply SLP11–12. Its PG/HM/DC/AM
  priority and historical independent review retain their own scope.

Root proposed the likelihood/score stopping route, the PT random
initial budget application and the score-energy continuation.
RCO's recovered, then-unfrozen draft records RCO's author checks of
the Radon–Nikodym direction, shared-noise coefficients, filtration
enlargement, finite conditional martingales, explicit asymmetric
parameter substitutions and unpaid exit term. RCO wrote that initial
383-LF main; no source or author freeze existed when SLP-R resumed.
Root also required the distinction between a pair-dependent stopping
time and a deterministic-time output density/mean square.

SLP-R actually reread the recovered main and the exact RP, MC, AC-v2
and PT bodies, separately checked the stochastic calculation and PT
substitutions, and completed SLP15–18 with their finite-model
integrability and nonuniformity proofs. SLP-R also reconstructed the
source bindings and protection ledger. RCO's historical contribution
is retained; RCO's readings are not claimed as SLP-R's own readings.
All three agents are mathematical authors and supply zero independent votes.
No predecessor review, CAH review or PT author acceptance reviews SLP.

The mathematics uses finite Bayes sums and hand Itô/series substitutions.
No mathematical program, enumeration, simulation or symbolic software
is used. Python through uv run is confined to file and JSON identity
administration. New writes are confined to
occupation_research/stopped_likelihood_followup/.
This author continuation does not write frozen predecessors, other
units or remote refs. AGENTS2 is not read. The new main/source/freeze trio requires a fresh
complete nonauthor review before mathematical adoption.

