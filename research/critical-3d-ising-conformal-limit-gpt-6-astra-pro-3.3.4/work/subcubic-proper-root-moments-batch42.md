# Subcubic proper-Q root moments on one fixed H family

Ising 3.3.4. Author: /root/audit_native. A new analytical candidate, frozen for a separate complete nonauthor review. The original problem remains OPEN. All predecessor packets and repository files are unchanged.

On every one fixed maximal H family, this note proves uniform integrability of the squared normalized complete root mass and every fixed moment of order strictly between two and three. Neither a deficit-collapse hypothesis nor a bound on the full static bubble is required. The endpoint third moment and extension from this fixed family to arbitrary real scales remain unproved.

Native independently formed the close-pair/separated-triple decomposition, its use of the original proper-Q two-visit bound, the small-radius tail cutoff and the resulting subcubic moment estimate. Root selected continued research after CRB and discussed a different signed-drift/background-color route; those suggestions supplied no step of the argument below. After the present tail estimate was formed, native reported its formulas to root. The earlier RM two-visit theorem, CRB color/switching and 36+9 classification, and HS definition keep their own authorship and existing review roles. Reading them supplies no new ancestor review vote.

## 1. Original probability, scale family and conclusion

Use the original homogeneous critical free zero-field nearest-neighbor Ising state on \(\mathbb Z^3\). For every real \(R\ge1\), put
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 X_R=\sum_z w_R(z)\sigma_z,\quad V_R=E X_R^2,\quad
 F_{R,z}=E(X_R\sigma_z),\quad \lambda_R=F_{R,0}.
 \tag{RUI1}
\]
Write \(G(u,v)=G(v-u)=E\sigma_u\sigma_v\) and \(c_R=E X_R^4/V_R^2\in[1,3]\). The actual proper four-mark law is
\[
 Q_R(a,b,x,y)=\frac{w_R(a)w_R(b)w_R(x)w_R(y)
             g(a\triangle b\triangle x\triangle y)}{c_R V_R^2};
 \qquad (n_1,n_2)\mid(a,b,x,y)\sim P^{abxy,0}.
 \tag{RUI2}
\]
Every mark is a physical ordered occurrence. The current boundary is reduced modulo two, but the physical roots a and b are retained even if their charges cancel. Let \(K_a,K_b\) be their complete positive-integer-support union components, including singleton roots. Set
\[
 M_a=\sum_{z\in K_a}w_R(z),\qquad M_b=\sum_{z\in K_b}w_R(z),
 \qquad M_w=M_a+M_b.
 \tag{RUI3}
\]
The common component is counted twice when the roots are connected. These are the same law and root convention as RM and CRB, not a pair-pair prior, FK mass, switched five-mark mixture, or fresh-spin experiment.

Fix one finite \(A>0\). The allowed radii are exactly the inherited maximal family
\[
 \mathcal H_A=\left\{R\ge1:\ 
 G(d)\le
 \begin{cases}
 A\lambda_R R^{-3/2}(1+|d|_\infty)^{-3/2},&|d|_\infty\le R,\\
 A\lambda_R R^{-3},&|d|_\infty>R
 \end{cases}
 \text{ for every }d\in\mathbb Z^3\right\}.
 \tag{RUI4}
\]
If this family is empty the assertions below are vacuous. All constants denoted \(C_A,K_A\) are finite and may depend on this one A and fixed dimension. They do not depend on R, L, a chosen deficit-collapse sequence or current history. No radius-dependent \(A_R\) is allowed.

The main conclusion is that, for \(Z_a=M_a/\lambda_R\) and \(Z_w=M_w/\lambda_R\), there is \(C_A<\infty\) with
\[
 \boxed{\quad
 \sup_{R\in\mathcal H_A}E_{Q_R}\!\left[Z_a^2\mathbf1_{\{Z_a>L\}}\right]
 \le C_A\frac{\log(eL)}{L},\qquad
 \sup_{R\in\mathcal H_A}E_{Q_R}\!\left[Z_w^2\mathbf1_{\{Z_w>L\}}\right]
 \le C_A\frac{\log(eL)}{L},\quad L\ge1 .
 \quad} \tag{RUI5}
\]
In particular both families of squares are uniformly integrable. For every fixed \(2<p<3\),
\[
 \boxed{\qquad
 \sup_{R\in\mathcal H_A}E_{Q_R}(M_w/\lambda_R)^p
 \le C_{A,p}<\infty .
 \qquad} \tag{RUI6}
\]
The interval is open at three. RUI5 does not prove a uniform third moment.

## 2. Gaussian sums and the two-visit input

Completing the square gives, for every displacement d,
\[
 S_R(d):=\sum_u w_R(u)w_R(u-d)
   =e^{-|d|^2/(4R^2)}
           \sum_u e^{-|u-d/2|^2/R^2}.
 \tag{RUI7}
\]
There are absolute constants \(0<c_0<C_0<\infty\) such that the shifted sum on the right lies between \(c_0R^3\) and \(C_0R^3\), uniformly in every half-lattice shift and real \(R\ge1\). The upper bound follows from the one-dimensional shifted Gaussian integral comparison in CRB. For the lower bound, an interval of radius R around any real center contains at least R lattice integers when \(R\ge1\); on its three-dimensional product each summand is at least \(e^{-3}\). Product constants suffice.

The positive covariance spectral measure and positive periodized Gaussian Fourier sum give \(F_{R,z}\le\lambda_R\) and \(\lambda_{\sqrt2R}\le2^{3/2}\lambda_R\), as already proved in RM/GW and restated in CRB. Applying RUI7 therefore yields
\[
 c_0R^3\lambda_R\le V_R\le C_1R^3\lambda_R,\qquad
 W_R\le C_1R^3 .
 \tag{RUI8}
\]
Indeed the lower Gaussian in RUI7 is no smaller than \(w_R(d)\), and the upper sum involves \(w_{\sqrt2R}(d)\). These bounds concern the homogeneous original state; they are not imposed on a random deleted graph. Also RUI4 at d=0, where \(G(0)=1\), gives
\[
 \lambda_R\ge R^{3/2}/A,\qquad
 0\le Z_a\le W_R/\lambda_R\le K_A R^{3/2}
 \quad(R\in\mathcal H_A).
 \tag{RUI9}
\]
Increase \(K_A\) to at least one.

RM10 is the credited original-Q two-visit inequality
\[
 Q_R\{u,v\in K_a\}
 \le \frac{9F_{R,u}F_{R,v}G(u,v)}{c_R V_R}
       +\frac{6F_{R,u}^2F_{R,v}^2}{c_R V_R^2}.
 \tag{RUI10}
\]
It includes u=v and all repetitions among physical marks and observer positions. RM derives it by one switching operation, a source-containing root-union comparison and the four original source sums; it is not a pointwise two-visit domination under a changed five-mark law. Its weighted consequence \(E_{Q_R}Z_a^2\le15/c_R\) will also be used.

## 3. Close observation pairs have small mass

For \(0<\varepsilon\le1\) set \(r=\varepsilon R\), using the actual real cutoff, and define the nonnegative random close-pair mass
\[
 P_\varepsilon=\sum_{u,v}w_R(u)w_R(v)
       \mathbf1_{\{u,v\in K_a\}}\mathbf1_{\{|u-v|_\infty\le r\}}.
 \tag{RUI11}
\]
The diagonal is deliberately included. By RUI4,
\[
 \chi(r):=\sum_{|d|_\infty\le r}G(d)
 \le C A\lambda_R R^{-3/2}(1+r)^{3/2}.
 \tag{RUI12}
\]
This follows by summing the \((1+n)^{-3/2}\) pointwise bound over shells of \(O((1+n)^2)\) sites. The formula includes \(0<r<1\), when only d=0 is present.

Sum RUI10 against the two observer weights and the close-pair indicator. Since \(F_{R,z}\le\lambda_R\), RUI7–8 give
\[
 \begin{split}
 E_{Q_R}P_\varepsilon
 &\le \frac{9\lambda_R^2}{c_RV_R}
                \sum_{|d|_\infty\le r}G(d)S_R(d)
       +\frac{6\lambda_R^4}{c_RV_R^2}
                \sum_{|d|_\infty\le r}S_R(d)\\
 &\le C_A\lambda_R^2
       \left[\left(\frac{1+r}{R}\right)^{3/2}
                  +\left(\frac{1+r}{R}\right)^3\right]
 \le C_A\lambda_R^2(\varepsilon+R^{-1})^{3/2}.
 \end{split} \tag{RUI13}
\]
The last step uses \(0<\varepsilon+R^{-1}\le2\). In particular the estimate keeps the lattice diagonal error \(R^{-3/2}\); it is not removed before R varies. All sums remain in the original proper probability.

## 4. Separated observation triples have a bounded truncated third moment

Define
\[
 S_\varepsilon=\sum_{u,v,z}w_R(u)w_R(v)w_R(z)
   \mathbf1_{\{u,v,z\in K_a\}}
   \mathbf1_{\{\min(|u-v|_\infty,|u-z|_\infty,|v-z|_\infty)>r\}} .
 \tag{RUI14}
\]
Only the observer positions are separated. No original physical mark is discarded or conditioned. Conditional independent fair colors on the same current union give
\[
 \mathbf1_{\{u,v,z\in K_a\}}
 \le E_{\rm col}[\eta_a\eta_u\eta_v\eta_z].
 \tag{RUI15}
\]
The right side is the componentwise even-parity indicator, hence zero or one; it is one whenever the left event holds. This is a comparison after color averaging, not for each sign realization.

Apply CRB7 switching and the original four-mark sum, now retaining the deterministic separation indicator in u,v,z. Ordinary Wick domination again gives the same 36 open and 9 bubble diagrams. Drop the restriction in every open diagram, so their total is at most \(36\lambda_R^3/c_R\). In each bubble diagram the doubled pair joins two of the three observers. Its distance is therefore greater than r. Dropping the other two restrictions leaves exactly the truncated bubble
\[
 \mathfrak B_R^{>r}
 :=\sum_{u,v:\,|u-v|_\infty>r}w_R(u)w_R(v)G(u,v)^2,
 \qquad
 E_{Q_R}S_\varepsilon
 \le\frac{36\lambda_R^3+9\lambda_R\mathfrak B_R^{>r}}{c_R}.
 \tag{RUI16}
\]
Here the path contractions and c_R V_R² source normalizer are exactly CRB's. Physical coincidences between an observer and an original mark remain allowed. Coinciding observers have zero separation indicator, rather than being erased from another source law.

Use RUI7 and the inner H envelope for \(r<|d|_\infty\le R\). The bound is \(C A^2\lambda_R^2\) times
\(\sum_{r<|d|_\infty\le R}(1+|d|_\infty)^{-3}\).
If r≥1 this is at most \(C[1+\log(R/r)]\). If r<1 the zero displacement is still excluded, and the sum is at most \(C(1+\log R)\le C[1+\log(1/\varepsilon)]\). Outside R use the outer H bound and the complete Gaussian tail in RUI7. It contributes at most \(C A^2\lambda_R^2\). Thus
\[
 \mathfrak B_R^{>\varepsilon R}
   \le C_A\lambda_R^2[1+\log(1/\varepsilon)],\qquad
 E_{Q_R}S_\varepsilon
   \le C_A\lambda_R^3[1+\log(1/\varepsilon)] .
 \tag{RUI17}
\]
This does not bound the full \(\mathfrak B_R/\lambda_R^2\) uniformly. Its logarithm depends on the chosen relative separation, not on an unbounded R.

## 5. Deterministic decomposition and the tail estimate

For every complete current realization, every ordered triple is either separated as in RUI14 or has at least one of its three unordered observer pairs within r. A union bound on these three choices, followed by summation of the remaining observer, gives the pathwise inequality
\[
 M_a^3\le S_\varepsilon+3M_a P_\varepsilon .
 \tag{RUI18}
\]
This also covers all repeated observers, zero-weight terms and singleton components. If M_a=0 the statement is trivial. On \(M_a>L\lambda_R\), divide by the positive M_a and use that threshold. After taking the actual-Q expectation and dividing by \(\lambda_R^2\), RUI13 and RUI17 imply, for every \(L>0\),
\[
 E_{Q_R}[Z_a^2\mathbf1_{\{Z_a>L\}}]
 \le C_A\left\{
       \frac{1+\log(1/\varepsilon)}{L}
             +(\varepsilon+R^{-1})^{3/2}\right\}.
 \tag{RUI19}
\]
No Markov bound on an independently sampled triple is used. Both nonnegative occupation polynomials were evaluated on the same sampled root component.

Fix \(L\ge1\). If \(R<(L/K_A)^{2/3}\), RUI9 says \(Z_a<L\), so this tail is zero. On all remaining R,
\(R^{-3/2}\le K_A/L\). Choose \(\varepsilon=L^{-2/3}\in(0,1]\) in RUI19. Then
\[
 (\varepsilon+R^{-1})^{3/2}
 \le\sqrt2(\varepsilon^{3/2}+R^{-3/2})
 \le\frac{\sqrt2(1+K_A)}{L},\qquad
 1+\log(1/\varepsilon)=1+\tfrac23\log L.
 \tag{RUI20}
\]
This proves the first bound of RUI5 uniformly over every real radius in the fixed H family, including bounded radii. No relation between L and a selected growing-R sequence is assumed.

For nonnegative s,t and L>0 one has
\[
 (s+t)^2\mathbf1_{\{s+t>L\}}
 \le4s^2\mathbf1_{\{s>L/2\}}+4t^2\mathbf1_{\{t>L/2\}} .
 \tag{RUI21}
\]
Indeed the maximum exceeds L/2 and its square is at least one quarter of the left factor. Apply this with \(s=M_a/\lambda_R,t=M_b/\lambda_R\) and use ordered-root symmetry. For L≥2 the first RUI5 bound at L/2 proves the second; for 1≤L<2 use RM's \(E Z_w^2\le60/c_R\) and increase C_A. Shared root components cause no exception.

For p∈(2,3), Tonelli gives the exact nonnegative tail identity
\[
 E Z_w^p=(p-2)\int_0^\infty
              t^{p-3}E[Z_w^2\mathbf1_{\{Z_w>t\}}]\,dt .
 \tag{RUI22}
\]
The part below one is at most 60. Above one, RUI5 leaves the finite integral
\(\int_1^\infty t^{p-4}(1+\log t)\,dt=(3-p)^{-1}+(3-p)^{-2}\).
This proves RUI6 with its explicit deterioration as p tends to three. At p=3 the bound does not give an integrable tail.

## 6. Fixed critical construction, applications and limitations

RM10 already holds for the actual critical source mixture, by its finite-source positive-path passage and then fixed-R Gaussian summation. The restricted color contraction in RUI16 has the same finite-graph switching proof as CRB, multiplied by a deterministic bounded observer-position indicator. Fix physical marks and finitely many observers first. The adopted KS/critical-rooted complete-support passage transfers their component partition and the added fair-color kernel. At this fixed real R, the root masses are bounded by W_R and the seven-position source sum by W_R⁷. The full Gaussian source and observer cutoffs may therefore be removed in the already reviewed order. No constant is required uniformly in the locations of a fixed-source tilt.

Only after this construction do RUI7–22 vary R in the deterministic family. RUI20 is an estimate on already constructed laws; it is not an exchange of the growing source scale with an outer-box limit. Nothing conditions on macroscopic original marks, on a nominal history or on a source-feasibility flag. The two-color record and its original common stop can remain attached to Q_R unchanged.

For example, any event E of that original marked-current record obeys, for fixed 2<p<3,
\[
 \frac{E_{Q_R}[M_w\mathbf1_E]}{\lambda_R}
 \le C_{A,p}^{1/p}Q_R(E)^{1-1/p},\qquad
 \frac{E_{Q_R}[M_w^2\mathbf1_E]}{\lambda_R^2}
 \le C_{A,p}^{2/p}Q_R(E)^{1-2/p},
 \quad R\in\mathcal H_A .
 \tag{RUI23}
\]
The second estimate is a new square-mass small-event interface on this family. A time cost must still have its own proved same-law pathwise domination by the mass (or square mass) before it can use this estimate. No inverse residual-source factor, target factor \(B_{xy}\), unweighted clock or arbitrary CP erasure is deleted by RUI23.

The ordinary RM second moment remains an all-real statement. RUI5–6 are stronger moment/tail statements on each one fixed H family, not an all-real improvement without H. HS's unresolved intersection of an arbitrary deficit-collapse sequence with such a family is unchanged. There is no assumption of \(\delta_R\log R\to0\), no rate for \(\delta_R\), and no pure-power covariance ansatz. The static full bubble, the endpoint third moment, signed deletion-capacity drift and original source-inverse occupation remain separate unpaid questions.

## 7. Provenance and audit scope

The source ledger records CRB and its complete existing nonauthor review, RM-v2 and its complete existing review, and HS-v2 with its complete existing review. This continuation freshly read CRB's 224 LF, its new review's 119 LF, RM-v2 LF1–185, RM review all126 LF, HS-v2 all214 LF and HS review all148 LF: 1,016 source LF. The earlier complete RM267 reading is retained rather than counted as another fresh full read. The original CRB/HS ledgers and reviews keep their authors' broader source scopes; they are not assigned wholesale to this reader.

The mathematical inputs used are RM10/12, the CRB finite color contraction and pairing proof, its fixed-source/critical passage, and the precise HS2 envelope. The Gaussian estimates used here are also reproduced above. No new external primary reading, fresh-head claim or exhaustive novelty search is made. The parent's parallel signed-background-color proposal and the QVL complete-root variance-budget exploration were not used in RUI1–23. They retain their separate formative discussion and unpaid interfaces.

The new result is the same-root close-pair/separated-triple combination, including its uniform small-R treatment and the consequent subcubic moments. Standard switching, ordinary Wick domination, Gaussian convolution bounds and Holder/Tonelli keep their ordinary attribution. Root supplied the research question and later received the new formulas, not a proof repair; response supplied no pre-freeze development input. A later complete nonauthor review must be recorded separately.

All calculations are analytical. Mathematical programs, enumeration, simulation, symbolic calculations, old checkers and received-helper execution are zero. The author's own metadata operations use uv run --no-project python only. No repository, earlier frozen packet or other unit was changed. The positive native macroscopic capture, non-Gaussian amplitude floor, fixed-power all-mesh unique field and full conformal covariance are not established.
