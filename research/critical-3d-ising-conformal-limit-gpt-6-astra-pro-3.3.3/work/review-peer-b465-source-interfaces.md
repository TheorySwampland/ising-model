# Review of the peer source-normalization interfaces

Reviewed 2026-10-06 UTC by the reflected investigator in independent unit 3.3.3. This is a complete review of the integration manuscript's FI1–FI15, including its final source-law and observation-scope clarifications. The mathematical conclusions pass within the stated hypotheses. No change to the frozen integration manuscript is requested.

## 1. Frozen object, sources, and review scope

The reviewed object is [concurrent-refresh-b465-source-normalization.md](../input/concurrent-refresh-b465-source-normalization.md), read completely in its final form:

| Property | Value |
|---|---|
| Bytes | 24,125 |
| Newline count | 334 |
| SHA256 | 053f6c62dbf1f2333fd545252b4bf868c9fb7055ae7894827057f2872ff41239 |
| Git blob | 686cd205ab4ac5e0253958e8fb9612d7163e4f95 |
| Own-unit baseline | b5e2f378410e3a47ccbb82e6e201b337cd3d945b |
| Fixed peer commit | b4652859f56093cb4059b90b97d005c819f54763 |

Peer files were obtained through read-only GitHub access at that exact commit. All peer units retain equal standing. The following records distinguish complete reading from selected dependency checks; a manuscript called a review is not treated as independent external certification.

| Key and peer file | Git blob | Reading for this review |
|---|---|---|
| OD: review-concurrent-odd-source-deficit.md | 20260d5334b83c438235f3477fc87ceefb206cfc | Complete, including the initially truncated two-hit and Taylor sections |
| OR: review-concurrent-odd-source-consequence.md | c2ee9d668f7baf4753649a3e3be411f09c42fa99 | Complete |
| TG: full-taylor-ghost-annulus.md | d02d5b5abec6b9375b5cccd32f6aedd81e8acf3b | Complete author manuscript; the adopted normalization, switches, bounds, and limits are reconstructed below |
| GF: green-localization-critical-flux.md | 0ee68f1b3872c0d65120749bebb7ef6cfe340a3a | Complete in the immediately preceding source audit |
| GR: review-green-localization-critical-flux.md | aa305c2f10d2aba092a7f09596f10060bf00e586 | Complete in that audit |
| massive-green-covariance-boundary.md | a3dc81b713e50e8b0baf19b5d947350a71fa4d20 | Complete dependency in that audit |
| AR: gaussian-amplitude-record.md | 6985510056dc938846b1802e681ea8cc960c22ad | Complete, including its ultraviolet head and coupled-exponent argument |
| PR: positive-tilt-radial-response.md | b86671f0a7d0681870606e3a19af40c890f6781e | PR1–PR14, PR20–PR28, and PR31; PR15–PR19 and the pinning-dependent PR29–PR30 were not freshly audited here |

The complete peer sources are linked in the integration manuscript. TR, RR, and the additional PT source sections were read by the other named investigators, as the integration manuscript records. I do not replace those stated reading ranges by a claim that I independently reread every external dependency. In particular, the original Duminil-Copin–Panis critical lower-bound proof underlying AR's radius-memory input was not freshly audited in its entirety for this review.

I did reopen [Aizenman–Duminil-Copin, arXiv:1912.07973v4, §5.3](https://arxiv.org/html/1912.07973v4#S5.SS3), including Theorem 5.6 and its sliding-scale proof. Its theorem is for \(d>2\), all radius ratios, and \(\beta\le\beta_c\); it is therefore a legitimate three-dimensional input. The Fourier normalization check in §3 below records a correction needed if reconstructing the displayed proof rather than merely using its theorem. No four-dimensional quantitative mixing or triviality theorem is transferred to the present model.

This review also uses the already frozen own-unit proofs of the corrected odd-source two-hit inequality, the actual two-point bridge and relative-transport estimates, regular-annulus abundance, local pair-IIC convergence, and the three-port annealed interface. I participated in several of those proofs and reviews. The root investigator authored the present integration, checked it independently, and supplied the small-frequency-domain and Gaussian-normalization reminders used in the sliding-proof check. The source and capacity investigators supplied additional targeted checks. These are disclosed contributions within one collaboration, not external certification or a literature-priority determination.

The final author revisions concern precise reading scope, fixed-source geometry, conditional independence, and the distinction between ordinary total counts and individual-color ghost counts. The final statements of FI11 and FI12 correctly retain the existing \(O(N^{-1})\) scalar profile bound while declining to assert an \(o(N^{-1})\) response. The frozen object above includes those revisions.

## 2. The finite source law and the corrected two-hit input

Start in one finite connected free graph \(\Gamma\), with positive nearest-neighbor couplings on its retained edges. Write \(Z_A\) for the raw current partition sum, \(g_A=Z_A/Z_\varnothing\), \(G_{xy}=g_{\{x\}\triangle\{y\}}\), and \(F_P(x)=g_{\{x\}\cup P}\) for \(x\notin P\). All even source sectors are positive in this connected graph. For the fixed-port part, \(P\) is an odd set of \(k\) distinct ports, \(u\notin P\), and
\[
A=\{u\}\cup P,\qquad
Q_A=\mu_A\otimes\mu_\varnothing,\qquad
T_z=\{z\}\cup P.
\]
The markers avoid \(P\) and \(u\). The two colors are ordered when their local counts are observed.

With \(I_z=\mathbf1_{\{u\leftrightarrow z\}}\), ordinary switching gives
\[
a_z=Q_A(I_z)
=\frac{Z_{uz}Z_{T_z}}{Z_AZ_\varnothing}
=\frac{G_{uz}F_P(z)}{F_P(u)},\qquad
Q_A(I_z H)=a_zQ^{uz,T_z}(H)
\tag{R1}
\]
for total-current tests \(H\). Every partition sum in this identity belongs to the same \(\Gamma\). It is not an identity for arbitrary colored tests.

The source-multiplicity identity has the precise form
\[
\sum_{p\in P}G_{xp}g_{P\setminus\{p\}}
=F_P(x)\Omega_P(x),\qquad 1\le\Omega_P(x)\le k.
\tag{R2}
\]
Indeed the root component under \(Q^{xP,\varnothing}\) contains an odd nonzero number of ports, and summing the individual switching identities gives its expected number. After exhaustion, the ratio of the spin expressions supplies the same bounds without requiring a new global connection-law limit.

The correction in OD AD8–AD13 is necessary and is retained correctly. Let
\[
e_z(v)=Q^{T_z,\varnothing}(v\leftrightarrow P,\ v\nleftrightarrow z).
\]
For \(v\ne z\), the root-excluded source argument gives
\[
e_z(v)\le\mathscr E_z(v)
:=\sum_{\{s,t\}\subset P}
\frac{G_{vs}G_{vt}g_{T_z\setminus\{s,t\}}}{F_P(z)}.
\tag{R3}
\]
At \(v=z\), both quantities are defined as zero. The two source-switching normalizers cancel to \(F_P(z)\). This denominator cannot be replaced by a convenient pair correlation.

Here is the closed-component check behind that correction. Record \(C_v=C\) under \(Q^{T_z,\varnothing}\), with \(z\notin C\). Its weight is
\[
\frac{\mathcal I_{T_z\cap C}(C)
Z_{T_z\setminus C}(\Gamma\setminus C)Z_\varnothing(\Gamma\setminus C)}
{Z_{T_z}(\Gamma)Z_\varnothing(\Gamma)}.
\tag{R4}
\]
The internal factor retains the actual sources in \(C\). Adding the second-color pair \(uz\) multiplies this record by \(G_{uz}^{\Gamma\setminus C}/G_{uz}^\Gamma\) if \(u\notin C\); the record becomes impossible if \(u\in C\). These ratios lie in \([0,1]\). Only records avoiding all ports as well as \(z\) can be compared to a two-vacuum record through GKS domain monotonicity. The remaining records have mass \(e_z(v)\).

Switching first at \(z\) consequently gives
\[
Q_A(I_zI_v)\le B(z,v)-a_zG_{zv}^2+a_ze_z(v),
\qquad
B(z,v)=
\frac{G_{uz}G_{zv}F_P(v)+G_{uv}G_{zv}F_P(z)}
{F_P(u)}.
\tag{R5}
\]
Exchanging \(z,v\), dropping the respective negative vacuum terms, and then taking the smaller correction yields the adopted inequality. For \(z=v\), \(B(z,z)=2a_z\), and the retained negative term in (R5) gives the exact value \(a_z\). Thus repeated markers do not require applying (R3) at an excluded endpoint.

This is the already proved own-unit correction, explicitly credited in OD. The peer contribution used here is its sharper source-count accounting and retention of susceptibility. Neither manuscript uses arbitrary source stochastic monotonicity or drops the source-bearing component class.

## 3. Explicit source counts, the all-ratio comparison, and FI4

The actual infinite state is the critical zero-field free nearest-neighbor state on \(\mathbb Z^3\). The distant-port scale is \(D\), distinct from the Gaussian width \(N\) used later. The hypotheses are \(u\in\Lambda_n\), \(P\cap\Lambda_D=\varnothing\), \(r\ge6n\), \(D\ge C_0M\), and \(C_\kappa MD^{-\kappa}\le\epsilon_0\), for fixed \(0<\kappa<1/3\).

The annuli are complete sets \(\mathcal A_j=\Lambda_{2R_j}\setminus\Lambda_{R_j}\), with \(r\le R_j\le M/2\), common regularity constants, and fixed geometric separation. These constants and \(\epsilon_0\) are independent of \(k\). This is an estimate for each such family; an abundance theorem is used only when choosing a growing family.

The two-point relative estimate transports the sum on the left of (R2) with one relative constant. Its combination with \(1\le\Omega\le k\) gives
\[
c/k\le F_P(x)/F_P(u)\le Ck
\quad(x\in\Lambda_M).
\tag{R6}
\]
This is exactly the stated range of FI2. It does not say that the odd-source ratio tends to one.

Put \(g_j=G(R_je_1)\), \(A_j=\sum_{\mathcal A_j}a_z\), and \(V_j=\sum_{\mathcal A_j}G_{uz}\). Regularity and (R6) give
\[
V_j\asymp R_j^3g_j,\quad
A_j\ge(c/k)V_j,\quad
|\mathcal A_j|/A_j\le Ck/g_j,\quad
g_j\ge c\chi_{R_j}/R_j^3.
\tag{R7}
\]
For \(j<\ell\), division of the two main terms in (R5) by \(a_za_v\) gives, respectively,
\[
\frac{G_{zv}}{G_{uv}}\frac{F_P(u)}{F_P(z)},
\qquad
\frac{G_{zv}}{G_{uz}}\frac{F_P(u)}{F_P(v)}.
\]
The first weighted average is \(d_j+O(kR_j/R_\ell)\), where \(d_j=V_j/A_j\). The second is bounded by \(Ck\,g_\ell/g_j\). Each estimate uses one source ratio. Fixed regularity and separation make both geometric errors summable over the later annuli.

On a single annulus one must sum before inserting a second pointwise ratio:
\[
\sum_{z,v\in\mathcal A_j}B(z,v)
=2\sum_{v\in\mathcal A_j}a_v
\sum_{z\in\mathcal A_j}\frac{G_{uz}}{G_{uv}}G_{zv}
\le CA_jR_j^3g_j.
\tag{R8}
\]
After division by \(A_j^2\), (R7) costs \(Ck\). This check includes the diagonal \(z=v\) and avoids an unnecessary \(k^2\).

GKS bounds each term in (R3) by the corresponding pair bridge \(G_{vs}G_{vt}/G_{st}\). Both ports are at distance at least \(D-M\) from the near markers. The already accepted critical bridge estimate therefore gives \(\mathscr E_v(z)\le C_\kappa\binom{k}{2}D^{-\kappa}\). Choosing the orientation \(a_v\mathscr E_v(z)\), with \(z\) on the inner annulus, bounds its normalized sum by
\[
C_\kappa k\binom{k}{2}D^{-\kappa}g_j^{-1}.
\tag{R9}
\]
The orientation matters: it charges the inner radius. At \(k=1\) this correction vanishes identically.

Theorem 5.6 of ADC gives one constant \(C/\beta_c\) for all \(M\ge R\ge1\). Consequently
\[
g_j^{-1}\le C R_j^3/\chi_{R_j}
\le C R_jM^2/\chi_M.
\tag{R10}
\]
No repeated application across dyadic scales is used. If \(q>1\) is a fixed separation factor, \(R_j\le CMq^{-(L-j)}\), so
\[
\sum_j[1+(L-j)]g_j^{-1}
\le C\frac{M^3}{\chi_M}
\sum_{h\ge0}(1+h)q^{-h}
\le C\frac{M^3}{\chi_M}.
\tag{R11}
\]
This remains valid at \(L=1\).

For completeness, the displayed Fourier proof requires its normalization, not a literal use of the rendered ADC (5.35). At \(\beta<\beta_c\), set
\[
\mathcal J_s=\int_{[-\pi,\pi]^d}
e^{-s^2|p|^2/4}\widehat G_\beta(p)\,dp,
\qquad
\widetilde\chi_s=\sum_xe^{-|x|^2/s^2}G_\beta(x).
\]
Poisson summation retains the factor \(s^d\) and gives \(\widetilde\chi_s\asymp s^d\mathcal J_s\) for \(s\ge1\). The periodized Gaussian is comparable to its principal term on the Brillouin cube: the finitely many possible closest images cost a fixed factor and the remaining images form a uniformly summable tail. No comparison between different Gaussian exponents is being asserted.

For \(\lambda=L/\ell\), restrict to \(|p|_\infty\le c_d/\lambda\), where \(c_d\le\pi/(2d)\). This loses only a fixed factor. Indeed, for each fixed choice of the other coordinates, evenness and coordinate monotonicity of the nonnegative \(\widehat G_\beta\) put its outer values below the value at \(a=c_d/\lambda\) and its inner values above that value. The inner fraction of Gaussian mass has a uniform positive lower bound because \(La=c_d\ell\ge c_d\). Apply this comparison successively in all coordinates.

On the subregion where \(|p_1|=\|p\|_\infty\), put \(q=\lambda p\). Then \(\|q\|_1\le\pi/2\), and both axis comparisons stay inside Corollary 5.5's domain. Positivity of the spectral representation and the monotonicity of \(k^2\widehat G_\beta(ke_1)\) yield
\[
\widehat G_\beta(p)
\le\widehat G_\beta(\|p\|_\infty e_1)
\le(d\lambda)^2\widehat G_\beta(\|q\|_1e_1)
\le(d\lambda)^2\bigl(\widehat G_\beta(q)+C/\beta\bigr).
\]
Coordinate symmetry covers the remaining dominant-coordinate regions. The change of variables and the Gaussian additive integral now give
\[
\mathcal J_L\le C\lambda^{2-d}
\bigl(\mathcal J_\ell+\beta^{-1}\ell^{-d}\bigr),
\qquad
\widetilde\chi_L\le C\lambda^2
\bigl(\widetilde\chi_\ell+\beta^{-1}\bigr).
\]
The Gaussian additive integral is \(O(\ell^{-d})\); \(\widetilde\chi_\ell\ge1\) absorbs it at fixed \(\beta\). MMS compares the smeared and box sums. Subcritical approximation passes the finite sums to criticality. This verifies the all-ratio statement used in (R10), without comparing different Gaussian exponents pointwise or leaving the allowed frequency domain.

With the finite coefficients of (R1), \(E U^\Gamma=1\) exactly. The separated leading terms total \(L(L-1)\), the main errors total \(CkL\), and (R9)–(R11) bound the source correction. Subtracting the squared mean leaves
\[
\limsup_\Gamma\operatorname{Var}U^\Gamma
\le
\frac2{L^2}\sum_{j<L}(L-j)(d_j-1)_+
+\frac{Ck}{L}
+C_\kappa k\binom{k}{2}
\frac{M^3D^{-\kappa}}{\chi_ML^2}.
\tag{R12}
\]
The signed weighted sum can be retained before taking positive parts. Its possible negative values do not supply the upper bound on positive deficits that is missing elsewhere.

All regularity estimates are applied to the critical spin-coefficient limits of the finite bound. No finite free box is asserted to possess the infinite-volume regularity constants. The already adopted strict all-scale result \(\chi_M/M^{4/3}\to\infty\) implies \(M^3/\chi_M=o(M^{5/3})\). It improves the last term of (R12); it does not control \(d_j-1\). The original unit's susceptibility theorem retains its attribution through [susceptibility-tangent-budget.md](susceptibility-tangent-budget.md).

## 4. Local common measure, critical passage, and the three-port combination

Let \(S=\Lambda_n\). For a fixed labeled total \(N=n_1+n_2\), let \(\mathcal E_z^S\) mean that \(N\) admits a \(T_z\)-subcurrent outside \(E(S)\). Choose that strand subset from \(N\) alone. Its color flip is an involution between \((A,\varnothing)\) and \((uz,T_z)\), preserving both ordinary inner count arrays and the entire total. Since the complementary subcurrent has boundary \(uz\), \(\mathcal E_z^S\subset I_z\).

Writing \(w_z=a_z/(LA_j)\) on \(\mathcal A_j\), the probability measures \(UQ_A\) and \(\lambda=\sum_z w_zQ^{uz,T_z}\) share
\[
\zeta=\sum_{j,z\in\mathcal A_j}
\frac{Q_A(\mathbf1_{\mathcal E_z^S}\,\cdot)}{LA_j}
=\sum_z w_zQ^{uz,T_z}
(\mathbf1_{\mathcal E_z^S}\,\cdot).
\tag{R13}
\]
Their common missing mass is \(\rho=1-\zeta(1)\). Independence is used only after projection onto an unconditioned first-color local marginal. With total variation defined as the supremum over tests in \([0,1]\),
\[
\operatorname{TV}\left(\mu_A|_{E(S)},
\sum_z w_z\mu_{uz}|_{E(S)}\right)
\le\tfrac12\sqrt{\operatorname{Var}U}+\rho.
\tag{R14}
\]
The coefficient \(1/2\) follows from \(E(U-1)=0\) and the variance bound \(1/4\) for a test in \([0,1]\).

All second-color source components avoiding \(S\) is a sufficient condition for feasibility. First entry into \(S\) reduces its complement to inner-boundary hits. In the all-source hit bound, pairs \(\{z,p\}\) have coefficients summing to \(\Omega_P(z)\le k\), and bridge cost \(C/r\). Each of the \(\binom{k}{2}\) port pairs has coefficient at most one and bridge cost \(C_\kappa D^{-\kappa}\). Thus
\[
\limsup_\Gamma\rho^\Gamma
\le C_\kappa\left[k\,n^2/r+
\binom{k}{2}n^2D^{-\kappa}\right].
\tag{R15}
\]
An auxiliary vacuum used to bound an individual source-component hit is not added to the total in (R13), to \(U\), or to the observed port record.

For a fixed finite observation edge set, conditional on its parity vector \(\eta\), complete counts have the source-independent kernel
\[
\prod_e
\frac{J_e^{n_e}/n_e!}{s_{\eta_e}(J_e)}
\mathbf1_{\{n_e\bmod2=\eta_e\}},
\qquad s_0=\cosh,\quad s_1=\sinh.
\tag{R16}
\]
Different parity vectors have disjoint supports. Local full-count TV therefore equals parity TV for these common kernels. This justifies the finite-volume passage in (R14) through finite local data and spin upper bounds; it does not require convergence of every global connection event.

Combining (R12), (R14), (R15), and the fixed-family pair-IIC comparison gives exactly FI5, including \(\sqrt{k\binom{k}{2}}\), the factor \(L^{-1}\), and the separate \(\eta_1(n,\lfloor r/2\rfloor)\). The latter retains its own geometry and source scale. It cannot be assigned a quantitative value under incompatible window hypotheses.

For three ports, the own-unit annealed proof supplies the additional input. If \(P=\{p,a,b\}\), \(B\) is connected, avoids \(P\), and contains the root and all markers under consideration, then, for \(x\in B\),
\[
K_B(x,p)=E_{Q^{\varnothing,ab}}
\left[\mathbf1_{\{C_a\cap B=\varnothing\}}
G_{xp}^{\Gamma\setminus C_a}\right]
=G_{xp}H_{x;p}(B),
\]
where \(H_{x;p}(B)=Q^{xp,ab}(C_a\cap B=\varnothing)\); deleted endpoints contribute zero. Complete component records, with their original partitions, give
\[
\tau_j(B)=2\sum_{p\in P}\omega_p
\left[H_{u;p}(B)-
\sum_{z\in\mathcal A_j}\lambda_{j,z}r_{z,p}H_{z;p}(B)\right],
\quad
\sum_p\omega_p=\Omega_u\le3.
\tag{R17}
\]
Here \(\omega_p=G_{up}g_{P\setminus\{p\}}/F_P(u)\), \(\lambda_{j,z}=G_{uz}/V_j\), and \(r_{z,p}=G_{zp}/G_{up}\). The factor two counts the two ports in each nonroot source-bearing component. The formula has no random-hole relative denominator.

For fixed spectator current \(\mu_{ab}\), the event avoiding \(B\) depends only on the pair current outside \(E(B)\), including crossing edges. Integration over that spectator is a Markov kernel. Hence \(|H_{u;p}(B)-H_{z;p}(B)|\le e_j\), with the actual single-current exterior TV in FI6. The pair-relative bound gives \(|r_{z,p}-1|\le C_\kappa MD^{-\kappa}\).

The ordinary critical passage precedes this use of exterior TV. Fix ports, markers, and buffer first. The relevant fixed-source total components are finite almost surely; finite component records are cylinder events, and their countable limiting masses sum to one. Keeping finitely many such records and then sending the omitted mass to zero passes the bounded deleted correlations and avoidance probabilities. This does not assert an upper bound on a limsup of finite-volume exterior TVs by the infinite-volume TV.

The deleted-domain recursion with its bad-record estimate now gives FI6:
\[
\mathcal D_P\le C_\kappa
\left[\sum_{j<L}\frac{2(L-j)}{L^2}e_j
+MD^{-\kappa}
+\sum_{j<L}\frac{2(L-j)}{L^2}
s_j^2(D-s_j)^{-\kappa}\right].
\tag{R18}
\]
The buffers satisfy \(2R_j<s_j\le D/2\). This is the three-port statement, not a proof for arbitrary odd \(k\). Applying \(\sqrt{x+y+z}\le\sqrt x+\sqrt y+\sqrt z\) to (R18) inside FI5 produces every term of FI7. The susceptibility refinement affects only the source-bearing variance correction. The buffer-area term and the exterior error remain.

In particular, the existing quadratic exterior comparison still retains \(\rho_H(s)/g_*(H)\), under its additional nested-window assumptions. The improved internal pair-IIC theorem, and later the complete Taylor internal theorem, do not bound this exterior quantity. This is the exact practical limit of the fixed-three-port adoption.

## 5. Complete Taylor weights and the distinct ghost normalization

For each fixed real \(N\), the normalization is the original full variance \(V_N\), with \(Y_N=V_N^{-1/2}w_N\cdot\sigma\) and \(E Y_N^2=1\). The odd ordered occurrence list has probability
\[
q(m,\boldsymbol p)=
\frac{z^m\prod_i f_N(p_i)\,
g_{\{u\}\triangle P(\boldsymbol p)}}
{m!\,H_{N,u}(z)},\qquad
H_{N,u}(z)=E[\sigma_u\sinh(zY_N)].
\tag{R19}
\]
The parity set \(P(\boldsymbol p)\) alone takes symmetric difference. The number \(m\), repeated occurrences, and \(m!\) remain in the measure. Given the list, the ordinary first current has exactly the displayed parity source; an attached ordinary vacuum is independent.

The good event used to average FI5 requires every occurrence to be distant. Cancellation of two nearby occurrences in the parity set does not make that list good. On a good list its parity set is nonempty odd, avoids \(u\), and has size \(k\le m\). The subprobability average \(\overline{\mathcal D}\) in FI8 is correctly not divided by the good-event probability.

Marked pairing gives
\[
E[\sigma_uY_N^{2j+1}]
\le(2j+1)!!\,\ell_u,\qquad
\ell_u=(Gf_N)(u),\quad H_{N,u}(z)\ge z\ell_u.
\]
Consequently \(q(m=2j+1)\le(z^2/2)^j/j!\). Its right side sums to \(e^{z^2/2}\), not to one. It nevertheless bounds every polynomial moment of \(m\), uniformly on \(0<z\le Z\). Since \(\mathcal D_P\le Ck\), Cauchy–Schwarz gives
\[
\sum_{\rm good}q\sqrt{\mathcal D_P}
\le\sqrt{q({\rm good})\,\overline{\mathcal D}}
\le\sqrt{\overline{\mathcal D}}.
\]
This checks the full, untruncated averaging of all source-count factors in FI5. It leaves the averaged positive deficit. There is no interchange of a reciprocal with an average.

TG instead performs the entire source summation before constructing its annular variable. On the augmented finite graph with ghost couplings \(h_y=zf_N(y)\), the raw partitions are
\[
\frac{Z_\varnothing^h}{Z_\varnothing}=\mathcal M,\qquad
\frac{Z_{ug}^h}{Z_\varnothing}=H_u,\qquad
\frac{Z_{uv}^h}{Z_\varnothing}=C_{uv},
\quad
\mathcal M=E\cosh(zY_N),\quad
C_{uv}=E[\sigma_u\sigma_v\cosh(zY_N)].
\tag{R20}
\]
In the finite version of (R20), the expectations use that same finite volume and source cutoff; the already chosen full \(V_N^{-1/2}\) remains in \(f_N\). The same symbols denote the subsequent limits. The multinomial factor \(m!/\prod_y j_y!\) converts ghost edge counts into ordered occurrences. The first ordinary marginal of \(\mu_{ug}^h\) is exactly (R19) with the corresponding finite source list; after passage it is the full law in (R19). No additional ghost-spin factor two is present. Its annular one-hit coefficient is \(a_v^h=G_{uv}^hH_v/H_u\), not an average of the fixed-list reciprocals in \(d_j\).

I checked the field-removal normalization as follows. Compare \(P_h=\mu_A^h\otimes\mu_\varnothing\) with \(Q_h=\mu_A\otimes\mu_\varnothing^h\), interpreting the ordinary currents as having zero ghost counts. A canonical Eulerian strand subset, outside ordinary \(E(S)\) and containing every ghost strand, swaps these two zero-ghost constraints. It preserves both ordinary inner count arrays and the augmented total. The raw identity has coefficient
\[
\alpha_A=
\frac{Z_AZ_\varnothing^h}{Z_A^hZ_\varnothing}
=\frac{g_A}{G_A^h}\le1.
\tag{R21}
\]
The common mass is \(\alpha_AQ_h(\mathcal E)\), and the first-local comparison costs \(1-\alpha_A+\alpha_A\delta_{\rm ghost}\). It is not a comparison with coefficient \(Z_A/Z_A^h\) alone.

The rejection includes both kinds of entry. The final bounds below use the bulk spin estimates after the volume and source-cutoff limits described below:
\[
\delta_{\rm ghost}
\le\sum_{\partial S}m_y^2+\sum_{y\in S}zf_N(y)m_y
\le C_Z\bigl[n^2\varrho_N+n^3/N^3\bigr],
\qquad \varrho_N=\chi_N/N^3.
\tag{R22}
\]
The second term is direct ghost entry and cannot be covered by ordinary boundary crossing. In the annular branch with second source \(vg\), the precise decrement is
\[
E_{\mu_{vg}^h}n_{gy}
=zf_N(y)\frac{Z_{vy}^h}{Z_{vg}^h}
=zf_N(y)\frac{\mathcal M\,G_{vy}^h}{H_v}.
\tag{R23}
\]
This retains the sourced denominator. Together with ordinary first entry it gives the rejection terms \(n^2/r+n^2\varrho_N+n^3/(r\chi_N)+n^3/N^3\) used in TG.

The Gaussian profile and marked bounds give
\[
0\le G_{uv}^h-G_{uv}\le z^2\ell_u\ell_v,\qquad
\sup\ell_u\le C\sqrt{\chi_N/N^3},\qquad
|\log(H_v/H_u)|\le C_{A,Z}|u-v|/N
\]
in the stated macroscopic root range and near-marker geometry. The \(z\) in the lower bound for \(H\) is canceled with its matching numerator; the conclusion is uniform for \(0<z\le Z\). The profile is not inferred from a fixed-source pointwise odd-correlation ratio.

At an ordinary regular scale \(R\le M<N\), the same all-ratio comparison gives
\[
\frac{\varrho_N}{g_R}
\le C\frac{\chi_N}{N^3}\frac{R^3}{\chi_R}
\le CR/N.
\tag{R24}
\]
This is FI9. It is a relative estimate on the actual field perturbation, not the distant fixed-port correction \(D^{-\kappa}\). Ordinary regular annuli are used; the augmented graph is not declared translation invariant or regular.

The augmented endpoint pair \(ug\) admits the ordinary pair two-hit bound, with no extra port–port correction. Its coefficients are finite-law coefficients with exact mean one. After normalization the same-annulus contribution is bounded by a constant, and the separated main term is \(1\) plus a summable regular-scale error and \(O(M/N)\). Thus the variance costs \(C[L^{-1}+M/N]\). Field removal, rejection, and the ordinary annular-mixture-to-IIC comparison give FI10. That last comparison uses the same fixed annular mixture and the pair source sent to infinity; it does not require treating every near marker \(v\) as individually farther than a growing pair-IIC threshold.

The limit order is essential. First fix \(N,z,u,S\), the finite annular family, and the ghost-source cutoff. Exhaust ordinary free boxes with each box's own coefficients. Then remove the source cutoff, keeping the original \(V_N^{-1/2}\), before taking large \(N\). Pure spin upper bounds and the local kernel (R16) justify the passage of complete counts. The full Gaussian profile is not silently assigned to every truncated source. Fixed-\(N\) summability of \(f_N\) also gives pointwise ordered-list convergence with total mass one, hence list TV convergence. An infinite ghost-component limit is not needed.

For \(n\le N^\delta\), choose \(r\asymp N^\alpha\), \(M\asymp N^\beta\), with \(2\delta<\alpha\), \(\gamma\alpha<\beta<1\), and \(\gamma>3/2\). These choices exist for every fixed \(\delta<1/3\). They give \(n^2/r\to0\), \(M/N\to0\), and \(L\ge c\log N\), uniformly for the allowed real widths and positive tilts. The endpoint is excluded. This verifies the claimed logarithmic local rate in its own source law.

At any finite \(N\), the event consisting of the single occurrence \(p_1=u\) has positive mass in (R19) and leaves an empty ordinary source set. Its local root parity is even, whereas the rooted IIC parity is odd. Thus the unconditioned law need not be absolutely continuous with respect to the IIC on a local star. The integration correctly declines to transfer the peer's separate density, \(\chi^2\), or entropy conclusions from its far-conditioned or repaired laws to this unconditioned law.

## 6. The exact edge response and the joint-law remainder

For the ordinary edge \(e=\{u,w\}\), put \(t=\tanh\beta_c\) and \(\xi_e=t^{1-2(n_e\bmod2)}-1\). Summing its even and odd count kernels toggles the boundary by \(\{u,w\}\), so for any even finite source set, including collisions and the empty set,
\[
E_{\mu_A}(1+\xi_e)=g_{A\triangle\{u,w\}}/g_A.
\tag{R25}
\]
Multiplying by (R19) cancels \(g_A\) before summation and leaves the numerator \(H_{N,w}(z)\). This proves FI11 for all ordered lists, including occurrences at either endpoint and arbitrary repetitions.

The rooted IIC has \(E\xi_e=0\), and the score oscillation is \(t^{-1}-t\). A local TV estimate therefore controls its unscaled mean. The directly proved \(H\)-profile is stronger for this particular observable: it gives an \(O(N^{-1})\) mean and consequently an \(O(1)\) bound after multiplication by \(N\). It does not give little-o of \(N^{-1}\) or a vanishing \(N\)-multiplied response. The final author wording makes precisely this distinction.

For FI12 retain the original finite two-color law \(Q_A\), the weights \(w_z\), and the common observation in (R13). Let \(F\) be first-color local and \(|F|\le a\); let \(J\) be an original-total statistic with \(|J|\le b\). Centering \(F\) at a common IIC reference helps subsequent comparisons but is not needed for the following algebra. The two residual measures have mass \(\rho\), so
\[
E_Q(UFJ)=\sum_z w_zE_{\gamma_z}(FJ)+R,\qquad
|R|\le2ab\rho.
\]
Using \(EU=1\) and expanding the branch expectations gives exactly
\[
E_Q(FJ)
=\sum_z w_z\operatorname{Cov}_{\gamma_z}(F,J)
+\sum_z w_z\mu_{uz}(F)E_{\gamma_z}J
-\operatorname{Cov}_Q(U,FJ)+R.
\tag{R26}
\]
The sign before the last covariance is negative, and no source-density factor has been omitted. Even under a product branch, \(J\) reads the first color as well as the second; the first covariance need not vanish.

The ghost switch in §5 preserves its augmented total per edge, while it can alter the ghost counts assigned to each color. In particular it can change the first-color ghost occurrence record. It therefore does not automatically preserve the selected-occurrence or selected-surplus statistic attached to another normalization. Complete summation, a fixed-source conditioning, and the original-total joint statistic are distinct operations.

The already proved weak-star Ward subsequence for the bounded four-point/Wick quotient has the signed distributional limit
\[
-\int_{\operatorname{Conf}_4}\Theta
\sum_i\operatorname{div}_{x_i}(Fv(x_i)).
\]
Nothing in (R25) or (R26) identifies this expression with zero for special-conformal \(v\). The fixed-source response also retains its separate two-point geometric term. Local marginal convergence, even with the exact source score, does not dispose of these signed first-order terms.

## 7. The Green localization calculation has the stated direction

GF concerns a fixed finite positive mass measure, with the same full-space variance \(D_*=\int C_m(0,0)\mu(dm)\) normalizing the full and localized kernels. The walk has unit rate to each of six neighbors. For its first exit time \(\tau_{\Lambda_s}\), the cut flux of the killed massive kernel is exactly \(E_0e^{-m^2\tau_{\Lambda_s}}\).

The walk second moment is \(E|X_t|^2=6t\). The exit estimate gives
\[
E_0e^{-m^2\tau_{\Lambda_s}}
\le\min\{1,6/(m^2s^2)\},
\]
with the bound by one at \(m=0\). Jensen gives the Gaussian mass bound
\[
H_m(s)\ge\frac1{m^2+3/(2s^2)}.
\]
Since \((x+3/2)\min(1,6/x)\le15/2\), integration against the same positive measure and division by the same \(D_*\) yield the flux bound \((15/2)H_*(s)/s^2\).

Actual critical free-box Ising has \(t_c\sum_{\partial_E S}G_{\rm I}^S(0,u)\ge1\). If a comparison to this specified killed-kernel family holds on the boundary with factor \(A_s\), the preceding upper bound forces
\[
A_s\ge\frac{2s^2}{15t_cH_*(s)}.
\tag{R27}
\]
Thus FI13 is a lower bound on the cost of that comparison. It is not an upper bound on the actual Ising flux. The mass-mixture covariance has not been identified with \(G_{\rm I}\), and its \(H_*\) is not substituted for \(\chi_s\). Positivity, the fixed measure, the fixed normalization, and the stated localization are all used; the result is not a prohibition of every electrical-network or Green-function method.

This direction agrees with the earlier complete GF/GR/dependency audit. It supplies neither the growing exterior source-tail estimate in (R18) nor a signed Ward cancellation.

## 8. The actual amplitude record and the bounded radial primitive

AR's quantities are the actual critical Gaussian sums
\[
H_N=\sum_xG(x)e^{-|x|^2/(4N^2)},\qquad
K_N=\sum_x\frac{G(x)e^{-|x|^2/(4N^2)}}{\sqrt{1+|x|^2}},
\qquad I_N=NK_N/H_N,
\]
not the synthetic \(H_*\) of §7. Its adopted radius-memory input is \(H_N^2(1+I_N)\ge cN^3\), with a positive exact representation
\[
I_N=\frac1{\sqrt\pi}\int_0^1
\frac{H_{uN}}{H_N}
\frac{\exp[-(u^{-2}-1)/(4N^2)]}
{u^2\sqrt{1-u^2}}\,du.
\tag{R28}
\]
The substitution follows from the gamma integral for \((1+|x|^2)^{-1/2}\); its positivity permits Tonelli. The critical lower-bound input retains its prior Duminil-Copin–Panis attribution. This review verifies the record deduction from that input, rather than claiming a fresh complete proof of the external critical theorem.

For \(a>1\), let \(D=D_a(N)=N^a\max_{1\le R\le N}(H_R/R^a)/H_N\ge1\). Positivity and continuity make the compact maximum attained. On \(uN\ge1\), both monotonicity and the attained record imply
\[
H_{uN}/H_N\le\min\{1,Du^a\}.
\]
On \(u\le1/2\) the integral is bounded by a fixed multiple of
\[
\int_0^\infty\min\{1,Du^a\}u^{-2}\,du
=\frac{a}{a-1}D^{1/a};
\]
the two parts meet at \(u=D^{-1/a}\). On \([1/2,1]\), the remaining singularity is integrable and costs a constant, absorbed by \(D^{1/a}\).

For \(uN<1\), set \(R=uN\) and retain the exponential. The contribution is at most \(CNH_1/H_N\), because \(R^{-2}e^{-1/(4R^2)}\) is integrable on \((0,1)\). The record includes \(R=1\), so
\[
D^{1/a}\ge N(H_1/H_N)^{1/a}\ge NH_1/H_N.
\]
Thus no ultraviolet head is discarded. This proves \(I_N\le C_aD_a(N)^{1/a}\) for all sufficiently large real \(N\).

Combining this upper bound with the lower radius-memory constraint gives
\[
D_a(N)\ge c_aN^{3a}/H_N^{2a},\qquad
H_N^{2a-1}\max_{1\le R\le N}H_R/R^a
\ge c_aN^{2a}.
\tag{R29}
\]
The exponent \(a\) here is a fixed record parameter, unrelated to a lattice mesh. At \(a=3/2\), (R29) is exactly FI14: \(y_N^2\max_{R\le N}y_R\ge c\).

For the coupled logarithmic exponents, the infrared upper bound and the established lower estimate imply \(1<\alpha_-\le\alpha_+\le2\). For any fixed \(a>\alpha_+\), the compact initial interval and the eventual limsup bound make \(\sup_{R\ge1}H_R/R^a\) finite. Equation (R29) then gives \(\alpha_-\ge2a/(2a-1)\). Letting \(a\downarrow\alpha_+\) yields \(2/\alpha_-+1/\alpha_+\le2\). This does not assume existence of an exponent or regular variation. The record bound gives no upper bound on the past maximum and no Cauchy property for a centered primitive.

FI15 concerns a different scalar, the original variance-one \(Y_N\). Let \(\ell_x=(Gf_N)(x)\), \(\mu_N(x)=f_N(x)\ell_x\), \(q_N(x)=|x|^2/N^2\), and \(k_N=E_{\mu_N}q_N\). Variance one makes \(\mu_N\) a probability. With \(\rho_x=m_x/(z\ell_x)\), the identities \(\partial_{\log N}f_N=(q_N-k_N)f_N\) and \(m_x=z\ell_x\rho_x\) give
\[
\partial_{\log N}\log\mathcal M_N(z)
=z^2\operatorname{Cov}_{\mu_N}(q_N,\rho).
\tag{R30}
\]
The response in the integration is its negative. The complete positive even Taylor series gives \(\mathcal M_N(z)\ge1+z^2/2\), and Gaussian domination gives \(\mathcal M_N(z)\le e^{z^2/2}\). Hence, for every finite \(T_1\le T_2\),
\[
\left|\int_{T_1}^{T_2}\mathcal R_{e^t}(z)\,dt\right|
=|\log\mathcal M_{e^{T_1}}(z)-\log\mathcal M_{e^{T_2}}(z)|
\le z^2/2-\log(1+z^2/2)\le z^4/8.
\tag{R31}
\]
The last inequality follows by integrating \(x/(1+x)\le x\). It is the length of one common interval containing both log moments, so no extra factor two is needed. The summable Gaussian source and its derivatives justify differentiation on each compact positive-width interval.

For fixed nonzero \(z\), the right side of (R31) is independent of the late starting time and does not approach zero with \(T_1\). This is a bounded signed primitive, not a proof of the late-interval Cauchy criterion in PR31. Its \(O(z^4)\) behavior as \(z\to0\) is a different limit and cannot replace that criterion. Nor does it prove convergence of the pure-power variance primitive, the full spin field, or its conformal response.

## 9. Disposition

All FI1–FI15 formulas are accepted under the written hypotheses and normalizations. The adopted new fixed-port information is the explicit \(k\) dependence and \(M^3/\chi_M\) correction, together with their faithful composition with the existing three-port exterior budget. The complete Taylor theorem is also a valid local statement for its exact normalized source mixture, including the prescribed order of finite-volume and source-cutoff limits.

The remaining mathematical requirements have not disappeared: fixed-three-port growing exterior comparison or a direct signed estimate; control of the original joint source/total statistic when it is needed; vanishing of the actual special-conformal Ward distribution; and identification with the same full-limit non-Gaussian field in the original problem. The Green localization and amplitude record impose useful restrictions with the stated directions. FI15 supplies the stated finite-interval bound. None is adopted as a substitute for those unresolved requirements.

Only this new review file was written. The integration author, peer files, earlier proofs and reviews, and indices were left unchanged. The calculations above were checked analytically. No mathematical executable, graph enumeration, current truncation, or simulation was run; byte counts and hashes are file-identity checks only.
