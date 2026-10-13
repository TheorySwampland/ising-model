# The actual raw tensor as a finite nearest-neighbor metric response

**Unit:** Ising 3.3.10.  
**Batch:** 10, 2026-10-09.  
**Author:** /root/bond_ward.  
**Read baseline:** a5e4a5118f81f0ed28e674a1a84bed1549aa22c9.  
**Status:** BW1–BW30 passed the complete
[nonauthor review](review-bond-ward-response.md) by /root.
The author read the full review and no mathematical correction
was required. All unproved critical premises remain explicit.

## 0. Result and scope

The same distance-two / plaquette tensor \(Q^0\) used in WM is
**exactly** a second response to deterministic changes of existing
nearest-neighbor couplings. The perturbations take both signs, but all
actual couplings remain positive. No new edge is introduced.

More strongly, a symmetric two-endpoint response isolates each
diagonal covariance, and a signed four-endpoint response isolates each
off-diagonal insertion, at any one fixed sufficiently small parameter.
These identities have no Taylor remainder. The finite normalizing
constants are known local spin moments of the original state and are
uniformly nonsingular in the mesh and position.

A separate estimate proves stability of the two-point field response
under arbitrary finitely supported NN coupling changes whose total
absolute size is bounded. Under the original one-bump premise WM2,

\[
 \big|\mu_K[\Phi_a(f)\Phi_a(g)]-\mu_L[\Phi_a(f)\Phi_a(g)]\big|
 \le C_{\kappa,V_*,f,g}\,\|K-L\|_{\ell^1}
                     \mathfrak M^2\frac{a^6}{b_a^2}.
 \tag{BW1}
\]

Here \(K,L\ge\kappa>0\), both equal \(\beta_c\) outside finite sets,
and \(\|K-\beta_c\|_{\ell^1},\|L-\beta_c\|_{\ell^1}\le V_*\).
The number, positions and mesh dependence of those edges do not
affect the constant. For the target pure power, the factor is
\(c^{-2}a^{2\Delta}\). This pays a fixed finite metric defect's
two-point field response; it does not pay a raw sum of \(O(a^{-3})\)
order-one defects.

Together these results give an actual NN metric formulation of the
WM16 angular fusion channel. They do not prove the common nonzero
Ward amplitude, compact-vector Ward, or the signed SCT shell.

## 1. One fixed state and genuine NN perturbations

Throughout, \(\mu=\mu_{\beta_c}^{\mathrm f}\), \(\beta=\beta_c>0\),
and \(\tau_{\{u,v\}}=\sigma_u\sigma_v\) for an existing unoriented NN
edge. For \(K\) differing from \(\beta\) on finitely many edges, set

\[
 \mu_K(F)=
 \frac{\mu\!\left[F\exp\{\sum_e(K_e-\beta)\tau_e\}\right]}
      {\mu\!\left[\exp\{\sum_e(K_e-\beta)\tau_e\}\right]}.
 \tag{BW2}
\]

When \(K_e>0\), this is precisely the prescribed free state with those
finite ferromagnetic NN coupling changes. To check the statement,
perform the same finite change in free boxes containing the changed
edges and then take their free outer-box limit. The bounded finite
density in BW2 permits numerator and denominator to converge.
No uniqueness of an infinite-volume state is needed.

All identities in Sections 2–4 hold for arbitrary bounded measurable
real or complex \(F\), including mesh-dependent full-spin records.
At a fixed mesh, a Schwartz field or its finite polynomial is a
bounded spin observable, since its coefficient sum is finite. No
uniform moment premise is required for those exact identities.

Retain the actual tensor and centers:

\[
\begin{split}
 Q^0_{ii}(x)&=\frac{\beta}{2}
              (1-\sigma_{x-e_i}\sigma_{x+e_i}),\\
 Q^0_{ij}\!\left(x+\frac{e_i+e_j}{2}\right)
   &=\frac{\beta}{2}
       (\sigma_{x+e_i}\sigma_{x+e_j}
                         -\sigma_x\sigma_{x+e_i+e_j}),\quad i<j.
\end{split}
\tag{BW3}
\]

The tracefree raw contraction is

\[
 T_a^0(E)=\sum_{x,i}E_{ii}(ax)Q^0_{ii}(x)
    +2\sum_{x,i<j} E_{ij}\!\left(a(x+(e_i+e_j)/2)\right)
                          Q^0_{ij}\!\left(x+(e_i+e_j)/2\right),
 \quad \sum_iE_{ii}(ax)=0.
 \tag{BW4}
\]

Only finitely many coefficients are nonzero. The \(a^3\) volume factor
is absent. Cubic symmetry gives \(\mu T_a^0(E)=0\).

## 2. Local NN Hessians with the correct normalizations

### Diagonal components

At a vertex \(x\), define the actual two-edge coupling direction

\[
 U_i(x)=\tau_{\{x,x+e_i\}}-\tau_{\{x,x-e_i\}}.
 \quad
 U_i^2=2(1-\sigma_{x-e_i}\sigma_{x+e_i}),
 \qquad Q^0_{ii}=\frac{\beta}{4}U_i^2.
 \tag{BW5}
\]

Thus \(\mu_{i,s}\) means BW2 with the two couplings
\(\beta+s,\beta-s\). Both remain positive for \(|s|<\beta\).
Reflection about the coordinate plane through \(x\) sends \(U_i\) to
\(-U_i\), so \(\mu U_i=0\). Differentiating the finite normalized
expectation, with \(F\) independent of \(s\), gives

\[
 \left.\partial_s^2\mu_{i,s}(F)\right|_{s=0}
       =\operatorname{Cov}_\mu(U_i^2,F).
 \qquad
 \operatorname{Cov}_\mu(Q^0_{ii},F)
       =\frac{\beta}{4}
          \left.\partial_s^2\mu_{i,s}(F)\right|_{s=0}.
 \tag{BW6}
\]

The covariance subtraction is essential. A second derivative of a
normalized expectation is not \(\mu(U_i^2F)\) unless the vacuum
contribution has separately been removed.

### Off-diagonal components

For one \(ij\) plaquette write
\(A=x,\ B=x+e_i,\ C=x+e_j,\ D=x+e_i+e_j\). Define

\[
\begin{split}
 U&=\tau_{AB}-\tau_{CD},&
 V&=\tau_{AC}-\tau_{BD},&
 P&=\sigma_A\sigma_B\sigma_C\sigma_D,\\
 U^2&=V^2=2(1-P),&
 UV&=2(\sigma_B\sigma_C-\sigma_A\sigma_D),&
 Q^0_{ij}&=\frac{\beta}{4}UV.
\end{split}
\tag{BW7}
\]

The perturbed law \(\mu_{s,t}\) changes the four existing couplings
to \(\beta+s,\beta-s,\beta+t,\beta-t\), respectively. These are
positive for \(|s|,|t|<\beta\).

The reflection through the plaquette-center plane normal to \(e_i\)
fixes \(U\) and reverses \(V\); the analogous \(e_j\) reflection
reverses \(U\) and fixes \(V\). They are actual lattice symmetries of
the original free state. Consequently
\(\mu U=\mu V=\mu UV=0\), and

\[
 \left.\partial_s\partial_t\mu_{s,t}(F)\right|_{s=t=0}
     =\mu(UVF),
 \qquad
 \mu(Q^0_{ij}F)=\frac{\beta}{4}
       \left.\partial_s\partial_t\mu_{s,t}(F)\right|_{s=t=0}.
 \tag{BW8}
\]

The midpoint in BW7 is the original plaquette midpoint. No vertex
interpolation or displacement error has entered.

### Why a generic shared-vertex second derivative is different

For any two distinct edges \(e,f\), differentiation of BW2 gives

\[
 \operatorname{Cov}_\mu(\tau_e\tau_f,F)
   =\partial_e\partial_f\mu_K(F)|_{K=\beta}
      +(\mu\tau_e)\,\partial_f\mu_K(F)|_{K=\beta}
      +(\mu\tau_f)\,\partial_e\mu_K(F)|_{K=\beta}.
 \tag{BW9}
\]

This follows by expanding the three-variable cumulant
\(\operatorname{cum}(F,\tau_e,\tau_f)\).
When the two edges share a vertex,
\(\tau_e\tau_f\) is the endpoint spin pair, but the two first
derivatives in BW9 remain. BW5–BW8 remove these terms through exact
antisymmetric NN directions before differentiating; they are not
silently discarded.

## 3. Finite parameter identities with no response remainder

### Diagonal symmetric endpoints

Let

\[
 p_d=\frac{1-G(2e_1)}{2},\qquad
 Z_d(s)=\mu e^{sU_i(x)}
       =1+p_d(\cosh 2s-1),\qquad q_d=\beta p_d .
 \tag{BW10}
\]

These quantities do not depend on \(x\) or \(i\). Indeed,
\(U_i\in\{0,\pm2\}\), the probabilities of its two nonzero values
are equal by reflection, and
\(\mu(U_i^2/4)=p_d\).
For \(s\ne0\), \(|s|<\beta\), define
\(\mathcal M_i^{x,s}(F)=
\{\mu_{i,s}(F)+\mu_{i,-s}(F)\}/2\). Equal denominators and BW5 give

\[
\begin{split}
 \mathcal M_i^{x,s}(F)
  &=\frac{\mu F+(\cosh 2s-1)\mu(Q^0_{ii}(x)F)/\beta}
          {Z_d(s)},\\
 \boxed{\quad
 \operatorname{Cov}_\mu(Q^0_{ii}(x),F)
  =\frac{\beta Z_d(s)}{\cosh 2s-1}
          \{\mathcal M_i^{x,s}(F)-\mu F\}.
 \quad}
\end{split}
\tag{BW11}
\]

This is an exact finite symmetric-response formula. Each
\(\mathcal M_i^{x,s}\) is an equal mixture of two normalized,
positive, deterministic NN perturbed laws. It is not an
unnormalized annealed coupling prior.

### Off-diagonal four endpoints

Put \(p_o=\mu(P=-1)\). All \(ij\) plaquettes have the same \(p_o\).
From BW7, either \(U=V=0\), or \(U,V\in\{\pm2\}\).
The two reflections act independently on their signs. Hence

\[
 Z_o(s,t)=\mu e^{sU+tV}
       =1+p_o(\cosh2s\cosh2t-1),
 \qquad Z_o(\epsilon s,\delta t)=Z_o(s,t).
 \tag{BW12}
\]

For \(st\ne0\) and \(|s|,|t|<\beta\), set

\[
 \mathcal D_{ij}^{x;s,t}(F)
   =\frac14\sum_{\epsilon,\delta=\pm1}
                        \epsilon\delta\,\mu_{\epsilon s,\delta t}(F).
 \tag{BW13}
\]

This is a signed response functional, not a probability measure.
Every one of the four states entering it is a genuine positive
ferromagnetic NN law. Summing their common-denominator densities
and using \(\sinh(sU)=U\sinh(2s)/2\) proves

\[
\begin{split}
 \mathcal D_{ij}^{x;s,t}(F)
  &=\frac{\mu[F\sinh(sU)\sinh(tV)]}{Z_o(s,t)}
    =\frac{\sinh2s\,\sinh2t}{\beta Z_o(s,t)}\mu(Q^0_{ij}F),\\
 \boxed{\quad
 \mu(Q^0_{ij}F)
    =\frac{\beta Z_o(s,t)}{\sinh2s\,\sinh2t}
                              \mathcal D_{ij}^{x;s,t}(F).
 \quad}
\end{split}
\tag{BW14}
\]

The scalar plaquette channel \(P\), both pure-direction responses,
and every other even-in-\(s\) or even-in-\(t\) term disappear in
the signed difference exactly, even at fixed nonzero parameters.
The remaining normalization \(Z_o\) is retained explicitly.

### Nonsingular local factors and the complete raw tensor

Set \(p_*=(1+e^{12\beta})^{-1}\).
Conditioning a spin on all the other spins gives a probability in
\([p_*,1-p_*]\) for either value. In the event defining \(p_d\)
or \(p_o\), after conditioning every other spin, precisely one
value of that spin makes the event occur. Therefore

\[
 p_*\le p_d,p_o\le1-p_*,
 \qquad
 1\le Z_d(s)\le\cosh2s,\quad
 1\le Z_o(s,t)\le\cosh2s\cosh2t .
 \tag{BW15}
\]

In particular the finite conversion factors in BW11 and BW14
are independent of \(a,x\) and are finite and nonzero at each
fixed nonzero legal parameter. They are **local algebraic
conversion factors**, not the unknown Ward renormalization \(Z_T\).

Fix once and for all \(0<h<\beta\), and write

\[
 A_h=\frac{\beta Z_d(h)}{\cosh2h-1},\qquad
 B_h=\frac{\beta Z_o(h,h)}{\sinh^2 2h}.
 \tag{BW16}
\]

For exactly the coefficients and centers of BW4, define

\[
\begin{split}
 \mathscr R_{a,E}^{h}(F)
   ={}&A_h\sum_{x,i} E_{ii}(ax)
                   \{\mathcal M_i^{x,h}(F)-\mu F\}\\
     &+2B_h\sum_{x,i<j}
        E_{ij}\!\left(a(x+(e_i+e_j)/2)\right)
                             \mathcal D_{ij}^{x;h,h}(F).
\end{split}
\tag{BW17}
\]

The sum is finite and uses a separate local law for each term.
It does not assert that the defects may be simultaneously applied
without changing the response. BW11, BW14 and pointwise trace zero
give the exact identity

\[
 \boxed{\qquad
    \mathscr R_{a,E}^{h}(F)=\mu[T_a^0(E)F].
 \qquad}
 \tag{BW18}
\]

Thus the common-\(Z_T\) Ward question has a formulation entirely in
finite responses of the original NN graph, with the same physical
spin field and with no microscopic Taylor error.

## 4. Logarithmic source derivatives and connected spin fusion

For \(X=\Phi_a(f),Y=\Phi_a(g)\), define at a fixed mesh

\[
 W(s,t;u,v)=\log\mu e^{sU+tV+uX+vY}.
 \tag{BW19}
\]

For real parameters near zero this is well-defined; every derivative
below is finite. Spin reversal makes \(X,Y\) odd and \(U,V\) even.
At zero, \(\mu X=\mu Y=\mu U=\mu V=0\), and the mixed
covariances \(\mu UX,\mu UY,\mu VX,\mu VY\) vanish.
The fourth-cumulant formula consequently gives

\[
\begin{split}
 \left.\partial_s\partial_t\partial_u\partial_v W\right|_0
       &=\mu(UVXY)-\mu(UV)\mu(XY),\\
 \left.\partial_s^2\partial_u\partial_v
                \log\mu e^{sU_i+uX+vY}\right|_0
       &=\operatorname{Cov}_\mu(U_i^2,XY).
\end{split}
\tag{BW20}
\]

Accordingly, BW6 and BW8 also express the two-leg tensor response
as this fourth derivative of a logarithmic generating functional.
The entries \(U,V\) are composite bond observables.
BW20 is **not** a fourth cumulant of four individual spins.
Nor is BW14 obtained by replacing a finite difference of expectations
with the same finite difference of their logarithms.

For the actual WM16 matrix and its Wick matrix WM15, the exact
individual-spin expansion remains

\[
 \mathscr R_{a,E}^{h}(\Phi_a(f)\Phi_a(g))
   =\langle E,\mathfrak C_a(f,g)\rangle_a
       +\langle E,\mathfrak W_a(f,g)\rangle_a.
 \tag{BW21}
\]

This is BW18 followed by WM17. Under WM2 and the actual raw compact
coefficient assumptions of WM, its already proved Wick estimate yields

\[
 \boxed{\quad
 \langle E,\mathfrak C_a(f,g)\rangle_a
   =\mathscr R_{a,E}^{h}(\Phi_a(f)\Phi_a(g))
              +O_{E,f,g,\mathfrak M}(a^5/b_a^2).
 \quad}
 \tag{BW22}
\]

The finite metric response therefore isolates exactly the required
angular connected fusion up to the previously paid cross-pairing
term. For the pure power the error is \(O(a^{2\Delta-1})\).
No individual-spin connected term has been dropped from BW20.

## 5. A uniform finite-metric two-point budget

This section gives the proof of BW1. It is independent of the
finite algebra in Sections 2–4.

### Positive graph-polynomial comparison

For a finite free graph and a spin-label parity set \(A\), expand
\(e^{K_e\tau_e}=\cosh K_e(1+t_e\tau_e)\), \(t_e=\tanh K_e>0\).
After summing spins,

\[
 \mu_K(\sigma_A)=
 \frac{\sum_{\partial\omega=A}\prod_{e\in\omega}t_e}
      {\sum_{\partial\omega=\varnothing}\prod_{e\in\omega}t_e}.
 \tag{BW23}
\]

Each numerator and denominator is a polynomial with nonnegative
coefficients, separately affine in every \(t_e\).
If just one edge changes from \(t\) to \(t'>0\), the ratio of
each such polynomial lies between
\(\min(1,t'/t)\) and \(\max(1,t'/t)\).
Taking their quotient, and then changing finitely many edges
one at a time, proves

\[
 0\le\mu_K(\sigma_A)
 \le
 \prod_{e:K_e\ne L_e}
       \max\!\left\{\frac{\tanh K_e}{\tanh L_e},
                    \frac{\tanh L_e}{\tanh K_e}\right\}
                    \mu_L(\sigma_A).
 \tag{BW24}
\]

Zero numerator cases follow directly from the positive polynomial:
its being zero at strictly positive \(t_e\) is independent of their
values. Repeated spin labels are first reduced by parity.
For \(K,L\ge\kappa>0\), use
\((\log\tanh k)'=2/\sinh(2k)\le d_\kappa:=2/\sinh(2\kappa)\)
to bound the product by \(e^{d_\kappa\|K-L\|_1}\).
The finite-volume inequality is uniform in the outer box and passes
to BW2. In particular,

\[
 G_K(r,y)\le e^{d_\kappa\|K-\beta\|_1}G(y-r).
 \tag{BW25}
\]

Translation invariance is only used for the reference \(G\);
the perturbed state need not be translation invariant.

### Pair covariance and a smeared single attachment

For any original NN edge \(e=\{r,s\}\), in every positive-coupling
free state,

\[
 0\le\operatorname{Cov}_K(\sigma_r\sigma_s,\sigma_y\sigma_z)
 \le G_K(r,y)G_K(s,z)+G_K(r,z)G_K(s,y).
 \tag{BW26}
\]

For completeness, the lower bound follows directly from the
finite-current switching identity M11 in the fully read
[moment-transfer proof](moment-transfer.md): take
\(A=\{r,s\}\mathbin{\triangle}\{y,z\}\), with repeated labels
reduced by parity. The connection-indicated sum
\(Z_{\{r,s\}}Z_{\{y,z\}}\) is at most
\(Z_AZ_\varnothing\). For the upper bound, the four-label
case of the pairing inequality M13 gives
\(\mu_K(\sigma_r\sigma_s\sigma_y\sigma_z)
\le G_K(r,s)G_K(y,z)+G_K(r,y)G_K(s,z)+G_K(r,z)G_K(s,y)\);
subtract its first term. Both arguments allow all collisions
and apply before the free outer-box limit. They hold at
inhomogeneous positive \(K\); no critical estimate is used.

Now assume exactly WM2 on the original mesh set
\(\mathcal A\subset(0,1/4]\).
The translated-box proof WM3–WM7 applies also to \(|f|\), since
it only needs its finite cube-majorant sum \(\mathcal W(|f|)\).
Using BW25 gives, uniformly in the lattice point \(r\),

\[
 |b_a|\sum_y G_K(r,y)|f(ay)|
  \le e^{d_\kappa\|K-\beta\|_1}
                \mathfrak M\frac{a^3}{|b_a|}\mathcal W(|f|).
 \tag{BW27}
\]

This is a uniform one-spin-to-source bound in genuine changed
laws. It does not assume a change of law preserves translation
invariance or directly reapply WM5 to that changed law.
Source derivatives can be inserted by replacing \(f\) by any
fixed derivative; no spatial derivative of \(G_K\) is claimed.

### Integrating the metric derivative

For finite-support \(K-L\), let \(J(\theta)=L+\theta(K-L)\).
Differentiating BW2 with a fixed observable gives its actual
coupling response. Apply BW26, then BW27 to each of its two
cross-pairing terms:

\[
\begin{split}
 \left|\frac{d}{d\theta}
       \mu_{J(\theta)}[\Phi_a(f)\Phi_a(g)]\right|
 &\le 2\|K-L\|_1\,
       e^{2d_\kappa V_*}\mathfrak M^2
       \frac{a^6}{b_a^2}\mathcal W(|f|)\mathcal W(|g|),\\
 V_*&=\max\{\|K-\beta\|_1,\|L-\beta\|_1\}.
\end{split}
\tag{BW28}
\]

Indeed \(\|J(\theta)-\beta\|_1\le V_*\), and its couplings
remain at least \(\kappa\).
At fixed \(a\), every Schwartz spin sum and differentiated
finite-density expectation is absolutely convergent, so the
derivative and the two sums can be interchanged. Integrating
\(\theta\in[0,1]\) proves BW1 with the displayed explicit constant.
For an arbitrary initial nonnegative bump, use only the sufficiently
small original meshes on which M18 transfers that premise to WM2;
no rescaled or unsampled mesh is added.

For the finite metric states in BW11 and BW14, choose one fixed
\(h\in(0,\beta)\). Their changed-edge budgets and positive lower
coupling bound depend only on \(h,\beta\). Applying BW28 to
each state relative to \(\mu\), then the exact finite formulas,
gives

\[
\begin{split}
 |\operatorname{Cov}_\mu(Q^0_{ii}(x),\Phi_a(f)\Phi_a(g))|
   +|\mu[Q^0_{ij}(x+(e_i+e_j)/2)\Phi_a(f)\Phi_a(g)]|
       &\le C_{\beta,h,f,g}\mathfrak M^2\,a^6/b_a^2 .
\end{split}
\tag{BW29}
\]

This also bounds the second local metric Hessians in BW6 and
BW8, because those derivatives equal the same tensor responses.
No parameter-uniform Taylor estimate has been inferred merely
from pointwise convergence of the finite responses.

The raw absolute sum of BW29 for compact \(E\) is only
\(O(a^3/b_a^2)=O(a^{2\Delta-3})\).
Thus it is not a Ward estimate. A family of dense changes with
bounded individual coupling size can have \(\|K-\beta\|_1\)
of order \(a^{-3}\); BW28 gives no useful uniform changed-law
budget in that case. The bounded-\(\ell^1\) hypothesis cannot be
replaced here by a bounded-\(\ell^\infty\) hypothesis.

## 6. The remaining estimate and failure record

For the fixed local-translation witness \(v,f,g\) in WM25,
the target two-point limit and a common finite nonzero \(Z_T\)
would require

\[
 \boxed{\qquad
 \mathscr R_{a,\mathcal C(v)}^h(\Phi_a(f)\Phi_a(g))
       \longrightarrow-\mathcal B_v(f,g)/Z_T\ne0 .
 \qquad}
 \tag{BW30}
\]

The entire left side now consists of explicit finite responses to
existing NN couplings, and BW22 relates it to exactly WM16.
This is a useful alternative for investigating actual metric/current
responses; it is not proof of BW30.

1. **Shared-vertex multiplication alone misses first derivatives.**
   BW9 displays the omitted terms. They cancel only after choosing
   the actual reflection-antisymmetric directions BW5 and BW7.
2. **A log generating derivative has composite arguments.**
   BW20 is a connected response of two bonds and two fields. The
   separate individual-spin Wick terms survive until BW21 and the
   previously proved WM estimate are used.
3. **Convexity does not supply the Ward sign or normalization.**
   Convexity of the coupling log partition function gives a positive
   bond covariance matrix at zero source. Its differentiated,
   tracefree, field-dependent curvature in BW20 has no sign
   furnished by that convexity.
4. **Finite normalization and a nonzero local contact are insufficient.**
   The strict bounds BW15 establish that the finite response
   conversion is nonsingular. They do not identify a macroscopic
   stress tensor, choose \(Z_T\), or show that one common \(Z_T\)
   works for different source degrees.
5. **One defect and a dense metric deformation have different budgets.**
   BW1 proves a uniform, support-independent bound only when the
   total absolute coupling change is controlled. It cannot be
   applied to all \(O(a^{-3})\) order-one tensor defects at once.
   The missing angular cancellation is not supplied by taking
   absolute values in BW17.
6. **The four-endpoint functional is signed.**
   Each of its four laws is positive and ferromagnetic, but BW13
   itself is not a probability law. This construction neither
   excludes nor substitutes for an independently built positive
   annealed representation.
7. **No limiting-field claim follows from a local finite response.**
   The prescribed exponent, pure-power one-bump premise, all real
   meshes, all Schwartz mixed moments, non-Gaussianity, scalar OS,
   and finite-admissible Möbius covariance remain open. SCT still
   needs its signed outer-shell estimate in the required limit order.

## 7. Sources, collaboration and verification

The full AGENTS.md and the owned ENTRY.md, input/problem.md and
input/README.md were read at the stated baseline. AGENTS2.md and
other units were not read or modified in this branch.

The complete [WM manuscript](ward-matching-response.md), WM1–WM31,
and complete [moment-transfer manuscript](moment-transfer.md) were
read. WM fixes the actual centers, tracefree contraction, one-bump
quantifiers, translated-box attachment bound and already-paid Wick
term. The finite-current switching and pairing proofs M10–M13 are
the only graphical inequalities used in Section 5; their general
finite inhomogeneous-ferromagnetic scope was checked directly in
the complete proofs.

For duplication and model-scope checks, the following narrower
ranges were read: [metric-source-projection.md](metric-source-projection.md)
Sections 1–2, [metric-field-response.md](metric-field-response.md)
Section 1, and [loop-action-response.md](loop-action-response.md)
Section 4 through L19, stopping before Section 4.1. Their theorem
statements elsewhere were screened by headings and keyword lines,
not treated as fully read proofs. No result from those latter
sections is needed as an additional premise here.

The deterministic Hessian and finite-quadrant route was developed
before root reported a distinct positive annealed NN construction.
On that report, this branch dropped a contemplated restricted-noise
cone obstruction rather than misrepresenting it as a general
impossibility. Root's subsequent inverse binary-noise construction
is not a premise of BW1–BW30. Any ensuing cross-review is therefore
independent mathematical reconstruction, not blind research.

All new identities and estimates are proved analytically above.
No old checker was rerun and no new numerical experiment was used.
No external paper has been silently promoted to an additional
critical input.

The full nonauthor review was read back at Git blob
fbbc221f65a3b5d06c05c8752ebbe2f9cc823772
(11,058 bytes, 242 lines). It reconstructed BW1–BW30 and passed
all stated conclusions without a mathematical correction.
Only this status/provenance record changed after that review.
