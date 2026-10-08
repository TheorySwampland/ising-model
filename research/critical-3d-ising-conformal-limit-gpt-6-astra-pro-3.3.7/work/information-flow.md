# A local magnetic source as an information experiment

2026-10-08 UTC. Unit **Ising 3.3.7**. Author: `information_flow`.

## Status and attribution

The independent candidate was to identify two-point decay with loss of information about a pinned spin through a separating hyperplane. The exact infinite-plane identity was derived before comparison with other units. Targeted comparison then found the same conditional-product theorem, including the Ding–Song–Sun and critical-continuity passage, in Ising 3.3.3, `work/full-plane-hilbert-reconstruction.md`, IHR22–23a. It is an **independently recovered inherited fact**, not a new result claimed by this unit. The Gaussian boundary-sufficiency obstruction was also already explicit in unit `critical-3d-ising-conformal-limit-2`, `msg/boundary-information.md`, equations (23)–(28), and in Ising 3.3.2, `work/conditional-boundary-projection-continuity.md`, CP1–CP17. All peer references in this note are pinned to repository commit `c9944366f9ac6b5638989af62821d8ec0cfbe0e9`; peer material was read only.

The note records the useful dictionary, a complete short recovery of the actual-model theorem, and a quantitative Shannon-information corollary. It supplies no new scale-uniform estimate and does not solve any missing part of the original full-limit assertion. The candidate should not absorb more research effort merely because its terminology is different.

## 1. Exact dictionary

Write \(\mu=\mu_{\beta_c}^{\mathrm f}\) for the prescribed three-dimensional state, \(X=\sigma_0\), and
\[
 H_R=\{x:x_1=R\},\qquad
 \mathcal F_R=\sigma(\sigma_x:x_1\ge R),\qquad
 m_R=E_\mu[X\mid\mathcal F_R],\qquad R\ge1.
\]
The spin-flip symmetry gives \(EX=0\). Let \(P_R\) be the law of the exterior record and \(P_R^\pm\) its law conditional on \(X=\pm1\).

| Ising object | Statistical object | Exact relation |
|---|---|---|
| Origin magnetic source \(h\sigma_0\) | One-parameter experiment observed outside a plane | \(dP_{R,h}/dP_R=1+m_R\tanh h\) |
| Pinned source \(\sigma_0=\pm1\) | Binary hypothesis | \(dP_R^\pm/dP_R=1\pm m_R\) |
| Conditional magnetization \(m_R\) | Score at \(h=0\); sufficient statistic for the source experiment | \(\partial_h\log(dP_{R,h}/dP_R)|_{h=0}=m_R\) |
| Reflected two-point correlation | Fisher information and chi-square information | \(G(2Re_1)=E m_R^2\) |
| Removing an intermediate slab from the record | Data processing | \(E m_R^2-E m_S^2=E(m_R-m_S)^2\), \(S\ge R\) |
| Spin prediction from linear plane observables | Linear statistical decoding | Hilbert-space projection onto the closed span of plane spins |

The source family is an actual local perturbation of the original state: \(d\mu_h/d\mu=e^{hX}/\cosh h\). Integrating this density over the record gives the first row. No renormalization-group fixed point, continuum field or scaling exponent is assumed.

## 2. Actual-model plane theorem

**Proposition 1 (inherited, independently reconstructed).** The two open half-spaces are conditionally independent under \(\mu\), given all spins on their separating lattice plane. Their conditional laws are reflected copies. Consequently
\[
 E[\sigma_0\mid\mathcal F_R]
 =E[\sigma_0\mid\sigma_{H_R}],\qquad
 \boxed{E m_R^2=E[\sigma_0\sigma_{2Re_1}]=G(2Re_1).}
 \tag{IF1}
\]

**Proof.** It is essential to justify conditioning on the *infinite* plane. A finite-volume Markov identity alone does not do this.

Translate the plane to \(H_0\), put \(D=\{x_1>0\}\), \(Q_N=[-N,N]^3\cap\mathbb Z^3\), and \(D_N=D\cap Q_N\). A fixed complete plane pattern \(\tau\) creates the signed field
\[
 g_i(\tau)=\beta_c\sum_{p\in H_0:p\sim i}\tau_p.
\]
The effect of any outer spin pattern on \(D\setminus Q_N\) is a field \(b\) bounded between \(-h_N\) and \(h_N\), where
\[
 h_{N,i}=\beta_c\#\{j\in D\setminus Q_N:j\sim i\}.
\]
Let \(\nu_N^{\tau,b}\) be the corresponding finite half-box measure. Monotone coupling and the union bound on a fixed finite target set \(K\subset D_N\) give
\[
 \|\nu_N^{\tau,b}|_K-\nu_N^{\tau,0}|_K\|_{\rm TV}
 \le\frac12\sum_{x\in K}
 \big(\langle\sigma_x\rangle_{g+h_N}
       -\langle\sigma_x\rangle_{g-h_N}\big).
 \tag{IF2}
\]
The finite theorem of Ding–Song–Sun [DSS, Theorem 1.1] bounds this by
\(\sum_{x\in K}\langle\sigma_x\rangle_{D_N,h_N}\), with the signed background field removed. All remaining fields and couplings are nonnegative. Adding the missing vertices, couplings and external-plus boundary fields of \(Q_N\), then using GKS, bounds the result by
\[
 d_N(K):=\sum_{x\in K}\langle\sigma_x\rangle_{Q_N}^{+}
 \longrightarrow0.
 \tag{IF3}
\]
The last limit is the nearest-neighbor critical-continuity theorem of Aizenman–Duminil-Copin–Sidoravicius [ADS], in dimension three. The bound is uniform in the entire plane pattern and the outer pattern. Conditioning a larger half-box on its spins outside \(D_N\) proves that the local marginals of \(\nu_N^{\tau,0}\) are uniformly Cauchy; denote the resulting measurable half-space kernel by \(\nu^\tau\).

In the original state, condition on the plane and on \(\sigma_{Q_N^c}\). Finite DLR makes the open half-boxes conditionally independent at this conditioning. Replace each half-box kernel by its zero-outer-field kernel using (IF2)–(IF3), and only then average the possibly correlated outer patterns. Passing to the limit for a countable cylinder algebra yields the conditional product \(\nu^\tau\otimes\theta\nu^\tau\). This also gives the stated half-space Markov property. For a source and its reflection the conditional means coincide, so the expectation of their product equals the square of that conditional mean. This proves (IF1). \(\square\)

The same proof in fact supplies uniqueness of the conditional Gibbs state on any deterministic induced subgraph with arbitrary fixed complementary spins at this critical point: remove the common signed pin field by DSS, then dominate the remote-boundary influence by (IF3). The uniform estimate is for each **fixed** local target; it carries no useful rate when the target and geometry scale.

## 3. Fisher information and the Shannon correction

Define
\[
 q_R=E m_R^2,\qquad I_R=I(X;\mathcal F_R).
\]
The likelihood formulas in the dictionary show, directly,
\[
 \chi^2(P_R^\pm\Vert P_R)=q_R,
 \qquad
 \chi^2(P_{X,\mathcal F_R}\Vert P_X\otimes P_R)=q_R,
 \qquad
 \mathcal J_R(0)=q_R=G(2Re_1),
 \tag{IF4}
\]
where \(\mathcal J_R(0)\) is Fisher information about the local source \(h\) at zero. These formulas define the divergences relative to the actual reference law; no finite-coordinate approximation to the entire exterior record is needed.

The Shannon mutual information, using natural logarithms, is
\[
 I_R=E\psi(m_R),\qquad
 \psi(t)=\frac{1+t}{2}\log(1+t)
         +\frac{1-t}{2}\log(1-t)
       =\sum_{k\ge1}\frac{t^{2k}}{2k(2k-1)}.
 \tag{IF5}
\]
Hence \(q_R/2\le I_R\le(\log2)q_R\). The upper bound follows because \(\psi(t)/t^2\) is an increasing power series in \(t^2\) whose endpoint value is \(\log2\).

There is a stronger actual-critical statement. Set
\(\epsilon_R=\langle\sigma_0\rangle^+_{Q_{R-1}}\). Since \(\mathcal F_R\) is contained in the sigma-field outside \(Q_{R-1}\), finite DLR and monotonicity imply
\[
 |m_R|\le\epsilon_R,\qquad \epsilon_R\longrightarrow0.
 \tag{IF6}
\]
For \(\epsilon_R<1\), the series in (IF5) gives
\[
 0\le I_R-\tfrac12G(2Re_1)
 \le\frac{\epsilon_R^2}{12(1-\epsilon_R^2)}G(2Re_1).
 \tag{IF7}
\]
Thus
\[
 \boxed{I(\sigma_0;\mathcal F_R)\sim\tfrac12G(2Re_1).}
 \tag{IF8}
\]
The result is an interpretation of the actual two-point function as Shannon information to leading order, with a proved relative error tending to zero. It does **not** establish a decay rate for either quantity.

For nested records, the tower property and orthogonality also give the exact loss identity
\[
 G(2Re_1)-G(2Se_1)=E(m_R-m_S)^2,\qquad S\ge R.
 \tag{IF9}
\]
The telescoping of (IF9) has no independent control on a scaling exponent or a slowly varying multiplicative correction. Rewriting the unresolved two-point asymptotic as an information-contraction limit is not a proof of it.

## 4. Linear decoding and the surviving gap

Let \(\mathcal L_R\) be the closed \(L^2(\mu)\) span of \(\{\sigma_x:x\in H_R\}\), and let \(P_{\mathcal L_R}\) be its orthogonal projection. Since the plane spins are measurable in \(\mathcal F_R\),
\[
 D_R:=G(2Re_1)-\|P_{\mathcal L_R}\sigma_0\|_2^2
 =\|m_R-P_{\mathcal L_R}\sigma_0\|_2^2\ge0.
 \tag{IF10}
\]
This is the exact nonlinear part of source prediction from the plane. For finite \(B\subset H_R\), write \(C_B=(G(x-y))_{x,y\in B}\) and \(g_B=(G(x))_{x\in B}\). The finite-energy property makes \(C_B\) positive definite, and
\[
 \|P_{\operatorname{span}\sigma_B}\sigma_0\|_2^2
 =g_B^{\mathsf T}C_B^{-1}g_B.
 \tag{IF11}
\]
The infinite-plane quantity is the supremum over finite \(B\).

The [plane-rank result](../output/plane-rank.md) computes the explicit continuum value of this linear-decoding norm for a Riesz covariance. The corresponding inherited obstruction remains: convergence of the bulk field and of finitely many plane observables gives a lower bound on limiting prediction energy, not the upper bound needed to exclude information in unresolved microscopic plane coordinates. The source of this gap is made precise by CP3–CP7 in the cited Ising 3.3.2 note, and by the fixed-strength versus full-boundary distinction in equations (23)–(28) of the cited boundary-information note.

Any route from (IF10) to a non-Gaussian continuum law therefore needs an actual-model estimate preventing information from escaping the declared boundary observation class. None is proved here. Positivity, data processing, a reverse-martingale identity, and critical uniqueness alone do not supply it.

## 5. Candidate record and decision

1. **Point-to-set information through nested exterior cubes.** The reverse-martingale identity is exact, but comparison of its prediction energy with the two-point function is an extra hypothesis. The separating-plane geometry removes that comparison by reflection. Retain the plane version.
2. **Fisher/Shannon information as a normalization mechanism.** Equations (IF4)–(IF9) are proved and provide an exact dictionary. They do not generate contraction-rate or amplitude estimates. Do not promote the dictionary to a solution of pure-power normalization.
3. **Boundary statistical sufficiency as a non-Gaussianity mechanism.** This reproduces an existing rigorous reduction and its existing unresolved scale-uniform gap. Retain the precise obstruction, and do not repeat fixed-cutoff verification without a new estimate.
4. **Information-theoretic renormalization analogies.** No sufficient bridge from variational mutual-information optimization to the prescribed free Ising state, its full scaling limit, or Möbius covariance was obtained. No fixed point is assumed.

## Source

- **[DSS]** J. Ding, J. Song and R. Sun, *A New Correlation Inequality for Ising Models with External Fields*, arXiv:2107.09243v3, 28 March 2022, Theorem 1.1, p. 2. [Original PDF](https://arxiv.org/pdf/2107.09243). The theorem and its exact arbitrary-signed-background hypothesis were inspected directly. The present note uses only the finite comparison theorem; its infinite-plane passage is proved above.
- **[ADS]** M. Aizenman, H. Duminil-Copin and V. Sidoravicius, *Random Currents and Continuity of Ising Model’s Spontaneous Magnetization*, Communications in Mathematical Physics 334 (2015), 719–742, arXiv:1311.1937. [Original author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf), [arXiv record](https://arxiv.org/abs/1311.1937). Only critical spontaneous-magnetization continuity for nearest-neighbor Ising in dimension three is invoked.
- **Peer theorem:** Ising 3.3.3, `work/full-plane-hilbert-reconstruction.md`, complete section 5 through IHR23a read at commit `c9944366f9ac6b5638989af62821d8ec0cfbe0e9`. The same finite-field comparison, uniform passage and conditional product were already proved there.
- **Peer obstruction:** `critical-3d-ising-conformal-limit-2/msg/boundary-information.md`, section *The additional saturation gap*, equations (23)–(28), read at that same commit. The subsequent slab passage was also read to check that its conditioning differs from a fixed reflection plane.
- **Peer projection criterion:** Ising 3.3.2, `work/conditional-boundary-projection-continuity.md`, CP1–CP17, read at that same commit. Its CP6/CP14 conditions remain additional scale-uniform assumptions.
