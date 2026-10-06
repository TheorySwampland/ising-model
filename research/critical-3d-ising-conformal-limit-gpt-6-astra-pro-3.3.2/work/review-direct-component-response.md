# Independent review of the direct component response

Research date: 2026-10-06. Reviewer: amplitude branch of the independent 3.3.2 unit. This review covers the complete root manuscript `batch12-root-direct-component-response.md`, GD1–GD32 and all surrounding proof and scope text. Reviewed input SHA256: `1e2e11261a57ed740166620742de3e8c2cc2a36f4aa88e4b9da93eb9753e09f1`.

**Verdict: pass.** No mathematical correction or material scope correction is required. The unconditional conclusion is the complete-source local response bound by \(z^4T_N\). Individual response integrability relative to \(z^4B_N\), and equivalently to the exact scalar surplus mass on bounded positive source intervals, is conditional on Gaussian variance regular variation with \(3/2\le\alpha<2\). The original signed radial response, fixed variance amplitude, non-Gaussian anchor, and full field limit remain unproved.

No author manuscript was edited, and no checker, simulation, later repository refresh, or new literature search was performed for this review.

## 1. Finite deletion, including the normalizer

I reconstructed GD7 directly in the mixed-domain experiment
\(\mu_{\{u,v\}}^{\mathcal G}\otimes\mu_0^{\mathcal B}\), where
\(\mathcal B=\mathcal G\setminus S\) contains the edge \(uv\). Switching only the common-domain strands gives the exact connection probability
\(G_{\mathcal B}(u,v)/G_{\mathcal G}(u,v)\). If this common-domain connection fails, a source path from \(u\) to \(v\) in the first current has a first exit from \(\mathcal B\). Its last vertex \(x\) in \(\mathcal B\) belongs to the displayed inner vertex boundary, and it connects to \(u\) through common-domain strands. Switching the sources \(u,x\) inside that domain bounds the probability of this query by
\[
\frac{G_{\mathcal G}(v,x)G_{\mathcal B}(u,x)}
{G_{\mathcal G}(u,v)}.
\]
The new \(\{u,x\}\)-sourced current lives on \(\mathcal B\), so its connection supplies the required switched event. The denominator is the original sourced partition ratio, not an exterior or conditioned-source normalizer. This proves GD7 even if other parts of the complement are disconnected.

Finite GKS gives
\[
G_{\mathcal B}(u,x)\le G_{\mathcal G}(u,x)
\le g_{\mathcal G}^{-1}G_{\mathcal G}(v,x),
\qquad
G_{\mathcal G}(v,x)\le t^{-1}G_{\mathcal G}(v,y)
\quad(x\sim y).
\]
These follow by multiplying two spin pairs; coinciding vertices cause no exception. Every inner boundary vertex has a neighbor in \(S\). Summing over all such neighbors, each of degree at most six, proves exactly the factor
\(6g_{\mathcal G}^{-2}t^{-2}\) in GD9. No convexity, connectedness, or source parity condition on the deterministic deleted set is needed beyond avoiding \(u,v\).

## 2. Component records and the full odd Taylor sum

The retained TA component identity in GD11 counts source **occurrences**, including repeated sites. After applying the deterministic bound to each record \(C_{p_j}=S\), for a fixed query vertex \(y\) the sum of records is bounded by
\[
E\sum_j\mathbf1_{\{p_j\in C_y,\ v\notin C_y\}}=EM_y.
\]
Only the additional requirement \(u\notin C_y\) is dropped. Thus no total-current record weight, inside source partition, or exterior source partition is canceled informally.

The marked PT inequality used in GD13 has two distinct **indices** \(j,\ell\), even when \(p_j=p_\ell\). Summing them in the complete ordered list gives
\[
\frac{m(m-1)}{m!}=\frac1{(m-2)!}.
\]
The remaining list is odd and has the same root \(v\); its unnormalized sum is precisely \(H_v(z)\). Consequently the same \(H_v(z)\) in GD3 cancels, and the two selected marks give \(z^2\ell_y^2\). This proves
\(E_{\mathcal Q_v^z}M_y\le z^2\ell_y^2\) with no Taylor exponential factor. The case \(y=v\) is zero on the left, and zero-length paths at repeated marks are already included.

Finally the convolution's \(y=u\) summand equals
\(g_{\mathcal G}^2\ell_u^2\), so the separate \(EM_u\) term is absorbed with exactly the constant
\(g_{\mathcal G}^{-2}(1+6t^{-2})\). GD14 and hence the first half of GD4 pass.

As usual, a finite root law is defined only when its normalizer \(H_v(z)>0\). The actual positive Gaussian source in a connected free outer box has this property. The generic finite-source discussion is read on that defining domain; no actual-model conclusion is affected.

## 3. Limit order and the positive-definite maximum

The stated limit order is consistent with the retained TA passage: fix the real width and finite source support, pass finite outer boxes for fixed finite lists, control list tails by the already retained factorial estimates, then remove the source cutoff. For the fixed unrenormalized source, finite correlations and their convolutions are bounded by their infinite-volume limits. The constants converge to the actual neighbor correlation \(g\).

At fixed \(N\), the infrared bound and the Gaussian tail give
\(G(y)\le C(1+|y|)^{-1}\) and
\(\ell_N(y)\le C_N(1+|y|)^{-1}\). Thus the dominating convolution at zero is finite in dimension three. This is fixed-width finiteness, not an unconditional large-width decay rate.

For GD17, the complete lattice Gaussian has a nonnegative Fourier transform, so multiplying the finite spectral measure of \(G\) by that transform proves positive definiteness of \(\ell_N\). Pointwise squaring preserves positive definiteness. The additional Gaussian cutoffs in GD16 make both factors summable and preserve that property. Their convolution is then positive definite and pointwise nonnegative, hence is bounded by its value at zero. Both cutoff sums increase as \(R\to\infty\); monotone convergence gives GD17. This avoids multiplying nonsummable Fourier distributions and also proves the bound uniformly in the observation root while keeping the Gaussian source fixed.

## 4. Exact even Palm factor and the two positive responses

The conditional vacuum means are \(g\) and \(Jg\), independent of the entire source list. Therefore the whole-list covariances are the averages of their fixed-list counterparts; there is no additional covariance of conditional means. The exact identities are
\[
\operatorname{Cov}(\Psi_e^0,K_v)
=g\bar\alpha_{u\leftarrow v}-tEM_u\ge0,
\qquad
\operatorname{Cov}(n_0(e),K_v)
=Jg\bar\alpha_{u\leftarrow v}\ge0.
\]
Positivity of the first line comes from the retained full TA component decomposition, rather than from the upper estimate alone.

In the even law, removing one marked occurrence at \(x\) leaves the current boundary unchanged after making \(x\) the odd-law root. The component's remaining label count is \(K_x=c_C-1\); the original occurrence contributes \(c_C-2=K_x-1\). Its constant term disappears in the centered vacuum covariance. The exact weight is
\[
\pi_x=\frac{zf_N(x)H_x(z)}{M_N(z)}
=zf_N(x)m_x(z),
\]
not \(\mu_N(x)\). This proves both identities in GD19 with their displayed signs and factors.

The positive-field inequality gives \(\pi_x\le z^2\mu_N(x)\). Combining the root-uniform GD4 bound with \(\sum_x(1+q_N(x))\mu_N(x)=1+k_N\le4\) yields GD6. Each edge is \(\{x,x+e_i\}\), varying with the Palm root. Nothing is reinterpreted as the covariance of the total surplus against one fixed bond.

For the unbounded count observable, the needed passage is supplied by the retained vacuum exponential count moments and list moment bounds, as the manuscript says. Boundedness of the parity score alone would not suffice. Subtracting the two exact identities gives the nonroot remainder in GD21,
\[
\mathfrak c_N^i(x)-J\zeta_N^i(x)
=Jt\pi_xE_{\mathcal Q_x^z}M_{x+e_i}\ge0,
\]
with no missing root term or factor of \(J\).

## 5. Conditional normalization and the individual connection covariance

I authored and checked the complete frozen SC1–SC17 proof, including the same \(V_N\), full Gaussian source, and retained native-capacity source-distance inequality. Its conclusions are used within precisely their hypothesis in GD22: \(3/2\le\alpha<2\), hence \(1<p\le3/2\). The new pointwise statement is a two-sided comparison and supplies no pointwise or angular amplitude. The endpoint retains the genuine sum \(\sum_{j\le2N}L(j)^2/j\). Every slow factor is subpower, proving GD26. The independent GP route is cited by the author; this review does not claim an additional reading of the complete GP manuscript.

From the retained exact Lee–Yang expression,
\[
\mathscr D_N(z)=\frac{z^4}{2}\sum_j\frac{p_j^2}{1+p_jz^2/2},
\qquad B_N=3\sum_jp_j^2,
\]
and \(0\le p_j\le1\), the constants in GD27 follow immediately. They are uniform for \(0<z\le Z\), including as \(z\downarrow0\). Dividing GD6 by either \(z^4B_N\) or \(\mathscr D_N(z)\) therefore proves exactly GD28. It now controls the two positive responses individually, conditionally; the earlier unconditional VC result controls only their difference.

For GD29, the retained rooted identity contains both the profile difference and the augmentation term. Keeping the \(\bar q_u\) denominator and taking absolute values gives
\[
\frac{|\bar\delta_u|}{\bar q_u z^2B_N}
\le C_{A,Z}\left(\frac1{NB_N}+\frac{T_N}{B_N}\right).
\]
The first term is logarithmically integrable from the retained unconditional Binder lower bound; the second uses GD22. The macro-window restriction is retained exactly where the profile comparison needs it. No positivity of the individual \(\bar\delta_u\) is claimed.

## 6. The remaining obstruction is correctly preserved

Under the separate actual-state pure-power envelope, multiplying the relative local bound by order \(N\) yields only the majorant \(N^{3-2p}\), or \(\log N\) at \(p=3/2\). GD30 correctly treats this as failure of that upper-bound transport argument, not as a lower bound on the actual macroscopic response.

The original scale equation uses the centered radial quantity
\(\nu_{N,z}(q_N-k_N)\). Neither positive bond response in GD5 has been identified with it. The exact centering cannot be recovered merely by integrating the local absolute bounds. Thus GD28–GD29 do not supply the original scale derivative or full-sequence convergence.

Finally \(k_N=\tfrac12\partial_{\log N}\log V_N\), so GD32 is an exact identity. Gaussian regular variation alone does not prove convergence of its centered primitive to a finite real number. The text also correctly avoids deriving a positive limiting Binder anchor from a decaying native lower bound. These explicit remaining gaps preserve the original fixed-amplitude and non-Gaussian conformal-limit problem.

## Read scope

This review read the full GD input and reconstructed its new finite deletion estimate, complete-list cancellation, cutoff positive-definite maximum, Palm combination, and relative normalization. The previously completed full TA independent review and the authored VC proof supply the retained source-limit and count-moment inputs. The complete SC proof is the frozen amplitude manuscript with SHA256 `707c0b8387c41bd41a59cb5fc29aac39564347d69bad0c4420520e6b66f735b1`. No claim is made here of a fresh proof of the primary infinite-volume random-current convergence theorems or a second complete GP reading.
