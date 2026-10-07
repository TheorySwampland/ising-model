# Annealed fourth-defect contraction under a current-component deletion

Date: 2026-10-07. Status: independently reviewed; the [complete proof audit](annealed-defect-deletion-review.md) passes equations (1)–(23), including corollary (8a). The new finite identity below proves that the unnormalized fourth defect decreases after averaging one actual sourced-plus-vacuum component deletion. The observing source may differ from the deletion source. Consequently the actual successive-deletion process has loss budget \(2m\delta\), and the accepted packing has success probability at least \(1-\binom m2\delta\). These conclusions use ordinary two-point GKS and four-point switching, with no fourth-cumulant coupling monotonicity.

This strengthens the unconditional factor-four iteration in the peer [replica deletion note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/replica-deletion-iteration.md), inspected in full at commit `874d79e`. It restores the indicated polynomial deletion and packing horizons by a new annealed argument; it does not validate the deterministic fourth-defect comparison assumed in the older, qualified [many-source note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/many-source-deletions.md).

## Finite model and intrinsic weight

Let \(H\) be a finite free zero-field Ising graph with finite couplings \(K_e\ge0\). For an induced vertex set \(A\), retain its original surviving couplings. Put

\[
 \omega_A(n)=\prod_{e\subset A}\frac{K_e^{n_e}}{n_e!},
 \qquad Z_A=\sum_{\partial n=\varnothing}\omega_A(n),
 \qquad W_A=Z_A^2.
 \tag{1}
\]

These are current partitions; \(Z_\varnothing=W_\varnothing=1\). For a nonnegative source \(u\), always restricted without retuning, write

\[
 M_{u,A}=\sum_{x\in A}u_x\sigma_x,
 \quad V_u(A)=E_A M_{u,A}^2,
 \quad D_u(A)=3V_u(A)^2-E_A M_{u,A}^4.
 \tag{2}
\]

Both quantities are zero if the restricted source is zero. Finite four-point switching gives \(D_u(A)\ge0\). Ordinary GKS gives \(0\le V_u(A\setminus S)\le V_u(A)\).

For \(V_w(A)>0\), the law \(Q_{w,A}\) chooses an ordered pair \(a,b\) with probability \(w_aw_bG_A(a,b)/V_w(A)\), draws independent currents with boundaries \(a\triangle b,\varnothing\), and takes the **complete positive-support component** \(K\) of the marked \(a\) in their union. A repeated endpoint is still marked. All components below include isolated marked vertices.

For a nonempty \(S\subset H\), define the following two intrinsic activities using currents entirely on \(H[S]\):

\[
\begin{aligned}
 B_{2,w}(S)
 &=\sum_{a,b\in S}w_aw_b
   \sum_{\substack{\partial n_1=a\triangle b\\\partial n_2=\varnothing}}
   \omega_S(n_1)\omega_S(n_2)
   \mathbf1\{\operatorname{supp}(n_1+n_2)\text{ is connected on }S\},\\
 B_{4,h}(S)
 &=\sum_{a,b,c,d\in S}h_ah_bh_ch_d
   \sum_{\substack{\partial n_1=a\triangle b\\\partial n_2=c\triangle d}}
   \omega_S(n_1)\omega_S(n_2)
   \mathbf1\{\operatorname{supp}(n_1+n_2)\text{ is connected on }S\}.
\end{aligned}
\tag{3}
\]

“Connected on \(S\)” means one connected component containing every vertex of \(S\), with the singleton convention just specified. Both activities are nonnegative and independent of any ambient induced set containing \(S\). The formal labels are ordered; their coincidences cancel in parity boundaries but not in source weights or marks.

Complete-component factorization gives

\[
 Q_{w,A}(K)=\frac{B_{2,w}(K)W_{A\setminus K}}{V_w(A)W_A},
 \qquad
 \sum_{\varnothing\ne K\subseteq A}B_{2,w}(K)W_{A\setminus K}
       =V_w(A)W_A.
 \tag{4}
\]

The second identity remains valid when \(V_w(A)=0\), since then every summand is zero. It also holds for \(A=\varnothing\) with an empty sum.

## The positive quartic component

The exact switching identity, in the convention already recorded as equation (6) of [native pairing](native-pairing.md), is

\[
 -U_{4,A}(a,b,c,d)
 =\frac{2}{W_A}
 \sum_{\substack{\partial n_1=a\triangle b\\\partial n_2=c\triangle d}}
 \omega_A(n_1)\omega_A(n_2)
 \mathbf1\{a\leftrightarrow c\text{ in }\operatorname{supp}(n_1+n_2)\}.
 \tag{5}
\]

This includes repeated labels. If \(a\ne b\), their common first-current component contains both because each component has an even number of boundary vertices; if \(a=b\), they are the same mark. The same argument applies to \(c,d\). Therefore, on the event in (5), **all four formal marks lie in one complete union component \(S\)**. Both currents have zero counts on every edge crossing from \(S\) to \(A\setminus S\), and both exterior source sets are empty. Summing the unrestricted exterior currents contributes exactly \(W_{A\setminus S}\).

After multiplication by \(h_ah_bh_ch_d\) and summation, (5) therefore gives the positive representation

\[
 \boxed{
 D_h(A)=\frac{2}{W_A}
           \sum_{\varnothing\ne S\subseteq A}B_{4,h}(S)W_{A\setminus S}.}
 \tag{6}
\]

Vacuum components attached to the marked component belong to \(S\); unattached vacuum components remain in the exterior partition. There is no added vacuum current, no source-pair normalization inside \(B_{4,h}\), and no change from full support to odd support. For example, \(a=b\ne c=d\) uses the double-vacuum identity \(P(a\leftrightarrow c)=G_A(a,c)^2\); four coincident labels give \(-U_4(a,a,a,a)=2\). Thus the cases with cancelled boundaries are retained in (6).

## Exact annealed exchange

**Theorem 1.** Let \(w,h\ge0\), with \(V_w(A)>0\). Then

\[
 \boxed{
 E_{Q_{w,A}}D_h(A\setminus K)
 =\frac{2}{V_w(A)W_A}
     \sum_{\varnothing\ne S\subseteq A}
       B_{4,h}(S)V_w(A\setminus S)W_{A\setminus S}
 \le D_h(A).}
 \tag{7}
\]

The observing source \(h\) can have arbitrary support relative to \(w\).

**Proof.** Substitute (6), on the genuine remainder \(A\setminus K\), into (4). The remainder partition cancels:

\[
\begin{aligned}
 E_{Q_{w,A}}D_h(A\setminus K)
 &=\frac{2}{V_w(A)W_A}
   \sum_{\substack{K,S\ne\varnothing\\K,S\subseteq A,\ K\cap S=\varnothing}}
      B_{2,w}(K)B_{4,h}(S)W_{A\setminus(K\cup S)}\\
 &=\frac{2}{V_w(A)W_A}
   \sum_{\varnothing\ne S\subseteq A}B_{4,h}(S)
      \sum_{\varnothing\ne K\subseteq A\setminus S}
            B_{2,w}(K)W_{(A\setminus S)\setminus K}.
\end{aligned}
\tag{8}
\]

The inner sum is \(V_w(A\setminus S)W_{A\setminus S}\) by (4), including an extinct source or empty remainder. This proves the equality in (7). Its inequality is termwise ordinary variance domain monotonicity \(V_w(A\setminus S)\le V_w(A)\), followed by (6). All set sums are finite and all current series are nonnegative and absolutely convergent. ∎

**Corollary 2.** The same contraction holds for four separate nonnegative observing sources. With \(\mathcal D_A(h_1,h_2,h_3,h_4)=-\kappa_{4,A}(M_{h_1},M_{h_2},M_{h_3},M_{h_4})\), replace \(h_ah_bh_ch_d\) in (3) by \((h_1)_a(h_2)_b(h_3)_c(h_4)_d\). The resulting intrinsic activity is nonnegative, so the identical proof gives

\[
 0\le E_{Q_{w,A}}\mathcal D_{A\setminus K}(h_1,h_2,h_3,h_4)
       \le\mathcal D_A(h_1,h_2,h_3,h_4).
 \tag{8a}
\]

In particular, taking four coordinate sources gives coefficientwise domination of the annealed quartic tensor; if a queried coordinate is deleted, its spin variable is zero. This statement still averages over the genuine \(Q_{w,A}\) law and does not assert deterministic-domain monotonicity or domination of arbitrary signed contractions.

If \(D_h(A)>0\), define a genuine quartic-component law

\[
 R_{h,A}(S)=\frac{2B_{4,h}(S)W_{A\setminus S}}{D_h(A)W_A}.
 \tag{9}
\]

Then the exact identity has the useful form

\[
 \boxed{
 \frac{E_{Q_{w,A}}D_h(A\setminus K)}{D_h(A)}
   =E_{R_{h,A}}\frac{V_w(A\setminus S)}{V_w(A)}.}
 \tag{10}
\]

When \(D_h(A)=0\), (6) and nonnegativity show that every relevant quartic activity vanishes, so both sides of the unnormalized (7) are zero. No normalized quartic law is needed. The theorem does not assert \(D_h(A\setminus S)\le D_h(A)\) for every deterministic set \(S\), and does not compare the defects divided by their changing variances. Signed \(h\) is outside this positivity argument.

For \(h=w\), write \(V=V_w(A)\), \(D=D_w(A)\), \(T=\kappa_{6,A}(M_w)\), and \(\ell_K=1-V_w(A\setminus K)/V\). Combining (7) with the independently audited sixth-order balance in the peer note gives

\[
 \boxed{E_Q\ell_K^2\le\frac{T}{12V^3}.}
 \tag{11}
\]

More exactly, when \(D>0\),

\[
 T=12V^3E_Q\ell_K^2
       +2VD\,E_{R_{w,A}}\left[1-\frac{V_w(A\setminus S)}{V}\right].
 \tag{12}
\]

The contraction proof itself does not use the sixth-cumulant identity or Lee–Yang signs.

## Actual successive deletion

Start from \(A_0=H\). Given the whole past, if \(V_j:=V_w(A_j)>0\), draw \(K_{j+1}\sim Q_{w,A_j}\) and put \(A_{j+1}=A_j\setminus K_{j+1}\). If \(V_j=0\), use the cemetery rule \(K_{j+1}=\varnothing\), \(A_{j+1}=A_j\). Write \(D_j=D_w(A_j)\), \(V=V_0>0\), \(D=D_0\), \(\delta=D/(2V^2)\), and \(\ell_j=1-V_j/V\). This is the actual unweighted, generally nonexchangeable process.

Theorem 1 makes \(D_j\) a nonnegative supermartingale:

\[
 E[D_{j+1}\mid\mathcal F_j]\le D_j,
 \qquad E D_j\le D.
 \tag{13}
\]

For a separate fixed \(h\ge0\), the same statement holds for \(D_h(A_j)\); at source extinction the process is unchanged, so this remains true even if \(h\) survives there.

Let \(\Delta_j=V_j-V_{j+1}\ge0\). The ordinary switched one-deletion identity on the actual \(A_j\) says

\[
 E[\Delta_j\mid\mathcal F_j]=\frac{D_j}{2V_j}
 \quad(V_j>0).
 \tag{14}
\]

Consequently

\[
 E[V_j^2-V_{j+1}^2\mid\mathcal F_j]
   =D_j-E[\Delta_j^2\mid\mathcal F_j]\le D_j.
 \tag{15}
\]

At extinction both sides of (15) are zero. Sum and use \(1-x\le1-x^2\) for \(0\le x\le1\). For every integer \(m\ge0\),

\[
 \boxed{
 E\ell_m\le E\left[1-\left(\frac{V_m}{V}\right)^2\right]
          \le B_m(\delta):=\min\{1,2m\delta\}.}
 \tag{16}
\]

Because \(\ell_j\) increases along every path, for \(0<a<1\),

\[
 \boxed{
 P\left(\max_{j\le m}\ell_j\ge a\right)
      \le\min\left\{1,\frac{2m\delta}{2a-a^2}\right\}.}
 \tag{17}
\]

Thus any \(m_N\delta_N\to0\) gives vanishing mean cumulative source loss. For instance, \(m_N=\lfloor\delta_N^{-\alpha}\rfloor\) works for every fixed \(0<\alpha<1\) on a branch \(\delta_N\to0\). This replaces the earlier restriction \(4^{m_N}\delta_N\to0\). The constant one in (7) cannot be uniformly decreased: \(n\) independent equal-source spins have \(E D_1/D=(n-1)/n\to1\).

## Accepted packing

Retain the separate accepted experiment of the peer note: at each genuine deletion step from \(A_j\), multiply its subprobability by \(V_j/V\), with the original \(V=V_w(H)\). A surviving ordered history of \(k\) nonempty disjoint components has weight

\[
 \nu_k(K_1,\ldots,K_k)
    =\frac{\prod_{i=1}^k B_{2,w}(K_i)\,W_{A_k}}{V^kW_H},
 \qquad A_k=H\setminus\bigcup_{i=1}^k K_i.
 \tag{18}
\]

This finite subprobability is exactly exchangeable by its displayed formula. Acceptance probability is zero at source extinction. Define

\[
 p_k=\int\nu_k,
 \quad L_k=\int\nu_k\left(1-\frac{V_w(A_k)}V\right),
 \quad e_k=\int\nu_k\frac{D_w(A_k)}{2V^2}.
 \tag{19}
\]

Using (7) within each actual remainder and \(V_w(A_k)/V\le1\),

\[
 e_{k+1}\le e_k\le\delta.
 \tag{20}
\]

The exact one-step recurrences are

\[
 p_{k+1}=p_k-L_k,
 \qquad
 L_{k+1}=L_k-\int\nu_k\left(1-\frac{V_w(A_k)}V\right)^2+e_k.
 \tag{21}
\]

For completeness, at a state with \(x=V_w(A_k)/V>0\), (14) gives \(xE[\ell_{k+1}\mid A_k]=x\ell_k+D_w(A_k)/(2V^2)=\ell_k-\ell_k^2+D_w(A_k)/(2V^2)\). This proves the second recurrence, including \(x=0\) because \(\ell_k=1,D_w(A_k)=0\). Since \(p_0=1,L_0=0,e_0=\delta\), (20)–(21) prove

\[
 \boxed{L_k\le k\delta,
 \qquad p_k\ge\max\left\{0,1-\binom{k}{2}\delta\right\}.}
 \tag{22}
\]

In particular \(p_1=1,p_2=1-\delta\) exactly. If \(p_k>0\), each marginal of \(\nu_k/p_k\) is within \(1-p_k\le\binom{k}{2}\delta\) in total variation of \(Q_{w,H}\): its first unnormalized marginal is dominated by \(Q_{w,H}\), and exchangeability treats the remaining positions. This does not assert independence or an infinite exchangeable extension. The high-success packing horizon is \(k_N^2\delta_N\to0\), distinct from the unweighted loss horizon \(m_N\delta_N\to0\).

## Field stability and the fixed-lattice limit

The finite envelope coupling in Lemma 2 of the peer [two-source stability note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/two-source-deletion-stability.md), also inspected at `874d79e`, applies once to the complete deleted union \(H\setminus A_m\). Conditionally on the whole history, it couples an original \(H\)-spin field with the genuine free \(A_m\)-field, extended by zero, with squared \(w\)-envelope error \(V-V_m\). Its upper marginal is the original law for every history. Therefore

\[
 \boxed{
 W_2^2\left(\mathcal L_H(M_w/\sqrt V),
       E\mathcal L_{A_m}(M_{w|A_m}/\sqrt V)\right)
       \le B_m(\delta).}
 \tag{23}
\]

The same coupling covers signed probes with a deterministic envelope: for \(|h_i|\le b_iw\), the squared normalized vector cost is at most \(\sum_i b_i^2 B_m(\delta)\). Conditional choices of such probes can retain the history, as in the cited lemma. Fixed-degree mixed moment errors are \(O(\sqrt{B_m(\delta)})\) with fixed envelope constants, by the coupling, a telescoping expansion, and ordinary finite Ising moment bounds. No full-spin total-variation estimate follows.

All finite statements hold in the actual critical free outer boxes of the specified nearest-neighbor cubic model. Fix the source scale \(N\), its finite source \(w_N\), and a finite number \(m\) of deletions first, and exhaust the outer boxes. Original second and fourth moments converge, so the right sides of (16), (17), (22), and (23) converge with their original source normalizer. These are uniform finite-box bounds; they do not require a separately constructed infinite random-domain current law. At fixed source support, the deleted finite-source spin variables are bounded, so subsequential deleted-field laws exist, and (23) passes by lower semicontinuity or its finite-box limsup formulation. Only after this fixed-source exhaustion may \(N\) and \(m=m_N\) vary. An analogous finite-box liminf formulation gives (22) for accepted mass; no limit of entire component histories is asserted here.

Accordingly, on a hypothetical critical branch \(\delta_{N,\infty}\to0\), any \(m_N\delta_{N,\infty}\to0\) permits a diverging number of actual fresh-domain deletions with vanishing normalized source loss and field-law error. The theorem supplies no spatial reason those dependent components must remove a positive fraction of the critical covariance. The positive critical quartic response, pure-power full-sequence limit, and full conformal claims remain unresolved.

## Verification and boundary

The finite proof is the complete-component decomposition (6), the nonnegative Fubini exchange (8), and ordinary variance domain monotonicity. The root and two separate agents reconstructed this algebra before the draft, including observing sources different from the deletion source, repeated marks, zero-source remainders, and attached vacuum components. A separate exact rational diagnostic implemented spin sums and all-multiplicity zero/positive-even/odd current classes from scratch on a singleton, an unequal edge, an unequal four-cycle, and an unequal complete four-vertex graph. It verified (6) and (7) without defining either activity through the identity being tested. These finite checks guard normalization; the all-graph theorem rests on the written proof.

The peer replica identity and its factor-four argument remain valid. Equation (7) improves their bound by additional positive current structure. The older deterministic CJN-dependent comparison remains qualified; this note does not infer it by conditioning an annealed inequality. Every deletion here is a complete sourced-plus-vacuum positive-support component with the original nonnegative source and surviving original couplings.
