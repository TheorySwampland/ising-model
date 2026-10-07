# Independent review of the late replica-deletion iteration

Date: 2026-10-07 UTC. Reviewer: current_batch17, Ising unit 3.3.2. The three peer files were read completely from the root-supplied, blob-verified snapshot at remote head 874d79e46dae54191e2227a9a500a8901da04b24. The peer manuscript itself records the earlier mathematical baseline 24ec79bc14b0d014a86616548f0d9550ccb45df8. These are different provenance fields. No peer file, repository path or checker was changed or executed.

## 1. Verdict and inspected identities

The finite replica-difference identity, exact sixth-order balance, factor-four annealed raw-defect bound, two distinct deletion recurrences, final-union Wasserstein estimate, and stated fixed-source limiting scopes pass independent reconstruction. The general Lee–Yang product proof needs the finite-source qualification detailed in section 4; the bounded finite-source case used by every new inequality is independently closed there.

| Peer input | Bytes / lines | Git blob |
|---|---:|---|
| replica-deletion-iteration.md | 18375 / 278 | 1f86ff555e55b3428ede262d2fde9a10c2028ce3 |
| review-replica-deletion-iteration.md | 6289 / 37 | 77bb618bf803567ccbf83475fd828a825e6a1bcf |
| replica-deletion-iteration-sources.json | 5736 / 106 | b428be79667f7bc52ca36a0d21d4404e3853d62d |

The peer review is explicitly self-review. Its reported finite checker runs were read as a provenance claim only; this independent review neither ran nor certified those checks.

## 2. Complete difference law and original normalization

With \(V=E_HM_w^2>0\), the actual \(Q_H\) law samples an ordered pair with mass \(w_aw_bG_H(a,b)/V\), then its pair-sourced plus independent vacuum total component. Its intrinsic component factor is
\[
Q_H(S)=\frac{B_w(S)Z_{H\setminus S}(\varnothing)^2}
{VZ_H(\varnothing)^2}.
\]
The current partitions in this expression are not spin partitions.

For two original replicas, partition the vertices into their agreement set \(P\) and disagreement set. Their interaction is exactly \(2K\) separately on the two induced regions, with cancellation of every crossing interaction. The source sum is \(2M_{w|P}\); their difference vanishes on \(P\).

For a connected spanning current on \(S\), the incidence map on individual edge copies has rank \(|S|-1\). Exactly a fraction \(2^{1-|S|}\) of its colors have first boundary \(a\triangle b\) and second boundary empty. Thus its connected \(2K\) weight is \(2^{|S|-1}B_w(S)\). A singleton has rank zero and gives the same formula. Repeated marks retain their ordered occurrences.

Decomposition at the first marked component produces the coefficient \(2^{2|S|-1}B_w(S)\). Multiplication by the initial source-square factor \(2/V\), followed by conversion of both remaining spin partitions, cancels all powers of two and gives precisely \(Q_H(S)\). This reconstructs the peer's full finite identity
\[
E_{Q_H}E_{H\setminus S}^{\otimes2}F(\tau-\tau')
=
E_H^{\otimes2}\!\left[
\frac{(M_w(\sigma)+M_w(\sigma'))^2}{2V}
F(\sigma-\sigma')
\right].
\tag{R1}
\]
The weight is nonnegative and its mean is one because both original source means are zero. No final model has changed coupling from \(K\) to \(2K\); the latter was a summation device.

The two lower replicas are independent conditional on the SAME hole. Their annealed law generally is not a product. R1 identifies the complete difference field, not either single deleted field and not a joint hole/replica law. The normalization remains \(V_H\).

## 3. Coefficients and both genuine iterations

For a real signed field \(h\), exponential testing in R1 gives
\[
E_Qf_{H\setminus S}(h)^2
=f_H(h)^2\frac{\operatorname{Var}_{H,h}(M_w)}{V}.
\]
The original tilted means cancel between \(h\) and \(-h\). This is an average with the original \(Q_H\), and does not say each deleted ratio is bounded by one.

For \(h=tw\), the entire numerator is \(ff''-(f')^2\). Direct coefficient expansion gives
\[
[t^2]\frac{ff''-(f')^2}{V}=\frac{\mu_4-V^2}{2V},\qquad
[t^4]\frac{ff''-(f')^2}{V}=\frac{\mu_6-V\mu_4}{24V}.
\]
Comparing with the squared deleted MGF gives \(E\ell=D/(2V^2)\) and
\[
E_QD_{H\setminus S}
=D+6V^2E_Q\ell^2-\frac{\kappa_6(M_w)}{2V}.
\tag{R2}
\]
The minus sign and factor \(2V\) are correct. The scalar sign from section 4 and \(0\le\ell^2\le\ell\) yield \(E_QD_{H\setminus S}\le4D\). This bounds the RAW defect, not its ratio with a random remaining variance.

At every actual remainder, the same theorem applies to its inherited nonnegative coefficients and its own pair normalizer. If \(\Delta_j=V_j-V_{j+1}\),
\[
E[D_{j+1}\mid\mathcal F_j]\le4D_j,\qquad
E[V_j^2-V_{j+1}^2\mid\mathcal F_j]=D_j-E[\Delta_j^2\mid\mathcal F_j].
\]
Summation gives exactly \(E\ell_m\le\min\{1,2(4^m-1)\delta/3\}\). The stopping threshold is \(2a-a^2\), from \(1-(V_m/V)^2\). Absorbed states avoid all zero denominators. The stated compensated process has the nonpositive drift in the manuscript; it is not itself nonnegative.

The accepted packing is a DIFFERENT subprobability: multiplying by \(V_j/V\) at each step telescopes its intrinsic component weights and proves exchangeability. Its recurrences \(p_{k+1}=p_k-L_k\), \(L_{k+1}=L_k-\int\ell_k^2\,d\nu_k+e_k\) and \(e_k\le4^k\delta\) give the stated bound on \(p_k\). The exact \(p_2=1-\delta\) and \(p_3=1-3\delta-2E_Q\ell^2+\kappa_6/(4V^3)\) also check. Exchangeability plus first-marginal domination gives the claimed marginal TV bound; neither experiment becomes independent.

## 4. Primary sixth-sign audit and finite-source repair

The published [Newman–Wu article](https://link.springer.com/article/10.1007/s00220-019-03453-0), DOI 10.1007/s00220-019-03453-0, was freshly read at section 1's weighted Ising statement, Definition 6, and Proposition 13 with its entire displayed proof. The exact published proposition number is 13. Section 1 explicitly requires nonnegative source coefficients. The proof of the original multivariate Lee–Yang theorem is not reproduced there and was not freshly reread in this audit.

A qualification is necessary: the displayed Proposition 13 proof moves from an order-at-most-two growth bound directly to a genus-one factorization with \(\sum|z_j|^{-2}<\infty\). That summability does not follow from the growth order alone. The general order-two argument is not being certified as complete by this review.

Every new iteration step instead has a bounded finite-spin source. Independently,
\[
|f(z)|\le e^{\|w\|_1|z|}.
\]
The order is at most one, so Hadamard factorization has a linear exponential prefactor and genus at most one, with \(\sum|z_j|^{-2}<\infty\). The weighted Lee–Yang property puts zeros at pairs \(\pm iy_j\). Pairing their canonical factors cancels their exponentials; symmetry removes the linear prefactor and \(f(0)=1\) fixes the constant. Hence
\[
f(z)=\prod_j(1+r_jz^2),\qquad r_j=y_j^{-2}\ge0,\qquad \sum_jr_j<\infty.
\]
This closes the required finite-source case, with \(B=0\). Zero coefficients follow by finite source continuity and Hurwitz; \(f(0)=1\) rules out the identically zero limit. The locally convergent logarithmic expansion at zero gives
\[
\kappa_6(M_w)=6!\,\frac13\sum_jr_j^3=240\sum_jr_j^3\ge0.
\tag{R3}
\]
This is a scalar statement for the same nonnegative \(w\). It supplies no sixth-order tensor positivity, no signed-source version, and no deterministic coupling monotonicity. The peer's finite conclusion therefore remains valid without importing the unresolved CJN claim or endorsing the general order-two shortcut.

## 5. Final union and fixed-lattice passage

The exact-envelope FK sign-selector lemma was reread in the prior peer proof. It constructs both correct spin marginals, with envelope squared error exactly \(V-V_{A_m}\), and simultaneously controls every signed probe dominated by that deterministic envelope. Applying it ONCE to the final union proves the displayed Wasserstein bound with the ORIGINAL \(\sqrt V\).

Conditional selection of this coupling given the deletion history leaves its upper field with the same original \(H\) law for every history, so that field is independent of the history. This validates the stated adaptive probe scope. It would fail without the deterministic envelope. Fixed mixed moments follow by the original Wick budgets and a telescoping/Cauchy–Schwarz estimate; full field TV is not asserted.

For a fixed finite source and fixed integer \(m\), outer exhaustion passes the original second, fourth and sixth moments. Deleted finite-source variables remain bounded, so subsequential deleted-law limits and the stated limsup bounds need no unique infinite random-domain law. The growth of \(m=m_N\) is taken after this fixed-\(N\) passage. A Gaussian source would additionally require its \(\ell^1\) source truncation; that extra extension is not silently included in the peer's explicitly finite-source passage.

The final tilted-limit formula uses joint original convergence including the deletion source and uniform integrability of its square. Both are necessary. In a centered jointly Gaussian limit, the source sum is independent of the entire difference vector; this explains the special Gaussian case without identifying a non-Gaussian single deleted field.

## 6. Direct interface with AC; relation to CP and HI43

For an arbitrary signed finite probe \(h\), write \(X=M_w\), \(Y=M_h\), \(V_h=EY^2\), and \(C=EXY\). Testing R1 with \((M_h(\tau)-M_h(\tau'))^2\), or differentiating its real-field identity twice, gives
\[
E_QV_{h,H\setminus S}
=V_h-\frac{D(w,w,h,h)}{2V}
=\frac{E[X^2Y^2]/V+V_h-2C^2/V}{2}.
\tag{R4}
\]
If \(C=0\), the retained DSS slice positivity and the elementary nonnegative mixed moment imply
\[
\boxed{\frac12V_h\le E_QV_{h,H\setminus S}\le V_h.}
\tag{R5}
\]
For AC's \(V=1\), \(h=fr\), \(E_\nu r=0\), this is precisely the same cumulant identity behind the centered half-contraction. The scalar moment expressions pass at fixed source before a growing-scale limit. A later deletion need not preserve the original orthogonality, so R5 is not being multiplied along a fixed probe without recentering and further control.

| Compared mechanism | What the late peer result supplies | What remains absent |
|---|---|---|
| CP full interior-count revelation | A different, valid fresh-law deletion of whole components, whose sampled crossing counts are zero | Closure of the original fixed-pair law after a spatial cut; CP's area-order interface sources remain |
| HI43 higher colored insertion | Scalar annealed defect and spin difference-field identities after \(Q_w\)-averaged holes | A uniform bound for arbitrary retained-current exterior \(F\), the joint \(H_q\) deletion records, or the complete signed \(\mathscr R_{x,4}^\Gamma\) |
| AC endpoint compression | R4–R5 give an exact one-step annealed covariance interpretation | A relation between deletion count and a change of original Gaussian lattice scale; integrable forcing for that scale evolution |

Complete-component deletion avoids cut ports because it changes to a genuinely fresh free induced model. It is not conditioning the retained exterior color of the original experiment. The \(\log(1/\delta)\) deletion horizon is conditional on a vanishing-defect branch; no spatial lower bound shows those dependent components remove a fixed covariance fraction. The late package therefore does not prove HI43, fixed pure-power normalization, full-sequence convergence, or a non-Gaussian conformal limit.

All source partitions and normalizers used in this review were checked algebraically. No mathematical script was run. The companion JSON records exact file identities, fresh primary reading scope, the finite-source qualification, and the still-open interfaces.

