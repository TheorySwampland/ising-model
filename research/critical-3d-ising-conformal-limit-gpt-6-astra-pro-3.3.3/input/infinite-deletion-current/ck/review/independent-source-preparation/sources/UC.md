# Uniform critical spin kernels and random infinite deletion

Unit: **Ising 3.3.3**. Candidate UC-v1. Author: root / Lacia. Original problem: **OPEN**.

## 1. Outcome and exact model

The zero-field nearest-neighbor Ising model on \(\mathbb Z^3\) is fixed at its actual critical coupling \(J_e=\beta_c\), with bare nearest-neighbor strength one. Write \(G(u-v)=\langle\sigma_u\sigma_v\rangle\) for its free critical two-point function. The published critical-continuity theorem of Aizenman, Duminil-Copin and Sidoravicius (ADS, Corollaries 1.4–1.5) gives vanishing plus magnetization. This is a lattice Gibbs-state input, not existence or uniqueness of the requested renormalized field.

We prove a uniform approximation of every fixed finite spin marginal for **all** vertex/edge subgraphs of this critical lattice. It makes the free spin law a continuous function of the locally observed deletion mask. Applied to AR's original Gaussian-source component law, it identifies GM11's square defect with the genuine covariance-square on the IIC's random infinite complement. The argument uses no infinite partition-function quotient and no quantitative magnetization rate.

Let \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), \(L\) an integer, and define
\[
 m_L(u)=\langle\sigma_u\rangle^+_{\Lambda_L,\beta_c},
 \qquad
 \epsilon_L(B)=\sum_{u\in B}m_L(u).
 \tag{UC1}
\]
For each fixed finite \(B\subset\mathbb Z^3\), \(\epsilon_L(B)\to0\) as \(L\to\infty\), once \(B\subset\Lambda_L\). The plus boundary in UC1 fixes all exterior lattice spins to \(+1\). Only this qualitative, fixed-\(B\) convergence is used.

A graph \(H\) consists of any retained vertex set and any subset of its nearest-neighbor edges. Each retained edge has coupling \(\beta_c\); each omitted edge has coupling zero. There are no applied fields, no ghost, and no wired boundary along a hole. Finite holes, infinite holes, infinite components, disconnected graphs and isolated retained vertices are all allowed. A spin on a deleted coordinate is represented by the deterministic value zero. Thus all graph spin laws live on the common compact space \(\{-1,0,1\}^{\mathbb Z^3}\). The induced vertex-deletion graph \(\mathbb Z^3\setminus C\) is a particular case.

## 2. A finite simultaneous coupling

Fix \(H\), \(L\), and \(D=V(H)\cap\Lambda_L\). If \(D\) is empty, all comparisons below are immediate; otherwise use the following coupling. Given any exterior spin configuration \(\tau\) on \(H\setminus\Lambda_L\), the conditional Hamiltonian on \(D\) has the retained internal couplings and fields
\[
 h_i^\tau=\beta_c\!\!\sum_{\substack{j\notin\Lambda_L\\\{i,j\}\in E(H)}}\tau_j,
 \qquad -h_i^+\le h_i^\tau\le h_i^+,
 \quad
 h_i^+=\beta_c\,\#\{j\notin\Lambda_L:\{i,j\}\in E(H)\}.
 \tag{UC2}
\]
Free boundary corresponds to the same internal graph with field zero. Let \(\nu^-,\nu^0,\nu^\tau,\nu^+\) denote these four finite Gibbs laws.

Here is the complete finite coupling argument. At an update of vertex \(i\), a heat-bath chain puts \(+1\) with probability
\[
 \frac{1+\tanh(h_i+\sum_jJ_{ij}\eta_j)}2.
 \tag{UC3}
\]
This probability increases in each neighboring spin and in \(h_i\), since all \(J_{ij}\ge0\). Use the same random vertex and uniform random number to update all four chains. Start the minus and plus chains respectively at the all-minus and all-plus configurations, with each middle chain anywhere between them. The order \(\eta^-\le\eta^0,\eta^\tau\le\eta^+\) is preserved. The two middle chains need not be ordered relative to each other.

The joint chain has a stationary subsequential Cesàro law on its finite state space. Each marginal is its prescribed Gibbs law, since its single-chain finite heat-bath dynamics is irreducible and has that unique stationary law; all couplings and fields are finite. The stationary joint law remains ordered. Spin flip exchanges \(\nu^+\) and \(\nu^-\), hence at any retained \(i\)
\[
 {\mathbb P}(\eta_i^+\ne\eta_i^-)
 =\tfrac12\bigl(\nu^+(\sigma_i)-\nu^-(\sigma_i)\bigr)
 =\nu^+(\sigma_i)=:m_{H,L}^+(i).
 \tag{UC4}
\]
If the extremes agree, the two middle spins agree as well. A union bound and the coupling inequality for total variation therefore give
\[
 \|\nu^\tau|_B-\nu^0|_B\|_{\rm TV}
 \le \sum_{i\in B\cap V(H)}m_{H,L}^+(i).
 \tag{UC5}
\]
Here and below total variation means \(\sup_A|\mu(A)-\nu(A)|\), with no additional factor two. Deleted coordinates are zero in both laws.

Embed the finite graph on all of \(\Lambda_L\) by making deleted vertices independent spins, with all incident interactions and their fields set to zero. Finite GKS monotonicity for nonnegative interactions and fields, followed by increasing these to those of the full plus-boundary critical box, yields
\[
 0\le m_{H,L}^+(i)\le m_L(i)\quad(i\in V(H)\cap\Lambda_L).
 \tag{UC6}
\]
The left inequality also follows from the ordered coupling and spin flip. GKS is used only with nonnegative plus fields, never with \(h^\tau\), which can be signed. UC2–5 handle the signed conditional boundary separately. Thus UC5 is at most \(\epsilon_L(B)\), uniformly in \(H\) and in the arbitrary exterior configuration.

## 3. Infinite graphs, uniqueness and uniform approximation

A zero-field Gibbs state on any \(H\) exists by finite-volume compactness; nearest-neighbor specifications are continuous on each finite cylinder. Let \(\mu\) be any such state. Its conditional law inside \(\Lambda_L\) is \(\nu^\tau\). Integrating UC5 over its exterior configuration gives
\[
 \|\mu|_B-\mu^f_{H\cap\Lambda_L}|_B\|_{\rm TV}
 \le\epsilon_L(B).
 \tag{UC7}
\]
The finite law on the right has free exterior boundary and the induced internal graph, and is zero-extended on deleted vertices.

Two Gibbs states on \(H\) therefore have \(B\)-marginal distance at most \(2\epsilon_L(B)\). Letting \(L\to\infty\) proves uniqueness on every finite cylinder and hence uniqueness of the Gibbs state, denoted \(\mu_H\). All free finite-volume subsequential limits coincide with \(\mu_H\), so the free box sequence itself converges. UC7 holds for this limit uniformly over every subgraph \(H\). This also supplies a direct local proof of the uniqueness consequence otherwise available from ADS Appendix B. No choice of a countable family of deletion states was made.

For \(F\) bounded and depending only on the zero-extended spins in fixed finite \(B\),
\[
 |\mu_H(F)-\mu^f_{H\cap\Lambda_L}(F)|
 \le 2\|F\|_\infty\epsilon_L(B).
 \tag{UC8}
\]
In particular, putting \(G_H(i,j)=\mu_H(\sigma_i\sigma_j)\), with zero extension when an endpoint is deleted,
\[
 |G_H(i,j)-G^f_{H\cap\Lambda_L}(i,j)|
 \le 2\{m_L(i)+m_L(j)\}.
 \tag{UC9}
\]
This bound is deliberately loose at \(i=j\). The diagonal equals one at a retained vertex and zero at a deleted vertex in both laws, so its approximation error is actually zero.

## 4. Local-mask continuity and random domains

Give the space of vertex and edge masks its product topology, restricted to valid subgraphs. It is a compact metrizable space. At fixed \(L\), the finite free expectation \(\mu^f_{H\cap\Lambda_L}(F)\) depends only on finitely many mask bits, so it is continuous. UC8 is a uniform approximation by these continuous functions. Consequently
\[
 H\longmapsto\mu_H(F)
 \quad\hbox{is bounded and continuous for every fixed spin cylinder }F.
 \tag{UC10}
\]
Equivalently, \(H\mapsto\mu_H\) is weakly continuous as a probability kernel on the common compact spin space. In particular it is Borel measurable on the entire uncountable mask space. This is stronger than defining versions separately on almost every sampled graph.

For instance, if \(H,H'\) agree inside \(\Lambda_L\), UC9 and the triangle inequality give
\[
 |G_H(i,j)-G_{H'}(i,j)|
 \le4\{m_L(i)+m_L(j)\}.
 \tag{UC11}
\]
There is no claim that the right side vanishes when \(i,j\) or the observation set grow with \(L\).

If random graphs \(H_n\) converge in law in this local-mask topology to \(H_\infty\), every bounded continuous functional of finitely many entries \(G_{H_n}(i,j)\) passes to its limit. In particular, with \(G(i-j)\) fixed, the bounded function \([G(i-j)-G_H(i,j)]^2\) is continuous. If, conditionally on \(H_n\), a **fresh** spin field has law \(\mu_{H_n}\), the joint graph/fresh-spin laws also converge on finite cylinders: the expectation of a graph cylinder \(a(H)\) times a spin cylinder \(F\) is \(E[a(H_n)\mu_{H_n}(F)]\), a continuous bounded integrand. This is a new disintegration, not the conditional law of a pre-existing current-selected spin replica.

## 5. From AR to the actual IIC deletion square

The laws and normalizers here are exactly GM's. Put \(w_s(x)=e^{-|x|^2/(2s^2)}\),
\(V_s=\sum_{a,b}w_s(a)w_s(b)G(a-b)\) and
\(\pi_s(a,b)=w_s(a)w_s(b)G(a-b)/V_s\).
At each real \(s>0\), choose the ordered physical marks under this full prior and then two independent currents with sources \((ab,\varnothing)\). Retain \(a=b\) as physical marks even though the parity source is empty. Translate the complete root component \(C_a\) by \(-a\) and call its vertex mask \(C_s\). Its law is the original \(\mathcal Q_s\), not proper four-source \(Q\).

Let \(C_\infty\) be the complete root component under \(\mathsf I=P^{0\infty,\varnothing}\), Panis's sourced IIC current together with its independent vacuum current. AR/GM4 supplies local current convergence and, for \(L\ge2|y|_\infty+2\),
\[
 0\le {\mathcal Q}_s(y\in C_s)
 -{\mathcal Q}_s(0\leftrightarrow_{\Lambda_L}y)
 \le C/L ,
 \tag{UC12}
\]
uniformly in \(s\). For a fixed finite set of vertices \(B\), replace each membership bit by its internal-connection bit in \(\Lambda_L\). The probability that any bit differs is at most \(|B|C/L\), by UC12. At this fixed \(L\), the vector of internal bits is a finite-edge event and converges under the local IIC theorem as \(s\to\infty\). Under the IIC, internal bits increase to complete membership bits as \(L\to\infty\), because each connection has a finite path witness. Therefore every finite vector of complete membership bits converges, including patterns containing both membership and nonmembership. On the compact product mask space this proves
\[
 C_s\ \Longrightarrow\ C_\infty,\qquad
 H_s=\mathbb Z^3\setminus C_s\ \Longrightarrow\
 H_\infty=\mathbb Z^3\setminus C_\infty .
 \tag{UC13}
\]
The complete masks converge weakly locally. Their full distributions do not converge in total variation: at fixed \(s\) the complete component is finite, whereas the IIC component is infinite. That distinction is retained.

Set \(B_C(y,z)=G(y-z)-G_{\mathbb Z^3\setminus C}(y,z)\), exactly as in GM. Domain monotonicity of free two-point functions gives \(0\le B_C(y,z)\le G(y-z)\le1\). To see it for an infinite hole, use GKS in each finite free box and pass both spin laws to their unique free limits from §3. UC10 and UC13 now pay the formerly missing step:
\[
 D_s(y,z)=E_{\mathcal Q_s}B_{C_s}(y,z)^2
 \longrightarrow E_{\mathsf I}B_{C_\infty}(y,z)^2 .
 \tag{UC14}
\]
By GM7–11, with the existing \(K_s(y)/V_s\to1\), the result is the exact **actual-complement** identity
\[
 {\mathsf I}(y,z\in C_\infty)
 +E_{\mathsf I}\!\left[G(y-z)-G_{\mathbb Z^3\setminus C_\infty}(y,z)\right]^2
 =G(y-z)\{G(y)+G(z)\}.
 \tag{UC15}
\]
Every pair \(y,z\), including \(y=z\) and a mark at the root, is included. The diagonal has two copies of \(G(y)\) on the left and right. At \(y=0\), the two left terms are \(G(z)\) and \(G(z)^2\), respectively. These conventions are the same as GM's, not a restriction to distinct sites.

The square in UC15 is entrywise. The matrix \(G-G_H\) has nonnegative entries but is **not asserted positive semidefinite**: at a retained vertex its diagonal is zero even though removal elsewhere can reduce off-diagonal correlations. No Loewner comparison or covariance interpretation of this difference matrix is used.

## 6. Deterministic mass balance and a two-hit refinement

For deterministic \(f\ge0\) in \(\ell^1(\mathbb Z^3)\), let
\(M_f=\sum_y f_y\mathbf1_{\{y\in C_\infty\}}\) and
\(\lambda_f=\sum_y f_yG(y)\).
Tonelli applied to UC15 gives the finite exact balance
\[
 E M_f^2+
 E\sum_{y,z}f_yf_z B_{C_\infty}(y,z)^2
 =2\sum_y f_yG(y)(G*f)(y).
 \tag{UC16}
\]
All sums are bounded by a constant times \(\|f\|_1^2\); no random observer or uniform integrability assumption is needed. For \(f=w_R\), write \(\lambda_R=\lambda_f\) and \(b_R=\sum_yw_R(y)G(y)^2\). GM5 gives \((G*w_R)(y)\le\lambda_R\), for every real \(R>0\), while AR gives \(EM_{w_R}=\lambda_R\). Since the root is always deleted, \(B_{C_\infty}(0,z)=G(z)\). The row and column through zero in the nonnegative square sum consequently give
\[
 2b_R-1
 \le E\sum_{y,z}w_R(y)w_R(z)B_{C_\infty}(y,z)^2
 \le\lambda_R^2,\qquad
 \lambda_R^2\le EM_{w_R}^2\le2\lambda_R^2-2b_R+1 .
 \tag{UC17}
\]
The upper bound on the square follows from UC16, GM5 and Jensen; the upper bound on \(EM^2\) follows from its lower bound \(2b_R-1\). Here \(w_R(0)=G(0)=1\), so the double-counted \((0,0)\) term is exactly one. These inequalities do not supply a lower bound for the original Binder deficit.

There is also a small, exact two-hit improvement, whose algebra could already be applied to the prelimit GM identity. Put \(g=G(y-z)\), \(a=G(y)\), \(b=G(z)\), and \(p=\mathsf I(y,z\in C_\infty)\). On \(\{y\in C_\infty\}\cup\{z\in C_\infty\}\), zero extension makes \(B_{C_\infty}(y,z)=g\). Hence UC15 implies
\(p+g^2(a+b-p)\le g(a+b)\).
For \(y\ne z\), finite energy gives \(g<1\), and cancellation of \(1-g\) yields
\[
 p\le \min\left\{a,b,\frac{g}{1+g}(a+b)\right\}.
 \tag{UC18}
\]
Finite energy here only uses the finite bound \(|\beta_c\sum_{v\sim y}\sigma_v|\le6\beta_c\), so the conditional chance that \(\sigma_y\ne\sigma_z\) is strictly positive. For \(y=z\), the same displayed bound holds with \(g=1\), since \(p=a=b\). At the root it is saturated. UC18 is a consequence of the old two-hit mechanism plus zero extension, not a new switching lemma or a literature-priority claim.

## 7. Limits, source accounting and unpaid claims

All \(H\)-spin statements concern the actual critical coupling and zero-field free graph law. The finite boundary coupling comes first; \(L\to\infty\) is taken for each fixed spin cylinder, uniformly in the entire deletion mask. Separately, source width \(s\to\infty\) is taken at fixed local current window and then the return window tends to infinity to obtain UC13. Only after these statements does UC10 pass the fixed-site square. Finally the deterministic observer sum is taken at fixed real \(R\); the resulting estimates hold for all such \(R\). None of these steps identifies \(s,L,R\) or chooses a new subsequence of the stipulated SQ family.

ADS pays the full-lattice critical plus-magnetization input and supplies the classical uniqueness background. AR pays the nonlocal membership passage; GM supplies its exact prelimit square identity and Gaussian convolution bound. UC's new contribution in this chain is the uniform local spin-kernel approximation for all deletions and the resulting identification of the random infinite-complement square. FE and ID remain fixed-source/finite-hole constructions; they have not been retroactively expanded. The external-source reading was bounded and does not establish exhaustive novelty.

The fresh-spin joint convergence in §4 does not identify a spin law conditional on a sampled current record, pay any MC/FT field-topology hypotheses, or construct a coupled continuum field. No uniform modulus for moving or macroscopic observables, no inverse-covariance M-matrix property, no finite-source/IIC meeting transfer, no control of MI's \(\Omega,E,\Gamma\), and no positive native capture or Binder amplitude is obtained. The fixed pure-power normalization, all-real-mesh uniqueness, all Schwartz moments, separated smoothness and full Möbius covariance required by the original non-Gaussian conformal-limit problem remain open.

The proof is analytic. No mathematical program, checker, simulation or received helper was executed. Exact old source bytes, bounded primary provenance, pre-review contribution roles and actual metadata operations are recorded alongside this candidate.
