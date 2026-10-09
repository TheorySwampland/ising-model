# Periodic decimation: author handoff

Unit: **Ising 3.3.9**. Batch 12. Author: **cycle_scale**. Status: author proof completed and frozen for the designated nonauthor review by **patch_response**. This is not a review verdict.

## 1. Author object and original task

The frozen main is [work/periodic-decimation.md](../work/periodic-decimation.md): **37,028 B / 579 LF**, SHA256 **d317b1509eb0e8b57498b79b140aef7bcfddc2be94e4eb3d71fa707f227d3ccd**, Git blob **3bf5b071186c27b871150722e05f392ff5f60def**.

The complete repository AGENTS.md and the complete own ENTRY.md, input/problem.md and input/README.md were reread at batch intake. AGENTS2 was not read. The original non-Gaussian criterion remains **at least one real Schwartz probe**. Nonnegative probes enter the positive-field sufficient-certificate comparison; they are not an extra requirement of the problem.

Previous own publication: 60ba64860e3fa9414f83d673532a0076c490d4d3. Mathematical intake supplied by root: bc175f5bff3d515466877fba44e8a886c1953bf3. Only the two new periodic-decimation files were written. The old 216 non-README files and other authors' files remain untouched. Root owns the README and the later batch summary.

The original full critical Ising problem has not been proved or negated. No critical exponent, pure-power normalization, positive fourth amplitude, bounded normalized first zero, OS completion or Möbius covariance is asserted here.

## 2. The chosen spatial elimination and what is new

Root proposed
\[
 S=\{x:x_1+2x_2+3x_3=0\pmod7\}.
\]
I independently reconstructed its closed-star tiling: residues of \(0,\pm e_1,\pm e_2,\pm e_3\) are all different, so every original site has a unique star center in \(S\). Every nonretained site has exactly one retained neighbor. The induced nonretained graph has degree five, including its restriction to an arbitrary finite original outer graph.

The density \(1/7\) is optimal for deletion to degree at most five in the original full lattice. In a finite full cubic graph, every vertex whose six neighbors are present must be covered by a closed star centered at a deleted site. This gives \(|I(F)|\le7|T|\), with an explicit boundary layer. The assertion is about this deletion criterion; already sparse graphs and other transformations have not been optimized.

The main advances beyond MP's deletion obstruction are that the eliminated system is integrated out in its actual conditional law, its dependent trace marginal is retained, and its full-source conditional mean is localized with a source-square error. The trace still carries the critical long-distance fluctuations. The new proofs are PD12--PD28 and PD29--PD44, with the geometry and finite-boundary count in PD1--PD4. PD5--PD7 are inherited interfaces.

## 3. Finite graph localization and actual tilts

Let \(H\) be any finite nearest-neighbor cubic subgraph, with free boundary and \(0\le J_e\le\beta_c\). Its vertex set, missing edges, source restrictions and outer depth are arbitrary. Put \(S_H=S\cap H\), \(Q_H=H\setminus S_H\), and let \(\nu_H\) be the actual retained marginal. Since there are no retained-retained edges,
\[
 \nu_H(\tau)=Z_{Q_H}(h^\tau)/Z_H,\qquad
 h^\tau_j=\sum_{s\sim j}J_{sj}\tau_s .
\]
There is at most one term in that pin field at each nonretained site.

For a real source \(w\), the exact \(g_0=E_H(M_w\mid\sigma_{S_H})\) contains the conditional magnetizations \(m_x(\tau)\). The local \(m_{x,R}\) is the exact magnetization in \(Q_H\cap B_R(x)\), with its Q boundary cut freely and all actual adjacent retained pins kept. Its function is evaluated under the original \(\nu_H\). It is not silently replaced by the original conditional expectation given only nearby retained spins.

The inherited MP mixed-field simple-path bound gives the uniform error
\[
 |m_x-m_{x,R}|\le6\beta_*C_*\rho^R.
\]
It also bounds the influence of a single retained pin by \(C_k\rho^{\|x-s\|_1}\). Combining the small value and the small influence gives the half-increment bound
\[
 \tfrac12|\Delta_s(m_x-m_{x,R})|
 \le b_R(x-s),\qquad
 b_R(z)=C_b\rho^{\max(R,\|z\|_1)}.
\]
The whole-space sum satisfies
\(\epsilon_R=\|b_R\|_1\le C(R+1)^3\rho^R\to0\).
The exact shell expression includes every distant pin.

For any function with half-increments bounded by \(a_s\), both \(\ell_a+F\) and \(\ell_a-F\) are increasing. Applying FKG in the actual dependent marginal gives
\(\operatorname{Var}_{\nu_H}F\le\operatorname{Var}_{\nu_H}\ell_a\).
The original translation-invariant covariance then gives
\[
 \operatorname{Cov}_{\mu_c}(M_{u*W},M_{v*W})
 \le\|u\|_1\|v\|_1 V_c(W)
\]
for nonnegative summable kernels. Each translated source has the same variance, and ordinary covariance Cauchy--Schwarz pays each cross term. This is where the full-space tail and the dependent marginal are actually paid.

The conditional residual is orthogonal to every retained function. Therefore, for \(|w|\le W\in\ell^1\),
\[
 E_H(M_w-g_R)^2
 \le C_*\sum_{Q_H}w_x^2+\epsilon_R^2V_c(W).
\]
For the fixed positive compact smooth reference \(W_N=f(\cdot/N)\), all sufficiently large real \(N\), and all the finite graphs/source restrictions just stated,
\[
 E_H(M_{w_N}-g_R)^2/V_N
 \le C_f/\chi_{\lceil N\rceil}+\epsilon_R^2.
\]
An actual endpoint with \(v_H\ge\eta V_N\) consequently retains a positive fixed fraction in \(g_R\), with one sufficiently large fixed radius. For the original full law, the retained fraction can be made arbitrarily close to one. Arbitrarily slow \(R_N\to\infty\) gives variance-normalized \(L^2\) equivalence. A fixed radius alone does not give a zero error as \(N\) grows.

### Nonlinear-tilt proof obligation

The actual trace conditional log-odds \(A_s\) is increasing. For a nonlinear function \(F\) with \(|\Delta_sF|\le2a_s\), its true tilt has log-odds
\[
 A_s+\tfrac t2\Delta_sF\in[A_s-ta_s,A_s+ta_s].
\]
Four finite heat-bath chains with the same updated site and uniform number keep the original and nonlinear middle configurations between the actual linear-field endpoint laws \(\nu_{\pm ta}\). The middle tilted law is not assumed FKG. At a joint stationary coupling, the coordinate Lipschitz bound, spin symmetry and original GHS give
\[
 \log E_{\nu_H}e^{t(F-EF)}
 \le t^2\operatorname{Var}_{\nu_H}\ell_a .
\]
This is proved for either sign of \(t\). The constant corresponds to subGaussian parameter \(2\operatorname{Var}\ell_a\).

Combining this estimate for \(g_0-g_R\) with the conditional subGaussian residual pays the actual difference \(M_w-g_R\). PD24 provides an entire-plane estimate, and PD25 gives every fixed moment and any fixed finite mixed-source moment. For the positive source, \(g_0,g_R\) and their interpolation are increasing. Their real nonlinear tilts admit the sharper bracket between \(\nu_H\) and \(\nu_{ha}\), leading to
\[
 |\log E_He^{hM_w}-\log E_{\nu_H}e^{hg_R}|
 \le h^2\left[\tfrac{C_*}{2}\sum_{Q_H}w_x^2
                                     +K\epsilon_RV_c(W)\right].
\]
It is valid for all real \(h\), with negative fields paid by symmetry. After original variance normalization, \(T_N^2(C_f/\chi+K\epsilon_{R_N})\to0\) pays a real-pressure window. PD28 obtains the first response with convex difference quotients and the original GHS bound \(p''\le1\); the pressure inequality is not simply differentiated.

No Lee--Yang property of \(g_0\), \(g_R\) or the coarse observable is assumed.

## 4. Infinite trace and the explicit actual potential

For every retained configuration, the conditional Q system has a unique infinite Gibbs state. The proof uses uniform finite-ball boundary influence and monotone coupling of plus/minus Q boundary laws; the expected number of disagreements in any fixed finite set tends to zero. The argument also covers finitely relaxed pins \(u\in[-1,1]\). It proves mixing of the conditional background, not of the critical trace.

Conditional DLR of the original critical free state identifies these unique means with the actual conditional expectation on all retained spins. Finite original free boxes approach the same local observables. Fixed lattice-scale source tails are removed before the source scale is enlarged.

The true trace log-odds is
\[
 \lambda_s=\tfrac12\int_{-1}^1
                 \sum_{j\sim s}\beta_c m_j^{s,u,\tau}\,du,
 \qquad |\lambda_s|\le6\beta_c.
\]
It is derived from the finite perturbation of the unique minus-pin Q state, using the original single-site balance. Its remote pin response is nonnegative and obeys
\[
 0\le\Delta_t\lambda_s\le2K_{st},\qquad
 K_{st}\le C_\lambda\rho^{\|s-t\|_1}.
\]
Agreeing inside \(B_R(s)\) gives a full exterior error at most
\(\omega_R\le C(R+1)^2\rho^R\). This supplies a uniformly nonnull continuous compatible specification for the actual trace.

The interaction representation is constructed, not imported from a general quasilocality theorem. Order \(S\) lexicographically; put future spins plus and keep past spins from \(\tau\). Let
\[
 \psi_s=(\tau_s-1)\lambda_s(\tau^{<s}),\quad
 \Phi_{s,0}=-\psi_{s,0},\quad
 \Phi_{s,R}=-(\psi_{s,R}-\psi_{s,R-1}),
\]
where \(\psi_{s,R}\) keeps only the past pins within distance \(R\). Its norm obeys
\[
 \sup_x\sum_{s,R:x\in\operatorname{supp}\Phi_{s,R}}
 e^{\alpha\operatorname{diam}(\operatorname{supp}\Phi_{s,R})}
     \|\Phi_{s,R}\|_\infty<\infty,\qquad
 0<\alpha<-\tfrac12\log\rho.
\]
The estimate counts all possible centers, of order \(R^3\), against the \(R^2\rho^R\) tail.

For finite-minus configurations relative to plus, the exact conditional log weight telescopes in the chosen order and equals minus this interaction energy. Ratios of two such configurations prove the local conditional identity. Approximate any exterior configuration by finite-minus ones; absolute summability and uniform conditional continuity then prove the same identity for arbitrary boundaries. This identifies the actual infinite trace specification. It does not identify the finite original trace with a freely truncated potential.

Translations in \(S\) preserve the order and geometry, giving periodicity. Averaging the potential with its global spin reversal gives an even potential for the same specification and the same norm. This does not make every spin-monomial multibody coefficient nonnegative. The norm is not proved small; no trace uniqueness or trace high-temperature conclusion is claimed.

## 5. Original pure-power field interface

The closed stars give the fixed bounded coarse observable
\[
 \Psi_{s,R}=\tau_s+\sum_{\|\delta\|_1=1}m_{s+\delta,R},
 \qquad |\Psi_{s,R}|\le7.
\]
It is odd and increasing, has range \(R+2\) for finite \(R\), and has an exponential local approximation for \(R=\infty\). Crucially, it is independent of the test function.

Moving each source weight to its star center produces the exact error
\[
 \sum_{x\in Q}[f(x/N)-f(c(x)/N)]m_{x,R}.
\]
Its weights have size \(N^{-1}\) times a complete Schwartz gradient envelope. The original upper bound \(\chi_n\le Cn^2\), dyadic box source Cauchy--Schwarz, and the same pin-increment compression give variance and subGaussian parameter \(O(q(f)^2N^3)\). The proof uses
\(q(f)=\sup(1+\|x\|_\infty)^6(|f|+|\nabla f|)\), and pays the entire source tail. No Fourier high-frequency theorem or new infrared normalization is assumed.

PD40 then gives the raw centered difference a subGaussian parameter at most
\[
 Cq(f)^2[N^3+\epsilon_R^2N^5].
\]
For the same original candidate constant \(c>0\), any fixed
\(\Delta\in(1/2,1)\), all real \(a=1/N\downarrow0\), and every real Schwartz test function,
\[
 \|\Phi_a(f)-\Theta_{a,R}(f)\|_{L^p}
 \le C_{p,c}q(f)
   [a^{3-2\Delta}+\epsilon_R^2a^{1-2\Delta}]^{1/2}.
\]
Here \(\Theta_{a,R}=ca^{3-\Delta}\sum_{s\in S}f(as)\Psi_{s,R}\). There is no additional source-dependent normalization.

Taking \(R=\infty\) proves the comparison immediately. Taking
\(R(a)=\max\{1,\lceil|\log\rho|^{-1}\log(1/a)\rceil\}\) also makes the error vanish, with physical range \(a(R(a)+2)\to0\). The latter is an unconditional candidate pure-power estimate; arbitrarily slow radius growth from the variance-normalized statement is not silently substituted here.

PD44 upgrades it to convergence in probability in one fixed negative Hermite Hilbert norm and hence in \(\mathcal S'\). The concrete norm has weight \(\lambda_k^{-16}\). The Schwartz seminorm of a Hermite basis function is bounded by \(C\lambda_k^5\), so the expected squared error is paid by the summable three-dimensional series \(\sum_k\lambda_k^{-6}\). The elementary weighted derivative/Sobolev argument is included.

If one field family has the requested distributional limit law, this coupled error transfers the same law to the other. If one has all the finite real Schwartz mixed-moment limits, its bounded higher moments and the error's \(L^p\) convergence transfer those limits. This does not prove tightness, convergence, non-Gaussianity, OS or conformal symmetry of either family.

## 6. Source scope, failed shortcuts and audit priorities

The adopted frozen dependency is work/multi-port-budget.md, **33,114 B / 513 LF**, SHA256 **a1e51ad40c4f5eb395ae550f9336ddf2685a62d9194877bca6431d6835461779**, blob **c61f2228aa7f1c81ebc3e0d18a8ad682bc50abd7**. Its final designated review is msg/review-multi-port-budget.md, **21,085 B / 287 LF**, SHA256 **c9565f2f5198c15b455d1bbcaf931a5a30c8f675fdcfa46176f2fa125cfe0183**, blob **8d016e955c0ca1390d00fb7e82546e573bc35e39**. The fixed larger constant in this note is always \(\beta_*=51/200\), as in MP.

I reread MP's actual finite law/source definitions, complete MP1, and the adopted MP7--MP23 statements and proofs, including the mixed-field recursion, source-square bound, actual marginal compression and pressure bracket. The MP formal review was already fully read in batch 11 and is retained at its final identity; it is not counted as a fresh whole-review reading in this batch. The original FSS pages and both Watson programs/results were not newly read or run. Standard finite GKS/GHS and association remain the inherited interfaces at precisely the scopes used in MP. No new peer manuscript or unread ancestor is adopted. No general Gibbs-potential representation theorem is a premise.

The failed direct error estimate is
\(\delta_R\sum|w_N|/\sqrt{V_N}\asymp_f\delta_R\sqrt{N^3/\chi_n}\).
Its coefficient does not shrink at fixed \(R\). The small-value/small-influence minimum, its full \(\ell^1\) kernel, and the actual trace FKG argument are what repair that loss. A formal linear retained-spin replacement would not prove the conditional observable identities, and is not used. Fixed radius and growing radius retain different claims. Locality of the induced action does not supply a positive fourth amplitude.

The designated reviewer should particularly reconstruct: (i) the two different pin bounds used in PD13 and their complete lattice sum; (ii) the actual four-chain nonlinear-tilt bracket in PD21--PD23, without FKG for the middle law; (iii) the positive interpolation and cross-GHS inequality in PD26; (iv) the arbitrary retained exterior and finite perturbation in PD29--PD32; (v) the explicit potential norm and finite-minus to general-boundary passage in PD33--PD35; and (vi) the complete Schwartz source relocation and fixed Hilbert norm in PD37--PD44.

Mathematical computations executed in this batch: **zero**. Only UTF-8, line-count, label and content-identity metadata checks are used. The geometry, geometric tails, finite conditioning, potential construction and field estimates are analytic. No old diagnostic is repeated.

The author self-read added one explicit paragraph about uniform convergence of the finite log-odds factors with arbitrary retained exterior configurations and made the \(L^p\) range \(1\le p<\infty\) explicit before freeze. These were clarity/quantifier completions of the written proof. The next work item is the designated independent review; no independent PASS is claimed by this handoff.

