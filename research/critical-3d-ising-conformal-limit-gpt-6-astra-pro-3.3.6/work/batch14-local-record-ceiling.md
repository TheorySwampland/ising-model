# B14: the source ceiling after arbitrary processing of all records at one site

Unit: Ising 3.3.6. Author: root / Lacia. Date: 2026-10-09 UTC. Complete development manuscript; a full nonparticipant review is required. Earlier mathematical files remain frozen.

This note identifies the spatially local part of the odd source information in the actual allocation experiment. Every record at the same physical site may first be processed jointly, using an arbitrary square-integrable function, before functions at different sites are added. In the exact strong/weak domain of PS, this entire class has a vanishing critical source budget. The result applies both to direct Gaussian allocation and to the physical two-replica quotient. It preserves the full source, physical copy correlations and actual output law.

Two antecedents are adopted with credit. Peer Ising 3.3.3 SOC proves the source covariance inequality and the ceiling for the raw linear direct-Gaussian certificate. Peer PAI proves the local quotient kernel and the optimal additive projection for separately processed records. Their complete mains and complete nonauthor reviews were read at the fixed initial revision and are archived in [the root intake](../input/batch14-root-peer-intake.json). The new step here permits an arbitrary number of records at one physical site to be combined nonlinearly, controls their combined reliability without a degree restriction, and pays that larger class by the original copied spin operator. The resulting exact PS-domain comparison covers the physical quotient, which SOC explicitly did not cover. No historical priority claim is made for the elementary binary-channel recursion in isolation.

## 1. Original source and channel

Begin with an actual finite free zero-field ferromagnetic pair-Ising law, finite nonnegative couplings, and a nonnegative nonzero source. Use two independent original replicas:

\[
X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,\quad
C=EX^2>0,\quad q_x=\sigma_x\tau_x,\quad
F_x=E(X\sigma_x),\quad s_x=F_x^2/C,
\]
\[
m=E(X^2/C\mid q),\qquad d=E(XX'/C\mid q).
\tag{LR1}
\]

Every source expectation and denominator is original. In particular,

\[
Ed=0,\quad Ed^2\le1,\quad Em=1,\quad
E(dq_x)=s_x,\quad E[(m-1)q_x]=0,\quad
E(q_xq_y)=G(x,y)^2,
\tag{LR2}
\]

where \(G(x,y)=E\sigma_x\sigma_y\). Independence of the two replicas proves the odd identities and the last covariance. Reversing the complete second replica proves the even orthogonality. These are the prior GA/PAI source identities; no new allocation disintegration is being assumed.

A copied observation index \(i\) has physical label \(x_i\). Given the complete original q, the records \(Z_i\) are conditionally independent binary-input channels. Their balanced local reference laws \(\mu_i\) and local posterior means \(T_i\) satisfy

\[
P(Z_i\in dz\mid q)=\mu_i(dz)(1+q_{x_i}T_i(z)),
\quad E_{\mu_i}T_i=0,\quad |T_i|\le1,
\quad e_i=E_{\mu_i}T_i^2.
\tag{LR3}
\]

Assume the distribution of \(T_i\) under \(\mu_i\) is symmetric. Both PS channels have this property. For the direct channel,

\[
Z_i=Y_i=\sqrt{r_i}\,q_{x_i}+N_i,\qquad
T_i=\tanh(\sqrt{r_i}Y_i),\qquad e_i=b(r_i).
\tag{LR4}
\]

For the physical channel observe independent original spin records \(Y_i=\sqrt{r_i}\sigma_{x_i}+N_i\) and \(Y_i'=\sqrt{r_i}\tau_{x_i}+N_i'\), and retain

\[
Z_i=(|Y_i|,|Y_i'|,\operatorname{sgn}Y_i\operatorname{sgn}Y_i'),
\quad T_i=\tanh(\sqrt{r_i}Y_i)\tanh(\sqrt{r_i}Y_i'),
\quad e_i=b(r_i)^2.
\tag{LR5}
\]

Here b is the balanced single-spin Gaussian posterior square. The local quotient has the exact conditional kernel LR3 before averaging over the source: simultaneous reversal of both physical spins and both outputs leaves it invariant, so its law depends only on their product. Independent copied noises then give the conditional product law also when physical sites repeat. Thus inserting \(X^2\) or \(XX'\) still uses m or d from LR1. The raw unquotiented paired output is a different experiment. These are PAI2–7 and PS1–2 at their exact stated scope.

## 2. The retained covariance and additive identity

For later use, recall and reconstruct SOC3. For any finite copied nonnegative weights \(a_i\), set

\[
K_a=D_{\sqrt a}G D_{\sqrt a},\qquad
\rho_a=\|K_a\|_{\rm op},\qquad
A_a=\sum_i a_i s_{x_i}^2,\qquad s_I=\max_i s_{x_i}.
\]

The actual covariance block of \((X,(\sqrt{a_i}\sigma_{x_i})_i)\) is positive semidefinite. With \(c_i=\sqrt{a_i}F_{x_i}\), its scalar source Schur complement gives

\[
K_a-cc^T/C\succeq0,\qquad
\sum_i a_i s_{x_i}=\|c\|_2^2/C\le\rho_a,\qquad
\boxed{A_a\le s_I\rho_a.}
\tag{LR6}
\]

Evaluate the first matrix inequality at \(c/\|c\|\) when \(c\ne0\); the zero case is immediate. No inverse of a possibly singular copied spin covariance is used. This is precisely the adopted SOC result, stronger than CB's earlier trace bound.

The second retained identity is PAI8–10, which uses only LR2–3 and therefore applies also to the direct channel. For a finite list of local records with \(0<e_i<1\), let \(\mathcal A\) be the closed span of centered square-integrable functions of one record at a time. If h is such a function, then

\[
E[h(Z_i)\mid q]=\beta_iq_{x_i},\quad
\beta_i=E[h(Z_i)T_i],\quad
h(Z_i)=\frac{\beta_i}{e_i}T_i+h_i^\perp.
\tag{LR7}
\]

The remainder has conditional mean zero given q. It is orthogonal to d, to \(m-1\), to its own \(T_i\), and to every function of any other copied record, by conditional independence. Thus the full additive odd projection is exactly the projection onto the \(T_i\)'s. Zero-reliability records contribute only remainders. Set \(U_i=T_i/\sqrt{e_i}\), \(v_i=\sqrt{e_i}s_{x_i}\), and \(c=G^{\circ2}\). Then

\[
\Sigma=\operatorname{Cov}(U)
=D_{\sqrt e}cD_{\sqrt e}+\operatorname{diag}(1-e_i),
\]
\[
J_{\rm add}:=\|\operatorname{Proj}_{\mathcal A}d\|_2^2
=v^T\Sigma^{-1}v
\le\sum_i\frac{e_i}{1-e_i}s_{x_i}^2,\qquad
\operatorname{Proj}_{\mathcal A}(m-1)=0.
\tag{LR8}
\]

The copied diagonal of \(\Sigma\) is one; an off-diagonal pair at the same physical site has covariance \(\sqrt{e_i e_j}\), not zero. Since c is an actual covariance, it is positive semidefinite and \(\Sigma\) is strictly positive. Its diagonal lower bound gives the inverse upper bound in LR8. This reconstruction is not a new claim of authorship of PAI's additive result.

## 3. Combining all records at the same physical site

Let \(I_x=\{i:x_i=x\}\), and retain the complete group \(Z_{I_x}\) at x. Its local posterior mean and reliability are

\[
T_x^{\rm group}=E[q_x\mid Z_{I_x}],\qquad
\varepsilon_x=E[(T_x^{\rm group})^2].
\tag{LR9}
\]

These are balanced single-site posteriors; they are not the posterior given records at other physical sites. Arbitrary nonlinear functions of all records in \(I_x\) are now allowed. In particular, this is a larger space than PAI's separate-record additive space when a physical site has multiple records.

The following binary recursion is the relevant new payment. Start with posterior mean v after some records at this same site. On adding an independent channel with local statistic T from LR3, Bayes' rule gives

\[
v'=\frac{v+T}{1+vT},\qquad
P(dz\mid\text{previous records})=(1+vT(z))\mu(dz).
\tag{LR10}
\]

For the finite Gaussian channels \(|v|,|T|<1\). Symmetry of T and the conditional martingale identity \(E[v'\mid v]=v\) imply

\[
E[(v'-v)^2\mid v]
=(1-v^2)^2 E_\mu\frac{T^2}{1+vT}
=(1-v^2)^2 E_\mu\frac{T^2}{1-v^2T^2}
\le e(1-v^2).
\tag{LR11}
\]

The last inequality uses \(1-v^2T^2\ge1-v^2\); at v equal to either endpoint the update is constant and the same bound follows directly. The recursion remains valid by limits for channels with an endpoint in their posterior support. Average LR11 and start with v equal to zero. Induction proves

\[
\boxed{\quad
\varepsilon_x\le1-\prod_{i\in I_x}(1-e_i)
\le\sum_{i\in I_x}e_i=:E_x.
\quad}
\tag{LR12}
\]

This is an upper bound on the complete nonlinear information in one repeated physical bit; there is no restriction on polynomial degree or the number of its records. For a countable group, finite-record posteriors converge in L2 by bounded martingale convergence, and the product/sum bounds pass monotonically. No lower bound on \(\varepsilon_x\) is asserted.

Groups at distinct physical sites still have independent output kernels conditional on complete q. Each entire group is a balanced binary-input channel with local posterior mean \(T_x^{\rm group}\). Therefore the retained PAI argument LR7–8 applies with physical site as the index and reliability \(\varepsilon_x\).

## 4. Paying the grouped space with the original copied operator

Let \(\mathcal A_{\rm site}\) be the closed span of finite sums of centered L2 functions of \(Z_{I_x}\), with an arbitrary function for each physical site. Define

\[
J_{\rm site}=\|\operatorname{Proj}_{\mathcal A_{\rm site}}d\|_2^2.
\tag{LR13}
\]

For a finite copied list write \(K_e=D_{\sqrt e}GD_{\sqrt e}\) and \(\kappa_e=\|K_e\|\). Aggregating repeated physical labels preserves all its nonzero eigenvalues. Explicitly, on the positive \(E_x\)'s put \(V_{ix}=\mathbf1_{\{x_i=x\}}\sqrt{e_i/E_x}\). The columns of V are orthonormal, and

\[
K_e=V\big(D_{\sqrt E}G_{\rm site}D_{\sqrt E}\big)V^T,
\quad
\|D_{\sqrt E}G_{\rm site}D_{\sqrt E}\|=\kappa_e,
\quad
E_x\le\kappa_e.
\tag{LR14}
\]

Zero columns and zero records can be omitted. The last inequality uses the physical diagonal \(G(x,x)=1\).

Since \(0\le\varepsilon_x\le E_x\), diagonal contraction gives

\[
\kappa_{\rm group}:=
\|D_{\sqrt\varepsilon}G_{\rm site}D_{\sqrt\varepsilon}\|
\le\kappa_e,\qquad
\varepsilon_*:=\max_x\varepsilon_x\le\kappa_e.
\tag{LR15}
\]

This is a norm bound for a diagonal congruence. It does not claim a Loewner ordering between the two differently weighted matrices. If \(\kappa_e<1\), LR8 for the groups and SOC's source inequality LR6 prove

\[
\boxed{\quad
J_{\rm site}
\le\sum_x\frac{\varepsilon_x}{1-\varepsilon_x}s_x^2
\le\frac{s_I\kappa_{\rm group}}{1-\varepsilon_*}
\le s_I\frac{\kappa_e}{1-\kappa_e}.
\quad}
\tag{LR16}
\]

In addition, \(\operatorname{Proj}_{\mathcal A_{\rm site}}(m-1)=0\). This is a statement about the actual Hilbert space of the correlated output law. It does not replace that law by the product reference. The first inequality can equivalently be combined with LR6 using the more precise weights \(\varepsilon_x/(1-\varepsilon_x)\), if an exact profile bound is useful.

## 5. The exact PS strong/weak class, including the physical quotient

Use exactly PS3:

\[
0\le r_i^+\le r_0<1,\quad
0\le r_i^-\le c_0 r_i^+,\quad
c_0=6^{-1/(1-r_0)}.
\tag{LR17}
\]

Let \(p=1\) for direct Gaussian allocation and \(p=2\) for the physical quotient, so \(e_i^\pm=b(r_i^\pm)^p\). SOC10's scalar linear projection and PS11's scalar filtering bound give

\[
\frac r{1+r}\le b(r)\le\min\{r,1\}.
\tag{LR18}
\]

For the lower bound, the linear prediction of the unbiased spin from \(\sqrt r\,\sigma+N\) has energy \(r/(1+r)\), and its full posterior is better. For the upper bound, the balanced Brownian posterior z satisfies \(dz=(1-z^2)dW\), whence \((Ez^2)'\le1\). These are the already adopted scalar calculations, including r equal to zero.

Consequently

\[
e_i^-\le\theta_p e_i^+,\qquad
\theta_p=[c_0(1+r_0)]^p\le6^{-p}.
\tag{LR19}
\]

Indeed \(b(r_i^-)\le c_0r_i^+\le c_0(1+r_0)b(r_i^+)\). For the last uniform constant, use
\(\log(1+r_0)\le r_0\le(\log6)r_0/(1-r_0)\).
At zero strong reliability the weak coordinate also vanishes. The direct and quotient exponents p must not be identified.

Suppose the actual strong copied spin operator satisfies the PS hypothesis

\[
K^+=D_{\sqrt{e^+}}G D_{\sqrt{e^+}},
\qquad \kappa^+=\|K^+\|<1.
\tag{LR20}
\]

Diagonal contraction gives \(\kappa^-\le\theta_p\kappa^+\). Apply LR16 at the weak output, allowing all copies at each physical site to be combined first:

\[
\boxed{\quad
J_{\rm site}^-
\le s_I\frac{\theta_p\kappa^+}{1-\theta_p\kappa^+}
\le \frac{s_I}{6^p-1}.
\quad}
\tag{LR21}
\]

Thus the uniform constants are \(s_I/5\) for direct allocation and \(s_I/35\) for the physical quotient. At the frequently used \(r_0=1/2\), one has \(c_0=1/36\), \(\theta_1=1/24\), \(\theta_2=1/576\), giving the sharper constants \(s_I/23\) and \(s_I/575\). These are convenient upper bounds, not sharp constants.

The ceiling uses no bound on \(J=\operatorname{Tr}[(K^+)^2]\). To use PS6 as an upper bound on the full even posterior, all of PS's own hypotheses and its displayed trace cost are still required. Regrouping coordinates changes neither the complete output sigma-field nor its actual density, so it does not alter the valid PS even upper bound.

For any nonnegative valid even-posterior upper U, a certificate using this enlarged additive odd information is \([J_{\rm site}^- -U]_+\). In the original allocation-FKG experiment it is a lower bound for the original deficit; independently of that lower-bound interpretation its numerical value is at most LR21. The latter assertion alone needs no posterior FKG theorem.

## 6. The exact nonlocal remainder

Let \(\mathcal Y\) denote the full actual weak-output sigma-field, \(d_{\mathcal Y}=E(d\mid\mathcal Y)\), and \(m_{\mathcal Y}=E(m\mid\mathcal Y)\). The additive space is a closed subspace of \(L^2(\mathcal Y)\), so

\[
a=\operatorname{Proj}_{\mathcal A_{\rm site}}d
=\operatorname{Proj}_{\mathcal A_{\rm site}}d_{\mathcal Y},
\qquad
R_{\rm odd}=\|d_{\mathcal Y}-a\|_2^2\ge0.
\]

The even source has zero projection there. Orthogonality therefore gives the exact decomposition

\[
\delta_{\mathcal Y}:=
\|d_{\mathcal Y}\|_2^2-\|m_{\mathcal Y}-1\|_2^2
=J_{\rm site}+R_{\rm odd}-\|m_{\mathcal Y}-1\|_2^2.
\tag{LR22}
\]

The true allocation posterior for either finite PS channel has the inherited linear-field FKG comparison \(\delta\ge\delta_{\mathcal Y}\). For the physical quotient one first conditions on the magnitude metadata, whose law is independent of q; its sign likelihoods are the same coordinate linear fields. None of this estimates the last two terms of LR22.

If the objective is a positive constant lower bound for this posterior deficit, LR21 makes the missing part precise. For example, \(\delta_{\mathcal Y}\ge\eta>0\) requires

\[
R_{\rm odd}\ge\eta-J_{\rm site}
\ge\eta-s_I\frac{\theta_p\kappa^+}{1-\theta_p\kappa^+}.
\tag{LR23}
\]

This requirement is only for a positive deficit witnessed by this channel. A positive original \(\delta\) alone does not imply that any chosen weak channel witnesses it. A nonlinear function involving multiple physical sites, even a nonlinear function of a single sum, is outside \(\mathcal A_{\rm site}\) and may contribute to \(R_{\rm odd}\). No upper bound on \(R_{\rm odd}\), the full odd posterior, or the original deficit is proved.

## 7. The full critical Gaussian source and completion

Use the prescribed infinite critical cubic free state and the complete original source at each real \(R\ge1\):

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=\sum_xG(x)w_R(x),\quad C_R=EX_R^2.
\]

The established WS4–5 and CB9–12 give

\[
s_*(R):=\sup_x\frac{F_R(x)^2}{C_R}
=\frac{\lambda_R^2}{C_R}
\le\frac{\lambda_R}{W_{R/\sqrt2}}\le \frac{C_{\rm IR}'}R.
\tag{LR24}
\]

The exact variance lower bound is \(C_R\ge\lambda_R W_{R/\sqrt2}\), with the scale inside the subscript. The last step uses the established critical infrared statement \(G(x)\le C/(1+|x|)\), giving \(\lambda_R=O(R^2)\), and the Gaussian mass \(W_{R/\sqrt2}\ge cR^3\). Its primary source is Duminil-Copin–Panis, arXiv:2404.05700v2, equation (1.6). The model definition and introduction through that statement were freshly checked here; no complete new proof of the infrared theorem is claimed.

LR21 is uniform over every finite copied observation profile, arbitrary physical placement and number of records at a single site, whenever the stated strong/weak and spin-operator conditions hold. It follows that

\[
\sup J_{{\rm site},R}^-
\le \frac{s_*(R)}{6^p-1}=O(R^{-1}),
\qquad
0\le\delta_{\mathcal Y}-
\big(R_{\rm odd}-\|m_{\mathcal Y}-1\|_2^2\big)
=J_{{\rm site},R}^-=O(R^{-1}).
\tag{LR25}
\]

These estimates retain the actual full source and its original variance at every real scale. No SQ subsequence, power-law exponent, alternate source normalization or finite-volume observation law is inserted.

For a fixed summable source X is bounded, C is positive, and LR2 and LR6 hold directly in the infinite critical state. Alternatively finite-source covariances and finite copied Gaussian kernels pass through the original free-box limit, then the summable source is restored by uniform convergence. Its restoration precedes any change of R.

For countably many copied observations, require a common strong norm bound \(\kappa^+_{\rm finite}\le\bar\kappa<1\) on all finite restrictions and the same \(r_0\). Exhaust the copies. Every site-group posterior is a bounded martingale limit; LR12 remains valid. More explicitly, any centered L2 function of the complete record at one site is approximated in L2 by its conditional expectations on finite subgroups at that site. Finite sums over sites are therefore limits of functions in finite-copy grouped additive spaces. The closure of their union is exactly \(\mathcal A_{\rm site}\). Its projection energy is the increasing limit of finite-copy energies and preserves LR21 with \(\bar\kappa\). This proves the countable ceiling without an infinite covariance inverse or an \(\ell^2\)-valued white-noise assumption. The separate countable PS posterior theorem still needs its own finite trace cost and density hypotheses if invoked.

Independent location/strength metadata can be conditioned upon first when the stated bounds hold for each realized metadata list. Its independence from the replicas preserves the source covariances, and averaging preserves the common bound. Data-adaptive record selection is not included by this statement.

## 8. Scope and source record

The closed alternative from B13 is precise. SOC had already excluded improved PS23 time selection with a raw linear odd projection. PAI had already characterized all separate-record local nonlinear processing and its natural-plane cost. This note combines those accepted tools with LR10–15 to show that arbitrary same-site pooling of the actual records also cannot recover a macroscopic odd certificate in the complete PS strong/weak spin-operator domain, including the physical quotient and countable copies.

Combining raw spin observations before taking a quotient creates a different kernel. It is not the same operation as combining already quotiented records, and is not covered by LR21 unless its new reliabilities themselves satisfy the stated spin-operator hypothesis. Likewise, arbitrary functions involving multiple physical sites, a different even upper usable outside that hypothesis, hard records, or an adaptive exploration may escape the ceiling. No general non-Gaussianity obstruction is asserted.

The [root intake](../input/batch14-root-peer-intake.json) stores the complete SOC and PAI mains/reviews, exact versions, hashes, reading scopes and SOC's original frozen author/reviewer objects. SOC's published navigation changes were checked to leave the reviewed mathematical bodies unchanged. The root is an earlier author of WS and CB and a prior complete reviewer of PS; these ancestry roles are disclosed and do not count as new independent reviews. No author of a concurrent B14 line supplied a proof step before this manuscript was formed.

No mathematical program, numerical integration, graph enumeration or previous checker was executed for this proof. Its identities are analytical. The ongoing original fixed-model, pure-power, full-mesh, moment, non-Gaussian, OS and Möbius problem is unresolved.
