# Handoff: full-source positive fields and simultaneous pins have an explicit response cost

**Unit:** Ising 3.3.9. **Batch:** 11. **Author:** multi_terminal.

The complete new [pin-source-response.md](../work/pin-source-response.md) is frozen for root's designated nonauthor review. It proves a comparison between an unchanged complete source under zero field and its actual nonnegative-field or simultaneous positive-pin law. No one-port decomposition or restriction on internal cycles is used. It does not prove a positive original critical fourth amplitude.

## 1. Frozen main and publication boundary

| Item | Value |
|---|---|
| Bytes / LF / CR | 33,617 / 530 / 0 |
| SHA256 | 3d1d79cb0d4c9da7d38c18252e6c128f73c47dca279b984d5cddf00f9823eaae |
| Git blob | 64b0a19ab1fd3c25c80c35b2c14d9157e1c4f56b |
| Numbered displays | PSR1--PSR32, unique and complete |
| Baseline | ef5a180ba073b5acfea3b8acfe3cb65e88d3256d |
| Read-only checkpoint | 3f4424e14234e47fa5fc8c49252d5959a7e515cd |

The main's six relative links resolve and no unexpected control bytes were found. Only the two assigned new pin-source-response author files are written in this unit. Old files, peer directories, shared rules and README are unchanged. No commit or publication is made by this author.

## 2. Finite proof to audit first

Use a finite free zero-field pair ferromagnet, \(w\ge0\), \(M=\sum w_i\sigma_i\), \(V=E_0M^2\). The actual field density is
\[
\frac{e^{\sum h_i\sigma_i}}{E_0e^{\sum h_i\sigma_i}},\qquad h_i\ge0.
\]
There is no factor-of-\(\beta\) change of field convention. For its actual law set
\[
m=E_hM,\quad v=\operatorname{Var}_hM,\quad
b=-\kappa_{3,h}(M),\quad D_h=-\kappa_{4,h}(M).
\]
GKS and GHS give
\[
0\le m,\qquad V-m^2\le v\le V,\qquad 0\le b\le2mv.
\]
The upper third-curvature bound comes from
\(E_hM^3-mE_hM^2=\sum w_aw_bw_c\operatorname{Cov}_h(\sigma_a,\sigma_b\sigma_c)\ge0\).
Repeated marks reduce to spin products, including constants, so no distinct-mark restriction is used.

The independent source cost is
\[
m\le\Lambda_h:=\sum_i\tanh(h_i)F_i,\qquad F_i=E_0\sigma_iM.
\]
To prove it, add fields one coordinate at a time. GHS makes the coordinate's covariance derivative smaller in the presence of the other positive fields. Its isolated mean is exactly \(\tanh(h_i)F_i\). Hard pins have \(\tanh h_i=1\) in the limit, with each physical site counted once.

### The auxiliary-spin step and the actual fourth cumulant

Add one zero-field spin \(\tau\) connected to site \(i\) by pair coefficient \(h_i\). Given \(\tau=+\), its physical spin law is exactly the original \(h\)-tilted law; given \(\tau=-\), it is the spin-flipped law. Its partition is \(2Z_h\), since \(Z_h=Z_{-h}\). The auxiliary spin has zero source weight.

Put
\[
s=E_hM^2-V=v+m^2-V\in[0,m^2],\qquad
\widetilde D=3(V+s)^2-E_hM^4.
\]
These are actual zero-field augmented-graph even moments. Increasing the auxiliary edges from zero allows the reviewed FT1--FT7 theorem:
\[
0\le\widetilde D-D_0\le3[(V+s)^2-V^2].
\]
No positive-field fourth-Ursell monotonicity is assumed.

The actual centered cumulant is
\[
D_h=\widetilde D-4mb-2m^4.
\]
Keeping both correction terms yields
\[
\boxed{-8Vm^2-2m^4\le D_h-D_0\le6Vm^2+m^4.}
\]
In particular \(|D_h-D_0|\le8Vm^2+2m^4\). One spin in a weak field has \(D_h=2-8m^2+6m^4\), so the leading negative-side constant eight is sharp for finite models.

If \(a=m/\sqrt V<1\), then \(v\ge V(1-a^2)>0\) and
\[
\left|D_h/v^2-D_0/V^2\right|
\le12a^2/(1-a^2)^2.
\]
This does not assume that the positive-field fourth deficit is nonnegative.

## 3. Entire transforms: odd and even laws remain distinct

Normalize by the original \(V\), put \(d=s/V\le a^2\), and let \(L_h(z)=E_h e^{zM/\sqrt V}\). The augmented graph splits it exactly into its even part and
\[
L_{\rm odd}(z)=E_{\widetilde\mu_h}\tau e^{zM/\sqrt V}.
\]
For the even part, the existing BS23a scalar FK coloring gives a martingale with \(L^2\) gap \(d\), so the BS22 argument gives
\[
|L_{\rm even}(z)-L_0(z)|
\le|z|\sqrt d\,e^{(1+d)(\operatorname{Re}z)^2}.
\]

For the odd part, ordinary rooted source pairing, with repeated marks explicitly reduced, gives
\[
E_{\widetilde\mu_h}\tau M^{2k+1}
\le(2k+1)!!\,m(V+s)^k.
\]
Summing its absolutely convergent series gives
\[
|L_{\rm odd}(z)|\le a|z|e^{(1+d)|z|^2/2}.
\]
Thus
\[
\boxed{|L_h(z)-L_0(z)|\le2a|z|e^{(1+a^2)|z|^2}.}
\]
The centered transform has the corresponding bound
\(3a|z|\exp\{a|z|+(1+a^2)|z|^2\}\).
Cauchy's formula gives all moments of this one nonnegative scalar probe. No simultaneous optimal coloring for signed Schwartz probes is asserted.

On the imaginary axis, the augmented FK cluster containing \(\tau\) has source mass \(T\ge0\) with \(ET=m\). Its exact factor is
\(i\sin(tT/\sqrt V)\prod_{C\not\ni\tau}\cos(tT_C/\sqrt V)\).
Together with the martingale's quadratic cancellation this gives
\[
\boxed{|L_h(it)-L_0(it)|\le a|t|+\tfrac12d t^2.}
\]
The full cluster product is retained. There is no substitution of a frozen FK law for an actual magnetic tilt.

## 4. Strong direct positive-real-field comparison

Set \(p_h(t)=\log E_h e^{tM/\sqrt V}\), \(p_0\) similarly, \(t\ge0\), and \(a_t=p_h'(t)-p_0'(t)\). FKG and GHS at the two actual field vectors \(h+tw/\sqrt V\) and \(tw/\sqrt V\) give \(0\le a_t\le a\), \(a_t'\le0\), and \(p_0'(t)\le t\).

GKS for their raw second moments gives
\[
0\le p_0''(t)-p_h''(t)
\le[p_h'(t)]^2-[p_0'(t)]^2
\le a(a+2t).
\]
Hence, independently of differentiating an ordered pressure inequality,
\[
0\le p_h-p_0\le at,\quad
0\le p_h'-p_0'\le a,\quad
0\le p_0''-p_h''\le a(a+2t).
\]
At fixed finite source both means saturate at \(W/\sqrt V\), giving the exact susceptibility-loss account
\[
\int_0^\infty[p_0''(t)-p_h''(t)]\,dt=a.
\]
For the centered background source, subtract \(at\): the pressure difference lies in \([-at,0]\), the mean difference in \([-a,0]\). These comparisons require \(t\ge0\). Negative \(t\) can create mixed fields and is handled only through the separate entire estimate.

## 5. Original-scale quantifiers and cost

For the unchanged smooth probe \(w_N(x)=f(x/N)\), all sufficiently large **real** \(N\), and \(n=\lceil N\rceil\), use only the reviewed inputs
\[
V_N\asymp_f N^3\chi_n,\qquad
\Phi_N=\sup_iF_N(i)\le C_f\chi_n,\qquad
\chi_n\le Cn^2,\qquad W_N\asymp_fN^3.
\]
The all-space source-potential bound permits arbitrary pin locations.

For finite-support nonnegative fields, including hard pins, define
\[
\Theta_N=\frac{\sum_i\lambda_{N,i}F_N(i)}{\sqrt{V_N}},
\qquad Q_N=\sum_i\lambda_{N,i},\qquad \lambda_{N,i}=\tanh h_{N,i},
\]
with value one for a hard pin. Then
\[
a_N\le\Theta_N\le C_fQ_N\sqrt{\chi_n/N^3}.
\]
If \(\Theta_N\to0\), the actual normalized fourth-response change is at most \(8\Theta_N^2+2\Theta_N^4\), the normalized centered variance loss at most \(\Theta_N^2\), and the transforms and scalar moments agree on fixed compact sets.

The direct real estimates allow \(0\le t\le T_N\) whenever \(\Theta_NT_N\to0\), for pressure, magnetization and susceptibility. The imaginary-axis window has the same sufficient condition. For complex disks, the sufficient condition is
\(\Theta_NR_N e^{(1+\Theta_N^2)R_N^2}\to0\), including \(R_N^2=o(\log(1/\Theta_N))\).

Thus \(Q_N=o(\sqrt{N^3/\chi_n})\), and in particular \(Q_N=o(\sqrt N)\), is sufficient. Bounded hard-pin count has a fourth-response error \(O_f(\chi_n/N^3)=O_f(N^{-1})\). Conversely an order-one fourth change requires \(Q_N\ge c_{f,\varepsilon}\sqrt{N^3/\chi_n}\). This is necessary only.

For the original normalized scalar field \(h_i=t w_N(i)/\sqrt{V_N}\) at fixed \(t>0\), its \(\Theta_N\) tends to \(t\), since
\[
0\le t-\Theta_N\le t^3\|w_N\|_\infty^2/(3V_N).
\]
That fixed-field nonlinear mechanism is not excluded.

Every infinite-volume statement fixes the finite source and field/pin set first, passes their bounded actual density or conditioning indicator through genuine free exhaustion, and only then varies \(N\). The auxiliary graph and coloring need no whole-current convergence. The finite-subgraph version is uniform in outer depth, but its variance loss is
\((V_{H,0}-\operatorname{Var}_{H,h}M)/V_N\), not \(1-\operatorname{Var}_{H,h}M/V_N\). Its zero-field variance is not assumed to equal the original \(V_N\).

## 6. All roots with the same full source: what is and is not paid

The known actual-pin identity remains
\[
E_\pi\frac{b_u}{VF_u}
=K-\frac{2\sum_uw_uF_u^3}{V^2},\qquad
\pi_u=w_uF_u/V.
\]
The star term is at most \(2\Phi_N^2/V_N\to0\). This identity alone is still a restatement of the missing positive amplitude.

For each single actual pin, the even source moments are unchanged, so
\[
D_{u+}=D_0-4F_ub_u-2F_u^4,\qquad
0\le D_0-D_{u+}\le8VF_u^2.
\]
All source-root pinned fourth deficits therefore preserve the unknown original \(K_N\) up to a vanishing error; they do not independently evaluate it.

The newly explicit source-prior experiment chooses \(q_u=w_u/W\) and then the actual pin law, forgetting the root afterward. Its mixture has density
\[
d\bar\mu/d\mu_0=1+M/W=1+a_*X,\qquad a_*=\sqrt V/W.
\]
Its chi-square distance is exactly \(a_*^2\), its total variation at most \(a_*/2\), and its forward relative entropy at most \(a_*^2\). Yet its actual centered third curvature obeys
\[
K=\frac{-\kappa_{3,\bar\mu}(X)}{a_*}+2a_*^2.
\]
Extracting the amplitude requires multiplication by \(W/\sqrt V\to\infty\). Its curvature and the averaged individual pin curvatures differ by the nonnegative term
\[
2\left[\sum_uq_u(F_u/\sqrt V)^3-a_*^3\right].
\]
The root-forgotten mixture is not identified with PN/PD's native marked-current law. With the root retained, the joint spin/root density is \(1+\sigma_u\) and its relative entropy relative to \(q\otimes\mu_0\) is \(\log2\); the small mixture distance cannot be promoted to a whole-record comparison.

### Exact failure example

An \(n\)-leaf ferromagnetic star, all transmissions \(t_n=n^{-1/4}\), source one at every leaf and zero at the center, has
\[
F=1+(n-1)t_n^2,\quad V=nF,\quad
D_0=2n+8n(n-1)t_n^2
+2n(n-1)(n^2+n-3)t_n^4.
\]
Thus every marked source root has \(F/\sqrt V\sim n^{-1/4}\to0\), while \(K\to2\) and \(b_i/(VF_i)=K-2F/n\to2\). All unamplified source-root pin perturbations vanish, while the amplified average remains positive. The center is not a source root. This finite graph family has growing degree and varying couplings; it is only a rigorous logical counterexample, not an original cubic amplitude construction.

## 7. Separation attribution and source intake

The near-pair \(O(((r+1)/N)^3)\) budget was initially independently rederived, but root located the existing result. I read the complete real-response Section 5, equations (21)--(24), and explicitly attributed the six-pair budget to the existing 3.3.1 result. It is not counted as new.

The retained interface is the actual pin tensor
\[
T_{u;abc}=-\kappa_3^{u+}(\sigma_a,\sigma_b,\sigma_c)
=-U_4(u,a,b,c)-2G_{ua}G_{ub}G_{uc}\ge0.
\]
On any retained four-mark set, its difference from the old Ursell sum is at most \(2\sum wF^3\). Combined with the old separation estimate this yields PSR32, with original normalization. No positive separated amplitude is inferred.

Two assigned new peer sources were read completely and checked against their exact blobs:

| Source | Bytes / LF | SHA256 | Blob |
|---|---:|---|---|
| 3.3.4 cubic-damage-source-tail-batch37.md | 21,359 / 236 | dddd315194902a5f5be743408f4d0f1fe0d2b22f08e438f9a875540c82f3a9b7 | e9144dc3eb8948a5e6c375717dde21509d639111 |
| 3.3.5 gram-deletion-covariance-fee.md | 9,801 / 153 | e11771d63b5d502a4e991028a33268e1ad06250091d52770a6f098c48e4891fb | bc23af8ab7624d2dcd305065830ca404554a6f73 |

The first preserves its original Q/query history and proves an occupation tail only at a cubic logarithmic threshold. The second preserves its original initial Gram measure and retains extra matrix fees without bounding the positive-time posterior kernel. Their unread ancestor completion proofs and candidate-review status are not upgraded. Neither source is a premise of the new spin/auxiliary-spin theorem.

AGENTS.md, ENTRY.md, input/problem.md and input/README.md, plus the complete PC main/handoff, were reread. The adopted finite BS coloring, complex estimate and scalar martingale proofs and FT Sections 1--2 were read in the exact scopes recorded in the main. AGENTS2 was not read. All source caches are outside peer directories.

No mathematical program, simulation, symbolic calculation, enumeration or old checker was run in this batch. All new derivations and finite examples were checked analytically; uv/Python was metadata only. The root's independent review is the next adoption gate. After freezing these two files, this author is assigned the separate nonauthor review of radial-counterterm.md.
