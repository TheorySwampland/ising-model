# Uniform four-terminal source-fan lifting and its unavoidable quadratic bias

Ising 3.3.1. Research date: 2026-10-06. Read-only remote baseline: `143eb421521e94074d391d5740e44a76c1fd6e3c`. Original obligation investigated: O3. The fixed critical cubic-lattice CFT proposition remains unresolved.

The two preceding augmentation batches proved rooted comparison theorems on restricted graph classes, but did not turn them into the original common-source comparison. This note addresses that source-law gap directly. Four distinct auxiliary terminals realize the original two source-weighted currents exactly on a specified minimal-degree event. Its failure probability is quadratic in a dimensionless fan strength, uniformly in the original graph, source support, and source shape. The same coupling realizes the independent augmented experiment. A fixed nonzero fan strength cannot be used instead: an explicit family of independent Ising spins develops a positive terminal defect after the fan insertion. The quadratic error order is sharp over the finite ferromagnetic class.

The result is an exact, uniform reduction, not a general augmented-contact upper bound. It does not identify a repeated-root theorem with a four-distinct-terminal theorem, nor turn the source-fan graph into the original cubic geometry. The remaining estimate is stated in Section 7.

[Exact checker](../checks/check_source_fan_lifting.py) | [Source record](../input/sources/uniform-source-fan-lifting.json) | [Self-review](review-uniform-source-fan-lifting.md)

## 1. Original source laws and the graph extension

Let H=(V,E) be a finite free, zero-field pair Ising ferromagnet with finite nonnegative couplings K_e. Use current partitions

\[
 Z_H(A)=\sum_{\partial n=A}\prod_{e\in E}K_e^{n_e}/n_e!,\qquad Z_H=Z_H(\varnothing).
 \tag{1}
\]

Thus Z_H equals the Ising spin partition divided by 2^{|V|}; this convention fixes all auxiliary-spin factors. For two nonzero sources w,v>=0 put

\[
 M_w=\sum_xw_x\sigma_x,\quad V_w=E M_w^2>0,\quad
 X=M_w/\sqrt{V_w},\quad Y=M_v/\sqrt{V_v},\quad \rho=E[XY].
\]
\[
 \delta_{w,v}=\frac{1+2\rho^2-E[X^2Y^2]}2.
 \tag{2}
\]

The original experiment draws ordered pairs (a,b) and (c,d), independently, with probabilities w_aw_b G_H(a,b)/V_w and v_cv_d G_H(c,d)/V_v, then independent currents n_1^{ab}, n_2^{cd}. Its physical meeting probability is delta_(w,v). The independent-augmentation experiment also draws two independent sourceless H-currents m_1,m_2 and asks whether the marked components of a in n_1+m_1 and c in n_2+m_2 intersect; denote its probability by Theta_(w,v). All four currents are independent after the endpoint choices. Repeated core endpoints remain marked even when parity sources cancel. Infeasible pairs have zero original weight.

Add FOUR distinct vertices a_1,a_2,b_1,b_2. For alpha,beta>0 join each a_i to x in supp(w) with coupling alpha w_x/sqrt(V_w), and each b_i to x in supp(v) with coupling beta v_x/sqrt(V_v). There are no edges between the new vertices. Call the resulting finite zero-field ferromagnet H_(alpha,beta). The core couplings are unchanged. The number of fan edges and their geometric lengths are unrestricted; this is an auxiliary graph, not a new claim about a nearest-neighbor cubic Gibbs state. Set

\[
 \lambda=\max\{\alpha,\beta\}.
\]

On this enlarged graph use the FIXED DISTINCT source pairs a_1a_2 | b_1b_2. Let q_(alpha,beta) be their two-current physical meeting probability and eta_(alpha,beta) the contact probability of the two independent augmented clusters, formed using two more independent sourceless currents on the enlarged graph.

## 2. Uniform lifting theorem

For lambda>0 define

\[
 s_\lambda=\frac{8\lambda^2}{e^{8\lambda^2}-1},\qquad
 z_\lambda=\frac{8}{e^{8\lambda^2}+4e^{2\lambda^2}+3},
 \tag{3}
\]

with both functions equal to one at zero.

**Theorem 1.** There are explicit good events in the two enlarged-graph experiments, with probabilities p_2 and p_4, such that conditioning on those events and removing the fan edges recovers the ENTIRE original tagged two-current and four-current laws, respectively. On the good events the corresponding contact events are unchanged. Moreover,

\[
 p_2\ge s_\lambda^2,\qquad p_4\ge s_\lambda^2 z_\lambda^2,
 \tag{4}
\]
\[
 \boxed{p_2\delta_{w,v}\le q_{\alpha,\beta}
 \le p_2\delta_{w,v}+1-p_2,\qquad
 p_4\Theta_{w,v}\le\eta_{\alpha,\beta}
 \le p_4\Theta_{w,v}+1-p_4.}
 \tag{5}
\]

Consequently,

\[
 \boxed{|q_{\alpha,\beta}-\delta_{w,v}|
 \le1-s_\lambda^2\le1-e^{-16\lambda^2}\le16\lambda^2,}
\]
\[
 \boxed{|\eta_{\alpha,\beta}-\Theta_{w,v}|
 \le1-s_\lambda^2z_\lambda^2\le1-e^{-32\lambda^2}\le32\lambda^2.}
 \tag{6}
\]

Every constant is independent of H, all original finite couplings, w,v, their supports and their variances. Bounds may be clamped at one. No hypothesis on delta, an exponent, or a scaling limit is used.

These are also total-variation coupling bounds for the full core current/endpoint records after a cemetery convention on the bad event. They are not just limits of finitely many spin moments. The shared construction can carry physical and augmented event indicators together, with mismatch probability at most 1-p_4.

### 2.1 Three exact partition factors

Define finite expectations in the ORIGINAL spin law:

\[
 \begin{aligned}
 \mathsf C&=E[\cosh^2(\alpha X)\cosh^2(\beta Y)],\\
 \mathsf A&=E[\sinh^2(\alpha X)\cosh^2(\beta Y)],\\
 \mathsf B&=E[\cosh^2(\alpha X)\sinh^2(\beta Y)].
 \end{aligned} \tag{7}
\]

Summing the four auxiliary spins, with the current partition convention (1), gives

\[
 Z_{H_{\alpha,\beta}}=Z_H\mathsf C,\quad
 Z_{H_{\alpha,\beta}}(a_1a_2)=Z_H\mathsf A,\quad
 Z_{H_{\alpha,\beta}}(b_1b_2)=Z_H\mathsf B.
 \tag{8}
\]

In particular A>=alpha^2, B>=beta^2 and C>=1, so all denominators are positive. Summing a free auxiliary spin does NOT mean pinning it plus or adding a deterministic magnetic field to the core.

### 2.2 Exact minimal-degree event and its conditional law

For the a_1a_2-sourced enlarged current, require total fan degree exactly ONE at each of a_1,a_2 and ZERO at b_1,b_2. Call this event E_a. If its two occupied fan edges end at ordered core vertices a,b, their raw factor is alpha^2 w_aw_b/V_w. The remaining current lives on H with sources a triangle b. Thus

\[
 \sum_{a,b}\frac{\alpha^2w_aw_b}{V_w}Z_H(a\triangle b)
 =\alpha^2 Z_H,\qquad P(E_a)=\frac{\alpha^2}{\mathsf A}.
 \tag{9}
\]

After division by alpha^2 Z_H, the full record (a,b,n_H) has weight

\[
 \frac{w_aw_b}{V_wZ_H}w_H(n_H),\qquad \partial n_H=a\triangle b.
 \tag{10}
\]

Summing the core current proves the required original G-weighted pair probability. For a=b two DISTINCT fan edges end at the same vertex; their factorials are 1!,1!, not 2!. Such records are not removed or given an erroneous factor one half.

Likewise P(E_b)=beta^2/B for the b_1b_2-sourced current. A sourceless enlarged current has event E_0 that EVERY fan edge has zero count; its probability is 1/C and its conditional core law is exactly P_H^empty. Independence gives the exact good probabilities

\[
 \boxed{p_2=\frac{\alpha^2\beta^2}{\mathsf A\mathsf B},\qquad
 p_4=\frac{\alpha^2\beta^2}{\mathsf A\mathsf B\mathsf C^2}.}
 \tag{11}
\]

For the four-current experiment the good event is E_a intersect E_b intersect E_0 intersect E_0. It restores all original current laws and their mutual independence, not merely the source endpoints.

On that event, each added terminal is a degree-one leaf of its OWN sourced current and is absent from the other group. A leaf cannot join two distinct core components. The other augmented component cannot intersect at that terminal because it has no incident fan edge there and its root is elsewhere. Thus physical meeting and independent augmented intersection on the enlarged graph are precisely the original core events. This proves (5).

Mapping bad records to one cemetery state produces p_j times the original probability law plus mass 1-p_j at that state. Its total variation from the original law (extended by zero cemetery mass) is exactly 1-p_j. Alternatively, complete a coupling by drawing a fresh original record on failure. The enlargement's entire record and the original core record need not be identified on failure.

### 2.3 The graph- and source-independent failure estimate

For every m,n>=0, ordinary Ising Wick domination and nonnegative source coefficients give

\[
 0\le E[X^{2m}Y^{2n}]
 \le E[U^{2m}V^{2n}]
 \le E[Z^{2m+2n}], \tag{12}
\]

where (U,V) is a centered Gaussian pair with variances one and covariance rho in [0,1], and Z is a standard Gaussian. The last comparison is termwise Wick pairing: each covariance is between zero and one.

For completeness, only the ORDINARY upper Gaussian hierarchy is used. At finite spin labels, switching a pair selected from the component of the first label gives the recursive bound

\[
 \langle\sigma_{x_1}\cdots\sigma_{x_{2k}}\rangle
 \le\sum_{j=2}^{2k}G(x_1,x_j)
 \left\langle\prod_{\ell\ne1,j}\sigma_{x_\ell}\right\rangle.
 \tag{13}
\]

The sourced total-current component contains at least one other labelled occurrence; the switched sum can count more than one partner, which gives the upper inequality. Induction gives ordinary Wick domination, including repeated labels. Positive contraction and (E X^2,E Y^2)=(1,1) yield (12). No quantitative all-order Ursell formula, cumulant coupling monotonicity, or arbitrary current-support FKG is used.

The Taylor coefficients of sinh^2 and cosh^2 in their even powers are nonnegative. Divide A by alpha^2 before comparing alpha,beta with lambda. Then (12) gives

\[
 \frac{\mathsf A}{\alpha^2},\frac{\mathsf B}{\beta^2}
 \le\frac{E[\sinh^2(\lambda Z)\cosh^2(\lambda Z)]}{\lambda^2}
 =\frac{e^{8\lambda^2}-1}{8\lambda^2},
\]
\[
 \mathsf C\le E\cosh^4(\lambda Z)
 =\frac{e^{8\lambda^2}+4e^{2\lambda^2}+3}{8}. \tag{14}
\]

All finite-source series are entire; nonnegative sums justify their comparison. There is no bound by exp(lambda times the bare source mass). Equations (11),(14) give (4). Finally (e^u-1)/u<=e^u and C's Gaussian bound<=e^{8lambda^2}, giving (6).

## 3. Exact four-terminal spin formula and its limit

With A,B,C as above put

\[
 \mathsf R=E[\sinh(\alpha X)\cosh(\alpha X)
              \sinh(\beta Y)\cosh(\beta Y)],\quad
 \mathsf T=E[\sinh^2(\alpha X)\sinh^2(\beta Y)].
\]

Direct summation of the auxiliary spins yields

\[
 G_F(a_1,a_2)=\mathsf A/\mathsf C,\quad
 G_F(b_1,b_2)=\mathsf B/\mathsf C,\quad
 G_F(a_i,b_j)=\mathsf R/\mathsf C,
\]
\[
 \langle\sigma_{a_1}\sigma_{a_2}\sigma_{b_1}\sigma_{b_2}\rangle_F
 =\mathsf T/\mathsf C,\qquad
 \boxed{q_{\alpha,\beta}
 =\frac{\mathsf A\mathsf B+2\mathsf R^2-\mathsf C\mathsf T}
             {2\mathsf A\mathsf B}.} \tag{15}
\]

Expansion at zero recovers (2), but the uniform coupling theorem is stronger than this fixed-graph expansion: it also controls augmented contact, and its constants do not deteriorate as the core or source grows.

In particular, for ANY sequence of finite models and nonnegative source pairs and ANY alpha_N,beta_N>0 with lambda_N=max(alpha_N,beta_N)->0,

\[
 |q_{F_N}-\delta_N|\to0,\qquad |\eta_{F_N}-\Theta_N|\to0.
 \tag{16}
\]

No order of the graph-size and fan-strength limits is needed beyond the displayed uniform estimates. For relative precision at a possibly small delta_N, lambda_N^2=o(delta_N) is a sufficient additional condition; such a condition is not needed for (16).

## 4. Repeated-root theorems do not give this theorem's contact estimate

Take H to be ONE fair Ising spin and w=v=1. Then delta=Theta=1. The four-terminal extension with alpha=beta=lambda is a four-leaf star. In its fixed DISTINCT a_1a_2 | b_1b_2 channel the two forced source paths share the central spin, so

\[
 q_{\lambda,\lambda}=\eta_{\lambda,\lambda}=1.
 \tag{17}
\]

By contrast, for the OPPOSITE REPEATED root channel a_1a_1 | b_1b_1 on exactly the same star, with t=tanh(lambda), the forest formula gives

\[
 q_{\rm repeated}=t^4\to0,\qquad
 \eta_{\rm repeated}=t^4(3-2t^2)\to0. \tag{18}
\]

Thus the rooted series-parallel logarithmic bound cannot be applied to (17) by renaming a pair of source terminals as a repeated root. Both experiments exist on the same graph and their discrepancy persists at zero fan strength. A rank-one mixture is also not obtained by choosing four endpoints independently with bare w/sum(w) weights: equation (10), including G and V, is the actual limiting law.

## 5. Fixed-strength insertion produces a false positive defect

The error order in (6) is not merely a weakness of an exponential estimate. Let H_n consist of n independent Ising spins, and let w=v=1 at all n sites. Then

\[
 X_n=n^{-1/2}\sum_{j=1}^n\sigma_j,\qquad
 E X_n^4=3-2/n,\qquad \delta_n=\Theta_n=1/n.
 \tag{19}
\]

The equality for Theta follows because every original current is zero, the source pair must have identical endpoints, and two independent selected vertices coincide with probability 1/n. Add the four terminals with coupling lambda/sqrt(n) to every core spin. Each finite model is a genuine zero-field pair ferromagnet, not a Gaussian model.

For fixed real z, E exp(zX_n)=cosh(z/sqrt(n))^n tends to exp(z^2/2). Formula (15) involves only finitely many values of this transform, so for each fixed lambda>0 its terminal physical probability converges to the same expression calculated with X=Y=Z standard Gaussian. Put a=exp(2lambda^2). Its partition factors are

\[
 A=B=R=(a^4-1)/8,\quad
 C=(a^4+4a+3)/8,\quad T=(a^4-4a+3)/8.
\]

Substituting in (15) and factoring gives

\[
 \boxed{\lim_{n\to\infty}q_{F_n,\lambda}
 =1-\frac4{(1+e^{4\lambda^2})^2}
 =4\lambda^2+O(\lambda^4)>0.} \tag{20}
\]

The induced law of the four auxiliary spins in this limit is the four-spin complete-graph Ising law with pair coupling lambda^2, obtained by integrating exp(lambda Z times their sum). The Gaussian is only a calculation of the limit of the explicit finite Ising family.

This has two implications. First, a positive defect proved after a FIXED nonzero insertion need not have existed in the original model. Second,

\[
 \sup_{H,w}|q_{F,\lambda}-\delta_w|
 \ge1-\frac4{(1+e^{4\lambda^2})^2},
\]

so no graph/source-uniform o(lambda^2) error can replace the order in (6). This does not claim sharpness of the numerical constants 16 or 32. The core family is disconnected and not the critical cubic model; it rejects a general transfer shortcut, not the target proposition.

## 6. The original infinite critical source and limit ordering

For the prescribed critical nearest-neighbor free state on Z^3, fix finite w,v FIRST and approximate by genuine outer free boxes H_R. Their source variances and all fixed finite source moments converge. In particular delta_(w,v;R) tends to the original infinite-state delta_(w,v). Apply the finite theorem using each box's true variances in its fan couplings; its error constants are unchanged.

For augmented contact denote the finite-box probability by Theta_R. This application does NOT require a claim that Theta_R converges, or construction of a whole enlarged-graph infinite current law. Equations (5),(6) hold at every R. If a uniform comparison eta_F<=omega(q_F) is available and omega is nondecreasing, then for any epsilon>0 and all sufficiently large R,

\[
 \Theta_R\le32\lambda^2+
 \omega\!\left(\min\{1,\delta_{w,v}+\epsilon+16\lambda^2\}\right).
 \tag{21a}
\]

Taking a limsup in R keeps this inequality. Only continuity at zero will be needed for a vanishing-defect application, so no other continuity of omega is tacitly assumed. This finite-volume/limsup formulation avoids any inference of total-variation convergence from weak current convergence and avoids random-domain uniqueness assumptions entirely.

For growing sources w_N=f(x/N), v_N=g(x/N), one can choose a genuine outer free box H_(R_N) AFTER fixing N, so that its finitely many needed source moments and covariance entries approximate the infinite-state values with an error tending to zero. Then choose ANY lambda_N->0. This yields the claimed vanishing physical discrepancy and augmented discrepancy relative to the corresponding original-box experiment, with no support-dependent cost. It does not assert convergence of the original spin field or of the enlarged graph.

The original core law remains the one used to define delta_N. The auxiliary fan graph is not declared critical or nearest-neighbor. This section provides no evaluation of delta_N or positive lower bound for it.

## 7. Research assessment: the exact remaining contact problem

Two auxiliary-only augmentation batches were followed by a reassessment of O3. Extending the two-terminal rooted estimate without checking sources would not reach the original growing common-source problem. The present theorem resolves one part of that gap: it identifies a precise four-DISTINCT-terminal class and proves a uniform, original-law lifting to it.

If a nondecreasing function omega, continuous at zero with omega(0)=0, bounds eta_F<=omega(q_F) on all of these source-fan graphs uniformly in H,w and the insertion strength, then delta_N->0 forces Theta_N->0: choose lambda_N->0 and use

\[
 \Theta_N\le32\lambda_N^2+
      \omega\!\left(\min\{1,\delta_N+16\lambda_N^2\}\right).
 \tag{21}
\]

A general fixed-four-terminal theorem would suffice in particular. An opposite repeated-root theorem does NOT suffice, as (17),(18) prove. An upper comparison valid only in the undecorated cubic geometry also does not automatically cover these nonlocal fans. The missing theorem must explicitly accommodate them or be proved directly for the source average.

Under the additional actual-critical-lattice two-sided powers 1<p<3/2, the earlier independent-augmentation second-moment estimate supplies a positive contact lower bound. Its needed finite proof is short. For two independent original augmented clusters K_1,K_2 with the SAME source, put F=Gw, V=E M_w^2, I a fixed observation region, A_I=sum_(x in I) F_x^4, and B_I the operator norm of (G(x,y)^2)_(x,y in I). The ordinary one-/two-visit bounds give, for Z=|K_1 intersect K_2 intersect I|,

\[
 EZ=A_I/V^2,\qquad EZ^2\le4B_I A_I/V^2,
 \qquad \Theta\ge A_I/(4B_I V^2). \tag{22}
\]

The squared-covariance matrix is positive semidefinite by independent spin replicas; all diagonal terms are retained. For w_N=f(x/N) and an observation cube in a positive plateau, the power hypothesis gives A_I>=c N^{15-4p}, B_I<=C N^{3-2p}, and V_N^2<=C N^{12-2p}. Thus the ratio stays positive. At each fixed N all entries and source sums in this certificate are finite; it therefore remains positive in every sufficiently large genuine outer free box. This is exactly the inherited source-cluster-collision argument, not a new physical-defect lower bound.

If the missing omega estimate held on the source-fan graphs, (21a),(22) would contradict any subsequence delta_N->0 and hence yield a positive liminf of the original defect under that power hypothesis. Neither that omega estimate nor the power hypothesis is proved here. An endpoint p=3/2 logarithmic bubble is not suppressed in this discussion.

An exploratory deterministic stopping-bound approach and the ordinary current/FK coupling were inspected, but did not provide this missing four-terminal comparison. Neither is a premise of the lifting proof. A proposed two-root auxiliary construction was rejected because its two-point function measures the source variance rather than its fourth cumulant; Section 4 records a finite witness. More counts of small cyclic nonviolations do not resolve the remaining multiport estimate.

The next substantive task is the signed/source-resolved contact comparison in these four-terminal fan ensembles, or an independent original native-capacity spread estimate. The original fixed pure-power normalization, full field-law convergence, non-Gaussianity, final OS conjunction and complete conformal covariance remain unresolved.

## 8. Executed checks and publication boundary

The checker uses exact integer weights for zero, positive-even, and odd current classes, summing all integer multiplicities. It computes support unions by integer OR convolution and independently checks every source partition against direct spin sums. Core original source averages, enlarged fixed-terminal fourth defects, and four-current intersection probabilities are computed separately. Minimal fan degree-one factors are treated as coefficients with their EXACT single-count weight K, not as all odd counts sinh(K). Full core count-class records and ordered endpoint marks are recovered coefficient by coefficient.

Six models cover a single spin, common and different sources on an edge, unequal weights, a hidden source-free vertex, and disconnected source components. The fan edge exponentials are rational. The dimensionless strengths contain a logarithm; rigorous rational lower/upper intervals for it verify finite good-event and quadratic-error bounds without floating tolerances. Four exact rational substitutions check the Gaussian-limit factorization; its all-parameter validity follows from the displayed partition factors and the algebra in (20). The independent-spin asymptotic is proved from its explicit transform, not from a fictitious large-graph enumeration.

Evidence is full written derivation, mathematical self-review and independent finite computations, not an independent-agent or formal certificate. All other units are equal-status read-only sources. Ordinary Git transport was attempted and failed local DNS. No complete checkout or full repository consistency run was obtained, and central generated views are not claimed regenerated. No validation rule or old checker has been weakened. Actual publication, concurrent-parent checks and read-back hashes are recorded after the corresponding branch operations.
