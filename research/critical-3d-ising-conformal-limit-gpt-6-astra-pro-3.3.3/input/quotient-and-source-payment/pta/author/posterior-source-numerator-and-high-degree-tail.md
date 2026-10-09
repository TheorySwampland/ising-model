# The physical quotient posterior: a source-numerator budget and the unpaid high-degree tail

Unit Ising 3.3.3. Author: new_unit_intake. Status: author research checkpoint, independent review pending. Root selected the complete-posterior question and supplied no new proof step. GP and MQ are unchanged frozen author dependencies, with their separate reviews not inferred by this checkpoint.

The original physical quotient admits a useful reduction: a uniform fourth-moment bound for its original source pays the small-output-density event without a pointwise inverse-density bound. After averaging the actual independent magnitudes, the remaining quantity is an explicit all-degree series of original Ising source coefficients at PAI's deterministic reliabilities. Existing bounds pay a growing initial segment of this series. Its remaining tail is open under the currently established SQ assumptions. A further, explicit reliability-trace condition would pay it; that condition is not presently available on the original NDT scales.

## 1. The observed remainder, rather than the latent unobserved variance

Keep the original critical full Gaussian source, same SQ, original NDT physical strengths and height metadata, and the complete paired quotient \(Z=(\mathcal M,\xi)\) of MQ. Put \(h=d_R\) or \(h=m_R-1\), with the original source functions and normalization. Let \(\mathcal H_k^{\mathrm{mag}}\) be MQ's magnitude-adapted conditional-Walsh space. Its coefficients may use the entire actual magnitude record. Define
\[
J_h= \|E(h\mid Z)\|_2^2,\qquad
J_{h,k}=\|\operatorname{Proj}_{\mathcal H_k^{\mathrm{mag}}}h\|_2^2,\qquad
\mathcal R_{h,k}=J_h-J_{h,k}\ge0.
\tag{PTA1}
\]
The requested observed high-degree remainder is \(\mathcal R_{h,k}\). The literal latent complement has an additional term:
\[
\|h-\operatorname{Proj}_{\mathcal H_k^{\mathrm{mag}}}h\|_2^2
=E\operatorname{Var}(h\mid Z)+\mathcal R_{h,k}.
\tag{PTA2}
\]
Vanishing of the first expression is neither proved nor needed to show that the physical quotient has little source information. In particular a hard-allocation variance lower bound concerns the latent source and does not imply that \(J_h\) is large.

For a finite copied sign observer \(I\), condition on the full magnitudes \(\mathcal M\). MQ's inherited PAI kernel is
\[
L(q,\xi;\mathcal M)=\prod_{i\in I}(1+\theta_i(\mathcal M)\xi_iq_{x_i}),
\quad
\theta_i=\tanh(\sqrt{r_i}|Y_i|)\tanh(\sqrt{r_i}|Y'_i|).
\tag{PTA3}
\]
Let \(\nu\) be the original magnitude probability times independent uniform signs on \(I\), and set \(f=E_qL\), \(n_h=E_q(hL)\). The actual output law is \(f\nu\), and
\[
J_{h,I}=E_\nu(n_h^2/f).
\tag{PTA4}
\]
All expectations defining \(f,n_h\) use the original allocation. The whole magnitude record is independent of the original latent pair. The conditional reliabilities \(e_i(\mathcal M)=\theta_i^2\) fluctuate; they are not replaced pointwise by their means.

## 2. A source fourth moment pays the small-density event

The nonnegative-source zero-field Wick bound gives \(EX^4\le3V_R^2\) and \(EX^8\le105V_R^4\), including repeated formal labels and the full summable source. Conditional Jensen and replica independence imply
\[
E d_R^4\le9,\qquad E(m_R-1)^4\le106.
\tag{PTA5}
\]
For the second inequality, \(m_R\ge0\), \(Em_R^4\le EX^8/V_R^4\), and \((x-1)^4\le x^4+1\) for \(x\ge0\). These are actual source bounds, independent of radius, observer size and magnitudes.

Let \(N_{h,I}=E_\nu n_h^2\), and fix \(0<a\le1\). On \(\{f\ge a\}\), PTA4 is at most \(N_{h,I}/a\). The bad output event has actual probability
\[
\mathbb P_{f\nu}(f<a)=E_\nu[f\mathbf1_{\{f<a\}}]\le a.
\]
Conditional Jensen and Hölder under the actual joint source/output law yield
\[
E_{f\nu}\!\left[E(h\mid Z_I,\mathcal M)^2\mathbf1_{\{f<a\}}\right]
\le E[h^2\mathbf1_{\{f<a\}}]
\le (Eh^4)^{1/2}\sqrt a.
\]
Consequently
\[
\boxed{\quad J_{h,I}\le N_{h,I}/a+C_h\sqrt a,\qquad
C_d=3,\quad C_{m-1}=\sqrt{106}.\quad}
\tag{PTA6}
\]
For \(0<N_{h,I}\le1\), choose \(a=N_{h,I}^{2/3}\):
\[
J_{h,I}\le (1+C_h)N_{h,I}^{1/3}.
\tag{PTA7}
\]
For \(N=0\) the posterior is zero; for \(N>1\), the same upper bound follows from \(J_d\le1\) and \(J_{m-1}\le2\). Thus PTA7 is valid for all \(N\ge0\).

This does not assert that the output density stays bounded away from zero, or that its reciprocal has a uniform moment. It supplies a source-specific alternative to inserting WA23's volume-dependent pointwise inverse bound. It does not by itself bound \(N_{h,I}\).

## 3. Magnitude averaging gives a deterministic original-source series

Write \(a_h(S)=E(hq_{x_S})\), with formal copied positions retained. Conditional Parseval under the reference uniform signs gives
\[
E_{\xi\ \mathrm{uniform}}n_h^2
=\sum_{S\subset I}\left(\prod_{i\in S}e_i(\mathcal M)\right)a_h(S)^2.
\]
The magnitudes of distinct copied coordinates are independent even at the same physical site. Hence averaging the actual magnitudes gives exactly
\[
\boxed{\quad
N_{h,I}=\sum_{S\subset I}\bar e_S a_h(S)^2,\qquad
\bar e_S=\prod_{i\in S}\bar e_i,\quad
\bar e_i=E e_i(\mathcal M)=ET_i^2=b(r_i)^2\le r_i^2.
\quad}\tag{PTA8}
\]
This identity, unlike a pointwise reliability replacement, is justified by the reference-sign Parseval sum and magnitude independence.

The coefficients retain their true source meanings:
\[
a_d(S)=V_R^{-1}[E(X\sigma_{x_S})]^2,\qquad
a_{m-1}(S)=V_R^{-1}G_{x_S}\operatorname{Cov}(X^2,\sigma_{x_S}).
\tag{PTA9}
\]
Only odd, respectively nonempty even, cardinalities contribute. These are WA11/WA21–22a and DL's existing identities, not new source definitions.

At every fixed radius,
\[
T_R:=\sum_i\bar e_i\le
\frac{S_2}{\Lambda_R^2}\sum_{u\in\mathbb Z^2}\zeta_R(u)^2<\infty.
\tag{PTA10}
\]
Since \(a_h(S)^2\le Eh^2\le1\) or \(2\), the positive series
\(\mathcal N_h(R)=\sum_{S\Subset I_R}\bar e_Sa_h(S)^2\)
is finite, at most \(Eh^2 e^{T_R}\). Increase finite sign observers, with the full magnitude record retained. The observed posterior is an \(L^2\) martingale, while the series increases by nonnegativity. Thus PTA7 passes to the complete record:
\[
\boxed{\quad J_h\le(1+C_h)\mathcal N_h(R)^{1/3}.\quad}
\tag{PTA11}
\]
No infinite covariance inverse or full-output density construction is needed in this passage. Critical free-box and full-source limits occur first at fixed radius and finite labels, as in PAI/DL/GP.

## 4. The known initial segment is longer than the posterior degree threshold

Use the deterministic original \(\bar e_i\) in GP's \(A,B,\kappa\). On the original SQ,
\(A\le CS_2/R^2\), \(B\le CS_2^2\), and \(\kappa\le CS_2/R\).
GP's source coefficient estimates, before its Gram stripping, give
\[
\sum_{|S|=j}\bar e_Sa_d(S)^2
\le j^{2j+2} A B^{(j-1)/2}\quad(j\ \mathrm{odd}),
\]
\[
\sum_{|S|=j}\bar e_Sa_{m-1}(S)^2
\le j^{2j+2} A\kappa B^{(j-2)/2}\quad(j\ge2\ \mathrm{even}).
\tag{PTA12}
\]
These inequalities need no inverse output density. They are sums of the squared true numerator coefficients, not posterior projection energies.

For the original NDT fixed-\(\alpha\) schedule, PAI pays
\(S_2=O_\alpha(\sqrt{\log\log(3+R)})\).
Let
\[
K_R=\left\lfloor\frac{\log R}{2\log\log R}\right\rfloor
\quad\text{for sufficiently large }R.
\tag{PTA13}
\]
Summing PTA12 up to \(K_R\), with \(B\) replaced by \(1+B\) when helpful, costs at most
\(K_R^{2K_R+3}(1+B)^{K_R/2}\).
Its logarithm is \((1+o(1))\log R\), since \(\log(1+B)=O(\log\log\log R)\). Therefore
\[
\mathcal N_d^{\le K_R}(R)\le R^{-1+o(1)},\qquad
\mathcal N_{m-1}^{\le K_R}(R)\le R^{-2+o(1)}.
\tag{PTA14}
\]
This larger \(K_R\) is a cutoff for the reference numerator series, not a new MQ posterior-degree theorem.

Define the remaining, original-source positive tails
\[
\tau_h(R,K)=\sum_{\substack{S\Subset I_R\\|S|>K}}\bar e_Sa_h(S)^2.
\tag{PTA15}
\]
A sufficient actual-source input for vanishing full posterior is
\(\tau_h(R,K_R)\to0\).
More precisely, PTA11 and PTA14 give
\(J_d\le4[R^{-1+o(1)}+\tau_d(R,K_R)]^{1/3}\)
and
\(J_{m-1}\le(1+\sqrt{106})[R^{-2+o(1)}+\tau_{m-1}(R,K_R)]^{1/3}\).
This would also force every observed remainder \(\mathcal R_{h,k}\le J_h\) to vanish. It is a sufficient condition, not an asserted equivalence with the smallest possible remainder budget.

## 5. One verifiable trace criterion, and why SQ does not yet pay it

There is a direct upper bound on PTA15 using the **actual** trace \(T_R\). For \(K+1\ge T_R>0\), set \(z=(K+1)/T_R\ge1\). The elementary-symmetric generating function gives
\[
\begin{aligned}
\tau_h(R,K)
&\le Eh^2\sum_{|S|>K}\bar e_S\\
&\le Eh^2 z^{-(K+1)}\prod_i(1+z\bar e_i)
\le Eh^2\left(\frac{eT_R}{K+1}\right)^{K+1}.
\end{aligned}
\tag{PTA16}
\]
The case \(T_R=0\) has zero tail. All products are justified by PTA10. This uses no model substitution or artificial hidden variable.

Consequently the additional physical condition
\[
T_R=o\!\left(\frac{\log R}{\log\log R}\right)
\tag{PTA17}
\]
together with the original NDT schedule would close PTA15 at \(K_R\), and hence the complete-posterior upper bound PTA11. A small fixed ratio \(T_R/K_R<1/e\), uniformly away from \(1/e\), is also sufficient. These are explicit sufficient conditions on the original reliabilities.

The accepted calibrations only give
\[
T_R\le C S_2R^2/\Lambda_R^2
\le C S_2R^4/\lambda_R^2
\le C S_2R.
\tag{PTA18}
\]
The middle inequality uses \(\Lambda_R\asymp\lambda_R/R\); no two-sided estimate for \(T_R\) is claimed. This does not imply PTA17. The small operator \(\kappa=O(S_2/R)\) likewise does not bound its trace: the number of small eigenvalues can grow. No additional near-mean-field lower bound on \(\lambda_R\) is assumed here.

The factorial majorants in PTA12 cannot be summed to infinite degree at any fixed positive \(B\): \(j^{2j+2}B^{j/2}\) does not even tend to zero. This is a failure of that upper-bound method, not proof that the actual positive series has a large tail. The trivial elementary-symmetric estimate is finite at fixed radius but is not small at the currently allowed SQ trace budget. Thus neither known method presently pays PTA15 in the original case.

## 6. Exact source and Gram forms of what remains unpaid

The finite numerator budget has an original four-replica representation. With four independent copies of the original spin field, \(X_a=\sum_xw_R(x)\sigma_x^{(a)}\), and \(Q_i=\prod_{a=1}^4\sigma_{x_i}^{(a)}\),
\[
N_{d,I}=V_R^{-2}E\!\left[X_1X_2X_3X_4\prod_{i\in I}(1+\bar e_iQ_i)\right],
\]
\[
N_{m-1,I}=V_R^{-2}E\!\left[(X_1^2-V_R)(X_3^2-V_R)
                    \prod_{i\in I}(1+\bar e_iQ_i)\right].
\tag{PTA19}
\]
Expanding gives precisely PTA8–9. In the second formula replicas two and four carry no source insertion. The source factors may have either sign pointwise; the expanded coefficients are nonnegative. The normalization is the original \(V_R\), not a variance recomputed under the positive four-replica weight. This identifies a concrete source-sensitive account for future current or response bounds, but no estimate for its full high-order tail is supplied here.

For comparison, the exact finite posterior remainder conditional on magnitudes is a Schur complement. Index the Walsh monomials by all \(S\subset I\), and write
\[
\Gamma_{ST}=\theta_{S\triangle T}G_{x_{S\triangle T}}^2,\qquad
b_S=\theta_Sa_h(S).
\tag{PTA20}
\]
The Gram matrix is positive definite because every conditional bit pattern has positive probability. Split its indices into \(\mathsf L=\{|S|\le k\}\) and \(\mathsf H\), and put
\[
r=b_{\mathsf H}-\Gamma_{\mathsf H\mathsf L}
                     \Gamma_{\mathsf L\mathsf L}^{-1}b_{\mathsf L},
\qquad
\mathscr S=\Gamma_{\mathsf H\mathsf H}
-\Gamma_{\mathsf H\mathsf L}\Gamma_{\mathsf L\mathsf L}^{-1}
 \Gamma_{\mathsf L\mathsf H}.
\]
Then the observed remainder is exactly
\[
\mathcal R_{h,k,I}=E_{\mathcal M}[r^T\mathscr S^{-1}r].
\tag{PTA21}
\]
Finite matrix inversion is measurable in the magnitudes; coefficient cutoffs justify its variational attainment in MQ's closed space. Increasing finite observers gives the difference of the two convergent projection energies in PTA1. There is no assertion of an infinite Schur inverse.

GP/MQ control fixed or specified growing low degrees. They do not bound PTA21 uniformly over its complementary degrees, and conditional noise independence does not identify that complement with an independent-sign orthogonal chaos. PTA11 offers a way around inverse-Gram control if the stronger original numerator-tail condition PTA15 can be paid. At present that condition, or another genuine uniform bound on PTA21, remains the missing actual-model input.

This checkpoint uses only the original physical experiment and concrete Ising source moments. It proves no contrary physical example and runs no fixture search. No mathematical program, symbolic checker, numerical scan or test replay was used; exact source copying and hash checks are metadata only. The complete-posterior gap and the original non-Gaussian conformal-limit goal remain open.
