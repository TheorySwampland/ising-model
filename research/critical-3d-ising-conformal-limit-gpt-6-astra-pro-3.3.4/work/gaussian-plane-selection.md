# Plane-contact selection under the full original Gaussian source

Date: 2026-10-07, batch 9. Status: passed the complete [independent non-author review](review-gaussian-plane-selection.md).

Plane-contact size bias gives single-component variance loss at most \(C\delta_N\) under the full Gaussian source, at every scale. Conditioning on hitting independent plane marks gives the same bound uniformly over all positive strengths on selected radii. Exact densities specify both selections; their loss uses the original source and denominator. These upper bounds are compatible with [PB's cumulative capture](plane-clearing-bridge.md).

## 1. Fixed source, finite law and exact visited-loss input

For every real \(N\ge1\), set \(R=\lfloor N\rfloor\), \(w_N(x)=e^{-|x|^2/(2N^2)}\), and \(\Pi_R=\{0\}\times[-R,R]^2\cap\mathbb Z^3\). In a finite free outer cube \(H\supset\Pi_R\), use exactly \(w_N|_H\) and define
\[
 X_H=\sum_{x\in H}w_N(x)\sigma_x,\quad V_H=E_HX_H^2,\quad
 D_H=-\kappa_{4,H}(X_H),\quad \delta_H=\frac{D_H}{2V_H^2},
 \quad F_H(z)=E_H(X_H\sigma_z),\quad
 U_H(z)=-\kappa_{4,H}(X_H,X_H,X_H,\sigma_z).
 \tag{GP1}
\]
On any induced remainder the same coefficients are restricted without retuning. The genuine \(Q_H=Q_{w_N|_H,H}\) law chooses ordered marks \(a,b\) with probability \(w_N(a)w_N(b)G_H(a,b)/V_H\), then independent full integer currents with boundaries \(\{a\}\triangle\{b\}\) and \(\varnothing\). Let \(K\) be the complete positive-support component of the marked source. Repeated labels retain their marked vertex despite parity cancellation. Set
\[
 \ell_H(K)=1-\frac{V_w(H\setminus K)}{V_H}\in[0,1],
 \qquad \mathcal M_R(K)=|K\cap\Pi_R|.
 \tag{GP2}
\]
At source extinction \(V_w(H\setminus K)=0\). All finite loss and visited-loss denominators use the initial \(V_H>0\).

The exact finite one-visit and one-deletion identities, and the visited-loss bound, give
\[
 \boxed{\quad
 Q_H(z\in K)=\frac{F_H(z)^2}{V_H},\qquad
 E_{Q_H}\ell_H=\delta_H,\qquad
 E_{Q_H}[\ell_H\mathbf1_{\{z\in K\}}]
       \le\frac{F_H(z)U_H(z)}{V_H^2}.
 \quad}
 \tag{GP3}
\]
Specifically, visited-deletion-loss (8) sets \(p_z=F_H(z)^2/V_H\), \(m_z=U_H(z)/(2V_HF_H(z))\), \(L_z=E[\ell_H\mid z\in K]\), and proves \(L_z\le2m_z-m_z^2\le2m_z\). Multiplication by \(p_z\) proves (GP3). The observed \(F_H(z)>0\), since \(w_N(z)>0\).

## 2. Full Gaussian spatial bounds and one finite-volume tail

Use \(V_N,D_N,\delta_N,F_N,U_N\) for the same full source in the prescribed infinite-volume critical free state, and put
\[
 \chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
 t_R=\frac{\chi_R}{R+1},\qquad a_R=t_R^{-1}.
\]
The all-scale Gaussian plateau and block-tiling estimates in PB29–PB33 give
\[
 V_N\asymp R^3\chi_R,\qquad
 c\chi_R\le F_N(z)\le C\chi_R\quad(z\in\Pi_R).
 \tag{GP4}
\]
Uniformity in real \(N\) uses \(R/N\in[1/2,1]\). The lower endpoint bound retains \(x\in z+[-R,R]^3\), where \(w_N(x)\ge e^{-6}\); the upper uses \(w_N(x)\le C e^{-|x-z|^2/(16R^2)}\), \(\chi_{\lceil LR\rceil}\le C(L+1)^3\chi_R\), and dyadic shells. No selected-radius or power-law input is needed.

The precise Gaussian input from visited-deletion-loss (13) is
\[
 w_N(z)U_N(z)\le D_N/S_N,\qquad
 S_N=\sum_{u\in\mathbb Z^3}e^{-2|u|^2/N^2}\asymp N^3.
 \tag{GP5}
\]
Put \(A_N(z)=w_N(z)U_N(z)\). Translating all four nonnegative fourth-cumulant tensor labels by \(\pm u\) gives
\[
 A_N(z+u)+A_N(z-u)\ge2e^{-2|u|^2/N^2}A_N(z).
\]
The paired factors form a hyperbolic cosine. Summing over \(u\), with \(\sum_zA_N(z)=D_N\), proves (GP5); bounded cumulants and \(w_N\in\ell^1\) justify absolute convergence. On \(\Pi_R\), \(w_N\ge e^{-1}\), so \(\sup_{\Pi_R}U_N\le CD_N/R^3\).

In particular,
\[
 \frac1{V_N}\sum_{\Pi_R}F_N(z)^2\asymp t_R,\qquad
 T_N:=\frac1{V_N^2}\sum_{\Pi_R}F_N(z)U_N(z)
          \le C\delta_N t_R.
 \tag{GP6}
\]
The second bound uses \(|\Pi_R|\asymp R^2\) and \(\chi_R/R\asymp t_R\).

At each fixed \(N\), deterministic Gaussian coefficient tails and free-volume convergence on finite supports give
\[
 V_H\to V_N>0,\quad D_H\to D_N,\quad
 F_H(z)\to F_N(z),\quad U_H(z)\to U_N(z),\quad
 \delta_H\to\delta_N>0.
 \tag{GP7}
\]
The last strict inequality is justified independently of any asymptotic lower amplitude: tensor positivity and the four-coincident-label terms give \(D_N\ge2\sum_xw_N(x)^4>0\). All source indices in these limits range over the full lattice.

The finite observation plane and (GP6)–(GP7) therefore give one threshold \(H_0(N)\) and universal constants such that every larger free cube satisfies
\[
 \boxed{\quad
 c t_R\le E_{Q_H}\mathcal M_R\le C t_R,\qquad
 E_{Q_H}[\ell_H\mathcal M_R]
 \le T_H:=\frac1{V_H^2}\sum_{\Pi_R}F_H(z)U_H(z)
 \le C\delta_H t_R.
 \quad}
 \tag{GP8}
\]
The last passage uses \(T_H\to T_N\) and \(\delta_H\to\delta_N>0\). The threshold may depend on \(N\). Translation invariance and (GP5) were used only in the original infinite state.

## 3. Contact-size bias at every source scale

Define a new component selection by its exact density
\[
 \frac{dQ_H^{\rm count}}{dQ_H}(K)
      =\frac{\mathcal M_R(K)}{E_{Q_H}\mathcal M_R}.
 \tag{GP9}
\]
The denominator is positive. Dividing the two bounds in (GP8) proves, for all \(H\supset H_0(N)\),
\[
 E_{Q_H^{\rm count}}\ell_H\le C\delta_H,
 \qquad
 \boxed{\quad
 \limsup_{H\uparrow\mathbb Z^3}E_{Q_H^{\rm count}}\ell_H
      \le C\delta_N\qquad(N\ge1).
 \quad}
 \tag{GP10}
\]
No SQ contact quantile is needed for (GP10). Its loss and defect remain those of the original full Gaussian.

## 4. A strength-independent original-source contact quantile

For the next result, require \(R=\lfloor N\rfloor\) to belong to the deterministic selected sequence of the plane theorem. Its constants give
\[
 \chi_R\asymp(R+1)^3h_R,\qquad
 \inf_{a\in A_R^+,\,b\in A_R^-}
      P^{ab,0}(a_R\mathcal M_R\ge b_0)\ge c_0>0,
 \quad A_R^\pm=\pm3Re_1+[-R,R]^3.
 \tag{GP11}
\]
The same input gives \(G(a-b)\ge ch_R\). Retain the following portion of the full original ordered-pair measure:
\[
 \alpha_H=\frac1{V_H}\sum_{a\in A_R^+,\,b\in A_R^-}
                 w_N(a)w_N(b)G_H(a,b).
\]
On both blocks \(w_N\ge e^{-9}\), so \(\lim_H\alpha_H\ge cR^6h_R/(R^3\chi_R)\ge c>0\). No cross-source variance or loss is introduced. At fixed \(N,R\) there are finitely many cross pairs; the retained complete-component exhaustion passes their finite-valued plane counts to \(P^{ab,0}\). Enlarging \(H_0(N)\), and retaining this positive part of the original source sum, gives fixed reduced constants \(b,c>0\) with
\[
 \boxed{\quad Q_H(a_R\mathcal M_R\ge b)\ge c
           \quad\text{for every }H\supset H_0(N).\quad}
 \tag{GP12}
\]
This threshold uses a single count event and is independent of mark strength. Only the finite cross-endpoint set needs component convergence.

## 5. Independent-mark-hit conditioning, uniformly in strength

Sample \(K\) under \(Q_H\), and independently mark \(\Pi_R\) with site probability \(1-e^{-\lambda a_R}\), \(\lambda>0\). Its conditional hit probability is \(g_\lambda(K)=1-e^{-\lambda a_R\mathcal M_R(K)}\). Conditioning on a hit and marginalizing the marks gives
\[
 \boxed{\quad
 \frac{dQ_H^{{\rm hit},\lambda}}{dQ_H}(K)
    =\frac{g_\lambda(K)}{p_{\lambda,H}},
 \qquad p_{\lambda,H}=E_{Q_H}g_\lambda.
 \quad}
 \tag{GP13}
\]
For every \(H\supset H_0(N)\), (GP12) and \(1-e^{-b\lambda}\ge(1-e^{-b})\min\{1,\lambda\}\) give \(p_{\lambda,H}\ge c'\min\{1,\lambda\}\) for every \(\lambda>0\). Meanwhile (GP3), (GP8), and \(a_Rt_R=1\) give
\[
 E_{Q_H}[\ell_Hg_\lambda]
 \le\min\{\delta_H,\lambda a_RE_{Q_H}[\ell_H\mathcal M_R]\}
 \le C\delta_H\min\{1,\lambda\}.
 \tag{GP14}
\]
Division proves the finite bound simultaneously for all positive strengths. Taking the supremum **on that same finite-volume tail**, then the outer-box limit superior, yields
\[
 \boxed{\quad
 \sup_{\lambda>0}E_{Q_H^{{\rm hit},\lambda}}\ell_H\le C\delta_H
 \ (H\supset H_0(N)),\qquad
 \limsup_{H\uparrow\mathbb Z^3}\sup_{\lambda>0}
 E_{Q_H^{{\rm hit},\lambda}}\ell_H\le C\delta_N.
 \quad}
 \tag{GP15}
\]
This is not an interchange of a pointwise limit with a supremum. Strengths may depend on \(N\) and on \(H\). At fixed finite \(H,N\), the densities also show \(Q_H^{{\rm hit},\lambda}\to Q_H^{\rm count}\) in total variation as \(\lambda\downarrow0\); this follows from \(g_\lambda/(\lambda a_R)\to\mathcal M_R\), bounded by the finite contact count. The zero strength itself is not a conditioning law.

There is a uniform extension in the same selected-radius case. Let \(\mathcal F_R\) consist of all nonzero nondecreasing concave \(f:[0,|\Pi_R|]\to[0,1]\) with \(f(0)=0\). Set \(s=b t_R\). Equation (GP12) ensures \(0<s\le|\Pi_R|\), and concavity ensures \(f(s)>0\). Monotonicity below \(s\) and the decreasing ratio \(f(u)/u\) above \(s\) give
\[
 f(\mathcal M_R)\le f(s)\max\{1,\mathcal M_R/s\}
                  \le f(s)(1+\mathcal M_R/s).
\]
Equations (GP3), (GP8) bound \(E_{Q_H}[\ell_H f(\mathcal M_R)]\) by \(C\delta_H f(s)\), while (GP12) gives \(E_{Q_H}f(\mathcal M_R)\ge cf(s)\). Hence the exact selections satisfy
\[
 \boxed{\quad
 \frac{dQ_H^f}{dQ_H}
   =\frac{f(\mathcal M_R)}{E_{Q_H}f(\mathcal M_R)},\qquad
 \sup_{f\in\mathcal F_R}E_{Q_H^f}\ell_H\le C\delta_H
 \ (H\supset H_0(N)),\qquad
 \limsup_{H\uparrow\mathbb Z^3}\sup_{f\in\mathcal F_R}
           E_{Q_H^f}\ell_H\le C\delta_N.
 \quad}
 \tag{GP16}
\]
The same \(H_0(N)\) works for the whole class, so the weights may depend on \(N,H\). Linear count bias already has the stronger all-scale conclusion (GP10).

On a hypothetical branch \(\delta_{N_j}\to0\) with selected \(\lfloor N_j\rfloor\), both means vanish after exhaustion. This neither identifies the selected laws with vacuum clearing nor controls other loss-based selections or a uniform deletion horizon.

## 6. Provenance and verification

All four peer texts below were read fully through the GitHub plugin, checking their proof inputs directly.

| Fixed source | Git blob | Use |
| --- | --- | --- |
| [visited-deletion-loss.md, 52d694c](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss.md) | 5643076271f091a8193151ca2ae1a05f827703af | Exact (8), Gaussian (13), and finite-to-critical moment passage |
| [visited-deletion-loss-review.md, 52d694c](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss-review.md) | 960e68a101120ee0bda96261af24d00cc0a3dbf6 | Complete audit, including coincident-label positivity |
| [plane-vacuum-clearing.md, 240b360](https://github.com/TheorySwampland/ising-model/blob/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md) | e39f83ea54d14ea2c8072afc47f96e87500d5aed | (6)–(7) and exhaustion; compact two-block selections (25)–(30) |
| [plane-vacuum-clearing-review.md, 240b360](https://github.com/TheorySwampland/ising-model/blob/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing-review.md) | fd4ba969ad4997a03efcac111257d45c693eabc5 | Entire review and all three supplements |

Own PB1–PB44 and its [independent review](review-plane-clearing-bridge.md) were read completely. SQ and its component-finiteness qualification remain inherited with the pinned source chain.

The new extension is to the full Gaussian \(Q_H\): count selection at every real scale, and its own contact quantile before taking \(\sup_{\lambda>0}\). Gaussian spatial averaging is credited to visited-deletion-loss. No numerical checker or current cutoff was used.
