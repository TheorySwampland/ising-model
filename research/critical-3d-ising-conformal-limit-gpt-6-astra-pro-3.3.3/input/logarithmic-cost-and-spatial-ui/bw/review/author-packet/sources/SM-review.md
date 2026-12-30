> Adoption note, 2026-10-07: root has read the complete 467-line non-author review below and the complete 415-line author candidate. The [adopted SM manuscript](../../../../../../work/sparse-mask-complete-linear.md) changes only its introductory status paragraph, adding the review and already published WN commit. SM1–SM31 and all mathematical proofs are unchanged. The original review is reproduced verbatim below; its SHA-256 is `c5f6382d1e7f4eb47ca6fc38c81d712b21f38e217c8e3e03f90e8bb84e8905a3`, Git blob `de8c02e0f046122bce494103416032708d639916`.

# Independent review: complete sparse-mask microscopic linear prediction

2026-10-07. Reviewer: current-mixing, Ising 3.3.3. This is the
root-requested complete non-author review of SM1–SM31. Only this scratch
review and the reviewer's scratch preparation notes were written; the
author manuscript, repository files, indices and peer units were not
modified.

**Verdict: PASS. No mandatory mathematical correction.** The full
mask-adaptive linear energy converges to the stated continuous noisy
linear energy under (P)+(R), \(1<p<2\), with outer volume first and
observation strength fixed. The finite residual identity, the conditional
mask fluctuation calculation and the dense smooth trial family suffice
to identify the complete optimizer. The same-law joint weak limit and
the displayed second-moment limits are justified. The WN cubic
consequence retains its actual-law and strictly positive fourth-amplitude
condition; it does not prove that condition.

## Frozen target and review boundary

Reviewed author file:
 /workspace/scratch/321656ef29d0/audit-old/cubic-critical-probe/sparse-mask-complete-linear-candidate.md

* 24,399 bytes; 415 lines.
* SHA256 c0c92c0829107ddb63a0286655fa87b69c43e6b38443c988cf0b2d6b325b75c8.
* Git blob bb32084aaed4aa54667e9d8ac4a6cd91e2c8c7fa.

All 415 lines were read. SM1–31 were recalculated, including the prescribed
outer-volume/mesh order, every normalization factor, the random
submatrix inverse and the nonlinear corollary's quantifiers.
The core calculations in §§1–4 below were written independently before
receiving the frozen target. They were then compared against the whole
target. Their P1–P12 are this review's equation labels, not additional
author claims.

| Author formulas | Independently checked content below |
| --- | --- |
| SM1–10 | Exact source, mask probability, normalization, and the continuous Hilbert space |
| SM11–13 | §1, P1–P2: all-submatrix finite energy, exact score gap and fixed-mesh outer limit |
| SM14–23 | §2, P3–P8: conditional random quadrature, uniform mean, small diagonal, original-plane square sum and weighted residual limit |
| SM24–26 | §3, P9–P12: score normalization, density and completion of the square after identifying the optimum |
| SM27 | §4: joint weak convergence in the same actual-law sequence, without an undeclared \(L^2\) coupling |
| SM28–31 | §§4–5: exact annealed gain over every mask-dependent linear coefficient choice, with the WN conditional signal retained |

The proof does not need a numerical experiment. Its key matrix identity
and independent-mask variance are exact finite calculations, while the
remaining passages follow from uniform bounds and ordered limits.
This review does not purport to certify every historical source in the
repository.

## Source versions directly read

* [sparse-plane-linear-observation.md](https://github.com/TheorySwampland/ising-model/blob/4ed9ab75e9af1c18a3b1684746be01d52e81bcf6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sparse-plane-linear-observation.md):
  full SL1–SL25. Published Git blob
  7fc53abfeee95250f5fd8c4670724ccffe7121cc; SHA256
  5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19.
* [linear-plane-projection.md](https://github.com/TheorySwampland/ising-model/blob/4ed9ab75e9af1c18a3b1684746be01d52e81bcf6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/linear-plane-projection.md):
  LP10 finite-energy proof reread; the two-point premises and
  normalization reread. Published Git blob
  30228b0357c27b2d89bfae101f172be9f104b99b; SHA256
  c75fb71f4946c257384f6c3c776b93c54cacfc96fe99f94472f9b983a989af40.
* weak-noise-cubic-certificate.md, own unit's adopted local version:
  WN1–WN24 read in full, Git blob
  4779a0518310cbf068a56e9203aa40bf1f074f86; SHA256
  bf6801ab259fd8540b5ee59e518261a0481eee1d8bdfe64bcd5bc8b0fe8caf20.
  Its diff from the author's intended WN source candidate, SHA256
  c8f0c249df8ff46adfd0b1757b4a302f3a485ca2e731d28ebbab47f5a7b45e3e,
  changes only the introductory status paragraph, with all mathematics
  unchanged.

## 1. Fixed masks and finite energy

At fixed real mesh \(a>0\), the set of potentially revealed plane sites
is finite because \(\rho\) has compact support. Put
\[
 \pi_{a,z}=1-e^{-\alpha c^2a^{2-p}\rho(az)},\qquad
 B_z\sim\operatorname{Bernoulli}(\pi_{a,z}),
 \quad 1<p<2,\quad\alpha>0\text{ fixed}.
\]
Masks are independent of one another and of all spins.
The target is \(X_a=ca^{3-p/2}\sum_xf(ax)\sigma_x\), with the author's
fixed compact smooth bulk source separated from the plane. Both (P)
and the locally uniform Riesz (R) use exactly the same positive
normalization \(c\), and every mesh limit follows that stated sequence.

For every finite coefficient vector on the plane, condition outside
its even checkerboard support. The unconditioned sites are mutually
nonadjacent. Their conditional fields have absolute value at most
\(6\beta_c\), and their spins are conditionally independent. Therefore
\[
 \operatorname{Var}\Big(\sum_zq_z\sigma_z\Big)
 \ge \operatorname{sech}^2(6\beta_c)\sum_{z\ {\rm even}}q_z^2.
\]
The analogous odd bound, added to this one, gives
\[
 G_B\ge\eta I,\qquad
 \eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0
 \tag{P1}
\]
for every principal submatrix, every finite outer free box, every mask,
and every number or sign of coefficients. This is the covariance
matrix of the unconditioned zero-field spin law restricted to the
observed sites. It is not the covariance after conditioning on observed
spin values.

For \(F_z=E[X_a\sigma_z]\), the conditional-on-mask optimal linear
predictor is \(L_B=F_B^\top G_B^{-1}\sigma_B\), with energy
\(q_B=F_B^\top G_B^{-1}F_B\). Empty-mask expressions are zero.
For any deterministic test coefficients \(u\), define
\[
 r_B=F_B-G_Bu_B,\qquad
 s_B(u)=2F_B^\top u_B-u_B^\top G_Bu_B.
\]
Completion of the square, with no sign condition on \(u\), gives
\[
 q_B-s_B(u)
 =r_B^\top G_B^{-1}r_B
 =E[|L_B-u_B^\top\sigma_B|^2\mid B]
 \le\eta^{-1}\|r_B\|_{\ell^2(B)}^2.
 \tag{P2}
\]
This identity controls the entire mask-adaptive optimum.

At fixed \(a\), there are finitely many possible masks. Local free
outer-volume convergence gives each finite \(F_B,G_B\) limit. P1 makes
matrix inverses continuous throughout this passage. Thus all quantities
in P2 pass through the outer-volume limit before varying \(a\).
No infinite-plane inverse or graph-core argument is needed at this
stage, because the possible reveal support is fixed and finite at each
\(a\).

## 2. The scaled residual and its conditional random sum

Use a fixed real smooth compact plane test \(g\), and set
\[
 u_z=\frac{a^{p/2}}c g(az),\qquad
 v_a(z)=ca^{-p/2}F_z.
\]
The separated bulk source and (P)+(R) imply
\[
 v_a(z)\longrightarrow v(az)
 \quad\text{uniformly on the observation support}.
 \tag{P3}
\]
Here \(v(x)=\int f(t,y)(t^2+|x-y|^2)^{-p/2}\,dt\,dy\).
Indeed \(v_a(z)=c^2a^{3-p}\sum_x f(ax)G(x-(0,z))\);
the fixed normal separation removes every singular displacement from
this compact Riemann sum.
For \(z\) with \(B_z=1\), \(G(z,z)=1\) gives the exact residual
\[
 r_z=\frac{a^{p/2}}c
 \left(v_a(z)-g(az)-\sum_{y\ne z}B_yG(z-y)g(ay)\right).
 \tag{P4}
\]
Conditional on \(B_z=1\), all other mask variables retain their original
independent Bernoulli laws.

Let \(m_a(z)\) be the mean of the off-diagonal sum in P4. Its conditional
variance is
\[
 V_a(z)=
 \sum_{y\ne z}\pi_{a,y}(1-\pi_{a,y})G(z-y)^2g(ay)^2
 \le C_{\alpha,g,\rho}a^{2-p}\sum_{y\ne z}G(z-y)^2
 \le C_{\alpha,g,\rho}a^{2-p}.
 \tag{P5}
\]
The last sum is uniformly finite on the two-dimensional plane because
\(2p>2\). This uses the square of the covariance, not the nonsummable
covariance itself.

For the mean, the exact reveal probability obeys
\[
 \pi_{a,y}=\alpha c^2a^{2-p}\rho(ay)
       +O_{\alpha,\rho}(a^{4-2p}\rho(ay)^2).
\]
The error, after summing \(G|g|\) on a fixed scaled compact set, is
\(O(a^{2-p})\), since that sum is \(O(a^{p-2})\). In the leading sum
use the scaled kernel \(c^2a^{-p}G(z-y)\).
Its small-distance contribution is bounded uniformly by
\(C(\varepsilon+a)^{2-p}\). At distances at least \(\varepsilon\),
(R) and uniform Riemann sums give the Riesz integral. Consequently
\[
 m_a(z)\longrightarrow
 \alpha(C_\rho g)(az)
 \quad\text{uniformly for }az\in\operatorname{supp}\rho,
 \tag{P6}
\]
where
\[
 (C_\rho g)(x)=\int|x-y|^{-p}\rho(y)g(y)\,dy.
\]
The omitted self term is \(O(a^{2-p})\). The small-distance bound uses
\(p<2\); the random variance bound P5 uses \(p>1\). Neither requires
an assumption on the law of a scaling-limit spin field.

Average P4 over the complete mask:
\[
 E_B\|r_B\|^2=
 \frac{a^p}{c^2}\sum_z\pi_{a,z}
 \left[(v_a(z)-g(az)-m_a(z))^2+V_a(z)\right].
 \tag{P7}
\]
The variance contribution tends to zero by P5, because the prefactor
sum is bounded. Since
\(a^p\pi_{a,z}/c^2=\alpha a^2\rho(az)+O(a^{4-p})\),
P3, P6 and Riemann sums prove the exact limit
\[
 E_B\|r_B\|^2\longrightarrow
 \alpha\|v-(I+\alpha C_\rho)g\|_H^2,\qquad
 H=L^2(\rho(z)\,dz).
 \tag{P8}
\]
The accumulated error \(O(a^{4-p})\) per point contributes only
\(O(a^{2-p})\), since there are \(O(a^{-2})\) possible sites.

## 3. Limiting score and the dense smooth core

The exact finite score average is
\[
 E_Bs_B(u)=
 2\sum_z\pi_zF_zu_z-\sum_z\pi_zu_z^2
 -\sum_{z\ne y}\pi_z\pi_yG(z-y)u_zu_y.
\]
P3, P6 and the same diagonal control give its limit
\[
 S_\alpha(g)=
 2\alpha\langle v,g\rangle_H
 -\alpha\langle g,(I+\alpha C_\rho)g\rangle_H.
 \tag{P9}
\]
The normalization agrees with \(u_B^\top\sigma_B=\alpha Z_a(g)\),
not \(Z_a(g)\) without the factor \(\alpha\).

\(C_\rho\) is bounded, self-adjoint and positive on \(H\). Boundedness
is Schur's test with \(p<2\), and positivity is that of the Riesz
covariance. Smooth compact real tests are dense in \(H\).
Thus
\[
 g_\alpha=(I+\alpha C_\rho)^{-1}v\in H,\qquad
 \sup_{g\in C_c^\infty} S_\alpha(g)
 =Q_\alpha
 =\alpha\langle v,(I+\alpha C_\rho)^{-1}v\rangle_H.
 \tag{P10}
\]
There is no need to evaluate the possibly only \(H\)-defined
\(g_\alpha\) at lattice points. Choose fixed smooth \(g_j\to g_\alpha\)
in \(H\), after which boundedness of \(I+\alpha C_\rho\) yields
\[
 \|v-(I+\alpha C_\rho)g_j\|_H\to0,\qquad
 S_\alpha(g_j)\to Q_\alpha.
\]
For each fixed \(g_j\), P2, P8 and P9 imply
\[
 S_\alpha(g_j)\le
 \liminf_a E_Bq_B\le\limsup_a E_Bq_B
 \le S_\alpha(g_j)
 +\eta^{-1}\alpha\|v-(I+\alpha C_\rho)g_j\|_H^2.
 \tag{P11}
\]
Now \(j\to\infty\) proves convergence of the complete
mask-adaptive linear energy to \(Q_\alpha\). The correct order is
outer volume, mesh, then smooth approximation. It does not interchange
a supremum over all mesh-dependent predictors with a weak field limit.

P2 also directly proves the stronger approximation
\[
 \lim_{j\to\infty}\limsup_{a\to0}
 E|L_B-\alpha Z_a(g_j)|^2=0.
 \tag{P12}
\]
The expectation in each term is on that mesh's own original spin/mask
space. It does not compare random variables from different Gibbs
spaces by an undeclared \(L^2\) coupling.

## 4. Same-law consequence and its limit of scope

For any fixed actual joint spin/trace limit, SL14 gives the joint
record limit for each fixed smooth \(g_j\).
The limit of \(\alpha Z_a(g_j)\) is
\(\alpha Z_\alpha(g_j)\). The covariance
\(C_\rho+\alpha^{-1}I\) is bounded on \(H\), so the latter converges
in the limit space to
\(\ell_\alpha=\alpha Z_\alpha(g_\alpha)\).
P12 and the converging-together argument consequently add \(L_B\)
to that same joint weak limit, without selecting a new spin law.

If the WN mixed fourth amplitude \(A\) is positive, its three-test
polynomial has a limiting score strictly above \(Q_\alpha\) for
sufficiently small fixed \(\alpha\). P11 then makes this a strict
asymptotic gain over the complete microscopic mask-adaptive linear
class. The exact posterior score identity turns it into a lower bound
for \(E|M_B-L_B|^2\), without convergence of \(M_B\) or its energy.

The reverse inference from a positive complete microscopic nonlinear
residual to non-Gaussianity is not justified: the full microscopic
posterior can retain information invisible to the fixed record
distribution. Nor does this argument prove convergence of posterior
likelihoods, extinction of hidden information, or positivity of the
actual mixed fourth amplitude \(A\). Strength \(\alpha\) is held fixed
until after all mesh limits; no \(\alpha=\alpha(a)\) limit is covered.


## 5. Full audit of the WN consequence, SM28–31

This subsection checks the exact new use of WN rather than treating an
earlier review label as a substitute for its proof. The complete WN text
was read. The accepted main SM theorem itself is only a two-point
theorem and does not depend on WN.

WN uses the same normalized body/plane arrays, source profiles, fixed
strength \(\alpha\), actual limiting law and Gaussian noise as SL.
Its mixed amplitude is
\[
 A=-\kappa_4(X,Y,Y,Y),\qquad Y=\tau(\rho h),\qquad
 n=\int\rho h^2>0.
\]
Its fixed probes \(h_0,h_1,h\) are smooth and independent of both the
mesh and the strength. Only the predictor coefficients depend on the
fixed \(\alpha\) and the selected law.

For orientation, with \(C\) as above and
\(k_\alpha=\alpha(I+\alpha C)^{-1}v\), WN's trial linear coefficients
are \(\widetilde k_\alpha=\alpha v-\alpha^2Cv\). The exact resolvent
remainder is \(\alpha^3(I+\alpha C)^{-1}C^2v\); in the covariance
\(C+\alpha^{-1}I\) this has squared norm
\[
 \epsilon_\alpha^2
 =\alpha^5\langle C^2v,(I+\alpha C)^{-1}C^2v\rangle_H.
 \tag{P13}
\]
The missing factor \(\alpha\) would change the leading gain; the stated
power five and normalization are correct.

Let the actual-variance noisy cubic be
\(\mathcal C_\alpha=Z_\alpha(h)^3-3(\nu+n/\alpha)Z_\alpha(h)\),
where \(\nu=EY^2\). By decomposing the independent scalar Gaussian
noise into degrees \(3,2,1,0\), its variance is
\[
 S_\alpha
 =6(n/\alpha)^3+18\nu(n/\alpha)^2
  +9(EY^4-\nu^2)(n/\alpha)
  +(EY^6-6\nu EY^4+9\nu^3).
 \tag{P14}
\]
It follows that \(\alpha^3S_\alpha\to6n^3>0\).
The same-law fourth-cumulant identity gives the signal against the
two-term linear trial,
\[
 \widetilde b_\alpha
 =-A-\alpha\kappa_4(T(h_0),Y,Y,Y)
       +\alpha^2\kappa_4(T(h_1),Y,Y,Y)
 =-A+O(\alpha).
 \tag{P15}
\]
Independent Gaussian fourth cumulants vanish, so no large noise
covariance remains in P15. The covariance subtraction uses the actual
noisy variance. No orthogonality of the cubic to the entire linear
record space is assumed.

For \(\lambda_\alpha=\widetilde b_\alpha/S_\alpha\), elementary
completion of the score gives
\[
 \mathcal J_\alpha(P_\alpha)-Q_\alpha
 =\widetilde b_\alpha^2/S_\alpha-\epsilon_\alpha^2,\qquad
 \alpha^{-3}(\mathcal J_\alpha(P_\alpha)-Q_\alpha)
 \longrightarrow A^2/(6n^3).
 \tag{P16}
\]
These equations are exactly the conditional WN certificate imported by
SM. They leave \(A\) unevaluated.

WN23's uniform-integrability passage is also adequate for the new
application. At each fixed \(\alpha\), centered independent Bernoulli
cumulants for a fixed record statistic have summed \(j\)-th absolute
cumulant at most
\(C_j a^{j\Delta-p}=C_j a^{(j-2)\Delta}\), for every fixed \(j\ge2\);
the first cumulant is zero. Moment-partition formulas bound every
fixed even conditional moment. The deterministic spin-dependent mean
has a fixed smooth plane envelope whose seminorms are bounded, and
the positive Wick envelope bounds all its fixed moments. The same
argument with Hölder controls the body mixed moments. Consequently all
fixed degree-six and mixed degree-four score moments pass to the
already fixed SL record law. This is sufficient for the polynomial
\(P_{a,N,\alpha}\) with its fixed limiting coefficients.

Combining this fixed-polynomial score limit with P11 proves SM28:
\[
 \lim_a\lim_N
 [\mathcal J_{a,N}(P_{a,N,\alpha})-\mathcal Q_{a,N}]
 =\mathcal J_\alpha(P_\alpha)-Q_\alpha.
 \tag{P17}
\]
The left baseline is the supremum over all coefficient choices that
depend on the complete random mask, computed separately for each mask
before averaging. It is not the optimum obtained by inverting an
averaged covariance matrix.

For any record-measurable predictor \(P\), with
\(M=E[X_a\mid B,\sigma_B]\),
\[
 \mathcal J_{a,N}(P)=EM^2-E|M-P|^2.
\]
The linear optimizer has score \(\mathcal Q_{a,N}\) by P2. Thus
\[
 E|M-L|^2-E|M-P|^2
 =\mathcal J_{a,N}(P)-\mathcal Q_{a,N}
 \tag{P18}
\]
is an exact finite identity. It does not require convergence of either
squared error individually in the mesh limit.

P16–P18 prove precisely SM30 in the order
\(N\to\infty\), \(a\to0\) on the selected sequence, and only then
\(\alpha\downarrow0\). The second error in P18 is nonnegative, so
successively taking the corresponding lower limits proves SM31.
No change of the order of a supremum or of a limit is hidden here.

Under WN's additional analytic actual-law setting,
\(A>0\) is equivalent to non-Gaussianity for the fixed positive probes
in question. This is an inherited conditional statement, not a value
of \(A\) supplied by SM. For \(A>0\), P16 is positive at every
sufficiently small fixed strength, and P17–P18 give a strict annealed
gain of the actual three-test cubic over the full microscopic linear
class. The source strength remains fixed during both inner limits.

## 6. Exact scope accepted

The following statements pass:

* Under (P)+(R), \(1<p<2\), the complete mask-adaptive microscopic
  linear energy converges to \(Q_\alpha\) for every fixed \(\alpha>0\).
* Fixed smooth record tests approximate its optimizer in the exact
  second-moment formula SM26. The smooth approximants are chosen
  through the \(H\) norm; the resolvent equivalence class is never
  sampled at individual lattice sites.
* The optimizer joins the same selected body/plane/linear-record
  weak limit. The text asserts the displayed second-moment limits
  and no unproved higher-moment convergence for the adaptive vector.
* With WN's actual-law and positive-amplitude condition, a fixed
  three-test polynomial beats this complete microscopic linear
  baseline in the ordered annealed risk comparison.

The following stronger assertions are deliberately absent and have
not been proved by this review:

* a statement uniform over each individual mask;
* a simultaneous strength/mesh limit or an endpoint result at
  \(p=1\) or \(p=2\);
* convergence of the complete microscopic nonlinear posterior,
  its likelihood, or all its explained variance;
* extinction of hidden nonlinear information on a Gaussian
  body/trace branch;
* a positive lower bound for the actual critical mixed amplitude;
* a non-Gaussian critical limit, unique full power-law field,
  or special conformal covariance.

The distinction between the last two linear/nonlinear prediction
spaces is handled correctly in SM31's following paragraph. A positive
complete microscopic nonlinear residual alone would not give a
non-Gaussian macroscopic field: information invisible to fixed
linear-record tests could still contribute. The proved WN upgrade is
stronger than an unexplained residual because its strict score gain is
realized by fixed macroscopic polynomial statistics on the same law.

**No correction is required.** The author file should remain frozen.
This review approves the bound target hash above and not an
unspecified future edit or a broader source chain.
