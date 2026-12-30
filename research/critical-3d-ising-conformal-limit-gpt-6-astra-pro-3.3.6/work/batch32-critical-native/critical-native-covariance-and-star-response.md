# Critical free native kernels: window convergence and finite bond response

Unit **Ising 3.3.6**. Date: 2026-10-12 UTC. New development: **/root/noncollision_response_review** and **/root**. Root proposed the finite-inner-window mean squeeze and bounded-tilt passage; the continuation author developed and checked the complete arguments below. This is an author manuscript awaiting a fresh complete nonauthor review. It is not a review of NQ, GS, any contributor, or an earlier source. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Result, actual law and source boundary

The finite NQ manuscript proves native-kernel inequalities under two independent finite free Ising replicas. Its explicit limitation is that a nonlocal native kernel cannot be passed to critical volume by overlap-cylinder convergence alone. The existing GS theorem supplies the missing identification: at the original critical zero-field free law, both complete conditional sectors are their canonical free states at doubled coupling and are conditionally independent. GS proves this by all finite monomials, the actual typed-blue boundary coupling and nonpercolation; it does not assume uniqueness of an arbitrary doubled-coupling model. [GS, Section 2; GSR, Section 2]

This manuscript uses that precise identification to prove a finite-inner-window \(L^1\) approximation, convergence of joint native-kernel moments, the critical one-half covariance-matrix ceiling, common-root association and a finite-star comparison of fixed old kernels under the actual independently tilted replica laws. It also retains the true separating-pair hypothesis and fixed summable-source tails. It does not obtain a macroscopic positive response or a growing-scale rate.

Write \(\Lambda_n=[-n,n]^3\cap\mathbb Z^3\), with integer \(n\), and let
\[
 J^*_e=\beta_c\quad\hbox{on nearest-neighbor bonds},\qquad
 \mu_n^0=\mu_{\Lambda_n,J^*}^{\mathrm f},\qquad
 \mu^0=\mu_{\mathbb Z^3,\beta_c}^{\mathrm f}.
 \tag{CN1}
\]
The original law is \(\mu^0\), not a plus state, a source-current law or an endpoint-biased law. Its prescribed free-box cylinder limit is retained. Two replicas are always independent samples from the same specified single-replica law.

A useful auxiliary class consists of **finite bond perturbations of this original state**. Let \(\theta\) have finite support on unordered distinct-vertex pairs. Put \(J^\theta=J^*+\theta\), where a non-nearest-neighbor pair has original strength zero, and require every \(J^\theta_e\ge0\). Thus a finite added bond is allowed; no self-interaction is used. All strengths are finite. Define
\[
 H_\theta(\sigma)=\sum_e\theta_e\sigma_e,\quad
 b_\theta=\sum_e|\theta_e|<\infty,\quad
 Z_\theta=\mu^0(e^{H_\theta}),\quad
 d\mu^\theta=Z_\theta^{-1}e^{H_\theta}\,d\mu^0 .
 \tag{CN2}
\]
The finite models use the same fixed perturbation once the box contains its endpoints. They obey the exact analogous tilt of \(\mu_n^0\). Bounded local cylinder convergence proves \(\mu_n^\theta\to\mu^\theta\) on every cylinder. The limit is therefore the canonical free state for the finitely perturbed interactions. No new state-selection or uniqueness assertion is needed.

Let \(P^\theta=\mu^\theta\otimes\mu^\theta\), let \(\eta_x=\sigma_x\sigma'_x\), let \(A(\eta)=\{x:\eta_x=+1\}\), and let \(\rho^\theta\) be the overlap law. Use \(P_n^\theta,\rho_n^\theta\) for the actual finite products and overlaps. The two original normalizers remain separate factors:
\[
 \frac{dP^\theta}{dP^0}
 =\frac{e^{H_\theta(\sigma)+H_\theta(\sigma')}}{Z_\theta^2},
 \qquad e^{-4b_\theta}\le\frac{dP^\theta}{dP^0}
                         \le e^{4b_\theta}.
 \tag{CN3}
\]
The same bounds hold in every sufficiently large finite box. Projecting to \(\eta\) preserves these bounds. They are fixed-perturbation bounds, not uniform estimates for a diverging perturbation budget.

For a finite set \(S\), \(\sigma_S=\prod_{x\in S}\sigma_x\), \(g_S^\theta=\mu^\theta(\sigma_S)\), and \(g_\varnothing^\theta=1\). Repeated marks are reduced by symmetric difference. All main covariance statements concern even \(S\), including the empty set.

## 2. Canonical native sectors and their actual identification

For each deterministic \(B\subseteq\mathbb Z^3\), let \(\nu_B^{\theta,\mathrm f}\) be the canonical free state on the induced \(B\) graph at strengths \(2J^\theta\). It is defined by increasing finite induced boxes. Finite GKS makes each even moment increase, odd moments are zero by free spin-flip symmetry, and finite-dimensional probability limits are consistent. Thus this construction defines a probability state for every \(B\), even if other Gibbs states exist on that \(B\). Empty domains have their unique empty configuration and empty moment one.

For fixed \(\eta\), set
\[
 \Gamma_\eta^\theta
   =\nu_{A(\eta)}^{\theta,\mathrm f}
       \otimes\nu_{A(\eta)^c}^{\theta,\mathrm f},
 \qquad
 K_S^\theta(\eta)=\Gamma_\eta^\theta(\sigma_S).
 \tag{CN4}
\]
The two factors occupy disjoint vertex sets. This is a law of the first replica; the second replica is then \(\sigma'=\eta\sigma\), not a conditionally independent additional draw.

**Lemma 1 (actual critical and finitely tilted conditional law).** Under \(P^\theta\), the conditional law of \(\sigma\) given the complete \(\eta\) is \(\Gamma_\eta^\theta\). Consequently
\[
 E_{\rho^\theta}K_S^\theta=g_S^\theta,\qquad
 0\le K_S^\theta\le1,\qquad
 K_S^\theta(-\eta)=K_S^\theta(\eta),\qquad
 \eta_S K_S^\theta=K_S^\theta .
 \tag{CN5}
\]

**Proof.** At \(\theta=0\), GS uses \(D=\{(\sigma-\sigma')/2\ne0\}=A^c\). Its full zero-field \(q\) law given \(D,t\) is the free \(2\beta_c\) law on \(D\); the zero-field replica flip identifies the complementary \(t\) sector and proves independence conditional on \(D\). Since \(\sigma=q+t\), this is exactly CN4 conditional on the full \(\eta\). The all-monomial statement in GS main LF94–105, checked in GSR LF58–66, is essential: a two-point or source-variance identity alone would not suffice.

For a general fixed finite \(\theta\), conditional on \(\eta\) the numerator in CN3 is
\[
 e^{H_\theta(\sigma)+H_\theta(\eta\sigma)}
 =\exp\!\left(2\!\!\sum_{\substack{e=uv\\\eta_u=\eta_v}}
                          \theta_e\sigma_u\sigma_v\right).
 \tag{CN6}
\]
It is a bounded positive finite interaction tilt and factors between \(A\) and \(A^c\). For every deterministic \(B\), tilting \(\nu_B^{0,\mathrm f}\) by \(e^{2\sum_{e\subset B}\theta_e\sigma_e}\), with its own expectation as denominator, gives \(\nu_B^{\theta,\mathrm f}\). Indeed the identity holds in every finite induced box containing all perturbation endpoints; its numerator and positive denominator are bounded local spin functions, so free-domain cylinder convergence passes the identity. This argument also covers negative \(\theta_e\) provided the final strengths remain nonnegative. It does not invoke uniqueness.

Thus conditional change of measure in CN3 gives the two factors in CN4. The original GS exceptional set remains null under each \(\rho^\theta\) by equivalence in CN3. These are probability-state transforms, not quotients of infinite unnormalized partitions.

Every fixed even conditional moment is nonnegative and at most one by free GKS. Sector exchange gives reversal invariance. If \(\eta_S=-1\), the minus sector has an odd number of \(S\) marks, so its free factor is zero. This proves the last identity, including repeated marks after symmetric-difference reduction; the empty-set case is the constant one. Taking the actual conditional expectation proves the mean identity. **End of proof.**

All finite-volume versions of CN4–CN5 follow by the exact duplicate-spin substitution. In a finite vertex set \(V\), normalized spin partitions give
\[
 \rho_{V,J}(\eta)
 =\frac{2^{-|V|}Z_{A\cap V}(2J)Z_{V\setminus A}(2J)}
        {Z_V(J)^2}.
 \tag{CN7}
\]
This is NQ3's original normalization. It is not a current, FK-root, selected-pool or source-pair probability.

There are canonical measurable versions of all kernels in CN4: for a fixed finite marked set, each finite induced-window kernel is a cylinder function of \(\eta\), and the free exhaustion gives its pointwise limit. There are only countably many finite marked sets. The corresponding conditional identities can therefore be imposed on one common full-measure set. The deterministic free kernels themselves remain defined on every allocation, with no typical-domain uniqueness assumption.

## 3. The finite-inner-window mean squeeze

For \(S\subseteq\Lambda_L\), let \(K_{S,L}^\theta(\eta)\) be CN4 with both sectors restricted to \(\Lambda_L\). Its prescribed strengths remain \(2J^\theta\). It is a function of \(\eta_{\Lambda_L}\). At fixed allocation and fixed \(S\),
\[
 0\le K_{S,L}^\theta
       \le K_{S,n}^\theta\le1\quad(n\ge L),\qquad
 K_{S,L}^\theta\uparrow K_S^\theta\quad(L\to\infty).
 \tag{CN8}
\]
If a sector has odd \(S\) parity, all these kernels are zero. Otherwise both free even-sector moments increase by GKS, so their nonnegative product increases. This is monotonicity in the **window**, with the marks and their sector memberships fixed; it does not assert that every even-set \(K_S\) increases when allocation memberships change.

**Theorem 1 (window approximation and joint moment passage).** Define
\[
 d_S^\theta(L)=E_{\rho^\theta}(K_S^\theta-K_{S,L}^\theta)
             =g_S^\theta-E_{\rho^\theta}K_{S,L}^\theta.
\]
Then \(d_S^\theta(L)\downarrow0\), and for each fixed \(L\) containing \(S\),
\[
 \begin{split}
 E_{\rho_n^\theta}(K_{S,n}^\theta-K_{S,L}^\theta)
   &=g_{S,n}^\theta-E_{\rho_n^\theta}K_{S,L}^\theta,\\
 \lim_{n\to\infty}
 E_{\rho_n^\theta}(K_{S,n}^\theta-K_{S,L}^\theta)
   &=d_S^\theta(L).
 \end{split}
 \tag{CN9}
\]
In particular, the outer-volume limsup of the nonnegative window error tends to zero as \(L\to\infty\).

**Proof.** The finite equality is the actual finite conditional mean in CN7. At fixed \(L\), \(K_{S,L}^\theta\) is a bounded cylinder, so its expectation converges under the actual \(\rho_n^\theta\). The finite original spin moment converges to \(g_S^\theta\). Lemma 1 identifies the resulting difference with the nonnegative critical error. CN8 and bounded convergence send that error to zero. This is the root-supplied mean squeeze, now with the complete GS conditional-state premise paid. **End of proof.**

For a finite list \(S_1,\ldots,S_m\), let \(\mathbf K_n=(K_{S_a,n}^\theta)_a\), \(\mathbf K_L=(K_{S_a,L}^\theta)_a\), \(\mathbf K=(K_{S_a}^\theta)_a\). If \(H\) is any bounded cylinder function of the two original spin configurations and \(\Phi\) is Lipschitz on \([0,1]^m\) for the sum metric, then
\[
 \begin{split}
 &\left|E_{P_n^\theta}[H\Phi(\mathbf K_n)]
             -E_{P^\theta}[H\Phi(\mathbf K)]\right|\\
 &\quad\le
 \|H\|_\infty\operatorname{Lip}(\Phi)
 \sum_a\!\left[
 E_{\rho_n^\theta}(K_{S_a,n}^\theta-K_{S_a,L}^\theta)
       +d_{S_a}^\theta(L)\right]\\
 &\qquad+
 \left|E_{P_n^\theta}[H\Phi(\mathbf K_L)]
             -E_{P^\theta}[H\Phi(\mathbf K_L)]\right|.
 \end{split}
 \tag{CN10}
\]
The last line is an ordinary fixed-cylinder difference. First take \(n\to\infty\), then \(L\to\infty\). This proves convergence of every mixed native-vector moment, also with a bounded original-spin cylinder multiplier.

The same conclusion holds for continuous \(\Phi\): it is uniformly continuous on the compact cube; on the event that the sum of coordinate window errors is at most \(\varepsilon\), use its modulus of continuity, and on the complement use \(2\|\Phi\|_\infty\) times Markov's inequality. CN9 then gives the same order of limits. Products of coordinate powers are bounded continuous functions, so all fixed finite joint moments follow.

One may enumerate all even marked sets and all spin coordinates. Finite-coordinate convergence just proved yields joint weak convergence on the corresponding compact countable product: continuous functions there are uniformly approximated by finite-coordinate continuous functions. If an embedding of finite configurations is desired, assign arbitrary deterministic values outside \(\Lambda_n\) and arbitrary bounded values to not-yet-defined marked kernels; every fixed coordinate is eventually physical and the limiting statement is independent of these choices. No full-configuration total variation or convergence against every discontinuous native-vector test is asserted. CN9 is an \(L^1\) **window approximation within each actual law**, not an unexplained \(L^1\) comparison between variables living on different probability spaces.

### 3.1 Finite pins and strict nondegeneracy

All fixed finite overlap patterns have positive limiting probability. To see this directly, put
\[
 M_x^\theta=\sum_yJ_{xy}^\theta<\infty,\qquad
 a_x^\theta=(1+e^{2M_x^\theta})^{-1}>0 .
 \tag{CN11}
\]
In every large finite box, either sign at \(x\), conditional on all other spins, has probability at least \(a_x^\theta\). Conditional averaging and a finite chain rule give the same product lower bound for each prescribed finite spin pattern. For an overlap pattern \(\varepsilon_F\), impose \(\sigma_F=+1\) and \(\sigma'_F=\varepsilon_F\), obtaining probability at least \(\prod_{x\in F}(a_x^\theta)^2>0\). This persists in the cylinder limit. The empty pattern has probability one.

Thus CN10 can be conditioned on any fixed finite membership pattern by inserting its indicator and dividing by a probability tending to a strictly positive number. No bound uniform in a growing pin set is implied. For \(i\ne j\), the same one-site estimate gives
\[
 0\le g_{ij}^\theta\le 1-2a_i^\theta
       =\tanh M_i^\theta<1 .
 \tag{CN12}
\]
It pays every denominator \(1\pm(g_{ij}^\theta)^2\) used below. Zero correlations and isolated vertices are allowed.

### 3.2 Old kernels under a different actual finite tilt

Let \(\theta^0,\theta^1\) be two admissible finite perturbations, \(b_{01}=\sum_e|\theta_e^1-\theta_e^0|\), and keep \(K^{\theta^0}\) fixed. The actual product density between these laws is bounded by \(e^{4b_{01}}\), both in finite volume and at the limit. Hence
\[
 \begin{split}
 E_{\rho_n^{\theta^1}}
   (K_{S,n}^{\theta^0}-K_{S,L}^{\theta^0})
 &\le e^{4b_{01}}
      E_{\rho_n^{\theta^0}}
   (K_{S,n}^{\theta^0}-K_{S,L}^{\theta^0}),\\
 E_{\rho^{\theta^1}}
   (K_S^{\theta^0}-K_{S,L}^{\theta^0})
 &\le e^{4b_{01}}d_S^{\theta^0}(L).
 \end{split}
 \tag{CN13}
\]
The kernels in each difference are nonnegative-ordered by CN8. Fixed-window cylinder convergence under \(\theta^1\), CN9 under \(\theta^0\), and CN13 prove joint continuous-test and moment convergence of the **old finite kernels under the new actual law** to the old infinite kernels under that new law. An old kernel is not identified with the new law's conditional spin mean. This is the bounded-tilt passage proposed by root, with its actual cost retained.

## 4. Increasing tests and the complete pinned allocation law

The passage of order statements requires more than silently applying bounded convergence to a discontinuous increasing function at an atom. The following elementary closure lemma handles that issue.

**Lemma 2 (bounded Borel increasing tests).** On a finite or countable cube \(\mathcal X=[0,1]^I\), or \(\{-1,+1\}^I\), with coordinate order and compact product topology, every bounded Borel increasing function can be approximated in \(L^1(\lambda)\) by uniformly bounded continuous increasing functions, for any prescribed finite Borel measure \(\lambda\).

**Proof.** For an upper Borel set \(U\), inner regularity gives a compact \(K\subseteq U\) with \(\lambda(U\setminus K)\) arbitrarily small. Its upward closure \(C=\{x:\exists k\in K,\ k\le x\}\) is compact, because the order relation is closed and both coordinate cubes are compact. Moreover \(K\subseteq C\subseteq U\). If \(K\) is empty, use zero.

Choose a summable positive weighted coordinate metric \(d\). Distance to the closed upper set \(C\) is nonincreasing in the coordinate order: for \(x\le y\) and \(z\in C\), \(z\vee y\in C\) and \(d(y,z\vee y)\le d(x,z)\). Thus \((1-n\,d(x,C))_+\) is continuous increasing, belongs to \([0,1]\), and decreases to \(1_C\). It approximates \(1_U\) in \(L^1(\lambda)\) after the compact inner approximation. Finally, uniformly approximate a bounded nonnegative increasing function by a finite positive sum of indicators of its upper level sets, and apply these constructions to the finitely many sets. A constant shift handles signed functions. The approximants can be kept within the original finite range. **End of proof.**

Consequently association is closed under weak convergence of probability measures on these cubes: first pass the inequality for bounded continuous increasing \(f,g\), then approximate both in \(L^1\) under the limiting law, retaining uniform bounds to pass their product. Stochastic comparison is likewise closed for all bounded Borel increasing tests; use the common finite reference measure \(\lambda=\nu_0+\nu_1\) for the two limiting laws.

We also record precisely the finite allocation input. For finite nonnegative strengths, normalized free partitions satisfy
\[
 Z_BZ_C\le Z_{B\cup C}Z_{B\cap C}.
 \tag{CN14}
\]
The finite proof in NQ Section 2 writes \(M=B\cap C,\ X=B\setminus C,\ Y=C\setminus B\), interpolates the \(M\!-\!Y\) and \(X\!-\!Y\) edges in \(MXY\), and the \(M\!-\!Y\) edges in \(MY\), from zero to full strength. The logarithmic ratio starts at zero. Its derivative is a sum of nonnegative strengths times either a nonnegative spin-pair mean, or a larger-domain minus smaller-domain pair mean, nonnegative by finite GKS after adding isolated \(X\) and turning on its interactions. The normalized powers of two cancel by cardinality additivity. This proves CN14, including empty sets and zero strengths.

Apply CN14 also to complements. The weight \(Z_A(2J)Z_{A^c}(2J)\) in CN7 is log-supermodular. Restricting to any finite membership-pinned Boolean interval preserves that property, so the finite FKG lattice theorem gives association there. This is the specific finite ingredient credited to WB through NQ; no blue-edge association after arbitrary closed observations is assumed.

For each fixed finite pin pattern, cylinder convergence and CN11 give weak convergence of the actual pinned \(\rho_n^\theta\) to the pinned \(\rho^\theta\). Extend outside-box bits deterministically only for this compact-product statement. The finite laws remain associated with those constants adjoined. Lemma 2 therefore proves:

**The actual infinite overlap law, and every fixed finite membership-pinned posterior, are associated for all bounded Borel increasing functions of the entire allocation.** This does not assert that arbitrary native even-set kernels are increasing allocation functions.

## 5. Common-root native association at the critical law

**Theorem 2 (whole common-root row).** Fix \(i\in\mathbb Z^3\). Under each \(\rho^\theta\), the countable vector \((K_{ij}^\theta:j\ne i)\) is associated. Every two bounded Borel increasing functions of that whole vector have nonnegative covariance.

**Proof.** Zero-field global reversal of the second original replica sends \(\eta\) to \(-\eta\), preserves its actual law, and exchanges the two events \(\eta_i=\pm1\). Both have probability one half. Each native row coordinate is invariant under this reversal. The entire row consequently has the same law without conditioning as it does conditional on \(\eta_i=+1\).

On this pinned space \(A\) contains \(i\). The pair kernel is zero if \(j\notin A\), and otherwise is the free correlation in the induced \(A\) graph at \(2J^\theta\). It is nonnegative; insertion of \(j\) cannot decrease it, and subsequent domain enlargement cannot decrease it. The last assertion follows first by finite GKS and then by free exhaustion on every deterministic pair of nested domains. Thus the whole row is an increasing measurable function of the pinned allocation. Its compositions with bounded Borel increasing tests remain increasing. Section 4 applies. **End of proof.**

The same proof works for any fixed old native row \(K_{ij}^{\vartheta}\) under a possibly different actual \(\rho^\theta\), with \(\vartheta\) another admissible finite perturbation; it also works for a joint finite or countable collection of such rows with the same root. This is an association assertion about fixed functions. Only the row with the current \(\theta\) is that law's conditional spin mean.

For a fixed finite nonempty anchor set \(R\), the family of native pairs having at least one endpoint in \(R\) is associated **conditional on all \(\eta_r,\ r\in R,\) agreeing**. Reversal identifies this invariant-vector law with the all-plus membership-pinned law; CN11 pays its positive probability. The conditioning is not removed for several anchors, and no infinite zero-probability pin event is used.

These are the finite NQ common-root and fixed-kernel order mechanisms extended to the actual critical law. They do not prove association of the entire unpinned array of disjoint-pair kernels.

## 6. The actual even-set covariance ceiling and residual

**Theorem 3 (critical replica-average ceiling).** For a finite list of even sets \(S_1,\ldots,S_m\), let \(C_{\rm orig}^\theta\) be the covariance matrix of \((\sigma_{S_a})_a\) under \(\mu^\theta\), and \(C_{\rm nat}^\theta\) that of \((K_{S_a}^\theta)_a\) under \(\rho^\theta\). Then
\[
 0\preceq C_{\rm nat}^\theta
       \preceq\tfrac12 C_{\rm orig}^\theta,\qquad
 \tfrac12 C_{\rm orig}^\theta=C_{\rm nat}^\theta+\mathcal R^\theta,
 \tag{CN15}
\]
where \(\mathcal R^\theta\) is both positive semidefinite and entrywise nonnegative.

**Proof.** Let \(Y_S=(\sigma_S+\sigma'_S)/2\). Independence of the actual original replicas gives
\(\operatorname{Cov}(Y_S,Y_T)=\operatorname{Cov}_{\mu^\theta}(\sigma_S,\sigma_T)/2\).
Conditional on \(\eta\), \(Y_S=1_{\{\eta_S=+1\}}\sigma_S\); CN5 gives \(E(Y_S\mid\eta)=K_S^\theta\). Total covariance therefore gives CN15 with
\[
 \mathcal R_{S,T}^\theta
 =E_{\rho^\theta}\!\left[
   1_{\{\eta_S=\eta_T=+1\}}
   \operatorname{Cov}_{\Gamma_\eta^\theta}(\sigma_S,\sigma_T)
                  \right].
 \tag{CN16}
\]
As the mean conditional covariance matrix of the vector \(Y\), \(\mathcal R^\theta\) is positive semidefinite. Each displayed conditional spin covariance is nonnegative: finite GKS passes to the specified free native state through its finite-dimensional moments. The indicator is nonnegative. This proves entrywise positivity as well. The native matrix itself is a covariance matrix. **End of proof.**

This is a direct critical-law proof of NQ's replica-average argument, and CN9–CN10 separately justify passing its full finite covariance matrix to the same object. It does not assume conditional independence of the two original replicas after revealing \(\eta\).

In particular,
\[
 \operatorname{Cov}_{\rho^\theta}(K_S^\theta,K_T^\theta)
 \le \tfrac12\bigl(g_{S\triangle T}^\theta
                         -g_S^\theta g_T^\theta\bigr).
 \tag{CN17}
\]
The positive-semidefinite lower bound in CN15 is not entrywise nonnegativity of native covariance. Empty sets give constant rows and zero covariances; repeated marked sets cause no difficulty.

For four distinct marks \(i,j,k,l\), put \(\Omega_0=\{\eta_i=\eta_j=\eta_k=\eta_l\}\). If \(\eta_i=\eta_j=-\eta_k=-\eta_l\), the two pair monomials lie in independent native sectors and their conditional covariance is zero. Thus CN16 becomes the exact retained remainder
\[
 \operatorname{Cov}_{\rho^\theta}(K_{ij}^\theta,K_{kl}^\theta)
 =\tfrac12(g_{ijkl}^\theta-g_{ij}^\theta g_{kl}^\theta)
  -E_{\rho^\theta}\!\left[
       1_{\Omega_0}
       \operatorname{Cov}_{\Gamma_\eta^\theta}
                 (\sigma_i\sigma_j,\sigma_k\sigma_l)\right].
 \tag{CN18}
\]
This extends NQ25 as an identity. The last expectation is nonnegative; its required upper comparison for a general disjoint-pair sign remains unpaid.

## 7. Quantitative common-root bounds and genuine separators

Let \(T=\{u,v\}\), \(u\ne v\), and \(S\) be any fixed even set. Suppress \(\theta\) temporarily and put
\[
 r=g_T,\quad s=g_S,\quad h=g_{S\triangle T},\quad
 D=h-rs\ge0,\quad W=\eta_u\eta_v,\quad p=(1+r^2)/2.
\]
Original replica independence and CN5 give
\[
 P(W=+1)=p,\quad E(K_SW)=rh,\quad
 E(K_S\mid W=\pm1)=\frac{s\pm rh}{1\pm r^2},\quad
 E(K_T\mid W=+1)=\frac{2r}{1+r^2},\quad
 K_T=0\text{ on }W=-1.
 \tag{CN19}
\]
CN12 pays the denominators. For example,
\(E(K_SW)=E(\sigma_S\eta_T)
 =E(\sigma_{S\triangle T})E(\sigma'_T)=hr\);
no native-domain mean is substituted for an original spin mean.

Total covariance over these two strata yields the exact NQ pinning identity at the critical law:
\[
 \operatorname{Cov}_{\rho}(K_T,K_S)
 =\frac{1+r^2}{2}\operatorname{Cov}_{\rho}(K_T,K_S\mid W=+1)
       +\frac{r^2}{1+r^2}D .
 \tag{CN20}
\]
The negative stratum contributes zero within-stratum covariance. The difference of the two conditional means of \(K_S\) is \(2rD/(1-r^4)\); inserting it into the between-stratum term proves the second coefficient. The identity includes \(r=0\).

For distinct \(i,j\) and \(k\ne i\), allowing \(k=j\), the two positive-stratum kernels are increasing under the equivalent pins \(\eta_i=\eta_j=+1\). Section 4 gives their nonnegative conditional covariance. Interchanging \(j,k\) and using CN17 proves
\[
 \begin{split}
 &\max\!\left\{\frac{(g_{ij}^\theta)^2}{1+(g_{ij}^\theta)^2},
                 \frac{(g_{ik}^\theta)^2}{1+(g_{ik}^\theta)^2}\right\}
   (g_{jk}^\theta-g_{ij}^\theta g_{ik}^\theta)\\
 &\qquad\le
   \operatorname{Cov}_{\rho^\theta}(K_{ij}^\theta,K_{ik}^\theta)
   \le\tfrac12(g_{jk}^\theta-g_{ij}^\theta g_{ik}^\theta).
 \end{split}
 \tag{CN21}
\]
For \(k=j\), this includes the variance lower bound
\((g_{ij}^\theta)^2[1-(g_{ij}^\theta)^2]/[1+(g_{ij}^\theta)^2]\).
The diagonal convention \(K_{ii}=1\) gives zero covariance and is handled separately. The coefficients depend on the original fixed-mark correlations; they provide no positive macroscopic uniform constant.

A separating-pair extension also remains valid **with its exact hypothesis**. Let \(G_+^\theta\) contain precisely the positive-strength bonds. Suppose every connected component of \(G_+^\theta\setminus T\) contains at most one \(S\) mark. Under pins \(\eta_u=\eta_v=+1\), if an \(S\) mark is absent from \(A\), its minus-sector connected component contains exactly one \(S\) mark. The canonical free law factors across its connected components and has zero odd moments on each, including infinite components, because it is the free exhaustion. Hence \(K_S=0\). If all \(S\) marks lie in \(A\), \(K_S\) is its nonnegative free even moment and increases with the domain. Therefore \(K_S\) is increasing on this pinned allocation space, and CN20 proves
\[
 \frac{(g_T^\theta)^2}{1+(g_T^\theta)^2}
       \operatorname{Cov}_{\mu^\theta}(\sigma_T,\sigma_S)
 \le \operatorname{Cov}_{\rho^\theta}(K_T^\theta,K_S^\theta)
 \le \tfrac12\operatorname{Cov}_{\mu^\theta}(\sigma_T,\sigma_S).
 \tag{CN22}
\]
Equivalently, the same hypothesis holds in every finite induced box, so CN9–CN10 pass the finite NQ separator inequality directly. No hypothesis on a separator selected from a sampled native configuration replaces the stated original positive-strength graph condition.

For the unperturbed ordinary \(\mathbb Z^3\), deleting two vertices leaves the graph connected. A direct argument puts the removed and queried vertices strictly inside a large cube: from any surviving vertex the six coordinate rays have disjoint interiors, so at most two hit removed vertices; an unblocked ray reaches the connected outer cube boundary, which contains neither removed vertex. Two surviving vertices can therefore connect through that boundary. Consequently the separator hypothesis fails for two disjoint pairs of distinct marks in the original cubic lattice. CN22 adds no disjoint-pair separator lower bound there; CN21's genuine common-root cases remain valid.

## 8. Finite star strengthening under the actual tilted laws

**Theorem 4 (fixed old observables, full critical star comparison).** Let \(\theta^0,\theta^1\) be admissible finite perturbations with \(J^{\theta^1}\ge J^{\theta^0}\), differing only on finitely many bonds incident to a fixed root \(i\). If \(F(\eta)\) is bounded Borel, invariant under global \(\eta\) reversal, and increasing as a function of \(A\) on \(\eta_i=+1\), then
\[
 E_{\rho^{\theta^1}}F\ge E_{\rho^{\theta^0}}F .
 \tag{CN23}
\]
In particular this compares every bounded Borel increasing function of the **old** countable row \((K_{ij}^{\theta^0})_{j\ne i}\), kept fixed under both actual laws.

**Proof.** Consider one step of size \(\delta\ge0\) on \(T=\{i,j\}\). The new single-replica law is exactly
\[
 d\mu^{\rm new}
 =\frac{e^{\delta\sigma_T}}
        {\mu^{\rm old}(e^{\delta\sigma_T})}\,d\mu^{\rm old};
 \qquad
 P^{\rm new}=\mu^{\rm new}\otimes\mu^{\rm new}.
 \tag{CN24}
\]
Conditional expectation of this product density given \(\eta\), using Lemma 1 for the current old law, gives a density proportional to
\[
 R_\delta(A)=
 \begin{cases}
 1,&j\notin A,\\
 \cosh(2\delta)+\sinh(2\delta)
       \nu_A^{{\rm old},\mathrm f}(\sigma_i\sigma_j),&j\in A,
 \end{cases}
 \quad\text{on }\eta_i=+1.
 \tag{CN25}
\]
The unconditional normalizer is the square
\([\mu^{\rm old}(e^{\delta\sigma_T})]^2\); conditioning on \(\eta_i=+1\) gives the same normalized ratio because that event has probability one half under both laws. Alternatively divide CN25 by its expectation under the old pinned law.

This is an actual finite interaction tilt of the already identified free sector, not a formal infinite partition ratio. Its two branches satisfy \(1\le R_\delta\le e^{2\delta}\). Domain GKS makes the second branch increasing; inserting \(j\) changes the first branch to a value at least one. Thus \(R_\delta\) is a bounded Borel increasing allocation function. The full pinned association from Section 4 gives \(\operatorname{Cov}(F,R_\delta)\ge0\), and division by \(E R_\delta>0\) proves the pinned comparison. Reversal invariance identifies the pinned and unconditioned expectations. Compose the finitely many bond increases, leaving \(F\) fixed at every step. **End of proof.**

For the old-row specialization, CN13 provides an additional direct passage of the finite NQ star theorem: old finite native vectors converge under both the old and the new actual laws; first pass every bounded continuous increasing row test, then use Lemma 2 with the sum of the two limiting row distributions. This pays possible atoms and keeps the old kernel fixed. No uniqueness of a newly perturbed \(2\beta_c\) domain model has entered either argument.

The theorem allows zero initial strengths and finite added star bonds. Zero increments give equality. It does not allow an infinite strengthening sequence, an unbounded accumulated tilt, arbitrary changes away from the common root, or a new conditional physical law under the name of an old kernel.

### 8.1 Exact derivative and one-bond increment

For any fixed bounded Borel function \(F(\eta)\), the bounded local density in CN24 can be differentiated on each compact interval of finite bond strengths. Conditional expectation gives the exact response
\[
 \frac{d}{ds}E_{\rho^{\theta+s1_T}}F
   =2\operatorname{Cov}_{\rho^{\theta+s1_T}}
                 (F,K_T^{\theta+s1_T}).
 \tag{CN26}
\]
The derivative at a zero allowed strength is one-sided. The kernel on the right belongs to the current law; \(F\) remains fixed. Differentiating a quantity whose observable itself changes with \(s\) would require its separate derivative and is not asserted here.

With a fixed base \(\theta\), set \(t=\tanh\delta\in[0,1)\), keep \(K_S^\theta\) fixed, and tilt each independent replica by \(1+t\sigma_T\). The single and pair normalizers are \(1+t g_T^\theta\) and \((1+t g_T^\theta)^2\). The two linear terms use \(E(\sigma_T\mid\eta)=E(\sigma'_T\mid\eta)=K_T^\theta\); the quadratic term uses \(E(K_S^\theta\eta_T)=g_T^\theta g_{S\triangle T}^\theta\). Subtracting the old mean gives
\[
 E_{\rho^{\theta+\delta1_T}}K_S^\theta
       -E_{\rho^\theta}K_S^\theta
 =\frac{2t\,\operatorname{Cov}_{\rho^\theta}(K_S^\theta,K_T^\theta)
       +t^2g_T^\theta
          \operatorname{Cov}_{\mu^\theta}(\sigma_S,\sigma_T)}
       {(1+t g_T^\theta)^2}.
 \tag{CN27}
\]
This is NQ30's single-multiplier identity in the actual critical law, with its original source credit retained. The denominator is positive, including \(g_T=0\) and \(t=0\). CN21 or a genuinely applicable CN22 gives a nonnegative increment for those classes. General nonseparating disjoint pairs still require the missing native covariance comparison. If repeated bond endpoints were collapsed to an empty set, the proposed tilt would be constant and the increment zero; the distinct-endpoint interaction setup already excludes that vacuous case.

## 9. Countable sums, full fixed Gaussian probes and limit order

No source or source prior was needed to construct CN4–CN27. For a fixed absolutely summable list of coefficients \(c_a\) and finite even sets \(S_a\), define
\[
 U(\sigma)=\sum_a c_a\sigma_{S_a},\qquad
 K_U^\theta(\eta)=\sum_a c_aK_{S_a}^\theta(\eta).
 \tag{CN28}
\]
Both sums converge uniformly and absolutely, with deterministic bound \(\sum_a|c_a|\). Conditional expectation commutes with them, so \(K_U^\theta=E(U\mid\eta)\). Finite-list truncation passes joint moments and CN15 to any fixed finite collection of such \(U\)'s. In particular
\[
 \operatorname{Var}_{\rho^\theta}K_U^\theta
       \le\tfrac12\operatorname{Var}_{\mu^\theta}U.
 \tag{CN29}
\]
The matrix positive-semidefinite comparison permits signed coefficients. The entrywise nonnegative residual for two such sums is preserved when both coefficient lists are nonnegative; no general signed-coefficient entrywise assertion is made.

For the prescribed full Gaussian \(w_R(x)=e^{-|x|_2^2/(2R^2)}\) at any **fixed real** \(R\ge1\), \(W_R=\sum_xw_R(x)<\infty\). The bounded probe \(X_R^2=(\sum_xw_R(x)\sigma_x)^2\) is CN28 with all ordered pairs retained:
\[
 K_{X_R^2}^\theta
   =\sum_{x,y}w_R(x)w_R(y)K_{xy}^\theta,\qquad K_{xx}^\theta=1 .
 \tag{CN30}
\]
It is the conditional second moment under the actual original pair law, not a newly normalized source-current probability. Coincident physical indices remain in the sum.

If \(X_{R,m}=\sum_{x\in\Lambda_m}w_R(x)\sigma_x\) and \(W_{R,\rm tail}(m)=\sum_{x\notin\Lambda_m}w_R(x)\), then
\[
 \|X_R^2-X_{R,m}^2\|_\infty
 \le 2W_R W_{R,\rm tail}(m)\longrightarrow0.
 \tag{CN31}
\]
The corresponding conditional kernels obey the same bound, in every native domain and every outer box after the finite source is included. Thus truncate the source at a fixed \(m\), apply the outer-volume/inner-window passage CN9–CN10 at fixed \(m\), and then send \(m\to\infty\). The same deterministic tails pass all fixed-order moments of these bounded probes. The full Gaussian source is restored; no finite-support replacement remains in the stated object.

All statements also hold for every individual fixed perturbation and every individual fixed real \(R\). This quantifier is not a rate uniform in \(R\), a bound on a useful inner-window/source-radius ratio, a uniform approximation for moving marked sites, or a full-real-mesh field limit. If a perturbation budget grows, CN13 retains its \(e^{4b_{01}}\) cost. No source-radius limit, infinitely supported homogeneous field, infinite bond tilt or changing-parameter limit was exchanged with the critical construction.

## 10. Credit, review and the remaining problem

The finite native normalization, partition FKG proof, common-root association, even-set replica-average ceiling, separator pinning identity and star mechanism are credited to NQ and its disclosed developers, not presented as new finite discoveries. NQ credits /root/peer_survey_recent under root's direction for the preceding NK shared-root work and /root/peer_survey_early for the inherited single-multiplier identity. NQ's complete 407-LF frozen body was read here; its independent review was still being finalized when this extension was assigned, and no NQ PASS is presumed.

GS's complete 366-LF main and the complete 224-LF paired report were read and freshly recovered at one fixed canonical commit. The new proof uses GS's actual **full** conditional free-sector identification, not its review label as a replacement for that argument. GS's root and /root/peer_survey_recent retain authorship of that identification and its bounded-source development; /root/peer_survey_early's GS review remains a single older source review. The deeper typed-blue, query-bridge, WB/NK and primary-paper chains were not freshly audited in full in this task.

The new contribution is the complete actual-law bridge: the mean squeeze CN9 and its joint-moment/pin extension, finite bond-tilt conditional identification and old-kernel approximation CN13, explicit Borel order closure, and the resulting critical versions with their exact law, state, denominator and tail contracts. Root supplied the central squeeze and finite-tilt direction; /root/noncollision_response_review developed the proofs and their stated scope. The finite NQ author supplied only a source-scope reminder during this task, not a new proof or review. All these are author-side activities. A fresh complete nonauthor review must bind this frozen manuscript before adoption; root is a development contributor and supplies no independent vote.

The conditional free state is identified in the actual original law and its specified finite tilts. This does not prove uniqueness on every deterministic \(2\beta_c\) domain. The native covariance ceiling does not prove entrywise association of general disjoint pairs. The separator result does not create separators on the ordinary cubic lattice. The fixed old-row star comparison does not give arbitrary external-law monotonicity or any macroscopic lower amplitude.

A fixed positive original Binder/non-Gaussian floor, fixed pure-power exponent and normalization, unique full-real-mesh \(\mathcal S'\) field and all Schwartz mixed moments, the required OS/clustering conjunction and complete finite Möbius/SCT covariance remain **OPEN**.

Only /workspace/scratch/99a2c69f634e/critical-native-covariance-extension/ was written. Earlier NPR, peer-intake and author packets remain untouched. No mathematical program, numerical or symbolic calculation program, enumeration, parameter scan, simulation, received-helper execution or external write was performed. Python was used only through uv run --no-project for text/file/JSON/byte/hash metadata. AGENTS2.md was not read.

## Exact operative sources

- **NQ:** [frozen native-kernel manuscript](sources/nq-main.md), original local path /workspace/scratch/99a2c69f634e/native-kernel-covariance-continuation/native-kernel-shared-root-separator-response.md; 407 LF / 29,417 bytes; SHA256 6b05894258e734b02d9276b2ec3244b495845a9795937494a54ac61318a8dcca; Git blob 2931c1ed0f8293da8b9bbaef24fa05f3456e5fb0.
- **GS:** [canonical main](https://github.com/TheorySwampland/ising-model/blob/b3cf5840c4451cf56be5a3ac657eeb318d304360/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch25-gaussian-domain-reveal.md); 366 LF / 23,923 bytes; SHA256 93963c69f8b71656c94bc2c5230947496636eeea9f053ee584dddfbdb3bd98c0; Git blob dc26c44fdff95b5c325edf3e6a3b2cbfaa74887a.
- **GSR:** [canonical complete GS review](https://github.com/TheorySwampland/ising-model/blob/b3cf5840c4451cf56be5a3ac657eeb318d304360/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch25-review-gaussian-domain-reveal.md); 224 LF / 27,791 bytes; SHA256 24e17c316cc14b51f2b5f4cc9b5e991c9373af54ebffdff4cf291fe83078c26c; Git blob 8bcdfa867da68e2745340174b73ee2b22fa293b6.
