# Finite source-frequency approximations of the complete SCT response

Ising 3.3.10, batch 16, 2026-10-12 UTC.  
Author: /root/survey_early. Read baseline:
caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c.  
Status: accepted [independent noncontributor review](../msg/batch16-source-frequency-review.md), with author readback. Only this status sentence changed after the reviewed mathematical freeze; exact identities are recorded in the [batch scope](../msg/review-batch16-scope.md). The original complete problem remains open.

This note makes the previously exact source Fourier expansion quantitative.
For a common bounded smooth source family, a source-independent OS subspace
of dimension \(O(a^{-\eta})\), for every prescribed \(\eta>0\), suffices
up to a paid error tending to zero at each fixed radius. For the actual
recentered SCT kernel, a three-dimensional sum-coordinate expansion gives
a source-dependent subspace of dimension \(O(\log^6(2/a))\) when the
admissible deterministic shell cutoff is chosen in Gevrey class two.
The physical scalar approximation retains the \(R^{1/2}\) radius cost.
Arbitrary smooth external sources need not be Gevrey.

These are approximation statements. The literal unrecentered shell
already has one stress profile paired with one two-field source product.
Its direct OS bound has radius cost \(R^{3/2}\), and rank one alone
does not improve its divergent mesh factor. No estimate for the
remaining signed stress amplitude, no bound on the entire CS33
projector, and no conformal or non-Gaussian limit are proved here.

## 1. Exact objects and the two inherited analytic inputs

The law is the prescribed critical free nearest-neighbor Ising state.
Retain exactly SK2--SK7: the original normalized field
\(\Phi_a(h)=b_a\sum_x\sigma_xh(ax)\), the actual vertex and plaquette
component grids, the raw tracefree tensor \(\widetilde Q\), and
\(T_a^0(H)\) with **no extra \(a^3\)**. For a complete deterministic
kernel \(\mathbb H(u;y,z)\), its response is the finite original sum

\[
\mathfrak R_a^{\rm M}(\mathbb H)
=b_a^2\sum_{v,w}\sum_{i\le j}\nu_{ij}
 \sum_{u\in\Gamma_{ij}^a}
 \mathbb H_{ij}(u;av,aw)
 \mu[\widetilde Q_{ij}(u)\sigma_v\sigma_w].
\tag{SF1}
\]

Each cap uses its own original coordinate OS space, with source-side
inner product \((A,B)_\theta=\mu[(\theta\overline A)B]\).
Cap profiles are symmetric and pointwise tracefree, all their actual
stress endpoints lie strictly across the chosen plane from the sources,
and their coefficients are zero-extended on their own component grids.
The inputs are SK6/DO24 and SK3/AN8:

\[
\|T_a^0(H)\|_\theta\le C\mathscr D_a(H)^{1/2},\qquad
\|A_a(h,j)\|_\theta\le C_{\rho}w_R,
\quad A_a(h,j)=\Phi_a(h)\Phi_a(j)-\mu[\Phi_a(h)\Phi_a(j)].
\tag{SF2}
\]

Here \(|h|,|j|\le\rho\), with one common compact positive envelope.
Under the original same-mesh bump premise M0 one may use \(w_R=1\).
Under the additional pointwise power and normalization premise AN10
one may use \(w_R=R^{-2\Delta}\), by the two-crossing estimate AN11.
These premises are not proved by this note; their existing scope,
including the sufficiently-small original meshes, is retained.
Multiplication by a complex phase does not change the envelope.
Since \(\mu T_a^0(H)=0\), centering the source changes no response.

All statements below are first finite-mesh statements. The outer limit,
where invoked, remains \(\lim_{R\to\infty}\limsup_{a\to0}\).

## 2. A common source-independent space for smooth kernels

Fix \(Q=c+(-L,L)^3\) and \(\rho\in C_c^\infty(Q)\), with \(\rho=1\)
on both source projections of every kernel under consideration.
Write \(Y=(y,z)\), \(\mathbf n=(k,l)\in\mathbb Z^6\), and use the
exact SK8 Fourier coefficients \(\mathbb H_{\mathbf n}^\gamma(u)\)
of each cap. Then SK10, with exact centering, reads

\[
\mathfrak R_a^{\rm M}(\mathbb H)
=\sum_\gamma\sum_{\mathbf n\in\mathbb Z^6}
 \mu[T_a^0(\mathbb H_{\mathbf n}^\gamma)
            A_a(\rho e_k,\rho e_l)].
\tag{SF3}
\]

No source pair is replaced by its absolute value. In particular, all
source-dependent translations and all midpoint parity classes in a
complete SK22 kernel remain in SF3.

Assume, for every fixed integer \(s\), uniform bounds through source
order \(s\) of amplitude \(C_s A_R\) and spatial derivative amplitude
\(C_s A_R/R\), on stress support of volume \(O(R^3)\). These are
exactly the SK25 bounds for the complete recentered kernel and for
each fixed center term or complete remainder. A bounded family means
one common compact source support and all fixed smooth seminorms
bounded; constants \(C_s\) may depend on that family.

Let \(P_K\) retain \(\|\mathbf n\|_\infty\le K\), always restoring
the original source cutoffs:
\[
(P_K\mathbb H^\gamma)(u;y,z)
=\rho(y)\rho(z)
 \sum_{\|(k,l)\|_\infty\le K}
       \mathbb H_{kl}^\gamma(u)e_k(y)e_l(z).
\]
In particular the truncated response is still a compact finite
source sum; the periodic Fourier polynomial is not extended by
itself to all source vertices. The discrete
Dirichlet Sobolev quantity \(\mathcal J_{a,s}\) of SK14 obeys
\(\mathcal J_{a,s}\le C_s a^{-1/2}R^{1/2}A_R\).
Hilbert-valued Parseval and weighted Cauchy--Schwarz give, for \(s>3\),

\[
\begin{split}
\sum_{\|\mathbf n\|_\infty>K}
 \mathscr D_a(\mathbb H_{\mathbf n}^\gamma)^{1/2}
&\le
 \left(\sum_{\|\mathbf n\|_\infty>K}
             \langle\mathbf n\rangle^{-2s}\right)^{1/2}
 \left(\sum_{\mathbf n}\langle\mathbf n\rangle^{2s}
             \mathscr D_a(\mathbb H_{\mathbf n}^\gamma)\right)^{1/2}\\
&\le C_s K^{3-s}a^{-1/2}R^{1/2}A_R,\\
|\mathfrak R_a^{\rm M}(\mathbb H)
       -\mathfrak R_a^{\rm M}(P_K\mathbb H)|
&\le C_s w_R a^{-1/2}R^{1/2}A_R K^{3-s}.
\end{split}
\tag{SF4}
\]

The first factor is bounded by comparison with a six-dimensional
radial integral. The second is the actual-grid discrete Dirichlet
norm after source differentiation, so zero-extension boundary
differences are included. The last line uses SF2 separately in each
cap; it never identifies their OS spaces.

For any prescribed \(\eta>0\), choose
\(K(a)=\lceil a^{-\eta/6}\rceil\) and any fixed integer
\(s>3+3/\eta\). Then

\[
\dim V_{a,R,K}^{\gamma}\le(2K+1)^6=O(a^{-\eta}),\qquad
|\mathfrak R_a^{\rm M}(\mathbb H)
       -\mathfrak R_a^{\rm M}(P_K\mathbb H)|
\le C_s w_R R^{1/2}A_R
              a^{\eta(s-3)/6-1/2},
\tag{SF5}
\]

where
\[
V_{a,R,K}^{\gamma}
=\operatorname{span}_{\mathbb C}
\{A_a(\rho e_k,\rho e_l):\|(k,l)\|_\infty\le K\}
\]
is taken after the original OS null quotient.
This space is independent of the kernel and of the selected member
of the source family. Its dimension bound does not assert that the
full physical pair Gram space or CS33 retained space has this rank.
The constants in SF5 are uniform on the stated family and all
large fixed radii. Higher smooth seminorms, rather than an
unproved modulus of microscopic correlations, pay smaller choices
of \(\eta\).

A single common family of spaces with dimension \(a^{-o(1)}\)
can also be selected. In SF5 take \(\eta_j=1/j\) and
\(s_j=6j+4\); let \(C_j\ge1\) be the resulting family-uniform
error constant. Choose decreasing \(a_j\downarrow0\) with
\(a_j\le\min(e^{-j^2},C_j^{-4})\).
For \(a\le a_1\) put \(j(a)=\max\{j:a\le a_j\}\) and
\(K(a)=\lceil a^{-1/(6j(a))}\rceil\).
Then \(j(a)\to\infty\), the dimension is at most
\(C a^{-1/j(a)}=a^{-o(1)}\), and the error is at most
\(Cw_RR^{1/2}A_Ra^{1/4}\).
This deterministic schedule uses the common smooth seminorm
bounds. It provides no numerical rate uniform over unrestricted
smooth source families.

## 3. The actual SCT kernel depends on one source sum

For the next construction put \(s=y+z-2c\) and \(t=u-c\).
With the exact continuous/corrected strains of SR9,

\[
F_R^0=\mathcal C(\chi_RK_p),\qquad
F_R^a=\mathcal E^a(\chi_RK_p),\qquad
K_p(t)=2(p\cdot t)t-|t|^2p,
\]
the complete SK22 profile is exactly

\[
\mathbb H_{\rm rec}^{\epsilon}(u;y,z)
=f(y)g(z) B_{{\rm rec},R}^{\epsilon}(t;s),\qquad
B_{{\rm rec},R}^{\epsilon}(t;s)
=\tfrac12[F_R^\epsilon(t)-F_R^\epsilon(t-s)],
\quad \epsilon\in\{0,a\}.
\tag{SF6}
\]

The scalar factors \(f,g\) will remain outside the Fourier expansion.
The source cutoff equals one on their supports, so
\(|f|,|g|\le C_{f,g}\rho\); this scalar factor is absorbed in
SF2. No identification of a unit plateau with an arbitrarily
large source envelope is needed.
Choose once a cube \(S=(-L_s,L_s)^3\) and a real compact plateau
\(\kappa\in C_c^\infty(S)\), equal to one on every actual source
sum from the common source support. Its support has a fixed bounded
radius \(D\). Increase the minimum radius \(R_0\), depending on that
support, so that every shift by \(s\), \(s/2\), or
\((1\pm q)s/2\), \(0\le q\le1\), lies well inside the shell collar.
For example \(R\ge128(1+r_*+D)\), \(a\le\min(1/2,R/100)\)
is more than sufficient.

Use the existing six angular caps \(w_\gamma(u-c)\), evaluated
at each actual tensor center. The same multiplier applies to all
diagonal entries at their common vertex. On the annulus their
first spatial derivatives are \(O(R^{-1})\). Each cap times a
shifted profile has support in \(R/2\le|u-c|\le3R\).
For the cap \(\gamma=(j,\varepsilon)\), choose the existing legal
site plane \(\varepsilon x_j=an_\gamma\) with
\(|an_\gamma-(\varepsilon c_j+R/12)|\le a/2\).
The cap condition is
\(\varepsilon(u_j-c_j)\ge|u-c|/3\).
Thus each full stress endpoint is beyond the plane by at least
\(R/12-3a/2>0\), and each source is inside it by at least
\(R/12-r_*-a/2>0\). The correction enlarges support
by at most \(a/2\); it does not move an actual plaquette center.
The cap products vanish in a neighborhood of \(u=c\), so extension
through the apparent angular singularity there is identically zero.

Define

\[
\begin{split}
K_n^{\gamma,\epsilon}(u)
&=(2L_s)^{-3}\int_S
 w_\gamma(u-c)\kappa(s)
 B_{{\rm rec},R}^\epsilon(u-c;s)
 e^{-i\pi n\cdot s/L_s}\,ds,\\
q_n(y)&=e^{i\pi n\cdot(y-c)/L_s}.
\end{split}
\tag{SF7}
\]

Smooth torus Fourier inversion is exact on the actual source sums.
The phase identity \(e^{i\pi n\cdot(y+z-2c)/L_s}=q_n(y)q_n(z)\)
therefore gives

\[
\boxed{\displaystyle
\mathfrak R_a^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})
=\sum_\gamma\sum_{n\in\mathbb Z^3}
 \mu[T_a^0(K_n^{\gamma,\epsilon})
                 A_a(fq_n,gq_n)].}
\tag{SF8}
\]

Every coefficient is symmetric and pointwise tracefree. For real
data, \(K_{-n}=\overline{K_n}\) and the source at \(-n\) is the
conjugate source at \(n\), so conjugate terms give the original real
response. Complex \(f,g\) follow by bilinearity; equivalently enlarge
each real span by the real and imaginary source components.
This changes dimension bounds only by a fixed factor.

For a merely smooth preassigned shell cutoff, the argument of SF4
in dimension three gives tail
\(C_s w_R a^{-1/2}R^{1/2}|p|K^{3/2-s}\), \(s>3/2\).
Thus a subpower rank is already available in three dimensions.
The faster bound below has an explicitly stronger deterministic
cutoff premise.

## 4. Gevrey cutoffs and a mesh-uniform exponential Fourier tail

Choose the admissible radial shell cutoff and the auxiliary plateau
\(\kappa\) in Gevrey class two: derivatives of total order \(m\)
are bounded by \(CA^m(m!)^2\). This is a choice of auxiliary smooth
coefficients; it is not a regularity assertion about arbitrary
previously fixed smooth cutoffs or about the external sources.

Here is an elementary construction and the bound needed below.
The flat function \(h(x)=e^{-1/x}\) for \(x>0\), and zero for
\(x\le0\), has the displayed derivative bound on each bounded
interval. For \(x>0\), Cauchy's formula on a complex disk of radius
\(x/2\) gives \(m!(2/x)^m e^{-c/x}\); maximizing in \(x\) bounds
this by \(C^m(m!)^2\). Every derivative tends to zero at zero.
The transition \(h(x)/(h(x)+h(1-x))\) on \([0,1]\), continued
constantly outside, has the same bounds. The denominator is
bounded below; differentiating its inverse inductively and using
\(j!(m-j)!\le m!\) proves closure under this inverse, and Leibniz
proves closure under finite products. Applying such a transition
to \(|t|^2/R^2\), with plateau on \([0,1]\) and zero on
\([4,\infty)\), constructs the radial shell. Polynomial composition
preserves this bound: its order-\(m\) chain rule uses only first
and second polynomial derivatives, and the finite factorial
convolutions are absorbed in \(A^m\). Products of one-dimensional
plateaus construct \(\kappa\).

In particular, writing \(m=|\alpha|\), the actual two strains obey

\[
\|\partial^\alpha F_R^\epsilon\|_\infty
 \le C|p|R^{1-m}A^m(m!)^2,\qquad
\|\partial^\alpha(F_R^a-F_R^0)\|_\infty
 \le C|p|a^2R^{-1-m}A^m(m!)^2.
\tag{SF9}
\]

To check mesh uniformity, retain the exact SR9 correction
\(u_j=v_j-a^2\partial_j^2v_j/24\) and write each half-step difference
as
\(D_{a,i}h(t)=\int_{-1/2}^{1/2}\partial_i h(t+aqe_i)\,dq\).
There is no \(1/a\) derivative loss. Derivatives of \(v=\chi_RK_p\)
of order \(m+j\), for the finitely many \(j\le5\) required by
the difference and its Taylor error, cost
\(C|p|R^{2-m-j}A^{m+j}((m+j)!)^2\).
For each fixed \(j\), its extra polynomial in \(m\) is absorbed
in a larger exponential constant \(A^m\). The correction has
factor \(a^2\), and \(a/R\le1/100\).
Centered Taylor's integral remainder gives the second SF9 bound.
The constant correction to the interior quadratic generator is
killed by the difference, so the inner strain vanishes exactly,
as in SR9/SH10. Oddness, trace zero, and the outer support bound
are all preserved.

For the recentered difference use its integral of one derivative
over the bounded segment from \(t-s\) to \(t\).
For every multi-index \(\alpha\) in \(s\), this gives

\[
\begin{split}
\|\partial_s^\alpha(\kappa(s)B_{{\rm rec},R}^\epsilon(t;s))
       \|_\infty
 &\le C|p|A^{|\alpha|}(|\alpha|!)^2,\\
\|\nabla_t\partial_s^\alpha
       (\kappa(s)B_{{\rm rec},R}^\epsilon(t;s))\|_\infty
 &\le C|p|R^{-1}A^{|\alpha|}(|\alpha|!)^2.
\end{split}
\tag{SF10}
\]

For \(\alpha=0\) the bounded segment is what removes the original
factor \(R\). For positive source derivative order the added
derivatives of \(F_R\) have at least that same gain; derivatives
falling on \(\kappa\) are handled by Leibniz. Multiplying by the
caps needs only their first \(t\) derivative, since they are
independent of \(s\). Their own Gevrey regularity is unnecessary.

Take the actual discrete spatial difference of SF7 before
integrating by parts in \(s\). The mean-value formula and SF10
give, for each order \(m\), the bound
\(C|p|(a/R)A^m(m!)^2\) on its \(s\) derivative.
Integration by parts \(m\) times in a coordinate with
\(|n_j|=\|n\|_\infty\) has no boundary terms because \(\kappa\)
vanishes near the source torus boundary. Choosing
\(m=\lfloor c\sqrt{\|n\|_\infty}\rfloor\), and using
\(m!\le m^m\), proves

\[
\begin{split}
|K_{n,ij}^{\gamma,\epsilon}(u+ae_\ell)
                     -K_{n,ij}^{\gamma,\epsilon}(u)|
 &\le C|p|(a/R)e^{-c_1\sqrt{\|n\|_\infty}},\\
\mathscr D_a(K_n^{\gamma,\epsilon})^{1/2}
 &\le C|p|a^{-1/2}R^{1/2}
                    e^{-c_1\sqrt{\|n\|_\infty}}.
\end{split}
\tag{SF11}
\]

The second line counts \(O(a^{-3}R^3)\) actual centers, including
the boundary collar after zero extension. All constants are
independent of mesh, radius, and mode. The number of modes with
\(\|n\|_\infty=j\) is \(O((1+j)^2)\); this polynomial can be
absorbed into a smaller exponential constant. Consequently

\[
\boxed{\displaystyle
\left|\mathfrak R_a^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})
 -\sum_\gamma\sum_{\|n\|_\infty\le K}
  \mu[T_a^0(K_n^{\gamma,\epsilon})A_a(fq_n,gq_n)]\right|
\le C_{f,g}w_R|p|a^{-1/2}R^{1/2}e^{-c_2\sqrt K}.}
\tag{SF12}
\]

For every fixed \(\tau>0\), choose
\(K(a)=\lceil C_\tau\log^2(2/a)\rceil\), with
\(c_2\sqrt{C_\tau}>\tau+1/2\). The error is then at most
\(C_{f,g,\tau}w_R|p|R^{1/2}a^\tau\), while the source span has
dimension at most \((2K+1)^3=O(\log^6(2/a))\).
The exponent constant depends on the fixed geometry and cutoffs.
Uniform envelopes make SF12 uniform over bounded smooth \(f,g\)
families; nevertheless the span of \(A_a(fq_n,gq_n)\) depends on
the chosen \(f,g\). A common space for all such sources is SF5,
not this source-specific polylogarithmic count.

## 5. Fixed center terms, the full remainder, and both first pieces

The same three-dimensional construction applies without discarding
any component of SK22--SK23. After factoring \(f(y)g(z)\), use

\[
\begin{split}
B_{k,R}^\epsilon(t;s)
 &=\frac{((s/2)\cdot\nabla)^{2k+1}}{(2k+1)!}
            F_R^\epsilon(t-s/2),\\
B_{{\rm rem},N,R}^\epsilon(t;s)
 &=\frac1{2(2N)!}\int_0^1(1-q)^{2N}
 \left[((s/2)\cdot\nabla)^{2N+1}
        F_R^\epsilon(t-(1-q)s/2)\right.\\
 &\hspace{42mm}\left.
       +((s/2)\cdot\nabla)^{2N+1}
        F_R^\epsilon(t-(1+q)s/2)\right]\,dq .
\end{split}
\tag{SF13}
\]

For each fixed \(k,N\), SF10--SF12 hold with the amplitude \(|p|\)
replaced respectively by \(C_k|p|R^{-2k}\) and
\(C_N|p|R^{-2N}\). Indeed, source differentiation either
differentiates the bounded polynomial \(s\), or adds a derivative
to \(F\); it never lowers the already present \(2k+1\) or
\(2N+1\) derivatives of \(F\). The finite-order factorial shifts
are absorbed exactly as in SF9. The integral is over a fixed
compact interval and every shifted support was included in Section 3.
These statements hold for each fixed expansion order; no constant
uniform in \(k\) or \(N\), and no growing-order Taylor limit, is claimed.

For the first term, the exact SK30 decomposition is
\[
((s/2)\cdot\nabla)F_R^\epsilon
=\mathcal E^\epsilon(\chi_R L_{p,s/2})
 +\mathcal E^\epsilon(((s/2)\cdot\nabla\chi_R)K_p),
\quad \mathcal E^0=\mathcal C.
\]
Both are evaluated at \(t-s/2\), both have the \(k=0\) bounds,
and both are expanded. The cutoff-shift term is not zero
(SK30/SR34 gives its explicit witness); it is not removed by
the fact that \(L_{p,s/2}\) is an interior similarity.

All these assertions also apply to the corrected-minus-continuous
differences. Their amplitudes in SF11--SF12 are, respectively,
\(C|p|a^2R^{-2}\),
\(C_k|p|a^2R^{-2k-2}\), and
\(C_N|p|a^2R^{-2N-2}\).
Thus the already paid full scalar stencil comparisons SK28 are
compatible with the truncation. No new Wick or connected-channel
estimate is asserted; those channels retain SK27--SK29 and their
additional normalization condition.

## 6. Optional composition with the actual CS far Gram projection

The preceding approximations do not need a spectral cutoff.
They can also be placed inside the existing CS retained space.
Under the bounded-frame hypotheses and the selected threshold of
CS20--CS31, replace each source vector \(A_\nu\) by
\[
\widehat A_\nu^\gamma
 =P_{{\rm far},+}^\gamma A_\nu^{\rm far}.
\]
The near mask acts on the exact unordered physical pair
coefficients; it is not treated as an OS contraction.
CS30 gives \(\|\widehat A_\nu^\gamma\|_\theta\le Cw_R\),
uniformly in the source frequencies. For the three-dimensional
formula this also follows directly from its modulated sources
\(fq_n,gq_n\), with the same common envelope.

The total difference between the original response and the
finite retained-mode response is bounded by

\[
Cw_RR^{1/2}A_R
 [\,\zeta_a+a^{-1/2}(\delta_a+a)^3\,]
\quad+\quad\text{the corresponding SF4 or SF12 tail}.
\tag{SF14}
\]

For the first term use the actual CS31 comparison. For the
three-dimensional representation one can equivalently prove it
mode by mode using CS30, the low-spectrum bound
\(C\sqrt a\,\zeta_aw_R\), and the summable SF11 sequence.
Masking and projecting are fixed finite linear operations on the
source variables and commute with the exact Fourier expansions.
With the existing \(\delta_a=a^{11/12}\) and
\(\zeta_a=\log^{-1/2}(1/a)\), all SF14 errors vanish at each fixed
radius. In particular the smooth Fourier truncation error does
not add a new divergent normalization cost.

Now take \(V^\gamma\) to be the span of the finitely many
\(\widehat A_\nu^\gamma\) retained in the chosen formula, and
let \(P_V^\gamma\) be its true OS orthogonal projection.
Its dimension is at most the corresponding SF5 or SF12 count
and at most the existing CS retained rank. Put
\(S_\nu^\gamma=\theta_\gamma
       \overline{T_a^0(K_\nu^\gamma)}\); then
\((S_\nu^\gamma,A_\nu^\gamma)_\theta
 =\mu[T_a^0(K_\nu^\gamma)A_\nu^\gamma]\).
The finite retained response has the rigorous sufficient bound

\[
|\mathfrak R_{a,K,{\rm far},+}^{\rm M}|
\le Cw_R\,\mathcal L_{a,R,K},\qquad
\mathcal L_{a,R,K}
=\sum_\gamma\sum_{\nu\ {\rm retained}}
 \|P_V^\gamma S_\nu^\gamma\|_{\theta_\gamma}.
\tag{SF15}
\]

The same statement without the CS preprocessing holds with the
unfiltered source vectors and the appropriate SF4/SF12 error only.
No inverse eigenvalue estimate is used in defining this projection:
the finite Gram pseudoinverse, if used to evaluate it, is the
ordinary orthogonal projection after the OS null quotient.

Under AN10, a bound
\[
\limsup_{a\to0}\mathcal L_{a,R,K(a)}
 \le C_{f,g}|p|R^\kappa,\qquad \kappa<2\Delta,
\tag{SF16}
\]
uniform for all large fixed \(R\), would pay this complete
two-field SCT shell. For a source family its correct quantifier
is \(\limsup_a\sup_{(f,g)\in\mathcal K}\), with one common
envelope and, in the generic six-dimensional construction,
one common space. SF16 remains unproved. It is a sufficient
bound on the actual profiles seen by selected smooth source
directions, not a claim equivalent to the whole CS33 norm.

## 7. Payoff, limitations, and proof provenance

The nontrivial quantitative content is that a smooth-kernel tail
can be paid with the existing raw OS estimate, preserving the
recentring radius gain and all original source dependence. For
the common family construction the relevant source space can
grow more slowly than any prescribed power of \(1/a\).
For a fixed source pair and an explicitly chosen Gevrey shell,
only polylogarithmically many sum-coordinate modes are needed.
The full CS retained rank remains whatever the actual Gram
spectrum gives; SF14--SF16 test a smaller family of directions.

This does not control the norm of even one remaining stress
direction. The old literal expression
\(\mu[T_a^0(F_R^\epsilon(\cdot-c))\Phi_a(f)\Phi_a(g)]\)
already has a rank-one source representation. Its direct raw
Dirichlet budget is \(a^{-1/2}R^{3/2}\), whereas the complete
recentered formulas have \(a^{-1/2}R^{1/2}\).
Neither rank count removes \(a^{-1/2}\).
The abstract rank-one obstruction GT29 remains compatible with
all the present approximation statements.
For a shell cutoff fixed in advance outside Gevrey class two,
only the smooth bounds of Section 2 and the smooth version after
SF8 have been proved. No invariance of an unknown limiting shell
response under a change of cutoff is used.
No signed amplitude, compact Ward identity, scalar trace/Weyl
control, non-Gaussian lower bound, pure-power normalization, or
full-mesh field limit has been supplied.

Actual new reading for this branch is the bounded six-unit survey
recorded in [batch16-survey-early.md](../msg/batch16-survey-early.md),
and the displayed operative sections of the following target-unit
inputs at the fixed baseline. Existing review labels are not new
proofs and are not being counted as a fresh full ancestry audit.

| Input | New scope used here |
|---|---|
| [sct-kernel-response.md](sct-kernel-response.md) | Actual tensor and source Fourier construction SK2--SK18; all complete profiles, remainders, stencil comparisons and both first pieces SK22--SK30. |
| [sct-annulus-response.md](sct-annulus-response.md) | Centered source bounds AN7--AN11, including the additional power premise and true crossed-plane distance. |
| [gram-stress-response.md](gram-stress-response.md) | Actual finite source Gram, source coefficients, fixed-projector Fourier interface GT18--GT21, and the stated rank-one nonimplication GT29. |
| [cubic-stress-response.md](cubic-stress-response.md) | Actual raw tensor/OS budget CS4--CS6; close-source and projected scalar interface CS30--CS33. The full earlier close-frame spectral proof is adopted at its stated hypotheses, not newly re-proved. |
| [sct-center-response.md](sct-center-response.md), blob 1f62e80942d1aa390be51797cbea3ba7d2fedac7 | New read from LF1 through LF330: exact component grids, midpoint inversion, complete half-step correction SR9, shell support and complete odd Taylor remainder SR13--SR16. |
| [conformal-shell-phase.md](conformal-shell-phase.md), blob 20379617709852cc0a8af2f8f6e15594525df895 | New read LF1--230: complete corrected stencil, interior cancellation, coefficient derivative estimates and six angular cap construction SH6--SH14. |

No new external theorem is imported. The Fourier tail, Gevrey
construction, actual-stencil factorial bounds and finite-source
space statements are proved above. The parent supplied the
sum-coordinate observation and the request to distinguish it
from the trivial rank-one shell. The proof and limitations were
then developed here; this is not an independent discovery claim.
Only this unit's files were written. No remote write, peer edit,
numerical experiment, or original-problem closure is reported.
