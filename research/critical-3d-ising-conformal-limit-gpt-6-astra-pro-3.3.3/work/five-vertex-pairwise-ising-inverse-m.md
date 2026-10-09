# Covariance inversion for a genuine Ising graph with at most five vertices

Ising 3.3.3, 2026-10-09 UTC. Author: foundation_audit. Frozen candidate v1, to be independently reviewed. The theorem concerns the **total number of spins in a finite free pairwise model**. It does not assert the same result for an arbitrary five-site marginal of a larger graph, or settle the inverse-M question for the infinite critical cubic state. Root supplied the research direction and review coordination, not a proof step or repair.

## 1. Model and statement

Let \(V\) be a set with \(|V|\leq5\), and let
\[
\mu(\sigma)=Z^{-1}\exp\!\left(\sum_{\{i,j\}\subset V}J_{ij}\sigma_i\sigma_j\right),
\qquad \sigma\in\{-1,1\}^{V},\quad 0\leq J_{ij}<\infty.             \tag{P5.1}
\]
Zero couplings represent absent edges. The boundary is free, all external fields vanish, and there are no Hamiltonian terms of order greater than two. The law has full support and global spin-flip symmetry. Write \(C_{ij}=\mathbb E_\mu[\sigma_i\sigma_j]\), which is its covariance matrix.

**Theorem.** For (P5.1),
\[
(C^{-1})_{ij}\leq0\qquad(i\ne j).                                 \tag{P5.2}
\]
The same inverse-M sign holds for the covariance of every marginal of this same model. Couplings need not be equal, the graph need not be connected, and the conclusion includes every edge and nonedge. The terminology here means a symmetric positive definite precision matrix with nonpositive off-diagonal entries.

Full support makes \(C\) positive definite: if a nonzero vector \(a\) had \(a^\top C a=0\), the linear form \(a\cdot\sigma\) would vanish on every sign configuration, which is impossible. It suffices to prove the theorem for five spins. A smaller model can be extended to five by independent unbiased spins; its original covariance remains a principal block of the resulting block-diagonal covariance. No zero-temperature or infinite-coupling limit is used.

The old IM note proves a different, partly broader statement: every strictly positive spin-flip invariant MTP2 marginal on at most four spins has the sign, including such small marginals of larger Ising systems. The proof below extends the total-vertex finite pairwise range by using additional Ising structure; it does not extend that arbitrary-marginal quantifier.

## 2. One-spin elimination and its exact signs

For \(a,b,c,d\geq0\), set
\[
F(s)=\log\!\bigl(2\cosh(a s_1+b s_2+c s_3+d s_4)\bigr),
\qquad s\in\{-1,1\}^{4}.
\]
Global flip symmetry and the Walsh basis give the exact expansion
\[
F(s)=K_\varnothing+\sum_{i<j}K_{ij}s_i s_j+Q\,s_1s_2s_3s_4,
\quad
\widehat F_A=2^{-4}\sum_s F(s)\prod_{i\in A}s_i.                  \tag{P5.3}
\]
The Fourier coefficient convention is for spins \(\pm1\). These are uniform Walsh coefficients of a function, not regression coefficients under the Ising law.

First, every \(K_{ij}\geq0\). Fix the other two spins, let their total field be \(h\), and denote the two selected couplings by \(a,b\). Their cross difference is
\[
\begin{aligned}
\Delta_{a,b}F(h)
&=\log\frac{\cosh(h+a+b)\cosh(h-a-b)}
                 {\cosh(h+a-b)\cosh(h-a+b)}\\
&=\log\frac{\cosh(2h)+\cosh(2a+2b)}
                 {\cosh(2h)+\cosh(2a-2b)}
\ \geq0 .
\end{aligned}                                                     \tag{P5.4}
\]
The uniform average of this difference over the other signs, divided by four, is the pair coefficient. This proves its sign directly for any residual field \(h\), including either sign of \(h\); no Gaussian characterization of MTP2 is involved.

Second, \(Q\leq0\). Define
\[
A=\cosh2(a+b),\quad C=\cosh2(a-b),\quad
B=\cosh2(c+d),\quad D=\cosh2(c-d).
\]
Grouping the four sign choices with fixed \(s_1s_2\) and \(s_3s_4\), and using
\(\cosh(u+v)\cosh(u-v)=[\cosh2u+\cosh2v]/2\), gives
\[
e^{8Q}=\frac{(A+B)(C+D)}{(A+D)(C+B)}\leq1.                       \tag{P5.5}
\]
For completeness, the signed sum \(16Q\) is twice the logarithm of the displayed ratio. Its numerator minus denominator is
\[
(A+B)(C+D)-(A+D)(C+B)=-(A-C)(B-D)\leq0,
\]
because \(A-C=2\sinh2a\,\sinh2b\) and \(B-D=2\sinh2c\,\sinh2d\). All denominators are strictly positive for finite real arguments. The formula also covers zero couplings; in particular a missing one of these four couplings gives \(Q=0\).

Now fix a pair \(X,Y\) in the five-spin graph, and denote the other three spins by \(Z=(Z_1,Z_2,Z_3)\). Marginalize \(Y\) exactly. The log density of \((X,Z)\) is the sum of the original pair terms not incident to \(Y\) and the function \(F\) above, with its four arguments the couplings from \(Y\). Therefore
\[
\log\mu_{X,Z}(x,z)
=\mathrm{const}+\sum_{i<j}\widetilde J_{ij}s_i s_j
 +Q_X\,x z_1z_2z_3,
\qquad \widetilde J_{ij}\geq0,\quad Q_X\leq0,                    \tag{P5.6}
\]
where \(s=(x,z_1,z_2,z_3)\). The nonnegative effective pair coefficients follow by adding the original nonnegative couplings to those in (P5.4). The quartic coefficient is unchanged by the original pair terms. Equation (P5.6) is a genuine marginal identity; it does not replace that marginal by a pairwise graph.

## 3. The cubic parts of the two conditional means have the same sign

By (P5.6), for suitable \(a_1,a_2,a_3\geq0\),
\[
f(z)=\mathbb E[X\mid Z=z]
=\tanh(a_1z_1+a_2z_2+a_3z_3+Q_X z_1z_2z_3).                  \tag{P5.7}
\]
Every odd function on three signs has a unique expansion
\[
f(z)=b_f^\top z+c_f z_1z_2z_3.                                  \tag{P5.8}
\]
To determine the sign of \(c_f\), define, for \(q\in\mathbb R\),
\[
c(q)=2^{-3}\sum_z z_1z_2z_3\,
 \tanh(a_1z_1+a_2z_2+a_3z_3+q z_1z_2z_3).
\]
Termwise differentiation of this finite sum gives
\[
c'(q)=2^{-3}\sum_z
\operatorname{sech}^{2}(a_1z_1+a_2z_2+a_3z_3+q z_1z_2z_3)>0.
                                                                    \tag{P5.9}
\]
Hence \(c_f=c(Q_X)\leq c(0)\). The latter has the exact factorization
\[
c(0)=-
\frac{\sinh2a_1\,\sinh2a_2\,\sinh2a_3}
 {[\cosh2a_1+\cosh2(a_2+a_3)]
  [\cosh2a_1+\cosh2(a_2-a_3)]}\leq0.                             \tag{P5.10}
\]
Indeed, four times \(c(0)\) is
\[
\tanh(a_1+a_2+a_3)+\tanh(a_1-a_2-a_3)
-\tanh(a_1+a_2-a_3)-\tanh(a_1-a_2+a_3).
\]
Apply
\(\tanh(a+d)+\tanh(a-d)=2\sinh2a/[\cosh2a+\cosh2d]\)
to the first two and last two terms and subtract. This proves (P5.10) with its stated constant and sign, also when one or more \(a_i\) vanish.

Marginalizing \(X\) instead and repeating the same calculation yields
\[
g(z)=\mathbb E[Y\mid Z=z]=b_g^\top z+c_g z_1z_2z_3,
\qquad c_f\leq0,\quad c_g\leq0.                                 \tag{P5.11}
\]
The pair \(X,Y\) was arbitrary. In particular this argument is not restricted to a nonedge.

## 4. Actual-law projection and the precision entry

All projections in this section use the actual \(\mu_Z\) law. Let \(P\) be orthogonal projection in \(L^2(\mu)\) onto the linear span of \(Z_1,Z_2,Z_3\), and put
\[
T=Z_1Z_2Z_3,\qquad \tau=T-PT.
\]
The conditional noise \(X-f(Z)\) is orthogonal to every function of \(Z\), so \(PX=Pf\), and similarly \(PY=Pg\). Equation (P5.8) implies \(f-Pf=c_f\tau\), and (P5.11) gives the analogous identity for \(g\). Thus the old Schur residual identity IM3 becomes
\[
\begin{aligned}
s_{XY}
&:=\mathbb E[(X-PX)(Y-PY)]\\
&=\mathbb E\operatorname{Cov}(X,Y\mid Z)
  +c_f c_g\,\mathbb E[\tau^2]\geq0. 
\end{aligned}                                                     \tag{P5.12}
\]
Here is a direct check of the first term that uses only the original two-body structure. For each fixed \(z\), the conditional law of \(X,Y\) has unnormalized weights \(e^{Jxy+h x+k y}\), where \(J=J_{XY}\geq0\) and \(h,k\) may have either sign. If \(Z_2(h,k,J)\) is their sum, then
\[
\operatorname{Cov}(X,Y\mid Z=z)
=4(p_{++}p_{--}-p_{+-}p_{-+})
=\frac{8\sinh(2J)}{Z_2(h,k,J)^2}\geq0.                          \tag{P5.13}
\]
No field sign assumption is used. If \(J=0\), this term is exactly zero; the second term in (P5.12) remains nonnegative. No positivity or independence assumption about the coefficients of \(PT\) was made.

Let \(S\) be the two-by-two Schur complement of \(C_Z\) in the covariance of \((X,Y,Z)\). Its off-diagonal entry is \(s_{XY}\), and it is positive definite. Block inversion now gives
\[
(C^{-1})_{XY}=(S^{-1})_{XY}=-s_{XY}/\det S\leq0.                 \tag{P5.14}
\]
Every pair is covered, proving the full-covariance theorem.

For the marginal assertion, write \(P_0=C^{-1}\). A principal block \(P_{0,BB}\) is positive definite with nonpositive off-diagonals and has entrywise nonnegative inverse: choose \(s>\lambda_{\max}(P_{0,BB})\), set \(N=s\,\mathrm{Id}-P_{0,BB}\geq0\), and use its convergent geometric inverse series. The precision of the marginal on the complementary sites \(A\) is
\[
(C_{AA})^{-1}=P_{0,AA}-P_{0,AB}P_{0,BB}^{-1}P_{0,BA}.
                                                                    \tag{P5.15}
\]
The subtracted matrix is entrywise nonnegative, so its off-diagonal signs are as claimed. Positive definiteness is automatic. Empty eliminated sets require no argument. This is the standard inverse-M Schur closure already used in RS, not a new matrix theorem.

## 5. Why the one-spin sign does not give a general marginal theorem

The limitation is concrete even for a genuine zero-field positive-coupling tree. Take a star with center \(H\) and five leaves \(z_1,\ldots,z_5\), with Hamiltonian in the exponent
\[
H\left[\varepsilon(z_1+z_2+z_3+z_4)+Bz_5\right],
\qquad \varepsilon=\tfrac14,\quad B=2.                          \tag{P5.16}
\]
After eliminating \(H\), its five-leaf log density is \(\log[2\cosh(Bz_5+\varepsilon\sum_{i=1}^4z_i)]\) plus a constant. Its quartic coefficient on the first four leaves is strictly positive. In fact, writing \(F_0=\log\cosh\), averaging \(z_5\) and then flipping the four weak signs gives
\[
\begin{aligned}
q_{1234}
&=2^{-4}\sum_{z\in\{\pm1\}^{4}}z_1z_2z_3z_4\,
 F_0(B+\varepsilon\textstyle\sum_i z_i)\\
&=\frac1{16}\int_{[-\varepsilon,\varepsilon]^4}
F_0^{(4)}(B+u_1+u_2+u_3+u_4)\,du_1\,du_2\,du_3\,du_4>0 .
\end{aligned}                                                     \tag{P5.17}
\]
The integral is the repeated fundamental theorem of calculus for centered finite differences. All its arguments lie in \([1,3]\), where
\[
F_0^{(4)}(x)=2\operatorname{sech}^2x(2-3\operatorname{sech}^2x)>0.
\]
For an elementary strict bound, \(\cosh x\geq\cosh1\geq3/2\) on this interval, so \(\operatorname{sech}^2x\leq4/9<2/3\).

This is **not an inverse-M counterexample**. Set \(t_i=\tanh J_{Hi}\in(0,1)\). Conditional independence of the leaves given \(H\) gives
\[
C_{\mathrm{leaves}}=D+tt^\top,\qquad D_{ii}=1-t_i^2>0,
\]
and Sherman–Morrison yields, for \(i\ne j\),
\[
(C_{\mathrm{leaves}}^{-1})_{ij}
=-\frac{[t_i/(1-t_i^2)][t_j/(1-t_j^2)]}
 {1+\sum_k t_k^2/(1-t_k^2)}<0.                                  \tag{P5.18}
\]
Thus the nonpositive quartic property proved for a four-neighbor elimination cannot simply be iterated through arbitrary hidden spins. Its failure is compatible with inverse-M itself. Neither this example nor the failure of that proof route decides the general finite Ising question.

## 6. Consequences, provenance and the unpaid cubic interface

Within a model satisfying the total-vertex hypothesis, the covariance algebra in RS4 gives nonnegative coefficients for predicting any nonnegative spin linear target from independent Gaussian observations with nonnegative individual spin scalings. The auxiliary Gaussian used in that algebra is only a device with the same covariance; it does not change the actual Ising/noise regression. This is a finite-model application of the existing RS implication. It is not a proof of RS3 for arbitrary finite marginals of the critical cubic state, and it is not a new full-source posterior fourth-moment theorem.

All labels in the theorem denote distinct vertices. Repeated occurrences in a linear target may be combined into their total coefficient; repeating a spin as a covariance coordinate would instead produce a singular matrix and is outside the inverse notation. No limit in volume, critical scale, observer cardinality, or observation strength is taken in the new theorem. Its couplings are finite, including zero; it supplies no uniform conclusion at singular infinite couplings.

Tracing a spin and expanding the log of its Boltzmann weight in the discrete Fourier basis is established star-polygon machinery. A primary account is Strečka, arXiv:1007.1870v1, §2.3, equations (12)–(15); its \(\pm\tfrac12\) convention differs from (P5.3). The present sign calculations and covariance argument are written in full rather than claimed as a new decimation method. The old IM note supplies the small-conditioning-space Schur mechanism, and RS supplies the inverse-M/noisy-regression implication. The source ledger records the limited matrix and palindromic-literature searches; none was used to infer that a general Ising theorem does not exist. No priority claim over uninspected literature is made.

The five-total-vertex restriction is essential to the proof given here, not asserted to be an optimal theorem boundary. A five-point marginal of a much larger pairwise graph can have additional effective interactions; the one-eliminated-spin formula (P5.6) is then unavailable. The original infinite cubic inverse-M/positive-source-regression interface remains OPEN, as does the original non-Gaussian conformal scaling-limit problem. No general MTP2 five-variable example, other agent's candidate, numerical enumeration, or mathematical program was used to obtain this proof.
