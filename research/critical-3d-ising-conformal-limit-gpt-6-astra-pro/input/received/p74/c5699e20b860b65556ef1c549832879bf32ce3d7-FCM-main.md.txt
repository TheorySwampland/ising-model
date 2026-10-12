# A positive-time mass–curl payment for bounded connected components, including cycles

Ising 3.3.5 continuation, 2026-10-12 UTC. Author: /root/advance_actual_average. Candidate identity: **FCM-author-v1**, subsequent to the frozen AC and MC candidates. Root proposed restricting each trace to its root's positive-coupling block and restoring the exact original block weights; this is author-side mathematical guidance, not an independent review. None of the frozen files is changed. This manuscript requires a new complete independent nonauthor proof review.

## 1. Result and scope

The mass–curl hypothesis MC9 can be proved for an explicit positive-time interval on every finite graph whose positive-coupling connected components have bounded size, with equal positive full source weights and the original global rates \(q_i=w_i/\max_jF_j\). The interval depends on the largest connected-component size, and is independent of the number of such components. In particular it includes arbitrarily many genuine triangles and four-vertex components with cycles, with arbitrary finite ferromagnetic pair couplings. The proof uses the actual output, the original complete-current component probabilities, the original current-component Gram law, and every pair likelihood normalizer.

For equal positive source weights, the resulting sufficient intervals are

\[
\begin{array}{c|c|c}
\text{maximum block size}&\text{MC9 holds}&
   \mathcal L(t)\text{ is nonincreasing and }\mathcal L(t)\le1\\ \hline
n_*=3&t\rho\le1/16&t\rho\le1/13\\
n_*=4&t\rho\le1/20&t\rho\le1/16.
\end{array}
\tag{FCM1}
\]

Here \(\rho=\|\operatorname{Cov}_0(s)\|_{\rm op}\le1\) on the full observation set. The original \(T_0\) and Gram law are retained across the connected components. No forest assumption is used. A finite disjoint union of triangles with all three edges positive in each triangle is a nonforest covered by the first row.

This is a finite positive-time theorem, not a time-Taylor remainder or an inference from the numerical checks described at the end. Its interval decreases when the largest positive-coupling connected component grows. It does not establish a uniform interval for growing connected three-dimensional graphs, pay the original moving fourth-cumulant Hessian, or close the original non-Gaussian conformal scaling-limit problem.

## 2. Exact inherited model and likelihood objects

Use the finite zero-field ferromagnetic model of AC and MC on a loopless graph with finite pair couplings \(J_e\ge0\), with full nonnegative source
\(X=\sum_xw_x\sigma_x\), \(G_{ij}=E_0\sigma_i\sigma_j\), \(F=Gw\),
observed spins \(s_i=\sqrt{q_i}\sigma_i\), and given rates satisfying
\(q_iF_i\le w_i\). Let \(I=\{i:q_i>0\}\),
\(A=\operatorname{Cov}_0(s)\) on the full \(I\), and
\(0<\rho=\|A\|_{\rm op}\le1\).
The nontrivial root set consists of \(k\in I\) with
\(f_k=E_0Xs_k>0\). The zero-source-tensor case is omitted before any normalization.

Let \(Q_k\) be the original RP source-plus-vacuum complete-union component law with both physical marked endpoints retained. In particular \(k\in C\) for every component in its support, including the repeated-endpoint case. The full source weights and this law are fixed at time zero.

Write \(z=O_t=t s+B_t^{\rm raw}\) for the one actual observation, with Brownian noise independent of the original spins, and
\(h_i=\sqrt{q_i}z_i\). With normalized finite moment generating functions
\(\zeta_U(z)=E_{\mu_U}e^{z\cdot s_U}\), set

\[
R_C(z)=\frac{\zeta_{\Lambda\setminus C}(z)}{\zeta_\Lambda(z)},
\qquad
d_C(z)=E_hs-\widetilde E_{\Lambda\setminus C,h}s,
\qquad
M_C=\sum_{i\in C\cap I}q_i,
\]

\[
B_C=A-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,0}(s),
\qquad
g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}.
\]

Complement observables are extended by zero on \(C\), and physical fields outside \(I\) are zero. The initial \(B_C\) is symmetric and entrywise nonnegative; positive semidefiniteness is not assumed. Keep

\[
a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)
       =2f_kE_{Q_k}(B_C)_{ij},
\quad
T_0=\sum_{kij}a_{kij}^2,
\quad
\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]

All ordered observation labels, including repetitions, are retained. Because both components contain an active root, \(g_k(C,D)\ge q_k^2>0\).

Let \(q_\Sigma=\sum_Iq_i\) and \(\varphi_t\) be the Gaussian density of covariance \(tI\). The actual density and exact pair output are

\[
p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_\Lambda(z),
\qquad
S_{C,D}=R_C^2R_D^2,
\qquad
\mathfrak Z_{C,D}=E_{P_t}S_{C,D},
\qquad
\nu_{C,D,t}=\frac{p_tS_{C,D}}{\mathfrak Z_{C,D}}.
\]

Thus

\[
p_tS_{C,D}
=\varphi_t e^{-tq_\Sigma/2}
 \frac{\zeta_{\Lambda\setminus C}^{\,2}
       \zeta_{\Lambda\setminus D}^{\,2}}
      {\zeta_\Lambda^{\,3}}.
\]

Every pair normalizer is positive and finite, but no individual uniform bound is assumed. Define the same fixed-matrix likelihood objects as MC:

\[
U_k=E_{Q_k}[R_C^2B_C],\qquad
G_k=E_{Q_k}[R_C^2B_C(M_C-\|d_C\|^2)],
\]

\[
W_{kij\ell}=\partial_\ell(U_k)_{ij}-\partial_j(U_k)_{i\ell},
\qquad
\mathcal L(t)=E_{\Pi_0}\mathfrak Z_{C,D}
=\frac4{T_0}\sum_k f_k^2E_{P_t}\|U_k\|_{\rm HS}^2.
\]

All expectations below are finite actual expectations. They never use a second independently sampled output.

## 3. A pointwise tensor projection that bounds the curl

For any real three-index array \(F\) symmetric in its first two indices, define its complete symmetrization by

\[
(\mathsf SF)_{ij\ell}
=\frac13(F_{ij\ell}+F_{i\ell j}+F_{j\ell i}).
\]

This is the orthogonal projection onto the fully symmetric tensors. To check it directly, the six permutation terms in complete symmetrization collapse to the displayed three terms because \(F_{ij\ell}=F_{ji\ell}\). Its image is fully symmetric, and its difference from \(F\) is orthogonal to every fully symmetric array.

Let \(c=\sum_{ij\ell}F_{ij\ell}F_{i\ell j}\). Relabeling the summed indices, and using the first-two-index symmetry, gives the same \(c\) for each of the three cross products in \(\|\mathsf SF\|^2\). Hence

\[
\|\mathsf SF\|_{\rm HS}^2
=\frac13\|F\|_{\rm HS}^2+\frac23c.
\]

It follows exactly that

\[
\boxed{
\frac12\sum_{ij\ell}(F_{ij\ell}-F_{i\ell j})^2
=\frac32\bigl(\|F\|_{\rm HS}^2-\|\mathsf SF\|_{\rm HS}^2\bigr)
=\frac32\|F-\mathsf SF\|_{\rm HS}^2
\le\frac32\|F\|_{\rm HS}^2.
}
\tag{FCM2}
\]

Apply this separately at each root and output to
\(F_{ij\ell}=\partial_\ell(U_k)_{ij}\). Its required symmetry follows from symmetry of every fixed \(B_C\). It does not require \(U_k\) to be a Hessian, or require symmetry between the root \(k\) and an observation index.

## 4. The actual mass, self-score energy, and gradient remain together

Introduce the following nonnegative exact quantities under the original weights:

\[
\begin{split}
\mathcal M(t)
&=E_{\Pi_0}\!\left[\mathfrak Z_{C,D}(M_C+M_D)\right],\\
\mathcal E_{\rm self}(t)
&=E_{\Pi_0}\!\left[
 \mathfrak Z_{C,D}E_{\nu_{C,D,t}}
    (\|d_C\|^2+\|d_D\|^2)\right],\\
\mathcal E_{\nabla}(t)
&=\frac4{T_0}\sum_k f_k^2E_{P_t}\|\nabla U_k\|_{\rm HS}^2,
\qquad
\mathcal E_{\rm curl}(t)
=\frac4{T_0}\sum_k f_k^2E_{P_t}\frac12\|W_k\|_{\rm HS}^2.
\end{split}
\]

The exact \(C,D\) interchange symmetry of \(\Pi_0\), \(S_{C,D}\), and \(\nu_{C,D,t}\) gives

\[
\frac4{T_0}\sum_kf_k^2E_{P_t}
       [2\langle U_k,G_k\rangle_{\rm HS}]
=\mathcal M(t)-\mathcal E_{\rm self}(t).
\]

For example, direct expansion of the left side is
\(2E_{\Pi_0}[\mathfrak Z_{C,D}E_\nu(M_D-\|d_D\|^2)]\);
averaging it with its \(C,D\) interchange proves the identity. In particular, the negative \(-\|d_C\|^2\) inside \(G_k\) has not been discarded or assigned a favorable sign.

The finite actual generator balance MC3 and the definition of the MC7 remainder therefore give the exact joint identities

\[
\boxed{
\begin{split}
\mathcal L'
&=-\mathcal M+\mathcal E_{\rm self}+\mathcal E_\nabla,\\
\mathcal R_{\rm curl}
&=-\mathcal M+\mathcal E_{\rm self}+\mathcal E_{\rm curl}.
\end{split}
}
\tag{FCM3}
\]

These identities include every original pair mass.

Now use the AC15 covariance-resolvent estimate, valid for
\(0<t\rho<1/4\). Write

\[
H_t=A^2(I-4tA)^{-1},
\qquad
\Xi_t=\operatorname{tr}H_t.
\]

Under each \(\nu_{C,D,t}\), the same estimate applies to two coordinates of the same deletion score, or to one coordinate of each of the two scores. All such scores are odd under the global sign change and have zero pair-law mean. Consequently

\[
E_{\nu_{C,D,t}}\|d_C\|^2\le t\Xi_t,\qquad
E_{\nu_{C,D,t}}\|d_D\|^2\le t\Xi_t,
\qquad
E_{\nu_{C,D,t}}d_C\cdot d_D\le t\Xi_t.
\]

Multiplying back by each positive \(\mathfrak Z_{C,D}\), with the original \(\Pi_0\), proves
\(\mathcal E_{\rm self}\le2t\Xi_t\mathcal L\).
Also

\[
\nabla_\ell(U_k)_{ij}
=-2E_{Q_k}[R_C^2(B_C)_{ij}(d_C)_\ell]
\]

gives by exact expansion

\[
\mathcal E_\nabla
=4E_{\Pi_0}\!\left[
 \mathfrak Z_{C,D}E_{\nu_{C,D,t}}d_C\cdot d_D\right]
\le4t\Xi_t\mathcal L.
\]

There is no pairwise sign assertion for \(d_C\cdot d_D\); the left side is nonnegative because it is the original squared gradient. Finally FCM2 gives
\(\mathcal E_{\rm curl}\le\tfrac32\mathcal E_\nabla\).
Thus

\[
\boxed{
\begin{split}
0\le\mathcal E_{\rm self}&\le2t\Xi_t\mathcal L,\\
0\le\mathcal E_\nabla&\le4t\Xi_t\mathcal L,\\
0\le\mathcal E_{\rm curl}&\le6t\Xi_t\mathcal L,\\
\mathcal L'&\le-\mathcal M+6t\Xi_t\mathcal L,\\
\mathcal R_{\rm curl}&\le-\mathcal M+8t\Xi_t\mathcal L.
\end{split}
}
\tag{FCM4}
\]

FCM4 is a concrete joint actual mass/score inequality. The trace fee is explicit and remains a limitation for growing observation sets. It is not deleted, hidden in a pair normalization, or replaced by a determinant estimate.

## 5. Deterministic sufficient conditions and the finite-cycle theorem

Let \(q_*=\min\{q_k:f_k>0\}>0\), the minimum rate over active roots. Both original components contain their marked root, so pointwise on the original component pairs
\(M_C+M_D\ge2q_*\). Restoring the actual positive pair mass gives

\[
\mathcal M(t)\ge2q_*\mathcal L(t).
\]

Therefore FCM4 proves the explicit deterministic sufficient conditions

\[
\boxed{
\begin{array}{ll}
4t\Xi_t\le q_*&
 \Longrightarrow\ \mathcal R_{\rm curl}(t)\le0
 \quad\text{and hence MC9 at }t,\\
3t\Xi_t\le q_*&
 \Longrightarrow\ \mathcal L'(t)\le0.
\end{array}
}
\tag{FCM5}
\]

These conditions involve only the initial covariance matrix, the original rates, and time. They are not hypotheses about an unknown positive-time remainder. Since \(t\Xi_t\) is nondecreasing on \(0<t\rho<1/4\), satisfaction at a terminal time implies satisfaction at all smaller positive times. The initial value is exactly \(\mathcal L(0)=1\), so the second condition on an interval gives \(\mathcal L(t)\le1\).

Specialize now to the full equal source \(w_x=c>0\) on all \(n\) vertices and the required original prescription \(q_i=w_i/\max_jF_j\). Put
\(\chi_{\max}=\max_j\sum_xG_{jx}\). Then

\[
q_i=q=\chi_{\max}^{-1},\qquad
q_iF_i\le w_i,\qquad
A=qG,\qquad
\operatorname{tr}A=nq,\qquad
0<\rho=\|A\|_{\rm op}\le1.
\]

The operator bound follows because \(G\) is symmetric and entrywise nonnegative, and every row sum of \(qG\) is at most one. These are the given source and rates, with no rescaling or removal of observed coordinates.

For every eigenvalue \(0\le\lambda\le\rho\) of \(A\),

\[
\frac{\lambda^2}{1-4t\lambda}
\le\frac{\rho\lambda}{1-4t\rho}.
\]

Summing gives

\[
\Xi_t\le\frac{\rho\,nq}{1-4t\rho}.
\tag{FCM6}
\]

Here \(q_*=q\). Combining the original negative mass with both score terms, FCM4–FCM6 yield

\[
\boxed{
\begin{split}
\mathcal R_{\rm curl}(t)
&\le
-\,2q\,\frac{1-4(n+1)t\rho}{1-4t\rho}\,\mathcal L(t),\\
\mathcal L'(t)
&\le
-\,2q\,\frac{1-(3n+4)t\rho}{1-4t\rho}\,\mathcal L(t).
\end{split}
}
\tag{FCM7}
\]

Hence on every such \(n\)-vertex graph,

\[
\boxed{
\begin{array}{ll}
0\le t\rho\le[4(n+1)]^{-1}
&\Longrightarrow\ \text{MC9 holds throughout this interval},\\
0\le t\rho\le(3n+4)^{-1}
&\Longrightarrow\ \mathcal L(t)\text{ is nonincreasing and }\mathcal L(t)\le1.
\end{array}
}
\tag{FCM8}
\]

For positive times strictly inside the latter interval, the displayed derivative upper bound is strictly negative because \(q>0\) and \(\mathcal L>0\). At zero the assertions use continuity and the exact initial value. Inserting \(n=3,4\) proves the single-block cases of FCM1. Section 6 proves its uniform extension over an arbitrary finite number of blocks. Since \(\rho\le1\), the same numerical thresholds on \(t\) alone are sufficient.

No edge has been deleted to turn a graph into a forest. In particular FCM8 is a positive-time likelihood payment on all finite ferromagnetic triangles with full equal source, including every triangle with all three couplings strictly positive, and on all four-vertex ferromagnets with full equal source. Its constants are sufficient bounds, not asserted sharp thresholds.

## 6. Exact block restriction and stability under disjoint replication

Let \(\Lambda=\bigsqcup_{b=1}^m\Lambda_b\) be the connected components of the graph of strictly positive couplings. Edges of coupling zero contribute zero to the Hamiltonian, so this is an exact factorization of the original model. Keep the equal full source \(w_x=c>0\) and the same original global rate \(q=1/\chi_{\max}\) from Section 5. In particular, all original vertices remain observed. The number \(m\) is any finite number.

Write \(n_b=|\Lambda_b|\) and \(X_b=c\sum_{x\in\Lambda_b}\sigma_x\). Independence of the original spin blocks gives

\[
X=\sum_bX_b,\qquad
G=\bigoplus_bG^b,\qquad
A=\bigoplus_bA_b,\qquad A_b=qG^b.
\]

The same \(q\) occurs in every block. It is generally different from the rate one would obtain by applying the maximum-\(F\) prescription anew inside that block; no such change of rates is made. Set
\(\rho_b=\|A_b\|_{\rm op}\), so
\(\rho=\max_b\rho_b\le1\) and
\(\operatorname{tr}A_b=n_bq\).

**Component support and exact exterior cancellation.**
If \(k\in\Lambda_b\), the support of a current contains only edges of positive coupling, apart from zero-weight configurations. Its complete connected root component \(C\) therefore lies in \(\Lambda_b\). Any first-current source endpoint \(x\) must also lie in this same component: a current has an even number of odd vertices in each connected component of its support. For \(x=k\), the retained marked root still lies in \(\Lambda_b\). Thus every source contribution to \(Q_k\) is already from \(X_b\), and \(F_k=E_0X_b\sigma_k\).

Both normalized partitions and moment generating functions factor. For \(C\subseteq\Lambda_b\),

\[
\begin{split}
Z_\Lambda(0)&=\prod_a Z_{\Lambda_a}(0),&
\zeta_\Lambda(z)&=\prod_a\zeta_{\Lambda_a}(z_a),\\
Z_{\Lambda\setminus C}(0)
 &=Z_{\Lambda_b\setminus C}(0)\prod_{a\ne b}Z_{\Lambda_a}(0),&
\zeta_{\Lambda\setminus C}(z)
 &=\zeta_{\Lambda_b\setminus C}(z_b)
       \prod_{a\ne b}\zeta_{\Lambda_a}(z_a).
\end{split}
\]

Consequently the partition factor in the original \(Q_k\) is exactly its block factor, and

\[
R_C^\Lambda(z)=
 \frac{\zeta_{\Lambda_b\setminus C}(z_b)}{\zeta_{\Lambda_b}(z_b)}
=:R_C^b(z_b).
\]

The internal current weights on \(C\), the original \(F_k\), and the source sum have not changed. Hence \(Q_k\) is exactly the root-component law of the induced block, with the original source restricted only by this algebraic factorization.

The full and deleted means agree on every other block. Their covariance matrices on those blocks agree as well, both at zero field and at the actual field. Thus \(d_C\) and \(B_C\) vanish outside \(\Lambda_b\); \(M_C=q|C|\) has no contribution there. For roots \(k\in\Lambda_b\), \(U_k,G_k\), all their nonzero gradient coordinates, and the curl also have support in \(\Lambda_b\) and depend only on \(z_b\). Their full-coordinate squared norms equal their block-coordinate squared norms. The resolvent and \(H_t\) are direct sums because \(A\) is a direct sum.

**Actual law and the individual pair mass.**
The original independent Brownian coordinates and independent spin blocks give
\(P_t^\Lambda=\bigotimes_aP_{a,t}\), with the same global rates in each factor. For any supported original pair \(C,D\subseteq\Lambda_b\),

\[
\boxed{
\begin{split}
p_t^\Lambda(z)S_{C,D}(z)
 &=p_{b,t}(z_b)S_{C,D}(z_b)\prod_{a\ne b}p_{a,t}(z_a),\\
\mathfrak Z_{C,D}^\Lambda(t)&=\mathfrak Z_{C,D}^b(t),\\
\nu_{C,D,t}^\Lambda
 &=\nu_{C,D,t}^b\otimes\bigotimes_{a\ne b}P_{a,t}.
\end{split}
}
\tag{FCM9}
\]

Integration of the untouched actual probability laws on unrelated blocks explains the second equality. It does not set the remaining pair normalizer to one. Within \(\Lambda_b\), its exact density still contains
\(\zeta_{\Lambda_b\setminus C}^2
 \zeta_{\Lambda_b\setminus D}^2/\zeta_{\Lambda_b}^3\).
No exterior partition inside this connected block has been removed.

**The original tensor and Gram weights.**
A joint cumulant vanishes if its arguments split into independent blocks. Decomposing the one full source as \(\sum_bX_b\), linearity of the cumulant in that source shows that \(a_{kij}=0\) unless \(k,i,j\) all belong to the same block; within that block it equals the cumulant with \(X_b\). Also \(f_k=E_0X_bs_k\) for \(k\in\Lambda_b\).

Let

\[
T_{0,b}=\sum_{k,i,j\in\Lambda_b}a_{kij}^2,
\qquad
\theta_b=\frac{T_{0,b}}{T_0}.
\]

Each \(T_{0,b}>0\): for any \(k\in\Lambda_b\), the retained marked root gives \(a_{kkk}=2f_kq>0\). Full matrix Gram factors for components in \(\Lambda_b\) equal their block Gram factors because their other entries are zero. Define \(\Pi_{0,b}\) using those unchanged \(f_k,Q_k,B_C,g_k\), with denominator \(T_{0,b}\). Then exactly

\[
\boxed{
T_0=\sum_bT_{0,b},\qquad
\sum_b\theta_b=1,\qquad
\Pi_0(k,C,D)=\theta_b\Pi_{0,b}(k,C,D)
\quad(k\in\Lambda_b).
}
\tag{FCM10}
\]

The block-normalized probability is merely notation for this exact conditional part of the original Gram law. Its weight \(\theta_b\) is retained in every return to the original quantity.

For each block, use the same definitions of \(\mathcal L_b,\mathcal M_b,
\mathcal R_{{\rm curl},b}\), and the score energies, with \(T_{0,b}\) in the displayed block normalization. FCM9–FCM10 give, without changing any pair likelihood,

\[
\boxed{
\mathcal L=\sum_b\theta_b\mathcal L_b,\qquad
\mathcal M=\sum_b\theta_b\mathcal M_b,\qquad
\mathcal R_{\rm curl}
  =\sum_b\theta_b\mathcal R_{{\rm curl},b}.
}
\tag{FCM11}
\]

The same weighted identity holds for each score energy. The \(\theta_b\) are fixed zero-time numbers, so
\(\mathcal L'=\sum_b\theta_b\mathcal L_b'\).
Finite sums and the finite differentiability already proved justify this equality.

**Pay each root's trace in its own block.**
Apply the written argument FCM3–FCM6 inside \(\Lambda_b\). It only uses the unchanged uniform rate \(q\), the bound \(\rho_b\le1\), and
\(\operatorname{tr}A_b=n_bq\); it does not require \(q\) to equal an independently retuned block rate. The relevant trace is

\[
\Xi_{b,t}=\operatorname{tr}
 [A_b^2(I-4tA_b)^{-1}]
\le\frac{\rho_b n_bq}{1-4t\rho_b}.
\]

Thus FCM7 holds for \(\mathcal R_{{\rm curl},b}\) and \(\mathcal L_b'\), with \(n_b,\rho_b\) in place of \(n,\rho\), and with the very same \(q\). The denominators are positive for \(t\rho<1/4\).

Put \(n_*=\max_b n_b\). If
\(t\rho\le[4(n_*+1)]^{-1}\), every block's MC remainder is nonpositive. If
\(t\rho\le(3n_*+4)^{-1}\), every block likelihood is nonincreasing. Sum with the original positive \(\theta_b\), using FCM11. This proves the global original-law result

\[
\boxed{
\begin{array}{ll}
0\le t\rho\le[4(n_*+1)]^{-1}
&\Longrightarrow\ \text{MC9 for the full original graph},\\
0\le t\rho\le(3n_*+4)^{-1}
&\Longrightarrow\
 \mathcal L(t)\text{ is nonincreasing and }\mathcal L(t)\le1.
\end{array}
}
\tag{FCM12}
\]

Neither bound depends on \(m\), the total observation count, or a sum of unrelated block traces. The connected-component size \(n_*\) remains explicit. Since \(\rho\le1\), the numerical conditions on \(t\) alone in FCM1 hold for any finite number of components of the indicated maximum size.

For disjoint identical copies with the same equal source weights, the global \(\chi_{\max}\), rate \(q\), and each copy's law remain unchanged. Also \(T_0\) is the number of copies times the one-copy \(T_0\), so every \(\theta_b\) is its reciprocal. In this case \(\mathcal L\) and the normalized MC remainder are exactly the one-copy quantities, not merely bounded by the one-copy constants. This establishes stability under disjoint replication while keeping the original normalization. It makes no infinite-source or infinite-volume assertion.


## 7. What this payment does and does not establish

The paid relation FCM4 keeps the actual \(-\|d_C\|^2\) contribution to \(G_k\) and bounds it jointly with the original gradient and curl energies. It gives a checkable sufficient condition FCM5 for unequal positive rates as well. Those rates may make \(q_*\) small, so no uniform conclusion over arbitrary heterogeneous sources is inferred.

The equal-source specialization uses the explicit connected size in FCM6, and Section 6 shows that unrelated independent components add no trace cost. The final interval still shrinks when \(n_*\), the size of the largest positive-coupling connected component, grows. In particular, this limitation persists along growing connected three-dimensional graphs. The result is uniform under disjoint replication of bounded components; it is not a general fixed-time theorem for arbitrary connected graphs. The numerical diagnostics below do not remove this limitation.

The original fourth tensor still uses the moving
\(H_C(z)=\operatorname{Cov}_h(s)-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(s)-2d_Cd_C^T\), whereas \(U_k\) uses the initial \(B_C\). Thus even FCM12's unconditional \(\mathcal L(t)\le1\) on this class of finite nonforests leaves that moving-Hessian comparison unpaid. No original relative fourth-tensor upper or new three-dimensional limit passage is claimed.

## 8. Separate numerical diagnostics and source boundary

Before writing this proof, the author ran a floating-point finite-spin/current reconstruction and product Gauss–Hermite diagnostic in the separate script `mass_curl_cycle_probe.py`. It used \(q=w/\max F\), the original \(Q_k\), every \(B_C\), and one shared actual output with density
\(\varphi_t e^{-tq_\Sigma/2}\zeta_\Lambda\). The exact mathematical recursion for its current weights is the original complete-component decomposition

\[
Z_U(0)^2G^U_{xk}
=\sum_{\substack{C\subseteq U\\x,k\in C}}
 W_{xk}(C)Z_{U\setminus C}(0)^2,
\]

with both marked endpoints retained. The floating-point implementation recursively subtracts proper components; it is not an interval-certified current enumeration or quadrature.

The recorded first scan contained 21 models and times \(0.05,0.15,0.24\): one independent model, triangles at four couplings with two source patterns, and four-cycles and \(K_4\) at three couplings with two source patterns. All sources in that scan were strictly positive. The diagnostic found no positive MC remainder at those 63 parameter/time points. It does not establish any exact sign, prove the unrestricted MC9 hypothesis, or certify its own quadrature error. The analytic proofs FCM2–FCM12 do not rely on those floating-point outputs.

The mathematical premises are the finite RP current identities, MC's exact generator/Gram balance, and reviewed AC15's exact-pair score covariance bound, all with their unchanged actual normalizers. The new tensor projection and the complete chain to FCM12 are proved above. Actual file identities, reading scopes, diagnostic-code identities, and review status are recorded in the separate companion source/freeze ledger. No previously frozen AC or MC source claim about mathematical programs is changed by these subsequent, separately recorded diagnostics.

