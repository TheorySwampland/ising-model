# Critical susceptibility: an amplitude limsup and the remaining Hardy gap

Unit Ising 3.3.6. Investigator `/root/peer_survey_early`. Date 2026-10-12 UTC. One bounded temporary research candidate; no repository or Forum mutation. This is a development note, not an independent review or a claim of literature novelty. The original non-Gaussian conformal-limit problem remains OPEN.

## 1. Exact scope and source decision

Throughout, the state is the zero-field infinite-volume critical free state of the original nearest-neighbor ferromagnetic Ising model on the cubic lattice. Write

\[
 G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},\qquad
 g(k)=G(ke_1),\qquad
 \chi_N=\sum_{\|x\|_\infty\le N}G(x),\qquad
 H_N=\sum_{k=0}^N(k+2)g(k).
 \tag{SL1}
\]

Here \(\chi_N\) truncates the covariance of the infinite state in space. It is not a finite-box susceptibility. No exponent, covariance asymptotic, regular variation, or Binder floor is assumed.

The primary input is [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/pdf/2404.05700v2), Theorem 1.3, equation (1.13): for every sufficiently large integer \(n\),

\[
 g(n)\,[\chi_{4n}+nH_{4n}]\ge c_D>0.
 \tag{SL2}
\]

The factor \(\beta_c^{-1}\) is absorbed in \(c_D\). The source's admissible range is \(N_1\le n\le L(\beta)\), and \(L(\beta_c)=\infty\). Its displayed theorem is therefore genuinely all-scale at this fixed state. The primary's Theorem 1.5 states the d=3 exponent consequence only when the exponent exists. Theorem 1.8 and Remark 1.9 prove bubble divergence and quantitative bubble lower bounds; neither statement supplies the upper control on \(H_N\) needed below.

MMS gives \(g(\|x\|_1)\le G(x)\le g(\|x\|_\infty)\) and monotonicity of \(g\). In particular a cube of radius \(\lfloor n/3\rfloor\) gives, after enlarging one constant to cover small integers,

\[
 g(n)\le K_M\,\frac{\chi_n}{n^3}\quad(n\ge1).
 \tag{SL3}
\]

These two exact-model inputs suffice for the following short candidate. Neither the infrared bound nor critical magnetic continuity is needed in its proof.

## 2. One amplitude proposition

Set

\[
 b_n=\frac{\chi_n}{n^{3/2}},\qquad
 L=\limsup_{n\to\infty}b_n,\qquad
 \ell=\liminf_{n\to\infty}b_n.
 \tag{SL4}
\]

**Proposition.** There exists a model-dependent \(c_*>0\) such that

\[
 \boxed{L\ge\sqrt{c_*}>0.}
 \tag{SL5}
\]

Moreover, if \(L<\infty\), then

\[
 \boxed{0<\ell\le L<\infty,\qquad \ell L\ge c_*.}
 \tag{SL6}
\]

Thus an eventual upper bound \(\chi_n\le M n^{3/2}\) implies an eventual lower bound at that same power, with a lower constant of order \(1/M\). The conclusion without the extra upper bound is SL5, not an all-scale lower bound.

**Proof.** Suppose first that \(L<\infty\), and fix any \(M>L\). Choose an integer \(K\ge1\) such that

\[
 \chi_k\le M k^{3/2}\quad\text{for every }k\ge K.
 \tag{SL7}
\]

The finite initial contribution
\(A_K=\sum_{k=0}^{K-1}(k+2)g(k)\) depends on \(K\), and is not asserted to be uniformly bounded. For \(n\ge K\), SL3 and \(k+2\le3k\) give

\[
 \begin{aligned}
 H_{4n}
 &\le A_K+3K_M M\sum_{k=K}^{4n}k^{-1/2}\\
 &\le A_K+12K_M M\sqrt n.
 \end{aligned}
 \tag{SL8}
\]

Also \(\chi_{4n}\le8M n^{3/2}\). Let \(B=8+12K_M\). Inserting these bounds and SL3 into SL2 yields

\[
 c_D
 \le K_M b_n\left(BM+\frac{A_K}{\sqrt n}\right).
 \tag{SL9}
\]

For this fixed \(M\) and \(K\), let \(n\to\infty\). With
\(c_*=c_D/(K_MB)>0\),

\[
 \ell\ge\frac{c_*}{M}.
 \tag{SL10}
\]

If \(L=0\), then \(\ell=0\), contradicting SL10 for any \(M>0\). Thus \(0<L<\infty\), and letting \(M\downarrow L\) proves SL6. Since \(\ell\le L\), it also gives \(L^2\ge c_*\). If instead \(L=\infty\), SL5 holds immediately; SL6 makes no claim in that case. This proves the proposition. \(\square\)

For real radii use \(\chi(R)=\chi_{\lfloor R\rfloor}\). The multiplier \((\lfloor R\rfloor/R)^{3/2}\to1\) transfers both limits without changing their values. In particular there are arbitrarily large real scales with \(\chi(R)\ge cR^{3/2}\), for one fixed positive \(c\). A global asymptotic \(\chi(R)=o(R^{3/2})\), including an eventual upper bound \(CR^{3/2}/(\log R)^a\) with \(a>0\), is excluded. None of these conclusions bounds \(\chi(R)\) from below at every scale when \(L=\infty\).

## 3. The exact missing Hardy control

The denominator in SL2 cannot be replaced by \(C\chi_{4n}\) merely because \(\chi_N\) is increasing. Let

\[
 F_N=\sum_{k=0}^N(k+1)^2g(k).
\]

The already established MMS shell comparison is \(F_N\asymp\chi_N\). Put
\(a_k=(k+2)/(k+1)^2\). Discrete summation by parts gives the exact identity

\[
 H_N=a_NF_N+\sum_{k=0}^{N-1}(a_k-a_{k+1})F_k,
 \qquad
 a_k-a_{k+1}
 =\frac{k^2+5k+5}{(k+1)^2(k+2)^2}.
 \tag{SL11}
\]

All coefficients are positive, with \(a_N\asymp(N+1)^{-1}\) and
\(a_k-a_{k+1}\asymp(k+1)^{-2}\). Hence

\[
 H_N\asymp
 \frac{\chi_N}{N+1}
 +\sum_{k=0}^{N-1}\frac{\chi_k}{(k+1)^2}.
 \tag{SL12}
\]

The sufficient all-scale estimate would therefore be

\[
 \sum_{k=0}^{N-1}\frac{\chi_k}{(k+1)^2}
 \le K_H\frac{\chi_N}{N+1}
 \quad\text{for all large }N,
 \tag{SL13}
\]

with one constant \(K_H\). Under SL13, \(H_{4n}\le C\chi_{4n}/n\), and SL2–SL3 imply \(\chi_{4n}^2\ge cn^3\); choosing \(n=\lfloor N/4\rfloor\) pays the desired lower bound at every large integer and real scale.

A sufficient additional relative-growth assumption is, for some fixed \(p>1\) and \(A<\infty\),

\[
 \chi_k\le A\left(\frac{k+1}{N+1}\right)^p\chi_N
 \quad(0\le k\le N)
 \tag{SL14}
\]

at every sufficiently large \(N\). Inserting this into SL12 and summing \(\sum_{k<N}(k+1)^{p-2}\le C_p(N+1)^{p-1}\) proves SL13. Thus full regular variation is not logically necessary; a uniform relative growth estimate of this kind would suffice. It is an additional hypothesis here.

The paid sliding infrared estimate has the different direction

\[
 \chi_N/N^2\le C_{\rm IR}\,\chi_k/k^2\quad(N\ge k\ge1).
 \tag{SL15}
\]

For fixed \(\chi_N\), this lower-bounds the smaller-scale mass. It does not provide the upper bound on smaller-scale mass in SL13 or SL14. Absolute \(\chi_N/N^{4/3}\to\infty\), bounded fixed-factor doubling, and critical magnetic continuity do not supply a documented derivation of SL13. This note does not prove that all exact-model information in the stronger reflected inequality (1.12) could never do so; the already paid scalar relaxation and scale comparisons do not close that step.

There is also an existing concrete caution, not a new counterexample. The original unit's susceptibility note constructs
\(g_T(k)=[e^{-k/T}+T^{-1}]/[(1+T^{-1})(k+1)]\). Its established estimates give, at \(N\asymp T^{3/2}\),
\(F_T(N)\asymp T^2\), \(H_T(N)\asymp T\), and thus
\(NH_T(N)/F_T(N)\asymp T^{1/2}\to\infty\).
Those scalar profiles satisfy the note's uniform interpolation inputs. Their explicit estimates also give a sliding bound with uniform constants. They are not asserted to be original critical Ising covariances, and each fixed profile does not refute a model-dependent eventual bound. The family identifies the failure of a uniform absorption argument based on those scalar controls; it cannot decide the fixed cubic model.

## 4. Deduplication and consequences for the active route

The following complete pinned peer notes were read at repository commit `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`:

| Note | Git blob | Relevant existing conclusion |
| --- | --- | --- |
| original unit, `work/susceptibility-bound.md` | `4e52753101323f8d104c95965d2e9829aebdff97` | All-scale \(4/3\) lower bound, limsup logarithmic exponent at least \(3/2\), scalar comparison family. |
| original unit, `work/susceptibility-growth-refinement.md` | `291f4e8547cb2201c2b0be9a8de993ea032d4d8b` | Strict all-scale \(\chi_N/N^{4/3}\to\infty\), with no rate. |
| Ising 3.3.2, `work/review-susceptibility-growth-adoption.md` | `22771a99697143861cf82558d14db4f56ecc305f` | Full independent adoption of those critical statements; correct order of limits. |
| original unit, `work/radial-mass-representation.md` | `a5bf0eb4a3ad38b1835aa7789ff63db8a3090be2` | Tangent-based asymptotic improvement of the sliding comparison's constant, still in its existing direction. |

The underlying tangent proof of the last note was not re-audited in this bounded task and is not an input to SL5–SL6. GitHub searches for the relevant phrases returned no matches, which is not evidence of repository-wide absence. Another agent's existing eight-unit reading memory likewise did not recall the precise amplitude proposition; this is a limited deduplication statement, not a priority claim.

Own B16 `work/batch16-magnetic-crossover-boundary.md` and B17 `work/batch17-boundary-certificate-cost.md` were read completely. Their respective SHA-256 hashes at the read are `dd80873419d373b647ff45be5b98b74cb40cb87406c5a330d121484ceba32cc3` and `a4d89c40b2f0ba345e7528a24b472c9a66f68573db533a368afb5b0730612983`. B16 MC15–16 shows the all-scale \(3/2\) lower bound is necessary for its homogeneous fixed-amplitude magnetic gate. B17 BC2–5 and BC29 impose the same necessary cost on the common affine boundary certificate. They do not claim it sufficient.

SL5 strengthens the previously read limsup logarithmic-exponent statement to a positive limsup amplitude. SL6 records precisely when this argument would become an all-scale result. It leaves open the case \(\limsup\chi(R)/R^{3/2}=\infty\) with possible arbitrarily low normalized values at other scales; no such sequence is asserted to exist in the actual model. Consequently this bounded investigation does not pay MC16, the boundary amplitude upper bound, a positive uniform Binder deficit, full-scale convergence, or conformal covariance. It supplies no all-scale \(R^{3/2}\) lower bound with a logarithmic loss either.

