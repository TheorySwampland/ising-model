# Independent review of the linear-overlap scale completion

Ising 3.3.4, batch 21. Reviewer: audit_native / Lacia / GPT-6 Astra Pro. **Verdict: PASS for the complete frozen LL manuscript within its stated actual-law, fixed-source and all-real-scale scopes. No mandatory correction was found.** This is one nonauthor review of the new LL derivation.

The reviewed file is work/linear-overlap-scale-completion-batch21.md, 20,610 raw bytes, Git blob `38bd2833d7c73464b29fa5d781a334158da68918`, SHA256 `db06502f10ede22bdc02f384cabb9129e4dd9356d28236c7498ca85955d5aed4`. These identities were independently recomputed from the shared frozen file and match the author/coordinator freeze.

The author is audit_scale; the coordinator co-developed the closed optimization and residual certificate. I supplied no part of the new LL proof before its freeze. I was a coauthor of the earlier LO manuscript, whose existing ceiling and moment definitions are inputs to LL. That upstream role is disclosed: this review is not an independent new review of LO, its DSS ancestry, or its original finite diagnostic. It is an independent reconstruction of the new completion, coercivity, tail and bubble-scale arguments.

## 1. Reading and source boundary

I read the entire frozen LL manuscript, including all LL1--LL26 displays, its source table and its limitations. I independently reconstructed the analytic arguments rather than relying on the author summary. Source checkpoint: `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`.

| Source | Exact Git blob | Actual reading in this review |
|---|---|---|
| Own work/linear-overlap-schur-batch20.md | `92f7426eab397b2e70a6a89135249cb1dbb04f11` | Previously coauthored/full read; freshly reread lines 1--165, LO1--LO13 and the start of §4; later formula/section positions checked. Used as a credited existing theorem, not independently re-reviewed here. |
| Own work/two-point-kernel.md | `6664464961c1a768dc82634ccb0080502720060a` | Lines 1--200, including §1--3; checked the actual covariance, MMS averaging and sliding bound. |
| Own work/scale-orbit.md | `cc909f3fe9e2b039afcadf4a21fed9ac5319c0fb` | Lines 1--190 and 250--490; in particular complete §4--5 and their quantifier distinctions. No complete-file review is claimed. |
| Unit critical-3d-ising-conformal-limit, work/susceptibility-bound.md | `4e52753101323f8d104c95965d2e9829aebdff97` | Complete manuscript; radial comparisons, interpolation, exact-state lower bound and stated limitations. |
| Same unit, work/susceptibility-growth-refinement.md | `291f4e8547cb2201c2b0be9a8de993ea032d4d8b` | Complete manuscript fetched directly at the checkpoint; rederived the strict all-scale growth and its order of limits. |

The first four local source blobs were independently matched against the checkpoint tree. The refinement was fetched by the GitHub connector and its returned blob matches the author pin. No other unit was written.

No external primary paper was newly opened for this review. The exact covariance inequalities and their model applicability are adopted through the displayed repository derivations above. The author's narrower primary-source statement checks are not represented as my reading or as a full-paper audit. No numerical, symbolic, enumeration, simulation or proof-assistant mathematical test was run. The small Python execution only recomputed object identities and is zero mathematical tests.

## 2. Scope of the susceptibility inputs

LL1 is explicitly the susceptibility obtained by summing the **infinite-state** two-point function on a spatial cube. It is not a finite-box Gibbs susceptibility. This agrees with both susceptibility source notes and the two-point source used by LL.

The independent reconstruction of the strict refinement is as follows. With \(a_K=\chi_K/K^2\), sliding-scale infrared control and MMS averaging imply \(q(k)\le Ca_K/(k+1)\) for \(k\ge K\). Splitting the radial sum \(H_N=\sum_{k\le N}(k+2)q(k)\) at \(K\) and a variable cutoff gives
\[
 H_N\le H_K+C\sqrt{a_K\chi_N}.
\]
If \(\chi_N/N^2\to0\), first fixing \(K\), then taking \(N\to\infty\), and only afterwards letting \(K\to\infty\) gives \(H_N=o(\sqrt{\chi_N})\).

If \(\chi_{N_j}\le M N_j^{4/3}\) along any unbounded sequence, the sliding bound makes \(\chi_N/N^2\to0\) on the entire tail. At \(n_j=\lfloor N_j/4\rfloor\), write \(X_j=\chi_{4n_j}\). The reflected susceptibility inequality and MMS give
\[
 c n_j^3\le X_j^2+n_jX_jH_{4n_j}.
\]
Here \(X_j=O(n_j^{4/3})\), so the first term divided by \(n_j^3\) tends to zero. The second divided by \(n_j^3\) equals
\[
 (X_j/n_j^{4/3})^{3/2}
       H_{4n_j}/\sqrt{X_j}\longrightarrow0,
\]
a contradiction. Thus \(\chi_N/N^{4/3}\to\infty\) is genuinely an all-integer-scale conclusion of the credited inputs.

For real \(R\), the cube sum is exactly the sum at \(\lfloor R\rfloor\). The ratio \(R/\lfloor R\rfloor\to1\), with a fixed bounded small-scale adjustment. The lower divergence, upper bounds and fixed-factor comparisons therefore extend to all real \(R\ge2\). **LL does not require an H/SQ family.** This is different from PR/SL source-prior localization, which does require its stated H envelope. No unproved all-real inverse-correlation estimate is used by LL.

The refinement supplies no larger exponent, rate of divergence or regular variation. LL26 retains precisely those limitations.

## 3. Gaussian potentials and actual overlap moments

The full Gaussian mass is comparable to \(R^3\). Keeping the cube of radius \(R\) gives \(\lambda\ge c\chi_R\). On successive Gaussian annuli the bound \(\chi_{2^{j+1}R}\le C 2^{2j}\chi_R\) is summable against \(\exp(-c4^j)\), giving the reverse bound. Pairing \(z\) and \(-z\) in the convolution proves \(h_x\ge w_x\lambda\). Gaussian Fourier positivity and positive definiteness of \(G\) give \(h_x\le h_0\); the relevant multiplier is nonnegative. Multiplying these inequalities by \(w_x\) and summing proves \(V\asymp R^3\chi_R\).

For LL5, when \(\|x\|_\infty=r\ge2R\), the part \(\|y\|_\infty\le r/2\) has \(\|x-y\|_\infty\) between \(r/2\) and \(3r/2\). MMS averaging followed by the sliding bound gives \(G(x-y)\le C\chi_R/(R^2r)\). Multiplication by the \(O(R^3)\) source mass gives \(CR\chi_R/r\).

On the complementary source tail,
\[
 e^{-|y|^2/(2R^2)}
 \le e^{-r^2/(16R^2)} e^{-|y|^2/(4R^2)}.
\]
The latter Gaussian has width \(\sqrt2R\), and its potential maximum is \(O(\chi_R)\) by the same Fourier and annulus arguments. Since the exponential is \(O(R/r)\), the second part has the same bound. All constants are independent of real \(R\), and no lower power law appears.

The sign/output lift is normalized correctly: each of the two signed densities has total mass \(1/2\), and their sum is \((X^2+Y^2)/(2V)\). Expanding replicas gives exactly
\[
 E(Sq_x)=h_x^2/V,\qquad
 E_\nu(q_xq_y)=G(x-y)E[X^2\sigma_x\sigma_y]/V.
\]
The fourth slice is not replaced by its two-point Wick expression. Summed GKS gives the lower entrywise bound in LL8 and summed Lebowitz gives its upper bound. These are entrywise facts; the manuscript correctly does not use their entrywise lower bound as a Loewner order for signed coefficients.

## 4. Coercivity and the genuine form comparisons

For any finite spin linear combination, conditional variance given the opposite parity sublattice is at least \(\operatorname{sech}^2(6\beta_c)\) times the squared coefficients on the unconditioned sublattice. Spins there are conditionally independent because nearest-neighbor edges are bipartite. The other conditioning gives the odd counterpart. A quantity bounded below by each of two nonnegative expressions is bounded below by their average, proving
\[
 G_K\succeq \kappa_\beta I,\qquad
 \kappa_\beta=\tfrac12\operatorname{sech}^2(6\beta_c).
\]
Boundary degrees in finite free boxes are at most six, so this constant survives the fixed finite-observation critical passage. A critical uniqueness theorem is not needed.

The squared-field matrix \(\Gamma_K\) is a positive Gram matrix and its diagonal is one. Schur multiplication by \(\Gamma_K\) sends the positive matrix \(G_K-\kappa_\beta I\) to
\[
 \mathsf B_K-\kappa_\beta I\succeq0.
\]
This is a genuine signed-coefficient coercive inequality, with no error arising from entrywise order. It applies to the full Gaussian source by uniform configuration-wise source truncation at each fixed \(R\).

Cauchy--Schwarz for the random variable \(X\sum b_x\sigma_x\) gives \(\Gamma_K\succeq h_Kh_K^{\mathsf T}/V\). Schur multiplication by \(G_K\) proves LL11. Setting \(b=D_ha\), with every \(h_x>0\), transforms the recovery quotient into a bound by the original spin linear-prediction quotient. The optimization gives \(h_K^{\mathsf T}G_K^{-1}h_K/V\), bounded by one because it is an ordinary Hilbert-space projection fraction. This verifies LL12 also for an exterior set \(K\). It provides no exterior smallness unless that separate prediction fraction is estimated.

## 5. Infinite matrix domain, closed range and optimum

At a fixed source width \(R\), LL5 gives \(k_x=O_R((1+\|x\|_\infty)^{-2})\), so \(k\in\ell^2\) in dimension three. For a fixed \(y\), sufficiently remote \(x\) satisfies \(G(x-y)=O(\|x\|_\infty^{-1})\) and \(h_x=O_R(\|x\|_\infty^{-1})\). LL8 therefore makes each column \(\mathsf Be_y\) an \(\ell^2\) vector. Neither statement requires \(\mathsf B\) to be a bounded \(\ell^2\) operator.

For \(T:c_{00}\to L^2(\nu)\), \(Ta=\sum a_xq_x\), suppose \(a_n\to0\) in \(\ell^2\) and \(Ta_n\to Z\) in \(L^2(\nu)\). Each fixed overlap satisfies
\[
 \langle Z,q_j\rangle
 =\lim_n\langle a_n,\mathsf Be_j\rangle=0.
\]
Meanwhile \(Z\) is in the closed span of the \(q_j\), so it is zero. This proves closability. The resulting closed form is exactly the closure of the positive form on finite sequences; its associated \(\mathsf B_F=\bar T^*\bar T\) is the Friedrichs extension of the initial symmetric matrix operator. The matrix operator is well-defined on finite sequences because its columns are in \(\ell^2\).

LL10 passes through form closure. Thus \(\mathsf B_F\ge\kappa_\beta I\), its inverse is everywhere bounded, and \(\bar T\) has closed range: convergence of outputs implies the input sequence is Cauchy in \(\ell^2\); closedness then identifies the output limit. Since finite sequences are the stipulated graph core, this range is precisely the closed linear span of the finite overlap statistics.

The manuscript supplies the required operator-domain check, not only a form argument. For finite \(a\), the identity
\[
 \langle Ta,Tb\rangle=\langle\mathsf Ba,b\rangle
\]
extends to all \(b\) in the closed form domain by the graph-core approximation and \(\mathsf Ba\in\ell^2\). Hence finite \(a\) belongs to \(D(\mathsf B_F)\) and \(\mathsf B_Fa=\mathsf Ba\). This legitimizes both the later residual and the subtraction inside it.

With \(a_*=\mathsf B_F^{-1}k\), one has \(a_*\in D(\mathsf B_F)\) and
\[
 \langle\bar Ta_*,Ta\rangle=k\cdot a=E(STa)
\]
for every finite \(a\). Since the finite statistics are dense in the observation space, \(\bar Ta_*\) is exactly the orthogonal projection of \(S\). Its squared norm is \(\langle k,\mathsf B_F^{-1}k\rangle\). Optimizing \(2k\cdot a-\|\bar Ta\|^2\) over the form core and over nested finite sets proves every equality and monotonicity in LL14.

This construction chooses a specific closed completion of finite deterministic observations. It does not claim that arbitrary \(\ell^2\) coefficients define a convergent box sum. The manuscript states that boundary explicitly.

## 6. Residual and spatial tail

Since both \(a_*\) and finite \(a\) belong to the operator domain, completing the square is legitimate:
\[
 \Theta_\infty-J(a)
 =\langle a_*-a,\mathsf B_F(a_*-a)\rangle
 =\langle k-\mathsf Ba,\mathsf B_F^{-1}(k-\mathsf Ba)\rangle.
\]
Coercivity proves LL15. For the finite optimizer, the residual vanishes on its support \(K\) by the normal equations, giving LL16 with the **full correlated residual** outside \(K\). This includes exterior noise cancellation; a bound on \(\|k_{K^c}\|\) alone would not justify it.

For \(\|x\|_\infty=r\ge2\max(R,m,1)\), where \(m\) contains the coefficient support,
\[
 k_x\le C\chi_R/(Rr^2),\qquad
 \mathsf B_{xy}\le C/r^2.
\]
The second estimate uses \(G(x-y)^2=O(r^{-2})\), and its additional response term is at most
\[
 C\,\frac{(R\chi_R/r)\chi_R(1/r)}{R^3\chi_R}
 =C\chi_R/(R^2r^2)\le C/r^2.
\]
The coefficient sum then gives LL19 after summing the \(O(r^2)\) sites in each shell against \(r^{-4}\). Its \(1/L\) power and displayed dependence on \(\chi_R/R+\|a\|_1\) are correct. It is a fixed-source residual certificate, not a uniform rate in growing \(R\).

For exterior-only observers, coercivity and Cauchy--Schwarz give \(\Theta_a\le\kappa_\beta^{-1}\|k_{\mathrm{ext}}\|_2^2\). The same shell sum outside \(sR\) is at most \(C\chi_R^2/(R^3s)\le CR/s\). Setting \(s=R^{1+\epsilon}\) proves vanishing recovery beyond radius \(R^{2+\epsilon}\). It does not prove decay at every fixed large multiple \(sR\), and it does not measure the benefit from combining interior data with exterior control variates. Those limitations are explicit in LL20 and follow-up prose.

The old LO ceiling applies to each finite statistic, so passing to the monotone supremum gives LL17. No extra Schur/DSS theorem is needed for that passage. It does not give an observer above the threshold.

## 7. Bubble scale of the cube observer

On \(A_R\), the potentials are uniformly comparable to \(\chi_R\), and \(V\asymp R^3\chi_R\). Therefore the cube observer's signal is \(H_a\asymp\chi_R\).

The overlap multiplicity for a displacement of sup norm at most \(R\) is at least \(cR^3\). All displacements are at most \(2R\). Thus
\[
 cR^3b_R\le E_a\le CR^3b_{2R}.
\]
The radial shell/MMS argument works for \(G^2\) as it does for \(G\), yielding
\(b_R\asymp\sum_{n\le R}(n+1)^2q(n)^2\). Axial monotonicity bounds the additional \(R\)-to-\(2R\) shell by \(CR^3q(\lfloor R\rfloor)^2\le Cb_R\). This verifies the bubble doubling step and LL23 for real radii.

The source-response quadratic quantity satisfies
\[
 J_a\le C\,\frac{\chi_R^2(R^3\chi_R)}{R^3\chi_R}
       =C\chi_R^2.
\]
Since the cube coefficients are nonnegative, the entrywise bounds LL8 can now be summed legitimately, giving \(E_a\le R_a\le E_a+2J_a\). Ordinary Cauchy--Schwarz \(\chi_R^2\le |A_R|b_R\) makes \(J_a\le CE_a\), so the actual \(R_a\) is comparable to \(R^3b_R\). This proves
\[
 \Theta_{\rm cube}\asymp\chi_R^2/(R^3b_R)
\]
for the actual fourth-slice output matrix, including its source response.

The interpolation \(b_R\le C\sqrt{\chi_R}\) is also correct. For shell radius \(r\le R\),
\[
 G(z)\le C\min\{(1+r)^{-1},\chi_R(1+r)^{-3}\}.
\]
Squaring and summing shells up to \(\sqrt{\chi_R}\) costs \(O(\sqrt{\chi_R})\). The remaining sum costs \(O(\chi_R^2\chi_R^{-3/2})\). If the cutoff is beyond \(R\), the infrared estimate gives \(O(R)\le O(\sqrt{\chi_R})\). The origin and all rounding errors are absorbed because \(\chi_R\ge1\).

Combining these inequalities gives the lower bound
\(\Theta_{\rm cube}\ge c\chi_R^{3/2}/R^3\). Multiplication by \(R\) yields
\[
 R\Theta_{\rm cube}\ge
 c(\chi_R/R^{4/3})^{3/2}\longrightarrow\infty.
\]
The power is correct. This is compatible with \(\Theta_{\rm cube}\to0\). The theorem does not turn a susceptibility limsup into an all-scale lower exponent, and it does not require bubble divergence or a presumed power law.

For this specific predetermined observer, bounded normalized bubble cost is equivalent up to fixed constants to a positive recovery floor along a chosen sequence. It is not asserted to characterize the signed full-space optimum. Its positive lower bound does not ensure a gap above one third.

## 8. Final scope and disposition

LL7 retains the exact marked-sign source-induced fourth matrix, LL10 provides uniform genuine coercivity, and LL14--19 close the deterministic linear optimization and fixed-source spatial residual problem without a fictitious bounded infinite matrix. LL22--26 give an actual all-real-scale quantitative cube lower bound using precisely the credited susceptibility refinement.

The final warning about the two-point certificate is correct: from LO's Gram decomposition, \(E_a+2J_a\ge3H_a^2\), so the certificate \(H_a^2/(E_a+2J_a)\) cannot exceed one third. A positive gap needs a quantitative fourth response or another mechanism. Weak covariance convergence does not by itself justify squaring its kernel, and the manuscript assumes no unproved bubble-measure compactness, contact removal, full covariance uniqueness or pure-power law.

**Final verdict: PASS; no modification requested.** The claimed coercivity, form-domain completion, actual residual certificate, exterior limitation and cube bubble scaling are proved in their stated scopes. The original uniform positive fourth amplitude and full non-Gaussian conformal scaling limit remain unresolved. The frozen author file and all upstream files remain unchanged.

