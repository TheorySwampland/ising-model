# Supporting derivation: exact original source-average component factorization

**Unit Ising 3.3.2. Joint convergent derivation by /root/geometry_bridge and /root/even_source_review/bare_union_obstruction on 2026-10-12 UTC. This supporting note is written by the latter agent. It is an author-side derivation and audit, not an independent nonauthor review. The general candidate manuscript is owned by /root/geometry_bridge.**

The two agents arrived at the same component factorization before receiving each other's derivation. This note records the full-positive-integer-current calculation and its parity-support version. No numerical probe was needed or executed. A new nonauthor whole review is required for adoption.

## 1. Finite original experiment

Let \(H=(V_H,E_H)\) be any finite free zero-field ferromagnetic Ising graph, with finite \(J_e\ge0\). For an even source set \(A\), define the complete integer-current partition

\[
 z_H^A=\sum_{\partial n=A}\prod_{e\in E_H}\frac{J_e^{n_e}}{n_e!}.
 \tag{FS1}
\]

Use source sets formed by symmetric difference of the marked singleton sets, so repeated marks remain present as marked occurrences even when their parity cancels. Put

\[
 X=\sum_vw_v\sigma_v,\qquad w_v\ge0,\quad w\not\equiv0,
 \qquad V=E_HX^2>0,
 \qquad M_4=E_HX^4,\quad K=3V^2-M_4.
 \tag{FS2}
\]

Sample the original ordered pair \((a,b)\) with probability \(w_aw_bG_H(a,b)/V\), then one actual current with source \(\{a\}\triangle\{b\}\), and let \(C=C_a(n)\) be its entire positive-count component. If \(a=b\), the root remains part of the experiment although the current is a vacuum current. Terms with \(G_H(a,b)=0\) have zero prior mass and do not require a zero-normalizer current law.

Let \(D=V_H\setminus C\). The full induced-hole loss is

\[
 \Delta_H(C;w)=V-V_{H[D]}(w_D).
 \tag{FS3}
\]

The hole has the actual induced edges and the original remaining couplings; the variance is its free zero-field variance. Write \(B_+(w)=E_{\mathrm{pair},+}\Delta_H(C;w)\).

## 2. Exact exterior cancellation

For a deterministic connected vertex set \(C\ni a,b\), define

\[
 c_C^{ab}=\sum_{\substack{\partial n=\{a\}\triangle\{b\}
                   \text{ on }H[C]\\
                   \text{positive support connects every vertex of }C}}
                  \prod_{e\subset C}\frac{J_e^{n_e}}{n_e!}.
 \tag{FS4}
\]

For \(C=\{a\}\) and \(a=b\), the singleton is connected by convention. If the fixed-source root component is exactly \(C\), every current count on the cut from \(C\) to \(D\) equals zero. The inside factor is FS4, while the outside current is vacuum. Consequently

\[
 G_H(a,b)P_H^{ab}(C_a=C)
   =\frac{c_C^{ab}z_{H[D]}^\varnothing}{z_H^\varnothing}.
 \tag{FS5}
\]

No boundary cosh factor occurs here: this is the full integer-current representation, and each cut edge has count zero and weight one. Moreover

\[
 z_{H[D]}^\varnothing V_{H[D]}(w_D)
 =\sum_{i,j\in D}w_iw_jz_{H[D]}^{\{i\}\triangle\{j\}}.
 \tag{FS6}
\]

Multiplying FS5 by FS6 and summing the original ordered pair and the complete component cancels exactly the exterior vacuum partition. The remaining product consists of a connected \(ab\)-sourced current inside \(C\), a sourced \(ij\)-current outside, and zero counts on the cut. Joining these two currents gives one global current with four marked occurrences. Thus

\[
 \begin{split}
 z_H^\varnothing V\,E_{\mathrm{pair},+}V_{H[D]}(w_D)
   =\sum_{a,b,i,j}w_aw_bw_iw_j
      \sum_{\partial n=\{a\}\triangle\{b\}
                              \triangle\{i\}\triangle\{j\}}
       \omega_H(n)\,
       \mathbf1_{\{a,b\text{ in one component},\ i,j\text{ in another}\}}.
 \end{split}
 \tag{FS7}
\]

The indicator requires exactly the specified two marked components, but permits arbitrary further unmarked components. In the outside sourced current, \(i,j\) automatically lie in one component when distinct, because each positive-support component has even source parity. Coincident \(i=j\) marks belong to the same singleton-rooted component as usual. This justifies the equality with the displayed component event, including all repeated-label cases.

## 3. Three pairings and the positive four-mark remainder

A component of any current contributing to FS7 has an even number of marked occurrences. Indeed the parity of that number is the source parity sum over that component, which is zero because no positive edge leaves the component. Coincident marks count with multiplicity in this argument.

There are therefore only two possibilities for the placement of four marked occurrences: all four are in one positive component, or the occurrences occupy two components with two marks each. In the second case exactly one of the three pairings of the four marked slots matches the component partition. This statement remains valid if two or more marked vertices coincide: slots at the same vertex cannot be assigned to different components.

Define the nonnegative four-mark connection weight

\[
 R_{4,+}(w)=\frac1{z_H^\varnothing}
    \sum_{a,b,i,j}w_aw_bw_iw_j
    \sum_{\partial n=\{a\}\triangle\{b\}
                          \triangle\{i\}\triangle\{j\}}
       \omega_H(n)\,
       \mathbf1_{\{a,b,i,j\text{ all in one positive component}\}}.
 \tag{FS8}
\]

The total four-mark weight divided by \(z_H^\varnothing\) is \(M_4\). Because the mark weight is the same symmetric product \(w_aw_bw_iw_j\) for each pairing, summation over all ordered marked quadruples makes the three two-component pairing masses equal. Dividing FS7 by \(z_H^\varnothing\) gives

\[
 3V\,E_{\mathrm{pair},+}V_{H[D]}(w_D)=M_4-R_{4,+}(w).
 \tag{FS9}
\]

Combining FS2, FS3 and FS9 yields the exact identity

\[
 \boxed{\quad B_+(w)=\frac{K+R_{4,+}(w)}{3V}.\quad}
 \tag{FS10}
\]

All terms are finite original spin or current quantities. The source prior has not been changed. In particular, replacing the pair source law by one fixed endpoint pair would remove the three-pair symmetry and is not allowed.

## 4. Comparison with the original source-plus-vacuum loss

The previously established finite complete-current identity EFNR23/NW19 gives

\[
 U(w):=E_{\mathrm{pair},\mathrm{source+vacuum}}
                  \Delta_H(C_a(n_1+n_2);w)=\frac{K}{2V}.
 \tag{FS11}
\]

The same source pair and first source current can be used for the bare and union experiments. Its positive component is contained in the union component. Ferromagnetic domain comparison and \(w\ge0\) make the full deletion loss increase under this inclusion. FS10 and \(R_{4,+}\ge0\) consequently imply

\[
 \boxed{\qquad \frac23U(w)\le B_+(w)\le U(w),
           \qquad U(w)\le\frac32B_+(w).\qquad}
 \tag{FS12}
\]

The remainder satisfies \(0\le R_{4,+}(w)\le K/2\). The upper bound follows by substituting \(B_+\le U\) into FS10--FS11; it is not an additional assumed connectivity estimate.

With \(\delta=K/(2V^2)\), this says

\[
 \frac23\delta\le E_{\mathrm{pair},+}
                 \frac{\Delta_H(C;w)}{V}\le\delta.
 \tag{FS13}
\]

It pays this precise mean-loss bridge but does not supply a positive lower bound on either side.

The FS8 remainder also has an explicitly normalized original even-source interpretation. Under the ordered four-mark prior proportional to \(w_aw_bw_iw_j\langle\sigma_a\sigma_b\sigma_i\sigma_j\rangle\), followed by the original corresponding current, it equals \(M_4\) times the probability that all marked occurrences lie in one component. This is a whole unconditioned experiment. No assertion about the likelihood cost of conditioning on that event follows.

## 5. Parity support and exact representation boundary

For parity support, replace the current partition by

\[
 Z_H^A=\sum_{\substack{\eta\subseteq E_H\\\partial\eta=A}}
                  \prod_{e\in\eta}\tanh J_e.
 \tag{FS14}
\]

Summing the even and odd integer counts independently gives

\[
 z_H^A=\left(\prod_{e\in E_H}\cosh J_e\right)Z_H^A,
 \qquad G_H(a,b)=Z_H^{ab}/Z_H^\varnothing.
\]

The parity root component must be connected through odd edges; its boundary parity edges are absent. Its component factorization uses \(Z_{H[D]}^\varnothing\), and the hole variance is the same spin variance, with denominator \(Z_{H[D]}^\varnothing\). The analogue of FS6 therefore cancels that factor exactly. No cosh cut factor is imported from the full-current representation into this parity calculation.

The remainder \(R_{4,\mathrm{odd}}\) uses the indicator that all four marked occurrences lie in one odd-edge component, with FS14 weights and normalization. The same slot parity argument and three-pair symmetry give

\[
 B_{\mathrm{odd}}(w)=\frac{K+R_{4,\mathrm{odd}}(w)}{3V}.
 \tag{FS15}
\]

The actual current and its parity support can be coupled directly, so

\[
 \frac23U\le B_{\mathrm{odd}}\le B_+\le U,
 \qquad 0\le R_{4,\mathrm{odd}}\le R_{4,+}\le K/2.
 \tag{FS16}
\]

The inclusion here keeps the distinction between odd-edge and full-positive-count components; they are different random sets. Both exact factorization calculations have been done in their own normalized representations.

## 6. Passage and adoption boundaries

FS10--FS16 are finite-graph identities or inequalities. A local count limit alone does not identify a complete random component or its induced-hole variance. For any infinite-volume adoption, one needs a legitimate complete-component tightness argument, then convergence of the fixed-hole variance, and then a summable source cutoff. In the fixed-subcritical setting, the existing source-plus-vacuum one-visit bound supplies a tight component that contains both bare components.

At criticality, a possible already available route for bare components is the actual single-current-plus-independent-Bernoulli augmentation to physical FK. For a fixed pair of marks, this FK law is the original FK law conditioned on the two marks being connected; the first current's positive component is contained in that FK cluster. Critical FK nonpercolation and a fixed positive lower bound on the two-point normalizer then give the required uniform root-exit tail. This paragraph identifies the precise input and limit order; it is not a substitute for verifying that augmentation and critical nonpercolation input in the adopted repository sources.

The pair-averaged calculation does not apply unchanged to the fixed-root susceptibility source row, whose outer mark weights differ from the two field weights. It also does not give a uniform bound after conditioning on fixed rare endpoints, a rare four-source connection, or any other rare event. The comb in the companion BT note demonstrates why the fixed-endpoint qualification matters even for nearest-neighbor trees.

The author-side derivation uses no hypothesis about a scaling exponent, no continuum field limit, and no numerical evidence. It supplies a concrete bridge under the exact same-profile source average. It does not resolve the non-Gaussian conformal-limit target, and the strict nonauthor review requirement remains in force for the new general candidate.
