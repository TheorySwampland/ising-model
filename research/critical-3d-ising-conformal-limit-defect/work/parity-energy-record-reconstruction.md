# A physical energy record for source reconstruction

Research date: 2026-10-08. The original positive four-source lift can be reconstructed exactly throughout its prescribed cooling interval by adding one global energy statistic to complete parity and using a single conditional kernel from the critical vacuum. The record uses \(O(\log R)\) bits. A quantized version gives explicit uniform reconstruction and Fisher bounds.

That logarithmic information order is necessary within this class of decoders. A new conditional anti-concentration estimate shows that any deterministic additional record giving vanishing reconstruction error through its critical conditional kernel must retain at least \((1/2-o(1))\log R-O(1)\) nats of conditional information about the energy. Acquiring a suitable record by adaptive queries of uniformly bounded physical support has a different cost: order \(R^3\) queries are necessary and sufficient. The lower bound covers deterministic policies with data-dependent stopping; its precise statements distinguish the full transcript from its compression.

All logarithms are natural. Divide an entropy in nats by \(\log2\) to obtain bits. Every result retains the original profiles, their independent source sums, normalization, window, staircase endpoint, and positive source law.

## Original family and deterministic record

Fix a sufficiently large \(R\). Let \(W_R\) be the unchanged physical collar and \(s_R\) the unchanged scale-dependent endpoint from [the original cooling theorem](fourth-monotone-response.md#a-deterministic-vanishing-weakening). Write \(n=|W_R|>0\), put \(Y_e^{(j)}=\sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)}\), and use the physical cooling coordinate

\[
J_u=\beta_c-u\mathbf1_{W_R},\qquad
0\le u\le s_R\le\beta_c/2,\qquad
E=\sum_{e\in W_R}\sum_{j=1}^4Y_e^{(j)},\qquad |E|\le4n.
\tag{1}
\]

The accepted [source family](parity-source-information-transfer.md#original-source-family) is

\[
\begin{gathered}
\mathbb V_u=\mu_{J_u}^{\otimes4},\qquad
p_x=\prod_{j=1}^4\sigma_x^{(j)},\qquad
\pi_u=\mathbb V_u|_p,\qquad
K_u=\mathbb V_u(\,\cdot\mid p),\\
c_u=\frac{D_R(J_u)}{2A_R}>0,\qquad
\mu_u^{\rm src}(dp)=\frac{P_u(p)}{c_u}\pi_u(dp),\qquad
\nu_u=\mu_u^{\rm src}K_u.
\end{gathered}
\tag{2}
\]

Here \(P_u\) is the original positive Gram kernel. In particular, \(\nu_u\) is the original vacuum-conditional lift, not a newly chosen source dynamics.

Let \(Z=F(p,\sigma)\) be a deterministic finite or countable record. Its rule may depend on \(R\), the known endpoint \(s_R\), and the original data, but the same rule is used for every \(u\) on this path. Define

\[
\lambda_u^Z=(p,Z)_\#\nu_u,\qquad
L_u^Z=\mathbb V_u(\,\cdot\mid p,Z),\qquad
\widehat\nu_u^Z=\lambda_u^Z L_0^Z.
\tag{3}
\]

Thus the decoder is the critical vacuum conditioned on the additional record, fixed independently of the unknown location \(u\) on the path.

Because \(P_u/c_u\) is measurable in the already observed parity, it cancels from the conditional law given \((p,Z)\). Bounded physical tilting consequently gives common versions

\[
\nu_u(\,\cdot\mid p,Z)=L_u^Z,\qquad
L_u^Z(d\sigma\mid p,z)
=\frac{e^{-uE}}{L_0^Z(e^{-uE}\mid p,z)}
L_0^Z(d\sigma\mid p,z).
\tag{4}
\]

The vacuum observation laws at different parameters are equivalent. The boundedness of \(E\) supplies continuous conditional versions, as in the accepted finite-tilt construction.

Determinism matters: both the actual and reconstructed joint laws of \((\sigma,p,Z)\) are supported on the graph of the same map \(\sigma\mapsto(p,F(p,\sigma))\). Their total variation therefore equals the total variation of their spin marginals in (3).

Let \(\mathcal I_\nu(u)\) denote full source Fisher information in the physical coordinate, and \(\mathcal I_{\lambda^Z}(u)\) the information after observing \((p,Z)\). The parity-measurable source score cancels from their conditional score difference, giving

\[
\boxed{
\mathcal I_\nu(u)-\mathcal I_{\lambda^Z}(u)
=\mathbb E_{\lambda_u^Z}\operatorname{Var}_{L_u^Z}(E).
}
\tag{5}
\]

Indeed the full score is the sum of a parity-measurable term and \(-E+\mathbb V_uE\); its residual after projection onto \((p,Z)\) is \(-E+L_u^ZE\). The accepted common-support and bounded-score argument makes this calculation legitimate.

The added energy controls the hidden vacuum innovation \(-E+K_uE\). The already observed parity score still contains \(\partial_u\log P_u-\partial_u\log c_u\), with its original source kernel and normalizers. Neither exact reconstruction nor a small augmented Fisher gap estimates or cancels that observed source term. Formula (5) therefore gives no source remainder sign or improved full thermal-response estimate.

## Exact energy and quantization

Choose \(Z=E\). The tilt in (4) is constant on every observed fiber, so

\[
\boxed{
L_u^E=L_0^E,\qquad
\widehat\nu_u^E=\nu_u,\qquad
\mathcal I_\nu(u)-\mathcal I_{\lambda^E}(u)=0
\quad(0\le u\le s_R).
}
\tag{6}
\]

The energy is an even integer in \([-4n,4n]\), hence has at most \(4n+1\) values. Its conditional alphabet is smaller. If \(k_e\) is the number of negative replica bond products at \(e\), then \(\sum_jY_e^{(j)}=4-2k_e\) and \(p_{e_-}p_{e_+}=(-1)^{k_e}\). Therefore

\[
E\equiv2\,\#\{e\in W_R:p_{e_-}p_{e_+}=-1\}\pmod4,
\qquad
H_{\nu_u}(E\mid p)\le\log(2n+1).
\tag{7}
\]

Once \(p\) is given, recording \(E\) is equivalent to recording the hidden residual \(E-g(p)\) for any known parity-measurable predictor \(g\). This equivalence separates the additional physical information from information already present in parity.

For a finite quantized record, choose a predictor with \(|g|\le4n\), for example the critical conditional mean \(g(p)=K_0E\), or the explicit choice \(g=0\). For \(\Delta>0\), set

\[
Z_\Delta=\left\lfloor\frac{E-g(p)}{\Delta}\right\rfloor.
\tag{8}
\]

The residual lies in \([-8n,8n]\), so this integer record has at most \(\lfloor16n/\Delta\rfloor+2\) possible values. In each fixed \((p,Z_\Delta)\) cell, the energy has oscillation at most \(\Delta\). Its conditional variance under every tilt is therefore at most \(\Delta^2/4\), by centering at the midpoint of the containing interval.

Put \(\psi_{p,z}(v)=\log L_0^{Z_\Delta}(e^{-vE}\mid p,z)\). Then \(\psi_{p,z}''(v)=\operatorname{Var}_{L_v^{Z_\Delta}}E\). The two exponential-family entropy identities, averaged under the same endpoint record law, give

\[
\boxed{
\begin{aligned}
D(\nu_u\Vert\widehat\nu_u^{Z_\Delta})
&=\int_0^u v\,
\mathbb E_{\lambda_u^{Z_\Delta}}
\operatorname{Var}_{L_v^{Z_\Delta}}E\,dv
\le\frac{u^2\Delta^2}{8},\\
D(\widehat\nu_u^{Z_\Delta}\Vert\nu_u)
&=\int_0^u(u-v)\,
\mathbb E_{\lambda_u^{Z_\Delta}}
\operatorname{Var}_{L_v^{Z_\Delta}}E\,dv
\le\frac{u^2\Delta^2}{8},\\
\|\nu_u-\widehat\nu_u^{Z_\Delta}\|_{\rm TV}
&\le\frac{u\Delta}{4}.
\end{aligned}}
\tag{9}
\]

The last line uses Pinsker with \(\|\cdot\|_{\rm TV}=\tfrac12\|\cdot\|_1\). In particular, both reconstruction divergences use \(\lambda_u^{Z_\Delta}\); no reverse endpoint observation law is substituted. Equation (5) also gives

\[
0\le\mathcal I_\nu(u)-\mathcal I_{\lambda^{Z_\Delta}}(u)
\le\Delta^2/4.
\tag{10}
\]

For a target \(\varepsilon>0\), choose \(\Delta=4\varepsilon/s_R\). Uniformly over the original interval,

\[
\boxed{
\begin{gathered}
\|\nu_u-\widehat\nu_u^{Z_\Delta}\|_{\rm TV}\le\varepsilon,\qquad
D(\nu_u\Vert\widehat\nu_u^{Z_\Delta}),
D(\widehat\nu_u^{Z_\Delta}\Vert\nu_u)\le2\varepsilon^2,\\
|\operatorname{range}Z_\Delta|
\le\left\lfloor\frac{4s_Rn}{\varepsilon}\right\rfloor+2,\qquad
\mathcal I_\nu^{(\theta)}-\mathcal I_{\lambda^{Z_\Delta}}^{(\theta)}
\le4\varepsilon^2,\qquad \theta=u/s_R.
\end{gathered}}
\tag{11}
\]

The last bound is in the normalized coordinate \(\theta\). The physical-coordinate bound remains (10), and is not asserted to vanish for this choice. The decoder in (6) or (9) is a specified baseline regular conditional kernel; no efficient conditional sampling algorithm is claimed.

## Conditional energy anti-concentration

The following additional estimate supplies the information lower bound. Let

\[
a_\beta=e^{-88\beta_c},\qquad
r_\beta=\frac{a_\beta}{32},\qquad
C_\beta=\sqrt{\frac{12672}{r_\beta}}
=\sqrt{405504}\,e^{44\beta_c}.
\tag{12}
\]

At every fixed \(u\in[0,s_R]\), there is a \(\pi_u\)-full set on which, for every finite interval \(I\subset\mathbb R\),

\[
\boxed{
K_u(E\in I\mid p)
\le\min\left\{1,\frac{C_\beta(|I|+1)}{\sqrt n}\right\}.
}
\tag{13}
\]

Use the separated-block construction of [the conditional information floor](parity-conditional-information-floor.md#separated-edge-selection). Applied to the \(n\) edges of \(W_R\), it selects \(N_0\ge n/72\) disjoint two-vertex blocks with no physical edges joining different blocks. Condition on complete parity and all raw spins outside their union. The accepted DLR fiber construction makes these blocks independent, each with 64 states, and each state has probability at least \(a_\beta/64\).

The full energy is now an exterior constant plus independent block contributions \(C_e\). Each \(C_e\) is an integer in \([-44,44]\), since at most eleven physical bonds of the window touch the block, each contributing four signs. The four internal Walsh characters from the same local proof give \(\operatorname{Var}_{\rm uniform}C_e\ge4\). Hence \(C_e\) is nonconstant on the fiber.

For each block choose, in a fixed order, two states of distinct energies. Orient the pair so its gap is positive. That integer gap belongs to \(\{1,\ldots,88\}\); at least

\[
m\ge\frac{N_0}{88}\ge\frac{n}{6336}
\tag{14}
\]

of the blocks share one common gap \(k\). The choices may depend on the conditioned exterior and parity; the following constants do not.

In every chosen block, reserve mass \(a_\beta/64\) at each of the two states. Its law is a mixture of weight \(r_\beta=a_\beta/32\) on their fair two-point law and a residual probability law. Realize these mixtures independently. The number \(M\) of active fair components has distribution \(\operatorname{Bin}(m,r_\beta)\). After conditioning on all mixture indicators, all residual outcomes, and all other blocks, the remaining energy has the form

\[
\text{constant}+k\,\operatorname{Bin}(M,1/2).
\tag{15}
\]

An interval of length \(L\) contains at most \(L+1\) points of this arithmetic progression. The maximum mass of \(\operatorname{Bin}(M,1/2)\) is at most \(\sqrt{2/(M+1)}\), including \(M=0\). One elementary verification uses \(\binom{2j}{j}4^{-j}\le(j+1)^{-1/2}\): the recurrence ratio is \((2j+1)/(2j+2)\), whose square is at most \((j+1)/(j+2)\), so induction proves the even case; the adjacent odd binomial maximum is no larger.

Moreover,

\[
\mathbb E\frac1{M+1}
=\int_0^1(1-r_\beta+r_\beta t)^m\,dt
=\frac{1-(1-r_\beta)^{m+1}}{(m+1)r_\beta}.
\tag{16}
\]

Cauchy–Schwarz, followed by (14), bounds the conditional interval probability by

\[
(L+1)\mathbb E\sqrt{\frac2{M+1}}
\le(L+1)\sqrt{\frac2{(m+1)r_\beta}}
\le\frac{C_\beta(L+1)}{\sqrt n}.
\]

Average over the conditioned exterior raw spins to prove (13). At fixed \(R\), \(E\) has a finite integer range, so only finitely many different events \(E\in I\) occur as \(I\) varies. The almost-sure bound can therefore hold simultaneously for all intervals, including intervals whose endpoints are chosen as functions of \(p\) and another record. Since \(\mu_u^{\rm src}\ll\pi_u\), the same full set serves the unchanged source parity law. No source density-ceiling estimate is used.

## Necessary information in an additional record

Return to any deterministic finite or countable \(Z\) in (3). Fix \(0<s\le s_R\), and suppose its reconstruction error is

\[
\varepsilon_s=\|\nu_s-\widehat\nu_s^Z\|_{\rm TV}<\frac12.
\]

On the common support, record consistency and (4) give the spin likelihood ratio

\[
\ell_s=\log\frac{d\nu_s}{d\widehat\nu_s^Z}
=-sE-\psi_{p,Z}(s),\qquad
\psi_{p,z}(s)=\log L_0^Z(e^{-sE}\mid p,z).
\tag{17}
\]

The two equal forms of total variation imply

\[
\begin{aligned}
\varepsilon_s
&=\mathbb E_{\nu_s}(1-e^{-\ell_s})_+
\ge\frac23\,\nu_s(\ell_s>\log3),\\
\varepsilon_s
&=\mathbb E_{\nu_s}(e^{-\ell_s}-1)_+
\ge2\,\nu_s(\ell_s<-\log3).
\end{aligned}
\]

Thus the event \(G=\{|\ell_s|\le\log3\}\), which depends only on \((p,E,Z)\), satisfies

\[
\nu_s(G)\ge1-2\varepsilon_s.
\tag{18}
\]

Let \(\mathsf P\) be the actual joint law of \((p,E,Z)\) under \(\nu_s\). Let \(\mathsf Q\) have the same parity marginal and the same two conditional marginals of \(E\) and \(Z\), but make them independent given parity. Then

\[
D(\mathsf P\Vert\mathsf Q)=I_{\nu_s}(E;Z\mid p)
\le H_{\nu_s}(Z\mid p).
\tag{19}
\]

The matching conditional energy law under the source is \(K_s(E\in\cdot\mid p)\). For each fixed \((p,z)\), the good band in (17) restricts \(E\) to an interval of length \(2\log3/s\). The uniform interval bound (13) consequently gives

\[
\mathsf Q(G)\le q_s:=
\min\left\{1,\frac{C^\dagger}{s\sqrt n}\right\},
\qquad
C^\dagger=C_\beta\left(\frac{\beta_c}{2}+2\log3\right).
\tag{20}
\]

Here the source law of \(Z\) given \(p\) is averaged only after applying the interval bound. The center \(-\psi_{p,z}(s)/s\) may depend on that record; (13) permits precisely this dependence.

Relative-entropy contraction to the binary event \(G\) yields \(D(\mathsf P\Vert\mathsf Q)\ge\mathsf P(G)\log[1/\mathsf Q(G)]-\log2\). This follows by expanding the binary divergence, bounding the binary entropy by \(\log2\), and dropping its nonnegative remaining term. Hence

\[
\boxed{
H_{\nu_s}(Z\mid p)\ge I_{\nu_s}(E;Z\mid p)
\ge(1-2\varepsilon_s)
\left[\log\frac{s\sqrt n}{C^\dagger}\right]_+
-\log2.
}
\tag{21}
\]

The mutual information in (19) is not generally equal to \(H(Z\mid p)\): the record may contain other hidden variables besides energy. This distinction is unnecessary for the upper construction, whose exact record is \(E\) itself.

The accepted [original collar and endpoint estimate](parity-conditional-information-floor.md#original-cooling-staircase) gives

\[
c_\Omega R^3\le n\le C_\Omega R^3,\qquad
\frac{\beta_c}{2R}\le s_R\le\frac{\beta_c}{2},\qquad
s_R\sqrt n\ge cR^{1/2}.
\tag{22}
\]

These are properties of the prescribed \(R\mapsto s_R\), not a new temperature grid at fixed \(R\). If a sequence of records has \(\varepsilon_{s_R}\to0\), (21) and the exact record (7) show

\[
\boxed{
H_{\nu_{s_R}}(Z\mid p)\ge
\left(\frac12-o(1)\right)\log R-O(1),\qquad
H_{\nu_u}(E\mid p)\le3\log R+O(1).
}
\tag{23}
\]

Thus the necessary and sufficient order of retained conditional Shannon information is \(\Theta(\log R)\) within this baseline-conditioned reconstruction class. The upper record reconstructs the entire original interval exactly.

## Adaptive local physical acquisition

A deterministic local-query policy may read the complete parity field freely. Each next query and the stopping decision may depend on parity and the preceding answers, but not on the unknown parameter or any unqueried raw-spin side channel. Queries belong to a fixed countable family of finite-valued observables, each supported on at most \(b\ge1\) physical vertices, where \(b\) is independent of \(R\). Raw-spin queries are included; replica edge-product queries are included when \(b\ge2\). The same policy is used along the entire path.

Let \(T\) record all query identities and answers, let \(N(T)\) be its length, and let \(A_T\) be the union of its queried vertex supports. Assume the policy stops after finitely many queries almost surely under the critical vacuum. Equivalence of the finite physical tilts gives the same property at every parameter and under the source law. Then

\[
|A_T|\le bN(T).
\]

The stopping length is random through the sampled spins; the policy itself has no independent random seed. The set of finite transcripts is countable.

For fixed \(p\) and a consistent transcript \(t\), its fiber is exactly the set on which the listed query answers are satisfied. All adaptive choices and the stopping decision are already determined by \(p\) and those answers. Thus \(\{T=t\}\) is measurable using parity and raw spins on \(A_t\). No extra condition on unqueried spins is hidden in the choice of addresses.

Choose the accepted separated two-vertex blocks only from edges of \(W_R\) with neither endpoint in \(A_t\). At most \(6|A_t|\) window edges meet \(A_t\). On this transcript cell, conditioning on parity and all raw spins outside the selected blocks already determines the transcript event. The conditional DLR block laws are therefore unchanged. The internal four-character variance contribution remains present; all other window-edge terms incident to a selected block are boundary functions and cannot cancel it.

Write \(m_T=\#\{e\in W_R:V_e\cap A_T=\varnothing\}\). Applying the same 72-color and 64-state block estimate, now to these untouched edges, proves

\[
\boxed{
\operatorname{Var}_{L_u^T}(E)
\ge c_*m_T
\ge c_*(n-6bN(T))_+,\qquad
c_*=\frac{e^{-88\beta_c}}{18}.
}
\tag{24}
\]

This is a conditional inequality at almost every \((p,T)\). The countable transcript partition makes the block selection legitimate even though it depends on the realized transcript. First prove it at each fixed parameter. Equivalence of the vacuum observation laws, rational parameters, and the bounded-tilt continuity in (4) then give one full set on which it holds simultaneously for all \(u\). Every source endpoint observation law is absolutely continuous with respect to that reference.

Write \(\lambda_s^T=(p,T)_\#\nu_s\), and reconstruct using \(L_0^T\). The conditional log normalizer has second derivative bounded below by the right side of (24). Its midpoint convexity estimate, with the same affinity convention as [the information-floor theorem](parity-conditional-information-floor.md#reconstruction-through-a-mismatched-vacuum-kernel), gives

\[
\boxed{
\begin{aligned}
\operatorname{Aff}(\nu_s,\widehat\nu_s^T)
&\le\mathbb E_{\lambda_s^T}e^{-c_*s^2m_T/8}
\le
\mathbb E_{\lambda_s^T}
\exp\left[-\frac{c_*s^2}{8}(n-6bN(T))_+\right],\\
\varepsilon_s^T:=
\|\nu_s-\widehat\nu_s^T\|_{\rm TV}
&\ge\mathbb E_{\lambda_s^T}(1-e^{-c_*s^2m_T/8})
\ge
\mathbb E_{\lambda_s^T}
\left[1-\exp\left(-\frac{c_*s^2}{8}(n-6bN(T))_+\right)\right].
\end{aligned}}
\tag{25}
\]

These are spin-marginal statements because the transcript is deterministic and both joint laws obey the same record graph. The source factor remains parity measurable and cancels as in (4).

For a finite expected query count, put \(\mathcal A_s=c_*s^2n/8\). Concavity of \(y\mapsto1-e^{-\mathcal A_sy}\) on \([0,1]\) gives

\[
1-e^{-\mathcal A_s(1-x)_+}
\ge(1-e^{-\mathcal A_s})(1-x)_+,\qquad x\ge0.
\]

Apply this with \(x=6bN/n\), then Jensen for the positive part, to obtain

\[
\boxed{
\varepsilon_s^T
\ge(1-e^{-\mathcal A_s})
\left(1-\frac{6b\,\mathbb E_{\lambda_s^T}N}{n}\right)_+.
}
\tag{26}
\]

An infinite expected count already has no finite-cost advantage. At the original endpoint, \(\mathcal A_{s_R}\ge cR\). Hence \(o(n)\) expected queries leave full-transcript reconstruction error tending to one.

There is also a probability statement. For every fixed \(0<\alpha<1\), (25) implies

\[
\mathbb P_{\lambda_s^T}
\left\{N\le\frac{(1-\alpha)n}{6b}\right\}
\le\frac{\varepsilon_s^T}{1-e^{-\alpha\mathcal A_s}}.
\tag{27}
\]

If \(\varepsilon_{s_R}^T\to0\), the lower tail in (27) vanishes for every \(\alpha>0\), and (26) gives

\[
\left(1-\frac{6bN}{n}\right)_+
\longrightarrow0\ \text{in probability},\qquad
\liminf_{R\to\infty}
\frac{\mathbb E_{\lambda_{s_R}^T}N}{n}\ge\frac1{6b}.
\tag{28}
\]

Thus a positive volume-order local acquisition cost is required even when the stopping length adapts to the observed data.

## Compression of a local transcript

Suppose the retained record is \(Z=f(p,T)\), with a deterministic parameter-independent compression. Under a deterministic hard cap \(N\le k\), conditional total variance gives

\[
\operatorname{Var}_{L_u^Z}(E)
\ge\mathbb E_{\mathbb V_u}
\bigl[\operatorname{Var}_{L_u^T}(E)\mid p,Z\bigr]
\ge c_*(n-6bk)_+.
\]

Repeating the affinity step yields the spin reconstruction bound

\[
\boxed{
\|\nu_s-\widehat\nu_s^Z\|_{\rm TV}
\ge1-\exp\left[-\frac{c_*s^2}{8}(n-6bk)_+\right].
}
\tag{29}
\]

In particular, any \(k=o(n)\) hard cap leaves error tending to one at the original endpoint, even after arbitrary deterministic compression.

For unbounded data-dependent stopping, a conditional anti-concentration argument gives a stronger result than discarding the transcript-dependent variance bound. On each transcript cell, repeat the proof of (13) using only the \(m_T\) untouched edges. The transcript event is already determined by parity and exterior raw spins, so the independent block laws and their atom bounds remain valid. The full energy still contains the selected internal four-character terms; its other contributions only change the conditioned offset or the boundary functions. Consequently, at every fixed \(s\),

\[
\boxed{
L_s^T(E\in I\mid p,T)
\le\min\left\{1,\frac{C_\beta(|I|+1)}{\sqrt{m_T}}\right\}
\quad\text{on }m_T>0.
}
\tag{30}
\]

For \(m_T=0\), use the trivial upper bound one. The finite energy range again allows all intervals simultaneously, including record-dependent ones.

Let \(\varepsilon_s^Z=\|\nu_s-\widehat\nu_s^Z\|_{\rm TV}\), now without requiring it to be less than \(1/2\). Its log likelihood is still (17). For any \(a>0\), the same two-tail calculation gives

\[
\nu_s\{|\ell_s|\le a\}
\ge1-\varepsilon_s^Z\coth(a/2).
\tag{31}
\]

Indeed the high tail costs at most \(\varepsilon_s^Z/(1-e^{-a})\), and the low tail at most \(\varepsilon_s^Z/(e^a-1)\); their sum has the coefficient \(\coth(a/2)\).

The center of this energy band is measurable in \((p,Z)\), hence in \((p,T)\), because \(Z=f(p,T)\). On \(N\le\alpha n/(6b)\), with \(0<\alpha<1\), the untouched count is at least \((1-\alpha)n\). Averaging (30) over the actual endpoint transcript law therefore proves

\[
\nu_s\{|\ell_s|\le a\}
\le
\mathbb P_{\lambda_s^T}\left\{N>\frac{\alpha n}{6b}\right\}
+q_{\alpha,a,s},\qquad
q_{\alpha,a,s}:=
\frac{C_\beta(1+2a/s)}{\sqrt{(1-\alpha)n}}.
\]

Combining with (31), and then applying Markov's inequality when the expected query count is finite, gives

\[
\boxed{
\begin{aligned}
\varepsilon_s^Z
&\ge\tanh(a/2)
\left[
1-\mathbb P_{\lambda_s^T}
\left\{N>\frac{\alpha n}{6b}\right\}
-q_{\alpha,a,s}
\right]_+,\\
\varepsilon_s^Z
&\ge\tanh(a/2)
\left[
1-\frac{6b\,\mathbb E_{\lambda_s^T}N}{\alpha n}
-q_{\alpha,a,s}
\right]_+.
\end{aligned}}
\tag{32}
\]

This bound concerns the final compressed record's spin reconstruction error. In particular, if \(\mathbb E_{\lambda_{s_R}^T}N=o(n)\), choose fixed \(\alpha=1/2\) and \(a_R\to\infty\) with \(a_R/(s_R\sqrt n)\to0\). Such a choice exists by (22). Then \(q_{\alpha,a_R,s_R}\to0\), so

\[
\boxed{
\mathbb E_{\lambda_{s_R}^T}N=o(n)
\quad\Longrightarrow\quad
\|\nu_{s_R}-\widehat\nu_{s_R}^Z\|_{\rm TV}\longrightarrow1.
}
\tag{33}
\]

Conversely, if \(\varepsilon_{s_R}^Z\to0\), the first line of (32) gives \(\mathbb P\{N>\alpha n/(6b)\}\to1\) for every fixed \(\alpha<1\), using the same slowly growing \(a_R\). Thus both conclusions in (28) also hold for the acquisition transcript of a vanishing-error compressed record.

There is a sharper necessary statement about which edges remain untouched. Let \(\widehat\nu_s^Z\) and \(\widehat\nu_s^T\) be the two baseline reconstructions. The first has a density relative to \(\mathbb V_0\) measurable in \((p,Z)\), hence also in \((p,T)\). Its conditional spin law given \((p,T)\) is therefore \(L_0^T\), the same as that of \(\widehat\nu_s^T\). Record consistency and total-variation contraction under observation yield

\[
\begin{aligned}
\|\widehat\nu_s^Z-\widehat\nu_s^T\|_{\rm TV}
&=\|(\widehat\nu_s^Z)_{p,T}-\lambda_s^T\|_{\rm TV}\\
&\le\|\widehat\nu_s^Z-\nu_s\|_{\rm TV}
=\varepsilon_s^Z,
\end{aligned}
\qquad
\varepsilon_s^T\le2\varepsilon_s^Z.
\tag{34}
\]

The exact untouched-edge version of (25) now gives

\[
\boxed{
\mathbb E_{\lambda_s^T}(1-e^{-c_*s^2m_T/8})
\le2\varepsilon_s^Z.
}
\tag{35}
\]

If compressed error vanishes at the original endpoint, then for every fixed \(h>0\), \(\mathbb P\{s_R^2m_T\ge h\}\le2\varepsilon_{s_R}^Z/(1-e^{-c_*h/8})\to0\). Since \(s_R\ge\beta_c/(2R)\), this proves

\[
s_R^2m_T\longrightarrow0\ \text{in probability},
\qquad m_T=o_{\mathbb P}(R^2).
\tag{36}
\]

Thus all but \(o_{\mathbb P}(R^2)\) of the original window edges must meet the queried vertex set. This is a necessary coverage condition, not a sufficient reconstruction theorem.

Independent policy randomness is outside the spin-marginal statements above. Retaining the seed permits deterministic conditional-seed arguments, or bounds for the joint law with that seed and transcript. Discarding a randomized record can reduce total variation, so no lower bound for that marginalized randomized reconstruction is inferred here.

## Acquisition and scope

The energy upper construction has an explicit \(O(n)\)-query implementation. Reveal the first three replica bond products on every edge of \(W_R\). Complete parity already determines the fourth through

\[
Y_e^{(4)}
=p_{e_-}p_{e_+}\prod_{j=1}^3Y_e^{(j)}.
\tag{37}
\]

Thus \(3n\) binary physical queries compute \(E\), after which only the energy value, or its quantized record, need be retained. Each such query touches two physical vertices. When \(b=1\), at most \(2n\) vertices are incident to \(W_R\), so querying their first three replica spins uses at most \(6n\) single-vertex queries and also determines \(E\) from the known parity. Combined with (28)–(36), this gives matching order \(n=\Theta(R^3)\) for deterministic local acquisition of a vanishing-error record in this decoder class. The output-information cost is instead \(\Theta(\log R)\), by (7) and (23). The nonlocal aggregate avoids a sparse-local-query bound through its volume-order physical support, not by changing the source law.

Every decoder considered here is the critical vacuum conditional kernel given parity and its designated additional record. The lower bounds are not impossibility results for arbitrary reconstruction kernels, including kernels that estimate the parameter and then use a different conditional law. The result does not assert efficient sampling of the conditional decoder, a new sign for the original source remainder or conditional-kernel response, an improved full thermal-response order, or continuum non-Gaussianity. No source entropy ceiling or deficit-ratio limit is needed.

The original-source support, bounded-tilt construction, and Fisher decomposition are accepted inputs from the source-information theorem. The separated-block geometry, 64-state finite-energy comparison, and four internal Walsh characters are accepted inputs from the conditional information floor. The new uses here are the exact and quantized record, the fair-pair conditional anti-concentration estimate, the likelihood-band conditional-information lower bound, and the adaptive local-acquisition and compression bounds. Old proofs and verifiers were not rerun or counted as new.

The finite_audit coordinating branch proposed the global energy channel, conditional anti-concentration and information composition, and the compressed-record band argument. The slice_markov author independently reconstructed every displayed estimate, developed the adaptive local-query argument, and checked the source cancellation, constants, stopping transcript, and marginal-versus-joint scope before writing this source. The sparse_record development branch separately checked the record channel and adaptive transcript conditioning; the research lead independently reconstructed the likelihood-band and product-law information mechanism and proposed the transcript-refinement coverage consequence. These are development checks, not independent manuscript review. The completed [fresh nonparticipating review](../msg/parity-energy-record-reconstruction-review.md) passes all thirty-seven equations and the stated scope.

The [complete source](../msg/parity-energy-record-reconstruction.md) and this canonical version retain all thirty-seven equations, the full proof, and the original-source and original-staircase scope, including the single-vertex acquisition clarification documented in the completed mathematical review. The completed [nonauthor correspondence and pointer audit](../msg/parity-energy-record-reconstruction-review.md#canonical-correspondence-and-pointer-audit) passes the canonical transfer, acquisition clarification, and both scoped pointers.
