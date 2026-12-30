# Mesoscopic exclusion for the actual cubic observation source

2026-10-07 UTC, batch 11. Author: observation11. **Status: candidate for non-author review.** This note is a consequence of the actual finite-volume estimates in [OC](observation-critical-transfer.md), with a new geometric source estimate and an exact compression argument. It does not establish a nonzero critical four-point amplitude.

The complete Gaussian degree-three coefficient in OC is a norm over every microscopic triple. A positive value of that norm can, in general, be supported on shrinking clusters even when the magnetic target becomes Gaussian. For the original critical lattice, the estimate below rules out its concentration on all triples having any pair within a growing lattice distance \(L_N=o(\lambda_N/\sqrt{\log N})\). The same deletion loses \(o(\alpha_N^3)\) of the complete Gaussian cubic optimum at any suitable vanishing noise strength. This leaves the possible concentration at intermediate distances that still shrink in physical units.

## 1. Source object, weights and previously established input

Work in the original zero-field, nearest-neighbor critical ferromagnet on \(\mathbb Z^3\), with free outer box \(H\). Fix \(0\not\equiv\rho\ge0\) in \(C_c^\infty(\mathbb R^2)\). For sufficiently large real \(N\), put
\[
\rho_i=\rho(i/N),\qquad I_N=\{i\in\mathbb Z^2:\rho_i>0\},
\qquad \mu_{N,i}=N^{-2}\rho_i,
\qquad \mathscr H_N=L^2(I_N,\mu_N).
\tag{MC1}
\]
The plane point indexed by \(i\) is \((0,i)\). Write \(G_H(i,j)\) for the two-point function of these plane spins and \(G_\infty(i-j)\) for that in the infinite critical free state. Retain the actual spectral normalization
\[
\lambda_N=\left\|
 \big(\sqrt{\rho_i}G_\infty(i-j)\sqrt{\rho_j}\big)_{i,j\in I_N}
 \right\|,\qquad
s_N=\frac{N}{\sqrt{\lambda_N}},\qquad
k_{N,H}(i,j)=s_N^2G_H(i,j).
\tag{MC2}
\]
Thus \(k_{N,H}\) is the covariance density relative to the cell weights \(\mu_N\), and
\[
T_{N,H}(g)=\sum_i\mu_{N,i}s_N g_i\sigma_{(0,i)}
 =\frac{1}{N\sqrt{\lambda_N}}\sum_i\rho_i g_i\sigma_{(0,i)}.
\]
Let \(R=\lfloor N\rfloor\) and retain the original positive full-Gaussian magnetic source, with its prescribed block normalization,
\[
\Gamma_R^2=\operatorname{Var}_\infty
  \left(\sum_{x\in\{0,\ldots,R-1\}^3}\sigma_x\right),
\quad
X_{N,H}=\Gamma_R^{-1}
 \sum_{x\in H}e^{-|x|^2/(2N^2)}\sigma_x.
\tag{MC3}
\]
No finitely supported substitute for the Gaussian is made.

On \(\mathscr H_{N,3}=\operatorname{Sym}^3\mathscr H_N\), use the ordered-product norm
\[
\|h\|^2=\sum_{i,j,k}\mu_{N,i}\mu_{N,j}\mu_{N,k}|h(i,j,k)|^2.
\]
The source tensor is
\[
d_{N,H}(i,j,k)
=s_N^3\kappa_{4,H}(X_{N,H},\sigma_{(0,i)},\sigma_{(0,j)},\sigma_{(0,k)}).
\tag{MC4}
\]
In particular
\(\langle d,h\rangle=\kappa_{4,H}(X,T^{\otimes3})(h)\).
There is no factor of six in this tensor norm; the \(1/6\) in the cubic variational coefficient will appear explicitly below. All repeated coordinate labels belong to MC4.

The previously proved actual inputs, uniform in every sufficiently large real \(N\) and every containing free box, are
\[
E_HX_{N,H}^2\le V_*,
\qquad
0\le s_N E_H[X_{N,H}\sigma_{(0,i)}]\le C_\rho,
\qquad
\sup_i\sum_j\mu_{N,j}k_{N,H}(i,j)\le R_\rho.
\tag{MC5}
\]
These are SO17–SO19 and the spectral row bound SO11, restated in OC13–OC15. The last bound is an absolute row estimate, not a Hilbert–Schmidt statement. The critical infrared bound and free-volume domination also give
\[
\sup_i\sum_{k\in I_N}\rho_k G_H(i,k)^2
 \le C_\rho\log(2+N).
\tag{MC6}
\]
The diagonal is included: \(G_H(i,i)=1\), and its contribution is absorbed in the same bound. Indeed \(G_H(i,k)\le G_\infty(i-k)\le C/(1+|i-k|)\); summing its square over a plane window of diameter \(O_\rho(N)\) gives MC6.

The all-real susceptibility input was already established by the original-unit notes and applied to this experiment by peer AL, as audited in OC1–OC4:
\[
\frac{\lambda_N}{N^{1/3}}\longrightarrow\infty,
\qquad c_\rho N^{1/3}\le\lambda_N\le C_\rho N
\quad(N\ \hbox{sufficiently large}).
\tag{MC7}
\]
The lower comparison concerns the infinite critical covariance defining \(\lambda_N\); no finite free-box susceptibility lower bound is assumed.

## 2. A pointwise positive source envelope

For four formal labels, including coincidences, the finite zero-field current inequality is
\[
0\le-U_{4,H}(x,i,j,k)
\le2\min\{G_H(x,i)G_H(j,k),
          G_H(x,j)G_H(i,k),
          G_H(x,k)G_H(i,j)\}.
\tag{MC8}
\]
It is the same finite inequality used in OC10. Expanding the positive coefficients of MC3 and using each of the three bounds separately gives, with \(F_i=E_H[X_{N,H}\sigma_{(0,i)}]\),
\[
0\le-\kappa_{4,H}(X_{N,H},\sigma_i,\sigma_j,\sigma_k)
\le2\min\{F_iG_H(j,k),F_jG_H(i,k),F_kG_H(i,j)\}.
\]
By MC5 and \(s_N^2=N^2/\lambda_N\),
\[
\boxed{\quad
0\le-d_{N,H}(i,j,k)
\le C_\rho\min\{k_{N,H}(i,j),k_{N,H}(i,k),k_{N,H}(j,k)\}.
\quad}
\tag{MC9}
\]
This bound is for the original positive magnetic target. Neither its sign nor the same pointwise bound is asserted for every odd \(L^2\) target allowed in the general OC Gaussian operator theorem.

## 3. Every close-pair diagonal, at a growing lattice cutoff

For any real \(L\ge0\), let
\[
D_{N,L}=\{(i,j,k)\in I_N^3:
 \min(|i-j|_\infty,|i-k|_\infty,|j-k|_\infty)\le L\}.
\tag{MC10}
\]
This is the union of all three close-pair events, not merely the set where all three sites are close. In particular it contains every repeated-label triple when \(L=0\).

First restrict to \(|i-j|_\infty\le L\). From MC9, using the \(k(i,k)\) member of the minimum,
\[
\begin{split}
\|d\,\mathbf1_{\{|i-j|_\infty\le L\}}\|^2
&\le \frac{C_\rho}{N^2\lambda_N^2}
 \sum_i\rho_i
 \left(\sum_{\substack{j\in I_N\\|i-j|_\infty\le L}}\rho_j\right)
 \left(\sum_{k\in I_N}\rho_k G_H(i,k)^2\right)\\
&\le C_\rho\frac{(L+1)^2\log(2+N)}{\lambda_N^2}.
\end{split}
\tag{MC11}
\]
All cell weights have been retained in the first line: \(\mu_N^3\) contributes \(N^{-6}\), while \(s_N^4\) contributes \(N^4/\lambda_N^2\).
The second line uses
\(\sum_i\rho_i\le C_\rho N^2\),
\(\sum_{|i-j|_\infty\le L}\rho_j\le C_\rho(L+1)^2\),
and MC6. The other two pair events have exactly the same estimate. The union bound therefore proves
\[
\boxed{\quad
\|d_{N,H}\mathbf1_{D_{N,L}}\|^2
\le C_\rho\,\frac{(L+1)^2\log(2+N)}{\lambda_N^2}.
\quad}
\tag{MC12}
\]
It is uniform in \(H,N,L\), with no off-diagonal scaling-limit or Riesz-kernel premise.

Consequently any deterministic \(L_N\ge0\) with
\[
L_N+1=o\!\left(\frac{\lambda_N}{\sqrt{\log(2+N)}}\right)
\tag{MC13}
\]
has \(\|d_{N,H}\mathbf1_{D_{N,L_N}}\|\to0\), uniformly over \(H\), through every real \(N\to\infty\). In particular the exact repeated-label mass vanishes. There are genuinely growing admissible cutoffs. For example any \(0<\gamma<1/3\) admits \(L_N=N^\gamma\), and the squared error is bounded by
\(C_\rho N^{2\gamma-2/3}\log(2+N)\).
An alternative cutoff closer to the available spectral scale is
\[
L_N=\frac{\lambda_N}{[\log(2+N)]^{3/2}}.
\tag{MC14}
\]
By MC7 it diverges, while \(L_N/N\le C_\rho[\log(2+N)]^{-3/2}\to0\). MC12 then gives \(O_\rho([\log(2+N)]^{-2})\). The additional \(+1\) is harmless since \(L_N\to\infty\).

This is a lattice-distance exclusion. It does not bound the source mass for every fixed positive physical separation cutoff \(\eta N\): substituting \(L=\eta N\) in MC12 does not give a useful uniform vanishing bound as \(\eta\downarrow0\) with only MC7.

## 4. Orthogonal compression of the complete cubic optimum

Use the actual OC Gaussian experiment
\[
A_\alpha(g)=\alpha T(g)+\sqrt\alpha W_N(g),
\qquad
V_\alpha=\alpha I+\alpha^2C,
\quad 0<\alpha\le1,
\]
where \(W_N\) is independent isonormal noise over \(\mathscr H_N\).
Let \(Q^G_1\) and \(Q^G_3\) be its complete linear and complete degree-at-most-three explained variances for \(X_{N,H}\). The cubic feature convention is
\[
\mathcal F_\alpha(g,h)
=A_\alpha(g)+\tfrac16:A_\alpha^{\otimes3}:_{V_\alpha}(h).
\tag{MC15}
\]
Normal ordering uses the full covariance \(V_\alpha\).

Multiplication by the symmetric far-triple indicator defines an orthogonal projection on the symmetric tensor space:
\[
P_{N,L}h=\mathbf1_{D_{N,L}^c}h,\qquad
P_{N,L}=P_{N,L}^*=P_{N,L}^2.
\tag{MC16}
\]
Define \(Q^G_{3,\mathrm{far}}\) by optimizing MC15 over every \(g\in\mathscr H_N\), but only \(h\in\operatorname{ran}P_{N,L}\). All linear features are kept. Far-triple normal ordering still produces linear contraction terms; these are allowed in the complete linear subspace. Thus the restriction is exactly an orthogonal compression of the cubic coefficient space after eliminating the full linear subspace.

More explicitly, retain OC's Schur objects
\[
\widehat S_\alpha=6\alpha^{-3}
 (D_\alpha-K_\alpha^*V_\alpha^{-1}K_\alpha),\quad
e_\alpha=d-\alpha U_{1,3}^*(I+\alpha C)^{-1}v.
\]
They obey, uniformly in \(N,H\),
\[
\widehat S_\alpha\succeq I,\quad
\|\widehat S_\alpha-I\|\le C_\rho\alpha,\quad
\|e_\alpha-d\|\le C_\rho\sqrt{V_*}\alpha,\quad
\|d\|\le C_\rho\sqrt{V_*}.
\tag{MC17}
\]
Writing \(P=P_{N,L}\), block elimination on the restricted space gives exactly
\[
Q^G_{3,\mathrm{far}}-Q^G_1
=\frac{\alpha^3}{6}
 \left\langle Pe_\alpha,
 \left(P\widehat S_\alpha P\big|_{\operatorname{ran}P}\right)^{-1}
 Pe_\alpha\right\rangle.
\tag{MC18}
\]
This is the inverse of a compression. No identity with \(P\widehat S_\alpha^{-1}P\) is claimed. The compressed operator is at least the identity and differs from it by at most \(C_\rho\alpha\), independently of the rank of \(P\). The zero-dimensional range convention makes MC18 valid if no far triple exists.

The same estimate as in OC25 now gives
\[
\left|\alpha^{-3}(Q^G_{3,\mathrm{far}}-Q^G_1)
-\frac16\|P_{N,L}d_{N,H}\|^2\right|
\le C_\rho V_*\alpha.
\tag{MC19}
\]
Nested feature spaces imply \(Q^G_3\ge Q^G_{3,\mathrm{far}}\ge Q^G_1\). Combining MC19 with OC25, orthogonality in MC16 and MC12 yields
\[
\boxed{\quad
0\le\alpha^{-3}(Q^G_3-Q^G_{3,\mathrm{far}})
\le C_\rho\left[
 \alpha+\frac{(L+1)^2\log(2+N)}{\lambda_N^2}\right].
\quad}
\tag{MC20}
\]
The fixed constant absorbs the uniform \(V_*\) for MC3. This controls the loss of the complete optimum, including every far-triple coefficient, rather than only one fixed polynomial trial.

At fixed \(N\), take the outer free-volume limit first. The observation set and the projection \(P_{N,L}\) are finite and fixed; the original Gaussian target has absolutely summable coefficients, and the finite moment and uniformly positive Gram bounds justify passing each source, Gram and inverse. Subsequently choose any deterministic \(\alpha_N\downarrow0\) and \(L_N\) satisfying MC13. Then the right side of MC20 tends to zero along all real \(N\). With MC14 and
\(\alpha_N=[\log(2+N)]^{-2}\), it is \(O_\rho([\log(2+N)]^{-2})\), which is integrable against \(dN/N\) on a tail.

There is no new Bernoulli/Gaussian comparison here. The observations are the full Gaussian record; only the allowed cubic tensors are restricted. No spin sites are deleted, no mask is changed, and neither complete mask-cubic equivalence nor convergence of a full posterior is inferred.

## 5. Conditional appendix: a row-value tail would extract a fixed positive probe

The remaining gap can be stated more sharply than bounded operator norm. Consider the extra condition
\[
r(M):=\sup_{\substack{N\ge N_0,\ H\\i\in I_N}}
 \sum_{j\in I_N}\mu_{N,j}k_{N,H}(i,j)
 \mathbf1_{\{k_{N,H}(i,j)>M\}}
 \ \longrightarrow0\quad(M\to\infty).
\tag{MC21}
\]
It is sufficient to bound this quantity with the infinite critical kernel, since \(k_H\le k_\infty\) entrywise and \(t\mapsto t\mathbf1_{\{t>M\}}\) is increasing for \(t\ge0\). **MC21 has not been proved for the actual critical model here.** The bounded row sum in MC5 does not itself imply it.

To see what this additional input would achieve, let \(C_0\) be the constant in MC9. On \(\{|d|>C_0M\}\), all three pair kernels exceed \(M\), and
\[
|d(i,j,k)|^2\le C_0^2k(i,j)k(i,k).
\]
Dropping the third pair restriction and summing the remaining two independently therefore gives
\[
\begin{split}
\|d\,\mathbf1_{\{|d|>C_0M\}}\|^2
&\le C_0^2\sum_i\mu_{N,i}
 \left(\sum_j\mu_{N,j}k(i,j)\mathbf1_{\{k(i,j)>M\}}\right)^2\\
&\le C_\rho r(M)^2.
\end{split}
\tag{MC22}
\]
Here \(\mu_N(I_N)\le C_\rho\) uniformly. Thus MC21 supplies uniform integrability of the squared source density on the weighted triple space.

Suppose, additionally, that after the prescribed outer limit
\(\liminf_{N\to\infty}\|d_N\|^2\ge a>0\).
For all sufficiently large \(N\), the full norm is at least \(a/2\). Choose one fixed \(M\) so that MC22 is at most \(a/4\). On the complement \(|d|\le C_0M\), use \(d^2\le C_0M|d|\) and \(-d\ge0\) to obtain
\[
\sum_{i,j,k}\mu_{N,i}\mu_{N,j}\mu_{N,k}[-d_N(i,j,k)]
 \ge \frac{a}{4C_0M}>0.
\tag{MC23}
\]
Choose one fixed nonnegative smooth profile \(h\) equal to one on \(\operatorname{supp}\rho\). Its mixed amplitude is precisely the left side:
\[
A_N=-\kappa_4(X_N,T_N(h),T_N(h),T_N(h)).
\]
The positive-source mixed inequality SO35/OC36 now gives, with
\(n_N=\|h\|^2_{\mathscr H_N}=\mu_N(I_N)\to\int\rho>0\),
\[
-\kappa_4(X_N)\ge\frac{A_N^4}{8n_N^6},
\qquad
\frac{-\kappa_4(X_N)}{2(EX_N^2)^2}\ge c_{\rho,a,M}>0.
\tag{MC24}
\]
This is the original Gaussian magnetic fourth deficit; its normalization cancels exactly.

This appendix is an implication with two missing actual inputs, MC21 and a nonvanishing complete source norm. The unconditional shrinking-distance exclusion MC12 is not a proof of MC21. In the independent-star obstruction OC33–OC35, represented on a probability-weighted observed set, the covariance density grows with the number of stars on the same-star blocks; its large-value row tail does not vanish uniformly. Thus that example is consistent with both MC22 and MC24.

## 6. Evidence, scope and failure record

The exact source objects of the finite argument are listed below. All pre-batch repository sources refer to commit [047b2744f581ba861fe41424c559588792a20d72](https://github.com/TheorySwampland/ising-model/tree/047b2744f581ba861fe41424c559588792a20d72), tree bc88bef97e666436be5d298f290f406115721d8a. The current OC is the post-review-scope revision, not a committed upstream object.

| Source | Bytes | SHA256 | Read and use |
| --- | ---: | --- | --- |
| Own SO main | 21,394 | 90b602c79259ad5b985f33e1be90400c46b7d74a91bd696524541df6eb8654e9 | Previously full read; §§3–4,6–7 reread for the precise cell normalization, positive target envelope, squared-plane IR bound and positive mixed inequality |
| Own SO review | 15,944 | d9a003a80bd754d5c94bb1076c09b695a580c53be806c48db59e240b8e9401f2 | Previously full read and source audit, including SO35 |
| Current OC main | 34,718 | d741f5c62b88db8ea26808c3307829f89f7e99184b901fa018196c7f675d6067 | Complete author reconstruction; §§2–4 provide the actual finite operator/Schur theorem; independent review in progress |
| Peer AL main | 23,495 | c96716a225b432a6bc9f723eda5935b8eb155468a57f88dbfbe34fc53c170817 | Complete fixed-source read; only the already established all-real susceptibility-to-spectral upgrade is used |
| Peer AL review | 17,074 | 3def8d726b03bcec805d4b8529517aaa26296b58354e58e11b09a0f249561d7b | Complete fixed-source independent review read |

Their Git blobs are respectively ce911f807040958e116d17113ce1d529c4325006, 7e0551ca306f01f7b3b7b6e9dd9e0775d68686c4, 6279eff8d6cbe2a07497fbffde17270511c9b711, 102fe470303792220415117903743aed5a73e852 and 3d75f6f0d215f4f95263a20b639affbf6f46e618. The original susceptibility and primary infrared/MMS source identities and limited reading scopes remain in OC §1; they are not newly expanded here. No new standalone finite checker is needed for this source estimate and compression proof. OC's exact finite Gram calibration remains evidence for its input algebra, not a proof of geometric concentration bounds.

The successful new statements are MC12 and MC20: a full close-pair-union source exclusion at a growing lattice cutoff, and its complete Gaussian optimum consequence. The failed strengthening is explicit: the available bound does not control a fixed fraction of the macroscopic distance, does not give MC21, and does not turn a positive complete cubic coefficient into an actual magnetic deficit unconditionally. Neither positivity of that coefficient nor the original fixed-power, non-Gaussian conformal limit has been established.

