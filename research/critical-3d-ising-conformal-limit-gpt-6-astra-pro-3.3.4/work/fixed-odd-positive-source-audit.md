# Fixed odd sectors, positive-source analyticity, and a uniform Binder exponent

2026-10-08 UTC. Ising 3.3.4, batch 13. Investigator: cumulants13. This investigator did not author the peer FO or RH manuscripts or their reviews. The complete current FO, RH and both corresponding reviews were independently read and reconstructed at the fixed repository checkpoint below. The new combinations in §§4 and 6 are this investigator's contributions and await a separate nonauthor review; the present audit does not independently certify its own new mathematics.

Repository checkpoint: **`3e02da8521761cc4eb9cde1e75f6026c16565fb2`**, tree **`45fb2888826361d9261de65d627c3f58cff23fbf`**. Other units and old own manuscripts remain unchanged. The scratch record `cumulants13-sources.json` records exact current bytes, hashes, Git blobs, read depth, primary retrieval failures, and authorship boundaries.

## 1. Results and scope

The current peer [fixed-odd-degree-binder-budget.md](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-odd-degree-binder-budget.md) (FO) proves a complete **every fixed odd degree** theorem for the original rational Bernoulli experiment on the already selected SQ scales. Its new finite pair cancellation, fractional matching family, rooted integrability, absolute common-source induction, repeated-index estimates and complete Schur induction pass this independent reconstruction. No mathematical repair to FO1–FO31 was found. The previously adopted SQ/SB geometric and cubic estimates retain their historical primary provenance; this audit does not purport to reprove every source in that chain.

The peer [positive-root-herglotz-budget.md](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/positive-root-herglotz-budget.md) (RH), including the separate RHR9 sharpening in its [review](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-positive-root-herglotz-budget.md), also passes. It supplies an actual-spectator scalar bound when every nonroot leg uses the **same nonnegative source**. It does not provide the corresponding labelled tensor inequality by polarization.

Two additional deductions are recorded in full:

1. Combining FO's fractional diagrams with the pure-spin sign and Lee–Yang mass already isolated as this unit's BQ41 gives, for every fixed odd degree and every fixed \(0<\gamma<2/3\), a common Binder power \(\delta^\gamma\). The constant still depends on the degree. Thus a Binder exponent tending to zero is not an intrinsic obstruction to the fixed-degree route.
2. RH gives an explicit, geometrically summable Taylor remainder for a positive root against one normalized nonnegative direction. It also bounds the rooted quartic defect by the square root of that direction's fourth defect. This is genuine all-order scalar analytic control, with an explicit domain, rather than an unquantified fixed-order assertion.

Neither deduction by itself supplies a complete random-observation posterior tail, a positive prediction gain, or an original non-Gaussian amplitude. A separate concurrently investigated precision/OU argument must be judged on its own hypotheses and proof; the limitations identified here do not constitute a negative verdict on that argument.

## 2. CJN scope screen: no change to the existing sixth-sign or Lee–Yang input

The new peer [CJN audit](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/cjn-full-proof-audit.md) and [reachable-branch continuation](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/cjn-generated-branch-obstruction.md) concern the arbitrary restricted-partition assertion in Proposition 2(43) of Camia–Jiang–Newman, arXiv:2207.12247v2, and a proposed restriction of its induction to reachable branches. Their displayed graphs retain the correct sign for the unrestricted coefficient. They explicitly do not claim a counterexample to the final coupling-monotonicity theorem or proof identity with an unseen journal version.

Both current author notes were read in full. Their review openings, final scope statements and the first review's repeated-label discussion were screened. The primary [CJN v2 introduction](https://arxiv.org/html/2207.12247v2) was opened directly: the finite zero-field pair model is (4); **(6) explicitly attributes the alternating pure Ursell sign to Shlosman**; Theorem 1/(7) is the subsequent coupling-derivative statement. The source's repeated-label end discussion was also inspected to avoid using its informal zero-coupling sentence for all-coincident labels. This was a dependency screen, not a second complete audit of CJN §§2–4 or of the peer exact-colouring implementations.

Our frozen [BQ §4.2 and BQ41](binder-sensitive-full-quintic-response.md) explicitly use the former pure-spin sign, not the latter coupling derivative. The proof of the positive-source product in [gaussian-detection-repair.md](gaussian-detection-repair.md) uses multivariate Lee–Yang and bounded entire-function factorization independently of CJN monotonicity. The current FO proof is sign-free above order four, and RH uses only the positive Lee–Yang cone and Herglotz. Consequently the newly reported CJN proof obstruction does not revoke these inputs.

The precise external sign input retained for the new §4 combination is
\[
(-1)^{m-1}\kappa_{2m}(\sigma_{x_1},\ldots,\sigma_{x_{2m}})\ge0
\tag{OP1}
\]
for every finite zero-field pair ferromagnet and every formal list, including physical repetitions. Its historical source is S. B. Shlosman, *Signs of the Ising model Ursell functions*, CMP 102(4), 679–686 (1986), also stated with this scope in CJN (6). The original Project Euclid endpoint required an additional security check in this reading; no fresh complete Shlosman proof audit is claimed. OP1 remains an explicitly identified established input already used in BQ. The sign-free FO theorem remains available without OP1.

For repeated marks, the exact identity
\[
\kappa_{2m}(i,i,\mathbf x)
=-\sum_{A\subset[2m-2],\ |A|\ \mathrm{odd}}
\kappa_{|A|+1}(i,\mathbf x_A)
\kappa_{2m-1-|A|}(i,\mathbf x_{A^c})
\tag{OP2}
\]
comes from \(\partial_i^2\log Z=1-(\partial_i\log Z)^2\). It gives a direct repeated-label extension once the distinct-label signs are available. It does not require a coupling derivative or the incorrect assertion that a repeated single-spin cumulant vanishes at zero coupling.

## 3. Independent reconstruction of the fixed-degree mechanism

### 3.1 Exact original experiment

All spin expectations are in the prescribed infinite-volume critical free, zero-field, nearest-neighbor law. On the existing SQ radii, write
\[
w_x=e^{-|x|_2^2/(2R^2)},\quad W=\sum_xw_x,\quad
X=\sum_xw_x\sigma_x,\quad F_i=E[X\sigma_i],\quad\lambda=F_0,
\]
\[
V=EX^2,\quad D=-\kappa_4(X),\quad\delta=D/(2V^2),\qquad
\pi_i=\frac{\alpha w_i/\lambda}{1+\alpha w_i/\lambda}.
\tag{OP3}
\]
The observation set \(B\) has independent bits of probabilities \(\pi_i\), independent of spins, and all its flags are known. Let \(P_{d,B}\) project onto the complete raw-polynomial class of degree at most \(d\), with arbitrary mask-adaptive coefficients. For \(m\ge2\), set
\[
\mathcal D_m=E_B\big[\|P_{2m-1,B}X\|^2-\|P_{1,B}X\|^2\big].
\tag{OP4}
\]
The source, mask, normalization and SQ sequence coincide with BQ. No intersection with a different record sequence is invoked.

FO's inherited spatial input is
\[
W\asymp R^3,\quad R^{3/2}\lesssim\lambda\lesssim R^2,
\quad F_i\le\lambda,\quad V\asymp W\lambda,
\]
\[
G(i-j)\le C(\lambda/W)k_R(i,j),\quad
k_R(i,j)=\max\{1,(R/(1+|i-j|_\infty))^{3/2}\},
\]
\[
\mu_i=w_i/W,\quad \mu(B_\infty(x,s))\le C(s/R)^3\ (s\ge1),
\quad\sup_i\sum_jw_jG(i-j)^2\le CR.
\tag{OP5}
\]
These are the same published SB inputs as BQ4–BQ9. Their application is to the actual infinite covariance after fixed-support free-volume exhaustion, not to an unproved finite-box critical lower bound.

### 3.2 Pair cancellation and the fractional matching family

For every even formal label set \(A\) and selected pair \(12\), ordinary finite current switching and GKS give
\[
0\le S_A-G_{12}S_{A\setminus12}
\le\sum_{j\in A\setminus12}G_{1j}S_{A\setminus1j}.
\tag{OP6}
\]
Repeated sites can first be separated by auxiliary leaves; taking their finite couplings to infinity transfers the moment inequalities with a common factor. In the cumulant partition sum, fix an even partition of all other labels into \(r\) blocks. A pure \(G_{12}\) term arises once with the pair as its own block, coefficient \((-1)^r r!\), and \(r\) times with the pair inserted in an existing block, coefficient \((-1)^{r-1}(r-1)!\) each. Their sum is zero. Bounding the remaining nonnegative remainders by OP6 and ordinary Wick domination gives
\[
|\kappa_{2m}|\le c_m\sum_{M:\,12\notin M}\prod_{ij\in M}G_{ij},
\qquad c_m=\sum_{\pi\text{ even partition}}(|\pi|-1)!.
\tag{OP7}
\]
This holds for every forbidden formal edge, without a high-cumulant sign.

For arbitrary nonnegative matching weights \(\omega_M\), put
\(t=\min_e\max_{M:e\notin M}\omega_M\). Then the smallest avoiding sum is at most \((2m-1)!!t\). If \(t>0\), choose one matching of weight at least \(t\), and for each of its \(m\) edges choose an avoiding matching of weight at least \(t\). After removing duplicates there are \(2\le q\le m+1\) matchings and no edge common to all of them. Hence
\[
t^2\le\prod_{M\in\mathcal H}\omega_M^{2/q}.
\]
Their aggregate graph exponents satisfy
\[
\sum_{j\ne i}s_{ij}=2,\qquad
0\le s_{ij}\le2-\frac2{m+1}.
\tag{OP8}
\]
Summing over the finite collection of possible families removes configuration-dependent selection. Neither pairwise disjointness nor two disjoint matchings is required.

For a nonnegative source at one formal vertex, apply every forbidden-edge bound, sum that vertex, and only then minimize over forbidden edges. Each matching has exactly one covariance replaced by \(F_i\). Across its fractional product the total potential power is two, bounded by \(\lambda^2\). The graph left after deleting the source has weighted vertex degrees at most two and the same edge cap. This order controls the absolute source fold and does not sample a different random-current endpoint.

### 3.3 The rooted integration test

A finite weighted formal graph with exponents \(a_{ij}\) has uniformly bounded rooted \(\mu\)-integral of \(\prod k_R^{a_{ij}}\) provided
\[
3(|A|-1)-\frac32\sum_{ij\subset A}a_{ij}>0
\quad\text{for every }|A|\ge2.
\tag{OP9}
\]
To check the discrete proof, choose a minimum spanning tree for lengths \(1+|x_i-x_j|_\infty\), rank its edges by length, and assign each graph exponent to the highest-ranked tree edge on the corresponding path. The MST exchange inequality has the correct direction: the direct length is at least that largest tree length. It therefore gives an upper kernel bound. For short edges, conditional child mass is bounded by \(C(t/R)^3\); collapse every length at least \(R\) into one unconstrained bin. This prevents an extraneous infinite sum over irrelevant long lengths.

The cumulative exponent for the first \(j\) ranked tree edges is the sum of OP9's cluster margins over the nontrivial components of that forest. It is strictly positive. Writing the ordered dyadic depths as differences gives a product of convergent geometric series. Root position, physical coincidences in the smallest length-one bin, and disconnected fractional graphs cause no omitted terms.

OP8 has internal exponent at most \(|A|\). Its pair cap supplies strictness at \(|A|=2\); all larger clusters have positive margin. FO uses the safe power increase \(1+1/(2m)\), yielding a uniform \(L^{2+1/m}\) norm for the normalized absolute source fold
\[
a_m(x_1,\ldots,x_{2m-1})
=\frac{W^{m-1}}{\lambda^m}
\sum_{x_0}w_{x_0}|\kappa_{2m}(x_0,x_1,\ldots,x_{2m-1})|.
\tag{OP10}
\]
The same calculation supplies the rooted/unrooted square budgets
\[
\sup_i\sum_{x_1,\ldots,x_{2m-1}}\prod_jw_{x_j}
|\kappa_{2m}(i,\mathbf x)|^2\le C_m\lambda^{2m}/W,
\quad
\sum_{\mathbf x}\prod_jw_{x_j}|\kappa_{2m}(\mathbf x)|^2
\le C_m\lambda^{2m}.
\tag{OP11}
\]
The covariance case is excluded from the first formula; it retains \(CR\) in OP5.

### 3.4 Absolute mass, collisions and all lower degrees

FO's sign-free common-source argument is valid before summation. Write
\(\kappa_{[2m]}=S_{[2m]}-W_{[2m]}-\sum_{\pi\text{ other}}\prod\kappa_A\).
Ordinary Wick domination makes \(W-S\ge0\) pointwise. The triangle inequality followed by a common nonnegative source sum therefore bounds the absolute mass by its scalar Wick deficit plus products of smaller absolute cumulant masses. The repaired scalar Lee–Yang collision bound and \(D\le2V^2\) close this finite induction at \(C_mV^{m-2}D\). Thus \(\|a_m\|_1\le C_m\delta\), and interpolation with \(L^{2+1/m}\) gives \(\|a_m\|_2^2\le C_m\delta^{1/(m+1)}\).

For a repeated source inside a distinct odd feature, OP2 splits the squared sum into rooted factors from OP11, except for a covariance factor controlled by \(CR\). Keeping one magnetic weight at the repeated vertex gives \(C_mR\lambda^{2m-2}\) when \(m\ge3\). The \(m=2\) base instead has two covariance factors and is handled by the already published cubic estimate.

On the original good mask, \(|b_i|\le\lambda/(1-q_0)\) for the complete linear-regression coefficients. Conditional on inclusion of a fixed distinct feature, outside bits remain independent. The second moment is
\((\sum\pi_i f_i)^2+\sum\pi_i(1-\pi_i)f_i^2\), with one extra inclusion probability for a repeated outside index. Inside-source terms have only the feature's own probabilities. Consequently, with \(d=2m-1\),
\[
E_B\mathbf1_{\mathsf G}\sum_{|S|=d}|\kappa_{2m}(X-P_{1,B}X,S)|^2
\le C_m\left[(\alpha^d+\alpha^{d+2})V\delta^{1/(m+1)}
+\alpha^{d+1}\lambda^2+\alpha^dR\lambda\right].
\tag{OP12}
\]
No independence of random regression coefficients is assumed; their envelope is applied before expectations.

The complete current DS and AP manuscripts were also read. DS's occupied-block density argument gives the full lower-degree Schur bound \(S_{d,B}\succeq c_*^dI\), \(c_*=2^{-7}e^{-12\beta_c}\). AP's same-law half-difference identity and Poincaré recurrence give synthesis norm \(d!g_0^{-d}\). If \(u=(P_{d-2,B}-P_{1,B})X\), the exact Schur response is
\[
r_{d,S}=\kappa_{2m}(X-P_{1,B}X,S)-E[uA_S^{(d)}].
\tag{OP13}
\]
The whole lower odd space is in \(u\). Appell representatives are centered and have the correct leading coefficient; they need not be orthogonal. Using the synthesis-adjoint bound and charging the entire bad-mask energy at most \(V P(\mathsf G^c)\le C\alpha^3V/R\) produces FO31. After division by \(\alpha^3V\), the geometric terms are bounded by \(C_m\lambda/W\) and \(C_mR/W\). This validates the all-strength finite induction and FO3.

## 4. New combination: a common Binder power for all fixed odd sectors

**Proposition OP14.** Retain the original experiment OP3–OP5 and the pure zero-field sign OP1. For every fixed \(0<\gamma<2/3\) and fixed integer \(m\ge2\), there is \(C_{m,\gamma}<\infty\) such that on the same SQ scale tail and for all \(0<\alpha\le\alpha_0\),
\[
\boxed{\quad
0\le\frac{\mathcal D_m(R,\alpha)}{\alpha^3V}
\le C_{m,\gamma}\bigl[\delta_R^\gamma+R^{-1}\bigr].
\quad}
\tag{OP14}
\]
The range of \(\gamma\) is independent of \(m\); the constants are not. This is a new combination of peer FO's diagram mechanism with this unit's previously explicit BQ41 mass and BQ0 base. It is not asserted to be the original sign-free FO conclusion.

**Proof.** For finite positive \(X\), write
\[
Ee^{zX}=\prod_j(1+b_jz^2),\quad b_j>0,\quad
\sum_jb_j=V/2,\quad\sum_jb_j^2=D/12.
\]
OP1, source multilinearity, logarithmic coefficient extraction and \(\ell^p\) monotonicity give exactly BQ41:
\[
T_m:=\sum_{x_1,\ldots,x_{2m}}\prod_jw_{x_j}
|\kappa_{2m}(x_1,\ldots,x_{2m})|
=\frac{(2m)!}{m}\sum_jb_j^m
\le\frac{(2m)!}{m}(D/12)^{m/2}.
\tag{OP15}
\]
Fixed-order free-volume and summable-source passages preserve this inequality. From OP10 and \(V\asymp W\lambda\),
\[
\int a_m\,d\mu^{2m-1}
=T_m/(W^m\lambda^m)\le C_m\delta^{m/2}.
\tag{OP16}
\]

For \(m\ge4\), the fractional diagrams of OP8 allow any power increase \(1+\theta\) with \(0<\theta<1/m\). For a pair,
\[
(2-2/(m+1))(1+\theta)<2.
\]
For \(|A|=a\ge3\), its margin is at least
\(3(a-1)-(3/2)a(1+\theta)\), positive because \(\theta<1/m\le1/4<1/3\). Deleting the source only improves these margins. Raising the finite diagram sum to \(1+\theta\) costs a finite degree-dependent factor, so the rooted proof yields
\[
\int a_m^{2(1+\theta)}d\mu^{2m-1}\le C_{m,\theta}.
\tag{OP17}
\]
Interpolate OP16 and OP17. With \(p=2+2\theta\),
\[
\int a_m^2
\le\left(\int a_m\right)^{(p-2)/(p-1)}
\left(\int a_m^p\right)^{1/(p-1)}
\le C_{m,\theta}\delta^{m\theta/(1+2\theta)}.
\tag{OP18}
\]
Choose
\[
\theta_m=\frac{\gamma}{m-2\gamma}.
\tag{OP19}
\]
Its denominator is positive and \(m\theta_m/(1+2\theta_m)=\gamma\). The required \(\theta_m<1/m\) is equivalent to \(\gamma<m/(m+2)\), which follows for every \(m\ge4\) from \(\gamma<2/3\). Thus the source square budget in FO22 and OP12 can be replaced by the same \(\delta^\gamma\) at each subsequent fixed degree. OP11 and the contact bounds are unchanged.

For \(m=2,3\), use the already proved full cubic/quintic estimate BQ0: \(\delta^{2/3}\le\delta^\gamma\) on \(0<\delta\le1\). For \(m\ge4\), repeat OP12–OP13 and the complete FO31 induction. At each step the lower complete gain already has power \(\gamma\), and the newly computed source term has that same power. All remaining normalized terms are \(O_{m,\gamma}(R^{-1})\), uniformly over small positive \(\alpha\). This proves OP14. Each degree stays fixed during volume, source-cutoff and observation-window passages, in the same order as FO and BQ. \(\square\)

A transparent special choice is \(\gamma=1/2\): for \(m\ge3\), one can use \(\theta=1/[2(m-1)]\), giving \(p=2+1/(m-1)\) and exactly power \(1/2\). The general \(\gamma<2/3\) formulation retains the stronger degree-five base.

The endpoint \(\gamma=2/3\) is **not** asserted. At \(m=4\), OP19 would require \(\theta=1/4\), making the worst pair exponent exactly two and removing the strict pair margin. A refined endpoint tail argument might add logarithms or exploit a smaller diagram class, but the displayed strict-integrability proof cannot supply it.

## 5. Independent reconstruction of the positive-root theorem

Let \(Z=\sum a_x\sigma_x\), \(H=\sum v_x\sigma_x\), with finite nonnegative weights, and write
\[
M(z)=Ee^{zH},\quad N_Z(z)=E[Ze^{zH}],\quad
c=E[ZH],\quad V_H=EH^2,\quad
d=-\kappa_4(Z,H,H,H)=3cV_H-E[ZH^3].
\tag{OP20}
\]
The roots and source may overlap. Initially take every \(v_x>0\).

For an additional field \(u\) at site \(x\), decompose the partition function as \(A_x(z)e^u+B_x(z)e^{-u}\). The multivariate finite Lee–Yang theorem gives zero-freeness for \(\operatorname{Re}z,\operatorname{Re}u>0\). Hurwitz applied after multiplication by \(e^{-u}\) and \(u\to+\infty\) proves \(A_x\ne0\); it is positive on the positive real axis, excluding an identically zero limit. If \(|B_x/A_x|>1\), a zero with \(\operatorname{Re}u>0\) would exist. Hence
\[
\operatorname{Re}\frac{A_x-B_x}{A_x+B_x}
=\frac{1-|B_x/A_x|^2}{|1+B_x/A_x|^2}\ge0.
\tag{OP21}
\]
Nonnegative root coefficients preserve this inequality for \(m_Z=N_Z/M\). Spin flip makes \(m_Z\) odd; reality makes its regular imaginary-axis boundary values purely imaginary.

Rotate to \(F(\zeta)=i m_Z(-i\zeta)\) and apply the classical Herglotz representation. Its positive measure is even by symmetry and has no mass on real intervals where the meromorphic continuation is regular and real, by Stieltjes inversion. Thus it is supported on the discrete imaginary-zero poles, with no origin atom. Pairing its atoms yields
\[
m_Z(z)=b_0z+\sum_{t>0}\rho_t\frac{z}{z^2+t^2},
\quad b_0\ge0,\quad\rho_t\ge0,
\quad\sum_t\frac{\rho_t}{1+t^2}<\infty.
\tag{OP22}
\]
For real \(r>0\), \(|m_Z(r)|\le\sum a_x\), whereas every summand is nonnegative. Therefore \(b_0=0\). Local normal convergence near zero gives
\[
c=\sum_t\rho_t/t^2,\quad d/6=\sum_t\rho_t/t^4,\quad
cz-m_Z(z)=z^3\sum_t\frac{\rho_t/t^4}{1+z^2/t^2}.
\tag{OP23}
\]
A multiple zero of \(M\) can leave at most a simple pole of \(m_Z\); the numerator cancels all remaining copies. The pole location occurs among the zeros of the positive scalar product
\[
M(z)=\prod_\ell(1+z^2/y_\ell^2),\qquad
\sum_\ell y_\ell^{-2}=V_H/2.
\tag{OP24}
\]
Finite boundedness excludes a quadratic Gaussian exponential factor. Divide out exactly one factor at each pole location, writing \(M_t=M/(1+z^2/t^2)\). Its coefficients are nonnegative and satisfy coefficientwise \(M_t\le M\) and
\([z^{2k}]M_t\le(V_H/2)^k/k!\). Multiplying OP23 by \(M\) before taking coefficients gives the locally normally convergent identity
\[
czM-N_Z=z^3\sum_t(\rho_t/t^4)M_t.
\tag{OP25}
\]
It follows that for every integer \(m\ge2\),
\[
0\le (2m-1)cEH^{2m-2}-E[ZH^{2m-1}]
\le {2m-1\choose3}d\,EH^{2m-4}
\]
\[
\hspace{35mm}\le {2m-1\choose3}d\,(2m-5)!!V_H^{m-2}.
\tag{OP26}
\]
The first upper inequality is the peer review's RHR9 contribution; the second is RH4. This audit independently verifies both but claims neither as a new priority. The factor follows from \((2m-1)!/[6(2m-4)!]={2m-1\choose3}\).

Zero source weights are handled by positive approximation in a fixed graph. Fixed-support free-volume and then nonnegative summable-source limits pass every final moment inequality. No labelled coefficient inequality is inferred by differentiating an inequality valid only on the nonnegative orthant.

The required primary inputs were directly checked in Fröhlich–Rodriguez, [arXiv:1205.6643 default PDF, whose retrieved first page identifies v1](https://arxiv.org/pdf/1205.6643), Theorem 1/(2.1)–(2.4), and Newman, [CMP 41 (1975), Proposition 2 and Theorem 5](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf). The version-suffixed FR PDF/HTML endpoints failed in this attempt; the default PDF succeeded and was explicitly version-checked. The additional rotation, support, multiplicity and coefficient arguments are given above rather than attributed to an uninspected stronger theorem.

## 6. New positive-root analytic remainder with a Binder-controlled radius

Continue with OP20 and put
\[
D_H=-\kappa_4(H),\qquad B_H=\sup_\ell y_\ell^{-2}.
\]
The scalar product gives
\[
\sum_\ell y_\ell^{-4}=D_H/12,\qquad
0\le B_H\le\sqrt{D_H/12}.
\tag{OP27}
\]
Every pole parameter \(t^{-2}\) in OP22 is bounded by \(B_H\). Thus OP23 immediately supplies the useful rooted quartic bound
\[
\boxed{\quad 0\le d\le6c B_H\le\sqrt{3D_H}\,c.\quad}
\tag{OP28}
\]
If there are no poles, \(m_Z=0\), so \(c=d=0\). Otherwise the same formula includes all residues without a multiplicity correction.

For \(K\ge1\), let \(T_Km_Z\) be the Taylor polynomial containing degrees through \(2K-1\). Expanding OP22 for \(B_H|z|^2<1\) yields
\[
[z^{2r-1}]m_Z=(-1)^{r-1}\sum_t\rho_t t^{-2r},\qquad r\ge1,
\]
and for \(r\ge2\),
\[
\sum_t\rho_t t^{-2r}\le(d/6)B_H^{r-2}.
\tag{OP29}
\]
Summing the geometric series gives the explicit all-degree remainder
\[
\boxed{\quad
|m_Z(z)-T_Km_Z(z)|
\le\frac d6\,
\frac{B_H^{K-1}|z|^{2K+1}}{1-B_H|z|^2},
\qquad B_H|z|^2<1.
\quad}
\tag{OP30}
\]
For \(K=1\) this is \(|m_Z-cz|\le(d/6)|z|^3/(1-B_H|z|^2)\). No asymptotic constant hidden in \(K\) appears.

Normalize \(\widehat H=H/\sqrt{V_H}\), assuming \(V_H>0\), and set
\[
\delta_H=D_H/(2V_H^2),\quad b_\delta=\sqrt{\delta_H/6},\quad
\widehat c=E[Z\widehat H],\quad
\widehat m_Z(z)=\frac{E[Ze^{z\widehat H}]}{Ee^{z\widehat H}}.
\]
Then \(\widehat B_H\le b_\delta\), and OP28–OP30 imply
\[
\boxed{\quad
|\widehat m_Z(z)-T_K\widehat m_Z(z)|
\le\widehat c\,
\frac{b_\delta^K|z|^{2K+1}}{1-b_\delta|z|^2},
\qquad b_\delta|z|^2<1.
\quad}
\tag{OP31}
\]
Here \(\widehat c\ge0\) and \(\widehat c\le\sqrt{EZ^2}\). For a variance-normalized positive root the prefactor is at most one. The permitted guaranteed radius is \((6/\delta_H)^{1/4}\), and the nonlinear response on a fixed complex disk is \(O(\sqrt{\delta_H})\) as \(\delta_H\downarrow0\). This is an exact finite theorem, extended to fixed summable sources below, not a claim of an unproved field scaling law.

There is also an entire numerator bound without a disk restriction. OP25 and its positive coefficient comparison give
\[
\boxed{\quad
|czM(z)-N_Z(z)|\le(d/6)|z|^3\exp(V_H|z|^2/2),
\qquad z\in\mathbb C.
\quad}
\tag{OP32}
\]
Its Taylor tail through degree \(2K-1\) is bounded by
\((d/6)|z|^3\sum_{j\ge K-1}(V_H|z|^2/2)^j/j!\). The factorial here comes from one scalar Gaussian series. It is not a count of labelled spatial Hermite tensors.

For fixed finite-support sources, free-box MGFs and numerators converge locally uniformly because both sources have a deterministic bound. With nonnegative absolutely summable sources, truncate coefficients; their deterministic tails again give locally uniform convergence. The positive-direction Lee–Yang limit has no half-plane zeros by Hurwitz and is nonzero at zero. To pass OP30 without assuming convergence of the pole measures, use instead its upper bound with \(B_H\) replaced by \(\sqrt{D_H/12}\). On any compact disk strictly satisfying the limiting bound, the finite-source disks eventually contain it; all finitely many Taylor coefficients and final moment constants converge. OP28 and OP32 pass directly. Thus the final inequalities have the same fixed-source infinite-state scope as RH. A simultaneous growing-scale statement still needs its specified normalized moment hypotheses.

## 7. Why these results alone do not finish the random-observation problem

First, the all-fixed-degree estimate OP14 retains a degree-dependent Schur cost. The recurrence contains \(d!g_0^{-d}c_*^{-d}\) multiplying an already accumulated lower-degree gain, with no compensating \(\alpha^d\) on that factor. Summing that particular recurrence does not give a posterior tail, even after replacing the diminishing Binder exponent by a common \(\gamma\).

The distinction is logical and can be stated without proposing a false Ising model. In a Hilbert space with basis \(e_n\), take targets \(h_n=e_n\) and fixed-degree flags \(\operatorname{span}(e_1,\ldots,e_d)\). Every fixed projection tends to zero with \(n\), while the full target norm stays one. This is an abstract failure of limit interchange, not a finite or critical Ising counterexample. Constants allowed to depend on \(d\) do not exclude such information escape by themselves.

Second, the scalar quantities in OP26 and OP30–OP32 use one repeated nonnegative direction. Complete Gaussian observations involve a field \(H_y=\sum_i\sqrt{s_i}\,y_i\sigma_i\), whose signs vary with the observed Gaussian vector. The ratio in a complete likelihood/Hermite calculation includes its own Gaussian quadratic correction and tensor coefficient metric. Substituting \(|y_i|\) for \(y_i\) changes the relevant source variance and fourth defect. No scale-uniform domination in that changed positive norm has been supplied here. Likewise, a polynomial inequality on the positive orthant is not coefficientwise: \((x-y)^2\ge0\) has a negative mixed coefficient.

Accordingly these results establish two stronger and reusable interfaces: uniform Binder powers for each fixed odd sector, and a fully summable positive-direction scalar response. The remaining task for a complete observation argument is to supply the actual multivariate tensor or smoothing estimate, with its source, benchmark, and width/strength limits specified. A separate proof accomplishing that task would go beyond this audit, and would not contradict any result here.

Neither upper interface supplies an independently positive nonlinear gain. The original obligations of a nonvanishing original fourth amplitude, fixed pure-power full-sequence law, all Schwartz mixed moments, OS axioms and full Möbius covariance remain the problem's completion criterion.

## 8. Source identities, reading depth and proof ownership

All peer entries below are at the fixed commit at the top. Byte counts and blobs were recomputed against its complete tree. Historical review headers refer to earlier frozen texts; their identities were not silently equated with the current adopted bytes. This investigator's independent full current reads are the additional certification being supplied.

| Current peer file | Bytes / LF | Git blob | This investigator's read and use |
|---|---:|---|---|
| fixed-odd-degree-binder-budget.md | 27308 / 370 | `86757448b5cd6219ddf1c062a62f7247c12813b3` | Complete; reconstructed FO1–FO31 and limit order. |
| review-fixed-odd-degree-binder-budget.md | 21416 / 101 | `d8b9b2f9264335980178b025f36380746bc3f8f8` | Complete; compared each new finite/geometric/regression step. |
| positive-root-herglotz-budget.md | 14257 / 239 | `3f63051f187edc33428151f090661dfeb5df479b` | Complete; reconstructed RH1–RH19; checked RH20–RH21? as the unproved labelled boundary. |
| review-positive-root-herglotz-budget.md | 15174 / 189 | `8c4484e95b06a0e8c47546e32f1f49cc3963201d` | Complete; separately reconstructed reviewer RHR9 sharpening. |
| all-degree-top-schur.md | 12242 / 226 | `e22e910d7f158c69dfa4bef3f0b7822006c440e9` | Complete; DS1–DS15 proof and full lower-degree quotient checked. |
| appell-schur-layer-budget.md | 17261 / 236 | `835733d2b4ad728ff5b63c7b51076bf10bcd3868` | Complete read; AP1–AP12 used and reconstructed; later frame results only context. |
| cjn-full-proof-audit.md | 18591 / 183 | `6d5e1171a32f2c7b097702631bd4d928ca1b68d0` | Complete read; dependency/scope screen, no second full primary-proof certification. |
| cjn-generated-branch-obstruction.md | 6911 / 73 | `c8233daf317c2797476092c2fd9b0d123da495f8` | Complete read; same bounded scope screen. |
| review-cjn-full-proof-audit.md | 18725 / 165 | `c1991ab88b60ba435e2ca12d2e70eec5027435a1` | Lines 1–22, 137–165 and matching keyword lines; not complete. |
| review-cjn-generated-branch-obstruction.md | 11789 / 108 | `8a43ba64122c14ed96de533f1e780e9daa95dded` | Lines 1–20, 97–108 and matching keyword lines; not complete. |

Own BQ current blob `e924da41d2f4e0a1f485041a6b4169311b9685c2` was reread in exact relevant ranges, including BQ0–BQ9, §4.2/BQ21–BQ23, full projection statements, BQ39–BQ41 and source boundaries. The own repair blob `c8033128742b87b2667aa6690c7bfe916492bdbe` was read in full. This is reuse of earlier adopted inputs with an explicit new combination, not a claim that this investigator originally proved BQ.

The root repository guide, own ENTRY and complete input/problem were read before work. The local guide has the previously documented one-extra-LF cache representation; deleting that final cache LF recovers the current remote 997-byte blob. No repository guide was changed or forbidden secondary guide read. No numerical graph checker was required for the reviewed/new analytic proofs. A small exact-arithmetic exponent check was merely a calibration of the symbolic inequalities, which are proved for every allowed degree above.

No commit or forum post is made by this investigator. The coordinating root is responsible for independent review of §§4 and 6, integration, and publication.
