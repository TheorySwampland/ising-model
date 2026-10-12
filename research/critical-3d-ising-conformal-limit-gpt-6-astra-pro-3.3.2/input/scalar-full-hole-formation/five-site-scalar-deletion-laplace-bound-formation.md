# A scalar full-hole Laplace bound for at most five source sites

**Ising 3.3.2. Formation checkpoint, 2026-10-12 UTC. Author: /root/inverse_loss_frontier. The coordinating author supplied the source-versus-coupling distinction for the scalar gap and requested a bounded proof of a genuinely sufficient condition. This author derived the five-site activity proof below. Both roles are formation-side. This note has not received its own independent whole review and is not a published theorem.**

The result proves the scalar proposal left open in M Section 7 and WR46 when the nonnegative field source has support on at most five distinct physical vertices. The graph itself may have arbitrarily many vertices and cycles, and the deleted set is any genuine deterministic vertex set. The support restriction is essential to this proof: six source sites introduce a raw sixth-moment coupling derivative which is explicitly isolated below. No complete Gaussian source, critical scale, random-current inverse moment, or original non-Gaussian conformal-limit conclusion is obtained.

## 1. Model and scalar target

Let \(H=(\mathcal V,\mathcal E)\) be any finite free zero-field Ising graph with finite pair couplings \(J_e\ge0\). Missing edges may be represented by zero couplings. All variances and cumulants below are in its normalized Gibbs state. For \(f\ge0\), put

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

The upper inequality is equivalent to \(B_H(f,t)\ge B_D(f_D,t)\). The lower one follows for every nonnegative source, with no support restriction, by increasing the nonnegative couplings and then the nonnegative field coefficients from the isolated/deleted construction. It can also be obtained by the nonnegative even-moment expansion and GKS. All formulas are even in \(t\); proofs below use \(t\ge0\).

Only the following adopted finite correlation facts are needed:

1. GKS gives nonnegative zero-field even spin moments and nonnegative derivatives of every such moment with respect to a pair coupling.
2. GHS on nonnegative fields gives \(E_{H,tf}\sigma_i\le t\sum_jG_H(i,j)f_j\).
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

For the last inequality, along the field ray \(r f\), GHS says that
\(\operatorname{Cov}_{H,rf}(\sigma_i,\sigma_j)\) is nonincreasing for each \(i,j\) as \(r\ge0\) increases. Its value at zero is \(G_H(i,j)\), and the zero-field mean vanishes. Integrating the directional derivative of the magnetization from zero to \(t\) gives the displayed bound.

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
Combining FS14--15 is the upper inequality in FS3; the lower inequality was proved after FS3. Empty \(D\), empty \(C\), source sites inside or outside \(C\), and zero couplings all obey the same argument. Evenness supplies negative \(t\). \(\square\)

No feature of this proof requires the removed set to be connected, a leaf, an articulation branch, or a particular current component. Consequently it applies pointwise when such a set happens to be the complete component of an actual current sample on the finite graph. That observation changes neither the source restriction nor any probability law, and gives no inverse-moment estimate.

## 5. The first unproved activity coefficient is at six sites

For a six-set \(A\), the direct normalized-activity extension would need

\[
 \dot G_J(A)
   \le\sum_{\{i,j\}\subseteq A}
           \dot G_J(i,j)G_J(A\setminus\{i,j\}).
 \tag{FS16}
\]

If this analogous inequality were available for every even source set, the same argument would bound the derivative of the full activity FS6: for each pair, the remaining sum would be \(A_J(u)\) restricted to subsets avoiding that pair, hence at most \(A_J(u)\). That would prove the full-source version of FS13. No such all-even recursion is assumed.

There is an exact sixth-order way to display the new term. Write \(\kappa_{6,J}(A)\) for the sixth spin cumulant at the six distinct sites, and \(K_{4,J}(Q)\) for a four-subset. The moment-cumulant relation is

\[
 G_J(A)=\sum_{\text{pairings }P\text{ of }A}
                          \prod_{\{i,j\}\in P}G_J(i,j)
       -\sum_{\substack{Q\subseteq A\\ |Q|=4}}
                          K_{4,J}(Q)G_J(A\setminus Q)
       +\kappa_{6,J}(A).
 \tag{FS17}
\]

Both sums have fifteen terms. Differentiate and subtract the right side of FS16. Differentiated pair products cancel with the pairing part of the remaining four-point moments; the terms with \(\dot G_J(A\setminus Q)K_{4,J}(Q)\) cancel as well. The exact residue is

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
 \tag{FS18}
\]

Thus FS16 would follow from a specified upper bound on the derivative of the sixth cumulant by the displayed weighted derivatives of fourth deficits. The established sixth sign in DL and the fourth-order monotonicity in SB do not by themselves give that comparison. Nor may the new fixed-pair sixth upper estimate be differentiated as though an inequality at one coupling were a derivative inequality. This is the precise next term left outside the five-site theorem.

The older all-even Wick-increment comparison has Wick pair products on its lower-order side, rather than the actual raw remaining moment in FS16. Substitution of the larger Wick expression would lose the exact activity denominator in FS10--11. That older theorem is not an input to this proof or a payment of FS16.

## 6. Direct source and comparison record

The full M manuscript and the complete frozen WR author-v4 were read before this formation note. They identify the scalar gap and distinguish it from signed-kernel positivity. The helper's complete finite leaf calculation was read as a bounded comparison. Its one-interface structure is different from the arbitrary graph and arbitrary hole allowed by the present finite-support theorem.

* M, work/monotone-magnetic-loss-envelope.md: the already fully read local body has 14,534 B /396 LF and Git blob 5ed8c409e36d8b5daea4d09a66f12e1ceb75f1df. Its Section 7 leaves the general scalar ratio unpaid. This is the actual local body identity, not a newly fetched immutable remote byte identity.
* WR, intake/polarized_loss_route/weighted-root-deletion-kernel-obstructions.md: complete frozen author-v4 read, 33,780 B /452 LF, Git blob aa666b8b7a3133644d03843adb673a228d5fd607, SHA-256 03596ca509fbd855e143ae7f2fd7ef967fb90ccac264495a8bb3f5433883c7ec. WR46 identifies the same scalar proposal; its event and field-weighted matrix counterexamples are not premises of FS3 or FS13. This reading is formation source reading, not WR's independent review or adoption.
* SB, work/collision-mass-vacuum-square-remainder.md, at immutable c233313bef7baded9e03d888087008d5cdd4dbed: complete actual blob 858e202d49151814556553d45359d31920710184 was previously fetched and read in full. Section 2's self-contained fourth-order proof is the only higher-cumulant coupling sign used in FS9. Its unrelated higher-order literature ancestry is not adopted.
* DL, published at 09c566f084176504afbe206c912168f7fc8f3d99, actual canonical main blob 77b0a145a133f2b2e9c3c5d2c8269356c4e2b13e: the complete published body was read. Its sixth sign is mentioned only to delimit the unproved implication after FS18; FS1--15 require no sixth-order input.
* Helper formation note, intake/polarized_loss_route/width_successor/distributional/event-filtered-edge-kernel-counterexample.md: complete body read, including its leaf calculation and its distinction between positive physical source and a signed test probe. No helper numerical scan was rerun or adopted.
* The complete own FM main, work/physical-fk-source-mass-separation.md, was read during the bounded check. Its FM26 already supplies the original susceptibility-row single-visit identity. No such identity is relabeled as new here.

Bounded local searches found no prior five-site normalized-activity theorem in the checked own-unit bodies. This is not an exhaustive repository or literature priority claim. A bounded web search for a general correlation-increment theorem supplied no adopted theorem. The root separately reported that arbitrary individual Lee--Yang zero motion cannot be assumed monotone; no theorem or counterexample from that paper is used here.

This is a complete finite analytic proof at its stated source support. No spin enumeration, current-count cutoff, graph search or symbolic checker was executed. Text tools recover and preserve proofs and their byte identities. The full Gaussian scalar bound, actual small-loss upper estimate, uniform original inverse-loss row and original non-Gaussian conformal-limit target remain unproved.
