# A scalar full-hole Laplace bound for at most five source sites

**Ising 3.3.2. Adopted FS, from complete author v1, 2026-10-12 UTC. Author: /root/inverse_loss_frontier. The coordinating author /root supplied the source-versus-coupling distinction and requested the finite-source result; this author derived the normalized activity proof. The fixed-source infinite-volume passage was suggested during the coordinating author's formation check and is proved below. Both roles are formation-side. This complete manuscript is adopted after its own full independent review and actual full-report author acceptance, preserved in the [complete review record](review-five-site-scalar-deletion-laplace-bound.md).**

The result proves the scalar proposal left open in M Section 7 and WR46 when the nonnegative source has support on at most five distinct physical vertices. The finite graph may have arbitrarily many vertices and cycles, and the deleted set is any genuine deterministic vertex set. The same theorem passes directly to the free state of a countable locally finite graph at every fixed choice of finite ferromagnetic couplings, with any fixed induced hole, including an infinite hole. On the cubic lattice this includes each fixed finite inverse temperature and its prescribed critical free state. The source is held fixed during that passage. Six physical source sites introduce a raw sixth-moment coupling derivative explicitly isolated in Section 6; the full Gaussian source remains outside the theorem.

## 1. Model and scalar target

Let \(H=(\mathcal V,\mathcal E)\) be any finite free zero-field Ising graph, with one energy term \(J_{ab}\sigma_a\sigma_b\) for each unordered pair \(a\ne b\) and finite \(J_{ab}\ge0\). Missing edges may be represented by zero couplings; constant self-interactions are immaterial and omitted. The normalized state is proportional to \(\exp(\sum_{\{a,b\}}J_{ab}\sigma_a\sigma_b)\). For a nonnegative source \(f\), put

\[
 X_f=\sum_{i\in\mathcal V}f_i\sigma_i,\qquad
 V_H(f)=E_HX_f^2,\qquad
 L_H(tf)=E_He^{tX_f},
\]
\[
 B_H(f,t)=\frac{t^2}{2}V_H(f)-\log L_H(tf).
 \tag{FS1}
\]

If \(f=0\), all these statements have their immediate zero-source interpretation. For nonzero \(f\), let \(S=\{i:f_i>0\}\). The cardinality of \(S\) is the number of distinct physical source sites, not the number of different numerical coefficients or marked source occurrences.

For a deterministic \(C\subseteq\mathcal V\), let \(D=H\setminus C\) be the actual induced free graph, retaining every surviving coupling and every surviving coefficient \(f_D\). Its full variance deletion loss is

\[
 \Delta_C(f)=V_H(f)-V_D(f_D)\ge0 .
 \tag{FS2}
\]

The intended inequality is

\[
 \boxed{\quad
 0\le\log L_H(tf)-\log L_D(tf_D)
       \le\frac{t^2}{2}\Delta_C(f).
 \quad}
 \tag{FS3}
\]

The upper inequality is equivalent to \(B_H(f,t)\ge B_D(f_D,t)\). The lower one follows for every nonnegative source, without a support restriction, from the positive even-moment expansion and GKS; Section 4 gives its explicit cut-graph comparison. Every hole expectation here is in the actual induced free graph, not the original state conditioned on removed spins or a marginal obtained by tracing them out. All formulas are even in \(t\); proofs below use \(t\ge0\).

Only the following adopted finite correlation facts are needed:

1. GKS gives nonnegative zero-field even spin moments and nonnegative derivatives of every such moment with respect to a pair coupling.
2. GHS on nonnegative fields gives \(E_{H,tf}\sigma_i\le t\sum_jG_H(i,j)f_j\); the precise primary sign and the repeated-mark cases are described in Section 2.
3. The self-contained fourth-order comparison in SB Section 2 gives monotonicity in each pair coupling of \(K_4(i,j,k,l)=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\), including repeated labels.

No general higher-order coupling monotonicity is assumed. The adopted fourth-order input alone controls all nontrivial activity terms when \(|S|\le5\).

## 2. Removing positive source coefficients is always allowed

This step has no restriction on \(|S|\). For a fixed graph and \(t\ge0\), differentiate FS1 with respect to a nonnegative coefficient \(f_i\):

\[
 \frac{\partial B_H}{\partial f_i}
   =t^2\sum_jG_H(i,j)f_j
                       -t\,E_{H,tf}\sigma_i\ge0.
 \tag{FS4}
\]

Here is the field hypothesis and the complete integration step. In nonnegative fields, GHS says \(\kappa_{3,H,h}(\sigma_i,\sigma_j,\sigma_k)\le0\). For distinct sites this is Lebowitz's displayed (1.8), obtained from (2.3) and (2.5a), in the primary source identified in Section 7. Coincident marks cause no extra assumption: for example
\[
 \kappa_{3,H,h}(\sigma_i,\sigma_i,\sigma_k)
 =-2E_{H,h}\sigma_i\,
          \operatorname{Cov}_{H,h}(\sigma_i,\sigma_k)\le0
\]
by nonnegative magnetization and GKS; symmetry covers every repeated triple. Therefore, along the positive field ray \(r f\),
\[
 \frac{d}{dr}\operatorname{Cov}_{H,rf}(\sigma_i,\sigma_j)
 =\sum_k f_k\kappa_{3,H,rf}(\sigma_i,\sigma_j,\sigma_k)\le0 .
\]
The covariance starts at \(G_H(i,j)\), and the zero-field mean vanishes. Integrating
\[
 \frac{d}{dr}E_{H,rf}\sigma_i
 =\sum_j f_j\operatorname{Cov}_{H,rf}(\sigma_i,\sigma_j)
 \le\sum_j f_jG_H(i,j)
\]
from zero to \(t\) gives exactly FS4. All field coefficients in this argument are nonnegative. There is no signed-field ray monotonicity assertion.

Thus \(B_H(f,t)\) increases coordinatewise on nonnegative \(f\). In particular, \(B_H(f,t)\ge B_H(0,t)=0\). This is a source variation in one graph. It does not prove that \(B_H\) increases when a coupling changes. The latter assertion is the next theorem, under its explicit finite-support restriction.

## 3. Activity expansion through the fourth raw moment

For every finite set \(A\subseteq S\), write

\[
 G_J(A)=E_J\prod_{i\in A}\sigma_i,\qquad
 G_J(\varnothing)=1,\qquad
 u_i=\tanh(tf_i),\qquad u_A=\prod_{i\in A}u_i .
 \tag{FS5}
\]

Expansion of each exponential into its cosh and sinh parts, followed by zero-field spin flip, gives exactly

\[
 L_J(tf)=\left(\prod_{i\in S}\cosh(tf_i)\right)
          A_J(u),\qquad
 A_J(u)=\sum_{\substack{A\subseteq S\\ |A|\ {\rm even}}}
                                  G_J(A)u_A .
 \tag{FS6}
\]

Every coefficient and every summand in \(A_J(u)\) is nonnegative for \(t\ge0\), and its empty-set summand is one. The cosh prefactor does not depend on the couplings.

When \(|S|\le5\), FS6 has precisely the form

\[
 A_J(u)=1+\sum_{\{i,j\}\subseteq S}G_J(i,j)u_iu_j
       +\sum_{\substack{A\subseteq S\\ |A|=4}}G_J(A)u_A .
 \tag{FS7}
\]

The source coefficients may be arbitrary nonnegative real numbers. It is distinct physical sites, rather than Taylor degree in \(t\), which restricts the activity polynomial. The hyperbolic factors themselves are not truncated.

Fix any edge \(e=\{a,b\}\) and denote differentiation in its nonnegative coupling by a dot. At an absent edge use the right derivative at zero. Finite analyticity supplies that derivative, and GKS gives \(\dot G_J(i,j)\ge0\). For any four distinct sites \(i,j,k,l\),

\[
 K_{4,J}(i,j,k,l)
 =G_J(i,j)G_J(k,l)+G_J(i,k)G_J(j,l)
       +G_J(i,l)G_J(j,k)-G_J(i,j,k,l).
 \tag{FS8}
\]

The adopted fourth-order monotonicity \(\dot K_4\ge0\) therefore gives

\[
 \boxed{\quad
 \dot G_J(A)\le
   \sum_{\{i,j\}\subseteq A}
         \dot G_J(i,j)G_J(A\setminus\{i,j\}),
       \qquad |A|=4 .
 \quad}
 \tag{FS9}
\]

There are six terms on the right, one for each pair in the four-set. Differentiating the three products in FS8 gives exactly these six terms. The varying edge's own endpoints may coincide with any source sites; no disjointness between them and \(A\) is assumed.

Substitute FS9 into the derivative of FS7, and regroup by the differentiated two-point function:

\[
 \begin{split}
 \dot A_J(u)
 &\le\sum_{\{i,j\}\subseteq S}
       \dot G_J(i,j)u_iu_j
       \left[
        1+\sum_{\{k,l\}\subseteq S\setminus\{i,j\}}
                             G_J(k,l)u_ku_l
       \right] .
 \end{split}
 \tag{FS10}
\]

For each pair \(i,j\), the bracket contains only the empty summand and some of the two-site summands of \(A_J(u)\). Every omitted two-site and four-site term is nonnegative, so the bracket is at most \(A_J(u)\). As \(\dot G_J(i,j)\ge0\),

\[
 \frac{\dot A_J(u)}{A_J(u)}
     \le\sum_{\{i,j\}\subseteq S}
                \dot G_J(i,j)u_iu_j
     \le t^2\sum_{\{i,j\}\subseteq S}
                \dot G_J(i,j)f_if_j.
 \tag{FS11}
\]

The last inequality uses \(0\le\tanh(tf_i)\le tf_i\). Finally, all diagonal spin variances are one at zero field, and therefore

\[
 V_J(f)=\sum_{i\in S}f_i^2
          +2\sum_{\{i,j\}\subseteq S}f_if_jG_J(i,j),
 \qquad
 \dot V_J(f)=2\sum_{\{i,j\}\subseteq S}f_if_j\dot G_J(i,j).
 \tag{FS12}
\]

Equations FS6 and FS11--12 prove

\[
 \boxed{\quad
 \partial_{J_e}\log L_J(tf)
       \le\frac{t^2}{2}\partial_{J_e}V_J(f),
 \qquad
 \partial_{J_e}B_J(f,t)\ge0
       \quad (|S|\le5).
 \quad}
 \tag{FS13}
\]

This proves the actual normalized Laplace comparison. A raw moment increment was not divided by an unrelated partition function: the same complete positive activity \(A_J(u)\) explicitly bounds each bracket in FS10 before division.

## 4. Arbitrary deterministic holes and zero couplings

**Theorem.** For every finite ferromagnetic graph \(H\), every deterministic vertex set \(C\), every nonnegative \(f\) supported on at most five physical sites, and every real \(t\), FS3 holds.

**Proof.** Let \(H^{\rm cut}\) retain the original induced graph on \(D=H\setminus C\) and set to zero every coupling with at least one endpoint in \(C\). Keep all original vertices. Increase those finitely many cut couplings from zero to their values in \(H\), one at a time. Integrating FS13 on each finite interval gives

\[
 B_H(f,t)\ge B_{H^{\rm cut}}(f,t).
 \tag{FS14}
\]

The derivative comparison includes the right derivative at zero; ordinary finite analyticity handles each closed interval. Now reduce the source coefficients on \(C\) to zero, in the same cut graph. FS4 gives

\[
 B_{H^{\rm cut}}(f,t)
   \ge B_{H^{\rm cut}}(f1_D,t)
   =B_D(f_D,t).
 \tag{FS15}
\]

The equality follows because all other spins are isolated and have zero source. Equivalently, before source removal their contribution is the nonnegative sum
\(\sum_{i\in C}\{t^2f_i^2/2-\log\cosh(tf_i)\}\).
Combining FS14--15 proves the upper inequality in FS3. For the lower inequality, FS6 and GKS make \(L_J(tf)\) nondecreasing in every nonnegative coupling at fixed \(f\ge0\). Every factor \(\cosh(tf_i)\), each \(u_i\), and each coefficient in FS6 is also nonnegative and nondecreasing as \(f_i\ge0\) increases. Thus
\[
 L_H(tf)\ge L_{H^{\rm cut}}(tf)
       \ge L_{H^{\rm cut}}(tf1_D)=L_D(tf_D).
\]
Taking logarithms is legitimate because every Laplace transform is positive. Empty \(D\), empty \(C\), source sites inside or outside \(C\), and zero couplings obey the same argument. Evenness supplies negative \(t\). \(\square\)

No feature of this proof requires the removed set to be connected, a leaf, an articulation branch, or a particular current component. Consequently it applies pointwise when such a set happens to be the complete component of an actual current sample on the finite graph. That observation changes neither the source restriction nor any probability law, and gives no inverse-moment estimate.

## 5. Fixed finite source and an arbitrary fixed free infinite hole

**Infinite-volume theorem.** Let \(H\) be a countable locally finite graph with finite nonnegative pair couplings, let \(C\) be any fixed deterministic subset of its vertices, and let \(D=H\setminus C\) retain precisely the surviving couplings. Take the zero-field free states on \(H\) and on \(D\). For any fixed \(f\ge0\) supported on at most five distinct physical sites and any real \(t\), FS3 holds with these free-state expectations.

The set \(C\) may be finite or infinite, disconnected, or equal to the whole graph. The theorem does not require that it be a current component or that any current component be finite. If the couplings are \(J_e=\beta j_e\), fix any finite \(\beta\ge0\) throughout this statement. On \(\mathbb Z^3\) it therefore applies at each fixed subcritical, critical, or supercritical finite inverse temperature, always in the specified free state. It asserts neither uniqueness among all Gibbs states nor an identity with a plus state.

**Proof.** Choose finite vertex sets \(\Lambda_n\) increasing to the whole graph and containing the fixed support \(S\) for all sufficiently large \(n\). Use the genuine induced finite graphs
\[
 H_n=H|_{\Lambda_n},\qquad
 D_n=D|_{\Lambda_n\setminus C}=H_n\setminus(C\cap\Lambda_n),
 \qquad f_n=f,\quad f_{D_n}=f1_D
 \quad(n\ \hbox{sufficiently large}).
 \tag{FS16}
\]
The last two equalities refer to the physical finite support, embedded in the corresponding graphs. No source mass is being spread over additional sites as \(n\) grows.

For completeness, the relevant free-state convergence follows from finite GKS. For each fixed even spin set \(A\), once \(A\subseteq\Lambda_n\), the numbers \(G_{H_n}(A)\) increase with \(n\) and are bounded by one. Add the extra vertices as isolated spins and then increase their couplings to see this domain monotonicity directly. Odd moments vanish by spin flip. Every finite joint-spin probability is a finite Walsh sum of these moments, so it has a consistent nonnegative limit. This defines the zero-field free state. The limit is independent of the chosen exhaustion, since each finite vertex set is eventually contained in it and the moment limit is the supremum over finite induced supersets. The identical argument on \(D\) applies to \(\Lambda_n\setminus C\); it exhausts every finite subset of \(D\), even when \(C\) is infinite. Local finiteness also gives the Gibbs property directly: for each fixed finite region, its sites and neighbors lie in a sufficiently large \(\Lambda_n\), so its finite conditional spin kernel already has the full graph's couplings. Passing the corresponding identities against cylinder functions gives the same conditional kernel in the limiting state. This argument applies on \(D\) as well.

Now \(X_f\) has a fixed finite support and deterministic bound \(W=\sum_i f_i<\infty\). Its variance is the finite two-point sum FS12. Its Laplace transform is exactly the finite activity expression FS6, involving only subsets of \(S\). The corresponding hole expression uses \(S\cap D\). Hence moment convergence gives, at each fixed \(t\),
\[
 \begin{split}
 V_{H_n}(f)&\longrightarrow V_H(f),&
 V_{D_n}(f_D)&\longrightarrow V_D(f_D),\\
 L_{H_n}(tf)&\longrightarrow L_H(tf),&
 L_{D_n}(tf_D)&\longrightarrow L_D(tf_D).
 \end{split}
 \tag{FS17}
\]
All these are expectations in actual spin probability measures. In particular the limiting \(L_H\) is not a quotient of infinite partition functions. Spin flip gives \(1\le L_{H_n},L_{D_n}\le e^{|t|W}\), and the same bounds hold in the limits, so the logarithms converge as well.

Apply the proved finite theorem to \((H_n,C\cap\Lambda_n,f)\) and pass the two sides by FS17:
\[
 \boxed{\quad
 0\le\log L_H(tf)-\log L_D(tf_D)
   \le\frac{t^2}{2}\{V_H(f)-V_D(f_D)\}.
 \quad}
 \tag{FS18}
\]
This also passes the nonnegative full variance loss. There is no infinite-volume coupling differentiation, infinite cut-edge interpolation, susceptibility summation, or current-law limit in this proof. \(\square\)

In particular, an infinite hole has not been replaced by an increasing family of finite holes inside a fixed infinite state: both sides of the finite comparison use the actual coupled pair of induced graphs in FS16, and their limits are the intended \(H\) and \(D\) free states. The support remains the same set of at most five sites. This direct passage cannot approximate the original complete Gaussian, whose support is infinite at every fixed width.

## 6. The first unproved activity coefficient is at six sites

For a six-set \(A\), the direct normalized-activity extension would need

\[
 \dot G_J(A)
   \le\sum_{\{i,j\}\subseteq A}
           \dot G_J(i,j)G_J(A\setminus\{i,j\}).
 \tag{FS19}
\]

If this analogous inequality were available for every even source set, the same argument would bound the derivative of the full activity FS6: for each pair, the remaining sum would be \(A_J(u)\) restricted to subsets avoiding that pair, hence at most \(A_J(u)\). That would prove the full-source version of FS13. No such all-even recursion is assumed.

There is an exact sixth-order way to display the new term. Write \(\kappa_{6,J}(A)\) for the sixth spin cumulant at the six distinct sites, and \(K_{4,J}(Q)\) for a four-subset. The moment-cumulant relation is

\[
 G_J(A)=\sum_{\text{pairings }P\text{ of }A}
                          \prod_{\{i,j\}\in P}G_J(i,j)
       -\sum_{\substack{Q\subseteq A\\ |Q|=4}}
                          K_{4,J}(Q)G_J(A\setminus Q)
       +\kappa_{6,J}(A).
 \tag{FS20}
\]

Both sums have fifteen terms. Differentiate and subtract the right side of FS19. Differentiated pair products cancel with the pairing part of the remaining four-point moments; the terms with \(\dot G_J(A\setminus Q)K_{4,J}(Q)\) cancel as well. The exact residue is

\[
 \boxed{\quad
 \dot G_J(A)-
  \sum_{\{i,j\}\subseteq A}
         \dot G_J(i,j)G_J(A\setminus\{i,j\})
 =
 \partial_{J_e}\kappa_{6,J}(A)
  -\sum_{\substack{Q\subseteq A\\ |Q|=4}}
           G_J(A\setminus Q)\partial_{J_e}K_{4,J}(Q).
 \quad}
 \tag{FS21}
\]

Thus FS19 would follow from a specified upper bound on the derivative of the sixth cumulant by the displayed weighted derivatives of fourth deficits. The established sixth sign in DL and the fourth-order monotonicity in SB do not by themselves give that comparison. Nor may the new fixed-pair sixth upper estimate be differentiated as though an inequality at one coupling were a derivative inequality. This is the precise next term left outside the five-site theorem.

The older all-even Wick-increment comparison has Wick pair products on its lower-order side, rather than the actual raw remaining moment in FS19. Substitution of the larger Wick expression would lose the exact activity denominator in FS10--11. That older theorem is not an input to this proof or a payment of FS19.

## 7. Exact proof sources, actual reading, and bounded comparison

The proof uses ordinary finite GKS, GHS on nonnegative fields, and the self-contained fourth-order comparison in SB. All other references in this section delimit the scalar target or the unproved extension; their review labels are not proof premises. Peer units have equal evidentiary status. None of their files was changed.

**GHS primary.** Joel L. Lebowitz, [*GHS and other Inequalities*, Communications in Mathematical Physics 35 (1974), 87--92](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf), received September 16, 1973. The coordinating author supplied the primary PDF. This author actually read all six rendered pages, including the complete Section 2 proof, the remarks, and the references, before this formal freeze. The PDF is 545,349 bytes, SHA-256 `6a2d4be706b72c7c1a040b27ce95fbc3e65c4fa05cc975909d61801f36e51e20`.

The adopted statements are GKS (1.5), GHS (1.8), and the derivation of the latter from (2.3) and (2.5a) at \(h\ge0\). The doubled-spin proof takes \(q_i=(\sigma_i-s_i)/2\) and \(t_i=(\sigma_i+s_i)/2\); its occupation-set law is log-supermodular, and its \(q_C\) and \(t_D\) conditional expectations vary in opposite directions. Thus (2.5a) has the sign \(E[q_Ct_D]\le E[q_C]E[t_D]\), while (2.5b) has the opposite covariance sign for two \(q\) products. This is a nonnegative-field statement, not a field-sign-free third-cumulant theorem.

Two printing slips in the scanned formulas are not copied into the present normalized measures. The exponential in (2.1) is printed with \(+H(\sigma)+H(s)\), while (1.1) defines the energy with a minus sign and (1.3) correctly uses \(\exp[-H]\). The denominator in (2.10) is printed as \(Z(\widetilde A;0,2J)\); its conditional \(t\)-spin expectation, explicitly described on page 90 as having field \(2h\), requires \(Z(\widetilde A;2h,2J)\). FS uses the Gibbs convention stated in Section 1 and the displayed GHS sign, with the repeated-mark verification given in Section 2. No unproved six-point raw coupling recursion is attributed to this primary paper.

The following complete repository bodies were actually read. All immutable links identify the precise raw source; the source statements used are given in the last column.

| Complete body and immutable source | Exact identity | Adopted scope |
|---|---|---|
| [SB, collision-mass vacuum-square remainder](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-mass-vacuum-square-remainder.md) | 19,282 bytes /258 LF; blob `858e202d49151814556553d45359d31920710184`; SHA-256 `a5c07848a409b68c72ddd7ee82c1ba417df84c640c688fe0e987f818b2d65a09` | Complete self-contained Section 2 normalized four-state proof, including zero couplings and repeated labels. Its fourth-order monotonicity supplies FS9. General-order CJN ancestry is not adopted. |
| [M, monotone magnetic-loss envelope](https://github.com/TheorySwampland/ising-model/blob/33001d7c06465afb1673ad18b630f437c10499d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/monotone-magnetic-loss-envelope.md) | 14,534 bytes /396 LF; blob `5ed8c409e36d8b5daea4d09a66f12e1ceb75f1df`; SHA-256 `1666f942fef823e459fc39d6ee5e1fd9eb631fc3411d8383797263bef69d5e4d` | Section 7's unpaid general scalar-ratio proposal. The previously fully read local body was freshly fetched at this pin and matched byte-for-byte; the source identity is now explicitly pinned. |
| [Published WR, weighted root-current kernel obstructions](https://github.com/TheorySwampland/ising-model/blob/33001d7c06465afb1673ad18b630f437c10499d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/weighted-root-deletion-kernel-obstructions.md) | 34,604 bytes /452 LF; blob `70c36f1b5b7bdc8be324fc0d98b77baa1ed9fd60`; SHA-256 `eea50db8511266a1d9f3328ae8033473a1c2bb3164390f41eda3d831afae2cf3` | Complete published body freshly fetched and read after the earlier full author-v4 reading. WR46 is the same scalar target. Its signed-probe event and field-weighted matrix counterexamples do not refute this scalar positive-source statement and are not inputs to FS3. |
| [Published DL, sixth-cumulant complete deletion budget](https://github.com/TheorySwampland/ising-model/blob/09c566f084176504afbe206c912168f7fc8f3d99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/sixth-cumulant-complete-deletion-loss-budget.md) | 27,024 bytes /440 LF; blob `77b0a145a133f2b2e9c3c5d2c8269356c4e2b13e`; SHA-256 `b4a20af2e1ee43ee497a6ab079219308ab35942d8bae5e81093649be530d20c1` | Complete published body previously freshly fetched and read. Its sixth sign is mentioned only to delimit the unproved implication after FS21. The finite theorem and its direct infinite passage need no sixth-order input. |

The complete [helper formation note archived with WR](https://github.com/TheorySwampland/ising-model/blob/33001d7c06465afb1673ad18b630f437c10499d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/weighted-root-kernel-formation/event-filtered-edge-kernel-counterexample.md) was read in its actual local author body before the original FS formation freeze. Its finite leaf calculation is a bounded comparison: it uses a one-interface geometry, whereas FS permits an arbitrary graph and hole but restricts the number of physical source sites. It is not a proof premise of FS9 or the normalized activity argument. That helper's earlier numerical scans were not rerun or adopted.

Bounded local searches and these whole-body comparisons found no earlier five-site normalized activity theorem in the checked own-unit bodies. This is not an exhaustive repository or literature priority claim. A bounded web search supplied no adopted general correlation-increment theorem. The separate cactus formation announced by another author has not been read as a complete frozen proof by this author and is not an input, an independent review, or an accepted extension here. Nothing about individual Lee--Yang zero motion is used.

## 8. Formation preservation and exact exploratory history

The complete finite formation manuscript was proved, written, fully read back, frozen, and delivered to root **before** the separate six-site program was written and run. Its original bytes remain unchanged as `five-site-scalar-deletion-laplace-bound-formation.md`: 15,096 bytes /255 LF, blob `6e5816e6d8ab9abccb745b7c61ecdaa82720d025`, SHA-256 `2c85f93247307b9f199051a8445c08911fd8676eb94a4ace31577bd63851ab87`. Its statement that no mathematical program had been executed describes that completed formation stage. This formal successor adds the analytic fixed-support passage and primary-source audit after that freeze. FS1--FS15 retain the finite proof's equations; the former unproved FS16--FS18 are now FS19--FS21 so that the infinite-volume equations can appear in sequence.

The later program was one bounded exploration of the **unproved six-site** raw recursion. It used actual finite zero-field ferromagnets with rational \(\tanh J_e\), exact integer spin weights, and rational residues. It executed exactly 120 predetermined cases and stopped. Every reported residue was strictly negative, so no counterexample was found in those 120 cases. That observation is not a proof of the six-site recursion, is not validation of the five-site proof, and supplies no critical-lattice conclusion. The code, every raw record, and its original summary are preserved unchanged with their exact identities and the temporal distinction in the companion [exploration record](../input/scalar-full-hole-formation/six-site-raw-recursion-exploration-record.md). The program was not rerun for this formal freeze.

The proof of FS3, FS13, and FS18 is analytic and does not use those outputs, a current-count cutoff, numerical eigenvalues, or a symbolic/formal checker. The number of source sites, the full induced free hole, and the fixed-temperature state are explicit throughout. The general six-site raw recursion, the full Gaussian scalar ratio, an actual small-loss-tail upper estimate, a uniform upper bound for the original inverse-loss row, a positive critical Binder lower bound, and the original non-Gaussian conformal scaling-limit problem remain **OPEN**.
