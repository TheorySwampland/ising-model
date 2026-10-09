# All even source response across two parallel channels

Unit: Ising 3.3.9. Batch 09. Author: cycle_scale.

This is a separate continuation of the frozen work/six-source-response.md. Its equations and proof have not been changed. The result below gives EF13 for a response edge with two pre-existing parallel channels between its endpoints. Thus the response edge can belong to two distinct simple cycles. It does not assert the general EF13 inequality on every graph.

The new step is a finite algebraic composition proof. It uses both the all-even-source theorem SR-A and the endpoint-source strengthening SR-B on the individual channels, each at a precisely realized common port correlation. Local full EF13 alone is not substituted for the stronger input in the odd--odd case.

## 1. Finite model and channel hypothesis

Let \(H_1,H_2\) be finite simple pair Ising graphs. They share exactly two distinct vertices \(u,v\); their other vertices are disjoint. They have no edge \(uv\), no shared edges, and there are no further interactions between their interiors. All channel couplings are finite and nonnegative, and all boundary conditions are free. There is no external field.

Add the response edge \(e=uv\) with arbitrary finite coefficient \(J_e\ge0\). The resulting graph is
\[
H=H_1\cup H_2\cup\{e\}.
\tag{TP1}
\]
Each channel is assumed to have at most one simple \(u\)--\(v\) path in its own ambient graph. It can have arbitrary internal blocks attached at the vertices of that path. Its internal cycle rank is unrestricted away from the path. Zero channel transmissions, disconnected components, and an entirely absent \(u\)--\(v\) route in a channel are allowed.

For the channel \(H_k\), adding a prospective edge \(uv\) therefore satisfies SR3 of work/six-source-response.md. Theorems SR-A and SR-B apply in that augmented channel at every finite nonnegative coefficient of the added edge.

For any even source set \(A\subset V(H)\), with distinct physical vertices, put
\[
G_A=\langle\sigma_A\rangle_H,\qquad
C_e(A)=\operatorname{Cov}_H(\sigma_u\sigma_v,\sigma_A).
\]
The main theorem is
\[
\boxed{\qquad
C_e(A)\le\sum_{\{i,j\}\subset A}C_e(ij)
G_{A\setminus\{i,j\}},
\qquad |A|\text{ even}.
\qquad}
\tag{TP2}
\]
The source set may contain neither, one, or both ports. Its cardinality is unrestricted. All coefficients and moments in (TP2) are those of the actual combined graph \(H\), not a replacement source.

## 2. Conditional source coefficients are nonnegative

First consider any finite zero-field free pair ferromagnet \(K\) with distinct ports \(u,v\), and put \(g_K=\langle\sigma_u\sigma_v\rangle_K\). Finite couplings and positive weights of every spin configuration give \(0\le g_K<1\).

For any source set \(T\), the conditional moment
\[
m_{K,T}(s,t)=E_K[\sigma_T\mid\sigma_u=s,\sigma_v=t]
\]
has, by simultaneous spin reversal, the form
\[
m_{K,T}(s,t)=
\begin{cases}
\alpha_{K,T}+\beta_{K,T}st,&|T|\text{ even},\\
\alpha_{K,T}s+\beta_{K,T}t,&|T|\text{ odd}.
\end{cases}
\tag{TP3}
\]
Both coefficients are nonnegative. Here is an exact derivation, including source sets containing ports. For even \(T\),
\[
\alpha_{K,T}
=\frac{G_K(T)-g_KG_K(T\triangle\{u,v\})}{1-g_K^2}
=\frac{C_{e,K}(T\triangle\{u,v\})}{1-g_K^2}\ge0,
\]
\[
\beta_{K,T}
=\frac{G_K(T\triangle\{u,v\})-g_KG_K(T)}{1-g_K^2}
=\frac{C_{e,K}(T)}{1-g_K^2}\ge0.
\tag{TP4}
\]
The prospective-edge covariance \(C_{e,K}\) exists whether or not that pair coefficient is currently present. For odd \(T\),
\[
\alpha_{K,T}
=\frac{G_K(T\triangle\{u\})-g_KG_K(T\triangle\{v\})}{1-g_K^2}
=\frac{C_{e,K}(T\triangle\{v\})}{1-g_K^2}\ge0,
\]
\[
\beta_{K,T}
=\frac{G_K(T\triangle\{v\})-g_KG_K(T\triangle\{u\})}{1-g_K^2}
=\frac{C_{e,K}(T\triangle\{u\})}{1-g_K^2}\ge0.
\tag{TP5}
\]
Each covariance on these right sides is a covariance of even spin products and is nonnegative by GKS. Formulas (TP4)--(TP5) follow by multiplying (TP3) by \(1,\sigma_u,\sigma_v\) or \(\sigma_u\sigma_v\) and taking expectations. All denominators are strictly positive. In particular
\[
m_{K,\varnothing}=1,\quad
m_{K,\{u\}}=s,\quad m_{K,\{v\}}=t.
\]

Adding any finite interaction on \(uv\) leaves every conditional function \(m_{K,T}\), and hence these coefficients, unchanged. Its weight is constant after the two ports are fixed.

## 3. The actual common port correlation and its local realization

Let \(g_k=G_{H_k}(uv)\) in each isolated channel with no response edge. Conditional on its two port values, the channel's partition weight is a constant times \(1+g_kst\). Since the channel interiors are disjoint, their weights multiply. Therefore the actual marginal on the two ports in \(H\) is
\[
\mu_g(s,t)=\frac{1+gst}{4},\qquad
g=\tanh\!\left(J_e+\operatorname{arctanh}g_1
                         +\operatorname{arctanh}g_2\right).
\tag{TP6}
\]
In particular \(g\ge g_k\), \(g<1\), and, when \(J_e=0\),
\[
g=\frac{g_1+g_2}{1+g_1g_2}.
\]

For each \(k\), introduce the auxiliary channel law obtained by adding the coefficient
\[
\kappa_k=\operatorname{arctanh}g-\operatorname{arctanh}g_k
=J_e+\operatorname{arctanh}g_{3-k}\ \ge0
\tag{TP7}
\]
on the port pair \(uv\). This coefficient is finite. That auxiliary law has exactly the marginal \(\mu_g\), the same conditional interior law as \(H_k\), and the same conditional source coefficients as in (TP3). Its augmented ambient graph still has at most one simple cycle containing the port edge, so SR-A and SR-B apply to it.

Write \(G_{k,g}(T)\) for its source moment and \(E_g\) for averaging functions of the two ports against \(\mu_g\). Then
\[
G_{k,g}(T)=E_g[m_{H_k,T}].
\]
This is also the marginal source moment of \(T\) in the full graph when \(T\subset V(H_k)\). It does not amount to changing any actual channel coupling in \(H\). The auxiliary interaction realizes its true marginal for purposes of applying the proved local inequalities.

For even \(T\), let \(\alpha_{k,T},\beta_{k,T}\) denote the channel coefficients. Then
\[
G_{k,g}(T)=\alpha_{k,T}+g\beta_{k,T},\qquad
C^{k,g}_e(T)=(1-g^2)\beta_{k,T}.
\]
SR-A in the auxiliary law, divided by the positive common factor \(1-g^2\), gives
\[
\boxed{\quad
\beta_{k,T}\le
\sum_{\{i,j\}\subset T}\beta_{k,ij}
G_{k,g}(T\setminus\{i,j\}),
\qquad |T|\text{ even}.
\quad}
\tag{TP8}
\]
This includes even \(T\) containing ports.

There is a second local input. If \(T\) is odd and excludes both ports, apply SR-B to the even source sets \(\{v\}\cup T\) and \(\{u\}\cup T\), respectively. Their conditional even coefficients are \(\alpha_{k,T}\) and \(\beta_{k,T}\). Since multiplication by \(\sigma_v\) or \(\sigma_u\) interchanges the appropriate odd coefficient with the even parity coefficient, one obtains
\[
\boxed{\quad
\begin{split}
\alpha_{k,T}&\le\sum_{i\in T}\alpha_{k,i}
                 G_{k,g}(T\setminus\{i\}),\\
\beta_{k,T}&\le\sum_{i\in T}\beta_{k,i}
                 G_{k,g}(T\setminus\{i\}).
\end{split}
\quad}
\tag{TP9}
\]
Here the coefficients for a single source \(i\) are those in
\(m_{H_k,\{i\}}=\alpha_{k,i}s+\beta_{k,i}t\).
There is no assertion of (TP9) for odd \(T\) that already contains a port. Source allocation below is arranged so that this unproved extension is never needed.

## 4. Composition when the two assigned source sets are even

Assign each physical source to exactly one of the channels containing it, producing a disjoint partition \(A=A_1\sqcup A_2\). Interior sources have only one possible assignment; the port sources will be assigned in Section 6. Suppose first that \(A_1,A_2\) are both even.

Conditioning on the ports makes the channel interiors independent. Thus
\[
m_{H,A}
=(\alpha_{1,A_1}+\beta_{1,A_1}p)
 (\alpha_{2,A_2}+\beta_{2,A_2}p),
\qquad p=st,
\]
and its parity coefficient is
\[
\beta_A=\alpha_{1,A_1}\beta_{2,A_2}
              +\beta_{1,A_1}\alpha_{2,A_2}.
\tag{TP10}
\]
Port source factors are included exactly once because the assignment is disjoint.

Consider a pair \(i,j\) assigned to channel 1. Its conditional coefficient in the full graph is the same \(\beta_{1,ij}\) as in that channel, since the other channel has no source in this pair. The residual source moment is
\[
\begin{split}
G_{A\setminus\{i,j\}}
&=E_g\!\left[
m_{H_1,A_1\setminus\{i,j\}}
(\alpha_{2,A_2}+\beta_{2,A_2}p)\right]\\
&\ge \alpha_{2,A_2}\,
G_{1,g}(A_1\setminus\{i,j\}).
\end{split}
\tag{TP11}
\]
The omitted term is nonnegative: for any even residual set \(R\),
\[
E_g[p\,m_{H_1,R}]=g\alpha_{1,R}+\beta_{1,R}\ge0.
\]
Multiplying (TP11) by \(\beta_{1,ij}\), summing, and using (TP8) shows that the pairs inside channel 1 pay
\(\alpha_{2,A_2}\beta_{1,A_1}\).
The same argument in channel 2 pays
\(\alpha_{1,A_1}\beta_{2,A_2}\).
Together they pay (TP10):
\[
\beta_A\le
\sum_{\{i,j\}\subset A_1\ {\rm or}\ \{i,j\}\subset A_2}
\beta_{ij}G_{A\setminus\{i,j\}}.
\tag{TP12}
\]
Cross-channel terms, if present, are nonnegative and need not be used. This argument permits a port or both ports in one of the even assigned sets.

## 5. Composition when the two source sets are odd and exclude ports

Now suppose that \(A_1,A_2\) are both odd and contain no ports. The conditional product is
\[
(\alpha_{1,A_1}s+\beta_{1,A_1}t)
(\alpha_{2,A_2}s+\beta_{2,A_2}t).
\]
Its parity coefficient is again the expression (TP10).

For a cross-channel actual pair \(i\in A_1,j\in A_2\), conditional independence gives the exact coefficient
\[
\boxed{\quad
\beta_{ij}
=\alpha_{1,i}\beta_{2,j}
  +\beta_{1,i}\alpha_{2,j}.
\quad}
\tag{TP13}
\]
Both remaining channel source sets are even. If their conditional polynomials are \(a+bp\) and \(c+dp\), their actual joint moment satisfies
\[
E_g[(a+bp)(c+dp)]
-(a+bg)(c+dg)=(1-g^2)bd\ge0.
\]
Therefore
\[
G_{A\setminus\{i,j\}}
\ge G_{1,g}(A_1\setminus\{i\})\,
     G_{2,g}(A_2\setminus\{j\}).
\tag{TP14}
\]
This is an elementary two-port covariance identity, not an assumption that the channels are unconditionally independent.

Put \(R_{k,i}=G_{k,g}(A_k\setminus\{i\})\). From (TP13)--(TP14),
\[
\begin{split}
\sum_{i\in A_1,j\in A_2}\beta_{ij}G_{A\setminus\{i,j\}}
&\ge
\left(\sum_{i\in A_1}\alpha_{1,i}R_{1,i}\right)
\left(\sum_{j\in A_2}\beta_{2,j}R_{2,j}\right)\\
&\quad+
\left(\sum_{i\in A_1}\beta_{1,i}R_{1,i}\right)
\left(\sum_{j\in A_2}\alpha_{2,j}R_{2,j}\right)\\
&\ge
\alpha_{1,A_1}\beta_{2,A_2}
+\beta_{1,A_1}\alpha_{2,A_2}
=\beta_A .
\end{split}
\tag{TP15}
\]
The second inequality is precisely the two inequalities (TP9) in each channel. Same-channel pairs are not needed in this parity case.

## 6. Every physical placement of port sources is covered

Let \(I_k=A\cap(V(H_k)\setminus\{u,v\})\), and let
\(P_A=A\cap\{u,v\}\). The sets \(I_1,I_2,P_A\) are disjoint and exhaust \(A\). The following assignments avoid applying (TP9) to an odd set containing a port.

- **No port is a source.** Take \(A_k=I_k\). Their parities agree because \(|A|\) is even. If both are even, use Section 4; if both are odd, they exclude ports and Section 5 applies.
- **Exactly one port is a source.** The two internal source counts have opposite parity. Assign that port to the channel whose internal source count is odd. Both resulting \(A_k\) are even, so Section 4 applies. This works whether the source port is \(u\) or \(v\).
- **Both ports are sources, and both internal counts are even.** Assign both ports to channel 1. Both assigned source counts remain even. Use Section 4.
- **Both ports are sources, and both internal counts are odd.** Assign \(u\) to channel 1 and \(v\) to channel 2. Both assigned source counts become even. Use Section 4.

These cases are exhaustive: with two port sources the sum of the internal counts is even, so their parities agree. Each physical source occurs exactly once. Empty assigned sets are allowed; their parity coefficient is zero and the local sums are empty.

Sections 4--5 therefore prove
\[
\beta_A\le\sum_{\{i,j\}\subset A}\beta_{ij}G_{A\setminus\{i,j\}}
\]
in every case. In the actual full port law, conditioning yields
\[
C_e(A)=(1-g^2)\beta_A,\qquad
C_e(ij)=(1-g^2)\beta_{ij}.
\tag{TP16}
\]
Multiplication by the common strictly positive factor proves (TP2). This completes the theorem for every finite \(J_e\ge0\), including \(J_e=0\). No channel correlation, source amplitude or response coefficient was divided out.

## 7. An actual pressure consequence for the distinguished edge

The theorem covers all even source degrees, so it pays the full field-polynomial denominator exactly as in SR22--SR23. For any finite nonnegative site field \(\boldsymbol h\), on arbitrary support \(Q\subset V(H)\),
\[
0\le\langle\sigma_u\sigma_v\rangle_{\boldsymbol h}
                -G_{uv}
\le\sum_{\{i,j\}\subset Q}\tanh h_i\,\tanh h_j\,C_e(ij).
\tag{TP17}
\]
To see the full normalization explicitly, put \(r_i=\tanh h_i\) and
\(Z_Q^*=\sum_{A\subset Q,\ |A|\ {\rm even}}r_A G_A\).
The left side is
\(\sum_A r_A C_e(A)/Z_Q^*\).
Using (TP2) and regrouping by \(\{i,j\}\) leaves the even-source sum on \(Q\setminus\{i,j\}\), which is at most \(Z_Q^*\) by nonnegativity. This proves (TP17) without a truncation in \(h\).

Keep the two channel laws fixed and change only the distinguished coefficient from \(J_e^-\) to \(J_e^+\), with \(0\le J_e^-\le J_e^+<\infty\). For a fixed nonnegative source \(M_w=\sum_iw_i\sigma_i\), let \(V_\pm\) be its two zero-field variances and \(p_\pm(hw)=\log\langle e^{hM_w}\rangle_\pm\). Integrating (TP17), using
\(\partial_{J_e}V=2\sum_{i<j}w_iw_jC_e(ij)\), gives
\[
\boxed{\quad
0\le p_+(hw)-p_-(hw)\le \tfrac12h^2(V_+-V_-),
\qquad h\in\mathbb R .
\quad}
\tag{TP18}
\]
Negative \(h\) follows by global spin reversal. A changing edge elsewhere in the graph would need its own verified decomposition; (TP18) does not grant an unrestricted ordered-coupling theorem on every theta graph. No \(h\)-derivative bound is inferred from this pressure inequality.

## 8. Precise gain and remaining boundaries

Taking both channels to be simple internally disjoint \(u\)--\(v\) paths, and adding the edge \(uv\), produces a graph where \(e\) lies in two distinct simple cycles. Arbitrary zero-field ferromagnetic one-vertex decorations along either path are permitted by the local SR hypotheses. Thus (TP2) is a genuine multiple-cycle extension of the unique-cycle response theorem, including exactly one endpoint among the six source sites.

The composition also makes the extra local hypothesis visible. For even assigned source sets, local (TP8) is enough. For odd assigned source sets, the proof uses the endpoint-source bound (TP9). If a general two-port block were known only to satisfy full EF13, applying it to \(\{u\}\cup T\) would also leave pairs wholly inside \(T\); those extra nonnegative terms cannot simply be discarded to obtain (TP9). No closure theorem for arbitrary two-port blocks from full EF13 alone has been proved.

Nor has this manuscript shown that the endpoint-source strengthening SR-B is preserved by the parallel operation. The output theorem is full EF13. Iterating a composition that requires (TP9) needs to check that input again. An arbitrary number of parallel channels and general series/parallel reductions are left for separate analysis; no unstated closure is used here.

No new random search or numerical experiment was run for this theorem. Its conditional coefficients, local added couplings, same-channel terms, cross-channel terms and port assignments are explicit finite identities or inequalities.

The original critical three-dimensional scaling-limit goal remains open. This result removes one finite response obstruction on a specified multiple-cycle class. It supplies no original fixed-source positive fourth amplitude, bounded normalized Lee--Yang first zero, pure power-law scaling, unique real-mesh limit, or conformal covariance. Arbitrary large attached blocks are allowed locally, so no source-scale gain is inferred merely from the channel decomposition.
