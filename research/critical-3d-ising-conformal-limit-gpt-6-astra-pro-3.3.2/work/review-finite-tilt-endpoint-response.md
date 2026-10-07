# Independent review of the complete real-tilt endpoint response

Adoption record: root read this complete independent review and retained it in research batch 18. The original review below was written outside the repository before adoption; its inspected main-proof hash still matches the published manuscript.

Date: 2026-10-07. Reviewer: peer-unit audit branch, independent of the root author and the source-audit branch that supplied the sharpened centered lower bound. Target: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/finite-tilt-endpoint-response.md`, complete Sections 1–8, reread after the score-domain repair. Exact reviewed byte count: 17738. SHA-256: `f971e74da1264dd7f8fed1425168989c6f9f79b1f5fa6ff11ae2577fadef279f`. Git blob SHA-1: `415f7e1f84f41b008b0abd9bc1652aef60f71051`. This record is outside the repository pending root adoption.

## 1. Review decision

The finite-tilt theorem, its constants, calibration, fixed-source completed-domain passage, and the distinction from a scale transition are correct under the stated nonnegative source and actual covariance normalization. The requested path-domain clarification is incorporated in the inspected final text: the general path explicitly assumes \(a_\tau=f'_\tau/f_\tau\in L^2(\nu_\tau)\), and the text states why \(f'_\tau\in\ell^1\) alone would not imply it. The actual Gaussian path satisfies the additional condition. FT23 also makes sense as an absolutely convergent \(L^1(\nu)\) pairing in a larger scope, but that extension is not needed for the present claim. No unresolved correctness issue remains within the manuscript's stated theorem scope.

The reviewed text explicitly credits PR20–PR22 of `positive-tilt-radial-response.md` for the scalar Gaussian flow. It calls FT23 a new operator representation of that existing identity. No new scale equation, dissipative sign, or Cauchy primitive is claimed. This provenance distinction is accurate.

## 2. Source and mathematical reading

The complete new file was read, together with the relevant complete finite calculations in `fourth-cumulant-matrix-and-field-comparison.md`, the earlier `centered-endpoint-contraction.md`, the coordinate definitions and factor order in `endpoint-resolvent-interface.md`, Sections 1–3 of `inverse-covariance-real-tilt.md`, PR1–PR29 of `positive-tilt-radial-response.md`, and DI1–DI15 of `deterministic-scale-interface.md`.

Ding–Song–Sun arXiv:2107.09243v3 was reopened directly. The checked primary statement is Corollary 1.3: arbitrary real external fields give the entrywise covariance maximum at zero, on any finite ferromagnetic pair graph, with any two marked vertices. Theorem 1.1 has arbitrary signed background and nonnegative increments. The inspected induction setup and conditioning step are compatible with those quantifiers. The current manuscript separately records a full primary proof audit by root/source branch; this review does not assert a second independent derivation of every scalar inequality in their Lemma 2.1. Its high-temperature spatial-mixing corollary explicitly has zero decay exponent at criticality and is not imported.

The actual Loewner consequence was recomputed rather than inferred from entrywise order. For each pair \(a,b\), a signed-field Hessian at the maximum gives \(-\kappa_4(\sigma_a,\sigma_b,M_r,M_r)\ge0\). The marked two-pin Schur complement is \((1-G_{ab}^2)(C^- - C^+)/2\). Inserting two extra ferromagnetic marked vertices with couplings \((H\pm h)/2\) proves \(C_h\succeq C_H\) when \(H\ge|h|\). Taking \(h=0,H=tf\) proves the actual FT2 Loewner bound on a nonnegative source ray. For negative \(t\), spin flip preserves the covariance. The arbitrary signed external-field theorem is used only in its legitimate scalar Hessian role.

## 3. Lower covariance reconstruction

For jointly spin-flip odd \((X,Y)\), the two independent-copy identity is

\[
 \operatorname{Var}_tY
 =\frac{E[(Y_1-Y_2)^2e^{t(X_1+X_2)}]}{2M(t)^2}
 =\frac{E[(Y_1-Y_2)^2\cosh(t(X_1+X_2))]}{2M(t)^2}.
\]

Since the original odd mean vanishes, the unweighted numerator is \(2\operatorname{Var}_0Y\); this proves FT10–FT11 with the exact \(M(t)^{-2}\) factor.

For the centered score direction \(E_0XY=0\), write \(H=E[Y^2(\cosh(tX)-1)]\). Centering gives \(E[Y\sinh(tX)]=E[Y(\sinh(tX)-tX)]\). The pointwise inequality

\[
 |\sinh u-u|\le\cosh u-1
\]

follows for \(u\ge0\) from \(e^{-u}+u-1\ge0\) and by parity for \(u<0\). Weighted Cauchy–Schwarz therefore gives

\[
 (E[Y\sinh(tX)])^2\le H(M(t)-1).
\]

Putting this into the exact tilted variance gives

\[
 \operatorname{Var}_tY\ge B/M(t)+H/M(t)^2,
 \qquad B=E_0Y^2.
\]

In particular the nonzero tilted mean is retained and bounded; it has not been dropped. Every product exists for the completed linear score because \(X\) is bounded at each fixed \(\ell^1\) source. The stronger lower bound relies on zero original covariance with \(X\), not on the tilted mean vanishing.

## 4. Operator constant and metric

The original pair law is a probability because \(E_0X^2=1\). Its endpoint transition satisfies \(0\le K\le I\), \(K1=1\), and

\[
 \|Jr\|_\pi^2=2(A+B),\qquad A=\|r\|_\nu^2,
 \quad B=\langle r,Kr\rangle_\nu.
\]

The averaged loss \(\mathsf A_z=K-z^{-1}\int_0^zK_tdt\) is positive semidefinite from Loewner order and separately has nonnegative entries from DSS/FKG. It is generally not a Markov operator. Integrating the stronger lower covariance gives

\[
 \langle r,\mathsf A_zr\rangle\le b_f(z)B-\mathcal E_z(r),
 \qquad \mathcal E_z(r)\ge0.
\]

The pair compression defined through \(\langle Jr,T_zJs\rangle=2\langle r,\mathsf A_zs\rangle\) consequently has exact upper gap

\[
 \frac{b_f(z)}2\|Jr\|^2-\langle Jr,T_zJr\rangle
 \ge b_f(z)(A-B)+2\mathcal E_z(r).
\]

This proves the factor \(b_f(z)/2\), the resolvent bound, and its source-uniform estimate with \(b_*\). The coordinate operator is \((I+K_0)^{-1}Q_0\mathsf A_z\), with factors in that order. It is self-adjoint in the pulled-back pair metric; the ordinary self-adjoint representative sandwiches the centered \(\mathsf A_z\) by \((I+K_0)^{-1/2}\). No unjustified commutation is used.

At fixed Gaussian scale, every \(\pi(u,v)>0\), so the Dirichlet gap \(A-B\) is strictly positive for a nonzero centered score. The stated Hilbert–Schmidt proof is correct: the relative kernel is \(G(u,v)/[(Gf)_u(Gf)_v]\), and \(\sum_u f_u/(Gf)_u<\infty\) follows from the single positive path lower bound \((Gf)_u\ge f_0\tanh(\beta_c)^{|u|_1}\). Compactness then upgrades pointwise strictness to fixed-scale norm strictness. No scale-uniform improvement is obtained.

## 5. Calibration and small-tilt limit

For two independent spins, \(X=(\sigma_1+\sigma_2)/\sqrt2\) and \(Y=(\sigma_1-\sigma_2)/\sqrt2\) have unit variance, are originally orthogonal, and satisfy \(XY=0\). Then \(M(t)=\cosh^2(t/\sqrt2)\), \(K_0=I\), and \(\operatorname{Var}_tY=1/M(t)\). The resulting pair operator norm is

\[
 \frac12\left(1-\frac{\sqrt2}{z}\tanh(z/\sqrt2)\right)=b_f(z)/2.
\]

Thus the actual-M coefficient is sharp over the stated finite-ferromagnet class. The example is not the critical three-dimensional model.

At a fixed source, \(K_t=K-(t^2/2)D_f+O_f(t^4)\), with \(D_f(r,s)=-\kappa_4(X,X,Y_r,Y_s)\). Integration gives \(\mathsf A_z=(z^2/6)D_f+O_f(z^4)\). The old pair compression has form \(2D_f\), so \(T_z=(z^2/6)T_f+O_f(z^4)\), with the stated coefficient. Dividing the new gap by \(z^2/6\) recovers \(A-B+2E[X^2Y^2]\) exactly. There is no missing factor two between the endpoint form and the pair-space operator.

## 6. Actual forcing and remaining scale issue

Integrating \(m_t'=C_tf\) gives \(\mathsf A_z1=1-m_z/[z(Gf)]\) and \(q_f=1-L'(z)/z\). For a variance-one path with \(f'=af\), differentiating the variance gives \(E_\nu a=0\). Therefore

\[
 \partial_\tau L(z)=z\sum_u a_uf_um_z(u)
 =-z^2\langle a,\mathsf A_z1\rangle_\nu.
\]

For \(a\in L^2(\nu)\), operator Cauchy–Schwarz gives the two FT24 bounds, including its nonnegative \(\mathcal E_z\) subtraction. The Gaussian score lies in the domain by its explicit broadening estimate, and its original spin variance is uniformly bounded by the actual fixed-ratio variance comparison. This is a magnitude estimate. It does not imply a sign of the scale derivative or an integrable tail.

The optional Lee–Yang formula is consistent: \(q_f=2z^2\sum_j\lambda_j^2/(1+\lambda_jz^2)\), \(B_f=12\sum_j\lambda_j^2\), and \(\lambda_j\le\sqrt{B_f/12}\). This gives both sides of FT25. It does not prove \(B_f\) is bounded away from zero as the observation scale grows.

## 7. Limit and provenance boundary

At finite cutoff the actual source variance is \(v_\Lambda\), so applying the normalized theorem to \(f_\Lambda/\sqrt{v_\Lambda}\) with tilt \(z\sqrt{v_\Lambda}\) indeed preserves the intended field \(zf_\Lambda\). The actual endpoint centering must be done before passage to the limit. The manuscript states this. Fixed-source boundedness handles all exponential moments and the tilt parameter integral; the completed score space follows from \(B_r\le\|r\|_\nu^2\), then the fixed-source tilted \(L^2\) bound. Operator-norm continuity in the tilt variable at a fixed source follows because the Radon–Nikodym multiplication factor and its derivatives are uniformly bounded on each compact real interval. No continuity uniform in source scale is asserted on that basis.

FT23 is already the PR22 scalar identity with \(d_z=1-\rho_z\); its operator expression and complete positive compression are the new contribution. FT26 is retained as an unproved signed tail-Cauchy requirement. FT27 separately retains the missing exponent and finite nonzero pure-power amplitude. No moving-resolvent derivative, renormalization transition, non-Gaussian lower bound, all-field uniqueness, or conformal Ward identity is supplied by the static contraction.

No numerical test was necessary for this audit; the two-spin calibration and every constant were checked algebraically. This review's approval concerns the above finite/infinite source-static theorem and its conditional/general-domain-qualified forcing estimate, not the original joint Ising conjecture.
