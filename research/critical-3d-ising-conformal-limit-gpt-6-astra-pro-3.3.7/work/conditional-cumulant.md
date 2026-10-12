# Plane-coupling response of the actual conditional covariance

Ising **3.3.7**, batch **014**, 2026-10-12 UTC. Author: `conditional_cumulant014`. **Author manuscript v2; final-byte independent review pending. The complete original problem remains OPEN.**

## 1. The result and its exact scope

Keep the prescribed zero-field, unit-nearest-neighbor, critical infinite-volume free state
\(\mu=\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\). Write
\[
 P=\{0\}\times\mathbb Z^2,\quad H=\{x_1>0\},\quad
 \theta(x_1,z)=(-x_1,z),\quad
 \mathcal B=\sigma(\sigma_z:z\in P),\quad \pi=\mu|_{\mathcal B}.
 \tag{CC1}
\]
For finite nonnegative coefficients \(w_x,\widetilde w_x\), supported in \(H\), let
\[
 U=\sum_{x\in H}w_x\sigma_x,\qquad
 V=\sum_{x\in H}\widetilde w_x\sigma_x,\qquad
 v_{UV}=\operatorname{Cov}_\mu(U,V\mid\mathcal B).
 \tag{CC2}
\]
The notation \(V\) here is a random source, not PK's deterministic covariance matrix. In the scaling application take \(U=\Phi_a(f)\), \(V=\Phi_a(g)\), where the fixed nonnegative \(f,g\in C_c^\infty(H_{\mathbb R})\) have support a positive distance from the plane, and retain the original fixed \(c>0\), \(\Delta\in(1/2,1)\), with
\[
 \Phi_a(h)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}h(ax)\sigma_x.
\]

**Theorem CC-A, annealed plane response.** For every finite even set \(A\subset P\), with \(\sigma_A=\prod_{z\in A}\sigma_z\),
\[
 \boxed{\quad \operatorname{Cov}_\pi(v_{UV},\sigma_A)\le0.\quad}
 \tag{CC3}
\]
For odd \(A\) the covariance is zero by spin-flip symmetry. In particular, for any two plane vertices \(i,j\),
\[
 \boxed{\quad
 \kappa_\mu(U,V,\sigma_i,\sigma_j)
 \le \kappa_\mu(U,\theta V,\sigma_i,\sigma_j).
 \quad}
 \tag{CC4}
\]
The difference of the left and right sides is exactly the covariance in CC3. The assertion is entrywise for nonnegative source coefficients; no Loewner inequality for arbitrary signed sources is asserted.

Thus strengthening ferromagnetic bonds *within the separating plane* decreases the actual annealed conditional covariance. This is an exact statement about the original conditional kernels and physical two-half-space geometry. No H2 or Gaussian limit is needed for the sign. Sections 6–7 turn it into nonnegative finite reveal witnesses and a normalized lower-bound target for fluctuations of \(v_{UV}\).

**What has been paid and what has not.** The proof pays the reflection comparison between two distinct nonpositive four-point cumulants; the ordinary Lebowitz sign alone does not compare them. It does not pay a positive scaling lower bound for their difference. Under the additional unpaid H2 and G of [PK](positive-kernel.md), \(v_{UV}\) must tend to a deterministic constant in every fixed finite \(L^p\); all fixed higher conditional cumulants must vanish. This manuscript does not contradict those necessary conclusions.

**Attribution.** The underlying duplicate-variable, induced-domain partition and FKG mechanism is classical Percus–Lebowitz, especially Lebowitz's (2.5a), (2.8)–(2.17) in [L]. It is not claimed as a new correlation-inequality method. The contribution here is its explicit adaptation to the *glued physical plane*, the finite-volume-to-original-state passage, the response interpretation, and the finite reveal/variance/perturbation interfaces. Root supplied the exact pair-cumulant response identity and suggested testing its sign while the author was independently investigating boundary-bond interpolation. That contribution is retained in CC4 and Section 5; root is a mathematical contributor to this package. The author subsequently formed the folded proof and the other deductions. Neither contributor should independently certify this package.

## 2. Fold the physical graph, with the correct plane weights

First work on a finite reflection-symmetric induced nearest-neighbor domain
\(\Lambda=H_\Lambda\sqcup P_\Lambda\sqcup\theta H_\Lambda\), with free boundary. More generally, the following proof permits finite reflection-symmetric nonnegative edge strengths \(K_{xy}\), provided no edge joins the two open halves. In the original model \(K_{xy}=\beta_c\). All couplings in this section are coefficients in the Boltzmann exponent; they already contain inverse temperature.

For \(x\in H_\Lambda\), set
\[
 q_x=\frac{\sigma_x-\sigma_{\theta x}}2,\qquad
 t_x=\frac{\sigma_x+\sigma_{\theta x}}2,
 \qquad D=\{x\in H_\Lambda:q_x\ne0\}.
 \tag{CC5}
\]
At each upper vertex exactly one of \(q_x,t_x\) is \(\pm1\) and the other is zero. Plane spins \(\tau_i=\sigma_i\) occur only in the agreement sector; there is no plane disagreement variable. For each fixed \(D\), this is a bijection between original configurations and a sign configuration on \(D\) together with one on \((H_\Lambda\setminus D)\cup P_\Lambda\).

The original exponent becomes exactly
\[
 \begin{split}
 &\sum_{\{x,y\}\subset H_\Lambda}2K_{xy}(q_xq_y+t_xt_y)
 +\sum_{\substack{x\in H_\Lambda, i\in P_\Lambda\\x\sim i}}
       2K_{xi}t_x\tau_i
 +\sum_{\{i,j\}\subset P_\Lambda}K_{ij}\tau_i\tau_j.
 \end{split}
 \tag{CC6}
\]
The sums contain only edges of the original domain. The last sum is **not doubled**. The first two sums combine two reflected physical edges; a plane edge is present only once in the original graph.

Define two fixed ambient zero-field ferromagnets:

* the disagreement graph on \(H_\Lambda\), with strength \(2K_{xy}\) on upper edges;
* the agreement graph on \(H_\Lambda\cup P_\Lambda\), with strength \(2K\) on upper and upper-to-plane edges and strength \(K\) on plane edges.

For a vertex set \(S\), \(Z_q(S)\) or \(Z_t(S)\) denotes the free partition function of the induced subgraph of the corresponding fixed ambient graph. Absent vertices carry no spin and contribute no edges; \(Z(\varnothing)=1\).

Conditional on \(D\), the two sign sectors are independent zero-field Ising measures on their respective induced graphs. Their exact mixing law is
\[
 \rho_\Lambda(D)
 =\frac{Z_q(D)Z_t((H_\Lambda\setminus D)\cup P_\Lambda)}{Z_\Lambda},
 \qquad
 Z_\Lambda=\sum_{D\subset H_\Lambda}
 Z_q(D)Z_t((H_\Lambda\setminus D)\cup P_\Lambda).
 \tag{CC7}
\]
No extra factor of two or replica denominator is present. This calculation starts from one physical Ising configuration on \(\Lambda\). In particular, it does not replace the original plane law by the squared plane marginal that would result from taking two unconditional samples and conditioning them to agree on their planes.

## 3. Domain partition functions and the actual set law

We use finite zero-field GKS: expectations of spin monomials are nonnegative, and covariances of two spin monomials are nonnegative. We also use finite-lattice FKG in its lattice-condition form. These classical inputs are stated in [L, Section 1]; the required partition lemma and its duplicate-variable use are [L, (2.13)–(2.17)]. For clarity, the domain proof needed here is given completely.

**Lemma CC-B, domain log-supermodularity.** On any fixed finite zero-field ferromagnetic graph, with its fixed nonnegative edge strengths,
\[
 Z(A)Z(B)\le Z(A\cup B)Z(A\cap B).
 \tag{CC8}
\]

**Proof.** Put \(I=A\cap B\), \(X=A\setminus B\), \(Y=B\setminus A\). First delete edges joining \(X\) to \(Y\) from the graph on \(I\cup X\cup Y\). Adding those edges back increases its partition function, because the derivative of its logarithm in a nonnegative edge strength is a nonnegative two-spin expectation by GKS. The other three partition functions in CC8 do not contain such edges.

In the graph with the \(X\)-to-\(Y\) edges deleted, sum over the spins in \(X\), leaving an effective positive function \(F_X(\sigma_I)\); similarly define \(F_Y\). Each of these functions has a spin-monomial expansion with nonnegative coefficients. Indeed, expand every edge factor as
\(\cosh K\,(1+\sigma_u\sigma_v\tanh K)\), and sum over all \(X\)-spins. Terms with an odd exponent at an \(X\)-vertex vanish; all other coefficients stay nonnegative. The same applies to \(Y\), including the case where one set is empty.

Consequently GKS, applied term by term in the zero-field Ising measure on \(I\), gives
\[
 E_I(F_XF_Y)\ge E_I F_X\,E_I F_Y.
\]
But the left side is \(Z_{I\cup X\cup Y}^{\text{no }XY}/Z(I)\), while the two factors on the right are \(Z(A)/Z(I)\) and \(Z(B)/Z(I)\). Multiply by \(Z(I)^2\) and restore the deleted edges. This proves CC8. The factors \(2^{|S|}\) for isolated or newly introduced spins are retained throughout; they are not discarded in comparing domains. \(\square\)

Apply CC8 separately in the two ambient graphs of Section 2. Complements reverse unions and intersections, while the fixed plane is included in both agreement domains. Therefore
\[
 \rho_\Lambda(D)\rho_\Lambda(E)
 \le \rho_\Lambda(D\cup E)\rho_\Lambda(D\cap E).
 \tag{CC9}
\]
Thus the actual disagreement-set law is FKG on the Boolean lattice of subsets of \(H_\Lambda\). The two ambient coupling systems need not be identical; each factor satisfies its own CC8. This is why the once-counted shared-plane edges cause no problem.

We will also use domain monotonicity of even spin correlations. If \(A\subset B\), an Ising law on \(A\) can be enlarged by independent spins in \(B\setminus A\) and then the new nonnegative edges can be turned on. GKS covariance makes each existing spin-monomial expectation nondecreasing along this interpolation. A monomial involving an absent vertex is assigned value zero for the comparisons below. Its expectation after introducing the required vertices is nonnegative; therefore this extension is also monotone. Odd correlations vanish in zero field.

## 4. Opposite domain monotonicities prove the sign

Write
\[
 Q_U=\sum_{x\in H_\Lambda}w_xq_x=\frac{U-\theta U}{2},\qquad
 Q_V=\sum_{x\in H_\Lambda}\widetilde w_xq_x.
\]
Given the complete disagreement set, define
\[
 F_{UV}(D)=E_\Lambda[Q_UQ_V\mid D]
 =\sum_{x,y\in D}w_x\widetilde w_y
       \langle\sigma_x\sigma_y\rangle_{q,D},
 \tag{CC10}
\]
and, for a finite even \(A\subset P_\Lambda\),
\[
 H_A(D)=E_\Lambda[\sigma_A\mid D]
       =\langle\sigma_A\rangle_{t,(H_\Lambda\setminus D)\cup P_\Lambda}.
 \tag{CC11}
\]
All coefficients in CC10 are nonnegative. Its diagonal terms are \(w_x\widetilde w_x\mathbf1_{x\in D}\); its off-diagonal terms increase under domain enlargement by the preceding GKS argument. Thus \(F_{UV}\ge0\) is increasing in \(D\). Conversely \(H_A\ge0\) is decreasing, because increasing \(D\) removes vertices from the agreement graph.

Conditional sector independence gives
\[
 \operatorname{Cov}_{\mu_\Lambda}(Q_UQ_V,\sigma_A)
 =\operatorname{Cov}_{\rho_\Lambda}(F_{UV},H_A)\le0.
 \tag{CC12}
\]
The last inequality is FKG applied to \(F_{UV}\) and \(-H_A\). It never applies GHS or GKS to a fixed mixed-sign plane boundary field. All conditional fields in the actual half-space kernel may remain signed; they have been averaged with their exact original weights before this domain argument is used.

The same reasoning works for every even power \(Q_U^{2k}\), \(k\ge1\), when \(w_x\ge0\). Expand the power with nonnegative coefficients. Repeated labels yield indicators that all used vertices belong to \(D\), multiplied by a spin correlation of the labels with odd multiplicity. The parity is even, so the same monotonicity applies. Hence
\[
 \operatorname{Cov}_{\mu_\Lambda}((U-\theta U)^{2k},\sigma_A)\le0.
 \tag{CC13}
\]
This is a moment inequality; it is not a sign theorem for the corresponding cumulants.

## 5. Pass to the specified infinite free state and identify the response

Choose symmetric free boxes \(\Lambda_N\uparrow\mathbb Z^3\). For fixed finite source supports, fixed \(A\), and fixed source coefficients, both random variables in CC12 are bounded cylinder functions. The prescribed free-state limit therefore passes their moments and their covariance to \(\mu\). No infinite-volume representation at the doubled coupling is required.

The original conditional-product theorem, used and reviewed in [PK, Section 2, PK10], gives reflection-conditionally-iid open halves under \(\mu\), conditional on the entire microscopic plane. Therefore, on the original probability space,
\[
 E_\mu[Q_UQ_V\mid\mathcal B]=\frac12v_{UV},\qquad
 E_\mu[(U-\theta U)(V-\theta V)\mid\mathcal B]=2v_{UV}.
 \tag{CC14}
\]
This identifies CC12 with one half of CC3 and proves Theorem CC-A. For each fixed \(a>0\), the scaled smooth sources still have finite lattice support, so the volume limit is taken first, at that fixed \(a\). There is no interchange of the volume limit with \(a\downarrow0\).

To obtain the root-supplied four-point identity, take \(W=\sigma_i\sigma_j\). Conditional independence yields
\[
 \operatorname{Cov}_\pi(v_{UV},W)
 =\operatorname{Cov}_\mu(UV,W)-\operatorname{Cov}_\mu(U\theta V,W).
 \tag{CC15}
\]
All one-point means vanish. Moreover
\(E_\mu[(\theta V)\sigma_i]=E_\mu[V\sigma_i]\) for \(i\in P\), and likewise at \(j\). The two crossed pair-products in the fourth-cumulant expansion are therefore identical on the two sides of CC15 and cancel. This proves
\[
 \operatorname{Cov}_\pi(v_{UV},\sigma_i\sigma_j)
 =\kappa_\mu(U,V,\sigma_i,\sigma_j)
  -\kappa_\mu(U,\theta V,\sigma_i,\sigma_j),
 \tag{CC16}
\]
including repeated labels. In particular \(i=j\) gives zero on both sides.

For a finite collection of actual plane edges \(\mathcal E\), take
\[
 W=\sum_{e=\{i,j\}\in\mathcal E}\alpha_e\sigma_i\sigma_j,
 \qquad \alpha_e\ge0,\qquad
 \frac{d\mu_s}{d\mu}=\frac{e^{sW}}{E_\mu e^{sW}}.
 \tag{CC17}
\]
This changes only the indicated plane-bond strengths from \(\beta_c\) to \(\beta_c+s\alpha_e\). At every \(s\) for which they stay nonnegative it is a physical zero-field ferromagnet with a finite plane perturbation. The law is the weak limit of the correspondingly tilted original free boxes: at each fixed finite \(\mathcal E\) and \(s\), its density is a bounded cylinder function.

Because the tilt is \(\mathcal B\)-measurable, the actual conditional half-space kernels, and thus the function \(v_{UV}(\tau)\), are unchanged. Reflection and zero-field symmetry are unchanged. Consequently
\[
 \begin{split}
 K_{UV}(s)
 &:=E_{\pi_s}v_{UV}
 =E_{\mu_s}[UV-U\theta V],\\
 K_{UV}'(s)
 &=\operatorname{Cov}_{\pi_s}(v_{UV},W)\le0.
 \end{split}
 \tag{CC18}
\]
The derivative is justified directly by the bounded finite-source and finite-tilt variables. This proves genuine plane-coupling monotonicity of the annealed conditional response, rather than a covariance comparison between two unrelated boundary kernels.

For a single plane pair \(e=\{i,j\}\), not necessarily adjacent, put
\(g_e=E_\pi\sigma_i\sigma_j\) and
\(B_e=-\operatorname{Cov}_\pi(v_{UV},\sigma_i\sigma_j)\ge0\).
The binary tilt is explicit:
\[
 K_{UV}(s)-K_{UV}(0)
 =-\frac{\tanh s}{1+g_e\tanh s}\,B_e,
 \qquad
 K_{UV}'(s)=-\frac{B_e}{(\cosh s+g_e\sinh s)^2}.
 \tag{CC19}
\]
For adjacent \(i,j\), deleting the original plane edge means \(s=-\beta_c\) and changes \(K_{UV}\) by the nonnegative quantity in CC19. For nonadjacent pairs, CC19 remains an exact plane-observable tilt identity; a positive \(s\) adds a ferromagnetic pair interaction.

## 6. A positive finite reveal lower bound

The sign proof has a quantitative decomposition which keeps every contribution nonnegative. It is useful because a difference of two nonpositive four-point functions otherwise gives no such bookkeeping.

First use the finite set law \(\rho_\Lambda\), and order the upper vertices \(x_1,\ldots,x_n\). Write \(X_k=\mathbf1_{x_k\in D}\), \(\mathcal F_k=\sigma(X_1,\ldots,X_k)\), and, on a fixed past \(\eta\),
\[
 \begin{split}
 p_k(\eta)&=P(X_k=1\mid\mathcal F_{k-1}=\eta),\\
 a_{k,b}(\eta)&=E[F_{UV}(D)\mid\mathcal F_{k-1}=\eta,X_k=b],\\
 b_{k,b}(\eta)&=E[H_W(D)\mid\mathcal F_{k-1}=\eta,X_k=b],
 \end{split}
 \tag{CC20}
\]
where \(W\) can be any finite nonnegative linear combination of even plane monomials and \(H_W(D)=E[W\mid D]\). Then
\[
 \delta a_k=a_{k,1}-a_{k,0}\ge0,\qquad
 \delta b_k=b_{k,0}-b_{k,1}\ge0.
 \tag{CC21}
\]

Here is the required conditional monotonicity argument. Fixing any subset of coordinates preserves the positive lattice condition CC9. For the remaining coordinates, the ratio of the unnormalized weights with \(X_k=1\) to those with \(X_k=0\) is increasing, by CC9. Under the \(X_k=0\) conditional law, FKG says that tilting by this increasing ratio increases expectations of increasing functions. Combine this with the pointwise increase of \(F_{UV}(D)\) when \(X_k\) changes from zero to one. This proves the first assertion in CC21; apply the same argument to \(-H_W\) for the second. Positivity of every finite-domain weight makes all these conditional ratios well-defined.

Orthogonality of Doob martingale increments now gives the exact finite identity
\[
 \begin{split}
 -\operatorname{Cov}_{\rho_\Lambda}(F_{UV},H_W)
 &=\sum_{k=1}^n
 E\big[p_k(1-p_k)\,\delta a_k\,\delta b_k\big].
 \end{split}
 \tag{CC22}
\]
Indeed, each increment equals \((X_k-p_k)\delta a_k\) for the first martingale and \(-(X_k-p_k)\delta b_k\) for the second. Increments at different times have zero expectation of their product. This proves CC22 without an independence assumption on the disagreement indicators.

An infinite-graph identity for the fully conditioned doubled-coupling sign law is unnecessary. Choose any finite ordered list \(x_1,\ldots,x_m\) in the original open half-space. Define CC20 instead by the actual original conditional expectations
\[
 a_{k,b}=E_\mu[Q_UQ_V\mid X_1,\ldots,X_{k-1},X_k=b],
 \quad
 b_{k,b}=E_\mu[W\mid X_1,\ldots,X_{k-1},X_k=b].
 \tag{CC23}
\]
Every finite label pattern has positive probability by the original finite-energy property. Hence these conditional expectations and conditional probabilities are ratios of convergent cylinder moments from the free boxes. The signs CC21 pass to the limit for every such pattern. Keep only the first \(m\) nonnegative terms of CC22, then take the free-box limit. Using CC14 gives the original-state inequality
\[
 \boxed{\quad
 B_W:=-\operatorname{Cov}_\pi(v_{UV},W)
 \ge 2\sum_{k=1}^m
 E_\mu\big[p_k(1-p_k)\delta a_k\delta b_k\big]
 \ge0.
 \quad}
 \tag{CC24}
\]
For each \(a\), the list and the plane support may be any finite sets and may grow as \(a\downarrow0\); the volume limit is still taken first at that fixed \(a\). CC24 does not claim that its increasing finite sums exhaust \(B_W\) in infinite volume. Such equality could require additional control of the full disagreement observation. The finite-list lower bound is already rigorous and sufficient for the next reduction.

## 7. A normalized original-model target for conditional fluctuations

For any nonconstant square-integrable plane observable \(W\), Cauchy–Schwarz gives
\[
 \operatorname{Var}_\pi(v_{UV})
 \ge\frac{\operatorname{Cov}_\pi(v_{UV},W)^2}{\operatorname{Var}_\pi W}.
 \tag{CC25}
\]
For the nonnegative even plane polynomials of Section 6, its numerator is \(B_W^2\), and CC24 provides a sum of nonnegative contributions to \(B_W\). Thus a sufficient scale lower bound, with \(U_a=\Phi_a(f)\) and \(V_a=\Phi_a(g)\), is
\[
 \liminf_{a\downarrow0}
 \frac{2\sum_{k=1}^{m_a}
 E_\mu[p_{a,k}(1-p_{a,k})\delta a_{a,k}\delta b_{a,k}]}
 {\sqrt{\operatorname{Var}_\pi W_a}}>0.
 \tag{CC26}
\]
It would imply a strictly positive lower limit of \(\operatorname{Var}_\pi(v_{U_aV_a})\). Nothing in the sign proof establishes CC26.

For a finite nonnegative plane-pair polynomial
\(W=\sum_{e=\{i,j\}}\alpha_e\sigma_i\sigma_j\), the variance denominator admits a two-point upper bound. Write \(G_{ij}=E_\mu\sigma_i\sigma_j\). GKS and the zero-field Lebowitz four-point inequality give
\[
 0\le\operatorname{Cov}_\pi(\sigma_i\sigma_j,\sigma_k\sigma_l)
 \le G_{ik}G_{jl}+G_{il}G_{jk}.
 \tag{CC27}
\]
Therefore, with
\[
 \mathcal D(\alpha)=\sum_{\{i,j\},\{k,l\}}\alpha_{ij}\alpha_{kl}
       (G_{ik}G_{jl}+G_{il}G_{jk}),
 \tag{CC28}
\]
one has, whenever \(\mathcal D(\alpha)>0\),
\[
 \operatorname{Var}_\pi(v_{UV})
 \ge\frac{\big(\sum_e\alpha_eB_e\big)^2}{\mathcal D(\alpha)}.
 \tag{CC29}
\]
If \(\operatorname{Var}W=0\), its covariance with \(v_{UV}\) is zero and it supplies no witness. Repeated vertices in CC27 cause no problem; repeated labels are reduced using \(\sigma_i^2=1\), or directly in the usual fourth-cumulant identity. There is no claim that the individual plane-pair observables are independent.

For example, if \(T=\sum_i t_i\sigma_i\), \(t_i\ge0\), then \(W=T^2\) is such a polynomial up to a constant and
\[
 \operatorname{Var}_\pi(T^2)\le2(E_\pi T^2)^2,
 \qquad
 \operatorname{Var}_\pi(v_{UV})
 \ge\frac{\operatorname{Cov}_\pi(v_{UV},T^2)^2}
 {2(E_\pi T^2)^2}
 \tag{CC30}
\]
when \(T\) is nonzero. This only controls the denominator. It supplies no positive lower bound for the mixed response in its numerator.

For clarity about the logical application, H2 means the unpaid covariance convergence for every pair of real compactly supported smooth bulk tests, along all real \(a\downarrow0\), with the same fixed \(c,\Delta\), to
\[
 Q(f,g)=\iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy.
\]
G is the extra centered Gaussian joint-law limit, with covariance \(Q\), for every fixed finite family of real Schwartz bulk tests, again along all real meshes. [PK, PK33 and Section 6], with its complete review, then gives
\[
 v_{U_aV_a}\longrightarrow Q(f,g)-Q(f,\theta g)
 \quad\hbox{in every fixed finite }L^p(\pi).
 \tag{CC31}
\]
In particular the variance on the left of CC29 must tend to zero. For *any* choice of finite \(W_a\) with positive variance, even if its support grows, CC25 implies
\[
 \frac{B_{W_a}}{\sqrt{\operatorname{Var}_\pi W_a}}
 \le\sqrt{\operatorname{Var}_\pi(v_{U_aV_a})}\longrightarrow0.
 \tag{CC32}
\]
This is why CC26 would exclude G under H2. It would not, by itself, construct the full scaling field or establish the remaining original assertions.

## 8. An exact cancellation obstruction for the antisymmetric fourth cumulant

Let \(U\) be any bounded upper source, and put \(D_U=U-\theta U\), \(v=\operatorname{Var}(U\mid\mathcal B)\), \(k_4=\kappa_4(U\mid\mathcal B)\). Conditional iid gives conditional mean zero for \(D_U\), conditional variance \(2v\), and conditional fourth cumulant \(2k_4\). Expanding the fourth moment yields
\[
 \boxed{\quad
 \kappa_4(D_U)=2E_\pi k_4+12\operatorname{Var}_\pi(v).
 \quad}
 \tag{CC33}
\]
Consequently a zero or small antisymmetric fourth cumulant cannot isolate either term without further information. CC13 does not give that information: it concerns raw even moments under a plane tilt, not the sign of a fixed conditional cumulant.

This cancellation can occur exactly in a free unit-NN Ising domain. Take the six vertices
\[
 \Lambda=\{(t,z,0):t\in\{-1,0,1\},\ z\in\{0,1\}\},
 \tag{CC34}
\]
all induced nearest-neighbor edges, zero external field, and a common finite \(\beta>0\). The plane contains \(p=(0,0,0)\), \(q=(0,1,0)\); take \(U=\sigma_{(1,0,0)}\). Put \(r=e^{2\beta}>1\). The two possible magnitudes of the conditional mean of \(U\) are
\[
 m_+=\frac{r^2-1}{r^2+3}\quad\hbox{when }\sigma_p=\sigma_q,
 \qquad
 m_-=\frac{r^2-1}{3r^2+1}\quad\hbox{when }\sigma_p=-\sigma_q.
 \tag{CC35}
\]
These follow by summing the two upper spins with fields \(\beta\sigma_p,\beta\sigma_q\). Their upper partition functions are \((r^2+3)/\sqrt r\) and \((3r^2+1)/r^{3/2}\). Since the shared plane bond is counted once, the total relative weights of the aligned and opposite plane classes, after a common factor is removed, are
\[
 w_+=r^3(r^2+3)^2,\qquad w_-=(3r^2+1)^2.
 \tag{CC36}
\]
Both classes have positive probability, and \(m_+>m_->0\), so \(v=1-m_\pm^2\) is genuinely nonconstant at every finite \(\beta>0\).

The cross-plane correlation is
\[
 g=E[U\theta U]=E[m^2]
 =\frac{(r^3+1)(r^2-1)^2}{r^3(r^2+3)^2+(3r^2+1)^2}.
 \tag{CC37}
\]
It equals \(1/3\) at a root in \((2,3)\) of
\[
 r^7-6r^5-3r^4-3r^3-6r^2+1=0:
 \tag{CC38}
\]
the polynomial is \(-159\) at 2 and 352 at 3. Thus existence of such a finite \(\beta\) follows directly from continuity, without a numerical root estimate.

For a single Ising spin \(U\), \(D_U\in\{-2,0,2\}\), so
\[
 E D_U^2=2(1-g),\qquad E D_U^4=8(1-g),\qquad
 \kappa_4(D_U)=4(1-g)(3g-1).
 \tag{CC39}
\]
At the root CC38, \(\kappa_4(D_U)=0\) while \(\operatorname{Var}(v)>0\). Equation CC33 then forces \(E k_4=-6\operatorname{Var}(v)<0\). This is a rigorous finite-NN obstruction to an attempted implication from antisymmetric fourth-cumulant vanishing to conditional-variance concentration. It is neither the specified infinite critical state nor a counterexample to H2+G; PK uses the full Gaussian law and all fixed moments, not just a fourth-cumulant condition.

## 9. A physical perturbation interface, and its ultraviolet cost

For the finite plane tilt CC17, set \(L_s=e^{sW}/E e^{sW}\). Since the conditional covariance function stays fixed,
\[
 |K_{UV}(s)-K_{UV}(0)|
 \le\sqrt{\operatorname{Var}_\pi(v_{UV})}
       \sqrt{E_\pi(L_s-1)^2}.
 \tag{CC40}
\]
Thus a nonvanishing physical covariance response under a family of plane tilts with uniformly bounded chi-squared divergence would force conditional covariance fluctuations. Under H2+G, any such response must vanish. This is an exact finite-change counterpart of CC25, with no artificial page measure.

The likelihood budget in CC40 cannot be silently assumed at a proposed surface scaling. There is an elementary original-model lower bound for a positive-density collection of local plane bonds.

**Proposition CC-C, induced-matching cost.** Let \(\mathcal M\) be a finite induced matching of nearest-neighbor plane edges: their endpoints are distinct, and no nearest-neighbor edge joins endpoints belonging to different matching edges. Let
\(W_\mathcal M=\sum_{e\in\mathcal M}\sigma_{e_-}\sigma_{e_+}\), \(N=|\mathcal M|\). For any fixed \(s_0>0\), there is the explicit positive constant
\[
 c_0=\operatorname{sech}^2(6\beta_c+2s_0)
\]
such that the original-state tilt obeys, for \(|s|\le s_0\),
\[
 \boxed{\quad
 1+\chi^2(\pi_s\Vert\pi)
 =\frac{E_\pi e^{2sW_\mathcal M}}{(E_\pi e^{sW_\mathcal M})^2}
 \ge e^{c_0Ns^2}.
 \quad}
 \tag{CC41}
\]

**Proof.** Write \(F(t)=\log E_\mu e^{tW_\mathcal M}\). Under its tilted law, condition on all spins outside the endpoints of the matching. The finite DLR kernel is a product of two-spin kernels, one for each edge. Its internal strength is \(\beta_c+t\); each endpoint has at most five remaining neighbors, giving fields \(h_1,h_2\) with \(|h_i|\le5\beta_c\).

For one edge, the odds of its product being plus rather than minus are
\[
 R= e^{2(\beta_c+t)}
       \frac{\cosh(h_1+h_2)}{\cosh(h_1-h_2)}.
\]
The inequality
\(\left|\log\cosh(h_1+h_2)-\log\cosh(h_1-h_2)\right|
\le2\min(|h_1|,|h_2|)\)
follows from the evenness and unit Lipschitz constant of \(\log\cosh\). For \(|t|\le2s_0\), it yields \(|\log R|/2\le6\beta_c+2s_0\). The conditional variance of the edge product is therefore at least \(c_0\). Conditional independence of the matching pairs and total variance give
\[
 F''(t)=\operatorname{Var}_{\mu_t}(W_\mathcal M)\ge c_0N
 \qquad(|t|\le2s_0).
\]
Integrate this inequality over the second difference
\(F(2s)-2F(s)+F(0)\). For \(s\ge0\), the integration region is
\(\int_0^s\int_t^{t+s}F''(u)\,du\,dt\); it has area \(s^2\). For \(s<0\), apply the same argument to \(F(-t)\). Exponentiation proves CC41. The tilt is a bounded finite perturbation at every fixed matching, so the DLR and differentiations apply directly in the original infinite state. \(\square\)

For example, plane edges joining \((0,3m,3n)\) to \((0,3m+1,3n)\), restricted to a fixed physical patch at mesh \(a\), form an induced matching with \(N_a\asymp a^{-2}\). A bounded chi-squared budget necessarily requires \(N_as_a^2=O(1)\). In particular, for the *candidate* scaling
\(s_a=\lambda a^{2-2\Delta}\), \(\lambda\ne0\),
\[
 N_as_a^2\asymp a^{2-4\Delta}\longrightarrow\infty
 \qquad(\Delta>1/2),
 \tag{CC42}
\]
so that budget fails. No assertion is made that this is the actual Ising thermal or defect exponent; CC42 rules out a specific proposed bounded-likelihood transport at that normalization. It also does not give a matching upper bound at \(s_a=O(a)\). Subtracting a deterministic centering from \(W_\mathcal M\) cannot alter its normalized likelihood or remove this cost.

## 10. Remaining original-model question

The most concrete unpaid target produced here is CC26. A related sufficient target is a lower bound of the correct scale for a nonnegative combination of the response gaps
\[
 B_e=
 \kappa_\mu(U_a,\theta V_a,\sigma_{e_-},\sigma_{e_+})
 -\kappa_\mu(U_a,V_a,\sigma_{e_-},\sigma_{e_+})\ge0.
 \tag{CC43}
\]
The fold gives an attractive disagreement-set distribution and opposite conditional responses. The finite reveal formula then expresses a lower witness through the product of an increase of disagreement susceptibility and a loss of plane correlation. A useful next estimate must prove that these two effects occur together with sufficient normalized weight across macroscopic scales. Positivity alone, a finite-energy bound along a long path, or the existence of some nonconstant finite-volume conditional variance does not pay that estimate.

The classical duplication method has therefore provided a real sign and a noncancelling original-model lower-bound interface. The scaling lower bound remains open. No conditional higher cumulant has been shown to remain nonzero at a fixed continuum-source scale. The previously proved full-plane nonlinear energy can still be hidden Gaussian on the G branch.

The original fixed pure-power normalization, full real-mesh \(\mathcal S'\) law, all real Schwartz mixed moments, non-Gaussianity, full scalar OS axioms and clustering, smooth separated-point Schwinger kernels, exact Riesz normalization, and all finite-image Möbius/SCT covariance have not been established or refuted. **The complete original problem remains OPEN.**

## 11. Sources, reading scope, and execution

**[L] J. L. Lebowitz**, *GHS and other Inequalities*, Communications in Mathematical Physics **35** (1974), 87–92, [author PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf), [DOI](https://doi.org/10.1007/BF01646608). This author read all returned PDF renderer text, LF0–201, and actually viewed the existing local source-page images for printed pp.88–91. The adopted scope is GKS/FKG in Section 1, the Percus sum/difference transformation, opposite domain monotonicity (2.5a), the partition product (2.8), and the domain lemma/proof (2.13)–(2.17). These are classical ingredients. The original ordinary-independent-duplicate law is not substituted for CC7. The original normalization inconsistencies in (2.1) and (2.10) are avoided by the direct probability calculation CC6–CC7. The web screenshot requests returned text placeholders; they are not counted as image reading. Actual page reading used the already existing local PNGs of the original paper.

**[PK]** [work/positive-kernel.md](positive-kernel.md) and [its complete independent review](review-positive-kernel.md) were both read in full, in separate untruncated calls after an initial combined display was truncated. The exact adopted interfaces are its original full-plane conditional-product input, and PK33 plus the fixed-higher-cumulant conclusion under H2+G. No new review of PK's more distant ancestors is claimed.

Local AGENTS.md, own ENTRY.md, input/problem.md and input/README.md were fully read first. AGENTS2.md was not read. Searches of existing work and selected aperture-response, information-flow, thermal, and duplicate-variable passages were used to detect overlap and avoid claiming the CMR route anew; they are not represented as new full reviews or extra theorem inputs. All other units were left untouched.

A targeted original-source search located Messager–Miracle-Solé's 1977 article; only its official publication page and abstract were obtained, so no theorem from it is adopted. The CMR author PDF was opened and the returned text through its early representation discussion was inspected; no claim of complete CMR reading or new reliance on its infinite-volume theorem is made. General duplication is attributed to its earlier Percus–Lebowitz source above.

There was **one new floating-point finite-graph exploration**, enumerating four reflection-symmetric slab geometries at five inverse temperatures and testing nonnegative source weights in \(\{0,1,3\}\). It searched for a counterexample to the proposed plane-bond sign and found none; it supplies no proof. Its exact scope and results are in the author handoff. The sign, CC38 cancellation, and CC41 cost are analytically proved above. **Old checker reruns 0; Monte Carlo 0; new exact-enumeration programs 0.** All Python execution used the prescribed \(\texttt{uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python}\). No Git or Forum write was made. Only this new manuscript and the assigned new author handoff were written in the repository.
