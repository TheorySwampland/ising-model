# A growing local critical heating window

Date: 2026-10-12. Unit: **Ising 3.3.2**, batch 104. Author: `survey_early`.
The root agent's editorial contribution is the regularized deterministic
variance upper bound in §1. Independent review is maintained separately.
The original [fixed-lattice problem](../input/problem.md) remains **OPEN**.

[Batch 103][LHC] proves that every fixed bounded local heating of strength
\(s/R^2\) disappears in the original critical spin law. This note makes a
diverging sufficient strength explicit. The new estimate differentiates
the same two-replica trace budget along the actual heated law. A
positive-tail bound for the third centered energy moment then controls
the energy variance up to a strength of order
\(\log\log(1/v_R)\), where \(v_R\to0\) is an upper bound on the original
critical energy variance.

The conclusion remains about a finite local perturbation at each scale.
It neither identifies that law with a homogeneous supercritical state nor
determines the anomalous normalization, non-Gaussian amplitude, uniqueness,
or complete Möbius hierarchy in the original problem.

## 1. Original model, common envelope, and theorem

Keep the prescribed infinite-volume free critical, zero-field,
nearest-neighbor Ising state \(\mu_c\) on \(\mathbb Z^3\), with coupling
\(\beta_c\). Fix \(K,L<\infty\). At every real scale \(R\to\infty\), let
\(F_R\) be any finite set of nearest-neighbor edges with endpoints in a
translate of a cube of diameter at most \(LR\). For an arbitrary
deterministic profile \(|a_{R,e}|\le K\), write
\[
 H_R=R^{-2}\sum_{e\in F_R}a_{R,e}\sigma_e,\qquad
 Y_R=H_R-\mu_cH_R,\qquad g_R(s)=\log\mu_c e^{sY_R},
\]
\[
 d\mu_{R,s}=e^{sY_R-g_R(s)}d\mu_c.                         \tag{1}
\]
The perturbed edge coupling is exactly
\(\beta_c+s a_{R,e}/R^2\). At fixed \(R\), the likelihood is bounded and
local on the entire configuration space.

Choose a fixed larger macroscopic cube \(\mathcal B_R\) such that an
integer translate contains every permitted support after enlarging the
diameter by a constant depending only on \(L\). Let \(F_{\mathcal B_R}\)
include every nearest-neighbor edge touching this cube, and define the
common nonnegative envelope
\[
 E_R=K R^{-2}\sum_{e\in F_{\mathcal B_R}}\sigma_e,\qquad
 v_R=\max\{\operatorname{Var}_{\mu_c}E_R,\ R^{-1}\}.         \tag{2}
\]
The all-zero case \(K=0\) is immediate. The remaining discussion permits
\(K>0\). Translation invariance and GKS positivity of the energy
covariances give
\[
 \operatorname{Var}_{\mu_c}H_R^\pm
 \le\operatorname{Var}_{\mu_c}E_R\le v_R,
\]
where \(H_R^\pm\) use the nonnegative coefficient parts \(a_{R,e}^\pm\).
The critical native energy-collapse input adopted in [LHC, §1][LHC]
gives \(v_R\to0\). The term \(R^{-1}\) in (2) is only a choice of upper
bound; it asserts no new lower bound on the actual energy variance.

For every nonnegative profile, put
\[
 A_R(x,y)=R^{-2}a_{R,\{x,y\}}\quad\text{on its selected edges},
 \qquad H_R=\tfrac12\sigma^{\mathsf T}A_R\sigma.
\]
All covariance matrices below are restricted to the finite endpoint set.
The infrared shell estimate already proved in [LHC, §6][LHC] gives one
constant \(C=C(K,L)\ge1\), independent of the scale and profile, such that
\[
 T_{R,0}:=\operatorname{Tr}
      (G_c^{1/2}A_RG_c^{1/2})^2\le C.                     \tag{3}
\]
Indeed each row of \(A_R\) has at most six entries, and the bound reduces
to \(R^{-4}O(R^3)\sum_{|x|\le O(R)}(1+|x|)^{-2}=O(1)\).

Fix \(0<\theta<1\), and define
\[
 \lambda=(2\sqrt{2C})^{-1},\qquad
 B_*=512C,\qquad \kappa=4\sqrt{2C},\qquad
 \ell_R=\log(B_*/v_R),
\]
\[
 h_R=\frac{\theta}{\kappa}\log\ell_R,\qquad
 U_R(t)=B_*\exp\{-\ell_R e^{-\kappa t}\}.                  \tag{4}
\]
These quantities are used for all sufficiently large \(R\), when
\(0<v_R<1\). In particular
\[
 h_R\longrightarrow\infty,\qquad
 h_R=O(\log\log R)=o(R^2),\qquad
 U_R(h_R)=B_*e^{-\ell_R^{1-\theta}}\longrightarrow0.        \tag{5}
\]
The upper bound in (5) follows from \(v_R\ge R^{-1}\).

**Theorem GLH.** With the critical energy-collapse and infrared inputs
just specified adopted, the following statements hold uniformly over the
profiles, translated supports, and all real scales above.

For every nonnegative profile and \(0\le s\le h_R/2\),
\[
 \boxed{
 \chi^2(\mu_{R,s}\Vert\mu_c)
 \le \exp\{2s^2U_R(2s)\}-1\longrightarrow0.}              \tag{6}
\]
On the larger interval \(0\le t\le h_R\), the variance of \(H_R\) in the
actual heated law is at most \(U_R(t)\). The original mean shift is at most
\(tU_R(t)\), and the trace budget differs from its original value by \(o(1)\).

For arbitrary signed profiles, both directions of \(\chi^2\), both relative
entropies, and full-configuration TV tend to zero uniformly for
\[
 \boxed{|s|\le h_R/4.}                                    \tag{7}
\]
The signed comparison requires component heating at \(4|s|\) and a cooling
path through \(8|s|\). The latter is at most \(2h_R\); (5) pays
nonnegativity of every invoked physical coupling for large \(R\).

Every fixed positive or negative likelihood moment, in either direction,
tends to one on the smaller window \(|s_R|=o(h_R)\). At a fixed multiple of
\(h_R\), the precise moment-order budget in §5 must be retained. The theorem
does not assert all moment orders at the largest coefficient in (7).

## 2. Exact derivatives under the actual heated law

Temporarily suppress \(R\), fix a nonnegative profile matrix \(A\), and set
\[
 H=\tfrac12\sigma^{\mathsf T}A\sigma,\quad
 m_s=\mu_sH,\quad Y_s=H-m_s,\quad v_s=\mu_sY_s^2,
\]
\[
 G_s(x,y)=\mu_s\sigma_x\sigma_y,\quad
 B_s=G_s^{1/2}AG_s^{1/2},\quad T_s=\operatorname{Tr}B_s^2.
\]
The original centered normalizer is
\(g_0(s)=\log\mu_0e^{s(H-m_0)}\). At each fixed scale, \(H\) is bounded
and local, so
\[
 g_0'(s)=m_s-m_0,\qquad g_0''(s)=v_s,\qquad
 m_s'=v_s,\qquad v_s'=\mu_sY_s^3.                          \tag{8}
\]
These are exact derivatives of the actual normalized likelihood.

All couplings remain nonnegative for \(s\ge0\), and zero field is
preserved. Thus the finite repeated-label Wick and Gaussian quadratic
comparisons used in [LHC, §§3–4][LHC] apply again at every heated base.
Their finite-graph statement has no upper restriction \(J\le\beta_c\).
The matrix \(A\) is entrywise nonnegative but need not be positive
semidefinite. In the infinite case, the inequalities pass from outer free
boxes at each fixed local scale and parameter. The bounded local
likelihood then permits the derivatives in (8) directly in the prescribed
infinite state.

For independent replicas \(\sigma,\tau\) with law \(\mu_s\), put
\(Z=\sigma^{\mathsf T}A\tau\). The already established contractions give
\[
 \mathbb E Z^2=T_s,\qquad
 \mathbb E Z^4
 \le3T_s^2+6\operatorname{Tr}B_s^4\le9T_s^2.
\]
Differentiating this expectation under the actual product likelihood gives
\[
 T_s'=\mathbb E[Z^2(Y_s(\sigma)+Y_s(\tau))].
\]
The two centered energies are independent. Cauchy–Schwarz therefore yields
the new differential estimate
\[
 \boxed{|T_s'|\le3\sqrt2\,T_s\sqrt{v_s}.}                  \tag{9}
\]
No derivative of \(G_s^{1/2}\) is needed. No inequality for a Laplace
transform is differentiated here.

## 3. A positive-tail bound for the energy curvature

Suppose for the moment that \(T_s\le2C\) and \(v_s\le1\).
The Gaussian quadratic estimate at this actual base, with
\(b_s=\|B_s\|_{\rm op}\le\sqrt{T_s}\), is
\[
 0\le \log\mu_s e^{uY_s}
 \le\frac{u^2T_s}{4(1-u b_s)}
 \qquad(u\ge0,\ u b_s<1).
\]
At \(u=\lambda\) from (4), it gives
\[
 \mu_s e^{\lambda Y_s}\le M,\qquad M=e^{1/8},              \tag{10}
\]
because \(\lambda b_s\le1/2\).

Here is the elementary tail estimate with its constants retained.
Set \(X=\lambda Y_s\) and \(c_3=216/e^3\). For every \(a\ge0\),
\[
 \begin{split}
 \mu_sX_+^3
 &\le a\,\mu_sX^2+\mu_s[X^3;X>a]\\
 &\le a\lambda^2v_s+c_3M e^{-a/2}.                        \tag{11}
 \end{split}
\]
Indeed \(\sup_{x\ge0}x^3e^{-x/2}=216/e^3\), and on \(x>a\),
\(e^{x/2}\le e^{-a/2}e^x\).

For \(0<v_s\le1\), choose
\(a=2\log(c_3M/(\lambda^2v_s))>0\). Then
\[
 \begin{split}
 \mu_sY_{s,+}^3
 &\le\frac{v_s}{\lambda}
        \left[1+2\log\frac{c_3M}{\lambda^2v_s}\right]\\
 &\le\kappa v_s\log(B_*/v_s).                             \tag{12}
 \end{split}
\]
The last inequality uses
\(B_*=64/\lambda^2\ge e^{1/2}c_3M/\lambda^2\) and
\(\kappa=2/\lambda\). Since the negative tail can only decrease the third
centered moment, (8) gives
\[
 \boxed{v_s'\le\kappa v_s\log(B_*/v_s).}                  \tag{13}
\]
The energy variance can increase or decrease; no monotonicity is assumed.

If \(v_0=0\), then \(H\) is almost surely constant and all its tilts are
identical. Otherwise the bounded local tilted laws are mutually
equivalent, so \(v_s>0\) for every finite parameter and the logarithms in
the following argument are legitimate.

## 4. Explicit continuation and return to the original center

Assume \(T_0\le C\) and \(0<v_0\le v_R<1\).
While the two bounds \(T_s\le2C\) and \(v_s\le1\) hold, (13) gives
\[
 \frac d{ds}\log(B_*/v_s)
 \ge-\kappa\log(B_*/v_s).
\]
Consequently
\[
 v_s\le B_*\exp\{-\ell_R e^{-\kappa s}\}=U_R(s).           \tag{14}
\]
Combining (9) with Grönwall yields
\[
 T_s\le T_0
   \exp\left\{3\sqrt2\int_0^s\sqrt{U_R(u)}\,du\right\}
 \le C\exp\{3\sqrt2\,s\sqrt{U_R(s)}\}.                    \tag{15}
\]

For any proposed horizon \(h\), the explicit conditions
\[
 U_R(h)<1,\qquad
 3\sqrt2\,h\sqrt{U_R(h)}<\log2                            \tag{16}
\]
pay both bounds throughout \([0,h]\). To see this, stop at the first time
that \(v_s=1\) or \(T_s=2C\). Equations (14) and (15), valid up to that
time, exclude either event under (16). Continuity completes the argument.

For \(h=h_R\), (5) gives
\[
 U_R(h_R)=B_*e^{-\ell_R^{1-\theta}},\qquad
 h_R\sqrt{U_R(h_R)}\longrightarrow0,
\]
so (16) holds for large \(R\). This validates the entire growing interval.
In particular
\[
 0\le T_s-T_0
 \le T_0\left[
     e^{3\sqrt{2B_*}\,h_R e^{-\ell_R^{1-\theta}/2}}-1
       \right]=o(1),\qquad 0\le s\le h_R.                \tag{17}
\]
The lower sign follows from GKS applied to the nonnegative-coefficient
trace. The upper estimate itself did not require that sign.

The return to the original mean is now an exact integration, including
every centering shift:
\[
 \boxed{
 0\le m_s-m_0=\int_0^s v_u\,du\le sU_R(s),\qquad
 0\le g_0(s)=\int_0^s(s-u)v_u\,du\le\tfrac12s^2U_R(s).}    \tag{18}
\]
Therefore, whenever \(0\le S\le h_R/2\),
\[
 \chi^2(\mu_S\Vert\mu_0)
 =e^{g_0(2S)-2g_0(S)}-1
 \le e^{2S^2U_R(2S)}-1.
\]
This proves (6) relative to the original critical law. Continuation merely
to \(S\) would not pay its original-base second likelihood moment.

For later use, write
\[
 P_R=\tfrac12h_R^2 B_*e^{-\ell_R^{1-\theta}}
       \longrightarrow0.
\]
We have proved \(0\le g_R(u)\le P_R\) for every nonnegative profile and
\(0\le u\le h_R\).

## 5. Cooling, signed profiles, and parameter budgets

For a nonnegative profile, all cooling couplings through \(2h_R\) are
nonnegative for large \(R\), because
\[
 \frac{2K h_R}{R^2}\longrightarrow0.
\]
GKS gives \(G_{-u}\le G_c\) entrywise. The nonnegative-coefficient trace is
therefore at most \(T_0\le C\) throughout that cooling path. The variance
consequence at parameter zero of the Gaussian quadratic comparison gives
\(\operatorname{Var}_{\mu_{-u}}H\le C/2\). Integration from zero yields
\[
 0\le g_0(-u)\le C u^2/4,\qquad0\le u\le2h_R.
\]
Using the original variance \(v_0\le v_R\), rather than assuming variance
monotonicity, Cauchy–Schwarz gives for \(0\le u\le h_R\)
\[
 \begin{split}
 0\le g_0(-u)
 &\le u\,\mu_0[|Y_0|(1+e^{-uY_0})]\\
 &\le u\sqrt{v_R}\left(1+e^{Cu^2/2}\right)\\
 &\le C_R:=h_R\sqrt{v_R}\left(1+e^{C h_R^2/2}\right)
       \longrightarrow0.                               \tag{19}
 \end{split}
\]
The exponential factor in (19) uses the cooling Laplace estimate at
\(2u\), so the doubled cooling horizon is necessary. Its convergence
follows from
\(h_R^2=O((\log\log(1/v_R))^2)=o(\log(1/v_R))\).

Now split the original signed profile as
\(H_R=H_R^+-H_R^-\), centering both parts under the same \(\mu_c\).
For every \(|u|\le h_R/2\), Jensen and Hölder give
\[
 0\le g_R(u)
 \le\tfrac12\left[g_R^+(2u)+g_R^-(-2u)\right]
 \le\tfrac12(P_R+C_R).                                   \tag{20}
\]
The role of the two components is interchanged when \(u<0\); the same
upper bound applies. Thus, for \(|s|\le h_R/4\),
\[
 \begin{split}
 \chi^2(\mu_{R,s}\Vert\mu_c)
   &=e^{g_R(2s)-2g_R(s)}-1,\\
 \chi^2(\mu_c\Vert\mu_{R,s})
   &=e^{g_R(s)+g_R(-s)}-1
 \end{split}
 \quad\le e^{P_R+C_R}-1\longrightarrow0.                 \tag{21}
\]
The forward expression invokes component negative parameters at
\(4|s|\); the estimate for those parameters uses a cooling path through
\(8|s|\le2h_R\). This tracks the entire signed comparison in the actual
ferromagnetic range. The standard bounds
\(D(P\Vert Q)\le\log(1+\chi^2(P\Vert Q))\) and
\(\operatorname{TV}(P,Q)\le\tfrac12\sqrt{\chi^2(P\Vert Q)}\)
complete (7).

For the actual likelihood \(L_{R,s}=d\mu_{R,s}/d\mu_c\) and real \(p\),
the exact moment formulas remain
\[
 \begin{split}
 \mu_c L_{R,s}^p
    &=e^{g_R(ps)-p g_R(s)},\\
 \mu_{R,s}L_{R,s}^{-p}
    &=e^{g_R((1-p)s)+(p-1)g_R(s)}.                       \tag{22}
 \end{split}
\]
In particular both tend to one for a fixed \(p\) whenever
\[
 2\max\{1,|p|,|1-p|\}\,|s_R|\le h_R
\]
eventually. This condition pays the component parameter multipliers in
(20). The choice \(|s_R|=o(h_R)\) satisfies it for every fixed \(p\).
There is no passage from a fixed-order likelihood comparison to all
orders at the largest permitted strength.

Full-configuration TV passes to every deterministic observation map.
The Cauchy–Schwarz and absolute-source-envelope inequality in
[LHC, §7][LHC] also transfers every already bounded fixed mixed source
moment on these windows, using the same critical normalization. It
does not prove bounded moments at an unknown anomalous exponent.

## 6. Dependency, novelty, and remaining scope

The substantial original-model inputs are exactly those adopted and
delimited in [batch 103][LHC]: critical energy variance collapse, the
pointwise infrared bound, finite repeated-label Wick domination and its
Gaussian quadratic consequence, and GKS with their free-volume passages.
The energy-collapse branch chain there includes the repository's Euclidean
tangent and Coulomb Gaussian arguments; this note does not independently
recertify those upstream theorems.

The underlying finite Gaussian quadratic comparison is credited in LHC to
equal-status unit 3.3.7, work/thermal-geometry.md, TG6–TG11, frozen main
`070dcdf05c3784093e896738009e50a0c6670f56`, blob
`cad1cff7bacbfdcd507762a877721fff029dbc47`.
It applies at every finite nonnegative heated coupling, including repeated
labels and indefinite profile matrices.

The additions in this batch are (9), the quantitative third-moment bound
(11)–(13), the explicit two-bound continuation (14)–(17), and the resulting
growing original-law likelihood window with its center and parameter
multipliers retained. The regularization in (2) makes the growing cooling
range admissible without adding a separate physical lower-bound lemma.
No rate for the actual critical energy variance is invented, and no
optimality of the \(\log\log(1/v_R)\) sufficient window is claimed.

The original fixed-power non-Gaussian conformal-limit problem remains
open. This result controls a finite local perturbation at each scale. It
does not remove finite-box boundary errors, prove a homogeneous
supercritical comparison, or reach the much larger actual source-variance
crossover scale.

[LHC]: https://github.com/TheorySwampland/ising-model/blob/4af10b00ac22092d1e9f75960ca2123916ded156/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-energy-heating-continuation.md

