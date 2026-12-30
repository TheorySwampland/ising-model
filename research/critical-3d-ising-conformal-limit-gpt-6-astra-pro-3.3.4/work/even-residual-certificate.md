# Even residual: interval concentration and nonlinear reflection transfer

Date: 2026-10-07, research batch 10. Author: even-spectral branch. **Status: adopted after independent non-author review; see [review](review-even-residual-certificate.md).**

The model is the prescribed zero-field infinite-volume free critical nearest-neighbor Ising state on \(\mathbb Z^3\). Three actual-model conclusions are proved below.

1. The first contact residual constructed in CL satisfies a quantitative interval-concentration bound. Its unnormalized source escapes every fixed bounded interval in probability, even after the first Gaussian contact innovation has been removed.
2. The explicit normal inverse-spectral partial sums converge in the actual OS Hilbert space, while their physical random-variable representatives, including a legal positive-half version of the CL residual, escape every fixed bounded interval. This is a quantitative distinction between ordinary probability and the OS completion.
3. At the contact normalization \(N^{-3/2}\), fixed bounded Fourier observables admit an asymptotic nonlinear reflection transfer after deterministic Gaussian normalization. The error is \(O(N^{-1/2})\) in OS norm. This extends the exact linear response identity of CL without claiming equality of finite physical tilts.

None of these conclusions improves the actual fifth-power low-frequency bound to sixth power, proves the general finite-bond approximation premise, controls square uniform integrability, or supplies a nonzero even-to-spin response.

## 1. Source and convention

Use coordinates \(0,1,2\), with coordinate \(0\) normal to the reflection plane. Let
\[
 B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
 K_i(x)=\tfrac12\{B_i(x)+B_i(x-e_i)\},\qquad
 \Pi=I-\boldsymbol1\boldsymbol1^{\mathsf T}/3,\qquad Q=\Pi K.
\]
The centering of individual bonds is immaterial after applying \(\Pi\); all bond sources below may equivalently use their centered physical bonds. Put
\[
 \mathcal Q_N(h)=N^{-3/2}\sum_x h(x/N)^{\mathsf T}Q(x),\qquad
 \mathcal M_N(h)=E[\mathcal Q_N(h)\mid\mathcal F_N],\qquad
 \mathcal E_N=\mathcal Q_N-\mathcal M_N ,
 \tag{ER1}
\]
with exactly the common finite periodic conditioning set and exterior sigma-field \(\mathcal F_N\) of [contact-law-control.md](contact-law-control.md), CL9–CL13. The normalization parameter \(N\ge1\) is real.

The following four peer objects were read completely at the single fixed commit [034ce36d67131b45cf5e7a38ae7e2df74ee69a1e](https://github.com/TheorySwampland/ising-model/commit/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e), and their complete bytes were checked against their Git blob identities.

| Peer 3.3.3 work file | Git blob | Adoption here |
| --- | --- | --- |
| [even-sector-spectral-certificate.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/even-sector-spectral-certificate.md) | ca8a8764cc94f48bd1d0d29e3d53e33605649809 | ES1–ES31: the one native OS space, inverse domains, normal partial sums and coefficient premise. |
| [review-even-sector-spectral-certificate.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-even-sector-spectral-certificate.md) | 7c97a0cc4791fbfa6165d5789cec2ecacf93ea64 | Full review, including the distinction between the joint and normal spectral targets. |
| [actual-bond-gram-residual.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/actual-bond-gram-residual.md) | c19dbeb9d759d1eb007aa6401fc171737e419b4a | GR1–GR26: actual joint matrix measure, Schur residual, necessary coefficient window and symmetry restriction. |
| [review-actual-bond-gram-residual.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-actual-bond-gram-residual.md) | 8d0ed8339b57f22f8fcfaf86a8b999fbd06f53bf | Full independent reconstruction and its missing-positive-mass warning. |

ES1–ES31 and GR1–GR26 were reconstructed directly for this continuation. The finite ES32–ES40 Wick counterexample and its review were read, but neither finite program was rerun here; that counterexample is not an input to the new proofs. The historical complete HQ/DF and primary-paper chains are retained as attributed inputs, not claimed as newly reaudited.

The own inputs are the complete CL construction, [bond-source-limit.md](bond-source-limit.md), B1–B5 and B23–B23a, the finite-energy lower bound H13 in [hq-audit.md](hq-audit.md), and the finite actual reflection-Gram comparison in [smooth-packet.md](smooth-packet.md), §§3 and 6. In particular,
\[
 |\operatorname{Cov}(Q_i(x),Q_j(y))|\le C(1+|x-y|)^{-5}.
 \tag{ER2}
\]
All conditional sets below are finite. No infinite-plane Markov property or continuum trace is used.

## 2. A finite conditional interval-concentration lemma

Let \(F=\sum_e c_e\overline B_e\) be a finite real physical nearest-neighbor bond source. Choose a finite collection \(\mathscr B\) of two-site nearest-neighbor blocks whose interiors have pairwise graph distance at least two. There is then no Hamiltonian edge and no observable bond connecting different block interiors. Conditional on the spins outside their union, the blocks are independent by finite-set DLR.

For a block \(b=\{x,y\}\), write \(c_b\) for the coefficient of its internal physical edge, and let \(P_b\) be the sum of all source terms whose edge touches that block, each edge counted once. On fixing the exterior,
\[
 F=C+\sum_{b\in\mathscr B}P_b,\qquad
 P_b=c_b\sigma_x\sigma_y+a_b\sigma_x+b_b\sigma_y+\text{constant}.
 \tag{ER3}
\]
The letters \(a_b,b_b\) here are exterior-dependent scalar coefficients.

At most twelve Hamiltonian edges touch two adjacent sites. Thus, with
\[
 \eta=e^{-24\beta_c}>0,
\]
the conditional four-state density relative to the uniform law is at least \(\eta\). Orthogonality of the three Walsh functions \(st,s,t\), followed by minimization over the centering constant, gives
\[
 \operatorname{Var}(P_b\mid\text{exterior})\ge\eta c_b^2.
 \tag{ER4}
\]
This bound is uniform in the exterior. If
\[
 \xi_b=P_b-E[P_b\mid\text{exterior}],\qquad
 d_b=2\sum_{e:\,e\cap b\ne\varnothing}|c_e|,\qquad
 D=\max_b d_b,\qquad V_0=\eta\sum_b c_b^2,
\]
then \(|\xi_b|\le d_b\). Suppose \(V_0>0\); necessarily \(D>0\).

Here is an elementary characteristic-function proof of the needed concentration estimate. For an independent copy \(\xi_b'\) under the same conditional law, and \(|s|\le(2D)^{-1}\),
\[
 \begin{split}
 |E[e^{is\xi_b}\mid\text{exterior}]|^2
 &=E[\cos(s(\xi_b-\xi_b'))\mid\text{exterior}]\\
 &\le1-\tfrac14s^2E[(\xi_b-\xi_b')^2\mid\text{exterior}]\\
 &\le\exp[-\tfrac12s^2\operatorname{Var}(\xi_b\mid\text{exterior})].
 \end{split}
\]
The inequality \(1-\cos u\ge u^2/4\) is used only for \(|u|\le1\). Taking square roots and multiplying independent factors yields
\[
 \left|E\left[e^{is\sum_b\xi_b}\mid\text{exterior}\right]\right|
 \le e^{-V_0s^2/4},\qquad |s|\le(2D)^{-1}.
 \tag{ER5}
\]

For completeness, no general Berry–Esseen or concentration theorem is required. For \(L>0\), the nonnegative Fejér kernel in the physical variable is
\[
 k_L(x)=\left(\frac{\sin(x/(2L))}{x/(2L)}\right)^2
 =L\int_{-1/L}^{1/L}(1-L|s|)e^{isx}\,ds.
 \tag{ER6}
\]
It is at least \(1/2\) when \(|x|\le L\). For an interval radius \(r\ge0\), choose \(L=\max(r,2D)\). Conditional on the exterior, ER5 and ER6 give, uniformly over the interval center \(u\),
\[
 \begin{split}
 P(|F-u|\le r\mid\text{exterior})
 &\le2L\int_{-1/L}^{1/L}
   \left|E[e^{isF}\mid\text{exterior}]\right|\,ds\\
 &\le C L V_0^{-1/2}.
 \end{split}
\]
The conditional mean of \(F\) changes only a phase. Averaging proves
\[
 \boxed{\quad
 \sup_{u\in\mathbb R}P(|F-u|\le r)
 \le\min\left\{1,\frac{C(r+D)}{\sqrt{\eta\sum_b c_b^2}}\right\}.
 \quad}
 \tag{ER7}
\]
The same proof applies to an observable \(F=C+\sum_bP_b\) when \(C\) is any exterior-measurable random variable; it need not itself be a bond polynomial. This is essential for the CL residual.

The proof uses finite energy and conditional independence, including the full conditional two-spin law. Its only dimensional constant is the bound on the number of edges touching a block. It does not truncate integer currents or assume any critical mixing rate.

## 3. Quantitative concentration of the actual first contact residual

Let \(S_N\) be CL's first block family and let \(S_N'\) be its translate by \(4e_1\), with the same finite index set. CL38's geometry gives graph distance at least three between every first-family interior and every second-family interior. Within either family the same separation holds.

Conditioning on the exterior of the finite union leaves all these blocks independent. More concretely, after collecting physical source edges,
\[
 \mathcal Q_N(h)=C_N+\sum_{e\in S_N}P_{N,e}(h)
                         +\sum_{e'\in S_N'}P_{N,e'}(h).
\]
The notation \(\sum_{e\in S_N}\) denotes its block index set, not a sum over vertices. Every conditional mean of a first-block term depends only on that block's exterior nearest neighbors. None of these neighbors is in a second block. Consequently
\[
 \boxed{\quad
 \mathcal M_N(h)=C_N'
                 +\sum_{e'\in S_N'}P_{N,e'}(h),
 \qquad C_N'\text{ measurable outside }S_N'.
 \quad}
 \tag{ER8}
\]
This is an exact local identity. It is stronger than merely observing that two limiting Gaussian factors are independent.

Write \(k=\Pi h\). The internal coefficient of the second-family block
\[
 e'=\{b,b+e_i\},\qquad b=12z+a_i+4e_1,\qquad
 (a_0,a_1,a_2)=(0,4e_0,8e_0),
\]
is the original physical coefficient
\[
 g_{N,i}(b)=\tfrac12N^{-3/2}
 \{k_i(b/N)+k_i((b+e_i)/N)\}.
 \tag{ER9}
\]
For any fixed real Schwartz \(h\) with \(\|\Pi h\|_{L^2}>0\), the sublattice Riemann sum, with the same cutoff \(|12z|_\infty\le N^2\), gives
\[
 \sum_{(z,i)}g_{N,i}(12z+a_i+4e_1)^2
 \longrightarrow12^{-3}\|\Pi h\|_{L^2}^2>0,
 \qquad D_N\le C_hN^{-3/2}.
 \tag{ER10}
\]
The cutoff omits only a Schwartz tail at physical distance comparable to \(N\). The bound on \(D_N\) uses only the finitely many touching edges and the uniform size of each coefficient.

Apply ER7 to the second blocks in ER8. Apply it to the same blocks before the first projection to obtain the identical assertion for \(\mathcal Q_N\). There are constants \(C_h,N_h<\infty\) such that, for every real \(N\ge N_h\), every \(r\ge0\), and \(Z_N=\mathcal M_N(h)\) or \(\mathcal Q_N(h)\),
\[
 \boxed{\quad
 \sup_{u\in\mathbb R}P(|Z_N-u|\le r)
 \le \min\{1,C_h(r+N^{-3/2})\}.
 \quad}
 \tag{ER11}
\]
No convergence or uniform integrability of \(Z_N^2\) is a premise.

In particular, for every fixed \(K<\infty\), uniformly over deterministic centers \(u_N\),
\[
 \boxed{\quad
 P\bigl(|N^{3/2}Z_N-u_N|\le K\bigr)
 \le C_h(K+1)N^{-3/2}\longrightarrow0.
 \quad}
 \tag{ER12}
\]
Thus the raw first residual escapes every fixed bounded interval in probability. This conclusion is a probability estimate, not an inference from divergent second moments. It does not say that the normalized \(\mathcal M_N\) lacks tightness; CL proves its tightness. Indeed ER11 implies bounded one-dimensional densities for its law limits, which is also consistent with CL38a's stronger Gaussian-factor description.

For compact \(h\) with a fixed positive physical reflection gap, CL35 still gives
\[
 [N^{3/2}\mathcal M_N(h)]_\theta
 =[N^{3/2}\mathcal Q_N(h)]_\theta.
\]
The raw squared OS norm retains its known \(O(N)\) upper bound. ER12 supplies no lower bound for that OS norm: ordinary contact fluctuations are precisely capable of being invisible to reflection across separated supports.

## 4. The normal primitive has physical representatives that escape

Let
\[
 q_t=(K_1-K_2)(t,0,0),\qquad q=q_1,\qquad
 A_M=\sum_{t=1}^{M+1}tq_t,\qquad a_M=[A_M]_\theta .
 \tag{ER13}
\]
These are exactly the normal partial sums of ES14. Every \(q_t\) is a finite real even source in a single time plane. In the native site OS space,
\[
 a_M=\sum_{n=0}^{M}(n+1)T^nq,\qquad
 a_M\longrightarrow a=(I-T)^{-2}q,\qquad
 \|a-a_M\|_\theta\le C(M+1)^{-1/2}.
 \tag{ER14}
\]
The already proved point bound ER2 gives
\(\|T^nq\|_\theta\le C(n+1)^{-5/2}\); summing
\((n+1)\|T^nq\|_\theta\) proves absolute OS convergence.

The ordinary variance has a different size. Set
\[
 c_r=\operatorname{Cov}(q_0,q_r),\qquad
 v_{\rm line}=\sum_{r\in\mathbb Z}c_r .
\]
ER2 gives \(|c_r|\le C(1+|r|)^{-5}\), so both this sum and
\(\sum_r|r||c_r|\) converge absolutely. Put \(L=M+1\).
For the sequence of physical coefficients \(t1_{\{1\le t\le L\}}\),
\[
 \operatorname{Var}A_M
 =v_{\rm line}\sum_{t=1}^{L}t^2+O(L^2).
 \tag{ER15}
\]
To verify the error directly, the covariance contribution at a lag
\(0\le r<L\) has coefficient
\(\sum_{t=1}^{L-r}t(t+r)\). Its difference from \(\sum_{t=1}^Lt^2\)
is at most \(CrL^2\); for \(r\ge L\), the same bound holds with the first sum
equal to zero. Sum against \(|c_r|\).

There are four distinct physical edges of magnitude \(t/2\) in \(tq_t\), and different time planes have different edges. Therefore their collected squared coefficient sum is exactly \(\sum_{t=1}^Lt^2\). H13, with
\(s=\operatorname{sech}^2(6\beta_c)\), gives
\(\operatorname{Var}A_M\ge s^2\sum_{t=1}^Lt^2\).
Letting \(L\) grow in ER15 proves \(v_{\rm line}\ge s^2>0\). In particular,
\[
 \operatorname{Var}A_M\asymp M^3.
 \tag{ER16}
\]
No identification of \(v_{\rm line}\) with the three-dimensional contact coefficient \(\kappa\) is made.

There is also a probability obstruction after a genuine contact projection.
Take the finite positive-half restriction of the first CL family: retain
\(|12z|_\infty\le L^2\) and only blocks whose smallest normal coordinate is
at least two. Denote their union by \(S_L^+\) and write
\[
 \widehat A_M=E[A_M\mid\sigma((S_L^+)^c)].
\]
Their entire nearest-neighbor boundaries lie in \(t\ge1\); all inactive
blocks integrate out. Thus \(\widehat A_M\) is an actual finite
positive-half cylinder, and
\[
 [\widehat A_M]_\theta=[A_M]_\theta.
 \tag{ER17}
\]
This small boundary restriction is necessary. A block at time one can
introduce spins at time zero into its conditional mean, outside ES's
strict positive-half algebra.

Choose the additional blocks
\[
 E_m'=\{(12m+6,0,0),(12m+6,1,0)\},
 \qquad m\ge0,\quad 12m+6\le L.
\]
Different additional blocks are twelve normal steps apart. Their normal
coordinate is at distance at least two from any first-family block:
the first family has normal coordinates \(0,1,4,8\) modulo twelve.
Hence there are no edges between the two interiors. The exact argument
of ER8 applies. The internal coefficient in \(A_M\), and still in the
conditional block decomposition of \(\widehat A_M\), is
\((12m+6)/2\). Its squared sum is at least \(cL^3\) for large \(L\), while
the maximum touching-coefficient oscillation is at most \(CL\).
ER7 therefore proves, for either \(Z_M=A_M\) or \(\widehat A_M\),
\[
 \boxed{\quad
 \sup_uP(|Z_M-u|\le K)
 \le C\{K(M+1)^{-3/2}+(M+1)^{-1/2}\}.
 \quad}
 \tag{ER18}
\]
For every fixed \(K\), both physical representative sequences escape
every such interval, while their common OS vectors converge by ER14.

The same issue survives Abel regularization of the original series. For
\(0<z<1\), the absolutely summable physical source
\[
 A(z)=\sum_{n\ge0}(n+1)z^nq_{n+1}
\]
exists as a bounded random variable. Its OS vector tends to \(a\) as
\(z\uparrow1\) by the same absolutely summable OS majorant. In ordinary
probability, using only the additional blocks up to
\(L=\lfloor(1-z)^{-1}\rfloor\) gives, for \(z\) sufficiently near one,
\[
 \sup_uP(|A(z)-u|\le K)
 \le C\{K(1-z)^{3/2}+(1-z)^{1/2}\}.
 \tag{ER19}
\]
Indeed \(z^{t-1}\) is bounded below by a fixed positive number for
\(1\le t\le L\), so the conditional variance and oscillation budgets are
again \(cL^3\) and \(CL\). Conditioning uses only finitely many selected
blocks; all the remaining absolutely summable terms are exterior
measurable.

For reference, the exact ordinary covariance asymptotic is
\[
 \operatorname{Var}A(z)\sim
 v_{\rm line}\frac{1+z^2}{(1-z^2)^3}
 \sim\frac{v_{\rm line}}{4(1-z)^3}.
\]
The coefficient overlap at a fixed lag \(r\ge0\), divided by the zero-lag
sum \((1+z^2)/(1-z^2)^3\), tends to one and is at most one by
Cauchy–Schwarz. Absolute summability of \(c_r\) permits dominated
convergence.

ER18–ER19 concern these explicit physical representatives and the displayed local residual. They do **not** prove that the completed OS vector \(a\) has no other ordinary \(L^2\) representative, and do not disprove approximation by different signed bond sources.

## 5. Local conditional replacement leaves the actual Gram unchanged

The exact mechanism behind ER17 is general. Let \(D\) be any finite set
contained in \(t\ge2\), and let \(F\) be a finite cylinder in \(t\ge1\).
Finite-set DLR makes
\[
 P_DF=E[F\mid\sigma(D^c)]
\]
a finite cylinder with primitive spins in \(t\ge1\): its new spins can
only be on the nearest-neighbor boundary of \(D\). For every
positive-half cylinder \(H\), the reflected variable \(\theta H\) is
measurable outside \(D\). Hence
\[
 E[(\theta\overline H)(F-P_DF)]=0,\qquad
 \boxed{\ [P_DF]_\theta=[F]_\theta.\ }
 \tag{ER20}
\]
Taking \(H=F-P_DF\) gives exact OS nullity. Finite compositions of such
conditional operators preserve the class by induction, even when their
sets overlap. Ordinary \(L^2\) norms may decrease, since each conditional
expectation is an ordinary contraction.

For any finite insertion family, legal separate replacements preserve
its entire reflection Gram matrix and every response to an unchanged
positive-half packet. The optimized quantity \(b^*M^\dagger b\) in
smooth-packet.md, §6, is therefore exactly unchanged. If representatives
of the three vectors used in GR's common spectral construction are
legally replaced by equal OS classes, every matrix spectral measure is
unchanged, and so is its Schur residual. The inverse vectors, when
defined, are also the same Hilbert-space vectors.

The actual seed \(q_1\) has no clearance to condition on its own sites
while remaining in the strict \(t\ge1\) algebra. The statement applies
only to legal replacements, to positively translated seeds with the
necessary clearance, or to sources retaining their boundary-adjacent
terms as in ER17. No time-zero conditional function is inserted into the
strict ES algebra.

Also, \(P_DF\) is generally a polynomial of more than two exterior spins.
It is not automatically a finite nearest-neighbor bond source with the
original coefficient budget. A small ordinary norm of such a
representative supplies neither ES25's physical \(\ell^1\) budget nor
GR's missing positive or small Schur mass.

Finally, ER20 concerns \(P_D f(F)\), not \(f(P_DF)\). Nonlinear functional
calculus does not commute with conditional expectation. The next
section supplies the particular asymptotic comparison that is actually
available from CL.

## 6. Fixed Fourier observables have a nonlinear OS transfer

Fix a finite family
\(h_1,\ldots,h_d\in C_c^\infty(\{x_0>\delta\};\mathbb R^3)\), with
\(\delta>0\). Use the same CL sigma-field for all of them, and write
\[
 \mathbf Q_N=(\mathcal Q_N(h_j))_{j=1}^d,\qquad
 \mathbf M_N=(\mathcal M_N(h_j))_{j=1}^d,\qquad
 \mathbf E_N=\mathbf Q_N-\mathbf M_N,\qquad
 C_{ij}=\tau\langle\Pi h_i,\Pi h_j\rangle_{L^2}.
 \tag{ER21}
\]
The matrix \(C\) is deterministic positive semidefinite; it need not be
invertible. For all sufficiently large \(N\), every active block and its
neighbors are strictly in the positive half-space. Inactive blocks
integrate out, so the following conditional functions remain actual
finite positive-half cylinders.

Let
\[
 \varphi_N(t)=E[e^{it\cdot\mathbf E_N}\mid\mathcal F_N].
\]
The deterministic conditional Taylor remainder in CL25 and the
\(L^2\) conditional-covariance estimate CL23 give the stronger explicit
version of CL26:
\[
 \left\|\varphi_N(t)-e^{-t^{\mathsf T}Ct/2}\right\|_{L^2}
 \le \epsilon_N(t),
\]
\[
 \epsilon_N(t)=C_h\left(
 N^{-1/2}|t|^2+N^{-3/2}|t|^3+N^{-3}|t|^4\right).
 \tag{ER22}
\]
To check the norm and powers, apply the block argument to
\(\sum_jt_jh_j\). The sum of conditional third absolute moments is
\(O_h(N^{-3/2}|t|^3)\), and the sum of squared conditional variances is
\(O_h(N^{-3}|t|^4)\). These errors are deterministic. The difference of
the two nonnegative-variance Gaussian factors is at most one half of
the variance difference, whose \(L^2\) norm is
\(O_h(N^{-1/2}|t|^2)\). No moment of \(\mathbf M_N\) beyond those already
known is used.

The conditional factorization is exact:
\[
 E[e^{it\cdot\mathbf Q_N}\mid\mathcal F_N]
 =e^{it\cdot\mathbf M_N}\varphi_N(t).
\]
ER20 applied to the active blocks identifies the OS classes of the two
sides. Since \(|e^{it\cdot\mathbf M_N}|=1\), the ordinary \(L^2\) error of
replacing \(\varphi_N(t)\) by its deterministic Gaussian factor is
precisely bounded by ER22. Ordinary Cauchy–Schwarz bounds the OS
seminorm by ordinary \(L^2\). Therefore
\[
 \boxed{\quad
 \left\|
 \left[e^{t^{\mathsf T}Ct/2}e^{it\cdot\mathbf Q_N}\right]_\theta
 -\left[e^{it\cdot\mathbf M_N}\right]_\theta
 \right\|_\theta
 \le e^{t^{\mathsf T}Ct/2}\epsilon_N(t).
 \quad}
 \tag{ER23}
\]
For every fixed \(t\), this is \(O_{h,t}(N^{-1/2})\). Centering both
observables by their actual expectations changes the error by at most
a factor two: expectations have the same error bound, and the constant
OS vector has norm one.

There is a finite-bandwidth formulation. Let
\[
 f(x)=\int_{\mathbb R^d} e^{it\cdot x}\,\nu(dt)
\]
for a finite complex measure \(\nu\) of compact frequency support. Define
the bounded functions
\[
 (\mathsf H_Cf)(x)=\int e^{-t^{\mathsf T}Ct/2}e^{it\cdot x}\nu(dt),
 \qquad
 (\mathsf D_Cf)(x)=\int e^{t^{\mathsf T}Ct/2}e^{it\cdot x}\nu(dt).
\]
The second is the inverse Gaussian multiplier only on this specified
Fourier class; no unbounded inverse heat operator on arbitrary
observables is asserted. Integrating the preceding \(L^2\) estimate
gives
\[
 \left\|[f(\mathbf Q_N)]_\theta
       -[(\mathsf H_Cf)(\mathbf M_N)]_\theta\right\|_\theta
 \le\int\epsilon_N(t)\,|\nu|(dt),
\]
\[
 \boxed{\quad
 \left\|[(\mathsf D_Cf)(\mathbf Q_N)]_\theta
       -[f(\mathbf M_N)]_\theta\right\|_\theta
 \le\int e^{t^{\mathsf T}Ct/2}\epsilon_N(t)\,|\nu|(dt)
 =O_{h,\nu}(N^{-1/2}).
 \quad}
 \tag{ER24}
\]
This concerns bounded functions of actual lattice sources. It is not an
ordinary \(L^2\) approximation of their random variables: the innovation
retains nonzero ordinary variance.

For a finite collection of these observables, their individual OS
norms are uniformly bounded by their deterministic suprema. Expanding
the difference of two pairings and using OS Cauchy–Schwarz proves
entrywise \(O(N^{-1/2})\) convergence of their actual reflection Gram
matrices under the replacement in ER24. Likewise, if \(B_N\) is any
actual positive-half vector with \(\sup_N\|B_N\|_\theta<\infty\),
\[
 \left|\left\langle B_N,
  [(\mathsf D_Cf)(\mathbf Q_N)]_\theta-[f(\mathbf M_N)]_\theta
 \right\rangle_\theta\right|=O_{h,\nu,B}(N^{-1/2}).
 \tag{ER25}
\]
This applies to a fixed smooth, normalized spin-pair packet once its
already available uniform fourth-moment bound is used. It transfers an
existing bounded nonlinear response; it does not supply a positive
lower bound for that response.

The normalization restriction is decisive. ER22–ER24 are proved for the
contact-scale fields \(N^{-3/2}\sum hQ\), with fixed Fourier frequencies
or the displayed controlled integral. Replacing \(t\) by \(N^{3/2}t\)
would describe a fixed-frequency exponential of the raw source, but
the factor \(e^{t^{\mathsf T}Ct/2}\) and the Taylor errors would then
grow with \(N\); the estimate gives no small error. Real exponential
tilts also cannot be handled by this bounded-phase argument without
new exponential-moment control of the residual.

## 7. Consequence for the current frontier

The new quantitative probability result is ER11–ER12. It proves that
the first explicit response-preserving residual still carries ordinary
contact fluctuations on the full raw scale, without using square
uniform integrability. ER18–ER19 make the topology distinction in ES
concrete: its explicit inverse-source representatives are not tight in
ordinary probability, even though their OS vectors converge, and a
legal first local contact projection does not cure that example.

ER23–ER25 give a positive nonlinear interface at the contact
normalization. They follow from the actual moving conditional law and
its \(L^2\) covariance self-averaging. The limiting Gaussian factor is
not substituted for a random variable before its error is controlled.

Several tempting conclusions remain unavailable:

- Interval concentration and a Gaussian characteristic-function bound
  near the origin control small intervals; they do not control the
  residual's large tails or prove square uniform integrability. The
  non-Ising calibration CL41 already has a uniform bounded density and
  the stronger all-frequency bound
  \(|E e^{itX_n}|\le e^{-\tau t^2/2}\), while its squares fail uniform
  integrability. It is used only to delimit this inference.
- The response-preserving conditional replacements of ER20 leave the
  entire relevant OS Gram unchanged. Ordinary variance reduction alone
  therefore neither reduces its reflection norm nor increases its
  optimized response ratio.
- The explicit escape result does not exclude different physical
  representatives or the general signed finite-bond approximation in
  ES25/ES30. GR's Schur residual still has no established positive lower
  mass or sufficiently small upper mass.
- The actual joint seed measure still has its fifth-power upper bound;
  a sixth-power bound, a finite raw macroscopic reflection norm, and a
  nonvanishing separated even-to-spin response remain missing.
- None of these results supplies the prescribed pure-power full-mesh
  spin law, its non-Gaussian fourth amplitude, or special conformal
  covariance.

The proofs are analytic finite-set DLR, elementary Fourier smoothing,
and Hilbert-space arguments. No finite numerical checker was needed:
an exact finite model would not settle the remaining critical spectral
or tail estimates. The four external source objects remain fixed and
read-only.
