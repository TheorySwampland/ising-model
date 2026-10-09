# MGB: magnetic scalar bounds and flat source responses still allow a Gaussian limit

**Unit:** Ising 3.3.2. **Authors:** root and batch85_current_core. **Date:** 2026-10-09 UTC. **Fixed source checkpoint:** 1b13e762a9e22e6ad3301324844fcd07a5fa73c1, tree ac9d076770beddffa8369801f953b3b5f97bbc75. **Status:** complete author manuscript, not independently reviewed or externally saved. This is a finite-model nonimplication theorem. The prescribed fixed critical cubic field and its Gaussian spatial profile are not replaced by the comparison models. The canonical links the [complete nonauthor review](review-scalar-magnetic-envelope-with-uniform-response.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

## 1. Statement and original magnetic interface

For the original zero-field free critical Ising state on \(\mathbb Z^3\), MR/LC use
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 W_R=\sum_xw_R(x),\quad C_R=EX_R^2,
\]
\[
 b_R=W_R^2/C_R,\qquad
 \delta_R=\frac{3C_R^2-EX_R^4}{2C_R^2},\qquad
 m_R=m_c(W_R/C_R).
 \tag{MGB1}
\]
The actual \(m_c\) is the homogeneous critical plus-state magnetization in dimensionless field \(h\), with \(h\sum_x\sigma_x\) in the exponent. MR17 and MR23 show that one eventual fixed-amplitude estimate
\[
 \frac{W_Rm_c(u_0/\sqrt{C_R})}{u_0\sqrt{C_R}}
 \le\theta<1,\qquad u_0\ge2\text{ fixed},
 \tag{MGB2}
\]
would imply a fixed positive original Binder deficit. LC11 already proves
\(\delta_Rb_Rm_R^2\ge3/4\) eventually. Neither source proves MGB2.

**Theorem.** There are a single function \(\mathfrak m\), and for every real \(R\ge1\) a genuine finite zero-field pair-Ising ferromagnet with finite nonnegative couplings and unit source weights, such that the following statements hold. All objects belonging to these different source laws carry tildes:
\[
 \widetilde W_R\sim R^3,\quad
 \widetilde C_R\sim3R^{9/2},\quad
 \widetilde\delta_R\sim R^{-1/2},\quad
 \widetilde b_R\sim\tfrac13R^{3/2}.
 \tag{MGB3}
\]
Their finite source transforms have the Lee–Yang property with no Gaussian exponential factor. Their actual positive-field responses satisfy
\[
 \widetilde M_R(h)\le\widetilde W_R\mathfrak m(h)
 \qquad(h>0,\ R\ge1).
 \tag{MGB4}
\]
The comparator is continuous at zero with value zero, increasing and concave, real analytic for \(h>0\), between \(\tanh h\) and one, and has divergent zero-field susceptibility. Its ratio \(\mathfrak m(h)/h\) has a positive Stieltjes representation in \(h^2\).

Every physical site of the finite graph has exactly the same zero-field source response:
\[
 \widetilde F_R(x):=E(\widetilde X_R\sigma_x)
 =\widetilde\lambda_R,\qquad
 \widetilde C_R=\widetilde\lambda_R\widetilde W_R.
 \tag{MGB5}
\]
Thus the source-response comparability constant is exactly one. Its row bubble diverges as well. With
\(\widetilde m_R=\mathfrak m(\widetilde W_R/\widetilde C_R)\),
\[
 \widetilde m_R\asymp R^{-3/8},\qquad
 \widetilde\delta_R\widetilde b_R\widetilde m_R^2
 \asymp R^{1/4}\longrightarrow\infty.
 \tag{MGB6}
\]
In particular the exact LC11-type lower bound with constant \(3/4\) holds eventually. Nevertheless, for every fixed \(u>0\),
\[
 \frac{\widetilde W_R\mathfrak m(u/\sqrt{\widetilde C_R})}
 {u\sqrt{\widetilde C_R}}
 \asymp u^{-3/4}R^{3/16}\longrightarrow\infty,
 \qquad
 \frac{\widetilde X_R}{\sqrt{\widetilde C_R}}
 \Longrightarrow N(0,1),
 \tag{MGB7}
\]
with convergence of every fixed moment.

Here \(\sim\) means ratio tending to one, and \(\asymp\) means uniform two-sided positive constant bounds in \(R\). Explicit coefficients for MGB6–MGB7 appear in Section 7. These conclusions rule out an implication from the listed scalar hypotheses even when the maximum site-response comparability is retained. They do not refute an argument using the original common cubic Gibbs field or the actual Gaussian source's full spatial consistency.

## 2. Finite Curie–Weiss blocks and the exact auxiliary integral

For each integer \(k\ge1\), put
\[
 \gamma_k=1+k^{-2/5},\qquad
 \mu_{k,h}(\sigma)=Z_{k,h}^{-1}
 \exp\left\{\frac{\gamma_k}{k}\sum_{i<j}\sigma_i\sigma_j
                    +h\sum_{i=1}^k\sigma_i\right\},
 \quad \sigma_i\in\{-1,1\}.
 \tag{MGB8}
\]
This is a free finite complete graph with dimensionless edge coupling \(\gamma_k/k\). The symbol \(\gamma_k\) is a parameter of this finite comparison family, not the original cubic \(\beta_c\). Let
\[
 S_k=\sum_{i=1}^k\sigma_i,\quad
 c_k=E_{k,0}S_k^2,\quad
 d_k=\frac{3c_k^2-E_{k,0}S_k^4}{2c_k^2},\quad
 m_k(h)=k^{-1}E_{k,h}S_k.
\]
The self-interaction difference between \((\gamma_k/k)\sum_{i<j}\sigma_i\sigma_j\) and \(\gamma_kS_k^2/(2k)\) is the constant \(-\gamma_k/2\).

For any real value \(S\), the elementary Gaussian integral is
\[
 e^{\gamma_kS^2/(2k)+hS}
 =\sqrt{\frac{k}{2\pi\gamma_k}}\int_{\mathbb R}
     e^{-k(x-h)^2/(2\gamma_k)+xS}\,dx.
\]
Consequently there is an exact joint law of the spins and a real variable \(x\) such that
\[
 x\mid\sigma\sim
 N(h+\gamma_kS_k/k,\ \gamma_k/k),
\]
\[
 \sigma_i\mid x\text{ are independent with mean }\tanh x,\qquad
 \pi_{k,h}(dx)=
 \frac{e^{-kV_{k,h}(x)}}{\int_{\mathbb R}e^{-kV_{k,h}(y)}\,dy}\,dx,
\]
\[
 V_{k,h}(x)=\frac{(x-h)^2}{2\gamma_k}-\log\cosh x.
 \tag{MGB9}
\]
Summing the conditional spin factors gives \((2\cosh x)^k\); its constant factor cancels in the last ratio. Integrating \(x\) gives exactly MGB8. In particular
\(m_k(h)=E_{\pi_{k,h}}\tanh x\).
The auxiliary Gaussian is a representation of the actual finite spin law, not a replacement source.

## 3. A uniform positive-field moment bound, with its normalizer

**Lemma 1.** For every integer \(p\ge1\) there is a finite constant \(C_p\), independent of \(k\ge1\) and \(0\le h\le1\), such that
\[
 E_{\pi_{k,h}}|x|^p
 \le C_p\bigl(k^{-1/5}+h^{1/3}\bigr)^p.
 \tag{MGB10}
\]

**Proof.** Write \(\varepsilon=k^{-2/5}\), \(s=k^{-1/5}+h^{1/3}\), and set
\[
 \tau=\tanh1,\qquad c_0=\tau^2/3,\qquad d_0=1-\tau.
\]
Choose a fixed
\[
 L\ge\max\{2,\ 4/\sqrt{c_0},\ (32/c_0)^{1/3}\},
 \qquad
 s_0=\min\{(2L)^{-1},\sqrt{d_0/4},(d_0/4)^{1/3}\}>0.
\]
If \(s\ge s_0\), the conditional Gaussian in MGB9 has absolute mean at most \(h+\gamma_k\le3\) and variance at most two. Hence its \(p\)-th absolute moment is at most
\[
 F_p:=2^{p-1}\left(3^p+2^{p/2}E|Z|^p\right)<\infty,
 \qquad Z\sim N(0,1).
\]
Averaging proves MGB10 in this regime with constant \(F_ps_0^{-p}\).

Suppose now \(s<s_0\), and set \(a=Ls\le1/2\). For \(0\le x\le1\), concavity of tanh gives \(\tanh t\ge\tau t\) on \([0,1]\), so
\[
 x-\tanh x=\int_0^x\tanh^2t\,dt\ge c_0x^3.
\]
For \(x\ge1\), monotonicity of \(\tanh x/x\) gives \(x-\tanh x\ge d_0x\). This monotonicity follows by differentiation from \(x\operatorname{sech}^2x\le\tanh x\).

Since \(\varepsilon\le s^2\), \(h\le s^3\), and \(1\le\gamma_k\le2\),
\[
 V_{k,h}'(x)
 =\frac{(x-\tanh x)-\varepsilon\tanh x-h}{\gamma_k}
 \ge\frac{c_0}{4}x^3
 \quad(a/2\le x\le1).
 \tag{MGB11}
\]
Indeed \(x\ge Ls/2\) implies
\(\varepsilon x\le4x^3/L^2\) and \(h\le8x^3/L^3\); each loss is at most \(c_0x^3/4\) by the choice of \(L\). For \(x\ge1\), the choice of \(s_0\) gives
\(\varepsilon+h\le s^2+s^3\le d_0/2\), and therefore
\[
 V_{k,h}'(x)\ge(d_0/4)x\qquad(x\ge1).
\]
Thus \(V_{k,h}\) is increasing on \([a/2,\infty)\). Writing
\(Z^x_{k,h}=\int_{\mathbb R}e^{-kV_{k,h}(x)}dx\), we have the needed lower bound on the actual normalizer:
\[
 Z^x_{k,h}\ge(a/2)e^{-kV_{k,h}(a)}.
 \tag{MGB12}
\]
Moreover \(V_{k,h}(-x)-V_{k,h}(x)=2hx/\gamma_k\ge0\) for \(x\ge0\); the negative tail is no larger than the positive tail.

Put \(c_1=c_0/16\), \(d_1=d_0/8\). Integrating MGB11 yields
\[
 V_{k,h}(x)-V_{k,h}(a)\ge
 \begin{cases}
 c_1(x^4-a^4),&a\le x\le1,\\
 c_1(1-a^4)+d_1(x^2-1),&x\ge1.
 \end{cases}
\]
Also \(ka^4\ge L^4k^{1/5}\ge L^4\), because \(a\ge Lk^{-1/5}\). The integral over \([a,1]\), after removing \(e^{-kV_{k,h}(a)}\), is bounded by
\[
 \int_a^1x^p e^{-kc_1(x^4-a^4)}dx
 \le a^{p+1}A_p,\qquad
 A_p:=\int_1^\infty y^p e^{-c_1L^4(y^4-1)}dy<\infty.
\]
Since \(a\le1/2\), the integral over \([1,\infty)\) is bounded by
\[
 D_p e^{-\widehat c k},\qquad
 D_p:=\int_1^\infty x^p e^{-d_1(x^2-1)}dx<\infty,\qquad
 \widehat c:=15c_1/16>0.
\]
Let
\[
 D_p':=D_p\sup_{t\ge1}
        t^{(p+1)/4}e^{-\widehat c t}<\infty.
\]
Then this last tail is at most
\(D_p'k^{-(p+1)/4}\le D_p'(a/L)^{p+1}\), since
\(a\ge Lk^{-1/5}\ge Lk^{-1/4}\).
Using MGB12, the negative-tail comparison, and the contribution from \(|x|\le a\), we conclude
\[
 E_{\pi_{k,h}}|x|^p
 \le a^p+\frac4a\left(A_pa^{p+1}
                     +D_p'(a/L)^{p+1}\right)
 \le C_ps^p.
\]
For example one valid choice is
\[
 C_p=\max\left\{F_ps_0^{-p},\
 L^p\left(1+4A_p+4D_p'L^{-(p+1)}\right)\right\}.
\]
Every constant has been defined by a finite expression or convergent elementary integral. This proves the lemma in both regimes. \(\square\)

## 4. One continuous concave comparator dominates every block at every field

At \(h=0\), the conditional independent spins in MGB9 give
\[
 c_k
 =kE_{\pi_{k,0}}\operatorname{sech}^2x
       +k^2E_{\pi_{k,0}}\tanh^2x
 \le k+C_2k^{8/5}
 \le (1+C_2)k^{8/5}.
 \tag{MGB13}
\]
Lemma 1 also gives, for \(0<h\le1\),
\(m_k(h)\le C_1(k^{-1/5}+h^{1/3})\).

There is a second bound valid at every positive field. The finite positive-source Lee–Yang product for \(S_k\) has coefficients \(a_j>0\) with \(\sum_ja_j=c_k/2\). Its logarithmic derivative gives
\[
 m_k(h)=\frac{2h}{k}\sum_j\frac{a_j}{1+h^2a_j}
 \le h\,c_k/k\le(1+C_2)h k^{3/5}.
 \tag{MGB14}
\]
This uses the finite-volume canonical product already proved in MR, with its possibly countably many paired zeros and convergent sums; it does not assume a power law for any infinite-volume magnetic response.

If \(k\le h^{-5/4}\), use MGB14. If \(k\ge h^{-5/4}\), use Lemma 1 and \(h^{1/3}\le h^{1/4}\) on \((0,1]\). Thus, with
\(C_*=\max\{1+C_2,\,2C_1\}\),
\[
 m_k(h)\le C_*h^{1/4}
 \qquad(k\ge1,\ 0<h\le1).
 \tag{MGB15}
\]
For all \(h>0\), the one-spin conditional mean in the actual finite graph additionally gives
\[
 m_k(h)\le
 \tanh\!\left(h+\gamma_k(k-1)/k\right)
 \le\tanh(h+2).
 \tag{MGB16}
\]
Permutation symmetry identifies each site's magnetization with \(m_k\); the conditional local field is bounded above by the displayed deterministic one.

We now construct the common comparator rather than simply assuming one exists. Let
\[
 r=2^{-1/4},\quad p_j=(1-r)r^j,\quad
 m_0(z)=\sum_{j\ge0}p_j\tanh(2^jz),\qquad z\ge0.
\]
It is increasing and concave, belongs to \((0,1)\) for positive \(z\), satisfies \(m_0(z)\ge\tanh z\), and tends to zero as \(z\downarrow0\) by dominated convergence. Define
\[
 c_-:=r\tanh1,\qquad
 c_+:=1+\frac{(1-r)2r}{2r-1}.
\]
For \(0<z\le1\),
\[
 c_-z^{1/4}\le m_0(z)\le c_+z^{1/4}.
 \tag{MGB17}
\]
To verify the constants, take \(J=\lceil\log_2(1/z)\rceil\). The tail \(j\ge J\) has weight \(r^J\in[rz^{1/4},z^{1/4}]\), and there \(1\le2^jz\), giving the lower bound. For the upper bound, use \(2^jz\) below \(J\) and one above it. The lower part sums to
\((1-r)z((2r)^J-1)/(2r-1)\), which is at most
\((1-r)2r z^{1/4}/(2r-1)\).

Choose the following fixed constants, once for the whole construction:
\[
 h_*=\min\{1,(\tanh1/(2C_*))^4\},\qquad
 B\ge\max\{1,(C_*/c_-)^4,\,1+2/h_*\},
 \qquad
 \mathfrak m(h)=m_0(Bh).
 \tag{MGB18}
\]
For \(0<h\le h_*\) with \(Bh\le1\), MGB17 gives
\(\mathfrak m(h)\ge C_*h^{1/4}\).
For \(0<h\le h_*\) with \(Bh\ge1\), monotonicity gives
\(\mathfrak m(h)\ge m_0(1)\ge\tanh1
 \ge2C_*h_*^{1/4}\ge C_*h^{1/4}\).
For \(h\ge h_*\), we have \(Bh\ge h+2\), so
\(\mathfrak m(h)\ge\tanh(Bh)\ge\tanh(h+2)\).
Equations MGB15–MGB16 therefore prove the exact common bound
\[
 m_k(h)\le\mathfrak m(h)
 \qquad\text{for every }k\ge1,\ h>0.
 \tag{MGB19}
\]

For later constants put
\(\underline c=c_-B^{1/4}\), \(\overline c=c_+B^{1/4}\).
Then
\[
 \underline c\,h^{1/4}\le\mathfrak m(h)
 \le\overline c\,h^{1/4}
 \qquad(0<h\le B^{-1}).
 \tag{MGB20}
\]
All regularity assertions in the theorem can be checked directly. Positive sums preserve concavity, and dominated convergence proves continuity at zero. The series of tanh functions is locally normally convergent on the open right half-plane, so it is real analytic for positive \(h\). Its derivative there is the convergent positive sum
\(\sum_jp_jB2^j\operatorname{sech}^2(B2^jh)\);
hence \(0<h\mathfrak m'(h)\le\mathfrak m(h)\).
At zero its right derivative is
\(B\sum_jp_j2^j=+\infty\), by monotone convergence of
\(\tanh(B2^jh)/h\) as \(h\downarrow0\).

The finite scalar pressure
\[
 \mathfrak p(h)=\sum_{j\ge0}
 \frac{p_j}{B2^j}\log\cosh(B2^jh)
\]
has derivative \(\mathfrak m\); each absolute summand is at most \(p_j|h|\). Pairing the explicit cosh zeros gives
\[
 \frac{\mathfrak m(h)}h
 =\sum_{j,\ell\ge0}
 \frac{2p_j/(B2^j)}
 {h^2+\pi^2(\ell+\tfrac12)^2/(B^2\,2^{2j})}.
 \tag{MGB21}
\]
All terms are nonnegative and the sum is finite for \(h>0\). Its value at \(h=1\) verifies the integrability of this Stieltjes measure. This is a scalar pressure representation, not an assertion that \(\mathfrak m=m_c\) in the original model.

## 5. Zero-field block law and all its fixed moments

**Lemma 2.** Under \(\mu_{k,0}\),
\[
 \frac{S_k}{k^{4/5}}\Longrightarrow
 \tfrac12\delta_{\sqrt3}+\tfrac12\delta_{-\sqrt3}
 \quad\text{with every fixed moment,}
 \qquad
 c_k\sim3k^{8/5},\qquad d_k\longrightarrow1.
 \tag{MGB22}
\]

**Proof.** Set \(v=k^{1/5}x\) in the exact zero-field density MGB9 and \(q=k^{1/5}\). The density of \(v\) is proportional to \(\exp(q f_k(v))\), where
\[
 f_k(v)=k^{4/5}
 \left[\log\cosh(k^{-1/5}v)
          -\frac{k^{-2/5}v^2}{2\gamma_k}\right]
 =\frac{v^2}{2\gamma_k}-\frac{v^4}{12}
      +O(k^{-2/5}v^6).
\]
The expansion is uniform on each fixed compact interval. Thus \(f_k\) converges there to \(f(v)=v^2/2-v^4/12\), whose only global maxima are \(\pm\sqrt3\), both of value \(3/4\).

Lemma 1 at \(h=0\) gives
\(E_{\pi_{k,0}}|v|^p\le C_p\) for every integer \(p\).
Here is a complete normalization argument for concentration at the two maxima. Fix disjoint neighborhoods of \(\pm\sqrt3\) and a bounded interval containing them. On the part of this interval outside those neighborhoods, \(f\) has a strict gap below \(3/4\). On a smaller fixed interval around one maximum, its value is arbitrarily close to \(3/4\). Uniform convergence of \(f_k\) therefore bounds the ratio of the first integral to that smaller-interval integral by a fixed constant times \(e^{-qg}\) for some \(g>0\). The probability outside the bounded interval can be made uniformly small by the moment bound and then letting the interval grow. This proves concentration on the two maxima. The density is even, so their limiting probabilities are each one half. The bounds at moments larger than any prescribed degree give uniform integrability and all fixed-moment convergence.

Conditionally on \(x\), the centered spin average obeys
\[
 E\left[\left|S_k/k-\tanh x\right|^p\mid x\right]
 \le D_p k^{-p/2}
 \qquad(p\ge1).
\]
For completeness, a centered single spin has logarithmic moment generating function with second derivative at most one under every scalar tilt; integrating twice gives the bound \(e^{t^2/2}\). Multiplying these conditional independent-spin bounds yields a Gaussian tail for the average, and integrating that tail proves the displayed absolute-moment estimate.

Also \(|x-\tanh x|\le|x|^3/3\), obtained by integrating \(\tanh^2t\le t^2\). Lemma 1 therefore gives
\[
 \left\|S_k/k^{4/5}-v\right\|_{L^p}
 \le D_p'k^{-3/10}+D_p''k^{-2/5}\longrightarrow0.
\]
It follows that \(S_k/k^{4/5}\) has the same weak and fixed-moment limits as \(v\). In particular its second and fourth moments tend to \(3\) and \(9\). Substituting in the definition of \(d_k\) gives
\((3\cdot9-9)/(2\cdot9)=1\), proving MGB22. \(\square\)

At every finite \(k\), \(0<d_k\le1\): positivity follows from the nonempty positive finite Lee–Yang zero sum, and the upper bound follows from
\(E S_k^4\ge(E S_k^2)^2\). The proof of Lemma 2 supplies its own zero-field limit and uniform integrability; no unproved Curie–Weiss asymptotic has been imported.

## 6. The all-real-scale source, exact flat responses, and Gaussian limit

For every real \(R\ge1\), choose
\[
 k=k_R=\lfloor R^{5/2}\rfloor,\qquad
 n=n_R=\lfloor R^3/k_R\rfloor.
 \tag{MGB23}
\]
Both are at least one, \(k_R/R^{5/2}\to1\), and \(n_R/R^{1/2}\to1\). Take \(n\) independent copies of the zero-field graph MGB8 with this \(k\). Its disjoint-union law is
\(\widetilde\mu_R=\mu_{k,0}^{\otimes n}\).
Every vertex has source weight one, and
\[
 \widetilde X_R=\sum_{i=1}^{n}S_k^{(i)},\quad
 \widetilde W_R=nk,\quad
 \widetilde C_R=nc_k,\quad
 \widetilde\delta_R=d_k/n,\quad
 \widetilde b_R=nk^2/c_k.
 \tag{MGB24}
\]
The cumulant identity follows from independence. The ratio \(\widetilde M_R(h)/\widetilde W_R\) is exactly \(m_k(h)\), so MGB19 proves MGB4 for all positive fields. Lemma 2 gives every asymptotic in MGB3.

Within a block, permutation symmetry gives
\(E(S_k\sigma_x)=c_k/k\).
Other blocks contribute zero by independence and zero means. Hence
\[
 \widetilde F_R(x)=c_k/k=\widetilde\lambda_R
 \quad\text{at every vertex},\qquad
 \widetilde C_R=\widetilde\lambda_R\widetilde W_R.
\]
In particular
\[
 \widetilde s_{*,R}
 :=\sup_x\frac{\widetilde F_R(x)^2}{\widetilde C_R}
 =\frac{c_k}{nk^2}=\widetilde b_R^{-1},\qquad
 \frac{\widetilde\delta_R}{\widetilde s_{*,R}}
 =\widetilde\delta_R\widetilde b_R
 =d_k k^2/c_k\sim\tfrac13R.
 \tag{MGB25}
\]
This is the algebraic site-response comparability and its relative scale, with no unfavorable spatial prefactor.

Even qualitative row-bubble divergence is retained. For \(k\ge2\), the off-diagonal two-point function in a block is
\(g_k=(c_k-k)/(k(k-1))\sim3k^{-2/5}\).
Thus at every site of the full disjoint union,
\[
 \sum_y\widetilde G_R(x,y)^2
 =1+(k-1)g_k^2\sim9k^{1/5}\sim9R^{1/2}\longrightarrow\infty.
 \tag{MGB26}
\]
This is a finite-graph row sum, not the original spatial bubble at a fixed lattice state.

To prove the normalized source limit directly, use its finite positive Lee–Yang product with coefficients \(\lambda_j\):
\[
 E e^{u\widetilde X_R/\sqrt{\widetilde C_R}}
 =\prod_j(1+u^2\lambda_j),\qquad
 \sum_j\lambda_j=\tfrac12,\quad
 \sum_j\lambda_j^2=\widetilde\delta_R/6.
\]
The elementary inequality
\(0\le x-\log(1+x)\le x^2/2\) for \(x\ge0\) gives, at every real \(u\),
\[
 0\le\frac{u^2}{2}
 -\log E e^{u\widetilde X_R/\sqrt{\widetilde C_R}}
 \le\frac{u^4}{12}\widetilde\delta_R
 =\frac{u^4d_k}{12n}\longrightarrow0.
 \tag{MGB27}
\]
The convergence is uniform on bounded real intervals. It implies the standard Gaussian law limit; the same exponential bounds at larger fixed amplitudes give uniform integrability and every fixed moment. This is the same zero-field source and variance as MGB24.

The exact finite-volume product derivative additionally gives
\[
 0\le1-
 \frac{\widetilde M_R(u/\sqrt{\widetilde C_R})}
      {u\sqrt{\widetilde C_R}}
 \le\frac{u^2}{3}\widetilde\delta_R\longrightarrow0
 \qquad(u>0\text{ fixed}).
 \tag{MGB28}
\]
Thus there is no hidden fixed gap in the actual source response either. Finite bounded-spin transforms have no Gaussian factor individually, but the normalized limiting law here is Gaussian.

## 7. Explicit modulus and fixed-amplitude coefficients

Write \(\zeta_k=c_k/k^{8/5}\), so \(\zeta_k\to3\). The exact identities from MGB24 are
\[
 \widetilde h_R^0
 =\frac{\widetilde W_R}{\widetilde C_R}
 =\frac{k^{-3/5}}{\zeta_k},\qquad
 \widetilde\delta_R\widetilde b_R
 =\frac{d_k k^{2/5}}{\zeta_k}.
\]
For all sufficiently large real \(R\), the first field is at most \(B^{-1}\). MGB20 then gives
\[
 \underline c^{\,2}d_k\zeta_k^{-3/2}k^{1/10}
 \le
 \widetilde\delta_R\widetilde b_R
 \mathfrak m(\widetilde h_R^0)^2
 \le
 \overline c^{\,2}d_k\zeta_k^{-3/2}k^{1/10}.
 \tag{MGB29}
\]
Since \(k^{1/10}/R^{1/4}\to1\) and \(d_k\to1\), the lower and upper limiting coefficients after division by \(R^{1/4}\) are bounded respectively by
\(\underline c^{\,2}/(3\sqrt3)\) and
\(\overline c^{\,2}/(3\sqrt3)\).
This means a lower limit at least the first and an upper limit at most the second, not a claimed limit for the dyadic multiplier.

For explicit eventual two-sided constants, use
\(\zeta_k\in[3/2,6]\), \(d_k\in[1/2,1]\), and
\(k\in[R^{5/2}/2,R^{5/2}]\). They give
\[
 \frac{\underline c^{\,2}}
 {2^{11/10}6^{3/2}}R^{1/4}
 \le
 \widetilde\delta_R\widetilde b_R\widetilde m_R^2
 \le
 \overline c^{\,2}(2/3)^{3/2}R^{1/4}.
 \tag{MGB30}
\]
All constants are fixed independently of \(R\). This proves MGB6 and eventual dominance of \(3/4\).

The exact \(3/4\) inequality also follows from the same source argument as LC11, without using these asymptotics as a new premise. Once \(2\widetilde m_R\le1\), insert
\(h_*=2\widetilde m_R\widetilde W_R/\widetilde C_R
 \le\widetilde h_R^0\)
into the finite Jensen response lower bound
\(M_X(h)\ge Ch/(1+\delta Ch^2/3)\)
and MGB4. Monotonicity of \(\mathfrak m\) forces
\(1+4\widetilde\delta_R\widetilde b_R\widetilde m_R^2/3\ge2\).
Therefore
\[
 \widetilde\delta_R\widetilde b_R
 \ge\frac3{4\widetilde m_R^2}
\]
at every such scale. No Binder floor is assumed.

For any fixed \(u>0\), eventually \(u/\sqrt{\widetilde C_R}\le B^{-1}\). An exact cancellation of powers of \(k\) now yields
\[
 \underline c\,u^{-3/4}n^{3/8}\zeta_k^{-5/8}
 \le
 \frac{\widetilde W_R\mathfrak m(u/\sqrt{\widetilde C_R})}
      {u\sqrt{\widetilde C_R}}
 \le
 \overline c\,u^{-3/4}n^{3/8}\zeta_k^{-5/8}.
 \tag{MGB31}
\]
Indeed \(\widetilde W_R\widetilde C_R^{-5/8}
 =nk(nc_k)^{-5/8}=n^{3/8}\zeta_k^{-5/8}\).
After division by \(R^{3/16}\), the lower limit is at least
\(\underline c\,3^{-5/8}u^{-3/4}>0\), and the upper limit is at most
\(\overline c\,3^{-5/8}u^{-3/4}<\infty\).
Thus the ratio diverges for every fixed positive \(u\), including every possible fixed \(u_0\) in MGB2.

## 8. Induced-domain scope and the missing spatial structure

The all-field domination is also valid on every induced subgraph of a constructed graph, with its inherited couplings and its unit source weights. A nonempty part of a \(k\)-block is a complete graph on some \(\ell\le k\) sites with coupling \(\gamma_k/k\). The function
\((1+t^{-2/5})/t\) is decreasing for \(t>0\), so
\(\gamma_k/k\le\gamma_\ell/\ell\).
GKS coupling comparison followed by MGB19 bounds that partial block's homogeneous magnetization per site by \(\mathfrak m(h)\). The graph's actual coupling is not retuned; the larger coupling is used only for this upper comparison. Summing the separate components gives \(M_S(h)\le |S|\mathfrak m(h)\).

Consequently, if such an induced domain has variance \(C_S\ge\eta\widetilde C_R\) and \(2\widetilde m_R\le\eta\), the same field choice
\(h_S=2\widetilde m_R\widetilde W_R/C_S\)
proves
\[
 \delta_S\ge\frac{3C_S}
 {4\widetilde m_R^2\widetilde W_R^2}.
 \tag{MGB32}
\]
The original LC10-type finite-domain statement is therefore not evaded by selecting only the full comparison graph. No law producing a retained random domain, and no original-current probability estimate for it, has been constructed here.

The exact comparability in MGB5 and the identities in MGB25 reproduce the scalar algebra of the Gaussian-source envelope, including its single-site scale. They do not reproduce that envelope's proof from the original common spatial covariance and Gaussian Fourier multiplier. The source weights here are one on a finite changing graph, rather than the prescribed full Gaussian profile on a fixed lattice field. Different \(R\) use different dense, disconnected graph families and different couplings. In particular no translation-invariant nearest-neighbor field on \(\mathbb Z^3\), no common all-real-scale covariance kernel, no reflected-current law, and no original-history source normalization is claimed.

## 9. Consequence for the original route and primary inequality directions

The implication disproved by the theorem is from the explicitly realized combination: finite positive unit-spin source Lee–Yang structure; cubic-order mass and the displayed growing variance; a fixed continuous concave analytic comparator with the given susceptibility properties; all-positive-field response domination; exact flat site responses; diverging row bubble; and the LC-type lower modulus and deterministic induced-domain bounds. These can coexist with a vanishing Binder deficit and a Gaussian normalized source law.

This is a boundary for arguments based only on those scalar and row-response properties. It does not establish that the original physical response in MGB2 is large, that a fixed-amplitude route is impossible with further spatial information, or that the original critical Ising scaling limit is Gaussian.

The standard critical magnetic estimate verified in the primary sources below has the small-field direction \(m_c(h)\ge c h^{1/3}\), after absorbing the fixed field-convention factor into the constant. It is not an upper bound usable in MGB2. The constructed \(\mathfrak m\) satisfies this lower direction as well, since MGB20 gives \(\mathfrak m(h)\ge\underline c h^{1/4}\ge\underline c h^{1/3}\) for sufficiently small \(h\). The exponent \(1/4\) belongs only to the explicit comparator construction; no physical magnetic exponent has been assumed.

Concavity gives a lower bound at the smaller field
\(u/\sqrt{C_R}=(u/\sqrt{b_R})(W_R/C_R)\).
Monotonicity supplies only
\(E_R(u)\le\sqrt{b_R}m_R/u\), and the paid LC11 estimate does not make that upper bound small. Each fixed \(R\) has \(E_R(u)\to0\) as \(u\to\infty\) by boundedness of magnetization, but MGB31 shows why that order of limits cannot be exchanged with \(R\to\infty\).

MR25 already gives a sufficient additional pair: a quantitative upper magnetic bound \(m_c(h)\le Kh^\alpha\) and a uniform bound on \(W_RC_R^{-(1+\alpha)/2}\). Our comparator has a proved upper power bound, but \(W_RC_R^{-5/8}\) diverges in this example. Standard thermal differential inequalities also involve the actual common \(\beta\)-dependent model; no such original model has been supplied by the auxiliary comparator. No new original-model payment of MGB2, non-Gaussian continuum amplitude, all-mesh uniqueness, conformal exponent or Möbius covariance follows.

## 10. Formation, preserved weaker draft, and exact source scope

Root proposed the positive-side Curie–Weiss block scale, the Hubbard integral route, the flat-response objective, and the common-envelope strategy. batch85_current_core reconstructed the uniform tail and normalizer proof, finite Lee–Yang linear bound, Laplace and spin-moment passage, all-real-scale source identities, explicit response coefficients, and proof text. The comparator choice and scope were discussed by both authors. None of that collaboration is an independent mathematical review.

An earlier complete author draft used rare hard blocks and a dyadic comparator. It correctly disproved the smaller scalar implication, but its site-response comparability constant tended to zero. Its entire 25,807-byte, 373-LF body was frozen at 09:02:40 UTC on 2026-10-09 with Git digest 741cd6a911c94764410137c8ab46239022838a21 and SHA256 b2d7f08503941f1ad6c79982a6931a06b08d0498a67b75ec00fa163149407c2e. It has zero CR and a terminal LF. The full body and independent serialized backup are retained unchanged as uncreated author history. This manuscript is a separately frozen complete mathematical replacement; the change is not a canonical navigation edit.

The finite Lee–Yang product, possible Gaussian factor in a limit, scalar Jensen inequality, independent-block Gaussian mechanism, Curie–Weiss model, Hubbard Gaussian integral and Laplace method have prior sources. The specific conjunction proved here is not claimed a first use of any of those methods. The predecessor magnetic-saturation note already contains the same Jensen response inequality as LC7, with its bounded-source \(3/4\) consequence. MR/LC's magnetic modulus and their actual original-model laws retain their own provenance.

MR and LC were completely read and then completely reread for this investigation. Fresh plugin whole-body readback at 08:54:24 UTC matched their earlier actual text and every digest. Their combined full read is 49,245 bytes and 796 LF, with zero CR and terminal LF in both files. At 09:09:14 UTC the actual nontruncated 11,514-entry tree of the fixed checkpoint was fetched and all source path identities below were checked. That same snapshot is used for the additional Curie–Weiss overlap checks.

| Direct adopted source | Repository path | Actual Git blob | Bytes / LF | SHA256 |
|---|---|---|---|---|
| MR | research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-spatial-magnetic-response.md | 656b67288e43c8fc86d6941276f735e669c8e25b | 24531 / 398 | 0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16 |
| LC | research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-relative-deficit-capture.md | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 | 24714 / 398 | fdb09bd0a7a06ede11d68f9fa9bda056f25f0064c1fc0b350b9ad4c7521c87b1 |

The following actual bodies were fetched in full and hashed, but only the indicated passages were substantively read for this overlap check. They are provenance checks, not complete new theorem reviews or new source-review votes. Keyword-hit scans were also used to select passages; they are not represented as full source reads.

The independent-spin examples and RM already show that finite Lee–Yang sources or a vanishing explicit Gaussian variance fraction can still produce a Gaussian limit. The magnetic-saturation source already proves the Jensen response inequality and bounded-source saturation scale. The positive-field finite-forest analysis in magnetic-amplitude keeps its separate finite-graph scope. The Curie–Weiss sources below use either a negative-side Gaussian regime or a fixed quartic critical window; they already contain Hubbard representations and all-moment arguments. Here \(\sqrt{k}(\gamma_k-1)=k^{1/10}\to\infty\), so the two-point block limit is not obtained by inserting an unbounded parameter into a fixed-window theorem. Lemmas 1–2 provide the needed proof.

No inspected passage establishes the whole conjunction MGB4–MGB7 with the all-field common comparator, flat response, row-bubble divergence and the stated scales. This is a limited overlap check, not an exhaustive priority search.

| Provenance-only source path | Actual Git blob | Bytes / LF | SHA256 | Substantive LF read |
|---|---|---|---|---|
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lee-yang-coordinates.md | e64f4b3b11d5f903731956b11d696d02ab1435d2 | 26532 / 578 | e16abc29915a8f078595955b71f672e14a802ed0c96a767e24777226f3b2dc9c | 170–273 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/scalar-lee-yang-posterior-calibration.md | 05345afe354b25b2191b98bc720da71940f64a6a | 18654 / 294 | c56466a798e8fcabb99e8641b84b5bdd9f2591ee6e21e2edf6d06f005c6d2700 | 233–274 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/magnetic-saturation-mesoscopic-defect.md | b84f5e26273e79c259537f97cc5d2a623e756882 | 15838 / 226 | 7f07ee3fa2f673d55131cef6403727d5c8abd08896ee7dec202ce9addb729059 | 1–112 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-matching.md | 5ae5a64cfe2becb8ac182b0165c91289592431b2 | 23986 / 383 | 772e0fb3e78e72922dd18bc6b5acc5f015441a81171786049ecdf6dac53f98d5 | 190–365 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/magnetic-amplitude.md | c65abcbe3b924c56fd3aaf15108b8d6e78120d76 | 20634 / 310 | 8aabf077b58a7b48e2003dfb01b94d0c00a9f7779fb6f3b918afc8b192c46d25 | 1–43; 136–235 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/curie-weiss-giant-recovery-batch22.md | 4ba545ce332d4774e0698ea3f46196afb2680112 | 19906 / 317 | 77d3c579c3fce6b6bcf31b3203ad02caa35f2da300542c1305232f52e410402a | 1–128 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/mean-field-native-mass-gap.md | 256e5d1b548e9b562d443330f314ee0646072369 | 22162 / 305 | 040679c3fbb5cd93313e2ab46d016a845315ffe6cadcbe0b517fe854f07fb88a | 1–15; 180–202 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/exchangeable-transport-gap.md | 3c884e31998fc3c058417c750cf06839396a956b | 18805 / 242 | 55d2fdf0a62a18798f9d90f686927a8f1f0da03c6a8ad966c101442db4c036d7 | 1–15; 167–213 |
| research/critical-3d-ising-conformal-limit-2/msg/curie-weiss-augmentation.md | 737577130e6d9b26ad93be8f341c0b0ed2a3abe8 | 11231 / 265 | 9b46e79220384151a7e033029352b18129d264eb8257d7e834ce3e8efdb0feb2 | 1–70 |

Primary checks have the following limited scopes.

1. M. Aizenman, H. Duminil-Copin and V. Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf), author version dated 20 February 2014: the introductory field convention and zero-field limit, Theorem 1.2, and the nearest-neighbor applications in Corollaries 1.4–1.5 had already been directly read in the RS source audit. Its full proof is not newly reviewed here. Original critical continuity remains that credited physical input.
2. M. Aizenman, [A geometric perspective on the scaling limits of critical Ising and \(\varphi^4_d\) models](https://arxiv.org/html/2112.04248v3), version 3, 03 October 2022: rendered LF 213–323, the scalar GHS explanation at LF 368, and the differential-inequality discussion LF 813–830 were directly read. Theorem 4.2, equations (4.3)–(4.4), give the magnetic lower direction. Its Hamiltonian field is multiplied by \(\beta\); at fixed \(\beta_c\) this only changes constants. The theorem statements and discussion were checked, not the complete original ABF proof.
3. H. Duminil-Copin, [Random currents expansion of the Ising model](https://www.ihes.fr/~duminil/publi/2016EMS_proceedings.pdf), Section 4.1, Theorem 4.1 and displayed differential inequality (21), PDF text LF 637–769: these independently confirm the lower direction near zero field. Only that small-field consequence is used.
4. M. Aizenman and R. Fernández, [On the critical behavior of the magnetization in high-dimensional Ising models](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf), introductory statement ranges PDF text LF 31–105 and 112–154, especially (1.8)–(1.13) and their dimensional restriction: the upper magnetic results require extra bubble control and do not supply a three-dimensional upper amplitude estimate here. The full 62-page proof was not reviewed.

An attempted direct retrieval of Lebowitz's original GHS PDF was unavailable. No complete read of that paper is claimed; the scalar concavity statement was checked in the Aizenman source above. The new finite-block linear response bound MGB14 uses the finite Lee–Yang product directly.

## 11. Author self-check and research boundary

The proof specifies every finite spin law, scalar tilt, partition normalizer and source variance. The positive-field tail lemma includes both signs of the auxiliary variable, a lower bound on its actual normalizer, the quartic and quadratic tails, and the non-small-field regime. The all-field comparator is one fixed function, with every constant chosen independently of block size. The zero-field Laplace argument includes uniform integrability of all fixed moments and the conditional spin-to-auxiliary passage. Replication and real-scale rounding then give exact cumulant, response, comparability and bubble identities.

All calculations in the new mathematical proof are analytic. No checker, simulation, parameter scan, numerical integration or empirical exponent was used. Text and hash operations only guard the read identities and the frozen draft. This is an author self-check and supplies no independent review vote.

The original fixed-amplitude critical Gaussian-source estimate remains unproved. The result narrows what an original-model proof must exploit: the additional structure of the same spatial Gibbs field cannot be replaced by just the listed scalar and row-response properties. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 5c52725040db44c87c2220a775a83d6079d319dd and fully read back at 2026-10-09 09:30:18 UTC. Its separately actual complete raw-review prefix is a579be252950433b8eb6990c90036d026dc4c877, 32332 B /359 literal LF, SHA-256 67f7076c9c03646c3c6ce1ca40a34189d402e1571262a7ab2360e122feb5c71e, read back at 2026-10-09 10:00:02 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
