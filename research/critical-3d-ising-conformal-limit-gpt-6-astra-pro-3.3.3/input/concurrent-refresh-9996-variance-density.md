# Read-only refresh: native variance density and the regular-annulus route

Written 2026-10-06. This audit belongs only to the independent 3.3.3 unit. The two peer manuscripts below were read in full at commit 9996b6f663059cc14f1e9d1d6adf0dee2839449c. They remained read-only and have equal standing with this unit's manuscripts. The recurrence result is attributed to the 3.3.2 unit; the present file records the proof checks and the consequence for route selection.

## 1. Exact reading scope

Both files are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/:

| File | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| [work/variance-density-envelope.md](https://github.com/TheorySwampland/ising-model/blob/9996b6f663059cc14f1e9d1d6adf0dee2839449c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/variance-density-envelope.md) | 15612 | e4d63ad019252def59647351b0bc8caa105bda5d | 88e2966606bba80dcbcc6ce57a9d3f562bc8d10ce2abacdeb2b1287d1fb09e75 |
| [work/review-variance-density-envelope.md](https://github.com/TheorySwampland/ising-model/blob/9996b6f663059cc14f1e9d1d6adf0dee2839449c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-variance-density-envelope.md) | 16371 | 6b4be6a806115ad2a5baec4053527144ee73ea52 | e34422b6d49b1fb63927f22433711346ecc5d5f480f60e8412413c4507d0498b |

Root read the complete author Sections 1–7 and the complete review Sections 1–9, and independently recalculated the argument below. The reflected investigator also read these two files completely. The peer review is another mathematical manuscript, not an external certificate.

The capacity investigator subsequently read the whole present audit and independently checked VR1–VR19, including the differentiated theta error, shell directions, gamma Jacobian and ultraviolet head, complete excursions, countable summation, and the counting exponent. That check concerned this audit; it did not include a new complete reading of the two peer files. Its primary refresh covered the relevant ADC Fourier and DCP lower-bound displays.

Other paths added by concurrent commits were initially inspected only as metadata. In particular, the peer full-source-gaussian-center.md was not read or adopted in this refresh. The older peer Gaussian-memory manuscripts cited by these two files were not freshly read in full by root during this refresh. Instead, the needed native memory inequality is reconstructed below from already audited actual-model inputs. This distinction prevents a cited reading record from being silently inherited.

The original full target remains [input/problem.md](problem.md). No original obligation O1–O5 is discharged by the present audit.

## 2. Adopted native statement and its quantifiers

Throughout, \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f}\) is the prescribed zero-field, nearest-neighbor critical free covariance on \(\mathbb Z^3\). For every positive real width \(N\), define

\[
H_N=\sum_xG(x)e^{-|x|_2^2/(4N^2)},\qquad
V_N=\mathbb E\left(\sum_xe^{-|x|_2^2/(2N^2)}\sigma_x\right)^2.
\tag{VR1}
\]

The adopted peer conclusion is

\[
\boxed{
\text{for every fixed }0<\rho<\frac23,\ \text{there is }a_\rho>0
\text{ such that }
\liminf_{T\to\infty}\frac1T
\int_1^{e^T}\mathbf1_{\{V_N\ge a_\rho N^{9/2}\}}\frac{dN}{N}
\ge\rho.}
\tag{VR2}
\]

The threshold is chosen after \(\rho\) and before the density limit. This gives no common positive threshold at the endpoint \(2/3\), no eventual lower bound on every width, and no convergence of a normalized amplitude. Every width in (VR2) is real.

## 3. Reconstruction of the actual covariance inputs

Completing the square in the two Gaussian source weights gives

\[
\sum_y e^{-(|y|_2^2+|y+z|_2^2)/(2N^2)}
=e^{-|z|_2^2/(4N^2)}
\sum_y e^{-|y+z/2|_2^2/N^2}.
\]

Poisson summation of the last translated lattice Gaussian retains the phase
\((-1)^{m\cdot z}\). Hence

\[
V_N=\pi^{3/2}N^3H_N(1+e_N),\qquad
|e_N|+|\partial_{\log N}e_N|\le Ce^{-cN^2}\quad(N\ge1).
\tag{VR3}
\]

To check the differentiated error, the sum of the absolute nonzero theta terms and its logarithmic derivative are \(Ce^{-cN^2}\). The derivative of a weighted average of their phases costs at most twice \(\partial_{\log N}\log H_N\). This derivative is bounded by three as follows.

The positive covariance measure \(\rho_G\) on the torus gives the exact formula

\[
\frac{H_{\sqrt s}}{(4\pi)^{3/2}s^{3/2}}
=\int_{\mathbb T^3}\sum_{m\in\mathbb Z^3}
e^{-s|p+2\pi m|_2^2}\,\rho_G(dp).
\tag{VR4}
\]

The right side is a positive decreasing Laplace transform of \(s>0\); a smaller positive exponential parameter dominates its derivative. The real-space derivative of \(H_N\) is nonnegative. Thus

\[
0\le\partial_{\log N}\log H_N\le3.
\tag{VR5}
\]

No Fourier density at criticality, unit mass for an off-axis transfer entry, or deletion of nonzero Poisson terms is needed.

The all-ratio sliding infrared input is

\[
\frac{\chi_L}{L^2}\le C_{\rm IR}\frac{\chi_K}{K^2},
\qquad \chi_R=\sum_{\|x\|_\infty\le R}G(x),\quad L\ge K\ge1.
\tag{VR6}
\]

This is [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6, (5.24)](https://arxiv.org/html/1912.07973v4), applied at the fixed positive \(\beta_c\). It is already an audited input of [susceptibility-tangent-budget.md](../work/susceptibility-tangent-budget.md) and its [review](../work/review-susceptibility-tangent-budget.md). A single constant controls every ratio; it is not a repeated fixed-ratio estimate.

The printed intermediate Fourier calculation (5.35) loses a volume factor. The complete peer review supplies a valid repair: restrict the large-width integral to
\([ -rK/L,rK/L]^3\), with \(r=\pi/12\), using positivity and coordinatewise Fourier decrease. Put \(q=(L/K)p\). On this fixed small Fourier domain, axial spectral monotonicity and the diagonal comparison imply

\[
F_\beta(p)\le C(L/K)^2[F_\beta(q)+C/\beta].
\]

The restricted integral is at least a fixed fraction of the full one. Indeed, for the product truncated Gaussian with width parameter \(L\), conditioning any coordinate to this central interval increases the conditional average of the even, decreasing function \(F_\beta\). Its interval has scaled halfwidth \(rK\ge r\), hence probability bounded below independently of \(L/K\) and \(K\). Apply this in each coordinate. Positivity alone would not justify this reverse comparison. The axial spectral parameter after the substitution is at most \(\|q\|_1\le3r=\pi/4\), so every diagonal and axial step stays in its stated Fourier domain.

The Jacobian is \((K/L)^3\). If
\(I_L=\int e^{-L^2|p|_2^2/4}F_\beta(p)\,dp\), the valid calculation is

\[
I_L\le C(L/K)^{-1}[I_K+\beta^{-1}K^{-3}],
\qquad
\widetilde\chi_L\le C(L/K)^2[\widetilde\chi_K+C/\beta].
\tag{VR7}
\]

All theta terms are kept in the comparison
\(\widetilde\chi_L\asymp L^3I_L\). The onsite Ising covariance absorbs the additive term for \(\beta\) in a fixed interval below \(\beta_c\). MMS compares smoothed and box sums; the retained critical-continuity input passes each fixed finite box sum to the free critical state. This audit does not reconstruct that primary critical-continuity theorem.

That smoothed/box comparison need not assume (VR6): MMS alone gives the crude volume bound \(\chi_L\le C(L/K)^3\chi_K\) by bounding correlations outside \(K\) by \(q(K)\) and using \(\chi_K\ge cK^3q(K)\). Summing the Gaussian shells with this cubic cost already converges. Thus the verification of (VR6) above does not use its own conclusion in this comparison.

For clarity, the native radius-memory inequality can also be checked without importing a new stochastic model. Set

\[
K_N=\sum_x\frac{G(x)e^{-|x|_2^2/(4N^2)}}{\sqrt{1+|x|_2^2}},
\qquad q(j)=G(je_1).
\]

At \(n=\lfloor N\rfloor\), the critical specialization of
[Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3, (1.13)](https://arxiv.org/html/2404.05700v2)
is

\[
q(n)\left[\chi_{4n}
+n\sum_{j=0}^{4n}(j+2)q(j)\right]\ge c.
\tag{VR8}
\]

MMS on an inner \(\ell^1\) cube gives \(q(n)\le CH_N/N^3\). Keeping the cube of radius \(4n\) in the positive Gaussian sum gives \(\chi_{4n}\le CH_N\). An \(\ell^1\) shell of radius \(j\) has order \((j+1)^2\) sites, \(G(x)\ge q(j)\) there, and its extra radial weight is comparable to \((j+1)^{-1}\); its Gaussian factor is bounded below for \(j\le4n\). The shell \(j=0\) is kept separately. Therefore

\[
\sum_{j=0}^{4n}(j+2)q(j)\le CK_N,\qquad
\boxed{H_N^2+NH_NK_N\ge cN^3.}
\tag{VR9}
\]

The inequality direction is essential: upper bounds on both factors on the left of (VR8) produce the lower constraint (VR9). The actual critical Ising proof of the DCP input, including its reflected switching and legitimate quadratic transverse spectral repair, was previously audited in this unit. Theorem 1.3 and its displayed derivation (1.14)–(1.19) were reopened in this refresh; the off-axis positive-measure shorthand in its footnote is not adopted.

The positive gamma integral for \((1+|x|_2^2)^{-1/2}\), with
\(s=(u^{-2}-1)/(4N^2)\), yields exactly

\[
\frac{NK_N}{H_N}
=\frac1{\sqrt\pi}\int_0^1\frac{H_{uN}}{H_N}
\frac{e^{-(u^{-2}-1)/(4N^2)}}{u^2\sqrt{1-u^2}}\,du.
\tag{VR10}
\]

The Jacobian is \(ds=-du/(2N^2u^3)\). For \(uN<1\), substituting \(v=uN\) bounds that part of \(K_N\) by a constant, using
\(\int_0^1v^{-2}e^{-1/(4v^2)}\,dv<\infty\). For \(uN\ge1\), let \(u=e^{-s}\), \(N=e^t\), and put

\[
y(t)=e^{-3t/2}H_{e^t},\qquad
Z(t)=z_0e^{-t/2}+\int_0^t e^{-(t-r)/2}y(r)\,dr.
\tag{VR11}
\]

The logarithmic slope of \(y\) lies in \([-3/2,3/2]\). This controls the integrable \(s^{-1/2}\) singularity for \(0<s<1\); for \(s\ge1\), the kernel is bounded by a constant times \(e^{-s/2}\). Choose \(z_0\) once to keep the bounded ultraviolet head. Then

\[
K_{e^t}e^{-t/2}\le C[y(t)+Z(t)],
\qquad
\boxed{y(t)[y(t)+Z(t)]\ge c_0}
\tag{VR12}
\]

for all sufficiently large \(t\). These are quantities of the same covariance in (VR1).

## 4. Independent check of the new envelope and occupation argument

Positive Gaussian shells and (VR6) give
\(H_N\asymp\chi_{\lfloor N\rfloor}\) uniformly for real \(N\ge1\), since
\(\sum_{j\ge0}4^je^{-c4^j}<\infty\). Thus
\(H_M/M^2\le C_AH_N/N^2\) for every real \(M\ge N\ge1\).

Define

\[
a(t)=e^{-2t}H_{e^t},\qquad
A(t)=\sup_{u\ge t}a(u),\qquad Y(t)=e^{t/2}A(t).
\tag{VR13}
\]

The all-ratio inequality gives \(a\le A\le C_Aa\). The supremum is finite and need not be attained. Since \((\log a)'\ge-2\), divide the points \(u\ge t\) into \(u\ge t+s\) and \(t\le u<t+s\) to obtain

\[
e^{-2s}A(t)\le A(t+s)\le A(t),\qquad
y\le Y\le C_Ay,\qquad
-3/2\le(\log Y)'\le1/2\quad\text{a.e.}
\tag{VR14}
\]

In particular \(\log A\) is Lipschitz. Choose
\(w_0\ge\max(z_0,Y(0),1)\) and let

\[
W(t)=w_0e^{-t/2}+\int_0^t e^{-(t-r)/2}Y(r)\,dr.
\]

It satisfies \(W'=Y-W/2\), \(W\ge Z\). Writing \(Q=W-Y\) gives
\(Q'\ge-Q/2\) a.e. and \(Q(0)\ge0\), so \(W\ge Y\). By (VR12),

\[
YW\ge c_*:=c_0/2,\qquad W\ge\sqrt{c_*},\qquad
-1/2<(\log W)'\le1/2.
\tag{VR15}
\]

On \(Y\le\eta\), with \(\epsilon_\eta=\eta^2/c_*<1/2\), the derivative is at most
\(-b_\eta=-(1/2-\epsilon_\eta)\).

For a complete open component \((a,b)\) of \(Y>\eta\) in this tail, let \(D=b-a\). Both endpoint values are \(\eta\). The two slope bounds give

\[
Y(a+r)\le\eta\min(e^{r/2},e^{3(D-r)/2})\quad(0\le r\le D).
\]

The exponents meet at \(3D/4\); solving the memory equation and integrating gives

\[
I(D)=2e^{D/4}-1-e^{-D/2},\qquad
\frac{W(b)}{W(a)}
\le e^{-D/2}+\epsilon_\eta I(D)
\le(1-2\epsilon_\eta)e^{-D/2}+2\epsilon_\eta e^{D/4}
\le e^{D/4}.
\tag{VR16}
\]

This is a total gain estimate over a complete excursion. It makes no pointwise claim that \((\log W)'\le1/4\). It also has no additive constant per excursion.

Start at any fixed low time \(S\) after the barrier. At a later low time \(T\), let \(m\) be the high-set measure in \([S,T]\). Absolute continuity and \(|(\log W)'|\le1/2\) justify summing (VR16) over countably many open components. The low set, including any level set of positive measure, contributes at most \(-b_\eta(T-S-m)\). Hence

\[
\log W(T)-\log W(S)\le \frac m4-b_\eta(T-S-m).
\]

The lower barrier in (VR15) proves

\[
m\ge
\frac{1/2-\epsilon_\eta}{3/4-\epsilon_\eta}(T-S)-C_S.
\tag{VR17}
\]

For a high terminal time, use (VR17) at the left endpoint of its current high component and add the full length of the remaining high interval. This also handles a final unbounded component. If the whole eventual tail is high, its density is one. Thus the bound is valid at every terminal time.

As \(\eta\downarrow0\), the density in (VR17) approaches \(2/3\). Finally \(Y>\eta\) implies \(y>\eta/C_A\); (VR3) turns this into
\(V_N\ge\pi^{3/2}\eta N^{9/2}/(2C_A)\) outside one fixed initial interval. This proves exactly (VR2).

## 5. Consequence for this unit's direction

The density conclusion is a useful native restriction on low-variance widths. It does not supply an estimate of the signed special-conformal response, a rate for the exterior current-root mixing modulus, or a bound on the remaining odd-source annular deficit.

There is a stronger already available input for the specific regular-scale counting step of this unit: the original unit proved

\[
\chi_R/R^{4/3}\longrightarrow\infty
\quad\text{along every integer critical radius}.
\tag{VR18}
\]

Its immutable source is commit 21bffd256553e5c1d07b0ba5a71c80418b238a84, original-unit
[susceptibility-bound.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md)
(blob 4e52753101323f8d104c95965d2e9829aebdff97) and
[susceptibility-growth-refinement.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)
(blob 291f4e8547cb2201c2b0be9a8de993ea032d4d8b).
The complete own-unit reconstruction and independent review were freshly reread in preparing the present continuation. The own reconstruction has SHA256 f402206c5d69162d104eb40242e3f39ac7826f40f72243b542ed34699ea21858.

Already \(\chi_R\ge cR^{4/3}\), without using the strict divergence, permits the abundance proof to use every fixed \(\gamma>3/2\). Indeed, \(M\ge r^\gamma\) implies

\[
\log\frac{\chi_M}{\chi_r}
\ge\frac{(4/3)\gamma-2}{\gamma-1}\log(M/r)-C.
\tag{VR19}
\]

This positive fraction of total logarithmic growth can be counted with fixed dyadic blocks and converted into complete regular annuli. The separate author manuscript and root review of that reconstruction keep all P1–P4 checks and its pair-current consequence. The variance-density result (VR2) is not needed for that upgrade and is not credited with it.

Original scale/amplitude uniqueness and the non-Gaussian conformal field remain unresolved. The adopted peer result and the original all-scale susceptibility result retain their separate statements, provenance, and uses.
