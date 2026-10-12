# Actual prefix entropy bounds early outside response

Unit: **Ising 3.3.8**. Batch 20. Date: 2026-10-12 UTC.
Mathematical author: **/root/linear_response**.
Status: complete author manuscript; independent review pending.

## 0. Result and its unpaid factor

Use the original zero-field ferromagnetic source and the actual
outside experiment of PB18 and SL19. Write
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
 V=\mu X^2>0,\quad F(x)=\mu(\sigma_xX),\quad
 F_* =\sup_xF(x),\quad n_{\rm eff}=V/F_*^2.
 \tag{EP1}
\]
Let \(b\) bound the sum of the original incident nonloop couplings at
every vertex, and set \(s=\operatorname{sech}^2 b>0\). Fix a finite
deleted set \(K\), a predictable outside-edge rule, and its independent
seed before drawing the fresh original FK configuration. Let \(P_m\)
be the actual upper law of the first \(m\) observations and \(Q_m\)
the law of the same observer in the genuinely \(K\)-deleted model.
Their relative entropy is
\[
 H_{K,m}=D(P_m\Vert Q_m).
 \tag{EP2}
\]
It is a relative entropy of these two complete prefix laws, including
the selected edge labels. It is not entropy of a source-biased FK law.

The main estimate, with \(c_0=\tfrac12\log2\), is
\[
 \boxed{\quad
 E_\psi\sum_{j<m}q_j
 \le \frac{8mF_*^2}{s^2}\,(H_{K,m}+c_0).
 \quad}
 \tag{EP3}
\]
Here \(q_j\) is precisely the original nonnegative predictable
outside response; its next bit has the upper probability \(s_j\)
and lower probability \(r_j\). In particular,
\[
 H_{K,m}
 =E_\psi\sum_{j<m}
    \left[s_j\log\frac{s_j}{r_j}
       +(1-s_j)\log\frac{1-s_j}{1-r_j}\right].
 \tag{EP4}
\]
All factors in this expectation are measured under the actual upper
prefix probabilities. Its value is at most \(m\log2\), and can be
smaller. Consequently EP3 is a linear query bound when this actual
prefix entropy is uniformly bounded. Such a bound is an additional
premise, not proved for the original random history at growing depth.
Without it, EP3 does not improve PB18 to an unconditional linear bound.

After the original history and seed average, EP3 holds with the actual
averaged entropy \(\overline H_m\), and with the original denominator
\(V\) unchanged. For the normalized critical Gaussian and every real
\(N\ge4\), the combined estimate is
\[
 \boxed{\quad
 \mathcal R_N^{<m}\le
 \min\left\{\mathcal R_N,\ \frac{4m^2}{n_{{\rm eff},N}},
       \frac{8m(\overline H_{N,m}+c_0)}{s^2 n_{{\rm eff},N}}\right\},
 \qquad n_{{\rm eff},N}\ge cN.
 \quad}
 \tag{EP5}
\]
No positive response, pure-power normalization, unique field limit,
or conformal covariance is obtained in this batch.

## 1. The two prefix laws and the actual response telescope

First take a finite free graph with finite positive couplings \(J_e\).
Parallel copies and loops are permitted. Zero-coupling edges can be
omitted. Retain every vertex and source weight under deletion, and put
\[
 \varphi^- =\varphi^K,\quad
 \psi=\operatorname{Law}_{\varphi}(\omega|_{E\setminus K}),\quad
 V_K=\mu^KX^2,\quad F_K(z)=\mu^K(\sigma_zX).
 \tag{EP6}
\]
The original FK parameter is \(p_e=1-e^{-2J_e}\). Ferromagnetic
comparison gives \(0\le F_K\le F\), and \(V_K\le V\). All sigma-fields
below initially fix \(K\) and the independent selection seed.

Let \(\mathscr F_j\) be the first \(j\) selected outside bits and their
labels. The rule selects the next eligible edge from this record alone.
If the finite graph is exhausted, pad it by deterministic halted stages.
At a nonhalted stage write
\[
 \begin{split}
 A_j^-&=E_{\varphi^-}[S^-\mid\mathscr F_j],\\
 U_{j,a}&=E_{\varphi^-}[S^-\mid\mathscr F_j,
                                  \omega_{e_{j+1}}=a],\\
 q_j&=(s_j-r_j)(U_{j,1}-U_{j,0})\ge0,
 \qquad a\in\{0,1\}.
 \end{split}
 \tag{EP7}
\]
Here \(S^-\) is the cluster-mass square in the graph with \(K\) removed.
The expectations defining \(A_j^-\) and \(U_{j,a}\) are lower conditional
expectations, even when their prefixes are sampled under \(\psi\).
PB18--PB20 prove the exact conditional drift and telescope
\[
 E_\psi[A_{j+1}^- -A_j^-\mid\mathscr F_j]=q_j,
 \qquad
 E_\psi\sum_{j<m}q_j=E_{P_m}A_m^- -V_K.
 \tag{EP8}
\]
Halted stages have \(q_j=0\). This identity estimates the total early
response before any inequality is applied; a realized increment of
\(A_j^-\) need not be positive.

For the same finite compatible prefix, FK comparison and finite energy
give
\[
 t_e:=\tanh J_e=\frac{p_e}{2-p_e}
       \le r_j\le s_j\le p_e<1.
 \tag{EP9}
\]
All feasible bit transcripts therefore have positive probability under
both laws. Predictability means their labels impose no extra condition
on unseen bits once their previous labels and outcomes are fixed.

## 2. A lower spin experiment used only to bound a prefix function

This section is conducted entirely in the lower model \(\mu^K\).
It does not replace the upper experiment. Realize its FK law by
independent uniforms and the lower spins:
\[
 \sigma^-\sim\mu^K,\qquad
 \omega_e^-=1_{\{U_e\le p_e\}}
                1_{\{\sigma_{e^-}^-=\sigma_{e^+}^-\}},
 \qquad e\notin K.
 \tag{EP10}
\]
The uniforms are independent of all spins. Apply the same prescribed
adaptive edge rule to these lower bits. Let \(T_j\) contain all its
queried original endpoints, including endpoints of closed edges, and
let \(\mathscr H_j^-\) contain their actual lower spin values and, for
the proof, all the independent uniforms from the beginning.
Then \(\mathscr F_j\subset\mathscr H_j^-\).

Exactly as in SL7--SL10, at each feasible enhanced record the spin law
is \(\mu^K\) conditioned on those actual finitely many spins. Once these
spins and uniforms are fixed, the old bits and adaptive labels add no
further constraint. The original FK observer has not been given the
uniforms. The Edwards--Sokal coloring identity in this lower experiment
is
\[
 A_j^-=E_{\rm lower}[X^2\mid\mathscr F_j].
 \tag{EP11}
\]

We adopt precisely the original-pin input SL5--SL6, applied to the
\(K\)-deleted base. It follows from the Ding--Song--Sun arbitrary-field
covariance theorem, ferromagnetic comparison, and single-site finite
energy. For any actual mixed-sign lower pin record \(\mathcal H\),
and an unpinned site \(z\), it gives
\[
 \operatorname{Var}(X\mid\mathcal H)\le V_K,\quad
 0\le\operatorname{Cov}(X,\sigma_z^-\mid\mathcal H)\le F_K(z),\quad
 \operatorname{Var}(\sigma_z^-\mid\mathcal H)\ge s.
 \tag{EP12}
\]
Deletion can only decrease the incident coupling sum, so the same
\(s=\operatorname{sech}^2 b\) is valid. This is an entrywise covariance
input summed against nonnegative source weights, not a Loewner order
for arbitrary signed source vectors. Positive-field GHS alone would
not justify the mixed pins in EP12.

Set \(M_j^-=E_{\rm lower}[X\mid\mathscr H_j^-]\). It is a bounded
lower martingale with \(M_0^-=0\). During an edge query, expose its
at most two fresh endpoint spins successively; repeated endpoints
give zero increment. For each fresh pin the exact binary regression
increment has the form
\[
 \Delta M=c_z(\sigma_z^- -a_z),\quad
 a_z=E[\sigma_z^-\mid\mathcal H],\quad
 c_z=\frac{\operatorname{Cov}(X,\sigma_z^-\mid\mathcal H)}{1-a_z^2},
 \quad 0\le c_z\le\frac{F_K(z)}s.
 \tag{EP13}
\]
Both endpoints of the next edge are selected before their values are
read, so these are predictable spin queries in the larger record.

For completeness, a centered variable supported in an interval of
length \(2c\) satisfies \(E e^{\lambda Y}\le e^{\lambda^2c^2/2}\).
Indeed the second derivative of its log moment generating function
is a variance under the exponential tilt; any variance on an interval
of length \(2c\) is at most \(c^2\). Integrate this bound twice from
zero, where the log moment generating function and its derivative
vanish. Apply this conditional argument to EP13 and iterate over at
most \(2m\) fresh pins. For every real \(\lambda\),
\[
 E_{\rm lower}e^{\lambda M_m^-}
       \le \exp(\lambda^2v_m/2),
 \qquad v_m=\frac{2mF_*^2}{s^2}.
 \tag{EP14}
\]
This estimate deliberately uses a deterministic variance proxy.
An actual random endpoint cost has not been replaced by its mean
inside an exponential. A sharper deterministic cost is treated in
Section 6.

Define a nonnegative function of the lower FK prefix by
\[
 Y_m=E_{\rm lower}[(M_m^-)^2\mid\mathscr F_m].
 \tag{EP15}
\]
Variance decomposition, EP11 and EP12 give the pointwise prefix bound
\(A_m^-\le V_K+Y_m\). This holds for every compatible prefix, so the
same function can subsequently be integrated under \(P_m\).
No assertion compares a lower posterior mean evaluated at upper spin
values with the true upper posterior mean.

If \(m>0\), let \(Z\) be a separate standard Gaussian variable.
The identity \(e^{t x^2}=E_Ze^{\sqrt{2t}Zx}\), Tonelli's theorem and
EP14 yield, for \(0<t<1/(2v_m)\),
\[
 E_{\rm lower}e^{t(M_m^-)^2}
 \le E_Ze^{v_mtZ^2}=(1-2v_mt)^{-1/2}.
\]
Conditional Jensen then gives the needed prefix-law bound
\[
 E_{Q_m}e^{tY_m}\le (1-2v_mt)^{-1/2}.
 \tag{EP16}
\]
The Gaussian is only an auxiliary scalar for this integral identity;
no Gaussian approximation to the Ising source has been made.

## 3. Pay exactly for changing the prefix law

Write \(\Lambda_m=dP_m/dQ_m\). For every permitted \(t>0\), Jensen
under \(P_m\) proves directly
\[
 \begin{split}
 tE_{P_m}Y_m-H_{K,m}
 &=E_{P_m}\log\frac{e^{tY_m}}{\Lambda_m}\\
 &\le\log E_{P_m}\frac{e^{tY_m}}{\Lambda_m}
 =\log E_{Q_m}e^{tY_m}.
 \end{split}
 \tag{EP17}
\]
Combining EP8, EP15--EP17 gives
\[
 E_\psi\sum_{j<m}q_j
 \le \inf_{0<t<1/(2v_m)}
       \frac{H_{K,m}-\tfrac12\log(1-2v_mt)}{t}
 \le 4v_m(H_{K,m}+c_0).
 \tag{EP18}
\]
The final choice is \(t=1/(4v_m)\), proving EP3. At \(m=0\),
the record is empty, the entropy and response are zero; EP3 holds
directly and no division by \(v_0=0\) is used. The infimum bound
may be sharper, but neither bound is asserted to be sharp at zero
entropy. If \(H_{K,m}=0\), equality of the two prefix laws and EP8
separately give zero early response.

For each actual length-\(m\) transcript, its likelihood ratio is
\[
 \Lambda_m(\pi_m)=
 \prod_{j<m}
       \left(\frac{s_j}{r_j}\right)^{b_{j+1}}
       \left(\frac{1-s_j}{1-r_j}\right)^{1-b_{j+1}}.
 \tag{EP19}
\]
Halted stages contribute one. Taking its logarithm, averaging under
\(P_m\), and conditioning each bit on the actual upper prefix proves
EP4. Every summand in EP4 is the nonnegative Bernoulli relative entropy.
By EP9, \(s_j/r_j\le 2-p_e\le2\), while
\((1-s_j)/(1-r_j)\le1\). Therefore its conditional mean is at most
\(s_j\log(s_j/r_j)\le\log2\). In particular,
\[
 0\le H_{K,m}\le m\log2.
 \tag{EP20}
\]
For a nonloop edge, the closed-bit likelihood ratio is also at least
\(1-p_e\ge e^{-2b}\), and the open-bit ratio is at least one.
A loop has \(r_j=s_j=p_e\), so its likelihood ratio is exactly one,
irrespective of its coupling, which is not counted in \(b\).
Thus \(-2bm\le\log\Lambda_m\le m\log2\), which also ensures all
finite-prefix entropy calculations remain integrable on a countable
infinite graph. For an individual nonhalted stage, the optional bound
\(D(\mathrm{Ber}(s_j)\Vert\mathrm{Ber}(r_j))
 \le (s_j-r_j)^2/[r_j(1-r_j)]\)
follows from \(\log u\le u-1\); it does not remove its actual upper
average or its denominator.

## 4. A fixed-deletion entropy bound and the original average

There is also a bound depending on the genuinely fixed deleted set.
Normalize each restored Ising factor by its \(\cosh J_e\). Under the
lower Edwards--Sokal coloring, define
\[
 D_K(\omega)=E_{\rm lower}\left[
      \prod_{e=\{u,v\}\in K}(1+t_e\sigma_u^-\sigma_v^-)
                         \,\middle|\,\omega\right].
\]
Expanding this finite product and coloring its clusters independently
shows every monomial expectation is either zero or one. The constant
term is one and all coefficients are nonnegative. Hence
\[
 1\le D_K\le\prod_{e\in K}(1+t_e),\qquad
 \frac{d\psi}{d\varphi^-}=\frac{D_K}{E_{\varphi^-}D_K},\qquad
 H_{K,m}\le\sum_{e\in K}\log(1+t_e).
 \tag{EP21}
\]
The density identity follows by multiplying the finite spin weight by
those restored factors and summing the spins; the \(K\)-edge bits are
not observed. For the homogeneous genuine infinite model this is the
fixed-\(K\) density of PT14. Conditioning that density on the prefix
gives \(\Lambda_m\); its upper bound proves the last inequality.
This bound is used only for a fixed \(K\), not averaged through an
unproved moment of the actual history length.

Retain the original ordered pair and terminal history prior
\[
 \nu(x,y,h)=\frac{w_xw_yG(x,y)}{V}\,\pi_{x\to y}(h),
 \qquad \nu(dh)\rho(d\theta)\varphi(d\omega).
 \tag{EP22}
\]
The diagonal pair has its empty history, zero-weight pairs require no
conditional law, every actual zero query is retained in \(K_h\), and
the selection seed has its original independent law \(\rho\). The
abbreviation \(h\) includes the ordered pair. Fixing \(h,\theta\)
gives the preceding experiment. Define
\[
 \overline H_m=E_{\nu\otimes\rho}H_{K_h,\theta,m}
 =E_{\nu\otimes\rho\otimes\varphi}
       \sum_{j<m}D(\mathrm{Ber}(s_j)\Vert\mathrm{Ber}(r_j)).
 \tag{EP23}
\]
Tonelli and EP20 give \(0\le\overline H_m\le m\log2\), without a
moment of \(|K_H|\). The two joint prefix laws also have relative
entropy exactly \(\overline H_m\): they share the initial marginal
\(\nu\otimes\rho\), and their conditional laws are \(P_m,Q_m\).

The deterministic \(v_m\) in EP14 is independent of \(h,\theta\).
Averaging EP3 as an inequality of unnormalized masses therefore gives
\[
 \mathcal R^{<m}
 \le\frac{8mF_*^2}{s^2}(\overline H_m+c_0),\qquad
 \mathcal R^{<m}\le\min\{\mathcal R,4m^2F_*^2\}.
 \tag{EP24}
\]
The second inequality is PB21--PB24. No individual history or seed is
normalized by its response mass. The actual weight of a response at
prefix \(\pi_j\) remains
\(\nu(dh)\rho(d\theta)\psi_h(\pi_j\mid\theta)q_j(\pi_j)\).

## 5. Infinite volume and every real Gaussian scale

For the original critical free unit-NN state on \(\mathbb Z^3\),
\(b=6\beta_c\) and \(s=\operatorname{sech}^2(6\beta_c)\) are fixed.
Fix first a summable nonnegative source, a finite \(K\), a finite
prefix, and the independent selection seed. PB and SL construct the
true upper and lower conditional laws on this infinite space. Their
finite-prefix probabilities are positive. The signed-spin pin input
EP12 passes through free boxes with fixed finite pins by finite
energy, retaining all induced signed fields, and then through source
truncations by the deterministic bound \(|X|\le W=\sum_xw_x\).
All quadratic spin and cluster-mass variables are at most \(W^2\).
For fixed \(m\), the enhanced lower observer reads at most \(2m\)
actual spins even with its countable independent uniform seed.
The finite martingale argument, conditioning and Gaussian integral
therefore apply directly in that constructed infinite lower law.

The upper prefix law in EP17 is separately the already constructed
upper law. Bounds on \(\log\Lambda_m\) following EP20 justify EP4
and EP17 on its countable prefix space. The finite drift telescope is
integrable at the fixed summable source. This reasoning never takes a
joint moving box/source/history limit. Fairness is unnecessary for a
finite early segment; to use \(\mathcal R=E_\nu R_{K_H}\), continue it
by a predictable fair scan and use PT's fixed-\(K\) completed identity.
Each \(K_h\) is finite before the history average; fixed-\(K\) density
constants in EP21 are not averaged.

Use exactly the original normalization in PB25--PB31 and SL27--SL28:
\[
 g_N(x)=e^{-|x|^2/N^2},\quad
 A_N^2=\mu_c\left(\sum_xg_N(x)\sigma_x\right)^2,\quad
 w_N=g_N/A_N,\quad \Gamma_N=\sum_xg_N(x)G_c(x),\quad N\ge4.
 \tag{EP25}
\]
The cited PB proof, with the adopted full critical spectral density
and infrared upper bound of HC13, gives for every real \(N\ge4\)
\[
 V_N=1,\quad F_{*,N}=\Gamma_N/A_N,\quad
 n_{{\rm eff},N}=A_N^2/\Gamma_N^2
       \ge cN^3/\Gamma_N\ge c'N.
 \tag{EP26}
\]
No reverse comparability or critical exponent is assumed. Substituting
EP26 into EP24 proves EP5 at every such scale. In particular,
\[
 \frac{m_N(\overline H_{N,m_N}+c_0)}{n_{{\rm eff},N}}\longrightarrow0
 \quad\Longrightarrow\quad \mathcal R_N^{<m_N}\longrightarrow0.
 \tag{EP27}
\]
When \(\overline H_{N,m_N}\) is uniformly bounded, this permits
\(m_N=o(n_{{\rm eff},N})\), and in particular \(m_N=o(N)\).
That entropy hypothesis is not supplied here. The automatic bound
\(\overline H\le m\log2\) only recovers a quadratic scale criterion.
If a separate positive amplitude \(\mathcal R_N\ge\delta>0\) is
known, EP27 would leave at least \(\delta/2\) response after \(m_N\)
for all sufficiently large scales. This conditional statement neither
proves the amplitude nor turns total deletion loss, which also contains
fragmentation, into positive outside response.

## 6. A deterministic response-square budget at a bounded stop

There is a useful weighted version with the same proof. Let
\(\tau\le m\) be a stopping time for the actual FK prefix rule, used
under both laws, and suppose a deterministic \(a>0\) satisfies
\[
 \sum_{z\in T_\tau}F_K(z)^2\le a
 \quad\hbox{for every compatible stopped prefix}.
 \tag{EP28}
\]
The set includes all queried endpoints and counts each once. Iterating
the conditional log moment generating bound in EP13, with its actual
predictable cost, shows
\[
 E_{\rm lower}\exp\left\{
 \lambda M_\tau^--\frac{\lambda^2}{2s^2}
                    \sum_{z\in T_\tau}F_K(z)^2\right\}\le1.
\]
The bound follows by stopping at most \(2m\) spin substeps; the next
edge's fresh endpoint labels and their costs are known before its
spins are exposed. EP28 then gives EP14 with \(v=a/s^2\).
On the stopped prefix define
\(Y_\tau=E_{\rm lower}[(M_\tau^-)^2\mid\mathscr F_\tau]\).
The same actual-pin variance decomposition gives
\(A_\tau^-\le V_K+Y_\tau\); Gaussian integration and conditional
Jensen give EP16 for this stopped variable.
The stopped prefix likelihood has the product EP19 through \(j<\tau\),
and its entropy is the upper expectation of the stopped sum in EP4.
The bounded stopped drift telescope is justified by conditioning each
\(1_{\{j<\tau\}}\) in EP8. Thus
\[
 E_\psi\sum_{j<\tau}q_j
 \le\frac{4a}{s^2}
       \left(D(P_\tau\Vert Q_\tau)+c_0\right).
 \tag{EP29}
\]
This is a deterministic cap on squared original response fields;
an expected cap alone does not prove the exponential estimate. One
may ensure EP28 by refusing a proposed edge when the sum over its
new endpoints would exceed \(a\), while also imposing the finite
stage cap \(m\). Using \(F\) in place of \(F_K\) is sufficient and
gives a common cap over all histories. If history-dependent caps are
used, their products with their own entropies remain inside the
history average; separate averages cannot be multiplied without an
additional argument. This statement imposes no spatial diameter bound.

## 7. Sources, formation, diagnostics and remaining question

The author read the following exact source objects for this batch.
They are adopted according to their statements and proof scopes;
reading them does not add an independent review vote to them.

| Source | Exact object and reading scope | Use |
|---|---|---|
| PB18, work/pinned-prefix-budget-batch-18.md | Complete 746-LF manuscript; SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406 | Original two-law outside experiment, drift, quadratic budget, history and Gaussian normalization; PB1--PB34. |
| SL19, work/spin-lifted-prefix-budget-batch-19.md | Complete 707-LF manuscript; SHA256 643f1323f8c5e0401879d0a300feea87eab5b1696d88c7b679536c5a1b199e7a | Actual-pin covariance/finite energy, exact Edwards--Sokal observer and infinite construction; especially SL4--SL16 and Section 7. |
| PT16, work/prefix-variance-localization-batch-16.md | SHA256 a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621; lines 150--275 read directly, including PT8--PT15; full manuscript not newly read by this author | Cross-check of the inclusive future scope and fixed-K density. Early telescope also appears fully in the read PB manuscript. |
| msg/author-handoff-batches-18-19.md | Full 235-LF handoff read; SHA256 c2bbd652c642d1f166aef96093bb7d3a06789c330be289072238abd68ccc91c1 | Records accepted PB/SL reviews and the scope of the failed cross-law posterior comparison; its review-status record is not a new review. |
| msg/review-posterior-clue-counterexample-batch-19.md | Complete 131 LF; SHA256 5c567a57600cc53ef1ca79c391fa0d3b133d70bbb6a090f6ca8826f298e96a1b | The finite star disproves a proposed C=1 posterior-square comparison, while its one-spin source has zero FK response. It does not disprove a linear response bound. |

The mixed-pin theorem is an explicitly adopted antecedent of SL5:
Ding--Song--Sun, *A new correlation inequality for Ising models with
external fields*, [arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243v3).
This author has not reread its full proof or the earlier CR manuscript
in this batch. The required theorem scope is stated in EP12 and in
the fully read SL source. The HC13 spectral input enters only through
the fully read PB normalization proof; it is not newly certified here.
The elementary log moment generating estimate, Gaussian integral,
entropy change of measure, finite prefix chain rule and stopped-cost
deduction are proved in this manuscript rather than cited to a source.

During route selection, a web search retrieved the primary
Duminil-Copin--Raoufi--Tassion manuscript, *Sharp phase transition for
the random-cluster and Potts models via decision trees*,
[18 January 2018 PDF](https://www.ihes.fr/~raoufi/papers/FK-OSSS.pdf).
The opening model/decision-tree definitions and Theorem 1.1 were read.
That displayed theorem concerns a single monotonic probability law;
it does not supply the two-law replacement needed here. No OSSS theorem
is an input to EP1--EP29. The full proof and the later two-function
extensions were not read or claimed as adopted.

The sole mathematical diagnostic program is
[entropy-prefix-diagnostic-batch-20.py](../input/entropy-prefix-diagnostic-batch-20.py),
with the compact disclosure and results in
[entropy-prefix-diagnostic-batch-20.json](../input/entropy-prefix-diagnostic-batch-20.json).
It was run twice through `uv run python`, using the same 500 seeded
seven-vertex models. The second invocation corrected the display of
ratios with roundoff-sized numerator/denominator; these were not new
independent models. Both used floating-point complete spin and finite
bit-prefix enumeration for their sampled fixed query sets. No finite
family proof, adaptive-policy theorem, or original history probability
is inferred. No computed output enters EP1--EP29. The entropy proof
was formed analytically after checking the precise failed-comparison
boundary. Source searches and file-identity operations are not counted
as mathematical diagnostic executions.

The candidate and the proof here were formed by /root/linear_response.
Root assigned the missing-budget question and requested a full written
version after receiving the concrete entropy bound, without supplying
a new mathematical derivation. A complete nonauthor review must cover
EP1--EP29, especially the *lower* enhanced experiment, the change to
the *upper* prefix law, random versus deterministic costs, both genuine
infinite laws, original averaging, and all entropy/amplitude boundaries.

The unrestricted estimate \(E_\psi\sum_{j<m}q_j\le C(b)mF_*^2\)
remains unresolved in this batch. No counterexample to it was proved.
EP3 and EP29 isolate a real remaining cost rather than dropping it.
The original non-Gaussian conformal scaling-limit problem remains open.
