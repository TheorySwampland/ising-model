> Publication status — Ising 3.3.3 batch 126: adopted after one complete independent root review, with attribution A1 resolved and zero mathematical or unresolved findings. The frozen v2 manuscript below retains its historical pre-verdict language verbatim. The immutable v1/v2 pairs and final review are archived with the source ledger.

# Selected original Gaussian source scales with a positive initial overlap margin

SIE-v2, an attribution-only successor to frozen SIE-v1. Sole proof author: /root/tgt_independent_review, unit 3.3.3. All formulas and Sections 1–9 are unchanged. The original SIE-v1 pair and its chronology remain immutable; root's complete independent review is in progress and no final verdict is claimed here. The mathematical source cutoff remains the actually bound commit bc175f5bff3d515466877fba44e8a886c1953bf3 and complete tree 48bce3fcb3eada0b64919cea5801f3bddf3645aa. The companion source-and-freeze metadata records the exact attribution patch, its inverse, the completed post-v1 source reads, and roles.

## 1. Actual law and result

Throughout, \(\mu\) is the prescribed infinite-volume free-box, zero-field, nearest-neighbor ferromagnetic Ising state on \(\mathbb Z^3\) at its fixed critical inverse temperature. All expectations of spins below use this same state. Write
\[
 G(z)=E_\mu[\sigma_0\sigma_z],\quad G_{ab}=G(b-a),\quad
 g_4(a,b,x,y)=E_\mu[\sigma_a\sigma_b\sigma_x\sigma_y].
\]
The four entries \(a,b,x,y\) are ordered physical labels; they are not a set of distinct vertices. In particular, \(G_{aa}=1\) and repeated spin factors cancel inside their actual moment. No collision is removed from the initial law.

For every real \(R\ge1\), retain the original full Gaussian source and its exact variance:
\[
 w_R(z)=\exp[-|z|_2^2/(2R^2)],\qquad M_f=\sum_zf(z)\sigma_z,\qquad
 V_f=E_\mu M_f^2,\qquad V_R=V_{w_R}.
 \tag{SIE1}
\]
Every source used in the proof belongs to \(\ell^1\). Define
\[
 \begin{split}
 \pi_R(a,b)&=\frac{w_R(a)w_R(b)G_{ab}}{V_R},&
 P_{U,R}&=\pi_R\otimes\pi_R,\\
 \xi_R(a,b,x,y)&=\frac{g_4(a,b,x,y)}{G_{ab}G_{xy}},&
 \Gamma_R&=\xi_RP_{U,R},\\
 c_R&=\Gamma_R(1)=\frac{E_\mu M_{w_R}^4}{V_R^2}
       =3-2\delta_R,& Q_{0,R}&=\Gamma_R/c_R .
 \end{split}
 \tag{SIE2}
\]
All two-point denominators are strictly positive: retaining a finite nearest-neighbor path and using ferromagnetic monotonicity gives \(G_{ab}\ge(\tanh\beta_c)^{|a-b|_1}>0\). GKS2 and Lebowitz give \(1\le\xi_R\), \(1\le c_R\le3\). The quantity addressed here is exactly
\[
 B_R=E_{P_{U,R}}\min\{c_R-1,\xi_R-1\}.
 \tag{SIE3}
\]
This is the initial overlap margin of [TV], not a bubble diagram or a new normalization of a fourth cumulant.

**Theorem SIE.** There exist fixed constants \(\kappa,b,d>0\), \(K_\xi\ge2\), \(0<\theta<u<1\), and \(R_0<\infty\), depending only on the fixed actual model and Gaussian convention, with the following properties.

First,
\[
 c_R-1=\frac{\operatorname{Var}_\mu(M_{w_R}^2)}{V_R^2}\ge\kappa
 \qquad\text{for every real }R\ge2.
 \tag{SIE4}
\]
Second, take exactly the already established record-scale set \(\mathscr E=\mathcal E_{1/2}\) of [SD], restated in SIE24 below. It is determined by the actual two-point function and satisfies
\[
 \liminf_{T\to\infty}\frac1{\log T}
       \int_1^T\mathbf1_{\mathscr E}(R)\frac{dR}{R}\ge\frac15 .
 \tag{SIE5}
\]
For every real \(R\in\mathscr E\cap[R_0,\infty)\), let
\[
 \Omega_R=\left\{(a,b,x,y)\in Q_{uR}(0)^4:
        \min_{i<j}|z_i-z_j|_\infty>\theta R\right\},
 \quad (z_1,z_2,z_3,z_4)=(a,b,x,y),
 \tag{SIE6}
\]
where \(Q_t(v)=\{z\in\mathbb Z^3:|z-v|_\infty\le t\}\) is a lattice cube with its literal real radius. Then
\[
 1\le\xi_R\le K_\xi\ \text{on }\Omega_R,\qquad
 E_{P_{U,R}}[(\xi_R-1)\mathbf1_{\Omega_R}]\ge d,\qquad B_R\ge b.
 \tag{SIE7}
\]
Consequently the original initial probabilities satisfy
\[
 1-\operatorname{TV}(Q_{0,R},P_{U,R})
   =\frac{1+B_R}{c_R}\ge\frac{1+b}{c_R}
 \qquad(R\in\mathscr E,\ R\ge R_0).
 \tag{SIE8}
\]
The equality is the prior [TV, TV4]; the new conclusion is a fixed positive margin on an actual, unconditionally constructed set of real scales, without \(H\) or IP-H.

The intermediate SIE4 is a gap from fourth-moment ratio one. Since \(c_R=3-2\delta_R\), it gives \(\delta_R\le1-\kappa/2\). It supplies no positive lower bound for \(\delta_R\). None of SIE4--SIE8 asserts that any particular Gaussianizing sequence meets \(\mathscr E\), or that a Gaussianizing sequence exists.

## 2. Established inputs and what is new

The proof uses the following original-model inequalities, already recorded in the completely read sources [RA], [IM], [SL], and [SD]:
\[
 \begin{gathered}
 q(j):=G(je_1),\qquad q(j+1)\le q(j),\qquad
 q(|z|_1)\le G(z)\le q(|z|_\infty),\\
 \chi_t:=\sum_{z\in Q_t(0)}G(z)=\chi_{\lfloor t\rfloor},\qquad
 \chi_m\le C_{\rm IR}(m/n)^2\chi_n
       \quad(m\ge n\ge1\text{ integers}).
 \end{gathered}
 \tag{SIE9}
\]
The last inequality is the sliding-scale infrared bound, Aizenman--Duminil-Copin, Theorem 5.6, (5.24), for nearest-neighbor ferromagnetic models in \(d>2\), with the fixed factor \(1/\beta_c\) absorbed. It is [RA, (7)] and was also checked directly against its primary theorem statement. It is an actual-model theorem stronger than the separate absolute bounds on susceptibility. This manuscript does not claim to derive it merely from absolute susceptibility bounds and cubic doubling. The elementary selection below uses only the weaker established critical lower bound \(\chi_t\ge c t\), \(t\ge1\); no conjectural exponent is needed.

The spin inequalities used, with all label collisions included, are
\[
 \begin{split}
 C_{ab,xy}&:=g_4(a,b,x,y)-G_{ab}G_{xy}\ge0,\\
 g_4(a,b,x,y)&\le G_{ab}G_{xy}+G_{ax}G_{by}+G_{ay}G_{bx}.
 \end{split}
 \tag{SIE10}
\]
In particular \(E M_f^4\le3V_f^2\) for nonnegative \(f\). The nonnegativity of the tensor \(C\), rather than a pointwise ordering of signed magnetizations, will permit coefficient comparisons.

The selector \(\mathcal E_{1/2}\), its lower logarithmic density, and its susceptibility-ratio estimate are credited to [SD]. The initial overlap identity is credited to [TV]. The new work is the original quadratic-variance lower bound, its localization to a fixed small Gaussian core, and the proof that a positive amount of its original \(P_U\)-excess remains where \(\xi\) is bounded on those already available scales. No heat-bath, FK-configuration, response-selected-current, or normalized negative-fourth-cumulant law is imported.

## 3. Elementary source estimates with real-radius rounding

We give the needed consequences of SIE9 explicitly. For every integer \(n\ge1\) and every \(v\in\mathbb Z^3\),
\[
 \sum_{h\in Q_n(0)}G(v-h)\le6\chi_n .
 \tag{SIE11}
\]
Indeed \(G(z)\le q(|z|_\infty)\). Among any \((2n+1)^3\) distinct lattice sites, the sum of this nonincreasing radial majorant is largest on \(Q_n(0)\). Its shell of radius \(j\ge1\) has \(24j^2+2\) sites. The \(\ell^1\)-sphere of radius \(j\) has \(4j^2+2\) sites and is contained in \(Q_n(0)\) when \(j\le n\); on it \(G\ge q(j)\). Since \(24j^2+2\le6(4j^2+2)\), including the origin proves SIE11.

Retaining \(Q_{\lfloor n/3\rfloor}(0)\) in \(\chi_n\) gives
\[
 q(n)\le C\chi_n/n^3,\qquad
 \chi_m\le C(m/n)^3\chi_n\quad(m\ge n\ge1).
 \tag{SIE12}
\]
For the first bound, the retained cube has at least \(c n^3\) sites, including \(n=1,2\) after adjusting a fixed constant, and each correlation is at least \(q(n)\). For the second, split at \(n\) and use \(G(z)\le q(n)\) outside \(Q_n\), with at most \((2m+1)^3\) additional sites. When radii are real, using their floors and \(\lfloor t\rfloor\ge t/2\) for \(t\ge1\) changes only fixed constants.

Let
\[
 \Xi(R)=\sum_z e^{-|z|_2^2/(4R^2)}G(z),\qquad
 W_R=\sum_z w_R(z),\qquad F_R(a)=\sum_z w_R(z)G(a-z).
\]
There are fixed \(0<c<C<\infty\) such that for every real \(R\ge1\),
\[
 \begin{gathered}
 cR^3\le W_R\le CR^3,\qquad
 c\chi_R\le\Xi(R)\le C\chi_R,\qquad
 cR^3\Xi(R)\le V_R\le CR^3\Xi(R),\\
 \sup_a F_R(a)\le C\chi_R,\qquad
 \rho_R(a):=\sum_b\pi_R(a,b)
       =w_R(a)F_R(a)/V_R\le CR^{-3}w_R(a).
 \end{gathered}
 \tag{SIE13}
\]
Here and below fixed constants may be enlarged without depending on \(R\). For \(\Xi\), the inner cube gives \(\chi_R\le e^{3/4}\Xi(R)\). On successive shells of radii \(2^jR\), Gaussian decay and SIE12 give the reverse bound by a convergent sum of constants times \(2^{3j}e^{-4^{j-1}/4}\). The identical shell argument for \(F_R(a)\) uses SIE11 with a ceiling for the shell radius and is uniform in the translate \(a\). The one-dimensional Gaussian sums are uniformly between constant multiples of \(R\), even after a real shift. Completing the square gives
\[
 \sum_z w_R(z)w_R(z+h)
 =e^{-|h|_2^2/(4R^2)}
       \prod_{\ell=1}^3\sum_{k\in\mathbb Z}e^{-(k+h_\ell/2)^2/R^2}.
 \tag{SIE14}
\]
Tonelli proves the stated variance comparison. These are also [SD, SD11, SD14] and [IM]'s original Gaussian comparisons.

In particular, there are fixed constants \(1\le C_v<\infty\) and \(0<v_*\le1\) for which
\[
 V_{2s}\le C_vV_s,\quad V_{\sqrt2s}\le C_vV_s\quad(s\ge1),
 \qquad
 \frac{V_{aR}}{V_R}\ge v_*a^6
       \quad(0<a\le1,\ aR\ge1).
 \tag{SIE15}
\]
For the last estimate, use SIE13 and
\(\chi_{\lfloor R\rfloor}\le C(2/a)^3\chi_{\lfloor aR\rfloor}\) from SIE12. Thus \(v_*\) can be chosen independent of the fixed dilation \(a\). These are variance inequalities involving nonnegative covariance coefficients; no ordering of the corresponding signed random magnetizations is used.

## 4. An original quadratic-variance gap at every real scale

Fix real \(R\ge2\), put \(r=R/2\), and introduce two auxiliary probes in the same state,
\(X_h=M_{w_r(\,\cdot-h)}\), \(h\in\mathbb Z^3\).
Translation invariance gives \(E X_h^2=V_r\). Let
\(A_r(h)=E[X_0X_h]\ge0\).
For any integer \(n\ge1\), SIE11 and Tonelli give
\[
 \sum_{h\in Q_n(0)}A_r(h)\le6W_r^2\chi_n .
\]
Take \(n=\lceil Mr\rceil\), with a fixed \(M\ge1\) to be chosen. For \(k=\lfloor r\rfloor\ge r/2\), SIE9 and SIE13 imply
\[
 \frac1{|Q_n|V_r}\sum_{h\in Q_n}A_r(h)
 \le C\frac{r^3\chi_n}{n^3\chi_k}
 \le C C_{\rm IR}\frac{r^3}{n k^2}
 \le\frac{C_0}{M}.
 \tag{SIE16}
\]
The constant \(C_0\) is independent of \(M\) and \(R\). Fix \(M\) so that \(C_0/M\le1/2\). There exists \(h_R\in Q_{\lceil Mr\rceil}(0)\) with \(A_r(h_R)\le V_r/2\). For definiteness one may choose the first minimizer in lexicographic order on this finite cube. This is a deterministic existence choice from the actual covariance, not a sampled shift or a numerical computation.

Both narrower probes have coefficients controlled by the original source:
\[
 w_r(z)\le w_R(z),\qquad
 \frac{w_r(z-h_R)}{w_R(z)}
 \le\exp\!\left(\frac{2|h_R|_2^2}{3R^2}\right)
 \le A,\qquad A:=e^{(M+1)^2/2}.
 \tag{SIE17}
\]
The first upper bound follows by completing the square in \(z\). The second uses
\(|h_R|_\infty\le\lceil Mr\rceil\le(M+1)r\).
No translated finite-volume state is introduced.

Write \(D_R=\operatorname{Var}_\mu(M_{w_R}^2)\). By SIE10,
\[
 \operatorname{Cov}_\mu(X_0^2,X_{h_R}^2)\ge0,\qquad
 \operatorname{Var}_\mu(X_0X_{h_R})\le A^2D_R.
 \tag{SIE18}
\]
For the second comparison, expand the variance using the tensor \(C_{ab,xy}\ge0\). Each coefficient of \(X_0X_{h_R}\) is
\(w_r(a)w_r(b-h_R)\le A w_R(a)w_R(b)\).
The four-slot variance sum is therefore bounded by \(A^2D_R\). The first comparison is a second expansion of the same nonnegative tensor.

It follows that
\[
 A^2D_R\ge E[X_0^2X_{h_R}^2]-A_r(h_R)^2
       \ge V_r^2-A_r(h_R)^2
       \ge\tfrac34V_r^2.
 \tag{SIE19}
\]
By SIE15, \(V_r/V_R\ge v_*2^{-6}=:v_0>0\). Thus the fixed choice
\(\kappa=\min\{1,3v_0^2/(4A^2)\}>0\) proves SIE4 for every real \(R\ge2\).
The proof uses two auxiliary full sources to bound the variance of the original source; neither \(V_R\) nor \(P_{U,R}\) is changed.

## 5. Localizing positive excess inside a fixed small core

For real \(s\ge2\) and a fixed \(L\ge1\), put
\[
 f_{s,L}=w_s\mathbf1_{Q_{Ls}(0)},\qquad
 t_{s,L}=w_s-f_{s,L}.
\]
On the literal complement of this cube,
\(t_{s,L}\le e^{-L^2/4}w_{\sqrt2s}\). SIE15 and nonnegativity of \(G\) give
\[
 V_{t_{s,L}}\le C_v e^{-L^2/2}V_s,\qquad
 \varepsilon_L:=\sqrt{C_v}\,e^{-L^2/4}.
 \tag{SIE20}
\]
Set \(D(f)=\operatorname{Var}_\mu(M_f^2)\). Coefficient monotonicity in SIE10 gives \(0\le D(w_s)-D(f_{s,L})\).
Also \(V_{f_{s,L}}\le V_s\), so
\[
 \begin{split}
 D(w_s)-D(f_{s,L})
 &\le E M_{w_s}^4-E M_{f_{s,L}}^4\\
 &\le3V_s^2(4\varepsilon_L+6\varepsilon_L^2+
                          4\varepsilon_L^3+\varepsilon_L^4)
 \le45\varepsilon_LV_s^2
 \qquad(\varepsilon_L\le1).
 \end{split}
 \tag{SIE21}
\]
For completeness, write \(U=M_{f_{s,L}}\), \(T=M_{t_{s,L}}\), expand
\((U+T)^4-U^4\), and apply Hölder to each mixed expectation.
Lebowitz gives \(E U^4\le3V_s^2\) and
\(E T^4\le3\varepsilon_L^4V_s^2\); these yield the displayed coefficients. Subtracting \(V_s^2-V_{f_{s,L}}^2\ge0\) explains the first inequality. Thus no unproved sign of a random magnetization or of a mixed integrand is needed.

Fix \(L\ge1\) large enough that \(\varepsilon_L\le1\) and
\(45\varepsilon_L\le\kappa/2\). SIE4 at scale \(s\) now gives
\(D(f_{s,L})\ge(\kappa/2)V_s^2\).
For any fixed \(0<u<1\), take \(s=uR/L\), and require \(R\ge2L/u\).
Since \(s\le R\) and \(Ls=uR\),
\(f_{s,L}\le w_R\mathbf1_{Q_{uR}(0)}\).
A further coefficient comparison and SIE15 give
\[
 \frac{D(w_R\mathbf1_{Q_{uR}})}{V_R^2}
 \ge\frac{\kappa}{2}\left(\frac{V_s}{V_R}\right)^2
 \ge d_0(u):=\frac{\kappa}{2}v_*^2(u/L)^{12}>0 .
 \tag{SIE22}
\]
This is uniform on all real \(R\ge2L/u\). The constant \(u\) will be fixed below using the already available scale set. The exact initial-law interpretation is
\[
 E_{P_{U,R}}\!\left[(\xi_R-1)
       \mathbf1_{\{a,b,x,y\in Q_{uR}(0)\}}\right]
   =\frac{D(w_R\mathbf1_{Q_{uR}})}{V_R^2}
   \ge d_0(u).
 \tag{SIE23}
\]
Indeed the \(G_{ab}G_{xy}\) in \(P_U\) cancels its own denominator, leaving
\(\prod_iw_R(z_i)C_{ab,xy}/V_R^2\).
This localized mass is the positive pair-covariance excess in the original prior, not mass normalized by an unknown non-Gaussian deficit.

## 6. The already paid actual set of real scales

Here is the exact selector from [SD, SD9--SD20] at \(\eta=1/2\).
Positive definiteness of \(G\), Gaussian Poisson summation, and positivity of its spectral measure give
\(1\le\Xi(2R)/\Xi(R)\le8\).
The factor eight is exact: the Fourier transform of the lattice Gaussian has the form of a positive sum with prefactor proportional to \(R^3\); replacing \(R\) by \(2R\) multiplies that prefactor by eight and decreases every exponential term.
The established critical finite-set criterion gives \(\Xi(R)\ge c_*R\) for \(R\ge1\).
Define
\[
 \begin{split}
 s_j&=\log_2\Xi(2^j),\qquad h_j=s_j-j/2,\qquad
 M_j=\max_{0\le i\le j}h_i,\\
 \mathcal H&=\{j\ge1:h_j>M_{j-1}\},\qquad
 \mathscr E=\bigcup_{j\in\mathcal H}[2^j,2^{j+1}).
 \end{split}
 \tag{SIE24}
\]
This is a measurable deterministic union determined by the actual \(G\).
Its calculation involves only the stated mathematical quantities; no susceptibility values have been numerically estimated.

For clarity, the already paid counting proof is short.
The increments of \(s_j\) lie in \([0,3]\), and \(s_j\ge j+\log_2c_*\).
The running maximum can increase only at records, by at most \(5/2\) at each record. Therefore
\[
 \frac52\#(\mathcal H\cap[1,J])
 \ge M_J-M_0
 \ge\frac J2+\log_2c_*-\log_2\Xi(1).
 \tag{SIE25}
\]
Counting complete half-open intervals in SIE24 proves SIE5, including arbitrary real upper endpoints in its liminf. At a record \(j\),
\(\Xi(2^i)/\Xi(2^j)\le2^{-(j-i)/2}\) for \(0\le i\le j\).
For \(R\in[2^j,2^{j+1})\) and \(1\le t\le2^j\), take
\(i=\lceil\log_2t\rceil\); monotonicity gives
\(\Xi(t)/\Xi(R)\le(4t/R)^{1/2}\).
For \(2^j<t\le R\), use the bound by one. Thus
\[
 \frac{\Xi(t)}{\Xi(R)}\le2(t/R)^{1/2}
 \qquad(R\in\mathscr E,\ 1\le t\le R).
 \tag{SIE26}
\]
The finite additive constant in SIE25 is retained. This argument does not show bounded gaps, density one, or a selection inside any prescribed divergent sequence.

We now obtain the lower two-point value needed on a small core. Choose \(c_\chi>0\) so that \(\chi_R\ge c_\chi\Xi(R)\) for every \(R\ge1\), by SIE13. Fix \(0<\varepsilon\le1/4\) satisfying
\(2e^{3/4}\sqrt\varepsilon\le c_\chi/2\).
For \(R\in\mathscr E\) with \(\varepsilon R\ge2\), put \(n=\lfloor\varepsilon R\rfloor\). Since
\(\chi_n\le e^{3/4}\Xi(\varepsilon R)\), SIE26 implies
\[
 \chi_R-\chi_n\ge(c_\chi/2)\Xi(R),\qquad
 q(n)\ge\alpha\frac{\Xi(R)}{R^3},\qquad \alpha:=c_\chi/54>0 .
 \tag{SIE27}
\]
For the second inequality, every point in \(Q_R\setminus Q_n\) has
\(G(z)\le q(n)\), and \(|Q_R|\le27R^3\).
Now fix \(u=\varepsilon/12\), and set \(d_0=d_0(u)\) as in SIE22.
For \(z,z'\in Q_{uR}(0)\),
\(|z-z'|_1\le6uR=\varepsilon R/2\le n\). Hence MMS gives
\[
 G(z-z')\ge q(n)\ge\alpha\,\Xi(R)/R^3
 \qquad(R\in\mathscr E,\ \varepsilon R\ge2).
 \tag{SIE28}
\]
The factor six uses the \(\ell^1\) length of the difference of two points in an \(\ell^\infty\) cube. It is not a Euclidean-ball comparison.

## 7. Paying all six near-pair events in the original law

For \(1\le t\le R\), the original pair probability obeys
\[
 \begin{split}
 \pi_R\{|a-b|_\infty\le t\}
 &=V_R^{-1}\sum_{|z|_\infty\le t}
       G(z)\sum_a w_R(a)w_R(a+z)\\
 &\le V_R^{-1}\chi_t\sum_a w_R(a)^2
 \le C\,\frac{\Xi(t)}{\Xi(R)}.
 \end{split}
 \tag{SIE29}
\]
The middle inequality is Cauchy--Schwarz for translated coefficient sequences. On \(\mathscr E\), it is at most \(C(t/R)^{1/2}\) by SIE26.
By the last part of SIE13, two independent coordinates with marginal \(\rho_R\) satisfy
\[
 (\rho_R\otimes\rho_R)\{|z-z'|_\infty\le t\}
 \le C(t/R)^3\qquad(t\ge1).
 \tag{SIE30}
\]
Indeed, for each first coordinate the inner sum is at most
\((2\lfloor t\rfloor+1)^3\sup_z\rho_R(z)\le27C t^3/R^3\).

For each pairing of the four ordered positions, let \(P_{ab|xy,R}\),
\(P_{ax|by,R}\), and \(P_{ay|bx,R}\) be the probability with independent original \(\pi_R\) pairs in that pairing; in particular \(P_{ab|xy,R}=P_{U,R}\).
Lebowitz gives an inequality of measures on the full ordered tuple space:
\[
 0\le\Gamma_R-P_{U,R}\le\Gamma_R
 \le P_{ab|xy,R}+P_{ax|by,R}+P_{ay|bx,R}.
 \tag{SIE31}
\]
For any fixed pair of physical positions \(i<j\), exactly one of these three probabilities couples that pair through \(\pi_R\); under each of the other two it has law \(\rho_R\otimes\rho_R\). Thus a union bound over all six physical pairs gives
\[
 \Gamma_R\!\left\{\min_{i<j}|z_i-z_j|_\infty\le t\right\}
 \le C_{\rm near}\big[(t/R)^{1/2}+(t/R)^3\big]
 \quad(R\in\mathscr E,\ 1\le t\le R).
 \tag{SIE32}
\]
There is no \(c_R\) division in SIE31--SIE32: this is the finite measure \(\Gamma_R\), of mass \(c_R\), rather than \(Q_{0,R}\). Same-vertex collisions, either within an original pair or between its two pairs, all belong to the event being paid.

Choose \(0<\theta\le u/10\) so small that
\(C_{\rm near}(\sqrt\theta+\theta^3)\le d_0/2\).
For \(R\in\mathscr E\) with \(\theta R\ge1\), use \(t=\theta R\) in SIE32.
The discarded excess measure is \(\Gamma_R-P_{U,R}\le\Gamma_R\).
Subtracting its near-pair mass from SIE23 proves
\[
 E_{P_{U,R}}[(\xi_R-1)\mathbf1_{\Omega_R}]
 \ge d_0-\frac{d_0}{2}
 =:d=\frac{d_0}{2}>0 .
 \tag{SIE33}
\]
This subtraction is from the actual localized excess integral. It is not a subtraction of a probability under a fourth-cumulant-biased law.

## 8. Bounded likelihood on the retained region and the positive margin

Enlarge the lower scale cutoff so that \(\theta R\ge2\).
On \(\Omega_R\), every one of the six two-point functions has lower bound SIE28. For its upper bound put \(k=\lfloor\theta R\rfloor\ge\theta R/2\).
Each pair separation has \(\ell^\infty\) distance greater than \(\theta R\), so SIE9, SIE12, and \(\chi_R\le e^{3/4}\Xi(R)\) give
\[
 \alpha\,\frac{\Xi(R)}{R^3}
 \le G(z_i-z_j)\le q(k)
 \le C\frac{\chi_k}{k^3}
 \le C_1\theta^{-3}\frac{\Xi(R)}{R^3}
 \quad(i<j,\ (z_1,z_2,z_3,z_4)\in\Omega_R).
 \tag{SIE34}
\]
Lebowitz and the original denominator \(G_{ab}G_{xy}\) imply
\[
 1\le\xi_R\le
 K_\xi:=\max\{2,\,3(C_1\theta^{-3}/\alpha)^2\}
 \quad\text{on }\Omega_R .
 \tag{SIE35}
\]
In particular \(0\le Y_R:=\xi_R-1\le K_\xi\) on that region. For every \(0\le y\le K_\xi\) and every \(a\ge\kappa\),
\(\min(a,y)\ge\min(1,\kappa/K_\xi)y\).
Combining SIE4 and SIE33 therefore gives
\[
 B_R\ge\min(1,\kappa/K_\xi)
             E_{P_{U,R}}[Y_R\mathbf1_{\Omega_R}]
 \ge b:=d\min(1,\kappa/K_\xi)>0 .
 \tag{SIE36}
\]
This proves SIE7. For the prior identity SIE8, use \(\xi_R\ge1\) and \(c_R\ge1\) pointwise:
\[
 \begin{split}
 1-\operatorname{TV}(Q_{0,R},P_{U,R})
 &=E_{P_{U,R}}\min\{1,\xi_R/c_R\}\\
 &=c_R^{-1}E_{P_{U,R}}
       [\,1+\min\{c_R-1,\xi_R-1\}\,]
 =(1+B_R)/c_R.
 \end{split}
 \tag{SIE37}
\]
Thus the probability normalization is restored exactly at the final overlap, and nowhere replaced by an approximate source constant.

There is also an explicit bounded initial sector if desired:
\[
 \mathcal A_R=\Omega_R\cap\{Y_R\ge d/2\},\qquad
 P_{U,R}(\mathcal A_R)\ge d/(2K_\xi),\qquad
 1+d/2\le\xi_R\le K_\xi\quad\text{on }\mathcal A_R .
 \tag{SIE38}
\]
Indeed the portion of the integral in SIE33 with \(Y_R<d/2\) is at most \(d/2\), since \(P_U\) is a probability; the remaining integral is at most \(K_\xi P_U(\mathcal A_R)\).
This is a sector of the initial physical-label space. It is not identified with any current likelihood-crossing mass called \(n_A\).

All constants can be chosen in this order: first the fixed constants in SIE9--SIE15; then \(M,A,\kappa\); then the truncation parameter \(L\); then \(\varepsilon,u,d_0\); then \(\theta,d,K_\xi,b\). One may take
\(R_0=\max\{2,\,2L/u,\,2/\varepsilon,\,2/\theta\}\).
These choices are finite, independent of \(R\), and use only established actual-model constants. Removing \([1,R_0)\) leaves the lower logarithmic density in SIE5 unchanged. There is consequently an unbounded sequence of actual selected dyadic intervals, on every real scale of each of which the theorem applies once its left endpoint exceeds \(R_0\).

## 9. Infinite-source passage, precise scope, and remaining obligations

Every estimate above is taken at a fixed real \(R\) in the one already defined infinite-volume state. Since spins are bounded and every Gaussian or truncated Gaussian coefficient sequence is in \(\ell^1\), its spin sum converges absolutely for every configuration, bounded by its deterministic \(\ell^1\) norm. Products through degree four therefore pass from finite source truncations by dominated convergence. Nonnegative correlation, covariance-tensor, and initial-measure sums also pass by Tonelli. The finite-volume-to-critical-state inequalities in SIE9--SIE10 are established inputs; this note introduces no new random-domain or current-kernel limit.

The proof never takes a source cutoff depending on a future current history. The fixed smaller probe \(s=uR/L\) and the mask \(Q_{uR}\) are auxiliary deterministic functions used in an inequality for the original \(w_R,V_R\). The actual full \(P_U,\Gamma,Q_0\) retain all four physical labels before any loss is subtracted. In particular, the positive comparison SIE31 pays every discarded collision with its original density; it does not impose a distinct-label law and then identify it with the original law.

The conclusion does not assert a scale-uniform \(L^p(P_U)\) bound or uniform integrability of all of \(\xi_R\), at any \(p>1\). It supplies a fixed positive amount of bounded excess on a specified actual scale set. Uncontrolled likelihood tails outside \(\Omega_R\) can coexist with this result. The failed preceding all-real UI search is not reused as a positive premise.

The proof does not provide a positive lower bound for the original four-point deficit, an absolute current separation floor, a lower bound for a specified current-event \(n_A\), or a late completed-history response estimate. It changes neither the actual NS observation policy nor any completion weight. To use SIE36 in an existing current-history inequality, that inequality must retain its own source prior, normalizer, conditioning, and observation policy. No such history transfer is re-proved here.

In particular, an arbitrary sequence on which \(\delta_R\) tends to zero is not shown to intersect \(\mathscr E\). This is a real-scale positive-density theorem, not an all-real-scale overlap theorem. The fixed pure-power normalization, full-grid distributional and Schwartz-moment convergence, uniqueness, non-Gaussianity, and Möbius/special-conformal covariance of the original critical Ising field remain open.

## 10. Nearby prior work and reading/role boundary

The closest existing result is [TV, TV3--TV6]. It already gives the exact overlap identity without \(H\), and a uniform positive \(B_R\) under its stated \(H\)-moment hypothesis on the \(\delta_R\le1/2\) branch. Its complete main and complete review were personally read before this candidate. SIE does not relabel that conditional moment argument: it proves a bounded original excess sector on the actual set \(\mathscr E\), with no \(H\) hypothesis and no deficit-branch assumption.

[FVR] (Sections 2–3) and its complete [review][FVR-review] already establish, without a non-Gaussian anchor, positive-probe variance comparison, normalized separation of translated positive probes, and the GKS mixed-square comparison. These are substantive predecessors of the mechanism in Section 4 and of the fixed-core comparison in Section 5. Section 4 adapts these established tools to the original full Gaussian source and compares coefficients through the positive pair-covariance tensor. The separated-probe/GKS mechanism itself retains FVR's prior credit. FVR's additional non-Gaussian anchor enters its later inversion and reconstruction, beginning with (3.3)–(3.5) and (4.1); its earlier tools remain unconditional.

[NMS] and its complete [review][NMS-review] concern the negative fourth-cumulant tensor normalized by its own total mass and a different scale selector. Their normalized spread statement retains that probability law and does not identify it with the original excess measure \(\Gamma_R-P_{U,R}\) used here. No intersection of their selector with the SD selector, or with any prescribed Gaussianizing sequence, is asserted. The original bounded excess sector in SIE33–SIE36 remains the conclusion being proved here.

[SD] already pays the exact real-scale selector, the \(1/5\) lower logarithmic density at selection parameter \(1/2\), and SIE26. Its main and complete review were personally read. Its configuration law is not the proper current history law; only its actual two-point scalar estimates are used. The new theorem does not claim a fresh selector result or a new ancestor review vote.

[SBS] and its complete author self-review were personally read for comparison. The bubble-source positivity there retains its separate strict susceptibility-growth premise above exponent \(3/2\). No such premise, bubble conclusion, or normalized negative-fourth-cumulant mass is used here. [GPS] and its complete review were personally read; their plane-source selection and count-biased statements do not supply SIE3. They are source-scope comparisons, not proof inputs.

The complete mains and complete reviews [RA], [IM], and [SL] were personally read in the immediately preceding source audit and retained at their exact identities. [RA] supplies the already audited relative infrared bound and MMS statements; [IM] and [SL] fix the Gaussian source and original initial-law interfaces. Their ancestors and external proofs are inherited only to the extent explicitly recorded in their own provenance. The author does not treat reading a descendant as personally reading its ancestors.

Before the SIE-v1 freeze, the source-only child /root/tgt_independent_review/positive_coupling_sources reported published fourth-moment and crossing locations/scopes. Those reports were navigation only: the parent author had not yet fetched and fully read the FVR/NMS quartet and adopted no unread proof step. The child received no SIE proof or formulas before freeze. After the completed v1 pair freeze/readback, the parent first actually fetched the four FVR/NMS main/review bodies at 12:48:45 UTC and completed all 768 LF at 12:50:49 UTC. These post-freeze reads establish the explicit predecessor credit and law distinction above; they do not retroactively change v1's reading history.

Root requested the original weaker actual-scale question and received only progress and published-source identities before the v1 pair was frozen. After its own full v1 reading and independent source audit, root requested the attribution clarification A1 recorded in this v2. That request supplies no new SIE mathematical derivation. The proof remains the sole author's, and root's final complete nonauthor review is a separate object.

No author helper, received code, mathematical program, numerical covariance, critical-temperature estimate, or simulation was run. Only self-authored exact text, UTF-8, hash, and Git tree/blob administrative operations were used. The two author deliverables are new orphan blobs in the authorized unit scope; there is no tree, path, commit, ref, peer-file, or Forum mutation by this author.

The original immutable SIE-v1 metadata preserves its exact pre-freeze source scopes and chronology. This v2 companion is an additive attribution/revision record: it supplies the four completed FVR/NMS source reads, prior-mechanism credit, exact literal patch and inverse, unchanged mathematical-body checks, and the new pair's freeze protocol. The ongoing independent review must reconstruct all of SIE1--SIE38 and the unnumbered passages; neither source reviews nor this attribution-only version create an additional review vote.

### Fixed sources

All repository source links below are pinned to the actual source cutoff. The complete source identities, including the corresponding reviews, are in the metadata.

[RA]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/regular-annuli-susceptibility-upgrade.md
[RA-review]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-regular-annuli-susceptibility-upgrade.md
[IM]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/initial-gaussian-source-response.md
[IM-review]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p25-source-localization.md
[SL]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-prior-localization-batch21.md
[SL-review]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-source-prior-localization-batch21.md
[SD]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/scale-density.md
[SD-review]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/scale-density-review.md
[TV]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/nonbridge-total-variation-payment-batch24.md
[TV-review]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-nonbridge-total-variation-payment-batch24.md
[SBS]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/selected-bubble-source-scales.md
[SBS-review]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-selected-bubble-scales.md
[GPS]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-plane-selection.md
[GPS-review]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-gaussian-plane-selection.md
[FVR]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-moment-variance-reconstruction.md
[FVR-review]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-fourth-moment-variance-independent.md
[NMS]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/normalized-fourth-macroscopic-spread.md
[NMS-review]: https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-normalized-fourth-macroscopic-spread.md

Primary statement checked directly: Aizenman--Duminil-Copin, [arXiv:1912.07973v4, §5.1 and Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.SS3). The theorem (5.24), not an intermediate rendered formula, is the adopted relative bound. No full-paper or appendix audit is claimed here.
