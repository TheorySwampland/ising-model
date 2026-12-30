# Physical FK mass and the original double-current mass separate

**Unit Ising 3.3.2. Batch 104. Formation author: /root/survey_middle. Date: 2026-10-12 UTC. Read-only source checkpoint: 070dcdf05c3784093e896738009e50a0c6670f56. The complete independent review by /root passed FM1--FM29; see [the review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-physical-fk-source-mass-separation.md).**

The parent proposed testing whether the established critical magnetic-response modulus could supply useful original cluster geometry. The author derived the size-biased lower-tail and mass-separation statements below. Parent routing and the existing reviews of their inputs provide no independent review of this manuscript.

The original non-Gaussian conformal scaling-limit problem remains open. The conclusions here concern actual critical and subcritical nearest-neighbor cubic Ising laws. They require no Binder-collapse assumption, power exponent, Coulomb branch, or selected subsequence.

The magnetic-tilt inequality is already MC9 of unit 3.3.9. The single-current augmentation, ordinary rooted FK moment inequalities, current one-visit switching, and Gaussian source envelope are also credited inputs. The additional deduction is a lower small-mass tail for the explicitly size-biased physical FK law and a vanishing ratio between its mass and the original sourced-plus-vacuum component mass in one actual joint experiment.

## 1. Finite physical laws and the credited magnetic inequality

Let H be a finite free nearest-neighbor subgraph of Z^3, with 0 <= J_e <= beta_c. Fix a nonzero source 0 <= w_x <= 1 and write

\[
 X=\sum_x w_x\sigma_x,\quad
 W=\sum_xw_x,\quad C=E_0X^2,\quad
 \lambda=C/W,\quad F_z=E_0(X\sigma_z).
 \tag{FM1}
\]

The ordinary physical zero-field FK law phi_0 has cluster weight two and edge parameter 1-exp(-2J_e). For its complete components D put S_D=sum_{x in D}w_x. Isolated vertices and coincident ordered source labels are retained.

Sample a root U independently with P(U=x)=w_x/W, and let S=S_{D(U)}. Denote this root experiment by P_w. Edwards-Sokal gives

\[
 E_{P_w}S=C/W=\lambda.
 \tag{FM2}
\]

The physical source-pair marked FK law is

\[
 Q_w^{\rm FK}(dx,dy,d\omega)
   ={w_xw_y\over C}\,
     {\bf1}_{\{x\leftrightarrow y\text{ in }\omega\}}\,
     \phi_0(d\omega).
 \tag{FM3}
\]

It is a probability law. Its ordered mark marginal is the original
pi(x,y)=w_xw_y G_H(x,y)/C. In this law the marked component's mass S satisfies

\[
 E_{Q_w^{\rm FK}}g(S)
 ={1\over C}E_{\phi_0}\sum_D S_D^2g(S_D)
 =E_{P_w}\left[{S\over\lambda}g(S)\right].
 \tag{FM4}
\]

This is the ordinary one-replica physical FK law, not the colored agreement-graph FK law of two replicas.

Let m_c(h) denote the actual homogeneous critical plus-state magnetization at dimensionless field h>0. The finite field h w has physical-edge density

\[
 {d\phi_h\over d\phi_0}
 ={ \prod_D\cosh(hS_D)\over E_0e^{hX}},
 \qquad
 M_w(h):=\partial_h\log E_0e^{hX}
       =E_{\phi_h}\sum_D S_D\tanh(hS_D).
 \tag{FM5}
\]

These are MC3--MC6. MC8--MC9 give

\[
 M_w(h)\ge E_{\phi_0}\sum_D S_D\tanh(hS_D).
 \tag{FM6}
\]

For clarity, the factor in the opening odds when an edge joins masses a,b is
cosh(h(a+b))/(cosh(ha)cosh(hb))=1+tanh(ha)tanh(hb)>=1.
The actual field FK law thus dominates its zero-field law, and
(a+b)tanh(h(a+b))>=a tanh(ha)+b tanh(hb).
These are the already proved mechanism and direction; the present argument does not freeze the clusters to obtain an upper response estimate.

GKS first increases each h w_x to h and then increases the free finite graph to the original homogeneous critical graph with plus boundary. Consequently

\[
 M_w(h)\le Wm_c(h).
\]

Combining this with FM6 and the root average yields

\[
 \boxed{\quad E_{P_w}\tanh(hS)\le m_c(h).\quad}
 \tag{FM7}
\]

No exponent for m_c is assumed.

## 2. Lower-tail and inverse-half-moment lemma

The following elementary statement isolates the deduction from FM7.

**Lemma.** Suppose T>0, E T=1, and E tanh(T)<=m with 0<m<=1. Define its size-biased probability by dQ=T dP. For every L>0,

\[
 Q(T\le L)\le {L\over\tanh L}\,m,
 \qquad
 E_Q T^{-1/2}\le\sqrt{2m}.
 \tag{FM8}
\]

**Proof.** Concavity of tanh on the positive half-line and tanh(0)=0 imply
t <= [L/tanh L]tanh t for 0<t<=L. Integration gives the first inequality.

For t>=0,

\[
 \tanh t\ge {t\over1+t}.
\]

Indeed this is equivalent to exp(2t)>=1+2t. Cauchy-Schwarz now gives

\[
 E\sqrt T
 =E\sqrt{{T\over1+T}(1+T)}
 \le \sqrt{E{T\over1+T}\,E(1+T)}
 \le\sqrt{2m}.
\]

Since E_Q T^{-1/2}=E_P sqrt T, this proves the second inequality. The argument never divides by a probability of a zero-mass marked component. In FM3 such a component cannot carry a mark. QED.

Apply this lemma with T=S/lambda, h=1/lambda, and m=m_c(1/lambda). Equations FM2, FM4 and FM7 give the finite original-law inequalities

\[
 \boxed{\quad
 Q_w^{\rm FK}(S\le L\lambda)
       \le {L\,m_c(1/\lambda)\over\tanh L},\qquad
 E_{Q_w^{\rm FK}}\sqrt{\lambda/S}
       \le \sqrt{2m_c(1/\lambda)} .
 \quad}
 \tag{FM9}
\]

The same argument at any h>0 also gives the useful unoptimized form

\[
 E_{Q_w^{\rm FK}}\sqrt{\lambda/S}
 \le\sqrt{m_c(h)\left(1+{1\over h\lambda}\right)}.
 \tag{FM10}
\]

Here C, lambda and the mark law all refer to the same finite graph.

## 3. A lower mass event in the unweighted physical FK law

Hiding the marks in FM3 gives density

\[
 \rho={1\over C}\sum_D S_D^2,\qquad E_{\phi_0}\rho=1.
\]

Conditional Jensen and the ordinary positive-source fourth-moment inequality give

\[
 E_{\phi_0}\rho^2
 \le {E_0X^4\over C^2}\le3.
 \tag{FM11}
\]

These are the elementary ordinary-FK moment bounds already present in MC12. Let S_max=max_D S_D. Since the marked component is one of these components, Cauchy-Schwarz and FM9 imply

\[
 \boxed{\quad
 \phi_0(S_{\max}>L\lambda)
 \ge {1\over3}
    \left(1-{L\,m_c(1/\lambda)\over\tanh L}\right)_+^2 .
 \quad}
 \tag{FM12}
\]

Thus the conclusion is not confined to an artificially conditioned favorable cluster. Both the size bias and its removal are explicit.

## 4. Keep the original currents and append the standard physical FK kernel

Under the original current source experiment Q_w^cur, sample the same ordered pair pi(x,y), one current n_1 with source {x} triangle {y}, and an independent vacuum current n_2. Let C_x^{12} be the complete positive-support component of x in n_1+n_2, and put

\[
 A=\sum_{z\in C_x^{12}}w_z.
 \tag{FM13}
\]

The one-visit switching identity, including x=y, is

\[
 G_H(x,y)
 P_H^{x\triangle y,\varnothing}(z\in C_x^{12})
 =G_H(x,z)G_H(z,y).
 \tag{FM14}
\]

After the original nonnegative mark and vertex sums,

\[
 \boxed{\quad
 E_{Q_w^{\rm cur}}A
 ={1\over C}\sum_z w_z F_z^2
 \le \sup_zF_z .
 \quad}
 \tag{FM15}
\]

No endpoint or current law has changed in this identity.

To the same experiment append independent Bernoulli edges zeta_e of probability 1-exp(-J_e), and define

\[
 \Omega^{\rm phys}=\operatorname{supp}n_1\cup\zeta.
 \tag{FM16}
\]

The vacuum current n_2 remains in the joint experiment and retains its original independent law. It is not used in the augmentation.

Here supp n means the edges of strictly positive integer multiplicity, including positive even counts. Parity is used only to sum the coupling weights; no parity component replaces a positive-support component.

The standard single-current coupling gives
Law(Omega^phys | x,y)=phi_0(. | x connected to y). Thus its complete marked physical FK component has exactly FM3 as its marginal law.
Zero-correlation pairs have zero original mark mass. For x=y, the source is empty and compatibility is automatic, while the marked root is retained.

One may verify the normalization directly. A closed edge in the union has current count zero and closed Bernoulli weight exp(-J). The sum of weights for an open edge with even parity is cosh J-exp(-J)=sinh J; the odd sum is also sinh J. Counting compatible parity subgraphs produces the weight
2^{k(omega)} product_{e open}(exp(2J_e)-1), restricted to component compatibility with the source. Its compatibility probability is G_H(x,y). This is the credited augmentation reconstructed in FRA13 and F4; no new coupling theorem is claimed.

In particular supp n_1 is contained in Omega^phys. There is no assertion that the support of n_1+n_2 is contained in this ordinary FK graph.

Assume in addition that the original source satisfies sup F <= K lambda for a constant K. Since lambda is a weighted average of F, K may be taken at least one. For every eta,L>0 the same actual joint law obeys

\[
 \begin{aligned}
 P(A\ge\eta S)
 &\le P(S\le L\lambda)+P(A\ge\eta L\lambda)\\
 &\le {L\,m_c(1/\lambda)\over\tanh L}
       +{K\over\eta L}.
 \end{aligned}
 \tag{FM17}
\]

For 0<eta<=1 choose L=sqrt(K/(eta m)), where m=m_c(1/lambda).
Then L>=1, and

\[
 \boxed{\quad
 P(A\ge\eta S)
 \le \min\left\{1,(1+\coth1)\sqrt{{Km\over\eta}}\right\}.
 \quad}
 \tag{FM18}
\]

This is a bound on the complete, original sourced-plus-vacuum component together with the physical FK augmentation of its sourced current. An expectation estimate for one law is not being inserted into a different marked law: both marginals were identified inside FM16.

## 5. The full critical Gaussian source, through all real scales

Return to the prescribed critical free nearest-neighbor model on Z^3 and

\[
 w_R(x)=\exp(-|x|^2/(2R^2)),\quad
 W_R=\sum_xw_R(x),\quad C_R=E_cX_R^2,\quad
 \lambda_R=C_R/W_R,\quad m_R=m_c(1/\lambda_R).
 \tag{FM19}
\]

This lambda is the magnetic normalization, not the rooted response F_R(0).

The WS Gaussian envelope, reproduced with its precise scope in the fully read LC12, gives

\[
 \sup_zF_R(z)\le F_R(0),\qquad
 F_R(0)W_{R/\sqrt2}\le C_R\le F_R(0)W_R,\qquad
 \vartheta_0:=\inf_{R\ge1}{W_{R/\sqrt2}\over W_R}>0.
 \tag{FM20}
\]

In particular sup F_R <= K lambda_R with K=1/vartheta_0, uniformly in every real R>=1. No power-law exponent or radiality of G_c is needed. The envelope uses the nonnegative covariance spectral measure and the nonnegative Gaussian Fourier multiplier.

Critical susceptibility divergence gives F_R(0) -> infinity by monotone convergence. FM20 implies lambda_R -> infinity, so critical magnetic continuity gives m_R ->0 through all real R.

The finite statements above pass to the original full Gaussian source at each fixed R before R varies. Here are the separate passages.

* For a fixed finite-support source, exhaust genuine free boxes. The source spin moments converge. The ordinary FK partition of the finite source set converges under monotone free-domain coupling; bounded source-mass functions and their marked expectations pass. Pass the finite physical field comparison for each fixed h>0 first. Then choose h=1/lambda in the resulting infinite-source inequality. No continuity interchange for a volume-dependent magnetic field is needed.
* The actual pair/vacuum critical current laws and their complete rooted records converge by the current-completion theorem F15--F23. Appending independent Bernoulli coins is a local kernel. Its FK marginal is the ordinary conditional law identified above, which can also be passed by finite path approximation and convergence of the positive pair correlation.
* Restore the fixed full summable Gaussian source by truncation. If w^B=w 1_B, then the marked-current law with w^B is exactly the original law conditioned on both marks in B. Its total-variation error is 1-C_B/C, at most (W^2-W_B^2)/c_0 after retaining one fixed nonzero source piece. This is F22's original mark-tail comparison. The independent Bernoulli kernel does not increase this error. Within the same actual graph, all source-component masses differ by at most W-W_B. The original current mean identity also passes by bounded sums. Thus the restored objects are exactly the full-source marked laws; no growing-source limit occurs during the outer-box passage.

One can first pass the continuous inverse-half-moment expression by writing it as the root-law expectation E sqrt(S/lambda), which is bounded at fixed source. The lower-tail inequality then follows directly from the lemma in the restored law, so there is no discontinuity assumption at an atom of S.

Consequently FM9, FM12, FM17 and FM18 hold for every real R. In particular

\[
 {A_R\over S_R}\longrightarrow0
 \quad\hbox{in probability under the joint experiment FM16}.
 \tag{FM21}
\]

For any fixed 0<a<1, the source-pair and unweighted physical FK consequences are

\[
 \liminf_{R\to\infty}
 Q_{w_R}^{\rm FK}\left(S_R>{a\lambda_R\over m_R}\right)
 \ge1-a,
\]

\[
 \liminf_{R\to\infty}
 \phi_c\left(S_{\max,R}>{a\lambda_R\over m_R}\right)
 \ge{(1-a)^2\over3}.
 \tag{FM22}
\]

Also Q_w(S_R<=L_R lambda_R)->0 whenever L_R -> infinity and L_R m_R ->0. This says that almost all original susceptibility weight lies on physical clusters whose source mass exceeds lambda_R by a diverging factor.

These are lower bounds at lambda_R/m_R, not a proved lower bound at sqrt(C_R). Their ratio is

\[
 {\lambda_R\over m_R\sqrt{C_R}}
 ={\sqrt{C_R/W_R^2}\over m_R}.
 \tag{FM23}
\]

The current inputs do not keep FM23 away from zero. The fourth cluster-mass identity also retains its uncompensated cluster-law variance, as MC19 already explains. Thus neither FM21 nor FM22 proves a Binder floor or a non-Gaussian scaling limit.

## 6. The exact subcritical endpoint row used by LNR

There is a second statement requiring no Gaussian source envelope. Let 0<beta<beta_c, write

\[
 \chi_\beta=\sum_yG_\beta(0,y)<\infty,\qquad
 \mu_\beta=m_c(1/\chi_\beta),
\]

and sample the original row

\[
 P_\beta^{\rm row}:
 \quad y\sim G_\beta(0,y)/\chi_\beta,\quad
 n_1\sim P_\beta^{\{0\}\triangle\{y\}},\quad
 n_2\sim P_\beta^\varnothing
 \quad\hbox{independently given y}.
 \tag{FM24}
\]

This is exactly the current-and-endpoint law inside LNR's row after dividing its endpoint sum by chi_beta. Append only the standard Bernoulli augmentation of n_1 as in FM16. Let

\[
 A_\beta=|C_0^{12}|,\qquad
 S_\beta=|K_0(\Omega^{\rm phys})|.
\]

Every component used here is finite almost surely. For the physical cluster this follows from finite susceptibility. For each fixed current source it follows from FM14 and
E|C_0^{12}| <= chi_beta/G_beta(0,y). The countable endpoint mixture preserves finiteness.

The actual ordinary FK root-size-biased marginal is

\[
 \operatorname{Law}(K_0(\Omega^{\rm phys}))
   ={\,|K_0|\,\over\chi_\beta}\phi_\beta(d\omega).
 \tag{FM25}
\]

The source sum, including y=0, proves this density exactly. Summing one-visit switching first over y and then z gives

\[
 \boxed{\quad
 P_\beta^{\rm row}(z\in C_0^{12})=G_\beta(0,z),\qquad
 E_{P_\beta^{\rm row}}A_\beta=\chi_\beta .
 \quad}
 \tag{FM26}
\]

Translation invariance enters the identity
sum_y G_beta(z,y)=chi_beta. All sums are nonnegative and finite where division occurs.

For the unweighted physical FK root cluster under phi_beta, the root version of FM7 is

\[
 E_{\phi_\beta}\tanh(h|K_0|)
 \le m_\beta(h)\le m_c(h).
 \tag{FM27}
\]

To prove it without an infinite product of cosh factors, work first in a finite free box with homogeneous field h. Conditional ghost attachment gives
E_h sigma_0=E_{\phi_h}tanh(h|K_0|).
The observable tanh(h|K_0|) increases with the physical edge configuration, so MC8's finite domination bounds it below by its zero-field expectation. Increase the box and use the bounded root-cluster function and then the homogeneous critical comparison. This yields FM27. No infinite-volume field density relative to phi_beta is asserted.

Since E_phi_beta |K_0|=chi_beta, the same lemma gives

\[
 \boxed{\quad
 P_\beta^{\rm row}(S_\beta\le L\chi_\beta)
 \le {L\mu_\beta\over\tanh L},\qquad
 E_{P_\beta^{\rm row}}\sqrt{\chi_\beta/S_\beta}
 \le\sqrt{2\mu_\beta}.
 \quad}
 \tag{FM28}
\]

The expectation now includes the actual augmentation, while A_beta remains the original current component. Combining FM26 and FM28 gives, for 0<eta<=1,

\[
 \boxed{\quad
 P_\beta^{\rm row}(A_\beta\ge\eta S_\beta)
 \le\min\{1,(1+\coth1)\sqrt{\mu_\beta/\eta}\}.
 \quad}
 \tag{FM29}
\]

As beta increases to beta_c, susceptibility divergence and critical continuity imply mu_beta ->0. Therefore A_beta/S_beta ->0 in probability along every such approach.

The infinite-row construction is obtained by fixing beta and finitely many endpoint marks first, passing the actual finite current and FK laws, and then restoring the countable mark tail using sum_y G_beta(0,y)=chi_beta. The formulas do not take full-configuration total variation over an outer-volume limit. For the original LNR schedule beta_R=beta_c-s/(6 lambda_R), fixed s>0, beta_R approaches beta_c from below because lambda_R ->infinity. Thus FM29 applies without the Coulomb branch or a nearcritical covariance-retention premise.

This theorem concerns component cardinalities in the exact LNR row. LNR's full induced-hole variance loss Delta_beta,C(w_R) is a different observable. Its surviving-pair covariance loss need not be bounded by a touch mass, so the present result provides neither a small nor a large bound for Delta and does not control the inverse-loss row J_R(s).

## 7. Research consequence and exact attribution

The positive outcome is an explicit physical FK small-mass lower-tail bound under original source weights, an inverse-half-moment bound, and an unweighted positive probability of a cluster at the stated scale. The accompanying original-model restriction is quantitative: even after the independent vacuum current is retained, its complete positive-union component has asymptotically negligible mass compared with the ordinary physical FK component obtained by augmenting the sourced current.

This supplies an actual cubic-model reason why a large ordinary FK cluster cannot be substituted for a large original two-current component. It is stronger than a bare containment-direction warning or an example on a different graph. It still leaves a possible route through the full induced-hole covariance loss, whose exterior term was not estimated here.

The source audit was bounded and does not claim repository-wide priority. The GitHub code-search connector returned no results even for common literal words, so those empty searches were not used as evidence of novelty. Navigation in the four assigned units led to the following full proofs, all at the fixed main checkpoint:

| Input | Remote Git blob | Exact use and read scope |
|---|---|---|
| 3.3.9 work/magnetic-cluster.md | 5cb7c7784b90c07984793fbbf314c85e95acd31e | Whole proof read. MC3--MC9 are the credited magnetic mechanism; MC12 the density moment ceiling; MC19 explains the remaining variance. |
| 3.3.3 work/root-mass-fk-moments-and-current-attachment.md | 9a21a9b4703d41a7cdc7432317b9fa58ca84cf5c | Whole proof read. Root-mass bias, full rooted upper moments, standard augmentation and exact attachment. It does not state FM9 or FM29. |
| 3.3.6 work/batch15-relative-deficit-capture.md | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 | Whole proof read. Critical magnetic continuity and susceptibility divergence; full Gaussian WS envelope as reproduced in LC12. No Binder estimate is needed to prove FM9--FM29. |
| 3.3.6 work/current-fk-completion.md | bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a | Whole proof read. F15--F23 actual critical current laws, complete fixed-root records and fixed summable-source mark tail. Its colored FK augmentation is not the ordinary augmentation in FM16. |
| 3.3.6 work/fk-fourth-geometry.md | ba88f645fb378c56c22c4420c8fd65858e53e2f3 | Whole proof read for comparison only. Colored-FK fourth mass and variance identity is not a premise of the new lower-tail proof. |
| 3.3.6 work/fk-source-information-sharpening.md | 5e7f1f8cc27d64d44dc77b23969946532a8b8308 | Whole proof read for comparison only. Its colored-FK likelihood ceilings are not assigned to ordinary FK; FM11 uses the separate ordinary fourth moment. |
| 3.3.2 work/exterior-field-normalizer-loss-and-subcritical-response.md | 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93 | Whole proof read; plugin checkpoint metadata re-fetched. EFNR18 one-visit switching and complete subcritical component passage. |
| 3.3.2 work/log-normalizer-inverse-deletion-loss.md | cb700ef91476b08e23c8a2c00dae50aa509c39f6 | Whole proof read; plugin checkpoint metadata re-fetched. Exact LNR row, normalization and its full-loss observable. |

The directly inspected primary critical-continuity scope is Aizenman--Duminil-Copin--Sidoravicius, author PDF https://www.unige.ch/~duminil/publi/Ising3d.pdf, Theorem 1.2, Corollaries 1.4--1.5, and the zero-positive-field limit stated in its introduction. It is credited external input; its full proof is not claimed re-audited here. The finite single-current coupling is independently normalized above and credited through FRA13/F4 and their stated primary ancestry. The ordinary fourth-moment inequality is the same finite Lebowitz input as MC11; no general higher-cumulant sign is used.

The later-unit surveyor reported no matching lower-tail/current-ratio statement in the particular .8, .9 and .10 mains they fully reviewed, while explicitly not claiming an exhaustive audit. The .6 B19 source-escape/attachment manuscript was searched and its tree-law scope inspected; it is not claimed wholly audited in this continuation and supplies no premise here.

All deductions are analytic. Tools retrieved and archived text and computed file identities only. No remote file, peer unit or GitHub Actions job was modified in this formation task. The [complete independent review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-physical-fk-source-mass-separation.md) records /root's checks of FM1--FM29 and the directly read source scopes. The author accepted that review and its editorial clarification that the LNR schedule approaches beta_c from below; every FM equation is unchanged from the reviewed freeze.

