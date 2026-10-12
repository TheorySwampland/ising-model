# The actual disagreement specification and almost quasilocality

Unit **Ising 3.3.7**; batch **018**; 2026-10-12 UTC.
Mathematical contributors: **root / Lacia** and **audit_scale**. Author: **audit_scale**.
**Author manuscript v1; complete noncontributor review pending. The original problem remains OPEN.**

This note continues the finite physical fold in [CC](conditional-cumulant.md) and the two averaged shell comparisons in [FE](folded-boundary-exhaustion.md) and [FSC](folded-sector-completion.md). It constructs a positive, consistent membership specification on every exterior configuration, identifies it with the actual infinite-volume disagreement law, and bounds its whole exterior-cylinder diameter in the actual law. Thus the specification is continuous at almost every actual membership configuration.

The construction is a direct continuation of CC's finite partition identity. The continuity argument belongs to the classical constrained-system approach to transformed Gibbs measures, not a new general method. The model-specific input is the already paid FE/FSC comparison with the original critical plus magnetization. The result is about each fixed finite lattice block. It gives neither a critical decay rate nor a positive normalized macroscopic response.

## 1. Geometry, actual law and adopted inputs

Keep the original zero-field, unit-nearest-neighbor critical free state
\(\mu=\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\). Write \(\beta=\beta_c\) below, and set
\[
 \Omega_R=[-R,R]^3\cap\mathbb Z^3,\quad
 H=\{x_1>0\},\quad P=\{x_1=0\},\quad K=H\cup P,\quad
 H_R=H\cap\Omega_R,\quad K_R=K\cap\Omega_R .
 \tag{DS1}
\]
All radii used with the shell estimates are integers \(R\ge2\).
Let \(\theta(x_1,z)=(-x_1,z)\),
\(q_x=(\sigma_x-\sigma_{\theta x})/2\),
\(t_x=(\sigma_x+\sigma_{\theta x})/2\), and
\(D=\{x\in H:q_x^2=1\}\). The actual law of \(D\) is \(\rho\).
On the plane put \(r_p=\sigma_p\), and on \(H\) put \(r_x=t_x\).

The two ambient zero-field graphs, with inverse temperature already in their exponent couplings, are
\[
 J^q_{ij}=2\beta\,\mathbf1_{\{i,j\in H,\ i\sim j\}},\qquad
 J^t_{ij}=
 \begin{cases}
  \beta,&i,j\in P,\ i\sim j,\\
  2\beta,&i,j\in K,\ i\sim j,\ \{i,j\}\not\subset P,\\
  0,&\text{otherwise}.
 \end{cases}
 \tag{DS2}
\]
For a complete membership \(D\), their active vertex sets are \(D\) and
\(S(D)=(H\setminus D)\cup P\).
There is no disagreement-plane edge. Agreement upper-to-plane edges are doubled, and plane-to-plane edges occur once.

We adopt the following precise earlier conclusions. On \(H_R\) and \(K_R\), respectively, let
\[
 k_R^q(i)=\sum_{j\in H\setminus H_R}J^q_{ij}=2h_R(i),
 \qquad
 k_R^t(i)=\sum_{j\in K\setminus K_R}J^t_{ij}=g_R(i).
 \tag{DS3}
\]
The finite positive-field means \(f^q_{R,z}(D)\) and \(f^t_{R,z}(D)\) are respectively the means on \(D\cap H_R\) and \(S(D)\cap K_R\), with free exterior and fields \(k_R^q,k_R^t\), assigning zero to an absent root. For every integer \(L>R\), the actual finite physical free-box membership law \(\rho_L\) satisfies
\[
 \begin{split}
 E_{\rho_L}f^q_{R,z}(D)&\le m^+_{\Omega_{R-1}}(z)
                 &&(z\in H_{R-1}),\\
 E_{\rho_L}f^t_{R,z}(D)&\le m^+_{\Omega_{R-1}}(z)
                 &&(z\in K_{R-1}).
 \end{split}
 \qquad
 \begin{split}
 E_{\rho}f^q_{R,z}&\le m^+_{\Omega_{R-1}}(z),\\
 E_{\rho}f^t_{R,z}&\le m^+_{\Omega_{R-1}}(z).
 \end{split}
 \tag{DS4}
\]
The finite assertions are FE14–16 and FSC9–10, before their original-box limits; the infinite assertions are FE7 and FSC6. The right sides are original \(\beta_c\) physical plus magnetizations, and tend to zero for each fixed root as \(R\to\infty\), by FE4's credited ADS input. There is no rate in this input.

FE and FSC also give, on one common \(\rho\)-full set, uniqueness of both active zero-field Gibbs specifications, and identify the actual complete-sign conditional law as the product of their unique free limits. Section 9 uses that uniqueness conclusion. The proof of the actual membership DLR identity in Section 7 uses the finite and infinite bounds DS4 directly; it does not pass an uncontrolled integral of a varying conditional kernel through \(\rho_L\Rightarrow\rho\).

FSC's frozen main, blob c5144a3e973a41a3ca59ea42ceac1e444940565d, has received the complete noncontributor review 0bacf624045efd7ce84d164d39701a1649eab3eb and the author's actual acceptance, handoff blob 130a9ad3280eee817c70b28a71cf364462329748. Those local formal inputs were read before adoption here. Their identical objects were subsequently retrieved at published batch017 commit daffe5c864d86f952614a616d006c610fd778533; the handoff records that distinct publication binding.

## 2. Canonical free sign kernels on every deterministic domain

For any deterministic induced vertex set \(V\) in either ambient graph DS2, take its finite zero-field free laws on \(V\cap K_n\), using \(H_n\) for the q graph. Missing coordinates are fixed at zero. These laws have a unique local limit, denoted \(\nu_V^{\mathrm f}\), even when the infinite Gibbs specification on \(V\) is not unique.

Here is the needed elementary construction. For a fixed finite active set \(T\), every odd spin monomial has mean zero in every finite free volume containing \(T\). Every even spin monomial has a nonnegative mean that increases when new vertices and nonnegative edges are added, by the zero-field domain GKS argument already proved in CC Section 3. It is bounded by one. Thus all monomial means converge. For each sign pattern \(\epsilon\in\{-1,1\}^T\) and every sufficiently large \(n\) containing \(T\),
\[
 \nu_{V,n}^{\mathrm f}(s_T=\epsilon)
 =2^{-|T|}\sum_{A\subset T}
       \left(\prod_{x\in A}\epsilon_x\right)
       \nu_{V,n}^{\mathrm f}\left(\prod_{x\in A}s_x\right)
 \longrightarrow \nu_V^{\mathrm f}(s_T=\epsilon).
 \tag{DS5}
\]
These limits are probabilities and are consistent because the finite probabilities are. They determine a law on the countable product space. The same argument works for any increasing finite induced exhaustion: the limiting even moments are suprema over finite subgraphs, so the choice of exhaustion does not change the kernel.

Every resulting \(\nu_V^{\mathrm f}\) is a Gibbs state for the zero-field specification on \(V\). Indeed, for a finite active set \(T\) and a bounded exterior cylinder test, all its interacting neighbors are eventually inside the finite free volume. The finite DLR identity then has a fixed bounded local integrand and passes to the local limit. A monotone-class argument supplies all exterior tests.

As a function of \(V\), each finite sign-cylinder probability is a limit of functions of finitely many domain-membership coordinates. Hence these canonical free kernels are Borel. They are defined on all deterministic domains, with no exceptional arbitrary sign assignment. On the actual full-probability uniqueness set they agree with FE/FSC's identified kernels. Off that set we claim a particular free Gibbs state, not uniqueness.

A fact used later is also immediate at the finite level. If a graph interaction is changed by a bounded local exponent \(V_0\), then
\[
 T_{V_0}\nu(F)=\frac{\nu(Fe^{V_0})}{\nu(e^{V_0})}
 \tag{DS6}
\]
commutes with the finite-free local limit. The denominator stays between
\(e^{-\|V_0\|_\infty}\) and \(e^{\|V_0\|_\infty}\).
When finitely many new vertices are inserted, first append their independent fair signs and then use DS6. This records the finite perturbation behind the insertion formula; it is not a ratio of infinite partition functions.

## 3. A correctly normalized finite-block insertion

Fix a finite \(B\subset H\), and write \(b=|B|\). An exterior membership is a subset \(\eta\subset H\setminus B\). Delete all vertices of \(B\) from both active sectors. The two cavity vertex sets are
\[
 V^q_{\eta,B}=\eta,\qquad
 V^t_{\eta,B}=((H\setminus B)\setminus\eta)\cup P.
 \tag{DS7}
\]
Use the canonical free kernels \(\nu^{q,\mathrm f}_{\eta,B}\) and
\(\nu^{t,\mathrm f}_{\eta,B}\) from Section 2.

For a proposed membership \(A=D\cap B\subset B\), insert \(A\) into the q graph and \(B\setminus A\) into the t graph. Let
\[
 \begin{split}
 V^q_A(s_A,q)&=
  \sum_{\substack{\{i,j\}\subset V^q_{\eta,B}\cup A\\
                    \{i,j\}\cap A\ne\varnothing}}
                J^q_{ij}s_i s_j,\\
 V^t_{B\setminus A}(u_{B\setminus A},r)&=
  \sum_{\substack{\{i,j\}\subset V^t_{\eta,B}\cup(B\setminus A)\\
                    \{i,j\}\cap(B\setminus A)\ne\varnothing}}
                J^t_{ij}u_i u_j.
 \end{split}
 \tag{DS8}
\]
In each sum the old coordinates mean the corresponding cavity signs. Each unordered ambient edge is counted once, and only existing active edges contribute. In particular an edge between a proposed q vertex and a proposed t vertex contributes zero.

Use raw sign sums; the sum over signs of an empty vertex set has its single empty assignment and equals one:
\[
 Z^q_A(q)=\sum_{s_A\in\{-1,1\}^A}e^{V^q_A(s_A,q)},\quad
 Z^t_{B\setminus A}(r)=
       \sum_{u_{B\setminus A}\in\{-1,1\}^{B\setminus A}}
                  e^{V^t_{B\setminus A}(u,r)}.
 \tag{DS9}
\]
These are finite positive functions of the old signs neighboring \(B\).
Define
\[
 F_A(q,r)=Z^q_A(q)Z^t_{B\setminus A}(r),\quad
 w_B(A\mid\eta)=
  (\nu^{q,\mathrm f}_{\eta,B}\otimes
       \nu^{t,\mathrm f}_{\eta,B})(F_A),\quad
 \Gamma_B(A\mid\eta)=
       \frac{w_B(A\mid\eta)}
            {\sum_{C\subset B}w_B(C\mid\eta)}.
 \tag{DS10}
\]
Because the cavity law is a product, \(w_B\) is exactly the product of the two cavity expectations in DS9. The dependence on \(\eta\) in \(F_A\) is only through its finitely many neighbor-membership bits; the sign kernel may depend on all of \(\eta\).

There are at most \(6b\) ambient nearest-neighbor edges incident to \(B\), each of coefficient at most \(2\beta\). For any fixed \(A\), its two insertion sums use disjoint such active edges. Hence with
\[
 C_B^0=12\beta b,\qquad
 |V^q_A+V^t_{B\setminus A}|\le C_B^0,
 \tag{DS11}
\]
and all raw sign factors retained,
\[
 2^b e^{-C_B^0}\le F_A\le2^b e^{C_B^0},\qquad
 2^b e^{-C_B^0}\le w_B(A\mid\eta)\le2^b e^{C_B^0},
 \qquad
 \sum_{A\subset B}w_B(A\mid\eta)\ge4^b e^{-C_B^0},
 \quad
 \Gamma_B(A\mid\eta)\ge2^{-b}e^{-2C_B^0}>0.
 \tag{DS12}
\]
The lower bound on the normalizer is uniform over every exterior membership. No infinite normalizer is introduced. For \(B=\varnothing\), the unique insertion has weight and probability one.

Extend DS10 to a kernel on the full membership space
\(\mathcal X=\{0,1\}^H\), identified with subsets of \(H\), by retaining the input outside \(B\):
\[
 \Gamma_B g(D)=
  \sum_{A\subset B}\Gamma_B(A\mid D\setminus B)
                 g((D\setminus B)\cup A).
 \tag{DS13}
\]
It is a Borel probability kernel and is measurable with respect to the exterior membership.

## 4. Properness and consistency on all exterior configurations

For \(n\) containing \(B\) and all of its neighbors, repeat DS7–10 in the finite physical free box \(\Omega_n\), with cavity graphs truncated to \(H_n\) and \(K_n\). Denote the result by \(\Gamma_{B,n}\). Exact finite physical folding, CC6–7, gives
\[
 \Gamma_{B,n}(A\mid\eta)
 =\rho_n(D\cap B=A\mid
             D\cap(H_n\setminus B)=\eta\cap H_n).
 \tag{DS14}
\]
Every conditioning event here has positive probability. To check the normalizer directly, sum the old cavity sign weights first. Their two finite partition functions are common to all \(A\); each inserted pattern supplies precisely the raw sign sums DS9. The common factors cancel, leaving DS10. There is no independent-replica prior or extra membership weight.

For each fixed \(\eta\), the two finite free cavity kernels converge by DS5. The insertion functions are fixed local functions once \(n\) is large enough. DS12 then gives
\[
 \Gamma_{B,n}(A\mid\eta)\longrightarrow
           \Gamma_B(A\mid\eta)
 \quad\text{for every }A\subset B\text{ and every }\eta.
 \tag{DS15}
\]
For each fixed \(n\), filling the input beyond \(H_n\) does not affect the finite kernel DS14. The limit DS15 is asserted separately for each fixed full \(\eta\); it does not assert uniform convergence over \(\eta\) or independence from its entire exterior membership.

Properness of \(\Gamma_B\) follows directly from DS13. For consistency, take \(C\subset B\). At each sufficiently large \(n\), DS14 is the conditional system of one finite law, so
\(\Gamma_{B,n}\Gamma_{C,n}=\Gamma_{B,n}\).
Fix the exterior input. In this equality the first kernel produces only \(2^b\) possible membership patterns, and the second only \(2^{|C|}\). For each of those finitely many fixed exterior inputs, DS15 applies. Passing the finite sums to the limit proves
\[
                  \Gamma_B\Gamma_C=\Gamma_B
 \quad\text{on every input in }\mathcal X.
 \tag{DS16}
\]
This is a pointwise finite-sum proof, not a general assertion that limits of arbitrary specifications stay consistent. It covers all finite changes of \(\eta\), including exterior configurations where a hidden sign graph has several Gibbs states.

The CC lattice condition also passes from the positive conditional law DS14 to \(\Gamma_B(\cdot\mid\eta)\). Thus each fixed-exterior block law retains the old FKG lattice condition. This is inherited finite fold/GKS structure, not a newly proved correlation inequality.

## 5. The singleton formula, order and the old finite-energy constant

For \(B=\{x\}\), write \(p_x(\eta)=\Gamma_{\{x\}}(\{x\}\mid\eta)\). With zero values at inactive neighbors, DS9 gives
\[
 \begin{split}
 A_q(\eta)&=
  \nu^{q,\mathrm f}_{\eta,\{x\}}
     \cosh\!\left(2\beta
          \sum_{\substack{y\sim x\\y\in H\setminus\{x\}}}q_y\right),\\
 A_t(\eta)&=
  \nu^{t,\mathrm f}_{\eta,\{x\}}
     \cosh\!\left(2\beta
          \left[\sum_{\substack{y\sim x\\y\in H\setminus\{x\}}}r_y
             +\mathbf1_{\{x_1=1\}}r_{x-e_1}\right]\right),\\
 p_x(\eta)&=\frac{A_q(\eta)}{A_q(\eta)+A_t(\eta)}.
 \end{split}
 \tag{DS17}
\]
The raw factor two from the new sign in each possible sector cancels in this ratio. A disagreement insertion has no plane neighbor. An agreement insertion at \(x_1=1\) does have its plane neighbor, with the doubled upper-to-plane coefficient.

Both cosh arguments have absolute value at most \(12\beta\). Therefore
\[
 \varepsilon_\beta:=\frac1{1+\cosh(12\beta)}
       =\tfrac12\operatorname{sech}^2(6\beta)
 \le p_x(\eta)\le1-\varepsilon_\beta
 \quad\text{for every }\eta.
 \tag{DS18}
\]
This is exactly DR13–14's existing finite-energy constant. The contribution here is an explicit canonical exterior-kernel formula, not a new constant or a new finite-energy principle.

For completeness, the singleton kernel is increasing in the exterior membership. On a fixed active neighbor set,
\[
 \cosh\!\left(\sum_{y\in N}J_y s_y\right)
 =\left(\prod_{y\in N}\cosh J_y\right)
   \sum_{\substack{T\subset N\\ |T|\ {\rm even}}}
       \left(\prod_{y\in T}\tanh J_y\right)\prod_{y\in T}s_y .
 \tag{DS19}
\]
All coefficients are nonnegative. Existing even free correlations increase when a zero-field ferromagnetic domain is enlarged; adding a neighbor adds nonnegative terms and a cosh factor at least one. Consequently \(A_q\) increases as \(\eta\) increases, while \(A_t\) decreases as its complementary agreement domain shrinks. Their positive ratio DS17 is therefore increasing. This order is again the CC domain order, now expressed for the all-exterior singleton kernel.

## 6. One common finite cavity bounds every far extension

Define the exterior root sets
\[
 N_q(B)=\{z\in H\setminus B:\exists x\in B,\ z\sim x\},
 \qquad
 N_t(B)=\{z\in K\setminus B:\exists x\in B,\ z\sim x\}.
 \tag{DS20}
\]
Each has at most \(6b\) sites. Fix \(R\) so that
\(B\cup N_q(B)\cup N_t(B)\subset K_{R-1}\).
For a full membership \(D\), delete all of \(B\) inside the two finite domains used in DS3–4, and retain the same fields \(k_R^q,k_R^t\).
Let their positive-field magnetizations, again zero at absent roots, be
\[
 f^{q,B}_{R,z}(D)=
 \langle q_z\rangle^{\mathrm f}_{(D\cap H_R)\setminus B,J^q,k_R^q},
 \qquad
 f^{t,B}_{R,z}(D)=
 \langle r_z\rangle^{\mathrm f}_{(S(D)\cap K_R)\setminus B,J^t,k_R^t}.
 \tag{DS21}
\]
These functions depend only on \(D\cap(H_R\setminus B)\), not on its bits in \(B\).
The holes left by \(B\) carry no new fields. In particular neither their boundaries nor the flat plane are charged as artificial plus boundaries.

For either sector, all exterior signs in any full domain agreeing with this inner cavity produce fields between \(-k_R\) and \(k_R\). The same is true of a larger finite free domain, and of the radius-\(R\) free cavity itself, whose exterior field is zero. Finite-range DLR for the canonical free kernels from Section 2 justifies this statement even at exceptional domains without uniqueness.

Apply FE-B's finite grand coupling separately to the q and t cavity graphs. For two arbitrary choices of fields in those intervals, couple their finite Gibbs laws together with the two extreme laws. The extremes disagree at \(z\) with probability \(f^{q,B}_{R,z}\), respectively \(f^{t,B}_{R,z}\). Coupling the two sectors independently gives the required product marginals. For a bounded function \(F\) of the two sets of old neighboring signs, a telescoping sequence of sign flips gives an expectation-range length at most the sum of its coordinate sign oscillations times these disagreement probabilities. Arbitrary mixtures over exterior fields remain in the same interval. This applies to \(F_A\) without any monotonicity assumption on that function.

Every coordinate sign-flip oscillation of \(F_A\) is at most
\(2^{b+1}e^{C_B^0}\), by DS12; it vanishes outside the sets DS20. Thus for any two infinite exterior memberships \(\eta,\xi\) that agree with
\(D\) on \(H_R\setminus B\),
\[
 |w_B(A\mid\eta)-w_B(A\mid\xi)|
 \le 2^{b+1}e^{C_B^0}\,\widehat S_{B,R}(D),
 \qquad
 \widehat S_{B,R}(D)=
   \sum_{z\in N_q(B)}f^{q,B}_{R,z}(D)
   +\sum_{z\in N_t(B)}f^{t,B}_{R,z}(D).
 \tag{DS22}
\]
The same inequality holds if either or both weights are computed in any finite free cavity of radius at least \(R\), with the matching inner membership. The raw insertion functions are identical because all neighbors of \(B\) are in \(K_{R-1}\).

For positive vectors \(w,w'\), with sums \(Z,Z'\), elementary normalization gives
\[
 \frac12\sum_A\left|\frac{w_A}{Z}-\frac{w'_A}{Z'}\right|
 \le\frac{\sum_A|w_A-w'_A|}{\min(Z,Z')}.
 \tag{DS23}
\]
The difference of the two normalizers is bounded by the numerator's sum, which proves the displayed inequality. Summing DS22 over \(2^b\) patterns and using the lower normalizer \(4^be^{-C_B^0}\) from DS12 yields the uniform comparison
\[
 \|\Gamma_B(\cdot\mid\eta)-\Gamma_B(\cdot\mid\xi)\|_{\rm TV}
 \le C_B\,\widehat S_{B,R}(D),\qquad
 C_B=2e^{24\beta b}.
 \tag{DS24}
\]
Here total variation is the supremum over events, or one half of the finite probability-vector \(\ell^1\) distance. The same comparison applies to the finite kernels just specified, including \(\Gamma_{B,L}\) versus \(\Gamma_{B,R}\) for \(L>R\), and \(\Gamma_B\) versus \(\Gamma_{B,R}\). Each left side is also at most one. We use the safe constant displayed rather than optimize coordinate oscillations.

Finally, positive-field GKS domain comparison gives, for the actual full \(D\), and also for every finite complete \(D\) used in a larger free box,
\[
 \widehat S_{B,R}(D)\le S_{B,R}(D):=
   \sum_{z\in N_q(B)}f^q_{R,z}(D)
    +\sum_{z\in N_t(B)}f^t_{R,z}(D).
 \tag{DS25}
\]
Indeed add back \(D\cap B\) to the q cavity, and \(B\setminus D\) to the t cavity, with their prescribed nonnegative fields and incident ferromagnetic edges. Existing root means cannot decrease. This comparison uses the actual membership inside \(B\) only on the right; no supremum over atypical full domains is averaged with \(\rho\).

## 7. Identification of the actual membership DLR law

Put
\[
 M_{B,R}=
 \sum_{z\in N_q(B)}m^+_{\Omega_{R-1}}(z)
 +\sum_{z\in N_t(B)}m^+_{\Omega_{R-1}}(z).
 \tag{DS26}
\]
For a fixed finite \(B\), \(M_{B,R}\to0\). Its repeated appearance of an upper root in both sums is intentional; we use the separately paid q and t bounds.

Fix \(A\subset B\) and a bounded cylinder \(g\) depending only on membership outside \(B\). Choose \(R\) as in Section 6 and containing the support of \(g\). For every \(L>R\), the exact finite conditional law DS14, followed by DS24–25 and the finite DS4 bounds, gives
\[
 \begin{split}
 \left|E_{\rho_L}g(D)
       \left[\mathbf1_{\{D\cap B=A\}}
             -\Gamma_{B,R}(A\mid D\setminus B)\right]\right|
 &=\left|E_{\rho_L}g(D)
       [\Gamma_{B,L}(A\mid D\setminus B)
                    -\Gamma_{B,R}(A\mid D\setminus B)]\right|\\
 &\le \|g\|_\infty C_B M_{B,R}.
 \end{split}
 \tag{DS27}
\]
The first equality uses that the support of \(g\) is inside the larger box, so it is measurable under its exterior conditioning.

For fixed \(R\), the expression on the left with \(\Gamma_{B,R}\) is a bounded membership cylinder function. Hence \(\rho_L\Rightarrow\rho\), inherited directly from the original physical free-box limit, passes that expression to \(\rho\).
Now let \(R\to\infty\). DS15 identifies \(\Gamma_{B,R}\to\Gamma_B\) pointwise on every membership configuration, with values in \([0,1]\), so bounded convergence in the already fixed law \(\rho\) applies. The right side tends to zero. We obtain
\[
 E_\rho g(D)\mathbf1_{\{D\cap B=A\}}
  =E_\rho g(D)\Gamma_B(A\mid D\setminus B),\qquad
 \rho(D\cap B=A\mid\sigma(D\setminus B))
       =\Gamma_B(A\mid D\setminus B)\quad\rho\text{-a.s.}
 \tag{DS28}
\]
The conditional identity follows first on the countable exterior cylinder algebra and then for all bounded exterior measurable \(g\) by a monotone-class argument. Take the countable intersection over finite \(B\) and their finitely many patterns. Thus the all-exterior proper consistent family constructed above is a specification for the actual \(\rho\):
\(\rho\Gamma_B=\rho\) for every finite \(B\).

The order of this proof is essential: \(L\to\infty\) with the radius-\(R\) cylinder held fixed, then \(R\to\infty\) under the fixed law \(\rho\). Pointwise DS15 alone would not justify integrating the varying \(\Gamma_{B,L}\) under the varying \(\rho_L\). DS27 pays precisely that gap. No arbitrary infinite membership prior is selected in this identification.

## 8. A measurable whole-cylinder diameter and its annealed modulus

For \(R\) as in Section 6 define
\[
 \omega_{B,R}(D)=
 \sup_{\substack{\eta,\xi\subset H\setminus B\\
       \eta\cap H_R=\xi\cap H_R=D\cap(H_R\setminus B)}}
 \|\Gamma_B(\cdot\mid\eta)-\Gamma_B(\cdot\mid\xi)\|_{\rm TV}.
 \tag{DS29}
\]
This is a number in \([0,1]\). It is Borel for a simple reason independent of any regularity of \(\Gamma_B\): at this fixed \(R\) there are only finitely many patterns on \(H_R\setminus B\); assign to each pattern the real supremum of its nonempty cylinder. Thus DS29 is a function of finitely many membership bits. The supremum need not be attained. We do not presume measurability of an arbitrary uncountable centered supremum.

The cylinders shrink with \(R\), so \(\omega_{B,R}(D)\) decreases. DS24–26 and the infinite DS4 bounds give
\[
 \boxed{\quad
 E_\rho\omega_{B,R}
 \le C_B M_{B,R}
 =2e^{24\beta|B|}
   \left[\sum_{z\in N_q(B)}m^+_{\Omega_{R-1}}(z)
        +\sum_{z\in N_t(B)}m^+_{\Omega_{R-1}}(z)\right]
 \longrightarrow0 .
 \quad}
 \tag{DS30}
\]
More precisely the pointwise bound is
\(\omega_{B,R}\le\min(1,C_B\widehat S_{B,R})\).
For every full \(D\), the centered supremum against
\(\Gamma_B(\cdot\mid D\setminus B)\) is at most this same diameter; the latter supplies the measurable bound we actually average.

Since these measurable diameters decrease and are bounded, their limit has expectation zero. Therefore
\[
 \omega_{B,R}(D)\longrightarrow0
 \quad\text{in }L^1(\rho)\text{ and }\rho\text{-almost surely},
 \qquad\text{for every fixed finite }B .
 \tag{DS31}
\]
Intersecting over countably many finite \(B\) gives one \(\rho\)-full set. At any \(D\) in that set, every \(\Gamma_B(A\mid\cdot)\) is continuous in the product topology. To check this directly, any sequence of exterior memberships converging to \(D\setminus B\) eventually agrees on each fixed \(H_R\setminus B\), and its probability vector is within \(\omega_{B,R}(D)\) of the vector at \(D\). For any bounded local membership function \(g\), the outside-\(B\) coordinates used in DS13 eventually stabilize, so \(\Gamma_Bg\) is continuous there too.

Together with DS16, DS18 and DS28, this proves that the actual disagreement law admits a non-null specification continuous at almost every actual configuration, in the usual sense of **almost quasilocality**. This is the sense defined by a specification's local conditional functions in [FLR, Definitions 2.9 and 2.11]. It is not only convergence along one selected exterior completion.

The finite cavity also gives the practical approximation
\[
 E_\rho\|\Gamma_B(\cdot\mid D\setminus B)
                   -\Gamma_{B,R}(\cdot\mid D\setminus B)\|_{\rm TV}
       \le C_BM_{B,R},
 \tag{DS32}
\]
by the finite/infinite case of DS24. Both kernels and their normalizers in this estimate are specified explicitly.

## 9. Continuity at every exterior with unique cavity sign kernels

Here is a qualitative characterization that does not need an annealed measure once its uniqueness hypothesis is given. If both cavity zero-field specifications in DS7 are unique for an exterior \(\eta\), then \(\Gamma_B(\cdot\mid\cdot)\) is continuous at \(\eta\), even along exterior configurations with nonunique hidden sign specifications.

To prove it, let \(\eta_n\to\eta\) locally. Embed the two canonical free kernels in fixed countable products with coordinates in \(\{-1,0,1\}\), retaining plane signs. Compactness gives convergent subsequences. For any fixed finite active set and its neighbors, all relevant memberships eventually equal those of \(\eta\). The finite-range DLR identities for \(\nu^{q,\mathrm f}_{\eta_n,B}\), and respectively for \(\nu^{t,\mathrm f}_{\eta_n,B}\), then pass against every exterior cylinder test to the limiting graph's DLR identities. Thus every subsequential limit is a Gibbs state of the corresponding cavity specification at \(\eta\). Its uniqueness identifies the limit. It follows that
\[
 \nu^{q,\mathrm f}_{\eta_n,B}\Rightarrow
     \nu^{q,\mathrm f}_{\eta,B},
 \qquad
 \nu^{t,\mathrm f}_{\eta_n,B}\Rightarrow
     \nu^{t,\mathrm f}_{\eta,B}.
 \tag{DS33}
\]
The insertion functions in DS9 depend on a fixed finite neighbor set and have stabilized after sufficiently many \(n\). Their expectations converge, and the uniform positive normalizer DS12 gives convergence of \(\Gamma_B\). This argument allows arbitrary far changes of the ambient domain; every local subsequential limit still has the limiting finite-range specification.

For clarity, finite vertex deletion preserves the relevant uniqueness hypothesis. If two finite-range spin specifications differ by a bounded finite local exponent \(V_0\), DS6 is a bijection between their Gibbs-state sets, with inverse \(T_{-V_0}\). Indeed for each finite conditional kernel the terms of \(V_0\) outside that finite set cancel in Bayes' formula, leaving exactly the changed local interaction. This proves the DLR identity of the tilted state in both directions. Deleting finitely many vertices can be implemented by first cutting all their incident edges and retaining their independent fair zero-field signs; the cut law is the product of the remaining-graph law and those finite independent signs. The state sets are therefore in bijection under deletion as well as insertion.

Consequently the set
\[
 \mathcal G=\{D:\text{both full active specifications in DS2 are unique}\}
 \tag{DS34}
\]
is invariant under every finite membership change. It is Borel: uniqueness of each zero-field ferromagnetic graph is equivalently equality of its plus/minus extremal states, which by their monotone coupling is equivalently vanishing of all countably many plus means; each mean is a limit of finite domain-membership cylinder functions. FE and FSC give \(\rho(\mathcal G)=1\). Deleting \(B\) on either side of any \(D\in\mathcal G\) gives the cavity uniqueness used in DS33. Conversely, inserting any pattern in unique cavities preserves uniqueness.

This supplies pointwise continuity at every exterior arising from \(\mathcal G\), in addition to the almost-sure diameter proof in Section 8. It does not show \(\mathcal G=\mathcal X\), or identify the exceptional discontinuity set exactly. No conditional tail-sigma-field interchange is used.

## 10. What this pays, retained costs and source scope

The explicit new interface is DS10/16/28: the physical disagreement law has an all-exterior canonical finite-block specification with its actual finite normalizer and with consistency under every finite membership modification. DS30 gives a whole-cylinder annealed continuity modulus, and DS32 gives a finite-cavity approximation. These strengthen merely knowing the complete sign kernels after conditioning on \(D\). They do not constitute an independent proof of FE's reveal exhaustion, a new FKG inequality, or a new general transformed-Gibbs theorem.

For a growing block \(B\), the estimate still contains \(2e^{24\beta|B|}\), up to \(12|B|\) neighboring-root terms, and the original plus magnetizations at their actual locations. No bound in a growing physical source scale follows by suppressing these costs. The root locations must lie in the indicated inner cube. Even at fixed \(B\), no polynomial reveal radius or quantitative critical magnetization exponent has been proved.

No everywhere-quasilocal specification, absolutely summable potential, finite-range membership interaction, or uniqueness of all probability measures consistent with \(\Gamma\) is claimed. The canonical free hidden kernel exists on every deterministic domain, but it may be one among several Gibbs states there. Neither sector's site-induced components are asserted finite. The original fixed pure-power normalization, full-real-mesh unique non-Gaussian scaling law, positive macroscopic fourth deficit or plane response, OS/clustering and complete Möbius/SCT covariance remain OPEN.

The main direct sources and exact scopes are:

- **CC**, [conditional-cumulant.md](conditional-cumulant.md), blob 0f31bc91afb452a16bf23c863f7caef3dbb7d0ac: finite one-physical-copy fold, raw partition factors, domain GKS and FKG. Sections 2–5 have been read again here. Its classical Percus–Lebowitz attribution remains in force.
- **DR**, [disagreement-reveal.md](disagreement-reveal.md), blob 01372e4e49b8c54ce205ad510bd96064ff9000af: complete reveal and its former residual, the actual q conditional specification, and the identical finite-energy constant. Sections 1–3.1 have been read again here.
- **FE**, [folded-boundary-exhaustion.md](folded-boundary-exhaustion.md), final v2, blob 472d046e9bea742c81ca75decdf775766e6328f4: DS4's q bridge, sign-oscillation grand coupling, actual q uniqueness, and its critical ADS input. Its complete noncontributor review is 0384c53cbac44f8f30c4db7947c8de780c244759. Previous actual full reading is retained; Sections 1–5 through the displayed averaged plus-mean estimate were reread for this formation.
- **FSC**, [folded-sector-completion.md](folded-sector-completion.md), blob c5144a3e973a41a3ca59ea42ceac1e444940565d: the t bridge including its finite-volume form, and the second uniqueness conclusion. The entire frozen main, complete independent review and actual author acceptance were read. Its finite-FK reconstruction is not an additional premise needed for DS10–34.

A bounded peer check at the actual fixed remote snapshot a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43 read Ising 3.3.6's CCS, blob bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8, and CFK Sections 1–2, 5, 9, 11 and its Review, blob bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a; and Ising 3.3.3's D opening model and Section 2, blob 7df6a468923e48588b74e9e6853b3aceeb10af8b. CCS/CFK already provide substantial finite overlap graph and actual critical current/FK completion results, with their exact independent-replica prior and source likelihoods. D already provides the normalized finite two-replica disagreement representation, including common signed fields. Those are credited results; the portions read do not identify DS28's physical reflected membership specification. Their source-prior distinctions are retained. This is a bounded comparison of actual read scopes, not a proof of repository-wide or external priority.

The general method also has older literature. [LMV], J. Lőrinczi, C. Maes and K. Vande Velde, *Transformations of Gibbs measures*, Probability Theory and Related Fields 112 (1998), 121–147, [DOI 10.1007/s004400050185](https://doi.org/10.1007/s004400050185), Section 3.1, treats conditional image measures through constrained hidden systems and bounds the influence of distant conditioning. The author-uploaded [paper text](https://www.researchgate.net/publication/226689177_Transformations_of_Gibbs_measures) was read for that section's formulation and results, not audited in full. Its small-variation sufficient conditions are not assumed at \(\beta_c\) here. [FLR], R. Fernández, A. Le Ny and F. Redig, *Restoration of Gibbsianness for projected and FKG renormalized measures*, Bull. Braz. Math. Soc. 34 (2003), 437–455, [author PDF](https://webspace.science.uu.nl/~ferna107/papers/ferlenred.pdf), Definitions 2.9 and 2.11, supplies the conventional specification/almost-quasilocal terminology; those definitions were actually read. No theorem from either paper is used to replace a proof above, and no potential representation is imported.

Root proposed the finite cavity insertion, single-site formula, actual-law identification problem, typical uniqueness criterion, annealed shell target, whole-cylinder measurable diameter and safe exponential block costs. The author checked their implementation, supplied the all-exterior finite-sum consistency passage and the controlled two-stage finite-box DLR identification, and wrote the complete proofs and source distinction. Both are contributors and neither can supply this manuscript's independent vote.

No mathematical program, simulation, enumeration, CAS or old checker was run. Only this new manuscript and its author handoff are within the author's write scope; previous batches, other units and rule files are unchanged.

