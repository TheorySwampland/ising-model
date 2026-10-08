# An actual-source obstruction to parity cut transfer

Research date: 2026-10-08. An explicit finite ferromagnetic Ising graph has an actual positive four-source parity law whose marked parity excess and source relative entropy stay bounded away from zero, while the sum of its parity bond excesses across a separating cut decays exponentially in the cut size. This excludes a generic polynomial transfer from either quantity to that cut sum, even when a connecting source tree and all source-to-cut distances have bounded length.

The hubs have unbounded degree. The graph is not the original cubic critical geometry, and the source consists of four distinct marked leaves rather than the prescribed smooth profiles. The example does not exclude a cubic-specific estimate, and it does not obstruct a sum over all bonds of a connecting source tree: the pendant source-arm excesses can remain positive.

## Graph and four-source normalization

Fix any \(J>0\). For an integer \(m\ge1\), join two vertices \(u,v\) by the \(m\) internally disjoint paths

\[
u-w_j-v,\qquad 1\le j\le m.
\]

Attach the marked leaf \(x_1\) to \(u\), and the three distinct marked leaves \(x_2,x_3,x_4\) to \(v\). Give every edge coupling \(J\), with zero field and free boundary. The graph is simple. Its hub degrees are \(m+1\) and \(m+3\).

The cut

\[
B_m=\{uw_j:1\le j\le m\}
=\partial\{x_1,u\}
\tag{1}
\]

separates the first mark from the other three. A tree connecting all four marks uses the four pendant edges and one two-edge hub path, hence has six edges independently of \(m\). Every mark is within two edges of an endpoint of this cut.

Set

\[
t=\tanh J,\qquad a=\operatorname{artanh}(t^2),\qquad
\rho_m=\tanh(ma),\qquad b=\frac{t}{1+t^2}.
\tag{2}
\]

Summing one intermediate spin gives

\[
\sum_{w=\pm1}e^{Juw+Jwv}
=2\cosh^2J(1+t^2uv).
\]

Thus the hub marginal has effective coupling \(ma\), and \(\langle\sigma_u\sigma_v\rangle=\rho_m\). Conditional means of the marked leaves are \(t\) times their hub spin. Consequently, for distinct \(i,j\in\{2,3,4\}\),

\[
q_S:=\left\langle\prod_{i=1}^4\sigma_{x_i}\right\rangle=t^4\rho_m,
\quad
\langle\sigma_{x_1}\sigma_{x_i}\rangle=t^2\rho_m,
\quad
\langle\sigma_{x_i}\sigma_{x_j}\rangle=t^2,
\quad S=\{x_1,x_2,x_3,x_4\}.
\tag{3}
\]

For arbitrary fixed positive weights \(w_i\), let \(M_i=w_i\sigma_{x_i}\) and \(A=\prod_iw_i\). The actual four-source deficit and its clock normalization are therefore

\[
D_m=-\operatorname{cum}(M_1,M_2,M_3,M_4)=2At^4\rho_m,
\qquad c_m=\frac{D_m}{2A}=t^4\rho_m>0.
\tag{4}
\]

No source labels have been fused, and the normalization cancels exactly as in the original four-source construction.

## Marked parity excess

Use the actual positive common-parity source construction of [parity-response-control.md](../work/parity-response-control.md#parity-moment-and-bond-comparison). Let \(\pi_m\) be the parity marginal of four independent Ising replicas on this graph, with \(p_x\) their spin product. For the single clock character

\[
F_q(\theta)=\cos\left(\sum_{i=1}^4\theta_{x_i}\right),
\]

let \(P_q\) be its nonnegative conditional parity kernel, and set \(\mu_m=P_q\pi_m/c_m\). The accepted finite Gram construction gives \(0\le P_q\le1\); this is an actual probability law, not an arbitrary Fourier-ordered comparison measure.

Write \(h_S(\theta)=\cos(2\sum_{i=1}^4\theta_{x_i})\). The four-state clock angles give \(F_qh_S=F_q\) pointwise. The exact parity moment identity then yields

\[
\mathbb E_{\mu_m}p_S=q_S^2,
\qquad \mathbb E_{\pi_m}p_S=q_S^4,
\]
\[
\boxed{
\mathbb E_{\mu_m}p_S-\mathbb E_{\pi_m}p_S
=t^8\rho_m^2(1-t^8\rho_m^2)
\longrightarrow t^8(1-t^8)>0.}
\tag{5}
\]

The same actual source law has the full Walsh-moment domination stated in the cited theorem. The argument below therefore retains that stronger source structure, not merely the single moment in (5).

## Exact bond excess on the cut

Fix \(e=uw_j\in B_m\), and vary only its physical coupling to \(k\). The other edge of that path and all remaining edges keep coupling \(J\). The effective hub coupling and source normalization become

\[
A_m(k)=(m-1)a+\operatorname{artanh}(t\tanh k),
\qquad c_m(k)=t^4\tanh A_m(k).
\]

At \(k=J\),

\[
A_m'=b,\qquad A_m''=-2b^2,
\qquad
\frac{c_m'}{c_m}=b\frac{1-\rho_m^2}{\rho_m},
\qquad
\frac{c_m''}{c_m}
=-2b^2(1+\rho_m)\frac{1-\rho_m^2}{\rho_m}.
\tag{6}
\]

Also, conditioning \(w_j\) on the two hubs gives the bond correlation

\[
G_e=\langle\sigma_u\sigma_{w_j}\rangle
=b(1+\rho_m).
\tag{7}
\]

Here is a direct conversion of these derivatives into the actual parity excess. Put \(g_e=\cos(\theta_u-\theta_{w_j})\), \(h_e=\cos(2\theta_u-2\theta_{w_j})\), and \(Q_e=\operatorname{Cov}_{\rm clk}(F_q,h_e)\). Physical coupling differentiation in the clock law gives \(c_m'=2\operatorname{Cov}(F_q,g_e)\). Since \(g_e^2=(1+h_e)/2\), a second derivative gives

\[
c_m''=4\operatorname{cum}(F_q,g_e,g_e)
=2Q_e-4G_ec_m',
\qquad
\frac{Q_e}{c_m}=\frac12\frac{c_m''}{c_m}
+2G_e\frac{c_m'}{c_m}.
\tag{8}
\]

The parity moment formula identifies \(\Delta_e:=\mathbb E_{\mu_m}p_up_{w_j}-G_e^4=G_e^2Q_e/c_m\). Substituting (6)–(7) into (8) proves

\[
\boxed{
\Delta_e=b^4(1+\rho_m)^3\frac{1-\rho_m^2}{\rho_m},
\qquad
\sum_{e\in B_m}\Delta_e
=mb^4(1+\rho_m)^3\frac{1-\rho_m^2}{\rho_m}
\sim32b^4m e^{-2ma}.}
\tag{9}
\]

All terms are nonnegative and belong to the actual source parity law. For every fixed \(p\ge0\), \(m^p\sum_{e\in B_m}\Delta_e\to0\), while (5) has a strictly positive limit. Therefore no universal comparison of the marked excess with a polynomial in cut cardinality times this cut sum can hold in this finite-graph class. Bounded source-to-cut distances or the length-six connecting source tree do not repair such a cut-only comparison.

## Source entropy and limitation

For total variation in the half-\(\ell^1\) convention, the bounded character \(p_S\) and Pinsker give

\[
D(\mu_m\Vert\pi_m)
\ge\frac12\big[t^8\rho_m^2(1-t^8\rho_m^2)\big]^2.
\]

Since \(P_q\le1\), its density is at most \(1/c_m\), so

\[
\boxed{
\frac12\big[t^8\rho_m^2(1-t^8\rho_m^2)\big]^2
\le D(\mu_m\Vert\pi_m)
\le\log\frac1{t^4\rho_m}
\le6\log\frac1t.}
\tag{10}
\]

Thus source entropy also remains of constant order while the cut sum tends to zero exponentially. No reverse-entropy bound or full-support assertion is needed.

For a nonnegative mixture of marked tuples with positive source normalizers, the correct joint source law is

\[
\widehat\mu(q,p)=\frac{\omega(q)P_q(p)\pi(p)}{\bar c},
\qquad
\widehat\mu(q)=\frac{\omega(q)c_q}{\bar c},
\qquad \widehat\mu(p\mid q)=\mu_q(p).
\tag{11}
\]

The marked identity \(\mathbb E_{\mu_q}p_{S_q}=q_{S_q}^2\) is conditional on that tuple. It is not an identity for every marked character under the unaugmented original mixture. The present counterexample uses one four-mark tuple and does not replace the prescribed smooth source law in any assertion about the original model.

The fixed coupling may be chosen to equal \(\beta_c\), but the growing hub degrees and noncubic geometry remain essential limitations. The example lacks the original macroscopic source arrangement and cubic critical propagator control. It leaves open a comparison that uses those additional properties. It also leaves open a bound by the excess on every edge of a full connecting source tree or path: the pendant source-arm responses are omitted from \(B_m\) and need not be small. Only transfer to the separating-cut sum is obstructed.

The construction and all displayed formulas use finite exact algebra. No numerical scan, old verifier, canonical or navigation edit, or commit was used. The coordinating investigator independently checked the effective-coupling derivative and the coefficient in (9) before this record was written. All eleven equations and the scope subsequently passed the [complete actual-file review](parity-cut-transfer-obstruction-review.md) by a reviewer who did not participate in the construction or its formulas.
