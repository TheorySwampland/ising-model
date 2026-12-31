# Complete nonauthor review of MGB: magnetic scalar bounds and flat responses

Unit: Ising 3.3.2. Reviewer: /root/batch85_global_frontier. Date: 2026-10-09 UTC. This is a complete mathematical review of the actual MGB raw identified below. The subject is a finite-model nonimplication theorem. The original critical cubic Ising field and its prescribed full Gaussian sources remain the original research target.

## 1. Exact subject, independence and actual sources

The reviewed raw is Git blob 5c52725040db44c87c2220a775a83d6079d319dd in TheorySwampland/ising-model, titled “MGB: magnetic scalar bounds and flat source responses still allow a Gaussian limit.” Its complete UTF-8 body has 35870 bytes, 600 literal LF, zero CR and terminal LF, with SHA256 eab744637853e9746c0cb4ee0dab01bef7270fed518aec85a20578aeb757ea34. Its proposed unit path is work/scalar-magnetic-envelope-with-uniform-response.md. I fetched and matched the complete actual object at 2026-10-09 09:36:28 UTC and retained a complete independent backup. I read every line of the 600-LF body, including all 58 display blocks, all MGB1–32, both lemmas, the induced-domain extension and the source/history sections, before deciding the verdict.

I made no contribution to MGB's construction, proof, constants, correction or drafting before the author freeze. Before the full raw I had seen root's review-task synopsis, including the uniform Hubbard-integral tail, two-peak limit, common comparator and flat-response questions. I had also read MR/LC in an earlier, separate review task. I do not describe this review as blind. Root and /root/batch85_current_core are the disclosed MGB authors. My separate ABP authorship with root, and my completed SRT and STA reviews, supply no extra independent MGB vote. This document records one complete nonauthor review of MGB.

Raw LF556 records a different, weaker author draft as uncreated at the time of the stronger raw's freeze, with its own preserved body, digest and backup. That is a freeze-time historical statement. Root subsequently reports its separately authorized single create at 09:32:33 UTC, actual whole fetch at 09:32:41 UTC, and author whole-body reading at 09:32:52 UTC. I freshly fetched and matched that complete historical object at 09:58:14 UTC: Git blob 741cd6a911c94764410137c8ab46239022838a21, 25807 bytes / 373 LF, SHA256 b2d7f08503941f1ad6c79982a6931a06b08d0498a67b75ec00fa163149407c2e, zero CR and terminal LF. This verifies its later actual preservation; I have not made a complete mathematical reading of that weaker body and do not certify it here. The stronger actual 600-LF raw is the sole mathematical subject. The historical change from that weaker draft is not treated as a navigation edit or as a previously reviewed theorem. The author's limited provenance-reading declarations are also not silently relabeled as this reviewer's full source reads.

The fixed checkpoint is 1b13e762a9e22e6ad3301324844fcd07a5fa73c1, tree ac9d076770beddffa8369801f953b3b5f97bbc75. The root guide was read at its actual unchanged blob a25aef365903faa0f4faed1f8b6255385620b25d, 997 bytes / 30 LF, SHA256 afe333ebbc3f829b825e8687cf14fe4281a03f577c9cb0444e46990ce3ec6a92. AGENTS2.md was not read.

I freshly fetched the following actual complete source paths at that checkpoint at 09:40:30 UTC, matched their full identities, and completed reading all 398 LF of each at 09:41:20 UTC. Each is UTF-8 with zero CR and terminal LF.

| Direct source | Actual Git blob | Bytes / LF fully read | SHA256 |
|---|---|---:|---|
| MR | 656b67288e43c8fc86d6941276f735e669c8e25b | 24531 / 398 | 0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16 |
| LC | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 | 24714 / 398 | fdb09bd0a7a06ede11d68f9fa9bda056f25f0064c1fc0b350b9ad4c7521c87b1 |

The exact paths are [MR, batch15-spatial-magnetic-response.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-spatial-magnetic-response.md) and [LC, batch15-relative-deficit-capture.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-relative-deficit-capture.md). MR Lemma 2.1 supplies the finite positive-real-source product; MR17/23/25 specify the original magnetic sufficient condition and its unproved upper input. LC6–11 supply the exact all-amplitude Jensen inequality and the \(3/4\) field-choice constant. LC12–13 state the original source-response algebra. Their random reflected-domain, posterior and source-law obligations are not transferred to MGB's graphs.

For the physical inequality directions I directly read the primary-author article by M. Aizenman, [arXiv:2112.04248v3](https://arxiv.org/html/2112.04248v3): rendered LF213–225 for the field convention, LF265–310 for Theorems 4.1–4.2 and the critical-continuity note, LF368 for scalar GHS concavity, and LF813–830 for the differential inequalities and bubble-dependent reversal. The magnetic estimate in (4.3) is a lower bound proportional to \(h^{1/3}\); at fixed \(\beta_c\), changing to the dimensionless field only changes its constant. The bubble condition in the later discussion is an additional hypothesis. This is a statement-and-direction check, not a new complete review of that article or of the original ABF, ADS or Aizenman–Fernández proofs.

I did not newly fetch and fully audit the nine provenance-only repository bodies or all four primary references listed by the authors. Nor did I newly review the entire MR/LC source ancestry or their separate review objects. Those reported scopes remain attributed to their authors. The proof below uses the two fully read direct sources and elementary calculations reconstructed here; it does not depend on an exhaustive novelty claim or an unverified fixed-window Curie–Weiss asymptotic.

## 2. Original interface and finite Lee–Yang identities

MGB1 preserves MR/LC's original quantities \(W_R,C_R,b_R=W_R^2/C_R,\delta_R\) and the dimensionless homogeneous critical response \(m_c\). MR17 gives
\[
 \delta_R\ge \frac3{u^2}[\,1-E_R(u)\,]_+,\qquad
 E_R(u)=\frac{W_Rm_c(u/\sqrt{C_R})}{u\sqrt{C_R}}.
\]
Thus an eventual bound \(E_R(u_0)\le\theta<1\) at one fixed \(u_0\ge2\) would give a positive Binder floor. LC11 gives the different lower bound \(\delta_Rb_Rm_R^2\ge3/4\), where \(m_R=m_c(W_R/C_R)\). The implication and the distinction are correctly stated in raw LF7–26. Neither source supplies the fixed-amplitude upper bound.

For a finite nonempty ferromagnetic graph and strictly positive source weights, MR's proof first obtains imaginary nonzero zeros by disk contraction, and then uses bounded exponential type, evenness and \(L(0)=1\) in the paired Hadamard product. In particular,
\[
 L(h)=Ee^{hX}=\prod_j(1+h^2a_j),\qquad
 a_j>0,\quad \sum_j a_j=C/2,\quad
 \sum_j a_j^2=\delta C^2/6.
\]
The source variance is positive. There is at least one zero; otherwise the even entire function of order at most one would be constant. The product may have countably many paired zeros, with convergent coefficient sums. Finite graph size is not a claim that the displayed product has finitely many factors.

I checked the two response consequences used in MGB:
\[
 M_X(h)=2h\sum_j\frac{a_j}{1+h^2a_j}\le Ch,
 \qquad
 M_X(h)\ge\frac{Ch}{1+\delta Ch^2/3}\quad(h>0).
\]
For the second, \(2a_j/C\) is a probability distribution with finite mean \(2\sum_j a_j^2/C=\delta C/3\); Jensen applies to the convex function \((1+h^2a)^{-1}\). The coefficient \(1/3\) agrees with the deficit convention \(-\kappa_4/(2C^2)\). Both bounds are valid at every positive amplitude, not only in a Taylor regime.

There is no Gaussian quadratic exponential in an individual finite bounded-spin transform, whose order is at most one. This does not forbid a Gaussian factor or a Gaussian law after normalization and a limit through different finite graphs. MGB consistently uses the finite product before that limit. The finite Lee–Yang machinery, Jensen step and Gaussian-limit possibility are credited established ingredients.

## 3. The actual finite block and a normalized uniform Hubbard-integral bound

The block at integer \(k\ge1\) is the actual pair-Ising law with coupling \(\gamma_k/k\), \(\gamma_k=1+k^{-2/5}\), on the complete graph and with unit source \(S_k=\sum_i\sigma_i\). The identity
\[
 \frac{\gamma_k}{k}\sum_{i<j}\sigma_i\sigma_j
 =\frac{\gamma_k S_k^2}{2k}-\frac{\gamma_k}{2}
\]
shows that its missing self-interaction is a constant. All its couplings are finite and nonnegative, including the one-site case where there are no edges. This \(\gamma_k\) is not the original cubic inverse temperature.

Completing the square in the displayed Gaussian integral gives exactly
\[
 x\mid\sigma\sim N(h+\gamma_kS_k/k,\gamma_k/k),\qquad
 \sigma_i\mid x\ \text{independent with mean }\tanh x,
\]
and
\[
 \pi_{k,h}(dx)\propto e^{-kV_{k,h}(x)}dx,\qquad
 V_{k,h}(x)=\frac{(x-h)^2}{2\gamma_k}-\log\cosh x.
\]
The \(2^k\) from summing the spins cancels in the normalization. Thus \(m_k(h)=k^{-1}E_{k,h}S_k=E_{\pi_{k,h}}\tanh x\) is a response of the actual finite law.

I reconstructed all constants and both regimes of Lemma 1, raw LF119–211. Write \(\varepsilon=k^{-2/5}\), \(s=k^{-1/5}+h^{1/3}\), \(\tau=\tanh1\), \(c_0=\tau^2/3\), \(d_0=1-\tau\). The stipulated fixed \(L\) and \(s_0\) are positive and independent of \(k,h,p\). If \(s\ge s_0\) and \(0\le h\le1\), the conditional Gaussian has absolute mean at most three and variance at most two. Therefore
\[
 E|x|^p\le
 F_p=2^{p-1}(3^p+2^{p/2}E|Z|^p)
 \le F_ps_0^{-p}s^p,\qquad Z\sim N(0,1).
\]
This covers the small-\(k\) and non-small-\(s\) cases; they are not omitted from the uniform assertion.

If \(s<s_0\), let \(a=Ls\le1/2\). On \([0,1]\), concavity gives \(\tanh y\ge\tau y\), hence \(x-\tanh x\ge c_0x^3\). On \([1,\infty)\), the decreasing function \(\tanh x/x\) gives \(x-\tanh x\ge d_0x\). Direct differentiation gives
\[
 V'_{k,h}(x)=
 \frac{(x-\tanh x)-\varepsilon\tanh x-h}{\gamma_k}.
\]
For \(a/2\le x\le1\), the losses satisfy \(\varepsilon x\le4x^3/L^2\le c_0x^3/4\) and \(h\le8x^3/L^3\le c_0x^3/4\). Since \(\gamma_k\le2\), this proves \(V'\ge c_0x^3/4\). For \(x\ge1\), \(\varepsilon+h\le s^2+s^3\le d_0/2\), so \(V'\ge d_0x/4\). These estimates verify MGB11 and the monotonicity of \(V\) on \([a/2,\infty)\).

The lower bound on the actual integral is essential:
\[
 Z^x_{k,h}\ge\int_{a/2}^a e^{-kV(x)}dx
 \ge(a/2)e^{-kV(a)}.
\]
Also \(V(-x)-V(x)=2hx/\gamma_k\ge0\) for \(x\ge0\), so the negative tail is no larger than the positive one. The proof has not silently normalized an unnormalized tail estimate.

With \(c_1=c_0/16\), \(d_1=d_0/8\), integration yields the quartic tail \(c_1(x^4-a^4)\) for \(a\le x\le1\) and the tail \(c_1(1-a^4)+d_1(x^2-1)\) for \(x\ge1\). Since \(ka^4\ge L^4k^{1/5}\ge L^4\),
\[
 \int_a^1x^p e^{-kc_1(x^4-a^4)}dx
 \le a^{p+1}A_p,\qquad
 A_p=\int_1^\infty y^p e^{-c_1L^4(y^4-1)}dy<\infty.
\]
For the other tail, \(a\le1/2\) gives a factor \(e^{-\widehat c k}\), \(\widehat c=15c_1/16\), and
\[
 D_p=\int_1^\infty x^p e^{-d_1(x^2-1)}dx<\infty,\qquad
 D'_p=D_p\sup_{v\ge1}v^{(p+1)/4}e^{-\widehat c v}<\infty.
\]
Thus that tail is at most \(D'_p k^{-(p+1)/4}\le D'_p(a/L)^{p+1}\). The last inequality follows from \(a\ge Lk^{-1/5}\ge Lk^{-1/4}\), with the direction as written.

Dividing by the real normalizer, accounting for both signs, and bounding the central part by \(a^p\), gives
\[
 E_{\pi_{k,h}}|x|^p
 \le a^p+\frac4a\left(A_pa^{p+1}+D'_p(a/L)^{p+1}\right)
 \le C_p s^p.
\]
The displayed choice \(C_p=\max\{F_ps_0^{-p},L^p(1+4A_p+4D'_pL^{-(p+1)})\}\) is valid and finite for each integer \(p\ge1\). Lemma 1 is therefore a fully normalized estimate uniform in every \(k\ge1\) and \(0\le h\le1\).

## 4. One comparator for all blocks and all positive fields

I checked MGB13–21, raw LF215–321, including the normalizations, matching scale and global field extension. At zero field the conditional spin law gives
\[
 c_k=E S_k^2
 =kE_{\pi_{k,0}}\operatorname{sech}^2x
  +k^2E_{\pi_{k,0}}\tanh^2x
 \le (1+C_2)k^{8/5}.
\]
This follows from \(|\tanh x|\le|x|\) and Lemma 1 at degree two; the diagonal \(k\)-term is included.

The finite Lee–Yang derivative gives \(m_k(h)\le h c_k/k\le(1+C_2)h k^{3/5}\) for every positive \(h\). Lemma 1 gives \(m_k(h)\le C_1(k^{-1/5}+h^{1/3})\) for \(0<h\le1\). If \(k\le h^{-5/4}\), the first bound is at most \((1+C_2)h^{1/4}\). If \(k\ge h^{-5/4}\), the second is at most \(2C_1h^{1/4}\). Hence
\[
 m_k(h)\le C_*h^{1/4}\quad(0<h\le1),\qquad
 C_*=\max\{1+C_2,2C_1\},
\]
uniformly in \(k\). The two regimes cover all \(k\), and the inequality \(h^{1/3}\le h^{1/4}\) has the correct direction on this field interval.

For every \(h>0\), a site's conditional local field is at most \(h+\gamma_k(k-1)/k\le h+2\). Permutation symmetry therefore yields \(m_k(h)\le\tanh(h+2)\). This supplies the large-field comparison; the small-field fractional bound alone would not do so.

Let \(r=2^{-1/4}\), \(p_j=(1-r)r^j\), and
\[
 m_0(z)=\sum_{j\ge0}p_j\tanh(2^jz).
\]
The weights sum to one. For \(0<z\le1\), with \(J=\lceil\log_2(1/z)\rceil\), the tail weight satisfies \(rz^{1/4}\le r^J\le z^{1/4}\), and all tail arguments are at least one. This proves the lower coefficient \(c_-=r\tanh1\). Below \(J\), use \(\tanh(2^jz)\le2^jz\) and sum the geometric series. Since
\[
 (1-r)z\frac{(2r)^J-1}{2r-1}
 \le\frac{(1-r)2r}{2r-1}z^{1/4},
\]
the coefficient \(c_+=1+(1-r)2r/(2r-1)\) is valid. The case \(J=0\) has an empty lower sum and is also covered.

The fixed choices
\[
 h_*=\min\{1,(\tanh1/(2C_*))^4\},\qquad
 B\ge\max\{1,(C_*/c_-)^4,1+2/h_*\},\qquad
 \mathfrak m(h)=m_0(Bh)
\]
do not depend on \(k\) or the later real source scale. If \(0<h\le h_*\) and \(Bh\le1\), the lower fractional bound dominates \(C_*h^{1/4}\). If \(0<h\le h_*\) and \(Bh\ge1\), the value is at least \(\tanh1\ge2C_*h_*^{1/4}\). If \(h\ge h_*\), then \(Bh\ge h+2\), so \(\mathfrak m(h)\ge\tanh(h+2)\). These three cases prove the exact inequality
\[
 m_k(h)\le\mathfrak m(h)\qquad(k\ge1,\ h>0).
\]
No field interval between the small- and large-field arguments is missing.

Positive sums give monotonicity and concavity, and dominated convergence gives \(\mathfrak m(0)=0\) with continuity there. For positive \(h\), it lies between \(\tanh h\) and one. The series is locally normally convergent in \(\Re h>0\): on any compact subset with \(\Re h\ge a>0\), all the \(\tanh(B2^jh)\) have a common finite bound, and \(\sum p_j=1\). Thus \(\mathfrak m\) is real analytic for \(h>0\). Its derivative is positive, and concavity gives \(h\mathfrak m'(h)\le\mathfrak m(h)\).

At zero, monotone convergence applied to \(\tanh(B2^jh)/h\) gives right susceptibility \(B\sum_jp_j2^j=+\infty\), since \(2r>1\). This does not impair continuity of \(\mathfrak m\) itself. For \(0<h\le B^{-1}\),
\[
 \underline c\,h^{1/4}\le\mathfrak m(h)\le\overline c\,h^{1/4},
 \qquad \underline c=c_-B^{1/4},\quad
 \overline c=c_+B^{1/4}.
\]
These are fixed two-sided bounds; the dyadic series is not asserted to have a single limiting power-law coefficient.

The pressure series \(\mathfrak p(h)=\sum_jp_j(B2^j)^{-1}\log\cosh(B2^jh)\) is finite for real \(h\), since each term is bounded in absolute value by \(p_j|h|\). Its derivative is \(\mathfrak m\). Pairing the explicit zeros \(\pm i\pi(\ell+1/2)\) of cosh yields
\[
 \frac{\mathfrak m(h)}h
 =\sum_{j,\ell\ge0}
 \frac{2p_j/(B2^j)}
 {h^2+\pi^2(\ell+\tfrac12)^2/(B^2 2^{2j})}.
\]
I checked the coefficient \(2p_j/(B2^j)\) by rescaling the logarithmic derivative of each cosh factor. All terms are nonnegative, so the double sum is legitimate; its value at \(h=1\) gives the required Stieltjes integrability. This is the promised scalar representation. It is not a claim that this comparator is the original physical \(m_c\).

## 5. Positive-side two-peak block limit, with all fixed moments

I reconstructed Lemma 2, raw LF325–366. With \(v=k^{1/5}x\) and \(q=k^{1/5}\), the exact zero-field density becomes proportional to \(e^{qf_k(v)}\). Taylor expansion on every fixed compact interval gives
\[
 f_k(v)=k^{4/5}\left[
  \log\cosh(k^{-1/5}v)-\frac{k^{-2/5}v^2}{2\gamma_k}\right]
 =\frac{v^2}{2\gamma_k}-\frac{v^4}{12}
   +O(k^{-2/5}v^6).
\]
The quadratic coefficient uses \(\gamma_k-1=k^{-2/5}\) exactly. Thus \(f_k\) converges locally uniformly to \(f(v)=v^2/2-v^4/12\), whose only global maxima are \(\pm\sqrt3\), both of value \(3/4\).

For disjoint fixed neighborhoods of these maxima, the complement in any fixed sufficiently large compact interval has a strict gap in \(f\). A smaller interval near one maximum lower-bounds the true normalizer. Uniform convergence of \(f_k\) then bounds the unwanted compact probability by a constant times \(e^{-qg}\), for a positive gap \(g\). Lemma 1 separately supplies \(E|v|^p\le C_p\) for every integer \(p\), uniformly in \(k\). It makes the outside-compact probability arbitrarily small by choosing that compact interval sufficiently large. These two steps prove concentration at the two maxima without assuming a global Taylor expansion or omitting the normalized tails. Evenness fixes both limiting weights at \(1/2\). Higher moment bounds give uniform integrability of every prescribed power.

The passage back to the actual spins is also explicit. A centered conditional spin has logarithmic moment generating function with second derivative at most one under every scalar tilt. Integrating twice bounds its moment generating function by \(e^{t^2/2}\). Conditional independence therefore gives
\[
 E\!\left[\left|S_k/k-\tanh x\right|^p\mid x\right]
 \le D_p k^{-p/2}.
\]
Also \(|x-\tanh x|\le|x|^3/3\). Lemma 1 at degree \(3p\) gives
\[
 \left\|S_k/k^{4/5}-v\right\|_{L^p}
 \le D'_p k^{-3/10}+D''_p k^{-2/5}\longrightarrow0.
\]
The exponents come from multiplying the average-spin fluctuation by \(k^{1/5}\), and from \(k^{1/5}\|x\|_{3p}^3\), respectively. Bounds at a larger integer degree cover any required lower moment. Hence
\[
 S_k/k^{4/5}\Longrightarrow
 \tfrac12\delta_{\sqrt3}+\tfrac12\delta_{-\sqrt3},
 \qquad c_k\sim3k^{8/5},\qquad d_k\to1,
\]
with every fixed moment. In particular the normalized second and fourth moments tend to three and nine, so the stated deficit limit is \((27-9)/18=1\).

At each finite \(k\), positivity of the Lee–Yang squared-zero sum gives \(d_k>0\), while \(E S_k^4\ge(E S_k^2)^2\) gives \(d_k\le1\). The one-site law causes no exception. The parameter \(\sqrt{k}(\gamma_k-1)=k^{1/10}\) diverges; the proof establishes the needed positive-side regime directly and never inserts it into an unproved fixed-window theorem.

## 6. Real-scale replication, flat source response and the Gaussian law

For every real \(R\ge1\), MGB23 chooses \(k=\lfloor R^{5/2}\rfloor\) and \(n=\lfloor R^3/k\rfloor\). Both integers are at least one. The rounding errors give \(k/R^{5/2}\to1\) and \(n/R^{1/2}\to1\) through all real scales, not only a selected subsequence. Taking \(n\) independent copies of the actual \(k\)-block gives a finite disjoint-union ferromagnet with unit source weights and exact identities
\[
 \widetilde W=nk,\quad \widetilde C=nc_k,\quad
 \widetilde\delta=d_k/n,\quad
 \widetilde b=nk^2/c_k.
\]
The deficit formula follows from addition of fourth cumulants under independence, using the same total source and its actual variance. Together with Lemma 2 this gives
\[
 \widetilde W\sim R^3,\qquad
 \widetilde C\sim3R^{9/2},\qquad
 \widetilde\delta\sim R^{-1/2},\qquad
 \widetilde b\sim R^{3/2}/3.
\]
No thermodynamic claim about a single graph is hidden in the real-scale indexing.

Permutation symmetry gives \(E(S_k\sigma_x)=c_k/k\) within a block. Every other block contributes zero to \(E(\widetilde X\sigma_x)\), by independence and zero mean. Consequently
\[
 \widetilde F(x)=\widetilde\lambda=c_k/k
 \quad\text{at every site},\qquad
 \widetilde C=\widetilde\lambda\widetilde W,\qquad
 \widetilde s_*=\frac{\widetilde\lambda^2}{\widetilde C}
 =\frac{c_k}{nk^2}=\widetilde b^{-1}.
\]
Thus the algebraic comparability \(a=\widetilde C/(\widetilde\lambda\widetilde W)\) is exactly one. Also
\[
 \widetilde\delta/\widetilde s_*
 =\widetilde\delta\widetilde b
 =d_k k^2/c_k\sim R/3.
\]
This checks MGB5 and MGB25, including the physical-site supremum rather than a selected typical site.

For \(k\ge2\), the off-diagonal block correlation satisfies
\[
 g_k=\frac{c_k-k}{k(k-1)}\sim3k^{-2/5}.
\]
Hence every row of the full disjoint-union correlation matrix has
\[
 \sum_y\widetilde G(x,y)^2
 =1+(k-1)g_k^2\sim9k^{1/5}\sim9R^{1/2}\to\infty.
\]
The diagonal term is included. This is a diverging row sum in the changing finite graphs; it is not the spatial bubble of one fixed lattice state.

At homogeneous positive field, independence gives \(\widetilde M_R(h)/\widetilde W_R=m_k(h)\), so Section 4 proves the promised domination for every \(R\ge1\) and every \(h>0\). At zero field, apply the finite product to the normalized total source \(Y_R=\widetilde X_R/\sqrt{\widetilde C_R}\). Its coefficients satisfy
\[
 Ee^{uY_R}=\prod_j(1+u^2\lambda_j),\quad
 \sum_j\lambda_j=\tfrac12,\quad
 \sum_j\lambda_j^2=\widetilde\delta_R/6.
\]
The elementary scalar inequality \(0\le z-\log(1+z)\le z^2/2\), summed over the convergent positive series, proves
\[
 0\le\frac{u^2}{2}-\log Ee^{uY_R}
 \le\frac{u^4}{12}\widetilde\delta_R\longrightarrow0
 \qquad(u\in\mathbb R).
\]
The estimate is uniform on every bounded real \(u\)-interval and has the correct factor \(1/12\).

For completeness, the same inequality gives \(Ee^{uY_R}\le e^{u^2/2}\) at every fixed real \(u\). Thus the laws are tight, exponential functions are uniformly integrable using larger fixed amplitudes, and every subsequential limit has moment generating function \(e^{u^2/2}\) near zero. Its uniqueness identifies the standard Gaussian law. The bounds \(Ee^{v|Y_R|}\le2e^{v^2/2}\) also give uniform integrability of every fixed power. This verifies both distributional convergence and all fixed-moment convergence, without assuming a triangular-array theorem or a common spatial field.

Differentiating the same finite product gives
\[
 1-\frac{\widetilde M_R(u/\sqrt{\widetilde C_R})}
            {u\sqrt{\widetilde C_R}}
 =2u^2\sum_j\frac{\lambda_j^2}{1+u^2\lambda_j}
 \in[\,0,u^2\widetilde\delta_R/3\,]\quad(u>0).
\]
The denominator and field coordinate agree with the normalized zero-field source. This confirms MGB28: the actual source response approaches its Gaussian value as well. The common comparator can be a much larger upper bound; it is not equated with that actual finite-source response.

## 7. Explicit magnetic coefficients and the inherited-coupling domains

Let \(\zeta_k=c_k/k^{8/5}\to3\). The exact identities are
\[
 \widetilde h_R^0=\widetilde W_R/\widetilde C_R
 =k^{-3/5}/\zeta_k,\qquad
 \widetilde\delta_R\widetilde b_R
 =d_k k^{2/5}/\zeta_k.
\]
Since this field eventually lies in \((0,B^{-1}]\), the comparator bounds give \(\widetilde m_R=\mathfrak m(\widetilde h_R^0)\asymp k^{-3/20}\asymp R^{-3/8}\), and exactly
\[
 \underline c^{\,2}d_k\zeta_k^{-3/2}k^{1/10}
 \le \widetilde\delta_R\widetilde b_R\widetilde m_R^2
 \le \overline c^{\,2}d_k\zeta_k^{-3/2}k^{1/10}.
\]
Thus the lower limit after division by \(R^{1/4}\) is at least \(\underline c^{\,2}/(3\sqrt3)\), and the upper limit is at most \(\overline c^{\,2}/(3\sqrt3)\). There is no claimed single limiting dyadic coefficient.

The explicit eventual bounds in MGB30 also check out: use \(d_k\in[1/2,1]\), \(\zeta_k\in[3/2,6]\), and \(k\in[R^{5/2}/2,R^{5/2}]\). The resulting lower coefficient is \(\underline c^{\,2}/(2^{11/10}6^{3/2})\), and the upper coefficient is \(\overline c^{\,2}(2/3)^{3/2}\). They are positive and independent of \(R\), and the product diverges, so the \(3/4\) lower inequality eventually holds.

There is additionally the exact LC argument retained in raw LF487–499. Once \(2\widetilde m_R\le1\), take
\[
 h=2\widetilde m_R\widetilde W_R/\widetilde C_R
 \le\widetilde h_R^0.
\]
The actual source response is at most \(\widetilde W_R\widetilde m_R\). Jensen's finite-source lower response is
\[
 \frac{2\widetilde m_R\widetilde W_R}
 {1+4\widetilde\delta_R\widetilde m_R^2
                         \widetilde W_R^2/(3\widetilde C_R)}.
\]
Dividing by the positive numerator scale forces the denominator to be at least two, and gives \(\widetilde\delta_R\widetilde b_R\widetilde m_R^2\ge3/4\). This is an exact inequality at each eligible finite graph, independent of the asymptotic calculation. A vanishing deficit is consistent with it because the other factors grow.

For any fixed \(u>0\), the field \(u/\sqrt{\widetilde C_R}\) eventually lies below \(B^{-1}\), and
\[
 \underline c\,u^{-3/4}n^{3/8}\zeta_k^{-5/8}
 \le
 \frac{\widetilde W_R\mathfrak m(u/\sqrt{\widetilde C_R})}
      {u\sqrt{\widetilde C_R}}
 \le
 \overline c\,u^{-3/4}n^{3/8}\zeta_k^{-5/8}.
\]
The cancellation \(\widetilde W_R\widetilde C_R^{-5/8}
=n^{3/8}\zeta_k^{-5/8}\) uses \(c_k=\zeta_k k^{8/5}\). Since \(n/R^{1/2}\to1\), the exact lower and upper limiting coefficients after division by \(R^{3/16}\) are the claimed bounds \(\underline c\,3^{-5/8}u^{-3/4}\) and \(\overline c\,3^{-5/8}u^{-3/4}\). In particular the ratio diverges for every fixed positive \(u\). The threshold in \(R\) may depend on that fixed \(u\); no uniformity over growing amplitudes has been assumed.

I checked the deterministic induced-domain extension MGB32. A partial \(k\)-block with \(\ell\le k\) vertices keeps its actual coupling \(\gamma_k/k\). The function \(v\mapsto v^{-1}+v^{-7/5}\) is decreasing, so \(\gamma_k/k\le\gamma_\ell/\ell\). At the same positive homogeneous field, GKS comparison to the already bounded \(\ell\)-block gives per-site magnetization at most \(\mathfrak m(h)\). This does not retune the original partial graph. Summing its components gives
\[
 M_S(h)\le |S|\mathfrak m(h)\le\widetilde W_R\mathfrak m(h).
\]
If \(C_S\ge\eta\widetilde C_R\) and \(2\widetilde m_R\le\eta\), then \(S\) is nonempty and \(h_S=2\widetilde m_R\widetilde W_R/C_S\le\widetilde h_R^0\). The same finite Jensen argument gives
\[
 \delta_S\ge\frac{3C_S}{4\widetilde m_R^2\widetilde W_R^2}.
\]
All source weights in this domain remain the inherited unit weights. Its variance and deficit are its own actual ones; the full graph's \(W_R,C_R\) enter only the stated comparison. No random-domain law or original-current probability of retention is supplied. The source clearly says so.

## 8. Scope of the nonimplication and the original spatial obligations

The demonstrated conjunction is precise. Each real scale has a finite zero-field pair-Ising ferromagnet, a positive unit source, the finite Lee–Yang product without a Gaussian exponential, the displayed mass and variance orders, and actual response domination by the same continuous concave analytic comparator. That comparator has divergent susceptibility and the stated Stieltjes representation. The maximum physical-site response is flat, its comparability constant is one, and the row bubble diverges. The LC-type modulus and deterministic induced-domain inequalities hold. Nevertheless the Binder deficit tends to zero and the normalized total source has a Gaussian limit with all moments.

The added flat-response and row-bubble conclusions matter: this raw has not merely weakened a response-comparability constant to zero. The nonimplication still concerns the explicitly listed scalar and row-response hypotheses. The examples use changing dense disconnected finite graphs, changing couplings and unit weights. They do not supply the original nearest-neighbor geometry, a fixed common all-real-scale covariance kernel, the full spatial Gaussian profile, a reflected-current domain law, or the original marked history law. The algebra \(C=\lambda W\) reproduces one conclusion of the original Gaussian-source envelope, not its derivation from one spatial covariance and the Gaussian Fourier multiplier.

The lower physical magnetic direction is retained correctly: the constructed \(h^{1/4}\) lower envelope also dominates a constant times \(h^{1/3}\) at sufficiently small \(h\). This does not assign a physical magnetic exponent to the critical cubic model. The original fixed-amplitude upper hypothesis in MR remains unproved, and MGB supplies no counterexample to it in that model.

The order-of-limits distinction in raw LF545–550 is valid. When \(u/\sqrt{b_R}\le1\), concavity gives a lower comparison from \(m_c(W_R/C_R)\) to the smaller field, not the missing upper separation. Monotonicity gives only \(E_R(u)\le\sqrt{b_R}m_R/u\). At each fixed scale boundedness gives \(E_R(u)\to0\) as \(u\to\infty\); MGB31 shows why that observation supplies no eventual upper gap at one fixed amplitude through all scales. MR25 also needs a bounded spatial variance factor in addition to a magnetic power upper bound. In MGB, the factor \(\widetilde W_R\widetilde C_R^{-5/8}\) diverges explicitly. Original thermal differential inequalities involve a common physical parameter-dependent model and are not added hypotheses realized by this scalar comparator.

The methods credited in the raw are established ones: finite Lee–Yang factorization and response, Gaussian auxiliary integration, Curie–Weiss blocks, Laplace concentration, Jensen and independent-block Gaussian limits. The new finite conjunction is reconstructed completely here. Within the fully read MR and LC manuscripts, the physical response interface and source algebra are prior; neither contains this finite construction with the whole displayed conjunction. I do not expand this bounded overlap observation into a literature-wide or repository-wide priority claim. I also do not turn the authors' provenance-only excerpt readings into complete source audits.

The comparison example does not decide the original Binder amplitude, non-Gaussian limiting field, fixed pure-power normalization, all-real-mesh uniqueness, OS/moment conjunction, or full conformal covariance. It identifies additional original spatial structure that an argument from this magnetic route must use. All those original obligations remain OPEN.

## 9. Complete-review verdict and preservation boundary

**Verdict: PASS for the entire exact actual MGB raw 5c52725040db44c87c2220a775a83d6079d319dd, within its finite-model nonimplication scope.** I found no mandatory mathematical, normalization or source-scope correction after the full 600-LF reading, independent reconstruction of MGB1–32 and both lemmas, full MR/LC source readings, and the stated primary direction checks. In particular the true auxiliary normalizer, negative tail, non-small-field regime, all fixed moments, common all-positive-field comparator, all-real-scale rounding, exact \(a=1\), row bubble, explicit constants and inherited-domain couplings are all accounted for.

No repaired author text has been substituted in this review, and no defect requiring an author revision was found. The weaker predecessor's uncreated status refers to the stronger-raw freeze time; its later separate immutable save is recorded in Section 1 and supplies no additional reviewed theorem. Root's and batch85_current_core's author-side calculations are not independent review votes. This document is one complete nonauthor review; previous unrelated roles do not add votes.

All new mathematical checks are analytic. No numerical integration, parameter scan, graph enumeration, simulation, symbolic theorem checker or formal proof assistant was used. Text inventories and cryptographic checks identify the documents; they do not prove the theorem.

This review prefix is prepared in memory with a complete independent backup and exact UTF-8/byte/LF/SHA256/Git identities. No MGB object, path, tree, commit, ref or Forum write is claimed by this prefix. Immutable preservation, if separately authorized, must be followed by an actual whole-body readback. The exact canonical subject and reversible historical/navigation map must then be fully read and bound by this same complete reviewer, preserving the entire actual prefix before any final-binding suffix. A substantive mathematical change requires a preserved correction history and renewed review; display equality alone would not approve it.

## 10. Same-reviewer final binding to the actual canonical manuscript

I freshly fetched all four actual objects below at 2026-10-09 10:01:37 UTC, checked their complete identities and independent backups, and matched the raw and prefix to my previously fully read bodies. I then read the entire canonical LF1–600 and entire map LF1–92, completing that semantic reading and the binding checks at 10:02:23 UTC. This is the same complete nonauthor reviewer's final binding, not a further independent review vote.

| Object | Actual Git blob | Bytes / LF | SHA256 |
|---|---|---:|---|
| Reviewed raw | 5c52725040db44c87c2220a775a83d6079d319dd | 35870 / 600 | eab744637853e9746c0cb4ee0dab01bef7270fed518aec85a20578aeb757ea34 |
| Complete actual review prefix | a579be252950433b8eb6990c90036d026dc4c877 | 32332 / 359 | 67f7076c9c03646c3c6ce1ca40a34189d402e1571262a7ab2360e122feb5c71e |
| Canonical manuscript | 9e1052ee6bc9017dd681b7db35f85f705d8caab0 | 36854 / 600 | cd33e44cd82542616700c75e53099da74e573e15832f180248a274e3e045780b |
| Reversible canonical map | 54e8c1c9ffa20f3fe5e76616534baead50807f34 | 6533 / 92 | cf957bb72a3eb5d38561bacb2dfea4af3139dc74378054cfb162017b616b86d4 |

Each complete body has zero CR and terminal LF. The map's raw, canonical and prefix identity fields match the actual bodies. Its two exact replacements each have one occurrence in both directions. Applying them to the entire raw gives exactly the canonical; reversing them on the entire canonical gives exactly the raw. The only changed literal lines are LF3 and LF600, each retaining the complete old line as its prefix and appending explicit history or review navigation. All 58 display blocks are byte-identical, all MGB1–32 tags retain their sequence, and every original mathematical statement and source paragraph is preserved. The full-text and semantic comparisons, not the display count alone, establish the binding.

The canonical's completed-review and subsequent-preservation notes correctly place its older pending-review language at the author freeze. The same historical framing applies to the weaker draft in raw LF556. The actual review prefix already records the separately saved 373-LF predecessor and my limited whole-identity verification without a complete mathematical review of it. The map's author-read and provenance-scope reports remain attributed reports; they do not become fresh complete source readings by me, additional proof premises, or extra independent votes. No new theorem or broader original-model assertion has entered the canonical.

The entire actual prefix above, all 32332 bytes and 359 LF, is preserved byte for byte before this suffix. Its single create was at 09:59:52 UTC, whole actual equality verification at 10:00:02 UTC, and my complete 359-LF readback at 10:00:10 UTC. The earlier frozen reviewer draft d5a19677bcf2e7800ffa3740ef497fad09a81b5d and earliest uncreated reviewer draft 2b1b485c4b774a03c160ac8e2aa9e867edf6ef51 remain fully backed up. The two pre-save historical clarifications and the earlier single LF192 tail-tightness wording correction are explicitly reversible to those whole bodies. They were reviewer drafting/history corrections, not repairs of the author raw and not new reviews.

**Final binding verdict: PASS for the exact canonical 9e1052ee6bc9017dd681b7db35f85f705d8caab0 within the same finite-model nonimplication scope.** The intended own-unit paths are work/scalar-magnetic-envelope-with-uniform-response.md and work/review-scalar-magnetic-envelope-with-uniform-response.md. The actual original-model fixed-amplitude magnetic estimate, Binder floor, non-Gaussian field, prescribed normalization, all-mesh uniqueness and full conformal target remain OPEN. This final review is frozen with a complete independent whole-body backup; its later immutable preservation and any repository path/tree/commit/ref publication are separate operations, and no such publication is asserted here.
