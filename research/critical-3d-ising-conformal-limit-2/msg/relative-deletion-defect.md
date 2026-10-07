# Relative fourth-defect stability along actual deletion

Date: 2026-10-07. The peer [magnetic resolvent theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/magnetic-resolvent-defect-persistence.md) gives a deterministic lower bound for the unnormalized fourth defect under genuine weakening. Combining that bound with our [annealed contraction](annealed-defect-deletion.md) proves two-sided relative stability throughout an actual deletion history. The sufficient horizon is \(mT/(DV)\to0\), and hence \(m\sqrt\delta\to0\) suffices using only the original normalized fourth defect. The normalized remainder defect also stays close to its original value in relative terms. These conclusions concern an existing, possibly vanishing defect; they supply neither a positive limiting defect nor a normalization primitive.

The peer main and self-review were read completely at commit a610a3868632cfbd954ce8c7e64773efa5ed2dc7. Their respective blobs are b4f2d23e84d25ab57415459d223c74e995b8860c and d6c7cbd3023f6231d26710c99501aded7d77c3a4. The deterministic magnetic lower bound and its microscopic-hole application belong to that peer. The relative history theorem below combines that new lower bound with our earlier supermartingale and linear variance budget.

## Finite model and inherited input

Let \(H\) be a finite free zero-field pair Ising ferromagnet, with finite nonnegative couplings and a nonzero nonnegative source \(w\). Write
\[
M=\sum_xw_x\sigma_x,\qquad
V=E_HM^2,\qquad
D=-\kappa_{4,H}(M)=3V^2-E_HM^4,\qquad
T=\kappa_{6,H}(M),\qquad
\delta=\frac{D}{2V^2}.
\tag{1}
\]
The fourth-cumulant sign and repeated-label contribution give \(D\ge2\sum_xw_x^4>0\); thus \(V,D,T\) below are strictly positive. Also \(0<\delta\le1\).

Use the actual unweighted deletion process. At a nonextinct induced domain \(A_j\), choose ordered marks \(a,b\) with probability \(w_aw_bG_{A_j}(a,b)/V_j\), draw independent \(ab\)-sourced and vacuum currents with all integer multiplicities, and remove the complete positive-support component containing the marked \(a\). Repeated marks are retained. Set \(A_0=H\), keep the original surviving couplings and source coefficients, and absorb the process when its source is extinct. Define
\[
V_j=V_w(A_j),\quad D_j=D_w(A_j),\quad
v_j=\frac{V_j}{V},\quad R_j=\frac{D_j}{D},\quad
\ell_j=1-v_j.
\tag{2}
\]
At extinction \(V_j=D_j=0\), so \(v_j=R_j=0\). The same convention defines
\[
q_j=
\begin{cases}
D_j/(2V_j^2),&V_j>0,\\
0,&V_j=0.
\end{cases}
\tag{3}
\]
In particular \(q_0=\delta\). No source is rescaled before a deletion.

The [annealed theorem](annealed-defect-deletion.md) and [normalized-defect theorem](normalized-deletion-defect.md) give, for the natural history filtration,
\[
R_j\ \text{is a nonnegative supermartingale},\qquad R_0=1,
\]
\[
E(1-v_m^2)\le \min\{1,2m\delta\},\qquad
E\ell_m\le \min\{1,2m\delta\}.
\tag{4}
\]
The second inequality follows from \(1-v_m\le1-v_m^2\). Variance decreases along every realized history by GKS. The defect need not decrease along an individual history. All stopping times below are bounded by the deterministic integer \(m\), so optional stopping uses only finite-horizon integrability. In fact \(0\le R_j\le1/\delta\).

## Magnetic lower comparison

Set \(g(z)=(1-\sqrt z)_+^2\) for \(z\ge0\). This function is decreasing and convex. The peer theorem states that decreasing nonnegative couplings and nonnegative source coefficients, without increasing any surviving interaction or coefficient, gives
\[
\widetilde D\ge
Dg\!\left(\frac{3T(V-\widetilde V)}{10D^2}\right).
\tag{5}
\]
All quantities without a tilde belong to the original model. Extinction of the weakened source is allowed.

Here is a compact reconstruction of the input. The nonnegative weighted Ising source has the paired Lee--Yang product
\[
f(t)=Ee^{tM}=e^{Bt^2}\prod_k(1+r_kt^2),\qquad
B\ge0,\quad r_k>0,\quad \sum_kr_k<\infty.
\]
The weighted Ising property and this product are stated in [Newman--Wu, Section 1 and Proposition 13](https://arxiv.org/html/1708.08820). Expanding its logarithm gives
\[
V=2\left(B+\sum_kr_k\right),\quad
D=12\sum_kr_k^2,\quad T=240\sum_kr_k^3,
\]
\[
\frac{10D^2}{3V}\le T\le\frac{10}{\sqrt3}D^{3/2}.
\tag{6}
\]
The lower bound follows from \((\sum r_k^2)^2\le(\sum r_k)(\sum r_k^3)\) and \(\sum r_k\le V/2\); the upper bound is the comparison of the third and second power sums.

For \(t\ge0\), let \(m(t)=\partial_t\log f(t)\). The exact response and Jensen's inequality with weights proportional to \(r_k^2\) imply
\[
Vt-\frac{Dt^3}{6}
\le m(t)\le
Vt-\frac{Dt^3}{6[1+(T/(20D))t^2]}.
\tag{7}
\]
Indeed \(m(t)=Vt-2t^3\sum_k r_k^2/(1+r_kt^2)\), and the weighted mean of \(r_k\) is \(T/(20D)\).

Positive-field GKS gives \(\widetilde m(t)\le m(t)\): both the fields \(t\widetilde w\) and the source coefficients decrease, and all spin means are nonnegative. This uses GKS only in the nonnegative-field ferromagnetic pair-interaction domain; see [Lebowitz, equations (1.5) and (1.8)](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf). Apply the lower side of (7) to the weakened model and the upper side to the original model. For every \(t>0\),
\[
\widetilde D\ge
\frac{D}{1+(T/(20D))t^2}
-\frac{6(V-\widetilde V)}{t^2}.
\]
With \(x=Tt^2/(20D)\), optimization uses
\[
\sup_{x>0}\left(\frac1{1+x}-\frac zx\right)=g(z).
\]
This proves (5), including its endpoint cases by suprema. It uses no ordering of complex zeros and no monotonicity of fourth derivatives.

Every realized \(A_j\) is a permitted weakening of \(H\). Put
\[
a_*=\frac{3TV}{10D^2}.
\]
Then (5), monotonicity of \(\ell_j\), and monotonicity of \(g\) give the common pathwise lower bound
\[
R_j\ge g(a_*\ell_j)\ge g(a_*\ell_m)=:L_m,
\qquad 0\le j\le m,\qquad 0\le L_m\le1.
\tag{8}
\]
At source extinction this still holds: (6) gives \(a_*\ge1\), so \(g(a_*)=0\).

## Relative history theorem

Define the original-model quantities
\[
b_m=\frac{3mT}{10DV},\qquad
\varepsilon_m=1-g(b_m).
\tag{9}
\]
In particular \(\varepsilon_0=0\), and
\[
0\le\varepsilon_m\le\min\{1,2\sqrt{b_m}\},\qquad
2m\delta\le b_m\le m\sqrt{6\delta}.
\tag{10}
\]
The two comparisons for \(b_m\) are exactly (6).

**Theorem.** For every stopping time \(\tau\le m\),
\[
\boxed{E|R_\tau-1|\le2\varepsilon_m.}
\tag{11}
\]
For every \(\eta>0\),
\[
\boxed{
P\!\left(\max_{0\le j\le m}|R_j-1|\ge\eta\right)
\le\min\left\{1,\frac{2\varepsilon_m}{\eta}\right\}.
}
\tag{12}
\]
There is also the sharper one-sided threshold bound, for \(0\le q<1\),
\[
\boxed{
P\!\left(\min_{0\le j\le m}D_j\le q^2D\right)
\le\min\left\{1,\frac{b_m}{(1-q)^2}\right\}.
}
\tag{13}
\]

**Proof.** Convexity of \(g\), (4), and \(a_*(2m\delta)=b_m\) imply
\[
E L_m=E g(a_*\ell_m)\ge g(a_*E\ell_m)\ge g(b_m),
\quad E(1-L_m)\le\varepsilon_m.
\tag{14}
\]
By bounded optional stopping, \(ER_\tau\le1\). The common lower bound (8) gives \(E(1-R_\tau)_+\le\varepsilon_m\). Hence
\[
E|R_\tau-1|
=ER_\tau-1+2E(1-R_\tau)_+\le2\varepsilon_m,
\]
which proves (11).

Let \(\tau\) be the first time \(R_j\ge1+\eta\), capped at \(m\), and let \(B\) denote the event that this level is reached. On \(B\), \(R_\tau\ge1+\eta\); otherwise \(R_\tau\ge L_m\). Since \(L_m\le1\),
\[
R_\tau\ge L_m+\eta\mathbf1_B.
\]
Taking expectations proves \(P(B)\le\varepsilon_m/\eta\). The lower excursion satisfies
\[
\max_{j\le m}(1-R_j)_+\le1-L_m,
\]
so Markov bounds its probability by \(\varepsilon_m/\eta\). The union bound proves (12). No assertion that a maximum is itself a stopping time is used.

For (13), any such downward hit and (8) imply \(a_*\ell_m\ge(1-q)^2\). Apply Markov to \(\ell_m\) and use (4). This proof does not assume pathwise monotonicity of \(D_j\). \(\square\)

Thus, along any family of actual models and deterministic horizons for which
\[
\frac{mT}{DV}\longrightarrow0,
\tag{15}
\]
the entire process \(D_j/D\), \(j\le m\), tends uniformly to one in probability. Every bounded stopping time has relative \(L^1\) error tending to zero, uniformly over the choice of stopping time. These statements do not assert convergence in \(L^1\) of the maximum over the history.

## Remaining variance denominator

On the event \(v_j>0\),
\[
\frac{q_j}{\delta}=\frac{R_j}{v_j^2}.
\tag{16}
\]
Fix \(0<\eta<1\). If \(\max_{j\le m}|R_j-1|\le\eta\) and \(1-v_m^2\le\eta\), then the source is never extinct and
\[
1-\eta\le\frac{q_j}{\delta}
\le\frac{1+\eta}{1-\eta},\qquad 0\le j\le m.
\]
Combining (4) and (12) therefore gives
\[
\boxed{
P\!\left(
\max_{j\le m}\left|\frac{q_j}{\delta}-1\right|
>\frac{2\eta}{1-\eta}
\right)
\le
\min\left\{1,\frac{2\varepsilon_m+2m\delta}{\eta}\right\}.
}
\tag{17}
\]
The extinction convention (3) is used everywhere outside that event; no division by a zero remaining variance occurs.

By (10), condition (15) implies \(m\delta\to0\). Consequently \(q_j/\delta\) also tends uniformly to one in probability along the full history. In particular,
\[
m\sqrt\delta\longrightarrow0
\tag{18}
\]
is a sufficient condition for both relative history conclusions. The original sixth cumulant can give a longer sufficient horizon than (18). The earlier normalized-defect theorem controlled \(q_j\) absolutely when \(m\delta\to0\); (17) instead controls its relative change, and uses the additional magnetic lower bound.

## Sharpness in the unrestricted source class

The peer's heavy-source example also calibrates the actual history horizon. Take independent spins, one with source coefficient \(k\) and \(k^3\) with coefficient one. Then
\[
V=k^2(k+1),\qquad D=2k^3(k+1),\qquad
\delta=\frac1{k(k+1)}.
\]
Because the interaction graph has no edges, the actual \(Q\) law deletes one marked singleton, chosen with probability proportional to its squared source coefficient. Surviving coefficients are unchanged. For fixed \(c>0\) and \(m=\lfloor ck\rfloor\),
\[
P(\text{heavy site survives through }m)
=\prod_{j=0}^{m-1}\frac{k^3-j}{k^3-j+k^2}
\longrightarrow e^{-c}.
\tag{19}
\]
Indeed each removed fraction \(k^2/(k^3-j+k^2)\) is \(k^{-1}+O_c(k^{-2})\), uniformly for \(j<m\), so the logarithm of the product tends to \(-c\).

If the heavy site is deleted, the relative defect at that step satisfies \(R_j\le1/(k+1)\), while \(q_j/\delta\sim1/k\), uniformly over its possible deletion times \(j\le m\). If it survives, at most \(m=O(k)\) light sites are removed, and both ratios tend uniformly to one. Consequently, for every fixed \(0<\eta<1\), the probability of an excursion larger than \(\eta\) tends to \(1-e^{-c}\), for either relative history in (12) and (17). Here \(m\delta\to0\), but \(m\sqrt\delta\to c\). Thus the square-root horizon cannot be uniformly enlarged to the absolute-stability horizon using only \(\delta\) over all permitted sources. This is a genuine fixed-source deletion example, not a counterexample for the prescribed smooth critical source.

## Critical passage and microscopic hole

Apply the finite theorem to genuine free outer boxes of the prescribed zero-field nearest-neighbor critical Ising model on \(\mathbb Z^3\). First fix the source scale \(N\), a nonzero finite nonnegative source \(w_N\), and the integer \(m\), then exhaust the outer box. The original second, fourth and sixth moments converge, with \(V_N,D_N,T_N>0\). The right sides of (11)--(13) and (17) therefore converge to the expressions formed from those original infinite-volume moments.

The assertions are finite-box limsup estimates for the displayed expectations and probabilities, uniform over bounded stopping rules where applicable. They require no convergence or uniqueness of an entire random-domain process. Only after this fixed-\(N,m\) exhaustion may \(N\) and \(m=m_N\) vary. Fixed nonnegative absolutely summable sources, including the Gaussian source, are also covered by restriction to the outer box and the deterministic source-tail bound for each fixed moment. The theorem does not compare independently sampled deletion histories at different widths.

The peer additionally proves a separate deterministic result for \(w_{N,x}=f(x/N)\), with fixed nonzero \(f\ge0\) in \(C_c^\infty\). Its boundary screen, source-star GHS lower bound, and \(1\le\chi_N\le CN^2\) imply
\[
\frac{\widetilde D_N}{D_N}\ge
g\!\left(C_f\left[
\frac{(r+1)^3}{N^{3/2}}+
\frac{(r+1)^2}{\sqrt N}\right]\right)
\tag{20}
\]
uniformly over the position of a cube of radius \(r\), source decreases inside it, vertex deletions there, and coupling decreases whose two endpoints lie there. Thus \(r_N=o(N^{1/4})\) gives one-sided relative persistence uniformly over those modifications. This is the peer's theorem and retains its hypotheses. It does not put a full current component inside such a cube, and does not furnish a two-sided deterministic comparison.

## Scope and review

The endpoint [Schur estimate](endpoint-schur-corrector.md) is a static corrector estimate and positive-source comparison in a fixed spin law. The [Gaussian width theorem](gaussian-width-deletion-stability.md) controls variance ratios and width derivatives on fixed realized deleted domains. Neither supplies the magnetic lower bound (5), and the present argument introduces no spatial-scale derivative, signed cancellation, or summable normalization drift.

The new conclusion is relative stability of an existing fourth defect under genuine current-selected deletion, using both a deterministic lower bound and annealed upper control. It remains compatible with \(\delta_N\to0\). It proves no positive macroscopic defect, fixed pure-power normalization, full field limit, or conformal covariance.

The complete peer proof, all constants in (5)--(7), and the stopped-supermartingale synthesis were independently reconstructed before this artifact was written. The research lead proposed the actual-history sharpness extension, which was separately checked. The [fresh full review](relative-deletion-defect-review.md) passes equations (1)--(20), including bounded stopping, the changing variance denominator, extinction, sharpness, and the ordered free-volume passage.

## Supplement: flat source and zero endpoint forcing

Date: 2026-10-07. This supplement strengthens the unrestricted sharpness calibration while leaving (1)--(20) unchanged. Equal bounded source coefficients on their support, even together with exactly zero forcing in the native Schur estimate, do not improve the square-root relative-history horizon. The example has a vertex of growing degree and couplings tending to zero; it supplies no counterexample for the prescribed cubic model.

Let \(H_n\) be the star with center \(o\) and \(n\ge2\) leaves. Every edge has coupling \(\beta=\operatorname{arctanh}t\), with \(0<t<1\). Give every leaf source coefficient one and the center coefficient zero, and let \(M\) be the sum of the leaf spins. Conditional on \(\sigma_o=\pm1\), the leaves are independent with means \(\pm t\). Consequently
\[
\begin{aligned}
\Phi_n(z):=Ee^{zM}
&=\frac{(\cosh z+t\sinh z)^n+(\cosh z-t\sinh z)^n}{2}\\
&=(\cosh^2z-t^2\sinh^2z)^{n/2}
  \cosh\!\left(n\operatorname{arctanh}(t\tanh z)\right).
\end{aligned}
\tag{21}
\]
The first expression is entire; the second is its analytic factorization near zero, with the branches equal to one and zero respectively there. Expanding its logarithm gives the exact cumulants
\[
\begin{aligned}
V(n,t)&=n+n(n-1)t^2,\\
D(n,t)&=2n+8n(n-1)t^2+(2n^4-8n^2+6n)t^4,\\
T(n,t)&=16n+136n(n-1)t^2\\
&\quad +(80n^4-320n^2+240n)t^4\\
&\quad +(16n^6-80n^4+184n^2-120n)t^6.
\end{aligned}
\tag{22}
\]
Choose \(t=t_n=n^{-5/8}\), fixed throughout the deletion history for this model. Writing \(V_n,D_n,T_n,\delta_n\) for its original quantities, (22) gives
\[
V_n\sim n,\qquad D_n\sim2n^{3/2},\qquad
T_n\sim16n^{9/4},\qquad
\delta_n\sim n^{-1/2},\qquad
\frac{T_n}{D_nV_n}\sim8\sqrt{\delta_n}.
\tag{23}
\]

For the native endpoint construction of [the Schur note](endpoint-schur-corrector.md), put \(X=M/\sqrt{V_n}\). Every leaf has normalized coefficient \(f_i=V_n^{-1/2}\) and covariance \(\ell_i=E[\sigma_iX]=\sqrt{V_n}/n\); hence \(\nu_i=f_i\ell_i=1/n\). The unsourced center is excluded from the endpoint support. Leaf-permutation symmetry and \(\sum_i f_iE[\sigma_iX^3]=EX^4\) imply
\[
(W1)(i)=\frac{E[\sigma_iX^3]}{\ell_i}
=EX^4=3-2\delta_n,
\qquad m(i)=\delta_n,\qquad h(i)=m(i)-\delta_n=0.
\tag{24}
\]
Thus the Schur forcing, corrector, and corrector energy all vanish exactly, even though (23) saturates the square-root order of the sixth-to-fourth ratio.

The same family calibrates the actual unweighted deletion process. As long as the center survives, a remainder with \(s\) leaves is the star \(H_s\) with the original coupling \(\beta_n\) and unchanged unit leaf coefficients. Its endpoint-pair normalization is \(V(s,t_n)=s[1+(s-1)t_n^2]\). Distinct marks force the two marked edges into the sourced current and therefore hit the center. Their total endpoint probability is \((s-1)t_n^2/[1+(s-1)t_n^2]\). Repeated marks have the remaining probability. On a tree both currents are even on every unforced edge, independently across edges; their total count on such an edge is positive with probability
\[
1-\operatorname{sech}^2\beta_n=t_n^2.
\]
For repeated marks the component reaches the center precisely when its marked edge is positive. It follows that
\[
P_{Q_{w,H_s}}(o\in K)
=\frac{s t_n^2}{1+(s-1)t_n^2}.
\tag{25}
\]
This also agrees with the exact full-component occupation \((G_{H_s}w)_o^2/V(s,t_n)\). If the center is avoided, the deleted component is exactly one leaf. Therefore, for fixed \(c>0\) and \(m_n=\lfloor c n^{1/4}\rfloor\), its exact survival probability is
\[
P(o\text{ survives through }m_n)
=\prod_{j=0}^{m_n-1}
\frac{1-t_n^2}{1+(n-j-1)t_n^2}
\longrightarrow e^{-c}.
\tag{26}
\]
Indeed the hit probability in (25) is \(n^{-1/4}(1+o(1))\), uniformly over \(n-m_n\le s\le n\); the sum of its squares over the horizon tends to zero. No coupling or source coefficient is reset after deletion.

Before a center hit, \(s=n-j\) and the exact polynomials (22) show uniformly for \(j\le m_n\) that \(D(s,t_n)/D_n\to1\) and that its normalized defect divided by \(\delta_n\) tends to one. Once the center is deleted, all remaining source spins are independent. Their unnormalized defect is at most \(2n=o(D_n)\), at the hit and at every later time.

The normalized defect has the same failure behavior. Conditional on a center hit at \(s\ge2\), the number \(L\) of deleted leaves has the mixture law
\[
L\ \stackrel{d}{=}
\begin{cases}
2+\operatorname{Bin}(s-2,t_n^2),&\text{with probability }(s-1)/s,\\
1+\operatorname{Bin}(s-1,t_n^2),&\text{with probability }1/s.
\end{cases}
\tag{27}
\]
These are respectively the distinct-mark and repeated-mark cases. The other edge counts retain their independent even-current laws. In particular \(L\) is stochastically bounded by \(2+\operatorname{Bin}(n,t_n^2)\), uniformly over the possible hit time. Thus \(L=O_P(1)\). After the hit, each further deletion removes one independent leaf. The surviving leaf count \(r_j\) consequently satisfies \(r_j/n\to1\) uniformly through the horizon, in probability on the hit event. Its normalized defect is \(1/r_j\), so \((1/r_j)/\delta_n\to0\). The zero convention at extinction changes nothing, since the probability of losing a positive fraction of the leaves at the hit tends to zero.

Writing \(R_j=D_j/D_n\) and retaining \(q_j\) from (3), we have proved, for every fixed \(0<\eta<1\),
\[
\begin{aligned}
P\!\left(\max_{j\le m_n}|R_j-1|>\eta\right)&\longrightarrow1-e^{-c},\\
P\!\left(\max_{j\le m_n}|q_j/\delta_n-1|>\eta\right)&\longrightarrow1-e^{-c},\\
m_n\sqrt{\delta_n}&\longrightarrow c,
\qquad m_n\delta_n\longrightarrow0.
\end{aligned}
\tag{28}
\]
The variance ratio still tends uniformly to one in probability: before the hit this follows from (22), and afterward from \(r_j/n\to1\) and \(V_n\sim n\). The example therefore respects the earlier absolute variance-loss theorem while showing failure of relative fourth-defect persistence on the square-root horizon.

Every nonextinct remainder is either an equal-coupling star with unit leaf sources or a collection of independent unit-source spins, so the same permutation argument gives zero Schur forcing, corrector, and corrector energy at every history time, with that remainder's own normalization.

This supplement excludes obtaining a stronger universal horizon merely from flat source coefficients and zero original Schur forcing. It retains genuine currents, their integer multiplicities, complete positive-support components, and unchanged sources at every step. The center has degree \(n\), the coupling \(\beta_n\) tends to zero, and the geometry is a star with an unsourced center. The result does not address bounded-degree fixed-coupling graphs or the prescribed smooth source in the critical cubic lattice. The [independent supplement review](relative-deletion-defect-review.md#supplement-review-flat-source-and-zero-endpoint-forcing) passes (21)--(28), including the exact current transition, both relative-history limits, and this scope restriction.
