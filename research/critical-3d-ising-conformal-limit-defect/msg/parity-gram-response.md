# A positive parity representation of the mixed response

Research date: 2026-10-08. Two independent clock copies, equivalently four independent Ising replicas, have an overlap-parity field for which both a clock source character and its bond response admit nonnegative normalized Gram kernels. The kernels use one actual vacuum parity law. For the original four independently summed smooth profiles, the source kernel defines a positive auxiliary law with critical relative entropy at most \(6\log R+C\). A finite positive Gram expansion also gives a bounded likelihood ratio for this same source law under finite-window cooling, uniformly in the outer volume.

This auxiliary law is not the charged residue law or a current collision law. Source and response kernels can have disjoint parity supports, even for four distinct source marks on a path. The thermal derivative has an exact energy-transport term under the positive lift, together with a separate conditional-kernel response. The latter is retained without a sign assertion. No improved endpoint lower bound follows here.

## The common vacuum parity law

Work first on a finite free zero-field ferromagnetic graph \(G=(V,E)\). Its clock measure is
\[
\mu_J^{\rm clk}(d\theta)
=\frac{\exp(2\sum_{e=uv}J_e\cos(\theta_u-\theta_v))}
{Z_{\rm clk}(J)}\,d\theta,
\qquad
\theta_v\in\{0,\pi/2,\pi,3\pi/2\},
\tag{1}
\]
where \(d\theta\) is the uniform probability measure. The clock system is exactly two independent Ising replicas at \(J\), and \(Z_{\rm clk}=Z_{\rm I}^2\) with the normalized-spin partition convention.

Take independent clock copies \(\Theta,\Phi\). Write their angle labels as \(s_v=2\Theta_v/\pi\) and \(s'_v=2\Phi_v/\pi\), and define
\[
\epsilon_v=s_v+s'_v\pmod2,\qquad
\pi_J=\operatorname{Law}(\epsilon).
\tag{2}
\]
Thus \(\pi_J\) is an actual marginal of four independent Ising replicas. Equivalently, \((-1)^{\epsilon_v}\) is the product of their four spins at \(v\), in the fixed clock convention.

Use the matched-parity coordinates from the [finite-group positivity proof](../work/signed-energy-product.md#positivity-on-the-four-state-group):
\[
\Theta=\frac{\pi}{4}(a+b),\qquad
\Phi=\frac{\pi}{4}(a-b)\pmod{2\pi},
\qquad a,b\in(\mathbb Z/8\mathbb Z)^V,\quad a\bmod2=b\bmod2=\epsilon.
\tag{3}
\]
For each \(\epsilon\), let \(X_\epsilon=\epsilon+2(\mathbb Z/4\mathbb Z)^V\), and let averages on \(X_\epsilon\) be uniform. The map in (3) has exactly two preimages per vertex. Consequently, uniform \(\epsilon\), followed by independent uniform \(a,b\in X_\epsilon\), produces independent uniform \(\Theta,\Phi\) before the Gibbs weighting.

Put \(d_e=\mathbf1_u-\mathbf1_v\) and
\[
\chi_e(a)=\cos(\pi d_e\cdot a/4),\qquad
K_{\epsilon,J}(a,b)
=\exp\left(4\sum_eJ_e\chi_e(a)\chi_e(b)\right).
\]
Define
\[
\langle F,K_\epsilon G\rangle
=\mathbb E_{a,b\in X_\epsilon}
[F(a)K_{\epsilon,J}(a,b)G(b)],
\qquad
W_\epsilon=\langle1,K_\epsilon1\rangle>0.
\]
The exact parity law is
\[
\boxed{
Z_{\rm clk}(J)^2=2^{-|V|}\sum_\epsilon W_\epsilon,\qquad
\pi_J(\epsilon)=
\frac{W_\epsilon}{\sum_{\epsilon'}W_{\epsilon'}}.
}
\tag{4}
\]
All terms are finite, and the denominator is strictly positive for every parity pattern.

## Nonnegative normalized kernels

The matrix \(K_\epsilon\) is positive semidefinite. Indeed,
\[
K_{\epsilon,J}(a,b)
=\sum_{\boldsymbol n\in\mathbb N^E}
\left(\prod_e\frac{(4J_e)^{n_e}}{n_e!}\right)
\left(\prod_e\chi_e(a)^{n_e}\right)
\left(\prod_e\chi_e(b)^{n_e}\right).
\tag{5}
\]
The series is absolutely convergent and is a sum of rank-one Gram matrices with nonnegative coefficients. Thus
\(\langle F,K_\epsilon F\rangle\ge0\) for every real \(F\). If \(|F|\le1\), positivity of the entries of \(K_\epsilon\) also gives
\(\langle F,K_\epsilon F\rangle\le W_\epsilon\).

For a charge \(q\), set
\[
C_q(a)=\cos(\pi q\cdot a/4),\qquad
S_{q,e}(a)=
\sin(\pi q\cdot a/4)\sin(\pi d_e\cdot a/4),
\]
\[
P_q(\epsilon)=
\frac{\langle C_q,K_\epsilon C_q\rangle}{W_\epsilon},
\qquad
R_{q,e}(\epsilon)=
\frac{\langle S_{q,e},K_\epsilon S_{q,e}\rangle}{W_\epsilon}.
\tag{6}
\]
Changing an integer representative of \(q\bmod4\) multiplies each vector by a parity-dependent sign, leaving its quadratic form unchanged. Both kernels are well-defined on the clock charge:
\[
0\le P_q(\epsilon)\le1,\qquad
0\le R_{q,e}(\epsilon)\le1.
\]

Write \(f_q(\theta)=\cos(q\cdot\theta)\) and \(g_e(\theta)=\cos(d_e\cdot\theta)\). The sum and difference identities in (3) give the following exact conditional meanings:
\[
\boxed{
\begin{aligned}
P_q(\epsilon)
&=\mathbb E\left[
\frac{f_q(\Theta)+f_q(\Phi)}2\,\middle|\,\epsilon\right],\\
R_{q,e}(\epsilon)
&=\mathbb E\left[
\frac{(f_q(\Theta)-f_q(\Phi))
(g_e(\Theta)-g_e(\Phi))}{4}
\,\middle|\,\epsilon\right].
\end{aligned}}
\tag{7}
\]
These are expectations under the two independent vacuum clock copies before conditioning. Conditional on parity the copies are generally dependent. In particular, the second expression is not being called a conditional covariance of independent clock copies.

Since the two unconditioned copies are independent,
\[
\boxed{
c_q(J)=\mathbb E_{\pi_J}P_q,\qquad
\operatorname{Cov}_{\mu_J^{\rm clk}}(f_q,g_e)
=2\mathbb E_{\pi_J}R_{q,e},\qquad
\partial_{J_e}c_q(J)=4\mathbb E_{\pi_J}R_{q,e}.
}
\tag{8}
\]
This is a normalized positive representation under a common law. It sums the Gram series before dividing by \(W_\epsilon\). It does not divide individual Taylor sectors by a vacuum coefficient that might vanish.

## The original four-profile source law

Keep the prescribed four nonnegative smooth profiles and normalization:
\[
w_{i,R}(x)=b_Rf_i(x/R),\qquad
A_R=\prod_{i=1}^4\sum_xw_{i,R}(x)>0,\qquad
\omega_R(\boldsymbol x)=\frac{\prod_iw_{i,R}(x_i)}{A_R}.
\]
The four supports are disjoint. Let \(q_{\boldsymbol x}=\sum_i\mathbf1_{x_i}\), and define the bounded real source observable
\[
F_R(\theta)=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)
f_{q_{\boldsymbol x}}(\theta),\qquad |F_R|\le1.
\]
Take the finite graph to contain these fixed lattice supports, and assume \(D_R(J)>0\) whenever a normalized source law is used. The undivided kernel identities require no such positivity assumption. All four endpoint sums remain independent. The exact clock identity is
\[
\bar c_R(J):=\langle F_R\rangle_J^{\rm clk}
=\frac{D_R(J)}{2A_R}>0,
\qquad
D_R(J)=-\kappa_J(M_{1,R},M_{2,R},M_{3,R},M_{4,R}).
\tag{9}
\]
No coefficient is changed as the couplings vary.

Average the kernels with these fixed weights:
\[
P_R=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)P_{q_{\boldsymbol x}},
\qquad
R_{R,e}=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)R_{q_{\boldsymbol x},e}.
\]
Then \(0\le P_R,R_{R,e}\le1\), and
\[
\boxed{
\bar c_R=\mathbb E_{\pi_J}P_R,\qquad
\partial_{J_e}\log D_R
=\frac{4\mathbb E_{\pi_J}R_{R,e}}{\bar c_R}.
}
\tag{10}
\]

The positive auxiliary source-parity law and its four-Ising lift are
\[
\boxed{
\mu_{R,J}(d\epsilon)
=\frac{P_R(\epsilon)}{\bar c_R}\,\pi_J(d\epsilon),
\qquad
\widehat\mu_{R,J}(d\Theta\,d\Phi)
=\frac{P_R(\epsilon(\Theta,\Phi))}{\bar c_R}\,
\mu_J^{\rm clk}(d\Theta)\mu_J^{\rm clk}(d\Phi).
}
\tag{11}
\]
The lift retains the vacuum conditional distribution given parity. Since \(P_R\le1\),
\[
\boxed{
D_{\rm KL}(\mu_{R,J}\Vert\pi_J)
=
D_{\rm KL}\!\left(\widehat\mu_{R,J}
\Vert\mu_J^{\rm clk}\otimes\mu_J^{\rm clk}\right)
\le\log\frac1{\bar c_R}
=\log\frac{2A_R}{D_R(J)}.
}
\tag{12}
\]
This is a genuine positive probability law, but it is an auxiliary parity law. It is not identified with the original charged residue field, the collision-conditioned current pair, or their component laws.

At the critical endpoint, the retained [source-star lower bound and critical pointwise lower input](../work/fourth-monotone-response.md#four-source-normalization) give, for every original tuple,
\[
c_{q_{\boldsymbol x},c}
\ge G_c(x_1,x_3)G_c(x_2,x_3)G_c(x_3,x_4)
\ge c_*R^{-6}.
\]
The four fixed compact supports lie within one physical bounded set. Averaging before any change of normalization yields
\[
\boxed{
\bar c_R(0)\ge c_*R^{-6},\qquad
D_{\rm KL}(\mu_{R,0}\Vert\pi_0)
=D_{\rm KL}(\widehat\mu_{R,0}\Vert\mathbb V_0)
\le6\log R+C.
}
\tag{13}
\]
Here \(\mathbb V_0\) denotes the actual four-replica critical vacuum spin law. The common factor \(b_R\) cancels. This bound is stated after the fixed-\(R\) critical limit; it is not a pointwise critical lower bound near arbitrary finite free boundaries.

For cooling in the unchanged window, put \(L_R(u)=\log[D_R(0)/D_R(u)]\). The general bound is only
\[
D_{\rm KL}(\mu_{R,u}\Vert\pi_u)
\le\log\frac{2A_R}{D_R(0)}+L_R(u).
\tag{14}
\]
No \(O(\log R)\) bound at the staircase parameter is inferred without an upper bound on \(L_R(u)\).

## Finite Gram resummation and a bounded likelihood ratio

There is a finite positive expansion of each edge kernel. If \(\epsilon_u=\epsilon_v\), then \(\chi_e\in\{-1,0,1\}\), and
\[
e^{4J_e\chi_e(a)\chi_e(b)}
=1+\sinh(4J_e)\chi_e(a)\chi_e(b)
+[\cosh(4J_e)-1]\chi_e(a)^2\chi_e(b)^2.
\]
If \(\epsilon_u\ne\epsilon_v\), then \(\chi_e\in\{\pm1/\sqrt2\}\), and
\[
e^{4J_e\chi_e(a)\chi_e(b)}
=\cosh(2J_e)+2\sinh(2J_e)\chi_e(a)\chi_e(b).
\tag{15}
\]
Multiplying over edges gives a finite Gram expansion
\[
K_\epsilon(a,b)
=\sum_{\rho}\kappa_{\epsilon,\rho}(J)
\varphi_{\epsilon,\rho}(a)\varphi_{\epsilon,\rho}(b),
\]
where each coefficient is a product of the nonnegative edge coefficients in (15), and each feature \(\varphi_{\epsilon,\rho}\) is independent of the couplings. Consequently both \(W_\epsilon\) and
\[
A_{R,\epsilon}(J)
:=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)
\langle C_{q_{\boldsymbol x}},K_\epsilon C_{q_{\boldsymbol x}}\rangle
=W_\epsilon P_R(\epsilon)
\]
are nonnegative sums of these same products, with fixed squared feature amplitudes. In particular,
\[
\mu_{R,J}(\epsilon)
=\frac{A_{R,\epsilon}(J)}
{\sum_{\epsilon'}A_{R,\epsilon'}(J)}.
\tag{16}
\]

Now cool only a fixed finite window \(W\), with \(m=|W|\), by \(t_e(u)=t_e(0)e^{-u}\), keeping every initial window coupling at most \(\beta_c\). All other couplings stay fixed. Let
\[
D_c=2\cosh(2\beta_c).
\]
For \(c=\cosh(2J)\), direct differentiation in the tangent coordinate gives
\[
\begin{array}{c|ccccc}
\kappa(J)&1&\sinh4J&\cosh4J-1&\cosh2J&2\sinh2J\\ \hline
-\partial_u\log\kappa(J(u))
&0&2c-c^{-1}&2c&c-c^{-1}&c
\end{array}
\tag{17}
\]
for positive coefficients. Every entry lies in \([0,D_c]\). A coefficient identically zero on an absent edge is omitted; finite cooling never changes which remaining feature products have positive coefficients.

For \(u\ge v\ge0\), each nonzero product coefficient therefore has ratio in \([e^{-D_cm(u-v)},1]\). Positive summation gives the same ratio bound for \(W_\epsilon\) and for every nonzero \(A_{R,\epsilon}\). The zero support of the latter is independent of \(u\). Normalizing (16) proves
\[
\boxed{
e^{-D_cm|u-v|}
\le\frac{d\mu_{R,u}}{d\mu_{R,v}}
\le e^{D_cm|u-v|}.
}
\tag{18}
\]
Both measures have the same support. The bound is independent of the outer volume, the source normalizer, and any lower bound on the deficit. In particular, either direction of their relative entropy is at most \(D_cm|u-v|\).

The same finite positive-cone argument applies to a fixed nonnegative combination of response Gram numerators whenever its total mass is positive; this does not give its same-temperature entropy relative to vacuum without retaining that response normalizer.

## A genuine singular-response example

The common vacuum law in (10) does not justify replacing its right side by an expectation of \(R_{R,e}/P_R\) under the source law without checking support. A four-mark path gives an exact obstruction.

Take the induced path \(1-2-3-4\), positive edge couplings \(J_1,J_2,J_3\), and one distinct \(+1\) physical source at each vertex, with fixed unit weights. The unique charged residue flow has degrees \(1,2,1\), while the vacuum residue flow is zero. Thus
\[
c_q=t_1t_2^2t_3,\qquad
t_2\partial_{t_2}\log c_q=2.
\tag{19}
\]
This is a finite four-distinct-source calibration, not the original macroscopic critical collar.

In the coordinates (3), put \(\alpha_i=\pi(a_{i+1}-a_i)/4\), with analogous \(\beta_i\) for the other copy. Conditional on parity, the three edge-pair kernels factor. The underlying uniform reference sum for \(\alpha_i\) runs over multiples of \(\pi/2\) when the endpoint parities agree and over odd multiples of \(\pi/4\) when they disagree; the conditional Gibbs law weights this sum by its edge kernel. Each edge kernel is separately even in \(\alpha_i,\beta_i\). Also
\[
C_q(a)=(-1)^{\epsilon_1}
\cos(3\alpha_1+2\alpha_2+\alpha_3).
\]

When \(\epsilon_2\ne\epsilon_3\), \(\cos(2\alpha_2)=0\). The source quadratic form then contains a middle-edge sine factor whose separately even kernel gives zero. Conversely, when \(\epsilon_2=\epsilon_3\), \(\sin(2\alpha_2)=0\), and the middle-bond response vector has an odd middle-edge factor. It also integrates to zero. Therefore
\[
\boxed{
P_q(\epsilon)=0\quad\text{if }\epsilon_2\ne\epsilon_3,
\qquad
R_{q,23}(\epsilon)=0\quad\text{if }\epsilon_2=\epsilon_3.
}
\tag{20}
\]

Both nonzero sectors really occur. For \(\epsilon=(0,0,1,1)\), use
\(\sin(2\alpha_2)\sin\alpha_2=\cos\alpha_2\) on the odd-quarter sector. Direct edge averaging gives
\[
\boxed{
R_{q,23}(0,0,1,1)
=
\frac{\sinh4J_1}{3+\cosh4J_1}
\cdot\frac12\tanh2J_2
\cdot\frac{\sinh4J_3}{3+\cosh4J_3}>0.
}
\tag{21}
\]
For \(\epsilon=(0,0,0,0)\), the source kernel is
\[
P_q(0,0,0,0)
=
\frac{\sinh4J_1}{3+\cosh4J_1}
\cdot\frac{\cosh4J_2-1}{3+\cosh4J_2}
\cdot\frac{\sinh4J_3}{3+\cosh4J_3}>0.
\]
Every parity pattern has positive vacuum probability. Hence the normalized source-parity law and the middle-bond response-parity law are mutually singular in this example.

In general, the exact nonnegative decomposition is
\[
\boxed{
\partial_{J_e}\log D_R
=
4\mathbb E_{\mu_{R,J}}
\left[\frac{R_{R,e}}{P_R}\mathbf1_{\{P_R>0\}}\right]
+\frac{4}{\bar c_R}
\mathbb E_{\pi_J}\left[R_{R,e}\mathbf1_{\{P_R=0\}}\right].
}
\tag{22}
\]
The second term cannot be omitted from an equality. In the middle-bond path example it carries the entire response. Thus the entropy budget (13) alone does not control the full response kernel through a finite density relative to \(\mu_{R,J}\).

## The exact thermal energy interface

The source lift does supply a precise energy-transport term. Retain the fixed window \(W\), and put
\[
a_e(u)=\frac{t_e(u)}{1-t_e(u)^2},\qquad
\mathcal E_W^{(4)}(u)
=\sum_{e\in W}a_e(u)\sum_{r=1}^4\sigma_{e_-}^{(r)}\sigma_{e_+}^{(r)}.
\]
Let \(\mathbb V_u\) denote the four-replica vacuum spin law. In finite volume define
\[
r_0(\epsilon,u)=-\partial_u\log W_\epsilon(u)
=\mathbb E_{\mathbb V_u}[\mathcal E_W^{(4)}(u)\mid\epsilon],
\qquad
r_S(\epsilon,u)=-\partial_u\log A_{R,\epsilon}(u).
\tag{23}
\]
The source rate \(r_S\) is defined by (23) on \(A_{R,\epsilon}(u)>0\) and is set to zero off this support; all its subsequent uses are under \(\mu_{R,u}\). The finite feature expansion gives \(0\le r_0,r_S\le D_cm\). On the source support,
\[
r_S-r_0=-\partial_u\log P_R(\epsilon,u).
\]
Differentiating the ratio of source and vacuum sums gives
\[
\boxed{
\begin{aligned}
\delta_R(u):=-\partial_u\log D_R(u)
={}&
\mathbb E_{\widehat\mu_{R,u}}\mathcal E_W^{(4)}(u)
-\mathbb E_{\mathbb V_u}\mathcal E_W^{(4)}(u)\\
&+\mathbb E_{\mu_{R,u}}
[-\partial_u\log P_R(\epsilon,u)].
\end{aligned}}
\tag{24}
\]
The first line is actual energy transport under the positive lift. The second is a conditional-kernel response and has no sign asserted here. The same-temperature entropy bound (12) applies to the lift, so a separately proved energy-entropy inequality can be used on the first line. It does not permit deleting the second line.

The formula also follows from conditional covariance. Set
\(X_R=[F_R(\Theta)+F_R(\Phi)]/2\). Its conditional expectation is \(P_R\), and
\[
-\partial_uP_R(\epsilon,u)
=\operatorname{Cov}_{\mathbb V_u}
(X_R,\mathcal E_W^{(4)}(u)\mid\epsilon).
\]
The raw \(X_R\) need not be nonnegative, even though its parity projection is. The zero support in (18) is temperature-independent, so the conditional derivative vanishes there. No hidden division on that set enters (24).

## The actual critical definitions and limiting order

At fixed \(R\), the source observables have finite support. The prescribed critical Ising state, or its finite-window local tilt, therefore defines an actual product law of four replicas and its full parity field \(\epsilon\in\{0,1\}^{\mathbb Z^3}\). Define \(P_R\) and \(R_{R,e}\) by the regular conditional expectations in (7), with the original source mixture. No infinite matrix kernel or global residue-flow law is required.

Their nonnegativity follows without claiming pointwise convergence of full-parity finite-box conditional expectations. Fix any nonnegative bounded cylinder function \(H(\epsilon_T)\) of finitely many parity coordinates. The finite Gram inequalities give
\[
0\le\mathbb E[H X_R]\le\mathbb E H,\qquad
0\le\mathbb E\left[
H\,\frac{(F_R(\Theta)-F_R(\Phi))(g_e(\Theta)-g_e(\Phi))}{4}
\right]\le\mathbb E H.
\]
Every displayed integrand is a bounded local spin observable. Pass to the critical product state, then use conditional expectation and a monotone-class argument, or increasing finite-parity sigma-fields. This proves \(0\le P_R,R_{R,e}\le1\) almost surely for the actual full parity field. Equations (8)–(14) follow by local spin convergence, finite-window differentiation, and the established positive critical source normalizer.

For a finite-parity cylinder event \(E\), the auxiliary law has the direct formula
\[
\mu_{R,u}(E)
=\frac{\mathbb E_{\mathbb V_u}[F_R(\Theta)\mathbf1_E]}
{\mathbb E_{\mathbb V_u}F_R(\Theta)}.
\tag{25}
\]
The event is invariant under interchanging the two clock copies, so the numerator also equals \(\mathbb E[X_R\mathbf1_E]\). Its positivity comes from the Gram projection, not from pointwise positivity of \(F_R\). Formula (25) gives the cylinder limits of the finite-volume auxiliary laws. Passing the finite-volume measure inequalities in (18) to these cylinders and then to their generated sigma-field proves the same bounded likelihood ratio between the actual critical parity laws. It does not require total-variation convergence of full finite-volume parity configurations.

For completeness, the derivative in (24) also has a direct local-tilt construction. Relative to \(\mathbb V_0\), use the unnormalized bounded positive tilt
\[
L_u^{\rm raw}
=\exp\left[\sum_{e\in W}(J_e(u)-J_e(0))
\sum_{r=1}^4\sigma_{e_-}^{(r)}\sigma_{e_+}^{(r)}\right].
\]
Then
\[
P_R(\epsilon,u)
=\frac{\mathbb E_{\mathbb V_0}[X_RL_u^{\rm raw}\mid\epsilon]}
{\mathbb E_{\mathbb V_0}[L_u^{\rm raw}\mid\epsilon]}.
\tag{26}
\]
These bounded local conditional expectations are differentiable in \(u\); their derivatives are obtained inside the expectation. The finite feature bounds also apply to the corresponding unnormalized positive measures on every finite-parity cylinder, and hence pass to the two conditional amplitudes in (26). Their nonzero supports stay fixed and their logarithmic cooling rates lie in \([0,D_cm]\). Thus the logarithmic kernel derivative on the source support is bounded, and (23)–(24) pass with the stated conditional remainder retained.

All critical conclusions take the outer-volume limit at fixed \(R,W,u\). The entropy estimate \(6\log R+C\) is then evaluated at the critical endpoint. Neither the temperature-dependent entropy bound (14) nor the likelihood estimate (18) is promoted to an improved endpoint response estimate along the staircase.

## Scope and contribution

This note supplies a normalized nonnegative four-replica representation, a genuine positive auxiliary source law with a logarithmic critical entropy budget, and finite-window control of its likelihood across temperatures. The exact four-mark path shows why source and response parity weights cannot be silently identified. Formula (24) states the remaining energy-transport interface with its full conditional-kernel term.

The parity Gram construction and the singular-response path calculation were developed in the quartic-response lane. The coordinating investigator supplied the finite two/three-feature edge resummation and proposed the bounded-likelihood application; its coefficient derivatives and limiting argument were independently reconstructed before inclusion. The complete manuscript subsequently passed the [independent actual-file review](charged-cut-parity-review.md), separately from these input checks. The coordinating investigator also read and reconstructed the complete source. No script, numerical scan, source change, navigation edit, or commit was used.
