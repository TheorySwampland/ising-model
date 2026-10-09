# 向下键形变的场稳定性：方差亏损支付 FK 簇着色耦合

Unit **Ising 3.3.10**, batch 10. Author: **/root (Lacia)**.
The full-field extension in Section 7 was jointly developed with
**/root/bond_ward**; that contributor is not its nonauthor reviewer.
Date: 2026-10-09. Read baseline:
**a5e4a5118f81f0ed28e674a1a84bed1549aa22c9**.

**Status:** DS1–DS35 and the complete integrated manuscript passed
the [full nonauthor review](review-deletion-stability-response.md)
by **/root/fusion_current**, with no mathematical revision.
The reviewed freeze was Git blob
**1262eab344b4d1c616178433f7158d60c1ce8f65** (648 lines).
The author read back the entire 370-line review, Git blob
**56ace7220567580c0f87800cb0ec7dc7ef57468a**, before this
status-only update. The Section 7 contributor's prior checks
are not counted as an additional independent review.
The one-bump premise below is conditional. No critical exponent,
unique original field limit, non-Gaussian amplitude, or Ward
normalization is constructed here.

## 1. Result on the original mesh set

Let \(\mu=\mu^f_{\beta_c}\), \(\beta=\beta_c>0\), and
\(\Phi_a(f)=b_a\sum_x f(ax)\sigma_x\), with \(b_a\ne0\).
Use precisely WM2: on an arbitrary
\(\mathcal A\subset(0,1/4]\), one fixed real Schwartz
\(\rho\ge0\), \(\rho\ge1\) on \([-2,2]^3\), satisfies
\[
        \sup_{a\in\mathcal A}\mu[\Phi_a(\rho)^2]
                      \le\mathfrak M<\infty .
\tag{DS1}
\]
If the initial bump is merely nonnegative and nonzero, the existing
M18 transfer is used only on the sufficiently small part of the
original mesh set. No extra or rescaled meshes enter.

At each mesh let \(K_a\) be a deterministic NN coupling field with
\[
 0\le K_{a,e}\le\beta,\qquad
 K_{a,e}=\beta\ \hbox{outside a finite set},\qquad
             D_a=\sum_e(\beta-K_{a,e}).
\tag{DS2}
\]
Zero coupling, hence genuine deletion, is allowed. The finite set
may grow with \(a^{-1}\) and need not stay in a fixed macroscopic
compact set. The corresponding free state is the finite-density
perturbation of \(\mu\), as in BW2.

For any fixed finite vector of real Schwartz functions
\(\mathbf f=(f_1,\ldots,f_m)\), put
\(f_\star=\sum_{j=1}^m|f_j|\) and
\(\mathcal W(h)=\sum_{k\in\mathbb Z^3}
\sup_{z\in k+[0,1)^3}|h(z)|\). We prove that there is a coupling of
the two **whole spin configurations**, with marginal laws
\(\mu_{K_a}\) and \(\mu\), for which
\[
 \begin{split}
 E\sum_{j=1}^m
    |\Phi_a(f_j;\sigma^{K_a})-\Phi_a(f_j;\sigma^\beta)|^2
 &\le
      \mu[\Phi_a(f_\star)^2]
             -\mu_{K_a}[\Phi_a(f_\star)^2]\\
 &\le
       2D_a\mathfrak M^2\,\frac{a^6}{b_a^2}
                                   \mathcal W(f_\star)^2 .
 \end{split}
\tag{DS3}
\]
This finite-vector coupling may depend on the chosen source vector.
Section 7 separately proves a single coupling of the whole fields
in one fixed weighted negative Sobolev Hilbert space.
The nonsmooth function \(f_\star\) is used only as an auxiliary
absolutely summable envelope; the physical test class is unchanged.

For \(b_a=ca^{3-\Delta}\), \(1/2<\Delta<1\), the right side is
\(C_{\mathbf f,\mathfrak M,c}D_a a^{2\Delta}\).
Thus \(D_a a^{2\Delta}\to0\) makes all finite field vectors close
in quadratic Wasserstein distance and preserves every fixed mixed
moment, with explicit bounds below. In particular, an
\(O(a^{-1})\)-edge deletion has the rates
\[
        W_2=O(a^{\Delta-1/2}),\qquad
       |\hbox{fixed mixed-moment difference}|
                         =O(a^{\Delta-1/2}).
\tag{DS4}
\]
The difference of the two-point moments has the stronger direct
bound \(O(a^{2\Delta-1})\).

This is stability under sparse deterministic downward defects.
It is not invariance under a volume-filling metric deformation.
In particular it does not identify a stress with a coordinate
change, nor convert a graph selected by an actual current history
into the free state on that graph.

## 2. Downward changes remove the exponential comparison cost

The fully reviewed BW proof gives, on every finite zero-field graph,
\[
 0\le\operatorname{Cov}_J(\sigma_r\sigma_s,\sigma_y\sigma_z)
 \le G_J(r,y)G_J(s,z)+G_J(r,z)G_J(s,y)
\tag{DS5}
\]
for an existing NN edge \(\{r,s\}\) and nonnegative couplings.
BW stated the bound for positive couplings; the same current proof
uses nonnegative weights and remains valid at zero coupling, or
one can pass to zero by finite-graph continuity. Repeated spin
labels are included. After a fixed finite coupling perturbation,
the free outer-box limit preserves this inequality.

The lower bound in DS5, integrated one edge at a time, gives
\(G_K\le G_L\) when \(0\le K\le L\). No separate correlation
monotonicity theorem needs to be imported.

More generally, for any finitely modified nonnegative \(K\), let
\(K^+=K\vee\beta\) edge by edge and
\[
 U(K)=\sum_e(K_e-\beta)_+,\qquad
                      d_\beta=2/\sinh(2\beta).
\tag{DS6}
\]
Then BW's positive high-temperature polynomial ratio, now applied
only between \(\beta\) and \(K^+\), gives
\[
 G_K(r,y)\le G_{K^+}(r,y)
               \le e^{d_\beta U(K)}G(y-r).
\tag{DS7}
\]
The minimum coupling in the second comparison is the fixed
\(\beta\). There is no inverse lower-coupling constant from the
deleted edges. This is the useful improvement over applying the
earlier bound to the full absolute dose.

The WM5 same-mesh translated-box estimate therefore yields
\[
 |b_a|\sum_yG_K(r,y)|f(ay)|
 \le e^{d_\beta U(K)}
          \mathfrak M\frac{a^3}{|b_a|}\mathcal W(|f|).
\tag{DS8}
\]
It is uniform in \(r\) and in the number and locations of downward
changes. In particular \(U(K)=0\) for every \(K\le\beta\).
We did not reapply translation invariance to the changed law.

For two finitely modified nonnegative \(K,L\), integrate the actual
response along \(J_\theta=(1-\theta)L+\theta K\).
Convexity of positive part gives
\(U(J_\theta)\le U_*=\max(U(K),U(L))\).
Using DS5 and DS8 twice proves
\[
 \begin{split}
 |\mu_K[\Phi_a(f)\Phi_a(g)]-\mu_L[\Phi_a(f)\Phi_a(g)]|
 \le{}&2\|K-L\|_1e^{2d_\beta U_*}
       \mathfrak M^2\frac{a^6}{b_a^2}
                           \mathcal W(|f|)\mathcal W(|g|).
 \end{split}
\tag{DS9}
\]
All fixed-\(a\) derivatives and sums are justified by the finite
perturbation and absolute summability. Endpoints with zero
couplings follow by continuity; the interpolation stays in the
nonnegative cone. This establishes a two-leg estimate with a
one-sided comparison cost.

For \(0\le K\le\beta\), the field with nonnegative coefficients
\(f_\star\) has a nonnegative variance deficit by pair monotonicity.
Putting \(L=\beta\) in DS9 proves the second line of DS3.
It remains to turn that particular deficit into a field coupling.

## 3. Finite free FK representation and nested partitions

We give the finite facts needed for the coupling. They are the
classical FK/Edwards--Sokal construction, not a new representation
of the Ising model.

For each finite-graph edge put \(p_e=1-e^{-2K_e}\in[0,1)\).
The identity
\[
 e^{K_e\sigma_u\sigma_v}
 =e^{K_e}\big[(1-p_e)+p_e\mathbf1_{\{\sigma_u=\sigma_v\}}\big]
\tag{DS10}
\]
expands the spin measure into edge subsets \(\omega\).
After summing compatible spins, the free FK probability is
\[
 \varphi_K(\omega)\ \propto\
        2^{k(\omega)}
        \prod_{e:\omega_e=1}p_e
        \prod_{e:\omega_e=0}(1-p_e),
\tag{DS11}
\]
where \(k(\omega)\) counts all connected components, including
isolated vertices. Given \(\omega\), assign an independent uniform
sign to each component. DS10 shows directly that the resulting
spin marginal is the free zero-field Ising law. In particular,
\[
 E_K\left(\sum_x w_x\sigma_x\right)^2
           =E_{\varphi_K}\sum_{C\in\mathcal P(\omega)}
                                  \left(\sum_{x\in C}w_x\right)^2
\tag{DS12}
\]
for arbitrary real finite weights.

To verify monotonicity without an unexamined FK hypothesis, condition
one edge \(e\) on all other edges. If its endpoints are already
connected its open probability is \(p_e\); otherwise it is
\[
                          \frac{p_e}{2-p_e}.
\tag{DS13}
\]
Both quantities increase with \(p_e\), and changing the other
edges from closed to open can only replace the second by the
first. On a common finite graph, update a common chosen edge in
the two edge configurations using the same uniform random number.
For \(K\le L\), ordered configurations remain ordered. Start both
empty and use a random scan which visits every edge with positive
probability. Each marginal finite heat-bath chain converges to
its unique FK law on its active edges; zero-\(p\) edges stay
closed. A subsequential limit of the joint laws is an ordered
coupling of the two FK measures. Hence their partitions can be
coupled so that
\[
              \mathcal P_K\text{ refines }\mathcal P_L .
\tag{DS14}
\]
There is no mixing-rate estimate or infinite-volume FK assumption
in this existence proof.

## 4. A source-weighted coloring with the exact variance cost

Fix nested finite partitions \(\mathcal P_{\mathrm f}\preceq
\mathcal P_{\mathrm c}\). To each vertex attach a vector
\(v_x\in\mathbb R^m\) and a nonnegative scalar \(w_x\) with
\(\|v_x\|_2\le w_x\). In a coarse component, enumerate its fine
components by \(i\), and set
\[
    v_i=\sum_{x\in C_i}v_x,\qquad
    w_i=\sum_{x\in C_i}w_x,\qquad W=\sum_iw_i .
\tag{DS15}
\]
Then \(\|v_i\|_2\le w_i\).

Give all fine components independent uniform signs \(\epsilon_i\).
If \(W>0\), choose an anchor index \(I\), independently of these
signs, with probability \(w_i/W\), and give the entire coarse
component the sign \(\epsilon_I\). If \(W=0\), all its vector
weights are zero and it may receive an independent fresh sign.
Make the choices separately in different coarse components.

Conditional on both partitions, all coarse component signs are
independent and uniform: they use disjoint families of independent
fine signs and independent anchors. Thus both spin marginals
retain the required independent cluster coloring. The two colorings
are coupled; neither marginal has been biased toward a particular
spin sign or field value.

Within a coarse component, let
\(X=\sum_i v_i\epsilon_i\) be the fine vector sum and
\(Y=(\sum_i v_i)\epsilon_I\) the coarse sum. Conditional on \(I=i\),
independence of the signs gives
\[
 \begin{split}
 E[\|Y-X\|_2^2\mid I=i]
  &=\left\|\sum_{j\ne i}v_j\right\|_2^2
                         +\sum_{j\ne i}\|v_j\|_2^2\\
  &\le (W-w_i)^2+\sum_{j\ne i}w_j^2 .
 \end{split}
\tag{DS16}
\]
Each component difference has conditional mean zero. Averaging
DS16's last line with probabilities \(w_i/W\) gives, by expansion,
\[
 \begin{split}
 \frac1W\sum_iw_i\left[(W-w_i)^2+\sum_{j\ne i}w_j^2\right]
                    =W^2-\sum_iw_i^2 .
 \end{split}
\tag{DS17}
\]
When \(W=0\), both sides are zero. Summing across independent coarse
components introduces no cross term, so
\[
 E\left\|\sum_x v_x
           (\sigma_x^{\mathrm c}-\sigma_x^{\mathrm f})\right\|_2^2
 \le
 \sum_{C\in\mathcal P_{\mathrm c}}
                     \left(\sum_{x\in C}w_x\right)^2
 -
 \sum_{C\in\mathcal P_{\mathrm f}}
                     \left(\sum_{x\in C}w_x\right)^2 .
\tag{DS18}
\]
This coefficient-one coupling estimate is the new probabilistic
step. No continuum Gaussian law or Gaussian replacement of
cluster signs is used.

For the Ising field, take
\[
   v_x=b_a(f_1(ax),\ldots,f_m(ax)),\qquad
                     w_x=|b_a|f_\star(ax).
\tag{DS19}
\]
Use the ordered FK coupling for \(K_a\le\beta\), then DS18 and
the exact variance formula DS12. This proves the first line of
DS3 in every finite free box.

## 5. Free outer limit at a fixed mesh

At a fixed \(a\), choose growing free boxes containing the finite
coupling perturbation. Extend each coupled pair of spin
configurations outside its box by a fixed spin value only to
embed it in
\(\{\pm1\}^{\mathbb Z^3}\times\{\pm1\}^{\mathbb Z^3}\).
This compact metrizable space has a weakly convergent subsequence
of the joint laws. Its marginals are \(\mu_{K_a}\) and \(\mu\),
by the prescribed finite-density free limits.

The Schwartz source tails have a deterministic bound
\[
       |b_a|\sum_{x\notin\Lambda}|f_j(ax)|\longrightarrow0
                 \quad(\Lambda\uparrow\mathbb Z^3)
\tag{DS20}
\]
at this fixed mesh, as do those of the envelope. Thus the field
sums, their squared differences, and the two envelope variances
pass to the coupled limit by uniform approximation with cylinder
functions. This proves DS3 in the original infinite-volume setup.
The use of a subsequence here constructs a coupling at fixed mesh;
it is not a subsequence assertion about the field scaling limit.
In particular, no assertion about the number of infinite FK
clusters or a coloring of them has been needed.

## 6. Finite-dimensional laws and every fixed mixed moment

Let \(\mathcal L_{K,a}^{\mathbf f}\) and
\(\mathcal L_{\beta,a}^{\mathbf f}\) be the laws of the displayed
field vectors. DS3 immediately gives
\[
 W_2(\mathcal L_{K,a}^{\mathbf f},
                      \mathcal L_{\beta,a}^{\mathbf f})^2
       \le2D_a\mathfrak M^2(a^6/b_a^2)
                                      \mathcal W(f_\star)^2 .
\tag{DS21}
\]
For every fixed vector \(t\), the corresponding characteristic
functions differ in modulus by at most \(\|t\|_2\) times the square
root of this bound. Here \(W_2\) is the infimum of the mean squared
Euclidean distance over all couplings, square rooted; our explicitly
constructed coupling supplies the estimate.

The finite-graph pairing proof M10--M15 applies at \(K_a\ge0\).
Since \(G_{K_a}\le G\), DS1 and the WM box/moment transfer imply,
for every fixed integer \(r\ge1\),
\[
 \sup_{a\in\mathcal A}
 \left(\|\Phi_a(f)\|_{L^{2r}(\mu_{K_a})}
              +\|\Phi_a(f)\|_{L^{2r}(\mu)}\right)
             \le C_r\sqrt{\mathfrak M}\,\mathcal W(|f|).
\tag{DS22}
\]
Repeated source positions and arbitrary signs of \(f\) are paid by
the ordinary pairing bound. No higher connected-response inequality
is being assumed.

For a fixed \(n\ge2\), use the DS3 coupling for
\((f_1,\ldots,f_n)\), and telescope the difference of the two
products. Cauchy--Schwarz puts the one changed field in \(L^2\);
Hölder puts each of the other \(n-1\) fields in \(L^{2(n-1)}\),
even when they come from different marginals of the coupling.
It follows that
\[
 \left|\mu_{K_a}\prod_{j=1}^n\Phi_a(f_j)
                 -\mu\prod_{j=1}^n\Phi_a(f_j)\right|
       \le C_{n,\mathbf f,\mathfrak M}\,
                      \sqrt{D_a}\,\frac{a^3}{|b_a|}.
\tag{DS23}
\]
All constants concern fixed degree and fixed sources. Degree zero
is identical and degree one is zero by spin reversal. Odd total
degree also has zero expectation on both sides.
The sharper two-leg bound DS9 is retained when \(n=2\).
There is no uniform-in-degree raw stress characteristic expansion.

## 7. One fixed Hilbert coupling of the whole fields

The following strengthening is due to the BW author's proposed
weighted Sobolev construction, integrated here with DS15--DS20.
It yields one field coupling that no longer depends on a selected
finite vector of Schwartz tests.

Fix an integer \(m_0>3\), and let \(H\) be the real Hilbert completion
of \(C_c^\infty(\mathbb R^3)\) in the norm
\[
 \|f\|_H^2
    =\sum_{|\alpha|\le2}\int_{\mathbb R^3}
             (1+|z|^2)^{m_0}|\partial^\alpha f(z)|^2\,dz .
\tag{DS24}
\]
This Hilbert space is separable; its dual \(H^*\) is also a
separable real Hilbert space. A radius-one translated cutoff
and the ordinary \(H^2(\mathbb R^3)\) point evaluation bound give
\[
 \|\delta_z\|_{H^*}
     \le C_{m_0}(1+|z|^2)^{-m_0/2}=:\rho_H(z),\qquad
                           \mathcal W(\rho_H)<\infty .
\tag{DS25}
\]
For detail, Fourier inversion and Cauchy--Schwarz bound a value
of a compactly supported \(g\) by its \(H^2\) norm because
\(\int_{\mathbb R^3}(1+|\xi|^2)^{-2}d\xi<\infty\).
For \(g=\eta(\,\cdot-z)f\), all cutoff derivatives have uniform
bounds and the weight on its support is comparable to
\((1+|z|^2)^{m_0}\). This proves DS25 for smooth \(f\) and
extends the point evaluation continuously to \(H\).
The majorant has a summable cube envelope because \(m_0>3\).
It need not be Schwartz.

At each fixed mesh, the entire spin field has the absolutely
convergent representation in this one Hilbert space
\[
 \Phi_a(\sigma)=b_a\sum_x\sigma_x\delta_{ax}\in H^*,\qquad
 \sum_x|b_a|\|\delta_{ax}\|_{H^*}
                   \le |b_a|\sum_x\rho_H(ax)<\infty .
\tag{DS26}
\]
The convergence is uniform over all spin configurations.
Consequently this is a continuous map from the product spin
space into \(H^*\). Its pairing with every Schwartz \(f\)
agrees with the original field definition.

The conditional square identity DS16 holds for vectors in any
real Hilbert space: use its inner product to expand the square.
Take now \(v_x=b_a\delta_{ax}\) and
\(w_x=|b_a|\rho_H(ax)\). Repeat the finite FK coloring and the
fixed-\(a\) free outer limit. The uniform \(H^*\) tail in DS26
passes the Hilbert norm squared through that limit. It follows
that there is a coupling of the original and downward-defect
whole spin fields for which
\[
 \begin{split}
 E\|\Phi_a(\sigma^{K_a})-\Phi_a(\sigma^\beta)\|_{H^*}^2
 &\le\mu[\Phi_a(\rho_H)^2]
                      -\mu_{K_a}[\Phi_a(\rho_H)^2]\\
 &\le2D_a\mathfrak M^2(a^6/b_a^2)
                                      \mathcal W(\rho_H)^2 .
 \end{split}
\tag{DS27}
\]
The second step is DS9. Both that step and the original box
argument require only a finite majorant sum for the envelope,
which DS25 provides. No unjustified extension of a distribution
pairing to an arbitrary nonsmooth function is being made:
the two scalar envelope sums here are explicitly absolutely
convergent spin sums at each mesh.

The fields themselves have finite Hilbert second moments, uniformly
on the mesh set. Indeed, expanding finite sums and using
\(G_K\ge0\), \(G_K\le G\) and
\(|\langle\delta_{ax},\delta_{ay}\rangle_{H^*}|
                 \le\rho_H(ax)\rho_H(ay)\), then passing
the absolutely convergent tails, gives
\[
 E_{\mu_{K_a}}\|\Phi_a\|_{H^*}^2
       \le\mu_{K_a}[\Phi_a(\rho_H)^2]
       \le\mu[\Phi_a(\rho_H)^2]
                 \le C\mathfrak M\mathcal W(\rho_H)^2 .
\tag{DS28}
\]
The same inequality holds under \(\mu\).
Thus DS27 is genuinely a \(W_2(H^*)\) bound between probability
laws with finite second moments, rather than only a formal
negative-norm expression.

The inclusion \(H^*\longrightarrow\mathcal S'\) is continuous
and injective. In fact \(\mathcal S\subset H\) continuously and
contains the dense \(C_c^\infty\) subset. For every bounded set
\(\mathcal B\) of Schwartz functions,
\[
 \sup_{f\in\mathcal B}|u(f)|
                \le\|u\|_{H^*}\sup_{f\in\mathcal B}\|f\|_H ,
\tag{DS29}
\]
where the last supremum is finite. This proves continuity even
for the strong Schwartz-dual topology. In particular, with
the same fixed \(H^*\) for all meshes,
\[
 W_2\big(\operatorname{Law}_{\mu_{K_a}}\Phi_a,
              \operatorname{Law}_\mu\Phi_a;H^*\big)
       \le \sqrt2\,\mathfrak M\mathcal W(\rho_H)
                                      \sqrt{D_a}\,a^3/|b_a|.
\tag{DS30}
\]
Under the target power an \(O(a^{-1})\) deletion has the
whole-field rate \(O(a^{\Delta-1/2})\).
This strengthens DS21 without assuming existence of a limiting
field or its uniqueness.

## 8. What this says about laws on the full Schwartz dual

For completeness, DS1 already supplies the tightness needed to
interpret DS21 on \(\mathcal S'(\mathbb R^3)\); this does not
construct a unique limit. The same bound applies to both field
families because \(G_{K_a}\le G\).

Here is an explicit standard Hilbert-space argument, included to
specify the topology and assumptions. The box estimate gives
\[
 E|\Phi_a(f)|^2\le C\mathfrak M\,p(f)^2
\tag{DS31}
\]
for a fixed continuous Schwartz seminorm \(p\), for example a
constant multiple of
\(\sup_x(1+|x|)^4|f(x)|\). The same estimate holds under
\(\mu_{K_a}\). Let \(h_\alpha\), \(\alpha\in\mathbb N^3\), be the
real normalized Hermite basis. For this fixed seminorm there are
finite \(r,C\) with
\[
                p(h_\alpha)\le C(1+|\alpha|)^r .
\tag{DS32}
\]
One can see this directly by applying the creation/annihilation
identities to finitely many position multiplications and
derivatives, and then using a fixed Sobolev \(L^2\)-to-supremum
bound. Each such operation costs at most a fixed power of
\((1+|\alpha|)^{1/2}\); finitely many operations suffice for the
displayed weight-four seminorm.

Define the negative Hermite Hilbert norm by
\[
       \|u\|_{-s}^2
             =\sum_{\alpha\in\mathbb N^3}
                (1+|\alpha|)^{-2s}|u(h_\alpha)|^2 .
\tag{DS33}
\]
Choosing \(s>r+3/2\), summation of DS31--DS32 gives a uniform
expectation bound for DS33 in both families; the number of
multi-indices with \(|\alpha|=N\) is \(O((1+N)^2)\).
Thus their fields lie in this Hilbert space almost surely.
The embedding from the \(-s\) space into the \(-(s+1)\) space is
compact, because its diagonal singular values tend to zero.
Markov's inequality therefore gives tightness in the latter
separable Hilbert space. Its inclusion in the strong Schwartz
dual is continuous, and each compact Hilbert image is compact
there. This proves the asserted \(\mathcal S'\) tightness.

Suppose now
\[
                         D_a a^6/b_a^2\longrightarrow0 .
\tag{DS34}
\]
Every pair of limits along a common mesh subsequence of the two families has the
same finite collections of Hermite coordinates by DS21.
Those coordinates generate the Borel sigma-algebra of the
common Hilbert space; hence the two limit laws agree.
Equivalently, along any original mesh sequence on which one
family converges in \(\mathcal S'\) law, the other converges to
the same law. The conclusion is symmetric once DS34 and the
ordered original-state hypotheses have been established.
Together with DS23 it also preserves every fixed Schwartz mixed
moment limit along that sequence.

There is no claim that the field laws of the original problem
actually have a unique limit, or that DS1 holds for a particular
fixed power. This is an exact stability theorem conditional on
that same normalization and one-bump budget.

## 9. Deterministic thin defects and the current-history boundary

In the target power normalization, DS34 is
\[
                              D_a=o(a^{-2\Delta}) .
\tag{DS35}
\]
Deleting \(N_a\) edges has \(D_a=\beta N_a\). Thus any deterministic
family with \(N_a=O(a^{-1})\), for example a bounded-width lattice
approximation to a fixed rectifiable curve for which that count
has been checked, satisfies DS35 when \(\Delta>1/2\).
The scalar field law and its fixed mixed-moment limits are then
unchanged in the precise sense of Section 8, and DS4 gives the
finite-vector rates. The assertion is about the edge count,
not an unproved geometric property of every discretization.

A surface-sized family with \(N_a=O(a^{-2})\) is not paid by this
bound for \(\Delta<1\); neither is a volume-sized family
\(N_a=O(a^{-3})\). This is a limitation of the estimate, not a
proof that either kind changes the field limit.

The same bounds can be averaged over an externally specified
finite or countable mixture of deterministic downward coupling
fields, provided the experiment actually draws a coupling field
and then samples its free Ising law. The quadratic cost uses
the expected \(D_a\); DS23 then follows by Cauchy--Schwarz over
the mixture. This observation does not identify the conditional
law of a spin model after any exploration.

In particular, a current-selected path can depend on its source
labels, occupied-edge weights, stopping event, surviving sources,
or the spin record. Conditional on that path, the remaining law
need not be \(\mu_K\), and its mixture weights can carry the
very angular response one is trying to estimate. DS3 cannot
delete those factors. To use this result for CF's strand formula,
one must first establish the actual conditional/free-law relation
and then bound the corresponding original expected deletion dose.
Neither task has been performed here.

Similarly, the current proof says nothing about the same-tensor
Ward amplitude or finite SCT. It does make available a concrete
new comparison: source-field laws tolerate sparse **specified**
NN deletions at the original critical normalization, with an
explicit variance cost. No field moment is replaced by a
Gaussian Wick moment.

## 10. Provenance, independent checks, and failure record

- The original required documents and AGENTS were read fully at
  the batch baseline; AGENTS2 was not read.
- Root fully read and independently reviewed BW1--BW30 before
  deriving this supplement. BW24--BW28 supply the positive
  polynomial comparison, current pair covariance and original
  attachment estimate. DS6--DS9 are the one-sided improvement,
  including zero couplings.
- Root reread the complete relevant M10--M15 current/pairing proof
  and WM2--WM7 original-mesh box argument. They require no
  continuum limit or additional dimension-dependent theorem.
- The finite FK spin-edge representation is classical:
  R. G. Edwards and A. D. Sokal, *Generalization of the
  Fortuin--Kasteleyn--Swendsen--Wang representation and Monte Carlo
  algorithm*, Phys. Rev. D **38** (1988), 2009--2012,
  DOI [10.1103/PhysRevD.38.2009](https://doi.org/10.1103/PhysRevD.38.2009).
  The publisher metadata and abstract were read. An author-profile
  PDF was located, but the retrieval returned no extracted text and
  the screenshot response supplied no readable image payload, so
  this record does not claim its body was read. DS10--DS14 contain
  the complete finite derivation actually used here.
- The source-proportional anchor coupling DS15--DS18 was derived
  by root. Before the full draft, the BW author independently
  checked its conditional square and also found the alternative
  largest-weight-anchor proof of the same inequality. This
  discussion is credited; a later full review is a separate
  reconstruction, not blind review.
- After the initial DS1--DS28 draft, the BW author proposed the
  fixed weighted \(H^2\) dual and its point-evaluation envelope,
  including the full Hilbert-valued anchor extension. Root
  integrated the proof as the present DS24--DS30, with the
  former tightness labels shifted to DS31--DS35. This is a
  substantive credited contribution. The BW author's reading
  of that integrated argument is a collaborator's check; the
  final full nonauthor review is assigned to a different agent.
- A contemplated direct integration of high-order connected
  coupling responses was not used: replacing their remaining
  moments by pair products could require a stronger inequality
  than DS5. The actual higher-moment conclusion uses the field
  coupling and the already valid ordinary pairing moment bound.
- No old numerical checker was rerun. All new estimates,
  coloring marginals, limit passages and powers have analytic
  proofs above; no numerical evidence is treated as a theorem.
