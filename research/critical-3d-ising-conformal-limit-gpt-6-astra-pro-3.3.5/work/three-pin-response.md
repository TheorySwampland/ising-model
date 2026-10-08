# Three-pin response and the squared fourth-defect energy

Research date: 2026-10-08 UTC. Unit Ising 3.3.5. Author: root. This is a continuation of the original critical spin-law problem. The peer Ising 3.3.2 TP manuscript supplies the infinitesimal complete-erasure observable and its exact three-spin projection. The peer Ising 3.3.3 SQ/SB work supplies the fixed scale sequence, spatial envelope and weak-L4 fourth-defect estimate. Their mechanisms are credited below. This manuscript adds the conditional-regression identity, a quantitative identification of the observable with the positive squared fourth defect, and localization of that square. It supplies no positive amplitude floor.

## 1. Objects, scale input and conclusions

Use the prescribed infinite-volume critical free zero-field nearest-neighbor Ising state on Z3. All site sums below refer to this same state. At a Gaussian width R put
\[
\begin{gathered}
w_x=e^{-|x|_2^2/(2R^2)},\quad W=\sum_xw_x,\quad
X=\sum_xw_x\sigma_x,\quad F_i=E[X\sigma_i],\\
\lambda=F_0,\quad V=EX^2,\quad r=V/(\lambda W),\\
U(x,i,j,k)=-\kappa_4(\sigma_x,\sigma_i,\sigma_j,\sigma_k)\ge0,\quad
U_X(i,j,k)=\sum_xw_xU(x,i,j,k),\\
D=-\kappa_4(X)=2\delta_R V^2,\quad
\nu_R(i)=w_i/W,\quad Z_R(i,j,k)=WU_X(i,j,k)/\lambda^2 .
\end{gathered}
\tag{TE1}
\]
The source is the full positive summable Gaussian, including every tail site. Repeated physical labels remain in U, D and Z. The probability measure \(\nu_R^{\otimes3}\) is a deterministic summation device; it is not an independent-spin law.

Take precisely the pre-existing SQ radii \(R_j=\lfloor n_j/16\rfloor\), with their one fixed quasirecord constant, removing repetitions and a finite initial part. The inputs reconstructed in SB5–SB16 and our PT21–PT24 are
\[
\begin{gathered}
W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2,\quad
0\le F_i\le\lambda,\quad c\le r\le1,\\
G(x)\le C/(1+|x|_\infty),\quad
\sup_i\sum_jw_jG(i-j)^2\le CR,\\
\frac W\lambda G(x)\le C\max\{1,[R/(1+|x|_\infty)]^{3/2}\},\\
\frac{\chi_m}{\lambda}\le C[(m+1)/(R+1)]^{3/2}
\quad(0\le m\le R),\qquad
\chi_m=\sum_{|x|_\infty\le m}G(x).
\end{gathered}
\tag{TE2}
\]
Every constant in a scale estimate refers to this one sequence. No intersection with another set of records is taken.

For a distinct unordered triple \(T=\{i,j,k\}\), let \(P_T\) be the complete linear spin projection, and define
\[
\Delta_T=\|E[X\mid\sigma_T]\|_2^2-\|P_TX\|_2^2,\qquad
K_3(R)=\frac1{\lambda^3V}\sum_{i<j<k}w_iw_jw_k\Delta_{\{i,j,k\}}.
\tag{TE3}
\]
The peer TP theorem identifies \(K_3=\lim_{\alpha\downarrow0}A_E(R,\alpha)\) for the original rational independent mask, at each fixed R. Its exact finite-strength error is
\(-\alpha(W/\lambda)^4/6\le A_E-K_3\le\alpha(W/\lambda)^4/24\).
That identification and the complete-erasure experiment are inherited; they are not reproved as a new result here.

Define the all-ordered-label squared fourth energy
\[
J_3(R)=\frac1{6\lambda^3 V}\sum_{i,j,k}w_iw_jw_kU_X(i,j,k)^2
       =\frac1{6r}\int Z_R^2\,d\nu_R^{\otimes3}.
\tag{TE4}
\]
The factor six is essential: K uses each distinct unordered triple once; J includes every ordered triple and every feature collision.

The main quantitative comparison is
\[
\boxed{\quad
J_3-C\{\delta_R^{1/3}R^{-1/2}+R^{-3/2}\}
\ \le K_3\le J_3+CR^{-1}.
\quad}
\tag{TE5}
\]
In particular
\[
|K_3-J_3|\le C\{\delta_R^{1/3}R^{-1/2}+R^{-1}\}\longrightarrow0,\qquad
\frac23r^3\delta_R^2\le J_3\le C\delta_R^{2/3}.
\tag{TE6}
\]
The upper side of TE5 uses positivity of the actual three-pin regression correction. It does not assume a sign of the cubic conditional coefficient.

There is also a uniform localization statement. Write \(Z_R^{\rm cut}\) for Z with its hidden source leg restricted to
\[
|x|_\infty\le MR,\qquad
\min_{\ell\in\{i,j,k\}}|x-\ell|_\infty>\varepsilon R.
\]
For \(M\ge1\), \(0<\varepsilon\le1\),
\[
\begin{gathered}
\int (Z_R-Z_R^{\rm cut})^2\,d\nu_R^3
 \le C\{(\varepsilon+R^{-1})+e^{-cM^2}\},\\
\int_{\min_{\ell\ne m}|i_\ell-i_m|_\infty\le\varepsilon R}
 Z_R^2\,d\nu_R^3
 \le C(\varepsilon+R^{-1})^{3/2},\\
\int_{\max_\ell|i_\ell|_\infty>MR}Z_R^2\,d\nu_R^3
 \le Ce^{-cM^2}.
\end{gathered}
\tag{TE7}
\]
Thus the square has no hidden mass at a feature collision or spatial infinity, and removing collisions of the integrated source leg is small in its actual L2 norm. These are properties of the original deterministic coefficients, not a hypothesized continuum law.

## 2. Three-pin regression is a conditional covariance average

First work on a finite zero-field pair-ferromagnetic graph H. Assume the incident coupling sum is at most \(J_*\), and use a nonnegative source \(X=\sum_xw_x\sigma_x\). For the cubic application \(J_*=6\beta_c\). Put
\[
G_T=(E\sigma_\ell\sigma_m)_{\ell,m\in T},\qquad
b=G_T^{-1}F_T .
\]
Finite energy makes this inverse well defined. Fix \(i\in T\), and let \(S=T\setminus\{i\}=\{j,k\}\).
Under simultaneous spin flip, \(E[X\mid\sigma_S]\) and
\(E[\sigma_i\mid\sigma_S]\) are odd functions of two binary variables.
Every such function is exactly a linear combination of \(\sigma_j,\sigma_k\).
Consequently the Frisch–Waugh residual calculation is exact:
\[
\boxed{\quad
b_i=
\frac{E\{\operatorname{Cov}(X,\sigma_i\mid\sigma_j,\sigma_k)\}}
     {E\{\operatorname{Var}(\sigma_i\mid\sigma_j,\sigma_k)\}}.
\quad}
\tag{TE8}
\]
The denominator is positive. This step would not follow merely from spin-flip symmetry after conditioning three or more other spins.

For a specified sign pair \(s=(s_j,s_k)\), put
\[
a_i(s)=\frac12\{E[X\mid\sigma_i=+1,\sigma_S=s]
                    -E[X\mid\sigma_i=-1,\sigma_S=s]\},\qquad
v_i(s)=\operatorname{Var}(\sigma_i\mid\sigma_S=s).
\]
For a binary variable, conditional covariance divided by conditional variance is exactly this half jump. Hence \(b_i=E[v_i a_i]/E[v_i]\). Conditioning the two spins produces an Ising model on \(H\setminus S\) with possibly signed fields. The FKG inequality remains valid for these fixed fields. Since the remaining coefficients of X are nonnegative,
\[
a_i(s)\ge w_i.
\]
For the other side, apply Ding–Song–Sun Theorem 1.1 to that same deleted graph, with its induced signed background and an infinite observation field only at i. Spin-flip symmetry in the zero-background comparison identifies its half jump at x with \(G_{H\setminus S}(x,i)\). Thus
\[
w_i\le a_i(s)\le F_i^{H\setminus S}:=
 \sum_{x\notin S}w_xG_{H\setminus S}(x,i).
\]
Zero-field ferromagnetic edge/vertex deletion decreases these correlations, so
\[
\boxed{\quad
w_i\le b_i\le F_i^{H\setminus S}\le F_i.
\quad}
\tag{TE9}
\]
The two source terms at pinned sites are constants and disappear from the half jump; they are not inadvertently reintroduced in the deleted-domain response. The source term at i contributes exactly \(w_i\).

Only the last uniform normalizer \(F_i\le\lambda\) is specific to the full critical Gaussian source. TE8–TE9 hold for any nonnegative finite source on the indicated finite graph. We do not infer a sign for larger-mask regression coefficients, an inverse-covariance M-matrix theorem, or monotonicity of nonlinear prediction under deletion.

At each fixed R the finite-graph identities pass to the required infinite state in a specified order. First fix the triple and a finite magnetic support, and increase finite free outer boxes. Finite-site moments converge; the uniform marginal atom bound keeps all conditional denominators and Gram inverses away from zero, so the conditional means, TE8 and the complete projections converge. Zero-field deleted-domain correlations are obtained from the corresponding free boxes with the same two sites removed. Next remove the magnetic support cutoff. Its deterministic bound \(|X-X_{\rm cut}|\le\sum_{x\ {\rm omitted}}w_x\) makes every conditional mean and projection converge in L2, while positive summation passes the deleted responses. Thus TE8–TE15 apply to the actual full Gaussian source. Spatial assertions such as \(F_i\le\lambda\) and TE2 are used only in that original infinite state after these passages; they are not asserted for a nontranslation-invariant finite box.

## 3. Exact physical background contrast

Spin flip implies \(a_i(s)=a_i(-s)\); hence it depends on the two-spin product \(\tau=s_js_k\). Write its two values as \(a_+,a_-\), and define
\[
d_\pm=P(\sigma_j\sigma_k=\pm1)\,v_i(\sigma_j\sigma_k=\pm1),
\qquad d=d_++d_->0 .
\tag{TE10}
\]
The conditional variance has the same spin-flip invariance. If
\(p=G_{ij},q=G_{ik},s=G_{jk}\), then
\[
m_\pm=\frac{p\pm q}{1\pm s},\qquad
d_\pm=\frac{1\pm s}{2}(1-m_\pm^2),\qquad
b_i=\frac{d_+a_++d_-a_-}{d}.
\tag{TE11}
\]
Here \(m_\pm\) is the mean at i when \(\sigma_j=+1,\sigma_k=\pm1\); the two-spin marginal gives these formulas directly. All denominators are positive by finite energy.

Let \(U_i=\sigma_i-E[\sigma_i\mid\sigma_S]\).
First removing the two-spin conditional mean from \(E[X\mid\sigma_T]\) leaves \(a_i(\tau)U_i\).
The remaining projection onto the i direction removes \(b_iU_i\).
Therefore the entire three-pin nonlinear gain is
\[
\boxed{\quad
\Delta_T=\frac{d_+d_-}{d}(a_+-a_-)^2.
\quad}
\tag{TE12}
\]
This is an exact equality with the complete linear subtraction.

For comparison with TP, put
\[
t_T=(G_{jk},G_{ik},G_{ij})^{\mathsf T},\quad
H_T=\sigma_i\sigma_j\sigma_k-t_T^{\mathsf T}G_T^{-1}\sigma_T,\quad
\rho_T=EH_T^2,\quad h_T=E[XH_T].
\]
The residual of the cubic product after the first two spins is \(\tau U_i\).
Subtracting its last linear projection gives
\[
H_T=\left(\tau-\frac{d_+-d_-}{d}\right)U_i,\qquad
\rho_T=\frac{4d_+d_-}{d},\qquad
h_T=\frac{\rho_T}{2}(a_+-a_-),\qquad
\Delta_T=h_T^2/\rho_T .
\tag{TE13}
\]
In particular TE12 does not presume that aligned backgrounds have a larger or smaller half jump. The inequalities \(w_i\le a_\pm\le F_i^{H\setminus S}\) do not compare \(a_+\) to \(a_-\). That sign question is left open here.

## 4. Finite energy and the exact fourth correction

Let \(\epsilon_*=(1+e^{2J_*})^{-1}\) and \(k_*=8\epsilon_*^3\).
Each three-spin marginal atom has probability at least \(\epsilon_*^3\), by successive conditioning. The four odd monomials are orthonormal under the uniform three-spin law. Their actual Gram matrix is at least \(k_*I\). Consequently
\[
G_T\succeq k_*I,\qquad k_*\le\rho_T\le1,\qquad
0\le\rho_T^{-1}-1
 \le k_*^{-2}\{G_{ij}^2+G_{ik}^2+G_{jk}^2\}.
\tag{TE14}
\]
The last statement uses \(1-\rho=t_T^{\mathsf T}G_T^{-1}t_T\) before dividing by \(\rho\).

Expanding the three Wick pairings and using \(b^{\mathsf T}G_T=F_T^{\mathsf T}\) gives the inherited TP identity
\[
h_T=-U_X(i,j,k)+C_T,\qquad
C_T=2\sum_{\ell\in T}b_\ell
          G_{\ell,m(\ell)}G_{\ell,n(\ell)}\ge0.
\tag{TE15}
\]
The two other sites in T are \(m(\ell),n(\ell)\).
Indeed \(U(i,i,j,k)=2G_{ij}G_{ik}\), with the analogous identities for j,k.
TE9 supplies \(0\le b_\ell\le\lambda\) in the actual source.
The nonnegative correction C is small after the full weighted contraction; it is not set to zero for an individual triple.

Define \(\widehat C_T=WC_T/\lambda^2\) only for distinct triples and extend it by zero on feature collisions. If
\(B_i=\sum_jw_jG(i-j)^2\), then the three-term square bound gives
\[
\begin{split}
\sum_{i,j,k\ {\rm distinct}}w_iw_jw_k C_T^2
&\le36\lambda^2\sum_iw_i B_i^2
 \le C\lambda^2 W R^2,\\
\int\widehat C_T^2\,d\nu_R^3
&\le C R^2/\lambda^2\le CR^{-1}.
\end{split}
\tag{TE16}
\]
The bound includes adjacent sites, with no sparse-mask event or separation hypothesis. Its finite-energy constants depend only on the fixed original model.

## 5. Weak-L4, Gram error and the quantitative comparison

For clarity we reconstruct the SB input used at this point.
The fourth-current minimum gives
\[
U_X(i,j,k)\le2\min\{F_iG_{jk},F_jG_{ik},F_kG_{ij}\}.
\]
Together with TE2 this gives
\[
Z_R\le C\max\{1,[R/(1+\operatorname{diam}_\infty\{i,j,k\})]^{3/2}\},
\qquad \int Z_R\,d\nu_R^3=2r^2\delta_R.
\tag{TE17}
\]
For t above one fixed constant, \(Z_R>t\) forces each of the two other sites into a ball of radius \(CRt^{-2/3}\) around the first, with \(1+\operatorname{diam}\) bounded by that radius. If this bound is below one the event is empty. Otherwise each ball has \(\nu_R\)-mass at most \(Ct^{-2}\). Thus
\[
\nu_R^3(Z_R>t)\le C\min\{1,t^{-4}\},\qquad
\int Z_R^2\,d\nu_R^3\le C\delta_R^{2/3}.
\tag{TE18}
\]
The second estimate splits at a threshold of order \(\delta_R^{-1/3}\), keeping the boundary term in the layer-cake formula. This is precisely SB14–SB16; the exponent is peer work.

Two elementary consequences will be useful. For every event A and every nonnegative \(Y\le Z_R\), with \(m=\int Y\,d\nu_R^3\),
\[
\int_A Z_R^2\,d\nu_R^3\le C\nu_R^3(A)^{1/2},\qquad
\int Y^2\,d\nu_R^3\le C m^{2/3}.
\tag{TE19}
\]
The first integrates \(\min\{\nu_R^3(A),Cs^{-2}\}\) for \(Z_R^2>s\).
The second splits \(Y^2\) at a level of order \(m^{-1/3}\); the case \(m=0\) is immediate, and bounded m only changes C.

Feature collisions have probability at most
\(3\sum_i\nu_R(i)^2\le C/W\). Hence
\[
\int_{\{i=j\ {\rm or}\ i=k\ {\rm or}\ j=k\}}Z_R^2\,d\nu_R^3
 \le CR^{-3/2}.
\tag{TE20}
\]
This is an estimate on the omitted diagonal energy, not its deletion from the definition of J.

For any specified pair, the actual infrared bound and \(\sup_i\nu_R(i)\le CR^{-3}\) give
\[
\nu_R^3(G_{ij}^2>s)\le C\min\{1,R^{-3}s^{-3/2}\},\quad 0<s\le1.
\]
Apply TE19 to this event and then integrate s:
\[
\begin{split}
\int Z_R^2G_{ij}^2\,d\nu_R^3
&\le C\int_0^1\min\{1,R^{-3/2}s^{-3/4}\}\,ds
 \le CR^{-3/2},\\
\int_{\rm distinct}Z_R^2(\rho_T^{-1}-1)\,d\nu_R^3
&\le CR^{-3/2}.
\end{split}
\tag{TE21}
\]
No independence between Z and G is used. The interval below \(s\asymp R^{-2}\) contributes \(O(R^{-2})\); the rest is \(O(R^{-3/2})\). Repeated pair labels are allowed in the auxiliary bound.

Now TE3, TE13 and TE15 give the exact normalized relation
\[
6rK_3=\int_{\rm distinct}
       \frac{(Z_R-\widehat C_T)^2}{\rho_T}\,d\nu_R^3,\qquad
6rJ_3=\int Z_R^2\,d\nu_R^3.
\tag{TE22}
\]
For the upper side, the mixed term \(-2Z_R\widehat C_T/\rho_T\) is nonpositive. TE16, TE20–TE21 and \(\rho_T^{-1}\le k_*^{-1}\) yield
\(K_3-J_3\le CR^{-1}\).
For the lower side, discard the nonnegative Gram and correction-square terms. Cauchy–Schwarz, TE16 and TE18 give
\[
\int_{\rm distinct}Z_R\widehat C_T/\rho_T\,d\nu_R^3
 \le C\delta_R^{1/3}R^{-1/2}.
\]
Only the diagonal TE20 is additionally lost. This proves TE5.
Finally Jensen gives
\[
J_3\ge(6r)^{-1}\left(\int Z_R\,d\nu_R^3\right)^2
 =\tfrac23r^3\delta_R^2,
\]
and TE18 gives its upper bound. All assertions of TE6 follow.

The resulting vanishing equivalence between K and the Binder defect is consistent with TP's earlier criterion. TE5 adds a quantitative identification with an explicitly nonnegative square; it does not strengthen that criterion into a positive lower floor.

## 6. Localization of the integrated source and the energy measure

For the hidden source tail let
\[
Z_{\rm tail}=(W/\lambda^2)\sum_{|x|_\infty>MR}w_xU(x,i,j,k).
\]
Using the pairing \(U(x,i,j,k)\le2G_{xi}G_{jk}\), all coefficients positive, and \(F_x\le\lambda\), yields
\[
\int Z_{\rm tail}\,d\nu_R^3
 \le\frac{2V}{\lambda^2W^2}
       \sum_{|x|_\infty>MR}w_xF_x
 \le2r\,\frac{\sum_{|x|_\infty>MR}w_x}{W}
 \le Ce^{-cM^2}.
\tag{TE23}
\]
Since \(0\le Z_{\rm tail}\le Z_R\), TE19 proves the same Gaussian-tail form for its squared norm, with possibly different c.

For contact with i put
\(Z_{\rm near,i}=(W/\lambda^2)\sum_{|x-i|_\infty\le\varepsilon R}w_xU(x,i,j,k)\).
The same pairing gives
\[
\begin{split}
\int Z_{\rm near,i}\,d\nu_R^3
&\le\frac{2V}{\lambda^2W^2}
      \sum_{i,x:\ |x-i|_\infty\le\varepsilon R}w_iw_xG_{xi}\\
&\le 2r\,\chi_{\lfloor\varepsilon R\rfloor}/\lambda
 \le C(\varepsilon+R^{-1})^{3/2}.
\end{split}
\tag{TE24}
\]
Again \(Z_{\rm near,i}\le Z_R\), so its squared norm is at most
\(C(\varepsilon+R^{-1})\). A finite union over the three pins and the source tail gives the first line of TE7. For the other two lines, the feature-collision strip has \(\nu_R^3\)-mass at most \(C(\varepsilon+R^{-1})^3\), while a feature-tail event has Gaussian-small mass; apply TE19. This also pays exact microscopic source-feature coincidences.

In particular the finite positive measures
\[
\eta_R=\sum_{i,j,k}\nu_R(i)\nu_R(j)\nu_R(k)Z_R(i,j,k)^2
                 \delta_{(i/R,j/R,k/R)}
\tag{TE25}
\]
have uniformly bounded masses and are tight on \((\mathbb R^3)^3\).
Every weak subsequential limit gives zero mass to the feature diagonals. It is absolutely continuous with respect to the product Gaussian probability \(\nu_\infty^3\), where
\(d\nu_\infty(x)=(2\pi)^{-3/2}e^{-|x|_2^2/2}dx\).
Indeed TE19 extends by layer cake to continuous compactly supported tests; Riemann-sum convergence of \(\nu_R\) passes the \(L^{2,1}(\nu_\infty^3)\) bound. Equivalently, approximate sets by open neighborhoods with \(\nu_\infty^3\)-null boundaries to obtain
\(\eta(A)\le C\nu_\infty^3(A)^{1/2}\).
Thus \(d\eta/d\nu_\infty^3\) has a uniformly bounded weak-L2 norm.
Existence of these finite-measure subsequences is not uniqueness or existence of a fixed-power spin-field limit.

## 7. A conditional continuum identification with explicit extra hypotheses

This paragraph records a reusable implication, not a new claim that its hypotheses hold. Suppose, along a subsequence of these same SQ radii, the rescaled point kernels
\[
g_R(x,y)=\frac W\lambda G(i-j),\qquad
u_R(x_0,x_1,x_2,x_3)=\frac{W^2}{\lambda^2}U(i_0,i_1,i_2,i_3),
\quad i_\ell/R\to x_\ell,
\tag{TE26}
\]
converge locally uniformly on compact sets with all indicated continuum arguments distinct, to kernels g,u. More precisely, local uniformity means uniform convergence over the lattice tuples in each compact subset of the distinct-point set, with continuous limiting kernels. These are extra regularity and convergence inputs. They are stronger than distributional moment convergence alone.

Then TE2 and the fourth-current minimum control g and u on compact sets away from diagonals. Pair-contact summation for g costs \(C(\varepsilon+R^{-1})^{3/2}\), by TE2; Gaussian tails cost \(Ce^{-cM^2}\) for its positive weighted integral. Consequently
\[
r_R\longrightarrow r_\infty:=\int g(x,y)\,d\nu_\infty(x)d\nu_\infty(y)\in[c,1].
\]
Restrict the features and the source leg to a compact set with all four arguments separated. Ordinary Riemann sums and the assumed uniform convergence then identify the squared source integral there. TE7 removes feature strips and tails, and TE23–TE24 remove the hidden source exclusions in L2. It follows that
\[
\boxed{\quad
K_3(R)-J_3(R)\to0,\qquad
K_3(R),J_3(R)\to
\frac1{6r_\infty}
 \int\left[\int u(x,x_1,x_2,x_3)\,d\nu_\infty(x)\right]^2
       \prod_{\ell=1}^3d\nu_\infty(x_\ell).
\quad}
\tag{TE27}
\]
The iterated cutoff proof establishes the square-integrability in this formula rather than assuming it. It neither chooses a power-law renormalization nor proves the kernel hypotheses, scalar OS, clustering, all Schwartz mixed moments, a full-mesh limit or any conformal transformation law.

## 8. Checks, failed inference and source scope

The [exact finite checker](../check/batch15_three_pin_check.py) was actually executed once with uv run --offline python and returned [PASS](../check/batch15-three-pin-check.json). Integer spin weights and fractions.Fraction cover nine graphs, eighteen positive or one-site source choices, 336 distinct triples, 1,008 oriented background comparisons, 1,746 repeated-fourth identities and eighteen fully weighted ordered-energy identities. The conditional gain is computed from the full finite spin law before comparison with TE8–TE15 and TE22. All FKG/DSS deletion inequalities hold in these examples; 690 oriented contrasts are nonzero. These checks calibrate exact finite algebra and factors; the SQ estimates and limiting arguments are proved above.

An earlier exploratory scan used floating arithmetic on 700 eight-spin zero-field graphs and 35 triples per graph (24,500 triple observations). It included 200 weighted cubes, 200 weighted bipartite graphs and 300 weighted general graphs. The last family was not restricted to the cubic degree bound. No positive h was resolved beyond roundoff; the largest displayed value was about \(3.0\cdot10^{-15}\), and some tiny negative regression coefficients were also roundoff sized. This is neither an exact sign proof nor evidence for a critical amplitude floor. The attempted route through a universal sign of \(a_+-a_-\) is left unproved, and no such sign is used in TE5. The exact FKG proof replaces the numerical suggestion of nonnegative b only for the stated three-pin positive-source problem.

| Input | Fixed read object and actual use |
| --- | --- |
| Ising 3.3.2 TP main and complete independent review | Read in full at repository commit 472fd74f18c1200ea51e901e61199aec39289567. Main blob 7588d8783e524ea625f9cd1c32bd5ffd6fe0da64; review blob b9248e781d5392aaa84f11b5655bbb213878ff46. TP's finite mask expansion, complete odd projection, finite-energy constants, repeated-label algebra and existing Binder criterion were reconstructed. These results retain peer authorship. |
| Ising 3.3.3 SB main and complete independent review | Same fixed commit. Main blob b8d267416c47a9aa9f248b79839e96772333d1fd; review blob 388c755ab5a8a3232d035e2b454e1831e78ec679. Both read in full. The SQ construction, susceptibility ratio, actual infrared input, Gaussian response and weak-L4 proof used here were directly reconstructed. The historical bubble, MMS, infrared and current primary audits are retained; this is not a fresh audit of every upstream paper. |
| Own PT and retained review | The published batch-14 objects remain unchanged. The whole prior author/review work is retained; PT section 6 was freshly reread for the exact normalized three-point coefficient and all repeated-label conventions. |
| Ding–Song–Sun, A New Correlation Inequality for Ising models with external fields | arXiv:2107.09243v3, https://arxiv.org/html/2107.09243v3 . The finite-graph setup, pinning convention, Theorem 1.1, Corollary 1.3 and Remarks 1.2/1.4 were directly read in the original text. TE9 uses Theorem 1.1 with a single infinite field after deleting the other two pinned sites. The paper's full double-induction proof was not re-audited in this batch. |
| Ising 3.3.4 EC/EL intake | Main EC and its full review, main EL and the combination review were read at the same fixed commit. They motivate the infinitesimal observable's relevance, but their complete-posterior tail and native floor are not premises for TE5–TE27. The EL combination review audits only its indicated final combination, not the whole EL proof. |

The [source index](../input/three-pin-source.json) records exact bytes, scopes and the failed numerical inference. A subsequent nonauthor review must be recorded separately from this author derivation. No peer unit is modified.

The remaining decisive step is a strictly positive lower energy on the original critical scales, followed by the original full-mesh, fixed-power, non-Gaussian conformal-limit goals. TE27 makes a possible continuum energy explicit; it does not supply that step.
