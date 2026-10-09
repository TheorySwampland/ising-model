# Independent review: the complete one-port curvature budget

**Unit:** Ising 3.3.9. **Batch:** 10. **Reviewer:** root, not the author of PC. **Date:** 2026-10-09 UTC.

**Decision: PASS in the stated finite and original-scale scopes.** The reviewed main is [pinned-curvature.md](../work/pinned-curvature.md), PC1--PC19, read completely together with its [author handoff](pinned-curvature.md). This is one designated full nonauthor proof review. Source reading by the author, the author's analytic sharpness example, and this review are not counted as separate additional review votes.

## 1. Frozen identity and what is adopted

| Object | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| PC main | 28,142 / 378 | 3c271bb8ccfa01ebc5bf9195ca2e789f9543ff536d0566d883bb753127964b0b | a3882433170458bad7f7f5c117c96968dea6333e |
| PC author handoff | 11,433 / 180 | eb7d18962c7e77b7de1129f69cae6023824ef8d2b5bffc737dd08c295057fa2c | 04ca1febcd2f75e6958addcc31596ca5f5aa4500 |

The new adopted result is a bound for the **whole** nonlinear response supplied by fixed one-port branches when the core couplings increase. It proves that the still-open amplitude proposed in CCR9 cannot remain positive under that proposal's own original-source allocation assumptions. The result does not bound the original normalized fourth deficit from above and does not rule out a positive deficit supplied by an interacting core.

No mathematical correction to the frozen main was required by this review. The reviewer checked the finite proof, the original-scale quantifiers, the three-spin sharpness calculation, the CCR9 substitution, and the source-overlap extension independently. No enumeration, simulation, or old diagnostic was rerun.

## 2. Actual plus pin and the conditional-variance contraction

The starting measure is an actual finite, free, zero-field pair ferromagnet; source coefficients are nonnegative. Pinning a single spin to plus has density exactly \(1+\sigma_u\) relative to that free measure. Spin-flip symmetry therefore gives
\[
 E_+M=F,
 \qquad E_+M^2=V,
 \qquad E_+M^3=E(\sigma_uM^3),
\]
including a possible physical source weight at the pin. Thus
\[
 c=V-F^2=\operatorname{Var}_+(M),
 \qquad b=3VF-E(\sigma_uM^3)-2F^3.
\]
After deleting the pinned spin, its incident couplings give nonnegative fields on the remaining graph. GHS on that genuine conditional model proves \(b\ge0\); the constant source at the pin contributes no third cumulant. This step would not hold by simply declaring an arbitrary marked-root or mixed-sign-pinned law to be a plus-pinned Ising model.

For the upper bound, the reviewer expanded
\[
 E(\sigma_uM^3)-FV
 =\sum_{a,b',c'}w_aw_{b'}w_{c'}
   \operatorname{Cov}(\sigma_u\sigma_a,
                      \sigma_{b'}\sigma_{c'}).
\]
Every term is nonnegative by the zero-field GKS inequality. Repeated labels reduce to ordinary spin products or constants and do not change that sign. Substitution gives exactly
\[
 0\le b\le2F(V-F^2)=2Fc.
\]
There is no division by \(F\), so pins outside the positive-coupling source component and vanishing branch sources are included.

PC4 also has the claimed strictness scope. Each mixed third spin cumulant under the plus pin is nonpositive by GHS. Keeping only equal-index terms gives
\[
 b\ge2\sum_{x\ne u}w_x^3G(u,x)[1-G(u,x)^2].
\]
A finite positive-coupling path gives \(G(u,x)>0\), whereas finite couplings and an unpinned spin give \(G(u,x)<1\). If no unpinned positive source belongs to the pin's component, the source is a constant plus an independent spin-flip-symmetric source and its third cumulant is zero. This proves both directions of the stated criterion. For the original degree-six model, conditioning on all spins other than \(x\) gives \(G(u,x)\le\tanh(6\beta_c)\) for \(u\ne x\); GKS comparison with a single path supplies the displayed product lower bound. These strictly positive finite quantities have no asserted uniform original-scale lower amplitude.

## 3. Exact source accounting during the core change

The branch source excludes its root. Every physical root weight is assigned to the core exactly once. Conditional on all core spins, the branches are independent, the branch mean is \(f_j\sigma_{r_j}\), and its variance is \(c_j\), independent of the sign of the root. Consequently the exact conditional mean of the whole physical source is \(\sum_i a_i\sigma_i\), with
\[
 a_i=w_i+\sum_{j:r_j=i}f_j,
\]
and the conditional variance is the constant \(\mathcal C=\sum_jc_j\).

This verifies both the identity for the actual root potential,
\(\mathsf F_\pm(i)=F_{\Gamma_\pm,a}(i)\), and the variance identity
\(V_{H_\pm}=V_{\Gamma_\pm}(a)+\mathcal C\). The effective coefficients need not be pointwise bounded by the original physical coefficients; all later original-model comparisons are made using the actual whole-graph source, not by imposing such a false effective-source comparison.

The all-real branch generating function in PC6 retains its even normalizing factor and its nonlinear odd root field. Expanding its logarithm to order four gives
\[
 D_{H_\pm}=D_{\Gamma_\pm}(a)
             +4\sum_j b_j\mathsf F_\pm(r_j)
             -\sum_j\kappa_{4,j}^+.
\]
The last sum has no assumed sign. It cancels in a core comparison because branch laws and source coefficients are fixed. Hence
\[
 \mathfrak B_H
 :=\Delta D_H-\Delta D_\Gamma(a)
 =4\sum_j b_jd_{r_j},
 \qquad d_i=\mathsf F_+(i)-\mathsf F_-(i)\ge0.
\]
The last sign follows from a monotone change of core couplings with the same nonnegative effective source.

Each branch has its isolated free marginal at zero field even when the rest of the core is present: integration through its sole attachment changes only a spin-flip-even constant. GKS for the other source terms therefore gives \(\mathsf F_-(r_j)\ge f_j\). Thus
\[
 f_jd_{r_j}
 \le f_j[\mathsf F_+(r_j)-f_j]
 \le\mathsf F_+(r_j)^2/4.
\]
Combining this elementary optimization with the actual pin contraction proves PC9, including its constant:
\[
 0\le\mathfrak B_H
 \le8\sum_j f_jc_jd_{r_j}
 \le2\sum_j\mathsf F_+(r_j)^2c_j.
\]
The proof is valid for zero or disconnected branches and arbitrary finite one-port loopy blocks. It does not use a tree or bounded-cycle approximation.

The allocation bound \(\mathcal C\le\sum_jV_j\le V_H\) is also justified. Branch source sets are physically disjoint; their true free marginals are the ones just identified; and all omitted whole-source cross terms are nonnegative. Repeating the entire source at many marked roots would destroy this allocation and is not covered by the same argument.

## 4. The sharp constant and the original normalization

The reviewer recomputed the three-spin example without numerical evaluation. A branch leaf with weight \(A\) and transmission \(t\) gives
\(f=At\), \(c=A^2(1-t^2)\), \(b=2A^3t(1-t^2)=2fc\).
Changing a separate core transmission from zero to \(s\), with core-source weight \(B\), gives \(d_r=sB\) and \(\mathsf F_+(r)=At+sB\). At \(sB=At\), the exact correction is
\[
 4bd_r=8A^4t^2(1-t^2)
       =2\mathsf F_+(r)^2c.
\]
This verifies sharpness of the finite constant two. It does not prove sharpness of the large-scale decay rate for smooth original sources.

The original-scale passage uses the already established interfaces
\[
 V_N\asymp_fN^3\chi_{\lceil N\rceil},\qquad
 \Phi_N:=\sup_xF_N(x)\le C_f\chi_{\lceil N\rceil},
 \qquad \chi_n\le Cn^2.
\]
The inherited all-vertex potential estimate is the convolution-square estimate in MT29--MT31, not a pointwise radial-monotonicity assertion. These original two-point interfaces and their use in CCR7 were previously reviewed; the present review does not pretend to re-establish the primary infrared theorem from scratch.

For every finite retained nearest-neighbor graph with \(0\le J_e\le\beta_c\) and physical source \(0\le u_N\le f(x/N)\), finite GKS followed by the fixed-source free exhaustion gives
\[
 \mathsf F_+(r_j)\le\Phi_N,
 \qquad\mathcal C\le V_{H_+}\le V_N.
\]
Roots outside the source support are allowed because \(\Phi_N\) takes the supremum over all vertices. Therefore
\[
 0\le\frac{\mathfrak B_H}{V_N^2}
 \le\frac{2\Phi_N^2}{V_N}\frac{\mathcal C}{V_N}
 \le C_f\frac{\chi_{\lceil N\rceil}}{N^3}
 \le C_f/N.
\]
The constants do not depend on outer volume, core size, branch count, attachment locations, branch depth, or internal cycle count. The decomposition may vary with \(N\), and the statement holds for every sufficiently large real \(N\). Within each comparison its branch laws and physical source are fixed. A monotone multi-stage change with that same fixed decomposition telescopes; changing the decomposition between stages needs a separate allocation.

## 5. CCR9 and the overlap budget

For a bridge branch, integrating over the bridge gives the exact component pin density \(1+t_j\sigma_{u_j}\). The reviewer checked the resulting third cumulant:
\[
 b_j=2t_j(1-t_j^2)F_j^3+t_jX_j,
 \qquad X_j=-\kappa_{3,C_j\mid u_j+}(M_j)\ge0.
\]
This is the same actual branch law used in CCR9. Therefore
\(\mathfrak B_H=Q_H+V_N^2\mathcal A_N\), where both terms are nonnegative, and PC14 bounds the **entire** remaining \(\mathcal A_N\) by \(C_f\chi_{\lceil N\rceil}/N^3\). The previously unpaid positive original-scale curvature input is impossible within this specific fixed one-port allocation.

The old lower transfer \(K_N\ge\mathcal A_N\) remains valid. An upper bound on \(\mathcal A_N\) supplies no upper bound on \(K_N\). In particular \(\Delta D_\Gamma(a)\) has not been bounded away or discarded.

PC17--PC19 are valid as numerical bounds for a finite nonnegative sum of separate comparisons. The pointwise source-pair inequality
\[
 \sum_{k,j}\theta_kv_{k,j}(x)v_{k,j}(y)
 \le L_Nw_N(x)w_N(y)
\]
can be multiplied by the nonnegative original two-point function and summed. Free comparison then gives \(\sum_k\theta_k\mathcal C_k\le L_NV_N\). The preceding curvature bound yields
\[
 \frac{\sum_k\theta_k\mathfrak B_{H_k}}{V_N^2}
 \le C_f L_N\chi_{\lceil N\rceil}/N^3.
\]
For a single source partition, the left source-pair sum is bounded by the product of the total physical coefficients, so \(L_N\le1\); a convex combination preserves this. A numerical correction of order \(\varepsilon V_N^2\) requires \(L_N\ge c_f\varepsilon N^3/\chi_{\lceil N\rceil}\). The manuscript correctly does not turn this necessary cost into a sufficient construction or authorize adding overlapping lower certificates.

## 6. Sources, independence, and remaining scope

The author fully read the four pinned-law / deletion-law peer objects listed in the handoff, at immutable checkpoint 1b13e762a9e22e6ad3301324844fcd07a5fa73c1. This reviewer read the author's complete scope and attribution record, but did not independently reread those four peer manuscripts or their full random-current ancestry. They are not premises of PC1--PC19. The finite spin proof above was reviewed independently using the actual pin density, GKS, GHS, and the inherited original two-point interfaces. No fresh primary-GHS proof review is claimed.

The loose estimate \(b\le2FV\) and the peer's whole-source pin identity are explicitly credited as existing material. PC's sharper conditional-variance accounting and its consequence for the full fixed-branch curvature are the adopted advance. A peer construction that gives the same whole source to each marked root has no disjoint variance budget and is not excluded by PC14.

A branch meeting the core at multiple sites can change its marginal when the core changes. Its conditional variance need not be constant, and mixed-sign pin sectors need not satisfy the single-plus-pin contraction. The proof does not cross that boundary. The interacting core response and a valid source-reuse allocation remain possible research targets, subject to the earlier separate cactus and block-rank obstructions.

The full [input/problem.md](../input/problem.md) is unchanged and unresolved. PC supplies neither a positive original normalized fourth deficit nor a bounded original normalized Lee--Yang zero. It makes no claim of a full field limit, uniqueness of scaling limits, or conformal covariance.
