# A polynomial parity excess at the original source

Research date: 2026-10-08. The unchanged positive source parity law has a polynomial total excess of parity correlations between the first and second original source supports. The proof retains the full prescribed source mixture and uses only the exact clock algebra, GKS, and the standing critical propagator bounds. This is a source-pinned moment bound. It does not yet transfer that excess to a nearest-neighbor bond in the source-excluding collar.

## Statement

Keep the original profiles, normalization, and notation of [Parity control of the original thermal response](../work/parity-response-control.md). Write

\[
S_{i,R}=\{x:f_i(x/R)>0\},\qquad
\rho_{i,R}(x)=\frac{f_i(x/R)}{\sum_yf_i(y/R)},\qquad
\omega_R(\boldsymbol x)=\prod_{i=1}^4\rho_{i,R}(x_i).
\tag{1}
\]

All source sets are finite and disjoint, with \(|S_{i,R}|\le CR^3\). Their mutual distances are of order \(R\), and their union has diameter at most \(CR\). For the actual critical source and vacuum parity laws, define the far-pair excess

\[
\Delta_R(a,b)=\mathbb E_{\mu_R}p_ap_b-G_c(a,b)^4\ge0.
\tag{2}
\]

Then, for all sufficiently large \(R\),

\[
\boxed{
\sum_{a\in S_{1,R}}\sum_{b\in S_{2,R}}\Delta_R(a,b)\ge cR^{-4},
\qquad
\max_{a\in S_{1,R},\ b\in S_{2,R}}\Delta_R(a,b)\ge cR^{-10}.}
\tag{3}
\]

The inverse-propagator weighting gives the stronger scale-independent statement

\[
\boxed{
\sum_{a\in S_{1,R},\,b\in S_{2,R}}
\frac{\Delta_R(a,b)}{G_c(a,b)^2}
\ge1-\tanh^2(6\beta_c)>0.}
\tag{3a}
\]

The unweighted sum in (3) is a choice of probe observable. The source law \(\mu_R\) still contains all four original independent smearing weights. No source profile, thermal window, or staircase is changed.

## Source-pinned identity

The argument first works at an arbitrary ferromagnetic coupling field in finite free volume. For four distinct marks \(a,b,c,d\), let

\[
\begin{gathered}
f_{abcd}(\theta)=\cos(\theta_a+\theta_b+\theta_c+\theta_d),
\qquad c_{abcd}=\langle f_{abcd}\rangle_{\rm clk},\\
H=\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle,
\qquad A=G_{ab}G_{cd},\quad B=G_{ac}G_{bd},\quad C=G_{ad}G_{bc}.
\end{gathered}
\tag{4}
\]

The two-Ising representation of one clock copy gives

\[
c_{abcd}=\frac{A+B+C-H}{2},
\qquad
\left\langle\cos(-\theta_a-\theta_b+\theta_c+\theta_d)\right\rangle_{\rm clk}
=\frac{H-A+B+C}{2}=B+C-c_{abcd}.
\tag{5}
\]

For example, use \(e^{i\theta_x}=e^{i\pi/4}(\sigma_x-i\tau_x)/\sqrt2\) with independent Ising replicas and expand the real part. Put \(h_{ab}(\theta)=\cos(2\theta_a+2\theta_b)\). Every clock angle is a multiple of \(\pi/2\), so

\[
h_{ab}f_{abcd}=\cos(-\theta_a-\theta_b+\theta_c+\theta_d),
\qquad \langle h_{ab}\rangle_{\rm clk}=G_{ab}^2.
\tag{6}
\]

GKS gives \(H\ge A\), hence \(B+C\ge2c_{abcd}\). Combining (5)–(6) proves the exact identity and lower bound

\[
\boxed{
\operatorname{Cov}_{\rm clk}(f_{abcd},h_{ab})
=B+C-(1+G_{ab}^2)c_{abcd}
\ge(1-G_{ab}^2)c_{abcd}.}
\tag{7}
\]

No comparison between a nearest-neighbor response and a nonlocal response is used here.

## Original mixture

For each source tuple, \(c_{\boldsymbol x}\ge0\) by clock positivity. At the original critical endpoint, the positive normalization \(\bar c_R=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)c_{\boldsymbol x}\) permits the posterior source-tuple probability

\[
\nu_R(\boldsymbol x)
=\frac{\omega_R(\boldsymbol x)c_{\boldsymbol x}}{\bar c_R},
\qquad
\nu_R^{12}(a,b)=\sum_{c,d}\nu_R(a,b,c,d).
\tag{8}
\]

This probability is an accounting device for the existing mixture, not a replacement for its weights. For a fixed probe pair \((a,b)\in S_{1,R}\times S_{2,R}\), Ginibre positivity makes every source-tuple contribution to \(\operatorname{Cov}_{\rm clk}(F_R,h_{ab})\) nonnegative. Retain just the tuples whose first two coordinates equal the probe pair, and apply (7). The actual parity moment identity then gives

\[
\begin{aligned}
\Delta_R(a,b)
&=\frac{G_{ab}^2}{\bar c_R}
\operatorname{Cov}_{\rm clk}(F_R,h_{ab})\\
&\ge G_{ab}^2(1-G_{ab}^2)\nu_R^{12}(a,b).
\end{aligned}
\tag{9}
\]

Equation (9) is the useful finite-volume statement whenever \(\bar c_R>0\), with all quantities at that volume and coupling field.

At criticality, the standing pointwise lower bound \(G_c(a,b)\ge c(1+\|a-b\|_\infty)^{-2}\) gives \(G_c(a,b)^2\ge cR^{-4}\) on the original source pairs. For distinct sites, the one-site conditional mean gives the volume-uniform bound

\[
G_{ab}\le g_*:=\tanh(6\beta_c)<1.
\tag{10}
\]

Indeed, condition \(\sigma_a\) on every other spin and bound the absolute value of its conditional mean by \(\tanh(6\beta_c)\). Dividing (9) by \(G_{ab}^2\) and summing gives (3a) directly. Summing (9) itself and using \(\sum_{a,b}\nu_R^{12}(a,b)=1\) proves the first inequality in (3). The support cardinality bound proves the second. The standing critical lower estimate is the same one already used in [the original four-source normalization](../work/fourth-monotone-response.md#four-source-normalization).

All finite-volume algebra passes through fixed-scale free exhaustion before division by the positive limiting \(\bar c_R\). The original supports and probe sums are finite at that fixed scale. No uniform lower propagator estimate near arbitrary finite-volume boundaries is asserted.

## Probe with the original pair weights

A weaker bound also holds if the probe is averaged with the original normalized first-two profile weights:

\[
\boxed{
\sum_{a,b}\rho_{1,R}(a)\rho_{2,R}(b)\Delta_R(a,b)
\ge cR^{-14}.}
\tag{11}
\]

To see this, write \(v_{ab}=\rho_{1,R}(a)\rho_{2,R}(b)\) and \(k_{ab}=\sum_{c,d}\rho_{3,R}(c)\rho_{4,R}(d)c_{abcd}\). The existing critical source-star bound gives \(c_{abcd}\ge cR^{-6}\), hence \(k_{ab}\ge cR^{-6}\), uniformly on original source tuples. Meanwhile (5) and \(H\ge A\) give \(c_{abcd}\le(B+C)/2\). The standing upper propagator bound and the separation of the source supports therefore imply \(\bar c_R\le CR^{-2}\). Consequently (9) yields

\[
\begin{aligned}
\sum_{a,b}v_{ab}\Delta_R(a,b)
&\ge cR^{-4}\frac{\sum_{a,b}v_{ab}^2k_{ab}}{\bar c_R}\\
&\ge cR^{-8}\sum_{a,b}v_{ab}^2
\ge cR^{-14},
\end{aligned}
\tag{12}
\]

where the last step is Cauchy–Schwarz and \(|S_{1,R}\times S_{2,R}|\le CR^6\).

## Transfer gap

The existing bond comparison concerns \(\Delta_R(u,v)\) for nearest-neighbor \(uv\), with a strictly positive physical edge coupling. Equations (3) and (11) concern distant source pairs. Applying that bond comparison to an absent long edge is unjustified: its local comparison constants degenerate as the inserted edge coupling tends to zero.

A sufficient new input would be, for an original collar cut \(B_R\), an inequality of the form

\[
\sum_{a\in S_{1,R},\,b\in S_{2,R}}\Delta_R(a,b)
\le CR^k\sum_{e\in B_R}\Delta_R(e)
\tag{13}
\]

with a fixed finite exponent \(k\). Such an estimate would combine with (3) and the existing nearest-neighbor comparison to give a polynomial actual collar response. Equation (13) has not been proved here.

Positivity of all Walsh excesses and finite energy alone do not provide this transfer. On three parity sites in a path, let \(\pi\) be independent fair spins and let \(d\mu/d\pi=1+\varepsilon p_1p_3\), with \(0<\varepsilon<1\). Both measures have uniform positive one-site conditional probabilities; every Walsh-moment excess is nonnegative. Yet the sole nonzero excess is \(\Delta(1,3)=\varepsilon\), while \(\Delta(1,2)=\Delta(2,3)=0\). This is an abstract obstruction to an inference from those properties alone, not a counterexample for the original Ising source law. A current, backbone, or Markov transfer must use additional structure of that law.

The source-pinned identity (7) itself explains the caution: multiplying by a parity probe at two source sites reverses their clock charges locally. A polynomial excess of this probe does not by itself quantify where the original source free energy responds to physical coupling changes.

## Status

The new proved output is the source-pair lower bound (3), its scale-independent inverse-propagator form (3a), its exact mixture refinement (9), and its original-weight version (11). No improved nearest-neighbor collar floor, original endpoint thermal-response lower bound, or cooling-staircase estimate is claimed. The complete proof passed [independent review](parity-source-transport-review.md#source-pair) and is retained in the [canonical source-pair section](../work/parity-spatial-response.md#source-pair-floor), with tags S1–S13 and S3a. The four profiles, thermal window, and staircase remain unchanged.
