# Review of native component mass under edge attenuation

Date: 2026-10-06. Reviewed [native-component-laplace.md](native-component-laplace.md) in full after independently reconstructing its finite comparison and checking both tail consequences. This is a mathematical proof review, not a numerical test or proof-assistant certificate. No further subagent was used for this review.

## Finding

The finite comparison and its stated consequences pass. For the original source-weighted single sourced parity component, attenuating the high-temperature parameters on a deterministic edge set gives

\[
\mathbb E_{Q_w^{\mathrm{odd}}}s^{M_F}
\le \frac{V_H(s)}{V_H(1)},\qquad 0\le s\le1.
\]

The argument preserves the original source weights, endpoint mixture, and native component law. It establishes no critical variance drop and hence no unconditional growing-scale mass bound or fourth-defect lower bound.

## Factorization and normalization

Write \(Z_H^{\mathrm{ev}}(s)\) for the sourceless parity partition and \(J_H(s)=Z_H^{\mathrm{ev}}(s)/Z_H^{\mathrm{ev}}(1)\). The probability of an ordered endpoint pair times its conditional parity-graph weight is exactly

\[
\frac{w_aw_b}{Z_H^{\mathrm{ev}}(1)V_H(1)}
\prod_{e\in\eta}t_e.
\]

Thus no additional endpoint factor remains. Given the detailed marked component \(C\), all crossing edges are absent, both source marks belong to its vertex set \(S(C)\), and the exterior is sourceless on \(H\setminus S(C)\). Its internal attenuation factor is \(s^{M_F(C)}\). Consequently the exact identity is

\[
\frac{V_H(s)}{V_H(1)}
=\frac{\mathbb E_{Q_w^{\mathrm{odd}}}
\left[s^{M_F(C)}J_{\mathcal V\setminus S(C)}(s)\right]}{J_H(s)}.
\]

This agrees with equation (8) of the reviewed note. When \(a=b\), the marked component is still retained, including an isolated marked vertex; its exterior remains sourceless and the same factorization applies. Empty exterior graphs have partition one. All parity partitions are positive because they contain the empty graph. Finite-polynomial continuity therefore covers \(s=0\), with \(0^0=1\), as well as zero original couplings and disconnected graphs.

## Domain comparison

For a surviving edge \(e=uv\) with parameter \(t\), put \(g_0=G_{H\setminus e}(u,v)\). Deleting that edge gives the elementary identities

\[
\mathbb P^{\mathrm{ev}}(e\in\eta)
=\frac{t g_0}{1+t g_0}
=\frac{t[G(u,v)-t]}{1-t^2}.
\]

At fixed \(t\), GKS domain monotonicity of \(G(u,v)\) therefore gives domain monotonicity of this individual sourceless parity-edge occupation. Edges absent from the smaller induced graph contribute zero there. Along \(t_e(s)=s t_e\) on \(F\),

\[
\frac{d}{ds}\log Z_S^{\mathrm{ev}}(s)
=\frac1s\sum_{e\in F\cap E(H[S])}
\mathbb P_{S,s}^{\mathrm{ev}}(e\in\eta).
\]

Hence \(d(\log J_S-\log J_H)/ds\le0\). Both logarithms vanish at one, so \(J_S(s)\ge J_H(s)\) for \(s\le1\). Substitution into the exact factorization proves the comparison with the stated direction. This uses no stochastic monotonicity assertion for sourced components or arbitrary parity events.

## Consequence check

Let \(r(s)=V_H(s)/V_H(1)\). For \(0<s<1\) and integer \(m\ge1\), the inequality \(s^{M_F}\ge s^{m-1}\mathbf 1_{\{M_F<m\}}\) proves

\[
\mathbb P(M_F\ge m)\ge[1-r(s)s^{-(m-1)}]_+.
\]

At \(s=0\), it gives \(\mathbb P(M_F\ge1)\ge1-r(0)\). If \(r(1-\epsilon)\le1-c\), where \(0<\epsilon\le1\) and \(0<c<1\), then \(1-(1-\epsilon)^k\le\min(\epsilon k,1)\) gives, with \(q=\mathbb P(M_F\ge c/(2\epsilon))\),

\[
c\le(c/2)(1-q)+q,
\qquad q\ge\frac{c}{2-c}.
\]

The integer threshold convention is correct. For internal nearest-neighbor edges of a cubic region \(D\), the degree bound gives \(M_F\le3|C\cap D|\), yielding the stated vertex threshold \(c/(6\epsilon)\).

Taking left derivatives at one gives the correct sign \(\mathbb E M_F\ge V_H'(1)/V_H(1)\). Since \(K_e'(1)=t_e/(1-t_e^2)\), equation (14) and the recovered mean-response constant \(\tanh\beta/[3(1-\tanh^2\beta)]\) also check.

The critical discussion retains the necessary qualification: a fixed fractional variance drop at \(\epsilon_N=o(N^{-1})\) would supply a superlinear mass threshold through this certificate, but no such drop is proved. A drop at attenuation of order inverse susceptibility would imply the conditional mass hypothesis in the cited strict-power second-moment criterion; that statement inherits the criterion's other assumptions and its endpoint logarithmic limitation. Original-coupling two-point scaling alone does not establish the perturbed variance estimate. The note makes no unjustified change of endpoint law or outer-volume limit.
