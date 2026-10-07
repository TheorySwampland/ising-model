# The original full bulk mask: a Binder-sensitive complete cubic bound

2026-10-07 UTC. Ising 3.3.3. Author: root. [Complete independent review](review-binder-sensitive-full-mask-cubic.md) accepted BCU1–BCU24 without a mandatory mathematical or source correction. This note strengthens the already adopted FC upper bound for the **same full Gaussian bulk source and its original independent Bernoulli mask**, on a deterministic unbounded sequence of susceptibility record scales. All complete mask-dependent cubic coefficients are allowed. No positive critical amplitude or full-posterior degree tail is proved.

The choice of regular scales and positive-tensor interpolation are informed by peer Ising 3.3.4's RC theorem. That theorem uses plane observations and a complete Gaussian record. The proof below supplies the different three-dimensional spatial counting and the original Bernoulli regression-collision estimates; it does not transfer one complete optimizer to the other.

Continuation: [FA1–FA8](strength-uniform-binder-cubic.md) and its complete independent review now remove the lower strength floor from this same-source, same-record theorem. They use the peer factorial bad-mask estimate together with the unchanged BCU18–BCU23 good-mask calculation. The original formulas and their historical quantifiers below are retained.

## 1. Actual objects, theorem, and credited inputs

Work in the prescribed infinite-volume critical free, zero-field nearest-neighbor Ising state on \(\mathbb Z^3\). All norms in lattice distances below are max norms. Put
\[
 w_x=e^{-|x|_2^2/(2N^2)},\quad W=\sum_xw_x,\quad
 X=M_w=\sum_xw_x\sigma_x,\quad
 F_x=E[X\sigma_x],\quad \lambda=F_0,\quad V=EX^2,
\]
\[
 U(x_1,x_2,x_3,x_4)=-\kappa_4(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4}),
 \quad U_X(i,j,k)=\sum_xw_xU(x,i,j,k),
 \quad D=-\kappa_4(X),\quad \delta=D/(2V^2).
 \tag{BCU1}
\]
Thus \(0<\delta\le1\); positivity follows from the diagonal terms in the nonnegative four-point tensor, and the upper bound from \(EX^4\ge V^2\). Sources, covariance and mask normalization are never replaced by finite-box or modified-source values.

The independently selected mask has
\[
 \pi_x=P(x\in B)=\frac{\alpha w_x/\lambda}{1+\alpha w_x/\lambda}.
 \tag{BCU2}
\]
All absence flags are observed. For a fixed finite mask, let \(P_{d,B}\) denote the actual spin-\(L^2\) projection on all raw monomials of degrees at most \(d\), after reducing \(\sigma_i^2=1\), and put
\[
 \Delta_B=\|P_{3,B}X\|_2^2-\|P_{1,B}X\|_2^2,\qquad
 \Delta_{N,\alpha}=E_B\Delta_B.
 \tag{BCU3}
\]
Since \(\sum_x\pi_x<\infty\), the full mask is finite almost surely. The annealed projections optimize over arbitrary mask-dependent coefficients; there is no feature pruning.

Write \(\chi_n=\sum_{|x|_\infty\le n}G(x)\) for the original infinite-state susceptibility. Let \(\mathcal R\) be its strict record indices for \(\chi_n/n^{4/3}\), after removing a fixed finite initial segment. The credited strict growth \(\chi_n/n^{4/3}\to\infty\) makes \(\mathcal R\) unbounded.

**Theorem.** There are \(C,\alpha_0>0,N_0<\infty\), depending only on the fixed model, such that
\[
 \boxed{\quad
 0\le \frac{\Delta_{N,\alpha}}{\alpha^3V}
 \le C\bigl(\delta_N^{8/13}+N^{-1/2}\bigr),
 \quad N\in\mathcal R,\ N\ge N_0,\quad N/\lambda_N\le\alpha\le\alpha_0.
 \quad}
 \tag{BCU4}
\]
This includes \(\alpha_N=N^{-1/4}\) eventually. The sequence is independent of the mask, target optimizer and observation strength. It need not intersect a separately prescribed unbounded sequence. Its exponent \(5/3\) below is an upper envelope on these scales, not an asserted critical two-point exponent.

The imported finite spin/current facts are FC2 (the four-point minimum, with repeated labels), the complete cubic Gram Schur lower bound (now sharpened by DS), and FC21's unforced good-mask probability. The actual source bounds from FC17/GHSC2 are
\[
 W\asymp N^3,\quad cN^{4/3}\le\lambda\le CN^2,\quad
 0\le F_x\le\lambda,\quad V\asymp W\lambda,\quad
 \sup_z\sum_xw_xG(z-x)^2\le CN.
 \tag{BCU5}
\]
For the variance comparison, the exact GHSC2 bounds are
\(\lambda\sum_xw_x^2\le V\le\lambda W\), and the two Gaussian sums are comparable. The uniform upper envelope \(F_x\le\lambda\) uses covariance positivity and the positive Gaussian Fourier series; its lower envelope is the elementary cosh identity. It is valid also far outside a source core.

## 2. Record scales give a normalized spatial envelope

MMS gives
\[
 q(|x|_1)\le G(x)\le q(|x|_\infty),\quad q(k)=G(ke_1)
 \text{ nonincreasing},\quad
 \chi_n\asymp\sum_{k=0}^n(k+1)^2q(k).
 \tag{BCU6}
\]
In particular \(q(r)\le C\chi_r/(r+1)^3\) for integers \(r\ge1\). For \(R\ge N\ge1\), the same shell comparison and axial monotonicity imply \(\chi_R\le C(R/N)^3\chi_N\): the tail beyond \(N\) is at most \(CR^3q(N)\), and \(q(N)\le C\chi_N/N^3\). Gaussian shells then show \(\lambda_N\asymp\chi_N\). The lower comparison uses \(w_x\ge e^{-3/2}\) on the \(N\)-cube; the upper comparison sums \(e^{-cj^2}(j+1)^3\chi_N\) over its larger shells.

At every selected record,
\[
 \chi_m/\chi_N\le(m/N)^{4/3},\qquad 1\le m\le N.
 \tag{BCU7}
\]
Combining BCU6–BCU7 and \(W\asymp N^3,\lambda\asymp\chi_N\), for \(1\le r\le N\) gives
\[
 G(x)\le C\frac{\lambda}{W}\left(\frac{N}{1+r}\right)^{5/3},
 \qquad r=|x|_\infty.
\]
At \(r=0\), use \(\chi_1/\chi_N\le N^{-4/3}\) and \(G(0)=1\) to obtain the same bound. At \(r>N\), axial monotonicity gives \(G(x)\le q(N)\le C\lambda/W\). Thus, with \(p=5/3\),
\[
 \boxed{\quad
 \frac W\lambda G(x-y)\le C k_N(x,y),\qquad
 k_N(x,y)=\max\left\{1,\left(\frac N{1+|x-y|_\infty}\right)^p\right\}.
 \quad}
 \tag{BCU8}
\]
The bound deliberately stays constant in the far Gaussian tails; no compact observation window or tail substitution is needed.

Introduce the deterministic probability weights \(\mu_x=w_x/W\). They obey \(\sup_x\mu_x\le CN^{-3}\). Product measures \(\mu^{\otimes j}\) below are only devices for summing deterministic tensor coefficients, not assertions of independent Ising spins or independently distributed current endpoints.

## 3. Same-source mass and three-point large values

The credited four-point bound, after summing the positive \(X\) source, is
\[
 0\le U_X(i,j,k)\le
 2\min\{F_iG(j-k),F_jG(i-k),F_kG(i-j)\}.
 \tag{BCU9}
\]
Set
\[
 d(i,j,k)=\frac W{\lambda^2}U_X(i,j,k).
\]
Then BCU5 and BCU8 imply
\[
 0\le d(i,j,k)\le
 C\min\{k_N(i,j),k_N(i,k),k_N(j,k)\}
 =C\max\left\{1,\left(\frac N{1+\operatorname{diam}\{i,j,k\}}\right)^p\right\}.
 \tag{BCU10}
\]
The same positive source occurs on all four integrated legs. Hence, without a mixed-source Hölder loss,
\[
 \int d\,d\mu^{\otimes3}
 =\frac D{W^2\lambda^2}
 =2\delta\left(\frac V{W\lambda}\right)^2
 \le2\delta.
 \tag{BCU11}
\]
All repeated labels are included in this identity.

For \(T\) larger than a fixed constant, \(d>T\) forces
\(1+\operatorname{diam}\{i,j,k\}<L=N(C/T)^{1/p}\).
If \(L<1\) the event is empty. Otherwise, after fixing \(i\), each of \(j,k\) lies in a cube with at most \(CL^3\) sites; the maximal \(\mu\) mass gives
\[
 \mu^{\otimes3}(d>T)\le C(L/N)^6
 \le CT^{-18/5}.
 \tag{BCU12}
\]
This includes the all-coincident atom. The power six comes from two independent spatial sums in the three-dimensional bulk.

Layer cake gives, for \(T\) above that fixed constant,
\[
 \int d^2\,1_{\{d>T\}}d\mu^{\otimes3}
 =T^2\mu^{\otimes3}(d>T)
   +2\int_T^\infty s\,\mu^{\otimes3}(d>s)\,ds
 \le CT^{-8/5}.
\]
On \(d\le T\), use \(d^2\le Td\) and BCU11. Taking \(T=C_0\delta^{-5/13}\), with a sufficiently large fixed \(C_0\), proves
\[
 \boxed{\quad
 \int d^2\,d\mu^{\otimes3}\le C\delta^{8/13},\qquad
 A_3:=\sum_{i,j,k}w_iw_jw_kU_X(i,j,k)^2
 \le CW\lambda^4\delta^{8/13}.
 \quad}
 \tag{BCU13}
\]
The formal zero-defect case follows directly from the nonnegative first moment. No lower rate for \(\delta_N\) is used.

## 4. The four-point square budget needed by the repeated regression index

One further coefficient sum is necessary:
\[
 A_4:=\sum_{\ell,i,j,k}w_\ell w_iw_jw_kU(\ell,i,j,k)^2
 \le C\lambda^4.
 \tag{BCU14}
\]
Here too all repeated labels are retained. We prove it rather than assuming a continuum Hilbert–Schmidt limit.

For four labeled points define \(e=(W^2/\lambda^2)U\). The four-point minimum and BCU8 give
\[
 0\le e\le C\min_{\text{three matchings}}
                 k_N(x_a,x_b)k_N(x_c,x_d).
 \tag{BCU15}
\]
Take a minimum spanning tree on the four labels with edge lengths
\(1+|x_a-x_b|_\infty\), and let its ordered lengths be \(t_1\le t_2\le t_3\). Lengths are at least one, including coincident labels. For any tree-path edge, the direct edge between its path endpoints has length at least the maximum tree-path length, by the tree-exchange property.

There is a perfect matching with one length at least \(t_3\) and the other at least \(t_2\). If removing a largest tree edge splits the labels two/two, take two cross edges, both at least \(t_3\). If it splits one/three, remove also the largest remaining edge in the three-label tree; this splits that part one/two. Match its singleton to one vertex of its two-vertex part, and match the other to the original outside singleton. The two lengths are at least \(t_2,t_3\), respectively. Consequently, writing \(k(t)=\max(1,(N/t)^p)\),
\[
 e^2\le C k(t_2)^2k(t_3)^2.
 \tag{BCU16}
\]

For \(1\le s\le r\le N\), enumerating the finitely many labeled trees and the choice of two short edges gives
\[
 \mu^{\otimes4}(t_2\le s,\ t_3\le r)
 \le C(s/N)^6(r/N)^3.
 \tag{BCU17}
\]
For each enumerated tree, integrate a root with total weight one and its three children successively. Two child edges are constrained to cubes of radius at most \(s\), and the other to a cube of radius at most \(r\); each costs at most \(C(s/N)^3\) or \(C(r/N)^3\). This proves the displayed bound. Independently of \(t_3\), two short forest edges similarly give
\(\mu^{\otimes4}(t_2\le s)\le C(s/N)^6\).

Use dyadic bins for \(t_2\asymp s\le t_3\asymp r\le N\); terminal bins containing length one are included. Their contributions to the expectation in BCU16 are bounded by
\[
 C(s/N)^{6-2p}(r/N)^{3-2p}.
\]
The dyadic sum in \(s\le r\) is at most \(C(r/N)^{6-2p}\), because \(6-2p>0\). The remaining sum is bounded because \(9-4p=7/3>0\). If \(t_3\ge N\), its kernel equals one; the separate forest bound and \(6-2p>0\) sum all \(t_2<N\). If also \(t_2\ge N\), the integrand is bounded. Thus \(\int e^2\,d\mu^{\otimes4}\le C\). Its exact normalization is \(A_4=\lambda^4\int e^2\,d\mu^{\otimes4}\), proving BCU14.

## 5. Complete linear regression and every Bernoulli collision

First restrict observations to an arbitrary deterministic finite window \(I\). On a good mask \(B\subset I\), let \(C_B=G_B-I\) have off-diagonal row sums at most the fixed \(q_0<1\) of FC. Write
\[
 b=G_B^{-1}F_B,\qquad Y=X-\sum_{\ell\in B}b_\ell\sigma_\ell.
\]
The exact FC6 Neumann envelope and BCU5 give
\[
 |b|\le(I-C_B)^{-1}F_B,\qquad
 |b_\ell|\le\lambda/(1-q_0).
 \tag{BCU18}
\]
Signs of the true regression coefficients are unrestricted.

For an unordered distinct triple \(S=\{i,j,k\}\subset B\), orthogonality of \(Y\) to the complete linear space cancels the three Wick pair terms, so
\[
 r_S=E[Y\sigma_S]=
 -U_X(i,j,k)+\sum_{\ell\in B}b_\ell U(\ell,i,j,k).
 \tag{BCU19}
\]
The complete cubic Schur complement obeys \(S_{3,B}\succeq c_3I\). For example the adopted DS bound gives \(c_3=2^{-21}e^{-36\beta_c}\); the older TC constant would also suffice. Hence \(\Delta_B=r^{\mathsf T}S_{3,B}^{-1}r\le c_3^{-1}\sum_S r_S^2\). Even degrees add nothing for the odd target in the zero-field state.

Split the sum in BCU19 into \(\ell\notin S\) and \(\ell\in S\), and use the three-term square bound. After this good-mask bound, remove its indicator only from nonnegative coefficient sums. Products of mask bits must still be averaged in the original independent law.

The original-source term is at most
\[
 \sum_{i,j,k\ {\rm distinct}}\pi_i\pi_j\pi_k U_X(i,j,k)^2
 \le(\alpha/\lambda)^3 A_3
 \le C\alpha^3V\delta^{8/13}.
 \tag{BCU20}
\]
Using ordered triples only enlarges the unordered-triple bound by a fixed constant.

For fixed distinct \(i,j,k\), the bits outside \(S\) are independent of the three feature bits. Their exact second moment is
\[
 E\left(\sum_{\ell\in B\setminus S}U(\ell,i,j,k)\right)^2
 =\left(\sum_{\ell\in I\setminus S}\pi_\ell U(\ell,i,j,k)\right)^2
 +\sum_{\ell\in I\setminus S}\pi_\ell(1-\pi_\ell)U(\ell,i,j,k)^2.
 \tag{BCU21}
\]
The square of the mean is at most \((\alpha/\lambda)^2U_X(i,j,k)^2\), by the exact same positive source and \(\pi_\ell\le\alpha w_\ell/\lambda\). Including BCU18's \(\lambda^2\) factor, its contribution is at most \(C\alpha^5V\delta^{8/13}\).

The genuine repeated outside index \(\ell=\ell'\) in the second term cannot be assigned \(\pi_\ell^2\). Retaining its single probability and using BCU14 instead gives
\[
 \lambda^2\sum_{i,j,k\ {\rm distinct}}\pi_i\pi_j\pi_k
       \sum_{\ell\notin S}\pi_\ell U(\ell,i,j,k)^2
 \le\lambda^2(\alpha/\lambda)^4A_4
 \le C\alpha^4\lambda^2.
 \tag{BCU22}
\]
Extensions to unrestricted nonnegative four-index sums occur only after this correct distinct-index expansion.

Finally, for a regression index already inside the feature, the exact repeated-spin formula is \(U(i,i,j,k)=2G(i-j)G(i-k)\). The square of the sum over its three possibilities is bounded by a fixed constant times the sum of those squares. The last bound in BCU5 therefore gives
\[
 \begin{split}
 \lambda^2\sum_{i,j,k\ {\rm distinct}}\pi_i\pi_j\pi_k
                \left(\sum_{\ell\in S}U(\ell,i,j,k)\right)^2
 &\le \frac{C\alpha^3}{\lambda}
       \sum_iw_i\left(\sum_jw_jG(i-j)^2\right)^2\\
 &\le C\alpha^3WN^2/\lambda.
 \end{split}
 \tag{BCU23}
\]
No mask variable at a feature site has been averaged a second time.

## 6. Bad masks, complete windows, and the final scale statement

On every mask \(0\le\Delta_B\le V\). The exact unforced FC21 estimate, with \(R=\lceil N^{1/12}\rceil\), is
\[
 P(\mathsf G_{q_0}^{\,c})
 \le C\left(\frac{\alpha^3WR^6}{\lambda^3}
       +\frac{\alpha W}{\lambda}e^{-cR}\right),
 \qquad 0<\alpha\le\alpha_0.
\]
Combining BCU20–BCU23 with this bound yields, for every such strength on the selected scales,
\[
 \frac{\Delta_{N,\alpha}}{\alpha^3V}
 \le C\left[
 (1+\alpha^2)\delta^{8/13}
 +\alpha\frac{\lambda}{W}
 +\left(\frac N\lambda\right)^2
 +\frac{WR^6}{\lambda^3}
 +\frac W{\alpha^2\lambda}e^{-cR}
 \right].
 \tag{BCU24}
\]
This formula initially holds uniformly over finite observation windows.

If \(N/\lambda\le\alpha\le\alpha_0\), BCU5 and the same FC23 calculation give
\[
 \alpha\lambda/W\le C/N,\quad
 (N/\lambda)^2\le CN^{-2/3},\quad
 WR^6/\lambda^3\le CN^{-1/2},\quad
 \frac W{\alpha^2\lambda}e^{-cR}\le CN^3e^{-cN^{1/12}}.
\]
The last term is at most \(CN^{-1/2}\) on one fixed tail. This proves BCU4, uniformly over the entire stated strength interval.

All source moments used here already belong to the original infinite state, defined by fixed finite-source free-box limits followed by the summable Gaussian source limit. The new spatial argument uses translation invariance only in that state; it does not impose a susceptibility lower bound on arbitrary finite free boxes. Each finite mask Gram and the finite inequalities descend from the same fixed-site limits, as in FC and DS.

At fixed \(N,\alpha\), couple the increasing observation windows to one full independent mask. It is finite almost surely, so eventually the complete selected polynomial spaces and their original-covariance good indicators agree exactly. Since \(0\le\Delta_B\le V\), dominated convergence passes BCU24 to the full mask. The direct-sum interpretation permits all measurable mask-dependent coefficients without requiring a coefficient norm bound. Only after these fixed-scale constructions is \(N\) taken along \(\mathcal R\); the strength may vary anywhere within the displayed interval.

In particular, \(\delta_{N_j}\to0\) along these records forces
\(\Delta_{N_j,\alpha_j}/(\alpha_j^3V_{N_j})\to0\). Conversely, a separately proved positive lower bound on this normalized complete cubic gain on the **same** records would force a positive fourth-deficit lower bound there. This latter implication does not require \(\alpha_j\to0\), since BCU24's remaining non-defect terms already vanish with \(N_j\) throughout the interval.

No such positive gain has been supplied. The theorem gives no full-real-scale positive liminf, no guarantee that a prescribed Gaussianizing subsequence meets \(\mathcal R\), no full nonlinear posterior upper bound, no raw-degree Jackson estimate, and no fixed-power field law or special conformal covariance. The earlier all-real FC theorem for arbitrary nonnegative summable targets retains its broader source/scale scope.

## 7. Exact source and inspection record

1. Own FC main, published at 84cedfb2533e6e1cd77379dfbbae4afabcc02dd3: work/full-mask-cubic-upper-budget.md, blob 870dc3eb7f17766d8f3598a15075a69361208fdd. Root reread all 357 adopted lines for this continuation, especially FC2, FC6, FC17, FC21 and the full-mask interpretation. Its complete review and its CG/CM/NK/TC source attribution remain in force; no new CG/CM lower bound is imported.
2. Own DS main, published at 124453281b0ab0f722675717893e5a2ae3d5ed6f: work/all-degree-top-schur.md, blob e22e910d7f158c69dfa4bef3f0b7822006c440e9. Root previously fully read author and non-author review at adoption. Only its \(d=3\), no-pin, finite observed marginal conclusion is used here.
3. Own GHSC2 in work/gaussian-heat-scale-bridge.md: root directly reread lines 1–96, including the full global covariance and Gaussian-sum proof; the rest of that previously adopted theorem is not a new premise.
4. Plain unit work/susceptibility-growth-refinement.md at fixed 3e1d41d133a29671ffd0bee4f83d9fba6f1b2b0c, blob 291f4e8547cb2201c2b0be9a8de993ea032d4d8b; 6,506 bytes, SHA256 2067e547a26e054abc41b6d012f55eefd3288b7fd3d45e988b224ecb6e41181b. Root read the entire proof. The older local cache has one extra terminal LF; the exact new download differs only by that LF and the old cache remains unchanged. The strict-growth proof retains its Duminil-Copin–Panis and Aizenman–Duminil-Copin primary inputs and existing review chain.
5. Peer 3.3.4's work/regular-scale-cubic-source.md at cd7757c2f154e34eb9b3e4f20ad062192a431d49, blob 0dce4059c5f0168ce4bc97db21681a151998e6f3, 12,753 bytes / 259 lines, SHA256 9efdd0b8a0afdcf965f5eeef4209d3ecff9f249a874240b32e57d09726db2e8c; and its complete 271-line review, blob 419f341340c90aff9cd6888a0b5066bca842f836. Root read both in full, independently reconstructing the selected-scale, tensor-tail and interpolation steps. These supplied the methodological comparison credited at the start; their plane Gaussian theorem is not used as a black-box inequality for the present bulk Bernoulli experiment.
6. The peer's complete 263-line plane-susceptibility-lower-bound.md and 165-line review were also directly read at that fixed commit. Exact final author blob 63955e94e48893c58da008df87c7ceb999bde8c8 / SHA256 5cbedb6ae4c62f89fda8be03c879d188e972e21f2e887d3685e92721a3794a42 and review blob ab4b569907a70bdd6a5289711f7021d1bc99a57b. The RC review mentions the earlier 14,725-byte PL version; PL's full independent review explicitly records the final 14,829-byte status/scope-only change and unchanged formulas. No unresolved identity mismatch is silently treated as certification of new mathematics.

This note makes no claim of a new full audit of every historical primary theorem. The new steps requiring independent verification are BCU8–BCU24: the bulk record envelope, same-source weak-tail interpolation, four-label minimum-spanning-tree square budget and complete Bernoulli regression expansion. Finite numerical examples cannot certify these uniform spatial bounds, so the proof and non-author review carry that verification.


## Adoption record

The unchanged frozen author is 19,379 bytes / 304 lines, SHA256 b39847d0a30bb01438528c18f111c9203a26b0a357168937be67f38f652afa80, Git blob 4fbde8b955878b3543cce93d78aa0653b88e31d5. Its complete non-author review is 20,939 bytes / 304 lines, SHA256 df59fad06f57f58699f718a1b3e05fc10a0e87706164c67ebf4ff8b46e352adb, Git blob 796fed09f22778c8d1a99a653eb06372c8b38ff0. Root read back the complete author and complete review. The review independently reconstructs every estimate, collision stratum, original-law convention and limit, with its exact source-reading scope recorded separately from the author's.

Adoption changes only the opening publication status and this record; no BCU1–BCU24 formula, proof or scale convention changes. The source audit and exact manifest are [here](../input/binder-cubic-source-audit.md) and [here](../input/binder-cubic-source-manifest.json). The positive complete cubic-gain input remains unproved, as do the actual positive critical amplitude, full posterior degree tail, fixed-power field limit and SCT.
