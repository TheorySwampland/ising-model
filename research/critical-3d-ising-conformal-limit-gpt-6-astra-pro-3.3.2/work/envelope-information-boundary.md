# A sharp boundary of the envelope information

Date: 2026-10-06. Ising 3.3.2, research batch 13. This is a deterministic comparison proposition for the scalar inequalities used in the new variance-density proof. It is not a covariance construction, an Ising state, or a counterexample to the original conjecture. The native theorem and this information boundary have different scopes.

The actual critical covariance satisfies the future-envelope and memory estimates in [variance-density-envelope.md](variance-density-envelope.md). Those estimates imply a lower logarithmic density arbitrarily close to \(2/3\) for widths with variance at least a fixed positive multiple of \(N^{9/2}\). The following construction shows that their downstream scalar information, even combined with the retained polynomial susceptibility growth and existence of a logarithmic exponent, does not force regular variation or a fixed amplitude. An additional property of the actual covariance is needed to exclude this behavior.

## 1. Precisely which scalar information is being tested

There exist positive locally absolutely continuous functions \(y,W\) on \([0,\infty)\) with

\[
W(0)=y(0)=1,\qquad W'=y-\tfrac12W,\qquad W\ge y,\qquad yW\ge1,
\tag{EB1}
\]

\[
-\tfrac32\le(\log y)'\le\tfrac12\quad\text{almost everywhere}.
\tag{EB2}
\]

Define a positive scalar function \(\mathsf H\), with \(N=e^t\), by

\[
\mathsf H(e^t)=e^{3t/2}y(t),\qquad
\mathsf V(N)=N^3\mathsf H(N).
\tag{EB3}
\]

Then \(0\le\partial_{\log N}\log\mathsf H\le2\) almost everywhere and \(\mathsf H(N)/N^2\) is nonincreasing. In particular the all-ratio comparison holds with constant one, and its future supremum is exactly itself. The memory in (EB1) has precisely the form

\[
W(t)=e^{-t/2}+\int_0^t e^{-(t-r)/2}y(r)\,dr.
\tag{EB4}
\]

Thus \(y(y+W)\ge1\) as well. Nevertheless the construction will have

\[
\liminf_{N\to\infty}\frac{\mathsf H(N)}{N^{3/2}}=0,
\qquad
\limsup_{N\to\infty}\frac{\mathsf H(N)}{N^{3/2}}=\infty,
\tag{EB5}
\]

and, for every fixed \(\eta>0\), the full logarithmic density exists and equals

\[
\boxed{
\lim_{T\to\infty}\frac1T
\bigl|\{t\in[0,T]:y(t)>\eta\}\bigr|=\frac23.
}
\tag{EB6}
\]

In addition,

\[
\frac{\log\mathsf H(N)}{\log N}\longrightarrow\frac32,
\qquad
\frac{\mathsf H(N)}{N^{4/3}}\longrightarrow\infty.
\tag{EB7}
\]

These are inequalities and limits for the constructed scalar function only. They do not assert the positivity, reflection positivity, spatial correlations, or exact Gaussian-transform representations of a physical covariance.

## 2. One exact cycle

For integer \(j\ge1\), put \(P_j=e^j\). Suppose a cycle begins at time \(t_j\) with

\[
y(t_j)=1,\qquad W(t_j)=1+\delta_j,\qquad 0\le\delta_j\le1.
\tag{EB8}
\]

The first cycle has \(t_1=0\) and \(\delta_1=0\). There are three phases.

### Increasing to the prescribed peak

For \(0\le u\le2j\), set \(y(t_j+u)=e^{u/2}\). Solving the memory equation gives

\[
W(t_j+u)=e^{u/2}+\delta_j e^{-u/2}.
\tag{EB9}
\]

Thus \(W\ge y\) and \(yW=e^u+\delta_j\ge1\). At the peak,

\[
y=P_j,\qquad W=P_j+\delta_j/P_j.
\tag{EB10}
\]

### Decreasing until the memory product reaches one

Measure elapsed time in this phase by \(s\ge0\). Set

\[
y=P_j e^{-3s/2},\qquad
W=(2P_j+\delta_j/P_j)e^{-s/2}-P_j e^{-3s/2}.
\tag{EB11}
\]

These functions solve the same memory equation and agree with (EB10). They satisfy

\[
W-y=e^{-s/2}\bigl[2P_j(1-e^{-s})+\delta_j/P_j\bigr]\ge0,
\]

\[
yW=(2P_j^2+\delta_j)e^{-2s}-P_j^2e^{-3s}.
\tag{EB12}
\]

The last expression starts above one and decreases strictly to zero. Its derivative is

\[
e^{-2s}\bigl[-4P_j^2-2\delta_j+3P_j^2e^{-s}\bigr]<0.
\]

Let \(s_j>0\) be its unique time of reaching one. Since

\[
P_j^2e^{-2s}\le yW\le(2P_j^2+1)e^{-2s},
\]

one has \(j\le s_j\le j+\frac12\log(2+e^{-2j})\). The defining equation can also be written

\[
s_j=j+\frac12\log\bigl(2+\delta_j e^{-2j}-e^{-s_j}\bigr)
=j+\frac12\log2+O(e^{-j}),
\tag{EB13}
\]

uniformly for \(0\le\delta_j\le1\). The minimum in this cycle is

\[
v_j=P_j e^{-3s_j/2},\qquad
\log v_j=-\frac j2-\frac34\log2+O(e^{-j}).
\tag{EB14}
\]

In particular \(0<v_j<1\), \(v_j\to0\), and \(W=1/v_j\) at the end of the decreasing phase. The whole phase satisfies \(yW\ge1\).

### Returning to unit height

Start with \(y=v_j\) and \(W=1/v_j\). For elapsed time \(r\), set

\[
y=v_j e^{r/2},\qquad
W=y+\frac{1-v_j^2}{y}.
\tag{EB15}
\]

Again this is the exact solution of the memory equation. Throughout this phase \(W\ge y\) and

\[
yW=y^2+1-v_j^2\ge1.
\]

Stop when \(y=1\), at

\[
r_j=-2\log v_j=3s_j-2j.
\tag{EB16}
\]

Then \(W=2-v_j^2\), so the next cycle has \(\delta_{j+1}=1-v_j^2\in(0,1)\), as required by (EB8). Its total duration is exactly

\[
L_j=2j+s_j+r_j=4s_j=4j+2\log2+O(e^{-j}).
\tag{EB17}
\]

The cycles therefore define positive continuous, locally absolutely continuous functions for all \(t\ge0\). All three phases have \((\log y)'\in\{1/2,-3/2\}\); their finitely many junctions in each compact interval do not affect the differential inequalities. This proves (EB1)–(EB4).

## 3. Density at every fixed threshold

Fix any \(\eta>0\). For all sufficiently large \(j\), the peak is above \(\eta\) and the minimum is below it. If \(\eta\ge1\), the first phase spends \(2(j-\log\eta)\) above the threshold, the decreasing phase spends \(\frac23(j-\log\eta)\), and the final phase spends no time above it. If \(0<\eta<1\), the first phase spends its full \(2j\) above the threshold, the decreasing phase again spends \(\frac23(j-\log\eta)\), and the last phase spends \(-2\log\eta\). Both cases give exactly the same high-time total:

\[
H_j(\eta)=\frac83(j-\log\eta).
\tag{EB18}
\]

On summing complete cycles, (EB17)–(EB18) give

\[
\sum_{j=1}^J L_j=2J^2+O(J),\qquad
\sum_{j=1}^J H_j(\eta)=\frac43J^2+O_\eta(J),
\tag{EB19}
\]

where the finitely many initially inadmissible threshold formulas only change the additive constant. Thus the ratio tends to \(2/3\) at every cycle endpoint. At any intermediate time in cycle \(J+1\), changing the endpoint changes each occupation numerator or denominator by at most \(L_{J+1}=O(J)\), whereas the elapsed time is of order \(J^2\). The ratio has the same limit for arbitrary real times. This proves (EB6), with a full density rather than just a subsequential or lower density.

The peak values \(P_j\to\infty\) and valley values \(v_j\to0\) prove (EB5). Throughout cycle \(j\), \(|\log y|\le Cj\), while \(t_j=2j^2+O(j)\). Hence \(\log y(t)=o(t)\), which proves both assertions in (EB7).

## 4. Failure of ratio limits and fixed amplitudes

Fix \(\lambda>1\). In the interior of the increasing phase of every sufficiently long cycle, the interval of logarithmic length \(\log\lambda\) stays within that phase. On those widths,

\[
\frac{\mathsf H(\lambda N)}{\mathsf H(N)}=\lambda^2.
\tag{EB20}
\]

In the interior of the decreasing phase, the same interval eventually stays within that phase. There \(\partial_t\log\mathsf H=0\), so

\[
\frac{\mathsf H(\lambda N)}{\mathsf H(N)}=1.
\tag{EB21}
\]

Thus \(\mathsf H\) is not regularly varying, even though its logarithmic exponent exists and equals \(3/2\). The synthetic variance in (EB3) has logarithmic exponent \(9/2\). For any candidate fixed exponent different from \(9/2\), its quotient by that pure power cannot have a finite nonzero limit; at exponent \(9/2\), that quotient is precisely \(y\), whose liminf and limsup are zero and infinity. No fixed positive pure-power amplitude exists for \(\mathsf V\).

## 5. Consequence for the research route

The density \(2/3\) is sharp for the scalar memory, slope and sliding-envelope information displayed here. Those inequalities permit large excursions and increasingly deep valleys, even while the weaker logarithmic exponent has already stabilized. The construction also respects the downstream growth \(\mathsf H/N^{4/3}\to\infty\), so merely adding that retained growth bound does not remove the limitation.

The actual Ising covariance has additional spatial, spectral and current identities that this construction does not model. In particular no positive lattice covariance or Gaussian spectral measure is assigned to \(\mathsf H\); its plateaus and corners are incompatible with the analytic positive Gaussian sum of the native covariance. Consequently (EB5) is not a statement about the actual critical variance and does not disprove its desired normalization. It identifies a precise boundary of the already extracted one-dimensional inequalities: proving the fixed amplitude requires new native information that rules out their allowed excursions, such as a convergent centered scale primitive or a stronger scale-ratio constraint derived from the physical covariance.

All formulas above are obtained from the explicitly solved linear memory equation. No numerical experiment or external asymptotic result is used. The native proof motivating these scalar hypotheses is retained separately, with its primary-source audit and its independent review.
