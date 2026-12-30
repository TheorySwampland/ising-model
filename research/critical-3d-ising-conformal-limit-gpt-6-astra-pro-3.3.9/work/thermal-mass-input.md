# Thermal mass from the critical susceptibility window

Date: 2026-10-11 UTC. Ising 3.3.9, batch 13. The repository guide and this unit's entry and complete problem were read. The original critical free nearest-neighbor Ising state is retained throughout.

The main result is an unconditional comparison between a **critical, truncated** susceptibility and the exponential mass of the **actual homogeneous subcritical** model. It is a deduction from the classical positive-transfer, MMS, Fourier-axis, GKS, and Lebowitz inequalities. It does not use a critical Gaussian limit, a critical spectral residue, a non-Gaussian hypothesis, or differentiability of a moving pole.

This investigation was prompted by the new peer unit's [native spectral scaling](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/native-spectral-scaling.md) and [homogeneous thermal window](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/homogeneous-thermal-window.md). Their longer two-branch argument is not a premise below. The exact reading and adoption boundary is in the [handoff](../msg/thermal-mass-input.md).

## 1. Original model and statement

For \(\beta\le\beta_c\), let \(G_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta^{\mathrm f}\), with Hamiltonian exponent
\[
\beta\sum_{\{u,v\}:\,|u-v|_1=1}\sigma_u\sigma_v.
\]
Each undirected bond occurs once, its coupling is one, and the magnetic field is zero. Write \(G_c=G_{\beta_c}\). For every **real** \(N\ge1\), put
\[
\chi_N^c=\sum_{|x|_\infty\le N}G_c(x),\qquad
\lambda_N=2(1-\cos(1/N)).
\tag{TMI1}
\]
Thus the cutoff in \(\chi_N^c\) automatically takes its integer part, while \(\lambda_N\) uses the stated real \(N\).

For \(0<\beta<\beta_c\), put
\[
\chi_\beta=\sum_xG_\beta(x),\quad
m_\beta=-\lim_{n\to\infty}\frac1n\log G_\beta(ne_1),\quad
\tau_\beta=2(\cosh m_\beta-1),\quad
\varepsilon=\beta_c-\beta.
\tag{TMI2}
\]
The axial exponential correlation length is \(\xi_{\exp}(\beta)=m_\beta^{-1}\). In particular \(m_\beta^2\le\tau_\beta\). The definition agrees with [ADC, equation (1.19)](https://arxiv.org/html/1912.07973v4).

**Theorem.** There is \(C_*<\infty\), depending only on the fixed model, such that for every \(\beta\in[\beta_c/2,\beta_c)\) and every real \(N\ge1\),
\[
\boxed{\quad
\frac{\tau_\beta}{\lambda_N+\tau_\beta}
\le 6C_*\,\varepsilon\chi_N^c.
\quad}
\tag{TMI3}
\]
Consequently, whenever \(a_{\beta,N}:=6C_*\varepsilon\chi_N^c<1\),
\[
m_\beta^2\le\tau_\beta
\le \frac{a_{\beta,N}}{1-a_{\beta,N}}\lambda_N
\le\frac{a_{\beta,N}}{1-a_{\beta,N}}\,N^{-2}.
\tag{TMI4}
\]
For \(a_{\beta,N}\le1/2\), this gives
\[
\boxed{\quad
m_\beta^2\le12C_*\,\frac{\varepsilon\chi_N^c}{N^2},
\qquad
\frac{\xi_{\exp}(\beta)}N
\ge \sqrt{\frac{1-a_{\beta,N}}{a_{\beta,N}}}.
\quad}
\tag{TMI5}
\]
Thus \(\varepsilon_N\chi_N^c\to0\) implies \(N m_{\beta_N}\to0\). This is a mass statement; it does not identify all observables of the two spin laws.

Two useful consequences have **additional, explicit critical premises**:

1. If \(\chi_N^c=o(N^2)\), then \(m_\beta^2=o(\beta_c-\beta)\).
2. If \(\chi_N^c\le B N^p\) for all sufficiently large real \(N\), with \(p>0\), then
   \[
   \xi_{\exp}(\beta)\ge c_{B,p}(\beta_c-\beta)^{-1/p}
   \tag{TMI6}
   \]
   for \(\beta\) sufficiently close to \(\beta_c\).

Neither premise is inferred from the peer unit's status summary. The theorem itself needs neither premise.

## 2. Positive transfer with the correct total mass

Use the Fourier convention
\[
g_\beta(k)=\sum_{x\in\mathbb Z^3}e^{ik\cdot x}G_\beta(x),\qquad
G_\beta(x)=(2\pi)^{-3}\int_{[-\pi,\pi]^3}e^{-ik\cdot x}g_\beta(k)\,dk .
\tag{TMI7}
\]
Below criticality these series are absolutely convergent, \(g_\beta\) is continuous and nonnegative, and \(g_\beta(0)=\chi_\beta\). Only subcritical Fourier values are used. No representative of a nonsummable critical Fourier series is selected.

Here is the needed positive-transfer statement with its normalization reconstructed. Fix a finitely supported real transverse vector \(v\) on \(\mathbb Z^2\), and define
\[
c_v(n)=\sum_{y,z\in\mathbb Z^2}v_yv_zG_\beta(n,y-z).
\]
There is a finite positive measure \(\mu_v\) on \([0,1]\) such that
\[
c_v(n)=\int r^{|n|}\mu_v(dr),\qquad
\mu_v([0,1])=c_v(0),\qquad
c_v(0)\le\|v\|_1^2.
\tag{TMI8}
\]
At \(n=0\), \(r^0=1\), including \(r=0\).

For completeness, take a finite tangential torus and an infinite normal cylinder. Its transfer matrix is \(T=DBD\), where \(D\) is the positive diagonal matrix of half-layer interaction weights and
\[
B(\sigma,\sigma')=\prod_z e^{\beta\sigma_z\sigma'_z}.
\]
Every one-site factor has eigenvalues \(2\cosh\beta\) and \(2\sinh\beta\), both positive for \(\beta>0\). Hence \(T\) is positive definite. Its entries are strictly positive, so its top eigenvalue \(\Lambda_0\) is simple with positive eigenvector. Normal-cylinder correlations of the multiplication observable \(\sum v_z\sigma_z\) are therefore positive sums of \((\Lambda_j/\Lambda_0)^{|n|}\), with total weight its actual equal-layer second moment. Exhaust the tangential tori at this fixed subcritical \(\beta\). Uniqueness of the subcritical Gibbs state identifies their local spin limit; the bound \(\|v\|_1^2\) gives weak compactness on \([0,1]\). The finite moments, including order zero, identify the resulting measure. This proves (TMI8).

The argument is the Ising specialization of [ADC, Proposition 5.3 and Appendix A.3](https://arxiv.org/html/1912.07973v4). It does **not** use the bound printed as their (A.21). As printed, that bound would give \(c_v(0)\le\|v\|_2^2\) for Ising spins; taking \(v=(\delta_0+\delta_{e_2})/\sqrt2\) gives \(c_v(0)=1+G_\beta(e_2)>1=\|v\|_2^2\). The exact quadratic-form normalization in their (5.16), and the \(\ell^1\) bound in (TMI8), suffice here. This identifies the unused faulty bound, not a failure of the positive spectral representation.

There is also a direct proof of the needed support cutoff. If \(v\) has finite support, then, for \(n\) larger than its transverse diameter, MMS gives
\[
0\le c_v(n)\le\|v\|_1^2G_\beta(ne_1).
\]
If \(\mu_v\) charged \(r>e^{-m_\beta}\), positivity of its moments would contradict the defining exponential rate of \(G_\beta(ne_1)\). Therefore
\[
\operatorname{supp}\mu_v\subset[0,e^{-m_\beta}].
\tag{TMI9}
\]
This proof uses only the axial rate and MMS, and does not assume an Ornstein-Zernike prefactor or a pole atom.

Now take \(v_L=|\Lambda_L^{(2)}|^{-1/2}\mathbf1_{\Lambda_L^{(2)}}\). Writing the normalized overlap of the transverse box with its translate as \(h_L(z)\), one has
\[
c_{v_L}(n)=\sum_z h_L(z)G_\beta(n,z)
\longrightarrow c_\beta(n):=\sum_zG_\beta(n,z).
\]
Here \(0\le h_L\le1\), \(h_L(z)\to1\), and subcritical summability pays the limit. Moreover
\[
\mu_{v_L}([0,1])=c_{v_L}(0)\le
P_\beta:=\sum_zG_\beta(0,z)\le\chi_\beta<\infty.
\]
Thus a positive finite measure \(\mu_\beta\), supported in \([0,e^{-m_\beta}]\), has moments \(c_\beta(n)\). This transverse-plane passage is taken at fixed \(\beta<\beta_c\); no bound on \(P_\beta\) uniform at criticality is asserted.

## 3. The spectral susceptibility comparison

Summing the normal Fourier series in the preceding representation gives
\[
g_\beta(k,0,0)
=\mu_\beta\{0\}
+\int_{(0,e^{-m_\beta}]}
\frac{1-r^2}{(1-r)^2+r\lambda}\,\mu_\beta(dr),
\quad \lambda=2(1-\cos k).
\tag{TMI10}
\]
Absolute summability of \(c_\beta(n)\) justifies the exchange even at \(k=0\).

Write \(S_\beta(\lambda)=g_\beta(k,0,0)\) for \(0\le\lambda\le4\). The map \(t=(1-r)^2/r\) and the positive weight \((1-r^2)/r\) give
\[
S_\beta(\lambda)=b_\beta+
\int_{[\tau_\beta,\infty)}\frac{\nu_\beta(dt)}{\lambda+t},
\quad b_\beta\ge0,\qquad
\tau_\beta=\frac{(1-e^{-m_\beta})^2}{e^{-m_\beta}}
=2(\cosh m_\beta-1).
\tag{TMI11}
\]
The possible \(r=0\) mass is the constant \(b_\beta\). No finite total mass of the unweighted \(\nu_\beta\) is required; its reference-weighted mass is finite. In particular, \(S_\beta\) is decreasing in \(\lambda\).

For \(t\ge\tau_\beta>0\) and \(\lambda\ge0\),
\[
\frac1t\le\left(1+\frac{\lambda}{\tau_\beta}\right)\frac1{t+\lambda}.
\]
The same multiplicative constant also dominates \(b_\beta\). Hence
\[
\boxed{\quad
\chi_\beta=S_\beta(0)
\le\left(1+\frac{\lambda}{\tau_\beta}\right)S_\beta(\lambda).
\quad}
\tag{TMI12}
\]
The bottom of the spectrum need not be an atom, and its exact equality with the support minimum is unnecessary: the support inclusion (TMI9) is enough.

## 4. The original temperature parameter and degree six

Finite-volume coupling differentiation gives
\[
\partial_\beta G_\beta(x)
=\sum_{\{u,v\}:u\sim v}
\operatorname{Cov}_\beta(\sigma_0\sigma_x,\sigma_u\sigma_v).
\]
GKS and the zero-field Lebowitz inequality give
\[
0\le\operatorname{Cov}_\beta(\sigma_0\sigma_x,\sigma_u\sigma_v)
\le G_\beta(u)G_\beta(x-v)+G_\beta(v)G_\beta(x-u).
\tag{TMI13}
\]
Repeated sites are included.

To justify the infinite sums and temperature integral, work first in genuine free boxes on a compact interval \([\beta_1,\beta_2]\subset(0,\beta_c)\). Every nonnegative finite-volume covariance in (TMI13) is dominated by the displayed two-point products at \(\beta_2\) in the full lattice. Their total sum over \(x\) and the unordered bonds is \(6\chi_{\beta_2}^2<\infty\). Integrate first and use dominated convergence. Thus \(\chi_\beta\) is locally absolutely continuous and
\[
0\le\chi_\beta'\le6\chi_\beta^2
\quad\text{a.e. on }(0,\beta_c).
\]
The factor six is exact for the parameter in (TMI2): the two pairings in (TMI13) orient each unordered nearest-neighbor bond, producing the six neighbors of each site. There is no extra factor of \(\beta\) or \(\tanh\beta\).

Critical susceptibility divergence and monotone free-state passage give \(\chi_\beta\uparrow\infty\) as \(\beta\uparrow\beta_c\). Integrating the reciprocal derivative therefore proves
\[
\boxed{\quad 0<\chi_\beta^{-1}\le6(\beta_c-\beta). \quad}
\tag{TMI14}
\]
Only the limit of subcritical finite quantities is used. In particular, no uniform differentiability assertion at \(\beta_c\) enters.

Combining (TMI12) and (TMI14) already gives the exact intermediate inequality
\[
\boxed{\quad
\frac{\tau_\beta}{\lambda+\tau_\beta}
\le \frac{S_\beta(\lambda)}{\chi_\beta}
\le6\varepsilon S_\beta(\lambda).
\quad}
\tag{TMI15}
\]
It remains to compare the actual axis value with a critical spatial window.

## 5. A positive Gaussian lattice window sees the axis

The needed result is
\[
\boxed{\quad
S_\beta(\lambda_N)\le C_*\chi_N^c
\quad(\beta_c/2\le\beta<\beta_c,\ N\ge1).
\quad}
\tag{TMI16}
\]
This passage concerns only subcritical Fourier functions and a positive real-space critical comparison.

First record a coarse consequence of MMS that suffices for Gaussian tails. Let \(g_c(n)=G_c(ne_1)\), \(n\) an integer. For \(|x|_\infty>n\), MMS gives \(G_c(x)\le g_c(n)\), while every \(y\in\Lambda_{\lfloor n/3\rfloor}\) satisfies \(G_c(y)\ge g_c(n)\). Since
\[
|\Lambda_{\lfloor n/3\rfloor}|\ge c(1+n)^3,
\]
one gets
\[
\chi_R^c\le C(R/n)^3\chi_n^c\qquad(R\ge n\ge1).
\]
With \(n=\lfloor N\rfloor\ge N/2\), this also gives
\[
\chi_R^c\le C(R/N)^3\chi_N^c
\qquad(R\ge N\ge1).
\tag{TMI17}
\]
All cutoffs here are lattice cutoffs; the constants absorb the range \(1\le N<2\). This coarse degree-three bound is enough. The sharper sliding-scale infrared bound is not required in this proof.

Set
\[
\mathcal H_N(\beta)=\sum_xe^{-|x|_2^2/(2N^2)}G_\beta(x).
\]
By \(0\le G_\beta\le G_c\), (TMI17), and dyadic shells,
\[
\mathcal H_N(\beta)
\le \chi_N^c+
\sum_{j\ge0}e^{-4^j/2}\chi_{2^{j+1}N}^c
\le C_G\chi_N^c.
\tag{TMI18}
\]

For the opposite comparison to \(S_\beta\), Poisson summation gives the strictly nonnegative Fourier transform
\[
W_N(k)=\sum_{x\in\mathbb Z^3}
e^{-|x|_2^2/(2N^2)}e^{ik\cdot x}
=(2\pi)^{3/2}N^3
\sum_{\ell\in\mathbb Z^3}
e^{-N^2|k+2\pi\ell|_2^2/2}.
\]
Therefore
\[
\mathcal H_N(\beta)
=(2\pi)^{-3}\int_{[-\pi,\pi]^3}W_N(k)g_\beta(k)\,dk .
\tag{TMI19}
\]
The measure \((2\pi)^{-3}W_N(k)\,dk\) has total mass one.

Use the lower half of [ADC, Corollary 5.5, equation (5.22)](https://arxiv.org/html/1912.07973v4):
\[
g_\beta(k)\ge g_\beta(\|k\|_1,0,0)-C_{\mathrm{ADC}}/\beta .
\]
Apply it only in
\[
Q_N=\{k:\ |k_j|\le(3N)^{-1},\ j=1,2,3\}.
\]
For every real \(N\ge1\), this cube is inside \([-\pi/2,\pi/2]^3\), and its axis argument satisfies \(0\le\|k\|_1\le1/N\le1<\pi\). Thus no axis argument is extended beyond the physical Brillouin zone. Monotonicity of \(S_\beta\) gives
\[
g_\beta(k)\ge S_\beta(\lambda_N)-C_{\mathrm{ADC}}/\beta
\quad(k\in Q_N).
\]
Furthermore
\[
(2\pi)^{-3}\int_{Q_N}W_N(k)\,dk
\ge a_0:=(2\pi)^{-3/2}
\int_{[-1/3,1/3]^3}e^{-|u|_2^2/2}\,du>0.
\]
Since \(g_\beta\ge0\) outside this cube and the full \(W_N\)-mass is one, (TMI19) yields
\[
\mathcal H_N(\beta)
\ge a_0S_\beta(\lambda_N)-C_{\mathrm{ADC}}/\beta .
\tag{TMI20}
\]
This form also covers the case when the pointwise lower bound on \(Q_N\) is negative; no multiplication of a negative lower bound by a smaller positive mass is used.

Now \(\beta\ge\beta_c/2\) and \(\chi_N^c\ge G_c(0)=1\). Combining (TMI18) and (TMI20) proves (TMI16) with a fixed \(C_*\). Equations (TMI15)–(TMI16) prove (TMI3), and elementary rearrangement proves (TMI4)–(TMI5).

## 6. Conditional amplitude and power consequences

If \(\chi_N^c/N^2\to0\), choose the real scale \(N=\varepsilon^{-1/2}\). Then
\[
\varepsilon\chi_N^c=\frac{\chi_N^c}{N^2}\longrightarrow0,
\]
so the smallness condition in (TMI5) eventually holds and
\[
0\le\frac{m_\beta^2}{\varepsilon}
\le12C_*\,\frac{\chi_{\varepsilon^{-1/2}}^c}{\varepsilon^{-1}}
\longrightarrow0.
\tag{TMI21}
\]
The hypothesis is a statement about the actual critical covariance. It is not proved here.

If instead \(\chi_N^c\le B N^p\) for \(N\ge N_0\), choose
\[
N=\left(\frac1{24C_*B\varepsilon}\right)^{1/p}.
\]
For sufficiently small \(\varepsilon\), this is at least \(N_0\) and \(a_{\beta,N}\le1/4\). Equation (TMI4) gives \(m_\beta^2\le N^{-2}/3\), proving (TMI6). No limiting thermal exponent is assumed. In particular
\[
\liminf_{\beta\uparrow\beta_c}
\frac{\log\xi_{\exp}(\beta)}{\log(1/(\beta_c-\beta))}
\ge\frac1p.
\tag{TMI22}
\]

One may also optimize (TMI4) over any critical length \(N\) for which \(\varepsilon\chi_N^c\) is controlled. The theorem compares a measured critical susceptibility window to a thermal length, without identifying the actual crossover scale in the opposite direction.

## 7. The exact fixed-probe implication for the original problem

Let \(f\in C_c^\infty(\mathbb R^3)\) be fixed, nonzero and nonnegative, and put
\[
V_f(N)=\left\langle\left(\sum_xf(x/N)\sigma_x\right)^2\right\rangle_c .
\]
There is \(b_f>0\) such that, for every sufficiently large real \(N\),
\[
V_f(N)\ge b_fN^3\chi_N^c.
\tag{TMI23}
\]
Here is a direct proof. Choose a fixed cube on which \(f\ge a_f>0\), and place an integer-centered cube of radius \(r_fN\) inside its lattice sampling, for all large real \(N\). Its inner half contains \(c_fN^3\) sites. For each such site, summing the other point over a displacement cube of radius \(r_fN/2\) remains in the positive plateau, and contributes \(\chi_{r_fN/2}^c\). Thus \(V_f(N)\ge c_fN^3\chi_{r_fN/2}^c\). Equation (TMI17), or monotonicity if \(r_f/2\ge1\), compares this truncated susceptibility from below with a fixed multiple of \(\chi_N^c\). Translation invariance handles a plateau away from the origin. This proves (TMI23); no power law is used.

Consequently, for any fixed \(c>0\) and \(\Delta\in(1/2,1)\),
\[
\sup_{N\ge N_0}
\mathbb E_c\left[
\left(cN^{\Delta-3}\sum_xf(x/N)\sigma_x\right)^2
\right]<\infty
\quad\Longrightarrow\quad
\chi_N^c\le B_{f,c,\Delta}N^{3-2\Delta}.
\]
Applying (TMI6) gives the original-model necessary condition
\[
\boxed{\quad
\xi_{\exp}(\beta)\ge
c_{f,c,\Delta}(\beta_c-\beta)^{-1/(3-2\Delta)}.
\quad}
\tag{TMI24}
\]
The assumption is only one fixed positive test's bounded pure-power second moment, and is implied by the original problem's full mixed-moment requirement. Thus any proposed solution with \(\Delta>1/2\) would also force a strict power improvement over the square-root thermal length. This note does not prove that bounded critical second moment or the existence of such a \(\Delta\).

Likewise \(V_f(N)/N^5\to0\) for one such \(f\) implies \(\chi_N^c/N^2\to0\), hence (TMI21). A merely finite positive classical variance does not give that implication.

## 8. Which fourth-order response the thermal amplitude measures

The reciprocal-susceptibility argument also exposes a useful boundary for the magnetic route. Define, at a fixed subcritical \(b\),
\[
R_b=-\frac1{2\chi_b^2}
\sum_{a,d\in\mathbb Z^3}
\kappa_{4,b}(\sigma_a,\sigma_d,\sigma_0,\sigma_{e_1}).
\tag{TMI25}
\]
Lebowitz gives each summand's nonnegativity after the minus sign. GKS and the two Wick cross-pairings show that the absolute sum is at most \(2\chi_b^2\). Hence \(0\le R_b\le1\), including all repeated labels.

The exact differentiated covariance identity from (TMI13), followed by translation and cubic symmetry, gives
\[
\chi_b'=6\chi_b^2-
3\sum_{a,d}[-\kappa_{4,b}(\sigma_a,\sigma_d,\sigma_0,\sigma_{e_1})]
=6\chi_b^2(1-R_b).
\]
The summable majorant used in Section 4 justifies this equality and the following integration:
\[
\boxed{\quad
\frac1{6(\beta_c-\beta)\chi_\beta}
=\frac1{\beta_c-\beta}\int_\beta^{\beta_c}(1-R_b)\,db.
\quad}
\tag{TMI26}
\]
Thus divergence of the thermal susceptibility amplitude is equivalent to vanishing of this **temperature-averaged microscopic-bond nonresponse**. It is not, by itself, a lower bound on the four macroscopic magnetic insertions of a single fixed critical probe. The statement is averaged in \(b\); no pointwise limit of \(R_b\) is inferred. No positive-semidefinite fourth-matrix theorem is needed for (TMI25)–(TMI26).

For the normalized critical probe \(Y_N=M_N/\sqrt{V_N}\), the [odd-source certificate](odd-source-gas.md) still requires a positive original fourth defect \(D_N=3-\mathbb E Y_N^4\), equivalently an appropriate positive non-Poisson separation. Sections 1–7 provide no such lower bound. They also do not supply the period-seven trace's collective fourth response from [periodic decimation](periodic-decimation.md). The thermal mass and the critical magnetic fourth defect retain different insertion geometries and different limits.

## 9. Provenance and current boundary

The primary analytic inputs used in the theorem are [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), equation (1.19), Proposition 5.1, subcritical state and Fourier passage in Proposition 5.2, the positive-transfer construction underlying Proposition 5.3 and Appendix A.3, and Proposition 5.4/Corollary 5.5 in the explicitly small momentum cube above. Critical susceptibility divergence, GKS, and Lebowitz are the same original Ising inputs already used by this unit; their needed finite differentiation and limit passage are written out in Section 4. The new comparison does not invoke the four-dimensional Gaussian scaling theorem from that paper.

The new peer unit's thermal proofs were read in full, and the relevant native attenuation, second-moment, raw fourth-defect monotonicity, and free-box capture arguments were traced to their proofs. Its assertion of an unconditional strict thermal mass amplitude also uses its critical Coulomb covariance and Gaussian-rigidity chain. That full inherited chain was not independently re-proved in this investigation, and its unconditional combined conclusion is not promoted to a theorem of this note. The present theorem stands without that chain.

The source investigation also checked [Campanino–Ioffe–Velenik, Theorem 5.1 and Section 5](https://www.unige.ch/math/folks/velenik/papers/CIV04.pdf), including the Ising derivation and the printed pole formula. Its fixed-subcritical scope is consistent with the peer's moving-pole argument; it provides no uniform nearcritical residue or neighborhood estimate. It is not needed in (TMI3).

The current result supplies a quantitative original-model thermal-scale input and a necessary condition for any bounded pure-power critical field. It does not determine \(\chi_N^c/N^2\), produce a positive fourth-defect amplitude, construct a fixed pure-power normalization, prove full field convergence or all moments, or establish the requested non-Gaussian conformal limit. The complete original target remains open.
