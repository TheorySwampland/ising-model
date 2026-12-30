# Natural-plane positive resolvents and faithful covariance

> Batch 91 adoption: the frozen author body is preserved exactly below. See the [complete independent review](review-natural-plane-positive-resolvents-and-faithfulness.md) and [postfreeze ICM/PFI comparison and source audit](../input/plane-recovery-and-markov-source-audit.md). Later peer results are not retroactive premises.

2026-10-08 UTC. Unit Ising 3.3.3. Author: this unit's coordinating root. PMF author version 1. A complete nonauthor review is required before adoption. The new proof below has not been supplied by its prospective reviewer. The manuscripts [NKO], [CMG] and [CT] retain their original authorship and proof scope.

On a hypothetical original same-SQ branch with fourth deficit tending to zero, the actual natural-plane occupation law identified by NKO forces all the continuous constant-potential covariance resolvents to preserve positivity. Its strictly positive original source gives a sub-Markov resolvent after the appropriate change of measure. The genuine translation kernel, together with CT's far-distance estimate, then removes the possible zero space. Consequently the inverse natural-plane covariance, after this source transform, is a densely defined Dirichlet form on the whole physical plane.

This is a conditional structural restriction on an already selected kernel branch. It does not establish that such a deficit-zero branch exists or is impossible. It provides neither spatial locality of the form nor sufficiency of the plane field for the microscopic hard-plane conditional mean. The fixed pure-power, full-mesh non-Gaussian conformal problem remains open.

## 1. Exact existing inputs and the statement

Keep NKO1's original infinite-volume critical free zero-field nearest-neighbor Ising model, its full Gaussian source \(w_R\), its variance \(V_R\), and its existing SQ radii. From a hypothetical subsequence with \(\delta_R\to0\), take exactly NKO's further kernel subsequence. No other geometric or probabilistic selector is used below.

Write \(a(y)=e^{-|y|^2/2}\), \(b_P(y)=b((0,y))\), and \(\kappa_P(y)=\kappa((0,y))\), with the actual full-space kernel and Gaussian potential from NKO5–NKO7. NKO11–NKO13 and NKO21 supply
\[
 \begin{gathered}
 K(x,y)=\frac{\sqrt{a(x)a(y)}}{\theta}\kappa_P(x-y),
 \qquad h(x)=\frac{\sqrt{a(x)}\,b_P(x)}{\sqrt{\theta v}},
 \qquad \theta,v>0,\\
 K=K^*\ge0,\quad K\text{ compact on }L^2(dx),\quad \|K\|=1,
 \quad h\text{ continuous},\quad 0<h(x),\\
 h\otimes h\le K,\quad h=K^{1/2}\xi,\quad
 \xi\perp\ker K,\quad \|\xi\|^2\le1,\quad p_0=1-\|\xi\|^2.
 \end{gathered}                                                    \tag{PMF1}
\]
Here \(K\ge0\) denotes positivity as a quadratic form; order preservation is a separate assertion to be proved. At the kernel's single singular point any representative can be chosen. The plane bound \(C|x|^{-3/2}\) near zero makes the kernel locally integrable in two dimensions.

NKO18–NKO23, using its actual original ordered source-pair-plus-vacuum component law, identify a finite positive random measure \(\mu\) with
\[
 E e^{-\mu(g)}
 =H(g):=1-\langle\sqrt g\,h,
             (I+\sqrt g\,K\sqrt g)^{-1}\sqrt g\,h\rangle
 \quad(g\in C_b(\mathbb R^2),\ g\ge0).                              \tag{PMF2}
\]
Every fixed finite nonnegative combination is included on the same subsequence. Its total mass \(Z=\mu(1)\) has the already proved law
\[
 E e^{-tZ}=p_0+\sum_{\lambda_j>0}
          \frac{|\langle \xi,e_j\rangle|^2}{1+t\lambda_j},
 \qquad E Z^n=n!\sum_{\lambda_j>0}
          |\langle \xi,e_j\rangle|^2\lambda_j^n<\infty\quad(n\ge1).    \tag{PMF3}
\]
These are limiting moments; no additional convergence of prelimit high moments is asserted. The strict positivity of \(h\), the actual positive measure, and physical multiplication potentials are all substantive inputs.

**Theorem PMF.** Put \(m(dx)=h(x)^2dx\), and let \(U:L^2(m)\to L^2(dx)\) be the unitary map \(Uf=hf\). Under precisely the preceding hypothetical branch assumptions:

1. For every finite \(t\ge0\), \(u_t=(I+tK)^{-1}h\) is strictly positive almost everywhere, and \(R_t=K(I+tK)^{-1}\) preserves the nonnegative cone of \(L^2(dx)\).
2. For \(t>0\), \(V_t=U^{-1}R_tU\) satisfies \(0\le tV_t1\le1\). The strong limit \(Q=\lim_{t\to\infty}tV_t\) is a positive, unital, orthogonal projection.
3. The actual spatial structure and CT3 imply \(\ker K=\{0\}\), so \(Q=I\).
4. The closed form
\[
 \begin{split}
 \mathcal E_h(f)&=\|K^{-1/2}(hf)\|_2^2,\\
 \mathcal D(\mathcal E_h)&=\{f\in L^2(m):hf\in\operatorname{Ran}K^{1/2}\}
 \end{split}                                                       \tag{PMF4}
\]
is densely defined and Dirichlet on all of \(L^2(\mathbb R^2,m)\). Its symmetric sub-Markov semigroup has resolvent \(V_t\). Moreover \(1\in\mathcal D(\mathcal E_h)\), \(\mathcal E_h(1)=1-p_0\), and
\(\mathcal E_h(1,f)\ge0\) for every nonnegative \(f\in\mathcal D(\mathcal E_h)\).

The theorem does not require \(h\in\operatorname{Dom}K^{-1}\), a pointwise inverse kernel, a density for the Markov transition kernels, or vanishing of \(p_0\).

## 2. Derivatives of the genuine multiplication-potential functional

For \(t\ge0\) set
\[
 u_t=(I+tK)^{-1}h,\qquad R_t=K(I+tK)^{-1}.                         \tag{PMF5}
\]
For fixed nonnegative \(\varphi,\psi\in C_c(\mathbb R^2)\), differentiating PMF2 in these actual multiplication directions gives
\[
 \begin{split}
 -D_\varphi H(t)&=\int\varphi(x)u_t(x)^2\,dx
       =E[e^{-tZ}\mu(\varphi)],\\
 D_\psi D_\varphi H(t)&=
       2\langle\varphi u_t,R_t(\psi u_t)\rangle
       =E[e^{-tZ}\mu(\varphi)\mu(\psi)]\ge0 .
 \end{split}                                                       \tag{PMF6}
\]
There is no compression to a Gram matrix of averaged blocks. One way to avoid differentiating square roots at zero is to write the subtracted quadratic form as
\(\langle h,M_g(I+KM_g)^{-1}h\rangle\). At a constant potential \(t\), the bounded inverse identity gives first variation \(\langle u_t,M_\varphi u_t\rangle\) and
\(D_\psi u_t=-R_t M_\psi u_t\). Symmetry gives the factor two. The bounded inverse is analytic for sufficiently small bounded perturbations; only one-sided nonnegative derivatives are needed at \(t=0\). PMF3 justifies the corresponding differentiations of the actual Laplace transform by dominated convergence.

Define the finite measure
\[
 \nu_t(A)=E[e^{-tZ}\mu(A)] .
\]
Its equality with \(u_t^2dx\) follows from the first line of PMF6 on \(C_c\), a determining class for finite measures. In particular \(\nu_0=h^2dx=m\). For \(0\le t\le T<\infty\),
\[
 \nu_0\ge\nu_t\ge\nu_T,\qquad \nu_T\sim\nu_0.                     \tag{PMF7}
\]
For the equivalence, \(e^{-TZ}>0\) almost surely because \(Z<\infty\); hence \(\nu_T(A)=0\) if and only if \(\mu(A)=0\) almost surely. This is exactly the same condition as \(\nu_0(A)=0\). Thus \(u_T^2>0\) almost everywhere since \(h>0\).

## 3. The sign cannot change at exceptional times

Pointwise positivity at each fixed time would not by itself justify preserving the sign of an \(L^2\) curve. Here is the missing simultaneous-time argument.

For each integer \(T\ge1\), the map \(t\mapsto u_t\) lies in \(C^1([0,T];L^2(dx))\), with
\[
 \dot u_t=-K(I+tK)^{-2}h,\qquad
 \int_0^T\|\dot u_t\|_2^2\,dt<\infty.                              \tag{PMF8}
\]
Choose the joint version
\(u(x,t)=h(x)+\int_0^t\dot u(x,r)\,dr\).
Fubini gives an absolutely continuous time path for almost every \(x\). The Bochner fundamental theorem identifies its value at every fixed \(t\) with \(u_t\) in \(L^2\).

Apply PMF7 at all rational times in \([0,T]\), including the integer endpoint \(T\), and remove their countable union of spatial null sets. For the resulting continuous time paths,
\[
 h(x)^2\ge u(x,t)^2\ge u(x,T)^2>0
 \quad(0\le t\le T).                                               \tag{PMF9}
\]
The inequalities extend from rational to all times by continuity. Since \(u(x,0)=h(x)>0\), no such path changes sign. Taking the countable intersection over integer \(T\) proves a single almost-everywhere version with
\[
                   0<u(x,t)\le h(x)\quad(0\le t<\infty).          \tag{PMF10}
\]
No analyticity in the spatial variable or pointwise inverse covariance has entered.

Fix any \(t\). The set \(\{\varphi u_t:\varphi\in C_c,\ \varphi\ge0\}\) is dense in \(L^2(dx)_+\). Indeed multiplication by \(u_t\) is an isometry from \(L^2(u_t^2dx)\) onto \(L^2(dx)\), and nonnegative compact continuous functions are dense in the positive cone for that finite Radon measure. Since \(R_t\) is bounded, the second line of PMF6 therefore extends to
\[
          \langle f,R_tg\rangle\ge0\qquad(f,g\in L^2(dx)_+).
                                                                    \tag{PMF11}
\]
Self-duality of the positive cone gives \(R_tg\ge0\). This proves the first part of the theorem, including any possible initial nullspace of \(K\).

## 4. The source transform and its possible projection factor

The measure \(m\) is finite, positive on every nonempty open set, and equivalent to Lebesgue measure. Since \(h>0\), multiplication by \(h\) really is unitary onto all of \(L^2(dx)\), even though \(h^{-1}\) need not be bounded. PMF5 and PMF10 imply
\[
 tR_th=h-u_t,\quad
 0\le tV_t1=1-u_t/h\le1,\quad V_t=U^{-1}R_tU.                      \tag{PMF12}
\]
Together with PMF11, this makes \(tV_t\) a positive contraction on \(L^\infty(m)\). It is a self-adjoint \(L^2(m)\) contraction by the scalar bound \(t\lambda/(1+t\lambda)\le1\). Direct spectral multiplication gives the resolvent identity
\[
           V_t-V_r=(r-t)V_tV_r\qquad(t,r>0).                       \tag{PMF13}
\]
Let \(P\) be the orthogonal projection onto \((\ker K)^\perp\). The spectral theorem, with dominated convergence, gives
\[
 Q:=\operatorname*{s-lim}_{t\to\infty}tV_t=U^{-1}PU,\quad
 Q\ge_{\rm order}0,\quad Q^2=Q=Q^*,\quad Q1=1.                    \tag{PMF14}
\]
The last equality uses \(h\perp\ker K\), which is already paid in PMF1. Strict positivity of \(h\) alone would not imply \(P=I\).

We record explicitly what such a projection means. A positive unital orthogonal projection on \(L^2(m)\), with \(m\) finite, is conditional expectation onto a completed sub-sigma-algebra \(\mathcal A_0\). To see this without assuming it, positivity applied to \((f-c)^2\) for rational \(c\) yields
\[
                       Q(f^2)\ge(Qf)^2                           \tag{PMF15}
\]
for bounded real \(f\). If \(Qf=f\), both sides have the same integral because \(Q^*1=1\); therefore \(Q(f^2)=f^2\). Polarization makes the bounded fixed functions an algebra. Uniform approximation and then bounded monotone limits show that this algebra contains the bounded functions measurable for the sigma-algebra it generates. Its \(L^2\) closure is the entire range of \(Q\): for an arbitrary fixed \(f\in L^2\), the bounded fixed functions \(Q((-n)\vee(f\wedge n))\) converge to \(f\) in \(L^2\). Thus \(\operatorname{Ran}Q=L^2(\mathcal A_0,m)\), and the orthogonal projection is the stated conditional expectation.

This describes, rather than silently discards, the only possible zero-space factor.

## 5. The actual translation kernel separates all spatial points

We now use a second physical property beyond the abstract Laplace representation. CT3 is the all-real-scale estimate
\[
 G(z)\le\frac{C\lambda_R}{R^2(1+|z|_\infty)}
       \quad(|z|_\infty\ge R,\ R\ge R_0).                          \tag{PMF16}
\]
It follows in CT from the sliding infrared susceptibility comparison and MMS averaging. Multiplying by \(R^3/\lambda_R\), taking grid points approaching any fixed nonzero \(x\), and using NKO5's locally uniform interpolation limit proves
\[
 0\le\kappa(x)\le C/|x|_\infty\quad(|x|_\infty\ge2).
 \quad\text{In particular}\quad \kappa_P(y)\longrightarrow0
                         \text{ as }|y|\longrightarrow\infty.     \tag{PMF17}
\]
Grid rounding changes only a fixed constant. This uses CT's actual kernel bound; the bounded far envelope in NKO5 alone would not suffice.

The function \(\kappa_P\) is nonzero as a locally integrable function, since the integral operator \(K\) has norm one. Choose a countable family \(\{\psi_j\}\subset C_c^\infty(\mathbb R^2)\) dense in the uniform test norm on a fixed countable exhaustion by compact supports. Put
\[
 f_j(y)=\psi_j(y)/\sqrt{a(y)},\qquad
 J_j(x)=\frac{(Kf_j)(x)}{h(x)}
       =\sqrt{\frac v\theta}\,
          \frac{(\kappa_P*\psi_j)(x)}{b_P(x)}.                     \tag{PMF18}
\]
Every \(f_j\) is in \(L^2(dx)\). The displayed convolution is continuous (indeed smooth) because \(\kappa_P\) is locally integrable and has a bounded far tail. Since \(b_P\) is continuous and everywhere positive, each \(J_j\) is continuous. Also \(J_j\in L^2(m)\) and is fixed by \(Q\): \(Kf_j\in(\ker K)^\perp\).

These functions separate points. Suppose \(J_j(x)=J_j(x')\) for every \(j\). Density on compact supports gives equality for all compact smooth tests, so the two row distributions agree:
\[
 \frac{\kappa_P(x-y)}{b_P(x)}
   =\frac{\kappa_P(x'-y)}{b_P(x')} .
\]
If \(x\ne x'\), put \(d=x'-x\) and \(c=b_P(x)/b_P(x')>0\). This equality says
\[
             \kappa_P(z+nd)=c^{-n}\kappa_P(z)
             \quad(n\in\mathbb Z)                                \tag{PMF19}
\]
as locally integrable distributions. Choose a nonnegative compact smooth test \(\chi\) with \(I=\int\kappa_P(z)\chi(z)\,dz>0\). PMF17 gives
\(\int\kappa_P(z+nd)\chi(z)\,dz\to0\) as \(n\to+\infty\) and as \(n\to-\infty\). PMF19 would make these integrals \(c^{-n}I\), which cannot tend to zero in both directions for any \(c>0\). This contradiction proves separation. No evaluation on an exceptional kernel diagonal was required.

For completeness, countably many continuous point-separating functions generate the Borel sigma-algebra here. The map \(J:x\mapsto(J_j(x))_{j\ge1}\) is a continuous injection into the Hausdorff product \(\mathbb R^{\mathbb N}\). If \(F\subset\mathbb R^2\) is closed, write it as the union of its intersections with closed integer balls. Each intersection is compact; its image under \(J\) is compact and hence closed in that product. Thus \(J(F)\) is Borel and \(F=J^{-1}(J(F))\). Closed sets generate the plane's Borel sigma-algebra.

Each \(J_j\), as an \(L^2\) fixed function, is \(\mathcal A_0\)-measurable modulo \(m\). Their countable family therefore puts all Borel sets in the completed \(\mathcal A_0\). The preceding projection characterization gives
\[
                         Q=I,\qquad\ker K=\{0\}.                 \tag{PMF20}
\]
This is conditional faithfulness from the actual occupation law and the actual translation kernel. It is not a general consequence of covariance convergence or of a positive source.

## 6. The resulting Dirichlet form and the finite-energy source

With PMF20 established, \(K^{-1}\) is a positive self-adjoint operator on its dense spectral domain. For \(s>0\) define
\[
 T_s=U^{-1}e^{-sK^{-1}}U
       =\operatorname*{s-lim}_{n\to\infty}
                  \bigl[(n/s)V_{n/s}\bigr]^n .                   \tag{PMF21}
\]
On an eigenvector of positive eigenvalue \(\lambda\), the scalar multiplier on the right is \((1+s/(n\lambda))^{-n}\), which tends to \(e^{-s/\lambda}\); dominated convergence proves the strong identity. Every factor is positive and an \(L^\infty\) contraction by PMF12. The limiting operators share those properties. Spectral calculus gives self-adjoint \(L^2\) contraction, the semigroup identity and strong continuity at zero on the whole physical \(L^2(m)\).

The standard symmetric sub-Markov semigroup/form implication [BD] now makes the associated closed form Dirichlet. In the present spectral representation it is exactly PMF4. Equivalently, the positive symmetric transition measure for \(T_s\) expresses \(\langle f,(I-T_s)f\rangle\) as a nonnegative weighted difference-square integral plus a nonnegative killing term. A normal contraction decreases both; division by \(s\) and the spectral form limit give the contraction inequality. This is the standard functional-analytic step, not an additional Ising estimate.

The domain is dense because finite spectral sums are dense and \(U\) is unitary. PMF1 gives \(1\in\mathcal D(\mathcal E_h)\) and
\[
                     \mathcal E_h(1)=\|\xi\|^2=1-p_0.             \tag{PMF22}
\]
For \(f\ge0\) in the form domain, \(T_s1\le1\), so
\[
 \mathcal E_h(1,f)
    =\lim_{s\downarrow0}s^{-1}\langle1-T_s1,f\rangle_m\ge0.        \tag{PMF23}
\]
The mixed spectral limit follows by the form Cauchy–Schwarz inequality. This is a positive finite-energy source functional; it does not require or assert that \(K^{-1}h\) is an \(L^2\) vector.

## 7. Attribution, chronology and the remaining research obligation

The finite positive-initial-potential sign mechanism, the finite source transform and the distinction between a Markov occupation potential and locality are already explicit in unit 3.3.2's CMG. PMF is not a priority claim for that general mechanism. NKO is the essential prior payment of the continuous physical multiplication representation, norm-compact covariance, strong original source and actual positive limiting measure. CT3 supplies the additional spatial decay. The proof here addresses the infinite-dimensional sign, possible projection factor and separation steps without assuming an inverse applied to the source.

The preparation pin was actual main 8d28306791611d3bb327ae53512d990663e1110c, whose complete 5,375-entry recursive tree was read at this continuation. NKO's pending ICM/PFI directions, as described in its review, were not available as proof inputs in that tree; this absence is not a novelty or priority argument. Any subsequently published overlapping result must be credited when the batch is integrated.

Before author freeze the branch was refreshed to 8f7f2fbec4e4449dba2194ac0915bdc8f4578c5e. Its sole intervening CAP commit adds same-unit finite-tree capacity/fee research and source intakes, preserving the preceding batch 90. That new research was not read as an input to this proof; its records must be preserved and assessed separately at integration.

The author's fresh full mathematical readings for this draft are NKO 1–373 and CMG 1–270. CT 1–110 was freshly read, including its complete used CT3 proof. NKO's review 1–75 and 140–205 was freshly read for its adopted hypotheses, inverse form and limit-order boundaries; earlier complete review reading was retained in the continuation summary and is not relabeled as a fresh read. CMG's complete review was fetched and identity-bound but is not represented as freshly semantically read here. The exact source ledger records these distinctions. [BD] was read directly at its definitions, semigroup/form theorem and forward proof, rendered lines 11–139, with the Euler formula at 141–184 inspected. No full paper audit is claimed.

The prospective reviewer review_native_initial_cost previously supplied NKO source intake and identified the still-open hard-plane recovery gap; that is disclosed preparatory context. They received none of the new PMF proof before author freeze and supplied no step of it. RLS's independent random-plane manuscript and its ongoing review are not premises here. No contributor helper or mathematical program was executed to verify this proof.

To advance the original problem further, one still needs a lattice mechanism controlling the relevant original information or capacity, or one excluding all candidate deficit-zero structures, and then the independent full-limit and conformal requirements. PMF has supplied a Markov restriction; nonlocal Markov kernels are compatible with such a restriction, as CMG's fractional comparison illustrates. Neither that comparison nor PMF is a counterexample for the prescribed critical Ising model.

## References

[NKO]: https://github.com/TheorySwampland/ising-model/blob/8d28306791611d3bb327ae53512d990663e1110c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-continuum-operator-compactness.md
[CMG]: https://github.com/TheorySwampland/ising-model/blob/8d28306791611d3bb327ae53512d990663e1110c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/positive-potential-resolvents-and-markov-boundary.md
[CT]: https://github.com/TheorySwampland/ising-model/blob/8d28306791611d3bb327ae53512d990663e1110c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md
[BD]: https://fabricebaudoin.blog/2025/01/11/lecture-3-markov-semigroups-and-dirichlet-forms/

The named repository inputs NKO, CMG and CT refer to the immutable references above. The direct primary [BD] is Fabrice Baudoin's 2025-01-11 lecture, “Markov semigroups and Dirichlet forms”; only the stated standard implication is used. Exact author-object freezing, nonauthor review and repository publication are separate recorded acts.
