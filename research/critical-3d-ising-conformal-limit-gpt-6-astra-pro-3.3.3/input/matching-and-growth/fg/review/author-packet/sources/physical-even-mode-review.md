# Nonparticipant review: physical even mode on a free chain

Research date: 2026-10-09. Unit: Ising 3.3.6.

**Verdict: PASS.** The complete finite-chain source identification, both leading asymptotic constants, the source-variance ratio, and the universal-constant obstruction are correct. No mathematical revision is required.

Reviewed artifact: [physical-even-mode-calibration.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/physical-even-mode-calibration.md). Canonical SHA256 after the author updated only the final review-status paragraph:

    8831558b282cbebf3a339511e27538a0ab5684cd4ef49a675d4a8fa30a86f751

The mathematical review was performed at the preceding SHA256:

    3550ab91871f43bad9444ee5eaad2098a389d14ec2a1dcadd1d715e988dd30a4

Reviewer: the energy-bridge contributor. This contributor did not derive, develop, or edit the chain calibration before receiving its completed artifact. The review reconstructed the proof from the two-replica spin law and the finite transfer matrix. Another contributor's development PASS, the finite-graph sweeps, and the concurrent tree-path representation were not used as evidence.

The complete [allocation-source manuscript](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md) was read. Its finite identities needed here were rederived below. The source snapshot has SHA256

    a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca

This review covers the complete chain manuscript and its required finite source identities. It is not a second review of the source theorem's separate infinite-lattice extension.

## Actual physical law and source

On the finite free path, the first spin together with all physical edge signs determines the spin field bijectively. The Boltzmann weight factors over edges. Thus the root is fair, the edge signs are independent with mean \(t=\tanh J\), and the two physical replicas are independent.

The overlap-edge signs \(\kappa_i=q_iq_{i+1}\) are products of their corresponding physical signs. Therefore they are independent with plus probability

\[
p=\frac{1+t^2}{2},
\]

and the overlap root is fair and independent of them. This is the original allocation law, rather than an alternative prior.

Fixing complete \(q\), substituting \(\tau_i=q_i\sigma_i\) into the original pair weight gives the conditional edge factor

\[
\exp\{J(1+\kappa_i)\sigma_i\sigma_{i+1}\}.
\]

The physical coupling is \(J\). Its within-color conditional coupling is \(2J\), with

\[
a=\tanh(2J)=\frac{2t}{1+t^2},\qquad pa=t.
\]

Across a color change it is zero. The two color domains are consequently independent free spin chains after complete allocation conditioning.

The original source variables are exactly

\[
P_N=\sum_{q_i=1}\sigma_i,\qquad
Q_N=\sum_{q_i=-1}\sigma_i.
\]

Their normalized conditional variances use the unchanged original \(C_N\), including diagonal source labels.

## Exact even-mode formula and normalization

For \(i<j\), the conditional spin correlation is \(a^{j-i}\) if all intervening overlap edges equal plus, and zero otherwise. When nonzero, exactly one color variance contains that pair. Every diagonal label belongs to exactly one color and contributes one. Hence

\[
\begin{aligned}
M_N=C_Nm_N
&=\mathbb E(P_N^2+Q_N^2\mid q)\\
&=N+2\sum_{\ell=1}^{N-1}a^\ell
\sum_{i=1}^{N-\ell}\prod_{k=i}^{i+\ell-1}I_k.
\end{aligned}
\]

This independently establishes (C6). Averaging and using \(pa=t\) yields

\[
\mathbb EM_N
=N+2\sum_{\ell=1}^{N-1}(N-\ell)t^\ell
=C_N.
\]

The same expression follows directly from the original correlation \(t^{|i-j|}\), and

\[
C_N=\chi N+O_t(1),\qquad
\chi=\frac{1+t}{1-t}.
\]

No physical two-point normalizer or repeated-label contribution is lost.

## Stationary moments and exact covariance

Extending the independent overlap edges beyond the right endpoint leaves the finite path law unchanged. The sequence \(B_i\) satisfies

\[
B_i=aI_i(1+B_{i+1}),
\]

with \(I_i\) independent of the full future \(B_{i+1}\). Let \(\mu=\mathbb EB_i\) and \(r=pa^2=2t^2/(1+t^2)\). Direct first and second moments give

\[
\mu=t(1+\mu)=\frac{t}{1-t},\qquad
\mathbb EB_i^2=\frac{r(1+2\mu)}{1-r}
=\frac{2t^2}{(1-t)^2}.
\]

Thus \(v:=\operatorname{Var}(B_i)=t^2/(1-t)^2\).

For \(h\ge1\), recursion gives

\[
B_i=A_{i,h}+C_{i,h}B_{i+h},\qquad
C_{i,h}=a^h\prod_{k=i}^{i+h-1}I_k.
\]

The pair \((A_{i,h},C_{i,h})\) is independent of \(B_{i+h}\). Therefore the additive prefix has zero covariance with \(B_{i+h}\), and

\[
\operatorname{Cov}(B_i,B_{i+h})
=\mathbb EC_{i,h}\operatorname{Var}(B_{i+h})
=t^h v.
\]

The adjacent \(B_i\)'s are not claimed independent. Summing this exact covariance yields

\[
\frac1N\operatorname{Var}\left(\sum_{i=1}^NB_i\right)
=v\left[1+2\sum_{h=1}^{N-1}(1-h/N)t^h\right]
\longrightarrow \frac{t^2(1+t)}{(1-t)^3}.
\]

## Boundary error and variance limit

Put \(S_N=N+2\sum_{i=1}^NB_i\) and \(R_N=S_N-M_N\). The right-endpoint truncation has the correct index, including \(i=N\):

\[
0\le R_N
\le2\sum_{i=1}^N\sum_{\ell>N-i}a^\ell
\le\frac{2a}{(1-a)^2}=:b_t.
\]

Since \(\operatorname{Var}(S_N)=O_t(N)\),

\[
\begin{aligned}
|\operatorname{Var}(M_N)-\operatorname{Var}(S_N)|
&\le \operatorname{Var}(R_N)
+2\sqrt{\operatorname{Var}(S_N)\operatorname{Var}(R_N)}\\
&\le b_t^2+2b_t\sqrt{\operatorname{Var}(S_N)}
=O_t(\sqrt N)=o_t(N).
\end{aligned}
\]

The manuscript correctly uses only this sufficient error; a bounded random boundary term alone does not give an \(O(1)\) variance error. Consequently,

\[
N\operatorname{Var}(m_N)
\longrightarrow
\frac{4t^2(1+t)}{(1-t)^3\chi^2}
=\frac{4t^2}{1-t^2}.
\]

All bounds concern fixed \(t<1\). No uniform boundary estimate as \(t\uparrow1\) is used.

## Original fourth cumulant

The transfer matrix and endpoint vector allocate half a site's field to each incident transfer factor, with the remaining half at a free endpoint. Thus \(v(h)^TT(h)^{N-1}v(h)\) is exactly the original free partition function with field \(hX_N\), also at \(N=1\).

At zero field the eigenvalues are \(e^J+e^{-J}\) and \(e^J-e^{-J}\), with ratio \(t<1\). They continue analytically near zero. The dominant boundary coefficient is nonzero there. On a small complex neighborhood the eigenvalue ratio is uniformly below one in modulus, and the boundary coefficient remains nonzero.

The resulting spectral decomposition proves

\[
\log Z_N(h)=(N-1)\log\lambda_+(h)+O_t(1),
\]

with the error and its first four derivatives uniformly bounded on a smaller neighborhood. For large \(N\) this follows from the geometric ratio. The finitely many remaining \(N\)'s permit a further common neighborhood restriction. Thus the proof differentiates an analytically controlled expansion, rather than a pointwise asymptotic.

Direct expansion of the displayed eigenvalue derivative gives

\[
\frac{d}{dh}\log\lambda_+(h)
=\frac{\sinh h}{\sqrt{\sinh^2h+e^{-4J}}}
=\chi h+\left(\frac{\chi}{6}-\frac{\chi^3}{2}\right)h^3+O_t(h^5).
\]

Hence

\[
(\log\lambda_+)''(0)=\chi,\qquad
(\log\lambda_+)^{(4)}(0)=\chi-3\chi^3,
\]

and

\[
\kappa_4(X_N)=N(\chi-3\chi^3)+O_t(1).
\]

Replacing \(N-1\) by \(N\) only changes a bounded term. The original deficit is \(-\kappa_4(X_N)/(2C_N^2)\); therefore

\[
N\delta_N
\longrightarrow
\frac{3\chi^2-1}{2\chi}
=\frac{1+4t+t^2}{1-t^2}.
\]

## Finite color identity and sharp-constant requirement

The needed source identity is independently valid in this finite path. Conditional color independence gives

\[
\mathbb E(f_Ng_N)
=\frac4{C_N^2}\mathbb E(P_N^2Q_N^2).
\]

Independent-replica expansion gives

\[
\mathbb E(P_N^2Q_N^2)
=\frac{\mathbb EX_N^4-C_N^2}{8},
\]

so \(\mathbb E(f_Ng_N)=1-\delta_N\). Both densities have mean one. The measure-preserving color interchange exchanges \(f_N,g_N\), making \(m_N\) even and \(d_N=(f_N-g_N)/2\) odd. It follows that

\[
\operatorname{Cov}(m_N,d_N)=0,\qquad
\delta_N=\mathbb Ed_N^2-\operatorname{Var}(m_N),
\]

and

\[
\operatorname{Var}(f_N)=\delta_N+2\operatorname{Var}(m_N).
\]

This proves all remaining limits in (C1), retaining the original physical normalization.

The limiting ratio is

\[
R(t)=1+\frac{8t^2}{1+4t+t^2},\qquad
R'(t)=\frac{16t(1+2t)}{(1+4t+t^2)^2}>0.
\]

Its supremum over \(t<1\) is \(7/3\), and

\[
R(t)-2=\frac{7t^2-4t-1}{1+4t+t^2}.
\]

The positive zero is \((2+\sqrt{11})/7\). For a universal \(K<7/3\), choose a fixed \(t<1\) with \(R(t)>K\), then a sufficiently large finite \(N\). The positive limit of \(N\delta_N\) ensures the normalized ratio is well defined for those \(N\), and convergence produces a finite counterexample to the proposed \(K\). The manuscript does not assert finite attainment of \(7/3\), or exchange the limits in \(N\) and \(t\).

## Scope and remaining problem

The family is an actual free induced cubic path with the actual pair-Ising allocation and a nonnegative uniform source. It therefore constrains a comparison quantified over every finite free ferromagnet, every positive coupling, and every nonnegative source.

The manuscript correctly distinguishes that conclusion from the remaining target:

* It establishes a necessary lower value for a putative universal constant, not an upper comparison with \(7/3\).
* The obstruction varies \(J\), then takes long paths. It is not a counterexample for the prescribed full critical cubic Gibbs state.
* The even variance and fourth deficit both decay like \(N^{-1}\) at fixed coupling; no macroscopic positive critical deficit follows.
* The graph omits surrounding cubic edges and uses the common chain smearing.
* This physical allocation variance is distinct from the separate current-component collision observable.

Every coefficient and limiting constant was reconstructed analytically. Existing development checks were not rerun. There are no unresolved mathematical review items.

