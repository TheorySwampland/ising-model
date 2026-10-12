# Finite even-source extensions of complete current transport

Date: 2026-10-12 UTC. Unit: Ising 3.3.2. Formation author of this extension:
`current_transport`. Root read the complete extension and incorporated the
independent reviewer's required clarification of the one-direction event
conditioning budget in section 4. This extension has its own
[complete independent review](review-finite-even-source-current-transport.md).
It preserves the authorship of the starting CT manuscript.

The starting complete current transport theorem CT was formed by
`survey_middle`, following `survey_late`'s direction and power-parameter
mechanism, and independently reviewed as a composition by `survey_early`.
The frozen original manuscript had 18288 bytes and Git blob
`1d317e1c9750c4893fda310aa44fc7dff6b7af4e`; its
[canonical text](local-energy-full-current-transport.md) and
[review](review-local-energy-full-current-transport.md) identify the purely
editorial publication changes.
The present author read all CT1–CT22, its full independent review and author
acceptance, and the canonical LHC and GLH proofs. For the construction used
below, the credited unit 3.3.6 `current-fk-completion.md`, F4 and F15–F16,
F21–F23 were also read with their surrounding arguments.

The substantial critical energy-collapse ancestry is the one declared by
LHC and GLH. This draft does not reprove or independently recertify it.
The original fixed-power non-Gaussian conformal-limit problem remains open.

## 1. Parameters and the inherited spin estimate

Use CT's original free critical nearest-neighbor Ising state on Z^3, with
couplings \(J_e=\beta_c>0\), and its finite local perturbation
\[
 d_e=s_R a_{R,e}/R^2,\qquad |a_{R,e}|\le K,
 \qquad \operatorname{supp}d\subseteq F_R,
 \qquad |F_R|=O_L(R^3).
 \tag{ES1}
\]
The endpoints lie in a translate of a cube of diameter at most \(LR\).
All fixed-order transformed couplings below are positive for large \(R\).
Write
\[
 F(b)=\log\mu_J e^{\sum_e b_e\sigma_e},\qquad
 L_b=e^{\sum_e b_e\sigma_e-F(b)},\qquad
 \epsilon(b)=\|L_b-1\|_{L^2(\mu_J)}.
\]
Let \(g_R(t)\) be the centered spin log transform in LHC and GLH, so
\[
 F(pd)-pF(d)=g_R(ps_R)-p g_R(s_R),\qquad
 \epsilon(pd)^2=e^{g_R(2ps_R)-2g_R(ps_R)}-1.
 \tag{ES2}
\]
For fixed real \(p\), retain the exact power parameter and its count cost:
\[
 d_e^{[p]}=J_e[(1+d_e/J_e)^p-1],\qquad
 D_p=\sum_e|d_e^{[p]}-pd_e|
 \le C_{p,K,L}s_R^2/R.
 \tag{ES3}
\]
The last bound is Taylor's theorem on \(|d_e/J_e|\le1/2\). Its presence is
essential: the current edge activities are powers of \(J_e\), so the
parameter produced by a likelihood moment is \(d^{[p]}\), not \(pd\).

The following statements use LHC for bounded \(s_R\), or GLH for
\(|s_R|=o(h_R)\). In the latter case \(h_R=O(\log\log R)\), so
\(D_p\to0\). All real scales and the original uniformity in profiles and
translated supports are retained.

## 2. An arbitrary fixed even number of random source marks

Fix integers \(m,k\ge1\), and let \(w=w_R\ge0\) be a nonzero summable
source, with no constraint on its size, location or shape. Put
\[
 X=\sum_x w_x\sigma_x,\qquad V_J=\mu_JX^2,\qquad
 Q_J=\mu_JX^{2m}.
\]
Draw \(2m\) ordered marks \(\boldsymbol x=(x_1,\ldots,x_{2m})\) with law
\[
 \pi_J(\boldsymbol x)=
 \frac{(\prod_{i=1}^{2m}w_{x_i})\,
       \mu_J(\prod_{i=1}^{2m}\sigma_{x_i})}{Q_J}.
 \tag{ES4}
\]
GKS makes every numerator nonnegative. Repeated marks remain in this law.
Let \(A(\boldsymbol x)=\{x_1\}\triangle\cdots\triangle\{x_{2m}\}\).
Conditional on the marks, sample one original current with source set
\(A(\boldsymbol x)\), together with \(k-1\) independent original vacuum
currents. Retain the entire marked integer record. Call its law
\(\mathscr P_{J,w}^{(m,k)}\).

On a finite free graph, current expansion gives its exact mass
\[
 \frac{\prod_i w_{x_i}}{z_0(J)^k Q_J}
 \mathbf1_{\partial n_1=A(\boldsymbol x)}
 \prod_{j=2}^k\mathbf1_{\partial n_j=\varnothing}
 \prod_{j=1}^k\omega_J(n_j).
 \tag{ES5}
\]
Indeed the source-current partition function cancels only after multiplying
by the actual mark weight ES4. With \(N_e=\sum_j n_{j,e}\), the full law
derivative and its exact moments are therefore
\[
 \mathcal R_d=e^{-kF(d)}\frac{Q_J}{Q_{J+d}}
                  \prod_e(1+d_e/J_e)^{N_e},
\]
\[
 \boxed{
 E_{\mathscr P_{J,w}^{(m,k)}}\mathcal R_d^p
 =e^{k[F(d^{[p]})-pF(d)]}
   \frac{Q_{J+d^{[p]}}/Q_J}{(Q_{J+d}/Q_J)^p}.}
 \tag{ES6}
\]
These formulas retain all even counts, all unmarked components and the
original source correlators. They are CT3–CT5 with a different positive
spin source functional.

### Uniform payment of the higher source normalizer

Jensen for the nonnegative random variable \(X^2\), followed by the
repeated-label Wick upper bound, gives
\[
 Q_J\ge V_J^m>0,\qquad
 \mu_JX^{4m}\le(4m-1)!!\,V_J^{2m}.
\]
Consequently, with the fixed constant
\[
 K_m=\sqrt{(4m-1)!!-1},
\]
one has
\[
 \operatorname{Var}_{\mu_J}(X^{2m}/Q_J)\le K_m^2,
 \qquad
 \left|\frac{Q_{J+b}}{Q_J}-1\right|\le K_m\epsilon(b).
 \tag{ES7}
\]
The second inequality is Cauchy–Schwarz applied to
\(\mu_J[(L_b-1)(X^{2m}/Q_J-1)]\). Its constants are uniform in the whole
source class. For \(m=1\), it reproduces CT9 with \(K_1=\sqrt2\).

If \(K_m\epsilon(b)\le1/2\), then
\[
 \left|\log(Q_{J+b}/Q_J)\right|\le2K_m\epsilon(b).
 \tag{ES8}
\]
For any finite remainder \(r\), the spin likelihood between \(J+b+r\)
and \(J+b\) lies between \(e^{-2\|r\|_1}\) and \(e^{2\|r\|_1}\).
Since \(X^{2m}\ge0\) pointwise, this pays
\[
 |F(b+r)-F(b)|\le\|r\|_1,\qquad
 \left|\log\frac{Q_{J+b+r}}{Q_{J+b}}\right|\le2\|r\|_1.
 \tag{ES9}
\]
Combining ES2–ES9, whenever the two linear source errors are at most
one half, yields
\[
 \boxed{
 \begin{split}
 |\log E\mathcal R_d^p|
 &\le k[g_R(ps_R)+|p|g_R(s_R)]+(k+2)D_p\\
 &\quad+2K_m[\epsilon(pd)+|p|\epsilon(d)].
 \end{split}}
 \tag{ES10}
\]

**Even-mark transport conclusion.** For fixed \(m,k\), all fixed real
likelihood moments in either direction tend to one, uniformly over the
entire stated source and perturbation classes. Both chi-square divergences,
both relative entropies, TV and every fixed finite \(L^p\) likelihood error
tend to zero on the entire original marked-current configuration space.
This follows from ES10 by exactly the original-base argument in CT13–CT15.
For a specified forward order \(p\), the sufficient GLH budget remains
\(4\max\{1,|p|\}|s_R|\le h_R\). For both directions together, replace the
maximum by \(\max\{1,|p|,|1-p|\}\). The all-fixed-order statement uses
\(|s_R|=o(h_R)\), not an unrestricted fixed fraction of that window.

### Entire current law and summable tails

The finite-source current construction extends directly to a fixed even
set \(A\). In F15–F16 replace the pair spin product by \(\sigma_A\).
The denominator \(\mu_J\sigma_A\) is strictly positive: choose a finite
connected graph containing \(A\); its high-temperature expansion has a
positive source term, and GKS domain monotonicity retains that lower bound
in every larger free volume. The fixed finite-edge generating functions
and the current first-moment tightness proof therefore apply unchanged.
The local perturbation can then be identified by its positive finite
density. This assertion does not require current-component finiteness.

For a fixed finite source support, uniform local count exponential moments
follow from ES5. For positive finite increments \(c\),
\[
 E\prod_e(1+c_e/J_e)^{N_e}
 =e^{kF(c)}\frac{Q_{J+c}}{Q_J}
 \le e^{k\sum_e c_e}
      \frac{(\sum_xw_x)^{2m}}{(\sum_xw_x^2)^m}.
 \tag{ES11}
\]
The bound is uniform in outer free volume once a nonzero source piece is
included. Taking larger positive increments supplies all fixed powers
of the needed count factors. Uniform integrability passes ES5–ES6 also
against each bounded cylinder, hence identifies the whole infinite law.

For summable \(w\), restrict all \(2m\) original marks to a finite set
\(B\), writing \(w^B=w\mathbf1_B\), \(Q_B=\mu_JX_{w^B}^{2m}\).
The conditional law is exactly \(\mathscr P_{J,w^B}^{(m,k)}\), with
conditioning probability \(Q_B/Q_J\). Thus on the entire marked space,
\[
 \|\mathscr P_{J,w}^{(m,k)}-
       \mathscr P_{J,w^B}^{(m,k)}\|_{\rm TV}=1-Q_B/Q_J\to0.
 \tag{ES12}
\]
All coefficients in the spin expansion are nonnegative, so \(Q_B\uparrow
Q_J\). Equivalently, uniform convergence of the summable spin sums gives
the limit directly. The exponential-moment bound ES11 is uniform over
these truncations after fixing one nonzero source piece. This passes the
full likelihood formulas before varying \(R\). Afterwards ES7 and ES10
have source-independent constants, yielding the asserted uniformity in
arbitrary scale-dependent summable sources.

### Physical FK and independent experiments

The same independent Bernoulli augmentation with probabilities
\(1-e^{-J_e}\), applied to the entire first current support, gives the
ordinary physical FK law conditioned on \(\mathcal F_{A(\boldsymbol x)}\),
the event that each open component meets the parity source set evenly.
This is the arbitrary-even-source form of the credited F4. Its exact
marked output is
\[
 \frac{\prod_i w_{x_i}}{Q_J}
       \mathbf1_{\mathcal F_{A(\boldsymbol x)}}\,\phi_J(d\Omega).
 \tag{ES13}
\]
The CT19–CT20 Bernoulli likelihood cost is unchanged and remains
\(O(s_R^2/R)\). Hence the full augmented joint laws and their physical FK
images obey the same convergence. For fixed finite \(A\), the event
\(\mathcal F_A\) is the union over pairings of \(A\) of the intersection
of their pair connections; it is an increasing union of finite-path
events. This gives the same monotone free-volume identification as for a
single pair. Repeated marks enter through their parity set exactly.

A finite product of independent experiments of the form ES4–ES5 also
transports, since its likelihood is the product of the original independent
likelihoods and the moments multiply. In particular this covers two
independent original pair-sourced currents with their own two source-pair
priors, their complete union and every measurable connection record. It
does not automatically cover that experiment conditioned on a rare
connection event; the cost of such conditioning is quantified in §4.

## 3. Deterministic finite source sets: the denominator remains

Let \(A_1,\ldots,A_k\) be deterministic finite even source sets, permitting
empty sets. Define \(c_i=\mu_J\sigma_{A_i}>0\), and sample independently
the original current laws \(\mathbf P_J^{A_i}\). This law is distinct from
the source mixture ES4. For the product experiment its exact likelihood is
\[
 \mathcal R_d=e^{-kF(d)}
       \prod_{i=1}^k\frac{c_i}{c_i(d)}
       \prod_e(1+d_e/J_e)^{N_e},
 \qquad c_i(b)=\mu_{J+b}\sigma_{A_i}.
\]
Consequently
\[
 \boxed{
 E\mathcal R_d^p=e^{k[F(d^{[p]})-pF(d)]}
  \prod_{i=1}^k
    \frac{c_i(d^{[p]})/c_i}{[c_i(d)/c_i]^p}.}
 \tag{ES14}
\]
Every source-correlation denominator is still present.

For any increment \(b\), since \(\sigma_{A_i}^2=1\),
\[
 \left|\frac{c_i(b)}{c_i}-1\right|
 \le \alpha_i\epsilon(b),\qquad
 \alpha_i=\frac{\sqrt{1-c_i^2}}{c_i}.
 \tag{ES15}
\]
For the vacuum source \(\alpha_i=0\). Formula ES15 is Cauchy–Schwarz
against \(\sigma_{A_i}-c_i\); it does not treat the signed observable
\(\sigma_{A_i}\) as pointwise positive.

In particular, the multiplicative remainder estimate ES9 for the positive
observable \(X^{2m}\) must not simply be reused for \(\sigma_{A_i}\).
Instead, with \(r=d^{[p]}-pd\) and \(D_p=\|r\|_1\), the factor
\(L_{pd+r}/L_{pd}\) lies in \([e^{-2D_p},e^{2D_p}]\), so
\[
 \epsilon(d^{[p]})
 \le e^{2D_p}\epsilon(pd)+(e^{2D_p}-1).
 \tag{ES16}
\]
Indeed write \(L_{pd+r}-1=(L_{pd}-1)K+(K-1)\) and take its original-base
\(L^2\) norm. Define
\[
 b_i=\alpha_i\epsilon(d),\qquad
 b_{i,p}=\alpha_i[e^{2D_p}\epsilon(pd)+(e^{2D_p}-1)].
\]
If all these quantities are at most \(1/2\), ES14–ES16 yield
\[
 \boxed{
 |\log E\mathcal R_d^p|
 \le k[g_R(ps_R)+|p|g_R(s_R)+D_p]
       +2\sum_{i=1}^k(b_{i,p}+|p|b_i).}
 \tag{ES17}
\]

**Fixed deterministic-source consequence.** If the \(A_i\) are fixed
finite sets, or arbitrary translates of finitely many fixed patterns,
their original critical correlations have a common positive lower bound.
All the costs in ES17 then vanish on the LHC and GLH windows. Every fixed
real likelihood moment in both directions, both chi-square divergences,
both entropies and entire-configuration TV converge as in CT. The complete
current law is identified by the same fixed-source finite-edge generating
functions and count exponential integrability. This is a full-law statement
with nonzero sources, including a fixed deterministic four-source set.

For sources \(A_i=A_i(R)\) spreading with the physical scale, ES17 remains
an exact sufficient estimate but uniformity is not automatic. A sufficient
condition at each fixed moment order is
\[
 \max_i\alpha_i\,[\epsilon(d)+\epsilon(pd)+D_p]\to0,
 \tag{ES18}
\]
in addition to the paid spin transforms and \(D_p\to0\). This explicitly
retains the original correlation denominator. No lower bound or rate for
the needed source correlations is supplied here.

## 4. Conditioning on a source or connection event

Let \(P,Q\) be any of the full experiment laws above, with \(L=dQ/dP\),
and let \(E=E_R\) be a measurable event with \(P(E)>0\). Put
\(q_E=Q(E)/P(E)\). The exact conditional likelihood is
\[
 \frac{dQ(\cdot\mid E)}{dP(\cdot\mid E)}=\frac{L}{q_E},
 \qquad
 E_{P(\cdot\mid E)}(L/q_E)^p
   =q_E^{-p}\frac{E_P[L^p\mathbf1_E]}{P(E)}.
 \tag{ES19}
\]
In particular, with \(\eta=\|L-1\|_{L^2(P)}\),
\[
 |q_E-1|\le\frac{\eta}{\sqrt{P(E)}},\qquad
 \chi^2(Q(\cdot\mid E)\Vert P(\cdot\mid E))
 \le\frac{\eta^2}{P(E)q_E^2}.
 \tag{ES20}
\]
The second inequality follows by subtracting the conditional mean of
\(L\): its conditional variance is at most
\(E_P[(L-1)^2\mid E]\). Thus \(\eta^2/P(E)\to0\) pays the
**forward** conditional chi-square divergence, forward relative entropy
and conditional TV, with \(q_E\to1\). It does not by itself pay the reverse
conditional divergence or all conditional likelihood moments.

For both directions, also require
\(\chi^2(P\Vert Q)/Q(E)\to0\). Apply ES20 with \(P,Q\) interchanged;
its event ratio is \(q_E^{-1}\to1\), so the reverse chi-square divergence
and reverse entropy also vanish. For any further real power, ES19 retains
its own numerator and the factor \(P(E)^{-1}\); its event-restricted moment
must be controlled at that order. Without the corresponding event budgets,
convergence of the unconditioned full law alone supplies no uniform theorem
for arbitrarily rare source or connection conditioning.

The four-source extension in §2 is the original unconditioned source
mixture normalized by \(\mu_JX^4\). The independent pair-current product
and the fixed deterministic source in §3 are also explicit experiments.
None silently substitutes for an event-conditioned law from a switching
identity. The Poisson-like edge-activity correction, source normalization
and conditional event probability have all been retained separately.

## 5. Outcome and remaining scope

The new part of this draft is the higher even-mark uniform source estimate
ES7 and its complete current/FK consequence, together with the explicit
deterministic-source and event-conditioning budgets ES14–ES20. These are
corollaries and extensions of the credited CT mechanism, not new proofs
of the critical energy-collapse or heating inputs.

The integer laws retain their actual parities, positive even counts,
background currents and all ordered source tails. The perturbation is
still finite local at each scale, with fixed numbers of currents and
source labels. No homogeneous infinite-edge perturbation, macroscopic
source-correlation lower bound, event-conditioned inverse-density
estimate, full deletion-loss payment, non-Gaussian floor, fixed anomalous
exponent, full field uniqueness or complete Möbius covariance has been
proved by these comparisons.
