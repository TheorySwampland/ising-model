# DSS arbitrary-field comparison: primary audit and signed Hessian consequences

Reviewer: source-audit agent, 6 October 2026. This note verifies the actual primary hypotheses and proof, then gives the finite-dimensional deductions independently. It makes no claim that these deductions are new to the literature. All other research units are read-only.

## 1. Exact primary checkpoint

Jian Ding, Jian Song, Rongfeng Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243v3), **28 March 2022**. Full [versioned HTML](https://arxiv.org/html/2107.09243v3) was inspected. Its regenerated title-date is not the arXiv version date.

The setup (1.1), Theorem 1.1, all of its induction and Lemma 2.1 proof in (2.1)–(2.30), and both Corollary 1.3 proofs in §3 were read and independently checked. Hypotheses: finite graph, finite nonnegative pair couplings, any inverse temperature absorbed into the couplings. The baseline field \(g\) is arbitrary signed; only the comparison increment \(h\) in Theorem 1.1 is nonnegative. No subcriticality is required. Corollary 1.3 asserts

\[
\operatorname{Cov}_{g}(\sigma_a,\sigma_b)\le G_0(a,b)
\tag{DSS}
\]

for every signed field \(g\), including finite fields used below. The induction reduces either vertex number or positive-increment support. FKG is used with arbitrary baseline fields. Lemma 2.1's scalar minimization closes through \((a+b)d+(2+a-b)d^2\ge0\) after its stated symmetry reduction. The corollary follows by a single-coordinate central difference. There is no hidden positivity restriction on \(g\). No high-temperature mixing corollary is imported.

## 2. The corrected logical distinction

An entrywise inequality between two fixed covariance matrices does not by itself imply their Loewner order. That observation remains true. It was insufficient, however, to stop there: (DSS) holds at every signed external field and attains equality at zero. Consequently its **Hessian with respect to all signed field directions** has a matrix sign. Previous draft statements that the required signed four-point sign was unavailable are superseded by this argument. This is a use of the field dependence, not a conversion of entrywise inequalities into a matrix inequality.

## 3. Full Hessian derivation on a finite graph

Let \(G_{xy}=E_0\sigma_x\sigma_y\), and define the symmetric matrix with fixed marked labels \(a,b\)

\[
D^{ab}_{xy}=-\operatorname{cum}_0(\sigma_a,\sigma_b,\sigma_x,\sigma_y).
\]

Allow \(a=b\) and arbitrary overlaps among all four labels. For an arbitrary real vector \(v\), put \(S_v=\sum_xv_x\sigma_x\) and

\[
F_v(t)=\operatorname{Cov}_{tv}(\sigma_a,\sigma_b).
\]

The finite partition function is strictly positive and analytic for real fields. Since (DSS) permits both signs at every coordinate,

\[
F_v(t)\le F_v(0)\quad\text{for every real }t.
\]

At zero field, spin-flip symmetry kills all odd moments. Differentiating the normalized finite Gibbs expectations explicitly gives

\[
F_v''(0)
=E_0[\sigma_a\sigma_bS_v^2]
-G_{ab}E_0S_v^2
-2E_0[\sigma_aS_v]E_0[\sigma_bS_v]
=\operatorname{cum}_0(\sigma_a,\sigma_b,S_v,S_v).
\]

The second derivative at a maximum is nonpositive. Therefore

\[
\boxed{v^TD^{ab}v\ge0\quad\text{for every real }v,\qquad D^{ab}\succeq0.}
\tag{1}
\]

In particular, this is a full signed-vector statement. For \(a=b\), it agrees with the direct rank-one identity \(D^{aa}_{xy}=2G_{ax}G_{ay}\). For every nonnegative vector \(f\), summing (1) with weights \(f_af_b\) yields

\[
\boxed{-\operatorname{cum}_0(S_v,S_v,S_f,S_f)\ge0.}
\tag{2}
\]

This statement concerns a fixed marked-pair four-point matrix. It does not directly assert entrywise positivity of a one-leg-amputated tensor \(G^{-1}D^{abc}\), which is a different object.

## 4. Independent auxiliary-spin proof of a Loewner comparison

Let the original graph and pair couplings be fixed. Let finite field vectors \(h,H\) satisfy \(H_i\ge|h_i|\) at every original vertex. Write \(C_h\) for the connected covariance matrix at field \(h\), and \(m_h\) for its mean vector.

Add two new spins \(\sigma_a,\sigma_b\), with zero external field on the enlarged graph, and edges to original vertex \(i\) of strengths

\[
A_i=(H_i+h_i)/2\ge0,\qquad
B_i=(H_i-h_i)/2\ge0.
\]

All new couplings are finite and ferromagnetic, so (1) applies to its fixed marked pair \(a,b\). Write \(g=E\sigma_a\sigma_b\) and \(p=(1+g)/2\). GKS gives \(g\ge0\); finite full support gives \(g<1\), hence \(0<p<1\). Given auxiliary orientations \((+,+)\), the original field is \(H\); given \((+,-)\), it is \(h\). The other two cases are their global spin flips. Set

\[
r=E[\sigma_a\sigma_W]=p m_H+(1-p)m_h,
\qquad
s=E[\sigma_b\sigma_W]=p m_H-(1-p)m_h,
\]

where \(W\) is the original vertex set. A direct expansion of the four-point cumulant gives the original-vertex block

\[
D^{ab}_{WW}
=2p(1-p)(C_h-C_H)
+2g\{p m_Hm_H^T+(1-p)m_hm_h^T\}.
\tag{3}
\]

Repeated-label cumulants give the auxiliary and cross blocks exactly:

\[
D^{ab}_{\{a,b\},\{a,b\}}
=2g\begin{pmatrix}1&g\\g&1\end{pmatrix},
\qquad
D^{ab}_{W,\{a,b\}}=2g[r,s].
\tag{4}
\]

If \(g>0\), the auxiliary block is positive definite. The Schur complement of (4) in the PSD matrix (1) is nonnegative. Its subtracted term is

\[
2g[r,s]
\begin{pmatrix}1&g\\g&1\end{pmatrix}^{-1}
[r,s]^T
=2g\{p m_Hm_H^T+(1-p)m_hm_h^T\}.
\]

Equations (3)–(4) therefore leave exactly \(2p(1-p)(C_h-C_H)\succeq0\). If \(g=0\), the additional terms in (3) vanish directly, so no singular inversion is needed. Thus

\[
\boxed{H\ge|h|\quad\Longrightarrow\quad C_h\succeq C_H.}
\tag{5}
\]

In particular, \(C_H\preceq C_0\) for every nonnegative field \(H\), and covariance matrices decrease in Loewner order along coordinatewise increasing nonnegative fields. This argument does **not** conclude \(C_h\preceq C_0\) for every arbitrary signed \(h\). Taking \(H=|h|\) only compares \(C_h\) from below with \(C_{|h|}\).

## 5. Passage to the prescribed critical state and Gaussian gradient energy

For fixed finitely supported \(v,f\), the matrix statement (1) and inequality (2) involve only finitely many zero-field spin moments. Passing from finite free boxes to the prescribed free critical state therefore preserves them. No differentiation of an infinite-volume pressure or analyticity in a macroscopic uniform field is required.

At any fixed Gaussian observation scale \(N>0\), the coefficients of the positive source \(Y_N=b_N\sum_xw_N(x)\sigma_x\) and its signed center gradients

\[
Z_{i,N}=N\partial_{a_i}X_N(0)
=b_N\sum_x(x_i/N)w_N(x)\sigma_x
\]

are absolutely summable. Truncation passes their fixed-degree moments in (2). Coordinate reflection in the centered free state gives \(E[Y_NZ_{i,N}]=0\). For \(K_N=\sum_iZ_{i,N}^2\), the exact fourth-cumulant expansion then yields

\[
\boxed{\operatorname{Cov}(K_N,Y_N^2)
=\sum_i\operatorname{cum}(Z_{i,N},Z_{i,N},Y_N,Y_N)\le0.}
\tag{6}
\]

This holds at every fixed real scale, strengthening the earlier cumulative negative-response conclusion. It does not require a scaling limit or a power law.

There is also a real exponential-transform comparison. For a real \(t\ge0\), tilt the native state by \(e^{tY_N}\); its field is the nonnegative vector \(t b_Nw_N\). The finite-field inequality \(C_{t b_Nw_N}\preceq C_0\) passes to this bounded, absolutely summable tilt by first truncating the field and the tested linear sources and taking finite free-volume limits. One may choose reflection-invariant boxes and truncations. Since the field is centered and reflection invariant, each \(Z_{i,N}\) has mean zero also in the tilted law. Consequently

\[
E_tK_N\le E_0K_N,
\qquad
\boxed{\operatorname{Cov}_0(K_N,e^{tY_N})\le0.}
\tag{7}
\]

Global spin flip supplies the same inequality for \(t<0\). These are inequalities for real tilts; no sign is asserted for complex \(t\).

The phase-averaged auxiliary scalar family is not automatically a ferromagnetic spin measure or a Lee–Yang law. Equations (6)–(7) concern the original centered Gaussian family. Any corresponding exact claim for the phase mixture needs its own argument; exponential comparison of entire MGFs alone is not an exact sign-preservation theorem.

## 6. What the newly adopted sign does not determine

In the already derived actual Gaussian flow,

\[
\partial_{\log N}M_N(z)
=c_N(zM_N'-z^2M_N)
-z^2\operatorname{Cov}(K_N,e^{zY_N})
+\widetilde R_N(z),
\]

(7) signs the real conditional-energy contribution. It does not compare its magnitude with the separate variance-normalization term. Similarly, (6) alone does not sign \(\partial_{\log N}B_N=4c_NB_N+12\operatorname{Cov}(K_N,Y_N^2)+e_N\), whose two principal terms compete. Neither full-sequence law convergence nor a scale-independent non-Gaussian anchor follows from the sign by itself.

The source theorem's arbitrary-field quantifier and the Hessian/auxiliary-spin deductions are now verified inputs. The earlier limitation was a missed implication, not a failure of the primary theorem or a justification for importing an unproved matrix claim.
