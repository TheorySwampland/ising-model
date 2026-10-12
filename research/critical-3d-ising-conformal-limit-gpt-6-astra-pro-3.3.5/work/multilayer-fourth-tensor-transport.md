# Zero-field multilayer fourth-tensor transport and the exterior partition gap

Research scratch, Ising 3.3.5 continuation, 2026-10-12. Sole derivation author: subagent `/root/survey_response`. This is a candidate for independent checking, not a reviewed or adopted repository theorem. No peer unit has been edited. Its finite-graph proof is below; its relation to the original posterior is stated separately and remains incomplete.

The current repository comparison snapshot is `66db65ab170ca7b90a0975f4200100c215edb10d`. The original source and original fourth-tensor norm are retained. This note does not prove a fixed-positive-time relative upper bound for the actual shared-output posterior.

## 1. Setup and assertion

Let a finite zero-field ferromagnetic Ising model have covariance matrix $G$, strictly positive source weights $w$, source $X=\sum_iw_i\sigma_i$, and nonnegative observation rates $q_i$. Write $Q=\operatorname{diag}(q)$, $D=\sqrt Q$, $F=Gw$, and assume

\[
q_iF_i\le w_i\quad\text{for every }i.
\tag{MT1}
\]

Only active coordinates $I=\{i:q_i>0\}$ are used as observer indices. The standard positive weighted-row argument gives

\[
A=DGD\big|_{I\times I},\qquad \rho=\|A\|_{\rm op}\le1.
\tag{MT2}
\]

For completeness, with $x_i=w_i/\sqrt{q_i}>0$ on $I$,

\[
(Ax)_i\le\sqrt{q_i}F_i\le x_i.
\]

The first inequality allows source weights outside $I$. Symmetry and nonnegative entries imply the Schur operator bound. Since $G$ is a covariance matrix, $A$ is positive semidefinite.

Define the original source tensor, with ordered physical observer occurrences and all coincidences retained,

\[
a_{ijk}=-\kappa_0(X,\sqrt{q_i}\sigma_i,
                       \sqrt{q_j}\sigma_j,\sqrt{q_k}\sigma_k),
\qquad T_0=\sum_{i,j,k\in I}a_{ijk}^2.
\tag{MT3}
\]

Take $m$ independent copies of precisely this model at $t=0$. Let $B$ be a symmetric $m\times m$ matrix with nonnegative entries, zero diagonal, and maximum row sum at most $d$. At time $t$, add the ferromagnetic coupling

\[
J_{(b,i),(c,i)}(t)=tB_{bc}q_i\quad(b<c).
\tag{MT4}
\]

All original within-copy couplings are fixed. Let the source remain $X_r$ in one fixed copy $r$; it is not rescaled or replaced by a stronger source. Define the complete three-observer tensor over all $m$ copies:

\[
a^{(r)}_t((b,i),(c,j),(e,k))
=-\kappa_t(X_r,\sqrt{q_i}\sigma_i^b,
                  \sqrt{q_j}\sigma_j^c,\sqrt{q_k}\sigma_k^e).
\tag{MT5}
\]

**Finite-graph assertion.** For $0\le t<1/d$, with the evident unrestricted interpretation when $d=0$,

\[
\boxed{
\|a^{(r)}_t\|_{\rm HS}^2
\le
\|(I-tB)^{-1}e_r\|_2^2(1-\rho d t)^{-6}T_0
\le
(1-dt)^{-2}(1-\rho d t)^{-6}T_0.
}
\tag{MT6}
\]

In particular, the last upper bound is at most $(1-dt)^{-8}T_0$. In the bilayer case $B=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$, the first bound becomes

\[
\|a^{(1)}_t\|_{\rm HS}^2
\le\frac{1+t^2}{(1-t^2)^2}(1-\rho t)^{-6}T_0.
\tag{MT7}
\]

The left side is an annealed, zero-field multilayer tensor. It is not the tensor averaged over the original Gaussian observation output.

## 2. The closed four-leg differential inequality

Write $\mathsf G_t$ for the full multilayer zero-field covariance, $H=B\otimes Q$, and

\[
P_t(v_1,v_2,v_3,v_4)=-\kappa_t(\sigma_{v_1},\sigma_{v_2},
                                         \sigma_{v_3},\sigma_{v_4})\ge0.
\]

We use the standard zero-field signed Ursell inequalities at orders four and six. They hold for repeated physical occurrences as well: $\kappa_4\le0$ and $\kappa_6\ge0$. One primary source explicitly stating this repeated-label scope is Camia–Jiang–Newman, *Monotonicity of Ursell functions in the Ising model*, arXiv:2207.12247v2, equation (6) and Theorem 1; the sign statement is credited there to Shlosman. The present proof uses the sign statement, not an unjustified zero-coupling value for repeated labels.

For a single coupling $J_{xy}$, differentiation of $\log Z$ in fields gives, at zero field,

\[
\partial_{J_{xy}}G_{ab}
=\kappa_4(a,b,x,y)+G_{ax}G_{by}+G_{ay}G_{bx}.
\tag{MT8}
\]

Likewise, for the four formal occurrences $v_1,\ldots,v_4$,

\[
\begin{split}
\partial_{J_{xy}}\kappa_4(v_1,v_2,v_3,v_4)
={}&\kappa_6(v_1,v_2,v_3,v_4,x,y)\\
&+\sum_{\ell=1}^4\left[
G_{v_\ell x}\kappa_4(v_1,\ldots,\widehat v_\ell,\ldots,v_4,y)
+G_{v_\ell y}\kappa_4(v_1,\ldots,\widehat v_\ell,\ldots,v_4,x)
\right].
\end{split}
\tag{MT9}
\]

One direct way to check MT9 is to differentiate

\[
\partial_{J_{xy}}\log Z(h)
=\partial_x\partial_y\log Z(h)
 +(\partial_x\log Z(h))(\partial_y\log Z(h))
\]

in the four formal field variables. At zero field only the $1+3$ and $3+1$ derivative allocations of the product survive. This argument retains multiplicities when labels coincide.

Summing over unordered couplings in MT4 is exactly multiplication by the symmetric matrix $H$; no extra factor two is introduced. The sign inequalities yield the entrywise differential bounds

\[
\mathsf G'_t\le\mathsf G_tH\mathsf G_t,
\qquad
P'_t\le\sum_{\ell=1}^4L_t^{(\ell)}P_t,
\qquad L_t=\mathsf G_tH.
\tag{MT10}
\]

Here $L_t^{(\ell)}$ acts on the $\ell$-th formal tensor index. The sixth Ursell is discarded with the favorable sign in this upper inequality. No sixth-tensor norm is introduced.

## 3. Covariance and four-leg transport

Let $\mathsf G_0=I_m\otimes G$. On the full unweighted coordinates, the nonnegative Riccati comparison gives

\[
0\le\mathsf G_t\le\overline{\mathsf G}_t
:=\mathsf G_0(I-tH\mathsf G_0)^{-1}.
\tag{MT11}
\]

The inverse is its entrywise nonnegative Neumann series. It exists throughout the stated time interval: on the active coordinates $H\mathsf G_0$ is similar to $B\otimes A$, whose spectral radius is at most $d\rho$; inactive rows of $H\mathsf G_0$ are zero. The solution on the right satisfies the equality Riccati equation. The finite-dimensional comparison is valid because the quadratic vector field $M\mapsto MHM$ is cooperative on entrywise nonnegative matrices. Equivalently, add an arbitrarily small strict positive supersolution and use the first-contact argument, then let its error decrease to zero.

On active coordinates, put $\mathsf D=I_m\otimes D$ and $K_t=\mathsf D\mathsf G_t\mathsf D$. MT11 gives

\[
K_t\le\overline K_t
=(I_m\otimes A)\,[I-t(B\otimes A)]^{-1}.
\tag{MT12}
\]

The matrices $B\otimes I$ and $I_m\otimes A$ commute. Their real spectral decompositions show

\[
\|\overline K_t\|_{\rm op}\le\frac{\rho}{1-\rho d t}.
\]

Both $K_t$ and $\overline K_t$ are symmetric with nonnegative entries. Entrywise domination therefore gives the same operator bound for $K_t$: apply the entrywise bound to absolute values of test vectors and then the operator bound for $\overline K_t$. Thus

\[
\|K_t(B\otimes I)\|_{\rm op}
\le\frac{\rho d}{1-\rho d t}.
\tag{MT13}
\]

Let $U'_t=L_tU_t$, $U_0=I$. Its entries are nonnegative. The second inequality in MT10 and positive linear comparison imply

\[
P_t\le U_t^{\otimes4}P_0.
\tag{MT14}
\]

On active observer indices, $\widetilde U_t=\mathsf D U_t\mathsf D^{-1}$ has generator $K_t(B\otimes I)$. Equation MT13 and norm Grönwall yield

\[
\|\widetilde U_t\|_{\rm op}\le(1-\rho d t)^{-1}.
\tag{MT15}
\]

If some rates vanish, use only the active block here. Rows of $U_t$ in that block have zero entries in inactive columns, because $L_t$ has zero inactive columns and the off-block entries start at zero. Consequently no omitted inactive observer tensor enters MT15.

## 4. Paying the original source leg

Let $w_b$ denote the vector $w$ supported in copy $b$, and let $W$ be the matrix with these vectors as columns. The source condition says $QGw\le w$, so $(QG)^nw\le w$ for all integers $n\ge0$. MT11 therefore gives the entrywise matrix inequality

\[
L_t^TW=H\mathsf G_tW
\le W\,B(I-tB)^{-1}.
\tag{MT16}
\]

Indeed expand the resolvent; its $n$-th term has layer factor $B^{n+1}$ and spatial factor $(QG)^{n+1}w$. All factors are nonnegative.

Since $U_t\ge0$,

\[
\frac d{dt}(U_t^TW)=U_t^TL_t^TW
\le(U_t^TW)\,B(I-tB)^{-1}.
\]

The nonnegative matrices $B(I-tB)^{-1}$ commute at different times. The solution of the equality with initial data $W$ is $W(I-tB)^{-1}$. Positive linear comparison proves

\[
U_t^Tw_r\le\sum_b[(I-tB)^{-1}]_{br}w_b.
\tag{MT17}
\]

Contract MT14 in the source index with $w_r$. At $t=0$, cumulants vanish across independent copies. Thus contracting $P_0$ with the right side of MT17 produces a sum of $m$ three-index tensors on disjoint copy supports. Each is precisely the original $a$ from MT3 multiplied by $c_b=[(I-tB)^{-1}]_{br}$. Its squared Hilbert–Schmidt norm is exactly $\|c\|_2^2T_0$. This is why no factor $m$, no source-square replacement, and no full spin-fourth-tensor norm is needed.

The three remaining legs are transported by $\widetilde U_t$, so MT15 contributes $(1-\rho dt)^{-6}$ after squaring. This proves MT6. The explicit two-by-two inverse proves MT7.

## 5. The original full Gaussian source

For a fixed physical scale $R$, the original weights satisfy $w_i=e^{-|i|^2/(2R^2)}$, $q_i=w_i/\lambda_R$, and $F_i\le\lambda_R$, so MT1 holds with the original normalizer. The source and rates are summable.

The finite multilayer perturbation extends directly to the original infinite-volume spin law: its Radon–Nikodym density with respect to $m$ independent original spin copies is proportional to

\[
\exp\left(t\sum_{b<c}B_{bc}\sum_iq_i\sigma_i^b\sigma_i^c\right).
\]

At fixed $R$, the exponent is absolutely bounded by $t\sum_{b<c}B_{bc}\sum_iq_i<\infty$. Finite free boxes and finite source/rate cutoffs therefore converge by bounded convergence, with their original $\lambda_R$ fixed. Finite-box $F_i$ is at most the original $F_i$, preserving MT1. Cumulants of bounded spin coordinates converge; source and Hilbert–Schmidt sums have summable fixed-$R$ majorants from $\sum_iw_i<\infty$, $\sum_iq_i<\infty$. MT6 consequently passes to the complete original Gaussian source and observer list, with its same $T_0=6V_RJ_3(R)$.

This passage defines only the stated annealed multilayer model. It identifies no conditional current record and no Gaussian posterior law with that model.

## 6. Exact bilayer/component bridge: what the transport does not pay

Here use one finite original graph and one active root $k$, with $F_k>0$. Let $\mathbb Q_k$ be the original source-plus-vacuum complete root-component law from `work/root-pair-posterior-budget.md` blob `016dbf0d0bddadbda6910aa0f24852657732f497`. For its full component $C$, set $M_C=\sum_{i\in C}q_i$. For any induced subgraph $U$, define the normalized positive overlap partition

\[
\mathcal L_U(t)
=E_{\mu_U\otimes\mu_U}
 \exp\left(t\sum_{i\in U}q_i\sigma_i\sigma_i'\right).
\tag{MT18}
\]

The source stays the original $X$ in the first full copy. Let $E_t^{\rm bil}$ be expectation under the bilayer ferromagnet with vertical couplings $tq_i$. Then the root-component identity implies the exact formula

\[
\boxed{
F_k E_{\mathbb Q_k}\!\left[e^{tM_C}\mathcal L_{\Lambda\setminus C}(t)\right]
=\mathcal L_\Lambda(t)
 E_t^{\rm bil}\!\left[X_1(\sigma_k^1+\sigma_k^2)\right].
}
\tag{MT19}
\]

To verify it without a probabilistic complex-field interpretation, write $z_U(h)=E_{\mu_U}e^{\sum_{i\in U}h_i\sigma_i}$. The existing root identity, after multiplication by $z_\Lambda(h)^2$, is the entire-function equality

\[
(\partial_X\partial_k z_\Lambda)z_\Lambda
 -(\partial_X z_\Lambda)(\partial_k z_\Lambda)
=F_kE_{\mathbb Q_k}z_{\Lambda\setminus C}(h)^2.
\tag{MT20}
\]

Insert $h_i=i\sqrt{tq_i}Z_i$ and integrate independent standard Gaussians $Z_i$. Every term is a finite spin sum, so this is an ordinary finite Fourier–Gaussian computation. For a pair of replica configurations on $U$, the integral is

\[
\exp\left[-\frac t2\sum_{i\in U}q_i(\sigma_i+\sigma_i')^2\right]
=e^{-t\sum_{i\in U}q_i}
 e^{-t\sum_{i\in U}q_i\sigma_i\sigma_i'}.
\]

Flip all spins in the second zero-field copy. This changes the last exponent to a positive overlap coupling. In the second product on MT20 it also changes the sign of its $\sigma_k'$, turning the subtraction into the plus sign in MT19. The common factor $e^{-t\sum_{i\in\Lambda}q_i}$ cancels; the missing component rates give $e^{tM_C}$. This proves MT19.

After normalization, MT19 reads

\[
E_{\mathbb Q_k}\!\left[
e^{tM_C}\frac{\mathcal L_{\Lambda\setminus C}(t)}{\mathcal L_\Lambda(t)}
\right]
=\frac{E_t^{\rm bil}[X_1(\sigma_k^1+\sigma_k^2)]}{F_k}.
\tag{MT21}
\]

The exterior ratio is part of the exact formula. It cannot be removed from a relative upper estimate. Indeed $1\le\mathcal L_{\Lambda\setminus C}(t)\le\mathcal L_\Lambda(t)$ for $t\ge0$. To see monotonicity, expand each vertical exponential as $\cosh(tq_i)[1+\tanh(tq_i)\sigma_i\sigma_i']$; the sum has nonnegative terms involving squares of zero-field even-spin correlations. Deleting vertices removes positive factors/terms and decreases every retained even-spin correlation by GKS.

Thus the ratio in MT21 lies in $(0,1]$. An upper bound for the weighted exponential moment in MT21 does not upper-bound the bare $E_{\mathbb Q_k}e^{tM_C}$. Multiplying MT21 by the full $\mathcal L_\Lambda(t)$ produces an uncontrolled bulk partition factor. In addition, the original Gram root-pair law $\Pi_0$ contains the deletion-covariance inner product; ordinary $\mathbb Q_k$ mass moments do not pay that original squared-mean weighting.

The missing estimate is a comparison controlling the exterior partition loss together with the correct original Gram weighting, followed by the actual shared-likelihood and moving-Hessian integration. MT6 is a source-preserving annealed transport lemma which may be useful in such a comparison. MT19 records exactly the exterior factor that the comparison must retain. Neither statement is the original posterior relative upper bound.

## 7. Source and checking ledger

- Original source/current identities: own Ising 3.3.5 `root-pair-posterior-budget.md`, blob `016dbf0d0bddadbda6910aa0f24852657732f497`, read in full at the fixed repository snapshot.
- Existing first/second original Gram mass/deletion fees: `gram-component-second-moment.md`, blob `e49e6d0194262ef4b723a353cd68af2b90aeeeb9`; `gram-deletion-covariance-fee.md`, blob `bc23af8ab7624d2dcd305065830ca404554a6f73`; both read in full.
- Existing true likelihood accounting: `gram-likelihood-forest-payment.md`, blob `3fbd1217a482f7cbcdcbcf95e5a30b98ee68906b`, read in full. Its marked forest domination is not extended here to cycles.
- Primary signed-Ursell input: <https://arxiv.org/html/2207.12247v2>, equation (6) and Theorem 1. Statement and repeated-label scope checked; its full combinatorial proof was not independently re-audited in this subtask.
- MT8–17 and MT19–21 were derived in written analysis here. No mathematical computation or enumeration was used to prove or validate them. An earlier, separate exact finite-graph multi-visit experiment in this scratch directory concerns an unproved different conjecture and is not evidence for MT6 or MT19.
- No independent nonauthor review of this candidate has occurred yet. No repository path has been changed by this note.
