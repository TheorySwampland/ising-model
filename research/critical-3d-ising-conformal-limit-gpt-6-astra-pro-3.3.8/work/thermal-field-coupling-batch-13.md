# A true two-temperature field coupling from one positive variance loss

Unit **Ising 3.3.8**, batch 13. Author: **root / Lacia**.
Date: 2026-10-12 UTC. Status: complete author draft; independent review
is pending. The spectral cooling input HC below is a separate manuscript
by **audit_base** and must also pass its own review before composition.

There is one coupling of the two actual zero-field Ising states that
simultaneously controls all signed sources dominated by a chosen positive
envelope. Its mean square cost is at most the envelope's actual variance
increase. The envelope itself is coupled as a martingale with exactly
that cost. A Hilbert-valued form then compares whole random distributions
and, with the same pair of spin configurations, every point on a fixed
interval of physical dilation parameters.

The coupling changes the inverse temperature. It does not identify two
different physical scales of the critical state. Combined with this
batch's homogeneous cooling estimate, its field error vanishes when
\(h_N\chi_{\lfloor N\rfloor}\to0\). No convergence of the critical field,
pure power, non-Gaussian lower bound, or conformal Ward identity is assumed
or established by this comparison.

## 1. Finite-graph construction with the correct Ising marginals

Let \(G=(V,E)\) be a finite graph, with free boundary, no external field,
and two ferromagnetic coupling arrays
\[
 0\le J_e^-\le J_e^+<\infty.
 \tag{TC1}
\]
Temperature is absorbed in \(J\) in this section. Write \(\mu^-\) and
\(\mu^+\) for the two spin laws proportional to
\(\exp\{\sum_eJ_e^\pm\sigma_x\sigma_y\}\). Superscripts here order
couplings and do not denote plus boundary conditions.

The standard FK/Edwards--Sokal representation has free bond law
\[
 \varphi_p(\omega)\propto
 2^{k(\omega)}\prod_{e\in E}p_e^{\omega_e}(1-p_e)^{1-\omega_e},
 \qquad p_e=1-e^{-2J_e},
 \tag{TC2}
\]
and independent fair signs on its connected components give \(\mu_J\).
For completeness, summing the joint weight
\(\prod_ep_e^{\omega_e}(1-p_e)^{1-\omega_e}
 1_{\{\omega_e=0\text{ if }\sigma_x\ne\sigma_y\}}\)
over spins gives TC2; summing over bonds gives a factor
\(e^{-2J_e}\) on each disagreeing edge, hence the stated spin law.

There is an ordered bond coupling \(\omega^-\subseteq\omega^+\).
This can be seen directly without an extra infinite-volume assumption.
The conditional chance to open one edge in TC2 is \(p_e\) if its
endpoints are already connected through the other edges, and
\(p_e/(2-p_e)\) otherwise. Both values increase with \(p_e\), and
connectivity only raises the value. Single-edge heat-bath updates with
the same uniform random numbers therefore preserve the order of two
chains. A stationary limit on the finite state space gives the ordered
coupling. Zero couplings follow either by omitting those edges or by
continuity.

Choose deterministic numbers \(r_x\ge0\), not all zero, and set
\[
 R_A=\sum_{x\in A}r_x.
 \tag{TC3}
\]
Condition on the ordered bond pair. Each \(\omega^+\)-cluster \(C\)
is partitioned into \(\omega^-\)-clusters \(A\subset C\). First give
all the fine clusters independent fair signs \(\varepsilon_A\).
For each coarse cluster with \(R_C>0\), independently choose an index
\(I_C\) with
\[
 P(I_C=A\mid\omega^-,\omega^+)=p_A:=R_A/R_C,
 \qquad \tau_C=\varepsilon_{I_C}.
 \tag{TC4}
\]
The choices of indices are independent of all signs. If \(R_C=0\),
choose any one of its fine clusters by a fixed rule instead. Put
\[
 \sigma_x^-=\varepsilon_{A(x)},\qquad
 \sigma_x^+=\tau_{C(x)}.
 \tag{TC5}
\]
Conditionally on the bond pair, the fine signs are independent and fair.
The coarse signs are also independent and fair: different coarse clusters
use disjoint collections of independent signs, and each selected sign
is fair. These facts hold for every bond pair, so they remain true after
conditioning on just one of the two bond configurations. Consequently
TC5 has the exact two Ising marginals in TC1. An arbitrary coupling of
the spin marginals would not give the identities below.

## 2. A positive error kernel and the envelope martingale

Inside a coarse cluster with \(R_C>0\), define
\(\zeta_A=\tau_C-\varepsilon_A\). Conditional expectation in the
rest of this section is over the signs and the selections, with both
bond configurations fixed. Direct calculation gives
\[
 E\zeta_A=0,\qquad
 E(\zeta_A\zeta_B)=
 K^C_{AB}:=1-p_A-p_B+1_{\{A=B\}}.
 \tag{TC6}
\]
This matrix is positive semidefinite because it is a covariance matrix.
It is also entrywise nonnegative: its diagonal is \(2(1-p_A)\), and
for distinct indices \(p_A+p_B\le1\). Errors from different coarse
clusters have zero cross covariance.

Let \(w_x\) be any real source with \(|w_x|\le r_x\), and write
\(W_A=\sum_{x\in A}w_x\). The same coupling, without a new selection
for this source, satisfies
\[
\begin{aligned}
 E\left[\left(\sum_xw_x(\sigma_x^+-\sigma_x^-)\right)^2
       \middle|\omega^-,\omega^+\right]
 &=\sum_C\sum_{A,B\subset C}K^C_{AB}W_AW_B\\
 &\le\sum_C\sum_{A,B\subset C}K^C_{AB}R_AR_B\\
 &=\sum_C\left(R_C^2-\sum_{A\subset C}R_A^2\right).
\end{aligned}
 \tag{TC7}
\]
Terms in zero-mass coarse clusters vanish. The inequality retains signs
until the positive kernel is identified. In particular, it does not
require a covariance Loewner inequality for arbitrary signed sources.

If \(M_r^\pm=\sum_xr_x\sigma_x^\pm\), the construction also gives
\[
 E[M_r^+\mid\omega^-,\omega^+,\sigma^-]=M_r^-.
 \tag{TC8}
\]
Indeed the conditional mean of \(R_C\tau_C\) is
\(\sum_{A\subset C}R_A\varepsilon_A\). Thus the envelope's weighted
magnetization is a martingale across the increase of couplings, including
after the bond variables are forgotten. In particular,
\[
 E(M_r^+-M_r^-)^2
 =V_+(r)-V_-(r),\qquad
 E M_r^+M_r^-=V_-(r),
 \tag{TC9}
\]
where \(V_\pm(r)=E_{\mu^\pm}M_r^2\). Averaging TC7 proves
\[
 \boxed{
 E\left|\sum_xw_x(\sigma_x^+-\sigma_x^-)\right|^2
       \le V_+(r)-V_-(r),\qquad |w|\le r.}
 \tag{TC10}
\]
It follows in particular that the positive-source magnetization laws
increase in convex order. This is a consequence of the explicit
construction, not an assertion of global novelty for convex ordering.

### Hilbert-valued version

Let \(\mathsf E\) be a real Hilbert space and let \(v_x\in\mathsf E\)
satisfy \(\|v_x\|_{\mathsf E}\le r_x\). Replace \(W_AW_B\) in
TC7 by
\(\langle\sum_{x\in A}v_x,\sum_{y\in B}v_y\rangle_{\mathsf E}\).
Its upper bound is \(R_AR_B\). The identical computation proves
\[
 \boxed{
 E\left\|\sum_xv_x(\sigma_x^+-\sigma_x^-)\right\|_{\mathsf E}^2
       \le V_+(r)-V_-(r).}
 \tag{TC11}
\]
One envelope therefore pays a simultaneous vector comparison, and not
just separately chosen couplings for finitely many scalar projections.
If \(\|v_x\|\le C r_x\), the right side is multiplied by \(C^2\);
the selection probabilities TC4 are unchanged.

## 3. Passage to the prescribed infinite free states

Fix \(0\le\beta_-\le\beta_+\le\beta_c\) and use finite free boxes
with \(J_e^\pm=\beta_\pm\). Let now \(r\in\ell^1(\mathbb Z^3)\)
be nonnegative. In each box perform TC3--TC5 with the restricted source.
The pair of spin spaces is compact and metrizable in its product
topology. A subsequence of the finite-box coupled spin laws converges,
and its marginals are exactly the two prescribed infinite free states,
by their defining free-box limits.

For every \(\mathsf E\)-valued array with \(\|v_x\|\le C r_x\),
the series \(\sum_xv_x\sigma_x\) converges absolutely in
\(\mathsf E\), uniformly in the spin configuration. The finite partial
sums approximate it uniformly in norm by the deterministic tail
\(C\sum_{x\notin\Lambda}r_x\). Squared norms and products of such
series are bounded continuous functions of the spins. Consequently
TC9--TC11 pass to this one limiting coupled law. The envelope martingale
passes as well: test TC8 against cylinder functions of \(\sigma^-\),
pass to the limit, then use their density in the corresponding sigma
field. Equivalently the identity holds after conditioning on the entire
fine spin configuration.

The resulting coupling works for every array dominated by this \(r\).
There is no need to select a different subsequence for different arrays:
once the coupled spin law is fixed, each inequality follows by the same
uniform series approximation. This argument also avoids an assumption
about the size of an infinite critical FK cluster. The only state limit
used is the one specified in the original problem.

For the remainder write
\[
 \mu^+=\mu_{\beta_c}^{\mathrm f},\qquad
 \mu^-=\mu_{\beta_c-h}^{\mathrm f},\qquad
 0\le h\le\beta_c/2.
 \tag{TC12}
\]
Here the second state is a homogeneous change of all the original bonds,
not a local deletion or a magnetic tilt.

## 4. The actual homogeneous cooling estimate used in the composition

Set \(w(u)=e^{-|u|^2}\) and
\[
 A_N^2=E_{\mu_{\beta_c}^{\mathrm f}}
       \left(\sum_xw(x/N)\sigma_x\right)^2,
 \quad \chi_j=\sum_{|x|_\infty\le j}G_c(x),\quad j=\lfloor N\rfloor.
 \tag{TC13}
\]
This is the original Gaussian variance normalization. No pure-power
asymptotic for \(A_N\) is presupposed. This batch's separate
[homogeneous-cooling-window](homogeneous-cooling-window-batch-13.md)
manuscript, denoted HC, proves from the actual canonical Stieltjes
spectrum, its axis-to-body comparison, and the inverse spectral thermal
response that
\[
 A_N^2\asymp N^3\chi_j,
\]
\[
 0\le
 \frac{V_c(r_N)-V_{\beta_c-h}(r_N)}{A_N^2}
 \le C_r\min\{1,\sqrt{h\chi_j}\},\qquad r_N(x)=r(x/N),
 \tag{TC14}
\]
for the nonnegative envelopes in its stated Fourier class. The class
includes every nonnegative Schwartz function and the fixed function
\[
 r(u)=(1+|u|^2)^{-4}.
 \tag{TC15}
\]
The constants are uniform for all sufficiently large real \(N\) and
the stated temperature interval. HC also proves \(\chi_j\to\infty\)
and, if the actual classical spectral residue \(L_c\) is zero,
\(\chi_j=o(N^2)\). No sign of \(L_c\) is assumed here.

Only this precise HC interface is adopted below. In particular the
spectral density difference need not be pointwise nonnegative. Positivity
on the left of TC14 uses the positive real-space source. The common
coupling cost in TC10 and TC11 is exactly this real-space variance loss.

## 5. A whole-field Wasserstein estimate in a strong distribution norm

Let \(\mathcal H=1-\Delta+|u|^2\) on \(L^2(\mathbb R^3)\). For an
integer \(s\ge0\), write \(\mathsf E_s\) for the real Hilbert dual
of the completion of Schwartz functions under
\(\|\mathcal H^s f\|_2\). In the real Hermite basis this is
\[
 \|T\|_{\mathsf E_s}^2
   =\sum_{\alpha\in\mathbb N^3}
      (2|\alpha|+4)^{-2s}|T(h_\alpha)|^2.
 \tag{TC16}
\]
Its inclusion into \(\mathcal S'\) with the strong dual topology is
continuous: bounded subsets of \(\mathcal S\) have uniformly bounded
\(\|\mathcal H^s f\|_2\).

For \(q=4\), ordinary Sobolev embedding in three dimensions gives
\[
 |f(u)|\le C(1+|u|^2)^{-q}
       \|(1+|\cdot|^2)^q f\|_{H^2}
 \le C(1+|u|^2)^{-q}\|\mathcal H^{q+1}f\|_2.
 \tag{TC17}
\]
For the last inequality, expansion produces finitely many terms
\(u^a\partial^b f\) of total order \(|a|+|b|\le2q+2\).
Their \(L^2\) norms are bounded by the displayed oscillator norm:
write each coordinate and derivative as a sum of the Hermite raising
and lowering operators, whose products of degree \(d\) have matrix
coefficients bounded by a constant times
\((1+|\alpha|)^{d/2}\). This proves the estimate first on finite
Hermite sums and then by completion. Hence
\[
 \|\delta_u\|_{\mathsf E_5}\le C r(u).
 \tag{TC18}
\]
At each fixed real \(N\), both fields
\[
 \widehat\Phi_N^\pm
   =A_N^{-1}\sum_{x\in\mathbb Z^3}\sigma_x^\pm\delta_{x/N}
 \tag{TC19}
\]
are absolutely convergent series in \(\mathsf E_5\); this follows from
\(\sum_x r(x/N)<\infty\). Apply TC11 with
\(v_x=A_N^{-1}\delta_{x/N}\) and the envelope \(r(x/N)/A_N\).
Combining TC14 and TC18 gives a coupling of the two actual whole fields
such that
\[
 \boxed{
 E\|\widehat\Phi_N^+-\widehat\Phi_N^-\|_{\mathsf E_5}^2
 \le C\min\{1,\sqrt{h\chi_j}\}.}
 \tag{TC20}
\]
In particular their quadratic Wasserstein distance in this Hilbert space
is at most
\[
 C\min\{1,(h\chi_j)^{1/4}\}.
 \tag{TC21}
\]
This is a strong-norm estimate for random distributions with their true
Ising marginals. It does not assert convergence of either marginal as
\(N\to\infty\).

Uniform second moments of the two fields in \(\mathsf E_5\) follow
from the same calculation with the entrywise nonnegative original spin
covariance in place of TC6, and \(V_c(r_N)\le C A_N^2\) from HC.
All fixed real Schwartz mixed moments pass between the two temperatures
when \(h_N\chi_j\to0\). One direct proof expands the difference of
the products, uses TC10 on its one difference factor, and applies
Cauchy--Schwarz to that factor and the product of the others. The latter
product has uniformly bounded second moment by Hölder and the usual
zero-field positive-envelope Wick moment bound at both temperatures.
The estimate obtained this way is \(C(h_N\chi_j)^{1/4}\) for small
\(h_N\chi_j\); any sharper moment estimate proved directly in HC
remains available and is not superseded by this coupling bound.

## 6. The same spin coupling controls a whole dilation interval

Fix \(T>0\) and an integer \(k\ge0\). Keep one temperature
\(\beta_c-h_N\) fixed throughout \(L=Ne^t\), \(0\le t\le T\).
Normalize both fields by the *critical* variance \(A_L\), as in TC19.
The existing original Gaussian amplitude result
[AR10](amplitude-response-batch-10.md), including its fixed-order
logarithmic derivatives, gives
\[
 |\partial_t^j\log A_{Ne^t}|\le C_j\quad(j\ge1\text{ fixed}).
 \tag{TC22}
\]
The fixed-center specialization used here is also carried by
[PC, section 6, PC38](periodic-schur-comparison-batch-12.md).
Because the reference Gaussian and \(G_c\) are nonnegative,
\(A_{Ne^t}\ge A_N\) on this interval.

Repeated derivatives of
\(A_{Ne^t}^{-1}f(x/(Ne^t))\) are finite sums of evaluations of
\((u\cdot\nabla)^j f\), \(j\le k+1\), with coefficients bounded
by TC22. The weighted Sobolev argument in TC17 gives
\[
 |(u\cdot\nabla)^j f(u)|
 \le C_j r(u)\|\mathcal H^{q+j+1}f\|_2,
 \qquad q=4.
 \tag{TC23}
\]
Indeed expanding the weighted derivatives now has total polynomial plus
derivative order at most \(2q+2j+2\). Also
\(r(x/(Ne^t))\le e^{2qT}r(x/N)\). Thus, in the one common Hilbert
space \(\mathsf E_{k+6}\), the coefficients
\(v_{t,x}=A_{Ne^t}^{-1}\delta_{x/(Ne^t)}\) obey
\[
 \|\partial_t^jv_{t,x}\|_{\mathsf E_{k+6}}
 \le C_{k,T}A_N^{-1}r(x/N),
 \qquad 0\le j\le k+1.
 \tag{TC24}
\]
The coefficient series and these derivatives are absolutely and uniformly
summable over \(x\). Apply the infinite-volume construction once using
the right-hand envelope in TC24. It gives, at each \(t\) and for every
such derivative, a mean square error bounded by the right side of TC20.
The one-dimensional Hilbert-valued Sobolev inequality
\[
 \sup_{0\le t\le T}\|F(t)\|^2
 \le C_T\int_0^T(\|F(t)\|^2+\|F'(t)\|^2)\,dt
 \tag{TC25}
\]
then proves
\[
 \boxed{
 E\|t\mapsto\widehat\Phi_{Ne^t}^+
                 -\widehat\Phi_{Ne^t}^-\|
        _{C^k([0,T];\mathsf E_{k+6})}^{\,2}
 \le C_{k,T}\min\{1,\sqrt{h_N\chi_j}\}.}
 \tag{TC26}
\]
The \(C^k\) norm can be the sum or the maximum of its finitely many
derivative suprema; this changes only the constant. The same coupled
spin configurations generate every value of both paths. The assertion
would not follow merely by selecting pointwise optimal couplings at
different dilation parameters.

TC26 also controls every fixed joint record of fields and physical
velocities at finitely many positions in this interval. The mixed-moment
argument following TC21 applies to these records using the common
positive envelope in TC24. For a fixed compact set of complex source
parameters, the corresponding generating functions have the same
vanishing error: use
\(|e^z-e^w|\le|z-w|(e^{\operatorname{Re}z}
+e^{\operatorname{Re}w})\), TC10, and the uniform real sub-Gaussian
envelope bound. Fixed parameter or physical-time derivatives are handled
by the same product expansion. This is an analytic comparison of true
spin observables; no signed-source Lee--Yang statement is used.

## 7. What the comparison permits, and what still has to be proved

If \(h_N\chi_{\lfloor N\rfloor}\to0\), TC20 says the critical and
homogeneously cooled, critically normalized fields have the same possible
limits and the same fixed mixed moments. TC26 states the analogous fact
for their true dilation trajectories on every fixed scale-ratio interval.
If one family converges in the displayed Hilbert space, the other does
too, to the same law, by the explicit coupling and bounded Lipschitz
testing. For a subsequence with convergence only in strong
\(\mathcal S'\), the same implication holds because the error tends
to zero in a continuously embedded Hilbert norm.

On the additional branch \(L_c=0\), HC supplies
\(\chi_j=o(N^2)\). For example
\[
 h_N=(N\sqrt{\chi_j})^{-1}
 \tag{TC27}
\]
satisfies \(h_N\chi_j=\sqrt{\chi_j}/N\to0\), while
\(N^2h_N=N/\sqrt{\chi_j}\to\infty\). Thus TC20--TC26 apply
beyond the classical \(h=o(N^{-2})\) sufficient window on that
branch. The branch itself is not proved here. The construction does not
pay the endpoint \(h_N\chi_j\asymp1\).

Three distinctions remain necessary.

* The cooled state has temperature \(\beta_c-h_N\), depending on
  scale. A theorem at one fixed subcritical temperature cannot be applied
  uniformly to this moving family without its own estimates.
* The comparison is between two temperatures at the same physical scale
  or scale interval. It gives no contraction or signed telescoping bound
  between \(N\) and \(bN\) of the original critical state.
* The envelope martingale concerns that one positive weighted
  magnetization. General signed sources and the whole field have the
  mean square bound TC11; they are not claimed to be a field-valued
  martingale. The selected parent color depends on the envelope.

The original requirement of one fixed exponent and constant, all-mesh
field-law uniqueness, a non-Gaussian witness, the full scalar OS package,
smooth separated kernels, and every finite-image Möbius transformation
therefore remains open.

## 8. Source and formation record

The FK spin-bond representation is classical. Its original attribution
is Edwards--Sokal, *Generalization of the Fortuin--Kasteleyn--Swendsen--Wang
representation and Monte Carlo algorithm*,
[Phys. Rev. D 38 (1988), 2009](https://doi.org/10.1103/PhysRevD.38.2009).
The publisher abstract was read; its PDF was inaccessible through the
retrieval service. A primary contemporary statement and complete short
derivation were read in Hansen--Jiang--Klausen,
[arXiv:2506.10765v1, introduction and Theorem 1.1](https://arxiv.org/html/2506.10765v1),
including the Ising specialization and proof. No other theorem from that
paper is needed. TC2 and the finite-graph monotone heat-bath argument have
been proved again above, fixing the factor \(p=1-e^{-2J}\).

TC3--TC11 were independently formed by root during this batch. This is
not a claim that no earlier literature contains the color selection or
convex-order observation. The checked new peer files are recorded in
this batch's separate read-only audits; they contained local cooling,
classical positive-residue windows, or current-history comparisons, not
the precise envelope coupling and strong trajectory estimate adopted
here. HC's homogeneous window is independently authored and separately
reviewed. Its composition with TC11 is explicitly identified in sections
4--7, rather than relabeled as an independent spectral proof.

No numerical simulation or computer-assisted inequality is used in this
manuscript. Its finite-cluster covariance identity, infinite-volume
passage, Hilbert norm and time derivatives are subject to the separate
nonauthor review recorded in `msg/review-thermal-field-coupling-batch-13.md`.
