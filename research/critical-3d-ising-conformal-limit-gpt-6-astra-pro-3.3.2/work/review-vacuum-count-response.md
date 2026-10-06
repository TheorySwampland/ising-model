# Independent root review of the vacuum count response

Date: 2026-10-06. Reviewed author object: batch12-amplitude-vacuum-count-response.md, VC1–VC13 and all limiting arguments, SHA256 ab7e48bee0aee4ec8b102ca54d2a7dd5dd2142d5cb84aa5164f5de0439c661b6. The root read the complete initial short proof and all revised passages, reconstructed the factorial identity independently, and proposed the final relative-remainder corollary. The author then checked that corollary against the complete retained native capacity and weighted-radial proofs. This is an independent review of the author's finite identities and limiting argument, with the root's contribution to the final corollary identified.

**Verdict: pass.** The exact count response, whole-source and even Palm passages, weighted nonroot bound, and unconditional relative remainder are valid. Only the difference of the count and parity responses has the displayed Binder-normalized integrability.

## 1. The factorial substitution and its integrability condition

At fixed finite graph and fixed list, write \(Q=\mu_0\otimes\mu_T\), \(Q^+=\mu_{\{u,v\}}\otimes\mu_T\), \(e=\{u,v\}\), \(J=J_e>0\) and \(g=G(u,v)>0\). The coefficient identity
\(n_0(e)w(n_0)=Jw(n_0-1_e)\)
is exact. Removing one unit changes the first boundary from empty to \(\{u,v\}\). Conversely every such sourced current occurs once after adding a unit.

The remaining first current connects u and v in its own positive support. Thus adding a unit on e preserves its total connected-component partition with the second current. Any function of that partition and the fixed marks is unchanged. Summing nonnegative weights by Tonelli proves

\[
E_Q[n_0(e)F]=Jg\,E_{Q^+}F
\]

for \(F\ge0\), allowing infinite values. Applying this identity to \(|F|\) gives exactly the author's revised signed integrability condition. Mere integrability under Q without the count weight would not suffice. All finite marked counts used subsequently are bounded, so meet this condition automatically.

The partition ratio is g, not its inverse. Consequently \(E_Qn_0(e)=Jg\) and

\[
\operatorname{Cov}_Q(n_0(e),L_v^a)=Jg\,\alpha^a.
\]

Subtracting J times TA9 gives \(Jt\,EM_u^a\), with \(t=\tanh J\). The root checked the sign and the factor t. There is no deleted-domain term left in this difference. Nonnegative marks give both the count response and its difference from J times the parity response a nonnegative sign.

Conditioning on all other counts in the vacuum current fixes the parity of n(e). Its count mean is \(J\tanh J\) in the even sector and \(J\coth J\) in the odd sector. Thus \(n_0(e)-J\Psi_e^0\) is the exact conditional centered count fluctuation. This agrees with its unconditional zero mean and its nonzero marked-component covariance.

## 2. Whole-list normalizers and the Palm map

The vacuum current is independent of the entire odd list/sourced-current pair. Both conditional score means, Jg and g, are constant across lists. The full covariance therefore equals the average of the fixed-list covariances in VC4. This reasoning is specific to the vacuum observables and is not transferred to the connection indicator.

The marked nonroot bound comes from the retained two-selected-occurrence argument. The indices must be distinct, while their positions may coincide. Removing them leaves the exact root-v odd Taylor series, so H_v cancels before any rare-source estimate. Its marked form is

\[
E M_u^{|a|}\le z^2(G(|a|f))_u(Gf)_u.
\]

The unweighted specialization gives \(EM_u\le z^2\ell_u^2\). This estimate is valid for a single queried point and needs no window-boundary factor.

In the even ensemble, selecting and removing one occurrence at x has Palm mass \(zf_xm_x\). The current boundary stays unchanged, and the remaining rooted count equals the original component count minus one. The observable n(e_x) is unaffected by this removal. Its mean is Jg in both ensembles. The covariance subtraction therefore passes through exactly, as does the parity score's subtraction.

This verifies

\[
\mathfrak c^i(x)=Jg\,\pi_x\bar\alpha_{x+e_i\leftarrow x},\qquad
\mathfrak c^i(x)-J\zeta^i(x)
=Jt\,\pi_xE_{\mathcal Q_x}M_{x+e_i}\ge0.
\]

Here the selected edge varies with x. These are not covariances of the global surplus with one fixed edge.

## 3. Weighted bounds and the actual Binder denominator

For the native Gaussian source, the retained all-lattice convolution estimate gives
\(\sup_u\ell_u^2\le C\chi_N/N^3\).
The Palm bound \(\pi_x\le z^2\mu_N(x)\) and \(\mu_N(1+q_N)=1+k_N\le4\) yield

\[
\|\mathfrak c^i-J\zeta^i\|_{1+q_N}
\le Cz^4\frac{\chi_N}{N^3}
\le Cz^4N^{-1}.
\]

All constants are uniform in the root location and on the displayed bounded positive z interval. The weighted norm has retained the complete label-position measure and does not use a macroscopic-root truncation.

The original proposed last paragraph only recorded this absolute integrability. The root observed that the previously proved actual-model lower bound already permits the stronger relative conclusion. The author independently reread its two component proofs and recorded their exact hashes and real-width normalization. With
\(L_B(N)=N^{3/4}\log(2+N)B_N\to\infty\),

\[
\frac1{NB_N}
=\frac{N^{-1/4}\log(2+N)}{L_B(N)}
=o(N^{-1/4}\log(2+N)).
\]

The denominator L_B is eventually at least one. The final majorant is integrable against \(dN/N\), since it is \(O((1+t)e^{-t/4})\) in \(t=\log N\). No lower bound on the limiting Binder value is assumed.

The retained Lee–Yang scalar representation has
\(B_N=3\sum_jp_j^2\), \(\sum_jp_j\le1\), and

\[
D_N(z)=\frac{z^4}{2}\sum_j
\frac{p_j^2}{1+p_jz^2/2}.
\]

Since each \(p_j\le1\),

\[
\frac{z^4B_N}{6(1+z^2/2)}
\le D_N(z)\le\frac{z^4B_N}{6}.
\]

The coefficient six and the lower-bound direction both check. For \(0<z\le Z\), this transfers the same integrable bound to the actual surplus-mass normalization, uniformly even as z tends to zero. The argument makes no small-z asymptotic substitution.

VC12–VC13 therefore close the relative difference of the two response measures unconditionally. The window error for either response separately is a different quantity; its ratio to B is not bounded by this difference calculation.

## 4. Unbounded counts in the critical passage

The one-edge exponential identity is a ratio of vacuum current partition functions with that edge's coupling multiplied by \(e^s\). The corresponding finite spin ratio obeys

\[
E e^{s n_0(e)}
=\left\langle e^{J(e^s-1)\sigma_u\sigma_v}\right\rangle
\le e^{J(e^s-1)}.
\]

It is uniform in the outer free volume and in the source-list law, which is independent of the vacuum current. Every fixed positive count moment is bounded. This is stronger than a first-moment estimate and supplies uniform integrability after local current convergence.

At a fixed finite list the rooted component counts are bounded. Finite marked-component localization, then the single-edge moment bound, pass the count-covariance identity. For the full odd law, a marked count on a finite spatial support is at most a constant times m; its product with n(e) has a bounded second moment because vacuum count and list length are independent. For the even surplus use m squared and the fourth list-length moment. This controls the Taylor tail.

For a polynomial spatial mark, split into a fixed finite region and its complement. The total marked-list count, or m times that count for the surplus, bounds the tail independently of currents. Its expectation is controlled by the already explicit weighted Gaussian pairing budgets and tends to zero under the fixed-N source cutoff. Multiplication by n(e) costs its bounded independent mean. These facts justify the specified order: finite list current limit, Taylor limit, spatial source limit, then width asymptotics.

No source-count limit growing together with the outer box is assumed. The derivative in VC10 holds only with the second colour and the list weights held fixed. The common physical temperature derivative would contain additional terms and is not represented by VC10.

## 5. Remaining native equation

This supplement gives interchangeable count and parity descriptions modulo a Binder-normalized integrable remainder. It does not identify their common part with the endpoint surplus measure \(\nu_{N,z}\), nor with its signed radial moment. The native law equation still requires control of

\[
\partial_{\log N}\log M_N(z)=-\nu_{N,z}(q_N-k_N).
\]

The fixed amplitude has the separate centered k primitive. Neither convergence assertion, a persistent non-Gaussian anchor, nor the conformal-limit claim is proved by VC1–VC13. The written proof and this review retain those limits.

