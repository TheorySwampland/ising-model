# A strength-uniform factorial bound for bad observation rows

Research date: 2026-10-08 (Asia/Shanghai). Unit: Ising 3.3.1.
This note sharpens one probability term in the newly published complete
cubic budget of Ising 3.3.3. It does not remove that theorem's separate
good-mask repeated-index term and supplies no positive fourth amplitude.

## 1. A finite and countable Bernoulli lemma

Let independent Bernoulli variables \(\xi_j\) have probabilities \(p_j\).
Let \(a_j\ge0\), \(Z=\sum_j a_j\xi_j\), and suppose

\[
 a_j\le 1/s,\qquad EZ\le\alpha,\qquad
 sh\ge3,\qquad 0<\alpha\le\frac{h}{2(e-1)}.
 \tag{FB1}
\]

Here \(s,h>0\). The index set may be finite or countable. Then

\[
 \boxed{\ P(Z\ge h)\le(e-1)^2(s\alpha)^2e^{-sh/2}.\ }
 \tag{FB2}
\]

For a finite index set put \(b_j=e^{sa_j}-1\), and retain the
degree-at-least-two part of the exact product:

\[
 H_2=\prod_j(1+\xi_jb_j)-1-\sum_j\xi_jb_j
     =e^{sZ}-1-\sum_j\xi_jb_j\ge0.
 \tag{FB3}
\]

This is a nonnegative sum over distinct subsets of at least two
selected indices. It is not the ordinary centered exponential
\(e^{sZ}-1-sZ\), whose expectation retains a one-index contribution.
Since \(0\le sa_j\le1\),

\[
 \sum_j\xi_jb_j\le(e-1)sZ,\qquad
 A:=\sum_jp_jb_j\le(e-1)s\alpha.
 \tag{FB4}
\]

For \(x\ge3\), \(1+(e-1)x\le e^x/2\): it holds at \(3\), and
the derivative of the difference is positive thereafter.
Consequently \(H_2\ge e^{sZ}/2\) on \(Z\ge h\).
Independence and the elementary symmetric expansion give

\[
 EH_2=\prod_j(1+p_jb_j)-1-A
 \le e^A-1-A\le\frac{A^2}{2}e^A.
 \tag{FB5}
\]

Markov's inequality therefore yields
\(P(Z\ge h)\le A^2e^{A-sh}\).
Using FB1 and FB4 proves FB2.

For countably many indices, \(EZ<\infty\) implies \(Z<\infty\)
almost surely. Enumerate them and increase finite initial sets.
The nonnegative subset expansion of \(H_2\) increases; its first
moment is bounded by FB5 because \(A<\infty\). Also
\(\sum_j\xi_jb_j\le(e-1)sZ<\infty\) almost surely, so its limit
is exactly the expression in FB3. Monotone convergence proves
FB5 in the countable case, and the same pointwise estimate on
\(Z\ge h\) proves FB2. No finite total expected number of selected
indices is needed for this lemma.

## 2. The original Gaussian bulk mask

Use exactly the original infinite critical free Ising state and
independent observation mask of peer FC16. At real scale \(N\), set

\[
 w_x=e^{-|x|^2/(2N^2)},\quad W_N=\sum_xw_x,\quad
 \lambda_N=\sum_xw_xG(x),\quad
 \pi_x=\frac{\alpha w_x/\lambda_N}{1+\alpha w_x/\lambda_N}.
 \tag{FB6}
\]

The original covariance is \(G_{xy}=G(y-x)\). Keep the established
actual inputs, with one common large-real-\(N\) tail,

\[
 W_N\le CN^3,\quad \lambda_N\ge cN^{4/3},\quad
 (G*w)(z)\le\lambda_N,\quad
 G(x)\le K/(1+\|x\|_\infty)\ (x\ne0),\quad
 G_{xy}\le1-\eta\ (x\ne y).
 \tag{FB7}
\]

One may use the peer's
\(\eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0\).
These are credited original-law inputs. Neither a power-law
asymptotic nor a Binder lower bound is assumed here.

Put \(L=\lceil N^{1/12}\rceil\), \(h=\eta/4\),
\(q_0=1-\eta/2\), and choose a fixed \(C_0\ge K\).
For each possible selected root \(z\), define the far row

\[
 Z_z=\sum_{\|x-z\|_\infty>L}\xi_xG(z-x),\qquad s=L/C_0.
 \tag{FB8}
\]

Its summands have weights at most \(1/s\), and
\(EZ_z\le\sum_x\pi_xG(z-x)\le\alpha\).
The root bit \(\xi_z\) does not enter this sum.
For all sufficiently large \(N\), \(sh\ge3\).
Fix \(0<\alpha_0\le\eta/[16(e-1)]\), the same permitted
small-strength constant as in FC20. This implies FB1.
Thus, uniformly for every \(0<\alpha\le\alpha_0\),
every root, and every finite observation restriction,

\[
 P(Z_z>h\mid\xi_z=1)
 =P(Z_z>h)
 \le C(\alpha L)^2e^{-cL}.
 \tag{FB9}
\]

There is no lower restriction on \(\alpha\).
The countable lemma justifies the full far row directly.

## 3. The full bad-mask probability has cubic strength

Let \(\mathsf G_{q_0}\) be the original full-mask event

\[
 \max_{z:\xi_z=1}\sum_{\substack{x:\xi_x=1\\x\ne z}}G(z-x)
 \le q_0,
 \tag{FB10}
\]

with the empty-mask event declared good.
Write \(m=\sum_x\pi_x\le\alpha W_N/\lambda_N<\infty\).
For any root, the total probability mass of possible other
selected sites in its \(L\)-ball is at most
\(v_L=C\alpha L^3/\lambda_N\).
The probability that some selected root has at least two other
selected neighbors there is at most \(Cm v_L^2\). This is the
peer's unforced distinct-triple count; every root retains
its own inclusion probability.

On the complement of that event there is at most one near
neighbor. Its contribution to the row is at most \(1-\eta\).
If every selected root also has \(Z_z\le\eta/4\), every row
is at most \(1-3\eta/4<q_0\).
The selected-root union bound, FB9 and independence of \(\xi_z\)
therefore prove

\[
 \boxed{\quad
 P(\mathsf G_{q_0}^{\,c})
 \le C\alpha^3\left[
       \frac{W_NL^6}{\lambda_N^3}
       +\frac{W_NL^2}{\lambda_N}e^{-cL}
       \right]
 =:C\alpha^3\varepsilon_N .\quad}
 \tag{FB11}
\]

The estimate holds for the full mask and every finite observation
window, with the original \(G,\lambda_N,\pi_x\) kept fixed.
No observed spins are deleted and no polynomial space is replaced.
From FB7 and the choice of \(L\),

\[
 0\le\varepsilon_N
 \le C\left[N^{-1/2}
       +N^{11/6}e^{-cN^{1/12}}\right]\longrightarrow0.
 \tag{FB12}
\]

Thus the bad-mask probability is \(o(\alpha^3)\), uniformly on
the entire interval \(0<\alpha\le\alpha_0\). This replaces the
far-row term \(\alpha W_N\lambda_N^{-1}e^{-cL}\) in FC21
by a term with an additional factor \(\alpha^2L^2\).
The near-row term retains its already cubic strength.

## 4. Consequence and the remaining cubic obstruction

For any deterministic positive summable linear source \(X\) in
the same original law, write \(V_X=EX^2\). Let
\(\Delta_B(X)=Q_{3,B}(X)-Q_{1,B}(X)\) be the complete
degree-at-most-three improvement over all mask-linear predictors,
with arbitrary mask-dependent coefficients. Orthogonal projection
alone gives \(0\le\Delta_B(X)\le V_X\). Therefore

\[
 E_B[\mathbf1_{\mathsf G_{q_0}^{\,c}}\Delta_B(X)]
 \le C\alpha^3\varepsilon_NV_X.
 \tag{FB13}
\]

The same assertion applies to any nonnegative maskwise quantity
bounded by \(V_X\). It does not require the cubic coercivity theorem.

If one additionally invokes the peer's finite good-mask
Schur/response bound FC15 and actual spectral estimates FC18,
the improved complete-class inequality is

\[
 \boxed{\quad
 0\le\mathcal Q_{\le3,N,\alpha}(X)-\mathcal Q_{\le1,N,\alpha}(X)
 \le CV_X\left[\alpha^3(1+\varepsilon_N)
                    +\frac{\alpha^2N}{\lambda_N}\right],
 \quad 0<\alpha\le\alpha_0 .\quad}
 \tag{FB14}
\]

This corollary imports the peer's highest-degree Schur coercivity
and four-point response contraction through FC15; they are not
new theorems proved by the tail lemma.

In particular, on the existing interval
\(N/\lambda_N\le\alpha\le\alpha_0\), FB14 retains the already
published \(C\alpha^3V_X\) complete cubic upper bound.
Below that interval the remaining
\(\alpha^2N/\lambda_N\) term need not be \(O(\alpha^3)\).
It comes from the exact Bernoulli repeated-index variance in
FC14 after the response sum was enlarged, not from the bad
event. The original distinct cubic features remain distinct.
Removing this term would require a sharper good-mask argument;
it cannot be discarded merely because the features have degree
three. FB11 establishes that bad masks are no longer an
all-strength obstacle for this method, while leaving that
separate response estimate unresolved.

No order-\(\alpha^3\) upper bound for the complete nonlinear
posterior is proved. For the normalized Gaussian target the
known lower trial remains \(c\alpha^3B_N^2\); all statements
here are compatible with \(B_N\to0\). No original O1–O5
obligation is closed.

## 5. Limits, attribution, and review boundary

All mask parameters and the good event use the prescribed
infinite-state covariance. In a finite free box its covariance
is entrywise at most this original covariance, so the same
good rule suffices for the peer's finite Schur estimate.
The probability lemma and FB11 are box independent.

At fixed \(N,\alpha\), first keep source and observation supports
finite and remove the free outer box. Fixed spin moments and
nonsingular finite Gram matrices pass the projections.
Next remove a positive summable source cutoff by its deterministic
\(\ell^1\) tail and projection contraction. Finally increase
the observation window under one full independent mask.
Since \(m<\infty\), its realized set is finite almost surely
and eventually agrees with its restriction; the projection
energies are dominated by \(V_X\).
This is the same ordered construction as peer FC Section 8.
FB11 is uniform through it. Only afterwards does \(N\) or
\(\alpha\) vary. No uniform rate of free-box convergence is
asserted or needed.

The complete current author text
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-mask-cubic-upper-budget.md
and its complete review
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-full-mask-cubic-upper-budget.md
were read at commit 84cedfb2533e6e1cd77379dfbbae4afabcc02dd3,
with Git blobs respectively
870dc3eb7f17766d8f3598a15075a69361208fdd and
3c181e85e2ed3bc8946b05532dbde0df1dcf44e4.
Their distinct prepublication identities and the review's stated
historical scope remain as recorded in those files.

The new calculation here is FB1–FB14, in particular the
nonnegative factorial exponential and strength-uniform bad-row
budget. It retains FC's original Gaussian-mask geometry, finite
energy and spectral inputs, and the peer's earlier CG/CM
attribution. Reading those two complete current texts does not
amount to a new audit of every upstream primary proof.
No numerical test substitutes for the displayed proof.
