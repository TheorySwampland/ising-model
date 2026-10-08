# Binder-sensitive response through the complete quintic observation space

Date: 2026-10-08 UTC. Ising 3.3.4, twelfth batch, observation investigator. Author proof prepared for a complete non-author review; no review verdict is asserted in this version.

The original full Gaussian bulk source, the exact rational independent Bernoulli mask, and every mask-dependent polynomial coefficient are retained. On the same square-root contact sequence used by peer SB, the complete degree-at-most-five advantage over complete linear prediction satisfies
\[
 \frac{\mathcal Q_{\le5,R,\alpha}-\mathcal Q_{\le1,R,\alpha}}
 {\alpha^3V_R}\le C(\delta_R^{2/3}+R^{-1}),
 \qquad 0<\alpha\le\alpha_0.
 \tag{BQ0}
\]
The scale threshold and constants are independent of \(\alpha\); there is no lower strength threshold. This is a Binder-sensitive extension of the already proved complete cubic bound. It is an upper bound on the first two nonlinear layers, not a nonzero fourth amplitude or a full posterior theorem.

The strengthened exponent uses only the established **pure-spin, zero-field sixth Ursell sign**, stated as (6) in Camia–Jiang–Newman (CJN), together with the positive-source Lee–Yang product already repaired and independently reviewed in this unit. No coupling derivative inequality or sign for a projected residual is used. A separate proof which does not use a sixth-cumulant sign gives
\[
 \frac{\mathcal Q_{\le5,R,\alpha}-\mathcal Q_{\le1,R,\alpha}}
 {\alpha^3V_R}
 \le C\{\delta_R^{2/3}+\alpha^2\delta_R^{1/2}+R^{-1}\}.
 \tag{BQ0a}
\]
This weaker alternative already gives vanishing for every strength schedule when \(\delta_R\to0\) on these scales. Both arguments avoid the withdrawn literal higher-order actual-spectator expression in ADC v4 (6.44).

## 1. Exact experiment and credited inputs

All spin expectations below are in the prescribed infinite-volume critical free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\). Finite identities are first proved in finite original pair-ferromagnets and passed to this state in the order specified in §10. Set
\[
\begin{gathered}
G(x-y)=E[\sigma_x\sigma_y],\qquad
w_x=\exp(-|x|_2^2/(2R^2)),\qquad W=\sum_xw_x,\\
X=\sum_xw_x\sigma_x,\qquad F_i=E[X\sigma_i],
\qquad \lambda=F_0,\qquad V=EX^2,\\
U_4(x_1,x_2,x_3,x_4)=-\kappa_4(\sigma_{x_1},\ldots,\sigma_{x_4}),
\qquad D=-\kappa_4(X),\qquad \delta=D/(2V^2),\\
\mu_x=w_x/W,\qquad k(x,y)=\frac W\lambda G(x-y).
\end{gathered}
\tag{BQ1}
\]
Here \(\mu\) is a deterministic probability measure on the full **three-dimensional bulk lattice**. Neither \(\lambda\) nor \(\mu\) is the plane normalization appearing in this unit's OC/MC/RC work. The scalar \(D\) contracts four copies of exactly the same \(w\). Nonnegativity of \(U_4\), including repeated marks, gives \(D>0\) at every finite \(R\); \(EX^4\ge V^2\) gives \(0<\delta\le1\). The estimates also make sense at \(\delta=0\) by continuity.

Independently of the spins, choose the original mask
\[
 \pi_i=P(\xi_i=1)=
 \frac{\alpha w_i/\lambda}{1+\alpha w_i/\lambda},
 \qquad B=\{i:\xi_i=1\}.
 \tag{BQ2}
\]
All presence and absence flags are known. The mask is finite almost surely since \(\sum_i\pi_i\le\alpha W/\lambda<\infty\). For each realized mask, \(P_{\le d,B}\) is projection in the actual spin \(L^2\) space onto all raw monomials of degree at most \(d\), with \(\sigma_i^2=1\) reduced. Define
\[
 \mathcal Q_{\le d,R,\alpha}=E_B\|P_{\le d,B}X\|_2^2,\qquad
 \Delta_{3,B}=\|P_{\le3,B}X\|_2^2-\|P_{\le1,B}X\|_2^2,
\]
\[
 \Delta_{5,B}=\|P_{\le5,B}X\|_2^2-\|P_{\le3,B}X\|_2^2.
 \tag{BQ3}
\]
The spaces include arbitrary measurable mask-dependent coefficients, but the coefficients do not depend on the spin values being predicted. Spin-flip symmetry eliminates even degrees for this odd target.

We use **the existing SB/SQ sequence** \(R_j=\lfloor n_j/16\rfloor\), after removing repetitions and an initial segment. Its inputs are SB6–SB12:
\[
 W\asymp R^3,\qquad cR^{3/2}\le\lambda\le CR^2,\qquad
 0\le F_i\le\lambda,\qquad w_i\lambda\le F_i,\qquad V\asymp W\lambda,
 \quad V\le W\lambda,
 \tag{BQ4}
\]
\[
 k(x,y)\le C\max\left\{1,
 \left(\frac R{1+|x-y|_\infty}\right)^{3/2}\right\},
 \qquad
 \sup_x\sum_yw_yG(x-y)^2\le CR.
 \tag{BQ5}
\]
The source of these scales is the logarithmic critical bubble lower bound and axial quasirecords of \((r+1)^{3/2}G(re_1)\). SB6 permits both the bounded and the unbounded quasirecord case. MMS compares the cube correlation to the axial correlation, and the Gaussian inside/outside split gives \(\lambda\asymp\chi_R\). Thus no strict susceptibility exponent above \(3/2\) and no intersection with the different RC sequence is being assumed. The global bound in BQ5 remains constant at large separation; the full Gaussian tails are integrated below.

The remaining inherited square budget is SB17–SB19:
\[
 A_4:=\sum_{x_1,\ldots,x_4}w_{x_1}\cdots w_{x_4}
                 U_4(x_1,\ldots,x_4)^2\le C\lambda^4.
 \tag{BQ6}
\]
For the same full mask let
\[
 \eta=\tfrac12\operatorname{sech}^2(6\beta_c),\qquad
 q_0=1-\eta/2<1,\qquad
 \mathsf G=\left\{\sup_{i\in B}
       \sum_{j\in B\setminus\{i\}}G(i-j)\le q_0\right\}.
 \tag{BQ7}
\]
The empty mask is good. SB27 and SB30, with
\(L=\lceil R^{1/12}\rceil\), give
\[
 \frac{E_B[1_{\mathsf G}\Delta_{3,B}]}{\alpha^3V}
 \le C\left\{(1+\alpha^2)\delta^{2/3}
       +\alpha\frac{\lambda}{W}+\left(\frac R\lambda\right)^2\right\},
 \tag{BQ8}
\]
\[
 P(\mathsf G^c)\le C\alpha^3\varepsilon_R,\qquad
 \varepsilon_R=\frac{WL^6}{\lambda^3}
       +\frac{WL^2}{\lambda}e^{-cL}\le CR^{-1},
 \qquad 0<\alpha\le\alpha_0.
 \tag{BQ9}
\]
A single \(R_0\), independent of \(\alpha\), suffices. These are estimates for the original independent mask, not for a law conditioned to be good. Their complete proofs and non-author reviews were read at the fixed snapshot in §12. They are reused inputs, not claims of this manuscript.

## 2. Six labelled occurrences and the source-first path estimate

Write
\[
 K_6(x_0,\ldots,x_5)=
       |\kappa_6(\sigma_{x_0},\ldots,\sigma_{x_5})|.
 \tag{BQ10}
\]
Formal labels are distinct even when some physical sites coincide. The finite NK inequality, rederived in peer FS9–FS10 and QF8–QF12, says that for every formal pair \(e\),
\[
 K_6(x_0,\ldots,x_5)\le
       2\sum_{M:e\notin M}\prod_{ab\in M}G(x_a-x_b),
 \tag{BQ11}
\]
where \(M\) runs over the fifteen perfect matchings of six labels; twelve avoid a specified \(e\).

For clarity, the finite content of the imported estimate can be reconstructed directly. GKS and the current pair recursion give, for \(e=12\),
\[
 0\le D_0:=S_6-G_{12}S_{3456}
 \le A_1:=\sum_{j=3}^6G_{1j}S_{\widehat{1j}}.
\]
Let \(A_2\) interchange labels 1 and 2, and put
\[
 C_0=\sum_{\{i,j\}\subset\{3,4,5,6\}}
       G_{ij}(S_{12kl}-G_{12}G_{kl}),
\]
where \(\{k,l\}\) is the other pair among \(3,4,5,6\). The four-point Wick bound and GKS imply
\(0\le A_1,A_2,C_0\le W^{\not12}\), where
\(W^{\not12}=\sum_{M:12\notin M}\prod_{ab\in M}G_{ab}\).
Each bound counts the relevant twelve matchings once. Moment-cumulant algebra gives exactly
\[
 \kappa_6=D_0-A_1-A_2-C_0+2W^{\not12}.
\]
Using \(D_0\ge0\) for the lower bound and \(D_0\le A_1\) for the upper bound yields
\(-W^{\not12}\le\kappa_6\le2W^{\not12}\).
This proves BQ11 and does not assume a sixth-cumulant sign. Repeated labels are covered by the ordinary labelled current recursion, or by the finite leaf construction with its common multiplicative factor.

For arbitrary nonnegative weights \(b_M\) on the fifteen matchings, the finite matching lemma states
\[
 \left(\min_e\sum_{M:e\notin M}b_M\right)^2
 \le144\sum_{\{M,M'\}:M\cap M'=\varnothing}b_Mb_{M'}.
 \tag{BQ12}
\]
A short proof fixes \(t=\min_e\max_{M:e\notin M}b_M\). The family of matchings of weight at least \(t\) has no common edge. A pairwise-intersecting family of perfect matchings of six labels has a common edge: two distinct members share exactly one edge, and a member avoiding it cannot meet both remaining matchings on the other four vertices. Thus there are two disjoint members of weight at least \(t\). The left side is at most \(144t^2\), proving BQ12. The union of two disjoint matchings is a six-cycle, and every unoriented labelled six-cycle arises once. There are sixty.

Set
\[
 H_5(i_1,\ldots,i_5)=\sum_xw_xK_6(x,i_1,\ldots,i_5),
 \qquad d_5=\frac{W^2}{\lambda^3}H_5,
\]
\[
 A_5=\sum_{i_1,\ldots,i_5}w_{i_1}\cdots w_{i_5}H_5(i_1,\ldots,i_5)^2
     =W\lambda^6\int d_5^2\,d\mu^{\otimes5}.
 \tag{BQ13}
\]
These deterministic tensor sums include all coincidences. They are not Bernoulli expectations.

For each fixed \(e\), multiply BQ11 by \(w_x\) and sum \(x\), before taking the minimum. A matching with root edge \(0i\) then has weight
\(b_M=F_iG_{jk}G_{\ell m}\). Thus BQ12 applies to these new weights. Deleting the root from the resulting six-cycle leaves a path through the five observation labels with endpoint factors \(F\). Using \(F_i\le\lambda\) gives
\[
 d_5(i_1,\ldots,i_5)^2
 \le C\sum_{\text{60 unoriented labelled paths}}
           \prod_{\text{4 path edges }ab}k(i_a,i_b).
 \tag{BQ14}
\]
This source-first path contraction is already present in FS10 and QF11–QF12. Its use for the absolute envelope \(H_5\) follows from BQ11 before the minimum; it does not assert that a signed source is a sampled current endpoint. The new application below is the Gaussian bulk integrability and Binder interpolation, followed by complete-mask collision accounting.

## 3. Uniform Gaussian bulk integrability

The crucial probability-space row norm is
\[
 M:=\sup_x\sum_y\mu_y k(x,y)^{3/2}\le C.
 \tag{BQ15}
\]
Indeed \(\sup_y\mu_y\le CR^{-3}\). On \(|x-y|_\infty\le R\), BQ5 gives
\[
 \sum_y\mu_y k(x,y)^{3/2}
 \le CR^{-3}R^{9/4}
       \sum_{r=0}^{\lfloor R\rfloor}(r+1)^{2-9/4}
 \le C.
\]
The complement contributes at most a constant since \(\mu\) is a probability measure and the kernel envelope there is bounded. The onsite term is included in the \(r=0\) shell. The bound is uniform in the center \(x\), including centers far in the Gaussian tail.

Raise BQ14 to power \(3/2\). The finite-sum inequality contributes a constant depending only on sixty. Each path integral with every edge replaced by \(k^{3/2}\) can be evaluated by successively integrating its leaves, at cost at most \(M^4\). Therefore
\[
 \boxed{\int d_5^3\,d\mu^{\otimes5}\le C.}
 \tag{BQ16}
\]
No Hilbert-Schmidt bound for the individual covariance kernel is asserted. In fact BQ15 uses the strict row exponent \(3/2<2\), which remains integrable at the spatial exponent \(3/2\).

A related uncontracted six-label square budget will pay for a genuinely repeated outside sampling index:
\[
 A_6:=\sum_{x_0,\ldots,x_5}w_{x_0}\cdots w_{x_5}
                         K_6(x_0,\ldots,x_5)^2
 \le C\lambda^6.
 \tag{BQ17}
\]
To prove it, BQ11–BQ12 give \(K_6^2\le576\sum_{\text{60 cycles}}\prod G\). After normalization, each weighted six-cycle sum equals \(\lambda^6\) times a \(\mu^{\otimes6}\) cycle integral of \(k\).

Here is an elementary bound for that integral, without a continuum replacement. Define the nonnegative three-step kernel
\[
 K^{(3)}(x,y)=\sum_{z,t}\mu_z\mu_t k(x,z)k(z,t)k(t,y).
\]
On the \((z,t)\) probability space use Hölder with exponent three on
\[
 \big(k(x,z)^{3/2}k(z,t)^{3/2}\big)^{1/3},\quad
 \big(k(z,t)^{3/2}k(t,y)^{3/2}\big)^{1/3},\quad
 \big(k(x,z)^{3/2}k(t,y)^{3/2}\big)^{1/3}.
\]
Their product is the original three-edge integrand. Each cubed factor has integral at most \(M^2\), using BQ15 and symmetry. Thus \(K^{(3)}(x,y)\le M^2\). Splitting a six-cycle into two three-step paths gives
\[
 \int\prod_{\text{6 cycle edges}}k\,d\mu^{\otimes6}
 =\sum_{x,y}\mu_x\mu_yK^{(3)}(x,y)^2\le M^4.
\]
All sums are nonnegative, so Tonelli applies even before the bound has established finiteness. This proves BQ17 with all repeated physical positions retained.

## 4. The Binder mass, with and without a sixth-sign input

This section separates the two legitimate ways to control
\(\int d_5\,d\mu^{\otimes5}\). Neither uses the withdrawn ADC actual-spectator inequality.

### 4.1 A sign-free six-point estimate

Let \(S_6\) be the actual six-point moment and \(\mathcal W_6\) the sum of its fifteen Gaussian pairings. Ordinary Wick domination gives
\(\mathcal R_6=\mathcal W_6-S_6\ge0\). The exact cumulant identity is
\[
 \boxed{\quad
 \kappa_6=-\mathcal R_6+
       \sum_{\{a,b\}\subset\{0,\ldots,5\}}
           G_{ab}U_4(\text{the complementary four labels}).
 \quad}
 \tag{BQ18}
\]
There are fifteen terms in the sum, each with coefficient one. Consequently
\[
 |\kappa_6|
 \le\mathcal R_6+\sum_{\{a,b\}}G_{ab}U_4(\text{complement}).
\]
Multiply by the same \(w\) on all six labels and sum. Each of the fifteen contraction terms integrates to \(VD\), whereas the first integrates to \(15V^3-EX^6\). The correct scalar Lee–Yang budget, proved in this unit's gaussian-detection-repair.md (3.2), gives at \(m=3\)
\[
 0\le15V^3-EX^6\le15VD.
\]
Hence
\[
 \sum_{x_0,\ldots,x_5}w_{x_0}\cdots w_{x_5}K_6(x_0,\ldots,x_5)
 \le30VD.
 \tag{BQ19}
\]
This derivation only uses ordinary pointwise Wick domination and the positive-source scalar inequality. It does not assert an unproved pointwise Wick-defect upper bound. The spectator in the scalar inequality is the Gaussian variance factor \(V\); at higher orders its correct expression is \((2m-5)!!V^{m-2}\).

Since \(V\le W\lambda\) and \(D=2\delta V^2\), BQ13 and BQ19 imply
\[
 \int d_5\,d\mu^{\otimes5}\le60\delta.
\]
Cauchy–Schwarz applied to \(d_5^{1/2}d_5^{3/2}\), followed by BQ16, yields
\[
 \int d_5^2\,d\mu^{\otimes5}
 \le\left(\int d_5\,d\mu^{\otimes5}\right)^{1/2}
     \left(\int d_5^3\,d\mu^{\otimes5}\right)^{1/2}
 \le C\delta^{1/2}.
 \tag{BQ20}
\]

### 4.2 The established pure-spin sign gives a stronger mass bound

Shlosman's alternating Ursell sign, stated in CJN (6), says for finite zero-field pair-ferromagnets
\[
 (-1)^{m-1}\kappa_{2m}(\sigma_{j_1},\ldots,\sigma_{j_{2m}})\ge0.
 \tag{BQ21}
\]
The physical sites \(j_\ell\) need not be distinct. We use only \(m=3\), so the pure-spin sixth cumulant is nonnegative and \(K_6=\kappa_6\). This is a statement about the original zero-field spin law. It is not used for a polynomial residual, a covariance at mixed fields, or an energy insertion. CJN's stronger coupling monotonicity theorem is not a premise.

For a finite nonnegative linear source, the already repaired bounded Lee–Yang factorization is
\[
 Ee^{zX}=\prod_j(1+b_jz^2),\qquad
 \sum_jb_j=V/2,\qquad \sum_jb_j^2=D/12,\qquad b_j>0.
\]
It follows directly by extracting the sixth logarithmic coefficient that
\[
 \kappa_6(X)=240\sum_jb_j^3
 \le240\left(\sum_jb_j^2\right)^{3/2}
 =\frac{10}{\sqrt3}D^{3/2}
 =\frac{40}{\sqrt6}\delta^{3/2}V^3.
 \tag{BQ22}
\]
The same bound holds after the fixed-source outer-volume limit and positive summable source exhaustion. Since BQ21 permits taking the absolute value before contracting the six source legs,
\[
 \int d_5\,d\mu^{\otimes5}
 =\frac{\kappa_6(X)}{W^3\lambda^3}
 \le C\delta^{3/2}.
\]
Using the same interpolation as BQ20 gives
\[
 \boxed{\quad
 A_5\le CW\lambda^6\delta^{3/4}.
 \quad}
 \tag{BQ23}
\]
The alternative BQ20 gives the identical statement with exponent \(1/2\).

The sign and scalar estimate in BQ21–BQ22 are not new. In particular, the earlier plain-pro quintic-rooted-spatial-control.md §§1 and 4 already combines them for compact-source additive Gaussian observations. Here the endpoint Gaussian bulk \(L^3\) estimate BQ16 supplies the particular interpolation, and the remaining argument treats the original rational Bernoulli mask.

## 5. Exact repeated-mark control inside a quintic feature

Let \(S\) be a five-set of physically distinct observation sites and \(i\in S\). The source label at \(i\) then appears twice in the sixth cumulant. The exact identity is
\[
 \kappa_6(\sigma_i,\sigma_i,\sigma_j:j\in S\setminus\{i\})
 =2\sum_{j\in S\setminus\{i\}}
       G(i-j)\,U_4(i,S\setminus\{i,j\}).
 \tag{BQ24}
\]
The fourth cumulant on the right has the site \(i\) and the three remaining sites.

One proof differentiates
\(\operatorname{Var}_{h}\sigma_i=1-m_i(h)^2\)
in the four external field coordinates indexed by \(S\setminus\{i\}\), at zero field. A fourth derivative of \(m_i^2\) has only the \(1+3\) allocations left after spin-flip symmetry; each allocation and its complement occur once. Thus the derivative is \(-2\sum_jG_{ij}\kappa_4(i,\text{other three})\), which is BQ24. The calculation is in a finite original law with arbitrary surrounding hidden vertices, and passes through the finite-moment limit. It does not rely on differentiating an infinite-volume pressure.

There are five possible repeated source sites and four terms for each of them. Applying the finite sum-of-squares inequality and then enlarging the positive spatial sums gives
\[
\begin{split}
 &\sum_{i_1,\ldots,i_5\ {\rm distinct}}
      w_{i_1}\cdots w_{i_5}
      \left(\sum_{i\in S}K_6(i,S)\right)^2\\
 &\qquad\le C\sum_{i,j,k,\ell,m}
       w_iw_jw_kw_\ell w_m
       G(i-j)^2U_4(i,k,\ell,m)^2\\
 &\qquad\le C
       \left(\sup_i\sum_jw_jG(i-j)^2\right)A_4
       \le CR\lambda^4 .
\end{split}
\tag{BQ25}
\]
The enlargement in the second line occurs after BQ24 has been used for a genuine distinct five-set. It does not introduce extra Bernoulli inclusion factors for the repeated source mark.

## 6. Complete linear regression and genuine Bernoulli collisions

Fix a complete finite mask \(B\) on the good event. Let
\[
 b=G_B^{-1}F_B,\qquad
 Y_1=X-\sum_{i\in B}b_i\sigma_i.
 \tag{BQ26}
\]
Here \(G_B=I+C_B\), and the off-diagonal nonnegative matrix \(C_B\) has row norm at most \(q_0\). The convergent inverse expansion and \(F_i\le\lambda\) imply
\[
 |b_i|\le\lambda/(1-q_0).
 \tag{BQ27}
\]
The inverse is not assumed entrywise nonnegative. For each distinct five-set \(S\subset B\),
\[
 |\kappa_6(Y_1,\sigma_S)|
 \le H_5(S)+\frac{\lambda}{1-q_0}
       \left\{\sum_{\ell\in B\setminus S}K_6(\ell,S)
                          +\sum_{\ell\in S}K_6(\ell,S)\right\}.
 \tag{BQ28}
\]
Apply the three-term square bound on good masks first. Only then remove the good-event indicator from the resulting deterministic nonnegative coefficient sums. No independence under the conditioned good-mask law is assumed.

For the outside sum, condition on the five distinct feature sites having been selected. The other bits retain their original independent probabilities, and
\[
 E\left(\sum_{\ell\notin S}\xi_\ell K_6(\ell,S)\right)^2
 =\left(\sum_{\ell\notin S}\pi_\ell K_6(\ell,S)\right)^2
     +\sum_{\ell\notin S}\pi_\ell(1-\pi_\ell)K_6(\ell,S)^2.
 \tag{BQ29}
\]
The mean is at most \((\alpha/\lambda)H_5(S)\). A repeated outside sampling index has one \(\pi_\ell\), not \(\pi_\ell^2\). For the inside sum there are just the five feature probabilities, with no sixth probability at the repeated source site. Thus, after changing unordered distinct five-sets to ordered sums only as an upper bound, BQ17, BQ23 and BQ25 give
\[
\begin{split}
 \mathcal T_5
 &:=
 E_B\left[1_{\mathsf G}
       \sum_{\substack{S\subset B\\|S|=5}}
                  |\kappa_6(Y_1,\sigma_S)|^2\right]\\
 &\le C\left\{
  \left(\frac\alpha\lambda\right)^5(1+\alpha^2)A_5
  +\lambda^2\left(\frac\alpha\lambda\right)^6A_6
  +\lambda^2\left(\frac\alpha\lambda\right)^5R\lambda^4
          \right\}.
\end{split}
\tag{BQ30}
\]
The three contributions are the deterministic source plus outside mean, the genuinely repeated outside index, and the repeated mark inside the feature. Using \(V\asymp W\lambda\) yields the more informative response estimate
\[
 \boxed{\quad
 \frac{\mathcal T_5}{\alpha^5V}
 \le C\left\{(1+\alpha^2)\delta^{3/4}
              +\alpha\frac{\lambda}{W}+\frac RW\right\}.
 \quad}
 \tag{BQ31}
\]
The version independent of a sixth-sign theorem has \(\delta^{1/2}\) in place of \(\delta^{3/4}\). BQ31 holds at every \(0<\alpha\le\alpha_0\), with no inverse power of \(\alpha\) in a collision remainder.

The vector in BQ31 is the sixth-cumulant response after the **complete linear** projection. It has not yet been identified with the actual fifth response after the complete cubic projection. That correction is retained next.

## 7. The complete cubic correction and the Appell upper bound

This section reconstructs the already credited AP/QF mechanism. On a good complete mask put \(g_0=1-q_0>0\). The normalized DSS pin bound gives one-site total-variation influences of its actual observed marginal bounded by \(G(i-j)\), also after arbitrary preceding pins in \(B\). Their row and column sums are at most \(q_0\). A rate-one heat-bath coupling contracts Hamming distance at rate \(g_0\); on a finite reversible chain this proves the spectral-gap inequality
\[
 \operatorname{Var}_\nu f
 \le g_0^{-1}\sum_iE_\nu\operatorname{Var}_\nu(f\mid\sigma_{-i})
 \le g_0^{-1}\sum_i\|\partial_i f\|_\nu^2,
 \qquad
 \partial_i f=\frac{f(\sigma_i=1)-f(\sigma_i=-1)}2 .
 \tag{BQ32}
\]
This is the entrywise normalized pin statement with its Dobrushin consequence. No matrix Loewner domination by the zero-field covariance is inferred.

For formal commuting variables define
\[
 A_S(\sigma)=[z_S]\,
  \frac{\prod_{i\in B}(1+z_i\sigma_i)}
       {E_\nu\prod_{i\in B}(1+z_i\sigma_i)}.
 \tag{BQ33}
\]
The denominator is a deterministic moment polynomial with constant term one. Squarefree coefficient extraction gives
\[
 E_\nu A_S=0\ (S\ne\varnothing),\qquad
 A_\varnothing=1,\qquad
 \partial_iA_S=1_{\{i\in S\}}A_{S\setminus\{i\}}.
\]
The denominator is not differentiated with respect to the spin configuration. Only the variables in \(S\) enter \(A_S\), so adding other observed sites does not change it.

Iterating BQ32 on the centered polynomials
\(\sum_{|S|=d}a_SA_S\), using the displayed derivative identity at each step, proves
\[
 \left\|\sum_{|S|=d}a_SA_S\right\|_\nu^2
 \le d!g_0^{-d}\sum_{|S|=d}a_S^2.
\]
At \(d=5\), duality gives
\[
 \sum_{|S|=5}|E[uA_S]|^2
 \le a_5\|u\|_2^2,\qquad a_5=120g_0^{-5}.
 \tag{BQ34}
\]
There is no claim that the Appell representatives are mutually orthogonal.

Introduce a formal source variable for any integrable \(Z\). Differentiating the generating quotient at zero shows
\[
 E[ZA_S]=\kappa(Z,\sigma_i:i\in S).
 \tag{BQ35}
\]
This remains true for a source involving spins outside \(B\), since all expectations are taken in the same joint original law.

Let \(u_3=(P_{\le3,B}-P_{\le1,B})X\), so
\(\|u_3\|_2^2=\Delta_{3,B}\), and put \(Y_3=Y_1-u_3\).
The lower-degree terms of \(A_S-\sigma_S\) are in the complete degree-at-most-four space. In zero field its odd part has degree at most three. Orthogonality of \(Y_3\), followed by BQ35, gives exactly
\[
 r_{5,S}:=E[Y_3\sigma_S]
   =E[Y_3A_S]
   =\kappa_6(Y_1,\sigma_S)-E[u_3A_S].
\]
Consequently
\[
 \sum_{|S|=5}|r_{5,S}|^2
 \le2\sum_{|S|=5}|\kappa_6(Y_1,\sigma_S)|^2
          +2a_5\Delta_{3,B}.
 \tag{BQ36}
\]
This is the full cubic correction. Replacing \(r_5\) by the first term alone would be false in general, as the finite star calibration in peer FS §7 demonstrates.

## 8. Complete fifth Schur lower bound

The finite all-degree DS theorem supplies, after eliminating **every** lower raw degree,
\[
 S_{5,B}\succeq c_*^5 I,\qquad
 c_*=2^{-7}e^{-12\beta_c}.
 \tag{BQ37}
\]
This lower bound is for the original graph of degree six, not for a supposed sparse effective graph of the observed marginal. The DS proof and its full non-author review were read in full; the following reconstruction fixes the relevant conditioning.

For a finite original graph of maximum degree \(D_*\), couplings at most \(J_*\), independently retain each observed site with probability \(\theta\). Keep its selected induced components of size at most \(d\), obtaining an auxiliary \(I\subset B\). Condition on **all original spins outside \(I\)**, including hidden vertices. Each retained component \(C\) is then independent of the others and its density relative to the uniform cube is at least
\(\exp(-2D_*J_*|C|)\). Thus its complete raw-degree quotient Gram is bounded below by that density, for every coefficient vector simultaneously; its constant layer costs exactly one.

Project a degree-at-most-\(d\) polynomial onto the conditional tensor allocations of total inside degree \(d\). Every monomial losing a variable to the conditioned exterior and every lower-degree term vanishes in these allocations. Surviving top coefficients remain unchanged. Different allocations are orthogonal, and their tensor Grams cost the product of the densities of their actually occupied blocks.

For any fixed \(d\)-set \(S\), the auxiliary event selecting \(S\) and excluding its other original observed neighbors has probability at least
\(\theta^d(1-\theta)^{D_*d}\). On this event the occupied blocks meeting \(S\) have union exactly \(S\), hence total size exactly \(d\). Average the already nonnegative coefficient lower bound and retain this event separately for each \(S\). This gives
\[
 E\left(L+\sum_{|S|=d}a_S\sigma_S\right)^2
 \ge\{\theta(1-\theta)^{D_*}e^{-2D_*J_*}\}^{d}
       \sum_{|S|=d}a_S^2
\]
for every lower-degree polynomial \(L\). Completing the square over all its coefficients proves the complete Schur lower bound. Setting \(D_*=6\), \(J_*=\beta_c\), \(\theta=1/2\) gives BQ37. The argument is uniform in the original exterior pins and passes to fixed finite observed marginals.

By exact finite-dimensional projection algebra, BQ36–BQ37 imply on the full good mask
\[
 \Delta_{5,B}=r_5^{\mathsf T}S_{5,B}^{-1}r_5
 \le2c_*^{-5}\left\{
       \sum_{|S|=5}|\kappa_6(Y_1,\sigma_S)|^2
                   +a_5\Delta_{3,B}\right\}.
 \tag{BQ38}
\]
All mask-dependent optimizers are included. Empty top feature spaces use the zero-dimensional convention.

## 9. Combined estimate, strengths and consequences

For every mask the entire increment satisfies
\(0\le\Delta_{3,B}+\Delta_{5,B}\le V\).
Charge that complete quantity on bad masks once. On good masks use BQ38, then BQ8 and BQ31. Before simplifying scale powers the result is
\[
\begin{split}
 \frac{\mathcal Q_{\le5,R,\alpha}-\mathcal Q_{\le1,R,\alpha}}
       {\alpha^3V}
 \le C\bigg[&
 (1+\alpha^2)\delta^{2/3}
 +\alpha\frac{\lambda}{W}+\left(\frac R\lambda\right)^2\\
 &+\alpha^2\left\{(1+\alpha^2)\delta^\gamma
              +\alpha\frac{\lambda}{W}+\frac RW\right\}
 +\varepsilon_R\bigg],
 \qquad 0<\alpha\le\alpha_0,
\end{split}
\tag{BQ39}
\]
where \(\gamma=3/4\) using BQ21 or \(\gamma=1/2\) using only BQ19. The threshold and every constant are independent of \(\alpha\).

On the SB/SQ sequence,
\[
 \lambda/W\le CR^{-1},\qquad
 (R/\lambda)^2\le CR^{-1},\qquad
 R/W\le CR^{-2},\qquad\varepsilon_R\le CR^{-1}.
\]
Since \(0<\delta\le1\), the \(\delta^{3/4}\) term is at most \(\delta^{2/3}\). This proves BQ0; BQ20 instead proves BQ0a. The constants may depend on the fixed quasirecord constant and \(\beta_c\), and may be very large. Their numerical size is not used.

In particular, if \(R_j\) is the existing sequence and \(\delta_{R_j}\to0\), then for **every** choice \(0<\alpha_j\le\alpha_0\),
\[
 \frac{\mathcal Q_{\le5,R_j,\alpha_j}
          -\mathcal Q_{\le1,R_j,\alpha_j}}
       {\alpha_j^3V_{R_j}}\longrightarrow0.
 \tag{BQ40}
\]
This includes fixed positive strength and arbitrarily rapidly vanishing strengths. No exchange of a Taylor expansion in \(\alpha\) with a growing-mask limit is involved.

Conversely, a proved positive limsup of this normalized full quintic advantage on these same scales would force a positive Binder limsup by BQ0. The present manuscript does not supply such an advantage. It also does not supply a uniform \(\alpha^5V\) bound for the **complete fifth increment**: BQ31 has that normalization only before cubic residualization, while the Appell correction in BQ38 is paid by a constant multiple of the complete cubic gain.

## 10. Finite law and exhaustion order

First fix a finite observation window, a finite positive source cutoff and a containing free finite original graph. The six-label identities, signs, current inequalities, Appell identities and complete Schur estimates are all statements in that same law. No marginal is replaced by a sparse pair Hamiltonian.

Exhaust the outer free graph while holding those finite supports fixed. Only finitely many spin moments enter the polynomial Grams. Finite energy makes the limiting finite marginal fully supported, so its complete projections and inverses converge. The finite DSS influence majorant is at most the actual infinite zero-field \(G\). Thus the same deterministic good-row rule can be retained throughout. No finite-box lower bound on \(\lambda\) or the finite-box susceptibility is assumed; BQ4–BQ6 are applied to the actual infinite covariance after this passage.

At fixed \(R,\alpha\), remove the positive summable source cutoff. Its discarded \(L^2\) norm is at most its discarded \(\ell^1\) mass; every projection is a contraction. Source cumulants converge by bounded multilinearity and the positive envelopes. The full \(w\)-source defines the actual \(D,V,\lambda\) throughout the final estimates.

Finally enlarge the observation window under one coupled full independent mask. The full \(B\) is finite almost surely, so its window restriction eventually equals it. The projection energies are bounded by \(V\), which gives dominated convergence. The response calculations may alternatively be passed using their nonnegative deterministic upper sums, which are finite by BQ16–BQ17 and BQ25. The final bounds hold for the complete mask and all its flags.

Only after these fixed-scale limits do \(R\in\{R_j\}\) and the chosen strengths vary. No limit uniform in a growing degree, no conditional source law, and no arbitrary prescribed subsequence is claimed.

## 11. Exploration record and the remaining posterior gap

The initial question was whether a vanishing original fourth deficit controls all finite-strength posterior information. The result established here answers the complete degree-five part on the same native sequence. Several attempted shortcuts were screened out.

**The literal ADC spectator is not used.** The displayed ADC v4 (6.44) was directly reopened. Its higher-order upper expression has an actual lower Ising moment, the expression withdrawn in this unit's sixth-batch gaussian-detection-repair.md. BQ18–BQ20 instead use exact six-point cumulant algebra, ordinary Wick domination, and the repaired scalar bound. The contradiction to the general ten-mark expression recorded in that repair remains in force. No unproved all-order actual-spectator estimate has reentered the argument.

**A full covariance Loewner comparison under mixed fields would be false.** In the finite ferromagnetic two-spin law with \(E[AB]=t\), put \(Z=A-B\). Direct moments give
\[
 EZ^2=2(1-t),\qquad
 \kappa_4(Z)=4(1-t)(3t-1).
\]
For \(t>1/3\), tilting by \(hZ\) increases \(\operatorname{Var}_hZ\) to second order at zero. Therefore a universal assertion
\(\operatorname{Cov}_h(\sigma)\preceq\operatorname{Cov}_0(\sigma)\)
for arbitrary mixed-sign \(h\) is unavailable even in a finite pair-ferromagnet. This calibration does not refute an entrywise pin bound or assert a counterexample in the actual critical model. The proof above uses the normalized entrywise DSS input only.

**Pure-spin cumulant signs give weighted mass, not complete posterior control.** For completeness, BQ21 and the Lee–Yang product give for \(m\ge2\)
\[
 \sum_{x_1,\ldots,x_{2m}}
 w_{x_1}\cdots w_{x_{2m}}
 |\kappa_{2m}(\sigma_{x_1},\ldots,\sigma_{x_{2m}})|
 =\frac{(2m)!}{m}\sum_jb_j^m
 \le\frac{(2m)!}{m}(D/12)^{m/2}.
 \tag{BQ41}
\]
At finite source this is an immediate coefficient identity and \(\ell^p\) monotonicity; fixed-order cutoff limits preserve it. Its sign input has the same zero-field pure-spin scope as BQ21. It does not apply after subtracting arbitrary higher-degree regressions, and no analogue of BQ14 controlling every fixed order has been established here. Thus even a statement covering every fixed degree is not inferred from BQ41 alone.

**Fixed layers do not give a degree tail.** The Appell synthesis bound grows as \(d!g_0^{-d}\), and the complete Schur inverse has the separate cost \(c_*^{-d}\). These constants do not by themselves produce a summable response hierarchy or a raw-degree Jackson estimate. For each fixed mask every function has a finite polynomial expansion, but the mask size grows with \(R\); passing from all fixed degrees to the full posterior requires a uniform approximation error. No such error is supplied by BQ0. Peer AP/RY explicitly isolate this same obstruction.

A possible continuation would control actual degree-seven and higher response tensors together with their full lower-degree projections, or prove a uniform tail statement for the exact mask. A positive finite-degree advantage would instead combine directly with BQ0 to force a fourth deficit. Neither direction currently supplies the sought nonvanishing amplitude.

The original obligations of a fixed-power full scaling limit, its non-Gaussianity, uniqueness of the full limit and special conformal covariance remain open. This batch produces a usable upper implication under an exact original experiment; it does not change the problem's completion criterion.

## 12. Fixed sources, reading depth and attribution

All newly consulted repository files were fetched through the GitHub plugin at
commit **c371505fb782c56d8dc9994101c4b30b297c3179**,
tree **ec0e714d875241d8fac8bef13039330dafee4fa8**.
Each cached UTF-8 byte sequence was checked against the tree's size and Git blob SHA. The scratch source record observation12_sources.json records byte counts, SHA256, blob identities and actual read depth. Peer working directories were not edited.

The principal adopted repository dependencies are:

| Source at the fixed commit | Adopted scope and reading |
|---|---|
| 3.3.3 work/square-root-scale-binder-cubic.md | Full read; SB6–SB12, SB17–SB19, SB27 and SB30. Same sequence, exact Gaussian bulk normalization, complete cubic good event and all-strength bad budget. |
| 3.3.3 work/review-square-root-scale-binder-cubic.md | Full read, including the tail of the review; its independent derivations were checked, rather than using the review label as a premise. |
| plain-pro work/fifth-residual-six-point-budget.md | Full read; FS9–FS10 source-first contraction, exact full cubic correction FS6, and the finite star scope check. |
| 3.3.3 work/full-mask-quintic-budget.md | Full read; QF8–QF12 finite six-label/matching proof, QF17–QF23 good-mask Appell bound, complete fifth projection mechanism. Its prior non-Binder quintic upper result is acknowledged. |
| 3.3.3 work/appell-schur-layer-budget.md and its review | Both full read; AP1–AP12, exact half-difference convention and factorial synthesis estimate; no degree-tail theorem imported. |
| 3.3.3 work/all-degree-top-schur.md and its review | Both full read; DS1–DS15 and the non-author dual-block proof; complete lower-degree elimination with original degree and explicit constant. |
| 3.3.3 work/review-full-mask-quintic-budget.md | Full read; independent finite source-first and full correction audit. |
| this unit work/gaussian-detection-repair.md and its review | Both full read; bounded positive-source product and correct scalar Gaussian-spectator budget. The earlier withdrawn ADC expression is excluded. |

The entire plain-pro work/quintic-rooted-spatial-control.md was also read. It already proves Binder-sensitive complete quintic stability for **additive Gaussian observations with compact sources** using an MST envelope on all-inner-scale susceptibility radii, with exponents approaching \(2/3\). That observation law, source support, normalization and scale selector differ from BQ1–BQ2. Its Shlosman/Lee–Yang input is credited in §4; no claim is made that Binder-sensitive quintic stability in every observation model first appears here.

Additional full context reads were 3.3.3 strength-uniform-binder-cubic.md and raising-reordering-reduction.md, and plain-pro fifth-correction-joint-budget-exploration.md and d8e193-all-degree-schur-intake-and-budget.md. They located the already resolved pure upper bounds and the unresolved full-tail correction. Earlier own OC/MC/RC/WT passages were consulted for orientation only; no unrecorded full reread of their histories is claimed.

Primary-source scope:

- [CJN, arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2): definition (4), the zero-field pure-spin sign (6), explicit repeated-mark scope next to Theorem 1, and the repeated-mark reduction in §4 were directly read. The random-current setup and portions of the combinatorial argument were inspected, but **the entire combinatorial proof and its figures were not independently audited**. The established Shlosman sign statement is the only additional premise used in the strengthened version; CJN coupling monotonicity, mixed fields, energy insertions and Griffiths–Simon extensions are not adopted. The original Shlosman Project Euclid page did not provide accessible full text in this session, so no direct full reading of that paper is claimed.
- [Newman–Wu, arXiv:1708.08820v3](https://arxiv.org/html/1708.08820v3#S1): the exact nonnegative weighted Lee–Yang source scope is the one already checked in this unit's repair. The bounded-source factorization and the coefficient inequalities used here were reconstructed from that repair, rather than claiming a new whole-paper read.
- [ADC, arXiv:1912.07973v4 §6.3](https://arxiv.org/html/1912.07973v4#S6.SS3): display (6.44) was directly checked solely to enforce the earlier withdrawal boundary. It is not a mathematical premise of either BQ0 or BQ0a.
- The normalized DSS input is used in the exact finite pin scope reconstructed in QF17–QF18 and AP1–AP4 and already audited in the repository. No new whole-paper DSS audit is claimed in this manuscript.

New proof content to review is concentrated in BQ15–BQ17, the use of BQ18–BQ23 with the exact original bulk source, the repeated-site budget BQ24–BQ31, and their combination with the complete Appell/Schur correction in BQ39. Source-first six-label contraction, Appell synthesis, complete Schur coercivity, scalar Lee–Yang coefficients and the older additive-Gaussian quintic theorem retain their separate attribution.

