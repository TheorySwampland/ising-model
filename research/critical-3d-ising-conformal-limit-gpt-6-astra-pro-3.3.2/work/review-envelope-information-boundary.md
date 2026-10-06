# Independent review of the envelope information boundary

Date: 2026-10-06. Reviewer: radial branch, Ising 3.3.2 batch 13. The reviewer first independently checked the proposed cycle, then read the complete final author manuscript `/workspace/scratch/721cd34a7607/batch13-envelope-information-boundary.md`, Sections 1–5, EB1–EB21, and all scope text. Reviewed artifact: 8,977 bytes, SHA256 `922950e23854262b67bc55d76b623afb604fa4eb66940ba0f92ef7b5e87a792e`. The author manuscript and every repository file remained read-only.

**Verdict: pass.** The explicit scalar construction, sharp density, additional polynomial growth and logarithmic exponent, fixed-ratio failure, and amplitude conclusion all follow. Its limitation to the specified scalar locally absolutely continuous input class is correct and essential. No mathematical correction is requested.

## 1. Scope

The construction is consistent with the deterministic inequalities used in the new envelope occupation argument: a positive locally absolutely continuous function \(y\), a memory satisfying \(W'=y-W/2\), logarithmic slopes in \([-3/2,1/2]\), \(W\ge y\), and \(yW\ge1\). It also makes \(H(e^t)=e^{3t/2}y(t)\) nondecreasing, with \(H(e^t)e^{-2t}\) nonincreasing and \(H(N)/N^{4/3}\to\infty\).

The construction does not claim that \(H\) is the Gaussian transform of a positive-definite lattice covariance or of an Ising covariance. Its piecewise slopes include plateaus and corners, so the actual Gaussian analyticity and spectral moment constraints have not been supplied. It demonstrates sharpness of this deterministic occupation mechanism, with its exact weakened input class stated, and does not refute an improved theorem obtained from further properties of the critical model.

## 2. Inductive cycle

Start at \(y=1\), \(W=1+\delta\), with \(0\le\delta\le1\). For cycle \(j\ge1\), set \(P=e^j\). During charging let \(y'=y/2\) until \(y=P\). The exact memory solution is

\[
W=y+\delta/y,
\]

and the charging duration is \(2j\). Throughout this segment, \(W\ge y\) and \(yW=y^2+\delta\ge1\). At the peak, \(W=P+\delta/P\).

During descent set \(y'=-(3/2)y\), starting at that peak. At elapsed time \(s\),

\[
y=P e^{-3s/2},\qquad
W=(2P+\delta/P)e^{-s/2}-P e^{-3s/2},
\]

so

\[
F(s):=yW=(2P^2+\delta)e^{-2s}-P^2e^{-3s}.
\]

This decreases strictly:

\[
F'(s)=e^{-2s}[-4P^2-2\delta+3P^2e^{-s}]<0\qquad(s\ge0).
\]

Since \(F(0)=P^2+\delta>1\) and \(F(s)\to0\), there is a unique first descent time \(s_j\) with \(F(s_j)=1\). Stop there and let \(q_j=P e^{-3s_j/2}\). On the whole descent \(yW\ge1\). Also

\[
W-y=e^{-3s/2}[(2P+\delta/P)e^s-2P]\ge0.
\]

The stopping point is below one. At the earlier time \(s=(2/3)\log P\), where \(y=1\),

\[
F(s)=2P^{2/3}-1+\delta P^{-4/3}>1.
\]

Thus \(s_j>(2/3)j\), \(0<q_j<1\), and at the stop \(W=1/q_j\).

Finally recover using \(y'=y/2\) until \(y=1\). The exact solution is

\[
W=y+(1-q_j^2)/y.
\]

Hence \(yW=y^2+1-q_j^2\ge1\), \(W\ge y\), and the new endpoint is

\[
y=1,\qquad W=2-q_j^2\in(1,2).
\]

It has precisely the form needed to start the next cycle. The global solution is positive and continuous, with locally absolutely continuous logarithm and the stated two slopes almost everywhere. The memory equation holds continuously, including at switching times, because its right side is continuous.

## 3. Descent asymptotic and total time

Write \(s_j=j+c_j\). The stopping equation is

\[
1=(2+\delta e^{-2j})e^{-2c_j}-e^{-j}e^{-3c_j}.
\]

Uniformly for \(\delta\in[0,1]\), this gives

\[
c_j=\tfrac12\log2+O(e^{-j}),\qquad
q_j=2^{-3/4}e^{-j/2}[1+O(e^{-j})].
\]

For a complete elementary justification, the decreasing stopping function is uniformly above and below one at two fixed offsets around \(\tfrac12\log2\) when \(j\) is large. This confines \(c_j\) to a fixed compact interval. On that interval its limiting derivative is bounded away from zero, and the perturbing terms are \(O(e^{-j})\), giving the stated error by the mean value theorem.

The recovery duration is exactly

\[
2\log(1/q_j)=3s_j-2j.
\]

Therefore the entire cycle length is exactly \(4s_j\), not just asymptotic to it. Summing completed cycles gives

\[
T_n=4\sum_{j=1}^n s_j
=2n(n+1)+2n\log2+O(1)
=2n^2+O(n).
\]

In particular there is no finite accumulation of switches. The peak heights tend to infinity and the valley heights tend to zero, so \(\limsup y=\infty\) and \(\liminf y=0\).

## 4. Exact high-time contribution

Fix any \(\eta>0\). For every sufficiently large cycle, \(q_j<\min\{\eta,1\}\) and \(P>\max\{\eta,1\}\).

If \(\eta\le1\), the whole charge is high, the descent is high until \(y=\eta\), and the end of recovery from \(\eta\) to one is high. Their durations are

\[
2j,\qquad \frac23(j-\log\eta),\qquad -2\log\eta.
\]

If \(\eta>1\), only the top parts of the charge and descent are high, with durations \(2(j-\log\eta)\) and \((2/3)(j-\log\eta)\). In either case the total is exactly

\[
H_j(\eta)=\frac83(j-\log\eta).
\]

The finitely many initial cycles have no effect on density. Thus

\[
\frac{\sum_{j=1}^nH_j(\eta)}{T_n}\longrightarrow\frac23.
\]

An arbitrary terminal time differs from the previous complete-cycle endpoint by at most \(4s_{n+1}=O(n)\), whereas its elapsed time is \(\Theta(n^2)\). Both numerator and denominator therefore incur only a vanishing relative error. The full time density exists and equals \(2/3\), for every fixed positive threshold \(\eta\). No restriction to cycle endpoints is needed.

## 5. The deterministic Gaussian-width notation

Define \(H(e^t)=e^{3t/2}y(t)\) on \(t\ge0\). Then

\[
\partial_t\log H\in\{0,2\},\qquad
\partial_t\log(H/e^{2t})\in\{-2,0\}
\]

almost everywhere. Thus the all-ratio comparison holds with constant one, and its future supremum equals the function itself. The exact memory satisfies \(y(y+W)\ge yW\ge1\), so the product-memory premise of the envelope argument is also satisfied.

During cycle \(j\), \(y\ge q_j\ge c e^{-j/2}\) for a fixed \(c>0\), while its initial time is \(2j^2+O(j)\). Consequently

\[
\log\frac{H(e^t)}{e^{4t/3}}
=t/6+\log y(t)\ge t/6-j/2+O(1)\longrightarrow\infty.
\]

This verifies the additional growth condition \(H(N)/N^{4/3}\to\infty\). It remains compatible with arbitrarily deep valleys of \(H(N)/N^{3/2}=y(\log N)\). The construction therefore realizes the \(2/3\) density constant in the precise deterministic input class just checked. It supplies no covariance, critical-spin, or conformal-limit counterexample.

## 6. Logarithmic exponent, fixed-ratio subsequences, and amplitude

The manuscript's extra logarithmic-exponent assertion also follows uniformly inside each cycle. The peak and valley bounds give \(|\log y(t)|\le Cj\) throughout cycle \(j\), while \(t=2j^2+O(j)\) there. Thus \(\log y(t)/t\to0\), and consequently

\[
\frac{\log H(N)}{\log N}\to\frac32,
\qquad
\frac{\log V(N)}{\log N}\to\frac92
\quad\text{for }V(N)=N^3H(N).
\]

For each fixed \(\lambda>1\), two explicit sequences verify EB20–EB21. Let \(t_j\) be the beginning of the \(j\)-th cycle. At time \(t_j+j\), the remaining increasing interval has length \(j\), so the interval of length \(\log\lambda\) lies within it for all sufficiently large \(j\). Its \(\log H\) slope is two, and therefore the corresponding width ratio is exactly \(\lambda^2\).

For the other sequence use time \(t_j+2j+s_j/2\), the middle of the decreasing phase. Its remaining length is \(s_j/2\to\infty\), so the same fixed logarithmic interval eventually stays in that phase. Its \(\log H\) slope is zero, and the ratio is exactly one. Both width sequences tend to infinity. Because \(\lambda^2\ne1\), no fixed-ratio limit exists for that \(\lambda\), despite the logarithmic exponent limit. The argument works for every chosen \(\lambda>1\), with no need to synchronize all \(\lambda\)'s in one finite interval.

If \(V(N)/N^\kappa\) had a finite positive limit, its logarithmic exponent would force \(\kappa=9/2\). At this exponent the quotient is exactly \(y(\log N)\), with liminf zero and limsup infinity. This proves the manuscript's absence of any fixed positive pure-power amplitude for the constructed scalar \(V\).

The complete author text expressly excludes a positive Gaussian spectral representation and an Ising covariance. The review confirms that exclusion: piecewise constant \(H\) segments and corners are not properties of the native analytic Gaussian susceptibility. Thus the comparison does not disprove the original conjecture or rule out stronger conclusions from additional native identities. It shows that the scalar envelope and memory estimates, even supplemented with the displayed polynomial growth and logarithmic exponent, are insufficient by themselves.

## 7. Source and review depth

The only authored input reviewed here is the complete frozen `batch13-envelope-information-boundary.md` at the fingerprint above. The native envelope theorem was separately read in full and audited in `batch13-review-variance-density.md`; the present comparison uses its scalar conclusion and clearly stated deterministic hypotheses. Its cycle formulas were independently reconstructed directly from \(W'+W/2=y\), as displayed in Sections 2–4 of this review, before reading the full author manuscript. No external theorem, simulation, symbolic checker, or covariance construction is used for this comparison audit.
