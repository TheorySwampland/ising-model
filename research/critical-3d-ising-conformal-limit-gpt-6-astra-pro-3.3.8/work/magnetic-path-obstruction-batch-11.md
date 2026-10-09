# Critical bubble divergence forces infinite exact magnetic path entropy

Unit **Ising 3.3.8**, batch 11. Author **root / Lacia**.
Date 2026-10-09 UTC. Status: complete post-freeze composition, requiring a
separate complete nonauthor review. PF's original author is flow11; the
critical bubble theorem is due to Duminil-Copin and Panis.

This note strengthens one special case of the newly reviewed PF path bound.
For a fixed nonzero nonnegative summable source, any nonconstant nonnegative
amplitude protocol has infinite **whole microscopic path** relative entropy
against the matching unit-attempt single-site heat bath if every time marginal
is required to equal the prescribed magnetic Gibbs tilt. Every individual
time marginal remains equivalent to the zero-field measure. There is no
contradiction between these two assertions.

The statement concerns a specified dynamic realization of a magnetic path.
It does not rule out the original static critical scaling limit, imply that
macroscopic field paths are singular, or settle normalized physical width
transport with its signed coefficient derivative.

## 1. Original model and the exact primary input

Let μ₀ be the prescribed free zero-field critical nearest-neighbor Ising
state on Z³ and G(x−y)=E₀σ_xσ_y. Duminil-Copin and Panis prove

\[
                 \sum_{x\in\mathbb Z^3}G(x)^2=\infty.
 \tag{MP1}
\]

The primary source is *New lower bounds for the (near) critical Ising and
φ⁴ models' two-point functions*,
[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), dated
10 January 2025. Theorem 1.8 applies to d=3,4 and their infinite-volume
free state. Its displayed model (1.1), Ising specialization and limiting
prescription match the present model. Its critical parameter is the same
sharpness threshold, and the statement needs no assumed critical exponent.
Remark 1.9 further gives, in d=3,

\[
 B_{16n}^2\ge c\log n,\qquad
 B_R=\sum_{|x|_\infty\le R}G(x)^2.
 \tag{MP2}
\]

Root directly read the primary model and sharp-length context at rendered
lines 40–108, Theorem 1.3 and its full displayed derivation at 110–141,
and the complete Theorem 1.8 proof and Remark 1.9 at 215–254. The proof
uses Cauchy–Schwarz and MMS shell comparison to bound the denominator of
Theorem 1.3 by Cn³/²√B_{4n}; a finite limiting bubble would then force
a harmonic shell divergence. Theorem 1.2 is the cited proved antecedent;
root does not claim a new full reading or reproving of its entire reflected
current proof or the φ⁴ extension. Only MP1 is necessary below. MP2
quantifies a finite spatial witness; the stronger peer Hardy rate is not
adopted for this composition.

## 2. A finite-graph covariance comparison under a summable positive field

For h≥0 with ||h||₁<∞ set μ_h=e^{S_h−p(h)}μ₀ as in PF2. Then

\[
 \boxed{\operatorname{Cov}_{\mu_h}(\sigma_x,\sigma_y)
                  \ge e^{-2\|h\|_1}G(x-y).}
 \tag{MP3}
\]

The constant is for the fixed actual summable field; it is not asserted
uniform in a growing observation scale.

**Proof.** First use a finite free box Λ and its nonnegative field h.
The ordinary q=2 Edwards–Sokal representation adds one ghost vertex with
spin fixed to +1 and a ghost edge from x of parameter p_x=1−e⁻²ʰˣ.
Ordinary nearest-neighbor edges have parameter 1−e⁻²ᵝᶜ. Its edge law
has weight 2 to every connected component not containing the ghost and
weight 1 to the ghost component. This finite random-cluster law is FKG:
its cluster-count lattice condition at q=2 and its product edge factors
give positive association of increasing edge events.

Write C_x for the event that x connects to the ghost. Conditional cluster
coloring gives

\[
 E_h\sigma_x=\phi_h(C_x),\qquad
 E_h\sigma_x\sigma_y
 =\phi_h(x\leftrightarrow y,\ C_x^c)
                         +\phi_h(C_x\cap C_y).
 \tag{MP4}
\]

Consequently their covariance is at least the first probability, since
the covariance of the increasing ghost events C_x,C_y is nonnegative.
Let E be the event that **every ghost edge is closed**. A random-cluster
edge, conditional on all other edges, has opening probability either p
or p/(2−p), and therefore at most p. Successively closing the finitely
many ghost edges gives

\[
 \phi_h(E)\ge\prod_{x\in\Lambda}(1-p_x)
                         =e^{-2\sum_{x\in\Lambda}h_x}.
 \tag{MP5}
\]

Conditioned on E, the ordinary edge law is exactly the zero-field free
random-cluster law on Λ. The ghost is isolated and its weight is a
constant. Thus

\[
 \operatorname{Cov}_{\mu_{\Lambda,h}}(\sigma_x,\sigma_y)
 \ge\phi_h(x\leftrightarrow y,E)
 \ge e^{-2\sum_\Lambda h_x}G_\Lambda(x,y).
 \tag{MP6}
\]

Pass through increasing free boxes, using h restricted to each box.
The bounded ℓ¹ tails make the magnetic densities converge uniformly after
finite-source truncation; local free expectations converge to the prescribed
state. Hence the tilted spin expectations and G_Λ converge to the quantities
in MP3, while Σ_Λh→||h||₁. This proves MP3 without defining an
unpaid infinite ghost event or invoking a new infinite-volume Gibbs law. ∎

The proof is an elementary finite FK comparison. It uses h≥0 essentially;
no arbitrary-sign field covariance domination is asserted. Its role here
is to preserve the known original bubble under a fixed positive magnetic
perturbation, not to prove the bubble theorem again.

## 3. Infinite path information for changing one positive amplitude

Fix a nonzero f≥0 in ℓ¹(Z³), a finite T>0, and a nonconstant
θ∈C²([0,T]) with θ_s≥0. Put

\[
 h_s=\theta_sf,\quad F=\|f\|_1,\quad
 \mathbf Q^h=\text{PF's matching unit-attempt single-site heat bath,
 started from }\mu_{h_0}.
 \tag{MP7}
\]

Consider any law P on the same coordinatewise càdlàg spin-path space
whose marginal at every time s is μ_{h_s}. There is no Markov or bounded
controlled-rate assumption on P.

### Theorem MP-A

\[
                         \boxed{H(\mathbf P\mid\mathbf Q^h)=\infty.}
 \tag{MP8}
\]

**Proof.** Choose one y with f_y>0. By differentiation of the bounded
magnetic tilt and then MP3, for every x and s,

\[
 \dot M_x(s)=\dot\theta_s\sum_zf_z
                 \operatorname{Cov}_{h_s}(\sigma_x,\sigma_z),
 \quad
 |\dot M_x(s)|\ge |\dot\theta_s|e^{-2\theta_sF}f_yG(x-y).
 \tag{MP9}
\]

The signs cause no cancellation: all coefficients f_z and all covariances
are nonnegative; a negative θ̇ reverses all terms together. The sums and
derivatives pass by ℓ¹ boundedness. Also
|Ṁ_x(s)|≤2F sup|θ̇|=:D₀ and 0<\bar v_x(h_s)≤1.
The reviewed PF16/PF15 lower bound therefore yields, for every finite R,

\[
 H(\mathbf P\mid\mathbf Q^h)
 \ge \frac1{4(1+D_0)}
       \int_0^T\sum_{|x-y|_\infty\le R}|\dot M_x(s)|^2ds
 \ge
 \frac{f_y^2 e^{-4F\max_s\theta_s}}{4(1+D_0)}
             B_R\int_0^T|\dot\theta_s|^2ds.
 \tag{MP10}
\]

Nonconstant C² θ has strictly positive last integral. The prefactor is
strictly positive for this fixed source and protocol. Taking R→∞ and
using MP1 proves MP8. In particular the result is valid even when θ_T=θ_0
but the protocol is a nonconstant loop. The entire marginal condition,
not just the endpoint distance, detects this cost. ∎

For a Gaussian f=g_{L,c}/A_c(L), the theorem applies at every fixed
L>0 and every fixed real center. The same proof applies to a fixed nonzero
finite-support positive source. It is not limited to large-source asymptotics.
Equation MP2 makes the finite-R witness in MP10 at least a positive
protocol-dependent multiple of √log R for large R. Nothing here makes
that coefficient uniform as L→∞.

## 4. What the infinite cost means, and what it does not mean

For every fixed summable h,

\[
 e^{-2\|h\|_1}\le\frac{d\mu_h}{d\mu_0}
                         \le e^{2\|h\|_1}.
 \tag{MP11}
\]

In particular every time marginal in MP8 is equivalent to μ₀, and its
static relative entropy is finite. For two endpoints on this amplitude
family even the elementary bounded-variance argument gives

\[
 D(\mu_{\theta_Tf}\Vert\mu_{\theta_0f}),\quad
 D(\mu_{\theta_0f}\Vert\mu_{\theta_Tf})
 \le\tfrac12(\theta_T-\theta_0)^2F^2.
 \tag{MP12}
\]

Indeed the pressure Hessian along the line is Var(S_f)≤F², and the
two entropy Taylor weights each integrate to 1/2. The infinite cost is
therefore a statement about exact moving marginals on the entire infinite
spatial path space relative to the specified local clock. Infinite relative
entropy alone does not imply mutual singularity of path laws, and neither is
asserted or needed here.

There are two distinct limits. MP8 fixes the source and protocol and then
lets the spatial witness radius R grow without bound. For a critical
Gaussian source F=B_L increases with L; the factor in MP10 can decrease
exponentially in F. One cannot substitute R≈L and obtain a uniform
macroscopic information lower bound from MP10. PF's susceptibility estimate
continues to provide its separate useful finite-scale constraint.

The nonnegative **fixed source** amplitude protocol is also essential to
the displayed proof. For the variance-normalized width path a_L, the
coefficient derivative changes sign, so MP9 does not follow by the same
argument. No infinite-cost theorem for that general signed physical tangent
is stated. MP8 establishes neither a dynamic critical exponent nor a
prohibition on a different reference clock or a coarser path observation.

The full original non-Gaussian conformal-limit problem remains open. This
composition prevents one exact, low-information local-transport shortcut;
it does not replace the missing signed amplitude cancellation or full-field
law selection.

## 5. Attribution and acceptance record

PF7–PF16 are the new flow11 theorem, fully read and independently reviewed
by root in [review-physical-flow-batch-11.md](../msg/review-physical-flow-batch-11.md)
before this composition. The PF main and author log remain unchanged;
their original freeze correctly said that they had not adopted critical
bubble divergence. That historical boundary is not overwritten here.

The suggestion to inspect the bubble came from root's post-freeze review of
PF16. geometry11 supplied the precise already verified primary location and
the stronger 3.3.3 Hardy-source metadata. Root directly checked the primary
scope and short bubble proof as recorded in §1. The stronger peer Hardy
theorem and its proof/review were not read or adopted as premises of MP8.
This credits both the published bubble theorem and the source-navigation help
without calling the latter an independent review of the new ghost/path
composition. The finite ghost calculation and composition MP3–MP12 are
fully provided above.

New mathematical programs: zero. Old checker reruns: zero. A complete
nonauthor review of this separate composition is required before treating it
as an accepted batch result. No extra independence vote is assigned to the
underlying PF theorem by reviewing its composition again.
