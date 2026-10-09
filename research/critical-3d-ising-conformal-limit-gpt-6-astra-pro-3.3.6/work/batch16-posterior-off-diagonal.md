# Complete overlap prediction on geometrically separated observation sets

Unit: Ising 3.3.6. Batch 16. Sole author: b16_posterior / Lacia. Date: 2026-10-09 UTC. Status: completed author manuscript for a separate complete nonparticipant review. The original non-Gaussian conformal scaling-limit problem remains open.

## 1. Result and physical meaning

A complete set of hard overlap observations can be inexpensive for the magnetic source because its distinct observation sites interact weakly. This note proves a finite, original-law theorem which includes arbitrary-strength symmetric local channels and then applies it to the actual critical Gaussian source. The source, both independent replicas, and the posterior denominator remain physical throughout.

Let \(G_I\) be the original spin covariance at the distinct observed sites. The geometric hypotheses concern
\[
 A_{ij}=G_I(i,j)\quad(i\ne j),\qquad A_{ii}=0.
 \tag{HO1}
\]
They do not concern a Gaussian covariance model or the overlap covariance. The diagonal of the actual spin covariance remains one, and the actual overlap covariance remains \(I+A\circ A\).

Under a small row sum and a small \(\operatorname{Tr}A^2\), the complete source predictor is quantitatively close to the elementary one-site score
\[
 \ell(Y)=\sum_i s_iT_i(Y_i),\qquad
 s_i=\frac{E(X\sigma_i)^2}{EX^2}.
\]
More precisely, with \(a=\max_{i\ne j}G_I(i,j)\), \(\varepsilon_i=E_{\mu_i}T_i^2\), and \(A_e=\sum_i\varepsilon_i s_i^2\), the theorem gives
\[
 \mathcal J(Y)\le K_0 A_e,\qquad
 \left\|E(XX'/C\mid Y)-\ell(Y)\right\|_2^2
 \le K_1 a^2 A_e.
 \tag{HO2}
\]
The constants depend only on the stated geometric bounds. Thus \(\mathcal J/A_e=1+O(a)\) when \(a\to0\) and \(A_e>0\). Every multisite interaction is included on the left.

There is a deterministic set of \(N_R\asymp R\) actual lattice sites inside the Gaussian source window, spaced by order \(R^{2/3}\), for which these hypotheses hold at every sufficiently large real \(R\). It permits hard observations at all those sites. In that experiment,
\[
 \mathcal J_R=O(R^{-1}),\qquad
 \frac{\mathcal J_R}{\delta_R}=O(m_R^2)\longrightarrow0,
 \qquad
 m_R=m_c(W_R/C_R).
 \tag{HO3}
\]
The last estimate also holds for every observation geometry satisfying the uniform hypotheses, with no bound on the number of sites or total local reliability. Countably many physical sites and complete same-site records are permitted.

B15 FI supplied an actual-posterior bound by revealing two FK partitions, and peer 3.3.2 RS subsequently obtained the stronger general budget \(s_*^2(\mathcal B^2+\mathcal B)\) by revealing raw spins after independent erasure. Those results are retained with their own authorship. The proof here uses the original finite observation polynomial directly and exploits its distinct-site geometry. No FK or raw-spin revelation appears. This note does not prove that records outside the geometric regime capture a positive fraction of the physical deficit.

## 2. Original experiment and uniform constants

Start on any finite free zero-field ferromagnetic pair Ising graph with finite nonnegative couplings. Let \(w_x\ge0\), not all zero, and let \(\sigma,\tau\) be two independent copies of that original law. Define
\[
 X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,\quad
 C=EX^2,\quad H=XX'/C,\quad q_i=\sigma_i\tau_i,
\]
\[
 F_i=E(X\sigma_i),\quad u_i=F_i/\sqrt C,\quad s_i=u_i^2.
 \tag{HO4}
\]
Thus \(EH=0\) and \(EH^2=1\). Sources can meet observation sites; their repeated physical labels in moment expansions remain included.

At each distinct physical site \(i\in I\), the entire local record has balanced symmetric kernel
\[
 K_i(dy\mid q_i)=(1+q_iT_i(y))\mu_i(dy),\qquad
 |T_i|\le1,\qquad
 \varepsilon_i=\int T_i^2\,d\mu_i\in[0,1].
 \tag{HO5}
\]
The distribution of \(T_i\) under \(\mu_i\) is symmetric. Noises are independent conditionally on the original spins, and each kernel depends only on its stated \(q_i\) before source averaging. Hard observations have \(T_i=q_i\) and \(\varepsilon_i=1\). FI's direct Gaussian overlap channel and its physical magnitude-retaining paired quotient are included at every strength. Repeated records must first be grouped at their actual physical site, using that complete local kernel and its actual reliability.

Fix deterministic constants \(\rho,L\) such that
\[
 0<\rho<1/\sqrt3,\qquad
 L<2(1-\rho^2)\log2,\qquad
 \max_i\sum_{j\ne i}G_I(i,j)\le\rho,\qquad
 \operatorname{Tr}A^2\le L.
 \tag{HO6}
\]
Here \(L\ge0\), and \(\rho\) may be a strict upper bound rather than the exact row maximum. The case \(A=0\) is therefore included. Set \(a=\max_{i\ne j}A_{ij}\), with \(a=0\) for at most one observed site. Empty observations have zero source energy and require no ratio.

For explicit constants put
\[
 d_0=2-\exp\!\left(\frac{L}{2(1-\rho^2)}\right)>0,
 \quad h=1-\rho^4,\quad j=\rho^2L,\quad
 Z_*=\exp\!\left(\frac{j}{2h}\right),
\]
\[
 Q_*=
 (1+j/h)^3+
 \frac{6j}{h^2}(1+j/h)+
 \frac{4j(1+\rho^4)}{h^3},
\]
\[
 C_o=\frac{Z_*Q_*-1}{\rho^2},\qquad
 C_v=\frac{Z_*-1}{\rho^2},\qquad
 C_4=\frac{\exp\!\left(\frac{9\rho^2L}{2(1-9\rho^4)}\right)-1}{\rho^2},
\]
\[
 K_0=\frac{Z_*Q_*}{d_0},\qquad
 K_1=\frac{2}{d_0}(C_o+\sqrt3\,C_4).
 \tag{HO7}
\]
The restriction \(\rho<1/\sqrt3\) makes \(1-9\rho^4>0\). Every constant is finite, nonnegative, and independent of graph size, source support, observation count and channel strength. The constants are not optimized.

**Theorem 1.** In the actual experiment HO4–HO6, let \(\mu_{\rm ref}=\bigotimes_i\mu_i\), \(g(Y)=E(H\mid Y)\), and \(A_e=\sum_i\varepsilon_i s_i^2\). Then
\[
 d_0\le\frac{dP_Y}{d\mu_{\rm ref}}\le2-d_0,
 \qquad
 \chi^2(P_Y\Vert\mu_{\rm ref})\le C_v a^2,
 \qquad
 \|P_Y-\mu_{\rm ref}\|_{\rm TV}\le\tfrac12\sqrt{C_v}\,a.
 \tag{HO8}
\]
Total variation here is supremum over events. In the same original normalization,
\[
 \boxed{\quad
 \mathcal J(Y)=E g(Y)^2\le\min\{1,K_0A_e\},\qquad
 \|g-\ell\|_{L^2(P_Y)}^2\le K_1a^2A_e.
 \quad}
 \tag{HO9}
\]
Moreover
\[
 \frac{A_e}{1+\rho a}\le\mathcal J(Y),
\]
\[
 \left|\frac{\mathcal J(Y)}{A_e}-1\right|
 \le \rho a+2\sqrt{K_1}\,a\sqrt{1+\rho a}+K_1a^2
 \quad\text{if }A_e>0.
 \tag{HO10}
\]
If \(A_e=0\), the complete predictor is zero. If \(a=0\), its exact value is \(\ell\) and its energy is exactly \(A_e\).

The theorem also holds for the prescribed infinite free state, every fixed nonnegative summable source and countably many independent physical-site records satisfying HO6 on all finite restrictions. Section 7 gives the passages and an actual infinite-reference density. No density with respect to an infinite product is assumed in advance.

## 3. The exact observation polynomial and its original coefficients

For \(B\subset I\), put
\[
 \sigma_B=\prod_{i\in B}\sigma_i,\qquad
 m_B=E\sigma_B,\qquad
 U_B=E(X\sigma_B)/\sqrt C,\qquad
 T_B=\prod_{i\in B}T_i.
\]
The empty correlation is one. Original spin flip makes \(m_B=0\) at odd cardinality and \(U_B=0\) at even cardinality. Expanding the actual product kernel gives the finite identities
\[
 D(Y)=\frac{dP_Y}{d\mu_{\rm ref}}=
 \sum_{\substack{B\subset I\\|B|\ {\rm even}}}m_B^2T_B,
\qquad
 N(Y)=D(Y)g(Y)=
 \sum_{\substack{B\subset I\\|B|\ {\rm odd}}}U_B^2T_B.
 \tag{HO11}
\]
Both formulas use the original independent replicas. In particular,
\[
 \mathcal J(Y)=\int\frac{N^2}{D}\,d\mu_{\rm ref}
\]
once the strictly positive bound for \(D\) is proved below. No reference-product numerator is identified with this posterior norm.

For an even subset \(B\), let \(h_B\) be the sum of \(\prod_{\{i,j\}}A_{ij}\) over its perfect matchings, and set \(h_\varnothing=1\). Distinct observation labels have no self pairing. DL7 and DL9, with their complete retained proofs and reviews, give
\[
 0\le m_B\le h_B,\qquad
 0\le U_B\le b_B:=\sum_{i\in B}u_i h_{B\setminus\{i\}}
 \quad(|B|\ {\rm odd}).
 \tag{HO12}
\]
The source contraction in the second formula contains the full \(F_i\). If a source label coincides with \(i\), its \(G_{ii}=1\) contribution is already in \(F_i\); it is not removed. Grouping repeated records before constructing \(I\) is essential for this use of distinct subsets.

The elementary row recursion for perfect matchings proves
\[
 h_B\le\rho^{|B|/2},\qquad
 h_B\le a\,\rho^{|B|/2-1}\quad(B\ne\varnothing).
 \tag{HO13}
\]
For the first inequality, select one vertex, sum its incident matching edge, and use the row bound after applying induction to the rest. For the second, start from the two-vertex estimate \(h_{\{i,j\}}\le a\), then use the identical recursion. This keeps the factor \(a\) at the last pair while each earlier matching choice costs at most \(\rho\).

## 4. A positive cycle majorant, without a Gaussian law for \(A\)

For \(0\le z<1/\rho\), define
\[
 Z(z)=\exp\!\left\{\sum_{k\ge1}
              \frac{z^{2k}\operatorname{Tr}(A^{2k})}{2k}\right\}
      =\det(I-z^2A^2)^{-1/2}.
 \tag{HO14}
\]
The symmetric, entrywise nonnegative matrix \(A\) need not be positive semidefinite. Its operator norm is at most \(\rho\), so this determinant is positive on the stated interval. The determinant in HO14 is an algebraic generating function; no centered Gaussian vector with covariance \(A\) is introduced.

There is a coefficientwise, nonnegative majorization
\[
 \sum_{\substack{B\subset I\\|B|\ {\rm even}}}
       z^{|B|}h_B^2\ \preceq\ Z(z).
 \tag{HO15}
\]
To prove it, superpose the two perfect matchings counted by \(h_B^2\), retaining their two colors. Every component is a double edge on two vertices, or a simple even cycle of length at least four. A double edge has weight \(A_{ij}^2\); a longer uncolored cycle has weight twice the product of its edges, from the two alternating colorings.

In \(\operatorname{Tr}A^2/2\), a double edge appears with precisely coefficient one. In \(\operatorname{Tr}A^{2k}/(2k)\), an unoriented simple cycle of length \(2k\ge4\) appears with coefficient two: its two directions and \(2k\) starting points account for the factor. Expanding the exponential counts every unordered collection of vertex-disjoint such cycles with exactly the product of these weights. The exponential additionally permits repeated vertices, repeated cycles and other closed walks, all with nonnegative coefficients. Keeping just the disjoint simple-cycle collections proves HO15. No probability is assigned to a repeated-edge walk.

Since \(A^2\) has nonnegative eigenvalues with sum at most \(L\),
\[
 Z(z)\le
 \exp\!\left(\frac{z^2L}{2(1-z^2\rho^2)}\right).
 \tag{HO16}
\]
Indeed \(-\log(1-t)\le t/(1-t)\) for \(0\le t<1\).

Equations HO11, HO12 and HO15 imply, uniformly for every local output,
\[
 |D-1|
 \le \sum_{\substack{B\ne\varnothing\\|B|\ {\rm even}}}m_B^2
 \le Z(1)-1
 \le1-d_0.
 \tag{HO17}
\]
This proves both density bounds in HO8 before estimating any source numerator. The complete true denominator has been paid.

For the sharper \(L^2\) density estimate, orthogonality of the products \(T_B\) under the product reference and HO13 give
\[
 \|D-1\|_2^2
 =\sum_{\substack{B\ne\varnothing\\|B|\ {\rm even}}}
      m_B^4\prod_{i\in B}\varepsilon_i
 \le\frac{a^2}{\rho^2}
      \sum_{\substack{B\ne\varnothing\\|B|\ {\rm even}}}
          \rho^{|B|}h_B^2
 \le C_v a^2.
 \tag{HO18}
\]
This is the chi-square assertion in HO8, and Cauchy–Schwarz gives its total-variation assertion. The bound does not require the total number of physical records or their total reliability to be finite in the later countable passage.

## 5. Sum every odd subset while retaining one squared source allocation

Let \(\Theta=z\,d/dz\). For \(n=|B|\) odd, the elementary inequality
\((\sum_{i=1}^n x_i)^4\le n^3\sum_i x_i^4\), with \(x_i\ge0\), and HO13 give
\[
 U_B^4\le
 n^3\rho^{n-1}
 \sum_{i\in B}s_i^2h_{B\setminus\{i\}}^2.
 \tag{HO19}
\]
For \(n\ge3\), keep the last-pair factor from the second bound in HO13:
\[
 U_B^4\le
 n^3a^2\rho^{n-3}
 \sum_{i\in B}s_i^2h_{B\setminus\{i\}}^2.
 \tag{HO20}
\]
These bounds use \(h^4\le\rho^{n-1}h^2\), or \(h^4\le a^2\rho^{n-3}h^2\), on the even set \(B\setminus\{i\}\). At \(n=1\), \(U_{\{i\}}^2=s_i\) exactly.

For any deterministic amplitudes \(r_i\in[0,1]\), set \(A_r=\sum_i r_i^2s_i^2\). Because \(\prod_{j\in B}r_j^2\le r_i^2\), HO15 gives the coefficientwise bound
\[
 \sum_{\substack{B\subset I\\|B|\ {\rm odd}}}
 z^{|B|}
 \sum_{i\in B}s_i^2h_{B\setminus\{i\}}^2
 \prod_{j\in B}r_j^2
 \ \preceq\ z A_r Z(z).
 \tag{HO21}
\]
The polynomial on the left excludes \(i\) from its matched vertices. The right side additionally allows cycles through \(i\), which only adds nonnegative terms. Its degree-one coefficient is exactly \(A_r\), so this term can also be subtracted on both sides.

Define \(N_r(\zeta)\) by putting \(T_i=r_i\zeta_i\) in HO11, for independent uniform signs \(\zeta_i\). Its degree-one part is \(\ell_r=\sum_i s_i r_i\zeta_i\). Orthogonality, HO19–HO21 and nonnegative coefficients imply
\[
 \|N_r\|_2^2
 \le\frac{A_r}{\rho}\,[\Theta^3(zZ(z))]_{z=\rho},
\]
\[
 \|N_r-\ell_r\|_2^2
 \le\frac{a^2 A_r}{\rho^3}
         [\Theta^3(zZ(z)-z)]_{z=\rho}.
 \tag{HO22}
\]
All these sums are finite polynomials; the convergent series is only their majorant.

For completeness, put \(B(z)=\log Z(z)\), \(x=z^2\rho^2\), \(t=z^2L\), \(h_z=1-x\). Differentiating its nonnegative eigenvalue series yields
\[
 \Theta B\le t/h_z,\quad
 \Theta^2 B\le2t/h_z^2,\quad
 \Theta^3 B\le4t(1+x)/h_z^3.
\]
The exact derivative identity is
\[
 \Theta^3(zZ)
 =zZ\{(1+\Theta B)^3+
          3(1+\Theta B)\Theta^2B+\Theta^3B\}.
\]
At \(z=\rho\), HO7 and HO16 consequently give
\[
 \|N_r\|_2^2\le Z_*Q_* A_r,\qquad
 \|N_r-\ell_r\|_2^2\le C_o a^2 A_r.
 \tag{HO23}
\]
The subtracted degree-one derivative is exactly \(\rho\); this explains the \(-1\) in \(C_o\). The three derivatives, their factors and the power \(\rho^{-2}\) are all retained.

The same calculation with products \(\varepsilon_i\) directly proves \(\int N^2d\mu_{\rm ref}\le Z_*Q_*A_e\). Dividing by the lower bound \(d_0\) for the true density gives the first inequality in HO9. The cap one is \(EH^2=1\).

## 6. Complete posterior approximation, including arbitrary local strengths

The reference-symmetric sufficient statistic admits an elementary amplitude representation. Let \(r_i=|T_i|\). Under the balanced reference, conditionally on \(r_i>0\), its sign is a uniform sign \(\zeta_i\); when \(r_i=0\), adjoin an independent fair sign which carries no information. Conditional on \(q_i,r_i\), the sign output has probability
\[
 P(\zeta_i=\zeta\mid q_i,r_i)
 =\frac{1+q_i r_i\zeta}{2}.
 \tag{HO24}
\]
The amplitude distribution is independent of \(q_i\), since the two sign probabilities add to one. Across sites the amplitudes are independent and independent of both original spin fields. Conditional on all amplitudes, the actual sign density is precisely \(D_r(\zeta)\), with the original source and variance unchanged. Its normalization is one. Any additional raw-output information beyond its sufficient statistic is ancillary for the spins and target.

A short two-point estimate controls the fourth moment needed for the product with \(D_r-1\). For every real multilinear sign polynomial \(f=\sum_B\widehat f_B\zeta_B\),
\[
 \|f\|_4^2\le\sum_B3^{|B|}\widehat f_B^2.
 \tag{HO25}
\]
Here is a self-contained induction. Write \(f=g+\zeta_n h\). Averaging that sign gives \(E f^4=Eg^4+6Eg^2h^2+Eh^4\). If the inductive weighted coefficient sums are \(A_g,A_h\), Cauchy–Schwarz bounds this by \(A_g^2+6A_gA_h+A_h^2\le(A_g+3A_h)^2\). The last quantity is exactly the square of the required weighted coefficient sum. The constant-polynomial base is immediate. This is the classical Boolean two-point hypercontractive estimate, proved here rather than assumed.

Use HO25 on \(D_r-1\), then HO13 and HO15:
\[
 \|D_r-1\|_4^2
 \le\sum_{\substack{B\ne\varnothing\\|B|\ {\rm even}}}
        3^{|B|}m_B^4\prod_{i\in B}r_i^2
 \le\frac{a^2}{\rho^2}\,[Z(3\rho)-1]
 \le C_4a^2.
 \tag{HO26}
\]
The evaluation \(3\rho<1/\rho\) is why the stated row bound is smaller than \(1/\sqrt3\). For the degree-one score, direct fourth-moment pairing gives
\[
 \|\ell_r\|_4^2\le\sqrt3\,A_r.
\]
The actual conditional squared error is
\[
 E_{P_r}|N_r/D_r-\ell_r|^2
 =E_{\rm unif}\frac{|(N_r-\ell_r)-(D_r-1)\ell_r|^2}{D_r}
\]
\[
 \le\frac2{d_0}
   \left(\|N_r-\ell_r\|_2^2+
          \|D_r-1\|_4^2\|\ell_r\|_4^2\right)
 \le K_1a^2A_r.
 \tag{HO27}
\]
Averaging the independent amplitudes gives \(E A_r=A_e\), proving the second inequality in HO9 for the complete original record. This amplitude step is needed: a general symmetric statistic \(T_i\) can have a rare hard value, and a fourth-moment estimate using only its variance as if it were a rescaled Rademacher would be incorrect.

The source-score contraction and its actual covariance are exactly
\[
 E(H\ell)=A_e,\qquad
 E\ell^2=A_e+\sum_{i\ne j}
       \varepsilon_i\varepsilon_j s_i s_jG_I(i,j)^2.
\]
The nonnegative matrix \(A\circ A\) has row sum at most \(a\rho\). Applying its operator bound to \((\sqrt{\varepsilon_i}s_i)_i\), with the additional diagonal factors \(\sqrt{\varepsilon_i}\le1\), gives
\[
 A_e\le E\ell^2\le(1+a\rho)A_e.
 \tag{HO28}
\]
The variational lower bound \(\mathcal J\ge E(H\ell)^2/E\ell^2\) proves HO10's first line. Writing \(g=\ell+(g-\ell)\), Cauchy–Schwarz and HO27–HO28 prove its explicit absolute relative error. All its expectations use the actual output law.

## 7. Source contraction, infinite volume and complete records

There is a useful original-source contraction independent of observation count:
\[
 \sum_{i\in I}s_i\le1+\rho,\qquad
 A_e\le(1+\rho)\max_{i\in I}s_i.
 \tag{HO29}
\]
For the proof put \(S=\sum_i u_i^2\) and \(Q=\sum_i u_i\sigma_i\). Then \(E[(X/\sqrt C)Q]=S\). Cauchy–Schwarz and \(G_I=I+A\) give
\[
 S^2\le EQ^2=u^{\mathsf T}G_Iu
 \le(1+\rho)S.
\]
Divide when \(S>0\); the case \(S=0\) is immediate. This is the familiar source Gram contraction, with the full spin norm bounded by \(1+\rho\), not by a number below one. It works without inverting a covariance. Thus
\[
 \mathcal J(Y)\le K_0(1+\rho)\max_{i\in I}s_i.
 \tag{HO30}
\]
This conclusion can remain useful when \(\sum_i\varepsilon_i\) or the number of hard sites is infinite.

For a fixed finite source and finite physical observer, the first-root correlation recursion and all coefficients pass through the prescribed critical free-box limit. Entrywise GKS bounds every finite-box off-diagonal matrix by its limiting counterpart, so HO6 holds with the same constants if it holds in the limiting original state. The finite output density and source numerator are finite polynomials with convergent coefficients; the uniform \(d_0>0\) makes every displayed posterior passage legitimate.

Next restore a fixed nonnegative summable source \(w\). If \(w^{(K)}\) is a finite truncation with tail mass \(\eta_K\), then \(|X-X^{(K)}|\le\eta_K\), \(C_K\to C>0\), and \(X^{(K)}(X')^{(K)}/C_K\to H\) uniformly. The source-free geometry and output kernel are unchanged. Conditional projections converge in \(L^2\), while every fixed finite collection of \(F_i,s_i\) converges. Hence all finite-observer assertions pass with the actual full \(C\).

For a countable physical observer assume HO6 on every finite restriction, with common \(\rho,L\); every maximum in the bounds is then interpreted as a supremum. HO29 bounds every finite partial sum of \(s_i\), so \(\sum_i s_i\le1+\rho\) and \(A_e<\infty\) automatically. For any finite difference of score sums, HO28 bounds its \(L^2(P_Y)\) norm squared by \((1+a\rho)\) times the corresponding tail of \(A_e\). The scores therefore converge in \(L^2\) to a well-defined \(\ell(Y)\). The original source posterior is the \(L^2\) limit of its finite-record conditional expectations. Passing HO9–HO10 gives the complete-record conclusions, including the approximation error.

The density assertion also has an actual countable meaning here. Under the countable product reference, finite-prefix densities \(D_n\) are a consistent martingale and satisfy \(d_0\le D_n\le2-d_0\). They converge in \(L^2\) and almost surely to \(D_\infty\), with the same bounds and expectation one. This density has all the actual finite output marginals, hence defines the actual complete record law. HO18 passes in \(L^2\), proving HO8 for that law. An infinite reference density is a consequence of the geometric bound, rather than an additional premise.

Complete repeated observations at a single physical site remain one binary-input experiment. Its balanced reference is the average of its two actual output laws, and its sufficient statistic is their normalized difference. Finite groups and then the bounded posterior martingale give the complete same-site statistic, its symmetry and its reliability. The covariance geometry counts that site once. Creating fictitious zero diagonal entries between repeated physical copies would be wrong.

The schedule is prescribed, or consists of independent metadata conditioned on first. The argument does not treat spin-adaptive cross-site policies: their output kernel need not be the product in HO11. No claim about an original NS current transcript follows from this observation theorem.

## 8. An actual critical window with order \(R\) hard sites

Use the prescribed infinite critical nearest-neighbor free state on \(\mathbb Z^3\), and retain exactly
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad C_R=EX_R^2,\quad
 \delta_R=\frac{3C_R^2-EX_R^4}{2C_R^2},
\]
\[
 \lambda_R=E(X_R\sigma_0),\quad
 s_{*,R}=\lambda_R^2/C_R,\quad
 W_R=\sum_xw_R(x),\quad
 m_R=m_c(W_R/C_R).
 \tag{HO31}
\]
The retained Gaussian envelope and magnetic-continuity results, proved in WS/MR/LC, give at every sufficiently large real \(R\)
\[
 \sup_xs_x=s_{*,R}\le C_{\rm src}/R,\qquad
 \frac{\delta_R}{s_{*,R}}
 \ge\frac{3a_R^2}{4m_R^2},\qquad
 a_R=\frac{C_R}{\lambda_RW_R}\ge\vartheta_0>0,\qquad
 m_R\to0.
 \tag{HO32}
\]
The symbol \(a_R\) in this inherited source-envelope ratio is distinct from the maximum observation correlation \(a\) in HO6. No power law for either quantity is assumed.

Consequently every possibly countable family of local observations satisfying HO6 with common constants obeys
\[
 \boxed{\quad
 \mathcal J_R(Y_R)\le\frac{K_0(1+\rho)C_{\rm src}}R,\qquad
 \frac{\mathcal J_R(Y_R)}{\delta_R}
 \le\frac{4K_0(1+\rho)}{3\vartheta_0^2}\,m_R^2
 \longrightarrow0.
 \quad}
 \tag{HO33}
\]
This is independent of total reliability. It controls the full odd posterior, so any positive certificate obtained by subtracting an even explained variance is at most the same vanishing fraction. It gives no upper bound on the physical \(\delta_R\).

The hypotheses have a concrete within-window realization. The established infrared estimate is
\[
 0\le G(x)\le C_{\rm IR}/|x|_\infty\quad(x\ne0).
 \tag{HO34}
\]
It is the classical infrared/Messager–Miracle-Solé input restated in Duminil-Copin–Panis, arXiv:2404.05700v2, equation (1.6). That equation and its model conventions were reopened directly; a new proof of the external infrared theorem is not claimed.

Fix \(\rho_0=1/4\), \(L_0=1/8\), and choose one sufficiently small \(\upsilon>0\) so that
\[
 312C_{\rm IR}\upsilon\le\rho_0,\qquad
 22464C_{\rm IR}^2\upsilon^2\le L_0.
\]
For every sufficiently large real \(R\), put
\[
 M_R=\lfloor(\upsilon R)^{1/3}\rfloor,\qquad
 d_R=\lfloor R/(2M_R)\rfloor,\qquad
 I_R=\{d_Rk:k\in\mathbb Z^3,\ |k|_\infty\le M_R\}.
 \tag{HO35}
\]
Then \(M_R\ge1\), \(d_R\ge R/(4M_R)\), every site lies in \([-R/2,R/2]^3\), and
\[
 N_R=(2M_R+1)^3\sim8\upsilon R,\qquad
 d_R\asymp R^{2/3}.
\]
These are deterministic sites; their choice sees no spins, source insertions or current history.

The shell \(|k|_\infty=l\) contains \(24l^2+2\le26l^2\) vertices. For a row of \(I_R\), differences have \(1\le l\le2M_R\). Therefore
\[
 \max_i\sum_{j\ne i}G(i,j)
 \le \frac{26C_{\rm IR}}{d_R}
            \sum_{l=1}^{2M_R}l
 \le312C_{\rm IR}\upsilon,
\]
\[
 \max_i\sum_{j\ne i}G(i,j)^2
 \le\frac{52C_{\rm IR}^2M_R}{d_R^2}
 \le\frac{832C_{\rm IR}^2\upsilon}{R},
\]
\[
 \operatorname{Tr}A_R^2
 \le22464C_{\rm IR}^2\upsilon^2,\qquad
 a_{\rm obs}(R)\le4C_{\rm IR}\upsilon^{1/3}R^{-2/3}.
 \tag{HO36}
\]
The number bound used in the trace line is \(N_R\le27M_R^3\le27\upsilon R\). Thus HO6 holds uniformly with \(\rho_0,L_0\).

In particular, hard overlaps at all \(N_R\) sites satisfy
\[
 \left\|E(H_R\mid q_{I_R})-\sum_{i\in I_R}s_iq_i\right\|_2^2
 \le O(R^{-4/3})\sum_{i\in I_R}s_i^2,
\]
\[
 \boxed{\quad
 \mathcal J_R(q_{I_R})
 =\left(\sum_{i\in I_R}s_i^2\right)
    [1+O(R^{-2/3})].
 \quad}
 \tag{HO37}
\]
The error is relative to that exact original-source allocation, which is positive. Since \(F_R(x)\ge\lambda_Rw_R(x)\) and \(|x|_\infty\le R/2\),
\[
 e^{-3/2}N_Rs_{*,R}^2
 \le\sum_{i\in I_R}s_i^2
 \le N_Rs_{*,R}^2.
 \tag{HO38}
\]
There is no assumed asymptotic power for \(s_{*,R}\). Equations HO33 and HO37 establish the claimed absolute and relative vanishing, including the full nonlinear remainder, at a hard query count proportional to \(R\). The actual entire output law also has total variation \(O(R^{-2/3})\) from its independent balanced reference. For varying strengths, replace the allocation in HO37 by \(\sum_i\varepsilon_i s_i^2\); the same relative error is uniform whenever this allocation is positive.

## 9. Retaining the same random-domain comparison

Let \(S\) be any nonempty finite induced free domain from the original unit's spatial comparison. It has its own \(C_S,F_S,s_{*,S},\delta_S\), while \(r_S=C_S/C_R\). Observe any set whose original full-state geometry satisfies HO6, restricted to \(S\). Entrywise GKS preserves HO6 on its actual free covariance.

For \(r_S\ge\eta\), with fixed \(0<\eta<1\), and \(2m_R\le\eta\), LC13 gives
\[
 \delta_S/s_{*,S}\ge3r_S^2a_R^2/(4m_R^2).
\]
Using the source contraction HO29 in that same finite-domain experiment yields
\[
 \frac{\mathcal J_S(Y)}{\delta_S}
 \le\frac{4K_0(1+\rho)m_R^2}{3r_S^2a_R^2}
 \le\frac{4K_0(1+\rho)m_R^2}{3\eta^2\vartheta_0^2}.
 \tag{HO39}
\]
This uses one factor \(s_{*,S}\) after the actual Gram contraction. It does not substitute the two-response unweighted count bound or its different power of \(r_S\).

For the unchanged six-face domain \(S_n\) made from one vacuum current, MR/LC's retained estimate is
\[
 {\bf P}^{\varnothing}(r_{S_n}<\eta)
 \le\frac{KR}{(1-\eta)n},\qquad n\ge8R.
\]
Consequently the probability that the ratio in HO39 exceeds its displayed final threshold is at most that same quantity. The empty-domain ratio is assigned zero. If \(n(R)/R\to\infty\), the ratio tends to zero in the actual current probability through all real \(R\). The conditional observations use fresh ordinary free spins on the realized domain, with no feedback into the current law. They are not relabeled as a posterior of the sourced-current exploration, and no mixed-law Binder cumulant is used.

## 10. Attribution, failed directions and remaining work

The new theorem is a complete original-overlap posterior estimate and approximation in the explicitly restricted geometric regime. Its proof combines the retained all-order Wick source coefficients with the positive cycle majorant, pays the actual full denominator, and retains only one squared source allocation after summing all odd degrees. The maximum off-diagonal correlation controls both the full-law approximation and the full-posterior remainder. The critical construction uses only the established infrared upper bound and the original full Gaussian source.

The zero diagonal in HO1 is justified by distinct observed labels in the finite polynomial. It is not a covariance substitution. In particular \(G_I=I+A\) still has operator norm at least one for a nonempty hard observation, which lies outside SOA's strict spin-operator domain at unit reliability. No SOA channel weakening, copied covariance or denominator estimate is silently reused. The source Gram contraction in HO29 is standard and is already used in this unit's SOC/LC context; it is not claimed as a new linear-algebra result. Boolean hypercontractivity and matching/cycle enumerations likewise have classical origins; all particular inequalities needed here are proved explicitly.

The actual B16 fixed-ref intake includes the full peer RS main and complete review. RS already supplies the raw-spin improvement over FI, including a separate adaptive total-variation budget. An initial raw-spin route in this branch was stopped after that read; it is not presented as a new result. RS's general reliability bound and the present geometry-sensitive bound have different hypotheses. No sharp observation threshold, universal advantage over every RS or SOA regime, or success beyond the present geometric domain is claimed.

The full NLC main and review were read at the same fixed ref. That exact finite induced-cubic construction proves that nonlocal q-only compression can increase the odd-minus-even explained-energy difference beyond the physical deficit. The present proof preserves the independent local-coordinate likelihood and only uses nonnegative odd information for its upper bound. It neither repeats the NLC counterexample nor extends a coordinate deficit certificate to arbitrary compressed records.

Four other sparse-observation manuscripts were inspected in their actual first 5,500 characters for deduplication. They concern raw-spin complete linear or cubic prediction, some under additional two-point scaling hypotheses. Their unread remainder and unfetched reviews are not adopted as premises. The actual QVL main and SRT main were read for route comparison; their fetched reviews were not read in this branch, and no QVL or SRT theorem is used in HO1–HO39.

The full original target remains open. In particular, a record outside HO6 may have nontrivial nonlinear information; no estimate for that regime is obtained here. The even-posterior payment at useful larger geometry, a fixed Binder floor, pure-power normalization, full real-mesh and all Schwartz mixed-moment convergence, OS/clustering and full Möbius covariance remain unpaid.

### New finite verification

One fixed induced \(2\times3\) cubic-lattice ladder, with seven nonuniform positive finite couplings and positive source weights \(1,\ldots,6\), was checked using exact rational arithmetic. The check enumerates its 64 original spin states, 4,096 independent original spin pairs and all 64 hard-overlap atoms. It also tests one fixed mixed-channel design through eight independent-amplitude cases and 512 sign atoms. This design includes a rare hard erasure, a binary symmetric channel, random channel strength and the exact grouping of two repeated records at one physical site. The grouped reliability is \(11/35\).

Every actual density and source insertion is obtained both by a spin-pair enumeration followed by the coordinate stochastic kernels and by the original moment polynomial. The program verifies equality between these independently computed quantities, all finite matching and retained-source inequalities, the square-free cycle coefficients through degree six, source Gram contraction, the actual \(N^2/D\) energy, the complete posterior error, the chi-square bound and the conditional fourth-moment bounds. All assertions use exact fractions; conservative rational constants obtained from \(e^x\le(1-x)^{-1}\) and \(\sqrt3\le2\) dominate the theorem constants.

The single execution passed. For the hard experiment, \(\mathcal J\approx0.2794747694\), \(A_e\approx0.2794987858\) and the squared posterior error divided by \(A_e\) is approximately \(2.064\times10^{-8}\). For the mixed experiment, \(\mathcal J\approx0.2495211484\), \(A_e\approx0.2495310297\) and that ratio is approximately \(5.724\times10^{-9}\). The saved output preserves hashes of the exact fractions as well as numerical summaries. The program was not rerun; it is one new finite risk check, not a critical-model simulation or a replacement for the general proof.

### Exact source and verification record

* [DL all-order source coefficients](allocation-directional-laplace.md) and [complete retained review](../msg/allocation-directional-laplace-review.md): both fully read; DL7, DL9 and their original-source repeated-label scope are adopted.
* [FI original complete posterior and channel setup](batch15-posterior-fk-incidence.md) and [complete review](../msg/batch15-posterior-fk-incidence-review.md): both fully read; channel/source construction and countable grouping are retained, while its FK enhancement is not a premise of the new estimate.
* [LC original relative deficit](batch15-relative-deficit-capture.md) and [complete review](../msg/batch15-relative-deficit-capture-review.md): both fully read; HO32 and HO39 retain its proved scope, exact state, magnetic modulus and domain prescription.
* [B16 NLC exact-string intake](../input/batch16-posterior-peer-intake.json), [RS and route-comparison intake](../input/batch16-posterior-raw-spin-intake.json), [sparse-title deduplication intake](../input/batch16-posterior-sparse-intake.json), and [source ledger](../input/batch16-posterior-source.json): actual immutable source strings, hashes, canonical/original distinctions and full versus partial reading.
* Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), 10 January 2025, introductory model and equation (1.6): freshly reopened primary scope. Its classical infrared ancestry remains credited.
* [Author development and failure record](../msg/batch16-posterior-development.md) and [new finite check](../check/batch16-posterior-off-diagonal.py), with its [saved output](../check/batch16-posterior-off-diagonal.json): a separate finite coefficient/posterior verification. No inherited checker or old nonmonotonicity example is replayed. The analytic proof and its critical geometry, rather than a finite enumeration, establish the theorem.
