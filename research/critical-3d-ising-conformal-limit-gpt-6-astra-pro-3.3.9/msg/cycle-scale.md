# Cycle-scale branch handoff

Unit: Ising 3.3.9. Batch 08. Author: cycle_scale.
Read-only intake: 3b9e1c32f0f16780ef15d6362e03fcaba241851e.
No publication action was taken by this branch. Other units and predecessor files were not modified.

## Frozen manuscript

[cycle-scale.md](../work/cycle-scale.md), final author freeze:

- 28,744 bytes; 486 LF.
- SHA256: 1a41661b73582a2ee553d63866ea2264610aff17b232cea72b425776097511fb.
- Git blob: c2b96eafc86eca0f32854a6834abc84174f35ee7.
- No control byte below 32 other than LF and tab.

An earlier author freeze contained 25,936 bytes, 437 LF, SHA256 3971c6ecc780f521b817595d7395362d0bfc96a749d9af28fb1375999ec48ed0. Root had not begun full review and explicitly authorized adding the conditional-mean scale approximation. The final version adds CS14a, CS24a and CS24b and their scope clauses. The earlier identity is not the review target.

## Main conclusion and proof route

The preliminary cycle-space guess is true: in a component of cycle rank \(r\), \(G_H(x,y)\le\min(1,2^r\tau^{\|x-y\|_1})\), and its summed row is at most \(C_\tau(r+1)^3\). The proof is retained at CS34--CS35. That count is superseded by a source-weighted feedback-set compression.

For every feedback vertex set \(S\), the actual complement \(F=H\setminus S\) is a forest. Conditional on the actual \(\sigma_S\), all induced site fields are finite and real, with arbitrary signs. Along a tree path the conditional spin channel has coefficient
\[
\frac{\sinh(2J)}{\cosh(2b)+\cosh(2J)}\le\tanh J.
\]
This bounds conditional source variance by the free zero-field forest variance, and bounds the effect of one fixed boundary pin by a product of the same path parameters.

Each occurrence of a boundary spin on an incident edge is temporarily copied into a separate fixed leaf. Changing those leaves sequentially proves the exact Lipschitz envelope
\[
|\Delta_s E[M_w\mid\sigma_S]|\le2a_s,\qquad
a_s=w_s+\sum_{u\sim s,\ u\in F}t_{su}F_{F,w}(u).
\]
If \(g\) is the actual conditional mean and \(\ell=\sum_s a_s\sigma_s\), both \(\ell-g\) and \(\ell+g\) are increasing. FKG on the original marginal of \(S\) gives
\[
\operatorname{Var}(g)\le\operatorname{Var}(\ell).
\]
This proves CS2 at arbitrary real fields and CS3 at zero field. There is no claim about zero-field domination of arbitrary loopy mixed-field covariances.

In the original cubic embedding, forest correlations are at most \(k(x-y)=\tau^{\|x-y\|_1}\), with \(k\) summable, and
\[
a_s\le7(k*w)(s).
\]
The whole-space original source row is \(O_f(\chi_{\lceil N\rceil})\); CS21 credits and reconstructs the positive-block convolution/Cauchy--Schwarz argument supplied by multi_terminal. Thus
\[
q_{N,H}\le C_f\left(\chi_{\lceil N\rceil}^{-1}
+N^{-3}\sum_{s\in S}a_s\right).
\]
The sum retains genuine source locality. Its contribution from feedback vertices farther than \(\ell\) lattice steps from the source is at most \(C_fN^3\mathcal T_\tau(\ell)\), independent of the outer graph size.

Choose an arbitrary feedback set inside a fixed source-enclosing macroscopic window, and include every vertex outside that window in \(S\). This is legal because the complement is still a forest. The outside weighted contribution is exponentially small in \(N\). Picking one endpoint of each non-tree edge inside the window then gives CS5:
\[
q_{N,H}\le C_f\left(\chi_{\lceil N\rceil}^{-1}
+r(H[\Lambda_{\lceil LN\rceil}])/N^3
+\mathcal T_\tau(cN)\right).
\]
Therefore positive original variance retention requires order \(N^3\) independent cycles in the actual retained local graph, for every fixed window strictly enclosing the source. Distant source-free cycles cannot satisfy that requirement by inflating a global rank.

For component ranks at most \(r_*\), a separate quadratic-form estimate gives \(q\le C_f(1+r_*)/\chi\). In particular every graph covered by the uniform unicyclic overlap theorem has \(q\to0\), regardless of the number of graph components or attached trees. This makes the gap between the preceding finite overlap theorem and an original critical amplitude explicit.

## Conditional-mean approximation

The forest fluctuation satisfies \(E(M-g_0)^2\le V_F\), where \(g_0=E_H[M\mid\sigma_S]\) in the zero-field law. Conditional centered moment-generating functions lie between one and \(\exp(h^2V_F/2)\). At the original normalization this proves
\[
E|X-Y|^2\le C_f/\chi_n,\qquad
0\le\log Ee^{tX}-\log Ee^{tY}\le C_ft^2/\chi_n,
\]
\[
|Ee^{zX}-Ee^{zY}|
\le C_f|z|e^{(\operatorname{Re}z)^2}/\sqrt{\chi_n}.
\]
Here \(X=M/\sqrt{V_N}\), \(Y=g_0/\sqrt{V_N}\), and both expectations use the same original zero-field marginal on \(S\). The last estimate follows from the \(L^2\) residual, the integral difference formula, and Gaussian exponential envelopes for both \(X\) and its conditional expectation \(Y\). It is uniform over finite outer graphs and feedback sets.

This is an independent scale estimate for where the source fluctuation resides. The auxiliary observable \(Y\) is nonlinear and has no proved Lee--Yang property. It is not substituted for a physical linear magnetic source. The true-field susceptibility bound is CS31; the pressure bracket is not differentiated to manufacture a derivative comparison.

## What the result excludes and does not exclude

If the proved geometric bounds force \(q\to0\), the retained field in the original variance normalization converges to zero, with entire generating function tending locally uniformly to one. Its actual unnormalized fourth deficit divided by \(V_N^2\) is at most \(2q^2\), and its first zero in that normalization is at least \(\sqrt{2/q}\). These are statements about the retained graph, not upper bounds on the original \(K_N\).

Thus a forest-plus-subextensive-local-cycle deletion cannot directly supply a positive original amplitude through the new fourth-order transfer. Extensive local cycle rank is only necessary. The theorem does not produce a lower amplitude or prove that any dense-cycle deletion graph has one. It leaves many-terminal nonlinear response, cycle interaction and the full original conformal-limit target open.

## Actual reading and source boundary

1. Repository AGENTS, own ENTRY, input/problem and input/README were read completely. AGENTS2 was not read.
2. The complete CY manuscript was read, including its fixed-core theorem and limitation section. An initially truncated combined return was completed by separate CY tail and FS full reads. FS was read in full. FT's finite theorem, reconstruction, source comparison, original-state passage, patch lemma and real-field transfer were read with their proofs.
3. BS16--BS18 were reread with the source scope and the positive-plateau variance argument. Those already reviewed same-unit interfaces provide the susceptibility scale and fixed-ratio comparison; the new proof does not import a higher-order or current-event monotonicity.
4. The full baseline susceptibility-bound proof was read locally, with 9,816 bytes, 203 LF, SHA256 18169093d5c793dad813053b00d086067bb38678cd1e05fb77250462d26bf659, Git blob 0b0eccbf4a197ab8801bddc1fc620acc62e242dc. A subsequent complete plugin fetch/read at the actual batch intake head reported blob 4e52753101323f8d104c95965d2e9829aebdff97. The two read identities are not silently identified. Only the original critical susceptibility divergence already adopted in magnetic-scale (5) is needed; neither its quantitative lower exponent, its near-critical extension nor its bubble-limsup consequence is a new premise. The Duminil-Copin--Panis, MMS and infrared primary ancestry was not re-audited in this branch.
5. Root relayed a possible Ising 3.3.6 cycle-positive-charge manuscript. It was not read or adopted: the new conditional forest route had no dependency on it.
6. One targeted public search for a Simon--Lieb finite-boundary proof returned source pointers. No result from that search is adopted. The conditional tree route was chosen to keep the key mixed-field step self-contained.
7. The initial alternative proof of the whole-space row through an MMS cardinality rearrangement was not needed. CS21 uses the independently supplied multi_terminal positive-block convolution argument, reproduced fully and credited.

No numerical mathematical check, old checker rerun, critical-coupling enclosure, fit or simulation was used. A short uv-run metadata calculation recorded file identities and control bytes only.

## Review request and coordination

Root is assigning a designated nonauthor full review. The critical checkpoints are the leaf-copy telescoping with shared boundary labels, FKG on \(\ell\pm g\), arbitrary real fields, the \(a_s\) convolution envelope, the uniform whole-space row, and locality of the feedback-set choice when the outer graph is arbitrarily large. The conditional-pressure supplement must keep the same zero-field \(g_0\) marginal and distinguish it from the true \(h\)-dependent conditional mean.

This branch is separately assigned to review multi_terminal's frozen manuscript after root confirms its identity. That review will be written only to the designated review note; the author manuscript will not be edited by this branch.
