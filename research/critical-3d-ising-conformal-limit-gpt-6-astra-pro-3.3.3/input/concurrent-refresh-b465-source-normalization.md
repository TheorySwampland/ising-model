# Concurrent source refresh: susceptibility, complete Taylor currents, and the first-order gap

Research date: 2026-10-06 UTC. This is an adoption and interface audit in independent unit 3.3.3. All access to files in the equal-standing 3.3.2 unit was read-only. Its new batch is fixed at commit [b4652859f56093cb4059b90b97d005c819f54763](https://github.com/TheorySwampland/ising-model/commit/b4652859f56093cb4059b90b97d005c819f54763). The own-unit baseline for this audit is [b5e2f378410e3a47ccbb82e6e201b337cd3d945b](https://github.com/TheorySwampland/ising-model/commit/b5e2f378410e3a47ccbb82e6e201b337cd3d945b).

The adopted fixed-port improvement retains the actual susceptibility and makes the source-cardinality constants explicit. The complete Gaussian Taylor theorem is a stronger local statement for a different, precisely normalized source mixture. Neither result controls the growing exterior modulus or proves the signed special-conformal response to vanish. The original full scaling-limit problem remains open.

## 1. Fixed sources and actual reading

The following names refer to files under the peer unit at the fixed commit above. Links at the end of this note retain the complete source texts.

| Key | Peer file | Git blob |
|---|---|---|
| OD | review-concurrent-odd-source-deficit.md | 20260d5334b83c438235f3477fc87ceefb206cfc |
| OR | review-concurrent-odd-source-consequence.md | c2ee9d668f7baf4753649a3e3be411f09c42fa99 |
| TG | full-taylor-ghost-annulus.md | d02d5b5abec6b9375b5cccd32f6aedd81e8acf3b |
| TR | review-full-taylor-ghost-annulus.md | 77d63c0d0eaa1a32406e2bea3c354552e4be6cc9 |
| GF | green-localization-critical-flux.md | 0ee68f1b3872c0d65120749bebb7ef6cfe340a3a |
| GR | review-green-localization-critical-flux.md | aa305c2f10d2aba092a7f09596f10060bf00e586 |
| AR | gaussian-amplitude-record.md | 6985510056dc938846b1802e681ea8cc960c22ad |
| RR | review-gaussian-amplitude-record.md | 018c0ca50818d252ddf02309ed95c3c738ba9027 |

Root read OD, OR, TG, GF, and AR completely and reconstructed the calculations used below. A truncated initial display of OD was completed by separately reading its omitted two-hit and annular sections. The source investigator read TG and TR completely, then checked the decisive Gaussian profile derivation in positive-tilt-radial-response, PR1–PR14 (blob b86671f0a7d0681870606e3a19af40c890f6781e), and the Gaussian and fixed-source-limit portions of positive-tilt-source-multiplicity, PT26–PT29a (blob 61db9d730820f9b51ea61623ea0a2c796170acb7).

The reflected investigator read GF, GR, and their complete massive-green-covariance-boundary dependency (blob a3dc81b713e50e8b0baf19b5d947350a71fa4d20). The capacity investigator read AR, RR, the radius-memory source and its review, and the older complete Taylor vacuum-response and positive-tilt-radial-response proofs. Root additionally read the latter's normalization and complete radial-flow and convergence sections, PR20–PR31; its pinning-dependent PR29–PR30 are not adopted here. These are additional checks within the present collaboration, not external certification of the peer unit.

OD explicitly attributes its underlying corrected two-hit inequality to this unit's earlier [odd-source annular deficit](../work/odd-source-annular-deficit.md), frozen at 8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61. Its refinement and complete Taylor bookkeeping belong to that peer manuscript. The susceptibility lower bound and all-ratio sliding input retain their older provenance. No literature-priority claim is made.

## 2. The susceptibility refinement, with every power of the source count

Use the actual critical free state on the nearest-neighbor cubic lattice, with \(G_{xy}=\langle\sigma_x\sigma_y\rangle\), \(g_A=\langle\sigma_A\rangle\), and \(\chi_R=\sum_{x\in\Lambda_R}G_{0x}\). In this note \(D\) is the distant-port scale; \(N\), used later, is a Gaussian width. Fix an odd set \(P\) of \(k\) distinct ports, \(u\in\Lambda_n\), \(P\cap\Lambda_D=\varnothing\), and separated complete regular annuli \(\mathcal A_j=\Lambda_{2R_j}\setminus\Lambda_{R_j}\) at radii
\[
r\le R_1<\cdots<R_L\le M/2,\qquad
r\ge6n,\quad D\ge C_0M,\quad
C_\kappa MD^{-\kappa}\le\epsilon_0,\quad 0<\kappa<1/3.
\]
The small constant \(\epsilon_0\) and the common regularity and separation constants are fixed. They do not depend on \(k\). Define
\[
F_P(x)=g_{\{x\}\cup P},\quad
a_z=\frac{G_{uz}F_P(z)}{F_P(u)},\quad
A_j=\sum_{\mathcal A_j}a_z,\quad
V_j=\sum_{\mathcal A_j}G_{uz},\quad d_j=V_j/A_j,
\]
\[
U_j=A_j^{-1}\sum_{\mathcal A_j}\mathbf1_{\{u\leftrightarrow z\}},
\qquad U=L^{-1}\sum_jU_j,\qquad
\mathcal D_P=\frac2{L^2}\sum_{j<L}(L-j)(d_j-1)_+.
\tag{FI1}
\]
Connection variables and their normalizers are first taken in the same finite free graph under \(Q=\mu_{\{u\}\cup P}\otimes\mu_\varnothing\). The final bounds use spin-coefficient limits. With \(S_P(x)=\sum_{p\in P}G_{xp}g_{P\setminus\{p\}}\), the source-multiplicity identity and the transported two-point sum give, for \(x\in\Lambda_M\),
\[
S_P(x)=F_P(x)\Omega_P(x),\quad 1\le\Omega_P(x)\le k,\qquad
c/k\le F_P(x)/F_P(u)\le Ck.
\tag{FI2}
\]
The constants \(c,C\) are independent of \(k\). Put \(g_j=G(R_je_1)\). Regularity then gives
\[
A_j\ge(c/k)V_j,\quad d_j\le Ck,\quad
|\mathcal A_j|/A_j\le Ck/g_j,\quad
g_j\ge c\chi_{R_j}/R_j^3.
\]

Here is the complete extra bookkeeping needed beyond the earlier proof.

* On separated annuli the first normalized main two-hit term has leading average \(d_j\). Its error is \(CkR_j/R_\ell\); the other main term costs \(Ck\,g_\ell/g_j\). Each uses one source ratio.
* On one annulus, sum the two symmetric main terms first. If \(B(z,v)\) denotes their unnormalized sum, then
  \[
  \sum_{z,v\in\mathcal A_j} B(z,v)
  =2\sum_{v\in\mathcal A_j}a_v
       \sum_{z\in\mathcal A_j}\frac{G_{uz}}{G_{uv}}G_{zv}
  \le C A_jR_j^3g_j.
  \]
  Division by \(A_j^2\) costs \(Ck\), including \(z=v\). A second pointwise source-ratio bound would be unnecessary.
* The root-excluded source-bearing correction obeys
  \(\mathscr E_v(z)\le C_\kappa\binom{k}{2}D^{-\kappa}\).
  Choosing its orientation \(a_v\mathscr E_v(z)\), with \(z\) on the inner annulus, bounds its normalized sum by
  \(C_\kappa k\binom{k}{2}D^{-\kappa}/g_j\).
  The correction is zero for \(k=1\) and for repeated markers.

The all-ratio susceptibility comparison, with one constant for all \(R\le M\), gives
\[
\frac{\chi_M}{M^2}\le C_{\rm sl}\frac{\chi_R}{R^2},
\qquad
\frac1{g_j}\le C\frac{R_j^3}{\chi_{R_j}}
\le C R_j\frac{M^2}{\chi_M}.
\tag{FI3}
\]
Geometric separation therefore gives, including \(L=1\),
\[
\sum_{j=1}^L[1+(L-j)]\,g_j^{-1}
\le C\frac{M^3}{\chi_M}.
\]
The main diagonal and separated errors total \(CkL\). The off-diagonal leading constants total \(L(L-1)\). Subtract the squared mean using the exact finite identity \(EU=1\), then pass the finite spin upper bounds to the critical state. This proves the peer refinement
\[
\boxed{
\limsup_\Gamma\operatorname{Var}U^\Gamma
\le \mathcal D_P+\frac{Ck}{L}
+C_\kappa k\binom{k}{2}\frac{M^3D^{-\kappa}}{\chi_ML^2}.}
\tag{FI4}
\]
The signed weighted sum of \(d_j-1\) may replace \(\mathcal D_P\) before taking positive parts. No infinite global connection-law convergence is needed.

The earlier power budget follows from \(\chi_M\ge cM^{4/3}\). The already retained strict \(\chi_M/M^{4/3}\to\infty\) yields \(M^3/\chi_M=o(M^{5/3})\) as \(M\to\infty\). This is an improvement of an error term, not a bound on \(\mathcal D_P\).

The finite common measure, first-entry rejection, and fixed-family pair-IIC comparison give exactly
\[
\begin{aligned}
\eta_P(n,D)
&:=\operatorname{TV}(\mu_{\{u\}\cup P}|_{E(\Lambda_n)},
                    \mu_{u\infty}|_{E(\Lambda_n)})\\
&\le \tfrac12\sqrt{\mathcal D_P}+C\sqrt{k/L}
+\frac{C_\kappa\sqrt{k\binom{k}{2}}}{L}
       \sqrt{\frac{M^3D^{-\kappa}}{\chi_M}}\\
&\quad+C_\kappa\left[k\,\frac{n^2}{r}
                   +\binom{k}{2}n^2D^{-\kappa}\right]
+\eta_1(n,\lfloor r/2\rfloor).
\end{aligned}
\tag{FI5}
\]
The last term observes complete first-color integer counts in the same window; any use of its quantitative rate must meet its own pair-window hypotheses.

## 3. Combining the refinement with the actual three-port annealing

For \(k=3\), choose connected cube buffers \(B_j=\Lambda_{s_j}\) with \(2R_j<s_j\le D/2\). Set \(w_j^{\rm sc}=2(L-j)/L^2\), and let \(e_j\) be the maximum TV between \(\mu_{up}\) and \(\mu_{zp}\) on all edges outside \(E(B_j)\), including crossing edges, for \(p\in P,z\in\mathcal A_j\). The proved [three-port representation](../work/three-port-annealed-annular-response.md) and status AE7 give
\[
\mathcal D_P\le C_\kappa\left[
\sum_{j<L}w_j^{\rm sc}e_j+MD^{-\kappa}
+\sum_{j<L}w_j^{\rm sc}s_j^2(D-s_j)^{-\kappa}\right].
\tag{FI6}
\]
All sources and buffers are fixed during its ordinary critical passage, before the exterior TV is used on the actual infinite laws.

Combining (FI5) and (FI6) gives a usable, unconditional three-port budget:
\[
\begin{aligned}
\eta_P(n,D)\le C_\kappa\Bigg[
&\left(\sum_{j<L}w_j^{\rm sc}e_j\right)^{1/2}
+(MD^{-\kappa})^{1/2}
+\left(\sum_{j<L}w_j^{\rm sc}s_j^2(D-s_j)^{-\kappa}\right)^{1/2}\\
&+L^{-1/2}
+\frac1L\sqrt{\frac{M^3D^{-\kappa}}{\chi_M}}
+\frac{n^2}{r}+n^2D^{-\kappa}
\Bigg]+\eta_1(n,\lfloor r/2\rfloor).
\end{aligned}
\tag{FI7}
\]
The new susceptibility factor improves the displayed source-bearing correction. It leaves the exterior term and actual buffer area exactly where the annealed proof put them. No growing-window conclusion follows until those terms can be made small in a compatible geometry.

## 4. Complete Taylor averaging has a different normalization

For a fixed real Gaussian width \(N\), keep the original variance
\[
w_N(y)=e^{-|y|^2/(2N^2)},\quad
V_N=\langle(w_N\cdot\sigma)^2\rangle,\quad
f_N=V_N^{-1/2}w_N,\quad Y_N=f_N\cdot\sigma,
\]
\[
H_{N,u}(z)=\langle\sigma_u\sinh(zY_N)\rangle,\qquad 0<z\le Z.
\]
For every ordered odd occurrence list \(\boldsymbol p\), its exact probability is
\[
q(m,\boldsymbol p)
=\frac{z^m\prod_i f_N(p_i)\,
g_{\{u\}\triangle P(\boldsymbol p)}}
{m!\,H_{N,u}(z)}.
\tag{FI8}
\]
Conditionally on that list, the first current has law \(\mu_{\{u\}\triangle P(\boldsymbol p)}\); an ordinary vacuum is independent whenever it is attached. Only the source set takes symmetric difference. Occurrence multiplicities and the factorial stay unchanged.

If every occurrence lies outside \(u+\Lambda_D\), the parity set is nonempty odd, has size \(k\le m\), and supports (FI5) after translation. Nearby occurrences that cancel in parity remain bad lists. If \(\mathsf F_D\) is the good event, define
\[
\overline{\mathcal D}
=\sum_{\mathsf F_D}q(m,\boldsymbol p)\,
\mathcal D_{P(\boldsymbol p)-u}.
\]
There is no division by \(q(\mathsf F_D)\). Marked pairing with variance one gives
\[
q(m=2j+1)\le (z^2/2)^j/j!,
\]
which is an upper summation bound, not a Poisson probability. It controls all polynomial moments of \(m\) uniformly for \(0<z\le Z\). Also \(\mathcal D_P\le Ck\), and
\[
\sum_{\mathsf F_D}q\sqrt{\mathcal D_P}
\le\sqrt{\overline{\mathcal D}}.
\]
Thus (FI5) can be averaged over the complete Taylor law, exactly as OD AD33–AD40 prove. The averaged positive deficit remains. Averaging a reciprocal or its positive part cannot be replaced by taking a reciprocal after averaging the \(H\)-profile.

TG proves its successful local theorem by another order of operations. Attach one ghost vertex with couplings \(zf_N(y)\), sum all source lists exactly, and then normalize the augmented two-source current \(\mu^h_{ug}\). It uses its own \(H_v/H_u\) in every annular one-hit coefficient. An Eulerian exchange removes the ghost field from a pair branch while preserving both ordinary inner colors. Its rejection has both the ordinary boundary term \(\sum_{\partial S}m_y^2\) and the direct ghost-entry term \(\sum_{S}zf_N(y)m_y\).

For regular \(R\le M<N\), the actual field perturbation \(\varrho_N=\chi_N/N^3\) satisfies
\[
\frac{\varrho_N}{g_R}
\le C\frac{\chi_N}{N^3}\frac{R^3}{\chi_R}
\le CR/N.
\tag{FI9}
\]
For the translated regular annular family with \(r\ge6n\), \(R_j\in[r,M/2]\), and \(M/N\) sufficiently small, this is the cancellation that permits the local estimate
\[
\operatorname{TV}(\mathsf Q^z_{N,u}|_{E(u+\Lambda_n)},
                  \mu_{u\infty}|_{E(u+\Lambda_n)})
\le C_{A,Z}\big[L^{-1/2}+\sqrt{M/N}+n^2/r\big].
\tag{FI10}
\]
Here \(\|u\|_\infty\le AN\), and \(\mathsf Q\) is the first-current marginal of (FI8). Critical regular annuli for \(\gamma>3/2\), with
\(2\delta<\alpha,\ \gamma\alpha<\beta<1,\ r\asymp N^\alpha,\ M\asymp N^\beta\),
prove the peer's \(C_{A,Z,\delta}(\log N)^{-1/2}\) TV rate for every fixed \(\delta<1/3\), all sufficiently large real \(N\), all \(n\le N^\delta\), and all \(0<z\le Z\). This is uniform down to positive tilts that depend on \(N\); the endpoint is not included.

The limit order is fixed source cutoff, ordinary free-volume exhaustion, removal of the source cutoff using the original \(V_N^{-1/2}\), then large \(N\). All global switches are finite. Local full-count convergence follows from the source-independent parity-conditioned \(\cosh/\sinh\) kernel. No infinite ghost-component limit is required.

The field error in (FI9) is not the fixed-port error \(D^{-\kappa}\) in (FI4). Nor is the local sigma-algebra in (FI10) the exterior sigma-algebra in (FI6). TG does not upgrade \(e_j\). At finite \(N\), its unconditioned law even has positive mass on the single occurrence at the root, which leaves even ordinary root parity. Consequently the peer's separate \(\chi^2\) and entropy conclusions are for its far-conditioned or IIC-repaired laws, not the unconditioned law in (FI10). This audit does not newly adopt its older polynomial-density theorem.

## 5. The edge score is exact, but the first-order factor remains

Let \(e=\{u,w\}\) be an ordinary nearest-neighbor edge, \(t=\tanh\beta_c\), and
\[
\xi_e=t^{\,1-2(n_e\bmod2)}-1.
\]
For each even source set \(A\), parity toggling on \(e\), followed by the complete conditional count kernel, gives
\[
E_{\mu_A}(1+\xi_e)=\frac{g_{A\triangle\{u,w\}}}{g_A}.
\]
Multiply by (FI8) with \(A=\{u\}\triangle P(\boldsymbol p)\). Its \(g_A\) cancels before summing; hence
\[
\boxed{
E_{\mathsf Q^z_{N,u}}\xi_e
=\frac{H_{N,w}(z)}{H_{N,u}(z)}-1.}
\tag{FI11}
\]
Lists meeting \(u\) or \(w\), and arbitrarily repeated positions, remain included. This is the same source response behind TG GA39–GA41 and this unit's earlier parity-score identities, not a new mechanism attributed to this audit.

The rooted IIC has \(E\xi_e=0\), and \(\operatorname{osc}\xi_e=t^{-1}-t\). Thus (FI10) implies an unscaled score bound tending to zero. The already proved Gaussian \(H\)-profile actually bounds (FI11) by \(C/N\), which is stronger than this unscaled logarithmic estimate. Neither conclusion gives little-o of \(1/N\), a vanishing bound for the \(N\)-multiplied response, or a signed four-point SCT cancellation.

There is also an exact obstruction to using a local marginal theorem as joint mixing. For the finite original-total comparison in OD, take a first-color local test \(F\) centered under the common rooted-IIC reference, \(|F|\le a\), and an original-total statistic \(J\), \(|J|\le b\). Put \(w_z=a_z/(LA_j)\) for \(z\in\mathcal A_j\). The common submeasure with missing mass \(\rho\) gives a remainder \(|R|\le2ab\rho\), and
\[
\begin{aligned}
E_Q(FJ)
&=\sum_z w_z\operatorname{Cov}_{\gamma_z}(F,J)
+\sum_z w_z\mu_{uz}(F)E_{\gamma_z}J\\
&\quad-\operatorname{Cov}_Q(U,FJ)+R,\qquad
\gamma_z=\mu_{uz}\otimes\mu_{zP}.
\end{aligned}
\tag{FI12}
\]
This follows by writing \(E_Q(UFJ)=\sum_z w_zE_{\gamma_z}(FJ)+R\), using \(EU=1\), and expanding each branch expectation. The first covariance need not vanish: \(J\) reads both independent colors. A ghost switch preserves its enlarged total, but can change the ghost counts in each individual color and the original Taylor occurrence record. It therefore supplies no preservation or independence of the selected-surplus statistic with its original normalization.

In this unit's status WG1–WG4, the actual four-point/Wick quotient has a common weak-star subsequence \(\Theta\). Its signed lattice responses converge to
\[
-\int_{\operatorname{Conf}_4}\Theta
\sum_i\operatorname{div}_{x_i}(Fv(x_i)).
\]
The above source-averaged local result does not identify this expression with zero. The fixed-source anomaly also retains its separate two-point geometric term, as stated in SV1–SV7.

## 6. Two scalar checks do not supply the missing upper bound

GF adds a useful constraint on a proposed comparison method. Actual critical free-box Ising satisfies
\[
t_c\sum_{\partial_E S}G_{\rm I}^S(0,u)\ge1.
\]
For a fixed finite nonzero positive mass measure \(\mu\), let
\(D_*=\int C_m(0,0)\mu(dm)\) be the full-space variance and
\(G_*=\int C_m\mu(dm)/D_*\), where \(C_m\) is the unit-neighbor-rate massive walk Green kernel. Write \(H_*(s)=\sum_xG_*(x)e^{-|x|^2/(4s^2)}\).
The specified masswise killed-walk localization has exact cut flux
\(\int E_0e^{-m^2\tau_S}\mu(dm)/D_*\).
At radius \(s\) its flux is at most \((15/2)H_*(s)/s^2\). The constant follows from the total jump rate six and
\((x+3/2)\min(1,6/x)\le15/2\).
Therefore a boundary domination of actual free Ising by that finite-domain family must pay at least
\[
A_s\ge \frac{2s^2}{15t_c H_*(s)}.
\tag{FI13}
\]
This is a lower bound on a comparison loss. It provides no upper bound on actual Ising flux, \(\chi_s\), \(\rho_H(s)/g_*(H)\), or the four-point response. The constructed \(H_*\) is not identified with actual Ising susceptibility. The conclusion concerns the specified fixed mass mixture and localization, not every Green or electrical-network route.

AR strengthens actual scalar scale constraints. Here
\(H_N=\sum_xG(x)e^{-|x|^2/(4N^2)}\),
\(K_N=\sum_xG(x)e^{-|x|^2/(4N^2)}/\sqrt{1+|x|^2}\),
\(I_N=NK_N/H_N\), and
\(D_a(N)=N^a\max_{1\le R\le N}(H_R/R^a)/H_N\).
The fixed record exponent \(a>1\) is unrelated to a lattice mesh. Put \(y_N=H_N/N^{3/2}\). The complete positive radius integral gives
\[
I_N\le C_aD_a(N)^{1/a},\qquad
H_N^{2a-1}\max_{1\le R\le N}(H_R/R^a)\ge c_aN^{2a},
\quad a>1.
\]
At \(a=3/2\), this is the actual all-real-width record inequality
\[
y_N^2\max_{1\le R\le N}y_R\ge c.
\tag{FI14}
\]
For \(\alpha_-=\liminf_{N\to\infty}\log H_N/\log N\) and
\(\alpha_+=\limsup_{N\to\infty}\log H_N/\log N\), the coupled logarithmic exponents satisfy
\(2/\alpha_-+1/\alpha_+\le2\).
The proof keeps both \(H_{uN}/H_N\le1\) and \(H_{uN}/H_N\le D_a(N)u^a\), splits their minimum at \(u=D_a^{-1/a}\), and retains the exponentially integrable widths below one. Combining the resulting upper bound for \(I_N\) with the previously proved \(H_N^2(1+I_N)\ge cN^3\) yields these statements. Compact record maximizers, positive denominators, and all-real-\(N\) quantifiers are retained.

This record constraint supplies neither an upper bound on the past maximum nor Cauchy control of the centered radial primitive. It permits unbounded excursions. It is not a construction of the target pure-power field, and it does not turn the Ward distribution in §5 into zero.

There is a precise bounded signed integral that should also be retained. Let
\(\mathcal M_N(z)=\langle e^{zY_N}\rangle=\langle\cosh(zY_N)\rangle\) for the original variance-one scalar. Define its radial response by
\(\mathcal R_N(z)=-\partial_{\log N}\log\mathcal M_N(z)\).
The old positive-tilt-radial-response PR20–PR22 identifies it with the centered source covariance, with sign
\(\mathcal R_N(z)=-z^2\operatorname{Cov}_{\mu_N}(q_N,\rho_{N,\cdot}(z))\);
there \(\mu_N=f_N(Gf_N)\) is a probability, \(q_N(x)=|x|^2/N^2\), and \(\rho\) is the tilted magnetization divided by \(z(Gf_N)\).
The complete even Taylor series and variance one give
\(1+z^2/2\le\mathcal M_N(z)\), and Gaussian domination gives
\(\mathcal M_N(z)\le e^{z^2/2}\).
Consequently, for any finite \(T_1\le T_2\),
\[
\boxed{
\left|\int_{T_1}^{T_2}\mathcal R_{e^t}(z)\,dt\right|
=\left|\log\mathcal M_{e^{T_1}}(z)-\log\mathcal M_{e^{T_2}}(z)\right|
\le \frac{z^2}{2}-\log(1+z^2/2)
\le\frac{z^4}{8}.}
\tag{FI15}
\]
The last inequality follows by integrating \(x/(1+x)\le x\) from zero to \(x=z^2/2\). The differentiations are justified for each compact positive-width interval by the summable Gaussian source, exactly as in PR21–PR22. This is a telescoping consequence of the older normalized flow; it is not a new rate supplied by AR.

For a fixed nonzero \(z\), the bound in (FI15) does not tend to zero when \(T_1\to\infty\). It does not prove the late-interval Cauchy property required in PR31, or convergence of the different pure-power variance primitive. A bounded primitive and a convergent primitive remain different claims.

## 7. Resulting research choice and verification

The usable fixed-port update is (FI4)–(FI7), with the peer's susceptibility refinement explicitly credited. The full Taylor local theorem is accepted within its own source law and observation window. Its exact summation is a useful mechanism to retain, but conditioning it on three fixed remote ports would require a new relative comparison. Neither it nor the scalar Green and amplitude constraints supplies that comparison.

The immediate quantitative unknown remains the actual weighted growing exterior term in (FI6), or a direct signed estimate avoiding that absolute TV bound. On the conformal side the unknown remains the vanishing of the actual first-order Ward distribution, together with its identification with the same full-limit field required by the original problem. No target requirement has been weakened.

All displayed calculations were checked analytically. No simulation, finite-current truncation, graph enumeration, or mathematical executable was used. File-identity checks are separate from the proof checks. A separate full review of this integration note is retained in [review-peer-b465-source-interfaces.md](../work/review-peer-b465-source-interfaces.md).

## Complete peer sources

* [OD: odd-source audit and susceptibility refinement](https://github.com/TheorySwampland/ising-model/blob/b4652859f56093cb4059b90b97d005c819f54763/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-concurrent-odd-source-deficit.md)
* [OR: complete independent consequence review](https://github.com/TheorySwampland/ising-model/blob/b4652859f56093cb4059b90b97d005c819f54763/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-concurrent-odd-source-consequence.md)
* [TG: complete Taylor ghost theorem](https://github.com/TheorySwampland/ising-model/blob/b4652859f56093cb4059b90b97d005c819f54763/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/full-taylor-ghost-annulus.md)
* [TR: complete Taylor ghost review](https://github.com/TheorySwampland/ising-model/blob/b4652859f56093cb4059b90b97d005c819f54763/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-full-taylor-ghost-annulus.md)
* [GF: Green localization and critical free-box flux](https://github.com/TheorySwampland/ising-model/blob/b4652859f56093cb4059b90b97d005c819f54763/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/green-localization-critical-flux.md)
* [GR: independent Green-flux review](https://github.com/TheorySwampland/ising-model/blob/b4652859f56093cb4059b90b97d005c819f54763/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-green-localization-critical-flux.md)
* [AR: actual nonlinear amplitude record](https://github.com/TheorySwampland/ising-model/blob/b4652859f56093cb4059b90b97d005c819f54763/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-amplitude-record.md)
* [RR: independent amplitude-record review](https://github.com/TheorySwampland/ising-model/blob/b4652859f56093cb4059b90b97d005c819f54763/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-gaussian-amplitude-record.md)
* [Earlier normalized radial flow, PR20–PR31](https://github.com/TheorySwampland/ising-model/blob/b4652859f56093cb4059b90b97d005c819f54763/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/positive-tilt-radial-response.md)
