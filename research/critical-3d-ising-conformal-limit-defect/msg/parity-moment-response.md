# Parity moment transport and the original response

Research date: 2026-10-08. Baseline: `ab2717750196cb0979dce3651815a7f54eaeb513`. The original positive source parity law dominates the vacuum law on every Walsh character. More quantitatively, at the original critical coupling, the physical response on each nearest-neighbor bond is comparable, with fixed constants, to the excess of its parity correlation under that source law. Thus the actual covariance between binary orbit records is bounded above and below by a positive parity energy excess, with the exponentially small error already established for the original collar cuts.

The comparison uses the original four independently smeared nonnegative profiles. The independently derived two-hub response tree then supplies a strictly positive parity excess and a length-exponential lower bound for the actual covariance on every original collar cut. Neither bound is uniform in the macroscopic scale. The proof does not require a sign for the Fourier coefficients of conditional physical energy, an identification of the two record laws, or absolute continuity of a response kernel with respect to its source kernel.

## Original law and notation

Use the normalization and the positive common-parity construction in [Charged-cut response and a positive parity law](../work/charged-cut-parity-response.md). In particular,

\[
F_R(\theta)=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)
\cos\left(\sum_{i=1}^4\theta_{x_i}\right),\qquad
\bar c_R=\langle F_R\rangle_{\rm clk}=\frac{D_R}{2A_R}>0.
\tag{1}
\]

Let \(\Theta,\Phi\) be independent vacuum clock copies, equivalently four independent Ising replicas. Their common parity spin is

\[
p_x=\prod_{r=1}^4\sigma_x^{(r)}
=\cos(2\Theta_x)\cos(2\Phi_x)\in\{-1,1\}.
\tag{2}
\]

Write \(\pi_J\) for its vacuum law and \(\mu_{R,J}=P_R\pi_J/\bar c_R\) for the positive source law, where
\(P_R=\mathbb E[(F_R(\Theta)+F_R(\Phi))/2\mid p]\).
For a finite vertex set \(S\), put \(p_S=\prod_{x\in S}p_x\) and \(q_S=\langle\sigma_S\rangle_J\).

All identities are first proved in a finite free graph. They then pass to the actual critical state with the original fixed profiles by fixed-scale exhaustion.

## Exact cylinder moment

Set \(h_S(\theta)=\cos(2\sum_{x\in S}\theta_x)\). Since each angle is a multiple of \(\pi/2\), this is the product of \(\cos(2\theta_x)\) over \(S\), and its clock mean is \(q_S^2\). Independence of the two clock copies before parity conditioning gives

\[
\boxed{
\mathbb E_{\mu_{R,J}}p_S
=\frac{q_S^2}{\bar c_R}
\langle F_Rh_S\rangle_{\rm clk},\qquad
\mathbb E_{\pi_J}p_S=q_S^4.}
\tag{3}
\]

The source-character Ginibre covariance is nonnegative for every \(h_S\). Summing it with the original nonnegative \(\omega_R\) yields

\[
\boxed{
\mathbb E_{\mu_{R,J}}p_S-\mathbb E_{\pi_J}p_S
=\frac{q_S^2}{\bar c_R}
\operatorname{Cov}_{\rm clk}(F_R,h_S)\ge0.}
\tag{4}
\]

For odd \(|S|\), both sides of (3) vanish by spin-flip symmetry. Equation (4) is moment domination on all Walsh characters, not stochastic domination in the sitewise spin order.

Equation (3) also constructs the infinite-volume source parity law without a locality assumption on \(P_R\). Compactness gives subsequential limits of the finite-volume positive laws. At fixed \(R\), every right side of (3) converges under the prescribed critical Ising exhaustion, and Walsh moments determine every finite parity marginal. All subsequential limits therefore agree. The resulting law is the unique exhaustion limit of \(\mu_{R,J}\).

## Local doubled-character comparison

For a bond \(e=uv\), write

\[
g_e(\theta)=\cos(\theta_u-\theta_v),\quad
h_e(\theta)=\cos(2\theta_u-2\theta_v),\quad
G_e=\langle\sigma_u\sigma_v\rangle_J,
\]
\[
C_e=\operatorname{Cov}_{\rm clk}(F_R,g_e),\quad
Q_e=\operatorname{Cov}_{\rm clk}(F_R,h_e),\quad
\Delta_e=\mathbb E_{\mu_{R,J}}p_up_v-G_e^4
=\frac{G_e^2Q_e}{\bar c_R}\ge0.
\tag{5}
\]

First fix one source character. In the common-parity Gram kernel, let
\(\alpha=\pi d_e\cdot a/4\), \(\chi=\cos\alpha\), and
\(v=\sin(\pi q\cdot a/4)\sin\alpha\).
The response vectors for \(g_e,h_e\) are respectively \(v,2\chi v\). Denote their normalized kernels by \(R_1,R_2\).

If \(p_u=p_v\), then \(\sin(2\alpha)=0\), so \(R_2=0\). If \(p_u\ne p_v\), then \(\chi^2=1/2\). Removing only edge \(e\) from the positive semidefinite kernel gives \(K^{-e}\); with

\[
A=\langle v,K^{-e}v\rangle\ge0,\qquad
B=\langle\chi v,K^{-e}\chi v\rangle\ge0,\qquad
c=\cosh(2J_e),\quad s=\sinh(2J_e),
\]

the exact edge expansion gives

\[
W_pR_1=cA+2sB,\qquad
W_pR_2=2sA+4cB.
\tag{6}
\]

Consequently, on the opposite-parity sector,

\[
2\tanh(2J_e)R_1\le R_2
\le2\coth(2J_e)R_1.
\tag{7}
\]

Average the source character with \(\omega_R\), then average parity with its actual vacuum law. The Ginibre identities are \(C_e=2\mathbb E_\pi R_1\) and \(Q_e=2\mathbb E_\pi R_2\). The upper inequality in (7) is valid after including the equal-parity sector, and yields

\[
Q_e\le2\coth(2J_e)C_e,\qquad
\boxed{
\partial_{J_e}\log D_R=\frac{2C_e}{\bar c_R}
\ge\tanh(2J_e)\frac{\Delta_e}{G_e^2}.}
\tag{8}
\]

The lower inequality in (7) alone does not compare the full averages, because \(R_1\) can have equal-parity mass. The next argument controls that contribution using the finite degree of the original lattice.

## Reverse comparison by edge deletion

Delete only \(e\), denote the resulting clock expectation by \(\langle\cdot\rangle_0\), and set

\[
\begin{gathered}
t=\tanh J_e,\qquad \gamma_e=\langle\sigma_u\sigma_v\rangle_0,
\qquad d=1+t\gamma_e,\\
U=\operatorname{Cov}_0(F_R,g_e)\ge0,\qquad
V=\operatorname{Cov}_0(F_R,h_e)\ge0.
\end{gathered}
\tag{9}
\]

The inequalities are again Ginibre inequalities with the original source. Tilting the two independent Ising copies by the restored edge multiplies their joint density by
\((1+t\sigma_u\sigma_v)(1+t\tau_u\tau_v)/d^2\).
Expansion gives the exact identities

\[
\begin{aligned}
C_e&=\frac{1-t^2}{d^3}
\big[(1-t\gamma_e)U+tV\big],\\
Q_e&=\frac{1-t^2}{d^4}
\big[2t(1-\gamma_e^2)U+
(1+2t\gamma_e+t^2)V\big].
\end{aligned}
\tag{10}
\]

For completeness, if \(A_0=\langle F_R\rangle_0\), the numerator of the restored source mean is \(A_0d^2+2tU+t^2V\). The analogous edge-tilt expansions for \(\langle F_Rg_e\rangle_J\) and \(\langle F_Rh_e\rangle_J\), followed by subtraction of the respective products of means, give (10). The restored means of \(g_e,h_e\) are \((\gamma_e+t)/d\) and \(((\gamma_e+t)/d)^2\).

When \(C_e>0\), the ratio \(Q_e/C_e\) is a convex combination of

\[
r_U=\frac{2t(1-\gamma_e^2)}{1-t^2\gamma_e^2},\qquad
r_V=\frac{1+2t\gamma_e+t^2}{t(1+t\gamma_e)}.
\tag{11}
\]

Here \(r_U\le2\le r_V\), and \(r_U\) decreases with \(\gamma_e^2\). If \(C_e=0\), (10) forces \(U=V=Q_e=0\), so the same comparison holds without division.

In the original nearest-neighbor lattice with all couplings at most \(\beta_c\), deleting \(e\) leaves at most five nonzero couplings incident to \(u\). The one-site conditional mean therefore gives

\[
0\le\gamma_e\le\gamma_*:=\tanh(5\beta_c)<1.
\tag{12}
\]

No independence among the remaining neighbors is used. At the homogeneous critical endpoint put

\[
m_c=\frac{2t_c(1-\gamma_*^2)}{1-t_c^2\gamma_*^2}>0.
\tag{13}
\]

Equations (10)--(13) imply \(Q_e\ge m_cC_e\). Together with (8), this proves the two-sided original-state comparison

\[
\boxed{
\tanh(2\beta_c)\frac{\Delta_e}{G_e^2}
\le\partial_{J_e}\log D_R
\le\frac{2}{m_c}\frac{\Delta_e}{G_e^2}.}
\tag{14}
\]

All constants are independent of \(R\), the outer volume, and the bond. In particular, since \(t_c\le G_e\le1\), the response vanishes exactly when the nearest-neighbor parity excess vanishes. This statement does not divide a response kernel by \(P_R\), and remains valid when their parity supports differ.

The comparison is uniform along the original physical weakening \(0\le s\le\beta_c/2\). For any bond of \(W_R\), put \(t_- =\tanh(\beta_c/2)\) and \(m_*=2t_-(1-\gamma_*^2)/(1-t_-^2\gamma_*^2)>0\). The deleted-edge bound (12) remains valid, while \(t\ge t_-\), and the function \(2t(1-\gamma_*^2)/(1-t^2\gamma_*^2)\) increases with \(t\). Thus (14) holds at that parameter with its lower coefficient replaced by \(\tanh(2J_e(s))\), its upper coefficient replaced by \(2/m_*\), and all source-law quantities evaluated at the same parameter. The positive source normalization throughout this interval is supplied by the [original-profile source fan](parity-fan-support.md). No bound on the accumulated cooling loss is used or inferred here.

## Original collar covariance

For a set \(B\) of original critical bonds define

\[
\mathcal P_R(B)=\sum_{e\in B}\frac{\Delta_e}{G_e^2}\ge0,
\qquad
\delta_R(0;B)=a_c\sum_{e\in B}\partial_{J_e}\log D_R.
\tag{15}
\]

Summing (14) gives an actual comparison with no error:

\[
a_c\tanh(2\beta_c)\mathcal P_R(B)
\le\delta_R(0;B)
\le\frac{2a_c}{m_c}\mathcal P_R(B).
\tag{16}
\]

For every original complete collar cut \(B\), combine this with the [binary orbit estimate](../work/charged-cut-parity-response.md#binary-cut-response):

\[
\boxed{
a_c\tanh(2\beta_c)\mathcal P_R(B)-CR^6e^{-cR^2}
\le\mathcal T_{R,B}
\le\frac{2a_c}{m_c}\mathcal P_R(B)+CR^6e^{-cR^2}.}
\tag{17}
\]

For the \(M\asymp R\) original disjoint cuts with union \(C_R\), the same bounds hold for \(\sum_{i=1}^M\mathcal T_{R,B_i}\) and \(\mathcal P_R(C_R)\), with error \(CR^7e^{-cR^2}\). The full-window response satisfies (16) with \(B=W_R\); no equality between the full window and the cut union is asserted.

The ordinary parity energy excess \(\sum_{e\in B}\Delta_e=\mathbb E_\mu\sum_{e\in B}p_up_v-\mathbb E_\pi\sum_{e\in B}p_up_v\) lies between \(t_c^2\mathcal P_R(B)\) and \(\mathcal P_R(B)\). Thus (16)--(17) may also be written with that unweighted excess and fixed modified constants.

## Strict original-cut floor

The full actual proof [A local response tree improves the endpoint floor](parity-tree-response-floor.md) establishes the following local insertion. For a probe bond \(e=uv\), join two of the original selected source sites to \(u\) and two to \(v\) by four disjoint arms, together with the central edge \(e\), forming a two-hub tree of length \(L\). If \(L\le CR\), its retained positive Gram term gives

\[
R_{R,e}(p)\ge cR^{-12}e^{-CR}\mathbf1_{\{p_u\ne p_v\}}.
\tag{18}
\]

The factor \(R^{-12}\) retains one positive tuple in the unchanged four-source mixture. At the critical endpoint, the same one-site bound used in that proof gives

\[
\pi(p_u\ne p_v)=\frac{1-G_e^4}{2}
\ge q_*:=\frac{1-\tanh^4(6\beta_c)}2>0.
\tag{19}
\]

The lower inequality in (7), now restricted to precisely this opposite-parity contribution, therefore implies

\[
\Delta_e
=\frac{2G_e^2}{\bar c_R}\mathbb E_\pi R_2
\ge\frac{4G_e^2\tanh(2\beta_c)}{\bar c_R}
\mathbb E_\pi[R_{R,e}\mathbf1_{\{p_u\ne p_v\}}]
\ge cR^{-12}e^{-CR}.
\tag{20}
\]

Here \(G_e\ge t_c\), \(0<\bar c_R\le1\), and (19) were used. In particular, this is a definite original-source parity excess, not only a criterion involving an unestimated excess.

The probe may be chosen on every original collar cut, uniformly. Indeed, those cuts are \(B_k=\partial A_k\), where \(A_0=RP\cap\mathbb Z^3\), \(A_k=\{\operatorname{dist}_1(\cdot,A_0)\le k\}\), and \(0\le k\le\lfloor\eta R\rfloor\). All their rescaled endpoints lie, for large \(R\), in the compact collar \(K=\{z:\operatorname{dist}_\infty(z,\partial P)\le2\eta\}\). This collar is a positive distance from all four source supports. Choose once and for all the four positive source points used in the tree proof.

For any probe in this collar, start its four arms inside a fixed-radius source-free ball, along the four transverse lattice directions specified in the tree proof. Outside that ball, disjoint polygonal curves in three dimensions connect the four separated exits to the four selected source points. Each such routing has positive clearance away from its designated shared hub and from the central edge. A sufficiently small change of the rescaled probe position preserves the routing by adjusting its exit segments inside disjoint neighborhoods. Compactness of \(K\), and the finite set of probe orientations, therefore give a finite family of routings with uniformly bounded total length and uniformly positive clearance outside the prescribed hub segments. Lattice approximation for all sufficiently large \(R\) gives disjoint arms of total length \(L\le CR\), with one constant for every cut. This is the same local insertion as (18), with the probe selected from \(B_k\); it does not alter any physical coupling or the collar.

Choose one probe \(e_k\in B_k\). Equations (17) and (20) now give, for every original cut and all sufficiently large \(R\),

\[
\boxed{
\mathcal T_{R,B_k}
\ge cR^{-12}e^{-CR}-CR^6e^{-cR^2}
\ge c'R^{-12}e^{-C'R}>0.}
\tag{21}
\]

The constants are uniform in \(k\). For \(M\asymp R\) retained disjoint cuts, summing gives \(\sum_{k=1}^M\mathcal T_{R,B_k}\ge cR^{-11}e^{-CR}\), after a change of constants. This is actual between-orbit covariance control under the original critical reference. It remains a vanishing lower bound and does not establish a nonzero limiting fourth amplitude.

## Review status

Independent derivation checks covered both local comparison arguments, the edge-deletion finite-energy bound, and the inherited orbit-error factors before this source was written. The complete actual source of the two-hub response floor was read before adding (18)--(21). The complete note passed the [independent actual-file audit](parity-fan-response-review.md); the coordinating investigator and research lead also read and reconstructed it in full. No navigation, canonical file, source profile, thermal window, or staircase is changed by this note.
