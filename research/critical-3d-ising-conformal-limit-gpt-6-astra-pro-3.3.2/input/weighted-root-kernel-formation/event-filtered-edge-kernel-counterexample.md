# An exact small-loss-event counterexample to filtered kernel positivity

**Formation note, 2026-10-12 UTC. This is an analytic original-model counterexample, not an independent review.**

## 1. Actual finite nearest-neighbor model and full Gaussian

Let `H` be the induced nearest-neighbor graph on `{0,e_1}` in `Z^3`, with its single edge coupling `beta>0`, free boundary, and zero field. Write

\[
 g=\tanh\beta\in(0,1),\qquad
 G_H=\begin{pmatrix}1&g\\g&1\end{pmatrix},\qquad
 \chi_H=\sum_{y\in H}G_H(0,y)=1+g.
\]

For any `R>0`, take the full Gaussian restricted to this graph:

\[
 f(0)=1,\qquad f(e_1)=a=e^{-1/(2R^2)}>0.
\]

Use the original susceptibility source law `G_H(0,y)/chi_H`, followed by an original current with source `{0} triangle {y}` and an independent original vacuum current. Let `C` be their positive-count union component rooted at zero.

There are exactly two possibilities, `C_0={0}` and `C_1=H`. The genuine induced-hole difference kernels are

\[
 d_{C_0}=\begin{pmatrix}1&g\\g&0\end{pmatrix},
 \qquad
 d_{C_1}=\begin{pmatrix}1&g\\g&1\end{pmatrix}.
\]

Consequently

\[
 \Delta_{C_0}(f)=1+2ag,
 \qquad
 \Delta_{C_1}(f)=1+2ag+a^2.
 \tag{FE1}
\]

Choose any

\[
 1+2ag\le\epsilon<1+2ag+a^2.
\]

Then the actual small-loss event `E={Delta_C(f)<=epsilon}` is precisely `{C=C_0}`.

## 2. Exact current probabilities and normalization

Use integer-current partitions with edge weight `beta^n/n!`. For this graph,

\[
 z_H^{\varnothing}=\cosh\beta,
 \qquad z_H^{0e_1}=\sinh\beta.
\]

In the `y=0` sector both currents are vacuum currents, so their edge counts are independently even. Their union has component `{0}` precisely when both counts are zero. Its probability is exactly

\[
 P^{\varnothing,\varnothing}(C=C_0)
 =\frac1{\cosh^2\beta}=1-g^2.
\]

The complementary probability in this sector is `g^2`. In the `y=e_1` sector the sourced current has an odd edge count and therefore the union component is always `H`. No count truncation is used.

Thus the **unnormalized original susceptibility-row masses** are

\[
 \mu(C_0)=1-g^2,\qquad
 \mu(C_1)=g^2+g.
\]

They sum to `1+g=chi_H`, as required. Dividing by the actual susceptibility gives

\[
 \overline\nu(C_0)=1-g,\qquad
 \overline\nu(C_1)=g.
 \tag{FE2}
\]

The component-activity recursion supplied for this task agrees with these explicit probabilities. In the current-partition convention `Z=z` used here, the repeated root pair gives

\[
 k_{00}(\{0\})=1,\qquad
 k_{00}(H)=\cosh^2\beta-1=\sinh^2\beta.
\]

For the distinct root pair,

\[
 k_{0e_1}(H)=\cosh\beta\sinh\beta.
\]

Multiplying by the exterior vacuum partition squared and dividing by `z_H^2` gives respectively `1-g^2`, `g^2`, and `g`, exactly the unnormalized source-weighted masses above. If instead `Z_F=2^{|F|}z_F` denotes the unnormalized spin partition (with the same convention for source insertions), the recursion scales `k_ab(F)` by `4^{|F|}`. The factor in `k_ab(C) Z_(H\\C)^2/Z_H^2` then cancels exactly, so the same probabilities result. Mixing these conventions inside a recursion would be an error; either consistent convention works. This verifies the relevant normalization directly.

## 3. The filtered kernel is indefinite

Define the event-filtered unnormalized kernel under the true source-plus-vacuum law by

\[
 Q_E(i,j)=\sum_{y\in H}G_H(0,y)
 E_H^{0y,\varnothing}[\mathbf1_E d_C(i,j)].
\]

The preceding exact calculation gives

\[
 \boxed{
 Q_E=(1-g^2)\begin{pmatrix}1&g\\g&0\end{pmatrix}.
 }
 \tag{FE3}
\]

Its determinant is

\[
 \det Q_E=-(1-g^2)^2g^2<0.
\]

Equivalently, the signed probe `h=(g,-1)` gives

\[
 h^TQ_Eh=-(1-g^2)g^2<0.
\]

Dividing by `chi_H` gives the filtered probability-row kernel

\[
 \overline Q_E=(1-g)\begin{pmatrix}1&g\\g&0\end{pmatrix},
\]

which is also indefinite. Conditioning further on `E` leaves exactly `d_{C_0}`, still indefinite.

For comparison, summing **both** components gives the unfiltered kernel

\[
 Q=(1+g)\begin{pmatrix}1&g\\g&g\end{pmatrix},
\]

whose determinant is `(1+g)^2 g(1-g)>0`. Thus the counterexample is fully consistent with unfiltered DSS positivity. The event destroys the positivity that the original averaging supplies.

## 4. The proposed scalar Laplace bound holds in this example

Let `L_F(tf)=E_F exp(t sum_i f(i) sigma_i)` use the zero-field free state on the displayed graph or its genuine hole. In the isolated-root sector,

\[
 \frac{L_H(tf)}{L_{H\setminus\{0\}}(tf_D)}
 =\cosh t\bigl(1+g\tanh t\tanh(at)\bigr).
\]

For `t>=0`, use `log cosh t <= t^2/2`, `log(1+x)<=x`, and `tanh t<=t` to obtain

\[
 \log L_H(tf)-\log L_{H\setminus\{0\}}(tf_D)
 \le \frac{t^2}{2}+ga t^2
 =\frac{t^2}{2}\Delta_{C_0}(f).
\]

Evenness gives the same assertion for negative `t`. Thus the event-filtered PSD counterexample does not refute the proposed scalar bound; in this exact counterexample that scalar bound is valid.

The same calculation extends to deletion of any leaf `a` attached to one remaining vertex `v` with edge correlation parameter `g=tanh J`, on an otherwise arbitrary finite ferromagnetic graph. For a nonnegative source `f`, put `a_0=f(a)`, `S= sum_(i in D) f(i)G_D(v,i)`, and `m_v(t)=E_(D,t f_D) sigma_v`. Integrating out the leaf gives

\[
 \frac{L_H(tf)}{L_D(tf_D)}
 =\cosh(a_0t)\bigl(1+g\tanh(a_0t)m_v(t)\bigr),
 \qquad
 \Delta_{\{a\}}(f)=a_0^2+2ga_0S.
\]

GHS along the nonnegative field ray gives `0<=m_v(t)<=tS` for `t>=0`. The same elementary bounds prove `log L_H(tf)-log L_D(tf_D)<=t^2 Delta_{\{a\}}(f)/2` in this leaf-deletion case. No claim of a general hole theorem is made.

## 5. Scope

The test source defining the event is strictly positive and is precisely a full Gaussian restricted to an actual finite nearest-neighbor graph. The negative test probe used to detect lack of positive semidefiniteness is a separate signed probe, as the definition of positive semidefiniteness requires.

If arbitrarily small numerical values of the loss threshold are desired, multiply the Gaussian by any positive amplitude `eta`: both losses and the threshold multiply by `eta^2`, while the selected event and the indefinite filtered kernel remain the same. No claim that this amplitude-rescaled profile has the fixed normalization `f(0)=1` is made.

This counterexample rules out a blanket use of conditional or event-filtered positive semidefiniteness for small-loss events under the original union law. The general scalar Laplace-ratio inequality for nonnegative probes and arbitrary holes remains unresolved here.

Two exploratory spin-enumeration scripts and their exact-input numerical outputs were saved in this directory before the parent clarified that prior work had already made such searches. They found no counterexample to the scalar Laplace bound. Those searches are not evidence for the bound and play no role in the analytic results above; no further numerical search is being pursued.
