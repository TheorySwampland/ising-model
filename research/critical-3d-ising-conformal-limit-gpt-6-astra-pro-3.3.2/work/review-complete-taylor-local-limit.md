# Root review of the complete Taylor local-current limit

Date: 2026-10-06. Ising 3.3.2, batch 13. The complete reviewed author text is the frozen TC1–TC27 manuscript, SHA256 22a0bf5372e1d7fbfb4003f0c7d75ceb2a1554f02bdbc61434291fc6373a349a, published as [Local current limits for the complete Gaussian Taylor source](full-taylor-local-current-limit.md). The author and this reviewer are different research branches.

**Verdict: pass at the stated scope.** The complete odd Taylor mixture has the stated fixed-window current IIC limit, uniformly in bounded positive tilt and a root at distance at most \(AN\) from the Gaussian center. The even mixture has the stronger complete single-current component-record comparison and its explicit error. All local integer-count moments pass as claimed. The conclusions concern these current observation spaces and the explicitly derived local spin source-toggle corollaries. The original macroscopic spin field remains unconstructed.

## 1. The odd colored input has the required quantifiers

The reviewer completely read the peer author proof [local-odd-cluster-source-channel.md at e9edc94](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/local-odd-cluster-source-channel.md), including its source-color convention, restricted exterior switch, inverse multiplicity recovery, infinite-volume passage, and later spin corollaries. Its exact blob is 41eafa7271c43aad16f3ea91eda8871e404ea3f0.

The source of its local colored comparison is an additional strand involution outside the fixed observation edges. A feasible subcurrent with boundary equal to the even remote spectator set changes \((xp,P\setminus\{p\})\) into \((xP,\varnothing)\) while preserving both local integer count vectors and the total current. Its common submeasure has density \(L_S/\Omega_x\), dominated by the \(K_x/\Omega_x\) tilt because \(L_S\le K_x\). The missing mass is bounded by the remote spectator's source-component hit probability. Thus the proof actually controls the sourced color; an identity for the uncolored total alone would be insufficient.

The inverse exterior weight is between \(1/k\) and one. Applying pair-current inner/outer mixing after conditioning on the independent spectator retains that spectator's source set and costs at most \(k\). The same weighted mixture averages the local IIC error with total weight equal to its true denominator, so this latter error has no additional factor \(k\). The remaining two geometric errors are quadratic and cubic in \(k\), exactly as in TC7. No unreported dependence on \(k\) appears in their constants.

The primary statement was reopened at [Panis v1, Theorem 2.4](https://arxiv.org/html/2406.15243v1#S2.SS1), including (2.8)–(2.10), and [Theorem 3.1](https://arxiv.org/html/2406.15243v1#S3.SS1). It applies in \(d\ge3\) to one near-to-far current, and uniformly to all events on the specified finite inner edges. The exterior convention is handled by a one-lattice-step buffer: edges outside \(E(\Lambda_R)\) have both endpoints outside \(\Lambda_{R-1}\). Theorem 3.1 and the uniform event comparison give local total variation, not just convergence of individual point configurations. The full primary mixing proof and its printed intermediate corrections remain the previously adopted and newly source-branch-audited input; this reviewer does not claim a fresh full reading of that entire primary section.

No four-dimensional quantitative estimate or one-endedness statement is used. The higher-source theorem retains two qualitative moduli, \(\mathfrak c_n\) and \(\eta_n\), which cannot be replaced by the separate exterior near-root comparison in AT10.

## 2. Exact odd occurrence budgets

Under the actual odd-root law, the coefficient of \(m=2j+1\) is divided by \(H_v(z)\), not by the even \(M(z)\). Recursive pairing gives

\[
\langle\sigma_vY^{2j+1}\rangle\le(2j+1)!!\,\ell_v,
\qquad H_v(z)\ge z\ell_v.
\]

Their quotient is exactly bounded by \((z^2/2)^j/j!\), establishing every fixed polynomial moment of \(m\) uniformly on \(0<z\le Z\). This is an upper bound on each probability, not a claim that those upper bounds sum to one.

For the near-root budget, selecting one occurrence in the full odd list cancels \(m/m!\) and leaves the even series:

\[
E L_S=\frac z{H_v(z)}
\sum_{y\in S}f_y\langle\sigma_v\sigma_y\cosh(zY)\rangle.
\tag{RT1}
\]

In the pairing of the two distinguished spins and \(2j\) copies of \(Y\), pairing the two distinguished spins together gives \((2j-1)!!\,G(v-y)\). Pairing them to two separate copies of \(Y\) gives \(2j(2j-1)!!\,\ell_v\ell_y\). Summing their power series yields

\[
E L_S\le e^{z^2/2}
\left[\frac{\sum_{y\in S}f_yG(v-y)}{\ell_v}
+z^2\sum_{y\in S}f_y\ell_y\right].
\tag{RT2}
\]

For \(|v|_\infty\le AN\), the retained lower bound on \(\ell_v\) cancels precisely the \(V_N^{-1/2}\) in the first numerator. The second term is a sum of the probability mass \(\mu_N=f_N\ell_N\), whose site supremum is \(O(N^{-3})\). Therefore the volume contribution is \(C_{A,Z}(1+d)^3/N^3\); it has no extra susceptibility factor. This verifies the normalization in TC14.

On the event that every occurrence lies outside the root window, parity reduction is permitted solely to identify the conditional current source set. Its size \(k\le m\) stays odd and nonzero. Averaging the peer bound over the original list probabilities then controls all \(k,k^2,k^3\) factors using the just-proved occurrence moments. The far-list event is used as a subprobability; its probability is not placed in a denominator. These facts justify TC16 for the complete, unconditioned odd mixture.

With \(d_N=\lfloor\sqrt N\rfloor\) and \(R_N=\lfloor d_N^{\kappa/4}\rfloor\), the native susceptibility bounds give \(\chi_{d_N}/\chi_{\lfloor N\rfloor}=o(N^{-1/3})\), and the geometric source error is \(O(N^{-\kappa/4})\). Both qualitative moduli tend to zero for fixed observation radius. This proves TC15 along every real width, with precisely the uniformity stated. It supplies no integrable rate for those moduli.

## 3. Even source occupation and complete records

For an arbitrary even occurrence list, including canceled labels, one-hit switching gives

\[
g_A Q^{A,\varnothing}(y\leftrightarrow p_i)
=G(y-p_i)g_{A\triangle\{y\}\triangle\{p_i\}}.
\]

Summing over indices and lists leaves one selected factor \(z\ell_y\) and the odd series \(H_y(z)\), while the even normalization remains \(M(z)\). Hence

\[
E_{\mathcal E^z}c_y=z\ell_y m_y(z)\le z^2\ell_y^2.
\tag{RT3}
\]

This identity is different from the even label intensity \(z f_y m_y(z)\). Both are used, with their appropriate source factors, in the boundary improvement.

At fixed list, swap the two colors outside the union \(C_A\) of the total-current components carrying a parity source. Their source sets outside this union are empty and all crossing counts vanish, so the operation preserves the two-current product measure. Couple the original vacuum current to the transformed sourced current. If \(C_A\) avoids the observation set \(S\), their entire single-current components meeting \(S\), internal integer counts, and incident zero edges agree. The fixed-source critical component-record passage justifies this coupling before the Taylor sum.

A source-bearing total component contains at least two parity sources and therefore at least two occurrences. Thus \(P(y\in C_A)\le Ec_y/2\), even in the presence of canceled additional labels. This proves TC21. If a source-bearing component meets a cube, either an occurrence lies inside or a path first enters through its inner boundary. Combining (RT3) with the exact label intensity gives TC22, uniformly in every translated cube:

\[
\operatorname{TV}\le
Cz^2\left[(1+r)^3/N^3+
(1+r)^2\chi_{\lfloor N\rfloor}/N^3\right].
\tag{RT4}
\]

For fixed \(r\) the bound is \(O_r(z^2/N)\); for \(r=o(\sqrt N)\) it tends to zero. The comparison retains complete single-current records. It does not remove the remote occurrence list or the surplus in its much larger total-current geometry. The independent focused [even-record review](review-even-taylor-current-record.md) additionally reconstructs these steps in full.

## 4. Spin scores, counts, and passage of limits

For a fixed local odd Walsh monomial \(\sigma_A\), a finite join with boundary \(A\triangle\{0\}\) has the bounded parity score

\[
\Psi_H(n)=\prod_{e\in H}(\tanh\beta_c)^{1-2(n_e\bmod2)}.
\]

Summing at fixed edge parities gives its exact source-toggle expectation. Applying it inside the complete odd ensemble cancels the parity source at the root and inserts the local odd set, including lists that overlap that set. This verifies TC24 before any far-list restriction. Spin flip and the common \(M_N\) factor then give TC25. The even Walsh version gives TC26 from (RT4). An arbitrary current observable is not identified with a spin observable.

The coefficient \(\ell(F)\), all-real smeared local-field projection, and the single-edge Poisson endpoint were already retained in earlier own-unit work. The new statements concern the current-colored full Taylor average and the specified pointwise positive-field response; no earlier field-projection result is counted again.

For a fixed edge set, the finite current law conditional on its full parity configuration has independent even/odd Poisson sectors. Their exponential generating functions give TC27 uniformly over all source sets and volumes. Passing the bound at a larger exponential parameter establishes uniform integrability for all fixed count polynomials and the stated exponentially bounded local tests. Their moments follow from local TV by truncation. No moment of total component size is inferred.

At fixed \(N,z,v\), increasing \(\ell^1\) source cutoffs gives convergent spin MGFs and a positive odd normalizer. The countable list probabilities converge pointwise with total limiting mass one, hence in total variation. The finite-source infinite-volume passage precedes the large-width limit; the even record coupling is already a per-list critical statement before it is averaged. These limit orders match the theorem.

The full original spin law still requires its centered macroscopic surplus-radius primitive, fixed amplitude, and non-Gaussian witness. The local-current results do not establish any of them. No simulation or executable was needed for this review; all new coefficient and normalization checks are retained above.
