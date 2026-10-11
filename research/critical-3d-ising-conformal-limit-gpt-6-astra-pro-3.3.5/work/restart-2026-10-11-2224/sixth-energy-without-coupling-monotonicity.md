# The sharp sixth source energy without coupling monotonicity

**Unit:** Ising 3.3.5. **Development:** 56. **Date:** 2026-10-11 UTC.
**Principal author:** /root/cjn8_independent_review. **Coauthor:** /root.
The principal author derived the root-domination replacement and reconstructed the needed sixth-sign proof from Sylvester's three-replica method. Root separately hand-checked the replica argument and every new energy contraction. These are author checks. This new package has **zero complete nonauthor votes at author freeze**.

The complete zero-field sixth source tensor satisfies the same sharp bound as SE50:
\[
 \boxed{\quad
 \|\kappa_{6,0}(X_w,s^{\otimes5})\|_{\rm HS}^2
 \le(28\alpha^2+36\rho^2)
       \|\kappa_{4,0}(X_w,s^{\otimes3})\|_{\rm HS}^2
 \le64\alpha^2
       \|\kappa_{4,0}(X_w,s^{\otimes3})\|_{\rm HS}^2 .
 \quad}                                                     \tag{R6-1}
\]
This proof uses **neither H4Mon nor H6Mon**. It uses the older zero-field fourth-current representation and a self-contained proof of the physical sixth sign. A one-sided root estimate replaces the coupling cut.

The full deterministic source cube \(0\le\eta\le w\) is included with the original \(w,q,F,T_0\) on the right. At each fixed real scale the bound passes to the original Gaussian source, original rates and full critical free-state tensor on \(\mathbb Z^3\). The constant 64 is attained by one spin.

This is a new proof of the tensor estimate, not a repair of the consulted CJN proof chain. It does not prove a sign for each deletion-fourth difference, pay the old deletion-fourth Gram fee, prove H4Mon or H6Mon, or upgrade Development 55's eighth-order and joint Gram conclusions. All earlier frozen author and review files remain unchanged. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Finite model, original source and effective coordinates

Let \(\Lambda\) be a finite loopless graph, with finite pair couplings \(J_{uv}\ge0\) and no external field. Missing pairs have coupling zero. Fix
\[
 X_w=\sum_{x\in\Lambda}w_x\sigma_x,\qquad w_x\ge0,\qquad
 G_{xy}=E_0\sigma_x\sigma_y,\qquad F_i=E_0(X_w\sigma_i),
\]
\[
 q_i\ge0,\qquad q_iF_i\le\alpha w_i,\qquad \alpha\ge0.
                                                               \tag{R6-2}
\]
An unobserved site has rate zero; its physical source coefficient remains in \(X_w\). The source and the rates stay fixed when fields are varied. No coupling derivative is used in the energy proof.

On \(I_*=\{i:q_i>0,\ F_i>0\}\), set
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad f_i=\sqrt{q_i}F_i,\qquad
 A_{ij}=\sqrt{q_iq_j}\,G_{ij},\qquad \rho=\|A\|_{\rm op}.
                                                               \tag{R6-3}
\]
The matrix is a symmetric, entrywise nonnegative covariance matrix. Adaptation gives
\[
 (Af)_i=\sqrt{q_i}\sum_{j\in I_*}G_{ij}q_jF_j
 \le\alpha\sqrt{q_i}\sum_{x\in\Lambda}G_{ix}w_x=\alpha f_i,
 \qquad \rho\le\alpha.                                        \tag{R6-4}
\]
For the last step, apply the weighted Schur inequality to the positive vector \(f\). Equivalently use
\(2|v_iv_j|\le v_i^2f_j/f_i+v_j^2f_i/f_j\), then \(Af\le\alpha f\).

A rate-zero coordinate vanishes by scaling. If \(F_i=0\), its positive-coupling connected component has no positive source coefficient. Indeed, two sites in such a component have strictly positive correlation, while different components are independent. Every joint cumulant with one source \(X_\eta\), \(0\le\eta\le w\), and a slot in a source-free component vanishes by multilinearity and independence. Thus the restriction to \(I_*\) removes only zero source-tensor coordinates.

All tensor sums below are over complete **ordered** observation tuples in \(I_*\), including every physical collision. Put
\[
 a_{ijk}=-\kappa_{4,0}(X_w,s_i,s_j,s_k),\qquad
 P_{ijkl}=-\kappa_{4,0}(s_i,s_j,s_k,s_l),
\]
\[
 H_{abcde}=\kappa_{6,0}(X_w,s_a,s_b,s_c,s_d,s_e),\qquad
 T_0=\|a\|_{\rm HS}^2,\qquad h=\|H\|_{\rm HS}.
                                                               \tag{R6-5}
\]
The scalar \(h\) is a norm, not an external field. The ordinary zero-field fourth-current sign gives \(a,P\ge0\) entrywise. Section 2 proves \(H\ge0\) independently of coupling monotonicity.

For \(P(v)_{ijk}=\sum_l v_lP_{lijk}\), define
\[
 b=P(f),\qquad S=\langle a,P(Af)\rangle,\qquad
 M=\langle a,A_1^2a\rangle.
\]
Here \(A_1^2\) acts on one of the three symmetric slots of \(a\). The physical coefficients of \(\sum_i f_is_i\) are \(q_iF_i\le\alpha w_i\), extended by zero at unobserved sites. Fourth-sign positivity and R6-4 give
\[
 0\le b\le\alpha a,\qquad 0\le P(Af)\le\alpha b,\qquad
 \|b\|^2\le\alpha^2T_0,\qquad
 S\le\alpha^2T_0,\qquad M\le\rho^2T_0.
                                                               \tag{R6-6}
\]
These are comparisons with the original full source. They do not recalibrate an auxiliary source.

## 2. A self-contained physical sixth-sign proof

The result used here is the \(n=6\) case of Sylvester's Theorem 3.1, originally proved with three independent copies and sixth roots of unity. The following specialization supplies all details needed here, including repeated pins and zero couplings. It concerns the sign of the normalized sixth cumulant, not its coupling derivative.

### 2.1. Three copies and the cumulant identity

Write the normalized zero-field partition as
\[
 Z(J)=2^{-|\Lambda|}\sum_\sigma
       \exp\!\left(\sum_{uv\in E}J_{uv}\sigma_u\sigma_v\right)>0.
\]
Take three independent copies \(\sigma^0,\sigma^1,\sigma^2\) of this model. With \(\omega=e^{i\pi/3}\), set
\[
 T_i=\sigma_i^0+\omega\sigma_i^1+\omega^2\sigma_i^2,\qquad
 U_i=\sigma_i^0-\sigma_i^1+\sigma_i^2.
                                                               \tag{R6-7}
\]
The third Fourier coordinate is
\(\overline T_i=\sigma_i^0+\omega^5\sigma_i^1+\omega^4\sigma_i^2\);
\(U_i\) is real.

The simultaneous transformation of the three full spin configurations
\[
 (\sigma^0,\sigma^1,\sigma^2)\longmapsto
       (-\sigma^2,\sigma^0,\sigma^1)
\]
preserves their product zero-field law and sends
\[
 T_i\mapsto\omega T_i,\qquad U_i\mapsto-U_i,\qquad
 \overline T_i\mapsto\omega^5\overline T_i .
                                                               \tag{R6-8}
\]
Consequently a product of \(m\) variables \(T_i\), with arbitrary repeated sites, has expectation zero for \(1\le m\le5\).

Every proper moment block in the sixth cumulant of six \(T\)'s therefore vanishes. Independence of the three copies and cumulant multilinearity give, for any labelled \(j_1,\ldots,j_6\),
\[
 E_J^{\otimes3}\prod_{\ell=1}^6T_{j_\ell}
 =\kappa_6^{\otimes3}(T_{j_1},\ldots,T_{j_6})
 =\sum_{\beta=0}^2\omega^{6\beta}
       \kappa_{6,0}(\sigma_{j_1},\ldots,\sigma_{j_6})
 =3\kappa_{6,0}(\sigma_{j_1},\ldots,\sigma_{j_6}).
                                                               \tag{R6-9}
\]
No distinct-site assumption entered this identity.

### 2.2. Positive expansion and its local signs

The exact three-copy quadratic identity is
\[
 \sum_{\beta=0}^2\sigma_u^\beta\sigma_v^\beta
 =\frac13\left(T_u\overline T_v+U_uU_v+
                         \overline T_uT_v\right).              \tag{R6-10}
\]
Let \(E_{\rm ind}\) denote the uniform product expectation of all three spins at every site, so the site variables are independent. Equations R6-9–10 express \(3Z(J)^3\kappa_6\) as
\[
 E_{\rm ind}\!\left[
 \prod_{\ell=1}^6T_{j_\ell}
 \exp\!\left\{\sum_{uv\in E}\frac{J_{uv}}3
       (T_u\overline T_v+U_uU_v+\overline T_uT_v)\right\}
 \right].                                                     \tag{R6-11}
\]
Expand the three exponential terms at every edge. Each coefficient is a product of nonnegative powers of \(J_{uv}/3\) divided by factorials. The expansion and the finite expectation can be interchanged absolutely: \(|T_i|,|U_i|\le3\), and the sum of the absolute monomial terms is at most
\[
 3^6\exp\!\left(9\sum_{uv\in E}J_{uv}\right)<\infty.
\]
This also applies when some or all couplings are zero.

A monomial in this expansion factors over sites as
\[
 \prod_x T_x^{a_x}U_x^{b_x}\overline T_x^{c_x},
 \qquad a_x,b_x,c_x\in\mathbb N_0 .
\]
The local uniform expectation vanishes unless
\[
 a_x+3b_x+5c_x\equiv0\pmod6,                                  \tag{R6-12}
\]
by the local version of R6-8.

For a neutral monomial satisfying R6-12,
\[
 (-1)^{b_x}T_x^{a_x}U_x^{b_x}\overline T_x^{c_x}\ge0
 \quad\hbox{pointwise}.                                      \tag{R6-13}
\]
To verify this, remove paired \(T_x,\overline T_x\) factors as powers of \(|T_x|^2\), and paired \(U_x\)'s as powers of \(U_x^2\). If \(b_x\) is even, neutrality leaves only a power of \(T_x^6\) or \(\overline T_x^6\). If \(b_x\) is odd, it leaves such a power times \(T_x^3U_x\) or \(\overline T_x^3U_x\).

Here are the complete local checks. A simultaneous sign flip of the three local spins changes neither \(T_x^6\) nor \(T_x^3U_x\), so four cases suffice.

| \(\sigma_x^0\) | \(\sigma_x^1\) | \(\sigma_x^2\) | \(T_x\) | \(U_x\) | \(T_x^6\) | \(T_x^3U_x\) |
| ---: | ---: | ---: | --- | ---: | ---: | ---: |
| \(+1\) | \(+1\) | \(+1\) | \(2\omega\) | \(1\) | \(64\) | \(-8\) |
| \(+1\) | \(+1\) | \(-1\) | \(2\) | \(-1\) | \(64\) | \(-8\) |
| \(+1\) | \(-1\) | \(+1\) | \(0\) | \(3\) | \(0\) | \(0\) |
| \(+1\) | \(-1\) | \(-1\) | \(2\omega^{-1}\) | \(1\) | \(64\) | \(-8\) |

Thus R6-13 follows, including its conjugate case and vanishing factors.

Every occurrence of \(U\) in R6-11 comes from an edge term \(U_uU_v\). The six inserted pins are all \(T\)'s. Hence \(\sum_xb_x\) is even. For each expansion monomial, either a local expectation vanishes, or the product of its local expectations is nonnegative by R6-13. All coefficients are nonnegative, so R6-11 is nonnegative. Dividing by \(3Z(J)^3>0\) proves
\[
 \boxed{\quad
 \kappa_{6,0}(\sigma_{j_1},\ldots,\sigma_{j_6})\ge0
 \quad\hbox{for every labelled physical tuple.}\quad}          \tag{R6-14}
\]
Repeated pins only increase the local exponents \(a_x\); the proof remains identical. With all couplings zero and all pins at one site, the local sixth moment in R6-9 is \(48\), giving the correct isolated-spin cumulant \(16\), not zero.

Positive source coefficients and nonnegative observation scalings now give \(H\ge0\) entrywise. The proof makes no statement that the normalized fourth or sixth cumulant is monotone in a coupling. Positivity of coefficients of an unnormalized numerator would not itself imply such a statement.

## 3. Original root law and the one-sided fourth difference

We retain the exact finite zero-field root representation already written in SE8–9 and RP1–3, rather than any coupling-monotonicity consequence of those documents.

For clarity, its original law is as follows. A current \(\mathbf n:E\to\mathbb N_0\) has weight
\[
 W_J(\mathbf n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!}.
\]
For \(F_k>0\), assign mass
\[
 \frac{w_x\,W_J(\mathbf n^1)W_J(\mathbf n^2)}
      {F_k Z(J)^2}
\]
to triples satisfying
\(\partial\mathbf n^1=\{x\}\mathbin\triangle\{k\}\) and
\(\partial\mathbf n^2=\varnothing\).
The usual current correlation identity normalizes these masses to one. Let \(C\) be the **complete union component of the marked root** \(k\) in \(\mathbf n^1+\mathbf n^2\), and call its law \(\mathbb Q_k\). When \(x=k\), the parity source cancels but the marked root remains, including the singleton-root channel. Zero-correlation endpoint channels have zero unnormalized mass.

For an induced set \(U\subseteq\Lambda\), use the normalized partitions
\[
 Z_U(z)=2^{-|U|}\sum_{\sigma_U}
 \exp\!\left\{\sum_{uv\subset U}J_{uv}\sigma_u\sigma_v
                  +\sum_{i\in U\cap I_*}z_is_i\right\},
 \qquad Z_\varnothing=1,
\]
\[
 \zeta_U(z)=Z_U(z)/Z_U(0),\qquad
 R_C(z)=\zeta_{C^c}(z)/\zeta_\Lambda(z).
\]
The same original two-current covariance decomposition gives
\[
 \operatorname{Cov}_z(X_w,s_k)
      =f_kE_{\mathbb Q_k}R_C(z)^2.                            \tag{R6-15}
\]
This is a finite analytic identity for the unchanged model. It is an earlier exact current input; it uses no sign or coupling derivative of a fourth Ursell function.

Extend complement observables by zero at deleted coordinates and put
\[
 A_C=\operatorname{Cov}_{C^c,0}(s),\qquad
 B_C=A-A_C,\qquad
 P_C=-\kappa_{4,C^c,0}(s^{\otimes4}),\qquad D_C=P-P_C .
\]
The ordinary zero-field correlation comparison and fourth sign give only the facts needed here:
\[
 0\le B_C\le A,\qquad P_C\ge0,\qquad D_C\le P
 \quad\hbox{entrywise}.                                     \tag{R6-16}
\]
These cover retained and deleted pins, all repetitions and zero couplings. A zero-extended argument is the zero random variable. An isolated retained spin remains an Ising spin. In particular **no inequality \(D_C\ge0\) is inserted**.

At zero field, the second and fourth derivatives of \(\log R_C^2\) are \(-2B_C\) and \(2D_C\). Its odd derivatives vanish. Two and four labelled derivatives of R6-15 give
\[
 a_{kij}=2f_kE_{\mathbb Q_k}B_C(i,j),                          \tag{R6-17}
\]
\[
 \begin{split}
 H_{kijlm}={}&2f_kE_{\mathbb Q_k}D_C(i,j,l,m)\\
 &+4f_kE_{\mathbb Q_k}\left[
 B_C(i,j)B_C(l,m)+B_C(i,l)B_C(j,m)+B_C(i,m)B_C(j,l)\right].
 \end{split}                                                \tag{R6-18}
\]
All three pair partitions are retained even when physical labels collide. The expectation ranges over finitely many possible vertex components, so these finite field derivatives introduce no limiting interchange.

Use \(D_C\le P\) in the first term and bound one \(B_C\) in each product by \(A\). Equation R6-17 pays the remaining mean. Together with the independent sign R6-14 this yields the new root domination:
\[
 \boxed{\quad
 0\le H_{abcde}\le
 2f_aP_{bcde}
 +2\left(A_{bc}a_{ade}+A_{bd}a_{ace}+A_{be}a_{acd}\right).
 \quad}                                                     \tag{R6-19}
\]
The choice of root \(a\) and of the singled-out remaining occurrence \(b\) is arbitrary. These are occurrence labels, not a requirement that the corresponding sites differ. This freedom in the next contraction is the replacement for SE's coupling cut.

## 4. Complete energy contraction and the sharp constant

Define the complete contractions
\[
 T_f=\sum_{abcde}H_{abcde}f_aP_{bcde},\qquad
 T_A=\sum_{abcde}H_{abcde}A_{ab}a_{cde}.                       \tag{R6-20}
\]
All factors are nonnegative. Multiply R6-19 by \(H\), sum all five ordered indices and use its observation-slot symmetry:
\[
 h^2\le2T_f+6T_A.                                           \tag{R6-21}
\]
The three covariance terms each give \(T_A\) after relabeling, with coefficient two.

### 4.1. Contract against the covariance first

In \(T_A\), apply R6-19 with root \(a\), keeping \(b\) as the singled-out remaining occurrence. Its first term gives
\[
 \sum_{abcde}A_{ab}a_{cde}f_aP_{bcde}
 =\langle a,P(Af)\rangle=S.
\]
For the representative ordinary covariance term,
\[
 \sum_{abcde}A_{ab}a_{cde}A_{bc}a_{ade}
 =\sum_{acde}(A^2)_{ac}a_{cde}a_{ade}=M.
\]
The other two are the same contraction after relabeling \(c,d,e\). Therefore
\[
 T_A\le2S+6M.                                               \tag{R6-22}
\]
Both covariance factors meet on the summed index \(b\); no trace of \(A^2\) appears.

### 4.2. Change the root for the source-weighted contraction

In \(T_f\), use root \(b\), with \(a\) singled out among the remaining occurrences. The same bound reads
\[
 H_{abcde}\le2f_bP_{acde}
       +2\left(A_{ac}a_{bde}+A_{ad}a_{bce}+A_{ae}a_{bcd}\right).
\]
Its first contraction is
\[
 \sum_{abcde}f_aP_{bcde}f_bP_{acde}
   =\sum_{cde}P(f)_{cde}^2=\|b\|^2.
\]
A representative remaining contraction is
\[
 \sum_{abcde}f_aP_{bcde}A_{ac}a_{bde}
 =\sum_{bcde}(Af)_cP_{bcde}a_{bde}=S.
\]
The other two give the same \(S\). Thus
\[
 T_f\le2\|b\|^2+6S.                                        \tag{R6-23}
\]
No physical source site was removed or assigned an artificial observation rate.

Combining R6-21–23 with R6-6 proves
\[
 \begin{split}
 h^2&\le4\|b\|^2+24S+36M\\
    &\le(28\alpha^2+36\rho^2)T_0
     \le64\alpha^2T_0 .
 \end{split}                                                \tag{R6-24}
\]
This is the complete five-free-index HS norm. The intermediate coefficients differ from SE's old cut proof; their sum gives the same sharp final constant. Neither proof here nor its simplification uses an additive variance term, a count of observed sites, a pure fourth full-HS substitute or a coupling-monotonicity premise.

## 5. Equality, full source cube and zero cases

For one spin take \(X_w=w\sigma\), \(w>0\), and \(s=\sqrt q\,\sigma\), \(q>0\). Direct repeated-spin cumulants give
\[
 \kappa_4(\sigma)=-2,\qquad \kappa_6(\sigma)=16,\qquad
 a=2wq^{3/2},\qquad H=16wq^{5/2}.
\]
Here \(F=w\), \(\alpha=\rho=q\), \(b=qa\), \(S=M=q^2T_0\). Every inequality in R6-24 is an equality:
\[
 \|H\|^2=64q^2T_0.
\]
Thus 64 is optimal in the stated finite adapted class. This is not a saturation assertion for the critical lattice.

For every deterministic \(0\le\eta\le w\), physical sixth-sign positivity and multilinearity give
\[
 0\le\kappa_{6,0}(X_\eta,s^{\otimes5})
       \le\kappa_{6,0}(X_w,s^{\otimes5})
 \quad\hbox{entrywise}.
\]
The original adaptation, original rates and original upper-source tensor therefore give
\[
 \boxed{\quad
 \sup_{0\le\eta\le w}
 \|\kappa_{6,0}(X_\eta,s^{\otimes5})\|_{\rm HS}^2
 \le(28\alpha^2+36\rho^2)T_0\le64\alpha^2T_0 .
 \quad}                                                     \tag{R6-25}
\]
There is no \(\eta\)-dependent normalization or source adaptation.

If \(I_*\ne\varnothing\), then
\(a_{iii}=2q_i^{3/2}F_i>0\) on an active coordinate, so \(T_0>0\). If \(I_*\) is empty, all one-source tensors are zero and the unnormalized conclusions apply directly. This includes zero source and \(\alpha=0\). No division by \(T_0,V,\rho\), or a zero \(q_i\), occurs in the energy argument. The component law is formed only at roots with \(F_k>0\).

## 6. Fixed real scales in the original critical free state

For each fixed real \(R\ge1\), retain exactly the original critical free state on \(\mathbb Z^3\), its covariance \(G\), and
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 X_R=\sum_xw_R(x)\sigma_x,\qquad
 \lambda_R=(G*w_R)_0,\qquad q_{R,i}=w_R(i)/\lambda_R,
 \qquad V_R=E_0X_R^2.                                      \tag{R6-26}
\]
The old DE20/FD22–23 calibration has a short all-real-scale justification. The translation-invariant covariance has a positive spectral measure; the lattice Gaussian has nonnegative Fourier transform by its Poisson-summation formula. Their product is a positive spectral measure for \(G*w_R\), so
\(F_{R,i}=(G*w_R)_i\le(G*w_R)_0=\lambda_R\).
Also
\[
 W_R:=\sum_xw_R(x)<\infty,\qquad
 1\le\lambda_R\le W_R,\qquad
 \sum_iq_{R,i}=W_R/\lambda_R<\infty.                         \tag{R6-27}
\]
This uses no power law or selected sequence of scales.

Take genuine finite free boxes \(\Lambda_n\uparrow\mathbb Z^3\) and observation sets \(I_n\subseteq\Lambda_n\) increasing to the whole lattice. In every box use the full physical source
\[
 X_{R,n}=\sum_{x\in\Lambda_n}w_R(x)\sigma_x
\]
and the same original \(q_{R,i}\) on observed sites. Zero-field domain correlation comparison gives \(F_i^{(n)}\le F_{R,i}\), so \(q_{R,i}F_i^{(n)}\le w_R(i)\). Thus R6-24 applies with \(\alpha=1\), without a box-dependent or observation-dependent \(\lambda\).

For a fixed source site and fixed observation tuple, finite-spin cumulants converge by the free-state cylinder limit. For an \(m\)-spin cumulant, its finite moment-partition identity bounds the absolute value by
\[
 C_m=\sum_{\pi\in\mathcal P_m}(|\pi|-1)!<\infty.
\]
The summable dominator \(C_mw_R(x)\) therefore permits passage over all source sites, including the full unobserved source tail. This proves convergence of each fixed one-source fourth and sixth cumulant, with arbitrary repetitions.

For fourth squares, the four centered moment terms give
\[
 |\kappa_{4,0}(X_{R,n},\sigma_i,\sigma_j,\sigma_k)|\le4W_R.
\]
After zero-extension outside \(I_n\), the squared weighted entries are bounded by the summable array \(16W_R^2q_{R,i}q_{R,j}q_{R,k}\). Hence dominated convergence gives \(T_0^{(n)}\to T_{4,R}\), the original complete fourth energy. Fatou on the complete sixth-square sum yields
\[
 \boxed{\quad
 T_{6,R}:=\sum_{i_1,\ldots,i_5}
 q_{R,i_1}\cdots q_{R,i_5}
 \kappa_{6,0}(X_R,\sigma_{i_1},\ldots,\sigma_{i_5})^2
 \le64T_{4,R},\qquad R\ge1.
 \quad}                                                     \tag{R6-28}
\]
Here the original normalization is
\(T_{4,R}=6V_RJ_3(R)\), so \(T_{6,R}/(6V_R)\le64J_3(R)\).
The same box argument and R6-25 give the identical bound for each deterministic \(0\le\eta\le w_R\) on the left, with the original full \(w_R\) on the right.

The constant is independent of \(R\). The passage is at each fixed real scale; it asserts no uniform convergence rate in \(R\), no exchange of time derivatives with an infinite observation limit, and no countable current-law construction.

## 7. What this restores and what it leaves open

R6-24 restores SE50's sharp complete sixth-tensor estimate with a new proof independent of H4Mon. R6-25 and R6-28 restore its full deterministic source-cube and original fixed-scale tensor consequences within the scopes stated here. The physical sixth sign is independently supplied by the explicit three-replica argument.

The decisive replacement is \(D_C\le P\), not a deletion monotonicity assertion. The decomposition \(H=2fE D_C+N\), with \(N\ge0\), does not make the signed first term a nonnegative tensor. Its squared norm therefore cannot be bounded by \(\|H\|^2\) merely by dropping \(N\). The old deletion-fourth Gram payment is not recovered by this proof. No sign for every \(D_C\) is claimed.

Nothing here proves H4Mon or H6Mon, clears the external CJN auxiliary-proposition obstruction, or changes Development 55's frozen conditionally reviewed eighth and joint Gram theorem. The principal author's former nonauthor vote on Development 55 cannot be reused as an independent vote on this new work.

A relative cumulative budget at fixed positive observation strength remains missing, as do the necessary mixed-posterior-field controls and the original macroscopic fourth-amplitude and conformal-limit conjunction. This finite zero-field improvement is not an all-order or positive-time theorem.

### Sources, reconstruction and author process

The prior identities used are the original finite root representation and fourth-current sign in [SE50](exact/batch50-sixth-cumulant-relative-energy.checkpoint.md), with the precise marked-root normalization also checked in [RP](../root-pair-posterior-budget.md). No monotonicity consequence of those files is adopted in this proof. The original rate calibration was checked in the bounded DE/FD domains listed in the accompanying source record.

The sixth-sign method is due to Garrett S. Sylvester, *Representations and inequalities for Ising model Ursell functions*, Communications in Mathematical Physics 42, 209–220 (1975), DOI [10.1007/BF01608973](https://link.springer.com/article/10.1007/BF01608973). The official page's abstract and the author's [uploaded primary text](https://www.researchgate.net/publication/38328356_Representations_and_inequalities_for_Ising_model_Ursell_functions) were read. The uploaded text identifies its uploader as Garrett Sylvester. Its OCR omits or damages parts of several formulas; Section 2 above reconstructs and checks every needed formula directly, and explicitly supplies the four local spin cases. This is not a claim to have read a clear full PDF or the paper's full stronger derivative theorem. The original sixth-sign theorem and replica method are credited to Sylvester; the new contribution here is the root-domination route to the complete sharp energy and its consequences.

Shlosman's later all-order sign theorem was located at its official publisher page, but its full proof was not obtained in this task and is not an input. No external all-order sign is substituted for coupling monotonicity.

All derivations and local cases were checked by hand. Code was confined to text retrieval, UTF8 and line endings, paths, hashes and source-record metadata. No mathematical program, symbolic computation, enumeration program, simulation, numerical experiment or legacy mathematical test was used. Only the two authorized new Development 56 author files are written; earlier frozen files, other units, instructions and Git objects or references remain outside the write scope.

