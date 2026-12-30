# Two near even ports: original-source current and heat transfer

Date: 2026-10-07, batch 8. **Review status: passed [independent non-author review](review-even-port-transfer.md).** This note concerns the specified three-dimensional critical infinite-volume free nearest-neighbor Ising state. It does **not** prove its non-Gaussian scaling limit. The new deductions are an original-source, positively weighted two-current interface, a heat-averaged intersection criterion, and a quantitative transfer of the peer's local IIC comparison to that interface. The transfer retains all \(F_xF_y\) denominators. Its presently accessible sublinear windows have vanishing mass at every fixed physical heat scale; a precise estimate below exhibits the remaining gap.

The peer advances genuinely include growing source cardinality and growing observation windows. They are not dismissed as fixed-\(k\) or fixed-window results. Conversely, those advances do not themselves estimate the needed two-near-port connection probability.

## 1. Frozen source reading and adopted scope

The following four files of unit 3.3.3 were read completely through the GitHub plugin at the single commit [ebb004c0d9f62e2e27cd89c79249941493201241](https://github.com/TheorySwampland/ising-model/tree/ebb004c0d9f62e2e27cd89c79249941493201241), tree `aae8bb6f5a5eaa2878f409884d6ac5141e9902d1`:

| File | Blob | Scope checked here |
| --- | --- | --- |
| [logarithmic-source-cardinality.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/logarithmic-source-cardinality.md) | `b964a223878dfb7cbfdf886f0ae898a0207956e2` | LC1–LC34, source-count factors, annular variance, uniform quantifiers |
| [review-logarithmic-source-cardinality.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-logarithmic-source-cardinality.md) | `2899cb244ad849fb8f9b360c732cece419cb7719` | Full review, including the distinction between relative and absolute Ω errors |
| [regular-guard-source-windows.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/regular-guard-source-windows.md) | `0a78185182e39d8e0bbeea1e4ed5b1bf2ae7a799` | GS1–GS21, reserved regular radius and all improved exponents |
| [review-regular-guard-source-windows.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-regular-guard-source-windows.md) | `62d2f092637604570045670f553ce24e27678a08` | Full review and fixed-source/infinite-volume order |

These are other units' results. Reading their reviews is not a substitute for checking the displayed new calculations. In particular, the following were reconstructed: reciprocal component tilting costs \(k-1\), rather than an unnecessary extra \(k\); the symmetric same-annulus sum costs \(k\), not \(k^2\); the remote-pair correction costs \(k\binom{k}{2}\); and the guarded exterior remainder is \(C/[Sg_*(H)^2]\le CH^{10/3}/S\). The earlier historical current lemmas cited by those notes are retained as their stated inputs, not represented as newly rederived here.

The resulting theorem has, for every fixed \(0<d<1/90\), constants independent of the finite odd cardinality \(k\), the bound
\[
 \operatorname{TV}\left(
 \mu_{\{u\}\triangle P}|_{E(\Lambda_n)},
 \mu_{u\infty}|_{E(\Lambda_n)}\right)
 \le \min\left\{1,C_d\left[\sqrt{\frac{k}{\log D}}
                         +k^2D^{-c_d}\right]\right\},
 \quad n\le D^d,\quad u\in\Lambda_n,
 \quad P\subset\Lambda_D^c, |P|=k.
 \tag{1.1}
\]
Here currents retain all integer edge counts. The same estimate compares with any pair current \(\mu_{up}\), \(p\in P\). The endpoints of \(P\) need not be mutually separated, have bounded diameter, or approach infinity in specified directions. All sufficiently large \(D\) are allowed. Repeated odd lists reduce modulo two, with the number of surviving ports no larger than the list length. In particular \(k_D=o(\log D)\) is admissible.

The distinct exterior statement is the all-large-\(S\) comparison of pair currents with a common far endpoint, on the exterior edge set including crossing edges:
\[
 \mathfrak m_h(S)\le C_\nu/\log S,
 \qquad h\le S^\nu,\quad \nu<1/5.
 \tag{1.2}
\]
In its proof one reserves the largest selected regular radius as the guard, retaining a logarithmic number of marker radii below it. At that guard, MMS and the regular-annulus susceptibility lower bound give \(g_*(H)\ge cH^{-5/3}\). This is not an assertion at every radius. The exponent restrictions are \(\nu<d_e\), \(\gamma_ed_e<e<3/10\), with \(\gamma_e>3/2\); hence \(\nu<1/5\).

The derived odd-source root-transport range is **\(a<1/30\)**, not \(a<1/5\). For roots in \(\Lambda_{D^a}\), relative \(f\) and relative \(\Omega\) errors are bounded by
\[
 C_a\left[k/\log D+k^3D^{-c_a}\right].
 \tag{1.3}
\]
The marked exterior law has error \(C_a[k/\log D+k^2D^{-c_a}]\), capped at one. Absolute differences of \(\Omega\in[1,k]\) do not acquire the same source-count rate without an extra factor. Finally, \(2d<\alpha\), \(\gamma_l\alpha<a<\nu b\), \(b<\kappa/2\), \(\gamma_l>3/2\), \(\kappa<1/3\), explain \(d<1/90\). The two regularity parameters \(\gamma_e,\gamma_l\) serve different constructions.

Only the \(k=1\) case of (1.1) is needed in the new transfer below. This is a useful simplification of the current interface, not a denial of the peer's larger-\(k\) result. Neither (1.1) nor (1.2) is a theorem on arbitrary source-weighted deleted domains or on independence of two nearby root clusters.

## 2. Exact positive source weights for the two near ports

Use the notation of [deletion-transfer.md](deletion-transfer.md): for a finite nonzero source \(w\ge0\),
\[
 M=\sum_aw_a\sigma_a,\quad V=\mathbb EM^2,\quad
 F_x=\mathbb E(M\sigma_x),\quad
 \delta=-\frac{\kappa_4(M)}{2V^2},
 \quad R_{xy}=-\frac{\kappa_4(M,M,\sigma_x,\sigma_y)}{2F_xF_y}.
 \tag{2.1}
\]
Thus \(R\succeq0\), \(R_{xx}=1\), \(0\le R_{xy}\le1\), and the actual even response is
\[
 \eta_{xy}=\frac{\operatorname{Cov}(M^2,\sigma_x\sigma_y)}{F_xF_y}
           =2(1-R_{xy}).
 \tag{2.2}
\]
Define two probability weights, with different purposes:
\[
 \pi_x(a)=\frac{w_aG_{ax}}{F_x},\qquad
 \nu(x)=\frac{w_xF_x}{V}.
 \tag{2.3}
\]
The first selects the far mark of the pair current rooted at \(x\). The second selects an original-source root. Both sum to one. Their denominators are the original \(F_x,V\); no source is renormalized after deletion.

On any finite free graph containing the marked sites, for roots with \(F_xF_y>0\), the standard four-point switching formula from [scale-transfer.md, §1](scale-transfer.md) gives the exact identity below. Terms with \(G_{ax}G_{by}=0\) have zero source-pair weight and are omitted; their normalized pair-current laws need not be defined on a disconnected graph.
\[
 \boxed{
 R_{xy}=\sum_{a,b}\pi_x(a)\pi_y(b)
  \mathbb P^{ax,by}
  \bigl(x\leftrightarrow y\text{ in }n_1+n_2\bigr).}
 \tag{2.4}
\]
The two currents are independent and have parity source sets \(a\triangle x\), \(b\triangle y\). Each mark is retained even if two labels coincide. In particular \(x=y\) makes the connection event certain and recovers \(R_{xx}=1\). If \(a=x\), the first current is sourceless but its marked vertex \(x\) is retained. No separate vacuum current is added to either member of the pair.

**Proof.** Expand \(-\kappa_4(M,M,\sigma_x,\sigma_y)\) as the sum of \(w_aw_bQ(a,x,b,y)\). The switching formula gives \(Q(a,x,b,y)=2G_{ax}G_{by}\mathbb P^{ax,by}(x\leftrightarrow y)\). Divide by \(2F_xF_y\). The repeated-mark version is precisely the marked switching identity already checked in the cited note. \(\square\)

There is one useful infinite-volume precaution. For the actual infinite free spin state, the left side of (2.4) equals the limit of its finite-volume right sides, since all spin moments and positive denominators converge. We call this the **thermodynamic connection probability**. Local convergence of the infinite current laws alone does not prove continuity of the full-graph connection event. Accordingly, all uses of actual infinite currents below employ finite-window connection witnesses. For every finite \(W\) containing \(x,y\),
\[
 R_{xy}\ge
 \sum_{a,b}\pi_x(a)\pi_y(b)
 \mathbb P^{ax,by}\bigl(x\leftrightarrow y
                  \text{ using edges of }E(W)\bigr).
 \tag{2.5}
\]
Indeed, the corresponding finite-window event is a cylinder event in the integer edge counts. Its probability passes to the prescribed current limit, while finite-volume full connection dominates it. One may take an increasing union of \(W\)'s in this lower bound. Equality with the full infinite-current connection event is not needed and is not inferred from local convergence.

An exact further identity, needing only the spin definitions, is
\[
 \boxed{\quad\delta=\sum_{x,y}\nu(x)\nu(y)R_{xy}.\quad}
 \tag{2.6}
\]
Thus the defect itself is the average thermodynamic connection probability under independent original-source roots. This follows by expanding \(-\kappa_4(M)/(2V^2)\); all factors \(F_xF_y\) cancel. Equations (2.4)–(2.6) specify the complete positive four-mark weighting, rather than replacing it by the count of sources.

The existing algebraic seed [scale-transfer.md, §3](scale-transfer.md) also gives
\[
 R_{xy}\ge G_{xy}\max\{F_x/F_y,F_y/F_x\}\ge G_{xy}.
 \tag{2.7}
\]
For example, center its inequality \(Q(a,b,x,y)\ge2G_{xa}G_{xb}G_{xy}\) at \(x\), sum \(a,b\), and then interchange \(x,y\). This improves the zero lower bound but still decreases at diverging separation. It is not a fixed physical-scale gap.

## 3. A weaker, heat-averaged intersection criterion

Now fix \(g\ge0\), nonzero and smooth with compact support, and set \(w_{N,x}=g(x/N)^2\). Retain the auxiliary Dirichlet operator \(H_N=N^2\Delta^D_{\Lambda_N}\), \(P_{N,t}=e^{-tH_N}\), \(u_x=\sqrt{w_xF_x}\), and \(A_N\) of [deletion-transfer.md](deletion-transfer.md). All sufficiently large \(N\ge N_g\) are understood. Put
\[
 \mathscr C_N(t)=\frac1{V_N}\sum_{x,y}P_{N,t}(x,y)u_xu_yR_{xy}.
 \tag{3.1}
\]
The sum has only source sites. Direct substitution, without any limiting current assertion, gives
\[
 \boxed{\quad
 \mathscr C_N(t)=\operatorname{Tr}(A_NP_{N,t})
               =b_N(t)-\tfrac12\mathcal F_N(t),
 \qquad
 \delta_N\ge c_Rt^{3/2}\mathscr C_N(t)^2,
 \quad 0<t\le1.\quad}
 \tag{3.2}
\]
The last inequality is Hilbert–Schmidt Cauchy–Schwarz, \(\operatorname{Tr}A_N^2\le\delta_N\), and \(\operatorname{Tr}P_{N,t}^2\le C_Rt^{-3/2}\). It uses the exact trace rather than replacing \(b_N(t)\) by \(1-C_gt\).

Since \(b_N(t)>0\), define a probability law \(\mathbb H_{N,t}\) as follows:

1. Draw roots \(x,y\) with probability \(P_{N,t}(x,y)u_xu_y/(V_Nb_N(t))\).
2. Independently draw \(a\sim\pi_x\) and \(b\sim\pi_y\).
3. Independently draw the actual pair currents \(n_1\sim\mu_{ax}\), \(n_2\sim\mu_{by}\).

For a deterministic finite vertex set \(W_N\), write \(C_x^1(W_N)\) and \(C_y^2(W_N)\) for the root components using only edges of \(E(W_N)\). Put them empty when their root is outside \(W_N\). Given deterministic nonnegative weights \(v_{N,z}\) on \(W_N\), define the witness
\[
 I_N=\sum_{z\in W_N}v_{N,z}
       \mathbf1_{\{z\in C_x^1(W_N)\}}
       \mathbf1_{\{z\in C_y^2(W_N)\}}.
 \tag{3.3}
\]
These are the **unaugmented** individual-current components. If \(I_N>0\), the two roots are connected in \(n_1+n_2\) inside \(W_N\). This sufficient event need not exhaust all possible connections in their union.

From (2.5) and Cauchy–Schwarz applied to \(I_N\mathbf1_{\{I_N>0\}}\),
\[
 \mathscr C_N(t)\ge b_N(t)\mathbb H_{N,t}(I_N>0)
 \ge b_N(t)\frac{(\mathbb E_{\mathbb H}I_N)^2}
                      {\mathbb E_{\mathbb H}I_N^2},
 \tag{3.4}
\]
provided the first moment is positive. Every witness is bounded for each fixed \(N,W_N\), so the finite-volume passage in this assertion uses only finitely many current edges and finitely many source marks.

**Conditional strict-defect theorem.** It suffices that, for one fixed \(t_0\in(0,\min\{1,(2C_g)^{-1}\}]\), there are finite \(W_N\) and nonnegative witnesses (3.3) satisfying
\[
 0<\mathbb E_{\mathbb H_{N,t_0}}I_N,
 \qquad
 \mathbb E_{\mathbb H_{N,t_0}}I_N^2
     \le K\bigl(\mathbb E_{\mathbb H_{N,t_0}}I_N\bigr)^2
 \tag{3.5}
\]
with a finite \(K\) independent of \(N\). Then
\[
 \delta_N\ge c_Rt_0^{3/2}/(4K^2)>0.
 \tag{3.6}
\]
Here \(b_N(t_0)\ge1-C_gt_0\ge1/2\) was established in deletion-transfer. It is enough instead to have a good sector of \(\mathbb H_{N,t_0}\)-probability at least \(\rho>0\), with the same conditional second-moment ratio bounded by \(K\); replace \(1/K\) in (3.6) by \(\rho/K\). No uniform lower bound on the size of the first moment, separate from its second-moment ratio, is necessary.

This criterion only asks for positive connection probability averaged over the fixed physical heat coupling. It does not require \(\eta_N(x,y)\to0\), a pointwise fusion exponent, every root pair to be good, or bounded full nearest-neighbor energy. Conversely, **(3.5) is not proved here**. If it holds on all large scales, every block-variance tangent is non-Gaussian; if it holds only on an unbounded subsequence, it guarantees non-Gaussian tangents along that subsequence only. The implication uses a nonzero fourth cumulant and needs no all-order Gaussian detection theorem. Pure-power normalization, uniqueness, and special conformal covariance remain separate open requirements.

### 3.1 The same witness has a linear localized certificate

The simultaneous batch-8 note [deletion-clock-bridge.md, §§6–7](deletion-clock-bridge.md) supplies a stronger static estimate after a specified localization. Choose a fixed nonzero smooth \(0\le\chi\le1\), supported with positive margin in a cube where \(g\ge c>0\), and put
\[
 h_{N,\chi}(t)=\frac1{V_N}\sum_{x,y}
   \chi(x/N)\chi(y/N)P_{N,t}(x,y)u_xu_yR_{xy},
 \quad
 b_{N,\chi}(t)=\frac1{V_N}\sum_{x,y}
   \chi(x/N)\chi(y/N)P_{N,t}(x,y)u_xu_y.
 \tag{3.7}
\]
The plateau bounds give \(\nu(x)\ge c_{g,\chi}N^{-3}\) on the cutoff support; comparison with the heat kernel and (2.6) then yield, entry by entry,
\[
 0\le h_{N,\chi}(t)\le C_{g,\chi}t^{-3/2}\delta_N.
 \tag{3.8}
\]
This is the localized linear estimate proved in the cited note. It does not assert this domination for an uncut kernel where the source may be arbitrarily small.

Define \(\mathbb H_{N,t}^{\chi}\) by inserting \(\chi(x/N)\chi(y/N)\) into the root weight in step 1 and normalizing by \(b_{N,\chi}(t)\). Steps 2–3 and the original \(\pi_x,\pi_y\) are unchanged. Repeating the finite-window witness argument gives the immediate strengthening
\[
 \boxed{\quad
 \delta_N\ge c_{g,\chi}t^{3/2}b_{N,\chi}(t)
       \frac{(\mathbb E_{\mathbb H^\chi}I_N)^2}
            {\mathbb E_{\mathbb H^\chi}I_N^2}.
 \quad}
 \tag{3.9}
\]
The ratio occurs to the first power. The same note proves
\(b_{N,\chi}(t)\ge c_0-C_1t\) with \(c_0>0\) independent of \(N\). Thus choose one fixed \(t_0\le\min(1,c_0/(2C_1))\); a ratio at least \(1/K\), or a good sector of probability \(\rho\) with conditional ratio at least \(1/K\), gives a bound of order \(t_0^{3/2}/K\), or \(t_0^{3/2}\rho/K\), respectively. This improves the quantitative dependence in (3.6) while leaving the unproved connection input and its physical scale unchanged. The local transfer and heat-sector obstruction below also hold with this cutoff, by the same positivity arguments.

## 4. Positive original-source endpoint truncation

The error caused by removing near far-marks can be controlled without a pointwise lower bound on \(F_x\). For \(D\ge1\), define
\[
 q_D(x)=\sum_{a:\|a-x\|_\infty\le D}\pi_x(a),
 \qquad
 \varepsilon_N(D)=\sum_x\nu(x)q_D(x)
     =\frac1{V_N}\sum_{\|a-x\|_\infty\le D}w_xw_aG_{ax}.
 \tag{4.1}
\]
Since \(w\) is bounded and supported at \(O(N^3)\) sites, and \(V_N\ge c_g\Gamma_N^2\ge c_g'N^3\chi_N\),
\[
 \varepsilon_N(D)\le
 \min\{1,C_g\chi_{\lceil D\rceil}/\chi_N\}.
 \tag{4.2}
\]
The block variance comparison and fixed-probe lower bound are in [two-point-kernel.md, §2](two-point-kernel.md) and [variance-field.md, §3](variance-field.md). No separated-point lower envelope is inserted.

Under the unnormalized heat weight, the loss from one bad far-mark obeys the useful square-root bound
\[
 \frac1{V_N}\sum_{x,y}P_{N,t}(x,y)u_xu_yq_D(x)
 \le \sqrt{\varepsilon_N(D)}.
 \tag{4.3}
\]
Indeed, \(P_{N,t}\) contracts \(\ell^2\), so the left side is at most
\(\|u q_D\|_2\|u\|_2/V_N\). Also \(q_D^2\le q_D\), \(\|u\|_2^2=V_N\), and \(u_x^2/V_N=\nu(x)\). The same bound holds for the other far-mark. This proof preserves the original \(F_xF_y\) normalization even where one of the \(F_x\)'s is small.

For a quantitative optional specialization, the actual susceptibility input \(\chi_N\ge cN^{4/3}\), explicitly recorded as an input in the peer guard note GS1, together with the usual infrared upper bound \(\chi_D\le CD^2\), gives
\[
 \sqrt{\varepsilon_N(D)}\le C_gD N^{-2/3}.
 \tag{4.4}
\]
The new deduction (4.4) only uses those two inequalities. It neither reproves nor strengthens the peer's susceptibility theorem. Formula (4.2) is the form that remains valid without choosing any absolute susceptibility power.

## 5. Actual two-current local IIC transfer

Fix \(0<d<1/90\), and integers \(1\le s\le D^d\) with \(D\) sufficiently large. For \(\|x-y\|_\infty\le s\), let
\[
 j_s(x,y)=
 (\mu_{x\infty}\otimes\mu_{y\infty})
 \bigl(x\leftrightarrow y\text{ in the union using }E(\Lambda_s(x))\bigr).
 \tag{5.1}
\]
Translation of (1.1), with \(k=1\), compares each pair current whose far-mark lies outside \(\Lambda_D(x)\) with its own IIC law on this common observation window. The near root \(y\) is allowed anywhere in \(\Lambda_s(x)\). Set
\[
 e_d(D)=\min\{1,C_d[(\log D)^{-1/2}+D^{-c_d}]\}.
 \tag{5.2}
\]
Product TV is at most the sum of the two errors. The product source distribution \(\pi_x\otimes\pi_y\) assigns mass at most \(q_D(x)+q_{2D}(y)\) to marks in the forbidden common outer box; here \(s\le D\) and \(\Lambda_D(x)\subset\Lambda_{2D}(y)\). Mixing the good pairs and leaving the bad pairs as an explicit loss gives
\[
 \boxed{\quad
 R_{xy}\ge j_s(x,y)-2e_d(D)-q_D(x)-q_{2D}(y),
 \qquad \|x-y\|_\infty\le s.
 \quad}
 \tag{5.3}
\]
To verify the normalization carefully, let \(m\) be the \(\pi_x\pi_y\)-mass of good pairs. Their local event probability is at least \(m[j_s-2e_d(D)]\), with the harmless lower truncation at zero understood. Since \(0\le j_s\le1\), this is at least \(j_s-2e_d(D)-(1-m)\). No division by \(m\), no replacement of \(F_x\), and no conditioning on a newly normalized remaining source are needed. Combine with (2.5).

Define the heat mass of this near-root sector by
\[
 B_{N,t}(s)=\frac1{V_N}\sum_{\|x-y\|_\infty\le s}
                  P_{N,t}(x,y)u_xu_y.
 \tag{5.4}
\]
Multiplication of (5.3) by the positive heat weights, restriction to the sector, and (4.3) give the unconditional transfer inequality
\[
 \boxed{\begin{aligned}
 \mathscr C_N(t)\ge{}
 &\frac1{V_N}\sum_{\|x-y\|_\infty\le s}
      P_{N,t}(x,y)u_xu_y j_s(x,y)\\
 &-2e_d(D)B_{N,t}(s)-2\sqrt{\varepsilon_N(2D)}.
 \end{aligned}}
 \tag{5.5}
\]
Negative right sides are simply vacuous lower bounds. The first term uses two **independent single-current IIC laws**, matching the independent pair currents in (2.4). It is not an intersection event for independently vacuum-augmented IICs. The source \(M_N^2\) has already been expanded into its two fixed marks and averaged with its exact positive weights; growing cardinality is no longer a normalization obstruction at this step.

For example, using (4.4), take \(D=\lfloor N^b\rfloor\), any \(0<b<2/3\), and \(s\le D^d\). The bad-mark loss vanishes as \(O(N^{b-2/3})\), and the local comparison error vanishes as \(O((\log N)^{-1/2})\). Accessible near-root exponents can approach \(bd<1/135\). This is an actual growing-source, two-current local transfer; it is substantially more than a fixed-window statement. It does not yet say that \(j_s\) is bounded away from zero, or that its weighted sector has positive physical heat mass.

### 5.1 A uniform two-near-root law on a positive source plateau

The cutoff used in §3.1 improves the preceding annealed truncation. Uniformly for \(x\) in its support, a cube of radius \(rN\), with \(r>0\) fixed, stays inside the positive source plateau. Hence
\[
 F_x\ge c_g\chi_{rN}\ge c_{g,\chi}\chi_N,
 \qquad
 q_D(x)\le C_{g,\chi}\chi_{\lceil D\rceil}/\chi_N.
 \tag{5.6}
\]
The second susceptibility comparison has no power-law assumption: \(\Gamma_n^2\asymp n^3\chi_n\), a finite cover of a size-\(N\) cube by translates of size-\(\lfloor rN\rfloor\) cubes, and the \(L^2\) triangle inequality give it. This is the same explicit plateau argument used in deletion-clock-bridge §6.

Let \(\mathcal B_{N,x}=\sum_a\pi_x(a)\mu_{ax}\) be the actual source-weighted single-current law. The good-pair mixture proof of (5.3) applies to every cylinder event, not just connectivity. It gives, uniformly for plateau roots \(x,y\) with \(\|x-y\|_\infty\le s\le D^d\),
\[
 \boxed{\quad
 \operatorname{TV}\left(
    (\mathcal B_{N,x}\otimes\mathcal B_{N,y})
          \big|_{E(\Lambda_s(x))^2},
    (\mu_{x\infty}\otimes\mu_{y\infty})
          \big|_{E(\Lambda_s(x))^2}
                 \right)
 \le 2e_d(D)+C_{g,\chi}\frac{\chi_{\lceil2D\rceil}}{\chi_N}.
 \quad}
 \tag{5.7}
\]
The square on the edge set denotes two full integer-count observations. The two mixtures remain independent conditional on their roots. Thus the expansion of a genuinely growing original source has produced a uniform **two-near-root local IIC comparison with its correct normalizers**. No independence of the two root clusters *within the union* is asserted.

Write \(B_{N,t}^{\chi}(s)\) for (5.4) with the cutoff factors inserted. Equations (2.5) and (5.7) improve the localized version of (5.5) to
\[
 \begin{split}
 h_{N,\chi}(t)\ge{}&
  \frac1{V_N}\sum_{\|x-y\|_\infty\le s}
   \chi(x/N)\chi(y/N)P_{N,t}(x,y)u_xu_yj_s(x,y)\\
 &-\left[2e_d(D)+C_{g,\chi}
                  \frac{\chi_{\lceil2D\rceil}}{\chi_N}\right]
                B_{N,t}^{\chi}(s).
 \end{split}
 \tag{5.8}
\]
In particular, for \(D=N^b\), \(b<2/3\), the uniform law error in (5.7) is
\(O((\log N)^{-1/2}+N^{2b-4/3})\), in addition to the harmless \(D^{-c_d}\) term. This yields a small relative error even after conditioning the heat root law on this near-root sector. It still leaves the sector's total heat mass to be assessed; §6 shows that this mass vanishes at fixed physical time.

## 6. Why these local windows cannot supply a fixed-time heat gap alone

There is a uniform estimate that makes the scale issue numerical:
\[
 \boxed{\quad
 B_{N,t}(s)\le
 C\min\left\{1,\frac{(s+1)^3}{N^3t^{3/2}}\right\},
 \qquad 0<t\le1.
 \quad}
 \tag{6.1}
\]
**Proof.** Killing only decreases the whole-lattice kernel. For the continuous-time walk with generator \(-\Delta\), Fourier inversion and \(1-\cos k\ge ck^2\) on \([-\pi,\pi]\) give
\[
 \sup_{x,y}P_{N,t}(x,y)\le C(N^2t)^{-3/2}.
\]
For \(N^2t<1\) the right side is larger than a constant, so the same bound still holds after enlarging \(C\). Extend \(u\) by zero. For each shift \(z\), \(\sum_xu_xu_{x+z}\le\|u\|_2^2=V_N\). Summing the at most \((2s+1)^3\) shifts proves the second bound in (6.1). The first follows from \(B_{N,t}(s)\le b_N(t)\le1\). \(\square\)

Consequently, for every fixed \(t>0\) and every \(s_N=o(N)\),
\[
 \frac1{V_N}\sum_{\|x-y\|_\infty\le s_N}
        P_{N,t}(x,y)u_xu_yj_{s_N}(x,y)\longrightarrow0,
 \tag{6.2}
\]
even in the best case \(j_{s_N}\equiv1\). Therefore the currently transferred windows in (5.5) cannot alone establish a scale-uniform positive \(\mathscr C_N(t)\). Reducing \(t\) with \(N\) to \(t_N\asymp(s_N/N)^2\) avoids (6.2) but makes the prefactor in (3.2) equal to order \((s_N/N)^3\), which tends to zero. A fixed physical heat time or a quantitatively summable multiscale estimate is essential.

There is also a separate normalization loss in a naive odd-source relative estimate. Suppose a calculation merely yields an absolute even covariance error \(C_N(x,y)\le e_NV_N\). Dividing by \(F_xF_y\) gives \(\eta_N(x,y)\le e_NV_N/(F_xF_y)\), whose original-root average has exactly the multiplier
\[
 \sum_{x,y}\nu(x)\nu(y)\frac{V_N}{F_xF_y}
       =\frac{(\sum_xw_x)^2}{V_N}.
 \tag{6.3}
\]
For the present smooth source, \(\sum_xw_x\asymp N^3\) and the infrared bound gives \(V_N\le C_gN^5\). Thus (6.3) is at least \(c_gN\). An \(O(1/\log N)\) error at the unnormalized covariance level therefore supplies no useful uniform bound after this averaging. This does not disprove sharper cancellations; it identifies why merely averaging an odd-source relative error cannot replace (5.3) or prove the required even response estimate.

## 7. A matrix calibration: strong local fusion can coexist with a vanishing defect

The following is a counterexample only within the matrix class specified by (7.2), the purity bound, and the Gram/response algebra checked below. It is **not** an Ising model and is not a counterexample to the original critical problem. It shows that these selected matrix properties plus excellent fusion on all currently accessible sublinear windows do not by themselves imply the desired fixed-time gap. It does not retain all inequalities of an actual annealed deletion remainder.

Take the same smooth source \(w_x=g(x/N)^2\), but set an auxiliary covariance matrix \(G=I\), so \(F_x=w_x\) on its positive support and \(V=\sum_xw_x^2\asymp N^3\). Choose \(\ell_N\to\infty\) with \(\ell_N=o(N)\), and put
\[
 \widetilde R_{xy}=\exp(-|x-y|^2/\ell_N^2),\quad
 \widetilde L_{xy}=\frac{w_xw_y}{V}\widetilde R_{xy},\quad
 \widetilde A=\widetilde L,\quad
 \widetilde C_{xy}=2w_xw_y(1-\widetilde R_{xy}).
 \tag{7.1}
\]
The Gaussian radial kernel is positive semidefinite by its positive Fourier representation. Therefore
\[
 \widetilde A\succeq0,\quad\operatorname{Tr}\widetilde A=1,
 \quad0\le\widetilde L_{xy}\le F_xF_y/V,
 \quad\widetilde L_{xx}=F_x^2/V,
 \quad I-\widetilde L\succeq0.
 \tag{7.2}
\]
The last assertion follows because a positive matrix with trace one has operator norm at most one. Also, with
\[
 \widetilde\delta=\frac{w^T\widetilde Lw}{V}
     =\frac1{V^2}\sum_{x,y}w_x^2w_y^2\widetilde R_{xy},
 \tag{7.3}
\]
one has \(\operatorname{Tr}\widetilde A^2\le\widetilde\delta\), since \(\widetilde R^2_{xy}\le\widetilde R_{xy}\). The exact algebraic decomposition \(\widetilde A=ww^T/V-\widetilde C/(2V)\) agrees with that of deletion-transfer, and \(N^2\langle w,\Delta^Dw\rangle/V\) is uniformly bounded by smoothness and the support margin.

Nevertheless, Gaussian summation gives
\[
 \widetilde\delta\le C_g\left(\frac{\ell_N+1}{N}\right)^3\longrightarrow0,
 \qquad
 \widetilde\eta_{xy}=2(1-\widetilde R_{xy})
       \le2|x-y|^2/\ell_N^2.
 \tag{7.4}
\]
Indeed, \(\sum_y\exp(-|x-y|^2/\ell_N^2)\le C(\ell_N+1)^3\), and \(w\) is uniformly bounded. For any prescribed \(s_N=o(\ell_N)\), the last bound tends uniformly to zero on \(|x-y|\le s_N\). If \(\ell_N=N^\kappa\), it covers every window exponent smaller than \(\kappa\), while the fixed-time trace still vanishes by (3.2)'s Hilbert–Schmidt upper estimate.

This example verifies only (7.2), the purity bound, and the stated Gram/response-matrix algebra. In particular, although \(G-\widetilde L=I-\widetilde L\succeq0\), its off-diagonal entries are \(-\widetilde L_{xy}<0\) for distinct positive source sites. It therefore violates the entrywise nonnegativity of the actual annealed remainder covariance \(\mathbb E_{Q_w}G^{(K)}\). Its \(\widetilde C\) is not claimed to be the fourth spin covariance of a field with \(G=I\); that would be an additional moment constraint. Nor is any IIC theorem asserted for it. Its role is limited to showing that the selected matrix and Gram properties do not promote a sublinear fusion scale to a physical one; it does not establish this limitation for the full deletion structure.

## 8. Failed routes and the next precise input

**Vacuum augmentation.** For a single sourced current plus a vacuum current, the familiar exact occupied-vertex identity gives the original-source hit profile \(F_x^2/V\). It does not identify that augmented component with either component in (3.3). In [scale-transfer.md, §4](scale-transfer.md), a chain with gap length \(L\) and \(p=\tanh^2\beta\) has physical two-current connection probability \(p^L\), whereas two independently vacuum-augmented source clusters meet with probability \([1+L(1-p)]p^L\). Hence there is no graph-uniform reverse constant. This is a warning about that auxiliary comparison, not a counterexample for the specified cubic model. A second-moment estimate for augmented IIC intersections would require an additional, correctly directed comparison before use in (3.4).

**Source cardinality.** Expanding \(M_N^2\) leaves two far marks per term, and (2.4) splits them into two pair-current experiments. The \(k=o(\log D)\) theorem is real progress but does not make two nearby roots into one odd root with all other ports remote. Choosing one near port as a supposed far port violates the hypothesis of (1.1). The exact positive averaging in (5.3)–(5.5) is the portion that is justified.

**Exteriors and chaining.** The exterior root window \(S^\nu\), \(\nu<1/5\), concerns one pair current outside a guard. It does not supply the interior joining event in (3.3). Chaining \(O(N/S^\nu)\) such comparisons across physical distance \(O(N)\) accumulates their \(O(1/\log S)\) errors rather than giving a uniform bound. No cancellation or contraction making that chain effective is presently established.

**What would now close this route.** A bound (3.5) for unaugmented components under the actual heat/source law, or any other finite-window event implying their union connects and having uniform positive \(\mathbb H_{N,t_0}\)-probability at one fixed \(t_0>0\), suffices. It may hold on only a positive-probability sector. An alternative is a direct estimate of \(\mathscr C_N(t_0)\) without resolving individual components. The source normalization, event direction, and all-scale/subsequence consequence are now explicit. The new peer local and exterior theorems have not yet supplied that fixed physical-scale joining input. No conclusion of non-Gaussianity, pure-power scaling, or conformal covariance is claimed.
